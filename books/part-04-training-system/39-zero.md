# 第39章 ZeRO

**Knowledge Tree:** Part IV Training System：模型能力如何产生
**Stable Knowledge Node ID:** `TRAIN-ZERO`
**Legacy Chapter:** Ch35
**Status:** 本版定稿

**Roadmap Intent:** 切分优化器状态、梯度和参数，降低显存占用。

## 本章要回答的问题

第 36 章的 Data Parallel 已把 batch 分给多张 GPU，为什么每张卡仍保存几乎相同的 parameters、gradients 和 optimizer states？ZeRO Stage 1/2/3 分别消除哪类副本？参数何时 gather、梯度何时 reduce-scatter、更新后怎样恢复一致视图？

第38章把模型深度分给不同stage，却没有自动消除各DP副本内的训练状态重复。本章因此换一个切分对象：不是继续切operator或层，而是把同一份逻辑参数及其更新状态交给明确的owner，再在消费时恢复所需视图。

本章的核心判断是：**ZeRO 在 data-parallel domain 内分片原本重复的 model states，并在计算或更新需要时通常通过 collective 临时恢复正确视图。**更高 stage 扩大 memory savings，也把 parameter lifecycle、communication overlap 与 distributed checkpoint 带入关键路径。第 36 章定义通信的公共 cost model；本章关注 AllGather 与 ReduceScatter 怎样服务 parameter/gradient ownership lifecycle，而不是重新比较 Ring、Tree 或 backend。

本章使用 `P` 表示参数量，`D` 表示 data-parallel degree，`b_p`、`b_g`、`b_o` 分别表示每 parameter 的 parameter、gradient 和 optimizer-state bytes。

## 标准 Data Parallel 的冗余

标准 DP 每 rank 保存：

```text
parameters       P * b_p
gradients        P * b_g
optimizer states P * b_o
```

每卡 model-state memory：

```text
M_DP = P * (b_p + b_g + b_o)
```

不同 ranks 处理不同 samples，但在同步 update 前后持有语义相同的模型状态。这个复制保证实现简单，也造成显存冗余。

Activation、temporary workspace 和 communication buffers 不属于这个公式。ZeRO 的直接目标是 model states，不是所有训练 memory。

## Stage 1：只分片 Optimizer States

Stage 1 在 `D` 个 ranks 之间分配 parameter ownership。每个 rank 只为 owned parameters 保存 optimizer states 和执行更新：

```text
M_Z1 ~= P * (b_p + b_g + b_o/D)
```

Parameters 与 gradients 仍完整存在。Owned shard 更新后，需要让其他 ranks 获得更新后的完整 parameters，通常通过 AllGather 或等价同步。

Stage 1 适合 optimizer states 是主要压力、完整 parameters/gradients 仍可容纳的场景。

它为何可以保持原更新？以element-wise Adam为例，同一参数的owner取得这一global step已正确聚合的梯度，持有该参数的旧值、两个moment和step，再执行与复制版本相同的更新公式；其他rank随后取得这个新参数值。删掉的是多处重复维护同一更新的副本，不是省略其他样本的梯度。Loss归约、clipping、精度或step边界若不同，分片本身不会自动恢复相同训练语义。

## Stage 2：进一步分片 Gradients

Stage 2 让 gradient aggregation 直接产生 owned gradient shards：

```text
ReduceScatter(local gradients)
-> each rank keeps gradients for owned parameters
```

理想 memory：

```text
M_Z2 ~= P * (b_p + (b_g + b_o)/D)
```

Parameters 仍在每 rank replicated。Optimizer update 完成后，需要同步更新后的 parameter shards。

把视线缩到两个 rank 和两个参数。设它们各自处理等量样本，局部平均梯度分别为 `(2,8)` 和 `(6,0)`。若第一个坐标归甲、第二个归乙，按平均语义做 ReduceScatter 后，甲拿到 `(2+6)/2=4`，乙拿到 `(8+0)/2=4`。两人各用自己的历史更新一个坐标，再把新参数互相补齐。若各自只留下本地梯度中自己负责的部分，就会用 2 和 0 更新；那叫丢掉另一半样本的贡献，不叫分片。

Gradient bucket、accumulation boundary 和 reduce-scatter timing 会影响 peak memory 与 overlap。不能只看 steady-state shard size。

## Stage 3：连 Parameters 也分片

Stage 3 的长期驻留状态：

```text
parameter shard
gradient shard
optimizer shard
```

理想每卡：

```text
M_Z3 ~= P * (b_p + b_g + b_o) / D
```

但 layer forward/backward 需要对应完整 parameter view。Runtime 在使用前 AllGather 某个 module 的 parameters，计算后释放或重新分片：

```text
sharded parameters at rest
-> prefetch / AllGather module parameters
-> forward or backward compute
-> release / reshard
```

Stage 3 的核心不是“一次把完整模型 gather 回来”，而是按 module execution order 管理短生命周期 full views。Prefetch distance、reuse 和 bucket size 决定 communication 能否被计算覆盖。

例如连续两个module分别需要W1和W2：持久状态保存各自shard，执行W1前集合出它的完整计算视图；用完后可释放，接着为W2重复。若backward仍需W1而未保留其完整视图，就必须再次恢复。提前取W2可以隐藏等待，却可能让W1、W2的临时视图同时存活；这解释了理想`1/D`状态公式为何不能直接当作显存峰值，也解释了“保存还是重新gather”的时间—容量取舍。

## 一个 1B 参数、8 Rank 小例子

沿用第 35 章的示例 precision：

```text
b_p = 2 bytes
b_g = 2 bytes
b_o = 12 bytes
P = 1B
D = 8
```

这里把FP32 master参数4 bytes与Adam两个FP32 moment共8 bytes合计进`b_o=12`，另计低精度计算参数与梯度。它是一种声明过的状态清单，不是所有optimizer/precision都固定占12 bytes；不保master副本、改变梯度dtype或量化moments时，应先改清单再代入，不能重复记账。

忽略 alignment、buffers 和 activations：

```text
Standard DP:
1B * (2+2+12) = 16 GB per rank

ZeRO-1:
1B * (2+2+12/8) = 5.5 GB per rank

ZeRO-2:
1B * (2+(2+12)/8) = 3.75 GB per rank

ZeRO-3:
1B * (2+2+12)/8 = 2 GB per rank
```

这些是 model-state lower-order estimates，不是实际 peak GPU memory。Stage 3 AllGather window、communication bucket、fragmentation 和 activations 都会增加占用。

假设 profile 已经为 activation、通信缓冲和其他临时内存分别留足空间，剩下的长期状态预算是每卡 `6 GB`。这个例子里 ZeRO-1 的 `5.5 GB` 已有理由先测，不必因为 ZeRO-3 可降到 `2 GB` 就多付每层 gather；若预算收紧到 `4 GB`，则要进一步比较 ZeRO-2 与 ZeRO-3 的真实峰值和单步性能。若 OOM 实际发生在长序列反向、而状态账没超，优先调整 activation；状态账本上通过不代表训练峰值也通过。

## Stage 越高为什么不一定越快

更高 stage 覆盖更多状态，也提高 lifecycle frequency：

- Stage 1/2 主要在 optimizer/gradient boundary 通信。
- Stage 3 让 parameter gather 进入 module forward/backward 路径。
- Small modules 或 slow network 使 latency 更难隐藏。
- Prefetch 太早增加 peak memory，太晚让 GPU 等待。

若模型本来能放进显存，Stage 3 的额外 orchestration 可能降低吞吐。正确选择是满足 memory requirement 的最低复杂度 stage，再通过 profile 判断。

## ZeRO 没有解决 Activation OOM

训练总显存：

```text
model states
+ activations
+ temporary workspace
+ communication buffers
```

长 sequence、大 micro-batch 或深层 activation 可能占主导。此时可考虑：

- Activation checkpointing / recomputation。
- 减小 micro-batch，增加 accumulation。
- Sequence/Context Parallel。
- 更高效 Attention kernels。

继续提高 ZeRO stage 只减少 model-state 项，可能对总 peak 改善有限。

把第 38 章的两级流水接回来。假设本级常驻分片 2 GB，当前层和下一层的完整视图各另占 1 GB，每份尚未反传的微批还要保留 0.4 GB 激活，其余开销已扣除。两份激活在场时只展开当前层要 3.8 GB，此刻预取下一层就要 4.8 GB。若预算 4.5 GB，等第一份反传消耗完激活再预取就只要 4.4 GB。代价是留给传输的时间更短；若还有权重梯度没读完那份激活，这 0.4 GB 也不能提前扣掉。

这里比较的是同一阶段里的两层；相邻流水阶段若在别的设备上，不能把它的视图也加到本卡。

