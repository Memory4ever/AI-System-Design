# Daily Research — 2025-08-09

**规范：** V3
**窗口：** 2025-08-08 ～ 2025-08-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T11:52:00+08:00

## 1. 结论

本窗有两条值得区分的系统边界。第一，量化的目标层重构误差与跨层预算选择是不同问题：OPTQ/Qronos 给定校准矩阵上的局部界，InfoQ 用图像模型的下游观测重新分配位宽，二者都不能直接承诺 LLM 端到端质量。第二，推理与执行可以重叠，但不能拿首动作指标代替安全提交，也不能拿同步采样曲线替异步策略陈旧性背书。

本窗共 26 个唯一家族，23 个 arXiv 事件和 3 个具名机构事件。广榜条目总数与同一材料的跨源命中都不额外计数。Books 七项已整合并独立读回实际书稿，九项已有覆盖，十项仅报告；尾批五项、分层排除、限定来源和实际书稿均经日级独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [历史 Research 索引](https://web.archive.org/web/20250808212256id_/https://openai.com/research/index/)及[原卡 PDF 目标窗快照](https://web.archive.org/web/20250808081747id_/https://cdn.openai.com/pdf/8124a3ce-ab78-4f06-96eb-49ea29ffb52f/gpt5-system-card-aug7.pdf)均实取；核直播、产品/开发者文、[Changelog](https://developers.openai.com/api/docs/changelog)、[Cookbook #2013](https://github.com/openai/openai-cookbook/pull/2013)的不同身份 | 已检查 | 原卡 08-08 BJT 已可见；产品文与 API 独立首发边界仍无精确绑定，不用 PDF、指南或直播互借时钟。 |
| SRC-ANTHROPIC | [08-08 Research 存档](https://web.archive.org/web/20250808204939id_/https://www.anthropic.com/research)只恢复 Persona Vectors 等 featured；[同窗 News 原件](https://web.archive.org/web/20250808163536id_/https://www.anthropic.com/news)普通公告从 08-06 往回，竞争评价原页为 08-09 | 受阻 | 已检查 News 可见段；Research 动态目标窗原始列表仍缺，sitemap lastmod 不代发表。 |
| SRC-GOOGLE-AI | [Google Research 月档](https://research.google/blog/2025/08/)跨 08-07→08-12；07 日标签文已入 [08-08](../08/README.md)。[DeepMind News](https://web.archive.org/web/20250808181232id_/https://deepmind.google/discover/blog/)首段 08-07 Perch（领域应用）→08-05 Genie 3；[Publications](https://web.archive.org/web/20250808222203id_/https://deepmind.google/research/publications/)首屏最新 08-01，往下更早 | 已检查 | 限目标窗的官方博客与 Publications 首段，无新增选入，不给目录外发布作否定。 |
| SRC-META-AI | [08-11 Blog 快照](https://web.archive.org/web/20250811055509id_/https://ai.meta.com/blog/)及 [08-13 FAIR Research 快照](https://web.archive.org/web/20250813193648id_/https://ai.meta.com/research/)实取；Biofy 为领域排除，Seamless Interaction 另有 6 月正文；Meta 作者来稿 04711 回 arXiv 去重 | 受阻 | FAIR Publications 最近档偏后，仍无目标窗研究流；不以作者机构替代官方目录。 |
| SRC-QWEN | [Qwen3 官方 News](https://github.com/QwenLM/Qwen3#news)和四张当日固定版本卡；1M 是扩展部署路径而非原生窗口变化 | 已检查 | 具名兼容更新已独立准入；不投回 08-06 的 4B，不作运行验证。 |
| SRC-DEEPSEEK | [官方主页](https://www.deepseek.com/)与 [API 发布目录](https://api-docs.deepseek.com/news/news250821)均恢复 R1-0528→V3.1（08-21）的相关具名发布边界 | 已检查 | 只限所核官方发布面，不推断目录外论文。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)从 08-01 到 08-22；Kimi-K2 仓库近邻提交无本窗命中 | 已检查 | 限官方博客及 K2 技术主题，不推断其它渠道。 |
| SRC-TENCENT-HUNYUAN | 用户明确全渠道停查，未访问或替代 | 受阻 | 授权限制；不作为零命中或已覆盖。 |
| SRC-ZAI | 官方 Research 历史切片未恢复；[GLM-4.5](https://github.com/zai-org/GLM-4.5)近邻仅窗后维护，[GLM-V 官方说明](https://github.com/zai-org/GLM-V)把 4.5V 定在 08-11 | 受阻 | 技术博客/开发者页不覆盖本窗；无具名在窗差额，不代 Research 原始论文目录。 |
| SRC-BYTEDANCE-SEED | [站方论文/博客流](../_sources/daily-20250809/SOURCE.md#日频机构实际边界)分别跨 08-04→08-13、08-01→08-14；原组织定点核 5 个建仓线索及可见 default 历史 | 已检查 | 两流无本窗条目；两条本日建仓记录不能给公开正文/代码定日，只对具名材料按实际公开原件重开。 |
| SRC-BAIDU-ERNIE | [08-12 技术博客档](https://web.archive.org/web/20250812044456id_/https://ernie.baidu.com/blog/zh/)和 [#1098](https://github.com/PaddlePaddle/ERNIE/pull/1098)；具名 develop 合入已独立准入；英文论文子入口旧档仅 ERNIE 4.5 Report | 受阻 | 中文论文近期历史切片缺，不能由仓库补齐；不把合入称作稳定模型或服务发布。 |
| SRC-XIAOMI-MIMO | [MiMo-VL 2508 官方公告](https://github.com/XiaomiMiMo/MiMo-VL/commit/c7963363006766f941115a457d9bdee807918e0d)及两张同日卡；公告独立准入，早期上传不作开放证明 | 已检查 | 仅确认公告及文本控制约定，不签各权重最早公开日。 |
| SRC-MINIMAX | [中文 News 近窗存档](https://web.archive.org/web/20250809102736id_/https://www.minimaxi.com/news)实见 M1 等；[Speech 2.5](https://www.minimax.io/news/minimax-speech-25)中英展示 08-07，既有日报已作贡献排除 | 受阻 | 新闻不是英文/中文技术博客及 Agent Tech；近窗技术流未恢复。 |
| SRC-ARXIV | [CS 08-08 官方公告](https://web.archive.org/web/20250808130441id_/https://arxiv.org/list/cs/new)恢复 New 464/Cross 53/Replacement 323；[stat.ML](https://web.archive.org/web/20250808153638id_/https://arxiv.org/list/stat.ML/new)恢复 5/9/13。以实际页头确认 [IR /new](https://web.archive.org/web/20250809210327id_/https://arxiv.org/list/cs.IR/new) 为 08-08（15/5/13）；MA、DC、RO 从 [原类 /recent 的当日段](../_sources/daily-20250809/REVIEW_HUME.md#原类切片与可执行入口)恢复 10、11、33 条，均与总 CS 去重 | 已检查 | 按主线、具名纠错、撤回信号和尾批作有界筛选，不宣称目录逐篇审核，不使用 Catchup。 |
| 表外：[Microsoft Azure AI Foundry](https://azure.microsoft.com/en-us/blog/gpt-5-in-azure-ai-foundry-the-future-of-ai-apps-and-agents-starts-here/) | 官方结构化时间把渠道公告独立限定到 08-08 BJT；与五月 Model Router 原件比对 | 已检查 | 支持 Foundry 渠道供给，不支持 OpenAI API 日期或新路由算法。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Provable Post-Training Quantization: Theoretical Analysis of OPTQ and Qronos](https://arxiv.org/html/2508.04853v1) | 2025-08-08 | 将校准矩阵几何、正阻尼和逐步量化误差连接起来，约束排序与正则的解释；2+1+3=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [校准矩阵、列序与阻尼](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)，独立写后通过 |
| [Align, Don’t Divide: Revisiting the LoRA Architecture in Multi-Task Learning](https://arxiv.org/html/2508.05078v1) | 2025-08-08 | 把等可训预算的单适配器与多头放到同一对照，再测试训练期表征对齐；2+1+2=5 | 深入完成 | 整合：`TRAIN-LORA` [共享方向与等参数单适配器](../../../../books/part-04-training-system/30-lora.md#共享哪些方向哪些系数保持独立)，独立写后通过 |
| [GhostShell: Streaming LLM Function Calls for Concurrent Embodied Programming](https://arxiv.org/html/2508.05298v1) | 2025-08-08 | 对照流式调用与等待完整输出的首动作时延，区分解析进度与执行边界；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [候选调用与正式提交](../../../../books/part-07-agent/78-tool-calling.md#异步交互可以隐藏等待但-speculative-effect-必须延迟提交) |
| [Echo: Decoupling Inference and Training for Large-Scale RL Alignment on Heterogeneous Swarms](https://arxiv.org/html/2508.05387v1) | 2025-08-08 | 把 rollout 与训练拆池并明确同步/回放版本语义，同步拆池有实验对照；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [拆池和轨迹准入](../../../../books/part-04-training-system/33-grpo.md#rollout-变成服务environment资源与-policy-freshness) |
| [PRvL：生成式文本脱敏评价](https://arxiv.org/html/2508.05545v1) | 2025-08-08 | 将敏感内容残留、错标/过删、结构保真及成本拆开评价；2+1+2=5 | 深入完成 | 整合：`PLATFORM-SECURITY` [最小披露与脱敏分母](../../../../books/part-06-ai-infrastructure/72-security.md#最小披露从敏感字段到实际接收者的可见视图)，独立写后通过 |
| [InfoQ: Mixed-Precision Quantization via Global Information Flow](https://arxiv.org/html/2508.04753v1) | 2025-08-08 | 将对下游表征的非局部扰动作为逐层代理，分配全网位宽预算；2+1+2=5 | 标准完成 | 仅报告：图像模型的代理效果未建立 LLM 等预算反侧或执行证据。 |
| [Qwen3 2507 四卡 1M 部署更新](https://github.com/QwenLM/Qwen3#news) | 2025-08-08 | 把显式长上下文扩展路径带到四个既有 MoE 变体，更新可用部署组合；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [位置有效性与系统容量分开](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性) |
| [MiMo-VL 2508 发布说明](https://github.com/XiaomiMiMo/MiMo-VL/commit/c7963363006766f941115a457d9bdee807918e0d) | 2025-08-08 | 将 multimodal query 的显式文本模式选择作为公开输入约定；2+1+2=5 | 标准完成 | 仅报告：是该版本的输入后缀，未形成服务参数或执行预算合同。 |
| [ERNIE #1098 checkpoint 转换变更](https://github.com/PaddlePaddle/ERNIE/pull/1098) | 2025-08-08 | 增加并行拓扑守卫，并改变预训练权重转换的 shard/结构名与 metadata 消费；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-CHECKPOINT` [逻辑张量与物理分片](../../../../books/part-04-training-system/35-checkpoint.md#resharding-为什么比-load-更难) |
| [Scaling Generative Recommendations with Context Parallelism on Hierarchical Sequential Transducers](https://arxiv.org/html/2508.04711v1) | 2025-08-08 | 用序列偏移驱动 ragged CP 的交换与恢复，区分扩长容量和吞吐基线；2+2+2=6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [offset、分片身份与交换](../../../../books/part-04-training-system/36-distributed-training.md#从等-token-packing-到有界-attention-workload-pool)，独立写后通过 |
| [Agnostics: Learning to Code in Any Programming Language via Reinforcement with a Universal Learning Environment](https://arxiv.org/html/2508.04865v1) | 2025-08-08 | 以共享可观察 I/O 替代逐语言 verifier 实现，保留语言特定入口和测试覆盖边界；2+1+2=5 | 标准完成 | 仅报告：任务改写的语义覆盖与等成本替代未确立 |
| [RCR-Router: Efficient Role-Aware Context Routing for Multi-Agent LLM Systems with Structured Memory](https://arxiv.org/html/2508.04903v1) | 2025-08-08 | 在每个角色的 token 上限内按任务阶段选择共享历史，反馈再进入选择；2+2+2=6 | 标准完成 | 仅报告：有限 QA 的选择信号未建立真实协作或访问权限边界 |
| [Tesserae: Scalable Placement Policies for Deep Learning Workloads](https://arxiv.org/html/2508.04953v1) | 2025-08-08 | 在既定队列优先级之后分开做跨轮迁移与共置匹配；2+2+2=6 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [等价重标与实际迁移](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#从合法放置到预测与重排)，独立写后通过 |
| [CRAM: Large-scale Video Continual Learning with Bootstrapped Compression](https://arxiv.org/html/2508.05001v1) | 2025-08-08 | 以旧解码器读旧码、以新编码器刷新整个可回放缓冲，换取有限版本驻留；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [连续状态的离散存储与换版](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#连续状态也能有离散的记录或存储接口)，独立写后通过 |
| [AgenticData: An Agentic Data Analytics System for Heterogeneous Data](https://arxiv.org/html/2508.05002v1) | 2025-08-08 | 将关系/语义算子逻辑计划与按质量代理分配模型的物理方案分开；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [逻辑计划与物理执行](../../../../books/part-07-agent/81-workflow.md#logical-plan-与-physical-schedule-必须分别验收) |
| [Pruning Large Language Models by Identifying and Preserving Functional Networks](https://arxiv.org/html/2508.05239v1) | 2025-08-08 | 用逐层激活分解和跨校准子样本 mask 合并替代逐神经元独立评分；2+1+2=5 | 标准完成 | 仅报告：统计独立分量不是因果功能，质量/预算未支持长期替换 |
| [MoBE: Mixture-of-Basis-Experts for Compressing MoE-based LLMs](https://arxiv.org/html/2508.05257v1) | 2025-08-08 | 门/上投影分别在同类专家之间共享各自的基底，保留私有因子，暴露总权重与激活参数可能反向的代价；2+2+2=6 | 深入完成 | 整合：`MODEL-MOE` [常驻权重与活跃参数分账](../../../../books/part-02-model/21-moe.md#total-parameters-与-active-parameters)，独立写后通过 |
| [GF-VLA: Information-Theoretic Graph Fusion for Policy Reasoning](https://arxiv.org/html/2508.05342v1) | 2025-08-08 | 用时序场景图连接视频观察与分层策略，同时单独验表征、计划和执行；2+1+2=5 | 标准完成 | 仅报告：结构化任务未隔离场景图的增益或验证物理安全 |
| [Simulating LLM training workloads for heterogeneous compute and network infrastructure](https://arxiv.org/html/2508.05370v1) | 2025-08-08 | 模拟器显式分开设备组、并行轴映射和异构计算/链路参数；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [仿真与真实规模误差](../../../../books/part-04-training-system/36-distributed-training.md#小规模仿真只能验证-control-path不能替代真实规模证据) |
| [RankArena: A Unified Platform for Evaluating Retrieval, Reranking and RAG with Human and LLM Feedback](https://arxiv.org/html/2508.05512v1) | 2025-08-08 | 同一查询可分别收配对偏好、列表标注和 RAG 答案证据，再独立看人机偏离；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [局部比较与全局区间](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-ranking-要同时校准局部比较与全局区间) |
| [MV-Debate: Multi-view Agent Debate with Dynamic Reflection Gating for Multimodal Harmful Content Detection in Social Media](https://arxiv.org/html/2508.05557v1) | 2025-08-08 | 区分挑选要重写的候选与依据复评增量决定采纳，记录防护评测的消融反侧；2+1+2=5 | 标准完成 | 仅报告：重写后的分差不控制重写费用，也不是安全放行依据 |
| [Tool Graph Retriever](https://arxiv.org/html/2508.05152v1) | 2025-08-08 | 将依赖图用于工具表示更新，并用必需工具全集召回补查单工具排序；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [依赖感知的工具发现与执行契约](../../../../books/part-07-agent/78-tool-calling.md#工具检索需要表达集合依赖而不只是独立相关性)；局部数据对照留日报 |
| [CogniWeb](https://arxiv.org/html/2508.05081v1) | 2025-08-08 | 低成本策略先行、状态不确定时升级到较贵分支，比较同一基准的成功与 token；2+1+2=5 | 标准完成 | 仅报告：有限网页基准与组合成本，不据此部署自治工作流 |
| [DASG](https://arxiv.org/html/2508.05061v1) | 2025-08-08 | 将澄清视为物理执行计划的有代价选项，用具体候选结果和访问路径选择问题；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [交互预算与澄清成本](../../../../books/part-07-agent/81-workflow.md#clarification-与-workflow-level-speculation-都是有损-admission)，局部 DBMS 原型留报告 |
| [MICoBot](https://arxiv.org/html/2508.05535v1) | 2025-08-08 | 将人可提出或拒绝接手纳入任务分配，区分成功率和人力投入；2+1+2=5 | 标准完成 | 仅报告：局部、不同实际协作投入的比较，不采物理安全或操作细节 |
| [PaperEval](https://arxiv.org/html/2508.05129v1) | 2025-08-08 | 评估论文时引入同时代参考，区分头部排序、全局排序和不同标签代理；2+2+2=6 | 标准完成 | 仅报告：相关文献的检索消融不替代技术审稿、独立事实或候选采纳 |

## 4. 证据与知识整合

arXiv 按 [08-08 CS New 原公告及当期日程](../_sources/daily-20250809/SOURCE.md#arxiv-原公告与主题发现)定日，不用提交时间或 PDF 日期；只取 v1。机构分别按更新公告或实际合入定日，不把开户、首次上传、PR 创建混成公开事件。原件与反证见[作者证据记录](../_sources/daily-20250809/EVIDENCE.md)。

### [Provable Post-Training Quantization: Theoretical Analysis of OPTQ and Qronos](https://arxiv.org/html/2508.04853v1)

v1 §§3–5：确定性正阻尼的结果绑定校准矩阵、单层输出通道及均匀无限网格。排序说明使用列一般位置，随机舍入的逐坐标概率界是另一设定，不能充当生产定点格式的保证。Qronos 将全精度目标与量化前缀输入分开并投影初始不匹配项；这不是逐例优于 OPTQ、通用阻尼值或整网质量证明。

窄建议：`INFER-TENSORRT-LLM` [校准人口与重构目标](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)。现有 GPTQ/Babai 段固定列序，后接概率外推条件。在二者之间补固定校准矩阵上的选择边界：列在一般位置时才用尾部几何解释范数降序启发式；阻尼远大于样本曲率时补偿趋近独立舍入。只采 Remark 4/Corollary 5/Remark 6 的定性命题，不写系数、生产位宽或现有概率结论，独立写后已过。

### [Align, Don’t Divide: Revisiting the LoRA Architecture in Multi-Task Learning](https://arxiv.org/html/2508.05078v1)

v1 §4.1 表 2/3、§5.2 和 Appendix F：等可训参数不等于等名义 rank。Flanv2 十类任务→BBH 的比较中，Qwen2.5-7B 单适配器达到 49.51，与同参数预算 R-LoRA 相同，低于较小预算 M-LoRA 的 49.74。训练期显式对齐不增加推理路由组件，但对齐实验的 dropout 与其他变体不同，任务设置也不能跨表合并。

窄建议：`TRAIN-LORA` [共享方向与独立系数](../../../../books/part-04-training-system/30-lora.md#共享哪些方向哪些系数保持独立)的「在比较路由器之前」段已要求等参数比较共享 A/B；在该段后一并接入先用单 adapter 调 rank 匹配多头参数的消融，排除只是给了更多容量的解释。保留任务分项反侧、原独立 adapter 和 dropout 混杂；对齐损失不作独立因果或新推理架构。独立写后已过。

### [GhostShell: Streaming LLM Function Calls for Concurrent Embodied Programming](https://arxiv.org/html/2508.05298v1)

v1 [§4.2.3 / 表 3](https://arxiv.org/html/2508.05298v1#S4.SS2.SSS3)虽把时延列标作 completion time，随文实际定义为模型响应至首动作启动。原表按 GhostShell / Claude 原生函数调用列出：顺序 80 / 5,290 ms、并行 90 / 3,570 ms（两方均完成）；条件终止 320 ms / 未给时间（原生失败），事件终止两侧均无时间（仅 GhostShell 完成）。正文将约 40×、66×分别归给顺序、并行，与原表行对应的顺序相反；不调换叙述、不重算倍数，也不采用任何倍率。对照同时改变输出 schema 与解析启动时点，未匹配权限、安全门或恢复成本。报告号及 v1/v2 收稿戳不是提前发布证明，日期仍按原公告。不取控制或危险示例。

`AGENT-TOOL-CALLING` [现有正文](../../../../books/part-07-agent/78-tool-calling.md#异步交互可以隐藏等待但-speculative-effect-必须延迟提交)已分开 provisional call、可取消暂存和由 runtime 授权的提交，并要求不可逆/高风险路径等待 authoritative input。v1 首动作测量没有权限/回滚对照，不改变这条主线；不另添 Ch26 控制段。

### [Echo: Decoupling Inference and Training for Large-Scale RL Alignment on Heterogeneous Swarms](https://arxiv.org/html/2508.05387v1)

v1 §§2.2、3，图 2：比较同配方 GRPO 在不同硬件拓扑上按训练步的曲线，Echo 实验仅跑逐步参数刷新的 Sequential；没有配对同轨迹，也没有隔离净吞吐或成本增益。带版本 replay 的阈值是触发同步的机制，不是消费每个样本时的硬 lag 保证。

`TRAIN-GRPO` [现有 rollout 服务段](../../../../books/part-04-training-system/33-grpo.md#rollout-变成服务environment资源与-policy-freshness)已把独立资源扩缩与环境、版本、轨迹准入分开；[Replay 段](../../../../books/part-04-training-system/33-grpo.md#replay-是成本与分布的共同选择不是越新越好)也已拆开消费年龄、buffer horizon、reuse 与资源比。v1 只给同步拆池实例，不足以改写异步成立条件。

### [PRvL：生成式文本脱敏评价](https://arxiv.org/html/2508.05545v1)

v1 §§IV–VI：残留标注敏感 token 除以输出总 token 可能掩盖过删，须同时看 span precision/recall、错标与结构，过遮盖的 NER 是该现象的对照。数据主要为合成/带标注样本，150 token 生成时延和训练 GPU 时间不等于端到端成本；不导出实际隐私放行保证。

窄建议：`PLATFORM-SECURITY` [最小披露](../../../../books/part-06-ai-infrastructure/72-security.md#最小披露从敏感字段到实际接收者的可见视图)已要求误漏与过度删除分开验收。在现有固定 taxonomy 段后补生成式脱敏的分母反例：输出总 token 不等应处理的 gold span；低残留分可伴随过删、结构损失。只补防护评价分账，不移植架构排名或样本，独立写后已过。

### [InfoQ: Mixed-Precision Quantization via Global Information Flow](https://arxiv.org/html/2508.04753v1)

v1 §§3–5、附录 A/B：从全 8-bit 参照逐层、逐位宽扰动，以选定下游层的随机投影互信息估计变化；整数规划把代理加总并受 size/BitOps 限制。直接 PTQ 对照是 ImageNet/ResNet，后续 QAT 另列。最接近的 `INFER-TENSORRT-LLM` [精度分配段](../../../../books/part-05-inference-system/49-tensorrt-llm.md#quantization-bit-budget-应按矩阵方向敏感度分配)已区分局部扰动表、误差传播与完整模型验收。尚未建立标签/observer 在 LLM 等预算下优于原局部敏感度的证据，或多层同时量化的耦合反侧；保留 CNN 方法分支，仅报告。

### [Qwen3 2507 四卡 1M 部署更新](https://github.com/QwenLM/Qwen3#news)

作者实取[四卡固定原件](../_sources/daily-20250809/SOURCE.md#机构定点gpt-5-与-qwen)，包括独立复核端 raw 未读通的 [235B Thinking](https://huggingface.co/Qwen/Qwen3-235B-A22B-Thinking-2507/raw/ddee1c5fb2c5406e8315f8a6d47214c74349e15b/README.md)及其 `config_1m.json`。四卡原生 262,144，须采用固定扩展配置和对应 vLLM/SGLang DCA 路径；约 1M 是引擎接入上限，不是原生训练设定或新权重发布。RULER Full/Sparse 两列都启 DCA，比较的是稀疏化；容量估算约 1000 GB（235B）/240 GB（30B），不是单节点实测、可并发请求数或真实任务有效长度。

`MODEL-LONG-CONTEXT` [现有位置有效性段](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性)已把目标距离上的可用性与注意力/KV 资源压力分账。此次是该判据的版本实例，不补 DCA 发明、版本安装配方或通用性能承诺。

### [MiMo-VL 2508 发布说明](https://github.com/XiaomiMiMo/MiMo-VL/commit/c7963363006766f941115a457d9bdee807918e0d)

公告事件为 08-08 的 `c796336`，与两张权重卡的实际上架事件分开。固定 SFT/RL 卡实际可见的是输入末尾 `/no_think`；独立复核确认不能把媒体放在后面。卡虽用「参数」一词，例子和实际说明是文本后缀，不表示服务 API 字段或严格停止内部推理。成功率无可核分母/失败切片，不把报道百分比等同真实服务可靠性。

对照 `INFER-REQUEST-LIFECYCLE` [API 与输入处理](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#api-与输入处理)，正文已经把 template/tokenizer 的输入语义与请求参数归一化分开。这个后缀是模型版本的消费者约定，没有新 tokenizer、schema、执行预算或可靠性边界，故仅报告。

### [ERNIE #1098 checkpoint 转换变更](https://github.com/PaddlePaddle/ERNIE/pull/1098)

08-08 01:36:11Z 合入 `develop`，不是 PR 打开事件，也不是稳定产品发布。[原始补丁](https://github.com/PaddlePaddle/ERNIE/pull/1098.patch)改一份 `convert_ckpt.py`（169 行变更）：预训练转换器读取 `pdopt` 的 master weights，依据 PP 情况解释文件和 metadata，按 shard 映射 source/target 结构名及专家身份；提出三道源布局守卫：`mp_degree==1`、`moe_sharding_degree==1`、`ep_degree==sharding_degree`。按 shard 算专家号的公式在旧代码已存在，不能把映射扩展写成通用 EP 转换，不支撑完整续训恢复、运行验证或 serving。

`TRAIN-CHECKPOINT` [现有 Resharding 段](../../../../books/part-04-training-system/35-checkpoint.md#resharding-为什么比-load-更难)已要求由逻辑张量坐标建立实际 shard 路由，并区分 MoE expert placement、权重转换与训练轨迹。三个断言和文件模式是该转换器支持集，不改变通用论证；不另加 Books。

### [Scaling Generative Recommendations with Context Parallelism on Hierarchical Sequential Transducers](https://arxiv.org/html/2508.04711v1)

§§2.2–2.3/3、T1/T2：在 HSTU 的变长样本上交换并重排有效值，offset/边界与负载分配一同决定分片身份。H100 80GB 上 DDP 无激活检查点时约 3K 达容量边界，带 CP 的长度上限约 5.3×；DDP+CP 同 batch 的 scaling factor 是 1.33×，1.55× 属于 2× batch，不是同负载提速。算子替换、重排及推迟同步的分项不相乘为净收益。CS New #2 给本窗公告，7 月提交不是公开，ACM 后续发表不移动。已整合到 `TRAIN-DISTRIBUTED-TRAINING` [变长工作池](../../../../books/part-04-training-system/36-distributed-training.md#从等-token-packing-到有界-attention-workload-pool)，只采用 jagged offsets 与 rank 间交换/恢复的契约，不把推荐的窗口或 throughput 外推 LLM。

### [Agnostics: Learning to Code in Any Programming Language via Reinforcement with a Universal Learning Environment](https://arxiv.org/html/2508.04865v1)

§§3/4、附录 A/B：把原函数测试转为跨语言可观察 I/O，GRPO 从该 verifier 取得奖励；题目转换可能丢任务，仍要分别准备语言入口。Ag-LiveCodeBench-X 的五列是分别适配各语言的模型，MultiPL-E 的反侧只覆盖 Lua/Julia/R；拒绝采样成本是估计，不是等算力训练。对照 `TRAIN-GRPO` [verifier 的证据边界](../../../../books/part-04-training-system/33-grpo.md#verifiable-reward-的优势与边界)，跨语言接口合格不等价于通过测试覆盖或运行隔离保证；仅留论文级训练案例，不执行其工具链。

### [RCR-Router: Efficient Role-Aware Context Routing for Multi-Agent LLM Systems with Structured Memory](https://arxiv.org/html/2508.04903v1)

v1 Method、Tables 2–4、Appendix A：每角色以任务阶段和预算从共享记忆选择后再回写。三组多跳 QA 比全量、静态路由；2048 是每角色配置，不是总费用上限。答题 F1 与另一个 LLM 评判分要分开，时延的并行模型不等实际服务尾部，后续迭代也会反退。最接近 `AGENT-MULTI-AGENT` [通信载荷与消费](../../../../books/part-07-agent/82-multi-agent.md#通信先决定传什么再决定怎样压缩)；本研究不能把 token 限制解释为权限边界或真实工作流收益。后续版本不回填。

### [Tesserae: Scalable Placement Policies for Deep Learning Workloads](https://arxiv.org/html/2508.04953v1)

§§3–4/6，Fig. 9/10：固定优先级后，按等价 GPU 放置的层级指派减少跨轮迁移；另用等 GPU 数作业的离线相对吞吐做二元共置分配。32 张 A100 的实机相对 Tiresias 报告平均 JCT 1.62×、makespan 1.15×；900 job/80 GPU 扩展是模拟。迁移计数目标假设同构 GPU，不能替换真实 checkpoint/warmup/fairness 的成本。已整合到 `PLATFORM-GPU-SCHEDULER` [合法放置到重排](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#从合法放置到预测与重排)，写入「优先级不动，先重标等价放置，仍须核实际迁移成本」的边界。

### [CRAM: Large-scale Video Continual Learning with Bootstrapped Compression](https://arxiv.org/html/2508.05001v1)

§4.2/Eqs. 5–9、§5/T1/T2：旧解码器配旧编码写入的 buffer，新编码器重新物化可见历史，只有完成相应刷新才能用同一表征训练分类器。两个视频集合的实现将 buffer 与模型存储分账；约 1.4 GB 不是训练峰值，避免常驻全部解码器也不是无损刷新。已整合到 `MULTIMODAL-REPRESENTATION` [连续状态的离散存储与换版](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#连续状态也能有离散的记录或存储接口)，只采用「读旧码要匹配源解码器、显式刷新覆盖后才退休旧版本」这一条，保有损积累、重编码费及保留原码的反侧。

### [AgenticData: An Agentic Data Analytics System for Heterogeneous Data](https://arxiv.org/html/2508.05002v1)

v1 §§3–5/图 7：逻辑先定关系/语义算子，物理再定 pushdown、join 和基于质量/成本代理的多模型分配；每次降级是模型选择启发式，不保证语义等价或全局最优。DABStep 对照的模型配置不同，Wikipedia 的质量约束成本曲线不证其它任务等质量总费；轮次也不等调用、tokens 或墙钟。它实例化了 Ch81 的已覆盖计划/物理分账，不扩成通用 SQL 或 Agent 保证。

### [Pruning Large Language Models by Identifying and Preserving Functional Networks](https://arxiv.org/html/2508.05239v1)

v1 Method、T1–5、Results：逐层分解校准激活，上/门投影的统计成分阈值成 mask，多组取 OR。无恢复训练并分别列有无 bias 的压缩对照；20% / 30% 及任务/PPL 不同，有限 7B/6B 对照与高分量数反退不能证实因果功能。与 `INFER-TENSORRT-LLM` [精度分配与传播](../../../../books/part-05-inference-system/49-tensorrt-llm.md#quantization-bit-budget-应按矩阵方向敏感度分配)相邻，但这只支持层内筛选代理、没有全网独立功能或实际 kernel 净效用，故仅报告。

### [MoBE: Mixture-of-Basis-Experts for Compressing MoE-based LLMs](https://arxiv.org/html/2508.05257v1)

§3.2/T1、§4/T3：同层的 up 和 gate 各在同类投影之间共享一组基矩阵，保留私有低秩因子，down 不属这条替换；总权重减少时，所激活权重可以增加。另减路由的 active experts 是独立变体，需重测质量；三个大模型未纳入 D²-MoE 对照。已整合到 `MODEL-MOE` [常驻权重与活跃参数分账](../../../../books/part-02-model/21-moe.md#total-parameters-与-active-parameters)，分开 resident、物化/读取、active compute；不把共享参数形式等同现成 kernel 或实测吞吐。

### [GF-VLA: Information-Theoretic Graph Fusion for Policy Reasoning](https://arxiv.org/html/2508.05342v1)

v1 §§4.1–4.2、§5 的非操作证据：将视频中的关系编码成时序场景图作为策略输入，另外测分段、策略和执行结果。策略部件使用 10 人的 125 段留出示教；执行限结构化任务，不等对其它布局、未见对象、控制器或安全边界的泛化。没有能把端到端结果单独归因于场景图的等配置去图对照。对应 `MULTIMODAL-EMBODIED-VLA`，本节只报告表示与评测分责，不提控制说明或复现步骤。

### [Simulating LLM training workloads for heterogeneous compute and network infrastructure](https://arxiv.org/html/2508.05370v1)

§§4–5/T5/T6：设备组映射、层/并行划分与拓扑参数是不同输入，所给 GPT/Mixtral 对照是单迭代分项；异构 FCT 图只改互连，系统层尚未完全实现。不能从模拟尾流或两代 GPU 的算子分项推断真实多机稳定吞吐。Ch36 已明确需真实 trace 与误差校准才能验收相应硬件主张。

### [RankArena: A Unified Platform for Evaluating Retrieval, Reranking and RAG with Human and LLM Feedback](https://arxiv.org/html/2508.05512v1)

§§2–3/Figs. 6–7：同查询盲配对、列表打标和答案—证据对齐为三类评估资产。人类与 LLM 在模型级胜率的相关不能替逐题 agreement，更不能替 gold；互动量显著偏斜，不用胜率排序为稀少投票的系统签发优势。Ch66 已区分配对证据与排名的校准，本材料是检索场景的受限实现例。

### [MV-Debate: Multi-view Agent Debate with Dynamic Reflection Gating for Multimodal Harmful Content Detection in Social Media](https://arxiv.org/html/2508.05557v1)

v1 Method、Tables 2–4：先选 top-k 产生改写，评判者再打分，差值过门才采纳；后置门不能免去已经花掉的重写/复评。T2 移除 Surface Analyst 后 Maverick accuracy 从 82.1 到 80.4，但 F1 从 83.5 升至 87.2，不采用正文的各项同向归因。样本切片和评价器与真实上线不同，与 `AGENT-MULTI-AGENT` [验证与聚合](../../../../books/part-07-agent/82-multi-agent.md#verification-与-aggregation)相邻；仅报告计算与防护评价的分责，不取输入示例或操作细节。

### [Tool Graph Retriever](https://arxiv.org/html/2508.05152v1)

§§3.1–3.3、4.1–4.5/Tables 2–5：离线对工具对判断前置关系，图消息更新工具向量，线上仍由 query 相似度出 top-k。API-Bank 的 PMLM-L3-v2 加图后 Pass@5 由 0.479 到 0.576；分子是必需工具全集纳入，不是调用成功。ToolBench 限 I1 类别内，作者未在同条件建立跨类别图；手工图与预测图另有差异。图标注、更新和在线检索都计，既有 Books 已分开依赖感知的候选与可执行、获授权的调用。

### [CogniWeb](https://arxiv.org/html/2508.05081v1)

§§3–4/Table 1：先用成本较低的策略，学习信号及状态条件决定何时交给带反思的分支；只看 WebArena 的非操作评价。Phi-3-mini 配慢分支成功率 43.96，平均每条轨迹 393.89 tokens；只用完整慢分支是 46.06、1503.83。较少 tokens 没有使成功率占优，也不能推出墙钟或费用，因为底座、反思调用和训练不同；不从控制分支反推通用浏览操作能力或安全。

### [DASG](https://arxiv.org/html/2508.05061v1)

§§4–5/Figs. 2–6：以潜在结果质量、查询计划影响和交互代价决定是否提问，再从关系库或向量结果选择可辨别的属性。测试是作者构造的 IMDb/Instacart 查询与 SciDocs 模糊化检索，后者用暴力真值；已高选择性且有索引的查询可因澄清而变慢。原型实际主要按延迟计，对真实人工回复、注意力及计算能源未建立同预算效果；现有 Ch81 已把澄清、用户成本和后续执行分开。

### [MICoBot](https://arxiv.org/html/2508.05535v1)

§§IV–V/Table 1/Fig. 4：允许双方发起或拒绝协作，实际人力支出与结果必须分开报告。18 人的有限实地对照中，整任务成功率 61.1% 与 0%，同时人完成的步骤为 38.8% 与 10.4%；不是协助量相同的归因。对人力匹配的随机陪试是 oracle 技能和总会接受请求的估算，并非同一受试组，模拟消融也不能代人体场景。仅留任务分配与人力分母的证据，不采控制流程、真实可达性或部署安全。

### [PaperEval](https://arxiv.org/html/2508.05129v1)

§§3、5/Table 2：检索同时代相近工作为评价器补背景；NAID 标签是领域/时段内相对引用，ICLR 标签是清除离群评分后所得的审稿平均，均非技术贡献真值。ICLR 加检索，NDCG@10 从 0.7235 到 0.7784，Spearman 却从 0.3545 到 0.3276；头部筛选和整体排序不能互相签字。保文献检索、比较和额外推理的成本，社交传播量不作准确率。它可提示审阅入口，不能代替精确原件、日期、贡献或 Books 门槛。

## 5. 缺口与下一步

- **本窗终态保留项：** Anthropic Research、FAIR、Z.ai、ERNIE 中文历史论文流及 MiniMax 仅在获取覆盖本窗的可读官方目录或具有明确时间和身份的原文时定点重开；不以近邻快照补作零命中。这些外部缺口不用于正面证据，不进入 Books，不支撑无遗漏断言。其它具体重开条件见下，不扩大窗口。
- **机构边界：** [Qwen 1M、MiMo-VL 2508、ERNIE #1098](../_sources/daily-20250809/CALIBRATION.md#机构独立准入回执)已过独立准入并完成作者必要证据。未确定的权重开放日期、跨引擎使用和实际运行不用于候选结论。
- **日期/归属隔离：** [GPT-5 各事件](../_sources/daily-20250809/SOURCE.md#机构定点gpt-5-与-qwen)的直播、Azure、配套指南与恢复的首版卡 PDF 各用自身凭证。PDF 只确认当窗可见，不给产品正文或 OpenAI API 首次上线定日，也不新增独立机制。取得分别可绑定正文/API 的原件才重开；08-10 AMA 不移动。
- **明确停止：** 不访问混元（任何渠道或替代），不使用 Catchup；安全仅非操作证据。不把用户停查记作已检查。
- **Books 已落实：** 七处正文均已[独立写后复核](../_sources/daily-20250809/REVIEW_HUME.md)。

## 6. 复核

复核者：主会话（非日报作者，准入和必要原证）；Hume（非书稿作者，实际写后和四项独立原证）。
结论：通过

主会话和 Hume 分别完成候选原证、代表分层、限定来源及七处实际 Books 复核。[首批准入](../_sources/daily-20250809/CALIBRATION.md#独立准入回执)、[机构准入](../_sources/daily-20250809/CALIBRATION.md#机构独立准入回执)与[逐项原证](../_sources/daily-20250809/REVIEW_20261123.md)限定各自范围；[日级签收](../_sources/daily-20250809/REVIEW_HUME.md#day-独立语义签收通过)确认 26 项、四个原类切片、9 个普通分层样本与重要变更信号。DASG 引用已修并读回，混元、日期未确定的场外线索与历史缺片已隔离。

机器校验：本报告通过 `python3 scripts/validate_research.py --report papers/2025/08/09/README.md`；只表明格式、一致性与可判定的引用符合约束，不代替独立复核。
