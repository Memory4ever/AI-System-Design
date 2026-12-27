# 第40章 多维并行训练 Runtime：以 Megatron 为例

**Knowledge Tree:** Part IV Training System：模型能力如何产生
**Stable Knowledge Node ID:** `TRAIN-MEGATRON`
**Legacy Chapter:** Ch36
**Status:** 本版定稿

**Roadmap Intent:** 把 TP、PP、DP、CP、EP、distributed optimizer 与 checkpoint 组合成同一训练执行体系。

## 本章要回答的问题

第 37～39 章已经解释 TP、PP 与 state sharding，为什么还需要 Megatron？同一个 rank 怎样同时属于 tensor、pipeline、data、context 和 expert communication groups？模型 shape、pipeline schedule、distributed optimizer、checkpoint 与 topology 怎样组合成一条正确训练执行图？

前一章的 [ZeRO](./39-zero.md) 已回答“重复的训练状态由谁保存、何时临时恢复”，却还没有决定这份状态属于哪一层、哪一个 tensor shard，以及何时参与哪次 micro-batch 的计算。本章把这些局部规则接成同一次 optimizer step：先确定空间上的 ownership，再安排时间上的执行、通信与恢复。

本章的核心判断是：**Megatron 的稳定价值是把 Transformer operator、GPU kernels、process groups、pipeline schedule、optimizer 和 distributed checkpoint 组织成可组合的大规模训练体系。**它不是某一种并行算法，也不能由“3D parallelism”完整描述。第 36 章区分通信语义、算法与 runtime；Megatron 位于更上层，负责让每类并行语义进入正确 group、execution order 与 state lifecycle。

本章以当前 Megatron Core 官方文档和 Megatron-LM 论文为边界。框架 modules、flags 与支持矩阵会变化；正文只固化机制和系统契约，具体 API 在后续 Review 时重新核验。

## 多个局部正确机制为什么仍不够

模型和训练状态能放进单卡时，复制模型、切分 batch 的 DP 路径仍然合理：每个副本执行完整 forward/backward，随后同步梯度，状态与执行顺序都较直观。当单个模型副本、长序列或训练状态触及容量边界，或纯 DP 无法在目标 batch 下继续有效扩展，才有必要评估更多切分；维度越多并不天然越好。

单独看，各机制切分不同对象：

```text
TP  partition operators inside a layer
PP  partition layer depth
DP  replicate model shards and split samples
CP  partition sequence/context workload
EP  partition MoE experts
```

组合后，一个 physical rank 同时拥有多个坐标，并参与不同 collectives。Runtime 必须保证：

- TP collective 只在同一 tensor group。
- PP send/recv 连接正确相邻 stages。
- DP reduction 只同步持有相同 model shard 的 ranks。
- CP/EP communication 与 Attention/router layout 一致。
- Optimizer state ownership 与 checkpoint metadata 对齐。

任何 group 构造错误都可能 deadlock，或更危险地得到形状正确但梯度语义错误的训练。

## 一个 64 GPU Rank Grid 小例子

假设：

```text
TP = 4
PP = 4
CP = 2
DP = 2
EP = 1

total GPUs = 4 * 4 * 2 * 2 = 64
```

一个 rank 可表示为坐标：

```text
(dp_id, pp_id, cp_id, tp_id)
```

固定 `dp_id, pp_id, cp_id`、改变 `tp_id`，得到一个 TP group；固定 model-parallel coordinates、改变 `dp_id`，得到一组 DP replicas。例如 `(0, 1, 0, 2)` 与 `(1, 1, 0, 2)` 持有对应的 model shard，但消费不同 DP 样本；`(0, 1, 0, 0)` 到 `(0, 1, 0, 3)` 则一起完成同一 stage、同一 context 分片里的 TP 运算。这是逻辑坐标，不规定 launcher 的线性 rank 编号。

