# 第35章 Checkpoint

**Knowledge Tree:** Part IV Training System：模型能力如何产生
**Stable Knowledge Node ID:** `TRAIN-CHECKPOINT`
**Legacy Chapter:** Ch31
**Status:** 本版定稿

**Roadmap Intent:** 模型权重、优化器状态、训练恢复与版本管理。

## 本章要回答的问题

[第 34 章](./34-dpo.md)用 policy、reference 和 preference pairs 定义了怎样更新模型，但一个 loss 并没有定义怎样在中断后继续同一次训练。沿着前面 pretraining、SFT 和 RL 的路径往下看，更新目标可以不同，系统都必须回答同一个问题：某次更新之后，哪些状态已经共同生效，又怎样把这个事实交给下一次执行？

一个训练 job 运行数周、跨越数百张 GPU 时，保存一份模型权重为什么不足以恢复训练？Checkpoint 需要形成怎样的一致状态？分片、异步保存、world-size 变化与格式转换怎样影响正确性？模型文件什么时候才真正成为可发布资产？

本章的核心判断是：**Training Checkpoint 是训练状态在某个逻辑 step 上的一致、可验证、可恢复事务，而不是若干 tensor 文件的集合。**它必须同时描述参数、优化器、随机性、数据进度、并行布局和配置；缺少任一关键状态，都可能让“恢复成功”只剩进程启动成功。

本章使用 `P` 表示参数量，`s` 表示逻辑 optimizer step，`N` 表示 distributed world size，`I` 表示 checkpoint interval，`T_r` 表示恢复后继续训练的 step。

沿用仓库放行任务。若中断发生在第 40 次更新保存时，需要先问是「保留最新能评分的模型」，还是「从第 40 步提交后的游标读原计划的下一批，并用该步优化器状态执行第 41 次更新」。两种目标可以拥有相同的已保存权重，却不能互用完成标准。

## 为什么只保存 Weights 不够

先看最简单也很合理的方案：保存模型权重，重新构造网络后加载。若消费者只做推理，或者明确要以这份权重启动一次新的 fine-tuning，这正是所需的起点；既不必搬运 Adam 历史，也不必继承旧数据进度。问题不是文件太少，而是把“从这里开始一项新任务”误当成“继续原来的下一步”。

假设训练在 step `s` 中断，只保存了模型参数 `theta_s`。重新启动后还缺少：

- Adam moments 或其他 optimizer states。
- Learning-rate scheduler position。
- Gradient scaler 与 overflow history。
- Random-number-generator states。
- Data sampler、shard 与 cursor。
- Gradient accumulation / micro-batch phase。
- Parallel sharding metadata。
- Model、tokenizer、data 和 code configuration。

若重新初始化 optimizer，恢复后的下一步不是原 trajectory 的 `s+1`，而是以旧参数开始的一条新优化轨迹。它可能仍能训练，却不能称为精确 resume。

以 Adam 的一阶历史为例，令 `m_s` 为已保存的一阶 moment，`beta_1` 为历史衰减系数，`g_{s+1}` 为下一梯度；下一次更新先计算 $m_{s+1}=\beta_1 m_s+(1-\beta_1)g_{s+1}$，再与二阶历史、bias correction 和学习率共同决定参数位移。两份相同的 `theta_s` 即使遇到同一 `g_{s+1}`，只要 `m_s` 不同，下一步也可以不同。例如令 `β₁=0.9`，下一梯度都是 `−1`。保留 `m_s=0.2` 得 `0.08`，重置为零则得 `−0.1`。在没有额外衰减、学习率与分母为正时，连这个坐标是增是减都反过来了；加载后先做一次前向看不出这个差别。Checkpoint 因而要保存决定后续状态转移的输入，而不只是当前模型函数的输出载体。

所以必须区分：

```text
weights-only checkpoint  initialize inference or new fine-tuning
resumable checkpoint     continue the same training trajectory
deployment artifact      runtime-ready converted model
```

三个对象可能共享 tensors，但完成标准不同。

## 一个完整训练状态清单

从上述下一步反推，参数只回答“当前算什么”，optimizer 和 schedule 回答“下一步怎样改”，data/RNG 回答“下一步看到什么”，execution/identity 回答“由谁、按哪份实现解释这些状态”。这就是清单需要跨越多个组件的原因，而不是为了把所有 Python 对象都序列化。

可恢复 checkpoint 通常包括：

```text
model:
  parameters / buffers

optimizer:
  first and second moments
  master weights if used
  parameter-group metadata

schedule and numerics:
  optimizer step
  learning-rate scheduler
  gradient scaler

randomness and data:
  CPU/GPU RNG states
  sampler epoch / shard / cursor
  data-mixture state

execution:
  DP/TP/PP/CP/EP degrees
  sharding layout
  micro-batch / accumulation state

identity:
  model config
  tokenizer / chat template
  dataset manifest
  code and runtime versions
```

并非每种算法都需要全部字段。例如 weights-only SFT export 不需要 optimizer；LoRA adapter 可以只保存 adapter weights。但 artifact 必须明确自己承诺的是 resume、warm start 还是 deployment。

## Checkpoint Size 为什么远大于模型文件

完整状态首先带来容量压力。以 mixed-precision Adam 为例，假设训练运行态为每个参数维护：

```text
BF16 parameter       2 bytes
BF16 gradient        2 bytes
FP32 master weight   4 bytes
FP32 first moment    4 bytes
FP32 second moment   4 bytes
```

粗略 model-state memory：

```text
16 * P bytes
```

若 `P=1B`：

```text
~16 GB model states
```

这只是示例配置，不含 activations、temporary buffers、alignment、metadata 或 optimizer-specific state。某些实现不保留独立 master weights，gradient dtype 也可能不同。

这里的 `16 * P` 是示例的运行态 model-state memory，不是每次 checkpoint 必写的文件字节数。若只在 optimizer update 完成、梯度已不再需要的 clean boundary 保存，可以不持久化 gradient；若要从 gradient accumulation 中间继续，累积梯度及其 phase 又可能成为必要状态。决定保存集的是恢复边界，不能直接把显存清单当作磁盘格式。

但结构结论稳定：用于 resume 的状态通常显著大于推理 weights。第 39 章 ZeRO 正是通过跨 data-parallel ranks 分片这些 model states 降低每卡占用。

## 一致性首先是 Step 边界

分布式训练中，每个 rank 可能持有不同参数分片、optimizer shard、pipeline stage 或 RNG state。Checkpoint 必须代表同一个逻辑 step：

```text
all model shards at step s
all optimizer shards after the same update
scheduler and data cursor corresponding to s
```

如果 rank 0 保存了 step `s`，rank 1 保存了 `s+1`，单个文件都能反序列化，组合模型仍然不一致。

安全保存点通常位于 optimizer step 完成后，所有必要状态已达到明确边界。Pipeline、gradient accumulation 和 asynchronous optimizer 会让“step 完成”需要更精确定义。

这不意味着所有 tensor 都必须在同一瞬间写完。必须同时成立的是：它们属于同一逻辑版本，而且复制期间源状态不会被下一次更新改写。先形成稳定 snapshot，再分时写盘，仍可对应同一个 step；反过来，所有文件同时存在，也不能修复版本混合。

