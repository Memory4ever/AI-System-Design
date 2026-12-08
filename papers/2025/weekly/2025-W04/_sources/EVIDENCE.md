# W04 证据与书稿交接

## 首批独立准入校准

2026-12-08，主执行者（非 W04 作者）独立校准通过有限命题。其判断用于准入，不代替整周验收：

- [Prime Intellect](https://www.primeintellect.ai/blog/intellect-math) 的 Better Initializations / Performance 支持在作者所述同 RL setup/data 下比较 47 vs 592 RL steps。733k vs 230k 的 SFT 规模、教师与轨迹长度共同改变；约十倍 GPU 小时差额只归 RL 阶段，不能推出总体训练/造数成本、无泄漏或跨地域 RL 已验证。作者所报 SFT 冗长、自问循环是保留反侧。
- [Transformers v4.48.1](https://github.com/huggingface/transformers/releases/tag/v4.48.1)、[#35651](https://github.com/huggingface/transformers/pull/35651) 和 [#35787](https://github.com/huggingface/transformers/issues/35787) 构成实质性纠错候选，要求回到两个版本的 Trainer condition 与分母，不能拿当前文档代替历史代码。
- [Codestral 25.01](https://mistral.ai/news/codestral-2501/) 官方 01-13，窗外；[Triton RELEASE.md](https://github.com/triton-lang/triton/blob/main/RELEASE.md) 的官方日签为 01-22，但 PyPI promotion 本身不够。后续发现的是独立可核的编译接口变化，不复活 promotion 候选。

## v4.48.0 → v4.48.1 Trainer 深入

精确发行版本：[4.48.0 Trainer](https://github.com/huggingface/transformers/blob/v4.48.0/src/transformers/trainer.py#L3674-L3717)、[4.48.1 Trainer](https://github.com/huggingface/transformers/blob/v4.48.1/src/transformers/trainer.py#L3674-L3714)、[4.48.1 batch 计数](https://github.com/huggingface/transformers/blob/v4.48.1/src/transformers/trainer.py#L5148-L5170)、[4.48.1 loss](https://github.com/huggingface/transformers/blob/v4.48.1/src/transformers/loss/loss_utils.py#L23-L46)。发行页 UTC `2025-01-20T16:36:05Z`，BJT 01-21，精确标签 diff 而非主干行为。

| 位置 | v4.48.0 | v4.48.1 |
| --- | --- | --- |
| `get_batch_samples` | 如果模型不接收 loss kwargs，直接返回 `None` 计数。 | 移除早退；在标签适用时累计本次更新各 micro-batch 的 `labels != -100`，启用 `average_tokens_across_devices` 才用 gather 求跨 rank 总计。 |
| `training_step` 调 `compute_loss` | 支持 kwargs 的分支漏传 `num_items_in_batch`，不支持的分支反而显式传参（通常是 `None`）。 | 统一把计数交给 `compute_loss`；模型转发和自定义 loss 的消费责任仍不同。 |
| 非 Apex fallback | 仅依据计数是否为 `None` 决定是否先除以配置的 accumulation steps。 | 仅在既无模型 loss kwargs 支持、又无自定义 compute loss 时除以 accumulation steps。该缩放操作位于 `accelerator.backward` 之前，不只是日志格式。 |

`fixed_cross_entropy` 有 count 则走 `sum/count`，无 count 则走 `mean`。`accepts_loss_kwargs` 属性或 forward 签名中存在 `**kwargs` 只参与 dispatch；并不证明 loss 函数消费计数。精确 v4.48.1 中 `ForCausalLMLoss` 分子用移位后的标签，而 Trainer 按原 `labels != -100` 计数；必须由实际 mask/shift 约束证实两个人口一致，不把此版本升级当任意训练目标的正确性证明。Fallback 按 micro 缩放也不能把不等有效 token 的均值变成全局 token mean。未验证多 rank、Apex、SageMaker 或 DeepSpeed 支路、最后不足累积步的更新。

[#35787](https://github.com/huggingface/transformers/issues/35787) 是用户报告（4.47.1 与 4.48.0，GA=16 时出现、GA=1 时未报告），不是控制实验；[#35651](https://github.com/huggingface/transformers/pull/35651) 用同一初始权重与数据比较大 batch 与小 batch 加累积的训练 loss，另人为关闭 `model_accepts_loss_kwargs` 演示分支。它没有覆盖所有 forward kwargs 实现、移位后的边界或全局优化器更新。本文未运行此 PR 的训练/回归代码。

### PRE：TRAIN-DISTRIBUTED-TRAINING（Ch36）

提案位置：[Ch36 最简单的扩展：Data Parallel](../../../../../books/part-04-training-system/36-distributed-training.md#最简单的扩展data-parallel)，放在「这需要 accumulation/transfer 完成证据…」段之后、现有「联合训练多个 track…」段之前；保留前文 2/6 token 的算例与后文多目标/空分母规则。Ch41 的实现对照继续引用本机制，不复制公式。[写作指南](../../../../../docs/WRITING_GUIDE.md) 要求先约束再机制，这里新增的是 dispatch 与真实 consumer 的区别，不重写全局梯度公式。

拟新增正文（逐字）：

> 分母已算出，不代表 loss 真用了它。以 [Transformers v4.48.0](https://github.com/huggingface/transformers/blob/v4.48.0/src/transformers/trainer.py#L3674-L3717) 为例，Trainer 在模型声明支持 loss kwargs 的分支反而漏传了本次累积窗口的有效项计数；[v4.48.1](https://github.com/huggingface/transformers/blob/v4.48.1/src/transformers/trainer.py#L3674-L3714) 恢复传递，并把 Trainer 的默认累积缩放限定在模型不接收该类参数且没有自定义 loss 的路径。检查要追到实际消费者：forward 接受 `**kwargs` 不等于 loss 读了计数，移位或 mask 后参与交叉熵求和的标签也必须和分母属于同一个人口。若用每个 micro 的均值再除累积次数，只有所需权重本来相等时才等价；已按正确全局分母归一的路径不再重复缩放。验收用同一训练人口、含不同有效长度的 micro-batch 对齐单步梯度和参数更新，同时声明是否跨 rank 汇总；只比较训练日志不足以核准升级。

状态：作者提交 PRE，待主协调者独立核准与共享写入选择。未写书、无写后复核。

## DeepSpeed 0.16.3 精确实现

[发行](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.3) UTC `2025-01-21T22:30:14Z`，BJT 01-22；[#6694 patch](https://github.com/deepspeedai/DeepSpeed/pull/6694.patch) 有前窗开发提交，以当窗安装版本为事件，不声称概念或 PR 当周首次公开。对照 [0.16.2 coordinator](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.2/deepspeed/runtime/zero/partitioned_param_coordinator.py#L306-L337)、[0.16.3 coordinator](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.3/deepspeed/runtime/zero/partitioned_param_coordinator.py#L310-L339)、[0.16.3 gather handle](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.3/deepspeed/runtime/zero/partition_parameters.py#L676-L732)、[0.16.3 offload 初始化](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.3/deepspeed/runtime/zero/parameter_offload.py#L147-L167)。

正的 module granularity threshold 启用 fast leaf 路径。原先分片参数进入 `AVAILABLE` 时在局部设置依赖和内存反馈事件；新路径在 leaf 快速取参时不做同样的逐参数反馈，gather handle 仍等待真实 collective，保留临时缓冲管理，并保留需要显式等待时的 compute→all-gather stream 依赖检查，按组选合适位置释放临时缓冲。release 分支同样受已有引用与 active-submodule 边界约束。代码证明同步和生命周期粒度改变，不证明不同加速器/stream、并发 autograd、多 rank 测试穷尽；没有匹配吞吐/峰值实验，不定量宣布减少多少 bubble 或不增峰值。ZeRO-2 `param_idx` 图捕获修复 [#6803 diff](https://github.com/deepspeedai/DeepSpeed/pull/6803.patch) 是同版局部索引替代，不混进 ZeRO-3 性能主张；不额外评分。

### PRE：TRAIN-DEEPSPEED（Ch41）

位置：[Ch41 Stage 3 Parameter Lifecycle](../../../../../books/part-04-training-system/41-deepspeed.md#stage-3-parameter-lifecycle)，在 v0.18.6 多线程同 leaf 首个取参者的段落前；前文的逻辑形状/collective 形状不变，后文仍专门解释多消费者状态竞争。新增是同一次 gather 内的 wait、存储和工作集粒度，不是重复 leaf 单飞。

> 当一个 leaf 下的小参数成组取用时，也可以把一部分缓冲生命周期检查移到组边界。[DeepSpeed v0.16.3 的受限快路径](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.3/deepspeed/runtime/zero/partitioned_param_coordinator.py#L310-L339) 在启用 module granularity threshold 的 leaf 上，减少逐参数依赖记录和内存反馈事件；它仍要等待 all-gather，并按后端规则建立消费流的依赖。用于拼装参数的临时分片不能因省掉局部事件就提前释放；组内工作集也不会为降低内存压力再按原细粒度拆开。是否采用，要同时测设备等待、瞬态峰值和取参/release 正确性；无足够显存、后端依赖未核清或收益不成立时保留原细粒度路径。这与下一段避免多个消费者重复发起同一次 gather 是两个问题。

状态：作者提交 PRE，未获共享文件写入许可，无 SAVE 或写后复核。

## Triton 3.2.0：发布标签之外的标准审阅

[官方版本表](https://github.com/triton-lang/triton/blob/main/RELEASE.md) 列 2025-01-22；[PyPI 项目](https://pypi.org/project/triton/3.2.0/) 的首个文件 UTC `2025-01-22T19:12:21.872012Z`，BJT 01-23。旧稿和首批准入排除的只是 promotion 说明。定点比较 [v3.1.0 `range`](https://github.com/triton-lang/triton/blob/v3.1.0/python/triton/language/core.py#L2473)、[v3.2.0 `range`](https://github.com/triton-lang/triton/blob/v3.2.0/python/triton/language/core.py#L2542-L2582)、[code generator](https://github.com/triton-lang/triton/blob/v3.2.0/python/triton/compiler/code_generator.py#L982-L995)、[TTIR LoopUnroll pass](https://github.com/triton-lang/triton/blob/v3.2.0/lib/Dialect/Triton/Transforms/LoopUnroll.cpp)、[作者 IR 测试](https://github.com/triton-lang/triton/blob/v3.2.0/python/test/unit/language/test_core.py#L5879-L5894)。

`loop_unroll_factor` 让普通 `tl.range` 的循环带显式 factor 到 TTIR `scf.for`，pass 消费 `tt.loop_unroll_factor`；这是有余数循环可能性的局部展开选择，不是 `static_range` 源级重复，也不保证任何 loop 都按请求完成变换。v3.2.0 的 NVIDIA/AMD `make_ttir` 都插入该 pass；测试按 factor 检查原子操作在 IR 中的出现次数，不证明 spill、occupancy、compile time 与端到端收益。旧版仍可保守不展开或使用符合其语义的静态展开。保留为版本级反馈接口，不另建知识节点。

## 论文 PRE：窄采用，不写入其他章节

### PRE：MULTIMODAL-WORLD-MODELS（Ch25）

位置：[Persistent world state](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#persistent-world-state)，在「这里的观测校正须由真实新 observation 提供证据…」段之后、`State ownership` 前。保留 Ch23 的坐标/几何身份说明，Ch25 只拥有在线场景更新与查询之分，不把重建误写为动力学。依据 [CUT3R v1 §3.1–3.2、Fig.3、§4/Table 5、Limitations](https://arxiv.org/html/2501.12387v1)。

> 在静态场景的在线感知里，这个分权已经有具体例子：[CUT3R](https://arxiv.org/html/2501.12387v1#S3) 用真实新图的编码更新一组持续场景 token，同时从状态读出该视角的点图；虚拟相机只有查询输入，不写回成新的真实观测。固定尺寸的内部状态让更新不必每次把此前所有图像一起送进模型，但不补回忘掉的细节，也不使外部积累的点图变成常量容量。作者在 7-Scenes、NRGBD 中用已看完全部图像的冻结状态回看，读出改善只能说明后到观测有用，不等于首遍在线准确率。无全局配准时长序列仍会漂移，远离真实观测的虚拟视图也可能变糊；需要稳定几何时保留可信历史重读和全局对齐，不能把虚拟读出写作环境事实或动作可达性证据。

### PRE：MULTIMODAL-GENERATIVE-PARADIGMS（Ch24）

位置：[Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 开头「训练样本已经包含整条序列，所以 teacher forcing …」段后；紧随其后的基本 AR 公式或 block 讨论保持不变。基础前缀可用性之后，才引出帧级历史与帧内预测的两种可见性，不重复后文 KV 压缩。依据 [精确 v1 PDF §§3–5、Fig.4–5](https://arxiv.org/pdf/2501.12389v1)。

> 生成单位从一个 token 换成一帧时，遮挡也不必同时施加在待生成帧和过去帧。[Taming Teacher Forcing](https://arxiv.org/pdf/2501.12389v1) 在帧内仍用 masked prediction 迭代补齐，但训练时对跨帧条件保留完整过去观测，因为部署能回读已经完成的帧。完整不等于正确：部署历史是模型自己的输出，训练中的动态间隔和历史加噪只缓解误差积累。在 UCF-101 的受限首帧条件比较中，完整历史使序列 FVD 改善，却没有同步改善逐帧 FID。验收要分别检查帧内画质、时序一致性、迭代预算与缓存开销；资源紧或同一任务更依赖单帧细节时，原遮挡或更小生成单位仍要作为对照。

### PRE：MODEL-MOE（Ch21）

位置：[从中心 Top-K 到 Expert 自激活，控制面并未消失](../../../../../books/part-02-model/21-moe.md#从中心-top-k-到-expert-自激活控制面并未消失) 最后、`选择支持集与输出贡献权重分别控制` 前。已有 2026 分支改为 per-expert threshold 并引入动态 fanout；这里明确存在**保留中心 Top-K** 的另一条分支。保留上面的专家局部 gate、cutoff 旧论点及后面的支持集/贡献权重论证。依据 [AoE v1 §2/Alg.1、§3/Table 5](https://arxiv.org/html/2501.13074v1)。

> 把评分交给专家，不一定要放弃固定 Top-K。[Autonomy-of-Experts](https://arxiv.org/html/2501.13074v1#S2) 让所有专家先算一段低维内部投影，按投影范数集中选 k 个，再让选中的专家复用中间结果并完成计算。这里移动的是稀疏开始的位置：后段只算 k 个，投影和临时激活却来自所有专家；若前段权重分散在不同设备，仍须为得到候选分数付出实际通信/驻留代价。作者的有限训练对照最高约达传统 MoE 的 97% 吞吐但占用更多内存，顺序执行的测量不能代真实 EP。若薄投影不能摊销、激活缓存超预算或范数未校准，原独立 Router 先选后算仍合理；如果要改变的是每 token 的工作量，再比较上面的阈值分支。

三项均为作者提交的逐字 PRE。主协调者独立核准、安排共享写入和写后检查前，不计已整合。

## SGLang 0.4.1.post7 精确包对照

[post6 PyPI 元数据](https://pypi.org/pypi/sglang/0.4.1.post6/json) 首传 `2025-01-15T08:24:10.907075Z`，sdist SHA-256 `dfb600905bfcbbeaef47cdd4fda25f8d7dfe6ddf0cce99214d4552f7a2a00c43`；[post7 元数据](https://pypi.org/pypi/sglang/0.4.1.post7/json) 首传 `2025-01-20T13:51:19.806600Z`，sdist SHA-256 `61f3634fe06fcfc928a7077ba41c4a96641b958309dccf22b91e398b906c768f`。实际读取两个精确压缩包，SHA-256 与各自索引相等，不运行包内代码。GitHub `releases/tag/v0.4.1.post7` 与两 post 直比路由未提供可用官方变更正文；包差分针对运行机制，不把当前 README 的 day-one 说明视作那个版本实现。

读取解包路径 `sglang/srt/sampling/sampling_batch_info.py` 的 batch 状态、`filter_batch` / `_filter_batch_custom_logit_processor`（post7 249 起）和 `merge_custom_logit_processor`（296 起）：多请求共批，策略按行归属；保留行用同一索引筛策略和个别请求参数，合并时每侧按原行顺序拼接，不适用的一侧按长度补空，并检查合并长度。这个检查不能证明批 row 与 request ID 总是正确配对，也不隔离不可信代码。比较 `session_controller.py`：post6 已有 request tree、replace/append/abort，post7 只是传递新增请求策略字段，不能用本次 post 包升级作会话机制首发。`scheduler.py` 的 `GenerationBatchResult` / `EmbeddingBatchResult`（post7 110/117）是代替 tuple 的类型化结果，代码改型本身不支持较快调度。旧固定采样或按策略拆批仍是较小耦合的替代；未测试真实混批、权限、负载和吞吐。仅做人机接口/状态正确性比较，不给不可信插件调用或攻击示例。

## 日榜和重要修订定点恢复

- [01-24 全学科官方快照](https://web.archive.org/web/20250124104559id_/https://arxiv.org/list/cs/new) 从 Wayback availability API 查得同日最近原始快照 `20250124104559`。HTML 行 134 是日期，152 为 New 起点（355/355），9952 为 Cross（51/51），11419 为 Replacement（276/276）。仅对旧稿具名 ID 精确匹配：`2501.13124` 319、`2501.13200` 776、`2501.13826` 8725、`2501.13926` 9867、`2501.13928` 9922，均落 New。用它确认作者 v1，当日 `cs.AI` Cross 不反向当首发依据。只核该最小集合，不纳入整页条目为待办。
- [Video Depth Anything v1](https://arxiv.org/html/2501.12375v1) / [v2](https://arxiv.org/html/2501.12375v2)：两页核题名/确切版本；定点 diff Fig.3 `Key-frame referencing`、`Depth clip stitching`、`OI+KR`、500 帧/7,320 帧及相邻实验段，相关匹配行一致。v2 日期不作为新候选，也不宣称所有字节、图画或整篇一致。此次已恢复原 v1 HTML，不继承旧档 HTML 错配结论。
- 已验收排除复用：[FilmAgent](../../../01/_sources/daily-20250124/DISCOVERY.md) 的虚拟影片任务、模型和人评对照混杂，不隔离通用编排增量；[Imagine-E](../../../01/_sources/daily-20250125/DISCOVERY.md) 的题域分类/厂商分数未隔离新的评价失效条件，不重新装入当周候选。Google Chain of Agents 说明与已公开 2024 论文去重。
- [SRMT v1](https://arxiv.org/html/2501.13200v1) New 日期已证，但研究的是需要共同广播隐状态的传统 MARL / 网格路径规划，未建立与 LLM Agent 的执行、状态或监督接口，范围排除，不使用独立 toy 结果暗示大模型协作收益。[GPS as a Control Signal](https://arxiv.org/abs/2501.12390) 以特定地理条件生成图像，未给出一般空间因果或跨模型控制契约；[Blueprint](https://arxiv.org/abs/2501.11223v1) 以已有搜索/训练机制组织与 x1 试验为主，不把综合工程观点当新原始机制。
- [TokenVerse](https://arxiv.org/abs/2501.12224v1)、[One-Prompt-One-Story](https://arxiv.org/abs/2501.13554v1)、[EchoVideo](https://arxiv.org/abs/2501.13452v1) 已读 v1 题摘：分别是特定生成器调制空间提取词向量、多幅同一身份的跨图 prompt 处理、融合形貌和语义控制复制伪影。在核到的约束内属于个性化视效替代，证据均未改变项目的生成 factorization、可见条件或通用状态合同，保留为不入选代表。PAINT 的特定视觉 token/head 强化为已知可见性与权重调节的局部方法，单域支持不确立通用幻觉因果或上线门。MatAnyone 的现有 arXiv 时间界落 BJT 01-27；不追低价值窄任务的其他假想早稿。药物发现条目按项目范围排除，不复述内容。
- [KServe #4207](https://github.com/kserve/kserve/issues/4207) 01-24 是停用语义请求；[对应实现之一 #4455 patch](https://github.com/kserve/kserve/pull/4455.patch) 的可见变更从 05-08 开始，不回填当周。0.15.0-rc0 亦在窗外。`SRC-NCCL` 的 2.25.1 wheel 日签为 01-24，其版本说明只给硬件支持与 instrumentation；没有可归因的 collective、可靠性或生产性能差额，不因为标签后到而扩窗。

## 周源邻接证据补充

- Megatron Core 0.9.0 原包首上传 `2024-10-24T10:42:06.446612Z`、0.10.0 `2025-02-17T17:26:09.197325Z`、0.11.0 `2025-03-14T21:15:28.878496Z`，GitHub 早标签的 05-07 时间不是这些包首公开。verl 0.1 原包 `2024-12-11T16:10:40.665995Z`；0.2 首传 `2025-02-15T16:13:05.936245Z`，未恢复期间正式仓发布清单。使用 PyPI 逐版本 `/pypi/<project>/<version>/json` 的 `urls[].upload_time_iso_8601` 最早值。
- 补取压缩后的全版本列表：SGLang post5/6、post7、0.4.2/0.4.2.post1 分别包时间落 01-11、01-15、01-20、01-27、01-31 UTC；Transformers 4.48.0/1/2 相应 BJT 01-10、01-21、01-31。Ray 2.40.0 BJT 2024-12-04、2.41.0 BJT 01-23、2.42.0 BJT 02-04；其 v2.41.0 GitHub release 精确 UTC `2025-01-23T10:02:16Z`。PyTorch 2.6 wheel `2025-01-29T16:17:26.260989Z`，仍是 BJT 01-30。
- `SRC-RAY` [#49517 patch](https://github.com/ray-project/ray/pull/49517.patch) 定点范围：preferred node fallback 新加 `NodeAvailable`，后续同时要求实际节点资源种类可行；回归测试使 local 非 idle 且 draining，避免误选。区分本次 2.41.0 发布与 patch 的早期提交。#49118 在编译图多返回时补依赖边，测试只约束该发布的计算流，不推生产调度 SLA。
