# 第41章 训练状态 Runtime Policy：以 DeepSpeed 为例

**Knowledge Tree:** Part IV Training System：模型能力如何产生
**Stable Knowledge Node ID:** `TRAIN-DEEPSPEED`
**Legacy Chapter:** Ch37
**Status:** 本版定稿

**Roadmap Intent:** 把 state sharding、offload、precision、communication 与 checkpoint 表达为可执行策略。

## 本章要回答的问题

第 39 章已经解释 ZeRO，第 40 章也展示 Megatron 的多维并行，为什么工程中还需要 DeepSpeed？Algorithm paper 中的 state sharding 怎样变成 parameter gather、gradient reduction、mixed precision、offload、checkpoint 和 monitoring 的可执行 lifecycle？为什么一个能启动的配置仍可能系统性错误？

本章的核心判断是：**DeepSpeed 的代表性价值是把训练状态、显存层级、collective 与 optimizer step 编排成 runtime policy。**配置文件不是独立开关集合，而是在共同定义 parameters、gradients、optimizer states 和 activations 在 GPU、CPU、network 与 storage 之间怎样流动。

本章聚焦 Training System。DeepSpeed 项目也包含 inference、compression 等能力，但不在本章展开；Part V 继续负责推理 runtime 的独立知识树。

## ZeRO 算法为什么还需要 Runtime

“Stage 3 分片全部 model states”只描述 ownership。执行一个 layer 还需要决定：

```text
when to gather parameters
how much to prefetch
when to release / reshard
how to reduce gradients
which rank updates each shard
how to expose full parameters to external code
how to checkpoint sharded state
```

这些选择决定 peak memory、communication overlap 与 correctness。DeepSpeed engine 的价值是把它们嵌入 forward/backward/step 生命周期，而不是要求模型代码手工管理每个 collective。

## Config 是 Executable Policy

一个 DeepSpeed training config 可能同时定义：

- Micro/global batch 与 gradient accumulation。
- Optimizer 和 learning-rate schedule。
- FP16/BF16 与 loss scaling。
- ZeRO stage、bucket、prefetch、persistence。
- Optimizer/parameter offload。
- Gradient clipping、activation checkpointing。
- Communication overlap、logging 和 checkpoint behavior。

这些项互相耦合。例如增大 communication bucket 可能提高 bandwidth utilization，也提高 transient memory；减小 micro-batch 降低 activations，却增加 accumulation 和更小 GEMM；offload 释放 GPU memory，却可能让 PCIe/CPU 进入 critical path。

因此 config review 应回答“状态何时在哪里”，而不只是字段是否通过 schema validation。

同一份配置会落到不同时间尺度：一次micro-step产生局部梯度，若干micro-step形成一次global update，而checkpoint只在可恢复的一致边界提交。决定参数何时更新的是optimizer/engine的共同约定，不是“又调用了一次backward”。平台、Trainer和engine若各自再执行一层accumulation或step，就可能在合法配置下得到错误的更新频率。

## Batch Invariant 必须显式推导

训练 global batch：

```text
B_global
= B_micro
  * gradient_accumulation_steps
  * data_parallel_degree
```

假设：

```text
B_micro                    = 2
gradient_accumulation_steps = 8
data_parallel_degree        = 16
```

则：

```text
B_global = 2 * 8 * 16 = 256 samples
```

若平台扩容使 `data_parallel_degree` 从 16 变成 32，而其他值不变，global
batch 变成 512，training recipe 已经改变。Runtime 能自动推导某些字段，
不代表平台应允许多个来源给出冲突值。

承接第40章的配置检查：若这次扩容只为缩短完成任务的时间，并不打算把目标从 `256` 样本改成 `512`，在保持 `B_micro=2` 时先验累积次数能否改为 `4`，再检查有效 token、归约和实际 optimizer step。这样重新确定的是更新的工作量；参数的分片、预取和驻留还要按接下来自己的生命周期验证。

提交前应选定一个 authoritative batch definition，并验证实际有效 tokens、loss normalization 和 scheduler assumptions。

