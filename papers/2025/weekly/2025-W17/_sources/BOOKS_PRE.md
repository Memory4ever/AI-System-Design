# W17 Books 对照与写前候选

作者逐处对读实际章和本周固定原件。以下是写前提案与已有覆盖判断；三段已获主线独立 PRE 和窄授权，实际稿以 Books 为准。下方作者回读不是独立 POST，也不替 §6。

## Ch73 / PyTorch compile artifacts

`PLATFORM-PRODUCTION`：[Ch73 §Production Contract](../../../../../books/part-06-ai-infrastructure/73-production-best-practice.md#production-contract)，建议接当前 OCI 段（以 “下载完成、解压开始和runtime ready不能混成一个状态” 定位）。现有段验证镜像 layer 的字节身份与启动准备，未区分可加载的编译制品和目标执行真正可复用的制品。合适的落点是制品资格，不是 CP 或训练 checkpoint。

> 冷启动还可预填编译缓存，但产物能装入不等目标执行已命中。PyTorch 2.7.0 可导出已登记的 Inductor、Autotune、AOTAutograd 和 PGO 条目，装入节点本地缓存后仍须由执行端按相容版本、cache key 和实际编译条件消费。它不恢复模型、优化器、进程组或运行状态；回放应分别核验制品加载、目标路径实际命中和首次请求就绪时间，不兼容或未命中时仍走原来的编译路径。下载、解码、装入和冷编译回退一起计费，不能从导入成功推冷启动 SLO。

拟末注：`PyTorch v2.7.0`，固定 [Compiler API](https://github.com/pytorch/pytorch/blob/v2.7.0/torch/compiler/__init__.py#L399-L428)、[缓存类型/条目](https://github.com/pytorch/pytorch/blob/v2.7.0/torch/compiler/_cache.py#L21-L105)；仅制品资格与冷启动验证，未测运行。发布和首件分发各用 [固定版证据](EVIDENCE.md#pytorch-270) 的时钟。

## Ch63 / DRA Resource Slices

`PLATFORM-GPU-SCHEDULER`：[Ch63 §DRA 带来的资源表达](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#dra-带来的资源表达)，建议在现有 ResourceSlice/scheduler/kubelet 三环之后、继续讨论分配成本之前，不改现在的 1.34 稳定版时间。现有段说明谁广告、分配和 prepare；新增点是更新中如何判广告视图资格，以及它不承担恢复事务。

> 在 v1.33 的 beta structured parameters 中，`ResourceSlice` 切分的是 driver/pool 的设备广告，不是设备身份或分配记录。需要完整设备集合的消费者先按 pool 选最高 generation，再用该 generation 的声明分片数检查是否齐全；滚更不必删掉再发布所有 `ResourceSlice`，但齐套检查不是原子快照。设备广告在驱动滚更中继续可见，也不证明 `ResourceClaim` 的分配、节点 prepare 状态或工作负载可以一起恢复；仍按各自状态核验，不用旧广告猜测可调度性。

拟末注：固定 [v1.33.0 ResourceSlice/ResourcePool](https://github.com/kubernetes/kubernetes/blob/v1.33.0/staging/src/k8s.io/api/resource/v1beta2/types.go#L41-L57) 和[官博 structured parameters](https://kubernetes.io/blog/2025/04/23/kubernetes-v1-33-release/#structured-parameter-support)，限 beta 资源广告、generation/完整度与滚更生命周期，不把同版本其他 gate 算入 GA，不签集群复现。

## Ch24 / MAGI-1

`MULTIMODAL-GENERATIVE-PARADIGMS`：对读 [Ch24 实际章](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 中 “活跃窗口内的不同位置还可以处于不同噪声进度” 段和相邻 clean 提交讨论：已有错时噪声、可修改域和提交时点分离。四月 MAGI-1 提供另一个块因果实现示例，并不改变这一论点；固定版和日期留在 [EVIDENCE](EVIDENCE.md#magi-1)，不另增正文或末注。五月全文不替四月确版。

## Ch36 / MagiAttention

`TRAIN-DISTRIBUTED-TRAINING`：[Ch36 实际章](../../../../../books/part-04-training-system/36-distributed-training.md) 的 Context Parallel 段中，以 “Packed sequence中的document若彼此被mask隔开” 的 FlashCP 完整段为前肩、随后 “通信分块也不必同时规定Attention的计算任务大小” 的 LiquidCP 为后肩。已有两个负载目标及按文档减少通信；新增点仅是当 mask 不等同文档形状时，用合法交互面积做受等容量约束的分派。后面的 MagiAttention v1.1.7/1.1.8 段只管 LSE 与梯度写入，不改。

> 等 token 能保留非 Attention 工作的粗粒度均衡，却不能平衡每段在实际 mask 下看到多少 K/V。MagiAttention v1.0.0 在可等分的固定 chunk 上，用可见 query-key 对数近似 attention 工作，先分较重的 chunk，再放进当前估算负载最低且未满的 rank，仍给每 rank 相同 chunk 数。它更换的是分派，不更改 mask 或梯度贡献；mask 面积不是通信字节或 GPU 实际时间，贪心也不保证最优。重排、索引/通信计划和输出梯度回归一起验，整步不划算时保连续分片或原 CP 路径。

拟末注：[v1.0.0 Release](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.0)、[固定 solver L760–835](https://github.com/SandAI-org/MagiAttention/blob/v1.0.0/magi_attention/meta/solver/dispatch_solver.py#L760-L835)、[作者算法说明](https://sandai-org.github.io/MagiAttention/blog/#comp-load-balance)。核静态分派，不从套件结果承诺新拓扑、任意 mask 或全训练收益。

## SGLang 与评测已有覆盖

`INFER-SGLANG` [Ch51](../../../../../books/part-05-inference-system/51-sglang.md#偏好探索与约束执行开销) 已区分候选空间/合法 mask 与执行开销；post2 只增执行路径。`INFER-PD-DISAGGREGATION` [Ch55](../../../../../books/part-05-inference-system/55-pd-disaggregation.md) 已区分 decode-ready 和记账完成、数据面与控制面；post3 的 NIXL 注册和查询不改归口。`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的配对比较、分母和按可见证据判断覆盖 CameraBench / All-Angles，后者的具体题型反侧留 §4，不能证明一般感知能力。

## 作者写入与实际回读

2026-12-08 北京时间，在主协调独立写前批准并授权三个落点后落盘。已从磁盘顺读每处正文、前后和短末注；每处只增加一段正文、一条 Review note。未执行 CUDA、冷启动、滚更或训练，没有改 Ch24、索引和 Learning State。作者完成后释放这三处及 W17 README 的审核写入锁，等 Carver 独立 POST；没有代签。

| 实际 owner | 段落标记/位置 | 作者回读边界 |
| --- | --- | --- |
| [Ch73 Production Contract](../../../../../books/part-06-ai-infrastructure/73-production-best-practice.md#production-contract) | `SF-2025-PYTORCH-270-CACHE`，OCI 段后、Progressive Delivery 前；同章 Review notes 首条 | 导入、实际命中、首次请求就绪与进程状态分开，保原冷编译和端到端成本 |
| [Ch63 DRA](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#dra-带来的资源表达) | `SF-2025-KUBERNETES-133-DRA`，1.34 core 简述后、1.34 扩展清单前；同章 Review notes 首条 | 最高 generation/齐套只是广告资格，不是原子快照/claim/prepare；原 1.34 GA 与扩展 gate 保留 |
| [Ch36 Context Parallel 所在章](../../../../../books/part-04-training-system/36-distributed-training.md) | `SF-2025-MAGIATTENTION-100-DISPATCH`，FlashCP 后、LiquidCP 前；同章 Review notes 首条 | 整除、等 chunk 数、最大先送最轻未满桶、面积非墙钟；后续 v1.1.x LSE 和梯度段不动 |

非写入者 Carver 在作者落盘并回读后检查了这三处实际正文、邻段、末注和固定原件，三处均通过静态写后；逐处证据与边界见[独立 POST](INDEPENDENT.md#books-独立-post)。这不替周报终验，也不代表运行验证。
