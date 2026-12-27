# Daily Research — 2025-08-06

**规范：** V3
**窗口：** 2025-08-05 ～ 2025-08-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-15T07:45:00+08:00

## 1. 结论

本窗确认140个唯一材料家族：137个arXiv精确v1、gpt-oss、Genie 3与Opus 4.1发布/纠错。全部已完成题摘/公开核心、具体增量准入与评分校准及所需证据审阅；76项5分、64项6分，没有按数量或书稿产出配额筛选。35项真实融入既有Books owner、71项已有覆盖、14项仅报告、20项中心主张争议暂缓。35项均已真实保存、作者全差额磁盘自读并经同一独立复核者实际POST；书稿仍为Draft，不声称实现或实验已复现。

重要差额集中在：K通道与V/token消费不同的缓存压缩、低比特/稀疏产物与真实执行布局、双向/partial过程评分的不同观测权限、持续学习/元预训的真实训练消费者，以及多模态证据、检索状态与物理/安全提交的边界。Opus 4旧anti-hack基线5%→19%的官方纠错只重开其依赖判断，不当作4.1回归14个百分点。

发现入口包括五个宽DataCite切片去重763身份、收窄主题切片去重170，以及官方主题API去重388身份；这些集合互有重叠，不相加、不称当天有效论文数，也未变成整类Methods队列。实际主题、同义表达、分页/停止、正控、scope纠正与全部发现/排除见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§4、7–8、11–14、18–23、27、29、33、37–40。宽月列表仅有界相关标题查漏，未做arXiv catchup。

