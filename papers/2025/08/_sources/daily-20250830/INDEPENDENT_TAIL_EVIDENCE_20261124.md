# 08-30 · 尾批实际证据与 Books 独立复核

复核者：Pascal（非作者）。复核日期：2026-11-24 BJT。只核 [08-30 Daily](../../30/README.md) 的 2025-08-29 BJT 七项 New 与三项重要修订，实读已落盘的 §3/4；基线 SHA-256 `62fb542cba785dfa40898711b779b28fa5d1701d77b10326179def3b2222e7af`。结论：十项论据及「仅报告」处置有据；Beacon 校准依赖一句必须修正才签改后稿，OptiMUS 证据锚应指向实际表。本页不是作者修订或整日通过。

日期、前轮评分与修订准入复用 Avicenna 的[历史尾批准入回执](INDEPENDENT_TAIL_20261123.md)，不搬旧候选日期，不重评分三项修订。下表是 Pascal 对实际日报证据段与原表的本轮读回，不是前次准入回执的改署；5–6 分只做标准必要审阅，多语量化只加核受原文矛盾影响的范围。Book 路由依当前 ROADMAP；不修改 Books，不签到不存在的写后检查。

## 七项 New

| 原件与停点 | 对已落稿的判断 | Books 合同判断 |
| --- | --- | --- |
| [Beacon v1](https://arxiv.org/html/2508.20293v1)，§2 式 (1)–(3)/Prop. 2.1、§3、§4.1/Table 1 | **需作者修正校准口径。** Table 1 说明 no E.C. 用原始输入激活 `X`，with E.C. 用 `X` 与已量化路径的 `X̃`，增加前向与校正；不是关掉 E.C. 就不读取校准激活。Prop. 2.1 是固定 `q` 且 `Xq` 非零时的 scale 解（分母 `‖Xq‖²`），不证明离散搜索全局最优。其余实测准确：单张 A100 80 GB、ImageNet/DeiT-B，2 bit 75.54%→76.10%，1.58 bit 67.69%→67.60%；runtime 行是相对 GPTQ 的离线量化耗时。 | **仅报告。** `INFER-TENSORRT-LLM` [Ch49 的 PTQ/执行区分](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#ptq-与-qat-是产物形成方式不是两类推理-kernel)及相邻校准论点已分别约束校准目标、artifact 和实际 kernel；DeiT-B 的校正收益与反退不改变 LLM 发版或执行条件。 |
| [Graph-R1 v1](https://arxiv.org/html/2508.20373v1)，§3–4、App. B.3/Table 9、Table 2 | **通过。** 这次通过 exact-v1 HTML 核到先前 PDF 超尺寸时未签的对照：7B-SFT-high 小/大图均值 76.4%/14.4%，7B-SFT-high-RL-mid 为 85.7%/27.0%，不是等总训练费用。AIME24 pass@64 33.3%→30.0% 来自 base 7B→最终 Graph-R1-7B 的另一张表，不能归因于 RL 单独造成反退。只采良性合成图题、成功示教与局部评估，不将结果称为求解复杂度或普遍迁移。 | **仅报告。** `TRAIN-SFT` [Ch29](../../../../../books/part-04-training-system/29-sft.md)已把成功筛选条件、有限 SFT 和在线 RL 分开，成功标签不免采集或验证费用；该图题特定规模对照不改变这一选择。 |
| [EAS v1](https://arxiv.org/html/2508.20384v1)，§4.1–4.2/Table 3 | **通过。** 策略各取 5,000 条，EAS 是按 base model 对已有答案的一次前向打分选 top 样本，比较的是样本选型，不是单题判对。8B rank-1 随机臂 56.8，长度 +1.4、pass rate −2.5、EAS +2.1，AIME24/25 平均 pass@1。原文宣称各 checkpoint 都最佳，但 Table 3 的同模型 rank-3 是长度 +1.7、EAS +1.5；现稿只引用 rank-1，没有外推这句。等条数/超参不认证等 token、生成或判分成本，也不认证概率校准。 | **仅报告。** `TRAIN-DATA` [Ch27](../../../../../books/part-04-training-system/27-data.md)已把 selector、候选人口与真实质量和完整预算分开；这只是具体数学数据上的单轨迹代理，不足以替换通用 selector 或校准判据。 |
| [EAGLE-PC v1](https://arxiv.org/html/2508.20443v1)，§6/Tables 1–2 的保留侧及 Model Utility 定义 | **通过，限非操作保留侧。** TOFU 的 Model Utility 聚合多项保留测试，Retain ROUGE-L 是不同覆盖的文本量尺；应在同底座、保留人口及同一实验场景内看原模型/重训等参照，不能把两列当作同一个效用或删除证据。未采用恢复、风险样本、优化及复现信息；不从重训相似度推删除不可逆或安全。 | **仅报告。** `PLATFORM-EVALUATION-SYSTEM` [Ch66 的量尺、对象与分布](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)负责解释保留侧分母；此基准不修改 `PLATFORM-SECURITY` 的部署和隐私验收条件。 |
| [VarDiU v1](https://arxiv.org/html/2508.20646v1)，§3 式 (9)、§4/Table 1(a–c) | **通过。** 无偏梯度属所定义上界，变分后验与真实模型后验匹配才紧合；用 learned score 的实训不能继承 true-score 格结果。表 1(c) 中 VarDiU NSF 的 log-density 优于所列 Diff-Instruct，但 log-MMD 仍不及 Diff-Instruct (10)；相对参考仍有差距，不是「learned 条件下全指标都劣于基线」。一次生成求值不是 teacher/后验/代理优化的总预算。 | **仅报告。** `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#加速不能静默改变生成轨迹)已有少步输出、分布与完整代价分责；保局部估计目标和质量反侧，不用 toy 条件决定生产步数或批准分布等价。 |
| [多语翻译量化 v1](https://arxiv.org/html/2508.20893v1)，§6/Tables 7–8 与 §7 | **通过，矛盾保留。** 同一 Llama-3.1-8B-Instruct/GGUF Q2_K 从英语换孟加拉语校准，en→bn 44.9→48.0，bn→en 72.3→71.5；与正文反向 `+0.8` 冲突。Q4_K_M 的 bn→en 表读数 63.9→65.8，也与「0.2 内」不符。现稿按表标签只记实见冲突，不猜哪项印反；精确方向若要晋升为结论，须作者勘误或对应配对输出。 | **仅报告。** `INFER-TENSORRT-LLM` [Ch49「量化发布必须按语言与任务切片」](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化发布必须按语言与任务切片)已经要求绑定模型、校准、格式和分项准入，不把冲突中的方向或阈值写入书稿。 |
| [POSE v1](https://arxiv.org/html/2508.21019v1)，§§3–4、Fig. 1、Tables 1–3 | **通过，尺寸冲突已正确隔离。** Table 1 题注写 720×1080，Fig. 1 写 720×1280；两处均写 8×H20、5 秒。没有原始配置/日志或勘误不能判定是不是同一批，不能合并或导出统一倍率。Table 2 分列一期预热的样本质量与二期在不同初始条件下的对照，Table 3 是组件消融和 H20 OOM/IM，不是显存字节或吞吐。实见帧一致性、时间/条件质量与 diffusion latency 分测，不等线上端到端、训练总账或任意长度。 | **仅报告。** `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#加速不能静默改变生成轨迹)已经要求少计算不替保真和实际墙钟；受测普通视频与未对齐尺寸不足以改变这个验收约束。 |

## 三项重要修订

| 具名版本和证据 | 对已落稿的判断 | Books 合同判断 |
| --- | --- | --- |
| CoMoE [v1](https://arxiv.org/html/2505.17553v1)→[v2 Appendix H/Tables 10–11](https://arxiv.org/html/2505.17553v2#A8) | **通过。** v1 已有对比表征主机制，当前只签新增为每步固定数目的负样本的专家数 sweep。4–8 专家内，8 专家 13.0→7.6 小时、.7239→.7319；7 专家 12.0→7.6 小时、.7381→.7305，保留反退。固定的是这一步的取样量，不是总训练墙钟渐近复杂度；不与 Table 9 推理行或专家并行通信混计。 | **仅报告。** `MODEL-MOE` [Ch21](../../../../../books/part-02-model/21-moe.md)已分别检查静态专家布局、活跃负载和真实通信/计算；本次 PEFT 训练局部项不改变这些机制或部署选择。 |
| DocMT [v1 Table 5](https://arxiv.org/html/2504.12140v1)→[v2 附录 B Table 13](https://arxiv.org/html/2504.12140v2#A2) | **通过。** 旧 FLORES en→xx 聚合确为 88.96→88.54；新分项 Tower en→zh 88.56→87.01、en→de 88.25→88.52，是基座与 DocMT 适配版的同语向比较，不是 v1→v2 主实验跑分改善。新分项足以收窄旧聚合的解释，但不证明统计显著、所有语向退步或跨任务同效。 | **仅报告。** `PLATFORM-EVALUATION-SYSTEM` [Ch66 的分布与切片](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布)不允许以相关总体代替目标人口；单 Tower/COMET 的分项值得报告，不增加普适阈值、算法或 release 规则。 |
| OptiMUS [v2 Tables 2–3](https://arxiv.org/html/2407.19633v2)→[v3 §5.1/Table 2](https://arxiv.org/html/2407.19633v3#S5.T2) | **证据通过，建议修正引用锚。** `0.3` 是 OptiMUS 框架版本，不是 temperature。v3 同表同框架从 GPT-4o→o1：NLP4LP **73.7%→80.6%**，IndustryOR **37.0%→46.0%**；NL4OPT 无 o1 框架格。`68.0%` 来自 0.2+GPT-4o，`68.8%/44.0%` 是从 Lu 等取的标准直提示 o1，不能当上述基线。原稿注明默认 API 参数且按费用只在 o1 非近满分的集合跑框架；同框架不等提示执行/成本配平。v2 已含结构化分工和困难切片，v3 的增量是满足运行、目标值和解匹配等作者验收规则的两数据集整体读数。当前日报 §3/4 的 `#S4.SS4` 不指这张表，精确锚为 `#S5.T2`。 | **仅报告。** `PLATFORM-EVALUATION-SYSTEM` [Ch66 的对象身份](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)明确将模型、提示与执行环境一并绑定。该换后端证据不重写 Agent 工作流、模块归因或部署保证。只看良性整体评估，不采用运行与风险用例。 |

## 给作者的交接

- 本批现稿唯一实质必改是 Beacon 的基础校准激活依赖；OptiMUS 换证据锚即可，不改表内数字或归属。EAS、VarDiU、POSE 的反侧和限制保留，不将补核意见扩大为重做研究。
- [前六项独立回执](INDEPENDENT_EVIDENCE_20261124.md)的三处措辞在收尾读回时已可见作者回写，不在本批重签；本批 Beacon 句与 OptiMUS 链接在该次读回仍未改。来源与整日复核由后续单独验收；本批不代来源覆盖、外部材料终态或整日通过。未访问暂停源，未用 Catchup，未改作者稿、候选日期、Books、共用索引或 State。
