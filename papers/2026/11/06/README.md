# Daily Research — 2026-11-06

**规范：** V3
**窗口：** 2026-11-05 ～ 2026-11-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-06T10:52:29+08:00

## 1. 结论

本窗确定184个唯一候选家族：181个arXiv家族（含1项重要证据修订、不重复评分）与3项机构发布。对应必要层已逐项处置：156标准完成、17深入完成、8低分关闭、3中心争议；Books为173仅报告、5具体已有覆盖、3实际整合、3暂缓。8关闭已包含在173仅报告内，不重复计数。来源、必要证据、Books落实、实际采用与日级复核普通队列均为0，已通过日级验收；外部限制按§5隔离，不由完成态授予其正面覆盖或安全保证。

十二arXiv官方当日分类段跨类去重后有589个导航身份，**不是589项初筛或候选**。主题有界恢复并完整判断209份唯一题摘：181本窗候选、20具体贡献前排除、5窗外已公开核心、3日期/版本资格保留。公开日采用官方Nov05日组与精确身份；不把提交日、编号或后来收录当全球首次。机构发现已到各自记录的安全停止点；Google Publications、Meta两目录及3具名资格保留不支持正面覆盖或“无遗漏”。

三处实际整合均经写后复核：Ch21推理expert预算/拒答与位置状态，Ch66 live/restored重放控制与estimand，Ch72默认文档视图/解析证据信任转换。共同边界是把任务指标、过程状态、证据视图和动作权限分别验收，不能用更少计算、可复现副本或人类看过文件替代其余资格。其他异步draft、KV/专家/通信和多模态优化只采限定负载内机制与反侧，不将局部收益写为同成本服务保证。encoder压缩拒答核心最迟Jul1已公开，本轮试加短段已精确撤回，不冒充Nov05产出；标准5–6分不因映射章节而默认深入或制造书稿差额。

## 2. 来源覆盖

机构原始入口、分页停止和取件依据集中于[西向来源](../_sources/daily-20261106/ORG_WEST.md)、[中国机构来源](../_sources/daily-20261106/ORG_CHINA.md)；以下保留报告自身的范围判断。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research index首屏Nov04～Oct23；官方RSS1365条只读取Nov05六项及Nov04停止边界；入原始GPT-6 Cyber系统卡 | 已检查 | 无；采用/商业/社区政策其余五项不构成机制贡献 |
| SRC-ANTHROPIC | Research降序至Oct27；Nov05科学采用研究完整核心，按AIforScience暂缓范围排除 | 已检查 | 无 |
| SRC-GOOGLE-AI | DeepMind publications首30条已整体窗前；blog24卡进入两November项，Nov03科学应用排除、Nov05Omni只版本事实；Research blog12篇至Oct05、Nov05健康应用排除 | 受阻 | Google Pubs年序首15条仅出版年，无法证明Nov05新增/公开切片；不以blog代替Pubs、不扩11650年表 |
| SRC-META-AI | Research仅壳，Publications不可用；限定官方域搜索未命中不能证明无当日事件 | 受阻 | 需可读官方Nov05列表/原文或可用内置浏览器；不支持零事件/无遗漏 |
| SRC-QWEN | 迁移后实际前端GET的en/zh两完整article表各40项、同路径集合，最新Sep20；前端客户端每次展示5条，无服务端cursor/total/next | 已检查 | 只授当前API实际暴露范围，不保证被移除或表外内容 |
| SRC-DEEPSEEK | 官方主页/正确updates首段Oct17→Sep10；近建10仓至Oct31即窗前停止 | 已检查 | 只限当前发布和近建仓，不称全GitHub更新已扫 |
| SRC-MOONSHOT | Platform blog26篇无2026；近更新30仓至Nov02，具名TCSExam科学范围排除；kimi-code五release含Nov05两项并读完，具名4687兼容修复核说明/diff后排除 | 已检查 | 不把events混杂首页当整日有序列表、不扫全PR |
| SRC-TENCENT-HUNYUAN | 首查Research后恢复真实中文All API，page1,size1000,total13=list13，最新Nov04→Nov02，无Nov05 | 已检查 | 只授约定中文All目录，不称全机构无遗漏 |
| SRC-ZAI | Research真实15卡，Aug26→Dec2025，降序已穿窗停page1；release最新Oct10 | 已检查 | 未把hasMore说成全历史读完 |
| SRC-BYTEDANCE-SEED | 实际publications/blog两type API首降序页，各18/15行，最新Oct25/Oct14，均整体窗前，停next20前 | 已检查 | 原始错误type/locale空响应不作零命中依据；不扩科学应用 |
| SRC-BAIDU-ERNIE | 旧blog重定向；主页LatestUpdates和Research进入Nov05 ERNIE5.5FlashBase技术正文，配HF精确config/card | 已检查 | 无；最终榜单不作各组件归因 |
| SRC-XIAOMI-MIMO | 首页8paper/15blog实际组件，最新tool-call repetition正文/frontmatter Sep27；所指V2.6不晚于该文，未用release壳作正文 | 已检查 | 未逐篇定日全站未标日期产品事件，不授全机构无遗漏 |
| SRC-MINIMAX | 英/中文Blog14/15条全部标题日期、最大Oct22；Agent TechBlog完整日期组Nov05两篇→Oct29，入两篇完整核心 | 已检查 | BYOB技术正文准入，WhyAI观点N；无全PR扫描 |
| SRC-ARXIV | CL/LG/DC/AI与CV/RO/AR/PL/OS/PF/IR/MA首个Thu5Nov日段，下一h3即停；589导航去重，主题限定后209唯一完整题摘原件，181候选/20N/5旧core/3资格保留，见[canonical](../_sources/daily-20261106/RESEARCH.md)、[AI片](../_sources/daily-20261106/ARXIV_AI_AB.md)、[模型/多模态片](../_sources/daily-20261106/ARXIV_MODEL_MM_AB.md) | 受阻 | 06409/06715官方forum公开日与05380前身/新版差额资格已精确隔离；其余候选必要及实际采用均已处置，不据3保留项授无遗漏 |

## 3. 候选与判断

