# 第38章 Pipeline Parallel

**Knowledge Tree:** Part IV Training System：模型能力如何产生
**Stable Knowledge Node ID:** `TRAIN-PIPELINE-PARALLEL`
**Legacy Chapter:** Ch34
**Status:** 本版定稿

**Roadmap Intent:** 把模型层切到多张卡上，流水线执行。

## 本章要回答的问题

Tensor Parallel 可以缩小单层，但整个深模型仍可能放不下。怎样沿 layer depth 切成多个 stages？为什么切完层后 GPU 仍会等待？Micro-batch、1F1B 和 interleaving 怎样改变 bubble、activation lifetime 与通信？

本章的核心判断是：**Pipeline Parallel 通过 layer partition 分担模型深度，真正的效率由 micro-batch schedule、stage balance 与 boundary communication 决定。**切层解决 capacity，流水线调度才决定这些 stages 是否持续工作。与第 36 章的 group collective 不同，PP 主要消费相邻 stage 间的 point-to-point 语义；这两种通信模式可以由同一底层 transport 承载，但 completion 与 ordering 契约不同。

本章使用 `p` 表示 pipeline stage 数，`m` 表示一个 optimizer step 中流过
pipeline 的 micro-batch 数，`B_micro` 表示每个 DP rank 的 micro-batch
samples，`D` 表示 data-parallel degree，`B_global` 表示 global batch size。
在本章的 pipeline schedule 中，`m` 对应 Part IV 统一公式中的
`gradient_accumulation_steps`。

## 只有 Layer Partition 会发生什么

把 `L` 层模型切为 `p` 个连续 stages：

```text
Stage 1: layers 1 ... l_1
Stage 2: layers l_1+1 ... l_2
...
Stage p: ... layer L + loss
```

Forward 时，Stage `i` 输出 activation 给 `i+1`；backward 时，activation gradient 反向传给 `i-1`。

若整个 batch 作为一个 unit：

```text
S1 forward -> S2 forward -> ... -> Sp forward
```

在 S1 工作时，后续 stages 空闲；在最后 stage 工作时，前面 stages 也在等待。Layer capacity 已经分散，设备利用率仍很低。

## Micro-batch 怎样填充 Pipeline

把 batch 拆成 `m` 个 micro-batches，不同 stages 可以同时处理不同 micro-batches：

```text
time 1: S1 F(mb1)
time 2: S1 F(mb2) | S2 F(mb1)
time 3: S1 F(mb3) | S2 F(mb2) | S3 F(mb1)
```

若 pipeline replica 中每 step 有 `m` 个 micro-batches：

```text
B_global = B_micro * m * D
```

这里假设每个 micro-batch sample 数相同。Variable-length sequence 仍可能让 token workload 和 stage time 不同。

Micro-batch 不是额外 optimizer step。通常所有 `m` 个 micro-batches 的 gradients 累积完成后，才执行一次同步 parameter update。

固定`B_global`和D时，增大m意味着缩小每个micro-batch，而不是凭空增加训练数据。各micro-batch必须仍组成原来的有效样本/Token人口，并按同一loss分母累积；单纯把每份平均loss不加权相加，会在大小不等的micro-batch之间改变训练权重。流水线首先重排同一训练步骤，统计目标不能跟着调度悄悄改变。

