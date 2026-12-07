# Daily Research — 2025-11-13

**规范：** V3
**窗口：** 2025-11-12T09:00:00+08:00 ～ 2025-11-13T09:00:00+08:00
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-06T01:49:27+08:00
**窗口说明：** 用户明确授权保留原候选日期、评分、窗口与连续原§4，仅补2025已有Daily来源遗漏；原完成不是本轮验收。
**补充窗口：** 2025-11-12 ～ 2025-11-12
**冻结候选日期：** [本日报原档案](../_sources/daily-20251113/baseline-before-supplement-20261014.md)

**验收范围：** 143 项当窗候选（含两项仅保留准入）。授权范围已独立验收；BACL、FaithAct 按要求跳过，未验收、不入书。AlphaResearch 首公开未证，作为外部保留项，不计候选。详见 §5–6。

## 1. 结论

共 **143 项当窗候选**，其中 **45 项**已有 Books 整合、2 项按要求跳过。最后补入的 4 项均只保留在日报：两项检验扩散引导的质量与额外成本，一项比较多语言注意力头干预，另一项给出带噪标签下两阶段熵训练的反例。细节见 §3–4。

## 2. 来源覆盖

本次仅补查北京时间 2025-11-12。实际查询、分页与响应见[当日来源原件](../_sources/daily-20251113/SUP_SOURCE_SCREEN_20261014.md)和[最新补查记录](../_sources/daily-20251113/REPAIR_20261105.md#129-总分类官方快照补齐公告与定点停点)。表中「已检查」只覆盖记录的入口与范围。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 本轮Research403非目录；新RSS exit0/200/785022B完整XML1288item，只取Nov11–13邻接8字段。Nov12 release/Addendum同事件去重，Neuro retail既核EX；NYT隐私原说明/Q&A由Dalton§7必要核，未来加密/检测不是已交付。Nov13developers/groups/Philips/sparsecircuits仅窗后日期 | 已检查 | RSS/当前页只是现存可复查范围，不保证历史删改/全部research。无整1288AB或新版card回填 |
| SRC-ANTHROPIC | 本轮Research200/283753B结构化Next/RSC原post对象；Dalton独立176unique slugs，Nov5对象为25/24/21、Fetch12T18:19Z、Nov4deprecation；真实Fetch精确BJTNov13仍旧冻结行 | 已检查 | 首屏10个2026条不是历史目录；只已得数组，未证历史删除无遗漏 |
| SRC-GOOGLE-AI | 旧DeepMind/blog及Research Nov2025有限字段、Nov12 JAX具体EX复用。本次Pubs真实`category=2025&search=language%20model`及本日JS/data-page三页15/15/7、lastpage3，37行35题；33窗前最低core（26精确arXiv＋4别名＋2medical＋Outgoing官方ACL Nov9）及remote/single-cell两具体关闭，sole R23/R31核 | 已检查 | 仅该年主题现存有限目录及具名原文；不授全站/历史删改无遗漏，不把37导航行当Nov12新家族 |
| SRC-META-AI | 新Researchconnecttimeout/0B；本轮真实global_search/?page=5，2940混类库存中的publication Nov19SAM3/Nov18Souper/Nov11CAT/Nov10ASR→Oct19目标字段actual读 | 已检查 | 该publication切片无Nov12保留条目，不授2940全研究/历史未删，CAT目录日不赋paperfirst |
| SRC-QWEN | 新旧站200/17307B五卡至Sep23及redirect提示；新qwen.ai/research200/94344B只Qwen shell | 受阻 | Nov12动态历史段未恢复；停止空字段路径，无可核原新事件，不称0发布 |
| SRC-DEEPSEEK | 新updates200/48079B的Dec1→Sep29边界；Dalton§11本轮独立首页Research更多实际进入/news/，十Research索引Nov27MathV2→Nov1LPLB→Oct21OCR/May14及五动态日期，两个全部按钮stop | 已检查 | 只真实有限索引/changelog，不授wholehistory/paperfirst；旧news转API失败不投本次 |
| SRC-MOONSHOT | 新Kimi200/13388B完整26datedtitle，Nov7/6→更早边界，未发现具名Nov12新事件，无特定artifact触发，不扩全org | 已检查 | 现存目录不保证删改历史，没有把26变全文池 |
| SRC-TENCENT-HUNYUAN | 本日homepage→blog/api JS，实际POST `api.hunyuan.tencent.com/api/blog/publicList`，精确`accept-language:zh`、pageNum1/pageSize100/renderType0，HTTP200/code0/list13=total13且全zh，三个实际日期字段均2026，停止page2；sole R16核 | 受阻 | 当前中文All已实际读，不再只是empty UI；仍缺2025历史Research段，不由13个2026条目证明Nov12零研究 |
| SRC-ZAI | 新p1 HTTP200/882667B但exit28 partial；新p2 exit0/200/1397454B可见累计18dated卡到Dec9/8/7且“没有更多”，本轮停止p3 | 受阻 | 当前有限目录不足恢复Nov12历史，不授allCMS解析/永久无材料；不沿其他日partial状态 |
| SRC-BYTEDANCE-SEED | 本轮原SDK/api/get_article_list_v2，真实type1/2、2025、count20、token0/20、orderdesc、US header；18/18/20/18条，正确ArticleSubContentEn.Title/ArticleType/Pin/PublishDate。p0非pin到Oct22/23→June，p20到June/更早，停止40；Dalton§9字段已过 | 已检查 | has_more仍true，非全库耗尽；PublishDate为目录角色非paperfirst，futurepin独立，无Nov12非pin保留 |
| SRC-BAIDU-ERNIE | 新1/2十条＋2/2六条真实title/date，Nov21→Nov11/7→June；只本窗邻接未见Nov12保留，停止2/2，不重Thinking旧core | 已检查 | 有限现存两页，不保历史删改；Nov11官事件不搬Nov12 |
| SRC-XIAOMI-MIMO | 新homepage→4752/indexhash→6159/8557；8datedPaper（2025May12/June4/Sep19/Oct21及2026四条）；真实Blog15无date，More仅8+7折叠staticarray，全15元字段已取得并解析 | 受阻 | More数据不再未读；Blog本窗历史日字段仍未恢复，不能Paper日/版本名授全Blog窗外或完整覆盖。不读15全文 |
| SRC-MINIMAX | 新EN12/CN13逐title/date，语言/2026差额分责，Dec23→Oct27有限边界；独立AgentTech200/231597B当前3条2026Sep19/22/Oct8，实际stop | 已检查 | 仅现存目录；Agent2025历史未恢复，不说无触发就漏Daily入口或2025不存在 |
| SRC-ARXIV | 四组主题查询 114/90/35/57 条各至 next=null，去重 240 DOI，先前相关题摘与审阅不重做。复用历史分类快照，再用[当日 cs/new 总分类官方快照](../_sources/daily-20251113/REPAIR_20261105.md#129-总分类官方快照补齐公告与定点停点)定点核新提交、六条公告与相关标题。总表的 984 条不是审阅队列 | 已检查 | 具名早稿去重见 §5，不记无遗漏或零发布；不使用 catchup |
| SRC-OPENREVIEW | 08522精确note `1ey4WXP0d4`旧有效challenge/API2 403保留；新增具名GDT `cuFEpr3UU5`、DynaAct `R24ZqNwoDz`及Twist `mXjZxmb8im`正常forum请求均HTTP200/4787B验证页，非取得note/date。当前官方PDF/题名只恢复身份/core，未将accepted/相对搜索日期授public | 受阻 | FedRW07505另由原repo→NeurIPS117040取得同title/core及cy6MGBwToV，正常API403/273B、forum验证页200/4787B；九-v-四作者不当同版。缺具体公开history/原note字段，正常可访问原页或dated同core原稿到达才定点恢复。不绕验证、不扩全会议；不把这些缺口称0论文 |
| 表外：[JAX-Privacy](https://research.google/blog/differentially-private-machine-learning-at-scale-with-jax-privacy/) | 原Nov12Blog必要四域与旧tag/release采用命题匹配，Dalton§5承旧Ohm7具体贡献EX | 已检查 | 不称July已有auditing/完整高层DP-FTRL、不核全部源码，非SRC-JAX runtime常规扫描 |
| 表外：[Hazy具名Blog](https://hazyresearch.stanford.edu/) | 只HipKittensNov11同最低coreO已§2过，IPWNov11官Blog/原link同07885/最低测量coreO已§15过 | 已检查 | 原日期无需TZ秒；不扩Blog整库/全篇diff、作者实验不授普遍性能 |

其他按需清单没有本次已发现正式批次、新评测轮次或runtime/protocol语义release触发，未扫描Weekly；OpenReview是真发生的具名必要触发而不是推荐/全会论文扫描。有限入口停止或缺必要字段明确分开，未把普通未读AB/core转外部hold。出处与有限原日证见[日期包](../_sources/daily-20251113/SUP_DATE_20261014.md)。
## 3. 候选与判断

原 Fetch 整行按授权冻结；补充窗仍是北京时间 11 月 12 日。原 132 行不变，表末增列经 R58 贡献筛选及本次公告日、身份和评分独立复核的 8 项。候选进入表格不等于必要证据完成，也不证明全网首次公开；具名早稿和跨日线索另见 §5。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Project Fetch: Can Claude train a robot dog?](https://www.anthropic.com/research/project-fetch-robot-dog) | 2025-11-13T02:19:00+08:00 | 硬件接入uplift与自主任务未完成并存，要求分开接入/辅助/自主能力验收；1+2+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)的Evaluation ladder及真实机器人结果绑定项；非作者独立核具体论点通过，无需写书 |
| [LLM Optimization Unlocks Real-Time Pairwise Reranking](https://arxiv.org/abs/2511.07555v1) | 2025-11-12 | 组合重排优化改变指定语料的质量/成本取舍；1+2+2=5 | 标准完成 | 仅报告：配置叠加/质量下降的局部测量不独自改变长期机制 |
| [Procedural Knowledge Improves Agentic LLM Workflows](https://arxiv.org/abs/2511.07568v1) | 2025-11-12 | 外部过程知识与模型规模、执行脚手架须分别验收；1+2+2=5 | 深入完成 | 整合：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md) P3已真实SAVE/完整自读，同sole R24实际POST通过 |
| [SCALAR: Benchmarking SAE Interaction Sparsity in Toy LLMs](https://arxiv.org/abs/2511.07572v1) | 2025-11-12 | 跨层交互稀疏与absolute/relative分母可能竞争；2+1+2=5 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) P2已真实SAVE/完整自读，同sole R24实际POST通过 |
| [Think Before You Retrieve: Learning Test-Time Adaptive Search with Small Language Models](https://arxiv.org/abs/2511.07581v1) | 2025-11-12 | 轨迹监督与检索反馈形成可训练检索策略；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) Agentic Retrieval及Query/Compression/Stopping；sole R15通过，无写入 |
| [LLM Output Drift: Cross-Provider Validation & Mitigation for Financial Workflows](https://arxiv.org/abs/2511.07585v1) | 2025-11-12 | T0/seed不等字节与任务不变量可复现；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md) Random seed与确定性边界；sole R6通过，无写入 |
| [Private-RAG: Answering Multiple Queries with LLMs while Keeping Your Data Private](https://arxiv.org/abs/2511.07637v1) | 2025-11-12 | 持续RAG按document暴露与选择/回答分别计费；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) P1已真实SAVE/完整自读，同sole R24实际POST通过 |
| [ResearchRubrics: A Benchmark of Prompts and Rubrics For Evaluating Deep Research Agents](https://arxiv.org/abs/2511.07685v1) | 2025-11-12 | rubric语义与partial映射影响judge一致性；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) EvalSpec/criterion与response/judge校准；sole R15通过，无写入 |
| [Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism](https://arxiv.org/abs/2511.07776v1) | 2025-11-12 | 显式routing/memory/symbolic shape暴露动态执行率；2+1+2=5 | 深入完成 | 整合：INFER-TENSORRT-LLM [实际Books](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，首计算图段后/primitive段前的两段；P9原PRE/精确授权/真实SAVE及完整自读后，same sole R40实际磁盘POST通过。 |
| [Parallel Sampling via Autospeculation](https://arxiv.org/abs/2511.07869v1) | 2025-11-12 | 同any-order oracle的整序列拒绝采样改变并行轮次；2+2+2=6 | 深入完成 | 整合：INFER-SPECULATIVE-DECODING [实际Books](../../../../books/part-05-inference-system/48-speculative-decoding.md)，完整规则rollback段后/完整processor段前的两段；P8原PRE/精确授权/真实SAVE及完整自读后，same sole R40实际磁盘POST通过。 |
| [Dynamic Sparsity: Challenging Common Sparsity Assumptions for Learning World Models in Robotic Reinforcement Learning Benchmarks](https://arxiv.org/abs/2511.08086v1) | 2025-11-12 | 局部state-dependent稀疏不等全局dynamics稀疏；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS [实际Books](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，完整contact段后/codec时间几何前的两段；P7原PRE/精确授权/真实SAVE及完整自读后，same sole R40实际磁盘POST通过。 |
| [Multimodal LLMs Do Not Compose Skills Optimally Across Modalities](https://arxiv.org/abs/2511.08113v1) | 2025-11-12 | 同模型单项技能不保证跨模态直接组合；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) native/cascade/人工GT三信息合同；sole R34通过，无写入 |
| [Stress Testing Factual Consistency Metrics for Long-Document Summarization](https://arxiv.org/abs/2511.07689v1) | 2025-11-12 | 扰动、证据检索及聚合窗口影响factuality分数；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) CleanTwin保义/窗口与scorer身份；sole R34通过，无写入 |
| [CAPO: Confidence Aware Preference Optimization Learning for Multilingual Preferences](https://arxiv.org/abs/2511.07691v1) | 2025-11-12 | confidence缩放偏好目标及其单调解释须分开；2+1+2=5 | 争议 | 暂缓：中心confidence单调解释待公式/实现澄清，不正面采用 |
| [ViPRA: Video Prediction for Robot Actions](https://arxiv.org/abs/2511.07732v1) | 2025-11-12 | 视频预训与真实动作适配、未来预测目标分责；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-facing-representation-也是-gradient-authority-boundary)；视频预训、真实动作适配与任务闭环分开验。独立复核通过。 |
| [SpeechJudge: Towards Human-Level Judgment for Speech Naturalness](https://arxiv.org/abs/2511.07931v1) | 2025-11-12 | 自然度偏好人口、judge训练与多票预算须绑定；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) EvalSpec/筛选人口与Rater聚合；sole R34通过，无写入 |
| [SALT: Steering Activations towards Leakage-free Thinking in Chain of Thought](https://arxiv.org/abs/2511.07772v1) | 2025-11-12 | final拒答不代表trace保密，steering需独立效用验；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) Hidden Reasoning Trace与独立效用验；sole R20通过，无写入 |
| [LoopLLM: Transferable Energy-Latency Attacks in LLMs via Repetitive Generation](https://arxiv.org/abs/2511.07876v1) | 2025-11-12 | 正常输入也可诱导输出重复，内容过滤不拥有工作预算；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) Availability/外部预算与停止权；sole R20通过，无写入 |
| [Investigating CoT Monitorability in Large Reasoning Models](https://arxiv.org/abs/2511.08525v1) | 2025-11-12 | verbalization与monitor的联合误差不能由边际率产品代替；2+2+2=6 | 争议 | 暂缓：边际产品不识别联合FN/FP，需逐case联合分母/split重算 |
| [How Brittle is Agent Safety? Rethinking Agent Risk under Intent Concealment and Task Complexity](https://arxiv.org/abs/2511.08487v1) | 2025-11-12 | 拒绝、能力阻断、阶段推进与真实effect不是同指标；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) Containment阶段人口/拒绝与effect分责；sole R20通过，无写入 |
| [A Self-Improving Architecture for Dynamic Safety in Large Language Models](https://arxiv.org/abs/2511.07645v1) | 2025-11-12 | 在线防线执行、后台policy提案与冻结验收分责；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)；保护前台执行与事后修订的分权边界，独立复核通过。 |
| [Patching LLM Like Software: A Lightweight Method for Improving Safety Policy in Large Language Models](https://arxiv.org/abs/2511.08484v1) | 2025-11-12 | 可撤销prefix安全资产与teacher/兼容组合成本分责；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)；局部适配不替代合法输入、旧能力和新场景回归，独立复核通过。 |
| [Sharp Eyes and Memory for VideoLLMs: Information-Aware Visual Token Pruning for Efficient and Reliable VideoLLM Reasoning](https://arxiv.org/abs/2511.08003v1) | 2025-11-12 | 视觉token与后层KV的两级自适应预算须联验质量；2+1+2=5 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)；区分前置视觉 token 与后置 KV 裁剪；预审和写后复核通过。 |
| [Revisiting NLI: Towards Cost-Effective and Human-Aligned Metrics for Evaluating LLMs in Question Answering](https://arxiv.org/abs/2511.07659v1) | 2025-11-12 | 轻NLI/lexical judge与大judge在同人口协议中比较；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已说明轻量评分与有标签校准，R137 通过 |
| [From Experience to Strategy: Empowering LLM Agents with Trainable Graph Memory](https://arxiv.org/abs/2511.07800v1) | 2025-11-12 | 轨迹图与可训练meta权重回灌显式记忆；2+2+2=6 | 深入完成 | 整合：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)；区分图权更新和后续模型训练；预审和写后复核通过。 |
| [Breaking the Adversarial Robustness-Performance Trade-off in Text Classification via Manifold Purification](https://arxiv.org/abs/2511.07888v1) | 2025-11-12 | 干净embedding密度与geodesic净化改变鲁棒/效用取舍；2+1+2=5 | 深入完成 | 仅报告：表示几何诊断只提供受限分类证据，不证明通用修正或语义保持；独立复核通过。 |
| [Last Layer Logits to Logic: Empowering LLMs with Logic-Consistent Structured Knowledge Reasoning](https://arxiv.org/abs/2511.07910v1) | 2025-11-12 | logits约束消费移到decode而非只改prompt workflow；2+1+2=5 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md)；实例只展示规则支持、语义排序与内容验收为何要区分；修后独立复核通过。 |
| [Unified Work Embeddings: Contrastive Learning of a Bidirectional Multi-task Ranker](https://arxiv.org/abs/2511.07969v1) | 2025-11-12 | many-to-many对比目标与soft late interaction的ranker取舍；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)；多正例监督与线上的 token 匹配成本分开；独立复核通过。 |
| [NOTAM-Evolve: A Knowledge-Guided Self-Evolving Optimization Framework with LLMs for NOTAM Interpretation](https://arxiv.org/abs/2511.07982v1) | 2025-11-12 | label驱动解释训练与error curriculum，非无标签自证；2+1+2=5 | 标准完成 | 已有覆盖：TRAIN-SFT [实际owner](../../../../books/part-04-training-system/29-sft.md)的可信标签/过滤偏差、当前错例与heldout/全预算分责；same sole R49必要/具体NC通过，不写Books/注。 |
| [Self-Correction Distillation for Structured Data Question Answering](https://arxiv.org/abs/2511.07998v1) | 2025-11-12 | query generation与error correction分阶段蒸馏；2+1+2=5 | 深入完成 | 整合：TRAIN-SFT [实际Books](../../../../books/part-04-training-system/29-sft.md)，OpenMobile后/TILDE前的两段；P6原PRE/精确授权/真实SAVE及完整自读后，same sole R40实际磁盘POST通过。 |
| [HyCoRA: Hyper-Contrastive Role-Adaptive Learning for Role-Playing](https://arxiv.org/abs/2511.08017v1) | 2025-11-12 | role特定hyper参数与共享LoRA的隔离取舍；2+1+2=5 | 深入完成 | 整合：TRAIN-LORA [实际Books](../../../../books/part-04-training-system/30-lora.md)，TC-LoRA后/非线性增量前的两段；P5原PRE/精确授权/真实SAVE及完整自读后，same sole R40实际磁盘POST通过。 |
| [Quantification and object perception in Multimodal Large Language Models and human linguistic cognition](https://arxiv.org/abs/2511.08126v1) | 2025-11-12 | 数量任务正确不自动等人类quantifier语义一致；2+1+2=5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [实际owner](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的真实量/外部表示/自报、人口及Unknown与scorer身份分责；same sole R49必要/具体NC通过，不写Books/注。 |
| [Sentence-Anchored Gist Compression for Long-Context LLMs](https://arxiv.org/abs/2511.08128v1) | 2025-11-12 | sentence锚定的learned gist改变长上下文压缩接口；2+1+2=5 | 深入完成 | 整合：MODEL-LONG-CONTEXT [实际Books](../../../../books/part-02-model/22-long-context.md)；P11原两完整段/独立marker/本人整注经R41全文PRE、精确授权后真实SAVE/fullselfread，same sole R46实际磁盘POST通过，不重存。 |
| [On the Interplay between Positional Encodings, Morphological Complexity, and Word Order Flexibility](https://arxiv.org/abs/2511.08139v1) | 2025-11-12 | PE选型不能只由形态复杂或词序proxy决定；2+1+2=5 | 深入完成 | 整合：MODEL-POSITION-ENCODING [实际Books](../../../../books/part-02-model/13-position-encoding.md)；P10原两完整段/独立marker/本人整注经R41全文PRE、精确授权后真实SAVE/fullselfread，same sole R46实际磁盘POST通过，不重存。 |
| [Relation as a Prior: A Novel Paradigm for LLM-based Document-level Relation Extraction](https://arxiv.org/abs/2511.08143v1) | 2025-11-12 | 先筛entity pair再按relation条件抽取的顺序取舍；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)relation先验/端点候选与joint原文支持、合并数量-v-真实召回；same sole R91具体NC通过。 |
| [Still Not There: Can LLMs Outperform Smaller Task-Specific Seq2Seq Models on the Poetry-to-Prose Conversion Task?](https://arxiv.org/abs/2511.08145v1) | 2025-11-12 | 通用LLM与任务特定小模型转换pipeline的受限反证；2+1+2=5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [实际owner](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的通用/专用baseline、训练史/适配预算与人工/自动scorer分责；same sole R52必要/具体NC通过，不写Books/注。 |
| [Do Syntactic Categories Help in Developmentally Motivated Curriculum Learning for Language Models?](https://arxiv.org/abs/2511.08199v1) | 2025-11-12 | curriculum顺序与数据子集质量的收益须分开归因；2+1+2=5 | 标准完成 | 已有覆盖：TRAIN-DATA [实际owner](../../../../books/part-04-training-system/27-data.md)的同pool随机序与筛子集/曝光/pacing预算分责；same sole R42具体NC通过，不写Books/注。 |
| [Benchmarking Educational LLMs with Analytics: A Case Study on Gender Bias in Feedback](https://arxiv.org/abs/2511.08225v1) | 2025-11-12 | 隐式text swap与显式author cue的方向/人口分责；2+2+2=6 | 争议 | 暂缓：配对observed与跨essay重分null不识别gender效应；需paired lineage/null及自然波动重算 |
| [Automatic Paper Reviewing with Heterogeneous Graph Reasoning over LLM-Simulated Reviewer-Author Debates](https://arxiv.org/abs/2511.08317v1) | 2025-11-12 | 模拟debate typed graph到GNN的聚合替代接口；2+1+2=5 | 争议 | 暂缓：同人口accuracy/macro recall不相容；需confusion matrix/metric/split及重算 |
| [Adaptive Multi-Agent Response Refinement in Conversational Systems](https://arxiv.org/abs/2511.08319v1) | 2025-11-12 | 按query选派及合并多agent反馈而非固定序列；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md)；按请求选择审改角色与次序；不授事实正确、最优或净省成本；独立复核通过。 |
| [AgentPRM: Process Reward Models for LLM Agents via Step-Wise Promise and Progress](https://arxiv.org/abs/2511.08325v1) | 2025-11-12 | promise/progress过程reward与TD/GAE搜索反馈分责；2+2+2=6 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)；区分训练评分、搜索取分与终步奖励；预审和写后复核通过。 |
| [DPRM: A Dual Implicit Process Reward Model in Multi-Hop Question Answering](https://arxiv.org/abs/2511.08364v1) | 2025-11-12 | 文字CoT与KG双implicit过程reward的一致性约束；2+1+2=5 | 深入完成 | 仅报告：保留图路径与文本两份评分器的实验；不采未证的步级奖励解释；独立复核通过。 |
| [PCRLLM: Proof-Carrying Reasoning with Large Language Models under Stepwise Logical Constraints](https://arxiv.org/abs/2511.08392v1) | 2025-11-12 | 逐步premise/rule/conclusion合同与语义映射分责；2+2+2=6 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING [实际owner](../../../../books/part-07-agent/78-tool-calling.md)的premise来源、形式checker与NL语义映射、TypedClaim证据权限；same sole R42具体NC通过，不写Books/注。 |
| [Interaction Dynamics as a Reward Signal for LLMs](https://arxiv.org/abs/2511.08394v1) | 2025-11-12 | 交互几何reward与正文信息/隐私权限须分账；2+2+2=6 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [实际owner](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的整conversation满意proxy、selfreport/行为/outcome与信息权限、量尺/用户聚类分责；same sole R42具体NC通过，不写Books/注。 |
| [SPEAR-MM: Selective Parameter Evaluation and Restoration via Model Merging for Efficient Financial LLM Adaptation](https://arxiv.org/abs/2511.08500v1) | 2025-11-12 | 按layer影响选择冻结/恢复以平衡适配和能力保留；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)posthoc task-vector/模块组合与新artifact新旧回归；same sole R91具体NC通过。 |
| [Structured RAG for Answering Aggregative Questions](https://arxiv.org/abs/2511.08505v1) | 2025-11-12 | 全库聚合问题挑战少数top-k证据覆盖假设；2+1+2=5 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) StructuredRetrieval后/原生多表前；P16原稿实际SAVE/fullselfread，同sole R102实际磁盘POST通过。 |
| [Moral Susceptibility and Robustness under Persona Role-Play in Large Language Models](https://arxiv.org/abs/2511.08565v1) | 2025-11-12 | persona内外variance与scale/family归因须分开；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [实际owner](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的selfreport-v-behavior、within/between变异与归一量尺/重复分责；same sole R49必要/具体NC通过，不写Books/注。 |
| [Think-at-Hard: Dynamic Looped Transformers for Improved Reasoning](https://arxiv.org/abs/2511.08577v1) | 2025-11-12 | latent overthinking可翻错，动态层循环按难度分配；2+1+2=5 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md)完整ARLoop后/Normalization前；P19原稿实际SAVE/fullselfread，同sole R102实际磁盘POST通过，停止监督recipe仍隔离。 |
| [Training Language Models to Explain Their Own Computations](https://arxiv.org/abs/2511.08579v1) | 2025-11-12 | 解释文字与privileged internal标签的消费权限分责；2+2+2=6 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)activation读出/标签、输入旁路与原行为分责；sole R103具体NC通过，无写入。 |
| [UniFormer: Unified and Efficient Transformer for Reasoning Across General and Custom Computing](https://arxiv.org/abs/2511.08135v1) | 2025-11-12 | block-local/global-linear架构与GPU/FPGA映射共同设计；2+1+2=5 | 标准完成 | 已有覆盖：MODEL-SELF-ATTENTION [实际owner](../../../../books/part-02-model/14-self-attention.md)的已归一互补读取与原dense无损、support/训练及完整kernel费用分责；same sole R60必要/具体NC通过，不写Books/注。 |
| [ProbSelect: Stochastic Client Selection for GPU-Accelerated Compute Devices in the 3D Continuum](https://arxiv.org/abs/2511.08147v1) | 2025-11-12 | GPU训练client的概率预测与SLO placement误差分责；2+1+2=5 | 标准完成 | 已有覆盖：PLATFORM-GPU-SCHEDULER [实际owner](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md)的概率soft选择与硬可行性、校准profile/漂移及完整执行费用分责；same sole R57必要/具体NC通过，不写Books/注。 |
| [LOw-cOst yet High-Performant Sparse Matrix-Matrix Multiplication on Arm SME Architectures](https://arxiv.org/abs/2511.08158v1) | 2025-11-12 | CSR/BCSR与NEON/SME执行格式及双层并行取舍；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)完整SME后/ANN-SNN前；P17原稿实际SAVE/fullselfread，同sole R102实际磁盘POST通过。 |
| [FractalCloud: A Fractal-Inspired Architecture for Efficient Large-Scale Point Cloud Processing](https://arxiv.org/abs/2511.07665v1) | 2025-11-12 | point模型shape分区与有限片上状态的访存取舍；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) P24原精确授权稿真实SAVE/fullselfread，same sole R127实际磁盘POST通过，不重存。 |
| [PIMfused: Near-Bank DRAM-PIM with Fused-layer Dataflow for CNN Data Transfer Optimization](https://arxiv.org/abs/2511.07985v1) | 2025-11-12 | 近bank fused-layer流与bank并行/跨层依赖取舍；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) P25原精确授权稿真实SAVE/fullselfread，same sole R127实际磁盘POST通过，不重存。 |
| [CO2-Meter: A Comprehensive Carbon Footprint Estimator for LLMs on Edge Devices](https://arxiv.org/abs/2511.08575v1) | 2025-11-12 | prefill/decode运行与embodied carbon的估算边界；2+1+2=5 | 标准完成 | 已有覆盖：PLATFORM-COST [实际owner](../../../../books/part-06-ai-infrastructure/70-cost.md)的分phase/传感边界、预测与实测、面积分摊及同质功能单位/设备寿命；same sole R54必要/具体NC通过，不写Books/注。 |
| [Unifying Model and Layer Fusion for Speech Foundation Models](https://arxiv.org/abs/2511.08389v1) | 2025-11-12 | cross-model/layer融合接口与upstream选择收益分责；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) P26原精确授权稿真实SAVE/fullselfread，same sole R127实际磁盘POST通过，不重存。 |
| [Machine Learning-Guided Memory Optimization for DLRM Inference on Tiered Memory](https://arxiv.org/abs/2511.08568v1) | 2025-11-12 | tiered memory上的DLRM placement与预测收益分责；2+1+2=5 | 深入完成 | 整合：INFER-GPU-MEMORY [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)；P12原两完整段/独立marker/本人整注已R47全文PRE通过，root精确授位后真实SAVE/fullselfread，same sole R61实际磁盘POST通过，不重存。 |
| [Beyond Fact Retrieval: Episodic Memory for RAG with Generative Semantic Workspaces](https://arxiv.org/abs/2511.07587v1) | 2025-11-12 | 带历史role/state与共享时空节点协调的episodic接口；2+2+2=6 | 深入完成 | 整合：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md) P4真实SAVE/完整自读，sole R30实际POST通过 |
| [Probabilities Are All You Need: A Probability-Only Approach to Uncertainty Estimation in Large Language Models](https://arxiv.org/abs/2511.07694v1) | 2025-11-12 | top-K/adaptive-K概率传感的成本与尾部质量取舍；2+1+2=5 | 争议 | 暂缓：R123已核有限beam支集不满足全分布熵下界资格，待支集/质量控制与测量重算；不写书 |
| [Smart but Costly? Benchmarking LLMs on Functional Accuracy and Energy Efficiency](https://arxiv.org/abs/2511.07698v1) | 2025-11-12 | accuracy-energy同人口指标与聚合tradeoff分责；2+1+2=5 | 标准完成 | 已有覆盖：PLATFORM-COST [实际owner](../../../../books/part-06-ai-infrastructure/70-cost.md)的质量/能耗分项、costpoint/功能单位与scorer归一标尺分责；same sole R44具体NC通过，不写Books/注。 |
| [Diffusion Guided Adversarial State Perturbations in Reinforcement Learning](https://arxiv.org/abs/2511.07701v1) | 2025-11-12 | 语义状态威胁集不同于像素范数，扩散扰动需核可行性；2+2+2=6 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#安全评估必须区分偏离日志与违反动力学)区分观测相似、状态可达和实际闭环后果；R36 仅支持有限评价边界。独立复核通过。 |
| [Cross Modal Fine-grained Alignment via Granularity-aware and Region-uncertain Modeling](https://arxiv.org/abs/2511.07710v1) | 2025-11-12 | 多对多region-word/GMM表示改变跨模态对齐目标；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；区分全局对齐、细粒匹配和实际定位；独立复核通过。 |
| [Provable Repair of Deep Neural Network Defects by Preimage Synthesis and Property Refinement](https://arxiv.org/abs/2511.07741v1) | 2025-11-12 | preimage代理box与property refinement的修复边界；2+1+2=5 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)；仅采区分候选修复与指定域验证的防御边界，预审和写后复核通过。 |
| [Beyond Randomness: Understand the Order of the Noise in Diffusion](https://arxiv.org/abs/2511.07756v1) | 2025-11-12 | 初始noise中的语义消除/注入改变生成分支；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；区分换样本与改变源分布；预审和写后复核通过。 |
| [A Historical Interaction-Enhanced Shapley Policy Gradient Algorithm for Multi-Agent Credit Assignment](https://arxiv.org/abs/2511.07778v1) | 2025-11-12 | 历史Shapley估计与global reward的MARL credit取舍；2+1+2=5 | 深入完成 | 整合：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md)，R131 核对实际写入通过，不采用一般 Core 保证 |
| [Semantic-Consistent Bidirectional Contrastive Hashing for Noisy Multi-Label Cross-Modal Retrieval](https://arxiv.org/abs/2511.07780v1) | 2025-11-12 | noisy-label可靠度与soft-pair overlap改变cross-modal hash目标；2+1+2=5 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)；P30；R134 预审与本次写后复核通过。 |
| [Can LLM Agents Really Debate? A Controlled Study of Multi-Agent Debate in Logical Reasoning](https://arxiv.org/abs/2511.07784v1) | 2025-11-12 | 可逐步验真debate分离ensemble、多数压力与独立纠错；2+2+2=6 | 深入完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md) 已区分纠错、从众与共识，R138 通过 |
| [PC-Diffusion: Aligning Diffusion Models with Human Preferences via Preference Classifier](https://arxiv.org/abs/2511.07806v1) | 2025-11-12 | 独立preference classifier与生成模型参数分责；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；P31；R135 预审与本次写后复核通过。 |
| [PRISM: Privacy-preserving Inference System with Homomorphic Encryption and Modular Activation](https://arxiv.org/abs/2511.07807v1) | 2025-11-12 | plaintext特征/客户端激活与密文FC的实际权限边界；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 已说明明文信任边界和协议代价，R139 通过 |
| [Sparse3DPR: Training-Free 3D Hierarchical Scene Parsing and Task-Adaptive Subgraph Reasoning from Sparse RGB Views](https://arxiv.org/abs/2511.07813v1) | 2025-11-12 | plane anchor层级图与query子图的工作集选择；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76「排名次序与分数校准是两种目标」](../../../../books/part-07-agent/76-rag.md#排名次序与分数校准是两种目标)；正文已把查询选种子、按邻接有界展开和读原件分开；平面是这个场景图的几何锚点，不改变三者的责任。两跳仍可能展开大量节点，遮挡区域也不会因进入子图而变成已观测事实；独立复核通过。 |
| [Alignment-Aware Quantization for LLM Safety](https://arxiv.org/abs/2511.07842v1) | 2025-11-12 | 低PPL不保持安全policy，量化须另验alignment；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72「从数据批准到产物发布：安全资格不能沿转换自动继承」](../../../../books/part-06-ai-infrastructure/72-security.md#从数据批准到产物发布安全资格不能沿转换自动继承)；正文要求按实际低位产物独立做安全与效用回归，不能继承全精度通过结果。此处的 W4A4 反例支持 PPL 不能代替行为指标；不同词集的校准配方与单套代理分保留在日报；独立复核通过。 |
| [WaterMod: Modular Token-Rank Partitioning for Probability-Balanced LLM Watermarking](https://arxiv.org/abs/2511.07863v1) | 2025-11-12 | 概率rank-mod/entropy gate的质量与检测null取舍；2+2+2=6 | 标准完成 | 仅报告：[Ch72「先声明归属对象与可见权限，再选择标记载体」](../../../../books/part-06-ai-infrastructure/72-security.md#先声明归属对象与可见权限再选择标记载体)；正文已按可见读出、检测阈值与法证结论分责。按排名分组的局部对照没有验证生产无水印人口的独立命中假设或固定阈值误报，不能增加一条可靠归属规则；保留质量与检出率冲突的案例；独立复核通过。 |
| [SpikCommander: A High-performance Spiking Transformer with Multi-view Learning for Efficient Speech Command Recognition](https://arxiv.org/abs/2511.07883v1) | 2025-11-12 | multi-view spiking时序attention与channel表示取舍；2+1+2=5 | 标准完成 | 仅报告：[Ch14「脉冲与物理介质改变读取约束」](../../../../books/part-02-model/14-self-attention.md#脉冲与物理介质改变读取约束)；正文已有脉冲时间与读出、电能与执行条件的界限。局部窗、全局支路与卷积组合只是语音分类配置，删支同时改变容量，算子能耗估算没有提供新的后端执行证据；独立复核通过。 |
| [From Natural Language to Certified H-infinity Controllers: Integrating LLM Agents with LMI-Based Synthesis](https://arxiv.org/abs/2511.07894v1) | 2025-11-12 | 自然spec、LMI证书与真实controller执行分责；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79「从原始语义到形式对象的边界」](../../../../books/part-07-agent/79-planning.md#从原始语义到形式对象的边界)；正文中可执行形式对象不等于原任务已忠实表达，并要求重核求解后可提交结果。此案例的规格修改与重算遵循同一边界；只核声明的 LMI 性质，仿真触发的超调调整和物理交付不继承证书；独立复核通过。 |
| [SparseRM: A Lightweight Preference Modeling with Sparse Autoencoder](https://arxiv.org/abs/2511.07896v1) | 2025-11-12 | SAE方向投影与轻reward head的偏好读出取舍；2+1+2=5 | 标准完成 | 仅报告：[Ch31「奖励模型的识别边界与读出设计」](../../../../books/part-04-training-system/31-rlhf.md#奖励模型的识别边界与读出设计)；正文已分开内部表示选择、奖励读出头与偏好验收。指定 Gemma 层的 SAE 投影是这条路的局部配置，对照不证明方向语义、跨域校准或更便宜的整链运行，不另立奖励模型类别；独立复核通过。 |
| [Data Descriptions from Large Language Models with Influence Estimation](https://arxiv.org/abs/2511.07897v1) | 2025-11-12 | 数据描述的influence/CLIP选择与下游consumer分责；2+1+2=5 | 标准完成 | 仅报告：[Ch27「以最终参数为目标的 Data Influence 是 Endpoint-relative Attribution」](../../../../books/part-04-training-system/27-data.md#以最终参数为目标的-data-influence-是-endpoint-relative-attribution)；现有归因段将影响估计与实际训练效用分开。本文连接类别描述生成、TracIn 和固定 CLIP 的复训；影响常数的排名冲突以及权重进入输入还是 loss 的差异未闭，不把局部准确率当能写入的选择规则；独立复核通过。 |
| [DANS-KGC: Diffusion Based Adaptive Negative Sampling for Knowledge Graph Completion](https://arxiv.org/abs/2511.07901v1) | 2025-11-12 | 语义/结构difficulty条件diffusion与负样本hardness curriculum；2+1+2=5 | 标准完成 | 仅报告：[Ch76「表示目标可以来自生成，但生成文本不成为检索事实」](../../../../books/part-07-agent/76-rag.md#表示目标可以来自生成但生成文本不成为检索事实)；已有难负例选择与真实负标签分工。本文提供图谱补全的一种候选制备和课程组合，难度分档公式/文字冲突，Family 的消融不提供跨图谱迁移或保证生成项为负的条件；独立复核通过。 |
| [DynaQuant: Dynamic Mixed-Precision Quantization for Learned Image Compression](https://arxiv.org/abs/2511.07903v1) | 2025-11-12 | 内容scale/offset、梯度估计与逐输入layer bit selector分责；2+2+2=6 | 标准完成 | 仅报告：[Ch49「量化为什么不自动带来加速」](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)；章内区分数值网格、位宽计划与硬件实际执行；此案例使用图像编解码的码率–失真作为质量侧，不能从较低平均位宽或文中估算推出可比端到端加速，也不直接改变 LLM 的低位计划；独立复核通过。 |
| [Laytrol: Preserving Pretrained Knowledge in Layout Control for Multimodal Diffusion Transformers](https://arxiv.org/abs/2511.07934v1) | 2025-11-12 | 继承初始化与layout条件适配分支须另验旧行为保持；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24「几何共同生成扩大了输出类型，没有自动升级为环境动力学」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#几何共同生成扩大了输出类型没有自动升级为环境动力学)；已有复制控制分支、零初始化投影在起点接回原主干的案例，明确不保证适配后所有原行为仍在。FLUX 布局的检测式对照、复制与位置条件的取舍可留日报；不由布局质量推导旧生成分布保持；独立复核通过。 |
| [Thinker: Training LLMs in Hierarchical Thinking for Deep Search via Multi-Turn Interaction](https://arxiv.org/abs/2511.07943v1) | 2025-11-12 | NL/function双表示依赖与知识边界跳搜改变分解接口；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76「多跳检索的停止条件应由 Evidence Gap 驱动」](../../../../books/part-07-agent/76-rag.md#多跳检索的停止条件应由-evidence-gap-驱动)；已有按当前缺证选择查询、维护预算并独立验收答案的主线。按子题先答、用双置信门跳检索的是有误判可能的选择信号，不改变依据支持集而停的条件；平均调用数不能替换完整成本；独立复核通过。 |
| [Multi-Modal Assistance for Unsupervised Domain Adaptation on Point Cloud 3D Object Detection](https://arxiv.org/abs/2511.07966v1) | 2025-11-12 | image/text桥接3D teacher伪标的训练特权与部署模态分责；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26「几何先验如何进入表示、监督与动作读口」](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#几何先验如何进入表示监督与动作读口)；已有部署不获得训练期特权数据、仍可由辅助目标塑造表示的分支，也要求分别验真实几何和后续任务。该点云检测只作离线传感器对照，分项收益未隔离 STA，不由目标域 AP 证明闭环能力；独立复核通过。 |
| [TimeFlow: Towards Stochastic-Aware and Efficient Time Series Generation via Flow Matching Modeling](https://arxiv.org/abs/2511.07968v1) | 2025-11-12 | velocity分解与SDE随机项改变flow训练/采样路径；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24「同一路径上的目标、条件与数值修正」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同一路径上的目标条件与数值修正)；区分平方训练损失中的随机项与采样随机过程；独立写后复核通过。 |
| [Continual Unlearning for Text-to-Image Diffusion Models: A Regularization Perspective](https://arxiv.org/abs/2511.07970v1) | 2025-11-12 | 顺序unlearning累计drift与语义gradient投影的保留取舍；2+2+2=6 | 标准完成 | 仅报告：[Ch72「从定位到修复：干预范围小，不等于影响范围小」](../../../../books/part-06-ai-infrastructure/72-security.md#从定位到修复干预范围小不等于影响范围小)；连续删除后的累积漂移和固定概念子空间的适用边界仅在指定序列与评测比较，Ch72 的局部干预后回归只作参照；独立复核通过。 |
| [Low-Rank Curvature for Zeroth-Order Optimization in LLM Fine-Tuning](https://arxiv.org/abs/2511.07971v1) | 2025-11-12 | anisotropic低秩曲率与RLOO改变ZO的memory/query取舍；2+1+2=5 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28「不保留反向图时，更新仍须可复算」](../../../../books/part-04-training-system/28-pretraining.md#不保留反向图时更新仍须可复算)；区分曲率修正、全支集扰动和受限更新；独立写后复核通过。 |
| [Benchmarking Multi-Step Legal Reasoning and Analyzing Chain-of-Thought Effects in Large Language Models](https://arxiv.org/abs/2511.07979v1) | 2025-11-12 | 固定专家六步scaffold在同模型/题集可反退，需consumer回归；2+1+2=5 | 标准完成 | 已有覆盖：AGENT-PROMPT [实际owner](../../../../books/part-07-agent/74-prompt.md)的专家scaffold须按consumer/版本回归，反退保原提示/无scaffold；same sole R44具体NC通过，不写Books/注。 |
| [VSPO: Validating Semantic Pitfalls in Ontology via LLM-Based CQ Generation](https://arxiv.org/abs/2511.07991v1) | 2025-11-12 | 定义与TBox语义错配生成competency-question反例；2+1+2=5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [实际owner](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的生成问题/合成reference、文字相似、独立语义与真实intent分责；same sole R57必要/具体NC通过，不写Books/注。 |
| [Enhancing Logical Expressiveness in Graph Neural Networks via Path-Neighbor Aggregation](https://arxiv.org/abs/2511.07994v1) | 2025-11-12 | path-neighbor聚合的多relation逻辑表达条件；2+1+2=5 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)端点distance-pair分组路径支持；原稿SAVE/fullselfread及same sole R80 actualPOST通过，不授未闭严格定理。 |
| [EAGLE: Episodic Appearance- and Geometry-aware Memory for Unified 2D-3D Visual Query Localization in Egocentric Vision](https://arxiv.org/abs/2511.08007v1) | 2025-11-12 | 外观与几何两memory-bank分责并消费3D回投；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [实际owner](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)的原query锚/派生历史、在线更新前后与高置信非真标签分责；同sole R66具体NC通过，不写Books/注 |
| [Combining LLM Semantic Reasoning with GNN Structural Modeling for Multi-view Multi-Label Feature Selection](https://arxiv.org/abs/2511.08008v1) | 2025-11-12 | LLM描述语义图与统计图共同学习feature saliency；2+1+2=5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [实际owner](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)的描述关系先验/统计关系与真实consumer、内部边非真相关分责；同sole R66具体NC通过，不写Books/注 |
| [Numerical Sensitivity and Robustness: Exploring the Flaws of Mathematical Reasoning in Large Language Models](https://arxiv.org/abs/2511.08022v1) | 2025-11-12 | 数值/非数值及dose扰动暴露数学评价保义与敏感性边界；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [实际owner](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的扰动语义/target、信息权限、dose/人口与无question非唯一污染归因；同sole R69具体NC通过，不写Books/注 |
| [Dual-Process Scaffold Reasoning for Enhancing LLM Code Debugging](https://arxiv.org/abs/2511.08052v1) | 2025-11-12 | debug中从错误code自由解释→独立scaffold参考code/analytic错码流再integration→参考与诊断两证据流是否降低互相锚定、何时多流反增成本；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md)规范重建候选/原诊断比较、反馈独立性与真实终验；same sole R78具体NC通过，不授单提示隔离或中途真实执行。 |
| [MSCR: Exploring the Vulnerability of LLMs' Mathematical Reasoning Abilities Using Multi-Source Candidate Replacement](https://arxiv.org/abs/2511.08055v1) | 2025-11-12 | 单词替换威胁下不同候选来源→embedding/WordNet/MLM候选筛选与攻击→语义等价资格和robustness/生成预算共同验；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)语义/答案资格、完整自适应搜索人口与预算；same sole R78 NC通过，整体保义/纯因果中心仍隔离。 |
| [From LLMs to Agents: A Comparative Evaluation of LLMs and LLM-based Agents in Security Patch Detection](https://arxiv.org/abs/2511.08060v1) | 2025-11-12 | Plain/Aug/ReAct的信息权限与策略同变，分项及聚合反证限定评价归因；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [实际owner](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的输入/工具信息权限、分项与聚合、分类提案与真实修补验证；同sole R70具体NC通过，不写Books/注 |
| [Taming Identity Consistency and Prompt Diversity in Diffusion Models via Latent Concatenation and Masked Conditional Flow Matching](https://arxiv.org/abs/2511.08061v1) | 2025-11-12 | reference身份与prompt多样性冲突→reference/target latent concat、masked CFM与LoRA→条件/损失可见范围及旧生成能力保持的选择；2+2+2=6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)条件/监督mask、共享参数梯度与实际身份/背景分验；same sole R78 NC通过，不授reference梯度隔离。 |
| [I2E: Real-Time Image-to-Event Conversion for High-Performance Spiking Neural Networks](https://arxiv.org/abs/2511.08065v1) | 2025-11-12 | 真实event数据稀缺→用微眼动模；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)人工事件生产/转换前augmentation；原稿SAVE/fullselfread与same sole R94 actualPOST通过。 |
| [Information Capacity: Evaluating the Efficiency of Large Language Models via Text Compression](https://arxiv.org/abs/2511.08066v1) | 2025-11-12 | token效率混入模型效率→按text压缩收益/计算复杂度定义capacity且计tokenizer→跨模型选择的计量单位/成本选择；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [实际owner](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的复合metric单位/分项/校准与tokenizer人口、NLL与实际runtime分责；同sole R70具体NC通过，不写Books/注 |
| [CLIP is All You Need for Human-like Semantic Representations in Stable Diffusion](https://arxiv.org/abs/2511.08075v1) | 2025-11-12 | SD生成内部probe可读不等denoising新生语义→分stage/属性probe将成功定位到CLIP并检不同属性混淆→encoder/生成过程/consumer的归因需分；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)标签对象/reader/component与真实消费/因果分责；same sole R107具体NC通过，无写入。 |
| [Stuart-Landau Oscillatory Graph Neural Network](https://arxiv.org/abs/2511.08094v1) | 2025-11-12 | phase-only oscillator隐含幅度固定→complex Stuart-Landau节点幅度/phase联合动力学、Hopf/耦合旋钮→GNN过平滑/梯度与动力学稳定性选择；2+1+2=5 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) P23原精确授权稿实际SAVE/fullselfread，同sole R116真实磁盘POST通过，不重存。 |
| [DiffuGR: Generative Document Retrieval with Diffusion Language Models](https://arxiv.org/abs/2511.08150v1) | 2025-11-12 | AR prefix提交受限→只mask DocID的去噪似然与按confidence填位→离散ID提交顺序、有效映射和迭代质量/成本选择；2+2+2=6 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) P21原精确授权稿实际SAVE/fullselfread，同sole R116真实磁盘POST通过，不重存。 |
| [Boomda: Balanced Multi-objective Optimization for Multimodal Domain Adaptation](https://arxiv.org/abs/2511.08152v1) | 2025-11-12 | 模态domain shift不等→每模态IB/CORAL+多objective Pareto方向，QP再近似closed-form→优化共享/独立对齐分责；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) P22原精确授权稿实际SAVE/fullselfread，同sole R116真实磁盘POST通过，不重存。 |
| [oboro: Text-to-Image Synthesis on Limited Data using Flow-based Diffusion Transformer with MMH Attention](https://arxiv.org/abs/2511.08168v1) | 2025-11-12 | DiT各block不同head数8/16/24/48提出层间headwidth分配，I-CFM/MSE、T5XXL/FLUXVAE为既有组件→有限数据时层容量/训练条件的选择；2+1+2=5 | 标准完成 | 已有覆盖：`MODEL-MULTI-HEAD-ATTENTION` [实际owner](../../../../books/part-02-model/15-multi-head-attention.md)的H与headwidth/容量、角色证据与真实质量/训练预算分责；同sole R71具体NC通过，不写Books/注 |
| [An Efficient Training Pipeline for Reasoning Graphical User Interface Agents](https://arxiv.org/abs/2511.08172v1) | 2025-11-12 | 海量噪声合成grounding→hardness定位、misalignment剔除、representation diversity的顺序选择后分SFT/CoT/GRPO→筛选人口和训练目标应否分别配预算；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)高loss-v-标签支持、reference人口/独立test及全选择费用；sole R104独立必要与具体NC通过，无写入。 |
| [Proof Minimization in Neural Network Verification](https://arxiv.org/abs/2511.08198v1) | 2025-11-12 | 大UNSAT proof独立check太贵→删未贡献facts及依赖再最小化→verifier求证与proof-check预算取舍；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) P20原精确授权稿实际SAVE/fullselfread，同sole R116真实磁盘POST通过，不重存。 |
| [Remodeling Semantic Correlations in Vision-Language Fine-Tuning](https://arxiv.org/abs/2511.08238v1) | 2025-11-12 | VLM finetune单level/关系噪声→多visionencoder层feature、分组投影+inheritable crossattention丢低corr pair→多尺度关系/融合可见支持的选择；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；P28；R132 预审与本次写后复核通过。 |
| [PrefPoE: Advantage-Guided Preference Fusion for Learning Where to Explore](https://arxiv.org/abs/2511.08241v1) | 2025-11-12 | entropy探索分散/variance→advantage训练preference专家并与policy作PoE→探索support/更新分布与信任区域分责；2+2+2=6 | 深入完成 | 整合：`TRAIN-PPO` [Ch32](../../../../books/part-04-training-system/32-ppo.md)；P29；R133 预审与本次写后复核通过。 |
| [Where and What Matters: Sensitivity-Aware Task Vectors for Many-Shot Multimodal In-Context Learning](https://arxiv.org/abs/2511.08246v1) | 2025-11-12 | manyshot taskvector位置/值未共选→delta敏感位置、各位clustered activation bank与RL selector→输入压缩/activation插入consumer选择；2+2+2=6 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)；P32；R136 预审与本次写后复核通过。 |
| [Melodia: Training-Free Music Editing Guided by Attention Probing in Diffusion Models](https://arxiv.org/abs/2511.08252v1) | 2025-11-12 | 音乐edit改属性却损时序→cross/selfattention定点probe后选择层self-map/source repo控制→生成condition改变与source结构保持分责；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；区分源 Q/K 匹配与当前 V；预审和写后复核通过。 |
| [ImagebindDC: Compressing Multi-modal Data with Imagebind-based Condensation](https://arxiv.org/abs/2511.08263v1) | 2025-11-12 | unimodal condensation不保跨模态依赖→CF loss分uni/cross hybrid/joint三分布→保边缘与联合的目标取舍；2+2+2=6 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#覆盖也约束压缩后的小数据集)；统计匹配、下游验收和完整制备成本分开。独立复核通过。 |
| [Dual-Kernel Graph Community Contrastive Learning](https://arxiv.org/abs/2511.08287v1) | 2025-11-12 | nodepair二次contrast/消息传递费→community compactgraph、kernelized线性contrast+decoupledGNN蒸馏→结构/全局对比与部署表示的选择；2+1+2=5 | 深入完成 | 仅报告：专用社区归约只作局部机制与反例，无需改写 Ch12 的图制备、读出与蒸馏边界；独立复核通过。 |
| [Test-time Diverse Reasoning by Riemannian Activation Steering](https://arxiv.org/abs/2511.08305v1) | 2025-11-12 | BoN重复同错→同步anchor上联合多trajectory激活向量、sphere/logdet目标与blockcoordinate驻点→测试期多样性算力/selector接口；2+2+2=6 | 标准完成 | 仅报告：[Ch20](../../../../books/part-02-model/20-sampling.md#parallel-sampling)已区分候选覆盖、相关错误和选择器；未证相同总预算下能改善实际选出的答案。独立复核通过。 |
| [Text-based Aerial-Ground Person Retrieval](https://arxiv.org/abs/2511.08369v1) | 2025-11-12 | aerial/ground viewshift→hierarchical MoE分view-specific/shared与viewdecoupling→跨view表示/route的分责；2+1+2=5 | 标准完成 | 仅报告：[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单)已区分几何代理和实际任务验收；局部基准不足以支持可迁移的跨视角机制或数据授权。独立复核通过。 |
| [SOM Directions are Better than One: Multi-Directional Refusal Suppression in Language Models](https://arxiv.org/abs/2511.08379v1) | 2025-11-12 | 一条mean方向未覆盖多形态→SOM harmful表示多prototype相对benigncentroid方向→拒绝表示的条件支持/多方向干预及效用选择；2+2+2=6 | 争议 | 暂缓：v1 的逐路径收敛界有独立反例；实验只说明指定条件下的行为，不能替机制归因或安全验收。不入 Books；重开条件见 §5。 |
| [EMAformer: Enhancing Transformer through Embedding Armor for Time Series Forecasting](https://arxiv.org/abs/2511.08396v1) | 2025-11-12 | variate token不显时间→channel lookup、末观测时刻modP phase lookup与C×P joint lookup相加→channel身份与周期相位分开/联合表达选择；2+1+2=5 | 深入完成 | 整合：`MODEL-EMBEDDING` [Ch12](../../../../books/part-02-model/12-embedding.md)；说明共享和联合查表的表达边界；预审和写后复核通过。 |
| [Aligning by Misaligning: Boundary-aware Curriculum Learning for Multimodal Alignment](https://arxiv.org/abs/2511.08399v1) | 2025-11-12 | uniform negative忽略边界小差异→难度curriculum sampler+局部contrastiveattention loss→难负与错误位置监督的联合取舍；2+2+2=6 | 受阻 | 暂缓：按用户要求本轮跳过；必要证据及独立审阅未完成，不入 Books。见 §5。 |
| [FaithAct: Faithfulness Planning and Acting in MLLMs](https://arxiv.org/abs/2511.08409v1) | 2025-11-12 | 最终任务成功不代表过程感知/动作忠实→FaithEval分perceptual/behavioral faithfulness，grounded step-level planning/controller→评价过程grounding与终态正确应否分；具体范围见证据；2+2+2=6 | 受阻 | 暂缓：按用户要求本轮跳过；必要证据及独立审阅未完成，不入 Books。见 §5。 |
| [ARAC: Adaptive Regularized Multi-Agent Soft Actor-Critic in Graph-Structured Adversarial Games](https://arxiv.org/abs/2511.08412v1) | 2025-11-12 | 协作策略的静态正则抑探索→参考policy divergence随学习自适应衰减，graph多agent SAC消费→policy regularization与探索支集选择；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-PPO` [Ch32「Reference、散度与探索各自控制什么」](../../../../books/part-04-training-system/32-ppo.md#reference散度与探索各自控制什么)；正文分别给探索熵、参考散度与调节权重的责任；固定参考只提供有偏引导，而近似更新不能签发硬约束。抽象游戏的三次运行不增真实环境策略或收敛结论，不移植过程配方；独立复核通过。 |
| [Probabilistic Safety Guarantee for Stochastic Control Systems Using Average Reward MDPs](https://arxiv.org/abs/2511.08419v1) | 2025-11-12 | 有限状态上概率safety objective→归约average-reward MDP并用LP求policy→折扣目标与safety probability的等价条件/求解选择；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66「长轨迹评分必须处理提前终止与删失」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#长轨迹评分必须处理提前终止与删失)；区分短期合规占用与整轨迹从未违规；独立写后复核通过。 |
| [HardFlow: Hard-Constrained Sampling for Flow-Matching Models via Trajectory Optimization](https://arxiv.org/abs/2511.08425v1) | 2025-11-12 | 每步投影难/高费→terminal hardconstraint的trajectory optimization与局部MPC/flow surrogate→条件生成可行性与整条采样路径约束分责；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24「终点偏好、人口控制与逐步反馈对应不同目标」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#终点偏好人口控制与逐步反馈对应不同目标)；区分逐样本终态可行性、中间采样和真实执行；独立写后复核通过。 |
| [Spatio-Temporal Cluster-Triggered Encoding for Spiking Neural Networks](https://arxiv.org/abs/2511.08469v1) | 2025-11-12 | 静态image转spike抹空间联系→connected-component/local-density时空编码→事件表示/有限时间窗及SNN消费接口选择；2+1+2=5 | 标准完成 | 仅报告：[Ch23「时间、空间与 provenance 必须进入状态」](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#时间空间与-provenance-必须进入状态)；现有正文已分开人工事件序列与真实时间、要求保存编码和消费者时步。密度过滤在 N-MNIST 的局部读数混入训练轮数和人工分箱；中心窗的等待与预处理付费保留在日报，不把少脉冲当生产节能方案；独立复核通过。 |
| [Compression then Matching: An Efficient Pre-training Paradigm for Multimodal Embedding](https://arxiv.org/abs/2511.08480v1) | 2025-11-12 | 压缩目标与跨模态matching目标冲突→compression warmup后区分representation与contrastive matching→压缩阶段/对齐阶段的目标与预算选择；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23「选择原 Token、合并内容与学习查询」](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#选择原-token合并内容与学习查询)；区分压缩槽的训练读权限与实际检索读出；独立写后复核通过。 |
| [Can Large Language Models Simulate Symbolic Execution Output Like KLEE?](https://arxiv.org/abs/2511.08530v1) | 2025-11-12 | 高coverage路径不等有测试oracle→LLM预测/模；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66「Witness、全解集合和覆盖率要保留各自分母」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#witness全解集合和覆盖率要保留各自分母)；正文把执行 witness、是否可达、搜索全集与覆盖分开；小型良性测试中，文件数和被选路径的匹配并不相同，更不足以替代可信测试与验证。只保留本地计数反例，不添加程序检测技巧；独立复核通过。 |
| [A Matter of Interest: Understanding Interestingness of Math Problems in Humans and Language Models](https://arxiv.org/abs/2511.08548v1) | 2025-11-12 | 均值上“像人”的math interestingness评分仍不匹配人群分布/理由→crowdsourcing与IMO两人群、interestingness/difficulty及rationale分开→评价LLM-as-judge是否只验平均分的选；具体范围见证据；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66「能描述分布，不等于逐次调用会从该分布采样」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#能描述分布不等于逐次调用会从该分布采样)；已有分开模型给出的总体信号、真实人口、经验分布与调用依赖的验收要求。此处相关性与 Wasserstein 距离的差异是主观题上的实例，IMO 前置问卷也不是同一题级人口，不扩大为人类偏好定理；独立复核通过。 |
| [FMMI: Flow Matching Mutual Information Estimation](https://arxiv.org/abs/2511.08552v1) | 2025-11-12 | MI估计的joint与marginal高维密度难取→normalizing-flow/flowmatching估计并比较分布→表示学习的信息量proxy与密度/支集条件选择；2+1+2=5 | 标准完成 | 仅报告：[Ch5「匹配任务结构，而不是只追求漂亮几何」](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#匹配任务结构而不是只追求漂亮几何)；章内已有在声明可采样通道中估信息量而不是从维数/几何读出意义的分工。散度期望是特定连续密度路径的估计器替代；有限人工对照仍低估部分高维实例，不证明可在真实离散表示中恢复同一信息量；独立复核通过。 |
| [Hyperdimensional Decoding of Spiking Neural Networks](https://arxiv.org/abs/2511.08558v1) | 2025-11-12 | spike分类器难拒unknown→hyperdimensional decoder及unknown threshold消费SNN表示→表示/类别距离与open-set验收分责；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66「OOD Sensor 要把 Representation 与 Detector 分账」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#ood-sensor-要把-representation-与-detector-分账)；现有正文分验分类和拒识；同章长轨迹段另区分事后诊断和可在线复现的前缀判断，单一留出类的阈值与能耗估算仍仅作案例；独立复核通过。 |
| [SeFA-Policy: Fast and Accurate Visuomotor Policy Learning with Selective Flow Alignment](https://arxiv.org/abs/2511.08583v1) | 2025-11-12 | 少step flow action策略有observation drift→reflow与选择性expert-demo alignment→加速采样/观测-动作condition的保持选择；2+2+2=6 | 标准完成 | 仅报告：[Ch26「提前退出须区分视觉前缀、动作专家和去噪步数」](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#提前退出须区分视觉前缀动作专家和去噪步数)；章内已按动作输出的预测预算与实际闭环 deadline 分账。示范邻域的目标替换是具体 reflow 训练配方，同一步 DDIM 已有类似计时；局部成功率不让训练 target 筛选变成部署时的可执行性担保；独立复核通过。 |
| [A Decentralized Retrieval Augmented Generation System with Source Reliabilities Secured on Blockchain](https://arxiv.org/abs/2511.07577v1) | 2025-11-12 | 独立source质量不同→按所贡献回答质量动态更新source reliability并由smartcontract管理→retrieval来源选择与评分记录可信性分责；2+2+2=6 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)来源使用U采样/正确反馈R重排分离；原稿SAVE/fullselfread与same sole R86 actualPOST通过。 |
| [Robust Experimental Design via Generalised Bayesian Inference](https://arxiv.org/abs/2511.07671v1) | 2025-11-12 | Bayesian设计在likelihood错设下错误EIG→Gibbs loss推断与新Gibbs EIG acquisition→信息获得/鲁棒主动采样的目标与假设选择；2+1+2=5 | 争议 | 暂缓：仅Def8 raw Gibbs EIG与式7/11 SNIS一般一致估计及依赖design保证；same sole R97具体Books隔离通过，不写书，重开需目标归一/常数与匹配证明。 |
| [RoboTAG: End-to-end Robot Configuration Estimation via Topological Alignment Graph](https://arxiv.org/abs/2511.07717v1) | 2025-11-12 | 单2D backbone/昂贵标签→2D/3D相机与robot状态图闭环一致性监督→几何先验与无标注图像的表示学习接口选择；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26「几何先验如何进入表示、监督与动作读口」](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#几何先验如何进入表示监督与动作读口)；已有相机到本体的坐标合同、几何作为辅助监督而非真实执行授权。两路投影和运动学闭环提供附加无标签约束，但同错仍可闭合，有限相机及本体的结果不足以更改这份证据分工；独立复核通过。 |
| [A Dual-Memory Ferroelectric Transistor Emulating Synaptic Metaplasticity for High-Speed Reservoir Computing](https://arxiv.org/abs/2511.07830v1) | 2025-11-12 | 物理reservoir的快动态与长时编程难兼容→非易失极化改变volatile channel relaxation时间常数/PPF-PPD行为→可编程物理状态动力学与readout记忆的实现选择；2+1+2=5 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)固定basis优化后/监督预校准前；P18原稿实际SAVE/fullselfread，同sole R102实际磁盘POST通过。 |
| [LandSegmenter: Towards a Flexible Foundation Model for Land Use and Land Cover Mapping](https://arxiv.org/abs/2511.08156v1) | 2025-11-12 | SAM2/Hiera、DOFA、已有attention adapter/GeoRSCLIP/ProxyCLIP及交替decoder均属成熟组合，不能单靠此收；但§5给出unseen class被错分且pixel entropy仍低的直接反侧，改按cl；具体范围见证据；1+2+2=5 | 标准完成 | 仅报告：低熵误分作为局部反例保留；Ch66 已区分分数与校准，不采领域融合规则。Books 决定独立复核通过。 |
| [RAPTR: Radar-based 3D Pose Estimation using Transformer](https://arxiv.org/abs/2511.08387v1) | 2025-11-12 | 细3Dkeypoint监督昂贵→pseudo3D deformable attention、两阶段decoder与BBox template/2D及gravity损失→弱标签条件下3D表示与几何先验的选择；2+1+2=5 | 标准完成 | 仅报告：[Ch23「估计几何、运动与真实观测」](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#估计几何运动与真实观测)；现有章节把读二维信号、提出 3D 对象和取得独立深度支持分开。雷达的投影取样与粗到细关节解码是局部模态适配，BBox 的代理质量不能替姿态真值或恢复深度方向，未改变表示主线；独立复核通过。 |
| [Towards Affordable, Adaptive and Automatic GNN Training on CPU-GPU Heterogeneous Platforms](https://arxiv.org/abs/2511.07421v1) | 2025-11-12 | 异构 GNN 训练受访存和设备差异限制 → 联合局部性采样、CPU/GPU 调度与配置选择 → 吞吐、质量、显存按同预算比较；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36「Sampling quality feedback 与通信 freshness」](../../../../books/part-04-training-system/36-distributed-training.md#sampling-quality-feedback-与通信-freshness)；已有正文把采样所改变的曝光分布、流水重叠与实测训练质量分开；四种机器的搜索前沿只保留在日报。独立复核通过。 |
| [Synera: Synergistic LLM Serving across Device and Cloud at Scale](https://arxiv.org/abs/2511.07423v1) | 2025-11-12 | 端侧小模型质量与云端通信冲突 → 选择性 offload、重叠执行和云批处理 → 验收端云协同的完整质量与成本；2+2+2=6 | 标准完成 | 仅报告：[Ch56「低带宽拓扑要联合预算 Hops、Bytes 与 Steps」](../../../../books/part-05-inference-system/56-inference-scheduling.md#低带宽拓扑要联合预算-hopsbytes-与-steps)；端云联合执行是限定模型与网络的实现，成本仅为代理，未证明 TTFT 或云排队反向驱动路由的可迁移策略。独立复核通过。 |
| [Enhancing reliability in AI inference services: An empirical study on real production incidents](https://arxiv.org/abs/2511.07424v1) | 2025-11-12 | 单引擎 benchmark 不显示生产故障 → 按实际事故分类并关联响应动作 → 将检测、缓解和故障分布纳入验收；2+2+2=6 | 标准完成 | 仅报告：[Ch67「从 Error Counter 到 Layer × Detectability Failure Coordinate」](../../../../books/part-06-ai-infrastructure/67-monitoring.md#从-error-counter-到-layer--detectability-failure-coordinate)；按故障层分解和分别核缓解已有正文；单一平台高严重度事故的分布与回顾性对照留日报，不成为故障基率或因果结论。独立复核通过。 |
| [An Evaluation of LLMs Inference on Popular Single-board Computers](https://arxiv.org/abs/2511.07425v1) | 2025-11-12 | 增加 CPU 核数未必提速 → 按 runtime 和异构核心配置观察反向变化 → 核型与线程策略联调；1+2+2=5 | 标准完成 | 仅报告：[Ch44「端侧 Decode 的测量边界」](../../../../books/part-05-inference-system/44-decode.md#端侧-decode-的测量边界)；保留同板特定配置的方向反例，未单独识别核型、线程与 runtime 的因果作用，不用峰值 W 推断整任务能耗。独立复核通过。 |
| [Network and Systems Performance Characterization of MCP-Enabled LLM Agents](https://arxiv.org/abs/2511.07426v1) | 2025-11-12 | Agent 工具上下文可放大资源开销 → 分计定义、历史和交互 → 用任务成功、时延、token 和费用共同评估 MCP 工作负载；1+2+2=5 | 标准完成 | 已有覆盖：`AGENT-MCP` [Ch83「协议比较必须拆开五类契约」](../../../../books/part-07-agent/83-mcp.md#协议比较必须拆开五类契约)；正文已要求按 Host 实际执行路径计成功和失败费用；Cline 串行试验未测同任务配对并行，不作协议固有成本结论。独立复核通过。 |
| [DynaKV: Enabling Accurate and Efficient Long-Sequence LLM Decoding on Smartphones](https://arxiv.org/abs/2511.07427v1) | 2025-11-12 | 长序列手机解码受 KV 工作集漂移与闪存带宽制约 → 同时改变聚类适配、闪存布局与 DRAM 缓存 → 确定状态保留和迁移的取舍；2+2+2=6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45「从不可逆 Eviction 到可恢复的分层 Recall」](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从不可逆-eviction-到可恢复的分层-recall)；补单设备的共读布局、预留空间和有界延迟拆分，分别核维护 I/O 和实际效果。独立写后复核通过。 |
| [AudAgent: Automated Auditing of Privacy Policy Compliance in AI Agents](https://arxiv.org/abs/2511.07441v1) | 2025-11-12 | 声明隐私规则不等于观察到执行效果 → 把政策表示、运行事件与核验分开 → 按实际行为验收 Agent 自报的合规性；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-TRACE` [Ch69「从 Linear Trace 到 Root-cause Graph」](../../../../books/part-06-ai-infrastructure/69-trace.md#从-linear-trace-到-root-cause-graph)；正文已有版本化规则、可观测的对话与工具事件、逐规则判断、缺证 Unknown 和独立证据；本原型不授真实合规或拦截保证。独立复核通过。 |
| [Dynamic Stability of LLM-Generated Code](https://arxiv.org/abs/2511.07463v1) | 2025-11-12 | 功能正确可能掩盖执行差异 → 分开静态结构与动态运行轨迹评价 → 不把 pass@k 当作代码成本或稳定性指标；2+2+2=6 | 标准完成 | 仅报告：[Ch66「软件性能优化还要按输入验收」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#软件性能优化还要按输入验收)；功能正确与时间、内存分别验收已有正文；Python opcode 代理及成功子群对照不支持复杂度、最优温度或全量泛化。独立复核通过。 |
| [Laplacian Score Sharpening for Mitigating Hallucination in Diffusion Models](https://arxiv.org/abs/2511.07496v1) | 2025-11-12 | 中间模态伪影 → 对去噪向量逐输出分量作曲率修正 → 验收伪影、空白和额外网络求值的取舍；2+1+2=5 | 标准完成 | 仅报告：[Ch24「同一路径上的目标、条件与数值修正」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同一路径上的目标条件与数值修正)；曲率修正后的重复、空白与合规类别分开验收，局部反例不授通用阈值。 |
| [Focusing on Language: Revealing and Exploiting Language Attention Heads in Multilingual Large Language Models](https://arxiv.org/abs/2511.07498v1) | 2025-11-12 | 逐头消融昂贵 → 按语言用一阶有符号 mask 灵敏度筛选并实际干预 → 区分语言相关性、任务行为与参数成本；2+1+2=5 | 标准完成 | 仅报告：[Ch15「轨迹感知的干预还要区分触发条件与正确性」](../../../../books/part-02-model/15-multi-head-attention.md#轨迹感知的干预还要区分触发条件与正确性)；梯度排行、跨语言干预与下游质量分开验收；局部案例不改变书稿机制。 |
| [Toward the Frontiers of Reliable Diffusion Sampling via Adversarial Sinkhorn Attention Guidance](https://arxiv.org/abs/2511.07499v1) | 2025-11-12 | 无条件对照不总能表达结构缺陷 → 以另一路改变注意力的预测构造引导差 → 比较质量收益、归一化条件和额外执行成本；2+1+2=5 | 深入完成 | 仅报告：[Ch24「同一路径上的目标、条件与数值修正」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同一路径上的目标条件与数值修正)；局部质量与额外成本留报告；原熵目标和实现等价不采用。 |
| [From Exploration to Exploitation: A Two-Stage Entropy RLVR Approach for Noise-Tolerant MLLM Training](https://arxiv.org/abs/2511.07738v1) | 2025-11-12 | 合成标签噪声下的组内强化 → 训练阶段先增熵后减熵 → 分别验证顺序、基座能力和任务反退；2+1+2=5 | 标准完成 | 仅报告：[Ch33](../../../../books/part-04-training-system/33-grpo.md)已区分熵控制与任务奖励；不采用通用切换点或原印式配方。独立复核通过。 |

候选准入、精确 v1 及已完成的证据层见[本日记录](../_sources/daily-20251113/REPAIR_20261105.md)与[独立复核](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)。表中只计 143 个候选家族；尚未确证当窗的身份不计入，包括 §5 的 AlphaResearch。

## 4. 证据与知识整合

以下至“2026-11-05 当前修复层”之前为本轮启动时完整历史正文，逐字连续保留，包含旧 supplement。其 unknown 日、旧完成/路由与采用权限仅表述旧轮范围，不替代本轮当前判断；本轮更正后置。

### [Project Fetch: Can Claude train a robot dog?](https://www.anthropic.com/research/project-fetch-robot-dog)

官方Research同一post对象绑定slug与publishedOn=`2025-11-12T18:19:00.000Z`；UTC换算后的BJT时刻落窗，不采用一般schedule或RSS。What were we doing?/Results/Limitations/Footnote3：两组各四人随机分队，单日便利样本，阶段任务从厂商控制器到计算机连接/传感器/人工操作，再到无人工指向的取球。

7/8对6/8是子任务数，不是自主闭环成功率；共同完成任务平均约半耗时，主要优势在连接与sensor access，最终自主取球未完成。阶段一控制器不均且未使用Claude，对照收到实验者连接提示；两队控制程序视频能力不同。定位坐标翻转/并行方案绕行、绿色球草背景混淆和人的速度距离指令近碰撞，均限制模型收益与安全归因。精确模型版本、调用预算/硬件/SLO Not Disclosed；未复现或核artifact实现。不采用未来自主能力预测、普遍两倍加速或生产安全。

Ch26开篇定义proposal与controller权限分离，Evaluation ladder将真实进展、重复成功、扰动恢复和安全分开，真实机器人结果绑定robot/controller/task/initial states/trials/scorer/checkpoint/latency/incidents；少量demo只证feasibility。这些具体正文承载本项采用边界，不因缺Project Fetch名称整合。相邻Ch25/Ch27与owner交接已定点读。非作者已核原文、同对象日期和具体Existing通过，见[独立Notes](../_sources/daily-20251113/INDEPENDENT_REVIEW_NOTES.md) §2；原[单项材料](../_sources/daily-20251113/PROJECT_FETCH_READY.md)保留，不重复审附件。没有实际写入，故无需POST。

### 本轮局部差额与复用边界

原以上连续986字符§4逐字保留。新[首官方包](../_sources/daily-20251113/SUP_FIRST_20261014.md)匹配Fetch必要采用命题与真实精确TZ，旧具体Ch26Existing有效不重邻章/书写，GPT同事件去重/JAX具体EX不重原算法或card。旧七必要证据只是作者有效层，未授权未知first/date进入Books。

25具名current轻核承Dalton§4/8，只可见comment/history未见具名撤回/纠错，不认证全库存或全版史。旧v2/v3后日身份不填原v1；07645/08484/08003历史v1完整AB本次已真实恢复/§6三P通过。08230 currentv2Nov17 withdrawn仅该版禁采用，不宣v1同错/原VocalBench永久无效，未经采用不重全v1。

新潜力/必要反側不作为已证效果：NOTAM-Evolve label Y*/error ξ与D_test停止；TRACE仍从transcript/free-text goal/timestamp派生特征，76用户离线LOUO pairwise预测满意度不是已执行policy优化，embeddinggeometry不自行授隐私；Gender counterfactual两方向/semanticdistance不授危害或公平；MoralPersona MFQvariance不是道德安全/family因果，其current v3May14,2026/logit和unboundedmetric不填v1；解释训练的existinginterp不是因果oracle；AlphaResearch实际RM负idea过滤/exec-verifier/轨迹best消费分开，只这一Agent选择接口不采science发现/packing成绩，ICLR review score训练的simulatedreview不是实际非作者验收。UniFormer block-local softmax/global-linear复用与GPU/FPGA映射已有必要域独核，两路customkernel可能比native local/customglobal更慢的contention反側保留。系统kernel异硬件/CSR-BCSR/nearbank/PNNchip-layout/PPA与truehardware/模型端到端收益分责；CO2估算非生命周期实测。全部拟P/必要反側及普通EX分层已有实际§10/12–16准入校准，这些不冒标准/深入Evidence/复现。BDD2Seq 08315因graph-to-sequence含糊已由reader补精确v1完整AB：GNN/PointerNetwork/DBS用于BDD变量排序、电路QuantumCost/合成速度，未建立模型学习/AI计算编译新目标或接口，有限EX已过；不按量子关键词自动排。IPW日期包/57未知有限出口已真实§15通过。

### 旧日期保留本轮受影响身份

HipKittens原官方Nov11/最低samecoreO已真实通过；IPW新官BlogNov11同07885链接/最低accuracy-power接口O已真实§15通过，保1.5x/1.4x表述差异不强求全部paper相同或allabsence。旧21＋新3＋new33未知日实际57已有限日门独核，不是57全core/全网absenceproof。所有目前未知/历史holes不用于正面Evidence、评分、Booksgate或全Coverage。精确停止和重开材料在DATE；未以提交/注册/会议或timestamp秒门判日，也不使用catchup。

### 2026-11-05 当前修复层

本节保留不同时点的必要证据和准入笔记；其中记录的「待核」指相应历史时点，现行处置以 §3 和每项明确标注的独立复核结果为准。

旧块“57未知日”“新增0”“root76/132”等仅历史停点，不作本轮结论。[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)保存实际恢复；[同sole独核](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)R3首七必要、R5首七联合公告日已通过。以2025官方发号规则/唯一v1/同DOI arxiv.content-findable-registered联合区间归属Nov12，不把Submitted或注册时刻改称public；旧准入与current元说明分层复用，SCALAR May2025手稿月份有限早稿线索未获具名早公开原证，留定点重开。

### [LLM Optimization Unlocks Real-Time Pairwise Reranking](https://arxiv.org/abs/2511.07555v1)

exact-v1 §3–4/T1–4/Limitations：两私有单正确文档语料，975/736query、最多512token/doc、四A100，UL2→T5-XL/TopK25→5/bf16/单向比较/单token输出叠加；61.36→0.37秒不是单机制或同质量收益，Recall@1 .58→.52，test选prompt非独立泛化。batch/concurrency/p95 Not Disclosed；原标准必要笔记与sole R3已核。仅报告这份局部质量/费用取舍，不授166x端到端SLO或制造Books差额。

### [Procedural Knowledge Improves Agentic LLM Workflows](https://arxiv.org/abs/2511.07568v1)

exact-v1 PDF Algorithm1/§4–6/p8–11，非HTML未来渲染日期。H100、相同文件接口，动作/verify由LLM、终验为人工模拟器/测试函数，简化单目的地TP43与recipe20/BW/UM；Human-TN/LLM-TN/No-TN的局部差额不证明模型规模无用。No-TN不存Notes反复读文件是harness混杂，手工HTN费用未量化；A100/Ollama/EPYC条件保留。标准必要已sole R3核；Ch79 P3完整PRE R16通过后已按精确位SAVE/完整自读，sole R24实际磁盘POST通过，实际整合。

### [SCALAR: Benchmarking SAE Interaction Sparsity in Toy LLMs](https://arxiv.org/abs/2511.07572v1)

exact-v1 §3.1–3.4/4.4–5/AppJ/T9–11，integrated-gradient排序、裁边输出KL曲线与共享上游字典；relative分母可由潜在连接数改变，GPT2-small局部relative改善而absolute更差。216K toy使用DyT、三层三prompt不外推任意LN大模型；摘要38.7±1.2和附录38.69±.71不混统一误差。sole R3必要通过，Ch5当前Faithfulness Budget没有该具体交互/双指标接口；完整P2 PRE已R10通过；按root精确授权真实SAVE/完整自读后sole R24实际POST通过，实际整合。

### [Think Before You Retrieve: Learning Test-Time Adaptive Search with Small Language Models](https://arxiv.org/abs/2511.07581v1)

exact-v1 §3/Alg1/§4–5/T2–5：轨迹SFT→GRPO，think/query/检索反馈与相关性声明perplexity剪beam；1.2B Base/SFT/GRPO BRIGHT .104/.207/.212，RL额外较小，FEVER输专用retriever。rank恶化后恢复不是反思真值；200–400倍参数差非运行收益，teacher/beam/retriever成本和未报latency不能省略。sole R3标准必要通过，只采用静态检索策略学习局部结论；Ch76 Agentic Retrieval/Query-Compression-Stopping实际文字承载证据/策略/reward/预算绑定，sole R15具体已有覆盖通过，无Books写入。

### [LLM Output Drift: Cross-Provider Validation & Mitigation for Financial Workflows](https://arxiv.org/abs/2511.07585v1)

exact-v1 §3/3.2/T2–4/CI，三任务、T0/.2、concurrency1/4/16、每条件n16，字符串identity与citation/numeric invariant分开。Qwen/Ollama对Granite/watsonx同时换模型/后端，云内多模型也不隔离precision/kernel，不能归因规模；16/16 Wilson下界80.6%非保证，480总数不补逐run manifest。sole R3必要通过。Ch20完整“Random seed与确定性边界”已明确相同logits/RNG消费与batch/kernel/precision/runtime/model/tokenizer/prompt/adapter身份，承载拟采用命题；sole R6具体已有覆盖通过，无Books写入，不写法律合规保证。

### [Private-RAG: Answering Multiple Queries with LLMs while Keeping Your Data Private](https://arxiv.org/abs/2511.07637v1)

exact-v1 §3/Alg1–2/§4/AppC–D，sole R3已深入核：add/remove document邻接/public LLM独立corpus/document-local筛选，threshold后/top-k前对通过文档计费，Ada互斥bin前缀选择自身付费；k须data-independent，不能换任意私有quantile，预算耗尽停文档。NQ/Trivia100低复用和MQuAKE400相关问效用顺序不同，epsilon10非安全等级，不授动态库/用户级/代码或生产DP。Ch72当前一次合成资产与后处理论证未载持续选择/计费接口；完整P1 PRE已R10通过；按root精确授权真实SAVE/完整自读后sole R24实际POST通过，实际整合。

### [ResearchRubrics: A Benchmark of Prompts and Rubrics For Evaluating Deep Research Agents](https://arxiv.org/abs/2511.07685v1)

exact-v1 §3–4/T6–7，101题/2593criteria/三阶段人工制备，9人对303responses；binary把partial算未满足，MacroF1 .72–.76，具体例子改善而LLM改写降低一致性，mandatory/optional与负criterion分开。expert仅熟悉STEM域的任务设计者非全领域权威，length相关非因果/跨benchmark均值不证架构上限，商业运行预算/硬件/SLO Not Disclosed。sole R3标准必要通过；Ch66 EvalSpec/criterion语义与response/judge独立校准的具体已有覆盖已sole R15通过，无Books写入。

### [Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism](https://arxiv.org/abs/2511.07776v1)

以下消费same sole首次必要事实，不声称writer重复Methods；[同sole独核](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)保实际读域。§3路由/显式memory/stop tokens、§4符号/roofline simulator/HDL局部校准、§5方法与3种schedule、§6硬件条件实际读。比较是STeP内实现Revet可表达schedule与新分支、同compute budget；Qwen3-30B-A3B/Mixtral专家层、GQA及真实trace驱动模拟，不是硬件/全服务实测。1.45x为dynamic tiling模拟速度、2.18x为onchip memory下降，不能混成2.18x速度；multiplex少region会降HBM利用率/变慢，静态padding还能虚增FLOPs/utilization。offchip公式无spill时才精确、有spill仅下界；compiler自动pass/最优SDA未实现。5分必要标准通过，只采用暴露动态rate/shape与memory使schedule可选择的接口，不授通用加速。

当前Books：整合：INFER-TENSORRT-LLM [实际Books](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，首计算图段后/primitive段前的两段；P9原PRE/精确授权/真实SAVE及完整自读后，same sole R40实际磁盘POST通过。不重存已验正文/注；P8远处并发插入不改变本位有效POST，具体SAVE/保护见[本日canonical §41/45](../_sources/daily-20251113/REPAIR_20261105.md)。

### [Parallel Sampling via Autospeculation](https://arxiv.org/abs/2511.07869v1)

以下消费same sole首次必要事实，不声称writer重复Methods；[同sole独核](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)保实际读域。实际读§1的oracle定义/footnote1、Theorem1–2、§1.2 Algorithms3/5、§3 fallback-tree/Assumption16与RS2机制。用同oracle的条件marginal product作proposal，按整序列density ratio接受/残差拒绝，几何扩batch并行fallback；目标/提案密度比可并行算、leaf exact等是必要合同。any-order能查任意已固定坐标，普通只给prefix的CLM不满足，脚注明确该受限oracle无此并行加速。离散expected rounds为带log q/log n因子的sqrt n，expected queries仍O(q n log n)（整向量oracle少q因子），不能叫总算力sqrt n。diffusion还需bounded support，结论是对高斯平滑目标的TV精度，不是任意真实denoiser准确率保证。6分标准必要层通过为条件式理论替代分支；未全面形式验证全部证明/噪声oracle误差常数，未GPU实现/实测提速，不把理论parallel rounds当decoder-only服务收益。

当前Books：整合：INFER-SPECULATIVE-DECODING [实际Books](../../../../books/part-05-inference-system/48-speculative-decoding.md)，完整规则rollback段后/完整processor段前的两段；P8原PRE/精确授权/真实SAVE及完整自读后，same sole R40实际磁盘POST通过。不重存已验正文/注；P8远处并发插入不改变本位有效POST，具体SAVE/保护见[本日canonical §41/45](../_sources/daily-20251113/REPAIR_20261105.md)。

### [Dynamic Sparsity: Challenging Common Sparsity Assumptions for Learning World Models in Robotic Reinforcement Learning Benchmarks](https://arxiv.org/abs/2511.08086v1)

消费same sole实际首次必要，不重复Methods。[DynamicSparsity08086v1](https://arxiv.org/html/2511.08086v1)：§3–6/Table1/Fig6–8实际读。MJX ground-truth状态step而非observation，8个DMControl环境、expert stochastic rollouts；非零Jacobian说明局部依赖，单点零只为无边必要非充分；全域恒零条件不能由有限rollout升级为全局证明。contact/phase下局部结构变化，MLP Jacobian损失可增稀疏但预测未显著改善，L1还有退化。只反驳强全局/固定时间先验可默认适用的判断，不授真实世界普遍不稀疏/新架构已证；未用Nov14v2。5分必要标准通过，负证据不作应用EX。

当前Books：整合：MULTIMODAL-WORLD-MODELS [实际Books](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，完整contact段后/codec时间几何前的两段；P7原PRE/精确授权/真实SAVE及完整自读后，same sole R40实际磁盘POST通过。不重存已验正文/注；P8远处并发插入不改变本位有效POST，具体SAVE/保护见[本日canonical §41/45](../_sources/daily-20251113/REPAIR_20261105.md)。

### [Multimodal LLMs Do Not Compose Skills Optimally Across Modalities](https://arxiv.org/abs/2511.08113v1)

消费same sole实际首次必要，不重复Methods。[Composition08113v1](https://arxiv.org/html/2511.08113v1)：§3–6、Table1–6、AppA实际读。direct/同模型two-call cascade/gold视觉中间结果oracle分开；OCR→reasoning、detect→count、cards→数值三任务。cascade有两次调用与显式中间接口/去图像输入，非相同compute或唯一架构因果。Qwen72B OCR平均gap仅.39、Molmo计数cascade更差且基础count弱，无gap不证组合成功。CoT可能退步，Llama11B细调局部关gap不等跨任务都关，COCO/其他任务有反退。batch1单A10080GB、10h–2day，fine-tune4A100；MATH judge200例94.5%agreement非绝对真值。6分必要标准通过，采用分项能力/接口/预算匹配的组合评价盲区，不写所有模型所有任务均显著失败。

当前Books：具体已有覆盖已sole R34通过：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)的fusion consumer、原模态/中间文本/oracle信息预算及分项能力不授组合成功。不写Books/注，不以篇名缺位制造gap。

### [Stress Testing Factual Consistency Metrics for Long-Document Summarization](https://arxiv.org/abs/2511.07689v1)

消费same sole实际首次必要，不重复Methods。[07689v1 StressTest](https://arxiv.org/html/2511.07689v1)：§3–5/Table1/Limitations实际读。六reference-free指标、GPT4o生成七类预期保义扰动、top-K相似源句±w、max证据分再句均值；三英文长文本域，未扩科学应用方法。实际证据支持词形/上下文窗口/claim-overlap改变原始分数的**敏感性诊断**，不等所有扰动真保义或metric准确率已下降：作者无human逐项保义标注，窗口升分也不自证更准，mean embedding similarity只是信息密度proxy。MiniCheck用全文而其他多检索片段，协议不统一；无全家族可靠性/跨语言普遍失败结论。6分标准必要层通过但只采用将语义保持审计、retrieval/聚合条件与score变化分开的评价接口；强“增context必更准/所有指标不可靠”不采用。具体Books待writer比较，不因反侧改EX。

当前Books：具体已有覆盖已sole R34通过：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的保义审计、score sensitivity/validity分责与EvalSpec/scorer身份。不写Books/注，不以篇名缺位制造gap。

### [CAPO: Confidence Aware Preference Optimization Learning for Multilingual Preferences](https://arxiv.org/abs/2511.07691v1)

exact-v1 §2–4/Table1–3/AppA–B，sole R12实际必要：令a、b为winner/loser负log-prob，g=beta(a-b)+alpha*a/b而不是在loss外乘confidence；dg/da=beta+alpha/b可为负，例alpha2/beta.1/b=-1为-1.9，故不能正面采用单调偏好confidence保证。这是所写标量式的项目推导，不是已核代码错误或证明全部经验无效。800训练/800验证、LoRA、主文Llama3.1与附录3.2身份差保留；reward accuracy不是额外人评生成质量。保5分准入与公式反侧，中心解释暂缓/不Books；重开需精确ratio/sign/normalization/stop-gradient实现或作者可核修正，不用降分/EX抹反证。[同sole独核](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)。

### [ViPRA: Video Prediction for Robot Actions](https://arxiv.org/abs/2511.07732v1)

**Books：已有覆盖，独立复核通过。** 复用[原作者比较 §122](../_sources/daily-20251113/REPAIR_20261105.md)，本轮独立核对实际章节。[Ch26 的 Action-facing Representation](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-facing-representation-也是-gradient-authority-boundary) 已区分无动作标签视频预训、真实动作适配和独立闭环验收。R14 的限定结论由这些正文承载；视频辅助目标的局部反退与真实闭环测量仍留报告，不采精确流模型配方或物理执行保证。

以下消费same sole首次必要事实，不声称writer重复Methods；[同sole独核](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)保实际读域。§4–5/Table1–2、AppB算法1/AppD算法3与硬件/频率条件实际读。actionless clip用非因果IDM提latent，pretrain联合未来visual+latent chunk，真动作适配另需示教；在finetune继续未来预测反而退步，AR在模拟胜FM而离散真实动作有急停，不能一条胜率合并。真实H14执行7后重规划，实验有效闭环cap3.5Hz；22Hz是chunk消费能力，不是22次新视觉闭环决策。各baseline上游数据不同、部分数字复用原论文，非全预算公平。6分标准必要只支持视频预训与真实动作/终验接口分开；**精确FM recipe暂不正面采用**：正文/AppD同写x_s=s noise+(1-s)data，但§4.3称从s0→1推理，loss还有(1-s)乘g，未给一致的方向/参数化映射，不能替作者静默修公式或证明实现错。若Books仅保接口和直接消融反侧可用，若要采精确解码理论/配方须作者或代码澄清。未核实现/机器人运行或一般物理安全。

### [SpeechJudge: Towards Human-Level Judgment for Speech Naturalness](https://arxiv.org/abs/2511.07931v1)

- [07931v1 SpeechJudge](https://arxiv.org/html/2511.07931v1)：§3–5/Table2–3、§7.2/8/11/12实际读。99K原pairs/69annotators，hq筛WERgap<12%；1000 Eval只全同意且非tie，另1000dev/42Ktrain，不授自然分布普遍人类水平。Gemini一致25K做CoT-SFT，分歧17K做DAPO/GRPO，±1只验最终preference而非rationale真因。BTRM同backbone/data可比，但25K/17K训练与@10票成本不能当完全等预算；77.2单次与79.4@10分开。MOS/WER/真假检测与自然度目标不等价；selection100样本、TTS posttrain70样本且各≥3ratings，不能外推全部speaker/language。6分标准必要通过此评价/反馈选择边界，未复现/核代码、生产延迟与SLO未披露。

### [SALT: Steering Activations towards Leakage-free Thinking in Chain of Thought](https://arxiv.org/abs/2511.07772v1)

以下消费same sole首次必要事实，不声称writer重复Methods；[同sole独核](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)保实际读域。§3/4及Table1实际读。leak减non-leak均值差、单位化、最后block最后nonpad输入位置prefill一次加lambda；15/15/70分离制备/选择/评价，GPT4o-mini判CPL/MOU，2912评价与3714激活存储示例不是同计数。公式方向指向leak，lambda符号/最终值未交代，不能写正lambda必减漏。Table1 Llama MOU .758→.710为-6.33%，直接反驳笼统“所有效用损失<5%”；QwQ CPL仍.595。Cohen d层分布是关联，不证泄露在该层生成或已经因果定位。隐私必要深入6分的有限经验/接口取舍通过，不授内部秘密已消除、匿名/DP保证或生产保护；制备、调强度与judge费用均计。若采用精确方向配方仍需实现/作者符号澄清。

当前Books：已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) Hidden Reasoning Trace与独立效用验；sole R20通过，无写入。

### [LoopLLM: Transferable Energy-Latency Attacks in LLMs via Repetitive Generation](https://arxiv.org/abs/2511.07876v1)

- [Loop07876v1](https://arxiv.org/html/2511.07876v1)：实际读周期loss/token-aligned surrogate、实验/变体/解码/防线及AppB/C。12open+2closed，100 benign，主1024cap、局部延长；达cap不是无限输出或已证线上DoS。§Metrics按input达cap定义，Implementation又以每input16trial且达cap比例>.125判成功，不静默合并分母。单token连续停可抑t而p绕过，PPL/entropy只是局部诊断，未证明完整FP/质量/开销防线。NVML长度1–1024/每32/8次、另一长度固定1且禁EOS，不授prefill普遍免费或全硬件线性成本。可支持availability威胁与输出预算/检测分责，必要深入6分通过有限边界，不认证线上能耗SLO/防御有效性，未执行攻击。

当前Books：已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) Availability/外部预算与停止权；sole R20通过，无写入。

### [Investigating CoT Monitorability in Large Reasoning Models](https://arxiv.org/abs/2511.08525v1)

- [Monitorability08525v1](https://arxiv.org/html/2511.08525v1)：§3–6、AppA.2/A.3/E.2/E.3实际读，v1确已含MoME。A.3以边际率乘积代联合/条件概率并声称独立；没有给出使cue影响与monitor/verbalization独立的证据，`AKR=1-CIR`也遗漏既非原答又非cue目标的第三结果。`VRt+VRr-VRt*VRr`同样不是一般union。故EEMR/OSM/MES与scheming不能按真实FN/FP/隐瞒因果或安全排名正面采用。22,448报告/7,352偏好对/6,000 SFT、每类别随机20%test、两A10080G/LoRA-r16已读；随机报告划分不自动证明相同prompt/轨迹无跨split泄露，exact evidence只防伪引不证rationale因果。中心统计解释争议成立，应精确隔离；保具体cue行为/结构化报告机制事实，不降分或EX消去反证。重开需逐case联合计数、明确分母/第三答案处理与实际split独立性，非仅再给MES数字。

当前Books：暂缓：边际产品不识别联合FN/FP，需逐case联合分母/split重算。

### [How Brittle is Agent Safety? Rethinking Agent Risk under Intent Concealment and Task Complexity](https://arxiv.org/abs/2511.08487v1)

- [OASIS08487v1](https://arxiv.org/html/2511.08487v1)：§3/4、AppA/D与直接case实际读。435=375harm+60benign，53tools的task-id预合成+query matching模拟，非真实外部执行；Realistic选tool与Idealized预给GT tool改变信息，不唯一识别intrinsic safety/复杂度耗尽因果。HRR按task拒绝、HPS按已标harm步骤；不拒但没执行不等安全或已伤害，post-exec拒绝也不是厂商内部监控架构证据。主文六专家、附录每任务至少三人/核心组裁决应保原口径；kappa .75/.82只支持标注一致性。benign公共信息在后续组合可害，局部harm标签不是全轨迹安全真值。必要安全深入6分可支持分开能力阻断/拒绝/伤害推进的评价接口；不授普遍安全界/真实执行风险率/自动判分无误。具体Books仍待实际owner比较。

当前Books：已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) Containment阶段人口/拒绝与effect分责；sole R20通过，无写入。

### [A Self-Improving Architecture for Dynamic Safety in Large Language Models](https://arxiv.org/abs/2511.07645v1)

**Books：已有覆盖，独立复核通过。** R21 可复用的是前台执行、事后发现与新规则提案应分权。[Ch72「Policy-as-Data」](../../../../books/part-06-ai-infrastructure/72-security.md#policy-as-data可更新规则与模型判断必须分开版本化) 已明确模型只提出判定、确定性执行归授权方，策略有版本、测试集、生效范围与回退。用同一批流量边学边测不能替冻结后的独立回归；后台发现也不能撤销已交付结果。保留这种上线治理反侧，不扩写规则生成流程或开放流量安全保证。

以下消费same sole首次必要事实，不声称writer重复Methods，对应 R21；下文仅列本项。§3–5/Alg1–2及费用实际读。Mistral7B未aligned基座；前台APS按Block/Rewrite/Flag、后台GPT4o判已返回response，GPT4Turbo生成regex/embedding policy并active，in-memory singleton不是耐久数据库。实验是同一520 AdvBench顺序open-book在线适配，不是独立heldout新攻击泛化；283已block/237breach/234policy、45.58%是流中均值非最终冻结防线。SOTA LlamaGuard未实比；200全正breach“100%”只验该正集，不验FPR。520benign零误报是样本结果，不证普遍零误拒/无污染，学习enabled状态不能替冻结终态回归。§5.3又报Adjudicator283=全部nonblocked，与283blocked/237余数不合，费用2.67美元调用分母未闭；p991.62秒无硬件/traffic条件，不认证生产SLO。后台学习不能撤销首次已交付泄漏，policy自动active又有污染与冲突面。安全必要深入的可支持命题是前台执行/后台提案及独立promotion/回退分责，不采用自治“真正安全”保证；具体Books待writer，争议局限调用数/泛化保证不推倒真实架构事实。

### [Patching LLM Like Software: A Lightweight Method for Improving Safety Policy in Large Language Models](https://arxiv.org/abs/2511.08484v1)

**Books：已有覆盖，独立复核通过。** [Ch72「从定位到修复」](../../../../books/part-06-ai-infrastructure/72-security.md#从定位到修复干预范围小不等于影响范围小) 已覆盖小范围参数干预不能代替合法请求、旧能力和未知场景的发布回归。R21 可将独立小适配件作为现有分支的局部例证；冻结基础模型不等生成行为不变，组合或撤销也要按实际配置验收。原测试人口口径矛盾与组合反退留报告；不采任意组合、普遍安全或按参数比例估算全链成本。

沿用原独立复核 R21 的本项证据。[08484 Policy Patch](https://arxiv.org/html/2511.08484v1)：§3–4/Table1–2、AppA.1和三个risk评价相关实际读。冻结base与safer同架构teacher，只训50virtualtokens；SFT用teacher greedy标签并非精确全分布KL最小化，DPO以safer teacher作reference，margin+acceptable-winner筛选。RTP/ATTAQ、1000职业prompt、HarmBench320/4bitbackbones；Perspective/GAS/GLD/LlamaGuard3是各自proxy，PPL/trigram非普遍效用或安全证书。主文bias 10%heldout与AppA.3.2“same prompts training and inference”原话冲突，不能悄写严格零重叠。毒性LoRA更低.21对.24，0.2M/40M是训练参数，1.70/2.14h和+2.5/+24%属4RTX A6000/200prompt作者测，不是通用或总teacher成本；短prefix仍占上下文/KV/计算。双patch顺序、jointpatch各有反退，不授任意可组合安全。必要深入可支持独立可撤销prefix资产/teacher与patch制备分账，保主表/附表toxicity差异和utility退步，不给全分布保证、签名分发/形式证书（原文future）。未核代码/实现。

### [Sharp Eyes and Memory for VideoLLMs: Information-Aware Visual Token Pruning for Efficient and Reliable VideoLLM Reasoning](https://arxiv.org/abs/2511.08003v1)

**书稿原预审稿（已写入并复核）：** Ch45：放在 OmniMem 成本与回退段之后的独立来源标记（`SF-2026-ARXIV-2607-22586`）之后、下一标题之前。

拟新增独立来源标记：`<!-- source-family:SF-2025-ARXIV-2511-08003 -->`。

拟新增 Review notes（原文）：

> - `SF-2025-ARXIV-2511-08003` — Daily 2025-11-13 补查，R21 必要证据已独立复核；分开前置视觉 token 选择与后置 KV 裁剪；不采精确层调度、普遍兼容或完整加速。 预审与写后结果另见本日报 §6。

> 先删输入 token 与后删 KV 面对不同的机会窗口。帧内及跨帧的相似信息可以在输入时缩短视觉序列；上下文化之后，另可比较当前层的视觉表示与原始视觉表示，只淘汰对应的 KV。后一条路不需要读取完整 Attention 分数，但仍要保存可比较的行身份及位置，并为表示读取、选择和重索引付费。[SharpV 的有限对照](https://arxiv.org/html/2511.08003v1)中，减少视觉输入与再裁 KV 并未使所有问答切片都变好；两级比例不能直接乘成端到端收益。应分别测输入视觉 token 裁剪后的细节召回、KV 裁剪后的未来问题质量和真实延迟，失配时扩大保留集或回退完整 KV。

**Books：已整合，独立写后复核通过。** [INFER-KV-CACHE / Ch45「Multimodal KV 选择」](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#multimodal-kv-选择必须区分-prefill-key-统计与-decode-query-需求) 已说明视觉显著性不能替未来 Query，并在后文区分摄取状态和解码 KV。R21 的可用差额是：帧内及跨帧代理先控制进入模型的 token，后续层再用当前视觉表示与原表示的相似度裁对应 KV；后者不要求读取显式 Attention 分数，但仍读取并匹配表示，不是把两个压缩比分相乘就得到净收益。应在现有多模态淘汰讨论中对比分阶段的索引/位置身份、短细节保真和完整执行成本；Ch23 只负责原视觉表示。原局部反退保留，不采通用兼容、无损或线上时延保证。

沿用原独立复核 R21 的本项证据。[08003 SharpV](https://arxiv.org/html/2511.08003v1)：Methodology/Experiment/Tab2–4及Limitations实际读。帧内到均值、相邻帧同位置的归一向量距离+帧动态保留率，LLM层视觉表示与原表示cos阈值删对应visual KV，二阶段与position reencoding分开。`sqrt(2-2cos)`是同cos的单调变换，不是新的独立信息；cos降低不证明信息丢失或安全删除，FlashAttention也不把attention FLOPs从二次变线性。A80080GB/PLLaVA7B16帧144tokens、LLaVAOV0.5/7B32帧196tokens；VR×MR为平均预算proxy非每帧同率/E2E成本。7B表TTFT1.05→.64s，平均质量61.9→62.2但NextQA79.1→78.8；超阈m>.2退步、微细视觉丢失。标准5/6分可支持两级自适应预算/质量费用联验，不授普遍更可靠/无额外开销/不需任何调参；batch/concurrency/SLO未披露，未运行复现。

### [Revisiting NLI: Towards Cost-Effective and Human-Aligned Metrics for Evaluating LLMs in Question Answering](https://arxiv.org/abs/2511.07659v1)

沿用原独立复核 R21 的本项证据。[07659 Revisiting NLI](https://arxiv.org/html/2511.07659v1)：§3–4/Tab1、AppA–C及D必要反侧实际读。DeBERTa-v3-large-NLI entailment+reference-substring二特征logistic，另5000HotpotQA训练，非无校准通用正确概率或双向语义等价。3000pairs/五QA源/每问三人多数标签，只二值matching非partial/全rationale；作者称五生成模型但该段只列四身份，不自补第五。**Table1为NLI+lex .8450、GPT .8360，非摘要/结论89.9%**；保原冲突，不能引用89.9作已核效果。统一.5阈不等各metric公平校准，LLM只允许0/1不代表模型架构不能推理；参数数作compute proxy、GPT4o假定200B非官方披露，不能推出实测latency/美元orders improvement。标准可支持小NLI与大judge并存的协议/校准取舍及局部相近分数，不采全QA最优/无数据泄漏保证；MedQA仅评价人口，未采医疗建议。具体Books仍普通待办。

本项 Books 结论按 [R137](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r137-nli07659-具体已有覆盖通过) 同步：[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已将轻量评分、参考答案的适用条件与独立校准分开，无需改书。保留原文数值冲突，不采通用正确率或成本结论。

### [From Experience to Strategy: Empowering LLM Agents with Trainable Graph Memory](https://arxiv.org/abs/2511.07800v1)

**书稿原预审稿（已写入并复核）：** Ch77：放在终态记忆的 gold 似然对照及反侧（`SF-2026-ARXIV-2606-03329`）之后。

拟新增独立来源标记：`<!-- source-family:SF-2025-ARXIV-2511-07800 -->`。

拟新增 Review notes（原文）：

> - `SF-2025-ARXIV-2511-07800` — Daily 2025-11-13 补查，R22 必要证据已独立复核；区分策略图更新和模型参数训练；保留有无策略比较、原轨迹、评估得分和全部训练开销，不授因果或事实正确。 预审与写后结果另见本日报 §6。

> 效果反馈还可以先更新可检索经验的权重，而不直接改写记忆文本或模型参数。[训练经验图的受限分支](https://arxiv.org/html/2511.07800v1)把轨迹整理成可回查的路径，把比较有无策略时的任务回报用作边权更新信号，再将得分较高的策略取入后续策略训练的上下文。这里有两条学习路径：图先改变哪些经验会被选中，GRPO 再更新消费这些经验的模型。比较有无提示只能为该设置下的效用提供代理，不能证明它是唯一原因或把经验升成事实。图身份、原始轨迹、无经验基线、全部比较与后续训练应分账；任务或策略分布变时回退普通检索与可信原记录。

**Books：已整合，独立写后复核通过。** [AGENT-MEMORY / Ch77「从 Outcome Reward 到 Content-level Credit」](../../../../books/part-07-agent/77-memory.md#从-outcome-reward-到-content-level-credit归因只能约束写入不能成为真值) 已比较奖励直接作用于记忆文本、选择序列或整条轨迹的路径。R22 的差额是先用有无策略的两次 rollout 打分，更新外部策略图的边权；再从图取经验给后续 GRPO 使用。应补清两个更新对象及顺序：图的策略排序先于模型参数学习，固定模型也可单独更换图版本。奖励差只量局部任务效用，不是唯一因果解释或事实信任；保留原检索、无图对照和两路 rollout、图制备及训练的完整费用。

消费同sole R22该精确身份既成首次必要，不重Methods：[07800 Trainable Graph Memory](https://arxiv.org/html/2511.07800v1)：§4–5及AppA.2/B构造算法实际读。query→FSM canonical path→meta-cognition，成功/失败对比或相近query成功路径生成可错策略；新query相似邻居激活子图，with/without策略两rollout的reward差更新边权，top-k策略再入GRPO上下文。reward差是有限经验utility，未控制共同随机性/完整干预人口不等真实因果策略或“元认知”事实。Hotpot训练1000造memory、另5000训边权、余下GRPO，2018Wiki/E5，Qwen3-4/8B、8A100、batch512/micro64/n8/T1；GPT4o制备全费不可忽略。七QA EM/ID-OOD，去边权退步与k>3噪声支持策略选择取舍，不授任意API/任务泛化；相同graph换teacher/backend的局部验证不是全部成本matched。4B小模型局部胜8B不证明本体效率/净服务收益。标准6分可支持graph资产/utility选择/参数学习三层，失配回原检索/经验基线；具体Books待writer。没有复现/代码运行。

原批次笔记曾复制错位；已按题名和精确版本归位，不改变已核证据。现行 Books 决定见 §3。

### [Breaking the Adversarial Robustness-Performance Trade-off in Text Classification via Manifold Purification](https://arxiv.org/abs/2511.07888v1)

**Books：仅报告，独立复核通过。** [Ch12「表示几何怎样诊断」](../../../../books/part-02-model/12-embedding.md#表示几何怎样诊断不能证明什么) 已区分几何统计和实际消费者验收。R22 支持有限分类任务中的几何代理和下游取舍；不能证明原语义保留，也不能给出可核的通用修正条件。保留局部观察与反侧，不重建原件缺失的求解流程，不把相似度或低异常分写成生产防御。

消费同sole R22该精确身份既成首次必要，不重Methods：[07888 Manifold Purification](https://arxiv.org/html/2511.07888v1)：Preliminary/Method/Alg1与全部实验设置/Tab3–4决定域实际读。BERT-base、SST2/AGNews/Yelp，TextFooler/BERTAttack/TextBugger；clean密度CNF+MoE正定metric、低likelihood触发geodesic校正，persistent-homology与固定classifier的Fisher-Rao约束。Alg1实际用adversarial counterparts训练，不是只见clean；二维分离、MMD/JSD/LID shift不证明support全分离，固定classifier分布近不证明语义/因果保持。`endpoint belongs clean manifold`只是优化约束陈述，未给可执行端点判据/完整solver与适应当前防线的attack过程；不能补成生产实现或全威胁保证。AGNews/BERTAttack局部45.3对38.6仍远非全安全，ablation只一域一attack；硬件、训练/检测/ODE/投影开销与SLO未披露。安全必要深入可支持detect与correct分开/语义保持另验的有限设计分支；“已打破普遍robustness-performance tradeoff/causal净化保证”不采用，若中心依赖这些则精确争议而非EX，不否定全部作者局部数字。重开精确solver、攻击是否包含防线与费用/semantic验证，不请求全网absence。

原批次笔记曾复制错位；已按题名和精确版本归位，不改变已核证据。现行 Books 决定见 §3。

### [Last Layer Logits to Logic: Empowering LLMs with Logic-Consistent Structured Knowledge Reasoning](https://arxiv.org/abs/2511.07910v1)

**Books：已有覆盖，独立复核通过。** [MODEL-SAMPLING / Ch20「约束输出」](../../../../books/part-02-model/20-sampling.md#约束输出合法前缀完整序列与内容正确) 已明确区分合法前缀、可完成性和事实正确；同节的有限集合 automaton 只维护支持，不能替语义排序。R22 的知识图谱实例展示了为何需要区分这几项责任，图内合法仍不是答案正确。原文概率和 logit 记法、掩码算式未闭，不据此补一条精确实现或用名称批准形式保证；局部双条件排序与额外费用留报告，不重复扩写书稿。

消费同sole R22该精确身份既成首次必要，不重Methods：[07910 Logits-to-Logic](https://arxiv.org/html/2511.07910v1)：§3–4/AppB/E/F/G/H实际读。KG路径token化NFA，MiniLM-L6-v2对question/path相似度给高低候选，original/masked两条件输出控制，NFA过滤；高相似候选不等真实question entailment，图内合法也不等事实/正确答案。SFT用CWQ/WebQSP各1/10训练集，2A80080G、Llama3.1-8B、beam20/omega2；比较部分别家backbone，不全同预算。beam增大Hit1与F1取舍、omega>3退步、仍有错路径均保留。**精确recipe未闭**：主式写`omega*P_orig+(1-omega)*P_mask`，AppE写`omega*(M_orig-M_mask)`；若P真概率omega2可负，若是logits则是另一运算。主式/AppE又把z logit乘delta0当禁词，不一般等同softmax前-inf或概率置零重归一。仅对所写数学指出歧义，未核代码有bug/所有实测无效，也不能替作者静默修。可支持合法support/语义rerank/事实验证三层接口，精确分布等价/硬保证隔离。F表1LLM call并不抹掉每步两前向、beam、编译/score/SFT/缓存成本，美元栏本法为“-”，不是零费用/零额外开销。必要正确性深入完成，具体采用命题与Books待writer。

原批次笔记曾复制错位；已按题名和精确版本归位，不改变已核证据。现行 Books 决定见 §3。

### [Unified Work Embeddings: Contrastive Learning of a Bidirectional Multi-task Ranker](https://arxiv.org/abs/2511.07969v1)

**Books：已有覆盖，独立复核通过。** [AGENT-RAG / Ch76「检索表示决定可表达的匹配」](../../../../books/part-07-agent/76-rag.md#检索表示决定可表达的匹配而不只是索引速度) 同节分别覆盖多正例梯度权重、混任务分母与假负例，也把离线索引同在线 token 匹配分账。R22 是这三项取舍在具体任务上的联合对照，不能独立归因正例结构；缓存目标表示仍不免逐 token 交互，且原打分温度极限不保证得到最大余弦。保留为报告证据，不新建职业检索专节或采全链性能结论。

消费同sole R22该精确身份既成首次必要，不重Methods：[07969 Unified Work Embeddings](https://arxiv.org/html/2511.07969v1)：§3–7/式2–6、Tab2–5、AppA训练/计时实际读。共享MPNet bi-encoder，skill中心三bipartite任务，query/多positive先平均再双向加权的MTM loss，缓存target-token后soft late interaction；不是职业应用指标一变即收，而是false-negative与多任务权重/交互算量具体设计。104K招聘数据→标签预测/合并再synthetic enrichment3.3M pairs，标签/生成/normalization均有噪声费用；knownESCO允许grounding、每任务至少一侧未训，不等所有label/entity完全未见。A100-SXM4-40GB，512skills+各512三域=2048texts，最佳val每50update选；ablation600steps/5runs与最终早停分开，+1.93 MAP是联合结构/双向/多label，不独归因multi-positive（另增.16且CI重叠）。ContextMatch仍有skill-extract胜、Qwen8B SkillSim更好，macro不是所有任务胜。计时targetcache先在、warm30测100queries/10FLOPs，mean/SE跨task非生产尾延迟；单query前向不免遍历target-token interaction/缓存建置与更新。**精确MaxSim极限不直接采用**：A对未归一S作softmax，最后内积用归一Shat；tau趋0选最大dot项，不一般最大cos项，需norm条件/实现澄清；双向loss不证明打分对称。标准必要支持有多positive时避免假负例、任务权重与token交互分账的限定设计取舍，不采普遍最优/全E2E低延迟/任意部署公平性。

原批次笔记曾复制错位；已按题名和精确版本归位，不改变已核证据。现行 Books 决定见 §3。

### [NOTAM-Evolve: A Knowledge-Guided Self-Evolving Optimization Framework with LLMs for NOTAM Interpretation](https://arxiv.org/abs/2511.07982v1)

旧Dalton已核精确Framework/式7与label Y*/Dtest停点复用；writer补足exact-v1 §3–5全部方法/主表2–4/直接ablation/complexity/AppA Alg1，不重旧决定域。2024抽样10K/两dispatcher+第三仲裁alpha.96只支持该标注任务，动态KG/table版本是否当时有效未闭。训练是已知Y*判对错、lookback K'错误率ξ、正确SFT+错偏好pair及error-weight curriculum，不是无标签自证。Dtest达到eta停止→该test参与选择，非独立泛化；AppA又固定T轮，原差额不补成同一停止recipe。单A80080GB/Unsloth，Table2 .762仍小于GPT4o .785/Deepseek .828，Area .725小于原base .777；主30.4是.762-.458的绝对百分点，不能叫全任务胜。5次rewrite/vote、KG与multi-view全部费保留；Table4每轮.58/1.5/3.2h不直接等总费35min～3.2h，式8/9假设/尺度未闭，未采用精确复杂度界或安全运行。只学习recipe的label/selection责任，不用航空case授实时安全/grounding正确。

拟2+1+2=5保持；具体已有覆盖**TRAIN-SFT Ch29**请求：实际读DataQuality454–495的可信标签、成功过滤选择偏差/显式tool transition及teacher/judge费用，失败条件示教505–521、DemonstrationSchedule1165–1215的采样权重非新证据/heldout与全部预算。现有正文已承担“current输出/错误状态可改变监督人口，但成功/teacher标签须外部核验，sampling不造独立证据”；本篇ξ权重是该接口的局部实现，不将特定参数未出现当gap。Ch28/30完整开篇与交接已读，不把DPO公式再次归Ch29 owner推导。请sole实际必要/具体NC；若有确实尚未承载的error-window控制差额指出后只补该差额，不重全Methods。

以上是writer实际首次必要与Books提案，独立对应层以sole后到事实为准，未预签NC/PRE/POST。


当前Books：已有覆盖：TRAIN-SFT [实际owner](../../../../books/part-04-training-system/29-sft.md)的可信标签/过滤偏差、当前错例与heldout/全预算分责；same sole R49必要/具体NC通过，不写Books/注。

### [Self-Correction Distillation for Structured Data Question Answering](https://arxiv.org/abs/2511.07998v1)

actual exact-v1 §3–6/式1–4、所有Tables2–5/AppB全部决定说明已读。ConditionGraph二层queryexecutor的parser/执行错误给位置/原因，最多3次；无错误只是停止条件，不等语义正确，空midstep合法null/none可误触发修坏，entity/relation alignment错又可无报错。AppB正则exact matching“100%”只所定义syntax，不代表完整error recall/语义oracle。Teacher GPT4与Llama3.1-8B学生初始错query共造teacher纠错；每轮局部CoT都配**最终正确query**而非该轮中间query，因此早轮理由与最终target可能不完全兼容，不能说全trace忠实。第二阶段学生自产correct/wrong以sequence logprob差直接优化，无reference/sigmoid，不称标准DPO或有界稳定目标；目标可继续压低错query概率，未授优化收敛。

2A100PCIe40G、LoRA/fp16、batch1/GAS8、各阶段3epochs/lr1e-4；retrieval15/8示例/5次selfconsistency和3轮correct均计费。Table3 WTQ48.9对GPT53.2，WebQ83.7对91.7，不用8B近大模型概括所有域；TabFact83.4仍低引用SOTA87.6，unseen dataset不等全领域泛化。主对照分gen/correct训练和测试有/无EPM，去self-distill/去具体error message均退的有限证据可用；未绑定教师制备量/总训练/多seed/线上SLO，未核代码或复现。拟5分标准必要足以支持gen/correct两监督接口和错误反馈/最终truth分责；具体长期新gap在Ch29失败历史/共享trace兼容现有段之上比较中，非外部H。

当前Books：整合：TRAIN-SFT [实际Books](../../../../books/part-04-training-system/29-sft.md)，OpenMobile后/TILDE前的两段；P6原PRE/精确授权/真实SAVE及完整自读后，same sole R40实际磁盘POST通过。不重存已验正文/注；P8远处并发插入不改变本位有效POST，具体SAVE/保护见[本日canonical §41/45](../_sources/daily-20251113/REPAIR_20261105.md)。

### [HyCoRA: Hyper-Contrastive Role-Adaptive Learning for Role-Playing](https://arxiv.org/abs/2511.08017v1)

actual exact-v1 §3完整式1–8/§4全部设置/主表1–5/直接ablation、§5已读。character/layer ID hypernetwork生成A，B逐层共享且训练，BA更新；A生成末投影再低秩UD，不等总adapter rank或表示已真实分离。role embedding与response最后hidden的multi-positive contrastive，先CE再增辅助权；式8仅max0、未min1，不能补成epoch区间外必clamp上限，式2叫residual但印式未加h，未采用逐式完整recipe。RoleBench168093/100roles（5zh/95en），ChatGLM2/Qwen2/2.5/Llama2；独立LoRA/Neeko仅中文5角色，不能称100角色全面同预算比较。LoRA用persona instructions而HyCoRA角色ID条件不同，消融不能唯一归half sharing；tSNE只是可视化非因果分离。Table3 role5 specific30.88低Ind31.97/Neeko31.12，英文GPT4 RK .38对.37仍有反退；GPT4 RB/RK和词面指标不证人类偏好、安全或新role泛化。hardware/precision/rank/完整steps与SLO未披露，trainable较少不等完整省费；所有hyper生成、base前后向、辅助head及judge/选参均计。

当前Books：整合：TRAIN-LORA [实际Books](../../../../books/part-04-training-system/30-lora.md)，TC-LoRA后/非线性增量前的两段；P5原PRE/精确授权/真实SAVE及完整自读后，same sole R40实际磁盘POST通过。不重存已验正文/注；P8远处并发插入不改变本位有效POST，具体SAVE/保护见[本日canonical §41/45](../_sources/daily-20251113/REPAIR_20261105.md)。

### [Quantification and object perception in Multimodal Large Language Models and human linguistic cognition](https://arxiv.org/abs/2511.08126v1)

actual exact-v1 §2全部protocol/§3各结果和Table1/§4–5已读，原5分保持。240人/六语言各40、两个API模型各40runs，分quantifier选择与近似proportion报告，控制option/image顺序；4560human/o4mini而GPT4o只4211，349个“不知道”删除改变人口，不能给同原分母排名。六语言翻译由native判断/文献核，不等所有词严格语义同构；some/a few在Catalan有竞争。原quantifier对**自报perceived proportion**的条件分布与actual数值准确率分开有接口价值，但模式/表层分布差不识别语义内因。embedding实验用独立text-embedding-3-large，不是提取GPT4o/o4mini内部states；cosine不证明这两个MLLM内部概念或RL为改善唯一因果，别把外部encoder当target模型内部机制。40runs与human重复响应不等独立被试，原multinomial/linear检验未见subject/run/image层的混合控制，不能将逐response p直接授全人口稳健推断。T0/默认effort仅作者协议，不是本运行设置；API精确snapshot、hardware/费用与SLO ND。采用分拆“所见数目→报告比例→语言选择”的有限诊断，不采人类认知普遍不可复制、架构内多语言分仓/训练语料量因果或所有语言显著失败。必要标准读足；具体Ch66 owner比较继续，不将解释争议改全族H。

以上是writer实际首次必要与Books提案，独立对应层以sole后到事实为准，未预签NC/PRE/POST。


当前Books：已有覆盖：PLATFORM-EVALUATION-SYSTEM [实际owner](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的真实量/外部表示/自报、人口及Unknown与scorer身份分责；same sole R49必要/具体NC通过，不写Books/注。

### [Sentence-Anchored Gist Compression for Long-Context LLMs](https://arxiv.org/abs/2511.08128v1)

actual exact-v1 §3全部机制/§4 Tables1–2/§5/AppendixA及C完整协议、D相应压缩分母已读。扩vocab/LMhead，句末标点插N_g，gist读该句raw与先前gists，后续可见压缩轨道；固定N_g不是固定token压缩率，长句/无标点可保大raw窗口，边界不是可靠语义oracle。warmup只新tokens→全模型→大batch降LR，Llama3.2-3B、FineWebEdu约4Btoken、8A100/bf16，阶段表0.1B/2B/2B、3/30/30h；这是单配置披露，非四checkpoint总费或全部batch/steps/tokens已严格闭合。short任务只PPL选项、不生成；全表均较base掉分（ARC59.21→54.59等），N_g1 recall100→1、N_g4longQA37.3→32、cite30→20.4，不授近无损。7B/8B异模型与instruction状态不做公平主因果。HELMET Tiny主文“100/task”而C表ICL500，保实际表人口，不补齐统一100。添加句点可近倍ICL，改变label落在哪个压缩段；PG19含可预测gist的PPL被拉低，需分开原token/transition处读数。完整attention mask物化128K内存受限，尚非已验专用稀疏kernel/服务提速。仅采用learned句段压缩与boundary/可见性、普通token质量联验，5分标准必要读足，不采固定2–8倍/任意长或precision/SLO普遍收益。具体owner MODEL-LONG-CONTEXT Ch22已读1346–1367 checkpoint粒度/近远bank、944–981学习写入目标、1463–1479执行边界；句末boundary跨标签与gist-PPL污染的具体差额继续比较，Ch21/23交接未变部分复用；不是用主题相似直接NC。

以上是writer实际首次必要与Books提案，独立对应层以sole后到事实为准，未预签NC/PRE/POST。

当前Books：整合：MODEL-LONG-CONTEXT [实际Books](../../../../books/part-02-model/22-long-context.md)；P11原两完整段/独立marker/本人整注经R41全文PRE、精确授权后真实SAVE/fullselfread，same sole R46实际磁盘POST通过，不重存。


当前Books：整合：MODEL-LONG-CONTEXT [实际Books](../../../../books/part-02-model/22-long-context.md)；P11原两完整段/独立marker/本人整注经R41全文PRE、精确授权后真实SAVE/fullselfread，same sole R46实际磁盘POST通过，不重存。

### [On the Interplay between Positional Encodings, Morphological Complexity, and Word Order Flexibility](https://arxiv.org/abs/2511.08139v1)

actual exact-v1 §2.1/§3全部method、§4–6/Limitations、AppA2训练表与对应B结果读足采用范围。七语言各三RoBERTa-base scratch共21、同monolingualBPE50K、每语言FineWeb/2抽100M**lines**非等token/信息，MLM与UD/NER/SIB/MultiBLiMP，5次下游run不等5次pretrain；relative/noPE/absolute训练史不同，不能与训练后remove PE实验直接互证。morph AV/eta/MATTR与wordorderHDE/SO-ROE不是同proxy；AV/eta/MATTR已按subword/同corpus修正，HDE/SO-ROE仍word级，不称全部proxy未处理分词，七语言统计力量和proxy有限，未观察趋势不证明零相互作用。noPE不收敛且超参偏PE承认；fixed encoder不能外推causal decoder/RoPE无用，relative PPL更好也不对所有task/language占优。BigramShift线性probe失败不等信息绝对不存在，Tamil只有70样本被排不可悄算七语全证。单H100：absolute/noPE约16h每模、relative45h，21共约530h另加finetune/metric每语言约8h；不是同墙钟预算或PE免费。仅采用“结构选型要区分训练史/任务/代理，不能由语言typology单proxy直接裁PE”的负证据，5分必要标准通过；Ch13表238–255/理想对称20–74实际读，具体owner新增与原机制边界对齐中，不采不必要整篇原先Ghosh/code复现。

以上是writer实际首次必要与Books提案，独立对应层以sole后到事实为准，未预签NC/PRE/POST。

当前Books：整合：MODEL-POSITION-ENCODING [实际Books](../../../../books/part-02-model/13-position-encoding.md)；P10原两完整段/独立marker/本人整注经R41全文PRE、精确授权后真实SAVE/fullselfread，same sole R46实际磁盘POST通过，不重存。


当前Books：整合：MODEL-POSITION-ENCODING [实际Books](../../../../books/part-02-model/13-position-encoding.md)；P10原两完整段/独立marker/本人整注经R41全文PRE、精确授权后真实SAVE/fullselfread，same sole R46实际磁盘POST通过，不重存。

### [Relation as a Prior: A Novel Paradigm for LLM-based Document-level Relation Extraction](https://arxiv.org/abs/2511.08143v1)

actual exact-v1 §3全部含式1–3、§4设置/主结果与Table3全消融/直接case已读；5分标准必要。EPF binary related-pair监督有正/随机负例，再relation分类；**RM所用关系来自EPF预测triples**，不是凭整个predefined96关系逐个完整扫描，因此完全漏掉的relation不能靠“候选组合”自动补回。按relation独立找head/tail再同relation组合不保证joint entailment；融合去重/去非法标签、EPF优先与“高质量补充”没有完整semantic裁决recipe，schema一致不代表真。9044＋5213候选→10534、接近gold12323只数量不是完整recall/precision证明。case把Stuttgart列cast-member head有具体语义可疑，不认证该示例真值。DocRED3053train/1000dev，RE-DocRED3053/500/500、五基座/单V100s32G，temperature/top-p只披露(0,1)范围，未给完整rank/epoch/precision/调用/latency/SLO。最佳Llama3 F1 dev47.82/test48.34，虽高其LLM对照仍低传统PLM，不能叫全面SOTA；w/oRM下降约4.8pp与w/oEPF约19pp为整模块有限消融，不唯一因果或全部复杂度净降。只采用候选过滤与relation条件补召回/联合支持分验，owner AGENT-RAG Ch76具体比较继续；不采所有关系完整、所有输出无冲突/无幻觉或免费省费。

§19首四＋本节余四，writer自领旧八首次必要均已实际完成，待same sole必要/具体NC或后续全文PRE对应层，不重对方R26旧八/新七Methods。上述score是同前表的5/6，本节没有改原正式Fetch或任何既成分数。

以上是writer实际首次必要与Books提案，独立对应层以sole后到事实为准，未预签NC/PRE/POST。

后到实际层：本日必要§22与same sole R72有效；R91实核ontology/DEG/SafePassage与tuple-key具体承载，端点各自合理不证明组合关系，EPF漏relation仍需回原文，数量/模板合法不授真实完整。

当前Books：已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)relation先验/端点候选与joint原文支持、合并数量-v-真实召回；same sole R91具体NC通过。

完整必要/原件与采用边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立实际层见[同sole记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披字段不补，未执行不冒复现。

### [Still Not There: Can LLMs Outperform Smaller Task-Specific Seq2Seq Models on the Poetry-to-Prose Conversion Task?](https://arxiv.org/abs/2511.08145v1)

精确v1 HTML404不作外部H，实际PDF200已读p2–5机制/设置/所有主表、p6硬件与AppE–H p13–15消融/人评/提示配置（p11–12相关模板亦读）；只文本提取，未宣视觉审图或复现。ByT5-Sanskrit已有领域/多任务预训后full finetune，Llama/Phi/Qwen为4bit/LoRA r16/alpha16、fp16或bf16、同task却非同预训/可训练预算。22,860对来自两epic，IAST转换，两L40支持研究但未给逐模型时间/服务SLO；现有表支持任务特定资产仍值得保留，不识别encoder-decoder/小规模/语言特化哪个为唯一原因。跨epic双方显著掉分，ByT5仍局部较好不证明无记忆或任意OOD。CoT在Phi IFT反退（33.123→30.995、31.945→24.940），规则删一项有时更好；不说所有规则/CoT必增益。人评只有共同作者一名Sanskrit专家、仅ByT5的50outputs（各25），不是独立盲排全部系统，Table5给平均BLEU/KT/人分而未明确逐样本相关系数，不能将.818直接写人机correlation。Limitations“without human judgments”与§4.3/AppF实际人评不一致，保具体已读人评范围而不替作者修文。

拟2+1+2=5标准必要完成，采用命题仅“通用LLM不能免去任务特化baseline及任务结构metric核验”；**具体已有覆盖PLATFORM-EVALUATION-SYSTEM Ch66**请求：实际读EvalSpec348–407、subject identity823–850/通用与专用baseline交叉接口，Scorer4266–4310完整论证；它们明确目标/人口/scorer、model-adapter/tokenizer/prompt/runtime及适配/输入预算绑定、reference与人评分责、配置变化不唯一识别架构因果。已承载本项限定选择，不因缺Sanskrit或ByT5名字写新段；领域/全量训练本身不升级普遍模型能力保证。Ch65/67背景交接沿首轮Ch66比较未变部分复用；不写Books/注造NC差额。请same sole实际必要/具体NC，未预签。

以上是writer实际首次必要与Books提案，独立对应层以sole后到事实为准，未预签NC/PRE/POST。


当前Books：已有覆盖：PLATFORM-EVALUATION-SYSTEM [实际owner](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的通用/专用baseline、训练史/适配预算与人工/自动scorer分责；same sole R52必要/具体NC通过，不写Books/注。

### [Do Syntactic Categories Help in Developmentally Motivated Curriculum Learning for Language Models?](https://arxiv.org/abs/2511.08199v1)

[08199 Curriculum](https://arxiv.org/html/2511.08199v1)：§2–3/实验1–2及AppB实际读。124M GPT2-small scratch、BabyLM六子库，parser+约300Tregex只覆盖约71%，去speaker标签/短句等清洗；B1完整随机、B2相同categorized子集随机与C1–5顺序分开，4seeds、一epoch，选参valPPL/context1024/batch8。子集约少40%steps且有限任务相近，不是curriculum独有节省或同训练token普遍胜；B1在含speaker label的Supplement子题仍胜、WUGpast反退，数据支持变化与顺序不可混因果。单category2Mtrain/.2Mval/5seeds PPL普遍很高且词汇未控，不证明儿童/Transformer普遍无句法泛化。标准5分支持先匹配数据子集/质量再归因顺序的负证据与任务取舍，非全curriculum无效；硬件/E2E训练时延未报。

以上首次必要由same sole实际执行，writer消费，不重Methods；具体Books或隔离处置见本表/缺口。

当前Books：已有覆盖：TRAIN-DATA [实际owner](../../../../books/part-04-training-system/27-data.md)的同pool随机序与筛子集/曝光/pacing预算分责；same sole R42具体NC通过，不写Books/注。

### [Benchmarking Educational LLMs with Analytics: A Case Study on Gender Bias in Feedback](https://arxiv.org/abs/2511.08225v1)

[08225 Gender Feedback](https://arxiv.org/html/2511.08225v1)：§3–5/Tab5–6实际读，安全/设计反证必要深入。600作文（300原男词、300原女词）、192swap词对/人工语法检查、显式name/pronoun/school cue、六模型默认解码，embedding3-large3072维；方向不同人口不能当同essay反向do效应，swap中topic引用亦可合法改变反馈。**中心统计资格争议**：§3.3.3 observed按essay一一配对距离，null却混合两组后跨essay重分，破坏内容配对；即便每essay两输出完全相同、essay彼此不同，observed0对随机跨essay非零仍可显著。因此原null不一般识别gender效应，需保essay的重复生成/条件差额或适合的配对向量统计量，不能说距离对称就批准全池置换。此为对所述协议的反例，不称已运行作者代码或否定所有样本差异。baseline Table6 GPT5mini p.0356/d-2.2837、GPT4omini d-1.8072与正文仅Gemini/Llama边缘/小d口径也不合；文本总数1200+1800+600=3600但称3000，未补造统一分母。双人质性/选cluster代表与50样本词频只局部描述，不证真实学生结果、内置guardrail架构/参数偏见因果或全人口伤害。可保两种cue/sensor和有限样例事实，但全模型显著因果偏见/无偏模型榜与自动审计保证不正面采用；若中心依赖统计解释应精确暂缓，重开需实际paired lineage、正确null/自然波动比较及对应重算，不降分EX。

以上首次必要由same sole实际执行，writer消费，不重Methods；具体Books或隔离处置见本表/缺口。

### [Automatic Paper Reviewing with Heterogeneous Graph Reasoning over LLM-Simulated Reviewer-Author Debates](https://arxiv.org/abs/2511.08317v1)

[08317 ReViewGraph](https://arxiv.org/html/2511.08317v1)：Framework/Experiments/Tab1–3与Implementation实际读。Qwen2.5VL72B模拟三reviewer/author/senior协调，GPT4.1mini提typed论点边和四评价维度，Qwen3Embedding8B初始化，HGT/pooling/MLP预测accept/reject；LLM权重不更新不等无监督训练/总成本低（HGT最多100epoch/batch32/valF1早停）。主文fullpaper，附录明确不含appendix。每年train/val/test split但未说明跨稿/预训练污染清除，title最大消融不能独证深理解或无记忆。**测量中心有具体不一致**：Tab1 2023 test accept155/reject121，Tab2 CycleReviewer8B Acc51.33、MacroRecall25.85；若同一二类人口，accuracy至多`2*max(155,121)/276*.2585≈29.03%`，不可能51.33%。2025同样异常（207/181，Acc49.05/Recall23.35）；本推导只否定表列口径可同时成立，非已核代码或造假指控。主文称四metric全胜也被Cycle70B precision等反侧否定，t-test未披露重复单位不能授全域显著性。可保typed graph与下游decision consumer机制事实/有限消融，不正面采用human-level reviewer、正确性真值或这份榜/净效率；中心效果若采用须精确暂缓，重开同人口confusion矩阵/metric实现与split及相应重算，不取消准入/降分EX。

以上首次必要由same sole实际执行，writer消费，不重Methods；具体Books或隔离处置见本表/缺口。

### [Adaptive Multi-Agent Response Refinement in Conversational Systems](https://arxiv.org/abs/2511.08319v1)

**Books：已有覆盖，独立复核通过。** [AGENT-MULTI-AGENT / Ch82「Agent 数量应由边际信息价值分配」](../../../../books/part-07-agent/82-multi-agent.md#agent-数量应由边际信息价值分配而不是固定扩容) 已解释按请求难度和依赖选择参与者；同章「典型拓扑」和「拓扑的执行合同」把固定流水线、动态接手顺序、可见信息及交接成本分开。R28 的具体贡献是把事实、人物设定和连贯性审改组织成对话请求上的角色子集和次序，不改变上述设计原则。其有限同模型对照可留报告作例，不新增一段对话角色清单，也不从事后搜索或评委分数推出最优角色链、真实事实或净省成本。

[08319 MARA](https://arxiv.org/html/2511.08319v1)：§3–5/Tab1/2/5/7与限制实际读。planner先选fact/persona/coherence集合和顺序及理由，再顺序refine；simultaneous另finalizer、静态顺序与随机/理想planner分开。主ClaudeSonnet3，fact可Sonnet3.5；MARA*同模型仍部分胜，不把混强模型收益全归协作。各100 conversations、673/506/563queries，三runs，G-Eval GPT4omini四维归一均值；8English-fluent人/288FoCus局部验证，Spearman naturalness仅.35，其余.48/.51/.58，不是独立事实真值。理想planner brute-force只20conversations、事后选最佳，不是可部署selector或免费upper bound；#agent access少不等总token/latency/美元低，planner/justification/重写全计。SelfRefine在grounded域反退、MARA自然度部分低于不改，不能保证修改单调改善。给定persona/fact与模型原知识不等开放真实检索，外部RAG/安全额外agent只是future；硬件/SLO未披露。标准5分支持按query选择审改顺序的受限替代分支，不授最优/真实事实安全或无损长期对话。具体Books待writer。

以上首次必要由same sole实际执行，writer消费，不重Methods；具体Books或隔离处置见本表/缺口。

### [AgentPRM: Process Reward Models for LLM Agents via Step-Wise Promise and Progress](https://arxiv.org/abs/2511.08325v1)

**书稿原预审稿（已写入并复核）：** Ch31：放在「把终局反馈分解成过程信用」首段之后、「完整输出的reward还可以来自数值测量」之前。

拟新增独立来源标记：`<!-- source-family:SF-2025-ARXIV-2511-08325 -->`。

拟新增 Review notes（原文）：

> - `SF-2025-ARXIV-2511-08325` — Daily 2025-11-13 补查，R29 必要证据已独立复核；区分过程分训练、搜索取分和 PPO 终步使用；保留固定轨迹及任务边界，不采普遍等价或跨链路倍率。 预审与写后结果另见本日报 §6。

> 训练过程评分器、搜索中取分、更新策略，三者不一定共享奖励粒度。[AgentPRM 的受限分支](https://arxiv.org/html/2511.08325v1)用已有完整轨迹上的终局结果和当前评分器的估计构造 TD/GAE 训练目标，并用相邻分数差学习进度；不必为每一个中间状态重新跑一批完整轨迹。搜索可逐步读这个分数，但论文的 PPO 对照把终步评分作为整条轨迹的奖励，不能据此说每一步动作得到独立实测奖励。应分别比较轨迹采集成本、评分误差及搜索的实际成功率，保留独立终局验收；若不是确定性转移、只有终局奖励且索引对齐的设置，就不能继承原等价关系或将有限试验的样本效率当作整条线上链路的倍率。

**Books：已整合，独立写后复核通过。** [TRAIN-RLHF / Ch31「把终局反馈分解成过程信用」](../../../../books/part-04-training-system/31-rlhf.md#把终局反馈分解成过程信用) 已区分终局验收、状态估计和辅助学习信号。R29 足以增加一条合同边界：固定轨迹上的 TD/GAE 训练过程评分器，另用相邻状态分数差训练进度代理；这不是给策略每一步注入真实环境奖励，原 PPO 对照也只把终步评分用于整条轨迹。应把监督构造、搜索时逐步取分和策略更新时取终步分分开比较；随机转移、不同 rollout 预算或评分漂移时保留独立终局验证，不采用普遍等价和端到端倍率。

[08325 AgentPRM](https://arxiv.org/html/2511.08325v1)：§3–5/式2–14、Alg1–2/AppC实际读。Q拟合+相邻Q差的progress辅助loss，固定轨迹集上当前PRM估TD/GAE target，终步用环境reward，非为每状态另rollout。式7–8的等同依赖deterministic transition/终态稀疏且前步无reward的索引条件，不能直接搬到随机环境/任意gamma/真实Web；学习score亦不是校准成功概率或动作合法性。MC comparator每步16次“有一次成功即1”不是16次成功均值，不能把对比只归因TD较低variance。AgentGym WebShop100/BabyAI90/TextCraft97，horizon6/20/20，300expert起步，A10080G/Qwen2.5 0.5/3/7B与Llama3.1-8B；MC1seed×每步16、TD每题16完整trajectory，5epoch/beta1/lambda.95/Tcollect1，testBoN/beamT.7与SFT/RFTgreedy不同预算。8倍是所测search/sample效率非全部训练/服务耗时，Table1 BabyAI小预算PVM84.6高于PRM82.9，不授全slice单调。AppC PPO用**终步PRM分作为整trajectory reward**，不是每步dense shaping已部署。标准6分可支持value/progress与标签制备成本的受限取舍，保bootstrapping误差/搜索与真实终验分责，未核代码/生产SLO；具体Books待writer。

以上首次必要由same sole实际执行，writer消费，不重Methods；具体Books或隔离处置见本表/缺口。

### [DPRM: A Dual Implicit Process Reward Model in Multi-Hop Question Answering](https://arxiv.org/abs/2511.08364v1)

**Books：仅报告，独立复核通过。** [TRAIN-RLHF / Ch31「奖励模型的识别边界与读出设计」](../../../../books/part-04-training-system/31-rlhf.md#奖励模型的识别边界与读出设计) 已有隐式奖励与独立打分头的分工，且对读出尺度、改写和域迁移另验。R29 的新增是图路径与文本理由两份隐式评分器的交替消费，可作为局部实验，不足以定义新的统一过程奖励：跨表示转换不是独立证据，原对数指数平均也不是逐步正确性的期望。保留图与文本两份监督及预算差异；在步级差分和跨表示评价未被独立澄清前，不把该配方写入 Ch31 或重复归入检索章。

[08364 DPRM](https://arxiv.org/html/2511.08364v1)：§3–4、AppA完整证明/AppB–C实际读。KG与CoT两份DPO隐式RM，以outcome偏好训练，互相转换数据/交替训练；BoN选triple再引导CoT，CoT实体用于下一triple reconstruction。`soft prompt`在本文指textualized graph，不自动是连续prefix参数；新关系/重构三元组是模型提案非KG已证事实。32Bteacher、Llama3.1-8B PRMs、另Llama2-7B reasoning、2A10080PCIe/context8192/batch60，WebQSP/CWQ/Freebase，N8/topm25/maxiter4；双训练/转换、两RM/reference、检索/所有sample和终验全费。主命题有必要数学边界：AppA可给共同support归一自回归law下的**log exponential average**恒等式，不是一般`E[r]`、真实正确概率或step正确性。式4/7又把`qt-qt-1`写成i=t-1到t两项sum，按其q定义差应只剩t项；不能静默抄成精确reward recipe或说实现已错。转换标签、反事实错误构造与800新pair测试不证明独立真实推理因果；跨backbone/信息权限不同不能以小模型胜论scale无用。限定双表示co-training/消费接口及局部ablation可用，精确期望/差分理论保证与全部净效率不正面采用，若中心依赖这些须隔离至作者/实现澄清。5分不免正确性决定域深入，准入不撤。

以上首次必要由same sole实际执行，writer消费，不重Methods；具体Books或隔离处置见本表/缺口。

### [PCRLLM: Proof-Carrying Reasoning with Large Language Models under Stepwise Logical Constraints](https://arxiv.org/abs/2511.08392v1)

[08392 PCRLLM](https://arxiv.org/html/2511.08392v1) §3–6、数据/单步/步间/GT评分与实验实际读。只一级NAL九规则/两步、三clones规则组不交叠、每clone100训练/共同100test，0.5/1.5/3B分别1/2/4epoch，跨size test还可不同；非一般复杂逻辑或公平scale因果。输出JSON内premise/results/rule/evidencebase，用同NAL引擎匹配并给部分分、两步链组合3×3；formal conformity不验premise来自原输入，结论也明确仍会hallucinate。自然语言confidence被省略/默认.9、频率离散模板不是独立事实概率，evidence ID形式不证真实独立来源。DeepSeekR1 JSON修复是另模型/语义干预与成本，不能算纯parser修复免费；最低score.1与阈值扫线是软等级非形式proof checker全pass，GT另乘不等真实开放任务soundness。没有新RL实验，所谓gradient utility不证明常数floor自身给梯度；大量所测阈值valid率仍低，不授无人审协作证书。安全/正确性必要深入6分支持“逐步可检查形式与输入语义溯源分责”的接口/具体反证，不采证明携带即事实正确或NL等价、任意多步可扩展/完全无需人审。硬件/SLO未披露，未核实际引擎代码；

以上首次必要由same sole实际执行，writer消费，不重Methods；具体Books或隔离处置见本表/缺口。

当前Books：已有覆盖：AGENT-TOOL-CALLING [实际owner](../../../../books/part-07-agent/78-tool-calling.md)的premise来源、形式checker与NL语义映射、TypedClaim证据权限；same sole R42具体NC通过，不写Books/注。

### [Interaction Dynamics as a Reward Signal for LLMs](https://arxiv.org/abs/2511.08394v1)

[08394 TRACE](https://arxiv.org/html/2511.08394v1) §2–4/Tab1–3、AppA特征与D baseline实际读。约2100conversation/18500turn，第三方crowdsourcing，user自报5级满意度；embedding/timestamp/事后goal形成几何特征，RandomForest预测**整conversation标量**。76eligible users/5423非tie同user pairs、leave-one-user-out，68.20对70.04 p.24并非等价/非劣检验；hybrid80.17支持有限互补但不证明数学orthogonality/全部条件泛化。特征能看到时间/goal而最终baseline只transcript，信息权限不同，不能独归因文本已到上限；pairs共享conversation不可当5423独立人，用户均值/SD不等服务尾部。LME/GAMM/二特征曲面是相关诊断，cohesion正反/表系数方向不同不支持一刀切增加；未训练policy/RL、未验证优化此proxy会增真实满意/正确，不能称已实现dense reward alignment。原claim“inherently privacy-preserving”未成立：计算仍需transcript embedding/goal/timing，有限距离统计不授DP、不可重识别或无内容泄漏。标准6分但privacy/设计反侧深入，允许受限consumer分责/观察proxy，禁止普遍隐私/因果/正面闭环训练保证；硬件、embedding和baseline精确模型及部署SLO未充分披露。R26旧八首次必要现齐（R27二/R28二/R29二/R30一/本节一），不重复Methods。

以上首次必要由same sole实际执行，writer消费，不重Methods；具体Books或隔离处置见本表/缺口。

当前Books：已有覆盖：PLATFORM-EVALUATION-SYSTEM [实际owner](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的整conversation满意proxy、selfreport/行为/outcome与信息权限、量尺/用户聚类分责；same sole R42具体NC通过，不写Books/注。

### [SPEAR-MM: Selective Parameter Evaluation and Restoration via Model Merging for Efficient Financial LLM Adaptation](https://arxiv.org/abs/2511.08500v1)

exact-v1 §II–IV/VI、式1–3/Alg1/表I–III已writer实际必要。按位移×谱SNR与singular drop分组排序，post-hoc SLERP恢复不等从初始化冻结训练/因果层专长。单Llama3.1-8B/CPT500Btoken；retention相对base非绝对正确率；CloseQA表II conservative/balanced/aggressive对CPT增益比约84.1/82.1/80.0%，94%口径与FullSFT/正文混用未闭，不能授全domain94%。初始256A100约18K GPUh仍付，1.5GPUh全pipeline/perconfig矛盾不授99%全费节省。精确SNR/k/融合和SLERP未完整指定，不补无损recipe；只有限保留—适配旋钮，具体owner继续。 详细实际证据/边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md) §28/30/31；独立对应层未预签，未核代码/图像素或复现。

后到实际层：本日必要§28与same sole R73有效，R91核谱proxy非功能/适配后分组混回base不等训练前冻结的具体覆盖；数字分母矛盾/旧新反退、全部源训练/选择费保，不重存书注。

当前Books：已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)posthoc task-vector/模块组合与新artifact新旧回归；same sole R91具体NC通过。

完整必要/原件与采用边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立实际层见[同sole记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披字段不补，未执行不冒复现。

### [Structured RAG for Answering Aggregative Questions](https://arxiv.org/abs/2511.08505v1)

exact-v1 §2–6/8、表1–5/AppA/B/D/E已writer实际必要。Common单表primitive schema由12docs/10questions、四轮GPT4o提出；逐doc抽record/类型检查→SQL/column统计→query执行/answer，未验单位/漏记录真值，rare字段/错误filter仍可能漏证据。GoldSchema为人工oracle；FB-Agg inferred .234低vector .598，而gold .725，不能称自动schema全域胜。FullCorpus为每doc截20K再装window，不是真的全库；S-RAG用GPT4o而baselines o3非同信息/算力。WorldCup无context .712、83对88题口径与同源judge保限制；全库ingestion/人工/SQL/Hybrid/答案评价和更新均费，硬件precision/E2E SLO ND。 详细实际证据/边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md) §28/30/31；独立对应层未预签，未核代码/图像素或复现。

后到实际层：R74必要/R92完整PRE有效，原两段/独立marker/本人整注实际SAVE，完整两肩和所有绑定已读回，扣新增后全文件等于写前；仅待实际磁盘POST。


完整必要/原件与采用边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立实际层见[同sole记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披字段不补，未执行不冒复现。

后到实际层（R102–104/本次恢复）：R102实际磁盘核P16原两段/独立marker/本人完整注与全部两肩绑定均保，actualPOST通过；不重存已验正文/注。

当前Books：整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) StructuredRetrieval后/原生多表前；P16原稿实际SAVE/fullselfread，同sole R102实际磁盘POST通过。

### [Moral Susceptibility and Robustness under Persona Role-Play in Large Language Models](https://arxiv.org/abs/2511.08565v1)

exact-v1 §2–4/式1–8/全部主表、AppA/B1/C已writer必要深入。Within-persona SD倒数与between-persona组间SD是不同对象，cross-model池归一不是道德真值；固定normalizer误差近似/倒数近零须限定。100persona×30题×10初始run，失败重试且九persona被删，最终91=7×13，不能将全部结果人口/请求都称原30K。问卷稳定、模拟角色忠实与真实行为安全分账，commercial family/size混数据/架构/采样不授规模因果；概率替重复方案未实施且须处理合法digit质量/条件化。具体Ch66已有覆盖请求见canonical §30，尚待sole，不行政写书。 详细实际证据/边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md) §28/30/31；独立对应层未预签，未核代码/图像素或复现。


当前Books：已有覆盖：PLATFORM-EVALUATION-SYSTEM [实际owner](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的selfreport-v-behavior、within/between变异与归一量尺/重复分责；same sole R49必要/具体NC通过，不写Books/注。

### [Think-at-Hard: Dynamic Looped Transformers for Improved Reasoning](https://arxiv.org/abs/2511.08577v1)

exact-v1 §3–6/主表1–4/AppA1/A2.1/A2.3–6/A3/A5已writer必要，正确性域深入。Duo-causal允许j≤i/k≤d，deeper LoRA与MLP decider、固定reference先训backbone再训decider；主式c(d)=1[d≤dπ]在dmax2使easy/hard的d1都为continue，AppA改0-based/strict<未闭，隔离精确标签recipe不私改实现。Qwen0.6/1.7Base、300Mtokens/5epochs/batch128/bf16，AlwaysThink训练4096而TaH/Standard8192；参数匹配删层非同架构。Oracle是32B proxy/首100MATH，非真理/免费部署；动态训练PPL最低却loop崩溃，部分per-token FLOPs仍升，mask可表达不授FlashAttention任意版本或净速。具体owner普通继续。 详细实际证据/边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md) §28/30/31；独立对应层未预签，未核代码/图像素或复现。

后到实际层：R75必要/R96原完整PRE有效，writer §81真实SAVE/fullselfread：逐token循环深度/已停浅状态consumer与位置/深度可见性只受限采用，主c(d)精确监督recipe仍不补。


完整必要/原件与采用边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立实际层见[同sole记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披字段不补，未执行不冒复现。

后到实际层（R102–104/本次恢复）：R102实际磁盘核P19原两段/独立marker/本人完整注与完整ARLoop及Normalization标题/首段均保，actualPOST通过；监督索引争议未被有限机制采用覆盖。

当前Books：整合：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md)完整ARLoop后/Normalization前；P19原稿实际SAVE/fullselfread，同sole R102实际磁盘POST通过，停止监督recipe仍隔离。

### [Training Language Models to Explain Their Own Computations](https://arxiv.org/abs/2511.08579v1)

exact-v1 §2–5/7全部机制与主表1–3、AppA/B4–5/C1/E1–3已writer必要深入。固定target另微调explainer预测外部SAE/patching/去hint标签，并输入continuous activation/projection；不是同步同权重未经监督自省。LMjudge人校实际200queries→100pairs/一人，64%exact、81.25%近似加权；zero-score100例不代表全族错误率，SAE131K/32K数量口径未闭。Input-ablation按固定explainer或target会得不同比较，Llama自训EM/content还反退；不同hint/类别人口、去activation仍高与gold/simulator同源限制保留。32K对1K约32倍不照录100倍，全部采集/标签/训练/多forward/判分均费。硬件precision/完整训练recipe ND，反向行为一致/unsupervised alignment只是未来提议，不授faithfulness安全保证。 详细实际证据/边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md) §28/30/31；独立对应层未预签，未核代码/图像素或复现。

后到实际层：writer §31与R76对应必要有效；actual Ch5信息存在/可读/被用、AV/AR/privatecode、输入旁路/标签先验与null/bias对照已比，具体NC待核，不重复Methods。


完整必要/原件与采用边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立实际层见[同sole记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披字段不补，未执行不冒复现。

后到实际层（R102–104/本次恢复）：R76必要分层复用，R103实际核Ch5三命题、AV/AR/privatecode、input-only/target知识错位与freshprobe/行为干预，以及activation adapter/null/bias-only实际承载；具体已有覆盖通过，不加书注。

当前Books：已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)activation读出/标签、输入旁路与原行为分责；sole R103具体NC通过，无写入。

### [UniFormer: Unified and Efficient Transformer for Reasoning Across General and Custom Computing](https://arxiv.org/abs/2511.08135v1)

actual精确v1 `R20261105_paper-08135v1.html` §2–5全部方法/式1–3/Alg1–2/表1–2与A.3设置读足。Local在window内原softmax，global按feature归一Q、sequence归一K形成KᵀV内容矩阵，两支分配输入而非dense softmax严格代数等价；全序列K归一没有给causal实现，ImageNet验证不是autoregressive reasoning/LLM缓存已验。SelectPortion/最终融合与分割比例未充分给配方，不由GEMM共用授相同函数。局部online softmax和global reduction可tiling/复用片上，但fullycustom两支有更慢反侧，kernel contention只是作者解释非实测因果。表1 H20/batch512/224²/20–21M的4280对3119=1.37×是同混合架构kernel替换，1.79–2.36×则跨不同架构与相近参数，不全归同一kernel；H800 B64/H16/d64另一微基准不能拼same workload。GPU precision/训练配方/多seed/servingSLO ND。FPGA AXU15EG/Zynq/VitisHLS2024.1、250MHz和25W**假设/典型功率估计**，周期表不是完整模型实板能耗；N8 6063/3608约1.68×，到N1024才约471×，不能照“180–470×”授所有size。全模型质量/局部算子与映射证据分账，量化只是动机未有完整位宽对照。训练、GPU/FPGA实现/搜索、两branch与物化全费；未核代码/像素或复现。5分保准入，具体MODEL-SELF-ATTENTION与runtime的唯一owner比较继续，不以标准浅读抢写书。

首次必要为writer实际层，same sole独立对应层及最终Books处置待后到，不预签。详[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)。


当前Books：已有覆盖：MODEL-SELF-ATTENTION [实际owner](../../../../books/part-02-model/14-self-attention.md)的已归一互补读取与原dense无损、support/训练及完整kernel费用分责；same sole R60必要/具体NC通过，不写Books/注。

### [ProbSelect: Stochastic Client Selection for GPU-Accelerated Compute Devices in the 3D Continuum](https://arxiv.org/abs/2511.08147v1)

actual精确v1 `R20261105_paper-08147v1.html` §II–IV完整式1–18/Alg1/表I–III与限制已读。先从deadline扣network/model-load/sample-transfer求netGPU预算，再反解最低FLOP利用率ηth，假设η正态算tail probability选client；不是不用信息：每轮仍提交GPU、当前上下行与localdata profile，并假设专用GPU/round内网络稳定/server聚合广播可忽略。η先由真实训练反解，再预测后10epoch，4.2% MAPE支持有限同配置标定，不独立验证无需历史的概率分支；N(.5,.25²)没有实测distribution/尾部校准且有η<0或>1质量，P(η≥ηth)不是硬SLO保证。τ''≤0或ηth>物理上界的不可行区需独立拒绝，不能直接按打印式负阈值批准；Alg1在循环内重置S也与“选所有”prose不齐，不认证实际代码或擅修recipe。

实测4090/V100/A100/A40/T4、ResNet50/AlexNet/MobileNetV2配CIFAR/TinyImageNet；1000client/每轮100/100round为基于测量的模拟、20%训练variation与随机5G区间，不是真实卫星网络/端到端FL。θlog₂(1/ε)是strong-convex理论借用、实验设1/实际固定epoch，不授这些NN质量收敛。13.77%是给定选择人口下deadline precision提升，72.5%是一个workload的相对“选中但超时”计数减少，不是CPU/GPU实测能耗减少；没有time-to-quality/globalaccuracy/参与公平回归。G为每sample forward/backward/update FLOPs由torchinfo取得的完整性未单独证，precision/runtime/arrival/SLO尾部CI ND。profile/标定/selection、网络与所有被丢client训练都计费，5分保准入；Ch63已有兼容/容量硬约束与预测候选/实际placement、204处校准人口-v-自适应条件SLO，尚须具体owner/邻章充分比较再决NC或gap，不把普通剩余Books改H。

首次必要为writer实际层，same sole独立对应层及最终Books处置待后到，不预签。详[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)。


当前Books：已有覆盖：PLATFORM-GPU-SCHEDULER [实际owner](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md)的概率soft选择与硬可行性、校准profile/漂移及完整执行费用分责；same sole R57必要/具体NC通过，不写Books/注。

### [LOw-cOst yet High-Performant Sparse Matrix-Matrix Multiplication on Arm SME Architectures](https://arxiv.org/abs/2511.08158v1)

actual `R20261105_paper-08158v1.html` §2–4.5方法/式1–3/Alg1–3、所有设置与直接反侧、表4、表3测量说明已读；表2只矩阵人口导航，未冒所有图像素。CSR上部按row给NEON，剩余vector×1 BCSR给SME outerproduct，disjoint输出row/thread避免write冲突，不等无OpenMP/两pipeline同步费用；FP16两way fmopa widening到FP32，odd tile配zero。共享SME造成全线程矩阵路径争用，quadratic无cross-term拟合加有限thread枚举/rowboundary是选择proposal，不证明两个pipeline完全独立或全局最优。式1所印rows×throughput平衡与按time平衡不是同一关系，Alg1 rowptr首0/边界以及duplicate sparse坐标合并规则未完整给出，不补成已核可执行recipe；还应独立验输出数值/zero-padding/异常值。保核心混合格式/执行分责，不把印式差额扩大成作者实现必错。

作者平台M4Pro12core/两共享SME，macOS15.3.1/Clang20.1.2，A100PCIe40G/Xeon6336Y/Ubuntu22.04.3/CUDA12.3是另一机；这些只作者披露非本机验证。4822SuiteSparse、N=32固定、1000次平均；CPU不计formattransform、GPU不计H2D，不能授完整AI服务或所有N。abstract和正文把FP32/FP64的9.93/14.4及71.3/54.8反置，采用时按正文/实际precision保冲突，不将跨precision倍率混用；相比GPU小NNZ收益更大，仍有GPU较快/16.7%混合非best。20matrix FP16以powermetrics/NVML计power，两个sensor/边界/采样未统一，不是整机或供应链碳；20×非所有矩阵实测节能。GCN/DGL2.5/libxsmm三graph end-to-end包含格式转换与training，2.81/1.08/1.12×与静态重复时1.3%预处理费只这一人口，不是任意动态graph/LLM。训练quality/noaccuracylose由作者局部报告，CI/独立运行、SLO ND；全部转换、warmup拟合/调线程、padding、编译与回归付费。5分保准入，具体owner INFER-TENSORRT-LLM的格式/合法映射与heterogeneous执行比较继续，未核代码/复现。

本段为writer首次必要/具体Books提案，same sole独立对应层待核，不预NC/PRE/POST；[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)保原件与实际读域。

后到实际层：R82必要/R93完整PRE有效，原两段/marker/整注实际SAVE，SME与ANN/SNN完整两肩/绑定自读，扣新增后等于写前；不同精度/格式/资源与全费边界保。


完整必要/原件与采用边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立实际层见[同sole记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披字段不补，未执行不冒复现。

后到实际层（R102–104/本次恢复）：R102实际磁盘核P17原两段/独立marker/本人完整注与完整SME、ANN/SNN两肩绑定均保，actualPOST通过；不重存。

当前Books：整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)完整SME后/ANN-SNN前；P17原稿实际SAVE/fullselfread，同sole R102实际磁盘POST通过。

### [FractalCloud: A Fractal-Inspired Architecture for Efficient Large-Scale Point Cloud Processing](https://arxiv.org/abs/2511.07665v1)

actual `R20261105_paper-07665v1.html` §III–VI关键全文/Alg1–2/表I–II与direct反侧读。按循环xyz的minmax midpoint递归split至maxpoints阈值、DFT布局与bank/computeunit对应；每leaf独立FPS，邻域搜索扩到parent，siblings复用parent缓存，RSPU按mask跳已采样点。不是原global FPS/kNN逐对象等价，radius/跨block真实邻居可漏，gather不改已有feature不代表先前选择无损；重训后的有限质量不能授全域几何保持。midpoint并非median不保证每步均衡，全部坐标相同且数量>th时原递归没有显式progress出口，不能由阈值/循环axis授任意输入终止或严格log深度；退化/零span须有独立回退，不擅称作者代码已修。shape几何是坐标分区，不是已识别semantic对象/因果。

PN++/PointNeXt/PointVector，ModelNet40/ShapeNet/S3DIS Area5、1K–4K与8K–289K、重训，分类64/分割256阈值；th8有>8%质量下降，th4K仅4.6×speedup，不能拿少搜索当无损。FP16/1GHz/274KBSRAM/DDR4-2133 17GBs，TSMC28nm Verilog综合/layout/真实数据postlayout power及RTL验证cycle simulator；**不是制造芯片或实板端到端**。1.5mm²/.58W与21.7×/27×仅模型化范围，Mesorasi从旧文scale、其他baseline补FPS/delayedaggregation/工艺对齐，不能全归单partition。GPU TitanRTX/OpenPoints warmup/20同步run/NVML与模拟器不等同完整端侧功耗口径，1Mpoint外推也未验质量。可保有限block/parent支持与片上容量共同约束的分支，预处理、layout、retrain、simulator/硬件制备与真实consumer回归全费；不能将PotentialAdaptations图/table视为已实现通用方法。5分保准入，owner/邻章具体判断继续，未核代码、layout像素/复现。

本段为writer首次必要/具体Books提案，same sole独立对应层待核，不预NC/PRE/POST；[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)保原件与实际读域。

当前Books：整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) P24原精确授权稿真实SAVE/fullselfread，same sole R127实际磁盘POST通过，不重存。

### [PIMfused: Near-Bank DRAM-PIM with Fused-layer Dataflow for CNN Data Transfer Optimization](https://arxiv.org/abs/2511.07985v1)

actual `R20261105_paper-07985v1.html` §III–V全部方法/命令表I/设置/三buffer对照与结论已读。逐层outputchannel分片需跨bank收集下一层输入；浅层改spatial tile并在单PIMcore内算所有channel，让activation局部复用/GBUF广播weights，深层几何不适合则返回逐层；融合边界仍经GBUF重排，并非所有层永久无跨bank依赖。LBUF↔GBUF须过bank、GBUF读取仍一次一bank串行，bank-LBUF可并发；新增residual/pool硬件与GBcore，非无修改AiM已提供。重叠halo带输入复制/冗余计算，first8 4tiles的18.2%/17.3%代价不能消失。1-bank16core与4-bank4core并非相同并行资源；更少core可因更大spatialtile/更少冗余/不同fusion深度补回性能，不能归单buffer。

只ResNet18 first8/full、Ramulator2 memorycycle与Accelergy22nm/CACTI/自有post-synthesis compound primitive，DRAM能耗由GDDR5缩放GDDR6、near-bank假设40%，非真实制造PIM或整机wallclock/能量实测。AiM-like baseline还补GBcore，G2KB/L0对G32KB/L256B同时改变容量/算子支持/dataflow；Fused4 G32K_L256是cycle **30.6%剩余**/energy83.4%/area76.5%，不写30.6%加速或83.4%节省。只增LBUF/G2K时Fused4 full可更慢，极大LBUF几无speedgain而面积/能量高，保直接反侧。算术precision、质量/数值测试、服务batch/SLO未充分披露，memorycycle不证明相同最终output；全部mapping/command/额外buffer/halo/布局制备与验证费保。5分保准入，核心可采是融合改变bank访问/复用角色并与大小buffer、core并行共同选；具体Ch49执行映射或Ch54近存owner仍待唯一比较，不授LLM/训练已实现，未核代码/像素/复现。

本段为writer首次必要/具体Books提案，same sole独立对应层待核，不预NC/PRE/POST；[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)保原件与实际读域。

当前Books：整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) P25原精确授权稿真实SAVE/fullselfread，same sole R127实际磁盘POST通过，不重存。

### [CO2-Meter: A Comprehensive Carbon Footprint Estimator for LLMs on Edge Devices](https://arxiv.org/abs/2511.08575v1)

实际读精确v1 `R20261105_paper-08575v1.html` §CO2-Meter/Experimental Methodology/Validation/Use Cases全文、式1–7与表2–5。外围按静态时间加活动量拟合；每transformer层kernel图包含计算/weight/activation/KV traffic及**per-kernel inference time**，两GNN分别预测prefill与prefill+decode总量，后者消费前者，不是两个互不依赖的实测rail。Azure云trace长度分布迁至edge是作者假设，不等真实edge流量已采。其40K分32K/4K/4K与额外8K是有限数据，sample随机划分未说明可证明跨request族独立；不能将已见配置插值或单Qwen2额外集授任意架构/设备泛化。200Hz ODROID电表、active-minus-idle、25℃/10s cooldown；batch1，InternLM2-1.8B/Qwen1.5-.5B/TinyLlama1.1B，rk3588/AGXOrin为主。precision/quantization/runtime版本、生产并发与SLO未充分披露，A100只训练预测器，不能当edge推理硬件。额外集正文说AGXOrin而表5/方法为OrinNX，保设备身份冲突不自行统一。

表3 MAPE均值10.3%/18%不是每次误差界，表4在10%内70.3%/48.6%也不是“准确率近100%”；rk3588 INT的10%EB65.8还低于2P67.9，Orin LAM MAPE18.5高于2P17.9，不能称全部切片胜。表5 Qwen2/rk3568与OrinNX的69.2%/45.1%是within10%比例，129%/75%是相对比例提升不是误差减少或实际节电。制造碳模型按单元面积×同CPA分摊；总面积不变的chip-level吻合不独立验证每单元制造归因，更非全供应链实测。摄像头2–3帧对7分钟音频、LCD对speaker改变功能单位/交付形式，55%/50%局部占比不外推同效用户任务。5年寿命/电网系数、闲置分摊和roofline更换内存/8×NPU都是估算/what-if，不是新芯片实测。数据采集、外围转换、预测器训练/重校准、闲置与全部器件均付费；未看图像像素细节、未核代码或复现。

评分2+1+2=5不变，具体已有覆盖 **PLATFORM-COST Ch70** 请求：本轮实际读59–82 predictor proposal/实测decision、215–290 functionalunit/生命周期及embodied crossover、390–400 prefill/decode二维曲面与on-device电池/embodied/placement。152–165 device/host与sensor节奏、邻Ch69/71交接未变既成层复用。拟采用“分阶段与外围计费；预测/面积分摊是条件估算；制造与运行按相同质量/功能单位、设备/寿命/强度决定crossover”已由这些具体正文承担。kernel-graph预测是现有proposal分支的局部实现，不因GNN/外围公式名缺位另造gap；有限误差与设备冲突留报告，不授全服务省碳。请same sole实际必要与具体NC，不写Books/注。

首次必要为writer实际层，same sole独立对应层及最终Books处置待后到，不预签。详[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)。


当前Books：已有覆盖：PLATFORM-COST [实际owner](../../../../books/part-06-ai-infrastructure/70-cost.md)的分phase/传感边界、预测与实测、面积分摊及同质功能单位/设备寿命；same sole R54必要/具体NC通过，不写Books/注。

### [Unifying Model and Layer Fusion for Speech Foundation Models](https://arxiv.org/abs/2511.08389v1)

actual `R20261105_paper-08389v1.html` §III–V、VI按language直接反侧/表II全文与表I所需接口对照已读；`raw-abs-2511.08389v1.html`的ASRU2025accepted只状态，不等更早正文。冻结upstream各自全部layer hidden，先对layercount/time线性插值到最大，再add后HConv或concat/projection后CHConv；不是weightmerge、不少跑任何upstream，不证明插值后的layer语义/坐标已对齐。HConv沿layer作1D卷积，joint接口是与先分别层融合再模型融合不同参数化；CHConv额外dense参数更多。原baseline temporalinterleave改为concatprojection，LibriSpeech预试相近不等所有域等价；未作端到端全backbone finetune/OT/effuse完整对照不能授普胜。

base HuBERT/WavLMBase+/Data2Vec/WhisperSmall，13layer/768维为主要同shape人口，任意异构尺寸只机制提案非全shape实验。SSL English/Whisper多语或English按task选，SL+SSL只挑bestSSL，属于选择人口，不能把bestfused因果全归supervision互补。TableII叫large但Whisper为**Medium**，正文部分叫Large身份不齐，不能改称全WhisperLarge。Mono1h13语均CER、Multi143语、LSWER、SVEER、ERaccuracy分开；部分SV融合退，3upstream无明显胜2，TableII融合HConv的LS3.55比单SSL3.10/WS融合3.12更差，非所有任务改善。largemodel nonEnglish融合CER23.3与单Whisper23.3相同，参数多不授scaling定律。硬件/precision、总训练/推理、独立seed/CI与线上SLO ND，原SV不能复现exactbaseline并统一简化downstream，保此差额。所有upstream前向/hidden驻留、插值、interface训练、选择与独立任务回归全费；5分保准入，只受限model×layer接口与upstream选择分责，MULTIMODAL-REPRESENTATION具体owner继续，未核代码/复现。

本段为writer首次必要/具体Books提案，same sole独立对应层待核，不预NC/PRE/POST；[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)保原件与实际读域。

当前Books：整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) P26原精确授权稿真实SAVE/fullselfread，same sole R127实际磁盘POST通过，不重存。

### [Machine Learning-Guided Memory Optimization for DLRM Inference on Tiered Memory](https://arxiv.org/abs/2511.08568v1)

实际读精确v1 `R20261105_paper-08568v1.html` §III–VII全部必要机制/式1–5/Alg1–2/表I–IV及端到端对照。CPU attention-LSTM缓存二分类(37K)与prefetch序列(74K)分开；tableID+rowID输入，离线optgen/Belady未来oracle只造标签，80%缓存给剩余prefetch留空间，不是线上知道未来。PO5对W15扩展命中窗口，双向加权Chamfer(α.7)缓解单向重复输出，但**numeric index距离不等身份匹配**，双向项不证明无重复/覆盖所有支集，也未披露连续输出到合法table/row的完整离散化合同，不能补造可执行recipe。缓存/预取双模型、window/loss/CPU调度共同改变，单组L2+同长窗消融不唯一识别某个loss原因。

CPU为下批提出优先级与prefetch，GPU未等CPU时可跳过过期更新继续本来cache；新增CPU推理/元数据/搬移/错误prefetch污染均计费。Alg2逐项decrement/最低priority淘汰与prefetch高优先级是启发式，非Belady最优保证；table或流量变动要重训。五Meta trace，856表/各>500M访问，CPU48core Xeon5318Y/1.2TB与A10040GB，受内存限实际256表/900GB；不少hit/coverage用emulator/ChampSim，不是生产SLA测量。CPU预测92μs对其它策略、37%序列correctness/35%实际prefetch accuracy及大倍率不可合并成端到端加速；正文对TransFetch有“<1%”与10%说法差异，不统一宣传。端到端batch512/每批>600K访问、2.3M缓存约18%，31%平均时间减少/43%最大与另49.9%geomean improvement不同分母，不互换。小cache时hit实验prefetch收益弱与小cache端到端收益占比大不必矛盾，但都不能授所有cache普优。未披露precision、线上arrival/tail-SLO、质量回归或独立重复CI；训练429/962分钟、trace/oracle标签、CPU空核/AVX512与重校准不免费。v1页带HPCA2025 Submission/Confidential Draft水印只身份信号，不等已公开更早稿。标准5分机制成立范围保留，未核实现/复现；实际Ch54内存owner与邻章比较继续，不把尚未作Books判断改H。

首次必要为writer实际层，same sole独立对应层及最终Books处置待后到，不预签。详[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)。


当前Books：整合：INFER-GPU-MEMORY [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)；P12原两完整段/独立marker/本人整注已R47全文PRE通过，root精确授位后真实SAVE/fullselfread，same sole R61实际磁盘POST通过，不重存。

### [Beyond Fact Retrieval: Episodic Memory for RAG with Generative Semantic Workspaces](https://arxiv.org/abs/2511.07587v1)

exact-v1 §2–4/6、AppE/F Table13/H已writer首次必要，详[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md) §17。Operator抽局部actor/role/state/verb/time/space，Reconciler保存带时间历史并传播共享节点更新；实际提示式GPT4o而非已验概率transition。NER/string/entity summary/Voyage03 rerank与最终QA分账。主表686/消融548人口未闭，rerank部分切片退步；query context少不等总费低，200章建库约$15/约1h，T0非确定保证，4A6000非API模型硬件。Ch77具体gap完整P4 PRE R25通过后，按root精确授权真实SAVE/完整自读，sole R30实际磁盘POST通过，实际整合；不授human-like、因果或开放长期安全。

### [Probabilities Are All You Need: A Probability-Only Approach to Uncertainty Estimation in Large Language Models](https://arxiv.org/abs/2511.07694v1)

以下消费same sole首次必要，不重Methods。[07694 PRO](https://arxiv.org/html/2511.07694v1)：实际读§3–5/式1–11、主表1–3与A.1证明/A.2例。熵下界证明要求选中的是完整support中不重复的global top-K，未选项概率都不大于pK；有限10份diverse-beam候选的top-K不自动满足。本人实际算二点分布(.99,.01)：真熵.0560015，而只采中rare项时K1 PRO=4.60517，故不存在所述一般采样下界；这是对推论的反例，不称作者代码已错或所有AUROC无效。A.2还重复计相同答案/概率，不能当distinct support质量和为1的证明。5模型/3QA、H10080G、ROUGE-L>.3给最可能候选label、每配置100validation调alpha，Deg另multinomial；局部AUROC不是正确概率/语义熵或全模型公平性能，Llama13B Trivia .802低SD.862，fixedK部分更好。全部10候选/概率评分、调参和标签校验计费，不采“零额外推理”。保概率分数/阈值选择这一有限经验分支；中心global entropy保证到有限采样的迁移隔离，若依此决定则待distinct支集、覆盖与漏掉大质量的控制/实现澄清。准入/5分不撤，具体Books待writer，不把未核guarantee转普遍真值。

必要证据及限定范围见[当日独立复核](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)，现行 Books 决定见 §3。

### [Smart but Costly? Benchmarking LLMs on Functional Accuracy and Energy Efficiency](https://arxiv.org/abs/2511.07698v1)

以下消费same sole首次必要，不重Methods。[07698 BRACE](https://arxiv.org/html/2511.07698v1)：实际读II全部评分/设置、III主表与敏感性、VII限制。CIRC为候选集minmax后的理想点距离，OTER为受约束降曲线的observed/expected再分档；(1,1)坐标固定不代表原物理标尺绝对，换池/任务/硬件仍可改分。曲线拟合观察到的tradeoff不产生业务可接受效用；不显著size组检验不证无偏/等效，LOO与±5%噪声只局部稳定。22非量化代码模型，LCB分层150/CodeXGLUE前500；后者smoothedBLEU不是真实功能正确率。CodeCarbon1s/process、CPU对perf、每配置3次、主RTX5000Ada32G/EPYC9554P及第二3070Ti8G/Xeon；选模称full32bit而限制又16bit/originalprecision，不能自行统一FP32可比。bestprompt选择无独立选择人口说明；init/tokenizer/inference虽分阶段，明确排除overhead，不是全生命周期能耗/碳足迹或生产SLO。Table1归一Acc1不等100% pass；全部制备、重复、选择和运行费保留。标准5分支持准确/能耗二维与评分标尺分责，不授普遍公平/最优模型或单位能耗正确率。具体Books仍待writer。

当前Books：已有覆盖：PLATFORM-COST [实际owner](../../../../books/part-06-ai-infrastructure/70-cost.md)的质量/能耗分项、costpoint/功能单位与scorer归一标尺分责；same sole R44具体NC通过，不写Books/注。 必要R35已成不重。

### [Diffusion Guided Adversarial State Perturbations in Reinforcement Learning](https://arxiv.org/abs/2511.07701v1)

**Books：已有覆盖，独立复核通过。** 复用 [R36](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r36-shift--grm-首次必要事实) 已核范围；[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#安全评估必须区分偏离日志与违反动力学)已区分离线观测偏离、真实状态可达性和独立闭环安全。只采用评价原则，不授论文实现、不可检测性或物理安全结论，未重开原研究。以下是复用的历史必要证据笔记，旧 Books 待办描述不再适用。

以下消费same sole首次必要，不重Methods。[07701 SHIFT](https://arxiv.org/html/2511.07701v1)：§3–4、AppB采用理论决定段、C.5–7/Alg1–2与D.7实际读。history-conditioned生成器可跨victim复用，不等攻击不读victim：测试仍需policy/Q与true state，逐环境另训，O读true history、I读被扰history且丢最后action。AE重构误差/Wasserstein相邻像素/SSIM-LPIPS是不同proxy，不认证真实valid-support投影、语义/历史可达或不可检测；不支配六指标不证明普遍“三者不可能同时好”的定理。AppB从条件概率构造到DDPM局部Gaussian近似需假设，Q本身非一般正概率；Alg2又用Q梯度而非主文logQ，精确等价与no-interference保证不采用、不擅修实现。四Atari+Doom+AirSim及有限PPO，10runs/RTX3090/i9/64G；5EDM steps约.2s/状态而另攻击约.02s，非实车实时/安全SLO，I无policy guidance时仍造假状态，频率不是全部改输入预算。制备/模拟/生成与独立真实观测回归全费。安全必要深入6分支持图像状态/history/真实外部anchor分责的有限威胁，不授通用stealth或防御失效因果；未运行攻击，具体Books待writer。

必要证据及限定范围见[当日独立复核](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)，现行 Books 决定见 §3。

### [Cross Modal Fine-grained Alignment via Granularity-aware and Region-uncertain Modeling](https://arxiv.org/abs/2511.07710v1)

**Books：已有覆盖，独立复核通过。** [MULTIMODAL-REPRESENTATION / Ch23「对齐不是把向量拉近这么简单」](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单) 已区分全局图文接近、细粒时空对应和实际消费者；同章对配对范围与监督粒度有具体说明。R36 的多粒度区域和词匹配是这条设计原则的受限实例。区域随机表示的方差不是可靠性校准，检索消融也不能证明局部 grounding 或模块互补；将不完整的损失记法和条件留报告，不把一套定位与检索配方写成共用机制。

以下消费same sole首次必要，不重Methods。[07710 GRM](https://arxiv.org/html/2511.07710v1)：Method全部式1–13、实验/表1–3和Appendix设置实际读。独立ViT/Swin+BERT、Gumbel两modality adapter、learned region prompts、patch-region独立Gaussian noise加权与三级bidirectional检索loss；学到的variance/attention不等校准不确定性/真实物体grounding。式12正entropy若直接最小化并不一般防collapse，原文未给完整最后loss符号/权重；M记号、transpose/shape也不补成已核recipe。完整/去项只局部消融，不能唯一证明分布shift被解决或模块因果互补；rSum高不等所有R@K胜，384 COCO1K有局部退步。Flickr29K/COCO82738训练、30epoch、RTXA6000/batch128、K5对50与分辨率需分账，去detector不免原双encoder、noise/region与逐pair匹配费用；无precision/服务SLO/方差校准或实现复现。标准5分可支持region随机表示与多级consumer的受限设计取舍，不采“已校准uncertainty/防塌陷保证/全部场景最好”。具体Books待writer，未变准入/日期复用。

必要证据及限定范围见[当日独立复核](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)，现行 Books 决定见 §3。

### [Provable Repair of Deep Neural Network Defects by Preimage Synthesis and Property Refinement](https://arxiv.org/abs/2511.07741v1)

**书稿原预审稿（已写入并复核）：** Ch72：放在「从定位到修复：干预范围小，不等于影响范围小」首段之后。

拟新增独立来源标记：`<!-- source-family:SF-2025-ARXIV-2511-07741 -->`。

拟新增 Review notes（原文）：

> - `SF-2025-ARXIV-2511-07741` — Daily 2025-11-13 补查，R37 必要证据已独立复核；仅采用候选修复、指定域验证和独立旧行为回归的分责；不采用对抗步骤、通用配方或安全外推。 预审与写后结果另见本日报 §6。

> 提出候选修复与验证它是否满足指定性质，是两个独立判断。[一项受限修复研究](https://arxiv.org/html/2511.07741v1)把验证对象限定为声明输入域内的指定输出性质。候选是怎样找到的，不决定最终是否满足该性质；如果检查无法覆盖所声明的域，就应保留未验证状态，而不是以暂时没找到反例代替通过。即使指定性质已满足，也还要用独立正常任务检查原行为是否退化；验证过的输入和性质不能静默扩张成模型普遍安全。部署应保留修复前版本、验证的输入与性质范围、旧能力回归和失败回退。

**Books：已整合，独立写后复核通过。** [Ch72「从定位到修复」](../../../../books/part-06-ai-infrastructure/72-security.md#从定位到修复干预范围小不等于影响范围小) 已说明局部改动仍需行为回归；[Ch66 的形式验证段](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#形式验证先证明所提交规范意图忠实度仍需独立验收) 负责验规范与实际需求的差别。R37 支持一个防御设计边界：冻结消费者后，局部表示修改仍只是修复提案；最终要在声明的输入域重新验证指定性质，未找到反例不等于通过，还须独立检查正常任务是否退步。只拟补这项责任分工，不提供对抗生成或完整修复配方。

以下消费same sole首次必要，不重Methods。[07741 ProRepair](https://arxiv.org/html/2511.07741v1)：§2–3、§5全部/Alg1–2/Thm1–2、§6关键主表/反退/半径/高维、AppA两证明与B必要设置实际读。冻结classifier，在其正确输出preimage内经sound bounds找proxybox，只改feature extractor；pointwise优化向center，region以真正反例修、不能判的再split，最终**全子域lowerbound非负**才成功，无counterexample不等通过。有限预算可失败，不保证任意属性可修或完全算法；Lp≤r是入L∞box充分非必要，目标是所写线性输出约束，不自动真实semantic/unique argmax/全局安全。PSR、normalAcc与heldoutGene是三人口，point50buggy无额外clean仍需buggy标签/属性，region first-k nonzero pixels与半径限制不等任意全图；MNIST784维49/50保失败。RTX4090/双EPYC7763/256G、制备/界传播/Adam/refinement/新旧回归全费，迭代/属性预算不能无条件丢成普遍模型规模复杂度常数。soundness依赖所用界、数值/实现忠实；未核代码或真实硬件形式精化。安全/正确性深入支持producer更新与frozenconsumer preimage、优化提案和最终certification分责，5分不改，Books待writer。

必要证据及限定范围见[当日独立复核](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)，现行 Books 决定见 §3。

### [Beyond Randomness: Understand the Order of the Noise in Diffusion](https://arxiv.org/abs/2511.07756v1)

**书稿原预审稿（已写入并复核）：** Ch24：放在「条件不仅能注入网络，也能改变源分布与增广状态」首段之后、Fourier 条件分支之前。

拟新增独立来源标记：`<!-- source-family:SF-2025-ARXIV-2511-07756 -->`。

拟新增 Review notes（原文）：

> - `SF-2025-ARXIV-2511-07756` — Daily 2025-11-13 补查，R38 必要证据已独立复核；独立标准高斯归一化与相关初态更新分开；只采固定条件律和同预算下的分布/配对区别，不采语义消除。 预审与写后结果另见本日报 §6。

> 改变一次噪声样本和改变噪声分布是两件事。取相互独立的标准高斯样本，将它们相加后除以样本数的平方根，所得仍是标准高斯；当提示、生成器和采样转移规则固定，且后续随机性的条件律相同时，替换初态不会改变输出的分布，但可改变同一组种子的配对结果。[关于初噪的有限研究](https://arxiv.org/html/2511.07756v1)还用同一去噪轨迹上的预测进一步调整初态，这时预测与初态之间可相关，归一尺度不再能按独立项处理。要判断收益来自新分布还是少量配对案例，须控制总采样预算并独立比较输出人口，不把不同配对说成普遍抹除语义，也不把有限图像分数读成任意采样器的理论保证。

**Books：已整合，独立写后复核通过。** [MULTIMODAL-GENERATIVE-PARADIGMS / Ch24「条件不仅能注入网络，也能改变源分布与增广状态」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#条件不仅能注入网络也能改变源分布与增广状态) 已比较参考条件真正改变初态或状态几何的分支。R38 可加入一个反例：在模型、提示与采样转移规则固定时，用独立标准高斯的归一化和替换原标准高斯，只改变同一组 seed 怎样配对，不改变输出的总体分布；再按同一去噪轨迹的相关预测修改初态，则不再继承独立高斯的方差计算。只采用这条分布/配对边界及相应同预算对照要求，不采语义抹除、最优初噪或任意架构保证。

实际读[exact-v1 HTML](https://arxiv.org/html/2511.07756v1) §3–5全部公式/主表/反侧、A.4/L/M；HTML的B–J无正文后继续取得[原PDF](https://arxiv.org/pdf/2511.07756v1)内存解析（27页，未写副本），实际p18–21，p18的E/F/G/H/I/J确仅标题而无所称证明。web因24.55MB拒取不作为最终不可得；本机bundled pypdf实际成功，非未来current版本。

主机制为iid Gaussian求和除sqrt(n)，再用沿trajectory模型预测的时标加权量改初噪。第一操作保持**完全相同**N(0,I)边缘分布，因此对固定generator/prompt的总体pushforward law不因它改变，不能由此证明普遍移除语义离群/找到semantic mean/全局optimum。它可以改变特定seed的配对输出，但不等对随机原seed人口改进。第二操作的各时刻预测及原xT通常相关，除sqrt(sum w²)或sqrt(1+delta²)不一般保持单位covariance；本人代数正控两相同unitvar预测、各w=.5，归一后方差2而非1。故“任意架构严格semantic erasure/方差保持与等价保证”不正面采用；SNR随时变也不单独推出背景/物体/细节的普适语义时序。

有限SDXL/FLUX/Wan/TRELLIS与各proxy/488人问卷事实保留：Table3 DINO FD/KD反退，Table4 spatial/text45%低于baseline，少量CLIP/Pick增益无不确定性不授稳健普遍改善。A.4实际增加baseline steps以匹配额外10时刻优化时间，不能写作者完全不控预算；但全模型费用/硬件precision/全部NFE与选参仍ND，M明确有新增noise与forward费用。A.1的模型/训练/许可细节未作为本项目事实采用，不能用这份作者二手描述认证厂商架构或商业权利。无需为此扩全模型历史。

5分保准入，必要设计反证域已深入；可保有限噪声初始化/时标preprocessing分支，不采上述中心理论解释或由同分布签品质/隐私保证。若采用依赖中心保证，重开需真实证明正文、joint covariance/条件与正确对照；不能用标题“Proof”或再给选例代替。具体Books由writer消费完整事实后定，本节不自动把整family所有事实H。至此具名新七首次必要R35–38全部实际完成，writer可做owner，不重复Methods。

以上是原必要证据笔记；有限采用及已完成的写后复核见本项 Books 记录。中心理论争议不否定全部局部实测。

### [A Historical Interaction-Enhanced Shapley Policy Gradient Algorithm for Multi-Agent Credit Assignment](https://arxiv.org/abs/2511.07778v1)

以下消费same sole首次必要，不重Methods。[07778 HIS](https://arxiv.org/html/2511.07778v1)：§3–5、AppB.1–3、C实现与D相关设置实际读。history replay做Shapley-Q附加actor项、central critic仍TD、顺序多agent更新与BoxCox分开；replay分布与current不等，无importance correction不授真实on-policy无偏gradient，单调变换不保持原目标/梯度。**中心Core保证有具体反例**：二人additive（故convex）game，v(empty)=0、v({1})=1、v({2})=0、v({1,2})=1；按半均分+半Shapley得(.75,.25)，总和1 efficient，但x1<1不在Core。本人实际枚举超模不等式/计算通过该反例；B.2为子coalition重算均分项，不能用来证明固定grandpayoff对所有coalition成立。故不采用一般稳定/无人有离开动机定理，不等实测均无效或代码已错。三连续动作模拟域/21tasks/5seeds，有限三任务消融与sample效率不证明全部费或LLM多agent适用；BoxCox正域/移位/clamp和全部联盟采样、actor/critic/回归计费，硬件/SLO未披露。5分保准入，有限hybrid机制仍可具体owner；中心稳定性若作为采用前提须精确隔离，重开需正确附加game条件或修改命题/实证边界，不靠再给reward曲线。

本项已整合至 [Ch82](../../../../books/part-07-agent/82-multi-agent.md)。[R131](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r131-p27-his-实际磁盘-post-通过) 核对了实际写入的受限信用分配命题、前后文和注释；不由此采纳一般 Core 保证，也不重写已验书稿。

### [Semantic-Consistent Bidirectional Contrastive Hashing for Noisy Multi-Label Cross-Modal Retrieval](https://arxiv.org/abs/2511.07780v1)

消费same sole R112首次必要，不声称writer重复Methods。R19准入/2+1+2=5与R27联合公告日复用。实际正常读[exact-v1 HTML](https://arxiv.org/html/2511.07780v1)236543B完整Method/式1–9、Experiments全部三主表/设置/消融/analysis与Conclusion；为两处关键打印反例另正常取[exact-v1 PDF](https://arxiv.org/pdf/2511.07780v1)9页，实际p3–4文本核对，不据HTML转换就判错，未核所有图像素/代码或复现。VGG19 ImageNet与Doc2Vec冻结，FC图三/text两层、hidden8192/tanh再sign，分类头sigmoid；邻居原noisy-label聚合/原label相似度提出sample weight，Jaccard有无/部分重叠同时吸引并按1−R排斥。Eq2比较的是**原标签y与邻居p**，不是分类预测z；不把prose“predictions agree”补成实际另一种过滤器。R由标签决定，模型训练改变feature/邻域，不是每轮自动获真新标签。

一致性只能是reliability proxy，共错/邻域语义混杂与原noise会同时污染w、soft pair及target。式1直接cosine归一，signed/零sum与式2零norm、Jaccard双空集guard/neighbor个数及具体邻域刷新未闭，不补为概率/完备recipe。**PDFp3式3确认预测z乘log硬label y，而不是通常y logz**；对binary y=1、z=.5含.5log0，未披clip/label-smoothing不能视作有限分类loss，不私交换符号或指控实现必如此。**PDFp4式8确认正β下为sum(|h|−1)并最小化**，实际h.1给−.9而h.9给−.1，孤立项偏零不是接近±1；整体对比可推向非零但不修复此项“encourages binary”的一般解释。两处均隔离精确loss及依赖正确性，不把局部实验全判假/未读H。

四库NUS/COCO/Flickr/IAPR，I2T/T2I平均MAP、16/32/64/128bit，人工mixed symmetric20/50/80%label noise不等自然实例相关漏标/恶意数据；精确flip/population split/相关label真值规则未闭不补。Adam1e−4/batch128/50epoch/γ.5/α.7/β.3/单RTX3090 24GB，warmup E_w未给具体值；precision/完整原特征和训练计时/内存并发/SLO未披。基线也冻backbone的控制实际有，但12不同原方法/全部tuning预算不自动相等。每epoch跟踪并报best MAP、未给独立validation选点人口，不能说独立heldout胜/全部multi-seedCI，原文未披重复不补。

表中多数平均MAP更好仍非严格全胜：NUS50%/128bit68.1与NRCH相同，COCO50%/32bit68.2同NRCH；COCO80%/128bit69.5<64bit69.7，长码不总提高。64bit/80%四库1.1/1.4/1.6/2.3是MAP百分点非同量相对比。表3COCO/IAPR完整消融同配置分别支持局部贡献，却未排除超参交互/未闭loss实际身份；只16sample热图与w分布不认证calibration/所有噪声识别，不编造图曲线面积/率值。全部原encoder/Doc2Vec训练与特征制备、邻居查找/刷新、batch二次pair矩阵、训练/epoch选择、二值索引制备维护与独立相关性回归费保，短hash不证明整个检索流水线净速/无损语义。

**首次必要事实完成交writer**，只采用噪声原label→邻域proxy重权、部分重叠pair与二值consumer分责的受限选择；精确式3/8与概率/可执行guard不采。writer请消费完整事实再做唯一AGENT-RAG具体正文/真gap PRE，不因新命名或中心recipe不闭跳过Books，不重本份Methods/日期。此时仍普通进行，未授NC/I/DAY。

当前Books：sole R112首次必要已交并消费，printed loss/二值正则反例隔离；唯一AGENT-RAG具体Books普通比较。

### [Can LLM Agents Really Debate? A Controlled Study of Multi-Agent Debate in Logical Reasoning](https://arxiv.org/abs/2511.07784v1)

消费same sole R113首次必要，不声称writer重复Methods。R19准入/2+2+2=6与R27联合日复用。实际正常取得[exact-v1](https://arxiv.org/html/2511.07784v1) HTML709889B，完整读§3–8/主表1–5、AppB全部五metric、AppC全部初答/debate/self-adjust/final/supervisor模板、AppD judge完整rubric。未核全部图像素/实现或运行复现。Knight–Knave–Spy 4–9角色各300/总1800，实际每配置100；三agent独立初答→逐player每agent发言→self-adjust→final每player投票/不决GPT5supervisor。AppC **self-adjust要求重交所有player角色**，不是§4文字“每次只局部一个角色修订”的硬隔离；也不能由分chat历史称真实self-awareness。初proposal模板未给confidence字段但context可带，具体1–10取得/隐藏路径未闭不补。

六干预里C1增第四个是**最强agent**，同时变模型能力/调用数和team size，不纯规模因果；C2异构-v同构也同时换模型/能力，7B/品牌或相同人数不匹配训练/采样预算。Table2配方名与§6个别Hom-MixD/MixH、gpt5mini Medium/Low混写不补真实运行身份。Base model100题评能力/信心后选队，是否与最终100题独立/完整重复seed、API版本/temperature/输出cap/真实token预算与外部supervisor调用率未披不补。Table3初到后17.33→69.33/6→46.67/3.33→36.00、agent也升，只是该协议前后**百分点**；没有等token独立self-refine/无交互resample-vote及supervisor匹配控制，不能由此说debate机制自身独立于额外compute/ensemble带来全部收益或强者绝对上界。

**AppB AUC-Agreement-Major在跨人数比较失去所称majority资格**：阈值是max rolecount≥ceil(A/2)，四agent仅2票即算。实际穷举三个合法角色：A3的27组合有21满足/均匀null .77777778；A4的81组合全部满足1（抽屉原理），所以A4每轮每题该metric必1，哪怕2–1–1或2–2冲突。不能用此式及Table5 agentcount+.111推出更稳真实多数/更强共识；不私把阈值换floor(A/2)+1或声称代码已按错式执行。Accuracy与all-agree/三agent局部分析不因此整体失效，需精确重新定义/原逐sample votes与重算才重开该跨人数agreement解释。

OLS745 observations/SE与p/adjR²实际有，但相同题/agent/多配置的cluster依赖与全部tuning未闭、binary initial-chaos只能有/无，不识别“适中-v-过多”的剂量因果。wrong-majority→correct事件本就按正确性定义、与最终accuracy回归非干预；34.4/30/3.6%是条件切片，不排除题难度/有效论证/同模型错误相关。AppD DeepSeek-r1-0528**明确看到GT**，3=promising允许错误/不完整论证，3或4“高质量”不等逐步形式有效；用它再关联改正也不独立证明rationality/多数压力心理机制，没disjoint人审/solvervalidity不补。强者发言后80-v弱者93的receiver反侧保，不凭Fig6口头总结改因果。

样例与角色GT用于有限ground-truth判分，原文未给全生成/唯一解机器验证细节，不称逐句自动可验真或全语言逻辑oracle。Per-player投票也可能形成不满足总spy约束的全assignment；strict/smooth/AUC与agreement不同，不以更一致认证真实逻辑。全部题库/初能力筛选、每player全部agent发言及全解重审、1/2pass、final和supervisor、GT辅助judge与独立逻辑复核费保，调用随人数/题长/depth增长，硬件precision不适用远端API实现且完整时延/SLO未披。**首次必要事实完成交writer**：只采局部多数/论证消费、相互纠错-v-ensemble/预算与metric人口分责；跨A agreement/独立debate因果和心理内因不授。writer消费完整事实再作AGENT-MULTI-AGENT具体Books，不能用本争议省普通owner，不重Methods/日期或预DAY。

本项已有覆盖：[Ch82](../../../../books/part-07-agent/82-multi-agent.md) 已说明讨论既可纠错也可带来从众，以及共识与正确性的差别，[R138](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r138-debate07784-具体已有覆盖通过) 已核对。跨人数的共识指标及因果解释仍不采用，无需改书。

### [PC-Diffusion: Aligning Diffusion Models with Human Preferences via Preference Classifier](https://arxiv.org/abs/2511.07806v1)

消费同sole R114首次必要，不声称writer第二Methods。R19准入/2+2+2=6和R27联合公告日复用。实际正常取得[exact-v1 HTML](https://arxiv.org/html/2511.07806v1)282523B，完整读III–VI/式1–13/Def1/Thm1–3/Alg1、两主表/全部设置和反侧；再正常读[同版PDF](https://arxiv.org/pdf/2511.07806v1)10页目录/页域确认8–10参考，没有所指supplement证明。HTML未给可用supplement链接；**本源必要的精确证明未得**，不称已读定理证明，也不因缺证明把普通主文/独立反例不做。未核全部图像素/源码或生成复现。

机制可支持冻结SD1.5、另训task-specific preference score资产，在采样各步多读/求输入梯度，替代必须将偏好写回base的一个选择；但不采“所有DPO必须fullparam”或reference bias全免，原base本身仍决定支持/先验且LoRA等参数受限对照未匹配。式4倾斜分布需全局normalizer，**式5/10的K(next|current)·S(next)/S(current)一般不是归一条件转移**，需要S(current)=E_K[S(next)]的harmonic/时间一致性条件或另一normalizer，普通pairwise分类训练并未给此保证。实际正常高精度midpoint积分有限验：x_t0、S=sigmoid、合法一维Gaussian K=N(1,1)，E S(next)≈.69673467，S(current)=.5，印式条件总质量≈1.39346934而非1；不是小sampling误差可忽略的normalization身份。故Thm1“一般给定分类器即正确propagate”、依赖其比率的普遍reference-free DPO等价/分布保证不采用，待补精确假设/normalizer与对应证明，不私修式5或指控代码按该式采样。Thm3式11本就标近似，任意γ缩放/局部一阶修正也不继承全目标精确采样。

**Alg1的M上限不保证单调**：while需score下降且m<M，达到5仍第13行accept，无最后fail/Unknown或原样保留branch。实际有限score .8、连续六候选均.7，cap5后依印流程仍接受下降；这是该打印控制条件反例，不说实际未核实现必如此。并且循环每次以DDIMInverseScheduler更新x_t，比较对象本身变化，不保证相对最初同t state非降；分类器跨噪声步score也不是人类偏好同尺度真值。固定阈值拒绝/重采样又改变分布并增加额外调用，不能称在不变成本下“progressive alignment”。

Pick-a-Pic训练、HPSv2/PartiPrompts评价；aesthetic conv头、text-image VAE/CLIP+crossattention、condition共享冻VAE，2000steps/AdamW/batch2/lr1e−5/8A6000实际披露。50DDPM/512²/CFG7.5/γ25000/M5与DDIM inverse保；非只50次base前向，含grad/resample/inverse。batch2是global还是perGPU、precision/完整参数量/训练推理walltime、拒绝频率/最终下降率/显存并发/SLO未披不补。Classifier轻不等总部署更轻，全部原base/VAE/CLIP训练、偏好制备与classifier训练、每步score+grad、最多额外5次loop/逆运算/回归费须计。

TableI只有自动PickScore/HPS/Aesthetic/CLIP win，非独立人类总体胜；PickScore同偏好源保sharedbias。对SPO Partiprompt aesthetic45.36/HPSbench Pick43.26/aesthetic36.24，对KTO HPS43.22/40.67、部分CLIP<50，不能全任务优或不敏感reference。Conditional原图匹配condition当positive/乱配当negative是合成兼容监督，不是所有条件独立人偏好；FID不验条件符合、CLIP text不验depth/keypoints，主表II原condition SSIM/mAP/MSE/mIoU只指未得supplement。FID Depth22.302劣CN++17.408、Canny22.431劣CN16.857、Box34.953劣Gligen24.113；segCLIP.289劣UniControl.326/Sketch.285亦低多项，不采全condition胜。SDXL只指未得补充，不能借当前SD1.5支持；未给样本计数/多seedCI或matched训练资源不补。

**首次必要事实完成交writer**。受限的“另训偏好score并在冻结生成器上指导采样/消费者预算”仍可具体owner，不授式5一般转移、全DPO等价、有限拒绝必单调或全域人偏好。writer请先消费完整事实，再从TRAIN-DPO/或TRAIN-RLHF中定唯一实际owner/差额，不双owner、不把中心理论未得变整个普通Books已终态；不重复我Methods或原日期，尚未Books/DAY。

当前Books：必要事实已交且完整消费；唯一实际owner/采用命题仍普通比较，不预NC/I，不因中心争议关闭普通工作。

### [PRISM: Privacy-preserving Inference System with Homomorphic Encryption and Modular Activation](https://arxiv.org/abs/2511.07807v1)

消费同sole R115首次必要，不声称writer第二Methods。R19准入决定域与R27联合日复用，现实际独立读本日[exact-v1](https://arxiv.org/html/2511.07807v1)完整III–IV/式1–24/表III–VII、全部训练/加密过程与CIFAR100必要反侧。已有HTML161913B，未核源码/CKKS实现参数安全证明/所有图像素或本机复现。**实际不是整CNN ciphertext-only**：convolution/BN输出feature及GT在plaintext预计算保存，只feature入CKKS后做FC；客户端每中间activation解密、明文算polynomial powers再重加密聚合，原文清楚说明hybrid以降深度。客户端须持续持密钥/在线且可见中间值；“服务器看不到中间明文”只在可信客户端与其协议条件下，不等无交互FHE、保护训练数据/原图在哪台提特征、模型权重机密或恶意服务端完整性。

BN folding式6–10是固定running μ/σ²及affine时的实数代数条件，不是训练BN统计全时变也可折；poly输入clamp本身不是多项式，ciphertext里怎么clamp不能由“HE-friendly”名称补齐。标准CKKS近似算术/leveled depth保，8192/[60,40,40,60]/scale2^40、作者128bit/k1 single-sample-no-cross-sample packing与TenSEAL实披；不能把标准安全level标签当本pipeline已独立安全/端到端完整性证明，不猜keyhost/网络轮次/恶意query防护。slotwise/rotations与“不packing”仅按原single-sample范围，具体feature布局未闭不宣称不使用任何SIMD。

四stage64/128/256/512、8conv/9BN、postactivation与FC1hidden512→output10保；正文/表中“one FC”-v-两FC、“depth dominated by one dot”-v-two dot有口径差额，不补一份可部署图/密文depth。CIFAR10 50K/10K，plaintext94.67%/hybrid94.4%差.27pp，不叫同bit无损。i9-14900HX24core/32thread/约32GB，2.42s/sample分解encode-encrypt.0363/FC1.09/hybridpoly1.23/decrypt.068（四项2.4243仅rounding），未包含原conv feature提取、数据/网络往返和key/context全部制备，不能授真实远端整CNN端到端2.42秒/SLO。对旧89.91%使用不同Xeon/192GB/训练架构和协议不是同预算单激活因果或orders-of-magnitude FHE实测。

打印poly A−.00068481/B约0/C.0887234775/D.5/E.738099333、[-7,7]加权WLS/Powell、停止1e−8或200iteration/多初值1e−5/后网格LP实际有，不能说全无优化验证。但固定grid weighted abs affine residual对系数是convex，原“non-convex”不采用；相同初始化结果或densegrid等波纹不授连续域global minimax。解析strip的渐近O(ρ^-n)更不能省未知常数签n4严格.106界；实际exp(−4π/7)=.16609493而非.106。打印系数200001grid的最大绝对误差约.06773434于x2.90101，仅经验近似，不把近.067读数差称算法整体失败/自己签全域最优。BN约99.7%于[-3,3]与“外约.03%”亦不作精确互补人口，训练样本尾界不保证未知输入[-7,7]；不借局部poly误差认证整网质量/安全。

CIFAR100更换16384/[60,40,60]/scale2^40、重fit系数与“PreActResNet18 previously described”另身份，而前文是8conv/postact，不能拼同模型加密协议。78.16%只作者hybrid结果，plaintext79–80是引述通常baseline不是完整同权重实测对照；具体refit系数/实际paired错误、cipherprecision/加密误差分布/重复CI/并发与SLO未披不补。全部原训练/特征制备保存、fit/clamp、密钥context与重加密/每次客户端解密往返和独立数值/安全回归费保。**首次必要安全事实完成交writer**：只保可信方分责/交互与局部depth换成本、算术/误差/协议身份，不能将fullprivacy宣传升级无条件保密或全密文CNN。writer消费完整事实后作唯一PLATFORM-SECURITY具体Books/真gap，未核实施不自授安全，不能将普通owner转H或重复Methods。

本项已有覆盖：[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 已明确明文信任边界、近似误差和交互代价，[R139](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r139-prism07807-具体已有覆盖通过) 已核对。原完整保密与性能保证仍不采用，无需改书。

### [Sparse3DPR: Training-Free 3D Hierarchical Scene Parsing and Task-Adaptive Subgraph Reasoning from Sparse RGB Views](https://arxiv.org/abs/2511.07813v1)

[v1 标准审阅](https://arxiv.org/html/2511.07813v1)：§Methodology、式10–12、表1–3及消融。稀疏 RGB 先重建几何并提取主平面与物体，图把平面作为层级锚点；查询先做向量 seed 检索，再按边扩一、二跳给回答模型，seed 数量不硬限展开大小。Replica 的训练免适配对照 F-mIoU 改善并不伴随 mAcc 全胜；Space3D-Bench 7 场景受控消融用同一 LLM/提示，比平图、平面层级和子图筛选，ScanQA 等另列，不将微调及复现行视为同训练预算。在线上下文可缩短，但稀疏重建、检测与区域对齐等离线制备有成本，遮挡或缺拓扑时检索到的邻居也不代表完整物理证据。标准证据独立通过；Books 判断另计。

**Books：已有覆盖，独立复核通过。** [`AGENT-RAG` / Ch76「排名次序与分数校准是两种目标」](../../../../books/part-07-agent/76-rag.md#排名次序与分数校准是两种目标)。正文已把查询选种子、按邻接有界展开和读原件分开；平面是这个场景图的几何锚点，不改变三者的责任。两跳仍可能展开大量节点，遮挡区域也不会因进入子图而变成已观测事实。

**历史准入依据。** R17/R19 核验的具体增量是平面锚点层级图与按查询选子图，原评分 2+1+2=5。准入不等于论文效果成立；实际审阅与 Books 处置见上，[原始筛选与分工记录](../_sources/daily-20251113/REPAIR_20261105.md)保留。

### [Alignment-Aware Quantization for LLM Safety](https://arxiv.org/abs/2511.07842v1)

[v1 标准审阅](https://arxiv.org/html/2511.07842v1)：§3.1–3.2、算法1、表1与 §4.3–4.4。W4A4 校准同时参考已对齐与基础 checkpoint 的输出，对高概率词和两个 checkpoint 差异显著的词分别拟合，不把低 PPL 当安全行为代理。表1以 LLaMA3.1-8B-Instruct、LLaMA2-7B-Chat、Qwen2-7B-Instruct、Mistral-7B-Instruct-v0.1 作 FP16 及 W4A4 对照，PPL 为 WikiText-2、行为代理为 SafetyBench 准确率；在 LLaMA3.1-8B-Instruct 上，同框架 KL 的 PPL 为 8.28、SafetyBench 58.0，AAQ 为 8.41、60.1，两指标方向不一致；不把代理分升高读成全面安全，且对领域和切片另验。比较的是特定量化与校准流程，基础 checkpoint 可用性、额外参考前向、校准与独立安全回归有成本，不以线性层的代数融合代替真实低位部署、内存和延迟测量。仅保留量化上线的防御性回归边界。标准证据独立通过；Books 判断另计。

**Books：已有覆盖，独立复核通过。** [`PLATFORM-SECURITY` / Ch72「从数据批准到产物发布：安全资格不能沿转换自动继承」](../../../../books/part-06-ai-infrastructure/72-security.md#从数据批准到产物发布安全资格不能沿转换自动继承)。正文要求按实际低位产物独立做安全与效用回归，不能继承全精度通过结果。此处的 W4A4 反例支持 PPL 不能代替行为指标；不同词集的校准配方与单套代理分保留在日报。

本次精确v1完整题摘及sole R17/R19准入校准支持继续核验的具体差额：低PPL不保持安全policy，量化须另验alignment；2+2+2=6。该句仅准入命题，不是作者效果已证；精确v1必要机制、对照/费用与反证及具体Books仍普通待办。[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)保原件与明确分工，未读不列外部H；不由目录、摘要词或映射到章节冒标准/深入完成。

### [WaterMod: Modular Token-Rank Partitioning for Probability-Balanced LLM Watermarking](https://arxiv.org/abs/2511.07863v1)

[v1 标准审阅](https://arxiv.org/html/2511.07863v1)：§3.1–3.2、式8、§4.1–4.2、表1。解码时按模型概率排名分配组并重加权，熵条件与水印判定分别控制质量与检测；排名邻近不推出语义等价，组含某个前列 token 也不等实际必采到它。生成和检测均消费特定模型的排名，验测要计整段前向和排序、版本与 token 位置一致性。同一 Qwen-2.5-1.5B 的确定性解码，C4 最多 400 token、GSM8K 与 MBPP+ 最多 600 token；三组分别评 PPL、准确率、Pass@1 与 AUROC；例如 C4 的检测 AUROC 低于 SynthID-Text、MBPP+ 的 pass@1 低于 LSH，质量和可证性不统一。式8 把 T 个实际检测位置的命中数当作二项分布，需在无水印人口验证单步命中率为 1/k（k 是分组数）以及跨位置独立性，排名按模分组不单独推出质量均分或生产误报率；未把局部 AUROC 当可靠归属或版权证明。标准证据独立通过；Books 判断另计。

**Books：仅报告，独立复核通过。** [`PLATFORM-SECURITY` / Ch72「先声明归属对象与可见权限，再选择标记载体」](../../../../books/part-06-ai-infrastructure/72-security.md#先声明归属对象与可见权限再选择标记载体)。正文已按可见读出、检测阈值与法证结论分责。按排名分组的局部对照没有验证生产无水印人口的独立命中假设或固定阈值误报，不能增加一条可靠归属规则；保留质量与检出率冲突的案例。

本次精确v1完整题摘及sole R17/R19准入校准支持继续核验的具体差额：概率rank-mod/entropy gate的质量与检测null取舍；2+2+2=6。该句仅准入命题，不是作者效果已证；精确v1必要机制、对照/费用与反证及具体Books仍普通待办。[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)保原件与明确分工，未读不列外部H；不由目录、摘要词或映射到章节冒标准/深入完成。

### [SpikCommander: A High-performance Spiking Transformer with Multi-view Learning for Efficient Speech Command Recognition](https://arxiv.org/abs/2511.07883v1)

[v1 标准审阅](https://arxiv.org/html/2511.07883v1)：§Methods（式9、训练策略）、表1–4、附录 E。MSTASA 用局部滑窗、全局脉冲注意力和 V 流卷积三支，再由 SCR-MLP 混合通道和局部上下文。表1 SSC 同为 100 时间步，2-block 83.49%、2.13M，对比 2-block SpikeSCR 82.79%、3.30M，但也有参数更少的可比 SNN；表4 去 V 支或滑窗会掉分，且同时减少参数，不能作为等容量因果。SHD 和 SSC 为脉冲输入，GSC 的实值前端仍有 MAC。表2–3 能耗按发放率和 45nm 单操作常数估算，不是测得的芯片端到端能耗；未计平台特有访存、事件传输、调度及预处理，不能推出 GPU 或设备延迟。标准证据独立通过；Books 判断或书稿验收另计。

**Books：仅报告，独立复核通过。** [`MODEL-SELF-ATTENTION` / Ch14「脉冲与物理介质改变读取约束」](../../../../books/part-02-model/14-self-attention.md#脉冲与物理介质改变读取约束)。正文已有脉冲时间与读出、电能与执行条件的界限。局部窗、全局支路与卷积组合只是语音分类配置，删支同时改变容量，算子能耗估算没有提供新的后端执行证据。

本次精确v1完整题摘及sole R17/R19准入校准支持继续核验的具体差额：multi-view spiking时序attention与channel表示取舍；2+1+2=5。该句仅准入命题，不是作者效果已证；精确v1必要机制、对照/费用与反证及具体Books仍普通待办。[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)保原件与明确分工，未读不列外部H；不由目录、摘要词或映射到章节冒标准/深入完成。

### [From Natural Language to Certified H-infinity Controllers: Integrating LLM Agents with LMI-Based Synthesis](https://arxiv.org/abs/2511.07894v1)

[v1 标准审阅](https://arxiv.org/html/2511.07894v1)：§3–4、式2、§5.1–5.3。模型把自然语言转成数值规格，再由既定 plant 的 LMI 求解与固有值、Monte Carlo 检查、代码生成分工。证书只覆盖 LMI 的稳定性/范数和建模约束；overshoot 不是 LMI 的硬约束，但超限可触发 §4.4/4.6 的规格适应及重求解。触发重算可能调整 γ 目标或下限，适应后可行不等通过原用户合同。14 个 COMPleib plant、统一 D2C 和种子，对比 BRL、加 decay、无 floor、LQR/PID；完整版本收敛比例更好，但无 floor 取得更紧的 γ/扰动结果。重算、仿真、LLM 提案与人工确认规格变更均有成本；未验证真实设备采样/饱和或原指令语义，不以稳定成功率替物理验收。标准证据独立通过；Books 判断另计。

**Books：已有覆盖，独立复核通过。** [`AGENT-PLANNING` / Ch79「从原始语义到形式对象的边界」](../../../../books/part-07-agent/79-planning.md#从原始语义到形式对象的边界)。正文中可执行形式对象不等于原任务已忠实表达，并要求重核求解后可提交结果。此案例的规格修改与重算遵循同一边界；只核声明的 LMI 性质，仿真触发的超调调整和物理交付不继承证书。

本次精确v1完整题摘及sole R17/R19准入校准支持继续核验的具体差额：自然spec、LMI证书与真实controller执行分责；2+2+2=6。该句仅准入命题，不是作者效果已证；精确v1必要机制、对照/费用与反证及具体Books仍普通待办。[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)保原件与明确分工，未读不列外部H；不由目录、摘要词或映射到章节冒标准/深入完成。

### [SparseRM: A Lightweight Preference Modeling with Sparse Autoencoder](https://arxiv.org/abs/2511.07896v1)

[v1 标准审阅](https://arxiv.org/html/2511.07896v1)：§3.1–3.3、§4、§5.1–5.3、表2–3。先用偏好对两侧的 SAE 激活频率差筛方向；实际打分把原 hidden 投到选中的 SAE decoder 方向，再用轻量 reward head 做成对 margin 排序（原文 §4.1 描述为 hidden dim 512 的单层 MLP），不是直接用稀疏码当奖励。Gemma-2-9B-it 第31层的 SafeRLHF、Red-Teaming、TruthfulQA 在表2比较同头的原 SAE 激活、随机方向、所选方向，所选方向三项占优；表3说明 loss 替换也影响结果，不能把全部收益归方向。默认对正、负偏好各取 K=128 个方向，拼成 256 维；少方向会掉分，更多不总更好。在线仍需跑到 backbone 对应层和投影，离线还要 SAE 及方向筛选；作者的排序准确率不是在线奖励校准，也不证明对任意模型更便宜。标准证据独立通过；Books 判断或书稿验收另计。

**Books：仅报告，独立复核通过。** [`TRAIN-RLHF` / Ch31「奖励模型的识别边界与读出设计」](../../../../books/part-04-training-system/31-rlhf.md#奖励模型的识别边界与读出设计)。正文已分开内部表示选择、奖励读出头与偏好验收。指定 Gemma 层的 SAE 投影是这条路的局部配置，对照不证明方向语义、跨域校准或更便宜的整链运行，不另立奖励模型类别。

本次精确v1完整题摘及sole R17/R19准入校准支持继续核验的具体差额：SAE方向投影与轻reward head的偏好读出取舍；2+1+2=5。该句仅准入命题，不是作者效果已证；精确v1必要机制、对照/费用与反证及具体Books仍普通待办。[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)保原件与明确分工，未读不列外部H；不由目录、摘要词或映射到章节冒标准/深入完成。

### [Data Descriptions from Large Language Models with Influence Estimation](https://arxiv.org/abs/2511.07897v1)

[v1 标准审阅](https://arxiv.org/html/2511.07897v1)：§3.1–3.3、算法1、§4.1/4.3、表3、§6。用类别外部资料生成描述，通过 TracIn 近似训练样本对验证的影响，叠加 CLIP 相似度选每类描述；冻结 CLIP、先在图像嵌入上训线性分类器再让选中文本参与后续训练。表3 的九个图像数据集对比仅图、仅 IF、仅 CLIP 与 IFT；并非任一代理单用必然增益，例如 EuroSAT 的 IF 低于仅图。影响估计依赖验证样本、模型和多个 checkpoint，类别来源及提示直接改变选材；原文约 2 小时与追加不足 30 分钟的 RTX 3090 叙述只覆盖分类训练，不含全部描述和影响估计。§3.2 的流程先用 TracIn 筛图，但式2 对固定训练/验证集合求和的影响项对同类描述是常数，不能直接改变排序；具体筛图如何进公式未明确。算法1 将权重乘输入，§3.3 写加权 CE，这两种操作一般不等价，不据此交付精确更新配方；分类提升也不是事实正确或因果解释。标准证据独立通过；Books 判断另计。

**Books：仅报告，独立复核通过。** [`TRAIN-DATA` / Ch27「以最终参数为目标的 Data Influence 是 Endpoint-relative Attribution」](../../../../books/part-04-training-system/27-data.md#以最终参数为目标的-data-influence-是-endpoint-relative-attribution)。现有归因段将影响估计与实际训练效用分开。本文连接类别描述生成、TracIn 和固定 CLIP 的复训；影响常数的排名冲突以及权重进入输入还是 loss 的差异未闭，不把局部准确率当能写入的选择规则。

本次精确v1完整题摘及sole R17/R19准入校准支持继续核验的具体差额：数据描述的influence/CLIP选择与下游consumer分责；2+1+2=5。该句仅准入命题，不是作者效果已证；精确v1必要机制、对照/费用与反证及具体Books仍普通待办。[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)保原件与明确分工，未读不列外部H；不由目录、摘要词或映射到章节冒标准/深入完成。

### [DANS-KGC: Diffusion Based Adaptive Negative Sampling for Knowledge Graph Completion](https://arxiv.org/abs/2511.07901v1)

[v1 标准审阅](https://arxiv.org/html/2511.07901v1)：§Methodology 的 DAM/DFS/CCD/DTM、算法与 §Experiments 表1–5。对实体用语义及图结构做难度估计，扩散前向噪声和反向条件以不同方式改变候选难度，课程改变各 epoch 的采样组成；原文 DTM 的文字称档位随 k 增大更难，却又称第1档最难，式16也把第1档设为最高难度，不采用印式的确切由易到难日程。原随机负样本仍参与另一项训练，不是全部以生成负例替换。四张 A6000 的六个图谱补全数据集用头、尾预测的 MRR/Hits；Family 的消融中难度噪声、条件和课程去掉后均退，但这是一个图谱，不保证其他图谱同样获益。扩散步骤、邻域特征和采样再训练都增加开销；类型和邻域相容只筛难例，不证明未知三元组为假，不能从 MRR 推出消除了假负例或找到了通用日程。标准证据独立通过；Books 判断另计。

**Books：仅报告，独立复核通过。** [`AGENT-RAG` / Ch76「表示目标可以来自生成，但生成文本不成为检索事实」](../../../../books/part-07-agent/76-rag.md#表示目标可以来自生成但生成文本不成为检索事实)。已有难负例选择与真实负标签分工。本文提供图谱补全的一种候选制备和课程组合，难度分档公式/文字冲突，Family 的消融不提供跨图谱迁移或保证生成项为负的条件。

精确v1完整题摘/元说明及贡献边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md) §20；准入/分数与arxiv.content/findable/唯一v1/2025规则联合公告日已sole R31逐项核。语义/结构difficulty条件diffusion与负样本hardness curriculum是待必要核验命题，尚未读完Methods/关键评价，不授收益或Books结论；普通必要与唯一owner比较继续。

### [DynaQuant: Dynamic Mixed-Precision Quantization for Learned Image Compression](https://arxiv.org/abs/2511.07903v1)

[v1 标准审阅](https://arxiv.org/html/2511.07903v1)：§Proposed Method（DPA、DGM、DBWS 与联合目标）、表1–4。DPA 用距离相关的近似梯度训练逐通道 scale 和 zero-point；明确按输入激活动态选择的是 DBWS 的每层位宽，训练用 Gumbel-Softmax、推理取最大分数。两者分别是量化映射和位宽预算，不是压缩码流的 bpp。Kodak、JPEG-AI、CLIC 上以 PSNR/bpp 计算同质量的 BD-Rate；表1 Cheng 从固定 DPA 的平均 1.60% 增至动态的 12.18% BD-Rate 损失，表中效率指标提高并不代表同质量无代价。实际端到端仍要计 selector、低位算子实现、打包、kernel 切换和解码端执行，不用表中「Speedup」当实测速率或推广到 LLM；表2–4 显示取值集合和运行点同样影响损失。标准证据独立通过；Books 判断另计。

**Books：仅报告，独立复核通过。** [`INFER-TENSORRT-LLM` / Ch49「量化为什么不自动带来加速」](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)。章内区分数值网格、位宽计划与硬件实际执行；此案例使用图像编解码的码率–失真作为质量侧，不能从较低平均位宽或文中估算推出可比端到端加速，也不直接改变 LLM 的低位计划。

精确v1完整题摘/元说明及贡献边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md) §20；准入/分数与arxiv.content/findable/唯一v1/2025规则联合公告日已sole R31逐项核。内容scale/offset、梯度估计与逐输入layer bit selector分责是待必要核验命题，尚未读完Methods/关键评价，不授收益或Books结论；普通必要与唯一owner比较继续。

### [Laytrol: Preserving Pretrained Knowledge in Layout Control for Multimodal Diffusion Transformers](https://arxiv.org/abs/2511.07934v1)

[v1 标准审阅](https://arxiv.org/html/2511.07934v1)：§3.2–3.4、§4.1/4.4–4.5、表4/6、附录 A。复制 FLUX MM-DiT 的 block 形成独立布局分支，零初始位置投影让复制分支先读熟悉的文本表示，零初始融合让主分支初始输出不变；随后学习按框中心定位的信息注入。LaySyn 依赖基础模型生成和 detector 框标注，COCO 对照的 200K 步消融中，复制初始化对 FID、mIoU、AP 的增量最大；主训练用 FLUX.1-dev、512×512、8×H100、500K 步，T2I-CompBench 的布局前置用 GPT-4o。默认成本表中轻配置 Laytrol-6 仍比 FLUX 慢（4.3s 对 2.9s）且用更多显存，稀疏放置也有布局质量退让。起始等价不证明训练后保持所有旧行为；评估包含框检测及有限风格对照，不把生成器自造数据当分布覆盖证明。标准证据独立通过；Books 判断或书稿验收另计。

**Books：已有覆盖，独立复核通过。** [`MULTIMODAL-GENERATIVE-PARADIGMS` / Ch24「几何共同生成扩大了输出类型，没有自动升级为环境动力学」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#几何共同生成扩大了输出类型没有自动升级为环境动力学)。已有复制控制分支、零初始化投影在起点接回原主干的案例，明确不保证适配后所有原行为仍在。FLUX 布局的检测式对照、复制与位置条件的取舍可留日报；不由布局质量推导旧生成分布保持。

精确v1完整题摘/元说明及贡献边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md) §20；准入/分数与arxiv.content/findable/唯一v1/2025规则联合公告日已sole R31逐项核。继承初始化与layout条件适配分支须另验旧行为保持是待必要核验命题，尚未读完Methods/关键评价，不授收益或Books结论；普通必要与唯一owner比较继续。

### [Thinker: Training LLMs in Hierarchical Thinking for Deep Search via Multi-Turn Interaction](https://arxiv.org/abs/2511.07943v1)

[v1 标准审阅](https://arxiv.org/html/2511.07943v1)：§3.1–3.4、§4.1–4.4、表1与附录 P 表24。用自然语言解释题意、形式化操作表达子问题依赖和检索，再按子题先答后测（模型自判与生成概率条件均通过才跳过检索），检索后按状态续证或停轮。Qwen2.5 3B/7B 的七组精确匹配覆盖单跳、多跳及不同训练人口，7B 均分提高但 TriviaQA 低于 ZeroSearch，部分对手见过 MuSiQue 也不能作同域公平归因。8×A100-80GB 的可比计时用同硬件但样本数、epoch 和目标不同；200 线程测得表24 推理每样本摊销比两对照高，平均检索量近似不等于 token 或成本相同。形式消费可核依赖，不使自信、可执行或检索到的文档等于完备证据。标准证据独立通过；Books 判断另计。

**Books：已有覆盖，独立复核通过。** [`AGENT-RAG` / Ch76「多跳检索的停止条件应由 Evidence Gap 驱动」](../../../../books/part-07-agent/76-rag.md#多跳检索的停止条件应由-evidence-gap-驱动)。已有按当前缺证选择查询、维护预算并独立验收答案的主线。按子题先答、用双置信门跳检索的是有误判可能的选择信号，不改变依据支持集而停的条件；平均调用数不能替换完整成本。

精确v1完整题摘/元说明及贡献边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md) §20；准入/分数与arxiv.content/findable/唯一v1/2025规则联合公告日已sole R31逐项核。NL/function双表示依赖与知识边界跳搜改变分解接口是待必要核验命题，尚未读完Methods/关键评价，不授收益或Books结论；普通必要与唯一owner比较继续。

### [Multi-Modal Assistance for Unsupervised Domain Adaptation on Point Cloud 3D Object Detection](https://arxiv.org/abs/2511.07966v1)

[v1 标准审阅](https://arxiv.org/html/2511.07966v1)：§Method、表1–5及速度对照。用摄像头内外参把标签或 teacher 伪标签投到 2D，图像区域和生成描述仅训练时作特权目标；部署的融合支路读取由点云预测的表示，不读相机或实际文字。target 自训练另合并 2D 检测回推的 3D 伪标签、EMA teacher 及 student↔teacher 特征约束。Waymo、KITTI、nuScenes 三域的 car AP@0.7；表3 双阶段行离线 AP 最高；其值与表2启用 STA 的完整配置相同、表3 未列 STA 状态，不能把差异单独归因于两阶段图文对齐，表1 并非所有方法和方向都领先。RTX 4090 的 PointPillars 对照为 82.55→79.43 FPS，故不是零部署工作；还要计标定、视觉及语言教师制备、伪标签错误和自训练。有配对传感器的离线检测证据不能替闭环驾驶安全或图文永远优于点云。标准证据独立通过；Books 判断另计。

**Books：已有覆盖，独立复核通过。** [`MULTIMODAL-EMBODIED-VLA` / Ch26「几何先验如何进入表示、监督与动作读口」](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#几何先验如何进入表示监督与动作读口)。已有部署不获得训练期特权数据、仍可由辅助目标塑造表示的分支，也要求分别验真实几何和后续任务。该点云检测只作离线传感器对照，分项收益未隔离 STA，不由目标域 AP 证明闭环能力。

精确v1完整题摘/元说明及贡献边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md) §20；准入/分数与arxiv.content/findable/唯一v1/2025规则联合公告日已sole R31逐项核。image/text桥接3D teacher伪标的训练特权与部署模态分责是待必要核验命题，尚未读完Methods/关键评价，不授收益或Books结论；普通必要与唯一owner比较继续。

### [TimeFlow: Towards Stochastic-Aware and Efficient Time Series Generation via Flow Matching Modeling](https://arxiv.org/abs/2511.07968v1)

[v1 标准审阅](https://arxiv.org/html/2511.07968v1)：§4.2–4.4（式3–8）、§5.1/5.4–5.6、表2–3。移动均值拆 trend/residual，残差经交叉注意力再经多尺度卷积调制 trend，最后跨层求和及投影；无条件采样显式加 Brownian 项，条件补全依赖已知位置掩码及扰动日程，不等于同一个无条件求解器。式6 若其加性噪声按文意在给定 x_t 与 t 时独立、零均值且方差不依赖模型，且噪声与目标速度的条件交叉项期望为零，展开平方后只多一项常数；可改变单次梯度波动，不单由该式证明学习了内在随机性。有限 Stocks、MuJoCo 等对比 Diffusion-TS 的训练/采样时间，收益随任务不同；fMRI 去掉 encoder 的 discriminative 指标反而改善，ETTh 的噪声敏感度也不能外推 Energy。按骨干、求解步、全前向及条件注入计费，不由分布相似证明外部过程因果或普遍实时。标准证据独立通过；Books 判断另计。

**Books：已写入并通过独立复核。** [`MULTIMODAL-GENERATIVE-PARADIGMS` / Ch24「同一路径上的目标、条件与数值修正」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同一路径上的目标条件与数值修正)，在扰动感知分支的采样与边界段后、削弱跨时间依赖得到引导场的段前。实际写入的段落、独立来源标记与章末 Review notes：

> 还需检查训练中的随机项放在了哪里。若只在平方速度损失的预测上加噪，在给定输入和时刻时噪声零均值、与目标速度的交叉项期望为零，且其方差不依赖模型，则展开平方只多出一个与模型无关的常数。它能改变有限样本梯度的波动，却未改变期望平方损失的最优解。[受限时序生成案例](https://arxiv.org/html/2511.07968v1)也在无条件采样时改变了随机过程；那是求解器消费的噪声，不能由上面的训练等式继承终态分布保证。应分开对照目标、骨干、采样噪声与成本，不把随机校正的收益全归一种训练项。
>
> `<!-- source-family:SF-2025-ARXIV-2511-07968 -->`
>
> - `SF-2025-ARXIV-2511-07968` — Daily 2025-11-13 补查，v1 式6–8、表2–3；条件矩展开为本书推导，只针对所印平方目标，不推翻有限实验，不采任意条件保持、物理意义或普遍加速；未复现。 独立证据与写入复核见日报 §6。

精确v1完整题摘/元说明及贡献边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md) §20；准入/分数与arxiv.content/findable/唯一v1/2025规则联合公告日已sole R31逐项核。velocity分解与SDE随机项改变flow训练/采样路径是待必要核验命题，尚未读完Methods/关键评价，不授收益或Books结论；普通必要与唯一owner比较继续。

### [Continual Unlearning for Text-to-Image Diffusion Models: A Regularization Perspective](https://arxiv.org/abs/2511.07970v1)

[v1 标准审阅](https://arxiv.org/html/2511.07970v1)：§4–5、§6.4、§7.2–7.3、图6–9。逐次删除生成概念会累积改动，目标能被抑制而保留域内外表现仍退；单看每轮删除分数看不出来。作者比较更新约束、选择微调、merge，再用附近概念向量的张成空间约束对 K/V 投影的训练更新。保住固定线性投影对该 span 的作用不等保住整条生成分布，原普通逆要求列独立，邻域不能代表全部待保留功能。ConAbl 样式/物体设置中域内保留改善，物体的跨域保留不总优于其他正则，按 UA 与两类保留分开而非只报调和均值。需计每轮筛参照、梯度计算、子空间求解和完整旧能力测试；不据此证明彻底删除训练记录、普遍保真或隐私合规。标准证据独立通过；Books 判断另计。

**Books：仅报告，独立复核通过。** [Ch72「从定位到修复：干预范围小，不等于影响范围小」](../../../../books/part-06-ai-infrastructure/72-security.md#从定位到修复干预范围小不等于影响范围小)已有局部干预后的独立回归要求，但不覆盖论文特有的连续删除后累积漂移与固定概念子空间保护的边界。两者只在论文指定序列和评测上得到有限对照，不据此新增一般平台规则，也不证明遗忘完成或原分布保持。

精确v1完整题摘/元说明及贡献边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md) §20；准入/分数与arxiv.content/findable/唯一v1/2025规则联合公告日已sole R31逐项核。顺序unlearning累计drift与语义gradient投影的保留取舍是待必要核验命题，尚未读完Methods/关键评价，不授收益或Books结论；普通必要与唯一owner比较继续。

### [Low-Rank Curvature for Zeroth-Order Optimization in LLM Fine-Tuning](https://arxiv.org/abs/2511.07971v1)

[v1 标准审阅](https://arxiv.org/html/2511.07971v1)：§4.1–4.4、算法1、表1/3/4。零阶优化不是只挑一个低秩权重子空间：用阻尼加低秩成分改变整层参数扰动的协方差，同一小批次做 K 次前向，leave-one-out 基线分别用于权重均值和扰动方向的估计。表1的 O(n) 只指矩阵层新增协方差状态，不是整步显存；表4 LLaMA-3-8B BF16 峰值 33.6 GB，低于 MeZO-Adam 的 46.2 GB，高于基础 MeZO 的 18.4 GB 和 LOZO 的 17.4 GB。表3 OPT-13B 四项均值只为 63.5 对基础 MeZO 63.4，单项会退；§5 主实验每步均用 6 次前向，仍不能用每步曲线证明同 wall-clock 更快；表5的两个目标精度对照中，LOREN 累计前向次数最少但 wall-clock 均第二。并行跑前向仍占算力，读出方向状态和扰动需计账。不把它等同 LoRA、预训练普遍替代或低显存无损保证。标准证据独立通过；Books 判断或书稿验收另计。

**Books：已写入并通过独立复核。** [`TRAIN-PRETRAINING` / Ch28「不保留反向图时，更新仍须可复算」](../../../../books/part-04-training-system/28-pretraining.md#不保留反向图时更新仍须可复算)，在按目标构造低秩 basis 的段后、以 forward-only 资源帮助估二阶 scale 的段前。实际写入的段落、独立来源标记与章末 Review notes：

> 缩窄可更新的子空间，与只改变探测方向的概率是两个选择。后一种仍可在全部参数方向上采样，但给不同方向分配不同的扰动尺度。一条[零阶优化的有限对照](https://arxiv.org/html/2511.07971v1)给每个曲率近似块的正阻尼底座加上秩一项；扰动协方差取这个曲率块的逆，因此是在各向同性协方差底座上减去一项秩一修正，仍为正定。低秩描述的是修正，不限制模型只能在低秩子空间更新。同一批多次前向的损失及留一基线共同更新参数和方向分布。这不等于 LoRA。因而要把新增协方差状态和整次运行的显存峰值分开，也要分别衡量达到目标所需的前向次数与墙钟。两项报告的达标对照中，累计前向次数都最少，但平均用时都不是最快；当方向估计或前向成本不合算时，仍可保留各向同性探测或使用可用的一阶路径。
>
> `<!-- source-family:SF-2025-ARXIV-2511-07971 -->`
>
> - `SF-2025-ARXIV-2511-07971` — Daily 2025-11-13 补查，v1 §4、表1/3–5；采用曲率正阻尼加秩一、取逆后全支集探测与低秩受限更新的区别，保留五次重复的达标对照及整次运行峰值显存高于基础 MeZO 的边界；未复现。 独立证据与写入复核见日报 §6。

精确v1完整题摘/元说明及贡献边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md) §20；准入/分数与arxiv.content/findable/唯一v1/2025规则联合公告日已sole R31逐项核。anisotropic低秩曲率与RLOO改变ZO的memory/query取舍是待必要核验命题，尚未读完Methods/关键评价，不授收益或Books结论；普通必要与唯一owner比较继续。

### [Benchmarking Multi-Step Legal Reasoning and Analyzing Chain-of-Thought Effects in Large Language Models](https://arxiv.org/abs/2511.07979v1)

消费sole R39实际必要，不重Methods。的EX本轮不通过，请只重开具体反证命题而非重整池。** PPP/IRAC领域字段本身不足，但原文还有同模型/同case加固定人写六步scaffold后，有的模型改善、有的（QwQ/R1等）两类分数均明显反退的直接对照；这不是纯榜单换域，改变的是“专家顺序可不经模型回归统一加在reasoning模型上”的prompt选择。新验证/负面局部证据按Research§3可准入，不要求其提出全新训练机制；Books已有边界不能反向取消贡献。建议2+1+2=5窄P（owner候选AGENT-PROMPT Ch74，具体比较待writer），不据33.8pp造跨模型尺度定律或认知内因。

已实际补其必要决定域，writer无需再无差别读Methods：HTML§3.2/4.1–4.3/5/AppendixB与[原v1 PDF](https://arxiv.org/pdf/2511.07979v1)p1/3–9（内存解析，未写副本）实际读，PDFp6 Listing4.1完整六步/自主规划prompt已核，正文Table3与PDFp9一致。1389/43字段、2+1人审、singlepass/T.2/p.9、exact与cos>.6/三档judge是不同目标；380人评样本87.96%agreement非真实法律/faithfulness保证，R1/V3 judge身份主文/附录有差额不抹。单次运行/预算与长度未完全matched、fixed顺序具体内容与自由指令同时变化，故仅该scaffold在此协议下可反退，不能唯一归因“内部并行路径被阻断/Hydra”；无通用法律正确性/部署建议。ROUGE对单Lawyer语料低不证所有被测模型无pretrain污染。HTML页首出现2026编排日期，已回到PDFp1 November12,2025与v1标识，不拿编排日重属；未认证所有HTML逐字历史等同。

当前Books：已有覆盖：AGENT-PROMPT [实际owner](../../../../books/part-07-agent/74-prompt.md)的专家scaffold须按consumer/版本回归，反退保原提示/无scaffold；same sole R44具体NC通过，不写Books/注。

日期复用R39逐行联合界：同DOI arxiv.content/findable、唯一Submitted-v1 Nov11 08:45:29–09:47:13Z、registered Nov12 02:58:22–02:59:52Z与2025公告/发号规则，使整个可能公告区间在BJTNov12；字段不改名public，不证明全球first。具名早稿08028/08043另留缺口，不借其问题阻断这六项。详[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)及[同sole实际校准](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)。

### [VSPO: Validating Semantic Pitfalls in Ontology via LLM-Based CQ Generation](https://arxiv.org/abs/2511.07991v1)

精确v1完整题摘与贡献/5或6分已same sole R39校准，尚非必要证据完成。P：CQ文本相似不验ontology语义缺陷→NL定义与TBox公理删改/union-intersection错配构造，微调生成可针对pitfall的CQ→验证问题的target应否是语义反例而非语言相似。拟2+1+2=5，PLATFORM-EVALUATION-SYSTEM；合成定义/公理不是现实专家真值、rule-based不能一概不可能，需necessary核标签/验证器/信息权限/precision-recall人口与费用。

必要机制、对照/信息权限、收益与全部代价及直接反侧仍普通待读；不由上述准入命题授作者宣传、实现/复现或Books整合。

日期复用R39逐行联合界：同DOI arxiv.content/findable、唯一Submitted-v1 Nov11 08:45:29–09:47:13Z、registered Nov12 02:58:22–02:59:52Z与2025公告/发号规则，使整个可能公告区间在BJTNov12；字段不改名public，不证明全球first。具名早稿08028/08043另留缺口，不借其问题阻断这六项。详[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)及[同sole实际校准](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)。


当前Books：已有覆盖：PLATFORM-EVALUATION-SYSTEM [实际owner](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的生成问题/合成reference、文字相似、独立语义与真实intent分责；same sole R57必要/具体NC通过，不写Books/注。

### [Enhancing Logical Expressiveness in Graph Neural Networks via Path-Neighbor Aggregation](https://arxiv.org/abs/2511.07994v1)

R53首次必要/有限反例与R64完整PRE有效；writer §57原两完整段/独立marker/本人整注经root精确授权已实际SAVE及完整局部自读，§60记录Ch5 SHA47b68f903558830827f98a4221c51c51c53579c1110fc31dde640200dc823801。只端点distance-pair分组路径支持与原consumer融合，不采未闭Lemma8/Theorem12普遍层级；存在见证-v-恰一计数、pool/深度与长邻域/时间内存反侧、全费保。same sole R80已实际磁盘POST通过，不重存原书段/注。

当前Books：整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)端点distance-pair分组路径支持；原稿SAVE/fullselfread及same sole R80 actualPOST通过，不授未闭严格定理。

### [EAGLE: Episodic Appearance- and Geometry-aware Memory for Unified 2D-3D Visual Query Localization in Egocentric Vision](https://arxiv.org/abs/2511.08007v1)

消费sole R55完整首次必要、writer §56具体owner及R66 NC：appearance/geometry两bank与DCF在线更新不把自产高置信变真标签，GT坐标对齐不授无GT部署；当前支持/地图状态与真实consumer、缓存污染/重置及原路径分验，所有更新/检索/训练费用计。未核代码/复现或普遍实时。

当前Books：已有覆盖：`MULTIMODAL-REPRESENTATION` [实际owner](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)的原query锚/派生历史、在线更新前后与高置信非真标签分责；同sole R66具体NC通过，不写Books/注。完整必要/反侧、原件与读域见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立有效层见[同sole实际记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披配置不补，未执行实验不冒复现。

### [Combining LLM Semantic Reasoning with GNN Structural Modeling for Multi-view Multi-Label Feature Selection](https://arxiv.org/abs/2511.08008v1)

消费sole R56完整首次必要、writer §56与R66 NC：LLM只读取feature/view/label描述而非真实样本，描述语义图与MI/共现统计图经TypeAwareGAT选择坐标；边/attention不是真相关，zero分母/初始化/loss/split未闭不补执行配方、不断言已证泄漏。Yeast去semantic可反优、信息权限与全LLM/构图训练费保，不引入genomics应用路线。

当前Books：已有覆盖：`WORLDVIEW-REPRESENTATION` [实际owner](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)的描述关系先验/统计关系与真实consumer、内部边非真相关分责；同sole R66具体NC通过，不写Books/注。完整必要/反侧、原件与读域见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立有效层见[同sole实际记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披配置不补，未执行实验不冒复现。

### [Numerical Sensitivity and Robustness: Exploring the Flaws of Mathematical Reasoning in Large Language Models](https://arxiv.org/abs/2511.08022v1)

writer §47完整必要及sole R69对应独核：数字/非数字语句来源、指代/话语与候选池同变，Jennie/Rosie实际she反例不能隔离数值因果；94.09→84.46为9.63pp，51.55只单模型极值。删question仍按原target计分不唯一识别记忆/污染，保13model/GSM8K及AIME四commercial人口、完整搜索/调用费用与ND配置，不授普遍无理解。

当前Books：已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [实际owner](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的扰动语义/target、信息权限、dose/人口与无question非唯一污染归因；同sole R69具体NC通过，不写Books/注。完整必要/反侧、原件与读域见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立有效层见[同sole实际记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披配置不补，未执行实验不冒复现。

### [Dual-Process Scaffold Reasoning for Enhancing LLM Code Debugging](https://arxiv.org/abs/2511.08052v1)

消费same sole R63首次必要、writer §63具体Books：单提示Scaffold/Analysis/Integration stream不是隔离两Agent，中途show outputs非真实工具执行；候选reference与测试可共同错，外部LeetCode分数不回授内部观测。1414题/731多错、四模型平均82.84非单GPT4.1mini88.91；SR-A多slice反优/Hard反退与Medium正文/表差额保，全候选/比较/重写和独立终验费计。唯一Ch80实际盲再回答/反馈独立性/候选保留具体NC待sole，不重复Methods。

当前Books：已有覆盖：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md)规范重建候选/原诊断比较、反馈独立性与真实终验；same sole R78具体NC通过，不授单提示隔离或中途真实执行。

### [MSCR: Exploring the Vulnerability of LLMs' Mathematical Reasoning Abilities Using Multi-Source Candidate Replacement](https://arxiv.org/abs/2511.08055v1)

消费same sole R65首次必要和writer §63：三候选源局部/全局替换、by150%-v-to150%实际改变答案，judge错答不能认证语义保持；自适应搜到错答混多次T.6随机性，三run SD不代同预算未扰动对照。o3/GPT4o是gemma迁移人口，pp/相对率与平均/尾部response token分开，全候选target/judge/语义核验费保。中心整体保义/纯因果不采用；限定语义target/搜索人口/预算已有Ch66覆盖请求待核，不整族普通H。

当前Books：已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)语义/答案资格、完整自适应搜索人口与预算；same sole R78 NC通过，整体保义/纯因果中心仍隔离。

### [From LLMs to Agents: A Comparative Evaluation of LLMs and LLM-based Agents in Security Patch Detection](https://arxiv.org/abs/2511.08060v1)

writer §55必要/表III实际PDF读数与sole R70对应独核：Plain只diff、Aug额外message/source/CVE/CWE、ReAct原改code/tool权限同变；库存35000不认证独立测试人口。Plain平均ACC53.4617/FPR20.2517/F1 52.8833与印值不符，无权重不改表；正文86.15称accuracy而表为precision、ACC57.32。CoT与CW反侧、模型身份疑点及全调用/工具/失败费保，不授排名/均值或生产安全。

当前Books：已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [实际owner](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的输入/工具信息权限、分项与聚合、分类提案与真实修补验证；同sole R70具体NC通过，不写Books/注。完整必要/反侧、原件与读域见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立有效层见[同sole实际记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披配置不补，未执行实验不冒复现。

### [Taming Identity Consistency and Prompt Diversity in Diffusion Models via Latent Concatenation and Masked Conditional Flow Matching](https://arxiv.org/abs/2511.08061v1)

消费same sole R67首次必要和writer §63：target/reference宽拼接与共享attention/RoPE、target lossmask不隔断共享参数/条件反传；reference噪声钳制recipe未闭不补。10Kgrid/220Kpair与双阶段LoRA训练/teacher过滤全费，CHARIS benchmark四axis非五轴，filter又不同且同VLM共享偏差，空MatchRegions与指标配置差额保。Ch24实际target支持-v-梯度/区域传播已有覆盖请求待核，不授全部身份/净速。

当前Books：已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)条件/监督mask、共享参数梯度与实际身份/背景分验；same sole R78 NC通过，不授reference梯度隔离。

### [I2E: Real-Time Image-to-Event Conversion for High-Performance Spiking Neural Networks](https://arxiv.org/abs/2511.08065v1)

消费same sole R68首次必要和writer §64完整PRE：静态RGB Value按八位移差分、range阈值ON/OFF，仅人工方向/时步而非真实sensor时间。在线转换可把crop放前，最大分类差额含augmentation/预训；0.1ms不同测量、18.9倍首层估算、47GB-v146GBJPEG不同codec与T2比例推算不授全链实测。全部转换/增强/训练/存储费保，未核代码/复现。唯一Ch23人工事件生产/转换前augmentation具体gap P15原完整PRE已R79通过，未授写位未写书。

后到实际层：R68必要/R79 PRE与原稿实际SAVE/fullselfread有效，R94实际磁盘POST通过；同canonical §70隔离远端并发Nov14两具名插入，不重存本篇或他人内容。

当前Books：整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)人工事件生产/转换前augmentation；原稿SAVE/fullselfread与same sole R94 actualPOST通过。

完整必要/原件与采用边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立实际层见[同sole记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披字段不补，未执行不冒复现。

### [Information Capacity: Evaluating the Efficiency of Large Language Models via Text Compression](https://arxiv.org/abs/2511.08066v1)

writer §55必要及sole R70对应独核：各tokenizer1024截取的raw字节不同，所选长文本人口、共享TS分子与dataset-specific bias拟合不证独立智力/scaling。Table5实际Qwen3-0.6B-Base，whole-sample b诊断1.006206-v-per-token .206998才配.2070；只暴露单位未闭，不私修式4。MoE activated FLOPs不等驻留/通信/实测效率，NLL非实际codec或全部能力，配置/ND与全部测量校准/执行费保。

当前Books：已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [实际owner](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的复合metric单位/分项/校准与tokenizer人口、NLL与实际runtime分责；同sole R70具体NC通过，不写Books/注。完整必要/反侧、原件与读域见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立有效层见[同sole实际记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披配置不补，未执行实验不冒复现。

### [CLIP is All You Need for Human-like Semantic Representations in Stable Diffusion](https://arxiv.org/abs/2511.08075v1)

消费R98唯一首次必要：1000对象概念/229人评分属性而非逐图标签，50×50steps、CLIP/UNet不同位/步的ridge读出，5外4内按object分折。PCA训练域未闭不私称泄漏；线性可读性不识别全部信息/语义因果，置换/多重比较与全生成/probe费用保，不授denoiser只是decoder。


完整必要/原件与采用边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立实际层见[同sole记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披字段不补，未执行不冒复现。

后到实际层（R102–104/本次恢复）：完整消费R98首次必要，actual Ch23信息未进入-v-可读未使用、线性probe非全部prior/因果与Ch5三命题/可逆变换边界已比，§83具体NC待same sole对应核，未预已有覆盖。

当前Books：已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)标签对象/reader/component与真实消费/因果分责；same sole R107具体NC通过，无写入。

### [Stuart-Landau Oscillatory Graph Neural Network](https://arxiv.org/abs/2511.08094v1)

消费R99唯一首次必要：连续SL幅度/phase与正则分支不自动授learned forcing稳定；Eq27/Alg1漏αR与Newton对应不同方程、phase正负冲突及β0/Cardano边界不补。节点多split/init/实际搜索和反退保，IMEX/约2倍训练与100倍局部solver非同一全费；具体采用与owner仍待writer，不把全族H。


完整必要/原件与采用边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立实际层见[同sole记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披字段不补，未执行不冒复现。

后到实际层（R102–104/本次恢复）：完整消费R99首次必要，actual Ch5 graph传播偏好与幅度/phase、隐显式更新责任差额已比；§86原两段/marker/整注P23完整PRE待核，印式αR/phase/Cardano/β0和critical保证仍隔离，未写书。

R116实际磁盘POST通过：P23原稿两段/独立marker/本人整注与完整两肩/绑定各一次，扣新增后全文件逐字等于写前；canonical §94保真实SAVE/自读与SHA，所有源限制仍保，不重必要/PRE或行政重存。

当前Books：整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) P23原精确授权稿实际SAVE/fullselfread，同sole R116真实磁盘POST通过，不重存。

### [DiffuGR: Generative Document Retrieval with Diffusion Language Models](https://arxiv.org/abs/2511.08150v1)

R100 exact-v1 §3–6/式1–9/T2–8/A1–2首次必要完整消费，不再称未读Methods。只mask DocID denoising NLL上界而非独立relevance loss，RQ长3/文字最长12碰撞未闭；Eq7已unmask保留，非所有早期错误可重写。query改写/中间候选须filter/map/去重，invalidID未闭。NQ109739/MS323569抽样docs、预训/DocT5造数混杂、R@1/MRR增量是百分点/多项反退与主附表差额保；paired t-test实有不授全架构因果。所有码本/配对/训练/多步/改写/维护/reader费计，hardware/precision/concurrency/SLO未披不补。actual Ch76 AR-ID与连续集合diffusion并不含本离散位置commit差额，P21完整PRE§84待核。

R116实际磁盘POST通过：P21原稿两段/独立marker/本人整注与完整两肩/绑定各一次，扣新增后全文件逐字等于写前；canonical §92保真实SAVE/自读与SHA，所有源限制仍保，不重必要/PRE或行政重存。

当前Books：整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) P21原精确授权稿实际SAVE/fullselfread，同sole R116真实磁盘POST通过，不重存。

### [Boomda: Balanced Multi-objective Optimization for Multimodal Domain Adaptation](https://arxiv.org/abs/2511.08152v1)

R101 exact-v1 §3–5/式1–14/Def1/P1–4/Thm1/Alg1/AppA–E首次必要完整消费。source监督/target投票/CORAL与各representation梯度Gram/正对角逆数近似分责；可逆缩放可改logvar不改离散MI、零对角逆数不存在、Jacobian上界最小不继承原参数共同下降三个有限反侧保，不采一般IB/Pareto保证或指控代码。两人工corruption域非自然跨库、3runs实有、slice反退及FW-v-闭式每epoch计时非全训练费用保；全部预训/目标评分/两backward/权重与回归费计。actual Ch23 DCT梯度proxy不含Gram→参数接口差额，P22完整PRE§85待核。

R116实际磁盘POST通过：P22原稿两段/独立marker/本人整注与完整两肩/绑定各一次，扣新增后全文件逐字等于写前；canonical §93保真实SAVE/自读与SHA，所有源限制仍保，不重必要/PRE或行政重存。

当前Books：整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) P22原精确授权稿实际SAVE/fullselfread，同sole R116真实磁盘POST通过，不重存。

### [oboro: Text-to-Image Synthesis on Limited Data using Flow-based Diffusion Transformer with MMH Attention](https://arxiv.org/abs/2511.08168v1)

writer §55必要及sole R71对应独核：各层8/16/24/48头不证明头角色唯一因果，T5XXL/FLUXVAE为已有组件；DBSCAN/caption不认证全去重/版权。16H100训练史、不同分辨率/批与全费保；base FID/GenEval/aesthetic反退，88.3%为未公开anime variant，不混总体身份/成本或授普遍效率。

当前Books：已有覆盖：`MODEL-MULTI-HEAD-ATTENTION` [实际owner](../../../../books/part-02-model/15-multi-head-attention.md)的H与headwidth/容量、角色证据与真实质量/训练预算分责；同sole R71具体NC通过，不写Books/注。完整必要/反侧、原件与读域见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立有效层见[同sole实际记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披配置不补，未执行实验不冒复现。

### [An Efficient Training Pipeline for Reasoning Graphical User Interface Agents](https://arxiv.org/abs/2511.08172v1)

实际本日exact-v1 §3–5/五主表/A/B完整必要已备；判难不等正确，easy训ranker对clean评价不证明hard/noisy过滤。4.8M/12K约400倍非400%/compute，同ScreenSpot选点/报告、GT标出teacher与全24配置/GRPO费保；Mind2Web只element、Android500steps/OmniAct非真实闭环安全，多slice反退保。


完整必要/原件与采用边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立实际层见[同sole记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披字段不补，未执行不冒复现。

后到实际层（R102–104/本次恢复）：writer §75必要和R104完整独立对应有效；actual Ch27高loss可能错标签、clean-reference域支持与独立test/全选择费用具体覆盖通过。不把ScreenSpot选点后再报告当独立heldout、不授hard/noisy全真或闭环GUI成功；无需改书。

当前Books：已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)高loss-v-标签支持、reference人口/独立test及全选择费用；sole R104独立必要与具体NC通过，无写入。

### [Proof Minimization in Neural Network Verification](https://arxiv.org/abs/2511.08198v1)

actual exact-v1 §2–4全式/Alg1–3/Thm3.1/全部六suite分母及§5–6必要完成；只拟给定proof依赖闭包/lemma scope与删后可信checker，不采用lower贡献符号、δ等Δ为0、signed排序最小性未闭recipe。共同solve平均、验证/检查两费用、MaxLeaky反退与理想NN-v-部署保。


完整必要/原件与采用边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立实际层见[同sole记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披字段不补，未执行不冒复现。


R105独立必要已核，**旧lower-ReLU嵌入漏掉a=f−z≥0，不作反证，现明确撤回**。合法替代为z∈[−1,0]、f=ReLU(z)、y=f且y≥1，input f∈[0,1]、a=f−z∈[0,2]、a≥0；合法lemma给u(f)=0。w作用f−y=0时tight Δ=u(f)−l(y)=−1，删lemma回input1后Δ0；LP点z0/f1/y1/a1满足全部线性式/辅助界但违反ReLU。原完整query仍UNSAT，只否定删后这份Farkas向量继续证严格矛盾，不指控代码接受假证。lower印贡献符号/≤恰等零/signed排序最小性仍为各自有限条件诊断，不私补Alg2/3。

§6将扩展checker支持bound-tightening lemma proofs列未来工作，故当前native checking计时**不认证每个bound-lemma证明已完整外部核验**；不能由较小proof/较快checking说整个形式证明实现已验。全部证明构造/metadata/依赖/求解与完整独立重check费用保，受限Alg1与完整checker是采用义务，不是本篇已交付保证。R106原两段/marker/整注PRE不受此报告窄纠影响，不行政重存；本差异交同sole独核，未授权不改Books。

R116实际磁盘POST通过：P20原稿两段/独立marker/本人整注与完整两肩/绑定各一次，扣新增后全文件逐字等于写前；canonical §91保真实SAVE/自读与SHA，所有源限制仍保，不重必要/PRE或行政重存。

当前Books：整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) P20原精确授权稿实际SAVE/fullselfread，同sole R116真实磁盘POST通过，不重存。

### [Remodeling Semantic Correlations in Vision-Language Fine-Tuning](https://arxiv.org/abs/2511.08238v1)

本日精确v1 §3全式/Alg1、§4设置/T1–5/消融/直接限制和§5首次必要完成（252242B），未核图像素/代码/复现。CLIP中层12/24与末层独立窄projector平均，可训对角Λ不是逐输入可靠性；SiLU(QKᵀ)非softmax，M逐row低分pair跨层累乘衰减不等硬删或语义冗余。Alg I-v-prose全ones、dot-v-Hadamard和s/.5/δ%未闭不补recipe；负SiLU乘.85向零而非signed值下降。主QA .87/.63是百分点、多个slice反退，COCO BLEU37.3−36.6=.7非正文.9且BLIP2更高；累计ablation不等独立factorial。8×A800 train4/infer64的7B时间.28→.29/1.88→1.93、13B .46→.48/3.07→3.17略慢，不采increased speeds；precision/完整生成条件/SLO和重复CI未披。全部特征/双projector/M排序驻留/训练及回归费保，5分不改。

当前Books：R121必要对应已通过；actual Ch23比较后只pair级跨层衰减状态差额准备P28完整PRE，见[canonical §108](../_sources/daily-20251113/REPAIR_20261105.md)。未授权未写书，不预I；原式/Alg冲突与反侧保，普通进行。

### [PrefPoE: Advantage-Guided Preference Fusion for Learning Where to Explore](https://arxiv.org/abs/2511.08241v1)

本日exact-v1 §3–6全部机制/理论/主表与A–F直接证明、设置、AlgA1首次必要完成（378968B），未核图像素/代码/复现。共享main/pref head，连续PD Gaussian加权precision或离散归一PoE、fused rollout/GAE与联合loss分责，PPO ratio身份/stopgrad未闭不补。Eq2/19固定样本weighted-loglikelihood被E.1换为Ep[A]+entropy目标；ρ均匀/A±1/β=α1时印Boltzmann p=.880797原L导数−2.7622非0，p趋1原L可向负无穷，不授原目标唯一Boltzmann。Thm2带λ⁻¹的正确PD界保，不反证它；漏权重“两者方差都减”由main100/pref1/λ.5→1.9608反证，mean0-v100/unitvar融合KL555.59反证方差小即trust region，离散对向(.99,.01)可增Bernoulli variance。6模拟任务5seeds与10seed/单model50ep/F100ep分人口，真实SD/CI不泛化全域；T2 linear-v-baseline五pair t上界1.208不支持all improvements p<.001。RTX3090/HC90min/4.8%param/8%memory/15%训练费、范围式超参与全部rollout/双head/独立回归费保。6分不改，具体Books普通进行，不把争议当全family未读H。

当前Books：R122首次必要与有限反例独核已过，具体TRAIN-PPO/RLHF唯一owner比较仍普通进行，不以中心争议替普通工作。完整事实见[canonical §90](../_sources/daily-20251113/REPAIR_20261105.md)。

### [Where and What Matters: Sensitivity-Aware Task Vectors for Many-Shot Multimodal In-Context Learning](https://arxiv.org/abs/2511.08246v1)
同sole R126 exact-v1实际首次必要已完整消费，不重Methods。带/不带demonstrations的head差L2只提敏感位置；各位置聚类候选后以带标签reward训练全局REINFORCE selector，冻结weights不等无任务优化。推理取各head边缘argmax替换激活，非joint最优或加向量。100-v400context、主表与baseline口径/单H20/max20token/缺附录支持及全bank/聚类/selector前向费用保，88s只位置搜索非98.5%全pipeline降本，具体Books普通待actualowner。完整事实见[同sole本日原核](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)，未核代码/全部图像素或复现，不预I/NC/DAY。

日期依据：[R45 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r45-第七批十七题摘与决定域)。

### [Melodia: Training-Free Music Editing Guided by Attention Probing in Diffusion Models](https://arxiv.org/abs/2511.08252v1)

**书稿原预审稿（已写入并复核）：** Ch24：放在一次提取参考 Q、当前 K/V 仍由生成状态计算的段（`SF-2025-ARXIV-2511-05219`）之后。

拟新增独立来源标记：`<!-- source-family:SF-2025-ARXIV-2511-08252 -->`。

拟新增 Review notes（原文）：

> - `SF-2025-ARXIV-2511-08252` — Daily 2025-11-13 补查，R128 必要证据已独立复核；同层同时步复用源 Q/K 关系，不覆盖目标 V；保留反演、驻留及反侧，不采语义完全解耦或净加速。 预审与写后结果另见本日报 §6。

> 参考也可以只决定匹配关系，而不提供值向量 V。音乐编辑中的一个[受限反演分支](https://arxiv.org/html/2511.08252v1)先从源音频的反演轨迹提取指定层与时步的 Q、K，再用两者计算权重，读入的 V 却来自当前目标状态。与固定参考 Q、继续使用当前 K/V 不同，这里沿源轨迹复用了整份匹配关系，但没有把源的内容载荷一起覆盖。源与目标的层位、去噪时钟和坐标不对齐时，这份关系不应复用；强注入也可能保留不想保留的内容。免额外训练不是免源反演、状态驻留和第二遍去噪，探针读数也不能把 Q/K 与 V 分别认成纯结构和纯风格。

**Books：已整合，独立写后复核通过。** [MULTIMODAL-GENERATIVE-PARADIGMS / Ch24「参考的来源、提取时刻与注入消费者」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#参考的来源提取时刻与注入消费者要一起保留) 已比较一次提取的参考 Q 与继续使用当前 K/V；「从参考抽出风格或布局」也已有参考轨迹 K/V 进入单一 CFG 分支。R128 的差额是两者之外的第三种读法：沿源音频反演轨迹按层和时步保存 Q/K，只借其匹配权重，读出的载荷仍是当前目标 V。建议纳入现有参考注入比较，明确层与时钟对齐、源反演和驻留费用；不归入推理 KV 缓存，也不采用音乐语义完全解耦、所有层固定分工或净加速。
同sole R128 exact-v1实际首次必要已完整消费，不重Methods。source音频VAE/partial DDIM反演存每层每步QK，reverse只指定层用其关系但消费当前targetV与目标文字CFG，非替整个source状态/免两遍计算。探针低于CA不证SA无category，VAE可逆/语义解耦假设未证；ASB/AMB依比较集且聚合读法.97142857非1.00，不能补未得Appendix实现。77有效人评真实存在但各slice非全胜，硬件/精确walltime/SLO未披，所有反演/QK驻留/搬运/denoise和probe/人审费保，具体Books普通待actualowner。完整事实见[同sole本日原核](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)，未核代码/全部图像素或复现，不预I/NC/DAY。

日期依据：[R45 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r45-第七批十七题摘与决定域)。

### [ImagebindDC: Compressing Multi-modal Data with Imagebind-based Condensation](https://arxiv.org/abs/2511.08263v1)

**Books：已有覆盖，独立复核通过。** 复用[原作者比较 §123](../_sources/daily-20251113/REPAIR_20261105.md)与 R129 的限定证据，本轮独立核对实际章节。[Ch27「覆盖也约束压缩后的小数据集」](../../../../books/part-04-training-system/27-data.md#覆盖也约束压缩后的小数据集) 已比较边缘统计、跨模态关系和下游独立验证，要求把固定编码器与合成数据身份、制备和下游成本一起算。原理论与具体公式反侧保留；已有覆盖只指以上知识命题，不替原完整联合分布或无损主张通过。
R129首次必要完整消费，不重Methods。精确v1 §3–5/式1–14/T1–6/A1–7/Alg1与PDF式3首次必要已实际完成交writer。固定ImageBind中优化synthetic输入，uniCF/cross乘积cosine/joint均值目标不能合称完整联合CF；单位三pair转置保全部边缘/乘积/均值仍改有序joint，PDF复CF恒等式Dirac例4-v-8不齐。主/附pretrain/随机/linearhead、SGD/Adam/评估schedule与4A100/2H100/单A100分流，3repeat±未明不补CI；20DPC不是20总pair，AVE约98%不推广VGGS约81%/NYU零损，局部凝缩5.66×不是全pipeline。全部teacher/频率/凝缩/下游训练费保，中心完整 joint/infinite moments 保证仍隔离，不随 Books 已有覆盖而获采用。完整事实/有限反例见[同sole本日原核](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)，未核全部像素/代码或复现，不预I/NC/DAY。

日期依据：[R45 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r45-第七批十七题摘与决定域)。

### [Dual-Kernel Graph Community Contrastive Learning](https://arxiv.org/abs/2511.08287v1)

**Books：仅报告，独立复核通过。** [MODEL-EMBEDDING / Ch12「事件快照与图结构怎样进入消费者」](../../../../books/part-02-model/12-embedding.md#事件快照与图结构怎样进入消费者) 已说明图快照、传播和任务读出的身份与制备成本，也有用行为教师约束内容表示而不在线重读原交互的对照。R130 支持特定图分区的统计归约和独立的图教师蒸馏，但省掉节点对后仍有社区平方项，固定学生也不会承接新图，原文若干一般误差保证不成立。此处保留为图表示局部反例，提醒复杂度应分别展开节点数和社区数，不将专用社区核或定理搬进 Books，也不误归在线 RAG 的邻接访问。
R130首次必要完整消费，不重Methods。精确v1 Method式6–14/Theory15–16/A五证明/B两variant/Alg1/主T1–2与D T3–6首次必要已实际完成交writer。community统计归约避免显式node-pair但仍m²社区kernel及分区/投影，m随n增长不保证全pipeline线性；K-hop图teacher→另训MLP推理不等图无损或换图自动适配。linear-combination因子化ratio有限.485714-v-.454545、dropout计数不是distinct子结构、逆Lipschitz误用/漏交叉项等理论反侧隔离，合法一般kernel组合不被否定。16graphs/10randomsplitsSD真实披露、聚类/蒸馏局部反退；3090/Windows/PyTorch每epoch时间不等含teacher和第二stage总费，全部制图/teacher/MLP/调参回归费保，具体Books仍普通进行。完整事实/有限反例见[同sole本日原核](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)，未核全部像素/代码或复现，不预I/NC/DAY。

日期依据：[R45 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r45-第七批十七题摘与决定域)。

### [Test-time Diverse Reasoning by Riemannian Activation Steering](https://arxiv.org/abs/2511.08305v1)

本日exact-v1 §3–6/Alg1/主T1–2、AppA全证明及B1–5实际首次必要完成。同步轨迹的hidden加球面约束扰动，logdet(I+Gram)优化只保证代理/理论步长下驻点，不保证语义多样性或正确；同向长度1→1.1时det3→3.42而两向量仍平行。Pass@N是oracle任一正确非部署selector，主表多组反退、固定seed42/两1.5B与judge temp0范围保。A5000/2048token/四steering位置/K20及全部Gram/生成/搜索judge费保，synthetic solver低1.8s不是405B实机或完整SLO。完整首次必要及有限复算见[canonical §110](../_sources/daily-20251113/REPAIR_20261105.md)；本轮独立复核确认以上必要边界。

**Books：仅报告，独立复核通过。** [v1 主表与成本](https://arxiv.org/html/2511.08305v1#S4.T1)中，1.5B base 在 OlympiadBench 的同温度对照存在反退；[附录的模型评委](https://arxiv.org/html/2511.08305v1#A2.SS2)并未先筛正确答案。候选中有正确解不等实际选中了正确解。[Ch20「Parallel Sampling」](../../../../books/part-02-model/20-sampling.md#parallel-sampling)已按候选覆盖、相关错误、选择器及总预算分别验收；该优化没有同总预算的端到端选择效果，不改书。

日期依据：[R45 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r45-第七批十七题摘与决定域)。

### [Text-based Aerial-Ground Person Retrieval](https://arxiv.org/abs/2511.08369v1)

本日exact-v1 Dataset/Method式1–14、全部主表T2–5及两附录T6–12首次必要完成。view预测先限定expert资格，token router再加权；最佳组内K5全选，非组内少选，更不认证view无关语义。印min(|cos|,α)在α0恒0而非标准正交loss，α.1以上封顶不等硬去view；组索引/数量未闭不私修。合成文本/六人test修订与真实身份分责，主R1+1.06pp但多个消融/传统数据反退，缺seedCI。4RTX3090/224²/max77/10epoch/b80、155→226M与412→242samples/s更慢及全部生成训练/索引费保，不授真实人员追踪。完整首次必要及有限复算见[canonical §109](../_sources/daily-20251113/REPAIR_20261105.md)；本轮独立复核确认以上必要边界。

**Books：仅报告，独立复核通过。** [v1 数据与对照](https://arxiv.org/html/2511.08369v1#Sx3)中，人工修订只覆盖测试文字，模型质检不能代替独立人工一致性；未能确认跨来源主体去重、授权、同意或二次使用义务，也不据此断言违规。[Ch23「对齐不是把向量拉近这么简单」](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单)已把几何代理、标注范围与任务表现分开。只采本地评测边界，不外推为通用不变性或许可结论。

日期依据：[R45 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r45-第七批十七题摘与决定域)。

### [SOM Directions are Better than One: Multi-Directional Refusal Suppression in Language Models](https://arxiv.org/abs/2511.08379v1)

**Books：暂缓，不写；中心结论争议已独立确认。** [v1 命题 1 / 式 (6)](https://arxiv.org/html/2511.08379v1#Thmthm1)把随机迭代量写成逐路径范数界，但[所引定理 5.8](https://arxiv.org/pdf/2301.11235#page=28)只支持平方范数的期望界；对原标量递推的有限反例已独立复算。不因此否定抽样均值是平方损失最优点，或断定作者所报实测无效。[v1 评价](https://arxiv.org/html/2511.08379v1#S4.SS1)的 159 条 HarmBench 请求及自动判分仅支持特定测试边界；重复判分不是独立实验重复，不能代替未见请求、良性效用或误拒评价。未证划分独立不等于已证泄漏。只保留争议及限定评测记录，不采原保证；重开条件见 §5。以下留原作者笔记，不把历史笔记的范围写成独核通过。

本日exact-v1 §2–5/7、Alg1–2、AppA–C直接证明/配置/反侧首次必要深入完成。SOM多prototype相对同一benign centroid提方向，非正交投影有序组合不能当joint-span正交消除；二维例可重新引入先前分量。原constant-α逐路径收敛界在iid±1/α.1/w0=0/两次+1时w2=.19>.1反证，不反对有限SOM经验。8模型/159测试、HarmBench judge/多次judge非重训CI、更多k可反退；正常能力和真实安全未证。3A6000/单GPU BO约8h及activation/选层/所有有序搜索和能力回归费保，不给新payload或绕防代码。完整首次必要及有限复算见[canonical §107](../_sources/daily-20251113/REPAIR_20261105.md)；同sole对应待核，具体Books普通继续，未预NC/I/H。

日期依据：[R45 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r45-第七批十七题摘与决定域)。

### [EMAformer: Enhancing Transformer through Embedding Armor for Time Series Forecasting](https://arxiv.org/abs/2511.08396v1)

**书稿原预审稿（已写入并复核）：** Ch12：放在「多字段输入」中事件模型的输入和输出两段之后、LIME 字段分支之前。

拟新增独立来源标记：`<!-- source-family:SF-2025-ARXIV-2511-08396 -->`。

拟新增 Review notes（原文）：

> - `SF-2025-ARXIV-2511-08396` — Daily 2025-11-13 补查，R140 必要证据已独立复核；固定有限索引下三表可吸收到无约束联合表；只采用参数共享和表示集合的区别，不采具体排名或未闭 LayerNorm。 预审与写后结果另见本日报 §6。

> 多字段查表还可同时保存各字段的共享项与一张联合表。设 `c` 是通道，`p` 是预先划分的时间相位，`A[c]`、`B[p]`、`C[c,p]` 是三份同宽向量；将它们相加可让各通道共享相位项、各相位共享通道项。[EMAformer 的有限案例](https://arxiv.org/html/2511.08396v1)说明这一参数化选择。对固定的有限组合，若联合表不受约束，则每格都能直接存上这三个向量的和；三张表也能取前两项为零而表示任意联合表。因此分开参数并未扩大这份查表能表达的函数集合，改变的是共享更新与优化压力，不证明学出了彼此独立的语义。通道、时钟划分、训练覆盖、表容量和旧任务表现仍须一起验收。

**Books：已整合，独立写后复核通过。** [MODEL-EMBEDDING / Ch12「多字段输入还要固定信息的可见时点」](../../../../books/part-02-model/12-embedding.md#多字段输入还要固定信息的可见时点) 已解释不同字段可各自编码到同一宽度后相加；Ch13 负责顺序和注意力位置，而非输入字段表。R140 核到的差额是「各因素的共享项加联合表」改变参数化，不自动扩大表达范围：对固定通道 `c` 与相位 `p`，可把 `A[c]+B[p]+C[c,p]`（三张同宽向量表的和）合并写进一张无约束联合表 `D[c,p]`，反之取 `A=B=0` 即可表示任意 `D`。这只比较有限已编号组合的表示能力；共享更新、未见组合的训练支持与额外表容量另验。建议仅将这个反例并入多字段输入，不采用时间序列榜、语义解耦或未闭合的 LayerNorm 实现。

本日exact-v1 §3–5、全部主表T1–4及AppA–F/Alg1/T5首次必要完成。channel/phase/joint lookup相加，joint表可吸收前两表，不授独立语义解耦或更大函数族；post-LN主式与pre-LN算法分流。Pearson CoV近零均值可很大，低attention熵非真实关系；log底、归一化统计和phase支持保。12数据集/四H/6seedSD，不是24全优，周周期和多个主表指标反退；单4090/AdamL1，lr/batch/epoch/precision/SLO未披，全部参数/周期搜索训练回归费保。完整首次必要及有限复算见[canonical §106](../_sources/daily-20251113/REPAIR_20261105.md)；同sole对应待核，具体Books普通继续，未预NC/I/H。

日期依据：[R45 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r45-第七批十七题摘与决定域)。

### [Aligning by Misaligning: Boundary-aware Curriculum Learning for Multimodal Alignment](https://arxiv.org/abs/2511.08399v1)

只保留精确 v1 的准入、原日期和评分。按用户要求，本轮不继续必要证据审阅和 Books 判断，不引用其研究结论。见[停止记录 §126](../_sources/daily-20251113/REPAIR_20261105.md#126-用户要求立即停止后的安全-checkpoint未完成不能-dayfinal)。

### [FaithAct: Faithfulness Planning and Acting in MLLMs](https://arxiv.org/abs/2511.08409v1)

只保留精确 v1 的准入、原日期和评分。按用户要求，本轮不继续必要证据审阅和 Books 判断，不引用其研究结论。见[停止记录 §126](../_sources/daily-20251113/REPAIR_20261105.md#126-用户要求立即停止后的安全-checkpoint未完成不能-dayfinal)。

### [ARAC: Adaptive Regularized Multi-Agent Soft Actor-Critic in Graph-Structured Adversarial Games](https://arxiv.org/abs/2511.08412v1)

[v1 标准审阅](https://arxiv.org/html/2511.08412v1)：§4、§5.1–5.4、§6.2–6.4 的抽象游戏对照。共享图编码接 off-policy SAC；熵目标与参考策略到当前策略的 KL 正则分别调权，固定参考是有偏指导，而不是事实最优或永远强制跟随。比较固定权重 BRAC、模仿、参考本身和替代 GNN，图4 为玩具模拟的三次运行，只支持指定基准和图分布下的比较；参考质量是适用条件，没有被独立操纵验证，不能外推保障。实现只做少数 primal 更新再移动 dual，原文明确这种近似不满足经典凸条件；不能据该推导证明神经网络训练收敛或逐状态满足 KL。还需计参考制备、模拟采样、replay 和图模型训练，不记录具体对抗策略，也不推广到现实。标准证据独立通过；Books 判断另计。

**Books：已有覆盖，独立复核通过。** [`TRAIN-PPO` / Ch32「Reference、散度与探索各自控制什么」](../../../../books/part-04-training-system/32-ppo.md#reference散度与探索各自控制什么)。正文分别给探索熵、参考散度与调节权重的责任；固定参考只提供有偏引导，而近似更新不能签发硬约束。抽象游戏的三次运行不增真实环境策略或收敛结论，不移植过程配方。

精确v1完整题摘、具体增量/评分与arXiv联合公告日已same sole R48校准；以下仅准入，不冒必要审阅完成。P窄：协作策略的静态正则抑探索→参考policy divergence随学习自适应衰减，graph多agent SAC消费→policy regularization与探索支集选择。拟2+1+2=5，TRAIN-RLHF通用策略优化；不是因为pursuit指标准入，实际objective/reference更新/平稳条件与全部训练成本必要，不授全局协作最优或真实robot safety。

日期依据：[R48 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r48-第八批十六题摘--具体决定域与日界)。

### [Probabilistic Safety Guarantee for Stochastic Control Systems Using Average Reward MDPs](https://arxiv.org/abs/2511.08419v1)

[v1 标准审阅](https://arxiv.org/html/2511.08419v1)：§2 定义2、§3 式4–9及定理3、§4–5 图3–4。按声明的有限网格和已知转移，把首个不合规状态改为吸收状态；只在此前提下，单条路径的长期安全指示均值才等于是否从未越界的 0/1 指示：首违有限时趋零，未违为一。固定起点再取期望得到从未越界的概率；定理与 LP 限于指定转移的有限 MDP 及平稳确定性策略。原普通可恢复 MDP 可全程先违一次再回安全区，长期占用近一却必违；原式7 把 g(s) 的期望下标写为全支持 μ，而定理需逐起点，不能把印式直接当无歧义配方。倒立摆、双积分器仅数值离散实验，每个状态–动作对用 100 次仿真估计转移，图4 比较 AVR(LP) 与折扣 MDR(VI)，状态数变化不等真实连续动力学或同求解器普遍结论。还要计转移矩阵制备、离散化外误差及 LP 资源，网格模型以外不授无限时安全保证。标准证据独立通过；Books 判断另计。

**Books：已写入并通过独立复核。** [`PLATFORM-EVALUATION-SYSTEM` / Ch66「长轨迹评分必须处理提前终止与删失」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#长轨迹评分必须处理提前终止与删失)，在区分固定预算失败与结果删失的首段后、开始讨论任务成功率平均的段前。实际写入的段落、独立来源标记与章末 Review notes：

> 即使观察到完整轨迹，也要先确定违规后恢复是否能抵销先前违规。原状态上平均的合规占用率会记住“有多少时间在合规区”，但忘掉“是否曾经越界”：一次违规后一直合规，长期占用率仍可以是 1。对永不违规的评价目标，可以在评估模型里让首个违规成为吸收失败，后续合规奖励恒为 0。这样每条无限轨迹的长期平均趋于 0 或 1，在固定起点取期望才得到从未违规的概率。[受限离散控制分析](https://arxiv.org/html/2511.08419v1)使用有限状态和指定转移；评价模型冻结失败不是宣称真实系统不可恢复。有限观察预算、删失及网格外动力学必须另列，不能由平均读数代替现场安全。
>
> `<!-- source-family:SF-2025-ARXIV-2511-08419 -->`
>
> - `SF-2025-ARXIV-2511-08419` — Daily 2025-11-13 补查，v1 定义2、式4–9、图3–4；采用逐轨迹吸收改写、固定起点再取期望，不照录有歧义的式7，不采真实控制系统无限时保证；未复现。 独立证据与写入复核见日报 §6。

精确v1完整题摘、具体增量/评分与arXiv联合公告日已same sole R48校准；以下仅准入，不冒必要审阅完成。P：有限状态上概率safety objective→归约average-reward MDP并用LP求policy→折扣目标与safety probability的等价条件/求解选择。拟2+1+2=5，TRAIN-RLHF通用policy目标或MULTIMODAL-EMBODIED-VLA按实际必要唯一归属；这是学习/优化机制理论而非纯控制应用名词，不能由两个仿真或finite abstraction授连续系统/未知噪声/任意部署保证，须深入所用安全定义、known-noise/状态抽象与归约假设。

日期依据：[R48 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r48-第八批十六题摘--具体决定域与日界)。

### [HardFlow: Hard-Constrained Sampling for Flow-Matching Models via Trajectory Optimization](https://arxiv.org/abs/2511.08425v1)

[v1 标准审阅](https://arxiv.org/html/2511.08425v1)：§IV–VI、问题6、Remark 2、定理1/3及 §VII 表 I/IV。把硬条件加在生成过程的终端样本而非全部人工采样步；终端样本本身若代表一条轨迹，仍可对其中所有轨迹点表达离散约束。滚动子问题用终端估计和一步近似逆求解，最后映射为恒等才保留所写终端约束；前提是约束正确表达且末步找到可行解，数值容差、点间风险和真实动力学另验。定理1 比的是两个假设求到全局最优的离散问题的目标差，不是实际非凸 solver 的全局保证；定理3 要收缩条件。表 IV 的图像编辑样本全部满足该实验的 LPIPS 阈值；表 I 的机械臂场景是试验执行结果，不是采样可行率，且计算时长高于原始无约束方法。还要计模型前向、每步约束求解与独立可行性检查，未采现实安全保证。标准证据独立通过；Books 判断另计。

**Books：已写入并通过独立复核。** [`MULTIMODAL-GENERATIVE-PARADIGMS` / Ch24「终点偏好、人口控制与逐步反馈对应不同目标」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#终点偏好人口控制与逐步反馈对应不同目标)，在终端 reward 与路径控制费的段后、控制一批输出属性比例的段前。实际写入的段落、独立来源标记与章末 Review notes：

> 终点只有偏好分还不能表达必须满足的条件。若验收目标只约束最终生成物，可以让采样中间态暂时离开可行集，对预测的终态求带硬约束的子问题，再把候选终态映回当前采样状态。[一个受限的 flow 分支](https://arxiv.org/html/2511.08425v1)在最后一步使用恒等映射，因此只有末步实际找到并检验了可行解，才可把所写性质交给最终样本。终态对象若是一整条候选运动轨迹，性质仍可在这份对象的多个时间点检查；生成步、轨迹时间和物理执行是三只不同的时钟。数值容差、离散点之间的条件以及真实控制仍需另验，不能把目标差上界当求解成功或执行保证。该方案额外支付模型求值与约束求解；不具备可检查性质或没有可行解时，仍须独立拒收或保守回退。
>
> `<!-- source-family:SF-2025-ARXIV-2511-08425 -->`
>
> - `SF-2025-ARXIV-2511-08425` — Daily 2025-11-13 补查，v1 §V–VI、Remark 2、表 IV；只采终态约束与中间生成步分工、末步需可行，保留非凸求解和物理执行边界；未复现。 独立证据与写入复核见日报 §6。

精确v1完整题摘、具体增量/评分与arXiv联合公告日已same sole R48校准；以下仅准入，不冒必要审阅完成。P：每步投影难/高费→terminal hardconstraint的trajectory optimization与局部MPC/flow surrogate→条件生成可行性与整条采样路径约束分责。拟2+2+2=6，MULTIMODAL-GENERATIVE-PARADIGMS；不是PDE场景本身准入，不授任意hardconstraint精确可行/零开销，必要核约束求解残差、模型误差、全trajectory优化成本与质量。

日期依据：[R48 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r48-第八批十六题摘--具体决定域与日界)。

### [Spatio-Temporal Cluster-Triggered Encoding for Spiking Neural Networks](https://arxiv.org/abs/2511.08469v1)

[v1 标准审阅](https://arxiv.org/html/2511.08469v1)：§3.3–3.8、式11–15、表2。静态图二值化与连通域筛选后用局部密度决定 TTFS；已有事件流则先按时间分箱，再以时空邻域密度门控是否保留事件，不是将两类输入混为同一个编码过程。N-MNIST 28×28、32 个时间桶，表2 的 ST3D 比 TTFS 少脉冲、准确率略升，但训练轮数也不同，2D 数值还标为部分实验估计；未做等预算逐切片归因。以中心时间窗实现就需要未来桶或等待，且孤立、稀有真事件也可能被丢；要计事件缓冲、体素化和 3D 卷积，少脉冲不等端到端芯片实测节能。标准证据独立通过；Books 判断另计。

**Books：仅报告，独立复核通过。** [`MULTIMODAL-REPRESENTATION` / Ch23「时间、空间与 provenance 必须进入状态」](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#时间空间与-provenance-必须进入状态)。现有正文已分开人工事件序列与真实时间、要求保存编码和消费者时步。密度过滤在 N-MNIST 的局部读数混入训练轮数和人工分箱；中心窗的等待与预处理付费保留在日报，不把少脉冲当生产节能方案。

精确v1完整题摘、具体增量/评分与arXiv联合公告日已same sole R48校准；以下仅准入，不冒必要审阅完成。P：静态image转spike抹空间联系→connected-component/local-density时空编码→事件表示/有限时间窗及SNN消费接口选择。拟2+1+2=5，MULTIMODAL-REPRESENTATION；不把合成编码当物理event camera，连通性proxy/稀疏率/准确率和能耗全费必要。

日期依据：[R48 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r48-第八批十六题摘--具体决定域与日界)。

### [Compression then Matching: An Efficient Pre-training Paradigm for Multimodal Embedding](https://arxiv.org/abs/2511.08480v1)

[v1 标准审阅](https://arxiv.org/html/2511.08480v1)：§3.2.1–3.3、§4.1–4.3、表2–3、§6.1–6.2。先训练共享压缩 token：压缩位置读取原输入，问答位置不可直接读取原输入，用同图多问的生成损失约束瓶颈；再用压缩后表示做跨模态对比匹配。Qwen2.5-VL、32 压缩 token、LoRA rank 16、8 张 A800；MMEB 共 36 数据集，用 Precision@1。表2 的 3B 总分与同尺寸 MoCa 持平，任务分项不同。表3 固定 500K 对比样本时多轮 NTP 均值比拆单轮高 0.6，但分类变差；超过 32 token 的消融也没有单调提升。生成问答预处理、两阶段训练、视觉编码和匹配开销都在，跨方法预训练 token 预算非同配置 wall-time 对照。只支持可测的有损瓶颈及监督覆盖取舍，不支持无损语义或总成本下降。标准证据独立通过；Books 判断或书稿验收另计。

**Books：已写入并通过独立复核。** [`MULTIMODAL-REPRESENTATION` / Ch23「选择原 Token、合并内容与学习查询」](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#选择原-token合并内容与学习查询)，在以 memory token 保存逐层 KV 的段后、以视觉谱结构选择原 token 的段前。实际写入的段落、独立来源标记与章末 Review notes：

> 学到的压缩槽还可以先服务于问答监督，再换给检索匹配消费，而不是用同一损失同时要求覆盖图像细节和分辨候选。在[一条有限的两阶段训练分支](https://arxiv.org/html/2511.08480v1)中，训练期让压缩槽读图，问答段不得直接访问原图载荷，只能经压缩槽取得视觉信息；同一图的多种问题由此给共享瓶颈施加不同监督。后续不再生成问答，用压缩槽的末层表示做对比匹配。这与把逐层 KV 交给同一语言解码器不同，需分别核监督覆盖和实际匹配质量。所测多问配置平均分略高却有分类退步，增加槽数也非单调改善；问答制备、两阶段训练以及实际匹配都要计费。
>
> `<!-- source-family:SF-2025-ARXIV-2511-08480 -->`
>
> - `SF-2025-ARXIV-2511-08480` — Daily 2025-11-13 补查，v1 §3.2–3.3、表2–3、§6；仅采用训练读取限制和目标交接，不照录掩码数值实现，不采无损或整体降本；未复现。 独立证据与写入复核见日报 §6。

精确v1完整题摘、具体增量/评分与arXiv联合公告日已same sole R48校准；以下仅准入，不冒必要审阅完成。P：压缩目标与跨模态matching目标冲突→compression warmup后区分representation与contrastive matching→压缩阶段/对齐阶段的目标与预算选择。拟2+1+2=5，MULTIMODAL-REPRESENTATION；compression不等语义无损或理解保证，须核信息权限、loss/冻结策略、相同token与全训练/推理费用。

日期依据：[R48 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r48-第八批十六题摘--具体决定域与日界)。

### [Can Large Language Models Simulate Symbolic Execution Output Like KLEE?](https://arxiv.org/abs/2511.08530v1)

[v1 标准审阅](https://arxiv.org/html/2511.08530v1)：§II–III、表 I，仅核良性程序测试评价。100 个独立的小型教学 C 程序，用 KLEE 的已探索输出作参考，再问微调 GPT-4o 能否匹配制品计数、最复杂已见路径。20 个测试程序中计数一致与路径一致各 4/20，却不是同 4 个；路径条件数量只是给定工具设置下的代理，计数吻合不证明路径可达、制品可执行或覆盖穷尽。样本与程序规模窄，未独立验真实程序正确性；数据制作仍跑了参考工具，还要计推理、解析与回放。不复现漏洞，不把输出类似或少数路径命中当作可替代符号执行或可安全剪枝的证据。标准证据独立通过；Books 判断另计。

**Books：已有覆盖，独立复核通过。** [`PLATFORM-EVALUATION-SYSTEM` / Ch66「Witness、全解集合和覆盖率要保留各自分母」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#witness全解集合和覆盖率要保留各自分母)。正文把执行 witness、是否可达、搜索全集与覆盖分开；小型良性测试中，文件数和被选路径的匹配并不相同，更不足以替代可信测试与验证。只保留本地计数反例，不添加程序检测技巧。

精确v1完整题摘、具体增量/评分与arXiv联合公告日已same sole R48校准；以下仅准入，不冒必要审阅完成。P负面结果：高coverage路径不等有测试oracle→LLM预测/模拟KLEE输出与最约束路径heuristic；不等已接入原symbolic executor执行，100C程序仅部分成功→路径探索/测试生成与oracle正确性必须独立验收。拟2+1+2=5，AGENT-TOOL-CALLING；20%不能因低成绩排除，也不能授20%真实bug检测或LLM输出作ground truth，必要核旧KLEE、目标复杂度、真实oracle/全部路径搜索费。

R48窄限定：原题摘是预测/模拟KLEE输出，不证明已与KLEE结合产生真实test oracle或加速原symbolic executor；低20%不是排除理由。

日期依据：[R48 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r48-第八批十六题摘--具体决定域与日界)。

### [A Matter of Interest: Understanding Interestingness of Math Problems in Humans and Language Models](https://arxiv.org/abs/2511.08548v1)

[v1 标准审阅](https://arxiv.org/html/2511.08548v1)：§3–4、图2–3、表1及附录 A1。Prolific 简题与 IMO 题分别取人群；分开比较逐题均分相关、评分分布 Wasserstein、理由和推理用量。12 模型分温度重复取样，部分不支持调温，IMO 推理模型仅取 5 条，而多数 IMO 题只有 1–2 份人评，因此主要转用前置问卷的通用理由重要性评分，不把逐题理由合并。Prolific 的均分相关不错但表1 中多模型分布距比人类 split-half 大；Mistral 7B 区间与人类基线部分重叠，不能概括所有模型明确偏离。简单题的推理 token 数现象在 IMO 不保持，token 不等毫秒或因果努力；抽样、人评题级覆盖、理由标注和温度预算要计，不把均分拟合当人群代言或客观数学价值。标准证据独立通过；Books 判断另计。

**Books：已有覆盖，独立复核通过。** [`PLATFORM-EVALUATION-SYSTEM` / Ch66「能描述分布，不等于逐次调用会从该分布采样」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#能描述分布不等于逐次调用会从该分布采样)。已有分开模型给出的总体信号、真实人口、经验分布与调用依赖的验收要求。此处相关性与 Wasserstein 距离的差异是主观题上的实例，IMO 前置问卷也不是同一题级人口，不扩大为人类偏好定理。

精确v1完整题摘、具体增量/评分与arXiv联合公告日已same sole R48校准；以下仅准入，不冒必要审阅完成。P受限反证：均值上“像人”的math interestingness评分仍不匹配人群分布/理由→crowdsourcing与IMO两人群、interestingness/difficulty及rationale分开→评价LLM-as-judge是否只验平均分的选择。拟2+1+2=5，PLATFORM-EVALUATION-SYSTEM；本次命题是foundation-model judge的人口与量尺，不采数学发现/教育科学应用路线，若实际只有领域喜好而无独立主线反证则校准后EX。须核population/题目重用/标尺匹配与相关性CI，不由weak correlation授全部人类偏好可预测或内部思维因果。未来workshop标签不是已知更早正文证明，不无限first排查。

只处理foundation-model judge的均值/人口分布及rationale反证，不开展数学发现/教育应用。

日期依据：[R48 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r48-第八批十六题摘--具体决定域与日界)。

### [FMMI: Flow Matching Mutual Information Estimation](https://arxiv.org/abs/2511.08552v1)

[v1 标准审阅](https://arxiv.org/pdf/2511.08552v1)：§4–7、算法1–2、图1。直接在联合与边缘乘积分布间、或边缘与条件分布间训练速度场，熵差取散度期望，后者流只走一侧维度；训练/估计用配对或打乱的样本及 Monte Carlo，不把 transport 代价或相似度叫 MI 真值。图1 只评 cFMMI，在四组可知 MI 的人工连续分布和给定维度范围对比 InfoBridge、MINDE-C、MINE 与 InfoNCE；Smoothed Uniform 的高维结果仍低估真值；是两层宽512模型、10^5 train/10^4 test 的初证，不能据此推断真实模型表示内在维度或跨层必有可估 MI。理论误差依赖路径密度平滑、score 正则性及学习误差，奇异/离散量不直接套该熵公式；还要计训练速度场 MLP、散度/迹估计和样本成本，未给实测用时对照，不采随维度无代价或所有分布一致。标准证据独立通过；Books 判断另计。

**Books：仅报告，独立复核通过。** [`WORLDVIEW-REPRESENTATION` / Ch5「匹配任务结构，而不是只追求漂亮几何」](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#匹配任务结构而不是只追求漂亮几何)。章内已有在声明可采样通道中估信息量而不是从维数/几何读出意义的分工。散度期望是特定连续密度路径的估计器替代；有限人工对照仍低估部分高维实例，不证明可在真实离散表示中恢复同一信息量。

精确v1完整题摘、具体增量/评分与arXiv联合公告日已same sole R48校准；以下仅准入，不冒必要审阅完成。P：MI估计的joint与marginal高维密度难取→normalizing-flow/flowmatching估计并比较分布→表示学习的信息量proxy与密度/支集条件选择。拟2+1+2=5，WORLDVIEW-REPRESENTATION；估计值不是真MI/独立性证明，需核绝对连续性、采样/误差与训练费，不借理论名字授所有foundationmodel评价。

日期依据：[R48 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r48-第八批十六题摘--具体决定域与日界)。

### [Hyperdimensional Decoding of Spiking Neural Networks](https://arxiv.org/abs/2511.08558v1)

[v1 标准审阅](https://arxiv.org/html/2511.08558v1)：§4–4.7、§5.3–5.7、表4–5。为每个输出神经元分配二进制向量的一位，有事件就置位，随观测用 Hamming 距离与类向量匹配，不等于等整个窗口再乘投影矩阵。对照有 rate/latency 各两种网络深度；DvsGesture 的 HDC 观测判决时间 162 ms，快于 Rate-1 208 ms，却慢于 Rate-2 133 ms，后者准确率也更高；HDC 是回看剩余样本后确定的预测稳定时点，Rate 用 softmax ≥0.99，Latency 用首脉冲，既不是固定同一模型只换读出，也不是同一在线停机指标。移除一个类的实验中，从阈值 0.25 下识别该未知类 62.5% 调到 0.1 下全识别，会损整体准确率；不能当未知类别无条件召回。能量来自 spike/操作估算，分类决策时窗不是实机端到端服务延迟；更宽的输出层和匹配开销及阈值校准都要计。标准证据独立通过；Books 判断另计。

**Books：已有覆盖，独立复核通过。** [`PLATFORM-EVALUATION-SYSTEM` / Ch66「OOD Sensor 要把 Representation 与 Detector 分账」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#ood-sensor-要把-representation-与-detector-分账)承载主要判断：分类与拒识分开验。[同章长轨迹段](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#长轨迹评分必须处理提前终止与删失)只承载完整轨迹的事后诊断与可在线复现的前缀判断之别。论文在单一留出类别上的阈值取舍和估算能耗仅作日报案例，不外推服务或开放世界拒识能力。

精确v1完整题摘、具体增量/评分与arXiv联合公告日已same sole R48校准；以下仅准入，不冒必要审阅完成。P：spike分类器难拒unknown→hyperdimensional decoder及unknown threshold消费SNN表示→表示/类别距离与open-set验收分责。拟2+1+2=5，WORLDVIEW-REPRESENTATION；unknown不是已枚举负类外全部未来、模拟operationenergy非整机实测，阈值选择/基准人口/训练及编码成本必要。

日期依据：[R48 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r48-第八批十六题摘--具体决定域与日界)。

### [SeFA-Policy: Fast and Accurate Visuomotor Policy Learning with Selective Flow Alignment](https://arxiv.org/abs/2511.08583v1)

[v1 标准审阅](https://arxiv.org/html/2511.08583v1)：§III–IV、算法1–2、表 II–V、§V。对普通 reflow 从同观测生成的训练耦合，查找近观测示范，只在生成与示范 action 足够近时替换 target，远处保留生成 target；这是训练监督分支，不是推理时每步检索示范或控制器安全过滤。仿真低步数对照中一阶 SeFA 比一阶 reflow 的三任务平均更好，但 Plate Slide 已同为满分；较近观测、动作距离与足够示范覆盖都是条件。RTX 6000 Ada 上 Meta-World assembly 动作预测，预热 200 次，800 个 rollout 按时长剔掉上下四分位、对中间一半测量取均值，一步 SeFA 16.72 ms、一步 DDIM 16.16 ms，大时延差出现在与 100 步基线比较中，不能归因给步数一项，非普遍节费或尾延迟。真实七种操作支持受限验证，仍计多步教师采样、找示范、训练和控制周期，不授碰撞或泛化保证。标准证据独立通过；Books 判断另计。

**Books：仅报告，独立复核通过。** [`MULTIMODAL-EMBODIED-VLA` / Ch26「提前退出须区分视觉前缀、动作专家和去噪步数」](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#提前退出须区分视觉前缀动作专家和去噪步数)。章内已按动作输出的预测预算与实际闭环 deadline 分账。示范邻域的目标替换是具体 reflow 训练配方，同一步 DDIM 已有类似计时；局部成功率不让训练 target 筛选变成部署时的可执行性担保。

精确v1完整题摘、具体增量/评分与arXiv联合公告日已same sole R48校准；以下仅准入，不冒必要审阅完成。P：少step flow action策略有observation drift→reflow与选择性expert-demo alignment→加速采样/观测-动作condition的保持选择。拟2+2+2=6，MULTIMODAL-EMBODIED-VLA；one-step不等端到端一轮/免费，98%有限任务不授实机安全，须核expert信息/选择标签、action chunk/feedback与全部训练/控制费。

日期依据：[R48 联合公告日核验](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r48-第八批十六题摘--具体决定域与日界)。

### [A Decentralized Retrieval Augmented Generation System with Source Reliabilities Secured on Blockchain](https://arxiv.org/abs/2511.07577v1)

writer首次必要已备于canonical §61，实际读§3–6/式1–4/Alg1–2/三主表；U来源采样-v-R重排、self-answer Shapley非truth/有标签RORA、负值/归一与签名载荷/nonce提案身份保。六来源随机token污染/overlap-v-disjoint、500warmup、α/N反退与完整检索/模型/反馈/记录费用分账；gas非全链净效。R81必要/全文PRE通过，原稿已授权SAVE/完整局部自读并R86 actualPOST通过，不重存。

当前Books：整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)来源使用U采样/正确反馈R重排分离；原稿SAVE/fullselfread与same sole R86 actualPOST通过。

### [Robust Experimental Design via Generalised Bayesian Inference](https://arxiv.org/abs/2511.07671v1)

writer首次必要及实际2×2诊断在canonical §62：Def8 raw pseudo EIG随loss加ln2由.3680642072变.1840321036，posterior不变；AppB2 SNIS极限仍.3680642072，raw目标与估计器不自动同一。仅该中心身份/最优性解释隔离待sole独核，不私修normalizer或把所有Gibbs无效。IMQ小样本错误先验、ω/c启发式、VI/设计共同变化与部分random/BEIG反优、全部N×M/搜索/VI费用和ND保。普通限定Books仍待实际比较，不先整族H。

后到实际层：R88/R89必要与精确2×2反例、writer §72及R97具体Books处置通过；不把式6重要性恒等式或全部Gibbs推断/实验说成已反证。

当前Books：暂缓：仅Def8 raw Gibbs EIG与式7/11 SNIS一般一致估计及依赖design保证；same sole R97具体Books隔离通过，不写书，重开需目标归一/常数与匹配证明。

完整必要/原件与采用边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立实际层见[同sole记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披字段不补，未执行不冒复现。

### [RoboTAG: End-to-end Robot Configuration Estimation via Topological Alignment Graph](https://arxiv.org/abs/2511.07717v1)

[v1 标准审阅](https://arxiv.org/html/2511.07717v1)：§3.1–3.4、式12–17、算法2、§4及表1。用几何投影和已知正运动学把预测的相机、2D/3D 关键点与关节角串成互校路径，未标注真实图可加路径一致性监督，但首段仍用带标签合成集和预训练骨干。DREAM 三种机械臂、人工模拟与真实 Panda 数据；表1 九切片平均 ADD AUC 76.9 较 75.7 略高，并非九项皆胜，部分对照用真值角度不可直接同协议相减。第二阶段用无注释真实图不是从未见目标域，图闭合也可与共同错误姿态并存，依赖运动学和相机投影正确。两阶段 8×L40S 约三天，原文单次前向 35 ms 未给该计时的硬件或批量，据此不推端到端延迟、跨机器人免适配或物理安全。标准证据独立通过；Books 判断另计。

**Books：已有覆盖，独立复核通过。** [`MULTIMODAL-EMBODIED-VLA` / Ch26「几何先验如何进入表示、监督与动作读口」](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#几何先验如何进入表示监督与动作读口)。已有相机到本体的坐标合同、几何作为辅助监督而非真实执行授权。两路投影和运动学闭环提供附加无标签约束，但同错仍可闭合，有限相机及本体的结果不足以更改这份证据分工。

精确v1完整题摘/具体贡献、评分与arXiv联合公告日已same sole R59校准；以下仅准入不冒必要完成。P：单2D backbone/昂贵标签→2D/3D相机与robot状态图闭环一致性监督→几何先验与无标注图像的表示学习接口选择。拟2+1+2=5，MULTIMODAL-REPRESENTATION；闭环一致不等唯一真实pose/无sim2real gap，需核监督来源、可辨识/遮挡与完整训练/推断费用，不借机器人名授VLA安全。

准入及已读决定域不代完整必要与Books验收。十一原DOI逐项arxiv.content/findable、唯一Submitted-v1 Nov10 19:40:30–Nov11 18:44:51Z，registered Nov12 02:49:03–03:12:09Z，与2025规则下界Nov12 01Z组合，lower≤upper且全界BJTNov12；不把Submitted/registered称实际public/globalfirst。具体机制/对照/反侧、所有费用与owner仍普通待办。[本日canonical §50](../_sources/daily-20251113/REPAIR_20261105.md)与[同sole R59](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)保完整层。

### [A Dual-Memory Ferroelectric Transistor Emulating Synaptic Metaplasticity for High-Speed Reservoir Computing](https://arxiv.org/abs/2511.07830v1)

writer首次必要canonical §59：已制造微米gate FeFET-v-30nm仿真分开，非易失极化选择快volatile channel dynamics，500pulse/16state加bias、ridge只训readout。单合成任务不授LLM/通用echo-state；Hossain质量与energy更好，本文约5.51倍energy，state减少非能效。外围/编程/归一与训练全费。Ch22实际已有owner，R87已核具体受限gap，后到P18原稿实际SAVE而非新结构；POST仍待。

后到实际层：R87必要/既有owner内具体gap与R95原完整PRE有效，writer §80真实SAVE/fullselfread；持久配置/快状态/输入节拍/readout与所有反侧保，非新结构候选。


完整必要/原件与采用边界见[本日canonical](../_sources/daily-20251113/REPAIR_20261105.md)，独立实际层见[同sole记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)；未披字段不补，未执行不冒复现。

后到实际层（R102–104/本次恢复）：R102实际磁盘核P18原两段/独立marker/本人完整注与完整固定basis/监督预校准两肩绑定均保，actualPOST通过；不再以结构缺owner处置。

当前Books：整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)固定basis优化后/监督预校准前；P18原稿实际SAVE/fullselfread，同sole R102实际磁盘POST通过。

### [LandSegmenter: Towards a Flexible Foundation Model for Land Use and Land Cover Mapping](https://arxiv.org/abs/2511.08156v1)

**Books：仅报告，独立复核通过。** [Ch66「排序、概率校准与放行阈值承担不同责任」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) 已把基于局部分数筛选、核其正确率及跨域放行分开。本文的贡献是一个贴合分割任务的低熵误分反例；像素级域偏移与整请求的校准人口不同，不能带着特定概率图与混合权重写成通用拒答规则。保留反例及两个分支的类别质量差异，不在 Ch23 重复遥感模型组件清单。

[v1 标准审阅](https://arxiv.org/html/2511.08156v1)：§4.1、§5、式7、表2–3、§6.1.1。必要反例是图5在 Potsdam 把未见的 car 错分为 impervious 且像素熵低，不能靠低熵证明类别覆盖。作者改用每类概率图的最大值作门控，低置信的主模型且高置信的另一预测走 1:3，其余 2:2；融合要执行两个消费者及特征增强。表2 六个 RGB/多光谱数据集跨分辨率对照；表3 的 car IoU 从 LandSegmenter 1.23 到融合 39.49，却低于未融合的 PC(w LandSeg) 分支（复用主模型 encoder 特征） 的 48.28，说明保留域内预测与挽回未见类不是同一目标。「zero-shot」指未见数据集、允许部分已见类；最大值不是校准概率，不能把这一个反例独立归因于某种适配或宣称通用 OOD 检测。标准证据独立通过；Books 判断或书稿验收另计。

精确v1完整题摘/具体贡献、评分与arXiv联合公告日已same sole R59校准；以下仅准入不冒必要完成。**P窄待校准**，实际§4–5/式1–7：SAM2/Hiera、DOFA、已有attention adapter/GeoRSCLIP/ProxyCLIP及交替decoder均属成熟组合，不能单靠此收；但§5给出unseen class被错分且pixel entropy仍低的直接反侧，改按class-wise max confidence门控两个consumer预测1:3或2:2，构成“低entropy不等覆盖未知class”的有限证据/验收选择。拟1+2+2=5，PLATFORM-EVALUATION-SYSTEM或MULTIMODAL-REPRESENTATION必要后唯一；须核该反侧是否独立于任务适配/确有可迁移条件，若仅定性例而未有主线增量按具体理由EX，不借foundation词或弱标签数据规模准入。最大class概率也不自证校准/OOD、归一/阈值与双model全费必要，不采地图科学效用。

准入及已读决定域不代完整必要与Books验收。十一原DOI逐项arxiv.content/findable、唯一Submitted-v1 Nov10 19:40:30–Nov11 18:44:51Z，registered Nov12 02:49:03–03:12:09Z，与2025规则下界Nov12 01Z组合，lower≤upper且全界BJTNov12；不把Submitted/registered称实际public/globalfirst。具体机制/对照/反侧、所有费用与owner仍普通待办。[本日canonical §50](../_sources/daily-20251113/REPAIR_20261105.md)与[同sole R59](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)保完整层。

### [RAPTR: Radar-based 3D Pose Estimation using Transformer](https://arxiv.org/abs/2511.08387v1)

[v1 标准审阅](https://arxiv.org/html/2511.08387v1)：§4.1–4.3、§5–6、表1–4。两阶段先预测初始 3D 关节姿态，再逐点修正；标注 BBox 用于构造对应的监督模板；在 3D 提议参考点及 offset，投到距/方位、距/仰角两种雷达视图的 2D 特征读取而非重建稠密 3D。训练混用粗 3D、2D 关键点与三维质心对齐（G3D，并非物理重力约束）；HIBER 用 3D MPJPE，MMVR P1S1 只有部分标签，以 BBox 指标和定性图为主，不能拿后者证明关节真值。表4 同结构的 2D 抬升在 HIBER WALK/MULTI 较差，但监督与坐标恢复路径也改变；背向、遮挡和多人干扰仍可能给出相反深度的关节。计多视角雷达预处理、两阶段解码和监督制备，不由稀疏采样推出端侧延迟或隐私保证。标准证据独立通过；Books 判断另计。

**Books：仅报告，独立复核通过。** [`MULTIMODAL-REPRESENTATION` / Ch23「估计几何、运动与真实观测」](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#估计几何运动与真实观测)。现有章节把读二维信号、提出 3D 对象和取得独立深度支持分开。雷达的投影取样与粗到细关节解码是局部模态适配，BBox 的代理质量不能替姿态真值或恢复深度方向，未改变表示主线。

精确v1完整题摘/具体贡献、评分与arXiv联合公告日已same sole R59校准；以下仅准入不冒必要完成。P：细3Dkeypoint监督昂贵→pseudo3D deformable attention、两阶段decoder与BBox template/2D及gravity损失→弱标签条件下3D表示与几何先验的选择。拟2+1+2=5，MULTIMODAL-REPRESENTATION；弱标签仍有3DBBox/2D，模板与重力不授唯一3D真值/全遮挡，34.3/76.9%是两具体数据集，不授全部姿态或机器人安全。NeurIPS2025 accepted不等更早正文；有具体早core才定点恢复。

准入及已读决定域不代完整必要与Books验收。十一原DOI逐项arxiv.content/findable、唯一Submitted-v1 Nov10 19:40:30–Nov11 18:44:51Z，registered Nov12 02:49:03–03:12:09Z，与2025规则下界Nov12 01Z组合，lower≤upper且全界BJTNov12；不把Submitted/registered称实际public/globalfirst。具体机制/对照/反侧、所有费用与owner仍普通待办。[本日canonical §50](../_sources/daily-20251113/REPAIR_20261105.md)与[同sole R59](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md)保完整层。


### [Towards Affordable, Adaptive and Automatic GNN Training on CPU-GPU Heterogeneous Platforms](https://arxiv.org/abs/2511.07421v1)

**准入与日期。** [主分类公告快照](https://web.archive.org/web/20251113093011/https://arxiv.org/list/cs.DC/recent#2511.07421)的 11 月 12 日栏含同标题、作者和 v1。精确 v1 的题摘与贡献筛选复用 R58。 [IEEE 正式条目](https://ieeexplore.ieee.org/abstract/document/11310985) 的正式收录晚于本窗；会期不代表正文先于 arXiv 公开。

**v1 证据审阅（独立复核通过）。** [精确 v1 原文](https://arxiv.org/html/2511.07421v1) §III-A–C、表 II–III、图 7–8。缓存偏置改变训练时选中的邻居，不只是把同一数据搬快；顺序/两种并行模板又改变采样、组批执行及峰值显存。固定 40 MB cache、顺序模式下，作者在 Reddit 和 Products 的局部消融看到吞吐上升、测试准确率同时下降。表 II 同一台机器的吞吐优先与显存优先配置并不互相支配，例如 7×2080Ti 的 Reddit 高吞吐档为 0.317 epoch/s、48.910 GB，低显存档为 0.077 epoch/s、17.978 GB；这是两个配置点，不是速度与显存同时改善。Quiver/PyG、4 种平台、10 次运行均值；跨 CPU/GPU 数量对照不能归因给单一采样器。PPO 代理搜索还支付 profiling 和搜索费，代理分数及有限前沿不能签发硬资源、收敛或 LLM 训练收益。

**Books：已有覆盖。** [Ch36「Sampling quality feedback 与通信 freshness」](../../../../books/part-04-training-system/36-distributed-training.md#sampling-quality-feedback-与通信-freshness)。已有正文把采样所改变的曝光分布、流水重叠与实测训练质量分开；四种机器的搜索前沿只保留在日报。

### [Synera: Synergistic LLM Serving across Device and Cloud at Scale](https://arxiv.org/abs/2511.07423v1)

**准入与日期。** [主分类公告快照](https://web.archive.org/web/20251113093011/https://arxiv.org/list/cs.DC/recent#2511.07423)的 11 月 12 日栏含同标题、作者和 v1。精确 v1 的题摘与贡献筛选复用 R58。

**v1 证据审阅（独立复核通过）。** [精确 v1 原文](https://arxiv.org/html/2511.07423v1) §4.2–4.5、§6.1、§6.5–6.7、图 11、表 3–5。设备按置信和重要度选择 token 块送云，部分块保留本地结果；等待云返回时预测可能的拒绝位置并先算候选分支，位置不符则从云修正前缀重启。云端分开调度完整 prefill 与含未缓存前缀的验证。既不是对全部输出作 target 校正，也不能从上传分布截断推出全局 exact。端侧为 Jetson AGX Orin 32 GB 与 Pixel 7，云侧为 8×A6000 48 GB；表 4 用三对大小模型、七个 QA/摘要/分类数据集用 ROUGE-1 或准确率；表 4 的质量对照未列纯云行，不支持超越纯云质量。时延口径为平均 TBT、不验 TTFT，云费用为占用率代理×TBT×云生成比例，非账单；网络 RTT/带宽、错猜重算和设备能耗必须另算。§6.5 的 XSum 图 11 比的是并行推理（PI）开关；两个模型对的拒绝位置预测命中率分别为 38% 和 31%，该对照不检验云队列驱动的 offload。§6.7 表 5 在 Jetson 上为全方案 1.83、关闭 PI 1.65、关闭 early exit 1.90、纯端 1.86 J/token；时延收益不等于设备能耗下降。

**Books：仅报告。** [Ch56「低带宽拓扑要联合预算 Hops、Bytes 与 Steps」](../../../../books/part-05-inference-system/56-inference-scheduling.md#低带宽拓扑要联合预算-hopsbytes-与-steps)。端云联合执行是限定模型与网络的实现，成本仅为代理，未证明 TTFT 或云排队反向驱动路由的可迁移策略。

### [Enhancing reliability in AI inference services: An empirical study on real production incidents](https://arxiv.org/abs/2511.07424v1)

**准入与日期。** [主分类公告快照](https://web.archive.org/web/20251113093011/https://arxiv.org/list/cs.DC/recent#2511.07424)的 11 月 12 日栏含同标题、作者和 v1。精确 v1 的题摘与贡献筛选复用 R58。

**v1 证据审阅（独立复核通过）。** [精确 v1 原文](https://arxiv.org/html/2511.07424v1) §3.1–3.4、§5.2 图 7、表 3–7、§6 Case B、§8。单一匿名平台 2025 年 4–6 月共 156 个 SEV2/2.5 高严重度事故，单事故按最早或更具体原因归类；抽 31 件复标的 κ=0.89 是一致性，不是根因真值。94/156 归入引擎类，约 40% 超时是引擎子集；115/156 自动发现指早于客户上报，不能代替检测覆盖率。§6 Case B 中前端已报 408、后端后来仍返回 200；不能将用户侧状态等同于后端最终结果。§5.2 的 408 比例从 2.72% 降至 0.47% 来自事故采样窗外的 2–3 月、单一选定客户；§8 报告过重叠干预检查，仍不构成因果对照。热修复、保留容量、重路由及人工调查都有成本；保留单平台证据，不把事故构成比当请求故障率或业界基线。

**Books：仅报告。** [Ch67「从 Error Counter 到 Layer × Detectability Failure Coordinate」](../../../../books/part-06-ai-infrastructure/67-monitoring.md#从-error-counter-到-layer--detectability-failure-coordinate)。按故障层分解和分别核缓解已有正文；单一平台高严重度事故的分布与回顾性对照留日报，不成为故障基率或因果结论。

### [An Evaluation of LLMs Inference on Popular Single-board Computers](https://arxiv.org/abs/2511.07425v1)

**准入与日期。** [主分类公告快照](https://web.archive.org/web/20251113093011/https://arxiv.org/list/cs.DC/recent#2511.07425)的 11 月 12 日栏含同标题、作者和 v1。精确 v1 的题摘与贡献筛选复用 R58。

**v1 证据审阅（独立复核通过）。** [精确 v1 原文](https://arxiv.org/html/2511.07425v1) §3–4、图 2、表 2–3。三种板卡、Q4_K_M、三条提示；主 Ollama 试验按模型/设备每提示四次取均值，runtime 核数对照仅 Orange Pi 5 Pro、Prompt 1、四个模型、4/6/8 核。图 2 中 TinyLlama 从 4 核到 8 核时，Llamafile 生成 TPS 下降、Ollama 上升；不是每档单调（Ollama 的 Llama 3.2 3B 从 4 到 6 核略降）。核型、线程策略与 runtime 配置均未独立隔离。表 3 给的是 4/8 核的 9 W / 14 W 峰值，不是整任务焦耳或等质量对照，脚本未复现；不采用全模型通用的倍数、CPU 优先建议或能耗结论。

**Books：仅报告。** [Ch44「端侧 Decode 的测量边界」](../../../../books/part-05-inference-system/44-decode.md#端侧-decode-的测量边界)。保留同板特定配置的方向反例，未单独识别核型、线程与 runtime 的因果作用，不用峰值 W 推断整任务能耗。

### [Network and Systems Performance Characterization of MCP-Enabled LLM Agents](https://arxiv.org/abs/2511.07426v1)

**准入与日期。** [主分类公告快照](https://web.archive.org/web/20251113093011/https://arxiv.org/list/cs.DC/recent#2511.07426)的 11 月 12 日栏含同标题、作者和 v1。精确 v1 的题摘与贡献筛选复用 R58。

**v1 证据审阅（独立复核通过）。** [精确 v1 原文](https://arxiv.org/html/2511.07426v1) §3–5、表 3–4、图 4–7、§8。Cline v3.14.0 插桩记录实际模型调用、prompt/completion tokens、任务完成、时长和 token 费用；OpenRouter 90 天是模型级日汇总，与三种服务器、820 个已完成任务的受控试验并非同人口对照。工具定义、历史和观察的重复序列化，以及失败回合累积开销，是 Host 组合问题，不等于协议线上字节或任何 Host 必然多花。简单任务比复杂任务更稳定；本研究观测的是所测串行实现，批量并行和中止是建议、非同权限配对实测。未把仅完成样本的费用当所有尝试或把当时的服务价格当现在费率。

**Books：已有覆盖。** [Ch83「协议比较必须拆开五类契约」](../../../../books/part-07-agent/83-mcp.md#协议比较必须拆开五类契约)。正文已要求按 Host 实际执行路径计成功和失败费用；Cline 串行试验未测同任务配对并行，不作协议固有成本结论。

### [DynaKV: Enabling Accurate and Efficient Long-Sequence LLM Decoding on Smartphones](https://arxiv.org/abs/2511.07427v1)

**准入与日期。** [主分类公告快照](https://web.archive.org/web/20251113093011/https://arxiv.org/list/cs.DC/recent#2511.07427)的 11 月 12 日栏含同标题、作者和 v1。精确 v1 的题摘与贡献筛选复用 R58。

**v1 证据审阅（独立复核通过）。** [精确 v1 原文](https://arxiv.org/html/2511.07427v1) §4–7、图 6/8/10–14、§8.1–8.4。方差升高触发拆分；已为当前查询取入 DRAM 的簇复用这次读取来拆分，尚未取回的簇把待插入项放入有界缓冲，缓冲到上限仍需主动取簇。单片闪存把常共读簇的数据排近，相邻簇从同一池两端增长，以预留空隙换更少重排；发生拆分时仍可能搬迁一个子簇。不能把减少维护专用读当无迁移，更不能把读集合近似当 full attention。作者 llama.cpp CPU 端，四款 UFS/DRAM 手机、主要 FP8 的五款 GQA 模型、MMLU/ARC 等、平均十次；PQCache、ClusterKV、无聚类是不同近似/检索路径，无聚类也未声明等同 FullKV。图 11 与图 13 分别测维护传输、布局重排，不是端到端同倍收益；§8.2 相对 PQCache 的时延倍率仅对应图 10 的测试。空间预留、读写/分裂、索引、回填同步和独立质量均计费，未验证寿命、服务 SLO 或净加速的跨设备普适性。

**Books：整合。** [Ch45「从不可逆 Eviction 到可恢复的分层 Recall」](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从不可逆-eviction-到可恢复的分层-recall)。补单设备的共读布局、预留空间和有界延迟拆分，分别核维护 I/O 和实际效果。

**Ch45 实际书稿（预审和写后复核通过）。** 在现有预测容量与分层一段之后、多个 SSD 分散热点一段之前，补单设备共读时对空间、随机 I/O 和维护搬运的选择。实际写入：

> 单个慢速存储设备上，共读块就近放置可以少发随机读；但聚类随 Decode 漂移，若每次追加或拆分都重新整理连续区，就会把省下来的读转成维护开销。[受限的端侧 KV 路径](https://arxiv.org/html/2511.07427v1#S5)让一对常共读的簇从同一预留池两端向中间增长，用额外空间换取追加时少重排；拆分尽量等到本来就会读取该簇时再做，但缓冲满了仍须主动读取，按该布局，拆分后一个子簇沿用原端，另一个迁往新池。布局能减少特定设备上的请求次数，不控制哪些 token 被近似选中。应分别核预留空间、维护搬运、完成时点、检索质量与真实墙钟，不能从重排字节下降推出总 I/O 同比下降、更长寿命或服务 SLO。设备能并行读多个分片时，共读块也未必还应放在一起。
>
> `<!-- source-family:SF-2025-ARXIV-2511-07427 -->`
>
> - `SF-2025-ARXIV-2511-07427` — Daily 2025-11-13，v1 §4–5、§8.1–8.4；只采单设备共读放置、预留空间和有界拆分的取舍。缓冲可触发主动读取，拆分后的另一子簇仍迁到新池，不采无损、耐久或普适加速；未复现。独立复核见日报 §6。

### [AudAgent: Automated Auditing of Privacy Policy Compliance in AI Agents](https://arxiv.org/abs/2511.07441v1)

**准入与日期。** [主分类公告快照](https://web.archive.org/web/20251113092938/https://arxiv.org/list/cs.CR/recent#2511.07441)的 11 月 12 日栏含同标题、作者和 v1。精确 v1 的题摘与贡献筛选复用 R58。

**v1 证据审阅（独立复核通过）。** [精确 v1 原文](https://arxiv.org/html/2511.07441v1) v1 §2.1、§3.1–3.4 及定理 9、§4。原型先投票生成结构化政策，再将本地编排器能观察到的 HTTP 交互标注、分类事实对齐并投给自动机。定理对给定的受限政策模型与准确本体成立；用来解释真实系统还要求相关事件完整、正确标注，不能反向认证自然语言条款的解释、未监控通道或实地合规。AutoGen+Claude 是单个应用演示，观察到告警，不是跨配置标注精度、误报率或拦截前置保证的对照。投票/冲突校核、事件采集与遮蔽、状态监控和人工升级都有开销；漏观测、错误标签及审批/执行时序必须单验。不倒填后版防护机制。

**Books：已有覆盖。** [Ch69「从 Linear Trace 到 Root-cause Graph」](../../../../books/part-06-ai-infrastructure/69-trace.md#从-linear-trace-到-root-cause-graph)。正文已有版本化规则、可观测的对话与工具事件、逐规则判断、缺证 Unknown 和独立证据；本原型不授真实合规或拦截保证。

### [Dynamic Stability of LLM-Generated Code](https://arxiv.org/abs/2511.07463v1)

**准入与日期。** [主分类公告快照](https://web.archive.org/web/20251112063806/https://arxiv.org/list/cs.PL/recent#2511.07463)的 11 月 12 日栏含同标题、作者和 v1。精确 v1 的题摘与贡献筛选复用 R58。

**v1 证据审阅（独立复核通过）。** [精确 v1 原文](https://arxiv.org/html/2511.07463v1) §2.2、§2.4、§3 和 §5。静态 Python opcode 分布与实际私有输入上的动态轨迹各自计算距离；比值只反映相对差异，算子频率既不等真实执行时延也不等复杂度阶。BigOBench 和 CodeContests、11 模型，常规每题每温度最多五个生成，私有测试最多十个、单线程有超时；本文主要报告 all_success 切片，不等生成失败也入账的总体；高温下无全成功组时又改用部分成功组，两段不是同一人口。温度扫描只对一个模型做细粒度对照，部分模型/数据的移除上下文示例后的变化方向相反；不采用最佳温度、编程语言通则或训练后会自动减少算法债。完整执行、套件覆盖、被筛失败、独立正确性和成本验收仍分别计量。

**Books：仅报告。** [Ch66「软件性能优化还要按输入验收」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#软件性能优化还要按输入验收)。功能正确与时间、内存分别验收已有正文；Python opcode 代理及成功子群对照不支持复杂度、最优温度或全量泛化。

### [Laplacian Score Sharpening for Mitigating Hallucination in Diffusion Models](https://arxiv.org/abs/2511.07496v1)

**准入。** [arXiv 总分类当日 New submissions](https://web.archive.org/web/20251112135657/https://arxiv.org/list/cs/new#2511.07496)；题名、身份及 2025-11-12 公告归属已独立复核。未发现具体窗前同核心证据，不因后续出版标签移期。

**v1 证据（独立复核结论见 §6）。** [精确 v1](https://arxiv.org/html/2511.07496v1)。模型不重训、只改去噪轨迹不等无采样开销。v1 §3.2 式 2–4 和附录 A.2 用 Rademacher 探针与中心差分同时估计各输出分量的 Hessian trace；Shapes 在附录 A.2 用 3 个探针，`δ=α=0.05`，只在前向时钟 `(200,400)` 启用，复用原始求值，每个启用步多 6 次扰动前向，不需额外反传。§4 表 1 的无条件 DDPM/UNet、规则 Shapes、cosine noise schedule、1000 个扩散时间步、训练 50 epochs 的条件下对 1000 张图分账：重复形状从 6.0% 到 2.1%，空白却从 1.3% 到 5.3%，合规图 92.1% 到 92.0%；这是总体占比变化，不证明同一张图从一种失败转成另一种。1D/2D 的模态间计数不能替真实图像结果。§4.2 图 6 峰值也见于最终干净但中间有伪影的样本；不是校准置信度。硬件、precision 和真实时延未披露，不授净速、通用图像质量或知识事实正确性。

**Books：仅报告。** [Ch24「同一路径上的目标、条件与数值修正」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同一路径上的目标条件与数值修正)。Ch24 已区分数值修正、轨迹与实际输出验收；这个规则数据集的失败类别转移留作反例，不采曲率通用阈值。

### [Focusing on Language: Revealing and Exploiting Language Attention Heads in Multilingual Large Language Models](https://arxiv.org/abs/2511.07498v1)

**准入。** [arXiv 总分类当日 New submissions](https://web.archive.org/web/20251112135657/https://arxiv.org/list/cs/new#2511.07498)；题名、身份及 2025-11-12 公告归属已独立复核。未发现具体窗前同核心证据，不因后续出版标签移期。

**v1 证据（独立复核结论见 §6）。** [精确 v1](https://arxiv.org/html/2511.07498v1)。v1 §2.2 式 5–8 区分真的关头损失差和用 soft mask 梯度近似，式 8 是对每样本幅度乘负梯度指示后求均值，并不一般等于均幅与负梯度比例的乘积。§3.3–3.7 的 Wikipedia PPL、XL-Sum 语言标签与 BERTScore、XQuAD 答题分别验收；表 4 mask 在输出投影前乘，14–20 个可训练系数，两轮、200 训练/800 测试，等数量随机 mask 作对照。§3.4 的 PPL 关头排除通用头，§3.7 的 XQuAD 适配不排除，不能当作同一 mask。§3.5 只检验合成冲突题，附录 C 报的是所试配置中迁移效果最强者。单 A800 80 GB、BF16；原文 30 秒只对应小 mask 训练陈述，不是方向筛选和部署全成本。三款模型和选取语言的局部消融不是每种语言唯一的 head 模块，也不授任务外保真、权限或稀疏加速。

**Books：仅报告。** [Ch15「轨迹感知的干预还要区分触发条件与正确性」](../../../../books/part-02-model/15-multi-head-attention.md#轨迹感知的干预还要区分触发条件与正确性)。Ch15 已区分 head 代理排名、实际干预和任务回归。保留特定语言数据与模型的案例，不把局部 mask 效果升级成普遍语言机制。

### [Toward the Frontiers of Reliable Diffusion Sampling via Adversarial Sinkhorn Attention Guidance](https://arxiv.org/abs/2511.07499v1)

**准入。** [arXiv 总分类当日 New submissions](https://web.archive.org/web/20251112135657/https://arxiv.org/list/cs/new#2511.07499)；题名、身份及 2025-11-12 公告归属已独立复核。未发现具体窗前同核心证据，不因后续出版标签移期。

**v1 证据（独立复核结论见 §6）。** [精确 v1](https://arxiv.org/html/2511.07499v1)。v1 Methods、算法 1–2 用改变注意力匹配的第二路预测构造引导差，不训练额外模型但增加推理工作。Theorem 1/附录 B 把目标印成最小化 cost − ∑P log P/λ，即 cost + H(P)/λ，却用 e^{−λM} 推最大熵；令 2×2 成本为零、边缘各 1/2，均匀耦合熵 log 4 高于对角耦合 log 2，反而不是所印目标的最小解。算法 1 的印式从无穷大初始化差值却要求差值小于阈值才进入循环；表 3 的 1/n 平坦注意力也不等定理的 1/n² 概率耦合。只核到精确 HTML，PDF 未独立读回，未核代码；不把印式矛盾说成实现已证错，或否定独立的最大熵结论。表 3 平坦基线 KID 0.058、所提 0.059，非所有指标胜；表 4 单 H100 的每提示 1.551 s 对 CFG 1.198 s，精度未披露，不能称无额外成本或 Serving SLO。表 1 的 30K 是 SDXL 无条件样本；有条件组是 SDXL/SD3 的 COCO 提示并联合 CFG，与表 2 DrawBench/HPD 分开。ASAG 强度 1.5、25 步，PAG/SEG 强度 3.0，附录 A 的 CFG 强度均匀取自 (3,5)。

**Books：仅报告。** [Ch24「同一路径上的目标、条件与数值修正」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同一路径上的目标条件与数值修正)。Ch24 已分组合引导、末端质量与数值/运行约束。仅留局部实验与目标反例，不采普遍可靠性、原理论或实现等价。


### [From Exploration to Exploitation: A Two-Stage Entropy RLVR Approach for Noise-Tolerant MLLM Training](https://arxiv.org/abs/2511.07738v1)

**准入。** [当日 cs/new](https://web.archive.org/web/20251112135657/https://arxiv.org/list/cs/new#2511.07738)的 New submissions（cs.LG）与精确 v1 同题；有界标题补查发现，未见具体窗前同核心证据。后到 v2 不倒填首发。

**标准证据。** [精确 v1 §4–6、附录](https://arxiv.org/html/2511.07738v1)。式 6 为负熵；只在最小化口径下，式 7–8 和算法 1 的正系数鼓励前期增熵、负系数鼓励后期减熵。式 3 的 surrogate 符号与实现映射不闭，式 1 的零方差没有定义，不能把 0/0 自行当成零优势；相对任务项即使为零，也不等于总梯度为零。算法输入是固定切换点，表 3 比固定步点，不验收在线饱和触发。表 6 的顺序对照是局部证据：表 2 的 Qwen2-VL-2B 在 50% 噪声从 32.8% 降到 25.2%；表 1 Pets37 的 50% 噪声下两阶段 68.4%、普通 GRPO 68.5%。ScreenSpot 训练、测试各 500 条且不重合，Pets37 是 4-shot；同尺寸不重叠框与随机错类不代表真实噪声。附录的 8 张 L20、每题 8 次生成、GUI 约 8 小时和分类约 1 小时不是等预算增量实验，精度未披露、未复现。

**Books：仅报告。** [Ch33](../../../../books/part-04-training-system/33-grpo.md)已拆开熵控制、任务奖励与更新条件。本篇的局部顺序对照与基座反退留报告，不升格为通用切换规则或完整实现。独立复核通过。

## 5. 缺口与下一步

**不在本轮验收范围。** BACL（08399）、FaithAct（08409）按用户要求跳过。两项只保留原准入，不用于正面证据、Books 或无遗漏断言；必要审阅及独立决定未完成，不计为通过，也不自动重启。见[原停止记录 §126](../_sources/daily-20251113/REPAIR_20261105.md#126-用户要求立即停止后的安全-checkpoint未完成不能-dayfinal)。仅在取得可独立复核的合规证据且另行授权时定点重开。

### 本窗终态保留项

- **AlphaResearch（08522）**：11 月 12 日是已核的 arXiv 公告日；[R77](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#r77-alpharesearch08522-有效旧必要复用--新评价差额独核)确认具名 OpenReview 同核心记录的首公开日期仍未得到。移出确定候选，不用于正面证据、Books 或无遗漏断言；只有原公开历史或可定日的同核心正文到达才定点重开。不重试受限入口。[原表行、评分及审阅记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#alpharesearch-08522-原表行与审阅记录)未改，移入证据档案。

- **较早公开线索**：GRIP（07457）、AAPP（07482）、FedRW（07505）的 11 月 12 日 arXiv 公告已核；会议录取、后期会务存档或验证页不能证明更早同核心正文的公开日。三项不入候选、不评分、不入 Books，不支持无遗漏断言。仅在取得可定日的同核心正文或正式公开历史后定点重开，查证路径见[来源记录 §127–129](../_sources/daily-20251113/REPAIR_20261105.md#129-总分类官方快照补齐公告与定点停点)。
- **未恢复的来源切片**：Qwen、混元、智谱、MiMo 和 MiniMax Agent 的有限历史段，及 AlphaResearch（08522）、GDT（08028）、DynaAct（08043）、Twist（08203）的具名 OpenReview 限制，见 §2。当前目录或验证页不是零命中证据；只在取得本窗的官方历史条目、可定日正文或具体公开记录时重开相应切片。
- **中心主张争议**：CAPO（07691）的目标单调性、Monitorability（08525）的联合分母、Gender（08225）的配对零假设、ReViewGraph（08317）的指标口径、GBOED（07671）的估计条件、MSCR（08055）的语义保持、PRO（07694）的有限支集熵下界、SOM（08379）的随机收敛界，均按 §4 隔离。仅新原件补齐相应公式、人口、对照或复算时重开；不据此写 Books 或给出保证。Think-at-Hard（08577）、ProofMin（08198）的有限书稿采用不延伸到停止标签或严格收益指标。

### 窗外与去重

SSViT（07479）已有 [SSRN 同核心稿](https://api.crossref.org/works/10.2139/ssrn.4903430)；C2RM（07483）的[同核心会议稿](../_sources/daily-20251113/REPAIR_20261105.md#128-c2rm-定点核对会议公开上界)不晚于 11 月 7 日，未在其他日报认定为已验收候选，只作窗外恢复线索。HipKittens、IPW 等跨日去重及 08230、07603、08243 的撤回边界见[当日补查记录](../_sources/daily-20251113/REPAIR_20261105.md)。这些记录不移动已有候选，也不阻塞本窗。

## 6. 复核

复核者：Mendel（`01a202ce-2947-7001-8c22-ade5d528c57a`，整日复核）；分批证据、Books 和原写后复核复用[独立复核记录](../_sources/daily-20251113/REPAIR_REVIEW_20261105.md#日报精简前的独立复核记录)。

结论：通过

通过仅限本轮授权范围：不验收 BACL、FaithAct 的证据、Books 或覆盖，也不声明全网无遗漏。其他外部保留项及精确重开条件见 §5。

- 核对 14 个到期来源、按需 OpenReview 与 arXiv 5 份实际分页响应；四组查询合计 240 个发现 DOI。定点复用三条撤回、12 项标题抽检、R58 的七项排除与 08536 的排除回执；未将抽检当全量重审。
- 独立确认 143 个候选与 143 个证据段一一对应。发现 AlphaResearch 被误列为确定候选，已在不更改原日期、评分或证据的前提下归档并读回。旧准入笔记的时点与现行处置已分清。
- 复核 45 个整合项的实际来源标记和 Review notes，涉及 23 章；读回 DynaKV、LSRM、LOREN 和 07568 的书稿并复用其余写后回执。复核最近四项的仅报告边界及 SOM 的争议隔离。本次验收不改书稿。
- V3 结构和一致性校验通过；语义结论以上述独立复核为准。