例如两份micro-batch各有2和6个有效Token，其平均loss不能简单各占一半；若目标是全局Token平均，就应按`2/8`和`6/8`加权，或累计loss总和后除以8。样本数公式只说明如何组成batch，不能替代目标的有效Token分母。单卡reference与分布式配置应比较同一人口的一步梯度/更新，而不只是两条下降趋势相似的loss曲线。

固定了一次更新的样本和 loss 分母，仍可以选择何时归约梯度。每次 backward 就归约，能尽早释放未分片的梯度；当同一次更新必须做多次 backward 时，却可能为每次归约付出通信与调度开销。[DeepSpeed v0.19.2 的合并归约](https://github.com/deepspeedai/DeepSpeed/blob/v0.19.2/docs/code-docs/source/training.rst#coalesced-gradient-reduction)在支持的 ZeRO-2/3 路径让各 rank 暂存完整的本地未归约梯度，退出窗口时一起归约；ZeRO-1 本就到累积边界才归约，减少的是反复准备 bucket，不是再少一次通信。它不改变 optimizer 更新或全局 token 分母，但容量预算要计窗口内的本地梯度，不能只按稳态分片估算。不能把同一个累积窗口拆给多个上下文或在窗口内调用 `step()`；若现有执行后端不支持或显存余量不足，保留逐次归约，再用单步更新和实测峰值验收。

<!-- source-family:SF-2026-DEEPSPEED-0-19-2-COALESCED-GRAD-REDUCTION -->

## Stage 3 Parameter Lifecycle

第 39 章的稳定状态流：

```text
parameter shards at rest
-> gather module working set
-> compute
-> release / reshard
```

DeepSpeed config 中 bucket、prefetch、persistence 和 reuse-distance 类选项共同决定 working set：

- Prefetch 太少/太晚：GPU 等待 parameter transfer。
- Prefetch 太多/太早：peak memory 上升。
- 小参数长期保留：减少高频 gather，但增加 resident memory。
- 大 bucket：改善大消息效率，也增加 buffer 与同步粒度。

这些不是越大越好的 tuning knobs。必须用 parameter trace、communication timeline 和 memory peak 验证。

用下文的 13 元素参数设一个消费者：先验证它读的是同一版本的 13 个有效元素，而不是 14 槽的通信缓冲或刚回收的 full view；确认正确之后，才读通信时间线判断等待是否来自取参太晚，或多份工作集提前驻留。顺读可接着看外部读写的边界，再到[保存、恢复和转换](#checkpoint-不只是-save_checkpoint-成功)。混合精度、额外通信优化和分层 offload 各有自己的失败入口；若把状态迁到慢层后出现等待，回看[工作集的传输下界](#offload-的工作集问题)，不能只核剩余显存。

即便各 rank 已约定同一参数，也要区分消费者的真实形状与 collective 的传输形状。假设一个参数有 13 个元素，由两个 rank 分片；ZeRO 可以给每片 7 个槽，补齐末片后按等长分片收集到 14 个槽，再切回真实长度并恢复形状。[DeepSpeed v0.18.0 的 DeepCompile 路径](https://github.com/deepspeedai/DeepSpeed/blob/v0.18.0/csrc/compile/z3.cpp#L66-L163)在注册时交流由逻辑形状推导的补齐长度，NCCL 发起时仍读取本地连续分片的实际元素数。因此还须核实际分片、取参顺序和消费视图；各 rank 预期长度一致只证这一点。补齐缓冲区和注册通信也占资源。若路径或数值核验失败，应回到已验证的普通 ZeRO 取参路径。<!-- source-family:SF-2025-DEEPSPEED-0-18-0 -->

设定了工作集，还要规定并发消费者到达时谁负责把它取齐。单条执行路径中，hook 可直接发起 gather；但 ZeRO-3 的 leaf module 若返回多个张量，反向传播可能在多个线程上触发同一 leaf 的 hook。如果它们同时查改在途记录，一个可能撞上另一个尚未完成的状态迁移。DeepSpeed [v0.18.6 的修复](https://github.com/deepspeedai/DeepSpeed/pull/7825)按 leaf 身份登记一次在途取参：首个线程负责进入取参路径，同一 leaf 上撞到这次在途操作的线程在锁外等待，不再重复取参。这是在单进程内合并同一工作集的并发请求，不改变分片归属，也不把其它 leaf 的取参一并串行化。结束信号在异常路径也会触发，因此不能把“等待结束”解释为参数必然就绪，更不能据此证明跨 rank 故障恢复。<!-- source-family:SF-2026-DEEPSPEED-0-18-6 -->

## External Parameter Access 为什么危险

普通 PyTorch 代码可能假设 module parameter 始终完整驻留。Stage 3 下，某个 rank 平时只有 shard。若外部逻辑在 forward 之外直接读取、修改或保存参数，可能看到 placeholder/partial view，或让 replicas 不一致。

Runtime 需要受控的 gather context 和 modifier ownership。Embedding tying、custom initialization、manual weight norm 和 checkpoint conversion 都是高风险位置。

这说明 ZeRO-3 不是完全透明的“显存开关”：标准 module execution 可以被 runtime 拦截，但跨生命周期的参数访问必须遵守 sharding contract。

受控访问首先保证当前需要的完整视图已就绪，再声明谁可以修改，修改后怎样让对应shards一致，最后才释放视图。只让rank0改一份临时full tensor、其它owner继续保存旧shard，并不形成全局更新；把full view的引用留到context之外，也不保证底层buffer还属于这个参数版本。读取、修改与导出因此是不同权限和生命周期，不能共用一个“拿到tensor就成功”的判断。

## Mixed Precision 是状态策略

DeepSpeed runtime 需要协调：

```text
compute dtype
parameter storage dtype
gradient accumulation dtype
optimizer/master state dtype
loss scaling
```

开启 FP16/BF16 不能只看吞吐。需要监控 overflow、skipped step、gradient norm 和 loss continuity。若 checkpoint 恢复时 gradient scaler 或 master states 缺失，训练可能出现短期或持续偏移。

Precision config 还会改变 communication bytes 和 ZeRO memory formula，因此应作为 checkpoint identity 和 experiment lineage 的一部分。

Loss scaling的作用也应单独看：若loss乘scale S，得到的梯度也乘S，optimizer消费前要按声明路径还原；检查非有限值和全局norm时还要明确处于哪种尺度。启用scaler的配置需要保存其动态状态，但BF16并不天然要求照搬FP16的scaling配方；compute使用低精度，也不意味着master参数、累积和moment都使用同一dtype。这里定义的是状态分责，不替任何版本的默认行为作保证。

多个 rank 分片持有优化器状态时，能否提交这一步需要共同判定。以 DeepSpeed v0.17.1 的 [ZeRO Stage 1／2 实现](https://github.com/deepspeedai/DeepSpeed/blob/v0.17.1/deepspeed/runtime/zero/stage_1_and_2.py#L1869)为例，BF16 的 `check_grad_overflow` 默认关闭，启用后才把检测到的非有限梯度标志在适用的并行组归约，命中时清空本步梯度并跳过 optimizer 更新。本版 Stage 3 仍走自己的 FP16 检查条件。这道检查和 loss scaling 分别决定本步能否更新、梯度采用什么尺度；检查梯度和归约标志都有成本，故障注入应分别核对参与 rank 的跳步、状态连续性和运行代价。若真实路径的更新与回归证据不齐，保留已验收配置；出现非有限梯度应暂停并诊断。

计算与 collective 的低精度资格也可以各自决定。DeepSpeed v0.17.2 的 [`torch_autocast` 实现](https://github.com/deepspeedai/DeepSpeed/blob/v0.17.2/deepspeed/runtime/torch_autocast.py)把前向算子精度交给 PyTorch autocast。这一入口要求参数和全局默认通信 dtype 为 FP32，DeepSpeed 原有 FP16／BF16 模式及 ZeRO 量化权重各走原配置，不能与该入口同时启用。运行时另按 module class 的允许列表标记直接持有的参数，给相应梯度归约配置通信 dtype，并在 ZeRO Stage 3 的参数 all-gather 使用同一标记。通信时转换的精度、归约或收集后供消费者读取的 dtype，以及是否提交更新，仍有各自的边界。部署前应逐层核对实际通信 dtype 与代价，并用代表性负载比较梯度、更新和 loss 连续性。数值偏离或通信路径与预期不符时，保留已验收的精度配置。

前向用了 autocast 时，本地权重分片仍可能已经是 FP32。若 optimizer 在设备上直接更新该分片，且未启用 optimizer offload 或交换，则可以让逻辑上的 master weight 与该 rank 的 FP32 flat 参数分片共享同一块存储。[DeepSpeed v0.18.2 的 ZeRO-3 实现](https://github.com/deepspeedai/DeepSpeed/pull/7651)按分片的实际 dtype 选这条路径，原更新后拷贝在同一存储上无需搬运第二份权重。低精度参数和需要设备迁移或交换的状态仍沿各自的 master 路径。验证时分别检查 optimizer 对共享分片的原地更新、后续 gather 读到的更新值及 checkpoint 恢复后的别名关系。去掉的是一份本地参数副本，梯度、optimizer moments、通信临时区与其他 rank 的分片仍各自计入峰值。<!-- source-family:SF-2025-DEEPSPEED-0-18-2 -->

即使选定了算子精度和分片的存储位置，优化器仍有自己的精度选择。[DeepSpeed v0.18.3 的 ZeRO 变更](https://github.com/deepspeedai/DeepSpeed/pull/7700)放宽了 native BF16 与 PyTorch autocast 的组合，ZeRO 量化权重仍受已有入口限制。默认 master 参数与对应梯度走 FP32，开启 BF16 master 后才可进一步将优化器状态存为 BF16。若只降低 master 参数和梯度的精度，ZeRO-3 保持 FP32 优化器状态的分支要求启用 optimizer offload 并使用 DeepSpeedCPUAdam。算子计算、collective 和梯度累积的精度仍应沿各自路径验证。降低 master 或优化器状态的精度能缩小相应存储，但会改变更新的舍入行为。检查时应在同一训练配置下比较 loss 与梯度曲线，并在保存和恢复后确认每类分片状态的实际 dtype 与下一步更新。数值或恢复不满足要求时，保留已验证的较高精度配置。<!-- source-family:SF-2025-DEEPSPEED-0-18-3 -->

同一次 ZeRO-3 取参含不同通信 dtype 时，合并调用仍需让每个异步句柄只负责一组参数。非量化的 [v0.17.5 路径](https://github.com/deepspeedai/DeepSpeed/blob/v0.17.5/deepspeed/runtime/zero/partition_parameters.py#L1386)按通信 dtype 分组并用固定顺序发起 all-gather。每个句柄等待对应 collective，从各 rank 的分片恢复本组参数，转回各自存储 dtype 后置为 `AVAILABLE`。若多个句柄重复拿到同一参数列表，先完成者已经撤销 `INFLIGHT` 状态，后续句柄就可能在恢复阶段遇到状态断言，实际发送 dtype 也可能用错。[具名修复](https://github.com/deepspeedai/DeepSpeed/pull/7462)同时限定集合和 dtype。验证时应覆盖同次取参混有两种通信 dtype 的配置，分别核对 rank 间顺序、每个参数的状态迁移和消费者看到的值。多个句柄、重组与转换仍有开销，证据只支持此路径的修复。<!-- source-family:SF-2025-DEEPSPEED-0-17-5 -->

## Activation Checkpointing 与 ZeRO 是两条轴

```text
ZeRO                  reduce model-state redundancy
activation checkpoint reduce saved forward activations
```

二者组合常用于大模型，但代价不同：ZeRO 增加 state communication，activation checkpoint 增加 recomputation。

若两个机制同时启用后 step 变慢，必须分别测量 gather/reduce time 和 recompute time。只看总 memory savings 无法定位瓶颈。

## Offload 的工作集问题

Offload 将部分状态/计算移到 CPU 或 NVMe：

```text
GPU
<-> host memory / CPU optimizer
<-> NVMe storage
```

关键不是 offload 总量，而是 working set 能否及时返回 GPU。需要共同考虑：

- CPU cores 与 NUMA binding。
- Pinned memory capacity。
- PCIe 或其他 device-host path。
- CPU optimizer throughput。
- NVMe queue depth、bandwidth 和 contention。
- Prefetch window 与 parameter reuse。

一个模型从 OOM 变成能运行，只证明 capacity 问题被移动；GPU utilization、step time 和 storage wear 仍可能不可接受。

用纯假设的小例看overlap条件：下一工作集需搬2GB，实际有效带宽20GB/s，传输至少约100ms；若可覆盖它的当前计算只有40ms，即使从计算开始就预取，到下一层仍有约60ms等待。异步只是允许两条路径重叠，没有改变较慢路径的完成时间；扩大prefetch窗口还要支付更多在途buffer。因此调优应先区分容量不够、带宽不够和预取启动太晚，而不是统一增大bucket。

Optimizer state已超出host时，可以把本地NVMe与远端PFS视为同一虚拟层的不同I/O路径，而不强迫所有subgroup经过同一盘。[受限offload实现](https://arxiv.org/html/2509.02480v1)按观测读写带宽分配subgroups，在节点内限制每条tier路径的并发worker，并交替处理分组顺序以复用上一轮hostcache；梯度留在host后到update时再转精度，则把部分慢层传输换成CPU转换与host容量。这个编排只在分组更新彼此独立、相同gradient与全局optimizer条件已满足时可交换，不能把Adam局部更新推广到跨组范数/overflow或任意optimizer；低精度accumulation与异步buffer完成状态仍要另验。带宽均值也不是所有job共享PFS的保证，tier分配、梯度dtype、缓存owner/版本、prefetch/flush完成与资源竞争应进入runtimeplan。额外CPU/host/pinnedbuffer、网络与PFS写入/磨损、废弃工作及长程质量回归都付费，短iteration提速不等收敛更快或同质量更省；路径竞争、数值或恢复不合格时，保留原单tier异步offload、较小工作集/梯度累积与已验同步更新，不由“能放下”或高I/O带宽批准训练状态正确。
<!-- source-family:SF-2025-ARXIV-2509-02480 -->

可复用缓存池还要按 tensor 尺寸和实际执行进度组织，而不只预留一块总容量。对静态、重复的训练图，可先 dry-run 记录使用顺序与尺寸分布，再把 GPU 与 pinned-host 空间划成按尺寸索引的可复用 buffers，以实际 layer hooks 推进预取，避免依赖容易漂移的墙钟预测；forward 末尾即将被 backward 使用的窗口也不必立即逐出。[10Cache 的受限对照](https://arxiv.org/html/2511.14124v1#S3)支持这一分支，不证明任意图无碎片或预取总能隐藏：某尺寸池耗尽时，总空闲字节仍可能不能满足当前消费者，异步搬运完成前不能复用其 buffer。尺寸/顺序、dtype、优化器与硬件须绑定，动态分支或 profile 失配时重建计划或退回较保守的普通 offload；profiling、预分配、host 占用及全部搬运均计费。较高 cache hit rate 不是同比训练加速，预分配在训练循环外也不是零准备成本，单卡局部 step-time 结果不授长期收敛或生产吞吐保证。<!-- source-family:SF-2025-ARXIV-2511-14124 -->

Offload 到独立的 CPU 优化器进程后，准备好一段参数和梯度，并不意味着知道该用谁的超参、推进谁的状态。单参数组时两者容易混为一谈；参数组有不同学习率、同一组又被切成多个子组时，错用任一身份都可能在张量形状正确的情况下悄悄改变训练。[DeepSpeed v0.18.9 的 SuperOffload worker](https://github.com/deepspeedai/DeepSpeed/blob/v0.18.9/deepspeed/runtime/superoffload/superoffload_utils.py#L93-L143)按参数组选择配置和任务随附的当前学习率，按子组执行更新或优化器状态回滚，并随更新结果带回两类身份。传输与优化器语义从此可以分别验证：同步的单组路径不必支付异步交接成本；跨进程时要把结果对回发出的子组，另核全局梯度条件和 checkpoint 一致性。一次子组回滚不等于整个训练步或进程可以恢复。

<!-- source-family:SF-2026-DEEPSPEED-0-18-9-SUPEROFFLOAD-GROUP-IDENTITY -->

身份正确之后，还可以分开两个提交期限：下一轮 forward 只需要经全局检查的低精度权重，保存或读取高精度状态则要等 master weights 和优化器状态真正更新。同步 Offload 在一步中做完两项工作，最容易核验；当 CPU 更新拖长 GPU 等待时，[DeepSpeed v0.20.1 的 ReFlow](https://github.com/deepspeedai/DeepSpeed/blob/v0.20.1/deepspeed/runtime/reflow/README.md#L29-L78)先在 bucket 就绪后计算低精度预览，可以提前搬运，但要通过全局梯度检查并等最终写回，下一 forward 才能消费。发生裁剪时用正确比例重算，非有限梯度则用未被改动的 FP32 主权重恢复。后台 Persist 再提交高精度状态，checkpoint 等它完成；双梯度槽隔开下一轮写与上一轮提交的读。这样才可能把两段 CPU 工作分别藏进 backward 和下一轮 forward，代价是重算、额外槽位以及更严格的传输顺序和 CPU 资源管理。证据只属该版受支持的 ZeRO-3 CPU optimizer offload，不能外推所有优化器、速度或数值等价；条件不足时保留同步提交。<!-- source-family:SF-2026-DEEPSPEED-REFLOW -->

### 单卡层流训练需要联合规划 Placement、Recompute 与 I/O Overlap

当模型依赖 host memory 或 NVMe 才能训练时，固定 checkpoint / offload 规则会把 PCIe 与存储传输暴露在 critical path。联合选择 activation placement、recomputation、checkpoint 和 communication overlap，可以形成可执行的冻结 plan；代价是求解开销、硬件依赖和运行时漂移。计划必须绑定模型、显存、带宽、optimizer 精度和质量合同，环境变化后重新求解，而不是沿用旧 schedule。这个分支扩展了 offload working-set contract，不意味着必须使用某个特定训练框架。
<!-- source-family: arxiv:2608.11919v1; semantic-body-binding: limited-resource-training-joint-placement-plan -->

## ZeRO++ 表明瓶颈会继续迁移

当 sharding 解决 memory，跨节点 collective 可能成为主成本：

```text
replicated states cause OOM
-> shard states
-> communication enters critical path
-> compression / hierarchical communication
```

ZeRO++ 探索量化与分层 communication。任何通信压缩都必须验证：额外 compute、数值影响、network topology 和目标 model scale。不能把论文中的特定 speedup 写进通用配置承诺。

## Checkpoint 不只是 `save_checkpoint()` 成功

DeepSpeed/ZeRO checkpoint 可能包含每 rank model/optimizer shards 与 client state。完整恢复还要保存第 35 章定义的 scheduler、RNG、data cursor、step 和 config identity。

Stage 3 的普通 model `state_dict` 不一定代表完整 consolidated weights。需要区分：

```text
sharded resumable checkpoint
consolidated FP16/FP32 weights
runtime deployment artifact
```

Consolidation 可能消耗大量 host memory，并且得到的 weights-only artifact 不再包含 optimizer resume state。平台必须把 conversion 当作独立 job，验证 source checkpoint、target format 与 outputs。

## 配置可以运行，但语义仍然错误

隐蔽失败包括：

- Global batch 与预期不同。
- Loss 被重复除以 accumulation/DP degree。
- ZeRO stage 与 checkpoint resume path 不兼容。
- External parameters 未正确 gather。
- Offload 让 GPU 长时间等待。
- Mixed precision 持续 overflow/skipped steps。
- Bucket/prefetch 造成超出估算的 peak memory。
- Only rank-local state 被误当完整 model。

因此 production integration 需要 preflight validation 和 short-run differential tests，而不是只等待第一条 loss log。

## 一个配置审查表

| 配置维度 | 必须推导的结果 | 运行时证据 |
| --- | --- | --- |
| Batch | `B_global`、tokens/step | Actual samples/tokens |
| Precision | 每类 state dtype | Overflow、skipped step |
| ZeRO | 每 rank ownership | Gather/reduce trace |
| Bucket/prefetch | Working-set peak | Memory timeline |
| Offload | Host/NVMe traffic | GPU wait、IO bandwidth |
| Checkpoint | Resume vs export | Restore test |

这张表将 config 字段转成可验证系统假设。

## Observability 应暴露哪些层

至少包括：

```text
model:
  loss, gradient norm, learning rate, overflow

execution:
  forward, backward, optimizer step time

communication:
  collective type, bytes, time, overlap

memory:
  parameter working set, activation, buffers, peak

offload:
  CPU/NVMe bytes, queue, wait, prefetch hit

checkpoint:
  duration, size, commit, restore validation
```

Aggregate step time 只能说明慢，不能解释是 compute、communication、offload 还是 checkpoint contention。

## 与 Megatron 的边界和组合

机制层：

```text
Megatron strong historical axis
  Transformer TP/PP/CP/EP and schedule composition

DeepSpeed strong historical axis
  ZeRO, offload, optimizer and training engine
```

两者可以集成，也各自扩展到对方部分能力。平台不应把“Megatron vs DeepSpeed”当作稳定架构分层；应分别记录 model-computation parallelism、state sharding、offload、training loop 和 checkpoint owner。

框架组合时，谁创建 process groups、谁控制 optimizer step、谁保存 checkpoint 必须有唯一责任，避免双重 wrapping 或冲突 config。

## 与 Part V 推理系统的边界

DeepSpeed 具有推理相关功能，但本章只讨论 training runtime。训练最后输出：

```text
validated training checkpoint
-> consolidate / convert / quantize
-> deployment artifact
```

Part V 从已发布 artifact 开始，重新分析 Prefill、Decode、KV Cache、batching 和 scheduler。训练中的 ZeRO parameter gather 与推理 KV Cache management 不是同一 state problem。

这个交接还包含一个容易忽略的约束：训练 world size 和 sharding layout 不等于
Serving layout。DeepSpeed/Megatron checkpoint 可以经 consolidation 和 reshard
形成新的 inference `TP/PP/EP` mapping；Part V 只接受经过第 35 章三层验证的
目标 artifact，而不把训练 rank/file layout 当作在线执行计划。

## 平台接入与版本治理

Training Operator 应保存：

- DeepSpeed exact version / image digest。
- Validated config schema 与 defaults。
- Model code integration revision。
- Launcher、world size 和 topology。
- Checkpoint format/version。
- Preflight derivation report。

框架默认值和支持范围会变化。官方文档是实施时的 source of truth；本书保留机制，任何具体 flag 行为在定稿或升级时重新核验。

## Part IV 的工程收束

Part IV 从数据开始，最终到 runtime：

```text
data distribution
-> objective and optimizer
-> model / optimizer / RNG / data state
-> distributed parallel execution
-> sharded checkpoint
-> validated model artifact
```

DeepSpeed 章节不是用产品名结束知识树，而是说明：并行算法只有被 lifecycle、observability、checkpoint 和平台契约共同管理，才成为可复用训练能力。

下一章进入 Part V，从训练产物切换到在线请求路径。训练优化回答“能力怎样被生产”，推理系统回答“能力怎样在延迟、吞吐和成本约束下交付”。

## 本章在知识树中的位置

```text
ZeRO / offload / mixed precision
-> DeepSpeed training engine
-> distributed checkpoint and conversion
-> Training Operator / observability
-> model artifact
-> Part V Inference System
```

## 自检问题

1. ZeRO 算法与 DeepSpeed runtime 的职责差异是什么？
2. 为什么 config 应被理解为 state lifecycle policy？
3. Batch 小例子怎样得到 `B_global=256`，扩容后会怎样变化？
4. Stage 3 bucket、prefetch 和 persistence 在折中什么？
5. External parameter access 为什么可能破坏 sharded state？
6. Mixed precision 为什么属于 checkpoint identity？
7. Activation checkpointing 与 ZeRO 分别减少哪类 memory？
8. Offload 为什么应看 working set 而不只看总量？
9. Sharded resume checkpoint 与 consolidated weights 有何区别？
10. Megatron/DeepSpeed 组合时哪些责任必须唯一？

## 小结

DeepSpeed 把 ZeRO、mixed precision、offload、optimizer、communication 和 checkpoint 组织成训练 runtime。它的配置共同定义状态在设备与存储层级中的生命周期，不能作为彼此独立的性能开关理解。

能启动、能保存和 loss 下降分别只证明局部性质。生产训练还需要 global-batch correctness、memory/communication trace、restore validation、artifact conversion 和版本治理。Part IV 至此从数据 specification 闭环到可交付模型资产。

把通过转换与行为验收的目标资产交给[第42章](../part-05-inference-system/42-what-happens-during-inference.md)，不把训练的 rank 或分片布局当作在线配置：服务端可选择已验证的相同布局或重新映射。下一章从一条请求开始决定如何加载、生成、交付并释放在线状态。

## Review notes

- `SF-2026-DEEPSPEED-0-18-6` — [v0.18.6 官方发行](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.6)、[#7825 与回归测试](https://github.com/deepspeedai/DeepSpeed/pull/7825)、[该 tag 的取参实现](https://github.com/deepspeedai/DeepSpeed/blob/v0.18.6/deepspeed/runtime/zero/partitioned_param_coordinator.py)。仅吸收 leaf 反向路径中并发 hook 的在途取参分工；不采用任何速度、全局线程安全或错误传播保证。PR 先合并，W07 只记正式版本交付；未运行回归。

- `SF-2025-ARXIV-2511-14124` — Cicero，Daily2025-11-20补Nov19BJT；[10Cache exact-v1](https://arxiv.org/html/2511.14124v1) §2.2–2.3/3/Alg1–4/4.1–4.2.10/T2–8必要，2+1+2=5，仅size-class pool与hook进度差额深入。保静态图/size耗尽、async完成与完整reserve/取整未闭、base反退、hit率非训练倍速、准备非零费及单卡人口，不授无碎片最优recipe/收敛或生产SLO。未核图像素/代码/复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层。

本轮 Review 将既有 lifecycle 主线扩展为 batch invariant、Stage-3 working set、external parameters、precision、activation、offload、checkpoint conversion、observability 与平台 preflight。当前 ZeRO/Offload/config 边界已对照 DeepSpeed 官方文档；具体 flags 仍作为时效性内容处理。

Primary-source / official documentation 校验入口：

- DeepSpeed Training Overview: https://www.deepspeed.ai/training/
- DeepSpeed Configuration JSON: https://www.deepspeed.ai/docs/config-json/
- DeepSpeed ZeRO tutorial: https://www.deepspeed.ai/tutorials/zero/
- DeepSpeed ZeRO-Offload tutorial: https://www.deepspeed.ai/tutorials/zero-offload/
- Samyam Rajbhandari et al., "ZeRO: Memory Optimizations Toward Training Trillion Parameter Models", 2019: https://arxiv.org/abs/1910.02054
- Guanhua Wang et al., "ZeRO++: Extremely Efficient Collective Communication for Giant Model Training", 2023: https://arxiv.org/abs/2306.10209

- `SF-2025-ARXIV-2509-02480` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.02480v1) §3–5/Eq1/Alg1/Table1–2必要，2+2+2=6，仅optimizer-subgroup虚拟tier/并发/cache/转换分责。保reorder独立条件、精度/异步owner、额外PFS与8iteration/weakscale/质量未知、全费/单tier退路；不采准确分配器、任意optimizer无损、故障checkpoint或普遍成本倍率。未核图像/源码/长训练或复现。Ohm§88必要Source/评分/具体gap/逐字PRE通过，root已协调本指定一自然段/独立marker/本人末注；已按批准稿真实保存，Ohm§99一次真实非writer完整新增/完整直接两侧/本人注POST通过，按root既协调本指定窄位即时生效释放；不预整日DAY。
