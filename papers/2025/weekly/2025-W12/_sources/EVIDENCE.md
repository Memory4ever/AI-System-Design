# 2025-W12 精确证据及 Books 写前建议

作者证据及拟议稿如下；主线反馈和实际写入单列末节。历史拟议稿不是独立 PRE／POST，也不替实际落盘。未运行 GPU、Ray、模型训练、论文评测或新增测试；版本号、原测试源码或厂商叙述均不算本地复现。

## vLLM v0.8.1：预处理结果的容量记账

- [v0.8.0 L828–848](https://github.com/vllm-project/vllm/blob/v0.8.0/vllm/multimodal/processing.py#L828-L848)虽有张量 `nbytes` 分支，但传入 `MultiModalKwargs` / `MultiModalKwargsItem` 容器不会被普通 JSON tree 走到数据叶子；会落到仅数 wrapper 的路径。用 [#15114 维护者说明与 diff](https://github.com/vllm-project/vllm/pull/15114)和 [v0.8.1 L854–893](https://github.com/vllm-project/vllm/blob/v0.8.1/vllm/multimodal/processing.py#L854-L893)核实 wrapper 展开 `.data`，字段取 `.data` 后递归求和；张量叶取 `nbytes`，结果被 `LRUCache(..., getsizeof=...)` 真正消费。原 release 测试 [L895–934](https://github.com/vllm-project/vllm/blob/v0.8.1/tests/multimodal/test_processing.py#L895-L934)检查数值计账，不是完整进程的内存上界。别名/共享 storage、allocator、其他对象与进程 RSS 不由叶级总量承诺；不将这个 host 侧预处理例当 GPU paged KV 或 v0.8.0 的 logprobs 路由。
- 同发行正确性核查边界：样本 token ID 的 dtype ([#15065](https://github.com/vllm-project/vllm/pull/15065)) 与 TPU 已 padding chunked prefill ([#15037](https://github.com/vllm-project/vllm/pull/15037)) 是各自类型／后端适用域；release 也把多个 structured-output backend 的重构 ([#14694](https://github.com/vllm-project/vllm/pull/14694)) 列为 V1 变化，不能以 backend 接口从属关系保证语法等价、缓存安全或任务调度收益。此报告候选只采可追溯 `getsizeof` 正确性，不以标签直接关闭能改变其他机制的潜在证据。
- Books 建议（待独立 PRE、批准及核目标 diff）：`INFER-VLLM` [Ch50](../../../../../books/part-05-inference-system/50-vllm.md) “一个 Request 的 Engine 流”同一节（现有 cache 命中消费资格之后）。原段解决 KV cache 命中能否供应逐请求评分；不解决另一个缓存计量器的所有权。拟仅加以下段，章末一条精确版本证据，不重写原段：

> 命中可用和缓存能否受容量约束是两件事。vLLM 0.8.1 的多模态预处理缓存修复从包装对象下钻到张量叶，使用张量的逻辑字节数参与 LRU 计量；只给包装对象计大小会把大结果错误地记成小条目。测试应让一大一小两组嵌套结果同时走计量和淘汰，不能只看命中率。这个数字不等进程 RSS，也不是 GPU KV block 预算；共享存储和别的驻留状态需要另算。

## Transformers v4.50.0：装载算出的 TP 布局何时落地

- [v4.49.0 L4319、L4422–4430](https://github.com/huggingface/transformers/blob/v4.49.0/src/transformers/modeling_utils.py#L4422-L4430)在 `_load_pretrained_model` 后再 `model.tensor_parallel(device_mesh)`；[#35996 变更及测试](https://github.com/huggingface/transformers/pull/35996.diff)将拆分带入装载，并提供 per-device `max_memory_allocated` 上限收紧的回归意图（包含复制模块和余量）；**不是把 PR 分支原代码等同于正式 tag**。精确 [v4.50.0 L747–815](https://github.com/huggingface/transformers/blob/v4.50.0/src/transformers/modeling_utils.py#L747-L815)：逐参数检查 expected keys，未量化 safetensors 走 `get_slice`；有 `device_mesh` 进入 `shard_and_distribute_module`，而非先执行非 TP 分支的 `param[...]` 再在整模上 `tensor_parallel`。精确 [集成函数 L500 起](https://github.com/huggingface/transformers/blob/v4.50.0/src/transformers/integrations/tensor_parallel.py#L500)区分有切分策略和复制参数；`device_map`、文件布局/量化、转换缓冲、未切参数与全局聚合内存是不同边界。PR 对测试阈值的改动属于 PR 证据；旧路径 `tests/tp/test_tp.py` 在 v4.50.0 raw URL 返回 404，不把 PR 测试说成该 tag 同路径或本地运行结果。
- [#35029](https://github.com/huggingface/transformers/pull/35029.diff)是另一真实差额，但同发行家族只计一次。[v4.50.0 分支 L870 起](https://github.com/huggingface/transformers/blob/v4.50.0/src/transformers/generation/utils.py#L870-L909)用两 tokenizer 和 `do_sample` 决定不同 candidate generator；[translator L716–731](https://github.com/huggingface/transformers/blob/v4.50.0/src/transformers/generation/candidate_generator.py#L716-L731)对准可映射 ID，目标侧其余 assistant logits 保持过滤值。[同版 generator](https://github.com/huggingface/transformers/blob/v4.50.0/src/transformers/generation/candidate_generator.py#L783)区分重分词的前缀与在映射支持集内提议 logits；不是对任意多子词路径枚举和概率求和，也不由 release 标题证明任何组合都比 target-only 快。Ch48 已有两条具体边界（“Draft 与 target 的词表不同”及“受限在共同 token”两段），本次不重写。Beam 向量化及其他模型加入不以发布日期赋予性能结论。
- Books 建议（待独立 PRE、批准及读真实 diff）：`TRAIN-TENSOR-PARALLEL` [Ch37](../../../../../books/part-04-training-system/37-tensor-parallel.md) “Checkpoint 与 Layout Conversion”现讲旧新分片格式、严格 layout 与 logits/loss；未分账“最终布局正确”和“加载期峰值”。拟加一段（只限本节与一条末注）：

> 最终每张卡只持有一片，不代表启动时装得下。Transformers v4.50.0 的 TP 装载路径在读入单个参数时就按设备网格交给分片和分发逻辑，避免先在一个 rank 装好整模才换布局。未量化 safetensors 的切片读取与其他文件、量化路径不是一回事；没被切的参数、转换和临时缓冲也要算。验收既看 rank 峰值，也用固定输入检查加载后的布局和数值，不能用稳态驻留替代启动峰值。

## Ray 2.44.0：接收设备不是传输路径

[#50778 精确差分](https://github.com/ray-project/ray/pull/50778.diff)新增 target device 与在解码所收到的 payload 时的明确分支；[tag serialization L107–188](https://github.com/ray-project/ray/blob/ray-2.44.0/python/ray/experimental/channel/serialization_context.py#L107-L188)把 shared-memory/Numpy 载荷所保留的源 `device.type` 与实际传输路径分离：`Device.DEFAULT` 以源设备类型重建，显式 CPU 或 GPU/CUDA 是接收请求，不承诺保留源 ordinal。GPU→共享内存仍需 staging；NCCL placeholder 回填是相应另一分支。[TorchTensorType L68–104](https://github.com/ray-project/ray/blob/ray-2.44.0/python/ray/experimental/channel/torch_tensor_type.py#L68-L104)拒绝显式 CPU + NCCL；不同节点、无 GPU 或同驱动进程的支持不能从单一分支泛化。PR 说明和测试矩阵是静态证据，不支持发布页的 `<50 us` 在目前任意栈成立。

Books：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md)拥有通信与执行设备的分层校验，不将 Ray API 移到 NCCL／GPU placement owner。这里最小已证是一个 Beta API 版本从旧序列化惯例到可指定重建设备的镜鉴；不替代通用通信设计，单独保留报告。Ray Train state export 不是 checkpoint recovery，Ray Serve `gen-config`／bulk deploy 的便利不能从发布说明推出编译图速度。

## MCP Python SDK 1.5.0：本地子进程环境兼容边界

[#327](https://github.com/modelcontextprotocol/python-sdk/pull/327.diff)单点改变被启动子进程 `env` 的构造：有用户 `env` 时原先整份使用显式值，现改为 `{**get_default_environment(), **server.env}`。 [tag stdio L16–51](https://github.com/modelcontextprotocol/python-sdk/blob/v1.5.0/src/mcp/client/stdio.py#L16-L51)默认项为分平台挑选的集合并有过滤，不是复制整个父进程环境；[L91–115](https://github.com/modelcontextprotocol/python-sdk/blob/v1.5.0/src/mcp/client/stdio.py#L91-L115)显式同名值优先，不能把省略当清除允许项，也不能宣布隔离成立。[#312](https://github.com/modelcontextprotocol/python-sdk/pull/312.diff)则把已有 SSE 应用挂到 ASGI 服务，两者不变更 [03-26 protocol revision](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-03-26)之前的线语义。仅作兼容和最小权限防御判断，不提供攻击条件、复现或命令。Books：[Ch83](../../../../../books/part-07-agent/83-mcp.md)区分 protocol/transport 与 server trust，具体默认名单属 SDK 版本，保周报不会改章的一般权限合同。

## Kueue v0.11.0：拓扑感知抢占与快照

[#4171](https://github.com/kubernetes-sigs/kueue/pull/4171.diff)把候选 workload 的模拟增删反映到 snapshot 的 TAS domain usage；[#4418](https://github.com/kubernetes-sigs/kueue/pull/4418.diff)进一步允许 TAS cohort 内抢占，`Fits` 检查拓扑域占用；[tag `updateAssignmentForTAS` L462–485](https://github.com/kubernetes-sigs/kueue/blob/v0.11.0/pkg/scheduler/scheduler.go#L462-L485)在存在抢占目标时模拟释放后重新求放置，还原快照；无目标时模拟移除所有 TAS workload 用于尝试计算预留需求，不是实际全队列驱逐。quota 可空不等所需拓扑域可放；选择、预留、真实驱逐及 Pod placement 是不同事件。版本受 feature gate、flavor、标签、抢占策略影响，不证明始终可调度或 end-to-end 排队时间下降。

Books：[Ch63](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) “从 Pod Placement 到 Workload Snapshot”及前件已有 gang、quota、placement 与拓扑不能互代的通用关系；没有把抢占候选的虚拟移除明确带进同一域余量再做预留判断。若以长期例证采用，唯一 owner 是 `PLATFORM-GPU-SCHEDULER`；待 PRE 的窄稿如下：

> 抢占让出全局配额，不保证让出正确的一组机器。Kueue v0.11.0 的拓扑感知分支模拟拿掉抢占目标时，也在同一快照扣除它们的拓扑域占用，再对等待任务重算放置；随后恢复模拟状态。没有可执行目标时推算的预留只能代表条件需求，不能当成已经驱逐或分配。验收应分别看配额、每个可放置域的余量和真正的 Pod 落点。

## Dynamo 初次发布与 METR 原始度量

- [Dynamo 初次 tag](https://github.com/ai-dynamo/dynamo/releases/tag/v0.1.0)与[同期技术文章](https://developer.nvidia.com/blog/?p=95274)有不同证据权限。tag 的交付项包括 PD 拆池、KV-aware routing、系统内存 offload 和 NIXL，vLLM 覆盖最齐；其余 backend 不具有同日 feature parity。文章提出的 Planner、独立多层 cache manager、跨 SSD/object store 在 tag 中是未来计划。命中不足、传输/排队时间或 layout 不匹配仍可使聚合路径更合理。不用宣传性能数字或后来的 API 修补 launch 事实。`INFER-DYNAMO` [Ch52](../../../../../books/part-05-inference-system/52-dynamo.md) “从 2025 Launch 到后续三路径架构”已经将角色形成与后来实现分开，“一个两池小例子”已给局部性净收益反例；本周只补版本事实，不改书。
- [METR exact v1](https://arxiv.org/pdf/2503.14499v1) §3–4、Figures 1–2、§6、§8.2：以成功人类的标注用时作为任务长度横轴，在给定 task population、模型和 scaffold 上拟合成功概率，再查询 50% 或 80% 位置；约 170 个任务的配方及分层 bootstrap 约束不确定性，不能用 Agent 自身的墙钟换算人类时长，也不代表所有真实工作、生产 SLO 或单调可持续的外推。更杂乱/少结构任务的成绩及横轴估算质量限制迁移；现在网页的 TH1.1 不作为 v1 结果。[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#不确定性必须绑定覆盖假设而不是装饰性置信区间)已经用同一个任务族、任务、尝试分层重采样及 50%/80% 拟合阈值作例，另分开横轴估计误差；不重复写入。

## 四项旧稿已恢复的精确 v1

- [RSD](https://arxiv.org/html/2503.13358v1#S3) §§3.2–3.5、4、Table 2、App. A/F。学习一个由学生当前产生的恢复结果训练出的代理 ResShift，比较其与固定 teacher 的条件反向过程；不是直接复用教师的单步输出，联合过程对照也不是 VSD 的逐时刻边缘。ImageNet-Test Table 2 对照中 teacher 15 NFE、25.01 PSNR/0.231 LPIPS，完整 RSD 1 NFE、24.31/0.193；仅蒸馏 23.97/0.217。监督/GAN 条件同时变化，不能把完整方法的差额全归联合目标。App. F 仍有伪影，教师不真也不能证明恢复出的细节真实。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)中已有蒸馏到少步的代理及监督/感知两轴；具体 SR 配方只在报告保留，不另写章节或宣称纯 NFE 能换算端到端。
- [TULIP](https://arxiv.org/html/2503.15485v1#S3) §§3.1–3.3、4.1/4.3 Table 5。保留跨模态对齐同时加模态内对比、多视角视图与重建，避免文本可描述语义吞掉低层视觉信息；Table 5 第一组从 `+I/I&T/T` 到 Reconstruction 再到 GeCo，MMVP 17.4→18.2→20.3，LLaVA 82.3→82.1→81.9；并非两轴同时更好。训练再合成视图、重 caption、需额外模型和训练预算；从主表不能完整识别组件。[Ch23 的表示责任小节](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#统一-visual-tokenizer-也可以拆分表示责任)已经要求在改变训练支路时分别验收理解、重建和生成；TULIP 的配方不支持普遍统一，反侧保留在报告，不重写该原则。
- [TokenBridge](https://arxiv.org/html/2503.16430v1#S3) §§3.1–3.3、4.2–4.4 Tables 1–3、App. B/C。先训练连续 VAE 再逐维量化，不联合学离散码本；大联合 token 拆成每维小分类，依赖由轻量通道 AR head 补回。独立并行预测质量退化；增大分组词表在作者 B=16 对照 gFID 2.28→3.24，即使增加参数仍退。App. B 单 token、batch=1、A100、100 次 run 对 MAR（100 步）的 5.94× 不是整图时延或其他采样预算下的可比值；codec、外层空间生成与内层 channel clock 均计费。[Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#量化单位预测符号与实际码费)的符号预算、MGVQ 并列分组和全局 channel codeword 已分开讲量化轴、联合类别空间和生成开销；[Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)已用有序多通道生成区分条件依赖与独立读出。TokenBridge 的位置内 AR 不是这两处既有工件，但对已有原则提供的是另一个有限论据，不足以再设新书稿例；只留报告，不进入 PRE。
- [VideoRFSplat](https://arxiv.org/html/2503.15855v1#S4) §§4.1–4.2、5.1–5.4 Tables 1–4、App. C.1。Pose-ray 和 video latent 各有 stream，经跨流模块交换，训练匹配两 timestep；采样时 pose 先清晰，让当前较噪图像读到更可靠的几何提示。Table 3 同设置比同步，用质量和 text→image 指标支持局部收益，增大偏移/附加 CFG 不单调；早期 pose 仍可能误导，整体收益无从只归该日程。生成相机不是真实观测，无在线状态写权；局部 CLIP/FID 不替代几何正确性。`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)负责视角生成及状态边界；先作报告中的联合生成例证，不用已存在的真实观测写入权重述，也不把新 schedule 挂进真实持久状态小节。

## 后置独立核对与 Books 作者交接

主线用户在作者草稿和首批交接之后，以非作者身份回传三项确版证据／Books PRE 通过及窄写批准。此处不将反馈日期倒填成首批准入，也不把作者落盘当作独立 POST。写入范围为三章各一段＋一条简末注：

| 章节与 marker | 实际退出条件及未通过事项 |
| --- | --- |
| [Ch50 请求流](../../../../../books/part-05-inference-system/50-vllm.md#一个-request-的-engine-流) `SF-2025-VLLM-15114` | 正文 L146、末注 L425：v0.8.1 解开 MultiModalKwargs 及字段到 Tensor.nbytes；不授 RSS、容量实测及 GPU KV。 |
| [Ch37 Checkpoint 与 Layout Conversion](../../../../../books/part-04-training-system/37-tensor-parallel.md#checkpoint-与-layout-conversion) `SF-2025-TRANSFORMERS-35996` | 正文 L338、末注 L398：未量化的 `.safetensors` 句柄遇 `device_mesh` 才交给 shard/distribute；普通分支 `param[...]`。仅加载临时峰值以及 key、shape、dtype、分片验收。 |
| [Ch63 Workload Snapshot](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#从-pod-placement-到-workload-snapshot) `SF-2025-KUEUE-4418` | 正文 L260、末注 L438：gate + Preempt +（请求 TAS 或 TAS-only 队列）且有目标时，模拟移除→复算→恢复；无目标为空集群假设用于后入保护，不授实际驱逐、预约原子性或绑定。 |

主线同时限定：Dynamo v0.1.0 的 Future plans 不授 Planner／额外 KV tiers 已交付，后端成熟度分开；TULIP 与 TokenBridge 留报告。外部来源的时段、版本、暂停条件均以 §2、§5 和 discovery 的原件停点为准。无运行复现。

## 独立 POST

主协调（非原始作者及三处写入者）在保存后核读三处实际正文、相邻推导和各一条末注。Ch50 从 KV 可读资格转到独立的主机预处理 LRU，按张量叶的逻辑字节计量，不代进程 RSS 或 GPU KV；Ch37 从 checkpoint 布局转到装载时物化，明确未量化 safetensors 和设备网格条件、稳态与临时峰值分验；Ch63 从调度允许与运行就绪的区别转到拓扑快照的模拟检查，保留有目标与无目标两条路径，不签真实驱逐/绑定。三处写后通过；没有 GPU、模型或集群回归，不由此签整周状态。

## 后置校准后的作者定点再审

实际顺序：作者先发首批拟入选/代表排除，随后收证并保存草稿，没有在草稿展开前取得整批独立准入；主线后来先核三处 Books 的确版差额并批准 PRE，作者才保存三处；其后主线回传三处实际 POST 通过，并按拟分逐件校准 11 项。作者在本节按该次反馈重新核对受影响的证据、版本边界和代表排除。这是后置顺序补救，不把首批发送、后置 PRE、POST、11 项准入或本节自查彼此代替；§6 仍由主线另签。

| 复查材料 | 作者实际定点再审及后果 |
| --- | --- |
| vLLM / Transformers / Kueue（3） | 再对读 [v0.8.0 包装计量](https://github.com/vllm-project/vllm/blob/v0.8.0/vllm/multimodal/processing.py#L828-L848)、[v0.8.1 解包](https://github.com/vllm-project/vllm/blob/v0.8.1/vllm/multimodal/processing.py#L854-L893)和 `currsize` 对照；保留逻辑 `nbytes`，不改为 RSS、限额实测或 GPU KV，已审 v0.8.0 的 KV 路径不重列。[v4.49.0 先装再 TP](https://github.com/huggingface/transformers/blob/v4.49.0/src/transformers/modeling_utils.py#L4422-L4430) 对 [v4.50.0 L775–815](https://github.com/huggingface/transformers/blob/v4.50.0/src/transformers/modeling_utils.py#L775-L815) 仍需分别声明未量化 safetensors、device mesh 和普通 `param[...]`；跨词表提议的 logits 映射不是任意多子词事件的合计概率。[Kueue L462–485](https://github.com/kubernetes-sigs/kueue/blob/v0.11.0/pkg/scheduler/scheduler.go#L462-L485)确有 gate、Preempt、TAS 请求或 TAS-only 条件；有目标的模拟移除、恢复与空集群假设分支不能互换。三项的候选分数与已写范围不变，主线已回传三处独立 POST 通过；本次不改书。 |
| Ray / MCP Python SDK（2） | 对照 [Ray 2.43.0 按接收 worker 决定](https://github.com/ray-project/ray/blob/ray-2.43.0/python/ray/experimental/channel/serialization_context.py#L120-L154)和 [2.44.0 L127–172](https://github.com/ray-project/ray/blob/ray-2.44.0/python/ray/experimental/channel/serialization_context.py#L127-L172)：新默认重建使用发送方 device **type**，不保留源设备 ordinal，也不替代 transport；shared-memory staging 及显式 CPU/NCCL 限制仍在。[MCP 1.4.1](https://github.com/modelcontextprotocol/python-sdk/blob/v1.4.1/src/mcp/client/stdio.py#L94-L108)有显式配置时替换默认，[1.5.0](https://github.com/modelcontextprotocol/python-sdk/blob/v1.5.0/src/mcp/client/stdio.py#L91-L115)把同名值覆盖到默认筛选名单，不继承整个父环境；[#312](https://github.com/modelcontextprotocol/python-sdk/pull/312.diff)只是旧 SSE 的 ASGI 挂载，[03-26 协议](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-03-26)不回填。二者都继续只作版本限定报告，不接管 Books 的通用通信或权限论证。 |
| Dynamo / METR（2） | 重核 [v0.1.0 tag](https://github.com/ai-dynamo/dynamo/releases/tag/v0.1.0) 的交付清单和 Future plans：有首版系统内存 offload，不等下一版独立多层管理器或 Planner 已交付，不把 vLLM 可用组合授给其他 backend。回看 [METR v1 图 1、§4](https://arxiv.org/pdf/2503.14499v1#page=10)说明 bootstrap 是依次 task families、tasks、runs 取样，不可当独立 run 反复抽样；成功率阈值与横轴的人类耗时、动态网页 TH1.1 分立。两项既有 Ch52/Ch66 处置不变；无新增候选或改书。 |
| RSD / VideoRFSplat（2） | 重核 [RSD Table 2](https://arxiv.org/html/2503.13358v1#S4) ImageNet-Test，与 teacher 比 15→1 NFE、PSNR 25.01→24.31 而 LPIPS 0.231→0.193；不同全参考相似度／感知距离不能汇成保真全胜，distill-only 与加监督后的结果也不混。回看 [VideoRFSplat §4.1、§5.3 Table 3](https://arxiv.org/html/2503.15855v1#S5.SS3) 的同步基线、pose 优先的 δ 扫描与改动 CFG：质量与文本对齐并非沿 δ 单调，生成 pose 不是可信观测。不认新 benchmark 结论或新 Books 需要，两项继续仅报告。 |
| TULIP / TokenBridge（2） | 再按 [TULIP exact v1 Table 5](https://arxiv.org/html/2503.15485v1#S4) 的同一行组核 MMVP 上升、LLaVA 未同向；[TokenBridge exact v1 Table 2](https://arxiv.org/html/2503.16430v1#S4.SS3) 上分别沿独立预测、条件 AR 与联合词表放大三条路径比，不能把通道离散性误作统计独立。Ch23 representation/监督分项、量化单位与实际码费，以及 Ch24 条件依赖已足以承载设计判断；留两个确版反例，不写两章、不缩候选。 |
| 代表排除、重开边界 | 复核 [v0.8.0 Daily 已审与 POST](../../../03/_sources/daily-20250320/INDEPENDENT.md#0320-整日非作者终验)不是补丁 #15114；[Mistral Small 3.1 官方评估](https://mistral.ai/news/mistral-small-3-1/)的视觉、128k 和总模型评估没有把训练变化与单个机制做可归因对照；MCP 协议排除如上。[Judge Anything v1](https://arxiv.org/abs/2503.17489v1)在 Fri 14:00 EDT 后提交，精确 DOI 的 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2503.17489) 登记仍限定 03-25 北京日，不重领；[TensorRT-LLM v0.18.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.18.0)正文明说不含早期 dev 功能，04-02 稳定版不能充当本窗工件差分。原停止、暂停及外部恢复条件保留，无新候选。 |

再审后 §3 的 11 项、三处既成 Books 和无新增书稿处置均未变化。以上只是作者对主线后置校准及实际 POST 回传后的局部落实，不调整报告状态、不签最终独立复核。