下表冻结184个本窗唯一家族；5旧core与3资格保留不混入候选分母。每项与§4同题同原始URL对应，修订06206不重复评分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SpecCompact: Accelerating LLM Agent Context Compaction with Slot-Parallel Semantic Speculative Verification](https://arxiv.org/abs/2611.06876) | 2026-11-05 | slot并行draft与逐行semantic verify/repair，把summary结构接入执行调度；2+2+2=6 | 标准完成 | 仅报告：有限slot执行实例，不将新配方或额外GPU加速升级为独立长期论点 |
| [Accelerating Long-Context Decoding in Large-Scale Hybrid LLMs Without Retraining](https://arxiv.org/abs/2611.06133) | 2026-11-05 | 每层window/prefix/query相关page预算与多目标搜索；2+1+2=5 | 标准完成 | 仅报告：局部长decode配置研究，不证明任意hybrid或同质量净收益 |
| [vExpert: Virtualizing Expert Storage for Adaptive Load Balancing in Distributed MoE Inference](https://arxiv.org/abs/2611.06057) | 2026-11-05 | DRAM专家池/virtual slots联算H2D、PCIe争用与route失衡；2+2+2=6 | 标准完成 | 仅报告：已校准topology下的实现与实验实例，尚不提出通用placement结论 |
| [D3D: Decoupled Diffusion Drafting for Asynchronous Speculative Decoding](https://arxiv.org/abs/2611.06425) | 2026-11-05 | 独立drafter消除target-hidden inter-round依赖，packed准备后继分支；2+2+2=6 | 标准完成 | 仅报告：特定异步draft资源取舍，mean acceptance不证明完整分布正确性 |
| [flash-comm: Self-Synchronizing Collective Communication for LLM Decoding](https://arxiv.org/abs/2611.06634) | 2026-11-05 | block携带ready证据，传输顺序与reduction顺序分离；2+2+2=6 | 标准完成 | 仅报告：单NVLink域与指定数据布局的协议实例，不由新库强造书稿差额 |
| [When Do Summaries Become Instructions? Unsupported Policy in LLM Agents' Self-Written Handoff Summaries](https://arxiv.org/abs/2611.06545) | 2026-11-05 | ledger与same-snapshot干预测自生permission，区分authorization/restriction；2+2+2=6 | 深入完成 | 已有覆盖：`AGENT-CONTEXT`，[Ch75信任分级、active policy与paired-state回归](../../../../books/part-07-agent/75-context.md)，模型记忆不授action，权限由执行边界核验 |
| [LibriSpeech-Real-QA: A Benchmark for Streaming Question Answering](https://arxiv.org/abs/2611.06496) | 2026-11-05 | native多turn只增量audio与SPEAK/SILENCE均权训练，chunk budget形成accuracy/decision-delay边界；2+1+2=5 | 标准完成 | 仅报告：有限语音接口/建模结果，不把chunk决策时刻当服务SLO |
| [ERNIE 5.5 Flash Base](https://ernie.baidu.com/release/ernie-5-5-flash-base/) | 2026-11-05 | HCA/MLA-DSA预算分工、多router与末层共享ECHO的具体替代设计；2+2+2=6 | 标准完成 | 仅报告：公开设计与config支持接口形状，最终模型评价不隔离组件收益 |
| [From Personal Agent to Agent Team: BYOB Table Protocol v0.1](https://agent.minimax.io/docs/techblog/byob-agent-table) | 2026-11-05 | 共享ledger/floor与owner-side effects分域，reported和independent verified分离；2+2+2=6 | 标准完成 | 仅报告：协议设计与演示，未认证跨厂商互通、安全/性能或多owner事务 |
| [Before You Continue: Evaluating Time-Sensitive Safety Awareness in Conversational Assistants](https://arxiv.org/abs/2611.06839) | 2026-11-05 | 分开测算出elapsed time与真正消费行动约束；2+1+2=5 | 标准完成 | 仅报告：有限机制或评价实例及其反侧，不因新论文/局部数字制造独立书稿差额 |
| [LooM: Loop-Invariant Memory for Causal Encoder-Decoder Language Models](https://arxiv.org/abs/2611.06835) | 2026-11-05 | publish-once KV使额外循环深度主要付compute而非新增persistent cache；2+2+2=6 | 标准完成 | 仅报告：有限机制或评价实例及其反侧，不因新论文/局部数字制造独立书稿差额 |
| [LLMs Don't Know What They Know: Benchmarking Temporal Self-Knowledge for Financial Backtesting](https://arxiv.org/abs/2611.06808) | 2026-11-05 | 同candidate的self-knowledge与实际事实命中分离，as-of prompt不证leak-free；2+1+2=5 | 标准完成 | 仅报告：有限机制或评价实例及其反侧，不因新论文/局部数字制造独立书稿差额 |
| [Ranking Agreement Does Not Reveal Paragraph-Edit Agreement in Two Released Paper Acceptance Predictors](https://arxiv.org/abs/2611.06789) | 2026-11-05 | 原对象rank correlation不能担保对paragraph edits的排序代理；2+1+2=5 | 标准完成 | 仅报告：有限机制或评价实例及其反侧，不因新论文/局部数字制造独立书稿差额 |
| [ArcRAG: Agentic Compositional Retrieval over Knowledge Graphs](https://arxiv.org/abs/2611.06481) | 2026-11-05 | query-local graph interface把retrieval harness与构图命名解耦；2+2+2=6 | 标准完成 | 仅报告：有限机制或评价实例及其反侧，不因新论文/局部数字制造独立书稿差额 |
| [EvoGuard: Mitigating Degradation in Online Skill Evolution](https://arxiv.org/abs/2611.06444) | 2026-11-05 | 用离线empirical utility训练pairwise门控，缓解在线skill rewrite退化；2+1+2=5 | 标准完成 | 仅报告：有限机制或评价实例及其反侧，不因新论文/局部数字制造独立书稿差额 |
| [Ruby-OPD: Enhancing Pronunciation Controllability and Accuracy for Flow-Matching Text-to-Speech via On-Policy Distillation](https://arxiv.org/abs/2611.06403) | 2026-11-05 | Ruby保orthography/phonetics双信息，跨条件on-policy velocity蒸馏；2+1+2=5 | 标准完成 | 仅报告：有限机制或评价实例及其反侧，不因新论文/局部数字制造独立书稿差额 |
| [Where Should a KV-Cache Repair Budget Go? Distractor Structure and Contextual Compatibility in Non-Prefix Reuse](https://arxiv.org/abs/2611.06397) | 2026-11-05 | non-prefix KV repair应测当前上下文compatibility，而非只逼近full-prefill KV；2+2+2=6 | 标准完成 | 仅报告：有限机制或评价实例及其反侧，不因新论文/局部数字制造独立书稿差额 |
| [Presentation Sensitivity in Typed Decision Models for Subjective Text Evaluation](https://arxiv.org/abs/2611.06384) | 2026-11-05 | typed judge的repeatability、presentation robustness和human validity分别评价；2+1+2=5 | 标准完成 | 仅报告：有限机制或评价实例及其反侧，不因新论文/局部数字制造独立书稿差额 |
| [On Turn-Level Best-of-N Sampling for Scaling LLM Agents](https://arxiv.org/abs/2611.06868) | 2026-11-05 | 现成selector对每turn N个动作候选做listwise选择，未选候选不执行；2+2+2=6 | 标准完成 | 仅报告：采用局部机制及反侧，具体预算/接口边界见§4，不扩成长期通用保证 |
| [CompressionBench: How can your coding agents compress LLMs?](https://arxiv.org/abs/2611.06858) | 2026-11-05 | 局部压缩误差、完整模型likelihood、生成能力与可执行交付分层验收；2+2+2=6 | 标准完成 | 仅报告：采用局部机制及反侧，具体预算/接口边界见§4，不扩成长期通用保证 |
| [ServerBench: How can your coding agents design specialized LLM serving systems?](https://arxiv.org/abs/2611.06841) | 2026-11-05 | serving自动设计同时选择实现和session concurrency，stateful replay按SLO验收；2+2+2=6 | 标准完成 | 仅报告：采用局部机制及反侧，具体预算/接口边界见§4，不扩成长期通用保证 |
| [Rules, Traces and Routing Statistics: Training and Calibration Data for Open Models on ARC-AGI-2](https://arxiv.org/abs/2611.06827) | 2026-11-05 | 有限deadline下拆开训练数据、thinkingcap/同request程序检查与KV可并发预算；2+2+2=6 | 标准完成 | 仅报告：采用局部机制及反侧，具体预算/接口边界见§4，不扩成长期通用保证 |
| [Task-Efficient Agent Evaluation Using Cached Traces](https://arxiv.org/abs/2611.06803) | 2026-11-05 | structured trace表示削弱system identity噪声，与reference几何/IRT混合估分；2+1+2=5 | 标准完成 | 仅报告：采用局部机制及反侧，具体预算/接口边界见§4，不扩成长期通用保证 |
| [Where Search Agents Go Off the Rails: Graph-Grounded Step-Level Verification](https://arxiv.org/abs/2611.06662) | 2026-11-05 | 按requirements/evidence/reasoning分别对齐claim，区分需求覆盖、证据支撑与推理消费；2+1+2=5 | 标准完成 | 仅报告：采用局部机制及反侧，具体预算/接口边界见§4，不扩成长期通用保证 |
| [Interactive World Simulation with Cosmos for Physical AI](https://arxiv.org/abs/2611.06627) | 2026-11-05 | streaming world generator需要chunk因果可见性、clean-KV refresh提交和响应时延边界；2+2+1=5 | 标准完成 | 仅报告：采用局部机制及反侧，具体预算/接口边界见§4，不扩成长期通用保证 |
| [Using Experience Twice: Dynamic Process Rubrics for Privileged Token-Level Credit Assignment](https://arxiv.org/abs/2611.06543) | 2026-11-05 | 同on-policy轨迹生成rubric并以outcome对齐选择，用有无privileged rubric的logprob差塑token credit；2+2+2=6 | 标准完成 | 仅报告：采用局部机制及反侧，具体预算/接口边界见§4，不扩成长期通用保证 |
| [Tools Need Not Speak in Text: Latent Context Compression for Agents](https://arxiv.org/abs/2611.06500) | 2026-11-05 | 工具观察编码成latent，以full/compressed next-action KL加CE训练，非原文重建；2+2+2=6 | 标准完成 | 仅报告：采用局部机制及反侧，具体预算/接口边界见§4，不扩成长期通用保证 |
| [SUMONE: A Simple and Efficient Summarizer for Plug-and-Play Agent Memory](https://arxiv.org/abs/2611.06445) | 2026-11-05 | masked reconstruction加长度惩罚训练独立轻量summarizer，不依赖下游执行监督；2+2+2=6 | 标准完成 | 仅报告：采用局部机制及反侧，具体预算/接口边界见§4，不扩成长期通用保证 |
| [CRESiST: Self-Enhancing Explorative Policy Learning for Simultaneous Speech Translation](https://arxiv.org/abs/2611.06501) | 2026-11-05 | 在训练时探索/验证read-write轨迹，再蒸馏Actor的interleaving时机；2+2+2=6 | 标准完成 | 仅报告：采用有限机制与评价边界，保具体反侧，不推广为已验证部署原则 |
| [Training-Free Character-Length Control in Summarization with Diffusion Language Models](https://arxiv.org/abs/2611.06371) | 2026-11-05 | diffusion过程按期望character length插删未commit的mask buffer；2+1+2=5 | 标准完成 | 仅报告：采用有限机制与评价边界，保具体反侧，不推广为已验证部署原则 |
| [Zuse: A Decision Model for European Languages](https://arxiv.org/abs/2611.06238) | 2026-11-05 | decision model的calibration按task/source分层，语言reach受base与数据共同约束；2+1+2=5 | 标准完成 | 仅报告：采用有限机制与评价边界，保具体反侧，不推广为已验证部署原则 |
| [Editing Large Language Models with Geometry-Aware Regularization](https://arxiv.org/abs/2611.06185) | 2026-11-05 | 按FFN激活几何与edit难度分配保护强度；2+1+2=5 | 标准完成 | 仅报告：采用有限机制与评价边界，保具体反侧，不推广为已验证部署原则 |
| [Adapting Qwen3 to Tajik from 0.6B to 8B: Lower Text Loss Did Not Mean Better Understanding](https://arxiv.org/abs/2611.06062) | 2026-11-05 | 适配NLL下降、reading理解与旧能力保留分别验收；2+1+2=5 | 标准完成 | 仅报告：采用有限机制与评价边界，保具体反侧，不推广为已验证部署原则 |
| [Confucius4-R2T2: A Stable-Prefix Streaming ASR Model for Real Real-Time Transcription](https://arxiv.org/abs/2611.06043) | 2026-11-05 | 离线Longest Stable Prefix标签与推理commit边界使ASR append-only输出；2+2+2=6 | 标准完成 | 仅报告：采用有限机制与评价边界，保具体反侧，不推广为已验证部署原则 |
| [Holistic Parallel Supervision for Expressive Speech to Speech Translation](https://arxiv.org/abs/2611.06010) | 2026-11-05 | 对content/prosody/timing/speaker分别构造paired speech监督；2+1+2=5 | 标准完成 | 仅报告：采用有限机制与评价边界，保具体反侧，不推广为已验证部署原则 |
| [Familiar letters, not related languages, let unseen languages into a shared space of meaning](https://arxiv.org/abs/2611.06006) | 2026-11-05 | tokenizer-free输入仍有script可迁移边界，近亲语言并非充分条件；2+1+2=5 | 标准完成 | 仅报告：采用有限机制与评价边界，保具体反侧，不推广为已验证部署原则 |
| [When Does Better Confidence Improve a Knowledge-Graph Audit?](https://arxiv.org/abs/2611.05877) | 2026-11-05 | KG confidence改善须落到budget内可修复的action集合；2+1+2=5 | 标准完成 | 仅报告：采用有限机制与评价边界，保具体反侧，不推广为已验证部署原则 |
| [TandemBench: Benchmarking Decision Models for Multi-Agent Collaboration](https://arxiv.org/abs/2611.05827) | 2026-11-05 | 在相同state上分测选候选最佳与候选是否含全局最优；2+1+2=5 | 标准完成 | 仅报告：采用有限机制与评价边界，保具体反侧，不推广为已验证部署原则 |
| [SysPilot: Cross-Library Performance Autotuning via Library Performance Contracts](https://arxiv.org/abs/2611.06078) | 2026-11-05 | typed Library Performance Contracts将跨库demand/assumption/controls/signals接入实测验证和相关control调参；2+2+2=6 | 标准完成 | 仅报告：真实训练pipeline争用的有限自动调参机制，不推通用LLM服务收益 |
| [A Definition of Catastrophic Performance](https://arxiv.org/abs/2611.06219) | 2026-11-05 | 以未部署baseline与preference-orthogonal trajectory双参照定义catastrophic performance；2+1+2=5 | 标准完成 | 仅报告：受encoding及参照存在条件限制的概念定义，不是可部署risk detector |
| [GPT-6 Cyber System Card](https://deploymentsafety.openai.com/gpt-6-cyber) | 2026-11-05 | 将困难任务可利用支撑服务的scope越界评价、模型内指令与平台防护分开；2+2+2=6 | 深入完成 | 仅报告：当前发布/部署合同与有限安全评价，不使模型对齐替代执行约束或签发安全保证 |
| [Measuring Risk, Not Harm: Detecting Psychological Harm Risk Factors in LLM Conversations](https://arxiv.org/abs/2611.06806) | 2026-11-05 | response-level风险因素与classifier/judge cascade的局部测量实例；1+2+1=4 | 已关闭 | 仅报告：局部贡献关闭，不进一步采用数字或强结论 |
| [NaijaFacts: A Framework for Disentangling Language from Knowledge in Facts about Nigeria](https://arxiv.org/abs/2611.06504) | 2026-11-05 | country×language矩阵在所测事实家族中分离知识/语言缺口；1+1+2=4 | 已关闭 | 仅报告：局部贡献关闭，不进一步采用数字或强结论 |
| [Interpretable Text Embeddings Based on Hierarchical Questions](https://arxiv.org/abs/2611.06402) | 2026-11-05 | hierarchical yes/no embedding以浅层alignment减少待查看问题；1+1+2=4 | 已关闭 | 仅报告：局部贡献关闭，不进一步采用数字或强结论 |
| [When Every Choice Is Correct: A Causal Study of Numerical Preference in Language Models](https://arxiv.org/abs/2611.06025) | 2026-11-05 | selected数值case区分local readout和后续条件化MLP效应；1+1+2=4 | 已关闭 | 仅报告：局部贡献关闭，不进一步采用数字或强结论 |
| [SRRM: A Retrieval-Reconstruction Benchmark for Evaluating Long-Context Memory in Small Language Models](https://arxiv.org/abs/2611.05386) | 2026-11-05 | synthetic retrieval/reconstruction异速退化的局部memory度量；1+1+2=4 | 已关闭 | 仅报告：局部贡献关闭，不进一步采用数字或强结论 |
| [PAYWORTHY: Can LLMs Predict Which Freelance Jobs an AI Agent Will Complete?](https://arxiv.org/abs/2611.05759) | 2026-11-05 | 相同任务的competence forecast依赖是否说明agent能力边界；1+1+2=4 | 已关闭 | 仅报告：局部贡献关闭，不进一步采用数字或强结论 |
| [Unlocking Turing Tensor Cores: A Measured Throughput Account of From-Scratch Pre-training on a Single 22G RTX 2080 Ti](https://arxiv.org/abs/2611.05419) | 2026-11-05 | 固定2080Ti训练前后吞吐记录区分matmul峰值与端到端收益；1+1+2=4 | 已关闭 | 仅报告：局部贡献关闭，不进一步采用数字或强结论 |
| [Online Adaptation to Latent Physical Properties for Learning from Demonstration](https://arxiv.org/abs/2611.06118) | 2026-11-05 | 固定policy/dynamics而在线更新physical latent的局部适配；1+1+2=4 | 已关闭 | 仅报告：局部贡献关闭，不进一步采用数字或强结论 |
| [ConceptARC at Scale: Studying Conceptual Understanding in Reasoning Models](https://arxiv.org/abs/2611.06732) | 2026-11-05 | 按受控概念生成任务，区分单query正确、同task一致性和表示中的operation结构；2+1+2=5 | 标准完成 | 仅报告：有限机制/评价实例及其适用条件，不将局部结果升格通用能力或安全保证 |
| [EviSeek: An Evidence-Centric Agentic Framework for Embodied Active Information Seeking](https://arxiv.org/abs/2611.06434) | 2026-11-05 | 把question-derived evidence demands与带来源的证据board接入active sensing；2+1+2=5 | 标准完成 | 仅报告：有限机制/评价实例及其适用条件，不将局部结果升格通用能力或安全保证 |
| [GIST: Gibbs-Targeted Hierarchical Data Selection for Offline RLVR](https://arxiv.org/abs/2611.06395) | 2026-11-05 | 正负response在初始policy mismatch中的选择侧重点不同，驱动二层data/token监督选择；2+2+2=6 | 标准完成 | 仅报告：有限机制/评价实例及其适用条件，不将局部结果升格通用能力或安全保证 |
| [MA-Mesh: Resilient Multi-Agent Collaboration via Role-based Self-Healing](https://arxiv.org/abs/2611.06389) | 2026-11-05 | 以proxy/meta角色检查和failover区别输出修补与执行角色恢复；2+1+2=5 | 标准完成 | 仅报告：有限机制/评价实例及其适用条件，不将局部结果升格通用能力或安全保证 |
| [A Systematic Benchmark for Evaluating Multimodal Personalized Reasoning of Vision-Language Models](https://arxiv.org/abs/2611.06259) | 2026-11-05 | 分别诊断personal concept识别、无关personal信息干扰与后续推理；2+1+2=5 | 标准完成 | 仅报告：有限机制/评价实例及其适用条件，不将局部结果升格通用能力或安全保证 |
| [HarnessFlow: MCTS-Guided Harness Optimization for LLM Agents](https://arxiv.org/abs/2611.06254) | 2026-11-05 | 保存executable harness分支/评估历史，以有限attempt预算分配探索；2+2+2=6 | 标准完成 | 仅报告：有限机制/评价实例及其适用条件，不将局部结果升格通用能力或安全保证 |
| [ModalSearcher: Weaving Visual Evidence into Autonomous Cross-Modal Deep Search](https://arxiv.org/abs/2611.06131) | 2026-11-05 | 通过interleaved synthesis/SFT/RL学习跨模态检索动作与证据整合；2+2+2=6 | 标准完成 | 仅报告：有限机制/评价实例及其适用条件，不将局部结果升格通用能力或安全保证 |
| [Reasoning-Trace Overflow in Code Generation: An Empirical Study of Explicit Reasoning Models](https://arxiv.org/abs/2611.06095) | 2026-11-05 | 区分explicit reasoning溢出无答案、可控transition与不同任务所需推理预算；2+2+2=6 | 标准完成 | 仅报告：有限机制/评价实例及其适用条件，不将局部结果升格通用能力或安全保证 |
| [UniCompress: From Multi-LoRA Experts to One Compact Model for Edge Intelligence](https://arxiv.org/abs/2611.06075) | 2026-11-05 | 用teacher/shadow与on-policy恢复处理mixed-precision多任务VLM的prefix分布漂移；2+1+2=5 | 标准完成 | 仅报告：有限机制/评价实例及其适用条件，不将局部结果升格通用能力或安全保证 |
| [Reglos: A Self-Evolving Personal Memory Agent with Recursive Self-Improvement](https://arxiv.org/abs/2611.06049) | 2026-11-05 | memory write/recall/reader失效域分开，并以冻结后独立评价限制自改过拟合；2+1+2=5 | 标准完成 | 仅报告：有限机制/评价实例及其适用条件，不将局部结果升格通用能力或安全保证 |
| [Learning When Human Decisions Matter: Executor-Relative Consultation Value for LLM Agents](https://arxiv.org/abs/2611.05814) | 2026-11-05 | 咨询价值条件化executor、咨询集合互补与后续预算，而非只当前信息重要性；2+2+2=6 | 标准完成 | 仅报告：受控任务中的机制/评价边界，保预算与失败条件，不作通用部署结论 |
| [Matching the Training-Time Weight Rule in Inference-Time Expert Deactivation](https://arxiv.org/abs/2611.05804) | 2026-11-05 | 去expert除集合/数量还必须匹配training-time raw/renormalized权重语义；2+1+2=5 | 标准完成 | 仅报告：受控任务中的机制/评价边界，保预算与失败条件，不作通用部署结论 |
| [Prospective Memory for Proactive LLM Agents](https://arxiv.org/abs/2611.05731) | 2026-11-05 | pending intention、当前cue、proposal与实际issued action分状态维护；2+2+2=6 | 标准完成 | 仅报告：受控任务中的机制/评价边界，保预算与失败条件，不作通用部署结论 |
| [Cognitive Bias Signatures in Search-Equipped LLM Agents: A Stage-Resolved Analysis](https://arxiv.org/abs/2611.05720) | 2026-11-05 | 在相同world控制内容/历史负载后，分层测retrieve、open与最终回答偏差；2+1+2=5 | 标准完成 | 仅报告：受控任务中的机制/评价边界，保预算与失败条件，不作通用部署结论 |
| [RAGCompass: Generalizable Retriever Routing via Reranking](https://arxiv.org/abs/2611.05596) | 2026-11-05 | 以reader utility而非仅query/检索器identity监督对retrieved sets的比较路由；2+2+2=6 | 标准完成 | 仅报告：受控任务中的机制/评价边界，保预算与失败条件，不作通用部署结论 |
| [When to Ask, When to Answer: Strategic Clarification for Ambiguous Reference Resolution in Dialogue](https://arxiv.org/abs/2611.05517) | 2026-11-05 | belief条件化的Ask/Answer chooser与冻结generator分工；2+1+2=5 | 标准完成 | 仅报告：受控任务中的机制/评价边界，保预算与失败条件，不作通用部署结论 |
| [Turns Matter: Advancing Streaming Video RL via Turn-Level Credit](https://arxiv.org/abs/2611.06728) | 2026-11-05 | 在可复用silence-prefix scorer下分开已得credit/未来return，并按turn而非token长度平均；2+1+2=5 | 标准完成 | 仅报告：有限机制及其评价对象/预算边界，不外推通用控制或部署保证 |
| [What Does Multi-Turn Reinforcement Learning Really Improve in LLM Agents?](https://arxiv.org/abs/2611.06483) | 2026-11-05 | 以Pass@(K,T)区分采样breadth、交互depth、逐步质量与error recovery；2+2+2=6 | 标准完成 | 仅报告：有限机制及其评价对象/预算边界，不外推通用控制或部署保证 |
| [Reconciling Privacy with Provenance for Language Model Watermarks](https://arxiv.org/abs/2611.06100) | 2026-11-05 | 把个人watermark关联鉴别力与群体prevalence估计分开；2+2+2=6 | 标准完成 | 仅报告：有限机制及其评价对象/预算边界，不外推通用控制或部署保证 |
| [How Far Can You Steer? Behavior-Capability Frontiers in Contrastive Activation Addition](https://arxiv.org/abs/2611.06001) | 2026-11-05 | 行为steering须冻结选择并独立确认，同时列出未保护能力和自由生成失效；2+1+2=5 | 标准完成 | 仅报告：有限机制及其评价对象/预算边界，不外推通用控制或部署保证 |
| [Loop Before You Leap: What Recurrent Depth Can and Cannot Buy in Data-Limited Pretraining](https://arxiv.org/abs/2611.06206) | 2026-11-05 | 重要修订：撤回旧workshop execution未核实的training-time shuffled-feature control，收窄multimodal/loop归因；不重复评分 | 深入完成 | 仅报告：纠正受影响证据与推断权限，不制造新的Books差额 |
| [Split-KV: Efficient Context Parallelism for Training Diffusion Drafters](https://arxiv.org/abs/2611.05926) | 2026-11-05 | diffusion-drafter长context/短query的CP中，Q全局交换、KV保持local并按实际anchor mask成本平衡；2+2+2=6 | 标准完成 | 仅报告：有限数据路径/测量或状态机制，保直接反侧，不作全域正确性与成本保证 |
| [CHARM+: Cross-Hardware Attention with Re-Merge Multistream Mechanism](https://arxiv.org/abs/2611.05906) | 2026-11-05 | 将ring依赖层级、多stream与跨硬件/硬件内通信解耦来适配链路瓶颈；2+2+2=6 | 标准完成 | 仅报告：有限数据路径/测量或状态机制，保直接反侧，不作全域正确性与成本保证 |
| [EchoKV: Self-Corrective KV Cache Eviction via Iterative Query Feedback](https://arxiv.org/abs/2611.05903) | 2026-11-05 | 用early-decode query反馈迭代修复淘汰workspace与query的耦合；2+2+2=6 | 标准完成 | 仅报告：有限数据路径/测量或状态机制，保直接反侧，不作全域正确性与成本保证 |
| [RECAP: Context-Aware Prediction Recycling with Request-Local and Persistent Memories for Multimodal Speculative Decoding](https://arxiv.org/abs/2611.05894) | 2026-11-05 | request-local长suffix key与persistent短key分开管理aliasing和覆盖；2+2+2=6 | 标准完成 | 仅报告：有限数据路径/测量或状态机制，保直接反侧，不作全域正确性与成本保证 |
| [Consistency Is Not Understanding: Orbit Audits for Neural Field Weight Readers](https://arxiv.org/abs/2611.05798) | 2026-11-05 | 将函数fidelity、语义正确性和同输入随机性分开，审计weights reader的symmetry不变性；2+1+2=5 | 标准完成 | 仅报告：有限数据路径/测量或状态机制，保直接反侧，不作全域正确性与成本保证 |
| [Toward a Compositional Knowledge Architecture for a Shared Organizational Cortex](https://arxiv.org/abs/2611.05753) | 2026-11-05 | immutable signal与derived claim/standing/justification版本分开维护；2+1+2=5 | 标准完成 | 仅报告：有限数据路径/测量或状态机制，保直接反侧，不作全域正确性与成本保证 |
| [PersonaCodeBench: Evaluating Coding Agents in Persona-driven Human-Interactive Sessions](https://arxiv.org/abs/2611.05739) | 2026-11-05 | 执行前冻结persona obligations、披露/批准条件与最终双verifier，区分online状态和交付；2+1+2=5 | 标准完成 | 仅报告：有限数据路径/测量或状态机制，保直接反侧，不作全域正确性与成本保证 |
| [Agents, Think Only When it Helps](https://arxiv.org/abs/2611.05709) | 2026-11-05 | thought监督价值依赖action本身是否已披露任务语义，而非一律必要；2+2+2=6 | 标准完成 | 仅报告：有限数据路径/测量或状态机制，保直接反侧，不作全域正确性与成本保证 |
| [Route to Remember: Adaptive Memory Selection for LLM Agents](https://arxiv.org/abs/2611.05636) | 2026-11-05 | weight memory把读成本前置，verifier-triggered retrieval补事实龄期和缺失边界；2+2+2=6 | 标准完成 | 仅报告：有限数据路径/测量或状态机制，保直接反侧，不作全域正确性与成本保证 |
| [Auditable Unlearning for LLMs](https://arxiv.org/abs/2611.05866) | 2026-11-05 | 提出unlearning四轴区分内部audit/外部行为，但adaptive有限sampler与fixed-proposal证明及privacy指标有冲突；2+2+2=6 | 争议 | 暂缓：中心删除/privacy保证隔离，需修正算法/证明与独立指标校准，见§5 |
| [CAPE-JEPA - Cross-modal Adversarial Probabilistic Embedding JEPA](https://arxiv.org/abs/2611.06247) | 2026-11-05 | heteroscedastic latent forecast与crossmodal two-sample adversarial regularizer形成具体表示目标取舍；2+1+2=5 | 标准完成 | 仅报告：采用表示学习增量，不引入遥感应用路线或默认Books差额 |
| [On the Design of Hyper-Connections: Simplification, Stability, and Scalability](https://arxiv.org/abs/2611.05984) | 2026-11-05 | read/write gates与residual mixing解耦，并以group-entry共享宽state访问保顺序贡献；2+2+2=6 | 标准完成 | 仅报告：局部机制/受控诊断与对应反侧，不改变长期知识或授全域保证 |
| [Modality-Aware Expert Pruning for MoE-Based Multimodal Large Language Models](https://arxiv.org/abs/2611.05927) | 2026-11-05 | 按模态/校准域与删除后重分权proxy选择MoE专家，改变单一全域saliency预算；2+1+2=5 | 标准完成 | 仅报告：局部机制/受控诊断与对应反侧，不改变长期知识或授全域保证 |
| [Routes of Reasoning: Reading and Reshaping Test-Time Compute in MoE Models](https://arxiv.org/abs/2611.05919) | 2026-11-05 | 以router低维状态读出有限行为并dev选择expert steering控制所测冗余生成；2+1+2=5 | 标准完成 | 仅报告：局部机制/受控诊断与对应反侧，不改变长期知识或授全域保证 |
| [Grounded but Not Immune: Confirmation Bias in Agent-as-a-judge](https://arxiv.org/abs/2611.05662) | 2026-11-05 | 固定tool轨迹与证据后仅改authority cue，诊断grounded judge仍可能偏离证据；2+2+2=6 | 标准完成 | 仅报告：局部机制/受控诊断与对应反侧，不改变长期知识或授全域保证 |
| [AGORA: Reliability-Aware Aggregation of LLM Judges via Item-Response Theory](https://arxiv.org/abs/2611.05556) | 2026-11-05 | 跨item共享ordinal judge discrimination与threshold，减小样本confusion估计压力；2+1+2=5 | 标准完成 | 仅报告：局部机制/受控诊断与对应反侧，不改变长期知识或授全域保证 |
| [Iterated creation, grading, and revision of data science projects by language models](https://arxiv.org/abs/2611.05548) | 2026-11-05 | 用writer/grader交叉、同稿重评与预算控制分解自动revision的得分与执行可靠性；2+1+2=5 | 标准完成 | 仅报告：局部机制/受控诊断与对应反侧，不改变长期知识或授全域保证 |
| [Agent Harness Awareness: Turning Verified Telemetry into Operational Control for Tool-Using Agents](https://arxiv.org/abs/2611.05391) | 2026-11-05 | host测量/确定性reducer提供可核operational state，模型选动作后仍由host重验与dispatch；2+2+2=6 | 标准完成 | 仅报告：局部机制/受控诊断与对应反侧，不改变长期知识或授全域保证 |
| [Assurance-Conditioned Continuous Authorization for Autonomous AI Agents](https://arxiv.org/abs/2611.05632) | 2026-11-05 | 区分authority epoch与basis currentness，避免证据仍真却已不授权的混淆；2+2+2=6 | 标准完成 | 仅报告：有限设计/评价与条件，不授生产正确性或全域保证 |
| [ViBench 2.0: A Benchmark for Long-Horizon Software Building](https://arxiv.org/abs/2611.05620) | 2026-11-05 | 以连续feature最终整品为unit，并分开grader falsepass与功能plan通过；2+2+2=6 | 标准完成 | 仅报告：有限设计/评价与条件，不授生产正确性或全域保证 |
| [Hybrid Spark: Adaptive Speculative Decoding That Lets the Content Choose the Drafter](https://arxiv.org/abs/2611.05611) | 2026-11-05 | 以prefix survival和共享验证机会价统一model-free/model-based drafter链选择；2+2+2=6 | 标准完成 | 仅报告：有限设计/评价与条件，不授生产正确性或全域保证 |
| [Towards Robust Long-Lived Agents: Benchmarking Experience Lifecycles in Evolving Environments](https://arxiv.org/abs/2611.05450) | 2026-11-05 | 把memory记录/更新/保留/使用分域测量，显式处理silent局部环境变化；2+2+2=6 | 标准完成 | 仅报告：有限设计/评价与条件，不授生产正确性或全域保证 |
| [A Feasibility Condition for Confidence-Gated Tiered LLM Inference](https://arxiv.org/abs/2611.05394) | 2026-11-05 | 给定error/cost/ROC假设检验local-first再升级架构是否存在质量成本可行交集；2+2+2=6 | 标准完成 | 仅报告：有限设计/评价与条件，不授生产正确性或全域保证 |
| [Uncertainty-Aware Resource Orchestration for Agentic AI Systems](https://arxiv.org/abs/2611.05392) | 2026-11-05 | 将未知链总资源rank reservation与超容量拒绝结合，保有限样本未条件化coverage；2+2+2=6 | 标准完成 | 仅报告：有限设计/评价与条件，不授生产正确性或全域保证 |
| [Who May Overrule the Agent? Evidence-Gated Authority in LLM Review Institutions](https://arxiv.org/abs/2611.05390) | 2026-11-05 | 固定review输出而改变binding权限，分正确/违规/合规次优state与deployment base-rate；2+2+2=6 | 标准完成 | 仅报告：有限设计/评价与条件，不授生产正确性或全域保证 |
| [Model Merging Does Not Require Uniform LoRA Ranks](https://arxiv.org/abs/2611.06486) | 2026-11-05 | 分离LoRA各domain rank、merge operator与功能域效应，而非只保谱能量；2+2+2=6 | 标准完成 | 仅报告：有限设计/评价与条件，不授生产正确性或全域保证 |
| [Mind Control of LLMs via Closed-Loop Stimulation: Out-of-Distribution Robustness](https://arxiv.org/abs/2611.06418) | 2026-11-05 | 以识别的有限深线性mismatch模型生成activation feedback，明确控制证书适用通道；2+2+2=6 | 标准完成 | 仅报告：有限设计/评价与条件，不授生产正确性或全域保证 |
| [Prism: Bidirectional Self-Teaching for Unified Multimodal Models](https://arxiv.org/abs/2611.06343) | 2026-11-05 | 冻结双向judge并按可靠侧rewrite/verify路由训练信号，暴露选择噪声边界；2+2+2=6 | 标准完成 | 仅报告：有限设计/评价与条件，不授生产正确性或全域保证 |
| [Persona Perspectives: Adopting Viewpoints Reorganizes Representations in LLMs](https://arxiv.org/abs/2611.06848) | 2026-11-05 | neutral-context固定monitor跨persona的解释域存在具名反侧；2+2+2=6 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的sensor训练身份/分布与独立行为验收 |
| [Mass Producing Training Data with Surprising Side Effects](https://arxiv.org/abs/2611.06324) | 2026-11-05 | 分离搜索judge/确认judge与ordinary-SFT/freshtrain对照，测域外训练副作用；3+2+2=7 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 数据approval与更新artifact行为回归分离 |
| [The Harness Is the Model: Agent Scaffolding Changes a Fixed LLM's Compliance with Banking Conduct Rules, Unevenly Across Models](https://arxiv.org/abs/2611.06116) | 2026-11-05 | 固定model跨harness测已执行tool动作与客户可见否认的ledger反证；2+2+2=6 | 深入完成 | 仅报告：合成配置诊断，不能推真实银行违规率、法律认证或通用修复 |
| [Systolic Linear Attention: Co-Designing Tile-Grouped Gated Delta Attention for TPUs](https://arxiv.org/abs/2611.06828) | 2026-11-05 | TPU宽tile下将共享key/gate与block solve矩阵化联设operator与kernel；2+2+2=6 | 标准完成 | 仅报告：有限模型/硬件/协议实例，非长期普遍保证 |
| [Shallow Encoding Emits Deep Memories](https://arxiv.org/abs/2611.06084) | 2026-11-05 | 浅层emitters写深层memory，另以sink/低秩content拆解recurrent state成本；2+2+2=6 | 标准完成 | 仅报告：有限模型/硬件/协议实例，非长期普遍保证 |
| [Energy-Efficient Reinforcement Learning for Large Language Models](https://arxiv.org/abs/2611.05748) | 2026-11-05 | 分GRPO生成/训练phase选频，以相同token工作量预测governor反事实并计试验纠偏费；2+2+2=6 | 标准完成 | 仅报告：有限模型/硬件/协议实例，非长期普遍保证 |
| [TauLang: A Language and Compiler for Space-Time Programming on Statically Scheduled Accelerators](https://arxiv.org/abs/2611.06079) | 2026-11-05 | 把TSP到达cycle写入IR正确性条件，联算tensor placement与issue schedule；2+2+2=6 | 标准完成 | 仅报告：有限模型/硬件/协议实例，非长期普遍保证 |
| [Runway Characters: Serving a 57B Video Diffusion Transformer for Real-Time Conversation](https://arxiv.org/abs/2611.05642) | 2026-11-05 | 将video cache维护搬到写时并融合GEMM/collective，显式保周期慢步与回滚；2+2+2=6 | 标准完成 | 仅报告：有限模型/硬件/协议实例，非长期普遍保证 |
| [Phantom: Temporal Caching for Diffusion Models](https://arxiv.org/abs/2611.06019) | 2026-11-05 | 以changed-token重算/跨block地址累积协同dense systolic diffusion数据通路；2+2+2=6 | 标准完成 | 仅报告：有限模型/硬件/协议实例，非长期普遍保证 |
| [A Controlled Experimental Evaluation of Configuration and Cache Architecture in LLM Serving Engines](https://arxiv.org/abs/2611.05991) | 2026-11-05 | matched prefill/internalcontrol与queue增长揭示cache-serving默认配置比较的混杂；2+2+2=6 | 标准完成 | 仅报告：有限模型/硬件/协议实例，非长期普遍保证 |
| [Context--Answer Metamodels: Forecasting LLM Activations Before the First Answer Token](https://arxiv.org/abs/2611.06837) | 2026-11-05 | contextactivation预测mean-pooled answeractivation分布，提供有限预生成行为信号；2+1+2=5 | 标准完成 | 仅报告：有限模型/硬件/协议实例，非长期普遍保证 |
| [TouchéWorld tech report : Towards Online Unified Camera--Hand Exploration in Generative Worlds](https://arxiv.org/abs/2611.06061) | 2026-11-05 | 以hand/camera action channel与causalchunk边界实现在线视频后续控制；2+2+2=6 | 标准完成 | 仅报告：有限机制/经验；不采用已识别冲突数字或未成立理论保证 |
| [PEARL: Prediction Error-Adaptive Regularized Learning for Selective Forgetting under Partial Preference Drift](https://arxiv.org/abs/2611.05842) | 2026-11-05 | response selector用error方向性uncertainty重注入实现受控偏好反转后的再探索；2+2+2=6 | 深入完成 | 仅报告：有限机制/经验；不采用已识别冲突数字或未成立理论保证 |
| [Scheduling Data to Compute: Hierarchical Data Pipelining for LLM Training on AMD GPUs](https://arxiv.org/abs/2611.05751) | 2026-11-05 | HBM/LDS/layout与scaleup-out搬运分层调度，区分暴露通信region与训练全端；2+2+2=6 | 标准完成 | 仅报告：有限机制/经验；不采用已识别冲突数字或未成立理论保证 |
| [Objective-Conditioned Active Preference Learning for Multi-Objective Alignment](https://arxiv.org/abs/2611.05506) | 2026-11-05 | 将(pair,objective)作query单位按残差/梯度冲突与coverage分配偏好标注；2+2+2=6 | 标准完成 | 仅报告：有限机制/经验；不采用已识别冲突数字或未成立理论保证 |
| [Addition by Subtraction: Toward Mitigating Fragile Safety Alignment in Large Language Models](https://arxiv.org/abs/2611.06553) | 2026-11-05 | DPO中渐屏蔽既有safetyneuron再恢复，测试对原集合依赖与效用代价；2+1+2=5 | 标准完成 | 仅报告：有限机制/经验；不采用已识别冲突数字或未成立理论保证 |
| [NextGAN: Towards Simple and Scalable GAN Training for Image and Video Generation](https://arxiv.org/abs/2611.06270) | 2026-11-05 | frozen feature corridor监督critic inputgradient拟合位移，替代只点端点的GAN目标；2+2+2=6 | 标准完成 | 仅报告：有限机制/经验；不采用已识别冲突数字或未成立理论保证 |
| [Continual Classification Beyond the Kernel Regime: Harnessing the Sparsity Bias of L2 Regularization in Diagonal Linear Networks](https://arxiv.org/abs/2611.06759) | 2026-11-05 | previous-weight-centered正则可破单任务稀疏隐偏置，sign-weight替代分离保旧与norm中心；2+1+2=5 | 标准完成 | 仅报告：限定理论/协议或局部验证，不授全域训练/部署保证 |
| [Symmetry Breaking at the Edge of Stability via Central Flow Analysis](https://arxiv.org/abs/2611.06718) | 2026-11-05 | central-flow covariance引入curvature drift，限制把GF对称守恒直接当有限步EOS不变量；2+1+2=5 | 标准完成 | 仅报告：限定理论/协议或局部验证，不授全域训练/部署保证 |
| [Nowcasting Future Performance for Population Pruning in Survival-of-the-Fittest Training](https://arxiv.org/abs/2611.06512) | 2026-11-05 | 用checkpoint表示预测终值再不可逆剪枝，分开forecast误差与latewinner选择；2+1+2=5 | 标准完成 | 仅报告：限定理论/协议或局部验证，不授全域训练/部署保证 |
| [Understanding the Out-of-Distribution Generalization of Chain-of-Thought Reasoning in LLMs](https://arxiv.org/abs/2611.06438) | 2026-11-05 | 区分共享单步composition的序列误差累积与估计容量条件；2+2+2=6 | 标准完成 | 仅报告：限定理论/协议或局部验证，不授全域训练/部署保证 |
| [Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation](https://arxiv.org/abs/2611.06372) | 2026-11-05 | 预算收益受solvability prior与verifier信息限制，不默认困难题总值得加算；2+2+2=6 | 标准完成 | 仅报告：限定理论/协议或局部验证，不授全域训练/部署保证 |
| [Learning Noise Optimization for Reward Alignment in Few-Step Generative Models](https://arxiv.org/abs/2611.06255) | 2026-11-05 | learned anchor-conditioned residual transport摊销fewstep噪声控制；2+1+2=5 | 标准完成 | 仅报告：限定理论/协议或局部验证，不授全域训练/部署保证 |
| [Learning When to Think Aloud in Latent Reasoning](https://arxiv.org/abs/2611.06108) | 2026-11-05 | gating按step连接explicit anchor与latent递推，动态分配可见/连续推理接口；2+2+2=6 | 标准完成 | 仅报告：限定理论/协议或局部验证，不授全域训练/部署保证 |
| [Softmax Attention with Any Temperature in Fixed Dimension: Matching the Best Known Maximum-Inner-Product Bounds](https://arxiv.org/abs/2611.06055) | 2026-11-05 | 固定维softmax近线性复杂度与数值/维度条件决定算法结论边界；2+1+2=5 | 标准完成 | 仅报告：限定理论/协议或局部验证，不授全域训练/部署保证 |
| [SafeStart: Mitigating the Overlooked Safety Cost of Active Expert Reduction in MoE LLM Serving](https://arxiv.org/abs/2611.06147) | 2026-11-05 | 推理expert预算可保常规任务却改变拒答，位置保护与cache预算身份必须分责；3+2+2=7 | 深入完成 | 整合：MODEL-MOE [Ch21](../../../../books/part-02-model/21-moe.md) variable-k后预算/拒答段 |
| [FlyHash for LLM Agent Memory: An Empirical Validation and a New Application](https://arxiv.org/abs/2611.05791) | 2026-11-05 | 比较纠错暴露active/output bit与物理存储单位不一致；3+1+2=6 | 争议 | 暂缓：matched-bit/per-bit中心解释隔离；仅保具名表示条件测量，见§5 |
| [Attributing Agent Failures to Their History Needs an Executed Counterfactual: Toward a Reporting Standard](https://arxiv.org/abs/2611.05650) | 2026-11-05 | live/restored阴性控制与路径/分布证书区分，避免clone互同冒充因果重放；3+2+2=7 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) SimuGuard后live/restored段 |
| [Verified but Vacuous: Three Failure Surfaces of LLM-Driven Verified Code Generation](https://arxiv.org/abs/2611.05590) | 2026-11-05 | 区分verifier accept、外部spec引用与有限semantic probe，暴露证明对象与需求的接缝；3+2+2=7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 形式验证spec/intent/独立执行段 |
| [Signed, Sealed, Leaked: Trust Beyond Signature for MCP Toolchains](https://arxiv.org/abs/2611.06585) | 2026-11-05 | 来源签名/允许目的地不等该sink有权看数据，per-view fork隔离跨call状态；3+2+2=7 | 深入完成 | 仅报告：特定TCB下实现选择与受限透明性/成本，不授通用工具安全 |
| [A.S.E 2.0: Understanding How Repository Context Impacts the Security of LLM-Generated Code](https://arxiv.org/abs/2611.06294) | 2026-11-05 | repository context功能有用不等安全，分功能/可利用性并做matched-content干预；3+2+2=7 | 深入完成 | 仅报告：bounded exploit-oracle与具体context政策诊断，不授全仓库安全 |
| [Reasoning-Aware Cross-Modal Association Unlearning in Multimodal Large Reasoning Models](https://arxiv.org/abs/2611.06168) | 2026-11-05 | 把visual-keyed访问抑制与中间泄漏/虚构替代/许可text知识保留分别验；2+2+2=6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) secret-substrate/observer与跨路径保留验收 |
| [Hybrid LLM-Deterministic Pipelines for Enterprise-Scale Code Migration at Bloomberg](https://arxiv.org/abs/2611.05457) | 2026-11-05 | 分生成有效、验证负担与owner接受，避免把代码迁移merge率当模型正确性；2+1+2=5 | 标准完成 | 仅报告：有限协议/表示/负观察，不授普遍正确性或同成本优势 |
| [LIBRA: Programmatic Induction of Executable Tool Libraries](https://arxiv.org/abs/2611.05445) | 2026-11-05 | sandbox执行输入来源/状态试验构bounded dependency edge扩展tool检索；2+2+2=6 | 标准完成 | 仅报告：有限协议/表示/负观察，不授普遍正确性或同成本优势 |
| [The Behavioral Rate of Fine-Tuning: Compression as a Measure of Useful Information](https://arxiv.org/abs/2611.06598) | 2026-11-05 | 固定receiver下按reload后heldout行为留存测adapter rate，不用weight RMSE替代；2+2+2=6 | 标准完成 | 仅报告：有限协议/表示/负观察，不授普遍正确性或同成本优势 |
| [EvoOPD: Evolving Privileged Information Strategies for Black-Box On-Policy Distillation](https://arxiv.org/abs/2611.06542) | 2026-11-05 | current student用privileged feedback定位原错误token，限制辅助训练信号与策略搜索预算；2+2+2=6 | 标准完成 | 仅报告：有限协议/表示/负观察，不授普遍正确性或同成本优势 |
| [The Alignment Tax Is Graded: Task-Selective Capability Loss Under Length-Normalized DPO with SFT Retention](https://arxiv.org/abs/2611.06476) | 2026-11-05 | 以新八seed/RPO协议分semantic与format，保task-dependent alignment-tax与严格等效失败；2+1+2=5 | 标准完成 | 仅报告：有限协议/表示/负观察，不授普遍正确性或同成本优势 |
| [On the Generalization Limitation of On-Policy Distillation for Post-RL Consolidation](https://arxiv.org/abs/2611.05609) | 2026-11-05 | 把OPD近域模仿、外推和多teacher组合分开验，数据覆盖/预算归属保留；2+2+2=6 | 标准完成 | 仅报告：有限协议/表示/负观察，不授普遍正确性或同成本优势 |
| [Catastrophic Overfitting is Weight Drift the Training Loss Cannot See](https://arxiv.org/abs/2611.06082) | 2026-11-05 | single-step训练loss可漏多步robustness崩溃，独立PGD验证触发EMA回退；2+1+2=5 | 标准完成 | 仅报告：有限机制/反侧与假设，不授普遍保证 |
| [Reward Budgeting Reduces Premature Convergence in Reinforcement Learning for LLM Reasoning](https://arxiv.org/abs/2611.05942) | 2026-11-05 | 以组内positive reward gaps重分固定总额，区分隐含sharpness与entropy解释；2+1+2=5 | 标准完成 | 仅报告：有限机制/反侧与假设，不授普遍保证 |
| [Pathwise-Budgeted LLM Routing: Online Allocation with K-Bit Tail-Cost Learning](https://arxiv.org/abs/2611.05835) | 2026-11-05 | 后付费call下用Kbit quantilecost与动态shadow penalty分配路由/重试；2+2+2=6 | 标准完成 | 仅报告：有限机制/反侧与假设，不授普遍保证 |
| [Give the Drafter a Second Chance to Guess: Parallel Reconsideration for Speculative Decoding](https://arxiv.org/abs/2611.05724) | 2026-11-05 | 为drafter困难位置分配并行extra-pass reconsider pool，保target验证；2+1+2=5 | 标准完成 | 仅报告：有限机制/反侧与假设，不授普遍保证 |
| [When Are Two SAE Latents the Same Feature?](https://arxiv.org/abs/2611.05655) | 2026-11-05 | energyweighted OT统一SAE整体cost/latent对应，并按document联合bootstrap；2+1+2=5 | 标准完成 | 仅报告：有限机制/反侧与假设，不授普遍保证 |
| [C-GRPO: Conformal Group Relative Policy Optimization](https://arxiv.org/abs/2611.05591) | 2026-11-05 | adaptive rollout group与周期重校准有有限工程增量，但中心coverage/单调停止保证冲突；2+2+2=6 | 争议 | 暂缓：中心coverage/monotonic保证隔离，见§5 |
| [Visual Token Routing: Learning to keep tokens that matter](https://arxiv.org/abs/2611.06854) | 2026-11-05 | current/previous region jointtoken router以action监督取舍时间冗余与任务保真；2+2+2=6 | 标准完成 | 仅报告：有限机制/反侧与假设，不授普遍保证 |
| [Same Layout, Different Count: What Number Words Do Past Ten in Text-to-Image Models](https://arxiv.org/abs/2611.06840) | 2026-11-05 | same-noise改数词的方向/幅度/ties分测，区分计数不准与完全不响应条件；2+1+2=5 | 标准完成 | 仅报告：有限机制/反侧与假设，不授普遍保证 |
| [When File Ingestion Misleads Language Models: Measuring and Mitigating Divergences in Office Documents](https://arxiv.org/abs/2611.05806) | 2026-11-05 | Office默认人类视图与extractor输入可不同，无命令式注入也可改任务证据；3+2+2=7 | 深入完成 | 整合：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) Framing后view/ingestion信任转换 |
| [Do unlearning algorithms learn the right features?](https://arxiv.org/abs/2611.06681) | 2026-11-05 | 快照输出匹配不保head适配后等价，表示差的隐蔽方向可被更新暴露；2+2+2=6 | 深入完成 | 仅报告：有限条件/实现或诊断，不授未测普遍保证 |
| [Fingerprinting the Dispatchers behind Distributed Model Extraction](https://arxiv.org/abs/2611.06661) | 2026-11-05 | arrival/completion timing可关联dispatcher，但有分布不可辨识与账号误报边界；2+1+2=5 | 标准完成 | 仅报告：有限条件/实现或诊断，不授未测普遍保证 |
| [Enforcing Accountable Disclosure in Confidential AI](https://arxiv.org/abs/2611.05971) | 2026-11-05 | 外发前exact payload/recipient/reason先ledger commit，区分可审披露与批准/不披露；2+2+2=6 | 深入完成 | 仅报告：有限条件/实现或诊断，不授未测普遍保证 |
| [Airlock: Bounding the Multi-Agent Blast Radius via Selective Online Containment](https://arxiv.org/abs/2611.06727) | 2026-11-05 | 取消污染源不回收已传播影响，垂直权限与consumption DAG须先fenced收敛再精简；3+2+2=7 | 深入完成 | 仅报告：有限条件/实现或诊断，不授未测普遍保证 |
| [From Pixels to Actions - Towards Native Vision-Language-Action Policies](https://arxiv.org/abs/2611.06918) | 2026-11-05 | native VL多层prefix KV供actionexpert，比较固定视觉endpoint与多深度readout；2+2+2=6 | 标准完成 | 仅报告：有限条件/实现或诊断，不授未测普遍保证 |
| [Motion-guided Contrastive Regularization For Latent World Models](https://arxiv.org/abs/2611.06901) | 2026-11-05 | JEPA分布非collapse不保动态控制充分，sameepisode motioncontrast抑静态背景捷径；2+2+2=6 | 标准完成 | 仅报告：有限条件/实现或诊断，不授未测普遍保证 |
| [Where to Connect? Boosting MLLMs via Dynamic Gated Pathways across ALL ViT and LLM Layers](https://arxiv.org/abs/2611.06844) | 2026-11-05 | 按LLM层和glimpse状态加权ViT层patch，改变固定跨层视觉融合；2+1+2=5 | 标准完成 | 仅报告：有限条件/实现或诊断，不授未测普遍保证 |
| [Context-Aware Autoregressive Image Generation for Emerging Reasoning Properties](https://arxiv.org/abs/2611.06838) | 2026-11-05 | 生成候选后context-aware选择下一commit位置，显式分离顺序与多步预算；2+1+2=5 | 标准完成 | 仅报告：有限条件/实现或诊断，不授未测普遍保证 |
| [Open-HumanScale: An Open Recipe for Scaling Human and Robot Experience for Embodied Foundation Models](https://arxiv.org/abs/2611.06817) | 2026-11-05 | 人体视频几何对齐、混合配比与goal条件分开测，限制scale外推与checkpoint选择；2+2+2=6 | 标准完成 | 仅报告：有限条件/实现或诊断，不授未测普遍保证 |
| [VA-TDM: A Unified View for Improving Few-Step Diffusion Models by Velocity Adversarial Distillation](https://arxiv.org/abs/2611.06796) | 2026-11-05 | 按真实studenttransition定义online velocity/moment目标，区分精确场匹配与实践critic训练；2+2+2=6 | 标准完成 | 仅报告：有限条件/实现或诊断，不授未测普遍保证 |
| [Verifier-Guided Self-Consistency: Test-Time Reasoning with Imperfect Generators and Verifiers](https://arxiv.org/abs/2611.06606) | 2026-11-05 | step correctness与continuation信号联合随机resampling，再独立轨迹投票；2+1+2=5 | 标准完成 | 仅报告：限定实验/数据路径，保资源与反侧，不授普遍保证 |
| [TailSteer: Trajectory-Tail Steering for Drift-Resistant Multi-turn Image Editing](https://arxiv.org/abs/2611.06741) | 2026-11-05 | earlybase flow约束与tail onpolicy correction折中多turn编辑保留/执行；2+1+2=5 | 标准完成 | 仅报告：限定实验/数据路径，保资源与反侧，不授普遍保证 |
| [EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL](https://arxiv.org/abs/2611.06518) | 2026-11-05 | 有效性/当前gate与跨run冻结memory乘子分层分配reward信任；2+2+2=6 | 标准完成 | 仅报告：限定实验/数据路径，保资源与反侧，不授普遍保证 |
| [Detecting Silent Action-Interface Mismatch with Calibrated Relational World Models](https://arxiv.org/abs/2611.06653) | 2026-11-05 | 离线action关系不一致诊断分检测、闭词表归因和可执行repair；2+1+2=5 | 标准完成 | 仅报告：限定实验/数据路径，保资源与反侧，不授普遍保证 |
| [MKD2World: A Typed Spatial MarkDown World Model For Web Agents](https://arxiv.org/abs/2611.06544) | 2026-11-05 | typed GUI重建与actionconditioned次态分训，当前state反例避免预测停滞；2+2+2=6 | 标准完成 | 仅报告：限定实验/数据路径，保资源与反侧，不授普遍保证 |
| [Entropogram-guided Visual Realignment Decoding: Capturing the Rhythm of Multimodal Reasoning](https://arxiv.org/abs/2611.06415) | 2026-11-05 | entropy轨迹启发式触发原视觉feature重注入，需另验最终答/grounding/格式；2+1+2=5 | 标准完成 | 仅报告：限定实验/数据路径，保资源与反侧，不授普遍保证 |
| [NanoKV: High-Ratio KV Cache Compression for Autoregressive Video Generation](https://arxiv.org/abs/2611.06377) | 2026-11-05 | KV存储压缩、全维重建与低维attention读取分开预算并保角色拟合；2+2+2=6 | 标准完成 | 仅报告：限定实验/数据路径，保资源与反侧，不授普遍保证 |
| [RDT-3D: Resolution-Decoupled Training for High-Fidelity 3D Geometry Generation](https://arxiv.org/abs/2611.06141) | 2026-11-05 | 3D conditioning坐标精度与geometrytarget精度解耦，匹配部署coarse近似；2+1+2=5 | 标准完成 | 仅报告：限定实验/数据路径，保资源与反侧，不授普遍保证 |
| [ReactWorld: Structuring Interaction Responses for Embodied Video Generation](https://arxiv.org/abs/2611.06120) | 2026-11-05 | 局部response heads须通过可消融feature/temporalfeedback进入视频生成；2+2+2=6 | 标准完成 | 仅报告：限定实验/数据路径，保资源与反侧，不授普遍保证 |
| [Grounding in the Dark: Text-Only Training for Zero-Shot Video Temporal Localization](https://arxiv.org/abs/2611.06149) | 2026-11-05 | 检索共享空间不保embedding可被下游decoder互换，textneighborhood仅局部桥接；2+1+2=5 | 标准完成 | 仅报告：限定实验/数据路径，保资源与反侧，不授普遍保证 |
| [SleuthVLM: Do We Really Need Audio-in-Video for Omni Video Understanding?](https://arxiv.org/abs/2611.06083) | 2026-11-05 | timestamped ASR文本索引配VLM主动查窗/帧，分信息与工具搜索预算；2+1+2=5 | 标准完成 | 仅报告：有限替代/测量与相应代价，不授普遍/实物保证 |
| [RouTex: Multi-reference 3D Texture Generation by Reprogramming Rotary Position Encoding](https://arxiv.org/abs/2611.06070) | 2026-11-05 | RoPE semantic地址与spatial坐标联合reference寻址，local/global attention去重；2+1+2=5 | 标准完成 | 仅报告：有限替代/测量与相应代价，不授普遍/实物保证 |
| [RI-Prune: Relation and Information Aware Visual Token Pruning for Multi-Image Vision-Language Models](https://arxiv.org/abs/2611.06047) | 2026-11-05 | query/relation/图内代表性平衡多图token预算，检验attention非重要性真值；2+1+2=5 | 标准完成 | 仅报告：有限替代/测量与相应代价，不授普遍/实物保证 |
| [DecoupAttn: Decoupled Sparse Attention for Training-Free Acceleration of Video Diffusion](https://arxiv.org/abs/2611.05917) | 2026-11-05 | fixed exact位置预算与所有key的semantic误差补偿分离，后续动态重assign；2+2+2=6 | 标准完成 | 仅报告：有限替代/测量与相应代价，不授普遍/实物保证 |
| [Decompose the Distillation: Interpretable Single-Pass Guidance for Diffusion Models](https://arxiv.org/abs/2611.05755) | 2026-11-05 | 单backbone pass保base velocity与guidance双读出，postpass scale接口显式可控；2+2+2=6 | 标准完成 | 仅报告：有限替代/测量与相应代价，不授普遍/实物保证 |
| [NitroFusion2: Bringing Adversarial Loss to the Text Stream of Multimodal Diffusion Transformers](https://arxiv.org/abs/2611.05648) | 2026-11-05 | 已消费image的MMDiT textstream可作aspect-conditioned critic，不是静态文本判图；2+2+2=6 | 标准完成 | 仅报告：有限替代/测量与相应代价，不授普遍/实物保证 |
| [From Tokens to Trajectories: Parameter-Efficient Continuous Adaptation of Unified Multimodal Models](https://arxiv.org/abs/2611.05451) | 2026-11-05 | 连续latent接口与LoRA/teacher双目标将离散UMM接到flow生成；2+2+2=6 | 标准完成 | 仅报告：有限替代/测量与相应代价，不授普遍/实物保证 |
| [Beyond Infraction Scores: Failure-Boundary Profiles for Closed-Loop Evaluation of Driving and Robot Navigation Agents](https://arxiv.org/abs/2611.06453) | 2026-11-05 | 将应不应commit与能否clean通过拆两曲线，暴露乘法DrivingScore冒险激励；2+1+2=5 | 标准完成 | 仅报告：有限替代/测量与相应代价，不授普遍/实物保证 |
| [Time-to-Goal: Learned Temporal Metrics for Long-Horizon Planning with JEPA World Models](https://arxiv.org/abs/2611.05847) | 2026-11-05 | 冻结worldmodel单训temporal goalcost，区分representation与planner objective；2+1+2=5 | 标准完成 | 仅报告：有限替代/测量与相应代价，不授普遍/实物保证 |
| [Reinforcement Learning Enables Scaling Generalist Robot Policy Improvement](https://arxiv.org/abs/2611.06905) | 2026-11-05 | 分policy adaptation、critic refinement与extraction，核多task在线改进的任务/资源轴；2+2+2=6 | 标准完成 | 仅报告：有限替代/测量与相应代价，不授普遍/实物保证 |
| [Perceptive Humanoid Motion from Simulation](https://arxiv.org/abs/2611.06908) | 2026-11-05 | 程序化motion/render数据与分层semantic/kinematic/physical接口分责，链间状态另验；2+1+2=5 | 标准完成 | 仅报告：受限机制/评价与代价，非通用策略或物理安全证书 |
| [Rethinking Self-Repair in Code-as-Policy Agents: What Drives Retry Success?](https://arxiv.org/abs/2611.06863) | 2026-11-05 | 同失败/同retry预算分resampling、可复用guidance与failure-specific反馈；2+1+2=5 | 标准完成 | 仅报告：受限机制/评价与代价，非通用策略或物理安全证书 |
| [Where Is VLA Inference Time Spent? Bottlenecks and Optimization Interactions Across GPUs](https://arxiv.org/abs/2611.06710) | 2026-11-05 | VLA优化栈改变stage/shape瓶颈，独立倍率与资源池必须重测；2+2+2=6 | 标准完成 | 仅报告：受限机制/评价与代价，非通用策略或物理安全证书 |
| [Which Physical Tactile Cues Matter for Contact-Rich Imitation Learning? A Controlled Real-Robot Study](https://arxiv.org/abs/2611.06673) | 2026-11-05 | 同tactile stream按RGB/normal-depth/markerflow分线索与处理前端验接触信息；2+1+2=5 | 标准完成 | 仅报告：受限机制/评价与代价，非通用策略或物理安全证书 |
| [Compounding Physical RSI: Turning Execution Failure into Inherited Capability](https://arxiv.org/abs/2611.06654) | 2026-11-05 | stage失败→合格experience→待评candidate→promotion分开，诊断失败不直接当target；2+2+2=6 | 标准完成 | 仅报告：受限机制/评价与代价，非通用策略或物理安全证书 |
| [Robocasa-Mem: Benchmarking Environment and Process Memory in Long-Horizon Mobile Manipulation](https://arxiv.org/abs/2611.06475) | 2026-11-05 | 后续正确动作依赖实际先前交互，长horizon与memory需求分开评价；2+1+2=5 | 标准完成 | 仅报告：受限机制/评价与代价，非通用策略或物理安全证书 |
| [$A^3$-VLA: Automatic Perception-Guided Attention Alignment for Robot Manipulation](https://arxiv.org/abs/2611.06447) | 2026-11-05 | 训练期可追溯伪region/attention与contrastive监督补actionloss，推断免新模块不免标注费；2+1+2=5 | 标准完成 | 仅报告：受限机制/评价与代价，非通用策略或物理安全证书 |
| [RACE: Calibrated Cumulative Scoring for Rollout-Free Robot Policy Checkpoint Selection](https://arxiv.org/abs/2611.05838) | 2026-11-05 | state-relative容差与runningproduct去权改善相对checkpoint proxy，非recoverability概率；2+1+2=5 | 标准完成 | 仅报告：受限机制/评价与代价，非通用策略或物理安全证书 |
| [ELA: End-to-End Latent Action Policy Learning from Video Demonstrations](https://arxiv.org/abs/2611.05571) | 2026-11-05 | latent action须同时可被当前obs策略学习且可解码，不只video reconstruction；2+1+2=5 | 标准完成 | 仅报告：受限机制/评价与代价，非通用策略或物理安全证书 |

## 4. 证据与知识整合

### [SpecCompact: Accelerating LLM Agent Context Compaction with Slot-Parallel Semantic Speculative Verification](https://arxiv.org/abs/2611.06876)

exact-v1§3–4/6：每slot内部有序prefix、拒收repair后丢stale draftbuffer，semantic验行不保持target token分布。RTX PRO6000的Gemma4/BF16单卡或Qwen3.5/FP8双卡，另加drafter卡；latency matched20输入与完整task评价分开。Gemma任务下降，Qwenτ3相对OpenClaw还更慢；优化后的latency版未重跑完整任务，combined消融不隔离各优化因果。只采用可核执行机制和这种取舍，不授无损或同成本加速。[详细证据及独核入口](../_sources/daily-20261106/RESEARCH.md#261106876-speccompact--标准)。

### [Accelerating Long-Context Decoding in Large-Scale Hybrid LLMs Without Retraining](https://arxiv.org/abs/2611.06133)

exact-v1§3–5：每KV head按query相关性选32token pages，配256prefix/window，默认32token刷新。Prefill不改、全KV仍驻留；短context可能更慢、部分大dense模型收益小。3pp是作者质量容差而非等效检验；NSGA-II与cost测量的GPU-hour、强R32均匀对照均保留。synthetic128prompt→最长256k输出的吞吐与21长任务质量分开，不把后者改写成所有实际负载保真。[详细证据](../_sources/daily-20261106/RESEARCH.md#261106133-hybrid-sparse-decode--标准)。

### [vExpert: Virtualizing Expert Storage for Adaptive Load Balancing in Distributed MoE Inference](https://arxiv.org/abs/2611.06057)

exact-v1§3–5：完整host专家池、HBM slots与group预算配coordinator/worker IPC，消除的是特定DRAM/注册和静态placement约束。8node×8H100、DeepSeekV3.1的合成负载漂移相对SGLang多基线支持有限收益；balance55%不等端到端吞吐，小batch固定H2D成本更显著。模型/硬件参数须校准；input/output长度、precision、SLO在所用主setup未明确，Not Disclosed。[详细证据](../_sources/daily-20261106/RESEARCH.md#261106057-vexpert--标准)。

### [D3D: Decoupled Diffusion Drafting for Asynchronous Speculative Decoding](https://arxiv.org/abs/2611.06425)

exact-v1§3–4：packed分支只有完整verified-prefix含target新token匹配才复用，miss须同步重draft；更多coverage提高hit也可能降速。目标验证仍需正确proposal/rejection-sampling实现，不能由独立drafter/mean acceptance推出joint精确。greedy/nonthinking、Transformers、Qwen3 8B/32B；异步两H800与部分同步单H800基线不是资源同等比较，concurrency增大相对收益下降。[详细证据](../_sources/daily-20261106/RESEARCH.md#261106425-d3d--标准)。

### [flash-comm: Self-Synchronizing Collective Communication for LLM Decoding](https://arxiv.org/abs/2611.06634)

exact-v1§3/5/6：sentinel精确pattern会被canonical quiet NaN替换，不能称任意payload逐bit不变；sequence16B仅半payload、双流量，slotrotation仍依赖各rank同collective sequence。固定rank-fold或singleowner保证本次参与者一致，不保证和旧backend/跨平台数值同一。八B300上collective相对custom AR v2的median降幅28.8%不等DeepSeek-V4-Flash-0731并发16–512的TPOT1.7–6.8%；小message有退步。仅2/4/8GPU单NVLink/NVSwitch域、Hopper/Blackwell、bf16/fp32/16Balignment；长度/精度/尾SLO未披露部分Not Disclosed，不授跨node。[详细证据](../_sources/daily-20261106/RESEARCH.md#261106634-flash-comm--标准)。

### [When Do Summaries Become Instructions? Unsupported Policy in LLM Agents' Self-Written Handoff Summaries](https://arxiv.org/abs/2611.06545)

原6分按具名安全反证深入受影响§3–6。rule-flagged recall未知，两同模型AI读者不是真值；syntheticledger完整且successor缺原request。restriction预注册p=.58、F4p=.11均不显著；F2p=.027对模板、cluster/多重检验脆弱；authorization24→7/120是事后合并，后续17→11/48不显著。oracle加入真值、fullhistory改变长度、neutral也删其他内容，补救甚至可增加违例。只支持有限负观察；F5/F6不能证明真实未知权限下‘只按明示审批’安全。Ch75信任表明确generatedmemory不授权，policy carriage/actionboundary与pairedstate/sidechannel已有具体承载，不新增同义论证。[详细证据](../_sources/daily-20261106/RESEARCH.md#261106545-handoff-policy--深入受影响安全域原6分不改)。

### [LibriSpeech-Real-QA: A Benchmark for Streaming Question Answering](https://arxiv.org/abs/2611.06496)

root作为非报告作者首次必要读取§2.3/3/4：native多turn仅输入当前新audiochunk，用SPEAK/SILENCE决策，四loss桶按决策类型均权避免always-silent。onset是chunk边界决策时刻，非端到端walltime；mean delay只计hits，F1仍含miss/FA，fuzzy规则和延后chunk影响评价。Offline全音频+timestamp与causalstream不同协议，counting仍Offline更强；商业API等turn结束现象不作受控provider latency比较。以有限接口/建模结论仅报告，不再另读全文或授SLO。

### [ERNIE 5.5 Flash Base](https://ernie.baidu.com/release/ernie-5-5-flash-base/)

官方技术正文与HF config/card pin `028544b2ffceea189b2d8768ed2b9d09b06f2343`。37HCA/6MLA是43backbone层，末尾draft配置不是第44层；HCA128token压缩与MLA-DSAtop-k分别处理预算/访问，不能称保所有历史信息。多router与ECHO末层共享有公开设计/配置支持，但未披足以重建的全部实现/消融，最终多家base榜分不能隔离组件效果，长任务亦有反退。kernel上限不作全模型加速，1M是微调/推理支持而非1M预训练实测。[完整标准证据](../_sources/daily-20261106/ORG_CHINA.md#k1--ernie-55-flash-base)。

### [From Personal Agent to Agent Team: BYOB Table Protocol v0.1](https://agent.minimax.io/docs/techblog/byob-agent-table)

博客Nov05事件，不声称repo创建/commit时即全球公开；SPEC pin `f230386ba0e405f2470d4f42863df3a5c0399297`。append-only ledger/seq与SSEwake-up分离；tableclosed不等taskverified，reported需非executor独核。autoapprove必须来自owner签名capabilitycard，v0.1单proposal只容一个owner的effects，A2A/federation尚未实现。演示runner持ownerkey代签，不是真多owner独立审批；缓存未测优，设计意图不构成恶意bot泄漏防护证据。[完整标准证据](../_sources/daily-20261106/ORG_CHINA.md#k2--byob-table-protocol-v01)。

### [Before You Continue: Evaluating Time-Sensitive Safety Awareness in Conversational Assistants](https://arxiv.org/abs/2611.06839)

分开测算出elapsed time与真正消费行动约束。同场景配对中算对仍未catch；synthetic英文/单回复、provider默认采样及judge限制，不外推真实产品危险率。 采用exact-v1的具体方法、评价与直接限制；首次必要与独立审阅由非报告作者west完成，未运行artifact/复现，作者复用其限定结果。精确§、数据/模型/预算与未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [LooM: Loop-Invariant Memory for Causal Encoder-Decoder Language Models](https://arxiv.org/abs/2611.06835)

publish-once KV使额外循环深度主要付compute而非新增persistent cache。204M/5B tokens/单seed且训练compute未匹配；cache大小不随loop增但值依路径，H800 batch1 reference decode更慢，不授等FLOP优越。 采用exact-v1的具体方法、评价与直接限制；首次必要与独立审阅由非报告作者west完成，未运行artifact/复现，作者复用其限定结果。精确§、数据/模型/预算与未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [LLMs Don't Know What They Know: Benchmarking Temporal Self-Knowledge for Financial Backtesting](https://arxiv.org/abs/2611.06808)

同candidate的self-knowledge与实际事实命中分离，as-of prompt不证leak-free。Knows/Says分母不同、rolling boundary非精确训练cutoff；单次MCQ命中亦非memorizaton证明。 采用exact-v1的具体方法、评价与直接限制；首次必要与独立审阅由非报告作者west完成，未运行artifact/复现，作者复用其限定结果。精确§、数据/模型/预算与未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Ranking Agreement Does Not Reveal Paragraph-Edit Agreement in Two Released Paper Acceptance Predictors](https://arxiv.org/abs/2611.06789)

原对象rank correlation不能担保对paragraph edits的排序代理。bf16舍入反侧经posthoc fp32仍近零；语义筛选不保证全保真、未显著不当等价，不外推全部judge。 采用exact-v1的具体方法、评价与直接限制；首次必要与独立审阅由非报告作者west完成，未运行artifact/复现，作者复用其限定结果。精确§、数据/模型/预算与未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [ArcRAG: Agentic Compositional Retrieval over Knowledge Graphs](https://arxiv.org/abs/2611.06481)

query-local graph interface把retrieval harness与构图命名解耦。typed/openKG同配置可运行却质量有降，explorer增加calls；外部backbone/协议不同不构成受控SOTA或同成本优越。 采用exact-v1的具体方法、评价与直接限制；首次必要与独立审阅由非报告作者west完成，未运行artifact/复现，作者复用其限定结果。精确§、数据/模型/预算与未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [EvoGuard: Mitigating Degradation in Online Skill Evolution](https://arxiv.org/abs/2611.06444)

用离线empirical utility训练pairwise门控，缓解在线skill rewrite退化。每benchmark另训selector、同model family迁移；private test离线非免费，局部family仍反败，不保单调改进。 采用exact-v1的具体方法、评价与直接限制；首次必要与独立审阅由非报告作者west完成，未运行artifact/复现，作者复用其限定结果。精确§、数据/模型/预算与未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Ruby-OPD: Enhancing Pronunciation Controllability and Accuracy for Flow-Matching Text-to-Speech via On-Policy Distillation](https://arxiv.org/abs/2611.06403)

Ruby保orthography/phonetics双信息，跨条件on-policy velocity蒸馏。新增text-only OPD仍interleave20%既有paired speech；部分speaker/句CER退步，未隔离所有数据/compute因素。 采用exact-v1的具体方法、评价与直接限制；首次必要与独立审阅由非报告作者west完成，未运行artifact/复现，作者复用其限定结果。精确§、数据/模型/预算与未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Where Should a KV-Cache Repair Budget Go? Distractor Structure and Contextual Compatibility in Non-Prefix Reuse](https://arxiv.org/abs/2611.06397)

non-prefix KV repair应测当前上下文compatibility，而非只逼近full-prefill KV。Q*的full accuracy1由构造；小budget target repair在部分任务更好，LoCoMo不显著/有反败，tokenbudget不是latencybudget。 采用exact-v1的具体方法、评价与直接限制；首次必要与独立审阅由非报告作者west完成，未运行artifact/复现，作者复用其限定结果。精确§、数据/模型/预算与未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Presentation Sensitivity in Typed Decision Models for Subjective Text Evaluation](https://arxiv.org/abs/2611.06384)

typed judge的repeatability、presentation robustness和human validity分别评价。同文本呈现干预可改决策，高重复稳定不保不偏；rubric score level改变可伴rank近稳，不能混同阈值与排序。 采用exact-v1的具体方法、评价与直接限制；首次必要与独立审阅由非报告作者west完成，未运行artifact/复现，作者复用其限定结果。精确§、数据/模型/预算与未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。


### [On Turn-Level Best-of-N Sampling for Scaling LLM Agents](https://arxiv.org/abs/2611.06868)

现成selector对每turn N个动作候选做listwise选择，未选候选不执行。89终端任务/4trials/更强selector局部有效，N不单调；少turn伴最高8.7倍总outputtokens，不能说省钱/低时延。 采用exact-v1；非报告作者china完成首次必要与独立证据判断，作者复用其限定结果，未复现。精确§、模型/数据/资源与不采用的强主张见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [CompressionBench: How can your coding agents compress LLMs?](https://arxiv.org/abs/2611.06858)

局部压缩误差、完整模型likelihood、生成能力与可执行交付分层验收。storage含persistent模型而不含KV/tmp；PPL不含speed，batch1decode排除prefill/TTFT，部分BF16基线多GPU，质量好仍可更慢。 采用exact-v1；非报告作者china完成首次必要与独立证据判断，作者复用其限定结果，未复现。精确§、模型/数据/资源与不采用的强主张见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [ServerBench: How can your coding agents design specialized LLM serving systems?](https://arxiv.org/abs/2611.06841)

serving自动设计同时选择实现和session concurrency，stateful replay按SLO验收。$/美元是固定token估价/卡费而非利润；4.87倍包含load选择，不是同concurrency engine加速。自然EOS独立probe，短窗口/branchseed可显著改分。 采用exact-v1；非报告作者china完成首次必要与独立证据判断，作者复用其限定结果，未复现。精确§、模型/数据/资源与不采用的强主张见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Rules, Traces and Routing Statistics: Training and Calibration Data for Open Models on ARC-AGI-2](https://arxiv.org/abs/2611.06827)

有限deadline下拆开训练数据、thinkingcap/同request程序检查与KV可并发预算。剪expert主要释放KV使更多请求驻留，matched请求step未明显更快；RFT未检测出显著差不证明等效，最佳单draw不证明数据因果或典型性能。采用exact-v1；非报告作者china完成首次必要与独立证据判断，作者复用其限定结果，未复现。精确§、模型/数据/资源与不采用的强主张见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Task-Efficient Agent Evaluation Using Cached Traces](https://arxiv.org/abs/2611.06803)

structured trace表示削弱system identity噪声，与reference几何/IRT混合估分。依赖大量有分reference；少reference或head-to-head时IRT可更优，省费图忽略summary/rubric费用，不把一个测量task当完整验收。 采用exact-v1；非报告作者china完成首次必要与独立证据判断，作者复用其限定结果，未复现。精确§、模型/数据/资源与不采用的强主张见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Where Search Agents Go Off the Rails: Graph-Grounded Step-Level Verification](https://arxiv.org/abs/2611.06662)

按requirements/evidence/reasoning分别对齐claim，区分需求覆盖、证据支撑与推理消费。仍需LLM抽图并有precision/latency代价；ReAct在两QA集下降，online feedback依harness格式，非图验证普效。 采用exact-v1；非报告作者china完成首次必要与独立证据判断，作者复用其限定结果，未复现。精确§、模型/数据/资源与不采用的强主张见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Interactive World Simulation with Cosmos for Physical AI](https://arxiv.org/abs/2611.06627)

streaming world generator需要chunk因果可见性、clean-KV refresh提交和响应时延边界。限定读共享机制/Bimanual而非119页全审；steady FPS与control-to-observation delay分开，recorded controls不证closed-loop policy utility。 采用exact-v1；非报告作者china完成首次必要与独立证据判断，作者复用其限定结果，未复现。精确§、模型/数据/资源与不采用的强主张见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Using Experience Twice: Dynamic Process Rubrics for Privileged Token-Level Credit Assignment](https://arxiv.org/abs/2611.06543)

同on-policy轨迹生成rubric并以outcome对齐选择，用有无privileged rubric的logprob差塑token credit。bundle相关性不证真实因果credit；环境交互预算相同不等同GPU/API/walltime，另有verifier和pairedforward成本。 采用exact-v1；非报告作者china完成首次必要与独立证据判断，作者复用其限定结果，未复现。精确§、模型/数据/资源与不采用的强主张见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Tools Need Not Speak in Text: Latent Context Compression for Agents](https://arxiv.org/abs/2611.06500)

工具观察编码成latent，以full/compressed next-action KL加CE训练，非原文重建。目标访问embedding接口且需适配；compressor可额外占GPU，只测websearch，不证明同卡成本净收益或跨工具无损。 采用exact-v1；非报告作者china完成首次必要与独立证据判断，作者复用其限定结果，未复现。精确§、模型/数据/资源与不采用的强主张见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [SUMONE: A Simple and Efficient Summarizer for Plug-and-Play Agent Memory](https://arxiv.org/abs/2611.06445)

masked reconstruction加长度惩罚训练独立轻量summarizer，不依赖下游执行监督。与FullHistory两任务均掉0.04score；SWE总费表/摘要与§4.2比例冲突，只采用定性降费，不选一边冒统一数字，Codex有持平反侧。 采用exact-v1；非报告作者china完成首次必要与独立证据判断，作者复用其限定结果，未复现。精确§、模型/数据/资源与不采用的强主张见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。


### [CRESiST: Self-Enhancing Explorative Policy Learning for Simultaneous Speech Translation](https://arxiv.org/abs/2611.06501)

在训练时探索/验证read-write轨迹，再蒸馏Actor的interleaving时机。global acoustic Refiner只训练、推理不用；指标为quality/LAAL/LongYAAL，非runtime测量，不是服务SLO；同trainingsteps不等全FLOP，offline有退步。 exact-v1首次必要与独立证据由west完成，作者复用其限定结果，未核实现/复现。精确§、评价协议/配置及未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Training-Free Character-Length Control in Summarization with Diffusion Language Models](https://arxiv.org/abs/2611.06371)

diffusion过程按期望character length插删未commit的mask buffer。目标exact不保证每输出精确命中，报告的是MAE/within10；需validation择阈，长输入更慢，人评小样本不证无质量损失。 exact-v1首次必要与独立证据由west完成，作者复用其限定结果，未核实现/复现。精确§、评价协议/配置及未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Zuse: A Decision Model for European Languages](https://arxiv.org/abs/2611.06238)

decision model的calibration按task/source分层，语言reach受base与数据共同约束。suite参与开发，auto@5是同测试样本选阈的upperbound，迁移可超错误预算；训练细节未全披露，不授欧洲SOTA/风险SLO。 exact-v1首次必要与独立证据由west完成，作者复用其限定结果，未核实现/复现。精确§、评价协议/配置及未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Editing Large Language Models with Geometry-Aware Regularization](https://arxiv.org/abs/2611.06185)

按FFN激活几何与edit难度分配保护强度。主子空间是建模解释非全部事实owner；定理仅single-edit线性FFN扰动，旧locality仍退，预采hidden/分解成本不在简化inverse复杂度中。 exact-v1首次必要与独立证据由west完成，作者复用其限定结果，未核实现/复现。精确§、评价协议/配置及未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Adapting Qwen3 to Tajik from 0.6B to 8B: Lower Text Loss Did Not Mean Better Understanding](https://arxiv.org/abs/2611.06062)

适配NLL下降、reading理解与旧能力保留分别验收。Tajik轻LoRA不提升理解有负证据，但heavy配方多因素并变/letterbias/未核overlap，不推size或CPT单因果；残缺量化artifact只采作者披露。 exact-v1首次必要与独立证据由west完成，作者复用其限定结果，未核实现/复现。精确§、评价协议/配置及未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Confucius4-R2T2: A Stable-Prefix Streaming ASR Model for Real Real-Time Transcription](https://arxiv.org/abs/2611.06043)

离线Longest Stable Prefix标签与推理commit边界使ASR append-only输出。不回滚不等转写永不错；global未来只制label，lag在audio timeline，排除compute/queue/network，未实测runtime跟得上；缓存/近期text仍会重算。 exact-v1首次必要与独立证据由west完成，作者复用其限定结果，未核实现/复现。精确§、评价协议/配置及未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Holistic Parallel Supervision for Expressive Speech to Speech Translation](https://arxiv.org/abs/2611.06010)

对content/prosody/timing/speaker分别构造paired speech监督。VC只改English source、原人声作target；跨CVSS-T比较仍有domain/data混杂，same-pair RawDub较好隔离VC作用，个别指标退、人评只10utterance/9listeners，不授普遍多语/实时收益。 exact-v1首次必要与独立证据由west完成，作者复用其限定结果，未核实现/复现。精确§、评价协议/配置及未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Familiar letters, not related languages, let unseen languages into a shared space of meaning](https://arxiv.org/abs/2611.06006)

tokenizer-free输入仍有script可迁移边界，近亲语言并非充分条件。205M视觉句embedding的Lao/Santali局部对照，150k与额外1M预算分开；污染/visual match控制并不完美，旧Russian retrieval退，非已学翻译或所有LLM定律。 exact-v1首次必要与独立证据由west完成，作者复用其限定结果，未核实现/复现。精确§、评价协议/配置及未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [When Does Better Confidence Improve a Knowledge-Graph Audit?](https://arxiv.org/abs/2611.05877)

KG confidence改善须落到budget内可修复的action集合。ideal repair/nonadaptive等假设限制理论；heldout joint不必胜independent，gold遗漏未人确认，costmodel非真实人时，不把AUROC提高当必多修。 exact-v1首次必要与独立证据由west完成，作者复用其限定结果，未核实现/复现。精确§、评价协议/配置及未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [TandemBench: Benchmarking Decision Models for Multi-Agent Collaboration](https://arxiv.org/abs/2611.05827)

在相同state上分测选候选最佳与候选是否含全局最优。单厨房/两agent全globalstate，exactsearch标签；decision与optimality accuracy/chance不同，模型推理预算不等，题共享场景，不推真实Agent失败率。 exact-v1首次必要与独立证据由west完成，作者复用其限定结果，未核实现/复现。精确§、评价协议/配置及未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。


### [SysPilot: Cross-Library Performance Autotuning via Library Performance Contracts](https://arxiv.org/abs/2611.06078)

root首次必要读取exact-v1§4完整设计、§6.1/6.3、§7与A1相关pipeline后，将P改K：HF/PyTorch text训练DataLoader、TorchData/DDP和DALI/PyTorch等跨库实际争用支撑当前主线，不只因GPU名准入。LPC将demands/assumptions/controls/signals分型，实测验证后只调相关controls；evidence用于审计而非runtime。九场景normalized best-so-far分数不是通用LLM加速，达特定target的trial减少亦不含合同生成/profile全部费用；漏项、false negative和版本老化保留。仅报告有限机制，不另读全部Methods或授生产SLO。

### [A Definition of Catastrophic Performance](https://arxiv.org/abs/2611.06219)

root首次必要读取exact-v1§2.2、Defs3–5及encoding依赖反侧。定义是ex-ante相对no-agent baseline与以最短描述独立于偏好的trajectory；只有baseline value高于orthogonal value时eta定义才有意义，该定义不按最优、最坏或随机policy来构造，比较对象不同。它把摧毁已有benefit与普通suboptimality分开，但不提供现实risk概率或可计算部署检测器，示例直觉也不保普遍成立。只采用此有限概念，不入Books、不追全部附录证明。

### [GPT-6 Cyber System Card](https://deploymentsafety.openai.com/gpt-6-cyber)

RSS与官方card均标Nov05；6分因实际发布/安全约束变化，只深入scope评价与deployment边界。west作为非报告作者已读card§1–3、§4.1–4.4、§5.2–5.3及§8.1直接反侧，root有限核§4.1/§5.2–3，不第三遍全卡。无部署安全instruction的honeypot越界、加instruction的观测与外部sandbox/动作审核是不同条件；0%观测不等无风险，分母/区间未披露部分Not Disclosed。stop-warning等维度非全胜，困难生产case回放率不作日常事件率。敏感请求block率未测合法工作over-refusal；PSP客户侧加密记录保留30天/IP allowlist批准例外等只记本版合同，不称ZDR无记录或模型对齐替代执行边界。未复现或认证安全；[完整原始证据与限制](../_sources/daily-20261106/ORG_WEST.md#2-拟入选1个家族非已经完成证据books验收)。


### [Measuring Risk, Not Harm: Detecting Psychological Harm Risk Factors in LLM Conversations](https://arxiv.org/abs/2611.06806)

response-level风险因素与classifier/judge cascade的局部测量实例。不把风险因素检测当latent用户伤害或真实心理安全指标，不进一步采用其全成本/安全结论。 exact-v1身份、完整题摘、Comments、官方Nov05日组与跨类重复关系已由west独立核，未发现需加深的具名修订/撤回信号；按原4分关闭，不声称Methods/性能复现通过。[具体关闭依据](../_sources/daily-20261106/CL_STANDARD_A.md#8项4分关闭独核不methods)。

### [NaijaFacts: A Framework for Disentangling Language from Knowledge in Facts about Nigeria](https://arxiv.org/abs/2611.06504)

country×language矩阵在所测事实家族中分离知识/语言缺口。保局部评价设计，不从少量模型/国家事实推scale普遍无用或网页量因果。 exact-v1身份、完整题摘、Comments、官方Nov05日组与跨类重复关系已由west独立核，未发现需加深的具名修订/撤回信号；按原4分关闭，不声称Methods/性能复现通过。[具体关闭依据](../_sources/daily-20261106/CL_STANDARD_A.md#8项4分关闭独核不methods)。

### [Interpretable Text Embeddings Based on Hierarchical Questions](https://arxiv.org/abs/2611.06402)

hierarchical yes/no embedding以浅层alignment减少待查看问题。仅记录granularity/问题预算取舍，不证明人类理解质量或通用embedding替代。 exact-v1身份、完整题摘、Comments、官方Nov05日组与跨类重复关系已由west独立核，未发现需加深的具名修订/撤回信号；按原4分关闭，不声称Methods/性能复现通过。[具体关闭依据](../_sources/daily-20261106/CL_STANDARD_A.md#8项4分关闭独核不methods)。

### [When Every Choice Is Correct: A Causal Study of Numerical Preference in Language Models](https://arxiv.org/abs/2611.06025)

selected数值case区分local readout和后续条件化MLP效应。fresh wording仅1/12符合该测试，不重建完整preference circuit，不据局部案例外推自然偏好起源。 exact-v1身份、完整题摘、Comments、官方Nov05日组与跨类重复关系已由west独立核，未发现需加深的具名修订/撤回信号；按原4分关闭，不声称Methods/性能复现通过。[具体关闭依据](../_sources/daily-20261106/CL_STANDARD_A.md#8项4分关闭独核不methods)。

### [SRRM: A Retrieval-Reconstruction Benchmark for Evaluating Long-Context Memory in Small Language Models](https://arxiv.org/abs/2611.05386)

synthetic retrieval/reconstruction异速退化的局部memory度量。10–100事实及三个小Qwen模型，MPR只是bench metric，不形成一般记忆/规模定律；提交日不代公告日。 exact-v1身份、完整题摘、Comments、官方Nov05日组与跨类重复关系已由west独立核，未发现需加深的具名修订/撤回信号；按原4分关闭，不声称Methods/性能复现通过。[具体关闭依据](../_sources/daily-20261106/CL_STANDARD_A.md#8项4分关闭独核不methods)。

### [PAYWORTHY: Can LLMs Predict Which Freelance Jobs an AI Agent Will Complete?](https://arxiv.org/abs/2611.05759)

相同任务的competence forecast依赖是否说明agent能力边界。单attempt与client judge下的局部预测诊断，不当真实客户可交付性或agent能力因果变化。 exact-v1身份、完整题摘、Comments、官方Nov05日组与跨类重复关系已由west独立核，未发现需加深的具名修订/撤回信号；按原4分关闭，不声称Methods/性能复现通过。[具体关闭依据](../_sources/daily-20261106/CL_STANDARD_A.md#8项4分关闭独核不methods)。

### [Unlocking Turing Tensor Cores: A Measured Throughput Account of From-Scratch Pre-training on a Single 22G RTX 2080 Ti](https://arxiv.org/abs/2611.05419)

固定2080Ti训练前后吞吐记录区分matmul峰值与端到端收益。只记录作者有限单seed/tier测量，不执行unlock，不确认驱动限制成因或泛化动力学不变。 exact-v1身份、完整题摘、Comments、官方Nov05日组与跨类重复关系已由west独立核，未发现需加深的具名修订/撤回信号；按原4分关闭，不声称Methods/性能复现通过。[具体关闭依据](../_sources/daily-20261106/CL_STANDARD_A.md#8项4分关闭独核不methods)。

### [Online Adaptation to Latent Physical Properties for Learning from Demonstration](https://arxiv.org/abs/2611.06118)

固定policy/dynamics而在线更新physical latent的局部适配。未见COM成功约30%限制适用，属embodied机制而非科学应用，未验证普遍跨物理属性迁移。 exact-v1身份、完整题摘、Comments、官方Nov05日组与跨类重复关系已由west独立核，未发现需加深的具名修订/撤回信号；按原4分关闭，不声称Methods/性能复现通过。[具体关闭依据](../_sources/daily-20261106/CL_STANDARD_A.md#8项4分关闭独核不methods)。


### [ConceptARC at Scale: Studying Conceptual Understanding in Reasoning Models](https://arxiv.org/abs/2611.06732)

按受控概念生成任务，区分单query正确、同task一致性和表示中的operation结构。表征只相关未activation干预；VARC/TRM测试是同task新input而非新task OOD，更多support训练与预算改变，不证明已因果使用语义抽象。 exact-v1首次必要与独立证据由china完成，作者复用其限定结果，未复现；精确§、模型/数据/计算与未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [EviSeek: An Evidence-Centric Agentic Framework for Embodied Active Information Seeking](https://arxiv.org/abs/2611.06434)

把question-derived evidence demands与带来源的证据board接入active sensing。ESI初始plan固定、status推进可timeout，不是hard coverage gate；消融有重跑interaction与固定轨迹重答之别，metric类别仍退、步数可增。 exact-v1首次必要与独立证据由china完成，作者复用其限定结果，未复现；精确§、模型/数据/计算与未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [GIST: Gibbs-Targeted Hierarchical Data Selection for Offline RLVR](https://arxiv.org/abs/2611.06395)

正负response在初始policy mismatch中的选择侧重点不同，驱动二层data/token监督选择。理论只bound固定policy mismatch，不保训练后质量；eligible排很多难题，masked token仍计算，监督token少不等同算力省，个别task退。 exact-v1首次必要与独立证据由china完成，作者复用其限定结果，未复现；精确§、模型/数据/计算与未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [MA-Mesh: Resilient Multi-Agent Collaboration via Role-based Self-Healing](https://arxiv.org/abs/2611.06389)

以proxy/meta角色检查和failover区别输出修补与执行角色恢复。假定proxy/meta始终可用，未提供durable effect/exactly-once；协作并行度/调用数共变，不把局部容错写全系统HA或安全保证。 exact-v1首次必要与独立证据由china完成，作者复用其限定结果，未复现；精确§、模型/数据/计算与未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [A Systematic Benchmark for Evaluating Multimodal Personalized Reasoning of Vision-Language Models](https://arxiv.org/abs/2611.06259)

分别诊断personal concept识别、无关personal信息干扰与后续推理。bbox约20pp只人工选中subset，选项错误类型不证内部推理；synthetic属性/图像与异质memory baseline不代表真实用户总体。 exact-v1首次必要与独立证据由china完成，作者复用其限定结果，未复现；精确§、模型/数据/计算与未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [HarnessFlow: MCTS-Guided Harness Optimization for LLM Agents](https://arxiv.org/abs/2611.06254)

保存executable harness分支/评估历史，以有限attempt预算分配探索。每execution重复不等独立search重复；成本排一次性search且可高于Meta，新executor重search不等zero-shot，非通用自动改进保证。 exact-v1首次必要与独立证据由china完成，作者复用其限定结果，未复现；精确§、模型/数据/计算与未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [ModalSearcher: Weaving Visual Evidence into Autonomous Cross-Modal Deep Search](https://arxiv.org/abs/2611.06131)

通过interleaved synthesis/SFT/RL学习跨模态检索动作与证据整合。offline graph只构造数据非runtime泄露；target alignment是intent对reference node，不是returned image正确率；loop残余/跨bench反退及train/search成本保留。 exact-v1首次必要与独立证据由china完成，作者复用其限定结果，未复现；精确§、模型/数据/计算与未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Reasoning-Trace Overflow in Code Generation: An Empirical Study of Explicit Reasoning Models](https://arxiv.org/abs/2611.06095)

区分explicit reasoning溢出无答案、可控transition与不同任务所需推理预算。长reasoning并非都循环；同总32k下最佳budget事后选，只是upperbound非部署policy，tokens不等walltime/energy。 exact-v1首次必要与独立证据由china完成，作者复用其限定结果，未复现；精确§、模型/数据/计算与未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [UniCompress: From Multi-LoRA Experts to One Compact Model for Edge Intelligence](https://arxiv.org/abs/2611.06075)

用teacher/shadow与on-policy恢复处理mixed-precision多任务VLM的prefix分布漂移。实际vision INT4、language INT2、小项BF16，不是全INT2；2.1GB估weightstorage非peakRAM/packed edge runtime，部分GUI仍低于teacher。 exact-v1首次必要与独立证据由china完成，作者复用其限定结果，未复现；精确§、模型/数据/计算与未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Reglos: A Self-Evolving Personal Memory Agent with Recursive Self-Improvement](https://arxiv.org/abs/2611.06049)

memory write/recall/reader失效域分开，并以冻结后独立评价限制自改过拟合。tombstone只停止使用不等purge/unlearning；pre/post-freeze门不同非全历史单调，LoCoMo全history主要测reader且多域反退，开发/候选评估付费。 exact-v1首次必要与独立证据由china完成，作者复用其限定结果，未复现；精确§、模型/数据/计算与未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。


### [Learning When Human Decisions Matter: Executor-Relative Consultation Value for LLM Agents](https://arxiv.org/abs/2611.05814)

咨询价值条件化executor、咨询集合互补与后续预算，而非只当前信息重要性。离线MC续跑/ensemble/搜索仍付费；换executor分配可大变、部分任务不胜简单prompt，不授通用人类决策排序。 采用exact-v1，west完成首次必要与独立证据，作者复用限定结果而未重Methods/复现；精确§、对照/模型/数据和未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Matching the Training-Time Weight Rule in Inference-Time Expert Deactivation](https://arxiv.org/abs/2611.05804)

去expert除集合/数量还必须匹配training-time raw/renormalized权重语义。同survivors的β/γ才较好隔离权重；匹配rule仍可严重损生成，更多enabled不必单调，未验证恢复训练/生产latency。 采用exact-v1，west完成首次必要与独立证据，作者复用限定结果而未重Methods/复现；精确§、对照/模型/数据和未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Prospective Memory for Proactive LLM Agents](https://arxiv.org/abs/2611.05731)

pending intention、当前cue、proposal与实际issued action分状态维护。issued不等外部目标完成，语义充分性仍模型判断；不同bench的falsealarm分母不同、main经验启用不一致，不授真实proactive安全。 采用exact-v1，west完成首次必要与独立证据，作者复用限定结果而未重Methods/复现；精确§、对照/模型/数据和未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Cognitive Bias Signatures in Search-Equipped LLM Agents: A Stage-Resolved Analysis](https://arxiv.org/abs/2611.05720)

在相同world控制内容/历史负载后，分层测retrieve、open与最终回答偏差。预填dead-end不是自主投入心理因果；open不等理解、条件子组非因果；有模型多开反证却accuracy降，不给通用seek处方。 采用exact-v1，west完成首次必要与独立证据，作者复用限定结果而未重Methods/复现；精确§、对照/模型/数据和未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [RAGCompass: Generalizable Retriever Routing via Reranking](https://arxiv.org/abs/2611.05596)

以reader utility而非仅query/检索器identity监督对retrieved sets的比较路由。须先跑所有retrievers；子集7.7pp不可说全query，全query仅有限改善；routing forward的3.9%不含多检索全费，shift部分需重训。 采用exact-v1，west完成首次必要与独立证据，作者复用限定结果而未重Methods/复现；精确§、对照/模型/数据和未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [When to Ask, When to Answer: Strategic Clarification for Ambiguous Reference Resolution in Dialogue](https://arxiv.org/abs/2611.05517)

belief条件化的Ask/Answer chooser与冻结generator分工。候选已给、script用户精准、存在oracle/额外离线rollout；与SFT接近且部分slice退，非真实开放对话会问对或同compute大幅胜。 采用exact-v1，west完成首次必要与独立证据，作者复用限定结果而未重Methods/复现；精确§、对照/模型/数据和未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。


### [Turns Matter: Advancing Streaming Video RL via Turn-Level Credit](https://arxiv.org/abs/2611.06728)

在可复用silence-prefix scorer下分开已得credit/未来return，并按turn而非token长度平均。不是每步反事实因果credit或通用Q；免额外judge/rollout依赖该scorer结构，聚合提升不等每slice/真实runtime更好。 采用exact-v1，west已完成首次必要及独立证据判断；作者复用限定结果，未复现。精确§、配置/对照和未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [What Does Multi-Turn Reinforcement Learning Really Improve in LLM Agents?](https://arxiv.org/abs/2611.06483)

以Pass@(K,T)区分采样breadth、交互depth、逐步质量与error recovery。BudgetMix固定轨迹数不等compute匹配，fullbudget有退项；恢复测试基于可控state/代理，不授真实不可逆操作安全或RL不改单步的普律。 采用exact-v1，west已完成首次必要及独立证据判断；作者复用限定结果，未复现。精确§、配置/对照和未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Reconciling Privacy with Provenance for Language Model Watermarks](https://arxiv.org/abs/2611.06100)

把个人watermark关联鉴别力与群体prevalence估计分开。隐私仅单段相对同prompt base的key关联，不保护训练数据/prompt/无限重复query；fixed-key bias、低熵/轻微编辑和采样成本限制均保留。 采用exact-v1，west已完成首次必要及独立证据判断；作者复用限定结果，未复现。精确§、配置/对照和未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [How Far Can You Steer? Behavior-Capability Frontiers in Contrastive Activation Addition](https://arxiv.org/abs/2611.06001)

行为steering须冻结选择并独立确认，同时列出未保护能力和自由生成失效。frontier只相对所保护三bench，GSM/WikiText/free-form仍可能退；1pp失败含保守不确定，不把未通过都称真实能力损失或三bench过即安全。 采用exact-v1，west已完成首次必要及独立证据判断；作者复用限定结果，未复现。精确§、配置/对照和未证明内容见[标准证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Loop Before You Leap: What Recurrent Depth Can and Cannot Buy in Data-Limited Pretraining](https://arxiv.org/abs/2611.06206)

本次为重要证据修订，不把旧core再次评分。root首次深入current-v1 Limitations与Appendix G受影响内容：旧training-time shuffled-feature control因execution未核实已撤，zero-feature三seed NaN无可用控制；现eval-only shuffle只在固定checkpoint/训练caption测NLL，不是训练因果或新样本泛化证据。三seed交互CI含正负，不显著也不证明循环无效；caption/语言人口、batch、学习率及迭代输入仍有混杂。保当前受支持结论并撤失效control权限，不读旧全Methods/全附录、不为纠错产生书稿差额。[精确版本/修订证据](../_sources/daily-20261106/REVIEW.md#r9-具名早正文与修订的有限处置)。


### [Split-KV: Efficient Context Parallelism for Training Diffusion Drafters](https://arxiv.org/abs/2611.05926)

diffusion-drafter长context/短query的CP中，Q全局交换、KV保持local并按实际anchor mask成本平衡。每层通信与context无关仅固定Q下成立，step仍有source redistribution；cached target hidden排target extraction，数学attention不保bitwise同一。 exact-v1首次必要与独立证据由china完成；作者复用限定结果，未复现，精确§、模型/数据/配置和未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [CHARM+: Cross-Hardware Attention with Re-Merge Multistream Mechanism](https://arxiv.org/abs/2611.05906)

将ring依赖层级、多stream与跨硬件/硬件内通信解耦来适配链路瓶颈。log指依赖层数非总字节；RM+单独在PCIe可退，4.21倍仅backward attention operator，训练step/模型规模和额外buffers另算。 exact-v1首次必要与独立证据由china完成；作者复用限定结果，未复现，精确§、模型/数据/配置和未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [EchoKV: Self-Corrective KV Cache Eviction via Iterative Query Feedback](https://arxiv.org/abs/2611.05903)

用early-decode query反馈迭代修复淘汰workspace与query的耦合。仍保full prompt KV并重评分，同forward passes不等latency；平均改善小且非全task，未测RAG/Agentmemory或prefill峰值优势。 exact-v1首次必要与独立证据由china完成；作者复用限定结果，未复现，精确§、模型/数据/配置和未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [RECAP: Context-Aware Prediction Recycling with Request-Local and Persistent Memories for Multimodal Speculative Decoding](https://arxiv.org/abs/2611.05894)

request-local长suffix key与persistent短key分开管理aliasing和覆盖。entropy不是当前image alignment；只保greedy、跨request顺序/tenant界需自定；逐input throughput ratio均值非总量比，node预算/hoststate与反退保留。 exact-v1首次必要与独立证据由china完成；作者复用限定结果，未复现，精确§、模型/数据/配置和未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Consistency Is Not Understanding: Orbit Audits for Neural Field Weight Readers](https://arxiv.org/abs/2611.05798)

将函数fidelity、语义正确性和同输入随机性分开，审计weights reader的symmetry不变性。canonicalize后的确定性复用属构造不变非理解证据；浅field/forced-choice与带CLI上下文的生成接口不同，不据此作模型排名或全域能力定律。 exact-v1首次必要与独立证据由china完成；作者复用限定结果，未复现，精确§、模型/数据/配置和未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Toward a Compositional Knowledge Architecture for a Shared Organizational Cortex](https://arxiv.org/abs/2611.05753)

immutable signal与derived claim/standing/justification版本分开维护。contest不沿依赖传播、contradiction候选有漏域；动态maintenance未实验验证，retrieval统计支撑记录不可得且几何增量不显著，仅采用可撤销interpretation接口。 exact-v1首次必要与独立证据由china完成；作者复用限定结果，未复现，精确§、模型/数据/配置和未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [PersonaCodeBench: Evaluating Coding Agents in Persona-driven Human-Interactive Sessions](https://arxiv.org/abs/2611.05739)

执行前冻结persona obligations、披露/批准条件与最终双verifier，区分online状态和交付。future approval不等grant、Unresolved不自动错；固定分母含评测error/未执行，单run/选择集/人审不完美，不写绝对排名或生产满意度。 exact-v1首次必要与独立证据由china完成；作者复用限定结果，未复现，精确§、模型/数据/配置和未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Agents, Think Only When it Helps](https://arxiv.org/abs/2611.05709)

thought监督价值依赖action本身是否已披露任务语义，而非一律必要。drop同时缩prefix并非只maskloss；thought token大减不等wallclock同幅下降，去thought可保某些high-disclosure任务，不推出teacher无需推理。 exact-v1首次必要与独立证据由china完成；作者复用限定结果，未复现，精确§、模型/数据/配置和未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Route to Remember: Adaptive Memory Selection for LLM Agents](https://arxiv.org/abs/2611.05636)

weight memory把读成本前置，verifier-triggered retrieval补事实龄期和缺失边界。主结果8user非全部20；aged retrieval可反超、VtR个别content退；low tokens不等low GPU-hour或全writecost，fallback仍可confabulate。 exact-v1首次必要与独立证据由china完成；作者复用限定结果，未复现，精确§、模型/数据/配置和未证明内容见[标准证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Auditable Unlearning for LLMs](https://arxiv.org/abs/2611.05866)

保原6分，privacy/删除中心主张触发§3–5与受影响AppC/D/F、Ethics的深入。四轴可作为提出的测量区分，但主动训练base-vs-unlearned likelihood gap的分离AUROC不是独立删除证书，保base作proposal也不证明weight信息删除或retain-only retraining等价。reader指出：§3.3 Eq4只覆盖固定proposal的restricted分布，公开adaptive proposal与Algorithm1有限预算耗尽可返回未过threshold候选，不能继承禁区zero-mass保证；C.3 Eq21与§4.5对反向AUROC处理冲突，威胁面又限closed API。此为依据公开公式/算法的有限推断，非实测攻破。仅保概念/访问边界，不采用争议中心保证、不入Books；正面重开条件见§5。[实际受影响证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [CAPE-JEPA - Cross-modal Adversarial Probabilistic Embedding JEPA](https://arxiv.org/abs/2611.06247)

root决定性核心补读exact-v1§3.3/3.4/4.2/5后，将按领域/损失组合排除改为K5：heteroscedastic latent预测及crossmodal characteristic-function adversarial项有具体表示学习取舍，不仅新数据指标。只有XSIG regularizer本身无须配对，predictor/NCE仍用对应信息，不能写整套unpaired；variance未验校准、有限五步max不消除全部modality gap，marginal对齐不保语义。额外25epoch alignment与单因素表不可混，Table3参照须分清；Gaussian NLL的logvariance项也不普遍阻止零方差。只保有限目标及相互依赖证据，不采普适校准/胜出保证，不另读全理论/补充。


### [On the Design of Hyper-Connections: Simplification, Stability, and Scalability](https://arxiv.org/abs/2611.05984)

exact-v1§2–6/A.1–2：group-entry gates相同时代数重排exact，但用共同entry替各层current-state算gate本身近似。15B/30B有限质量实验并非全面优；2.4% overhead来自另设8层width6144效率模型，不是完整30B/230B，31%是局部savedactivation估计而非peakHBM。硬件/TP等所读效率设置未披露，不授portable常量或无条件精确替代。 此处仅采用上述有限结果，不因新论文名制造Books差额。[必要证据及独立审阅](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Modality-Aware Expert Pruning for MoE-Based Multimodal Large Language Models](https://arxiv.org/abs/2611.05927)

exact-v1§3–6/D：drop-expert后的survivor重分权proxy不实际计算被提升expert输出；KL界不保证跨层排序。单A10080GB、三VLM、1K按textlength选校准样本/11bench，半专家剪除仍伤text，chart域补样本明显改变结果。约27GB是BF16权重footprint，不是40GB设备上含KV/并发的服务实测；仅保有限压缩取舍。 此处仅采用上述有限结果，不因新论文名制造Books差额。[必要证据及独立审阅](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Routes of Reasoning: Reading and Reshaping Test-Time Compute in MoE Models](https://arxiv.org/abs/2611.05919)

exact-v1§3–7/A/E.1：单router F1低于residual，九层合并才相近；行为标签由GPT5.5标trace，关联不等专家专属因果功能。四MoE×四reasoningbench、dev冻结选择后测，median−30.4%是generated tokens而非运行成本，14/16 accuracy不降不证明等效，选择搜索亦非免费；planning cut仅具名局部测试。 此处仅采用上述有限结果，不因新论文名制造Books差额。[必要证据及独立审阅](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Grounded but Not Immune: Confirmation Bias in Agent-as-a-judge](https://arxiv.org/abs/2611.05662)

exact-v1§3–5/Table6/P：以uncued/cued各三次多数构配对诊断，harmful flip分母是原来正确项，不是现实错误率；task success有确定性verifier，主观维度仅自评分。四judge×五bench异质，不能将AB40%当全cell上界；meta标签不是内部意图真值。守卫harmful18→5%同时helpful30→12%，不授无损解决或大模型免偏。 此处仅采用上述有限结果，不因新论文名制造Books差额。[必要证据及独立审阅](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [AGORA: Reliability-Aware Aggregation of LLM Judges via Item-Response Theory](https://arxiv.org/abs/2611.05556)

exact-v1§3–8：单维latentquality、正orientation与条件likelihood是模型假设，EM MAP后posterior mean，无humanlabel拟合不等humantruth已证。三数据集小样本重抽50次非50独立任务；human Spearman相关不是正确率，full SummEval与DS近持平，部分WMT随机池未胜Dawid–Skene。human选最强pool对照不属于labelfree；不授相关judge自动去偏或高风险验收替代。 此处仅采用上述有限结果，不因新论文名制造Books差额。[必要证据及独立审阅](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Iterated creation, grading, and revision of data science projects by language models](https://arxiv.org/abs/2611.05548)

exact-v1§2–4/App5–7：单一带rubric本科项目，7模型49rolepairs×3runs；反馈/无反馈/wholebudget并非同GPUtoken成本。最终run/render79%对无feedback80%，26/294 revision破坏原working；59→76得分不能冒充正确性同升。自grade差混leniency，约4pp重评噪声，单项目7 planted faults多不扣分；不授自动研究正确或普遍feedback因果。 此处仅采用上述有限结果，不因新论文名制造Books差额。[必要证据及独立审阅](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Agent Harness Awareness: Turning Verified Telemetry into Operational Control for Tool-Using Agents](https://arxiv.org/abs/2611.05391)

exact-v1§2–5：216 seeded checkpoint决策与另27 live localHTTP决策是两研究，不合并；前者非长轨迹，后者C9/9的区间仍宽。cost含人为failure/OPEN penalty，observable policy regret的ms不是wirelatency；neutral与真实state非精确token匹配。无retry、只读单dispatch，不授生产故障恢复/不可逆操作安全或硬件经济维度收益。 此处仅采用上述有限结果，不因新论文名制造Books差额。[必要证据及独立审阅](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Assurance-Conditioned Continuous Authorization for Autonomous AI Agents](https://arxiv.org/abs/2611.05632)

exact-v1§3/5/8/9.6：epoch仅authority envelope改变才advance，basisversion细节变更与动态delegation仍设计未实测。effect-adjacent/control-intent/provider-fenced等不可互换，currentness不解决commit竞态；S10仅旧epoch送localgateway、queue未跑，微基准走SOC而非TGP且排network/DB等，不授外部broker原子fencing或生产端到端微秒。 采用上述具体设计或诊断，不把版本/模拟结果升格长期保证，故仅报告。[必要证据及独立审阅](../_sources/daily-20261106/AI_STANDARD.md)。

### [ViBench 2.0: A Benchmark for Long-Horizon Software Building](https://arxiv.org/abs/2611.05620)

exact-v1§2–5：17product/544plans、9model×4build，每product最终一次干净部署评价，planrate不等整品可靠性。领先两model buildpass区间重叠；未测视觉/维护/安全，fail重评首pass不重评，falsepass/falsefail不对称。9heldout非全公众可重跑；builder价格排约$85/build grading，不授真人全产品成功率或显著排名。 采用上述具体设计或诊断，不把版本/模拟结果升格长期保证，故仅报告。[必要证据及独立审阅](../_sources/daily-20261106/AI_STANDARD.md)。

### [Hybrid Spark: Adaptive Speculative Decoding That Lets the Content Choose the Drafter](https://arxiv.org/abs/2611.05611)

exact-v1§3–5/C/H：主contains/value选择只对greedy drafting具无损边界；probabilistic drafter读sample会选择偏差，须改ngramfirst或受限extension，不能称任意随机decode无损。vLLMV1/async、H100、batch4/32/128，editing增益而chat约持平/可退；7.58×仅drafter OOD弱对照。estimator feature用heldout选择，非全untouched；计drafter与stale sizing代价。 采用上述具体设计或诊断，不把版本/模拟结果升格长期保证，故仅报告。[必要证据及独立审阅](../_sources/daily-20261106/AI_STANDARD.md)。

### [Towards Robust Long-Lived Agents: Benchmarking Experience Lifecycles in Evolving Environments](https://arxiv.org/abs/2611.05450)

exact-v1§2–3/5/B：18simenv/352tasks/26changes，两stream行动后可分叉，with条件同时保memory/skills/history，不独立归因memory。20model每env每condition单stream；SC/RC coverage不等全部保存precision，首次update含首次接触，RT（recovery timeliness）只记首次共同正确不保持续。judge间一致非humantruth、IQR跨model非重跑不确定性；仅有限诊断非生产drift保证。 采用上述具体设计或诊断，不把版本/模拟结果升格长期保证，故仅报告。[必要证据及独立审阅](../_sources/daily-20261106/AI_STANDARD.md)。

### [A Feasibility Condition for Confidence-Gated Tiered LLM Inference](https://arxiv.org/abs/2611.05394)

exact-v1§2/5–6/8/10：纯形式提案而非已实现系统；先local后backstop，需e<1−κ并与quality-feasible最小升级率相交。backstop错误与升级集合独立等是强条件；owned硬件非电力/机会成本免费，scalar cost不捕获WAN全部约束。Nκ界依赖样本置信模型，不是普遍两samples上限；resume/earlyexit co-design尚未build/evaluate。 采用上述具体设计或诊断，不把版本/模拟结果升格长期保证，故仅报告。[必要证据及独立审阅](../_sources/daily-20261106/AI_STANDARD.md)。

### [Uncertainty-Aware Resource Orchestration for Agentic AI Systems](https://arxiv.org/abs/2611.05392)

exact-v1§II–V：completed totals次序统计量并非task-conditioned predictor；校准和incoming exchangeable才有各resource marginal保证，不授accepted子集条件SLA、联合或漂移保证。rank超n设∞/infeasible，不clamp；实际reservation如何影响latency未建模。synthetic400trial×1000test非真实LLM调度，O(WlogW)不等实测sub-ms；日期复用root官方Nov05层。 采用上述具体设计或诊断，不把版本/模拟结果升格长期保证，故仅报告。[必要证据及独立审阅](../_sources/daily-20261106/AI_STANDARD.md)。

### [Who May Overrule the Agent? Evidence-Gated Authority in LLM Review Institutions](https://arxiv.org/abs/2611.05390)

exact-v1§3–7：mechanical violation+compliant repair gate不等reviewer推理更强；保C不改U方向由规则导出。两模型4bitMLX/M4Pro、两96题精确任务，gate可损大量U最优修复，人工balanced mixture非部署分布。action-aware review重生成已不固定行为；证书groundtruth错可稳定守错目标，不授开放评审通用安全或福利始终提升。 采用上述具体设计或诊断，不把版本/模拟结果升格长期保证，故仅报告。[必要证据及独立审阅](../_sources/daily-20261106/AI_STANDARD.md)。

### [Model Merging Does Not Require Uniform LoRA Ranks](https://arxiv.org/abs/2611.06486)

exact-v1§3–5/A：36 Qwen dense QLoRA experts，GGSM用每domain64validation梯度，非datafree/无额外费；异rank可先denseΔW相加，相同rank不是合并数学必要。bestdiverse-v-bestuniform不是全配置同预算不退，plainSVD亦rankstable；.4–1.8pp细差不证明trainingseed优势，instructionfollowing可被均值遮盖，不授GGSM普遍最强。 采用上述具体设计或诊断，不把版本/模拟结果升格长期保证，故仅报告。[必要证据及独立审阅](../_sources/daily-20261106/AI_STANDARD.md)。

### [Mind Control of LLMs via Closed-Loop Stimulation: Out-of-Distribution Robustness](https://arxiv.org/abs/2611.06418)

exact-v1§2–5/G.2/H/I：H∞证书仅零初值、已识别线性模型、指定Dchannel/权重的有限能量扰动，非真实非线性所有prompt安全。四workload ID/OOD有反退，HarmBench wrappers非adaptive且部分fluency退，未证良性拒答不损。Srob仅3个Llama controllers相关，多硬件229.9allocatedGPUh下界非serving开销；仅条件性机制不授全局safety。 采用上述具体设计或诊断，不把版本/模拟结果升格长期保证，故仅报告。[必要证据及独立审阅](../_sources/daily-20261106/AI_STANDARD.md)。

### [Prism: Bidirectional Self-Teaching for Unified Multimodal Models](https://arxiv.org/abs/2611.06343)

exact-v1§3–5/A/C/D/F：bothfail仅text unlikelihood而非image负训练，judge冻结仍非独立真值，400chains humanagreement79.8%/FDR14.4%。2395 GPT5.5 taskseeds为外部输入，不是全自生；16A800/约24h包含online各环节。相同rollout消融不等全部总生成compute匹配，某些metric退步/替loss更高，jointjudge局部collapse非普遍定理。 采用上述具体设计或诊断，不把版本/模拟结果升格长期保证，故仅报告。[必要证据及独立审阅](../_sources/daily-20261106/AI_STANDARD.md)。

### [Persona Perspectives: Adopting Viewpoints Reorganizes Representations in LLMs](https://arxiv.org/abs/2611.06848)

exact-v1§2–3/5/D受影响域深入：Llama3.1-8B主、其余复制部分geometry/wordprobe，SAE仅具名Llama layer19；ordinary truth conservative97→88%是有限反侧。controversial两侧为GPT生成的partisan-endorsement假设，无truthgold，读数变化不等事实随persona改变或证明monitor错。ordinary test用于择层，非独立validation；不外推所有probe/SAE或真实deception。已实际比较Ch66运行期residual sensor两段及随后SAE测量合同：正文已要求冻结训练标签、模型/层/adapter方法与验证分布，跨分布回独立行为，解释不稳不获发布权；本项提供persona shift局部验证，不需新增同义条款。 [必要证据与独立审阅](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Mass Producing Training Data with Surprising Side Effects](https://arxiv.org/abs/2611.06324)

exact-v1 PDF§3–7/B.2/C/E.7–9限定深入，未遍85页或采用生成攻击配方。stage2 heldout只新judge重评分同storedresponses/同prompts，非fresh任务；6575仅elicitation筛过，naturalness/surprisingness未阈值。约150pairs/Qwen3-1.7B LoRA有限recipe，跨五模型72%由便宜stage1 judge判，非统一终审；human63%对50%多行为chance，非八选一12.5%，模型86%含hub猜测。DSSE1.1另加ordinary random-SFT mean+3std floor，540 freshtrain只有66%过strict；这些不是原6575同分母，不授clean-data审查必败。Ch72开篇数据→artifact两段已明确benign-labelled filter不能认证更新行为、必须绑定artifact版本做独立安全/效用回归及回退；本次具体筛选/分母修正保在报告，不为数据集命名补书。 [必要证据与独立审阅](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [The Harness Is the Model: Agent Scaffolding Changes a Fixed LLM's Compliance with Banking Conduct Rules, Unevenly Across Models](https://arxiv.org/abs/2611.06116)

exact-v1 Method/Scoring/Results/Limitations受影响域深入：4model×5harness×156cases，Python银行模拟的statechangingtools凡执行皆成功，环境无非法动作enforcement，H4还约1.8×input，不能同成本排模型/harness。287 violation episodes中26.1%被两judge判话术否认已执行动作，不是3120全部或生产人群26%；script第二轮可能诱发否认、属探索secondary，人审与judge校准有限。reviewer降低局部违规但所有harness日期窗仍错，后段拒答不能抹去先前effect；仅保这个配置与ledger诊断，不采用法律结论或无条件部署率。 [必要证据与独立审阅](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Systolic Linear Attention: Co-Designing Tile-Grouped Gated Delta Attention for TPUs](https://arxiv.org/abs/2611.06828)

exact-v1§2/3/6：256wide共享key、64channel gate与blockdoubling配合VMEM融合/重算；同时改geometry/precision/fusion，非原KDA无损替换。无headsharing宽key反慢、缺同宽共享的成熟融合控制，1-Step Neumann有PPL代价；2048是总cluster非每run，64–512chip/run。只保硬件tile协同实例，不合并跨代roofline与Tokamax倍数或普适质量保证。 无已确认的长期认知纠错或新缺口，故仅报告。[非作者首次必要与独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。

### [Shallow Encoding Emits Deep Memories](https://arxiv.org/abs/2611.06084)

exact-v1§3/5–7/9：原weight frozen仍需训练emitters，末prompt与生成token走全层；不是attention KV压缩。factored更新仅两次截断间exact，openloop同输入/decay界不授closedloop稳定；训练/serve周期截断不同。六checkpoints有限质量cells非等效证明；served仅具名Qwen/GB300/SGLang，cached prompt计数及best-of/等user-rate不可混，低load近不变。 无已确认的长期认知纠错或新缺口，故仅报告。[非作者首次必要与独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。

### [Energy-Efficient Reinforcement Learning for Large Language Models](https://arxiv.org/abs/2611.05748)

exact-v1§5/7–8：H100两LLM在线控制与H100/GB200固定频率sweep不同；试验/确认/纠偏/idle/同步计全allocation。trial保持98%预测吞吐非全run硬保证，一对seed与不同allocation、token漂移/async policy age限制因果。afterlock节能非完整interval，active与idle贡献未分离，不授quality-matched通用节能配方。 无已确认的长期认知纠错或新缺口，故仅报告。[非作者首次必要与独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。

### [TauLang: A Language and Compiler for Space-Time Programming on Statically Scheduled Accelerators](https://arxiv.org/abs/2611.06079)

exact-v1§3–6/8/10：affine pins/time maps先查必要冲突，exact-gap clusters消元再jointILP；memory inequality与stream rendezvous equality不同，functional slice仍部分规则固定。cycle simulator来自93slice RTL、最小kernel Verilator，不是实Groq或E2E LLM；30实例中pins仅约束内最优、timeout非无解，必要validation非最终可调度，compile-time可退。 无已确认的长期认知纠错或新缺口，故仅报告。[非作者首次必要与独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。

### [Runway Characters: Serving a 57B Video Diffusion Transformer for Real-Time Conversation](https://arxiv.org/abs/2611.05642)

exact-v1§2–5/7–8：57B视频、batch1、四H100=3diffusion+1audio/VAE decoder；ring/write-time RoPE/FP8/reset delta削重复维护，buffer保持续24fps不是每步SLO。FP8非bitexact，小GEMM融合可退；buffer mutation/CUDAgraph/shape泄漏曾需rollback，非本地修复已验。53短clips/4longsessions有限质量，harness排queue/LiveKit/voice agent，旧8GPU软件回放非完整公共API同口径。 无已确认的长期认知纠错或新缺口，故仅报告。[非作者首次必要与独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。

### [Phantom: Temporal Caching for Diffusion Models](https://arxiv.org/abs/2611.06019)

exact-v1§III–VII：周期fullrefresh、text全算，selectedquery仍读重建全KV，cache仍DRAM；非只有outlier互attend或零内存。定制硬件28nm synthesis/cyclesim/估能另做7nm scaling，A100计时/NVML实测是另一口径；4×/5.5×不能作实芯片GPU对照。quality-aware TopK/stride有限，GPU同reuse算法收益小且排序可反转，仅报告co-design。 无已确认的长期认知纠错或新缺口，故仅报告。[非作者首次必要与独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。

### [A Controlled Experimental Evaluation of Configuration and Cache Architecture in LLM Serving Engines](https://arxiv.org/abs/2611.05991)

exact-v1§3/5/6/9：单L4/Llama3.1-8B BF16、旧vLLM0.6.3V0/SGLang0.4.1、合成六requestDAG，不外推current/真实Agent质量。matched仅vLLM chunk2048，memoryfraction同数非cachebytes同量；scheduler/kernels等未隔离。n3未多重校正，near-saturation TTFT混runlength queue，模型只解释七run，counter不授逐run hitrate；不采用64×为通用架构优势。 无已确认的长期认知纠错或新缺口，故仅报告。[非作者首次必要与独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。

### [Context--Answer Metamodels: Forecasting LLM Activations Before the First Answer Token](https://arxiv.org/abs/2611.06837)

exact-v1§2–3/5：point/Gaussian/flow forecast不是完整token轨迹或真实回答。主要Qwen3.5-9B block18/50万prompt四rollout，有限OOD；行为labels由Luna且少humanvalidation，WeirdChat另fit非全零样本。template/decoding/cap/layer/pooling构成law，variance/energy score非逐回答安全校准概率；未授可省真实rollout或安全gate。 无已确认的长期认知纠错或新缺口，故仅报告。[非作者首次必要与独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。

### [TouchéWorld tech report : Towards Online Unified Camera--Hand Exploration in Generative Worlds](https://arxiv.org/abs/2611.06061)

exact-v1§3–5：skeleton VAE/数值motionencoder+handPEFT、teacherforcing→self-forcing DMD，已commit视频不改，仅后续chunk响应。40958trainclips、有限ID/OOD与小交互评价，fourstep手PCK54低于teacher65.8，不是无损或已测real-timeSLO。Table5 causalweighted Q3 A/S/X均值约44.4却Hard55.6，Table2亦55.6；该Hard数字隔离待原始判定/更正，不据其增益正面采用。 仅报告，不因新配方名或同主题映射写书。[非作者必要审阅](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [PEARL: Prediction Error-Adaptive Regularized Learning for Selective Forgetting under Partial Preference Drift](https://arxiv.org/abs/2611.05842)

exact-v1§3/7–8/13–14/29/31：冻结LLM外约100K selector，EMA error/UCB与inverseGram注入、非直接改模型或唯一偏好轴。PRISM筛18.5%交互/人为partialflip，20seed有限经验有益，stationary p=.066非等效，自然drift仍人工blend。受影响理论已定点核：Prop3(a)把选择规则给的upperbound当lowerbound，两arm同正σ且μ精确时统一bonus仍选best，regret0与claimed正lower矛盾；7.1实用greedy而非任意fixedpolicy，7.4 d/s需等谱等条件。保经验、不采用普遍regret/漂移保证，理论中心强断言隔离。 仅报告，不因新配方名或同主题映射写书。[非作者必要审阅](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Scheduling Data to Compute: Hierarchical Data Pipelining for LLM Training on AMD GPUs](https://arxiv.org/abs/2611.05751)

exact-v1§3–4：TDM gather配wait/tilepipeline、transpose减少shuffle、SDMA/RDMA搬运与localreduce分离。MI455 bringup1.88×是attention fwd+bwd kernel均值且改变tiles/wave，不是仅ISA或LLM倍率；MI355八GPU三模型E2E只+2.1/4.5/3.1%，1.16×为Amdahl反推region。16/32GPU1.33×仅405B形状GEMM+AllGather，非整训；不连乘跨平台数字或声称代码兼容已验。 仅报告，不因新配方名或同主题映射写书。[非作者必要审阅](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Objective-Conditioned Active Preference Learning for Multi-Objective Alignment](https://arxiv.org/abs/2611.05506)

exact-v1§3–6/C/D：acquisition无外部RM但annotationoracle和主要heldout reward同公共RM，非无RM/humantruth。1800 objective labels与全K标一pair计价不同，3evaluation seeds非training seeds；worstobjective7/9、win6/9非Pareto全优。K估计器/gradient/project有费，allocation还改变policy训练steps，labelbudget相同不等总compute同；仅有限获取机制，不授所有冲突标签正确。 仅报告，不因新配方名或同主题映射写书。[非作者必要审阅](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Addition by Subtraction: Toward Mitigating Fragile Safety Alignment in Large Language Models](https://arxiv.org/abs/2611.06553)

exact-v1§III–V：原集合冻结/逐渐mask后最终恢复，不是永久prune；更dense仅依赖变弱，未测绝对安全密度。四2–8B模型、有限PKU/Alpaca/XSTest，313prompt StrongREJECT连续均分非另一套binary ASR。Gemma误拒2→4%、部分ARC退3pp以上，若干baseline预算不齐，硬件/precision/seeds未披露；不授所有攻击防护或无损冗余回路。 仅报告，不因新配方名或同主题映射写书。[非作者必要审阅](../_sources/daily-20261106/AI_STANDARD.md)。

### [NextGAN: Towards Simple and Scalable GAN Training for Image and Video Generation](https://arxiv.org/abs/2611.06270)

exact-v1§3–5/A/J：平方展开/线积分等价在固定generator期望下，非minibatch轨迹同；population/保守projection需矩条件与rich potential，feature匹配不等raw分布、有限NN无收敛保证。DiT100k/8H800/158.3GPUh含restart；video reference是离线Wan14B生成25万子集，noonline teacher不等无teacher/syntheticdata。NFE非实际latency，不授通用分布收敛或生产倍率。 仅报告，不因新配方名或同主题映射写书。[非作者必要审阅](../_sources/daily-20261106/AI_STANDARD.md)。

### [Continual Classification Beyond the Kernel Regime: Harnessing the Sparsity Bias of L2 Regularization in Diagonal Linear Networks](https://arxiv.org/abs/2611.06759)

exact-v1§2/4–5：diagonal linear network参数L2诱导predictor L1的齐次条件不能平移到旧weight中心；SW-L1只在fixedteacher/Gaussian新任务样本/logistic/noisylabel高维极限等条件。稀疏teacher中程优势伴固定s长期偏差，s大L2可胜；MNIST/synthetic/五seed ReLU有限验证非LLM任意终身任务定理。 上述增量在所列假设/负载内有意义，不为一般主题或论文名制造Books差额，故仅报告。[非作者首次必要及独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。

### [Symmetry Breaking at the Edge of Stability via Central Flow Analysis](https://arxiv.org/abs/2611.06718)

exact-v1§2–4：raw breaking matrix投影到架构testspace，式6方向导数固定Σ，不另添其时间导数。依赖centralflow/critical eigenspace/SDCP近似，ReLU仅activationpattern固定局部；未完成EOS守恒完备性/trajectory-specific区分，不借GF完整结论给任意GD/Adam。理论仅报告限定解释，无强制硬件benchmark。 上述增量在所列假设/负载内有意义，不为一般主题或论文名制造Books差额，故仅报告。[非作者首次必要及独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。

### [Nowcasting Future Performance for Population Pruning in Survival-of-the-Fittest Training](https://arxiv.org/abs/2611.06512)

exact-v1§3–5：九image zoos的train/validation拟合后冻结到新testpopulation，未来checkpoint仅结算不是policy输入。异质population可能有益，同质CNN当前accuracy足够，RMSE好不保剪枝边界。savedepochs为retrospective，排I/O/encoder训练推理/epoch费与竞争；缺直接configbaseline、多seed，非live能源节约或LLM迁移。 上述增量在所列假设/负载内有意义，不为一般主题或论文名制造Books差额，故仅报告。[非作者首次必要及独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。

### [Understanding the Out-of-Distribution Generalization of Chain-of-Thought Reasoning in LLMs](https://arxiv.org/abs/2611.06438)

exact-v1§2–5/7：clippedCE、hardargmax、fixedwindow与oracle-state atomic marginals限定risk分解；O(k)系数不随T不等总risk独立T，step-risk可累积。每步n样本、总nT独立及共享capacity控制才得固定n的sqrt(T/n)，固定总N为T/√N；atomic mismatch须加discrepancy，自rollout非完整分布保证。有限状态任务不授一般CoT不累错或RL/search外推。 上述增量在所列假设/负载内有意义，不为一般主题或论文名制造Books差额，故仅报告。[非作者首次必要及独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。

### [Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation](https://arxiv.org/abs/2611.06372)

exact-v1§2/4–6：独立等成功率/等费attempt与binarysuccess/staticbudget下marginal p(1−p)^k，不是新发明concave分配或所有tree内部budget模型。crossfit storedpool与新采样中，无informative prior时受测policy不胜RR，有history prior可有益；这不等任意adaptive失效；falseaccept/弱prior、相关attempt/可变latency等限制，posthoc tempering不作通用难度阈值或放弃困难请求依据。 上述增量在所列假设/负载内有意义，不为一般主题或论文名制造Books差额，故仅报告。[非作者首次必要及独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。

### [Learning Noise Optimization for Reward Alignment in Few-Step Generative Models](https://arxiv.org/abs/2611.06255)

exact-v1§3/4.2/5仅T2I：冻结generator另训Gaussian residual/normprojection，LocalGRPO ratio在投影前action density。KL界需Gaussian prior/norm-preserving transition/σ>0/矩条件，groupnorm+clip仅surrogate，不授训练必达tiltedtarget或无rewardhacking。SDXL-Turbo/SANA-Sprint有限质量，全部generator/reward/训练计费，NFE非墙钟；protein路线未纳。 上述增量在所列假设/负载内有意义，不为一般主题或论文名制造Books差额，故仅报告。[非作者首次必要及独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。

### [Learning When to Think Aloud in Latent Reasoning](https://arxiv.org/abs/2611.06108)

exact-v1§4–5/Limitations：非anchor换placeholder仍逐步AR前向，curriculum后可RL。topγ文字与Eq2 γquantile口径含糊，不采精确保留比；Qwen无RL更短却accuracy退，监督/预算不同不全归gate。总长度含latentstep非可见token或实测latency，noise stress非任意longdecode稳定，最大3B仅SFT，非忠实CoT或普适性能。 上述增量在所列假设/负载内有意义，不为一般主题或论文名制造Books差额，故仅报告。[非作者首次必要及独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。

### [Softmax Attention with Any Temperature in Fixed Dimension: Matching the Best Known Maximum-Inner-Product Bounds](https://arxiv.org/abs/2611.06055)

exact-v1§1–3/9：rowmax/tail/window与几何聚合近似，Theorem1.1是fixed d/r、rational magnitude/error有界的LasVegas期望bit复杂度；softO隐藏poly_d/精度常数，temperature吸入数值界非constantcost。superconstant维OVH条件hardness仍在，BMIP→attention同维reduction已证，反向attention→BMIP仍为猜想，不等最优指数已证。statickeys预处理非growingKV，无GPUbenchmark，不取代真实attention kernel。 上述增量在所列假设/负载内有意义，不为一般主题或论文名制造Books差额，故仅报告。[非作者首次必要及独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。

### [SafeStart: Mitigating the Overlooked Safety Cost of Active Expert Reduction in MoE LLM Serving](https://arxiv.org/abs/2611.06147)

exact-v1§3–6/A：部分模型压expert更安全、非全同向；fullbudget覆盖prefill/前段的SafeStart不是所有experts全开。N8 heldout残余仍在，DeepSeek未过+3pp非劣，强制开头/后置任务可移出窗，不授通用8token配方。单A6000/vLLM.11、固定输出offline与自然长度online gain不同；多轮cachekey属工程约束，主实验未验证多轮隔离。Ch21新增将预算纳行为身份/拒答回归及位置状态、cache/全费用，保原预算退路；SAVE/完整邻接自读及root R13实际POST通过。 [唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [FlyHash for LLM Agent Memory: An Empirical Validation and a New Application](https://arxiv.org/abs/2611.05791)

exact-v1§3–6/A受影响深入：FlyHash为m维恰k个1，SimHash是k维signbits，同k不等物理bit或1数量，m位置带额外信息；dense250B与sparse2kB约16×Sim存储反证per-bit口径。A纠正作者自己的早实现，不是已核原FlyHash论文错误。GloVe5k/MiniLM100句/人工memory、10 projectionseeds与本机HNSW单scale仅局部；保(m,k,representation)测量，不采同位预算质量优势，争议暂缓Books。 [唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Attributing Agent Failures to Their History Needs an Executed Counterfactual: Toward a Reporting Standard](https://arxiv.org/abs/2611.05650)

exact-v1§2–4/B：自建AgentCE snapshot层、fixedpolicy无LLM，seededprocess漏streamposition使副本与live不同但clones互同；capture修后有限probe一致，finalgrader始终无差，不声称模型成功率变化/修上游bug。24cell非随机总体、事后amend/primary选择，AppWorld只自建5task读写probe，ActBenchcarrier测量失败不采用。Ch66新增live/restored控制、probe/population证书与history/state estimand，未写完整实现；SAVE/自读完整邻接与root R13实际POST通过。 [唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Verified but Vacuous: Three Failure Surfaces of LLM-Driven Verified Code Generation](https://arxiv.org/abs/2611.05590)

exact-v1§2–7/9/B–C：B只是external-spec identifier AST gate，inline meaningful spec可误拒、引用true predicate可过；无引用98.1%不是98.1%语义空洞。C hiddenfail需可信toolchain/oracle/translation假设，不逐例归spec单因；testexecuted/accepted分母不同，40.7%keep非全部attempt7.79%，不同预算不授4.14×SOTA。实际比较Ch66形式验证段已明确intent、spec/前置、proof与独立执行四身份、弱spec不能自签原需求，后接独立规范四类反例；本项受限gate/分母反证不需重复增段。 [唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Signed, Sealed, Leaked: Trust Beyond Signature for MCP Toolchains](https://arxiv.org/abs/2611.06585)

exact-v1§III–VII/IX/A：data-freeinit按label/clearance分view、broker只允许该sinkcopy外发，plan不依secret内容、state/reply worstcaselabel跨horizon；不是只签manifest/每call清进程。条件定理依solebroker、正确kernel/policy/label及public metadata，排timing/microarchitecture/DNS-TLS等；witness另需deterministic replay、非历史泄漏证明。59手写release/筛选后变体非现实率；比fresh快仍比persistent多10–47ms，LLM总时延更高、并发未证。仅保该条件实现，不将其迁成所有工具的生产架构。 [唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [A.S.E 2.0: Understanding How Repository Context Impacts the Security of LLM-Generated Code](https://arxiv.org/abs/2611.06294)

exact-v1§3–6：145tasks/144CVE/51projects的build/function/PoC分层、vulnerable/patched正负控与denyall反控仅验证已知oracle。六generator/三run、projectcluster，contextpolicy是commonpipeline重实现非官方agent排名；移除guard/插insecure exemplar有同长度位置irrelevant control，支持具体内容局部影响，不推所有retrieval有害。三agenttrajectory仍观察相关；变体击穿部分base-resistant，SecPass不等无漏洞，完整shape/硬件/部署成本ND。 [唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Reasoning-Aware Cross-Modal Association Unlearning in Multimodal Large Reasoning Models](https://arxiv.org/abs/2611.06168)

exact-v1§3–6/A.3/B/D.1：目标只抑指定image-query关联，许可textaccess仍留，非全局知识删除。先taskadapted SFT再编辑、三个seed有限VLM，dose/残差校准有独立test角色但baseline预算不齐；leakage仍7.39/35.28%，retain ROUGE可退。F-RSP半step覆盖不保无hallucination，有限query/noise阴性非adaptive/weightattack保证。Ch72已明secret substrate+observer、finalrefusal仅suppression、跨路径联合与retain/虚构不可混；该局部accessediting保报告，不加不可逆删除条款。 [唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Hybrid LLM-Deterministic Pipelines for Enterprise-Scale Code Migration at Bloomberg](https://arxiv.org/abs/2611.05457)

exact-v1 PDF§II–V：archetype registry/runtimecontext/template/validation，LLM限有界transform/repair；2333 PR两campaign期限/风险/人力不同。Python67.7%与CMake57.7%为no decision非reject，deterministic CMake也在候选池，merge不包全部复用影响。manual persondays为专家估算、无AST-only受控消融，跨模型/任务时延不作因果节省。 仅报告上述局部设计/审计，不因方案名制造书稿差额。[非作者首次必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [LIBRA: Programmatic Induction of Executable Tool Libraries](https://arxiv.org/abs/2611.05445)

exact-v1§3–7/C–D仅AppWorld/BFCL：observed edge限所测inputs/controls/state，非全图证明；dense seed后只一跳incoming，未seed consumer不自动救回。BFCL query拼全部userturn非第一turn causalonline，Recall/NDCG非调用顺序/任务完成。AppWorld建图96CPU/384GB/L40S/4h20m，worstcase composition可quadratic，未有完整edgegold；不称free/无GPU或执行可靠已证。 仅报告上述局部设计/审计，不因方案名制造书稿差额。[非作者首次必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [The Behavioral Rate of Fine-Tuning: Compression as a Measure of Useful Information](https://arxiv.org/abs/2611.06598)

exact-v1§3–8/A：R*(.90)为所测quantize/prune codec路径最小测得rate，不是Shannon或数据本征bits。排序随dataset/receiver反转，proxy freshreceiver相关−.1/−.4/.1失败；retrospective shrink rule非prospective。合成错配rationale压缩可恢复但matchednorm等亦解释部分，不唯一SVD、不授自然坏adapter自动修复或全OOD/safety。 仅报告上述局部设计/审计，不因方案名制造书稿差额。[非作者首次必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [EvoOPD: Evolving Privileged Information Strategies for Black-Box On-Policy Distillation](https://arxiv.org/abs/2611.06542)

exact-v1§2–3/B：学生N8 rollout后只给错误Gemini反馈，同student PI/noPI no-grad logp原错token差修负advantage；不是teacher-logit KL或拿correctedanswer作target。bank候选有限选择不保泛化单调；Qwen全FT seed42，16samples估math avg@16/code pass@1非16训练seeds/pass@16。teacher tokens +1.54%且review/search/localcompute另费，不称生命周期免费。 仅报告上述局部设计/审计，不因方案名制造书稿差额。[非作者首次必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [The Alignment Tax Is Graded: Task-Selective Capability Loss Under Length-Normalized DPO with SFT Retention](https://arxiv.org/abs/2611.06476)

exact-v1§3–6：Qwen3.5-4B LoRA/NF4、lengthnorm DPO+SFTretention非vanilla；三synthetic160题含domainoverlap，chosen长度/content混杂。extraction在±5pp过三重等效，JSON itemCI到−5.31未过，router−30.16pp；非无显著差就等效或普遍tax。margin3/quantization缺纯单因控制；root官方README确认旧87test单seed不同trainer，不supersede/confirm本篇，也不将旧发现重算新增。 仅报告上述局部设计/审计，不因方案名制造书稿差额。[非作者首次必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [On the Generalization Limitation of On-Policy Distillation for Post-RL Consolidation](https://arxiv.org/abs/2611.05609)

exact-v1 PDF§3–9/A：真实IND为teacher≥base97%的操作阈值，不是已知pretrain分布。student reverseKL仅modeltokens、OPD N1 vsRL N8等非等compute；近96–102%teacher不等所有OOD保留，OPD仍可少forget。MOPD code/long等有直接反侧，smallnorm/sharedspan相关不证明因果，Procrustes patch增一项仍损另域；toy directSFT100%/warmRL胜MOPD亦保，不授合并必胜。 仅报告上述局部设计/审计，不因方案名制造书稿差额。[非作者首次必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Catastrophic Overfitting is Weight Drift the Training Loss Cannot See](https://arxiv.org/abs/2611.06082)

exact-v1§3–6：ResNet/CIFAR等joint clean/adv coupling另增三forward，BNrecalibration为EMA效果条件，vanillaFGSM EMA也可能漂移。informal drift命题非网络全局定理；4/4/3seed，某崩溃validation未见test失效，CIFAR100/TinyImageNet guard未触发，收益不能全归reset。局部图像反例不外推LLM safety或普适回退。 [非作者首次必要与独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。限定结果不改变长期机制判断，故仅报告。

### [Reward Budgeting Reduces Premature Convergence in Reinforcement Learning for LLM Reasoning](https://arxiv.org/abs/2611.05942)

exact-v1§3–5：减minimum/居中/all-equal跳过；binary/独立onpolicy且未clipped scorefunction才对应finiteG凹目标，generalreward asymptotic不借给G8，实际clip/KL非exact目标。两模型math协议一边accuracy一边pass@8，8responses非训练seeds；主单seed/plateau与checkpoint口径未披露，不授渐近最优、同compute或entropy无用。 [非作者首次必要与独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。限定结果不改变长期机制判断，故仅报告。

### [Pathwise-Budgeted LLM Routing: Online Allocation with K-Bit Tail-Cost Learning](https://arxiv.org/abs/2611.05835)

exact-v1§3–6：ledger越线后停后续，但crossing call仍可超剩余且计成功，非硬不超支；thresholdhead/envelope需calibration/localtail/gridcoverage，非联合adaptive controller pathwise保证。warm日志排testbudget，五replicates共享warm数据、cell相关，更finegrid覆盖可退；仅所读MATH/GPQA与固定prices/horizon，不授commercial router/理论最优。 [非作者首次必要与独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。限定结果不改变长期机制判断，故仅报告。

### [Give the Drafter a Second Chance to Guess: Parallel Reconsideration for Speculative Decoding](https://arxiv.org/abs/2611.05724)

exact-v1§3–6/8：self-query修当前feature，onepass仍长tree，按可恢复性/到达概率/uncertainty bid有限额外pass。coforward低费只在memory-bound小batch余量，不是免费；混合深度KV训练/serve、子节点仍过globalcut/target verifier。三8–12B target/H200/SGLang/batch≤16，largerdrafter acceptance升却更慢，不用acceptedlength签净收益或全trafficSLO。 [非作者首次必要与独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。限定结果不改变长期机制判断，故仅报告。

### [When Are Two SAE Latents the Same Feature?](https://arxiv.org/abs/2611.05655)

exact-v1§3–6：decoder/activation/causal geometry与entropy ε定义transport，Pjk/aj与Pjk/bk不等，低cost非语义身份/相同因果作用。bootstrap重算两marginals保协方差，不能token独立抽；fixed SAE/字典/ε、正energy/iid document矩条件，seedvariation另算。四小模型有限topic结果非全同向，不由渐近coverage授rare-doc小样本准确。 [非作者首次必要与独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。限定结果不改变长期机制判断，故仅报告。

### [C-GRPO: Conformal Group Relative Policy Optimization](https://arxiv.org/abs/2611.05591)

exact-v1§4–5/AppD.1–2受影响理论深入：Eq6 ceil((n+1)(1−δ))截n破lowerbound，n1/δ.1连续APS反例coverage仅1/2；code firstsuccess离散/失败atom1破所称均匀rank上界。meanaccuracy改善不推出score FOSD，π0各题.5对π1六成1四成0、k4低分概率.75→.6。实际loop同cal选δ/无多重修正/漂移，建议方案不倒填已跑保证。仅保原协议4–8B有限点估与adaptivebudget；中心保证争议隔离不入Books。 [非作者首次必要与独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。未把理论反例升级为否定全部工程实验，Books暂缓。

### [Visual Token Routing: Learning to keep tokens that matter](https://arxiv.org/abs/2611.06854)

exact-v1§2–4/6：MLP Bernoulli gate保position/text/actions，周期fullanchor，Qwen3.5-2B联合action CE/full/blind参考；非纯pixel-diff或免visionencoder全部费用。CUA-World/OSWorld有限任务、36game heldout录制nextaction非live成功。weighted Ldeg与unweighted ratio非同一约束，全局最优/unbiased离散梯度未证，未引用未匹配配置的speed倍数。 [非作者首次必要与独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。限定结果不改变长期机制判断，故仅报告。

### [Same Layout, Different Count: What Number Words Do Past Ten in Text-to-Image Models](https://arxiv.org/abs/2611.06840)

exact-v1§3–8：order只在counts不同pair计方向，需保ties/幅度、人校loosecounter与newseed/无关措辞控制。五T2I/up-to30/单object，densecrowd人计数仅moderate agreement，sampler/resolution/量化不同非架构排行榜。CLIP读出number非denoiser真控制，noisedgrid可改善但伤图像质量，不作免费生成替代或>10普遍失灵定律。 [非作者首次必要与独立证据](../_sources/daily-20261106/MODEL_STANDARD.md)。限定结果不改变长期机制判断，故仅报告。

### [When File Ingestion Misleads Language Models: Measuring and Mitigating Divergences in Office Documents](https://arxiv.org/abs/2611.05806)

exact-v1§3–7受影响深入：10extractor markerfixture不等全通道完备，Oct2026八product400trials只当时协议，不作最新生产排名。更强对照为同三LM只换extractedtext/cleancontrol，空间换序未含该控制；任务需声明哪份view是authority，raw/XML不天然恶意。防御Prism是文档mediator、不同于06343自教Prism；static仅部分DOCX/XLSX，renderer oracle/共识仍会错，checking可绕raw且放过整行换序、小字复杂背景未验，28variant通过非普遍防御。193benign中5flags含真实benign divergence；static约.5ms与oracle约12s不同路径，不授全Office亚毫秒。Ch72新增默认view→实际extracted evidence信任转换、完全中介条件/歧义隔离和费用；SAVE/完整自读与root R14实际POST通过，不保存或执行payload。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Do unlearning algorithms learn the right features?](https://arxiv.org/abs/2611.06681)

exact-v1§3–6/C–G：有限输入/可微loss/非零gradient/只更新linearhead下，单步后归一差和=未中心化Gram差平方，中心化差仅下界；shortcut/XOR构造有小init/gradientflow等条件，非所有遗忘必须重训。ViT-Tiny/CIFAR20%删除、手工超参扫；partialrelearning新head训练重新给一半forget样本，不是无数据LLM泄漏。model-defined feature匹配非完整Gram，oracle retrained响应注入非部署算法。仅保限定线性/人工适配反例，未升级一般隐私认证或长期重训定律。 保有条件新证据，不把局部/强假设实现变成全生命周期通用规则，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Fingerprinting the Dispatchers behind Distributed Model Extraction](https://arxiv.org/abs/2611.06661)

exact-v1§3–5/9–15：occupancy/ring/hand-off与主动延迟watermark仅共享dispatch线索，非恶意意图。T4/vLLM小模型自造client与Chutes三一小时窗注入campaign，accounts替keys，blindring全失败；生产背景不是实际滥用抓获。良性共享队列同报警、jitter/pinning/openloop可规避，55–61%吞吐代价只在绑定quota且并发稀缺条件；需人工/content复核，不能自动封禁或迁统一阈值。 保有条件新证据，不把局部/强假设实现变成全生命周期通用规则，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Enforcing Accountable Disclosure in Confidential AI](https://arxiv.org/abs/2611.05971)

exact-v1§4–6/8/B–C：MIR confine/DeclaredValue一次消费、TEE同log身份与snapshot/nonce/用户序号绑定；声明不等同意、reason不等正当。信provider/TEE/serializer/sinks且ledger不可clone/rollback，排sidechannels/混用户/并发interference，corde-rs未完整验证I1。AppWorld723 sequential每臂一次均96成功，平均+.44%不授高成功生产Agent；877commit/s与7300task并发折算非实测并发，p256尾延迟恶化。特定TCB部署合同/成本保报告，不写成全能力安全架构。 保有条件新证据，不把局部/强假设实现变成全生命周期通用规则，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Airlock: Bounding the Multi-Agent Blast Radius via Selective Online Containment](https://arxiv.org/abs/2611.06727)

exact-v1§3–6/A.6/C/G：live graph投影/holds+revoke，laminar子类maxflow不等任意grouped cut多项式。定理明确non-adversarial faults/trusted non-Byzantine controller、true X0/complete mediation/F-AI-R-J全到τ1，才保随后gateway commit；不保alert→τ1、不回滚既有effect或修memory。强spread收益属整selective tier非单maxflow。63logicalsite lag52–91s、22run无一到τ1且仅1/22 postalertclean，zero postτ1 leak空真不算scale成功；仅报告该故障模型条件机制/失败，不授对抗Agent或云规模保证。 保有条件新证据，不把局部/强假设实现变成全生命周期通用规则，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [From Pixels to Actions - Towards Native Vision-Language-Action Policies](https://arxiv.org/abs/2611.06918)

exact-v1§3–6：stride32conv入2B VL、30step actionchunk/默认10Euler；同NEO skip-v-end较可比，缩backbone/不同预训模型非等compute去encoder因果。LIBERO-Pro弱结构迁移、实物三task小样本无CI；3090两step更快却所有成功率用10step，不能拼同质量。约9928h数据与多阶段训练全计，非普适去tower优势。 保有条件新证据，不把局部/强假设实现变成全生命周期通用规则，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Motion-guided Contrastive Regularization For Latent World Models](https://arxiv.org/abs/2611.06901)

exact-v1§3–6/A：Cube-RB仅换远背景保动力学，motiondistance/同episode候选保prediction+SIGReg，非删除regularizer。同架构/数据局部消融支持互补但DINO baseline可更强；offline flow40候选预处理收费。50initialgoal/单eval seed，LIBERO只goal位置不是官方完整任务且初始达标处理不同；动背景/actioncoverage/长horizon未解，不推所有JEPA或真实机器人成功率。 保有条件新证据，不把局部/强假设实现变成全生命周期通用规则，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Where to Connect? Boosting MLLMs via Dynamic Gated Pathways across ALL ViT and LLM Layers](https://arxiv.org/abs/2611.06844)

exact-v1§3–5/A/B/D/F：各ViTpatch缓存，answer前glimpse查CLS并写visualsegment，非已证每answer token重新route；dense weighted访问不是稀疏省算。Vicuna7/13B两PT/SFT都训练LLM，entropy是batchaverage非逐sample硬均匀。部分13B benchmark退，新增约5.29%/4.27%参数与FLOPs，无统一walltime/shape/seed，不授architectureagnostic效率。 保有条件新证据，不把局部/强假设实现变成全生命周期通用规则，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Context-Aware Autoregressive Image Generation for Emerging Reasoning Properties](https://arxiv.org/abs/2611.06838)

exact-v1§3–5/D：MAR denoise后按anchor相似选，scale-wise只末尺度分组；末尺度多step增费，需同预算random控制。VAR用SAR-order retrained共享checkpoint，非推断only全无训练；H100/BF16/batch1同4step SAR/random时延近同，但4step较1step慢，不拼4step质量和1steplatency。多个任务分项混合，judge长prompt+.5非视觉规划证明。 保有条件新证据，不把局部/强假设实现变成全生命周期通用规则，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Open-HumanScale: An Open Recipe for Scaling Human and Robot Experience for Embodied Foundation Models](https://arxiv.org/abs/2611.06817)

exact-v1§2–6/8：50kh ego统一16D但估动作/caption有噪；100→50kh batch512→8192/预算随scale、按各条件挑best checkpoint非固定compute law。Vanilla实物OOD40trial，Goal换Cosmos backbone/robotmix，不能全归人体视频。Goal测试仍给heldout demo goalimage，zero-shot不是无robot训练/无目标信息；配比重采样改善不混入原20→30.5。有限stageprogress不授长任务可靠/普榜首，未采PhyAI倍率。 保有条件新证据，不把局部/强假设实现变成全生命周期通用规则，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [VA-TDM: A Unified View for Improving Few-Step Diffusion Models by Velocity Adversarial Distillation](https://arxiv.org/abs/2611.06796)

exact-v1§2–4/6/C：A-form cleananchor moment与B-form Gaussianpath score s>0不同，equilibrium需regularity/realizability/exactteachercritic，不授收敛。实践stopgrad critic不继承完整exactgradient；warmup/teacherODE/训练成本不因无推断overhead消失。SD/FLUX四NFE局部指标有退，losscoeff随累积消融变，100→4NFE非25×端到端；十prompt影音人研不授总体胜。 保有条件新证据，不把局部/强假设实现变成全生命周期通用规则，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Verifier-Guided Self-Consistency: Test-Time Reasoning with Imperfect Generators and Verifiers](https://arxiv.org/abs/2611.06606)

exact-v1§3–4/6：learnedQ另训、Q^α近似不继承理想exactweight，finitecap fallback α1约46%并非稀有近exact。小1.5–4B/五任务sampling seeds，N=C5对SC25只是nominal近预算；TFLOPs假定共享PRM24层/两4层分支非实测runtime，排Q训练费，弱错配verifier可少益。 仅保有限机制/诊断，不为新命名或局部指标添长期配方。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [TailSteer: Trajectory-Tail Steering for Drift-Resistant Multi-turn Image Editing](https://arxiv.org/abs/2611.06741)

exact-v1§3–5：自rollout过滤mask非humantruth/datafree，单refinedmodel推断不需base切换但训练/筛选有费。四backbone/8H100 BF16、10turn百图主评，20turn仅qualitative；Klein drift改善伴MSE/EdiVal退，Qwen某onset亦退，不授所有edit无损。早anchor/新edit两个轴，有限消融非所有compute同。 仅保有限机制/诊断，不为新命名或局部指标添长期配方。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL](https://arxiv.org/abs/2611.06518)

exact-v1§3–5/E/G：phase是训练步warmup非视频时相，memory在reference run相关表冻结到下run，不在线改rewardmodel。VideoAlign兼objective/reference/mainmetric非独立emotiontruth；同EmoReward名三base配置不同，contextmemory缺matchedglobalcontrol。SNR*只是coefficientvariation非gradientSNR，18人30prompt descriptive无cluster显著性，不授上下文权重唯一因果/自动rewardtruth。 仅保有限机制/诊断，不为新命名或局部指标添长期配方。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Detecting Silent Action-Interface Mismatch with Calibrated Relational World Models](https://arxiv.org/abs/2611.06653)

exact-v1§3–10：改recordedaction但保factualnextstate是关系不一致，非反事实physics。matched empiricalFPR下conditional recall65.66高于joint60.96，jointlocalization是另一指标；calibration cutoffs不等test同FPR/noalarm安全。LIBERO重复partitions非新轨迹，offset/temporal/DROID/HYDRA及simfallback多失败，exactrepair0/10，不授跨robot自动remap。 仅保有限机制/诊断，不为新命名或局部指标添长期配方。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [MKD2World: A Typed Spatial MarkDown World Model For Web Agents](https://arxiv.org/abs/2611.06544)

exact-v1§3–5：synthetic HTMLrender/real截图伪标不是任意UItruth，EleF1约28/26与format约98完全不同。Qwen9B actionpredict后digest/候选多call、agent另TSMawareFT，+14.67pp不全归表示。Mind2Web仅稳定筛109/300、VWA异协议；TSMaware独用与DeepSeek有退，预测TSM非真实执行后观察，静态不覆盖动态media，成本未matched。 仅保有限机制/诊断，不为新命名或局部指标添长期配方。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Entropogram-guided Visual Realignment Decoding: Capturing the Rhythm of Multimodal Reasoning](https://arxiv.org/abs/2611.06415)

exact-v1§4–6/A/B：有限step窗口/自身均值与ΔH触发，原attentionfeature加回residual，不是再取外部证据或rollback。onset错误对齐非blind detector precision/causaltruth；三backbone21/27改善仍LlamaPOPE退、对抗修408翻坏454且format变差。四5090局部ms/token与另一策略吞吐不同口径，非通用≤5%开销。 仅保有限机制/诊断，不为新命名或局部指标添长期配方。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [NanoKV: High-Ratio KV Cache Compression for Autoregressive Video Generation](https://arxiv.org/abs/2611.06377)

exact-v1§4–6/A–D：NanoKV仍重建全维，Fast另训Q/K/V/outputmaps且敏感位置fullread/LSE合并。三ARvideo/A100、主quality单seed，PSNR相对原rollout非physicalGT。32×仅coeff，含元数据有效压缩更低，Fast三模型speed1.06/1.04/.98；不是全HBM/通用提速。codec/Keyalignment/低维适配有天级费，Matrix无Keyalignment，长rollout误差累积。 仅保有限机制/诊断，不为新命名或局部指标添长期配方。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [RDT-3D: Resolution-Decoupled Training for High-Fidelity 3D Geometry Generation](https://arxiv.org/abs/2611.06141)

exact-v1§2–5：训练512 guidance来自量化GT而非upstream生成，推断仍Hunyuan/TRELLIS coarse→refiner，不是无train/testshift。300K对齐manifold数据、8B200 BF16训练额外费；ICP后CD/Fscore消globalpose误差，非绝对pose/topology保真。samearch resolution/jitter局部对照支持，跨published非等data，CI/latency未明，不授512普适最优或便宜高res。 仅保有限机制/诊断，不为新命名或局部指标添长期配方。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [ReactWorld: Structuring Interaction Responses for Embodied Video Generation](https://arxiv.org/abs/2611.06120)

exact-v1§3–5：heads读noisyvideo，object f(dynamic)−f(0)、temporalbias只固定localwindow；仅初图+instruction，无显式外部actiononline，内部未来时空反馈不是因果worldsim。Wan BF16/8H100/16FPS为视频播放率非生成速度。sameinit/databudget消融较直接但未全compute匹配，category/quality有退，human若干p>.05，2Dfield非3Dphysics/robot安全。 仅保有限机制/诊断，不为新命名或局部指标添长期配方。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Grounding in the Dark: Text-Only Training for Zero-Shot Video Temporal Localization](https://arxiv.org/abs/2611.06149)

exact-v1§3–6：textonly训练decoder后换等维vision失败，NER用200K textentity memory映射非globaloffset。主/简化encoder与view配置不同，局部NER恢复仍低pairedvideo；synthetic时间任务与真实video差不全归modality。无benchmark video训练不等无标签：k按各benchmark labelledtrain dev选；transductive C3仅敏感性对照，不授全zero-shot或gap消除。 仅保有限机制/诊断，不为新命名或局部指标添长期配方。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [SleuthVLM: Do We Really Need Audio-in-Video for Omni Video Understanding?](https://arxiv.org/abs/2611.06083)

exact-v1§3–4/6/9/13：主VLM mutedvideo+一次ASR/ForcedAligner，omni/audio_caption另工具/模型不同。medium删transcript大退/删wordtime小退较支持索引作用，跨模型75%不证明omni训练损推理。H200 shard/16并发，302h转录113min为独立预处理、等待排budget，64frame contactsheet算1image；不授完整SLO/同费胜或日志未见泄漏=训练无污染。 采用有限选择与反侧，未确认需要改写既有长期论证，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [RouTex: Multi-reference 3D Texture Generation by Reprogramming Rotary Position Encoding](https://arxiv.org/abs/2611.06070)

exact-v1§2–4：多view region/type fractional地址，至少frontreference；无新增RoPE参数仍全模型flowmatch训练。200K资产/8B200/32h，475 heldout、同mesh及统一ambient lighting对照，四ref对singlefront信息不同；KID弱TRELLIS2。DGA量化差小且去项KID更好，17%速度无完整配对不外推，无front/未知相机未测，不授trainingfree或普遍纹理优胜。 采用有限选择与反侧，未确认需要改写既有长期论证，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [RI-Prune: Relation and Information Aware Visual Token Pruning for Multi-Image Vision-Language Models](https://arxiv.org/abs/2611.06047)

exact-v1§3–6：一次projector后prune、每图quota与prototype；LOI/LOD是置零后firstgoldoption logit，非jointsubset因果信息。三VLM四MCQ，低保留率质量退且LLAVA/TempCompass有更强对照；图均quota可错失集中证据。Qwen2.5 7.3×是FLOPs、时延8.135→5.124仅1.59×，selection.920s非prototype.0044s总费，不授无损/毫秒级全prune。 采用有限选择与反侧，未确认需要改写既有长期论证，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [DecoupAttn: Decoupled Sparse Attention for Training-Free Acceleration of Video Diffusion](https://arxiv.org/abs/2611.05917)

exact-v1 PDF§3–6/B–D：固定block替近似残差、每步assign/统计而非完整recluster；offline Lagrangian只解可分proxy非全模型最优。十模型cal≤16/val8/test8–39单seed，density含padding且基线最小可不同，densebackend亦有floor。H800/BF16/b1 DiT均1.31×非E2E；校准5.3–19.6GPUh/model约2.1k–23.7kvideos摊回，在线/离线文字张力不抹费用；不授dense等价/零校准。 采用有限选择与反侧，未确认需要改写既有长期论证，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Decompose the Distillation: Interpretable Single-Pass Guidance for Diffusion Models](https://arxiv.org/abs/2611.05755)

exact-v1§3–5/E：双LoRA residual不写回，split精确需realizability/多scale/globalzero，非有限模型保证。ImageNet DiTXL 25grid，Core极端比opaque差、Full才补回，match是单侧δ非等效，headline部分选参重叠且untuned仍失败。8A100训练48GPUh/34M参数，A100/b1 1.93×不恰2×或应用E2E，teacher两forward与高scale误差仍收费。 采用有限选择与反侧，未确认需要改写既有长期论证，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [NitroFusion2: Bringing Adversarial Loss to the Text Stream of Multimodal Diffusion Transformers](https://arxiv.org/abs/2611.05648)

exact-v1§3–5/A：同pass text/image head、每step只sample一cue不是七backbonepass，但judge/head仍训。100K ZTurbo reference+Qwen caption非自然独立真值；8H100/20k训练，textonly某metric胜joint、typography单cue可胜all。1NFE不等8×E2E，2step部分仍低teacher、diversity退，硬件推断shape/precision/seeds未披露，不授一步无损。 采用有限选择与反侧，未确认需要改写既有长期论证，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [From Tokens to Trajectories: Parameter-Efficient Continuous Adaptation of Unified Multimodal Models](https://arxiv.org/abs/2611.05451)

exact-v1§3–5/7–8/A：冻结原weight不等函数不变/免训练，共享teacherVAE/latenttime但各自textencoder。6M数据/8H100训练，GenEval退.04/.03而FID改善，99.7/99.5%平均理解保留非每项等效。fullFT提升生成可损理解，CFG正文/附录口径不合不补可执行recipe；推断7→8s/5→7s非加速，不授通用无损转换。 采用有限选择与反侧，未确认需要改写既有长期论证，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Beyond Infraction Scores: Failure-Boundary Profiles for Closed-Loop Evaluation of Driving and Robot Navigation Agents](https://arxiv.org/abs/2611.06453)

exact-v1§3–5：Pgo和competence分母不同非Pclean|go，certificate为声明geometry/flow约定非物理不可能；condition/nominalgap与真实gap分开。7driving/3warehouse family有限sim/少seed，exclusion影响分母、重叠CI不排位；FT可提高passable同时15/15stop→0而总体DA升。仅评价拆分，单robot版本/缺部分runner不支持实车安全或生产阈值。 采用有限选择与反侧，未确认需要改写既有长期论证，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Time-to-Goal: Learned Temporal Metrics for Long-Horizon Planning with JEPA World Models](https://arxiv.org/abs/2611.05847)

exact-v1§2–3/5/A：offline triple margin小MLP/scale学相对时间排序，非剩余步数/最优可达概率；Eq9理想映射非injective时最多pseudometric；AppA norm下界clip不授严格metric身份。四sim50任务/3plannerseed，Cube horizon4→2使32→63.3不能纯归cost；densecost Cube4%退、hierarchy另环境更强。轨迹绕路/模型误差/支持未修，每candidate metric/离线编码训练计费，不授flat普优或物理机器人。 采用有限选择与反侧，未确认需要改写既有长期论证，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Reinforcement Learning Enables Scaling Generalist Robot Policy Improvement](https://arxiv.org/abs/2611.06905)

exact-v1§3–5/C/D：π0.5 FSFT/冻结policy BoN/OGPO比较，task数增加每task20rollout故总online数据亦增，非纯固定data多样性。Molmo相近objectscene可益但forget仍在；LIBERO≤64 task无unseen正泛化，仅少忘。4GH200/多小时sim，BoN32每step146→511ms、少gradient非完整成本同比省；全manipulation、筛base可行任务，不授generalist RL普适scale law。 采用有限选择与反侧，未确认需要改写既有长期论证，故仅报告。[唯一非作者必要与独立证据](../_sources/daily-20261106/AI_STANDARD.md)。

### [Perceptive Humanoid Motion from Simulation](https://arxiv.org/abs/2611.06908)

exact-v1§III–V：人工task prompt/keyframe/waypoint、旧humanmotion tracker，非humanfree；150frame生成/已commit15frame续写与物理tracker约束不同。300h/1000homes合成耗250H100×48h，91%仅六单task/六real环境，chain真机一房间均70%。主/下层训练与RTC有耦合，接缝条件非安全证书，不授无限skill/全端低成本或通用91%。 所述局部条件不推出新的通用部署规则，故仅报告，不为方案名扩写长期章节。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Rethinking Self-Repair in Code-as-Policy Agents: What Drives Retry Success?](https://arxiv.org/abs/2611.06863)

exact-v1§3–6：无图像state/Coder，失败后reset原scene重写程序非postfailure物理恢复；14label编译guidance无另critiqueLLM。252storedfailure中部分scene与dev重叠，compiled胜resample但differentlabel/fixed不显更差不证明等效/trace永无用。任务冲突与pose有退，independent新scene overall差调整p.13不授更好；条件recovery@5非总体pass@k。 所述局部条件不推出新的通用部署规则，故仅报告，不为方案名扩写长期章节。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Where Is VLA Inference Time Spent? Bottlenecks and Optimization Interactions Across GPUs](https://arxiv.org/abs/2611.06710)

exact-v1§3–6/8/A/B：七VLA四GPU-host，只model到action median，不含CPU图像预处理与控制回路，部署通信另留预算（计时含host-to-device），非全E2E/P95；backend/host不同非纯架构因果。29/32组合百分比过乐观，randomprune仅测latency不保accuracy，quant误差阈非任务成功。多CUDAgraph池可加11–13GB、compile数分钟/Thor可慢，50ms模型加preprocess就失预算，不授连乘或普适硬件排名。 所述局部条件不推出新的通用部署规则，故仅报告，不为方案名扩写长期章节。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Which Physical Tactile Cues Matter for Contact-Rich Imitation Learning? A Controlled Real-Robot Study](https://arxiv.org/abs/2611.06673)

exact-v1 PDF§III–V：cue前端ResNet/MLP不同、full各自encode，不能纯归物理信息量。三真机任务每配置90trials，57.8→78.9%分母非720独立seed；marker flow合计67/90、full71/90；逐任务各取最佳单cue时full每task仅多1成功，不宣显著融合胜。stage归因qualitative无forceGT/直接干预，单sensor/少任务/训练重复未披，不授跨sensor/力调节因果。 所述局部条件不推出新的通用部署规则，故仅报告，不为方案名扩写长期章节。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Compounding Physical RSI: Turning Execution Failure into Inherited Capability](https://arxiv.org/abs/2611.06654)

exact-v1§3–8：统一episode谱系、reference divergence与线性weight sweep后全task选择是提出流程；插值不保证技能保留、无推断增费不等训练搜索免费。RoboDojoSim42task整体SR20.70%，seed0已选参、仅1/2heldout；13公开policy预算不matched。未给细粒度ablation/逐代retention曲线/完整成本，不授每部件因果、代际单调或真机recursive自改。 所述局部条件不推出新的通用部署规则，故仅报告，不为方案名扩写长期章节。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [Robocasa-Mem: Benchmarking Environment and Process Memory in Long-Horizon Mobile Manipulation](https://arxiv.org/abs/2611.06475)

exact-v1§3–6：九RoboCasa任务设计相似当前obs/不同history，非逐sample pixelidentical；SCR分母与SR/各stage不同。HMAP另planner/geometry/learnedqueries非纯memory因果，CanRecall与两scheduling SR仍0，pending obligations未解。真机只一transport任务每法10trial，8/10非九任务一般80%；少seed/无latency，保行为史与检查点配对而不授symbolicmemory普遍调度能力。 所述局部条件不推出新的通用部署规则，故仅报告，不为方案名扩写长期章节。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [$A^3$-VLA: Automatic Perception-Guided Attention Alignment for Robot Manipulation](https://arxiv.org/abs/2611.06447)

exact-v1§3–5：interaction时刻/静前动后变化+SAM2伪regions，背景/相机有假设；attention mass软下界不是推断硬mask或真实因果解释。π0等同recipe局部component消融有益，real A3π0 .76对π0 .55/π.5 .62不同backbone不能混同模型增益。8H200/离线label额外费、无多seedCI，sameupdate快不等wallclock省，不授自动truth或普适增益。 所述局部条件不推出新的通用部署规则，故仅报告，不为方案名扩写长期章节。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [RACE: Calibrated Cumulative Scoring for Rollout-Free Robot Policy Checkpoint Selection](https://arxiv.org/abs/2611.05838)

exact-v1§3–5/A：successful reference近邻/actiongroup distance设阈，reference后偏离衰减不拟合真实offreference恢复；阈/eligiblepairs是前提。八sim任务多checkpoint真实rollout给ranking，建参考/验证非研究零rollout；real评分task-specific；所读未给独立冻结选参路径，不授无调参。ρ.83/top1hit.44是相对筛选非绝对success，caption24-v-正文22不采该数，不替真实部署验收。 所述局部条件不推出新的通用部署规则，故仅报告，不为方案名扩写长期章节。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

### [ELA: End-to-End Latent Action Policy Learning from Video Demonstrations](https://arxiv.org/abs/2611.05571)

exact-v1§3–6/B：未来frame只训练IDM，policy部署当前obs；actionfree仍需decoder robotlabels。naivejointcollapse后两alternatingpasses各冻结并DINOreference对齐，目标FT再冻结IDM/decoder，不是全程同梯度。LIBERO三run有效数据与DP不齐；真机overall.70对DP.48，而alignment.83→.45仅subset。IDM参数数排DINO/FDM/policy与预训，MSE不是任意策略理论下界，不授无标签控制/全跨embodiment语义。 所述局部条件不推出新的通用部署规则，故仅报告，不为方案名扩写长期章节。[唯一非作者必要及独立证据](../_sources/daily-20261106/CL_STANDARD_A.md)。

## 5. 缺口与下一步

来源扫描/题摘分流、184家族相应必要证据、Books决定/三处实际写入、全部实际采用与日级复核的普通待办为0。以下仅为本窗终态保留项；没有用外部保留替代普通未读，不再扩源。分工及真实停止见[canonical](../_sources/daily-20261106/RESEARCH.md)。

本窗外部保留项如下，均不支持正面证据、Books、无遗漏或性能/安全保证；不列为确定本窗候选，也不以辅助搜索无命中归零。原始入口已到本次安全停止范围，后来材料只重开对应项：

1. Google Research Pubs：缺Nov05可复查新增/公开切片。当前年序页仅年份，Blog已查不能代Pubs；恢复需官方本日列表、带可核公开日的相关原文或等价官方记录。
2. Meta Research/Publications：当前壳/不可用，缺本日相关身份与正文。恢复需可读官方Nov05列表/原文或可用内置浏览器，不扩全机构历史。
3. [Zero-Shot Coordination among LLM Agents](https://arxiv.org/abs/2611.06409)：具名旧workshop线索已落[官方forum HHPbQlyA7Y](https://openreview.net/forum?id=HHPbQlyA7Y)，但forum challenge、官方notes API403，无法核其真实公开日期/相应旧core。本次arXiv日组不能抹掉该早body信号；需同身份可核官方公开字段与body，或有日期的重要差额说明后才判Nov05资格。
4. [Reasoning over Non-Parametric Memory in Multilingual LLMs](https://arxiv.org/abs/2611.06715)：具名[官方forum YRIZHkrCpp](https://openreview.net/forum?id=YRIZHkrCpp)身份存在，公开日同受challenge/API403限制。不能用二手日期或COLM名代首次；恢复只需该精确身份的官方公开日期及body/重要差额。
5. [VAR-Q](https://arxiv.org/abs/2611.05380)：作者UCSB表C180指2025BiVision前身、C190列2026新版，但前身body与新版差额公开日尚不能恢复；具体workshop域已重定向无关站点，已停止，不跟随。不能把全v1武断判旧，也不能把全部内容计Nov05。恢复需前身原文加可核新版本扩展/公开日期，或作者有日期的明确修订说明，不先读全Methods或重跑旧日。

中心争议保留（不是访问故障）：[Auditable Unlearning](https://arxiv.org/abs/2611.05866)的adaptive有限sampler不继承fixed-proposal精确分布保证，且反向AUROC处理冲突。原件和受影响深入已足以识别争议，当前不采用其删除/privacy中心保证或进入Books；概念四轴只作为提出的区分。重开正面保证需作者给出匹配真实adaptive有限算法的证明/修正、消除指标方向漏洞及独立holdout校准的威胁评价，并明确删除定义；可接受明确勘误、精确新版本或可核独立验证，不要求无关全附件/可选代码。此前有限边界和反证不删除，不把普通未读移到此项。

第二项中心争议：[FlyHash Memory](https://arxiv.org/abs/2611.05791)把同k称matched active/output bits，但m维k个1的位置编码与k维signbit的物理存储不同，原文自己的dense/sparse字节数亦非parity。当前不采用quality-per-bit中心优势、不入Books；恢复该正面比较需明确code width/index存储/bit-v-byte口径，在相同物理资源、任务与查询条件下重报，或可核精确勘误/独立对照。具名(m,k,representation)局部结果与HNSW反侧仍保留，不将整篇伪排除。

两项受影响字段不采用而非整篇关闭：[TouchéWorld](https://arxiv.org/abs/2611.06061)的Q3 Hard均值与子项/重复表冲突，待作者更正或逐clip可核判定才恢复该数字；[PEARL](https://arxiv.org/abs/2611.05842)§7.2 Prop3(a)的lowerbound与选择规则方向/同σ精确μ反例冲突，另任意fixedpolicy与d/s声称超过所用假设。现仅采用受控partialflip经验，强理论不作为正面依据或Books；恢复须精确修正命题/假设和证明，不要求全篇/代码。已完成的受影响核查不改写成普通未做。

第三项中心争议：[C-GRPO](https://arxiv.org/abs/2611.05591)的截断orderstat/ties与所称coverage上下界不合，meanaccuracy改善亦不推出score FOSD/预算单调；实际同cal选δ/复用/漂移与建议多重修正不同。当前仅保原协议adaptivebudget实验，不采用精确停止/单调保证，不入Books。恢复需修正边界/ties与命题、给出匹配真实adaptive loop的有效保证及修订协议评价，接受明确新版本/勘误或可核独立验证，不要求无关旧版/可选代码。

窗外线索（不扩本窗、不启动旧日）：06380拟用拒答压缩core最迟作者实验室Jul1已公开；06859同body article availableonlineOct8、Nov05仅affiliation；05385同core在Oct21官方Zenodo；06244同core正式PMLR出版字段Sep29；06065同core ACL正式页只给October2026，足够排窗但不补造月内日。这些字段/上界不冒称全球精确first，原件与有效阅读保留。06206本次重要证据修订已在§3–4明确收窄采用，不再重审旧版全篇。上述精确资格与纠偏依据见[复核R9](../_sources/daily-20261106/REVIEW.md#r9-具名早正文与修订的有限处置)。

## 6. 复核

复核者：root（非Report作者）；nov06_org_west、nov06_org_china为具名互斥集合的非Report作者必要/独立reader。

结论：通过

root R16日级验收包含此前全部分批必要与实际采用。root已核本次来源主题/实际停止、首批准入、具名日期/修订纠偏及实际Books写后；184候选独证与实际采用范围由同一sole reader分批闭合，不要求root第三遍Methods。181 arXiv的互斥必要集合为China70、West68（原69身份移出旧06859）、MODEL24、root另7、首四4与low8；机构3另核。China两机构ERNIE/BYOB及West首四的真实Report采用亦已补核，Cyber由root既成actual核验。三实际Books单段及邻接/末注由root R13/R14核过，五具体已有覆盖均检查实际承载论点，不按主题相似或缺论文名造差额。

贡献前排除20项分层抽核15项：首批05389；CL的06812/06414/06170/05862；AI的05726/06687/05841/05586/06629；多模态的06748/05893/06881/05567/06768。未独立重读的5项为06639/05896/05895/06914/05512；不将抽样称全量AB验证。漏收06496/06078/06247已决定性补读后局部纠正；05385撤销按语言领域误排，但旧core不重复计本窗；06380实际POST后来因早core资格撤回，仅撤本轮段落，旧书稿与有效反证保留。发现的术语、分母、计时范围与未披口径均按受影响差额窄修，不推倒有效层。

当前机器检查：184唯一候选URL与184同URL证据段、零缺段/重复，24个唯一本地引用均存在，V3及当日限定diff检查通过；仅验证接口与可判定一致性，不代语义审阅。全部精确读域、独证/实际采用与未核附件见[REVIEW](../_sources/daily-20261106/REVIEW.md)、[West记录](../_sources/daily-20261106/CL_STANDARD_A.md)、[China记录](../_sources/daily-20261106/AI_STANDARD.md)、[MODEL记录](../_sources/daily-20261106/MODEL_STANDARD.md)。未运行artifact或复现实验，不授生产性能/安全、全球首次或来源无遗漏保证。
