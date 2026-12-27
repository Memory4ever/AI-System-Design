# 第36章 分布式训练与通信基础

**Knowledge Tree:** Part IV Training System：模型能力如何产生
**Stable Knowledge Node ID:** `TRAIN-DISTRIBUTED-TRAINING`
**Legacy Chapter:** Ch32
**Status:** 本版定稿

**Roadmap Intent:** 为什么单机训练不够，以及通信语义、collective 算法、状态切分与物理拓扑怎样共同决定扩展效率。

## 本章要回答的问题

[第 35 章](./35-checkpoint.md#checkpoint-应像事务一样提交)已经把一次训练定义成可恢复状态，为什么大模型训练不能简单地“增加 GPU 数量”？当单卡失败时，应该切 batch、矩阵、层、序列、experts，还是切 parameters/gradients/optimizer states？怎样保证切分后的计算仍然代表同一个 optimizer step？

本章的核心判断是：**分布式训练是在保持训练语义不变量的前提下，把计算、模型状态、activation 与通信映射到设备拓扑的约束优化。**每种并行只直接缓解某类瓶颈，并把一部分本地 memory/compute 问题转化成 collective、pipeline、同步或恢复问题。通信也不能被压缩成一个库名：必须分清语义、算法、runtime、transport 与物理拓扑。

本章只建立总决策框架。第 37～39 章分别展开 Tensor Parallel、Pipeline Parallel 和 ZeRO；第 40～41 章再讨论 Megatron 与 DeepSpeed 如何组合这些机制。

阅读时先抓住一条不变的线：两张卡怎样完成同一次更新，再看这次更新需要哪些通信、切分和完成边界。后半章的动态计划、异步与联邦分支是在特定约束下移动这些边界，不是同步训练注定被淘汰的下一代；每次改变更新对象或样本人口，都要重新说明训练语义。

本章使用 `B_micro` 表示每个 DP rank 的 micro-batch size，
`gradient_accumulation_steps` 表示梯度累积次数，`data_parallel_degree`
表示 data-parallel degree，`B_global` 表示 global batch size，`P` 表示
参数量，`N` 表示总 GPU 数。为缩短后续公式，令
`A=gradient_accumulation_steps`、`D=data_parallel_degree`；这些别名不改变
Part IV 的统一 batch contract。

## 单卡为什么会失败

单卡在模型、工作集和训练时长都可接受时，是最低复杂度的基线：参数和梯度都在本地，调试无需区分网络等待与算子错误，恢复也没有跨 rank 一致性问题。只有明确哪项约束已经超出单卡，才知道增加设备要分担什么。

训练至少需要管理：

```text
model states:
  parameters
  gradients
  optimizer states

runtime states:
  activations
  temporary workspace
  communication buffers
```

单卡失败有不同含义：

- **Parameter capacity**：某个 layer 或全部 weights 放不下。
- **Model-state capacity**：gradients、Adam moments、master weights 放不下。
- **Activation capacity**：batch、sequence 或 layer depth 导致 activations OOM。
- **Compute throughput**：能够运行，但完成 token budget 太慢。
- **Data/sequence scale**：目标 global batch 或 context 无法有效组织。

如果 activation 是主因，ZeRO Stage 3 不一定有效；如果单层矩阵本身放不下，只增加 Data Parallel replicas 也无效。分布式设计必须先命名具体瓶颈。

接近容量上限时，collective等待还可能来自分配器，而不是更多通信字节：大all-gather临时buffer找不到合适cached segment，可能触发cache回收、重试和device sync。因而应把allocation retry、实际buffer字节与各训练阶段时间一起观测，不由master dtype或collective timer独自归因。进程级expandable-segment策略可以改善某个trainside负载，却必须保留启动配置并检验共享rollout/IPC的兼容性；保留key不等于组合性能更好。[UniRL的H3/1×8H20受限对照](https://github.com/Tencent-Hunyuan/UniRL/pull/583)中，retry消失伴随局部降时，但与`max_split_size_mb:512`组合的耗时反而约为原耗时两倍，另一同代码报告还缺allocator状态。无retry、兼容前提未验或共享引擎会重设策略时，原分配模式仍成立；不要用版本开关替代匹配环境的端到端测量。<!-- source-family:SF-2026-UNIRL-583 -->

## 最简单的扩展：Data Parallel

若完整训练状态已能放进单卡，首要压力只是完成 token budget 太慢，最少改动就是保留原模型函数，只让多张卡处理不同样本。这里的 rank 是参与进程在通信组中的逻辑编号，不等于机器号；一个模型副本也可能在后续组合策略中跨多个 ranks。

Data Parallel 在每个 rank 复制完整模型，切分 samples：

```text
same theta on D ranks
rank d processes local micro-batch
local backward -> g_d
aggregate gradients
same optimizer update on every replica
```

平均梯度：

```text
g = (1/D) * sum_(d=1)^D g_d
```

这个平均成立于每个 `g_d` 代表同等目标权重时。其根源是求导与加权求和可以交换：若全局 loss 是各分片 loss 的平均，先分别求导再平均就得到相同的数学梯度；并不是通信库使不同参数点上的任意梯度都等价。

若每个 rank micro-batch 为 `B_micro`，累积 `A` 次再更新：

```text
B_global
= B_micro * gradient_accumulation_steps * data_parallel_degree
= B_micro * A * D
```

该公式按 samples 计量；变长 sequence 还要检查每 rank 的有效 token 数和 loss normalization。若一个 rank 处理的 tokens 明显更多，它会成为 straggler。

例如两个分片分别有 2 和 6 个有效 token，token-mean loss 分别为 1 和 3，全局 token mean 是 `(2*1+6*3)/8=2.5`，不是两个均值再平均所得的 2。梯度使用同一组权重；梯度累积只延迟更新，不会自动修正丢失的分母。

Gradient accumulation 必须完整送到实际 optimizer owner：CPU offload 不能只消费第一 micro-batch 的梯度，而要在一次 optimizer step 前收到全部 micro 的累积结果。变长 token objective 则应先跨所有 rank、所有 micro 聚合 loss sum 与有效 token count，再按总 count 归一；直接平均各 micro/rank 的均值，会给小分母样本过高权重。两种错误分别改变实际梯度与目标权重，不能混为同一 offload 性能问题。<!-- source-family:SF-2026-ARXIV-2604-23747 -->

这需要 accumulation/transfer 完成证据、全局计数、版本及 matched loss/gradient 检查；修复也可能改变通信、CPU/GPU 状态与性能成本。作者定点纠正 DeepSpeed 0.18.9/OpenRLHF 0.9.10 的 SFT→RL 对照，ID/OOD 结果并不统一，不证明所有 mixed-policy 训练劣于单一路线。梯度 owner 或 loss 分母未核清时，保持原结果隔离、回退已验证训练链，不拿坏 baseline 决定算法优劣。

分母已算出，不代表 loss 真用了它。[Transformers v4.48.0](https://github.com/huggingface/transformers/blob/v4.48.0/src/transformers/trainer.py#L3674-L3717) 的 Trainer 在模型支持 loss kwargs 的分支漏传累积窗口的有效项计数；[v4.48.1](https://github.com/huggingface/transformers/blob/v4.48.1/src/transformers/trainer.py#L3674-L3714) 恢复传递，并只在模型不接收该类参数且没有自定义 loss 时由 Trainer 按累积步数缩放。检查要追到实际消费者：forward 接收 `**kwargs` 不等于 loss 读了计数，因果移位和 mask 后参与交叉熵求和的标签也必须与分母来自同一批有效位置。只有各 micro-batch 本应等权时，平均它们的 loss 才等价于目标；正确按全局分母归一的路径不应再重复缩放。验收用同一训练样本、不同有效长度的 micro-batch 对齐单步梯度和参数更新，声明计数是否跨 rank 汇总，不能只看 loss 曲线。<!-- source-family:SF-2025-TRANSFORMERS-35651 -->

联合训练多个 track 时，这个分母还必须属于具体目标，而不是属于整份 batch。语言 track 若采用 token mean，就应按本次 optimizer step 的全局有效 token 数 `N_tok` 计量；图像 track 或 sequence mean 则可以继续按样本计量。在实际梯度会跨 `D` 个参与者取平均、一个 micro 已返回其 `n` 个有效 token 的均值时，乘数应为 `D*n/N_tok`，才能恢复目标的全局 token mean；这里的 `D` 是实际梯度平均域，不必等于整个 job 的 GPU 数。误选 expert 子域、把 sample share 当 token share，都会悄悄改变目标。旧 sequence-weighted 分支并非错误，只是不能继续贴上 token-mean 的标签。<!-- source-family:SF-UNIRL-PR-566 -->

`N_tok=0` 又是另一种状态，不能通过除零修补掩盖参与语义：空 response 跳过反传可能留下 `None` gradient，全 mask 后以零 scale 反传则可能留下零 tensor；二者不自动具有相同的 optimizer/moment 更新行为，另一 image track 仍可继续 step。应分别记录 track 的有效计数、梯度参与和 step，再按同一 reduction 域汇报 loss；把 rank0 日志改为全局 loss 后，旧新曲线不能直接当算法改善。[UniRL 的定点修复](https://github.com/Tencent-Hunyuan/UniRL/pull/566)支持这组差额，其公开验证主要是作者 CPU/Gloo 检查，并未验证 GPU、EP8 mesh 或端到端训练。额外 count/loss collective 与 host 计数读取仍付费；域身份或空分支执行无法确认时，应保留已验证的单 track/明确 sequence-weighted 配方，而不是从修复合并推导任意并行配置已正确。

## 一个两 Rank 梯度小例子

假设两个 ranks 对同一参数向量得到：

```text
g_1 = [2,4]
g_2 = [4,0]
```

平均后：

```text
g = (g_1 + g_2) / 2 = [3,2]
```

只要两边从相同 `theta` 开始，并使用相同 aggregated gradient 与 optimizer state，更新后 replicas 保持一致。

若只把平均换成求和，不在别处补除数，上例交给优化器的梯度就从 `[3,2]` 变成 `[6,4]`。一般地，`D` 个 rank 的和是均值的 `D` 倍。固定学习率、不加动量、裁剪或衰减的 SGD 会把这个倍数原样传给参数更新。[第 28 章的 AdamW](28-pretraining.md#一次-training-step-的状态流)却同时用梯度和梯度平方更新两份矩；两份矩从零开始的第一步，正梯度 `g` 对应的归一化项是 `g/(g+epsilon)`。当 `g` 远大于 `epsilon` 时，梯度翻倍，这一项仍接近 1，留下的矩却已经不同。核对损失归一、梯度累积和通信归约时，要先比较送入优化器的梯度，不能只看第一步权重移动了多少。

还是这两条梯度向量。若第一条来自 2 个有效 token 的均值，第二条来自 6 个，目标又是 token mean，那么合成梯度应为 `(2*[2,4]+6*[4,0])/8 = [3.5,1]`，不是原来等权的 `[3,2]`。换硬件或 Ring/Tree 都不会改这道算术；如果重跑同一批次却对不上，先检查哪一方拥有真实分母，再看通信速度。在单卡能容纳模型且时长可接受时，单卡对照仍是很好的正确性基线。

把两卡上的数据换成 2 条、6 条样本，若每条样本各算一次、两端报的是样本均梯度，仍得到 `[3.5,1]`。最直接的消息是两份「梯度和，计数」：`([4,8],2)` 与 `([24,0],6)`。对它们分别求和，最后才除以 8。换回有效 token 计数，若一端全被遮蔽，它仍按组内顺序贡献零和、零计数，不先算 `0/0`。两端都空就没有这个目标的均值。所有副本拿到同一结果，不代表分母选对了。

接着沿[训练不变量](#分布式训练必须保持哪些不变量)和[切分的直接对象](#每种并行直接切什么)比较其他压力。为了选路，先分清[通信语义、算法与拓扑](#先分清五个通信层次)，读[Collective 的群体语义](#collective-是群体语义不是一种算法)，再用[扩展效率的算例](#scaling-efficiency)区分收益来自更多设备还是更有效的执行，最后到[策略选择顺序](#正确的并行策略选择顺序)和[小结](#小结)。若要追问哪一步不能直接相加，可沿同一例子看[本地多步后再合模型](#federated-tensor-type-定义一轮协议能表达什么)、[异步到场](#异步更新要纠正-worker-frequency-bias)与[流水线压缩](#通信压缩必须把编解码写进-critical-path)。它们和下面的零阶训练都改变了通信对象或更新边界。

### 当归约对象从梯度向量变成方向导数

若训练改用零阶有限差分，数据并行的归约对象也会改变：对同一参数点、同一批数据和共同扰动方向 `z`，先分别计算 `L(theta+epsilon*z)` 与 `L(theta-epsilon*z)`，其中 `epsilon` 为扰动幅度，得到标量 `g=(L_plus-L_minus)/(2*epsilon)`，再以 `theta <- theta-eta*g*z` 更新，`eta` 为学习率。正负两次前向可交给两张卡；在每对内部完成差分后，才按原目标的样本/token分母聚合标量，等权分片才直接平均，而不是把不同数据或不同方向上的两个loss直接相减。共同参数版本、batch身份、扰动幅度、RNG重建顺序与两侧完成边界因此成为通信合同；相同seed本身不保证所有随机层或数值路径相同。这与后文去中心化传播种子消息不同，这里仍有同步配对和全局更新边界。

[DistZO2的受限实现](https://arxiv.org/html/2507.03211v1#S4)展示了正负扰动并行与外层数据并行的组合，但只传标量不等整轮通信随参数量消失：各卡仍要读取模型块，host驻留、PCIe/NVLink搬运、随机方向重建、两次前向与完整更新都付费。共享host块可先分片上传，再在GPU间补齐，并只把各自负责的已更新slice写回；这依赖副本更新一致与真实互连，不能把参数分片传输误叫模型计算分片。其OPT/SST2短程吞吐对照增加GPU数量，未验证同质量终局成本或通用收敛；容量、配对或净预算不合时，保留原单卡ZO2、完整同步梯度或明确预算的微调路径，不由小payload批准免费扩展。

## Data Parallel 获得与付出的东西

DP 增加每步并行样本吞吐，却复制全部 model states。标准 DP 不会因为 `D` 增大而降低每卡 parameter、gradient 或 optimizer memory。

它新增 gradient synchronization。设有 `D` 个 rank，每个 rank 持有大小为 `M` bytes 的 gradient buffer。在经典等分块 ring AllReduce 中，每个 rank **发出**的有效载荷约为：

```text
~ 2 * (D-1) / D * M bytes
```

该 rank 也接收同样多的字节。例如 4 个 rank 各有 4 MiB 梯度，ReduceScatter 和 AllGather 各走 3 步，每步各发送、接收 1 MiB；合计每 rank 发 6 MiB、收 6 MiB。两方向计数之和是 12 MiB，但全双工链路的收发可重叠，不能直接用这个和除以单向带宽求用时。实际 latency 还依赖 chunk、collective 实现、拓扑、争用和可重叠的计算。

Bucketed gradient reduction 可以在 backward 尚未全部结束时启动 collective，尝试覆盖通信。但 bucket 太小会增加 launch/latency，太大又推迟 overlap。

若反向末尾仍有未覆盖的归约通信，可以拆开同一次梯度 AllReduce 的两个阶段，把一部分移到下一轮前向。[DeAR v2 §III-B](https://arxiv.org/pdf/2302.12445v2#page=4)让各 rank 按同一反向层序，在梯度就绪后发起 ReduceScatter。BackPipe 结束时先同步全部 ReduceScatter，再进入 FeedPipe 发 AllGather；下一轮前向读取某层前，要等该层 AllGather 与对应参数更新完成，本层计算可与下一层的 AllGather 重叠。各 rank 的 collective 顺序仍一致；这是延后消费梯度，不是永久分片。§V-B 的 SGD 示例在验证前排空通信并提交延后的更新；保存同一逻辑步的参数和优化器状态也要先排空。权重版本、优化器可见状态和数值一致性须各自验证：依赖全参数梯度的裁剪或跨层优化器不能仅凭当前层就绪便更新，也不承诺位级一致。按 [§VI-I 的理想模型](https://arxiv.org/pdf/2302.12445v2#page=10)，若两半通信等时且反向时长是前向的两倍，AllGather 不长于整个前向时节省为零，否则至多省一个前向时长。合桶虽减少启动次数，也会推迟梯度可用并减少重叠机会；缓冲、争用、实际步时和目标质量都须实测。依赖不能保持或净收益不足时，保留原反向 bucket AllReduce。<!-- source-family:SF-2023-ARXIV-2302-12445 -->

## 分布式训练必须保持哪些不变量

两 rank 的例子把正确性压缩成了三件事：从同一状态出发，按同一目标合并贡献，只提交一次完整更新。把模型进一步拆开后，需要把这三件事展开成可检查的不变量。下面首先描述保持原同步训练语义的路径；有损压缩、局部目标或异步更新若有意放松其中某项，必须单独声明误差、目标与验收，不能继续称为透明执行变换。

**数学不变量：**

- Global batch 的 loss reduction 与单机定义一致。
- 被切分算子组合后等价于原 operator。
- Gradient 对应同一 parameter version。
- Optimizer step 只在所需 gradients ready 后发生。

**执行不变量：**

- Pipeline forward/backward dependency 正确。
- Collective 在正确 process group 与相同顺序执行。
- Padding、mask、RNG 与 dropout 在分片后符合模型语义。

**状态不变量：**

- Checkpoint shards 属于同一 logical step。
- Resume 后 parameter、optimizer、scheduler、data cursor 一致。
- Resharding 不丢失或重复 global tensor regions。

### 先检查计划等价，再验证运行结果

小规模实跑可以暴露明显错配，却不能凭几组值相近就证明分片在所有合法输入上都保持了训练语义。对能表示成静态数据流图的一轮训练，可把逻辑单设备图当作规格，记录每个逻辑 tensor 怎样由各 rank 的副本、分片或 partial sum 重组，再比较重组后的符号表达式与逻辑图是否相同。直接展开巨型图也会失控；[TrainVerify 的受限验证](https://arxiv.org/pdf/2506.15961v1)利用保持算子结构与分片映射的 shape reduction 缩小验证规模，并沿阶段边界的 tensor lineage 拼接各段的论证。小形状的结论依赖这些保持条件，并不是随便用一组小输入替代正式配置。

这类论证覆盖的是计划中建模的 forward、backward 和 optimizer step，不证明规格本身正确、kernel 或 collective 实现无错，也不保证低精度下逐位一致。图版本、分片规则、算子语义及验证开销都要单独考虑；存在未建模的动态分支或运行时状态时，应缩小证明范围。上线仍要检查实际 loss/gradient、跨步状态与 checkpoint 恢复，并用真实规模运行验证通信和资源行为。<!-- source-family:SF-2025-ARXIV-2506-15961 -->

### Phase-linked Run Identity 连接系统优化与模型证据

大规模 post-training 的系统优化不能只由 MFU 或 step time 验收。一次 CPT→SFT 链应把 data contract、run/checkpoint lineage、parallel/kernel/topology revision、matched evaluation 与最终 artifact 连接起来；某阶段更快、数据更多或 domain score 更高，都不能静默覆盖 general-capability gate。

该 contract 用更高的 registry 与复测成本，换取跨阶段归因和 rollback。小规模或单阶段实验仍可保留更轻的 run record，但只要 checkpoint 被跨阶段消费，生产者与消费者就必须共享不可歧义的 artifact、data 和 runtime identity；数据与 SFT objective 的语义分别回到第 27、29 章。

只看“每张卡分到了什么”不足以判断训练正确。

## 五个主要切分维度

```text
Data Parallel      split batch / samples
Tensor Parallel    split tensors and operators inside a layer
Pipeline Parallel  split layer depth
Context Parallel   split sequence dimension
State Sharding     split parameters / gradients / optimizer states
```

MoE 还引入 Expert Parallel，按 expert set 切条件计算。Sequence Parallel 常在 TP group 内分片部分 sequence-dimension activations，与完整 Attention 的 Context Parallel 不是同一个概念。

## 每种并行直接切什么

| 机制 | 直接缓解 | 新主要代价 | 后续章节 |
| --- | --- | --- | --- |
| DP | 样本吞吐 | Gradient synchronization、状态复制 | 本章 |
| TP | 单层 parameter/compute | Layer 内高频 collective | 第37章 |
| PP | 模型深度与 stage capacity | Bubble、activation send/recv | 第38章 |
| ZeRO/FSDP | DP model-state redundancy | Gather/reshard lifecycle | 第39章 |
| CP | 长序列 activation/Attention workload | KV/Attention communication | 第40章建立组合边界 |
| EP | Expert weights/compute | Dynamic token All-to-All | 第21、40章 |

一项机制可能产生次级收益，但选择时应先匹配其直接作用对象。

这些维度不是互斥开关，但只有独立的 rank 轴才能直接相乘。若 `D` 表示前面 global batch 公式里的 DP degree，且 TP、PP、CP 是独立轴，则：

```text
N = D * TP * PP * CP
```

EP 未必再增加一条独立轴。例如 [Megatron 的配置定义](https://docs.nvidia.com/megatron-core/developer-guide/latest/apidocs/core/core.model_parallel_config.html#core.model_parallel_config.ModelParallelConfig.expert_model_parallel_size)把 experts 分布在 DP 的子维度；在同一 TP/CP 布局、`EP` 整除 `D` 的简单情形，`D = EP * expert_DP`，不能再乘一次 EP。`D=8, EP=4` 是八个 DP ranks 内四路 expert 切分、每个 expert 两份副本，而不是32个 DP ranks。只有把独立的 expert-replica 轴另记为 `expert_DP` 时，才可写 `N = expert_DP * EP * TP * PP * CP`；更复杂布局须按实际 rank mapping 核算。以上是容量/分组关系，不是性能公式。

## 从本机协作到分布式执行

前面的表确定了要切什么，尚未解释切开后怎样交换信息。以 DP 的平均为例，“所有副本拿到同一梯度”是结果要求，实际可用消息、共享内存或不同网络路径实现；下面从这一区别建立通信语言。

操作系统首先面对的是同一台机器上多个执行单元怎样协作。Linux process 可以通过 shared memory、pipe、message queue、signal、synchronization primitive 或 socket 交换信息。这里同时存在两种基本选择：

```text
shared state:
  participants access a common memory region

message passing:
  participants explicitly send and receive data
```

Shared memory 避免把所有协作都表达成网络消息，但需要同步、ownership 与一致性协议；message passing 显式暴露边界，更容易延伸到不同 address spaces 和不同 hosts。Socket 可以跨主机，却只提供 byte-stream 或 datagram 语义，不理解 tensor、rank group 或 collective。

多GPU也可以先被包装成一个逻辑tensor device，再把分工放到算子backend，而不让每层模型代码显式发通信。统一虚拟地址让不同GPU的kernel能访问同一tensor，但每个算子仍须按自身轴划分工作，并以device events衔接分配、跨GPU完成和释放；换一个算子可能换分片，所以共同地址不等无通信、无同步或所有访问都在local HBM。

[受限aggregate-device实现](https://arxiv.org/html/2606.11390v1)以stream-ordered pool减少host同步，并按访问模式选择预取；未支持算子回退CPU又会引入readback和host等待。大算子的局部scaling不代表完整模型等速，固定batch换更多容量还可变慢，额外diffusion sampling验证亦不覆盖任意模型。backend/kernel覆盖、数值回归、事件序、迁移/预取和fallback均付费；算子、拓扑、数值或净质量预算不合时，保留显式分片/通信、原CUDA与受测单机路径，不由单一device名称批准透明生产扩展。

<!-- source-family:SF-2026-ARXIV-2606-11390 -->

同一地址空间内，host语言的调用边界也不等于内部执行模型。简单dense计算交给成熟BLAS并同步等结果最易维护；若上层tile之间存在不均衡依赖，只增加BLAS线程仍可能留下等待。可先初始化任务runtime及worker人口，把Python入口显式注册成该runtime的任务，让内部tile经future/dataflow按依赖推进，再在入口等结果、任务排空后停止runtime；主线程不因启动了runtime就自动成为其worker。这样内部可以异步并行，Python调用仍然阻塞，不是新nonblocking API或GIL释放的证明。[单CPU双精度的受限绑定证据](https://arxiv.org/html/2505.00136v1)只支持所测host/runtime交接，无显著绑定开销不等所有输入零拷贝或所有算法更快：GPyTorch优化仍更快，小问题或低核数也有原路径更优的反侧，求解复用/梯度算法差异不能全归调度。启动收尾、布局/绑定、tile调度和完整计算均计费；依赖过细、状态生命周期或净性能不合适时，保留同步BLAS、较粗任务和原成熟库，GPU/多机扩展另证。<!-- source-family:SF-2025-ARXIV-2505-00136 -->

MPI 把问题提升为并行程序的执行模型。它定义 process/rank、communicator、point-to-point、collective、topology、one-sided communication 等语义，使程序描述“哪些 participants 对哪些数据共同完成什么操作”。MPI implementation 可以选择 shared memory、network transport 或 accelerator-aware path；能否直接处理 device buffer 取决于具体 implementation 和构建能力，不能从 MPI 标准名称本身推出。

因此，从 IPC 到 MPI 不是“一个更快的通信 API”这么简单，而是协作范围、participant identity 和 group semantics 的扩展。

## 先分清五个通信层次

分析 AI 通信栈时，至少要分清五层：

| 层次 | 回答的问题 | 典型例子 |
| --- | --- | --- |
| Communication semantics | participants 要共同完成什么 | P2P、Broadcast、AllReduce、All-to-All、state transfer |
| Collective algorithm | 数据怎样分阶段流过 participants | Ring、Tree、recursive doubling、hierarchical algorithm |
| Runtime / library | 谁暴露 API、管理 group 并选择实现 | MPI implementation、NCCL、UCC、NIXL |
| Transport / protocol | bytes 怎样穿过 memory domain 与 network | UCX、shared-memory transport、RDMA-capable transport、socket |
| Physical topology | 实际经过哪些设备和链路 | PCIe、NVLink/NVSwitch、NIC、InfiniBand、RoCE fabric |

这不是一条所有系统都必须逐层经过的固定协议栈。某个 runtime 可以直接使用特定 transport，也可以借助另一个 communication framework；同一个 collective 也可能针对节点内和节点间选择不同算法。重要的是在性能或故障分析时不混淆责任。

通信由GPU代码发起，也不意味着进度完全由GPU独占：对称内存接口可以用对象在heap中的offset定位对端，但是否能直接访问仍取决于peer映射与transport。一个[受限实现分析](https://arxiv.org/html/2606.05951v1#S5)中，非直接映射的操作可能由GPU向NIC提交，也可能只写入描述符，再由host proxy推进；API的发起位置、真实执行路径和完成可见性须分别记录。发起成功或通知到达不等consumer已能读取全部结果，ordering与completion/visibility也不能互换。

调用作用域还会改变可用并行度与同步状态：device侧单threadgroup collective，不能靠多CTA同时使用同team自动升级为安全的多CTAcollective；特定on-stream路径用duplicate teams分开pSync资源，又依赖可用拓扑与算法支持。RMA、节点内collective与跨节点collective因此必须分别比较，不能从一个microbenchmark批准另一类通信或完整训练step。Heap/注册、queue或proxy、team同步资源、polling和launch都计费；版本、作用域或完成条件无法验证时，保留原host-launched collective、串行化合法team调用与显式完成检查，不以“device-initiated”替代正确性或全局性能验收。<!-- source-family:SF-2026-ARXIV-2606-05951 -->

发送队列也可由GPU片上共享，而不按SM、应用和目的地复制；credit先授真实slot，producer写完完整WQE才交给NIC。[SURMA的受限协议](https://arxiv.org/html/2611.21274v1#S4)再以共享connection交错不同transaction的packet，因而不再保同connection事务依次完成。一次write-with-atomic只提供同一transaction的数据先于自身完成标记，不能推出事务间顺序；若多path并行，须在各path FIFO等前提下汇总尾标记，并继续等目的端memory commit，不能把packet到达当可消费。slot、producer提交顺序、path与visibility都成为新合同，不可当无需修改的RNIC替换。FPGA直连原型中的SM/HBM为模拟，GPU端吞吐按原型率缩放并结合真实模型trace估算，不是新NIC装入GPU后的生产实测；无drop/switch省略的可靠性与大消息反退也须保留。共享仲裁、credit、标记与同步均费；ordering、可靠性或净收益不合时，保原有序connection、host/NIC路径与显式完成，不由较少queue或面积估计批准端到端加速与故障保证。<!-- source-family:SF-2026-ARXIV-2611-21274 -->

例如，“AllReduce 很慢”至少可能表示：

```text
semantic issue    operation should not be on this critical path
algorithm issue   message size does not match selected algorithm
runtime issue     grouping, chunking, stream dependency is inefficient
transport issue   registration, route or protocol is suboptimal
topology issue    rank placement crosses a slow or contended link
```

只有定位到具体层次，优化才不会退化成盲目替换库。

参数服务的RDMA迁移还需分别限制endpoint接收容量与fabric注入：dedicated RQ credit约束SEND/WRITE_WITH_IMM消耗的receive槽，per-engine outstanding-byte window限制incast在途数据，DCQCN/PFC则继续承担rate与链路backpressure；共用SRQ后不能沿用逐peer credit保证。注册buffer在application与transport间移交生命期、同RCQP最终completion确认payload可见，QP分片复用只缓解调度HoL，不证明端到端无阻塞。硬件可靠连接也不授state-changing Push重试exactly-once。[ByteExpress v1](https://arxiv.org/html/2610.12815v1)中硬件only反而加重训练尾部，软件窗口后的无PFC观察仅属推荐PS工作负载，不证明可禁PFC、任意aggregate公平或LLM step提速。注册池、fragment/窗口调参和RPC恢复都付费；负载/接收合同不匹配时保原TCP或已验证transport，并独立验收update语义。<!-- source-family:SF-2026-ARXIV-2610-12815 -->

Credit 的粒度本身也会成为容量约束：接收池按所有 sender ranks 静态切分后，每对不足一个 datagram 槽位，即使总池尚有空间，也可能无法发出第一条消息。可改用同节点 ranks 共享的 node-pair credit 计数，让活跃 sender 取得本节点已释放的额度，而不是等待 receiver 重新分配静态份额。Credit 仍须对应真实 receive slots；发送池满时应让调用者继续轮询收包/释放来推进 deferred sends，不能阻塞后同时停止所有 progress。共享计数增加原子访问、false-sharing padding 和信用归还流量，且没有自动提供全局 quiescence detection。<!-- source-family:SF-2026-ARXIV-2610-22890 -->

[MailRail 的受限 MPI 对照](https://arxiv.org/html/2610.22890v1)在 Xeon/OPA-PSM2 上支持这种粒度改变，而不是 GPU/RDMA/MoE 训练提速：极端 incast 无计算，YGM trace replay 也删掉了计算。128MiB/rank 的1132×来自无控制基线600秒截断后的 received-goodput，与控制组完整完成时间不属相同统计量；另一个12.8MiB试验才比较完整 runtime。均匀 histogram 的 node 机制仍可能慢4.8%，不能说总是更快。计数、归还、buffer/轮询与应用终止检测全付费；共享池的公平性、进展或净收益不成立时，保留足够容量的 rank credit、已验 transport 与显式同步，不由额度合池推导端到端无死锁。<!-- source-family:SF-2026-ARXIV-2610-22890 -->

## Collective 是群体语义，不是一种算法

Collective 描述一组 participants 的共同结果，而不是规定 Ring 或 Tree。表末的点对点传输列作对照，不要求整组都加入同一次调用：

| 语义 | 结果 | AI System 中的常见用途 |
| --- | --- | --- |
| Broadcast | 一个 rank 的数据分发给 group | 配置、权重或控制信息分发 |
| Reduce | 多个 rank 的数据聚合到一个 rank | 汇总统计或局部结果 |
| AllReduce | 聚合后让所有 ranks 得到结果 | Data Parallel gradient synchronization |
| AllGather | 每个 rank 的 shard 汇集成完整视图 | Tensor/state shard materialization |
| ReduceScatter | 聚合并让每个 rank 只保留结果 shard | ZeRO/FSDP gradient ownership |
| All-to-All | 每个 rank 向所有 ranks 发送不同分片 | MoE token dispatch |
| Point-to-point | 明确 sender/receiver 的传输 | Pipeline activation、KV state transfer |

一个复杂机制通常由多个语义组合。例如 Ring AllReduce 可被理解为 ReduceScatter 加 AllGather；Pipeline Parallel 则主要依赖 stage 间 point-to-point。先定义“正确结果”，再选择数据流算法，才能把数学语义与性能实现分开验证。

Collective的参与组也不必等于允许使用的全部中继资源：只有一部分设备拥有输入或需要结果时，可以仍在更大的可用拓扑上寻找chunk传输路径，利用组外节点转发，而不让它们变成新的归约贡献者。[一个process-group-aware综合分支](https://arxiv.org/html/2606.07019v1)以源/目的条件约束time-expanded network中的有效路径，再按链路占用安排chunk；参与身份与数据结果继续由collective语义拥有，可路由域则是另一个计划输入。它不是一般库都不懂拓扑，也不由BFS或长路径优先启发式授全局最优。

组外可达还不等于已获使用许可：中继scratch、buffer、链路/计算占用和完成可见性必须与其他组共同准入，不能把“空闲节点”当免费容量。这些隔离与授权是部署所需的工程约束，不是数学路由自动证明；组数增加会消耗可借资源并削弱收益。作者主要性能证据来自模拟，少量真实MSCCL执行只验证相应计划正确性，合成耗时也不是训练step提速；拓扑、并发资源或完成条件不相符时，保留组内Ring/Tree与已验证库路径，并在同一人口中重新核对结果和完整通信费用。<!-- source-family:SF-2026-ARXIV-2606-07019 -->

## 用 Alpha-Beta 模型建立下界直觉

对一段 communication，可先用简化模型建立直觉：

```text
T_comm
≈ s * alpha
  + m * beta
  + T_local_reduce
  + T_contention
  - T_overlap
```

其中：

- `s` 是串行依赖的 communication stages 或 messages 数。
- `alpha` 是每次启动和端到端 latency 的近似固定成本。
- `m` 是 critical path 上移动的数据量。
- `beta` 是单位 byte 的传输时间，即有效带宽的倒数。
- `T_local_reduce` 是本地 reduction/copy 等计算。
- `T_contention` 描述共享 link、NIC 或 fabric 的争用。
- `T_overlap` 是真正被有用计算覆盖的部分，不能超过可重叠区间。

这个模型不是 benchmark 公式。Chunking 会同时改变 `s`、pipeline fill/drain 和 overlap；effective bandwidth 也受 topology、protocol、registration、message size 与并发影响。它的价值是让设计者先问：当前瓶颈主要来自 latency、bytes、reduction、contention，还是 critical-path placement？

当协议差额小到被控制路径决定时，单一transfer的alpha-beta还需下钻：把collective kernel拆成workgroup/wavefront的load、store、等待和semaphore动作，让控制请求与payload按cacheline共同争用CU、NoC、内存和链路。[受限细粒度模拟分支](https://arxiv.org/html/2606.10440v1#S4)显示get可在reduce-scatter中方便读后归约，却在all-gather中因控制请求被data阻塞而落后put，仲裁策略又能改变差额；不能从一种collective推出普遍最佳通信原语。带属性的共同拓扑图可供多个backend转换，仍须核各backend的路由、拥塞和时序假设，图相同不自动证明预测准确。Trace展开、控制/数据参数校准、拓扑转换和细粒度模拟都付费；generic GPU案例与模拟吞吐只支持设计探索，不是实机训练或服务SLO。缺少目标硬件校准、模型过期或模拟成本不值时，保留较粗profile/alpha-beta与实测原collective，不由更细粒度或high-fidelity名称替真实性签字。<!-- source-family:SF-2026-ARXIV-2606-10440 -->

### 通信时间与全网字节效率需要不同账目

Alpha-Beta 解释 critical path，端口忙碌度则说明 fabric 在转发，却不能独自说明这些 bytes 有多少变成可继续计算的结果。诊断全网时应固定 observation window、collective 语义、topology revision 与 electrical egress-port 范围，分别计数有效增量 `B_useful`、GPU 接收 `B_recv`、端口累计转发 `B_fwd`，以及该窗口的容量时间积 `B_cap = T × ΣR_p`。Dispatch 的新接收 shards 可以直接使用，reduction 的有效增量则按最终归约结果核算，不能拿相同原始流量充当同一 useful-byte 定义。

在中间计数非零、范围一致时，可以写成：

```text
B_useful / B_cap
= (B_useful / B_recv)
× (B_recv / B_fwd)
× (B_fwd / B_cap)
```

这是同窗口的代数分解，不是三个独立因果效应；高端口利用率也可能来自重复接收或多跳转发。顺序无重叠 workload 可按时间加权，存在并发或争用则须测联合窗口，不能相加隔离 profile。[Switching Efficiency v1](https://arxiv.org/html/2604.14690v1)提供该观测口径及模拟实例，不证明同预算的 Rail/Torus 通用排名；其 dispatch 计数还有均匀 token/固定 routing-k 假设，有效 bytes 也不等训练质量或 serving goodput。增加 counters 与可比口径有诊断成本，拓扑变化需分段核算；缺少计数或变更收益证据时，保留原 collective，继续用 step critical path、收敛和实际负载验证，而不是由一个比值批准扩容或换拓扑。<!-- source-family:SF-2026-ARXIV-2604-14690 -->

字节效率相同，最慢路径也可能不同。普通 ECMP 按流哈希，不要求框架事先知道整轮通信，适合流量到达不规则的场景；但一次 collective 同时发出多条相关流，偶然撞在同一上行就可能拖住所有 rank。逐包分散可以分摊热点，却把重排和恢复压力交给传输层。如果通信方事先知道一批近同时、近等长的流，且 leaf–spine 具有对称等价路径，还可在应用侧拆分少数不能均分的流，为各子流分配确定路径；NIC 仍按单路径子流维护传输状态，不等于整次 collective 只走一条路径。

[Ethereal v1 §3–5](https://arxiv.org/html/2407.00550v1#S3)的定理把同一源的同批流建模为等长（不同源之间可不同）。它证明最大链路拥塞可与理想逐包分散匹配，不是逐流延迟、乱序处理或故障恢复的等价；collective 完成时间仅有模拟证据。子流状态、按批协调、路径控制权限和故障回退都要计入成本；流大小或到达时序散开、路径不再等价时，应在真实训练通信上比较原 ECMP、逐包分散和计划式分流，而不能仅靠理想最大负载换传输协议。<!-- source-family:SF-2024-ARXIV-2407-00550 -->

## Ring、Tree 与 Butterfly 在优化什么

不同 collective algorithms 不是快慢排名，而是在 message size、participant count、topology 与实现复杂度之间选择。

**Ring** 把 ranks 排成逻辑环，常把 AllReduce 分成 ReduceScatter 与 AllGather。仍按每 rank 输入 `M` bytes、等分为 `D` 块计算，两阶段合计的**单 rank 发送量**接近下式；接收量另有同量：

```text
2 * (D-1) / D * M
```

它让大消息能够以 chunk pipeline 较好地利用链路带宽，但逻辑上需要随 participant 数增长的 phases。环的 rank order 若与物理 topology 不匹配，也可能跨越低带宽链路。

**Tree** 通过层级聚合与分发，把 dependency depth 降到近似 `O(log D)`，因此经常有利于 latency-sensitive payload。简单单树可能产生不均匀链路负载；实际实现可使用多树、分片和 pipeline，不能用“Tree 一定有一个永久 root bottleneck”概括。

**Butterfly / recursive doubling** 让 rank 在每轮与按 bit 变化的 partner 交换数据，经过约 `log2(D)` 轮扩大已知结果范围。它适合解释某些小消息 collective 的低 round count，但并不是所有 Tree 的同义词；非二次幂 group、uneven payload 和 topology locality 都会影响实现。

回到前面四张卡的梯度求和。每卡输入 `M` 字节，先看两条路怎样让每张卡都拿到四份贡献：

- **Ring** 沿 `0 → 1 → 2 → 3 → 0` 传。把向量等分为编号 0～3 的块，第一轮每个 rank 发送前一编号的块（0 的前一号是 3），收到的块加上本地贡献再往前传。看 rank 0：前三轮依次向 1 发块 3、2、1，从 3 收块 2、1、0，最后手里有块 0 的完整和。后三轮只转发结果，向 1 发块 0、3、2，从 3 收齐其余三块。
- **全向量递归倍增** 第一轮 `0 ↔ 1、2 ↔ 3`，第二轮 `0 ↔ 2、1 ↔ 3`。每次都交换整条向量并相加；第二轮合并的是两对互不重复的贡献，已经得到完整和。两条路的数学结果相同，浮点加法次序可以不同。

假设每卡每轮至多发一条、收一条，收发可完全重叠，所有链路的启动时间 `α` 和每字节传输时间 `β` 相同，暂不计本地归约、争用与计算重叠。Ring 用 `6(α + Mβ/4) = 6α + 1.5Mβ`，倍增用 `2(α + Mβ) = 2α + 2Mβ`。Ring 多付四次启动，少发半条向量；令 `0.5Mβ = 4α`，得交点 `M = 8α/β`。消息再大，省下的传输时间才超过额外启动成本，Ring 开始占优。固定带宽、启动时间翻倍，倍增占优的消息范围也扩大一倍。

例如设 `α/β = 1 MiB`，前例每卡输入 4 MiB，Ring 发 6 MiB、用 `12α`，倍增发 8 MiB、只用 `10α`。若环上相邻链路不变，只有倍增第二轮跨慢链，每字节耗时变成 `2β`，倍增就要 `2α + Mβ + 2Mβ = 14α`，选择随之反转。这个交点取决于假设，不是通信库的切换阈值。

单 peer 倍增也不是多端口网络的轮数下界。双向 ring 若每 rank 能同时使用两个独立端口，可在第 k 轮与距离 `±3^k` 的 peers 交换互不重复的 partial results，使已覆盖人口三倍增长；`n=3^s` 时，全向量的一阶段 AllReduce 达到 `log3(n)` 轮，而分片 ReduceScatter→AllGather 用 `2log3(n)` 轮换较少传输量。选择仍须用每步 chunk×物理链路 congestion 核算 critical path，不由三进制轮数推出 bandwidth 或训练提速。[Trivance 的必要机制与对照](https://arxiv.org/html/2602.17254v1)仅在 SST packet-level 模拟、指定 ring/torus、端口与 latency 参数下验证；Bruck routing 与 recursive-doubling 端口也经调整，非任意 NCCL 部署比较。大 ring 消息中 Swing、Bucket 反而更快，非三次幂还有额外路由量；双端口调度、分片、归约与实现费用都要进入 step。端口不可并行、拥塞或完整负载收益不足时，保留已验证 Ring/Tree/原 doubling，而非只按较少轮数换算法。<!-- source-family:SF-2026-ARXIV-2602-17254 -->

**Hierarchical collective** 先利用节点内高速域，再执行跨节点操作，最后在节点内分发。它承认集群不是均匀全互联，而是多层 topology：

```text
GPU local links
-> node / switch domain
-> NIC and rail
-> inter-node fabric
```

所以不能写成“MPI 使用 Tree、NCCL 使用 Ring”。算法由 operation、payload、topology、runtime 版本与策略共同决定，profile 时需要记录实际选择。

当一个decode部署的rank组、通信轴与collective调用结构长期不变，topology还可以在部署期与调度一起选择，而不在每token重配光路：在固定accelerator端口预算内，把端口用于降低串行phase的fold/chord，或并联circuits增加payload带宽，让多个逻辑通信视图共用同一物理图。这里静态的是communication support，不是每对rank的bytes；小payload更受phase latency支配，大payload才可能更值得追加并联带宽，额外边也只有被实际schedule消费才有收益。

[Workload-static OCS的受限研究](https://arxiv.org/html/2611.05104v1#S3)只用graph/roofline与flit模型支持这条联合设计，未物理验证大规模部署；compute roofline偏乐观会放大通信占比与相对收益，balanced routing、未计主路径compute overlap和未实现router/capacity overflow也限制了动态MoE外推。Padding/bucketing或多plan会增加流量、状态与选择费用，改变router还要独立验质量；TDP及光器件内部功率投影不能当实测能效。部署形状、routing或端口可用性变化时，重验通信合同，保留packet-switched fabric与原collective；不从更低模拟TPOT批准硬tail SLO或故障恢复。
<!-- source-family:SF-2026-ARXIV-2611-05104 -->

## 当网络开始执行 Reduction：SHARP 与 CollNet

Ring、Tree 和 recursive doubling 默认由 endpoints 交换并归约 partial result，switch 只负责转发。这在通用网络、算子种类多或硬件卸载不可用时最容易验证；规模扩大后，上层链路会反复承载尚未聚合的数据，GPU/NIC 也要承担 reduction 与协议推进。SHARP 改变的是执行位置：它在 InfiniBand fabric 的 aggregation tree 中边转发边归约，使越靠近树根的数据越早合并，再把结果向下分发。Collective 的 group、operator 与 completion 语义仍由上层 runtime 拥有，switch 只是一个受限的 compute participant。

这条路线的四代演进，本质上是 workload 与共享边界逐步变化：

| SHARP 代际 | 约束变化 | 解决的主要压力 | 新的系统约束 |
| --- | --- | --- | --- |
| v1 | 从 endpoint reduction 扩展到面向科学计算的小消息 in-network reduction | 大规模 HPC collective 的 latency 与 host 参与 | 支持的消息、数据类型和 reduction operator 受硬件能力约束 |
| v2 | 增加面向 AI 大消息的 streaming aggregation | 梯度等大 payload 不能只靠小消息路径扩展 | Streaming tree 成为有限资源，早期一张网络主要服务单个 AI workload |
| v3 | 同一 topology 可建立多棵 aggregation trees | 多个 AI 作业需要并发使用 in-network compute | Tree、port、rail、quota 和隔离必须由 Aggregation Manager 统一分配 |
| v4 | 把公开支持方向扩展到更广的 AI collective algorithms | 训练不再只由单一 AllReduce 形态主导 | 公开资料尚不足以把内部算法、支持矩阵或性能写成通用保证，必须按实际平台验证 |

因此 v1→v4 不是“新版本让所有 collective 都自动更快”，而是 `small-message offload → streaming large-message reduction → multi-tenant resource sharing → broader collective coverage`。Network compute 越强，resource allocation、topology admission、telemetry 与 fallback 越不能留在隐式配置里。Floating-point reduction 顺序改变还可能产生数值差异；交换机资源耗尽、类型或 operator 不受支持、rail 对齐错误时，系统必须回退普通 NCCL network path，而不是让 collective 静默失效。

物理信道也能参与聚合，但不能因此继承数字collective的精确数值合同：无线AirComp让同组设备同时发送，经信道增益和功率校准后在接收端估计和，噪声仍进入更新。为避免全体设备互等，可只在组内收齐READY并同步发送，组间再异步交给参数server；[受限分组分支](https://arxiv.org/html/2507.05704v1)由此把同步边界缩小，并未取消它。分组同时改变straggler等待、数据支持和更新年龄，应共同保存参与集合、源版本、信道/功率与误差预算；已完成物理叠加也不等训练质量已验。原结果为虚拟设备和信道仿真，聚合能耗还可能高于同步AirComp基线，不授真实无线净速或非凸模型收敛保证。组构造、同步、信道测量、功率控制及独立数值/质量回归均费；同步/信道或质量预算不合时，保数字传输、较小可信组或原同步聚合，不让更少传输轮次批准任意模型等价。<!-- source-family:SF-2025-ARXIV-2507-05704 -->

数字链路丢失还可通过编码更新而非复制数据应对：每client先把local update交给指定邻居，由邻域形成带系数的partial sums；完整分支只有可解全sum才提交，否则重传或继续local，扩展分支则跨轮保留不完整和系数，恢复可解subset后平均。[CoGC/GC+的受限分支](https://arxiv.org/html/2507.05230v1)把全恢复与部分参与分成不同训练语义，不能把两者都叫同一无偏collective。部分平均的无偏要求同cardinality各subset等概率，异质links不自动满足；全部消息/系数的观察更不等单个Gaussian sum，邻居可见update、GC+可解个体，不授secure aggregation。应保存base/轮次、邻域/系数与rank、实际恢复集合和同步/重传策略，不补阈值文字冲突；CLT/Delta近似及打印的3σ²不授有限99.86%严格界。合成outage中的传输次数节省不是bit或墙钟净速，坏邻居链也可令全恢复失效。邻居消息、全部local训练、重传/存储与求解、参与偏置和质量回归均费；可解支持或净质量不合时保数字完整重传、较小可信组或明确有偏的参与策略，不由较少消息批准隐私、全局最优和任意故障下等价。

<!-- source-family:SF-2025-ARXIV-2507-05230 -->

卸载到Ethernet/RoCE交换机后，还要决定谁保存重传状态：完整终止连接、仅翻译header并让端点重传、增加逐跳ACK，是不同的实现分支，不是同一卸载能力的强弱标签。重传责任改变，buffer回收条件也须重验；端到端同步窗口下，一次聚合完成可能允许回收另一slot，逐跳ACK让各flow独立前进后，同样动作却会清掉较快rank仍在使用的数据。[EPIC的受限协议反例](https://arxiv.org/html/2605.18683v1#S5.SS1)以pipe的合法PSN范围和所有输出端最慢确认共同推进可写窗口，表明“已聚合”不等于“全体可回收”。其有限树/packet/loss模型检查不证明任意规模活性，真机也只实现一种模式；group、PSN、去重、数值顺序、SRAM与重传状态必须共同验收，并计入host拷贝和控制成本。整棵树资源无法原子取得、成员或状态失配时，全部释放或重建group并回退普通endpoint collective，不由网络ACK替训练step与checkpoint提交。<!-- source-family:SF-2026-ARXIV-2605-18683 -->

网络卸载还可能改变两种collective能否互相重叠，而不只减少一次归约的端点工作。若AllGather由switch multicast完成，每rank发得少、收得多；ReduceScatter由switch先归并非root贡献后交root本地相加，则发得多、收得少。令 `N` 为ranks数，`S` 为完整gather/RS输出buffer的字节量（含padding），而非每rank自有payload。全双工、line-rate且大消息主导时，单独一种的带宽下界可与ring相同，但同时运行两者能互补链路方向：每方向由ring的 `2(N−1)S/N` 降到 `S`。这要求持续维持两者在途，N=2也没有该收益，不是任意网络上“网内一定更快”。<!-- source-family:SF-2026-ARXIV-2610-36339 -->

[受限MoE prefill原型](https://arxiv.org/html/2610.36339v1#S3)以band流水重叠AG/FFN/RS，统一分片边界与单调epoch，空band仍推进counter并参加barrier；否则更细流水也会读未写数据或死锁。AG/RS会复制未被expert使用的tokens，低top-k或大EP下仍应比较稀疏all-to-all。四EP accelerators加第五switch emulator、OLMoE fp16与指定RoCE带宽的结果，不是实测交换机或Decode/SLO证书；TTFT与其倒数推导的throughput也不是两个独立收益。Padding/buffers、root本地归约、barrier、角色资源、profile/kernel variants及额外网络设备均计费；硬件接口、数值、方向重叠或净收益失配时，保留endpoint ring、稀疏all-to-all与较粗流水，不由emulator批准生产fabric。

低精度 payload 也不意味着树内每条链路都传同样窄的数据。Endpoint 可以在本地宽 accumulator 中归约，再输出目标格式；Core-INC 则可能需要把 partial accumulator 继续交给上游交换机。为了保留数值精度而扩大中间表示，便会增加这些链路的流量，抵消早聚合带来的部分节约。一种复杂的可选方案是：边缘先传低精度值，到首个实际执行 reduction 的交换机才 upcast，树内以宽 accumulator 继续归约，最后在 root downcast；首个 reduction 节点不一定是第一跳。因而要把 accumulator 位宽、upcast 位置与实际树拓扑一起预算，不能由输入 tensor 的 dtype 单独推导 fabric 内的 bytes。原源在其所分析的策略与树上指出，中间向上链路至少翻倍的数据量会侵蚀理想的 2× 流量节约；这不是所有网络、精度格式或 collective 的固定倍率。<!-- source-family:SF-2026-ARXIV-2601-19132 -->

另一条替代分支是 Edge-INC：按向量的 index range 分配归约责任，让对应 Network Interface 在本地保留宽 accumulator，避免在交换机间反复传递该表示。它与 Core-INC 可以组合，但并不消除 endpoint 链路负担；选择时仍需核实树拓扑、设备支持的类型和 operator、数值容差，以及中间表示的实际流量。类型支持或数值验证不满足时，普通 endpoint collective 仍是合理路径。这里采用的是数值表示与通信位置耦合这一约束，不把模型化的流量节约当作实测训练吞吐。<!-- source-family:SF-2026-ARXIV-2601-19132 -->

片上 collective 还有一种不同于跨节点 switch aggregation 的分支：router 不必复制完整浮点归约树，而可通过专用 operand/result 端口借用 compute tile 的算术单元。一个 AXI/规则二维 mesh 设计将 multicast 的多份响应归约、reduction 的响应分发分别纳入协议，再由 DCA 请求与 core 的 FPU 请求仲裁，用 tag、header buffer 和 valid-ready 保持结果去向及 backpressure。地址 mask 只表示受对齐与矩形子 mesh 约束的参与集合；它不能直接成为任意 NCCL process group 的实现，也不由局部同步逻辑证明所有网络负载无死锁。<!-- source-family:SF-2026-ARXIV-2603-26438 -->

[Collective-capable NoC 的受限设计对照](https://arxiv.org/html/2603.26438v1)以资源复用换 router 面积，但单个 wide router 只能合并两个输入，二维路径的第三个输入会降低吞吐，core 与 fabric 对同一 FPU 的争用也需调度。RTL primitive 测量与两种 GEMM 的解析性能/能耗估计是不同证据，不是实硅、完整模型或跨 GPU 训练加速。端口、同步、buffer、算术仲裁及数值归约顺序均有成本；group编码、operator/精度或工作量失配时，保留普通unicast/endpoint归约与已验collective路径，不能把通信移入fabric当无条件减少关键路径。<!-- source-family:SF-2026-ARXIV-2603-26438 -->

NCCL 的 CollNet 是“collective-capable network 如何进入 NCCL”的算法与插件接口，SHARP 是可以实现该能力的一种 InfiniBand fabric。两者不是同义词：`CollNetChain` 让节点内 ranks 沿 chain 汇聚到 network head，控制面较简单但串行深度可能成为瓶颈；`CollNetDirect` 让本地 peers 与多个 heads 建立更直接的 fan-in/fan-out，以更多连接、arity、NVSwitch/NIC topology 和 buffer 约束换并行带宽。NVLS 又是节点内 NVLink SHARP 路径，不应与跨节点 InfiniBand SHARP 混为一层。

选中了 CollNet，还要单独确认本次 collective 的发送和接收缓冲是否都能注册。[NCCL 2.21.5 的受限分支](https://github.com/NVIDIA/nccl/blob/v2.21.5-1/src/enqueue.cc#L683-L714)只在 CollNetDirect 或 CollNetChain、通信组满足注册资格且归约未落入排除的包装时尝试；在该版本的这条注册支路，任一节点有多个 rank 就不尝试注册。启用时可先尝试本地注册，发送侧未取得就不试接收；若有一侧未取得，只在启用 graph 注册的持久计划中再尝试。两侧都成功才用注册缓冲，否则保留普通缓冲路径，不换通信组或改变操作的结果归属。验收时分别记录实际算法与双侧注册结果，并计注册、复用和回退成本；不能由支持 SHARP 推用户缓冲一定可直达、无拷贝或端到端更快。<!-- source-family:SF-2024-NCCL-2-21-5-COLLNET-BUFFER -->

同一层次还要分开 operation 与 algorithm。调用 ReduceScatter 已经确定参与 group、输入分区和每个 rank 应得到的结果，NCCL 只在合法实现中选择 Ring、Tree、CollNet、PAT、NVLS 等数据流；它不会因为某个矩阵“看起来不大”就擅自缩小 process group，也不必永远把它映射成一个物理大环。如果 payload 太小而 participants 太多，`alpha`、同步和 topology 成本确实可能高于 local compute；正确修复是重新选择 parallel degree、process-group scope、bucket/chunk 与允许的 algorithm，而不是把 ReduceScatter 语义本身当成 Ring。

树算法的低轮次也受中间缓冲约束。对 AllGather，若合并后的数据能装进预分配的中转缓冲，[PAT 的有界聚合](https://arxiv.org/html/2506.20252v1#the-pat-algorithm)可以沿反向维度的 Bruck 调度，把多份小数据合并到对数级的网络依赖轮次中；单 rank 的数据变大、缓冲装不下时，就减少聚合层，切成独立子树，并在子树内线性推进，极端情况下只剩一棵线性推进的树。ReduceScatter 反向调度并执行归约，仍不能改变结果分片的归属。这里减少的是小消息的串行网络轮次，不是本地分块处理和计算调度的线性工作；后者会随 rank 数增长，也可能成为瓶颈。原文描述 NCCL 2.23 每节点一 rank 的跨节点实现，不替任意拓扑作性能保证。选择时应记录每 rank payload、可用中转缓冲、布局和实际算法，比对网络时延、本地开销与带宽；大消息或支持条件不合时，已验证的 Ring 仍是合理路径。<!-- source-family:SF-2025-ARXIV-2506-20252 -->

卸载也可以留在 accelerator endpoint，而不进入交换机 aggregation tree。通用设备由计算核心与通信栈分别推进 collective，在算子多变、硬件支持有限时最容易保留可移植路径；有专用网络组件的 endpoint 则可把通信交给 message engine，把 reduction-heavy collective 放到 near-memory compute，并让通信库融合 compute 与 collective kernels、runtime 在同一图中捕获和调度两者。[MTIA 当前公开架构的 Communication and transport / Runtime and firmware](https://ai.meta.com/blog/meta-mtia-scale-ai-chips-for-billions/)披露了这条组合路线。NIC chiplet 等继承组件不是本次首次发明声明，这也不是 SHARP 的直接代际演进；它改变的是 endpoint 内执行位置及编排边界。

相应的本书设计推断是：共同 capture 不能把 group、operator、依赖顺序或 completion 的正确性责任交给某个 message engine，runtime 仍须验证融合图与原 collective 语义一致，并记录 device/library/graph revision、支持的类型与算子、buffer 生命周期和资源占用。专用路径增加编译、通信资源与数值顺序耦合；支持矩阵、数值容差或恢复语义无法验证时，应回退未融合的通用 endpoint collective，而非静默改变操作。原文只是厂商架构披露，不提供 matched-workload 的端到端吞吐证明：300 的 R&R training 已生产，400 为实验室测试及部署路径，450/500 为未来计划；代际 MX8→MX4 峰值变化不能推出等精度 GenAI 训练或推理加速。<!-- source-family:SF-2026-META-MTIA-20260311 -->

<!-- semantic-body-binding:SF-2025-ARXIV-2511-06605:start -->
通信只需搬运、暂不需要一般归约算术时，还可以利用设备已有的 DMA engine，而不新增专用 message engine。但不占计算核心不等于小消息更快：host 生成命令、写队列并敲 doorbell、设备取得命令和各 engine 完成汇合都占时间；同时开更多 engine 虽增加复制并发，也增加控制与同步 fan-in。一条[受限 MI300X 分支](https://arxiv.org/html/2511.06605v1#S4)按消息尺寸选择命令组织：有硬件支持时，以一次读向两个目的写出的 broadcast 或双向原位 swap 合并复制，再比较单 engine 连续处理独立 copy 与多 engine 并行。它改变的是命令数、engine 数与数据依赖之间的取舍，不是任意 collective 都能化成同一种 copy；reduce-scatter 的归约算术仍须另有执行者。

若 buffer 地址及操作序列可预知，还可先把 poll、copy 和 completion 命令排好，待 producer-ready 信号出现后才推进数据。提前准备控制路径不授提前读取未完成的 activation，跨 kernel/DMA 的信号、可见性及最终 consumer completion 仍是正确性边界；peer-accessible buffer 不可用时，还要支付 staging 与额外同步。上述单节点微基准中，最优命令组合随消息尺寸与 AG/AA 改变，小消息 AG 优化后仍可能慢于 RCCL；producer 启动后的局部计时也没有包含全部 host 发起费用或完整模型训练。命令/队列、注册与 staging、共享链路争用和端到端回归均计费。命令支持、依赖或净收益不合时，保留计算核心驱动的成熟 collective、显式同步及原 buffer 路径，而不是由 SM-free 或单次复制加速批准全程通信免费。<!-- source-family:SF-2025-ARXIV-2511-06605 -->
<!-- semantic-body-binding:SF-2025-ARXIV-2511-06605:end -->

DMA搬运之后还要选择通信与计算各自的粒度，而不把两者一同切到最小：全互连拓扑中，shard级P2P可能闲置其它链路，更细通信可形成all-to-all，再由较大或融合GEMM消费已到buffer。细分却分别增加小算子利用率损失与并发争用，DMA只消部分计算竞争，不能免除HBM干扰、gather/scatter和launch成本。[FiCCO的受限八MI300X对照](https://arxiv.org/html/2512.10236v1#S5)因此按矩阵形状、算术强度与memory traffic选择不同调度；其2D拷贝是同大小1D copy模拟，不是已实现二维DMA，含归约算术的路径也未覆盖。应分别验数据依赖、拓扑利用、算子效率和完整关键路径，不能将局部GEMM/collective倍率当完整训练收益；启发式失选、短操作或净成本不合时，保较粗计算、原collective与显式同步。

<!-- source-family:SF-2025-ARXIV-2512-10236 -->

可编程卸载也可以放进保留通用网络接口的 NIC，而不要求交换机或 accelerator 接管全部协议。一个分层分支由 FPGA 上的 stream compute unit 处理已映射的快速数据流，未支持的路径仍走通用 slow path；Arm/Linux 负责控制、配置和聚合状态，不承担每个线速 packet 的任意计算。Flow/QP 到处理单元的映射、地址翻译、bitstream 与驱动共同定义卸载接口，算子不支持或配置失配时必须保留原网络路径。这与只把 reduction 移进 fabric 不同，但上层 collective 的 group、operator 和结果依赖仍不能改变。<!-- source-family:SF-2026-ARXIV-2604-15128 -->

[SCENIC 的必要原型证据](https://arxiv.org/html/2604.15128v1)还揭示一条 completion 边界：NIC 确认传输，不表示 GPU memory controller 已让消费者看到结果；其吞吐核验另轮询 GPU 内容，不能把网络 ACK 当 GPU 可读证书。100/200G FPGA microbench 和四节点 collective 不等完整大模型训练，梯度压缩训练仍未测。PCIe READ 瓶颈、部分 ASIC 更低 latency、重配置和小集固定开销均需保留，预装配置藏住一次切换也不证明所有切换无扰动。RTL/HLS、构建与驱动、状态/地址维护及 reconfiguration 都计费；未支持数据类型、GPU 可见性或总收益不可验时，回退通用 NIC/endpoint collective 与显式同步，不从线速 packet 处理批准训练 SLO。

网络还可以参与进度反馈而不执行 reduction。对 Ring 中不同 step/packet 进度的局部观测，可让 switch 为领先于慢流的流额外标记 ECN，并与普通拥塞标记作 OR，由端侧 DCQCN 调节发送。这改变的是反馈控制，不改变归约结果的算子或 collective completion owner；step/PSN proxy 只估计网络可见进度，不能直接当作所有 rank 已完成计算与通信的真值。metadata、观测窗口与标记策略必须同端侧 controller 一起版本化。<!-- source-family:SF-2026-ARXIV-2604-16880 -->

进度反馈增加 switch 状态、warm-up 与调参成本，也可能惩罚正常领先流。原文大规模部分是 ASTRA-sim 与人为缩短 compute 的设置，Tofino2/ConnectX6 的双流原型不是完整 LLM 训练证明，MoE/非 Ring 与开放协议映射仍未验收；不能把模拟收益与小原型合成生产吞吐。观测不足、流标签失准或基线回归时，应停用额外标记，保留普通 congestion control、成熟 Ring/Tree 或 SHARP 路径。这样数据算子卸载与进度控制可以共存，不能因为都发生在 fabric 就混成同一机制。<!-- source-family:SF-2026-ARXIV-2604-16880 -->

若交换机不能改，NIC 也不暴露足够的可编程逻辑，仍可把传输决策交给主机，而不把 GPU 数据绕经主存。[一种在现有 RDMA NIC 上的拆分](https://arxiv.org/html/2504.17307v1#S3.SS1)用 NIC 直接 DMA 搬 payload，控制信息交给 CPU 做拥塞和选路；在 UC 或 UD 路径，重传等可靠性由软件负责，RC 仍可保留 NIC 的可靠性逻辑。这改变谁做传输决策，不改 collective 的参与者、结果和完成条件。逐包决策会消耗 CPU；UC/RC 可按同路径的数据块合并控制，换掉一部分控制精度，不能把同样的 NIC 分段能力套到 UD。选择时同时比较 CPU、队列、反馈延迟及同负载 collective 完成时间；原型在特定 EFA 大消息 All-to-All 上获益，不代表同环境的大 AllReduce 也改善，更不等于完整训练加速。CPU 预算、NIC 暴露信号或负载不合时，保留硬件传输路径。<!-- source-family:SF-2025-ARXIV-2504-17307 -->

## MPI、NCCL、UCX、UCC 与 NIXL 的边界

这些名字经常出现在同一张系统图里，但并不位于同一个抽象层，也不是线性替代关系：

| 组件 | 稳定责任 | 不应被误解为 |
| --- | --- | --- |
| MPI | 并行编程与通信标准；定义 communicator、P2P、collective 等语义 | 某一种固定 collective 算法或 transport |
| NCCL | 面向 NVIDIA GPU 的 topology-aware collective 与 P2P library，并与 CUDA execution/stream 协作 | 通用分布式作业控制面 |
| UCX | 为 HPC/AI runtime 提供低层 communication primitives 与 transport abstraction | 完整训练框架或 collective 语义的唯一 owner |
| UCC | 提供 group collective API 与实现，可结合 UCX 等通信能力 | 只负责在其他 collective 库之间做静态转发 |
| NIXL | 为 AI inference 的 GPU、CPU 与 storage memory domains 提供 point-to-point data movement abstraction | AllReduce 的后继，或请求 routing/admission 系统 |

PyTorch、Megatron 等上层 runtime 可以选择或组合不同 backend。Backend 支持矩阵也具有版本和硬件边界：例如 PyTorch 文档中的 XCCL 指向 Intel XPU backend，并不是可以替换成任意厂商库的通用占位符。

### 从静态通信配置到受验证的 Collective Policy

固定 topology、collective 和 chunk policy 最容易重放，也是规模较小、网络稳定时的合理默认。集群扩大后，payload、链路拥塞和 rank placement 会随 step 或 phase 改变；若仍依赖动态 hook 或运维脚本修改通信路径，实际执行的 policy、顺序和失败边界就无法与训练 step 一起复算。一个更受约束的分支在通信策略 callback 入口使用按受限语言和 helper 合同验证的程序，并核对资源访问及 ABI，再允许它影响传输或调度：

```text
versioned collective policy
→ restricted policy program
→ verifier and ABI check
→ policy-callback execution
→ completion / failure receipt
```

通信 runtime 仍拥有 collective 语义、participant ordering 与 completion；policy 只拥有已授权的选择空间，不能改写 tensor、group 或 optimizer-step identity。这提高了策略演进的可审计性，却以表达能力、verifier 维护和版本兼容为代价；固定拓扑或策略很少变化时，静态 NCCL 配置仍更简单。Verifier acceptance 只覆盖验证器及受信运行时假设内的 memory/control-safety 条件，并不证明策略在语义和性能上合理：一个 memory-safe 的错误 collective policy 仍可能通过验证并显著降低吞吐，因此上线前还需要 operator 语义检查、性能验证与回退条件。Exact-v1 证据只覆盖 `arXiv:2603.11438v1` §3.3 的架构、§5.1 的 CPU/GPU 开销、§5.2 的 verifier rejection 与 hot reload，以及 §5.3 的 policy case studies；§7 所述边界不支持外推到任意策略、故障条件或生产集群。<!-- source-family:SF-2026-ARXIV-2603-11438 -->

策略可在运行中替换时，还要把“新程序可执行”与“旧调用已经结束”分开。一个受限更新协议先验证并编译新程序，再原子替换 callback 读取的函数指针；在飞调用继续执行旧程序，旧程序要等这些调用 drain 后才能回收，验证失败则保留原策略。Profiler 写入、tuner 读取的 typed map 让观测可跨插件消费，但 map schema、communicator 身份与遥测有效期仍需配套验收；原子字段访问不能代替跨状态的一致更新。

这个边界只允许单次 callback 看到可接受的程序，不自动保证所有 rank 同时换版、一次 collective 内决策相同或控制回路稳定。[受限 NCCLbpf 实验](https://arxiv.org/html/2603.11438v1)只测单节点八 GPU；CPU 策略调用的纳秒开销不能代替完整 GPU 路径，小消息仍有框架费用，验证通过的坏策略也能严重降速。验证、JIT、map 访问、warmup 和旧调用排空均计成本；helper/运行时缺陷、状态 schema 失配或跨 rank 行为无法验证时，保留原策略、静态配置或受控重启，不以热切换测试签任意生产安全。

#### 退化链路仍在线时，Collective 需要 Bandwidth-state Schedule

<!-- semantic-body-binding:SF-OPTCC-ASYMMETRIC-ALLREDUCE:start -->
正常 Ring/Tree 假设参与链路的带宽差异有限；少数链路降速但未断开时，沿用健康拓扑最容易恢复，却会让整次 AllReduce 被最慢阶段拖住。此时调度器可以把当前链路 bandwidth state、participant ordering、chunk assignment 与 collective lower bound 一起纳入计划，在不改变 reduction 结果与 step barrier 的前提下重排数据流。Network monitor 提供测量，planner 只提出 schedule，communication runtime 仍拥有 collective semantics、completion 与故障判定。

重排不能简单跳过慢rank，因为它仍拥有必须归约的数据，也必须取得最终结果。一条带宽主导的条件分支先让健康ranks在快速ring上reduce-scatter自身贡献，再将各section的partial交给慢rank合入其本地贡献并回送，最后由健康ring完成allgather；不同segment按readiness流水，使慢NIC传输与健康ring处理重叠，而不是让每次健康通信都等待慢链路。[OptCC的四阶段设计](https://arxiv.org/html/2606.01680v1#S4)仍须遵守端口方向、数据依赖及完整归约/完成边界，浮点重排也不自动保持bitwise结果。更多chunks、同步与启动/排空都有成本；作者评价为SimAI配置模拟，不是实机训练或SLO验证，多个straggler的正文结果也不支持统一照抄摘要的额外开销区间。固定消息延迟、动态故障或带宽估计失配时，须重验净step收益，保留原collective及作业层恢复，不由模型下界批准任意拓扑的最优或生产提速。

这条分支用探测、重排和更复杂的 failure handling 换取 degraded-but-live 条件下的完成时间；带宽估计过期、链路状态震荡或额外同步开销可能使它反而更慢。理论 lower bound 只约束给定故障模型与拓扑，不能证明未知网络上的全局最优，也不能把慢链路当成健康链路。状态不可信、故障超出模型或集群稳定时，应回退经过验证的普通 Ring/Tree/hierarchical collective，必要时由作业层重启或缩容。现有证据只覆盖论文披露的链路退化模型与实验环境。
<!-- semantic-body-binding:SF-OPTCC-ASYMMETRIC-ALLREDUCE:end -->

若训练允许近似更新，另一条分支才会用截止时间换取少等慢路径，代价是某些没到齐的梯度不进入本轮归约。[Ultima 首版](https://arxiv.org/pdf/2310.06993v1#page=10)的 Table 3 在六节点 VGG-19 下把两笔账分开：等待参数取 1% 时丢失 0.993% 的梯度字节、归约耗时 230.52 ms，取 20% 时表列 0.00000%、279.48 ms；后者只是该工作点未观测到丢失，不是可靠全量交付的保证，也不是端到端训练墙钟。旋转变换可分散缺失误差，但也增加计算开销；Fig. 15 的 1% 丢失组反而更晚达到收敛精度。只有作业明确允许近似、且能监控缺失与收敛并检验达到同一质量目标的时间，才考虑有界等待；要求完整更新、缺失偏置或收敛不可控时，仍应可靠收齐，必要时由作业层恢复。<!-- source-family:SF-2023-ARXIV-2310-06993 -->

即使每条链路都正常，单次 AllReduce 是否需要同时启用两条网络路径也取决于消息大小。[Nezha 首版 §IV–V](https://arxiv.org/html/2405.17870v1#S4)在启动延迟占主导的小消息上只走测得最快的一条路径；大消息才按实测完成时间为各路径分片，同构 TCP 可等分，异构链路则要按消息大小和节点配置选择比例。每条路径各自推进所负责的那一段，运行时等结果缓冲全部就绪再交付，不能因快的一段完成就释放整个缓冲。分片、额外启动、线程同步与 CPU／内存争用都计入实际完成时间。作者的 Gloo 微基准用 CPU 做计算，训练证据来自有限节点上的 AlexNet／VGG-11；其中异构组合也有退步。新增路径在实测形状上盖不住这些开销时，继续用经过验证的单路径。<!-- source-family:SF-2024-ARXIV-2405-17870 -->

#### Overlap 不是免费隐藏：Communication 与 Compute 共享资源预算

把通信尽早异步发出，在通信引擎与计算单元互不干扰时，是最简单也最有效的 overlap 基线；现代 GPU 上的 collective、copy 与 kernel 却会共同消耗 SM、memory bandwidth、NIC injection 和调度队列。此时“把更多资源给通信”既可能缩短 exposed communication，也可能拖慢与它重叠的 compute，静态最大并发不再等于最短 step time。更稳健的 planner 先对同一 overlap group 建立 contention-aware cost model，再按边际收益排序并搜索 communication resource allocation：若最小通信配额已经被计算完全隐藏，就不再扩张；若最大配额仍无法隐藏，则在端点比较；中间区域才寻找通信时间与受干扰计算时间的平衡点。

训练 schedule 拥有 dependency 与允许重叠的窗口，communication planner 只拥有窗口内资源分配，optimizer-step completion 仍是最终提交边界。它用 profiling、模型误差和搜索开销换取更短 critical path；workload、kernel、拓扑或并行度漂移后，旧模型可能造成反向干扰，必须重新 profile 或回退保守静态配额。`arXiv:2602.20656v1` 的 exact-v1 只支持 §3.1～§3.4 的 contention model、priority metric 与 search method，以及 §4 披露环境中的作者结果，不证明任意 collective、GPU 或训练图都能获得同类收益。

<!-- source-family:SF-2026-ARXIV-2602-20656 -->

当单机消费GPU不能直接peer访问时，host staging不必只是额外绕路：参数本来就要经过主存，便可在一次optimizer step后的首个forward更新host副本，让同step后续累积与backward复用；缓存的有效期绑定参数revision，不能跨更新静默沿用。这种拓扑下，应分别比较权重和梯度的分片顺序、传输dtype与实际搬运量，而不是把更高ZeRO stage当固定优先级。Host缓存和显存双buffer仍占内存，主存带宽或计算窗口不足时，搬运不能免费隐藏。

通信kernel占用SM成为瓶颈时，还可把ReduceScatter拆为本地累加、copy-engine轮转搬运和最终SM归约；copy engine只移动字节，归约和结果readiness仍须显式完成。[消费卡的受限对照](https://arxiv.org/html/2512.15306v1#S3.SS2)中这一分工比NCCL更有效，peer可用的专业卡增益却小，不能推成通用库替代或无死锁保证。分片身份、参数时钟、scratch回收与collective入队顺序要共同保持；host驻留、拷贝/归约、低精度转换和完整step质量回归均计费。拓扑、同步或净收益无法验证时，保留普通collective与保守分片，不由较高MFU批准长期低精度等价。
<!-- source-family:SF-2025-ARXIV-2512-15306 -->

对纯数据搬运，还可把同步一并移出 SM：节点内用 copy engine，跨域由 CPU proxy 驱动 RDMA，再用 stream-ordered memory wait/write 连接源数据 ready、传输完成与后续 GPU 消费。[受限 zero-SM 实现](https://arxiv.org/html/2611.18075v1#S3)依赖对称注册窗口及后端的 payload-before-signal 顺序，不让 descriptor 已入队替源张量就绪；规约仍需另找算术执行者。普通 stream 的递增序号也不能原样交给重复 replay 的 CUDA Graph，因为捕获的固定等待值可能被上次信号满足，图内须另保本次 set/reset 与确认状态。这样释放 SM，却增加 host issue、proxy 核心、固定信号延迟和 CE/HBM 竞争；大搬运且 GPU-bound 才可能摊薄，深 pipeline 的额外收益还可能来自移除 rendezvous，而非只来自空出的 SM。图/窗口生命周期、并发流量或净 step 收益不合时，保原对称内存 kernel、两侧握手与显式等待，不由 zero-SM 名称批准无争用、任意图 replay 正确或统一加速。<!-- source-family:SF-2026-ARXIV-2611-18075 -->

如果要搬的不是一份已经算好的结果，而是还要归约的梯度，CPU 也可以充当算术执行者。[Fire-Flyer 首版 §IV](https://arxiv.org/html/2408.14158v1#S4)在 PCIe A100 与 EPYC 约束下让 GPU 梯度先到主存，CPU 等分块到齐后用向量指令做节点内归约，节点结果经 RDMA 路径做跨节点归约，最后把完整结果送回 GPU。这样减少了 GPU SM 上的归约工作，却把压力移到了 CPU 内存及 NUMA 放置、PCIe 根端口和 NIC 路径；成对 NVLink 可以先处理一部分本地归约、减少入主存的流量，不能免掉剩余等待和搬运。这个分支对特定 P2P 弱、host 尚有余量的机器有意义；在快 GPU 直连或 host 已饱和的机器上，应保留 GPU collective 作为对照，比较同精度、同负载的完整 step、与计算的争用以及结果就绪顺序。<!-- source-family:SF-2024-ARXIV-2408-14158 -->

若原图根本没有足够的独立计算，另一个分支是主动改变模型的依赖，而不只重排同一图。可让下一Attention或MLP先消费缺少相邻子层输出的旧/部分residual，通信完成后再把该结果加回后续状态；这样让一段计算跨过dispatch或combine等待，但不是跳过结果，也不是让所有未来层一直使用旧值。运行时仍须在真正消费者前等待相应collective完成，并保留路由、buffer和梯度依赖。参数形状不变不代表函数等价，这类结构转换不属于保持原operator的透明并行化。

[受限残差改接研究](https://arxiv.org/html/2511.11505v1#S3)需要再以原模型自蒸馏恢复局部质量；直接转换可能严重退化，额外token、选参与早停不可从加速账单中删掉。质量恢复与runtime提速须分别绑定checkpoint、训练预算、模型层数、硬件、精度与输入/batch；局部prefill或通信隐藏率不替完整step和服务SLO，六层大模型切片也不替完整大模型训练。所有蒸馏、profiling、异步handle/同步与独立能力回归均计费；质量不稳、消费者readiness或buffer生命期无法验证时，保留原连接和普通显式等待，不由更多overlap批准无损能力、任意框架兼容或生产净速。<!-- source-family:SF-2025-ARXIV-2511-11505 -->

一个更窄的runtime控制是用GEMM tile改变每block的shared-memory需求和驻留数，为collective留下可共驻资源，再把communication stream设为较高priority；优先级只在资源可用时生效，不会抢占已驻留的compute block。Events仍须保证本次tensor先算出，再启动其通信；后续GEMM能否与前次collective并行，要由真实训练依赖证明，而不能照搬独立microbenchmark的跨iteration流水。[四平台有限对照](https://arxiv.org/html/2606.09200v1#S3)显示，压低occupancy可能改善overlap ratio却损失GEMM吞吐，MI250X高block-count下priority也可更慢。Tile/profile搜索、共享资源与同步成本全计费；依赖、共驻或完整step收益不合时，保普通stream/event、保守配额与顺序执行，不由局部重叠率批准训练提速。<!-- source-family:SF-2026-ARXIV-2606-09200 -->

当规划目标从最短 step time 变成给定时间下的能耗，GPU frequency 也不能在 overlap schedule 定好后独立附加。降频会改变计算持续时间、通信所需 SM 的相对收益及合适的 launch 位置；同一通信配额在一个频率下被计算隐藏，在另一个频率下却可能成为尾部瓶颈。Planner 应在 dependency-free 的允许窗口内，联合比较 frequency、communication resource allocation 与 launch placement 的 time–energy frontier，并保持原 collective、tensor readiness 与 step completion 语义。频率切换有毫秒级成本时，同一 microbatch 内采用统一频率可以限制切换开销，而不是假定每个短 kernel 都能免费独立调频。<!-- source-family:SF-2026-ARXIV-2601-17654 -->

这条分支增加候选 profiling、温度与能量测量控制及重新规划成本；切得过小的 compute microbatch 还会降低 arithmetic intensity，让 sequential execution 比 overlap 更省电。Workload、frequency policy、kernel 或拓扑变化后，应重新测量完整 time/energy 点，不能沿用旧的 overlap 最优解；搜索成本不值得或结果不稳定时，静态频率、保守配额与顺序执行仍是合理选择。[Kareus 的受限证据](https://arxiv.org/html/2601.17654v1)只在两节点共 16 张 A100 的 Llama3.2-3B/Qwen3-1.7B 配置中实测，70B 与 1,280～10,240 GPU 部分是 emulation；它不证明任意硬件、数值精度或完整长训练都保持质量，也不授频率与功耗的普适立方关系。

允许重排的窗口内，还要区别 AllGather 与 ReduceScatter 的计算顺序。AG 可先计算本 rank 已持有的 slice，收到后续 slice 再消费；RS 则优先计算需要外送/归约的 partial output，把只需本地保留的 slice 留到最后，以便网络处理此前的部分。它通过暴露算子内部依赖减少尾部等待，不改 group、分区或 reduction 语义，也不意味着每轮通信可以取消 wait。P2P buffer generation、发送/接收完成、partial-result readiness 与重排后的归约数值必须显式绑定。<!-- source-family:SF-2026-ARXIV-2604-24013 -->

这增加切片、暂存、事件与 compute/communication contention 成本；短 slice、错误的依赖次序或数值路径变化可能让它更慢或不正确。[FlashOverlap exact-v1 §3.2/Algorithms 1–2/§5](https://arxiv.org/html/2604.24013v1)仅验证有限 TP/SP 的 MLP/attention layer forward，不能推出消灭同步、bitwise 等价、完整训练收敛或故障恢复保证。无法验证结果就绪、buffer 生命周期、精度或 profile 时，回退原 collective/普通 data slicing，最终 optimizer-step barrier 继续持有提交权。

若MoE算子结构与shape bucket在稳定训练阶段可预知，还可以把通信本身编译成device任务，与矩阵和向量计算共同排程：先声明算子依赖和合法SplitSpec，沿图传播tile分区，保留GMM的K归约维度；不满足上游分区就退回unsplit。编译器再生成异构compute/vector两类队列及event阈值，runtime仅取任务、等依赖和触发后继。单向remote-write须等数据对接收者globally visible才更新完成event；队列次序不替代跨队列readiness，提早发信号会把“已发送”误当“可读”。

[HyperParallel-MoE的Ascend A3实现](https://arxiv.org/html/2605.23764v1#S4)展示这种tile级组合，但静态计划只能在既定依赖、分区和硬件语义内重排，不能由DAG或一个event名推导任意队列实现无死锁。SSC编译、shape失配重编译、metadata/event和buffer维护都有费；64A3/bf16受测MoE的balanced模块收益不等sampled-natural整步收益，较小8K微基准还反退。新shape、路由布局或完成语义无法验证时，保留unsplit、普通collective与显式阶段同步，以数值和完整step验收，不把局部通信隐藏当全模型等比提速或任意GPU兼容。<!-- source-family:SF-2026-ARXIV-2605-23764 -->

通信配额之外，collective kernel 本身也能改变争用方式。在 peer access 可用的节点内，可先把 tensor 划成由各 rank 负责的 shard，owner 拉取各 peer 的贡献并归约，再把最终 shard 分发给其他参与者；TMA 将搬运与 shared-memory 内的逐元素归约分成异步流水，减少普通 SM 搬运指令。但 load 完成、归约/store 完成与 stage 回收是不同条件：上一轮写入尚未完成就复用 staging slot，会覆盖未消费数据。输入 readiness、所有 shard 的最终 drain 与 collective completion 仍归 runtime，而非由更早发出的异步指令证明。<!-- source-family:SF-2026-ARXIV-2610-07098 -->

这条路径用 staging buffer、barrier/FIFO、peer 访问条件与离线 CTA 配置换取较少的搬运争用；配置选择依据相近 payload 的 profile，不保证全局最优，也不把 CTA 数当作空闲 SM 数。[受限 T-CCL 证据](https://arxiv.org/html/2610.07098v1)只有双 H100 NVL 与四 GH200 节点内测试，小消息和小 GEMM overlap 存在反收益；vLLM 端到端结果关闭 CUDA Graph，不能签 graph-enabled serving 的收益。NCCL 的普通/对称内存路径与特定版本的 TMA profiling 也应分开，不能推断新版本均没有该机制。拓扑、stage 生命周期或完整 critical path 无法验证时，保留 NCCL、较保守的 buffer 深度或顺序 collective，而非用局部带宽替代训练/推理验收。

### 单一路径 P2P 到可重放的多路径传输

单一 NVLink 或 PCIe/host 路径在消息小、拓扑稳定或额外调度成本占主导时最简单。单一路径成为瓶颈而另一条链路仍有余量时，可把同一 GPU transfer 拆到多个 transport，并把固定的 launch、copy 与 synchronization 序列捕获为可重放执行图。

<!-- semantic-body-binding:SF-2026-ARXIV-2604-22228:start -->
这里要分开两个增量。多路径调度把 payload 同时放到 NVLink 与 host/PCIe path，收益来自利用闲置链路；CUDA Graph 只把可重复的 launch、copy 与 synchronization 固化为 replay，收益来自减少 host orchestration。新增状态因此包括 topology/route identity、分片、各路径 completion，以及 graph capture 条件、buffer lifetime 与失效规则。通信 runtime 拥有路径与 completion，训练图只能消费已完成的 tensor。

多路径会增加分片、尾部不均和双向 host-path 竞争；Graph 又增加 capture/memory 成本，并要求 shape 与控制流可重复。Exact-v1 显示 Graph 相对 non-Graph multipath 的额外增益有限，主要出现在大消息和重复执行；小消息或 bidirectional host path 可能无益甚至退化。拓扑变化、shape/控制流动态或任一层收益不足时，应分别回退 non-Graph multipath、单路径或显式异步传输。作者只在四 GPU NVLink/PCIe 的 OMB 合同中验证 UCX 集成，不证明其他拓扑、collective 或端到端训练普遍加速。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-22228:end -->

有些 PCIe 节点没有 GPU 间 P2P，host memory 不再只是备用路径，而是所有 participant 共有的通信介质。此时 ring 每 hop 都再经 host upload/download，可改为各 source 一次发布连续 shard、各 receiver 直接取；dispatch 因此减少 relay bytes，而 GPU 端 combine reduction 主要缩短依赖链，未必减少总 bytes。大 prefill 可用分离的双向 DMA streams 搬运并让 SM 做 expert 计算，完成 flag 与 payload 分离、按 sender 就绪消费；ready 不授覆盖 buffer，双 buffer 仍需最后 receiver 的 consumption credit 才复用。

DMA 也不应成为全 phase 统一规则。ThunderEP 在 decode 保留 SM 搬运，让 captured graph 按 device round 切换 staging buffer；细粒度 routing-aware DMA 又因 CPU 读 metadata 和小请求开销放弃，保留 AllGather/ReduceScatter。受限单 NUMA 六 consumer GPU 实验支持这些选择，但 N=2 无 dispatch traffic 优势、大 combine 接近原 bandwidth，CPU reduction 还会与 host DRAM 争资源。Chunk、pinning、polling 与 buffer 维护付费，平均通信/推理收益不替数值或生产 tail 验收；P2P 可用、拓扑变化、payload 很小或 profile 失准时，普通 NCCL 和显式阶段同步仍合理，而不是宣称 host staged ring 普遍失效。[必要机制与反证](https://arxiv.org/html/2609.40093v1)。<!-- source-family:SF-2026-ARXIV-2609-40093 -->

小EP还有一条改变logical traffic而非只选物理路径的分支：当rank数少、每token仍激活多个expert且PCIe交换成为瓶颈时，可先AllGather未排序token，在每rank重复gate/sort，只计算本地expert，再把同token的本地加权贡献先归成一份partial后交换、最终合并。[SmallEP的受限设计](https://arxiv.org/html/2606.10493v1#S3.SS2)用输入复制和重复门控换掉部分按expert展开的dispatch/combine，收益依rank数、激活数与真实拓扑，不是大EP也应复制全batch。完整token驻留、gate/sort、partialbuffer、交换及dtype字节都计费，weightedpartial必须保原token/expert/route和归回位置；局部通信与20K单层延迟改善不签完整服务SLO，短前缀还可能由权重搬运主导。rank增多、稀疏收益不足、容量或质量回归时，保留普通路由后All-to-All与原collective，而不从小EP人口推导任意GPU数、tail或训练反向同样加速。<!-- source-family:SF-2026-ARXIV-2606-10493 -->

不改变路由和 expert placement，也可以取消作为单独阶段的全局布局转换。Expert-major 的消费布局和 device-major 的传输布局不一致时，[FUSCO](https://arxiv.org/html/2512.22036v1#S3)用片段描述符把聚集读与目的写融进搬运，分别表达跨节点转发和 expert 末端落位；同一目的节点里的多个 expert 消费同一 token 时，可先减少跨节点副本，再分发给各逻辑消费者。这与重复 gate 或更改 router 不同：描述符必须保实际路由到最终 token/expert 的映射，共用传输不等于共享计算。描述符生成、转发缓冲、本地分派和完成信号仍计费；低流量时额外准备不易摊销，发送侧贪心打散也不保证接收端均衡。应保显式 pack 与已验 collective，按完整训练步或推理请求对照，不能用高压力通信点承诺普遍净速。<!-- source-family:SF-2025-ARXIV-2512-22036 -->

MoE 的 token→expert skew 又把问题从“单条 P2P 有多条路径”推进到“同一 All-to-Allv 的多个目的地如何共同占用链路”。Expert placement 可以缓解计算热点，却不能独自保证 dispatch/combine 不撞上同一 GPU–NIC rail。通信层可按实测容量归一链路拥塞，在 collective 执行边界拆分较大的流量，经中间 GPU 与 rail-matched NIC 转发；路径规划只改变传输，token→expert、participant ordering、重组及 completion 仍归 collective runtime。这样增加 relay GPU 的 memory/compute 占用、buffer 与排序状态、测量时效和规划开销；小消息或轻微 skew 时应回退直接路径，不能因 microbenchmark 的通信增益宣称整段 MoE 等比提速。<!-- source-family:SF-2026-ARXIV-2604-00317 -->

作者在两节点八 GPU 的受限 EP benchmark 中分别评估 skewed All-to-Allv 与含 expert compute 的 MoE block；二者收益不同，未证明任意训练反向通信、拓扑、负载或生产故障恢复都受益。它与上段 P2P 多路径是通信问题的不同粒度，不替代静态 EP、expert replication 或已有的 token placement 选择。

<!-- semantic-body-binding:SF-2026-ARXIV-2610-03415:start -->
固定 token→expert、placement 和 logical demand matrix 后，物理执行还须分开两个维度：source 端把每个 destination slice 分到 eligible rails，缓解空间偏斜；控制同时向同一 receiver 发送的 peers，缓解时间上的 incast。Rail-symmetric、egress→ingress 为固定双射时，source-local quotas 能约束单个 source 的入流贡献，但不自动保证所有 source 合起来全局均等。可复用的 cyclic peer waves 让每节点每 wave 至多一个 incoming/outgoing peer，代价是更多顺序 waves；dispatch 与 combine 必须沿同一已保存的 owner→proxy/return metadata，保持原 token/expert 身份与 completion。

局部再分配、packing、workspace 和串行 waves 都可能吃掉收益，因此应按实测 payload、rail skew 与 receiver concentration 选择路径，并把 profile 限在校准邻域，而不是让低 incast 工作也强制执行全部控制。[RailWave 的 32×H800/H20 评价](https://arxiv.org/html/2610.03415v1)是 GLM 路由记录驱动的通信回放；headline 计时排除 CPU planning、index 和 prepacking，不能作为完整训练 step 的加速，配置还支付约4.11GiB/GPU workspace。未知 topology、原需求已均衡或额外成本过高时，重校并保留直接/轻路径；不从通信 quantile 之和推导整步 tail，也不让选路器改写 router 或 optimizer 合同。
<!-- semantic-body-binding:SF-2026-ARXIV-2610-03415:end -->

两级 fabric 还有一条更明确的条件构造：先在快的 intra-server 链路上重新分配整数 packet 的发送/接收位置，保持每个 server pair 的 aggregate 不变，再分别做 block-level 与 server-level matching 分解，把局部 GPU matching 组装到同一全局时刻。这不同于重新分配 expert；payload 身份与最终归位仍由通信 runtime 保持。每个 block 的最大 row/column demand 决定其 scale，server scale 矩阵的最大 row/column sum 决定理想 schedule 长度；padding 与 local shuffle/restore 仍付费，另一瓶颈未变时不能宣称所有 completion 严格下降。<!-- source-family:SF-2026-ARXIV-2602-22756 -->

动态 frame 可以缓存本帧到达、下帧清空该 backlog，但 [有限 expected-frame 结论](https://arxiv.org/html/2602.22756v1)依赖等长 packet、两级理想 crossbar、独立 Poisson 到达与各 server aggregate 的归一输入/输出负载严格小于1；不是任意突发、真实多跳网络或故障恢复稳定性。8 servers×2 GPUs 的同 aggregate uniform/hotspot 模拟只切换 balancing，支持 micro-skew 的局部改进，并未计真实 GPU shuffle、buffer 与协议费用。额外搬运不合算、需求已均衡或拓扑条件不成立时，保留直接 collective/已有 placement，先独立验证数据重组、completion 与实际端到端成本。

框架增加新 communication backend 时，真正需要保护的是上层 collective contract，
而不是旧 backend 的内部偶然行为。PyTorch 2.13 的 `torchcomms` 接入是一个版本化案例：
它同时带来 subgroup 创建、命名、错误暴露与 out-of-tree backend 兼容性的调整。这类发布
不能证明某 backend 在所有集群上更快；它说明 backend 可插拔之后，初始化时机、group
语义、completion、错误与 observability 都必须成为显式接口，而不能依赖静默 fallback。

真正稳定的选择问题是：

```text
required semantics
-> participant and memory domains
-> topology and transport capabilities
-> runtime integration and completion model
-> measured behavior under target workload
```

### Collective 进入计算图后，Completion 也成为 Autograd 语义

传统 imperative collective 在 forward/backward 外部显式调用，最容易观察 group ordering 与 completion；
compiler capture、functionalization 和 differentiable programming 则要求 collective 以 value-producing operator
进入图，并为 backward 定义对应通信。此时 API 可组合性提高，但正确性边界也从“调用返回”扩展为：

```text
functional tensor value
+ process-group identity and ordering
+ async work / completion handle
+ autograd formula
+ compiler capture and replay semantics
```

异步 tensor 若在 communication 完成前被下游 kernel 消费，会产生 readiness bug；不同 rank 的 graph rewrite
若改变 collective order，仍可能 deadlock。Out-of-place functional form也不会自动消除 buffer lifetime 与
alias 问题。PyTorch 2.11 的版本化实现说明 collective 可以进入 autograd/compiler interface，但不证明所有
backend、subgroup 或图变换已经共享稳定语义。控制流动态、failure isolation 或调试透明度优先时，显式
imperative collective 仍是合理分支。

全批对比损失不必让每张卡复制整张相似度矩阵。当全局特征能放下、但全矩阵过贵时，可以先聚集全局图文特征，在两个对比方向上都只物化各 rank 自有 anchor 对全局样本的行。[DisCo-CLIP v1](https://arxiv.org/html/2304.08480v1#S3)因此把每卡每个方向的相似矩阵从 `B²` 缩到 `B²/N`，再归约远端特征的梯度贡献，交给持有该特征的 rank 继续反向。正例配对和归一范围仍是全局的，不因分行而改，也不能据代数等价承诺低精度逐位相同。这个工作点依然付全局特征驻留、聚集和梯度归约费用；若特征本身装不下，再考虑沿环逐片读取及反向重算。两种工作点都应分开测特征与矩阵峰值、归约时间和完整训练步，不能把一方的实验倍率移给另一方。<!-- source-family:SF-2023-ARXIV-2304-08480 -->

数据并行的全批对比损失还需要在没有物化全局相似度矩阵时保持相同的正例配对与归一范围。每个 rank 保持本地图像 anchor 行，沿环依次读取各 rank 的文本分片，以稳定的 log-sum-exp 累加每行的全局分母；正例分数仍由原全局样本配对取得，不能按局部下标重复认领。反向使用保存的同一分母重算当前 tile，再累加本地图像梯度；当前文本分片的梯度随轮转合并各 rank 的贡献，最终回到持有该分片的 rank 后才能交给编码器。[Inf-CL 的受限实现](https://arxiv.org/html/2410.17243v1#S3.SS2)在实数算术下保留原配对与目标，仍需完整遍历有效配对、搬运特征及梯度并遵守相同轮次。分块减掉的是中间矩阵的存储，重算、通信并没有消失，浮点归约也须配对回归。当分片身份、分母初值与梯度完成边界不可靠时，保留可验收的显式全局聚合与较小批次，由目标损失和完整训练步骤分别验收。<!-- source-family:SF-2024-ARXIV-2410-17243 -->

普通异构 task wrapper 也不能把函数返回当作内部设备工作完成。每次 native async API 调用登记 event/counter，wrapper 返回后仍保留 dependency；polling 确认全部计数归零才释放下游，blocking API 则可改为非阻塞调用与 task suspend/resume，避免占住 CPU executor。Buffer、stream/context、event 寿命和异常仍由 runtime 拥有，不因 CUDA/SYCL/Triton 同处 DAG 就统一了编译与内存语义。共享 CPU executor 能缓解库线程 oversubscription，却不能消除细粒度 native kernel 的 launch 成本；有限 GPT2 对照中 PoCL 即使统一线程池仍差。注册/poll/scheduler 与 vendor call 共同核费，动态控制或调试优先时保留显式同步、fork-join 与较粗 task，而不从 DAG 可组合性授普遍更快。<!-- source-family:SF-2026-ARXIV-2602-21897 -->

通信进度也可以反向留在CPU，以免reduction-free P2P占用GPU执行资源：host proxy推进网络，RNIC直接消费已注册的application buffer，但前序compute完成、传输完成与下游stream放行仍要显式排序。若主链路中断，再从receiver已完成、且双方确认的chunk frontier切换backup QP重传；最后posted或已发出不等receiver已完成接收，接收完成也不证明下游compute已消费，timeout也可能只是上游未产出数据，须分开链路探测与数据就绪。[ICCL的受限分支](https://arxiv.org/html/2510.00991v1#S3)把进度与恢复接入同一runtime，不等于任意collective无GPU开销、零停顿容错或optimizer更新exactly-once。<!-- source-family:SF-2025-ARXIV-2510-00991 -->

这一runtime还可用一窗WR/WC的字节与起止时间估计吞吐，让单消息完成抖动不掩盖网络趋势；窗口太大又会滤掉真实短暂异常，因此它是有分辨率与延迟的sensor，不是瞬时链路真值或故障因果证书。CPU/NUMA、注册buffer与host回调活性、backup路径容量、重试等待和监测均计费；原Hopper/400Gbps与NCCL2.21.5对照中，port-down恢复前仍有重试停顿，不能把P2P收益或厂商运行记录外推为任意训练/推理SLO。边界、活性或可信恢复frontier未验时，保已验证的GPU/host进度、可靠重传与整组checkpoint恢复，不由“SM-free”标签批准跨层正确性。

可移植P2P也可主动放弃transport跨操作顺序，只依赖可靠payload写入和显式完成计数：将paged/scatter写分片到多个NIC，在各CQ收到携带immediate值的完成事件后累加对应counter，由已知expected count触发callback或GPU可读flag。[TransferEngine的受限接口](https://arxiv.org/html/2510.27656v1#S3)把硬件特化留给各domain，将无序搬运和上层集合完成分开；某个payload完整接收不代整请求事务、下游已消费或policy版本原子切换。上层须绑定预期transfer集合、immediate/epoch复用、注册buffer/拓扑与consumer可见性，不能由计数相等掩盖迟到事件或错身份；UVM watcher只观察old/new也不保证每次中间store均有回调。取消必须停止新write、等pending排空并取得发送方确认后才复用目标页，heartbeat/timeout单独不证明迟到DMA已被隔离。CPU/NUMA workers、注册/收包池、全部分片/回调、KV布局转换或权重准备/量化与完整回归均付费，小Send还复制且仅走首NIC；同组NIC/GPU数等配置约束不因统一API消失。有限MoE decode优势仍伴低rank/prefill及64rank dispatch反侧，1.3秒权重更新的作者声明不代全训练/rollout同质量计时。完成/取消/布局资格或净预算不合时，保原collective或已验P2P、显式barrier与安全生命周期，不由无序、one-sided或少GPU占用批准无故障回收、exactly-once与普遍净速。
<!-- source-family:SF-2025-ARXIV-2510-27656 -->

### 从 Collective Call 到 Kernel 内 Remote Memory

ProcessGroup 或 collective library 让 kernel 前后出现明确 group operation；one-sided symmetric
memory 则让一个 kernel 直接访问 peer 上预注册、对称布局的 buffer，并在 kernel 内组合数据移动
与计算。它可能减少 launch、中间同步和额外 buffer，却把以前由 library 隐藏的约束暴露给程序：

```text
registration and symmetric layout
+ peer and topology identity
+ memory lifetime
+ ordering / completion
+ peer-failure semantics
```

这是 `Layering / Dependency`，不是 NCCL、UCC 或 ProcessGroup 的后继替代。常规梯度同步、稳定
跨厂商接口、清晰故障边界优先时，collective call 仍然更合理；只有通信与计算必须深度融合，且
目标 hardware/transport 支持相应 memory model 时，kernel-specialized path 才值得承担调试和
portability 成本。PyTorch 2.9 的 Symmetric Memory 是这一分支的版本化证据，不代表该 API、
性能或 failure semantics 已成为跨 runtime 稳定标准。

设备发起还应拆成控制路径、传输进度与完成权限，而不简化成“CPU消失”。[一条统一device接口分支](https://arxiv.org/html/2511.15076v1#S3)仍让host建立communicator、集体注册window并分配资源；kernel既可经直接GPU-to-NIC后端发起，也可把描述符交给CPU proxy推进。两条路径可共用window/offset与signal接口，却有不同的硬件、拓扑、CPU/NUMA和驻留成本。更关键的是完成分层：local counter或context flush只说明源buffer可安全复用，不证明远端线程已经看见数据；远端signal才沿同一context、同一peer约束先前puts的到达和可见性。默认无全局顺序，跨context或GPU线程的依赖仍需显式同步，不能把一次通知当作所有rank、所有轮次的完成证明。

将这种接口接入已有稀疏通信库时，还须把原pointer/PGAS与memory atomics转换为注册window/offset和signal-ID，并保留warp同步、head/tail或per-expert状态；相同函数名不证明两个runtime完整等价。原实现每communicator的context数有限，更多并行队列要增加communicator并重复注册buffer；设计允许地址/容量解耦，也不意味着该版本已经实现不同rank不同size。作者H100集群的微测与DeepEP高吞吐/低延迟kernel比较仅支持特定精度、token批量和NVLink/RDMA路径下的可行性，不是完整模型净加速或故障恢复证书。注册/队列/通知、CPU progress或GPU/NIC资源及正确性回归均计费；完成范围、signal复用、peer活性或净收益未核时，保普通collective、已验后端与显式barrier，不由GPU issuer或统一API批准零CPU、任意硬件兼容与生产SLO。

<!-- source-family:SF-2025-ARXIV-2511-15076 -->

窗口对调用方可以是一段连续地址，底层却不一定能按一个物理注册对象处理。全部用 GPU 内存作底层时，整窗注册简单；同一逻辑窗口开始纳入 host NUMA 内存后，注册方需要知道每一段的范围和内存类型。[NCCL 2.30.4 的 GIN 变更](https://github.com/NVIDIA/nccl/compare/v2.30.3-1...v2.30.4-1)保留纯 GPU 路径；若有 host 段，则逐段建立注册，并要求各 rank 的段数及对应段长一致。连续的 offset 不等于底层布局任意，也不改变谁拥有完成通知。多段路径增加注册和跨 rank 对账成本；不满足条件时，保留纯 GPU 窗口、显式搬运或 collective，不能从该接口推出任意 host 内存、任意 rank 成员变化都受支持。

<!-- source-family:SF-2026-NCCL-2-30-4-GIN-SEGMENT-REGISTRATION -->

地址注册成功之后，还要明确一次完成通知究竟覆盖哪些写入。[NCCL 2.30.7 的 GIN 接口](https://github.com/NVIDIA/nccl/blob/v2.30.7-1/src/include/nccl_device/gin.h#L23-L101)区分三种范围：强远端 signal 可见时，本上下文和对应 peer 的先前 put 已完成；弱远端 signal 只为与它绑定的那次 put 作证；弱本地计数只证明所绑写入的本地完成，不能让远端消费者提前读。只有一个独立 payload 时，弱通知已足够；多个片段合起来更新一个 head/tail 时，不能用最后一笔的弱通知替前面各笔签收。没有合适的强保证时，保留显式完成检查、同步或普通 collective；这些选项不是跨 peer 的全局顺序，也不承诺零 CPU 或更高吞吐。

<!-- source-family:SF-2026-NCCL-2-30-7-GIN-COMPLETION-SCOPE -->

远端 signal 的顺序也应只强到消费者需要的范围。低延迟 expert 路径只等同一来源与同一专家对应的 payload 写入达到已声明数量，再更新计数，不必把这些 token 排成全序；高吞吐 ring 的 head/tail 则必须等同一通道的先前写入完成，才可让读者前进或让写者复用槽位。[异构 EP 的有限对照](https://arxiv.org/html/2512.19849v1#S3.SS3)把依赖保在接收端的 CPU proxy：可靠但不保证顺序的传输可直接落 payload，控制通知等待对应条件，避免每次由发送端等待额外往返。它增加 CPU 核心、通知状态和可见性校验；作者的 AMD+Broadcom 训练对照是 379B 缩减模型与 RCCL，不能把整套收益归给排序。已有硬件能给足原语或代理容量不足时，保直接路径和显式 completion，不从 API 兼容推同吞吐或全局有序。 <!-- source-family:SF-2025-ARXIV-2512-19849 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-36954:start -->
直接进入 remote memory 之后，仍不必让每个 collective 重新实现一套硬件专用协调。一个可复用分层先定义输入/输出的 packed、scattered 等 layout 与 copy/reduce 语义，再用共享 orchestration 安排 staging、ready、consume 和 buffer reuse，最后交给 hardware-specific primitive 执行搬运及 reduction。前后 collective 只有中间 layout 兼容时才能组合；chunk 的数据就绪也不授权复用 staging，仍需最后 consumer 的释放回执。这样解耦的是协调与 datapath，不是省略 memory ordering 或 numerical contract。

硬件 primitive 可分别选择带宽型 pull 与延迟型 push，代价也随分支改变：把 payload 与 epoch 一起原子写入可以省通知，却会增加通信字节；固定 rank-order 累加与 opt-in in-switch reduction 也不能共享同一确定性承诺。[Purlin v1 §3–5及AppA/C](https://arxiv.org/html/2609.36954v1)只支持作者单节点GPU和已实现非rooted collectives的比较，变长且大消息的部分对照仍落后，rooted方案尚需实现和调优。普通collective library在跨节点、可移植性或清晰故障边界优先时继续成立；硬件pipeline与融合代码生成交给[第49章](../part-05-inference-system/49-tensorrt-llm.md)，这里保留语义组合和完成协议。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-36954:end -->

共享池还可以是 DAX 映射并注册的 CXL memory：GPU 先 DMA 写入池，再由其他 GPU DMA 读回，而不是获得与 peer HBM 等价的 coherent zero-copy 路径。缺少细粒度硬件 interleave 时，collective 规律反而可以指导软件布局：rooted 操作按 data ID 轮转 device，N-to-N 则让 rank 访问互斥的 device 范围，以降低共享设备争用；数据写完后发布 chunk READY/doorbell、读取前 invalidate 又是独立的可见性条件，不证明故障后回收或跨次复用完整内存序。[CCCL 的受限对照](https://arxiv.org/html/2602.22457v1)只有三 H100 节点为真实硬件，六/十二节点依赖设备独立且均匀带宽的 emulator；部分 ReduceScatter/All-to-All 比 IB 更慢，三节点训练的局部提升也未披露完整 batch/precision。软件布局、额外 D2H/H2D、通知和池容量均付费，交换机单价不能代替 TCO；设备配额、争用或回收条件不成立时，普通 NCCL/IB 与已有 remote-memory 分支仍是回退，而非 CXL 普遍替代。<!-- source-family:SF-2026-ARXIV-2602-22457 -->

CPU发起的MPI还可直接把跨host的RMA窗口与消息队列放进共享CXL池，而不先让GPU经DMA中转：DAX arena用名称和相对offset定位共享对象，one-sided沿窗口访问，two-sided则为每对sender/receiver保留SPSC ring。[cMPI的受限分支](https://arxiv.org/html/2510.05476v1#S3)因此把POSIX式对象生命周期、rank/communicator、队列进度与可见性一起带到跨host边界；单producer/consumer不自动证明全部memory order或故障回收正确，缺硬件coherence时仍须精确平台上的flush/fence合同，不能照原概述补通用指令recipe。CPU复制、轮询、pair队列驻留与软件一致性全付费，小消息可受益而大包可输给TCP SmartNIC，更不据此优于RDMA/IB。超过实机host上限的扩展是模拟，collective还是未来工作；对象/一致性、消息分布或净费用失配时，保成熟MPI/TCP/RDMA及原同步路径，不由共同地址或微测倍率批准LLM训练、透明零拷贝与生产扩展。

<!-- source-family:SF-2025-ARXIV-2510-05476 -->

通信下沉至 GPU 后，还可把匹配与进度的时点拆开：host 先为两端配对的 persistent requests 建立消息匹配和有限 device work queue，再把 stream 内的 start/wait 交给 GPU 发起与推进；这减少的是已经匹配操作的 CPU fast-path 介入，不取消 host setup 或任意消息的匹配责任。Receiver CTS 与 ready-send 各有预就绪条件，队列约500条的实现容量、同 stream 的调用次序和 slot 回收也属于 progress contract；耗尽时 CPU enqueue 可阻塞，排在数据尚未就绪之前的等待还可能形成调度 deadlock。[CPU-free MPI 的受限实现与对照](https://arxiv.org/html/2602.15356v1#S3)在特定 ROCm/MPICH 与 Slingshot 系统测量，部分大消息或小消息 CTS 分支仍更慢，不证明整套 LLM 训练收益。预设置、容量规划与故障恢复增加成本，条件不成立时回退 host-driven progress、普通 persistent MPI 或 collective library，不能用 GPU issuer 标签省略 remote-ready、完成与复用回执。<!-- source-family:SF-2026-ARXIV-2602-15356 -->

GPU拥有协调发起权，也不要求CPU从资源生命周期消失。在GPU不能直接enqueue网络描述符的OFI路径上，host可先准备有限触发工作，GPU只在所需时点推进NIC counter并等待可见完成；host另负责provider progress、retire与rearm。关键交接不是“上一轮payload已到”，而是host在完成旧状态回收、下一实例全部armed后发布预期epoch，GPU看见相应ready才允许触发。于是fast-path控制权与维持活性的资源管理分离，不能把GPU-visible API简称为整个runtime无CPU。

为避免预备状态随barrier总次数增长，一条受限实现用两slot在执行当前barrier时提前准备下一代，始终只有一barrier主动触发，每rank最多保留`2*ceil(log2(P))`个已armed操作；两slot不是同时允许两barrier在飞。无法安全回收或provider进度落后时，host暂以相同通信顺序执行非触发路径，GPU仍等同一完成标志，回收并重armed后才恢复。[GICC的OFI/CXI与InfiniBand实现](https://arxiv.org/html/2604.22126v1)只在reliableRDMA/fail-stop假设内提供这条分支，节点故障、消息丢失与动态membership未覆盖；monitor、预准备、额外状态及fallback都付费，部分AM和大矩阵对照还更慢。协调密集微测收益不是LLM训练保证，条件不足时普通host-driven progress或成熟collective仍应保留。

### 数据可用、存储可回收与同步会话可复用不是同一种完成

单进程串行执行时，数据处理结束、最后引用退出和资源复用往往紧挨着发生，统一 completion 看起来足够；跨进程共享映射与 kernel 内 cooperative session 则把这些边界拆开。回执必须说明它证明的是 consumer 可以读数据、producer 可以回收存储，还是参与者可以复用同步状态。等待足够久、丢弃一个 Python 对象或没有发生 deadlock，都不能替代对应证明。

在线权重传输中，receiver 完成 callback 并等待 device 操作结束，仍可能持有 producer buffer 的 IPC 映射。若最终 ACK 先发，sender 删除 buffer 时 consumer 计数尚未归零，allocation 会滞留到后续回收；额外 GC 即使没回收对象，也可能以延时偶然遮住这个 race。安全顺序是最后使用结束、释放共享 view 与临时引用，再发释放回执，producer 才回收。这样强化的是成功路径的资源释放，不是 policy 版本原子提交或失败恢复；callback 额外保留引用、timeout 与 partial load 仍须服从后文的 publication/poison 合同。已发布修复的单节点 vLLM bucket 对照支持这一失效机制，不证明任意后端、多节点或大 tensor 分支均已验证。

kernel 内同步会话又要求参与 group 共同收尾，而非由 host 析构代理：在相应 device API 下，最后操作后所有 thread 以 uniform control flow 恰执行一次 teardown，才能安全复用被该接口保障的 handle/index；遗漏可能让下一次 barrier 静默失去同步，并非一定挂起。编译 header、runtime library 与 device IR 同时定义调用身份，成功 import 或链接不证明成套兼容。launch event 也只证明其版本定义的阶段：event 类型、全 rank 的提供/省略一致性，以及 queued waits 和 captured graph 的寿命都要保留；旧 CUDA 在 launch 前记录的分支不能解释为更强完成承诺。这增加显式收尾、部署校验与资源管理成本；不需要深度融合时，成熟 collective 和显式同步仍是低复杂度分支。Checkpoint 的持久 commit 仍由第35章拥有，下面再把这些通信合同交给有版本的 AI state transfer。

<!-- source-family:SF-2026-VERL-0-9-1-WEIGHT-REFIT -->
<!-- source-family:SF-2026-NCCL4PY-0-6-0 -->

同一个通信 handle 有时既要建立长寿资源，又要反映每一步都变的路由。把两件事合在一次调用里，适合通信布局稳定、每轮不捕获执行图的路径；若每步专家选择不同而布局和容量要在 graph replay 间保持稳定，合并就可能让一次路由更新隐式变成分配或集体操作。[NCCL EP v0.1.0 的接口](https://github.com/NVIDIA/nccl/blob/nccl-ep-v0.1.0/contrib/nccl_ep/include/nccl_ep.h#L405-L466)分开 `InitHandle` 和每步的 `UpdateHandle`：建立期的自动 sizing 可能需要各 rank 以同样的布局约定同步重分配，不能放进捕获；每步更新仍是通信组上的 collective，消费当前 top-k 路由，不负责改变组或放宽容量。底层内存若由调用方传入，handle 只是包装，销毁它不会回收调用方的缓冲。预配容量会多占显存；形状越界、跨流顺序未证或布局需要重建时，显式同步后重新建立，或回退不捕获的路径，不把接口拆分当作任意配置的 replay 证明。

<!-- source-family:SF-2026-NCCL-EP-0-1-0-HANDLE-OWNERSHIP -->

## 从 Collective 到 AI State Transfer

训练 collective 通常围绕一个相对稳定的 process group：participants 以一致 ordering 进入 operation，并共同完成 tensor reduction、gather 或 exchange。分布式推理中的 KV transfer 更像服务化 state movement：

| 训练 collective | 推理 state transfer |
| --- | --- |
| 相对稳定的 ranks/group | workers 可被动态调度、扩缩与替换 |
| operation 顺序属于训练图 | transfer 由 request lifecycle 触发 |
| tensor shape/layout 由并行策略约定 | KV identity、layout、block ownership 需显式协商 |
| group completion 决定下一计算阶段 | transfer completion 还要连接 route、admission 与 cache visibility |
| failure 常导致 group 重建 | failure 可能只影响单个 request 或 state replica |

两者共享 latency、bandwidth、topology、copy avoidance 与 completion 等第一性问题，却不应被写成 `Collective -> NIXL` 的直接替代史。第 52 章从分布式推理 runtime 解释数据移动与编排边界，第 55 章进一步讨论 Prefill/Decode 分离中的 KV ownership 与 transfer。

训练与生成采用不同 mesh 时，逐 tensor 手写 P2P 或先聚合再广播仍是清楚的基线，却容易把复制后的每份数据再次送过网络。另一条分支把 source/destination 的全局 shape、mesh rank 区间与各维 Replicate/Shard layout 作为同一 reshard contract：只计算两端 shard 的必要交集，为 replicated source 选唯一发送者，再由目的地通信域中的 leader 接收并在域内复制。Transport 拥有搬运和完成，调用方仍拥有 tensor 版本、source readiness 与何时把新权重交给生成；layout 相同不证明 refit 已原子提交。<!-- source-family:SF-2026-ARXIV-2610-07516 -->

描述符与分层路径增加 contribution planning、pack/scatter、staging 与 chunk 生命周期成本。NCCL M2N v0.2 的论文实现限于不相交 mesh 区间、均匀切分和每个 layout 至多一个 sharded mesh 轴；pipeline stage 还需分别描述其 tensor communicator，不能把 trainer rank 当全局 tensor 坐标。[必要 v1 方法与评价](https://arxiv.org/html/2610.07516v1)的 GB200/NDR 局部传输与单次 NeMoRL 迭代支持这条 live state transfer 分支，不证明所有拓扑近理论上界、完整训练收敛或 durable recovery；pack/startup 不在其简化下界内，host-RMA 协议错误还要求关闭 communicator。形状、stream ordering、版本或净收益无法核实时，原显式 P2P/分片搬运与 durable checkpoint 继续成立。下面的异构厂商路径还增加执行栈兼容问题，不能仅凭 layout 描述解决。

### 跨 Vendor GPU 先把兼容 Control Plane 与 Device Data Plane 分开

单一 vendor collective 在拓扑同构、library 语义成熟时仍是训练关键路径的首选；把不同 vendor GPU 放进同一 job 后，直接要求一个 collective library 同时统一设备 API、内存注册、网络插件和所有并行维度，往往先卡在兼容性而非带宽。一条渐进路线以 CPU-forwarding/Gloo 建立可验证的 pipeline-parallel 基线，再把连接、注册与 event handling 留在 host control plane，把已注册 buffer 的数据路径下沉为 device-direct transfer；节点内同构 subgroup 继续使用各自 NCCL/RCCL，跨 vendor 边界只承担必要的 intermediate-state movement。

这种分层没有让异构通信“免费等价”：runtime 必须拥有 buffer generation、device/net-plugin adaptor、completion 与 failure，parallel plan 还要用 uneven layer partition 吸收设备速度差。现有 exact-v1 只在两节点 AMD/NVIDIA、LLaMA-8B/Qwen2-7B 和 pipeline heterogeneity 中验证正确性、稳定性与性能；§4.1 明确没有解决异构 DP/TP collective，错误分区也可能比慢设备基线更差。若 adaptor、direct path 或 load partition 不能通过验证，应回退 CPU-forwarding 或同构子集，而不是让 transport 静默改变 tensor 语义。

<!-- source-family:SF-2026-ARXIV-2602-18007 -->

跨 vendor 的 device-buffer transport 可用之后，还须另行构造 reduce 的算术与 rank 语义，不能把可传输中间状态等同于已有异构 collective。一条[受限分层通信分支](https://arxiv.org/html/2605.31000v1)保留 vendor 内同构 communicator，经靠近 NIC 的 border ranks 交换分片，再以错开接收 offset 和本地 native reduction 合成跨组 combining primitive；单 rank 子组则退回 CPU reduction。Host proxy 仍负责 RDMA 资源与完成，device 数据路也仍有两端 D2D staging，buffer 何时可复用须与 stream dependency 一起验收。较少跨组字节和按带宽拆组不证明全局最低延迟，库继承的故障处理及日志也不等新增容错；异构 compute、CPU 控制、scratch、同步和本地 CCL 都计费。算子/数据类型、组成员或完成证据失配时，保留同构子集、CPU-forwarding 与已验 pipeline 基线，不让兼容数据路静默取得全训练语义或 Serving SLO。<!-- source-family:SF-2026-ARXIV-2605-31000 -->

### 长 RTT 跨域链路需要显式的远端速率预算

数据中心内部 collective 通常依赖低 RTT、稳定 fabric 和端到端 congestion feedback；跨 OTN 或长距离链路后，反馈环路变慢，sender 继续按本地可见状态注入数据，容易在远端形成 queue 与 burst。此时可以把 transfer protocol 扩展为 pseudo-ACK、segmented control 与 destination rate budget：远端声明可接收速率，sender pacing 只在该预算内推进，而不是等待完整端到端反馈才收敛。

```text
destination capacity observation
-> versioned rate budget
-> segmented pseudo-ACK feedback
-> sender pacing
-> queue / completion / loss observation
-> budget correction or fallback
```

它以额外 control state、估计误差和 feedback staleness 换取长 RTT 下更稳定的注入速率；错误预算可能造成欠利用或持续拥塞。现有证据来自 ns-3/AICB simulation，不证明 production convergence、故障恢复或异构 NIC/OTN 实现。无法获得可信远端预算或检测到控制不稳定时，应回退标准 end-to-end congestion control，并限制跨域训练流量；低 RTT 单域 fabric 继续使用原 collective transport 即可。

<!-- semantic-body-binding:SF-2026-ARXIV-2604-23932:start -->
跨域 AI state transfer 的 pacing authority 必须绑定可验证的 destination budget，而不能由 sender 单方面推断。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-23932:end -->

## 联邦协作：先定义共同对象，再定义 Merge

固定训练组通常共享参数坐标和一次 step 的参与者；跨组织协作不一定满足这些条件。此时“少传一点 tensor”还不够，必须先决定哪些状态允许离开本地、哪些客户端对象可以比较、缺席贡献怎样进入分母，以及谁有权发布聚合结果。下面的协议分支沿这些问题展开，不把联邦训练等同于换一种 transport 的 DP。

### 权限边界先于聚合与传输

可信单域内，直接读取参数和梯度最容易实现；组织之间不允许跨越的数据与状态边界，却不能由更快的通信路径绕过。下面先区分允许交换的对象，再讨论这些对象怎样聚合；来源与审阅过程留在章末，影响取舍的限制仍在对应机制旁说明。

<!-- semantic-body-binding:SF-ECHELON-AGGREGATE-ONLY-ADAPTATION:start -->
Administrative boundary 把不可跨越的数据/状态所有权显式化，typed aggregate 与 audit log 因而成为训练协议的一部分。

其工程含义是把“能寻址”与“允许读取”分开：传输方只能消费被边界 owner 准许导出的 aggregate，接收方仍须知道类型、来源、版本和采用范围。审计记录能说明谁在何时导出了什么，不能自动证明统计无偏、模型质量或隐私安全。额外授权、类型检查与审计有成本；单域可信训练仍可用较简单的完整状态通信，无法合法表达所需 aggregate 时则保留本地适配，不通过低层 P2P 绕开边界。
<!-- semantic-body-binding:SF-ECHELON-AGGREGATE-ONLY-ADAPTATION:end -->

### Federated Tensor Type 定义一轮协议能表达什么

普通 distributed tensor type 描述 device shard；federated computation 还必须区分 client-record axis 与 fixed-dimensional shared state。一轮协议可被约束为 `encode → merge → decode`：客户端只导出编码状态，merge owner 只组合声明的 shared state，decoder 再生成本地结果。类型系统拥有可表达通信边界，transport 不能用任意 payload 绕过它。

这种 factorization 便于验证和成本估计，却排除了需要多轮交互或随客户端数增长的状态，并可能把复杂性推入 encoder。表达不足时应显式升级多轮协议，而不是伪装成一次 collective。`arXiv:2605.21103v1` 的 §2–§3 与 §4–§5 只支持其一轮固定维 factorization；§5 不证明它覆盖任意 federated algorithm、隐私或鲁棒聚合。

<!-- source-family:SF-2026-ARXIV-2605-21103 -->

最简单的例子是聚合本地模型。三个客户端分别有 2、6、12 条样本，本轮只抽中前两个，且都从同一份参数开始训练并返回结果。按[更正后的 FedAvg 算法 1](https://arxiv.org/pdf/1602.05629v4#page=5)，服务器把两个本地模型分别乘以 `2/8`、`6/8` 再相加。各占一半会把目标改成客户端等权；如果只收两份参数却仍除以全体的 20 条样本，权重和只有 `8/20`，连两端原样返回同一个模型也无法还原它。

为什么有时传模型与传梯度得到同一结果？沿用两卡的样本均梯度，令 `w` 为第一个参数，初值 0。两端各用本地全部样本做一次普通 SGD，步长均为 `1/2`，分别返回 `−1`、`−2`。模型加权平均是 `−1.75`，恰为 `0 − 3.5/2`。共同起点只保留一份，因为权重之和是 1；其余项都是在这个点求得的梯度乘同一步长。

再走一步就能看到区别。以下是本书构造的局部均梯度函数：`g₁(w)=2+w`、`g₂(w)=4+2w`。让双方各自连走两步，第二次看到的梯度是 `1`、`0`，末态 `−1.5`、`−2`，加权平均为 `−1.875`。若每步都同步，第二次在 `−1.75` 处求得 `0.25`、`0.5`，加权后走到 `−1.96875`。两条路读了同样多的样本，差别始于第二次求导的位置。若这两个仿射梯度函数斜率相同，加权平均与这次仿射变换可以交换，差别又会消失；一般训练不能假定这一点。

因此，即使归并结果只需一个加权和与一个计数，两者也要来自同一轮、同一组参与者。这个检查只保证按指定权重合并，不保证抽样代表全体，也不使本地多步优化等价于全局一步。若有客户端被抽中后超时，重试、放弃整轮还是改变参与集合，仍需协议另定。<!-- source-family:SF-2016-ARXIV-1602-05629 -->

反过来，协议也不必为两个逻辑更新分别发送两份张量。[SCAFFOLD Option II 的消冗例](https://arxiv.org/html/2308.08165v1#S4)中，各参与方使用同轮全局控制向量 `c`、共同本地步长 `eta_l` 和步数 `K` 时，服务器用收到的未压缩控制增量 `delta` 重建模型增量 `-eta_l * K * (delta + c)`。两条逻辑更新的归约契约仍不同：模型增量按当轮参与者平均；全局控制增量按全体客户端归一，未参与者不贡献新增量。这只少传一份等形的上行向量，不删客户端控制状态、不省下行，也不保证有损压缩得到相同轨迹。更新规则、轮次或本地步长不再匹配时，保留显式双向量，或在验证新恢复等式后再修改协议。<!-- source-family:SF-2023-ARXIV-2308-08165 -->

联邦共享对象还可以是本地前向的选择约束，而不只是待平均的参数：客户端按层汇总相同位置的 token-block 重要度，server 为其中一部分给出必留或禁留锚，其余名额仍由各端按本地分数填满。[SMELL 的受限分支](https://arxiv.org/html/2611.19349v1#S3.SS3)由此把共同输入支持与局部适配分开，但位置相同不保证不同文本语义可比，必留/禁留比例还须与本地容量共同可行。训练时用过共同锚，也不意味着评价时应继续强制它；开关评价 mask 会改变模型读到的状态，须作为不同消费路径验收。重要度可导出并不提供隐私证书，较小 update payload 也不免去预测器、多次前向或恢复费用。统计上传、锚选择/广播、全部本地适配与独立各端质量回归均计费；坐标、容量或净质量失配时，保本地选择、原 dense 前向与已验聚合，不由部分共识、少分配内存或单次压缩批准无损训练和生产省费。<!-- source-family:SF-2026-ARXIV-2611-19349 -->

Shared state 的边界还可以落在 adapter 内部，而不把‘本地训练’等同‘本地私有参数’：视觉与文本各保留自己的 down/up projection，中间一份低维投影跨模态共用；每个 client 本地更新全部这些参数，每轮却只上传并聚合共享投影。[受限多模态联邦分支](https://arxiv.org/html/2507.05394v1#S4)由此分开可写支集、通信支集与本地持久状态，不能误写成共享投影只在 server 更新。各端私有坐标不同，聚合后仍须分别验 local/base/novel 类别，所有 domain 都参与训练的结果不认证未见 domain 泛化；少上传矩阵也不提供 DP 或免去本地前后向/驻留。共同基座、层位、投影 shape、round/参与集合及私有状态必须绑定，全部训练/同步与各端回归计费；共享空间、异质性或净效用失配时，保冻结表示上的 head、显式本地 adapter 或原已验聚合，不由较小 payload 批准无损个性化与全局收敛。

协议能编码一类对象，还不等于各client给出的第一个对象属于同一全局成分。冻结共同encoder后，客户端可能只释放一小组无序的回放分布；直接按list位置平均，会把不同语义模式混合。一个[受限canonicalization分支](https://arxiv.org/html/2606.00426v1)用同一组公开anchor在每个已释放分布上求log-density签名，先匹配并赋共同mode身份，再按mode聚合有界统计和回放目标。Anchor在这里提供可识别性，不是额外私有训练数据；encoder、anchor、匹配规则、mode与round必须绑定，不能让局部编号自行取得全局merge含义。

这种可识别性有条件：公开anchor须能区分需要分开的候选，估计与噪声也会使匹配错误；没有anchor的不可识别结果只覆盖缺少共享参数/参考的抽象oracle，不排除共同坐标下的Hungarian或OT。现有实验只适配冻结表示上的小型任务head，更新encoder后需重新对齐，不能外推full LLM持续训练。签名仅由已私有释放的对象计算时才属于post-processing，回放释放的隐私预算也不覆盖另行上传的head更新，完整会计仍由[Ch72](../part-06-ai-infrastructure/72-security.md)负责。拟合、anchor评估/匹配、全部统计交换和回放训练均付费；身份不可辨、表示漂移或质量不合时，保留声明清楚的共同模式/可比较参数匹配与已验回放基线，不把局部utility提高签成端到端隐私或收敛保证。<!-- source-family:SF-2026-ARXIV-2606-00426 -->

联邦训练还可把表示资产固定下来，只交换其上的分类head：客户端预编码共同foundationencoder的features，再以各类别独立binary目标训练和聚合head；positive-only初始化与后续正负样本阶段需分别保存。[OvA-LP的受限分支](https://arxiv.org/html/2511.05028v1#S3)去掉softmax分母的类别耦合，却不消除本地label频率、参与率和多步更新偏差，不能把更紧的feature簇或NonIID/IID比值当普遍无偏及绝对准确率。Encoder/预处理和缓存revision、标签定义、各client参与/样本权重与head目标须共同绑定；换表示后旧features/head不能自动兼容。预训与全量预编码/驻留、全部head训练/通信和每端/全局回归均付费，head阶段很短不等同质量全链倍速，也不自带隐私。新域feature不足、稀有client或净预算失配时，保原共同softmax/FedAvg、目标域适配与独立各端验收，不由冻结主干或小payload批准消除labelskew、任意参与率和全任务泛化。<!-- source-family:SF-2025-ARXIV-2511-05028 -->

冻结表示后的head还可以通过充分统计量合并，而不平均各client已经求出的head参数：先让共同encoder、bucket和固定排列产生同一份one-hot feature，各端只累计feature Gram与feature–label乘积，server按声明正则计数合并后统一求解。[受限查表head分支](https://arxiv.org/html/2512.03336v1#S3)在线性平方目标、固定union及共同坐标下可与集中拟合对应；精确的是这份head目标的代数，不是共同训练非线性encoder，也不证明未知域或任意参与人口不受异质性影响。重复加入的正则必须按client数校正，有限精度的相减、伪逆和条件数还须另验；换encoder、排列、bucket或类别布局后，旧统计不能直接混用。一次通信轮也可能上传平方维的稠密相关矩阵，小head不保证小payload、隐私或更短总时间。预训/全量编码、统计驻留、传输与求解及各端独立质量回归全部付费；feature不足、数值或通信预算不合时，保共同softmax/head训练、目标域适配或多轮已验协议，不由one-round与partition不变批准完整训练同解和全任务泛化。<!-- source-family:SF-2025-ARXIV-2512-03336 -->

多目标的权重还可在client内部每轮产生，而不由server对整份update统一决定：各reward分别提出局部policy梯度，再在simplex上寻找合成梯度范数较小的组合，并以权重正则限制退化，最后只聚合共同base上的adapter更新。[FIRM的有限联邦RL分支](https://arxiv.org/html/2511.16992v1#S3)把reward间协调与client间平均分开；正正则下局部凸子问题的唯一解不等真实PPO每个目标都改善，更不授全局Pareto、隐私或所有client公平。Reward版本、梯度支持/归一、正则强度、local轮次与round/base须共同绑定，零trace等未闭边界不补成完整recipe。各reward求值/反传、QP、全部本地rollout和adapter通信都付费，平滑reward曲线也不是seed置信区间；目标冲突、陈旧更新或净效用不足时，保声明清楚的固定reward权重、FedAvg与每端独立行为验收，不由较小合成梯度批准真实安全和全链收敛。

<!-- source-family:SF-2025-ARXIV-2511-16992 -->

各端的学习信号还可以来自本地探索后筛出的成功轨迹：跨round保存success-only buffer，以LoRA MLE更新，再同步聚合因子。[FedSE的受限分支](https://arxiv.org/html/2512.08870v1#S3)把探索、选择和监督更新分开，不因具有fixed-reference目标界就成为精确policy-gradient；旧buffer也非当前policy人口。平均A/B因子一般不等平均BA完整更新，空成功client与token mask未闭时不补统一算法。

在线额外采样不能与静态baseline当同费，WebShop反侧及per-transfer与全round通信区别保留。全部探索/失败、成功驻留与训练、同步/聚合和各端独立回归均计费，未披露DP/HE不自带privacy。成功支持、陈旧轨迹或聚合质量失配时，保本地基线、可信固定监督与每端验收，不由成功过滤或小LoRA批准全局收敛、所有client获益与隐私。<!-- source-family:SF-2025-ARXIV-2512-08870 -->

聚合工作集超过单个function内存时，增加client树深度未必能解决：若每个节点仍保留整份gradient，它只分散参与者，没有缩小单次状态。对逐坐标可分解的平均，可让同一round每个client按共同索引切成M份，各aggregator只流式处理同一坐标块，最后拼接结果；理想累加只需incoming与running两个块buffer，客户端仍要取得完整聚合结果。实数上的分块恒等不证明不同reduction顺序下浮点bitidentity，也不补出权重、重试、缺client或跨round对象的一致性协议。<!-- source-family:SF-2026-ARXIV-2604-22072 -->

分片将每function的内存压力换成更多对象上传、读取与结果重组，M增大不等总费用下降。[GradsSharding的有限Lambda对照](https://arxiv.org/html/2604.22072v1)排除coldstart、用预生成更新测聚合，部分total还未计所列write分量；大模型某基线只是未部署而非已OOM，经验runtime内存配方不是任意实现下界。共享内存基线被改为S3后也不能代表原实现整体性能。对象存储I/O、客户端完整读回、调度与所有轮次仍付费；请求费用、尾部并行或一致性不合格时，保留小M、普通树/参数服务器与成熟collective，按真实完整round验收，不从局部工作集缩小批准无上限模型或全链训练加速。

聚合还可以改变“各update占多大权重”，而不只改变同一个平均怎样分块。一个受限分支从最后一层update的Gram谱构造entropy信号，另以class方向的cosine作对照，再按当前与历史预测rank的一致性滤波并提议聚合权重；这些是三个producer，不是transport确认、独立贡献真值或原FedAvg的等价实现。[SpectralFed/SpectralFuse的有限对照](https://arxiv.org/html/2604.22562v1)中，Frobenius与trace归一不能视为固定倍数，零信号、负权重和tie-rank的完整guard也未闭合，故不照录完整recipe。稳定错序可能更受历史滤波信任，与client独立准确率相关也不等于该update的边际全局效用。Gram构造/谱分解、全update传输与历史维护均付费，datafree server仍可见update而不自带privacy；权重语义、稀有client支持或全局质量失配时，保留声明清楚的固定平均、独立heldout验收与完整参与记录，不用自一致或局部server-time签发无偏、公平、Byzantine安全或全链加速。<!-- source-family:SF-2026-ARXIV-2604-22562 -->

聚合权重还可以成为训练变量，而不只由当前update的距离或谱统计打分：先用当前权重提出一次临时modelupdate，再向client收取临时位置的loss与update，以它们对权重的耦合响应提出新权重，最后用原update和新权重更新全局模型。[FedLAW的受限分支](https://arxiv.org/abs/2511.03529v1)把非负、cap与稀疏支持约束加入这一选择，因此改变学习目标和参与权，不是同一平均的transport优化。临时与正式modelrevision、两次client返回的实际位置/本地步数、权重cap/支持及刷新时钟须共同保存；多步localdelta并非原点无偏gradient，精确最优权重的条件界也不自动覆盖一次prox更新。低权重不等已认证恶意，clipping阈值更不自行取得未知honest集合的norm资格；零值/tie的投影与所印时点未闭时，不补成完整数值或安全recipe。有限模拟有LIE/部分配置反退，前期权重稳定后冻结也不能保证后来攻击仍被排除。二次本地计算/通信、两份gradient驻留、权重投影和全部搜索/攻击及稀有client回归均付费，等theta更新数不是等总通信或净预算。支持、攻击前提或全局质量失配时，保留固定声明的平均、已验鲁棒聚合与独立heldout/攻击检查，不由learnableweights、较少零权重或局部accuracy签发隐私、公平与Byzantine安全。

<!-- source-family:SF-2025-ARXIV-2511-03529 -->

同一轮协议里的权重还可能作用在两个不同位置：服务端按各client原始与增强观测的输出相似度提议聚合比例，客户端另以当前局部与历史全局表示统计的差异重权batch loss。[受限无标签联邦分支](https://arxiv.org/html/2510.12132v1)因此同时改变“哪些局部更新更被采用”与“各局部更新怎样产生”，不能把两处反馈合称一次更可信的平均，或由增强一致认定语义正确、由分布差异认定稀有样本必有益。应分别保存两权重producer、表示checkpoint、增强/统计人口、历史时点、实际loss归约和参与者，按各端及全局目标分别消融；表示更新会使旧统计改变含义，未闭的方向统计/指数归约不补成有界权重recipe。联邦阶段无标签也不抹去先前有标签预训练，上传统计/模型更不自带隐私保证。预训练、增强、统计拟合/历史驻留、全模型通信、本地训练与独立各端回归均付费，有限任务的相关系数反退不当显著性证明。统计、稀有支持或净质量失配时，保留普通本地目标、声明清楚的固定平均和独立held-out验收，不由相似度或差异proxy批准无偏聚合、隐私和任意域泛化。
<!-- source-family:SF-2025-ARXIV-2510-12132 -->

层次聚合还应检查“哪些client先组成同一edge组”，而不只在固定分组后调整平均权重。一个受限分支以客户端和edge累积label分布相对目标分布的距离，同时提出client到edge的选择概率及两级聚合权重，使统计分组与网络placement成为相互影响的选择；这不同于只把最频繁通信放到最快链路，也不证明更接近某个label比例就恢复原全局目标。[必要机制与反侧](https://arxiv.org/html/2507.06449v1#S4.SS2)中的分布累计和归一化边界未完全闭合，因此不照录为通用概率recipe。取得这些统计须有明确权限，原文DP/MPC仍未实现，分布代替原样本不等隐私。统计维护、重新分组、权重发布、全部上下行与训练质量均付费，距离乘数据量的通信模型不能签发真实网络提速；分布陈旧、稀有支持、目标或净预算失配时，保固定分组/已声明的样本权重、普通同步或层次FedAvg及独立heldout回归，不让placement策略静默重写学习目标。
<!-- source-family:SF-2025-ARXIV-2507-06449 -->

即使组员不变，调度也可能打破共同起点。[Nautilus v1 §4](https://arxiv.org/html/2606.23017v1#S4) 按平滑后的算力和带宽分档，给不同客户端分配本地训练轮数、上行稀疏度和双向量化精度。若两端解码出的权重已经不同，即使各只走一步，梯度也不再取自同一参数点。应保留各端实际下发的版本与精度、训练量和返回更新的基准；要求精确同步时，保留统一下发与完整归约。

调度员发出了什么指令，客户端就一定照做了吗？该方案先提交调度计划，正常路径核对声明，每轮抽查 5% 的更新，检查轮数计数器、Top-k 集合摘要和量化位宽，不重演浮点训练，不能据此确认每条梯度正确或所有参与者公平获益。§5 在 NVIDIA L20、FISCO BCOS 3.11 上以非 IID 的 CIFAR-10 模拟异构客户端。按表 2，10 节点达到 75% 准确率的用时是 345.88 秒，FedAvg 为 683.99 秒，比值约 50.6%，与表后所述 38.3% 不符；表 1 的最终准确率则为 82.14% 对 83.52%。这只支持给定配置下的达标与终值取舍，不能单独归因于压缩，也不能把抽查开销当成真实车网尾延迟。<!-- semantic-body-binding:SF-2026-ARXIV-2606-23017 -->

相同的 `encode → merge → decode` 协议还要明确被编码的是本轮相对哪份 base 的更新，而不是把已预训练 weight 较小的文件直接当训练通信收益。Warm start 若确实收窄更新分布，可以让固定 bucket 数下的量化步长变小；但 sender 与 receiver 必须共同持有 layer range、codebook revision、刷新周期和越界处置，预训练本身不能替代有偏误差累积或 error-feedback 的验收。[有限更新量化对照](https://arxiv.org/html/2603.17507v1)仍混合初始化与压缩选择，图示集中度只是模拟，等频与等宽方案又有质量反退；索引、边界、全精度下行、本地训练及预训练成本须共同计入，不能从 uplink bit 数推出实际能耗或全网提速。分布漂移、码本失配或质量预算无法满足时，保留更高精度更新、已验误差补偿与同步 base，不让较窄的初始 range 签发后续所有轮次。<!-- source-family:SF-2026-ARXIV-2603-17507 -->

压缩更新还可以利用同一向量内部的重复模式，而不只降低每项精度或删除坐标：先截取每个值的高位base，把重复base仅存一份，再用每个坐标的ID还原近似向量。[受限联邦更新分支](https://arxiv.org/html/2606.14354v1#S3.SS2)明确丢弃低位deviation，因此保坐标身份不等保原更新，也不同于可无损还原的去重。若distinct base有n_b种，payload同时包含字典和逐坐标ID，重复率随round变化就会改变总码长；常量位、尺度、bit位置、字典和base revision都需共同解码。未采用error feedback时不能把丢弃偏差当已补偿，较少uplink bytes也不自动减少全精度下行、本地编码/内存和完整训练时间。全部预处理、字典构建/反解及达到同质量所需轮次均计费；重复率、质量或净预算失配时，保原高精度、普通量化/稀疏与已验误差补偿，不由单IID任务的累计通信量批准非IID、大模型或真实网络普遍提速。
<!-- source-family:SF-2026-ARXIV-2606-14354 -->

同一架构的 federated MoE 还必须把三类参与集合分开：每个 sample 的 forward route、batch 资源预算下实际参与 backward 的 experts，以及按 usage 阈值决定上传的 experts。它们可能不同，forward 使用次数不能直接代表该 expert 的实际训练贡献；merge 协议应分别记录 round、base revision、expert 身份与实际 update participation，把未训练、显式零更新和未上传区分开，而不是把缺失当作零贡献。预算 mask 可以改变 backward 成本，却不自动降低 forward 峰值或定义聚合权重；按 usage 选上传对象还可能遗漏已发生的本地更新。更细参与元数据与逐 expert 聚合换来可解释的 partial-update 边界，也增加缺失分母、router/expert 同步和恢复成本；无法确认更新身份或权重语义时，应保留已定义的共同 expert 集合或完整共享更新，不静默替作者补出归一化平均，更不据此宣称信息最优、方差必降或生产可行。<!-- source-family:SF-2026-ARXIV-2601-00583 -->

参与支持也可能由client实际拥有的模态定义，而不是由expert路由决定。在模态内样本已对齐的受限联邦设置中，各模态独立submodel的可得输出先平均形成融合loss，再分别接受单模态辅助loss；server对每个模态只按本轮拥有它的参与client样本量归一，没有该模态参与者便保留旧参数。[一个有限无线训练分支](https://arxiv.org/html/2509.12930v1)因此把缺模态的同形全局梯度定义与实际本地训练分开：client并未取得缺失数据，也不应以零更新稀释所有模态。可得模态、实际训练/上传集合、round/base和每模态分母须共同记录；按模态梯度proxy、带宽与energyqueue选择client，又会改变这一轮的训练support，fullparticipation推导不自动给partial选择总体无偏。其loss上界不是accuracy公式，模型化长期能量约束也不认证每轮电池或deadline；原带宽印式未闭时不照录为已验证optimizer。统计采集/搜索、辅助loss反传、所有上下行/重试和独立单模态/融合质量回归全计费，不上传raw也不是隐私证明。稀有模态饿死、归一身份或净质量预算失配时，保留覆盖清楚的固定参与/已声明权重、普通联邦基线与独立heldout验收，不由融合高分批准所有模态或真实网络收益。

<!-- source-family:SF-2025-ARXIV-2509-12930 -->

Expert 参与也可以在一轮开始前按 client 资源静态分配：每个 client 仍驻留全模型 weight，但只为 assigned experts 维护可训练 gradient 与 optimizer state，其余 experts 冻结，共同层继续参与训练。Coordinator 对 shared 部分作 FedAvg，而 assigned expert 更新按 assignment 直接接入并合成 expert 集合，再发布下一轮可用的全模型 revision；两者不是同一 FedAvg 对象，forward 使用某 expert 也不等于该 client 拥有其更新权。Assignment、base 与 round 身份需同聚合协议绑定，不能把缺席 expert 当零更新，也不能用总 active 参数代替每个 client 的 weight 驻留。<!-- source-family:SF-2026-ARXIV-2602-11543 -->

这种 [SPES 分支](https://arxiv.org/html/2602.11543v1)降低本地训练状态和上传集合，却仍保留全 weight 副本及全模型下发，所报 uplink 下降不等全网络 bytes 同比下降，更不是 ZeRO 式 weight 分片。Shared/expert 聚合、assignment 迁移、非 IID 漂移与模型发布仍付费；受测 A800/L40S 及特定链路的吞吐接近 RDMA 也不授所有通信栈或下游质量等价。资源分配或聚合身份不清、稀有 expert 训练不足、质量或网络总费用回归时，保留共同 expert 集合/完整更新，或切回已验中心式与分片训练，不从局部 state 节省授任意异构集群可行。<!-- source-family:SF-2026-ARXIV-2602-11543 -->

<a id="跨-model-family-的-federated-协作不能继续聚合-parameters"></a>

### 跨模型族先找共同坐标，再决定能否聚合参数

<!-- semantic-body-binding:SF-BEYOND-PARAMETER-AGGREGATION-SEMANTIC-CONSENSUS-FOR-FEDERATED-FINE-TUNIN:start -->
FedAvg 在客户端共享 architecture、parameter layout 与 optimizer semantics 时最直接；各方必须保留私有异构模型时，
parameter aggregate 已没有共同坐标。替代路径是在版本化 public prompt set 上交换输出，由 coordinator 构造带置信度
与 provenance 的 semantic consensus/pseudo-label，再由各客户端独立更新本地模型。通信对象因此从 model state
变为 behavior evidence，但 server 只拥有 consensus artifact，不拥有客户端参数或其真实性。

这允许异构模型协作并显著缩小传输对象，却把风险转移到 public prompt coverage、pseudo-label error、output privacy、
恶意客户端与反复 distillation 的偏差累积。共享架构且可信边界允许参数交换时，参数聚合仍更直接，也更容易解释
update semantics。作者的解析通信比例与有限实验不能外推任意模型规模、网络或隐私保证；生产使用还需独立 secure
aggregation/DP、Byzantine policy 与 held-out evaluation。
<!-- semantic-body-binding:SF-BEYOND-PARAMETER-AGGREGATION-SEMANTIC-CONSENSUS-FOR-FEDERATED-FINE-TUNIN:end -->

真正需要相同坐标的是**被聚合的那部分参数**，不必是整个模型。如果端侧只能放较小 encoder，但服务端需要用大 encoder 消费分类头，可先用公开数据训练端侧代理与 translator，使其特征尽量对齐服务端的固定特征。[FedPromo 的受限设计](https://arxiv.org/html/2508.03356v1#S4)随后冻结端侧 encoder 与 translator，只在本地数据上更新共享特征空间的分类头, 聚合后接回服务端 encoder。它不是跨架构平均整个模型，也不由特征维数相同推出语义对齐。需共同绑定特征版本、归一化、标签坐标和聚合规则，并分别验证端侧与服务端的同域质量、缺类 client 及新域回归。对齐训练与服务器部署都计费；特征漂移或没有可用公开对齐集时，保独立本地头或上段的行为证据交换，不由参数较少或原数据不离端推导隐私或任意迁移。
<!-- source-family:SF-2025-ARXIV-2508-03356 -->

### 去中心化全参数微调必须显式切分 Optimizer Ownership

共享 architecture 且存在可信中心聚合器时，集中式 full-parameter fine-tuning 最容易保持参数、梯度和 Adam moments 的单一提交顺序；资源受限、数据不能离开各 client 且不希望中心节点持有完整状态时，单纯把 FedAvg 换成 peer-to-peer 通信仍没有解决每个参与方无法驻留全部 optimizer state 的问题。

一种受限分支按 parameter block 切分参数更新与一阶、二阶矩的 canonical owner。各 client 在本地 non-IID data 上计算所需贡献，只把带 round、block、base-checkpoint 和 sender identity 的更新发送给对应 owner；owner 完成本 block 的 Adam transition，再让所有参与方在明确 barrier 或有界 staleness 后组成同一 model revision。这里节省的是单 client 的 optimizer memory，并改变通信拓扑；它不允许各 client 各自提交一份“近似完整模型”后再无身份地平均。

这条路线用去中心化和更低单点 state pressure，换取 block hotspot、拓扑故障、non-IID drift、跨 block 不一致和更复杂的恢复协议。任一 block owner 丢失、round 身份冲突或收敛偏离 matched centralized baseline 时，应恢复最近一致 checkpoint，重新分配 owner，或回退中心式/参数高效微调。`arXiv:2606.03209v1` 只支持论文披露的 block-wise Adam、client/topology/model scale 与 non-IID 实验；它没有建立任意生产网络、模型规模或 optimizer 的通用等价性。

<!-- semantic-body-binding:SF-DECA-DECENTRALIZED-FPFT -->

## 序列切分：容量、工作量与就绪窗口不是同一约束

回到保持原模型函数的并行执行。切 samples 只能分开不同样本，不能缩小单条超长序列；CP 必须把同一个样本的状态和工作分给多卡。难点随之变成：本地 query 还需要哪些远端状态、这些状态何时可读、输出及梯度怎样完整归回。短序列可继续留在较小通信组中，只有容量或工作量压力值得时才扩大协作范围。

例如同一 query 看见三个分数相同的 key，本地一个对应值 2，远端两个对应值 4、4。两个局部输出的均值是 3，完整输出却是 `10/3`。需要带回的不是另一个均值，而是它代表的 softmax 权重总量：在相同尺度上把分子 `2、8` 和分母 `1、2` 分别相加。若两边各减去了本地最高分 `mᵢ`，合并前先把每边的分子和分母同时乘 `exp(mᵢ−maxⱼ mⱼ)`，才能用同一把尺子相加。只传 K/V 让查询方自行归一，或在远端先算部分量再合并，都要守住这一步。

多模态RL中的长序列还可分开两段并行：先按视频片段分摊vision encode、汇聚成共同表示，在同一观察与encoder版本不变的多次rollout中复用；随后按policy/reference的序列布局作padding与并行prefill。[LongVILA-R1的受限执行分支](https://arxiv.org/html/2507.07966v1#S3)改变视觉与语言阶段的工作分配，不允许跨vision更新、不同crop或新视频沿用旧embedding。其八A100的局部forward计时不等完整训练step或端到端收益，质量表文差也不能全归并行策略。视觉造数/筛选、全部encoder、汇聚缓存、padding/通信与rollout/update均计费；布局、表示身份或净预算不合时，保重新encode、固定SP/较短视频与单卡数值/梯度参照，不由可装更多帧批准无损训练或生产SLO。 <!-- source-family:SF-2025-ARXIV-2507-07966 -->

上述维度不必总组成正交mesh。在权重和长序列同时压迫单卡容量时，还可沿同一D轴让每个rank只持有一份weight shard和sequence shard：Attention阶段广播所需weight，再all-gather K/V形成受测注意力计算；MLP阶段让weight沿ring传递，各rank在本地sequence上累计相应结果。这是两类状态在单轴上的联合分片，不是把普通TP×SP的两根独立轴换个名字，operator次序与数据布局必须绑定同一个execution plan。<!-- source-family:SF-2026-ARXIV-2604-26294 -->

单轴方案降低常驻状态，却增加weight重传、K/V通信、可能的recompute及overlap/topology依赖。作者千卡MI300X结果主要测forward，16GPU局部forward/backward也不代表千卡完整训练或恢复已验证；故障、梯度累积和optimizer仍要由原step/collective合同验收。通信无法隐藏、拓扑失配或数值/恢复检查失败时，应回退独立TP/CP/SP或原有state sharding，不把容量收益当吞吐与收敛保证。

变长多模态样本还会使固定 Context Parallel degree 留下另一种浪费：长序列需要更多 ranks 才能容纳，短序列却不一定值得支付同样通信。一个受限分支保持 TP/PP 与模型副本的布局固定，先把样本组成 atomic groups，再给各组分配整数 Ring-CP degree，余下资源隐式承担 Data Parallel；Ring 不要求 degree 必须整除 attention heads，因此可出现 3、6 等分组。Runtime 用预建 group pool 避免逐步新建通信组，并在 CPU 上规划下一 global batch、与当前设备计算重叠。这里的近似 packing 加固定分组上的动态规划不等于整个样本分配问题全局最优，profile 的平均误差也不是最坏内存上界。64 张 Ascend 910B、GBS512 的有限短步测试支持这一调度分支，不认证长期训练质量；求解器至多 86ms 与包含 packing、profiling 等的至多 921ms 调度是不同成本。Lookahead 未及时完成、通信组资源不足或 profile 失准时，规划仍可能进入关键路径，须保留固定 CP/DP 分组与保守容量余量的回退，而不把 overlap 当作免费成本。<!-- source-family:SF-2026-ARXIV-2602-21788 -->

另一条路径把「谁和谁做这条样本的 Attention」与「梯度在哪个域归约」分开。短样本在 HDP 维度可以只占一个 rank，长样本才按容量选一组 peers；同一批里的各组不必取同一个 CP degree，原有 TP/PP 布局不变。[ByteScale 的受限实现](https://arxiv.org/html/2502.21231v1#S5.SS1)在已建立的 HDP 通信域里复用点对点收发，不为每条序列创建临时通信组；参与计算的 ranks 仍须使用同一 peer 计划、次序和样本身份。各组累积的参数梯度仍在整个 HDP 域归约，再用本步的全局有效 token 数归一，不能把每个局部样本组当一个独立的优化器。动态组仍会支付调度、P2P 缓冲和尾部等待，Activation offload 并非在短序列也能藏住；收益要看完整训练步而非单卡 token 或名义最长窗口。短样本占主导、通信域难以维持或成本预测站不住时，固定 CP/DP 或受约束的组池依然能更简单地交付同一训练语义。
<!-- source-family:SF-2025-ARXIV-2502-21231 -->

长度变化也可以触发层内实现的选择，而不只调整 Context Parallel 的 degree。短序列未必值得支付长序列方案的通信，长序列又可能超出低通信方案的容量；一个受限分支先把各候选 MHA/FFN 的输入输出固定为相同 sequence-shard 视图，并统一权重切分、转置与函数签名，再按本批长度选择层上的实现。[ParaDySe 的受限机制](https://arxiv.org/html/2511.13198v1#Sx4)以每个模型/策略的 wall-clock 和峰值内存 profiling 建成本模型，已测长度内用回归插值、之外用多项式外推，在受限候选组合中按内存预测筛选并择时延较低的计划；预测差很小时可保留上次计划，减少频繁切换。这是经过改造的固定布局函数库，不是对任意现成框架改一个名称就能免重分片。

共同 layout 只解决指定边界的表示相容，collective 顺序、rank 身份、反向/重算与 optimizer 状态仍须验收，临时 buffer 也会使切换有瞬时峰值。回归外推和层内存求和不是无 OOM 证明，heuristic 也没有遍历所有层策略组合；cache 除 batch/length 外还须绑定硬件、模型、精度、库与 profile revision，最小内存候选亦可能不可行。单节点八 A100、按长度排序的有限负载中存在去掉某策略更快、动态方案支持最长长度反而较短的反侧，累计时间的不同终点不能当同质量训练倍率；粗 memory 模型也会错过较好切换点。全部 profiling、计划/缓存维护、通信/重算、切换峰值和训练质量回归均付费；预测支持、状态一致性或净收益不合时，保固定已验策略、较保守容量余量与明确失败回退，不由热切或最优命名批准任意输入、完整模型收敛和普遍加速。
<!-- source-family:SF-2025-ARXIV-2511-13198 -->

Packed sequence中的document若彼此被mask隔开，CP也不必默认交换每个位置的完整KV。可先让短document尽量完整留在同一worker，只对被拆开的document发送其他query真正需要的prefix；再把这些片段压成连续buffer，避免逐doc小拷贝。划分同时满足每worker等token的非Attention成本与Attention最大负载，过长document仍用PerDoc切分，较短部分才走WholeDoc。它用doc边界、prefix metadata、packing与启发规划换较少通信，不改变原mask或反向梯度归属。[FlashCP受限对照](https://arxiv.org/html/2606.08476v1#S3)仅在单节点八H100与sampled packed序列/head配置中测时，heuristic仍落后ILP，不证明跨节点完整收敛或全局最优。无独立docmask、单doc占主导、计划来不及或净费用反退时，保普通PerDoc/Ring-CP与原同步/梯度验收。<!-- source-family:SF-2026-ARXIV-2606-08476 -->

即使每个 rank 分到同样多的 token，实际 mask 也可能让其中一部分 chunk 看到更多 K/V。[MagiAttention v1.0.0 的固定分派](https://github.com/SandAI-org/MagiAttention/blob/v1.0.0/magi_attention/meta/solver/dispatch_solver.py#L769-L832)在固定大小的 chunk 数能被 rank 数整除时，以可见 query-key 对数估计 Attention 工作，从重到轻放进当前估算负载最低且未满的桶，仍给每个 rank 相同 chunk 数来约束非 Attention 工作。这只改变计算分派，不更改 mask 或梯度归属；面积不等通信字节或实际 GPU 时间，贪心也不保证最优。重排、索引和通信计划计入整步开销，并核验输出与梯度；净收益不合时保留连续分片或原 CP 路径。<!-- source-family:SF-2025-MAGIATTENTION-100-DISPATCH -->

通信分块也不必同时规定Attention的计算任务大小。保留细粒度KV搬运后，可把已经完整写入、尚未分派的连续逻辑KV区间合成一个compute任务，跨越通信块或数据owner；任务领取时冻结区间，后到数据留给后续任务。每个Q–KV交互仍须恰好覆盖一次，局部输出要连同softmax归一统计合并，目标只在全部贡献齐备后完成；“已收到地址”不等数据可消费。[LiquidCP的受限训练分支](https://arxiv.org/html/2611.04401v1)以提交后的ready前缀、partial合并锁与独立完成计数维持这条依赖链，改变的是任务与通信边界，不是把局部Attention直接平均或取消同步。

更大任务能摊薄调度，却须等待更多输入并占用更多资源；该分支的backward就因dK/dV寄存器压力保留一KV tile的任务粒度，不能直接照搬前向合并。Placement仍要兼顾token容量、Attention工作和短序列碎片，规划、锁、partial归并及梯度发布均付费。单机八H100的长文对照仍有backward反退，完整层计时也不等全训练收敛；代数可组合更不能替数值与梯度回归。就绪窗口不足、顺序或净费用失配时，保留固定Ring/PerDoc分块与原已验同步，不由细粒搬运或较高局部吞吐批准任意拓扑的训练加速。<!-- source-family:SF-2026-ARXIV-2611-04401 -->

长序列切到多个rank后，跨边界对象也不一定是完整KV：若每段已知输入定义对既有状态的对角仿射更新，可以先在本地用零初态得到贡献和累计衰减，再用前段真实末态修正本段各chunk。一条[受限线性Attention分支](https://arxiv.org/html/2507.01004v1)按state坐标切tile，逐段传播接收方所需的prefix状态，并把不依赖该状态的局部计算放在重叠窗口；它不是取消通信、跳过原始输入，也不能把前向边界状态与反向梯度混作同一对象。算子/decay、序列与rank区间、tile布局、dtype和stream完成顺序必须共同绑定，先对单卡reference检验输出、边界和梯度，不照抄未闭的伪码当实现。少传冗余state不证明最短关键路径：分包/链路启动、HBM和逆向传播、重算与数值回归仍付费，固定每rank长度的弱缩放也不等同固定总序列加速。转移不满足分解条件、通信隐藏失败或净质量/费用回归时，保留普通P2P或AllGather后扫描、较粗tile和原已验ContextParallel，而不由“零overhead”名称签发无等待、完整等价或普遍吞吐保证。
<!-- source-family:SF-2025-ARXIV-2507-01004 -->

对最基本、可累加的因果线性 Attention，[LASP 的点对点分支](https://arxiv.org/html/2404.02882v1#S2.SS2)让每个 rank 做自己的片内因果计算，再用前一段发来的累计 \(K^\top V\) 状态补片间贡献，并把加入本段贡献的状态向下一段转发。反向传递的不是这份正向状态，而是后续片段对边界状态的梯度，沿相反方向累积。单份消息不随本段 token 数增长，却仍受 head 维度、batch 和链路启动成本影响；前缀依赖仍留在串行链上，本地计算重叠也不会取消反向或 DP/FSDP 的其他通信。普通 softmax 不能用这份前缀状态替代 K/V。段短、链在关键路径或实际梯度回归不合时，不只按消息字节选择，而应对照全量 K/V 路径或下面的并行状态交换。<!-- source-family:SF-2024-ARXIV-2404-02882 -->

如果每个分片只需提供一个可相加的状态，分片之间也不必等前段算完再逐站转发。[LASP-2 的因果线性 Attention 分支](https://arxiv.org/html/2502.07563v1#S3.SS2)先并行算各段的 \(M_t=K_t^\top V_t\)，用一次 AllGather 交换状态；每个 rank 只把自己之前的状态加到前缀，并与本地因果 Attention 的贡献相加。段内计算可与交换重叠，反向则另行交换状态梯度、按后续段累积。每份状态的大小随 head 维度而不是该段 token 数增长，但每个 rank 仍要接收、保存并处理其他分片的状态。因而较长分片可能值得换取更短等待，通信组大或链路受限时则可能不划算；完整 step、梯度和峰值驻留都需校验。混合模型的 softmax 层仍须交换实际 K/V，不能复用这一摘要；拓扑或内存不合时，分段 P2P 与原有 Ring 仍是对照。<!-- source-family:SF-2025-ARXIV-2502-07563 -->

对普通softmax attention，序列切分后的反向通信还可以重选谁驻留、谁绕环，而不改变每个query/key/value的梯度归属。前向让Q驻留、KV绕环之后，一条[受限反传分支](https://arxiv.org/html/2509.19836v1)让KV及其梯度留在owner，把Q、dQ、dO与每个query行的LSE和`D=rowsum(dO⊙O)`送过各KV分片；这项逐行统计不能换成跨query的完整`O dO^T`，原文打印展开式与逐行算法在此不一致，不能把它当完整正确性证明。按文中等宽向量计数，后向payload由4Nd变为3Nd+2N，不是整个训练step自动少25%时间。节点内外分层ring和三buffer可重叠部分搬运，但gradient必须先产生再发送，buffer复用也须等待最后消费者；activation的独立窗口不能直接批准反向提前消费。临时驻留、warmup/drain、FSDP竞争、通信启动与梯度/质量回归都付费，弱扩展的有限实测不签固定长度线性加速；布局、逐行统计、数值或净费用不合时，保留普通Ring/DoubleRing和保守重算，不从少一组宽向量授精确实现或普适吞吐保证。

<!-- source-family:SF-2025-ARXIV-2509-19836 -->

当一个环不足以利用可用通信通路时，还可以保留局部Query，把不同KV片段分到多条ring并行传递，再按各分块的softmax归一统计合并局部输出；这不是平均若干局部attention，也没有改变允许的token交互。一条[受限拓扑分支](https://arxiv.org/html/2509.26541v1#S4)把交换图的多环分解与节点内All-to-All、节点间批量Send/Recv共同选择，试图让相同数学计算更贴近链路结构。逻辑边不重合不保证物理NIC/交换机不争用；causal区间、全覆盖与负载平衡须另核，不能由打印的划分式直接批准完整正确性。规划、细块/双缓冲、拼接物化、同步及输出/梯度回归都付费，小通信量或计算占主导时额外分环反而不合算，分层实现也可能慢于flat collective。原评价把独立计得的通信和计算时间相加，不等真实重叠墙钟；应以完整step的质量与净收益选择多环、单环或原Ulysses，而非把局部通信倍率当普遍训练加速。

<!-- source-family:SF-2025-ARXIV-2509-26541 -->

多条环仍可保住本地 Query；当 Q 和 K/V 都长时，还可以把同一 attention head 的两条 token 轴同时分片，让一个设备只算 `(Q片, KV片)` 的交点。[ATTENTION2D 的有限分支](https://arxiv.org/html/2503.15758v1#S3)在行内聚 Q、列内聚 K/V，按原因果范围计算局部块，再把每个 query 的最大值、归一分母和加权值分子统一尺度后合并，并行归约回原 query 分片；反向重算依然按行归并 `dQ`、按列归并 `dK/dV`，不能把前向输出分片直接当梯度归属。方形网格与等宽口径下，每 rank 的单样本、单层、单头交换主项随 `NH/√P` 增长（`N` 为序列长度、`H` 为头维、`P` 为参与设备数）；它不等整个网络字节或完整训练步时长。换布局、临时缓冲、归约与反向重算仍付费。有限集群里，流水方案因阶梯 mask 需多次调用并缺少拓扑感知优化，未总胜非流水；单流水级的优势也不代全模型。应逐布局验因果位置、全局归一、空块、输出与梯度以及整步费用；拓扑、内存或净收益不合时，保留成熟的一维环或已验 collective。<!-- source-family:SF-2025-ARXIV-2503-15758 -->

分块归并还需要一份数值与写入合同，而不只是正确的数学公式。各后端传出的 LSE 必须注明对数底和 dtype：log2 与自然对数统计不能直接混合；空稀疏行也须定义输出、LSE 和梯度，而不能在全无有效 key 时继续计算未定义的归一化。[MagiAttention v1.1.7/1.1.8 的具体接口](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.8)区分低层 reduce 梯度向调用者 buffer 累加与 single-writer 覆盖，公共 autograd 的默认 dtype 又不等于所有低层接口默认值；调用者必须按真正 writer 数量决定初始化、累加与归属。并行执行时 workspace 还应绑定 stream，复用前等待最后消费者，而不是由同名 buffer 推断依赖已经结束。额外转换、初始化、同步与输出/梯度回归都会付费；数值约定或所有权不一致时，回退已匹配的后端、显式 buffer 和单卡 reference。硬件 API 声明、日志未报错或 CI 通过不替代所用路径的数值验证。<!-- source-family:SF-2026-MAGIATTENTION-117-118 -->

如果 attention 本身变成动态稀疏，之前给稠密算子设计的分片也要重算。[DSV 的视频 DiT 分支](https://arxiv.org/html/2502.07590v1#S7)先用稠密训练中的注意力学习近似打分，再让稀疏阶段只消费选出的 K/V。按 head 重排时，原有 All-to-All 可用，但各 head 的稀疏度不同会制造慢 rank；按序列切分则保留各 rank 的 Query，只取需要的远端 K/V，代价随实际选中位置、临时驻留和链路变化。它可以在快互联内按 head、跨节点再按序列，以画像选择组合，而不是把“稀疏度”直接当网络节省。预测、索引与反向仍需计费，并验近似注意力的质量；稀疏模式不稳、峰值装不下或慢链路抵消收益时，保留较保守的分片或原稠密路径。<!-- source-family:SF-2025-ARXIV-2502-07590 -->

### Diffusion LM 的 Context Parallelism 应围绕 Corrupted Block State 设计

自回归训练按连续 token shard context 容易维持 causal 边界；masked/block diffusion 每步只更新部分 corrupted blocks，若仍全量交换 KV，会让长上下文通信吞掉并行收益。Block-parallel 分支按 corrupted region 划分训练工作，只同步本步真实依赖的 KV/hidden state，并把 noise schedule、block ownership、mask revision 与 collective plan 共同版本化。<!-- source-family:SF-2026-ARXIV-2609-19242 -->

localization 减少通信，却会引入跨 block 依赖遗漏、负载不均、mask 漂移和更复杂的 backward graph。作者结果只覆盖披露 diffusion LM、长度、GPU 与网络；依赖密集、block 分布倾斜或收敛偏离 dense baseline 时，应扩大交换范围或回退常规 sequence/context parallelism。

### Context Parallel 的 buffer 也有容量上限

Ulysses-style Context Parallel 用 sequence shard 与 All-to-All 交换 head/sequence views；一次物化全部 heads
在中等长度下 launch 少、控制简单，是合理基线。但当 context 极长时，通信/attention buffer 可能先于 Attention
公式本身成为 OOM 边界。一个条件化分支是按 head chunks 建立小流水：

```text
all-head materialization
→ preallocate final output buffers
→ head-stage partition
→ All-to-All + attention for one stage
→ reuse bounded communication/attention buffers
→ fill final output buffers at the corresponding head positions
```

它用更多 stage、collective launch 和 ordering state 换 memory headroom；chunk 越小，capacity 越好，overhead
通常越高。每个 stage 处理的 head 数 `U` 必须能被 Context Parallel device 数 `C` 整除，保证每个 rank 获得整数个 heads。
复用的是 stage 的 Q/K/V 与通信临时 buffer，不是取消完整 final output：后者在开始时预分配，执行时按 head 位置填入，
避免结束时拼接各 chunk 带来的额外物化。GQA 还要求 head ordering 与 KV group 复用一致。传统一次性 Ulysses 在 buffer 可承受、短 context 或
希望降低 orchestration cost 时仍成立。Untied Ulysses/UPipe 为这条 memory–throughput trade-off 提供了 H100
实验性证据，不证明其 chunk 大小或长上下文倍率可跨 topology 与 framework 外推。

当一个 head 需要处理的完整序列也装不下时，分块轴可以转向序列。按因果次序重排各 rank 的 token 分片，并让标签沿同一位置映射进入 loss。[FPDT 的同层流水](https://arxiv.org/html/2408.16978v1#S4)将每一块的 Q/K/V 从序列布局换到 head 布局。当前块的 query 用完后，后续块仍须从主存取回先前的 K/V，才能按原因果关系累积完整 Attention。训练反向可直接预取前向保留的换位后 Q/K/V，绕过一次额外换位。得到的 dQ/dK/dV 仍须归还原分片，才能继续本地投影的反向计算。流水的同步边界应跟着这些实际的读写关系走。前块最后一个消费者完成之前，下一块不得覆盖其缓冲。

这种分块把峰值显存换成主存驻留和重复取回，双缓冲也会占用额外空间。较短块虽然更容易装下，却可能让计算无法盖住预取和交换。多卡共享 PCIe 带宽或跨 NUMA 访问时，要按实际拓扑分别计入拷贝、Collective 和完整训练步。FPDT 在所测路径中为 FFN 选用更细粒度的块，保留其显存内执行，因为逐 token 计算不足以覆盖卸载成本。先对同一序列、精度和有效标签核对输出、梯度与整步耗时，再单列容量上限。若搬运和同步抵消收益，而常规 Context Parallel 已有足够容量，则可沿用原布局。<!-- source-family:SF-2024-ARXIV-2408-16978 -->

配得下 Attention 的临时 buffer 后，仍要找出完整 step 中下一份活得太久的张量。[ALST 的长序列训练实例](https://arxiv.org/html/2506.13996v1#S3)把三件事分开：MLP 和 logits/loss 的中间张量可按本地 token tile 缩小工作集，但须归并到同一有效 token 分母；Attention 仍有跨 token 依赖，需要 Ulysses 在 sequence 与 head 布局间交换；跨层保留的 activation 则可移到 CPU，到反向再取回作为重算起点。三种节省对应不同峰值，不能用“切小 Attention buffer”替代。

扩张 sequence parallel 的 rank 数也不保证所有状态等比例变小。以该实现的 GQA 为例，Q head 仍须合法分片；当 rank 数超过 KV head 数且分组允许时，K/V 要复制到消费它的 Q 分片，通信和驻留账须重新核算。移出 activation 也只是把容量与传输压力交给主存和链路。若普通 Ulysses 已能运行，新的 tiling 或 offload 未必值得；比较收益时先做同长度、同精度、同有效样本的完整 step 对照，再另报能装入的最大长度。更长序列能跑通，不是相同任务的吞吐或收敛证明。<!-- source-family:SF-2025-ARXIV-2506-13996 -->

低带宽链路上，另一条受限分支先把需要交换的 activation 投影到动态选择的若干低维 subspaces，再传输系数并在接收端重构。它把通信 bytes 换成 projection compute 和有损误差，因此 subspace basis、selector revision、重构误差、训练 step 与 fallback 必须共同进入 activation identity；只比较压缩率会掩盖收敛漂移。网络带宽充足、表示快速变化或误差超界时，应停用 projection 并回退原始 Context Parallel。作者在特定模型和低带宽设置中的结果不证明任意 topology 或训练阶段都能保持质量。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-16384 -->

跨训练边界的压缩还可以合并样本，而不只是近似每个 activation：一条受限 split-learning 分支按 client 末层的 CLS-attention pattern 将 batch 聚类，分别平均同组 features 与 one-hot labels，再沿组内共享的重要性保留少量 token，把较小的 activation 和反向梯度交给两端。此时 soft label 保存的是组内类别比例，不是原样本—标签配对；attention 相近也不保证语义相同。对固定的分组和选择分支准确应用链式法则，只证明压缩计算图可以反传，不能把它继承为未压缩 batch 的相同 loss 或 SGD：非线性消费者通常不与样本平均交换，组大小、loss reduction 与丢失位置都会改变训练目标或权重。应共同保存原样本/分组、soft-label 规则、保留 token 身份与梯度回填关系，并将这种有意的支持变化与精确算子重排分开验收。[ADC 的有限 DeiT 对照](https://arxiv.org/html/2509.15058v1#S4)按通信预算允许压缩后训练更多步，不提供等算力或等时间的普遍优势；个别聚类读出仍反退，不能把相近热图当无损证明。聚类/排序、client 原 batch 的计算与驻留、soft labels/索引、全部前后向传输和新增训练步都计费，主 payload 比例不替完整 wire bytes。目标语义、质量或总费用不合时，保留未压缩 split、较弱压缩或普通 bottleneck，并以同一最终任务与实际端到端成本验收，不由少传 tensor 批准原训练语义不变。

<!-- source-family:SF-2025-ARXIV-2509-15058 -->

保留原样本和token时，也可让split-PEFT的activation精度沿训练过程变化，而不固定从第一步就低bit：将通道精度参数放入独立优化组，以连续gate和位宽正则逐步降低表示预算。[AMAQ的受限分支](https://arxiv.org/html/2510.05468v1#S3)仍是在有损路径上更新adapter，continuous bit proxy不等任意fractional-bit已能打包上网，平均位宽也不约束每通道/每步的真实payload。高精度热身、gate/rounding、scale/metadata、双向activation/gradient和LoRA传输须共同结算；较低最终bit不能替整个训练的通信预算。更快精度更新或过强正则仍可失稳，某些任务质量及真实字节/时延也劣于固定量化，不由gate认证自动无损或全局最优。全部选参/训练、双方计算与网络、独立任务和恢复回归均付费；质量、打包支持或净预算失配时，保留固定较高bit、少切分层或原BF16/PEFT，不将本地原数据未传输升级为隐私和生产稳定证明。

<!-- source-family:SF-2025-ARXIV-2510-05468 -->

#### Tensor Readiness 重排与跨步缓存不是同一合同

按 head 切 buffer 解决容量，所有 Q/K/V 都 ready 后再交换则简化执行顺序。所测 DiT 中，V 没有 Q/K 的 normalization/RoPE 后处理，因此可以在 V ready 后先启动拓扑分层交换，同时推进 Q/K 计算；通信隐藏多少取决于两个窗口的相对大小。这里仍传本步 tensor，runtime 负责 layout、完成与 attention-ready 顺序，不能把精确重排理解成允许换用旧值，也不从算法级等价推出任意 kernel 的逐 bit 一致。

**DiT 推理的近似分支**则另用 V 的跨 denoising-step 变化提出 active-token mask：各 ranks 通过交换获得一致的全局选择，更新活跃 Q/K/V、其余读取旧 cache，并以 warmup/周期 full refresh 控制历史。Cache 必须绑定 step、layer、token/head 与 mask 身份；V 稳定不证明 Q/K 稳定，更不提供一般误差上界。它用额外 tensor 驻留、mask/all-gather/scatter 和 staleness 换少量慢链路传输；质量预算超界时，full refresh、停用 cache 与原始 All-to-All 都是回退。

[CoCoDiff v1](https://arxiv.org/html/2604.14561v1)的 Aurora/Intel Max1550、四 DiT、50 steps 证据显示 cache 可引起 OOM，head 并行饱和后未优化 Ring 也会抵消收益。脑片 inpainting 的 SD3.5 center PSNR 从23.65降到21.95、SSIM从.8390降到.8075，联合方案的差异不能全归因单一模块，也不能用“noise floor”免去质量验收；这些受限数据不证明自然图像全质量或生产tail SLO。训练主线仍要求原 optimizer/operator 语义，该推理近似不能无标记迁入训练；Inference 章节只接手 workload、quality 和 SLO，不重复本章 collective 原理。<!-- source-family:SF-2026-ARXIV-2604-14561 -->

### 从等 Token Packing 到有界 Attention Workload Pool

固定 token packing 让每个 packed sequence 占用相同 token budget，能够平衡 activation memory 和线性复杂度算子；
Ulysses 再在每个 CP group 内切分 sequence/head view。在 raw sample 长度分布不重、或 communication orchestration
更昂贵时，这条路径仍最简单。但 dense causal attention 的工作量近似取决于 packed sample 内各原始序列长度平方和：
相同 token 数可以对应完全不同的 attention FLOPs，跨 CP groups 的最慢 replica 会继续拖住 DP synchronization，并把
不均匀 microbatch 时间传给 PP bubble。

一种实验性演进不是把 outlier 延迟到下一 optimizer step，也不是把 attention 扩成 cluster-wide service，而是先冻结
本 step 的 raw-sample multiset，再把若干 DP replicas 组成固定大小的 sequence pool：全局 sampler 用 workload-aware、
exact-cardinality placement 让各 pools 的总 attention work 接近；每个 pool 内再把 sequence×head tiles 分配到 GPU，
并由 per-iteration CPU plan 驱动 Q/K/V 与 output exchange。DP 扩容时增加 pool 数量而不扩大单个 pool，使
redistribution scope、通信域和 failure domain 保持有界。Sampler 拥有 step membership，pool planner 只拥有执行放置，
optimizer/checkpoint 仍拥有训练状态；restart 后重建 groups 并重算 plan，而不是把临时调度状态写入 checkpoint。

这条路线获得更小的 straggler tail，却新增 all-to-all bytes、CPU planning、metadata broadcast、KV dedup、
floating-point operation reorder 与 topology-sensitive pool/tile 参数。更大的 pool 提高聚合范围，也会增加通信；
overlap 只能隐藏中段，first dispatch 和 final return 仍暴露。现有证据绑定 Qwen3-30B-A3B、256K/1M packed
sequences、mbs=1 与 NVIDIA NVLink/RoCE，且没有证明 bitwise-equivalent gradient、sparse/linear attention、
完整 DistCA/WLB-LLM end-to-end superiority 或跨 topology 收益。短 context、轻 skew 或控制开销占主导时，
packing + Ulysses 仍更合理；统一高带宽域内，global pool 也仍是可比较分支。数据 packing identity 归第 27 章，
PP bubble 与 schedule 归第 38 章，本章只拥有跨并行维度的 workload redistribution contract。

保持本 step 的样本不变并不是唯一选择。若特别长的文档让流水线等待，并且允许调整样本进入训练批的时点，sampler 可以把到达的离群文档按长度分桶暂存，桶内凑齐一轮的微批份数时每个微批分一篇；其余文档仍按各自的 attention 工作与线性算子成本装包。组内 context parallel 是另一层决定：按文档对称切分能让各 rank 的有效 attention 工作更接近，却可能让 tile 变细、降低 kernel 效率，因此用实际 shape 的 profile 比较逐序列与逐文档切分，而不只比 FLOPs。[WLB-LLM v1](https://arxiv.org/html/2503.17924v1#S4) 的有限训练对照没有证明延后后的每步样本权重和恢复轨迹相同。应用这条路线时要约束等待、记录排队文档及归属，并用相同数据预算检查训练与恢复；不能保证这些条件或较细切分没有净收益时，保留固定 step 样本的重排与原 kernel。<!-- source-family:SF-2025-ARXIV-2503-17924 -->

另一种拆分不是扩大固定pool，而是把不含模型参数的core attention从投影和MLP路径中逻辑分离：query可切成较细工作项，分别读取所需完整K/V，再按预计算量、传输与当前负载重批和放置；含参数路径仍维持自己的训练布局。[CAD的受限分支](https://arxiv.org/html/2510.18121v1)还允许GPU在原地切换执行角色，因此逻辑独立池不等于两套永久隔离硬件，也不免除KV驻留和双缓冲成本。调度只改变算子执行位置，不能改变样本、梯度依赖与step身份；query小片过细或上下文较短时，首尾通信与规划可能盖过均衡收益。原H200/TP8及指定长序列负载支持这一替代，不把重实现且未含全部延期执行优化的基线差额当通用领先或逐bit梯度保证。Profiling、重批、传输、驻留和角色切换均计费；拓扑、依赖或净收益失配时，回到原训练布局、有界pool与成熟Attention执行。

<!-- source-family:SF-2025-ARXIV-2510-18121 -->

不拆出独立 Attention pool，也可以先放松“每组并行度相同”。同一训练步的一个 micro-batch 有少量超长和大量短样本时，最长样本需要较大的 SP 组才能放下激活，短样本若沿用同样的组也要付通信成本；但一律选能放下它的最小组，又可能让某组负担过重、拖慢这批样本。[FlexSP 的做法](https://arxiv.org/html/2412.01523v1#S4)以实测的各组显存、算量和链路代价为输入，在固定卡数下为该 micro-batch 选择几组互不相交、大小可以不同的 Ulysses 组，再按实际长度安排其中的样本，目标是缩短最晚完成的组而非让单条序列最快。变化的是放置与通信，不是本步样本、Attention 依赖或梯度同步。作者在长尾训练样本与指定 A100 拓扑上验证了这项取舍；长度接近、估时漂移或换组收益不足以覆盖规划与交换时，固定分组仍更简单。<!-- source-family:SF-2024-ARXIV-2412-01523 -->

如果互不相交的大小组仍难填满空闲容量，一条不同的执行分支把 rank 排成对齐的二叉 SP tree，允许同一 GPU 在同一 attention pass 参与路径上多个层级的 nested groups：长序列用上层大组，短序列填下层小组。Planner 在 token budget 内以模型 profiling 的 communication prologue、compute、epilogue 代价搜索长前缀并贪心放置短尾；executor 再用各自保持 issue order 的 compute/communication queues 交错不同节点，防止后发 collective 抢走前发关键路径带宽。<!-- source-family:SF-2026-ARXIV-2609-22755 -->

Nested groups 增加重叠机会，也增加必须共同满足的状态约束。保存昂贵上层节点的 activation、重算较便宜下层节点可以节省重算，但同组 ranks 要使用一致的 save/remat 决定，否则某个 rank 跳过 collective 就可能使其他 rank 等待。输入 all-to-all 将已有样本重排到 tree，返回 all-to-all 在 loss 前恢复原布局；planner 只拥有执行位置，不拥有样本、objective 或 optimizer-step membership。Token budget 是规划目标而非所有 heuristic 输出的安全证明：NSP Algorithm 1 的 greedy tail 在找不到满足预算的 unit 时仍选择当前 token 最少的 unit，因此执行前验证容量并在不可行时回退或重规划，是额外的工程要求。

这条分支以规划、两次 layout exchange、group-uniform 状态和 backend 配合换取更少 straggler 与重算；静态 SP 或原有不相交动态组在长度轻偏斜、短 context 或规划通信不能摊薄时仍合理。Exact-v1 的作者计时限于同一训练栈、64张未披露型号的 NVIDIA GPU、Qwen3 MoE 30B/235B、每 batch 2M tokens、最长192K/384K、FSDP64，235B另用EP8和CPU optimizer；mixed precision 的具体 dtype 未披露。50次 warmup 后50～100次均值及受限消融支持执行取舍，不证明收敛质量、bitwise gradient 等价或跨拓扑优势。SP树只改变 attention 执行，PP的stage schedule仍由第38章接手。

不允许跨 rank 协调时，还有只在本 rank 的 `K×B` 有界窗口内，将记录分成 `K` 个各含 `B` 条的 pack 的分支：按预先校准的长度成本先放入较轻且未满的 pack，再只接受保持条数、降低最大估计成本的交换。它保窗口记录，却改变每个 optimizer step 的共批人口，与前面冻结本 step multiset 的 pool 不同。单条最大成本、窗口平均成本及 rank 间窗口总量差，均不能靠局部排列消除；低 CV 不认证内存可行或收敛质量。[受限 lookahead 对照](https://arxiv.org/html/2610.21162v1)只有同一 reader 路径的 `K=1/32` 隔离了该旋钮，跨 campaign packing 比较另含 loader 差异，尚未验证 LLM heldout 与 exact restart。Host staging、首包等待、排序与 shuffle/窗口恢复都付费；必须保存合法顺序和恢复状态，以完整 step 与质量验收，轻偏斜或成本代理失配时保留原固定条数流或显式跨 rank 调度。<!-- source-family:SF-2026-ARXIV-2610-21162 -->

### 长上下文训练负载不能只按 Token 数均衡

两个 rank 各装 8 个 token，一个装一篇长 8 的文档，另一个装两篇长 4 的文档。若文档间不可见、因果掩码含对角线，前者有 `8×9/2=36` 个有效查询—键对，后者只有 `2×4×5/2=20` 个。两边总长度相同，差别就来自 `sum(length^2)`。只有能跳过被遮蔽区域的执行路径才可能兑现这份差额。调度要同时约束 token 与激活容量、估计各分片的注意力工作量，再结合实际 sequence/context parallel kernel 校准。

二次 proxy 不覆盖 sparse/linear attention、padding、通信和 kernel saturation。系统必须以实测 step time 修正模型；短序列或线性算子场景仍可使用 token-count 简化，不能把 proxy 当硬件无关真值。

<!-- source-family:SF-2026-ARXIV-2607-23250 -->

如果超长样本只占少数，不必让每个长度档共用为最大样本准备的 SP 与重算深度。可以先按 pack 长度实测可装入显存的并行度和 activation checkpoint 组合，再从短样本开始按 rank 的 shard 边界组装，尽量不让本可留在单个 shard 的样本支付跨 shard attention；训练在有准备的配置间切换。这是不同 pack 档选用不同执行配置，不是同一次 attention pass 内把同一 rank 发到多个树节点。[同一 128K 档的受限 profile](https://arxiv.org/html/2503.07680v1#S3)中 SP4 越过显存，SP8 要重算更多层却比 SP16 略快，因而既不能只追更大并行度，也不能只追更少重算。分桶、额外配置、collective 以及重算都计入 step；原实现还调整课程和 loss 归一，吞吐差额不说明训练目标或收敛相同。长度偏斜轻、拓扑变化或不足以摊薄切换时，保留已验固定 SP/重算配置与常规 packing。<!-- source-family:SF-2025-ARXIV-2503-07680 -->

负载均衡还能跨过一个必须显式承认的边界：调度样本只是重排既定工作，调整每个 microbatch 的稀疏 Attention budget 则会改变实际训练计算及近似程度。一个条件分支先 profile 目标硬件上的 kernel 时间，用瓶颈 microbatch 减少 Attention 工作、非瓶颈增加预算来靠近运行时 anchor；再按近期预算的平滑估计做 CPU 长度分桶、data-parallel 分配和 microbatch 装箱。运行时预算控制与预批次重排因此分责，不能把后者的一次预测当成前者的真实测量，也不能声称 budget 改变后仍是完全相同 objective 的执行。

累计 routing-score coverage 只约束 Attention 选择代理，不保证任务质量；profile anchor 的可行集可能空，运行时必须保留固定 budget 与只重排的路径，而非默认总能补齐目标。作者受限长上下文实验中组合控制优于单独调度，但单独调度并未始终胜出，平均质量接近也遮住 summarization、code 与更激进预算的退步。额外 CPU 控制、profile、预算历史和预测漂移都进入训练状态，需共同保存，并在目标 task slices 上验收；稀疏近似不可接受、预测失配或控制成本高时，既定计算量的长度均衡仍更可靠。<!-- source-family:SF-2026-ARXIV-2604-13847 -->

## 从布局边界到 Expert 执行计划

序列切分展示了 shape 相同为何仍可能有不同数据含义：一份张量可能是完整值、局部 slice，也可能是尚待归约的 partial sum。进入多维并行前，应先让 producer 和 consumer 对这份含义达成一致，再决定如何编译和验证通信。

选择并行维度之后，还要决定 layout 语义在什么位置执行和验证。一条条件分支用同一份 module-boundary placement plan 描述输入、输出和参数布局，却保留两种执行模式：验证模式用 DTensor 暴露不合法转换并 fail fast；生产模式在边界编译 collectives，内部使用 local tensors，避免逐 operation 的分布式 metadata 路径。共享的是逻辑 plan，不是验证 backend 与生产 backend 必须执行完全相同的 primitive。

这种分工把语义检查和 hot path 成本分开，却增加 compiler、边界 coverage 与 fallback 的维护。opaque 域、具体 collective 或尚未支持的布局不能因同一 plan 就标已验证；一步 gradient 对照和 16 Ascend 上有限 60-step 运行，也不证明所有 optimizer 状态 bitwise 一致或长程收敛等价。不同 mode 的速度对照不能把全部差异唯一归因于原生 DTensor metadata。边界无法表达、梯度/状态不符或收益不足时，保留验证执行、显式通信与成熟分布式 runtime。 [必要机制与反证](https://arxiv.org/html/2609.21594v1)。<!-- source-family:SF-2026-ARXIV-2609-21594 -->

自动规划还可把决策粒度降到 joint forward–backward 图中的 operator，而不先给整个 module 固定一个并行角色。每个 operator 从语义许可的 placement 集合中选取输入、输出和参数分片，相邻布局不合时显式插入 redistribution；forward 与 backward 只须对跨边界传递的张量保持合同，内部算子不必沿用同一布局。这允许一条投影的前向按 head 分片、反向按 sequence 分片，却仍须保存真实通信与梯度依赖，不能将布局不同解释成更新目标可以变化。<!-- source-family:SF-2026-ARXIV-2611-08660 -->

[这条受限组合分支](https://arxiv.org/html/2611.08660v1#S3)不把所有动态行为塞进静态搜索：对 data-dependent MoE routing 或专用 context-parallel Attention，由用户实现内部计算/通信，只向外围 planner 暴露固定输入输出 placement；外围自动选择须服从这份边界。固定权重分片后的近似图优化、成本校准与重规划均付费，不证明任意显存预算或全局最优。不同编译粒度与 overlap 仍可能解释部分性能差异，单个 plan 中出现的新组合不等该组合独立贡献全部加速；动态边界、梯度或完整 step 净费用失配时，保留手写区域、原稳定 recipe 与实跑验收。

### MoE 多维并行必须共享一份 Token Dispatch Contract

Dense 模型可以先分别选择 DP、TP、PP，再以相对稳定的 tensor shape 组合；MoE 又引入 token→expert routing、容量约束和 All-to-All，原先可局部优化的并行维度会在同一个 critical path 上耦合。把 EP 视作 dense plan 之后的附加开关，会遗漏 token permutation、dispatcher layout、load balance 与不同 rank groups 之间的顺序依赖。

更完整的 runtime contract 是先冻结 router 输出与 token identity，再由同一配置共同决定 EP、TP、DP、PP 和 dispatcher；执行完成后再把 expert outputs 逆置换回原 token 顺序。Router 拥有语义选择，dispatcher 拥有 permutation 和 transfer，parallel runtime 拥有 rank groups 与 collective completion，optimizer 只提交完整 step：

```text
token identity + router decision
→ capacity / load-balance policy
→ token permutation and expert dispatch
→ EP × TP × DP × PP execution
→ inverse permutation and step commit
```

这让并行布局可以围绕真实 MoE dataflow 联合优化，却扩大配置空间、collective 干扰和 straggler 风险；小规模、路由收益不明显或网络较弱时，dense 路径或更少并行维度仍更可控。`arXiv:2603.07685v1` 的 §2.1 只建立 token dispatch 语义，真正支持 parallel folding 与 EP/TP/DP/PP 多维组合的是 §3.3，§8 才给出所测模型和集群配置；§11 之外不能外推极端路由倾斜、未覆盖网络或失败恢复条件。<!-- source-family:SF-2026-ARXIV-2603-07685 -->

负载稳定时，固定派发计划更简单；容量需求波动时，可以固定本步 router 的目标和权重、以及容量策略已接纳的 token→expert 分配，只切换执行计划。若改变上限导致溢出或丢弃集合变化，就是 [admission 变化](https://arxiv.org/html/2206.03382v2#S4.SS1)。[Tutel v1](https://arxiv.org/html/2206.03382v1#S3.SS2) 已能在同一常驻参数分片上切换 EP+DP 与 EP+MP，并在线分桶试配流水深度与 All-to-All 算法；[v2](https://arxiv.org/html/2206.03382v2#S3.T4) 保留 DP，并在两端之间加入混合并行度 `r`，用更多 token 副本换更小范围的临时参数 all-gather，再把部分结果合回原 token。切换不重分常驻权重，但搬运、缓冲和同步仍有成本，数学等价也不保证逐 bit 一致。[预建配置表](https://arxiv.org/html/2206.03382v2#S3.SS3) 按容量档联合试配 `(r, 流水深度, All-to-All 算法)`，运行时查表。[图 12](https://arxiv.org/html/2206.03382v2#S5.F12) 只说明所测 MoE 层的配置排序随容量和模型形状变化；通信量模型不是整步时延。离线试配、重校准与回退成本都要计入整步预算；缺档、拓扑失配或收益不足时，退回能处理同一批已接纳分配的已验静态计划，不额外丢 token。

固定 permutation 后，也不必把“所有 token 已到达”当作开始 expert 计算的唯一门槛。可以先用各 source rank 的 token counts、排他前缀和本地稳定排序确定逻辑 buffer 地址，再由 tile readiness 推动物理执行：payload 写入完成后发布 release 信号，消费者 acquire 后才读取对应 tile。这样，传输到达顺序可以变化，而 token identity 与目标位置不变；但 combine 仍须等齐同一 token 的 Top-k expert 贡献，并按约定顺序归约，不能因某个 rank 先完成就先局部累加。浮点加法的结合顺序属于数值合同，不由网络调度器接管。<!-- source-family:SF-2026-ARXIV-2604-19241 -->

Tile readiness 还要回答“沿哪个维度切才有人能消费”。输入侧的 GroupGEMM 可独立处理已就绪 token 行，因此能先把本地 token 整成计算 tiles，再等远端行。输出侧不能照抄这个切法：同一 token 的 Top-k expert 贡献在归约前彼此关联，但不同 hidden 列块可以独立合并。让多个 expert 优先生成同一列块，等这一列块所需贡献齐备后就可以归并和发送，而不必等所有列。切得过细会损伤 GEMM 效率并增加同步；重排、缓冲区和协调也可能吃掉重叠收益。[Comet 的受限前向对照](https://arxiv.org/html/2502.19811v1#S3.SS1)支持这两个依赖轴的区分，不证明跨节点全训练获益。

执行层可用 persistent workers、relay 与 scoreboard 把 dispatch、GroupGEMM 和 combine 的局部阶段重叠起来，代价是 SM/HBM 预算、原子队列、发布协议和调优状态；固定地址并不独自证明所有 GEMM 或完整训练轨迹逐 bit 相同。UniEP 的受测 forward/backward 形状提供了这种分离的实现证据，但调优需要摊销，放宽数值一致性的配置也有反收益。无法验证资源互锁、payload 可见性或归约顺序时，顺序 reference 仍是回退；若改用统计验收，则应明确这是另一份合同，而非宣称精确复现。这里处理的是一次 MoE 执行的 readiness 与数值次序，[Checkpoint](./35-checkpoint.md) 继续负责持久恢复，[Tensor Parallel](./37-tensor-parallel.md) 继续负责局部算子的分片与数学信息重建。

persistent worker 也不必永久绑定通信或计算角色：[KOSMOS 的受限分支](https://arxiv.org/html/2611.07477v1#S3)让 resident workgroup 按 consumer-ready 队列领取 mover 或 builder 工作，没有就绪工作时临时或永久切换角色，而不只静态划分计算单元。领取次序可以变化，数值 fold 与归约次序仍须固定，不能由原子队列接管浮点合同。队列、payload 可见性、occupancy、功率/链路与资源互锁继续付费，24-layer/9-MoE proxy 的端到端实测不等完整生产模型。就绪性、资源预算或净收益不合时，保静态分工与顺序 reference，不由动态换工签发跨节点完整训练保证。
<!-- source-family:SF-2026-ARXIV-2611-07477 -->

上述流程保持已经训练好的 token→expert 图；如果模型架构本身允许把投影后的 hidden 拆成各自拥有 router 与 expert 集合的独立 MoE heads，通信位置也可以改变：先按 head 把 subtoken 重分布到负责的 GPU，再在本地路由、执行并逆交换。在固定 head 数与 tensor shape 下，这条路径的通信量不随每个 head 的 Top-k 增长；它不是给任意现有 MoE 换一个 collective 的透明加速。设备数须不超过 head 数且能整除它，latent projection 与两次 All-to-All 仍付费，本地 expert 分配与计算也仍可能偏斜；这里的 O(1) 只相对于 k，不是总通信或计算常数，更不是无失衡保证。设备数超出 head 可独立切分的范围时，还可与 EP 组合；不能接受架构更改、shape 条件或网络成本时，标准 EP 及下文的 spill 分支继续成立。[受限机制与评价](https://arxiv.org/html/2602.04870v1)。<!-- source-family:SF-2026-ARXIV-2602-04870 -->

前面的独立-head 分支改变了架构；若必须保留已经训练好的 router 图，还能改变中间态的生命周期。All-to-All 保持 expert 放置与梯度 owner 清楚，却可能同时保留 Top-k 展开的 dispatch buffers 和 backward expert intermediates；checkpoint 丢弃 forward activations 也不消除这次执行峰值。另一条分支让 expert partition 或 token partition 沿 ring 逐 hop 相遇，只为当前匹配构造中间态；backward 在同一 hop 重构、计算梯度并及时释放，而非先恢复整层展开状态。搬 experts 时 tokens 留本地，权重与累积 weight gradients 环传并最终归回 authoritative owner；搬 tokens 时权重与 weight gradients 本地，tokens、metadata、输出及相关梯度回到 origin。计划按完整并行布局比较传输量，仍保留输入、累加器、current/prefetch buffers 和梯度完成责任，不改变 router 语义，也不把总内存变成与 Top-k 或 EP 无关的常数。<!-- source-family:SF-2026-ARXIV-2610-07333 -->

这种路径用多 hop、P2P 与局部重构换较小 MoE 执行峰值，重叠和 GroupedGEMM 还需计算、通信与临时空间预算。权重较宽、tokens 不足或互联不合适时，搬权重可能慢于成熟 All-to-All；[RelayMoE 的有限对照](https://arxiv.org/pdf/2610.07333v1)也有更大 microbatch 仍不更快的配置。省下内存可以选更大 batch、少重算或更长可运行序列，三者却争同一预算：最大可用 batch 不等于最高吞吐，运行长度不授有效 context，有限 loss 对照不授逐 bit 或任意长训练等价。应分别验执行峰值、dispatcher 时间、完整 step 与数值合同；收益不足或梯度归属无法确认时，All-to-All、checkpoint 与下文的热点 spill 继续成立。

若完整layer即使checkpoint仍因本次dispatch的展开中间态OOM，还可保持expert placement不变，把同一层的token分块，依次dispatch、expert计算和combine，再按原token identity拼接结果；backward只重建当前块的expert中间态。[受限chunked-dispatch分支](https://arxiv.org/html/2511.21431v1#S3)用离线profile和在线显存估计选择块数，减少的是activation峰值，不是参数/optimizer常驻量，也不是所有预算都能运行的预留证明。所有EP ranks须一致决定块数和collective顺序，并保router/容量策略、梯度归属及数值验收；更多块增加collective、重算与同步，小块也会降低GEMM利用率。所测BF16/32卡裁剪模型支持这一局部权衡，静态43GB状态未变，最大activation节省不能当总显存减半；估计失配、质量或完整step净收益不合时，保固定块数、原dispatcher与checkpoint，不由可装下较大microbatch签发训练等价或更高吞吐。<!-- source-family:SF-2025-ARXIV-2511-21431 -->

不改变 router 的语义选择，也不必在每个微批搬动 expert 权重：已有副本提供多个执行位置时，可以先按当前 expert 总 token 数，为每个副本分配负载，再把具体 token 路由到这些配额。一个连续模型以每个 expert 的副本负载之和等于其总需求、负载非负为约束，最小化最忙 GPU 的总负载；随后先满足本地 token 与本地副本的交集，再为剩余 token 分配远端位置。这把“副本放在哪里”与“本轮各副本做多少工作”拆成两个时间尺度，已有的静态 EP、动态 spill 和低频 placement 调整仍可共存。

连续最优不是可直接执行的整数 token 计划，更不是最短 step time：均分三个 token 到两个副本即可产生 1.5 的连续目标，整数配额、完整 token identity 与梯度合并仍须由实现验证。所有 rank 使用同一计数及确定性算法才能得到相同计划；计数 collective、CPU 求解、路由、较大的 dispatch group 和副本同步都付费。[MicroMoE 首版的受限对照](https://arxiv.org/html/2511.16947v1#S5)只在节点内 EP、跨节点 PP 的 BF16/H100 条件下支持这条分支，移植基线和额外调度时间不能抹掉；极端偏斜仍需改变副本布局，调整时须暂停训练以迁移参数和optimizer状态。整数执行、同步或净收益不合时，保留静态 EP、较低频规划或已经验证的 spill，不由均衡目标批准无开销、全拓扑最优或完整训练逐 bit 等价。

<!-- source-family:SF-2025-ARXIV-2511-16947 -->

异构卡不只可以按整层分工。如果旧卡跑 experts 仍合算、但跑 attention 的相对代价更高，可把同一 MoE 层的两类算子先放进不同设备组，用独立微批重叠就绪的 attention、expert 和 dispatch/combine；同一微批仍要等上一层 expert 输出。分组后若快卡在短序列持续等 experts，不必每层都搬一个：先汇总数层的空闲预算，再只在选定层静态放回整数块 experts。[作者这一步的放置方案](https://arxiv.org/html/2504.03871v1#S4.SS2)假定一组卡数能整除另一组，且有足够微批掩盖通信；目标是避免把等待转给另一组，不是按 token 热点动态 spill。[HeterMoE 的受限对照](https://arxiv.org/html/2504.03871v1#S6)中，短序列朴素拆分可比原 EP 慢，弱链路的通信也可能盖过重叠；模拟更快链路不替真实互联。前向画像不能推出任意反向布局最优，画像、微批驻留、权重放置、双向通信和完整训练步/梯度验收都要计入。若空闲不足、内存或链路不合，保留固定 EP 或粗粒度异构 PP，不由单卡利用率推通用吞吐或收敛。<!-- source-family:SF-2025-ARXIV-2504-03871 -->

### Expert Parallel 从静态放置到动态 Token + Weight Spill

静态 EP 把每个 expert 固定在 owner GPU，token 经过 All-to-All 到达 expert。这在 router load 近似均衡时
最省控制状态：weights 不必每 batch 移动，backward ownership 也清楚。Domain specialization 让热点 expert
长期或逐 batch 偏斜后，barrier 由最重 GPU 决定，甚至会触发 temporary activation OOM；简单 capacity
drop 会改变模型计算，永久 replication 则要求可预测热点和额外显存。

一个保持 token-expert 语义的中间分支，是先执行 standard EP fast path，只有 imbalance 足够大且传输成本
可回收时才动态 spill：

```text
collect per-expert token load
→ keep native capacity on owner
→ assign overflow to least-loaded GPU
→ transfer required expert weights and tokens
→ execute remote expert
→ return activations; backward returns spilled-weight gradients to native owner
```

Router 仍拥有 token→expert 语义，planner 只改变 execution placement；native owner 保持 authoritative weight
与 optimizer state。收益来自削平 barrier/OOM，而非减少数学 FLOPs；新增成本包括 global load collection、
per-batch planning、weight P2P、temporary memory、gradient merge、topology sensitivity 和 failure recovery。
负载平衡或互联较慢时静态 EP 仍更好；热点稳定且显存充足时 replication 可摊平 weight movement。单机
H200 实验不能证明多机弱互联仍有净收益，因此平台必须用真实 router trace、forward/backward 和恢复路径
共同验证。

临时替别人算一批，与将 expert 的持久放置迁到另一张卡，是两个不同的变更。后一种即使搬对了参数、AdamW moments 和 step counter，也可能改变全局梯度裁剪：浮点归约先按本地 launch 和 scratch slot 累加，再跨 rank 合并；改了 expert 所在 rank，就可能改范数的舍入及所有梯度共用的裁剪系数。

[保留原裁剪次序的受限实现](https://arxiv.org/html/2612.01222v1#S3)让新位置按原 kernel 的逻辑分块产生平方和部分量，把它们送回原 rank 及原 launch/slot，重建原来的局部累加和全局归约。还须保留梯度写入及缩放的先后、原 rank group、同槽几何和优化器是否跳步等决策；仅保梯度的数学式或最后范数的近似值不能替代逐步验核。状态迁移、部分量通信、临时空间与恢复成本都影响能否摊销；论文在有限布置中检查迁移前后逻辑梯度、范数和优化器状态，并未认证任意 shard、集群拓扑或内核。数值合同无法重现、热点驻留太短或等价验证不过时，保留静态位置或把临时计算结果还给原 owner。<!-- source-family:SF-2026-ARXIV-2612-01222 -->

临时 spill 只能缓解本轮的热点；若某个 expert 的唯一状态随节点故障消失，其他 GPU 足够空闲也不能接着训练。更在意继续训练时，可把有限显存分成 expert 参数与 optimizer 状态的副本槽位：先按路由负载和最少副本数决定每个 expert 的复制数，再安排放置，使可能发生的节点故障之后仍有机会覆盖全部逻辑 expert。还有完整状态时，可以在幸存设备上重建通信组和执行计划，不必凑齐原先固定大小的 EP 组；热 expert 得到更多槽位虽可减轻负载偏斜，也会挤占其他 expert 的冗余。[Lazarus 首版 §§4–6](https://arxiv.org/html/2407.04656v1#S4) 的 10 GPU 逻辑节点实验显示通信超时和重配也是主要恢复成本，不能外推为物理故障域保证或固定恢复时限。副本存活不是同一训练 step 的一致性证明；任一必要状态缺失或无法验证一致恢复边界时，仍应回退到[已提交的持久 checkpoint](./35-checkpoint.md)。<!-- source-family:SF-2024-ARXIV-2407-04656 -->

保持同一router图时，spill还能先按硬件资源拆成两阶段：标准EP完成跨域dispatch，机内把少量expert标为本轮可迁移，在固定expert计算期间由CPU按当前计数生成whole-expert搬运计划，再由NVLink Copy Engine复制相应权重和tokens。这样不必把GroupedGEMM切成很小的每expert流水，临时执行位置改变而logical expert不变；仍须以native weight/optimizer为权威，并把远端梯度合回原owner，该协议需另验，不能从搬运图推定已实现。静态expert的计算时间同时成为隐藏planning与复制的窗口。

这份窗口不是免费资源：Copy Engine不占SM仍可能争用NVLink/HBM，whole-expert粒度在低EP或小热点时不够细，额外weight buffer也占显存。[FEPLB的H100/截层GLM5对照](https://arxiv.org/html/2604.19654v1#S2)有低EP backward反退，仅报告所测per-layer/straggler而非全训练收敛；约50us CPU与576MiB示例buffer须进成本账。复制无法被static compute隐藏、拓扑/梯度owner不兼容或净step收益不成立时，保留静态EP、原spill/replication或较低频规划，不由SM-free批准完全无竞争或全程等价。<!-- source-family:SF-2026-ARXIV-2604-19654 -->

执行位置也可由本轮临时物化决定，持久分片不必随每个 batch 搬迁。[Hecate 首版 §3–4](https://arxiv.org/html/2502.02581v1#S3) 把每个专家的权重与优化器状态放在唯一 home shard；根据前几轮负载估计，本轮先用 `SparseAllGather` 只在需要的设备上物化部分副本。前向用后释放，反向需要时重取，`SparseReduceScatter` 将所有副本梯度归约回 home，由它更新参数和优化器。这与见到溢出后才搬运不同：用持久位置和短寿命工作副本解耦，换取可与 Attention 重叠的提前通信，但负载预测、两次物化和归约仍付费。当前路由的二次调整只有在所省等待超过新增通信时才值得；低偏斜、互联较慢或重取无法隐藏时，保留静态 EP 或只在极端热点发生时 spill。<!-- source-family:SF-2025-ARXIV-2502-02581 -->

Reactive spill 等到 overflow 已经出现才搬运 token 或 weight；当下一批 router outputs 在 expert compute 前已经
可见时，另一条分支可以提前规划少量 redundant experts，把热点权重预取到临时副本，并把不规则接收压力规整为
固定的 `S × K` receive buffer。Zero-copy permute/unpermute 负责把 token 直接写入最终 expert-grouped 位置；副本
只拥有本轮 compute，authoritative weight、optimizer state 与 backward gradient commit 仍回到 home rank：

```text
current router outputs + topology + replica budget
→ select hot experts and prefetch weights
→ fixed-shape receive + zero-copy permutation
→ execute native and redundant experts
→ reduce gradients to authoritative home experts
```

这不是 static replication 的替代通则，而是与 reactive spill 并列的 operating point：它用更可预测的 receive shape
和较低热点等待换 weight-prefetch bandwidth、临时显存、planner/control state、replica lifecycle 与额外 gradient
reduction。若 skew 超出预算、路由在 prefetch 后变化、拓扑传输慢于计算，或副本版本无法与 home owner 对齐，必须
回退 static EP 或上面的 reactive spill。当前官方 artifact 只给出作者 H20、EP=8 与 router-imbalance sweep；model、
precision、multi-node fabric、batch/concurrency、SLO 和独立复现并未完整披露，因此这里只采用控制流、状态所有权和
回退边界，不外推吞吐数字。

<!-- source-family:SF-2026-MOONSHOT-MOONEP-26-09 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-35481:start -->
当前 routing 已可见，并不意味着逐微批 planner 应继续由 host 统一生成再广播。所有 rank 先共同取得同一 token–expert 计数矩阵，再用相同确定性候选次序在 GPU 独立生成 placement 与 routing，可以把计划一致性与 host 控制往返分开；输入矩阵的 collective 并未消失。多节点还要先判断跨 domain 副本是否值得搬：在暴露通信成本模型下，只有所省 token traffic 大于参数迁移成本才加远端副本，再在高速 domain 内细化 straggler 负载。改变的是每个逻辑 top-k assignment 的执行位置，不是 router 决定；authoritative weight、optimizer 和梯度提交仍归 home rank。

这条分支以 device planner、临时 slot、weight/gradient 搬运和多 stream 协调换更细粒度适应；确定性 plan 不等于整次训练逐 bit 相同，也不授故障原子性或全局最优。跨域收益门依赖拓扑单价与传输可隐藏的假设，slot、SM/HBM 压力也可能吃掉收益。[TopoEP v1 §4–6](https://arxiv.org/html/2609.35481v1) 的有限 H800 集群、截层模型中，均匀路由反而较静态路径更慢；短 loss 对照不证明长期能力全保。路由近均匀、网络慢或额外副本不划算时，静态 EP、reactive spill 和既有较低频规划仍应共存。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-35481:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-36959:start -->
热点副本缓解的是逐expert负载，跨节点通信却还取决于同一token的多个expert是否能共用一次传输。若频繁共同激活的experts分散在不同节点，即使各GPU负载均衡，token仍需复制到多个远端。另一个不改router top-k的放置分支以历史co-activation和workload统计周期更新全局副本布局，在每步只调整节点内placement；当前token再先选择能覆盖其experts的较少remote nodes，随后在节点内分配任务。优化对象于是从独立expert负载扩为destination-node union与副本容量的联合约束，weight、optimizer和梯度提交仍服从原有owner合同。

合置也会集中工作，历史pair统计不等于当前batch的最优通信计划；副本采样只提供期望均衡，不能逐token保证负载上界。全球更新须暂停并搬权重，副本增加还抬高gradient synchronization成本，枚举节点cover的代价随EP节点数增长。[Cobalt v1 §3–4](https://arxiv.org/html/2609.36959v1)的截层模型、有限B200规模计时包含layout调整，但其token traffic指标排除了FSDP及layout-update流量，不能解释为全部网络流量近乎消失。Co-activation弱、统计漂移快或迁移不划算时，静态EP、逐expert平衡和reactive spill仍是合理基线。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-36959:end -->

合置 experts 仍不决定哪个 rank 持有 token：在 TP 与 EP 为同一组 GPU、且启用 sequence parallel 的受限布局中，可以用先前层的 route affinity 提议下一 MoE 层的 token owner，按每 rank 固定 token 配额分配，再把 token 与 residual 的置换融入 attention 后已有的 reduce-scatter；后续 all-gather 恢复 canonical 顺序。预测只改变执行位置，当前 router 决定仍须完整 dispatch，不因预测而跳过 expert；checkpoint 权重也仍按 global expert identity 对应。[Expert Coupling 的训练对照](https://arxiv.org/html/2610.09372v1)提供此分支，但少发总 bytes 可能把流量集中到最忙链路，shuffle 也不保证比仅合置更快。Trace 拟合、等量 expert 分区、权重布局、quota planner、双置换与等待均计费；无新增 collective 不等零开销，短 checkpoint 计时不证明长期能力或任意并行布局等价。Affinity 漂移、组不一致、canonical/residual/梯度身份无法验收或净收益不足时，恢复规范 sequence shard、静态 EP 与已验证的 dispatcher，不以locality替完整step验收。<!-- source-family:SF-2026-ARXIV-2610-09372 -->

跨站点带宽远低于机内互联时，让每个 site 保存完整 MoE replica 会把 expert weights 与 optimizer state 的同步变成主成本。一个 federation 分支按 site 分区 expert layers，只复制热点或关键 experts；本地样本遇到 non-resident expert 时可以显式 skip、延后或远端执行，再以较低频率同步。它减少跨站 bytes，却会改变本地 token 所见的 expert support，并引入 routing drift、部分副本新鲜度和 WAN failure；这些状态必须绑定 model round，不能把 skip 后的 update 当作普通全副本训练。

当 expert support 变化影响 objective、远端失败无法恢复或站点间数据差异过大时，应回退同构 island、完整 replica 或集中训练。现有小规模实测与大模型 cost projection 只证明该分区机制在作者假设下可行，不证明 100B 级跨站训练结果已经实测。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-19025 -->

同步训练最容易保持单机语义，但在 MoE reinforcement learning 中，rollout 已经暴露下一批 token 的 expert routing。若仍等训练 forward 才发现热点，placement 只能被动承受 all-to-all imbalance。一个增量分支把已知 routing replay 当作下一批的 placement input：跨 batch 重排负责把样本移向更合适的 expert layout，批内 replication 负责吸收仍然存在的热点。调度器获得了未来负载提示，却必须把 policy/model revision、replay batch identity 与 placement epoch 绑定；routing 漂移或复制成本超过通信节省时，回退静态 EP placement。[受限证据：arXiv:2605.08639v1]

<!-- source-family:SF-2026-ARXIV-2605-08639 -->

### Expert Placement 与 Sample Packing 可以共享 Rollout Routing State

RL rollout 已经产生 token-to-expert 路由；若训练系统仍分别优化样本 packing 与 expert placement，可能同时放大 attention padding 和 all-to-all。联合 planner 可以在 sealed planning window 内重放路由并共同选择两者，但 forward/backward 必须保持 logical routing、placement revision 和 sample assignment 一致。收益来自复用真实状态，代价是更强的 step sealing、元数据和 planner 开销。
<!-- source-family: arxiv:2608.12146v1; semantic-body-binding: joint-expert-placement-sample-packing -->

### Owner-oriented Collective：通信算法也可以随参数所有权重写

前面的 EP 分支改变执行位置，但一直保留 authoritative parameter/optimizer owner。这个 owner 不只是恢复元数据，也决定梯度最终需要送到哪里；因而布局优化还可以继续深入更新协议本身。

标准 reduce-scatter/all-gather 先保持规则分片和 collective 对称性，最利于通用实现与故障推理。超大 MoE 或
不规则参数布局下，若 optimizer state 已有明确 owner，仍按逻辑 tensor 均匀切分可能产生多余中转和拓扑错配。
一个实验性分支让 owner 直接定义 reduction destination，并由 runtime 根据 shard、node 与 link hierarchy 生成
通信计划：

```text
parameter / optimizer ownership map
→ bucket gradients by destination owner
→ topology-aware reduce-scatter schedule
→ owner commits optimizer update
→ checkpoint records ownership and communication-plan version
```

它获得减少中转和更贴合实际拓扑的机会，也把 collective symmetry 换成 ownership metadata、plan construction、
uneven bucket、failure recovery 与 reshard migration。规则 DP 在模型较小、拓扑均匀或 portability 优先时仍是
更稳健基线。单个技术报告的集群结果只能说明该布局在其模型、fabric 和 workload 下可行，不能推出 owner-
oriented collective 普遍优于标准库实现。

### 从 Dense Collective 到 Optimizer-aware Sparse Support

Dense gradient synchronization 把每个参数位置都纳入 collective，语义最直接，也能复用成熟的连续 buffer 与
collective kernel。低比特量化减少每个位置的 bytes，但通信量仍与参数数量同阶；直接对 raw gradient 做 top-k
则会引入 biased update、不同 rank 的 support 不一致，以及 error-feedback 长期滞留。它们分别在网络尚可、
optimizer 对压缩敏感或 sparse index 开销较高时仍然合理。

若一阶动量中幅值大的位置在相邻步足够稳定，可以让各 owner 只选自己负责的坐标，再把选中的位置同步给全组。关键是分清两代掩码。[SCAPE v1 算法 1、图 7](https://arxiv.org/html/2607.01678v1) 在第 `t` 步使用上一步已经约定的 `M_(t−1)`；当前梯度、旧动量和本地残差构成一份临时一阶量，用它选出的 `M_t` 要到下一步才生效。只要使用前已就绪，传播新掩码就有机会与计算重叠。

```text
step t: form local tentative first moment including residual
→ use M_(t−1) to reduce admitted values; keep unsent entries as residual
→ update synchronized optimizer state on the agreed support
mask refresh: owner-local top-k of step-t tentative magnitudes
→ asynchronous all-gather of M_t; overlap with independent computation
→ wait for the common M_t before using it at step t+1
```

算法 1 首步用全选掩码。此后若旧掩码只选第一列，第二列本步突然出现大值，各卡仍要按约定把它留在残差里；若只按槽位归约而某张卡自行改传第二列，同一槽位就会把两种坐标加在一起。共享掩码解决的是位置对齐，不保证选中本步最重要的值。

上图只展开算法 1 的掩码依赖。分片优化器另有一层通信：算法 2 在反向后列出梯度的 ReduceScatter，再对所选的一阶量做 AllReduce；重建前向权重时，只 AllGather 选中位置，其他位置因该步方向项为零，可在本地按权重衰减恢复。不能把所有通信都按同一稀疏率打折，也不能在掩码所依赖的统计量就绪前启动它的交换。

这里的一步延迟不是无条件正确的近似。Runtime 必须把 optimizer family/revision、sparsity、mask generation、
refresh epoch、residual/error buffer、index encoding 和 dense fallback 一起绑定到训练状态。Mask drift 会漏掉新出现
的重要坐标；高 sparsity 会让残差陈旧；indices、packing、sparse kernels 与额外 all-gather 可能吞掉 byte savings。
若 error buffer offload 依赖高带宽 CPU-GPU link，在 PCIe 集群上还会形成新的 critical path。

SCAPE 的作者实验只在 AdamS、GPT-345M/Llama-500M 的 32 张 GH200 完整预训练，以及 Llama-500M/Llama-1.8B
覆盖 4～64 张 GH200 的 per-step profiling / strong-scaling study 中支持高稀疏通信的收敛与时间结果；具体稀疏率与加速数字不作为本章通用性能结论。它不证明相同 mask 稳定性适用于 AdamW、MoE、不同模型
尺度或不同互联。因此长期结论不是“梯度可以固定在某个极高稀疏率”，而是：**通信压缩若改变 optimizer 的有效更新，
support identity 与 optimizer state 必须共同成为 correctness contract，并由 loss、下游能力与系统时间联合验收。**

支集也可以由节点共识变量的结构约束先产生，而不等全局同步后才剪枝：各节点先完成本地更新与节点级投影，leaders 协调活跃组的并集，按共同索引把值打包成连续 dense buffer，再做较小的跨节点 collective，随后回填并向节点内广播。[PruneX 的受限分支](https://arxiv.org/html/2512.14628v1#S3)把稀疏发生的位置移到慢链路之前，代价是改变优化协议、增加节点/全局共识与 dual 状态，而不是原 DDP 的无损传输替换。并集可比各节点的局部支集更稠密，必须按真实共同 buffer 计字节；多个结构投影依次执行也一般不交换，不能由各单约束合法继承交集精确投影或通用非凸收敛。其 ResNet/CIFAR-10 多 GPU 对照不证明 LLM 加速，剪枝仍有质量损失，去层级且去缩形状的消融不隔离单一收益。共同支集/排列、投影顺序、共识/dual 与 local-step 身份须一起保存，所有本地训练、mask 协商、packing/复制、同步回填及达标质量回归都计费；并集膨胀、质量或总费用失配时，保较低剪枝、较短本地周期或 dense 同步，不由少传参数批准原优化轨迹与净加速。

不愿依赖上一轮mask稳定性时，还可以在同一步先协商当前更新的支集：各rank用同一随机矩阵投影局部梯度，先归约线性sketch，再按这份共同结果的row能量选出相同支集，最后归约这些位置的真实值。这样局部大项在全局相消后不必仍占传输预算，共同seed、reshape/row布局、选择次序与packed值一起定义collective输入；index-free只表示不需逐rank发送不同支集，不表示无需localindices、mask或两次同步。它以当前sketch测量换取对旧mask时间稳定性的较少依赖。

[共享sketch的受限提案](https://arxiv.org/html/2510.26709v1#S4)给出这条两次归约接口，但无偏row能量不保证选中真实top-K；共享投影令不同行的测量相关，其所宣K/m期望收缩界存在合法重复row反例，因此不能由该界继承完整优化收敛或linear-speedup。较弱压缩资格、残差/momentum和实际质量仍须独立核验。投影、seed协商、排序/packing、两次collective、残差驻留与达到目标质量的全部训练均计费；关闭NVLink的有限单机计时不代真实多机或全程净速。支集一致性、压缩误差或净质量费用不合时，保共享随机支集、更高保留率与dense collective，不由少传标量或局部短step批准原SGD等价、普遍最优或生产扩展。<!-- source-family:SF-2025-ARXIV-2510-26709 -->

共享低秩 basis 的梯度压缩还带来另一种延迟：server 必须先收到一批当前 updates，才能从它们估计共同子空间并发给 clients，供后续轮投影。因而“不同 clients 的 updates 在这一轮相关”不够；下一轮仍需足够的时间稳定性，且 reshape、中心、basis revision 与刷新轮次必须一致。完整 update 刷新、basis/均值下行、历史与残差维护都是通信合同的一部分，不能只按每个 client 送出的短系数计算节约。<!-- source-family:SF-2026-ARXIV-2604-14751 -->

[联邦更新相关性的有限对照](https://arxiv.org/html/2604.14751v1)显示，不同层的 reshape 没有统一最优选择，更多 local steps 也会削弱某些模型的时间相关；更短的单轮表示可能因收敛更慢而增加总传输量。LeNet/ResNet 与小线性模型的元素数统计，不是带真实链路、拓扑和端到端训练的速度保证，某些 PCA 构造本身也不实用。应共同结算达到目标质量的轮次、所有上下行、basis 计算与临界路径；子空间漂移、维度或净费用失配时，保留 dense updates、已验证的固定压缩/残差方案或更频繁但明确付费的刷新，不由空间相关自签下一轮无损。

联邦训练若还用control variate校正client drift，低维通信不应同时删掉完整校正状态。[一条受限随机子空间分支](https://arxiv.org/html/2604.25467v1)让各client共享同轮正交投影，只交换短坐标，却在CPU保留model与control的正交残差；换基时先从完整状态重新投影，再只更新当前子空间，未覆盖分量继续保留。这与反复旋转仅剩的低维control不同，也不意味着local gradient只需在低维计算：该方法仍重建ambient model并计算完整梯度。它支付CPU状态、投影/回填、跨设备访问与质量回归，理论步长和误差又依赖r/d；CIFAR-100对照仍弱于full SCAFFOLD，且非严格同compute，不能叫无损或把所有差额归于残差。应共同保存projector seed/revision、完整control与model残差及round身份，比较达到目标质量的总通信和时间；状态无法对齐、投影太窄或净收益不足时，保留full correction、dense updates或已有验证的压缩方案。<!-- source-family:SF-2026-ARXIV-2604-25467 -->

投影也可以直接改变client允许学习的更新方向，而不只压缩上传坐标：同一round冻结一份global参数作为共同参考，让每个client的增量落在指定线性约束域，才能再讨论加权聚合是否保留该域。[受限双约束分支](https://arxiv.org/html/2606.14416v1#S3)同时提出gradient中心化和相对global方向正交，但先中心化再单方向投影一般会重新破坏零和，不能把两个算子各自成立当成其串联已进入交集；梯度分量和为零也不等统计无偏或任意初值权重已中心化。还须检查momentum、weight decay与最终实际更新，不能只检查中间gradient。共同参考及真正成立的affine约束可被同轮凸聚合继承，换round、换参考或后处理后要重新验；大权重与低曲率仍只是feature强度的代理，不认证全局泛化区。中心/投影、优化器状态、全部local work和达标轮次都计费；约束、proxy或真实质量失配时，保留普通FedAvg、完整校正与已验证的局部更新，不由较高分类分数批准双约束、无偏或无额外执行成本。
<!-- source-family:SF-2026-ARXIV-2606-14416 -->

### 矩阵耦合 Optimizer 必须把更新本身变成 Distributed Operation

以 element-wise optimizer state 做 ZeRO/FSDP 式分片，在更新可按参数局部计算时是合理的。矩阵级 Newton–Schulz optimizer update 却耦合整块矩阵，局部 post-processing 会让相同 checkpoint 在不同 layout 下产生不同语义。

看迭代中形如 `X(XᵀX)` 的一项。把列向量 `X=(1,2)ᵀ` 按行切到两卡，共同的 `XᵀX` 是 `1²+2²=5`，所以两卡应分别得到 5 和 10。各卡只拿本地行算，得到的却是 1 和 8。关键依赖是**另一张卡对同一个内积的贡献**，未必需要收齐整块参数：在这个布局里也可以先将各卡的局部 Gram 矩阵求和，再在本地乘回。换成列切时要重查跨列内积，不能照抄行切的归约。

训练状态因此必须增加 matrix layout、collective algorithm、worker group 与 optimizer-step identity，把更新本身作为分布式矩阵操作并与 checkpoint 原子提交。论文在 embodied foundation model 与 LLM 训练中报告加速且性能接近 AdamW，但没有证明任意拓扑、矩阵形状或长程收敛与集中式实现等价。collective 中断、layout 漂移或数值分歧时应恢复最近一致 checkpoint，并退回已验证的 AdamW/旧 optimizer 路径；局部优化器与矩阵耦合优化器按更新结构共存。

## 更新提交：正确结果、完整状态与可重放执行

通信完成只证明某一协议阶段结束，不证明本轮计算、梯度与 optimizer 都正确。前面的 owner-aware 执行还需要一条验收链：算子产生正确贡献，所有需要的贡献完整接纳，更新状态共同提交，随后才允许 checkpoint 或下一轮消费。检测、重放和融合更新分别守住这条链的不同边界。

### Silent Corruption 需要按 Forward、Backward 与 Update 分开防护

Crash、NaN 或 collective timeout 容易被 runtime 观察；偶发 bit flip 或错误算术却可能产生有限数值，并沿残差、
attention、gradient reduction 和 optimizer state 静默传播。只在 checkpoint 写入时做 checksum 能保护持久对象，
但无法证明刚刚提交的 optimizer step 来自正确计算；对每个 tensor 做冗余计算又会把训练成本推高到不可接受。

防护应匹配错误进入的位置：forward 中对少量高放大路径做重算或一致性 guard；residual/activation 检查负责阻断
异常增益；backward 中用 exponent/finite-range 与梯度统计识别会被 collective 扩散的异常；optimizer commit 前再以
step identity、replica agreement 和 bounded retry 决定接纳、重算 microbatch 或回滚 checkpoint。不同 detector 只拥有
告警或拒绝提案，optimizer/step coordinator 才拥有全局更新提交权。

这种分层以额外 recompute、metadata、false positive 和 replay 成本换 silent failure 的可定位性。阈值随模型、精度、
loss scaling 与训练阶段漂移，过度保护会比偶发错误更昂贵；短作业、可靠硬件或可接受重跑时，checkpoint + ordinary
finite checks 仍是合理基线。TrainSDC 的注入实验覆盖披露的 0.6B/1B 模型、稀疏/稠密错误与给定训练栈，支持
forward/backward failure mechanism 不同及其有限开销防护，不提供生产硬件自然故障率，也不证明检测完备。

<!-- source-family:SF-2026-ARXIV-2608-30769 -->

同样的分层判断也适用于软件语义错误，而不只硬件bit flip。Loss能够下降，只说明当前实现沿某条可优化路径运行；它不能证明加载的是正确checkpoint、resume保住了状态，或Attention/路由等算子实现了原模型。可分别以官方资产或保存状态核生命周期不变量，以独立数值reference核关键算子，再观察训练recipe的收敛与能力，不能让后一层代签前两层。[一项受限训练栈审计](https://arxiv.org/html/2611.13393v1#S4)确实发现能通过convergence的静默故障，但少数层/一步匹配不证明长期全图正确，共用reference也会共漏。缺可信reference、检查未完成时应记未判，而不是pass；规则与参考实现还须绑定版本。独立重算、噪声阈值校准、故障注入、长程回归和人工诊断都有费用，常规训练仍可保分层抽检与成熟基线，不把有限故障发现率变成检测完备或自动修复保证。

<!-- source-family:SF-2026-ARXIV-2611-13393 -->

### Exact Training Replay 需要冻结 Operation Schedule

参数、optimizer state 与随机种子不足以重放一次分布式训练：kernel reduction order、sample/batch order、collective operation order 和 rank assignment 都会改变数值轨迹。可审计路径应冻结这些 schedule identity，并允许从任意 step checkpoint 重放局部区间；collective auditor 的 coverage 与样本分配也必须随 artifact 保存。<!-- source-family:SF-2026-ARXIV-2609-17380 -->

固定顺序、密集 checkpoint 和 audit artifact 会降低吞吐、增加存储且限制硬件 portability。生产训练可以保留非 deterministic 高吞吐路径，但必须把 statistical reproducibility 与 exact replay 分开声明；作者 1B-scale artifact 只证明可行性。

固定operation顺序还不足以保证跨实现得到同一bits：每个基本运算的舍入、允许的中间精度，以及复合算子怎样展开成原语图，也必须相同。一个受限路径先要求基本运算正确舍入，再分别固定顺序求和或pairwise tree，并为不同复合图保留不同API；这样绑定的是算术语义与执行schedule两层，不是任意归约顺序都得到精确和。[RepDL的FP32设计](https://arxiv.org/html/2510.09180v1)禁unsafe重排但仍启用FMA contraction，因此不能把规则简化为禁止所有融合，也不能静默混用乘加与两次舍入。默认顺序求和可利用多个独立输出并行，独立任务少时仍会损吞吐；原文没有完整跨硬件性能矩阵，低精度/TensorCore也未获同一保证，不能由设计说明批准通用轻微开销。原语实现、图/API、dtype、舍入/编译规则、RNG与分布式顺序须随artifact共同冻结，替换原语、固定归约、测试/重放与维护都计费；覆盖或预算不足时保留成熟高吞吐路径与声明范围内的统计复现，需要exact replay的局部则另用已验算术/图，而不把固定seed、某个deterministic开关或局部bitwise一致当整次训练可移植证书。
<!-- source-family:SF-2025-ARXIV-2510-09180 -->

### Generated Training Engine 必须沿 Evidence Ladder 晋级

面向场景自动生成 kernel/execution plan 可以超越通用框架，却不能让优化 Agent 同时充当 correctness oracle。Admission 先以冻结 golden reference 与 harness 建立 bit-for-bit anchor，再按预声明 gate 单调放宽到 trajectory parity、最终 downstream parity；每次放宽都保存失败探索、编译器、硬件与数据顺序，不能让失败方案污染下一 baseline。<!-- source-family:SF-2026-ARXIV-2609-13645 -->

Harness 与长程重跑成本高，training-quality parity 也不等于数值等价。作者七个 H100/Ascend 设置和三个 engine 只证明受限可行性；reference 不可信、轨迹无法比较或硬件漂移时，应回退成熟通用框架与更严格 gate。

### 从 Layer Collective 到 Minibatch Commit

Collective barrier 让所有 ranks 对每层状态达成共同进度，最适合负载均匀、通信库优化成熟和恢复语义优先的
训练。变长 SFT/RL 中，各设备计算时间明显不同时，每层 barrier 会反复放大 straggler。一条中间路线保留
同步 optimizer step，却把参数/梯度交换改成按需 point-to-point：

```text
authoritative parameter / optimizer shards
→ worker fetches next parameters when ready
→ worker pushes gradient contribution
→ owner accumulates by minibatch identity
→ minibatch commit gates optimizer update
```

这不是 async SGD，也不是回到 central Parameter Server：ownership 仍分散，算法同步点只是从 layer 推迟到
minibatch。它获得独立 microbatch progress，却放弃 NCCL collective 的层级带宽优化，新增 gradient
dedup、late/missing worker、minibatch commit、daemon recovery 与 backpressure。短序列、负载均衡或跨节点
P2P 较慢时 FSDP collective 仍更好；故障/elasticity 未定义时也不能把吞吐重叠视为正确恢复。

### Gradient 不必在 Backward 与 Optimizer 之间完整物化

传统 reverse-mode 先把每层 weight gradient 写入全局内存，再由 optimizer 读回。这个两阶段边界让职责与调试都很清楚，却使大量梯度在反向与更新之间同时存活。能不能算完一小块就更新？要先问**旧权重还有谁要读，这一块梯度还有谁要加**。

以 `Y=XW` 为例，记输出梯度为 `G`。先用旧权重算 `dX=GWᵀ`，再沿 token 维累加出 `dW=XᵀG` 的一个小块。若这个块的贡献齐全，且更新只依赖对应坐标及其状态，便可直接在寄存器里消费它，不必写出整层梯度。[FORGE v1 §2、§4 与附录 A](https://arxiv.org/html/2606.22932v1#S4) 的 Megatron 路径用于满足这个条件的行切、列切线性层；若序列也切分，须在形成权重梯度时具备完整的 token 贡献。共享的输出头、嵌入、归一化、偏置和 MoE 专家线性层等仍走常规更新。

反过来，两卡各持同一权重、各看一部分样本时，第一坐标的局部均梯度仍是 2 与 4。按 `1/4、3/4` 合成后再平方得到 `3.5²=12.25`，先平方再合成却是 `1+12=13`。AdamW 的二阶矩会记下差异，事后合并参数补不回来。因此 DP 或 CP 还欠跨卡求和时不能照搬这种就地更新。微批累积、全局裁剪、溢出检查或旧权重还有其他读者时，也要等齐依赖；融合内核不能替整步提交，局部写回后若发生故障，应按第 35 章恢复共同版本。还要按这一版本核对分片布局、梯度累积游标和溢出、裁剪决定，不能只用刚写完的参数块。

省下的显存也要拆账。论文图 10 的 Llama 风格 8B、4 张 A100-40GB、TP=4、序列长 1024、无梯度累积配置下，fused CUDA AdamW 只装下微批 1，FORGE 装下 4。受管参数从 18 降到 6 字节，其中省掉 FP32 梯度和主权重各 4 字节，两份矩改用 BF16 再省 4 字节；不能把全部节省归给融合，更不能推得四倍速度。附录 D 的 1.3B、微批 4、长度 1024、TP=8 对照甚至更慢。逐块更新增加内核、调试和舍入顺序约束；需要检查完整梯度、优化器不兼容、数值回归或恢复不通过时，保留两阶段路径。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-22932 -->

不必把这条路径做成 on-register 融合：对 AdamW 这类逐元素、独立参数更新，也可在每层 batched expert tensor 梯度完成后由 hook 更新并释放，把专家梯度驻留从全层求和压到最大一层；hook 粒度是执行条件，同一 MoE 每层两份 tensor 给出 $2L$ 次回调，逐 expert 切片却为 $2EL$ 次，省同样内存也可能更慢。代价不是免费保持原算法：专家不能再参与需要全部梯度的 global-norm clipping；每 microbatch 触发 hook 还会把一次累积更新变成多次参数与 Adam 状态更新。单 microbatch、不裁 expert 梯度时的等价，不可外推为原全参裁剪或 gradient accumulation 等价。[受限单 GPU 对照](https://arxiv.org/html/2611.03577v1#S4)中，相同更新规则下一个模型几乎不加速，activation 主峰时内存收益消失；allreduce 后更新尚未实现。回调、optimizer kernel、完整质量回归与恢复费均计入；需要全局裁剪、累积或分布式同步时，保留 materialized 梯度与 step 末更新，不由小 batch 省显存批准普遍提速。<!-- source-family:SF-2026-ARXIV-2611-03577 -->

若只缺更新前的全局检查，可以重算梯度，而不必让全量梯度同时驻留。[LOMO v1 §§3.3.1–3.3.2](https://arxiv.org/pdf/2306.09782v1)先做一趟只检查、不更新的反传，逐份累计全局范数所需统计量并检测 FP16 溢出；溢出就跳过整步，否则按已确定的裁剪系数再反传，逐份更新并释放梯度。代价是一趟额外反传及相应的激活保留或重算，并不省去必要归约，也未证明跨微批累积或分布式更新等价；无法保持同一步的梯度语义或净成本不合时，保留步末更新。<!-- source-family:SF-2023-ARXIV-2306-09782 -->

### Optimizer State 的压缩必须验收更新误差

分布式训练中的 optimizer state 往往比参数本身占用更多内存；低比特或非均匀表示可以降低驻留与通信压力，但压缩率不是正确性合同。真正需要约束的是解码后的 update error、不同 state 分布和 scale 下的稳定性，以及最终训练 loss。只有这些量在目标优化器、精度和训练阶段上成立，压缩 state 才能视为可替代的训练状态，而不只是更小的文件。
<!-- source-family: arxiv:2608.22322v1; semantic-body-binding: optimizer-state-update-error-contract -->

### 二阶 Optimizer State 可以移出关键路径，但一致性成为 Runtime 状态

把全部二阶统计留在 GPU 并同步更新，语义最直接但会占用显存和 step critical path。异构内存与 hook-driven overlap 可以把部分状态、预条件计算和更新移到 CPU/其他 memory tier，并以 bounded staleness 消化延迟：

```text
gradient event
→ versioned second-order state update
→ overlapped heterogeneous execution
→ bounded-staleness preconditioner
→ parameter commit
```

这用显存与 overlap 收益换取传输、hook 顺序、陈旧统计和故障恢复。Runtime 因而必须拥有 state version、接受窗口和回退路径，不能让异步完成静默改变 optimizer 语义；模型较小、二阶状态可驻留或收敛对 freshness 敏感时，同步 device-local update 仍更可靠。

<!-- source-family:SF-2026-ARXIV-2605-16184 -->

二阶状态也可以**保持同步，但分散所有权**。[Distributed Shampoo v1](https://arxiv.org/html/2309.06497v1#S4.SS1)保留数据并行的梯度同步，用同步后的梯度让块 owner 维护自己的 Kronecker 因子、逆根与预条件计算。各 rank 先 AllGather 本步的**搜索方向**，再各自更新参数副本。因此不同于 Ch39 ZeRO-1 中 owner 更新后同步**新参数**，也没有把二阶因子本身逐步广播。缩小方向交换的通信组可以改变拓扑成本，但要在组间重复因子状态和计算；按缓冲需求分配块也不等于按求根时间负载均衡。选型须合计状态、通信缓冲和方向精度，并分别验实际步时与达同等质量的训练时间；分块失衡或通信抵消收益时保留同步本地方案或已验的状态分片路径。<!-- source-family:SF-2023-ARXIV-2309-06497 -->

## 并行策略怎样消费通信原语

单卡主要受 compute 与 memory hierarchy 约束；多卡还要跨 NVLink/NVSwitch、PCIe 或网络 fabric 传输。

不同并行产生不同 communication pattern：

- DP：每 step 或 bucket 的 gradient collective。
- TP：每个 Transformer layer 内多次 collective。
- PP：stage boundary activation/gradient point-to-point。
- CP：长序列 Attention 所需 KV/block exchange。
- EP：按动态 route 执行 token All-to-All。
- ZeRO/FSDP：parameter AllGather、gradient ReduceScatter。

通信成本至少由下列维度决定：

```text
bytes
message frequency
latency / bandwidth of topology
critical-path overlap
group membership and ordering
buffer ownership and completion
```

同样 1 GB，单个大 collective 与每层数百个小 collective 的性能影响不同。

多个 communicator 共用一块设备时，本地发起顺序和跨 rank 的 collective 匹配是两件事。[NCCL 2.26.2](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2262/release-notes/rel_2-26-2.html#key-features-and-enhancements) 可显式开启按 host 提交顺序约束本地 launch 的模式，默认关闭；检测 host 线程向同一设备竞发是另一项机制，默认开启。两者都不校验或修复各 rank 上不相容的操作、通信组或顺序，也不意味着底层通信重叠或改变 QoS。应用仍须验证跨 rank 匹配；本地并发或次序尚未验证时，保留显式一致的发起顺序。<!-- source-family:SF-2025-NCCL-2-26-2 -->

仅重排还未开始的工作，不必保存操作内部进度；让已经开始的 collective 让出执行机会，则要明确从哪里继续。[OCCL v1](https://arxiv.org/html/2303.06324v1#S3.SS1)的常驻通信执行器在可恢复边界记下当前 chunk、primitive 和 slice，同一操作恢复时沿用对应的发送与接收 connector，已经提交的读写不撤回也不重做。操作身份、匹配的 ranks 与算子、缓冲区的独占期和完成后回收都不变；上层依赖仍须满足，参与方还须协调并最终让待恢复操作取得执行机会。这样付出了常驻资源、状态保存和恢复以及调度开销，不是任意计算核可抢占，也不是超时回滚或训练 checkpoint。匹配与进度不能核验，或让出机会不能缩短端到端关键路径时，保留已验证的一致发起顺序和显式等待。<!-- source-family:SF-2023-ARXIV-2303-06324 -->

多种通信共享资源时，单独重叠某个MoE层也可能把等待推到整块Transformer的另一处。一个受限分支把MHA、gate、expert和dispatch/combine共同拆成microbatch依赖链，在串行通信池中先运行就绪A2A，再把已经就绪的gradient AllReduce切成小块填入通信间隙；已开始的通信不被抢占。这样调的是不同类型任务的关键路径，不改变各collective的参与组或完整梯度归约责任；所有microbatch累积和必要通信完成后，才能更新对应weights。<!-- source-family:SF-2025-ARXIV-2510-00207 -->

[FlowMoE的精确v1](https://arxiv.org/html/2510.00207v1#S3)把chunk大小作为额外旋钮：更小块增加可插入机会，也增加启动/调度开销，零启动成本下的理想下界不是实机最优。其FP32、3090/2080Ti与两种网络的受限对照支持这条分支；A2A长期占满通信资源时已无可填间隙，小microbatch也可能损失计算效率。Profiling/tuning、buffer、重排和完整收敛验收都付费，拓扑/负载变化后重测；重叠不足或净step收益不成立时保留原bucket、已验静态顺序与较少切分，不由局部迭代倍数签发通用训练加速或bitwise等价。

## 拓扑映射为什么不能事后处理

TP collective 高频且延迟敏感，通常优先放在节点内高速互联；PP boundary communication 相对稀疏，常被用于跨节点扩展；DP groups 则连接持有相同 model shard 的 ranks。

这只是常见原则，不是固定映射。实际要看：

- GPU/NIC topology 与 rail。
- NVLink/NVSwitch 域。
- Network oversubscription。
- Shared storage 与 checkpoint traffic。
- Failure domain 与 elastic replacement。

数学上合法的 rank grid 可能把最频繁 collective 放到最慢链路，造成 GPU 大量等待。

映射既定的 rail，与按流量需求裁减物理网络，是两项不同决策。专用于一类训练作业时，可以在高带宽域内保留任意互连，跨域只连同一 rail，让常见的 DP 同分片同步沿该 rail 走；不同 rail 之间不再有跨域直达链路，仍可先在域内转发，但要支付中转带宽、额外跳数和拥塞代价。[Rail-only 的精确 v1](https://arxiv.org/pdf/2307.12169v1#page=4)只在冻结的并行分组、rank 放置和流量假设下，用 GH200 参数推算迭代时间与交换机、收发器费用，未实测整集群训练或故障恢复。少的直连只在目标流量长期保持稀疏时才可兑现；换并行配置或共享存储、checkpoint、混合业务、故障绕行让跨 rail 流量上升时，应重测中转负载和恢复，必要时保留通用 Clos，不用网络器件预算替代完整训练与运维成本。 <!-- source-family:SF-2023-ARXIV-2307-12169 -->

能把通信组映射到快链路，还得先让进程在约定的 Store 汇合。以 PyTorch v2.4.0 为例，[`tcp://` 和 `env://` rendezvous](https://github.com/pytorch/pytorch/blob/v2.4.0/torch/distributed/rendezvous.py#L62-L65)按 URL `use_libuv`、环境变量 `USE_LIBUV`、默认启用 libuv 的顺序选择；若复用 agent 的 Store，worker 只连接已有服务端。配置选中了 libuv，不表示它能接管调用方预先绑定端口的监听文件描述符：[直接构造 `TCPStore`](https://github.com/pytorch/pytorch/blob/v2.4.0/torch/csrc/distributed/c10d/TCPStore.cpp#L285-L310)时，libuv 拒绝 `master_listen_fd`，依赖该 FD 的启动器要显式传 `use_libuv=False`，保留旧后端，不会自动回退。先核验启动和建组，再查实际 rank 落点与 collective；启动耗时不能替代 NCCL 吞吐或训练步耗时。<!-- source-family:SF-2024-PYTORCH-2-4-TCPSTORE-LIBUV -->

因此要分两次检查：提交前判断计划中的通信组应落在哪些快链路上，初始化后再核对实际 rank 落点。例如为 rank 0–3 分配同一台主机，进程组正常启动，只证明这些进程互相可达，并不证明启动器照计划放置。可汇集进程报告的 rank 与 hostname，由 rank 0 对照预期 host block 后向所有 rank 广播结果，发现差异时记账或按策略终止。[RankGuard 的原型](https://arxiv.org/abs/2612.06664v1)验证的是这个已初始化的主机映射；若还要检查本地设备、rail 或实际分组成员，就需要采集各自的身份，不能由 hostname 推出。进程组本身无法初始化时，此后置检查不会运行，仍需启动器日志和超时诊断。<!-- source-family:SF-2026-ARXIV-2612-06664 -->

核对 rank 落点之后，还要避免让通信 trace 回答它没记录的事。若在同一个融合缓冲区里互换两个等长梯度片段，collective 次序、字节数与提交时间仍可能不变；一次长等待也可能出在本 rank 数据未就绪，不能由等待区间推出网卡当时是否传输。要查字节归属，应另记录 producer 的事件代次、被复用 buffer 的这一次分配身份和覆盖区间；要查链路进展，应接上实际传输遥测。[受限的真实捕获和合成对照](https://arxiv.org/html/2612.11497v1)检验了这些推断边界，没有从原 trace 找回真实操作数，也不把丰富的 synthetic 记录当成生产采集已经实现。只需算大小与顺序时，继续用便宜的原 trace。<!-- source-family:SF-2026-ARXIV-2612-11497 -->

去中心化训练还要共同选择“谁与谁混合”和“每轮链路给它多少容量”，而不只把既定collective映射到设备：对固定无向图，把非负对称双随机mixing的共识收缩代理、逻辑边数与node/link/port资源放入同一建图问题，再比较更多邻居减少的迭代数是否抵消更慢的单轮。[BA-Topo的有限分支](https://arxiv.org/html/2512.07536v1#S4)采用整数/谱约束分裂与局部求解；资源使用等式、整数度数、连通性及各副本残差仍须验收，返回一个数值解不证任意预算可行或全局最优。共识谱代理也不直接等训练到同质量的时间，固定图条件不能转给异步、动态带宽或任意LLM。实测单卡/链路常数校准出的多节点时间仍是模拟估算，有限CIFAR对照有更差稀疏度/目标口径，不充作真实多机端到端提速。全部容量测量、初始化/建图与PSD/稀疏求解、拓扑分发/恢复状态、逐轮通信和独立同质量回归均付费，短任务还须摊销准备费。图可行性、质量或净预算不合时，保已验证的固定mixing、较保守连接或同步collective，不由较小谱半径、少边或求解器收敛批准无损扩展与生产SLO。
<!-- source-family:SF-2025-ARXIV-2512-07536 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-24326:start -->
单机房内固定 rank placement、hierarchical collective 和经验调优，在 failure domain 单一、路径稳定时最容易复现。训练跨越楼宇或园区后，链路层级、可用 path、尾延迟和故障相关性同时改变；只调 collective algorithm 而不改变 placement，往往把最频繁通信放进最不稳定的域。此时 planner 需要在同一冻结输入上联合搜索 placement、path 与 collective schedule，并把 topology revision、failure domain、带宽/延迟模型和 plan epoch 写入执行身份；communication runtime 仍拥有 collective 语义与 completion，搜索器只提出候选计划。

联合搜索可以利用跨域资源，却会支付 profiling、模拟误差、搜索成本和更大的故障面。平均带宽改善也可能被 tail latency 或相关故障抵消；模型过期时，优化计划甚至比固定 hierarchy 更差。因此必须用目标集群上的 step time、tail、恢复和收敛共同验收，并在路径状态不可信、收益不足或 failure budget 超界时回退单站点、固定 hierarchy 或缩小成员集。现有证据只支持论文披露的跨楼宇模型、测试床/模拟和结果，不证明任意 WAN 或生产故障组合都受益。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-24326:end -->
<!-- source-family:SF-2026-ARXIV-2605-24326 -->

若 collective 过程中还要重配网络，较短 path 的收益必须按 round completion 兑现。一个受限成本模型把总账分为 `dR` 重配费用与各轮最大 hop 传输费用；减少某些流的 hop，却没有减少该轮瓶颈或删除整轮，就未必缩短完成时间。masked adjacency powers 可以提出 topology、round 与 hop 分配，但这个计划仍须满足真实链路资源与 collective completion，不能由图上可达直接认证运行时收益。<!-- source-family:SF-2026-ARXIV-2602-10468 -->

[必要模型与 packet 仿真](https://arxiv.org/html/2602.10468v1)把无同轮同hop link-sharing作为下界可取等的条件；等大小流、固定hop与重配时间的特例不授通用最优，贪心packing也有反例。应将重配次数、传输瓶颈、contention及测得的重配费用一起选计划，而不是只择短路径。扫费用后挑出的最大模拟收益不是GPU训练提速或真实光交换器验证；模型、拓扑或净收益失准时，静态hierarchy与已验证collective继续作为回退。

### 可重构 Fabric 要让 Topology Revision 进入 Collective Plan

固定拓扑上的 collective schedule 易部署且可复现，但在链路可重构时会浪费临时可用带宽。复用 subring 并结合 Bruck-style 交换，可以为 AllReduce、AllGather、ReduceScatter 与 All-to-All 重组通信路径；执行资产必须绑定 topology revision、rank mapping 和 collective semantics。<!-- semantic-body-binding:SF-2026-ARXIV-2605-12766 -->

重配置控制、计划生成与故障恢复会增加复杂度，收益也受具体 fabric 和消息规模限制。拓扑变更过快、计划成本超过通信节省或容错性下降时，应回退稳定 ring/tree schedule。

另一个复用边界来自训练阶段，而非拓扑随意重连：当 context parallel 的序列交换与 expert parallel 的 token 交换在计划中不同时占用链路时，可以让两种 phase 复用同一受约束 rail/port 的可切换光通路，避免为峰值不重叠的通信各自预留一套物理资源。复用许可来自实际 phase 的互斥和链路容量约束，不能把同一条带宽同时记给两个 collective；CP/EP 的逻辑切分、rank 与 collective identity 仍由原并行计划保持，物理 planner 只决定何时连接哪些端点。

这条路径要把切换时间、phase 重叠、端口/封装内资源和 plan revision 一起纳入 step 成本；流水线或计算通信 overlap 改变后，原先互斥的 phase 可能竞争同一链路。作者在 chiplet、HBM 与光端口联合规划中的模拟结果只支持所测训练配置和假设，不是已部署集群吞吐，也不保证交换故障后可恢复。切换成本超过节省、实际流量偏离规划或无法验证互斥时，应保留独立链路、静态 ring/tree 或更保守的共享时段；持久恢复仍交给 checkpoint 合同，而不从光通路可重构性推导状态安全。<!-- source-family:SF-2026-ARXIV-2604-18909 -->

有了 phase 计划，实际 dispatch 还需在错峰的 ranks 之间确认连接已经可用。一个受限光通路接口将通信 group、operation index 与受影响 stage sub-mapping 绑定：相关 ranks ready 后，controller 请求重配并等 OCS ACK，再向该组发 ACK 允许通信；当前 CUDA 通信 completion 才触发下一安全窗口的 provisioning。[Opus 的必要协议](https://arxiv.org/html/2602.12521v1)中，异步推进的 PP stage 不能只用一个 phase lock，每次 Send/Recv 两端都要登记，未受影响映射继续使用。前几个 step 的 profile 能提出下一连接，却不证明后续流量或任意故障下不会丢包。真实可用延迟还含 NIC firmware：受测 switch 控制约 200ms，但 firmware 约 3–10s；排除此瓶颈的 emulation 不是生产端到端验收，只有 PP、无需重配的配置仍有约 6.46%逐 operation 控制开销。同步、profiling、重配和恢复都要计入 step，漂移或 ACK 失败时停止 speculative 切换，回退稳定 ring/独立链路、重试或 checkpoint/restart，不由 ready/ACK 顺序自授形式化容错安全。<!-- source-family:SF-2026-ARXIV-2602-12521 -->

MoE 的 expert parallel 又提供了一个更窄的重配时机：同一层的专家仍在同一组内，同轮前向分发、回收及对应反向用的是同一批 token 路由。gate 之后才知道这一轮的收发计数，不能据此事前预测首个前向分发；后续可沿用同层同轮的收发需求，为重流量端点对开区域光路，未分配光路的传输仍走电网络。这里复用的是同轮的流量需求，不是跨轮的路由决策，也不把原专家身份交给网络控制器。[mFabric v1 §3–7](https://arxiv.org/html/2501.03905v1)区分了三层证据：128 个 Hopper GPU 的观察来自既有生产网络，不是 mFabric 部署；32 张 A100 原型的迭代对照排除了实测较慢的 NIC 激活；大规模收益来自仿真。只在本地热点明显、光路可用后的净节省为正时重配；热点分散或就绪晚于可隐藏窗口时，静态电网络仍有价值。<!-- source-family:SF-2025-ARXIV-2501-03905 -->

光通路计划还可以从单个 collective 扩展到整个 iteration 的 compute/P2P dependency graph：消息何时 ready、何时开始和 switch 连到哪些端点必须共同选择。同一对端点的电路可跨消息延续，计算窗口有时能隐藏重配；只汇总流量会丢失 readiness，重配次数最少也不等于 makespan 最短。这里新增的是既定 DAG 上的时间—拓扑联合计划，不改变前面的 collective 语义与状态提交职责。

[Flux 的受限调度模型](https://arxiv.org/html/2609.25949v1)只在 atomic message、已知 duration/DAG 等约束中求解最优；MILP 最坏指数成本、8 GPU 模拟及无限 NIC buffer 假设不是集群运行事实，低重配延迟时简单 Rotor 仍有竞争性。数据依赖的 expert 路由、profile 漂移和真实 buffer backpressure 会破坏先验，额外求解/重配必须计入 step。先验不足或收益不抵计划成本时，保留静态 collective、既有互斥 phase 复用或反应式调度，不把模型内最优授权成任意训练的在线最优。<!-- source-family:SF-2026-ARXIV-2609-25949 -->

### Teacher 与 Student 何时需要不同的并行 Plan

<!-- semantic-body-binding:SF-2026-ARXIV-2606-27797:start -->
知识蒸馏在 teacher 与 student 规模接近、激活生命周期相似时，可以复用同一份并行布局；当 teacher 主要执行推理、student 还要保存反向与 optimizer state 时，对称切分会把两类不同的显存和通信 critical path 强行绑在一起。更合适的做法是分别规划 teacher 的推理分片与 student 的训练分片，并把版本化 teacher output、buffer ownership 和消费顺序定义为两者之间的显式 handoff，而不是假定它们共享 rank topology。

非对称计划能避开局部内存或通信拐点，却增加 topology search、handoff buffering、版本一致性和运行时控制面；错误的成本模型可能把局部节省变成跨模型同步瓶颈。teacher/student footprint 相近、拓扑证据不足或 handoff 无法稳定复现时，对称布局仍是更简单的基线；非对称方案只有在目标集群上同时通过吞吐、显存与收敛验收后才应接管。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-27797:end -->

## Global Batch 与收敛语义

增加 `D` 时，如果保持 `B_micro`、`A` 不变，`B_global` 会增大。吞吐能否提高要实测，但优化器每步看到的样本数已经改变；平均有效长度不变时，固定 token 预算下的更新步数也会随之减少。

要比较纯 scaling efficiency，可以保持 `B_global` 不变并减小
`B_micro`/`A`，但 micro-batch 太小会降低 GEMM efficiency。要扩大训练
batch，则需要重新验证 learning rate、warmup 和 convergence。

所以系统 benchmark 必须注明：

```text
strong scaling  fixed total workload / global batch
weak scaling    workload grows with device count
```

只报告 GPUs 增加后的 samples/s，可能把更大 batch 当成系统加速。

低带宽下还可减少同步频率：让各副本从共同参数做若干 local steps，再把本地位移当作 pseudo-gradient 聚合给外层 optimizer；这已改变了逐步同步 SGD 的优化路径，不能仅按相同 global batch 宣称等价。外层聚合仍会阻塞时，一条[受限双状态分支](https://arxiv.org/abs/2611.17991)交替计算两份参数的 local trajectory，让前一阶段的通信与后一阶段计算重叠，再以同一组全局聚合量提交各副本共同的 outer update，而不让各副本用自己的 fresh correction 各自更新。这里的一致只指 outer 参数在副本间相同，作者的无陈旧也针对这套 current-pair 算法，不是复现原同步轨迹或让两份参数始终相等；两阶段样本数、inner/outer optimizer 状态及动量平均必须共同分账。额外 state 的 CPU 搬运只有在 local compute 窗口足够时才能隐藏，所给 SGD 收敛条件不自动担保实际 AdamW/Nesterov；不满足带宽、容量或独立质量目标时，保普通同步、较少 local steps 或已验 local-update 路径，不以较短通信轮时间批准同质量训练净速与故障容忍。<!-- source-family:SF-2026-ARXIV-2611-17991 -->

### 并行策略的目标不能停在最短单步时间

为整个训练固定一套 DP/TP/PP 与 batch 配置，在模型 shape、网络和优化动力学稳定时最容易复现；离线搜索最短
step time 也能快速排除明显低效布局。但不同 global batch 会改变 gradient noise 与单位 wall-clock 内的优化进展，
单步最快的策略未必最早到达目标 validation loss。训练控制面因此应把 parallel plan、global batch、learning-rate
schedule、checkpoint 与当前优化状态共同版本化，并用 time-to-quality 而非纯 step time 决定是否切换。

在线 chaining 可以先在每个 batch size 内保留最快合法布局，再用当前 gradient-noise estimate 与 measured throughput
比较跨 batch 候选；只有预计收益超过 reshard、pipeline 重建和 optimizer/state 迁移成本时，才在 checkpoint-safe
边界提交新 plan。它用更短 time-to-perplexity 的机会换取 probe cost、估计漂移、切换失败和复现实验复杂度；目标
质量宽松、训练很短、状态迁移昂贵或估计未校准时，固定策略仍是可靠基线。`arXiv:2609.07236v1` 在作者公开的
GPT-2/Llama 类配置与特定集群上支持“领先策略会随训练阶段变化”及其 surrogate/search 机制，但其非凸 SGD 界限
只说明满足假设时不破坏渐近收敛率，不证明选择器总能找到最优链，也不能把 1.8～11.4× 的 TTP 差异外推到其他
模型、数据、optimizer、网络或目标指标。

<!-- source-family:SF-2026-ARXIV-2609-07236 -->

即使固定训练步数和质量目标，最短 step 也未必给出最短作业时间：不同节点数、保存开销与恢复方式会改变正常运行之外的账单。可把有效计算、checkpoint 保存、故障恢复和重放工作共同计入候选 plan，再绑定故障人口与测量单位比较。[一个受限成本模型](https://arxiv.org/html/2511.09837v1#S3.SS4)按节点故障率和总运行时长估计故障数，并用分层恢复均值与半保存间隔估算中断成本；这不是任意相关故障的概率定律，较短 step 的条件单调性也不能跨不同节点数或故障率直接搬用。原策略相关故障概率和全局端到端最优仍待验证，局部预测准确不等整次长训练已获最优计划。可靠性校准、保存与恢复profile、搜索及真实回放均付费；历史故障人口、正可行区间或预测失配时，保留较保守的固定plan与可信checkpoint，不以吞吐或一条闭式间隔批准全局最优和生产完工时间。

<!-- source-family:SF-2025-ARXIV-2511-09837 -->

## Scaling Efficiency

设单设备吞吐为 `throughput_1`，`N` 设备吞吐为 `throughput_N`：

```text
speedup_N = throughput_N / throughput_1

scaling_efficiency
= throughput_N / (N * throughput_1)
```

例如单卡 1000 tokens/s，8 卡 6000 tokens/s：

```text
speedup = 6x
efficiency = 6000 / (8*1000) = 75%
```

剩余 25% 可能来自 communication、smaller local GEMM、imbalance、input pipeline 或 synchronization。Efficiency 不是越接近 100% 越一定好；若基线配置低效，比例也可能误导。还应报告 absolute throughput 和 convergence-equivalent tokens。

## Straggler 与同步放大

同步训练 step 由最慢 rank 决定。Straggler 可能来自：

- 变长 sequences 或不均衡 experts。
- Data loading / storage 抖动。
- Network contention。
- GPU thermal、ECC 或硬件降速。
- Pipeline stage imbalance。
- Checkpoint/background IO。

平均 GPU utilization 可能掩盖少量 ranks 的关键路径等待。需要 per-rank step time、collective timing 和 input wait distribution。

如果慢点来自步内计算抖动，可以缩短等待，但代价是改变这一步实际吃到的数据。[DropCompute v1](https://arxiv.org/html/2306.10598v1#alg1)给每个 rank 的梯度累积设时限，到期不再计入后续微批，已完成的微批仍进入同一步归约。Algorithm 1 对等大小微批沿用计划累积数 M 作分母；按实际处理量重归一化是[附录 A.2](https://arxiv.org/html/2306.10598v1#A1.SS2)另测的可选修正，需要每步同步全局计数，不能当成基础算法的一部分。模型参数仍同步提交，不用过期梯度补齐；较长或较难样本若更易超时，两种分母都不能消除采样偏差。应同时验实处理样本吞吐、总训练时间和下游质量；覆盖或质量不合时，回到完整梯度累积。<!-- source-family:SF-2023-ARXIV-2306-10598 -->

同步放大也可在不改变交换结果时缓解，但条件比“collective 支持非阻塞”更强：如果相邻 batch 既不消费彼此结果，也不更新共同查表状态，快 rank 可带着有限个未完成的交换先推进下一批。每个结果仍绑定原批次，超过滞后窗口要等待最老未完成项，尾部必须排空，不能用上一批结果补当前批。[BLS all-to-allv 的受限 DLRM 对照](https://arxiv.org/pdf/2512.19342v1)用 FIFO 请求与结果缓冲实现这一边界；这不是允许训练梯度陈旧，也不跨有前一 token 依赖的解码。

额外缓冲和通信进展会争 CPU、内存与链路。在八 ARM 节点的测试中，随机不均与抖动可从重叠获益，但真实均衡查表没有一致改善，持续的慢 rank 仍会在窗口耗尽时阻塞。独立性、约定容量或实测收益不成立时，保留每批同步或同迭代内非阻塞重叠，按完整延迟和吞吐验收。 <!-- source-family:SF-2025-ARXIV-2512-19342 -->

热差异还可能通过同步与资源争用放大，而不只在 step 末尾表现为等最慢卡：较快 GPU 先进入 collective，可能与本地 compute 重叠更久；若两者争用执行资源，leader 的计算核反而被拖长。应联合看逐核开始时间、compute/communication 重叠、温度/频率与整步耗时，而不把一个 overlap ratio 当作收益。[两台 MI300X 节点的受限诊断](https://arxiv.org/html/2511.09861v1)据此用跨 GPU 的 kernel lead 轨迹提出功耗重新分配候选；相同工作负载下的相关与局部调节结果，不证明所有硬件的唯一热因果，也不使提高 straggler power 成为通用修复。采样、稳定期、调节和硬件功耗边界均有成本，原按 kernel duration 汇总的吞吐不是完整训练完工时间；同 lead 的退化输入还须显式处理，不能由伪码默认可靠收敛。热状态、争用或节点预算失配时，保留原功耗控制与保守通信重叠，重新profile而非直接移用一次校准，更不把局部省电比例外推成数据中心或设备寿命保证。

<!-- source-family:SF-2025-ARXIV-2511-09861 -->

若局部时延会抖动，规划器还可把算子成本保存为分布，而不只把平均值代入关键路径：按训练DAG组合串行和并行部分，再通过采样处理pipeline重叠，比较放置与局部波动对整体分位的影响。[PRISM的受限模型](https://arxiv.org/html/2510.15596v1)用Gaussian近似及独立性简化方差相加与CDF乘积，相关网络拥塞、共同降频或非Gaussian尾部不自动满足；平均误差小也不表示分布误差小。64H200上的验证与更大规模投影必须分开，模拟减少某个kernel方差或更换节点位置不是实际部署收益。Profile人口、DAG/并行计划、分布/相关假设与预测版本须共同保存，采样、拟合和真实回放回归均计费；相关性、尾部或调度身份失配时，保留实测per-rank/collective分布与保守计划，不从模型p95签发集群SLO或任意规模净速。

<!-- source-family:SF-2025-ARXIV-2510-15596 -->

异构训练模拟还需把layout变化转成通信成员与数据块，而不只给每个算子换设备延迟：沿layer边界识别同步group，按不同TP切分的公共chunk组织resharding/ring，再为各设备group生成trace并显式保pipeline barrier。[Xsim的受限模型](https://arxiv.org/html/2606.26633v1)把布局、collective和straggler等待接起来，但GPipe实现不等已支持1F1B，LCM界还依赖TPdegree≤8。节点内同构、scale-up近无排队与多ring理想并发不保证真实NCCL竞争，孤立collective小误差也不能替混合训练准确性。单iteration/混合硬件协议和同构surrogate基线各有边界，模拟计划获益不是实测加速或完整TCO。Profile/trace、layout/chunk身份、拓扑/ring与模拟校准均付费；并发、trace或尾部失配时保实测per-rank/collective回放、规则同构plan与较窄模拟人口，不由预测均值或模拟器runtime签发生产容量/SLO。<!-- source-family:SF-2026-ARXIV-2606-26633 -->

异构切分也不能只用整题耗时的倒数分配 rows：kernel 的 tile 数与可同时驻留的 programs 决定离散 waves，小切片可能与大切片同价，或被特定kernel的固定floor主导。应测目标shape下的分段 $T_d(r)$，以最慢设备完成时间和真实communication联合选择切片，允许某设备分到零行，而不是把每个设备都加入当作并行性的证明。该问题不同于后文异构worker更新频率的优化语义；这里尚未改变模型更新，只改变一次算子的合法输入分区。<!-- source-family:SF-2026-ARXIV-2610-22769 -->

[三vendor attention 的纠错与shape扫描](https://arxiv.org/pdf/2610.22769v1)以固定kernel/版本重跑发现两个独立混杂：四ranks共用同一GPU抬高compute，default MPI transport即使GPU已正确绑定仍抬高Gatherv。原job缺hash/sampler，不能反推它各项成因占比；CUDA可能在MPI_Init过早初始化也仍是假说。A100 staircase支持tile-wave模型，MI100约600ms的旧floor可由worker/key-chunk配置大幅改变，不能贴为设备固有属性；tuned后的完整ensemble尚未重跑。物理UUID/PID、pre-Python绑定、transport/编译/warmup和barrier后仅计通信的窗口需共同保留，profile/收集/合并全付费。单次attention、不同fp32/fp64实现和有限重复不签训练加速；模型或环境失配时保留同构切分与重新测量，不把较佳局部曲线当已测ensemble结果。<!-- source-family:SF-2026-ARXIV-2610-22769 -->

## Failure 不再是单进程退出

一个 rank crash 可能让其他 ranks 阻塞在 collective。训练平台需要：

- Detect failed/stuck ranks。
- 终止或重建整个 process group。
- 选择 committed checkpoint。
- 恢复相同或新 world size。
- 保持 data cursor 与 job identity。

Elastic membership 对纯 DP 相对容易；TP/PP/EP layout 改变通常需要 reshard 或重建模型。第 35 章的 checkpoint correctness 是分布式容错的前提。

仍用最初两卡的例子。若第一卡已把 `[4,8]` 加进某个桶，第二卡在共同结果可确认前退出，剩下的半个桶既不能冒充 `[28,8]`，也不能直接再加一遍重放的第一份。若要求复现这一步，最简单的恢复是丢弃未提交的桶，从上一个共同检查点重新分派原来的 8 条样本，按原分母只提交一次。若只保留幸存者的 2 条并改除以 2，得到的是 `[2,4]`；这是改了训练数据，不是修复了网络。即便重放全部样本，换设备后仍要核对随机数和归约次序。

启动恢复之前，还应先解释一次健康 iteration 本来应有多慢。固定 token 总量并不固定 Attention 成本：采用阻断跨文档注意力的 packing、各段长度为 l_i 时，相关工作随各段平方和 Σl_i² 变化，而 MLP 更接近总 token 数的线性项；再沿真实 forward、activation-backward 与 weight-backward 的 pipeline 依赖组合，才得到当前 workload 的健康时间预期。一个[受限故障诊断分支](https://arxiv.org/html/2605.06374v1)先用 warmup 校准该模型，将仍不能解释的 changepoint 送进一步 validation，而不是把长度变化或每次时延 spike 直接当 fail-slow；作者使用的25%只属其配置，不是通用诊断阈值。它增加 profiling、预测失配与漏检成本，不能识别没有可见时序信号的 silent corruption。检测成立后，改变 TP/PP/DP 仍须重建 communicator、连同 parameter/optimizer 一起迁移或重分片；缺少可信当前 state 时回最近 committed iteration。有限注入故障与短程 loss 重合不证明任意重配或最终收敛等价，模型失配、状态不全或恢复费用过高时，保留原检测、静态 plan 与 checkpoint 重启。 <!-- source-family:SF-2026-ARXIV-2605-06374 -->

训练步已经变慢时，collective 计时只能先缩小排查范围，同组其他 rank 可能在等待真正的慢点。[FALCON 初版的验证流程](https://arxiv.org/html/2410.12588v1#S4.SS3)先利用重复的通信调用估计 iteration 间隔，再短时启用 CUDA events 找可疑组。在能够安全暂停训练的条件下，以相同 payload 分批探测已知通信拓扑，每批覆盖互不共用端点的点对点路径。论文所设的单 ring 为偶数 rank 两轮、奇数 rank 三轮，树为四轮。设备算力另用并行 GEMM 验证。轮数限定的是探测排程，实际暂停时长还受链路、排队和探测扰动制约。未知拓扑、共享拥塞在暂停后消失或无法确认安全停点时，应保留作业记录，回到受控诊断。探测结果只定位慢点，恢复训练仍要独立验证共同 step 和状态。<!-- source-family:SF-2024-ARXIV-2410-12588 -->

但成员没有消失、只是部分 NIC 或链路失效时，重建整个 group 可能扩大恢复范围。若同一 GPU buffer 已向备用 NIC 预注册，通信 runtime 可以先诊断故障路径，再以 chunk completion 和 ACK 界定最后可信进度：发送端退回首个未完成 chunk，接收端重置到最后确认的进度，再迁移重传，接收 kernel 不消费尚未完整写入的 RDMA 数据。保留原 participant、tensor 和 step identity 才使这条分支不同于 elastic membership；“发现备用路径”本身不能授权从任意位置继续 collective。

迁移之后还需按剩余带宽重新分配多连接负载，小消息协调成本与大消息带宽收益也可能要求不同排程。它用备用注册资源、探测、ACK 状态和重传控制换较小停顿；[R2CCL v1 §4–6、§8](https://arxiv.org/html/2512.25059v1)只支持其多 NIC 的部分网络故障模型与受测训练/推理配置，不覆盖 GPU、NVLink/NVSwitch 失效、silent corruption 或没有存活路径的网络分区。完成边界不可信、剩余路径不足或诊断超出模型时，仍须全组恢复并选择 committed checkpoint，而不是把 transport 容错视为训练状态正确性的替代。<!-- source-family:SF-2026-ARXIV-2512-25059 -->

当故障频率使全组重启本身成为主要成本，增加 checkpoint 频率只能减少重做，不能消除重启停顿。一个替代分支把冗余放在 data-shard 的计算责任，而非要求每个 group 每步都完成全部冗余副本：每组保存可重排的 shard stack，控制器找到覆盖全部 shard 类型所需的最浅 stack 后才执行梯度聚合。故障后先检查当前排列是否仍可覆盖，再寻找最小深度并最小化重排移动；补算丢失梯度、收缩 communicator、完成更新之后，才提交新的排列与同步深度。这里的关键是原始 shard 梯度仍完整且不重复计入，而不是减少 batch 后把剩余梯度当作原更新。任一 shard 的所有副本耗尽时仍需回到 checkpoint。

它用额外数据驻留、冗余计算、匹配控制器与重排成本换取少做全组重启；冗余度和 checkpoint 间隔必须共同优化，而非只追求存活率。[SPARe 的受限分析与模拟](https://arxiv.org/html/2603.00357v1)假设可检测的 fail-stop、幸存参数可信且局部 communicator 恢复成本可忽略，规模收益来自 SimGrid 模拟，不是十万卡实机验证。相关故障、silent corruption、优化器状态不一致或恢复通信成为瓶颈时，不能直接采用该成本结论；低故障率场景中，同步重启仍更简单。下一节的异步追赶是恢复副本的另一分支，不能当作这种冗余 shard 调度已实现的能力。

<!-- source-family:arxiv:2603.00357v1 -->

若训练合同允许保持统计分布而不要求补回失败分区的原样本，另一条分支可给幸存完整replica重分microbatch配额，使每次optimizer更新仍接纳B项并按同一B归一。数量不变还不够：发生在all-reduce中的故障可能留下不同membership的部分和，须保存bucket归约前快照及world epoch，回退受影响bucket，再在共同成员集合下重新聚合。[ReCoVer的受限协议](https://arxiv.org/html/2605.11215v1#S4)把这两层联合起来，spare先执行但不贡献梯度，必要时晋升或增加幸存者工作；其同分布主张还依赖可交换、未循环的数据stream与不重复计入，不是重现原run的每步或bitwise轨迹。它增加快照、冗余计算、失败共识和重约费用，MPI后端与失去overlap也可损无故障效率；按alive GPU归一的有效吞吐不能替代固定集群总吞吐。非IID分区、故障与数据相关、silent corruption或已无可信完整replica时，B恒定不能授权继续，仍须恢复可信状态或回committed checkpoint。<!-- source-family:SF-2026-ARXIV-2605-11215 -->

若目标只是“幸存输入完整且不重复、失败输入全部计入或全部缺席”，还可把冗余放在 reduction tree 之前：先在大小为 `f+1` 的组内交换原输入作 up-correction，再进入能容忍至多 `f` 个 fail-stop 的树。这个[条件化 reduction 分支](https://arxiv.org/html/2602.22445v1)要求可靠网络和结合、交换的归约算子，不处理 silent corruption；reduce 的根失败可以使操作成为 no-op，而 AllReduce 另要求至少 `f+1` 个预知不会在本次操作中失败的候选以及外部容错 broadcast，不能据此承诺任意 GPU 故障时全组继续。冗余交换、额外轮次和故障监测都付费，原通信计数没有纳入 monitor，亦未验证真实 GPU 训练收益。更重要的是，失败贡献允许缺席不等于保持原 batch 梯度或 optimizer commit：只有训练合同允许该 survivor population 时才可采用；人口、候选或完成边界不可信时，仍回退完整 shard 补算或 committed checkpoint。<!-- source-family:SF-2026-ARXIV-2602-22445 -->

分布式 driver 还必须区分“某个 rank 已失败”和“所有 rank 都已返回”。按 rank 顺序等待全部结果，在正常路径
便于恢复有序输出；一旦首个 rank 在 collective 前 OOM，而其他 ranks 已进入 NCCL，它会把原始异常隐藏到
watchdog 超时之后。更稳健的控制面按完成顺序观察结果，发现首个错误就向上抛出，并把共享 device pool 标为
terminal，拒绝 checkpoint、teardown 等后续 RPC 再进入同一阻塞域；rank-ordered 结果只在成功终态重组。
best-effort cancellation 不能安全地强杀已阻塞在 native collective 的 actor，因此 fail-fast 缩短的是错误暴露与
二次阻塞，不是自动恢复 peer。低风险单进程任务仍可直接等待全部结果；分布式失败后必须重建或显式恢复 process group。

<!-- source-family:SF-2026-UNIRL-258 -->

### Live Reconfiguration 需要 Target World 与显式 Commit

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22014:start -->
传统弹性训练通过 checkpoint、退出旧 world、再用新 world 重启，恢复边界清楚，却把存储和重新初始化放进关键路径。Live handoff 可以在当前 world 继续训练时并行准备 target world，以有界额外内存传输参数、optimizer 与并行状态；只有目标布局、版本和状态完整性通过验证后，controller 才提交切换。源 world 在 commit 前仍拥有训练进度，target world 只拥有候选执行状态。

双 world 会临时消费显存、初始化容量、网络带宽，并可能干扰正在运行的 step；混合并行布局还要求明确 rank mapping、state transform 和切换点。现有 exact-v1 只支持作者披露的 workload 与条件，不证明任意模型、故障或拓扑都能无停顿迁移。准备错过 warning window、传输校验失败或 commit 无法原子化时，应中止 handoff，继续旧 world，并回退既有 checkpoint/restart 路径。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22014:end -->

能够切换 world，不等于值得让同一 GPU 池里的健康作业也停下来重配。[Unicron 首版的重配目标](https://arxiv.org/html/2401.00134v1#S5.SS1)将作业优先权乘以该配置下可达的聚合 FLOP/s，记为 WAF；低于最低资源要求则计零。用新配置的 WAF 乘预期可维持时长，再按旧 WAF 乘过渡时长扣除停顿损失；后一个成本只记给 worker 数改变或有 worker 故障的作业，不能向未受影响的作业一律收费。这样，借卡能否让故障作业更快恢复，要同健康作业为让卡而失去的进展一起比较。验收时在同一观察窗对照只重配受影响作业与跨作业重配，记录作业权重、受影响集合、实际停顿和目标配置持续时间；指定并发负载与故障轨迹上的累计 WAF 不代表等质量训练进展，也不替代上面的状态提交校验。若吞吐曲线、恢复停顿或持稳时间估不准，保留仍健康的分配，先按已验路径恢复受影响作业。<!-- source-family:SF-2024-ARXIV-2401-00134 -->

Target world状态齐全还要说明随机性跟谁迁移。失败后把原microbatch分给幸存DP ranks、再把层移到另一PP stage，即使globalbatch和weights相同，目标rank本地dropout流也可能让同一样本走不同计算；一条受限分支为迁移样本保留原数据分区的RNG，为迁移层逐次移交对应随机进度，并按真实microbatch人口恢复梯度归一。[ElasWave的精确v1](https://arxiv.org/html/2510.00606v1#S4.SS4)因此把逻辑sample/layer与RNG的对应纳入弹性计划，而不只保存一组物理rank seed；这仍不消除浮点归约顺序变化。

该机制用额外RNG备份/传输、snapshot与重分状态换更接近原run的计算，不能把参数恢复、统计同分布、loss接近和bitwise相同混作一次验收。原96Ascend吞吐测试与8→7NPU的LoRA一致性测试范围不同，剩余任务差异和全部host/迁移/回归费用仍保留；目标映射、随机进度或可恢复冗余不可信时，停止live切换，回已提交checkpoint及已验静态world，不由恒globalbatch或局部更低loss差批准任意故障恢复。<!-- source-family:SF-2025-ARXIV-2510-00606 -->

### 从同步重启到有提交边界的异步追赶

全组从最近 checkpoint 同步重启，在故障稀少、checkpoint 间隔短且恢复时间可接受时最容易证明副本一致；大规模训练中，单卡故障若让健康 ranks 一起停止，会把恢复成本放大为整个 group 的 idle time。一个条件化分支把 failure detection 与 recovery control 留在 CPU，把正常 tensor data plane 留在 GPU：故障 replica 从 committed checkpoint 恢复后，以不阻塞健康 replica 的方式追赶，但只有 batch/step identity、参数版本与数据 cursor 对齐后，才能重新加入共同提交。

更激进的 fail-stop 分支可以把恢复点收紧到已经提交的 optimizer step，并避免每步把 shard 写入持久存储：框架在 communication failure 后冻结 generation，由独立 CPU control group 达成失败集合共识，重建 process group/collective handle，再把仍在内存中的 parameter、optimizer 与 shard identity 重新绑定到 replacement ranks。它节省的是高频 checkpoint I/O，而不是持久性；只有故障发生在 commit boundary、剩余内存状态可信且共识没有分叉时才成立。

这里必须分开两组 evaluation contract。`1,216,448,512` 参数 causal decoder、4×RTX 5880、local NVMe 的实验只测每个 update 写 DCP 所造成的 I/O backpressure，报告的是 step-latency、host-memory 和写入量压力；它没有执行十次恢复。连续恢复实验使用完整 Mistral-7B-v0.3（`7,248,023,552` 参数）、4 节点共 16×RTX 5880、1 Gbps Ethernet、sequence length 512、microbatch 1 和 8 次 gradient accumulation：25 个 update 中连续注入 10 次 collective fault，最终 16 ranks 与 uninterrupted frontier bit-identical，并报告单次修复时延。前者证明“高频 checkpoint 很贵”的受限 workload，后者才支持“已提交内存状态可在该 fail-stop protocol 下重绑”的连续性；两者不能合并为同一规模或同一结果。它们都不覆盖 silent corruption、整机房丢失、控制组故障或未提交 step；这些情况必须回退 durable checkpoint 与全组重启。

<!-- source-family:arxiv:2609.18178v1 -->

异步追赶减少健康设备停顿，却新增双速副本、重放、重复 batch、落后副本限流和“何时重新可见”的状态；检测误报或 commit frontier 不一致会把吞吐优化变成 silent divergence。因而 exactly-once 风格的一致性指 batch/step 被接纳一次，不是底层传输或进程执行绝不重复。`arXiv:2602.00277v1` 的 exact-v1 支持 FT-HSDP 披露的 hybrid control/data plane、异步恢复与一致性协议及 §6 作者实验，不证明任意 optimizer、动态 world size 或生产故障组合都能无损恢复；无法证明 frontier 时仍应停止全组并回到 committed checkpoint。

<!-- source-family:SF-2026-ARXIV-2602-00277 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-01989:start -->
通信错误也不一定只能采用“任意 packet loss 都重传”的单一合同。可靠传输在 loss 罕见、梯度语义要求精确时最清楚；同步训练的 microburst 若触发成批重传，tail latency 会被最慢 flow 放大。一条实验性分支让 transport 按训练 phase 和已验证 tolerance 接受**有界 loss**：model/training owner 先证明该 phase、tensor class 与 loss budget 下的收敛影响，transport 再用 round identity、packet bitmap 和上限强制执行，超过预算立即回退可靠路径或重试整轮。

```text
phase + tensor/round identity + admitted loss budget
→ burst-aware transport
→ packet bitmap and bounded completion
→ optimizer step or reliable retransmit fallback
```

这里“模型能容忍”不能由网络层自行推断，单个 workload 的经验阈值也不能写成通用 40%。该机制以更复杂的收敛证据、bitmap state 和 silent-corruption 风险换较短 tail；scale、optimizer、compression 或数据分布改变后必须重验。高精度小模型、稀有 loss 或没有独立 convergence audit 时，可靠重传仍是默认。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-01989:end -->

## 通信对象从无类型字节演进为有版本的训练状态

把训练通信看成 tensor bytes 的搬运，在同步 step、固定 collective 和单一权重布局中最容易验证：发送完成、字节一致，所有 rank 就可以进入下一阶段。训练进一步解耦为 rollout、trainer、异构 Context Parallel 与可恢复 collective 后，仅校验 bytes 已经不够。接收方还需要知道这批数据属于哪个 model 或 policy revision、哪个 collective round、哪一种布局，以及它是否满足下一阶段的 commit 条件。通信语义由此从 payload 传输上升为 **typed state transition**。

训练状态身份正确之后，还须说明它在传输两端怎样物化。一个[受限联邦消息分支](https://arxiv.org/html/2511.16450v1)在server发task、client收task、client发result与server收result四个方向挂量化/反量化filter：线上的低比特表示减少payload，本地训练与聚合转回原dtype，但反量化不恢复已丢信息。序列化则可按container成员逐项传送，或把文件拆成有界chunks，避免先把整个大object编码成同一份驻留buffer；网络已分包不等应用没有全量物化，item路径仍受最大单项大小限制，file路径又支付磁盘读写。应共同保存model/base、四向编码规则与metadata、成员/文件边界、重组与完成身份；分块不替原状态发布事务，也不自动提供零拷贝或故障恢复。

Llama3.2-1B/Dolly15k的single-client/single-site评价与一次权重传输，只支持局部payload和系统峰值取舍，不证多站non-IID多轮收敛。4bit还有metadata，不能只用位宽比算全网络收益；file路径虽比普通/按item路径占更少峰值，却把所测job从47/50秒拉到170秒，流式不保证更快。量化、反量化、重组/拷贝、全部磁盘/网络、训练聚合与质量回归都计费，hardware/网络bandwidth、训练precision和完整重复统计未齐，不授WAN净速、全任务常数内存、DP或secure-aggregation兼容。数值、最大item、I/O或质量预算不合时，保原高精度消息、普通序列化或较粗分块与显式完成核验，不由wire变小批准训练无损。
<!-- source-family:SF-2025-ARXIV-2511-16450 -->

第一条变化出现在 trainer 向 rollout worker 发布新 policy。完整 weight snapshot 具有最直接的身份与恢复语义，但参数规模和更新频率上升后，重复复制未变化权重会占用网络和发布窗口。若优化器更新确实呈现可验证的稀疏性，传输对象可以改为：

```text
(base checkpoint, sparse index/value update,
 target policy epoch, reconstruction hash)
```

rollout worker 只有在基于正确 base 重构并通过 hash 与 shape 校验后，才能把新 policy epoch 设为可见。该路径减少的是冗余 payload，不是 policy freshness contract；当稀疏性漂移、index 与 bucket 元数据成本过高、重构失败或 base 身份不一致时，必须回退完整 snapshot。[受限证据：arXiv:2605.07330v1]

<!-- source-family:SF-2026-ARXIV-2605-07330 -->

完整 snapshot 也不能只定义成“一组同名 tensor”。Trainer 可能以 FSDP shard 保存参数，而 rollout engine 按另一种
TP degree、fusion 规则和物理设备拓扑装载；让 publisher 预先猜测 receiver 的最终 layout，会把 vLLM/SGLang 的
版本细节复制进训练侧，并在 TP 变化时产生新的重分片路径。一条更稳定的分工是由 trainer 导出 canonical full-tensor
stream，publisher 绑定 model revision、tensor manifest、物理设备身份和 completion receipt；receiver-native loader
再拥有 TP slicing、fusion 与最终放置：

```text
committed trainer revision + canonical tensor manifest
→ export full-tensor stream and bind physical-device identity
→ receiver-native TP slicing / fusion / layerwise load
→ verify manifest and completion receipts
→ publish rollout policy epoch
```

这条分工减少 training layout 与 rollout layout 的耦合，却不使 in-place load 变成原子事务。若某层已经覆盖而后续层
失败，旧 policy 已不可证明完整；runtime 必须 poison 并销毁该实例，从最近完整 revision 重建，不能简单切回旧执行
路径。Direct CUDA IPC 还要求 producer/consumer 对物理设备与 handle lifetime 有一致认识；跨节点、设备映射变化、
不支持 IPC 或 manifest/receipt 不完整时，安全 fallback 是经验证的全量复制或重启式发布。UniRL 的官方实现只证明
这一 contract 在对应 direct vLLM TP rollout 路径存在，不构成任意模型、TP degree、后端或集群的性能保证。

<!-- source-family:SF-2026-UNIRL-VLLM-TP-WEIGHT-SYNC -->

发布的 payload 和接收布局确定后，还要决定**谁提供某个已提交版本的 bytes**。由独立 object store 持有完整副本，最容易解耦 trainer 与 rollout 的生命周期，却要支付 trainer→store→rollout 两段搬运；直接 collective 省去中间副本，又把成员与同步阶段绑在一起。RL 中若同一不可变推理权重已经驻留在多个 worker，引用式存储可以只管理 `(version, shard, replica, buffer reference)`，让新 worker 从现有 GPU 副本直接读，并在复制完成后成为新的数据源。权重的 canonical 更新仍属于 trainer，引用服务不因此获得 optimizer 或持久 checkpoint 的所有权。

省去常态额外副本，把正确性压力转成了 buffer lifetime 与 version retention：已 publish 的 buffer 必须保持不可变，原地覆盖前先 unpublish，使它对新读请求不可见，并等待已有传输 drain；最后一个必须保留的副本要退出时，先将它卸载到 CPU 并发布临时引用。模型并行的各 shard 还必须看到同一次 group transaction 保存的版本视图，不能分别查询“latest”后拼出跨版本模型。逐 tensor 的复制进度可以让新副本在只具备前缀时继续向下游提供**已经完成的前缀**，而跨数据中心先 seed 一个副本、再本地扩散可避免重复占用慢链路；接收方仍须核验目标版本与 checksum，不能把 partial replica 当可立即执行的完整模型。

这条分支用引用调度、在途读取计数、CPU 保底副本与故障恢复复杂度，换取常态较少的数据搬运和更灵活的成员变化。[TensorHub 的受限证据](https://arxiv.org/html/2604.09107v1)支持这些机制及作者 Hopper/RDMA、弹性 worker、跨站 TCP 场景，而非任意集群的无损或持久可用保证：最后一个稳定副本故障时仍可能返回 version unavailable；reference server 失效后重新建立 soft references，不是恢复一份持久权重库。其大规模比较采用特定 veRL 全局 weight-transfer stage 基线，1T 压力模型由重复权重构造，不能当作真实 1T 训练质量验证；checksum 和省略的 loss 对照也不证明开放故障模型下的全部训练语义。权重不能可靠冻结、长期版本必须持久保留或故障超出该协议时，独立存储副本、完整 snapshot 与第35章的可恢复 checkpoint 仍是合理旧路径。

<!-- source-family:SF-2026-ARXIV-2604-09107 -->

固定 trainer 与 rollout workers 后，完整 snapshot 的搬运还可以从“先聚成 canonical tensor 再广播”分叉为直接的 layout-to-layout transfer。先从 receiver 的真实 loader 抽取分片、融合与置换关系，再与 trainer 的源 shard 配对，就能形成同 dtype 下保持值的迁移计划；同一复制域里的冗余传输可合并，再按实际链路和接收负载平衡。这优化的是已提交权重如何到达目标布局，不把 weight transfer 本身变成新的 policy publication authority。

抽取与编译计划增加 loader/version 耦合、一次性准备和 metadata，dtype/precision 不同还需要独立的数值变换合同。[WeightBridge 的必要方法与限制](https://arxiv.org/html/2609.25442v1)支持固定 worker/layout 的这条分支，traffic 下界不是全控制面的最优证明；在线 transfer 时间和包含准备的同步阶段时间应分别验收，也不是训练端到端吞吐或弹性容错。布局漂移、精度不匹配或计划验证失败时，回退 canonical/full snapshot；部分原地装载失败仍要沿前述 poison/rebuild 规则处理，不能因为搬得更快就发布不完整 revision。
<!-- source-family:SF-2026-ARXIV-2609-25442 -->

即使两端分片布局与传输路线已确定，重叠搬运也要看通信路径是否真正独立。仍走全量广播时，可以按参数逐次发出、由接收端只装自己的分片，代价是传输量大于按目标分片直送。[Kimi K2 报告描述的共置 H800 路径](https://raw.githubusercontent.com/MoonshotAI/Kimi-K2/776a8c9afefa83429412a0f8fcea402f284bab6c/tech_report.pdf#page=32)中，主机到 GPU 的复制与 GPU 广播争用同一 PCIe 路径；作者因此先完成同步 H2D，再重叠广播与装载。应按实际链路、暂存及等待计完整换权时间，并与已验直送或显式同步比较；多一个流水阶段不一定缩短关键路径，搬完也不代表可以发布或恢复这版权重。 <!-- source-family:SF-2025-MOONSHOT-KIMI-K2 -->

当推理 loader 不仅重排，还要改 dtype 或量化时，可先问能有多少步骤只改地址、不改数据。[Prime Intellect 的实现](https://www.primeintellect.ai/blog/nixl-modelexpress-weight-transfer)初始化时用无实际权重数据的包装张量执行训练格式转换及真实 vLLM 装载路径，记录从原 tensor 到目标写入的 offset、shape、stride 与操作。最长的不分配新存储、不改 dtype 的前缀，只编成跨训练分片的读取地址；从第一次物化或改 dtype 开始，剩余操作在接收 GPU 重放，结果再写入实际算子缓冲区。相比发送端预先转换整份权重，这避免复制对面 loader 的逻辑，但接收端仍要支付 staging、量化和核对成本。只对可追踪且版本已绑定的转换有效；模型、并行布局、精度或 loader 变化后须重算计划，无法核验时仍用已验证的完整 snapshot 路径。作者的同步窗口还包含 pause 协议，不证明收益都来自直接搬运，也不改变下一版何时可发布。<!-- source-family:SF-2026-PRIME-NIXL-LOADER-REPLAY -->

布局映射之后，转换依赖也可成为传输计划的一部分，而不先物化整份重排或低精度副本：量化一个block需要完整源值，目标却可能分散为codes、scale和多个shard，计划须把这些读写与实际发送字节共同绑定。[ShardFly的受限同步分支](https://arxiv.org/html/2611.00646v1#S3)跨tensor组织有限FIFO工作，让持久GPUkernel边读native storage、转换、转发同一payload并写目标；数据可见后才发ready，所有本地与下游读者完成才归还slot，省去大暂存不等消除依赖或全部重读。其资格仍是源权重冻结、rollout暂停且全新版本安装完再恢复；地址、layout或成员改变必须重新准备，当前update结束且新成员prepare、离开者drain/retire获共同确认后才换plan，不是并发live更新或任意故障下的原子发布。完整block读、跨边界重算scale、FIFO驻留、prepare/新实例加载及全部校验都付费，较快字节传输和FP8参考字节吻合不保证模型质量或端到端同幅收益。计划、数值或净资源不合时，保已验layout迁移/独立转换与全量snapshot；部分原位覆盖失败仍沿前述poison/rebuild规则处理，不因persistentkernel返回便发布不完整policy。
<!-- source-family:SF-2026-ARXIV-2611-00646 -->

第二条变化出现在 Context Parallel。固定 All-to-All 在规则 head/sequence shard 和均匀 topology 中简单可靠；当链路层级、buffer capacity 与 head ownership 不再均匀时，通信图可以由规则 collective 演进为 topology-aware fully-connected exchange plan。此时 plan 不只是性能提示，而是由 `(sequence/head ownership, topology revision, buffer budget, plan epoch)` 标识的执行状态；任一 rank 使用旧 plan 都可能破坏 ordering 或产生错误 view。它获得更贴近物理链路与容量约束的机会，却增加建图、缓冲、同步与重配置成本；fabric 能力不足或 plan 无法一致提交时，规则 Ulysses-style collective 仍是正确 fallback。[受限证据：arXiv:2605.08524v1]

<!-- source-family:SF-2026-ARXIV-2605-08524 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-07569:start -->
规则 Ulysses/同构 mesh 假定各 GPU 的 compute、memory 与 link capacity 近似一致；混合设备中，平均切分会让最弱维度决定整个 step。Parallel planner 应联合建模设备算力、可用显存、网络层级与 head/sequence ownership，生成可版本化的 fully asymmetric CP/HP partition；所有 rank 一致提交 plan epoch 后才能执行。它用更高建图、profile、buffer 和同步成本换减少 straggler 的机会；profile 过期、拓扑变化或计划无法一致提交时，回退规则 Ulysses、同构 CP 或缩小成员集。`arXiv:2605.07569v1` 的 simulation 与有限实验不构成生产 70B、任意拓扑或收敛等价证明。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-07569:end -->

第三条变化出现在故障恢复。普通 transport 只知道丢失了哪些 packet，可靠重传因而是最保守的默认；collective-aware recovery 还能识别 packet 属于哪个 operation、message 与 round，从而只恢复保持 collective completion 所需的状态。这里的优化不能放松数学语义：round identity 不完整、loss 超出验证范围或参与者对完成状态有分歧时，必须回到可靠重传或整轮 retry。论文的模拟结果只支持“恢复可以消费 collective semantics”这一机制方向，不构成生产 tail latency 保证。[受限证据：arXiv:2606.20582v1]

<!-- source-family:SF-2026-ARXIV-2606-20582 -->

这三条分支共享同一原则：通信层可以利用上层语义，但不能取得训练正确性的最终所有权。状态类型越丰富，越能减少无效传输或无差别恢复，也越需要版本、计划、校验与 fallback；小规模、稳定 topology 或更新近似 dense 时，完整 snapshot、规则 collective 和可靠重传仍然更合适。

两个实现级错误进一步说明，collective 完成不能替代张量语义验收。其一，autograd backward 若原地修改一个还被
其他分支引用的 gradient buffer，会让 collective 数值看似正确、却污染 sibling branch；通信 primitive 必须声明
borrowed/owned storage，并在复用本地 slice 前证明没有别名冲突。其二，Ulysses-style sequence parallel 只有在
Q/K/V 先按 sequence/head ownership 完成 All-to-All、优化 attention kernel 又真正处理 tail-padding mask 时，才与
非 SP reference 具有可比较语义；仅仅调用了同一个 kernel 并不成立。前者用额外 owned buffer 换正确性，后者用
collective 与 trim/re-pad 路径换全序列 attention。任何优化分支都应以 non-parallel reference、不同 layout 与
真实多设备路径做 differential test；不支持的 backend 或 mask 形态回退到已验证路径。

<!-- source-family:SF-2026-VEOMNI-1159;SF-2026-VEOMNI-1158 -->

### 跨域 Policy Publication 需要 Delta、Stream 与 Lease 共享版本

Trainer 把完整 policy snapshot 同步复制给每个 rollout worker，在更新不频繁、链路稳定时拥有最清楚的恢复语义；RL post-training 提高发布频率、跨站点 RTT 与 actor 异构性后，完整快照会把训练更新阻塞在广域传输上。更细的 publication protocol 只发送相对已确认 base 的 sparse delta，并在生成过程中 streaming；调度器依据 worker/链路异构性安排发送，lease 则限定某个 actor 可以消费哪个 policy epoch 以及多久。

这里 trainer/checkpoint owner 拥有 canonical policy，publisher 拥有 `(base revision, delta revision, stream offset, hash)`，actor 只有在完整重构并提交目标 epoch 后才可生成可接纳 trajectory；lease 过期、base 不匹配或 delta 丢失时必须回退完整 snapshot。它减少重复 bytes 和发布等待，却增加 delta density drift、链式恢复、partial visibility、lease expiry 与远端 backpressure。`arXiv:2602.11456v1` 的 exact-v1 只支持 §5 的 sparse delta、streaming、heterogeneity-aware scheduling 与 lease-based fault tolerance，以及 §7.2 作者场景结果；§6 不支持把它外推为 geo-distributed gradient aggregation 或任意跨域训练协议。

<!-- source-family:SF-2026-ARXIV-2602-11456 -->

### 跨设施训练先等待资源，再讨论通信效率

单集群训练常把 GPU allocation 当作已经成立的输入，于是 wall-clock 优化从 step time、collective 与收敛速度开始。
跨多个 HPC facilities 的训练改变了这一前提：每个站点可能先经过独立 batch scheduler，排队时间甚至比一次本地
训练片段更长且更不稳定。此时只优化资源到位后的 local work，会把真正支配完成时间的 admission state 排除在模型
之外。

一条 queue-aware 分支把“何时获得资源”纳入训练控制面，但不让 queue predictor 接管参数语义：server 预测各
facility 的 admission delay 并据此预算 local work；聚合器为迟到、缺席与过旧 update 设置 cutoff、staleness 和 round identity；只有满足
版本与收敛合同的结果才能进入下一次 global update。

```text
facility queue / allocation observation
→ bounded local-work proposal
→ admitted execution under one model round
→ cutoff and staleness validation
→ aggregate or defer / retry
```

收益是避免让所有站点等待最慢 admission，并把排队时间纳入端到端完成时间；代价是 queue prediction drift、参与者
集合变化、统计异质性与 stale update bias。预测错误不能被包装成通信失败，聚合成功也不证明与同步基线收敛等价。
资源可同时预留、站点很少或精确同步更重要时，固定 allocation 后的传统同步训练仍更简单。现有 exact-v1 证据只
支持其公开的跨设施 FL/HPC workload，不构成任意 LLM pretraining、scheduler 或故障环境下的通用收益保证。

<!-- source-family:SF-FEDQUEUE-CROSS-FACILITY-QUEUE-AWARE-TRAINING -->

## Variable-length Batch 让并行计划成为 Runtime State

离线bucket在样本成本可预估时简单且容易复现；模板、augmentation或多模态展开完成后才知道真实长度时，也可由DataLoader把已变换样本放入buffer，按当前可见成本排序组batch，再让各DP rank对齐下一步的batch数。这里的长度上限只是activation成本proxy，单个超长样本仍可能OOM；CPU/collate进程与独立collective也不是免费。训练语义还要求各rank执行一致的同步轮次，并按实际tokens加权loss，不能把batch对齐等同同样的sample身份或bitwise相同梯度。

其[有限sampler保证](https://arxiv.org/html/2606.19989v1#S2.SS3)针对每轮所有rank均能到达约定collective的终止与覆盖，不是任意到达、rank故障或I/O永挂下的等待/效率界。Join模式排尽各sampler视图，但原sampler的padding仍可重复；non-join以累计emit配额终止，一般不保证unique identity。应保存sampler、sample order、batch membership、终止模式和loss权重；吞吐还须区分emitted与unique samples，并与完整训练质量及CPU/通信费用同验。受测配置没有iso-token/matched-update因果消融，部分质量反退；长度稳定、队列成本抵消收益或严格复现优先时，静态bucket/可行的packing仍合理。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-19989 -->

即使序列等长，**每张卡处理多少样本**与**每张卡长期持有多少训练状态**也可以分开。等分 FSDP 在设备规格接近时简单；异构卡的算力与显存不成比例时，按快慢分 local batch，再按显存独立分权重、梯度和优化器状态，能避免为降低计算等待而让某张卡超出容量。[Cephalo §2.1–2.2](https://arxiv.org/html/2411.01075v1#S2)把每 rank 的 local mean 还原为其应有的全局样本权重，再汇总同步梯度；变长训练若以有效 token 为分母，应使用实际 token 权重，而不是沿用样本数。改变 shard owner 不改变 loss 的权重或优化器提交顺序。

该分支还倒置了累积循环：在同一 FSDP 单元内处理多个 microbatch，再换下一单元。一次前向或反向可以让这些 microbatch 共用一次参数 AllGather，却需要保存多批边界激活；重算和异步 CPU 卸载能缓解压力，又新增主存、传输和同步成本。作者的异构对照中，仅平衡计算会在更大 batch 时 OOM，仅平衡状态并极小化 microbatch 又会让 GPU 吃不满。保留这两条失败边界，不把所测精度、集群和固定长度结果移给生产；卡型接近、链路或主存无法覆盖新增费用时，等分状态和原本已验的累积顺序仍合理。<!-- source-family:SF-2024-ARXIV-2411-01075 -->

模型 shape 固定时，一个静态 parallel plan 容易验证，也能复用 process group；但训练数据长度高度变化时，最慢
microbatch 会决定 iteration，统一 sequence-parallel degree、gradient accumulation 与 recompute policy 会在短样本
浪费通信、在长样本浪费显存或计算。中间路线是先离线 profile 少量合法 plans，再按 batch-length profile 选择：

```text
batch sequence-length / memory profile
→ select an admitted inter-batch parallel plan
→ adjust accumulation while preserving global-token/update semantics
→ select intra-batch recompute policy
→ execute under pinned process groups
→ record convergence, memory, collective and checkpoint state
```

Plan selection 不能改变未记录的 effective batch 或 optimizer step；动态 process-group 重配、accumulation skew、
profile drift 和 checkpoint resume 都是新 failure modes。长度分布稳定或重配成本高时，bucketed static plans 仍更
简单。Data-Centric Parallel 的作者实验只支持其 32×H200、两个模型与合成长度分布中的条件收益，不构成通用
加速结论；长期原则是 **runtime adaptability 必须守住训练语义不变量**。

多模态训练进一步暴露了单一 batch-size 抽象的不足：encoder 与 language backbone 的算子、激活和并行方式不同，sample reshaping 会改变两侧负载，modality mixture 又随 batch 波动。runtime 因而要联合拥有 modality-aware packing、encoder/LLM placement 与动态负载反馈，而不是由数据层单独“凑满 batch”。代价是更复杂的 shape identity、调度与重放；模态固定、shape 稳定时，静态并行仍更容易复现。[受限证据：arXiv:2605.08962v1]

两侧共享GPU时，执行计划还要把“encoder插在何处”与“它为哪个microbatch产生数据”分开：挂载点可以复用既有LLM pipeline代码，样本到PP rank及前后LLM microbatch的映射则显式维持数据依赖。若仅为填当前bubble而给后面的stage安排更多encoder工作，编码负载增长会按各stage的microbatch数差异放大延迟，原先贴合的pipeline反而错位。均匀插入的成立条件是hybrid packing使LLM阶段耗时相对稳定，且encoder侧已经负载均衡；它不是任意调度的死锁自由保证。

把所有encoder forward提前算完可简化后续LLM依赖，却增加GPU或host上的activation驻留，也放弃细粒度重叠。另一分支在消费点前按需编码，并在反向后尽早回收；与此同时，loader只在有界分组内重排以控制跨节点样本搬运。扩大组虽增加均衡空间，也增加通信、缓冲和等待，不能以更高平均吞吐保证尾部、训练质量或故障安全。负载稳定、收益不足或依赖映射难以校验时，固定布局与保守schedule仍应共存。[必要机制与反向条件](https://arxiv.org/html/2605.08962v1)见§4.2～5.1、§7.2～7.4；这是当前可复查May版本的技术证据，不宣称其全文在官网Apr26摘要发布时已可得。

<!-- source-family:SF-2026-ARXIV-2605-08962 -->

多模态输入变化还可能让统一并行网格不再合算：视觉 encoder 的有效 patch batch 与 language backbone 的 packed sequence 驱动不同的算子、激活和吞吐曲线。可先把硬件/model profile 与目标数据的 shape 分布分开，离线选择两侧各自的 TP/PP/DP 计划；再在该计划内按每个样本对两侧的实测估时重排下一 global batch，降低批间和批内 skew。这样改变的是原有工作如何放置，不是给 scheduler 权力改变 loss、样本资格或 optimizer step；稳定 shape 和较小训练仍可保留统一网格与简单 packing。

两个 module 使用不同 DP 组后，边界传输必须显式改变：encoder 端先按原 sample/activation 归属 gather，再 scatter 到 LLM 组，backward 沿对应映射反向搬运 gradients，不能假定相同 rank 编号就是相同数据身份。更自由的 mesh 增加 communicator、shape/profile 与 microbatch 映射状态，也可能把瓶颈移到边界 rank；预测失配、CPU 计划无法被计算 slack 隐藏或搬运成本抵消收益时，应保留固定网格和原 schedule 回退。[受限 v1 消融](https://arxiv.org/html/2603.25120v1)支持离线计划与在线重排的贡献随模态计算比和 shape 分布变化，但 manual baseline tuning、合成 delay 与大规模投影不证明同质量通用提速或生产故障安全。

<!-- source-family:SF-2026-ARXIV-2603-25120 -->

最后，减少反向通信也可以从模型边界本身入手：若网络显式提供 bounded interface，跨 region 的 adjoint transport 可重写为 exact suffix scan，使 depth-parallel backprop 获得可组合的数据流。交换条件是模型表示自由度被 architecture constraint 限制，并需要证明 scan 与原梯度语义等价；普通网络或需要任意跨层依赖时，传统 pipeline/tensor parallel 仍是正确路径。[受限证据：arXiv:2605.09204v1]

<!-- source-family:SF-2026-ARXIV-2605-09204 -->

<!-- semantic-body-binding:SF-TURBOGR-AN-ACCELERATED-TRAINING-SYSTEM-FOR-LARGE-SCALE-GENERATIVE-RECOMM:start -->
生成式推荐把 jagged sparse feature 与 dense sequence compute 放进同一 step；在偏好 dense 的 NPU 上照搬 GPU operator 会形成 layout conversion、padding 和 load-imbalance bottleneck。执行计划应让 jagged operator、packing、parallel layout 和 device kernel 共同选择，并以 convergence-equivalent step time 验收。专用 kernel 获得吞吐，却降低 portability、扩大 shape specialization 和 fallback 维护；规则长度或成熟 GPU stack 下旧路径仍可能更经济。
<!-- semantic-body-binding:SF-TURBOGR-AN-ACCELERATED-TRAINING-SYSTEM-FOR-LARGE-SCALE-GENERATIVE-RECOMM:end -->

当一批样本长短相差很大，Context Parallel 还要决定在切分前是否物化全批。[HSTU 的变长训练对照](https://arxiv.org/html/2508.04711v1#S2.SS3)用按目标 rank 的 AllToAll 直接发各样本所需片段，避免每个 rank 先 AllGather 完整串接序列。值以外还需让消费者知道样本偏移、分配后的长度和原位置，才能恢复顺序及正确的因果 mask 和时间 bias。因果计算不平衡仍须单独处理；移除重复搬运的收益，不能当相对普通 DDP 的扩卡效率，也不能由 HSTU 推一般 softmax 路径。长度规则或通信/排序预算不合，保已验证的 padding 或原 CP，完整 step 质量和成本另测。<!-- source-family:SF-2025-ARXIV-2508-04711 -->

即使在同一个训练 step 内，并行组也不必对两类参数一视同仁。Dense 参数的重建和梯度分片，可以让高流量的 collective 在带宽更高、参与者更少的组内完成，在上层只同步各 rank 持有的梯度分片。稀疏表的查表请求和结果则适合用另一组较小的 all-to-all 来分发；缩小组靠复制时，通信省下来的代价会转成 HBM。进一步切分这些副本，可以在使用前按需重建，并把重建与另一类计算重叠、在显存峰值前释放；额外 collective、并发争用和驻留仍需按整个 step 验证。[Meta GEM 的受限生产案例](https://engineering.fb.com/2026/08/03/ml-applications/training-gem-at-llm-scale-meta-ads-recommendation-foundation-model/)说明要按参数访问模式把通信量和组规模映射到实际链路；参数同质、组间切换开销较高或没有可供重叠的计算时，统一并行组仍是合理退路。
<!-- source-family:SF-2026-META-GEM-TRAINING -->

### Compound Section 的计划与恢复必须共享训练语义

按 sequence length 选择 parallel plan 仍假设一次 iteration 内各 section 的执行性质相近。多模态训练、蒸馏或
生成—打分—反向组合会打破这一前提：不同 section 可能拥有不同参数规模、只做 forward 或同时 backward、产生
input-conditioned activation，并偏好不同的 sharding、recompute 与 communication plan。给整个 job 固定一套配置
容易验证，却会让轻量 section 支付重配置，或让重型 section 被最差显存边界限制。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-10501:start -->
更细的runtime先把每个compound section编译为已准入execution config，再把它们绑定到同一个iteration identity；重配置须遵守预先声明的训练语义，而不能仅按剩余工作量推断一次更新已经等价：

```text
section graph + shape / activation profile
→ admitted per-section execution configs
→ declared logical microbatch and update contract
→ execute forward/backward sections
→ commit one optimizer step only after invariant validation
```

这样把性能计划接到更新语义上：planner可以改变placement、parallel degree或schedule，却不能静默改变effective batch、gradient归一或optimizer commit。若本次合同要求保留原sample order与RNG，恢复就必须另有能守住它们的证据；前文ReCoVer在可交换数据流下的同分布替换不能授权failure-free轨迹复现。Compound规划用section profile、plan epoch与状态检查换取不同section不被一套最坏配置绑住；profile漂移、算子含不可重放副作用、训练合同或状态无法保持时，回退单一静态plan与可信committed checkpoint。配置规划的受限证据不提供任意故障模型或bitwise equivalence保证。[Compound工作负载的受限依据](https://arxiv.org/abs/2605.10501v1)。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-10501:end -->

### Variable-length Video Batch 是 Memory 与 Compute 的双约束装箱

只按 token/frame 数排序和 packing，在长度差异温和的文本训练中足够；video diffusion 的空间分辨率、帧数与 attention 形状会让相近 token count 仍产生不同 activation memory 和计算量。batch builder 因而要同时估计 memory footprint 与 compute cost，再把执行计划和 fused kernel shape 一起冻结，避免“显存能放下但某 rank 成为长尾”或“计算均衡却 OOM”。

这种自适应装箱提高设备利用率，却支付估计器误差、重排、padding/fusion 复杂度和数据顺序扰动；估计失准时必须保留保守 capacity margin 与简单 length bucket fallback。exact-v1 只在其披露 video-DiT/MMDiT、混合数据、硬件与训练设置中支持收益，不证明跨模型、分辨率或网络拓扑的通用最优 batching。

<!-- source-family:SF-2026-ARXIV-2605-17923 -->

### 多模态 Module 的空间复用必须带 Interference Budget

把视觉、音频和语言 module 独占放在不同 GPU 上，隔离清楚但会在阶段性空闲时浪费容量。空间复用允许多个 module colocate，并由 runtime 同时拥有 placement、GPU share、memory quota 和 execution overlap；收益来自填补异构 module 的空洞，而不是简单提高进程数。

代价是显存碎片、cache/SM 争用、通信重叠和更复杂的性能模型；平均利用率上升也可能恶化 step tail。干扰超过预算、module shape 不稳定或隔离要求更高时，应退回独占/时间复用。exact-v1 仅支持其选择的多模态架构、module mixture 与 GPU，未证明任意训练图或大规模拓扑都能保持相同收益。

<!-- source-family:SF-2026-ARXIV-2605-18710 -->

当训练 collective 进一步进入 fused、device-initiated kernel 时，计算与通信的联合 code generation、合法性验证和执行计划搜索不再由训练并行策略拥有；这些责任交给第 49 章。训练侧只提供 dependency、并行语义、topology 与 correctness contract，并继续用收敛、恢复和端到端 step time 验收生成的执行计划。

### 从手写 Plan 到可校准的并行规划器

当模型、拓扑和 workload 稳定时，人工选择 DP/TP/PP/sharding 组合更容易复核，process groups 也可以长期
复用。模型层数、sequence、memory cap、expert layout 与集群拓扑形成更大的组合空间后，单靠经验容易漏掉
合法方案；这时可以引入 profile/cost-model/search，但必须把 proposal、execution 和 truth owner 分开：

```text
freeze(model shape, workload, hardware topology, memory cap,
       parallel/kernel revision, collective profile)
→ planner proposes legal execution plans
→ runtime executes an admitted plan
→ telemetry checks memory, throughput and convergence-equivalent work
→ calibrate or reject the prediction
→ publish the validated plan identity
```

<!-- semantic-body-binding:SF-2025-GALVATRON:start -->
Planner 只拥有候选 plan；runtime telemetry 才拥有 predicted memory/throughput 是否成立的上线真值。Profile
漂移、错误 memory estimate、search explosion 或 plan churn 出现时，应回退已验证的静态 plan，而不能因为
cost model 分数更高就越过训练语义、restore 与 convergence gate。
<!-- semantic-body-binding:SF-2025-GALVATRON:end -->

校准代价模型时，可以保留可解释的分层计算和collective估计，再用计算图学习它们在整次执行中的修正，而不把各layer的独立耗时直接相加。[ScaleDL的受限分支](https://arxiv.org/html/2511.04162v1#S4)先由类型专属预测器与all-reduce模型给baseline，再以layer节点、依赖边和全局配置预测计算/通信缩放；这些系数拟合跨层与重叠效应，不唯一识别fusion或真实瓶颈。给有限profiling预算按feature信息矩阵做D-optimal选测，可扩大已测配置覆盖，但交换heuristic与非线性预测器不因此取得全局最优或最坏误差证书。原评价只是在两台H20服务器上五类模型的有限配置及留一模型测试，GPT2的一项RMSE仍劣于层基线；稳态epoch又排warmup和启动，不能当完整job时长或新硬件保证。选测、通信校准、图构建、预测器训练及漂移重校均付费；形状、kernel、topology或误差支持改变时，保直接profile、较保守模型与已验静态plan，不由低平均预测误差签发真实训练提速和SLO。

<!-- source-family:SF-2025-ARXIV-2511-04162 -->

显存还可以在满足hard-fit后成为软目标，而不只是“能否运行”的过滤器。异构stage分别选择full/selective/no recompute，再把预计时间、峰值驻留与跨stage不均衡交给用户声明的偏好函数；同一plan可以更慢，却在这份资源偏好下更合适。[MemX的受限搜索](https://arxiv.org/html/2610.41525v1#S3)支持可行性与偏好排序分开，不使加权分数成为质量真值或全局最优证明；若搜索也改变sequence、head或query-group数，须另记model/workload变化，不能算原artifact的无损并行重排。<!-- source-family:SF-2026-ARXIV-2610-41525 -->

Sparse profiling、插值与缓存减少搜索，却仍受误差和未测非线性限制；搜索秒数还漏采样、拟合与失败试跑。作者真实小集群的偏好最优plan也比另一合法plan更慢，较大模拟不等实机容量验收。应保存目标权重、hardcap、硬件/网络与重算plan，核真实peak、完整step和训练语义；偏好不明、预测失准或收益难摊销时，保已验静态plan、较保守重算与原资源边界，不由更高综合分批准最快、最低费或训练质量。

自动搜索获得的是更大的设计空间覆盖，付出 profiling、搜索成本和版本化 plan identity。它也不能跨硬件、
kernel、拓扑拥塞或 elastic failure 无条件复用预测。因而 TP/PP 后续章节仍拥有各自的算子与调度正确性；本章
只拥有这些机制如何被组合、验证和回退。

规划器与执行器之间还可使用显式计算/通信图，而不是为每组并行旋钮另写runtime：从模型注解取得可调度chunk，用placement、replication、sharding和microbatch/order指令改写同一全局DAG，再编译每设备的stream与依赖计划。[一份可编程训练系统的受限实现](https://arxiv.org/html/2606.11169v1#S4)展示这种接口；数据依赖、跨stream完成和通信组内一致次序仍须保留，增加stream不能取消collective顺序。原实现只接纳可完整trace的模型、限定sharding组合与符合上游产出次序的pipeline，不授任意动态图或全策略自动正确；启发式调度也可能把非关键通信放到关键路径。图编译、CPU dispatch、communicator、临时buffer与更频繁reshard全计费，省驻留可能增加通信。有限Qwen/A100对照的拓扑模拟、kernel差异和扩batch缩放不证明普遍净吞吐或收敛等价；图/次序不可验证或收益不足时，已验静态plan和手调runtime仍合理。<!-- source-family:SF-2026-ARXIV-2606-11169 -->

显式DAG之外，stage-local runtime还可在不改1F1B与gradient accumulation的前提下搬移状态生产时机：只保activation checkpoint，在可用forward/idle窗口提前恢复backward所需张量，并在该layer最后一次累积完成后依次同步梯度、更新shard、预取新weight，赶在下一次合法读取前ready。[RATrain的受限实现](https://arxiv.org/html/2606.10415v1#S3)让队列/事件和短生存恢复buffer承担这份合同，不是每microbatch更新，也不靠重排取消数据依赖；窗口、共享memory或传输资源不足时仍须现场恢复/等待。Planner须同时计inflight checkpoints、恢复buffer/workspace、暴露通信与profile误差，预分配复用也不能跨未完成读写复用。所测MT3000内存层级与共用operator backend下的策略对照，不授GPU通用收益、bitwise更新等价或完整收敛；各关闭组件倍率不相乘。Profiling、恢复、weight搬运与完整loss/运行回归均计费，deadline、内存或净吞吐失配时保原backward重算、较保守静态plan与已验runtime，不以更高MAC利用率批准全训练加速。<!-- source-family:SF-2026-ARXIV-2606-10415 -->

## 从 Phase 串行到依赖驱动的跨 Phase 重排

同步 RL post-training 通常按 rollout、reference scoring、actor forward/backward、optimizer update 串行执行。
这种 phase barrier 在文本任务以 Decode 为绝对主耗时时合理：顺序容易验证，旧 policy snapshot 的读写边界也
清楚。视觉输入或超长 Prompt 让 prefix encode/prefill 变成显著工作后，完整 phase 串行会把本来只依赖输入与
当前参数版本的 prefix 也推迟到 response 生成结束。

更细的调度应先从 dependency graph 推导，而不是先追求 GPU utilization。若 reference prefix 与 training prefix
只依赖输入和各自的只读快照——reference 的 `theta_ref`、actor 的 `theta_k`——它们可以与 rollout Decode 重叠；两者不必是同一模型，也不能因此跨模型复用 KV。response-dependent suffix、backward 和
update 仍保留原来的同步顺序：

```text
publish and freeze actor theta_k; bind read-only reference theta_ref
→ overlap rollout decode with response-independent prefixes
→ wait for response and prefix boundaries
→ run suffix scoring / loss / backward
→ wait until every reader of theta_k has quiesced
→ update and publish theta_(k+1)
```

这不是 asynchronous RL，也没有用 stale policy 换吞吐。正确性来自三个显式 barrier：重叠区间内快照只读，
suffix 只在 response 与 boundary state 都 ready 后启动，optimizer 只在旧快照的全部 reader 退出后提交。可隐藏
的时间上限由 Decode window、prefix work 与 interference 共同决定；Aggregate utilization 上升但 Decode 被
拖慢时，关键路径未必缩短。

重排还会延长跨 phase state lifetime。Rollout KV、prefix boundary、training activation、weights 与 optimizer
state 若同时常驻，可能让原来可顺序复用的 HBM 失效。Runtime 因而需要按 producer、consumer 与 last-use 管理
residency：保留 latency-critical boundary，offload 或 recompute bulky training state，在安全 barrier 后释放
phase-local buffers，并用分块 update 限制 FP32 optimizer working set。稳定虚拟地址或跨进程 alias 可以减少
Runtime object 重建，但 page mapping、IPC lifetime 与 layout compatibility 也随之成为正确性状态。

Training 与 rollout 还可能偏好不同 TP degree。强制同一 TP 简化 sharing，却可能让训练放不下或让逐 token
Decode 多付 collective；复制完整 actor 则增加 HBM 和每次更新后的转换。一条条件分支是让 layout-compatible
tensors 共享物理存储，只重建不兼容 layout。它获得 phase-specific parallelism，也新增 shard mapping、alias
validation、snapshot publication 与 failure recovery。输入 prefix 较短、Decode 没有可用 spatial slack、host
offload 成本高或独立 GPU pools 足够时，原来的串行 colocation / disaggregation 仍更稳健。

各阶段的布局确实不同，就要把函数之间的传输纳入同一个执行计划。以[模型函数图的受限实现](https://arxiv.org/html/2406.14088v1#S6)为例，生成、打分与训练各用自己的并行布局。传权重时先按共同层匹配 Pipeline Stage，参数在 TP 维切分，DP 侧持有副本或分担传输；传生成结果时，样本沿 DP 分片，在同一 TP 组内复制。读取者可在本设备通过别名读取同版本的常驻状态时，可以省去搬运，其余情况要按真实读者布局与驻留安排传输和就绪检查。移动参数不转移 optimizer 对训练状态的更新责任；临时缓冲、新旧布局共存、重分片和通信都占关键路径或显存。论文的 LLaMA-2、8–128 张 A100 对照和另列的模拟都依赖给定训练图与资源，布局收益抵不过搬运时保留已验证的静态放置。<!-- source-family:SF-2024-ARXIV-2406-14088 -->

Rollplex 在 Qwen2.5-VL-32B、32×H800、指定 GRPO、长度与 batch contract 上为这条路线提供实验性证据；它
证明的是依赖允许的重排在该 workload 可行，不证明所有 RLHF、模型、硬件或生产故障条件都会获得同样收益。

当rollout还要运行simulator时，资源计划必须把环境推进、视觉渲染、动作生成与learner更新分别计量，不能继承纯文本生成的固定比例：CPU环境与GPU环境、单步动作与action chunk会改变瓶颈，因此colocated、分离与pipeline应在同一环境语义下比较。[RLinf-VLA的受限对照](https://arxiv.org/html/2510.06710v1#S5)中，某GPU环境的两级流水收益不能移给模拟耗时占优的chunk模型，CPU环境又可由合置更好；整体baseline改进还混入vectorization、重复logprob和通信变化。环境reset、跨episode chunk的有效action mask与success_once/at_end须进入trajectory身份，不能为吞吐静默删等待或改终点，再把差额叫同任务训练更快。全部render/reset、状态搬运/offload、LoRA与更新、重配及独立质量回归都计费；一epoch的frames/墙钟不等time-to-quality，少量实机成功也不是安全。资源比、episode语义或净质量费用失配时，保原合置/静态分配和已验reset协议，不由高GPU利用率批准收敛等价、全模拟器兼容和生产扩展。<!-- source-family:SF-2025-ARXIV-2510-06710 -->

### Agentic RL 的弹性单位是可恢复 Rollout

同步训练按固定 rank 划分工作时，长尾 trajectory 会让大量设备等待。Agentic RL 可以依据 rollout readiness、可恢复状态与有效样本 goodput 动态分配 rank，但调度器必须保留 policy version、采样概率和 staleness 边界，否则“更高利用率”会改变 on-policy 语义。弹性伸缩解决的是等待与故障恢复，不会自动解决奖励偏差；旧的同步批次在严格同策略、短轨迹场景仍更容易验证。
<!-- source-family: arxiv:2608.10402v1; semantic-body-binding: elastic-rank-allocation-by-recoverable-rollout-state -->

允许 rollout 与更新并行后，还须分开限制积压与限制单条轨迹的年龄。[AReaL](https://arxiv.org/html/2505.24298v1#S5.SS1)按累计已生成样本折算批次，限制其与训练版本的差来约束生产超前；这不是批内平均年龄。[RollArt](https://arxiv.org/html/2512.22560v1#S5.SS3)在样本缓冲中以启动版本与当前 actor 的版本差约束单条轨迹，超界时中止未完轨迹或拒收过期样本。跨集群发布可与在途轨迹重叠，但 rollout 侧切换仍需暂停、装载权重并重算继续生成所需的 KV；这不改写已生成动作的行为版本。过期拒绝和冗余轨迹提前停止都会改变样本组成，年龄门不等于重要性校正。长尾差异不大、弃样或重算昂贵、质量回归不合格时，保留更严边界或同步批次；步时下降不能代替达到同等质量的时间。<!-- source-family:SF-2025-ARXIV-2512-22560 -->

资源已能同卡并发时，仍应把 learner 完成更新与 rollout 获得新策略分成两个事件。[CTRL 的受限分支](https://arxiv.org/html/2611.27119v1#S3.SS3)让 host 保存不可变策略版本及在途租约，learner 只在 GPU 维护有界 layer 窗口；等待期间 rollout 仍用已发布的版本；发布后未完请求用新版本重做 prefill，已生成 token、log-prob 与最早 behavior 版本不改。消费侧按有序轨迹中实际用过的最早 behavior 版本检查年龄，发布侧则在下一版本会使待完成 cohort 达到发布侧的派发跨度阈值时等待，等待期间也不再放入新 cohort。这与每轮训练做完立即覆盖，或只限制队列里的样本条数不同。额外 host 权重、跨总线搬运、SM 争用与发布等待可能吃掉重叠；零陈旧容忍时须先排空再发布。作者的同 learner 并行对照不等同最终收敛验证；模型驻留或发布时限不合时，仍用分相位运行或独立池，不把同卡利用率当作同策略训练保证。<!-- source-family:SF-2026-ARXIV-2611-27119 -->

#### RL Phase 资源可以成为弹性函数，但训练语义不能随实例伸缩

为 rollout、reward 和 learner 长期保留固定服务，在负载稳定且模型常驻成本可接受时最容易保证版本一致；RLHF 的阶段性 burst 会让大量 actor 在更新阶段闲置，而冷启动又可能把 serverless 节省变成新的 critical path。一个弹性分支将 actor/rollout 封装为可预热、可扩缩的执行单元，用共享 prompt 的 deduplicated Prefill 降低重复工作，并按成本与 locality 调整 actor 数量和 placement。orchestrator 拥有实例生命周期，data plane 必须为每条 trajectory 保留 policy、prompt-prefix、environment/reward 和 actor revision，learner 仍只接纳满足 freshness 与 objective contract 的样本。

弹性化降低空闲资源，却增加 cold/prewarm prediction、image/model loading、remote state、重复执行、函数配额和 prefix-sharing identity；按成本扩容还可能改变 domain/sample mixture。持续高负载、checkpoint 很大、网络隔离严格或 prewarm miss 频繁时，常驻 actor pool 仍更可验证。吞吐收益必须扣除启动、Prefill、数据传输和 staleness rejection，并在 scale event 后重新检查训练分布，而不能把基础设施利用率当作收敛证明。

<!-- SF-2026-ARXIV-2602-22718 -->

类似地，long-tail rollout bubble 可以暂借给 speculative rollout，但 draft trajectory 不能直接取得训练权威。只有在 current policy/version verification 后，结果才进入 learner；验证失败必须丢弃或重新生成。这个分支用闲置算力换更高 rollout overlap，同时增加 draft state、校验计算和无效工作；严格 on-policy 或 bubble 很小时，同步 rollout 仍更清楚。[受限证据：arXiv:2605.08862v1]

<!-- source-family:SF-2026-ARXIV-2605-08862 -->

常驻 generation pool 内部也有不同时间尺度：一波请求开始时适合高吞吐的并行配置，尾部只剩少量长请求时，原配置可能放大 straggler。受限分支用剩余工作分布和可见进度规划 parallel mode，显式计入 weight remapping、KV 搬运或重算成本；短周期的 queue、服务率和 KV headroom 只用于拥塞排序与迁移可行性，不是逐请求长度 oracle。新布局节省的 makespan 必须抵扣重配置成本，并保持 policy/trajectory 身份；headroom 不够、估计不稳或迁移收益消失时，静态 pool 与较保守的请求调度仍合理。<!-- source-family:SF-2026-ARXIV-2601-01209 -->

MoE rollout还须把本地请求完成与worker可以释放分开：某rank虽然已没有待生成token，它持有的专家仍可能被其他长回复调用，直接退出会改变剩余请求的可执行算子。一个条件分支先准备当前policy版本的resident expert副本，再同时核实际完成quorum、survivor的全expert可达性与KV容量，满足后才切换通信组并释放rank；预测失准只延迟或跳过切换，不丢未完成请求。冗余专家本身会挤占KV，group创建、sidecar借用、全world恢复及新权重同步也都计费。应分别比较完整rollout吞吐与occupied rank-time效率，不能由某段idle消失推最终训练更省或reward保持；缺专家、容量或恢复条件时保原固定EP组。[06984 §3–6](https://arxiv.org/html/2611.06984v1)
<!-- source-family:SF-2026-ARXIV-2611-06984 -->

阶段内的并行配置与阶段间的数据交付还可以分开控制：启动时按context范围测不同rollout TP的吞吐，后续依据已见平均长度选择下一次配置；对无全局聚合依赖的reference logprob，再按目标worker的layout从producer直接分发，而不先回单一controller聚齐重切。[EARL的受限实现](https://arxiv.org/html/2510.05943v1#S3)只把动态并行落实在rollout、把直接dispatcher测在该类logprob，不能顺推training已联合优化、reward/advantage都不聚合或异步replay已经可用。平均context落桶不约束长尾峰值，TP切换仍须支付权重/KV重配、同步与profile更新，并保持trajectory和tensor身份。原TCP局部传输倍率不等训练端到端倍率；profile、buffer/网络、全部experience/update和质量回归都计费。长度漂移、依赖或净收益失配时，保静态TP、合法长度预算与原聚合路径，不由取消controller中转批准无限context、一致性或稳定训练。

<!-- source-family:SF-2025-ARXIV-2510-05943 -->

并行模式的改变还可提出阶段级 fabric intent：Train 的跨域 collective、Gen 的局部通信和周期 weight sync 不必长期共用最坏情况的带宽布局。混合电/光分支让低延迟电网络始终承载细粒度通信，只在预计 slack 大于光路切换与 traffic-steering 的完整开销、端口和带宽约束通过时，在 safe point 提交下一 circuit plan；规划不可行或错过 deadline 就保留旧 plan/电路径。Gen 的短 kernel 因而宜用部署边界的较粗调整，而不逐 token 改光路。Profile 缓存、预测漂移、重配置延迟和控制面新增成本均需验收；原证据的 H800 实体测试只验证 compute scheduler，RFabric 的大规模结果是 RLSim 仿真，不能合成物理光网络或生产故障恢复保证。

### Hybrid-attention Rollout Tree 需要联合管理多种状态

RL rollout 同时使用 attention prefix、recurrent state、MoE routing 与多分支采样时，调度对象不再只是 token 数。runtime 要共同拥有 prefix compression、state handoff / replay、microbatch、DP slot 和同一 prompt 下的语义 multiplicity，才能避免错误复用或重复计算。联合规划可提高吞吐，但作者 speedup 只属于特定 workload；任何跨设备迁移都必须验证 state identity 与 step sealing。
<!-- source-family: arxiv:2608.28158v1; semantic-body-binding: hybrid-rollout-tree-state-scheduling -->

### Training-time Prefix Sharing 需要不可变更新视图

Agent RL 的 rollout 常形成共享 system prompt、repository state 或任务前缀的树。逐 trajectory 独立执行 update
forward 最容易证明正确，在树很小、prefix 短或 policy freshness 经常变化时仍合理；当共享前缀占主导，update
阶段会重复 materialize 相同 KV/activation，成为新的吞吐与显存瓶颈。

共享还必须区分 prompt prefix 与 response-derived state。前者要求策略版本、分词与位置、掩码、适配器以及影响前缀计算的随机状态相容；后者携带每条 trajectory 的 action、reward、advantage 与 loss mask，不能因为 token 前缀相同就合并 gradient owner。

设共享前缀产生激活 `h`，两条后续轨迹的损失按 `L=(L₁+L₂)/2` 合并。若在某个分量上两条路径分别传回 3 和 −1，那么送入前缀反传的是 `(3−1)/2=1`。前缀本身即使没有直接损失，仍会收到这份梯度。照搬推理缓存、把 `h` 从图上断开，会丢掉这一路更新；只保留先结束的分支，也漏掉了另一条轨迹。若原目标要求每条前缀独立做 dropout，一份共享随机掩码还会改变联合采样，不能直接视为同一次计算。

可实现路径是让 prefix cache 只物化共同 forward state，suffix 仍按 trajectory 保持独立 attribution，并在 backward 前验证因果依赖：

```text
shared prompt identity
→ one immutable prefix materialization
→ per-trajectory response state
→ causal loss masks and gradient ownership
→ aggregated optimizer update
```

它用 cache metadata、细粒度调度和更复杂 backward 依赖换去重复计算；共享率低、response 很长或 update view 经常改变时，逐 trajectory forward 仍更可靠。任何加速都必须绑定 rollout 数、prefix/response 长度、kernel、并行策略与 backward 成本，不能把 inference KV reuse 的收益直接外推到训练。

<!-- source-family:SF-2026-ARXIV-2605-15422 -->

共享的前提不是“字符串相同”，而是同一 optimizer update 内所有消费者看到同一不可变 policy/data view：

```text
(policy revision, tokenizer, prefix tokens, position/mask, adapter, update epoch)
→ immutable prefix identity
→ one prefix computation and cache owner
→ fine-grained suffix scheduling
→ per-trajectory loss / gradient attribution
```

Prefix cache manager 只拥有物化与生命周期，不能改变样本权重、loss mask 或 gradient owner。它用更高的
reuse 换取 cache metadata、跨 worker placement、eviction 与 straggler state；树形共享弱、长 suffix 主导或
update view 频繁变化时，独立 forward 仍更简单。任何吞吐数字都必须绑定 Agent workload、共享率、GPU/
interconnect、序列长度和并行策略，不能当作普通 pretraining 的通用增益。

当同一更新中的共同prefix跨多个suffix microbatch重复执行时，还可把复用提升到训练schedule：先保留一次prefix forward graph，让各suffix只读prefix K/V并累积其gK/gV，最后把梯度注入同一prefix graph做一次backward。它成立于固定token、mask、position、参数及forward trace；有prefix loss还须累积直接adjoint。MoE的物理prefix只算一次，不表示router统计也只计一次：token-local确定性路由须按baseline reduction scope保留逻辑重复数；capacity、drop或batch-coupled assignment则可能让相同prefix走不同expert，不能直接宣称等价。Dormant activation offload换来CPU驻留、传输、hooks与prefetch headroom责任；短prefix/小group、compile路径与同步开销可使其反慢，故保留独立trajectory基线，并分别核optimizer update一致性、HBM与完整step成本，不把frozen actor replay当闭环RL收益。 [必要推导与反侧](https://arxiv.org/html/2606.01143v1#S3) <!-- source-family:SF-2026-ARXIV-2606-01143 -->

### Agent RL 从 Trainer 中心演进为版本化 Dataflow

单一 trainer loop 在算法固定、rollout 与 update 同域时最容易保持顺序；多 policy、异构 rollout、跨地域 worker 和可组合数据算法会让每个扩展都修改中心控制器。Dataflow runtime 可以把 rollout service、replay/transform、trainer、evaluator 与 weight transfer 表达为版本化组件和边，调度器只移动已声明状态：

```text
policy revision
→ rollout service → typed trajectory stream
→ transform / filter / advantage
→ trainer update
→ versioned weight publication
```

它用更强组合性和弹性换取背压、版本错配、跨域传输和恢复复杂度。Runtime 拥有 placement 与传输，不得改变 reward、sample weight 或 objective；拓扑简单、同步边界严格时，trainer-centered loop 仍更可验证。

<!-- source-family:SF-2026-ARXIV-2605-15565 -->

同步 RL 也能按样本的实际依赖减少阶段等待。若 reward、reference 和 value 的前向计算只读同轮内已完成的样本，进入解码尾部后可把未完成序列集中到少数实例，用腾出的 GPU 提前给同轮已完成的样本打分和估值。训练更新的 mini-batch 仍须从整轮样本中抽取，保留同步边界。[RLHFuse v1 §4 与 Fig.5](https://arxiv.org/html/2409.13221v1#S4)在确定尾部迁移时机时比较剩余解码量、搬运 KV 与传 token 后重做 Prefill 的代价。GPU 改派还要计入权重和布局切换。下游需要全组数据、目标实例显存不足，或迁移和切换耗尽重叠收益时，可保留原串行阶段。<!-- source-family:SF-2024-ARXIV-2409-13221 -->

把 rollout 暴露为独立服务后，trainer 收到的不能只是可重新分词的最终文本。可让初始化、生成与评价各由独立 worker pool 消费明确的阶段结果，生成侧保留原 prompt/response token IDs、逐 token log-probabilities 和已有 assistant turns；新的环境消息另行编码，再以这份原始轨迹表示交给 learner。它把资源阶段的排队与训练样本的语法身份分开，避免文本往返改变采样序列；但 token 一致仍不等于 policy revision、mask 或 log-probability 口径一致，模型后端换代和跨迭代续做必须另验旧 prefix 与新 policy 能否共同采用。<!-- source-family:SF-2026-ARXIV-2603-18815 -->

<a id="rl-stage-consumption-layout"></a>

轨迹身份不变，不等于下游可以按上游的切片直接读。若上下游在已验证的同一节点映射上消费相同的样本切片，本地共享内存可以避免跨节点重分片；只看两边的 DP 数值相等，不能确认 rank、样本与节点仍对应。[DistFlow 的阶段数据缓冲](https://arxiv.org/html/2507.13833v1#S6.SS2)在其受测布局下使用本地快路径；DP 从 2 变 4 的示例里，同一批 64 条样本改由四个 rank 各消费 16 条，节点缓冲区通过分片、all-to-all 和拼接交付新布局。工程上还要在读之前确认对应迭代的切片已就绪，在覆盖缓冲区之前确认旧消费者已读完；这是消费与回收约束，不是论文已验证的故障恢复协议。原有集中转发或显式同步在拓扑简单、布局未证或搬运收益不足时仍更易核验；改变的是数据交付，不是 Planner、阶段依赖、policy 身份或训练目标。<!-- source-family:SF-2025-ARXIV-2507-13833 -->

这种边界新增阶段 queue、镜像/工具状态、结果序列化和取消清理成本。[受限 ProRL Agent 实现说明](https://arxiv.org/html/2603.18815v1)把 timeout 只累计在活跃阶段，不能把排队除外后的 execution time 当端到端 deadline；错误结果能够返回也不取得训练资格，取消请求亦不证所有容器或副作用已回收。局部工具与负载对照只支持所测配置，不能把 RL 总分提升归因接口、或由 rootless 签发生产隔离。完整初始化、推理、工具、评价与等待均记账；阶段产物、policy 身份或清理无法确认时，保留同步 trainer loop、固定后端与原 token 轨迹，丢弃不合格结果，而不是让更高吞吐覆盖样本一致性。

当 Agent rollout 在模型生成与长尾 tool wait 之间反复切换时，step-level FIFO 只看当前可运行 token，无法解释一条 trajectory 何时结束、应放在哪个 worker，也无法阻止少量长尾轨迹拖住整轮同步。更细的控制面把 trajectory context、tool frontier、已生成 token、policy revision 和预测剩余工作视为一份可迁移状态，再联合决定何时继续、在哪里恢复以及给谁更高优先级：

```text
versioned trajectory + current tool frontier
→ progressively estimate remaining model / tool work
→ choose queue priority and rollout placement
→ resume model or wait for external result
→ publish completed trajectory to the trainer barrier
```

Scheduler 只拥有 rollout execution order 与 placement，不能改变 action、reward 或 policy semantics。它可以缩短同步批次被长尾轨迹占据的时间，却增加 prediction drift、context migration、fairness、stale policy 和 tool-result cancellation；短轨迹、工具调用少或严格 FIFO 更重要时，普通 worker queue 仍更清楚。`arXiv:2603.28101v1` 的证据只覆盖 §4、§7.1 与 §8 所披露的 Agentic RL rollout 系统和实验，不证明任意工具分布、集群或训练同步策略都有相同收益。<!-- source-family:SF-2026-ARXIV-2603-28101 -->

剩余工作也可在工具返回后从历史条件分布读取，而不只按当前 token 长度升级队列：以同一 prompt 的有序工具类型、返回大小类别和成功/失败状态索引 prefix tree，每个节点保存到轨迹结束的总剩余长度；只有其均值与 P90 指向同一 TP bucket 才迁移，未见分支回到父节点统计，不一致则留在当前 bucket。[受限工具返回调度](https://arxiv.org/html/2606.03077v1#S5)据此改变的是何时信任经验估计，并未让返回事件成为未来长度的确定因果证明。它预先对训练 corpus 生成轨迹并持续更新历史，查表便宜不等零制备费或新 prompt 已覆盖；KV offload、CPU reshard、跨节点传输/重算与 profile、计划和质量回归均需计费。历史稀疏、policy/布局漂移或净迁移收益不足时，应保留当前 bucket、固定 pool 与原 queue/freshness gate，不由较高 routing accuracy 签发无偏训练、恢复等价或线上 SLO。<!-- source-family:SF-LIBRA-AGENTIC-RL -->

长尾也可以从训练组的产生规则处理，而不只移动既定 trajectory 的执行位置：同一 prompt 先生成冗余候选，再选多数短路径和少数有效长路径组成 GRPO 组，用历史长度差异提出各 prompt 的冗余预算；预算饱和时可改成只收最先完成的有效路径并取消剩余候选。[DARTS 的受限分支](https://arxiv.org/html/2605.30859v1)因此改变采样人口与组内 reward baseline，不是保持原分布的纯 runtime 调度。长度 variance 不是校准 uncertainty，保留少量长解也不证明所有必要深度都被保存，固定长度或极稀疏 reward 可能无益。Token streaming 可先做增量 forward，但 reward 与 backward 仍等完整轨迹；冗余/弃选和已取消前缀、profile/历史状态、KV 与完整训练都计费。代理、质量或净预算失配时，保留原采样组、prompt-level 调度与普通 sample streaming，不让较短 rollout 或有限平均准确率批准无偏更新与通用提速。<!-- source-family:SF-2026-ARXIV-2605-30859 -->

若系统已按完成组数同步更新，与其把「不值得继续」直接解释成永久丢弃，不如给未定的组一个有界恢复路径。[ARC 的同步 rollout 对照](https://arxiv.org/html/2611.29156v1#S3)先按已见奖励与剩余生成成本决定是否继续，用新组补空位，对可能有价值的暂停组保留恢复位置。收益要按真正进入更新的组计算，同时核对 accepted population：所测 math 负载中，只做提前停止会改变进入训练的回复长度分布；有界恢复减小了这种偏移，却不保证保留了所有学习信号。暂停组跨过策略发布时，样本需记录行为版本，若保留旧策略生成的部分前缀，则屏蔽该前缀的策略梯度；线上实验未实际遇到这种陈旧部分前缀，作者只以单元测试覆盖该路径，已完成样本也可能来自旧策略。暂停队列、恢复次数、重算和跨版本样本都进入账本。校准不足或必须严格同一行为策略时，保留整组完成的同步基线。<!-- source-family:SF-2026-ARXIV-2611-29156 -->

### Long-context RL 先证明 State Lifetime，再证明 Gradient Boundary

把多百万 token 的 prompt、scratch reasoning、response 与完整 backward graph 同时留在 HBM，最直接也最容易验证；固定 accelerator budget 下容量不再允许时，系统必须先区分哪些状态需要梯度、哪些只需在 response 时恢复、哪些可以在生成后丢弃。

一种 replay/offload 路线在 prompt prefill 结束时捕获 boundary state，把不进入 objective 的 scratch 当作 disposable state，将长 prompt page 化并 offload，在 response ready 后只重放 objective 所需 suffix，再由 context/expert parallel owners 完成 backward。证明顺序必须分层：`allocation fits → restored forward state matches → response loss matches → every required gradient path exists → distributed update commits`。前两层只证明存储可行，不能替代 dK/dV、global attention 或 CP/EP collective 的梯度审计。

收益是固定 GPU 下延长 context，代价是 host/storage bandwidth、page identity、replay time、failure recovery 与更长 state lifetime。短 prompt、足够 HBM 或无法证明 gradient boundary 时，完整常驻 graph 仍更可靠。LongStraw 的 Qwen/GLM、8/32×H20 receipt 支持部分容量与 replay contract；论文明确未闭合的 Qwen CP dK/dV 和 GLM global DSA/CP gradient semantics 必须保留为边界。

反过来，若生成和更新共用可微执行路径、optimizer step 前 policy 不变，重复前向也未必必要。对使用终局 advantage 的 diffusion trajectory-logprob objective，可保留选定 denoising steps 的 graph，等 reward 到达再 backward；也可先以单位 advantage backward、释放 activation，保存每条轨迹的临时梯度。设轨迹 $i$ 的临时梯度为 $G_i$、终局权重为 $A_i$，真正需要的是 $\sum_i A_iG_i$，不是对已混合的 $\sum_iG_i$ 乘一个共同权重。因此必须先逐样本校正，再 reduce-scatter；同 prompt 的跨 rank 布局只是在分摊状态，不是让不同生成共享同一份激活。

前者的显存随保留步数增长，后者转而保存完整的样本梯度，micro-batch 增大也会 OOM。实数算术下的重排等价不保证低精度逐位一致；policy 已更新后再复用旧 rollout、生成与训练 backend 不同，或 objective 不使用这类 transition log-probability 时，都不能直接采用该优化。原来的 no-grad rollout 加更新期重算因此仍有明确成立区间。[LeanGRPO 的机制、消融与适用边界](https://arxiv.org/html/2609.03528v1)

## 降低同步频率：先定义局部更新，再定义聚合

前面的重排尽量保持同一参数快照，只提前执行已经具备依赖的工作。Local update 则跨过另一条边界：worker 先改变自己的参数，后续梯度在不同位置求值，最后再合并，因而不能只用“少了几次 AllReduce”描述它。

以无 momentum 的 SGD 为说明，令 `w_r` 是预先声明且和为 1 的 worker 权重，`H` 是本地步数，`eta_in` 和 `eta_out` 分别是内外步长。各 worker 从共同 `theta` 开始：

```text
theta_r^(0) = theta
theta_r^(h+1) = theta_r^(h) - eta_in * g_r(theta_r^(h))
delta = sum_r w_r * (theta_r^(H) - theta)
theta_next = theta + eta_out * delta
```

当 `H=1`、`eta_out=1` 时，这回到同一参数点的加权梯度更新；`H>1` 时，后续梯度通常已经偏离共同起点，平均末态不能自动复原同步轨迹。更少等待换来了 drift、内外 optimizer history 和参与权重问题；下列分支分别处理这些问题，而不是彼此可叠加的免费开关。公式只解释这条 SGD 分解，不替任一带 momentum、adaptive state 或局部 surrogate 的论文证明等价。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20866:start -->
异构 worker 还会打破“每个 rank 做相同步数、再同步完整更新”的默认节奏。Local SGD 分支可以让不同 worker
执行不同数量的 local steps，只通信稀疏坐标，并让优化与传输重叠；它用较少同步等待换取 model staleness、坐标
选择偏差和更复杂的收敛条件。worker step count、sparsifier、residual/error-feedback、通信中的 update revision 与
聚合顺序必须成为 checkpoint lineage。论文实验不证明任意大模型或拓扑都受益；漂移、稀疏误差或恢复复杂度
超过收益时，应回退同步 dense collective 或有界 local steps。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20866:end -->

如果每个本地副本本身也已分片，低频同步不必先把完整模型搬进一个慢同步组。[EDiT 的受限分支](https://arxiv.org/html/2412.07210v1#S3.SS1)将快域内的模型分片组与跨域同步组分开：到外层同步步，先在各副本的同一分片之间聚合当前模块，再由本地组 AllGather 出该模块供前向；可在当前模块计算时开始下一模块的外同步。反向仍要按本地分片组重新收集参数、归约并分发梯度；论文 warmup 还会同步跨组梯度。它移动的是外同步的位置与可重叠时段，并未取消传输、反向或外层优化状态。

应分别核同步组的分片布局和版本、前向模块消费正确性及未被遮住的等待。参数更新惩罚规则和异步服务端是另一组变量，整体结果不能全归到预取，也不能视为复原逐步同步的参数轨迹。链路快、模块前向太短或聚合顺序难以恢复时，仍可保留批量同步、较短本地间隔或同步分片训练。<!-- source-family:SF-2024-ARXIV-2412-07210 -->

按block更新时，重叠还可让本轮计算与前轮通信并行：本地先保留自己对前一block的更新，聚合到达后再以“全局delta减本地delta”替换其临时贡献，结束时排空最后一份待聚合更新。[ParaBlock的受限设计](https://arxiv.org/html/2511.19959v1#S4)因此增加pending block、delta身份和校正次序，而不是简单把同步点删除；这一替换须与本轮更新正确合成，连续选中同一block时，不能照抄从旧状态二次赋值而覆盖当前delta，原伪代码的重叠/索引与收尾口径不作为已验可执行配方。checkpoint共同保存这些状态是由协议推出的工程要求，并非论文已实现故障恢复。校正某block不使已在stale状态求出的梯度变成同步SGD，局部SGD分析也不能自动覆盖实际AdamW或任意部分参与；低带宽/计算不足时仍有等待，更长延迟会损质量。双线程、待更新驻留、全部通信/收尾、调参与独立质量回归都付费；覆盖、顺序或净收益不合时，缩短延迟、排空后再切换或保同步block更新，不由相同渐近rate批准相同轨迹、隐私或任意网络无损加速。<!-- source-family:SF-2025-ARXIV-2511-19959 -->

聚合式还要分清 base 与增量各自的分母。若各节点从同一 base 出发，先平均 base、却对本轮 delta 求和，便不是普通参数平均：在相同局部更新下，总增量是 delta 平均的参与数倍。把额外系数随参与数调整，可以抵销或改变这份有效步长；更快若干轮不能独立证明聚合方式提供了额外信息。应共同记录 base revision、真正参与者、delta 的累计区间与归一系数，并另验重复/漏交、参与变化及切回完整参数平均的状态边界。<!-- source-family:SF-2025-ARXIV-2512-01549 -->

[Delta Sum 的受限证据](https://arxiv.org/html/2512.01549v1#S4)是在一台 CPU 主机模拟节点的小型 MNIST 训练，不把进程数当真实多机、通信外推当网络测量，sleep 协调也不认证任意异步和故障收敛。手设系数、主机饱和及末期切回模型平均都限制归因；全部本地训练、base/delta/优化器驻留、交换与重复处理、调参及真实网络/质量回归仍计费。参与、身份或有效步长不稳时，保原归一平均、较短同步周期与已验恢复，不由更陡 loss 曲线、delta 更小或仿真轮数批准同轨迹、普遍规模律和容错净速。

即使所有worker按同步round聚合，outer optimizer也不应独立于本地更新调参：每个worker从共同参数出发执行H步inner更新，聚合位移再由outer步长缩放，因此inner步长、H与outer步长共同决定一次round的移动和噪声；增加outer momentum还引入须共同恢复的历史状态。[受限理论与语言模型实验](https://arxiv.org/html/2509.10439v1#S3)提示outer放大有时能补过小inner步长，却不是修复过大本地步长的通行证；凸、同分布无偏有限方差SGD的条件也不能直接认证非凸AdamW或异构数据。实际大H下高outer步长可退化，增replica的计算效率会平台化，schedule-free仍需搜索。应把inner/outer参数、local间隔、局部moments、聚合与数据身份一起冻结，联合比较同质量下全部训练、调参与同步费用；通信轮数或FLOPs下降不等墙钟净加速，漂移或调参收益不合时保留较短local间隔、同步平均与原已验证optimizer，不只恢复全局权重便续跑。

<!-- source-family:SF-2025-ARXIV-2509-10439 -->

低频同步方案的收益应先拆开：保留局部步数和内外两层优化，只用一个副本检查无跨副本通信时的两层更新，再增加副本比较实际质量与运行费用。不同配置各自选优，损失差不能单归于外层优化或通信。即使训练 token 总数相同，更大全局 batch 也意味着更少串行更新，原先选出的内外超参或适用的副本数不能直接迁移。[受限 DiLoCo 对照](https://arxiv.org/html/2503.09799v1#S4)中，一些较大模型可在同 token 下容忍更大 batch，但四副本仍可能比原 DP 的验证损失高；跨站墙钟是模型，不是实测。把质量、训练 token、设备数、调参和真实同步全费放在同一对照中，失配时保原 DP、较少副本或缩短同步间隔，不把少同步轮数直接换成同质量净加速。 <!-- source-family:SF-2025-ARXIV-2503-09799 -->

<a id="sparselo-co-outer-momentum"></a>

有损的外同步还可能让本地残差承担一部分原由 outer momentum 提供的历史方向。各 replica 将本地误差记忆与本轮参数位移合入发送候选，只对各块保留的少量坐标发送低位近似，再按最终实际发送的量化值扣账。[SparseLoCo 的受限对照](https://arxiv.org/html/2508.15706v1#S3.SS3) 把本地外动量、删去其大坐标但仍密传、以及实际稀疏发送分开。方向近似不等于全局动量的代数替代，过稀或接近密传也可退步。同一密度下再叠全局 Nesterov 反而损失质量；方向冲突只是作者解释，是否叠加仍须与误差记忆、同步间隔联合验收。索引与压缩尺度、残差恢复、聚合后支持并集、编解码及达到同质量的完整训练时间都计费。拓扑、恢复身份或质量预算不合时，保留原 dense 同步、原 outer optimizer 或较保守的压缩，不从单消息大小推出实际网络净速。<!-- source-family:SF-2025-ARXIV-2508-15706 -->

本地间隔还会改变inner optimizer的记忆尺度，而不只改变outer聚合强度：EMA经过K步后，共享旧状态的系数变为β^K，原同步训练合适的快moment可能在下次同步前已基本遗忘。[MT-DAO的受限分支](https://arxiv.org/html/2510.05361v1#S2)把慢moment与快moment或当前gradient混合，分别保存参数、一阶与二阶状态的同步时钟；慢项保方向，快项补响应，不能只把β推近1便期待稳定。其SGDM理论受光滑、噪声、异质性、概率同步及步长条件约束，不直接认证实验ADOPT或任意跨地域训练；少moment的内存性质也不属于所有多moment配置。应共同恢复moments、混合权重、local步数与聚合版本，在同质量下比较调参、训练和同步全费；实测Ethernet与不含重叠的带宽估时分别报告。数据漂移、步长/质量或总成本失配时，保留较短local间隔、原optimizer与同步DDP，不由高cosine、少通信或强于较弱baseline批准普遍收敛和净加速。

<!-- source-family:SF-2025-ARXIV-2510-05361 -->

跨轮共享自适应统计时，还可以压缩二阶状态的交接，而不压缩本地每步的完整向量：各client在本地累积逐坐标v，轮末按共同parameter-block布局求均值并上传，server聚合这些block统计，再按相同布局展开给下一轮初始化；一阶moment则另按每轮归零的规则处理。[FedAdamW的受限状态接口](https://arxiv.org/html/2510.27486v1)因此把本地精细状态、上行摘要与跨轮初值分成三个对象，不证明block内曲率完全相同或完整AdamW行为无损。Block边界/大小、参与人口、v初始化/展开、bias-correction时钟、model base与另行广播的global方向须共同保存，数据或参数布局变化不能只恢复权重便续跑。打印的decay更新在正系数下反而扩张，理论算法又与实际local/global混合和moment配置不同，故此处不补完整更新recipe，也不借收敛/PAC名称批准实际联邦训练的泛化或任意异质稳定性。额外v上行从d压到B不等全round只有O(B)：modeldelta仍为d，下行还可能含model与global方向的两个dense向量，应按真实序列化/复用核全双向字节。全部本地训练、分块/状态处理、上下行/重传、调参与独立各端和全局回归均付费，少通信轮数不等同质量下墙钟净快，部分修正强度仍反退。状态、时钟或净质量费用失配时，保完整moment同步、原本地/中心optimizer与较短local间隔，不由摘要小、未传原数据或有限均分批准无损自适应、隐私与普遍扩展。
<!-- source-family:SF-2025-ARXIV-2510-27486 -->

从全同步训练切到低频全局同步时，还须管理切换瞬间的优化器历史，而不只选择周期。可先保持全局 DP 的 AdamW 路径，同时按未来 outer interval 累积模型差分的 momentum、暂不把它用于更新；切换后再用这份预热历史和逐段动量/outer learning-rate 调度，减缓重新起步的失稳。组内梯度通信与同 TP shard 的跨组模型同步应分别映射到快慢链路，不能把减少全局通信叫作原 AdamW 轨迹等价。[Pier 的受限对照](https://arxiv.org/html/2511.17849v1#S4)支持这条过渡分支，但同 token 下扩大 global batch 仍会损质量，额外旧参数和 outer moment 也要驻留或经 CPU 搬运。其完整 GPT2 质量实验与2000步后投影全程的时间估计是两层证据，不能拼成任意7B/拓扑都已测的无损加速。预热、调参、存储/全部同步和重配后质量回归均计费；切换不稳、网络或预算失配时，缩短 outer interval、重校调度或保全局同步，不由较少 collective 直接批准全程训练收益。<!-- source-family:SF-2025-ARXIV-2511-17849 -->

少做通信并不允许任意交换本地优化器与共识更新的顺序。一个受限分支在每轮先以固定校正量完成Q次local gradient steps，再平均本轮随机梯度、更新一次momentum，并让tracking变量和邻居交换后的校正量继续跟踪该momentum；配合带辅助记忆的加速共识。若改成每个local step都先更新momentum再平均，就会改变梯度的时间权重，不能继承原来抑制噪声的系数和收敛界。因此local step、momentum、tracking/correction和共识辅助状态是同一更新协议的组成，不是几个可独立打开的加速开关。

[LMT精确v1](https://arxiv.org/html/2510.24155v1)在无偏有界方差梯度、smooth目标、连通无向图及对称PSD双随机mixing等条件下支持这条算法分支；一般非凸结论考察stationarity，另加PL的分支考察function gap，步长、动量、初始误差和local步数条件必须分别满足，不能将任意网络/任意Q都称双最优。后续v4保留了此处采用的更新顺序，但已改写复杂度比较并补充下界，不能把v1的最优性宣传当最新结论。其50/100节点ring上的logistic实验不是LLM训练或实机通信加速。更少通信轮仍支付Q倍local采样、额外tracking/共识状态及谱参数维护；恢复时共同保存这些状态是由协议推得的工程要求，不是论文已实现容错。拓扑、噪声或优化条件不合时，保留较短local cycle和经验证的同步路径，不从轮数界批准wallclock净提速。<!-- source-family:SF-2025-ARXIV-2510-24155 -->

间歇通信也可由相邻两步的参数与梯度差组成递推，而不另传一份tracking向量：本地保当前/前一参数，通信轮只交换本轮组合更新，再按带保守权重的mixing推进。[受限MILE构造](https://arxiv.org/html/2511.05242v1#S3)要求初始化、local周期和混合权重共同满足协议；只恢复当前参数或任意拉长local间隔会改变平均更新及共识稳定性。其一般非凸分析分别考察平均驻定性与节点分歧，不是全局最优或每个末态同点；随机梯度在固定步长下还有噪声地板。一个消息向量不等全部通信减半，两份参数也不免前梯度cache/重算、模型与优化器状态；谱相关步长、全部local求值、调参与真实网络/质量回归都付费。拓扑、噪声、恢复身份或净收益不合时，缩短周期、保已验tracking协议或同步更新，不由小CNN曲线和较少向量批准大模型训练净速与容错。<!-- source-family:SF-2025-ARXIV-2511-05242 -->

减少通信还可以改变全局目标的读取方式，而不只是延长local cycle：在共同初始化处收集各节点的梯度，以“全局梯度减hub本地梯度”校正hub的局部loss，再只在hub推进低秩因子更新。[DANIEL的受限构造](https://arxiv.org/html/2511.02754v1#S3)让一次统计交换支撑一个surrogate；离开该参数点后，固定校正量并不成为新位置的真实全局梯度，节点间曲率差、样本组成与移动距离仍决定误差。共同参数快照、cohort/目标版本、校正统计、低秩基与平衡正则因此须共同保存；数据或目标变化后，旧校正不能自动沿用。其低秩Ising估计只在初始化、光滑/曲率、梯度矩与样本—节点规模等受限条件下讨论统计误差，小型仿真的计算时间不证明LLM或慢网净加速；不传raw data也不等梯度不泄漏。Hub初始化/SVD、完整梯度统计、驻留和全部后续优化均计费。统计或目标失配时，刷新全局校正、缩短有效区间或保留持续同步/已验local更新，不由“一轮通信”批准同一训练轨迹、全程全局梯度、隐私或任意异质数据下的等价。

通信也可随一次优化迭代内部的依赖分成两轮，而不总以少同步轮为唯一目标：用互相约束的两份primal与两个dualblock，把prox更新与半步dual更新交错，再分别发送另一组所需的组合载荷。[受限对称ADMM分支](https://arxiv.org/html/2511.05283v1#S3)每轮仍传两份向量，两轮的时序和字段共同定义算法，不可只保最终参数便恢复同一轨迹。该分支针对凸可分目标与固定mixing，额外metric-subregularity才讨论更快率；打印谱常数未闭处不当通用收敛或拓扑无关证书。少优化iteration可能支付更多消息、prox求解和dual驻留，必须比较同质量下总轮数、bytes与实际时间。所有局部求解、通信/状态与调参及真实网络回归都付费；凸性、依赖或完整费用不合时，保成熟单轮proximal方法、原tracking或同步路径，不由双轮设计和较陡曲线批准一般神经训练净速与最优。<!-- source-family:SF-2025-ARXIV-2511-05283 -->

减少同步频率也不必要求每个节点在本地更新全部参数：节点仍驻留全模型并执行完整前向，只为固定的MLP参数切片或部分Attention输入投影维护参数梯度和本地优化器状态，其余参数在本轮局部步骤中冻结；冻结的是参数更新，不是该分支对更早层的输入Jacobian，因此不能把未更新的切片直接从反向链中删掉。完成若干本地步后，各坐标的参数差值只按真正负责更新它的节点数归一，再交外层优化器；参与集合、非零计数、共同base、内外步数和优化器版本必须一同恢复，不能用缺席零更新稀释分母，也不能把它当原同步DDP轨迹或权重分片。[受限训练对照](https://arxiv.org/html/2509.22418v1)支持用较少训练状态和参数梯度计算换内存，却保留全模型前向、完整输入梯度与重算费用；切片过细会损害PPL，补回质量可能需要更多token，改变分组或截掉冻结分支的Jacobian还会退步乃至发散。慢网墙钟来自带宽与重叠假设下的模拟，不是实测网络加速；assignment迁移、delta归约、外层状态和同质量训练全部计费，质量、参与支持或总成本不合时保留完整局部更新、较少切片与已验证的同步路径，而不由显存较小批准无损训练或普遍净提速。

<!-- source-family:SF-2025-ARXIV-2509-22418 -->

若部署也要消费较窄的dense模型，可把子网选择提前到训练：在每层成组选择Attention heads及配对输入/输出投影、FFN中间通道及回投影，保留共同embedding、归一层和必要首尾层，让每个worker独立训练一条同深度但更窄的路径，若干步后按真实包含该坐标的参与者合并，再重新分配各层块。[受限实体子网分支](https://arxiv.org/html/2511.03983v1#S3)要求训练时全部块有覆盖、每子网满足容量；部署时另取目标宽度，不再要求单个子网覆盖全模型。这改变了每次前向的函数与局部优化轨迹，不是冻结切片的全模型计算，也不是原DDP的无损分片。只mask输出仍可能驻留full参数，实体切拼则仍有central完整副本；相同loss不证明optimizer moments、weight decay或迁移状态相同。残差前补幅只是一项需独立校准的数值选择，原初始化二阶矩动机不能升级为训练后expected norm或函数等价保证。训练宽度/分配、共享参数、参与计数、重分轮次及状态版本须绑定，全部子网训练、切拼/搬运/聚合、central驻留和目标宽度回归都计费。有限GPT2微调中有激进剪枝受益，也有较温和配置弱于既有剪枝、宽训窄测明显退步；免部署再校准不等全部随机子网合格、同质量净加速或真实worker故障可无损继续。覆盖、目标宽度质量或完整预算不合时，保较少重分、已验宽度、原后训练剪枝或完整同步模型，不让一条较低PPL代所有子网和部署条件验收。

<!-- source-family:SF-2025-ARXIV-2511-03983 -->

还可以改变训练目标，使一个worker不必为本地loss执行完整前后块，而不只冻结全模型中的参数切片：从监督目标embedding构造带噪状态，让每个block在自己的noise区间读取输入、带噪目标和σ，经共享读出预测目标token。[BlockTrain的受限分支](https://arxiv.org/html/2606.24722v1#S2)由worker训练block replica及必要shared interface，轮内发送delta、按块接纳及时参与者并平均，某块无人被接纳时保留旧值；shared state并未因此冻结，组合后的模型还须另作validation与sampling。这是不同的local objective与更新轨迹，不是原端到端反传的无损分片，不能从少一段反向链批准同模型质量。Snapshot、block/noise区间、shared接口、local步数、acceptedset与聚合revision应共同恢复，另验过时块/缺席和完整任务结果。原500×内存数字未绑到同一训练模型，byte/fromnoise质量也不与randomweight大模型的整段网络吞吐拼成可用语言服务；训练任务的目标切分/自由生成mask资格仍需独立验收。所有目标制备、shared更新、delta/activation传输、组合/刷新与完整质量回归均计费；参与支持、目标或质量失配时，保全模型训练、较短local步和已验同步路径，不由低驻留或一次WAN sweep批准普遍便宜训练、生成质量和生产SLO。

<!-- source-family:SF-2026-ARXIV-2606-24722 -->

另一条分支并非每个 rank 独立计算并应用 local gradient：各 rank 保留不同 `θ_r`，每一步仍 All-Reduce 共享梯度，再周期性平均参数。因此共享梯度是在不同参数点求得，不能按普通同步 SGD 或独立 Local SGD 的同一更新语义恢复。Checkpoint 应绑定各 rank 参数、optimizer state、共享梯度轮次与参数平均 cadence。<!-- source-family:SF-2026-ARXIV-2604-24708 -->

该选择用参数多样性换额外优化状态与一致性复杂度，周期平均仍有通信，恢复不一致也会改变后续轨迹。证据只来自单推荐任务、单 epoch 设置，不证明 LLM 收敛或任意同步间隔有效；质量漂移、状态无法恢复或协调成本超过收益时，回退共同参数点的同步 SGD 或有明确 local-gradient 合同的 Local SGD。

去中心化的 adaptive local updates 还要明确通信的共识对象。每个节点可以保留自己的 momentum、二阶矩与本地参数，连续推进若干步后，只发送相对于已重构模型估计的压缩差值；邻居据此更新各自的模型估计，再作 gossip correction。被压缩的是模型重建增量，不是一个共同 Adam 的原始梯度；节点的 optimizer history 与邻居共识估计因此是两组需要分别恢复的状态。Checkpoint 必须绑定本地步数、moments、重建估计、compressor 与 mixing revision，否则只恢复参数会改变下一轮更新。

这减少同步与传输，却叠加 local drift、压缩误差和拓扑混合误差；有偏但 contractive 的压缩器也只有在相应假设下可用。作者的有界、独立无偏随机梯度、固定连通 mixing、特定 adaptive 参数及步长条件不覆盖任意 Adam、动态故障网络或重尾梯度。小型 GPT 的四 A100 与 CPU 视觉实验支持受限可执行性，通信轮数或字节节省不等于生产 wall-clock 加速。收敛偏离、估计不同步或恢复无法保持身份时，应缩短 local interval、减弱压缩或回退同步完整状态；下一章的 tensor partition 不能替本协议证明 optimizer 等价。

<!-- source-family:SF-2026-ARXIV-2604-09970 -->

若梯度完成与通信不再同拍，就不必要求每步都交换。[异步图上 SGD 的受限分析](https://arxiv.org/pdf/2311.00465v1#page=4)将相邻梯度更新之间的通信按顺序合成矩阵；没有交换时就是单位阵。它要求的是每个固定长度窗口内，通信矩阵的乘积在给定窗口起点历史的条件期望下收缩节点相对平均值的平方偏差。混合能压低分歧，却不能修正谁在提供梯度：当本地目标不同时，该分析还要求局部梯度差异有界，各节点的参与指示跨步独立同分布，固定参与概率与其在全局目标中的权重成比例。图连通或更新吞吐高都不能替代这些条件。本地目标相同则无须这项采样假设，但光滑情形的收敛界仍含最大计算延迟。<!-- source-family:SF-2023-ARXIV-2311-00465 -->

压缩反馈还可围绕一份server共识的momentum估计组织，而不让各节点独立适配后再作模型gossip：master先用旧global估计的归一方向推进参数，worker在相应新点或transport点更新本地momentum，再只压缩新估计相对旧本地重建的差值，累加到本地与平均global重建。[受限normalized EF21分支](https://arxiv.org/html/2511.14501v1)将这个反馈时钟与不需预知problem常数的时变schedule结合；压缩对象、重建状态和归一更新不能交换次序，也不能把有偏compressor当作丢误差后仍等价的普通SGD。不同momentum用单梯度、外推、同样本双梯度或HVP换取不同误差控制，因而参数、momentum、本地/global反馈、schedule和oracle身份须共同恢复。

不需预知常数仍以smooth/lowerbound、α-contractive压缩及具体噪声/二阶条件为前提；原方差条件围绕global梯度，不能简化成任意异质性下只有局部采样噪声。γ0仍要选择，条件界仍含平滑/噪声/压缩与初态常数；作者定理度量γ加权随机历史点的expected gradient norm，不认证最后输出或每步质量。本次未独立验证全套有限T常数，已见证明求和/下标与RHM描述口径差异不补成通用执行recipe。单GPU模拟10client的CIFAR10对照实际又经grid选constant步长，η按epoch，不能改名为实测免调参或真实通信净速；HVP方法较高best-epoch质量也付更长time-to-best。全部梯度/HVP与反传图、旧权重/momentum/反馈驻留、TopK值/索引、聚合广播、网格与独立质量回归都计费。零范数处理、异质条件、oracle或净费用不合时，保普通SGDM/已调步长、较弱压缩或完整同步梯度，不由理论阶或parameter-agnostic名称批准生产训练SLO。<!-- source-family:SF-2025-ARXIV-2511-14501 -->

[EControl](https://arxiv.org/html/2311.05645v1#S5) 把未送出的累积误差 `e` 与由已送增量维护的本地梯度重建 `h` 分开。同一条压缩增量更新两者，重建本身已带回一部分误差信息，故投入下一次压缩的残差增益 `η` 不能默认全量；文中的分析让它随压缩器的收缩参数缩放，步长和初态也有约束。[附录 C](https://arxiv.org/html/2311.05645v1#A3) 的两个工作节点、三维强凸二次目标与 Top-1 对照中，满量回灌在零初始化 `h` 时发散，先用本地初始梯度构造 `h` 的对照则收敛。这只说明反馈增益与初态会改变稳定性；它既不是下一章 TP 在层内重组局部结果的等价性问题，也没有验证 LLM 训练的通信净收益。<!-- source-family:SF-2023-ARXIV-2311-05645 -->

降低gossip频率也不只是把原通信调用每隔H步执行一次：在H步本地更新之后，用旧起点参数作共识纠偏，与从本地起点到邻居更新后参数构造outer pseudo-gradient，是两种优化轨迹。[受限预训练对照](https://arxiv.org/html/2606.11081v1#S3)将后一接口与随机对称peer交换结合，说明inner/outer optimizer、pre/post-local状态和通信图须共同定义，不能让延迟混合的派生baseline继承原每步算法名称。随机稀疏图减少每轮邻居数，仍支付拓扑协调、共识误差与本地漂移；减少慢worker的localsteps也改变其数据曝光，不授同步Adam等价、任意异步或故障恢复。百M模型的同token对照仍有质量差额，70B利用率只是模拟，SGD条件下的界不证明实际AdamW/Nesterov全部配置。内外moments、H、peer schedule与数据进度共同恢复并结算调参/通信费用；混合或质量失配时缩短local interval、加密交换或保留DiLoCo/同步完整collective，不由少peer与估算墙钟签发无损扩展。<!-- source-family:SF-2026-ARXIV-2606-11081 -->

外层的两份消息也不必一起等。[Factored Gossip DiLoCo v1 §4、算法 1](https://arxiv.org/html/2606.22768v1#S4) 先对各端本轮起点 `z` 启动混合 `x=Mix1(z)`；本地从 `z` 而非尚未到齐的 `x` 出发，走 `H` 步得到位移 `Δ`。这才有第二份可混合的消息 `Mix2(Δ)`。两份结果齐备后，在 `x` 上以 `−Mix2(Δ)` 为伪梯度做外层更新。普通 DiLoCo 从相同起点出发，第一项不通信，第二项全局平均。反过来，只在第一项全局平均，第二项各用自己的位移，虽有机会把通信藏在本地计算里，却不保证下一轮起点相同。这里的分歧来自同一轮的不同参数点，不是跳过前一轮外层更新。

表 1 给出了等待能换回什么。1.5B Llama 3、FineWeb、8 张 40 GB A100、序列长 1024、全局批量 512、`H=100`，内层 AdamW、外层 Nesterov SGD：训练 10B token 后，仅全局混合起点、再加两两混合位移、普通 DiLoCo 的验证困惑度分别为 19.42、18.80、18.65。§5.2 假设每条链路为 200 Mbps，三组计算利用率 100%、66%、53% 来自**模拟**，5% 通信故障也是假设情景。降到 100 Mbps，后两者同为 36%，多出的通信未必藏得住。附录 E 的简化 SGD 分歧界不保证上述优化器收敛；要同时核对实际等待、模型分歧与同质量用时，分歧失控时恢复一致检查点并加强同步。<!-- semantic-body-binding:SF-2026-ARXIV-2606-22768 -->

随机换peer还会改变压缩消息能否被解释。若消息只是相对某份旧重建的差值，新receiver没有那份base便不能照搬；另一条分支传稀疏的绝对parameter endpoint，并把sender尚未发送的误差反馈折进去。每个receiver相对自己的本轮起点构造pseudo-gradient，只在实际收到该坐标的贡献者之间平均，再交outer optimizer；未传坐标不能算另一个零更新。这样以共同坐标和轮次身份代替逐neighbor重建历史，并非抹去local drift或所有压缩都要求固定图。

[SPICE的有限对照](https://arxiv.org/html/2611.23053v1#S3)支持这条消息表示，但index/packing、反馈驻留、peer协调与训练搜索仍付费，同bytes增加peer会牺牲每peer密度。128逻辑副本的质量模拟与8实卡限带计时不同，time-matched多训tokens不能归为纯机制质量提升；仍不及exact DDP的loss，single seed和worker存活的限带实验也不认证真实WAN故障收敛。参数顺序、反馈或质量失配时，缩短local interval、增加密度或保dense gossip/同步collective，不由动态peer能力批准无损训练。<!-- source-family:SF-2026-ARXIV-2611-23053 -->

不同节点的更新参数不同时，还可先组合它们的稳定性证书，而不逐套推导所有闭环：将本地更新写成LTI系统与gradient/prox oracle反馈，以真实sector bound约束oracle，用本地二次storage/supply的不等式，再结合实际互连矩阵检验网络总供给。[受限incremental-dissipativity分支](https://arxiv.org/html/2510.27645v1#S3)给出的是给定well-posed闭环的充分收缩资格，block-diagonal/sector松弛不可行不证明算法必失败；拓扑、维度或通信模式变后不能沿用旧certificate。稳定也不证明收敛到原优化解：两个不同局部二次目标的常步长DGD可以稳定在互不相同的节点值，故fixedpoint存在/正确解码、consensus与全局最优性须在收缩之外核验，不能靠LMI消掉优化偏差。Gamma作用在二次storage上，转成Euclidean误差另有metric条件数与平方根指数，不直接拿来算生产迭代数；gamma1下额外strict/detectability条件也不授统一次线性阶。固定gamma的LMI/bisection、局部常数、全部oracle/通信及独立原约束/任务回归都付费，四节点模拟不代真实GPU/异步/量化网络。模型、sector或数值残差资格不符时，保已验同步更新/更保守参数与真实最优性检查，不由浮点可行flag、轨迹靠近或更大局部步长批准无偏最优、任意大模型稳定和净扩展。
<!-- source-family:SF-2025-ARXIV-2510-27645 -->

若目标不是找到一个参数最小点，而是从分片数据对应的posterior采样，共识状态和噪声还须按采样律共同定义。一条受限分支在local potential梯度之外加入共同凸域的Moreau–Yosida距离惩罚、邻居mixing与独立Gaussian噪声；网络混合、离散步长和软化域分别引入误差，不是给普通SGD加噪声就得到正确全局posterior。有限软化保留域外概率，每步并非硬投影可行。[必要机制与条件](https://arxiv.org/html/2605.00723v1)仅在强凸smooth局部potential、固定连通对称mixing及受控gradientnoise等前提下讨论分布距离，不能外推非凸LLM或动态丢包。投影oracle、通信、噪声流/seed、局部链状态、步长与软化参数均计费并共同恢复；采样质量或假设不合适时保留集中式/其他已验证采样器，需要点估计时仍用原同步或local优化，不由节点均值接近批准后验正确或数据隐私。<!-- source-family:SF-2026-ARXIV-2605-00723 -->

重尾梯度还要求改变被混合的下降方向，而不只是压缩 payload。有向 row-stochastic mixing 通常收敛到由左特征向量 `π` 加权的平均，直接套用普通平均会偏离等权目标；一个同步分支用 Pull-Diag 校正梯度 tracker，再在每次优化更新之间执行 `K` 轮 gossip，并归一化 tracker 的方向。理论以固定强连通拓扑、L-smooth 且下有界目标、无偏局部梯度和 `p∈(1,2]` 的有界 p 阶中心矩替代必须有限方差的条件，minibatch 与混合步数还须随精度、节点数和 spectral gap 设置；它不证明动态丢包、异步 stale update 或任意重尾噪声下都有效。<!-- source-family:SF-2026-ARXIV-2601-11435 -->

[必要复杂度与对照](https://arxiv.org/html/2601.11435v1)将 overall sample complexity 与 communication rounds 分开，只对随机返回 iterate 的期望梯度范数作保证；节点线性 sample speedup 不是 wall-clock 提速，near-optimal communication 也隐藏拓扑 skewness 等对数费用。额外 gossip、tracker 与对角校正状态必须进入通信和恢复预算；PTB 上六层 Transformer-XL 的受限实验中，强连通指数图增加 `K` 并未进一步改善，而 ring 需要更多混合。普通有界方差方法、同步完整梯度和较小 local interval 在原条件下仍成立；噪声条件、混合谱或恢复状态不可核时，不照搬理论 batch/步数，回退保守同步与实际质量—端到端费用对照。

把向量归一化换成矩阵方向时，还要固定非线性操作发生在哪次混合之前：先在本地平滑gradient，再由邻居交换平滑量的增量来跟踪全局方向，随后对各自tracker取矩阵sign，最后混合参数减去该方向的结果。[DeMuon首版的有限接口](https://arxiv.org/html/2510.01377v1#S2)不等于先平均tracker再取sign；即使1×1的两个值为1与−3，两种次序也分别给0与−1，因此不继承集中式Muon轨迹。恢复须同时绑定本地平滑量及前态、tracker、参数、mixing与步数，原精确msgn也不自动授权有限Newton–Schulz迭代或零矩阵处理。固定双随机且primitive的图仍须另核所用一步谱收缩，前两条件本身不保证`||W-J||2<1`，不能直接照搬原收敛界；3M模型/八节点仿真又有稀疏图接近既有tracker基线、完整图后期不稳的反侧。矩阵方向计算、两类邻居payload、状态与完整训练回归均付费；图条件、数值或同质量预算不合时，保留已验的向量tracker或同步Muon/AdamW，不由少连接或较少round批准生产净速。

<!-- source-family:SF-2025-ARXIV-2510-01377 -->

归一化方向还不能把各节点的局部平滑条件自动变成全局条件。若局部梯度变化界中的系数随当前梯度范数增长，平均时相反梯度可能抵消；即使各局部函数满足同一 relaxed-smoothness 参数，平均目标也未必继承它。一条[受限去中心化分支](https://arxiv.org/html/2509.08726v1)另外约束局部梯度偏离全局梯度的统一界 ζ，才将全局常数放宽为 L0+L1ζ，并把随全局梯度范数变化的参数共识误差与 gradient-tracker 误差一起控制；固定连通、对称双随机混合和无偏有限方差仍是独立前提，不由 normalized update 消失。它与放宽噪声矩条件的分支解决不同压力，不能互换假设；随机返回点的期望 stationarity、样本数与通信轮数也不认证最后一步质量或墙钟线性提速。初始化混合、每步多轮 gossip、tracker 驻留与参数更新均付费；异质性界、混合谱或零范数处理不可核时，保留原 L-smooth 同步路径、保守步长与独立训练回归，不由小型分类对照批准任意大模型或动态网络收敛。

<!-- source-family:SF-2025-ARXIV-2509-08726 -->

另一种通信对象是可由共同随机种子重建的零阶更新，而非压缩模型差值。各节点共享初始化与 RNG 合同，仅传种子、标量方向导数及消息身份；收到未见消息就传播，并且每个节点只应用一次同一系数的扰动更新。连通且可靠送达、种子重建一致并完成去重时，所有更新最终以相同权重进入各节点，区别于 gossip 反复混合时的权重变化；这不保证任意时刻参数相同，延迟期间本地梯度仍在不同参数点求得。若扰动在共同低秩坐标中生成，还可先汇总坐标内标量再重建更新，减少逐消息应用的计算。消息日志、已应用集合、种子/初始化、低秩基及刷新轮次应进入 checkpoint/replay，不能仅恢复最终参数。[受限 SeedFlood 对照](https://arxiv.org/html/2602.18181v1#S3.SS3)的低维 payload 不等于全网成本与模型大小无关：转发跳数、重复包、参数重建和低秩刷新仍付费，延迟与 rank 设置也有反侧；FO 500 与 ZO 5000 步的局部比较及更新微基准不认证同预算训练提速。RNG 失配、丢包/replay 不完整、延迟漂移或低秩偏差失控时，保留同步完整更新、可靠日志恢复与有界 local steps，不由最终送达共识推出收敛或部署收益。<!-- source-family:SF-2026-ARXIV-2602-18181 -->

未知局部平滑常数时，各节点也可以先为自己的primal-dual更新试步，再以全局scalar max-consensus统一收缩，而不预先把一个共同Lipschitz上界写进固定步长。[D-APDB的受限凸分支](https://arxiv.org/html/2512.07085v1)仍有全体接受边界：局部不通过会拖慢共同轮次，邻边向量交换与跨图scalar聚合是两种通信，不能称无barrier的全异步。静态无向连通图、compact convex prox域、局部smooth/K-convex约束和解存在仍是前提；非affine分支另需dual解的已知上界，未知L不等没有其它参数或准备费用。Affine未设该界时，不能在原证明中直接复用固定dual增量界，算法能执行也不等原稿全部rate已成立；后到证明修补须绑定其自身版本，不替原结果追认。只不共享函数/data不等差分隐私。全部prox/oracle、失败试步、可行性准备、dual状态、max聚合与邻边通信/真实任务验证均费；小型模拟的少梯度调用或少round不是生产墙钟收益。图、约束或净预算失配时，保有明确常数/域的同步方法、较保守试步与独立可行性核验，不由有限凸设计批准非凸LLM训练全局收敛、每步安全或隐私保证。

<!-- source-family:SF-2025-ARXIV-2512-07085 -->

黑盒节点也可以交换约束协调状态，而不估计并同步同一个全模型梯度：对带线性coupling的可分目标加入slack，由内层近似求各块、更新协调变量，再让外层乘子/penalty推动slack缩小。[受限两层ADMM-DFO分支](https://arxiv.org/html/2510.27396v1#S3)把局部函数查询、内层求解误差与全局可行性分开；其中协调块仍要求convex并有唯一闭式解，不是任意非凸黑盒都能直接并行。TR模型与采样集、各块参数代次、slack/dual/penalty和内外容差须共同恢复；小radius本身不证明小gradient/Clarke残差，原radius证书推导与内外容差口径未闭，不据此签收敛或补完整停止recipe。串行proof消费已更新块，旧块Jacobi或线程并行须另验，不能只换执行器继承下降保证。分别验局部模型质量、原约束残差和真实任务，KKT亦非全局最优；最大单块求值只能近似并行关键路径，不是全部采样费用之和。全部插值/改模型、失败查询、所有块/内外迭代与同步和独立质量回归都付费，低维还可能协调更慢；误差资格、执行代次或净预算不合时，保已验局部solver/原串行分解、集中式查询优化或可用的一阶同步路径，不由无梯度交换批准大模型扩展、隐私或净加速。
<!-- source-family:SF-2025-ARXIV-2510-27396 -->

上述分支仍在协商原模型怎样同步；显存不足时，也可以选择改变训练函数，而非只改变通信方式。一条 MoE 替代分支让每个训练单元保留完整 shared backbone，但在每层只留一个 expert、移除 gate，并以分配的数据簇独立训练；结束后拼接 experts、平均各自更新过的 shared parameters，再用全数据进行完整 MoE 的 joint fine-tune。这不等于在同一参数点实现原 MoE 的 EP 或 DP，也不是一般稀疏路由必然对全部专家执行反传。Expert/data 配对、各分支 shared/optimizer revision、平均权重及重接后的训练预算必须记录，不能从局部独训或参数平均继承全局最优、无偏梯度或原训练轨迹。它将单设备容量压力换成 backbone 复制、数据聚类、合并及联合校正成本；有限四专家、消费级 GPU→A100 的实验不支持专家数增加时成本近常数，也有 PPL 退步。若配对偏差、重接质量或完整预算不成立，保留原模型函数的同步训练与 EP 路径仍应是回退。<!-- source-family:SF-2026-ARXIV-2601-06857 -->

不共享backbone的生成专家还可以走另一条分支：先按clean样本的语义特征分区，各denoiser完全独立优化，再用全数据单独训练读取noisy state和时间的cluster router，采样时组合对应专家，而不平均参数或重新joint fine-tune。[一项受限diffusion实现](https://arxiv.org/html/2510.03434v1#S2)因此消除的是专家优化期间的相互同步，不是数据制备、全数据router和推理协作；它也不保持原monolithic模型的函数或optimizer轨迹。真实条件field与对应cluster posterior才支持混合恒等式，学习到的router和重归一top-k并不自动保该field，文本条件还需匹配可见信息；原时间尺度/预测target与sampler未闭时，不照搬完整速度recipe。全部专家容量、VAE/DINO/文本条件制备、router训练、权重驻留或加载及每步被选专家都付费。所测top-1与full ensemble可弱于monolithic，较少训练图/等效GPU-days又伴不同FID参考集和较差FID，不能签同质量净省算或任意异构网络收益。分区支持、路由/条件身份或总质量费用不合时，保留共享/联合校正的专家分支、原集中式生成器与同步训练，不把“专家间无梯度交换”写成全流程零协调、隐私或生产扩展保证。<!-- source-family:SF-2025-ARXIV-2510-03434 -->

<!-- daily-20260621:train-distributed-training:start -->
## 异步训练必须分开 Throughput、Freshness 与 Objective Ownership

低频同步仍可在 round 末等待共同 barrier；异步进一步允许到场和提交顺序不同。现在必须同时回答三个问题：旧状态产生的更新是否仍可接纳，快 worker 是否被过度计权，以及未到场的数据支持是否已经缺失。时间、方向和人口是不同误差源，不能由一个 staleness 标量代替。

<!-- semantic-body-binding:SF-D-VLA-A-HIGH-CONCURRENCY-DISTRIBUTED-ASYNCHRONOUS-REINFORCEMENT-LEARNING:start -->
Embodied RL 的 simulator、rollout、reward 与 trainer 速度差异大；同步 barrier 保持 policy freshness，却让慢环境阻塞 accelerator。异步 actor-learner 可并发收集与更新，但 trajectory 必须绑定 behavior policy、environment、reward revision 与 consumed checkpoint，trainer 按 staleness budget admission。它用更高并发换 off-policy bias、队列状态和恢复复杂度；安全关键或 correction 不可靠时回退同步/有界异步。作者 VLA 配置不构成任意机器人训练吞吐保证。
<!-- semantic-body-binding:SF-D-VLA-A-HIGH-CONCURRENCY-DISTRIBUTED-ASYNCHRONOUS-REINFORCEMENT-LEARNING:end -->

陈旧上限不是用来替两侧分配设备的。固定总预算时，若 trainer 等不到足量可训练样本，先看 rollout 生产率与 trainer 消费率能否匹配；若当前上限下已有足够有效 batch，且速度受 trainer 限制，放宽上限不会让每步更快；若生产侧超供且队列可积压，它还可能让更旧的样本进入更新。上限太紧也有成本：已完成的 rollout 可能被拒收，需补采，原本的服务能力反而付给了废弃计算。调度器应分别观测实际更新速率、排队和在途量、因陈旧而丢弃的工作；训练侧仍按行为版本差和目标允许的偏差审核哪些样本可用，不能让排队模型代替这一判断。

[Async RL 的受限对照](https://arxiv.org/html/2612.39594v1#S3) 在专用训练/采样节点上先改变两侧配比，再扫陈旧上限；稳态队列关系能解释已测运行，却不能在输出长度继续漂移、长尾环境分布不稳时给出固定阈值。作者的失稳观测也不认证可迁移的安全范围。采样并发、版本发送、队列和丢样均付费；服务率失配时重新测配比，偏差不可控或任务必须严格同策略时，保留同步或更保守的有界异步。<!-- source-family:SF-2026-ARXIV-2612-39594 -->

联邦本地训练还可以在一轮内部接收较新的global参数，再与当前local参数混合后续训，而不只在上传时给旧更新降权。[受限刷新分支](https://arxiv.org/html/2507.06031v1)以额外downlink和请求时机选择换取较小陈旧差，因而这份local更新不再只由启动版本决定；runtime应保启动与中途读入版本、混合时点和实际训练量，不能仅用原version编号解释全部轨迹。较新参数不自动改善local目标，额外等待、传输和selector历史/训练都有成本，原有限虚拟设备对照也不能认证任意带宽或非凸NN收敛。未闭合的merge权重与selector公式不在此补成通用配方；刷新、来源或净质量预算不合时，保固定local起点、已有staleness admission与同步/有界异步路径，不由‘更fresh’批准等价优化或免费加速。<!-- source-family:SF-2025-ARXIV-2507-06031 -->

若 rollout 的环境也由可训练模型提供，异步边界就不止 behavior policy 一种版本。[一条受限分支](https://arxiv.org/html/2603.18464v1)分别训练并发布 observation、reward 与 policy 模型：真实环境转移进入预测模型的监督 buffer，真实 episode 的观测提供短 horizon 想象起点，而由预测观测、奖励和终止信号组成的合成轨迹进入 policy buffer。三个更新频率可以不同，这让模型内采集不必等待完整真实环境 episode；本文真实采集对照是 MuJoCo/LIBERO，而非真实机器人试验。一次梯度因而同时依赖行为策略和两个预测器的状态。Runtime 因而应保留真实/合成来源、起点、horizon 与对应模型身份；仅重算最新 critic 或修正 policy ratio，不能把预测 reward/termination 变成真值，也不能消除成功短 episode 先到的样本 mix 偏差。独立常驻池又增加模型训练、权重发布、跨池请求、buffer 和预测误差费用；所测超线性 trainer 吞吐同时增大 micro-batch，较少在线环境步也预付了离线 world-model 数据与训练，不等端到端免费加速。奖励差分保持原 policy 最优的条件与完整版本提交协议没有由该接口得到认证。预测支持、版本或全账不可信时，限制想象 horizon，补真实 replay，并保留固定预测器、直接环境采集和已有同步/有界异步路径，不能让快到的合成轨迹越过 objective admission。<!-- source-family:SF-2026-ARXIV-2603-18464 -->

在真实机器人 fleet 中，异步更新还要服从物理 episode 边界：actor 先在本地缓冲已执行轨迹，再将完整 episode 上传；learner 发布新 checkpoint 不意味着它已在 actor 生效，actor 宜把更新排队，在 episode 之间验证并切换策略，避免一次轨迹中途改变 behavior policy。自主动作、人工接管片段与 offline 示教及其采样配比应分别绑定来源，在线新增数据也不自动满足同一 θ 的严格 on-policy 目标。这个提交边界减少动作与训练版本混淆，却增加边缘缓冲、对象存储、通知、参数传输与策略陈旧度；不能拿 policy 侧完成 episode/h、排除 human reset/scene setup 后的数值代替完整人力与物理吞吐，监督不足或无法安全切换时保留人工接管、固定策略与有界异步。<!-- source-family:SF-2026-ARXIV-2601-03044 -->

若完成时间与任务难度相关，按完成顺序贪婪消费 trajectory 还会改变一段训练时间内的样本 mix；全 FIFO 保留生成次序，却可能被单个长任务拖住。一个有界折中让 scheduler 维护全局生成序列、未消费队头 `i` 与窗口宽度 `W`，只允许消费 `[i, i+W-1]` 内已完成项，并在队头被消费后前移窗口。窗内可以乱序，窗外即使完成仍不可消费；它以保留一部分 straggler 等待换取较小的消费序号偏离，不是用到场频率重加权修正同一种误差。<!-- source-family:SF-2026-MINIMAX-FORGE-CN-20260212 -->

窗口限制的是生成序号，而非 behavior-policy 年龄或 wall-clock 等候时间：最慢队头未被消费时，窗口仍不能前进，既不能称彻底消灭队头阻塞，也不保证无偏采样。Queue identity、完成/消费状态、`i/W` 与 policy freshness admission 要分别保留；超时、取消、丢弃和恢复如何移动队头还需单独协议。[公开 windowed FIFO 说明](https://www.minimax.cn/blog/forge-scalable-agent-rl)只披露这条调度规则，没有同预算 FIFO/FFFO/window 的质量与吞吐消融，不能把另一项 prefix merging 的加速声明移作调度收益。新增窗口状态、等待与分布/freshness回归均有代价；完成时长近似、确定顺序或同步边界优先时，全 FIFO 仍合理，窗口/恢复协议不可核时应回退全 FIFO 或已有可验证的有界异步路径。

批内补采样的停止条件还应与消费窗口分开：生成完成后即可并发计算reward，并按已确认有效的样本数和当前通过率决定是否补发，但“样本已够”不代表所有剩余请求都可取消。一个[受限rollout分支](https://github.com/XiaomiMiMo/MiMo/blob/0f485cc820d855f38a7878fad338f02f4a2f38da/MiMo-7B-Technical-Report.pdf)按启动次序选样，只有有效样本达到训练batch要求、且排在所选样本之前启动的任务都已完成，才停止更晚的在途生成，避免直接用完成速度筛掉长响应。它仍可能等待较早长任务，批内reward并发也不等跨policy更新无陈旧；工程上须分别记录启动顺序、生成与reward完成、有效性、消费及取消确认，未确认回收的资源不能立即复用。额外reward服务器、补采与已取消计算都计费，短trace的利用率/速度不证明无偏或长期质量；顺序、有效性或取消状态不可核时，保留全批完成后再选择、明确policy边界和原有同步路径，不让快到的样本自行改变训练人口。<!-- source-family:SF-2025-XIAOMI-MIMO-7B-ROLLOUT -->

<!-- semantic-body-binding:SF-RESCALED-ASYNCHRONOUS-SGD-OPTIMAL-DISTRIBUTED-OPTIMIZATION-UNDER-DATA-AN:start -->
异步 SGD 若按更新到达顺序直接应用，会让快 worker 在 heterogeneous data 下获得更大 objective 权重。Runtime 因此要记录 worker sampling probability、arrival frequency 和 intended global weighting，并对 update 做 rescale；否则系统优化已静默改写学习目标。Rescaling 可修正特定假设下的 bias，却增加方差并依赖频率估计；数据近同分布或同步成本可接受时，普通同步聚合仍更稳定。
<!-- semantic-body-binding:SF-RESCALED-ASYNCHRONOUS-SGD-OPTIMAL-DISTRIBUTED-OPTIMIZATION-UNDER-DATA-AN:end -->

### 异步更新要纠正 Worker Frequency Bias

ASGD 让快 worker 无需等待慢 worker，但当 worker 速度与数据分布相关时，模型会过度吸收高频 worker 的样本。按各 worker 的贡献频率重标度 arriving gradients，可以恢复目标数据权重；frequency estimator 和 rescaling state 因而成为 optimizer contract 的一部分。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13434 -->

沿用样本权重 `1/4、3/4`，先固定参数点排除陈旧误差。若第一端贡献了 `3/4` 的到场消息，第二端只有 `1/4`，直接消费第一坐标的均值是 `3×2/4+4/4=2.5`。各自乘「目标份额 / 到场份额」，即 `1/3` 与 `3`，期望才回到 `3.5`。这要求每端都有正的到场概率，且端内到场的梯度能代表该端。若慢端只交了短样本，或同样本的梯度来自旧参数点，乘 3 都补不回缺失的方向。

重标度可能提高方差，频率估计也会随故障和资源变化漂移。理论与实验只覆盖其假设范围；估计不稳定或尾部 worker 权重爆炸时，可截断权重并重验引入的偏差、重新采样，或回退到限制陈旧度的训练或同步训练。

边际到达频率还不能代表参与集合的联合可用性：若共享故障让持有相近非 IID 数据的 worker 同时缺席，本轮可能根本没有某些类别的更新，对已到梯度重加权无法凭空恢复缺失支持。同步或客户端选择因此要把共同失效与数据支持一起检查，分别报告参与率、被选数据的类别覆盖，以及仅对已覆盖类别计算的质量；三者不能互相代替。若协议允许取得合规的聚合标签统计，可据此调整参与集合或延后聚合；否则必须承认本轮覆盖不可证，而不能假设协调端可见每个客户端的私有标签。长时间有正 inclusion probability 且联合抽样设计得当时，旧的频率校正仍可能成立；这条有限时段边界不证明所有联邦估计都必然有偏，也不把小型图像模型的 trace 模拟外推成大模型集群的收益。<!-- source-family:SF-2026-ARXIV-2604-16090 -->

可达性若有可预测的时间窗口，选择器还可以按“取得模型后何时能带更新回来”安排参与者，而不只接纳最先出现的client。[受限接触驱动训练分支](https://arxiv.org/html/2511.14889v1#S4)先预计算下载接触与后续回传窗口，选择预计回传更早的成员；同cluster的可达peer还可中继更新，但这不等任意点对点链路始终存在。模型下载、local训练、合法上传和同轮聚合是四个时钟，已接触或已经算过梯度都不是server已取得可消费更新。

过快回传还会减少local训练量：原调度使部分FedProx配置质量下降，另加minimumepochs才缓解，因此最短round/最低idle不代相同质量最早完成。应共同绑定接触表/传输容量、实际训练量、source revision、回传/聚合集合与独立评价人口；原Prox伪码和Buff陈旧阈值/权重集合未闭，本处不补完整优化协议。STK/Flower、FEMNIST小模型与名义链路的有限仿真不是在轨或大模型实测，局部模拟时间倍率也非完整墙钟净速。全部轨道预测/选择、ground/中继通信、各client训练和server/质量回归均计费；窗口、版本、训练量或质量预算失配时，保固定已验参与集、较保守轮次和明确拒收/重试，不由可预测轨道或少等待批准无损异步、隐私/安全及通用加速。

<!-- source-family:SF-2025-ARXIV-2511-14889 -->

到场偏差之前还可能存在更早的population偏差：从未加入训练的用户，与已加入但某轮没有到场的用户属于两层抽样。只对每轮update按到达频率重加权，至多修正已enroll集合内的选择，不能恢复未enroll群体的数据支持；两阶段IPW应分别绑定population enrollment与round participation的inclusion概率，并声明mean-ignorability、positivity及概率可知前提。非enrolled群体的合规聚合统计可作calibration辅助，却不保证有限aggregate足以完全修正支持缺失。额外人口统计、权重方差与估计误差都是代价；前提不足时只能报告已参与population的结果或扩大真实采样，原有限合成logistic实验不证明LLM集群的总体代表性。<!-- source-family:SF-2026-ARXIV-2604-26604 -->

异步聚合也不能把所有迟到 update 等价接收。除 wall-clock staleness 外，outer optimizer 可以使用 update cosine 作为方向一致性 signal，对冲突或过旧增量衰减、拒绝或延后；它减少破坏性合并，却会把阈值、reference update 和估计噪声引入聚合语义。分布快速变化或 cosine 失真时，应回退 bounded-staleness 或同步 round。[受限证据：arXiv:2605.09126v1]

<!-- source-family:SF-2026-ARXIV-2605-09126 -->

#### Arrival Bias 与 Stale Direction 是两种独立误差

按 worker 到达频率重加权，能把快设备在 heterogeneous data 中被过度采样的问题拉回 intended objective；它不能修复
较旧 checkpoint 产生的 pseudo-gradient 已偏离当前优化轨迹。进一步的有界分支让 aggregator 保存当前 outer momentum
作为 trajectory reference，只对与参考方向冲突或偏离过大的 incoming pseudo-gradient 做方向校正，再进入 outer update。
因此 arrival estimator 拥有 sampling-frequency correction，outer optimizer 拥有 direction reference 与最终 commit，
worker message 必须携带 source checkpoint、local step 与 correction epoch；三者不能合并成一个“staleness weight”。

方向校正可在低通信异步训练中减少一类 stale update，却用 momentum lag、角度/尺度阈值、额外方差和 correction bias
换取吞吐；错误 reference 还可能压掉真正的新域信号。应同时报告 arrival rescaling 后的 objective bias、direction
alignment、correction magnitude 与收敛，并保留周期同步或丢弃过旧 update 的 fallback。数据近同分布、设备差异小或同步
collective 可接受时，原来的同步/仅重加权方案仍更可验证。`arXiv:2606.00271v1` 的 §3、§4 只支持 HeLoCo 在
作者 Non-IID 与设备异质实验中的 direction-aware correction；Limitations 不证明 outer momentum 对任意 optimizer、
staleness 或模型尺度都是可靠的当前轨迹代理。

<!-- source-family:SF-2026-ARXIV-2606-00271 -->

方向参考用来判断如何接纳更新；另一项选择是参数何时提交、动量何时刷新。[一个受限的异步 Local-SGD 对照](https://arxiv.org/pdf/2401.09135v1)在每次接纳 worker 的更新时都推进全局参数，同时累积伪梯度；只有达到约定的更新次数才刷新动量，间隔内保留旧动量状态。这不同于等缓冲满了才提交参数，也不意味着外层动量始终反映最新参数轨迹。恢复时要分别知道参数版本、上次动量刷新位置和尚未用于刷新动量的累计量；更低的等待时间不能代替同质量对照，模拟时间也不能当作真实集群净加速。<!-- source-family:SF-2024-ARXIV-2401-09135 -->

### 异步异构优化必须把 Runtime Heterogeneity 与 Objective Heterogeneity 分账

快慢 worker 并不只是调度问题：当不同 worker 同时拥有不同 local objective 或数据分布时，first/second-order similarity 与 weak interpolation 仍不足以保证异步算法恢复同构训练的时间复杂度。只有显式验证 strong interpolation、local PL 等更强前提后，系统才可采用接近 homogeneous 的乐观 wall-clock bound；平均 gradient 接近不能替代这个 Gate。<!-- source-family:SF-2026-ARXIV-2609-17483 -->

更强假设换取更紧上界，也缩小适用 workload。前提不成立时，应回退保守异构 bound、matched synchronous baseline，或重新平衡 shard/data ownership，而不是只把更多工作分给快 worker。现有结论受 convexity、smoothness、interpolation 与 computation model 约束，也不证明任意 LLM optimizer 或真实集群都达到理论 wall-clock。

### Sampling quality feedback 与通信 freshness

前面的到场机制改变实际参与人口，采样器也可以主动改变下一轮关注谁。对图训练，节点表示的训练充分程度与通信活动可提供反馈，但这个反馈必须与本来希望优化的样本目标区分；更常选某些节点，本身就会改变有限时间内的数据曝光。

FeLoG 用 embedding-quality feedback 优先 undertrained node；activity-aware sequence compression/选择同步降低 PCIe 与网络通信，round-interleaved pipeline 重叠下一轮 sampling 与当前 training。

这些选择把采样、同步与下一轮准备连在一起，也使质量 proxy、缓存版本与采用的样本人口相互耦合：quality feedback 可能偏置 sampling，选择同步会制造 stale embedding，流水只隐藏依赖允许的工作。需要分别观察采样权重、表示 freshness、完整训练质量与墙钟成本；graph workloads 与所测硬件不能证明 LLM training 或最终收敛等价。反馈失准或陈旧表示的误差无法验收时，固定采样、完整同步和原顺序执行仍是回退，而不是由局部通信节约批准新的优化目标。

<!-- daily-20260621:train-distributed-training:end -->

### 无中心异步聚合必须守恒在途质量

在有向、异步网络中直接平均收到的参数，会因发送频率与拓扑不对称产生偏置。push-sum 为每个参与者维护 numerator、denominator，并把 buffered message 与 in-flight mass 纳入同一守恒账本。

例如两端起始的“分子、分母”是 `(2,1)` 和 `(8,1)`，目标均值为 `10/2=5`。第一端把一半状态 `(1,0.5)` 发给第二端，消息未到时，两端本地合计只有 `(9,1.5)`，直接相除会误报 6。补上在途消息，总比值仍是 5。送达后，两端局部读数仍分别是 2 和 6；守恒只解释目标为什么没丢，不表示两端已经达成一致。恢复时若一端记录了接收结果，另一端却重发同一份消息，又会把这笔贡献算两次。

centroid dictionary 可压缩消息，但压缩误差和 staleness 也必须进入收敛条件。收益是无中心聚合仍能逼近正确平均，代价是恢复协议、消息状态和诊断复杂；可靠同步 collective 仍是更简单 baseline。现有证据依赖 bounded staleness、mixing 与 compression-error 假设，并只在 event-driven 模拟和较小视觉模型上验证。

<!-- source-family:SF-2026-ARXIV-2605-26162 -->

无中心训练若还要求保护节点内的单样本信息，必须声明消息在哪条边界已经被允许发布。可先在节点内完成有审计范围的随机私有化，再压缩相对双方参考值的增量；用于消除有向混合偏置的 push-sum 分母另行维护，不把压缩同隐私或网络混合归为一次操作。[DP-CSGP 的受限设计](https://arxiv.org/html/2512.13583v1#S3)只在发送内容是获准发布量的后处理、没有旁路放出额外信息时，才可沿用相应会计；实际保护单位、采样、轮数、参考状态和观察范围须明确。重试和恢复须保持参考与迭代身份、核对是否新增发布，不把所有重复与丢包自动算作原机制的后处理。零初态、固定并连通的有向图、混合矩阵及压缩误差条件也不能省，原论文的会计域与更强效用命题需分开。有限逻辑节点实验以通信 bits 比较，不给真实多机时延或隐私上线证明；稀疏索引、分母、同步与恢复、训练和独立审计都计费。任一条件不合时，保原已验私有训练或合规集中式聚合，不让少通信替代实际隐私与质量验收。<!-- source-family:SF-2025-ARXIV-2512-13583 -->

无中心学习也可选择不维持多份并行模型，而让一份 model 与 momentum 沿节点顺序更新。这里的具体扩展不在“模型环行”本身：根据已使用的累计 label histogram 分配各 node 的整数 mini-batch 数，必要时跳过 node；route 按分配的 batch 数降序，并让上一轮最后的 node 成为下一轮首站，再把量化 momentum 随模型传递。这用更接近均衡的 label exposure 限制连续局部更新偏移，却改变数据的使用权重；均衡 label 是所选目标，不自动等于自然 population objective。它是并行 consensus 的替代分支，不是以同一同步训练语义获得免费通信减少。<!-- source-family:SF-TRAMFL-CCNC2024:extension-2610-07859 -->

这种计划支付 label 统计、整数分配、route 状态和串行循环时间；[Tram-FL 的小规模图像模型评价](https://arxiv.org/html/2610.07859v1)比较通信字节与更新次数，不授 wall-clock time-to-quality，momentum 降到更少 bits 也增加收敛所需更新。其 reliable-link/no-churn 假设没有处理动态失联、异构带宽或全资源联合调度；传递 model/momentum 时绑定版本、在失联时停止并从有效状态恢复是工程要求，不是论文已证明的容错协议。不上传 raw data 仍不能证明共享 histogram 的隐私。串行成本、目标重加权或统计泄露不可接受时，原有并行 consensus、合规聚合或集中训练继续成立。

## 正确的并行策略选择顺序

<!-- source-family:SF-2026-ARXIV-2605-27678 -->

多模态模型若把 vision encoder、projector 与 language backbone 当作一个同构 Transformer 做统一 TP/PP，控制面最简单；但各模块的算子形状、activation 规模与通信方向不同，同一布局会在某些边界产生不必要的重分片或显存峰值。更一般的方案让每个 module 拥有自己的 parallel layout，并把跨模块边界表示成显式 communicator：forward 负责 activation transform，backward 负责对应 gradient transform，二者共享可验证的 tensor/layout identity。

这样可让每个模态模块选择更匹配的切分，却把 layout graph、双向通信、初始化顺序和 failure recovery 变成 runtime state；任一边界错配都可能在 forward 正常、backward 才失败。结构接近、规模较小或跨模块流量不主导时，统一布局仍更容易复现；异构模块规模与瓶颈明显时才值得承担独立布局。作者结果证明的是披露模型与拓扑上的受限收益，不是所有多模态训练都应拆分布局。

1. **建立最小配置 profile**：model-state、activation、workspace、step time。
2. **识别首要约束**：capacity、compute、communication 或 data input。
3. **选择最小直接机制**：能用 DP 不先引入 PP，activation OOM 不误用 ZeRO。
4. **确定数学 layout**：tensor/layer/state 怎样切，保持哪些不变量。
5. **映射物理 topology**：高频 communication 放在合适链路。
6. **验证 memory 与 performance model**：估算不是只看启动成功。
7. **验证 convergence 与 restore**：固定 batch loss、短程训练、checkpoint resume。

并行策略不是一次性静态答案。Model shape、sequence length、MoE、cluster topology 和目标 batch 变化后，需要重新 profile。

自动规划的搜索预算也要用同一训练目标结算。对每个通过语义和显存验证的计划，把搜索与验证时间、预计可复用训练步数乘实测步时、以及必要的重规划时间加起来再比较。[Rhino v1](https://arxiv.org/html/2302.08141v1#S7.SS5)用张量边界粗分计算图，先做子图搜索再组合布局。在同一 FP32、隐藏宽 512 的 GPT SPMD-only 对照里，超过 36 层、约 3 万 HLO 指令后，子图搜索在 2 GPU 的实验中更快，但所得计划在 V100 M8 平台上实测步时比同系统全图搜索慢约一成。额外的 All-to-All 只是作者提出的可能原因，不是隔离验证的归因。短跑或频繁换形状时，较便宜的搜索或既有手工布局仍合理；只有后续的步时差能覆盖额外搜索成本，才值得扩大搜索。搜得更快不等于整次训练更快，性能对照也不替代分片等价与收敛验收。<!-- source-family:SF-2023-ARXIV-2302-08141 -->

## 小规模仿真只能验证 Control Path，不能替代真实规模证据

直接占用完整集群最接近生产，却昂贵且难以复现故障。另一条分支只执行少量真实 ranks，其余参与者由通信/计算模型虚拟化，使 process-group、collective schedule 与 failure-control path 能在小硬件上重放。Emulator 拥有虚拟时间和 participant state，训练语义仍由真实 rank 与冻结 graph 决定。

这种方法提高诊断可达性，却引入 fidelity error：contention、data-dependent kernel、topology 和异步反馈可能未被准确模拟。评估必须对真实小规模或可取得的大规模 trace 校准，并报告误差；当问题依赖真实网络尾部、硬件故障或收敛轨迹时，仍需真实集群 replay/canary。

<!-- source-family:SF-2026-ARXIV-2605-15617 -->

拿不到完整集群 trace 时，还可以在一张设备上逐个执行 rank，采下真实计算路径，把通信留为带组别和消息大小的占位符。[Echo v1 §4–6](https://arxiv.org/html/2412.12487v1#S4)把 collective 的同步等待与执行分开建模，再沿跨 rank 依赖拼接时间线，例如流水线下一阶段的前向必须等上一阶段的激活。即使通信与计算落在不同 stream，也可能争用 SM、cache 或 DRAM，不能用两者单跑耗时的最大值代替重叠耗时，所以还要按测量校准的模型修正重叠段。作者以 H800 上的 Megatron-LM GPT 配置对照单步时间（§8.5、图 13），这不是训练吞吐提升，也不证明收敛、任意拓扑或 MoE 专家并行已通过验证。估时适合筛并行计划；框架路径、同步规则或资源竞争变了，仍要重新采样并用实跑验收。<!-- source-family:SF-2024-ARXIV-2412-12487 -->

若连逐 rank 执行的成本都需要避免，还可在编译前端已完成 AOTAutograd、而后端优化尚未发生的位置，取得各 rank 的 FX graph；用 CPU fake/meta tensor 执行形状与算子路径，再导出带 host/device 依赖的 workload DAG，交给计算和网络模型估时。Capture 的位置决定哪些选择已经冻结、哪些后端 pass 仍可作为搜索变量；standard collective 也不必预先固定成 Ring。这使执行前的规划更便宜，却不产生真实 tensor 值，也不能覆盖未被捕获的数据相关控制流或 custom operator。<!-- source-family:SF-2026-ARXIV-2604-17550 -->

[Flint v1 的必要对照](https://arxiv.org/html/2604.17550v1)将真实 GPU、执行后 trace 加模拟器、执行前 graph 加同一模拟器三路比较，用来区分 capture 误差与成本模型误差；operator 数接近不能替代数值或完整 runtime 验收。Compute duration 仍可依赖单 GPU 离线 profile，meta SDPA 的错误 lowering 还需修改接口，因此 cluster-free 不等于没有测量或维护成本。多 rank CPU 执行、重捕获、profile 与搜索全部计费；模拟的 64-rank reorder 或特殊网络倍数不授真实训练提速。动态路径、后端或拓扑失配时，保留真实 trace/emulation 和原训练计划，再用实跑校准，而不把编译图当作生产性能证书。<!-- source-family:SF-2026-ARXIV-2604-17550 -->

若要探索的模型或并行组合还不能在现有前端执行，也可先从符号模板合成workload，而不把缺少trace当作已有性能证据：给tensor同时标明shape、replica/partition/partialsum，分别推导producer产出的布局与consumer需要的布局，再按收集/分发语义匹配collective，graph分区边另生成send/recv。[受限符号图生成器](https://arxiv.org/html/2511.10480v1)将图结构与数值实例化分开，使shape/并行旋钮可复用；插入通信只满足所建模板的布局义务，不验证真实kernel、数据相关分支或训练数值。成本仍须接实测profile/网络模型，最后use立即释放的理想内存也不同于allocator保留、初始化和workspace峰值。应分别校准算子/通信volume、时序和真实peak，更多模拟ranks或较小生成器内存不是同规模实机验证；模板、实例化、profile、模拟/搜索与真实回放全部付费。缺失动态路径、融合/路由/内存假设或拓扑支持时，保真实trace、框架capture/emulation与已验静态plan，不由一张自洽DAG或小平均误差签发任意集群SLO和收敛等价。

<!-- source-family:SF-2025-ARXIV-2511-10480 -->

单rank分析还要把“通信何时完成”与“完成后读到什么值”分开。结构/计时回放可用recorded或estimated duration模拟异步Work的submit→complete→wait，让本rank真实计算继续；若要复现远端扰动在本rank的数值症状，则必须另有与该execution对应的post-communication payload和本地输入/state，在消费者读取前恢复。估算时间不能补造缺失peer的数值执行，value replay也不重建远端根因。[RankLens的受限实验](https://arxiv.org/html/2610.18009v1#S3)支持这种边界：wait重排预测快23.60%，实跑仅14.75%，说明contention仍可遗漏；它不是任意规模job的等价或性能证书。真trace/payload先要由真实运行取得，采集、存储和事件匹配均付费；执行路径或payload不匹配时只保结构诊断，回到真实多rank replay验数值与性能。<!-- source-family:SF-2026-ARXIV-2610-18009 -->

若成本主要来自 packet-level 网络仿真，还可把共享 switch port 的 flow 组织成竞争 partition，在受测 CCA 已进入稳定窗口后跳过部分事件；复用 transient 的 flow-contention graph 也可减少重复收敛计算。这不是只把全局 clock 向前移动：各 partition 的 event timestamp 必须局部推进，稳定 port 仍保留 shared-buffer occupancy，否则会改变其他 port 的可用 buffer 与丢包时刻。新 flow、完成或 reroute 截断跳点，实时 interrupt 则需要可恢复的 skip-back，原 packet DES 仍负责恢复不稳定阶段。<!-- source-family:SF-2026-ARXIV-2602-10615 -->

这些加速交换了 detector/window/threshold、局部时间恢复与抽象 cache 的复杂度。仅含 rate/link-overlap 的图不是完整 CCA/packet state，图同构不自动授任意路径或外部状态等价；局部稳定也不能保证无限未来稳定。[Wormhole 的有限对照](https://arxiv.org/html/2602.10615v1)中，加入 memo 比只跳 steady-state 有更高误差，真实训练 trace 的端到端时间估计误差为 3.02%，模拟器运行更快不是 GPU 训练更快。拓扑、CCA、共享 buffer、流形态或尾部问题改变后，需重新校准误差并保留完整 packet 仿真/真实 replay；不能拿模拟器倍数替代模型收敛或生产性能证据。

## 可观测性要同时覆盖模型与系统

至少记录：

- Global/effective tokens、loss 与 gradient norm。
- Step time 及 forward/backward/optimizer breakdown。
- Collective type、bytes、duration 与 overlap。
- Per-rank memory peak、OOM headroom。
- Pipeline bubble、stage imbalance。
- Input wait、straggler 和 hardware errors。
- Checkpoint pause、throughput 和 restore result。

Model FLOPs Utilization 可以描述硬件计算单元使用情况，但不等价于 end-to-end tokens/s 或训练经济性。更高 MFU 若伴随更差收敛或不可恢复 checkpoint，仍不是有效训练。

训练框架的取舍还包含完成维护实验的成本，而不只包含训练本身的吞吐。[一条受限框架对照](https://arxiv.org/html/2605.31463v1)固定 coding agent 与任务，分别记录会话时间、活跃 GPU 时间、回合、上下文和输出量；较扁平、少隐式解析的代码可降低本地定位压力，却牺牲跨模型共享更新和功能覆盖，未测传播任务不能按较少代码行宣布胜出。程序化 skill 在固定流程下可减少 agent 侧反复探索，而 GPU 工作未必减少。所有任务成功只说明相应验收通过：finite loss/score、trace shape 或几个代码规则不等完整训练语义和模型质量。环境制备、失败运行、profile、独立核验及跨模型回归仍须计费；任务覆盖、数值/质量或总费失配时保留成熟框架与原共享抽象，不让维护便利替第35–41章的训练不变量签证。<!-- source-family:SF-2026-ARXIV-2605-31463 -->

## 通信压缩必须把编解码写进 Critical Path

前面的稀疏 support 决定“传哪些位置”，这里再问“这些位置怎样编码”。带宽主导时减少字节有价值；高带宽或小消息下，编码、同步和 metadata 反而可能成为新瓶颈。有损路径还改变实际更新，必须将数值误差与纯传输成本分开。

先判断现有求和操作能否保留需要的信息。沿用 `[2,4]` 与 `[4,0]`，若只传各自最大的值，收到 `4+4=8` 却不知两者分别属于第二列、第一列。补上坐标只能还原截断后的和 `[4,4]`，不是 `[6,4]`。即使坐标对齐，假设解码值等于码乘尺度，两个整数码都为 2，各自尺度却是 1 和 3，解码后应相加为 8；同样的码和 4 若来自 `1、3`，结果却是 10。知道两个尺度也无法从码和反推。必须先对齐位置与数值单位，或分别解码，再讨论误差、分母和传输量。

每台机器只送 top-k 并不限制它们相加后的支持集：各机选择的位置可以不同，分片的下一个发送者仍可能见到更密的部分和。[SparDL 的有界做法](https://arxiv.org/html/2304.00737v1#S3.SS2)在分片规约的中间发送边界重新裁剪，没发出的部分可由执行这次裁剪的 worker 继续保存，而不是另发回最初生产者。这个残差应与分片、轮次和压缩顺序一起恢复；不同汇聚顺序若分别重做 top-k，可能破坏副本一致性。论文的六节点 GbE 比较只验证所设密度与模型；全账还要计坐标、重复选择、残差驻留和到给定质量的累计时间。残差或副本状态不能核验时，保留完整规约或已核实的较弱压缩，不由首跳字节判断收敛或净提速。<!-- source-family:SF-2023-ARXIV-2304-00737 -->

低精度传输不要求低精度逐跳归约。对于已完成本地 FP32 累积的 DP 梯度，[MegaScale-MoE](https://arxiv.org/html/2505.11432v1#S5)先把欲发送的梯度转为 BF16，以 All-to-All 把各源 rank 的未归约分片送给拥有该分片的 rank，再用 FP32 求和。相对直接在环上反复传递并舍入低精度 partial sum，这一路径只在输入网络前一次转低精度；已经丢掉的位不会因接收端转回 FP32 而恢复。接收峰值也不是自动下降：该实现复用原 FP32 缓冲的两半来装压缩输入与交换输出，换了布局、消息大小或硬件仍须重算峰值、同步及计算成本。受测 loss 曲线只验证指定配置；带宽足够、低精度误差不合格或 All-to-All 的代价抵消时，完整精度 ReduceScatter 仍是合理路径。

<!-- source-family:SF-2025-ARXIV-2505-11432 -->

Tensor Parallel 的 activation codec 还必须针对数值分布定义变换链：低能量输入先以 RMS scale `α` 缩放，再做 FWHT 分散幅值，变换后以 absolute maximum scale `s` 量化。`α` 与 `s` 是两个不同 metadata 身份，receiver 必须用匹配的 inverse transform、精度与版本恢复；它是有损 activation 通信，不改变 collective 的同步和完成责任。<!-- source-family:SF-2026-ARXIV-2604-24088 -->

额外 transform、量化与解码进入 critical path，应以通信加 codec 总时间和训练质量联合验收。作者设置中的 FP8 与 INT8 表现不同，不能外推 INT8 普遍不可用或某个低比特格式普遍安全；低能量假设失配、重建误差超界或 codec overhead 支配时，回退原 BF16/FP32 TP 通信。

存储和通信精度不必等于 GEMM 精度。没有原生 FP4 Tensor Core 的 Hopper 仍可在 MoE 前向 dispatch 前把 activation 打包为 MXFP4，并以低比特保存重计算副本，接收端再直接转换为 FP8 计算操作数；combine 保留 BF16，反向通信则可继续用 FP8。这样减少的是驻留与传输字节，不是获得原生 FP4 算力。直接转换还要同时对齐 E2M1/E4M3、32/128 元素的 scale 粒度及 row/column layout；若绕经 BF16 或把转置拆为额外全局读写，编解码成本可能抵消通信节省。前向和反向的收益也不同，不能把一种 codec 无条件铺满训练图。

这条选择的端到端价值还取决于 activation memory 是否限制重计算策略。[受限的 Hopper MoE 证据](https://arxiv.org/html/2603.02731v1#S4)中，671B 模型在相同重计算范围下并没有吞吐加速，收益来自内存余量允许少重计算；236B 的若干同范围比较甚至更慢。因此需同时验收 codec 时间、memory headroom、重计算范围与数值误差，而不是把较少字节换算成同比吞吐。代价是额外 scale/layout 状态、转换 kernel 和量化误差；稠密投影、反向梯度或内存不紧张时，原 FP8/BF16 路径仍可能更合适。其收敛比较只覆盖 16B 模型和 160B tokens，不能据此保证 671B 完整训练轨迹或任意路由配置。<!-- source-family:SF-2026-ARXIV-2603-02731 -->

带宽昂贵时，压缩 collective payload 是合理选择；但若只计算网络字节而忽略 GPU 上的 encode/decode，瓶颈只是从链路迁移到计算 critical path。更完整的 contract 需要同时记录 tensor 分布假设、bit-exact requirement、collective-aware layout、编解码 kernel 时间与 adaptive fallback。基于 exponent 的无损编码在观测分布接近假设时可以减少通信，却以额外 kernel、格式切换状态和 workload-specific normality 假设为代价；当压缩后端到端步时没有下降时，应回退原 collective，而不能用压缩率替代训练吞吐证据。

<!-- source-family:SF-2026-ARXIV-2604-27844 -->

梯度压缩进一步下沉到 CXL memory controller 时，host/GPU 不再独占 collective 的数值语义。Controller 可以在 memory-side 进行低比特聚合以减少搬运，但 admission 必须按 workload、layer 与 training phase 选择，并保留逐 tensor 的 FP32 All-Reduce recovery path。它以 controller 状态、量化误差和更复杂的 failure recovery 换带宽；某些更难 workload 的失败说明近似路径不能无条件覆盖全部层。没有足够数值监控、CXL controller 不可验证或重放成本过高时，标准 FP32/BF16 collective 仍是正确基线。公开结果只覆盖论文的 ResNet/DistilBERT、模拟与 FPGA plausibility，不构成大模型训练的通用吞吐结论。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-15045 -->

<!-- semantic-body-binding:SF-NCCLZ-COMPRESSION-ENABLED-GPU-COLLECTIVES-WITH-DECOUPLED-QUANTIZATION-AN:start -->
进一步把 quantization、entropy coding 与 collective primitive 解耦，可以让 device-side selector 按 tensor/phase 选择
codec，并把编码、传输和解码重叠起来。它改变的是 communication execution plan，而不是 collective 的数学语义：
runtime 必须保留 logical tensor identity、允许的误差或 lossless contract、codec revision、fallback 与完成顺序。
选择器若只追求压缩率，可能因 kernel overhead、不可压缩分布或数值误差让 step 更慢甚至改变收敛；因此验收单位
必须是端到端 collective/step time 加训练质量。小 payload、高带宽互连或分布漂移时，原生 NCCL path 仍更合适。
作者在科学数据、梯度和合成 workload 上的峰值加速只属于其硬件、payload 与 codec 合同。
<!-- semantic-body-binding:SF-NCCLZ-COMPRESSION-ENABLED-GPU-COLLECTIVES-WITH-DECOUPLED-QUANTIZATION-AN:end -->

多跳 AllReduce 还要区分压缩本地梯度与压缩沿途 partial sum：receiver 先解码、累加，再重新量化发往下一跳，后续值域与误差因而取决于已经合并多少贡献及拓扑，而不只是最初的 bit width。group budget、scale 与 hop 顺序要共同核验；metadata allreduce、解码/累加/重编码的 HBM 访问和 kernel fusion 都进入总成本，最终仍以训练质量与 step 时间验收。[DynamiQ 的受限证据](https://arxiv.org/html/2602.08923v1)比较了有限 Ring/Butterfly 路径，但到64worker的是模拟，不证明扩容保证；compute-free 等流量下界也不是低比特算子已执行的 benchmark。它用更多 codec 与数值管理换带宽，低比特误差或额外访问抵消收益时，应提高通信精度或回退完整 collective，不由压缩率直接选择拓扑。<!-- source-family:SF-2026-ARXIV-2602-08923 -->

另一条分支不要求归约端先将各 worker 的张量恢复成浮点。若各 worker 共有一个等距量化格，整数位置的和、共同的尺度与实际贡献数足以恢复量化值的平均；若码本不等距，索引和不能恢复值的和，必须先把每个索引查表映到共同格上的整数位置，再以足够位宽累加。这样把完整反量化移到归约之后，软件 PS 或可编程交换机能承担整数聚合，但查表、各 worker 的范围对齐、尺度与位宽开销、聚合后的回传和有损截断都没有消失。[THC v1 §§4–5、8.1](https://arxiv.org/html/2302.08545v1)的收益只在作者四 worker、100G、默认 4-bit 原型与指定目标质量的对照中成立。还须验完整步时与达标所需步数；共同格、数值预算或聚合设备不合时，保留更高精度归约或先解码再聚合。<!-- source-family:SF-2023-ARXIV-2302-08545 -->

稀疏表示的收益还取决于 collective 进行到哪里，而不只取决于输入零值比例。AllGather 的 shard 可压一次后原样转发；ReduceScatter 的 partial sum 会逐跳填入其他 rank 的非零值，继续使用同一稀疏格式便可能得不偿失。[Pici/SpCCL 的受限实现](https://arxiv.org/html/2607.04676v1#S4)用 bitvector 与分块 prefix metadata 减少位置成本，并按实际稀疏度、inter/intra-node链路与RS→AG阶段决定 sparse/dense 转换，消息还需携带格式和大小身份。这种无损 codec 只在既定算法与数值约定下保持输入张量的归约语义，不承诺任意 NCCL 实现的 bitwise 等价，也不等于训练前的有损 gradient pruning 已无损；后者及 error-feedback 仍须独立验收。encode/decode、staging、更多channel占SM和调参都进入完整步时，小消息或稠密化抵消收益时回退dense collective，不由少bytes或局部同步加速批准收敛、任意拓扑或生产净速。<!-- source-family:SF-2026-ARXIV-2607-04676 -->

无偏通信估计也可以由一组本来有偏的压缩表示构造，而不要求每个压缩器单独无偏：以零表示作为level0（非零base须另加），把相邻level的重建差组成望远镜和，随机选择一份差额并除以其正的选择概率；只有最高level真正回到原向量、各所需差额都有正概率时，其条件期望才还原原更新。[受限多层估计分支](https://arxiv.org/html/2507.05508v1)因此改变的是estimator，不是让任意现有quantizer自动取得无偏资格；Top-k的某些配置还等价于重要性采样。稀少level的大权重可能放大variance，应共同验期望bit数、方差、完整优化质量与墙钟，不能由不用额外error-feedback状态推零成本。双level压缩、排序/索引、概率维护、传输及独立训练回归都计费；identity端点、概率或净质量预算不合时，保已核无偏压缩、可信误差补偿或完整精度collective，不由较少bits/epochs批准生产净速与任意训练收敛。<!-- source-family:SF-2025-ARXIV-2507-05508 -->

有损gradient的压缩强度还可以消费各pipeline stage实际拥有的同步窗口，而不让所有阶段共用一个rank：先用采样统计提出本窗rank候选，再按实测编解码/网络成本及DP就绪时点，给较早就绪、等待余量较多的stage保留更大rank，以较少信息损失换取仍不延长整步的传输。[受限阶段对齐分支](https://arxiv.org/html/2511.10333v1)保warmup、rank上下界与相邻窗口变化限制，但这只是候选分配，不是entropy下降就已证明训练信息减少或实际误差受控。边际entropy/variance不决定矩阵谱尾，Gaussian或iid近似、绝对重建误差与最终质量亦不能互相替代；须绑定gradient/base与stage身份、采样/统计口径、rank/刷新时钟、实测允许窗口及真实codec，再同时验各stage重建误差、完整step和达到同质量所需步数/下游任务。更高带宽、profile漂移或clip后的窗口不匹配仍可能使对齐失效；采样与模型/profile、warmup/重分配、编解码通信和全部质量回归都计费。谱形、窗口或净质量预算不合时，保较保守固定rank、可信误差补偿及完整BF16/FP32 collective，不由较少通信时间或局部相同PPL批准所有任务无损、最优rank与完整训练收敛。

<!-- source-family:SF-2025-ARXIV-2511-10333 -->

把原来两张卡改作流水线的前后两级，第二张卡送回的是**当前微批的激活梯度**，不是两个副本可直接求和的参数梯度。[Optimus-CC v1 §5](https://arxiv.org/html/2301.09830v1#S5) 的阶段间反向压缩只针对排空时暴露在关键路径上的消息：发送低秩近似，把未传出的残差加到下一微批的激活梯度里。若稳态传输已被计算盖住且没有明显资源争用，再压缩只会多付编解码和近似误差。

还用 `[3.5,1]` 作为目标。本书构造两个同形微批，取线性层 `Y=XW` 的输入 `X₁=1、X₂=3`，已含损失权重的输出梯度 `G₁=[0.5,1]、G₂=[1,0]`。于是 `X₁ᵀG₁` 和 `X₂ᵀG₂` 恰好是原例两份加权贡献。若第一批少传 `E=[0.25,0]`，第二批完整补回，收到的 `G₁−E` 与 `G₂+E` 之和不变，参数梯度却变成 `[0.25,1]+[3.75,0]=[4,1]`。原因是残差换了乘数：近似值减原值为 `(X₂ − X₁)ᵀE`。输入相同或差值与残差正交时，这一项才消失；还要核实形状和位置能对齐、末批残差怎样处理。这里隔离一次传输误差，不是说如此小的向量也值得低秩分解。

[作者的 GPT 实验](https://arxiv.org/html/2301.09830v1#S9.SS3)中，去掉排空时段限制曾导致发散；改压前向激活也曾发散，不能沿用反向累积的理由。表 4 的 GPT-2.5B 即使加了残差反馈，WinoGrande 仍为 60.62%，低于未压缩的 62.19%。低秩因子和残差还占显存。<!-- source-family:SF-2023-ARXIV-2301-09830 -->

决定是否启用时，要测的是消息就绪到下一消费者能够开工的时间。假设原传输 6 ms，压缩后传输 2 ms，串行编解码共 3 ms，另一条独立计算路径耗时 `C`，两路同时开始且无争用。两路汇合要等 `max(C,6)` 或 `max(C,5)`：`C=8` 时一毫秒也没省，`C=3` 时只省 1 ms。若压缩争用显存带宽还拖慢了计算，就要换入实测的新 `C`。在同一批数据、布局和硬件上对齐各阶段就绪、编解码、实际收发、等待与排空时间，再比整步时长、峰值显存和达到同等质量的总时间。整步没缩短或下游质量不达标，仍保留未压缩传输。

### Collective Tail 迫使网络拥有显式故障路径

单路径、单平面网络在规模较小和拥塞稳定时易于运维；同步训练扩大后，一个流碰撞或链路故障就会被 collective barrier 放大为全局 step tail。多路径 transport、冗余 Clos plane 与显式 failure bypass 能降低相关故障和热点，但会引入路径重排、额外容量、控制面一致性与更复杂的观测。网络优化必须以 collective completion time 和恢复语义验收，而不是只看平均带宽；规模不足或故障域简单时，单平面仍可能是成本更低的选择。[受限证据：arXiv:2605.04333v1]

<!-- source-family:SF-2026-ARXIV-2605-04333 -->

故障路径也可以在分配任务之前由物理拓扑一起决定。[InfinitePOD 首版 §4–7](https://arxiv.org/html/2502.03885v1#S4) 提议用可切换光收发器把若干相邻计算节点接成 TP 所需的高速环；若有预留的跨跳链路，可绕开隔离故障节点。这样，调度器不只挑空闲 GPU，还须为 TP 选可构环的节点顺序，并将其他并行流量的跨交换机代价算进去。光路连通只证明剩余节点可以通信，不恢复失效 rank 的模型状态或提交在途 collective；备用链与相关故障、重配置时间和运行时恢复仍须分开验。论文小集群用固定光模块手工重接，较大部署依赖模拟；不能据此宣称在线切换、任意多任务或训练吞吐已验。能选连续高速域且故障模式可控时可考虑这一路径；否则静态拓扑、通用网络分流和已有重启路径仍成立。<!-- source-family:SF-2025-ARXIV-2502-03885 -->

增加可选路径后，路由策略还必须装得进交换机的执行域。共享 round-robin 指针可以协调不同输入 pipe，却会引入跨 pipe 的原子访问；一种实现分支把指针按目的 edge 与 packet-size class 分组，分别放进各 pipe，以本地 atomic read-modify-write 选择路径。它降低协调要求，却失去跨输入 pipe 的合并调度能力，并增加映射与指针状态。交换机只拥有本地 forwarding 选择，训练 runtime 仍拥有 collective 的归约、完成与故障提交，不能因 packet 已转发就释放 step barrier。<!-- source-family:SF-2025-ARXIV-2507-21372:extension-2610-07230 -->

[Ofan 的当前实现扩展](https://arxiv.org/html/2610.07230v1)支持这种共享策略到 pipe-local 实现的取舍，不把既有 disjoint routing 原理重新视为新贡献。Tofino/P4 资源评估与限定 Clos、链路和 collective 的 htsim 结果是不同证据，后者不是完整训练实测；指针、映射表及 pipe 数付出 SRAM 和控制成本。故障后的负载要按存活路径重新归一，混合升级的收益也不必线性增长。硬件无法实现原子选择、路径状态不可靠或整体 completion 未改善时，既有路由与传输恢复仍是合理基线，不由仿真保证任意集群的吞吐或故障安全。

<!-- semantic-body-binding:SF-AVOIDING-CROSS-DATACENTER-COLLECTIVE-CONGESTION-VIA-DISAGGREGATED-BUFFER:start -->
跨数据中心 collective 还会遇到另一种尺度错配：远端链路发生短时丢包或拥塞时，传统端到端 congestion control 的
反馈周期可能长于同步 step 可容忍的 tail。Switch-disaggregated buffer 可以在 destination domain 暂存被丢弃的
packet、拥塞消退后再 drain，使恢复控制靠近故障位置；但 buffer owner 必须携带 flow/collective identity、容量、
ordering、expiry 和 failure semantics，不能把暂存成功当作 collective completion。收益是隔离瞬态拥塞，代价是
交换机/外置内存、buffer exhaustion、重排与新的故障域。单数据中心、稳定链路或硬件不可控时，端到端 transport
与保守 topology 仍是正确回退。当前证据不覆盖任意 WAN、长期分区或完整训练收敛。
<!-- semantic-body-binding:SF-AVOIDING-CROSS-DATACENTER-COLLECTIVE-CONGESTION-VIA-DISAGGREGATED-BUFFER:end -->

## Activation Compression 必须服从 Operator 语义

activation memory 成为瓶颈时，直接压缩所有张量看似比 checkpoint/rematerialization 更省计算，但反向传播并不会以同样方式消费每个 activation。在线性路径中，无偏压缩误差有机会被纳入梯度方差分析；跨越非线性、归一化或离散路由后，同一误差可能改变执行分支，不能再被当作普通噪声。可维护的计划因此是 operator-aware 的：只对满足误差契约的路径压缩，其他路径保持精确、重算或使用更保守的表示。

低秩因子复用减少存储与通信，却增加编码开销、秩选择和梯度方差；rematerialization 保持数值语义，却用额外 FLOPs 与更长 critical path 换内存。两者不是线性替代关系，应按 layer、operator 与硬件带宽共同选择，并保留未达到误差或收敛阈值时的精确/重算 fallback。旧的全精度保存对于小模型、计算昂贵但内存充足的 workload 仍可能是最简单且最稳定的方案。

<!-- source-family:SF-ACTIVATION-GRADIENT-COMPRESSION -->

选择压缩位置时，还须分清当前前向计算与留给反向的保存表示：先用完整输入算出原输出，再把求导所需的activation分解为低秩因子，反向重建近似值来计算导数，可以不扰动这一次forward，却仍改变后续梯度和训练轨迹。对pre-norm单元，归一化的输出同时是下游算子的输入，因此可让两者共享一份压缩后的保存值，并另存较小的RMS统计，而不是分别保存两份大张量；缩放因子非零、归一化细节与反向消费方式仍须独立核验。[受限保存路径对照](https://arxiv.org/html/2509.23472v1#S3)支持这类复用，不把它升级为任意算子的精确或无偏反传：均匀抽行可能漏掉高能方向，较小rank也可能明显损伤语言或视觉质量。原activation的瞬时峰值、抽样与QR、因子驻留、反向重建及checkpoint重算都要计费；少存activation不等总训练显存或墙钟同比下降。误差、分解开销或质量不合算时，保留精确保存、重算或较保守rank，不由前向输出未改认证整次训练无损。

<!-- source-family:SF-2025-ARXIV-2509-23472 -->

在线性 operator 的误差合同内，纯 principal 截断会丢 tail，纯随机投影又会把主空间能量转成方差；令 $n$ 为 activation 特征维度，保留 $r_1$ 个主方向组成 $Q_1$，在其正交补重新采样 $r_2$ 个正交基组成 $Q_2$，以 $\widetilde X=XQ_1Q_1^T+kXQ_2Q_2^T$、$k=(n-r_1)/r_2$ 重建。固定 $X,Q_1$ 且 fresh isotropic sampling 才给条件均值 $X$；低 tail-energy 假设支撑局部方差界，不认证每个 optimizer 或所有压缩器最优。上游 gradient 固定时，activation 的无偏性可传给线性 weight gradient；非线性、FlashAttention 与归一统计不能自动套该保证。<!-- source-family:SF-2026-ARXIV-2602-23111 -->

[受限 hybrid-rank 消融](https://arxiv.org/html/2602.23111v1)支持保主空间与随机补空间的组合，但工程上每500步复用 basis 与每步 fresh 的条件不同：旧 $Q_2$ 可能与后续 activation 相关，若只更新 $Q_1$ 也不保证旧 $Q_2$ 仍处于其正交补。因此 lazy/nonlinear 只保作者经验，不借定理签逐步无偏；实现应另核重新采样与同步basis的条件。SVD/QR、projection 与basis存储付费，4×A800 的 Llama-1B 固定 batch64 实际由156h变179h，扩大到96才117h，收益是 memory headroom 改变batch，不是同batch免费提速。不同LR、OOM半batch和未给seed数量/CI也限制归因；误差或总成本不合算时，保留精确保存、重算或更保守的rank，不能把activation节省改写为通信梯度压缩收益。

内存压力也可以通过改变哪些分支参与反向来缓解，而不把前向读取范围一起缩小：先预训练可逐区域执行的局部编码器/解码器，在较低分辨率的latent上交换全局context，再把区域条件送回decoder；所有区域仍可提供前向信息，但微调时可以冻结encoder，或只让随机选定的部分区域保留反传。[受限训练对照](https://arxiv.org/html/2509.10186v1#S4.SS3)中，全量context微调的峰值反而高于整域训练；只训context与部分decoder虽省显存，却需更多epoch，预计算latent也仅被提出而未在该实验执行。这不是保持原梯度的重算，未给抽样重权就不能自动承诺无偏更新；应分别绑定前向支持、冻结参数与encoder版本、反传抽样及条件注入路径，计入局部预训、全域forward、context、缓存生成和达到同质量所需的全部更新。局部质量、边界一致性或总费用不合时，保留完整反向、精确保存或重算及原整域训练，不从较小显存峰值签发无损或净加速。

<!-- source-family:SF-2025-ARXIV-2509-10186 -->

## Training Memory Contract 必须覆盖组合峰值

压缩或 offload 一份张量，只降低它在特定区间的驻留。整步是否可行取决于同一时刻所有 live objects 的和，而不是各组件单独测得的最大节约；共享 tensor 的最后 consumer 未退出前，也不能因为某条分支已搬出就记成释放。下面把局部节省重新放回完整生命周期。

只测 steady-state activation 或 optimizer state，会漏掉 expert dispatch、vocab projection、checkpoint boundary 与 optimizer update 在不同阶段形成的峰值。更可靠的合同记录每类峰值的 owner、lifetime、并行 layout 和组合顺序，再选择 streaming、recompute 或分块；局部优化若把流量转移到 host/network，必须在同一 step budget 中结算。<!-- source-family:SF-2026-ARXIV-2609-14306 -->

组合策略增加 host traffic、重算和执行顺序复杂度，且作者模型/parallel layout 不能外推。无法同时验收 correctness 与 peak bound 时，应回退逐项 bounded baseline，而不是叠加多个优化后只看是否 OOM。

能跑不能决定哪档值得训练。硬件固定且目标是更大模型时，先给最低可接受吞吐再比较模型上限；若目标是提高设备利用率，可固定模型与硬件并扫 batch，建立峰值吞吐曲线。这是选档方法，不是等质量证据，因为 batch 也可能改变收敛。硬件可换时，再按固定工作设置测每步时间与租赁费。[GPT 6.7B 的单节点 A100 对照 Fig. 7](https://arxiv.org/pdf/2303.14633v2)中，普通重算让 4 卡配置装得下，但每步反而比 8 卡、不重算的配置更贵。少卡与低峰值只表示可行选项增加；同质量下的总成本还要按实际单价、设备用量和达到目标所需步数重新核算，不能从单步值推出。<!-- source-family:SF-2023-ARXIV-2303-14633 -->

即使同一时刻的 live objects 装得下，在线 caching allocator 也可能因空闲块分散而无法满足下一次分配。训练步骤的分配顺序稳定时，可以从 trace 记录请求大小、分配与释放时点，在预分配池中规划地址：生存期重叠的对象不能占同一段地址，不重叠的对象才可复用。[STWeaver 的受限实例](https://arxiv.org/html/2507.16274v1)把稳定请求走计划、动态请求只在安全可用的区间复用、放不下再走原 caching allocator 分开。微批顺序、重算或 MoE 路由改变后，要重验请求和最后 consumer 的时序，不能把 trace 中的释放当成跨流完成保证。验收时分开看同一时刻的活对象、allocator 的预留峰值和动态回退；峰值 allocated / 峰值 reserved 不是逐时碎片率，较少预留也不等于较少活张量。trace 采集、计划合成和回退都计入预算；轨迹不稳或摊不平时，普通在线分配仍合理。能让原本 OOM 的配置跑起来是容量收益，不能把相对另一套配置的吞吐差写成同配置 allocator 提速。<!-- source-family:SF-2025-ARXIV-2507-16274 -->

阶段切换调用成功，也不证明资源已经交还给下一 owner。Colocated training/rollout 用 sleep 复用同一 GPU 时，若 backend 安装的是 no-op memory saver，API 可以返回成功却不释放物理 HBM；启用实际 saver 与 CPU weights backup 又会增加 host 常驻副本和搬运成本。[一项具体修复](https://github.com/Tencent-Hunyuan/UniRL/pull/528)因而在配置入口检查 saver 合同，并指出 wake 发生在训练侧完成 offload 之前，恢复权重、KV 与 allocator 保留块会构成另一个组合峰。应验收完整 sleep→train→wake 时间线的实际 residency 和余量，而不是只测 rollout 峰或以开关名称证明释放。作者 Qwen3-4B、fp32、2×H20 的有限运行中，某个较小 memory fraction 可完成，而更大值在 wake OOM；这只证明该配置的相位边界，不能推出通用 fraction 常数或所有 engine 的容量保证。释放、恢复或峰值无法核实时，应降低容量、按已验证顺序串行切换，必要时回到独立 pools，不能让局部 sleep 成功替整步可行性签字。<!-- source-family:SF-2026-UNIRL-20261005 -->

Host offload 也可以从独立的搬运策略进入执行图：把 pooled DRAM 作为较大状态池、HBM 作为工作缓存，将 read、prefetch 与 offload 表达为图中的操作，才可能由编译器联合安排计算、通信和缓存生命周期。此时 shard layout 声明的是设备矩阵与 tensor 维度的映射关系，不等于已经物理切好每个 tensor；并发的 modality 子图或不同工作组也必须在同一资源计划中结算，不能分别估算峰值后假定可以同时驻留。

这个分支把显存压力转成 host traffic、预取准确性与编译计划复杂度，并可能增加缓存依赖和跨工作组争用。联合计划应绑定 layout、cache operation、resource group 与数值验收；预测失配或硬件变化时保留普通分片、显式 offload 与较保守的串行计划。[HyperParallel v1 §3.2–3.4](https://arxiv.org/html/2603.03731v1)披露了这种图级机制，但 §4 的性能描述缺少完整硬件、batch 与匹配质量条件，不能据此承诺通用利用率或训练加速幅度。<!-- source-family:SF-2026-ARXIV-2603-03731 -->

Activation offload不是容量缺多少就向host搬多少：forward结束前可隐藏的D2H bytes受host bandwidth乘forward时间限制，晚完成的swap也来不及降低峰值。可用一次匹配profile先把可行link时间留给最昂贵/不可单算重建的tensor，再用廉价recompute覆盖剩余缺口；FIFO offload与deadline prefetch仍须同时满足buffer生命周期和峰值，出现等待或shape漂移后repair并保留no-swap计划。它用host流量、重算、pinned buffer与计划验证换容量，不取消最后reader和transfer completion再释放的条件。[SlackSwap v1](https://arxiv.org/html/2610.13003v1)仅以单GPU、无碎片allocator和模型化DMA的事件仿真支持此预算，不是实机半显存/近理想吞吐证书。profile不可靠、真实host竞争或重算依赖失配时，原block checkpoint/显式offload及更保守容量仍合理。<!-- source-family:SF-2026-ARXIV-2610-13003 -->

如果卸载路径改为本地 NVMe，搬运何时开始也会改变峰值：反向已经能读到尚在写盘的原张量时，可以直接交回活动引用，并撤销已排队但尚未发出的冗余写；已经发出的 I/O 和仍在使用的引用不能当作已释放。[TBA 的受限实机对照](https://arxiv.org/html/2408.10013v1#S3.SS3)用前向画像寻找最后一个可卸载的模块，要求此前的写入与该模块自己的写入和读回，均能在其反向开始前完成。后续模块留在 HBM，因为多搬一些反而可能延迟释放。其 ROK 曲线只在双 A100、专用 SSD RAID、FP16/SGD 和受测 BERT 配置下比较保留、重算和卸载；估时、双向 I/O、SSD 写入寿命和整步峰值均需计入。读写等待超出画像或链路与别的流量争用时，重算、HBM 驻留和更保守的 microbatch 仍合理。<!-- source-family:SF-2024-ARXIV-2408-10013 -->

在eager训练中，swap计划还须随执行序列变化而失效：loss-scale跳过更新、插入validation或条件分支，都可能让上一轮的tensor生命周期和搬运时点不再适用。[受限的动态swap分支](https://arxiv.org/html/2509.11076v1#S4)把逐步轻量序列监测、稳定后必要详细画像和计划重建分开，用较少画像信息换持续观察，而不是永久复用第一次profile。跨轮压缩特征或模糊匹配只提出待搬tensor的位置，不替代实际身份与依赖核验；模拟器也只选择插入时点，跨流record/wait事件仍须保证搬出完成才可覆写、搬入完成才可消费，不能把预测完成当成真实释放。组均时近似、匹配漂移、host竞争及warmup被动swap仍可能引入等待或失败，原Ascend/PyTorch-NPU有限对照不批准任意动态模型等价或无overhead。监测、详细画像、候选试跑、host副本与传输/碎片整理均计费；计划无法校准或身份/完成条件不稳时，回退已验静态计划、重算或保守驻留容量，不以模型能继续跑替最终训练质量签字。
<!-- source-family:SF-2025-ARXIV-2509-11076 -->

路由完成后才可见的 MoE activation 还要求把预算决策放回 pipeline 相位。Warmup 可用当前实际占用修正后续 microbatch 的额度，并为未启动项预留全重算的最小状态；steady phase 遇到突发时则须在 gate 已算、experts 未执行前退到 MoE 全重算，不能拿“下一批再调整”抵消本批已发生的峰。选择重算、offload 或量化时还应追踪同一源 tensor 的全部 consumers：不同 precision 会留下多份表示，一个 consumer 仍在 GPU 保存就不能把另一 consumer 的 offload 算成释放。按 operator 的 GB-saved/time 模型产生候选后逐次重算收益与拒绝冲突，是局部贪心，不是全局最优或量化无损证书。<!-- source-family:SF-2026-ARXIV-2610-23064 -->

内存可行之后，才可在受限窗口重排不同 microbatch 的 forward、backward、前一 forward 的 offload 与下一 backward 的 recovery，并保持各队列 prefix 顺序。[BaGuaLu-2 的构造](https://arxiv.org/html/2610.23064v1)还依赖相邻调度点 barrier 和四项属于不同批次的条件 $x-y>2$；不能移植为任意浅 pipeline 的异步重排。其128–12288张未命名64GB GPU评价共用离线平衡计划，baseline含OOM重启而未计人工恢复，收益不能只归于调度；预算/策略/DP缓存、额外重算、host流量及量化质量都需付费与另验。路由信号太晚、consumer不一致、窗口不独立或总费用失配时，保留足额静态预算、全重算与原屏障顺序，不由低模型误差批准训练质量或所有峰值安全。<!-- source-family:SF-2026-ARXIV-2610-23064 -->

### Split Fine-tuning 把 Activation Compression 变成训练协议

设备端运行冻结 backbone 前段、服务端完成其余训练，可以减少原始数据上送；但中间 activation 本身仍大。传输前压缩 token/feature 能降低 uplink，却把压缩器、切分点、frozen-backbone revision 和 server reconstruction 共同写入 gradient path。

它以通信节省换表示偏差、额外 server compute、隐私侧信道和恢复复杂度。压缩误差必须用 matched convergence/quality 检查，不能只看 bytes；链路充足、模型小或端侧算力不足时，集中训练仍更简单，敏感场景还需独立隐私分析。

<!-- source-family:SF-2026-ARXIV-2605-23988 -->

拆分也可以围绕冻结层与任务专有状态，而不只围绕模型前后半段：把共同冻结的逐token线性投影交给base executor，adapter、Attention与KV/optimizer状态继续由各client拥有。对冻结线性映射 `Y=XW`，反传输入梯度 `dX=dY*W^T` 不依赖该层原始 `X`；因此同批forward的clients不必在backward再次结成同一批，推理请求也不必陪训练请求做无用反传。这里省掉的是这类层在服务端的输入/输出留存与锁步约束，不是client整条训练图或任意非线性层的activation；请求、层、权重revision与返回梯度仍须对应原计算。

[Symbiosis的受限分支](https://arxiv.org/html/2507.03220v1#S3.SS6)再以逐层有限等待合并不同client已就绪的token，让独立进度与batch效率共存；token可展平只适用于声明的逐token线性consumer，不能让Attention忽略序列边界。每次跨进程调用、共享buffer或设备间传输和等待都有费用，单client反而可慢于独占模型，多client聚合吞吐也不是各请求同倍率提速。其随机输入性能对照未验证微调终局质量，噪声可线性抵消更不等对服务商保密的证明。支持层、身份、质量或净预算不合时，保留普通独立adapter、原autograd留存与较保守batch，不由共享base批准免费隔离、任意模型透明等价或隐私保证。

端侧若也必须适配前段参数，冻结 front 的协议就不足够，而把 server 的完整 backward 传回又恢复了客户端 activation 压力。另一条[受限拆分训练分支](https://arxiv.org/html/2601.09076v1)在 client front 后附局部 auxiliary head，以 base/perturbed forward 的 zeroth-order 更新训练 front 与 head；周期性发送 smashed activations，server 对后段做 first-order 更新。客户端 front/head 可聚合，server tail 的更新责任另行保持；局部目标因此解耦了 client 更新与 server backward，不意味着与全模型 BP 等价。<!-- source-family:SF-2026-ARXIV-2601-09076 -->

它增加扰动 forward、auxiliary 参数与目标偏差，周期更新也引入 client drift、版本恢复和 activation 隐私侧信道。必须分别核 client memory/FLOPs、通信与 server 工作和完整训练质量；同通信轮数下的 GPT-2/LoRA 资源点，不是 matched 总训练成本或普遍精度保证。原文扰动分布、归一化与平滑梯度公式存在未解一致性问题，相关无偏/收敛子命题保持隔离，不能暗中修正公式后授予理论保证。auxiliary 信号失准、扰动成本过高或协议不匹配时，保留普通 first-order split、冻结前段或集中训练基线，并独立检查隐私而非由不上传原数据推导安全。

如果前段能先完成适配，此后不必由后段更新，就不需要周期性发送新的 activation。[受限的两段训练分支](https://arxiv.org/html/2507.07130v1#S3)先让各端用本地辅助头训练和聚合前段，冻结同一 revision，再由这个前段生成一次 activation 并随附原标签；服务端可随接收与落盘开始训练后段，不必等全部收到。一次交付改变的是传输时钟和数据责任，不是恢复跨端反传：更新前段要重算旧 activation，仍需处理非 IID 分布、服务端驻留、标签授权与版本恢复。前段必须服从全局目标、无法交付全部数据或不满足隐私要求时，保留周期切分、冻结基座的本地适配或有权限约束的反传。
<!-- source-family:SF-2025-ARXIV-2507-07130 -->

若客户端前后向依赖仍完整保留，减少等待还可以从返回activation梯度的链路入手，而不改为局部surrogate。在一类[受限split-federated分支](https://arxiv.org/html/2511.15404v1#S3)中，server为每个client保留独立后段副本并并行计算，回传时让一份梯度独占共享下行；已就绪梯度按该client的前后向、上行和server计算构成的lag排序，链路空闲即发送，不等待同轮所有server计算都结束。队列可混有不同client的局部iteration，但每份梯度仍消费对应activation与模型副本，轮末仍聚合全部client/server更新。这改变的是资源排程与轮内屏障，不等于允许任意陈旧梯度更新同一个共享参数版本。

优先长lag只是该排程条件下的选择，不是对移动网络的普遍最优性：常量channel、等GT时长和可忽略末端参数上传等假设须与动态仿真分开。集中带宽可以减少固定分额空闲，却引入梯度队列/activation驻留、每client后段副本、传输完成与轮末聚合的状态责任；重选切点还须另计模型状态和权重迁移。作者Swin-LoRA的通信/计算成本模拟与每轮时延改善，不认证真实GPU执行、相同收敛质量或完整训练净速；目标里的最坏client能量也不是全系统能耗，标签和smashed data上送不提供隐私保证。全部副本、广播/上下行、调度与控制器训练、切点变更和质量回归均付费；通信不占主导、version/队列支持或收益不足时，保固定切点、同步split、原并行传输或集中训练，不由更短一轮批准数值等价和可靠交付。
<!-- source-family:SF-2025-ARXIV-2511-15404 -->

保留任务反传也可不等待每个远端梯度立即回传：将跨 block 的 forward/backward 与块内更新拆开，先缓存 activation/gradient，再用当前 local weights 重算局部 surrogate；远端信息可以陈旧，局部参数则是新的，两者不能混称当前全网梯度。[CommuteProp 的受限协议](https://arxiv.org/html/2610.05105v1)用双 queue 和最大陈旧度约束换并行，但不是同步 BP 的等价重排；光滑、有界梯度等条件下的界仍含随步长/陈旧度增长的噪声 floor。额外 forward、queue memory 与 noise suppression 均付费，utility 主结果的排队模拟/剔除 optimizer 的 iso-time 不等完整实机墙钟；另有两GPU链路实测，也不消除 SciERC 等质量反退或证明隐私。时效、质量或总费用不合格时保留同步 split、weight stashing 或原 first-order 路径，不以通信重叠批准数值等价。<!-- source-family:SF-2026-ARXIV-2610-05105 -->

### Collective 故障诊断与 MoE 资源计划必须进入 Runtime Owner

collective 慢或 hang 时，只有 job-level timeout 无法定位哪一个 rank、链路或 phase 首先偏离。训练 runtime 可以注入低开销 rank probe 并形成 fault fingerprint；这证明的是诊断与归因能力，不自动证明重试、拓扑绕行、rank 隔离或 checkpoint 恢复都安全。任何 remediation 仍需由拥有 collective consistency 与 checkpoint contract 的 controller 单独验证和提交。probe 自身会增加通信和状态量；证据不足时回退到全局停机与一致 checkpoint，而不是依据诊断猜测局部继续并造成 silent divergence。

决定停止这组通信之后，还要分别确认在途工作已停、资源何时能释放，以及新组从哪份训练状态恢复。[NCCL 2.28.7 的 communicator revoke](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2287/user-guide/docs/api/comms.html#ncclcommrevoke)停止在途操作并保留 communicator 资源。非阻塞返回 in-progress 时，由 runtime 查询异步完成。确认停稳后才能销毁旧组，或按成员条件 split、shrink。旧组不再接新 collective，也不再执行 finalize 或向新组共享这份资源。通信停止只界定本次操作和资源的状态，训练控制器还须处理未完成的张量、更新提交点及存活 rank 的一致版本。等待停止、重建组和恢复状态都有成本。完成状态或检查点一致性无法确认时，仍应停止训练并从已验收的全局检查点恢复。<!-- source-family:SF-2025-NCCL-2-28-7 -->

扩容同样要改变通信组的世代。以 [NCCL 2.29.2 的 ncclCommGrow](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2292/user-guide/docs/api/comms.html#ncclcommgrow) 为例，旧组先确认没有未完成的 NCCL 操作，由一个旧 rank 取得本次扩容 ID 并传给新加入的 rank。旧 rank 带入原 communicator、保留原 rank 号，只有协调者显式传 ID；加入方没有旧 communicator，用这个 ID 和新增 rank 号加入。所有参与者创建一份新 communicator，成功后该 ID 不再复用，旧组在确认扩容完成后释放资源。这一接口解决成员建组。恢复训练前仍要核对训练步、参数与优化器分片、数据游标以及新组的就绪状态。旧组仍有在途操作、某个 rank 未能加入或恢复状态无法对齐时，应等待明确结果或回到已验证的恢复路径。<!-- source-family:SF-2025-NCCL-2-29-2-GROW -->

MoE 扩展又把 expert placement、pipeline stage、communication 与 memory 绑在一起。resource model 可以联合生成 hybrid-parallel plan；运行时若观测到 token imbalance，受限机制是在同一资源组内迁移 expert，以重新平衡计算，而不是凭链路状态任意在线改写整条 pipeline。收益是减少局部 expert 空洞，代价是迁移开销、路由/参数版本对齐和更复杂的更新一致性。Cost model 不可信、迁移窗口不安全或状态无法原子切换时，应回退静态布局，保证训练语义优先于利用率。

Colocated training/rollout 还会共享同一 Python 进程里的 backend 全局状态。第三方 runtime 的 import 若静默关闭
cuDNN SDPA、切换 allocator 或修改默认 kernel policy，训练 actor 即使没有调用该 runtime，也会沿新的执行路径运行；
这类变化既不属于模型配置，也不会出现在普通 batch trace 中。runtime owner 应在加载 foreign subsystem 前后显式
snapshot/restore 可变 backend state，或把不同 execution policy 隔离到独立进程，并在启动验收中比较实际 operator path。

共享进程减少模型副本、IPC 与启动成本，却扩大 import-order、global flag 和 library-version 的 blast radius；无法枚举
被修改状态时，进程隔离是更可靠的旧方案。UniRL #426 在 HunyuanVideo-1.5、8×H800 的同一 recipe 中定位到
vLLM import 对 PyTorch SDPA 的进程级副作用，并在恢复原设置后将 attention 时间从约 31.2 秒降到 16.2 秒；
该单一 workload 没有证明所有 colocated runtime 都受同一 flag 影响，也不能把局部恢复数字外推为通用训练加速。

<!-- source-family:SF-2026-UNIRL-426 -->

<!-- source-family:SF-CCL-D-A-HIGH-PRECISION-DIAGNOSTIC-SYSTEM-FOR-SLOW-AND-HANG-ANOMALIES-IN- -->
<!-- source-family:SF-PIPER-EFFICIENT-LARGE-SCALE-MOE-TRAINING-VIA-RESOURCE-MODELING-AND-PIPEL -->

## Compute-optimal 不等于 Cluster-optimal

先按 scaling law 选择模型和数据，再让系统“尽量跑快”，可能得到无法在目标集群高效放置的 shape。MoE sparsity、activated parameters、MFU、通信、内存和并行布局应在同一可行域中求解：模型 loss frontier 只是输入，真实目标还要满足 hardware topology、wall-clock 与预算。

联合搜索依赖 scaling fit 和系统校准，超出训练规模或更换硬件时会漂移；小规模实验仍可采用简单 compute-optimal 设计。重要的是把算法 shape 与执行计划的耦合显式化，而不是把某个搜索器的输出当普遍最优。

### MoE 扩展要寻找 Cluster-optimal Frontier

参数量或训练 FLOPs 的 scaling law 只描述模型侧需求，不能直接给出集群最优配置。MoE 的 expert placement、并行维度、All-to-All、显存余量和实际 MFU 共同决定每单位时间能完成多少有效训练；扩大模型可能降低 token goodput。规划应把质量曲线与硬件拓扑、通信和恢复成本联合求解，并保留较小或更稠密模型作为低通信、低运维复杂度分支。
<!-- source-family: arxiv:2608.10605v1; semantic-body-binding: moe-cluster-optimal-scaling-frontier -->

## Rollout 与 Update Pool 的边界可以移动，但 Policy Identity 不能漂移

固定资源池也不等于两边必须使用同一种GPU：rollout的decode可能主要受HBM带宽限制，而update更依赖计算与collective。可以在给定异构库存内同时搜索训练/生成的并行配置、工作分配和两池比例，再用估计的两侧耗时迭代重分区；训练侧还要限制高通信量TP/DP留在合适的同类互连内，不能只按峰值FLOPS平分卡数。这是固定库存下的物理计划选择，与下面根据backlog移动节点的在线租约分支不同，二者都不能改写样本的policy identity。

计划必须把reward和权重更新传输计入rollout侧的关键路径，并在允许的staleness窗口内比较两侧时间；把HBM更强的卡用于生成所省的时间，可能被跨类型同步吞掉。[AReaL-Hex的受限实验](https://arxiv.org/html/2511.00796v1)展示了这种取舍，但它按profile的长度分布和有限候选空间规划，并排除训练侧慢于生成侧的计划；30步平均吞吐不证明同质量训练或任意网络下的收益。成本校准、搜索、同步和重新分区都付费，价格、长度分布或链路失配时，应重新profile并保留同构/固定计划，而不是把一次异构优势外推为所有RL负载的最优部署。<!-- source-family:SF-2025-ARXIV-2511-00796 -->

异构RL工作流有多个相互依赖的模型时，还可把分配拆成有预算的多层搜索，而不先固定训练/生成两池：先划taskgroups，再选GPU数量、具体设备、模型内并行，最后将tasklets落到可共置的设备；上层候选用nested successivehalving缩预算，下层用跨组/同stage交换搜索，并按估计cost提前剔除。[HetRL的受限分支](https://arxiv.org/html/2512.12476v1#S3)将模型间依赖与设备/网络异质性一起交给计划producer，但最低estimatedcost不证真实最优，标准SHA理论也不自动覆盖嵌套启发式和有误差成本。输入须绑定模型/算法、precision、batch/长度、驻留权重与临时工作集，另计reshard、weight sync、重叠/排队；简单相加或取max的容量式不保证任意共置无OOM。混合GPU试验床施加跨地区测得的网络特征，并非真实跨洲完整云部署；更多硬件的吞吐也不等同预算价格/能耗更好。全部profile、候选搜索、共置/重分片、同步、生成训练与同质量回归均付费，跨GPU精度交换的收敛影响未验不能继承原训练质量。估计、容量或净收益失配时，保同构/固定两池、较保守共置和显式同步，不由分层搜索或最佳局部倍率批准全局最优、任意网络部署与生产SLO。<!-- source-family:SF-2025-ARXIV-2512-12476 -->

异步 RL 将 rollout generation 与 parameter update 固定在两组资源上，部署简单，却会在两侧 backlog 不平衡时同时出现空闲与 staleness。双向调度允许节点在生成和更新之间迁移；scheduler 只拥有容量租约与 phase transition，trainer 仍拥有 checkpoint、optimizer 和 policy version，进入 update 的 trajectory 必须携带生成它的 policy identity。

跨互联网异构节点进一步要求 contributor、update、验证与聚合都有独立身份。节点快慢、断连和恶意更新不能仅靠最终平均梯度掩盖；staleness window、贡献证明、异常隔离与可回滚 aggregate 必须进入 protocol。两条路径都以更高控制面复杂度和迁移成本换取利用率；规模小、phase 比例稳定或信任边界封闭时，固定资源池与同步聚合仍更可控。

<!-- source-family:SF-2026-ARXIV-2607-09207 -->
<!-- source-family:SF-2026-ARXIV-2607-13332 -->

即使两池容量不变，也可以把本轮由最新策略生成完毕的轨迹占应生成样本的份额设为同步退出条件，而不等最长一条。在这种调度设计中，其余未完轨迹可交独立资源，借助有明确版本的策略快照续跑；[原技术稿的 SRS](https://raw.githubusercontent.com/ByteDance-Seed/Seed-Thinking-v1.5/a3f31f233fce2db3ee3aa43c20fd455264c17ad7/seed-thinking-v1.5.pdf#page=8)中的 `α` 是最新策略完成的样本份额，不是 token 进度或陈旧上限。快照续跑只完成生成，不能把旧轨迹记入最新策略的份额；进入训练仍须核对轨迹完整性、生成版本和 learner 的接纳规则。另计快照驻留、状态交接或重算、续跑资源与后续样本质量；版本无法对齐或节省的等待抵不了代价时，保固定同步批次、按原策略完成。<!-- source-family:SF-2025-BYTEDANCE-SEED-THINKING-V1-5 -->

固定 rollout pool 内，speculative decoding 的候选预算和样本位置也应共同服务于有限批次的完成时间，而不只追求接受率。每步可用草稿 logit 与近期验证结果估计接受 token 数，再按总 context、候选 token 数与硬件配置估计 draft/verify 时间，选择预计 accepted tokens/time 较高的候选树；短样本退出后，原固定预算未必仍合算。按实测吞吐转折点把样本从拥挤实例搬到空闲实例，是同一目标下的另一层调度；冷却间隔、较短 KV 与较低接受进度的迁移选择都在权衡停顿，不是任意负载的最优证明。[受限 rollout 对照](https://arxiv.org/html/2512.04752v1#S5)支持这条分责，预测器、阈值和提前停止搜索的趋势假设须随 policy/长度与硬件变化重新核验。<!-- source-family:SF-2025-ARXIV-2512-04752 -->

迁移还可利用已验证前缀不再变化、draft 与 target 各读自身 KV 的条件：先在源实例继续计算时传送不可变前缀，再传最新 draft KV，让目标实例开始下一步草稿，同时补齐 target KV 后才验证。目的实例须先预留容量，失败则取消该次传输并报告重排，不能把部分到达的状态当完整接管。打包/副本、链路、profiling 与重新校准均付费；该作者实验的基线 offload 与 microbatch 差异、有限 GPU/模型/长度条件，也不证明同质量训练或普遍净速。状态/版本不兼容、预测漂移或传输无法摊销时，保留固定分配、普通生成或已验迁移路径；候选加速仍须服从第48章的验证合同，不由吞吐提高批准改变 learner 的样本资格。

<!-- semantic-body-binding:SF-2026-ARXIV-2609-36899:start -->
即使rollout与update的资源比例合适，单个rollout pool内部仍有另一层冲突：大active batch适合吞吐，长context轨迹却可能因共享带宽而拖慢尾部。持续让所有轨迹驻留最简单；一种条件分支改为控制worker resident set，把长轨迹暂存到按policy version组织的pending set，以KV headroom将短工作紧凑放置，逐渐形成吞吐worker和tail worker。当前版本的fresh-work准入额度耗尽后，再按硬件的长context优势集中残余尾部，使清空的worker推进下一policy；暂停不等于少做工作，目标是把有限decode时间放到更适合的工作组成中。

Departure与destination分离要求KV先保存、后绑定加载位置；只有表示和版本兼容的workers才能复用准备好的prefix，不兼容时仍须token transfer与重新Prefill。Pacing可不显式标硬件类型，但尾部集中需要affinity rank；准入credit控制在途样本数量，不是单轨迹年龄硬上限。迁移、pending等待与tail specialization都可能牺牲吞吐，[CadenceRL v1 §4–6](https://arxiv.org/html/2609.36899v1)的同构大模型对照保留了这种取舍，trainer留余量及有限reward曲线也不是任意staleness的收敛证明。短轨迹、硬件同质或转移开销不可摊销时，固定resident set与原有异步策略仍更合适。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-36899:end -->

### 跨地域电力约束会把全局同步改成层级且有陈旧度的聚合

所有站点每步参加 WAN barrier，在单故障域或一致性优先时最容易推理；跨地域带宽、时延和电力可用性成为主要约束后，它会让最慢站点决定全局进度。层级方案可在区域内频繁同步，由区域聚合器异步向 canonical global state 提交，并随训练阶段、电力和网络条件调整提交频率。

它以较低 WAN/能耗压力换 update staleness、区域偏置和更复杂 checkpoint ownership。模拟结果不能证明真实大模型收敛、optimizer 语义、故障恢复或隐私边界。系统必须记录 local/global revision、staleness budget、aggregation weight 与 canonical checkpoint owner；一致性或可恢复性比能源套利更重要时，单域同步仍应作为基线。

<!-- source-family:SF-2026-ARXIV-2607-25650 -->

如果连区内 worker 的速度也不一致，区域聚合器不必等每个 worker 都到齐。在 [HALoS 的层级异步分支](https://arxiv.org/html/2506.04531v1#S4.SS1)中，区域参数服务器把 worker 的更新和全局服务器返还的权重放入同一队列，按队列次序分别消费；每处理一定数量的 worker 更新，就向全局端发送本区累积量，回传期间仍继续处理本区工作。全局权重排到队首才与本区当前权重加权合并，而不是在接收时覆盖传输期间新积累的进度。发送间隔控制的是跨区通信频率，不是全员到齐或 quorum；worker 用于计算的权重和当前区域权重的参数差、区域提交与全局更新之间的参数差，是两笔不同的陈旧度账。

这种组织方式用队列、区域优化状态和版本追踪换取少等 WAN；混合系数本身不保证两级参数差或数据异质性有界。论文的时间对比是以 GPU 单步测量校准的跨区模拟；按字符角色拆分的非独立同分布实验中，加入全局动量反而降低了所测准确率（§5.4）。因此不能只凭延迟变小就选定动量或批准真实集群加速；若区域漂移、恢复或质量对照不过关，应缩短异步间隔，或保留同步聚合作为可验证基线。<!-- source-family:SF-2025-ARXIV-2506-04531 -->

[固定成员的 Streaming DiLoCo](https://arxiv.org/html/2501.18512v1#S2)把三个问题分开。各副本仍更新完整模型，只让不同参数片段错开外层同步的起点，避免带宽需求在整份更新上同时出现；压低传输的外层差分精度才减少传输位数，不等于改变本地训练精度。发送期间副本继续本地更新，在约定步数后收取片段，对旧基点应用外层优化，再与当前本地片段混合，而不是覆盖已经发生的本地更新。如果通信还没到，副本仍须在接收处等待。要恢复同一轨迹，就要能找回片段的基点、外层状态和在途更新；这里换掉的是整轮一起等待，不是消除一致性负担。作者的消融只支持所测副本和语料，100B 带宽与利用率是估算；延迟超出重叠预算或质量下降时，整轮 DiLoCo 仍是合理基线。<!-- source-family:SF-2025-ARXIV-2501-18512 -->

当跨站训练允许新成员加入，成员列表变化和上一轮更新仍在途就会同时发生。[PCCL 的异步 DiLoCo 分支](https://arxiv.org/html/2505.14065v1#S3.SS3.SSS1)把新成员留在注册态，由原参与者在归约允许切换的边界批准加入，再同步外层权重和优化器状态。新成员还没消费一轮延迟流水线中的上一轮更新，旧成员推进后需把这份状态交给新成员。二次同步由旧成员发布、新成员只接收。若此时按哈希出现次数选择状态，新成员人数较多就可能让尚未推进的版本胜出，人数本身无法确认谁拥有已完成的更新。成员交接增加停顿和状态同步。原型的故障取消、由应用重试及压力测试只支持受测的交接路径。若成员批准、状态来源或应用恢复无法确认，应保留固定成员的同步轮次或从已核验的 checkpoint 重启。<!-- source-family:SF-2025-ARXIV-2505-14065 -->

异步跨站聚合还可以把“足够继续推进”与“尽量吸收更多贡献”拆开。独立 learner 保留局部优化状态，syncer 对每个参数 fragment 先等待最小到场数量 `K`，达到 quorum 后只利用计算与通信重叠中尚可用的 slack 延长一个有界 grace；它不是重新等待全员 barrier。聚合时，fragment 的来源 revision、局部 steps 与 tokens 决定这次更新究竟代表哪些工作。作者采用的 `tokens × (tokens / steps)` 权重也不同于普通 token 平均，不能自动解释为无偏或公平的样本权重。<!-- source-family:SF-2026-ARXIV-2604-21428 -->

这一分支用 update staleness、到场采样偏置与更复杂的 fragment 恢复状态换取故障和异构节点下的推进能力；完整恢复仍由第35章的 checkpoint 合同承接。slack 不足、迟到更新失配或质量更重要时，应保留更小 grace 与全员同步路径。[受限研究](https://arxiv.org/html/2604.21428v1)把百万 chip 规模用于故障模拟，不是百万卡实训；真实异构实验的 TPU 型号在正文与 Table5 caption 中存在歧义，且有 grace 的部分质量切片仍低于同步基线。quorum 满足只证明到场条件成立，不证明集中式 optimizer 语义等价、所有切片无损或生产 SLO。

<!-- semantic-body-binding:SF-2026-ARXIV-2610-03457:start -->
成员能够加入/离开，仍不代表 epoch 数据覆盖正确：静态分片会让慢站点留下未完成 shard，而各站点独立走同一 loader 又会重复训练。一个中心 lease ledger 可把数据 block 分为 unassigned、leased、committed，以一致的 corpus/block/seed digest 与全局 shuffle 定义共同空间，按实测消费率发放有限 lease，靠 heartbeat/TTL 回收失联站点未提交的尾部。站点先保存与数据进度匹配的 checkpoint，再提交 block consumption；delta 另绑定生成它的 merge round，旧 round 拒绝。这使数据消费身份与 outer-update 身份分别可查，但持久恢复与故障原子性仍归第35章，有限 lease ledger 不是任意故障下 exactly-once 的证明。

队列预测只能决定向哪里提交 job，不拥有数据 lease：迟开作业启动后才取数据，规划变化不应重写已运行工作的消费记录。[三设施 Cross-Facility 的小 Qwen3-0.6B/C4 实验](https://arxiv.org/html/2610.03457v1)展示有限 departures 下的回收账本，但三站点 perplexity34.7 仍差于集中式28.2；queue-aware 100B token 时间表是零 barrier/无重排队间隙假设下的投影，不是已测部署加速。更长 local phase 降低通信比例，也扩大失联 lease 的重做成本与模型 drift；coordinator、heartbeat 或 checkpoint/commit 边界不可信时，应停止重新发放并从已提交状态核对覆盖，必要时回退静态可恢复分片/单站训练。共享池提高碎片资源可用性，不以此替质量或 durability 签字。
<!-- semantic-body-binding:SF-2026-ARXIV-2610-03457:end -->

### 跨地域异构训练要同时平衡 Work 与 Update Meaning

跨地域同步训练若让每个 worker 处理相同 batch，最容易保持更新语义，却会被慢 GPU、低带宽和长 RTT 拖住。一个受限分支按 worker 能力分配 batch 与 local work，并将通信压缩为带 magnitude、token count 和 error state 的 sign-like update；快 worker 多做计算，网络只传更小的共同更新。它移动的不只是 workload，还改变了每个站点对 global step 的贡献权重。

因此 step owner 必须把 worker membership、local-step/batch plan、压缩 residual、聚合权重和 base checkpoint 共同版本化；否则“负载均衡”会静默改写 objective。压缩与本地更新用更低通信量换取 staleness、符号丢失和恢复复杂度。现有 geo-distributed 实验只支持所测模型、站点与网络；数据异质性、误差积累或收敛偏离 matched synchronous baseline 时，应减少 local work、恢复高精度 collective，或退回同构区域训练。<!-- source-family:SF-2026-ARXIV-2609-18388 -->

如果 global batch 与同步更新语义本来就合适，也可以不改各区域的更新权重，先改通信发生在哪里。[一个异构布置分支](https://arxiv.org/html/2504.17096v1#S4.SS2.SSS1)把同一 pipeline stage 的数据并行组限制在同一区域，把跨地域流量主要留给 stage 边界的激活与梯度；节点内再选张量并行布局。这样传播的是同一次更新所需的数据，而不是若干次互相陈旧的局部更新，但 pipeline 仍会被最慢的阶段和跨域传输拖住。规划时先验证每卡峰值和通信域，再以实际瓶颈复算稳态 step；卡更便宜或更多，不代表同步更快。切换布局另需重建通信组、重切分并从一致的 checkpoint 恢复，不能用稳态估计隐去停顿。跨域链路或重配代价不合时，先保同区同步，而不是把规划器默认的拓扑限制当成模型必须满足的条件。<!-- source-family:SF-2025-ARXIV-2504-17096 -->

### Rollout 与 Training GPU 角色切换必须是有语义的状态迁移

固定划分 rollout/training 资源在负载稳定时简单；两阶段 backlog 变化后会产生空闲。动态 resize 不能只是把 GPU 标签换掉：必须 drain 当前工作、保存 policy/checkpoint revision、重建 communicator 与 memory layout、验证新角色 ready，再原子提交 capacity。失败时回退原分区或从已知 checkpoint 重建。

弹性提高利用率，却引入切换延迟、在途 sample 归属、版本错配和 collective failure。只有收益超过 transition cost 且 rollout provenance 保持完整时才切换，短阶段或强同步 workload 仍适合静态分区。

<!-- source-family:SF-2026-ARXIV-2607-22614 -->

<!-- source-family-binding:start SF-2026-ARXIV-2609-34645 -->
当 actor generation、reward inference 和 learner 同时共享近满 GPU 池时，分别做好各自 resize 仍可能互等：一个 stage 的新副本需要的 GPU，还由另一 stage 的旧状态占着。可以把一个 model-stage replica 作为迁移单位，把紧耦合 TP/PP 的参数与 optimizer 分片封在单位内，把 DP 数量表示为单位复制；再将各 stage 的拆分、删冗余、复制、合并依赖连接成同一资源 DAG。必须先完成 source 读取、保住最后逻辑副本，再释放 GPU 允许其它 stage 取得；同步 step 或异步 weight-sync 边界仍由训练框架保证在途 policy 归属，而不是迁移器改变样本语义。

全局 target 省时不等于值得切换，应以全 RL step 节省偿还完整 transition 成本，并检查中间副本、workspace 和 collective 峰值；急迫资源撤回也不能跳过 feasibility。成本校准、历史 drift 间隔和 DAG heuristic 增加控制状态，预测错误或频繁变化会使迁移反而更慢。[Nereus v1 §4–7](https://arxiv.org/html/2609.34645v1) 仅在给定同构 stage/TP-PP-DP 空间、真实数据构造 trace 与有限训练步骤核验，不授全并行形式、任意故障或收敛保证；数值归约变化也不是逐 bit 复现。最后副本丢失或无可执行 target 时保留 [Checkpoint](./35-checkpoint.md) 恢复；短阶段、弱 drift 与迁移不划算时继续固定 pool 或原有局部切换。
<!-- source-family-binding:end SF-2026-ARXIV-2609-34645 -->

## 本章在知识树中的位置

```text
training state + checkpoint
-> single-device bottleneck classification
-> DP / TP / PP / CP / EP / state sharding
-> topology-aware process groups
-> Megatron / DeepSpeed runtime
-> Training Operator / GPU Scheduler
```

本章是能力生产算法进入分布式执行的总入口。第 37～39 章拆开算子、深度和状态三种核心切分；第 40 章组合多维并行，第 41 章收束 runtime policy。

下一章先收紧到[一个线性层的 column/row 切分](./37-tensor-parallel.md#column-parallel切输出维度)：DP 的副本仍然装着整层权重，因而无法解决单层容量；TP 要用局部 GEMM 和必要的 collective 恢复原算子。到这里已经知道何时需要切层，接下来要证明的是怎样切才对。

## 从机制演进到系统设计

分布式训练从同步 homogeneous collective 出发，因为它最容易保持单机更新语义；跨地域、异构链路、稀疏更新和 RL pipeline 扩大后，阻塞同步开始浪费资源。新的分支用 topology-aware collective、bounded-staleness queue、factored/gossip update、block-local objective 或 fused optimizer path 移动通信和 memory 压力。

每次放松同步都会增加 version、acceptance、convergence 和 failure state。runtime 可以重排通信或接收候选 update，但不能静默改变 global batch、loss weighting 与 optimizer semantics；吞吐提升也必须和收敛、分歧、恢复及 checkpoint identity共同验收。链路稳定、规模较小或质量边界严格时，同步 collective 仍是最可靠的基线。

## 自检问题

1. Parameter、model-state 和 activation capacity 分别指什么？
2. `B_global = B_micro*A*D` 中每个变量怎样改变训练与执行？
3. 两 rank 梯度例子怎样保持 replica 一致？若分母正确但第二步在不同参数点求导，模型平均还能恢复哪一步？
4. 标准 DP 为什么不降低每卡 model-state memory？
5. TP、PP、CP、EP 和 state sharding 分别直接切什么？
6. Communication semantics、collective algorithm、runtime、transport 与 topology 分别回答什么？
7. Collective 为什么不是 Ring 或 Tree 的同义词？
8. Alpha-Beta 模型中的 `alpha`、`beta`、`m` 和 overlap 各表示什么？
9. Ring、Tree 与 recursive doubling 分别倾向优化什么？
10. SHARP、CollNet 与 NVLS 分别位于哪一层？为什么 in-network reduction 仍需要 fallback？
11. MPI、NCCL、UCX、UCC 与 NIXL 为什么不是线性替代关系？
12. Strong scaling 与 weak scaling 有何区别？
13. 8 卡 6000 tokens/s 的 scaling efficiency 怎样计算？
14. 为什么同步训练会放大单个 straggler？
15. 训练 collective 与推理 KV state transfer 有哪些共同约束和不同语义？
16. “训练成功启动”为什么不能证明并行策略正确？
17. 下一微批补回了全部激活梯度残差，哪一个乘积仍可能非零？把传输时间减半，什么情况下整步毫无变化？

## 小结

分布式训练不是把模型平均分给更多 GPU，而是按明确瓶颈选择切分维度，并保持 global batch、operator、optimizer 和 checkpoint 的语义不变量。通信必须同时从 semantics、algorithm、runtime、transport 和 topology 五层理解；Ring、Tree 与 Butterfly 是可选择的数据流算法，不是框架身份。

DP 扩展样本吞吐，TP 切 layer 内算子，PP 切深度，CP 切序列，EP 切 experts，ZeRO/FSDP 切 model states。多模态 variable-shape workload 又要求 batch builder 同时拥有 memory/compute 约束，空间复用则把 placement 与 interference budget 带进同一执行合同。每种机制都会把局部压力迁移到通信、同步、拓扑或状态生命周期，最终必须用吞吐、效率、收敛和恢复共同验证。

## Review notes

- `SF-2024-PYTORCH-2-4-TCPSTORE-LIBUV`：[W30 确版证据](../../papers/2024/weekly/2024-W30/_sources/EVIDENCE.md#作者补证与-books-判断)、[agent Store 分支](https://github.com/pytorch/pytorch/blob/v2.4.0/torch/distributed/rendezvous.py#L179-L187)、[Python 构造参数](https://github.com/pytorch/pytorch/blob/v2.4.0/torch/csrc/distributed/c10d/init.cpp#L1408-L1446)与[旧后端接管 FD](https://github.com/pytorch/pytorch/blob/v2.4.0/torch/csrc/distributed/c10d/TCPStoreBackend.cpp#L605-L611)。仅取启动协同及监听 FD 的兼容边界，不归因 collective 布局、通信吞吐或训练步性能；未运行确版回归。

- `SF-2024-NCCL-2-21-5-COLLNET-BUFFER`：[2024-W14 分发与确版证据](../../papers/2024/weekly/2024-W14/README.md#4-证据与知识整合)；[初始化资格](https://github.com/NVIDIA/nccl/blob/v2.21.5-1/src/init.cc#L1188-L1206)、[双侧注册与普通缓冲反侧](https://github.com/NVIDIA/nccl/blob/v2.21.5-1/src/enqueue.cc#L683-L714)。只取算法选择与用户缓冲注册分责，不推任意拓扑、NVLS、无拷贝或净性能。

- `SF-2025-MAGIATTENTION-100-DISPATCH` — [v1.0.0 solver](https://github.com/SandAI-org/MagiAttention/blob/v1.0.0/magi_attention/meta/solver/dispatch_solver.py#L769-L832) 与[作者负载说明](https://sandai-org.github.io/MagiAttention/blog/#comp-load-balance)；限整除时等 chunk 数的 mask 面积贪心，不推最优或整步净速，不涉及 v1.1.x LSE/梯度语义。未跑训练，独立写后见 [W17](../../papers/2025/weekly/2025-W17/README.md#6-复核)。

- `SF-2025-TRANSFORMERS-35651` — [W04 版本对照](../../papers/2025/weekly/2025-W04/_sources/EVIDENCE.md#v4480--v4481-trainer-深入)、[#35651](https://github.com/huggingface/transformers/pull/35651)与 [v4.48.1 loss](https://github.com/huggingface/transformers/blob/v4.48.1/src/transformers/loss/loss_utils.py#L23-L46)。只采累积分母的传递、消费及 shift/mask 边界；不证明任意模型或多 rank 路径均正确。未运行训练或回归，独立写后复核另记。

- [Comet v1](https://arxiv.org/html/2502.19811v1#S3.SS1) §3.1–3.2、§5，只采用两侧按消费者依赖选切分轴；8×H100/NVLink 前向对照不作为完整训练证据，未复现。见 [2025-03-01 Daily](../../papers/2025/03/01/README.md)。

- `SF-2025-NCCL-2-26-2` — [W11](../../papers/2025/weekly/2025-W11/README.md)；[NCCL 2.26.2 Release Notes](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2262/release-notes/rel_2-26-2.html#key-features-and-enhancements) L121–129。仅采同设备 launch 顺序与竞发诊断的各自默认值；QoS 独立，不推跨 rank 活性或并行。未运行分布式/NCCL 实验，独立 POST 见 W11。

- `SF-2025-ARXIV-2508-15706` — Daily 2025-08-23（窗 08-22 BJT），[正文](#sparselo-co-outer-momentum)；[SparseLoCo v1 §3.3](https://arxiv.org/html/2508.15706v1#S3.SS3)、[表 2](https://arxiv.org/html/2508.15706v1#S4.T2)、[表 4](https://arxiv.org/html/2508.15706v1#S4.T4)。只采低位发送扣账与外动量不独立叠加；保同密度 Nesterov 反侧、压得过稀的反侧及完整训练费用。不用单消息或另组 WAN 样本证明净速。未核实现或复现。[独立 PRE](../../papers/2025/08/_sources/daily-20250823/INDEPENDENT_BOOKS_PRE_20261123.md)及[非作者实际 POST](../../papers/2025/08/_sources/daily-20250823/INDEPENDENT_EVIDENCE_POST_20261123.md)通过，非日级验收。

- `SF-2025-ARXIV-2508-03356` — [Daily 2025-08-07](../../papers/2025/08/07/README.md)，[v1 §4、§6 表 4](https://arxiv.org/html/2508.03356v1#S4)，2+2+2=6。只用先对齐特征、再冻结端侧表示并聚合分类头的条件分支。保数据域、代理部署与缺类反侧，不采显著收益归因或隐私保证。未复现。

- `SF-2025-ARXIV-2507-07130` — [Daily 2025-07-12](../../papers/2025/07/12/README.md)，[精确 v1](https://arxiv.org/html/2507.07130v1#S3) §III–V；2+2+2=6。只用冻结前段后一次交付后段训练数据的接口，保驻留、目标偏差、非 IID 与通信对照分母。 未复现。


- `SF-2026-PRIME-NIXL-LOADER-REPLAY` — [Prime Intellect，2026-09-03](https://www.primeintellect.ai/blog/nixl-modelexpress-weight-transfer)：Weight format、Discovering vLLM’s runtime layout、Tensor journey、Results。仅采用真实 loader 的元数据追踪，以及无物化视图寻址与目的 GPU 变换重放的分界；不由源读取完成替代目标装载、版本提交或线上性能验收。

- `SF-2026-ARXIV-2611-21274` — Daily2026-11-18补Nov17；[exact-v1 §3–6](https://arxiv.org/html/2611.21274v1#S4)，2+2+2=6。共享SQ与连接packet交错改变事务间ordering；同事务完成标记、path FIFO与memory commit分责，保FPGA/SM-HBM模拟、clock缩放trace推估与可靠性省略/大消息反退。未核生产NIC/代码复现；R17精确PRE后实际窄写，selfread/sole POST依后到记录。

- `SF-2026-ARXIV-2611-23053` — Daily2026-11-19；exact-v1 §3/4.1–4.4与必要附B，2+2+2=6，仅compressed endpoint与变peer重建身份gap采用域深入。保single seed、128逻辑/8实卡、CHOCO拓扑不匹配、time-matched多tokens及无WANlatency/workerfail；root R19证据/R21 PRE通过，未复现，actualPOST以后到独核为准。

### Source evidence boundary

- `SF-2026-ARXIV-2606-22180` — primary `arXiv:2606.22180v1`；exact-v1 URL=`https://arxiv.org/html/2606.22180v1`；Method=`https://arxiv.org/html/2606.22180v1 — §5 FeLoG; §5.1 Feedback-coupled Sampling-Training Model; §5.2 Activity-aware Communication`；Evaluation=`https://arxiv.org/html/2606.22180v1 — §6 Experimental Results; §6.1 Experimental Setup`；Non-proof=`https://arxiv.org/html/2606.22180v1 — §7 Conclusions and experimental generalizability boundary`。

- 2025-07-12 research / 2507.07966v1：本人消费独立首必要层R22、完整拟文经same sole PRE（R32/R34）；仅整合本段具体局部机制与反侧，原分见本日SCREENING。正文保评价支持、全部费用及回退边界，未核实现或复现实验；实际写后复核另见本日REVIEW_20261115.md。

- `SF-2025-ARXIV-2507-05230` — Tesla，Daily2025-07-09窗July8；§49/R131 exact-v1II～VII/Alg1/Lemma5/Thm2/AppA41～47复用，2+2+2=6，仅全sum-or-fail与GC+可解subset消费深入。保同cardinality等概率、邻居/PS联合观察非secureagg、CLT/Delta及3σ²争议、M10/s7/模拟传输39.6%非wall/全费；一般隐私/有限概率中心仍隔离，未核实现复现。PRE/SAVE/完整自读/同solePOST后到。

- `SF-2025-ARXIV-2507-05508` — Daily2025-07-10/Jul09BJT；exact-v1 §3.1/Lemma3.2/adaptive-IS/§4/§5，2+2+2=6，消费sole R43；仅zero-base/positiveprob/identityendpoint的随机level残差无偏估计gap，非零base另加。保Topk等价IS、特殊衰减/同质与异质ξ、小概率variance、BERT/ResNet/4090-M4/五seed/逐法LR与全费；不授任意quantizer通用改造/真实网络净速，未核代码/复现。

- `SF-2025-ARXIV-2507-05704` — Daily2025-07-10/Jul09BJT；exact-v1 III-B/Alg1/E4–10/IV-A/C/V核心/VI/VII必要，2+2+2=6；writer首次实读，仅group-local同步/跨group异步与模拟噪声资格gap。保一轮定信道/凸界不授MLP与CNN、100virtual/4RTX3090/1MHz/模拟时间能耗、AirFedAvg能耗反侧及全费；不采真实无线净速或完整收敛，未核代码/复现。

- `SF-2025-ARXIV-2507-06031` — Daily2025-07-10/Jul09BJT；exact-v1 §4.1–4.4/Alg1–2/E1/6–11/§5概要/§6/§7必要，2+2+2=6；writer首次实读，仅local训练中读freshglobal与组合来源gap。保E9a/b倒置/stay+1/β符号分母不闭、强凸理论不授NN、44TeslaV100/100virtual与逐task目标/best调参、下行增费/带宽反侧；不采完整recipe/净97.59%普效，未核代码/复现。
- `SF-2025-ARXIV-2507-05394` — Daily2025-07-10/Jul09BJT，exact-v1 §4/Eq7–11/§5/T1–3，2+2+2=6；仅本地all-adapter更新/只同步Ws差额深入。保CLIP分类、all-domain参与、DomainNet/Office client数原文对调未闭、local反退与全费，不授unseen-domain/DP或全链净速，未核代码/复现。PRE/SAVE/selfread/actualPOST依本日实际后到记录。

- `SF-2025-ARXIV-2507-03220` — Daily2025-07-09窗July8；exact-v1 §3.2～3.8/§4/T2，2+2+2=6；仅冻结tokenwise linear的输入梯度→跨client破forward/backward锁步gap局部深入。保8A10080/随机input、单client反退/聚合产出分母、buffer/调用/等待及全费，不采通用Conv/非线性免留存、学习质量或噪声隐私保证；未核代码/运行。PRE/SAVE/自读/POST以本日后到事实为准。

- `SF-2025-ARXIV-2507-03211` — Daily2025-07-09窗July8；exact-v1 §3～7/Eq1～2/T1～3，2+2+2=6；仅同步正负差分配对→外层scalar-DP与参数搬运分责gap局部深入。保4H20/96GB、SST2/OPT、BS4/2048/100steps、1→4GPU而非同预算质量、RNG/更新身份与全费；不采§6.1时间式/任意bitwise等价/通用收敛或净训练成本。未核代码/运行复现。PRE/实际SAVE/selfread/POST以本日后到真实记录为准。

- `SF-2025-ARXIV-2512-15306` — Daily2025-12-19补Dec18；exact-v1§3–6/T1–6，2+2+2=6，仅无peer host权重缓存时钟与CE搬运/SM归约具体gap深入；保拓扑条件、配置选择/长期FP8未证和完整费用，未核代码/运行。PRE/SAVE/POST仅按本日实际后到记录，不预签。

- `SF-2025-ARXIV-2512-04752` — Daily2025-12-06补Dec05；[exact-v1](https://arxiv.org/html/2512.04752v1) §2–7/式1–6标准，2+2+2=6；仅accepted/time预算×有限rollout样本迁移/分draft-target KV流水gap，保预留失败/预测重校准/全部费用与baseline差异，不采near-optimal、训练质量等价/普遍加速。未核代码/全部图曲线或复现。PRE/SAVE/selfread/actualPOST仅据本日canonical/review真实后到层，不预DAY。

- `SF-2025-ARXIV-2511-21431` — Daily2025-11-28补Nov27，6分；消费R14 exact-v1 §3–5完整必要，actual Ch36 dispatcher/RelayMoE与35/37交接亲读，仅同layer FCDA/MACT峰值gap深入。保32×64GB硬件型号ND/BF16/4096/EP32/PP4/裁剪层、activation22.9→11.9不等43GB静态状态改变、4.42%与18.26%不同baseline及quality长期训练未充分披露；未核实现/复现。

- SF-2025-ARXIV-2511-16992 — Daily2025-11-25补Nov24；2+2+2=6，R15 exact-v1必要复用，仅client内reward梯度权重-v-server聚合差额深入。保1.1B/1B/HH双RM/H100、8client/16round/3localPPO/r16、Gram归一zeroTrace/β人口区别、EMA非CI、线性critic条件界非实际PPO速率与全费；未核实现/复现，不授Pareto/隐私或安全。完整PRE/POST仅本日实际层。

- SF-2025-ARXIV-2511-16947 — Daily2025-11-25补Nov24；exact-v1 §5/6.4/7与C.1/C.2必要，2+2+2=6；仅固定replica配额→local-first路由分支及continuous-v-integer执行边界。保4×8 H100/BF16/EP4-MicroEP8/跨node仅PP、作者移植基线、极偏斜placement/暂停训练迁移与全部费；未核代码/复现，不授整数最优recipe或跨nodeEP普效。PRE/SAVE/自读/actualPOST以本日REPAIR/REPAIR_REVIEW实际层为准。

- `SF-2025-ARXIV-2511-14889` — Socrates，Daily2025-11-21补Nov20；§317/R299–300事前2+2+2=6，§320 exact-v1 III–VII/Alg1–5/TI–III必要，仅双contact/clusterrelay→训练量/round完成消费者gap深入。保Prox印更新/Buff阈值方向与集合未闭、Sch质量退/最低epoch、仿真与名义硬件/链路/768五seed全费，不采完整recipe/secureaggregation/在轨真实或普遍9x。未核全部heatmap像素/代码/模拟复现，完整PRE/SAVE/fullselfread/same sole实际POST以后到层。

- `SF-2026-ARXIV-2607-04676` — Daily2026-07-08补Jul07；exact-v1 III–VII，原v1标题Adaptive Space-efficient Collectives；仅稀疏归约增密与link/phase格式分支，保A100/NCCLX/大消息和剪枝/codec全费，不采训练收敛或任意bitwise保证，未核代码/复现。

- `SF-2025-ARXIV-2511-15404` — Socrates，Daily2025-11-21补Nov20；§238事前2+2+2=6，exact-v1 S2–6/式1–32/Alg1–2/T2–3相关标准必要，§240。仅per-client server副本→activation梯度就绪队列/lag优先全下行→client BP与轮末聚合的原协议gap深入；保理论常channel/等GT/忽末传条件、实际动态仿真/浮点bits-v峰算力估计、最大client能量非全系统、K份副本/迁移/全传输与controller费用。不采全移动网络optimal、异步SGD等价/收敛或隐私/实机净速；未核全部图像素/App证明、外部实现或运行，完整PRE/SAVE/fullselfread/same sole实际POST仅后到真实层，不预I/DAY。

- `SF-2026-MAGIATTENTION-117-118`：官方 v1.1.7（2026-11-04）、v1.1.8（2026-11-07）及其具名正确性说明；只采用 LSE log-base/dtype、empty-row 与 accumulate/overwrite 所有权边界，不宣称全部后端、硬件或 sink 梯度已实测正确。

- `SF-2026-ARXIV-2611-07477` — Daily2026-11-07/Nov06；exact-v1，消费 SYSTEM 对应必要证据及 nov07_arxiv_training 独立核准的具体 owner/最小 PRE，仅此差额深入。正文保有限配置、关键反侧、完整费用与回退；未核代码/复现或普遍保证。作者真实 SAVE/全段双肩/本人注自读后交该非 Source 作者 actual POST。

- `SF-2026-ARXIV-2611-06984` — Daily2026-11-07/Nov06；精确 v1，采用 TRAINING 对应必要证据与独立 reviewer nov07_arxiv_system 亲核的完整 PRE-F，仅本 TRAIN-DISTRIBUTED-TRAINING 最小差额深入。正文保原有限条件、关键反侧、完整成本与回退；未核实现/复现，不授普遍保证。作者真实 SAVE/完整两肩与本人注自读后交该非 Source 作者实际 POST。

- `SF-2025-ARXIV-2511-16450` — Daily2025-11-22补Nov21；exact-v1 II-B–D/III有效层与IV/TII–III/V实际差额，2+2+2=6，四向wire dtype与item/file物化gap深入。保有损/metadata/最大item、singleclient人口、file I/O反退和全费；不授WAN净速、无损、DP/SecAgg或复现。同sole完整PRE后方可SAVE/actualPOST，未预日级完成。

- `SF-2025-ARXIV-2511-15076` — Daily2025-11-21补Nov20新技术报告，原GIN功能最低core已有Nov11官方发布、不重计feature first；exact-v1 III-A–C/IV-A–E/V-A–D/VII及T1–3/List1–2，2+2+3=7。仅host/device/backend、local复用-v-same-context/peer remote可见与DeepEP真实映射gap深入；保2.28仍same-size、context/QP/warp及HT/LL限制、NVSHMEM局部反侧/微测非模型SLO和全费，不采完整语义等价/通用硬件矩阵/故障弹性保证。未看曲线像素/核源码或复现；完整PRE/真实SAVE/fullselfread/sole actualPOST只本日canonical后到层，不预DAY。

- SF-2026-ARXIV-2606-26633 — Daily2026-06-27补Jun26；readerA batch5 exact-v1§3–5/Alg1–3/T4–6/必要E，原2+2+2=6。首次标准后仅layout→layer membership/chunk→collective/straggler接口采用域深入；保GPipe/LCM≤8、理想ring/scale-up、混合protocol/单iteration/sim非真实加速与全费，未核实现/复现。actualowner/完整段独核通过，实际POST以后到层为准。

- `SF-2025-ARXIV-2511-11505` — Daily2025-11-18补Nov17；[FarSkip exact-v1](https://arxiv.org/html/2511.11505v1)§3–6必要，2+2+2=6，改变residual消费依赖以开放通信窗口的具体gap加深。只采非透明改接/蒸馏恢复与真实等待分责；保原始转换严重质量退化、最多10B训练token/选参早停、v1 vLLM/DSV2、6层71B切片与性能/质量配置分开及全费用。不采后版SGLang/V3、bitexact/无损质量、完整大模型或生产SLO，未核代码/复现；完整PRE/root精确位/SAVE/fullselfread/同sole磁盘POST以后到本日canonical为准。

- `SF-2025-ARXIV-2511-10480` — Daily2025-11-15补Nov14；exact-v1 IV–VI必要，2+2+2=6，symbolic模板/producerconsumerlayout→collective与数值实例化gap深入。保128H100校准-v-ASTRAsimDSE/idealGC低估/compute非全job、v1仅32K生成器与全部profile/search费；currentv3同方法及明确建模假设/新E2E已定点核，不倒填128K/3.53%。不采任意硬件/完整runtime或收敛保证，未核代码/复现；实际PRE/SAVE/POST见本日canonical及sole review。

- `SF-2025-ARXIV-2511-09837` — Daily2025-11-15补Nov14；exact-v1 §3.3–3.4/§4/§5.2/5.4/§6必要，2+2+2=6，故障人口＋checkpoint保存/恢复/重放进入plan代价缺口深入。保固定参数分解/正分母/单位一致、历史恢复分布非普遍、GPU隐名与模型扫描非全周期实测，未采先step再间隔为跨策略全局最优；完整profile/search/回放计费。未运行实现或复现；实际PRE/SAVE/POST见本日canonical及sole review。

- `SF-2025-ARXIV-2511-09861` — Daily2025-11-15补Nov14；exact-v1 III/V–VIII直接必要，2+2+2=6，thermal×同步/C3争用与lead诊断缺口深入。保2×8MI300X/FSDP1/2/Llama8B与Mistral7B/bf16-fp8/有限稳定窗口、kernel-duration吞吐非完整E2E、相关非唯一因果、等lead分母退化及硬件约束/全调节费，不采免费午餐/集群金额/寿命和推理通用保证。未运行代码或复现；实际PRE/SAVE/POST见本日canonical及sole review。

- `SF-2025-ARXIV-2511-05028` — Daily2025-11-11补Nov10；[exact-v1](https://arxiv.org/html/2511.05028v1)sole R67首次必要由writer完整消费，2+1+2=5，仅frozenfeature资产/binaryhead目标及参与分布。保labelskew反例/有限centroid条件、ratio非绝对质量/异encoder与Acc@95/通信费用；未核图像素/代码/FL复现。全文PRE/SAVE/fullselfread/same solePOST只本日canonical，不预日级。

- `SF-2025-ARXIV-2511-05283` — Daily2025-11-11补Nov10；[DS-ADMM exact-v1](https://arxiv.org/html/2511.05283v1)§2–5/B/C必要，2+2+2=6，仅双约束/分组prox-dual与半步载荷时序。保四向量总量、凸/metric-subregular条件、谱常数独立反例/r1边界/非净时间及全费；未核图像素/代码/复现。完整PRE/SAVE/fullselfread/solePOST仅本日canonical，不预日级。

- `SF-2025-ARXIV-2511-05242` — Daily2025-11-11补Nov10；[MILE exact-v1](https://arxiv.org/html/2511.05242v1)II–VII/B/C必要，2+2+2=6，仅双参数/梯度差单消息周期混合。保初始化/谱与τ/步长、平均stationarity非global/末态、随机噪声地板及cache重算/全费；MathML根号分母已核，未核图像素/代码/复现。完整PRE/SAVE/fullselfread/solePOST只本日canonical，不预日级。

- `SF-2026-ARXIV-2611-05104` — Daily2026-11-05补Nov04；nov05_source_slice首次必要exact-v1 §1/3–7/A.4/D.4，独核nov05_independent_slice补D.3，2+2+2=6。仅固定support、端口/collective部署联规；保roofline乐观、均衡无routeroverflow/主路径overlap/无jitter、sim非实物与TDP/internalprojection反侧，不采headline速度/能效或SLO。未核实现/复现；REVIEW_SLICE S2–S3必要/actualowner/完整稿PRE通过，本人真实SAVE及局部自读后待同sole actualPOST，不预DAY。

- `SF-2026-ARXIV-2611-00646` — nov04_admission_calibration，Daily2026-11-04窗Nov03，2+3+2=7，原位发布/生命周期受影响域深入。本人首次必要[ShardFly exact-v1](https://arxiv.org/html/2611.00646v1#S3)§2同步合同/§3全core/§4、§5.1–5.4与A末/B1–5关键预算/验收，slice31-00646原件；仅完整quantblock依赖×cross-tensor FIFO/persistentkernel及同步plan替换。保source冻结/全rollout暂停/安装barrier、ready/credits寿命、固定trainer/instance拓扑与suffixremove、无任意故障原子性；FP8 staged同组件增量1.085×、最佳WB增量与headline分开、steadyresident-v-tracked口径、验证/准备另费及16update非收敛/FP8质量保证。H20-3e/RoCE、BF16/E4M3+FP32scale与全部制备/布局/加载/校验/回归费保；未全A分配算法/图像素、核代码/复现。root实际owner/完整稿PRE后本人仅授权一段+唯一SF/本人注真实SAVE，完整新增、直接两肩与本人注已自读，实际POST待root，不预I或DAY。

- `SF-2025-ARXIV-2510-27486` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27486v1) Alg1–2/Problem/三Challenge/均值分块Eq4实际读，R108其余必要/直接反侧复用，原2+2+2=6，localvector-v-blockmean通信-v-nextinit差额深入。保decay符号/Alg3不同与PAC中心等强recipe隔离、m/v不同时钟/初始化未闭、3d+2B全通信非O(B)、alpha/QQP反侧与全费，不授原算法收敛/隐私或净墙钟。未核代码/像素/训练复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2025-ARXIV-2510-27645` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27645v1) II/III实际核心读、R89全部必要/直接反侧复用，2+2+2=6，localoracle/storage-v-networkLMI组合资格差额深入。保correctfixedpoint独立假设/DGD偏点反例、V-v-Euclid速率/gamma1额外条件、充分非必要/固定gamma求解和全费，不授LLM/实际网络稳定或全局最优。未核solver/代码/像素或复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2025-ARXIV-2510-27396` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27396v1) §2.1/2.3–2.4/3.1实际读，R79全必要/直接反侧复用，2+1+3=6，黑盒块查询/两层slack协调的误差资格差额深入。保Lemma3小radius反例、Ass8额外假设、容差/serial-v-Jacobi未闭，只局部理论/recipe隔离不全familyH；maxblock非sum、CPU小NN非LLM及全费。未核代码/并行运行/复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2025-ARXIV-2511-02754` — Curie，Daily2025-11-06补Nov05；exact-v1 §3/Eq4–5/Alg1、§4.1–4.3假设2–3/定理5/7/9与§5.1–5.3，2+2+2=6，仅一次全局gradient统计→hub surrogate的快照/目标身份差额深入。保强样本/节点条件、200重复小Ising与频繁SVD基线、hub全费/无网络实测；不采用完整统计recipe、LLM/临床效果或梯度无泄漏。未核A–F完整证明、源码或复现；完整PRE/实际SAVE/selfread/solePOST依本日canonical真实后到层，不预签。

- SF-2026-ARXIV-2610-41525 — Nov03 author，Daily2026-11-03/BJTNov2；exact-v1必要Source R22–24有效，R45 actualowner核具体gap、root七原双锚lease后仅两段与本人note真实SAVE；保canonical采用限定/直接反侧与全费，不采无损/全局最优/生产SLO。作者SAVE后完整自读新增与双侧，待sole-reader唯一actualPOST，不预完成或重复PRE。

- `SF-2026-ARXIV-2611-03577` — Daily2026-11-04；[Sonar-MoE exact-v1](https://arxiv.org/html/2611.03577v1#S4) §3–7/Alg1/Eq2–5/Tables1–8及Limitations，2+1+2=5，clipping/accumulation更新语义深入。只采batched hook粒度与专家梯度生命周期，保A1/noexpertclip等价、A>1改算法反慢、单GPU/bf16/Alpaca/seed42、activation主峰与未实现DP/allreduce边界；页脚所印MLSys2025发表归属未认证，不以模板证明早发表或全球首创。未核artifact或复现实验。

- `SF-2025-ARXIV-2510-26709` — Daily2025-11-01补Oct31；exact-v1 III–VI/Prop1–2proof/Alg1/Thm1/TII–VI必要，2+2+2=6，同步sketch先统一当前support/再传真值gap深入。保m3/n2/r1/K1重复row合法期望反例、收缩与依赖rate不采用、不抹Prop1/globalproxy协议；RandK实际更快、dense/任务反退、SHM关闭NVLink50iter非真多机/全费。未核引用基础lemma/像素/源码或复现，后版不填v1；必要/全文PRE/SAVE/selfread/actualPOST只真实后到层。

- `SF-2026-ARXIV-2610-36339` — Daily2026-10-29，2+2+2=6采用接口深入，[exact-v1](https://arxiv.org/html/2610.36339v1) §2.2/3.1–3.5/4/5.1–5.3；方向互补/统一band+epoch，N/S含padding全量字节明确，保line-rate/余量/模拟switch、cosine非bitwise与全费；root必要/actualowner与修后完整PRE通过，R20实际完整新增/双侧/本人注POST通过，未核代码/复现。

- `SF-2025-ARXIV-2510-24155`：Daily 2025-10-30补充10/29；[精确v1](https://arxiv.org/html/2510.24155v1) §1.3/2、Remark3.1、Thm4.1及必要proof、PL分支条件、§5与AppA.1/2，2+1+2=5，具体ordering/tracking缺口深入。只采用local cycle结束后平均gradient再更新momentum及共识状态分责；保smooth/噪声/W、PL与stationarity分责、Q/谱/初始误差及logistic模拟边界，v4更新顺序未变但不移入新增下界或照录v1双最优。未运行代码或复现。唯一reader Hypatia R12实际必要证据/完整两段PRE通过、root仅本两段及末注ownership协调；writer真实保存并完整自读后，Hypatia R15已实际磁盘核两段/直接两侧/本人注，唯一actualPOST通过，窄位生效释放。不授整日报DAY/FINAL。

- `SF-2026-ARXIV-2606-19989` — Jun20补Jun19，exact-v1 §2/T1/§3.1/6与C.3–6/F必要见独核§144；原2+2+2=6，纠错受影响域深入。只纠正文/旧trace的一般等待效率归因，保postprocess batching有效机制；finite sampler/统一collective、join身份与non-join配额、Lmax proxy和非iso-token反侧近文。未核实现/复现；PRE/SAVE/POST以后到为准。

本人注：`SF-2025-ARXIV-2510-18121` — Locke，Daily2025-10-23补Oct22；exact-v1 §4–6.3/8必要，2+2+2=6，仅无参数CA池/query-shard重批与原地角色切换差额深入。保H200/TP8、短context通信反侧、基线重实现/缺deferred execution及KV驻留/规划全费，不授bitwise梯度或普遍领先；未核实现/复现。整体PRE/SAVE/全自读/sole actualPOST仅本日实际层。

- `SF-2025-ARXIV-2510-05476` — Cicero，Daily2025-10-09补Oct08BJT；[cMPI exact-v1](https://arxiv.org/html/2510.05476v1)A149首次必要§2/T1、§3全/API T2及§4全部决定文字，2+2+2=6，仅CPU MPI跨host DAX对象/RMA与每pair SPSC消费者深入。保coherence/原子/完整指令序未认证、CPU复制与大包反退、TCP非RDMA与模拟/collective future及全费，不采零拷贝/AI全链净速或通用并发proof。未核曲线像素/MPICH代码/跨机复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05468` — Cicero，Daily2025-10-09补Oct08BJT；[AMAQ exact-v1](https://arxiv.org/html/2510.05468v1)R249唯一首次必要§3–6/主T1–5/A1T6–7/A4T10/A5稳定性一次采用，2+2+2=6，仅splitPEFT通道精度独立更新/高低bit路径深入。保proxy非wireformat/目标与rounding未闭、初期预算/实际相对fixedbit字节与时延反退、质量失稳及全费，不采无损/隐私/净加速或完整recipe。未核全附表/图像素/bitpacking实现或训练复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。
- `SF-2025-ARXIV-2510-05361` — Cicero，Daily2025-10-09补Oct08BJT；[MT-DAO exact-v1](https://arxiv.org/html/2510.05361v1)A141首次必要§2–5/Alg1/Th1/T1、A/B1–3/E1–3，2+2+2=6，仅local间隔×inner快慢moment与状态同步差额深入。保SGDM概率sync假设非ADOPT全证明、Alg顺序/clip与β2口径未闭、强QHDDP小模型反退、实测与估时/调参全费，不采跨地域已部署/普遍净速或完整recipe。未核全ADOPT算法/全证明/MI推导、像素/代码或复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。
- `SF-2025-ARXIV-2510-05943` — Cicero，Daily2025-10-09补Oct08BJT；[EARL exact-v1](https://arxiv.org/html/2510.05943v1)R114唯一首必要§2–5一次复用，2+2+2=6，context/rollout TP与reference-logprob consumer路由差额深入。保avg非max长尾、仅rollout/仅reference实测、128H100/TCP局部非千卡E2E和全profile迁移费，不采全阶段joint/asyncreplay、无限context或稳定训练SLO。未核图像素/代码/集群或训练复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-06710` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06710v1)，2+2+2=6，Jason R57唯一补必要3.2–3.4/4.1–4.2/5.1/5.2/T4–5/5.4/7，旧3.1/资源局部复用，作者不二Methods。仅simulator/actionchunk资源与reset/mask消费者差额；保OFT约15:1反退/CPU合置、baseline多因素、130训练task非未见、30实机8成功、8/16/32H10080GB与全render/offload训练费，frames/epoch非time-to-quality或安全。未核图像素/源码/集群复现；完整PRE/SAVE/selfread/solePOST仅实际后到，不预签。

- `SF-2025-ARXIV-2510-03434` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，作者A135 exact-v1 S1–4/S2全机制/式1–15/T1–3必要，root R141另一角色关键原式/反侧通过。仅独立专家优化与另训noisy-state router/推理组合，非参数平均/joint-FT或原同步轨迹；保时间target缺1/t尺度/条件posterior、全noise先验/topk非full field、router配置分尺度、T2 top1/full反退、总容量/全数据router与不同FID人口、A40→A100等效非净费。原16x/14x不授等质量/生产异构扩展、exact全分布或隐私，全部制备/专家/router/驻留/采样评价计费；未核代码/图像像素或训练复现，R147整体PRE原稿后A141真实SAVE/fullselfread，root R149本项唯一actualPOST通过，指定窄位释放；仅同步既成状态，不预DAY。

- `SF-2026-ARXIV-2606-14416` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14416v1)§3/Alg1/Th3.1/4.1–2/T1/A/B/C1必要，2+1+2=5，PC非交集/最终更新约束差额深入。保signed平方排序反例、feature strength猜想/BN配置混杂/单orth退步与全部费用，不授双约束无偏/泛化保证或已修算法；未核曲线像素/code/复现。作者唯一首备，reader§137必要/actualowner/整体PRE通过并直接窄授，作者已真实SAVE，reader§138唯一实际POST通过、窄位释放；本注仅行政同步既成，不预DAY。

- `SF-2026-ARXIV-2606-14354` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14354v1)II–V必要，2+1+2=5。仅有损高位base去重/逐坐标ID与变动字典码长，保未披露g/整数映射/metadata、无errorfeedback及IID单任务全费，不授lossless、非IID/LLM保证或实际网络SLO；未核像素/code/复现。作者唯一首备，reader§121必要/actualowner/整体PRE通过并直接窄授，已真实SAVE且reader§123唯一实际POST通过，指定窄位释放，不预DAY。

- `SF-2025-ARXIV-2510-01377` — Hilbert，Daily2025-10-04补Oct03；DeMuon exact-v1 I-A/B/II/Alg1/III必要，2+2+2=6，matrix-sign/tracker/parameter-mixing次序具体gap深入。保primitive双随机一步谱反例、平均不交换、exact/finite-NS与零处理、3M八节点局部反退和全费；不采全IV/rate或centralized等价。current v2明确newproof/加速信号不倒填本v1；未核代码/图像素/复现，PRE/POST仅按唯一reader实际记录同步。

- `SF-2026-ARXIV-2606-11390` — Daily2026-06-12补Jun11，supp_jun12；[exact-v1](https://arxiv.org/html/2606.11390v1)，2+2+2=6。operator级aggregate device、stream/events分责及CPUfallback；保fixed-batch slowdown、A4仅单diffusion sampling、全费/退路，不授所有模型透明scaling或当前API实现认证。未核代码/复现；唯一非writer jun12_review_finish §102必要/actualowner/唯一原稿PRE通过并窄授，真实SAVE，唯一非writer jun12_review_finish §103已实际完整新增/两侧/本人注POST通过，精确窄位释放；仅行政同步既成结果，非DAY授权。

- `SF-2025-ARXIV-2510-00606`：Daily2025-10-03补Oct02；[ElasWave exact-v1](https://arxiv.org/html/2510.00606v1#S4.SS4)，2+2+3=7。只采logical sample/layer对应RNG随弹性计划迁移与microbatch梯度人口；保每forward进度/备份、浮点顺序残差、96NPU吞吐与8→7LoRA一致性不同范围及全部host/迁移/回归费。不授恒batch即原轨迹、bitwise/任意故障或完整系统recipe；未核代码/复现。Kuhn R8日期/R19窄必要、actualowner及整体PRE通过，真实SAVE/fullselfread，Kuhn R24唯一actualPOST通过，窄位释放，不预DAY。

- `SF-2025-ARXIV-2509-23472` — Singer，Daily2025-10-01补Sep30；[LoRAct exact-v1](https://arxiv.org/html/2509.23472v1)§3–4/Alg1/T1–6/A4必要与A6，R108原2+2+2=6/R112必要通过。仅fullforward/压缩保存/backward近似与preNorm共享输出/RMS，不授无偏梯度、全部tight理论或净速；保采样漏高能方向、rank条件/正指数与good-event印式差额、gamma/epsilon实施未核、FLAN/PPL/vision反退与全部在线分解/重建/训练回归费。未核全proof/像素/代码或复现。A131原三项经Sartre R116整体PRE通过并依root明确委托actualfresh独立窄授，Singer按原稿真实SAVE，完整新增/直接两侧/binding/本人注自读后交Sartre本项唯一actualPOST；Sartre R118本项唯一actualPOST已通过，整合即时生效且指定正文/本人注窄位释放；本尾仅同步既成事实，不第三研究或授DAY。

- `SF-2025-ARXIV-2510-00991`：Daily2025-10-03补Oct02；[ICCL exact-v1](https://arxiv.org/html/2510.00991v1#S3)，2+2+3=7。只CPU-driven reduction-free P2P/registeredbuffer、receiver done/acked frontier重传与WR/WC窗口sensor；保stream/host活性、done非下游消费、timeout非故障真值、10s retry停顿/window滤瞬态及CPU/NUMA/backup/monitor全费。不授任意collective SM-free/零停顿、optimizer exactly-once或训练推理SLO；未核实现/故障注入或复现。Kuhn R8日期/R17必要、actualowner及限定稿整体PRE通过，真实SAVE/fullselfread，Kuhn R18唯一actualPOST通过，窄位释放，不预DAY。

- `SF-2025-ARXIV-2510-00207`：Daily2025-10-03补Oct02；[FlowMoE exact-v1](https://arxiv.org/html/2510.00207v1#S3)，2+2+3=7。只采MHA/gate/expert共同microbatch依赖、非抢占ready-A2A优先/ready-AR块填空；保累积/完成后更新、zero-startup理想界非实机最优、BO启动费、A2A饱和/小batch反侧与全部成本。FP32两旧GPU/网络局部结果不授通用加速/bitwise等价；未核代码/复现。Kuhn R2日期/R9必要、actualowner及整体PRE通过，真实SAVE/fullselfread，Kuhn R13唯一actualPOST通过，窄位释放，不预DAY。

- `SF-2026-ARXIV-2606-10415` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10415v1)必要，原6分；仅上述有限接口，直接反侧与全费用近文保留，不授无损/全局保证/通用SLO。未核实现/复现；reader§94必要/actualowner/唯一PRE通过并依root委托窄授后已真实保存，reader§98唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-10440` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10440v1)§3/4.1–4.7/5.1–5.5必要，2+2+2=6。只cacheline控制/数据共同争用与InfraGraph共同输入，保get/put反转、generic模型/未实机校准、backend差异和全费用，不授绝对精度/真实训练SLO。未核运行模拟或代码；reader§58必要/actualowner/唯一PRE通过并依root委托窄授后已真实保存，reader§63唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-10493` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10493v1)§2.2.3/3.1–3.2/4.1–4.2/4.7/6必要，2+2+2=6。只SmallEP全token复制/本地gate/先weightedpartial的条件交换，保dtype/冗余驻留、20K单层非SLO/短prefix和异平台估计反侧；不授五模块全栈普效。未核实现/复现；reader§56必要/actualowner/唯一PRE通过并依root委托窄授后已真实保存，reader§59唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-11081` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.11081v1)§3–4/B/C/E1/F，2+2+2=6。只pre/post-local纠偏与inner/outer/gossip接口耦合，保LocalDAdam派生资格、logicalworkers/同token非曝光、single-run、sparse质量差/70B模拟及SGD与fault假设，不采同步等价/普遍速度。未核代码/复现；reader§31必要/owner/唯一PRE通过，root窄授后作者真实保存，reader§33唯一实际POST通过，窄位释放；不预签日级。

- `SF-2026-ARXIV-2606-11169` — Daily2026-06-11补Jun10；Piper [exact-v1](https://arxiv.org/html/2606.11169v1)§3–6必要机制/主对照/直接反侧，2+2+2=6。只策略指令→统一compute/communication DAG→每设备计划接口，保fully-traceable/限定shard与P2P顺序、启发式失败/所有费用；PCIe模拟、kernel差额与weak scaling不授任意策略正确/全局最优/生产收敛。未核代码/复现；root SUP_REVIEW_20261026 §6已实际必要Source/现owner/逐字PRE通过并窄授，作者真实保存并完整自读后，root§7实际新增/完整直接两侧/本人注唯一非writer POST通过、窄位释放，本句仅行政同步既成结果，不预签日级。

- `SF-2025-ARXIV-2509-26541` — Daily2025-10-02补Oct01；[TASP exact-v1](https://arxiv.org/html/2509.26541v1)§3–5/Alg1–3/§7，2+2+2=6。root A5首备→Helmholtz R6有限必要采用；只多ring的KV分流/partial-softmax合并及collective映射选择，保n≥8且4整除的构造边界、Eq5/6索引反例、不把逻辑边独立当物理无争用、非完整训练与计时/concat/小通信反侧及全费。未核代码/反向实现或复现；R33原稿通过后真实保存，Helmholtz R37实际写后通过，指定段与本人注已生效释放。本尾只同步既成结果，不第三审阅或授整日完成。

- `SF-2025-ARXIV-2509-22418` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1](https://arxiv.org/html/2509.22418v1)§2/Alg1/2.2.1、§3/T1/F2–3文字与A–D直接反侧，2+2+2=6。仅fullforward/固定参数切片gradient与完整inputJacobian、coordinate实际更新者count/outeraggregate分责；保activation不省、PPL/额外token/assignment迁移与全费，慢网time仅模拟，不授DDP等价、无损/净速/实现或复现。Einstein11整体纯PRE/root本轮fresh独立新窄授已通过；已按原技术稿真实保存，完整新增/直接完整两侧与binding/本人注及保护组已实际自读，限定检查通过；Einstein14本项唯一actualPOST已真实通过，原三项生效且指定窄位释放；仅行政同步既成事实，不第三或授DAY。

- `SF-2026-ARXIV-2606-09200` — Daily2026-06-10补Jun09；6分；exact-v1 §2–5，只tile/sharedmem驻留与pending communication priority分责；保MI250X反退、低occupancy非最高GEMM、真实optimizer依赖和全费，不授抢占或完整训练SLO。jun10_review必要/actual owner与原稿一次采用核通过，root仅授指定完整相邻窄位；作者已按稿真实保存，待唯一非作者实际POST。未核代码/像素/设备复现，不代表日级验收。

- `SF-2026-ARXIV-2606-08476` — Daily2026-06-10补Jun09；6分；exact-v1 §2–5，只docmask下prefix KV通信人口与Whole/PerDoc联合plan；保单节点8H100/采样序列head配置、heuristic非ILP最优、全部packing/规划费，不授跨节点完整训练收敛。jun10_review必要/actual owner与原稿一次采用核通过，root仅授指定完整相邻窄位；作者已按稿真实保存，待唯一非作者实际POST。未核代码/像素/设备复现，不代表日级验收。

- `SF-2026-ARXIV-2606-07019` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.07019v1) §3–6必要由root首次首备，本作者实际另一角色采用SUP_REVIEW §3，不重复GET/Methods。2+2+2=6/参与组与中继域具体gap深入，保组外资源授权为工程推断、heuristic非全局最优、shared资源/组数反侧、ASTRA-sim与MSCCL正确性角色及全费；不授生产网络安全或训练提速。本人实际当前owner/Ch35交接/Ch37开头已核，root已核两段literal及完整直接两侧并授窄位，作者已真实保存并完整自读新增、直接完整两侧及自身H2注；root SUP_REVIEW §8唯一非writer实际POST已通过，指定窄位已释放，不预DAY。未核artifact/复现，不授DAY。

- `SF-2025-ARXIV-2509-19836` — Aristotle，Daily2025-09-26补Sep25；root五日期→作者15实际采用，Einstein14首次2+2+2=6；[BurstEngine exact-v1](https://arxiv.org/html/2509.19836v1)§2.2/3.1–3.4/E4–14/Alg1–3/4.1–4.5/T1–5及直接caption，root唯一首备→作者23回原域actual采用闭合，reader后只角色复用不第三Methods。仅softmax反传驻留/传输对象与逐query统计差额；保Eq7/8完整跨行与Alg2行D不合及有理数反例、Alg3旧logits存储/重算桥与P+E/shape未闭、mask印式、headloss不授完整exact无重算配方，非全篇D。保A800/A100分域、FSDP/offload/head数不matched、T2吞吐/内存反退与至少15%口径未闭、弱非强扩展及全部buffer/重算/通信/训练验证费；不授普遍净速/收敛或SLO。未核图像素、实现或复现；当前owner/完整原三项经Einstein19整体纯PRE通过，root本轮actualfresh完整正文/真H2保护组后独立新窄授；现已按原技术稿真实保存，完整新增/直接两侧/本人注及保护组自读与限定检查见本日作者27。Einstein23本项唯一actualPOST已实际通过，指定正文/本人注位生效释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-05951` — supp_20260606_author，Daily2026-06-06补Jun05；exact-v1 III-B/IV–X必要/直接反侧，保原3+3+3=9/唯一Ch36。只GPU发起/进度与scope/team同步状态分责，旧有效机制/硬件摘要复用，不由旧trace授I。保主要分析3.3.9与文档3.5.19不同、transport/inter-node反侧/timeout、RMA非collective和完整费用；GIN转述非本日rerun，不授性能/收敛或SLO。未看全图像素/核代码/硬件复现；R9必要/原两段PRE及root本轮fresh新窄授后已真实SAVE并完整新增/两侧/本人整注自读，唯一POST待后到事实，不预I/DAY。

- `SF-LIBRA-AGENTIC-RL`：Daily2026-06-04补Jun03；exact-v1 §2.2–5/6/7.1–7.4/A1–3必要域，2+2+2=6；具体增补toolreturn条件remaining distribution/mean-P90 migrationguard，旧同familyNC不作本次充分覆盖。保全corpus coldprofile/稀疏回退、cost与异步语义分责；不采用zero-gradient恢复等价、泛化因果或后版NPU/headline。未核图像/代码/复现。已真实保存并完整自读，独立reader R30唯一实际POST通过，指定窄位生效释放；仅同步既成事实，不第三Source或授DAY。

- `SF-OPTCC-ASYMMETRIC-ALLREDUCE` — root，Daily2026-06-03补Jun02；[exact-v1](https://arxiv.org/html/2606.01680v1) §2–6必要流、成本与SimAI反侧，2+2+2=6。复用同alias/owner，仅补四阶段partial交接、pipeline依赖和模拟非实机边界；不授完整formalproof或普遍最优，未核代码/复现。原两段/binding及旧Jun02trace不搬；独立reader R34 Source/actualowner/原单段PRE通过，已真实保存，独立reader R35唯一实际核新增完整段、直接完整两侧/binding及本人注POST通过，生效释放；本尾仅同步既成，不预DAY。

- `SF-2025-ARXIV-2509-15058` — Aristotle，Daily2025-09-20补Sep19；[exact-v1](https://arxiv.org/html/2509.15058v1)§3–6/式3–5/T1–2/直接消融与§7必要，作者138首备/Einstein142一次实际采用，原2+2+2=6，split压缩图/原目标区别具体gap局部深入。保softlabel/组大小/selection身份、固定分支链式梯度非原batchSGD、有限logistic counter非DeiT复现、Gamma/B与wire费用未闭、T2反退/F5模型口径/通信预算多步及全费；不把§3未压缩SGD等价误套ADC，不授无损/FL/真实网络或SLO。未核全曲线像素/代码/训练复现；本原三项经Einstein145纯PRE/root当轮actualfresh独立新窄授，作者144按原技术稿真实保存并完整自读，Einstein148唯一actual完整新增/两侧/本人注POST通过，I23生效/本指定窄位释放；本尾只行政同步既成事实，不第三研究或授DAY。

- `SF-2025-ARXIV-2509-12930`：exact-v1 §2/式1–12/Alg1、3通信/计算、4假设/proxy、5.1–5.5/Alg2、6/表2–3与7结论，原2+2+2=6/模态支持与聚合consumer gap深入；Helmholtz205首备→author257一次必要采用。只decisionfusion/单模态loss与当轮每模态参与分母，保partial不继承full无偏、固定client缺模态非sample级、proxy/energyqueue非准确率/真实deadline、印式B符号/导数冲突及全部统计/训练/通信费，不采完整optimizer、普遍泛化/隐私或SLO。未核全部证明/图像素/代码或复现。原三项Helmholtz221纯PRE/root本轮fresh独立新窄授后真存完整自读，Helmholtz225唯一actual完整新增/两侧/本人注POST通过，I35生效/窄位释放。本尾仅同步既成事实，不第三书文/Source或授DAY。

- `SF-2025-ARXIV-2509-11076` — Sep16补窗/Bernoulli；Chameleon exact-v1 §2–7/9/Eq1–3/Alg1–3/T1–4/A–C，2+1+2=5，L82必要采用/唯一Ch36窄gap通过。仅eager序列计划失效/分层画像与匹配proposal、实际跨流完成分责；保匹配/估时条件、原有限NPU对照/推算与全费，未核实现或复现。L84逐字PRE通过、root fresh仅授本段/独立marker/本人注；现已真实保存并完整自读新增/全部直接两侧/本人注，L87唯一nonwriter实际完整POST通过，I17生效释放；仅同步既成事实，不第三书段。

- `SF-2026-ARXIV-2605-18683` — Daily2026-05-20补May19；[exact-v1](https://arxiv.org/html/2605.18683v1) §2–7/H1–4必要域，2+2+3=7。仅重传责任改变后的window/PSN回收不变量；保ModeII PSN同步/确定归约额外buffer、H2有限Tree3-2×3packets/最多一次loss、Tofino仅II与host拷贝、emulation/仿真/RTL分证及非全面性能优势。不采任意规模活性、MoEAlltoAllv或生产性能/安全，未核代码/复现。准入/date R57有效；Source及actualowner/逐字PRE R61通过，root授精确窄位真写、reader R63实际新增/两侧/本人注非writer POST通过、窄位释放，非DAY。

- `SF-2026-ARXIV-2610-22769` — Daily2026-10-20窗Oct19；3+2+2=7且纠错深入，exact-v1正确PDF extracted必要§5/7/8/9读段，非旧错误visible。只采非线性tile-wave/floor的minmax split与物理绑定/transport/timing分离；保原job归因未闭、MI100调优改变floor、计算新split未重跑/有限重复、不同精度与全费。Ch36 Straggler段及异构update/拓扑具体比较，补一次算子分区而非重复更新语义；oct20_author_resume独立Source reader兼writer，root授新位，两段/本注保存，已实际完整顺读新增/直接两侧/本人注，root已实际非writer完整读取新增、直接两侧及本人注，POST通过、窄位释放，不授DAY。未核kernel生成码或复现。

- `SF-2026-ARXIV-2610-22890` — Daily2026-10-20窗Oct19；exact-v1 III–IV/V-A–D必要原证实际独核，2+2+2=6。systems作者必要Source由oct20_author_resume非作者通过；实际比较127 ByteExpress接收槽/注入窗口，仅补rank额度不足一槽后的node-pair共享及progress责任，保CPU-PSM2/无compute、截断goodput与完整runtime分账、均匀反退、无quiescence与全费。不授MoE训练/无死锁/实现复现。root授Ch36窄写，两段与本人注已保存，已实际完整顺读新增/直接两侧/本人注，root已实际非writer完整读取新增、直接两侧及本人注，POST通过、窄位释放，不授DAY。

- `SF-2026-ARXIV-2610-23064` — Daily2026-10-20窗Oct19；exact-v1 IV/V-A–B/Algorithms1–2/VI-A–D必要原证实际独核，2+2+2=6。systems作者必要Source由oct20_author_resume非作者通过；实际比较动态plan/组合峰/SlackSwap，仅补gate可见时点、shared activation consumer一致与四队列prefix/barrier/x−y>2。保greedy非全局、匿名GPU与重启baseline/质量/全费，不授量化无损、浅pipeline任意重排或复现。root授Ch36窄写，两段与本人注已保存，已实际完整顺读新增/直接两侧/本人注，root已实际非writer完整读取新增、直接两侧及本人注，POST通过、窄位释放，不授DAY。

- `SF-2026-ARXIV-2605-11215` — Daily05-14补May13；exactv1 §4/Alg1、§5/A1.1/F，2+2+3=7。只采共同world-epoch bucket rewind与B贡献配额、exchangeable replacement分责，保完整replica、无限不lap/disjoint条件、非bitwise、注入failstop人口及alive-GPU归一口径/总费，不授非IID或任意故障等价，未核实现/复现。root必要Source/实际owner/A7.3逐字PRE已通过并授本单段/独立marker/本人注窄位；作者实际保存，非writer actualPOST待，不预支整合或DAY。 root新反例触发A13最小纠正PRE已通过并授位：旧compound双binding内部两段/diagram实际按稿收窄为声明的update合同，保10501 config机制与其原binding，移除不支持的11215旧归因/共同末引；本次1077段保11215唯一正文依据，纠正后actualPOST待，未新授10501证据升级。 截至后续有效结论：root R6已实际非writer完整新正文/直接两侧/本人注及A13纠正后的完整compound局部POST通过，窄位释放；此前待核仅过程时态，本注只行政同步，不授DAY。

- `SF-2026-ARXIV-2610-21162` — Daily2026-10-17窗10-16；[BCL v1](https://arxiv.org/html/2610.21162v1) §2–4/6/9，2+2+2=6；root必要Source经ORG_B S43补前部并独核，唯一owner本章。采用rank-local fixedB窗口/不可消下界，保step共批改变、不同loader非单因果、未验质量/restart与全费；实际非作者写后复核通过（ORG_B S47），未复现。

- `SF-2026-ARXIV-2605-00723` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00723v1)，2+1+2=5，具体owner差额深入。reader R32实际必要Source/date/直接反侧；root C13实际owner完整局部邻接/逐字PRE通过，授本单段及本人注。采用限制和全部费用近正文，不授普遍理论/性能/安全；作者已保存，root C15非writer实际正文/完整局部邻接及本人注POST通过、窄lease释放，不预签DAY，未核实现/复现。

- `SF-2026-ARXIV-2604-22072` — Daily2026-04-28补Apr27；2+1+2=5，v1§III～VII，逐坐标M分片的单function工作集与对象请求权衡具体差额深入；float32/randomupdates、暖态聚合非完整训练，TableIV/VI漏write与S3跨表费用隔离，不采bitidentity/无上限模型或全链加速。reader必要Source/date/实际owner与逐字PRE通过，root授指定两段+本人注窄lease；作者已写并顺读完整邻接，reader实际非writer正文/完整两侧/本人注POST通过，root接纳并释放窄lease；作者仅行政同步本注并实际读回。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-22126` — Daily2026-04-28补Apr27；2+2+2=6，exact-v1§4.3～6.5必要机制与反侧；2R有界/epoch/host manual-progress、single-active与fail-stop/reliable-RDMA、MapleAM/Cannon反侧均保留。fresh reader必要Source/date/具体owner/逐字PRE及非writer实际POST通过，root接纳并释放两段+本人注窄lease；作者仅行政同步本注并读回，不授DAY。未核实现或复现。

- SF-2026-ARXIV-2604-19654 — Daily2026-04-23补Apr22；[FEPLB exact-v1](https://arxiv.org/html/2604.19654v1) §2–5/Tables1–4，2+2+2=6，为whole-expert/Copy Engine与static-compute隐藏窗口缺口深入。保CE共享NVLink/HBM、CPU/buffer费用、低EP backward反退及native梯度/版本协议需另验，不授完整训练等价或免费通信。root必要Source、自然日资格及规范性窄改PRE通过，按指定窄lease写入；root实际正文/完整邻接/本人注非作者POST已通过，指定窄lease已释放；作者仅行政同步并读回，未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2603-11438` — Daily补查 `2026-03-14`；[exact-v1](https://arxiv.org/html/2603.11438v1) §3–5/Tables1–2与§7，2+2+2=6。原verified-policy框架保留，补callback函数指针更新、在飞旧程序回收及map身份的实际差额；两处原资格收窄，不授全rank同切、collective一致、TCB无缺陷或生产安全。必要Source/actual Ch36邻接与逐字PRE由mar13_admission_review非作者实核通过，root窄写两段及资格修正；mar14_supplement非writer实际227–281完整邻接、新265/267、资格/diagram及本人末注回源POST通过，root实读记录后释放窄锁。未核代码或复现，不授日级验收。

- `SF-2026-ARXIV-2610-09372` — Daily `2026-10-09`；[Expert Coupling exact-v1](https://arxiv.org/html/2610.09372v1) §I–III/TableI、完整§V–VII、必要A-A/TableII/A-B。2+2+2=6，已有coactivation合置不重复，TP=EP/SP reduce-scatter转token/residual owner与all-gather恢复canonical身份具体gap深入；总bytes≠最忙链路、top6单node shuffle反收益及双置换/等待费用近文。12层/13.6B、top2/6、2.1Btokens、MI300X/xGMI/RoCE、BF16+FP32router/optimizer；clean与instrumented各10有效步中位数不是独立训练重复，不授长期能力、逐bit、CP或inference。review_mar11_continue为本项证据/正文作者；root实际必要Source、actualCh36 Cobalt完整邻接与PRE通过后授单段+本人注锁，作者已写并顺读完整局部，root非writer实际新785、775–798完整局部邻接与1852本人注POST通过，Ch36窄锁释放。未核代码/复现，非日级验收。

- `SF-2026-MINIMAX-FORGE-CN-20260212` — Daily `2026-02-13`来源遗漏增量；[中文官方Feb12稿](https://www.minimax.cn/blog/forge-scalable-agent-rl) §1.2/2.1/3.1及必要3.2/4反侧，2+2+2=6、受影响调度边界深入。采用有界生成序号消费窗，不授policy age/unbiased/无HoL或prefix40x调度收益；窗口等待、恢复协议、额外状态和FIFO/已验证有界异步回退近正文。root实际必要原源/owner PRE通过并授两段及自身末注窄锁；作者正文/完整邻接顺读，root非作者实际1272/1274正文、1262–1282邻接及1846自身末注POST通过，窄锁释放。未核实现/复现，非DAY。

- Daily `2026-10-08`：`SF-2026-ARXIV-2610-07516`，[NCCL M2N v1](https://arxiv.org/html/2610.07516v1) IV–VIII；采用placement-derived overlap/唯一贡献者/domain leader与caller-stream边界。GB200/NDR局部microbench与256GPU NeMoRL单迭代分账；最低validated variant、8replica部分pending、理论SOL遗漏pack/startup，不授训练收敛/elastic/任意mesh。

- Daily `2026-10-08`：`SF-2026-ARXIV-2610-07098`，[T-CCL v1](https://arxiv.org/html/2610.07098v1) §III–V；采用节点内 shard/TMA 流水与 stage 回收，双H100/四GH200、小消息/小GEMM反侧与graph-off条件保留，不授通用加速。
- Daily `2026-10-08`：`SF-2026-ARXIV-2610-07333`，[RelayMoE v1](https://arxiv.org/pdf/2610.07333v1) §3/4.2–4.5；HTML评价截断由精确PDF恢复。仅采用ring/hop-local重构及梯度归属；不同microbatch、recompute与production并行配置分账，OOM/慢侧、1500-step loss非bitwise、长运行非有效context均近正文。
- Daily `2026-10-08`：`SF-2025-ARXIV-2507-21372` 当前扩展 [2610.07230v1](https://arxiv.org/html/2610.07230v1) §5–7；仅采用pOfan pipe-local实现及资源/故障/混合升级边界，不重计旧DR/O(1)原理；P4资源与htsim非完整训练实测。
- Daily `2026-10-08`：`SF-TRAMFL-CCNC2024` 当前扩展 [2610.07859v1](https://arxiv.org/html/2610.07859v1) §III–V；不重计2024环行载体，采用batch分配/route/quantized momentum条件。3/5/10节点CNN、label-balanced目标、不同accuracy estimand与bytes/update非wall-clock、momentum sweep15seed、隐私/churn未证保留；不采用排版含糊的clip公式为精确实现。

- `SF-2026-ARXIV-2601-11435` — Daily `2026-01-20`增量；[DNSGD-PD exact-v1](https://arxiv.org/html/2601.11435v1) §3/4/5/7、Algorithm1/Theorem1/Figures2–3。2+2+2=6，固定有向网络 heavy-tail 归一化 tracker/Pull-Diag/multi-gossip 分支 gap 深入；不把 gradient tracking 当 momentum，p-moment/拓扑/随机iterate与sample/communication费用分开，不授wall-clock、异步/动态网络或任意Adam保证。root实际必要原证/actual owner PRE通过授窄锁；作者已实际顺读新正文、完整上下邻接及本注，root 实际顺读 79–98 与本注 1822，POST 通过，窄锁释放。未核artifact/复现，非日级验收。

- `SF-2026-ARXIV-2602-22756` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22756v1) §II–VI/blocks31–40、47–57、87–109、152–172、207–245、278–328，2+2+2=6。aggregate-preserving balancing与hierarchical matching、Poisson/capacity/finiteexpected-frame及模拟人口保留，不授生产或所有completion严格下降；未遍历proof/artifact。fresh非原packet作者必要原证/actual owner复核与窄写，作者实际正文/邻接/自身末注已读，root 非写入者已实际核正文、完整邻接与自身末注，POST通过；未复现。
- `SF-2026-ARXIV-2602-23111` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23111v1) §3.2–6/blocks47–49、77–88、99–129，2+2+2=6。principal＋fresh complement重建与lazy basis分责，fixedbatch慢侧与扩batch收益分账；不采用lazy/nonlinear逐步无偏、所有压缩器最优或20×/21×文字。fresh非原packet作者必要原证/actual owner复核与窄写，作者实际邻接已读，root 非写入者已实际核正文、完整邻接与自身末注，POST通过；未核实现/复现。

- `SF-2026-ARXIV-2602-21897`：[v1 §3–5 / event-counter 和 granularity 对照](https://arxiv.org/html/2602.21897v1)。task return≠多 native async 完成；CPU executor 统一≠kernel launch 消失。非原 packet 作者必要原证/actual owner PRE 后窄写；root已实际顺读正文、完整邻接与自身末注，POST通过，未复现。

- `SF-2026-ARXIV-2602-22445` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22445v1) §3–5/fail-stop、up-correction和AllReduce候选条件；幸存/失败贡献人口、可靠网络与monitor未计成本。2+1+3=6，具体owner差额深入，限制与原分支回退近正文。root实际必要原源/owner PRE通过并授窄lease；作者正文/完整邻接/自身末注已顺读，root非作者已实际独读正文/完整邻接/自身末注POST通过，窄lease释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-18181` — Daily `2026-02-24`；[exact-v1](https://arxiv.org/html/2602.18181v1) §3.3–3.5、§4.1及延迟/rank反侧。2+2+2=6，seed+scalar更新共识与低秩坐标聚合差额深入；可靠送达/RNG/去重前提、延迟参数分歧、日志恢复、payload≠全网费用与500/5000步不等预算近正文。root必要源/actualowner PRE通过并授窄锁；作者实际正文/完整邻接及自身末注顺读、限定diff-check通过，root非作者实际正文/完整邻接及自身末注POST通过，锁释放。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-10615` — Daily `2026-02-13`；[SF-2026-ARXIV-2602-10615 exact-v1](https://arxiv.org/html/2602.10615v1) §3–6/§7；partition-local timestamp/sharedbuffer/interrupt恢复与FCG非完整state、真实trace3.02%反侧。2+2+2=6，具体owner差额深入；root必要原源与actual owner PRE通过授窄锁；实际正文/邻接已由root非作者POST通过，未授日级。未运行代码/复现。

- `SF-2026-ARXIV-2602-08923` — Daily 2026-02-11；[DynamiQ exact-v1](https://arxiv.org/html/2602.08923v1) §3.1–3.4/§4/§5.1–5.3/§6.1–6.2与AppB相关反侧。采用multi-hop partial-sum解码/累加/重编码及metadata+HBM+codec+质量整体验收；有限4worker Ring/Butterfly与64worker simulation分开，MX4/6 compute-free traffic下界不当实际低比特算子benchmark，heuristic O(n³)/O(n²)不授扩容保证。2+2+3=7，root必要证据与现owner差额写前通过；root已实际POST正文单段、codec邻接与末注通过，未运行artifact或复现。

- `SF-2026-ARXIV-2601-03044`，Experimental：[exact-v1](https://arxiv.org/html/2601.03044v1) IV-B/IV-C/IV-D、V-A/V-B及VI；Daily 2026-01-08，2+2+2=6，具体长期接口缺口深入。只采用 physical episode upload/apply boundary 与 autonomous/intervention/offline provenance、policy-side/human 成本分账；10 actors/8H100、其他配置4H100、180min、grocery约70%评估物体重叠，不外推严格同θ on-policy、fleet线性扩展或无人安全。root必要原源与实际owner写前复核通过；root非作者实际正文、相邻衔接与末注写后复核通过，未复现实验。

- `SF-2026-ARXIV-2601-01209`：[OrchestrRL exact-v1](https://arxiv.org/html/2601.01209v1) §4.1–4.2、5.1–5.3、6.1–6.3及§7 RLSim。采用请求波前的 compute/migration 分责和 phase intent→slack/port/bandwidth gate→circuit commit/old-plan fallback；load index 是 ranking、不是 completion-time oracle。实体 H800 compute 与模拟 RFabric 分账，不采用通用速度/成本数字。2+2+2=6、实际缺口深入；root 非作者必要源与 owner 提案复核通过，root 非作者实际正文、邻接与末注写后复核通过；未复现实验。

- `SF-2026-ARXIV-2601-00583` — Daily 2026-01-06；[HFedMoE exact-v1](https://arxiv.org/html/2601.00583v1) III-D.2/III-E.1–2、IV/V-C。仅采用 forward routing、backward budget mask 与 usage-based upload 的三账分责；参与身份、缺失与零更新区别属于明确工程要求，不伪称作者已实现完整协议。Eq17/20/21 的 score/weight/归一说明争议保留，不照抄归一化平均、IB 最优或通用 variance/性能保证。root 非作者必要原源→owner 写前及实际正文/相邻衔接写后复核通过；未运行 artifact 或复现实验。

- `SF-2026-META-MTIA-20260311` — Daily 2026-03-12，2+2+3=7；[正式roadmap公告](https://about.fb.com/news/2026/03/expanding-metas-custom-silicon-to-power-our-ai-workloads/)的实际HTML `article:published_time/datePublished=2026-03-11T14:00:50+00:00`，对应BJT22:00:50；[技术说明](https://ai.meta.com/blog/meta-mtia-scale-ai-chips-for-billions/) §MTIA300/Communication and transport/Runtime and firmware。只采用endpoint卸载与compute/collective共同capture的当前公开架构分支；继承组件不当首次创新，技术正文自身day-only不拼首公开时刻。group/order/completion、支持矩阵/数值/恢复与fallback为本书责任推断，非源已审计保证；300/400/450/500状态与低精度峰值边界保留，无matched性能或生产GenAI保证。root实际source/准入与owner差额及两段正文/前后交接非作者POST通过；未复现。

- `SF-2026-ARXIV-2603-03731`：[exact-v1](https://arxiv.org/html/2603.03731v1) §3.2–3.4、§4；Daily 2026-03-06。只采用 cache/offload 原生图操作与联合资源计划，性能配置不完整，不采用宣传幅度。作者源/owner/邻接与实际写后检查完成；root 必要源、实际正文及邻接独立写后复核通过，未核公开实现运行。

- `SF-2026-ARXIV-2603-02731`：[exact-v1](https://arxiv.org/html/2603.02731v1) §3.1–3.4/Alg1、§4.1–4.4/Tables1–2，采用 storage/compute 精度分离、forward/backward codec 不对称及 memory–recompute 边界。作者为 32 节点/256 张 Hopper 80GB、NVSwitch/InfiniBand、671B/236B MLA-MoE；精确 GPU SKU、带宽、性能测试 batch/sequence、重复计时与 SLO 未完整披露。671B 的 12.5% 是最佳可行重计算配置比较，同 scope FP8/MXFP4 为 1157/1156 TGS；236B 同 scope 有反收益。16B/160B-token loss 对照不证明 671B 全程收敛。mar01_v3 必要正文审阅、root 窄采用及非作者实际写后复核已通过，不称本地复现或生产保证。

- Daily2026-04-30：`SF-2026-ARXIV-2604-26294` [TSP官方PDF-v1](https://arxiv.org/pdf/2604.26294v1) §III/§VI，单D轴weight/sequence联合分片与Attention/MLP不同通信路线；千卡forward和16GPU局部fwd+bwd不混作全训练。`SF-2026-ARXIV-2604-26604` [WhoTrains v1](https://arxiv.org/html/2604.26604v1)两阶段factorization/IPW条件及non-enrolled aggregate calibration；未enroll与round arrival分账，有限统计不足完全去偏。apr29_close必要source→actual-owner窄采用均通过；未复现实验，root已实际读取正文及前后衔接，非作者写后通过。
- `SF-2026-ARXIV-2604-16090` — [AW-PSP exact-v1](https://arxiv.org/html/2604.16090v1)，§2、§3.2–3.3/Eq12–15、§4.2/Tables1–5：仅吸收共同故障 × 非 IID 数据支持使单轮类别缺席、边际重加权不能重建未见梯度的条件性边界；这是对 Ch36 原到达频率段的设计推论，不是论文的普遍定理。10 实际 worker 与单机 100–3000 逻辑客户端模拟、ResNet/CIFAR-10、covered-label accuracy、client-participation Gini 分账；Table5 c0→c40 本法准确率 33.75→29.78，不签所有噪声级更稳健。Eq15 的相关惩罚未给所有合法概率条件；未复现实验或验证私有标签可见性。root 已完成必要原文→实际 owner 窄采用，非作者写后复核 PASS（`papers/2026/04/_sources/daily-20260420/V3_APR01_AWPSP_CH36_WRITE_AFTER_INDEPENDENT.md`）；04/20 日级 Gate 未通过。

- `SF-2026-ARXIV-2604-21428` — [Decoupled DiLoCo v1](https://arxiv.org/html/2604.21428v1)，§3.2/Alg1–2、§3.3、§5.4–5.5/Table5：minimum quorum与有界grace分开可用性和到场贡献；tokens×tokens/steps非普通token平均，百万chip是故障模拟。7分必要深入，source→actual-owner及实际正文/相邻衔接写后非作者root通过；未复现实验，不采用无损一致性或生产SLO。

- `SF-2026-ARXIV-2604-19241`：[UniEP exact-v1 PDF](https://arxiv.org/pdf/2604.19241v1) §3.1–3.2/Alg1、§4.1、§5.1–5.4、§6.1/6.3/6.7–6.8及Tables3/6/7；当前HTML页头为July29，不作为本次精确版本依据。apr20_resume已完成必要原文→实际owner独立采用审查，root非作者实际正文及相邻衔接写后复核通过。两种Hopper环境精确SKU未披露；12形状的forward/backward bitwise比较不证明全训练轨迹；放宽一致性MoE10=.97/MoE11=.98，serial基线host同步与kernel亦改变，调优29.7–149.9ms有摊销前提。未复现实验或核实生产故障/SLO。

- `SF-2026-ARXIV-2604-18909`（Experimental）：[ChipLight exact-v1](https://arxiv.org/html/2604.18909v1) III-A/B、IV-A/B、V-A–C。采用 CP/EP 互斥 phase 对同 rail/port 光链路的条件复用，不改 collective/rank 语义或 checkpoint 恢复合同。ASTRA/H100/HBM3/CPO 估算与 Qwen3-235B-A22B 模拟不是实机训练收益，切换/重叠/故障边界保留；未复现实验。root 已完成必要源→实际 owner 窄采用独立复核；root已顺读实际正文及相邻衔接，非作者写后通过。

- `SF-2026-ARXIV-2604-16880`：[exact-v1](https://arxiv.org/html/2604.16880v1)，Daily 2026-04-21；§3.2–3.4/§4.3–4.7/§5。采用 switch-progress proxy→额外 ECN→端侧控制，非 in-network reduction 或完成真值；ASTRA-sim、双流原型与领先流反例分账。apr02 必要 source→当前 owner 独立通过；实际正文及相邻衔接写后非作者复核通过（root），未复现实验。

- `SF-2026-ARXIV-2604-09970`，Experimental：[exact-v1](https://arxiv.org/html/2604.09970v1) §3.1 Algorithm1/Assumptions1–3、§3.2及§4。仅采用 node-local adaptive history 与 compressed model reconstruction/gossip 分责；保留连通/有界梯度、compressor与adaptive参数条件，不推全局Adam等价或生产加速。apr02必要来源→实际owner及真实正文/相邻衔接写后复核通过，未复现实验。

- `SF-2025-ARXIV-2511-14501` — Cicero，Daily2025-11-20补Nov19BJT；[EF21 Momentum exact-v1](https://arxiv.org/html/2511.14501v1) writer§132事前2+2+2=6、§133–134/138实际S4–8/Algo1/G1–3/G5与B开头/B1.5–6具名域，same sole R209必要独核通过。仅normalized global/local反馈时钟+不同momentum oracle/无已知常数schedule与实际调参费gap深入。保Ass8global方差/α及各smooth假设、γ加权randomiterate非xT保证、γ0与L/σ/α常数、证明积分漏首项/下标及RHM叙述差异不采全有限T或recipe。ResNet18/CIFAR10/10client/TopK10%/90epoch单GPU模拟、grid/constant.1-v理论schedule、HM较高test但更久、MVR1.279-v1.32与全费保；precision/batch/CI/实网开销ND，未核全部四proof/图像素/代码或复现，完整PRE/SAVE/fullselfread/solePOST只后到真实层，不预签。

- `SF-2026-ARXIV-2604-14690`（Experimental）：[exact-v1](https://arxiv.org/html/2604.14690v1) §III-A–D/Eq1–9/§IV-A；采用 useful/received/forwarded/capacity-time 分账和并发联合窗口，不采用三因子独立因果、统一拓扑排名或质量等价。必要 source→owner 已通过，root实际重开必要原文、正文及相邻交接，写后独立通过，未复现实验。
- `SF-2026-ARXIV-2604-14561`（Experimental）：[CoCoDiff exact-v1](https://arxiv.org/html/2604.14561v1) §III-B–E/§IV-A–F/TableII；采用本步 readiness 重排与推理期跨步近似的两层合同，额外 cache/OOM、Ring 瓶颈与质量退步就近保留，不采用泛化无损/训练等价。必要 source→owner 已通过，root实际重开必要原文、正文及相邻交接，写后独立通过，未复现实验。

- `SF-2026-VERL-0-9-1-WEIGHT-REFIT`：[v0.9.1](https://github.com/verl-project/verl/releases/tag/v0.9.1) / commit `1876b06d0a3e4e71e06230be10af14492ca8a75b`，必要 [#7873](https://github.com/verl-project/verl/pull/7873) 与 pinned `bucketed_weight_transfer.py` 的 receiver cleanup。PR于09/15先公开，本窗09/20是正式发布事件，不称首次算法贡献。作者对照限单节点Qwen3-0.6B、VeOmni/FSDP2、vLLM TP2、GSM8K GRPO及2048MiB bucket；GPU型号、precision、长度、并发、SLO未披露。只采用ACK与映射释放次序，不采用普遍速度结论；未复现。
- `SF-2026-NCCL4PY-0-6-0`：[release](https://github.com/NVIDIA/nccl/releases/tag/nccl4py-v0.6.0) / commit `893470119efc83fb6ecd4f9240efcf60c0aef6a3`，pinned `barrier.py` 模块说明与 `communicator.py` 的 `launch_completion_event`。CuTe API仍experimental，需NCCL2.32.3的host/device artifact配对；binding不自动检查。launch-event须timing-disabled、非interprocess/interop、全rank有或无、group每communicator至多一个，并活到全部wait/graph执行结束；CUDA<12.3为pre-launch语义。未运行GPU/JIT或故障注入，不作任意completion或生产安全保证。

- `SF-2026-ARXIV-2604-13847`（Experimental）：[SparseBalance exact-v1](https://arxiv.org/html/2604.13847v1) §IV–V/TablesI–IV。SAB 重排与 DST 改 Attention budget 分开，recent-budget EMA/CPU lookup/bin-pack；C_i(k)非任务质量，Eq6可行集空及Eq7 max缺fallback不采用总可达保证。TableI SAB1.21<LBB1.23，组合1.35>1.28仅所测；平均QA39.46/39.28不能掩 summarization25.63<26.14/code66.54<67.41与激进预算回归。Qwen0.5B/3B/full/LoRA/ChatQA2，4node×8H200及作者H20环境，容量疑点不采用；精度/SLO未披露。3+2+2=7深入；root必要来源/实际owner独立通过，实际写后待非作者核，未复现。

- 2026-04-13 `SF-2026-ARXIV-2604-09107`：[exact-v1](https://arxiv.org/html/2604.09107v1) §3、§4.3–4.6、§5.1–5.4；Status: Experimental。采用 reference-only weights、unpublish/drain、last-copy retention、group事务view与复制前缀，不把ROS soft state当持久Checkpoint。§4.5最后non-spot副本丢失明确可暂不可用；参考服务器重建等下一次publish。评价绑定Hopper、400Gbps RDMA/200Gbps跨站VPC、veRL的NCCL/UCX全局阶段基线；1T由260B层权重重复构造，loss/accuracy详细数据被作者省略。作者部署声明不是本地生产验证，未复现实验；本次实际写后本次写后独立复核通过（root）。

- `SF-2026-ARXIV-2604-00317`（Status: Experimental）：[exact-v1 HTML](https://arxiv.org/html/2604.00317v1) §IV 描述 capacity-normalized path planning、GPU relay/RDMA pipelining、reassembly/hysteresis；§V-C/D 将 skewed All-to-Allv microbenchmark 与两节点八 GPU MoE block 分开，5.2× 与 1.35× 不可混用。≤1 MB 等小消息回退、轻微 skew 和未测训练 backward/生产恢复均是边界。

- UniRL direct vLLM TP rollout 与 native IPC weight sync（Status: Version Fact）：[官方 commit](https://github.com/Tencent-Hunyuan/UniRL/commit/a77575acaaf3ed54386b866747dda2a22d5b6b0c) 支持 canonical tensor export、receiver-native TP load、manifest/receipt 校验和 direct IPC 路径；它没有证明跨节点、任意 TP/model layout 或部分失败后可原地回滚，因此正文要求失败实例 poison/rebuild，并保留全量复制 fallback。

- MoonEP public release 26/09（Status: Experimental）：[官方 release commit](https://github.com/MoonshotAI/MoonEP/commit/33327eb9c4a8c95a158c3417d5e15ed2311a5849)与仓库 README 支持在线冗余专家规划、weight prefetch、固定 `S × K` receive、zero-copy permute/unpermute 及 gradient 回归 home owner 的 artifact 语义。作者 H20/EP=8 imbalance sweep 不完整披露 model、precision、multi-node fabric、batch/concurrency 与 SLO，也没有独立复现；只采用机制与边界，不采用普遍性能结论。

- Zero-I/O Fault Recovery（Status: Experimental）：[arXiv:2609.18178v1](https://arxiv.org/html/2609.18178v1) §III-A～III-D 定义 state qualification、distributed recovery 与 FSDP rebind；§IV-A～IV-H 包含两套不能合并的评价：1.216B/4×RTX5880/local-NVMe checkpoint-I/O 测量，以及 Mistral-7B/16×RTX5880/1Gbps、25 updates/10 faults 的 repeated recovery。§VI 不证明 silent corruption、唯一 shard/控制组/站点丢失或未提交 step 可零 I/O 恢复。

- `SF-2026-ARXIV-2602-00277`（Status: Experimental）：exact-v1 的 FT-HSDP 设计支持 CPU recovery control、GPU normal data plane、asynchronous catch-up 与 batch/step consistency，§6 给出作者实验；它不证明 arbitrary optimizer、elastic topology 或 production failure combinations 下的 exactly-once execution。https://arxiv.org/html/2602.00277v1

- `SF-2026-ARXIV-2602-11456`（Status: Experimental）：exact-v1 §5 支持 sparse delta checkpoint、streaming transfer、heterogeneity-aware scheduling 与 lease fault tolerance，§7.2 是作者 end-to-end evaluation；§6 不证明 geo-distributed gradient aggregation、所有 delta density 或网络故障下的收益。https://arxiv.org/html/2602.11456v1

- `SF-2026-ARXIV-2602-18007`（Status: Experimental）：exact-v1 §2.1～§2.2 支持 CPU-forwarding baseline、device-direct data path 与 adaptor 分层，§3.1～§3.4 只覆盖两节点 AMD/NVIDIA、所列模型及 correctness/stability/performance；§4.1 明确 heterogeneity 仍限于 Pipeline Parallel。https://arxiv.org/html/2602.18007v1

- `SF-2026-ARXIV-2602-20656`（Status: Experimental）：exact-v1 §3.1～§3.4 支持 contention modeling、cost-benefit priority 与 overlap resource search，§4 是作者环境 evaluation；它不证明 profile 在不同 kernel、拓扑、parallel plan 或 workload revision 间可直接复用。https://arxiv.org/html/2602.20656v1

- `SF-2026-ARXIV-2602-22718`（Status: Experimental）：exact-v1 的 §4.1～4.5 定义 serverless RLHF、deduplicated Prefill、prompt assignment、cost-aware scaling 与 locality-aware placement，§5 实现，§6.1～6.7 给出作者环境的性能、消融、扩展性与 latency；§2.2 是旧方案限制而非新方案完备性证明，§8 不证明训练收敛、任意云成本或生产故障恢复。https://arxiv.org/html/2602.22718v1

- `SF-2026-ARXIV-2604-22228`（Status: Experimental）：exact-v1 支持在作者四 GPU NVLink/PCIe OMB 环境中以 UCX 多路径和 CUDA Graph replay 降低部分传输开销；dynamic control flow、graph memory 与跨拓扑外推仍未闭合。https://arxiv.org/abs/2604.22228v1

- `SF-2026-ARXIV-2604-23932`（Status: Experimental）：exact-v1 支持 MatchRDMA 的 pseudo-ACK、segmented control 与 destination rate budget 机制及 ns-3/AICB 仿真；不证明生产收敛、故障恢复或异构 NIC/OTN 行为。https://arxiv.org/abs/2604.23932v1

- psRL（training-time prefix sharing；Status: Experimental）：https://arxiv.org/abs/2608.25683v1
  - 证据边界：支持论文披露的 immutable update view、KV manager 与细粒度调度机制；作者 Agent workload
    结果不证明任意 RL、普通 SFT 或不同互联环境获得同等收益。

- Libra（arXiv:2607.23250v1；Status: Experimental）：https://arxiv.org/html/2607.23250v1
  - 证据边界：支持 Qwen3-30B-A3B、256K/1M、mbs=1 与 NVIDIA NVLink/RoCE 条件下的 bounded pool 分支；无公开 artifact、无 bitwise-equivalence 结论，外部 baselines 为 emulated/reimplemented，PP-bubble evidence 也只是间接证据。

- SLAI T-Rex: Full-Parameter Post-training of the DeepSeek-V4 Family on Ascend SuperPOD（arXiv:2607.20145v1；Status: Experimental）：https://arxiv.org/html/2607.20145v1
  - 证据边界：支持论文披露的 Ascend post-training pipeline 与作者实验；不证明该 recipe 对其他模型、硬件或领域最优，不证明 MFU 增益来自单一优化，也不证明更多 SFT 数据单调改善质量。

本轮结构 Review 在既有分布式训练决策框架上补齐通信基础：从 IPC/MPI 到 accelerator communication 的抽象变化、五层边界、collective semantics、Alpha-Beta cost model、Ring/Tree/recursive-doubling/hierarchical algorithm，以及 MPI、NCCL、UCX、UCC、NIXL 的责任划分。新增内容将训练 collective 与推理 state transfer 建立为“共享原则但语义不同”的横向演化线；后续章节只展开各自消费的通信模式，不重复本章总览。

Primary-source 校验入口：

- Rajeev Thakur, Rolf Rabenseifner, William Gropp, [Optimization of Collective Communication Operations in MPICH](https://web.cels.anl.gov/~thakur/papers/ijhpca-coll.pdf)（2005，作者稿 §3、§4.5、§5.3）：成本模型、全向量递归倍增及轮数与带宽的取舍。§5.3 以成对交换做 ReduceScatter、以环做 AllGather；正文两段都沿固定邻居传输的四卡例与省略本地归约成本后的交点是本书推导。
- Peter Goyal et al., "Accurate, Large Minibatch SGD: Training ImageNet in 1 Hour", 2017: https://arxiv.org/abs/1706.02677
- Mohammad Shoeybi et al., "Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism", 2019: https://arxiv.org/abs/1909.08053
- Samyam Rajbhandari et al., "ZeRO: Memory Optimizations Toward Training Trillion Parameter Models", 2019: https://arxiv.org/abs/1910.02054
- Deepak Narayanan et al., "Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM", 2021: https://arxiv.org/abs/2104.04473
- MPI Forum, MPI 4.1 Standard: https://www.mpi-forum.org/docs/mpi-4.1/mpi41-report.pdf
- NVIDIA, NCCL Documentation: https://docs.nvidia.com/deeplearning/nccl/
- NVIDIA, “Advancing Performance with NVIDIA SHARP In-Network Computing”:
  https://developer.nvidia.com/blog/advancing-performance-with-nvidia-sharp-in-network-computing/
- NVIDIA, “Using NVIDIA SHARP with NVIDIA NCCL”:
  https://docs.nvidia.com/networking/display/sharpv3110/Using%2BNVIDIA%2BSHARP%2Bwith%2BNVIDIA%2BNCCL
- NVIDIA, SHARP hardware capabilities and resource limits:
  https://docs.nvidia.com/networking/display/sharpv352lts/setting%2Bup%2Bnvidia%2Bsharp%2Benvironment
- NVIDIA, NCCL algorithm configuration and versioned algorithm set:
  https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2303/user-guide/docs/env.html
- NVIDIA NCCL source, CollNet chain/direct topology construction:
  https://github.com/NVIDIA/nccl/blob/master/src/graph/connect.cc
- OpenUCX, UCX API Documentation: https://openucx.github.io/ucx/api/latest/html/
- OpenUCX, UCC: https://openucx.github.io/ucc/
- PyTorch, Distributed Communication Package: https://docs.pytorch.org/docs/stable/distributed.html
- NVIDIA Dynamo, NIXL Documentation: https://github.com/ai-dynamo/nixl/blob/main/docs/nixl.md
- PyTorch 2.9 release（Symmetric Memory status and boundary）:
  https://github.com/pytorch/pytorch/releases/tag/v2.9.0
- Least-Loaded Expert Parallelism（dynamic token/weight spill；作者实验边界）:
  https://arxiv.org/abs/2601.17111
- Revisiting Parameter Server / ODC（decentralized on-demand communication；作者实验边界）:
  https://arxiv.org/abs/2601.19362
- Step 3.5 Flash Technical Report（owner-oriented reduce-scatter；作者系统证据）:
  https://arxiv.org/abs/2602.10604
- Training Variable Long Sequences with Data-Centric Parallel（batch-driven plan selection；
  Status: Experimental）: https://arxiv.org/abs/2608.07524
- Untied Ulysses / UPipe（head-wise Context Parallel pipeline；Status: Experimental；精确v1 §3.3：
  stage 临时 buffer 复用与预分配 final output 分责，按 head 填入而非事后 concat，`U` 须被 `C` 整除）:
  https://arxiv.org/html/2602.21196v1
- PyTorch 2.11（functional、differentiable 与 compiler-visible collectives；Versioned Evidence）:
  https://github.com/pytorch/pytorch/releases/tag/v2.11.0
- Rollplex（synchronous VLM RL cross-phase scheduling；Status: Experimental；32×H800 evidence）:
  https://arxiv.org/abs/2608.14498
- SCAPE（optimizer-aware sparse support；Status: Experimental）: https://arxiv.org/abs/2607.01678
- LongStraw（fixed-budget multi-million-token RL state lifetime；Status: Experimental）:
  https://arxiv.org/abs/2607.14952

### 2026-06-26 source-specific Review notes

- `SF-2026-ARXIV-2606-27153` — DMuon: Efficient Distributed Muon Training with Near-Adam Overhead; primary=`arXiv:2606.27153v1`; Method=`arXiv:2606.27153v1 — §DMuon: Efficient Distributed Muon Training with Near-Adam Overhead; §2.2 Sharded Training Abstractions; §3 System Design`; Evaluation=`arXiv:2606.27153v1 — §5 Evaluation; §Setup.`; counterevidence/non-proof locator=`arXiv:2606.27153v1 — §5.3 Limitations; §7 Conclusion`; claim boundary=证据覆盖论文的 embodied foundation model 与 LLM workloads；step-time 加速和 near-AdamW latency 不证明任意 topology、matrix shape、数值误差或长程收敛与集中式更新等价。; fallback=layout/collective 分歧时恢复一致 checkpoint 并退回已验证优化器。

### Daily integration evidence trace

- `2026-05-05 / SF-2026-ARXIV-2605-01989` — exact-v1 `arXiv:2605.01989v1`；正文吸收 phase-aware bounded-loss transport 的责任划分，经验 tolerance 不作为通用阈值。

- `SF-2026-ARXIV-2605-08962` — Daily `2026-04-27`补充；[官网Apr26题摘事件](https://seed.bytedance.com/en/public_papers/megascale-omni-a-hyper-scale-workload-resilient-system-for-multimodal-llm-training-in-production)与当前[May exact-v1](https://arxiv.org/html/2605.08962v1)分账。2+2+2=6，原泛packing段后补anchor位置/样本流分离、encoder均衡与hybrid packing条件下的uniform/on-demand插入、分组重排成本；必要源§4.2～5.1/7.3～7.4、actual owner差额与逐字PRE已获root非作者核验及窄lease。原先布局继续共存；不反填April全文/实现/性能可得性，不授deadlock自由、训练质量或production保证，未运行artifact/复现。作者实际正文/完整邻接及本注已顺读；root非写入者实际顺读1755～1783正文/完整邻接、旧marker及2050～2063本人注，回对逐字PRE和必要原证，POST通过，窄lease释放。

#### Source-specific exact-v1 Review notes

- SF-2026-ARXIV-2606-27797 — primary arXiv:2606.27797v1; exact-v1 URL=https://arxiv.org/html/2606.27797v1; Method=https://arxiv.org/html/2606.27797v1 — §Optimizing Teacher-Student Partitioning for Scalable Knowledge Distillation on HPC Systems; 2 Background: LLM Training and Parallelism; 2.1 LLM Training; Evaluation=https://arxiv.org/html/2606.27797v1 — §3 Testing Setup; 4 GKD Analysis and Improvements; 4.1 Experimental Results; Non-proof=https://arxiv.org/html/2606.27797v1 — §6 Conclusions。

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22768` — primary `arXiv:2606.22768v1`; 训练设置与算法=`arXiv:2606.22768v1 — §5.1 Training experiments; §Appendix A Factored Gossip DiLoCo: Detailed Algorithm`; 理论界=`arXiv:2606.22768v1 — §Appendix E Consensus Error Result and Proof`; non-proof=`arXiv:2606.22768v1 — §7 Conclusion and Future Work; §Appendix C Further Discussion`; §4.1 式 20–26 和附录 A 说明两次混合的对象与等待顺序。§5.1 表 1 是验证困惑度对照，§5.2 是固定链路带宽和故障情景模拟；附录 E 只讨论简化假设下的分歧，不是实测利用率或故障恢复保证。未复现实验。
- `SF-2026-ARXIV-2606-22932` — primary `arXiv:2606.22932v1`; Method=`arXiv:2606.22932v1 — §FORGE: Fused On-Register Gradient Elimination for Memory-Efficient LLM Training; §Our approach.; §2 Method`; 测量口径=`arXiv:2606.22932v1 — §Appendix E Measurement protocol and variance`; non-proof=`arXiv:2606.22932v1 — §5 Conclusion; §Scope of the optimizer sweep.`; §2、§4、附录 A 命题 2 区分局部完整梯度与待归约的贡献。图 10 是微批容量对照，附录 D 表 5 保留 TP=8 的反例；附录 E 的单卡 H200 测量条件不能替代多卡配置。摘要称优化步骤内存减半以上、小批约 1.5 倍速度，均限原比较口径，不是 TP 提速承诺。未复现实验。
- `SF-2026-ARXIV-2606-23017` — primary `arXiv:2606.23017v1`; 架构与假设=`arXiv:2606.23017v1 — §Nautilus: A Verifiable Hierarchical Federated Learning Framework for Vehicular-Edge-Cloud Systems; §3.1 System Architecture and Role Definition; §3.2 Threat Model and Design Objectives`; Evaluation=`arXiv:2606.23017v1 — §5 Experiments and Analysis; §5.1.2 Evaluation Metrics; §5.3 Experimental Results and Analysis`; non-proof=`arXiv:2606.23017v1 — §2.2 Trust Crisis: Failure of the Semi-Honest Assumption; §6 Conclusion`; §4.2–4.3 说明异构下发、调度承诺和抽查范围，§5 表 1–3 分别是终值、达到 75% 的成本和单轮时间分解。表 2 与随文比例不符，正文按列值复算；不推断真实车网、训练全过程正确或形式安全。未复现实验。

#### Source-specific Review notes

- SF-2026-ARXIV-2606-24143: `arXiv:2606.24143v1`; exact-v1 URL=`https://arxiv.org/html/2606.24143v1`; Method=`https://arxiv.org/html/2606.24143v1 — §4 Forward- and Reverse-KL OPD Under Staleness; 7 AsyncOPD`; Evaluation=`https://arxiv.org/html/2606.24143v1 — §7 AsyncOPD Experimental Results; G Scheduler Details`; Non-proof=`实验限单节点 8 GPU、sparse/MC estimator；dense full-vocabulary KL、跨节点扩展与更长 staleness 未验证，cache/queue 压力过大时应回退 bounded-staleness 或同步 OPD。`; Artifact=`https://github.com/furiosa-ai/async-opd`
- SF-2026-ARXIV-2606-24722: `arXiv:2606.24722v1`; exact-v1 URL=`https://arxiv.org/html/2606.24722v1`; Method=`https://arxiv.org/html/2606.24722v1 — §2 Protocol; Block-Local Diffusion Objective; Decentralized Execution`; Evaluation=`https://arxiv.org/html/2606.24722v1 — §3 Real-Text Experiments; 4 Decentralization and Asynchrony`; Non-proof=`real-text small model、virtual edge worker 与 WAN smoke test 不证明大模型质量、Byzantine worker、激励或大规模收敛；acceptance 失败时回退同步/集中训练。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-25759**：Primary `arXiv:2606.25759v1`；Method `https://arxiv.org/html/2606.25759v1 — §3 System Overview; 4 Operating-Profile Calibration; 5 Runtime Binding and Bucket Routing`；Evaluation `https://arxiv.org/html/2606.25759v1 — §7 Closed-Loop Cluster Evaluation; 7.1 Evaluation Setup and Scope`；未证明边界 `https://arxiv.org/html/2606.25759v1 — §9 Limitations and Future Work; A.4 Evaluation Environment and Measurement Boundary`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-FEDQUEUE-CROSS-FACILITY-QUEUE-AWARE-TRAINING:start -->
- `SF-FEDQUEUE-CROSS-FACILITY-QUEUE-AWARE-TRAINING` — Daily `2026-05-05`；primary `arXiv:2605.02125v1`；Books review `books-review:SF-FEDQUEUE-CROSS-FACILITY-QUEUE-AWARE-TRAINING`。

  **已吸收的语义增量：** 跨设施训练的 wall-clock state 必须包含 batch-scheduler queue 与 allocation availability；local-work proposal 只能在 round、cutoff 与 staleness gate 内影响执行，不能越权改变聚合语义。
<!-- daily-books-trace:SF-FEDQUEUE-CROSS-FACILITY-QUEUE-AWARE-TRAINING:end -->

<!-- daily-books-trace:SF-ECHELON-AGGREGATE-ONLY-ADAPTATION:start -->
- `SF-ECHELON-AGGREGATE-ONLY-ADAPTATION` — Daily `2026-06-03`；primary `arXiv:2606.02958v1`；Books review `books-review:SF-ECHELON-AGGREGATE-ONLY-ADAPTATION`。

  **已吸收的语义增量：** 新增 administrative boundary 作为不可跨越的数据/状态 owner，并把 typed aggregate 与 audit log 变成训练协议。
<!-- daily-books-trace:SF-ECHELON-AGGREGATE-ONLY-ADAPTATION:end -->

<!-- daily-books-trace:SF-OPTCC-ASYMMETRIC-ALLREDUCE:start -->
- `SF-OPTCC-ASYMMETRIC-ALLREDUCE` — Daily `2026-06-02`；primary `arXiv:2606.01680v1`；正文锚点“退化链路仍在线时，Collective 需要 Bandwidth-state Schedule”。

  **已吸收的语义增量：** 增加退化链路仍在线时的 bandwidth-state schedule 与下界。
<!-- daily-books-trace:SF-OPTCC-ASYMMETRIC-ALLREDUCE:end -->

<!-- daily-books-trace:SF-DECA-DECENTRALIZED-FPFT:start -->
- `SF-DECA-DECENTRALIZED-FPFT` — Daily `2026-06-03`；primary `arXiv:2606.03209v1`；正文锚点“去中心化全参数微调必须显式切分 Optimizer Ownership”。

  正文吸收 block-level parameter/optimizer owner、round/base identity、non-IID 与拓扑 failure，并保留 centralized/PEFT fallback；证据不外推未披露规模、网络或 optimizer。
<!-- daily-books-trace:SF-DECA-DECENTRALIZED-FPFT:end -->

<!-- daily-books-trace:SF-LIBRA-AGENTIC-RL:start -->
- `SF-LIBRA-AGENTIC-RL` — Daily `2026-06-03`；primary `arXiv:2606.03077v1`；Books Decision=`No Change — Existing Coverage`；命题锚点“RL Phase 资源可以成为弹性函数，但训练语义不能随实例伸缩”“Agent RL 从 Trainer 中心演进为版本化 Dataflow”。

  当前正文已覆盖 rollout/learner owner、异构资源池、tool wait、long-tail trajectory placement、policy identity 与固定池 fallback；论文的 C-MLFQ 是该合同的受限实现。
<!-- daily-books-trace:SF-LIBRA-AGENTIC-RL:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-05951:start -->
- `SF-2026-ARXIV-2606-05951` — Daily `2026-06-05`；primary `arXiv:2606.05951v1`；Books review `books-review:SF-2026-ARXIV-2606-05951`。

  **已吸收的语义增量：** Symmetric memory and device-initiated one-sided communication change ownership and initiation of sparse AI communication, a runtime mechanism rather than an application benchmark.
<!-- daily-books-trace:SF-2026-ARXIV-2606-05951:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-07019:start -->
- `SF-2026-ARXIV-2606-07019` — Daily `2026-06-08`；primary `arXiv:2606.07019v1`；Books review `books-review:SF-2026-ARXIV-2606-07019`。

  **已吸收的语义增量：** Exact-v1 adds a source-specific mechanism and evaluation boundary not fully represented by the current owner proposition. The delta remains bounded by exact-v1 and does not transfer commit authority to an adjacent owner.
<!-- daily-books-trace:SF-2026-ARXIV-2606-07019:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-08476:start -->
- `SF-2026-ARXIV-2606-08476` — Daily `2026-06-08`；primary `arXiv:2606.08476v1`；Books review `books-review:SF-2026-ARXIV-2606-08476`。

  **已吸收的语义增量：** FlashCP 将 context-parallel 的负载均衡、attention kernel 与 KV 通信共同建模，避免静态 sequence sharding 把三类瓶颈分开优化。
<!-- daily-books-trace:SF-2026-ARXIV-2606-08476:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15045:start -->
- `SF-2026-ARXIV-2606-15045` — Daily `2026-06-14`；primary `arXiv:2606.15045v1`；Books review `books-review:SF-2026-ARXIV-2606-15045`。

  **已吸收的语义增量：** 把低比特梯度聚合下沉到 CXL memory controller，并以 workload/layer/phase admission 保留 FP32 recovery path。
<!-- daily-books-trace:SF-2026-ARXIV-2606-15045:end -->


<!-- daily-books-trace:SF-2026-ARXIV-2606-16384:start -->
- `SF-2026-ARXIV-2606-16384` — Daily `2026-06-16`；primary `arXiv:2606.16384v1`；Books review `books-review:SF-2026-ARXIV-2606-16384`。

  **已吸收的语义增量：** 低带宽 context parallel 可用动态 mixture-of-subspaces 压缩 activation communication，但 subspace version 与重构误差必须随 step 传播
<!-- daily-books-trace:SF-2026-ARXIV-2606-16384:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16907:start -->
- `SF-2026-ARXIV-2606-16907` — Daily `2026-06-16`；primary `arXiv:2606.16907v1`；Books review `books-review:SF-2026-ARXIV-2606-16907`。

  **已吸收的语义增量：** 异构 GPU 并行化需要把 compute/communication capability 映射为逻辑同构 stage，并用 runtime remapping 隐藏设备差异而不掩盖 straggler
<!-- daily-books-trace:SF-2026-ARXIV-2606-16907:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-19025:start -->
- `SF-2026-ARXIV-2606-19025` — Daily `2026-06-18`；primary `arXiv:2606.19025v1`；Books review `books-review:SF-2026-ARXIV-2606-19025`。

  **已吸收的语义增量：** 低带宽跨站 MoE 训练不应让每个 site 持有 full replica；FoMoE 分区 expert layers、部分复制 experts，并让 local training 对 non-resident experts 执行 skip-token，再按较低频率同步。
<!-- daily-books-trace:SF-2026-ARXIV-2606-19025:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-19989:start -->
- `SF-2026-ARXIV-2606-19989` — Daily `2026-06-19`；primary `arXiv:2606.19989v1`；Books review `books-review:SF-2026-ARXIV-2606-19989`。

  **已吸收的语义增量：** `Online Dynamic Batching with Formal Guarantees for LLM Training`：post-transform真实长度驱动buffer组batch，另保DP轮次对齐与token-loss权重；形式保证只限有限sampler及约定collective下的终止/覆盖，join与non-join的identity/配额不同，不授一般等待/效率界。吞吐、CPU/Gloo、完整训练质量和unique identity分别验收；本文未作iso-token/matched-update因果隔离。
<!-- daily-books-trace:SF-2026-ARXIV-2606-19989:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20005:start -->
- `SF-2026-ARXIV-2606-20005` — Daily `2026-06-19`；primary `arXiv:2606.20005v1`；Books review `books-review:SF-2026-ARXIV-2606-20005`。

  **已吸收的语义增量：** attention-distribution KL的online双softmax统计与反向重算由 `MODEL-SELF-ATTENTION` Ch14唯一正文解释；本章只保训练集成需要绑定方向、mask、精度、QK/梯度与真实资源范围，不把原语倍率外推训练吞吐。旧Daily/primary身份保留，非分布式collective新机制。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20005:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20128:start -->
- `SF-2026-ARXIV-2606-20128` — Daily `2026-06-19`；primary `arXiv:2606.20128v1`；Books review `books-review:SF-2026-ARXIV-2606-20128`。

  **已吸收的语义增量：** `The Correctness Illusion in LLM-Generated GPU Kernels`：作者control/手造bug上的schema边界fuzz、fp64后round reference和逐op/dtype阈值扩充有限测试，不是实采LLM bug率或所有合法数值路径oracle；仅实际fp16/fp32/contiguous支持，BF16代理不授真BF16。Kernel数值/输入合同与controls已有 `INFER-TENSORRT-LLM` Ch49唯一正文，失败witness/replay与跨GPU verdict保作者有限范围，不签本轮artifact已核或通用正确。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20128:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20381:start -->
- `SF-2026-ARXIV-2606-20381` — Daily `2026-06-19`；primary `arXiv:2606.20381v1`；Books review `books-review:SF-2026-ARXIV-2606-20381`。

  **已吸收的语义增量：** UFP4的旋转后grid几何/三GEMM与dY-SR联合选择由 `TRAIN-PRETRAINING` Ch28唯一正文解释；非局部uniform/残余相干条件下不授全局无偏或必指数衰减，量化微核/训练loss与真实nativecompute/下游质量分账。本章仅保precision/data/collective资源身份交接，不外推显存吞吐或已部署uniform硬件。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20381:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-22180:start -->
- `SF-2026-ARXIV-2606-22180` — Daily `2026-06-21`；primary `arXiv:2606.22180v1`；Books review `books-review:SF-2026-ARXIV-2606-22180`。

  **已吸收的语义增量：** FeLoG 用 embedding-quality feedback 优先 undertrained node；activity-aware sequence compression/选择同步降低 PCIe 与网络通信，round-interleaved pipeline 重叠下一轮 sampling 与当前 training。
<!-- daily-books-trace:SF-2026-ARXIV-2606-22180:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-01678:start -->
- `SF-2026-ARXIV-2607-01678` — Daily `2026-07-03`；primary `arXiv:2607.01678v1`；Books review `books-review:SF-2026-ARXIV-2607-01678`。

  **已吸收的语义增量：** 新增证据边界：Communication reduction can move from quantizing every dense value to transmitting a sparse optimizer-defined support. Reusing a temporally stable first-moment mask one step later exposes synchronization overlap and avoids a second collective, but makes optimizer semantics, residual state, mask freshness and sparse representation part of the training contract. 该 delta 已进入 `books/part-04-training-system/36-distributed-training.md#L448`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-01678:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-14952:start -->
- `SF-2026-ARXIV-2607-14952` — Daily `2026-07-17`；primary `arXiv:2607.14952v1`；Books review `books-review:SF-2026-ARXIV-2607-14952`。

  **已吸收的语义增量：** 新增证据边界：Direct Evolution: full-context autograd residency -> detached prompt-state boundary plus short-suffix differentiable replay 该 delta 已进入 `books/part-04-training-system/36-distributed-training.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-14952:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-20145:start -->
- `SF-2026-ARXIV-2607-20145` — Daily `2026-07-23`；primary `arXiv:2607.20145v1`；Books review `books-review:SF-2026-ARXIV-2607-20145`。

  **已吸收的语义增量：** 新增证据边界：Layering / Dependency: domain CPT and verified SFT recipe -> phase-aligned distributed runtime -> provenance-linked deployable artifact 该 delta 已进入 `books/part-04-training-system/36-distributed-training.md#L499`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-20145:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-23250:start -->
- `SF-2026-ARXIV-2607-23250` — Daily `2026-07-28`；primary `arXiv:2607.23250v1`；Books review `books-review:SF-2026-ARXIV-2607-23250`。

  **已吸收的语义增量：** 新增证据边界：Libra freezes the raw-sample multiset of each optimizer step, partitions its DP replicas into fixed-size sequence pools, uses exact-cardinality variance-reduced placement to pair complementary packed-sequence workloads across pools, then dispatches sequence-by-head tiles within each pool. A CPU planner emits per-iteration plans; the GPU executor performs planned Q/K/V and output all-to-all around an unmodified variable-length FlashAttention kernel, with chunked overlap. Scaling DP creates more pools rather than expanding the communication domain of each pool. 该 delta 已进入 `books/part-04-training-system/36-distributed-training.md#L358`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-23250:end -->

<!-- daily-books-trace:SF-2026-PSRL:start -->
- `SF-2026-PSRL` — Daily `2026-08-27`；primary `arXiv:2608.25683v1`；Books review `books-review:SF-2026-PSRL`。

  **已吸收的语义增量：** 当前书稿 diff 已把以下长期机制写入该 owner：利用 update phase 的 global visibility，把 prefix-sharing workload placement 与动态 block KV manager 联合优化，在 reuse 与 load balance 间调度；并保留边界：不外推普通 pretraining；代码在 v1 仅承诺将公开，硬件拓扑、长度分布和 tail latency 需按原表解释。 相邻章节对读：books/part-04-training-system/35-checkpoint.md#L122;books/part-04-training-system/37-tensor-parallel.md#L212。Checkpoint 拥有 durable commit，TP 拥有 tensor partition communication；update-phase prefix placement 与 runtime KV ownership 属于 Distributed Training。
<!-- daily-books-trace:SF-2026-PSRL:end -->

- `SF-2026-ARXIV-2512-25059`：[exact v1](https://arxiv.org/html/2512.25059v1) §4 failure diagnosis/recovery、§5 single-failure scheduling、§6 multi-failure scheduling、§8 evaluation。采用同 participant 的 completion/ACK 迁移边界，不采用通用无损恢复或 47×吞吐保证；两节点 H100 实机、32–1024 GPU 模拟与 GPT-3 2.7B/13B 训练、Llama3.1 serving 协议分开。必要证据与实际正文/邻接已 root 非作者审阅，发送/接收 rewind 区别及章节定位按定点复核修正后写后通过；未运行代码或复现实验。

- `SF-2026-ARXIV-2602-04870` — Daily `2026-02-06`；[Multi-Head LatentMoE and Head Parallel exact-v1](https://arxiv.org/html/2602.04870v1) §3.1–3.4、§4.1–4.4、Appendix A/B。6分具体并行执行 gap 深入，仅采用独立 head 的先交换后路由边界、相对 k 的通信量与 HP/EP 共存；不授任意架构透明替换、全部负载均衡或 FlexAttention 全部数学/实现保证。作者 H10080GB/NVLink、12-layer/d1024/T2048、0.2B active/2.2–4.2B total 与10B FineWeb-EDU tokens 有限评价，router balancing 仍存在，架构与 kernel 收益不独立归因；未运行代码。root 必要原源与具体 owner 提案及实际正文/邻接/末注 POST 通过；日级 Gate 未验收。

- `SF-2026-ARXIV-2601-06857` — Daily `2026-01-14`；[MoE-DisCo exact-v1](https://arxiv.org/html/2601.06857v1) §3.1–3.2/Alg1、§4 Tables1–3/cluster反侧、Appendix C–E。原6分，深入具体训练函数/重接身份缺口；仅采用单expert去gate+shared独训→拼接/平均→jointFT的分责，不授EP/DP轨迹等价、global optimum或专家成本近常数。BF16/batch16/seq1024、4×RTX4090与1×A10080GB配置及分阶段预算保留；未运行实现/复现。root必要原源→owner独立通过，实际一段/邻接及末注已 root 非作者写后通过；日级Gate未授。

- `SF-2026-ARXIV-2601-09076` — Daily `2026-01-16`；[exact-v1](https://arxiv.org/html/2601.09076v1) III-B/IV/V/VI与AppB必要段。6分client-local ZO auxiliary/serverFO分责gap深入；不采用Eq2/3/4分布/归一化未解的无偏/收敛子命题，不暗中修方程。额外forward/auxiliary、drift/版本/activation隐私及resourcepoint非总成本保持正文，回退普通split/冻结front/集中训练。root必要原源/owner写前通过，root实际两段、邻接与末注POST通过，锁释放；未运行artifact或复现。

- `SF-2026-ARXIV-2601-17654` — Daily `2026-01-28`；[Kareus exact-v1](https://arxiv.org/html/2601.17654v1) §3.2/Fig3、§4.2～4.5、§5、§6.1～6.5。6分具体联合规划缺口深入，只采用 frequency×resource×launch 的 time–energy frontier 与小 microbatch/切换/profile/thermal 成本边界；physical 两 AWS p4d/16 A100/NVSwitch/400Gbps 的 3B/1.7B 与 70B/1,280～10,240 GPU emulation 分开，不授全精度质量、完整长训练或通用功耗定理。约2h搜索且97%profiling属于作者环境，不作所有作业可忽略成本；未运行代码或复现实验。root必要原源与实际owner写前通过，实际两段、contention与AG/RS邻接及末注已root非作者POST通过，窄锁释放；日级Gate未授。

- `SF-2026-ARXIV-2601-19132` — Daily `2026-01-29`；[exact-v1](https://arxiv.org/html/2601.19132v1) Low Precision Data Types，原源 L110–115。2+1+2=5，因具体通信数值表示缺口深入：只采用 communicating accumulator、首个实际 reduction 的 upcast/root downcast 与树拓扑耦合，以及 Edge-INC 的本地宽 accumulator 替代；不采用整数例子、4× compute 推导或 Amdahl 模型作为性能证据。位宽带来的倍率属于原源策略/拓扑分析，非所有网络定律；未运行 artifact 或复现实验。root 必要原源与具体 owner PRE 已通过；实际正文213/215、前后211/217–223及末注已由 root 非作者 POST 通过，窄锁释放；日级 Gate 未授。

- `SF-2026-ARXIV-2602-10468` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.10468v1) §3–5 dR+round maxhop及可取等条件、必要模拟反侧；不授普遍k近似/固定倍数或训练提速，contention与真实重配成本近正文。root必要源与实际owner PRE通过，具体差额受影响深入；实际正文/完整邻接与末注已经root非作者实际POST通过，窄锁释放，不授日级。未核代码或复现。

- `SF-2026-ARXIV-2602-15356` — Daily `2026-02-19`；[exact-v1](https://arxiv.org/html/2602.15356v1) 必要方法、主对照与直接反侧。2+2+2=6，persistent match/hostsetup→GPU stream进度的具体条件差额；CTS/ready约500DWQ、CPUenqueueblock/调度deadlock与fallback近正文，有限HPC对照非LLM端到端或8192GPU配对保证。root必要source/actualowner PRE通过；root实际正文/完整邻接及末注POST通过，窄锁已释放，未运行代码或复现。

- `SF-2026-ARXIV-2602-12521` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12521v1) §4.1–4.3、§5.1–5.2/必要仿真边界，2+1+2=5；group-opidx ready/affectedmap ACK/dispatch/CUDA completion具体差额深入；PP每op、profile支持、3–10s firmware与模拟/emulation分离，控制overhead/回退近正文，不授formal故障安全。root必要源/actualowner PRE通过并授窄锁，作者实际单段/完整邻接已读，root非作者实际正文/完整邻接/末注POST通过；未运行artifact或复现，非日级Gate。

- `SF-2026-ARXIV-2602-17254` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17254v1) §2.1–2.3/§4.1–4.2/§6.1–6.2。2+1+2=5，双端口 ternary coverage 与 chunk×congestion 差额深入；只采用 n=3^s 的条件轮数与两版本取舍，不采用可疑 per-node bytes 计数、生产 NCCL 或通用吞吐保证。SST 参数、调整后的对照、大消息反退和端口/归约/实现费用近正文；root 必要原源/actual owner PRE通过并授窄锁，作者实际正文/完整邻接已读，root 非作者实际正文/完整邻接及末注 POST通过，窄锁释放，未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-21788` — Daily `2026-02-27`；[exact-v1](https://arxiv.org/html/2602.21788v1) §3–4 / Table3–4，2+2+2=6；固定TP/PP、动态整数Ring-CP/隐式DP与预建group/lookahead的局部差额深入。近似packing不授全局最优，求解86ms与调度921ms分账，64 Ascend/GBS512短步结果不授长期质量，profile/overlap费用与固定分组回退近正文。root必要原源及实际owner PRE通过；作者实际正文/完整邻接已读，root非作者actual body585/576–600与自身末注POST通过，窄lease释放。未运行代码或复现，不授日级完成。

- `SF-2026-ARXIV-2602-22457` — Daily `2026-02-28`；[CCCL exact-v1](https://arxiv.org/html/2602.22457v1) §2–4/blocks27–39、55–93、96–130。2+2+3=7，DAX-CXL DMA池与collective规律布局争用差额深入；READY非故障复用proof，三节点真硬件/模拟大规模与慢侧、TCO分开。root必要原源/actual owner PRE通过并授单段及自身末注窄锁；作者实际正文及完整邻接顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-UNIRL-20261005` — Daily `2026-10-06`；[#528](https://github.com/Tencent-Hunyuan/UniRL/pull/528) 原配置/有限memory运行与 wake窗口说明，精确 [54cc7b6](https://github.com/Tencent-Hunyuan/UniRL/commit/54cc7b69698332b7c1b167b174263fe02ce81ea7) validation/engine/trainer 实现，家族2+2+2=6、纠错受影响深入。采用 sleep成功≠物理释放与 wake-before-offload 组合峰，不授通用fraction/吞吐保证；overflow留baseline去梯度只在日报记录，不当无偏等价。作者必要源/owner及邻接已读，root PRE通过；root非作者实际正文/完整邻接及本末注POST通过，窄锁释放。未运行代码或复现实验。

- `SF-2026-ARXIV-2602-11543` — Daily `2026-02-14`补查；[SPES exact-v1](https://arxiv.org/html/2602.11543v1) §3–5，2+2+2=6，全weight/full forward但assigned expert gradient/moments、shared FedAvg与expert direct assignment/合成差額深入。不是ZeRO weight shard/uplink等全部网络；7B 4×8 A800/13Gbps、2B16 L40S/17Gbps与局部ARC/PIQA/OBQA反侧不授任意异构/质量等价。root/reviewer必要Source及actual owner/完整邻接、MoE-DisCo比较PRE通过，root授两段+本末注窄锁；作者已写并顺读完整邻接，review_20260214已实际独核新正文、完整邻接及本末注，非作者actual POST通过，root释放窄锁，不授DAY。未核artifact/复现。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2603-18815` — [ProRL Agent exact-v1](https://arxiv.org/html/2603.18815v1) §3.2–3.4/4.1–4.4/Tables2–3；仅阶段worker/原token与generation logprob交付、active-stage clock与完整deadline分责。旧Dec17,2025作者Blog服务拆分/DAPO不重复计新；backend换代/未完成任务续做、heap口径、取消清理/训练资格、rootless边界与全资源费用保留，不采任意on-policy恢复、普遍线性扩展或生产隔离，未核实现/复现。

- `SF-2026-ARXIV-2603-18464`：[AcceRL exact-v1](https://arxiv.org/html/2603.18464v1)，必要§3–6/Eqs1–13/Tables1–2和§7；仅真实Bwm/合成Bimg与三个模型更新/消费分责。保revalue非truth、提前完成人口偏差、Eq13 shaping/analyticWMgradient桥未采用、Goal反退、ZeRO2/microbatch混杂和offline预付/全费；不授任意stale稳定、200×端到端/生产安全或完整checkpoint协议，未核代码/复现。

- `SF-2026-ARXIV-2603-17507` — [QuantFL exact-v1](https://arxiv.org/html/2603.17507v1)必要III–V/Eqs1–9/Alg1/TII–III与结论限制；仅warm-start统计/更新base/码本身份作为量化条件，保NQ未匹配初始化、质量反退、simulated concentration、CIFAR bit账不一致和codebook recipe缺口。不采预训练替代EF、midpoint一般最优、严格pareto/碳减排或LLM普适收益；未核代码、实际网络/能耗或复现。

- `SF-UNIRL-PR-566` — Daily 2026-10-12；[PR566](https://github.com/Tencent-Hunyuan/UniRL/pull/566)、merge `0fe4f99dc2384a022fe0c8472aec889c216d3c07` 的 loss_scale helper/统一 stack/Gotchas，1+2+2=5，正确性事件深入必要局部。每 track 分母、gradient-average world 与零计数分责，不改原统一训练目标为默认更优。PR旧成本说明的 per-micro host reads已被merge代码的cumsum/一次tolist读取替代；CPU/Gloo为作者自述，未发布harness、GPU/EP8/端到端缺口近正文保留，未复现。

- `SF-2026-ARXIV-2603-25120`：[DFLOP exact-v1](https://arxiv.org/html/2603.25120v1) §3.1–3.4、§4、§5.1–5.3；仅采用双 module mesh 与双向 communicator、offline distribution/online batch 分责。A100 最多 64 GPU 实测和 16–32 node 投影分开；manual tuning 未匹配搜索预算、precision/CI/quality 未披露，不授 up-to 通用收益、bitwise 或恢复保证；未核 artifact 或复现。

- `SF-2026-ARXIV-2603-26438` — [exact-v1](https://arxiv.org/html/2603.26438v1)§2.2–3.3/4.1–4.3.4；2+1+2=5。片上DCA借算术单元/collective参与mask与资源分责，保twoinput/二维反侧、RTLvs解析model、布局/数值条件与费用；不采全局deadlock/实硅/跨GPUNCCL或end2end模型保证，未核repo或复现。

- `SF-2026-UNIRL-583` — Daily2026-10-13；[PR583](https://github.com/Tencent-Hunyuan/UniRL/pull/583)，merge `279298dc8aa9d3a727c015fcf10fc0da90613871`六affectedpatch/完整作者test-risk，2+1+2=5，为实际allocator长期缺口进一步深入完成；具体调用进程scope、配置组合反例与共享IPC未验界均已核。仅采用all-gather bytes与allocator retry/sync分开归因、process-wide配置组合/兼容资格，保1×8H20/torch2.13+cu130/H3具体负载、max_split512约两倍耗时和launch环境反侧。未提交local phase timer、未核GPU/IPC运行或复现；root必要原证、owner/PRE通过，today_institutions窄写已落实，root实际正文/完整邻接与本末注非writer POST通过，窄锁释放。

- `SF-2026-ARXIV-2610-12815` — Daily2026-10-13；[ByteExpress exact-v1](https://arxiv.org/html/2610.12815v1)§2.1/3–9必要allocator/transfer/credit/SRQ/window/recovery与生产评价，1+2+2=5，为实际组合控制边界进一步深入。保推荐PS人口、hardware-only反退、PFC仍enable/per-engine非aggregate bound与Push retry-safe未证，不授LLM collective或step提速。root必要Source/实际owner/邻接及PRE独核通过，today_institutions已按窄锁写入，作者顺读正文/完整局部邻接与本注；root已实际读正文/完整局部邻接和本注非writer POST通过，六owner窄锁释放；不授DAY。未核代码、复现或生产SLO。

- `SF-2026-ARXIV-2610-13003` — Daily2026-10-13；[SlackSwap exact-v1](https://arxiv.org/html/2610.13003v1)§2–4/Alg1、repair/runtime及基线/ablation，2+1+2=5，为host-time预算长期缺口进一步深入。仅DES/单GPU/无碎片allocator、模型化DMA/roofline；搜索近优非global optimum，无实机吞吐/半显存保证。root必要Source/实际owner/邻接及PRE独核通过，today_institutions已按窄锁写入，作者顺读正文/完整局部邻接与本注；root已实际读正文/完整局部邻接和本注非writer POST通过，六owner窄锁释放；不授DAY。未核代码、复现或生产SLO。

- SF-2026-ARXIV-2604-15128 — Daily2026-04-18补Apr17；[SCENIC exact-v1](https://arxiv.org/html/2604.15128v1) §4–9/T2/Fig4–11/§10，2+2+2=6。streamfast/mandatoryslow/Arm控制与NICACK非GPUvisibility；microbench非LLM训练、PCIe/ASIC反侧/重配/构建全费近文。独立reader必要Source/root接纳与date有效，作者actual owner比较，A34逐字PRE通过并获指定窄lease，正文/本人注已保存，root实际正文/完整邻接/本人注POST通过，窄lease已释放；未核artifact/复现。

- SF-2026-ARXIV-2604-14751 — Daily2026-04-18补Apr17；[FL correlations exact-v1](https://arxiv.org/html/2604.14751v1) §II–VIII/Alg1–2/TII/Fig4–8必要层，2+1+2=5。serverbasis后轮可用/空间亦依赖时间、下行refresh与达到质量总元素另计；不采角累积/非PSD强界，不以元素数授速度或生产codec。独立reader必要Source/root接纳与date有效，作者actual owner比较，A34逐字PRE通过并获指定窄lease，正文/本人注已保存，root实际正文/完整邻接/本人注POST通过，窄lease已释放；未复现。

- `SF-2026-ARXIV-2604-17550` — Daily2026-04-22补Apr21；[Flint exact-v1](https://arxiv.org/html/2604.17550v1) §3–7必要层，2+2+2=6。采用执行前capture位置/三路fidelity分拆，不授数值正确、免单GPUprofile或模拟DSE为真实训练收益；metaSDPA/customop/动态控制与全费限制近正文。root实际必要Source/actual owner及A47逐字PRE通过并授窄lease，作者按批准位置写入并顺读邻接；root实际非writer正文/完整两侧邻接/本人注POST已通过，窄lease释放，作者仅行政同步并实际读回，不授复现或DAY。

- `SF-2026-ARXIV-2604-22562` — Daily2026-04-28补Apr27；2+1+2=5，R28.37 actual§4～7/AppA/C/D/E/date；spectral normalization/rank-selfconsistency与counterfactualutility分门、零/负/tieguard、uniformFedAvg对照与局部server-time不代全费保留。作者actual owner/拟文校准；未核实现复现，不授DAY。 reader actual owner/逐字PRE通过，root授指定单段+本人注窄lease；作者已保存并顺读完整邻接；reader R28.46实际非writer POST通过，root接纳并释放指定窄lease，仅行政同步本人注。

- `SF-2026-ARXIV-2604-25467` — Daily2026-04-30补Apr29自然日；[exact-v1](https://arxiv.org/html/2604.25467v1)必要Source、actual owner和逐字PRE见本日唯一SUP A11–14/R30-7–8。作者实际完整局部及相邻章节交接已读，非作者reader必要源/PRE通过，root授此单段+本人注窄lease；作者已保存；非writer supp_apr30_review_fresh实际新正文/完整两侧/本人注POST通过，root已接纳，空行修复有限读回通过，指定窄lease已释放。费用、反侧及旧路线近正文，不授强保证、实现验证或复现，不授DAY。

- 2026-10-16：SF-2025-XIAOMI-MIMO-7B-ROLLOUT，来源为[MiMo-7B固定revision报告](https://github.com/XiaomiMiMo/MiMo/blob/0f485cc820d855f38a7878fad338f02f4a2f38da/MiMo-7B-Technical-Report.pdf) §3.4/3.4.1、Figure6文字及Tables2–3；6分，分布/训练消费受影响域深入，Newton§19/24真实日期权限/Source/评分/本段PRE通过。发布日按署名参与者陈述归因，不冒官方公告或首创；仅采用批内FIFO取消条件，不采5-step加速普效、无偏、无staleness或完整回收协议；未核代码/复现。作者已按root指定窄位保存，Newton§25实际完整新段/两侧/本人注非writer POST通过，root实际读回接纳并释放窄位；本注仅同步既成事实，不授日级完成。

- `SF-2025-ARXIV-2505-00136` — Noether，Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00136v1)，2+1+2=5。Ohm§29 arxiv日证、§32/33先artifact/正式采用与受限Source、§34唯一Ch36具体缺口通过；因host/runtime入场/收尾缺口深入受影响§3/4.2/4.3/§5/6，未量图、未核代码或复现。Apr2官方RELEASED数据/同摘要README已公开，May2仅已核arxiv完整正文事件，不称机制/代码首次披露。仅采同步host边界与内部task依赖、全费/反退，非零拷贝/GIL普律或GPU/多机实现。root实际核逐字稿/完整邻接并授Shared memory后/MPI前指定单段/本人注窄位，作者已实际保存；Ohm§35非writer真实完整新增/两侧/本人注POST通过，root已实际读回接纳本项整合并释放指定窄位，不授DAY。

- Daily2026-05-09补May08：2605.06374v1§5–8；6分，只采用Σli²+真实pipeline-DAG健康时间预测、再validation的诊断分支及既有状态恢复边界。25%为作者配置，profiling不含iteration overhead；Table5正文数字冲突/延迟倍率方向不采，短程loss非普遍等价。未核内部framework或复现；唯一TRAIN-DISTRIBUTED-TRAINING。

- `SF-2025-ARXIV-2507-06449` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.06449v1)IV-B/C/D/Eq18–25/Alg1、V-A–D/TablesII–IV/VI，2+2+2=6。只采统计group/placement与aggregation目标耦合；保Eq19/归一分母及更新时点未闭、DP/MPC未实现、localepoch不等全费与压缩质量反退，不采完整recipe/收敛/隐私/88%端到端节省。未看图像/核实现/复现，binding/回退是项目推断；Newton35必要Source/6分/具体owner/逐字PRE通过；root已协调本精确单段/独立marker/本人注，已按批准稿实际保存，Newton39已真实完整新增/直接两侧/本人注非writer POST通过，生效并释放本精确位；不代表整日DAY。

- `SF-2025-ARXIV-2507-01004` — Boyle，Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.01004v1)§2.1–5/AppA1–4/Eq1–21/Alg1–3/T1–6必要实际读，2+2+2=6，Ch36局部仿射state/跨rankprefixconsumer小gap深入。只采条件分解与通信/完成分责，保tile/首尾/逆向伪码未闭、非零开销、弱缩放/无长训质量与全费，不采完整recipe/普遍最优或生产SLO。未核代码/图像素或复现；root90实际必要Source/具体owner/逐字PRE通过并授本单段/独立marker/本人注；作者按批准稿真实保存并实际完整顺读新增、完整直接两侧及本人注，限定两层检查通过；root91已实际完整新增/直接两侧/本人注非writer POST及限定两层检查通过，接纳实际整合并释放本窄位；仅同步既成行政事实，不代表日级DAY。

- `SF-2026-ARXIV-2610-05105` — [exact-v1](https://arxiv.org/html/2610.05105v1)，Daily2026-10-07/Oct6，2+2+2=6；§3–5/B1–4必要层，fresh-local/stale-remote及noise-floor、模拟/实机分责与反退近文。reader1必要Source/date/owner通过，literal PRE/实际POST另记，未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2605-23764` — Daily2026-05-26补May25；[HyperParallel-MoE exact-v1](https://arxiv.org/html/2605.23764v1) §3–6/Alg1/T1–3，2+3+3=8。合法SplitSpec与remote-global-visibility/event分责；保64A3/bf16/4096/mb2、编译窗外、模块与整步不同人口及8K微基准反退，不授任意GPU/shape/无死锁保证。指定reader必要Source/actualowner/逐字PRE通过，root授本两段及本人注；指定reader已实际重读保存正文、完整直接两侧与本人注，唯一非writer POST通过，窄位生效释放，未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2509-08726` — Carson，Daily2025-09-12补Sep11；[exact-v1](https://arxiv.org/html/2509.08726v1)§2–6/Alg1–2/B/H必要。2+2+2=6，仅局部relaxed条件平均需异质性界与梯度依赖共识误差分责；保固定混合/有限方差、零norm未闭、随机点非末点、sample/communication非墙钟与全费。不自签未逐行核的C–G全部复杂度证明，未核全像素/实现或复现；Zeno126必要Source/正式分/具体gap与逐字PRE已通过，root新授本指定原一段/独立marker/本人注已真实保存，Zeno131一次实际完整新增/完整两侧/本人注/限定diff nonwriter POST通过，第19整合生效释放，不预DAY。

- `SF-2026-ARXIV-2605-31463` — Daily2026-06-02补Jun01；exact-v1本日SUP必要命题/关键评价或理论条件，原6、具体gap深入。root R46首次必要准备、作者一次实际消费及具体owner/PRE，经root R50实际核通过授本原单段/本人注，现已真实保存root R51已真实完整新增/完整直接两侧/本人注POST通过，指定窄位释放。采用边界/决定性反侧/全部费与旧路回退近文，不授完整证明/实现或复现，只同步既成事实，不预DAY。

- `SF-2026-ARXIV-2605-31000` — Daily2026-06-02补Jun01，jun02_supp_author_a；[HetCCL exact-v1](https://arxiv.org/html/2605.31000v1)§3/4.1–4.2/4.3.2–4.4/6.2/8，2+3+2=7。复用root R52必要Source并实际消费原作者完整PRE/当前owner与完整直接两侧，root本轮R59重新授本单段/唯一marker/本人注。采用跨vendor combining与rank/完成分责，保两端staging、单rank CPU fallback、非全局latency最优、无新增容错及异构计算/TTFT反侧，不采宣传倍率、实现核验或复现；作者已实际保存并完整局部自读，root R60唯一非writer POST已通过生效释放；仅行政同步既成事实，不第三研究/写后，不预DAY。

- `SF-2026-ARXIV-2605-30859` — 作者jun02_supp_author_b；Daily2026-06-02补Jun01；[DARTS exact-v1](https://arxiv.org/html/2605.30859v1)必要域见本日B5，原6。只algorithm采样组改变与runtime执行分责；保variance代理/完整trajectory后reward backward/冗余弃选全费；未核实现/复现。root R64必要Source/完整owner邻接/原B5 PRE通过并本轮新授，作者原单段/唯一marker/本人注保存，root R65唯一实际非writer POST通过生效释放，不预DAY。

- `SF-2026-ARXIV-2606-01143` — Daily2026-06-03补Jun02；精确v1 §3–5/6及必要VJP/auxiliary条件，原8。MODEL作者必要Source与原PRE经jun03_org_supp独立R1核通过，root实际读完整目标/邻接并保存；只采用schedule级gKV/直接adjoint与逻辑multiplicity边界，未核实现或复现，不借v4数字。独立reader R7已实际完整新增/直接两侧/本人注POST通过，窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2509-10186` — Carson，Daily2025-09-16补Sep15BJT；root最小决定首准备、本人成文33一次采用后40只补exact-v1必要§4.1/4.3/Table4/AppA与D训练域，2+1+2=5。仅全域forward支持与冻结/随机部分反传分权；全量context峰值反升、低峰值需更多epoch、latent预计算未实测及全费近文，不授同梯度/无偏/无损、物理求解或净加速。未核代码/像素或复现；Zeno76新必要域/正式分/原三项PRE通过，root本轮fresh授本精确位，作者已实际保存，Zeno78唯一完整nonwriter actualPOST通过，I7生效/位释放，未DAY。

- `SF-2025-ARXIV-2509-10439` — Carson，Daily2025-09-16补Sep15BJT；Zeno80首必要准备，本人REPAIR50离线实际一次采用exact-v1必要§3/4/5、A.1与B.1/B.2及notice，2+2+2=6。只采用inner/outer步长×H与momentum状态的联合选择边界及有限AdamW反侧；保凸/iid条件、Eq22证明条件未闭/记法疑点，不采B.3–5保证、完整可执行最优recipe或净加速。未核像素/实现或复现；Zeno92原三项PRE通过，root本轮fresh授本精确位，作者按原三项实际保存；Zeno同模型容量失败后root协调改由root唯一非writer actualPOST，ROOT_ADMISSION§13已实际完整核并定点关闭本注责任残差，通过生效为I9/位释放，未DAY。

- `SF-2026-ARXIV-2606-00426` — Daily2026-06-03补Jun02，root；[CSLR exact-v1](https://arxiv.org/html/2606.00426v1)§3–7/E/F/G必要域，正式2+2+2=6，jun03_next_reader R155首次必要/actual Ch36原两段PRE通过。仅无序replay候选的条件canonical身份→merge；保anchor可见性/oracle限制、共享坐标替代、replay-release非head-update DP、frozen head/预算混合与全费，不授端到端隐私/收敛、代码核验或复现。root已按原两段在FederatedType完整组后/GradsSharding前真实保存，jun03_next_reader R156唯一真实actualPOST已通过，指定窄位整合生效释放；本注只同步既成事实，不第三必要/正文或预DAY。

- `SF-2025-ARXIV-2510-09180` — Fermat，Daily2025-10-14补Oct13；Planck R32独占首次必要exact-v1§2–4，writer仅关键§3–4回对，2+2+3=7，correctround基本原语与固定图/tree双层合同gap深入。保FMA仍启用、FP32-only/低精度未支持、独立输出并行条件/无性能矩阵与全部维护费；2023公开README与2025论文事件分开，不授新库first或生产能力。未核代码/运行复现，整体PRE/SAVE/fullselfread/实际POST仅本日canonical真实层。

- `SF-2025-ARXIV-2510-12132` — Herschel，Daily2025-10-16补Oct15；消费Cicero R49 exact-v1 Methodology/Experiments首必要，2+2+2=6，仅server SSM聚合与local/history vMF batch-loss的双作用位置/统计时钟差额深入。保Eq10/12未闭、labeled预训/unlabeled FL、相关系数非p-value及逐任务反退/全费；不授精确recipe/无偏或privacy。未第二Methods/代码/复现；整体PRE/SAVE/fullselfread/solePOST只本日canonical实际层。

- `SF-2025-ARXIV-2510-15596` — Daily2025-10-21补Oct20；writer首读exact-v1III/IV/V-A1–2，Lorentz R16关键核，2+2+2=6，随机算子→DAG分布差额深入。保独立Gaussian、mean与KS指标不同、64H200实测/64k+sample20rank投影分责、反事实非部署；不授all-scale tail保证，未核实现/复现。

- `SF-2026-ARXIV-2606-24722` — Daily2026-06-25补Jun24；[exact-v1](https://arxiv.org/html/2606.24722v1)§2/Eq1–12/§3.1/3.3/3.4/4.1–4.5/T3/T6–8/6必要Source R35及sole仅producer/target补核，2+2+2=6，仅local objective/shared接口/及时参与分责深入。保500×同模型未绑、.040B训练质量≠random75.8B serving、target/mask/全费，不授端到端梯度等价/生产。未核实现/复现；sole reader R52完整逐字PRE与root指定窄位后真实保存，作者完整自读后R54实际正文/完整直接两侧/本人注POST通过，指定窄位释放。

- `SF-2025-ARXIV-2511-00796` — Daily2025-11-05补Nov04BJT；[AReaL-Hex exact-v1](https://arxiv.org/html/2511.00796v1)§3/4.1–4.8/Alg1/Eq1–3/T1–5必要，2+2+2=6，固定异构库存的phase-aware计划与weight-sync全费差额深入。保CT>CI排除、profile/搜索空间、30step平均非同质量、价格/精度/长度/SLO限制与同构退路，未核代码/图像素/复现。PRE及实际SAVE/fullselfread/sole-reader磁盘POST按本日canonical真实记录，不由本注预签。

- `SF-2025-ARXIV-2510-27656` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27656v1) §3.3–3.5完整API/CQ/ImmCounter/多NIC与§4取消、§5.1权重路径实际读，R148其余深入必要/直接反侧复用，2+2+3=7，无序P2P集合完成-v-consume/复用差额深入。保expectedset/epoch/visibility、watcher跳值、timeout非排空、copy/首NIC/同组约束与MoE反退/1.3s声明和全费，不授全事务/原子换权/净速。未核current fabric-lib/代码/集群或复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2025-ARXIV-2511-04162` — Turing，Daily2025-11-08补Nov07；exact-v1 §III/IV-A–C/Alg1/V-A–D/T1，2+2+2=6，R7日期准入/R9必要。只层/通信baseline与graph修正、选测预算分责，保2×8H20/200配置与留模型OOD、GPT2 RMSE反退/steady-state排项与全费；不采6×训练加速/最坏界或新硬件泛化，未核代码/复现。具体PRE/SAVE/自读/sole实际POST据本日canonical。

- SF-2025-ARXIV-2511-03529 — Faraday，Daily2025-11-07补Nov06；FedLAW exact-v1 p1–9/Alg1–2/D/E.1/H.1/2/4/5及T4/CIFAR与T3-LIE必要，2+2+2=6，TRAIN-DISTRIBUTED-TRAINING具体gap加深。仅lookaheadloss耦合权重/两次通信与权重刷新状态，保主文坏恒等式而E.1正确、optimal非一次prox/多步localdelta非原点gradient、β理论与20轮冻结不同、norm权限及LIE反退/全费。不采完整收敛/安全recipe、privacy公平或净通信保证；实际核p5/14像素，未全E/F/G/T3/T7/其他图代码复现，sole全文PRE/root精确位/SAVE/fullselfread/同solePOST以后到canonical真实层，不预签。

- `SF-2025-ARXIV-2511-03983` — Turing，Daily2025-11-08补Nov07；[exact-v1](https://arxiv.org/html/2511.03983v1)§2–5/Alg1/T1–2与A6本人实际读，A其余证明/B/C必要复用sole R110，2+2+2=6，仅实体变窄子网周期重分/按参与坐标聚合与目标宽度消费差额加深。保masked/physical/central与状态分责、覆盖容量、温和配置/宽训窄测反退和全费；A6/A10从二阶矩到expected norm的集中资格未闭、固定inner解析正控及12层首尾余数不合不补完整recipe。不授全子网金票、trained函数等价、真实故障容错/CPU实测或同质量净速；未核图像素、源码/Adam状态实现/运行复现。原完整PRE/root精确位/实际SAVE/fullselfread/同sole实际POST仅本日canonical真实后到生效，不预I/DAY。

- `SF-2026-ARXIV-2611-04401` — Daily2026-11-05窗Nov04，2+2+2=6；消费nov05_source_slice首次必要exactv1 §3–7/A.1/A.2与S32实际owner/完整两段PRE，作者实际读FlashCP/linearAttention完整肩接受。只CP Transfer/Compute/Reduction任务/通信边界解耦、readyclaim冻结/贡献完成，不重复双负载或nestedSP。保非全局最优/无独立数值套件、backward反退/单layer非全训练收敛、planner/锁/归并/梯度与全费；未核实现或复现。按solePRE窄SAVE，完整局部/本人注自读与actualPOST以后到真实记录为准。

- `SF-2025-ARXIV-2511-06605` — Daily2025-11-12补Nov11；DMA Collectives exact-v1 §2–6/T1–2必要，2+2+3=7。仅command/engine/fan-in成本、支持矩阵下broadcast/swap/b2b选择与prelaunch≠producer-ready差额；保8MI300X全连接/ROCt、AG仍慢/size crossover、API发起计时排除/peerbuffer及全费，不采当前改名版、一般reduce卸载/完整LLM或SLO保证。未核代码/图像像素/复现；完整PRE/实际SAVE/fullselfread/同sole磁盘POST仅据本日真实层，不预签。

- `SF-2025-ARXIV-2511-10333` — Daily2025-11-15补Nov14；exact-v1 III/IV两算法/V全部关键表与反侧/-A推导必要，2+2+2=6，仅PPstage DP就绪窗口→低秩gradient rank预算consumer差额深入。保marginalentropy非谱尾/同尺度谱形条件/MP渐近非有限无偏、currentv2已删unbiased但保守强保证仍未闭、绝对误差非质量、12.1B PPL/六任务反退与全费。强理论按本日canonical具名隔离，不采通用无损/最优/收敛或净速；未核图像素/代码/硬件或复现。PRE/SAVE/fullselfread/same sole actualPOST只按本日实际层，不预签。

- `SF-2026-ARXIV-2611-13393`：Daily2026-11-12，2+2+2=6；R41标准必要，仅loss/convergence不能代软件生命周期/算子语义与缺reference未判的差额深入；保独立reference共漏、初层一步范围、版本规则/人工与全费，不授全stack验证或自动修复。未核源码/复现。

- `SF-2025-ARXIV-2511-13198` — Popper，Daily2025-11-19补Nov18BJT；ParaDySe exact-v1 S3–6/Eq1–9/T1–5/Alg1、官方Fig2全六panel实际像素，事前2+2+2=6/Mill R545准入日、R546/550完整受限标准。仅统一layout函数库→长度成本模型→受限层策略切换/平滑的唯一TRAIN-DISTRIBUTED-TRAINING gap深入；保预测非峰值保证/非全局最优、L/node与完整模型拓扑未闭、LLaMA-genome最长反退/T5去CZ较快、sorted负载/所有profile和切换费用，不授无OOM/全框架兼容/31s通用净省或质量收敛。未核作者代码/训练或复现，完整PRE/真实SAVE/fullselfread/同sole实际POST只本日canonical后到层，不预签。

- `SF-2025-ARXIV-2511-17849` — Daily2025-11-26补Nov25；exact-v1IV–VI/Alg1–2，2+2+2=6，仅DP→inner/outer过渡的未应用momentum预热/链路分责具体gap深入。保GPT2/OpenWebText/13task/同token与batch/interval反侧、2000→100k投影非完整walltime、7B速度非7B质量与CPU全费；不授AdamW等价/任意网络收敛或生产净速。未核代码/复现；same sole完整PRE/实际POST仅按本日后到层。

- `SF-2025-ARXIV-2511-19959` — Daily2025-11-27补Nov26，exact-v1 §3–7/Alg1–2/Eq3–4/Thm5.3/Cor5.4/Appendix B.1–B.2必要；2+2+2=6，仅pendingblock延迟聚合替换与终止排空差额深入，保同block两次旧状态赋值覆盖当前delta的有限反例、selectedblock界、SGD-v-AdamW/部分参与、索引不照recipe、低带宽/2round/任务反退与全费，不授轨迹等价/任意staleness/privacy/全局最优。未核代码或复现；实际PRE/SAVE/POST按本日记录。

- `SF-2025-ARXIV-2512-01549` — Daily2025-12-03补Dec02；旧Eq9–21有效复用/当前IV–VII，2+2+2=6/sole R22；仅baseaverage-vdeltasum的N/系数/有效步长与身份gap深入。保单CoreUltra7/32GiB/FP32/55kMNIST、10/25/50进程后两network失真、FedAvg外推/末期切回及全费；不采任意异步/多机倍率，未核实现复现，PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-03336` — Daily2025-12-05补Dec04；exact-v1 §3–4/Lemma1/Theorem1/Eq3–18/必要通信大小与时长，2+1+3=6，sole R62。仅共同fixedfeature充分统计量与head目标精确合并差额深入；保KγI校正/伪逆数值、D² payload、100clients/ResNet18/Dirichlet与sharding、外文baseline/RTX4090局部时间、预训全费，不采任意NonIID/OOD/隐私或encoder训练同解。未核实现复现，PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-08870` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/soleR73复用；仅local探索→跨round成功buffer→LoRAMLE/factor聚合gap深入。保fixedref非精确RL/旧分布/A-B平均/空client未闭、WebShop和全费，不授DP；未核实现/复现。

- `SF-2025-ARXIV-2512-07536` — Daily2025-12-10补Dec09；原2+2+2=6，soleR262 exact-v1 III/式1–3/IV-A-B/式4–19/Alg1/V-A-C/式20–33/Alg2/VI-A-B/式34–35/TI–II/caption/VII标准充分复用。仅逻辑mixing图-v物理容量联配及每步/迭代consumer gap深入；保M z=e非任意≤、ADMM局部可行残差/SA与PSD费用、双Xeon/八2080Ti实测常数校准的模拟时间而非16/128实测、CIFAR目标口径/多格反退和全费。未核全引用证明/图像素/代码复现，不采全局最优/任意图可行/普遍LLM或多机净速，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-14628` — Daily2025-12-18补Dec17BJT；[exact-v1](https://arxiv.org/html/2512.14628v1) §2–5必要由same sole R4独立读取、writer完整消费并另读node-consensus定义，2+2+2=6，仅节点级结构投影→共同并集→dense compact同步差额深入。保OR并集膨胀、多约束投影非普遍交换、非凸/质量/消融混杂及全费；不采原DDP等价、lossless、LLM或6.75×净速。未核代码/训练复现；same sole R8完整PRE通过后实际SAVE，自读及actualPOST见本日canonical后到记录，不预签。

- `SF-2025-ARXIV-2512-12476` — Daily2025-12-17补Dec16，事前2+2+2=6；soleR127 exact-v1§3.1–3.4/Alg1/4/5.1–5.5/T1/6与B4标准复用，仅多模型五层partition-assignment/tasklet共置/nested预算gap深入。保64GPU=24A100/24L40S/16L4、Qwen4/8/14B/max1024/GBS1024与FP混训/BF16生成、施加十地区网络非实跨洲、单区simple可输/收敛与price未验和全费；不采全局最优/净云成本/同质量SLO，未核实现复现。PRE/SAVE/fullselfread/actualPOST依实际。

- `SF-2025-ARXIV-2512-07085` — Daily2025-12-10补Dec09，2+1+3=6，soleR110 exact-v1§2/假设1–4/Def2.3/主结果/Alg1–2/§7–8标准充分复用；真实notice触发只v1Thm5.1/Lemma6.2/Thm6.3与v2Lemma6.2/6.3/Thm6.4局部proof，原读取保，不全版本。仅localbacktrack→globalmax接受协议gap深入，v1affine固定B/Ξ依赖未闭不采用全率；v2依实际Δθ的Ξ_i^k/有限I→Lyapunov有界修补不回填为本窗新算法/全定理已验。保12nodes/24edges/n20 QCQP-M2/8GB/20runs局部模拟、oracle/comm单位与全费，不授真实网络/GPU/非凸LLM或DP；PRE/SAVE/POST依实际。
- `SF-2026-ARXIV-2611-17991` — Daily2026-11-17；official exact-v1 PDF pp1–10/p18B2B3/p32D/p33–34E必要，p9T3/T4目视；2+2+2=6，双参数current-pair/sharedouter-vreplicalocalcorrection接口差额深入。保双stage预算/optimizeravg、SGD定理非AdamW、H5/K2/任务反侧、H100模拟-v4A100低Gbps实测、host/GPU容量与overlap条件；不授原SGD轨迹等价、全程参数一致或容错。未核全C证明/代码或复现；PRE/SAVE/fullselfread/same sole POST以本日实际层为准。
- `SF-2026-ARXIV-2611-18075` — Daily2026-11-17；exact-v1III–VI/TI–II必要，2+2+2=6，stream→proxy/RDMA→consumer与graphreplay信号生命周期差额深入。保puremovement非reduction、pluginpayload顺序/注册、hostbound小消息反退、pairedblocks/代理模型/shim、PP rendezvous-vSM与估算成本；不授所有NCCL2.32.3特性已发布、reduce零SM或全图容错保证。未核artifact/代码或复现；PRE/SAVE/fullselfread/same sole POST依本日实际记录。

- `SF-2026-ARXIV-2611-19349` — Daily2026-11-18窗Nov17；exact-v1 III-B/C/D、IV-A/B/D/E/F/G必要，2+2+2=6，仅 server partial anchor 与本地同 budget 输入支持差额深入。保同 position 非同语义/anchor 容量资格、train/eval mask 排序反侧、7B memory与DistilBERT quality/serial30clients分账、FullFT analytic/peak allocated非reserve；CPUR仅条件近似，不采印刷 hash 无偏/完整recipe，var非真梯度证书，未核代码/真实联邦或复现。主锚 S3.SS3 已实际核；PRE/SAVE/POST依本日实际记录。
- SF-2025-ARXIV-2512-13583（Experimental）：[exact-v1](https://arxiv.org/html/2512.13583v1) §III/IV/Prop2/Thm1、§V–VI，R436。仅防御的先授权随机发布、再代理压缩、独立push-sum分母；保accountant前提与效用范围、噪声前后w/x式异、8×4090/10逻辑节点通信bits与所有其他成本，不授实际DP、代码、复现或性能。