首读把上述算例带到[分片状态怎样恢复](#checkpoint-是-state-sharding-的正确性部分)与[工程选择和验证](#工程选择与验证)。如果状态副本已经足够少但通信、存储或带宽层级仍不够，再进入下文的表示、通信和 offload 分支。改变每份状态的字节数、减少驻留副本、换一层存储，是三笔不同的账。

## 改变每份状态的表示，而不只减少副本

### 分片与低比特状态压缩是两条不同的轴

ZeRO-1减少副本数，低比特optimizer则减少每个副本的`b_o`；二者可以组合，但不能用更少bytes证明更新等价。固定8-bit在统计稳定时简单；层与训练阶段的敏感度变化后，一条分支周期性收集gradient RMS、离散度及二阶统计，相对全局EMA选择各层状态精度，再对一阶moment作分块线性量化、二阶moment作对数量化。这里调整的是optimizer state，不是learning rate；分布式owner还需一致地执行精度与编码转换。

动态精度把容量压力换成统计同步、重编码与累积误差，也可能在低精度中先损失信息，之后升位并不能恢复它。[STQuant的受限实验](https://arxiv.org/html/2604.06836v1)覆盖GPT-2、ViT/RoBERTa及四卡/单卡A800 FP16；去掉空间因素的消融反而以较高平均bit换来更低PPL，说明目标是质量—容量取舍，不是每个组件都改善质量。不能据此保证大规模多模态收敛、端到端吞吐、常数辅助内存或checkpoint恢复；统计不稳定时保留固定精度基线，编码与精度策略则随optimizer state一起保存。<!-- source-family:SF-2026-ARXIV-2604-06836 -->

还可以改变**哪些对象算训练参数**。如果大矩阵由较小的 code 和学习生成器按需展开，优化器只为这些可训练对象维护梯度与 moments；物化的 BF16 大矩阵服务于前向和反向，却不是另一份长期优化器状态。[Bicameral 的受限实现](https://arxiv.org/html/2612.12167v1#S4.SS4)在同一权重更新版本的各微批之间可共用物化结果，也可在块的激活重算中重新生成，前者留得久、后者多支付生成计算。这里改的是模型参数化和临时对象的生存期，不是 ZeRO 的分片数量或量化的每项位宽；大矩阵运算、梯度暂存以及峰值仍要计入。若不能改变既有模型形状契约、重训预算有限，或重物化造成热路径瓶颈，原参数化、分片与低精度状态仍是可独立选择的基线。<!-- source-family:SF-2026-ARXIV-2612-12167 -->

### 低秩状态还需要保存坐标身份

坐标身份不是额外的命名负担：一维基`U_old=[1,0]^T`中的moment系数3，代表完整空间的`[3,0]^T`；若基换成`U_new=[0,1]^T`却原样沿用系数3，就变成了另一方向`[0,3]^T`。按重叠投影运输会得到新系数0，但也无法恢复已丢弃的旧方向。因而要分别判断梯度能量保留、坐标更新以及moment的有效期，不能把同shape当作同状态。

低秩状态可以直接来自梯度，而不必先改变 activation 的保存方式。设某层梯度为 `G∈R^(m×n)`，选择 `r≤min(m,n)` 列的正交基 `U_r∈R^(m×r)`，则投影 `U_rᵀG` 为 `r×n`；在这个空间保存 moments、得到同形状更新 `Δ_r` 后，以 `U_rΔ_r` 更新完整权重。这不同于冻结基座的 LoRA，也不等于完整 Adam 更新。[GaLore2 的有限研究](https://arxiv.org/html/2504.20437v1)用随机截断 SVD 近似梯度谱，并调整基的刷新频率；随机 SVD 不等于任意随机投影，刷新过勤还可能受基的随机性和符号变化影响。rank、基及其版本、moment 坐标和刷新规则必须共同记录，但这不表示原研究已验证完整 checkpoint 恢复。它用投影、SVD、基存储和近似更新换容量，不自动降低 activation 峰值或全部通信；按层与 FSDP 组合还须另核 shard 形状、accumulation、global clipping 和更新边界，不能从组合概述推出任意布局等价。原文非方阵投影记号存在不一致，上述 shape 是用于解释机制的自洽例子，不冒充已核执行配方；子操作更快和局部质量接近也不是端到端普遍收益。谱不集中、刷新成本过高或质量回归失败时，保留更高 rank 或完整状态分片。<!-- source-family:SF-2025-ARXIV-2504-20437 -->

记录了basis版本，还不能把每次刷新差异都解释成真实训练几何在移动：应先固定checkpoint与目标，用互不重叠样本各估一份basis，按cross-Gram的principal angles比较，再与匹配人口的跨step变化对照。原向量的符号和同一子空间内的basis旋转不应冒充新方向；[受限GaLore-family诊断](https://arxiv.org/html/2607.05872v1#S3)在所测rank发现较大同点分歧，但有限overlap与小spectral gap不证明任意规模都无稳定子空间或更多样本永无帮助。投影保留的gradient能量、basis可重复性和跨刷新moment失配是三份读数：能量接近也不使旧坐标仍有效，运输又不能恢复旧投影丢掉的分量。应把估basis的样本/精度、rank/刷新周期、moment坐标与记忆时长一起验收；较短EMA和带transport的更新是候选分支，后者若同时含error feedback就须保联合解释，不能由局部PPL指定通用β。额外split probes、SVD/重建、状态搬运与完整训练回归均付费；估计、坐标或净质量不稳时，保更保守刷新/已验transport、较高rank或完整状态分片，不由一次旋转曲线批准无偏更新、全域最优与净速。<!-- source-family:SF-2026-ARXIV-2607-05872 -->

低秩状态也不必对所有模块作同一种近似：可让部分投影保留完整momentum，部分不累积momentum，其余用低秩因子递归跟踪，再以当前截断残差补偿累计误差。[AdaPM的受限分支](https://arxiv.org/html/2510.09103v1)把这一补偿与残差近似平稳、有限均值的假设绑定；渐近期望上接近同一gradient序列的完整EMA，不等有限步精确、当前梯度无偏或损失不退。Q/K/MLP、V及embedding/output的分区来自所测模型的消融，不能直接移植为所有架构的固定规则；rank占比也不等optimizer总bytes占比，完整second moment、临时dense梯度和残差仍须计入峰值。分区/rank/因子、补偿系数及刷新规则与checkpoint共同保存，因子求解、统计、调参与新旧质量回归都付费；残差漂移、质量或净费用不合时，保留更高rank、完整momentum与原分片，而不让“去偏”名称替更新等价签字。

<!-- source-family:SF-2025-ARXIV-2510-09103 -->

直接压缩梯度状态仍没有处理 activation 随 batch 和序列增长的压力。另一条可组合但并非 ZeRO 自身的分支，是在线学习输入 activation 的低秩基：forward 仍使用完整输入，只为 backward 保存投影；由投影得到低秩 weight gradient 和 optimizer state，再把更新映回完整权重。这不是冻结 base 只训练 adapter，也不保证 backward 与完整训练等价。

基随训练变化后，旧 moment 不能直接沿用原坐标。一个实现用 Oja 更新并重正交化 basis，以新旧基的重叠运输一阶 moment；二阶 moment 只保存逐坐标统计，无法精确恢复全部 cross-coordinate covariance，因此需要近似运输。basis、rank、运输规则和 moment 共同构成训练状态，而不是可随意替换的压缩附件。它用投影、重正交化、统计运输和近似更新换取容量，rank 或 subspace learning rate 失配会损害质量；梯度不集中、漂移过快或质量回归失败时，保留完整 activation、recompute 及普通分片更可靠。[OASIS 的有限实验](https://arxiv.org/html/2604.09406v1)有低 rank 退步，不能把 exact forward 写成精确训练或大规模分布式收敛保证。<!-- source-family:SF-2026-ARXIV-2604-09406 -->

若完整forward权重也成为设备容量压力，还可同时压缩权重与反传激活，而不沿用完整forward这一前提：权重用低秩因子执行，激活按各mode的子空间保存，并用上次基warm-start下一次近似。[WASI的有限适配](https://arxiv.org/html/2510.09160v1)先在held-out batch上以原/近似weight-gradient差校准离散rank候选，这里的“perplexity”不是语言模型困惑度，也不保证所有rank组合或完整训练质量最优。稳定rank不证明基不漂移，近似forward与backward也不再复现原训练轨迹。应共同保存被调层、权重/activation因子、rank、校准人口和更新规则，并分别结算初始化SVD、子空间迭代、临时workspace及optimizer状态；只统计被调层的weight/activation倍率，不是整模型峰值。所测视觉适配和只调少量尾层的TinyLlama不能授任意端侧LLM训练能力；子空间、质量或设备净时延不合时，保留完整权重、activation重算/单侧压缩与普通分片，分别验收训练和部署产物。

<!-- source-family:SF-2025-ARXIV-2510-09160 -->

## Communication 不能只概括为“换显存”

需要分别问：

```text
what tensor?
which collective?
when in forward/backward?
how often?
can it overlap?
```

典型 pattern：

- Gradient ReduceScatter。
- Updated parameter AllGather。
- Stage 3 module parameter AllGather/prefetch。

Bucket 大小在 bandwidth utilization、launch latency、overlap 与 peak memory 之间折中。通信量相近的配置，也可能因为 critical-path placement 不同而性能悬殊。

### 少存一份参数，每步要多发多少？

沿用前面的 1B 参数、8 卡，固定同一次更新的样本与梯度归一方式，每卡只做一个 micro-batch，不重算、不填充。用 `M_p`、`M_g` 表示按**通信精度**算的全模型参数、梯度字节数，先令两者都是 `2 GB`（每元素 2 字节，GB 按十进制）。按[第 36 章的等分块 Ring](./36-distributed-training.md#ringtree-与-butterfly-在优化什么)，每次 ReduceScatter 或 AllGather 都走 7 轮，每轮发八分之一，所以搬完其中一类张量，每卡发 `7/8 × 2 = 1.75 GB`，另收同量。分层调用时把各层的字节相加，启动次数另算。

| 方案 | 一步中传什么 | 每卡每步发送量 |
| --- | --- | --- |
| 普通 DP | 梯度 AllReduce：先 ReduceScatter，再 AllGather 梯度 | `7/8 × (M_g + M_g) = 3.5 GB` |
| ZeRO-2 | ReduceScatter 梯度，分片更新后 AllGather 新参数 | `7/8 × (M_g + M_p) = 3.5 GB` |
| ZeRO-3，前向用完即释放 | 前向逐层 AllGather 参数，反向再取一次，并 ReduceScatter 梯度 | `7/8 × (2M_p + M_g) = 5.25 GB` |

ZeRO-2 把第二段要收齐的**梯度**换成了更新后的**参数**。ZeRO-3 又把取参分散到使用前，更新后各自保存新分片，不再另算步末全参数同步。这里的 `5.25/3.5 = 1.5` 只比较发送量。若只把梯度通信改为 FP32，`M_g = 4 GB`、`M_p = 2 GB`，三行依次是 7、5.25、7 GB。此时 ZeRO-3 和普通 DP 发得一样多，但 ZeRO-3 的每层计算都以取齐参数为前提。若 ZeRO-2 也装得下，而逐层取参常在慢链路上等待，就有理由先试只分片到梯度的 ZeRO-2。只改通信精度并不改写上面的常驻状态清单；转换缓冲和数值误差要另验。

再拿前面的 `W1`、`W2` 看能否少取一次。设它们各占一半参数，前向先用 `W1`，反向先用 `W2`。回到等宽通信，若保留同版 `W1` 的完整视图直到反向，每卡少发 `7/8 × 1 = 0.875 GB`，全步变成 `4.375 GB`。代价是计算 `W2` 时两份视图都在。假设 2 GB 常驻分片始终保留，每份完整视图独立分配 1 GB，不与分片共享存储，那么仅这几项的峰值就从逐层串行取用的 `2 + 1 = 3 GB` 变为 `2 + 1 + 1 = 4 GB`。若给这几项的预算只有 3.5 GB，ZeRO-2 的 3.75 GB 放不下，ZeRO-3 也得错开两份视图。整卡峰值还要按同一时刻叠加激活、通信缓冲和工作区。

同样只保留一份，改留 `W2` 呢？它最后做前向、最先做反向。若中间不用装入别的完整视图，等它用完再取 `W1`，同样只发 4.375 GB，上述峰值却仍是 3 GB。省掉的是同样多的字节，关键在于这份参数要跨过哪些其他层的执行。

回到两层前向后都释放的基线。若能容纳两份视图，可以在 `W2` 反向时预取 `W1`。每卡仍发 5.25 GB，但等待可能很短：假设每卡有效单向带宽 125 GB/s，收发完全重叠，忽略启动和争用，这次取参需 `0.875 GB ÷ (125 GB/s) = 0.007 s = 7 ms`。若在 6 ms 独立计算开始时就发起预取，到必须读 `W1` 时只剩 1 ms 等待；若跨节点后有效带宽减半，同一窗口会留下 `14 − 6 = 8 ms`。保留 `W1` 能省的是这段未盖住的等待，却要更早占用显存。若通信本已被覆盖，或保留视图挤掉了必要的激活，释放后再取仍合理。

### 参数复制域决定哪些Rank共享Owner

上述 `D` 分片公式默认被处理的参数在同一个 DP group 内等价复制。MoE 同时使用 Expert Parallelism 时，这个前提不再对所有参数相同：各 expert 只放在自己的 EP rank 上、跨 DP 复制；attention 等非 expert 参数则跨 DP 和 EP 都复制。若仍把所有 optimizer state 只按 DP 分片，非 expert state 会在 EP rank 之间保留多余副本。一个更精确的 owner 选择是按参数复制域分组：expert state 在 DP 维度分片，非 expert state 在 DP×EP 维度分片，更新和 checkpoint 都保存对应 process-group/参数身份，而不能把两组 shard 当成同一组 offset。

这条分支减少的是可复制的 optimizer state 与相关更新压力，不改变 expert dispatch、forward/backward 或 activation 的成本；它还增加参数分类、跨组同步与恢复时重新分片的复杂度。EP 未启用、非 expert state 占比很小或 group 管理成本占主导时，普通 ZeRO-1 更简单。Aurora 上的受限 MoE 实验报告 optimizer step 的改进并不等于端到端训练等比例加速，也不能移植成其他 GPU/网络拓扑的通用收益。<!-- source-family:SF-2026-ARXIV-2604-00785 -->

专家负载随 batch 变化时，下一步执行该专家的 GPU 可以改变，而 Adam 动量等 optimizer shard 仍按逻辑 expert ID 和参数偏移由固定 rank 持有。[SwiftMoE 的训练原型](https://arxiv.org/html/2504.19925v1#S3.SS2)按本步的专家副本映射合并梯度，将已归约的 shard 交给固定所有者更新，再沿下一步映射把原本就要回传的更新权重送到新的 GPU slot。这样能省去随副本搬运整份 optimizer state 的操作，代价是每一步都要对齐专家身份、当前梯度的归约成员、更新后的参数版本和下一步消费位置。路由切到尚未就绪的 slot 可能读到旧权重。Backward 若使用与 forward 不同的副本映射，梯度可能回到错误的专家分片。

传输字节数在同一副本槽位数的分析下不增加，实际通信时间仍受链路拓扑、放置计划和元数据同步影响。作者的训练对照限于 16 张 A100 上的 GPT-Small 配置及指定 loss 门槛，不能据此保证更大模型收敛或恢复时还能沿用同一映射。负载稳定、同步和规划开销抵消收益，或无法在 step 边界核对版本时，应保留固定专家放置与常规 ZeRO 分片。<!-- source-family:SF-2025-ARXIV-2504-19925 -->

### 混合分片与梯度累积的两个同步域

HSDP可以先理解成二维分工：每个小组内部把同一模型分片，不同小组之间再复制对应shard。组内ReduceScatter把各自样本的梯度送到shard owner，跨副本域还要把对应shard的梯度合并。延后跨副本同步能减少通信次数，但必须保留各次梯度的总和、正确分母与最后提交边界；它不等于每个micro-step都可以跳过任意归约。

假设四张卡分为两组，组内分别持有左右两半参数。只追踪左半的一个坐标：两次微步经过组内求和后，甲组的左片依次收到 2、4，乙组收到 6、8。每步都做跨组求和再累积是 `(2+6)+(4+8)=20`；先各自在左片累积，最后只做一次跨组求和也是 `(2+4)+(6+8)=20`。若末步只同步当步的 4、8，再各加先前未同步的本地值，两份结果就成了 14、18。延后的是通信时刻，不能把早先的贡献留在同步范围外。这里演示的是梯度和；按有效 token 求均值时，计数也须覆盖两组的全部微步。

<!-- semantic-body-binding:SF-2026-BYTEDANCE-VEOMNI-PR-781:start -->
HSDP 还把 collective 拆成 shard dimension 与 replicated dimension。每个 accumulation micro-step 的 local gradient
仍需 reduce-scatter 到 shard owner；replica 间 all-reduce 则只需在 optimizer commit 前的最后一个 micro-step 完成。
因此 runtime 必须把 accumulation index、replica group 和 sum/mean convention 作为 final-boundary identity，不能把
“延后 replica 同步”误实现成两类 collective 一并跳过。

这条路径减少 replicated communication 的执行次数，却不减少 model-state memory，并新增 boundary/group state 与数值
等价验收。final micro-step、membership 或 reduction convention 错误会造成 silent gradient/update divergence；不能
证明等价时，应回退每个 micro-step 的完整 reduce-scatter + replica all-reduce。现有 evidence 只覆盖 VeOmni 披露的
Qwen3.5-35B-A3B、FSDP2/offload、EP=8、MBS=1、GBS=128 日志；硬件、节点数、重复方差和收敛质量未披露，不能把
局部 timing 当作通用加速数字。
<!-- semantic-body-binding:SF-2026-BYTEDANCE-VEOMNI-PR-781:end -->

### 分片粒度还要满足Optimizer与参数结构

状态分片也不必给参数、梯度和optimizer使用同一个group大小。可分别配置三类state的owner域，让参数AllGather、梯度ReduceScatter与累积后的replica同步各有明确参与者，以驻留副本、collective通信量和重叠机会换取不同内存—带宽取舍。[AsyncHZP的受限分支](https://arxiv.org/html/2510.20111v1#S4)再给参数/梯度通信使用独立dispatch线程与专用persistent pool，避免为复用一块buffer而把跨流依赖重新串行化；它没有删除Weights-Ready、梯度归约完成与optimizer消费之间的顺序。group坐标、shard到完整参数的映射、accumulation边界、buffer生命周期和checkpoint身份须共同保存，不能把分片度组合或异步提交当作更新已完成。专用pool、activation、临时workspace、重算与offload仍占内存和费用；论文中分片符号与字节公式映射不齐，不能据此照抄完整配置，定制加速卡上的局部异步收益也非通用净速。拓扑、容量或依赖无法配平时，保相同owner域的普通ZeRO、明确同步与较保守prefetch，以完整step和训练质量验收，而非只看被遮住的通信时间。

<!-- source-family:SF-2025-ARXIV-2510-20111 -->

固定均匀 shard 的另一个边界来自 optimizer 与 quantization 的结构语义。element-wise AdamW 可以在任意连续
offset 切分；matrix optimizer、row-wise state 或 block quantization 却可能要求一个原子 block 由同一 owner
持有。若 shard boundary 切穿 block，系统只能 padding、copy、gather 或改变算法。因而更一般的 placement contract 是：

```text
global tensor identity
+ indivisible row/block granularity
+ per-rank ragged ownership
+ planned padding/reorder metadata
+ persistent buffer and stream lifetime
+ checkpoint round-trip mapping
```

ragged placement 可以减少无意义 padding/copy，却新增近似 layout planning、granularity cliff、root imbalance、
pointer lifetime 和 checkpoint compatibility。规则 shape、普通 optimizer 或上游互操作优先时，均匀 FSDP shard
仍更简单。veScale-FSDP 为结构感知 shard planner 与 persistent buffer 提供了作者实验；这些实验不证明
所有模型、拓扑与 workload 的通用 production 收益，也不证明 zero-copy 没有 lifecycle 成本。

另一条分支不要求执行kernel的参数布局与optimizer的更新单元共用边界。可以让按head独立更新的矩阵保留逻辑身份，而forward一次消费完整packed projection；runtime weight/gradient视图与update tensors通过显式变换连接，只有root分配storage，兼容子对象以offset views共享它。Shard映射继续记录各片段的逻辑位置，并按声明operand汇聚所需片段；例如per-head Muon矩阵阶段只交换中间量，main weights/momentum保持分片。[受限分离设计](https://arxiv.org/html/2611.16467v1#S3)因此以view、变换和更新阶段调度换取布局自由，不是任意optimizer都能零成本拆开。Scale relayout仍要执行，direct gradient write的首次写入必须覆盖全部目标区（含零贡献），后续贡献才可累加；异步通信/共享buffer又必须等producer完成和旧消费者退出。原实现专用copy-engine/RMA路径不支持CUDA Graph replay，且小负载下可比SM通信更慢；形状/单位、梯度完整性或生命周期无法验证时，保留普通均匀分片、显式packing和同步更新，不由“zero-copy”签发更新等价或净加速。<!-- source-family:SF-2026-ARXIV-2611-16467 -->

### Shard Ownership 与同步粒度可以分别选择

每个 rank 在同一层执行 collective，适合样本长度与计算量接近、拓扑优化可充分利用的训练；长尾 sequence 的后训练则可能在每层、每个 microbatch 重复等待最慢 rank。参数、梯度和 optimizer state 仍可保持 FSDP 式分片，却把取参数与归还梯度拆成按需点对点操作：worker 向 shard owner 读取参数，将梯度发送给相应 owner 累加；同一 GPU 可以同时承担 worker 与 owner。这里改变的是通信推进方式，不是 state ownership，也不是重新发明 parameter server。

按需推进要求接收端不必与发送端同时进入同一个 collective。ODC 的实验实现用节点内 CUDA IPC、节点间 NVSHMEM/RDMA 取参数，并用轻量 daemon 累加梯度；它仍在整个 minibatch 梯度完成后同步更新，不允许各 worker 独立提交不同版本的模型。因此 asynchronous communication progress 不等于 asynchronous optimization。这个边界让 runtime 先平衡整个 minibatch 的计算量，再在每个 worker 内按显存容量打包 microbatch，而不要求每对 microbatch 都同样昂贵；长 sequence 的 memory 与 compute 增长不同，局部 packing 无法总是同时平衡两者。

代价同样来自通信边界的改变：该实现的跨节点点对点 primitive 带宽低于 NCCL collective，失去了部分分层拓扑优化。长 context 可用计算重叠隐藏它，短 microbatch 却可能重新受通信限制；把 parameter/gradient 分片限制在节点内、只让 optimizer state 跨节点分片可减少此压力，但增加每节点常驻状态。均匀负载或通信占主导时，普通 collective 仍是更简单的基线。这一分支只支持保留 minibatch barrier 下的负载均衡选择，不证明 rollout 端到端加速，也不把弹性、容错或异步 SGD 的未来设想当成已实现能力。

<!-- source-family:SF-2026-ARXIV-2601-19362 -->

点对点交接状态不一定保留同步更新语义。[Cyclic DP 的 ZeRO-DP 映射](https://arxiv.org/html/2403.08837v1#S4.SS4)错开各副本的微批，同一时片每个 stage 只由一个 GPU 计算，状态只交给下一位消费者，不必同时发给所有副本。[其更新规则](https://arxiv.org/html/2403.08837v1#S3.SS2)中，CDP-v1 用前一版完整权重求本步使用的梯度；CDP-v2 按既定顺序让后续微批对已更新并交接的 stage 使用当前版本，其余仍用前一版。两者都不等价于在当前完整权重上求梯度的同步 DP。[视觉模型的延迟梯度模拟与激活估算](https://arxiv.org/html/2403.08837v1#S5)显示，CDP-v1 初期训练损失更高；激活峰值来自单次前后向测量后的时序外推，不是多机 LLM 实测。验收应分别核对各 stage 实际消费的参数版本、激活峰值和完整步耗时，并以相同质量目标比较训练结果；不能接受梯度滞后时，保留同步分片路径。<!-- source-family:SF-2024-ARXIV-2403-08837 -->

## FSDP 与 ZeRO 的关系

ZeRO 是消除 DP model-state redundancy 的分阶段思想；FSDP 是围绕 fully sharded parameters/gradients/optimizer states 组织 module lifecycle 的实现家族。

两者在机制上高度相关，但 API、flattening、prefetch、state-dict 和 mixed-precision policy 可能不同。不能简单写成：

```text
FSDP == one exact DeepSpeed ZeRO implementation
```

更稳定的知识树位置是：

```text
data-parallel state sharding
-> ZeRO stages / FSDP-style runtime
```

Tensor Parallel 则切 operator 本身。TP group 内共同执行一个 model shard，DP/FSDP group 再对等价 shards 做复制或状态分片；它们可以组合。

参数分片减少的是常驻副本，展开后的参数缓冲仍有自己的生存期。FSDP 可在通信 stream 为下一组参数分配 AllGather 输出缓冲，同时让计算 stream 消费当前参数。如果 CPU 提交过快，旧缓冲尚未被最后一个计算 kernel 用完就要为下一次集合通信另找空间；即使活跃参数总量放得下，缓存分配器也可能因不能及时复用而触发阻塞式重试。[FSDP 的受限对照](https://arxiv.org/html/2304.11277v1#S5.SS3)通过让 CPU 等待来限制在途 AllGather，为缓冲复用留出时间，又保留预取与计算重叠。限流不一定划算：受测 DeepViT 略慢，RegNet 未提速。应同时检查分配重试数、活跃与保留显存峰值、等待参数到达的时间和整步耗时；若并无此类重试而参数到达已卡住计算，就应保留原预取或重新安排提交时序，不能从常驻字节数推断净加速。<!-- source-family:SF-2023-ARXIV-2304-11277 -->

## Offload 把状态放到更慢层级

ZeRO-Offload / ZeRO-Infinity 可以把 optimizer、parameters 或相关计算移向 CPU/NVMe：

```text
GPU capacity pressure
-> host / storage capacity
-> PCIe, CPU memory, CPU compute, NVMe IO pressure
```

Offload 是否有效取决于：

- State reuse distance。
- Prefetch 是否及时。
- Pinned host memory 与 NUMA placement。
- CPU optimizer throughput。
- PCIe/NVLink-C2C 和 NVMe bandwidth。

目标不是移出最多 bytes，而是在不让 GPU 等待的前提下，把 cold state 放到更大层级。

Host容量再次不足时，也不能把CXL扩展内存当作与本地DRAM等价的统一池。CPU更新反复读取的FP32参数、梯度与optimizer moments，和供GPU搬运的低精度参数/梯度副本、activation checkpoints，是不同工作集：前者可优先留本地DRAM，后者在DMA能覆盖访问费用时放入CXL。单GPU的连续大copy接近DRAM带宽，不证明多GPU仍成立；多张GPU同时读取同一AIC，会争用该卡到host的PCIe链路。将每个GPU的传输数据条带化到多张AIC，可分散这条瓶颈；若optimizer也溢出DRAM，则需重新计入CPU对慢层的更新费用，而不是只扩大总容量。[受限长上下文微调对照](https://arxiv.org/html/2507.03305v1#S4)支持按访问角色分层与多AIC条带这条分支，但单AIC的12B结果仍低于DRAM基线，单双AIC还更换了卡型，不能把全部差额只归因于卡数或宣布普遍零损失。NUMA绑定、pinned注册、精度副本及转换同步、共享链路与整步更新都应共同计费；拓扑或工作集不适配时，保留本地DRAM、较小batch/context、普通offload或多GPU分片，不由更多host字节批准同吞吐与训练质量。

状态放置还应把转换算子和更新尾部一起纳入关键路径，而不只比较传输bytes：CPU先转低精度虽可少搬数据，却可能被CPU转换及临时buffer拖慢；带宽与GPU余量足够时，保较宽dtype搬运、由GPU完成转换反而可能更快。[紧耦合CPU–GPU的受限训练分支](https://arxiv.org/html/2509.21271v1#S4)还把最后若干gradient bucket及其optimizer更新留在GPU，用一部分HBM换取尾部CPU更新与往返能被其余计算覆盖的机会；bucket数、shape、链路方向带宽和可用驻留容量须共同画像，不能把全部optimizer永远移CPU或最少bytes视为最短step。更新资格仍独立于放置：全局norm/NaN检查未完成时，已消费暂定weights的后续forward也只是暂定；验证失败不仅要修weight，还须核optimizer moments/step及依赖的activation或重算，局部loss相近不证明完整rollback等价。Profile、转换/临时存储、所有搬运、CPU/GPU更新与失败废弃/恢复和数值质量回归都计费；链路、容量、全局验证或状态恢复不足时，保留普通同步offload、较小工作集、HBM驻留或多GPU分片，不由更多overlap批准训练语义。

<!-- source-family:SF-2025-ARXIV-2509-21271 -->

同一个 optimizer iteration 内，部分仍在主存的状态也可以临时交给 GPU 更新。除了常驻 GPU 的子组，[Deep Optimizer States v1 §4](https://arxiv.org/html/2410.21316v1#S4)按 CPU 与 GPU 的更新速率、双向传输和转换费用估算实例中的交错比例。对选中的子组用激活释放后的空间留梯度，分批预取 FP32 参数和两份矩，完成后回写；CPU 同时消费别的子组。预取与回写的临时槽依旧占 HBM，必须确认所用梯度、状态版本与上一更新一致，才能交回下一轮。与只按驻留位置更新不同，这条路径移动的是本轮计算位置，与延后部分参数更新也是不同取舍。显存余量、链路并发或更新速率达不到画像时，保留已验证的静态放置与完整更新。<!-- source-family:SF-2024-ARXIV-2410-21316 -->

若把同一步的所有更新都做完才进入下一步，即使按层重叠，CPU optimizer 与 PCIe 往返也可能长到盖不住。另一种选择不是只挪走最后几个 bucket，而是允许同一层的参数以不同频率更新。[ZenFlow v1](https://arxiv.org/html/2505.12242v1#S3)仍用完整权重做前向和反向：GPU 每步就地更新少量被选中的通道，其他通道的梯度送到 CPU 累积，不直接丢弃；主机用双缓冲隔开正在更新的那批梯度与新到的梯度，再把完成的参数送回 GPU。分布式选择可以先由各 rank 汇报每通道的局部平方和，再合并得到通道范数；选择结果稳定时可跨步复用索引，不必每步收齐原梯度矩阵。这里以参数版本滞后换取少做一部分主机更新和参数回传，不是同步 AdamW 的等价实现。选择失准、更新间隔过长或 CPU 落后时，应重新验收收敛和整步时间，不能仅凭局部重叠宣称消除等待；该论文的有界滞后分析与 GLUE 微调对照也不认证通用预训练。不能承受版本滞后时，保留同步 offload。<!-- source-family:SF-2025-ARXIV-2505-12242 -->

Offload 还可以在训练框架外改变 page 的 placement，而不替换 optimizer 或 shard owner。支持 UVM 的平台上，user-space shim 可把被拦截的 device allocation 转为 managed memory：一条政策从 warm-up 的 kernel/migration 关联合并地址区间，再在对应 launch 前预取；另一条根据迭代 phase 估计建立 GPU 对 host pages 的访问映射，让部分 spilled state 直接经 CPU–GPU 链路访问，减少反复迁入/驱逐。它扩大容量与执行配置空间，却仍支付 host memory、PCIe access、profiling 和映射维护，并不删除通信、训练状态身份或正确性责任。<!-- source-family:SF-2026-ARXIV-2610-07593 -->

这种较透明的路径也缺少框架的 tensor/reuse 语义：migration history 不是真实访问频率，kernel-count midpoint 只是 phase heuristic，prefetch 与 zero-copy 并非已验证的联合最优。[受测 scale-in](https://arxiv.org/html/2610.07593v1)减少通信参与者，却把更多状态压到 host；保留 per-GPU efficiency 不等于保留 job 总吞吐，比较粗粒度 offload 时还须区分 CPU 中实际 bytes。并行度、精度、batch、recompute 与网络改变后，应重验整步时间、内存峰值与训练结果；profile 失配、host/link 不足或 API 路径无法覆盖时，保留框架显式 offload、HBM 驻留或原 scale-out，不把地址透明性签成性能与语义保证。

直接读取host还可以由层的前向与反向需要分别决定，而不是只按一个phase切换所有page：一层可先搬到HBM再计算、全程由GPU读取mapped host，或前向直读host后趁链路空隙搬到HBM用于反向。Logical tensor与底层storage分离，让后一模式切换访问位置；选定梯度也可直接写host，省去HBM梯度buffer但仍支付链路写入。[MemFerry的有限对照](https://arxiv.org/html/2610.09657v1)支持这种逐层计算/驻留/写址分工，不保证profile规划全局最优、autograd兼容或训练质量等价。消费前同步、storage寿命和CPU更新版本仍须分别验收；V100低带宽下全梯度直写反而更慢，DeepSpeed梯度buffer的重建差异也不能归入DHA本身。Profile、注册host、所有搬运与CPU更新、额外辅助设备及恢复/质量回归都计费；链路、计划或状态身份失配时回显式HBM搬入、普通offload或原scale-out，不由更低显存签发整步性能与训练正确性。<!-- source-family:SF-2026-ARXIV-2610-09657 -->

当 SSD 到主机的层状态被反复搬运，梯度累积的循环顺序也能换取带宽：逐个 microbatch 走完整模型保留了简洁的激活生命周期；先在同一层走完所有 microbatch，则能复用一次加载的参数并留住该层累积梯度，却要保存各 microbatch 跨层的 activation checkpoints。若每层参数流量确实压过新增激活流量，可再将部分上一轮 optimizer 更新与下一轮其他层的前向重叠，前提是延迟梯度装得进已过最后一次读取的主机旧参数与激活缓冲，而且该层自己的前向消费的是更新完整的同一代参数。全局范数裁剪、overflow 或其他更新条件若尚未确认，就必须等全局结果，不能用调度重叠改变更新资格。[GreedySnake 的受限对照](https://arxiv.org/html/2512.17570v1#S4.SS4)显示延迟更新可用较小累积 batch 达到饱和，并不提高两个配置的共同饱和值，也不授予位级等价。长序列、慢盘竞争、主机缓冲不足或恢复边界无法核实时，保原 microbatch 调度、同步更新或让热点训练状态驻留。

当逐 worker 的 CPU 与 NVMe 都要为训练状态供给带宽，另一种放置是让共享的外置节点持有并更新完整参数与 optimizer state。[LuWu 的受限原型](https://arxiv.org/html/2409.00918v1#S3.SS3)从该节点的 SSD 读出各层参数并按需发给 GPU，反向阶段同时接收聚合梯度，读取旧状态、在 CPU 更新并写回。GPU 保留当前计算所需参数。专用 NIC 与交换机负责搬运和聚合，外置 CPU 负责 optimizer 更新。集中放置将 SSD 吞吐、参数版本切换、checkpoint 一致性和节点失效纳入共享状态预算。作者在八 worker 的 A100 40GB 集群上使用 FPGA NIC 与可编程交换机跑 OPT，对大模型缩减 SSD 数量后已出现 I/O 瓶颈，更大拓扑的扩展仍待验证。共享节点或恢复协议到不了目标预算时，保留按 worker 分片和本地 offload。<!-- source-family:SF-2024-ARXIV-2409-00918 -->

### Full Host Cache 用容量换跨节点 Communication

ZeRO/FSDP 在每次需要完整参数时通过 inter-node collective 重建 working set，在网络带宽充足、host memory 受限时最合理；若每个节点都有足够 DRAM 而跨节点链路成为瓶颈，可以让每个节点的 host memory 缓存完整参数，在节点内按 layer/operation 将 active shard stream 到 GPU。这样以 host capacity 与 PCIe traffic 换掉重复的 inter-node parameter collective：host cache 拥有完整 parameter generation，GPU 只拥有当前 working set，optimizer/gradient ownership 仍按并行计划提交，prefetch 不能让未完成的新版本提前可见。

以两个节点各负责更新半份参数为例。第 s 步开始时，两端主存都有同一版 `(A_s,B_s)`。若各自更新完就只预取本机内容，下一步读到的分别是 `(A_{s+1},B_s)` 和 `(A_s,B_{s+1})`，都不等于完整的新模型。因而必须让更新过的分片到达需要它们的缓存，或失效后按需重取。缓存能省的是同一版本在有效期内被多次读取时的重复取参；**仍欠一次版本传播**。若每次刚取来就换版，应把刷新成本一起算进是否值得保留整份副本。

完整 host cache 增加每节点内存、NUMA/pinned-buffer、CPU-GPU copy 与 cache coherence 成本；参数更新、恢复或 world-size 改变时，任一节点的 stale copy 都可能污染训练。网络较快、DRAM 不足或模型可完全驻留 HBM 时，普通 ZeRO/FSDP 仍更简单。`arXiv:2602.06499v1` 的 exact-v1 只支持 FCDP 在 4×8 A40、100Gbps EDR、所披露 FP16/FP32 与 DeepSpeed 配置下的 full host cache、prefetch 和作者结果，不证明不同拓扑、模型、optimizer 或 failure recovery 下的普遍优势。

<!-- source-family:SF-2026-ARXIV-2602-06499 -->

### 从 GPU-resident Shard 到 CPU-authoritative Layer Stream

ZeRO/FSDP 假设 state 分片后各 rank 的 active working set 能进入 accelerator；当总权重、gradient 与 optimizer
state 远超 HBM、但单层 working set 可容纳时，还可以让 CPU store 成为 authoritative state，每层执行前预取
临时 GPU cache，执行后把 gradient/update 归还 CPU：

```text
CPU master parameters + gradients + optimizer state
→ prefetch one/few layer working sets
→ GPU forward/backward
→ return gradient / apply CPU update
→ evict transient layer cache
```

这条流式路径还需要把“已预取”细化成可检查的buffer生命周期。层执行模板不能永久绑定一组驻留GPU权重指针，而是在Weights-Ready之后绑定当前working set；Backward-Done表示梯度已可搬回CPU，Buffer-Free则必须等相关offload排空后才允许复用。同一ping-pong槽位若在D2H完成前被下一层覆盖，forward可能正常，CPU optimizer却消费了错误梯度。H2D、compute、D2H分流和有界pinned staging slabs减少互相等待，但不是把整模型pin住，也不是删除这些依赖。

层流式执行还可以让 GPU cache unit 预分配复用，并让 CPU 的梯度接收与 FP32→低精度转换 buffer 按层共享：省去的是多层同时保留的中间副本，不是 FP32 master parameters、optimizer state 或当前层的存储。共享槽位仍须等搬运与 CPU 消费完成才可复用；当 host 容量也不足时，activation 和 optimizer state 可以进入 NVMe，而将下一层关键参数预取留在 host—GPU 路径，避免更慢存储落到每层计算的关键依赖上。该选择会新增 pinned memory、CPU 更新、activation 重算和 I/O 费用；只有当前计算能覆盖这些延迟才隐藏成本，较小 batch 或带宽不足时仍会等待。有限合成负载中更多 NVMe 容量伴随吞吐退步，不能以最大可训练模型或 GPU 利用率批准质量与恢复语义；应共同验收整步时间、状态版本和训练结果，必要时回到普通 offload、HBM 驻留或多 GPU ZeRO。<!-- source-family:SF-2026-ARXIV-2603-16428 -->

因此overlap只在计算足以覆盖搬运时隐藏延迟；PCIe或CPU更新成为瓶颈时仍会串行等待。事件、layer绑定、gradient accumulation和CPU update版本须一并进入checkpoint一致性边界。这是[流式训练实现](https://arxiv.org/html/2604.05091v1)对前述容量分支的具体落实，不改变ZeRO的状态owner，也不把H200 PCIe与GH200 C2C看成同一传输条件。<!-- source-family:SF-2026-ARXIV-2604-05091 -->

当状态块和激活都能跨层级放置时，两条路径要共享一份显存预算。[ProTrain](https://arxiv.org/html/2406.08334v1#S3)先采样传输与算子时间及各块激活驻留，再在容量约束下同时选择常驻状态块和复用缓冲的数量，以及哪些激活块换出、哪些在反向重算。少留一些常驻权重才能给反向取回的激活让路，增大缓冲也只有带宽和计算能重叠时才有收益。作者在四张 RTX 3090 上对照预测峰值与 CUDA 已分配内存，较大的 batch 仍有预测偏差。实际配置应为临时张量、分配器保留和未覆盖负载留出余量，并以全步峰值和等待复测，估计误差较大时保留已验证的放置。 <!-- source-family:SF-2024-ARXIV-2406-08334 -->

这是容量优先的 offload extreme，不是 ZeRO 的普遍后继。它以 PCIe traffic、CPU memory bandwidth、optimizer
latency、pinned-buffer pressure 和更长 step time 换取单卡容量；checkpoint 必须在 CPU update、next-layer prefetch
与 model-version commit 之间定义一致边界。NVMe offload 可继续扩大容量但增加更深 pipeline；多 GPU ZeRO 在
吞吐、训练时限或网络资源可用时仍合理。

MegaTrain 的作者结果只证明该 layer streaming 在披露模型/硬件/batch contract 下可运行；冲突的 ablation/context
数字、缺少 recovery/SLO/cost contract 与后续代码漂移使其保持 Experimental，不外推“单 GPU 更优”。

## ZeRO++ 移动 Communication 瓶颈

当 state sharding 解决显存，collective 可能成为主瓶颈。ZeRO++ 研究量化通信与分层 partition 等路径，尝试减少跨节点流量。

通信压缩可能引入额外 quantize/dequantize compute、数值误差和 topology assumptions。论文性能数字必须绑定模型、网络和并行配置，不能作为任意集群承诺。

[ZeRO++ v1](https://arxiv.org/html/2306.10209v1#S3)并不对三次通信做同一种压缩：前向参数按块量化后 all-gather，反向从次级参数分片收集，以额外驻留换较近的通信域；梯度采用分层 all-to-all，在节点内恢复精度归约后再量化进行跨节点交换。低位传输没有取消梯度归约，也不是低位 optimizer state。设计时应分别核算网络字节、次级分片的显存和量化算子成本，并独立验证收敛；论文的 384 张 V100 吞吐与 350M 模型收敛是不同对照，后者在三项同开时仍有终点差。显存、拓扑或数值不合时，可以只启用其中一项，或保留原 ZeRO-3 的 collective。<!-- source-family:SF-2023-ARXIV-2306-10209 -->

若同一节点内的链路也有明显快慢，前面 HSDP 的分组还可按状态进一步拆开。[Frontier 上的 ZeRO-topo](https://arxiv.org/html/2501.04266v1#S5)让每张 MI250X 的两个 GCD 分摊常驻的 FP16 主权重，前向用量化 AllGather，通信限定在这对 GCD 内。反向从量化的第二副本收集：副本也在双 GCD 内分片，反向通信更近；改为节点内八个 GCD 分片，则减少该副本的每进程驻留，但扩大反向收集域。梯度先在节点内做 ReduceScatter，随后同一梯度分片仍须跨节点归并；该实现仍按整个数据并行组分片优化器状态，更新权重后还要在优化器分片组收集新版本。这里移近的是每个 micro-batch 的主要通信，不是取消参数提交前后的跨节点同步。

固定的小分片域也意味着扩节点不能继续降低每个 GCD 的主权重驻留。作者在 Frontier 的 GPT-NeoX 10B/20B 实验中验证了这项拓扑取舍，但有限的 loss 曲线不证明完整收敛等价，也未验证其他拓扑。如果模型状态放不进较小域，额外驻留限制了可用 batch，或跨节点收尾重新成为瓶颈，仍应比较更广分片的 ZeRO-3 或较简单的 ZeRO++；同一互联上的收益不能沿用到另一层带宽结构。<!-- source-family:SF-2025-ARXIV-2501-04266 -->

若不能接受量化误差，另一条分支是利用参数在相邻更新间的位模式冗余，只传变化部分并编码其余字段。但当发送端依赖 hash cache、接收端依赖 exponent cache 和变化 bitmap 时，“无损”不仅取决于编码器，还取决于双方缓存是否对应同一代张量；有限 hash 的碰撞假设也不能替代确定性的相等检查。系统因此需要声明缓存重建、失配检测与全量回退策略，并把编码、缓存显存和同步成本计入 collective；这些是恢复设计要求，不代表已有有限训练测试验证了故障恢复。变化广泛、网络不再主导或缓存身份难以维持时，无状态传输仍是更简单的基线。

## Checkpoint 是 State Sharding 的正确性部分

每个 rank 只有局部 shards 时，单 rank `state_dict` 不是完整 checkpoint。系统必须保存：

- Global tensor metadata 与 shard offsets。
- Optimizer parameter ownership。
- DP/TP/PP 等 process-group layout。
- Step、scheduler、RNG 与 data cursor。

Same-world-size resume 只是最低门槛。生产平台还可能需要 DP degree 改变后的 optimizer reshard、weights consolidation 和 runtime artifact conversion。

如果训练可运行却无法可靠恢复，state sharding 仍未完成系统闭环。例如把上面甲、乙的两个坐标改交给一张卡，要按坐标同时拼回参数和各自的一、二阶历史。只把两份历史的位置互换，加载后的前向仍能完全对齐。恢复测试因此还要固定下一批输入，比较更新后的坐标；测试梯度与历史若碰巧对称，就换成能暴露错位的一组。

## 工程选择与验证

选择 stage 前先做 memory breakdown：

```text
optimizer dominant -> consider Stage 1
gradient also large -> consider Stage 2
parameters cannot reside -> consider Stage 3 / TP
activations dominant -> recompute / sequence strategies
```

验证至少包括：

- Estimated vs measured model-state/peak memory。
- AllGather/ReduceScatter bytes、duration 与 overlap。
- Prefetch stalls 和 bucket occupancy。
- Short-run loss equivalence with unsharded reference。
- Checkpoint commit、resume 与 reshard。
- OOM/retry 后 state consistency。

## 本章在知识树中的位置

```text
Data Parallel state redundancy
-> optimizer / gradient / parameter sharding
-> ZeRO Stage 1 / 2 / 3
-> offload / communication optimization
-> DeepSpeed / FSDP runtime
-> distributed checkpoint
```

第 36 章定义 state sharding 的位置，本章解释 state lifecycle；第 40 章把它放进多维并行组合，第 41 章再讨论 DeepSpeed runtime policy。

在 Memory 横线上，本章减少长期驻留的 training model-state replicas；第 45 章以后处理的是 request KV、block mapping 与 inference HBM budget。两者都使用 sharding、gather、locality 等原则，却服务不同 identity、lifetime 和 correctness contract。

## 自检问题

1. 标准 DP 的 model-state memory 由哪些项组成？
2. ZeRO Stage 1、2、3 分别新增分片什么？
3. 1B 参数、8 ranks 示例怎样得到 5.5/3.75/2 GB？
4. Stage 3 为什么需要 module-level parameter lifecycle？
5. 更高 stage 为什么可能降低吞吐？
6. ZeRO 为什么不能直接解决 activation-dominant OOM？
7. Bucket size 在哪些目标间折中？
8. FSDP 与 ZeRO 应怎样放在同一机制树中？
9. Offload 把显存问题转成哪些系统瓶颈？
10. 为什么 distributed checkpoint 是 state sharding 的正确性要求？

## 小结

ZeRO 逐步分片 optimizer states、gradients 和 parameters，消除标准 DP 的冗余副本。Stage 提升带来更大的 model-state savings，也让 gather、prefetch、reshard 和 checkpoint 更深入执行路径。

它不是通用 OOM 开关。Activation、workspace、network、offload 层级和恢复语义必须分别建模。正确 ZeRO 配置应从 memory breakdown 出发，并用通信、吞吐、数值与 restore 共同验证。

分片的正确性先绑定参数坐标。只有属于同一模型 shard、同一次更新的相应 ranks 才能共同分担这份状态；[第40章](./40-megatron.md)要把它和 TP 坐标、PP stage、批次及硬件拓扑放到同一个计划里。

## Review notes

- `SF-2024-ARXIV-2403-08837`：HAL v1 在 2024-03-13 先公开，arXiv exact-v1 §§3.2、4.4、5 同族。只采点对点交接与延迟梯度的联合条件，区别于 ODC 通信异步但优化同步；激活估算、视觉任务限制及初期优化反例保留。[2024-W11 证据与验收](../../papers/2024/weekly/2024-W11/README.md)。

- `SF-2025-ARXIV-2507-03305` — Daily2025-07-09窗July8；exact-v1 III～V/表II/图7～10，2+2+2=6，仅host内部工作集分层/AIC链路争用gap局部深入。H10080GB PCIe×2/Xeon6780E、单512GB与双256GB不同AIC；单GPU7B97～99%、单GPU12B88～96%、双GPU86～99%，均为单AIC相对DRAM的各负载范围，不采统一零损失或单独卡数因果。未核实现/训练质量复现，PRE/SAVE/自读/POST以本日实际记录为准。

- `SF-2025-ARXIV-2509-21271` — Socrates，Daily2025-09-27补Sep26；[SuperOffload exact-v1](https://arxiv.org/html/2509.21271v1) S3/4核心与5直接control/6及必要配置有限域，2+2+2=6。作者17→Helmholtz R18一次有限必要采用通过；仅casting执行位置/尾bucket状态放置与验证资格分责，保GH200 C2C非PCIe通用、STV缺完整失败依赖恢复不授exactness、batch/GA/checkpoint与质量预算混杂、局部算术反侧及全费。未核实现/全部像素或复现。作者45原三项经Helmholtz R40整体纯PRE，root本轮fresh独立窄授；原稿真实保存并完整自读新增/直接两侧binding及本人注，Helmholtz R45本项唯一actualPOST通过，I9生效且指定窄位释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- Daily `2025-05-01` 补查：`SF-2025-ARXIV-2504-20437`，[GaLore2 v1](https://arxiv.org/html/2504.20437v1) §3～7、Appendix A/C、Tables1～7，2+2+2=6；采用直接梯度谱投影、刷新与完整权重更新的分支，和 activation-basis/ZeRO 分开。非方阵原记号、任意 FSDP shard/accumulation/clipping、恢复正确性及全生命周期收益未闭合；未核代码或复现。root 必要原证与当前章节/邻接比较后保存，Newton §31 已实际检查新正文、完整前后与本注并通过；root 已接纳，不据此授日报完成。

- Daily `2026-10-08`：`SF-2026-ARXIV-2610-07593`，[TRANSIT v1](https://arxiv.org/html/2610.07593v1) §3.3–4.2/5；UVM shim的prefetch与zero-copy两政策分开，migration非reuse，midpoint为heuristic。H100/host2TB/PCIe4或5/有限链路、精度与offloaded bytes混杂保留；per-GPU效率非job总吞吐，cluster部分模拟，质量与任意API兼容未证。

- `SF-2026-ARXIV-2602-22437` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22437v1) §3–6与必要 block-optimizer/padding 消融。2+2+3=7，现有原子 block、ragged placement、近似规划与生命周期/fallback 已覆盖，不重复扩写；仅删除未核 artifact 断言，改为作者实验不授通用 production 收益，不否认其工业部署经历。root 原源/actual owner Existing 与窄纠正 PRE 通过；实际纠正正文、邻接与自身末注经 root 非作者 POST 通过，窄锁释放。未核 artifact/复现，不授日级完成。

- `SF-2026-ARXIV-2601-19362`，Status: Experimental：[ODC exact-v1](https://arxiv.org/html/2601.19362v1) §2–4、§5.1–5.4及§6.1–6.2支持按需 parameter gather/gradient scatter-accumulate、minibatch barrier 和 LB-Mini 分支。作者 LongAlign/SWE-Smith SFT、AIME GRPO 实验使用 R1-Distill-Qwen 1.5–32B、最多32×A100 80GB、NVSwitch及800Gbps/node RoCE；RL只统计训练，排除 rollout。SFT最高36%与RL最高10%不外推到任意负载；minibatch=1无收益、packing改善后差距缩小、跨节点 primitive 带宽低于 NCCL 均保留。必要原源与实际正文/相邻链路已由 root 独立复核通过，未运行实现或复现实验。

- `SF-2026-ARXIV-2604-09406`，Experimental：[exact-v1](https://arxiv.org/html/2604.09406v1) §3/Algorithm 1/§3.2、Tables 1–3、§4.3/5 支持在线 activation basis 与近似 moment transport 分支。受测 Llama-2 7B、Llama-3.2 1B 微调及 130M/350M C4 预训练；1B rank 32 的 GSM8K 23.78 低于 Adam 27.09，350M validation loss 也不是全面优于 LDAdam。未采用 peak-memory 倍率作为任意 hardware/batch/length 保证；未验证与 ZeRO 组合、distributed checkpoint restore 或全面训练加速。root 已完成必要原文与实际正文/相邻链路的写后独立复核，通过，本地实验未复现。

- [STQuant 2604.06836v1](https://arxiv.org/html/2604.06836v1)，Experimental；§3.2–3.5、Algorithm1、§4与Table4。采用按层/时间的gradient-statistics precision proposal及moment编码分工，不采用摘要的near-optimal/O(1)/万亿模型保证；Fisher/Hessian类比不是一般等式，算法与正文CV定义也需实现确认。作者内存统计不是全训练峰值，消融同时移动bit与PPL。

- [MegaTrain 2604.05091v1](https://arxiv.org/html/2604.05091v1)，Experimental；§3.1–3.4、§4及AppendixA。采用layer-template动态绑定、Weights-Ready/Backward-Done/Buffer-Free、有限host slab；不采用无条件隐藏搬运、跨互联普遍吞吐或未测试的故障恢复保证。

- `SF-2026-ARXIV-2604-00785`，Status: Experimental：[exact-v1 §3.2、Table 3](https://arxiv.org/html/2604.00785v1) 支持按 expert/non-expert 复制域选择 optimizer shard group；Aurora Intel PVC 的 optimizer-step 1.07–1.36× 与全步最高 1.19× 是作者特定模型/拓扑结果，不证明任意 EP/DP、checkpoint 恢复或跨硬件收益。

- `SF-2026-ARXIV-2609-04609`，CIERA，Status: Experimental：exact-v1 §2–4、Algorithm A 的双端缓存、字段编码和有限训练测试支持状态化无损通信分支；独立64-bit hash假设不是绝无碰撞证明，4/8/16卡实测与更大规模模拟分开。未采用普适加速数字，未验证失配/故障恢复；正文的重建与回退是设计要求。https://arxiv.org/html/2609.04609v1

- `SF-2026-ARXIV-2602-06499`（Status: Experimental）：exact-v1 支持 FCDP 的 per-node full host parameter cache、pinned NUMA-local buffers、dedicated CUDA stream 与作者 4×8 A40/100Gbps EDR 实验；不证明所有模型、网络、optimizer、精度或恢复路径上都优于 ZeRO/FSDP。https://arxiv.org/html/2602.06499v1

- MegaTrain（CPU-authoritative layer-streamed training；Status: Experimental）: https://arxiv.org/abs/2604.05091

本轮 Review 在既有 Stage 1/2/3 边界上补齐逐项 memory formula、1B/8-rank 小例子、parameter lifecycle、activation 非目标项、FSDP 关系、offload、ZeRO++ 与 checkpoint correctness。

- `SF-2026-ARXIV-2610-09657`，MemFerry，Experimental：supplement_20260311实际必要exact-v1 III-B/C、IV-B/C/D、V同步/存储与VI-A/C/D/E审阅，评分2+2+2=6；root必要Source及actual Ch39/邻接PRE通过，确认差额后深入这项层级FP/BP/梯度写址接口。仅采用有限profile规划和storage分离；慢写与buffer混杂近文，Alg记号/全局最优、训练质量等价、完整实现/恢复未授。root非写入者已实际顺读250–312完整局部/新增277及本人412注，回对有效必要源，actual POST通过；不预授本日完成。https://arxiv.org/html/2610.09657v1

- `SF-2026-ARXIV-2603-16428` — [SlideFormer exact-v1](https://arxiv.org/html/2603.16428v1) §2.3/3.1–3.3/Table1/4.1–4.6；层共享梯度/转换buffer与NVMe state分责，低batch隐藏失败、NVMe容量—吞吐退步及synthetic/基线loss与kernel混杂保留。host FP32 master与层版本不消失，GPU缓存复用须等搬运/消费；有限PC/服务器配置不授全硬件零offload费、训练质量/恢复正确性或生产SLO。未核代码或复现实验。

Primary-source / official documentation 校验入口：

- Samyam Rajbhandari et al., "ZeRO: Memory Optimizations Toward Training Trillion Parameter Models", 2019: https://arxiv.org/abs/1910.02054
  - 2019-10-04 是首版提交日，版本记录仅标 v1 撤回。通信推导依据 [v3（2020-05-13）§7.1–7.2.2](https://arxiv.org/pdf/1910.02054v3#page=13)：原文按模型参数个数 `Ψ` 比较普通 DP、分片优化器与梯度、再分片参数的 `2Ψ、2Ψ、3Ψ`。八卡 Ring 的 `7/8` 发送系数、精度变化、视图峰值和等待时间均为本书算例，非论文实测。
- DeepSpeed ZeRO tutorial: https://www.deepspeed.ai/tutorials/zero/
- Jie Ren et al., "ZeRO-Offload: Democratizing Billion-Scale Model Training", 2021: https://arxiv.org/abs/2101.06840
- Guanhua Wang et al., "ZeRO++: Extremely Efficient Collective Communication for Giant Model Training", 2023: https://arxiv.org/abs/2306.10209
- PyTorch FSDP documentation: https://docs.pytorch.org/docs/stable/fsdp.html
- veScale-FSDP（structure-aware ragged shard placement；Status: Experimental）:
  https://arxiv.org/abs/2602.22437

- `SF-2025-ARXIV-2510-09103` — Daily2025-10-14补Oct13；exact-v1§3.1/4/Alg1/5/T1–2/AppA2必要，2+1+2=5，分区momentum/平稳残差补偿具体gap深入。只渐近期望/同梯度EMA责任，不采有限步常数、全gradient无偏或总内存5%；保FP32状态/临时dense、LR/microbatch与全费。未核实现/图像全部像素或复现；必要关键支持/反侧及整体PRE、真实SAVE/fullselfread/POST只本日canonical真实层。

- `SF-2025-ARXIV-2510-09160` — Daily2025-10-14补Oct13；exact-v1§3.2–3.4/4/AppA1–3/B1–2/C必要，2+1+2=5，联合weight/activation与完整forward分责gap深入。v1确有TinyLlama BoolQ最后1–5层，未用后版倒填；保A4500/Pi5、rank候选/gradient误差非LM-PPL、低epsilon退步、单Pets三seed与全部分解费，不采完整梯度/全局rank最优或整机倍率。未核实现或复现；实际PRE/SAVE/fullselfread/POST仅本日canonical真实层。

- `SF-2025-ARXIV-2510-20111` — Copernicus，Daily2025-10-25补Oct24BJT；exact-v1 §4–6，2+2+3=7。只三类state独立owner域与专用异步buffer生命周期取舍；保印字节/分片符号矛盾、定制64GB BF16卡/RoCE、局部消融与全费，不采冲突配置recipe、无内存开销/数值等价或普遍净速。未核代码/复现；整体PRE/真实SAVE/完整自读/sole actualPOST仅本日canonical实际后到层，本注不预签。

- `SF-2026-ARXIV-2607-05872` — Daily2026-07-09补Jul08；2+3+2=7，exact-v1 S2–8及必要A/C/E/F，仅samecheckpoint basis复测-v状态坐标资格差额深入。保principalangle非任意frame/signonly、有效overlap非逐根识别、finitebudget非不可能、isotropicMMSE残差、LDAdam+errorfeedback混杂及短程/backend反侧/全费；未采Haarblind下界/无穷断言/通用β或净速，未核实现/复现。PRE/root窄位/SAVE/actualPOST以后到真实层为准。
