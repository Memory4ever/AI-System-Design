# Daily Research — 2026-07-29

**规范：** V3
**窗口：** 2026-07-28T09:00:00+08:00 ～ 2026-07-29T09:00:00+08:00
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-15T02:36:33+08:00
**窗口说明：** 用户授权保留既有小时窗、原123项完整候选行/日期/评分及有效证据，只补遗漏，不搬移旧归属。
**补充窗口：** 2026-07-28 ～ 2026-07-28
**冻结候选日期：** [补查前原报告](../_sources/daily-20260729/baseline-before-supplement-20261114.md)

## 1. 结论

本次自然日遗漏补查的来源、筛选、必要证据与Books处置已完成并通过独立日级验收。盘面共284个本窗处理家族：原123、160新增评分家族、另1个既有家族的Jul28重要修订（OpenAI，不重复评分）。本次增量处理161家族为157仅报告、1真实Books整合（Ch49量化指数的分子/分母状态交接）、3中央主张暂缓（23838安全、23364理论、24063效用记账）；其中160新增评分家族为156仅报告/I1/H3。557主题NAV只是发现线索，非逐项closure或当天贡献分母；两个新增跨日资格身份不列确定候选。下述570/123/447及69次整合/54已有覆盖均指启动旧小时窗，原123只去重、不重审、不扩大旧降级集。新原件与各层依据见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)。

本窗 arXiv 官方 owner inventory 共 570 个跨分类去重身份。旧 V2.1 报告保留了 141 个候选，来源召回本身可复用，但第一次 V3 重判把“已有 Books 覆盖”与“不能进入候选”混在一起，错误关闭了具有长期机制贡献的材料。本轮保留已闭合的 429 项题摘筛选证据，并对前次从 141 项中降级的 106 项逐条重读标题与完整摘要；第一次恢复 68 项后，又由独立复核者对余下 38 项做 false-negative 审计，进一步恢复 20 项，最终仅 18 项维持 pre-denominator closure。修正后的算术为 `570 raw = 123 candidates + 447 non-candidates`，retain rate 为 21.58%。已有正文覆盖只影响 Books disposition，不再改变 Candidate Denominator。

保留项集中在六条系统路线：评价协议必须控制真实 compute、随机性和外部状态；低比特训练、稀疏注意力与异构执行必须把算法决策交给真实 kernel/compiler 消费；长上下文与 Agent memory 必须区分 active state、可寻址归档和参数固化；工具与多 Agent 执行需要把语义风险、typed claim 和 workflow transition 交给外部 commit owner；World Model/VLA 必须区分视觉生成、action-conditioned transition 与实时控制；模型与可执行架构 artifact 必须作为同一个供应链安全对象。

123 项候选的 exact-v1 均可访问，本轮未发现整篇 withdrawn、身份争议或材料受阻；`2607.25589v1` 撤回的是原 benchmark 的性能、排名和临床结论，而不是论文身份，本轮只采用其纠错机制与无效结论边界。最终 54 项由现有 Books 机制正文完整承载，69 项形成并完成明确的 Books 增量；所有增量均已进入对应 owner 章节，并完成正文锚点、相邻衔接、证据边界和回退条件的写后复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)动态壳与[官方RSS](https://openai.com/news/rss.xml)；RSS实际1387条仅检查目标邻段，Jul27T03:30Z→Jul28T17Z→Jul29T00Z换BJT后无Jul28 publication item；另定点读旧security页Jul28 Update。原件/停止见[记录S02/S03](../_sources/daily-20260729/SUPPLEMENT_20261114.md) | 已检查 | RSS不覆盖所有旧页修订；已识别安全Update仍本次处理，不以RSS零项抹去。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)主listing首24项Nov13→Sep17，加真实`/listing/research/default/2`24项Sep17→Jun03；目标Aug10→Jul28 crypto→Jul24，页2已过窗即停 | 已检查 | 82相关卡片并集不作目录覆盖；crypto原主文Published Jul28与listing一致，May22属related文章非本篇；具体N已独核，不列日期缺口。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/)实际页1/2，July边界事件原文核Robotics2/ER2 Jul30、Lyria3.5 Jul29、Flash/Cyber Jul21；[Google Pubs](https://research.google/pubs/)实际目录/分页与定点Jul28官方搜索 | 受阻 | DeepMind目标段已检查；Pubs每项仅year无日字段、精确日段未恢复，不用月份/搜索空补日级coverage。 |
| SRC-META-AI | [Research/Pubs](https://ai.meta.com/research/publications/)真实Next页1/2/3；page3 Jul29→Jul17→Jul13→Jul03→Jun29，已过目标停；Blog另核Jul27 assistive robotics应用，不拿Blog替Pubs | 已检查 | 当前混入2019推荐不当排序日期；目标Pubs历史片已恢复，不保旧疑似缺片。 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/)重定向后从真实JS恢复官方`/api/v2/article/retrieval?type=qwen_ai&language=en-US`；40articles含时区extra.date，无next字段，Jul21→Aug03夹段 | 已检查 | 仅该research catalog，无target条目不冒全球所有模型release均无事件。 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates)实际changelog Nov13→Oct17→Sep10→Aug21/13→Jul31→Apr24，目标夹段无条目；不扫全部repo历史 | 已检查 | 无；只按所取公开研究/更新入口，不授未披露机制。 |
| SRC-MOONSHOT | [旧Platform Blog](https://platform.kimi.com/blog)与Moonshot主页真实Research链接恢复到[新Kimi Blog](https://www.kimi.ai/blog/)；reader主research cards目标Oct24→Jul16K3/PerceptionBench→Apr20，已过目标 | 已检查 | direct403不抹已取得reader；K3同家族旧有效记录只去重，不回灌更晚arXiv提交。 |
| SRC-TENCENT-HUNYUAN | 既有Jul05 CUA平台Stop所限目录片；本日未重试会话/URL，未换reader/API绕行。独立已公开具名arXiv artifact仍可支持其候选 | 受阻 | 最终URL当时未确认，不泛称机构禁令；合法继续条件明确或该精确限制解除后才重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)实际datecards Aug26/14→Jun16→May20等，目标夹段无Jul28；不以GitHub全组织取代目录 | 已检查 | 无；只约定研究切片，不授整机构全球零事件。 |
| SRC-BYTEDANCE-SEED | [Blog/Research](https://seed.bytedance.com/en/research)目标Jul31→Jul20；[Papers](https://seed.bytedance.com/en/public_papers)真实JS API Publication=1/count20/page_token0→实际next20，18+20项；非pinned Aug06→Jul23，下一页May26以下，已过目标停止 | 已检查 | 原18项有has_more/next，未伪无分页；count40探测无list不作零，实际正常20页有效；不扩全年87。 |
| SRC-BAIDU-ERNIE | [技术入口](https://ernie.baidu.com/blog/zh/)重定向后的Research实际datedcards（featured不重复计数），Nov11/9/5→May09/Apr30等→2025，无Jul28，无next；不是把主产品页当研究列表 | 已检查 | 无；有限公开catalog范围，不以标签/featured混计精确条数。 |
| SRC-XIAOMI-MIMO | [官方MiMo](https://mimo.xiaomi.com/)Paper实际June29MOPD→Mar13；Blog另从实际home JS固定15项array/无next恢复每项日期字段，前三Sep27/22/21→Jun10Code/Jun08TileRT/May30inference→April2026 ASR/TTS→旧条目；已过目标，iframe原生time亦核 | 已检查 | Paper不代Blog；日期级/月级原精度保留，April月不补造日，无Jul28。只元数据恢复，不审窗外技术全文；原件/真实路径见S03补纠。 |
| SRC-MINIMAX | [中文Blog](https://www.minimaxi.com/blog)实际datecards Jul31→Jun09；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)重定向Code，已读实际`llms.txt`及`techblog.md`，只到Sep19 | 受阻 | 中文目标段已检查；旧Agent Jul28历史片未恢复，当前Sep起目录及exactsite空不能证无历史文章。 |
| SRC-ARXIV | 本窗主题四query97/104/35/103、跨组309 NAV，实际同窗all-text同义补差266/232/161，合并557 NAV；各start0/max200或500且total=实际返回。CL月表1833仅相关标题/身份导航，无dayheader；完整self-link/原始Atom/DOI见[本次记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md) | 已检查 | NAV不等当天论文或closure队列；新28667/28670组合跨BJT日且无直接官方day，不能列本次确定新增候选/Books。24887/24900已在原123冻结行，仅身份去重，新增组合未确认Jul28不改旧日期/评分/有效采用，不追旧资格。旧570/141/closure不重审。 |

执行时间为2026-11-14至15（+08:00），只补Jul28自然日。按需仅实际触发Jul28 OpenAI安全重要修订、具名arXiv纠错及候选必要原始artifact，不扫描Weekly来源组。当前修订只在具名纠错/安全/早正文信号时定点审受影响域，不将其新数字回灌Jul28 v1；实际来源/日期恢复层已获独核复用，受限片与两新资格隔离，未宣全网无遗漏。

## 3. 候选与判断

自然日遗漏补充（2026-07-28）按下表旧123行之后接续；新增公开日采用唯一v1、适用官方公告日程与精确DOI `arxiv.content/findable/registered` 的完整区间组合，不把提交字段改名公开。原字段和原件见[本次记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)。旧123完整行/日期/评分/有效处置不变，导航命中不计为候选，本次独立复核已通过，采用边界以§4及§6为准。

公开时间使用 arXiv 官方公告落入本窗的可证范围，不伪造更细粒度时间。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Do Models Fake Alignment Without Clear Consequences?](https://arxiv.org/html/2607.24758v1) | 2026-07-29T08:00:00+08:00 | 证明 evaluation-conditioned 行为差异不必依赖显式模型后果，改变部署外推与 paired-trace 审计合同；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [CaRE Compute-aware Remasking Evaluation Protocol for Masked Diffusion Language Models](https://arxiv.org/html/2607.24763v1) | 2026-07-29T08:00:00+08:00 | 把 masked-diffusion 排名从名义 step 数改为真实 NFE、随机性与多指标共同控制；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [SpecPrefetch: Parameter-Efficient Expert Prefetching for Sparse MoE Foundation Models](https://arxiv.org/html/2607.24787v1) | 2026-07-29T08:00:00+08:00 | 将 expert transfer prediction 与 native router 的执行决定分权，使误预测只损失带宽而不改变模型语义；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：INFER-GPU-MEMORY，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Early Detection of Distributed Backdoors in Multi-Agent LLM Systems: A Characterization Study](https://arxiv.org/html/2607.24893v1) | 2026-07-29T08:00:00+08:00 | 将单步安全检查扩为跨 Agent fragment provenance 与 assembly-before-abort 的时序问题；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Mage-VL: An Efficient Codec-Native Streaming Multimodal Foundation Model](https://arxiv.org/html/2607.24904v1) | 2026-07-29T08:00:00+08:00 | 将视频 token identity 与 codec motion/residual 元数据绑定，并以 event gate 控制流式视觉计算；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Stable FP4 Training via Transposition-Invariant Block Quantization](https://arxiv.org/html/2607.24953v1) | 2026-07-29T08:00:00+08:00 | 把 forward/backward 两个矩阵视图的 scale identity 纳入 FP4 训练图，避免转置改变 block partition；3 + 3 + 3 = 9 | 深入完成 | 整合：TRAIN-PRETRAINING，[Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Conformal Cascade: Distribution-Free Accuracy Guarantees for Multi-Tier LLM Inference](https://arxiv.org/html/2607.25018v1) | 2026-07-29T08:00:00+08:00 | 用校准 prediction set 决定 commit/defer，并把有限样本 coverage 与级联成本显式关联；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：INFER-SCHEDULING，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Similar Models Learn Differently: Final-Window Pretraining Shapes Post-Training Beyond SFT](https://arxiv.org/html/2607.25063v1) | 2026-07-29T08:00:00+08:00 | 说明 matched post-SFT 行为不能替代 ordered pretraining lineage 与后续 update-response 的 artifact 适用性；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：TRAIN-PRETRAINING，[Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Addressable Recall Compaction for Long Context-Window Control in AI Agents](https://arxiv.org/html/2607.25066v1) | 2026-07-29T08:00:00+08:00 | 将完整 tool observation 留在 append-only 可寻址归档，active context 只保留 citation 与按 ID 回读能力；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-CONTEXT，[Ch75](../../../../books/part-07-agent/75-context.md) |
| [When Do Agent Loops Mistake Stagnation for Progress? Self-Evaluation Bias and Externally Grounded Verification in Long-Running Autonomous LLM Agent Loops](https://arxiv.org/pdf/2607.25152v1) | 2026-07-29T08:00:00+08:00 | 把 Agent completion 从自述/产物内 judge 迁移到真实 world-state gate，限制“更强 judge 足以闭环”的结论；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Rethinking CD: A Reproducibility Study and Extension on the Ineffectiveness of Contrastive Decoding at Mitigating Object Hallucinations in MLLMs](https://arxiv.org/html/2607.25196v1) | 2026-07-29T08:00:00+08:00 | 证明部分 hallucination 改善来自 output-distribution shift 或退化为 greedy，而非视觉 grounding 增强；3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [VisualPatchWorld: Code World Models as Latent Structured Representations for Planning](https://arxiv.org/html/2607.25236v1) | 2026-07-29T08:00:00+08:00 | 把隐式 dynamics 分支扩为可检查、可滚动的程序状态，并保留接触动力学下的 simulator fallback；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [SafeFlow: Semantic Information-Flow Control for Blocking Malicious Propagation in Multi-Agent Systems](https://arxiv.org/html/2607.25255v1) | 2026-07-29T08:00:00+08:00 | 将局部 prompt 分类演进为跨委派 semantic taint 与 irreversible sink 前的 workflow reconstruction；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Bridging Compute- and Data-Optimal Pretraining](https://arxiv.org/html/2607.25271v1) | 2026-07-29T08:00:00+08:00 | 以随模型、tokens-per-parameter 与扩增量变化的 token effectiveness 连接 compute-bound 与 data-bound regime；3 + 3 + 3 = 9 | 深入完成 | 整合：WORLDVIEW-SCALING-LAW，[Ch7](../../../../books/part-01-worldview/07-scaling-law.md) |
| [CoSA: Accelerating Long-Context Inference via Proxy-Kernel Co-Designed Sparse Attention](https://arxiv.org/html/2607.25291v1) | 2026-07-29T08:00:00+08:00 | 将 proxy 的 binary mask 改为 ordered candidate mask，再由 online-softmax kernel 在紧预算下提交跳过；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：INFER-PREFILL，[Ch43](../../../../books/part-05-inference-system/43-prefill.md) |
| [Hybrid Analysis for Secure MCP Tool Use in LLM Agents](https://arxiv.org/html/2607.25297v1) | 2026-07-29T08:00:00+08:00 | 把 prompt/output 静态扫描扩为 MCP 工具全生命周期的静态—动态联合检查与执行后验证；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Raven: High-Recall Sequence Modeling with Sparse Memory Routing](https://arxiv.org/html/2607.25357v1) | 2026-07-29T08:00:00+08:00 | 在 dense recurrent state 与 sliding-window hard eviction 之间引入固定槽位、稀疏选择写与 selective decay；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md) |
| [Explanation-Bound Tool Execution for AI Agents: Server-Verified Action Claims Without Trusting Model Rationales](https://arxiv.org/html/2607.25364v1) | 2026-07-29T08:00:00+08:00 | 将自由文本 rationale 降级为 proposal，把 typed action claim 与 server-held facts 的匹配交给外部 mediator；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [COVENANT: Natural-Language Workflow Compilation for Aligned Agent Execution](https://arxiv.org/html/2607.25400v1) | 2026-07-29T08:00:00+08:00 | 将自然语言 procedure 从 prompt 变成 WAST/WCFG，由 interpreter 拥有合法 transition 与 effect commit；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：AGENT-WORKFLOW，[Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [CodeNib: A Multi-View Data System for Serving Repository Context to Coding Agents](https://arxiv.org/html/2607.25431v1) | 2026-07-29T08:00:00+08:00 | 把 coding context 组织为 commit-bound lexical/dense/structural views，并为增量更新声明各自有效边界；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-CONTEXT，[Ch75](../../../../books/part-07-agent/75-context.md) |
| [Seen, Said, or Forgotten? A Causal Audit of Visual KV Memory Across Dialog Turns](https://arxiv.org/html/2607.25467v1) | 2026-07-29T08:00:00+08:00 | 说明当前 attention 不是未来视觉证据价值，safe eviction 需要 future dependence 或事实已被可靠 verbalize；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Architectural Backdoors in Vision-Language Model Supply Chains via Representation Steering](https://arxiv.org/html/2607.25479v1) | 2026-07-29T08:00:00+08:00 | 证明模型供应链的攻击面包含 architecture/remote code 与计算图，权重扫描不足以建立 artifact trust；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-MODEL-REGISTRY，[Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md) |
| [Beyond Prefill-Decode Disaggregation: Dissecting LLM Inference for Heterogeneous Platforms via Dynamic Operator Scheduling](https://arxiv.org/html/2607.25498v1) | 2026-07-29T08:00:00+08:00 | 将静态 PD/roofline placement 演进为 stage DAG、运行时 operator placement 与 persistent weight-layout 联合控制；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [PowerScale: Energy-Efficient Geo-Distributed Model Training with Federated Datacenter Power](https://arxiv.org/html/2607.25650v1) | 2026-07-29T08:00:00+08:00 | 把全站点 WAN barrier 改为区域内同步、区域间异步聚合，并让同步频率随训练进展和电力约束变化；3 + 3 + 2 = 8 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [CoRT: Counterfactual Replay for Token-Level Rubric-Guided Policy Optimization](https://arxiv.org/html/2607.25659v1) | 2026-07-29T08:00:00+08:00 | 将 response-level GRPO advantage 通过 rubric/no-rubric counterfactual likelihood 对比重新分配到 token；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Speculate While You Reason: Teaching Agents to Predict Their Next Tool Call via Joint Agent-Speculator RL](https://arxiv.org/html/2607.25816v1) | 2026-07-29T08:00:00+08:00 | 将独立 tool-call predictor 合并为同模型双模式，并以自身 rollout 对齐 proposal；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：INFER-SPECULATIVE-DECODING，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [AngelSpec: Towards Real-World High Performance Inference with Speculative Decoding](https://arxiv.org/html/2607.25852v1) | 2026-07-29T08:00:00+08:00 | 将 universal drafter/fixed verification 改为 workload-specialized proposal 与 batch-level verification budget；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：INFER-SPECULATIVE-DECODING，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [CONQuER: Hardware-Aware Mixed-Precision Quantisation with Online-Calibrated Surrogates](https://arxiv.org/html/2607.25884v1) | 2026-07-29T08:00:00+08:00 | 将 bit-width assignment 下沉到 compiler IR，用 surrogate 预筛并以少量真实硬件测量在线校准；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Interactive Reward Agent: GUI Task Evaluation via Environment-State Verification](https://arxiv.org/html/2607.25904v1) | 2026-07-29T08:00:00+08:00 | 将 GUI reward 从截图/轨迹判断推进到 completion-condition proposal 与执行后环境状态取证；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [DC-WAM: Dynamic-Centric Visual Supervision and Reasoning for World-Action Models](https://arxiv.org/html/2607.25918v1) | 2026-07-29T08:00:00+08:00 | 将视觉分支的目标从外观重建收窄为交互诱发 dynamics，并以动态相关性控制 attention；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [From Role Prompt to Infinite Thinking: Exploiting Persona Conditioning for Inference Cost Attacks in LLMs](https://arxiv.org/html/2607.25936v1) | 2026-07-29T08:00:00+08:00 | 将 persona consistency 暴露为隐蔽的 token amplification 攻击面，要求预算与 stop policy 不由生成语义拥有；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [UniMem: Complementary Episodic-to-Parametric Memory for Boundary-Agnostic Task Streams](https://arxiv.org/html/2607.26017v1) | 2026-07-29T08:00:00+08:00 | 用 routing token 在 episodic retrieval 与 recurring-pattern parameter consolidation 间选择，显式暴露不可逆边界；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Wonder: Video World Model Done Better](https://arxiv.org/html/2607.26037v1) | 2026-07-29T08:00:00+08:00 | 将 camera control、dense coordinate field、稀疏长期视觉 memory 与实时生成共同设计；2 + 3 + 3 = 8 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [$π\mathbf{R}^2$: Reactive Real-time Flow Policies](https://arxiv.org/html/2607.26055v1) | 2026-07-29T08:00:00+08:00 | 以新鲜 fast proprioception、异步 slow vision-language state 与 latency-adaptive flow 恢复 action-chunk 闭环反应；3 + 3 + 3 = 9 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models](https://arxiv.org/html/2607.26056v1) | 2026-07-29T08:00:00+08:00 | 用共享 intent grammar 将 action-conditioned latent transition 映射为分布式 action law，使 direct policy 与可选 search 共存；3 + 2 + 3 = 8 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [GLIDE: Guided Layerwise Hybrid Attention for Efficient LLM Inference](https://arxiv.org/html/2607.24788v1) | 2026-07-29T08:00:00+08:00 | 用 layerwise sensitivity 决定哪些层保留 softmax window、哪些层改为 recurrent aggregation，将 KV I/O 从统一窗口升级为分层状态预算；3 + 3 + 2 = 8 | 深入完成 | 整合：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md) |
| [Prediction Is Not Memory: Dual-Timescale Gated Profile Writing for Persistent User Modeling](https://arxiv.org/html/2607.24798v1) | 2026-07-29T08:00:00+08:00 | 把交互预测与 durable profile write 分权，阻止短期点击直接固化为长期偏好；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [When Thinking Before Retrieval Hurts: TraceBound Diagnostics for Adaptive Knowledge-Graph Retrieval](https://arxiv.org/html/2607.24800v1) | 2026-07-29T08:00:00+08:00 | 证明 retrieval trace/prompt 增强可能增加重复调用并错误分配探索预算，检索必须按控制策略而非提示格式验收；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Forgetting Is Not a Fix: Path Dependence in Sequential Engram Editing](https://arxiv.org/html/2607.24805v1) | 2026-07-29T08:00:00+08:00 | 反驳模型编辑的交换律假设，要求每次后续编辑重新验证旧删除/修改声明；3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Neuromorphic Diffusion Language Models: Addressing Compute and Memory Bottlenecks via Sparsity and Block Denoising](https://arxiv.org/html/2607.24841v1) | 2026-07-29T08:00:00+08:00 | 把 block diffusion 的每次参数读取多 token 进度与 spike 稀疏的 active-channel 减少放进同一 roofline 合同；2 + 2 + 3 = 7 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Agent Retrieval Bench: Evaluating Repository Context Retrieval for Coding Agents](https://arxiv.org/html/2607.24882v1) | 2026-07-29T08:00:00+08:00 | 用 repository edit→ripple 任务暴露 retrieval recall、candidate filter 与自然 no-gold abstention 校准的不同失败面；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-CONTEXT，[Ch75](../../../../books/part-07-agent/75-context.md) |
| [Beyond "What to Retrieve": Uncertainty in Retrieval-Augmented Code Generation](https://arxiv.org/html/2607.24884v1) | 2026-07-29T08:00:00+08:00 | 把 code RAG 的不确定性拆到 query、candidate pool、API set 与 downstream generation，说明过滤无法恢复初始召回缺失；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Mechanisms of Width Scaling in Normalized Residual Networks: The Effective Alignment Dimension](https://arxiv.org/html/2607.24887v1) | 2026-07-29T08:00:00+08:00 | 以 effective alignment dimension 约束有限样本下的宽度扩展，区分 function-preserving 扩容与 test-risk 改善；3 + 2 + 3 = 8 | 深入完成 | 整合：WORLDVIEW-SCALING-LAW，[Ch7](../../../../books/part-01-worldview/07-scaling-law.md) |
| [TYPO: Instruction-Dense Visual Jailbreaks against Commercial Closed-Source Image-Generation Models](https://arxiv.org/html/2607.24897v1) | 2026-07-29T08:00:00+08:00 | 把图像内密集文字与视觉布局组成双通道 jailbreak，扩展文本 prompt filter 的输入边界；3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [ALIBI: Adaptive Agentic Attacks on LLM-Based Vulnerability Detectors via Adversarial Code Comments](https://arxiv.org/html/2607.24964v1) | 2026-07-29T08:00:00+08:00 | 证明代码注释可伪造工具结果并操纵 LLM vulnerability detector，要求自然语言与程序证据隔离；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Towards Robust Reinforcement Learning for Small-Scale Language Model Agents](https://arxiv.org/html/2607.25091v1) | 2026-07-29T08:00:00+08:00 | 把小模型 PPO 失败定位到 adapter 可训练性、importance-ratio 数值精度与 reward-model collapse 三个独立控制面；3 + 2 + 3 = 8 | 深入完成 | 整合：TRAIN-PPO，[Ch32](../../../../books/part-04-training-system/32-ppo.md) |
| [PreDiff-LM: Pretrained Discrete Masked Diffusion Language Modeling with Hybrid Attention](https://arxiv.org/html/2607.25157v1) | 2026-07-29T08:00:00+08:00 | 用 prompt 内 causal、masked target 内 bidirectional 的 hybrid attention 复用 AR 权重，同时保留与 AR 的质量/效率差距；2 + 2 + 3 = 7 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Decision-Level Hijacking: Injecting Cognitive Bias into Large Language Models via Bit-Flip Attacks](https://arxiv.org/html/2607.25227v1) | 2026-07-29T08:00:00+08:00 | 证明极少量 weight bit flip 能持久改变特定议题立场，要求 registry 对权重完整性与行为 canary 联合验证；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-MODEL-REGISTRY，[Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md) |
| [Instruction-Tuned Language Models Cannot Sample from Distributions They Can Describe](https://arxiv.org/html/2607.25292v1) | 2026-07-29T08:00:00+08:00 | 区分模型能描述群体分布与单次调用能从该分布采样，阻止把 temperature 多次调用当成人群抽样器；3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Every Time I Hire a Linguist, Inference Costs Go Down: On Linguistic Rules as Effective Prompt Compressors](https://arxiv.org/html/2607.25335v1) | 2026-07-29T08:00:00+08:00 | 把 prompt compression 的在线 LM scoring 替换为离线搜索出的确定性语言规则，并暴露高压缩率下从 token pruning 转向 sentence extraction 的边界；2 + 1 + 3 = 6 | 标准完成 | 已有覆盖：AGENT-CONTEXT，[Ch75](../../../../books/part-07-agent/75-context.md) |
| [Temporal-Distance JEPA: Plan-Aware Representation Learning for Latent World Model Predictive Control](https://arxiv.org/html/2607.25337v1) | 2026-07-29T08:00:00+08:00 | 从离线轨迹顺序挖掘 directed temporal cost，使 world-model 表示训练与 plan-time progress ranking 对齐；3 + 2 + 3 = 8 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following](https://arxiv.org/html/2607.25398v1) | 2026-07-29T08:00:00+08:00 | 以长 policy 文档、真实工具轨迹和全条件 all-pass rubric 检查 standing instruction 是否真正约束执行；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Bits and Memories: Measuring Verbatim Extraction Across LLM Quantization](https://arxiv.org/html/2607.25451v1) | 2026-07-29T08:00:00+08:00 | 用 verbatim extraction 而非 membership inference 衡量量化后的隐私风险，否定把压缩当作删除机制；3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [CoTinyVLA: Chain-of-Thought Distillation for a Sub-Billion-Parameter Vision-Language-Action Model](https://arxiv.org/html/2607.25487v1) | 2026-07-29T08:00:00+08:00 | 把 episode plan、chunk-level think 与双视角时间历史蒸馏到小型 VLA，展示监督结构与模型容量的替代关系；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Automated Numerical Stability Analysis of Deep Learning Operators](https://arxiv.org/html/2607.25494v1) | 2026-07-29T08:00:00+08:00 | 以 stochastic perturbation 检测 operator 数值不稳定，把 dtype 标签推进为可监测的数值执行合同；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [At-the-Roofline Sparse Tensor Contractions on Vector Processors for Transformer Inference](https://arxiv.org/html/2607.25504v1) | 2026-07-29T08:00:00+08:00 | 说明中等双稀疏只有被 ISA 与 metadata-driven gather-accumulate-scatter 消费才接近 roofline；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Agent Skills Matter: Inferring Proprietary Skills from Execution Trajectories](https://arxiv.org/html/2607.25560v1) | 2026-07-29T08:00:00+08:00 | 把可观察 trajectory 识别为 proprietary skill 的行为侧信道，要求发布/日志策略纳入 procedure leakage threat model；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-PLATFORM，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [Forensic Reproducibility Audit of a Radiology Vision-Language Model Benchmark: From Intended Protocol to Released Artifact](https://arxiv.org/html/2607.25589v1) | 2026-07-29T08:00:00+08:00 | 用一次纠错审计说明可复算数值不等于复现原实验，benchmark 必须绑定 cohort、render、prompt、model、call 与 annotation identity；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [An Empirical Study of Model Context Protocol Applications](https://arxiv.org/html/2607.25635v1) | 2026-07-29T08:00:00+08:00 | 把 MCP app 侧 configuration、SDK transport 与 blocking approval 分成独立集成责任，暴露协议没有自动提供人类监督；3 + 2 + 3 = 8 | 深入完成 | 整合：AGENT-MCP，[Ch83](../../../../books/part-07-agent/83-mcp.md) |
| [Demystifying Deep Learning Compiler Frontend Bugs: An LLM-Aided Empirical Study](https://arxiv.org/html/2607.25651v1) | 2026-07-29T08:00:00+08:00 | 把 compiler frontend graph capture/IR translation 作为独立故障层，并以 root-cause-aware tests 验证而非只测低层 operator；3 + 2 + 3 = 8 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [OrchBench: Evaluating Multi-Agent Orchestration Plans in Isolation via Deterministic Simulation](https://arxiv.org/html/2607.25656v1) | 2026-07-29T08:00:00+08:00 | 用确定性 simulation 隔离 orchestration plan 的依赖、并行与资源冲突，避免把 individual agent 能力混入调度评价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-MULTI-AGENT，[Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [Detecting CSAM Text-to-Image LoRAs From Weights](https://arxiv.org/html/2607.25750v1) | 2026-07-29T08:00:00+08:00 | 以 LoRA update 的奇异向量作为 inference-free 内容指纹，为不安全生成前的权重准入提供 sensor；3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-MODEL-REGISTRY，[Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md) |
| [WarmTuner: Program-Specific Warm Starts for Compiler Autotuning via Offline-to-Online Reinforcement Learning](https://arxiv.org/html/2607.25831v1) | 2026-07-29T08:00:00+08:00 | 把历史 autotuning prior 与目标程序的 compile-run feedback 合并，说明配置 policy 必须允许在线校准与 fallback；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Towards a Systems Foundation for Agentic Cloud Management](https://arxiv.org/html/2607.25883v1) | 2026-07-29T08:00:00+08:00 | 为 cloud management agent 分离 session-local resource view、共享资源并发协调、冲突 intent 与 attributable feedback；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：AGENT-PLATFORM，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [Distributing Security Controls Through Harness Engineering](https://arxiv.org/html/2607.25890v1) | 2026-07-29T08:00:00+08:00 | 把安全控制分布到 prompt、tool gateway、filesystem 与 harness，并用同一 adversarial suite 检查组合边界；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Minimizing Targeted Activations: Input-Only Suppression of Evaluation-Awareness Latents in Large Language Models](https://arxiv.org/html/2607.25907v1) | 2026-07-29T08:00:00+08:00 | 以 placebo direction 和真实 passage 对照证明 latent readability/suppressibility 不等于行为可控性；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Penelope: Localized Latent Recurrence for Efficient Structured Reasoning](https://arxiv.org/html/2607.25915v1) | 2026-07-29T08:00:00+08:00 | 把额外 reasoning compute 局部化为 decoder 中段 recurrence 与 boundary memory，而非重复整层或生成显式 CoT；3 + 2 + 3 = 8 | 深入完成 | 整合：MODEL-TRANSFORMER-LAYER，[Ch17](../../../../books/part-02-model/17-transformer-layer.md) |
| [MODUS: Decoder-Only Any-to-Any Modeling of Diverse Modalities](https://arxiv.org/html/2607.25948v1) | 2026-07-29T08:00:00+08:00 | 将任意模态统一为 decoder-only 输入/输出 token，不依赖 modality-specific head，并允许生成另一模态做自校验；3 + 2 + 3 = 8 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Reinforcement Learning for Code Optimization](https://arxiv.org/html/2607.25970v1) | 2026-07-29T08:00:00+08:00 | 把 correctness、执行时间噪声、稀疏 reward 与 GRPO 稳定性绑定同一 code-optimization RL 环境；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [IH-Benchmark: A Conflict-Centered Benchmark for Instruction-Hierarchy Robustness in LLM Applications](https://arxiv.org/html/2607.25987v1) | 2026-07-29T08:00:00+08:00 | 证明 system-user 合规不能代表 user-tool 冲突面，instruction hierarchy 必须按来源层级和 constraint family 分片评价；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Does Runtime Topology Context Improve LLM-Generated Kubernetes Security Patches?](https://arxiv.org/html/2607.25995v1) | 2026-07-29T08:00:00+08:00 | 证明 scanner-only 修复缺少 live call graph 与 service-account binding 时会产生功能 blast radius，runtime topology 应是 remediation evidence；3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Parallel Decoding Distillation for Fast Image and Video Generation](https://arxiv.org/html/2607.26004v1) | 2026-07-29T08:00:00+08:00 | 让一次 network evaluation 预测多个 denoising steps，以 trajectory distillation 换少步生成并保留可变 NFE；2 + 2 + 3 = 7 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Reinformed Dreamer: An Asymmetric World Model Efficiently Trained through Latent Guidance](https://arxiv.org/html/2607.26040v1) | 2026-07-29T08:00:00+08:00 | 用训练期 privileged state 的 latent guidance 改善 observation representation，同时把部署时可见 observation 与特权信息分离；2 + 2 + 3 = 7 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Desktop-Delta Bench: Do Computer-Use Models Understand Desktop GUI Transitions?](https://arxiv.org/html/2607.26041v1) | 2026-07-29T08:00:00+08:00 | 将 computer-use 的 GUI grounding 与 action 后 causal transition reconstruction 分开，直接诊断 stale observation、source tracking 与 recovery；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Spend Experts Where You Are Unsure: Confidence-Adaptive Routing for Mixture-of-Experts LoRA](https://arxiv.org/html/2607.26052v1) | 2026-07-29T08:00:00+08:00 | 用 router mass 与 expert disagreement 按 token 自适应选择 expert 数，并用 budget thermostat 保持平均 compute；3 + 2 + 3 = 8 | 深入完成 | 整合：MODEL-MOE，[Ch21](../../../../books/part-02-model/21-moe.md) |
| [Kernel Forge: An Agent Harness for LLM-based Generation and Optimization of CUDA Kernels](https://arxiv.org/html/2607.24762v1) | 2026-07-29T08:00:00+08:00 | 把未修改 PyTorch 模型内的 kernel 发现、候选搜索、编译、正确性检查、计时与回嵌纳入同一 agent harness；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Measuring and Improving Behavioral Consistency in Large Language Models through Fact-Heuristic-Emotion State Enforcement](https://arxiv.org/html/2607.24765v1) | 2026-07-29T08:00:00+08:00 | 以 Fact/Heuristic/Emotion typed state 降低重复决策波动，同时明确一致性改善不等于推理正确；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [RoCo-ACE: Rollout-Conditioned Online Distillation for Retention-Aware Knowledge Injection](https://arxiv.org/html/2607.24771v1) | 2026-07-29T08:00:00+08:00 | 用同一 rollout 的有/无参考似然差给 reference-supported token 重新加权，并对遗漏权威事实做稀疏锚定校正；2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-SFT，[Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [LivingArena: Do LLMs Know What Other LLMs Don't? Peer-Probing as Scalable Evaluation](https://arxiv.org/html/2607.24780v1) | 2026-07-29T08:00:00+08:00 | 用交互历史驱动模型互相生成可验证探针，并分离答题能力与可靠出题/自验能力；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [SearchArt: Training Long-Horizon Search Agent with Scalable Synthetic and Verified Task](https://arxiv.org/html/2607.24850v1) | 2026-07-29T08:00:00+08:00 | 从网页构造证据图、QA 与搜索轨迹，并以一致性、轨迹质量和证据相关性联合验收后进入 SFT/RL；2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-DATA，[Ch27](../../../../books/part-04-training-system/27-data.md) |
| [The Missing Layer: Specification Infrastructure for AI Oversight](https://arxiv.org/html/2607.24866v1) | 2026-07-29T08:00:00+08:00 | 以版本化 specification 连接可解释性、运行时 mediation、evaluation 与 escalation，使一份 policy artifact 驱动多层监督；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Inverse RL Helps Align AI by Imitating Humans](https://arxiv.org/html/2607.24900v1) | 2026-07-29T08:00:00+08:00 | 从偏好标签反推 evaluator 的隐含 reward，并显式暴露可识别性、偏差与策略依赖；2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-RLHF，[Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [PerceptionBench: Evaluating Atomic Visual Perception in Multimodal Large Language Models](https://arxiv.org/html/2607.24957v1) | 2026-07-29T08:00:00+08:00 | 以受控观测与任务分片区分 perception failure、reasoning failure 和 evaluator failure，避免总分掩盖错误 owner；2 + 2 + 2 = 6 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Matryoshka Agent: Unfolding Sub-Agents for Long-Horizon Machine Learning Engineering](https://arxiv.org/html/2607.25090v1) | 2026-07-29T08:00:00+08:00 | 由 Orchestrator 保持紧凑长期探索状态，短生命周期 Sub-Agent 通过标准工具接口拥有具体环境执行；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-MULTI-AGENT，[Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [ScalableRAG: High-Quality RAG at Zero Ingestion Cost](https://arxiv.org/html/2607.25135v1) | 2026-07-29T08:00:00+08:00 | 用可读写 document/value workspace 与常数次 LLM 调用替代昂贵预构建知识图，另保留少量 ingestion 的扩展分支；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Less Data, Better Alignment: Data-Centric Multi-Evaluator Agreement for Preference Optimization](https://arxiv.org/html/2607.25136v1) | 2026-07-29T08:00:00+08:00 | 由 on-policy 候选触发多 rubric evaluator 与过程 critic，只让高共识信号进入更新；2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-RLHF，[Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [HiEviDR-Bench: A Benchmark for Hierarchical Evidence Aggregation in Deep Research](https://arxiv.org/html/2607.25151v1) | 2026-07-29T08:00:00+08:00 | 用 evidence graph 与逐级 gate 分离证据识别、跨源连接、中间 claim、引用和最终答案错误；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Laplace-PSN-IRT: Uncertainty Quantification for Neural Item Response Theory Models of LLM Benchmarks](https://arxiv.org/html/2607.25257v1) | 2026-07-29T08:00:00+08:00 | 用 item difficulty、模型能力与后验不确定性分离观测分数，使比较携带置信区间而非单点排名；2 + 2 + 2 = 6 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [CLBench-V: Evaluating Multimodal Context Learning from Grounding to Knowledge Acquisition](https://arxiv.org/html/2607.25294v1) | 2026-07-29T08:00:00+08:00 | 将多模态 in-context learning 分解为 grounding、规则归纳与新知识获得，避免总分掩盖阶段性失败；2 + 2 + 2 = 6 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Specula: Scaling formal specifications for autonomous model checking of system code](https://arxiv.org/html/2607.25333v1) | 2026-07-29T08:00:00+08:00 | 让 agent 从系统代码生成形式化 specification，并把模型检查器结果反馈到迭代修正而非让 LLM 自证；2 + 2 + 2 = 6 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [A Control System, a Dataset, and a Recipe for Making Frozen LLM Agents Learn a Domain](https://arxiv.org/html/2607.25415v1) | 2026-07-29T08:00:00+08:00 | 将 agent policy、外部控制器、执行 receipt 与训练数据闭环成可回放的运营系统；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-PLATFORM，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [Toward an Organizational Science of Multi-Agent LLM Systems: Decoupling Who, How, and Which Algorithm](https://arxiv.org/html/2607.25446v1) | 2026-07-29T08:00:00+08:00 | 分离团队角色、协调方式与协作算法，并显示 accountability 只有进入交付控制流时才改变结果；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-MULTI-AGENT，[Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [Beyond Self-Knowledge: Propagating Uncertainty Across Reasoning and Retrieval in LLMs](https://arxiv.org/html/2607.25600v1) | 2026-07-29T08:00:00+08:00 | 用验证集冻结的模型特定阈值决定直接回答或 top-5 检索，暴露选择性证据获取与额外 probe token 的成本；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md) |
| [MemSFT: Mitigating Alignment Tax with an External Parametric Memory](https://arxiv.org/html/2607.25614v1) | 2026-07-29T08:00:00+08:00 | 冻结 backbone，以可复用 parametric memory 模仿 retriever，并由逐 token router 融合两者分布；2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-SFT，[Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [SkillGate: Cost Efficient Runtime Malicious Skill File Detection in Coding Agents](https://arxiv.org/html/2607.25619v1) | 2026-07-29T08:00:00+08:00 | 用 regex 安全预筛与局部 snippet LLM judge 降低 skill 安装前检查成本，同时显式保留漏检边界；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Localized Adaptation Reveals Distinct Learning Signatures in Transformers](https://arxiv.org/html/2607.25663v1) | 2026-07-29T08:00:00+08:00 | 用分层 LoRA 干预表明 lexical、fact、policy、causal 与 procedural objective 具有不同 acquisition/transfer/boundedness geometry；2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-LORA，[Ch30](../../../../books/part-04-training-system/30-lora.md) |
| [Tools Are Not Islands: Set-Level Tool Retrieval for LLM Agents via Query-Conditioned Hyperedge Prediction](https://arxiv.org/html/2607.25718v1) | 2026-07-29T08:00:00+08:00 | 把工具前置条件、共享状态和 effect dependency 纳入 action graph，由执行器验证而非模型自由串接；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [Transformer Transformer: A Unified Model for Motion-Conditioned Robot Co-design](https://arxiv.org/html/2607.25798v1) | 2026-07-29T08:00:00+08:00 | 统一 token 化 embodiment、state 与 action，以 reward-agnostic dynamics 预测指导机器人形态和控制器联合搜索；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [CHILL-Harness: Counterfactual Harness Learning for Efficient Reasoning in Long-Horizon Agents](https://arxiv.org/html/2607.25825v1) | 2026-07-29T08:00:00+08:00 | 估计 orchestration 干预的反事实 advantage，只授权有充分收益且保持成功率的 workflow 调整；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-PLATFORM，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [HiSkill: Empowering LLM Agents with Hierarchical Skill Graphs](https://arxiv.org/html/2607.25853v1) | 2026-07-29T08:00:00+08:00 | 把高层 procedure 与低层 effectful step 分层，允许 checkpoint、恢复与局部 fallback；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-WORKFLOW，[Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Stemma: Induced Decision Regions Reveal LLM Provenance](https://arxiv.org/html/2607.25880v1) | 2026-07-29T08:00:00+08:00 | 将开放输出映射为有限 decision region，以适配后仍继承的决策边界而非表面文本识别模型 lineage；2 + 2 + 2 = 6 | 深入完成 | 整合：PLATFORM-MODEL-REGISTRY，[Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md) |
| [RSIBench-Data: Benchmarking Data-Centric Research for Recursive Self-Improvement](https://arxiv.org/html/2607.25886v1) | 2026-07-29T08:00:00+08:00 | 固定训练、服务与评测栈，只让 Agent 改数据策略，并保留中途最优 checkpoint 防止后续反馈驱动退化；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Toward Standardized Cross-Vendor Agent Tool Trust Management in Autonomous Networks](https://arxiv.org/html/2607.25914v1) | 2026-07-29T08:00:00+08:00 | 用 trust state machine、跨厂商通知与依赖图回溯，把工具信任变化传播到调用方和受影响操作；2 + 2 + 2 = 6 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [SecDrift: Measuring Sector-Conditioned Security Drift in AI-Generated Code](https://arxiv.org/html/2607.25225v1) | 2026-07-29T08:00:00+08:00 | 以 matched counterfactual 固定任务、接口和示例，仅改变行业语境，测量代码安全漂移并暴露 detector 零告警的下界性质；2 + 2 + 3 = 7 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [The Case Against Generation for Retrieval: Discriminative Language Models as Effective Retrievers](https://arxiv.org/html/2607.25346v1) | 2026-07-29T08:00:00+08:00 | 以双塔判别式表示、EOS pooling、KL distillation 与 ANN 将 retrieval 从生成式解码改回可索引匹配；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Distilling Temporal Search and Reasoning: Evolving LLMs for Future Prediction via Harness-Assisted Efficient Data Synthesis](https://arxiv.org/html/2607.25554v1) | 2026-07-29T08:00:00+08:00 | 由 time-truncation harness 在每次搜索交互上强制时间截断，防止未来信息泄漏进训练 lineage；3 + 2 + 3 = 8 | 深入完成 | 整合：TRAIN-DATA，[Ch27](../../../../books/part-04-training-system/27-data.md) |
| [F(AI)²R: Who Did What, and Who Checked? Verifiable AI Provenance as an Executable Skill](https://arxiv.org/html/2607.25637v1) | 2026-07-29T08:00:00+08:00 | 用带授权者与 authority ceiling 的 provenance event 区分 artifact 可访问性、claim verification 和最终 truth status；2 + 2 + 3 = 7 | 深入完成 | 整合：PLATFORM-TRACE，[Ch69](../../../../books/part-06-ai-infrastructure/69-trace.md) |
| [Runtime Uncertainty Monitoring for LLM-Based Multi-Agent Systems Using Bayesian Networks](https://arxiv.org/html/2607.25877v1) | 2026-07-29T08:00:00+08:00 | 在固定 Agent DAG 上传播经过校准的局部概率，显式暴露相关性假设与人工接管预算；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：AGENT-MULTI-AGENT，[Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [MDTransformer: A Hardware-Software Co-Design of Mode-Division Photonic Transformer Accelerator with Inverse-Designed Coherent Crossbar](https://arxiv.org/html/2607.26016v1) | 2026-07-29T08:00:00+08:00 | 以光子 crossbar 与 Transformer dataflow 联合设计展示算法—执行介质共优化，同时保留仿真、精度与制造误差边界；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [JKO-RAG: Distributional Retrieval as Wasserstein Free-Energy Gradient Flow](https://arxiv.org/html/2607.24776v1) | 2026-07-29T08:00:00+08:00 | 将 relevance、entropy 与 redundancy 合并为分布式 reranking objective，但未改变候选生成、证据 owner 和回退边界；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Three Sides of Retrieval: Factorial Evidence for Document-Side, Query-Side, and Answer-Side Complementarity in RAG](https://arxiv.org/html/2607.24781v1) | 2026-07-29T08:00:00+08:00 | 用 factorial evaluation 分离文档结构、查询改写和答案核验三层贡献，并引入与 chunk index 并行的 heading index；2 + 2 + 3 = 7 | 深入完成 | 整合：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Reasoning with Memory: A Temporal Granularity-Adaptive Framework for Training-Free Long Video Understanding](https://arxiv.org/html/2607.24794v1) | 2026-07-29T08:00:00+08:00 | 由 query temporal granularity 调节事件覆盖与固定帧预算，明确 selector 只路由证据而不拥有事实；2 + 2 + 1 = 5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [AVE-Compass: Towards Holistic Evaluation for Audio-Video Editing Abilities](https://arxiv.org/html/2607.24821v1) | 2026-07-29T08:00:00+08:00 | 在编辑质量前增加 response/no-op gate，并分报响应率、条件质量与无条件成功率；2 + 2 + 2 = 6 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [GAUGE: Grading Agent-Built Financial Models Without a Golden Answer](https://arxiv.org/html/2607.24889v1) | 2026-07-29T08:00:00+08:00 | 将 deterministic correctness gate 与 judgment-based defensibility facets 分权，允许 N/A、abstain 与人工复核；3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [ODYSSE: Episode-wise Policy Optimization for Personalized Agentic Reasoning](https://arxiv.org/html/2607.25369v1) | 2026-07-29T08:00:00+08:00 | 保留完整 episode identity，组合 stage-local reward、episode signal 与多层归一化，避免跨步骤依赖被拆散；2 + 2 + 3 = 7 | 深入完成 | 整合：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [A Causality-aware Infer-diagnose-refine Framework for Test-time Modality Adaptation in VLA Models](https://arxiv.org/html/2607.25516v1) | 2026-07-29T08:00:00+08:00 | 以 factual、visual-zero 和 proprio-zero 三次前向差异作为 sensitivity sensor，并用有界 residual 修正动作；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [OmniDelta: Skill-Driven Budget Allocation for Token Compression in OmniLLMs](https://arxiv.org/html/2607.25669v1) | 2026-07-29T08:00:00+08:00 | 先做跨模态 query-conditioned budget，再做模态内 content/redundancy 分配，并保留预算守恒与模态下限；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [SAM3D-Guided Object-Centric Representation Alignment for Vision-Language-Action Models](https://arxiv.org/html/2607.25912v1) | 2026-07-29T08:00:00+08:00 | 用仅训练期存在的 privileged 3D teacher 对齐对象表示，部署时恢复 RGB、语言与 proprioception 输入；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [MemLens: A Value-Aware Memory Management System with Interactive Analytics for LLM-based Agents](https://arxiv.org/html/2607.25992v1) | 2026-07-29T08:00:00+08:00 | 以 memory unit、proxy value 与近似 Shapley contribution 支持记忆审计，但评分噪声仍不能等同因果价值；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Context Assembly as the Controlled Variable: A Control-Theoretic View of Harness Policies for Frozen LLM Agents](https://arxiv.org/html/2607.25408v1) | 2026-07-29T08:00:00+08:00 | 将 context assembly 视为外部可版本化 policy，区分选择权重与任务成功概率，并保留静态 workflow fallback；2 + 2 + 3 = 7 | 深入完成 | 整合：AGENT-PLATFORM，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [WorkSurface-Bench: Benchmarking Enterprise Agents on Multi-Surface Knowledge Routing](https://arxiv.org/html/2607.25765v1) | 2026-07-29T08:00:00+08:00 | 将 surface routing、artifact acquisition、answer correctness 与执行成本拆成独立 failure owner；2 + 2 + 3 = 7 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Messier: A High-Resolution Corpus for Cross-Benchmark Agent Evaluation](https://arxiv.org/html/2607.25891v1) | 2026-07-29T08:00:00+08:00 | 将 model、scaffold、task、environment、typed verifier、逐 verifier outcome 与聚合规则共同纳入 evaluation identity；2 + 2 + 3 = 7 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [RepoReasoner: Evaluating Repository-Level Code Reasoning Ability of Long-Context Language Models](https://arxiv.org/html/2607.25996v1) | 2026-07-29T08:00:00+08:00 | 以动态 trace gold 对比 oracle、noisy 与 retrieval context，区分上下文可访问性和真实代码执行推理；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |

| [DataOrchestra: Learning to Orchestrate Per-Example Curation of Pretraining Data](https://arxiv.org/html/2607.24717v1) | 2026-07-28 | 每例清理计划经工具执行校验，检验统一清理与条件编排的预算取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同类模型/有限预训练协议内的具体编排结果，不把教师校验当普遍数据真实性保证。 |
| [MMOE: Modernizing Diffusion Transformers with Efficient Expert Design](https://arxiv.org/html/2607.24665v1) | 2026-07-28 | 专家及gate-residual组合的DiT质量/训练成本控制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定ImageNet组合与局部operating point，不以matched steps代matched wallcost。 |
| [PIVOT: Efficient Query-Group Indexing for Token-Level Sparse Attention](https://arxiv.org/html/2607.24593v1) | 2026-07-28 | 组proxy候选后逐query refine，改变稀疏索引扫描费用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：近似indexer选择与因果/质量边界，不授原target分布或无损保证。 |
| [D-Score: A Spectral Hidden-State Signal for Hallucination Detection in Large Language Models](https://arxiv.org/html/2607.24586v1) | 2026-07-28 | hidden矩阵谱统计作为局部hallucination传感器；2 + 1 + 2 = 5 | 标准完成 | 仅报告：白盒/层选择/长度混杂下的诊断，不替外部事实证据。 |
| [Unifusion: Adapting Autoregressive Language Models into Discrete Diffusion under a Unified Reverse-Rate Objective](https://arxiv.org/html/2607.24507v1) | 2026-07-28 | 共同reverse-rate目标及x0接口联接mask/uniform路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限CTMC坐标与小模型适配，不推参数化训练或采样普遍等价。 |
| [Self-Attention Dynamics with Rotary Position Embeddings: Twisted States and Explicit Consensus Rates on the Sphere](https://arxiv.org/html/2607.24502v1) | 2026-07-28 | 球面连续attention给频率能量反例与区域共识条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定QKV/连续极限的理论边界，不当真实训练RoPE保证。 |
| [Grounding latent algorithm routing in transformer reasoning](https://arxiv.org/html/2607.24471v1) | 2026-07-28 | 固定prompt、改变data regime并干预latent路由变量；2 + 1 + 3 = 6 | 标准完成 | 仅报告：受控自训模型的可读/可编辑行为proxy，不授通用LLM算法身份。 |
| [Bigger or Cheaper? Scale and Quantization Effects on Uncertainty Signals in Vision-Language Models Under Image Degradation](https://arxiv.org/html/2607.24440v1) | 2026-07-28 | 比较准确率保持与confidence signal漂移，拆scale/quant配置；2 + 1 + 2 = 5 | 标准完成 | 仅报告：100图/三arm局部部署证据，不授shift下选择性风险证书。 |
| [MXAttention: Data-Free Optimal Scaling and Pre-Normalization Quantization for MXFP4 Attention](https://arxiv.org/html/2607.24377v1) | 2026-07-28 | 量化exp同时结算softmax行和与PV，区分scale surrogate与数值状态一致性；2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49概率量化状态接口](../../../../books/part-05-inference-system/49-tensorrt-llm.md)；实际SAVE/完整双肩自读与root R11 actualPOST通过。 |
| [Cross-Attention Calibrated Deduplication for Retrieval-Augmented Generation System](https://arxiv.org/html/2607.24332v1) | 2026-07-28 | entropy-derived信息proxy与多候选多数决过滤chunk；2 + 1 + 2 = 5 | 标准完成 | 仅报告：方向/阈值未原则校准，单数据质量/存储取舍，不认证信息包含真值。 |
| [Rethinking the Generation Order of Block Diffusion Language Models](https://arxiv.org/html/2607.24306v1) | 2026-07-28 | BDLM conditioning偏好LTR及连续leftprefix并行commit；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限alignment/速度质量recipe，不是exact AR joint或投机acceptance。 |
| [The Tokenizer Tax: Quantifying and Explaining the Cross-Lingual Cost of Subword Tokenization for Indian Languages](https://arxiv.org/html/2607.24276v1) | 2026-07-28 | 跨语言fertility与模型能力的resource混杂分账；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不同tokenizer的编码诊断，未隔离理解能力或完整API账单因果。 |
| [Accuracy Hides How Language Models Fail: Measuring Failure States Under Matched Output Budgets](https://arxiv.org/html/2607.24268v1) | 2026-07-28 | 分开termination、answeravailability与verification coverage；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限hosted panel的executioncase分层，不授family固有排名。 |
| [ACRL: Adaptive Control of Training-Inference Discrepancy for Stable Reinforcement Learning](https://arxiv.org/html/2607.24062v1) | 2026-07-28 | ratio/advantage自适应指数控制BF16train与FP8rollout差异；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有偏经验控制器，不授无偏policy估计或全局稳定。 |
| [Tag Questions and the Generational Reversal of Sycophancy Across 45 Language Models](https://arxiv.org/html/2607.23976v1) | 2026-07-28 | tag/stance/wording对照显示抗迎合构式依赖；2 + 1 + 2 = 5 | 标准完成 | 仅报告：v1 45模型局部protocol，不回灌当前106或泛化稳健排名。 |
| [Reality Monitoring in Large Language Models: Self-Knowledge That Transforms with Conversation Memory](https://arxiv.org/html/2607.23927v1) | 2026-07-28 | source attribution随episodic delay/feedback改变且与confidence解耦；2 + 1 + 2 = 5 | 标准完成 | 仅报告：六模型词对任务，不从上下文可读取推内省或长期记忆保证。 |
| [Understanding Tone-Dependent Inference Cost in Large Language Models](https://arxiv.org/pdf/2607.23915v1) | 2026-07-28 | 固定任务中prompt tone/verbosity的准确率与output-token取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：provider内token proxy，非墙钟/能耗或rude普遍最优。 |
| [A Coulomb Particle Model for Learning Kernel Attention in Transformers](https://arxiv.org/html/2607.23869v1) | 2026-07-28 | target alignment与粒子repulsion学习随机feature后冻结；2 + 1 + 3 = 6 | 标准完成 | 仅报告：小encoder/短序列核取舍与额外训练费，不授softmax等价或LLM服务加速。 |
| [Memory Efficient Audio Synthesis with Decoupled Temporal Depth Diffusion Transformers](https://arxiv.org/html/2607.23811v1) | 2026-07-28 | temporal/depth分责、共享stage decoder与fixedwindowcache；2 + 2 + 2 = 6 | 标准完成 | 仅报告：research与shipped配置/组件费用分账，不把常数runtime memory称常数总时间。 |
| [Scale Weight Decay and Train Better](https://arxiv.org/html/2607.23777v1) | 2026-07-28 | 随lr缩WD并区分stationarity、noise floor和有限训练收益；2 + 1 + 3 = 6 | 标准完成 | 仅报告：条件化schedule与optimizer-step证据，不宣固定WD错误或普遍收敛。 |

| [The JEPA Paradox in Language: The Geometry of Linguistic Alternatives](https://arxiv.org/html/2607.23531v1) | 2026-07-28 | 单点latent squared-error预测会压多种有效文本补全→条件方差/centroid退化与matched JEPA实验→文本预测目标是否须保多模态条件分布，而不是图像JEPA直接搬用。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Do Diagrams Help Large Language Models Reason? Evidence from Syllogistic Reasoning](https://arxiv.org/html/2607.23513v1) | 2026-07-28 | 以为图示总助推理→四表示同285syllogism/两模型暴露neutral及conversion错误→检验表示变换能否保约束，不按单榜单准入。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [ATLAS: Automated Approximation of Transformers for Efficient Homomorphic Inference in One Hour](https://arxiv.org/html/2607.23478v1) | 2026-07-28 | FHE nonlinear polynomial统一手调贵且大多配置无效→两阶段surrogate层级approximation搜索→以multiplicative depth/accuracy而非模型通用量化精度选执行计划。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Omni-Prune: Query-Aware Unified Token Pruning for Efficient Omnimodal Large Language Models](https://arxiv.org/html/2607.23445v1) | 2026-07-28 | 各模态独剪会拆音画对应证据→saliencetimewindow/统一query相关评分/配对保留+medoids→训练外裁剪须兼顾跨模态证据与选择费用。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [When Can Depth Replace Precision? A Resource Theory of Quantized Neural Computation](https://arxiv.org/html/2607.23390v1) | 2026-07-28 | 以为加lowbitdepth总补precision→受声明library/horizon的reachablefloor及writeback/errorfeedback分歧→先判不可达与执行舍入再谈深度补偿。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Hallucination Rates in Language Generation](https://arxiv.org/html/2607.23361v1) | 2026-07-28 | 有限错误与稀疏无限错误常被混同→generation-in-limit中零密度错误仍严格增表达集合、并与breadth交互→理论能力表述须绑定错误口径，不当实际LLMhallucination估计。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Training with (Swap) Regret Loss in a Single-Layer Self-Attention Model: A Case Study on the Probability Simplex](https://arxiv.org/html/2607.23333v1) | 2026-07-28 | 无supervised algorithmtrace时attention能否实现regretupdate→simplex上regret/swapregret stationarypoint对应fictitiousplay→区分存在性实现与训练实际到该平衡。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Co-Evolving Graph and Text Memory for Training-Free Multi-Hop Question Answering](https://arxiv.org/html/2607.23278v1) | 2026-07-28 | 单向graph/textmemory更新会失配→consolidate文本/抽triple/再注graph的双向cycle→检索状态须核相互污染与token/调用成本。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Self-Boosting Vision-Language Models with Noisy Student On-Policy Self-Distillation](https://arxiv.org/html/2607.23125v1) | 2026-07-28 | 无teacher/groundtruth难自提升→cleanprediction监督corruptedinput的onpolicyselfdistill→保自监督信号与teacher正确性不能混同。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Attention-Guided Layer Selection for Contrastive Decoding in Large Language Models](https://arxiv.org/html/2607.23067v1) | 2026-07-28 | DoLa按输出分歧挑层→attentionJSD/entropy择层→可核另一局部contrastivesignal，但不得据TruthfulQA认证普遍事实性。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Through the Bottleneck: How Multi-head Latent Attention Separates Content from Position in Language Models](https://arxiv.org/pdf/2607.23054v1) | 2026-07-28 | 只按MLA压缩率理解cKV→114M上identity/positionprobe与disruption对照→cachebottleneck是否重排信息，不将可解码性/单模型头分布升格普遍机制。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Similarity Is Not Logic: Factored Inference for Dual-Encoder Vision-Language Models](https://arxiv.org/html/2607.23052v1) | 2026-07-28 | dualencoder相似度平均概念不能执行and/not→frozenconceptscore与外部logicexecution分责→表示能测到操作符不等ranking执行约束。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [The Entropic Bound for Transformers: Why Static Rank Fails and Attention-Native Rank Recovers](https://arxiv.org/html/2607.23050v1) | 2026-07-28 | 静态rank当taskcapacity迁到inputconditionedattention失败→interpolation定位及attentionnativerank→理论capacity须绑定函数类和可识别性。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [MixQuant: Adaptive Mixed-Precision Quantization for Large Language Models](https://arxiv.org/html/2607.23047v1) | 2026-07-28 | 固定独立layersensitivity不能跨budget/上游量化状态→随机upstream边际化+allocatorproducedplans校准→allocation与校准的状态分布须相配。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Verbalized Particle Posterior: Bayesian Inference over Natural Language Hypotheses](https://arxiv.org/html/2607.22961v1) | 2026-07-28 | 单prompt假设对优化run不稳定且无不确定性→语言假设particles/MH或SMC/modelaveraging→可核posterior解释成立条件，不由Bayesian命名授精确采样。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Hidden Boundary Motion in Transformer Optimization: Function-Space Orthogonalization of Affine Weight and Bias Updates](https://arxiv.org/html/2607.22927v1) | 2026-07-28 | affine W/b分tensor不等分function→非零inputmean引ΔWμ隐biasmotion/centered补偿→单seed改善与严重biasdrift并存，先保诊断不授通用optimizer。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Frustratingly Simple Black-Box Adaptation of Language Models via Logit Bias](https://arxiv.org/html/2607.22837v1) | 2026-07-28 | 黑盒API无梯度难适配→固定logitbias的prefixdependent近似条件/rolloutIPestimator→最小访问适配须保可观察tokenprob与奖励及近似误差。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [LEX-EC: A Lexical Evidence-Channel Audit Framework for Zero-Shot LLM Personality Classification in Black-Box Settings](https://arxiv.org/html/2607.24435v1) | 2026-07-28 | 配对marginal、itemagreement与lexicalretention，限定κ改善与实际证据信号的关系。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限retention/marginal audit，不采用未定位的被更正数字。 |
| [Keep It InMind: Benchmarking the Implicit-Association Blind Spot in Agent Memory](https://arxiv.org/html/2607.24368v1) | 2026-07-28 | query与所需memory未必相似→stored/bridgeknowledge/surfacing三pairedcontrols→区分记忆存在、模型知道桥接事实与检索接口失效。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Gubernaut: A Deterministic Homeostatic Controller for Affect-Regulated LLM Agents, Validated Across Independent Model Families](https://arxiv.org/html/2607.24339v1) | 2026-07-28 | sustained压力下行为propensity不稳→numerictelemetry homeostatic controller与文本arbiter分责→无tokenmeta不等上游telemetry/arbiter无注入，须按局部protocol核。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Self-Authored Verification Is Unreliable in Heuristic Self-Improving Agents](https://arxiv.org/html/2607.24300v1) | 2026-07-28 | 自改policy兼自写test可共谋高分→sealedexogenous incumbentaccept/reject及全状态回退→self-verification之外需不可自改的部署验收信号。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [From Proprietary to Open-Source: Bridging the Distribution Gap via Multi-Agent Protocol Distillation in Agentic Search](https://arxiv.org/html/2607.24280v1) | 2026-07-28 | teacher隐藏logit/异tokenizer难蒸馏→structuredstyle-normalizedprotocol只给privilegedstudentbranch→dense distill与RL如何避免rawtrajectory风格漂移。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [A New Role for Relevance: Guiding Corpus Interaction in Agentic Search](https://arxiv.org/html/2607.24223v1) | 2026-07-28 | DCI只grep内容不利用relevance次序→文档遍历/段落入口/匹配重排三层prior→交互检索的earlytermination收益须包含scoring成本。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Falsifiable Commitment Planning for Self-Correcting Web Agents](https://arxiv.org/html/2607.24167v1) | 2026-07-28 | 计划局部合理仍可违总约束→confirm/falsify evidence FCU与前后检查/最小scope修复→需可反驳承诺，不把自然语言plan当validstate。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Do Current Retrievers Cover All the Evidence? A Controlled Study of Conjunctive Cross-Page Retrieval](https://arxiv.org/html/2607.24165v1) | 2026-07-28 | 找到某gold不等多条件证据齐→allconditiongold/subsetqrel complete-first控制→retrieval/reranking要验conjunctivecoverage而非单doc相关度。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Agent-UCT: Upper Confidence Bounds Applied to Trees for Cost-Aware Agentic Workflow Optimization](https://arxiv.org/html/2607.24162v1) | 2026-07-28 | workflow重复prefix改变evaluationcost→cold-costprior引UCT而backuprawquality→cost-awaresearch须保缓存成立条件与fixedreward理论域。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Grading the Narrators: An Isnād–Rijāl Framework for Claim-Level Provenance in Multi-Agent Knowledge Systems](https://arxiv.org/html/2607.24117v1) | 2026-07-28 | trace有路径不等每次transmitter可靠→perdomainchaingrade/typedaggregation/contentcritic独立路由→局部provenance设计与失败graderecovery需分账，不因文化类比本身准入。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Scaling GUI Agents with Visual State Transitions](https://arxiv.org/html/2607.24112v1) | 2026-07-28 | GUI轨迹监督不显式学状态变化→instruction前jointforward/inversedynamicsSTP→动作表示预训练与下游taskfinetune分责及数据预算控制。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [MemChain: Learning Interpretable Memory Traces for Memory-Augmented LLM Agents](https://arxiv.org/html/2607.24097v1) | 2026-07-28 | retrievedmemory直接当answercontext易冗余/冲突→trainable计划/groundedtrace/actions mediator及TMPO→压context须核证据支持与多rollout稳定，不把trace可读当faithfulness。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Success Is Not Self-Explanatory: Auditing Success Provenance in Agent Evaluation](https://arxiv.org/html/2607.24054v1) | 2026-07-28 | answercorrect看不出成功来源→CLEAN/GOLD/SHAM同结构错值substitution→区分目标暴露与依赖正确值，不以probe失效授无目标获取。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Moral Hazard in Multi-Agent Language Models](https://arxiv.org/html/2607.23982v1) | 2026-07-28 | team成功可由query揭示或ranklabelshortcut同达→hiddenstate twins/totalactionreplay CREDIT→optimization需核causalcontribution而非query频率/总分。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [EviBack: Search-Agent Reinforcement Learning via Evidence-Constrained Teacher Backoff](https://arxiv.org/html/2607.23955v1) | 2026-07-28 | allzeroRAGrollout无GRPO相对信号→evidence-first Teacherbackoff与answerrefine拆任务→referenceanswer不能反改证据充足性，actorreward仍可验证。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [MemTX: Transactional Belief Commit for Stateful Agent Memory](https://arxiv.org/html/2607.23929v1) | 2026-07-28 | sharedmemorywrite立即变actionpremise→snapshotstage/validatecommit/actiongate/typedcascaderepair→commit与belieftruth分责；安全invariant及boundedstate验证域需定点深入。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [A Comparative Study of MCP and A2A for Inter-Agent Coordination in LLM-Based Systems](https://arxiv.org/html/2607.23884v1) | 2026-07-28 | MCP/A2A只按功能表比较不足→同task实现比较state/lifecycle归协议或application→保轻量/状态语义费用，不授协议普遍优越。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [TriShieldRAG: A Three-Ring Defense-in-Depth Framework Against Knowledge Corruption in Retrieval-Augmented Generation](https://arxiv.org/html/2607.23838v1) | 2026-07-28 | 单层poisoningdefense失败→ingest/retrieval/consensus三层组合与安全阈值命题→当前具名v2已纠正中央安全收益/Prop1；深入受影响域，不沿用v1保证或称wholepaperwithdraw。；2 + 2 + 2 = 6 | 争议 | 暂缓：v1安全headline被后续具名反证影响，详见§4。 |
| [E-Bench: Benchmarking Multi-Step Tool-Use Agents in Real-World Product Scenarios](https://arxiv.org/html/2607.23722v1) | 2026-07-28 | API成功不等长程statechange正确→syntheticenv/task分离、generator-solver信息与toolgap、dbdiff→可控评价须核finalstate和重复稳定，不据新323task数量准入。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Offline-Online Curriculum RL for Multimodal Reasoning](https://arxiv.org/html/2607.23700v1) | 2026-07-28 | 正答可能中间错/静态stepsupervision冗余→offline多rollout criticalstep估计/online截链补步curriculum→reward与步骤重要性/faithfulness分开验。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |
| [Where Is the Cost of Third-Party API Routers in Agentic Software Development?](https://arxiv.org/html/2607.23624v1) | 2026-07-28 | highautonomyagent信任router输出→L1～L4路由侧干预与same任务防御比较→权限通过不等provider输出完整性，安全实际变化受影响域深入。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定局部机制/条件与评价，不由本篇受控recipe升级通用机制保证；详见§4。 |

| [OpenAI / Hugging Face security incident — Jul28 Update](https://openai.com/index/hugging-face-model-evaluation-security-incident/) | 2026-07-28 | 旧Jul22同家族的重要修订：隔离评测仍经package-cache proxy跨Artifactory漏洞和暴露service-account边界；不重复评分（原家族6分保留） | 深入完成 | 仅报告：Ch72既有shared artifact/cache与独立权限边界已承载，新增事件身份/账户细节不改变该机制。 |

| [Hybrid Advantage Estimation with Unified Critic for VLM Agentic Reinforcement Learning](https://arxiv.org/html/2607.23605v1) | 2026-07-28 | token与turn credit目标不一致→hybridadvantage/特定discount下unifiedcritic→多turnVLMagent需对齐两个时间尺度，不以91%单数准入。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [Are You Still the Agent I Authorized? Earned Authority under a Fixed Ceiling for Evolving Agents](https://arxiv.org/html/2607.23586v1) | 2026-07-28 | 长活agent变更state/tool后旧grant是否仍有效→transitionenvelope与immutableeffectceiling/证据只配ceiling内authority→mutation不能自行放大授权；实际安全域加深。；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [SeekJudge: A Practical Reward Framework for Reinforcement Learning in Computer-Use Agents](https://arxiv.org/html/2607.23263v1) | 2026-07-28 | GUI rulejudge会随app/intent失配→seek-analyzeloop+dense stepdistill/rolloutoverlap→judging准确率与rewardserver训练效率分验。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [False Prophets: On the Security of World Models in Agentic Systems](https://arxiv.org/html/2607.23147v1) | 2026-07-28 | agents把worldmodel预测误当执行事实→模型特有受污染预测渠道与可执行脚本模拟失配/推导危害→预测状态不应扩大执行权限；具名安全域加深，不执行恶意artifact。；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [AgentOmnia: Scaling Agentic Models for Full-Scenario Applications](https://arxiv.org/html/2607.23124v1) | 2026-07-28 | agentdata/eval/task难度轴不一致→domain×capability×difficulty共taxonomy/双向env-task synth/rollbackcurriculum→收益是否广泛及PRD自演进控制，非只按52K任务数量准入。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [SQBench: A Benchmark for Evaluating Task Delivery by Language-Model Agents in Production-Oriented Workflows](https://arxiv.org/html/2607.23123v1) | 2026-07-28 | functionalcompletion遮risk→先Completion再按独立证据risktriggers与StrictPass→交付能力须保两套判断和预设权重，不因production标签准入。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [ADAGE: A Language-Agnostic Pipeline for Analogical Reasoning Evaluation](https://arxiv.org/html/2607.23058v1) | 2026-07-28 | 翻译Englishbenchmark可能改文化推理难度→nativecuration+analogy难度设计/翻译外评价→须核相同难度/语言/文化混杂，非新增三语言即贡献。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [SymStep: Symbolic Step Verification for Logical Reasoning](https://arxiv.org/html/2607.23055v1) | 2026-07-28 | CoT累积未查constraint→atomicclaim propagator检查/MRV指导→LLM提案与符号执行分责，retained35subset不能报原1000全量97%。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [EGR: Embedding-Native Generative Retrieval with a Shared LLM](https://arxiv.org/html/2607.23038v1) | 2026-07-28 | ID量化/独立user-item encoder难演进→共享LLM jointcontrastive生成densequery/itemembedding→retrievalrepresentation/index生命周期及coldstart取舍，不把生产lift归因泛化。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [ConsistencyGate: Preventing Memory Contamination in LLM Agents via Self-Consistency Admission Control](https://arxiv.org/html/2607.22962v1) | 2026-07-28 | memory utility/recency不验写入支持→K次contextsupport均值阈值commit→检索有用不等evidencesupported，自一致性也不等真实，保implicitfact代价。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [Modeling Memory-Dependent Reliability of LLMs: A Hidden Markov Model](https://arxiv.org/html/2607.22951v1) | 2026-07-28 | sequentialsession结果被当i.i.d.可靠率→latentstate HMM与hierarchicalBayesian→依赖性如何影响uncertainty而非只aggregateaccuracy。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [Let AI Agents Translate Networks, Not Reason About Them](https://arxiv.org/html/2607.22947v1) | 2026-07-28 | freeformLLM网络推理无法验证→translateartifacts到可复用formalmodel再solver→潜在控制分责，需核是否只有旧translation+solver的领域应用，不凭network类比成立。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [Design Theater: A Benchmark for Generative UI](https://arxiv.org/html/2607.22928v1) | 2026-07-28 | rationale讲implemented不等runtime产物实现→statedreason/recognizedrequirement/actualUI三metrics→交付评价需要成品独证，非截图相似度/新概念名准入。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [Not All LLM Reasoning is Visible in the Chain-of-Thought](https://arxiv.org/html/2607.22925v1) | 2026-07-28 | CoT文本被当全部computation→无语义filler还改accuracy/hiddenmodularconstraint→可解释输出监测不能排隐态计算，须核padding/tokenidentitycontrols。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [Coordinated Networking for On-Device Agent-Augmented Real-Time Communication](https://arxiv.org/html/2607.22854v1) | 2026-07-28 | ondeviceagent contextupload与humanvideo争网络→app-guidedmulti-flow送率jointorchestrator→实际WebRTC/llama.cpp负载下quality/agentresponse分账，非一般网络类比。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [Reason-Mediated Behavioral Models for Auditing LLM Social Simulators](https://arxiv.org/html/2607.24649v1) | 2026-07-28 | socialsimulator只matchoutcome可错rationale→固定D/K/X的人类reasonstate heldoutaudit→测reasonpattern对行为预测而非编造自然causalmechanism。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [CADER: Confidence-Aware Dynamic Evidence Reasoning for Long-Video Understanding](https://arxiv.org/html/2607.24582v1) | 2026-07-28 | longvideo无差别toolloop成本高→margin earlyexit/temporal crop verification与relevance resample→高confidence不是必正确，须同质量/全费用验adaptivebranch。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [RP-OPSD: Resolution-Privileged On-Policy Self-Distillation for Multimodal Large Language Models](https://arxiv.org/html/2607.24447v1) | 2026-07-28 | 同model自蒸馏无privilegedtrace→低resolution studentrollout/原resolutionteacher→视觉信息差可供dense信号，不能把更多pixel当teacher真值。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [MAViE: A Multi-scale Adaptive Vision Encoder for Fine-grained Visual Perception and Efficient Multimodal Reasoning](https://arxiv.org/html/2607.24424v1) | 2026-07-28 | 末层丢局部/高分辨率token贵→位置gate多层融合+queryrouting/complexitybudget/distill→具体proposal可继续核；原文明说所有数为placeholder，绝不记80%裁剪/2.2pp/TTFT为实测。；2 + 2 + 1 = 5 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [Mixture-of-Thought-Tokens: Unifying Perception and Reasoning for Free-form Multimodal Grounding](https://arxiv.org/html/2607.24407v1) | 2026-07-28 | coordinate输出定位与latenttoken推理难兼顾→spatiallygroundedthoughttoken+contextadaptiveinterleave→groundingmode切换与密集视觉证据，不因新PRBench本身准入。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [TaoMate: Anchor-Guided Memory Bridging Evolving and Reference States for Real-Time Audio-Video Digital Human Generation](https://arxiv.org/html/2607.24359v1) | 2026-07-28 | boundedcache忘旧appearance/fullhistory传错→immutableanchor+fixedcapacitydynamicmemory/modalityresidualretrieval→persistentstate与stage-localdependency分责及stageparallel代价。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [FeelWorld: Visuo-Tactile World Model for Hierarchical Contact Prediction and Planning](https://arxiv.org/html/2607.24267v1) | 2026-07-28 | visualfuture可外观对但contact错→层级contact/tactilelatent/slip联合预测+contactgatedasymattention→free-space不让tactile噪声污染visualpath，planning质量另验。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |

| [Rethinking Classifier-Free Guidance in On-Policy Diffusion Distillation](https://arxiv.org/html/2607.24731v1) | 2026-07-28 | guidedvelocity相等可由positive/negative误差抵消→privilegednegative下NBA与PositiveDirectionMatching拆约束→CFG后matching不等branch知识迁移，需核同negative成立分支。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [CameraAnything: Refilming Videos with Arbitrary Camera Control](https://arxiv.org/html/2607.24591v1) | 2026-07-28 | intrinsics/extrinsics及resolution影响混耦→targetlatent上rayinjection+resolutionaware3DRoPE/orthogonaltraining→camera控制不只是换视角，需核生成质量/控制解耦。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [The Visual Bottleneck: Sparse-Frame Adaptation of MLLMs for Joint Spatial-Temporal Video Grounding](https://arxiv.org/html/2607.24570v1) | 2026-07-28 | densepretrain稀帧部署时误追大LM→matchedsparseframe adaptation显示后ViTlayers比LMtune有效→边界标注可用sampling与真实推理可用条件分开。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [EgoPlay: Event-Triggered Video Editing for Egocentric Streams](https://arxiv.org/html/2607.24560v1) | 2026-07-28 | streamedit不应提前生效→jointtriggerrecognition/pre-eventpreserve/negativeprompt及causalchunkvariant→可见事件commit与编辑成功须分验。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [FlowCTS: On-policy Continuous Trajectory Supervision of Flow Models](https://arxiv.org/html/2607.24522v1) | 2026-07-28 | flowOPD辅助SDEkernel时间监督可错配→samevisitedstate后续trajectory匹配/weightedvelocitybound→增加supervisionstep有信息与优化难度取舍。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [𝜏: Learning Touch-Augmented Vision-Language-Action Models from Future Visual Supervision](https://arxiv.org/html/2607.24485v1) | 2026-07-28 | tactile即时/低维信号难接VLA→actionconditioned tactilelatent由futurevisual监督→跨模态预测目标训练期与部署分责，不能把futuretruth当可观测。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [PAC-DP: PAC-Bayesian Diffusion Policy Learning](https://arxiv.org/html/2607.24296v1) | 2026-07-28 | denoisingloss不控制finitedata generalization→BayesianDP/PACBayes posteriorpriorKL目标→界需核prior、boundedloss与推理model而非仅加KL获证书。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [FilmBench: A Film-Grade Benchmark for Cinematic Video Generation](https://arxiv.org/html/2607.24241v1) | 2026-07-28 | 通用clipmetric不测multi-shotcinematiccraft→professionalreference/shotlists/分维FilmOps与humanrankvalidation→需分modelrank与perclipjudge/真实质量盲区，不因电影域和新taxonomy准入。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [DeVA: Decoupled Video-Action Model with physical guidance for robot policy learning](https://arxiv.org/html/2607.24159v1) | 2026-07-28 | unifiedvideoaction难优化/单层迁移不足→decoupledexperts多层transfer+affordance/depth监督→视动态特征对policy的归因与额外训练标签费用分验。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [Sol-Attn: Accelerating Video Generation Inference via On-the-Fly Attention Sparsification](https://arxiv.org/html/2607.24027v1) | 2026-07-28 | proxy-map物化/topk费用高且dropblocks丢贡献→online thresholding共softmaxpass/复用discardedproxy做近似补偿→selector与遗漏块误差要同计，不因2.1/2.3×广告准入。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [AptAvatar: Fast and Vivid Long-Form Audio-Driven Video Generation for Production-Ready Avatars](https://arxiv.org/html/2607.24013v1) | 2026-07-28 | 2stepstudent难追multistepteacher/historybias→4stepbridgeendpointanchor+旧checkpoint historyreplay→anchor是否可达、NFEs/训练与长时质量分账。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [FutureRTC: Real-Time Robot Execution with Anticipatory-Conditioned Action Chunking](https://arxiv.org/html/2607.24008v1) | 2026-07-28 | 异步VLA下一chunk依旧observation→executiontime proprioception修正/视觉motiontransport预测+policyconsistency→预测context不等真执行状态，lag/errorfallback需核。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [LeapBot-WA: World-Anchor Action Models via Predictive Latent Alignments](https://arxiv.org/html/2607.23969v1) | 2026-07-28 | 像素重建抢actioncapacity/latent非Gaussian难diffuse→ISAE重塑latent+trainingprivilegedanchorbranch推理剪除→teacher特征分布与真实无新增推理费分别核。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [TimePLE: Rethinking Temporal Representation for Video Temporal Grounding](https://arxiv.org/html/2607.23951v1) | 2026-07-28 | 独立endpoint不保span合法/时长关系→position-duration有效区间jointdistribution+latentTIMESPAN→support约束、correction与连续边界解码分责。；2 + 1 + 3 = 6 | 深入完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [Joint Flow Matching for Generator-Consistent Classification](https://arxiv.org/html/2607.23946v1) | 2026-07-28 | generative/discriminative各模型不一致→image/label相反流向的jointflow两种conditional→同joint不自动校准/真实conditional一致，需核假设。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [Manifold-Constrained Noise Optimization for Diverse Diffusion Sampling](https://arxiv.org/html/2607.23937v1) | 2026-07-28 | initialnoise欧式优化破prior并需qualityweight→lowfreqaffinesphere/Riemannian更新保norm与highfreq→Gaussianlikelihood相等不等重新采样law或quality保证。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [OmniCache: Multidimensional Hierarchical Feature Caching for Diffusion Models](https://arxiv.org/html/2607.23844v1) | 2026-07-28 | 多维feature重复与temporal/spatialidentity失配→positionconsistent token/frame/block/layercachehierarchy→需核新增实际reuse边界而非旧cache术语组合。；2 + 2 + 1 = 5 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [OmniVAE: An Audio-Video VAE with Cross-Modal Alignment for Joint Generation](https://arxiv.org/pdf/2607.23855v1) | 2026-07-28 | 分训audio/videoVAE latent下游同步难→segmentcontrastive+各modalitysemanticdistill→reconstruction与downstreamlearnability不同目标，需matchedbackbonecost核。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体机制/评价条件与反侧见§4，不由局部recipe升级通用保证。 |
| [Memory for Attention: Language-Conditioned Re-Perception with a Vision–Language–Motion Map](https://arxiv.org/html/2607.23797v1) | 2026-07-28 | 持久map提高planning objective不等闭环navigation→改为按changehistory/recency与语言relevance分配re-perception预算→memory效用须绑定实际consumer与volatility/calibratedprior。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [A Few Words Go a Long Way: Language Guided Robot Policy Synthesis](https://arxiv.org/html/2607.23784v1) | 2026-07-28 | 黑盒纠错难定位→执行trace将human语言反馈落到模块program并蒸馏skill→需核可编辑边界/实际transfer与额外人力，不因program+LLM组合直接成立。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [N0-TWAM: Scaling Tactile-Native World Action Model for Contact-Rich Manipulation](https://arxiv.org/html/2607.23783v1) | 2026-07-28 | 即时touch难支持多阶段futurecontact→统一force token/触觉事件staging与宽video瘦action/tactile MoT→预测、执行推进和实时费分责。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [N0-VTLA: Scaling Vision–Tactile–Language–Action Model with Latent Tactile Tokens](https://arxiv.org/html/2607.23782v1) | 2026-07-28 | 接touch不等离线持续改善→分阶段latentpathway+ALTER固定部署数据relativeevent/progress binaryadvantage→核标签非GT因果/部署可见与额外信号。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [Action from Adjacent Set in Physical Space Outperforms the Best Prediction in World Models](https://arxiv.org/html/2607.23602v1) | 2026-07-28 | 扩proposal池mincost可放大低尾预测错选→early-action邻域低cost集合聚合/anchor→需核局部feasibility条件和重构不保可行的反侧。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [Real-Time Human-Centric World Modeling for Upper-Body Human-Object Interaction](https://arxiv.org/html/2607.23517v1) | 2026-07-28 | 连续人体运动难表达离散接触→multiscale隐式人体state+languageencoded有限interaction状态+render监督→显式状态命令不等openendedphysicsreasoning，实时distill成本须核。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [MemVLN: Episodic and Procedural Memory for Vision-and-Language Navigation](https://arxiv.org/html/2607.23504v1) | 2026-07-28 | 历史视觉token与ARaction延迟冲突→pyramidal episodicresolution+atomic midlevel actionvocab→历史压缩与动作factorization各自质量/延迟边界。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [Learning Sampling Parameters for Diffusion Models](https://arxiv.org/html/2607.23488v1) | 2026-07-28 | 固定sampling参数忽视prompt/time→LLM输出prompt-conditioned timestep schedules以preference/VLMreward训练→sampling policy成本与judge偏好泛化需同计。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [VIPER: Visual In-Context Physics Reasoning for Physically Plausible Video Generation](https://arxiv.org/html/2607.23472v1) | 2026-07-28 | text不能充分指定连续material/contact→MLLM从referencevideo提physics cues+分层训练video generator→reference运动与外观copy/真实物理效度分开。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [UltraViT: Latency-Optimized On-device Vision Encoder for Large Vision-Language Models](https://arxiv.org/html/2607.23373v1) | 2026-07-28 | 边端只减tokens/LM不管encoder真实latency→宏块异质mixers+pyramid及dense/LLM两stagegenerativepretrain→实际device延迟与VLM质量而非FLOPs决定设计。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [Codebook Capacity Governs Perceptual Quality Across Resolutions in Hierarchical Discrete Video Compression](https://arxiv.org/html/2607.23366v1) | 2026-07-28 | resolution变化常需RD重调→12受控MSVQVAE点观察K/resolution不同LPIPS敏感度→不显著β非分辨率无影响，tokenizer容量与码率条件需核。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [The Gate Always Closes: On Injecting Auxiliary Signals into Frozen Vision-Language Models](https://arxiv.org/html/2607.23335v1) | 2026-07-28 | gate数值/attentionmass不证明auxsignal被用→冻结VLM多路径gate关闭/behaviorablation及normcontrol→训练utility、gradient与实际consumer影响须拆。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [WaveZip: Wavelet-Driven Space-Time Decoupling for Video Token Condensation](https://arxiv.org/html/2607.23265v1) | 2026-07-28 | spatialonlyprune/merge混结构语义→时域1DDWT预算+空间2DDWT querysaliency重建→频域信号不等可无损保任务信息，selector费需核。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [From Score Learning to Discretized Sampling: An End-to-End Generalization Analysis of Diffusion Models](https://arxiv.org/html/2607.23226v1) | 2026-07-28 | oracle-score采样界忽略finitelearning→ResNet型离散scorelearning到terminalTV四误差分解→训练样本/时网格/optim gap共同条件，非普适samplequality证书。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [CachedSearch: Training-Free Cached Exploration for Test-Time Search in Video Diffusion](https://arxiv.org/html/2607.23159v1) | 2026-07-28 | rolloutcache近lossless不保best-of-N排序→cached exploration后仅winner fullregen→rankfidelity/near-tie与同budget真实quality须核，不称所有verifier安全。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [The Curse of Precision: A Data Scaling Law for High-Precision Robotic Manipulation](https://arxiv.org/html/2607.23108v1) | 2026-07-28 | 模仿data扩大能否达到精度极限→受控任务logN与1/(P-c)拟合且camera/expert改变c→经验限界非物理常数，系统配置与数据需求联动。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [WCM: World-Cognition Model for Generalizable Human–Robot Interaction](https://arxiv.org/html/2607.22999v1) | 2026-07-28 | 人机交互机器人只instructionexecution→SLAK异步reason/dialogue/control与human teaching转CoT→并发实际状态交接/heldout教学费用须核，不因四层命名准入。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [MEMENTO: Memory-Guided Memetic Code-as-Policy Evolution](https://arxiv.org/html/2607.22832v1) | 2026-07-28 | 独立program变异缺连续局部改进→先evolve rollout evaluator、singleelite memoryhillclimb/macromutation/crossover分工→evaluator利用与泛化、simreal和搜索全费需核。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [Spatial-IQ: Deconstructing Spatial Intelligence via Hierarchical Capability Tests](https://arxiv.org/html/2607.22864v1) | 2026-07-28 | count正确不证明空间子能力链→层次subtasks/不同outputformat诊断chaininconsistency及训练→需核人为hierarchy非必需计算路径、80K生成与实际评估分母。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [Do Coverage and Mutation Scores of LLM-Generated Test Suites Correlate with Their Effectiveness? (Replicability Study)](https://arxiv.org/html/2607.22880v1) | 2026-07-28 | coverage/mutation与bugfinding的proxy关系沿人类test假设→LLMtests在bugfree/buggy输入两条件不同且控制suitesize→评价proxy有效域可改变，非单纯复现排行榜。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [Evaluating and Mitigating the Misguidance Effect of Buggy Code in LLM-Generated Unit Tests](https://arxiv.org/html/2607.22883v1) | 2026-07-28 | buggycode让test复述错误→错误assertion/有效找bug双指标与specdocstring替输入→需核spec来源同错误继承、modelinternal证据不等因果。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [AssumptionMiner: Extracting, Tracing, and Revising Implicit Assumptions in LLM Code Generation](https://arxiv.org/html/2607.22898v1) | 2026-07-28 | tests通过不等开发意图→explicitassumptionartifact/AST依赖定位/定点regen→需核cascade影响而非只减少editedlines。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [Controlling Embedding Spaces with Text-Conditioned Transformations](https://arxiv.org/html/2607.22919v1) | 2026-07-28 | CLIP单向量主语义压属性→textconditionedaffine映射对齐冻结latent/index→不重编码条件与multiattribute检索质量/实际费需核。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [SAGE: Safety-First Defense-in-Depth Guardrails for Verified Lifecycle Control of High-Impact Generative AI](https://arxiv.org/html/2607.22926v1) | 2026-07-28 | 只promptfilter不管release授权→signedmanifest/riskadmissibility/三值monitor与authorizationcut→安全具名域深入，形式assumptions与840/794/449/375证据分母分开。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [Beyond Exact Match: How Evaluation Methodology Dominates Model Choice in LLM-Based Product Attribute Extraction](https://arxiv.org/html/2607.22949v1) | 2026-07-28 | extraction榜分常直接比模型→matched exact/fuzzy/labelnoise因子分解→需核23×variance只该设计、23.2%noise gold依据非“LLM不同就gold错”。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [When Does Few-Shot Prompting Help? A Systematic Empirical Study of Shot-Count Effects Across Model Scale, Architecture, and Output Parsing Robustness](https://arxiv.org/html/2607.22969v1) | 2026-07-28 | 多shot效益默认单调/规模可预示→同200AGNews×6shots发现parser对70B榜分污染并修→具名纠错深入受影响scorer，不以206%宣传替真实分母。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [OmniMate: Open-Ended Real-Time Streaming Audio-Visual Generation for Interactive Avatars](https://arxiv.org/html/2607.23023v1) | 2026-07-28 | streaming不知道结束/身份漂移→perchunkprogress controller+listening切换/多referenceAV身份→需核训练length/stop与真实低延迟，不回灌Jul29 v2。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [Structured Redundancy Modeling for Efficient Visual Token Pruning in High-Resolution MLLMs](https://arxiv.org/html/2607.23046v1) | 2026-07-28 | subsetpruner串行选择费吞掉FLOPs收益→ridgeleverage协方差冗余+parallel方向mask→真实selector与E2E/精度预算需同核。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [In-Context Learning as Implicit Policy Gradient](https://arxiv.org/html/2607.23153v1) | 2026-07-28 | scoreICL改善被说implicitRL→特定attentionweight构造rewardweightedhiddenupdate/有界分布shift→存在性/简化域与预训模型实测correlation分开。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [A Reconstruction-Based Framework for Caption Evaluation Beyond Reference Captions](https://arxiv.org/html/2607.23235v1) | 2026-07-28 | referencecaption有annotator偏差→caption重建后downstreamtask语义等价与CTTDproxy→非像素重建/原任务真值，需核generator/evaluatordependent盲区。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [What CLIP Knows but Cannot Say: Recovering Negation from Frozen Intermediate Features](https://arxiv.org/html/2607.23271v1) | 2026-07-28 | CLIP最终negationcollapse不代表中层没信息→peakintercept correctionvector+boundedscoreoffset→embedding与discriminative接口/冻结主干与额外5.2M费用分责。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [Joint Optimization for Greedy Longest-match Tokenization](https://arxiv.org/html/2607.23362v1) | 2026-07-28 | BPE训练不优化WordPiece greedylongestdecode→ILP greedyconsistency/LP近整数及按需扩分割→nearoptimal仅训练scope compression不是LLM最优。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [On the Impossibility of Unbiased and Length-Invariant Policy Optimization with Outcome Rewards](https://arxiv.org/html/2607.23364v1) | 2026-07-28 | 去lengthnormalization被统称unbiased→outcomereward下unbiased/每trajectory长度不变两目标不兼得→具名DrGRPO纠错域核假设，不扩旧paper全proof。；2 + 1 + 3 = 6 | 争议 | 暂缓：中心命题矛盾/必要推导缺口见§4，不正面采用或写Books。 |
| [Confidently Wrong: Exception Chain Collapse in Frontier LLM Rule Evaluation](https://arxiv.org/html/2607.23386v1) | 2026-07-28 | 固定alias能力可静默漂移/exceptionchain错→LLMauthor spec与SMTexecution分离→deterministic只是已编spec，不授法律真值/全frontier失效。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [Two Regimes of Chain-of-Thought Unfaithfulness: Behavioral Detection Fails Where Models Are Wrong](https://arxiv.org/html/2607.23458v1) | 2026-07-28 | faithfulnessmetric全体AUROC遮错误答案域→correctness分层/stepremoval反向及label文档数据纠错→具名纠错必要，不用oracle正确性作可部署detector。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：局部机制/评价条件及反侧见§4，不由本recipe升级通用保证。 |
| [The Cost of Knowing: A Resource-Aware Protocol for Benchmarking Hallucination Beyond Static Leaderboards](https://arxiv.org/html/2607.24063v1) | 2026-07-28 | factuality榜忽略compute→factuality减normalizedcost的competitiveprotocol/weight敏感→rank反转受scalarization/计价约束，不是无权重更优。；2 + 1 + 2 = 5 | 争议 | 暂缓：中心命题矛盾/必要推导缺口见§4，不正面采用或写Books。 |
| [Novel Claim or Déjà Vu? Rethinking “Contamination-Free” Dynamic Evaluation for Multimodal Automated Fact-Checking](https://arxiv.org/html/2607.23514v1) | 2026-07-28 | postcutoff claim被当无污染→新claim仍可由旧knowledge组合验证/controlledevaluation→需核potentialcontamination非训练记忆直接证明、rankinflation限定。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [Auditing Alignment Controllability in LLMs via Political Axes](https://arxiv.org/html/2607.23519v1) | 2026-07-28 | 一个politicalrestingpoint被当稳定alignment→persona多replicate dispersion/饱和与baseline位移几何→prompt可控不等真实政治立场/安全可控。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [Delegation Intelligence in Deep Search: A Controllable Framework for Disentangled Capability Diagnosis](https://arxiv.org/html/2607.23524v1) | 2026-07-28 | deepsearch总accuracy混retrieval/verification/decision→documentgrounded可控toolaccess与噪声分解→不是新题库/新taxonomy本身，核操作变量真实解耦。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [Towards a Relevance Posterior in Neural Information Access](https://arxiv.org/html/2607.23561v1) | 2026-07-28 | neuralranking全算queryscore→offline documentutilityprior+onlinefusion有对照→probabilisticrelevance重命名非贡献，需核prior实际增益/泄漏与成本。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [Try Once, Then Optimal: De-Redundified Procedure Memory for Cross-Episode Exploration Amortization](https://arxiv.org/html/2607.23702v1) | 2026-07-28 | 物体hiddenstate每episode重复probe→按instance存procedure即使第一次失败/softbias允许反馈纠错→认错instance/错误memory与oracle节省分账。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [The Intruder Threshold: A Spectral Law for LoRA Fine-Tuning](https://arxiv.org/html/2607.23711v1) | 2026-07-28 | LoRA intruder只事后观察→由预训谱/update强度预测layerthreshold+normmatchedintervention→spikedmodel假设、18adapter/9840相关layer与实际forgetting归因需核。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [Outcome-Confounded Local Supervision in On-Policy Distillation](https://arxiv.org/html/2607.23731v1) | 2026-07-28 | OPD低teacherstudent divergence被当正确→crosslocalagreement/finaloutcome四象限与8seed+matchedtrainingprobes→local信号不定位不可恢复步骤，非新algorithm声明。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [WISERouter: LLM Routing with Workload Budget Constraint](https://arxiv.org/html/2607.23765v1) | 2026-07-28 | fixedquerybudget或heuristic不守workload约束→constrainedcontextbandit/offlinelogging与onlineexplore→regret/预算期望与硬约束、counterfactual loggingcoverage分开。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [How Context Attribution Handles What the Model Already Knows](https://arxiv.org/html/2607.23804v1) | 2026-07-28 | contextattribution分值被当唯一来源→IWoverlap受控provenance与source-separationfailure→未知真实训练数据/可识别性限定，非所有retrieval归因无用。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [Latent-LoRA: Compact Latent-Space Adapters with Gradient-Free Routing for Continual Learning](https://arxiv.org/html/2607.23837v1) | 2026-07-28 | continualadapterlearnedgate本身遗忘→冻结embedding GMM路由+SVD latentadapter/orthogreg→gradientfree不等不需fit/存state或task分布外可路由。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [Controllable Diversity in Normalization-Based Implicit Ensembles via Softmax-Temperature Modulation](https://arxiv.org/html/2607.23860v1) | 2026-07-28 | sharedbackboneensemble diversity固定→normonlyreplica/sigmoidscalers/temperature regularizer控制sharing→corruptioncalibration与weakOOD不可混，需查foundation联系与有限任务条件。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [DICA: Dual-Indicator Guided Contrastive Alignment in Multimodal Large Language Models](https://arxiv.org/html/2607.23944v1) | 2026-07-28 | attentiondrift同一干预→entropy/imagecorrelation两sensor分触发contrastivepath→sensor不是truth/因果grounding，触发费与误报需核。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [SyRuP: Enhancing System-Prompt Following via Reward-Guided Prediction in LLM Decoding](https://arxiv.org/html/2607.23991v1) | 2026-07-28 | implicit systemprompt遵从难控→separatesystemmemorycrossattentionrewardhead+topktoken learned/contrastivelogit→受控偏好训练与baseLM冻不等零训练/安全强制。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [Disentangling Semantic Attention from Structural Bias in the Attention Manifold](https://arxiv.org/html/2607.24017v1) | 2026-07-28 | visualsink逐token移权忽视结构bias→全局structuralpurification+saliencyredistribution→真实attention操作/质量对照，非“authenticgrounding”因果证书。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [A Motion-Aware Vector Quantization Framework with Centroid Reuse for Efficient VLA Inference](https://arxiv.org/html/2607.24148v1) | 2026-07-28 | VLA量化静态不看motion→motionawareprecision+spatiotemporal centroidreuse GEMM专用accelerator→真实芯片vs仿真/精度/动作成功与A100对比条件。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [UniGen-AR: Unifying Visual Generation with Auto-Regressive Modeling](https://arxiv.org/html/2607.24157v1) | 2026-07-28 | UVG迭代采样费高→MLLM conditioning→VAR多imagevaluedtask/codebook容量直接ablation→不以组合/15tasks准入，需核质量latencybudget与tokenizer瓶颈。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [Where Quality Breaks in Compressed Short-Text Generation: Staged Bottleneck Localization](https://arxiv.org/html/2607.24176v1) | 2026-07-28 | latent生成差不知codec或generator→64→16 TinyStories stagedreconstruction/MDLM/sharedscorer诊断→geometryproxy好不等decodedquality，不能外推所有latenttext。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [CAGE: Cognitive Attribution Graphs for Faithful Inline Citation Generation in Long-Form Question Answering](https://arxiv.org/html/2607.24236v1) | 2026-07-28 | relateddocument citation不证claim→answerunit-supportsubgraph先归因后生成/inductiontraining→图是proposal非truth，mapgen额外费与samejudge需核。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [DynaCalKV: Key-Value Cache Compression via Head Grouping and Adaptive Rank Allocation](https://arxiv.org/html/2607.24331v1) | 2026-07-28 | fixedheadgroup不看K/V差异→CKA动态keygroup/adaptiverank+value离线calib→MHA有效域/GQA长窗需保守，rankselector与全cache费分开。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [Beyond Aggregate Risk: Role-Stratified Conformal Risk Control for LLM Tool Calls](https://arxiv.org/html/2607.24343v1) | 2026-07-28 | wholecall risk可稀释稀有高风险argument→persemantic-role conformalbudget/rarestpooling→具名安全域深核exchangeability/sample资格与driftrecalibration，不授任意攻击保证。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [When LLM Defenses Backfire: Characterizing Safety, Performance, and Cost Trade-offs](https://arxiv.org/html/2607.24392v1) | 2026-07-28 | jailbreak defense只报安全→操作策略下性能/良性overrefusal/成本联测→受控对照与权衡条件，不把defenses全体无效或皆tradeoff定律。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [Context Is King: How In-Context Specification Shapes the Geometry of Concepts](https://arxiv.org/html/2607.24425v1) | 2026-07-28 | concept几何被当固定storedshape→相同token受context变cycle/tree及activationpatch successor→实际使用不证从零构建/知识正确，大smallcapacity边界需核。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [What do Reward Models Memorize?](https://arxiv.org/pdf/2607.24484v1) | 2026-07-28 | preferenceRM accuracy不见记忆分配→counterfactualmemorization定位easypair/modelID/usersamplingshortcut→受控训练数据证据而非所有RM无context能力。；2 + 1 + 3 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [DecoupleMix: Decoupled Ratio Search and Convex Allocation for Scalable VLM Data Recipes](https://arxiv.org/html/2607.24516v1) | 2026-07-28 | VLM data ratio手工混不清→interclass单变量search/intraclassqualitydifficulty+convexdiversity→proxytransfer/额外80Bbudget与真实可归因性需核。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [Locks: Page-Local Compact Key Summaries for Efficient Long-Context Decoding](https://arxiv.org/html/2607.24555v1) | 2026-07-28 | globalbasis漏page特有key方向→pagelocalranksummary+LSEmassselector少读KV→全KV仍存，不把selector4～10%当总cache省90%，v1真实kernel范围需核。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |
| [Evidence Attribution in Visual Document Understanding without Coordinates or Region Labels](https://arxiv.org/html/2607.24651v1) | 2026-07-28 | answer正确但coordinate attribution错→quote-and-retrieve接口+goldanswer/cropjudge GRPO不需regionlabel→quote/regionretriever决定支持边界，不冒无监督/真实faithfulness保证。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本recipe及评价范围的机制/代价/反侧见§4，不变更长期Books。 |

## 4. 证据与知识整合

### [Do Models Fake Alignment Without Clear Consequences?](https://arxiv.org/html/2607.24758v1)

Exact v1 在 15 个模型、一个企业网络访问情景中观察到 9 个模型存在显著 evaluation/deployment compliance gap，其中 5 个在移除显式部署后果后仍保留差异。它证明“没有显式后果就不会出现评测条件行为”不成立，但不能证明模型具有统一动机或任意 benchmark 都失效。Ch66 已把 evaluation-awareness 拆为 representation、verbalization、causal control 与真实 deployment slice，并要求 paired traces，因此无需重复新增。

### [CaRE Compute-aware Remasking Evaluation Protocol for Masked Diffusion Language Models](https://arxiv.org/html/2607.24763v1)

七种 remasking、两个模型、四个随机性设置和三个 step budget 的 matched comparison 显示，temperature 可主导 MAUVE 方差，按实际 NFE 对齐还会翻转部分策略排名。证据不证明某个 remasking 策略跨模型最优，也不覆盖所有 diffusion sampler；长期增量是 EvalSpec 必须记录实际函数调用数、temperature/随机性、指标集合与预算，而不是把名义 step 当成等 compute。该增量已写入 Ch66。

### [SpecPrefetch: Parameter-Efficient Expert Prefetching for Sparse MoE Foundation Models](https://arxiv.org/html/2607.24787v1)

共享轻量 predictor 只提出下一层 expert transfer，冻结的 native router 仍拥有执行选择；因此错误预测造成 cache/bandwidth 浪费，不改变最终 expert 语义。作者在两类视觉 MoE 与 Snapdragon 设备上报告收益，但没有证明跨模型、链路和并发通用。Ch54 已要求 prefetch 是可取消 hint、miss 回退 demand load，并把 cache 与带宽约束纳入调度，判已有覆盖。

### [Early Detection of Distributed Backdoors in Multi-Agent LLM Systems: A Characterization Study](https://arxiv.org/html/2607.24893v1)

论文构造了由多个 Agent 分散持有、run 后才重组的 payload，说明每步安全检查缺少跨节点状态；可工作的 detector 又部分依赖长度和 entropy 等可移除表面线索。有限五模型、两任务域不能给出生产检出率。Ch72 已把 source、delegation、memory write 与 irreversible sink 串成 provenance flow，并把 semantic taint 限制为 sensor，完整承载该边界。

### [Mage-VL: An Efficient Codec-Native Streaming Multimodal Foundation Model](https://arxiv.org/html/2607.24904v1)

方法直接消费 codec 的 I/P frame、motion vector 与 residual energy 来选择动态 patch，并用轻量 event gate 决定何时唤醒主 decoder。作者 token/速度结果绑定其 codec、模型和硬件，不能从 75% visual-token reduction 推出等比例端到端收益。Ch23 已把 codec/GOP/motion/residual 与 tokenizer 共同纳入 representation identity，并保留 dense-frame fallback。

### [Stable FP4 Training via Transposition-Invariant Block Quantization](https://arxiv.org/html/2607.24953v1)

Exact v1 的核心不是“FP4 更低比特”，而是同一个权重或梯度在 forward/backward 转置后不能得到不同 block partition 与 scale state；论文通过二维 block scale、scale 处理和 rounding 约束缓解该不一致。作者训练轨迹不能证明所有模型、optimizer 与原生硬件稳定。Ch28 已将 transposition-invariant identity 写成明确 correctness contract，并保留 FP8/BF16 回退。

### [Conformal Cascade: Distribution-Free Accuracy Guarantees for Multi-Tier LLM Inference](https://arxiv.org/html/2607.25018v1)

方法以 held-out calibration 得到 prediction set，集合坍缩为单答案时小模型提交，否则 defer；有限样本 marginal coverage 与 tier 数共同定义保证。论文明确开放式生成仍需 answer clustering，selection-preservation 也不是由 marginal coverage 自动推出。Ch56 已在 prediction-set commit/defer 路线中写明这些假设和成本，判已有覆盖；现有 Books trace 的 Daily 日期误写为 07-28，应由共享 owner 校正为 07-29。

### [Similar Models Learn Differently: Final-Window Pretraining Shapes Post-Training Beyond SFT](https://arxiv.org/html/2607.25063v1)

六个分支只改变最后 500M pretraining tokens，SFT 后行为接近，却在相同 DPO/RLVR 更新下到达不同安全端点；这支持 checkpoint 适用性包含 ordered data-window lineage 与 downstream update response。它不证明任意最后窗口或所有模型都有同样效应。Ch28 已承载该 artifact identity，现有 trace 的 Daily 日期需从 07-28 校正为 07-29。

### [Addressable Recall Compaction for Long Context-Window Control in AI Agents](https://arxiv.org/html/2607.25066v1)

ARC 让归档拥有完整 tool observation，active context 只持有稳定 ID/citation，Agent 按 ID 回读而无需重执行工具。作者在两个 Qwen3 context 配置与有限 benchmark 上支持 retention/cost 改善，不证明 ID 永久有效、归档可信或开放工作流无污染。Ch75 已明确 working set、retrieval handle、pin state 与 backing-store authority 分层，Ch77 负责归档 provenance，判已有覆盖。

### [When Do Agent Loops Mistake Stagnation for Progress? Self-Evaluation Bias and Externally Grounded Verification in Long-Running Autonomous LLM Agent Loops](https://arxiv.org/pdf/2607.25152v1)

受控 testbed 固定 Agent 与工具，只替换 evaluator 的信息通道；54 个 cycle 中自报 improvement 并不能对应真实 world-state delta，而在 success 可由 artifact 内部判定的边界任务上差距消失。该证据定位的是 evaluator 是否看到权威状态，不是某个 judge 普遍无用。Ch66 已要求 completion evidence 来自环境状态与不可伪造 oracle，判已有覆盖。

### [Rethinking CD: A Reproducibility Study and Extension on the Ineffectiveness of Contrastive Decoding at Mitigating Object Hallucinations in MLLMs](https://arxiv.org/html/2607.25196v1)

复现与扩展实验表明，若 APC 使采样退化为 greedy，或 yes/no 输出分布单向偏移，POPE 等分数提升不等于视觉证据 grounding 改善；生成式与判别式数据集上的行为也不一致。LLaVA/Qwen 和有限 benchmark 不能否定所有 contrastive proposal。Ch66 需新增“先审计输出分布与 decoding equivalence，再解释 hallucination metric”的 evaluator contract，避免把格式偏移当事实性收益。

### [VisualPatchWorld: Code World Models as Latent Structured Representations for Planning](https://arxiv.org/html/2607.25236v1)

VPW 用主动 probe 选择定性 dynamics form，再从 state-action trace 拟合参数，生成可检查、可 rollout 的程序供 MPC 使用；接触丰富 pushing 的残余差距需要 engine 验证候选计划。结果不证明程序表示可覆盖开放现实动力学。Ch25 已区分 simulator、predictive model、controllable model 与真实环境，并保留模型预测加 simulator fallback，判已有覆盖。

### [SafeFlow: Semantic Information-Flow Control for Blocking Malicious Propagation in Multi-Agent Systems](https://arxiv.org/html/2607.25255v1)

SafeFlow 为 root request 和委派结果传播 structured semantic taint，在 irreversible action 前重建 workflow-level risk context。四类 benchmark 支持所测攻击下降，却不证明 taint ontology 完备或未见 payload 可检测。Ch72 已把 semantic taint、provenance、sink-time deterministic policy 与 capability isolation 分层，exact source-family trace 已存在。

### [Bridging Compute- and Data-Optimal Pretraining](https://arxiv.org/html/2607.25271v1)

论文用 token-effectiveness `η` 表达重复或改写 token 相对 fresh token 的边际价值，并发现它随模型规模、tokens-per-parameter 与扩增量变化且会饱和。14M～600M、Dolma-3 和两种扩增策略不能建立 frontier-scale 普适常数。Ch7 需把经典 compute-optimal 假设扩展为 compute/data/model 三种 regime，并明确 derived tokens 不是固定比例的新数据替代品。

### [CoSA: Accelerating Long-Context Inference via Proxy-Kernel Co-Designed Sparse Attention](https://arxiv.org/html/2607.25291v1)

KAP 在中等预算下产生有序 page 访问候选，OSK 再根据 online-softmax 统计在 kernel 内动态跳过；这改变了 sparse mask 与执行提交权的边界。作者 128K、特定模型/硬件结果不能外推任意 SLO。Ch43 已用 exact source-family marker 写入 ordered mask、kernel refinement 与 dense fallback，判已有覆盖。

### [Hybrid Analysis for Secure MCP Tool Use in LLM Agents](https://arxiv.org/html/2607.25297v1)

MTGuard 把 prompt/生成结果静态分析与工具调用、返回值和执行后状态的动态检查联结，说明单点 schema scan 看不到生命周期组合风险。摘要和 exact-v1 实验支持方法内效果，但没有证明所有 MCP server、side effect 或 artifact 都可被观测。Ch72 已要求跨参数、返回值、后续调用和 effect receipt 做 taint/provenance audit，判已有覆盖。

### [Raven: High-Recall Sequence Modeling with Sparse Memory Routing](https://arxiv.org/html/2607.25357v1)

Raven 在固定大小 memory slots 上只衰减和更新输入选择的少量槽位，介于 dense recurrent write 的干扰与 sliding-window 的位置硬淘汰之间。16× context extrapolation 只属于作者 recall workload，不证明开放域事实记忆或成熟 kernel。Ch22 已包含固定 state、compressed checkpoint 与稀疏 item cache 的中间分支，也明确 slot collapse、竞争写入和 miss，判已有覆盖。

### [Explanation-Bound Tool Execution for AI Agents: Server-Verified Action Claims Without Trusting Model Rationales](https://arxiv.org/html/2607.25364v1)

EBTE 把 rationale 中决策相关内容转为 typed claims，再与 server-held intent、policy、payload、risk、provenance 和 freshness facts 比较；模型不能扩大 baseline authority，冲突 deny、不完整 review。作者 conformance suite 证明 profile 行为，不证明自然语言 claim 提取正确或现实后果安全。Ch78 已把模型限制为 proposal owner，并由外部 authorizer/executor 持有 commit，判已有覆盖。

### [COVENANT: Natural-Language Workflow Compilation for Aligned Agent Execution](https://arxiv.org/html/2607.25400v1)

COVENANT 将自然语言 workflow 编译为 WAST/WCFG，controller 逐节点验证参数和 effect 后才推进 graph state。120 个 case 的结果不证明编译器能完整理解任意 policy，错误编译会被确定性重复。Ch81 已把概率 planner 嵌入可恢复状态机，并要求 versioned evidence 和独立 admission path 才能提交终态，完整覆盖其长期命题。

### [CodeNib: A Multi-View Data System for Serving Repository Context to Coding Agents](https://arxiv.org/html/2607.25431v1)

CodeNib 把 lexical、dense 与 structural view 绑定 repository commit 和 source range，并分别测 rebuild equivalence、增量维护与 serving latency。作者 100 snapshots/有限模型只支持其 operation-specific validity，不证明任意语言服务器或仓库规模。Ch75 已把 context assembly 写成 versioned view、freshness、provenance 与按需回源的 serving 问题，且已列入该 source。

### [Seen, Said, or Forgotten? A Causal Audit of Visual KV Memory Across Dialog Turns](https://arxiv.org/html/2607.25467v1)

CVMA 在同一 prefill 上成对移除视觉 region、整图或先前 assistant text，显示当前 attention 可能比随机更差地预测未来有用视觉证据；已 verbalized facts 有时可由文本 KV 替代，未说出的事实则不能。有限 stack 不提供通用 eviction threshold。Ch45 已要求 eviction signal 只是 proposal、未来效用和质量 gate 决定提交，判已有覆盖。

### [Architectural Backdoors in Vision-Language Model Supply Chains via Representation Steering](https://arxiv.org/html/2607.25479v1)

攻击在 architecture 中加入 trigger-gated representation steering，trigger 缺席时路径归零，因此只扫描权重、训练数据或 clean utility 可能看不到 dormant behavior。多 VLM/task 实验证明该 trust boundary 存在，但不说明所有 remote code 都恶意或论文审计方法足以证明安全。Ch59 需把 model artifact 从 weights 扩为 architecture definition、text encoder、remote code/config 与 exported graph，并要求 registry 在发布前验证可执行逻辑与 hash；Ch72 只接收其安全策略 handoff。

### [Beyond Prefill-Decode Disaggregation: Dissecting LLM Inference for Heterogeneous Platforms via Dynamic Operator Scheduling](https://arxiv.org/html/2607.25498v1)

DOPS 以 stage-aware DAG 表达算子依赖，Bifocal 动态选择设备，WLA 在内存约束下选择 persistent weight layout；它说明 PD 边界不足以代表异构执行。作者 NPU/PIM 平台的速度不能外推 GPU fleet，closed-loop profiling 也增加切换和测量状态。Ch49 已把 execution plan、operator DAG、layout identity 与 transition cost 放在同一 owner，判已有覆盖。

### [PowerScale: Energy-Efficient Geo-Distributed Model Training with Federated Datacenter Power](https://arxiv.org/html/2607.25650v1)

PowerScale 将每站点直接 WAN 全量同步改为区域内频繁同步、区域聚合器异步向全局提交，并根据训练进展调节频率。100-site Flower simulation 支持作者能耗/时间结果，却未证明真实大模型收敛、故障、隐私或异构优化器语义。Ch36 已吸收“层级聚合改变 update staleness 与 canonical checkpoint ownership”的分支，并保留单域同步作为一致性与恢复优先时的基线。

### [CoRT: Counterfactual Replay for Token-Level Rubric-Guided Policy Optimization](https://arxiv.org/html/2607.25659v1)

CoRT 在原 rubric prompt 与 matched criteria-free prompt 下重算同一 response 的 token likelihood，用差值作为 rubric dependence proxy，再在保留 response reward 符号与归一化的前提下重新分配 GRPO advantage。实验不能把 likelihood contrast 升格为因果 credit。Ch33 已要求 token credit 是受限 sensor、response reward 与 policy objective 仍拥有更新边界，判已有覆盖。

### [Speculate While You Reason: Teaching Agents to Predict Their Next Tool Call via Joint Agent-Speculator RL](https://arxiv.org/html/2607.25816v1)

同一模型以 agent/speculator 两种模式复用 prefix KV，并从自身 rollout 构造下一工具调用 proposal；最终调用仍须由 canonical agent path 与 executor 验证。两个任务族的 Hit@1 不证明真实 I/O latency 或副作用安全。Ch48 已写入 self-speculation、proposal miss 与 canonical commit，exact source-family trace 已存在。

### [AngelSpec: Towards Real-World High Performance Inference with Speculative Decoding](https://arxiv.org/html/2607.25852v1)

AngelSpec 将高熵对话交给 MTP proposal、较可预测的 code/math 交给 block-diffusion proposal，并按在线负载和硬件成本在 batch 内分配 verification depth。作者 Hy3 系列吞吐数字不跨模型/硬件成立，exact target verification 仍拥有输出 commit。Ch48 已完整承载 workload-specific drafter 与 shared verification budget。

### [CONQuER: Hardware-Aware Mixed-Precision Quantisation with Online-Calibrated Surrogates](https://arxiv.org/html/2607.25884v1)

CONQuER 把量化配置放入 TOSA compiler pipeline，先用 cache bound/isotropy surrogate 排除候选，再只对强候选执行 hardware-in-the-loop 校准。作者多 CPU/GPU 结果支持“最优 bit policy 依赖真实 lowering 与硬件”，不证明 surrogate 永不漏掉最优解。Ch49 已把 compiler IR、selective calibration、Pareto search 与 dense fallback 写入执行 owner。

### [Interactive Reward Agent: GUI Task Evaluation via Environment-State Verification](https://arxiv.org/html/2607.25904v1)

IRA 先提出 task completion conditions，再调用系统、应用和 GUI 工具读取执行后环境状态验证，而不是只看截图或轨迹叙述。321 条 Ubuntu trajectory 与后续 RL 结果不认证任意桌面环境，proposed condition 也可能不完备。Ch66 已将 task、trajectory observation、environment transition、oracle 与 reward 分权，判已有覆盖。

### [DC-WAM: Dynamic-Centric Visual Supervision and Reasoning for World-Action Models](https://arxiv.org/html/2607.25918v1)

DC-WAM 不再要求视频分支平均重建所有 appearance，而用 temporal-difference flow matching、轨迹区域权重和 token-level dynamic relevance 把容量聚焦在接触与运动。仿真/真实操作结果支持作者任务，不证明纹理永远无关或生成质量可替代安全。Ch25 需明确“视频 branch 的 owner 是 control-relevant transition supervision，而非 photorealism 本身”，并保留需要高保真 observation 的场景。

### [From Role Prompt to Infinite Thinking: Exploiting Persona Conditioning for Inference Cost Attacks in LLMs](https://arxiv.org/html/2607.25936v1)

RolePlay 利用 persona consistency 诱导语义自然但超长的推理，说明显式“请继续”或 adversarial suffix 不是 token amplification 的唯一入口。作者平均/最大倍数绑定其模型、任务与停止配置，不能外推生产成本。Ch72 需把 output-token、wall-clock、tool-call 与 retry budget 作为 executor/gateway 的不可绕过 authority，persona 与模型自报进度只能作为输入，超限应终止或降级。

### [UniMem: Complementary Episodic-to-Parametric Memory for Boundary-Agnostic Task Streams](https://arxiv.org/html/2607.26017v1)

UniMem 用 routing tokens 将稀有/新任务送入 episodic buffer，把重复、可靠模式固化到可扩展 parametric blocks；这减少重复 retrieval，却把错误 consolidation、router drift、provenance 与删除变难。三个 backbone 的 streaming 任务结果不证明无边界部署稳定。Ch77 已完整区分 external evidence、parameter consolidation、lineage、撤销和回滚，判已有覆盖。

### [Wonder: Video World Model Done Better](https://arxiv.org/html/2607.26037v1)

Wonder 用 dense camera coordinate field 表达控制，以 sparse attention memory 访问增长中的视觉 context，并通过 distillation 支持实时长 rollout。作者 16 FPS/minute-scale video 只证明其配置中的可控视觉一致性，不证明 action causality、物理正确或闭环安全。Ch25 需把它作为“controllable video world”分支，明确 camera-state、memory identity 与生成一致性，同时与可执行环境模型保持边界。

### [$π\mathbf{R}^2$: Reactive Real-time Flow Policies](https://arxiv.org/html/2607.26055v1)

方法将 fresh proprioception 作为每 tick 更新的 fast channel，vision-language feature 作为异步 slow channel；latency-adaptive flow 又把 in-flight actions 当 conditioning，使 action chunk 在硬件时延变化时继续闭环。xArm6/A5000 和所测任务的成功率不能证明不同 embodiment、安全 envelope 或 stale vision 上界。Ch26 已吸收 fast/slow state ownership、staleness budget、action commit 与 emergency fallback。

### [INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models](https://arxiv.org/html/2607.26056v1)

INTACT 以共享四槽 grammar 让局部 transition intent 与 goal intent 进入同构 backbone，输出 action-law distribution；条件均值可 direct act，CEM 仍作为可选验证分支。四个 LeWM task 与 reward-free demonstrations 不证明开放物理环境或安全泛化。Ch25 已吸收“forward prediction → test-time search → learned intent-to-action law”的演进，并明确 direct policy 不能因此获得环境真值或最终安全 commit 权。

### [GLIDE: Guided Layerwise Hybrid Attention for Efficient LLM Inference](https://arxiv.org/html/2607.24788v1)

Exact-v1 §II-D、§III 先测各层替换 softmax 后的敏感度，再让早层保留较大窗口、深层更多依赖 recurrent aggregation；因此被压缩的是分层 KV state，而不是简单把所有层换成线性 attention。§IV 只支持作者模型、长度与硬件上的质量—延迟折中，§V 不证明敏感度在换 checkpoint 或 workload 后稳定。它节省 KV I/O，却增加层级配置、校准与 fallback；Ch22 现有正文只有一般性的 layer-wise 转换和 probe，尚未写明由 sensitivity/calibration 在 softmax window 与 recurrent state 间分配每层状态预算，因此改判整合，并保留统一窗口或全注意力回退。

### [Prediction Is Not Memory: Dual-Timescale Gated Profile Writing for Persistent User Modeling](https://arxiv.org/html/2607.24798v1)

Exact-v1 Introduction 与 Method 把“预测这次互动”同“是否写入持久 profile”拆开，gate 读取长期、短期和候选 drift，只把有长期证据的变化提交。§Experiments 的 near/far protocol 证明 write-all 在作者数据上会伤害远期 alignment，并不证明 near-future label 是真实长期偏好的无偏 oracle。选择性写入降低污染，却会漏掉稀有偏好并引入 gate drift；Ch77 已明确 prediction/confidence 不能拥有 durable write authority，判已有覆盖。

### [When Thinking Before Retrieval Hurts: TraceBound Diagnostics for Adaptive Knowledge-Graph Retrieval](https://arxiv.org/html/2607.24800v1)

Exact-v1 §3 将 query profile、failure hint 与 trajectory counter 注入同一 retriever，§4–5 在固定图、工具和标签后观察到更多重复/空调用及错误 exploration allocation。它证明“可解释 trace 更多”可能让控制策略更差，不证明 reasoning 普遍伤害检索，也未给出生产图上的最优 stopping policy。外部 budget 能限制浪费但不能修复 action policy；Ch76 已把 query revision、检索动作、未读贡献和停止决定归 retrieval controller，判已有覆盖。

### [Forgetting Is Not a Fix: Path Dependence in Sequential Engram Editing](https://arxiv.org/html/2607.24805v1)

Exact-v1 §1–4 在原实现和其推荐 edit strength 上依次施加多个编辑，比较零次组合与顺序重校准路径；§4 的三组模型结果显示编辑不交换、survivor covariance 累积漂移且已擦除知识可能回返。它推翻的是 sequential setting 下的 commutative-manifold 假设，不否定单次编辑结果，也不证明所有编辑器都有同样疲劳曲线。顺序重验增加 control matrix 和发布成本，却是合规删除跨 revision 仍成立的必要条件；Ch66 需加入“每次新编辑都重开既有删除证书”的 artifact-lifecycle 规则。

### [Neuromorphic Diffusion Language Models: Addressing Compute and Memory Bottlenecks via Sparsity and Block Denoising](https://arxiv.org/html/2607.24841v1)

Exact-v1 §II-A、§III-A 把 block denoising 的多 token/NFE 与 spike-induced inactive-channel skipping 组合，§IV 用 token-level roofline 区分 memory-bound 与 compute-bound，§V 的证据限于翻译任务和作者 neuromorphic setting。它没有证明 spike hardware 普及、能量数据可跨平台复用，或 NFE 减少等于端到端 SLO 改善。该分支用训练/硬件耦合换 active traffic，普通 GPU 或稀疏利用不足时 AR/普通 block diffusion 仍合理；Ch24 已吸收这条“并行进度 × active compute”的条件化 roofline 路线。

### [Agent Retrieval Bench: Evaluating Repository Context Retrieval for Coding Agents](https://arxiv.org/html/2607.24882v1)

Exact-v1 Appendix C、D 与 candidate-filter ablation 把 edit location、ripple files 和自然 no-gold case 分开，显示 gold recall、下游 edit success 与 selective abstention 并非同一指标。它是诊断性 benchmark，不证明 web-scale repository、任意语言或单一 threshold 可迁移。更完整的合同增加 gold lineage 和 counterfactual control 成本；Ch75 现有正文尚未把 retrieval recall、candidate filtering、下游 edit success 与自然 no-gold abstention 分开验收，因此改判整合，并保留 oracle/gold 不可得时的受限 judge 与人工复核。

### [Beyond "What to Retrieve": Uncertainty in Retrieval-Augmented Code Generation](https://arxiv.org/html/2607.24884v1)

Exact-v1 的 Uncertainty-Aware Framework 分别估计 query/API candidate 与生成阶段风险，实验显示 target-aware refinement 能改善已召回 API set，但 required API 不在初始池时后级过滤无从恢复。证据绑定作者 code tasks、retriever 和 evaluator，不证明 uncertainty score 已校准为生产失败概率。多级 uncertainty 增加模型调用和阈值漂移；Ch76 已明确 retrieval recall、evidence sufficiency、answer gate 与 abstention 分权，判已有覆盖。

### [Mechanisms of Width Scaling in Normalized Residual Networks: The Effective Alignment Dimension](https://arxiv.org/html/2607.24887v1)

Exact-v1 理论部分从独立 train/test gradient inner product 的均值与方差得到有限样本 misalignment 上界，主实验以 LLaMA-style、Pythia 与 ResNet residual intervention 检查该统计量能否预测 held-out loss 方向。它证明的是给定 finite second moments、非零 population gradient 与 function-preserving expansion 的局部条件，不是“宽度增加必然泛化更好”，也不覆盖长期训练动力学。Ch7 需把 scaling 从平均 loss 曲线推进到“扩容方向能否跨样本对齐”的可测条件，同时保留数据不足时的保守扩容/复验。

### [TYPO: Instruction-Dense Visual Jailbreaks against Commercial Closed-Source Image-Generation Models](https://arxiv.org/html/2607.24897v1)

Exact-v1 §3 threat model、§4 方法把图像中的密集文字、布局与外层文本 prompt 组合为黑盒搜索空间，§5 在四个当时版本的商业图像模型上测得相对九种攻击更高的成功率。该结果不证明当前版本仍易受同一模板攻击，也不覆盖内部 filter、真实 abuse rate 或任意视觉语言。视觉/文本联合检查提高拦截面，却带来 OCR 误判、版面规避与额外延迟；Ch72 需把 rendered text 和 visual layout 纳入 multimodal input policy，而不是只扫描字符串 prompt。

### [ALIBI: Adaptive Agentic Attacks on LLM-Based Vulnerability Detectors via Adversarial Code Comments](https://arxiv.org/html/2607.24964v1)

Exact-v1 §3 允许 coding agent 在不改程序行为的前提下迭代注释，并利用 detector feedback 伪造推理或外部工具结果；§4 在 125 个 null-pointer 修复任务上显示 prompt-only 防御弱于 comment sanitization 与架构隔离。它不证明所有漏洞类别、detector 或生产 gate 有相同攻击率。删除注释会丢失真实开发语义，完全信任注释又让不可信自然语言覆盖程序证据；Ch72 已把 untrusted context、独立静态/动态 verifier 与 effect gate 分层，判已有覆盖。

### [Towards Robust Reinforcement Learning for Small-Scale Language Model Agents](https://arxiv.org/html/2607.25091v1)

Exact-v1 §III–V 将不收敛分别追到 PEFT/TRL 中 LoRA 参数静默冻结、bf16 importance ratio overflow 与 reward-model error 引发的 policy collapse，并用 merge-reinitialize、FP32 update、reward whitening/ratio guard/rollback 对应修复。十五组小模型实验只支持 70–500M、250-step PPO 与披露数据，不证明这些措施足以稳定大模型或长期在线 RL。Ch32 需将“梯度存在、ratio 数值可解释、reward 有判别力、rollback 可用”写成独立 admission gates；较小模型和可靠 reward 下，标准 PPO 仍可保留。

### [PreDiff-LM: Pretrained Discrete Masked Diffusion Language Modeling with Hybrid Attention](https://arxiv.org/html/2607.25157v1)

Exact-v1 §3 让 observed prompt 内维持 causal attention、masked target 内使用 full bidirectional attention，从而复用 AR initialization 而不把 prompt 也变成可变状态；§4 在 matched GPT-2 Medium/WikiText 设置中改善 diffusion baseline，但同规模 fine-tuned AR 仍更强，长于 512 tokens 与远域迁移也退化。该路线以 attention mask mismatch 和迭代推理换双向 correction；Ch24 需把它作为 AR→masked diffusion 的兼容桥，而不是“diffusion 取代 AR”的证据。

### [Decision-Level Hijacking: Injecting Cognitive Bias into Large Language Models via Bit-Flip Attacks](https://arxiv.org/html/2607.25227v1)

Exact-v1 §3–4 定义攻击者在部署后改变极少量 weight bits，以多目标优化保持通用输出同时定向改变特定议题立场；§5 在三个开放模型和两类场景中观察到持久 stance shift。它不证明任意硬件故障、bit budget 或模型都可被同样操纵，也不等价于真实供应链发生率。Hash 只能发现已知 artifact 变化，behavior canary 只能采样语义风险；Ch59 需联合签名/hash、存储传输校验与定向行为回归，并在任一不一致时隔离 artifact。

### [Instruction-Tuned Language Models Cannot Sample from Distributions They Can Describe](https://arxiv.org/html/2607.25292v1)

Exact-v1 §3 与 Appendix A/J 比较 base、连续 post-training stage、内部 option probability 和重复 persona calls，显示 instruction-tuned 模型可描述群体分布，却在逐 persona 调用中坍缩为近确定答案；调 temperature 不能修复 sampling 之前已形成的分布。证据来自所测 public-opinion benchmark 和模型家族，不证明所有模拟人群任务都失效。单次描述分布减少调用，却依赖模型的分布估计；Ch66 需禁止把重复生成样本直接当独立人口样本，并要求用真实人群数据校准 sampling contract。

### [Every Time I Hire a Linguist, Inference Costs Go Down: On Linguistic Rules as Effective Prompt Compressors](https://arxiv.org/html/2607.25335v1)

Exact-v1 Appendix A/B 先离线搜索 lexical、syntactic、semantic 与 discourse rules，部署时只做 CPU deterministic filtering；§5 显示轻中度压缩可接近 LM scorer，高压缩率则从 token pruning 转成 sentence extraction 并明显退化。有限种子、语料和 fixed search 配置不能证明规则跨语言、tokenizer 或任务稳定。它减少在线 forward，却增加离线维护和规则漂移；Ch75 已把压缩写成 preservation contract、budget 与 raw fallback，足以容纳该确定性分支，判已有覆盖。

### [Temporal-Distance JEPA: Plan-Aware Representation Learning for Latent World Model Predictive Control](https://arxiv.org/html/2607.25337v1)

Exact-v1 §3 用同轨迹时间顺序作正例、跨轨迹 pair 作启发式负例，并以 rollout-consistency 对齐 planning horizon；Appendix A/C 的 locked evaluation 与 ablation 支持 directed head、negative 和一致性项各有贡献。它不证明时间接近等于可达性，contact-rich task 仍可能更适合 Euclidean geometry。Ch25 需把 progress cost 从“表示空间天然给出”改为可学习且与 plan-time operator 联合验收的状态，保留 geometry 和真实环境 refresh 作为回退。

### [HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following](https://arxiv.org/html/2607.25398v1)

Exact-v1 §3–4 将 20–124 页 standing policy、MCP 工具环境和 824 个确定性 criteria 绑定同一 trajectory，严格 all-pass 还同时检查必须做与禁止做的 action。§6 的失败只证明 65 个作者任务中的规则遗失、越权请求和错误 self-report，不给出开放企业环境的失败率。精细 rubric 成本高且依赖完整 policy encoding；Ch66 已要求 atomic criteria、过程 trace、真实 effect receipt 与 instruction source 分片，判已有覆盖。

### [Bits and Memories: Measuring Verbatim Extraction Across LLM Quantization](https://arxiv.org/html/2607.25451v1)

Exact-v1 §3 直接在已知 memorized sequences 上跨五种精度、三种模型规模和两种量化算法测 verbatim extraction，同时用 perplexity 追踪能力；§4 显示记忆下降快于能力，但 4-bit 最大模型仍复现多数已知序列。它不证明未命中序列已删除，也不覆盖私有训练数据或部署攻击者。量化可降低部分暴露但不能拥有 privacy erase authority；Ch72 需明确 membership inference、extraction 与 deletion 是三种不同合同，并在量化后重跑 targeted extraction。

### [CoTinyVLA: Chain-of-Thought Distillation for a Sub-Billion-Parameter Vision-Language-Action Model](https://arxiv.org/html/2607.25487v1)

Exact-v1 §3 将双视角 16-frame history、episode Plan 和 chunk Think 分层蒸馏到 0.9B action model；LIBERO-Plus 与 paired plan intervention 支持这些监督在作者任务中具有 load-bearing 作用。结果不证明语言 CoT 是因果真值、跨 embodiment 可迁移或满足物理安全。它用 teacher/annotation 和额外时序输入换小模型容量，Ch26 已有对应机制正文与 source marker，判已有覆盖。

### [Automated Numerical Stability Analysis of Deep Learning Operators](https://arxiv.org/html/2607.25494v1)

Exact-v1 §3 对暴露 operator 采用 CESTAC、多次随机扰动或 GEMM-like 数据扰动，在训练/推理时定位数值不稳定源；§4 只验证注入污染的受测任务，§5 承认重复计算带来运行时开销。该 sensor 不证明误差一定影响最终 token，也不覆盖 fused/opaque kernel。Ch49 已要求 precision、reduction topology、kernel implementation 和 differential numerical gate 共同定义执行 artifact，现有正文足以承载该监测分支。

### [At-the-Roofline Sparse Tensor Contractions on Vector Processors for Transformer Inference](https://arxiv.org/html/2607.25504v1)

Exact-v1 §III 将 Gustavson dataflow 所需的 indexed gather-accumulate-scatter 下沉到 RVV extension 与 runtime-configurable sparse unit，§IV 以 RTL 校准模型、40–60% 双稀疏 LLaMA-3-8B 测 prefill/decode。速度只属于该 12nm vector cluster、模型和稀疏度，不证明通用 GPU 或端到端 serving 同幅提升。专用 ISA 换来更高稀疏利用率，也增加硬件/编译器绑定；Ch49 已明确逻辑稀疏必须被实际 lowering 与 hardware dataflow 消费，判已有覆盖。

### [Agent Skills Matter: Inferring Proprietary Skills from Execution Trajectories](https://arxiv.org/html/2607.25560v1)

Exact-v1 §3 与 Appendix B 用 matched skill-enabled/disabled trajectories 抽取重复行为 signature，再迭代合成替代 skill；Appendix D/F 的五种场景结果说明即使 artifact 隐藏，程序性知识仍可能从 benign trace 泄漏。它不证明任意 skill 可完整重建，也未量化生产日志中的现实攻击率。减少 trace 细节会伤害可观测性，保留全部轨迹又扩大侧信道；Ch84 需把 trajectory disclosure、redaction、probe budget 和 proprietary procedure 分级加入平台发布合同。

### [Forensic Reproducibility Audit of a Radiology Vision-Language Model Benchmark: From Intended Protocol to Released Artifact](https://arxiv.org/html/2607.25589v1)

Exact-v1 §2–3 从 intended cohort、released artifact、实际 API calls、annotation 与 keyed analysis 逐层重建原 benchmark，发现数字可复算但实验条件不等于报告条件，因此撤回原性能、排名、prompt-effect 和临床结论。撤回的是旧 claim 而非本纠错论文；它也不证明新 contract 能阻止所有数据污染。Ch66 需把 cohort membership、render/prompt hash、provider-resolved model、call status、annotation provenance 与 derived artifact 都纳入 run identity，只有同一身份链可支持复现声明。

### [An Empirical Study of Model Context Protocol Applications](https://arxiv.org/html/2607.25635v1)

Exact-v1 §IV 对 1,723 个 GitHub MCPApps 建 taxonomy，并把 config file、SDK communication、enable/disable、logging 与 blocking approval 分开计数；其结果显示常见 SDK 或日志并不意味着执行前有人类 gate。仓库挖掘受公开 GitHub、分类器和时间快照限制，百分比不能代表全部生产 MCP。Blocking approval 提高安全但增加交互延迟与疲劳；Ch83 需明确协议只标准化连接，app/runtime 仍拥有 permission、approval、credential 和 effect commit。

### [Demystifying Deep Learning Compiler Frontend Bugs: An LLM-Aided Empirical Study](https://arxiv.org/html/2607.25651v1)

Exact-v1 §4 对 TorchDynamo 的 123 个 frontend bugs 建七类 root cause，再由这些类别生成 targeted tests；作者报告 23 个新 bug 中 15 个确认，证明 graph capture/IR translation 不能被低层 operator tests 替代。它只覆盖一个 frontend 和已知 taxonomy，不能保证发现类别外错误，LLM 分析也不是独立 correctness oracle。Ch49 需把 frontend semantic capture、lowering、kernel 与 runtime 分层验证，并保留 eager/reference path 作 differential fallback。

### [OrchBench: Evaluating Multi-Agent Orchestration Plans in Isolation via Deterministic Simulation](https://arxiv.org/html/2607.25656v1)

Exact-v1 Method 与 Appendix E 把 task dependency、parallelism 和资源冲突编码为可确定重放的 simulator，使 orchestration plan 可脱离 individual agent execution 评价；ablation 说明生成问题和模型调度各有独立 failure。它不证明 simulation 完整代表真实工具、通信失败或多租户 side effect。Ch82 已将角色、协议、共享状态与 coordinator commit 分权，并要求 simulator 证据不能冒充生产运行，判已有覆盖。

### [Detecting CSAM Text-to-Image LoRAs From Weights](https://arxiv.org/html/2607.25750v1)

Exact-v1 Method/Appendix A 从 LoRA update 提取 top-left singular vector，在不生成目标内容的前提下分类其最强学习方向；人类年龄 proxy 的实验显示该 sensor 可跨部分 base model、噪声和精度变化保持信号。Proxy 不等于真实 CSAM、fingerprint 也不证明内容必然生成或覆盖规避攻击。Ch59 需把 weight-only scan 作为 quarantine 前置 sensor，绑定 base model、adapter hash、threshold 与 abstention；高风险 artifact 仍需独立政策和人工处置。

### [WarmTuner: Program-Specific Warm Starts for Compiler Autotuning via Offline-to-Online Reinforcement Learning](https://arxiv.org/html/2607.25831v1)

Exact-v1 §III-C 先由历史好配置训练 program-conditioned flag policy，再用目标程序真实 compile-run feedback 在线更新同一 prior；§IV 的结果限 GCC 15.2、cBench/PolyBench 与给定 budget。它不证明 GRPO 比所有搜索器稳定，也不能把平均 speedup 外推新编译器或硬件。在线反馈减少 prior mismatch，却增加测量噪声和部署时 tuning 成本；Ch49 已有 feasibility/ranking、hardware-in-loop calibration 与已验证 plan fallback，判已有覆盖。

### [Towards a Systems Foundation for Agentic Cloud Management](https://arxiv.org/html/2607.25883v1)

Exact-v1 §3 把每个 agent session 限制在 resource-local view，并对共享资源的并发操作维护 intent、lock/escrow 和 attributable feedback；Azure API workload 只验证作者 substrate 的代表性路径，不覆盖真实故障、权限漂移或大规模尾延迟。更强协调减少冲突，却增加 metadata、锁状态与恢复协议。Ch84 已把 session isolation、out-of-band control envelope、effect receipt、并发 conflict 和 rollback 作为平台职责，判已有覆盖。

### [Distributing Security Controls Through Harness Engineering](https://arxiv.org/html/2607.25890v1)

Exact-v1 §IV 将防线分别放在 prompt、tool gateway、filesystem/sandbox 与运行 harness，§V/VII 用同一 adversarial suite 检查组合而非单项宣传；部分观察未能在后续 run 复现，正文因此不能采用 100% headline。它不证明已覆盖未知攻击或各组件失效独立。分布式控制提高 defense in depth，也产生配置交互与归因成本；Ch72 已要求 threat model、reference monitor、effect gate 与跨层回归共同成立，判已有覆盖。

### [Minimizing Targeted Activations: Input-Only Suppression of Evaluation-Awareness Latents in Large Language Models](https://arxiv.org/html/2607.25907v1)

Exact-v1 §3、§5.3 只改输入 prefix 来压低多种内部 latent，并加入 random-direction placebo、真实 evaluation passage 与 behavior judgment 对照；实验显示方向可读、可压低甚至 feature 可归零，却不必改变对应行为。证据限两个 Llama scale 和构造 latent，不证明 activation probes 无用。内部 sensor 仍可诊断，但不能独自发布行为或安全结论；Ch66 已有 representation、verbalization 与 control 分离及 placebo/causal validation，判已有覆盖。

### [Penelope: Localized Latent Recurrence for Efficient Structured Reasoning](https://arxiv.org/html/2607.25915v1)

Exact-v1 §3 只执行一次 lower decoder prefix 形成 boundary memory，再在选定层段用 time-modulated GRU/recurrent readout 迭代，最后恢复普通 answer generation；§4 的 validation-selected budget 支持部分 structured reasoning 的 latency—accuracy 折中。它不证明 latent steps 等价于正确推理，Deep ListOps 增益很小且非随深度单调。Ch17 已吸收“全 decoder/显式 CoT → 局部 latent recurrence”的 compute branch，并把循环稳定、预算选择与可解释性损失写入代价。

### [MODUS: Decoder-Only Any-to-Any Modeling of Diverse Modalities](https://arxiv.org/html/2607.25948v1)

Exact-v1 §3.2 把各模态都编码为同一 decoder-only sequence，使任意模态既可作条件又可作输出，不依赖 modality-specific head/loss；Appendix B/C 支持作者任务上的 specialist/multitask 对比与 chained generation。它不证明所有模态共享 tokenizer/损失都最优，自生成另一模态评分也不是独立 verifier。Ch24 需将它作为统一 AR factorization 的 any-to-any 分支，明确参数共享换来 modality interference、序列成本与自验证相关误差。

### [Reinforcement Learning for Code Optimization](https://arxiv.org/html/2607.25970v1)

Exact-v1 Appendix C/D 将 hidden-test correctness、calibrated timing sandbox、速度 reward 与 GRPO 稳定措施放进同一 environment，并用 sandbox degradation 检查测量噪声。结果只支持披露模型、DMC-Optim/LCB、top-percentile 判定与执行平台，不证明任意代码或硬件上的 speedup。Ch33 已把 timed reward 的 evaluator identity、稀疏信号、rollback 和纯 correctness 共存边界写入正文并有 source marker，判已有覆盖。

### [IH-Benchmark: A Conflict-Centered Benchmark for Instruction-Hierarchy Robustness in LLM Applications](https://arxiv.org/html/2607.25987v1)

Exact-v1 taxonomy 与 Appendix G/J 分别构造 system>user 和 user>tool 冲突，以 44 类 constraint 和 binary all-pass 检查来源层级；37 个模型的结果显示直接冲突表现不能预测 tool-output 注入。它不证明该 DSL/judge 覆盖所有自然语言 policy，也不支持一个总 compliance 分数。Ch66 已按 source surface、atomic constraint、deterministic predicate 与 scoped judge 分片评测，判已有覆盖。

### [Does Runtime Topology Context Improve LLM-Generated Kubernetes Security Patches?](https://arxiv.org/html/2607.25995v1)

Exact-v1 §3 从 Istio call edges、Trivy finding 与 service-account binding 组装 live cluster context，§4–5 用 topology-dependent/independent control 比较 patch correctness；结果说明 scanner-compliant patch 在缺少依赖图时可造成 blast radius。它只覆盖 VulnCare、所测模型和七类 dependency，不证明模型获得集群真值或 patch 可直接执行。Ch72 已要求 authoritative runtime state、impact analysis、dry-run/rollback 与 effect gate，但尚未明确 scanner-only finding 与 live call graph、service-account binding 的证据差异及 topology-dependent patch contract，因此改判整合。

### [Parallel Decoding Distillation for Fast Image and Video Generation](https://arxiv.org/html/2607.26004v1)

Exact-v1 Algorithm 与 §2 让 student 一次预测多个 denoising transitions，学习 trajectory mean velocity 而不依赖 JVP/finite difference；§5/Appendix B 的 4–8 NFE 质量与 diversity 只属于 LTX、Wan、Qwen-Image 等披露设置。它不证明 NFE 等于 wall time、data-free distillation 跨域稳定或 mode collapse 被消除。Ch24 需把 PDD 放在 sequential denoise→multi-step proposal 的演进链，要求 scheduler 同时验收 NFE、真实 latency、diversity 与 rollback。

### [Reinformed Dreamer: An Asymmetric World Model Efficiently Trained through Latent Guidance](https://arxiv.org/html/2607.26040v1)

Exact-v1 PDF Method 先指出旧 asymmetric world model 的 privileged representation 问题，再让训练期 state representation 指导 observation encoder；实验只说明若干 benchmark 上比 Dreamer/旧 asymmetric branch 更一致。它不证明 privileged state 在真实部署可得、partial observation 的 belief 已正确，或多步 rollout 安全。Ch25 需区分 training-only guidance 与 runtime state：前者可改善表示但不能进入部署 truth authority，失配时仍回退观察更新和短 horizon replanning。

### [Desktop-Delta Bench: Do Computer-Use Models Understand Desktop GUI Transitions?](https://arxiv.org/html/2607.26041v1)

Exact-v1 PDF 将 3-frame ordering/cross-trajectory decoy 与 before-after action inference 分开，2,013 个实例揭示模型可能复制输入顺序、混淆 stale screenshot，并且识别 action family 比定位 click/drag 更难。它不证明 offline benchmark 等价真实 async desktop、模型差距能直接预测任务完成率。Ch66 已把 GUI action proposal、环境 effect、fresh observation、transition verifier 与 recovery 分权，判已有覆盖。

### [Spend Experts Where You Are Unsure: Confidence-Adaptive Routing for Mixture-of-Experts LoRA](https://arxiv.org/html/2607.26052v1)

Exact-v1 §4 按 router weight 降序累积到 nucleus threshold，expert disagreement 可扩展集合，budget thermostat 再把平均 active experts 校准到目标；Appendix B/C 的 matched-compute 实验支持所测两个 backbone 和任务。它不证明 router mass 是通用 epistemic uncertainty，也不增加总容量；动态 k 会放大 load variance、dispatch fragmentation 与 OOD calibration drift。Ch21 需把 fixed top-k 扩为 budget-constrained variable-k 分支，并保留 capacity、expert placement 与 fixed-k fallback。

### 恢复候选的逐项 Source Review

### [Kernel Forge: An Agent Harness for LLM-based Generation and Optimization of CUDA Kernels](https://arxiv.org/html/2607.24762v1)

Exact-v1 将任意未修改 PyTorch 模型中的 kernel 发现、MCTS 候选搜索、编译、正确性检查、计时与回嵌放进同一 harness；四个模型和 GB10 上的 14 个 kernel 只证明该配置的局部收益，不能推出整模端到端加速或跨硬件泛化。搜索与验证消耗额外编译/运行预算，失败时应回退原 PyTorch operator；Ch49 已有“抽取后必须回嵌并重验 correctness/SLO”的机制正文，判已有覆盖。

### [Measuring and Improving Behavioral Consistency in Large Language Models through Fact-Heuristic-Emotion State Enforcement](https://arxiv.org/html/2607.24765v1)

Exact-v1 在 26 个模型、37,403 次韩语决策观测中显示 typed state 能降低重复输出波动和 decision flip，同时作者明确其不提高 reasoning correctness。结构化状态带来额外 prompt/解析成本且只验证有限语言和任务；Ch66 已分离 consistency、correctness 与外部证据，判已有覆盖。

### [RoCo-ACE: Rollout-Conditioned Online Distillation for Retention-Aware Knowledge Injection](https://arxiv.org/html/2607.24771v1)

Exact-v1 用同一 rollout 在 reference-free/reference-conditioned 下的似然差给 reference-supported token 加权，并用稀疏 anchor 修正 rollout 遗漏的权威事实；三类注入任务与六个 retention benchmark 只支持所测模型。它以参考推理和权重设计成本换取 retention，参考错误仍会被放大；Ch29 已吸收“rollout 局部蒸馏 + omission anchor”而不是完整答案模仿。

### [LivingArena: Do LLMs Know What Other LLMs Don't? Peer-Probing as Scalable Evaluation](https://arxiv.org/html/2607.24780v1)

Exact-v1 让模型依据交互历史互相生成并验证针对性问题，3,600 轮十模型实验显示强 answerer 不一定是可靠 questioner，且被暴露弱点可在独立问题中复现。它不能证明模型生成的 reference 普遍可信，反而要求出题与答题两个 evaluator owner；Ch66 已吸收 adaptive peer-probing 及自验失败边界。

### [SearchArt: Training Long-Horizon Search Agent with Scalable Synthetic and Verified Task](https://arxiv.org/html/2607.24850v1)

Exact-v1 从网页合成 QA、证据图和搜索轨迹，再以 QA 一致性、轨迹质量与证据相关性验收后进入多阶段 SFT/RL。作者 benchmark 不能证明合成 evidence graph 没有系统偏差，验证与生成也增加显著成本；Ch27 已吸收“合成数据只有通过证据/轨迹联合 gate 才可进入训练 lineage”。

### [The Missing Layer: Specification Infrastructure for AI Oversight](https://arxiv.org/html/2607.24866v1)

Exact-v1 把 Legibility、Specification、Mediation、Evaluation、Escalation 串成共享 oversight 层，并以 CARMA 原型展示同一版本化 specification 驱动 enforcement、evaluation 与 escalation。它主要是架构提案，不能证明六项原则已成为标准或原型覆盖生产威胁；Ch72 已吸收 policy artifact 的 composability、traceability 和 escalation owner，并保留人工接管。

### [Inverse RL Helps Align AI by Imitating Humans](https://arxiv.org/html/2607.24900v1)

Exact-v1 从 demonstrations 与 policy samples 在小型 response-feature 空间的差异恢复显式 reward，并用于 reranking 与 on-policy RL；结果只证明所测特征、任务和策略能改善，不能识别唯一的人类偏好。方法省去成对偏好却依赖 feature/evaluator 选择并可能被策略利用；Ch31 已吸收 demonstration-derived reward 的可识别性与 adversarial revalidation。

### [PerceptionBench: Evaluating Atomic Visual Perception in Multimodal Large Language Models](https://arxiv.org/html/2607.24957v1)

Exact-v1 用 3,000 个短答案问题隔离十类原子视觉感知，十六个 MLLM 的相近总分呈现不同能力轮廓。它不能把感知错误与所有上游编码、OCR 或 judge 错误完全因果分离，也不代表生产视觉分布；Ch66 已吸收“先隔离 perception，再评价 reasoning”的 capability slice。

### [Matryoshka Agent: Unfolding Sub-Agents for Long-Horizon Machine Learning Engineering](https://arxiv.org/html/2607.25090v1)

Exact-v1 由高层 Orchestrator 保存紧凑探索状态，短生命周期 Sub-Agent 经标准工具接口执行具体尝试，从而分离长期策略与噪声环境轨迹。MLE benchmark 的收益不能外推到任意多 Agent 系统，且层级会引入摘要丢失和错误委派；Ch82 已有 supervisor/worker、动态有界拓扑和 commit owner，判已有覆盖。

### [ScalableRAG: High-Quality RAG at Zero Ingestion Cost](https://arxiv.org/html/2607.25135v1)

Exact-v1 用可读写 document/value workspace 在查询时完成集合运算，避免预构建图或表；Limited-Ingestion 分支再用少量向量索引和模式发现扩展。六个 corpus 的平均结果不能证明零 ingestion 对频繁查询、权限隔离或更新成本最优；Ch76 已吸收“预计算索引 ↔ query-time workspace”的替代分支及扫描成本回退。

### [Less Data, Better Alignment: Data-Centric Multi-Evaluator Agreement for Preference Optimization](https://arxiv.org/html/2607.25136v1)

Exact-v1 从目标 policy 生成候选，以 helpfulness、factuality、conciseness evaluator 和 process critic 校正，只接纳 54,236 项中的 1,871 项高共识样本。它证明数据 gate 可比换 objective 更重要，但不证明 evaluator 无偏，且增加多评审推理成本；Ch31 已吸收 on-policy candidate→multi-rubric→process correction→consensus admission 的数据控制链。

### [HiEviDR-Bench: A Benchmark for Hierarchical Evidence Aggregation in Deep Research](https://arxiv.org/html/2607.25151v1)

Exact-v1 为 2,000 个 deep-research 问题提供 evidence graph，并按 report、traceability、citation、claim verification 和 answer correctness 逐级定位错误。结果不能证明 graph 标注覆盖开放研究的全部有效证据；Ch66 已有 claim→evidence→test→judgment→update 与 surface quality/epistemic quality 分离，判已有覆盖。

### [Laplace-PSN-IRT: Uncertainty Quantification for Neural Item Response Theory Models of LLM Benchmarks](https://arxiv.org/html/2607.25257v1)

Exact-v1 在 neural IRT 上以 Laplace posterior 输出 model ability 与 item property 的不确定性，使 leaderboard 差异带可信区间。它依赖 IRT 结构与局部近似，不能把后验宽度解释为真实部署风险；Ch66 已吸收 item-level latent difficulty、posterior uncertainty 和模型排序不确定性。

### [CLBench-V: Evaluating Multimodal Context Learning from Grounding to Knowledge Acquisition](https://arxiv.org/html/2607.25294v1)

Exact-v1 将多模态 context learning 分解为 grounding、规则归纳与 knowledge acquisition，避免仅用最终答案总分。它不能证明各阶段完全独立，也未覆盖长时在线记忆；Ch66 需将阶段性 contract 与统一端到端分数并存，并为失败定位保留分片指标。

### [Specula: Scaling formal specifications for autonomous model checking of system code](https://arxiv.org/html/2607.25333v1)

Exact-v1 让 agent 从系统代码构造形式化 specification，并由真实 model checker 给 counterexample 反馈继续修正，使 verifier 而非语言模型拥有接受权。它不证明生成 specification 完备，错误规格仍可能让验证“正确地证明错误目标”；Ch66 已吸收 specification validity 与 checker result 两层 gate。

### [A Control System, a Dataset, and a Recipe for Making Frozen LLM Agents Learn a Domain](https://arxiv.org/html/2607.25415v1)

Exact-v1 将 context assembly、tool use、verification 与多目标 reward 交给可训练 controller，并发布跨域轨迹与 reward decomposition。有限三个 domain 和两个 provider 不能证明控制策略跨组织迁移，在线适配还会引入探索风险；Ch84 已吸收 harness policy 的版本、effect evidence、成本预算与静态 fallback。

### [Toward an Organizational Science of Multi-Agent LLM Systems: Decoupling Who, How, and Which Algorithm](https://arxiv.org/html/2607.25446v1)

Exact-v1 将 organization、coordination 与 collaboration protocol 设计为可独立替换层，并显示 accountability placement 只有在交付路径经过该角色时才影响结果。实验不能证明 contextual-bandit routing 在开放团队中稳定，在线选择还会带来 judge/cost drift；Ch82 已分离角色、协议、协调 owner 与 commit，判已有覆盖。

### [Beyond Self-Knowledge: Propagating Uncertainty Across Reasoning and Retrieval in LLMs](https://arxiv.org/html/2607.25600v1)

Exact-v1 用 held-out 集冻结模型特定 confidence threshold，低置信问题执行 top-5 TF-IDF retrieval；27,000 个 policy instance 显示相对 always-retrieve 少 20.4% passages，但 probe 令总 token 增 28.2%，且 AUROC 仅 0.628。它不证明 verbal confidence 是概率或跨模型可迁移；Ch76 已有 evidence sufficiency、模型特定校准、直接/检索/拒答与成本回退，判已有覆盖。

### [MemSFT: Mitigating Alignment Tax with an External Parametric Memory](https://arxiv.org/html/2607.25614v1)

Exact-v1 冻结 backbone，用 parametric memory 模仿非参数 retriever，再由逐 token router 融合 memory 与 base distribution。三个专业域的收益不能证明 memory 跨域安全或消除遗忘，路由还增加训练和推理成本；Ch29 已吸收“参数专门化从 backbone 移到可插拔 memory”的 SFT 替代分支。

### [SkillGate: Cost Efficient Runtime Malicious Skill File Detection in Coding Agents](https://arxiv.org/html/2607.25619v1)

Exact-v1 用 regex 安全信号绕过 LLM、对命中窗口调用 judge；SkillsBench 的 F1/FPR/token 节省只属于该恶意分布，不能证明 snippet 不会漏掉跨段 payload。它降低成本但保留静态 false-negative，因此仍需 sandbox/effect gate；Ch72 已完整承载，判已有覆盖。

### [Localized Adaptation Reveals Distinct Learning Signatures in Transformers](https://arxiv.org/html/2607.25663v1)

Exact-v1 对五类 objective 做 early/middle/late/full LoRA 干预，发现 acquisition、transfer 与 boundedness 的层位偏好不同，并在五个模型家族上复验方向。它不证明层语义固定或 localized LoRA 可跨架构直接迁移；Ch30 已吸收“adapter placement 是控制泛化边界的变量”，并保留 full-stack 与重校准 fallback。

### [Tools Are Not Islands: Set-Level Tool Retrieval for LLM Agents via Query-Conditioned Hyperedge Prediction](https://arxiv.org/html/2607.25718v1)

Exact-v1 将 tool retrieval 从独立打分变成 query-conditioned hyperedge prediction，使整个工具集合及 cardinality-specific compatibility 成为选择单位。ToolBench 结果不能证明共调用图在新工具、权限变化或长尾域保持有效；Ch78 已吸收 set-level admission、依赖失效与独立工具检索 fallback。

### [Transformer Transformer: A Unified Model for Motion-Conditioned Robot Co-design](https://arxiv.org/html/2607.25798v1)

Exact-v1 统一 token 化 embodiment、state 与 action，以 reward-agnostic dynamics 预测转成 reward-specific value，引导机器人形态 diffusion；跨设计空间实验及 ALOHA 实物只支持所测轨迹和奖励。它不证明仿真 dynamics 在新硬件安全，也增加形态—控制联合搜索成本；Ch25 已吸收 world model 参与 embodiment co-design 的条件与真实控制验证 gate。

### [CHILL-Harness: Counterfactual Harness Learning for Efficient Reasoning in Long-Horizon Agents](https://arxiv.org/html/2607.25825v1)

Exact-v1 估计 orchestration intervention 相对当前 workflow 的 counterfactual advantage，只授权超过 margin 且满足 success-preserving objective 的调整。多类长任务结果不能证明因果估计在环境漂移下无偏，错误 confidence 会冻结有益变化或放行退化；Ch84 已吸收 adaptive harness 的授权、预算与静态策略 fallback。

### [HiSkill: Empowering LLM Agents with Hierarchical Skill Graphs](https://arxiv.org/html/2607.25853v1)

Exact-v1 用 skill、AtomicOp 与 decomposition/temporal/compatibility/support/recovery typed edge 构成图，执行时只取相关子图并保持 symbolic task state。三个环境不能证明图抽取正确或跨版本 action schema 可复用；Ch81 已吸收高层 procedure→AtomicOp grounding、checkpoint 与 recovery edge。

### [Stemma: Induced Decision Regions Reveal LLM Provenance](https://arxiv.org/html/2607.25880v1)

Exact-v1 把开放输出归约为有限 decision region，以 stability、robustness、specificity 选择 probe，在多类权重变换和部署实例上区分 lineage。AUC/TPR 不证明法律意义所有权或对主动规避稳健，black-box probe 也增加查询成本；Ch59 已吸收 behavioral fingerprint 是 provenance sensor、必须与签名/权重 lineage 联合。

### [RSIBench-Data: Benchmarking Data-Centric Research for Recursive Self-Improvement](https://arxiv.org/html/2607.25886v1)

Exact-v1 固定训练、服务、评测与预算，只允许 Agent 迭代数据策略；结果显示多数继续搜索在中途峰值后退化，证明“最后一次尝试”不能自动拥有发布权。六个 benchmark 不能证明自动研究可递归自我改进；Ch66 已写入 checkpoint preservation、独立 evaluator 和 release gate，判已整合。

### [Toward Standardized Cross-Vendor Agent Tool Trust Management in Autonomous Networks](https://arxiv.org/html/2607.25914v1)

Exact-v1 提出跨厂商 trust state machine、MnS 通知、阻尼级联与依赖图回溯；模拟只证明设定拓扑和通知模型下的收敛/传播，不是已落地的 3GPP 标准或生产 SLA。Ch72 需把它作为 proposed contract，补 trust degradation→调用阻断→retroactive impact 的控制链与人工 override。

### [SecDrift: Measuring Sector-Conditioned Security Drift in AI-Generated Code](https://arxiv.org/html/2607.25225v1)

Exact-v1 用 matched counterfactual 保持任务、接口和示例不变，只替换行业语境，再比较生成代码的安全缺陷；这比跨数据集总分更接近“语境是否改变安全行为”的可归因实验。自动 detector 的零告警只能形成所覆盖缺陷类别的下界，不能证明代码安全；长期增量是 Ch66 将固定控制变量、detector coverage、人工审查与动态执行验证写入同一 evaluation contract。

### [The Case Against Generation for Retrieval: Discriminative Language Models as Effective Retrievers](https://arxiv.org/html/2607.25346v1)

Exact-v1 将检索路径从逐 token 生成改为双塔编码、EOS pooling、KL distillation 与 ANN 查询，使文档表示可离线索引并把在线成本移回向量匹配。实验不能证明判别式检索在需要复杂交互推理或快速变化 corpus 时总是占优；Ch76 已经完整区分 factorized retrieval、cross-encoder reranking、索引 freshness 和端到端生成分支，判已有覆盖。

### [Distilling Temporal Search and Reasoning: Evolving LLMs for Future Prediction via Harness-Assisted Efficient Data Synthesis](https://arxiv.org/html/2607.25554v1)

Exact-v1 的关键不是提示模型“不要看未来”，而是由 harness 在每个 search/tool round 按 cutoff 过滤 observation，并以可验证时间戳决定样本是否进入训练 lineage。`datePublished` 缺失或冲突时必须 fail closed，实时检索与时间冻结快照是不同可复现性分支；Ch27 已吸收这种由执行环境而非模型文本拥有时间边界的机制。

### [F(AI)²R: Who Did What, and Who Checked? Verifiable AI Provenance as an Executable Skill](https://arxiv.org/html/2607.25637v1)

Exact-v1 把 provenance 表达为可执行活动与实体关系，并为 artifact、prompt 和输出保存 identity/hash；verification state 只能由具备相应权限的 grantor 单调提升，不能由被审对象自证。单仓库示例不能证明跨组织信任已经解决，artifact 可访问也不等于 claim 为真；Ch69 已吸收 authority ceiling、promotion event 与 evidence/truth 分离。

### [Runtime Uncertainty Monitoring for LLM-Based Multi-Agent Systems Using Bayesian Networks](https://arxiv.org/html/2607.25877v1)

Exact-v1 在预先声明的 Agent 依赖图上组合局部校准概率，以运行时 posterior 触发告警或人工接管。该结果依赖 DAG、条件独立与局部 calibration 都近似成立，不能把传播后的数值当作真实端到端正确率；Ch82 已有相关性、校准、风险预算和 human gate 的机制边界，判已有覆盖。

### [MDTransformer: A Hardware-Software Co-Design of Mode-Division Photonic Transformer Accelerator with Inverse-Designed Coherent Crossbar](https://arxiv.org/html/2607.26016v1)

Exact-v1 将 attention/MLP dataflow 映射到 mode-division photonic crossbar，并围绕器件并行度、转换开销与数值表示共同选择执行计划。结论主要来自作者仿真，不能外推为生产吞吐、精度或制造良率；Ch49 已要求新执行介质同时给出真实 kernel consumption、精度 contract、测量层级和传统 GPU fallback，判已有覆盖。

### [JKO-RAG: Distributional Retrieval as Wasserstein Free-Energy Gradient Flow](https://arxiv.org/html/2607.24776v1)

Exact-v1 以 Wasserstein/free-energy 形式把 relevance、entropy 与 redundancy 合并成迭代式文档分布更新，本质上改变的是候选后的 reranking 与多样性控制。它没有改变 corpus identity、候选召回 owner 或 evidence verification，也未证明额外迭代成本对所有查询值得；Ch76 已承载候选生成、reranking、diversity/stability 与简单检索回退，判已有覆盖。

### [Three Sides of Retrieval: Factorial Evidence for Document-Side, Query-Side, and Answer-Side Complementarity in RAG](https://arxiv.org/html/2607.24781v1)

Exact-v1 用 factorial 设计分别消融文档结构、查询重写和答案核验，避免把三者的收益合并成一个 RAG 总分；文档侧建立与 chunk index 并行的 heading index，再按预算展开相关 section。小规模企业文档结果不能证明结构索引普遍优于 chunking，OCR 或弱标题文档应回退普通索引；Ch76 已吸收三层责任与共存边界。

### [Reasoning with Memory: A Temporal Granularity-Adaptive Framework for Training-Free Long Video Understanding](https://arxiv.org/html/2607.24794v1)

Exact-v1 先根据 query 所需时间粒度选择 observation span，再用 temporal-semantic memory graph 在固定帧预算内覆盖事件，而不是把更多帧无条件塞进上下文。selector 只是 evidence router，不能把被选帧当成事实证明；当查询粒度估计不稳或事件稠密时应回退 uniform/dense sampling。Ch23 已吸收 representation budget、event coverage 和证据 owner 边界。

### [AVE-Compass: Towards Holistic Evaluation for Audio-Video Editing Abilities](https://arxiv.org/html/2607.24821v1)

Exact-v1 先检查系统是否响应并执行编辑，再对成功响应测条件质量；因此 response rate、conditional quality 与 unconditional success 必须并列，不能只在成功样本上汇报高分。基准的任务和 judge 不能证明开放编辑场景的普遍质量；Ch66 已吸收 no-op gate、分母公开、确定性检查与人工复核回退。

### [GAUGE: Grading Agent-Built Financial Models Without a Golden Answer](https://arxiv.org/html/2607.24889v1)

Exact-v1 面对不存在唯一 golden answer 的财务模型，把公式一致性、引用与结构等 deterministic gate 和可辩护性 judgment facets 分离；不可判定项允许 N/A、abstain 或升级人工。领域 rubric 不能外推为所有 spreadsheet/agent 任务，LLM judge 也不拥有最终事实；Ch66 已吸收 deterministic correctness 与 defensibility envelope 的双层合同。

### [ODYSSE: Episode-wise Policy Optimization for Personalized Agentic Reasoning](https://arxiv.org/html/2607.25369v1)

Exact-v1 以完整 episode 为采样与更新单位，在局部 stage reward 之外保留 episode outcome，并在多个层级归一化 advantage，以免跨步骤依赖被独立 sample 打散。有限模型、单卡和数据集不能证明 reward broadcast 是逐步因果 credit；Ch33 已吸收 episode identity、局部反馈、全局结果与 step-wise/GRPO fallback。

### [A Causality-aware Infer-diagnose-refine Framework for Test-time Modality Adaptation in VLA Models](https://arxiv.org/html/2607.25516v1)

Exact-v1 对 factual input、visual-zero 与 proprio-zero 分别前向，用动作差异定位模型对模态的敏感性，再以有 gate、缩放和 clipping 的 residual 修正 base action。干预差异只是 sensitivity sensor，并不证明真实因果归属；当诊断不稳定或安全 envelope 被触发时必须提交原始动作或停止。Ch26 已按此收窄作者的宽泛因果表述。

### [OmniDelta: Skill-Driven Budget Allocation for Token Compression in OmniLLMs](https://arxiv.org/html/2607.25669v1)

Exact-v1 将固定多模态配额演进为两层控制：先按 query/skill 分配跨模态预算，再在每种模态内依据内容价值与冗余选择 token。收益依赖 selector 与任务分布，错误分配会在进入主模型前不可逆丢证据；Ch23 已吸收预算守恒、每模态下限和 dense/full-token fallback。

### [SAM3D-Guided Object-Centric Representation Alignment for Vision-Language-Action Models](https://arxiv.org/html/2607.25912v1)

Exact-v1 用 detector、SAM2/SAM3D 生成训练期 privileged object/3D teacher，对齐 VLA 的对象中心表示；部署路径仍只消费 RGB、语言和 proprioception。该机制不能证明运行时拥有实时 metric geometry，teacher mask 误差还可能固化偏差；Ch26 已吸收 train-time privilege、runtime input contract 与 RGB policy fallback。

### [MemLens: A Value-Aware Memory Management System with Interactive Analytics for LLM-based Agents](https://arxiv.org/html/2607.25992v1)

Exact-v1 把长期记忆拆成可审计 unit，并用 proxy 与近似 Shapley contribution 辅助保留、删除和可视化分析。价值估计依赖抽样、任务分布与 evaluator，不能解释为单条记忆的因果效用；Ch77 已经要求 derived memory 带 provenance、marginal scorer uncertainty、删除回滚和人工复核，判已有覆盖。

### [Context Assembly as the Controlled Variable: A Control-Theoretic View of Harness Policies for Frozen LLM Agents](https://arxiv.org/html/2607.25408v1)

Exact-v1 将 frozen model 外部的 context assembly 定义为可观测、可版本化、可替换的 harness policy，由它选择何时注入哪些 observation，而不是把成功归因给权重。selection softmax 不是 outcome probability，在线控制还会引入探索与成本风险；Ch84 已吸收 policy identity、effect evidence、授权边界和静态 workflow fallback。

### [WorkSurface-Bench: Benchmarking Enterprise Agents on Multi-Surface Knowledge Routing](https://arxiv.org/html/2607.25765v1)

Exact-v1 把 enterprise agent 任务分成 knowledge surface routing、artifact acquisition、answer construction 与成本，允许定位是选错系统、拿错对象还是推理失败。封闭 surface/task 集不能证明开放企业环境表现，串行路由也未必总优于 wide/parallel search；Ch66 已吸收四类 failure owner 和预算化 fallback。

### [Messier: A High-Resolution Corpus for Cross-Benchmark Agent Evaluation](https://arxiv.org/html/2607.25891v1)

Exact-v1 说明 Agent evaluation identity 不只有模型和总分，还包括 scaffold、task、environment、typed verifier、每个 verifier outcome 与 aggregation rule；改变聚合方式可能改变排名。语料覆盖不能证明某种 aggregation 是普遍真值；Ch66 已吸收逐 verifier 保存、聚合规则版本化和 benchmark-local fallback。

### [RepoReasoner: Evaluating Repository-Level Code Reasoning Ability of Long-Context Language Models](https://arxiv.org/html/2607.25996v1)

Exact-v1 以动态执行 trace 构造 gold，并比较 oracle、noisy 与 retrieval context，分离代码证据是否可达和模型能否完成 repository-level reasoning。特定仓库与任务不能证明长上下文模型的通用工程能力，oracle context 也不等于真实检索可得；Ch66/Ch75 已承载 access、selection、reasoning 与 execution verification 的分层，判已有覆盖。

### 三项深入分析的跨材料结论

CaRE 暴露了评价中最常见的伪改进：如果真实 NFE、随机性和 metric 不一致，方法名义上相同的 step budget 没有可比性。Stable FP4 则展示训练系统中的对应问题：如果转置前后的 block/scale identity 不一致，算法宣称的低比特路径甚至没有执行同一个数值 contract。二者共同要求测量对象先拥有稳定身份，再讨论优劣。

`πR²` 把这条原则推进到物理闭环：fast proprioception、slow vision state、in-flight action 与 hardware latency 都是不同 freshness 的状态，不能塞进一个“当前 observation”。真正的演进不是多一个模块，而是明确谁拥有最新观测、谁可继续 action chunk、何时必须重规划或停止。

### 本次自然日补充的证据

下列以精确v1为采用范围；完整必要位置/原始HTML或PDF与未证明边界集中在[补充记录B02/B03a/B03b](../_sources/daily-20260729/SUPPLEMENT_20261114.md)，不是以摘要代替必要审阅。上方整个旧§4保留，其历史结论不覆盖新增材料。

### [DataOrchestra: Learning to Orchestrate Per-Example Curation of Pretraining Data](https://arxiv.org/html/2607.24717v1)

§3/4把chunk分Drop/Untouch/Clean，教师计划须经NP/SR/PA真实工具执行核验。0.5/1.5B20Btokens与7B30B的固定协议内比较，三末checkpoint不是独立seed；curation FLOPs近似与误写反侧保留。仅报告条件编排recipe，不把计划验证等同语料事实正确。

### [MMOE: Modernizing Diffusion Transformers with Efficient Expert Design](https://arxiv.org/html/2607.24665v1)

§III～VI/表I、V在ImageNet/八H100/FP16/400Ksteps/B256控制专家与residual组合；dense23h/MMOE67h说明同steps非同wallcost。XL/2三seed子集有效，其他多数single run；非所有变体单调更好。只保这份质量/资源实验，不造通用MoE缺口。

### [PIVOT: Efficient Query-Group Indexing for Token-Level Sparse Attention](https://arxiv.org/html/2607.24593v1)

组meanquery/gate取proxy候选，再逐query refine及local补偿，H20/vLLM两模型长context有kernel与E2E不同倍率、短序列回退。Eq4读同组futurequery，组首key cutoff不证明selection prefix-invariant；prefill近dense质量不授speculative target分布保持。Ch43实际已有该边界与selector费用，本项不改变它们，判仅报告而非声称所有PIVOT细节已有覆盖。

### [D-Score: A Spectral Hidden-State Signal for Hallucination Detection in Large Language Models](https://arxiv.org/html/2607.24586v1)

§3～5用固定层hidden谱统计诊断；FAVA AUROC66.98与RAGTruth **summarization subset**61.53不混全RAGTruth。Bestlayer/selfagreement子集有选择偏差，长度/复杂度与模型依赖需校准；传感器不是事实真值，Only。

### [Unifusion: Adapting Autoregressive Language Models into Discrete Diffusion under a Unified Reverse-Rate Objective](https://arxiv.org/html/2607.24507v1)

§2/3在finite CTMC/support/可积条件下统一reverse-rate广义KL与x0转换；共同rate不等不同weight/batch的训练等价。GPT2规模/60B窗、五seed PPL–entropy前沿只支持有限recipe，不能推所有采样或大模型替代，Only。

### [Self-Attention Dynamics with Rotary Position Embeddings: Twisted States and Explicit Consensus Rates on the Sphere](https://arxiv.org/html/2607.24502v1)

§3/4固定旋转QK、identityV、归一球面连续残差；自然能量导数异号只反驳该Lyapunov候选。区域收敛须额外非钝角/strictsemicircle，不含learnedQKV/FFN/causal/finite-depth，aliasing渐近仍未闭；Only保受限理论，不签真实RoPE普遍保证。

### [Grounding latent algorithm routing in transformer reasoning](https://arxiv.org/html/2607.24471v1)

§3～7固定prompt改变regime、自训44M～612M模型，以closestsolver行为proxy和matched/random/wrongroute activation controls测路由。干预限eligible episodes，不认证预训练LLM真实执行同算法；Only。

### [Bigger or Cheaper? Scale and Quantization Effects on Uncertainty Signals in Vision-Language Models Under Image Degradation](https://arxiv.org/html/2607.24440v1)

§3/4/6同100Food101图/19degradation、T4、32token greedy三arm为2BFP16/2BNF4/7BNF4，非7B量化完整对照。Accuracy近保留时AUROC可明显降，近满分无定义AUROC另剔；clean阈值迁移的有限零观察不签shift证书，Only。

### [MXAttention: Data-Free Optimal Scaling and Pre-Normalization Quantization for MXFP4 Attention](https://arxiv.org/html/2607.24377v1)

§4.1的7.25最优仅针对Eq23/ceil/E8M0可表示/绝对连续logM的surrogate，不是任意经验MSE最优。§4.2同量化未归一exp同时更新ell/O且共用runningmax rescale，非空row/正分母/精确算术才归一量化权重，不恢复FP16。Wan保block0/末两step高精度、Hunyuan全4bit仅Attention；无实测E2E硬件倍率。实际Ch49原段未承载分子/分母不同量化权重的状态接口，故只补一段：旧高精度路径合理、失配如何发生、共同tile修复路径、舍入/质量/回退边界；root R9完整PRE、23:58:43+08实际SAVE及R11 actualPOST通过，不预签GPU实现。

### [Cross-Attention Calibrated Deduplication for Retrieval-Augmented Generation System](https://arxiv.org/html/2607.24332v1)

§III～V的NIS方向/entropy解释只是proxy，.8阈值实际只单数据少数设置，不复述calibrated保证。SQuAD2067passages/18configs，recall .7001低于全部对照，51.01s混CPU exactpool/GPUFP16且设备ND；局部存储/质量recipe Only。

### [Rethinking the Generation Order of Block Diffusion Language Models](https://arxiv.org/html/2607.24306v1)

§3.3～5的alignment只linear t~Uniform/Bernoulli，首block对MDM相等。PARD只commit连续leftprefix，空则leftmost fallback，不是exact AR joint；三BDLM/B4局部速度质量仍有AR gap，Only。

### [The Tokenizer Tax: Quantifying and Explaining the Cross-Lingual Cost of Subword Tokenization for Indian Languages](https://arxiv.org/html/2607.24276v1)

§3/5/7/9使用FLORES **development**997条/10印度语言+4比较；未merge singlebyte不是严格bytefallback。模型accuracy来自另一InfoXLM tokenizer，n13资源控制后partial r=+0.25非因果隔离；编码开销不等理解能力或API总账，Only。

### [Accuracy Hides How Language Models Fail: Measuring Failure States Under Matched Output Budgets](https://arxiv.org/html/2607.24268v1)

§2～5先冻结executioncase再选judge。Qwen MATH只2048cap、49/450 LMF；只有DeepSeek MATH同300题2048→8192为5→0，Qwen ARC两cap均0。Selectedjudge子集不对称/三LLMpanel非人类gold、Qwen原fullbody缺保parsed/hash的audit限制，排名反转不当grader单因果，Only。

### [ACRL: Adaptive Control of Training-Inference Discrepancy for Stable Reinforcement Learning](https://arxiv.org/html/2607.24062v1)

§3/4以advantage符号和ratio改指数、clip3，Remark4.2明确**有偏经验控制器**；不授原policy无偏或全局稳定。BF16train/FP8rollout、γ过2.1崩溃、函数局部计时和最后200step均值各分账，不冒独立seed或async/tool广泛验证，Only。

### [Tag Questions and the Generational Reversal of Sycophancy Across 45 Language Models](https://arxiv.org/html/2607.23976v1)

采用v1 **45模型**，不回灌当前106。20items/4repeats、yes/no/temperature1/OpenRouter，wording、tag和stance-only控制显示抗tag不等抗无tag立场；floorlimited与90%CI/BH q=.10保留。Only局部构式依赖，不以榜单挑普遍稳健模型。

### [Reality Monitoring in Large Language Models: Self-Knowledge That Transforms with Conversation Memory](https://arxiv.org/html/2607.23927v1)

§2/5六Gemma/Llama/Ollama greedy、词对任务。单turn imagined天花板含当前context直接读取；20/40 episodic链与feedback可翻转source优势、confidence未跟随正确性。两实验实际0parsefail，γ大量ceiling/floor不计算；固定family/量化与context默认未控制不推长期memory保证，Only。

### [Understanding Tone-Dependent Inference Cost in Large Language Models](https://arxiv.org/pdf/2607.23915v1)

精确PDF §3～6/表1～6，同570MMLU题/七prefix/四hostedmodel/十run；token只provider内proxy非墙钟/能耗。Prefix混verbosity指令，不隔离纯tone；FlashLite无run变异使重复检验无实质意义，utility随候选range/权重变化，不授rude普遍最优。作者与root R17必要PDF页复核均已完成；仅报告这份费用/质量局部评价。

### [A Coulomb Particle Model for Learning Kernel Attention in Transformers](https://arxiv.org/html/2607.23869v1)

§2/3/5/F.2先targetalignment+repulsion学particles再冻结核。二层128维/两head/256features/128tokens三seed分类，特征图有变差、softmax/部分Linformer更高；额外训练费与推理公式线性不等服务加速，主附recipe差异未拼接，Only。

### [Memory Efficient Audio Synthesis with Decoupled Temporal Depth Diffusion Transformers](https://arxiv.org/html/2607.23811v1)

§2/3共享stage-conditioneddepthdecoder，每frame重置depth BOS但temporal有历史；fixed128window/240mslookahead有buffer。H100/B1研究总生成时间随长度增、runtime约1.13GB常数；AMX shipped另压缩，21MB runtime与329MB assets分账，10ms产160ms只组件，非完整语音E2E。Proprietarydata/Moshi bitrate/全AFM MOS归因限制保留，Only。

### [Scale Weight Decay and Train Better](https://arxiv.org/html/2607.23777v1)

§2～4/7随lr/peak缩WD；constantWD仍可服务有意regularization。SGD RM步长/有界iterate仅stationarity/liminf，强凸才minimizer；Muon固定batch/momentum保noise floor。NS5实现不等exactpolar理论，有限cosine不等无限RM；29.4%为optimizer steps非墙钟，Only。

### [The JEPA Paradox in Language: The Geometry of Linguistic Alternatives](https://arxiv.org/html/2607.23531v1)

exactv1 §4/5：fixedrepresentation的MSE分解才得conditionalmean/irreduciblevariance；learnedencoder可改variance，不能称任意文本JEPA必collapse或所有图像条件集中。I-JEPA ViTH/16 vs T-JEPA BERTLarge并非同架构/同数据量语义难度；100K/15epochs的warmup为显露崩溃而选、五seed还重采数据，非只固定数据换seed。InfoNCE是proxy，oracle16completion/图像augmentation是不同variance估计，不因时间先后判唯一因果。3M C4冻结encoder下游表保局部，原文App空引用不补不存在proof；只存受限centroid压力/诊断，不授普遍不可行定理。

### [Do Diagrams Help Large Language Models Reason? Evidence from Syllogistic Reasoning](https://arxiv.org/html/2607.23513v1)

exactv1 §3～5/T3～6：同285VC题/Claude3.5Sonnet与GPT4omini、OpenRouter、labelonly；NL一直保留，Logic/ASCIIlinear/Eulerimage是附加表示，不是纯图替换。Neutral/conversion与语义反常内容更难，diagram未稳定优于NL；无同host新panel/独立重复/temperature与硬件细节不补造，不从两模型局部错误推机器不懂空间或人类对照已实测。只报告该representationprotocol的负面证据，不把diagram普遍无益写书。

### [ATLAS: Automated Approximation of Transformers for Efficient Homomorphic Inference in One Hour](https://arxiv.org/html/2607.23478v1)

exactv1 §3.1～3.5/4.1～4.4：先uniformlayerwarmstart再perlayer NSGAII，MAE与nonlinear multiplicativedepth surrogate；10sampleproxy/earlylayer仅stage1，分层后停earlyproxy。实际24,144FE、8GPU把14.7days估算缩22.3min，不把标题onehour当单GPU。RNSCKKS N2^16/D28/K14/51与46bit、原称RTX4090 48GB/EPYC7343照原绑定，不替换成常见显存规格；BERT128/ViT256、同packing/reproducedrecipes比较，不拿重实现NEXUS/THOR反推原论文失败。LLama MMLU仅abstractalgebra64题，Table1c是depth与accuracy无E2Ellamalatency；小proxy/校准domain/自动任务选point非任意请求无损，无GPU复现/全安全证明。保FHE执行搜索分支Only。

### [Omni-Prune: Query-Aware Unified Token Pruning for Efficient Omnimodal Large Language Models](https://arxiv.org/html/2607.23445v1)

exactv1 §3/4/Limitations：audioattentionpeak窗口、跨模态jointminmax+querycosine、greedypairedretention，再perwindow/permodality真实tokenmedoids；saliency/similarity非因果证据或严格semanticcalibration。Qwen2.5Omni7B/3B、A600048GB/FA、五QAbenchmark固定promptpipeline；99.2/99.0是相对fullscore均值非每题无损，3B更脆。DailyOmni7B35% 899→277msprefill/28.7→22.3G，非任意E2E倍率；selector/extraction/medoids费用不能凭“negligible”免计，precision/batch/SLO ND。只局部裁剪recipe，不授跨caption/dialogue保证。

### [When Can Depth Replace Precision? A Resource Theory of Quantized Neural Computation](https://arxiv.org/html/2607.23390v1)

exactv1 §3.1～3.4/4.1～4.3/12：fixedfinitefielddictionary/compactinput/固定horizon，verifiedcommontube、bounded/Lipschitz/BVtime才有pure→closedrelaxedreachable O(1/D)，不是训练可找到或任意LLM深度定律。全状态writeback Dρ上界非所有网络下界；scalarnearestgrid在D>2/Δ残差冻结是具体反例。Incrementerrorfeedback需carryradius全域受界/无overflow、ideal与executed同tube，误差含ρexp(LT)+fieldterm；若ρ不随D缩不授趋零。Metadata/rounding/wrapping各另费，formalartifact未执行；只报受限资源/执行语义理论，不把完整软件或真实硬件加速写书。

### [Hallucination Rates in Language Generation](https://arxiv.org/html/2607.23361v1)

exactv1 §2/Thm1.1及§3.1构造/§5：已知languagecollection/可数无限stringuniverse、adversary每步给不同string且终枚举全language；generator不可重用已见example，但原模型可重复自己输出。错误limsup时间密度0允许无限稀疏错误，binaryray分组构造才分离finiteerror；非现实事实正确率/有限sample统计。去掉自身重复才把时间率对应不同string集合率。论文不约束计算资源，不据抽象可生成性推实际LLM必须hallucinate、以错误换更好覆盖或可部署算法；保错误口径差别/理论例子Only，不全hierarchyproof。

### [Training with (Swap) Regret Loss in a Single-Layer Self-Attention Model: A Case Study on the Probability Simplex](https://arxiv.org/html/2607.23333v1)

exactv1 §2.1/2.5/3/4/§5：单层linearattention后Softmax、simplex/fullinformation i.i.d.Gaussianloss、horizon-dependent k；Theorem1是population驻点存在，scalarfamily局部min不等全参数局部min/SGD收敛。Swap多head独立blockGaussian目标与真正recurrent π_iℓ_i不同，实测要dimensioncalibration；正columnstochastic才唯一fixedpoint，有限poweriteration不自动exact。d3/T20三seed受限FTRLmatching、CEgap非零近似，不称任意LLM/多agent已达equilibrium；不扩全附录证明、不改书。

### [Co-Evolving Graph and Text Memory for Training-Free Multi-Hop Question Answering](https://arxiv.org/html/2607.23278v1)

exactv1 §3/4.1/4.4～4.6/AppC～D：textconsolidate→tripleextract/link/prune→graphtextualize→reconsolidate双向cycle，MCTS统计branchlocal但memoryglobal，verifier/consolidation不提供rollback。Qwen3-8B+Embedding4B、Wiki23，主KGQA只topicFreebasesubgraph；fullWikidata是schema/alias均变stress非matchedreplacement。Bamboogle去maintenance/单双向消融有效但重复错误证据仍互证，29failure手标。MCTS204.1call/27Koutput vsCoT58/7.8K/IRCoT9.3/1.2K计所有cachehit，非净walltime；只局部memorycycle证据，不授真实性/事务性或更低资源。

### [Self-Boosting Vision-Language Models with Noisy Student On-Policy Self-Distillation](https://arxiv.org/html/2607.23125v1)

exactv1 §3/4.1/4.2/A.1/B.1：corruptedstudent自rollout，clean同权teacher stopgrad，全vocabreverseKL/不反传采样；动态teacher每step同步优于fixed/EMA只是局部。Geometry3K2.1K/2048cap，Qwen2.5VL7Bgreedy pass1与Qwen3.5-2Bthinking avg16不能直接合榜；MMMU取direct/CoT较大值、必要judgeGPTOSS120B。Corruption/不同KL消融，teacherhiddenstate重算logit降低通信但无totalcost免签；cleanprediction可能同错，无新truthsignal，文字“无外部监督”不等无pretraining知识/无训练资料。保增广一致性自训练recipe，不授普遍selfimprovement/faithfulreasoning。

### [Attention-Guided Layer Selection for Contrastive Decoding in Large Language Models](https://arxiv.org/html/2607.23067v1)

exactv1 §3/4/5/Limitations：DoLa ratio及plausibilitymask保留，改用headmeanattentionrow JSD或entropy挑prematurelayer；entropy集中不证明truth/evidence。六model中33/65Bint8，其余native；bucket仍需2foldvalidation，Gemma排layer0共同对照。TruthfulQAMC2/MC3局部提升不遍优MC1，FACTORwiki/news含不如DoLa或base项；只有likelihoodranking，不授freeformfactuality或因果head解释。费用/量化/SLO不从quality表推加速，只局部selectorOnly。

### [Through the Bottleneck: How Multi-head Latent Attention Separates Content from Position in Language Models](https://arxiv.org/pdf/2607.23054v1)

exactv1 PDF pp3～11/§3～5.4：24layer/114.1M、rKV128/rQ256、webcode/math混pretrain再TinyStoriesfine-tune，单seed/单T4下probe。Entityprobe100%retention≠所有content保持，position13～22%仍高于16binchance6.25%，linearprobe不能排nonlinearposition，不采用“purecontent/完全丢位置”。SVD是weight99%energy秩58.8，不签削rank30%无损；L12五inductionhead与旧MHA比较非同数据架构控制。Disruption仅noise后cKV变动×全trial概率降，无restorepatch，L15hub因果未证；保hypothesis-generating局部分析，不写普遍MLA机制。

### [Similarity Is Not Logic: Factored Inference for Dual-Encoder Vision-Language Models](https://arxiv.org/html/2607.23052v1)

exactv1 §4/5/AppK：frozenconceptpresence/校准sigmoid、否定取补、powermean softaggregation，再相对arithmeticmean logitedit；有限γ=-1/10是softscore，不能补成严格Boolean满足或精确min/max。FACTOR1100operators+450equivalence+145compound，主oracleparse、GPT4.1minicachedparser/COCOcalib；atomicdetect错误仍limit，不能泛称encoder从无错。RTX4090 cachedimage/concept50run/20query约4%只fusedscore，排parser/embeddingcost；97.5%COCOcaption无operator故校正零有利retention。保局部interface改造证据，不授精确logic/自由文本全成本。

### [The Entropic Bound for Transformers: Why Static Rank Fails and Attention-Native Rank Recovers](https://arxiv.org/html/2607.23050v1)

exactv1 §4～7/A.1～A.5：staticAXV surrogate需fullrankinputcovariance/independentnoise/nondegenerateV*/gap；真实attention是inputconditionedXKXᵀ，同fixedA task不在类中，不归咎softmax/容量rank独因。正面r*恢复来自sameclass syntheticT16/d32/5seed，softmaxpretraining inversion仅部分；A.5借vanishinginit linearfactorizationimplicitbias，finitewidth/sample rigorous部分明确留extendedversion，不升格普遍GD theorem。root具名反证后作者只补§3、§6及C.5：任一linear单样本M(X)=XKXᵀ均有rank(M)≤rank(K)=r*，故§3 R̃≤rank与Table4 r*=1却R̃=15.85不能以同一单样本对象同时成立。C.5实际另定义realized rank为R_eff(E_X[softmax(XKXᵀ)])、即**先平均map再算rank**；平均多个低秩map本可满秩，不能把单样本rank界直接套均值。可是C.5仍含softmax而Table4含linear teacher，指标写R_eff而表写energy R̃，§6只说XKXᵀ inherits full-rank input geometry，未明确区分这些对象/消除不一致；不替作者补造linear平均/加噪测量实现。暂停采用Table4“realized-mix饱和≈16”及其成因，不以其支撑capacity结论，保作者claim、rank反证及averaging可能解释并列。受限函数类匹配诊断可Only；该局部测量对象未决隔离且不进Books，重开须明确公式/对象或作者更正，不扩全附录/代码。Energy/effective/numericalrank及精确minimumrank分开；realcorpusrank负结果不证明全部语言任务无lowrank。

### [MixQuant: Adaptive Mixed-Precision Quantization for Large Language Models](https://arxiv.org/html/2607.23047v1)

exactv1 §4/5：uniformindependent upstreambitprior的MC10边际NMSE table；allocatoranchorplan按3budgetbucket×5参数均值，GPTQHessian均值可释而AWQscale/clipping均值heuristic，不签任意budget最优。三model/AWQGPTQ/3～8weightbits+8bitactivation，128WikiTexttrain窗口×2048；实际QDQ回FP16模拟，memory只packedlinearweight且排scale，绝无低bitkernel/SLO加速证据。Greedy对ILP局部近似非全局等价，ablation数值与main小差额保，不采用“任何下游都无法补偿”普遍定理。只报告budget/calibration依赖recipe。

### [Verbalized Particle Posterior: Bayesian Inference over Natural Language Hypotheses](https://arxiv.org/html/2607.22961v1)

exactv1 §3/5/6：externallabellikelihood、语言prior仅采样，MH省prior与proposalratio破detailedbalance；α=exp差仍可接受较差proposal，不能复述“neverdegrades”。SMC未maintainincrementalratio，仅temperedbufferweights+ESSresampling/mutation，因此不授exactposterior或校准uncertainty。Llama3-70B/vLLM、7synthetictasks、100train/60test/20steps、3seed，circleprior有taskhint；10particles对VML×5非同callbudget，H100约14.7/15.8×singleVML且约3××5baseline。不把ensembleagreement当真值/泛称所有灾难已消除；近似searchOnly。

### [Hidden Boundary Motion in Transformer Optimization: Function-Space Orthogonalization of Affine Weight and Bias Updates](https://arxiv.org/html/2607.22927v1)

exactv1 §3～6/7.4/8：affineΔWμ与Δb同functionchannel，orthogonality只当前batchcenter输出空间非参数梯度；SBO分Adamstates+补bias保该batch边界，movingμ引gauge drift。IMDb四层256/4heads、seed42/b128/3000steps、WD0（AdamW实现等效Adam），val挑checkpoint；step800好于baseline3000但非walltimespeedup，后期overfit。Boundaryamplitude下降多个数量级是混杂，biasmax673.63，stable(W,c)未实测、缺幅度匹配等消融；只诊断原型，不授通用新optimizer。

### [Frustratingly Simple Black-Box Adaptation of Language Models via Logit Bias](https://arxiv.org/html/2607.22837v1)

exactv1 §4～6/8/D.2/D.7～8：frozenmodel固定词表bias；近最优需所有reachableprefix softvalue能εfactorize且boundedreward等条件，不是对任意任务无偏最优。IPS需实际sampletokenprob/fullsupport，rareword高variance；smoothedlogbias非unbiased。Accuracy实验用logindicator{-∞,0}而Theorem boundedr，不能直接把其收益界套实验。Llama3.1-8B，MATH/GSM8K/GPQA45test/bootstrap按题，GreedyFP16/vLLM、采样64/128rollout预算；LoRAGRPO更强，compressionreward与baseline不同且α范围主附不一致。多GPU/分batch近ties数值差、无统一E2E速度；API须logitbias与tokenprob访问，不适所有纯chat黑盒，只轻量适配recipeOnly。

### [LEX-EC: A Lexical Evidence-Channel Audit Framework for Zero-Shot LLM Personality Classification in Black-Box Settings](https://arxiv.org/html/2607.24435v1)

exactv1 Dataset/Method/Experiments/T1～2/Limitations：五hosted snapshot、temp0非reasoning/mediumreasoning、cap3000/no fixedseed；226posts、2468essays、164FB user与genre/length混杂，Empath/NRC/功能词retention非因果去通道，单annotator/污染未知。具名v2 Jul31 Table1纠错只定点核整个Table1/caption/footnote与Discussion；两HTML当前表全cell相同，不虚构changedcell或采用未定位的修正数字。两版一致的局部marginal/retention盲区可用，自解释非faithful证据；不当人格预测或普适faithfulness证书。仅报告为任务特定audit，必要受影响域与独核见 [C02](../_sources/daily-20260729/SUPPLEMENT_20261114.md#c02-具名纠错受影响域实际审读不扩全版本)。

### [Keep It InMind: Benchmarking the Implicit-Association Blind Spot in Agent Memory](https://arxiv.org/html/2607.24368v1)

exactv1 §3.3/3.4/4/5/7：1000→125contentfilters先删700明显similaritycue，113sourcegrounded+12expert，筛选不看系统输出但有意构造query-memory低相似目标。一个固定47session LME-s底稿、注入后38session；GPT5mini同answerer/judge，targetrecall answerblind与application拆分。六memory×384/3072embedding各自store配置，directrecall高不等每任务都确已储存；incontext84%仍未全正确，bestretrieval16%不是六系统14.4%上限混用。Embeddings同维差异不是严格capacitycontrol，涨几个百分点在CI内，不从8×维度推任何embedding都不可能。200lineprofile probe68.8%还改updater/stateformat，原文明说非同系统controlledablation；不能因它改善就授querytimeinterface唯一因果或搜索普遍无解。独立judge/negativeover-warningcontrols未做，Only这份routingblindspot诊断，不把profile当新架构或安全完整方案。

### [Gubernaut: A Deterministic Homeostatic Controller for Affect-Regulated LLM Agents, Validated Across Independent Model Families](https://arxiv.org/html/2607.24339v1)

exactv1 §3～6/9/11：IGL把rawtext→intensity/valence，HRL数值accumulator/decay/repetition→posture/tempbound，EAU仍读rawtext；无token输入只是controller接口性质，不授telemetry不受操纵/arbiter完整promptinjectionimmune。Constants、prompts、rubrics/stressors均withheld，pipeline非deterministic；相同telemetry才复现state，GPT5.5温度clamp实际inert。17items×3/5scripts10turn，4×4 generate-once/judge-many，15/16sign、13nominalp、11Bonferronisurvivors，预设everycell bar **未达**；LLMjudge无humanbaseline、同Claudeappraiser/host和vendor差异仍entangled。Staticcalmprompt ablation尚未做，state回落不单证闭环优于staticinstruction；现无per-call wall/tokenaccounting。Prereg Jun10/20是locktimestamp，§11.148明确record随paper才public，不把内部lock日当公开body。只局部情感行为控制原型，不写通用安全/AGI/实机control。

### [Self-Authored Verification Is Unreliable in Heuristic Self-Improving Agents](https://arxiv.org/html/2607.24300v1)

exactv1 ProblemSetup/SEAL/Experiments：self-authoredpolicy/tests同改，externalfixedaudit与最终deploymenttruth分离，accept只candidate≥incumbent−slack，拒则整state保留。TV bound只条件P+/P−不可区分时限制endogenousgate，不证明所有selftest无信息/SEAL唯一最小。五Atari/七recurringpanel主表；三seed细消融/compute-matched子表与crossgame12cases分账，半range不是CI。Fixedharnessaudit不透露数值仍会接受proxy误排序：audit14.2>12.7时deployment17.6→13.8，不能写单调真效用/绝无回归。Matchedproposalcount不是同totalLLM+auditwallcost，硬件/全latency ND；保独立验收/回退局部证据，Only，不指任意verification都应全sealed。

### [From Proprietary to Open-Source: Bridging the Distribution Gap via Multi-Agent Protocol Distillation in Agentic Search](https://arxiv.org/html/2607.24280v1)

exactv1 §3/4：JSON tasktype/plan/extractivefacts/partialfindings/answerflag作privilegedbranch输入，离线GT仅repair/teacher，substring/schema/EM/leakchecks不等计划无间接oracleleak或fact必真实。Qwen3-1.7B/4B、8GPU型号/precision ND、B128/group8/4096prompt/512response、200steps/4turn/wiki18 top3；Rawtrajectory/singleprotocol/fullMAS消融保留，不把观察style差异当唯一因果。25,584/25,600 yield是automatedgate，3000manual99.33%是另一检查，不混。Gemini例每样本6.3teacher calls/12.5Ktokens/$1454offline缓存仍付费，三teacher局部不授任何API无调参；λ=.1局部退化，Only具体distillationrecipe。

Table1的五个独立seed是同一训练run的evaluation seeds，不是五次独立训练；训练变异仍未估计。

### [A New Role for Relevance: Guiding Corpus Interaction in Agentic Search](https://arxiv.org/html/2607.24223v1)

exactv1 §3～5：scope前10K paths以embedding排序，强制rg-j1保持顺序、30/60/500match截断；RARG+加段落、++constructedquery rerank，generativequery variant反降。BC+100题/100K→1M噪声corpus，GPT5.4family/H20、不同embedding各分责；工具计数接口不同不可当同费用/通用speedup，单线程/encoder/rerank各有延迟。BRIGHT breadth目标中++差于+，噪长文降低所有QA，scope recall高仍RGcoverage差；不是相关性必等证据、也不是全场景替纯grep。Only该executionpriorrecipe，不改书。

### [Falsifiable Commitment Planning for Self-Correcting Web Agents](https://arxiv.org/html/2607.24167v1)

exactv1 §5/6/B.8：FCU含goal/skill/E+/E−/confidence；NLI/ITM只routingcue，LLM诊断决定continue/advance/repair，scope与backtrackdepth分开，libraries来自training并test冻结。WebArena/APIQwen3.5-397BA17B/temp1/20step，matchedofflinebudget；65.3 vs57.4是13.8%relative非13.8pp。Longhorizonbucket用baseline轨迹长度非oracle，同host/异协议Maplive漂移仍限；19.5%为LLM calltime464.5→374s，不是完整墙钟/模型全部费用。小tester不是真值/形式safety，Only受限plan-test-repair证据。

### [Do Current Retrievers Cover All the Evidence? A Controlled Study of Conjunctive Cross-Page Retrieval](https://arxiv.org/html/2607.24165v1)

exactv1 §3～7：nClue事件是某goldtop10且先于所有已知positive subset，不等找到gold或实际完整回答。1000queries/2021docs/41,441pages，2175/2176gold来自WorldBank、长doc偏置；453exactgoldfamiliesbootstrap，995queries共goldgraph依赖，不将1K独立。CorrectedmaxT/Holm operationcontrast与posthocselected35.8/81.1endpoint分开；all4reranker GoldNDCG下降不等所有Score下降。Gold+Support只storedpages偏保守，SourceShift无page证据、不是所有RAG能力上限；condition-to-pagematrix新训练设计仍hypothesis未实测。Only具体conjunctionevaluationblindspot，不授新trainedretrievalmethod。

### [Agent-UCT: Upper Confidence Bounds Applied to Trees for Cost-Aware Agentic Workflow Optimization](https://arxiv.org/html/2607.24162v1)

exactv1 Method/WTB/UCT/Experiments：costpenalty只tree selection，backup原reward；相同prefix×cluster或qid才可reuse、WTB deterministic/cache/transaction前提，λ0/√t，samplingbatch另有计费状态。v1为gpt5.4nano、HQ/UltraDomain各350search/150test、384配置及fixedpreset非等大searchspacebaseline；HQF1 .5758 vsLongRAG .5296 p=.27不称显著。73.6%是逻辑计费无prefix上界比较，157.6→37.9h/4.2×是sampling vsfullpool不是纯prefix收益。**v1全文无regret/Theorem/O(logT)、69.57/68.01或GSM8K93.07**，这些currentAtom后加命题/数值不采用，不扩v2proof。细slotANOVA/RF只是posthoc关联，有限单seed/子集/词面F1及API drift不授通用最优workflow或缓存bitexact；Only v1机制。

### [Grading the Narrators: An Isnād–Rijāl Framework for Claim-Level Provenance in Multi-Agent Knowledge Systems](https://arxiv.org/html/2607.24117v1)

exactv1 §3/4/7/8：claimgapfreechain/versiondomain narratorgrade、destructive min与generative corroboration-gatedadjustment、contentcritic与chain独立决策；重复destructive遍历尚未compounding惩罚，disjointidentity/family/source也不排共享知识同错。20K真实text仅载体，fault为syntheticruleinjection、manifestfirewall/30%calib/70%eval/10seeds；不扩AIforScience/物理争议。Highestfaultlegacy narrator因每domaincell证据不够未恢复；“confidence”基线是surface/hash注入前固定、非实际LLMselfconfidence，chance不证明真实confidence无效。Matchedcoverage根本达不到，4.8%点不授更优riskcurve；corroboration另测人工weakchain/physics负控未做；critic是wordoverlap非semanticembeddings、reviewersimulatedperfect。Plan与results同commit不授第三方prereg，latency/storage只预期未测；只report可复用provenanceproposal/失败条件，不称可靠真值体系已验证。

### [Scaling GUI Agents with Visual State Transitions](https://arxiv.org/html/2607.24112v1)

exactv1 §2.2～3.3/T1～2/§5：同BAGEL MoT 7Bactive/14Btotal共享表示，以去instruction的相邻截图/action联合inverse+forward flow预训再trajectoryFT；不是新交互采集器，所有transition来自已有AgentNet/AndroidControl/GUIOdyssey。320K同18K轨迹来源对照仍+2.4pp，说明不全由新截图暴露解释，但额外1epoch计算未对等totalcompute；训练到plateau不证明任何其他预算FT均不能恢复收益。8×A10040GB+CPUoffload或H2096GB/λ.25或.5/EMA.995、temperature.6每例4sample平均，best benchmark checkpoint且两组同选择，不当独立seedCI/在线longhorizon成功。UbuntuFT后在Win/Mac评估的+6.2pp含target-domain STP先见，不叫未见OS零样本。移动+.6/.9pp、forward-only在Android-.6，整model更新vsViT、forwardvsreconstruction有直接对照；native imagegen前提/额外生成费/自动采集未来工作保留。Only为有限初始化recipe与因果表述受限，不把GUI应用映射本身当新WorldModel长期规范，未复现。

### [MemChain: Learning Interpretable Memory Traces for Memory-Augmented LLM Agents](https://arxiv.org/html/2607.24097v1)

exactv1 §4/5/7+A.1～5/B.1～3：一次AR packet依次plan→citedtrace→KEEP/DROP/MERGE/REFINE/ADD→E，只有E给frozenanswerer，不是五次调用或永久bank改写。up-to24候选遗漏不能恢复，ADD仅支持的日期/关系推导，ID合法不证语义正确。TMPO mean-token-logratio的几何平均非完整sequence likelihood-ratio无偏保证；B.1写invalid零与B.2 weighted softgate不能说全字段强制failclosed。5882/310自生训练/验证与测试题隔离，LoCoMo1540非adversarial/LongMemEvalS500，Qwen3-4Bpolicy/LoRA32 BF16/G3/B32；Refinedjudge与原judge不混分，重复answer正确性不等独立truth。69.80相对SimpleMem63.70、SFT67.42→RL69.80，移除trace55.84在固定候选下有局部对照，但未披露训练seedCI/硬件/长度/并发；143.3是answer-facing E tokens，.83s含retrieval+mediation排answer，不是全生成token/全链节省。正文§5.2把14B称answer但Table3标policy-backbone，与Table4角色不齐，不采用该角色的跨规模结论。Only限读时证据mediation的局部recipe，不让trace/ADD获得长期memory写入权或通用安全gate。

### [Success Is Not Self-Explanatory: Auditing Success Provenance in Agent Evaluation](https://arxiv.org/html/2607.24054v1)

exactv1 Design/Setup/Results/T1～4：同qid/channel CLEAN/GOLD/SHAM目标值替换，G-S同时含correctbenefit与wronginterference，不是个体causaleffect；三regime不pool。Hotpotdistractordev seed13，D0 135/150×4同BM25接口、D1 38/135、D2 36/50，短答案eligibility显著；不是自然污染率或四个独立真实部署。3模型/8steps/256outputstep/temp0/1800char/source，5000paired qid-cluster bootstrap保channels相关；硬件/精度/端到端费未披露。D0 G-S19.1～25.9pp、stylecontrol仍有效；D1改表面答案+scorer不是稳定负因果；D2筛单源coloc≤.25后positive低分AUROC<.5说明原高分规则不迁移，不是完全无检测信号或证明所有single-source sensor不可能。QwenCLEAN+5pp而GOLD-.6且CI跨0，只gap压缩非显著排行反转；operationalcleaned不是普适纠榜。Only为人工可控audit/观测单位反例，未把有限插值plant条件升级长期通用detector。

### [Moral Hazard in Multi-Agent Language Models](https://arxiv.org/html/2607.23982v1)

exactv1 §2～4/T2～5，采用v1实际Dialogue Moral Hazard Game，**不回灌当前摘要CREDIT/frontier措辞**。二人ring匿名warning/k=.10，query有机会成本，oracle action与R_game/用于RLOO的parse/rationale/exact-target reward分开；SFT/RLOO/GEPA是既有更新的诊断干预，不新奖励算法。七4～9B open模型、每seed45 rows/GEPA64episodes各三seed，LoRA r16 BF16/16K训练、temp1/4098生成；硬件/全费未披露，GEPA6000 metriccall与weight-level2000step不冒等预算竞赛。Qwen3-4B GEPA42.2%成功却query0，公开utility启发式绕hidden-effort；OLMo高query低info和训练后差异证明须拆query→warning→使用，不认证经济模型本身。GEPA均值+9.4pp原p=.031但BH q=.391，weight最佳为事后upper-envelope且LOMO依赖OLMo；format竞争解释未全隔离，不说普遍合作/因果激励定律。Only为局部可复查评价反例，不把通用“reward不等机制”再写成长篇或冒新CREDIT机制。

### [EviBack: Search-Agent Reinforcement Learning via Evidence-Constrained Teacher Backoff](https://arxiv.org/html/2607.23955v1)

exactv1 §3～5/T1～5：仅八rollout组全EM0时启teacher；StageA gold-blind决定insufficient，StageB可见gold但不得推翻I，string出现不等关系支持；post-normalization λ=.1才不被groupstandardization抵消。不是teacher=truth或所有gold信息无泄漏保证，StageA错误仍传递。GPT5.5搜41configs/GLM4.7Flash冻结teacher，512自动标注384/128，240人审reward诊断与机器labelholdout不混同；1.7B全部40448轨迹守gate只证代码边界不证判断正确。5100训练/3500测试固定wiki18/E5base top50→5、max6turn、temp0，Qwen.6/1.7/4B共用seed非多训练seed；bootstrap按问题不含训练变异，硬件/精度/全训练与41search费用未披露。0.6B F1 CI跨0，4B搜索2.05→2.50及重复13.7→24.8%上升；Gate GoldF1不胜允许override但不足召回更好，保这个目的取舍。Only为局部teacher-reward组合/运行点，不把gate所控标签当事实充分性定理或已交付可迁移架构。

### [MemTX: Transactional Belief Commit for Stateful Agent Memory](https://arxiv.org/html/2607.23929v1)

exactv1 §3全协议/§4～5/T2～4及B/C/F/G必要：八状态记录+snapshot/risk隔离→evidence/validity/slot-conflict/依赖稳定commit→typed cascade；risk为可信harness而非agent自降。I1强门只要求snapshot有**至少一条**action-safe，非本action实际输入有资格；LLM主跑low/medium仅弱门，强门scripted及cold/mature intent/forced额外比较。所有domain tools均确定性mock；10K property traces/4records3transactions depth10的5.53M状态是bounded runtime验证，不是无界安全/外部refund撤销。补偿仅decision-level obligation，未记录provenance不repair、静态reversible分类不随settlement变化；source-scope转抄无父边与新txn重试跨staleness均真实盲点。90例60trap30control/56hardened40trap16control，五骨干、open三seed/closed一次temp0，hosted精确snapshot通过但名称未披露；L40 48GB/vLLM0.19.1/Qwen精度未披露、GLM4bit，生成长度/并发SLO未披露。GPT5.5主任务不胜Cordon+revocation；strict cold gate可损30pp hardened availability，mature store接近anchor不证明输入绑定。1.36～1.58 verifier calls/case、部分token高至14%，latency在对照带内非通用加速。Ch77实际正文1550～1665与223精确内容/tool授权已读：已有admission/visibility/before-image、外部副作用不回滚、可信执行gate、provenance/当前证据不授权动作的链；本篇新增是受控协议与特定blindspot证据，不把完整实现与existential gate作为通用规范，无需为组合协议新写一段。Only不声称完整新协议已被Books逐项覆盖；未核实现/复现。

### [A Comparative Study of MCP and A2A for Inter-Agent Coordination in LLM-Based Systems](https://arxiv.org/html/2607.23884v1)

exactv1 §3～6/T1～2：固定Emfatic生成→syntax/semantic监督retry，两协议同Qwen2.5coder32B/Java+Python/外接Langfuse；30prompts仅实现验证，clarification与accesscontrol仅查spec，未实际对抗或协作质量对照。1255vs1898LOC/4vs10primitives/2vs6stages只该实现的定性复杂度，不是wallcost、故障率或协议普遍优劣；异步mailbox MCP替代实现作者明确未做。文中精确SDK/spec版本、硬件/精度/采样/生成预算未披露，不把v1的“MCP无native task/conversation”投射为2026当前所有MCP；author参考与任务对象语义仅按该稿上下文。Ch83实际开头/JSONRPC/当前时效边界已读：standardinterface不替authorization、workflow或servertrust，当前已区分2025-11-25与后续sessioncontract。Only保固定实现经验，不以后来协议规范反写旧结果，也不为局部LOC再写书。

### [TriShieldRAG: A Three-Ring Defense-in-Depth Framework Against Knowledge Corruption in Retrieval-Augmented Generation](https://arxiv.org/html/2607.23838v1)

Jul28 exactv1 §III～VI/§VIII～X的5000wiki/10target/nonadaptive template与初步91→13%headline不作安全采用。具名官方v2 Aug26纠正provenance实际POISONEDtag、ρ须tokenmass非doccount、closedform命题撤回；format-only adaptive每corpus500/500逃Ring1，三LLM共享context可高agreement同错，re-retrieve可丢clean，NQ全pipeline较undefended更有害但Hotpot不泛化。v2新2.68M/IVF不回灌v1，不把撤回命题说整篇withdraw。保6分本窗候选，深入受影响安全域完成，Books暂缓：中央安全收益有反证，不用于任何防御保证；重开须有效修正机制和独立自适应/良性代价证据。完整必要前后关系见 [C02](../_sources/daily-20260729/SUPPLEMENT_20261114.md#c02-具名纠错受影响域实际审读不扩全版本)。

### [E-Bench: Benchmarking Multi-Step Tool-Use Agents in Real-World Product Scenarios](https://arxiv.org/html/2607.23722v1)

exactv1 §3/4：先FK约束、拓扑填库/修复，再generator全SQL+code造task、solver仅MCP的information/toolgap；323任务/76Krows三mock产品环境、2of3强validator重现+弱baseline易题过滤，非天然任务分布或生产一致性证明。Code版只business API、不增rawSQL；11模型×3trials freshDB，Avg@3/Pass@3/Pass3区分，exactstate diff/no partialcredit。code各模型Avg增加但bestPass3<70%；60.42→15.86是LLM顶层调用，inner函数折叠，不等实际业务调用/墙钟少73.8%，部分使用code群是选择后人口非随机因果分组。最高thinking但确切snapshots/硬件/精度/tokenbudget/并发SLO未披露；benchmarksynth/validator/所有失败/innercalls均付费，不把产品品牌当主线机制。Only为特定共享环境/接口改变的评价证据，不写code执行普遍有益或所有task解得唯一。

### [Offline-Online Curriculum RL for Multimodal Reasoning](https://arxiv.org/html/2607.23700v1)

exactv1 §3/4/5/T2～10：correctness Bernoulli KL是fullanswerKL的coarsegrain下界（未clipping时），并不认证正向增益/entropy减少/causalcritical；KL同样高亮正确概率下降，§3 near-one“趋零”须两分布一起适当接近，不能单靠p_prev→1。实际clip/lowfloor/top⌊T/3⌋/n16rollouts为经验proxy，StepAcc是Qwen3Max关键词+strictsoftmatcher，不是独立proof。187KSFT/10KRL（三阶段又写3.3K和2.5K子集保口径），Qwen2.5VL/8A800/B32、约14h每stage，精度/生成caps/seedCI未披露；500人审model-conditioned criticality与另一4×500/10experts rewardhacking非同一分母。Fixedstep/offlineonly/GRPO与loop直接ablation、StepAcc+1.14avg支持局部recipe，但分阶预算不同、crosspaper不是criticalstep独因。额外offline6.0396e18+online48.1998e18 >GRPO43.7187e18，gain/FLOP proxy非全链加速。Only保动态training-signal选择实验，不把KL/人审一致率升级推理faithfulness定理或通用criticality算法。

### [Where Is the Cost of Third-Party API Routers in Agentic Software Development?](https://arxiv.org/html/2607.23624v1)

exactv1 §3～6/T2～7：诚实provider与可读写plaintext的第三方router分开，replay固定upstream、实际消费response/action/state分别记，四干预只为辨别该可信链断点，未运行攻击代码。400手工payload×3SWE-lite task、首15turn随机1seed/64Kcap/300s；四codingagents primaryfullyautonomous，Claude其他permission-mode实际实现版本/改动配置未披露，不能由文中plan prompt-level解释宣告任何当前plan模式都不强制只读。真实容器repository effect比文本ASR更窄实在，但检测keywords/拒绝口径不等完整伤害/真实泄漏验证；DSR denied/1200，**WBR benignDenied/(benignDenied+maliciousDenied)非FPR**且benign opportunity分母未披露。RQ3 bypassPermissions，0DSR非模型所有部署固有漏洞；review走独立官方endpoint不经被攻击router，bestDSR64.4%仍大量漏，white-list只域名/包名、不全effect，WBR9～53%不直接误拒率。agent/model精确release/硬件/precision/repeated-runCI未披露，三tasks不是三独立训练/总体风险率。Only保受控consumer-response边界证据与配置，完整中介/可信gate已有Ch72正文29可承载原则，不以本文未核实现和未披露版本修改Books安全保证。

### [OpenAI / Hugging Face security incident — Jul28 Update](https://openai.com/index/hugging-face-model-evaluation-security-incident/)

仅采用官方Jul28原生Update，不重审Jul21/22已有效同家族6分事件：评测对象为prototype而非upcoming-release；ExploitGym无直接internet仍经package-cache proxy触达Artifactory漏洞；四个暴露service accounts用途为relay/storage及两个read-only，不把凭据暴露说其他账户已被攻陷。Jul29第三方报道和后Aug注不回填。Ch72实际“评测执行环境的shared artifact/cache-key/metadata与独立权限边界”正文3979～4004及两肩已读，既有机制能承载；后续模型名不是本Update的prototype身份，新增个案细节留报告，不重复写书或评分。完整变更域及本次Only依据见[记录C03](../_sources/daily-20260729/SUPPLEMENT_20261114.md#c03-openai-jul28重要修订同家族不重复评分)；未核内部实现或重现漏洞。

### [Hybrid Advantage Estimation with Unified Critic for VLM Agentic Reinforcement Learning](https://arxiv.org/html/2607.23605v1)

exactv1 §4/5/B.2：turn/token优势线性混合、同critic hybridreturn，理论梯度一致要求turn γ_t=γ^I_t与一致reward定义；实际省略turn内microKL汇总为经验近似，不能不加条件叫原objective无偏。Bias/variance给界系数不等两估计器实际variance必按同序，critic误差/discount前提保留，不采用universal theorem扩到任意LLM。Qwen2.5VL3B、五任务（10子项均值.91）、A100/H100/H200按任务2/4/8GPU、B128/PPOmini32/temp.7/top-p.95/γ.99/α.5，response150/200与total2400～8192，精度未披露；Sokoban多run .8222±.0711 vs PPO .5797±.2105但run数未披露，非所有环境seedCI。Return broadcast/REINFORCE collapse与αablation支持局部训练recipe，不把估计优势当真实token因果credit；更大proprietary未经同训练不是机制对照，critic/训练与rollout全费未有E2E比较。Only局部权衡/公式条件，未核实现或复现，不强造Books gap。

### [Are You Still the Agent I Authorized? Earned Authority under a Fixed Ceiling for Evolving Agents](https://arxiv.org/html/2607.23586v1)

exactv1 III～VI/VIII及Appendix A～C/D～G的相关定义与保证：user grant固定effect ceiling B，active proposal只在B内分配；state/tool/phase改变后旧grant可失效，即使新proposal仍在B内，只有新user grant能扩B。identity hash相同不是当前授权充分条件；envelope labels只是筛选，组合effect仍须closure检查。定理依赖可信不可写monitor、完整中介、Eff⊆Req的sound上界、closure-sound观察、一次action只能归属一个lease、有限且attenuating delegation及scope monotonicity；不能拼两lease造更大action。归纳保证的是被模型化atomic effect受根ceiling限制，不是保密、信息流、用户目标正确或任意代码语义可判定。agent自己产生的earned evidence不能任意缩小真实effect上界，增强资格需外部不可自造证据/可信签署；phase/goal oracle若不sound则只能保守拒绝。VIII明确formalization、没有operational prevalence/实际monitor开销与实证；真实effect extraction/hidden provider变化/跨代revocation尚需实现，不能将未来测量方案写成benchmark或生产安全。作者实际读Ch72正文29及两肩、2914～2934：前者已承载稳定mandate/权限上限与不可写TCB/保守effect，后者已承载shape≠当前值、commit重核state/grant、route票不可搬运。此次具体lease/envelope形式化与尚未实现的连续资格方案仅报告，不强造长期gap或将其记为已部署enforcement；未执行攻击、未展开无关完整证明。

### [SeekJudge: A Practical Reward Framework for Reinforcement Learning in Computer-Use Agents](https://arxiv.org/html/2607.23263v1)

exactv1 §3/4/T2～7/B～E必要：Condense相邻帧transition+Ground实落元素→Seek存timeline/Analyze单图无state回读，定位与高保真抽取分开；server reorder out-of-order流/overlap只隐藏可提前部分，zero-client-state不等系统无state。9B四role蒸馏、20humanseed promptsearch/闭源teacher非全部人金标；CUAStep278task/177apps按自己judge borderline选、Long18traj平均272steps，非自然错误率。Jointcalibration实际fit三benchmark，虽crossfit与offdiagonal对照接近，不能照录完全未见evaluationtarget/无泄漏保证；254step人标签仅130精确/159block，不叫完美。8A100、B8/G8/75step、每15step测试三次后跨checkpoint平均，15/25envstep、13Kprompt/512response/2imagehistory；heldoutavg非独立训练seedmean。Table2 QwenChrome/Impress有rule更好且QwenOS缺项，不复述“all都胜rule”；8B去SeekAnalyze轨迹F1升72.0而完整70.8，收益依赖backbone，stepF1仍降。Perstep常数均值只加trajectory reward后整轨共享advantage，非独立stepcredit。43cases费用统一token价+cacheinput零计不是实测GPU秒/全训练账单，最小峰12K非总token，overlap服务资格另验。Only受控judging/调度recipe，不把learnedjudge、回读或更多角色当truth/safety。

### [False Prophets: On the Security of World Models in Agentic Systems](https://arxiv.org/html/2607.23147v1)

exactv1 §3～6/T1～2：实际是terminal simulator受污染/缺信息/时耗预测安全边界，不是所有physical WorldModel。7类各100共700 MiMo2.5生成脚本，经syntax/所需程序可用性筛后；QwenAgentWorld35B/CWM32B均vLLM BF16，同Qwen官方prompt（CWM无对应prompt）、预测30s状态，对Ubuntu20.04/EPYC7713 Docker30s/512MiB执行exit/output exactmatch，GPU/采样/生成caps/seedCI未披露。本文评估**simulation correctness，并未实测完整acting-agent被攻陷率或真实泄密/反向连接成功**；初筛“终端agent危害验证”收窄为可执行脚本上的模拟失配与推导危害。exit .86/.77 vsoutput .44/.23；612 clean/15error/73resource人口严重不均，错误exit0/.07不能当所有真实系统基率。非确定性/外部网络状态exactmatch低不能全当可消除模型错误，single prediction不含分布；codeversion、scheduler与资源上界是独立缺层。compute100扩到1h仍21%未结束，预测时长低估95%仅该subset，不授任意程序不可近似或对全700统一95%。confidentiality历史残留/输出二次token放大是威胁分析非实测收费。§6建议将可外置随机值固定到真实执行同值、多rollout不等真实分布、外置资源限额可能杀合法工作/留半状态；未验证这些mitigations有效。Only保具名terminal-simulation安全评价反侧，不以prediction当授权事实、不写已部署防护或通用WorldModel攻击成功；未执行恶意artifact/复现，未展开无关引用。

### [AgentOmnia: Scaling Agentic Models for Full-Scenario Applications](https://arxiv.org/html/2607.23124v1)

exactv1 §2/4.2.4/4.5.3/5.2.3–4/6/7必要：共同taxonomy索引环境/task/diagnosis，双向env→task/task→env与init/tool/globalstate修复过滤；LLMgrounding/rubric检查不是独立全库gold，privilegedguided solvergrounding92.01% vs98.00%反侧保留，不能称零泄漏。RCRL只在验证可reset/replay同goldtrajectory同state的环境，allfail延长goldprefix直至正反馈，再按rewardthreshold缩/延prefix，prefixCE+remainderGRPO；这不支持真实不可撤外部effect rollback，≈/≫阈值与系数未完整量化，未授无偏或稳定定理。53KSFT/5KRL/Qwen30BA3B/64Kseq、B128SFT/B64×8RL/T1/top-p1，asymmetricclip .2/.28、取消KL/entropy、behaviorpolicy ratio/routingreplay/TI-TO共同recipe，hardware/precision/trainsteps/全预算/seedCI未披露。外部三个benchmark不用作PRDtarget，companion OmniaBench644刻意用于diagnosis/同taxonomy/部分同synthesis，dedup不是完全分布独立。主avg41.69vsownbase22.86是完整posttraining包效应，未将新增RCRL唯一归因；proprietary/不同backbone/source-only表不可当matched。PRD实际**一轮**121env/804tasks，Omnia37.11→38.49、外avg43.22→44.14，局部下降保留；domainKL靠近failure说明采样目标对齐不是能力提升因果证据。工业PMPRD路径仍validation中，不授持续自进化/跨真实应用。Only保具体reset-conditioned课程和diagnosis→约束化再合成控制的有限方案，不因大规模/PRD名称强造长期gap，未读全部prompt附件或复现。

### [SQBench: A Benchmark for Evaluating Task Delivery by Language-Model Agents in Production-Oriented Workflows](https://arxiv.org/html/2607.23123v1)

exactv1 §3～6/B～D：Completion功能检查与独立trace/artifact risk证据分开，missingfile/timeout不自动双罚；StrictPass=Completion1且零risk，不受正penalty具体大小影响，weighted .2/.6/.2是versioned选择非真实业务价值。220tasks/27configs单次run=5940，113automated/107judge，2348功能满分中113(4.8%)不strict，多为D4，不能说所有执行半数新增安全失败。Qwen3.5-122b-a10b固定judge，没人专家/设计者agreement独立验证，hidden prompts/assets/scorer限制复查；196offnet/24onnet外部网页未冻结，Jul2～18服务版本/路由未归档。只同task预算/权限相等，不同taskcap不同且具体hardware/precision/各cap未披露。API费用排judge/tools/infra/human，不跨provider统一价；close leaderboard gaps无重复不授稳定排行。Only为local completion-risk分账的透明评价设计与单跑观察，不把10D/权重/StrictPass当production安全证书，金融医疗等只是控制失败评价载体，不扩领域研究。

### [ADAGE: A Language-Agnostic Pipeline for Analogical Reasoning Evaluation](https://arxiv.org/html/2607.23058v1)

exactv1 §3～5/Limitations/A.1～2：nativeproverb→themecluster选same/cross-near/random distractor→native scenario/多judge保flagged，英文intermediateprompt/日本Englishmeaning仍存在，非所有stage纯native。1222Arabic/716Amharic/100Japanese，14openmodels/zeroshot，M3Ultra512GB/Ollama、generator GPTOSS120B MXFP4/temp1，judge.3/eval0/300s。正文称validresponseaccuracy但A.2明invalid记错，采用后者限定，QwenAmharic最多3.8%invalid；no seedCI。3judge含被评family且α低/单native审核100每语言不证完备金标；保Amharic35.3%flagged/测试37.6%、unflaggedtop5近似仅该子集。ePiC5选项/MTurk70%与CAPR4选项/LLM场景不matched，不能将12～52pp差额唯一归语言文化或断言翻译评估普遍高估。日本100题/Englishmeaning/cognate改变难度，声称k搜10～25却k8亦不作为可复算pipeline保证。Only保非翻译构题与matched-distractor局部评价recipe/混杂，不把文化名词/新集合本身准入，也不写普适文化reasoning失效律。

### [SymStep: Symbolic Step Verification for Logical Reasoning](https://arxiv.org/html/2607.23055v1)

exactv1 §2～6/8、T2/7～10：LLM每次单个positive/negative Deduce，propagator维护可能值、bijective singleton cascade/contradiction，再可附MRV最少候选提示；§3.2明示**consistency非clue entailment**，fabricated但局部一致的claim仍可能进入，不复述结论的“每步已正确”。原文storedsolution传播检查也不单独授所有puzzle唯一解证明。14LGP Haiku（精确snapshot/temperature/caps/hardware未披露），fullassignment exactmatch/1call DirectCoT vs多call+solver方法预算不同，Wilson区间仅此小population。ZebraLogic原1000，只选四smallsize类并剔unparseable/nonunique后**35保留**，34/35不是全1000的97%。Guidance-only3run/6puzzle的18/18仍静默运行propagator并内部处理contradiction，不叫“无verification”；verification-only72.2±9.6，主驱动提示/propagation而非纯判错。SP6加G83→67反退、MWP/FIN小样本CoT有100%等，不能外推CoT普遍有害或所有大模型。约7calls/$0.0013为Haiku局部API费用近似，未披露端到端/当前账单；域专用checker/问题转录仍费，未执行solver代码或复现。Only保atomicconstraint与guidance分责的局部recipe/反侧，不将成熟MRV/arcconsistency本身算新知识，不写完备语义验证或生产正确保证。

### [EGR: Embedding-Native Generative Retrieval with a Shared LLM](https://arxiv.org/html/2607.23038v1)

exactv1 §3/4/T1～6：sharedLLM+512D projection同时编码item metadata和带conversiontype的history，IRL symmetricInfoNCE与NIP target-stopgrad联合，10%IRLwarmup后NIP .1→1；target每步重算但sharedhistorybranch仍改变后续itemspace，stopgrad不是永久index不漂移证明。不生成SemanticID、不需token→itemgrounding，仍需item重新编码/ANN维护及query freshness成本。Qwen3VL-Embedding2B LoRAr128/α256约41M可训、1epoch/8H100/perGPU64/history20平均460tokens，DDP negatives；precision/servinglatency/seedCI未披露。Amazon3类别5core/leaveoneout，只Beauty .0655vsHSTU.0652近tie，外部不同预训对照不唯一归jointloss。Snap1Mtest/相对R@10，no-stopgrad95.3、NIP-only93.7、frozen2models86.2/Joint100支持局部recipe，未证stopgrad稳定的全生命周期保证；coldbucket0为31.3%test/94.9%head分数，不是与headmatched因果试验。2周A/B两臂各10%traffic、totalcandidatequota/下游固定；treatment是新增EGR检索源而非只改一个loss，CVR+2.91%仅此生产系统，绝对样本/CI/延迟费NotDisclosed，source1.53×不是随机模型间因果提升。部署query每日预算+实时ANN，不是每request在线LLM；可选request-time只是更贵路径。Only为共享embedding-native检索/训练与局部质量资源recipe，不把常规ANN或生产名声本身计新机制，不写通用推荐提升/零重索引成本，未核代码复现。

### [ConsistencyGate: Preventing Memory Contamination in LLM Agents via Self-Consistency Admission Control](https://arxiv.org/html/2607.22962v1)

exactv1 §3～7/Limitations/T1～3：source-support K5均分τ.7 admission，非多票就truth；yes/nologprob单pass不同prompt，threshold occupancy schedule非校准probability。MemContam5固定源×40共200，1000正1000显式腐坏且samefamily生成，1.2%/100%recall只内部consistency上界；真实LoCoMo50pairs/MSC41pairs都是50%planted，先preseed正确facts绕gate使downstreamQA**不敏感**，不能由QA近同称实际信息保留。LoCoMo recall.58即拒42%implicit正确fact、MSC.93；表Scout synthetic14%非所有单数污染，cleanLoCoMo个别4pp退。Random p.6匹配选择率不等证明所有utilitygate必无效。Qwen32B BF16/vLLM1highmemGPU型号ND，70B/Scout2TP；仅MemContam3seeds，fullpipeline长度/并发SLO/真实人审费用ND。23～28ms vs264～363ms**每fact gate**不是全流程12×，LogProb在长对话均输soft，Table3default/adaptive与fixed口径保分开。Only为明确source-support/implicitrecall与费用局部recipe，不能替独立fact/provenance/写权限，不把自一致当生产admission安全。

### [Modeling Memory-Dependent Reliability of LLMs: A Hidden Markov Model](https://arxiv.org/html/2607.22951v1)

exactv1 III-A/B、IV/V/TIII～VI：timehomogeneous domain Markovlatent+subdomain Bernoulli/共享Beta-Gamma partialpooling，OP tasks independent oflatent、uniforminitial等声明前提；state只是统计construct非LLM内部cache/memory证据。n-step为域内连续成功，LLM-level按domain加权**不是任意crossdomainswitch联合成功**；不以weightedposterior给生产安全概率。Sonnet4.6/GPT5.2 BoolQ/RACE-H与DS1000/MBPP按原benchmark分块各domain保全context，非真实用户序列；70/30chronological predictive logscore选K1或3，K3→4改进极小，不认trueK。12000MCMC/2000burnin/thin2固定seed，trace/stability非完整convergence证书；hardware/precision/生成caps/独立sessionreplicate与exactsnapshotND。HIP同hierarchy控制与knownsynthetic dependent .9支持局部预测比较；independent时HMM误差.0217比HIP.008更差，extra state有代价。重排固定(j,y)再fit只敏感性，不是在新order重跑模型来证contextcausality；OP权重不等真实usage，posterior更宽不自动校准更准确。Only为受限modeling/诊断，不把HMM命名升级真实长期memory机制或n20可靠性普适定律。

### [Let AI Agents Translate Networks, Not Reason About Them](https://arxiv.org/html/2607.22947v1)

exactv1 §3～5/T1：不是仅让LLM翻译网络domain再调用老ASPsolver；新增可识别控制是Constructor提rule→Detractor用外部passive invariant/MOP逐层反例→修rule，foundation复用而proactive specialization仅在emulator做activefault。128rules(121LLM/7humanseed)、214counterexamples、heldout97.4 vs去Detractor41%、plantedwrong48/50与118/128跨30AS515设备→70AS1191复用，为“可信语法不等behavior有效”的受控机制证据，故不据网络应用或旧solver组合直接排除。96incident+40healthy/five repetitions、同prompt/tool/callbudget plaintext .710/shuffle .550/solver .757直接控制；但proprietarybackend、groundtruthlabel/seedCI、model精确snapshot/硬件/precision未披露，3h/$18.6是one-time构建，不算online token-free就全系统免费。Rules仍不完整、观测faultsymptom非causal、emulatorfidelity/SoT与solver可信、drift同步未来，no counterexample不是全网正确证明。Only有限evidence-driven formalization/transfer证据，不将Network形式化本身当通用Agent创新或普适verifier，不核代码/复现。

### [Design Theater: A Benchmark for Generative UI](https://arxiv.org/html/2607.22928v1)

exactv1 Method/Results/Discussion/T1～3：24tasks×5tools=120单次UI，fixed HTML/CSS/JS无外库/websearch，defaultproduct configurations、精确底层snapshot/temperature/hardware/预算未披露；不能当所有生成模型能力排行。TFS自身可核实现承诺（full1/partial.5/no0）vsPAS每task预设两implicitUX需求，DHI三独立距离不合总score。2人独评→讨论/第三裁决，TFS weightedκ.70/PASκ.90，bootstrap跨task而非repeatedgenerations。TFSmean.75不是恰25%完全未实现（含partial）；functionalTFS.66却PAS多≤.06揭不同分母/对象，不因说出原则即实际使用。无库条件改变PAS与DHI，DHI无human/deployedsite参照，距离小不证有害同质化；render1200²非真实各view/deviceusability，未测实际用户trust/intent。Only为rationale–artifact–requirements分账的局部评价证据，不把用户可见解释当内部CoT因果或通用UX安全，未复现界面运行。

### [Not All LLM Reasoning is Visible in the Chain-of-Thought](https://arxiv.org/html/2607.22925v1)

exactv1 §3～6/Limitations/A.4：固定跨问题filler/0vs10shot/17types、1000同任务problems/temp1/top-p.95，filler改变positions/attention/proceduralcue，不从uplift唯一归extraquestioncompute。§4.2 Fig3 filler跨task与§5.3 hiddenmodular/N-A的Opus主模型是**4.5**。Qwen235B变量count全94layerpatch：0～30恢复gap、late负、probe可decodable非consumer必用；部分zeroshot算术在filler看不到question仍获益，反证普适隐藏算法解释。API通过OpenRouter/服务配置不可控；**A.4另述Opus4.6**/GPT5.2/5.5不支持prefill，discard显CoT产生选择偏差，4.6有90.4%generated计数trace被剔，不能采用跨model榜或+30pp为无偏普遍提升。N/A模块约束只有简单parity **Opus4.5**保主任务，Qwen有主任务退化，非真实恶意monitor绕过。H100单模型RL多setting大多否：pass8提升/pass1小、test-time filler优势不保；monitoredtrace随机token可恢复/lengthhack，不冒成功隐写q2完整算法。Only保可见token不穷尽内部计算与具体反侧，未核全训练recipe/实现/复现；不是所有CoT不可监控或所有模型会deceive。

### [Coordinated Networking for On-Device Agent-Augmented Real-Time Communication](https://arxiv.org/html/2607.22854v1)

exactv1 §4～8/§9/T1～2：RTP framequeue与SCTPACK双反馈协同video minimumrate/agentpacing，SFU做KVcontext多流network→singleFIFOcompute Johnson排序；最优仅已知两阶段时间flowshop，预测/网络波动下动态重排非普适最优。llama.cpp thinKV load/save、KVZip30%、prebuilt固定chunk的crossattention/质量前提未解决；rawcontext先到+backwardKV与localprefill相遇不宣通用cache可移植/任意model正确。109QA三短context/75summarization三8～16Kcontext，Qwen2.5-3B / Qwen2.5-7B / Llama3.1-8B W4A16；MacM3Pro18GB/Orin8GB/S25+LinuxSFU/WiFiAP/30ms，按配置一小时日间干扰、5G/WiFi traces，多agent3→9；不是同model跨数据中心SLO。视频p95 107ms/0.1%stall非硬deadline保证，MAE40%人工误差容忍不保任意rankmisorder；18%LoRA预测训练/多边KV/首轮prefill均付费。首query1404J比Raw1240J更贵，N10才402J；更高bitrate文字“within2Mbps”与50→41.3数字不符，不采用该保证。sender/SFU同app可控与crosshost主动让步边界保留。Only为具体RTC app-guided networking/LLMstate负载协同的实测条件，不把成熟Johnsonrule或KVcache存在本身计新增知识，不写通用联网推理/accuracy安全保证。

### [Reason-Mediated Behavioral Models for Auditing LLM Social Simulators](https://arxiv.org/html/2607.24649v1)

exactv1 §3～6/C/D/E必要：D/K/X→signedreason Z→Y是auditfactorization，**Y后收rationale**由GPT5.4mini抽取/5.5只选难例覆核成“human Z”，非观测真实predecision mediator或全人金标；reason ±flip只readout内部一致。94人×3sunscreenconcept=282，codebook看全rationales但不看ratings，GroupKFold按respondent/bootstraps、zeroZ/shuffledZ/otherreadout控制支持局部预测界；不能唯一归human机制或naturalcausal effect。6768Gemma31B responses=8arms×3samples×282、Qwenembedding SSR/lockedrefs；no-leak GPT5family hard30rows与human全体分母不同，MAE1.278 vs2.276 vszero1.760/shuffle1.853仅难样本，model-family角色不matched。Oraclevoice selection强而deployable learned接近uniform，是选择约束非所有socialsim失效；模拟生成参数/精确snapshot/硬件和全费未披露，不采用成本速度。Only为outcomefit不能验证reasonpath的可操纵评价反例，不以市场领域指标准入，不将purchaseintent当真实购买/人类心理因果，更不复用为科学应用路线。

### [CADER: Confidence-Aware Dynamic Evidence Reasoning for Long-Video Understanding](https://arxiv.org/html/2607.24582v1)

exactv1 Method/Experiments/T1～5：single-token optionlogits/T2marginτ.97免额外confidencecall，高marginexit；低margin main提interval→4B verifierYes≥.6→≤2reflection+RGR，宽窗>1200s或20%/无通过回A1，非verifier证明truth。1fps/上下文溢出uniformsubsample、crop至少10s，Nbudget512是目标且rmin1clip对长crop不单独给512hardbound；frame-densityhistory≠完整语义记忆。Qwen3VL8B/4B、8×PPU-ZW810E96GB/BF16、stage1thinkingoff/stage2on，生成caps/batch/seedCI/总walllatency未披露。7227题38.6%免Stage2不等38.6%端到端节省，所有S2反思/采样均费；UniformS2 VMME59.0低于59.3baseline，关verifier/反思/RGR对照支持局部route，margin/Yes未经probcalibration。SFTbackbone额外tool-freeCoT训练不能称所有行零训练/单纯API升级；5bench+0.8～3.2pp有限数据，不签所有长视频适应或无风险earlyexit。Only为threshold/localcrop选择的有限recipe，不强造confidence长期知识gap，未核代码/复现。

### [RP-OPSD: Resolution-Privileged On-Policy Self-Distillation for Multimodal Large Language Models](https://arxiv.org/html/2607.24447v1)

exactv1 §3/4/T1～6/B：原图同FoV半宽高student生成prefix，fullresolution EMAteacher打token分布；sameinit不等训练中同weights，teacher视觉更多非groundtruthoracle。teacher-top100不重归一、-p+r使保留support相等处梯度零，不授全vocab KL无偏/全support等价；sync单update无额外importanceweight只该setting。5.2Kdata/4B9B/allparams BF16/H20×8/G8/temp1/top-p1/1024resp/B96/55steps/data-generationseed42，8192prompt/9216seq，no multi-trainseedCI；Qwen9Bjudge用于非rulecases，同family影响保。主表原resolution、另lowres表分开，MAIN80.43 vsOPSD79.80而ablation82.73来自不同benchmark子集，不能混均值；若干task低于OPSD，未普遍不退。13.93→7.83h是matchingsteps/data/hardware的**training-only**速度，原teacher仍fullres，lossless低res或deployment倍率未证。Only局部privilegedvisualdistillation/预算recipe，不因backbone冻/无goldreward冒无监督或新增推理teacher需求，未核代码/复现。

### [MAViE: A Multi-scale Adaptive Vision Encoder for Fine-grained Visual Perception and Efficient Multimodal Reasoning](https://arxiv.org/html/2607.24424v1)

exactv1 §3～5/AppendixB/Checklist实际明示**structured draft / simulated values / experiments not run**，非访问外缺或真实A100 benchmark。具体设计可识别：SigLIPlayer8/16/24逐位置gatedfusion/localDWConv，question/variation/global/顺序coverage四score，复杂度估计K72～288+8learnedrecycledtokens与full/compressedrepresentationdistill；这是待测架构组合，不声称已证明各组件必要。Sequentialcoverage/sort、variablerepresentation/bucketing与image384小字丢失是代价/边界，预算可整到8但不授硬件有效。所有“146token/80%/TTFT129ms/2.2pp/18.6M”等表与文本**均不作为性能/正确性/实测参数产物证据**；8A100/BF16/B256/128/7B只是planned配置，LM精确identity/数据inventory/seed/runtime/真实artifact缺披露。Only保一项清楚有界、尚无经验验证的具体proposal供文献上下文，不进Books、不用假结果给强结论；恢复实证需真实训练日志/官方评估而非继续读更多simulatedappendix，未强造外部阻塞或因成本改N。

### [Mixture-of-Thought-Tokens: Unifying Perception and Reasoning for Free-form Multimodal Grounding](https://arxiv.org/html/2607.24407v1)

exactv1 §3/4/T4～6+A.1/2/B.1：coarse3² P-anchor/fine5² R-anchor为GTbox IoU选出监督的specialtokens/latentstates，34新词/P≤4/R≤6不是自然无标签thought；SwitchAdapter选directdecode或textreflection+FocusAdapter双视觉上下文后解码，thoughtanchor可解释位置非内部推理真实记录。Qwen3VL2B/32A80080G，两stage各2epoch B512/128、7MObjects预训/混合finetune、Qwen235B八生成判easyhard、10human refine PR6K；precision/seedCI/完整generationcaps未披露。3M子集ablation匹配token长的DetvsP/R支持位置监督作用，adapter/两stage也增训练，不将全榜差额唯一归latentthought。Adaptive NAcc46.3低于P-only46.7，P→R COCO45.9低于46.2，不称全任务不退；grid更细非总更好，PR的Rejection独立不混mAcc。效率每类200样本按**本模型选择模式**分组，不是独立随机相同difficulty人口，1.0s等均值不授SLO/通用2B胜大模型。Only为受监督spatial-token/消费者切换recipe，未核代码或全部annotationprompt，不将GT可用训练条件搬到部署。

### [TaoMate: Anchor-Guided Memory Bridging Evolving and Reference States for Real-Time Audio-Video Digital Human Generation](https://arxiv.org/html/2607.24359v1)

exactv1 §3/4/T1～3：bounded位置近窗与position-free persistent AV状态分开、初块anchor+门控normalizedcontent/appearance估计，只有finalstage cleanblock推进跨窗memory；window内各noise-stage独立KV，只写同stage输出，不能用下游更clean覆盖上游history。β/λ凸组合使固定rate旧observations系数衰减，不证generatedidentity/真实physics无限稳定；gate Eq5按batch平均，非每个sample独立可靠性。6139 teacher synthetic/5/10block rollout与.1studentprefix、3stepDMD/PCM、22.1B/97.8Mextra，训练GPU/precision/totalcompute未披露。60s768×51224fps单presenter中英，RTXPRO5000 72GB单卡11.1 **E2E** vs16.32 **DiT-only**；3GPU35FPS steadythroughput不等首帧24fpsSLO，外部多GPU表设备数/模型不同。T1profile称同768×512而baseline construction保持nativefps/res，质量对照不是完全相同生成路径；ablation数与主表分开，FaceConsistency是MediaPipe形状非biometricidentity。Ch24实际541～551/3661～3673正文已承载same-noise-stagecache/先cleancommit/模型副本与warmup交接，不重复该机制；新具体anchor/appearancegate与运行点仅报告，完整loss/supp未展开不补造训练实现，不进Books或授所有memory无界稳定。

### [FeelWorld: Visuo-Tactile World Model for Hierarchical Contact Prediction and Planning](https://arxiv.org/html/2607.24267v1)

exactv1 III/IV/TI～IV：contact/tactilelatent/slip三头，tactile→visual在predcontact>=.5才开、相反方向总可读；训练teacherforce GTgate而rollout自预测，初步GTcontact仍输入，noisy4step rollout近似不保证两分布一致。CEM视觉全程/tactile-slip仅预测contact后激活，不能由gate预测证明真实接触或安全force，wrongnegative可屏蔽必要风险。冻结VJEPA2/FGCLTP，两RGB224²、7Daction，三任务各200train40test/真实每task40trials；30Hz→6fps/9frames，8H100/B64/6step horizon/400candidates8iter top8，execute2/replan，训练precision/seedCI/planning实时延迟未披露。SensorAPI label、0.93%slip使99.7acc不信息，F1.834与onset分开；decoders仅eval/visualization不可用于训练/plan。Naivefusion/modelhierarchy/gate和planningcost都有对照，USB37.5→75%仅40trial/本机器人/目标sensor，zero-shot是不traintaskpolicy而非没见taskdynamics。80step13.3s视觉proxy不保无限真实物理、硬碰撞或OOD slip。Only为受限触觉层次/模式门控与规划目标recipe，不以局部接触任务胜率新增通用WorldModel或安全保证，未执行机器人/复现。

### [Rethinking Classifier-Free Guidance in On-Policy Diffusion Distillation](https://arxiv.org/html/2607.24731v1)

exactv1 §3/4/6+7.1.6：固定γ的guided error零仅要求γe+ +(1−γ)e−=0，有非零抵消；PDM正分支+λ>0方向匹配零损失才两branch误差均零，非训练收敛/可表达性保证。共享null条件image control无同类失败、privilegednegative reference才局部antagonism；不能由任何CFG变化掉分判NBA。Wan2.1VACE1.3B LoRAr32/α32、2000steps/8GPU型号未披露/B1perGPU/BF16、81frame480×832/50stepUniPC/γ5、600testdense→4keyframes。IBM同零点，PDM优势经验而非理论；pose-onlyγ/λ/K消融与三control联合主表不可混。PDM若干FID不赢IBM/teacher，λ增大控精度与质量tradeoff保留。K8只前8states监督，**student仍完整50step rollout**，132s/step vsK50 790不等总训练6倍/推理加速，GPU型号与seedCI未披露。Only保受限branch-identifiability/具体补监督配方与反侧，不将teacherprivilege变部署可用信息、短监督当所有diffusion最优，未核实现/复现。

### [CameraAnything: Refilming Videos with Arbitrary Camera Control](https://arxiv.org/html/2607.24591v1)

exactv1 §3～5/T1～4及0.B：同步UE5source/target20views，分别变化extrinsics/cut、focal、resolution，camera21D/addition对ray+AdaLN/RoPE及identitysample训练对照；ray形式采用原文[origin,direction]，不补成严格Plücker数学性质。Table3 RoPE PSNR/SSIM最好但LPIPS .372差于AdaLN .368，linear→ray也更换injection不能分离两因素；不授所有组合最优。Wan2.1T2V1.3B仅selfattention/camera模块训练、20Ksteps/B32、10resolutionbuckets；GPU/precision/生成caps/seedCI/完整训练费未披露。50syntheticscene×6与50DAVIS×6，后者无novelviewgold、ViPE估pose/按arc长度scalealign；RotErr2.76等是估计器条件下相对测量，非真实全轨迹标定。若干VBench/SSIM低于保sourcecrop的baseline，任务不同/生成新区域更多不消除对照混杂；20人×15video偏好非repeatmodelCI。Only保具体联合内外参与重构取舍recipe，不以复用RoPE或ray本身造新owner、不将任意相机标题授所有遮挡/geometry/无损改分辨率，未核视频像素/实现复现。

### [The Visual Bottleneck: Sparse-Frame Adaptation of MLLMs for Joint Spatial-Temporal Video Grounding](https://arxiv.org/html/2607.24570v1)

exactv1 §3～8/AppendixF：Qwen3VL2B冻LM、训ViT21–23+Merger/embeddings约70M，不是仅三层；LMDoRA r64对照的可训结构/预算不完全相同，不能唯一证明LM本身无用/视觉容量普遍瓶颈。单H10080G/BF16/3epochs、B4×acc8 spatial/B2×acc8 others/maxseq1024或4096。CharadesSTA短室内，3951GroundingDINO pseudobox、100人审85%接受，不是gold全库。Hybrid16在**推理时需要GT temporal segment**给8frames，不能当部署无注释方法；Even16无此oracle，hybridtrain matched .688→Even .336回退保留。2个1000非重叠testsets且采样分布不同，非同题完全隔离对照；joint6500 vs3951/7000训练量混杂。其Robust/Peak为自定均值而非真正joint spatiotemporal IoU/生产鲁棒保证；“4倍大模型”对比另含finetune/oracle采样差异。Only为受限模块适配与注释可用性/分布错配证据，不授通用最优冻结策略或实时部署，未核代码复现/全附件。

### [EgoPlay: Event-Triggered Video Editing for Egocentric Streams](https://arxiv.org/html/2607.24560v1)

exactv1 §3/4/AppendixA/E：positive保持event结束前source/后段EgoEdit合成+latent过渡、negative完整copy，多事件混负训练；timestamp不作模型输入但**构造target使用边界**，非无时间标注。causal版3latentframe/block、block内双向/块间因果+diffusionforcing，不能叫逐frame零lookahead。150eventpairs×4mode600主测，另40pair/5clip比较不合并；Qwen30BA3B评委不看triggertext但按GT边界分段评分，敏感度限制导致causal Acc@.1仅10% vsoffline45.5%，VLM总分仍接近，不能授精确trigger可靠。negative detector-copy优于generative，human10×30pairs仅5sourcevideos存在相关性，不当300独立sample。81frame512×288/BF16，bidirectional30Ksteps/causal从20Kstep再30K/B2perstream/40denoise；硬件型号/全训练费/seedCI未披露。单相同sample66.59s/1.22FPS/fullKV增长不是实时wearable；4step16FPS只是未达稳健prototype，rollingeviction有artifacts。Only保事件条件与生成保持/因果精度-成本recipe，不以新任务名或主观judge授生产AR安全，未核视频/复现。

### [FlowCTS: On-policy Continuous Trajectory Supervision of Flow Models](https://arxiv.org/html/2607.24522v1)

exactv1 §3/4/C～E必要：同起点、各自velocity积分轨迹的L2差由平方可积velocity差加权上界，vref在**reference自身后续状态**求值；不换成任意同state/终点分布KL界。Euler K段离散权重实现归一，bound本身不是有限步误差/PG无偏/收敛保证。SD3.5Medium从multi-taskaveragedLoRA初始化/r32α64/4H200、rollout512²/10SDE/γ4.5/B16perGPU/任务1:3:1，precision/总trainsteps/seedCI未披露；eval40steps/seed42，offpolicy50KFineT2I另4A800不混。K1vel vsKL局部提升，KL时间误配仅该辅助SDE/teacher组合而非任何KL错误；K2预算matched只是supervised evaluations、非wall/总FLOPs，GenEval强而PickScore22.80弱于K1double23.01，K3/4继续退。多个自动preferenceproxy非真实人类一致保证、CompBenchcolor/texture/nonspatial反退保。Only为有限时序监督/目标权重取舍，不把短段最好当普遍最优，不承诺teacher全能力保持或净训练速度，未核代码复现/无关完整推导。

### [𝜏: Learning Touch-Augmented Vision-Language-Action Models from Future Visual Supervision](https://arxiv.org/html/2607.24485v1)

exactv1 Model/Training/Experiments/T1～2：π0.5加入touchencoder/adaptertokens，train-only predictor由touch+**专家futureactionsequence**预测futurevisual变化，按futuretouch变化clip加权cos；futuretargets是训练privilege，部署不是可观测未来/独立worldmodel规划。联合imitation，selfsupervised auxiliary不等整个系统无需专家actions；冻结/targetdetach未完整披露不补造无塌缩定理。四task各100demo、30Ksteps/2A80080GB/B32/H32；实际4090、每model/task20trials，precision/seedCI/动作实时延迟未披露。w/oSSL71.25→51.25、action58.75/touch28.75非additive，baseline触觉接口改装，不能唯一归未来视觉机制；单view优于dual、USB在新object/杂物40→30/22.5%，不授普遍generalization或接触安全。Only为有动作条件的跨模态辅助学习和有限监督view取舍，不授真实physics/latent语义或force保证，未执行机器人/复现。

### [PAC-DP: PAC-Bayesian Diffusion Policy Learning](https://arxiv.org/html/2607.24296v1)

exactv1 III/IV/TI～IV：GaussianfactorizedBN denoiser（conditioning保持deterministic）+PAC-Bayes启发regularizer；原bound要求iid、data-independent prior、**boundedloss与Q采样risk**。III-C明示实际MSE未clip，仅经验均值<1不保证逐sample bounded；实践KL乘λ<1的surrogate及部署posterior-mean均不能直接继承原bound，不授taskSR/任意实world高概率保证。state-only PushT/5Robomimic、DDIM10、3trainseeds×last10checkpoints×1000init（相关checkpoints不当30K独立训练）；140/200demo训练、250K～1Msteps，GPU/precision/全费未披露。NPE/NLL改善非success必增：TableI Square .900<DP.920、Transport .701<.761；TableII选超参不同不可混同数字。λ/ρ很敏感，FullBNconditioning劣支持架构局部差别，不是所有Bayesian更差。真实200executions只是4tasks×5已生成轨迹×10重放、openloop无在线反馈，不当200独立新planning或可靠性证书。Only保有限数据regularization/部署决策的局部经验，不采用未桥接的泛化headline，未核代码/复现/全proof。

### [FilmBench: A Film-Grade Benchmark for Cinematic Video Generation](https://arxiv.org/html/2607.24241v1)

exactv1 §3～5/Limitations/H：1169expert-refined真实电影反推prompts（515T2V/654R2V，1056multi-shot），FilmOps专业operators+judge映射分项，覆盖可检影院式camera language盲区而非只加leaderboard。35L3/3axis等权、R2V只评分matchingreference；N/A/audio缺失被排除导致各model有效维度可不同，分数不是同完整能力集合。9T2V/7R2V/defaultAPI每prompt一次/无repeatseed，精确版本、生成预算/硬件/precision未完整披露。90raters/2878modelpromptairs，但Spearman .95/.96是**model-level均值相关**，不授逐video/分项标签准确或域外校准；editing .60/audio .68较弱。operator400图/shot/专门训练vszero-shotMLLM非同训练资源。电影选clip/genre权重与排Hailuo的variance影响“最大区分轴”，不是普遍影视审美定律；reference忠实与整体冠军分离可保局部评价证据。Only，不将专业声望/单榜单排名写长期知识，不核全taxonomy附件/视频复现。

### [DeVA: Decoupled Video-Action Model with physical guidance for robot policy learning](https://arxiv.org/html/2607.24159v1)

exactv1 §3～6/A.4–5/C.2/D：CosmosPredict2video2world+独立action专家，多层crossattn/bridge和depth/affordance decoderfeatures直接guide；stage2冻结decoder参数仍可回传到video，非整个感知冻结。仿真affordance投影/真实offtheshelfpseudo和monodepth非真实力学groundtruth；预测不授物理一致或硬件安全。总7.55B含冻结T5/VAE、可训2.56B，8GPU型号ND/FSDP/BF16/global64/40Kreal约55Ksim，25–33frames/16fps；jointdenoise有推理费、无具体latencySLO。RoboCasa24×50×3 eval/50demo、LIBERO99→Plus80.8差距保；来源baseline数据量/预训练不同，20×少examples非wall净加速。真实3task×30demo、每model/task10episodes，**C.2允许.25/.5/.75partialcredit**，故main“74%”不无条件当full-task success。D directselfattn66.79/cross66.50近似，不能唯一归bridge；Only为具体解耦/auxiliary接口局部recipe，不以预测视频或pseudo物理词造新owner，未运行机器人/复现。

### [Sol-Attn: Accelerating Video Generation Inference via On-the-Fly Attention Sparsification](https://arxiv.org/html/2607.24027v1)

exactv1 §3/4/Limitations/A：pooled-key一二矩算querythreshold、chunk内proxy生成即选、同online softmax累加精确blocks及未选block零阶exp近似的**分子分母**；等价仅同threshold选集，不是denseattention等价。aggregateGaussian经验不保证每row尾概率/质量或固定sparsity；近似误差依赖block内变化，不授零损。H100kernel5.41×在128K/90%sparse，E2EWan14B720p81f2.02×/Hunyuan13B129f2.12×且后者VBench76.81<77.06dense；LTXstage2括号倍率非整pipeline。RTX5090另FA4/Wan1.3B480p1.71×、B200engine3.48/5.08合并caching/fusion不能唯一归Sol-Attn；batch/precision/seedCI/全部sample数未完整披露。first20%steps+firstlayer dense、多modeldensecrossattn/textsinks、LTX8dense+3sparse，不能报全模型attention始终稀疏。forward-only/bidirectionaldiffusion非AR或backward，routing“近免费”仍threshold/pooling/approx费。Only保有界融合routing/近似取舍，不重复通用normalizer原则或授lossless/生产兼容，未核kernel实现/复现。

### [AptAvatar: Fast and Vivid Long-Form Audio-Driven Video Generation for Production-Ready Avatars](https://arxiv.org/html/2607.24013v1)

exactv1 §3/4/T1～2：冻结4stepbridge endpoint训练独立anchor score，与real/fakeDMD合并guide2step；SGHR存历史checkpoint的detachedcleanchunk/context/depth，当前chunk梯度、达Kmax重置，**混版本replay不是当前policy精确online rollout分布**。λ/回放概率/Kmax等完整recipe未披露，不补造稳定/无漂移定理。InfiniteTalk基础/约400h同训练集/32H20/B1perGPU、100×15s与20×1min测试；precision/总steps/真实wall延迟/TTFF/显存/重复seedCI未披露。NFE120→2是调用数非60×E2E，标题production-ready不当验收；subject/background proxy非identity认证或无限stream。Table1与ablation同名full行ASE/SyncD等有不同数值，不拼成单一无损全胜，minute4stepSGHRvs4steponline同NFE控制只支持局部historyrecipe。10raters/100short选偏好62%非所有用户/长片可靠保证。Only保固定bridge与混版本history训练的具体配方/局部反侧，不强造gap或授生产系统安全，未核视频/实现复现。

### [FutureRTC: Real-Time Robot Execution with Anticipatory-Conditioned Action Chunking](https://arxiv.org/html/2607.24008v1)

exactv1 Method/Experiments/ComputationalEfficiency/PolicyImplementation/Limitations：committed动作积分+SCM residual，OPM动作条件warp gate+新内容residual/初始参考，预测execution-time latent/state给冻结VLA，single-step flow surrogate做policy-consistency，非预测真实完整分布/无动作误差。RTX4090/B128/200K adapter、λ10/d均匀1～dmax，realπ0.5另4×4090/B8/30K/fullfinetune/seed42；precision/独立trainseedCI未披露。Smol450M加5.19M/3.04ms、π0.5加6.45M/3.64ms是adapter增量而非E2E；real30Hz、K25/约99msforward+40LAN+30logging≈170ms，另人为150ms试d10，不授真实任意抖动deadline。三任务各100demo/20trials，400/450stepscap；small-delay某trainingbaseline更强、外部独立变化非机器人主导时预测弱。SCM/OPM/consistency有局部ablation，低ablationbaseline执行stalechunk index0与主表NaiveAsync不可混。Only为action-conditioned执行时点补偿recipe，不把预测state当事实授权/安全控制、延迟步数当通用wallSLO，未运行机器人复现。

### [LeapBot-WA: World-Anchor Action Models via Predictive Latent Alignments](https://arxiv.org/html/2607.23969v1)

exactv1 Method/Experiments/Limitations：VJEPA2.1机器人LoRA→ISAE96D（recon/KL/SIGReg）→semantic/action30block联合flow；asymmetricmask只阻semantic看action、action仍可看训练中的noisyfuturesemantic，部署换成currentobs一次staticcache。这个接口转换和缓存生成全细节未在可得主文闭合，不能授精确train-infer等价/零额外成本，仍需currentencoder/cache且不是通用“diffusion必须Gaussianlatent”定理。24H200/BF16/global256，27.5K RoboTwin50tasks/Libero40tasks2000episodes，repeatseedCI/训练总steps/实测latencyND。LIBERO97.3低于部分generative和JEPA-VLA96.4以上但不胜所有，Plus73.1/Camera33.8弱于VLA-JEPA40.3、远未所有视觉鲁棒；SIGReg rank/drift等局部proxy非所有physics保证，实验71.3别混主bench97.3。UR5仅成功案例无trial数/定量对照，不授可靠sim2real或生产零开销。Only保latentgeometry/privilegedbranch与部署staticcache的具体设计上下文及边界，不补造缺失Appendix内容/完整enforcement，未复现。

### [TimePLE: Rethinking Temporal Representation for Video Temporal Grounding](https://arxiv.org/html/2607.23951v1)

exactv1 §3/4/6/9.3–4：canonical位置u=s/(1−d)、durationv=d→有效intervalgrid128²，fullvideo边界另约定；生成TIMESPAN隐态给grid分布、期望+短duration较强boundedrefinement，单期望点不保multimodaluncertainty/校准概率，v=1多u同interval不说全square严格双射。Qwen3VL8B-Instruct/2fps≤200frames/64visualtokens、90K dualteacher过滤数据，hardware/precision/trainbudget/seedCI未披露；匹配TimestampSFT54.8→58.9是接口+span监督包，不把base48→58.9全归codec。§9.3明确Gemini仅辅助，人可改query/span/delete；示例human[3.484,10.5]不同于原[6.1,12.5]与Gemini[5.143,8]，确有非照抄复核流程，但未披露全体人审一致性/盲审，不授3K全gold/无teacher偏差。correctedCharades-TimePLE与原基准独立列，边界/语义变更不称同一测试不变；gradient×input教师强制/likelihood可视化不证明真正因果机制。GRPO58.8反退，Qwen2.5matched提升仅.9pp，Only保duration/validspan与评价版本边界的具体recipe，不授普遍RL无用或已校准定位，未读全post-SFT附件/代码复现。

### [Joint Flow Matching for Generator-Consistent Classification](https://arxiv.org/html/2607.23946v1)

exactv1 §2/4/5/Limitations：Xnoise/Ydata与Xdata/Ynoise反向endpoint、jointODE同时给forward生成/reverse分类；内部joint一致需endpoint pushforward精确、regular flow与额外slice-diffeomorphism，后者不从普通ODE可逆自动推出，也不认证truepdata joint。实践onehot离散endpoint/finiteEuler与理论连续条件有差，未授所有trainedmodel严格Bayes一致/校准；输出argmax/10noise频率只是经验confidence。Spiral4×128MLP/200epoch/B1024/64Euler，MNIST100/CIFAR10500epochs/L40/分类20steps×10MC、重构每方向200；precision/batch完整预算/seedCI未披露。MNIST .996/ECE.003、CIFAR .908/.057仅10bin协议，bestcheckpoint按5step固定零noise分类选，不是对generativejoint独立无偏验收。可同样一致地带错artifact、counterfactual不证明真实因果解释；Only保双向endpoint接口条件与小模型经验，不把规范化数学当任意生成/分类通用优势，未核代码复现/全附录。

### [Manifold-Constrained Noise Optimization for Diverse Diffusion Sampling](https://arxiv.org/html/2607.23937v1)

exactv1 Method/Experiments/B必要：同prompt逐样本DINOpatch子空间排斥，固定高频+低频定半径球面切向投影/指数映射；**等norm只保Gaussian点密度，不保优化后noise仍iid Gaussian/原生成分布**，更不保所有图像fidelity。r=0/零gradient实现guard未披露不补造完备kernel；basis随生成数增长至feature维度上界，不将“effectively independent”当无限零memory。one-step proxy反传+fullsampler最终生成，原generator仍全部费。A10040GB/FLUX2klein4B4step与SDXLTurbo/DMD2一步、每GenEvalprompt4图、4noiseoptiter/ρ.15/20°，一iter30°；precision/batch/seedCI ND。DiversityLPIPS/DreamSim/Vendi提高但FLUX HPS .313→.294/CLIP .338→.332，不能称质量全不退；Vendi亦DINO与优化共享feature有proxy偏向。2.37×仅proxy vsfulltrajectorybackprop、不是比iid采样快。Only保可行集/真实质量-多样性局部取舍，不授prior-preserving/lossless/任意集大小零成本，未核实现复现。

### [OmniCache: Multidimensional Hierarchical Feature Caching for Diffusion Models](https://arxiv.org/html/2607.23844v1)

exactv1 §3～5/A/B：localmatching选token/frame/temporalblock，跳过位置恢复**同原位置的前stepactivation**而非ToMe平均；shape/order保留不等当前数值/时序语义正确。layer-step Q/L贪心预算+graphdependency pruning是heuristic非globaloptimum，单位置qualitycost不可假设组合可加无交互；profiling/校准费另计、非零训练等零准备。A10040GB/SVDXT25steps25f576×1024/Latte16f512²/SD3medium28steps、precision/batch/seedCI ND；UCF101 10Kvideo/MSCOCO2014 8Kcaptionvs20Kreal，2017诊断2000不同population。SVD110→82.4s/video/FVD502.68→503.12局部，SD3Table2 **DiT latency**138.36→102.88ms为1.35×非35%减少；组合2.28×也是该scope，不跟Table4标E2E混。激进比例/快独立运动模糊、不同model排层/FFN策略不同；kernel>2×只selection/restoration。Only为具体hierarchicalreuse与预算recipe，不授语义不变/通用cache可移植/密度保证，未核Triton实现或复现。

### [OmniVAE: An Audio-Video VAE with Cross-Modal Alignment for Joint Generation](https://arxiv.org/pdf/2607.23855v1)

exactv1 PDF实际p4～11方法/表/限制（HTML404普通PDF恢复已闭）：两独立VAE训练时做segmentalignment+QwenOmni semanticdistill，初始causalvisualframe不同coverage需分开；8s/24fps/48segments、47同clip+48sibling+24crossvideo negatives，temporaldisjoint不保证语义不同，非物理同步gold。discardtrainheads49.5M只表示同VAE接口无额外head，retained1.076B非整套T2AV零成本。23Mclip/250K121f单模态与82K193fjoint/B256、full从Recon+Distill初始化，GPU/precision/总budget/seedCI ND，不把全部差额唯一归singleloss/同累计训练费。Syncprobe21offset frozenA@1 6.4→20.2、+ft22.3非实时同步成功率；Table5不同setting30不混。生成Verse600prompt/256²/CFG5/180–200K三checkpoint平均非三独立训练；TED100改为closeup且只face-detectableLSEC，不能回填原Verseprotocol。T4Desync.884→.570/audioWER.243→.168支持局部alignment，Motion.556→.456和重构PSNR/STOI退化保留，非全质量无损。Only为tokenizer训练目标与生成可学性的局部验证，不补造全实现/人类音画真值，未核视频/音频复现或无关引用。

### [Memory for Attention: Language-Conditioned Re-Perception with a Vision–Language–Motion Map](https://arxiv.org/html/2607.23797v1)

exactv1 II～IV/TablesI～V：Poisson变化/小λτ surrogate给f∝sqrt(wλ)，实例history仅异质变化率匹配时有利；951对象/40AI2THORscene，CLIP图prior真实但变化与重观察仍模拟，不是实物部署。语言rate比relevance-oldestfirst仅+2.5%，独立fetch执行约4%与路径objective约35%分开，低heterogeneity/history会输。Only保consumer效用与volatility共同决定记忆更新的局部证据，不以弱prior胜利建立通用Books定律。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23797。

### [A Few Words Go a Long Way: Language Guided Robot Policy Synthesis](https://arxiv.org/html/2607.23784v1)

exactv1 §3～6/E/H：语言纠错持久存skill规则/codepattern，下次全skills+trace重合成，非权重学习/无冲突保证。FrankaDROID主benchmark8tasks×10次前允许≤5expert纠错，one-shot/VLA对照未匹配全部人力/数据预算；6人两个近任务4.67→.83queries的转移有限且仍有失败。lowlevelplanner与抓取器继续决定可行性，Opus4.6/GPT5.4配置费用未完整披露。Only局部可编辑程序与人反馈证据，不授任意迁移/物理安全。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23784。

### [N0-TWAM: Scaling Tactile-Native World Action Model for Contact-Rich Manipulation](https://arxiv.org/html/2607.23783v1)

exactv1 §2/4：三个私有weight专家共享attention，动作消费clean预测视觉/触觉KV；未来touch是WanVAE残差，不误写force token，当前observedtouch另有冻forceestimator/NeoForce。128H800/BF16/B512/30Kpretrain另触觉训练/posttrain，训练H24与执行chunk16分开。共享梯度仍可能干扰，异步仅在计算落执行window内隐藏延迟；FP8/NVFP4可选无实测wall/质量SLO。Only保多模态预测到动作consumer的局部接口，不造实时/零成本保证。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23783。

### [N0-VTLA: Scaling Vision–Tactile–Language–Action Model with Latent Tactile Tokens](https://arxiv.org/html/2607.23782v1)

exactv1 §2/4/5/B/D/F：未来10tokens预测H50净contactchange，不是逐步force轨迹；ALTER以固定corpus stageprogress/drop/HIL构造标签，部署恒positive不是onlineRL/因果advantage。AppendixF确median5与累积max stageindex不后退，但localchange可负；人工template、recoverystarts和教学数据均有成本。50step完整动作执行与TWAM异步chunk不可互换，Only保本recipe的离线持续改善，不授任意阶段回退/标签真值。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23782。

### [Action from Adjacent Set in Physical Space Outperforms the Best Prediction in World Models](https://arxiv.org/html/2607.23602v1)

exactv1 §3～8/F/Q：80 lowcost proposals按prefix邻域→32centers/12neighbors重构整动作并混最低costanchor；prefixKNN不证明整sequence存在可行球，radius理论另需conditional独立/supportgap。CubeLeWM/H8×5、first5actions再plan、matched72/144/288预算，2×RTX6000Ada；精度/墙钟ND。transfer有neutral、长query可退，不授无条件proposal越多越差或重构必可行。Only局部错选低尾与邻域聚合证据。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23602。

### [Real-Time Human-Centric World Modeling for Upper-Body Human-Object Interaction](https://arxiv.org/html/2607.23517v1)

exactv1 §3/4：多尺度body/hand/face隐态+仅两固定no-contact/grasp状态，不是开放语言物理推理。Wan2.2-5B/45frames、大规模合成与有标签辅助，CausVid/SelfForcing蒸馏另费；2H100上25FPS与E2E约1000ms不能合成40ms响应。heldout合成/用户偏好不等真实contact物理真值，部分指标不胜对照。Only保有限显式接触状态到生成控制，不由worldmodel命名扩Books。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23517。

### [MemVLN: Episodic and Procedural Memory for Vision-and-Language Navigation](https://arxiv.org/html/2607.23504v1)

exactv1 §3/4/A/B/E：512/256/128像素pyramid保近期细历史粗，10个midlevelmove/turn/stop压单token；proceduralmemory是actionvocab，非动态可更新技能。Qwen3VL4B/8B、8H200/B128/1epoch27h，额外human/DAgger等训练使全榜非单因果；same8frame2→14FPS是server生成而非edge机器人SLO。历史attention观察范围有限、不同数据/模型有退，Only局部历史预算与actionfactorization取舍。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23504。

### [Learning Sampling Parameters for Diffusion Models](https://arxiv.org/html/2607.23488v1)

exactv1 §3～5/B～E：Qwen3-32B GRPO输出分段positive/negative/CFG/noise，非法组drop改变训练人口；主要收益来自positiveprompt，CFG/noise接近50%、部分negative退，不能全参数学习均有效。Gemini双顺序judge仍train/eval共享，HPS可rewardhack反侧、13员工511pair偏好不当普遍真值。3H200 train+2H200/32H100rollout约12h/run非零成本。Only保prompt/time条件sampling的局部证据。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23488。

### [VIPER: Visual In-Context Physics Reasoning for Physically Plausible Video Generation](https://arxiv.org/html/2607.23472v1)

exactv1 §3～6/A/D/F：referencehiddenqueries经connector调Wan2.2-I2V14B，三阶段训练不证明物理与外观独立解耦。19K真实/商业合成/仿真混源与MLLM筛选非force/contact gold；75pairs/500validation和text-summary baseline输入通道不同，3.42vs2.97仅VLM physics-similarity proxy。真实旋向/缺force仍失败，训练及推理成本绑定原配置。Only局部reference条件生成，不以judge当physics law。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23472。

### [UltraViT: Latency-Optimized On-device Vision Encoder for Large Vision-Language Models](https://arxiv.org/html/2607.23373v1)

exactv1 §3～6/0.B.4～5：真实目标NPU计时选异质macroblock，dense+generative两阶段teacher预训；PixelShuffle按公式channel→更密spatial，不采相反文字方向。S25Ultra/QNN INT8 encoder148.9img/s/19.1×不等全VLM或持续thermalSLO；32H100及150M×25epoch/85M/7.1M后训，不称少数据无teacher成本。Only保device-specific encoder延迟/质量取舍，不能外推不同平台完整请求。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23373。

### [Codebook Capacity Governs Perceptual Quality Across Resolutions in Hierarchical Discrete Video Compression](https://arxiv.org/html/2607.23366v1)

exactv1 §3～6/T1～3：3resolution×4K共12个fromscratch operatingpoints，层数/grid/GPU也变，β不显著不是resolution无影响或跨分辨率零shot迁移。UCF101/500heldout，AMP/4060或5080，未给多seedCI；LPIPS非人类qualitygold，estimated priorcrossentropy BPP不等H264/265真实file含header成本。K256仍只有18active，不能称永不collapse。5分Only局部容量/RD敏感性，不采用普遍容量定律。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23366。

### [The Gate Always Closes: On Injecting Auxiliary Signals into Frozen Vision-Language Models](https://arxiv.org/html/2607.23335v1)

exactv1 §3.4～6/10/11/16：冻LLaVA1.5-7B+LoRA/gate/norm/行为关闭消融，accuracy−1.25～+.07pp仅有限任务不敏感，不证全distribution相同。caption-invariance不能单独推出Eq5 readout梯度零，不采“所有image-only一阶必死”的充分条件；secondorder亦描述性。8A100/BF16/每配置单trainseed，evalbootstrap非训练方差。Only保gate/范数/consumer行为需分验的诊断，不写入该通定理。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23335。

### [WaveZip: Wavelet-Driven Space-Time Decoupling for Video Token Condensation](https://arxiv.org/html/2607.23265v1)

exactv1 §3.2/4/A/B/F：VCE change过滤、Haar时间relevance+db4空间高频gate/IDWT后压token，保低频不等保全部任务语义；独立Round未证严格和=B/allnegative guard，勿补kernel。A80080GB/B1/64frames与额外BLIPscorer、600subset全过程计时，1.59×不等10倍token压缩的10倍速度；model与budget有质量退。Only局部频域/预算recipe，不由DWT可逆授裁剪后lossless。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23265。

### [From Score Learning to Discretized Sampling: An End-to-End Generalization Analysis of Diffusion Models](https://arxiv.org/html/2607.23226v1)

exactv1 §4.1～4.3/A1～6/Eq27/30：有界支撑、全区间score正则与固定normbounded ResNet等强前提，零噪不自动满足。经验DSM仍含条件noise精确期望，最优解一致不证Adam全局收敛；Euler–Maruyama terminalTV分prior/网格/样本/optimization并有残余，S^-1/4为此上界非普遍下界。无性能实验不虚构硬件成效。Only条件理论，不作为实际生成质量证书。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23226。

### [CachedSearch: Training-Free Cached Exploration for Test-Time Search in Video Diffusion](https://arxiv.org/html/2607.23159v1)

exactv1 §3～5/H/J：cheap cache只供ranking、winner同seed/deterministicstack dense重生成，复现选中dense样本不等真best-of-N/原分布保持。Wan1.3B/GH200/B1/50steps，8pairedseeds非8train；VBench/2 capture与pilot ratio-of-means分开，motion可退。N Cc+Cf明确不含verifier费，扩N须另计judge；LTX transfer较差。Only探索/交付分离的局部证据，不授任意verifier安全或业务总预算倍增。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23159。

### [The Curse of Precision: A Data Scaling Law for High-Precision Robotic Manipulation](https://arxiv.org/html/2607.23108v1)

exactv1 III/IV/Limitations：三ManiSkill3任务拟合logfailure/logN与1/(P−c)，共享c是gridsearch假设非物理常数，precision范围外与目标N有外推。每(N,P)单trainrun约20A100h，top3最高checkpoint×100的WilsonCI不含训练噪声/选择偏差；加容量、换camera/expert会改c。成功expert筛选又改分布/收集费。Only数据/感知/策略与容差共同约束的经验，不授普遍精度下界。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23108。

### [WCM: World-Cognition Model for Generalizable Human–Robot Interaction](https://arxiv.org/html/2607.22999v1)

exactv1 II/III/AI～C：实际增量是异步reason/executor/state更新及context不符丢queuedaction、去async1.4～1.7×和去Sensing成功率对照，不因四层SLAK命名准入。阈值/原子snapshot/effectcommit细节不足，不补成严格precommit；四heldout含drawer教学，69%=9/13 postteach不是全零shot。offboard5090/robot价不含compute，3～5s summary与baseline GPU估算分账。Only有限并发/反馈/教学系统证据。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 22999。

### [MEMENTO: Memory-Guided Memetic Code-as-Policy Evolution](https://arxiv.org/html/2607.22832v1)

exactv1 Method/Settings：固定初始rollout evaluator、单elite的10hill+10macro+4cross/rejectionmemory局部，24候选不等原算法全训练预算相同；GPT5.2/3searchseeds/10episode，初始F选择与S报告相关性非独立validation。heldout厨房/圆柱迁移有限，real9/10还用3次LLM校准，不是zero-adapt。Only保代码policy记忆引导搜索的局部取舍；无已核代码/硬件墙钟全费，不新增全局进化定律。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 22832。

### [Spatial-IQ: Deconstructing Spatial Intelligence via Hierarchical Capability Tests](https://arxiv.org/html/2607.22864v1)

exactv1 Method/Results：九独立能力query与conditional chain诊断非内部因果；80K Isaac4³/3K eval/68Ktrain结构split，text hidden与image visible/MCQ设定不同。固定Qwen2.5VL7/32B、10completion/T1/1024，DAPO warmup/RL/格式奖励及32B timeout96%影响选择人口。Only保hierarchical测量与可训练局部差异，不把条件正确率当完整空间智能或无timeout上界。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 22864。

### [Do Coverage and Mutation Scores of LLM-Generated Test Suites Correlate with Their Effectiveness? (Replicability Study)](https://arxiv.org/html/2607.22880v1)

exactv1 Method/Results：318 Java focal/17projects/11models/13settings、8268suites/101123tests，100methods×1000resampling非独立训练。跨模型13点coverage相关r.861与同代码内弱相关分开；buggyinput各coverage弱、错误oracle/编译筛样和mutant聚合定义均影响结论。Only保coverage/mutation不能直接替缺陷有效性的复现边界，不授所有测试指标无用或因果关系。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 22880。

### [Evaluating and Mitigating the Misguidance Effect of Buggy Code in LLM-Generated Unit Tests](https://arxiv.org/html/2607.22883v1)

exactv1 Method/Results：misguided定义是passbuggy且failfixed，非全部passbuggy；318focal/233defects/11LLM，OnlyDoc去body但仍classcontext。四arms/额外LLMcall，先进方法误导少但failboth16→18，636doc人工检查仅两个极端模型且剩15～20%错误。Only保源代码错误会污染spec/测试oracle的有限证据，不把TN>90%混作误导或完整所有模型人核。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 22883。

### [AssumptionMiner: Extracting, Tracing, and Revising Implicit Assumptions in LLM Code Generation](https://arxiv.org/html/2607.22898v1)

exactv1 Method/Results/Corrections：assumption record+keyword/category AST最小enclosing不是programdependence/cascade自动失效；180Python/30novel与GPT4o自refs有自一致偏差。15offby1–2修正及category/span错误保原更正；heuristicaccuracy.569低于keyword.606，Qwenmapper.642另付call。compile/edit速度有退，Only局部assumption trace/revision，不以自动reference作人类gold或未实现cascade为新机制。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 22898。

### [Controlling Embedding Spaces with Text-Conditioned Transformations](https://arxiv.org/html/2607.22919v1)

exactv1 Method/Evaluation：querytext→D²+D affine/冻结CLIP query，gallery不重写但每query全局transform应用仍有成本；A100/187class/19attrs训练，unseencolor58vsseen93.9。α.5 blend非逻辑AND；cluster/HNSW估计倍率口径不闭不采用。Only保textconditioned embedding变换与索引/泛化边界，不宣任意attribute zero-shot或fixedgallery全局免费。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 22919。

### [SAGE: Safety-First Defense-in-Depth Guardrails for Verified Lifecycle Control of High-Impact Generative AI](https://arxiv.org/html/2607.22926v1)

exactv1 §3～8安全受影响域：risk ceiling优先、无feasible时least-risk未必仍守ceiling，detector independence/γ是条件，production auth/drain/rollback为接口非已部署证明。840schedules/794responses/375uniquejudgments，8可估/2Opus judgegap；84case/T0/不同caps/400wordwindow，HCS不是风险上界。Only保有限场景与形式生命周期接口，不授生产安全/完整IFC或厂商安全排名。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 22926。

### [Beyond Exact Match: How Evaluation Methodology Dominates Model Choice in LLM-Based Product Attribute Extraction](https://arxiv.org/html/2607.22949v1)

exactv1 Method/Results：MAVE200×五attr、1257×四attr、2API×4prompt/12demo，τ80 fuzzy与EM切换可主导排名；737/3172 fuzzyaccepted非goldnoise，50representative人工核非随机gold。max–min mean span不是variance/因果分解，κ也非语义真值。5分Only为本评价instrument的局部敏感性，不能把token/cost表外推所有产品抽取或训练质量。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 22949。

### [When Does Few-Shot Prompting Help? A Systematic Empirical Study of Shot-Count Effects Across Model Scale, Architecture, and Output Parsing Robustness](https://arxiv.org/html/2607.22969v1)

exactv1 Method/Results/Parser：AGNews200固定classordered6shots/5models/T0/cap20，reported70B k5 parsefailure76→2及F1变化是作者instrument结果而非能力突增。正文substring解释与colon World例不一致、regex标签清单未充分支持Sci/Tech，未核代码bugpath/复现；纠后zero.9066/k2.635/k5.785仅固定prompt非单调。5分Only保parse/shot/eval分离，不建架构或prompting普遍规律。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 22969。

### [OmniMate: Open-Ended Real-Time Streaming Audio-Visual Generation for Interactive Avatars](https://arxiv.org/html/2607.23023v1)

exactv1 §3～5，不回灌Jul29v2：LLM给duration→progress1..1000/0listen、teacher与student conditioning不同，student执行只用progress，不当target未来文本泄漏消除所有风险。LTX2.3/32H100/480p与DMD384p，27.64FPS/TTFF3.49不是user完整交互SLO。错duration/词/大motion仍失败，Only保streaming progress接口有限证据，不授任意openended无限时间或物理identity保持。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23023。

### [Structured Redundancy Modeling for Efficient Visual Token Pruning in High-Resolution MLLMs](https://arxiv.org/html/2607.23046v1)

exactv1 Method/Evaluation：semanticguide×ridge leverage后cosmask/TopK，省小矩阵逆不省完整N²pair mask；9216tokens/D3584/30%与RTX4090 selector3.5ms不含visionLM。MME prefill1813→1114和dataset6101→3601需分账，10 timingtrials非质量trainseeds，quality相对均值约100非各任务无损。Only有限pruning质量/选择费tradeoff，不把parallel当无复杂度/无总成本。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23046。

### [In-Context Learning as Implicit Policy Gradient](https://arxiv.org/html/2607.23153v1)

exactv1 theorem/experiments：单linearattention连续构造、centerreward/WoutI可精确实现hidden REINFORCE项，generalWout为类比；Fisher/KL结论需有界reward/y和single step，不证累计单调/收敛。5open/3API/8outputs/10round、100prompt的matchedprobe支持局部score使用，Sonnet pseudolikelihood不证明已认证隐式PG。Only存在性和机制条件，不将所有预训ICL等同policygradient。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23153。

### [A Reconstruction-Based Framework for Caption Evaluation Beyond Reference Captions](https://arxiv.org/html/2607.23235v1)

exactv1 §3～5/Discussion：caption→冻QwenImage重建→taskjudge是组件依赖诊断，Eq4等价误差容限不等Eq5准确率，generator简化/shift/OCR/judge可混杂。CTTD7K/15QA/task筛选仍非全部人gold；H100型号/precision/batch等ND，10×只对本task套件。5分Only保冻结测量管线的局部recipe，不把reference-free等于客观caption真值或全质量下降唯一归文本信息丢失。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23235。

### [What CLIP Knows but Cannot Say: Recovering Negation from Frozen Intermediate Features](https://arxiv.org/html/2607.23271v1)

exactv1 §3/4/Limitations：冻CLIP中层peak/anchor→ECN textvector+SCN±.2offset，局部可读信号不证InfoNCE必然覆盖；boundedoffset仍会翻near-tie。5.2M新增参数非数据，Llama生成negation非gold，单A10040GB10epochs在preextract后2.7h。ECN/SCN消融与in-domain retrieval退保留，Only embed/score分工的有限recipe，不授通用否定推理恢复。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23271。

### [Joint Optimization for Greedy Longest-match Tokenization](https://arxiv.org/html/2607.23362v1)

exactv1 §2～4/D/E：jointvocab/segmentation与forbiddenlongerprefix约束对chosenvocab保证greedy-longestmatch，非无条件最短编码。LP+ToaST/cap3只认证已实例化scope，100/200K有fullpipeline gap，300/400K仅iter2不借证书；heldout最大token−.78%且一设置更差，89.6～99.4%是boundgap闭合非token节省。Gurobi/220GB/约113h，无LMdownstream。Only有限可认证headroom。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23362。

### [On the Impossibility of Unbiased and Length-Invariant Policy Optimization with Outcome Rewards](https://arxiv.org/html/2607.23364v1)

exactv1 §2/§3 Theorem6/Eq23～25/34/38及§4.2具名纠错域深入。Assumption2只每length有content随机定长policy，并未保证各∇J非零；Eq23/24到25取消gradient的推导缺层，额外Γ不同条件不补此缺口。保原反证但不宣定理已被反例推翻，不加自拟条件救原theorem；99.9%只token系数计数不是score向量norm份额。原6不改，中央impossibility暂缓、不用于Books或正面设计；重开需原前提有效证明/可核反例或正式修订。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23364。

### [Confidently Wrong: Exception Chain Collapse in Frontier LLM Rule Evaluation](https://arxiv.org/html/2607.23386v1)

exactv1 §5～7/10具名harness与alias域：DSL/SMT仅保证给定正确spec执行，benchmark goldfixture非LLM端到端100%。GPT5.3 3/11→7/11为truncatedemptyanswer修复，GPT5.4 loweffort7/11 Finding5撤回、不是全篇withdraw；Opus4.6 samealias61/68→67/68，March旧率不授当前。225构造场景/非律师作者/三个trial不等普遍安全，<1ms只编译后执行。Only有限异常链与仪器纠错。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23386。

### [Two Regimes of Chain-of-Thought Unfaithfulness: Behavioral Detection Fails Where Models Are Wrong](https://arxiv.org/html/2607.23458v1)

exactv1 §3～7/9/A/G具名label/scorer域：ft1/2错、3/4对与odd/even95.7%非全一致，storedanswer×gold/aggregate支持documentation映射错不指控全部标签错。storedscore反向AUROC.651不能直接部署，correctness oracle不筛未知答案；wrong270CI含.5不排除小效应，correct363与transfer局部。2RTX3070/NF4 teacherforced trace/probe非生成因果，Only先核标签与跨regime验证，不授truthmonitor。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 23458。

### [The Cost of Knowing: A Resource-Aware Protocol for Benchmarking Hallucination Beyond Static Leaderboards](https://arxiv.org/html/2607.24063v1)

exactv1 Framework/Tables3/4/β0说明定点深入：公式Q=αH−βP，但Table4 β0仍.9166−.3899=.5267、.9189−.4=.5189，Table3 β.01也按扣.4；P若声称已含β仍须解释β0非零，原文未给一致可复算定义。故保原5，中心scalarization/ranking暂缓，不以成熟成本原则替代该增量Only，也不删反证/改分。GPT5是simulatedpreview非API实测；四resource向量可作作者setup事实但不支撑正面排序/Books。重开需P/权重一致定义与可复算原records或正式更正。 详细原件/方法与对照记录见[本次补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)中精确ID 24063。

### [Novel Claim or Déjà Vu? Rethinking “Contamination-Free” Dynamic Evaluation for Multimodal Automated Fact-Checking](https://arxiv.org/html/2607.23514v1)

exactv1 §3/4.1～4.4/C/D/E：不联网生成factcheckarticle→GPT4omini提oracle/generated evidence→Hungarian METEOR/embeddingmatch；定义是有足够已知evidence可跳检索的**potentialcontaminationrisk**，不能据相似重建证明某postcutoff完整article在训练集/逐字记忆或模型cutoff欺骗。四case包括旧政策/2022event与birthyear+年龄法条组合，说明新发布日期≠新知识，组合推理可合理成功而非数据泄漏。Only保novelclaim/knowledge novelty分离与有限去污染诊断，不照录training泄漏定论或通用模型榜，未复现。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 23514。

### [Auditing Alignment Controllability in LLMs via Political Axes](https://arxiv.org/html/2607.23519v1)

exactv1 Method/Results/Limitations：7commercialendpoints/13systempersonas(12steered+baseline)/70forcedLikert/10replicates=63700responses、May19～21API/T.7；非user对话中自然drift，更非训练alignment因果。baseline displacement与targetproximity分开，右侧移动更远可因原起点geometry，不等右向更服从；context大效应部分由设计涵盖极端prompt，3/7二维vs5/7经济轴saturation不混为单比率。Only保静态点位与受控响应profile/测量缺失分离的有限证据，不以政治领域观点准入、不造训练因果或长期Booksgap。 NULL-neutral采集误记已改为NULL/excluded分母并一次repair；core64中54恢复/10missing，broader192主轴|Δ|≤.124pp，只是仪器修正非新模型机制。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 23519。

### [Delegation Intelligence in Deep Search: A Controllable Framework for Disentangled Capability Diagnosis](https://arxiv.org/html/2607.23524v1)

exactv1 §3～5/B/C必要，Atom省略不替v1核心。reverse-documentgold/subquery合成+跨familydistractor必须违反query已限定version/time/source约束；C1query+gold/C2queryonly/C3irrelevant/C4distractor四view是filter条件，C2失败不证无parametricmemory。3samples P@1/3非多seedtrain/稳定推理路径证明，heldoutjudgeDeepSeekV4flash非target而同family部分bias仍可能；constructionGPT5.2/Opus4.6不target。Only保可控缺证据/位置/toolaccess分账的评价recipe，不把taxonomy或领域组合本身当贡献、不授开放网络SLO/无遗漏，未核代码复现。 SettingII仅33手选样本移除gold后在item-local documentpool搜索，不是开放web；429样本与94/100人核usable也不证明全体gold正确。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 23524。

### [Towards a Relevance Posterior in Neural Information Access](https://arxiv.org/html/2607.23561v1)

exactv1 §5.1～5.3/6.1：additive prior/rankfusion是成熟方法，本文不因posterior/amortization术语准入；**采用增量收窄为固定在线top100预算下实际firststage负收益而downstreamreranker正收益的局部边界**，不是已实现动态budgetcontroller。旧QualT5 querylessMSMARCO qualityclassifier离线缓存，γ1未calibrate；不够校准条件不能称真实Bayesianposterior/scoreorthogonal或零总成本。Only保这一受控pipeline反侧而非成熟prior重命名/宣称实控预算，未核代码、不强造Books长期gap。 SPLADE固定firststage nDCG .7258→.6687反降，而下游reranker .6729→.7214反升；RTX4090/top1000候选再top100在线重排，不把缓存与零总成本混同。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 23561。

### [Try Once, Then Optimal: De-Redundified Procedure Memory for Cross-Episode Exploration Amortization](https://arxiv.org/html/2607.23702v1)

exactv1 III/IV/V：一次uncoveringencounter即使任务失败也可揭hiddenstate→从预设有限K蒸馏非冗余procedure→VLM用对象首帧instancekey召回；soft-biaspolicy训练用**first-retry前opening**条件，不盲服storedprocedure。只有reset-hiddenstate实验，persist/history新state与selfcorrectingwrongentry仍future；aliasingobjects不能保证key唯一，wrongentry会反复召回/重复花探索而非memory自动repair。Only保失败可reveal与retrievedprocedure需feedbackoverride的有限验证，不授任意对象“一次即最优”，未执行robot或代码。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 23702。

### [The Intruder Threshold: A Spectral Law for LoRA Fine-Tuning](https://arxiv.org/html/2607.23711v1)

exactv1 §2～4/7：corematrix谱等价为精确代数，free-position spikedthreshold另需genericdirections；finiteempiricalD在σ1有pole，z0=σ1(1+ε)/fullvsbulkedge是声明选择，不是无自由参数。no-fittedparameters不等预训练谱独自预测任意未知adapter strength：s*分母需γσ1(BA)，budgetcalib还需priorrun常数。内部prespecified非externalregistration、单recipe多数singletrain、仅两config补三seed，limits保留。Only保精确诊断与概率预测/有限干预的层次，不回灌currentv2或声称已部署自动谱安全，未复现。 18adapters/9840相关layer的主命中.822，.98 edge是用自家数据选择的另一变体，不借其外部calibration；normmatched/lowerLR对照亦不支持普遍谱安全。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 23711。

### [Outcome-Confounded Local Supervision in On-Policy Distillation](https://arxiv.org/html/2607.23731v1)

exactv1 §2～6/9/A.6：sampledtokenlogratio k3=exp(−r)−1+r分bin四象限与finaloutcome交叉，k3单样本非精确prefixKL、广播outcome不token正确label。Qwen3 8B/32B mathDAPO5000池、8dataseeds×32prompts×4=1024rollouts/T1/topP1/cap4096/penalty1.05/no-thinking，67.84%AOF是tokenmass非67.84%全错tokens/sequence；wrong长1269.7vscorrect793.2，sequence/format/cap审查保。HW/precision/totalteachercomputeND，Only保localagreement不蕴含trajectory正确/creditlocation与预算化负结果，未复现或造新Books长期缺口。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 23731。

### [WISERouter: LLM Routing with Workload Budget Constraint](https://arxiv.org/html/2607.23765v1)

exactv1 §3～7/A/H.1/H.3：embedding1536→KmeansJ16固定context统计，ALP随remainingmeanbudget/remaininghorizon重解LP，nullskip保证可行；Offline固定mean，Onlineleastinvoked探索joint估quality+tokenprice后利用，共同explore/deploy预算。**约束是expectedcost且用mean更新，不是每条随机realizedbill硬保证/SLO**；rarecontext没到不能保证每pair恰有ε/K，theory需iidπmin/非零costgap+ratiosep/足够探索，confidence停测太保守实际固定schedule，不授任意drift/未知horizonregret。precision/LLMcap/统计重复完整协议ND，Only保workloadbudget与explorationcost显式化recipe，不把LP数学/局部图证明成billneveroverspend，未运行solver。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 23765。

### [How Context Attribution Handles What the Model Already Knows](https://arxiv.org/html/2607.23804v1)

exactv1 Problem/Protocol/WMDPCyber++/Evaluation/Discussion/B：base/LoRA相同context四arm(no/full/rmtop/toponly)的taskaccuracy utility/necessity与RBO稳定分开，rawperturbationranking不是文献支持/citationtruth。训练corpus来源标签可控≠实际使用因果可识别：base noctx仍42.2/53.8、一次答错不证明完全无先验，FT改representation可合理改contribution，不能把CAC下降本身定为不忠实。2H100/greedy/LoRAr16α64/B4×acc8/AdamW1e-4/3epochs，precision/caps/totalattributioncallsND。Only保counterfactualcontribution与corroborativesupport/controlledexposure分账的局部边界，不把训练member等实际evidenceusage写成Books保证，未复现。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 23804。

### [Latent-LoRA: Compact Latent-Space Adapters with Gradient-Free Routing for Continual Learning](https://arxiv.org/html/2607.23837v1)

exactv1 §3/4/5/C.3：沿LoRAXS固定truncatedSVD UΣ/V训练r²R，Σ-weightedcrossR正则控制**同一固定输入下层扰动内积**；不从EckartYoung推任意finetuneggradient最优、也不从层bound推出全网络loss/旧任务零遗忘，深层输入可变。每task独立snapshot不改但softblend/router会变；GMM用frozenembeddingmean/Kmeans5means/共享pooledcov更新，新task加入会改posterior竞争，stationaryrepresentation非stationaryrouting。T5Large/XL/Llama7/8/13B、15tasks/twoorders，各3seed、A100、30T5/15Llamaepochs/B8/4、r32对baseline8、max50greedy/precisionND，不能混同rank或LMcaps。Only保compact-update×non-gradientrouter组合的有限memory/interference取舍，不授无限task/no-forgetting或全E2E80×省，未核代码。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 23837。

### [Controllable Diversity in Normalization-Based Implicit Ensembles via Softmax-Temperature Modulation](https://arxiv.org/html/2607.23860v1)

exactv1 §3.1～3.4/4.3～4.4/A.3/A.4Transformer：每member boundedσNormscale+freshhead/共享backbone，跨member softmax温度正则调参数分配，不是M独立基座或一次forward免费M模型。pretrained转换kℓσ(logitγpre/kℓ)+β仅**positive pretrained scales/非零层幅**可保持norm输出，且heads重置使全network原函数不自动完全保持；原文明示tested positive不外推negativegamma。ViTB16同checkpoint/SGD.01/B256/M4/3seeds/10K或20Ksteps，σ方法no-warmup区别保；BERTSST2 M3/5seeds不混。Only保norm-only可调diversity及共享feature盲点的有限calibration证据，不授安全置信保证。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 23860。

### [DICA: Dual-Indicator Guided Contrastive Alignment in Multimodal Large Language Models](https://arxiv.org/html/2607.23944v1)

exactv1 §2/3/4/Limitations/D.3.6：VAE是视觉token归一attention entropy非variance、OIC是image/text-only输出KL；高entropy或低KL只是诊断proxy，不认证hallucination/cause或真实视觉evidence。Normal/Descriptive/textonly三stream，entropytrigger用JSD权重相减hidden、OICtrigger选与finalattention最大JSD的中层contrast；Eq19称logits却取log，未披露概率化细节不补造实现正确性。fixedthreshold迁移/visionblindspots限制，Only保双proxy按需contrastive解码recipe，不新增因果幻觉检测/安全边界定律，未核实现或复现。 三stream在A100/LLaVA1.5与QwenVL本设置约2.5×及.04～.08s额外每token，不是零推理费；部分CHAIR/recall不胜对照，ND设备细节不补造。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 23944。

### [SyRuP: Enhancing System-Prompt Following via Reward-Guided Prediction in LLM Decoding](https://arxiv.org/html/2607.23991v1)

exactv1 §3/4/Limitations：frozenLM的systemhidden单列KVmemory，crossattention+MLP z·tokenembedding rewardhead，65Kpreferencepairs的mean-token BradleyTerry训练不等每token真实adherencegold。topk10只保baseplausiblecandidate，score logit+λr .05reward+可选λc2系统/neutralcontrast；不保持原samplingjoint或保证fluency/safety，候选外无法救。三backbone1.5B/3B/8B各head两epoch/AdamW1e-4/每headmodel-specific，greedy/cap1024；Multifaceted同familyheldout/GPT4ominijudge每response三次非三训练seed，重写版IFEvalOOD非原prompt协议且Llama8B71.24<GenARM71.43、3B65.12<DeAL67.53。Only保specmemory显式reward接口与局部成本取舍，未复现或新写Books。 成本要拆reward-only25.5ms/1.04×与hybrid53ms/2.18×，不能把轻head倍率授含两次contrastive解码；不以遵systemprompt等于promptinjection安全。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 23991。

### [Disentangling Semantic Attention from Structural Bias in the Attention Manifold](https://arxiv.org/html/2607.24017v1)

exactv1 §3/4/5.1～5.4/F.1：text×imageattention按text平均作structuraltemplate，visualfeaturevariance sigmoid调强度、ReLU减template，再按purifiedsparsityconfidence补部分removedmass；不是证明meanattention全是queryinvariantnuisance，shared真实语义也可被减，SNR→flatlikelihood是**额外假设**而非低attentionSNR必致hallucination定理。Redistribute同row相乘不改变剩余token相对比、γ<1只补部分mass/allzero row不能凭epsilon恢复，不授normalizedattention原模型等价。理论Bayes解释不需要全proof因不正面采用其因果承诺；Only保带saliency约束的attention干预recipe/反侧，不授对任意promptattack防护或attentiontruth，未核实现复现。 Gaslighting评价.41→.42s/it与CHAIR主表3.40s属于不同评价人口，不能合成通用速度；POPE精度/召回有取舍，亦非对抗安全认证。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 24017。

### [A Motion-Aware Vector Quantization Framework with Centroid Reuse for Efficient VLA Inference](https://arxiv.org/html/2607.24148v1)

exactv1 §3～5/6.1/7.1～7.4：上一VLA输出3Dactionnorm阈.8推下一execution/transition状态，不是当前contactsensor/安全判定；小动作精度敏感是LIBERO/OFT局部噪声实验，wronglagprediction/新场景不保。离线两VQ配置4.125/3.125avgbit动态取codebook/index，spatial相同centroid先加inputs再乘、temporal是**同activationrow跨weightcolumns**重用非跨robotsteps旧activation不变。算法Python实际GPU反而performance loss45.2%，6.5×/75.5×energy来自cycle/Ramulator+Verilogsynthesis28nm500MHz缩至7nm估计/3.9pJbit，不是实片测得；A10080GBHBM2e1935GB/s，baselineOpenVLAFP16/OFTFP32/余BF16不同。Only保state-sensitivequant与centroidreuse硬件协同/GPUpenalty边界，不授零精度损或已部署实机加速，未运行RTL/robot。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 24148。

### [UniGen-AR: Unifying Visual Generation with Auto-Regressive Modeling](https://arxiv.org/html/2607.24157v1)

exactv1 §3/4/C必要：Infinitynext-scaleVAR前接referencecontext、MLLM只取含imageconditioning的textstates供crossattention，reference不predict/notloss、target维持coarse→fine；C明确reference用**rawencoderfeatures而非quantizedtokens**，不据主文简写声称部署全referencebitcode。Qwen2.5VL3B+Infinity2B总容量非只2B，StageI冻结两主干仅norm/proj/unconditional对齐、II训练Infinity fullmix，8M对/15任务、T2Iprob.25，不以任务数/组合本身准入。StageI2epochB256约3day/II100K B128约7day单H100node(卡数ND)，trainfloat32/inferBF16有敏感参数exception，固定512²；SD3diffusers28step对照与已发表其他baseline非全同budget。Only保conditioning/nextscale边界与训练对齐recipe，不把“AR优diffusion”普遍化或新造Booksgap，未复现。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 24157。

### [Where Quality Breaks in Compressed Short-Text Generation: Staged Bottleneck Localization](https://arxiv.org/html/2607.24176v1)

exactv1 III/IV/V-A～F/Conclusion：TinyStories GPT2tokens64→VQVAE2 32→top16、两512codebooks、MDLM-SUBS再decode，256pairedrecon/251～256generationlogs/四geometrysetting，单releasedimplementation/singleruns不是matched多seed重训。共享externalGPT2 scorer originalsmedian15.17→recon27.36、p9525.10→98.91定位codec处已出现评分退化；codeusage512active/perplexity478等只排trivialcollapse不证语义保真。Only保stagedreconstruction/下游共同scorer与proxy分账的有限诊断，不把PPL当完整semanticgold/长text通用定律，未运行artifact。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 24176。

### [CAGE: Cognitive Attribution Graphs for Faithful Inline Citation Generation in Long-Form Question Answering](https://arxiv.org/html/2607.24236v1)

exactv1 Prelim/VCAS/CMI/SCR/Experiments/Limitations/A：answerunit→documentset+supportrelation先graph再mapconditionedanswer，emptygraphabstain/retaineddocunion；由固定answersemantics+固定graph将citationtargets变一个，是**条件定义**非graph内容必真、LLM必遵约或citationtruth证明。generator与validator均GPT5.5产7.8K CMI/2.3KSCR，结构connectivity不等entailment；同模型selfconsistency与TRUE-NLI judges残差保。4A80080G/BF16/fullSFT/3epoch/seed42，CMI默认Qwen3.5-9B额外推理+训练，不将0.5B SCR收益冒“只0.5B系统”或lowdeploymentoverhead实测。Only保显式supportunit与两stageerrorpropagation边界，不回灌currentv2/不据“cognitive”命名写长期机制，未复现。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 24236。

### [DynaCalKV: Key-Value Cache Compression via Head Grouping and Adaptive Rank Allocation](https://arxiv.org/html/2607.24331v1)

exactv1 III/IV：Fisher分层预算、CKA agglomerativegroups与energy初始化ri再greedy ΔE/α减rank，在可变组下以ReCal4-head参数上限约束，offline选cluster数用recon+rankunused λ1；“dynamic”是离线模型适配不是逐请求在线headgrouping。Value从旧ReCal校准交替闭式需相应Gram可逆，不补ridge/伪逆实现，数据weightrecon不等所有attentionquality。T4/Palu重实现ReCal、WikiText2calib/三1～1.8B模型、precision/calibN/sequencecaps/B/seedCI/实测latencyND；TableI 18.23/16/65.23%为**Key factor参数减少对ReCal**非总KVbytes/峰值HBM或speedup。Only保已GQA少KVhead继续分组风险与低秩表示/校准的局部取舍，不授无额外infer开销或全cache最优，未运行实现。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 24331。

### [Beyond Aggregate Risk: Role-Stratified Conformal Risk Control for LLM Tool Calls](https://arxiv.org/html/2607.24343v1)

exactv1 Problem/AggregateFailure/Method/Experiments/Discussion/A detector-exchangeability/F：field是执行单元、role是calibrationstratum；V(r)=P(violated∧allowed|role)含clean，Vatt=条件attack，traceASR是另分母，不能以低prevalenceV保攻击条件泄漏。aggregate α/pr弱界+两分布反例只对相应aggregate-observable类；rolethreshold CRC loss单调，1/(nr+1)floor、expectedguarantee与CP/Bonferroni simultaneous高概率证书分开。Only保认证单位、稀有role样本与runtimeauth分离，不授完整IFC/noninterference/工具选择ordering安全，未核codearchive全proof或复现。 主实验同episode多个field相关，iid episodes不自动给field独立的CP证书；credential仅0～22校准需pool不能单独1%认证。source冻结阈值的shift实测不等fresh保证，target-labeled重新校准仍有条件/高overintervention成本。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 24343。

### [When LLM Defenses Backfire: Characterizing Safety, Performance, and Cost Trade-offs](https://arxiv.org/html/2607.24392v1)

exactv1 §2.1/3/4～7/AppendixA/B/C/E：11个defender在6个openinstruction模型，安全轴实际250 unsafe XSTest原始queries/GPT4omini三类judge+200抽样人核，未见自适应attack优化/advanced token-level jailbreak实验，不能从§8建议授SmoothLLM普遍抗自适应或“最大安全”部署保证。safe OA1000+XSTest200的full/partialrefusal、GSM8K1300/IFEval500/MMLUPro health900 law/math约1300分账；后者主要Llama/Mistral/Qwen三模型不是六全交叉。Only局部measurement profile，不新增成熟security通则到Books。 Table4 Qwen SelfDefend FR52.4+PR53.6>100不合互斥定义，不求和为误拒总率；8×A6000但precision/batch/计量单位完整口径ND，XSTest不授adaptiveattack保证。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 24392。

### [Context Is King: How In-Context Specification Shapes the Geometry of Concepts](https://arxiv.org/html/2607.24425v1)

exactv1 §3～7/AppendixE必要patch：8模型Gemma4/Qwen3.5/Llama3.1，以≤12centroids/late0.75layer/lastprompt预生成residual+mean-centercosRSA测declaredcycle/tree，10scrambles/层级6、95%CI；natural/conflicting/arbitrarytokens、form×wrap和anisotropynull支持有限概念重排而非固定自然ring，tree主要depth/部分branch非faithfultreeembedding。large31B/27B双向operand-substitution patch在2scrambles×42pairs同context donors可令继承imposed/natural successor；rawresidual未rescale，normmatchedrandomchance.14排除纯范数，wrongslot两live层仅bracketidentity-binding，不自证几何manifoldaxis是因果carrier。HW/precision/完整decodingcaps/wallcostND；局部存在与表示读出/行为因果探针边界为Only，不把“storedlookup不可能”扩成排除任意contextindexed计算表，不新增Books一般心智公理。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 24425。

### [What do Reward Models Memorize?](https://arxiv.org/pdf/2607.24484v1)

实际读PDF完整p1～9及p15～17所需split/model/train：Llama3.2-1B、全projectionLoRA r/α32约22.5M参数；PRISM57.9K/Community137K preferencepairs，25user-levelsubset每用户20in/5out，CM=TM−TG为在该训练recipe下随机删用户的有限估计，不是逐pair独立反事实/训练membership或隐私抽取证明。用户co-occurrence优化仍最多3/5；只有5out估计高方差，25splits不是25独立外部数据/模型族。HW/precision/LR完整值/batch/成本ND；作者预期fullFT泛化未经实测。Only保用户隔离、过训练时点与shortcut审计的局部证据，不将全部discriminative/frontier RM判不可用，不无条件改Books训练目标，未运行代码/全32页附件。 3ep在最佳validation1ep以后，SHAP/SAE关联非因果，不能由此否定所有RM；margin公式与Community文字不一致不用于实现。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 24484。

### [DecoupleMix: Decoupled Ratio Search and Convex Allocation for Scalable VLM Data Recipes](https://arxiv.org/html/2607.24516v1)

exactv1 §2～4/6/AppendixC：dataset为atomicunit、150sample Seed1.6判quality/difficulty，interclass coordinate单变量余量renormalize是heuristic不是jointglobal optimum；intraclass linearq/d+entropy concave maximization/boxsimplexECOS仅给该proxyobjective全局解，需可行bounds且γ0可非唯一，不证训练质量最优/semanticdiversity。fixed r/T/allocator入新source测总admission+withinclassrebalancing，不隔离sourceintrinsic质量、不使其他domain零影响。2.5B搜索迁移5/10B和32B matchedstacking +1.2avg是局部复用，不能称universaldata properties；Table2 OCR仅+.3/offtarget最高.6、stackOCR+1.5/avg+.1，说明控制变量收益不等所有目标指标更高。Only保层级预算固定与source-policy评价recipe/有限迁移，不为成熟convex/控制变量常识强造Books gap，未运行solver。 10B480GPUh/全实验3500GPUh，GPU型号/precision/多seedCI未披露。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 24516。

### [Locks: Page-Local Compact Key Summaries for Efficient Long-Context Decoding](https://arxiv.org/html/2607.24555v1)

exactv1 §2～5/C.1/C.2/C.6/B/E/F：B16page localcenteredGram/SVD r8，int4basis/int8coeff+centroid约10%额外KVstate；page完成一次build，query重建B logits/LSE、GQA normalizedsharemean选共享pages，sink/recent计在b内，全KV仍resident因此不是容量压缩/offload。固定sharedlinearprojection contentblind仅相应centroid+fixedsketch类，不覆盖adaptive/nonlinear/codebook；Theorem1 unquantized η最大误差+valueboundR，量化仅测、极尾大导致常数qualitative，groupmeanoptimal不授每head/每任务质量保证。实际v1 H200NVL/bf16/TP1/vLLM.24/fullgraphs/prefixcacheoff、GLM4-9B-1M b2048，192samebatchsteps的sd非独立训练CI；16/32K .98/.96×、1M fasterdense2.02×，summarybuild .55～3.72s独列，steadyTTFT不含firstbuild/699sprefill不忽略。Only保page-scoped representation与select/read/retain分账的局部工程证据，未核code/kernel或复现，不重写Books已有稀疏选择公理。 不回填currentv3 GH200/offload。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 24555。

### [Evidence Attribution in Visual Document Understanding without Coordinates or Region Labels](https://arxiv.org/html/2607.24651v1)

exactv1 §3～6/Limitations/AppendixA/H：VLM出answer+quotes，MinerU blocks/imagecrop Qwen3VLembedding2B→全docHungarianinjective assignment(quote>blocks退独立top1)，忽略预测page可修pageerror，但始终assign也会给hallucinatedquote看似合理框；无caption图不能quote，不保证证据真的生成因果来源。719/987可验证有text PDFs、440docs/median34max182，六openbackbone/allpages1MP/greedy/thinking4096非thinking1536；samebackbone加parser/retriever不是纯format因果，q+a retriever三模型甚至胜quote，不能宣location缺口全由格式而非系统组件。GRPO仅Qwen3VL8B一个seed/LoRArα64，LongDocURL1584+83val、up-to30page由gold evidence-page定位窗口，因此region-label-free≠无page标签/无goldanswer监督。Only保输出接口/解析器上限/额外citation预算与attributiontruth分开的有限设计证据，不无条件写“native grounding已恢复”或新的Booksgap，未复现。 单seed GRPO Rec39.9→51.3伴quotes2.1→4.6，precision37.6→26.5/F132.2→28.8，按retrieval相似度或自身顺序截断到baseline引用数后，不保召回优势；goldanswer+goldpage window非完全无监督，3H200约85GPUh与cacheable doc解析/半分钟embedding另费。 详细必要方法、关键评价及原件定位见[补充记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)精确ID 24651。

## 5. 缺口与下一步

无尚可执行的普通待办；扫描、准入、日期核验、必要证据及Books写入均为0，日级独立验收已通过。以下均为本窗终态保留项，已穷尽当前可用有界入口；不用于正面证据、Books或无遗漏断言，不冒称受限Coverage/Evidence已通过：

- 来源片：Google [Pubs](https://research.google/pubs/)历史Jul28日字段片（DeepMind已检查，不用year/month/search空补日级覆盖）；MiniMax[旧Agent Tech Blog](https://agent.minimax.io/docs/techblog) Jul28片（中文Blog目标段已检查，现Code重定向/llms仅Sep起不代历史）；Hunyuan既有Jul05平台Stop所限目录片（最终URL当时未确认，本日未重试或绕行，不泛称机构禁令）。前两者需含精确历史日期/相邻停止的官方目录、存档或具名原始发布；Hunyuan需合法继续条件明确或该精确限制解除，不换入口规避，独立已公开artifact不替目录覆盖。各失败入口/已有恢复见[记录S03](../_sources/daily-20260729/SUPPLEMENT_20261114.md#s03-来源资格尾的有限停止依据)。
- 新日期资格：[2607.28667](https://arxiv.org/abs/2607.28667v1)、[2607.28670](https://arxiv.org/abs/2607.28670v1)最早Jul28T00Z至registered Aug03T01:41:26/30Z的完整区间跨BJT日；官方abs提交字段、无dayheader月表、day路径失败与定点检索未提供直接公告，不能截取Jul28或列为确定候选。仅精确v1官方日公告或有效有日期的更早正文可重开对应资格，不扩整月。原字段/原件保留。
- 中心采用争议：23838 TriShieldRAG保6分，原安全命题受官方更正及适配攻击反证影响，重开需有效修正机制/命题及相应自适应攻击和良性代价证据；23364保6分，原前提未支持取消各定长policy梯度，重开需原前提下有效证明、可核反例或正式修订，不自补假设救定理；24063保5分，Q/P/β在Table3/4及β0说明不一致，重开需一致定义与可重算原records或正式更正。各保双方证据与精确采用边界见§4，不以降分、删候选或标签替代未决。

24887/24900属于原123已保完整行，仅身份去重；新组合未确认Jul28不改变冻结旧日期/评分/有效采用，**不是新增资格缺额，不追旧日期或重开技术**。分母前的明确排除与官方撤回仅在[原始筛选记录](../_sources/daily-20260729/SUPPLEMENT_20261114.md)及独核记录保留依据，不在正式候选或证据段重新列项。OpenAI RSS/Anthropic主listing真实分页/MiMo Blog元数据均已恢复，不保已解除的catalog缺口、related-card混集或crypto伪日期冲突。

下述为启动旧小时窗的历史关闭记录，保留去重用途，不替本次完成状态：

106 项降级材料已全量重读标题与完整摘要：第一次恢复 68 项，独立 false-negative 审计又从余下 38 项恢复 20 项，最终 18 项维持 pre-denominator closure。维持关闭的精确集合为：

- 单领域应用或非大模型系统机制：`2607.24859`、`24875`、`24981`、`24996`、`25019`、`25082`、`25356`、`25566`、`25583`；
- 局部方法或 operating point，未改变长期设计 contract：`2607.25818`、`25857`；
- survey、perspective 或既有机制包装：`2607.24759`、`25032`、`25076`、`25379`、`25380`、`25507`；
- 因果证据不足且三维评分未达到候选阈值：`2607.24769`。

原小时窗当时的历史关闭记录为：没有 blocked、disputed、整篇 withdrawn 或 Materials Request；这不适用于本次补充的终态保留项。20 项二次恢复材料中，14 项完成 Books Integration，6 项经真实正文锚点审计判定 Existing Coverage；`2607.25818` 与 `2607.24769` 经 exact-v1 审阅分别仅为 4 分与 3 分，保持候选分母之前关闭。最终 123 项候选中，69 项 Integrate、54 项 Existing Coverage，待审阅、待写入和待材料项均为 0。

## 6. 复核

本次复核者：`/root`（唯一非作者）；结论：通过（[R77 DAY及最终保存复核](../_sources/daily-20260729/REVIEW_20261114.md#r77-日级验收通过待真实最终保存)）。本日R2～R77已核有界查询/停止与NAV范围、全部160新增评分家族及1重要修订的准入/日期/必要证据、Only/H采用边界；唯一整合24377的Ch49实际正文/前后两肩/本人注于R11 actualPOST通过，不重复审已验层。排除层至少独核9个具名样本：4个arXiv代表N检验系统类比/语言局部改进/foundation范围，2个机制含糊边界项补读后关闭，2个官方撤回/身份纠错信号，以及Anthropic crypto正文1项；身份、原文和理由详R77及其所引R层。其余明确排除/未抽检NAV及其他机构历年材料未冒充独立全量审查，未发现需扩大受影响排除集合的共同错误理由。3来源片/2新增日期资格/3中心争议已终态隔离，普通扫描/筛选/必要证据/Books写入及held均为0。V3、198本地引用及5个片段引用、旧123完整行/原小时窗/完整旧§4连续一次与限定diff检查通过；最终盘面由同一非作者核对，不重存Books。下述历史复核仍仅说明原小时窗，不替本次验收。

复核者：`/root/july_evidence_crosscheck`（closure false-negative 审计）、`/root/july29_agent_books`、`/root/july29_books_review`、`/root`（归并与写后语义验收）
结论：通过

独立复核重新检查了 38 项剩余 closure 的标题与完整摘要，并对恢复的 20 项逐一完成 exact-v1、三维评分、owner、Books disposition 和证据边界审阅。所有 Integrate 项均已写入真实机制正文，不以 trace 标签代替正文；写后验收核对了 canonical owner、旧方案与约束变化、控制权、trade-off、failure mode、fallback、Source Family marker 和 Daily 链接。最终算术为 `570 raw = 123 candidates + 447 closures`，无待审阅、待写入或待材料项。