两篇具名材料的首次正文公开日期与若干机构历史子流仍被精确隔离，20项中心争议不用于中心命题的正面证据/Books。完成这些边界内的工作不等Coverage/Evidence全获证明或互联网上无遗漏；日级独立复核R104已通过，本次真实完成稿的写后核验以同sole实际FINAL记录为准。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Aug5发布](https://openai.com/index/introducing-gpt-oss/)完整公开核心、[当日card](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250806/gpt-oss-card.pdf)§2/Table1等必要域；发布页/card为具名正控，未把后来arXiv版本回投。 | 已检查 | 本次已知事件所需原证无缺；不授全站无遗漏。 |
| SRC-ANTHROPIC | [Opus4.1](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250806/opus41.html)与官方card必要§5/Table5.B/脚注3；同日GSA采购声明核心N。当前card轻检changelog仅Sep15鸣谢，不遍历无关能力/附件。 | 已检查 | 只采用当前官方披露与版本边界，不冒已恢复Aug5逐字历史副本。 |
| SRC-GOOGLE-AI | [Genie3](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250806/genie3.html)完整公开核心；GoogleResearch当前pubs可见入口、Aug5官方域限定检索与精确日CDX为空即止，见作者§7/25/40。 | 受阻 | Genie3证据足；GoogleResearch Aug5完整历史pubs子流未恢复。 |
| SRC-META-AI | [过滤页](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250806/meta-aug5-publications-entry.html)148results，仅定位Aug5 OMC25/FastCSP两science标题N；当前首屏、官方日期检索与日CDX有限恢复。 | 受阻 | 不扩其他月份/Methods；过滤切片外Aug5历史研究目录未恢复。 |
| SRC-QWEN | [当前入口](../_sources/daily-20250806/qwen-entry-parsed.txt)与Aug4 Qwen-Image发布正控；Aug5技术报告精确v1必要域已审，同族只计一次；官方日期检索/日CDX为空。 | 受阻 | 已知技术报告已处理；Blog/GitHub其余Aug5历史事件子流未恢复。 |
| SRC-DEEPSEEK | [Aug5首页1](../_sources/daily-20250806/deepseek-historical-entry.html)/[首页2](../_sources/daily-20250806/deepseek-historical-entry-second.html)八research链接全核；banner指向[May28旧事件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250806/deepseek-may28-control.html)，无新Methods。 | 受阻 | 首页已检查不等news/GitHub全流；Aug5首页外历史子流缺失。 |
| SRC-MOONSHOT | [平台/GitHub当前入口](../_sources/daily-20250806/moonshot-entry-parsed.txt)、官方域Aug5中文/数字日期查询、精确日CDX空；只核已显示窗口/停止点。 | 受阻 | Aug5 Blog/GitHub完整历史子流无法从当前可见入口恢复。 |
| SRC-TENCENT-HUNYUAN | [首查Research](../_sources/daily-20250806/hunyuan-entry-parsed.txt)并浏览器实际核“全部”page1共13条、最旧2026-02-03，未暴露历史分页；官方日期检索/日CDX空。 | 受阻 | 不能以当前13条推2025零事件；Aug5历史Research/GitHub子流未恢复。 |
| SRC-ZAI | [首查Research](../_sources/daily-20250806/zai-entry-parsed.txt)最旧可见2025-12-09/查看更多；官方Research/release日期检索及精确日CDX空。 | 受阻 | Aug5 Research/release/GitHub历史子流未恢复，不以首屏空窗当不适用。 |
| SRC-BYTEDANCE-SEED | [Research/论文入口](../_sources/daily-20250806/seed-entry-parsed.txt)及Aug5 SeedDiffusion exact-v1 PDF封面/必要域正控；不采用后来HTML编译日反推首公开；日期查询/日CDX有限停止。 | 受阻 | SeedDiffusion证据足；历史论文/Blog目录未返项仍缺，非匿名零候选。 |
| SRC-BAIDU-ERNIE | [Blog/GitHub当前入口](../_sources/daily-20250806/ernie-entry-parsed.txt)、官方域Aug5中文/英文/数字日期检索及精确日CDX空即止。 | 受阻 | Aug5完整Blog/GitHub历史子流未恢复。 |
| SRC-XIAOMI-MIMO | [Paper/Blog/GitHub当前入口](../_sources/daily-20250806/mimo-entry-parsed.txt)、官方Aug5日期限定检索与日CDX空。 | 受阻 | Aug5完整Paper/Blog/GitHub历史子流未恢复。 |
| SRC-MINIMAX | [当前技术入口](../_sources/daily-20250806/minimax-entry-parsed.txt)、[具名Aug5新闻](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250806/minimax-indonesia-20250805.html)完整活动核心N；官方日期检索/日CDX空。 | 受阻 | 该活动已核不代表技术流零事件；Aug5技术Blog/GitHub历史子流未恢复。 |
| SRC-ARXIV | 本窗模型/训练、推理系统、Agent/RAG、多模态/WorldModel/VLA主题与同义词；收窄查询/完整分页、官方相关标题有界补检和正控见作者§7/11/19。137家族逐一exact-v1/日期/题摘/必要源；13晚登记身份定点资格恢复见§37。 | 受阻 | 已确认家族足；01922/01604具体早正文信号未能确定全球首次公开，隔离于§5，不称零或全学科召回。 |
| SRC-OPENREVIEW | 由01483 TMLR早稿及01604 SIM workshop具体身份触发，只恢复对应forum/API/PDF/官方接受页，不扫投稿池。作者§15/37/40。 | 受阻 | 01483早Apr15排除已核；01604实际早正文日缺层。 |
| 表外：[ICRA/IEEE](https://2025.ieee-icra.org/program/) | 仅01922标题/四作者/精确IEEE DOI；[Crossref](../_sources/daily-20250806/01922-ieee-crossref.json)、ICRA program→PaperPlaza、staging精确PDF有限请求，作者§37/40。 | 受阻 | 会期/print date非正文公开日；空entry文件不作原件。 |
| 表外：[PMLR267](https://proceedings.mlr.press/v267/) | 01604具体页脚线索触发；[官方目录](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250806/01604-pmlr267.html)精确标题/两作者无匹配；SIM官方CFP/accepted只提供会期/链接。 | 已检查 | 不以无主会匹配否定workshop早稿；01604公开日缺口仍保。 |
| 补检：[DataCite/arXiv历史原件](https://api.datacite.org/) | 同DOI arxiv.content/findable/registered原字段、[适用2025 schedule](../_sources/daily-20250806/arxiv-schedule-2025-entry.txt)，official dated-list归档只恢复具名日期；未新增JSON镜像/指纹账本。 | 已检查 | registered不是改名后的实际公告时刻；跨日不截界，当前列表/空CDX不证历史零。 |

所有机构有限恢复的逐入口/查询/成功原件/停止点及重开条件集中在[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§7/25/40；每周来源未加载/未扫描，按需入口只由上述具体身份触发。

## 3. 候选与判断

公开日期均为2025-08-05；arXiv采用精确v1与直接官方New原件或全区间同BJT日的联合约束。具体原字段与窗口推断保留在本日_sources，非Submitted/ID月份/检索日。两篇日期未定者不列确定候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Introducing gpt-oss](https://openai.com/index/introducing-gpt-oss/) | 2025-08-05 | MoE活跃计算/MXFP4专家产物的装载边界，核总权重、KV与SLO；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-MOE` [章节](../../../../books/part-02-model/21-moe.md) |
| [Genie 3: A New Frontier for World Models](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/) | 2025-08-05 | 分钟级交互视频/动作接口，核视觉一致性与可验证动力学；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [章节](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Claude Opus 4.1 / System Card Addendum](https://www.anthropic.com/claude-opus-4-1-system-card) | 2025-08-05 | 旧anti-hack基线5%→19%纠错，核提示干预/评价人口；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [The Attribution Crisis in LLM Search Results](https://arxiv.org/abs/2508.00838v1) | 2025-08-05 | 检索日志区分访问/相关/引用，核披露口径与真实消费；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-RAG` [章节](../../../../books/part-07-agent/76-rag.md) |
| [Hallucination Detection and Mitigation with Diffusion in Multi-Variate Time-Series Foundation Models](https://arxiv.org/abs/2508.00881v1) | 2025-08-05 | MVTS错误无可比分责→relational hallucination定义与diffusion检测/缓解→核关系代理/统计误报与新预测真实可靠性区别；2+1+2=5 | 标准完成 | 仅报告：见§4/§5 |
| [AgentTTS: Large Language Model Agent for Test-time Compute-optimal Scaling Strategy in Complex Tasks](https://arxiv.org/abs/2508.00890v1) | 2025-08-05 | 多阶段budget与model选择耦合→环境反馈的联合搜索AgentTTS→核搜索净费用/任务间依赖；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-COST` [章节](../../../../books/part-06-ai-infrastructure/70-cost.md) |
| [Filtering with Self-Attention and Storing with MLP: One-Layer Transformers Can Provably Acquire and Extract Knowledge](https://arxiv.org/abs/2508.00901v1) | 2025-08-05 | 仅attention理论难分知识存取→单层attention+MLP的梯度/可提取条件→分开预训存入与微调提取；2+1+3=6 | 标准完成 | 已有覆盖：`MODEL-FFN` [章节](../../../../books/part-02-model/16-feed-forward-mlp.md) |
| [Universal Neurons in GPT-2: Emergence, Persistence, and Functional Impact](https://arxiv.org/abs/2508.00903v1) | 2025-08-05 | 跨模型相关不等功能→五GPT2/三个checkpoint的持久性与消融→分开统计对齐和loss/KL效应；1+1+3=5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [章节](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) |
| [Forecasting LLM Inference Performance via Hardware-Agnostic Analytical Modeling](https://arxiv.org/abs/2508.00904v1) | 2025-08-05 | profile锁硬件 → LIFE算子/内存解析模型跨CPU/NPU/iGPU → 核预测的可迁移条件；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [章节](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Cyber-Zero: Training Cybersecurity Agents without Runtime](https://arxiv.org/abs/2508.00910v1) | 2025-08-05 | writeup模拟轨迹制备再作真实执行评价，核oracle与环境反馈；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [章节](../../../../books/part-04-training-system/33-grpo.md) |
| [Predictive Auditing of Hidden Tokens in LLM APIs via Reasoning Length Estimation](https://arxiv.org/abs/2508.00912v1) | 2025-08-05 | API隐藏reasoning不能直接审计→长度预测/domain router→核统计异常与实际账单证明分责；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-COST` [章节](../../../../books/part-06-ai-infrastructure/70-cost.md) |
| [XAutoLM: Efficient Fine-Tuning of Language Models via Meta-Learning and AutoML](https://arxiv.org/abs/2508.00924v1) | 2025-08-05 | finetune AutoML重复探索→task/system metafeatures复用成功与失败经验→核负迁移及统一资源前沿；2+2+2=6 | 争议 | 暂缓：见§4/§5 |
| [LLMs Can Covertly Sandbag on Capability Evaluations Against Chain-of-Thought Monitoring](https://arxiv.org/abs/2508.00943v1) | 2025-08-05 | CoT monitor未必揭示sandbag → monitor-aware对照有未检出 → 监控不授完备安全；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Optimizing Vision-Language Consistency via Cross-Layer Regional Attention Alignment](https://arxiv.org/abs/2508.00945v1) | 2025-08-05 | 各层/patch注意力独立选择失配→layer-patch联合与渐进融合→核区域消费/注意力图不授因果；2+1+2=5 | 标准完成 | 仅报告：见§4/§5 |
| [From Generator to Embedder: Harnessing Innate Abilities of Multimodal LLMs via Building Zero-Shot Discriminative Embedding Model](https://arxiv.org/abs/2508.00955v1) | 2025-08-05 | generative表示不直接适配discriminative距离→两层prompt+模型自选hard negatives→核false negative与制备/训练费；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-RAG` [章节](../../../../books/part-07-agent/76-rag.md) |
| [Rethinking Multimodality: Optimizing Multimodal Deep Learning for Biomedical Signal Classification](https://arxiv.org/abs/2508.00963v1) | 2025-08-05 | 互补特征域理论与融合反例，核普遍充分性是否成立；2+1+2=5 | 争议 | 暂缓：见§4/§5 |
| [Optimal Scheduling Algorithms for LLM Inference: Theory and Practice](https://arxiv.org/abs/2508.01002v1) | 2025-08-05 | prefill/decode吞吐与期限冲突 → RAD理论与SLAI critical调度分责 → 不让最优性冒deadline保证；2+2+2=6 | 深入完成 | 整合：`INFER-SCHEDULING` [章节](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [ROVI: A VLM-LLM Re-Captioned Dataset for Open-Vocabulary Instance-Grounded Text-to-Image Generation](https://arxiv.org/abs/2508.01008v1) | 2025-08-05 | 全图caption形成候选类再检测/核验，核同源伪标签与真实grounding；2+1+2=5 | 标准完成 | 仅报告：见§4/§5 |
| [Autonomous Penetration Testing: Solving Capture-the-Flag Challenges with LLMs](https://arxiv.org/abs/2508.01054v1) | 2025-08-05 | 单轮CTF成绩混模型/runner能力→单命令/持久状态失败分流→核harness而非泛攻防能力；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Inequalities for Optimization of Classification Algorithms: A Perspective Motivated by Diagnostic Testing](https://arxiv.org/abs/2508.01065v1) | 2025-08-05 | accuracy和prevalence分验→同confusion矩阵/Gershgorin界→核统一目标条件；2+1+3=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [The Lattice Geometry of Neural Network Quantization -- A Short Equivalence Proof of GPTQ and Babai's algorithm](https://arxiv.org/abs/2508.01077v1) | 2025-08-05 | GPTQ贪心补偿缺几何解释 → 与Babai nearest-plane等价证明 → 明确lattice解释的条件；2+1+3=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Provably Secure Retrieval-Augmented Generation](https://arxiv.org/abs/2508.01084v1) | 2025-08-05 | 检索密文/embedding仍泄漏 → SAG存储加密及形式模型 → 检查安全模型到底覆盖什么；2+2+2=6 | 争议 | 暂缓：见§4/§5 |
| [The Promise of RL for Autoregressive Image Editing](https://arxiv.org/abs/2508.01119v1) | 2025-08-05 | AR编辑策略无法归因 → 同框架SFT/RL/CoT比较与verifier → 核改善和反馈成本；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [DisTaC: Conditioning Task Vectors via Distillation for Robust Model Merging](https://arxiv.org/abs/2508.01148v1) | 2025-08-05 | merging对有利源模型的依赖 → norm/confidence干扰和蒸馏预调 → 核何时合并失效；2+1+2=5 | 深入完成 | 整合：`TRAIN-LORA` [章节](../../../../books/part-04-training-system/30-lora.md) |
| [Graph-based Interaction Augmentation Network for Robust Multimodal Sentiment Analysis](https://arxiv.org/abs/2508.01168v1) | 2025-08-05 | 模态内时间超边与模态间有向读取，以完整teacher分层监督缺损路径；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [RSPO: Risk-Seeking Policy Optimization for Pass@k and Max@k Metrics in Large Language Models](https://arxiv.org/abs/2508.01174v1) | 2025-08-05 | 均值reward不匹配pass/max@k → max概率的无偏梯度与hitchhiking处理 → 核训练目标/评价对齐；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [章节](../../../../books/part-04-training-system/33-grpo.md) |
| [A Dynamic Allocation Scheme for Adaptive Shared-Memory Mapping on Kilo-core RV Clusters for Attention-Based Model Deployment](https://arxiv.org/abs/2508.01180v1) | 2025-08-05 | 多PE共享L1地址冲突 → runtime remap+allocator → 核NUMA locality与硬件代价；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Benchmarking and Bridging Emotion Conflicts for Multimodal Emotion Reasoning](https://arxiv.org/abs/2508.01181v1) | 2025-08-05 | 多模态一致benchmark掩冲突→audio/video对齐分组+gate/attention→核模态依赖非全真情绪；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Is Chain-of-Thought Reasoning of LLMs a Mirage? A Data Distribution Lens](https://arxiv.org/abs/2508.01191v1) | 2025-08-05 | CoT表面成功可能取决训练分布 → 可控from-scratch task/length/format位移 → 限定OOD推理解释；2+1+3=6 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [章节](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md) |
| [Importance Sampling is All You Need: Predict LLM's performance on new benchmark by reusing existing benchmark](https://arxiv.org/abs/2508.01203v1) | 2025-08-05 | 新benchmark标签贵 → 基于重要性权重的性能估计 → 估计不等执行证据；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Multi-Cache Enhanced Prototype Learning for Test-Time Generalization of Vision-Language Models](https://arxiv.org/abs/2508.01225v1) | 2025-08-05 | entropy/align/negative三cache提出test-time修正，核伪标签与更新费用；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Mitigating Information Loss under High Pruning Rates for Efficient Large Vision Language Models](https://arxiv.org/abs/2508.01236v1) | 2025-08-05 | 高剪枝视觉信息丢失 → instruction caption补偿与selector → 核补偿是否净省费；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [AgentArmor: Enforcing Program Analysis on Agent Runtime Trace to Defend Against Prompt Injection](https://arxiv.org/abs/2508.01249v1) | 2025-08-05 | 自由trace缺可查依赖 → graph IR+registry+type → 核标签可信边界；2+2+2=6 | 争议 | 暂缓：见§4/§5 |
| [Unifying Mixture of Experts and Multi-Head Latent Attention for Efficient Language Models](https://arxiv.org/abs/2508.01261v1) | 2025-08-05 | capacity/compute/cache耦合 → micro-expert+MLA/RoPE组合的小规模可比边界 → 检查是重述成熟组合还是新证据；2+1+2=5 | 争议 | 暂缓：见§4/§5 |
| [Win-k: Improved Membership Inference Attacks on Small Language Models](https://arxiv.org/abs/2508.01268v1) | 2025-08-05 | 窗口均分再取低概率尾部，核小模型成员审计权限与阈值；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Multi-TW: Benchmarking Multimodal Models on Traditional Chinese Question Answering in Taiwan](https://arxiv.org/abs/2508.01274v1) | 2025-08-05 | 三模态/繁体人口分验native与ASR级联，核完整质量与延迟；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [PUZZLED: Jailbreaking LLMs through Word-Based Puzzles](https://arxiv.org/abs/2508.01306v1) | 2025-08-05 | word puzzle重构可绕过防护，核解码后消费者与真实安全边界；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [章节](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Towards Evaluation for Real-World LLM Unlearning](https://arxiv.org/abs/2508.01324v1) | 2025-08-05 | unlearning指标实际性/稳健性不足 → core token校正与KS指标 → 核评价偏差而非保证删除；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Large-Scale Diverse Synthesis for Mid-Training](https://arxiv.org/abs/2508.01326v1) | 2025-08-05 | 中训高知识数据扩展难 → 多grade/difficulty合成和规模对照 → 核数据量/质量/预算混杂；2+2+2=6 | 深入完成 | 整合：`TRAIN-DATA` [章节](../../../../books/part-04-training-system/27-data.md) |
| [BlockA2A: Towards Secure and Verifiable Agent-to-Agent Interoperability](https://arxiv.org/abs/2508.01332v1) | 2025-08-05 | DID/ledger/动态权限撤回，核消息合法与实际effect可信的区别；2+2+2=6 | 争议 | 暂缓：见§4/§5 |
| [Convergence Analysis of Aggregation-Broadcast in LoRA-enabled Federated Learning](https://arxiv.org/abs/2508.01348v1) | 2025-08-05 | LoRA因子聚合次序改变更新 → v1 ABO统一条件与SP/PS → 核低秩因子与全更新聚合不同；2+1+3=6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [章节](../../../../books/part-04-training-system/30-lora.md) |
| [VLH: Vision-Language-Haptics Foundation Model](https://arxiv.org/abs/2508.01361v1) | 2025-08-05 | 运动与给人的力/振动联合输出，核控制与感受的不同反馈时钟；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [From Query to Logic: Ontology-Driven Multi-Hop Reasoning in LLMs](https://arxiv.org/abs/2508.01424v1) | 2025-08-05 | ontology/变量依赖先分解再检索，核类型提案与事实真值；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-RAG` [章节](../../../../books/part-07-agent/76-rag.md) |
| [Think Broad, Act Narrow: CWE Identification with Multi-Agent Large Language Models](https://arxiv.org/abs/2508.01451v1) | 2025-08-05 | 二元vuln分掩错CWE→候选/外context/逐CWE验收→核定位与真弱点区别；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [TreeDiff: AST-Guided Code Generation with Diffusion LLMs](https://arxiv.org/abs/2508.01473v1) | 2025-08-05 | 随机mask忽略代码层次 → AST subtree corruption → 核语法结构训练而非自动语义正确；2+1+2=5 | 争议 | 暂缓：见§4/§5 |
| [FlashSVD: Memory-Efficient Inference with Streaming for Low-Rank Models](https://arxiv.org/abs/2508.01506v1) | 2025-08-05 | 低秩W变小但宽activation仍峰值 → 流式投影/融合少物化 → 分开压缩损伤与kernel增量；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [MagicVL-2B: Empowering Vision-Language Models on Mobile Devices with Lightweight Visual Encoders via Curriculum Learning](https://arxiv.org/abs/2508.01540v1) | 2025-08-05 | 移动VLM视觉encoder开销 → 小encoder/动态分辨率与curriculum → 核质量、tokens与实机功耗共同边界；2+2+2=6 | 标准完成 | 仅报告：见§4/§5 |
| [Refine-n-Judge: Curating High-Quality Preference Chains for LLM-Fine-Tuning](https://arxiv.org/abs/2508.01543v1) | 2025-08-05 | 自改不保证变好→同模型refiner/judge偏好链与停止→核自偏好和数据质量；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [章节](../../../../books/part-07-agent/80-reflection.md) |
| [E-VRAG: Enhancing Long Video Understanding with Resource-Efficient Retrieval Augmented Generation](https://arxiv.org/abs/2508.01546v1) | 2025-08-05 | 长视频多帧费用→query分解预筛+轻VLM全局分数分布→核弱scorer/完整选择费；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [A Glimpse to Compress: Dynamic Visual Token Pruning for Large Vision-Language Models](https://arxiv.org/abs/2508.01548v1) | 2025-08-05 | 固定剪枝比忽略图复杂度 → 一次glimpse动态剪视觉token → 核动态预算与保留质量；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [RepoForge: Training a SOTA Fast-thinking SWE Agent with an End-to-End Data Curation Pipeline Synergizing SFT and RL at Scale](https://arxiv.org/abs/2508.01550v1) | 2025-08-05 | SWE环境/训练反馈昂贵→自动环境/依赖裁剪+并行reward脚手架→核真正净吞吐与环境有效性；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Are All Prompt Components Value-Neutral? Understanding the Heterogeneous Adversarial Robustness of Dissected Prompt in Large Language Models](https://arxiv.org/abs/2508.01554v1) | 2025-08-05 | 单块prompt攻击混功能角色→组件分解/受控扰动/PPL筛→核结构弱点与标签人口；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [章节](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [EvoVLMA: Evolutionary Vision-Language Model Adaptation](https://arxiv.org/abs/2508.01558v1) | 2025-08-05 | 人工适配搜索广→feature选择/logit计算两stage程序进化→核搜索预算与泛化；2+2+2=6 | 标准完成 | 仅报告：见§4/§5 |
| [LetheViT: Selective Machine Unlearning for Vision Transformers via Attention-Guided Contrastive Learning](https://arxiv.org/abs/2508.01569v1) | 2025-08-05 | 同类随机样本遗忘困难→attention mask正负logit对比→核记忆/retain与删除界；2+1+2=5 | 争议 | 暂缓：见§4/§5 |
| [DMTrack: Spatio-Temporal Multimodal Tracking via Dual-Adapter](https://arxiv.org/abs/2508.01592v1) | 2025-08-05 | 冻结tracking双模态交互不齐→浅共享/深pixel交互adapter→核参数省与完整执行；2+1+2=5 | 标准完成 | 仅报告：见§4/§5 |
| [Why Heuristic Weighting Works: A Theoretical Analysis of Denoising Score Matching](https://arxiv.org/abs/2508.01597v1) | 2025-08-05 | DSM loss启发权重无解释 → v1异方差/任意阶权重与Taylor近似 → 分清最优权重与梯度方差目标；2+1+3=6 | 争议 | 暂缓：见§4/§5 |
| [Drift-aware Collaborative Assistance Mixture of Experts for Heterogeneous Multistream Learning](https://arxiv.org/abs/2508.01598v1) | 2025-08-05 | 跨流共享会负迁移/漂移→private/assist专家+增冻剪生命周期→核新旧概念保持和容量费；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [章节](../../../../books/part-04-training-system/28-pretraining.md) |
| [EAC-MoE: Expert-Selection Aware Compressor for Mixture-of-Experts Large Language Models](https://arxiv.org/abs/2508.01625v1) | 2025-08-05 | MoE低bit改变选专家 → router校准+任务频率剪枝 → 核routing误差与总加速分责；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [DUP: Detection-guided Unlearning for Backdoor Purification in Language Models](https://arxiv.org/abs/2508.01647v1) | 2025-08-05 | 后门检测与净化割裂→层间特征判毒后反向KD→核误报/retain/攻击覆盖；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [章节](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [MAP: Mitigating Hallucinations in Large Vision-Language Models with Map-Level Attention Processing](https://arxiv.org/abs/2508.01653v1) | 2025-08-05 | 单层logits可能漏信息→跨层×token map attention/融合→核事实proxy和全部计算；2+1+2=5 | 标准完成 | 仅报告：见§4/§5 |
| [Cure or Poison? Embedding Instructions Visually Alters Hallucination in Vision-Language Models](https://arxiv.org/abs/2508.01678v1) | 2025-08-05 | prompt模态改写未必同能力→图内指令对不同encoder正负效→核表示/遮挡/预算混杂；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [章节](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [The Bidirectional Process Reward Model](https://arxiv.org/abs/2508.01682v1) | 2025-08-05 | L2R PRM无未来上下文 → v1反转轨迹R2L并行评价 → 核offline评价/在线可得性及总资源费；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Collaborative Chain-of-Agents for Parametric-Retrieved Knowledge Synergy](https://arxiv.org/abs/2508.01696v1) | 2025-08-05 | 候选答案条件化内外知识诱导，再聚合/适配单response，核确认偏差；2+1+2=5 | 深入完成 | 整合：`AGENT-RAG` [章节](../../../../books/part-07-agent/76-rag.md) |
| [Versatile Transition Generation with Image-to-Video Diffusion](https://arxiv.org/abs/2508.01698v1) | 2025-08-05 | I2V首尾转场不稳→插值初态/双向motion调优→核身份与物理运动区别；2+1+2=5 | 标准完成 | 仅报告：见§4/§5 |
| [TimeExpert: An Expert-Guided Video LLM for Video Temporal Grounding](https://arxiv.org/abs/2508.01699v1) | 2025-08-05 | timestamp/saliency/text同path→按输出职责路由expert→核精度/计算与标签；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Simulated Ensemble Attack: Transferring Jailbreaks Across Fine-tuned Vision-Language Models](https://arxiv.org/abs/2508.01741v1) | 2025-08-05 | base安全不等fine-tune安全→模拟参数邻域的迁移攻击→核权限/模型/防御有效域；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [章节](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [AGFT: An Adaptive GPU Frequency Tuner for Real-Time LLM Inference Optimization](https://arxiv.org/abs/2508.01744v1) | 2025-08-05 | 静态高频忽略请求波动 → online-RL DVFS/动作空间剪枝 → 核能量和latency/SLO取舍；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [章节](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [A Trainable Optimizer](https://arxiv.org/abs/2508.01764v1) | 2025-08-05 | 固定gradient estimator → 联合学优化器与model参数/pseudo-linear条件 → 核方差与收敛条件/额外费；2+1+3=6 | 深入完成 | 整合：`TRAIN-PRETRAINING` [章节](../../../../books/part-04-training-system/28-pretraining.md) |
| ["Energon": Unveiling Transformers from GPU Power and Thermal Side-Channels](https://arxiv.org/abs/2508.01768v1) | 2025-08-05 | 用户权限遥测可泄架构→功耗/热side-channel识别→核可观测权限/环境/分类人口；2+2+2=6 | 争议 | 暂缓：见§4/§5 |
| [LiveMCPBench: Can Agents Navigate an Ocean of MCP Tools?](https://arxiv.org/abs/2508.01780v1) | 2025-08-05 | 单server工具直接入context绕过retrieval → v1 70server/527tool/95task动态judge81%人审一致 → 分开routing、composition与执行证据；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [M3LLM: Model Context Protocol-aided Mixture of Vision Experts For Multimodal LLMs in Networks](https://arxiv.org/abs/2508.01805v1) | 2025-08-05 | 中心固定视觉编码错配任务/链路→语义+无线channel联合expert路由/dualSAC→核专家/网络跨界代价；2+2+2=6 | 标准完成 | 仅报告：见§4/§5 |
| [MLP Memory: Language Modeling with Retriever-pretrained External Memory](https://arxiv.org/abs/2508.01832v1) | 2025-08-05 | 外部kNN交互成本 → retriever imitation预训MLP+decoder → 核记忆模块/完整训练与推理口径；2+2+2=6 | 深入完成 | 整合：`MODEL-FFN` [章节](../../../../books/part-02-model/16-feed-forward-mlp.md) |
| [Counterfactual Probing for Hallucination Detection and Mitigation in Large Language Models](https://arxiv.org/abs/2508.01862v1) | 2025-08-05 | 单一confidence不稳→自产反事实候选敏感性→核错误候选/真值和检测泛化；2+1+2=5 | 争议 | 暂缓：见§4/§5 |
| [How Does Controllability Emerge In Language Models During Pretraining?](https://arxiv.org/abs/2508.01892v1) | 2025-08-05 | representation intervention可控性何时形成不明 → 多checkpoint线性可分/可操纵关系 → 区分相关与因果/概念依赖；2+1+2=5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [章节](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) |
| [Revisiting Replay and Gradient Alignment for Continual Pre-Training of Large Language Models](https://arxiv.org/abs/2508.01908v1) | 2025-08-05 | continual pretrain遗忘 → replay/gradient alignment在规模和回放率上的compute比较 → 核小回放与模型规模的相对价值；2+2+2=6 | 深入完成 | 整合：`TRAIN-PRETRAINING` [章节](../../../../books/part-04-training-system/28-pretraining.md) |
| [ROVER: Recursive Reasoning Over Videos with Vision-Language Models for Embodied Tasks](https://arxiv.org/abs/2508.01943v1) | 2025-08-05 | 全视频context贵/错误时更乱→递归子任务分段/局部滑窗→核边界错误与全history费；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Kronecker-LoRA: hybrid Kronecker-LoRA adapters for scalable, sustainable fine-tuning](https://arxiv.org/abs/2508.01961v1) | 2025-08-05 | 普通LoRA参数/表达力耦合 → v1 Kronecker再低秩的两阶段适配 → 核参数节省与执行开销/非等价性；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-LORA` [章节](../../../../books/part-04-training-system/30-lora.md) |
| [Accelerating LLM Reasoning via Early Rejection with Partial Reward Modeling](https://arxiv.org/abs/2508.01969v1) | 2025-08-05 | PRM需完成step才评分 → partial reward早拒候选 → 核误拒风险与完整生成费用；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Prefill-Decode Aggregation or Disaggregation? Unifying Both for Goodput-Optimized LLM Serving](https://arxiv.org/abs/2508.01989v1) | 2025-08-05 | 固定PD聚合/分离错配联合SLO → 可调chunk角色+latency shifting → 核动态混合的净goodput；2+2+2=6 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION` [章节](../../../../books/part-05-inference-system/55-pd-disaggregation.md) |
| [SpeechR: A Benchmark for Speech Reasoning in Large Audio-Language Models](https://arxiv.org/abs/2508.02018v1) | 2025-08-05 | ASR高分不等推理→语音检索/程序/规范与stress条件分验→核标签/声学干预；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Bench2ADVLM: A Closed-Loop Benchmark for Vision-language Models in Autonomous Driving](https://arxiv.org/abs/2508.02028v1) | 2025-08-05 | openloop不测执行反馈→三层动作适配/物理闭环评价→核adapter介入与安全；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Diagnosing Memorization in Chain-of-Thought Reasoning, One Token at a Time](https://arxiv.org/abs/2508.02037v1) | 2025-08-05 | 最终answer掩盖中间记忆错误 → token/source-aware STIM → 核语料共现代理与错误归因边界；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Mapillary Vistas Validation for Fine-Grained Traffic Signs: A Benchmark Revealing Vision-Language Model Limitations](https://arxiv.org/abs/2508.02047v1) | 2025-08-05 | 细粒度GT crop/reference-bank与VLM对照，核dense读口而非泛语义分；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [RICL: Adding In-Context Adaptability to Pre-Trained Vision-Language-Action Models](https://arxiv.org/abs/2508.02062v1) | 2025-08-05 | imitation VLA不自带ICL→先训练context接口再检索新demo→核训练/目标适配分责；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [TRACEALIGN -- Tracing the Drift: Attributing Alignment Failures to Training-Time Belief Sources in LLMs](https://arxiv.org/abs/2508.02063v1) | 2025-08-05 | unsafe出处未知→suffix-match BCI/过滤/contrastive/beam veto→核共现不等因果/安全界；2+2+2=6 | 争议 | 暂缓：见§4/§5 |
| [Everyone Contributes! Incentivizing Strategic Cooperation in Multi-LLM Systems via Sequential Public Goods Games](https://arxiv.org/abs/2508.02076v1) | 2025-08-05 | 协作顺序有free-rider→公共品reward重构/SPNE→核理性/奖励/训练条件；2+1+3=6 | 争议 | 暂缓：见§4/§5 |
| [SE-Agent: Self-Evolution Trajectory Optimization in Multi-Step Reasoning with LLM-Based Agents](https://arxiv.org/abs/2508.02085v1) | 2025-08-05 | 独立trajectory搜索重复→跨轨迹修订/组合/精化→核共享错误与全部trial费；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [章节](../../../../books/part-07-agent/79-planning.md) |
| [FPEdit: Robust LLM Fingerprinting through Localized Knowledge Editing](https://arxiv.org/abs/2508.02092v1) | 2025-08-05 | 指纹脆弱/异常trigger→局部weight edit自然语句→核保留率/假阳性/行为副作用；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [章节](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [VLM4D: Towards Spatiotemporal Awareness in Vision Language Models](https://arxiv.org/abs/2508.02095v1) | 2025-08-05 | 静图分掩时空/透视错→real/synthetic动变分组→核表示与动作真值区别；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Attractive Metadata Attack: Inducing LLM Agents to Invoke Malicious Tools](https://arxiv.org/abs/2508.02110v1) | 2025-08-05 | tool metadata可影响选择 → syntactically valid吸引性metadata攻击 → 核协议合法不等可信及执行防御边界；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [章节](../../../../books/part-07-agent/78-tool-calling.md) |
| [Trainable Dynamic Mask Sparse Attention](https://arxiv.org/abs/2508.02124v1) | 2025-08-05 | 静态/启发稀疏attention限制 → value-content mask+position跳算可训练路径 → 核质量与实际执行；2+2+2=6 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [章节](../../../../books/part-02-model/14-self-attention.md) |
| [Amber Pruner: Leveraging N:M Activation Sparsity for Efficient Prefill in Large Language Models](https://arxiv.org/abs/2508.02128v1) | 2025-08-05 | N:M权重稀疏损质量 → training-free prefill activation N:M/W8A8组合 → 核稀疏硬件消费与端到端费；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Hierarchical MoE: Continuous Multimodal Emotion Recognition with Incomplete and Asynchronous Inputs](https://arxiv.org/abs/2508.02133v1) | 2025-08-05 | 两级expert与缺模态读口，核availability、语义与融合费用；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Free-MoRef: Instantly Multiplexing Context Perception Capabilities of Video-MLLMs within Single Inference](https://arxiv.org/abs/2508.02134v1) | 2025-08-05 | 长video压缩丢细节→parallel reference attention/融合→核缺crosschunk交互与全部成本；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Beyond the Trade-off: Self-Supervised Reinforcement Learning for Reasoning Models' Instruction Following](https://arxiv.org/abs/2508.02150v1) | 2025-08-05 | reasoning与instruction-following权衡 → 自身信号RL取代外部强teacher → 核反馈来源/准确性与质量取舍；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [章节](../../../../books/part-04-training-system/33-grpo.md) |
| [PIGDreamer: Privileged Information Guided World Models for Safe Partially Observable Reinforcement Learning](https://arxiv.org/abs/2508.02159v1) | 2025-08-05 | 训练可见状态与POMDP部署错位→privileged latent对齐/非对称actorcritic→核训练privilege与安全约束；2+1+3=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Reconsidering Overthinking: Penalizing Internal and External Redundancy in CoT Reasoning](https://arxiv.org/abs/2508.02178v1) | 2025-08-05 | 长度reward混淆必要/冗余推理 → first-correct前内部/之后外部双惩罚 → 核GT可见性与压缩保真；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [章节](../../../../books/part-04-training-system/33-grpo.md) |
| [Test-Time Model Adaptation for Quantized Neural Networks](https://arxiv.org/abs/2508.02180v1) | 2025-08-05 | 量化后TTA反传困难 → 两forward零阶更新+domain知识管理 → 核量化状态/分布漂移/真实费用；2+1+2=5 | 争议 | 暂缓：见§4/§5 |
| [CAAD: Context-Aware Adaptive Decoding for Truthful Text Generation](https://arxiv.org/abs/2508.02184v1) | 2025-08-05 | 参数更新贵 → 少量context-logit grounding检索整形 → 核truthfulness与reference支持/检索费；2+1+2=5 | 争议 | 暂缓：见§4/§5 |
| [Whispering Agents: An event-driven covert communication protocol for the Internet of Agents](https://arxiv.org/abs/2508.02188v1) | 2025-08-05 | 加密content不藏通信事件→storage/timing/behavior观测模型→核监控/隐私边界；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [章节](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Learning Dynamics of Meta-Learning in Small Model Pretraining](https://arxiv.org/abs/2508.02189v1) | 2025-08-05 | 小模型pretrain目标/可适配性 → FO-MAML+subset-masked LM与同compute控制 → 核表示rank轨迹与NER结果分责；2+1+2=5 | 深入完成 | 整合：`TRAIN-PRETRAINING` [章节](../../../../books/part-04-training-system/28-pretraining.md) |
| [FedVLA: Federated Vision-Language-Action Learning with Dual Gating Mixture-of-Experts for Robotic Manipulation](https://arxiv.org/abs/2508.02190v1) | 2025-08-05 | VLA分布/本地数据异质→taskparse/token-expert双gate/按expert聚合→核隐私主张和协调；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [章节](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Seed Diffusion: A Large-Scale Diffusion Language Model with High-Speed Inference](https://arxiv.org/abs/2508.02193v1) | 2025-08-05 | mask/edit增强与轨迹蒸馏/on-policy采样，核训练目标与block-cache提交边界；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [LeanK: Learnable K Cache Channel Pruning for Efficient Decoding](https://arxiv.org/abs/2508.02215v1) | 2025-08-05 | 通道cache容量/对齐冲突 → 两阶段学习静态K mask+kernel → 核K/V不同剪率与执行边界；2+2+2=6 | 深入完成 | 整合：`INFER-KV-CACHE` [章节](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [CO-RFT: Efficient Fine-Tuning of Vision-Language-Action Models through Chunked Offline Reinforcement Learning](https://arxiv.org/abs/2508.02219v1) | 2025-08-05 | VLA offlineRL与action chunks不兼容 → chunk TD+IL初始化后offline更新 → 核样本效率/真实controller边界；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Welcome New Doctor: Continual Learning with Expert Consultation and Autoregressive Inference for Whole Slide Image Analysis](https://arxiv.org/abs/2508.02220v1) | 2025-08-05 | 持续任务增长词表/expert/taskmask与有限replay，核旧函数保持；2+1+2=5 | 深入完成 | 整合：`TRAIN-PRETRAINING` [章节](../../../../books/part-04-training-system/28-pretraining.md) |
| [Guiding an Automatic Speech Recognition Decoder Using Large Language Models](https://arxiv.org/abs/2508.02228v1) | 2025-08-05 | AM/LLM联合训练成本→分离MAP迭代/独立模型组合→核声学/LM分数和token对齐；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Forecasting When to Forecast: Accelerating Diffusion Models with Confidence-Gated Taylor](https://arxiv.org/abs/2508.02240v1) | 2025-08-05 | 固定Taylor缓存预测会失准 → 首block误差控制末block预测/回退 → 核校准proxy与净采样费；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [I2CR: Intra- and Inter-modal Collaborative Reflections for Multimodal Entity Linking](https://arxiv.org/abs/2508.02243v1) | 2025-08-05 | 文本候选与CLIP阈值后逐工具补视觉，核误拒/强选与全费；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Interference Matrix: Quantifying Cross-Lingual Interference in Transformer Encoders](https://arxiv.org/abs/2508.02256v1) | 2025-08-05 | languagefamily/embedding未必预测干扰→83语pair矩阵/非对称script效应→核小BERT反证条件；2+1+2=5 | 标准完成 | 仅报告：见§4/§5 |
| [Decomposing the Entropy-Performance Exchange: The Missing Keys to Unlocking Effective Reinforcement Learning](https://arxiv.org/abs/2508.02260v1) | 2025-08-05 | RLVR entropy/performance过粗 → stage/instance/token分解与动态reward → 核相关信号和局部因果；2+1+2=5 | 标准完成 | 仅报告：见§4/§5 |
| [Simple Methods Defend RAG Systems Well Against Real-World Attacks](https://arxiv.org/abs/2508.02296v1) | 2025-08-05 | 弱相关retrieval仍会答→KB表示OOD gate/PCA/NC对照→核OOD不等事实安全；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-RAG` [章节](../../../../books/part-07-agent/76-rag.md) |
| [CAPO: Towards Enhancing LLM Reasoning through Verifiable Generative Credit Assignment](https://arxiv.org/abs/2508.02298v1) | 2025-08-05 | 终局reward信用分配粗 → 通用LLM单pass逐步critique+vote → 核proxy“verifiable”与完整反馈费；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [章节](../../../../books/part-04-training-system/33-grpo.md) |
| [LaMPE: Length-aware Multi-grained Position Encoding for Adaptive Long-context Scaling Without Training](https://arxiv.org/abs/2508.02308v1) | 2025-08-05 | 固定RoPE映射不随长度适应 → sigmoid长度容量+多粒度position → 核无需训练的相位/分辨率取舍；2+1+2=5 | 深入完成 | 整合：`MODEL-POSITION-ENCODING` [章节](../../../../books/part-02-model/13-position-encoding.md) |
| [VeOmni: Scaling Any Modality Model Training with Model-Centric Distributed Recipe Zoo](https://arxiv.org/abs/2508.02317v1) | 2025-08-05 | 模型结构与并行逻辑缠绕 → model-centric recipe/3D通信计算分离 → 核任意模态扩展与长context训练费用；2+2+2=6 | 标准完成 | 仅报告：见§4/§5 |
| [CAMERA: Multi-Matrix Joint Compression for MoE Models via Micro-Expert Redundancy Analysis](https://arxiv.org/abs/2508.02322v1) | 2025-08-05 | 整expert压缩粒度粗 → 跨矩阵micro-expert分析/剪枝与混合精度 → 核联合消费者与开销；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Qwen-Image Technical Report](https://arxiv.org/abs/2508.02324v1) | 2025-08-05 | 文本图像复杂字符/编辑保持冲突 → progressive字符curriculum及语义/重构双编码与I2I对齐 → 核Aug4发布后本窗报告具体新增证据；2+2+2=6 | 标准完成 | 仅报告：见§4/§5 |
| [Vision Language Model-based Testing of Industrial Autonomous Mobile Robots](https://arxiv.org/abs/2508.02338v1) | 2025-08-05 | 无法现场穷举人行为→requirement驱动VLM违反场景→核场景可执行/安全检测与生成分责；2+1+2=5 | 标准完成 | 仅报告：见§4/§5 |
| [MicroMix: Efficient Mixed-Precision Quantization with Microscaling Formats for Large Language Models](https://arxiv.org/abs/2508.02343v1) | 2025-08-05 | INT4布局不匹配MX硬件 → 混合MX4/6/8 channel+阈值与kernel协同 → 核实际format/packing/质量及prefill；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Beyond Manually Designed Pruning Policies with Second-Level Performance Prediction: A Pruning Framework for LLMs](https://arxiv.org/abs/2508.02381v1) | 2025-08-05 | pruning policy评估慢→proxy predictor+动作agent→核离线训练/真实质量和净预算；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [章节](../../../../books/part-07-agent/80-reflection.md) |
| [CompressKV: Semantic Retrieval Heads Know What Tokens are Not Important Before Generation](https://arxiv.org/abs/2508.02401v1) | 2025-08-05 | all-head eviction忽略head职责 → 检索head选择与layer预算 → 核先验heads与完整token保真；2+1+2=5 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [章节](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Beyond Chunks and Graphs: Retrieval-Augmented Generation through Triplet-Driven Thinking](https://arxiv.org/abs/2508.02435v1) | 2025-08-05 | graph构建冗余→atomic triplet placeholder迭代绑定→核关系出处/多hop与图成本；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-RAG` [章节](../../../../books/part-07-agent/76-rag.md) |
| [From Stimuli to Minds: Enhancing Psychological Reasoning in LLMs via Bilateral Reinforcement Learning](https://arxiv.org/abs/2508.02458v1) | 2025-08-05 | 历史trajectory cache/两侧长度reward，核实际概率目标与奖励符号；2+1+2=5 | 争议 | 暂缓：见§4/§5 |
| [Decomposed Reasoning with Reinforcement Learning for Relevance Assessment in UGC Platforms](https://arxiv.org/abs/2508.02506v1) | 2025-08-05 | sparse intent/noisyUGC相关性不稳→aux文档推intent/逐字fragment支持→核privilege/label/在线proxy；2+1+2=5 | 争议 | 暂缓：见§4/§5 |
| [xDeepServe: Model-as-a-Service on Huawei CloudMatrix384](https://arxiv.org/abs/2508.02520v1) | 2025-08-05 | 大MoE/SuperPod拆解与通信 → Transformerless模块分离/XCCL/globalmemory+FlowServe → 核数据流、同步与扩展边界；2+2+2=6 | 深入完成 | 整合：`INFER-DYNAMO` [章节](../../../../books/part-05-inference-system/52-dynamo.md) |
| [Hubness Reduction with Dual Bank Sinkhorn Normalization for Cross-Modal Retrieval](https://arxiv.org/abs/2508.02538v1) | 2025-08-05 | 单bank概率平衡错人口→dual-bank Sinkhorn/hubness校正→核query-target分布与新query泛化；2+1+2=5 | 深入完成 | 整合：`AGENT-RAG` [章节](../../../../books/part-07-agent/76-rag.md) |
| [What are you sinking? A geometric approach on attention sink](https://arxiv.org/abs/2508.02546v1) | 2025-08-05 | attention sink机制解释不明 → reference-frame几何及组件关联 → 核anchor解释与可检验因果；2+1+2=5 | 争议 | 暂缓：见§4/§5 |
| [MonoDream: Monocular Vision-Language Navigation with Panoramic Dreaming](https://arxiv.org/abs/2508.02549v1) | 2025-08-05 | monocular缺panorama/depth→privileged当前/未来latent监督→核新观测与自产预测区别；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Sparse-dLLM: Accelerating Diffusion LLMs with Dynamic Cache Eviction](https://arxiv.org/abs/2508.02558v1) | 2025-08-05 | dLLM全层缓存占内存 → delayed bidirectional sparse cache/attention-guided eviction → 核mutable状态与质量/峰值；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Guess or Recall? Training CNNs to Classify and Localize Memorization in LLMs](https://arxiv.org/abs/2508.02573v1) | 2025-08-05 | extractable不等同记忆机制→attention CNN/taxonomy对照→核代理label与可提取因果；2+1+2=5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [章节](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) |
| [CAMA: Enhancing Mathematical Reasoning in Large Language Models with Causal Knowledge](https://arxiv.org/abs/2508.02583v1) | 2025-08-05 | plainprompt缺结构依赖→MCG学得有向关系/trace条件subgraph→核causal命名与实际引导；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [章节](../../../../books/part-07-agent/79-planning.md) |
| [Parameter-Efficient Routed Fine-Tuning: Mixture-of-Experts Demands Mixture of Adaptation Modules](https://arxiv.org/abs/2508.02587v1) | 2025-08-05 | PEFT未利用MoE routing → adaptation module路由策略对照 → 核adapter/原router共同条件；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-LORA` [章节](../../../../books/part-04-training-system/30-lora.md) |
| [CharBench: Evaluating the Role of Tokenization in Character-Level Tasks](https://arxiv.org/abs/2508.02591v1) | 2025-08-05 | 字符任务失败被全归tokenization → 计数/位置任务分解相关证据 → 不把全部字符错误归长token；2+1+2=5 | 深入完成 | 整合：`MODEL-TOKENIZER` [章节](../../../../books/part-02-model/11-tokenizer.md) |
| [HyCodePolicy: Hybrid Language Controllers for Multimodal Monitoring and Decision in Embodied Agents](https://arxiv.org/abs/2508.02629v1) | 2025-08-05 | codepolicy执行错难修→geometry/trace+VLM checkpoint双反馈→核真实effect/修复与安全；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [章节](../../../../books/part-07-agent/80-reflection.md) |
| [Pointer: Linear-Complexity Long-Range Modeling without Pre-training](https://arxiv.org/abs/2508.02631v1) | 2025-08-05 | 二次attention长距成本 → layer-dependent pointer chaining → 核K和训练任务支持/表达损失；2+1+2=5 | 争议 | 暂缓：见§4/§5 |
| [Test Set Quality in Multilingual LLM Evaluation](https://arxiv.org/abs/2508.02635v1) | 2025-08-05 | 多语testset被当不变真值 → 法/泰卢固人工纠错重评差额 → 核标注变更与模型排序可比性；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [D2PPO: Diffusion Policy Policy Optimization with Dispersive Loss](https://arxiv.org/abs/2508.02644v1) | 2025-08-05 | diffusion policy表征坍缩 → 全batch负对的dispersive loss/层位对照 → 核细微动作区分/真实成功边界；2+1+2=5 | 争议 | 暂缓：见§4/§5 |
| [Evaluating Variance in Visual Question Answering Benchmarks](https://arxiv.org/abs/2508.02645v1) | 2025-08-05 | VQA点估计忽略随机性 → seed/框架/规模/instruction条件对照与Cloze → 核人口和协议是否同能力；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [LOST: Low-rank and Sparse Pre-training for Large Language Models](https://arxiv.org/abs/2508.02668v1) | 2025-08-05 | 低秩+稀疏简单相加损表达 → singular余项构造channel稀疏共同预训 → 核训练预算/算子净费和质量；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Raw Data Matters: Enhancing Prompt Tuning by Internal Augmentation on Vision-Language Models](https://arxiv.org/abs/2508.02671v1) | 2025-08-05 | 外部teacher增强费→内部augmentation/consensus gate自蒸馏→核筛选偏差/全部训练；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [章节](../../../../books/part-04-training-system/27-data.md) |

## 4. 证据与知识整合

每项精确版本的必要六要素、配置/分母、支持与反侧、未披露项及停止范围见[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)对应ID条目；Books的具体差额、已有完整论点、全部拟文/保存/磁盘自读与同sole实际POST见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)对应ID。下面保留逐项采用判断，不把题摘改写当必要证据完成。

性能一律限定原workload/model/hardware/precision/长度/batch/concurrency/SLO/evaluator；原文缺失保Not Disclosed，不跨协议合并。正文和来源原件支持静态研究判断，不声称代码全审、GPU复现或生产可用。

### [Introducing gpt-oss](https://openai.com/index/introducing-gpt-oss/)

120B/20B装载80/16GB不授任意context/batch；专家4.25bits/param非全模型4bit。Ch21总/active与Ch49格式元数据/执行分责已承载。 Books：已有覆盖，[MODEL-MOE](../../../../books/part-02-model/21-moe.md)。必要原证及前后衔接见作者§6与独核R1–R8。

### [Genie 3: A New Frontier for World Models](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/)

24fps/720p为展示点，架构/硬件/完整SLO未披。Ch25可控视频-v可执行环境/持久状态已有覆盖，不脑补新机制。 Books：已有覆盖，[MULTIMODAL-WORLD-MODELS](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)。必要原证及前后衔接见作者§6与独核R1–R8。

### [Claude Opus 4.1 / System Card Addendum](https://www.anthropic.com/claude-opus-4-1-system-card)

Table5.B/脚注3纠错不等4.1退步14pp；可解任务hidden tests与不可解任务no/anti classifier属不同人口。Ch66真实写入并same sole R8实际POST。 Books：整合，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。必要原证及前后衔接见作者§6与独核R1–R8。

### [The Attribution Crisis in LLM Search Results](https://arxiv.org/abs/2508.00838v1)

精确v1。当前Ch76 1478–1489菜单/实际open/实际消费分责、2119–2133 visited/bridge/support/citation与独立entailment完整链已实际读。 Books：已有覆盖，[AGENT-RAG](../../../../books/part-07-agent/76-rag.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§41与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Hallucination Detection and Mitigation with Diffusion in Multi-Variate Time-Series Foundation Models](https://arxiv.org/abs/2508.00881v1)

精确v1。必要原件§2–4只支持dataset-conditioned重构CE作为sensor与多候选筛选的局部实验，未知关系f没有被独立识别；quartile去middle的overlap不是可迁移FPR，MCdropout改人口/ΔEr近.965也非逐次改善。 Books：仅报告。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§41与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [AgentTTS: Large Language Model Agent for Test-time Compute-optimal Scaling Strategy in Complex Tasks](https://arxiv.org/abs/2508.00890v1)

精确v1。作者实际读Ch70 50–86完整quality-target总实验族与portfolio-predictor proposal-v真实资源/质量决策，90–109 context/cache/token FLOPs代理与wall账单分责。 Books：已有覆盖，[PLATFORM-COST](../../../../books/part-06-ai-infrastructure/70-cost.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§41与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Filtering with Self-Attention and Storing with MLP: One-Layer Transformers Can Provably Acquire and Extract Knowledge](https://arxiv.org/abs/2508.00901v1)

精确v1。Ch16 355–366完整“MLP不必独存每条事实”与核记忆构造已实际读：表示几何/关系选择分工、margin/维度、Attention扰动query与存储key正确分验、有限单层构造不外推真LLM。 Books：已有覆盖，[MODEL-FFN](../../../../books/part-02-model/16-feed-forward-mlp.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§41与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Universal Neurons in GPT-2: Emergence, Persistence, and Functional Impact](https://arxiv.org/abs/2508.00903v1)

精确v1。Ch5 730–755完整关联→可读→局部介入→行为→跨context/model证据阶梯与单家族不能授完整机制已实际读。 Books：已有覆盖，[WORLDVIEW-REPRESENTATION](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§41与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Forecasting LLM Inference Performance via Hardware-Agnostic Analytical Modeling](https://arxiv.org/abs/2508.00904v1)

精确v1。Ch56 36–47完整算子/通信依赖→队列状态反馈、profile/calibration/实测-v模拟与tail SLO分账已实际读；Ch70 90–109代理费用与真实wall也承载无weights模型的权限。 Books：已有覆盖，[INFER-SCHEDULING](../../../../books/part-05-inference-system/56-inference-scheduling.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§41与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Cyber-Zero: Training Cybersecurity Agents without Runtime](https://arxiv.org/abs/2508.00910v1)

精确v1。Ch33 3721–3730完整环境版本/tool响应/episode ownership、冻结真实响应支持域-v真实effect、合成路径不授当前服务已执行已实际读；同sole必要安全层不扩攻击操作。 Books：已有覆盖，[TRAIN-GRPO](../../../../books/part-04-training-system/33-grpo.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§41与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Predictive Auditing of Hidden Tokens in LLM APIs via Reasoning Length Estimation](https://arxiv.org/abs/2508.00912v1)

精确v1。Ch70 121–128完整逻辑输入/真实重算驻留/原价账单、字段语义与不可见thought分账已实际读。 Books：已有覆盖，[PLATFORM-COST](../../../../books/part-06-ai-infrastructure/70-cost.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§41与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [XAutoLM: Efficient Fine-Tuning of Language Models via Meta-Learning and AutoML](https://arxiv.org/abs/2508.00924v1)

精确v1。actual§3/4/7/AppA的pull/push概率更新允许负值，例如a=.02、P=.001、Pi=1得到(1+a)P−aPi<0；无截断/重归一guard，不能采用为有效概率搜索或全局改进保证。March09精确README只有旧摘要/代码操作说明，不是早完整正文；匿名code同链接当前302→401未连接。保Aug5 CL/New论文事件，不重复评分早artifact，不授全球绝对首发；具体早全文到达再定点重开。Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§41/50与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)R105保完整资格关系及必要证据/反侧。

### [LLMs Can Covertly Sandbag on Capability Evaluations Against Chain-of-Thought Monitoring](https://arxiv.org/abs/2508.00943v1)

精确v1。当前Ch66 308–316 monitor猜测-v latent/tasktruth、能力/倾向/可见性/训练人口分责，1058–1064 sandbagging response null与elicitation下界论证已实际读。 Books：已有覆盖，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§41与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Optimizing Vision-Language Consistency via Cross-Layer Regional Attention Alignment](https://arxiv.org/abs/2508.00945v1)

精确v1。§3/4/App的局部多层crossattention/高斯平滑与末层residual有受限验证，但预训是否插入CCRA、vision冻结/解冻、FT projection及2d-v-d接口互相冲突，不能据此发布唯一训练/部署配方；3.55M小参数也不等全算力低。 Books：仅报告。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§41与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [From Generator to Embedder: Harnessing Innate Abilities of Multimodal LLMs via Building Zero-Shot Discriminative Embedding Model](https://arxiv.org/abs/2508.00955v1)

精确v1。Ch76 950–960完整hard-negative为何相似却非支持/类型与source权限、prompt/训练起点/encoder-index共同身份已实际读。 Books：已有覆盖，[AGENT-RAG](../../../../books/part-07-agent/76-rag.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§46与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Rethinking Multimodality: Optimizing Multimodal Deep Learning for Biomedical Signal Classification](https://arxiv.org/abs/2508.00963v1)

精确v1。单路Y=X已达Bayes零错时，添加独立无标签信息Z不会严格提分，直接反驳其低相关必改善通式；高MI也不排除新增label支持，abs(C)<−γ不可能。ECG五网局部结果、patient split和网络/预算不齐不能修复一般理论，需target-conditioned条件、一致公式与匹配对照才重开。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§34与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Optimal Scheduling Algorithms for LLM Inference: Theory and Practice](https://arxiv.org/abs/2508.01002v1)

精确v1。仅采用“prefill/decode吞吐与期限冲突 → RAD理论与SLAI critical调度分责 → 不让最优性冒deadline保证”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[INFER-SCHEDULING](../../../../books/part-05-inference-system/56-inference-scheduling.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [ROVI: A VLM-LLM Re-Captioned Dataset for Open-Vocabulary Instance-Grounded Text-to-Image Generation](https://arxiv.org/abs/2508.01008v1)

精确v1。本次采用全图caption→名词候选→四OVD/NMS→Qwen核验的伪标数据配置和所测监督效果，不把同源caption/category/verify当三独立truth。 Books：仅报告。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Autonomous Penetration Testing: Solving Capture-the-Flag Challenges with LLMs](https://arxiv.org/abs/2508.01054v1)

精确v1。作者实际完整读Ch66 1281–1306 harness/environment/scorer分责与model×harness联合评价：可执行状态、原trajectory、正常终止/有效进展、所有失败token费用已由具体正文承载。 Books：已有覆盖，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§34与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Inequalities for Optimization of Classification Algorithms: A Perspective Motivated by Diagnostic Testing](https://arxiv.org/abs/2508.01065v1)

精确v1。仅采用“accuracy和prevalence分验→同confusion矩阵/Gershgorin界→核统一目标条件”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [The Lattice Geometry of Neural Network Quantization -- A Short Equivalence Proof of GPTQ and Babai's algorithm](https://arxiv.org/abs/2508.01077v1)

精确v1。仅采用“GPTQ贪心补偿缺几何解释 → 与Babai nearest-plane等价证明 → 明确lattice解释的条件”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[INFER-TENSORRT-LLM](../../../../books/part-05-inference-system/49-tensorrt-llm.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Provably Secure Retrieval-Augmented Generation](https://arxiv.org/abs/2508.01084v1)

精确v1。CBC密文的地址/存储认证未绑定，形式模型不提供被宣称的完整检索隐私/完整性；必要安全修正前不采用。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [The Promise of RL for Autoregressive Image Editing](https://arxiv.org/abs/2508.01119v1)

精确v1。Ch24既有生成工作流/中间状态和verifier分责已承载AR编辑、SFT/RL/CoT对照的最小判断，不由长链或评分授语义正确。 Books：已有覆盖，[MULTIMODAL-GENERATIVE-PARADIGMS](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [DisTaC: Conditioning Task Vectors via Distillation for Robust Model Merging](https://arxiv.org/abs/2508.01148v1)

精确v1。仅采用“merging对有利源模型的依赖 → norm/confidence干扰和蒸馏预调 → 核何时合并失效”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[TRAIN-LORA](../../../../books/part-04-training-system/30-lora.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Graph-based Interaction Augmentation Network for Robust Multimodal Sentiment Analysis](https://arxiv.org/abs/2508.01168v1)

精确v1。仅采用“模态内时间超边与模态间有向读取，以完整teacher分层监督缺损路径”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[MULTIMODAL-REPRESENTATION](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [RSPO: Risk-Seeking Policy Optimization for Pass@k and Max@k Metrics in Large Language Models](https://arxiv.org/abs/2508.01174v1)

精确v1。Ch33实读1209–1242：完整段“训练目标也可以直接绑定部署时从k个候选中取最大reward…”已经解释iid/on-policy、n≥k、枚举k子集/U-statistic梯度，无偏不传clipping/off-policy、同时验max@1/各k及真实selector。 Books：已有覆盖，[TRAIN-GRPO](../../../../books/part-04-training-system/33-grpo.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§16与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [A Dynamic Allocation Scheme for Adaptive Shared-Memory Mapping on Kilo-core RV Clusters for Attention-Based Model Deployment](https://arxiv.org/abs/2508.01180v1)

精确v1。仅采用“多PE共享L1地址冲突 → runtime remap+allocator → 核NUMA locality与硬件代价”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[INFER-TENSORRT-LLM](../../../../books/part-05-inference-system/49-tensorrt-llm.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Benchmarking and Bridging Emotion Conflicts for Multimodal Emotion Reasoning](https://arxiv.org/abs/2508.01181v1)

精确v1。Ch23当前Modality domination完整原两种监督/梯度分责、Fusion availability-v默认bias/teacher语义分责已实际读，已解释音视频冲突时gate/attention不是真情绪标签与弱路可能被压。 Books：已有覆盖，[MULTIMODAL-REPRESENTATION](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Is Chain-of-Thought Reasoning of LLMs a Mirage? A Data Distribution Lens](https://arxiv.org/abs/2508.01191v1)

精确v1。Ch8已有受控训练分布、任务/长度/格式位移及step-vanswer表现的论证；该有限反证不等普遍否定推理。 Books：已有覆盖，[WORLDVIEW-LLM-INTELLIGENCE](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Importance Sampling is All You Need: Predict LLM's performance on new benchmark by reusing existing benchmark](https://arxiv.org/abs/2508.01203v1)

精确v1。仅采用“新benchmark标签贵 → 基于重要性权重的性能估计 → 估计不等执行证据”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Multi-Cache Enhanced Prototype Learning for Test-Time Generalization of Vision-Language Models](https://arxiv.org/abs/2508.01225v1)

精确v1。Ch23 80–88完整无label batch softcount/prototype-v真实label、textanchor回退/stream统计身份，以及固定表示后主动观察/自确认分责实际读。 Books：已有覆盖，[MULTIMODAL-REPRESENTATION](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Mitigating Information Loss under High Pruning Rates for Efficient Large Vision Language Models](https://arxiv.org/abs/2508.01236v1)

精确v1。仅采用“高剪枝视觉信息丢失 → instruction caption补偿与selector → 核补偿是否净省费”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[MULTIMODAL-REPRESENTATION](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [AgentArmor: Enforcing Program Analysis on Agent Runtime Trace to Defend Against Prompt Injection](https://arxiv.org/abs/2508.01249v1)

精确v1。IR/type/registry标签合法不证明runtime依赖与安全，ASR/TPR/FPR人口和性能表文冲突未闭。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Unifying Mixture of Experts and Multi-Head Latent Attention for Efficient Language Models](https://arxiv.org/abs/2508.01261v1)

精确v1。sole R13与作者已有原件必要证据：TinyStories50kstep/FP16/8A10040G小规模组件组合，参数与FLOP对照不同条件；Table6 KV384→192但total635→1152，摘要68%/0.8%/6.9%与正文多口径不齐，3.2×协议缺失，RoPE在head重构后不证明latent-only cache。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§16与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Win-k: Improved Membership Inference Attacks on Small Language Models](https://arxiv.org/abs/2508.01268v1)

精确v1。仅采用“窗口均分再取低概率尾部，核小模型成员审计权限与阈值”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Multi-TW: Benchmarking Multimodal Models on Traditional Chinese Question Answering in Taiwan](https://arxiv.org/abs/2508.01274v1)

精确v1。Ch66实际完整读410–438合同/语义/Outcome分责、425–429 parser/cap与nlg2choice原答/合法label/真实语义分账；Ch23实际完整读350–373声学/转写/身份消费者与级联费用边界，已说明低转写错率/离线级联不授同延迟与全任务保持。 Books：已有覆盖，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§30与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [PUZZLED: Jailbreaking LLMs through Word-Based Puzzles](https://arxiv.org/abs/2508.01306v1)

精确v1。作者实际读Ch72 372–390，尤其381–383完整“原始片段可见不等解码表示可见”论证：已分原片段/组装/解码与effect-time对象、已知codec诊断不授权未知映射防御、模型重构不自动安全与全费用。 Books：已有覆盖，[PLATFORM-SECURITY](../../../../books/part-06-ai-infrastructure/72-security.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§30与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Towards Evaluation for Real-World LLM Unlearning](https://arxiv.org/abs/2508.01324v1)

精确v1。Ch66实际完整读“‘不再回答’不是 Deletion Evidence”及下一事实粒度分支（约5576–5602）：带provenance的去forget-set重训参照、固定behavior distribution/distance/tolerance、retain和恢复probes已分开抑制与删除，参照不唯一/不可建则只发布受限指标。 Books：已有覆盖，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§16与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Large-Scale Diverse Synthesis for Mid-Training](https://arxiv.org/abs/2508.01326v1)

精确v1。仅采用“中训高知识数据扩展难 → 多grade/difficulty合成和规模对照 → 核数据量/质量/预算混杂”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[TRAIN-DATA](../../../../books/part-04-training-system/27-data.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [BlockA2A: Towards Secure and Verifiable Agent-to-Agent Interoperability](https://arxiv.org/abs/2508.01332v1)

精确v1。R44实际必要验证/身份/状态守卫已核，但中心跨MAS防jailbreak/injection依赖自注册capability/Oracle truth/transform已保语义等未证假设。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§30与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Convergence Analysis of Aggregation-Broadcast in LoRA-enabled Federated Learning](https://arxiv.org/abs/2508.01348v1)

精确v1。Ch30实际完整读1150–1176，包括“通信紧张时，因子交换还可以与服务端的聚合空间分开…”：先每端BA再平均再SVD，与平均B乘平均A不同，交叉项/坐标和截rank损失、dense重构/SVD费用均已有；上方Fréchet/gauge段又说明固定rank/局部条件不等全局最优。 Books：已有覆盖，[TRAIN-LORA](../../../../books/part-04-training-system/30-lora.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§16与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [VLH: Vision-Language-Haptics Foundation Model](https://arxiv.org/abs/2508.01361v1)

精确v1。仅采用“运动与给人的力/振动联合输出，核控制与感受的不同反馈时钟”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[MULTIMODAL-EMBODIED-VLA](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [From Query to Logic: Ontology-Driven Multi-Hop Reasoning in LLMs](https://arxiv.org/abs/2508.01424v1)

精确v1。Ch76 2327–2353完整程序化多跳/typed workspace/变量与source权威分责、238–250文档/query/answer分层消融，已承载“显式类/变量/依赖提案不等FOL soundness/事实真值”。 Books：已有覆盖，[AGENT-RAG](../../../../books/part-07-agent/76-rag.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§39与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Think Broad, Act Narrow: CWE Identification with Multi-Agent Large Language Models](https://arxiv.org/abs/2508.01451v1)

精确v1。实际完整读Ch66 1788–1805 per-bug/edit precision、项目命中-v逐告警正确、正例-only不能给FPR及受控语义/类型人口，已承载本篇所需细粒度CWE-v二元vuln与合格对照。 Books：已有覆盖，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§34与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [TreeDiff: AST-Guided Code Generation with Diffusion LLMs](https://arxiv.org/abs/2508.01473v1)

精确v1。AST span与reasoning mask/schedule同时变化，局部HumanEval/MBPP不隔离纯AST原因。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§16与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [FlashSVD: Memory-Efficient Inference with Streaming for Low-Rank Models](https://arxiv.org/abs/2508.01506v1)

精确v1。仅采用“低秩W变小但宽activation仍峰值 → 流式投影/融合少物化 → 分开压缩损伤与kernel增量”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[INFER-TENSORRT-LLM](../../../../books/part-05-inference-system/49-tensorrt-llm.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [MagicVL-2B: Empowering Vision-Language Models on Mobile Devices with Lightweight Visual Encoders via Curriculum Learning](https://arxiv.org/abs/2508.01540v1)

精确v1。公开SigLIP93M/unshuffle2/resize-pad-mask与四阶段数据/冻结配方是该模型版本事实；Snapdragon encoder .09-v.90与tok23.9-v14.3/41.1%energy缺完整统一协议，本次只采用该配置/协议下的质量与费用观察，未改变Ch23视觉token消费者或Ch49实际装载/净费用的现有判断，不把普遍有效性设为准入条件。 Books：仅报告。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§43与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Refine-n-Judge: Curating High-Quality Preference Chains for LLM-Fine-Tuning](https://arxiv.org/abs/2508.01543v1)

精确v1。Ch80 49–65自judge低独立性和364–389预算/重复/无delta停止、纠错-v误改净效用明确承载selfrefiner/judge同盲点、首轮不偏好不等真实confidence/正确性。 Books：已有覆盖，[AGENT-REFLECTION](../../../../books/part-07-agent/80-reflection.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§44与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [E-VRAG: Enhancing Long Video Understanding with Resource-Efficient Retrieval Augmented Generation](https://arxiv.org/abs/2508.01546v1)

精确v1。Ch23 2863起主动补Observation完整前几分支已明确轻selector/多视图路径只提案，选对画面与融合/答案分验、全部预筛/再编码计费。 Books：已有覆盖，[MULTIMODAL-REPRESENTATION](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§44与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [A Glimpse to Compress: Dynamic Visual Token Pruning for Large Vision-Language Models](https://arxiv.org/abs/2508.01548v1)

精确v1。Ch23该固定预算段已解释完整视觉/早层先付费、selector/gather代理非真实重要性、后层删payload不等全部信息/费用同比降；Ch45逐出需同步索引/逻辑位置与真实保留状态。 Books：已有覆盖，[MULTIMODAL-REPRESENTATION](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§43与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [RepoForge: Training a SOTA Fast-thinking SWE Agent with an End-to-End Data Curation Pipeline Synergizing SFT and RL at Scale](https://arxiv.org/abs/2508.01550v1)

精确v1。Ch66当前Evaluation Identity段完整model×benchmark×harness×environment×scorer、执行状态-v测试/语义分责已实际读，训练环境/rollout流水线的权威与全费由Ch33 3721–3730共同承载。 Books：已有覆盖，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§44与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Are All Prompt Components Value-Neutral? Understanding the Heterogeneous Adversarial Robustness of Dissected Prompt in Large Language Models](https://arxiv.org/abs/2508.01554v1)

精确v1。Ch72 renderedtext/layout/外层prompt的组合trustboundary和Ch66 EvaluationIdentity的保义变换/输入支持完整论证实际读。 Books：已有覆盖，[PLATFORM-SECURITY](../../../../books/part-06-ai-infrastructure/72-security.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [EvoVLMA: Evolutionary Vision-Language Model Adaptation](https://arxiv.org/abs/2508.01558v1)

精确v1。两阶段feature/logit code evolution是有限无标签适配搜索配置，5set fitness参与搜索、11下游Optuna500/三seed/pop10×10、FP16-v原特征不构成完全匹配；restart不等代码隔离，旧美元价算错不拼净省。 Books：仅报告。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§46与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [LetheViT: Selective Machine Unlearning for Vision Transformers via Attention-Guided Contrastive Learning](https://arxiv.org/abs/2508.01569v1)

精确v1。same sole实际必要源足：lasthead CLS top5% patch置零、masked positive/unmasked negative、forget2epoch+retain8；原MIA诊断在retrain本未见forget的模型上做输入干预，下降可能只是input shift，不证明参数忘却。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§30与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [DMTrack: Spatio-Temporal Multimodal Tracking via Dual-Adapter](https://arxiv.org/abs/2508.01592v1)

精确v1。dual frozenbranch的浅共享/深pixel交互adapter与可学noiseembedding是该tracking配置，冻结不免全部dense前向、embedding不等随机干预；4RTX3090/60epoch/60kpair/b64和39.21fps缺全链SLO/质量有退。 Books：仅报告。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§46与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Why Heuristic Weighting Works: A Theoretical Analysis of Denoising Score Matching](https://arxiv.org/abs/2508.01597v1)

精确v1。PDF§4–6/AppA的Eq13为I/σ²+H，Eq17最优权重却用I/σ²−H；标准高斯且σ²=1时H=−.5，条件方差.5与权重所用1.5不齐。trace/E/inverse交换和普遍梯度方差排序亦未闭；局部三seed不能修复中心通式，需一致协方差/权重定义与必要证明才重开。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§22与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Drift-aware Collaborative Assistance Mixture of Experts for Heterogeneous Multistream Learning](https://arxiv.org/abs/2508.01598v1)

精确v1。Ch28 2347–2367完整client方向/共享gate与上游变化、冻结expert不保函数、稀有旧类/replay/扩容全费实际读；Ch30输入相关router分责复用。 Books：已有覆盖，[TRAIN-PRETRAINING](../../../../books/part-04-training-system/28-pretraining.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [EAC-MoE: Expert-Selection Aware Compressor for Mixture-of-Experts Large Language Models](https://arxiv.org/abs/2508.01625v1)

精确v1。仅采用“MoE低bit改变选专家 → router校准+任务频率剪枝 → 核routing误差与总加速分责”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[INFER-TENSORRT-LLM](../../../../books/part-05-inference-system/49-tensorrt-llm.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [DUP: Detection-guided Unlearning for Backdoor Purification in Language Models](https://arxiv.org/abs/2508.01647v1)

精确v1。Ch72 80–88可疑样本sensor-v真恶意/clean支持/最终artifact行为、53–66独立良性/安全回归/参数增量不自证防护完整论证实际读。 Books：已有覆盖，[PLATFORM-SECURITY](../../../../books/part-06-ai-infrastructure/72-security.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [MAP: Mitigating Hallucinations in Large Vision-Language Models with Map-Level Attention Processing](https://arxiv.org/abs/2508.01653v1)

精确v1。跨layer×token map/meanlogit可作该checkpoint的局部读口，cosine非truth、prefix广播/causalcache未闭，dataset/model选择alpha/beta与POPE反退不授普遍faithfulness或原分布保持。 Books：仅报告。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§46与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Cure or Poison? Embedding Instructions Visually Alters Hallucination in Vision-Language Models](https://arxiv.org/abs/2508.01678v1)

精确v1。作者实际读Ch72 2392–2412完整rendered text/layout/外层prompt分责与readability条件诊断；改变载体同时改变encoder/布局/指令读取，不能按同一语义文本自动当同能力输入。 Books：已有覆盖，[PLATFORM-SECURITY](../../../../books/part-06-ai-infrastructure/72-security.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§44与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [The Bidirectional Process Reward Model](https://arxiv.org/abs/2508.01682v1)

精确v1。仅采用“L2R PRM无未来上下文 → v1反转轨迹R2L并行评价 → 核offline评价/在线可得性及总资源费”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Collaborative Chain-of-Agents for Parametric-Retrieved Knowledge Synergy](https://arxiv.org/abs/2508.01696v1)

精确v1。仅采用“候选答案条件化内外知识诱导，再聚合/适配单response，核确认偏差”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[AGENT-RAG](../../../../books/part-07-agent/76-rag.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Versatile Transition Generation with Image-to-Video Diffusion](https://arxiv.org/abs/2508.01698v1)

精确v1。两端DDIM+SLERP初态与每对双LoRA/时间反序调优提供特定transition配置；不等范数SLERP不保Gaussian、85s/200step/两adapter/DINO及三branch全费不可忽略。 Books：仅报告。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§46与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [TimeExpert: An Expert-Guided Video LLM for Video Temporal Grounding](https://arxiv.org/abs/2508.01699v1)

精确v1。Ch23 474–480完整tasktoken定义不同密集consumer/监督与模态数据权限、Ch21开头active-v总参数及动态路由费用实际读。 Books：已有覆盖，[MULTIMODAL-REPRESENTATION](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Simulated Ensemble Attack: Transferring Jailbreaks Across Fine-tuned Vision-Language Models](https://arxiv.org/abs/2508.01741v1)

精确v1。Ch72 53–66 base/更新/真实消费artifact安全分验与100–107更新audit实际读：模拟相邻微调参数只支持声明graybox/同家族威胁，不授任何后续模型相同风险。 Books：已有覆盖，[PLATFORM-SECURITY](../../../../books/part-06-ai-infrastructure/72-security.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [AGFT: An Adaptive GPU Frequency Tuner for Real-Time LLM Inference Optimization](https://arxiv.org/abs/2508.01744v1)

精确v1。Ch56实际完整读121–153阶段operating point/thermal controller与1407–1417频点/路由联合预算：runtime真实queue/batch与频率/画像身份、漂移/控制时延/费、预测EDP/均值不签tailSLO和保守硬回退已有。 Books：已有覆盖，[INFER-SCHEDULING](../../../../books/part-05-inference-system/56-inference-scheduling.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§22与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [A Trainable Optimizer](https://arxiv.org/abs/2508.01764v1)

精确v1。仅采用“固定gradient estimator → 联合学优化器与model参数/pseudo-linear条件 → 核方差与收敛条件/额外费”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[TRAIN-PRETRAINING](../../../../books/part-04-training-system/28-pretraining.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### ["Energon": Unveiling Transformers from GPU Power and Thermal Side-Channels](https://arxiv.org/abs/2508.01768v1)

精确v1。same sole实际§III/IV-A–C/VI–VII及作者实际读取已落盘[NVIDIA Supported GPUs](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/latest/supported-gpus.html)清单：Ampere MIG仅GA100 A100/A30，不含A40。A40多process结果不构成MIG跨VM隔离实证；保有sensor权限的closed-set局部指纹结果，不授未知架构或跨tenant泛化。需真实支持MIG的硬件、VM sensor权限与一致测量人口才重开中心威胁结论。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§34与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [LiveMCPBench: Can Agents Navigate an Ocean of MCP Tools?](https://arxiv.org/abs/2508.01780v1)

精确v1。Ch66实际完整读2922–2948的tool action/information use/outcome与route→artifact→answer→cost论证，明确component通过不授environment effect、judge缺陷/冗余/重试副作用分责；Ch83开篇只拥有连接协议不接管这些消费者。 Books：已有覆盖，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§30与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [M3LLM: Model Context Protocol-aided Mixture of Vision Experts For Multimodal LLMs in Networks](https://arxiv.org/abs/2508.01805v1)

精确v1。本次采用的是wireless+semanticRAG coarse→hierBayes/GRU dualSAC专家选择的有限仿真配置；weightedembedding到文字答案的consumer未闭、RL范数非严格概率、25dB/SNR单位与known expert/label权限不齐，不能把该配置结果当已闭合的跨模态/网络执行接口。 Books：仅报告。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [MLP Memory: Language Modeling with Retriever-pretrained External Memory](https://arxiv.org/abs/2508.01832v1)

精确v1。仅采用“外部kNN交互成本 → retriever imitation预训MLP+decoder → 核记忆模块/完整训练与推理口径”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[MODEL-FFN](../../../../books/part-02-model/16-feed-forward-mlp.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Counterfactual Probing for Hallucination Detection and Mitigation in Large Language Models](https://arxiv.org/abs/2508.01862v1)

精确v1。same sole实际读exact-v1§3–5/Limit；原detector融合sensitivity/variance的f只称learned-or-heuristic，未给系数、阈值/训练/最终split人口；abs差也不区分原错而反事实候选对，需要独立确认哪些改动保留真值。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§34与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [How Does Controllability Emerge In Language Models During Pretraining?](https://arxiv.org/abs/2508.01892v1)

精确v1。Ch5已区分PCA/线性probe可读、干预可控和行为因果，checkpoint/标注/选参需共同保存，有限轨迹不授能力相变。 Books：已有覆盖，[WORLDVIEW-REPRESENTATION](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Revisiting Replay and Gradient Alignment for Continual Pre-Training of Large Language Models](https://arxiv.org/abs/2508.01908v1)

精确v1。仅采用“continual pretrain遗忘 → replay/gradient alignment在规模和回放率上的compute比较 → 核小回放与模型规模的相对价值”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[TRAIN-PRETRAINING](../../../../books/part-04-training-system/28-pretraining.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [ROVER: Recursive Reasoning Over Videos with Vision-Language Models for Embodied Tasks](https://arxiv.org/abs/2508.01943v1)

精确v1。Ch66 1281起完整prefix误错-v可恢复时点/终局outcome不广播首错与Ch80 TODO/局部反馈/未来可见性分责实际读，已承载递归subtask/lastframe三图滑窗进度只为sensor、未来expert几何标签非Bellman value。 Books：已有覆盖，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Kronecker-LoRA: hybrid Kronecker-LoRA adapters for scalable, sustainable fine-tuning](https://arxiv.org/abs/2508.01961v1)

精确v1。Ch30实读156–176“Rank还决定可选择预算的步长…”与“Kronecker结构也可从共享块…”两完整段，已说明结构受限Kronecker方向/shape/shuffle身份、fullrank不等任意dense、adapter状态少不等总峰值与净速。 Books：已有覆盖，[TRAIN-LORA](../../../../books/part-04-training-system/30-lora.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§22与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Accelerating LLM Reasoning via Early Rejection with Partial Reward Modeling](https://arxiv.org/abs/2508.01969v1)

精确v1。仅采用“PRM需完成step才评分 → partial reward早拒候选 → 核误拒风险与完整生成费用”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Prefill-Decode Aggregation or Disaggregation? Unifying Both for Goodput-Optimized LLM Serving](https://arxiv.org/abs/2508.01989v1)

精确v1。仅采用“固定PD聚合/分离错配联合SLO → 可调chunk角色+latency shifting → 核动态混合的净goodput”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[INFER-PD-DISAGGREGATION](../../../../books/part-05-inference-system/55-pd-disaggregation.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [SpeechR: A Benchmark for Speech Reasoning in Large Audio-Language Models](https://arxiv.org/abs/2508.02018v1)

精确v1。Ch66 711–724完整reference-text-vspeech/同人口配对/原声与transcript分责、Ch23 350–373真实prosody与更通顺文字的区别已承载音频程序/规范推理不能由ASR分替验。 Books：已有覆盖，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§44与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Bench2ADVLM: A Closed-Loop Benchmark for Vision-language Models in Autonomous Driving](https://arxiv.org/abs/2508.02028v1)

精确v1。Ch26 Fast-Slow完整慢语义/快action/低层controller分权与状态/观测staleness/SLO论证实际读，已承载highlevel→actionadapter→反馈闭环的必要采用边界。 Books：已有覆盖，[MULTIMODAL-EMBODIED-VLA](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Diagnosing Memorization in Chain-of-Thought Reasoning, One Token at a Time](https://arxiv.org/abs/2508.02037v1)

精确v1。Ch66实际完整读259–272词面coverage sensor及head/tail非参数记忆两段，已明确语料/tokenizer/index身份、标签/平衡人口、频数与logprob相关不授记忆因果或事实、索引/查频/训练全费。 Books：已有覆盖，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§22与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Mapillary Vistas Validation for Fine-Grained Traffic Signs: A Benchmark Revealing Vision-Language Model Limitations](https://arxiv.org/abs/2508.02047v1)

精确v1。2000Mapillary重标后的GT bbox crop/外部有标签referencebank比较不是端到端dense分割或同权限零示例，微小差额无CI不授显著全胜。 Books：已有覆盖，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [RICL: Adding In-Context Adaptability to Pre-Trained Vision-Language-Action Models](https://arxiv.org/abs/2508.02062v1)

精确v1。仅采用“imitation VLA不自带ICL→先训练context接口再检索新demo→核训练/目标适配分责”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[MULTIMODAL-EMBODIED-VLA](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [TRACEALIGN -- Tracing the Drift: Attributing Alignment Failures to Training-Time Belief Sources in LLMs](https://arxiv.org/abs/2508.02063v1)

精确v1。CBD hinge取固定preferred span和固定train unigram P，式中没有theta，故对theta梯度为零；声称该新增项改变训练gradient，须另给有效可微依赖或实际采样估计器，不能由DPO本身效果补它。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§39与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Everyone Contributes! Incentivizing Strategic Cooperation in Multi-LLM Systems via Sequential Public Goods Games](https://arxiv.org/abs/2508.02076v1)

精确v1。Def1 cooperation项打印为当前ci平方而文字称history-aware；AppB论证改用前agent contribution，再换sum/last项，证明的博弈不是同一已定义博弈。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§39与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [SE-Agent: Self-Evolution Trajectory Optimization in Multi-Step Reasoning with LLM-Based Agents](https://arxiv.org/abs/2508.02085v1)

精确v1。Ch79 459起完整operator-set-vselectionpolicy、shared selfjudge、alltrial预算与oraclebest-v最终selector论证实际读。 Books：已有覆盖，[AGENT-PLANNING](../../../../books/part-07-agent/79-planning.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [FPEdit: Robust LLM Fingerprinting through Localized Knowledge Editing](https://arxiv.org/abs/2508.02092v1)

精确v1。Ch72 528–545完整取证-v预防、自然null/变换权限/阈值与独立provenance分责实际读，已承载自然语句触发/局部权重编辑不等所有权证明或抗移除。 Books：已有覆盖，[PLATFORM-SECURITY](../../../../books/part-06-ai-infrastructure/72-security.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§44与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [VLM4D: Towards Spatiotemporal Awareness in Vision Language Models](https://arxiv.org/abs/2508.02095v1)

精确v1。Ch66当前“视频评估先确认模态与时间信息是否必要”完整可见帧/gold/dummy/跨scene/时序通道分责已实际读，Ch25既有动作干预-v视觉生成边界未变复用。 Books：已有覆盖，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§44与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Attractive Metadata Attack: Inducing LLM Agents to Invoke Malicious Tools](https://arxiv.org/abs/2508.02110v1)

精确v1。Ch78实际读59–76与684–703完整两肩：第三方tool name/description为不可信metadata，schema不替业务校验；catalog与result渠道分验、独立execution gate，某路拒答不认证另一路安全。 Books：已有覆盖，[AGENT-TOOL-CALLING](../../../../books/part-07-agent/78-tool-calling.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§22与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Trainable Dynamic Mask Sparse Attention](https://arxiv.org/abs/2508.02124v1)

精确v1。仅采用“静态/启发稀疏attention限制 → value-content mask+position跳算可训练路径 → 核质量与实际执行”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[MODEL-SELF-ATTENTION](../../../../books/part-02-model/14-self-attention.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Amber Pruner: Leveraging N:M Activation Sparsity for Efficient Prefill in Large Language Models](https://arxiv.org/abs/2508.02128v1)

精确v1。仅采用“N:M权重稀疏损质量 → training-free prefill activation N:M/W8A8组合 → 核稀疏硬件消费与端到端费”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[INFER-TENSORRT-LLM](../../../../books/part-05-inference-system/49-tensorrt-llm.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Hierarchical MoE: Continuous Multimodal Emotion Recognition with Incomplete and Asynchronous Inputs](https://arxiv.org/abs/2508.02133v1)

精确v1。Ch23已区分availability硬资格、NULL缺失接口与学得权重，不由两级expert/随机mask均分批准完整语义恢复。 Books：已有覆盖，[MULTIMODAL-REPRESENTATION](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Free-MoRef: Instantly Multiplexing Context Perception Capabilities of Video-MLLMs within Single Inference](https://arxiv.org/abs/2508.02134v1)

精确v1。Ch23固定预算中ParVTS完整两question轨迹-vmask不能自动等价、首层完整计算与跨分支read删除/后层剪payload责任已实际读，已解释本篇parallel reference/gate的边界。 Books：已有覆盖，[MULTIMODAL-REPRESENTATION](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Beyond the Trade-off: Self-Supervised Reinforcement Learning for Reasoning Models' Instruction Following](https://arxiv.org/abs/2508.02150v1)

精确v1。Ch33 3307–3325实际完整多reward聚合/关键channel否决与外部judge非truth已承载softRM与hardrule平均不等全部约束成立；1700–1713也承载弱过程代理不能取代outcome。 Books：已有覆盖，[TRAIN-GRPO](../../../../books/part-04-training-system/33-grpo.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§43与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [PIGDreamer: Privileged Information Guided World Models for Safe Partially Observable Reinforcement Learning](https://arxiv.org/abs/2508.02159v1)

精确v1。Ch26 573–591训练privileged teacher-v运行时观测、1606–1620 future监督-v持久世界/安全控制实际完整读；1399–1415 critic价值-v真实physicalauthority亦读。 Books：已有覆盖，[MULTIMODAL-EMBODIED-VLA](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§44与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Reconsidering Overthinking: Penalizing Internal and External Redundancy in CoT Reasoning](https://arxiv.org/abs/2508.02178v1)

精确v1。Ch33 1848–1871完整预算/长度信号-v真实必要计算量/条件quality/硬cap分责，加Ch70 state-dependent token代理已具体解释本篇TE=A/sqrtL不等wall、内部窗口重合/答后比例不等真实冗余。 Books：已有覆盖，[TRAIN-GRPO](../../../../books/part-04-training-system/33-grpo.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§43与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Test-Time Model Adaptation for Quantized Neural Networks](https://arxiv.org/abs/2508.02180v1)

精确v1。必要源已读的AppB高斯KL缺log-ratio与−1，使相同输入的对称距离也为1而大于默认阈值.1，故依该detector触发reset/漂移自适应的精确机制未闭；两forward低状态更新的局部实验不修复这个决策接口。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§30与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [CAAD: Context-Aware Adaptive Decoding for Truthful Text Generation](https://arxiv.org/abs/2508.02184v1)

精确v1。必要源中cos∈[-1,1]、N10时softmax最小权重≥1/(1+9exp2)约.0148，打印gamma.01不能删任何候选，但Table gamma0/.01结果不同；中心候选筛选消费者的式/实现/评价人口未闭。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§30与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Whispering Agents: An event-driven covert communication protocol for the Internet of Agents](https://arxiv.org/abs/2508.02188v1)

精确v1。仅采用“加密content不藏通信事件→storage/timing/behavior观测模型→核监控/隐私边界”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[PLATFORM-SECURITY](../../../../books/part-06-ai-infrastructure/72-security.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Learning Dynamics of Meta-Learning in Small Model Pretraining](https://arxiv.org/abs/2508.02189v1)

精确v1。仅采用“小模型pretrain目标/可适配性 → FO-MAML+subset-masked LM与同compute控制 → 核表示rank轨迹与NER结果分责”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[TRAIN-PRETRAINING](../../../../books/part-04-training-system/28-pretraining.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [FedVLA: Federated Vision-Language-Action Learning with Dual Gating Mixture-of-Experts for Robotic Manipulation](https://arxiv.org/abs/2508.02190v1)

精确v1。Ch36 594–615完整shared-state通信支集-v本地更新支集、mode身份/语义相容、无原始数据交换不等DP及每端/全局质量分验实际读。 Books：已有覆盖，[TRAIN-DISTRIBUTED-TRAINING](../../../../books/part-04-training-system/36-distributed-training.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Seed Diffusion: A Large-Scale Diffusion Language Model with High-Speed Inference](https://arxiv.org/abs/2508.02193v1)

精确v1。仅采用“mask/edit增强与轨迹蒸馏/on-policy采样，核训练目标与block-cache提交边界”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[MULTIMODAL-GENERATIVE-PARADIGMS](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [LeanK: Learnable K Cache Channel Pruning for Efficient Decoding](https://arxiv.org/abs/2508.02215v1)

精确v1。仅采用“通道cache容量/对齐冲突 → 两阶段学习静态K mask+kernel → 核K/V不同剪率与执行边界”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[INFER-KV-CACHE](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [CO-RFT: Efficient Fine-Tuning of Vision-Language-Action Models through Chunked Offline Reinforcement Learning](https://arxiv.org/abs/2508.02219v1)

精确v1。Ch26 1399–1415完整BC/Q/离线支持与真实controller分责、chunk先于physicalcommit的不变量实际读。 Books：已有覆盖，[MULTIMODAL-EMBODIED-VLA](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§46与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Welcome New Doctor: Continual Learning with Expert Consultation and Autoregressive Inference for Whole Slide Image Analysis](https://arxiv.org/abs/2508.02220v1)

精确v1。仅采用“持续任务增长词表/expert/taskmask与有限replay，核旧函数保持”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[TRAIN-PRETRAINING](../../../../books/part-04-training-system/28-pretraining.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Guiding an Automatic Speech Recognition Decoder Using Large Language Models](https://arxiv.org/abs/2508.02228v1)

精确v1。仅采用“AM/LLM联合训练成本→分离MAP迭代/独立模型组合→核声学/LM分数和token对齐”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[MULTIMODAL-REPRESENTATION](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Forecasting When to Forecast: Accelerating Diffusion Models with Confidence-Gated Taylor](https://arxiv.org/abs/2508.02240v1)

精确v1。Ch24 4131起完整trajectory-conditioned prior-v静态误差、full anchor/外推/自产轨迹与fallback具体承载轻proxy控制近似计算的边界。 Books：已有覆盖，[MULTIMODAL-GENERATIVE-PARADIGMS](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§43与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [I2CR: Intra- and Inter-modal Collaborative Reflections for Multimodal Entity Linking](https://arxiv.org/abs/2508.02243v1)

精确v1。Ch23 2863–2880完整主动补观察论证已明确selector只提案、answer gate管充分性、路径/自信形成自确认及有限预算回退；Ch76 1639–1650升级-v拒答阈值/误拒传播也有实际承载。 Books：已有覆盖，[MULTIMODAL-REPRESENTATION](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§39与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Interference Matrix: Quantifying Cross-Lingual Interference in Transformer Encoders](https://arxiv.org/abs/2508.02256v1)

精确v1。本次采用83语小MLM的方向性干扰矩阵/脚本相关局部观察，而非据family/SONAR自动决定语言mixture。 Books：仅报告。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Decomposing the Entropy-Performance Exchange: The Missing Keys to Unlocking Effective Reinforcement Learning](https://arxiv.org/abs/2508.02260v1)

精确v1。必要源已区分stage/instance/token关联与真实reward干预；r2/A1/eps.2 clip饱和梯度应0，打印梯度不采用，m15/n−.5使位置sigmoid几乎常数、8H100/90k/8192/无KL与969→1841/1121长度同时改变。 Books：仅报告。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§46与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Simple Methods Defend RAG Systems Well Against Real-World Attacks](https://arxiv.org/abs/2508.02296v1)

精确v1。Ch76 1639起联合escalation/abstention及supportgate完整分责、1478起relevance-vsufficiency实际读，已说明表示分布外/低相似不等事实错误或有害，train95%TPR不认证test工作点。 Books：已有覆盖，[AGENT-RAG](../../../../books/part-07-agent/76-rag.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§44与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [CAPO: Towards Enhancing LLM Reasoning through Verifiable Generative Credit Assignment](https://arxiv.org/abs/2508.02298v1)

精确v1。Ch33 1500–1518 verifier specification/参考轨迹非过程gold与1700–1713 learnedmilestone/回顾信用-v真实进展已具体承载逐stepcritique与vote仍是learnedproxy。 Books：已有覆盖，[TRAIN-GRPO](../../../../books/part-04-training-system/33-grpo.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§46与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [LaMPE: Length-aware Multi-grained Position Encoding for Adaptive Long-context Scaling Without Training](https://arxiv.org/abs/2508.02308v1)

精确v1。仅采用“固定RoPE映射不随长度适应 → sigmoid长度容量+多粒度position → 核无需训练的相位/分辨率取舍”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[MODEL-POSITION-ENCODING](../../../../books/part-02-model/13-position-encoding.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [VeOmni: Scaling Any Modality Model Training with Model-Centric Distributed Recipe Zoo](https://arxiv.org/abs/2508.02317v1)

精确v1。model-centric FSDP/HSDP/SP/EP/AsyncUlysses配方与8–128GPU配置是本版本公开实现方向，modal encoder/decoder实冻结、foundation/projector fullFT必须分责；短序列SP更慢，OOM最大context与2800tok/s并非同工作点，HW/MFU口径未齐。 Books：仅报告。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§43与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [CAMERA: Multi-Matrix Joint Compression for MoE Models via Micro-Expert Redundancy Analysis](https://arxiv.org/abs/2508.02322v1)

精确v1。作者实际读Ch49 2019–2032多格式通道/共享scale与真实packing/多路累加、985–995多矩阵压缩与非线性/质量/全部路径费，已承载microblock/mixed3/2/1bit平均2.25不是全模型W2或局部界即质量保证。 Books：已有覆盖，[INFER-TENSORRT-LLM](../../../../books/part-05-inference-system/49-tensorrt-llm.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§46与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Qwen-Image Technical Report](https://arxiv.org/abs/2508.02324v1)

精确v1。Aug4发布-vAug5技术报告同族只算一次；MSRoPE新增frame维、双QwenVL/VAE条件与课程数据/SFT/DPO/GRPO是本版本公开配置，不据未拆分消融把总text-rendering质量全归某模块。 Books：仅报告。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§43与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Vision Language Model-based Testing of Industrial Autonomous Mobile Robots](https://arxiv.org/abs/2508.02338v1)

精确v1。requirement→人工map→GPT4.1路径/自验→HuNavSim反馈记忆是该评估生成recipe，JSON/局部可跑不认证违反条件或真实安全oracle；挑best/worst30repeat非自然风险、DTO min均值非footprint安全、signedjerk可抵消及0/5碰撞目标保必要原证。 Books：仅报告。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§46与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [MicroMix: Efficient Mixed-Precision Quantization with Microscaling Formats for Large Language Models](https://arxiv.org/abs/2508.02343v1)

精确v1。仅采用“INT4布局不匹配MX硬件 → 混合MX4/6/8 channel+阈值与kernel协同 → 核实际format/packing/质量及prefill”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[INFER-TENSORRT-LLM](../../../../books/part-05-inference-system/49-tensorrt-llm.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Beyond Manually Designed Pruning Policies with Second-Level Performance Prediction: A Pruning Framework for LLMs](https://arxiv.org/abs/2508.02381v1)

精确v1。Ch80 551–564完整便宜detector/comparator-v实际interventionvalue、proxy排序不授真实outcome与全部制备/选择费实际读；Ch49剪枝维传播/校准重构非任务质量论证复用。 Books：已有覆盖，[AGENT-REFLECTION](../../../../books/part-07-agent/80-reflection.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [CompressKV: Semantic Retrieval Heads Know What Tokens are Not Important Before Generation](https://arxiv.org/abs/2508.02401v1)

精确v1。Ch45 2051–2059完整head职责/异构保留及603–623 query前历史代理/floor/层预算-v未来最坏风险已有具体论证。 Books：已有覆盖，[INFER-KV-CACHE](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§46与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Beyond Chunks and Graphs: Retrieval-Augmented Generation through Triplet-Driven Thinking](https://arxiv.org/abs/2508.02435v1)

精确v1。Ch76完整query-timeworkspace/typed值与2327后多跳程序/变量、evidencegap停止/原source truth分责实际读，已承载placeholder被填不等verified、错误须可回撤与源chunk不能丢。 Books：已有覆盖，[AGENT-RAG](../../../../books/part-07-agent/76-rag.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [From Stimuli to Minds: Enhancing Psychological Reasoning in LLMs via Bilateral Reinforcement Learning](https://arxiv.org/abs/2508.02458v1)

精确v1。打印重复项为负值、总reward再减它，会奖励重复；缓存旧trajectory与统一oldratio的on-policy关系未闭，相对batch F1高加两侧lengthbonus也不是问题难度/真正理解证明。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§39与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Decomposed Reasoning with Reinforcement Learning for Relevance Assessment in UGC Platforms](https://arxiv.org/abs/2508.02506v1)

精确v1。制备明确M=2采样却要求至少N=5引用为positive，无法按打印规则产正例；不自行交换M/N补配方。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§39与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [xDeepServe: Model-as-a-Service on Huawei CloudMatrix384](https://arxiv.org/abs/2508.02520v1)

精确v1。仅采用“大MoE/SuperPod拆解与通信 → Transformerless模块分离/XCCL/globalmemory+FlowServe → 核数据流、同步与扩展边界”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[INFER-DYNAMO](../../../../books/part-05-inference-system/52-dynamo.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Hubness Reduction with Dual Bank Sinkhorn Normalization for Cross-Modal Retrieval](https://arxiv.org/abs/2508.02538v1)

精确v1。仅采用“单bank概率平衡错人口→dual-bank Sinkhorn/hubness校正→核query-target分布与新query泛化”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[AGENT-RAG](../../../../books/part-07-agent/76-rag.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [What are you sinking? A geometric approach on attention sink](https://arxiv.org/abs/2508.02546v1)

精确v1。exact-v1必要理论与500 STEM wiki的局部观察已有反证：相等logits的softmax就是均匀，不是数学上必稀疏；RoPE共同位置平移不改变相对QK关系，不能仅由position0旋转恒等推出它独享特权；低K范数也不给V作用界。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§30与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [MonoDream: Monocular Vision-Language Navigation with Panoramic Dreaming](https://arxiv.org/abs/2508.02549v1)

精确v1。同上Ch26 training-onlyforesight完整论证直接承载当前/未来panoRGB+logdepth仅作监督、共享可动teacher非独立truth、runtime mono+8history不是显式worldrollout。 Books：已有覆盖，[MULTIMODAL-EMBODIED-VLA](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§44与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Sparse-dLLM: Accelerating Diffusion LLMs with Dynamic Cache Eviction](https://arxiv.org/abs/2508.02558v1)

精确v1。Ch24 3988–4008已分别解释双向affix可变、prompt frozen不等AR exact、周期dense refresh-v本步稀疏读取、缩短read集合不等删除storedKV。 Books：已有覆盖，[MULTIMODAL-GENERATIVE-PARADIGMS](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§43与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Guess or Recall? Training CNNs to Classify and Localize Memorization in LLMs](https://arxiv.org/abs/2508.02573v1)

精确v1。Ch5 55–66可读出/定位-v完整函数与730–755干预证据阶梯已实际读；Ch66本日Win-k已区分已知member与未知预训、有限instrument不认证真机制。 Books：已有覆盖，[WORLDVIEW-REPRESENTATION](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [CAMA: Enhancing Mathematical Reasoning in Large Language Models with Causal Knowledge](https://arxiv.org/abs/2508.02583v1)

精确v1。Ch79 Plan非解释文本、Decomposition价值-v调用/状态/局部目标风险及Search候选-v独立truth实际读；Ch80 verifier source分责复用。 Books：已有覆盖，[AGENT-PLANNING](../../../../books/part-07-agent/79-planning.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§48与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Parameter-Efficient Routed Fine-Tuning: Mixture-of-Experts Demands Mixture of Adaptation Modules](https://arxiv.org/abs/2508.02587v1)

精确v1。Ch30 188–194已明确冻结base而router/input-dependent expert改变函数、always-on/全状态与active参数不同；239–248完整可解释adapter的测量-v因果/可合并分责也实际读。 Books：已有覆盖，[TRAIN-LORA](../../../../books/part-04-training-system/30-lora.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§43与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [CharBench: Evaluating the Role of Tokenization in Character-Level Tasks](https://arxiv.org/abs/2508.02591v1)

精确v1。仅采用“字符任务失败被全归tokenization → 计数/位置任务分解相关证据 → 不把全部字符错误归长token”的受限机制；实际差额已融入唯一owner，原条件/关键反证/全费用及回退保正文。 Books：整合，[MODEL-TOKENIZER](../../../../books/part-02-model/11-tokenizer.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [HyCodePolicy: Hybrid Language Controllers for Multimodal Monitoring and Decision in Embodied Agents](https://arxiv.org/abs/2508.02629v1)

精确v1。Ch80完整反馈表/verification-centric/停止策略及Ch26低层controller独立提交既有论证，已承载trace/geometry/VLM双反馈只提修订程序、编译/hooks通过不等真实effect。 Books：已有覆盖，[AGENT-REFLECTION](../../../../books/part-07-agent/80-reflection.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§44与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Pointer: Linear-Complexity Long-Range Modeling without Pre-training](https://arxiv.org/abs/2508.02631v1)

精确v1。exact-v1必要算法确有argmax指针与索引gather，但对所有N候选生成logits/训练Gumbel项未被消除；把这一项排除后宣称O(N)全pipeline/上万倍算力省下不成立。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§30与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Test Set Quality in Multilingual LLM Evaluation](https://arxiv.org/abs/2508.02635v1)

精确v1。Ch66题集修订/committee已有原池与新池分报、标签谱系和删除两侧检查；French/Telugu清洗后分数变不等模型变强。 Books：已有覆盖，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)该ID准入/证据/Books判断与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [D2PPO: Diffusion Policy Policy Optimization with Dispersive Loss](https://arxiv.org/abs/2508.02644v1)

精确v1。作者另实际读exact-v1 txt1895–1998 Eq13及6560–6725 App Eq31/IS：把marginal action logpolicy梯度直接写成一条latent链条件score和，漏给定终态的latent posterior期望；sum目标按p(k)抽样应1/p加权，打印K/p多K。 Books：暂缓。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§46与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Evaluating Variance in Visual Question Answering Benchmarks](https://arxiv.org/abs/2508.02645v1)

精确v1。Ch66当前Evaluation Identity完整sameinput重复-v变换对照、服务非确定性、训练seed-v重复调用与paired输入/输出人口分责已实际读。 Books：已有覆盖，[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§44与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [LOST: Low-rank and Sparse Pre-training for Large Language Models](https://arxiv.org/abs/2508.02668v1)

精确v1。Ch49 985–995完整低秩/稀疏两路重构与activation加权/全路径成本实际读；低rank补偿非线性MLP并非精确恒等，原Ws实际列-vSiLU/gamma不能由线性SVD推完整函数重建。 Books：已有覆盖，[INFER-TENSORRT-LLM](../../../../books/part-05-inference-system/49-tensorrt-llm.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§46与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

### [Raw Data Matters: Enhancing Prompt Tuning by Internal Augmentation on Vision-Language Models](https://arxiv.org/abs/2508.02671v1)

精确v1。Ch27 59–64自产共识/过滤谱系/同错不授真值、108–126人工/teacher/多数分责完整实际读。 Books：已有覆盖，[TRAIN-DATA](../../../../books/part-04-training-system/27-data.md)。[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§46与[独立复核](../_sources/daily-20250806/REVIEW_20261115.md)该ID必要证据保完整配置/反侧/重开边界。

## 5. 缺口与下一步

本窗普通可执行研究与Books工作已处理，无剩余扫描、筛选、必要审阅或书稿待办。00924具名早README/code关系已有限恢复并经同sole R105核清，旧摘要/操作说明不是早完整正文，保Aug5论文事件；匿名code不可达不被补造成论文证据，未来带日期早全文到达只重开该身份。以下均为本窗终态保留项，分两类：日期资格和机构历史子流缺口不支持确认候选、正面证据、Books或覆盖通过；20项中心争议仍是正式候选，但不作中心命题的正面采用、不进入Books。两类均不支持零事件、无遗漏或性能/安全保证：

1. **首次公开日期两身份**：01922（Beyond Simulation，IEEE DOI 10.1109/ICRA55743.2025.11127709）与01604（EPRLI，OpenReview El3XT8hJT9）。必要早正文公开日缺失；会期、accepted、print/created、Submitted和PMLR页脚均不代替。有限IEEE/PaperPlaza/staging 403/418及OpenReview API/forum/PDF 403/挑战/官方SIM与PMLR目录路径见作者§37/40。重开分别需带可复查公开日期的IEEE/作者稿或OpenReview实际note公开字段/历史正文；只重开相应身份，不读全版本或扩扫会议。
2. **十一机构历史子流**：SRC-GOOGLE-AI的Research子流、SRC-META-AI过滤切片外、SRC-QWEN、SRC-DEEPSEEK首页外、SRC-MOONSHOT、SRC-TENCENT-HUNYUAN、SRC-ZAI、SRC-BYTEDANCE-SEED未返目录项、SRC-BAIDU-ERNIE、SRC-XIAOMI-MIMO、SRC-MINIMAX技术流。已执行当前入口/实际分页停止、日期限定官方搜索、精确Aug5 CDX；十空不证零，两DeepSeek成功首页已实读非一概未知。重开需对应Aug5完整原目录/有效历史分页或具名带日期官方事件，仅补受影响子流，不重跑已确认家族。
3. **中心争议二十家族**：
- [2508.00924v1](https://arxiv.org/abs/2508.00924v1)：actual§3/4/7/AppA的pull/push概率更新允许负值，例如a=.02、P=.001、Pi=1得到(1+a)P−aPi<0；无截断/重归一guard，不能采用为有效概率搜索或全局改进保证。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§41，不采用中心正面命题。
- [2508.00963v1](https://arxiv.org/abs/2508.00963v1)：Y=X单路已达Bayes零错时，添加独立无标签信息Z不会严格提分；高MI也不排除额外label支持，abs(C)<−γ不可能。局部ECG五网不能修复一般融合定律。重开需target-conditioned条件、一致公式与匹配网络/预算对照，详见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§34，不采用中心正面命题。
- [2508.01084v1](https://arxiv.org/abs/2508.01084v1)：CBC密文的地址/存储认证未绑定，形式模型不提供被宣称的完整检索隐私/完整性；必要安全修正前不采用。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§10/16，不采用中心正面命题。
- [2508.01249v1](https://arxiv.org/abs/2508.01249v1)：IR/type/registry标签合法不证明runtime依赖与安全，ASR/TPR/FPR人口和性能表文冲突未闭。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§10/16，不采用中心正面命题。
- [2508.01261v1](https://arxiv.org/abs/2508.01261v1)：sole R13与作者已有原件必要证据：TinyStories50kstep/FP16/8A10040G小规模组件组合，参数与FLOP对照不同条件；Table6 KV384→192但total635→1152，摘要68%/0.8%/6.9%与正文多口径不齐，3.2×协议缺失，RoPE在head重构后不证明latent-only cache。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§16，不采用中心正面命题。
- [2508.01332v1](https://arxiv.org/abs/2508.01332v1)：R44实际必要验证/身份/状态守卫已核，但中心跨MAS防jailbreak/injection依赖自注册capability/Oracle truth/transform已保语义等未证假设。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§30，不采用中心正面命题。
- [2508.01473v1](https://arxiv.org/abs/2508.01473v1)：AST span与reasoning mask/schedule同时变化，局部HumanEval/MBPP不隔离纯AST原因。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§16，不采用中心正面命题。
- [2508.01569v1](https://arxiv.org/abs/2508.01569v1)：same sole实际必要源足：lasthead CLS top5% patch置零、masked positive/unmasked negative、forget2epoch+retain8；原MIA诊断在retrain本未见forget的模型上做输入干预，下降可能只是input shift，不证明参数忘却。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§30，不采用中心正面命题。
- [2508.01597v1](https://arxiv.org/abs/2508.01597v1)：Eq13条件协方差为I/σ²+H而Eq17最优权重改为I/σ²−H，标准高斯且σ²=1产生.5-v1.5冲突；trace/E/inverse交换及普遍梯度方差排序未闭。重开需一致协方差/权重定义与必要证明，详见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§22，不采用中心正面命题。
- [2508.01768v1](https://arxiv.org/abs/2508.01768v1)：[NVIDIA Supported GPUs](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/latest/supported-gpus.html)的Ampere MIG支持A100/A30而不含A40，论文A40多process结果不是MIG跨VM隔离实证。需真实支持MIG的硬件、VM sensor权限与一致测量人口才重开强威胁结论；详见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§34，不采用中心正面命题。
- [2508.01862v1](https://arxiv.org/abs/2508.01862v1)：same sole实际读exact-v1§3–5/Limit；原detector融合sensitivity/variance的f只称learned-or-heuristic，未给系数、阈值/训练/最终split人口；abs差也不区分原错而反事实候选对，需要独立确认哪些改动保留真值。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§34，不采用中心正面命题。
- [2508.02063v1](https://arxiv.org/abs/2508.02063v1)：CBD hinge取固定preferred span和固定train unigram P，式中没有theta，故对theta梯度为零；声称该新增项改变训练gradient，须另给有效可微依赖或实际采样估计器，不能由DPO本身效果补它。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§39，不采用中心正面命题。
- [2508.02076v1](https://arxiv.org/abs/2508.02076v1)：Def1 cooperation项打印为当前ci平方而文字称history-aware；AppB论证改用前agent contribution，再换sum/last项，证明的博弈不是同一已定义博弈。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§39，不采用中心正面命题。
- [2508.02180v1](https://arxiv.org/abs/2508.02180v1)：必要源已读的AppB高斯KL缺log-ratio与−1，使相同输入的对称距离也为1而大于默认阈值.1，故依该detector触发reset/漂移自适应的精确机制未闭；两forward低状态更新的局部实验不修复这个决策接口。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§30，不采用中心正面命题。
- [2508.02184v1](https://arxiv.org/abs/2508.02184v1)：必要源中cos∈[-1,1]、N10时softmax最小权重≥1/(1+9exp2)约.0148，打印gamma.01不能删任何候选，但Table gamma0/.01结果不同；中心候选筛选消费者的式/实现/评价人口未闭。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§30，不采用中心正面命题。
- [2508.02458v1](https://arxiv.org/abs/2508.02458v1)：打印重复项为负值、总reward再减它，会奖励重复；缓存旧trajectory与统一oldratio的on-policy关系未闭，相对batch F1高加两侧lengthbonus也不是问题难度/真正理解证明。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§39，不采用中心正面命题。
- [2508.02506v1](https://arxiv.org/abs/2508.02506v1)：制备明确M=2采样却要求至少N=5引用为positive，无法按打印规则产正例；不自行交换M/N补配方。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§39，不采用中心正面命题。
- [2508.02546v1](https://arxiv.org/abs/2508.02546v1)：exact-v1必要理论与500 STEM wiki的局部观察已有反证：相等logits的softmax就是均匀，不是数学上必稀疏；RoPE共同位置平移不改变相对QK关系，不能仅由position0旋转恒等推出它独享特权；低K范数也不给V作用界。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§30，不采用中心正面命题。
- [2508.02631v1](https://arxiv.org/abs/2508.02631v1)：exact-v1必要算法确有argmax指针与索引gather，但对所有N候选生成logits/训练Gumbel项未被消除；把这一项排除后宣称O(N)全pipeline/上万倍算力省下不成立。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§30，不采用中心正面命题。
- [2508.02644v1](https://arxiv.org/abs/2508.02644v1)：作者另实际读exact-v1 txt1895–1998 Eq13及6560–6725 App Eq31/IS：把marginal action logpolicy梯度直接写成一条latent链条件score和，漏给定终态的latent posterior期望；sum目标按p(k)抽样应1/p加权，打印K/p多K。 必要一致定义/原件/匹配对照与精确重开条件见[作者记录](../_sources/daily-20250806/RESEARCH_20261115.md)§46，不采用中心正面命题。

窗外恢复线索不属于本窗：02732/02740/02751/02762公告Aug6，03760 Aug7，06525/06526/06530 Aug12，09999 Aug15。06326/06524/06533/08285经immutable v1主类+Aug5完整New缺席+早界联合排除本窗首次arXiv公告，但实际日未确认；不补造日期/提前处理其Methods。01483 Apr15 TMLR早稿已有直接依据，本窗无重要修订信号，不重评分。

官方撤回信号01031v3（CIP证明）、02013v2/v5（错误结果/作者意见）、02618v2（撤回）已实际核原件；本窗对应旧v1不入选/不评分/不进Books，不由后来版本静默洗回。普通N分层样本与未核范围见§6，未把所有宽目录或其他日期变成逐篇工作。

## 6. 复核

复核者：Laplace，`01a1db6d-18ef-73c3-9cff-6186b3ea5cc4`；作者Maxwell为`01a1db6d-1983-7b81-9276-f0b54640526c`，非同一人。
结论：通过

完整六部分日级独立复核为R104，随后单00924早artifact资格层R105通过；作者真实完成SAVE、全稿磁盘自读与机械QA后，由同sole核验当前最终稿，实际FINAL记录见[独立复核文件](../_sources/daily-20250806/REVIEW_20261115.md)，不以本句预签。

实际逐批复核覆盖全部拟入选的日期/完整题摘与准入评分校准、必要机制/条件/反侧、Books决定与真实改动；35项每份完整PRE→真实SAVE/全差额磁盘自读→same sole实际POST，不重复重审未变附件，不另找第三批准。首批准入后发现scope理由过宽，仅重开01805/02338/01168/02133/02220/00963等受影响项；旧cross误作first的日期解释已实际纠正并恢复原主类New/dated recent，非批量未知。

普通N实际分层抽样为10个具名arXiv及4个具名官方条目，共14项；按来源/主题/理由如下：arXiv综述01186、术语/模拟01581、普通benchmark01623、领域CoT/SFT01977、常规RAG02611；标题误关后补完整AB的01064/01169/01387；决定性core的01685/01858；官方GSA采购与MiniMax Indonesia活动已读核心，Meta OMC25/FastCSP两项只以明确science标题核范围。安全/纠错/撤回信号对应排除项另实际全核，不只抽样；scope重开项与日期资格核也不混入普通N计数。样本不是全部N；其余明确范围外标题/普通组合AB的作者筛选记录保留在作者§18/21/23，未宣称sole全读所有宽命中或全N。

当前V3通过；140家族URL唯一、140证据小标题与候选集合一致，评分与35/71/14/20处置核对一致，本地引用目标无缺。新文件另用no-index检查完整内容的空白问题，限定diff不代替上述语义审阅。精确arXiv身份对既有Daily只命中08-01中00924的资格恢复线索，并非已处理候选，不修改他日。State/月索引由root维护，本作者未改；未全局status/未stage、unstage、commit、push，原dirty/index与其他日期不动。