故障发生在一次更新的不同phase，还会改变健康状态能代表哪个恢复边界：在optimizer之前设共同入口，forward/backward期间失败时不让幸存者继续提交更新；若已进入optimizer，则先等健康参与者完成该步，再决定可恢复的下一step，而不能在半更新时立即清空执行队列。[FlashRecovery的受限分支](https://arxiv.org/html/2509.03047v1)用step/phase标签协调这两种路径，说明停止、等待和选取状态是不同责任，不由入口barrier或一条heartbeat自动证明全部device更新完成。恢复仍以所需参数、optimizer及数据/随机状态能从同一边界重建为前提，ZeRO/FSDP分片不能因叫DP就假定完整副本存在；进程替换和通信组重建也须绑定新epoch与旧逻辑shard。监控、等待、状态复制、控制面/共享metadata、备用容量和完整恢复验证均付费，有限注入的重启时间不授任意规模或故障下固定RTO。若完成证据、完整state、通信重建或故障域支持不足，应停在未知边界并回退已提交的持久checkpoint/受控重跑，不把恢复进程启动或局部phase标签当作exact resume。
<!-- source-family:SF-2025-ARXIV-2509-03047 -->

### Checkpoint Commit 之前先验证 Update Integrity

同一步、完整字段仍只解决了“状态彼此对应”，没有证明被保存的更新本身可信。因此在讨论怎样发布文件之前，要先区分训练数值错误与存储损坏：checksum 能发现写后字节变化，却不能判断一个已经算错的 tensor 是否应该成为新基线。

训练故障能表现为进程退出、设备错误或 NaN 时，定期 checkpoint 加失败后 resume 是合理路径。Silent data corruption 更危险：一次参数更新可以保持有限数值和合法 tensor shape，却已经把错误带入 weights；若 checkpoint writer 只验证文件完整性，就会把 corruption 固化成新的恢复基线。

因此 optimizer step 与 checkpoint commit 之间需要 update-integrity gate。训练 runtime 保存本 step 的检测 evidence、可疑参数范围和 retry generation；检测命中后隔离本次 update 并重算最近 step，只有验证通过的 parameter revision 才允许 checkpoint writer 提交。这里的检测器拥有异常 proposal，不拥有 artifact commit；checkpoint registry 仍需保存前一个已验版本和硬件/数值诊断入口。

收益是阻断一部分静默错误继续传播，代价是检测开销、误报和重算；未被传感器覆盖的 corruption 仍可能漏过。作者的故障注入只覆盖 LLaMA 60M、350M、1.3B 等披露设置，不能作为通用 SDC 完备性证明。异常持续或重算不一致时，应回退上一已验 checkpoint，并扩大硬件、通信与数值检查。

<!-- source-family:SF-2026-ARXIV-2604-00726 -->

## Checkpoint 应像事务一样提交

现在才轮到存储协议：已经选定并验证了逻辑版本，怎样避免 reader 看到尚未写完的物理表示？单进程、单文件且可原子替换时，临时文件再发布通常足够清楚；分片把一次保存变成多个独立完成的对象，成功条件便必须提升为集合级承诺。

直接写最终目录有一个危险：部分 shards 成功、另一些失败时，目录看起来存在，却不可恢复。

更可靠的流程：

```text
1. allocate unique checkpoint id / temporary prefix
2. every rank writes owned shards
3. record sizes and checksums
4. aggregate manifest
5. validate required objects
6. atomically publish completion marker / manifest
7. update latest pointer
```

Loader 只接受已经 commit 的 manifest，不通过“目录是否存在”判断成功。Object storage 没有传统 rename 语义时，completion manifest 更重要。

假设第 39 步的 manifest 已提交并校验通过，第 40 步只有 rank 0 的 shard 写完。不能用第 39 步的 rank 1 shard 补齐第 40 步，也不能从第 40 步的数据游标继续读取，同时装载第 39 步的更新状态。若没有另一份能重建第 40 步状态的已验证材料，恢复点仍是第 39 步，下一步应按该合同重新执行；即便有单独验证过的第 40 步 weights-only 资产，也只能用于另一类用途。

现在只改变崩溃时刻。所有分片都写完，但进程在第 6 项原子发布之前退出，按这套协议还是从 39 恢复：读者没有得到一份经确认、属于同一代的完整清单。若发布成功、只差第 7 项，`latest` 还指向 39；能独立发现并校验第 40 步提交记录的读者已可从 40 继续。两次故障留下的张量字节可以完全相同，区别在于谁有证据宣布这次保存成功。

初读可先看[分片与拓扑变化时怎样解释同一状态](#resharding-为什么比-load-更难)，再到[实际恢复检查](#load-成功不等于-restore-正确)收住这条主线；异步保存与故障代价可按需深入。

这个流程还隐含了一个更早的条件：各 rank 必须对“有哪些 shards、谁负责哪个 shard”达成一致。假设两个 rank 各取文件列表的一半，rank 0 看到 `[a, b, c, d]` 并取前半，rank 1 看到 `[c, d, a, b]` 并取后半，最终两者都处理 `a, b`，而 `c, d` 被遗漏。每个文件都能正常写入，并不能发现这种 ownership 错误。对相同文件集合先按稳定标识排序，可以消除枚举顺序造成的差异；但排序不证明各节点的文件集合或内容相同，因此还需要由 manifest 核对完整集合、身份和校验值。这一前提同样适用于把已有权重分配给多个发送 rank 的在线更新过程。

发布 metadata 时也要区分保证的层次：同一文件系统内写临时文件、`fsync` 文件再原子替换，可以避免 reader 读到被截断的单文件；它不自动构成全部 weights 与 metadata 的事务，也不单独证明掉电后的目录项持久性或多 writer 一致性。上面的第 5、6 步不能被一次 `rename` 或 `replace` 合并替代。2026-09-04 合入的 checkpoint-engine 官方更新示例修复分别展示了这两个局部边界；其证据只覆盖 example path，不代表整个库已经提供完整 checkpoint 事务。

在多节点 local staging 中，`metadata last` 还需要一个全局前提：每个 node leader 的数据复制都已经成功。
若失败只保存在本 rank，coordinator 仍可能发布 `.metadata`，把缺 shard 的目录伪装成可恢复 checkpoint。
因此 node-local copy 先产生 success/failure evidence，再由全体 rank 做 fail-closed reduction；只有全局成功时
coordinator 才能发布 completion metadata，任一失败都必须让所有 rank 看到相同失败终态。metadata 是提交证明，
不能只是“coordinator 自己没报错”的结果。

Local NVMe staging 可以把大量写入移出共享文件系统 critical path，并由每节点一个 leader 执行 promotion；
代价是本地容量、二次复制、清理、节点失效和异步 save 组合语义。空间不足、promotion 失败或全局状态无法收敛时，
应保留未提交目录供诊断并回退上一 committed checkpoint，不能发布部分结果。VeOmni #1164 建立这条 staging/promotion
路径，#1172 随后修正 rank-local failure 未阻断全局 metadata commit 的缺口；两项合在一起才构成完整证据，
且公开测试未覆盖真实多节点故障复现与自动空间回退。

<!-- source-family:SF-2026-VEOMNI-1164-1172 -->

`latest` 只能是指针，不能是唯一身份。每个 checkpoint 应有 immutable id，避免重试或并发 job 覆盖已有状态。

确认哪个版本可恢复，与查找每个 rank 要读哪些文件，是两份工作。每次故障后重扫一遍文件目录最容易保持实时，但目录大、布局又相对稳定时，可以在训练继续运行时异步准备“已提交版本 → 目标节点／rank 需要的分片”映射。[Amazon Nova 首版报告 §6](https://web.archive.org/web/20241203202759id_/https://assets.amazon.science/9f/a3/ae41627f4ab2bde091f1ebc6b830/the-amazon-nova-family-of-models-technical-report-and-model-card.pdf#page=22)描述了这样的后台观察器：恢复时各节点直接加载所属文件，提前的是查找，不是文件读取、通信初始化或训练恢复本身。工程上仍以完整 manifest 和当前布局为准：映射落后于新版本、节点／分片归属改变或校验失败时，重新求映射或回退按 manifest 加载，不能以缓存的文件清单代替提交证明。<!-- source-family:SF-2024-AWS-20241203-AMAZON-NOVA -->

## 分布式 Sharded Checkpoint

事务协议不要求把所有数据集中到一个 writer。模型较小、内存和带宽足够时，先合成单一表示最容易检查和迁移；当运行态本来就分散在多张卡上，集中过程却会额外制造一份大副本。

当 model/optimizer 已按 TP、PP、ZeRO/FSDP 分片，先 AllGather 成单文件可能造成：

- Rank 0 memory peak。
- 网络集中拥塞。
- 单 writer throughput bottleneck。
- 超大文件与长 pause。

Distributed checkpoint 让各 ranks 并行写 owned shards：

```text
rank-local sharded state
-> parallel writers
-> shared manifest + tensor metadata
```

PyTorch Distributed Checkpoint 与 Megatron distributed checkpoint 都提供面向 sharded state 的 save/load 能力。具体 API 会演化，稳定要求是保存 global tensor identity、local shard offsets、dtype/shape 与 layout metadata。

这里的 tensor identity 还包括 checkpoint 文件之外的构造状态。RoPE frequency 等 non-persistent buffer 可能由初始化计算生成，不在 `state_dict` 中；若 meta-init、整模块 dtype 转换与 materialization 将原本显式 FP32 的 buffer 变成 BF16，再按现有 buffer dtype 恢复，相同权重也会产生随位置变化的 log-probability 偏移。恢复路径应区分持久状态与构造派生状态，保存或确定性重建后者的值、shape 和构造 dtype，再用固定输入验输出；不能把“全部转成模型 dtype”当成统一正确性规则。[UniRL 的限定修正](https://github.com/Tencent-Hunyuan/UniRL/pull/596)支持这一生命周期边界，但其 Qwen 路径对照不证明任意架构均等价。构造快照、copy 与 wrapper 校验仍有成本；无法重建或输出失配时，保留已验证的完整加载路径，不由 weights 加载成功批准 policy 一致。

### 低精度参数恢复要区分数值、编码与更新状态

低精度训练常同时维护两种状态：Optimizer 持有高精度 main parameter，Model 则消费由它量化并同步得到的低精度副本。此时“恢复同一个权重”至少有三种不同的不变量：反量化后的数值相等、量化 codes 与 block scales 相等，以及下一次 optimizer update 从同一高精度状态继续。它们不能由一次宽松的 loss 对比互相替代。

选定了要恢复的状态，还要让它装得下：低精度权重能常驻显存，不代表加载时也有足够的余量。批量准备高精度暂存区的路径简单，余量足够时仍可用；若为每个量化目标都提前分配 BF16 暂存，单设备仅这部分就需要 `2 × Σ numel` 字节。[Megatron 的流式路径](https://github.com/NVIDIA/Megatron-LM/pull/4451)把分配延迟到 DCP 读取项，读完即量化写回原目标、释放暂存，并恢复不应被这次量化改写的 delayed-scaling `amax` 历史。在每次只有一个读入项的 BF16 情况，暂存峰值约为 `2 × max(numel)`；并发加载则按同时活跃的暂存求和，另计 I/O 缓冲。取单轴也要用不会物化高精度副本的原生 view。不过，[该版的 tensorwise FP8 配置](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.19.0/megatron/training/arguments.py#L1089-L1098)回到批量路径：逐片量化会改用不同的 scale，不能再保持整张量的缩放语义。作者的回归覆盖特定载入路径与容差，不替代下文的编码等价或完整续训检验。<!-- source-family:SF-2026-MEGATRON-0-19-0-STREAM-CHECKPOINT-DEQUANT -->

以块缩放格式为例，若 checkpoint 只保存反量化后的 BF16 weight 而不保存 block scales，`MXFP8 → BF16 → MXFP8` 即使保持反量化数值与 GEMM 结果不变，也未必保持原来的编码。只要可恢复的 FP32 main parameter 仍是 canonical update state，较强的恢复路径不是再次量化已保存的低精度 weight，而是在 optimizer state 加载后通过训练时相同的量化、同步与 AllGather 路径重新物化 model parameter：

```text
checkpoint FP32 main parameter
→ restore optimizer-owned canonical state
→ quantize through the training path
→ synchronize / all-gather derived model parameter
→ verify the promised invariant
```

这条路径用一次 load-time copy 与 collective 换取编码可复现性，并避免为派生副本创造第二个真值来源；但它只适用于 checkpoint 确实保存 optimizer/main parameter 的 resume。Weights-only、`no-load-optim`、finetune 或 release artifact 没有该 canonical state 时，系统必须保存足以重建编码的 scale/format metadata，或者明确把合同降为“数值与计算等价”，不能继续声称 bitwise encoding identity。公开实现目前只在特定 MXFP8 路径、4 张 GB300、TP=2 的测试中验证，单元测试约 5 ms 的 warm load 开销也不能外推为模型规模恢复成本。

<!-- source-family:SF-2026-MEGATRON-6666 -->

是否恢复 optimizer moments，还应与是否恢复高精度 master 分开声明：可以有“保留保存的 FP32 master、重置 Adam 历史”的 warm restart；把低精度 model weights 转回 FP32 则已经丢失原 master 的额外精度。不能因 `load_optimizer_states=False` 就默认两者等价。[DeepSpeed 的具体修正](https://github.com/deepspeedai/DeepSpeed/pull/8891)保留这一分支，并将缺必要 shard、layout/alignment 失配的加载拒绝；显式 module-only 又是另一份 warm-start 合同。它的 BF16、无 offload 回归不覆盖所有 FP16、MoE 或 NVMe 配置。额外读取、重分片和数值校验都计费，原 master 无法取得时，必须明确采用较弱起点，而不将成功加载称为精确 resume。<!-- source-family:SF-2026-DEEPSPEED-0199-W44 -->

### 压缩 Optimizer 历史时，先声明要保持哪一次计算

低精度副本能从完整 main parameter 重建时，可以避免额外真值来源；若连 optimizer 历史本身也要压缩，问题就不同了。较小的 moment 误差不直接等于较小的 update 误差，因为二阶历史进入平方根和分母，误差还会受当前梯度与 epsilon 放大或抵消。更窄而可检查的目标，是先固定参数、下一梯度和算术路径，只约束这一次更新之差，不把它偷换成整条轨迹相同。

若checkpoint传输或存储由Adam历史主导，也可显式放弃moment逐bit相同，而保留更窄的恢复计算合同：同一参数、下一梯度与metadata下，decoded moments产生的首个更新须在声明梯度域内偏离原native更新不超过容差。[受限共享梯度界](https://arxiv.org/html/2611.00589v1#S3)直接约束两支更新之差，保留共有梯度与参数的抵消，再以固定小梯度细分、逐操作舍入余量审核实际decoded值；分别包围两个输出会丢掉相关性，即使编码误差很小也可能无法压缩。未通过的坐标存回精确FP32，两侧counter、算术路径和有限输入域共同构成证书，不能将受限scalar Adam的条件界移给AdamW、fused kernel或越域输入。首步之后两支自行产生不同梯度，原抵消不再给trajectory保证，仍须独立验后续质量；有限continuation接近不升级为exact resume。完整code/scale/escape/校验、双精度guard、encode峰值、I/O与重训回归均付费，较少payload可伴更慢编码和更多内存；算术支持、容差或净预算不合时，保原FP32历史、较简单受检BF16或完整checkpoint，不以一次加载或低moment误差批准全程恢复等价。

<!-- source-family:SF-2026-ARXIV-2611-00589 -->

## Resharding 为什么比 Load 更难

若 checkpoint 在：

```text
TP=8, PP=4, DP=16
```

保存，恢复集群却采用：

```text
TP=4, PP=8, DP=16
```

同一 global tensor 需要被重新切片和路由到新的 owners。Resharding 需要知道 global shape 与每个 shard 的坐标，而不只是文件名中的 rank number。

这两个例子的总 rank 数其实相同，改变的是它们怎样分工，而不只是集群大小。若一个维度原来均匀切成 8 片，现在切成 4 片，每个新片可能需要合并两个旧片；PP 的层归属又要独立重映射。把旧 `rank_0` 文件直接交给新 `rank_0`，并不能表达这些关系。Global tensor coordinates 将逻辑状态与保存时的物理 rank 解耦，才让 loader 有依据生成新的读写路由。

[ByteCheckpoint 首稿 §4.1、图 2–4](https://arxiv.org/html/2407.20143v1#S4.SS1)进一步区分了两次映射：先用张量全名（FQN）、偏移和范围描述逻辑分片，再把它索引到文件中的字节区间。恢复 rank 用目标切片与已保存的逻辑分片求交，再按需读取对应字节。但运行时若把多块 optimizer 状态压平成向量后按 DP 切分，一个物理片段可能横跨多行，不能直接作为原张量的一块规则切片登记。该设计只把这类不规则片段经 P2P 归并为可登记的规则分片，而不用为每次规范化物化一份完整的状态；等待移到序列化前，并未消失。跨 rank 归并、字节索引和后台写入仍有成本；映射或一致性未验证时，保留已验证的同步保存和按原布局恢复，不能以张量可读替代完整恢复测试。<!-- source-family:SF-2024-ARXIV-2407-20143 -->

World size 改变还可能影响：

- Optimizer state ownership。
- Pipeline layer assignment。
- RNG streams 与 data sampler。
- Global batch 或 accumulation config。
- MoE expert placement。

能够加载 weights 不等于能够无缝恢复 optimizer trajectory。系统应明确支持：same-layout resume、resharded resume、weights-only conversion 中的哪一种。

跨训练、评价和推理复用时，checkpoint还可先拆成独立可序列化的typed checkpointables：参数、optimizer与data iterator各自有handler，consumer只加载自己需要的部分；step-level manager负责保存序列与curation，单个checkpoint接口则负责具体一次读写。Abstract对象另声明shape、dtype与sharding，具体对象负责真实值和磁盘表示，加载时以abstract规格提出cast/reshard或部分读取，不能由文件存在或weight可读推断完整resume成立。

[Orbax的JAX设计](https://arxiv.org/html/2605.23066v1#S3)提供该契约实例，但custom handler与metadata兼容维护有成本，类型描述也不替代跨组件的一致step或最终化。保存先复制稳定host snapshot，背景IO结束且global metadata合并/finalize后才能称完整；异步save返回不代表持久化完成。作者A10040GB/GCS上20次隔离IO测试不是整段训练加速，较小模型与blocking阶段仍有反退。类型/布局或finalize不能验证时，保留原生框架格式、完整state与上一已提交checkpoint，不因可定制加载自动批准optimizer轨迹等价。<!-- source-family:SF-2026-ARXIV-2605-23066 -->

## Data Cursor 为什么必须保存

完成 tensor 的布局重建后，仍不能直接开始下一步：同一模型状态配上不同的样本进度，已经是另一条训练过程。因而布局兼容只是恢复检查的一层，不是全部恢复合同。

第 27 章说明 data loader 参与定义实际训练分布。若 checkpoint 恢复参数到 step `s`，却从 shard 开头重新读取：

```text
model state at s
+ data state at 0
```

训练会重复样本并改变 mixture frequency。相反，错误跳过 cursor 会永久丢失一段数据。

假设按序消费、每次更新用一批。第 39 步提交时，加载器已经把第 40、41 批放进队列，下一批待读的是 42。若只存这个读指针，重启时队列已空，更新 40 就会错用第 42 批。可以从已消费边界重新生成 40、41，也可以连同顺序和必要的随机状态保存待消费队列。两种做法交换的是重读成本与快照大小；都要让恢复后的第一次更新拿到第 40 批。

需要保存的可能包括 dataset version、shard order、sample index、shuffle seed、worker/sampler epoch 和 consumed token count。分布式 worker 数变化时，还要定义 cursor 如何映射到新 worker layout。

精确 replay 在 streaming dataset 上可能昂贵，但系统至少要声明恢复语义和可接受偏差，而不是静默从未知位置继续。

## RNG State 为什么影响可复现性

Cursor 标识读到哪里，却不能独自决定 shuffle、dropout 或 rollout 会怎样抽样。随机性也是有当前位置的状态；恢复初始 seed 类似于把数据重新放回开头，不等于回到中断处。

Randomness 来自：

- Data shuffle。
- Dropout。
- Initialization。
- Sampling / RL rollouts。
- Parallel RNG streams。

恢复时只设置一个 global seed，通常不足以重建所有 rank/device generator states。TP/PP layout 改变后，即使数学训练相同，随机数消费顺序也可能变化。

即使执行布局不变、进程的全局随机状态也已恢复，还要问：下一次抽样究竟读哪个生成器？所有调用都使用同一个全局生成器时，保存那份状态即可覆盖这条随机流；但采样器可以自持一个独立生成器，恢复全局流不会推进它。[DeepSpeed v0.20.2 的采样器修复](https://github.com/deepspeedai/DeepSpeed/blob/v0.20.2/deepspeed/runtime/data_pipeline/data_sampling/data_sampler.py#L316-L347)把两者分别保存和恢复；缺少私有状态的旧档仍可加载并告警，但不能据此认定后续新抽样和不中断运行一致。需要精确续跑时，应按实际消费者核对每条流的状态和算法，比较跨过下一次重新抽样的样本序列，而不只检查已保存在档里的那一批。作者对照限单 rank，不能替代多 rank、换布局或训练结果的验收。<!-- source-family:SF-2026-DEEPSPEED-0202-SAMPLER -->

所以“bitwise resume”与“statistically equivalent resume”应分开。前者要求随机数与逻辑运算的对应关系、数值运算及归约结果都逐位可复现；固定执行布局并使用 deterministic kernels 是更容易控制这些条件的路径，却不是充分保证。改变布局也不能直接判为不可能或自动等价，必须另证这些条件仍成立。后者允许微小数值与顺序差异，但仍需验证 loss 和能力轨迹。

### 函数等价也不能替代恢复状态等价

Data、RNG 和执行顺序解释了同一权重为什么未必产生同一后续过程；即使把当前权重换成一个函数等价的表示，也不能跳过 optimizer 状态检查。因为梯度是相对参数坐标定义的，改变坐标后，历史与步长必须一起解释，而不能只比较恢复前后的 forward loss。

即使当前预测与 loss 相同，两份权重也未必是可互换的训练起点。正标量互逆缩放 Q/K、V/O 或满足齐次条件的 MLP 矩阵对，可以保持当前函数，却改变梯度与相对更新尺度；GELU 的 up/down 不满足这项精确对称，SwiGLU 也只覆盖 value–output 对而非 gate。另以 `c>0` 表示某坐标块的缩放，对精确对称坐标 `θ′=cθ`，对应历史中的 Adam moments 应为 `m′=m/c`、`v′=v/c²`；但仅转换 moments 仍不足以让下一步等变。对以未额外裁剪的数据梯度更新 moments、无额外参数惩罚的 AdamW，还需同时满足 `η′=cη`、`ε′=ε/c` 与 `decay′=decay/c`，其中 `decay` 是解耦 weight decay 的系数，并保持 counters 与随机性相同。函数等价因而不能代替 resume-state 等价。<!-- source-family:SF-2026-ARXIV-2610-18085 -->

一种受限恢复方式是在第一次 resumed update 前，把精确对称轨道上的矩阵对及 moments 一起规范到同一 balanced state；它不是任意权重重标定，也不等同只周期性调整权重。变换与校验增加状态迁移成本，错误的 pair、Norm 或 optimizer 耦合会破坏前提。[受控 checkpoint 实验](https://arxiv.org/html/2610.18085v1#S5)主要恢复人为引入的尺度失衡，未失衡 control 没有可靠改善，不能推出正常大模型默认获益；soft damping 仍依赖起始位置，也不是 exact canonical restart。不能证明对称与完整状态变换时，保持原参数化，保留原 checkpoint 并按新优化轨迹验收，不以恢复时 loss 接近签发连续性。

## RLHF 的多模型 Checkpoint

前面的状态清单以一个训练循环为单位。到了第 31～34 章的 preference training，某些状态属于另一份模型：DPO 的 reference 可以冻结，PPO/GRPO 的 rollout 又可能落后于当前 actor。冻结不等于不需要身份，异步产生也不等于可以任意混用。

PPO/GRPO 系统可能同时管理 actor、critic、reference、Reward Model 和 rollout policy version。一次可恢复 snapshot 需要说明：

- 哪些模型 trainable，分别处于哪个 step。
- Rollouts 来自哪个 policy revision。
- Old logprobs、reward 与 advantages 是否仍可复用。
- Reference/Reward Model exact identity。

只恢复 actor 而沿用旧 rollout buffer，可能破坏 importance ratio。RL pipeline checkpoint 是多对象一致性问题，不只是模型参数问题。

当 trainer 与 rollout 落在不同故障域，不必无条件重启两侧，但恢复义务并不相同。Trainer 从已提交的 step 状态恢复，还要按批身份取回同一组轨迹；rollout worker 则要重绑端点并校验权重版本，只有故障域外的原环境、已完成工具轮的请求记录与版本对齐时才可继续，加载权重不代表接走了所有在途状态。[RobustRL 首版](https://arxiv.org/html/2512.22492v1#S5.SS1)的热备以同数据中心、同构设备及非同步路径为条件，首步和反复故障有整任务重启回退。恢复要分账观察完成时间、重复工作和轨迹一致性；ETTR 可能仍计入回放，较高 ETTR 不能证明无损。环境不在可复用边界内时，回到下一节的一致恢复点，或重跑并记录丢弃。<!-- source-family:SF-2025-ARXIV-2512-22492 -->

### Agentic RL 把恢复事务扩展到环境状态

传统训练 checkpoint 假设训练样本可以由 data cursor、random state 和模型状态重新产生。Agentic RL 改变了这个前提：rollout 会执行命令、修改文件、安装依赖并保持进程，训练样本因而同时依赖 LLM context 与 sandbox 的 file-system/runtime state。只恢复 actor、rollout worker 或 token log，可能得到一个语法上可继续、语义上却已经偏离原 trajectory prefix 的样本。

因此恢复点必须跨三个状态域形成同一提交边界：

```text
logged LLM context L_k
+ sandbox file-system state F_k
+ sandbox runtime state R_k
→ prefix-consistent recovery point P_k
```

旧方案仍有成立条件。若环境是无状态 simulator、所有 action 都幂等，或完整 trajectory 可以廉价重跑，那么 step-level model checkpoint 加整条 rollout 重试最简单。约束变化出现在长轨迹、昂贵工具调用与持久副作用：重跑浪费显著，模糊重试还可能把 infrastructure failure 当作任务 observation，污染 reward 和训练分布。

更细的恢复协议应只复用拥有独立 owner、且通过健康检查的稳定 backing state，例如只读 weights 或原始 KV arena；worker-local process、scheduler metadata 和 request-specific KV contents 必须重建。环境 checkpoint 则应在已完成 action 的 quiescent boundary 同时捕获文件系统与运行态，并原子关联对应 context。利用下一轮 LLM generation 的等待窗口隐藏 checkpoint 可以降低可见开销，但需要风险模型判断保存成本是否会越过该窗口。

这条路线以 shadow capacity、checkpoint IO、恢复元数据和更复杂的 commit protocol 换取较小 rollback。它不覆盖 silent corruption、可写远端服务、host-mounted 外部副作用或丢失的持久化输入；这些状态不在同一事务中时，系统不能声称恢复了原轨迹。第 81 章继续拥有 durable workflow 与外部副作用补偿，本章只拥有“训练样本与训练状态能否从同一逻辑前缀恢复”的 checkpoint contract。

## 异步保存移动了 Pause，而没有删除 IO

至此已经定义了要保存什么、怎样形成共同边界。后面的性能优化只能改变捕获、传输与恢复的安排，不能静默缩减上述承诺。最容易验证的基线是同步保存：训练暂停期间源状态不再变化，直到写入完成才继续；状态较小、保存不频繁时，这份简单性本身很有价值。

同步 checkpoint 会暂停训练直到 tensors 写入持久存储。异步保存可以先把一致 snapshot 转移到 host memory 或 staging buffer，再让训练继续：

```text
GPU training state
-> consistent snapshot / staging
-> background serialization and storage IO
```

它缩短前台 pause，却增加：

- Host/GPU staging memory。
- Snapshot copy bandwidth。
- Background IO contention。
- 多个 pending saves 的 backpressure。
- Job 退出前 flush/commit 语义。

若下一次 save 到来时前一次仍未完成，系统必须 block、drop 或 coalesce，不能无限积累 snapshots。假设每 10 秒产生一份快照，只有一条写入通道，每份耗时 15 秒。即使复制瞬间完成，30 秒内也只能写完两份，却又来了三份。增加一个缓冲能暂时接住差额，不能让落盘追上生产；若跳过一次保存，则必须按真正提交的步号重算故障时要重做多少工作。

异步 API 返回 `Future` 也不等于 checkpoint 已经完成。训练主循环结束、进程退出或进入发布阶段之前，
checkpoint owner 必须显式等待最后一个 pending save，并把后台异常传播到 job 终态；否则线程池的退出等待
可能让健康写入偶然完成，却会吞掉失败 future，使训练以成功状态退出而没有可恢复的最终 checkpoint。等待点
还必须在所有 ranks 上对称执行，避免只有部分参与者进入 completion barrier。这个规则把 exit 从普通控制流
提升为 checkpoint commit 的最后一步，代价是训练尾部仍可能暴露存储延迟；若不能在 deadline 内完成，应将
job 标为失败或无最终 checkpoint，而不是把“已提交异步保存”当成 durable success。

<!-- source-family:SF-2026-VEOMNI-1162 -->

### 减少写入量与隐藏写入时间是两条不同路径

稳定 snapshot 仍可以有不同的物理编码。异步只把相同工作移到后台；增量编码则用 base 加差值替代完整副本，减少 payload，却增加恢复依赖。再往前一步，跨多个 step 捕获不同块，必须补足更新历史，才能重建同一逻辑终点。这三者可以组合，但不共享“返回就已完成”的保证。

保存时还可以压缩相邻checkpoint之间的表示，而不剪掉训练模型：一条[受限增量分支](https://arxiv.org/html/2511.12376v1#S3)把低精度参数相对base的非零delta与packed mask分开存，并由tracker的base/iteration及文件type区分全量与增量；loader因此消费的是一个有依赖的文件族，不是一份可独立加载的稀疏模型。若每个原值2bytes、共n项，其中q项需2byte payload，仅mask/value的容量为n/8+2q，忽略header等开销才得到q/n<15/16时省空间；base间隔和warmup改变非零率，16倍上限不是每代完整checkpoint的收益。该格式保留delta值，不证明浮点相减再加必恢复原bits，平滑loss也不代编码/逐状态验证；另一支对FP32 master与Adam moments作cluster量化，更明确改变后续更新起点，不能与model-state格式共用“lossless resume”保证。应分别保存dtype/shape、base链/步数、mask/payload及optimizer的cluster标签/scale/offset，并验完整依赖、全rank共同恢复边界与实际续训；这些是采用条件，不是论文已实现的完整原子发布认证。全部delta/量化与解码、base/多代shared-memory驻留、异步写盘和恢复回归均计费，单GPU前台save倍率不等持久commit或故障RTO，量化后局部loss退化也须保留。依赖、数值或净预算不合时，保全量已提交checkpoint/更短增量链与原精度状态，不由更小文件、MSE或某段loss接近批准精确resume和全规模净省。
<!-- source-family:SF-2025-ARXIV-2511-12376 -->

当相邻两代用不同量化配置时，压缩的不只是「哪些位置变了」，还包括「怎样排列这些变化」。[DynaQuant v1 §§4–6、Fig. 7](https://arxiv.org/html/2306.11800v1#S6)在保存时按幅值与近期梯度敏感度选择保护、置零和非均匀量化；再算两代整数桶码的差，按每个位置在**前一代**所属的桶分组编码 run-length，使迁移频繁的桶不再打断其他桶的长游程；重排本身不改变迁移率。

例如六个位置的旧桶依次是 `A B A B A B`，相应桶码差是 `0 1 0 1 0 1`。按原顺序，连续相同值只有长度为 1 的六段；按旧桶聚集，A 组是 `0 0 0`，B 组是 `1 1 1`，只剩两段。三个位置的桶码发生了变化，前后并没有少一个。恢复时还要把 A 组放回第 1、3、5 位；若只拿到这两段而不知道旧桶分布，就无法唯一还原原顺序。

解码器从前代桶码重建同一分组，但仍要有当前码表、受保护值及必要的代际元数据；两代桶码相同也可能在不同码表下得到不同数值。差分可逆只指重建**当代编码**，不指恢复量化前的权重，更不自动保持其余训练状态。先分别验码流重建、反复恢复后的训练质量和完整保存、回读成本；有限故障注入可节省存储，迁移表的 Pythia loss 仍有退化。前代依赖、质量或恢复时间不合时，缩短链或保留原精度全量代。 <!-- source-family:SF-2023-ARXIV-2306-11800 -->

若一次稳定snapshot的搬运仍过重，还可让各块从不同step起运，再携带其后实际更新历史重建同一终点，而不把混版本块直接交给loader。[一条受限多步保存分支](https://arxiv.org/html/2511.07035v1#S4)分块传model/optimizer状态，优先送后续gradient，在CPU重放AdamW后才持久化；隐藏gradient传输还依赖原buffer在复制完成前不被下一步覆盖。重建资格须共同保存块起始step、masterweights/moments、实际unscale/clip后gradient与累积/overflow-skip、每步optimizer超参及分片身份；CPU与GPU同名更新器不证明数值顺序或逐位相同，完整RNG/data/scaler/scheduler亦不能省略。捕获开始、重建终点与durably-published时间是三只时钟，metadata最后写也不替全rank完成、checksum与失败原子发布；RPO应指最后可信版本。窗口加长会增加gradient历史、host驻留与CPU重放，前次未完还向下一次save施加backpressure；固定带宽/step模型的7或8步选择不授普适最优，吞吐恢复也不代逐状态/续训质量等价测试。全部复制/传输、pinned内存、CPU更新/SSD、等待发布和load/redo回归均付费。更新身份、buffer寿命、数值或发布条件不可核时，保上一durable版本、一致staging与原同步/异步snapshot，不由近零前台stall批准exact resume、任意故障原子性和全规模净省。<!-- source-family:SF-2025-ARXIV-2511-07035 -->

当运行时无权读取训练框架的状态语义，还可以在 GPU 调用层短暂重叠快照与计算。[ParallelGPUOS 的受限实现](https://arxiv.org/html/2405.12079v1)对访问未知的 kernel 先从实参猜测缓冲依赖，再在保存或恢复时用插桩校验实际访问。保存校验写入集合，使用脏缓冲策略时可补记漏写并重拷；若采用写时复制且已失去旧值，就作废本轮快照并退到重新保存或停住执行后保存。恢复也要校验读取：一次提早启动可能已经用错误值改写其他缓冲，必须先沿依赖图回载这些调用所需的原值，再从合适的边界重放。CPU 与 GPU 仍须对齐同一个快照边界，插桩、重拷和重放都要计费。作者在其工作负载中未观察到推测失败，回退是设计边界；它不能覆盖未受控制的外部副作用或保证完整训练复现。<!-- source-family:SF-2024-ARXIV-2405-12079 -->

完成异步写入之后，仍不能用 storage bandwidth 单独推算恢复时间。Checkpoint 的 logical tensor、实际 I/O request 和文件布局是三种粒度：一份 tensor 可能被拆成许多小而不齐的 buffer，多个 tensor 又可能被聚合到同一文件。预分配、对齐、连续 buffer 的 I/O microbenchmark 不包含 framework metadata、对象反序列化与 host allocation；这些前置阶段尚未就绪时，backend 的峰值带宽并不能被 restore pipeline 消费。

因此要先确定所比较的成本合同，再选择 file-per-rank、tensor 文件或共享文件及聚合方式。共享文件需要 offset、padding 和多 rank 协调，request 合并也增加 staging 与布局状态；direct/cached I/O 则必须在完整读写路径上测量。[Checkpoint I/O v1 §3.2、§3.4–3.5](https://arxiv.org/html/2512.24511v1)在 Polaris/Lustre 的 checkpoint 布局中显示，孤立小读的 cache 优势并未使 direct-write/buffered-read 混合路径更优，扣除 allocation 后 framework 与原生 I/O 差距也会缩小。该局部反证不指定所有文件系统的最佳 backend，更不证明较快写盘已经可恢复；布局、cache 条件或参与者变化后要重验，收益不足时保留简单布局，并继续以 manifest、全局 commit 与 restore test 判断 checkpoint correctness。<!-- source-family:SF-2026-ARXIV-2512-24511 -->

链路利用率低也不独占“网络不是瓶颈”的解释。恢复诊断还可沿 GPU staging、host page cache、NFS 请求及服务端分别对齐 save/load 阶段，再把每请求排队与传输、服务时间分账，检查应用是否真的向链路提供了足够工作。[一份生产集群的受限观察](https://arxiv.org/html/2605.09370v1)中，checkpoint 的 RPC 等待与阶段负载共同上升，但没有通过调 slot 或网络带宽的受控实验识别唯一原因；粗采样、残余 page cache 和不同故障恢复人口也会改变总时长。因此该信号只提出定点验证，不批准“提高某个 RPC 参数必然恢复吞吐”或“升级网络无效”。跨层采样、阶段对齐与对照重放都有成本；归因不足时保留原配置、已验证存储路径及实际 restore 测试，再以相同 checkpoint/workload 比较候选改动，不能让局部队列指标替可恢复性或总训练效率签字。<!-- source-family:SF-2026-ARXIV-2605-09370 -->

### 从统一 Object Graph 到 Composable State Providers

早期 checkpoint API 把整个训练状态交给统一 serializer，这在对象较少、单一内存层和单文件布局下合理。
混合并行训练把它变成三维异构状态：GPU 与 host residency 不同，tensor 与 Python/control objects 的序列化
需求不同，TP/PP/DP 与 optimizer sharding 又制造大量独立 ownership/layout。此时“异步写盘”仍可能先被
blocking D2H、全对象序列化和 metadata fan-out 卡住。

更通用的接口不是让 storage engine 理解每种 framework object，而是在训练 runtime 与 data movement 之间
加入可组合 state provider：

```text
logical checkpoint manifest
→ provider per state family / owner rank
→ expose placement, byte view, serialization need and persistent-layout hint
→ coalesce fragmented tensor shards; serialize only objects that require it
→ stream available chunks across GPU → host → persistent tiers
→ append layout metadata and commit only a globally consistent checkpoint
```

Provider 拥有对象语义、offset 与 composition；movement engine 拥有 chunk scheduling、tier bandwidth、
backpressure 和 completion。Forward/backward 中 parameter 与 optimizer state 的不可变窗口可用于 lazy D2H，
但这不是任意时刻都可复制：optimizer update、pipeline boundary 和 provider capture epoch 必须对齐。流式布局
还新增 partial-file recovery、metadata-tail durability、provider ordering、host-pool exhaustion 与 restore-path
兼容性。Opaque serializer 在小状态、跨版本兼容优先或 provider ecosystem 不成熟时仍更简单；优化 save
throughput 也不能替代真实 restore、reshard 和故障注入测试。

## 保存频率是故障成本权衡

每 `I` 个 steps 保存一次：

- `I` 小：丢失工作少，IO 与 pause 更频繁。
- `I` 大：训练效率高，故障后回滚更多。

若故障在区间内近似均匀发生，平均丢失工作约为 `I/2` steps。实际选择还要考虑 save duration、failure rate、checkpoint size、恢复时间和 storage budget。

这个权衡可以用一个简单近似看清。令 `tau` 为两次 checkpoint 之间的有效训练时间，`C` 为一次阻塞保存耗时，`M` 为平均故障间隔；在故障稀少、参数近似稳定且忽略重叠与重启费用时，时间损失比例约为 `C/tau + tau/(2*M)`。前项是周期保存，后项是故障率乘平均丢失工作；令导数为零得到 `tau ≈ sqrt(2*C*M)`。这只解释为何保存成本越高宜更稀、故障越频繁宜更密，不是异步、多层复制或相关故障下的通用最优间隔。实际 `I` 还要用 step 时间换算，并以最后 durable commit 而非 API 调用时刻计算暴露窗口。

公式中的 `M` 应由目标作业暴露于中断风险的训练时间与去重后的回滚事件估计，不用每卡 ECC 计数、整集群的聚合错误间隔或 GPU 小时直接代入。[一份 A100 超算观测](https://arxiv.org/html/2508.03513v1#S3)中，每卡双比特错误较多的系统，按小时归并的集群事件间隔反而较长；两个分母不同，不能据此排名作业可靠性。将硬件事件与实际作业中断、最后持久提交、重启和重放记录对齐，排除不影响该作业的错误与重复上报。事件稀少或成簇时，先保留已验证的固定保存策略，用多个合理故障间隔做敏感性检查。动态改变保存周期还要额外验证错误监控、误报、写入和重放的全费用；原研究没有实测动态策略。

<!-- source-family:SF-2025-ARXIV-2508-03513 -->

重要 milestone、训练结束和 preemption signal 可以触发额外保存，但 signal handler 不能假设在任意算子中间都能形成一致 checkpoint。

选择保存路径时还要拆开正常训练开销与故障后的不同阶段：发现故障、找到有效 recovery generation、恢复状态、重建 process group/通信机制，以及重放丢失工作。只比较 state restore 时间，会漏掉进入恢复前的等待和重新形成可执行 topology 的代价。共同的 group 重建成本不改变两个 restore 路径的绝对差，却会压缩它们的相对恢复倍率；周期保存、内存副本与有预警的 emergency save 因而要连同 failure interval、lost work、信号覆盖和稳态成本选择，不从最快 load 单项排名。<!-- source-family:SF-2026-ARXIV-2610-07688 -->

这些阶段须分别标明实测、解析下界或敏感性假设，能读回状态不等于 survivors 已完成恢复。[受限 crash harness 的 timeout 干预](https://arxiv.org/html/2610.07688v1)表明，约定 process-group watchdog 可以决定观测检测时间，而不是训练拓扑天然需要同样长的等待；缩短 timeout 又须另验误报与实际通信尾部。预警不足时 JIT save 不保护该次 crash，减少同步后更多 samples/s 也不自动改善 loss progress。绝对成本应在目标 workload、状态量和完整恢复链上重测；只有解析恢复或简化 proxy 时，保留持久 checkpoint 与实际 orchestration，不签发完成恢复或生产容错保证。

对于以随机种子和标量更新日志表示每一步的零阶微调，逐步记日志比保存完整参数轻，却不能据此认为恢复是免费的：从最初状态重放的成本随训练步数增长；若为了加速跳过实际执行的原地扰动顺序，浮点舍入又会让恢复轨迹偏离原过程。条件性折中是让 CPU 影子状态按原操作顺序消费已提交日志，在 GPU 训练之外形成 clean-step 快照并异步落盘；故障后从最近已持久化影子状态重放剩余日志。影子副本只拥有恢复材料，GPU 的已完成更新仍是训练真值。它以 host memory、CPU replay 和持久化带宽换取更短 rollback，影子若跟不上 GPU 或存储积压就须增加间隔、定期同步或回退普通 anchor checkpoint。ZOCheck 的直接实验限于所列 L40S/A100、Qwen/Llama/OPT 及以 FP32、batch 16、长度 512 的零阶任务为主；其模型结果不能外推到普通一阶 Adam 训练，因为后者不能仅凭 seed 与标量日志重建更新。<!-- source-family:SF-2026-ARXIV-2609-27189 -->

### 精确恢复之外：有界近似恢复是一项显式选择

上文的同一 step 事务是需要精确 resume 时的基线。若后训练的持久化 I/O 已成为主要成本，而应用可以接受恢复后继续收敛但不要求逐步重现原轨迹，则可以选择更弱的恢复契约：按层累计参数漂移，变化达到阈值或超过最大陈旧步数时才持久化该层，并把该层权重与对应 optimizer state 作为不可拆分的恢复单元。故障后按层选取最近已提交版本，重建的模型因此可能混合不同 step 的状态。它不是“同一逻辑 step 的一致快照”，也不能借用精确 resume 的保证；manifest 必须保留每层版本、阈值、最大陈旧度以及全局数据/RNG 等状态的恢复策略，恢复验收要比较 loss 轨迹和最终任务质量。

这种选择减少写入量，却把代价转为混合时间戳的数值扰动、阈值校准、恢复重建和证明义务。层内权重与 Adam moments 若分属不同时间会额外破坏更新语义；即使二者配对，跨层组合也不等于历史上实际出现过的完整模型。作者在单节点八张 A100、1B～7B 模型、AdamW/ZeRO-3 的 SFT 实验中观察到恢复后质量接近基线；其理论分析采用凸损失与有界梯度等假设，规模扩展主要靠仿真，跨方法恢复比较还排除了方法特有的重建时间。故这只支持**有条件的统计恢复分支**，不证明大规模预训练、精确复现、任意 optimizer 或多节点故障下可以放弃完整 checkpoint。需要 bitwise resume、合规追踪或重要 milestone 时仍提交统一时间点的完整状态。<!-- source-family:SF-2026-ARXIV-2609-27193 -->

稀疏专家让选择可以细到层内：两个专家隔了同样多步没保存，处理过的 token 数却可能相差很大。[MoEtion v1 §4、§7.3](https://arxiv.org/html/2412.15411v1#S4)每步保存非专家状态，在本地拷贝和跨节点复制的预算内，优先保存自上次快照以来累计处理 token 较多的专家。恢复时，未入选专家读回各自上次保存的状态；读到的不是合成替代权重，也不是同一步的完整模型。累计 token 是可能遗漏更新量的代理，不能保证低流量专家不重要。复制落后、路由分布突变或多个副本同时丢失会缩小可用范围；应记录每份已提交状态的版本和失效域，并重验恢复后的任务质量。作者的 MoE-GPT 故障注入显示恢复后有暂时损失尖峰，该对照不等精确复现或普遍容错。需要统一时间点，或无法接受混龄状态的影响时，保原持久 checkpoint。<!-- source-family:SF-2024-ARXIV-2412-15411 -->

如果 stage 的权重已经完全丢失，近似恢复还可以更进一步：用仍存活、形状相同的前后 stage 的权重加权初始化中间 stage。这是生成一份替代权重，既没有读回历史权重，也不能重建丢失的 optimizer state 或更新轨迹。[CheckFree+ 的受限分支](https://arxiv.org/html/2506.15461v1#S4.SS3)在正常训练时就让一半 microbatch 交换首尾各自相邻的两个 stage，使端点丢失时可由已经学过替代职能的邻居补上；结构不同的 embedding 与输出 head 仍靠额外副本恢复。省下常态整网写入，不等于恢复免费：端点换序在无故障实验中也拖慢收敛，相邻 stage 同时丢失就没有所需的替代来源。作者在 124M～1.5B LLaMA 类模型及 H100 上模拟故障，在吞吐试验中还模拟跨地域链路；这些结果只支持在受测条件下用替代权重继续训练。要求精确复现、需要抵抗相关故障，或不能验证恢复后的质量时，仍保留一致的持久 checkpoint。<!-- source-family:SF-2025-ARXIV-2506-15461 -->

### 活进程 Continuation 与 Checkpoint-Restart 不同

有界近似恢复仍要从保存的状态构造新执行；另一种减少回滚的思路，是根本不丢弃仍然健康的进程上下文。这条分支依赖现存状态是否可用，而不是依赖磁盘快照有多新，故必须单独说明失败覆盖。

恢复也有不从snapshot重启的受限分支，但前提是进程还活着、异常能够被拦截，已有训练上下文没有被不可逆破坏。可以先把Python入口长函数按loop body拆成带异常barrier的cells，让它们共享原对象reference；失败cell退出调用栈后，按异常或批准的代码修改位置合成尚未完成的procedure，再在保留context中继续。这不同于热改正在执行的frame，也不同于复制一份已提交的in-memory checkpoint。[DaiFu的有限恢复对照](https://arxiv.org/html/2507.01628v1)支持这种开发期continuation更新，但程序位置不等于一致optimizer step，语句重试也不会撤销已改参数、数据cursor、随机性或外部副作用；原非幂等scope失败正说明修代码不能自动修旧状态。多rank仍须确认通信context和共同边界，不能由等待barrier宣任意collective故障可恢复。AST变换、变量间接访问、人工debug/patch、状态与质量回归均付费，秒级restore不含完整故障诊断或到最终质量的时间。进程消失、context损坏、编译域不兼容或副作用无法核清时，退回可信durable checkpoint、独立修复与受控重跑；保留代码/runtime版本和实际恢复边界，不用“继续跑到末尾”批准exact resume。
<!-- source-family:SF-2025-ARXIV-2507-01628 -->

### 从持久 Checkpoint-Restart 到在线 Topology Repair

持久 checkpoint 的首要价值是跨作业、跨集群和灾难故障后的可恢复性。它把恢复点放在独立 storage 中，
故障域清楚、保留周期长，因而在故障较少、没有 spare capacity，或必须抵御整个节点组丢失时仍是默认分支。
代价是保存间隔内的 replay、作业重启、排队以及从 storage 恢复完整状态。

当大规模训练中的 fail-stop 节点故障变得频繁，而网络与 host memory 仍有可覆盖余量时，可以增加一条更短的
在线恢复路径。关键不是把同一份 checkpoint 更频繁地写盘，而是持续维护一个 **已提交的内存恢复世代**：

```text
completed optimizer step k
→ asynchronously copy full local rank state to ping-pong host buffers
→ replicate only non-reconstructible optimizer shards to another failure domain
→ commit generation k only after local and peer state are complete
→ on permanent node loss, quiesce at a step boundary
→ attach a spare, rebuild groups by logical shard identity
→ reconstruct parameters from healthy peers and optimizer state from replicas
→ resume from the last committed generation
```

这条路径把“恢复整个作业”缩小成“修复 topology 与缺失 shard”，但不会删除 checkpoint 语义。它必须额外维护
recovery generation、parallel-layout identity、local staging/committed buffer、replica failure-domain placement、
failure classification、spare admission、group epoch 与 logical shard mapping。

若当前 step 的复制未完成，系统必须回到上一 committed generation，不能把半写 buffer 当作新状态。若 owner 与
所有 replicas 同时丢失、错误属于 silent corruption，或 control plane 无法形成唯一新 topology，则应降级到持久
checkpoint，而不是继续猜测。增加复制因子可降低丢失概率，却线性消耗 host/network 容量，并要求 replicas 跨 rack、
power 或 switch failure domain 放置。

DeadPool 的作者实验在 Perlmutter 与 Vista、最多 512 张 A100 或 64 张 GH200、GPT-style 模型与注入故障下支持
“持续内存保护 + 在线节点替换”这一机制在其合同中可行；具体恢复时间与正常路径开销只属于这些平台、模型布局和
headroom 条件，不作为本章通用性能结论。它没有覆盖 silent corruption、软件语义错误、没有 spare 的集群或所有 replicas 同域失败。因此
在线 repair 是持久 checkpoint 之上的 `Layering / Dependency`，不能替代跨故障域的 durable recovery point。

当没有可立即接入的spare、但survivors仍保有所需状态时，恢复策略还可比较两条不同执行路径：暂沿原pipeline把失败位置的微批转给同stage的健康peer，或重新划分DP/PP、layer与microbatch后在剩余资源上重建plan。前者少付切换费，却可能耗尽原有bubble、长期拉低step吞吐并增加activation驻留；后者付搜索、状态搬移与通信域重建，才可能改善后续有效吞吐。[受限恢复规划](https://arxiv.org/html/2508.21613v1#S3)提示应联合核这段过渡与恢复后运行，而不能只比最快load或单步时间；原候选搜索/估计并未闭合任意故障间隔下的全局最优policy，不转抄成自动最优picker。Layer重合的最小迁移匹配也只减少被计价的搬运，不替代同一恢复世代的optimizer、RNG、cursor与collective identity；本项目仍要求在可核step边界形成一致状态、验证新group后再恢复。故障覆盖、同stage副本、memory headroom或数值轨迹不可靠时，停用候选plan并回退可信durable checkpoint/受控重跑，尤其完整stage已丢失时不能继续用失效分母估吞吐。Profile/search、等待、全部state与通信重建、失败回退和独立质量检查都计费，单一Ascend原型加模拟对照不证明生产故障、无OOM或收敛无损；故障较少、任务短或重建无法摊销时，固定plan与持久恢复仍合理。
<!-- source-family:SF-2025-ARXIV-2508-21613 -->

有备用 rank 仍有两条不同恢复路径：把已提交的状态副本接回组内，或让备用 rank 平时就随同一步的聚合梯度推进。[FlashFix](https://arxiv.org/html/2612.24905v1)考察第二条：覆盖的单 rank 故障下，备用已持有相关状态；正常 rank 用可逆更新及浮点修正回退未完成的一步，再接入备机、从共同训练边界继续。换来的不是任意步都能精确倒放，而是在覆盖条件下不用临时传输整份 checkpoint。选择这条路前要一起验证备用进度、优化器状态、数据游标和通信余量，把热路径的额外流量、回滚和重做计入恢复账本。小型单故障注入不认证大集群故障域；备用滞后、同时失效或无法确认同一步状态时，回到可信持久世代。<!-- source-family:SF-2026-ARXIV-2612-24905 -->

若选择让healthy workers备份后也退出重启，恢复关键路径还可缩短通信初始化，而不改变恢复世代：把训练role/rank与较稳定的节点通信端点分开，先建立节点内通信，再将组间连接与状态加载重叠，避免每次都按新训练角色重建全部底层联系。[FFTrainer的受限分支](https://arxiv.org/html/2512.03644v1#S5)把状态恢复、通信就绪与镜像/依赖预置分别计时，不是DeadPool式原位挂spare，也不保证任意NCCL拓扑都可无痛复用。Logical shard到role、物理endpoint与group epoch仍须一致，未完成的state/load或组内就绪不能由连接存在代签resume。固定节点/网络与受测DP/PP/TP布局、host副本和带宽余量限定适用域；相邻副本共同丢失仍回durable checkpoint。预备连接/资源、镜像缓存、全部backup/加载/重建与丢失工作均付费，MTTR大幅下降也不能全归状态复制或当零稳态开销。角色映射、端点或通信资格不可核时，保完整process-group重建与可信持久恢复，不由轻量初始化批准exact resume、任意故障概率和生产零停顿。<!-- source-family:SF-2025-ARXIV-2512-03644 -->

资源变更已预先协调、旧GPU状态仍可读取时，也可不先落盘：按layer与TP切片的逻辑workload匹配新旧rank，把所需状态编成Send、Recv与Refer，后者只在原地复用并绑定已有tensor；再将逻辑rank与物理设备分开映射，合并迁移和去碎片的搬运。[受限GPU迁移分支](https://arxiv.org/html/2607.04749v1#S3)最小化的是所声明的state movement，不是全恢复时延或任意拓扑的全局最优。分chunk搬optimizer仍需临时headroom，通信group重建也不能从迁移计时中消失；loss曲线接续不证明RNG、data cursor和数值轨迹全部等价。计划迁移不提供状态已丢后的durability，真实恢复仍须一致step与完整状态校验。规划、buffer、全部通信/group重建及质量回归都付费；survivor状态、内存或映射不可靠时，保原layout、可信持久checkpoint和受控重跑，不以免IO批准任意故障下的容错或bitwise续训。
<!-- source-family:SF-2026-ARXIV-2607-04749 -->

### Failure Domain 决定 Checkpoint 的存储层级

把所有 checkpoint 直接写到远端持久存储，语义最简单，也适合恢复目标单一、训练规模较小时；但在大集群中，每次保存都支付远端带宽与同步等待，而进程、节点、机架故障需要的 durability 并不相同。更细的路径是把 checkpoint revision、failure blast radius 与 local、peer、remote placement 绑定：本地层负责低延迟重启，peer 层跨越单节点故障，remote 层才承担更大故障域与长期保留。

Tier policy 必须拥有 save acknowledgment、replica validity、promotion、reclaim 与 recovery selection，不能由各 worker 猜测“最近文件”是否可用。收益是把常见小故障的恢复开销从远端路径移走；代价是副本一致性、容量回收、相关故障和错误分层。任一层无法证明满足目标 failure domain 时，应回退到已确认的 remote checkpoint。现有 exact-v1 只在其披露的集群、故障频率、存储层级与恢复实验中支持该设计，不证明生产故障独立、跨机架带宽或尾部恢复时间。

<!-- source-family:SF-2026-ARXIV-2605-17821 -->

## Load 成功不等于 Restore 正确

不论最终选择 durable restart、近似恢复还是在线 repair，验收都应回到最初的恢复承诺：拿到了哪些状态，它们对应哪个版本，又是否真的能执行声明的下一步。格式可读、状态完整与行为连续是递进检查，不能互相代签。

恢复验证至少包括：

1. Manifest、required shards、size 与 checksum。
2. Tensor global shape、dtype、name 与 config compatibility。
3. Optimizer parameter mapping。
4. Scheduler、step、RNG 和 data cursor。
5. 加载后固定 batch 的 forward loss。
6. 至少一个 optimizer step 的 continuity。
7. 关键 Evaluation smoke test。

最危险的错误是 silently partial load：某些 keys 缺失后随机初始化、unexpected keys 被忽略，job 仍能运行。Resume path 应默认严格，warm-start path 才允许显式 exclusions。

在同样的布局与确定性条件下，先用同一个下一批次对照不间断运行的 forward，再比较一次完整 optimizer update；只对上 forward 说明当前权重能运行，不能发现错位的 moment 或学习率。若改变并行布局或数值次序，需要先写明允许的误差及恢复承诺，不能要求任意实现逐 bit 一致，也不能因此免掉状态和行为的检查。

## Checkpoint 转换与发布

保存成功还没有回答“选择哪一个版本”。独立验证集上逐个生成最清楚，却会增加后训练期间的评价成本；若训练已经记录每题多条回答的 log-probability 与 reward，可在最近若干 step 的窗口内，按长度归一负 log-likelihood 选取高不确定问题，再用这些问题的平均 reward 为 checkpoint 提名排序。[一个受限日志选择器](https://arxiv.org/html/2511.09864v1#S3)展示了这条替代分支，但高 NLL 只是当前 policy 的困难度代理，不是答案错误或泛化能力的真值；窗口、top-p 比例和训练人口共同决定选点。原实验用 MATH-500 选比例又报告同一集合，故该部分不是独立测试，也不能由“没有额外 forward”推出完全免验证。日志采集、排序、超参校准与候选的独立最终回归仍计费；模型、数据或 reward 改变后应重验相关性，代理失效时保留独立验证选择与最后已验版本，不让训练分数直接取得发布资格。

<!-- source-family:SF-2025-ARXIV-2511-09864 -->

当比较的不是哪个训练步，而是**同一训练步应怎样平滑权重**时，不必把评价摆动误认成新的训练轨迹。在线追踪一个预选 EMA 最简单，但事后改平滑宽度就可能得重跑训练。[EDM2 的发布实现](https://github.com/NVlabs/edm2/blob/d8299d3c6a037da7e97a3feb013c679d4cde07ba/reconstruct_phema.py#L85-L145)在一次训练中保留多种时间权重曲线的快照；选一个已经保存的目标时刻，只用此前及该时刻的同次运行快照，根据它们的曲线拟合目标 EMA，再组合参数。发布代码用 FP32 累加参数、转 FP16 输出，buffer 则取最后处理的输入，不跟权重一同拟合。产物要记源快照、目标时刻、平滑系数和数值格式，再单独做评价与发布验收；它不是可恢复 optimizer、RNG 或数据游标的训练 checkpoint。快照稀疏、拟合差或存储压力大时，预先保留少数在线 EMA 候选仍更合适；这种重建并没有向未来外推训练步。<!-- source-family:SF-2024-NVIDIA-EDM2-PHEMA-RELEASE -->

### Weight Trajectory Extrapolation 只能产生 Checkpoint Proposal

选择已有版本不改变参数；把多个版本平均、沿变化方向外推或从多个 task deltas 合并，则是在生产一份新候选。令 `theta_0` 为共同基座，`theta_i` 为第 `i` 份源权重，`alpha_i` 为其组合系数；一个最简单的参照是 `delta_i = theta_i - theta_0`，候选为 `theta_candidate = theta_0 + sum_i alpha_i * delta_i`。当系数和为 1 时，它等于源权重的加权平均；否则还保留一份基座系数。无论选哪种，参数线性组合都不意味着模型函数或能力线性组合，因而候选要经过新验收，不能沿用任一 parent 的发布资格。

完整 RLVR step 按序执行最清楚，却可能在短轨迹呈低秩变化时重复昂贵更新。可以把若干 weight revisions 视为状态序列，拟合低秩方向并外推 candidate checkpoint；proposal builder 只拥有候选 weights，artifact registry 不得直接 commit。Held-out training/evaluation、数值稳定性、参数约束与可加载性共同决定 admission，并始终保留最后完整 checkpoint fallback。

外推减少部分 step 成本，却可能放大曲率变化、reward drift 和低秩假设误差；一项检查失败就回退正常训练。`arXiv:2605.21468v1` 的 §3 与 §4 只支持作者 RLVR 轨迹和实验；§6–§7 不证明长 horizon、不同 optimizer 或新 reward regime 中仍可安全外推。

<!-- source-family:SF-2026-ARXIV-2605-21468 -->

方向估计也可以先消除同一训练轨迹的局部摆动，再做外推，而不是直接把原始 checkpoint 的最大变化方向当作下降方向。[Extra-Merge 的受限分支](https://arxiv.org/html/2605.26484v1)先平均相邻 checkpoints，再对最近若干份平均产物作 PCA，沿时间推进的首方向提出候选，并用 validation line search 选择步长。这里平均负责平滑、PCA 负责估计方向、验证集负责选点；局部首成分解释率高，不证明整条真实训练轨迹是一维直线，river 理论还依赖局部恒定方向、噪声和谱间隙等条件。相同下游题目兼作搜索 indicator 时，所报提升不能再当独立最终测试；保存与平均、参数内积、每个候选的验证和目标 artifact 回归均需计费。曲率、方向或独立质量失配时，保留最后已验 checkpoint 或普通平均，不由“无需梯度更新”签发免费收敛或发布保证。<!-- source-family:SF-2026-ARXIV-2605-26484 -->

若变化来自数据域随时间漂移，候选也可由多个时间域的参数版本构成，而不只外推同一训练轨迹。一个[受限专家平均分支](https://arxiv.org/html/2509.26045v1#S3)从共同base出发，以重要性约束得到同架构的逐域experts，将参数差投到低维坐标并外推目标时间，再按预测距离配权，合并成单一候选；它不是按请求路由多个模型，也没有观察未来真实最优权重。距离只是选择代理，权重平均近似输出ensemble还依赖局部参数与光滑条件，突变域或不兼容坐标不能继承这条解释。旧域数据、重要性状态、多个快照、坐标预测与每次刷新合并都增加离线成本，不能由最终单模型推理推导零适配费用。原证据限平滑漂移下的分类模型，部分任务反退；候选仍须独立未来域与旧能力验证，预测或归一退化时保留最后已验版本、普通平均或重新适配，不把时间外推当作发布保证。

<!-- source-family:SF-2025-ARXIV-2509-26045 -->

合并的候选池也可以保留不同评价指标与训练时点，而不每个域只取一个最佳checkpoint：从共同base保存各metric最佳及周期快照的task deltas，按ego、surrounding、interaction等语义模块分组，以目标域训练loss分别学习系数，再形成一份模型。[IMMP的受限分支](https://arxiv.org/html/2507.04790v1#S3)把候选生产、组权与目标监督分责，部署一份权重不等无需目标标签或全部源训练免费；任换base不变还需系数归一等资格。候选/参数对应、模块分组、目标人口与merge/FT应共同版本化，更多快照可退，部分target-only更好；作者CR量尺与真实碰撞对象对应未闭，不由此授控制安全。全部源训练/选点驻留、target合并/恢复和新旧域回归均计费，×1推理FLOPs只相对多模型ensemble；支持、坐标或净质量失配时，保单个已验checkpoint、普通平均或明确target适配，不由模块权重批准无遗忘和全生命周期省费。
<!-- source-family:SF-2025-ARXIV-2507-04790 -->

### 参数坐标决定能否平均，冲突代理决定怎样提名

上式默认各位置描述相容的参数角色。同一训练轨迹或共同基座能提供较清楚的对应关系，但不能保证变化互补；独立预训练则连内部坐标都未必对齐。先检查坐标，再讨论哪些增量值得保留，能避免把“tensor shape 相同”误当成“对应知识可以相加”。

即使共享基座，直接加和也可能抵消同一坐标上的异号更新；直接平均还会把近零贡献计进均值分母。[TIES-Merging](https://arxiv.org/html/2306.01708v1#S4)先在各任务向量内按各坐标增量的绝对值裁去小分量，再以每个坐标上剩余增量之和的符号选方向，只平均同号且非零的增量，最后缩放并加回基座。

例如在某一坐标，裁剪后各任务增量为 `[+2,+1,−4,0]`。虽然两项为正、只有一项为负，增量之和却是 −1，选的是负方向。只剩 −4 参与平均，缩放前得到 −4，而不是全体平均的 −0.25，也不是按多数票选正后得到的 +1.5。这里“谁决定方向”和“谁进入分母”分属两步。

改变阈值可能改变参与者及均值分母；同号只是冲突代理，不是任务互不干扰的证明。T5-base 在不按目标验证集调参时低于同口径的 Task Arithmetic。源权重读取、阈值和倍率选参均计费，新旧任务分别做独立回归；普通线性组合若已过回归可继续使用，两种合并均未过则保留已验原模型或不合并。该规则不对齐异基座坐标；即使基座相同，也不要直接用在未经对齐的 LoRA A/B 因子上。
<!-- source-family:SF-2023-ARXIV-2306-01708 -->

若两个多模态模型部分模块有可核对的共同预训练来源，但其余结构不同，可以固定交付架构，只在角色对应的参数上插值；即使源于重复模块，也要核对角色，找不到对应就保留目标参数。[AdaMMS 首版](https://arxiv.org/html/2503.23733v1#S3)在少量无标签输入上比较相邻插值系数的回答变化，提名较稳定的候选；稳定也可能是共同错答，论文还复用了测试输入子集，不能把选参结果当独立验收。作者对照中 OCRBench 或 TextVQA 仍可低于原模型，换交付方向也不能假定效果对称。应计入参数映射与多候选推理，用另留数据复核新旧能力；回归不过就保留原已通过的模型。

独立预训的两份权重即使shape相同，也未必处在适合直接平均的内部坐标系。可先限定并验证不改变各端点函数的重参数化，再用校准loss搜索较低损失的插值路径；[受限dual-matching分支](https://arxiv.org/html/2606.23607v1#S3)让两端同时调整，而非固定一端作唯一target。Head/FFN permutation与连续QK/OV或residual变换各有资格，Norm数值、RoPE及tokenizer/维度兼容不能由抽象对称继承。端点函数保持也不保证中间平均模型相同，离散采样低barrier更非全部任务或连续路径证书，部分大模型仍有高barrier。双checkpoint、匹配/梯度、数据与所有路径/能力回归均计费；坐标、质量或预算不合时，保原checkpoint、普通同base merge或不合并，不由“同basin”命名批准免费能力聚合和发布。<!-- source-family:SF-2026-ARXIV-2606-23607 -->

融合两个从共同 base 出发的 task vectors，还可能需要任务不对称的筛选，而不只是统一平均。在受限 reasoning/task 合并分支中，分别用各自 calibration 数据的梯度幅度，选择 reasoning 向量的低梯度位置与任务向量的高梯度位置，再从双方集合都去掉 overlap，按缩放系数加回共同 base。这个 mask 是模型、loss 与校准数据依赖的转换 proposal；不同选择方向和交集排除不证明推理或安全知识已被定位到独立地址，也不保证参数互不重叠就没有行为干扰。[有限模型与mask消融](https://arxiv.org/html/2601.05560v1)支持该受测分支，同时提醒低攻击成功率可能来自输出崩溃；因此目标 artifact 要同时再验任务效用、reasoning、输出完整性和安全，而不继承源模型成绩。梯度采集、筛选与发布矩阵都有成本；共同 base 不同、校准迁移或回归未过时，保留源 artifact、原合并方法或不合并。
<!-- source-family:SF-2026-ARXIV-2601-05560 -->

训练时为恢复保留的Adam二阶历史，也可以成为构造新合并产物的输入，而不再临时访问原训练数据重新估计每个位置的重要性。[受限的同基座合并分支](https://arxiv.org/html/2509.11167v1#S4)用二阶统计与task delta平方提出保留mask，未选增量回到共同base，再以由统计导出的正对角权重聚合；这是分别决定保留哪些变化、怎样加权的两个代理，不是精确Fisher或完整task loss的最优解。历史来自不同训练人口、尺度、batch与optimizer时钟，故base/参数坐标、loss口径、EMA版本、mask和聚合配置都须随新artifact保存，不能只交接无来源的统计矩阵。用行列统计近似二阶数组可节省这一构造输入的存储，却可能改变排序和权重；该近似也不替代原checkpoint恢复所需的完整状态。更多保留位置或较相似的统计图不保证能力可无损叠加，有限对照仍有任务和压缩反退。源专家训练、统计保存/重建、密度搜索及目标模型的独立效用和保留回归均计费；统计身份或任务验收失配时，保留完整合并输入、普通平均、独立专家或不合并，而不让局部几何代理取得发布资格。

<!-- source-family:SF-2025-ARXIV-2509-11167 -->

对共同base、相容坐标下的task deltas，合并时也可先改变冲突的惩罚形状，而不只给每个坐标一份固定importance。若候选与某task delta的差沿该task方向仍很大，二次能量会让这份残差持续主导；以log(γ²+r²)替代该方向残差的平方，则大残差的梯度影响不再线性增长，形成待验的稳健合并proposal。[受限的Cauchy能量对照](https://arxiv.org/html/2607.01689v1#S4)支持讨论这份目标选择，不认证残差真来自某普遍Cauchy分布、模型功能被独立定位或所有任务均改善。当前v1 HTML的原目标、加ridge的fixed-point式和算法scale并未闭成同一执行配方，局部非严格L界也不授唯一或全局MAP；不能据此替作者补出已证算法。它还要求离线同时访问同架构experts，支付加载、残差/迭代、scale选择与全部parent能力回归；语言与视觉切片仍有反退，局部合并耗时不等完整训练或服务净速。目标、数值或保留质量未闭时，保普通已验平均、独立expert或不合并，不由更低残差批准免费能力叠加与发布。
<!-- source-family:SF-2026-ARXIV-2607-01689 -->

同基座增量很稀疏，也不表示可把两个后训练产物直接叠加。应先在同一dtype与阈值下分清未变化、单方private、同向overlap和反向conflict，再决定不同区域的规则；一种受限分支仅在反向冲突位置，在校准数据上分别对各源模型计算对角梯度平方分数，选择保留哪一方。它不同于复用optimizer历史，也不把较高局部敏感度当作更正确的任务或独立知识地址。

[稀疏RLVR合并的有限反证](https://arxiv.org/html/2606.18521v1#S5)中，低冲突率仍伴任务退步，仲裁与private-region稀疏/缩放也未普遍超过较好parent；二维activation密度更不证明weight空间的因果路径。该证据限共base的1.5B/7B双模型，SFT与RLVR来源训练未完全匹配，完整private增量拼接的印式也不直接作可执行配方。全部源训练、校准前反向、mask/尺度搜索、合并与各parent能力回归均付费；校准、坐标或保留不稳时，保普通平均、独立源artifact或不合并，不由稀疏率和proxy分数授免费能力聚合。<!-- source-family:SF-2026-ARXIV-2606-18521 -->

对同一基座、架构与张量坐标兼容，且均已完成后训练与对齐的最终 checkpoints，统一平均是成本和语义都容易解释的起点，但总体分数接近不等于各能力类别互补。另一条受限分支是在类别评分矩阵中寻找低相关的能力切片，从各切片选择 checkpoint experts，再搜索非均匀平均系数；因此“平均哪些模型”和“用什么权重平均”必须与用于选择的类别样本、评分及搜索过程一起成为 artifact build 的输入，而不能只记录最终权重文件。[同基座 checkpoint 的受限对照](https://arxiv.org/pdf/2511.13254v1)区分全体均匀平均、选定子集均匀平均与选定子集加权平均，支持这个选择分支，不证明任意架构、任务或弱互补类别都获益；其公开榜单分数参与选择和调权，独立开发集只是后续建议，不能把所报结果当测试独立的泛化证据。候选加载、类别评价、系数搜索及目标验收仍有费用，“不再训练”不等于零成本。由此推导的发布要求是保留 source checkpoints、子集与系数、选择人口和 scorer lineage，再按第 66 章分离开发反馈与独立最终验收；类别样本不足以分辨互补、回归不稳或验收失败时，保留均匀方案、单一已验模型或不合并，而不是让搜索结果直接取得 release 资格。<!-- source-family:SF-2025-ARXIV-2511-13254 -->

反复合并大批兼容checkpoint时，瓶颈还可能是读取全部experts，而不只是选择系数。可先用既有catalog中的block norm/sketch与覆盖信息，在共同base、张量坐标及物理read-unit成本下提出预算mask，只物化选中的delta，并将plan、实际读取和目标artifact谱系分别保存。[MergePipe的受限分支](https://arxiv.org/html/2605.29489v1#S3)在固定且不随mask变化的系数下，对省略delta给参数范数误差界；selected-only重归一另有系数漂移，TIES/DARE等非线性或随机算子不能继承同一界，参数接近更不保证能力保持。预算成立还要求执行实读不超过同口径计划；实测有actual大于pre-plan，缺完整cap审计时不能宣运行自动守预算。catalog初扫、base/output、规划、完整合并与独立质量验证均付费，少read在小池或算子占优时墙钟收益很小，任务质量亦可反退。读预算、坐标或质量不合时，保留全量merge、单一已验checkpoint或不合并，不让省略块数、manifest存在或发布伪码自行取得release资格。<!-- source-family:SF-2026-ARXIV-2605-29489 -->

### 格式转换与在线交接：让目标消费者接收到同一候选

上述分支解决产生、选择哪份候选；下一层才是怎样交给 runtime。即使选择完全不改参数，源端 layout、内部命名和目标数值表示仍可能不同。候选生产与格式转换必须分账，否则无法定位输出变化来自合并本身还是 loader 的解释。

Training checkpoint 可能使用 sharded tensors、optimizer-specific format 和内部 names。Inference runtime 需要：

- Consolidated 或目标并行布局 weights。
- Runtime 支持的 dtype/quantization。
- Model config、tokenizer 与 generation metadata。
- 去除 optimizer、RNG 和 data state。

转换是新的 artifact build：

```text
training checkpoint
-> validate
-> transform / merge / quantize
-> runtime artifact
-> equivalence Evaluation
-> register and release
```

LoRA merge、TP reshard、tensor-name mapping 和 quantization 都可能改变输出。转换完成必须重新验证，不应把源 checkpoint 的评估结果无条件继承给目标 artifact。

在线权重交接还要覆盖实际消费这些参数的全部模型路径，而不只是主模型的load调用。推测解码运行时可能另持有draft model和加载后构建的表示；只刷新target，或只复制draft原始tensor而未按其配置执行post-processing，都不能据此宣布运行状态已更新。[checkpoint-engine的一项V2修正](https://github.com/MoonshotAI/checkpoint-engine/commit/0ac607299eb711cdd6b164e9eba04a7ade9cf98b)为get_draft_model路径补load，并在相应后处理分支使用draft_model_config。这是具体消费路径的正确性修复，不证明所有双路径组合、跨rank原子发布或输出等价。增加loader适配、派生状态重建与回归的费用后，仍须在切换前检查目标版本和固定输入；这些是部署验收要求，不是该补丁已验证的保证。拓扑或后处理语义不明时，保留已验证的完整加载与旧版本，而不以IPC传输完成代替生效。<!-- source-family:SF-2026-MOONSHOT-CHECKPOINT-ENGINE-PR112 -->

统一汇集并向每个接收方发送整份参数，接口简单，完整校验也比较直接，模型较小或 loader 不公开自身布局时仍然合适。但即使每次都要交付一份完整的新权重，也不必让每张卡收到完整模型。训练端和 rollout 端对同一逻辑参数有不同分片时，先让目标 loader 声明自己实际接收的层、专家或受支持的张量切片，源分片 owner 只把各接收方所需的部分写入暂存区。这样省掉的是训练端集中汇集和接收方用不着的传输，不需要双方已经持有同一个旧版本。要付的成本是来源与目标坐标映射、暂存区、分片完整性验证，以及跨节点写入的协调；布局不能表达的张量仍可交给完整 loader。

[verl v0.10.0 的受限实现](https://github.com/verl-project/verl/blob/v0.10.0/docs/advance/sharded_nixl_weight_sync.md)把逐桶接收、校验及装载和恢复生成分开：部分失败时参数可能已经混代，管理器不能放行；先等失败轮的在途写停止，再完整同步一轮。这里是受管理的恢复入口，不是装载时处处原子；vLLM 的 rank-local TP 切片只在相应 loader 和普通 BF16 等条件下启用，不能因分片直传就继承量化或任意并行布局的兼容性。<!-- source-family:SF-2026-VERL-0100-SHARDED-NIXL -->

上面的分片直传改变谁发送、谁接收；若更新频繁（尤其是跨区域时），且双方已有同一提交版本，还可以改变每次要发送的内容，只传 changed bits。训练 shard 先映射到 canonical tensor coordinates，再由唯一 source owner 投影到目标 loader 的存储位置；只有转换和 dtype 保持存储位、写入范围不冲突时才用 XOR，其余位置绝对覆写。省下的是更新传输，不是源 baseline、全模型比较、转换或目标装载。

Delta 要求所有 receiver 以同一 baseline 应用固定 candidate：XOR 必须去重；失败先隔离并等待旧写入停止，再对完整 changed set 作 absolute overwrite；新 receiver 先恢复已提交全量版本。Device apply 与所需 ACK 完成后才原子提交版本、推进 source baseline，KV 每次 transition 失效。[NeMo-DCR v1](https://arxiv.org/html/2610.08430v1)只支持 fail-stop、可信通道与可用且 fenced 的控制面。比较、host staging、drain 和 apply 仍付费；无法满足 loader 条件或变化密集时保留 dense refit，合成1T扩层及 transport-only 对照不授通用端到端 RL 加速。<!-- source-family:SF-2026-ARXIV-2610-08430 -->

### 组合运行图不等于合并一份权重

前面 delta、mask 与平均分支都意在构造一份目标权重。若保留多个组件并在 forward 中组合它们，交付对象就从参数文件扩展为运行图，不能把静态合并的单模型成本和加载条件直接搬过来。

组合模型的产物也不一定是一份已平均的权重：可保留冻结的外部encoder，把其输出映射到目标decoder输入空间，再由输入内容与语言标识产生两路正scalar权重，将映射表示和原目标embedding一起交给decoder。这里目标侧只需读取输入embedding，并非为取特征先运行完整reasoner；但外部encoder、映射/gate、边界tokens和decoder仍共同构成运行产物，不能按静态checkpoint merge只交一份融合参数。

[ST-Merge的受限多语对照](https://arxiv.org/html/2606.19002v1#S3)支持输入条件化组合与固定融合分别验收，不证明gate已识别真实语言理解/推理能力或任意backbone可直接拼接。各语言仍有反退，语言ID、tokenizer、feature shape与训练阶段都须绑定；总计时表的相同舍入值也不授每请求零开销。源模型驻留、外部编码、桥接训练/前向、扩展decoder输入与完整能力回归均付费；坐标、语言或净预算失配时保独立原模型、已验固定桥接或不组合，不由冻结权重和更高平均分批准单模型成本、免费知识相加或上线等价。

<!-- source-family:SF-2026-ARXIV-2606-19002 -->

第 66 章将进一步要求 equivalence Evaluation 绑定 source/target artifact、转换配置、runtime、dataset 与 scorer identity。只有证据可追溯到实际被部署的 target artifact，Registry 和 release gate 才能消费它。

### Deployment Artifact 的完整交接契约

Part V 接收的不是一个匿名 weights 目录，而是一组共同决定执行语义的身份：

```text
model architecture + exact weight revision
+ tokenizer / vocabulary / special tokens
+ chat template / generation and stop metadata
+ base model + adapter identity / merge state
+ dtype / quantization semantics / calibration identity
+ module mapping / structural rewrite / parameter transform
+ target runtime format + kernel and hardware capability
+ inference parallel layout + supported shape/context limits
+ source checkpoint / conversion / evaluation lineage
```

训练时的 `DP/TP/PP/CP/EP` layout 是 source checkpoint 的恢复元数据，不是
Serving 必须继承的部署拓扑。发布过程可以把 global tensors 重新映射为不同的
inference `TP/PP/EP` layout，但必须验证 tensor mapping、tied weights、router/
expert ownership 和数值输出。能在目标 runtime 中 load 只证明格式可读，不能
证明转换、量化、adapter 组合或 chat protocol 保持了原行为。

验证应分三层：未改数值表示的 consolidation/resharding 检查固定输入 logits
是否在预期容差内；量化或 kernel 变化使用明确质量阈值和能力回归；最终再通过
真实 tokenizer、chat template、sampling/stop policy 做 request-level smoke
test。只有这三层通过，Part IV 的 checkpoint 才完成向 Part V deployment
artifact 的交接。

### 量化 Artifact 为什么需要 Graph 与 Kernel 契约

把 weights 写成 4-bit 文件还不能唯一确定模型怎样执行。两个 artifact 可以有
相同 nominal bit width，却采用不同的：

- weight-only 或 weight-and-activation quantization；
- group size、scale、zero-point 与 calibration distribution；
- outlier / low-rank correction；
- target module selection；
- Q/K/V concat、projection split 或其他 structural rewrite；
- dequantize path、fused kernel 与 hardware capability。

因此量化 artifact 至少应表达四层契约：

```text
Numerical contract
  quantization method / precision / group / scale / correction

Graph contract
  target modules / parameter mapping / structural rewrites

Execution contract
  required kernels / backend / hardware generation / fallback

Evidence contract
  calibration / logits or quality regression / benchmark conditions
```

朴素方案是只保存 quantized tensors，让 loader 根据 tensor names 猜执行方式。
这在“逐个替换同 shape linear modules”的简单路径上可能工作，但遇到 fused
QKV、多个参数拼接为一个 kernel input，或一个高精度修正分支与低精度分支共同
执行时，tensor name 已不足以恢复图语义。顺序或 axis 猜错，shape 甚至可能
仍然合法，行为却已改变。

SVDQuant / Nunchaku 提供了一个具体边界案例。SVDQuant 用高精度 low-rank
branch 吸收 activation/weight outliers，再让低精度 branch 处理 residual；
Nunchaku 通过 fusion 避免修正分支的额外 memory traffic 抵消量化收益。通用
runtime 可以用 module replacement 保留原模型结构，但若要采用 fused QKV 等
structural rewrite，就必须额外记录参数如何 concat/split、由什么 kernel 消费。

这个案例的长期结论不是某个 Diffusers 字段，而是：**deployment artifact
必须能够重建经过验证的数值表示与计算图，runtime loadable 只是最低条件。**
第 49 章继续解释这些 graph/kernel 选择怎样转化为实际 GPU execution plan。

## 安全与 Provenance

Checkpoint 可能包含可执行 object serialization、custom classes 或外部 code dependencies。生产系统不应从不可信来源任意反序列化对象；优先使用受约束 tensor/state formats、allowlist 与 isolated conversion。

Artifact metadata 应连接：

```text
data versions
-> training run
-> source checkpoint
-> conversion job
-> evaluation report
-> registry version
-> deployment
```

这条 lineage 使回滚、审计、删除影响分析和模型比较成为可能。

## 本章在知识树中的位置

```text
Data / Pretraining / Post-training state
-> consistent logical step
-> sharded distributed checkpoint
-> resume / reshard / convert
-> Model Registry
-> Inference runtime artifact
```

本章把能力生产的参数变化变成可持久化资产。第 36 章从单个恢复点继续推导为什么训练要跨设备；第 39～41 章再处理 state sharding 和 runtime checkpoint lifecycle。

接下来读[第 36 章的单卡约束与通信语义](./36-distributed-training.md#单卡为什么会失败)时，可以把本章的共同 step 当作执行计划必须保持的不变量：切 batch、矩阵、层或 optimizer state，改变的是状态与工作放在哪里，不应悄悄改变它们共同代表哪一次更新。

沿 State 横线，本章把第 19 章已经出现的运行时模型状态问题扩展为带 logical step、version 与 commit boundary 的训练事务；第 42 章随后把同样的 identity、ownership 与 completion 问题应用到在线 request lifecycle。两者是状态原则复用，不共享 checkpoint 格式或提交协议。

## 从机制演进到系统设计

Checkpoint 从周期性磁盘快照演进到异步保存、内存 recovery generation 与逻辑 shard 替换后，恢复单位从整个 job 缩小为可证明一致的 committed state。可从健康副本或已验证日志重建的状态不必另行复制；其余恢复必需的 optimizer/model state，以及合同要求的 RNG、data cursor 等状态，都须有受保护的恢复材料。失败节点可按 shard identity 接管，但 corruption、错误分类和全局依赖仍要求持久快照。

更快恢复换来 spare capacity、复制流量、generation tracking 与更复杂的故障语义。状态一致性无法证明或失败不是 fail-stop 时，必须回退持久 checkpoint/restart；load 成功依然不等于 RNG、optimizer、data cursor 与外部副作用都正确恢复。

## 自检问题

1. Weights-only、resumable checkpoint 和 deployment artifact 有何区别？
2. Adam resume 为什么需要保存参数之外的状态？
3. 1B 参数的示例为什么约为 16 GB，而不是固定定律？
4. Distributed ranks 的 checkpoint 为什么必须属于同一逻辑 step？
5. Completion manifest 怎样防止读取半成品？多个 rank 对文件分别排序后，为什么仍须核验共同的文件集合与内容身份？
6. Resharding 为什么需要 global tensor metadata？
7. Data cursor 与 RNG state 分别影响什么？
8. 将快照生成间隔从 10 秒改为 20 秒，若单次写入仍需 15 秒，稳定负载下哪种积压消失？异步保存仍占用哪些资源？
9. Load 不报错为什么不能证明恢复正确？
10. Training checkpoint 转换成 runtime artifact 后为什么必须重新评估？
11. 为什么相同 4-bit nominal precision 仍可能需要不同 graph/kernel contract？

## 小结

Checkpoint 是训练系统的状态事务。模型参数只是其中一部分；optimizer、scheduler、randomness、data cursor、parallel layout 和 identity metadata 共同决定能否恢复同一训练过程。

分片、异步保存与分层存储提高可扩展性，也引入 commit、reshard、backpressure、failure-domain placement 和验证问题。只有经过严格 restore test，并为数值表示、graph rewrite、kernel/hardware capability 和行为证据建立明确的 artifact contract，checkpoint 才能从故障恢复机制成为可发布模型资产。

## Review notes

- `SF-2023-ARXIV-2306-01708`： [v1 §4 与附录表 4](https://arxiv.org/html/2306.01708v1#A1.SS3)支持按坐标选方向和不按目标验证集调参时 T5-base 的反例。附录与主表的对照数值不一致，仅采用同口径下低于 Task Arithmetic 的方向；未复现。见[当窗证据](../../papers/2023/06/06/README.md#ties-merging-v1)。

- W14 AdaMMS：[v1 §3、Algorithm 1、Tables 4–5 / §6](https://arxiv.org/html/2503.23733v1) 只采用单向映射与相邻候选提名，保测试输入依赖和任务反退；不采凸性或网格 oracle 的通用保证。未复现。

- `SF-2025-ARXIV-2508-03513`：Daily 2025-08-07，v1 §2.3–3.2、§4.2–4.3，2+2+2=6。仅采用每卡频次、集群事件间隔和作业回滚风险的分母区别；保缺测、聚集与无作业归因，不采表中冲突百分比或动态保存收益。见[复核记录](../../papers/2025/08/_sources/daily-20250807/REVIEW_20261122_5.md)。

- `SF-2025-ARXIV-2507-04790` — Tesla，Daily2025-07-09窗July8；本人§47/soleR119 exact-v1§3.1～3.4/Alg1/4.1～4.3/T1～3/C/D复用，2+1+2=5，仅多metric/epoch池→模块targetloss学权artifact gap深入。保目标监督、base归一条件、GameTHOR ADE.1165差.1003/更多池MR退、C碰撞对象未闭及全费；不采真实安全率/无遗忘/免源训，未核实现复现。PRE/SAVE/完整自读/同solePOST后到。

- `SF-2026-ARXIV-2607-04749`，[exact-v1](https://arxiv.org/html/2607.04749v1#S3)III/IV-A–G/VI，2+2+2=6；仅GPU Refer/virtualrank与coalescing，保计划迁移非durability、1.25×峰值/group外费与无完整数值连续保证；root实际必要/owner/完整PRE已通过并授局部位，实际POST以后到记录为准，未复现。

- `SF-2026-ARXIV-2607-01689` — Daily2026-07-04补Jul03；exact-v1 §3–6/T1–4/AppE，2+1+2=5，仅方向残差log-Cauchy候选目标-v固定quadratic的具体gap深入。当前v1 HTML Eq22/24 ridge、Eq23/Alg1 scale与非strict L界隔离，不采完整recipe/uniqueglobalMAP；保同base/同构、任务反退、122s/2A100 scope及全费。未全proof/核源码/复现，完整PRE由root核准，SAVE/selfread/sole实际POST以后到本日事实。

- `SF-2025-ARXIV-2511-09864` — Daily2025-11-15补Nov14；exact-v1 §3/Algorithm1、§4/§5.1–5.2必要，2+1+2=5，训练日志checkpoint提名/独立验收缺口深入。只采近期窗口ANLL困难度排序与reward提名，保MATH500校准再报告、≤1B/H100/3seeds及p/delta迁移限制，不授完全validation-free/发布或普遍最佳。未运行实现/复现实验；实际PRE/保存/POST状态以本日canonical及sole review为准。

- `SF-2026-ARXIV-2611-00589` — nov04_admission_calibration，Daily2026-11-04窗Nov03，2+2+2=6纠错采用域深入；本人首次必要实读[Guarded Compression exact-v1](https://arxiv.org/html/2611.00589v1#S3)§2–3全部核心/Alg1/Eq4–11（slice32 inspectparts255–623）、§4.1–4.7主要控制/直接反侧635–1030及§6 1107–1135。仅共享同w/g/metadata的首native更新差条件界、固定分区与精确escape；保Torch2.8 scalarFP32/decay0/有限域与舍入premise，Eq10不是框架machinechecked或任意kernel证明。120条件仅每架构4独立trainedseeds/嵌套fractions，后100own-gradient为dev描述而非轨迹或heldout等价；保H100/guarddouble、共同guarded基线、strictτ小binary64反侧、joint更慢/质量可退、payload-v-container与encode峰值/全I/O费用。不授AdamW/fused/分片普适或exact resume；未核附件细表、源代码/PTX、图像素或复现。root实际owner/完整原稿PRE后按唯一窄位真实SAVE；完整新增、直接两肩及本人注已自读，限定diffcheck通过，实际POST待root，不预I或DAY。

- `SF-2026-ARXIV-2606-23607` — Daily2026-06-24补Jun23；exact-v1 §2.1/2.3/3–4/A必要；只端点坐标资格/dual匹配与路径验收，保RoPE/Norm数值、离散λ非全路径和OLMo反侧、全准备费。2+1+2=5，小gap必要采用深入。未核代码/复现；root R25独立必要Source/实际owner/PRE通过，actualPOST只据本日canonical后到层，不授DAY。

- `SF-2025-ARXIV-2509-26045` — Daily2025-10-02补Oct01；[TEA exact-v1](https://arxiv.org/html/2509.26045v1)必要域B25/R51，2+1+2=5，参数版本来源/merge接口差额深入。只同base时间域候选，保source随机validation非未来、CDGTD的10%旧域buffer、全距离相等分母为零/PCA少域秩不齐、MSE局部近似与最坏bias/equal-variance有限前提及全费；不采用未来最优、LLM规模或净部署倍率保证。未核代码/复现；A30原稿/R66通过后root保存，Helmholtz R75唯一实际写后通过；仅同步既成，不预整日完成。

- `SF-2026-MOONSHOT-CHECKPOINT-ENGINE-PR112` — Daily2026-10-23，Oct22合入事件；[精确commit](https://github.com/MoonshotAI/checkpoint-engine/commit/0ac607299eb711cdd6b164e9eba04a7ade9cf98b)两hunk及worker上下文、PR112时间。2+1+2=5，实际正确性修正受影响域深入；只采V2 draft load与draft-specific后处理，不授任意双路径、原子发布、输出正确或性能。固定输入验收与回退为项目工程推导。独立reader必要Source/实际owner/精确PRE通过；root已保存单段，独立reader实际POST已通过，未运行代码或复现。

- `SF-2026-ARXIV-2605-29489` — Daily2026-05-30补May29，2+2+3=7；精确v1必要Source由唯一reader R39实际读，作者完整消费不第三抓；仅预算read/固定alpha省略与manifest接口，保actual>preplan未闭/selected-only漂移、TIES与DARE不继承、质量反退及全费，不授实际cap/功能无损/原子发布实现。R43当前owner/A21逐字PRE通过，root授本单段+本人note，作者真实保存后指定非writer reader R46已实际完整新增/完整直接两侧/本人注POST通过，窄位生效释放，本次仅行政同步既成事实；未核实现/复现。

- `SF-2026-ARXIV-2605-26484` — Daily2026-05-28补May27；作者实际[exact-v1](https://arxiv.org/html/2605.26484v1)§4–6/B必要配置与C3条件域，2+2+2=6，平均/PCA/validation分责长期缺口深入。只有限candidate分支，river/eigengap不授全局rank1，Pythia同下游indicator不当独立测试；全checkpoint/参数内积/line-search费与普通平均退路近文保留。reader必要Source/owner/逐字稿通过、root授21468后本单段与本人注，作者已保存待唯一实际POST；未核artifact/复现，不预DAY。

- `SF-2026-ARXIV-2605-23066` — Daily2026-05-26补May25；[Orbax exact-v1](https://arxiv.org/html/2605.23066v1) §2–5/C–E/F2–F3必要，2+2+2=6，typedseparable checkpointables/abstractconcrete与finalize具体差额深入。保异步返回非durable、20次隔离IO/小模型blocking反退及handler/metadata维护费，不授完整训练加速或optimizer等价。reader必要Source/actualowner/逐字PRE通过，root授两段及本人注，指定reader已实际重读保存正文、完整直接两侧与本人注，唯一非writer POST通过，窄位生效释放；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2605-09370` — Daily2026-05-13补May12；exact-v1 §§4.2/4.3.4–5/5及必要3.1，2+2+2=6，具体归因反证深入。只phase/path/RPCqueue-service诊断，不采128slot唯一因果、网络upgrade无效、粗样18s精确pause或2.7xchain-vs-session因果；保观察/配置/成本边界，未核内部frameworktrace/代码/复现。Source rootR10通过；逐字PRE/窄写许可已通过，正文/marker/本人注真实保存并作者完整局部顺读；root R13非作者实际POST通过，窄位释放。 本次仅同步已成事实，不重写机制或认证实现/复现、全覆盖或整日Gate。

- Daily `2026-10-08`：`SF-2026-ARXIV-2610-07688`，[FailBench v1](https://arxiv.org/html/2610.07688v1) IV–X受影响评价；142tuple中10直接恢复/继续、123analytical lower bound、9infeasible，process-group重建2–10s为敏感性假设。两节点8V100/FP32小型proxy与watchdog干预不授完整LLM/survivor orchestration；只采用恢复成本分账与测量人口边界。

- **Exploring Silent Data Corruption as a Reliability Challenge in LLM Training（arXiv:2604.00726v1；Status: Experimental）**：exact-v1 的故障注入支持“检测后重算最近 step”在作者三种 LLaMA 规模中的缓解效果；不证明检测覆盖率、跨硬件表现或生产长期可靠性。https://arxiv.org/abs/2604.00726v1

本章区分 weights-only、resumable 与 deployment artifacts，覆盖 model-state 容量、事务提交、distributed sharding、resharding、data/RNG state、async save、restore validation 和 RLHF 多模型一致性。本轮进一步将量化 deployment artifact 拆成 numerical、graph、execution 与 evidence contracts，避免把“有 4-bit tensors”误写成“已定义可部署执行语义”。具体 ZeRO/FSDP 参数生命周期留给第 39 章，GPU execution plan 留给第 49 章，框架 API 留给第 40～41 章。

Primary-source / official documentation 校验入口：

- PyTorch Distributed Checkpoint documentation: https://docs.pytorch.org/docs/stable/distributed.checkpoint.html
- PyTorch, "Getting Started with Distributed Checkpoint": https://docs.pytorch.org/tutorials/recipes/distributed_checkpoint_recipe.html
- Megatron Core Distributed Checkpointing API Guide: https://docs.nvidia.com/megatron-core/developer-guide/latest/apidocs/core/core.dist_checkpointing.html
- checkpoint-engine 官方 `examples/update.py` 的确定性文件分配与单文件 metadata 发布修订（2026-09-04 合入；本轮静态审阅，未运行测试）：[PR #103](https://github.com/MoonshotAI/checkpoint-engine/pull/103)、[PR #105](https://github.com/MoonshotAI/checkpoint-engine/pull/105)。
- SVDQuant: Absorbing Outliers by Low-Rank Components for 4-Bit Diffusion Models: https://arxiv.org/abs/2411.05007
- Hugging Face, "Bringing Nunchaku 4-bit Diffusion Inference to Diffusers": https://huggingface.co/blog/nunchaku-diffusers
- Diffusers Nunchaku Lite integration: https://github.com/huggingface/diffusers/pull/14100
- DataStates-LLM（composable state providers 与 heterogeneous streaming；作者实验边界）:
  https://arxiv.org/abs/2601.16956
- Belayer（Agentic RL 的 rollout/environment prefix-consistent recovery；Status: Experimental）:
  https://arxiv.org/abs/2608.14635v1
- DeadPool（持续内存恢复世代与在线 topology repair；Status: Experimental）:
  https://arxiv.org/abs/2607.01646

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2607-01646:start -->
- `SF-2026-ARXIV-2607-01646` — Daily `2026-07-03`；primary `arXiv:2607.01646v1`；Books review `books-review:SF-2026-ARXIV-2607-01646`。

  **已吸收的语义增量：** 新增证据边界：Persistent checkpoint-restart is not the only recovery branch. For frequent fail-stop node loss, the runtime can continuously maintain a committed in-memory recovery generation, replicate only non-reconstructible optimizer shards, and replace a failed node by logical shard identity. This reduces replay and restart scope but depends on spare nodes, failure classification and explicit fallback for corruption or replica loss. 该 delta 已进入 `books/part-04-training-system/35-checkpoint.md#L273`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-01646:end -->

- `SF-2026-ARXIV-2512-24511`：[exact v1](https://arxiv.org/html/2512.24511v1) §3.1 Polaris/Lustre setup、§3.2 tensor/request/file 粒度、§3.4 direct/cached 混合路径反证、§3.5 restore allocation/framework 对照。采用 I/O microbenchmark 与端到端 restore 的不同成本合同；真实 BLOOM3B/LLaMA7B/13B 的 4/8/16 ranks 与 8GB 连续 host-buffer 测试分开，不采用通用 34% 加速或 mixed-path 优势。必要原源与实际正文/邻接/末注已由 root 非作者复核通过；未运行代码或复现实验。

- `SF-2026-ARXIV-2601-05560` — Daily `2026-01-13`；[ReasonAny exact-v1](https://arxiv.org/html/2601.05560v1) §2–4。原评分保持，具体owner差额深入；采用同base BottomK/TopK双向overlap排除、mask calibration依赖与target回归；低ASR输出collapse反侧。未运行代码或复现实验；root实际必要源/现owner写前核通过并授窄锁；root已实际核正文/前后邻接及末注，非作者POST通过。

- `SF-2025-ARXIV-2511-13254` — Daily `2025-11-19`补充窗口Nov18；[Meta官方publication](https://ai.meta.com/research/publications/souper-model-how-simple-arithmetic-unlocks-state-of-the-art-llm-performance/)明确Nov18日期，仅作机构披露事件；[SoCE精确v1 PDF](https://arxiv.org/pdf/2511.13254v1) §3/Algorithm1、§4.1三对照/§4.2.3条件及§7.1支持同base、架构/张量坐标兼容且均已完成后训练与对齐的最终checkpoint的类别互补子集/系数选择分支；张量兼容不代替posttraining/alignment资格。公开榜参与选择，独立dev仅后续建议，不能授测试独立泛化/普遍鲁棒性；选择人口、artifact lineage、独立最终验收及回退是受此边界约束的工程推断，不冒原论文已验证release流程。晚v2的precision-collapse叙述不回填v1；未运行代码或复现实验，不授生产效果。Ohm独核§15真实非写入者POST通过；root独核§2实际读回接纳本项整合并释放Ch35窄锁，不代表Nov19日级验收。

- `SF-2025-ARXIV-2507-01628` — Noether，Daily2025-07-04补Jul3；[DaiFu exact-v1](https://arxiv.org/html/2507.01628v1)§3–6/Alg1–2/Tables5–8必要，2+2+2=6，活context continuation与durable恢复分责具体差额深入，必要原域沿Ohm57有效层复用。只采受限cell/barrier/原对象上下文恢复，不授exact-resume/任意fault/collective恢复或p不显著即等价；非幂等失败、同step/副作用条件、编译限制/全部费用近文。未看图像/核Python变换/分布式实现或复现；Ohm63正式PRE通过，按root协调的精确单段/本人注已保存，Ohm66真实非writer完整新增/完整两侧/本人注POST通过，现已生效并释放指定窄位，不授DAY。

- `SF-2025-ARXIV-2508-21613` — Godel，Daily2025-09-02补Sep01；[Odyssey exact-v1](https://arxiv.org/html/2508.21613v1)II-B/C、III–VI/Alg1/eq1–14必要Source，2+2+2=6。仅无spare恢复policy/reroute-vs重分plan与状态一致/过渡费用分责；保planner仅minstep/缺全间隔选择、Fi=Ndp边界、greedy非全局/weight非全state、真实Ascendvs模拟及全部费，不授optimal/生产故障或exact-resume。世代/consumer验收与退路为项目推导，未看像素/核代码/复现，不回投current Chameleon。Newton46实际必要Source/具体owner/本有限逐字PRE通过，root协调DeadPool完整在线repair末段后/FailureDomain标题前本单段/独立marker/本人注；已按稿保存，Newton50一次真实完整新增/直接两侧/本人注POST通过，指定窄位即时生效释放；不预整日DAY。

- `SF-2025-ARXIV-2509-03047` — Boyle，Daily2025-09-05补Sep4；exact-v1 II–IV/原建模式/T1–3/必要caption已实际读，2+2+2=6。只optimizer前/中phase→等待/停止→可恢复step交接；保DP完整state前提、sharding/标签完成与group身份、相关fault/持久退路及全费，不授任意一step精确恢复/scaleindependentSLO。未看图像素/核补丁或复现；root72必要Source/具体owner/原PRE与本精确位通过，本一段/独立marker/本人注已真实保存并自读完整两侧；root73实际非writer完整新增/两侧/本人注POST通过，生效释放。Bernoulli继任仅同步既成POST事实，不重读机制正文，不授DAY。

- `SF-2025-ARXIV-2509-11167` — Sep16补窗/Bernoulli；OTA exact-v1 §3–6/Eq1–12/T1–3/A/B2–3/D必要域，2+1+2=5，L89必要采用/唯一Ch35 gap通过。仅Adam历史作为新merge build输入，delta筛选与聚合代理/统计压缩、原resume完整状态和目标独立回归分责；保局部/条件理论、任务与rank1反侧、所有保存/搜索/验证费，未核代码/复现。L91纯PRE/root本次fresh精确窄位通过，已按原三项真实保存；Lovelace124唯一actual完整新增/完整直接两侧/本人注POST已通过，I19生效、指定窄位释放；本注只同步既成结果，不第三正文/Source，不预DAY。
- `SF-2026-ARXIV-2606-19002` — exact-v1 §3–4/T1–4/Limitations/A2T8，2+1+2=5深入；仅runtime复合artifact与静态weightmerge分责，保HB仅Embedding/全path驻留、局部多语反退/rounded费用及口径限制，未核代码复现，不授gate语义真值/无开销或普遍兼容。 sole必要/完整PRE及实际SAVE/fullselfread/独立POST均已通过（本日SUP_REVIEW R42–R64实际层）；仅同步既成状态，不另授DAY。

- `SF-2026-DEEPSPEED-0199-W44` — W44；1+2+2=5，8891/8876/8782核心及实际patch深入；仅master-v-moments/warmstart分责新增，BF16无offload之外不补验证。未本地运行/复现；本作者实际SAVE与完整自读后，唯一非writer实际POST以后到本周REVIEW为准。

- `SF-2025-ARXIV-2511-07035` — Daily2025-11-12补Nov11；GoCkpt exact-v1 §2–5/主T1/§7及定点恢复一致性字段必要由same sole R112首次实际备、writer消费，2+2+3=7，仅块版本+实际更新历史→CPU同终点重建/发布gap深入。保mixedprecision/gradient寿命/overflow与全state、CPU-GPU数值非自动等价、metadata-last非全rank原子、TG−TA符号/7–8步3T非4T、checkpoint频率/RPO混杂及全部费用；不采模板2026假DOI发表、bitwiseexact、零成本/任意恢复或普遍净速。未核全部图/代码/崩溃注入或训练复现；全文PRE/真实SAVE/fullselfread/同solePOST仅后到层，不预签。

- `SF-2025-ARXIV-2511-12376` — Popper，Daily2025-11-19补Nov18BJT；[BitSnap exact-v1](https://arxiv.org/html/2511.12376v1) §3–6必要、R45标准通过，1+2+2=5；仅packed delta/base依赖与另行FP32 optimizer量化的文件族/恢复合同gap深入。保2byte值/1bit mask假设与全部依赖开销、数值delta非逐bit证明、单GPU前台save非durable/RTO、6000步resume约4.5%loss反侧、warmup/base间隔及全encode/decode/staging/回归费；不采自动stage最优、Huffman下界或lossflat即精确恢复，未核实现/复现。实际先读后分的顺序偏差保本日canonical，不追认；完整PRE/SAVE/fullselfread/sole实际POST仅后到真实层，不预签。

- `SF-2025-ARXIV-2512-03644` — Daily2025-12-05补Dec04；exact-v1 §3.2–7.4/T4–7，2+2+2=6，sole R44。状态双代/uniqueoptimizer/FailureDomain NC复用，仅LCCL role-rank/节点连接-v-load关键路径差额深入；保healthy backup退出非DeadPool原位、128×4090/200Gbps/FP16/不同checkpoint频率、预拉image依赖占MTTR、相邻失效durable与概率文字反向，不授未来H100/32768GPU实测。未核实现复现；PRE/SAVE/POST以后到实际canonical。