还须区分独立样本的 DP 维度与参数梯度的归约域：CP 切序列而不切权重，固定 `pp_id,tp_id` 后，本例的两组 DP × 两个 CP ranks 共四处持有相同参数片。每个 CP rank 对不同序列块产生的 weight-gradient 贡献也须合并，不能只在固定 `cp_id` 的两个 DP ranks 间归约。[Megatron Core 0.15.0 的 CP 初始化说明](https://docs.nvidia.com/megatron-core/developer-guide/0.15.0/apidocs/core/core.parallel_state.html)将 CP 成员并入 DP 的 weight-gradient 同步域；归约的 sum/mean、loss 分母和 optimizer 分片必须配套。这个通信域有四个成员，不代表独立样本的 DP degree 变成四，后面的 global batch 仍只乘 `DP=2`。

不妨跟踪这个参数片里的一个标量。按 `(dp,cp)=(0,0),(0,1),(1,0),(1,1)` 排列，假设四处有效 token 数是 `1,3,2,2`，对这个标量的梯度和是 `6,0,2,0`。目标若是每个有效 token 等权，四处合并后应得 `(6+0+2+0)/8=1`。若先各除本地计数再让四张卡等权，结果是 `(6+0+1+0)/4=1.75`。通信组没选错，更新仍然错了。

同一套 CP、DP 与 PP 组合也可能采用不同的 loss 归一化方式。[Megatron Core 0.12.0 的流水线](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.12.0/megatron/core/pipeline_parallel/schedules.py)在逐 token 路径上传递 loss 和有效 token 计数，最终在 [梯度归并](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.12.0/megatron/core/distributed/finalize_model_grads.py)后按全局计数缩放。此时主 loss 不再乘传统微批归一化路径的 CP 因子。相同除法还会作用到 [MoE 路由辅助损失](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.12.0/megatron/core/transformer/moe/router.py)产生的梯度，实现在进入 autograd 前按本地路由输入的行数补回尺度。这里的行数可能不同于主 loss mask 的有效 token 数，不能只验日志上的主 loss 就认为辅助目标的相对权重正确。切换并行布局或混合不同长度的微批时，保留两个目标各自的计数，在固定数据、并行域和更新步下对照梯度。等量微批仍可用已验的旧归一化，变长目标的跨 rank 统计由 [第 36 章](36-distributed-training.md)解释。<!-- source-family:SF-2025-MEGATRON-CORE-0-12-0 -->

因此，一次 layer forward 不能把“同样大小的 tensor”交给任意四张卡归约：TP 求和是在合成同一算子的部分结果，DP 求和是在合成不同样本的梯度。消息 shape 即使相同，换错 group 也会改变数学含义。后面的 schedule 与 optimizer 必须沿这套坐标继续传递状态身份。

这个乘积只描述一种正交布局。MoE、expert tensor parallel、virtual pipeline 或 distributed optimizer replicas 可能引入额外 group 约束，不能把公式当作所有配置的唯一 rank generator。

[Megatron Core 0.10.0 的 decoder](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.10.0/megatron/core/parallel_state.py#L632-L668) 在同一批物理 ranks 上给非专家与专家参数分别构造坐标。专家 TP 可不同，专家 CP 固定为 1，专家 DP 用同一 decoder world size 除以 `专家 TP × EP × PP`；必须整除，且两个布局生成的 PP 组必须相同。因此要按当前参数所属布局选择权重、梯度和路由的通信组，相同的 rank 或张量形状不替代逻辑分片身份。改布局还要复核通信和 checkpoint 映射；若不满足这些约束，应保留已验布局。<!-- source-family:SF-2025-MEGATRON-CORE-0-10-0 -->

## Transformer 为什么适合规则化并行

Transformer 重复堆叠 Attention 与 MLP：

- QKV/MLP 大矩阵可做 column/row TP。
- Layer sequence 可做 PP。
- Repeated blocks 易于估算 stage cost。
- Long `T` 可引入 CP/SP。
- MoE MLP 可引入 EP。

Megatron 可以提供与结构匹配的 components：parallel linear、attention、pipeline schedules、distributed data parallel/optimizer、MoE routing 和 checkpoint mapping。

但 GQA、MoE、不均匀 layer、multimodal encoder 或特殊 position/attention 会改变 divisibility 与 partition。框架必须从 model config 建立真实 layout，不能只按参数量平均。

## “3D Parallelism”只是历史入口

经典 3D parallelism：

```text
Data Parallel
x Tensor Parallel
x Pipeline Parallel
```

现代训练还可能加入：

```text
Context Parallel   long sequence workload
Sequence Parallel  selected TP-region activations
Expert Parallel    expert set and token dispatch
State sharding     optimizer/gradient/parameter ownership
```

因此更稳定的抽象不是维度数量，而是三类问题：

```text
what global tensor/operator/state exists?
which rank owns each shard at each time?
which communication reconstructs required view?
```

Megatron 的价值是维护这些 ownership 与 transition。64 GPU 例子因此不是“找到四个相乘的数字”就结束了：还要说明每次通信重建什么视图，以及该视图何时可释放。

## Process Group 是执行语义

不同 groups 有不同 communication pattern：

- TP：layer 内高频 AllReduce/ReduceScatter/AllGather。
- PP：stage boundary point-to-point。
- DP：gradient/state synchronization。
- CP：Attention context exchange。
- EP：dynamic token All-to-All。

同一个 rank 同时进入多个 groups，不代表 collective 可以任意重叠。Runtime 需要一致的 collective ordering、独立 communicators、stream/event dependency 和 buffer lifecycle。

平台只知道 `world_size=64` 不足以诊断 hang；必须知道每个 rank 的 group coordinates 和最后进入的 collective。

## Topology Mapping 是 Parallel Config 的一部分

一般起点：

```text
TP -> lowest-latency, highest-bandwidth local domain
PP -> may cross nodes at stage boundaries
DP -> connect equivalent model shards across replicas
CP/EP -> map according to KV/token traffic and topology
```

但物理集群可能有多层 NVSwitch、multiple NIC rails、oversubscribed fabrics 或 heterogeneous GPUs。Logical rank order 若不匹配 physical topology，高频 TP/EP communication 可能跨最慢链路。

因此 launcher 和 scheduler 需要共同管理 host/GPU placement、rank order、network interface 与 failure domain，而不只是分配 GPU 数。

仍跟踪 `(0,1,0,2)`。假设每台机器恰有四卡。先把同一 TP 组放在一台上，再改成固定 `pp_id,tp_id`，让两份数据的四个上下文分片同机。后者让这片权重的四方梯度同步留在机内，却让层内四路 TP 横跨机器。两种放置在更新前归约出的这个标量梯度都应为 1；若不一致，先查样本、分组与归约尺度。若一致，才比较各轮集合通信实际暴露的等待，而不是只数跨机的组有几个。

## Global Batch 与 Pipeline Schedule 必须一致

Megatron runtime 同时维护：

```text
micro_batch_size
number_of_microbatches / gradient accumulation
data_parallel_degree
pipeline schedule
global_batch_size
```

稳定不变量：

```text
B_global
= B_micro
  * gradient_accumulation_steps
  * data_parallel_degree
```

这里 `B_micro`、`gradient_accumulation_steps` 和 `data_parallel_degree` 沿用
第 28、36 章的统一定义。PP warm-up/1F1B 改变 micro-batch 时间线，不应
改变一次 optimizer step 的 global batch 语义。修改并行度后若
`data_parallel_degree` 变化，必须同步调整 micro-batch/accumulation 或明确
改变训练 recipe。

仍以 64 GPU 布局为例，若 `B_micro=2`、每 step 累积 8 个 micro-batches，DP degree 为 2，则 global batch 是 `2 * 8 * 2 = 32` 个样本，而不是乘全部 64 个 ranks。TP、PP、CP 协作处理这些样本，不各自产生一份独立 batch；特别是 CP 把同一序列分开处理，不能再把它算成额外训练样本。样本是否 packing、实际 token 数与 loss normalization 仍须按训练 recipe 单独核对。

若希望仍用 64 张卡，把示例中的 `CP=2, DP=2` 改成 `CP=1, DP=4`，保持其余条件不变，样本数会变为 `64`。要保住原来的 `32`，可把累积次数从 `8` 调为 `4`；但上下文不再按 CP 分片，原来由两个 CP ranks 协作的同一序列，现在由单个执行 rank 承担更大的本地 Attention/activation 工作集，PP 的在途微批与空档也会变。这套推导不是可直接部署的配置：先查上下文能否装下，再验同目标的有效 token 和归一；卡数相同不是更新、显存或性能相同的证明。

### Pipeline Schedule 不只是调用顺序

Batch 公式规定“一次更新消费多少数据”，[第38章的 pipeline schedule](./38-pipeline-parallel.md) 则规定“这些 micro-batches 何时流过各 stage”。两者必须分开定义再共同校验，不能用某个 stage 当前收到的局部 tensor 数反推整个 global batch。

Megatron 需要组织：

- Non-interleaved / interleaved pipeline schedules。
- Forward/backward functions 与 tensor shape。
- Virtual pipeline chunks。
- Activation send/recv 和 deallocation。
- Tied embedding/output gradients。

Schedule 必须和 model partition、micro-batch calculator、RNG 和 checkpoint mapping 一致。只复制一组 PP flags 到不同模型，可能因 layer imbalance 或 virtual-stage layout 得到完全不同性能。

空间坐标只说明某 stage 拥有什么；时间线还要保证接收的 activation 属于正确 micro-batch、backward 使用对应 forward 状态，且 buffer 在所有异步消费者完成后才复用。最后一次所需梯度未完成就更新或释放状态，会让“各个算子都算对”仍然组成错误的一步。

首读可以先沿[分布式 checkpoint](#distributed-checkpoint-是并行组合的反向映射)和[配置验证顺序](#一个配置验证顺序)把这次更新收住，再到小结。若刚才改变的是序列与数据并行配置，下一节详细解释 SP/CP 格局；若变的是 kernel 的执行形状或分片优化器，则各自查看对应段落，不从配置名推断行为。

## Sequence 与 Context Parallel 的组合边界

Sequence Parallel 常与 TP 配合，把部分原本 replicated 的 sequence activations 分片；Context Parallel 则对完整长序列 Attention workload 建立跨 rank communication。

它们可能同时启用，但解决对象不同：

```text
SP  reduce replicated activation in selected operators
CP  distribute long-context sequence and attention work
```

MoE 的 EP 与 TP/sequence layout 还会约束 token dispatch 前后的 tensor ownership。具体兼容规则具有版本性，实施时以当前 Megatron Core parallelism guide 为准。

混合模型在 Attention 后进入 Mamba 层时，卷积和状态扫描还要求本地 head 看到按原时间顺序排列的完整序列。沿用 Attention 的 CP 序列切片直接作局部扫描，会丢掉跨切片的历史状态。一条实现路径在 Mamba 层入口沿 CP group 做 all-to-all，把每个 rank 的序列片段换成完整序列上的一组 head，再撤销 Attention 为负载均衡所做的时序重排。卷积和扫描完成后，恢复 Attention 的时序布局并做反向交换，下游才继续消费原来的序列切片。[Megatron Core 0.13.0rc0 的实现](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.13.0rc0/megatron/core/ssm/mamba_context_parallel.py)要求 TP 局部 head 数可按 CP 整分。局部状态组数较少时，还要满足组数与 CP 的整除要求，并把 B/C 状态输入复制到相应的 head shard。切换会支付两个方向的 collective 和可能的复制开销，应核对两次交换前后的 rank、时间顺序与数值。无法配对布局或验证目标组合时，可保留 CP=1 路径。该预览实现未提供任意 packed 序列或 TP×CP 组合的验证。<!-- source-family:SF-MEGATRON-CORE-0-13-0RC0 -->

训练 Multi-Token Prediction 时，下一个预测层所需的是全局序列的下一位置。CP 按镜像顺序在每个 rank 放两段时，只在本地滚动会从同段首部取到错误的边界值。[Megatron Core 0.14.0rc6 的实现](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.14.0rc6/megatron/core/transformer/multi_token_prediction.py)让两段各向前移一位，按原逻辑顺序与相邻 rank 交换边界，等待后再填回。按该布局编号的最后一个 CP rank 在本地接上两段，整个序列的末端填零。输入 token、位置、目标标签与 loss mask 共用这一变换，避免标签或有效 token 分母跨到错误位置。CP=1 仍可用本地移位和尾端填零。预览版只给定特定的 TP×CP、Transformer Engine 和重算测试路径，跨 rank 通信与等待还要计费。采用不同布局、packed 序列或其它位移时，先用未分片参照验证全局位置和 mask，再启用该路径。<!-- source-family:SF-MEGATRON-CORE-0-14-0RC6 -->

### 空模态 Rank 的 Dummy Path 也必须满足并行布局

多模态 batch 在某个 rank 没有图像时，跳过视觉 encoder 看似节省计算，却可能使它不再参加其他 rank 正在执行的 FSDP collective。Dummy forward 因而不仅要“走过同一模块”，还要满足实批次相同的 local activation/metadata layout：若视觉 patch 已按 SP 切片，位置编码也须按同一规则对应；反之，全局 dummy activation 与局部 position tensor 不能直接相加。空输入、padding、patch merge 和 position slicing 应一起进入并行回归矩阵，而不是分别验证 collective 可启动和正常图像可训练。

把网格简化为按序号排列的八个 patch，假设两卡连续等分。第二张卡要把第 4～7 号特征与第 4～7 号位置一一配对（从 0 编号）。若它也从 0 编起，两边形状都是四行，程序能跑，位置却错了；若不切占位输入，八行特征又对不上四行位置。于是测试至少要核对三件事：空端有没有参加必需的通信，每一行的全局编号是否一致，占位结果有没有误入有效样本的损失。这个连续切片只作示意，若真实批次先重排再切分，必须按重排后的索引核对。

这用额外 dummy compute 与形状验证维持 collective liveness，但不证明任意稀疏模态分支都正确。VeOmni 的[具体修复](https://github.com/ByteDance-Seed/VeOmni/pull/697/files)先将 dummy pixel input 按真实 collator 的 SP 规则切片，保留全局 grid metadata 供 position path 生成匹配的局部份；这是实现边界，不是我们已复现所有模型、GPU/NPU 或 SP 配置。无 SP、无稀疏模态时原路径仍合理；布局无法对应时应拒绝该配置，回退已验证的非切片路径。<!-- source-family:SF-VEOMNI-697 -->

### Layout Metadata 的生产位置也属于执行计划

Dummy path 暴露的是 activation 与 position 的对应关系；即使正常输入的 shape 正确，辅助 metadata 的生成方式也可能把本应异步的路径变成同步等待。这里关注的是跨组件的布局契约，不是把 VeOmni 当作 Megatron 的同义实现。

<!-- semantic-body-binding:SF-2026-BYTEDANCE-VEOMNI-PR-779:start -->
同一原则也适用于 variable-length / window attention 的辅助 metadata。若 device forward 临时执行
`grid_thw.tolist()`、`max.cpu()` 一类 host 读取，`cu_seqlens`、`window_index` 与 maximum sequence length 的推导会
把 D2H synchronization 藏进 GPU critical path。一个可选分支让 dataloader/collator 按 model-config revision 预计算
这些值，再作为 versioned metadata 交给 ViT forward；device-side producer 仍作为兼容 fallback，启用 host producer
前必须用同输入 exact-logit gate 验证两条路径一致。

前移计算不等于免费：host 会重复 layout 逻辑，增加 metadata 搬运、picklability、CPU cost 与 config drift 风险；shape
合法也可能掩盖 token permutation 错误，其他 rotary/mRoPE 同步仍可能存在。等价 gate 或端到端 profile 不通过时，
应关闭该分支并恢复 device-side 计算。现有 artifact 只证明特定 VeOmni 变更在 A100 上通过披露的 synchronization 与
Qwen logits tests，不提供端到端 step time、multi-node scaling 或生产 tail 结论。
<!-- semantic-body-binding:SF-2026-BYTEDANCE-VEOMNI-PR-779:end -->

## Distributed Optimizer 与 FSDP-style State Sharding

Megatron 的 model parallelism 与 DP state sharding 可以组合：

```text
TP/PP/CP/EP define one model shard graph
parameter-specific replication domain holds equivalent weight shards
distributed optimizer / FSDP shards states within that domain
```

第 39 章的 ZeRO 原理仍适用。Megatron runtime 负责将 gradient buffers、ReduceScatter、parameter gather 和 optimizer ownership 嵌入自己的 parallel groups。

不能因为启用了 distributed optimizer 就认为 TP/PP 参数也自动按同一维度重新切分；每种 shard 有独立坐标。回到 rank grid：先确定哪几个 ranks 持有语义相同的参数片，再在适当复制域内分配更新状态，而不是把所有可见 ranks 当成一个可互换的 optimizer group。Stage、bucket 与 offload 的具体生命周期由 [第39章](./39-zero.md) 解释，本章要求这套生命周期与前面的模型布局和 step 边界一致。

同一层在不同流水副本中使用不同 TP 宽度时，梯度同步需要先找回共同的逻辑分片。[Malleus 的受限原型](https://arxiv.org/html/2410.13333v1#S5.SS1)按各副本的最大 TP 宽度对齐这层的切片，较窄副本的一个 rank 负责多个逻辑片。各 TP 宽度需整除最大宽度，持多片的 rank 也要依共同顺序逐片发起梯度 reduce-scatter 与更新后的 all-gather。各流水可分得不同数量的 micro-batch，全局 batch 与同步更新边界仍要一致。第 38 章的 stage 调度解释如何减少等待，这里还要确认布局变动后每个状态片由谁持有、和谁通信。旧布局可以继续训练，同时求出新计划。应用新布局仍需搬运模型状态并核对分片与通信组，搬运有单独停顿成本。设备失联且所持片无法读取时，该原型回到最近一致的 checkpoint。应分别验证慢卡画像、规划与迁移净收益以及跨布局恢复，保留已验固定布局；有限原型不证明任意拓扑的无停顿切换或逐位等价。<!-- source-family:SF-2024-ARXIV-2410-13333 -->

## Distributed Checkpoint 是并行组合的反向映射

训练执行把 global model 映射到多维 shards；checkpoint 必须保存足够 metadata，把这些 shards 恢复为 global tensor identity，并在新 layout 上重新分配。

需要处理：

- TP tensor partition dimension。
- PP layer/chunk ownership。
- DP optimizer shards。
- CP/EP layout 与 expert identity。
- Model config 和 parallelism version。

Megatron Core 的 distributed checkpoint 支持 sharded state 与布局变化能力，但具体 format/strategy 会演化。平台应测试目标版本的 same-layout resume 和 cross-layout conversion，而不是仅引用文档能力。

## Megatron Core 与 Megatron-LM

到这里，训练、更新和恢复已经形成闭环；实现时还要区分哪一层提供组件、哪一层把组件装成训练应用。

当前官方定位可稳定区分：

```text
Megatron Core
  composable GPU-optimized model/training building blocks

Megatron-LM
  reference training application and recipes using those blocks
```

这一区分避免把 “Megatron” 当作单一静态 binary。Core API、Megatron-LM training loop、NeMo 或其他上层集成可能有不同版本和 release cadence。

部署平台必须固定 exact package/commit、config schema 和 checkpoint format，不能只记录产品名。

## Kernel Optimization 与并行策略相互约束

Fused Norm、fused activation、FlashAttention 或 Transformer Engine 可以减少 kernel launch、memory traffic 或使用低精度。TP/PP/CP 会改变 local tensor shape，进而决定 kernel 是否落入高效范围。

所以：

```text
parallelism chooses local shapes
local shapes choose kernel efficiency
kernel time changes communication overlap
```

并行度不能脱离 kernel profile 单独调优。

### 低精度数据流不能只传 FP8 字节

低精度训练还须把 tensor 载荷与其消费者需要的 scale/layout 共同传递：同一 MoE activation 供 forward、input-gradient 与 weight-gradient 读取时，row-wise 和 column-wise 量化资格未必相同；FP8 字节能 transpose，不等于原 scale 沿新方向仍正确。

例如，用逐行 scale 描述矩阵的近似重建，令 `Q` 为低精度载荷，`s_i` 为第 `i` 行的 scale，则有 `X_ij ≈ s_i * Q_ij`。转置后是 `(X^T)_ji ≈ s_i * (Q^T)_ji`：原 scale 随原行身份变成了转置矩阵的列 scale，不能直接把它当作新行的 scale。如果下一个 kernel 只接受新行量化格式，就必须重新量化或选择与此布局相容的路径。更少 cast 的目标，不能消除这个消费者契约。

[FP8-Flow-MoE首版§3–4](https://arxiv.org/html/2511.02302v1#S3) 以持续低精度数据流、减少边界 cast 与轻量 operator 融合探索这一取舍，但其指数重映射仅在明确可表示范围及无 overflow/underflow 等条件下才可能保值，原伪码未闭合处不作为可执行 recipe。收益须联合结算 Q/DQ、通信 buffer/scale、permutation/padding、checkpoint 模式与反向 consumer，而不只看 FP8 GEMM。

其 16B/200B tokens 的 loss 对照与 671B 吞吐是不同证据对象；部分 full-checkpoint 配置里新路径显存更高，selective-checkpoint 的 OOM 差额也不能混为同模式普遍节省。格式、数值或净预算不合时，保留显式高精度边界、已验 blockwise 路径与原 checkpoint 计划，重新核完整训练质量，不由更少 cast 批准任意 FP8 transpose 无误差或全模型等价。

### 从“最快执行点”到 Time–Energy Pareto Frontier

只把 kernel overlap 当作吞吐优化，会漏掉训练期间持续存在的 static energy；只降低 GPU frequency，又可能
延长 exposed communication，从而让静态能耗抵消动态能耗收益。随着训练 deadline、power cap 和能源预算进入
job contract，执行计划需要把三个互相耦合的变量放在一起：communication kernel 的 launch timing、占用 SM
数量和 GPU frequency。

一个用于理解方向的简化账本是 `E_total ≈ P_static * T + E_dynamic`：`T` 是执行时长，`P_static` 是该窗口近似的静态功率，`E_dynamic` 是随执行活动变化的能量，而非实测常数。缩短时间可能减少静态项，降频可能降低动态项却拉长时间；因此最快与最低能耗不必是同一个执行点。Time–energy Pareto frontier 上的候选满足：不存在另一方案在时间和能耗两项上都不差、且至少一项更好；它不是一个普适最优 frequency。

用一组假设值选一次计划。静态功率取 100 W，同样一步，甲用 1 秒、动态耗能 200 J，总计 300 J；乙用 1.2 秒、动态耗能 150 J，总计 270 J。乙省了 50 J 动态能量，却多付 20 J 静态能量。若截止时间是 1.1 秒就只能选甲，放宽到 1.3 秒才有机会选乙。若丙再降频到 1.5 秒而动态耗能只降到 140 J，总计反升到 290 J，既比乙慢又更费电，可以从这两维的候选中剔除。这样的淘汰以完成相同更新、测量边界一致且均满足其余约束为前提。

```text
parallelism fixes legal dependencies and local shapes
→ partition independent compute / communication regions
→ profile time and energy under thermally stable windows
→ construct per-partition Pareto frontiers
→ compose a job-level frontier under deadline / energy budget
→ select, observe drift and re-profile after hardware or shape changes
```

这条路线并不否定 maximum-frequency sequential execution。后者配置最少，在 workload 短、功耗不是约束或
profile 很快过期时仍合理；nanobatching 主要缩短 iteration、降低 static-energy exposure；frequency scaling
主要改变 dynamic energy；联合搜索是在二者强耦合后增加的控制层。代价是搜索空间、热稳定测量、NVML
采样精度、通信/计算干扰建模和配置 freshness。作者在 16×A100 上的实机结果只证明列明模型、并行布局、
frequency 与 interconnect 下的 frontier 改善，70B emulation 不能外推为大集群通用收益。

## 与 DeepSpeed 的关系

历史强主线：

```text
Megatron
  Transformer computation and multi-dimensional model parallelism

DeepSpeed
  ZeRO, offload and configurable training-state runtime
```

两者能力已有重叠，也可能集成。知识树按机制而非品牌竞争组织：TP/PP 不因由 DeepSpeed 承载就改变数学，ZeRO 也不因由 Megatron distributed optimizer 承载就变成 TP。

第 41 章继续讨论 DeepSpeed 怎样将 state lifecycle 暴露为 runtime policy。

## 平台接入契约

训练平台至少管理：

- Model config 与支持的 divisibility constraints。
- TP/PP/CP/EP/DP degrees 和 physical placement。
- Global batch、micro-batch 与 schedule invariants。
- Data/tokenizer/checkpoint versions。
- Runtime package、container、kernel/library versions。
- Per-group communication、stage bubble、memory 和 loss metrics。
- Checkpoint save/restore/conversion tests。

平台若只透传 CLI flags，就无法在提交前发现 GPU product 不匹配、head 不可整除或 global batch 意外变化。

## 一个配置验证顺序

```text
1. validate model dimensions and parallel degrees
2. derive world-size / rank-group coordinates
3. map groups to topology
4. derive microbatches and global batch
5. estimate per-rank model/activation memory
6. validate checkpoint layout
7. run single-step numerical smoke test
8. profile short run before full token budget
```

框架能初始化 communicators 只是第 2 步成功，不代表整套 recipe 已可生产运行。

## 本章在知识树中的位置

```text
TP / PP / DP / CP / EP / state sharding
-> process-group and schedule composition
-> Megatron Core / Megatron-LM
-> distributed checkpoint and topology mapping
-> Training Operator / GPU Scheduler
```

本章承担“并行机制怎样组合成 Transformer training runtime”。第 41 章用 DeepSpeed 收束另一条 state/offload runtime 主线，Part VI 再处理集群平台治理。

沿 Communication 横线，第 21、22 章先暴露 token dispatch 与 long-context exchange，第 36～39 章定义并行通信语义，本章把它们组合进稳定 process groups。第 52、55 章随后进入动态 inference workers 与 KV transfer；共享的是 locality、completion 与 topology 约束，变化的是 participant、state identity 和 failure boundary。

## 自检问题

1. 为什么 TP、PP、DP 都正确仍需要统一 runtime？
2. 64 GPU 例子中的 rank 怎样同时属于 TP 与 DP groups？
3. 为什么 3D parallelism 不再覆盖完整并行空间？
4. Process group 为什么是执行语义而不只是 rank list？
5. Global batch 怎样与 PP micro-batch schedule 保持一致？
6. SP 与 CP 分别处理什么 activation/context 问题？
7. Distributed optimizer 与 TP/PP shard coordinates 有何关系？
8. Distributed checkpoint 为什么是训练 mapping 的反向过程？
9. Megatron Core 与 Megatron-LM 的稳定区别是什么？
10. 为什么平台不能把 Megatron config 当作任意 CLI passthrough？

## 小结

Megatron 将 Transformer operators、多维 process groups、pipeline schedule、distributed optimizer、kernel 和 checkpoint 组织成一套训练执行体系。它的核心不是并行维度数量，而是维护每份 global state 在各时间点的 ownership 与 communication transition。

多维组合让大模型训练可扩展，也让 topology、global batch、local kernel shape 和 checkpoint layout 成为同一配置的一部分。框架名称不能替代这些机制契约。沿这条梯度追到更新完成，还要问一件事：下一次前向要读完整参数时，由谁发起取回，最后一个读者何时放手？下一章把这两个时刻落实到训练运行时。

## Review notes

- `SF-2025-ARXIV-2511-02302` — Daily2025-11-06补Nov05；exact-v1 §3.1/Eq1–16/Alg1、§3.2–3.3/T1及§4/T2–3，2+2+2=6，仅训练consumer的scale/layout身份与全cast/checkpoint费用深入。Alg1与推导不一致/表示范围边界未闭，不采用完整零误差recipe；质量16B与效率671B分账，21%相对Blockwise非BF16、full模式显存反退保留。未核代码、图像素或复现；完整PRE/实际SAVE/selfread/solePOST据本日canonical实际后到层，不预签。

本轮 Review 保留多维并行 runtime 定位，补齐 64-GPU rank-grid 例子、group semantics、global batch、SP/CP/EP、distributed optimizer、checkpoint 反向映射、kernel coupling 与平台验证顺序。当前框架能力已对照 Megatron Core 官方文档，定稿时仍需重新核验版本。

时效性边界：截至 2026-07，官方 Parallelism Strategies Guide 仍将 DP、TP、
PP、CP、EP 与 Megatron-FSDP 作为可组合维度；本章只固化这些机制职责，不
固化示例 flags、推荐规模或产品支持矩阵。

Primary-source / official documentation 校验入口：

- Mohammad Shoeybi et al., "Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism", 2019: https://arxiv.org/abs/1909.08053
- Deepak Narayanan et al., "Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM", 2021: https://arxiv.org/abs/2104.04473
- Megatron Core Overview: https://docs.nvidia.com/megatron-core/developer-guide/latest/get-started/overview.html
- Megatron Core Parallelism Strategies Guide: https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/parallelism-guide.html
- Megatron Core Distributed Checkpointing API: https://docs.nvidia.com/megatron-core/developer-guide/latest/apidocs/core/core.dist_checkpointing.html
- Kareus（kernel schedule、SM allocation 与 frequency 的联合 Pareto 搜索；作者实验边界）:
  https://arxiv.org/abs/2601.17654