这个分母还要有唯一的执行位置。如果末级对 loss 对应的梯度已经做过微批累积归一，那么沿反向链传给前级的梯度自然带有该尺度；前级再除一次，会额外缩小它的更新，即使消息形状、步数和 loss 日志看起来都正常。[DeepSpeed v0.19.3 的流水线实现](https://github.com/deepspeedai/DeepSpeed/blob/v0.19.3/deepspeed/runtime/pipe/engine.py#L537-L541)把这一步留给末级，其他级透传该尺度；[对应回归](https://github.com/deepspeedai/DeepSpeed/blob/v0.19.3/tests/unit/runtime/pipe/test_pipe.py#L53-L85)只校核两级、固定等量微批的一次 SGD 更新。更换 token 权重、DP 分母或精度路径时，仍应以同一有效样本和 loss 对照非流水线的参数更新。

<!-- source-family:SF-2026-DEEPSPEED-0-19-3-PP-GAS-SCALING -->

## Bubble 从哪里来

Pipeline 开始时需要 warm-up，结束时需要 drain。理想均衡、只考虑简单 forward pipeline 的 bubble fraction 近似：

```text
bubble_fraction ~= (p - 1) / (m + p - 1)
```

它用于建立方向，不是完整 training schedule 的通用公式。

这个近似来自最简单的计数：每个stage处理一份forward都耗时τ，第一份经过p个stage后完成，后面每过τ再完成一份，总时长为`(m+p−1)*τ`。p张设备完成的有效工作是`p*m*τ`，除以全部可用设备时间`p*(m+p−1)*τ`，得到利用率`m/(m+p−1)`，其余就是上面的bubble。加入backward、不同stage成本、通信或buffer限制后，要重建对应时间线，而不是直接沿用这个百分比。

例如 `p=4`：

```text
m=8:
bubble ~= 3 / 11 ~= 27.3%

m=32:
bubble ~= 3 / 35 ~= 8.6%
```

更多 micro-batches 可以摊薄 fill/drain，但 local micro-batch 过小会降低 GEMM efficiency，并增加 boundary messages 和 scheduler overhead。固定总样本数，假设 `m=8` 时每段每份耗时 4 ms，则全批前向要 44 ms。改成 `m=32`，若只是把原计算四等分，35 ms 就能完成；若实测每份要 1.4 ms，则要 49 ms。气泡比例仍是 8.6%，却慢了 5 ms。先把实测的单份服务时间与打平线 `44/35 ≈ 1.26 ms` 比，再查小矩阵、发起消息和暴露的等待各占多少，别把等待重复计入计算。

异构 stage 还应把一次 fill 与稳态节拍拆开。只在纯 forward、固定服务时间、无限 buffer 且没有其他资源争用的模型里，`m` 个 micro-batches 的 makespan 才是 `Στ_j + (m−1)max τ_j`；把各 stage 都替成最慢时间，会高估一次 fill，而不改变该模型的稳态斜率。若链路只是无限并行的固定 delay，传输可另作 fill 加项；另开 NCCL stream 并不满足这个假设，真实带宽、backpressure、反向和变化的序列成本仍须进入实测。[受限递推分析](https://arxiv.org/html/2610.21815v1)验证的是这些模型，gateway 请求日志不是实际 PP stage trace。推导、profile 与容量检查都有成本；假设不满足时保留原 schedule 模型和真实流水测量，不能用这个式子签发训练或 serving SLO。<!-- source-family:SF-2026-ARXIV-2610-21815 -->

训练流水线的空档也可以用来准备同一作业下一轮的输入。[DiffusionPipe 初版](https://arxiv.org/html/2405.01248v1#S3.SS2)先单独执行一轮冻结编码，在骨干的第 `t` 轮计算期间，用各 stage 的空档执行第 `t+1` 轮所需的冻结组件。单层处理整批放不进空档时，可按样本切分该层的输入，将分段输出合齐再交给后续依赖。放不进空档的剩余计算在流水线结束后完成，输出按骨干的配置重新切成微批供下一轮消费。这样提前的是冻结输入的准备，骨干仍按原优化器边界同步更新。沿用同一输入和随机语义才能比较训练行为，分段、留存、重分批传输和小批效率都算到完整训练步。冻结依赖、显存或时隙不满足时，保留原先独立准备输入再启动本轮骨干的路径。<!-- source-family:SF-2024-ARXIV-2405-01248 -->

主训练需要保留原有流水线语义时，可以把这个空档借给独立作业。调度器先按当前 stage 的可用显存筛选，再用测得的单步耗时判断副任务能否在剩余时间内走完一步。[FreeRide 的实现](https://arxiv.org/html/2409.06941v1)用 CUDA MPS 限制副任务的显存；到空档边界停下 CPU 侧的提交，已经发出的异步 kernel 仍可能与主训练重叠。估时、唤醒和等待都占用原来的空档。副任务超出宽限时可终止，空档过短或主训练变慢时也可以不出借，保留原来的流水线调度。 <!-- source-family:SF-2024-ARXIV-2409-06941 -->

副任务的一步超过单个气泡时，可以保留其依赖并按可执行图段推进。主流水线用显式指令标记各 stage 的可出借窗口，测量时长与可用显存。副任务执行器按实际批大小和图节点的测量结果预排图段，每次收到窗口信号只派当前图段，跨窗口仍要保留依赖状态。这样能利用放不下整步的窗口，图段计时、未完成中间态、显存与提交唤醒都占预算。若另外把主任务的 optimizer state 移到 CPU，应核验能否在原更新前回载。[PipeFill 初版](https://arxiv.org/html/2410.07192v1#S4)在 16 台机器各用一张 V100 测 5B 主任务，40B 的 trace 取自每台机器 8 张卡的张量并行，最多 8K GPU 的结果来自模拟。若测量不稳、图段越界或主任务出现延迟退步，退回可容纳整步的副任务或原流水线。<!-- source-family:SF-2024-ARXIV-2410-07192 -->

## GPipe：先 Forward，再 Backward

GPipe 风格 schedule 可抽象为：

```text
F(mb1), F(mb2), ..., F(mbm)
then
B(mbm), ..., B(mb2), B(mb1)
```

优点是 schedule 和同步 semantics 直观；缺点是许多 forward activations 要等待较久才进入 backward。若不 recompute，activation peak 随 outstanding micro-batches 增长。

Activation checkpointing 可以只保存 stage input 等边界并在 backward 前重算内部 activations，用额外 compute 换 memory。

## 1F1B：缩短 Activation Lifetime

One-Forward-One-Backward 在 warm-up 后交替执行 forward 与 backward：

```text
warm-up forwards
-> steady state: 1F1B
-> drain backwards
```

较早 micro-batch 的 backward 可以更早开始，因此同时存活的 activations 通常少于 all-forward/all-backward schedule。

用两级、三份微批试排一次。每格只做一次前向 F 或反向 B，数字为微批号，跨级结果下一格可用，横线表示空闲。这次先不拆反向，也不重算。

```text
时隙        1   2   3   4   5   6   7   8
先全前向 S1 F1  F2  F3  -   -   B3  B2  B1
         S2 -   F1  F2  F3  B3  B2  B1  -
同步交替 S1 F1  F2  -   B1  F3  B2  -   B3
         S2 -   F1  B1  F2  B2  F3  B3  -
```

两行排程都要八格，但请数 S1 做完前向、还没做完反向的微批。第一种在第 3 格末积到三份；第二种宁愿先空一格，让第 4 格的 B1 赶在 F3 之前归还一份，峰值只有两份。若每份只存边界输入，省的是一份边界输入，不是一整层的所有临时内存。

区别是activation什么时候失去最后一个consumer：GPipe让许多forward先跑完，较早样本的中间结果仍须等到backward；1F1B在依赖允许后尽早完成旧样本的反向，于是可以更早释放它的内部activation。Peak memory取决于同一时刻尚未完成反向的样本、每份保存内容与重算策略；把backward再拆成`dI/dW`时，`dI`完成也未必意味着tape可以释放。它减少的是某类存活区间，不会把所有activation变成常数开销。

1F1B 没有消除流水线依赖，也不能消除所有气泡。它规定了稳态时怎样交替执行前向与反向，却没有规定何时更新权重。同步训练通常等本步全部 micro-batches 完成后才更新，因而它们共享同一版参数。若允许跨批异步更新，同一批次执行反向时，所在阶段的权重可能已经改变，需要另行处理版本错配和梯度滞后。

跟踪最先进入的 `mb1`：阶段 1 把它的 activation 交给阶段 2，不代表阶段 1 的训练状态就可回收；反向还要消费这份状态，或按同一参数版本重算。GPipe 在全部前向之后才让它走反向，同步 1F1B 可以更早回传并释放，却仍要等最后一份有效梯度满足归一与聚合条件才提交本步。这样可以分开诊断「状态太早释放」「某一 stage 拖慢所有人」和「整体更新发生在错误边界」。

共享链路上若一次跨 stage 传输长到让 1F1B 等待，不必先改变 stage 或权重布局，也可让同一 stage 把合法的前向和反向各排成较长的微批组，使等待期间还有不依赖传输结果的计算可以推进。代价是有些激活从产生到反向消费会留得更久；显存吃紧时要缩小单微批或保持较短的组。[一项受限的在线排程对照](https://arxiv.org/html/2303.01675v1#S6.SS2.SSS1)周期性重测通信时间，从预备计划中选择，而非逐消息编译或改变权重提交；五轮共享集群测量用第一轮 1F1B 作共同参照，不是各轮固定链路条件下的配对实验。实际切换前，要保持每步有效样本或 token 的计数与梯度归一、权重版本及提交边界，核对 P2P 次序与依赖，并测真实峰值显存和完整步时。通信等候短、重测代价大、组的激活放不下或重叠收益未兑现时，沿用已验的固定组或 1F1B，不从局部排程推最优或训练结果相同。<!-- source-family:SF-2023-ARXIV-2303-01675 -->

## Interleaving 为什么引入 Virtual Stages

若一个 physical device 只持有一个连续 stage，`p` 受设备数限制。Interleaved schedule 让一个 device 持有多个 non-contiguous model chunks / virtual stages：

```text
GPU 0: chunk 0, chunk 4
GPU 1: chunk 1, chunk 5
...
```

更细 chunks 可以缩短某些 bubble 并改善不均匀层分配，但会增加：

- Stage transitions 和 point-to-point messages。
- Schedule state machine 复杂度。
- Activation queues 与 chunk identity。
- Checkpoint layer-to-rank mapping。

Interleaving 不是免费把 bubble 归零；收益依赖 micro-batch、virtual stage 数和 communication/computation 比例。

先走同步主线，可以跳到[跨 stage 传递的张量](#boundary-communication-在传什么)，再读[不平衡例子](#一个不平衡小例子)和[小结](#小结)。若瓶颈是激活驻留，回看同一参数版本下的保存与重算；若要让不同 micro-batch 跨参数版本执行，才进入下面的异步分支，重新说明旧权重由谁持有、何时能释放。

在同一个逻辑模型内，也可以把每个微批次在各 stage 上的前向、输入梯度和权重梯度排成可无冲突重复的时间表。[可控显存的流水线首版](https://arxiv.org/html/2405.15362v1#S2.SS2)从前向开始数到最后一个激活消费者完成，得到某 stage 的寿命 $L_s$；激活占用固定为 $m_s$、且相邻微批按同一间隔 $T$ 重复时，这个 stage 的并发激活占用以 $\lceil L_s/T\rceil m_s$ 为上界。把同一设备上的 stage 上界相加，可在排程时比较峰值。V 形放置用同设备上的短寿命 stage 配长寿命 stage；若像 V-Min 那样进一步压缩驻留，在图 5 的计算时长下每个重复周期仍会留出空档。这个容量估算只计调度中的激活，应另外验证真实的算子耗时、重算、P2P 暂存和 workspace 峰值，保持同一步的依赖与参数版本语义。若错位和空档的成本抵消容量收益，可沿用已验的交错 1F1B。<!-- source-family:SF-2024-ARXIV-2405-15362 -->

如果一条交错流水的首尾仍留下对称空隙，可以让同一组物理设备持有两份逻辑模型副本，按相反方向映射各自的 V 形 stage，再把本轮 micro-batches 分给两条轨迹。[BitPipe v1 的同步排程](https://arxiv.org/html/2410.19367v1)在所示偶数设备与微批布局中，用一条轨迹的工作填另一条的空隙。对应 stage 各自产生的梯度要在同一 optimizer iteration 内归并。某个 stage 的本地贡献备齐后，可以提前发起这对副本的 all-reduce，与其他 stage 尚未结束的计算重叠；所有必要归并完成才提交更新。P2P 激活往返、双份权重、激活峰值和跨副本梯度同步都要计入整步成本。微批形状、显存或链路条件不合时，保留原来已验的单向交错 1F1B，再比较总训练步时和峰值，而不单凭较短的理论空隙切换。<!-- source-family:SF-2024-ARXIV-2410-19367 -->

当跨节点专家通信已经和计算处在同一量级，只把模型切成更细的 chunks 还不够；要安排通信发生时恰好有不依赖它的计算可以推进。[DeepSeek-V3 首发报告 §3.2.1](https://github.com/deepseek-ai/DeepSeek-V3/blob/4c2fdb8f55e049553b9f4f1a3241f86d739c8cf8/DeepSeek_V3.pdf#page=12)中的 DualPipe 从流水线两端送入微批次，在设备上配对两个方向的前向和反向。它把 attention、专家 dispatch、MLP、专家 combine 分成可调度的操作，反向再拆输入梯度和权重梯度，把不阻塞前级的权重梯度放到可用空档；图 4 把阶段间通信、专家通信和计算放在同一时间线上，正文另说明如何配比分给通信和计算的 SM。依赖仍然存在：不能在收到本微批次的专家或相邻阶段结果之前推进它。表 2 的调度模型以两份参数驻留和略多峰值激活换取较小气泡；显存是否容得下、通信能否被另一方向的计算掩盖，都要用实际分片和共享资源争用验收，而不是由调度图承诺零开销。模型副本挤占容量、两向工作不平衡或重叠会拖慢关键计算时，1F1B 与较简单的交错仍合理。<!-- source-family:SF-2024-DEEPSEEK-V3-RELEASE -->

即使 micro-batch 数和 virtual stage 数不变，也不能只按 bubble 选时序。若浅层 chunk 很早产生激活，却等到更晚才完成反向，多份激活会在同一设备上叠成峰值，短 bubble 并不会缩短这段等待。另一种同步调度先重排各 chunk 合法的前向和反向次序，减少长寿命激活的同时驻留，再把适合重算的浅层激活留到反向前重建；若选择卸载，仍须在消费前取回，并与原有流水线通信争用带宽。[ChronosPipe 首版的受限对照](https://arxiv.org/html/2503.03182v1#S6.F9)中，在相同名义重算比例下，重排结合重算比 1F1B 留下更少激活；再加入卸载的整套配置进一步降低激活与模型状态占用，但吞吐略低于该基线。这是显存受限时的容量取舍，不是重排单项提速，也不证明完整训练同收敛。应把每个 chunk 的最后消费者、反向依赖、P2P 等待和回取截止点放在同一条时间线上；如果通信不能重叠、回取错过消费或重算推迟完整 step，原 1F1B 加本地 checkpoint 仍是合理选择。<!-- source-family:SF-2025-ARXIV-2503-03182 -->

## 分块、保存与重算怎样共同选择

排程固定后，选择卸载哪些激活，要看它们是否在同一时刻把显存推到峰值，而不只是看卸载总量。[PipeOffload v1 §2](https://arxiv.org/html/2503.01328v1#S2)优先考虑激活生存期较长的 stage；即使每个 micro-batch 的基本排程相同，不同的重叠时序也会改变各 stage 对峰值的贡献。按实际在途 micro-batches 检查驻留轨迹，并重新测量卸载后的峰值：如果某组激活在新峰值时仍驻留，就不能把它的字节算作该时刻的节省。回取必须赶在反向消费之前，主机缓冲、传输等待和完整 step 吞吐也要计入；赶不上或放不下时，保 GPU 驻留或改用重算。论文的整套排程加卸载对照不能分离固定排程下单独卸载的吞吐效果。<!-- source-family:SF-2025-ARXIV-2503-01328 -->

当长序列的主要计算落在无参数的 Attention 核，继续整层切 stage 会让这部分仍主导填充与排空；另一条同步分支把 pre-Attention、Attention 和 post-Attention 分开，在不同 stages 上交错执行不同 micro-batches 的 Attention，参数投影与残差依赖仍须按原顺序完成。为减少传输 Q/K/V，可以连同输入移动 QKV 投影参数，但这把通信改成输入、参数与输出的联合账单，并不等于无状态或零开销。配合两路 FILO 时，保留 Attention 所需状态、重算较便宜的前后算子，再分块执行 MLP 以减轻碎片；存活状态仍随 micro-batch 数增长，调度整除条件、同一步梯度提交与真实峰值缓冲都要核验。[受限长序列训练对照](https://arxiv.org/html/2507.00394v1)中，短序列或较慢互联不能完全覆盖新增通信，重算也会降低吞吐；合成定长、随 stage 扩大的 global batch 与少量计时迭代不证明全程收敛或任意规模收益。只有依赖、质量和总通信/重算成本通过真实 workload 验收才采用该分支，否则保留整层 GPipe/1F1B 与原 checkpointing。<!-- source-family:SF-2025-ARXIV-2507-00394 -->

序列长度差异还可在不切断样本身份的前提下进入1F1B：将超长因果序列切成有前后依赖的token块，把短序列按容量打包，再按stage选择保留哪些块内激活、哪些在反向重算。[InfiniPipe的受限v1](https://arxiv.org/html/2509.21275v1)用这一分工联合选择切片与重算，但长序列的后块仍依赖前块K/V，反向对前块的dKV也有自己的回收边界，checkpoint并未取消这些跨块状态；packing还必须保持各原样本的mask、位置与target归属。相似块数分组可减少局部等待，却增加多次填充/排空和规划开销，不能由受限cost model的最优解批准所有硬件或在线形状。样本/有效token的loss与梯度权重、RNG及最终optimizer提交应另作一致性验收，短程吞吐对照不证明同SGD或相同收敛。CPU规划、profile、打包、所有K/V与dKV驻留和传输、重算与独立质量回归均计费；依赖、容量或净收益不合时，保留完整样本的GPipe/1F1B、固定packing与较简单checkpoint，而不以更多切片默认获得免费并行。

<!-- source-family:SF-2025-ARXIV-2509-21275 -->

等长切片能限制在途激活，却不意味着各流水 stage 同样忙：同一因果序列的后片要读更多历史 K/V，持有短历史的 stage 可能已经在等通信。[SlimPipe 的受限分担](https://arxiv.org/pdf/2504.14519v1#page=6)让重载 stage 把当前位置的 Q 和可见前缀中的部分 K/V 交给轻载 stage，收回同一次 attention 的局部结果，与本地部分按 online softmax 的共同归一合并，而不是移动一整个层或平均两个已归一的输出。切片反向按前向的逆序安排；原切片的对应反向完成后才释放该部分 KV。引入远端分担时仍要单独验证 K/V 与 dKV 的最后消费者和梯度归属，不能从前向图推定反向协议。比较时须把 Q/K/V 与结果往返、预交换、缓冲和反向流量都放进同一次训练步；链路争用或搬运抵消所省等待时，保留本地因果 attention 和已经验证的流水排程。<!-- source-family:SF-2025-ARXIV-2504-14519 -->

保留还是重算还可以和“保留在哪里”共同选择，而不把每个stage的activation容量视为互不借用。若同一晶圆内die间带宽和远端DRAM支持足够，可先为各stage选择重算集，再把仍超容量stage的部分activation checkpoint放到有余量的Helper，联合安排两者位置、往返路径和原pipeline通信。[WATOS的受限规划](https://arxiv.org/html/2512.12279v1#S4.SS2)让Helper承担驻留而非替Sender训练，权重/梯度/optimizer等必须保存的状态仍先满足容量，不能由可重算activation推出任意model state都可删除。这样减少局部峰值压力，却把checkpoint寿命和带宽争用带进非相邻stage；运行时还须将micro-batch、层、参数版本与重算所需随机状态同保存/取回事件绑定，未取回不得消费或复用buffer。Planner中的DNN算子profile、DRAM与路径模型/ASTRA-sim只支持给定架构假设的候选排序，不是实片训练测量；GA可变换到其它配置也不保证有限搜索的全局最优，重算增加的FLOPs更不能当有效训练吞吐。所有profile/搜索、额外驻留、D2D/DRAM往返、重算及完整step/质量验证均计费；远端容量、争用模型或净迭代时间不合时，保每stage本地checkpoint、较少在途micro-batch和成熟1F1B，不由晶圆总memory尚有空闲批准零额外通信、无OOM或真实训练净速。<!-- source-family:SF-2025-ARXIV-2512-12279 -->

换掉本地 attention 实现后，错峰迁移 activation 的收益要重测：新实现既可能减少本地驻留，也会改变前后向能掩盖回取的时窗。[BPipe 复核的表 3](https://arxiv.org/html/2401.02088v1#S3.T3)在 4 节点 × 8 张 A100（每张 80 GiB，节点内 NVLink）上用 Megatron-LM 训练 GPT-3 96B，TP=4、PP=8、全局批量 128、序列长 2,048。两组都是从不开迁移、微批 1 换到开迁移、微批 2：仅重算 attention 时，MFU 从 34.0% 升到 45.8%，但两档分别走未融合和融合的 softmax 核；两档都用 FlashAttention 2 时，MFU 从 52.0% 变为 51.7%，未见净收益。这是不同可行配置的比较，不能单独归因于迁移。[按单 stage 耗时做的估算](https://arxiv.org/html/2401.02088v1#S4)省略流水通信、迁移和 optimizer 开销，只用于初筛，不是严格上界。换实现后，若两边都能跑，先在同一可行微批下比较迁移开关；再固定模型、硬件拓扑、序列长、全局批量和训练语义，比较开关两边各自的最佳可行配置。核对逐 stage 显存峰值、前后向耗时、迁出与回取的缓冲和等待，并计到 optimizer 更新完成。若显存不够、回取赶不上反向消费，或整步没有净收益，就回退到已验证的本地 attention 与 1F1B/checkpoint 配置。<!-- source-family:SF-2024-ARXIV-2401-02088 -->

当网络混合dense、MoE与MTP模块时，stage balance也不能只数Transformer层：MTP中的transformer计算与vocabulary loss可能有不同成本，可拆成独立调度单位，让不同VPP stage分配不同数量甚至零个普通层，并只重算较合算的MTP部分。这样改的是同步1F1B内部的partition和activation lifetime，不是去掉参数版本边界。[Ling 2.0的受限报告](https://arxiv.org/html/2510.22115v1#S5.SS2)支持这一异构分区，但单MoE stage对routing imbalance更敏感，增加VPP也未必有净收益。应从真实forward/backward、loss与通信profile共同选择分区，并校验同一步loss/梯度、低精度scale和重算状态；FP8减的是具体张量/缓存成本，不能把active参数少直接当吞吐快。Profile、调度粒度、驻留、通信与收敛回归均付费；不均衡、显存或净吞吐失配时，保留较粗且已验的1F1B分区与完整重算，不把局部40%提升外推成任意模型/硬件的保证。
<!-- source-family:SF-2025-ARXIV-2510-22115 -->

### Split-Backward 与低精度状态：Schedule 之外还有执行合同

普通 1F1B 将一个 micro-batch 的 backward 视为相对完整、按栈回收的动作；在 eager 执行下，这让 activation lifetime 与依赖次序较容易追踪。若为了填补空隙，把反向拆成尽早传播的输入梯度 `dI` 和可延后的权重梯度 `dW`，再以捕获图复用固定地址，逻辑 micro-batch 与物理 buffer 就不再天然一一对应。低精度训练还持有 `amax` 历史、scale、量化权重缓存等不在显式 tensor 边上的可变状态；单一顺序 token 无法证明所保留任务的身份与版本，可能错绑或过早释放 tape、错序或重复更新 scaling state，或在 optimizer 提交后消费旧缓存。

看一层标量乘法 `y=wx` 就能定位最早可回收时刻。设 `w=2`，微批 A 留下 `x=3`，上游梯度为 5。往上一段发出的输入梯度是 `2×5=10`，并不需要再读 x；但本层稍后还要算 `dW=3×5=15`。若一发完 10 就让微批 B 把同一槽位覆盖成 7，迟到的权重梯度将变成 35，地址和形状检查都能通过。调度器可以提前放行上一段，却要等本段最后一次读取，或安排等价的重算，才能收回这块存储。

因此这类 runtime 需要把四个合同分开：低精度 scale 更新的顺序；保留任务的逻辑身份与可重用物理槽的世代；参数提交版本与量化缓存版本；调用 stream 进入和离开捕获图的双向完成边界。`dI` 留下 `dW` 任务时，tape 仍归该 micro-batch 的逻辑身份所有，直到两类 consumer 均完成才可释放；optimizer commit 后旧权重缓存不能借相同地址冒充新版本。Checkpoint 保存持久数值状态，并在安静的更新边界重建进程内 graph、event 与槽位，而不是序列化旧地址。这样把吞吐优化从隐含栈次序变成可验证的状态转移，代价是世代检查、预留 buffer、额外显存和捕获 setup；静态 scale、即时 `dW` 或开销并非 launch 主导的 workload，仍可用更简单的 eager/full-backward 路径。

一项 exact-v1 实验在单节点 H800 PCIe / RTX 5880 Ada、短序列 `seq=256`、`microbatch=1` 的细粒度场景演示这种组合合同，并报告额外峰值显存与 setup 成本。其完整 step 收益混合了 split/full-backward、捕获与 gradient placement 等变化；只有局部消融能隔离其中一项，不能外推成“CUDA Graph 单项普遍加速”或长序列、多节点的训练结论。论文描述了实现和附属报告，但本次未核实可访问的代码 artifact，亦未独立复现。

当同一份未分片权重同时服务多个在途 micro-batch，**本次 `dW` 应以什么精度产生**和**谁把它累加到旧梯度**也要分别绑定。假设 A 的 forward 先开始、B 随后修改共享 `weight.grad_dtype`，等 A 的 `dW` 被调度，重读共享字段已不一定得到 A 的决定。[PyTorch 对 FSDP2 与 PP 的实现说明](https://docs.pytorch.org/devlogs/distributed/2026-12-14-weight-and-gradient-dtypes-fsdp2-pp/#5-custom-kernels-reading-grad_dtype-and-fusing-wgrad)要求需要按目标精度产出梯度的自定义算子在 forward 保存该读值；`None` 表示按计算精度产出、由后段按约定扩位，不是缺失记录。再看累加：完整 backward 若由 `AccumulateGrad` 写回，可配合约定复用旧缓冲；但 weight-only 的 `autograd.grad` 返回梯度而不调用它，必须由流水线另行加到旧和。如果算子仍清掉 `weight.grad`、等原累加器接回缓冲，就可能丢掉 A 之前已积累的贡献。TorchTitan 因此对带独立 weight-only 动作的调度关掉这条原地融合，并不禁止拆分反向。这样的回退可能增加梯度暂存或累加开销；当完整反向仍保留原累加责任时，也无需舍弃已验证的融合路径。<!-- source-family:SF-2026-PYTORCH-FSDP2-PP-WGRAD -->

上述 split-backward 仍可保持同步 optimizer step；下一节讨论跨更新边界的异步参数版本问题。

<!-- source-family:SF-2026-ARXIV-2609-23536 -->

## 异步 Pipeline：去掉 Bubble 会把成本移到参数版本

同步 GPipe / 1F1B 用 idle time 换取清晰的 step boundary：同一 logical step 的
micro-batches 看到可解释的参数版本。异步 schedule 让 stages 不等待整条 pipeline
完成便继续推进，可以缩小 fill/drain bubble，却使 forward、backward 与 optimizer
update 不再天然属于同一参数快照。

用两个标量层看版本为何重要：`y=w2*w1*x`、`loss=0.5*y²`，前向取 `x=w1=w2=1`，得到 `y=1` 和输出梯度 1。若反向时把 `w2` 换成 2，却继续使用旧输出梯度，给 `w1` 的梯度就是 2；原快照的梯度应为 1，全用新 `w2` 重做前向与反向则应为 4。这份混合梯度与前后两个完整快照都不符。异步方法必须明确接受哪种近似，或保留正确旧版本来完成相应反向。

如果第二层为这批输入保留 `w2=1`，即使新批次已用 `w2=2` 做前向，旧批次反向时仍能算出原来的梯度 1。[PipeDream 的跨批流水](https://www.microsoft.com/en-us/research/wp-content/uploads/2019/08/pipedream.pdf#page=7)让每个 stage 为在途批次留存前向用过的权重，等对应反向到来时再读取，这就是权重存档（weight stashing）。它保证同一批次在同一 stage 内前后向使用相同的权重版本，却不保证各 stage 在处理这批输入时已完成相同次数的更新。即使额外用 vertical sync 对齐各阶段计算梯度所用的版本，梯度仍可能应用到更新后的权重上。

可逆 stage 提供另一种异步选择。[PETRA](https://arxiv.org/html/2406.02052v1#S3.SS3)用后继 stage 在反向传来的输出估计和当前权重反求输入，再重建计算图。前向与反解用的权重可能相差多个更新，输入和梯度随之成为近似。可逆段因此少留历史激活与权重快照，反传仍须传输重建所需的激活，非可逆段仍需要缓冲或重算。作者在可逆图像骨干中比较精度和存储，不能从 Table 3 的状态估算推出训练墙钟或任意骨干收敛。比较时要同时观察版本差、不可逆段数量、额外通信和整步损失，精确反向仍可使用权重存档或同步计划。 <!-- source-family:SF-2024-ARXIV-2406-02052 -->

技术演进不应写成“异步取代同步”，而应保留约束迁移：

```text
synchronous GPipe / 1F1B
  -> 参数版本与恢复语义清晰
  -> 付出 fill / drain bubble

original PipeDream-style async
  -> stages 持续推进
  -> delay 随 stage / schedule 变化，需 weight stashing

constant one-step delay
  -> 把 variable staleness 约束为固定延迟
  -> 优化误差仍取决于 optimizer dynamics

optimizer-aware update + update-level correction
  -> 用前后两次 update 的差值补偿延迟
  -> 增加额外 model-sized state、噪声与 checkpoint 语义
```

2026 年的一项实验工作在 PipeDream-2BW 的固定一步 delay 下比较多种 optimizer，
观察到不同 optimizer 对 staleness 的敏感性明显不同，并提出 update-level
Error-Feedback correction。作者在 10B MoE、200B training tokens 的单一大规模设定中
报告与同步 baseline 相同的最终 validation loss；但论文没有给出端到端 wall-clock
实测，吞吐部分依赖通信完全重叠的 schedule model，而且更大 token budget、更多
模型结构与故障恢复仍未验证。

因此工程判断必须同时包含：

```text
schedule
x optimizer and its state
x correction state
x weight-version ownership
x checkpoint / replay boundary
x measured end-to-end throughput
```

当 bubble 的真实成本不高，或 reproducibility、恢复简单性和现有 runtime 成熟度更重要时，
同步 1F1B 仍是合理基线。只有固定 delay、optimizer 稳定性和端到端收益都经过目标 workload
验证后，异步分支才值得承担新增状态。

### 有界异步用多条反向流水填 Bubble，但不取消 Update Boundary

同步 1F1B 以 bubble 换来版本清楚，无此限制的异步计划则可能让 forward 与 backward 相隔多个参数版本。一个中间分支
把每条 pipeline 的第一 stage 限制为首次 backward 前最多接纳两份 batch，再交错多条不同方向的 pipeline 填补空隙。
该文把这份调度单元称为 mini-batch；“两份”不是本章同步 step 中的 `m`，也不是两次参数更新。已完成反向的 batch
累计达到阈值后，才归并梯度并在选定空隙提交 update，但不会先排空所有已经 forward 的任务：窗口边缘的任务仍可能在
forward/backward 之间跨过一次 update。这限制的是 mismatch，而不是恢复同步同快照。Scheduler 拥有多方向依赖与
readiness，optimizer 拥有参数提交边界，每份任务仍须记录所见版本，利用率不能通过模糊 weight ownership 获得。

这种有界异步可在论文设置中减少 bubble 并保持收敛，但会增加多 pipeline 状态、activation queue、调度证明与故障
恢复复杂度。论文声称的上界是一次参数更新，依赖完整准入、补空隙与累积协议；模型深度、网络拓扑或执行抖动变化后，
应重新核验协议能否保持，不能仅凭“两份”准入沿用上界或收益。需要严格复现、内存余量小或异常版本出现时，应回退
同步 1F1B。exact-v1 只支持论文披露的 GPT/BERT、硬件、训练预算和附录 schedule，不证明任意 pipeline 拓扑都能得到
相同利用率、同一 SGD 轨迹或收敛行为。

<!-- source-family:SF-2026-ARXIV-2605-29664 -->

### Runtime Variability 下由 Readiness 取得 Dispatch Authority

静态 1F1B 等 schedule 在设备同质、执行时间稳定时开销低且容易证明 bubble；runtime jitter、straggler 或动态 shape 出现后，计划时间不再等于任务真的可运行。readiness-driven runtime 让依赖已满足、buffer 已就绪的 micro-batch stage 进入 ready set，再由 dispatcher 选择执行，同时保留静态 schedule 作为正常路径与 fallback。

它可以绕开暂时阻塞并提高韧性，却引入 ready-state bookkeeping、额外队列、内存峰值和可能的公平性/确定性问题；错误 readiness 会破坏依赖或覆盖 activation。变异很小或严格复现优先时，静态计划仍更合适。exact-v1 只支持其披露 pipeline、variability injection、模型与硬件，不证明任意并行拓扑都降低 step tail 或保持同等内存上界。

<!-- source-family:SF-2026-ARXIV-2605-18750 -->

### 条件化机制分支与共存边界

不同异步计划可以共享一个执行要求：先确认每份micro-batch消费的参数版本，再判断允许的staleness，而不把更高并发度当作更新正确性的证据。具体限制随对应机制保留，章末Review notes只补充来源和审阅边界。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-07881:start -->
异步 Pipeline Parallel 允许相邻 stage 在有界 weight inconsistency 下继续推进，以减少同步 bubble；runtime 必须记录每个 microbatch 读取的 weight version，并用 staleness bound 决定接受、等待或回退同步 schedule。它用更复杂的版本状态和收敛风险换吞吐，不能把局部 bubble 降低外推成端到端训练收益。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-07881:end -->

## Boundary Communication 在传什么

若 stage boundary hidden states shape 为：

```text
[b,T,d_model]
```

Forward 发送 activations，backward 发送同 shape 的 gradients。每个 micro-batch、每个 boundary 都会发生一次方向相反的 point-to-point transfer。

Boundary bytes 取决于 dtype、sequence、micro-batch 和 partition location。将 boundary 放在特别大的 activation tensor 后面，可能让 PP communication 远高于按 layer 数平均的预期。

通信可以和相邻 stage compute 重叠，但 send/recv ordering 必须一致，否则容易 deadlock。

第 36 章的五层模型在这里可以直接用于定位：activation/gradient transfer 是语义，pipeline schedule 决定 message ordering，communication runtime 负责 send/recv 与 completion，transport 和 topology 决定实际路径。只看到 network bandwidth，无法解释 schedule ordering 或 buffer lifetime 导致的等待。

当序列与微批使 activation 边界流量显著大于参数流量时，另一条分支是让样本的 activation 留在计算设备，而按层把 weights 送到需要它的设备。参数与 gradient shard 仍有固定 owner；节点内用 broadcast/reduce 复用较快链路，节点间只交换所需权重与聚合梯度，并以额外 staging buffer 提前搬下一片。[一项受限拓扑对照](https://arxiv.org/html/2511.09741v1)将这条层级移动路径与纯 P2P weight ring、activation-passing 和全局分片通信区分开。它改变的是数据移动与存储位置，不取消 forward/backward 依赖、同一步参数版本与完整梯度归并；局部 owner 可更新也不自动证明任意异步 schedule 等价。原收益绑定长序列、整除分组、NVLink 加 10GbE 和最多24张 A800，不能把通信占比下降当全程收敛或任意 fabric 加速。权重预取、缓存峰值、同步及完整训练回归均付费；序列较短、参数较大、链路或 buffer 无余量时，保留固定 stage 的1F1B、原ZeRO/collective路径，不以少传activation批准免费并行或无损训练。

<!-- source-family:SF-2025-ARXIV-2511-09741 -->

<a id="跨地域-pipeline-需要同时调度路径优先级与成本"></a>

### 跨地域 Pipeline 的瓶颈可以在路径，也可以在依赖时序

在固定 stage 和微批依赖下，先区分传输仍在关键路径上，还是已经被计算覆盖。前者才值得评估调整通信资源，后者继续用静态调度可能更简单；如果路径不可控，还可尝试调整在途微批，但要把增加的 activation 驻留和每步提交约束一并验收。下面两条路径分别讨论这两个选择。

跨地域流水若能直接控制光路容量，还要区分阶段优先级和“再给这一条传输带宽是否会缩短一步”。有些通信已经被计算盖住，按字节数或路径忙闲扩容并不一定减少等待。[CBA 的模拟分支](https://arxiv.org/pdf/2512.20080v1)从上一轮的时序图定位前后向依赖下未被计算覆盖、确实推迟计算的通信空泡，再为下轮相应传输多配频隙；若已出现光路阻塞则退回较保守的分配，避免局部偏好耗尽其他路径。它以重复迭代的需求形状、可编程频隙和图诊断开销换反馈，不改变前后向依赖；NSFNET 上的模拟结果不是实机带宽或收敛证据，且不采用文内不一致的空泡百分比。负载改变、光路不可调或干扰无收益时，保留静态路径和普通重叠按 step 时间复验。<!-- source-family:SF-2025-ARXIV-2512-20080 -->

跨域延迟还可用额外在途micro-batch隐藏，而不只改网络路径：在同步1F1B中增加warmup forward，并调整依赖和非阻塞通信，使后续计算覆盖较长传输。[受限跨机房流水分支](https://arxiv.org/pdf/2510.12064v1)用更多activation驻留换重叠，增加量受HBM、micro-batch和原step提交边界共同约束，不能让通信未完成的状态提前消费。有限三机房910B/OTN/PFC条件下未见重传，不授任意WAN同可靠或光网必需；bubble下降也不等相同比例iteration加速。搜索sequence length即使固定total tokens仍会改变训练样本/上下文语义，模型尺寸口径与未披精度不能由系统倍率补齐。全部warmup/激活、profile/配置搜索、通信和独立训练质量均计费；容量、可靠传输或净step收益不合时保普通1F1B、较少在途与单区域执行，不由更多重叠批准同训练语义、零额外内存或跨域SLO。

<!-- source-family:SF-2025-ARXIV-2510-12064 -->

如果多个 DP 副本的流水还共用同一条 WAN 瓶颈，单个副本的空泡不一定要靠多驻留微批来填：可以错开不同副本的计算，使紧随其后的关键传输轮流获得链路，而不是同时各占一份。[ATLAS 的受限方案](https://arxiv.org/html/2411.14458v1#S4.SS4)先排除会超显存的在途任务，再按前后向依赖移开冲突时段。这样有时会把零碎等待变成较连续的空泡；已驻留少量推理权重、能估算 prompt 的 prefill 才可借用，并须在训练恢复前归还计算，生成阶段还要独立交接 KV。链路抖动、尾部延迟、额外驻留或交接成本抵消收益时，保留训练独占或简单静态分配；测试床和模拟不提供任意 WAN 的副本数、无干扰或推理 SLO。<!-- source-family:SF-2024-ARXIV-2411-14458 -->

### 跨层 KV 共享会改变 Pipeline 的真实 Stage Cost

按层数或静态 FLOPs 切 stage，在每层计算同构时合理；若模型引入 tail-first cross-layer KV sharing，后层复用前层状态会改变 per-layer Attention FLOPs、activation/KV boundary 与 memory pressure。Partitioner 必须对新 checkpoint 的依赖图重新 profile，再决定 stage placement；它不能把共享当作免费的 runtime cache。该分支以模型结构改动和跨层耦合换取更均衡 pipeline，既有 checkpoint 不可改或通信超过节省时，普通 layer-local KV 仍成立。`arXiv:2608.15943v1` 的 KV-Pipe 证据限作者模型与训练/推理设置，不证明通用 PP 加速。

<!-- source-family:SF-2026-ARXIV-2608-15943 -->

如果还沿长序列切 chunk，单块总成本相等也不保证 1F1B 的稳态槽一样长。设同一 stage 两块的前／后向时间分别为 `(8, 2)` 与 `(2, 8)`，两块各花 10 个时间单位；但稳态槽配对的是不同 chunk 的前向与反向，分别取该 stage 的前向峰值和反向峰值，得到的上界是 `8 + 8 = 16`，不是 10。这是保守槽上界，并不是每次实际配对都会撞到峰值。各块的前后向近似成比例时，均衡总成本仍是合理近似；稀疏索引、混合注意力或 stage 组成使峰值错位后，就值得按 stage 与方向分别量成本，再以最慢 stage 的槽上界为目标选分割。[PanPipe §3.3–3.5](https://arxiv.org/html/2612.40826v1#S3.SS4) 的受限对照支持这个取舍。<!-- source-family:SF-2026-ARXIV-2612-40826 -->

这种分割多付 profile 和求解成本，且需满足 tile 对齐、最小块长和活跃激活预算。估计失配、跨阶段通信不可忽略或实现不能保住序列依赖时，应重新测量实际迭代，必要时回到均匀切块；算子成本模型不替代消息到达、激活驻留和梯度完成的检查。

## Pipeline Boundary 不一定只传 Activation

线性递归或 attention–recurrence hybrid 模型把长序列切成 chunk 后，还必须显式传播 recurrence boundary state 及其 gradient。chunk 长度因此同时影响计算平衡、state lifetime 和依赖深度；均匀切分可能让 attention 与 recurrence 阶段失衡。该分支扩展了传统 stage pipeline，但收益绑定模型结构和序列长度。

设递推为 `h_t=2h_{t−1}+x_t`，两块各处理一步，`h₀=0`，输入依次是 3 和 1，损失只取末状态。第一块把 `h₁=3` 送到第二块，后者才能算出 `h₂=7`。反向还要把 `∂h₂/∂h₁=2` 送回来，第一块才知道 `x₁` 的梯度为 2。若只传前向数值并在边界断开梯度，末状态仍是 7，第一块却收不到这项监督。把长样本切成两块执行，与把它当成两个独立训练样本，差别就在这两条边上。

<!-- source-family: arxiv:2608.06838v1; daily-trace: papers/2026/08/10/README.md; semantic-body-binding: sequence-pipeline-recurrence-boundary-state -->

## Stage Balance 比平均 Layer 数更重要

不同 layers 成本可能不同：

- Embedding 与 vocabulary projection。
- Dense Attention 与 sliding/local Attention。
- Dense MLP 与 MoE。
- 不同 hidden size 或 multimodal blocks。
- Activation recomputation policy。

Pipeline steady-state throughput 由最慢 stage 限制。应共同平衡：

```text
forward time
backward time
parameter / optimizer memory
activation peak
boundary bytes
```

平均切 `L/p` 层只是初始估算。实际 partition 需要 profile per-layer cost，并为 embedding/loss 等特殊模块留出预算。

只用等成本的 Transformer 层做流水压测，会跳过真实模型的特殊 stage。完整模型应纳入 embedding、末端词表投影、各 stage 的副本数与同步开销，并在目标链路时延下重新比较时序。[SWARM 修订版的完整模型对照](https://arxiv.org/html/2301.11913v2#S4.SS2)在 16 个 V100-PCIe worker 上加入共享层、embedding 和只做词表投影的末端 stage。该配置中，注入额外链路时延后，随机连线的流水比 GPipe 和 1F1B 用时更短，同机架无注入时排序反转，ZeRO-Offload 在两种条件下的前后向用时都较短。表中的前后向时间与梯度归约分开列出，部署时需把两者放回同一训练步并验收目标质量。链路稳定、stage 费用已知时，固定流水仍易于安排和验证。<!-- source-family:SF-2023-ARXIV-2301-11913 -->

如果编码器或专家本来有互不依赖的分支，把所有 stage 排成一条链会引入额外等待。[GraphPipe 的受限做法](https://arxiv.org/html/2406.17145v1)保留由算子依赖构成的阶段图，将各 stage 放到互不重叠的设备组。静态计划沿依赖边安排前向和反向，独立分支可重叠执行，合流处等待所需输入。这样可以消除线性化引入的串行等待，跨边传输和激活仍占容量。需用实际算子时延、共享链路与最晚消费时间共同比较。模型接近线性、分支负载偏斜或静态计划很快过期时，顺序切分仍易部署和验证。 <!-- source-family:SF-2024-ARXIV-2406-17145 -->

词表很大时，末端的输出投影和 loss 可能比再分一两层 Transformer 更值得单独切分。词表较小、末端有余量时，让末端 stage 消费完整 hidden 就最简单；同一 stage 内的 vocab TP 也不改其它流水阶段。[词表沿 pipeline 并行的受限方案](https://arxiv.org/html/2411.05288v1#S5)把不同词表段放到多个已有流水设备，并在最后一层 Transformer 的 forward 与 backward 之间安排输出层必要的前向和 hidden 梯度 passes。各段先处理自己的 logits 和正规化统计，再汇总全词表 softmax 所需的量与传回 hidden 的梯度，不能以局部 softmax 代替全词表损失。能延期的是不再为该 microbatch 的上游反向所需的权重梯度，仍须在更新前完成。

这样减少的是末端负载集中，不是词表层从关键路径消失。通信栅栏减少的方案还要多做部分计算；更多激活驻留、跨设备通信、全局 loss 对齐和权重绑定都要进入同一计划。作者的 GPT 类模型和固定互连对照不证明任意词表或 tied 权重布局都提速；末端压力量小、通信盖不住或等价测试失败时，应保普通末端 stage 或 stage 内 TP。<!-- source-family:SF-2024-ARXIV-2411-05288 -->

## 一个不平衡小例子

假设 4 stages 的单 micro-batch compute time：

```text
[10, 10, 18, 10] ms
```

即使 fill/drain bubble 很小，steady-state cadence 仍受 18 ms stage 限制。其他 stages 每轮可能等待约 8 ms。

将一个 expensive layer 从 Stage 3 移到 Stage 4，若变成：

```text
[10, 10, 14, 14] ms
```

在同样的纯前向假设下，首次填充仍需 48 ms；八份微批的总时长从 `48+7×18=174 ms` 降到 `48+7×14=146 ms`。若只有一份，挪层没有缩短任何时间；若新切口每份额外暴露 4 ms 串行等待并落在原本 14 ms 的慢侧，稳态优势也就消失了。这个例子说明排程不能替代分区平衡，分区也要连同切口一起测。

数据留在不同设备时，stage分配还会决定哪些样本从哪个入口进入模型，而不只决定最慢设备的节拍：可轮转本地承担的stage，让各设备在指定阶段先处理自己的原样本，再把派生activation交给后级。[受限云边端分支](https://arxiv.org/html/2511.09025v1#S4)把partition与数据来源支持共同纳入训练协议，却不因轮转就恢复IID、同一SGD轨迹或隐私；输入不外送仍可能暴露activation、gradient和派生features。原版资源式的单位/不等号冲突与DQN软惩罚不能替可行计划认证，周期weight备份也不等一致checkpoint。应共同保存本地样本/权重、stage轮次与版本、跨界状态及最终提交身份，完整调度、搬运、备份/重算与质量回归均计费。Jetson局部原型和CARLA任务不授实车安全或完整deadline；人口、计划或恢复资格不合时，保固定已验分区、明确数据采样与一致checkpoint/原controller，不由较高吞吐或较短恢复自签无损、隐私和生产可用。
<!-- source-family:SF-2025-ARXIV-2511-09025 -->

把层切细会扩大可平衡的stage组合，也会让逐候选测量与搜索成本迅速增加，因此profile粒度和执行粒度不必始终相同。可以先保留重复module与非重复部分的结构，再对候选连续stage和同构device mesh去除重复测量，复用等价stage–mesh的计算、边界通信与memory画像，让细粒度partition不必为每处重复结构重新付一次准备费。等价仍取决于算子/shape、精度、重算和设备/链路条件；结构同名不授权跨环境复用，最终计划也须同时检查额外在途micro-batches的activation峰值和慢链路暴露时间。[受限v1设计](https://arxiv.org/html/2509.24859v1#S5)支持这条准备成本分工，但其warmup与DP公式内部不齐，不能据此签发完整最优调度；所报异构环境还包含以A100降频限存模拟V100，局部step计时不证明原生混合卡或长程收敛。Profile、剪枝/搜索、编译、重算与状态驻留都计费；结构、画像或净收益失效时，重新测量或保留较粗切层及成熟1F1B，而不是把复用称为零成本。

<!-- source-family:SF-2025-ARXIV-2509-24859 -->

即使GPU型号相同，静态profile也不等于持续运行时的stage成本：进排风位置、功率和温度导致的降频，可让原本等量的stage成为慢侧。可以先按实测热态分组，再把较重模块或少量层移给较冷的stage，但切层是离散的，降低温差不等于缩短完整step。[有限训练对照](https://arxiv.org/html/2509.10371v1#S6)在TP4、每节点两个stage且关闭DP时，80层/4stage的19/21分配改善效率，96层/8stage的11/13分配却在缩小温差时降低效率；这不是同SKU一律应非均匀切层的结论。应把完整step、暴露通信、memory峰值与稳定热态共同复测，计入telemetry、重排和状态迁移成本；原实验不证明在线重配置、硬件寿命或Serving SLO。热态变化、粗粒度切层或净收益不合时，保留固定已验分区与较简单placement，把设备健康/机箱散热交给平台处理，不以更均匀的温度替代训练吞吐和正确性验收。

<!-- source-family:SF-2025-ARXIV-2509-10371 -->

样本分配也可能制造等待，即使每个 micro-batch 的 packed total length 相同。EoD 阻断跨 document attention 后，可见 token 对的数量随内部 document 长度组成变化；若 backend 真正消费这种 block/sparse 可见性，长文档较多的样本会比相同 shape 的短文档组合更贵，dense mask 本身却不保证计算量减少。可按 subsequence 长度估计成本，重新分配完整样本以平衡各 rank，而不改全局训练人口、EoD 语义或 optimizer accumulation 提交。[有限训练说明](https://arxiv.org/html/2512.24157v1)只支持这个 attention-aware 调度入口，没有隔离该项的定量收益；统计、重排和 backend 校准仍付费。profile 未显示差异或重排成本更高时，保留固定 token 分配；layer partition、router balance 和运行时 readiness 仍各自负责原有压力。<!-- source-family:SF-2026-ARXIV-2512-24157 -->

同构 profile 选出的 expert 并行度，也不一定能直接带入异构 pipeline。可在各设备和链路上先测 dense/expert 计算、dispatch/combine、router 负载及 activation/optimizer 容量，再让 stage 层数、设备分配、expert tensor/parallel 度与 recompute 共同决定候选 step 计划。较快 stage 不必与较慢 stage 分同样层数，较大 expert group 也可能让跨类型通信抵消计算节省；成本模型应区分已重叠与暴露通信，不能重复加总。最终 layer/device/process mesh 与重计算策略必须一起 materialize，planner 只提供候选，不改变训练 batch、routing 语义或完整 step 提交。

这是校准窗口内的离线分支，不是在线适应保证。HAPMoE 的受限异构 MoE 对照支持联合计划与非均匀分区，却用 warmup、memory/router instrumentation 和搜索换较少 steady-state 等待；pruning 也可能错过模型外候选。路由持续改变、网络争用或设备失效会使原 profile 过期，短 search time 不能消去重新校准成本，作者没有验证动态重配置。收益不足或状态无法一致 materialize 时，保留同构子组、固定 EP 与成熟 1F1B，在实际 step time、峰值 memory 和任务/收敛合同上重新验收，而不是用低预测误差证明生产最优。[必要机制与反证](https://arxiv.org/html/2609.39350v1)。<!-- source-family:SF-2026-ARXIV-2609-39350 -->

还不必先假定所有可用GPU都参与：跨地域异构环境中，把active subset、连续层划分和stage顺序一起搜索，可能比在固定全员集合内平衡更合理；额外慢卡或弱链路会增加等待，较低active功率也未必降低整轮能耗。[受限联合规划](https://arxiv.org/html/2610.26178v1#S4)以profiled compute/双向链路、memory近似和idle/active功率提出time–energy候选，最优只相对于所选模型与搜索域。真实短程对照的基线强制全卡，不能把差额全归搜索器；未选设备、host、网络和机房成本也不能由active-pipeline能量自动消失。Profiling、subset搜索、部署/恢复和独立step/质量验收都付费；模型过期、状态容量或净费用不合时，保留同构子组、固定stage与成熟1F1B，不由少用卡或低预测代价认证长期收敛与全系统节能。<!-- source-family:SF-2026-ARXIV-2610-26178 -->

层数的离散粒度仍可能无法平衡多条完整 pipeline 副本，此时可让副本使用不同 local batch，再联合调整 stage；micro-batch 数成为比切层更细的负载旋钮。不同 TP/DP 切分的梯度必须按真实参数坐标分块、重组与融合，不能按物理 buffer 形状直接 AllReduce；不同样本数的权重、总 batch 和 accumulation 提交是另须验证的统计合同。[受限异构训练研究](https://arxiv.org/html/2610.22035v1)使用三阶段 heuristic 而非全局最优，核心描述未闭合所有不等 batch 的归一与 overshoot，短程 training loss 接近也不证明 exact SGD 或 heldout 等价。Profiling、搜索、重组通信和重算都付费；收益或统计身份未验收时，同构子组、统一 batch 与既有 1F1B 仍更稳妥。<!-- source-family:SF-2026-ARXIV-2610-22035 -->

## Tied Weights 与跨 Stage 依赖

Input embedding 和 output projection 可能 weight-tied，却位于第一和最后 stage。系统需要在初始化、gradient reduction、optimizer step 和 checkpoint 中维持同一逻辑参数。

如果维持这份共享参数的梯度归约要经过慢链路，也可以从训练开始就不绑定：首段输入嵌入和末段输出投影各有一套独立参数。[Persimmon-8B 的设计说明](https://www.adept.ai/blog/persimmon-8b/#model-details)明确用这个取舍避开跨 stage 的共享梯度同步，并没有省掉末段词表投影。代价是保存两份独立逻辑参数及其训练和 checkpoint 状态；常规 TP/DP 归约仍由原并行布局决定。拆绑改变了模型参数化，不是纯调度操作；没有等条件的绑定与拆绑对照，不能把系统吞吐归因于拆绑，模型质量、逐卡驻留和推理成本也须重新验收。<!-- source-family:SF-2023-ADEPT-PERSIMMON-8B -->

类似的跨 stage shared parameters、skip connections 或 multimodal branches 都会破坏简单链式假设。Pipeline framework 必须显式表达这些依赖，不能仅按 layer index 推断。

## PP、TP 与 DP 怎样组合

常见 rank grid：

```text
TP inside each stage
PP across stage depth
DP across full pipeline replicas
```

一个完整 model replica 由 `TP * PP` ranks 组成；`D` 组 replicas 再处理不同 data。Global batch 仍由 `B_micro`、`m` 和 `D` 定义。

TP collective 高频，常放节点内；PP boundary messages 较少，常跨节点。这是经验起点，具体 topology 和 activation bytes 仍需 profile。

## Pipeline Parallel 没有解决什么

- 单个 layer 太大：需要 TP。
- DP optimizer-state duplication：需要 ZeRO/FSDP。
- 长 sequence activation/Attention：可能需要 CP/recompute。
- MoE expert placement：需要 EP。
- Data input 或 storage bottleneck：PP 不直接处理。

PP 也不会自动提高模型质量。它只改变同一 forward/backward graph 的设备执行方式。

## Checkpoint 与 Failure

每个 stage 只持有部分 layers。Checkpoint manifest 必须记录 layer/chunk 到 rank 的 global mapping，并在 PP degree 改变时支持 reshard。

任一 stage failure 都会让整个 pipeline 停止。部分 stage 的最新 tensors 不能与其他 stage 的旧 step 混合。异步 checkpoint 还要保证 snapshot 对所有 stages 和 optimizer state 属于同一 logical step。

固定stage映射的全线停止，也可在每个stage仍有可信参数副本时缩小为局部流恢复：为microbatch保留源/目标、实际经过的路径与所用activation和gradient，前向失联时另选下一stage的存活节点，反向缺段时从仍存活的前驱重做所缺forward，再接已保存的下游gradient。[受限flow分支](https://arxiv.org/html/2509.21221v1#S5)据此避免总是重做整条pipeline，但超时只形成故障怀疑，新节点必须取得同一stage/迭代的参数，聚合与下一轮接纳仍需共同更新边界；这些约束不等于已经证明任意消息重复或丢失下的exactly-once与同SGD轨迹。它用冗余stage容量、路径/中间态驻留、探测协调与部分重算换较小停顿，局部路由cost也只是代理，不提供全局最优或真实WAN预算保证。任一stage已无可信副本、参数/批次身份不合或恢复支持不足时，仍应停止并回committed checkpoint；不把fail-stop恢复延伸为恶意worker安全或任意故障可继续。

<!-- source-family:SF-2025-ARXIV-2509-21221 -->

若剩余节点已无法维持原 stage 映射，但仍保有完整且一致的训练状态，可以改用预先生成、逻辑等价而切层不同的流水模板。[Oobleck v1 §5–6](https://arxiv.org/html/2309.08125v1#S5)从存活副本按层补齐缺失状态，再为新拓扑分配微批；恢复更新前，参数和优化器状态必须对齐到同一逻辑步。模板覆盖依赖同质节点、模板支持的可用节点规模和足够的完整副本；要容忍最多 `f` 个节点同时失效，至少需要 `f+1` 个逻辑副本。保持原 global batch 还要求[在新布局下能按整数个微批分配](https://arxiv.org/html/2309.08125v1#S4.SS2.SSS2)，不保证保住在途工作或复现原训练轨迹。副本冗余、状态拷贝、模板重配和重算都要计入成本；状态不齐或新布局不满足恢复条件时，停止并回退到一致的持久 checkpoint。<!-- source-family:SF-2023-ARXIV-2309-08125 -->

Stage 仍在线也不等于计算正确：不可信 worker 可以返回形状合法却被扰动的 activation 或 gradient。一个受限分支在 forward/backward 的 stage 边界设置可信 verifier，以诚实 warm-up 建立统计基线，再用 EMA 与幅度、范数、符号或分布变化形成异常 sensor。被标记的样本不更新基线；上游异常可能污染后续 stage，因而 cascade 处理应暂停受污染统计的更新，不能把每个下游报警都归因为该 worker 作恶。它补充的是边界观测与隔离反馈，不改变 pipeline 的依赖语义。

这个受限 sensor 路径要求首尾 stage 可信、每个 stage 的恶意 worker 少于一半，并以诚实 warm-up 建立基线；还要定义阈值及 worker 归责策略。漂移与共谋会破坏这些前提，某些梯度符号攻击在作者实验中甚至没有被召回。隔离前应保留 stage、step、方向与上游事件关联，必要时重新计算或回退可信 worker，而不是由一次异常直接认证训练正确。[SENTINEL v1 §2–3、§5 Tables 1–3](https://arxiv.org/html/2603.03592v1)支持这个受限分支及其漏检，不提供完整密码学验证或任意去中心化训练的安全保证。<!-- source-family:SF-2026-ARXIV-2603-03592 -->

## 工程验证

至少测量：

- Per-stage forward/backward time 与 idle fraction。
- Warm-up/steady/drain timeline。
- Outstanding activations 和 peak memory。
- Boundary send/recv bytes 与 duration。
- Micro-batch size 对 GEMM efficiency 的影响。
- Pipeline loss 与未切分 reference 的短程一致性。
- Same-layout resume 和 PP reshard/convert。

单一 aggregate GPU utilization 无法定位是 bubble、stage imbalance 还是 communication wait。

### Schedule Abstraction 要先证明依赖合法，再比较 Bubble

手工枚举 1F1B/interleaving 在拓扑固定时清楚；stage、micro-batch 与资源约束组合增多后，可用统一 schedule representation 生成候选，并以依赖公式、表格或 simulator 检查合法性，再比较 bubble、memory 和 communication。收益是扩大设计空间，代价是 abstraction/simulator fidelity；生产发布仍须真实 workload 验证，简单拓扑保留手写 schedule。<!-- source-family:SF-2026-ARXIV-2605-24006 --> exact-v1 §III–IV 支持 schedule abstraction，§V simulator 结果不证明真实集群收益。

排程也会因训练目标改变而少掉一条依赖。若已有主干完全冻结，每个提前出口只读取本 stage 的中间表示，并用自己的损失独立更新，出口的反传就不必等待下一 stage 发回输入梯度。[EE-Tuning 首版 §2.2、图 3](https://arxiv.org/html/2402.00518v1#S2.F3)在这个条件下只保留 stage 间的前向激活传输；主干前向、本地出口的激活和反传，以及其他并行组所需的同步仍要计费。它省掉的是这条训练路径的跨 stage 反向依赖，不保证通信被掩盖，也不使浅层解码等价于完整深度。解冻主干或引入需要跨 stage 传梯度的损失时，须恢复相应的反向依赖，再比较排程。

合法排程还要决定一次参数重建服务多少个微批。交错 1F1B 可以尽早回收激活；与 FSDP 组合时，如果同层微批的计算彼此隔开，参数回收后就可能再次 all-gather。[ZeroPP 首版 §3](https://arxiv.org/html/2402.03791v1#S3)把每次迭代分成最多 `U` 个微批的连续调度单元：同一 stage 在单元内让多个微批复用已重建的参数，先推进阻塞相邻 stage 的输入梯度，把已就绪的权重梯度安排到空档，待单元的消费者都完成后再回收对应激活。固定迭代微批数与分片方式时，增大 `U` 通常可减少重建轮次，却容许更多激活同时驻留；缩小 `U` 可约束在途激活，却会多付调度单元的填充和排空。参数缓冲和跨节点通信仍占资源，依赖合法不保证通信被计算掩盖。应按实际链路测整步耗时和峰值；复用收益不足或显存不合时，保留较小单元或已验的 1F1B。<!-- source-family:SF-2024-ARXIV-2402-03791 -->

当流水线跨越高延迟或共享带宽的链路时，合法的计算顺序还不足以决定何时能继续执行：多个待发activation/gradient会竞争同一传输窗口，接收尚未就绪也会把等待传回发送端。可把计算块、消息的链路占用与到达延迟一起放进依赖调度，再将所得顺序降成匹配的非阻塞send/recv计划；输入梯度与权重梯度分离时，DP同步还须等待对应累积人口的权重梯度完成，ZeRO参数恢复则必须早于消费它的forward。[一条受限跨数据中心分支](https://arxiv.org/html/2507.00217v1)用约束求解或分块贪心选择计划，再提前发布匹配receive以减轻rendezvous等待，但模型中的带宽窗口与profile只给候选，不证明真实链路没有排队、控制握手或故障。其同质集群延迟注入、最小迭代时间和放宽batch/activation预算的结果，也不能签发异构WAN、完整训练收敛或生产最优；更多在途任务以buffer和存活状态换重叠，重计算未必划算。Profiling、求解、通信编排、额外buffer及重校准均计费；网络/内存估计过期或消息依赖无法验证时，保留固定1F1B/原通信次序、保守预算与完整step检查点恢复，而不以较少bubble越过参数版本和实际完成边界。
<!-- source-family:SF-2025-ARXIV-2507-00217 -->

Diffusion backbone 的 skip connection 会让“按连续层平均切分”产生跨 stage 回传：计算量看似均匀，通信和 activation lifetime 却被隐藏依赖放大。Planner 应先把 skip-connected layers 的 colocate constraint 纳入依赖图，再联合求解 partition 与 schedule，最后用真实 profile 校准 tuner。依赖合法性由 graph owner 判断，性能模型只负责排序候选，不能为了降低 bubble 改写计算图语义。

强制 colocate 可能反过来造成 compute imbalance，ILP/DP 求解成本也会随模型和拓扑增长。作者结果只绑定受测 diffusion transformer 与集群配置；普通 transformer 或高速互联下，连续切分与手工 schedule 仍可能更便宜、更易验证。

<!-- semantic-body-binding:SF-2026-ARXIV-2606.19163 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-25451:start -->
多模态训练还会同时包含 encoder、LLM 与 generator；若把三者简单串行，非 LLM 组件的 activation lifetime 随 micro-batch 数增长。一个 nested pipeline 分支把 encoder/generator 工作嵌入 LLM stage flow，用全局 operator table 保留 micro-batch dependency 和参数版本，使两类 activation memory 保持有界。Scheduler 可以生成计划，executor 仍必须拒绝违反数据依赖的重叠。

它以 readiness tracking、stage balance、边界通信和更复杂恢复换取显存；估时或依赖错误会覆盖 activation、制造新 bubble，甚至让 micro-batch 看到不一致权重。验证失败时应回退顺序 encoder→LLM→generator 或已经证明合法的 GPipe/1F1B。当前 artifact 未披露完整硬件、精度、拓扑和 tail SLO，不能把作者加速比写成通用结论。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-25451:end -->

## 改变精确求值与更新目标的替代分支

前面的micro-batch调度保留精确层依赖，只把不同样本的工作交错；另一条[数值求解分支](https://arxiv.org/html/2601.09026v1)则把residual depth看成离散时间轴，用MGRIT的局部并行relaxation与coarse-grid串行correction近似activation，再近似backward。它改变的是状态和梯度的求解精度，不是更好的普通PP schedule。受测neural-ODE变体还把中间层步长设为$1/L$，首尾buffer保持串行与原步长；这改变模型，不能直接把原checkpoint当作等价执行。<!-- source-family:SF-2026-ARXIV-2601-09026 -->

近似误差会使训练停滞或偏离，因而迭代次数与 residual 检查进入训练状态：误差升高时增加 solve iterations，必要时切回 exact serial forward/backward；fine/coarse evaluation 的 dropout mask 也必须一致。它增加 correction、通信和误差控制成本，浅模型或少设备时可能比串行慢，深度与 coarse 配置也改变质量取舍。作者部分 GPU 扩展实验同时扩大 batch，不能把该速度曲线当作等 global-batch 收益，局部恢复结果也不证明任意模型“同精度”。不满足模型、精度或预算条件时，保留精确 PP 与串行基线。

还有一种选择不近似每一层的求值，而是允许某个 micro-batch 不经过部分 stages。资源不足或链路很慢时，绕开一个 stage 能省该微批的计算与相应传输，但其梯度也不再流经这个 stage；同样的 global batch size 不再代表每份参数都消费了相同的样本。相比之下，故障时把同一 stage 搬到副本，仍执行原层和依赖，属于保留计算图的执行替换。

[SkipPipe 首版](https://arxiv.org/html/2502.19913v1#S3)把每个微批的路径纳入同步迭代计划，保留承担关键层的起始 stage，并限制换序和各 stage 的跳过次数，以控制曝光偏斜。记录路径和曝光只是为了让训练可诊断，不证明梯度等价或收敛。应把规划、额外跨 stage 传输、同步和恢复算进完整 step，并以部署时的完整模型做同预算质量对照。论文的部分逻辑节点共置，同一图里的流水计时不含 DP 聚合，另组模型的 validation loss 不能补成等质量的端到端收益。若必须保持满图训练语义或差额验收不通过，继续使用完整 stage 路径和已经验证的 1F1B。

另一条实验分支用局部目标解除全局 backprop update locking，使多个 chunk 并发更新。它减少等待，却引入 objective mismatch、跨 chunk representation drift 和新的 recovery state；大规模精确训练仍以全局 BP 为基线。只有局部目标经过收敛与下游验证时，才把并发更新当可接受近似。

<!-- source-family: arxiv:2608.07974v1; daily-trace: papers/2026/08/11/README.md; semantic-body-binding: local-objective-unlocks-pipeline-updates -->

局部蒸馏说明了为什么有些块真的可以独立更新。[Pipe-BD 的教师接力](https://arxiv.org/html/2301.12443v1#S4)让每个学生块输入前一教师块的激活，学习逼近当前教师块的输出；给下一设备转发的仍是教师激活，不是刚更新的学生输出，也不是全网反向梯度。这样各学生块完成自己的反传便可更新，不必等上游学生的新权重。但下一份输入仍要等教师送达，拼回完整模型后的质量也要另验；教师前向、激活驻留和通信、最慢块及整网验证都还在。若任务必须让每层共同拟合同一个端到端目标，精确流水线和全局反传仍是基线。

## 本章在知识树中的位置

```text
deep-model capacity bottleneck
-> layer / chunk partition
-> micro-batch schedule
-> Pipeline Parallel
-> TP x PP x DP runtime
-> Megatron process groups
```

本章只负责 layer depth 与 schedule。第 39 章转向 DP state redundancy，第 40 章再把 PP 与 TP、DP、CP、EP 组合。

在 Scheduling 横线上，本章按训练 dependency graph 分配 micro-batch execution slots；第 46、56 章把相同的有限执行机会问题改写为在线 token admission 与 iteration scheduling。两者属于 scheduling principle reuse，但训练 bubble 与在线 SLO 不是同一个目标函数。

## 从机制演进到系统设计

Pipeline Parallel 从固定 stage 与同步 microbatch schedule 出发，因为它最容易保持 forward/backward 依赖；层成本、异构链路或动态 workload 变化后，stage balance、schedule 和 activation movement 需要联合优化。runtime 可以重排 microbatch，却不能改变 global batch、loss weighting 或 tied-weight consistency。

更动态的 pipeline 降低 bubble，却增加 schedule state、跨 stage failure、activation pressure 和可复现性成本。模型较小、stage 稳定或通信主导时，固定 1F1B/GPipe 仍更可靠；任何 source-specific schedule 都必须在相同训练语义和收敛合同下比较。

## 自检问题

1. Layer partition 为什么解决 capacity 却不自动解决 utilization？
2. `B_global=B_micro*m*D` 中 `m` 为什么不是 optimizer steps？
3. `p=4,m=8` 与 `m=32` 的理想 bubble 有何差异？
4. GPipe 与 1F1B 怎样改变 activation lifetime？
5. Interleaving 为什么会增加 messages 和 schedule state？
6. Stage boundary 的 activation/gradient shape 怎样决定通信？
7. 为什么平均 layer 数不能保证 stage balance？
8. Tied embedding 为什么产生跨 stage 状态约束？
9. PP、TP 和 ZeRO 分别没有解决对方的什么问题？
10. 为什么 pipeline checkpoint 必须记录 global layer mapping？

## 小结

Pipeline Parallel 沿模型深度分散 layers 和训练状态，再用 micro-batches 让多个 stages 并行工作。Bubble、activation lifetime、boundary communication、stage imbalance 与 runtime variability 决定 capacity 收益能否转化为吞吐。

GPipe、1F1B 与 interleaving 是不同静态 schedule 选择；readiness-driven dispatch 则是在变异出现时接管有限调度权的分支。它们改变时间线、memory 与 communication，并需要 checkpoint、dependency 和 parameter-version semantics 配套。

切开模型深度后，一份 data-parallel 副本里的训练状态仍可能在其他副本里重复。[第39章](./39-zero.md)接手的是同一参数坐标的 optimizer、gradient 和 weight 该由谁存，而不是再把 `mb1` 切成更多段。

## Review notes

- [SkipPipe v1](https://arxiv.org/html/2502.19913v1#S3) §2–3、§4 Figs. 3–4，仅采用“逐微批改变 stage 路径”与保持同一训练图的区别。逻辑节点流水计时、完整模型 loss 和生产训练净收益不得互相替代，未复现。见 [2025-03-01 Daily](../../papers/2025/03/01/README.md)。

- `SF-2025-ARXIV-2511-09741` — Daily2025-11-15补Nov14；exact-v1 Methodology/Theoretical Analysis、Experiments/Table2–4与ablation必要，2+2+2=6，固定owner＋层级weight-passing替代分支缺口深入。保整除/同step参数gradient、24A800/NVLink＋10GbE/FP16/4K–16K、微批与checkpoint差别、统计次数未披露和全费，不授任意fabric/规模或收敛保证。未核代码/复现；实际PRE/保存/POST以本日canonical及sole review为准。

- `SF-2025-ARXIV-2510-12064` — Herschel，Daily2025-10-16补Oct15；消费Cicero R18 official exact-v1 PDF II-B/III/IV首次必要，2+2+2=6，仅extra warmup/改1F1B/非阻塞通信与activation容量差额。保64×910B/TP8PP8/三DC/OTN-PFC、有限无重传非任意WAN、固定tokens改seq非同语义、72B/70B冲突/precision未披及全费，不授bubble等比例step或通用可靠。未第二Methods/代码/复现；PRE/SAVE/selfread/solePOST只canonical实际层。

- `SF-2025-ARXIV-2509-24859` — Singer，Daily2025-10-01补Sep30；[HAPT exact-v1](https://arxiv.org/html/2509.24859v1)§3–6/式1–22与直接配置/脚注。R3原2+2+2=6日期/准入、R8有限必要有效；只重复module/stage–mesh画像复用→细粒度partition准备成本差额，不授式2/10–11不齐的warmup、DP可执行recipe或精确全最优。保A100模拟V100、kernel/NIC不同、peakFLOPs归一与memory差、3Gbps反侧及profile1248s/search133s和全费；未核曲线像素/代码/复现。原三项R10整体PRE通过，root本轮独立fresh新窄授后A17已逐字真实保存并完整自读全部新增/完整两侧/binding及本人注；Sartre R15本项唯一actualPOST通过，本段整合I2生效、指定正文/本人注窄位释放，仅同步既成行政态，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-21275` — Socrates，Daily2025-09-27补Sep26；[InfiniPipe/EPP exact-v1](https://arxiv.org/html/2509.21275v1) S3–6直接机制/对照及必要限制，2+2+2=6。root首备→作者38唯一另一角色实际采用；仅token切片/packing与stage-chunk重算、K/V和dKV寿命及统计提交分责，不继承后来Concertina/DPP。保受限costmodel/稳态bubble假设、baseline配置/质量未测与全费，不授exactSGD/全局最优/生产SLO。未核实现、全部图像素或复现。作者52原三项经Helmholtz R47整体纯PRE，root本轮fresh独立新窄授；原技术稿真实保存并完整自读新增/完整两侧binding及本人注，Helmholtz R51本项唯一actualPOST通过，I11生效且指定窄位释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-21221` — Socrates，Daily2025-09-27补Sep26；[GWTF exact-v1](https://arxiv.org/html/2509.21221v1) III–VII有限必要，2+2+2=6。仅可信stage副本/路径中间态下局部flow补算与同迭代参数资格；保timeout非truth、每stage至少一活、exactly-once/Byzantine未证、E1 costproxy与1024/18配置冲突、5GPU模拟地理人口/反退及全控制/恢复费。作者14→R15必要一次实际采用通过；作者22原三项/完整侧组经R21整体纯PRE通过，root本轮fresh独立新窄授后原技术稿真实保存，writer已完整顺读新增/直接两侧binding及本人注/两侧，Helmholtz R25本项唯一actualPOST已通过，I4生效且指定窄位即时释放；本尾仅行政同步既成，不授日级完成。未核图像素/代码/真实WAN或复现。

- `SF-2026-ARXIV-2610-26178` — Daily2026-10-21，exact-v1必要域与完整反侧见本日AUTHOR Resume R-A7；R86必要Source/actual owner/完整PRE通过，无代码核验/复现，实际POST见本日REVIEW。

- `SF-2026-ARXIV-2610-21815` — Daily2026-10-17窗10-16；[v1](https://arxiv.org/html/2610.21815v1) §2–5/7.1–2/9–10，2+1+2=5。仅采固定服务纯forward fill/steady分离；不采一般overlap插值、生产日志验证PP或训练通用保证。必要Source/PRE：ORG_B S39，经root独核后保存；实际非作者写后复核通过（ORG_B S47）。未复现。
- `SF-2026-ARXIV-2610-22035` — 同窗；[v1](https://arxiv.org/html/2610.22035v1) §3–4/6–8及必要反侧，2+2+2=6。仅采不等localbatch/真实gradient坐标分责；保heuristic、GBS/样本权重未闭与全费。必要Source/PRE：ORG_B S38，经root独核后保存；实际非作者写后复核通过（ORG_B S47），未核实现/复现。

- `SF-2026-ARXIV-2603-03592`：[exact-v1](https://arxiv.org/html/2603.03592v1) §2–3、§5 Tables 1–3；Daily 2026-03-06。只采用可信边界 verifier、EMA/cascade 与统计 sensor 的失效面，不采用收敛定理或完整抗攻击保证。作者源/owner/邻接与实际写后检查完成；root 必要源、实际正文及邻接独立写后复核通过，未复现实验。

本轮 Review 保留 layer partition 与 bubble 主线，补齐 global batch、`p=4` 小例子、GPipe/1F1B/interleaving、boundary tensor、stage imbalance、tied weights 和 checkpoint mapping。多维并行组合留给第 40 章。

Primary-source 校验入口：

- Yanping Huang et al., "GPipe: Efficient Training of Giant Neural Networks using Pipeline Parallelism", 2018: https://arxiv.org/abs/1811.06965
- Aaron Harlap et al., [PipeDream: Fast and Efficient Pipeline Parallel DNN Training](https://arxiv.org/abs/1806.03377v1)，2018 年预印本，摘要说明按层分区与参数版本管理。
- Deepak Narayanan et al., [PipeDream: Generalized Pipeline Parallelism for DNN Training](https://www.microsoft.com/en-us/research/publication/pipedream-generalized-pipeline-parallelism-for-dnn-training/)，SOSP 2019，§3.2–3.3、图 9 区分跨批 1F1B、阶段内权重存档与可选的跨阶段版本同步。
- Deepak Narayanan et al., "Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM", 2021: https://arxiv.org/abs/2104.04473
- Philip Zmushko et al., "One-Step Gradient Delay is Not a Barrier for Large-Scale Asynchronous Pipeline Parallel LLM Pretraining", arXiv v1, 2026: https://arxiv.org/abs/2606.30634

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-07881:start -->
- `SF-2026-ARXIV-2606-07881` — Daily `2026-06-06`；primary `arXiv:2606.07881v1`；Books review `books-review:SF-2026-ARXIV-2606-07881`。

  **已吸收的语义增量：** Exact-v1 adds a source-specific mechanism and evaluation boundary not fully represented by the current owner proposition. The delta remains bounded by exact-v1 and does not transfer commit authority to an adjacent owner.
<!-- daily-books-trace:SF-2026-ARXIV-2606-07881:end -->

- `SF-2026-ARXIV-2512-24157` — Daily `2026-01-02`；[TeleChat3-MoE exact-v1](https://arxiv.org/html/2512.24157v1) §4.2 L251–254。6分attention-aware EoD样本调度gap深入，仅采用同packed length异document-cost及样本分配，区别layer placement/dense mask；无该项独立量化消融，不采用整体MFU/PP收益归因或生产SLO。未运行代码；root必要原源/owner及实际正文、邻接与末注非作者写后复核通过。

- `SF-2026-ARXIV-2601-09026` — Daily `2026-01-16`；[exact-v1](https://arxiv.org/html/2601.09026v1) §3.1–3.2/4.1–4.2与AppB/C。6分近似层求解替代分支gap深入，采用MGRIT/coarse串行与parallel relaxation、inexact state/gradient及iteration/exactserial退路；N-ODE h/buffer改变模型，fine/coarse dropout一致，不授drop-in等价或通用sameaccuracy/speed。有限depth/device与GPU-scaled batch反侧在正文附近。root必要源/owner写前通过，root实际两段、前后与末注POST通过，锁释放；未运行artifact或复现。

- `SF-2025-ARXIV-2507-00394` — Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.00394v1) §2–5必要机制/T1–3与§6具体对照限制，2+2+2=6；无参数attention与QKV参数/残差分责、FILO活跃人口与重算/通信反退gap深入。仅采用受限partition/schedule分支，不授全程收敛、任意规模或通用加速；未核图像全点、代码或复现。Boyle实际Source/当前owner及保存后完整两侧/本人注已读；root§12必要Source/PRE通过并授本位，§13已实际完整新增、GPipe/1F1B两侧、本人注及目标diff非writer POST通过，本项整合生效、窄位释放；仅同步既成事实，不授整日完成。

- `SF-2025-ARXIV-2507-00217` — Boyle，Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.00217v1)§2–8、AppB/D.1/F必要，2+2+2=6/具体owner差额深入。只采用链路资源/到达依赖与实际收发编排分层；保同质GH200注入、64次取min、profile/控制握手假设、batch/activation/recompute和完整成本，不授真实WAN/SLO、所有表最优或端到端收敛。USENIX同题四作者只出版角色，未核全部图像/实现/复现；root§38已实际必要Source/6分/具体gap/逐字PRE通过并授本窄位；Boyle已按批准稿实际保存并完整self-read，root§40已实际完整新增/完整直接两侧/本人注及限定diff-check非writer POST通过，本指定窄位生效释放；仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2509-10371` — Carson，Daily2025-09-16补Sep15BJT；root首次必要准备，本人REPAIR31实际一次非准备者采用exact-v1 §3–8与A.2/A.5/A.6及直接图注，2+1+2=5。只采用同SKU热态×PP切层粒度及温差/效率相反结果，保TP4/每node两stage/DP关闭、联合改变/统计未披与完整费用；8K/800G仅projection、寿命与inference SLO未证。只核Zenodo元数据角色，未核/执行归档code/trace或复现；Zeno45原三项PRE通过，root本轮fresh授本精确位，作者已真实保存；Zeno55唯一完整nonwriter actualPOST通过，I6生效/位释放，未DAY。

- `SF-2025-ARXIV-2510-22115`：Daily2025-10-29补窗；精确v1必要支持/直接反侧已读，未核代码或复现。新差额为MTP Transformer/loss独立partition与选择性recompute，区别普通异构fill模型和split dI/dW状态；保routing不均衡反侧，不复制整体Ling配方。

- `SF-2025-ARXIV-2511-09025` — Daily2025-11-14补Nov13；exact-v1§3–6/Eq1–11/全部实验，2+2+2=6，R41首次必要消费，仅stage-rotation-v-local原数据入口支持差额深入。保Eq1/6单位方向与DQN软惩罚不采可行最优、Eq9非真实activation量/恢复缺optimizer-RNG-inflight不授一致、非传raw仍需隐私核、Nano/NX/AGX局部原型-v-CARLA/云V100-edgeA100配置、SWIFT约9.9%/2.9%非普遍40%及全费；precision/重复/完整checkpoint未披，未核代码/实车或复现。完整PRE/窄位/SAVE/fullselfread/sole实际POST仅后到层。

- `SF-2025-ARXIV-2512-12279` — Daily2025-12-17补Dec16，事前2+2+2=6；soleR47 exact-v1 IV–VI必要标准层复用，writer实际IV-A–F/式1–2/T2，仅recompute-vSender/Helper驻留与placement/path共同消费gap深入。保FP16act/FP32Adam、30–671B/规范化GPUmem和仿真非硅片、GA非最优证书、recompute TFLOPs非净速及全部费；runtime身份绑定为工程义务，不冒作者实测恢复一致。未核代码/芯片/复现，不采全部OOM/故障安全/市场GPU对照SLO，PRE/SAVE/fullselfread/soleactualPOST依实际。
