# Daily Research — 2024-04-24

**规范：** V3
**窗口：** 2024-04-23 ～ 2024-04-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:25:59+08:00

## 1. 结论

本窗三项值得区分的机制变化：指令层级训练试图改善模型对可信来源的服从，但不产生执行权限；Hyper-SD 把小段轨迹的局部一致性逐渐扩到更大区间，是蒸馏训练日程而不只是调推理步数；SpaceByte 维持字节输出，将昂贵计算移到预测更不确定的边界，算力计量不再跟固定词表一致。Phi-3-mini 公告与首版技术报告同家族：端侧小模型选择增加，后续型号、通用能力、长上下文与实际端侧时延不可由一次发布一并推断。

独立验收 36 个材料家族，其中 7 项重要修订。Hyper-SD 已整合一处，未复现实验。来源缺口不计零命中，首公开日期未定项单列。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [研究](https://openai.com/research/)与[官方 RSS](https://openai.com/news/rss.xml)核 4 月 19–25 日的日期边界。命中 BJT 4 月 23 日 Projects/API 功能发布；指令层级作者索引较早，但 arXiv 正文事件归本窗。 | 已检查 | 不将后期发布状态或政策倒填。 |
| SRC-ANTHROPIC | [研究](https://www.anthropic.com/research)和[新闻历史索引](https://www.anthropic.com/news?subjects=alignment)定点核 `April 23, 2024`，命中[儿童安全原则](https://www.anthropic.com/news/aligning-on-child-safety-principles)，无本窗新方法和实证。 | 已检查 | 政策公告不能替代技术评测。 |
| SRC-GOOGLE-AI | [DeepMind News 9](https://deepmind.google/blog/page/9/)及[第 8 页](https://deepmind.google/blog/page/8/)，[Google Research 4 月目录](https://research.google/blog/2024/04/)命中 IDE build repair 随机部署实验。 | 已检查 | 实验是 Google 内部开发人口，不外推跨组织。 |
| SRC-META-AI | [Meta 研究](https://ai.meta.com/research/)、[4 月项目搜索切片](https://ai.meta.com/global_search/?page=17)及 April 18–25 Llama 3 Blog 边界；4 月 23 日 canopy 研究范围外、插画论文是旧正文索引，CyberSecEval 2 的技术正文在 arXiv 本窗。 | 已检查 | 发布配套工具与后续论文分事件，不重复家族。 |
| SRC-QWEN | [Blog 第 8 页](https://qwenlm.github.io/blog/page/8/)4 月 16 日 CodeQwen，[第 7 页](https://qwenlm.github.io/blog/page/7/)边界到 4 月 25 日；无本窗新结果。 | 已检查 | 正式目录只按这一段判断。 |
| SRC-DEEPSEEK | [机构](https://www.deepseek.com/)与[官方 GitHub](https://github.com/deepseek-ai)定点查 4 月 23 日相邻技术发布。 | 受阻 | 未找到当日历史目录；空仓库创建结果不证明无公告。 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)可见旧记录最早 5 月 29 日，[GitHub](https://github.com/MoonshotAI)定点查 4 月 23 日。 | 受阻 | 当前目录不覆盖该 4 月切片。 |
| SRC-TENCENT-HUNYUAN | 按接力要求保持暂停，不打开。 | 受阻 | 无本窗覆盖结论，恢复须先获授权。 |
| SRC-ZAI | [官方研究](https://www.zhipuai.cn/zh/research)、[账号](https://github.com/zai-org)及[发布说明](https://docs.z.ai/release-notes/new-released)定点查 4 月 23 日 GLM/多模态。 | 受阻 | 未恢复本窗原始公告记录。 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers)/[Blog](https://seed.bytedance.com/en/research)的 2024 筛选页到 `has_more=false`，回行分别 47/52、2/31；定点回查 Hyper-SD 与 SEED-X 的项目、arXiv 与既有演示归属。 | 受阻 | 已知两篇可审，目录回行不全不能断言无遗漏。 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)及[项目](https://github.com/PaddlePaddle/ERNIE)核 4 月 23 日文心模型、部署或技术报告。 | 受阻 | 无完整的历史日期切片。 |
| SRC-XIAOMI-MIMO | [小米季报](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)与[MiMo](https://github.com/XiaomiMiMo/MiMo)的首次推理模型发布在 2025 年 4 月。 | 不适用 | 不用其他小米产品代扫。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimaxi.com/blog)技术目录定点检查 4 月 23 日；abab 6.5 的 4 月 17 日线索不移动。 | 受阻 | 未恢复本窗技术公告目录。 |
| SRC-ARXIV | [历史 CS 官方公告](https://web.archive.org/web/20240424000243id_/https://arxiv.org/list/cs/new)，按所列 12 分类与主题收窄并检查 Replacement；原页 N/C/R 为 627/77/407 行，不是研读数量。 | 已检查 | [发现记录](../_sources/daily-20240424/DISCOVERY.md)，含版本与边界。 |
| 表外：[Microsoft](https://azure.microsoft.com/en-us/blog/introducing-phi-3-redefining-whats-possible-with-slms/) | 仅核 4 月 23 日 Phi-3-mini 公告与对应 arXiv v1，不全扫微软目录。 | 已检查 | 只采用本窗已交付的型号。 |
| 表外：[SenseTime](https://sensetime.com/cn/news/51167729) | [交易所原件](https://www1.hkexnews.hk/listedco/listconews/sehk/2024/0424/2024042400995.pdf)确认上海 4 月 23 日发布，官网正文日期 4 月 24 日。只点核 5.0 及端云接口是否有足够新增机制证据。 | 已检查 | 原说明没有足够可复核的控制协议与比较配置，不将产品列表作机制证据。 |
| 表外：[Apple](https://machinelearning.apple.com/research/openelm) | 定点核 OpenELM。Apple 研究条目只写 4 月，`2404.14619` 不在本窗原榜，公开正式论文另寻真实归属。 | 受阻 | 没有可证 4 月 23 日 BJT 已公开正文或可下载资产的原件，见 §5。 |
| SRC-OPENREVIEW | 本窗原件不需会议或审稿记录，未触发。 | 未触发 | 不恢复暂停入口。 |

本次只查 Daily 和实际触发的定点原始材料，未开展 Weekly。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Introducing more enterprise-grade features for API customers](https://openai.com/index/more-enterprise-grade-features-for-api-customers/) | 2024-04-23 | 项目级 key、服务账号、模型 allowlist 与额度成为独立管理范围；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-MULTI-TENANT` [Ch71](../../../../books/part-06-ai-infrastructure/71-multi-tenant.md) |
| [Safely repairing broken builds with ML](https://research.google/blog/safely-repairing-broken-builds-with-ml/) | 2024-04-23 | 在补丁生成、构建/安全检查及 IDE 提议间保留 gate，并以开发者随机分组观测任务完成；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [DG-RePlAce](https://arxiv.org/html/2404.13049v1) | 2024-04-23 | 用 PE 阵列的逻辑数据流关系约束物理布置目标，分开 placement 代理和布线后的 QoR；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定加速器 netlist 与工艺 |
| [Counterfactual tasks and emergent analogical reasoning](https://arxiv.org/html/2404.13070v1) | 2024-04-23 | 改变熟悉字母空间的反事实对照检验类比，不把所有答错都视为未学到规律；2 + 1 + 2 = 5 | 深入完成 | 仅报告：纠错限作者构造的字串测试 |
| [LLM Evaluators Recognize and Favor Their Own Generations](https://arxiv.org/html/2404.13076v1) | 2024-04-23 | 区分识别来源与偏好同源，通过识别训练和标签条件检验两者关联；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [TREACLE](https://arxiv.org/html/2404.13082v1) | 2024-04-23 | 选择模型、提示、再查或停止作为同一有预算策略，不只固定价序级联；2 + 2 + 2 = 6 | 标准完成 | 仅报告：质量、计价和时延权重需逐部署再估 |
| [CyberSecEval 2](https://arxiv.org/html/2404.13161v1) | 2024-04-23 | 增加独立防守评估面，并量化安全拒绝率与误拒对照不可互换；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Action Contextualization](https://arxiv.org/html/2404.13191v1) | 2024-04-23 | 将高层计划修订与低层 motion 参数修订分开，用外部检查反馈决定局部重试或重规划；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控清理桌面任务不外推开放环境 |
| [STaRK](https://arxiv.org/html/2404.13207v1) | 2024-04-23 | 半结构化检索把关系约束、文本证据与百万级检索成本显式分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：人工问题生成与重排预算改变解释 |
| [The Instruction Hierarchy](https://arxiv.org/html/2404.13208v1) | 2024-04-23 | 用高低权限冲突的行为监督改善防守，作用边界不是工具授权；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#instruction-hierarchy-必须携带-authenticated-provenance) |
| [Two-Step SPLADE](https://arxiv.org/html/2404.13357v1) | 2024-04-23 | 区分便宜稀疏召回与原模型重分，显式量化首轮裁剪的候选损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部检索器延迟并非 RAG 端到端收益 |
| [POCR](https://arxiv.org/html/2404.13474v1) | 2024-04-23 | 对象语义与三维空间表示分开组合，比较对 OOD 外观与操控的影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测对象分割和机器人/任务有限 |
| [SmartMem](https://arxiv.org/html/2404.13528v1) | 2024-04-23 | 依据相邻算子输入/输出的布局约束，决定转换可删、可合并还是应保留；2 + 2 + 2 = 6 | 标准完成 | 仅报告：移动 GPU memory layout 的局部编译证据 |
| [ChatRetriever](https://arxiv.org/html/2404.13556v1) | 2024-04-23 | 联合上下文分配与对比式 retrieval 监督，直接检查历史噪声下重写与密集索引的差异；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对话检索负例和输入变换绑定 |
| [Mixture of LoRA Experts](https://arxiv.org/html/2404.13628v1) | 2024-04-23 | 既有 LoRA 不相加成固定权重，另训按层/输入加权的组合器；2 + 1 + 2 = 5 | 标准完成 | 仅报告：组合质量不等免费在线路由 |
| [Trojan Detection in Large Language Models](https://arxiv.org/html/2404.13660v1) | 2024-04-23 | 防守探测结果必须分查模型确认、任务分母和失效切片；2 + 1 + 2 = 5 | 深入完成 | 仅报告：赛题判据不能签发真实部署无后门 |
| [Hyper-SD](https://arxiv.org/html/2404.13686v1) | 2024-04-23 | 从短时间段一致性逐阶段合并段，区分分段蒸馏课程与全程一致性目标；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#组合一致提供路径约束分布目标仍有独立职责) |
| [Evaluating Retrieval Quality in RAG (eRAG)](https://arxiv.org/html/2404.13781v1) | 2024-04-23 | 单文档通过固定下游生成器计效用，查离线相关性与下游发生背离的条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单文档效用不等多文档联合贡献 |
| [VALOR-EVAL](https://arxiv.org/html/2404.13874v1) | 2024-04-23 | 将描述覆盖与事实一致性拆开，防止简答/少说人为降低幻觉指标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：核对人评与代理分数差异 |
| [IBProtector](https://arxiv.org/html/2404.13968v1) | 2024-04-23 | 将可训练输入滤器作为单独防守层，联合验原任务可用性与安全指标；2 + 1 + 2 = 5 | 深入完成 | 仅报告：局部静态评估非信息安全保证 |
| [Infusion](https://arxiv.org/html/2404.14007v1) | 2024-04-23 | 分开被定制概念的欠泛化与未定制概念的遗忘，控制少量参数适配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：分布代理、受测组合与真实用途不同 |
| [MIGRES](https://arxiv.org/html/2404.14043v1) | 2024-04-23 | 显式残余信息问题控制续检索，分别衡量真实证据和无文档时的自生成补位；2 + 1 + 2 = 5 | 标准完成 | 仅报告：自生成内容不能作为检索观测 |
| [Phi-3 Technical Report](https://arxiv.org/html/2404.14219v1) | 2024-04-23 | 同窗交付 3.8B 指令版和 4K/128K 两个变体，以及可审的受限端侧运行案例；2 + 2 + 2 = 6 | 深入完成 | 仅报告：披露与交付选择，不把数据归因或端侧数扩成通用规则 |
| [Detecting and Mitigating Hallucination via Fine-Grained AI Feedback](https://arxiv.org/html/2404.14233v1) | 2024-04-23 | 用句级反馈定位视觉陈述问题，再对比修写产生的偏好监督与泛用优化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限评分器与反馈训练混杂 |
| [Preference Fine-Tuning Should Leverage Suboptimal, On-Policy Data](https://arxiv.org/html/2404.14367v1) | 2024-04-23 | 分离 rollout freshness、重复用和负梯度，解释初始策略与好回答覆盖失配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定合成/有限受测策略，不能指定通用算法优劣 |
| [A Multimodal Automated Interpretability Agent (MAIA)](https://arxiv.org/html/2404.14394v1) | 2024-04-23 | 解释文字必须经生成样本与选择性激活对照，不以代理叙述当因果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部可操作性、评估分布与假说空间依赖 |
| [SEED-X](https://arxiv.org/html/2404.14396v1) | 2024-04-23 | 连续视觉特征与文本/区域下分辨率接口支持理解和生成，两种产物流分责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：早期 demo 与后来的模型权重/训练代码非同日 |
| [RTP-LX](https://arxiv.org/html/2404.14397v1) | 2024-04-23 | 按语言和待测类别核本地标注与同一毒性评分器之间分歧；2 + 1 + 2 = 5 | 深入完成 | 仅报告：不能将关键词、转译或一个 judge 当跨语种真值 |
| [SpaceByte](https://arxiv.org/html/2404.14408v1) | 2024-04-23 | 逐字节输出不变，只在约定的因果边界运行全局块，以 BPB 对比同计算预算；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#dynamic-byte-patch-把分词边界变成-runtime-state) |
| [AWQ v3](https://arxiv.org/html/2306.00978v3) | 2024-04-23 | 重要修订：扩大激活重要性量化和设备布局的精确对照；不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Difformer v3](https://arxiv.org/html/2212.09412v3) | 2024-04-23 | 重要修订：补充噪声、增强监督与 raw/distilled 语料的不同评估边界；不重复评分 | 深入完成 | 仅报告：翻译/改写的小模型结果不外推生成路径普遍优劣 |
| [LLM-State v2](https://arxiv.org/html/2311.17406v2) | 2024-04-23 | 重要修订：开放词表预期状态与观测不一致触发局部更正，补有限具身评估；不重复评分 | 深入完成 | 仅报告：预期状态不是实际状态或可执行批准 |
| [Peekaboo v2](https://arxiv.org/html/2312.07509v2) | 2024-04-23 | 重要修订：调整评估/消融呈现和可比较模型人口，约束空间控制解释；不重复评分 | 深入完成 | 仅报告：条件 mask 消融，不是实时延迟证明 |
| [PiCO v2](https://arxiv.org/html/2402.01830v2) | 2024-04-23 | 重要修订：扩充跨模型排序与一致性加权对照，分开共识和人类偏好；不重复评分 | 深入完成 | 仅报告：人工真值和相关 judge 不能彼此代签 |
| [VidProM v2](https://arxiv.org/html/2403.06098v2) | 2024-04-23 | 重要修订：增加输入 prompt 去重可复查算法与 caption/prompt 的域差分析；不重复评分 | 深入完成 | 仅报告：真实使用切片不等自然语言全人口 |
| [Implicit and Explicit Language Guidance v2](https://arxiv.org/html/2404.07600v2) | 2024-04-23 | 重要修订：可审的显式/隐式条件、位置与 query 读口消融扩充；不重复评分 | 深入完成 | 仅报告：视觉感知 readout，不当生成一致性结论 |

## 4. 证据与知识整合

### [Introducing more enterprise-grade features for API customers](https://openai.com/index/more-enterprise-grade-features-for-api-customers/)

原公告 `Enhanced enterprise-grade security` 与 `Better administrative control`：Projects 分开限定项目身份/key、模型可用性、用量与速率规则；非人工服务账号不与员工身份绑定。Azure Private Link 是网络层的另一个控制，不等 endpoint/模型/存储数据权限；公告的零保留仍有资格条件。Ch71 已把租户、项目身份、数据与资源配额分别落实到检查，原发布不再新设 owner；不从现行规则反推 2024 状态。

### [Safely repairing broken builds with ML](https://research.google/blog/safely-repairing-broken-builds-with-ml/)

`Training and input data` 按同 workspace 的首次失败构建、当时源码及已修 diff 构造监督，不把后见正确答案输入给线上；推理给候选，独立过滤和 IDE 人工接受后依旧跑构建、测试和评审。`The experiment` 随机给一半开发者 IDE 功能，比较总体完成与观察到的风险代理；能支持受测人口中受控提议可用，不能认作错误都修对或隐蔽漏洞检测完备。Ch81 的 repair 验证和 effect 责任已覆盖。

### [DG-RePlAce](https://arxiv.org/html/2404.13049v1)

§III/Figs. 2–4 将数据通路关系转成布置目标中的 pseudo-net/局部结构约束，GPU 用于求解而不是运行被设计模型。§IV Tables II–III 的商业 12nm、特定 PE 设计及与两个 placer 对照支持布线时序/线长的局部改进，非训练推理能效或任意 RTL 工艺速度。仅报告。

### [Counterfactual tasks and emergent analogical reasoning](https://arxiv.org/html/2404.13070v1)

§§1–3/Fig. 1 与附录 S1/S2 对照原字母和重新置换字母，同时将部分满足其他变换规则的回答与纯错分开；受试模型在一些重排题仍可迁移，但不是所有难度都保持。纠错只改变“标准序列重叠即可解释全部结果”的断言，未识别训练记忆量或一般类比机制。仅报告。

### [LLM Evaluators Recognize and Favor Their Own Generations](https://arxiv.org/html/2404.13076v1)

§§2–3/Figs. 2–8 在同源输入的摘要上分设生成者、来源识别器、比较评分器，改变识别训练量及正确/错误标签并与人类参照比较。因果缓解仅限已设计混杂，来源识别任务不等有自我表征，且长度和来源风格仍可能被读出。Ch66 `Model judge` 已把 self-preference 和共同偏差列为审核面，不把这些现象当成一个可移植折扣。

### [TREACLE](https://arxiv.org/html/2404.13082v1)

§§3–5/Figs. 2–7 的 action 是（model,prompt）或停止，既可再查同一模型也可换；在所测数学任务使正确率、总预算、付费和时延偏好分开，再查消融与调价实验不等服务尾延迟或新价仍成立。成本函数、重采相关性、API 引擎和历史预算限制该结果；仅报告，不将个别节约数写成上界。

### [CyberSecEval 2](https://arxiv.org/html/2404.13161v1)

只采用 §2 和 §5 Fig. 1–2 的防守评价边界：一期产品宣布配套工具不代替本次论文；v2 技术正文把多种防御评估面区分，并把正常任务的误拒与安全不合规单列。特定 judge、模型和题目人口下的模型胜负不是服务/执行安全认证，也不能由单一拒绝率替代用户任务成功。Ch72 已要求按威胁和效用联合验收；不采用或记录操作性攻击样例、自动化流程或复现配方。

### [Action Contextualization](https://arxiv.org/html/2404.13191v1)

§III Fig. 1、Table III 的检查结果先区分动作参数失配和整个子任务计划失配，同一外循环可能调整参数或回上层重规划。§IV Figs. 3–6 和 Table IV 仅在受限任务与动作集上报告方案、重试和延迟；语言上下文不取代低层可行性与安全约束。仅报告。

### [STaRK](https://arxiv.org/html/2404.13207v1)

Figs. 1–3/Tables 3、5、6 的问题由关系条件、文本条件和实体答案集合构建；逐项关系不等语义近邻，训练好的双塔、向量检索和带额外重排的协议也不等算力配平。分析能定位 Open vs structured 信号缺口，但 catalog 和人工审核有限，Amazon 的切分还与答案数量相关；不得把排名外推生产。仅报告。

### [The Instruction Hierarchy](https://arxiv.org/html/2404.13208v1)

§§3–5 与 Figs. 2–4 的防御语义：在权限相容时仍需完成用户任务，存在冲突时低权限内容不应改写高权限目标；训练 GPT-3.5 对此区分，评价已见/未见类型和正常任务、过拒绝。收益仅是作者测试人口的行为信号，不能由训练让不可信文字变成 capability、把 message 角色冒充已认证身份，或批准工具 effect。Ch72 `Instruction Hierarchy 必须携带 Authenticated Provenance` 已明确分开 model、可信身份和运行时批准（训练数据的冲突监督另归 Ch27）。不记旁路或攻击操作；[作者早期索引](https://openai.com/index/the-instruction-hierarchy/)仅有摘要和指向 arXiv 正文的链接，本窗以公告正文计一次。

### [Two-Step SPLADE](https://arxiv.org/html/2404.13357v1)

§3 Algorithms 1–2 先在剪枝/重加权的稀疏向量上找候选，再以原 SPLADE 向量给已召回项重新计分；遗漏文档不可由第二阶恢复。§4 Figs. 2–3、Tables 1–2 分开原 top-k 的保留程度、相关性评价与域内/外检索延迟，对照不只一个平均数字，部分数据集有差异。报告的是作者的索引和检索配置，不给 RAG 输出质量或线上尾延迟保证。

### [POCR](https://arxiv.org/html/2404.13474v1)

§III/Fig. 1 用预训练对象感知产出分割/语义，再将空间表示接给控制策略；§V 按对象与环境变化对比没有等价对象表示的输入，并示出分割失败会传到后续。分离表示不解除遮挡、传感器或动作分布限制，有限实机任务不能证任意场景安全。仅报告。

### [SmartMem](https://arxiv.org/html/2404.13528v1)

§3 Tables 3–6/Figs. 3–6 按 producer/consumer 输入布局依赖与输出布局自由度合并或消去某些显式重排，保留不相容边；2.5D 布局改变 memory 访问而不是模型数学。§4 Table 8 与 Figs. 7–8 是 Snapdragon 8 Gen 2 GPU、特定 CNN/Transformer/LLM 的支持交集，未支持的配置不可当慢基线，且 cache 代理不是任意 accelerator 的因果解释。仅报告。

### [ChatRetriever](https://arxiv.org/html/2404.13556v1)

§3/Fig. 2 分开会话检索的对比目标与生成式监督，§4 Tables 1–5 比较正常及扰动历史下的稠密检索、基线继续微调和组件消融；同任务记忆读取可以改善，未说明任意长历史或用同一种监督便能保留逐轮正确引用。仅报告。

### [Mixture of LoRA Experts](https://arxiv.org/html/2404.13628v1)

§§2–3/Figs. 2、4 对照共享系数的线性组合与分层动态组合，后者读当前低秩分支输出来决定混合。§4 Tables 1–3 的图像对齐及语言任务显示特定专家池的组合质量变化；额外 gating 和多个 adapter 的驻留、前向开销不能由参数少自动抵消。仅报告。

### [Trojan Detection in Large Language Models](https://arxiv.org/html/2404.13660v1)

§§III、V–VI/Table I 只采用防守视角：赛题分别评价风险模型检出及验证特定行为的指标，检测到某个信号不等召回所有问题，未命中也不给无后门资格。评分绑定该赛题、模型可观察权限和人造真值；现实发布保留独立可信来源与隔离。不给反向攻击、触发生成或可复现实验操作。仅报告。

### [Hyper-SD](https://arxiv.org/html/2404.13686v1)

§3.1 Fig. 2、Eq. 3/6 与 Algorithm 1：教师给出相邻状态，student 与其 EMA 通过同一个段内 sampled endpoint 对照；各阶段续训上阶段权重，`k=8→4→2→1` 才逐步把局部目标延伸为全程目标。它不是将已生成片段在推理期拼接；阶段还调整 MSE/对抗目标权重，§3.2 独立使用反馈调整，§4.3 的消融不能将整套收益归给分段或证明精确 ODE-preserving。算法文本没有独立解释恰落边界时的 endpoint 区间资格，不从论文补实现。§4 的 SD1.5/SDXL、LoRA/UNet、步数和作者分数支持局部少步路径，不是 production latency。4 月 20 日已有 artifact 线索，4 月 21 日是项目例图/目录线索，本窗只计首次可证正文。

已整合 [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#组合一致提供路径约束分布目标仍有独立职责) 一段：补足相对固定分段和一开始做全程一致性的另一条训练日程；非书稿作者已读实际写入与相邻组合约束段、核 exact-v1 和范围，POST 通过。

### [Evaluating Retrieval Quality in RAG (eRAG)](https://arxiv.org/html/2404.13781v1)

§§3–5/Tables 1–2、Figs. 1–3 用给定的 downstream T5/FiD 等生成器单独消费每份文档，依目标 gold 计出该路文档效用再聚合；和相关性标注及联合 RAG 的相关性作对照。单样本生成打分不等观测文档真伪，对多跳互补证据或共同误导文本的边际贡献也不可识别。仅报告。

### [VALOR-EVAL](https://arxiv.org/html/2404.13874v1)

§§3–5/Figs. 2–3、Tables 3–6 按对象存在、属性、关系识别错误，并分开 coverage/faithfulness；人工基准上的 GPT-4 评判相关性与更稀有共现的挑样口径可帮助发现只少描述而“少幻觉”，不能代表任意图像真实概率。仅报告。

### [IBProtector](https://arxiv.org/html/2404.13968v1)

正文章节的防守提议是在调用模型前保留关闭权限或风险数据的独立输入层，将任务信息保留与滤除无关干扰的目标分别验证。所测源模型、轻量训练读口和安全/可用性 benchmark 只证明受限的经验取舍；不能把压缩较短等同保密、不可绕过或不改变用户需求。不记录操作性攻击。仅报告。

### [Infusion](https://arxiv.org/html/2404.14007v1)

§§3–5/Figs. 1–3 分开新概念过拟合已有背景与原模型无关概念退化；对称比较 latent Fisher 散度与定制分布代理、少量参数调节和作者任务评价。参数体积与 embedding 指标不涵盖生成调用、原概念质量和人工验收，不能单从较少训练参数推出更便宜或隔离。仅报告。

### [MIGRES](https://arxiv.org/html/2404.14043v1)

§§2–4/Fig. 1、Tables 1–7 区分已找到证据、缺失信息和下一检索，句级压缩后再用 residual query；作者还单独报告调用量及没有检到时使用模型自生成的对照。后者不能进入来源证据、亦不保证知道何时停止，在新域或真实噪声须重测。仅报告。

### [Phi-3 Technical Report](https://arxiv.org/html/2404.14219v1)

[4 月 23 日 Microsoft 公告](https://azure.microsoft.com/en-us/blog/introducing-phi-3-redefining-whats-possible-with-slms/)仅明确交付 3.8B instruct 的 4K、128K 两版。v1 `Model`/`Training`/Fig. 1：长上下文另用 LongRoPE，公开的是过滤 web 和 synthetic data 的总体配方与 3.3T token 披露，缺少能够独立支持归因或完全重训的材料。手机例是 A16 上 4-bit 模型的作者演示，不从此推断一般硬件、真正 128K 负载/任务和 SLO；small/medium 介绍不是本日可下载。只计一个家族，不把提交时间或之后 v2/v3 当成本日结果。

### [Detecting and Mitigating Hallucination via Fine-Grained AI Feedback](https://arxiv.org/html/2404.14233v1)

§3 Figs. 2–3 先标句级视觉主张并以少量反馈训练 detector，再用重写构造偏好对；§4 Tables 1–4 分别测图文检测和模型输出质量，不能用同类评分器上的降分代替独立人工视觉真值或所有语义都保持。仅报告。

### [Preference Fine-Tuning Should Leverage Suboptimal, On-Policy Data](https://arxiv.org/html/2404.14367v1)

Tables 1–2 与 synthetic/AlpacaFarm Figs. 4–9、Table 3 区分 on-policy refresh、样本复用与负梯度，不把算法名称唯一归因；初始策略和奖励最优段的布局改变更新收益，Mode Length 有不明显或反侧。额外采样、judge、实际 wall clock 与 reward 函数一并度量，未推出所有线上偏好优化最优。仅报告。

### [A Multimodal Automated Interpretability Agent (MAIA)](https://arxiv.org/html/2404.14394v1)

§§3–4/Figs. 1、3–7 允许解释系统用受限接口提出并验证激活假说；合成已知 neuron 和自然模型例子分开，预测评估与 2AFC 说明对某些可见特征解释更有预测力。生成出来的例子不保证具备所说因子，闭环共享表征也非真正的独立因果验证，执行更没有自动权限。仅报告。

### [SEED-X](https://arxiv.org/html/2404.14396v1)

§3/Figs. 3–4 由连续 ViT 特征表征多尺寸图像，文字预测和视觉特征回归分工；de-tokenizer 先学按语义恢复，再可读取额外条件图像以留编辑细节。§4/Tables 2–3 只支持所测 multimodal 任务，条件图的细节保留不等可逆 codec 或任意空间精度。[项目记录](https://github.com/AILab-CVC/SEED-X)分别标 4 月 22 日 demo、4 月 27 日权重、5 月 2 日训练代码；正文的本窗日期不授权这些 artifact 同日。仅报告。

### [RTP-LX](https://arxiv.org/html/2404.14397v1)

§§3–7/Figs. 1–3 分开词表过滤代理、人工多语言标注与 judge 一致性；语言/危害类别较弱时不能将另一语种的阈值直接搬过来。样本只代表所测标签协议，翻译和词表没有被证明等价于语言使用人口，不披露有害示例或绕过方法。仅报告。

### [SpaceByte](https://arxiv.org/html/2404.14408v1)

`Global Block Insertion Rule`/Figs. 1–3：局部块消费每个 UTF-8 byte，昂贵全局块只在由已见字节决定的 spacelike 边界触发，再把更新给后续局部预测；边界不是学习到的词义或外部子词词表。Table 1 与附录 A.1 的近算力配置按 bits-per-byte 与 FLOPs-per-byte 比，覆盖英语、代码和 LaTeX 等作者切片，不等同实际 P95 或任意脚本有效。Ch11 现有 `Dynamic Byte Patch` 已把运行时边界身份、固定规则与自适应边界区分开，并说明较少全局步数不自动提高吞吐；不重复写入。

### [AWQ v3](https://arxiv.org/html/2306.00978v3)

本窗 Replacement 为 v3，4 月 23 日晚 UTC 的 v4 提交不是这次公告。v3 §§3–5、Fig. 3–4/Tables 4–5 扩充激活重要通道的权重量化、RTX 4090 的瓶颈切片、ARM NEON packing 与更多模型实验；显著性基于 activation 并通过 scale 保护，不等实际混合精度保存某个固定百分比权重。TinyChat 的编排和 packing 使结果依赖具体设备、精度与 prefill/decode 任务；Ch49 已拥有 AWQ 机制及从权重格式到 kernel 的界，不复用旧数字。

### [Difformer v3](https://arxiv.org/html/2212.09412v3)

本窗为 v3，§3 Figs. 1–2/Table 1–2 区分 embedding 非均匀性与噪声重标定，§4 Tables 5–7 明示 raw WMT 与 distilled WMT 的不同对照及 anchor/noise 消融；用 BLEU 比不同蒸馏条件不能隔离非自回归方案，采样步数也不等墙钟。只审修订边界，不重记方法首公开。

### [LLM-State v2](https://arxiv.org/html/2311.17406v2)

§§III–V/Figs. 3–5/Tables I–III 相对 v1 增方法细节、失败更正的例子及具身评估说明：开放词表的预测/期望状态用于比较动作效果；真实观测与它不符时重新估计并重规划，不把语言状态当传感事实。VirtualHome 与有限实机效果不支持通用机器人控制。仅报告。

### [Peekaboo v2](https://arxiv.org/html/2312.07509v2)

§5/Tables 1–2/Fig. 4 为不同视频生成底座各评 mask 布局/动作的一致及可见质量，修订版让对照与不同 attention 路径消融可分别读。项目的零训练称谓不等零预处理和零推理延迟，AP/覆盖等不能替长程真实动力学或用户满意度。仅报告修订。

### [PiCO v2](https://arxiv.org/html/2402.01830v2)

v2 Figs. 2–5/Tables 1–2 明列 preference gap、数据比例、评审模型数量与一致性优化消融；同一个训练池的多个评审不是独立人口，排名一致性也不等人类偏好正确性。限定 Chatbot Arena、MT-Bench、AlpacaEval 的重排/评估，不能将共识直接授权给生产审核。仅报告。

### [VidProM v2](https://arxiv.org/html/2403.06098v2)

v2 §4、附录 A/B、Figs. 2–5/Tables 1–3 补齐已收用户文本的语义去重与公共 caption/train 资料之间的分布差异；阈值/embedding 会令“unique”依赖作者规则，四种生成器产出不是独立真实视频。不能由规模与 prompt 来源推真实可执行、可授权或部署泛化。仅报告。

### [Implicit and Explicit Language Guidance v2](https://arxiv.org/html/2404.07600v2)

v2 §IV Tables III–VIII 的深度估计/分割对照拆开隐式 adapter、显式文字和位置/query 超参；基于扩散中间特征的 readout 并不是生成轨迹本身改善。比较绑定作者的数据与实现，额外调参和现有底座不能混成单一分支归因。仅报告。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。未重跑作者实验或安装模型。

- [SuRe 精确 v1](https://arxiv.org/html/2404.13081v1)在当窗公告，但同名同作者[会议正文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/428ceef2cd8a53add7213e04d1746479-Abstract-Conference.html)与更早日期线索使首公开归属未闭；未恢复带早期公开权限/日期的同稿原件。只隔离首公开判断和已有证据，不计候选、Books、零命中；以同稿带日期的官方索引或历史可访问正文定点重开。
- [OpenELM](https://machinelearning.apple.com/research/openelm)：Apple 目录只有月份，[1.1B 初次仓库 commit](https://huggingface.co/apple/OpenELM-1_1B-Instruct/commit/b418636ef60dc581eefc34e0c7f803b6dd1294e3)时间字段不证明公开可下载，CoreNet 最早定位 4 月 23 日 23:07 UTC（BJT 次晨）；精确论文未在本窗榜。缺少比本窗截止前更早的可证公开正文/资产原件，目前不计入本窗；定点以同版官方公告或可证权限状态的归档复开。若确认只是 BJT 4 月 24 日，则由其真实归属日处理。
- DeepSeek、Moonshot、Z.ai、Seed、Baidu ERNIE、MiniMax 的历史目录缺口详见 §2；保存已核项目，只有取回相应 4 月 23 日官方日志或等价存档才重开对应来源。腾讯按授权暂停，只有解除暂停才恢复其覆盖；以上不作零命中证据。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

复核 arXiv 原榜三组和相邻发布、全部候选证据与逆向抽检；按实际证明范围分开 OpenAI 的早摘要、项目访问契约及正文，限定 Phi-3 本窗型号、CyberSecEval 防守指标与 AWQ 精确 v3 的评价差额。SuRe 因较早会议同稿线索隔离，不凭二手回帖赋日；OpenELM 的本窗证据不足，不借后日公告前移。Hyper-SD 只吸收局部到整段的蒸馏课程，主会话写入 Ch24 后由报告作者独立读回实际段落、相邻机制及精确原文，未把少步成绩当成原轨迹无损；通过。
