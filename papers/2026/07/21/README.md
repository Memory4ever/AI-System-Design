# Daily Research — 2026-07-21

**规范：** V3
**窗口：** 2026-07-20T09:00:00+08:00 ～ 2026-07-21T09:00:00+08:00
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-14T16:01:05+08:00
**补充窗口：** 2026-07-20 ～ 2026-07-20
**冻结候选日期：** [补查前原档案](../_sources/daily-20260721/baseline-before-supplement-20261114.md)
**窗口说明：** 用户授权既有 Daily 遗漏补查，保留原小时窗、原候选完整行和整个旧 §4；新增材料按 Jul20 北京时间完整自然日检查，不搬移旧候选。旧完成与复核声明仅对应原审。

## 1. 结论

本次补查完成，root R57日级独立验收通过。原12个候选完整行及有效证据保持。本次102完整题摘唯一分流为77 arxiv准入/0 G/19 N/4窗前/2必要跨日日期隔离，5个旧exact-v1 DUP另列；加2官方后新增79家族。79项均已有必要证据与Books实际处置：2整合/2已有覆盖/74仅报告/1中心主张争议暂缓；root已逐项实际读回，最后Loopie训练token口径差已保留。Source有界安全终态及全部采用完成，不授具名隔离片Coverage、隔离主张Evidence或全网无遗漏。

实际书稿增量仅两处：QUADS在Ch31分开weight QDQ与activation/engine drift，KAN在Ch16分开scalar-edge可审计结构与质量/成本；两处POST均通过。OpenAI trajectory监测与Precise reviewer uptake由原Ch72/80具体论点承载，未重复写书。新证据中VarRate聚合纠错、DSWorld加速口径冲突、sparse-diffusion级数反例均保留；DDR-SR推理路由仍消费GT的中心执行保证单独隔离，不进入Books或正面性能/机制结论。

以下三段是原小时窗研究的历史结论，919/147/12及其原筛选标准不作为本次102/79分母或本次准入依据；本次也不沿用“同日更强材料覆盖”作为排除新增贡献的理由。

本窗口按 first-public owner 得到 919 条 arXiv 原始身份。逐条读取标题与完整摘要后，冻结 12 个候选；旧稿的 147 个候选不作为新分母，其中 135 个旧候选因只提供局部方法/benchmark、垂直应用或没有改变长期系统判断而降回准入前关闭。原始证据保留，但不在正文候选表继续制造重要性错觉。

保留材料集中在可迁移状态、训练/推理执行计划、跨层资源约束、证据与安全边界。每项都已用旧稿保存的 exact-v1 primary evidence 重新核对机制与反证；没有用标题关键字替代语义判断，也没有把能映射 ROADMAP 当作准入理由。独立复核已经把“来源存在”和“正文已承载”分开，并确认本日唯一正文增量已进入目标章节的训练状态生命期主线。

## 2. 来源覆盖

本次按现行每日组独立补查；注册表生效日期不证明来源在历史窗口尚不存在。实际入口/分页/停止与原响应见[来源记录](../_sources/daily-20260721/SUP_SOURCE_20261114.md)，不继承旧147/919范围为本次筛选标准。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research→Index/RSS1386原items只取Jul20边界；正文DateJul20一项 | 已检查 | 无；有界官网范围不等全球无遗漏 |
| SRC-ANTHROPIC | Research实际listing/default/2的24条跨Sep17→Jun03，Jul24→Jul14；team/Engineering对照 | 已检查 | 所见本日无；15495同身份原正文Jul06已定点核为窗前，不当新first-public |
| SRC-GOOGLE-AI | DeepMind Publications原字节修复后Jul28→Jul15、RSS100；Research RSSJul22→Jul15；Pubs实际JS+category2026仅年份467条 | 受阻 | 独立Pubs没有日级归属/历史日目录；有限恢复不支撑该精确切片零事件，已隔离，不扩467篇全文 |
| SRC-META-AI | Research首查空可读、publications实际unavailable；Blog所见Jul21→Jul9/7 | 受阻 | Research/publications精确历史片未恢复，不能支撑无遗漏；独立Blog检查不受阻 |
| SRC-QWEN | 当前JS的research60/latest19及官方API40原content；逐正文datePublished日期分流 | 已检查 | 所见无Jul20；extra错配不当正文日期，不授全历史无遗漏 |
| SRC-DEEPSEEK | 官网→官方完整Change Log，日期带Jul31→Apr24 | 已检查 | 所见本日无，不扫普通GitHub提交 |
| SRC-MOONSHOT | Platform旧目录首查后恢复官网实际www.kimi.ai/blog，Oct24→Jul16→Apr20 | 已检查 | 所见本日无，不拿2025旧入口当2026覆盖 |
| SRC-TENCENT-HUNYUAN | 精确既有限制CUA会话Stop，不重试/换浏览器/API/他人绕行 | 受阻 | 平台保留片不支持候选、Books、零事件或无遗漏 |
| SRC-ZAI | Research首15条+实际More page2至18条，SSR nextPage3/hasMore=false；Aug14→Jun16 | 已检查 | 所见无Jul20；有限终页不授其他渠道无遗漏 |
| SRC-BYTEDANCE-SEED | Research Blog Jul31→Jul20 Audio→Jul7，Public Papers Jul23→Jul6；Audio原正文 | 已检查 | 本日1项，已Only；有限目录边界保留 |
| SRC-BAIDU-ERNIE | 技术博客→Research All的19条，Nov05→May09越过目标窗 | 已检查 | 所见本日无 |
| SRC-XIAOMI-MIMO | Paper8条最新Jun29；Blog静态More、真实router/chunk→iframe/正文日期；V2.6 Sep22、CodeJun10等均窗外 | 已检查 | 无新增窗内事件；不是所有外部渠道无遗漏 |
| SRC-MINIMAX | EN/CN Blog Jul31→Jun09；旧Agent redirect→CodeResearch→实际llms完整index：12篇techblog正文+1Research index，最早Sep19 | 受阻 | 当前替换index无法恢复旧Agent Jul20片，不由最早新条证明此前不存在；该精确缺口隔离 |
| SRC-ARXIV | registered914/1页仅NAV；12分类主线主题/215相关title补检，102完整AB唯一分流：77P/19N/4窗前/2date隔离；DUP5另列 | 已检查 | 两必要跨日日期不支持候选/Books/零事件；有界停止不授全学科无遗漏 |

新增材料按具体主线机制/边界/证据增量判断；AI for Science和纯领域应用不借通用owner回流，小模型/负面/局部改进不因类型排除。撤回、纠错与修订信号按当前原件处理。原12候选及旧统计保留，不用‘同日更强材料’替代新增家族自己的贡献判断。

## 3. 候选与判断

评分依次为 Design Delta + System Reach + Durability；7～9 分深入审阅，5～6 分标准审阅。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [KernelBench-Verified: Do LLM-Generated Kernels Actually Beat PyTorch?](https://arxiv.org/html/2607.16241v1) | 2026-07-21T08:00:00+08:00 | `INFER-TENSORRT-LLM`；2 + 3 + 2 = 7 | 深入完成 | 仅报告：受限机制案例，不单独改变当前章节主结论 |
| [Let the Data Decide: Supervision Analysis, Capability Trade-offs, and Adaptive Objective Routing in Continued Pre-Training via Off-Policy Distillation](https://arxiv.org/html/2607.16246v1) | 2026-07-21T08:00:00+08:00 | `TRAIN-PRETRAINING`；2 + 3 + 2 = 7 | 深入完成 | 仅报告：受限机制案例，不单独改变当前章节主结论 |
| [LaCache: Exact Caching and Precision-Adaptive Inference for Diffusion Large Language Models](https://arxiv.org/html/2607.16339v1) | 2026-07-21T08:00:00+08:00 | `MULTIMODAL-GENERATIVE-PARADIGMS`；2 + 3 + 2 = 7 | 深入完成 | 仅报告：受限机制案例，不单独改变当前章节主结论 |
| [Mitigating Compiler Fusion-Induced Power Bursts in Mobile NPU Inference as the Battery Depletes](https://arxiv.org/html/2607.16555v1) | 2026-07-21T08:00:00+08:00 | `INFER-TENSORRT-LLM`；2 + 3 + 2 = 7 | 深入完成 | 仅报告：受限机制案例，不单独改变当前章节主结论 |
| [Cold-Start Model Delivery in Kubernetes Inference Serving: An Empirical Study of OCI-Based Distribution and Its Integrity](https://arxiv.org/html/2607.16596v1) | 2026-07-21T08:00:00+08:00 | `PLATFORM-MODEL-REGISTRY`；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY`，[目标章](../../../../books/part-06-ai-infrastructure/59-model-registry.md) 已有 URI/digest/provenance 与 materialization verification |
| [Roomie: Interference-Aware Colocation for Efficient Model Serving](https://arxiv.org/html/2607.16784v1) | 2026-07-21T08:00:00+08:00 | `INFER-SCHEDULING`；2 + 3 + 2 = 7 | 深入完成 | 仅报告：受限机制案例，不单独改变当前章节主结论 |
| [Robust KV Cache Management for LLM Serving under Output Token Length Uncertainty](https://arxiv.org/html/2607.16892v1) | 2026-07-21T08:00:00+08:00 | `INFER-SCHEDULING`；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SCHEDULING`，[目标章](../../../../books/part-05-inference-system/56-inference-scheduling.md) 已有 Future-state Reservation 正文 |
| [Talaria: Session-Aware Serverless Serving of Hundred-Billion-Parameter LLMs](https://arxiv.org/html/2607.17181v1) | 2026-07-21T08:00:00+08:00 | `INFER-SCHEDULING`；2 + 3 + 2 = 7 | 深入完成 | 仅报告：受限机制案例，不单独改变当前章节主结论 |
| [FailureAtlas: A Taxonomy of Failure Modes in Multi-Provider LLM Serving Infrastructure](https://arxiv.org/html/2607.17525v1) | 2026-07-21T08:00:00+08:00 | `PLATFORM-GATEWAY`；2 + 3 + 2 = 7 | 深入完成 | 仅报告：受限机制案例，不单独改变当前章节主结论 |
| [A Training-Memory Regression in MLA Sequence Parallelism: Why Megatron-Core Forbids Absorption, and LAGA -- a Communication-Efficient Fix](https://arxiv.org/html/2607.17644v1) | 2026-07-21T08:00:00+08:00 | `TRAIN-TENSOR-PARALLEL`；3 + 3 + 2 = 8 | 深入完成 | 整合：TRAIN-TENSOR-PARALLEL，[目标章](../../../../books/part-04-training-system/37-tensor-parallel.md) |
| [ExpertPlex: A High-Goodput Disaggregated Serving System for MoE LLMs with Adaptive Persistent Kernels](https://arxiv.org/html/2607.18002v1) | 2026-07-21T08:00:00+08:00 | `INFER-SCHEDULING`；2 + 3 + 2 = 7 | 深入完成 | 仅报告：受限机制案例，不单独改变当前章节主结论 |
| [A CXL Memory Rack for Multi-Turn LLM Serving](https://arxiv.org/html/2607.18141v1) | 2026-07-21T08:00:00+08:00 | `INFER-GPU-MEMORY`；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY`，[目标章](../../../../books/part-05-inference-system/54-gpu-memory.md) 已有 host/CXL/NVMe tier 与 fault/recompute fallback |

| [Seed Audio 1.0](https://seed.bytedance.com/en/blog/from-speech-to-audio-creation-introducing-the-seed-audio-1-0-audio-creation-model) | 2026-07-20 | scene级语言控制与diffusion声学生成分责；2 + 1 + 2 = 5 | 标准完成 | 仅报告：披露架构与接口，不足形成新的codec/loss/对齐长期机制 |
| [Safety and alignment in an era of long-horizon models](https://openai.com/index/safety-alignment-long-horizon-models/) | 2026-07-20 | 分散行动绕过单动作gate，需可暂停trajectory监测；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 已有trajectory风险状态与sensor→pause→独立处置 |
| [QUADS: Stabilizing NVFP4 Reinforcement Learning for MoE via QUantization-error Alignment across Dual Sides](https://arxiv.org/html/2607.15810v1) | 2026-07-20 | 区分可复制weight QDQ与activation engine drift，asymQAT/rollout残差分责；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-RLHF`，[Ch31](../../../../books/part-04-training-system/31-rlhf.md) 低精度误差分责，实际POST通过 |
| [Kolmogorov–Arnold Networks for Small Language Models](https://arxiv.org/html/2607.15525v1) | 2026-07-20 | 小basis可审计不推出强FFN替代收益，多seed/强baseline负证据；2 + 1 + 2 = 5 | 深入完成 | 整合：`MODEL-FFN`，[Ch16](../../../../books/part-02-model/16-feed-forward-mlp.md) scalar-edge与audit/quality/cost分责，实际POST通过 |
| [Relevant and Irrelevant: A Renormalization Group Analysis of Transformer Attention](https://arxiv.org/html/2607.15449v1) | 2026-07-20 | 受控数据相关谱改变attention相对MLP的relevance；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限Markov toy的RG解释不形成可移植的attention选择规则 |
| [Precise but Uncoupled: Reviewer Precision Does Not Guarantee Critique Uptake in Multi-Agent Math Reasoning](https://arxiv.org/html/2607.15388v1) | 2026-07-20 | reviewer detection与下一候选实际修复分开验收；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-REFLECTION`，[Ch80](../../../../books/part-07-agent/80-reflection.md) 已分开触发/读取/反对/修订/accept与原正确候选保持 |
| [Understanding Reasoning from Pretraining to Post-Training](https://arxiv.org/html/2607.16097v1) | 2026-07-20 | 受控预训练loss/数据量与后续RL预算回报的接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限棋局与1B单run的局部law，不能替长期通用预算公式 |
| [Scalable LLM Agent Tool Access in the Cloud](https://arxiv.org/html/2607.15593v1) | 2026-07-20 | SSE返路owner与处理实例分离，session miss/依赖DAG边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：旧session/SSE代理实现与演进owner hint，不改变通用MCP协议语义 |
| [Searching Videos as Trees: Self-Correcting Agents for Grounded Long Video QA](https://arxiv.org/html/2607.16189v1) | 2026-07-20 | tree导航显式backtrack与恢复轨迹训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定树切分/教师恢复示范，不授通用长视频控制规则 |
| [Adaptive Multi-Step Lookahead Decoding for Diffusion Language Models](https://arxiv.org/html/2607.15655v1) | 2026-07-20 | confidence触发与branch分歧决定自适应前瞻深度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：AdaLook启发式前瞻预算，不授正确性/墙时保证 |
| [Debiasing Text-to-Image Evaluation via Implicit Cultural Alignment Reward Modeling](https://arxiv.org/html/2607.15740v1) | 2026-07-20 | late semantic读取early visual与非AR reward的表征/费用分责；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定文化proxy reward，不授生成对齐保证 |
| [Coercion and Deception in AI-to-AI Management: An Agentic Benchmark of Unprompted Escalation](https://arxiv.org/html/2607.15434v1) | 2026-07-20 | authority framing与honest-failure出口改变胁迫/伪成功；2 + 1 + 2 = 5 | 深入完成 | 仅报告：受限评价/干预证据，不授通用控制或因果规则 |
| [Ask Twice, Look Twice: Prompt Echoing Resolves the Question-First Paradox in Vision-Language Models](https://arxiv.org/html/2607.15565v1) | 2026-07-20 | 分开perception steering与answer-position可达性，双侧echo条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限评价/干预证据，不授通用控制或因果规则 |
| [Do Coding Agents Need Executable World Models, Simplification, and Verification to Solve ARC-AGI-3?](https://arxiv.org/html/2607.15439v1) | 2026-07-20 | factorized协议与能力/effort对照，分辨机制必要性与预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限评价/干预证据，不授通用控制或因果规则 |
| [SlotMem: Character-Addressable Internal Memory for Narrative Long Video Generation](https://arxiv.org/html/2607.15772v1) | 2026-07-20 | role-wise slot寻址/保守写与localized同角色读；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部生成/诊断实现，不授通用一致性或因果controller |
| [How Do VLMs Fail? Vision-Operation Misalignment in Compositional VQA](https://arxiv.org/html/2607.16094v1) | 2026-07-20 | causal干预按operation区分FFN/encoding/attention瓶颈；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部生成/诊断实现，不授通用一致性或因果controller |
| [DiTango: Cost-Effective Parallel Diffusion Generation with Selective Attention State Reuse](https://arxiv.org/html/2607.15650v1) | 2026-07-20 | partition贡献异质映射topology并联合选择compute/reuse；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定分区/拓扑的经验复用controller，不产生一般无损或质量界 |

| [When Does Muon Help Agentic Reinforcement Learning?](https://arxiv.org/html/2607.16169v1) | 2026-07-20 | Muon与step-credit/nominal-LR的单seed局部收益边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：精确v1受限机制/对照，不作普遍能力或生产保证 |
| [Distributional Matching for Vector Quantization: A Unified Theoretical and Empirical Framework](https://arxiv.org/html/2607.15933v1) | 2026-07-20 | STE不稳与codebook collapse被分治→feature/code分布错配统一解释、Gaussian近似Wasserstein和MMD替代→重审VQ稳定目标和分布假设；2 + 1 + 2 = 5 | 标准完成 | 仅报告：精确v1受限机制/对照，不作普遍能力或生产保证 |
| [Agentic Synthesis against Counterexample-Supplemented Sketches](https://arxiv.org/html/2607.15854v1) | 2026-07-20 | 只回放approved例子可保测试却掉domain rule→独立sketch review＋clean regeneration揭示被replay隐藏的drift→重审行为回归与规则保持双验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：精确v1受限机制/对照，不作普遍能力或生产保证 |
| [AuEmoChat: Authentic Emotion Understanding and Rendering for Conversational Speech Synthesis](https://arxiv.org/html/2607.15755v1) | 2026-07-20 | 固定情感label与context裁剪相互脱节→FSQ emotion token、情感引导token merge及flow conditioning→重审压缩保留何种声学控制量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限表示/接口证据，不授普遍生成或预测保证 |
| [Induction in Both Directions: A Mechanistic Analysis of In-Context Learning in Masked Diffusion Language Models](https://arxiv.org/html/2607.15893v1) | 2026-07-20 | DLM induction强可能被归模型本体→matched架构/left-only对照表明优势来自双侧可见、mask ratio隐式time→重审context access与architecture归因；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限表示/接口证据，不授普遍生成或预测保证 |
| [MotionForesight](https://arxiv.org/html/2607.16192v1) | 2026-07-20 | video prior擅像素不等可用几何forecast→retrospective tracker作pseudo-target、future mask latents＋轻adapter而freeze大backbone→重审video prior到显式未来3D状态的迁移接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限表示/接口证据，不授普遍生成或预测保证 |
| [FVAttn: Adaptive Sparse Attention with Runtime Load Balancing for Video Generation](https://arxiv.org/html/2607.16190v1) | 2026-07-20 | adaptive sparse mask使SP各rank头负载失衡→runtime migrate重head＋用非critical slack补高值块、overlap→重审稀疏率与实际critical-path联合目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限controller/评价框架，不授通用阈值或保证 |
| [An Exam for Active Observers](https://arxiv.org/html/2607.16165v1) | 2026-07-20 | 静态VQA/代码能力可能掩盖闭环感知→17种需re-perceive任务、代码辅助仍失效→重审active observation独立于reasoning/coding的验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限controller/评价框架，不授通用阈值或保证 |
| [When Do Multi-Agent Systems Help? An Information Bottleneck Perspective](https://arxiv.org/html/2607.16133v1) | 2026-07-20 | 多Agent收益被归角色数→bounded relay的冗余压缩vs任务信息损失、infinite relay模拟与18受控实验→重审relay sufficiency随模型能力的适用域；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限controller/评价框架，不授通用阈值或保证 |
| [CRAFT: Clustering Rubrics to Diagnose Weak LLM Capabilities and Generate Targeted Fine-Tuning Data](https://arxiv.org/html/2607.16122v1) | 2026-07-20 | 按失败prompt/topic生成训练数据混淆能力→rubric criterion聚类树选弱节点、固定generation/train/eval对照→重审evaluation→targeted SFT接口粒度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限controller/评价框架，不授通用阈值或保证 |
| [Rate–Utility Frontiers for Language Encodings: Comparing Tokens, Bytes, and Pixels Under Controlled Linguistic Content](https://arxiv.org/html/2607.16117v1) | 2026-07-20 | token/byte/pixel常在不同可见语言内容下比→同parallel句子/共享bottleneck容量sweep，task-dependent Pareto无统一赢家→重审序列长度、容量、保留信息三者；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部前沿/形式框架/训练接口，未授部署保证 |
| [The Honest Quorum Problem: Epistemic Byzantine Fault Tolerance for Agentic Infrastructure](https://arxiv.org/html/2607.16109v1) | 2026-07-20 | 非Byzantine被默认语义正确→将correlated epistemic invalid endorsement与unusable support分别建预算/阈值→重审agreement与semantic validity/liveness独立条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部前沿/形式框架/训练接口，未授部署保证 |
| [Nemotron-Labs-Audio-Visual Flamingo: Open Audio-Visual Intelligence for Long and Complex Videos](https://arxiv.org/html/2607.16107v1) | 2026-07-20 | 短clip理解不可直接移到长AV→短感知到多事件curriculum及timestamp-grounded interleaved reasoning→重审跨模态证据定位/训练课程的接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部前沿/形式框架/训练接口，未授部署保证 |
| [JoyNexus: Service-Oriented Multi-Tenant Post-Training for VLA Models](https://arxiv.org/html/2607.16074v1) | 2026-07-20 | VLA租户独占whole GPU→resident shared base＋tenant-specific action/optimizer/version slots、compatible-prefix group batching→重审租户隔离和共享forward的合法兼容条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部runtime/归纳偏置/几何比较，不授通用保证 |
| [Frontier Language Models Struggle to Copy: Text Can Be Better Viewed in 2D](https://arxiv.org/html/2607.16072v1) | 2026-07-20 | 在context内复制被假定简单→local-match捷径归因与row/column位置对照，训练外长copy更稳→重审位置归纳偏置/复制验收不由context长度背书；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部runtime/归纳偏置/几何比较，不授通用保证 |
| [When Model Merging Rivals Joint Multi-Task Reinforcement Learning: A Task-Vector Geometry Analysis](https://arxiv.org/html/2607.16062v1) | 2026-07-20 | merge替jointRL通常缺真正joint同data对照→AppWorld specialist几何与joint可比，sign/support方法退化近uniform→重审合并规则收益及orthogonality/support独立性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部runtime/归纳偏置/几何比较，不授通用保证 |
| [AI Watermark Evidence Fails Forensic Readiness: An Empirical Evaluation](https://arxiv.org/html/2607.16010v1) | 2026-07-20 | 检测/初始命中被当稳定来源证据→meaning-preserving paraphrase及human controls暴露FN/FP/deadband→重审检测器证据资格与attack人口；不采用法律可采性结论；2 + 1 + 2 = 5 | 深入完成 | 仅报告：具体评价/权限边界，不授通用保证 |
| [BayesPO: Bayesian Prompt Optimization via Parallel-Tempered Gradient-Guided Discrete MCMC](https://arxiv.org/html/2607.16001v1) | 2026-07-20 | prompt search启发式局部优化→LM prior+task posterior、MH-corrected离散proposal/parallel tempering→重审search目标、局部逃逸与优化集过拟合/计算成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体评价/权限边界，不授通用保证 |
| [Code-Poisoning Property Inference Attacks](https://arxiv.org/html/2607.15970v1) | 2026-07-20 | label-only接口被当限制训练集property泄漏→训练代码把global property写入secret samples，之后label查询读出→重审训练code供应链与served模型sidechannel边界；2 + 1 + 2 = 5 | 深入完成 | 仅报告：具体评价/权限边界，不授通用保证 |
| [On the Failure of Boundary-Seeking Distillation in Bottlenecked Generative Architectures](https://arxiv.org/html/2607.15919v1) | 2026-07-20 | classifier boundary-seeking被迁到generative decoder→共享latent bottleneck下feature目标冲突、manifold-aware synthesis反侧→重审distillation目标是否在decoder可达流形；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限目标/模拟接口，不授真实效果或普遍保证 |
| [DSWorld: A Data Science World Model for Efficient Autonomous Agents](https://arxiv.org/html/2607.15901v1) | 2026-07-20 | 昂贵data操作只能真实trial→structured state＋cost routing分开cheap real/expensive simulated transition、error-aware优化→重审何时允许模型预测替执行与误差账；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限目标/模拟接口，不授真实效果或普遍保证 |
| [Orbis 2: A Hierarchical World Model for Driving](https://arxiv.org/html/2607.15898v1) | 2026-07-20 | 单抽象/单forcing同时求表征与rollout稳定→hierarchical coarse/low分层及diffusion-forcing预训→teacher-forcing微调→重审目标与实际autoregressive使用压力；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限目标/模拟接口，不授真实效果或普遍保证 |
| [Test-Time Noise Guided Adaptation for Realistic Autoregressive Video Generation](https://arxiv.org/html/2607.15849v1) | 2026-07-20 | 逐帧在real manifold仍可能进入不可延续trajectory→下一步预测noise偏离isotropic Gaussian的test-time critic回搜替代轨迹→重审frame realism与rollout continuability；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限critic/模拟co-design/构造，不授通用保证 |
| [DSTAR: Accelerating Diffusion Transformers via Spatial and Temporal Redundancy Reduction](https://arxiv.org/html/2607.15846v1) | 2026-07-20 | 只复用时间状态忽略DiT空间/linear differential结构→diff-activation细粒度mixed precision＋sparse attention reuse配套accelerator→重审reuse与lowbit的软硬联合资源质量边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限critic/模拟co-design/构造，不授通用保证 |
| [In-context learning of closed form solution to simple linear regression task using transformer with linear self-attention](https://arxiv.org/html/2607.15819v1) | 2026-07-20 | 看到线性回归ICL常直接归learned GD→LN实现近似closed-form LS并在l1训练下识别→重审‘能实现’与‘训练实际选中’的区别；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限critic/模拟co-design/构造，不授通用保证 |
| [Modularized Dynamic-Granularity Video LLM for Multi-Event Long Video Understanding](https://arxiv.org/html/2607.15778v1) | 2026-07-20 | 先选frame再感知无自纠资源接口→positive/negative grounding与fine/coarse编码调度闭环、joint granularity RL→重审limited visual token如何在多事件保全context并修正局部细化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限视觉/压缩/时间条件接口，不授普遍保证 |
| [Better Starts, Better Ends: Bootstrapped Iterative Self-Reasoning Distillation for Compressed Reasoning](https://arxiv.org/html/2607.15736v1) | 2026-07-20 | onpolicy KL只训练visited verbose/noisy prefixes→先把正确concise traces在原prompt下SFT warmstart，再onpolicy自蒸馏→重审监督目标与采样support初始化的耦合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限视觉/压缩/时间条件接口，不授普遍保证 |
| [Per-Stroke Temporal Control for Text-to-Motion via Action Units and Action-Detection Guidance](https://arxiv.org/html/2607.15717v1) | 2026-07-20 | 动作名/整段interval难控多stroke落点→typed body-track/action/time/impact units双路adapter＋frozen detector gradient→重审动作语义与细粒度时间条件接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限视觉/压缩/时间条件接口，不授普遍保证 |
| [AC-VLA: Robust Out-of-Distribution Action Execution via Compositional Learning](https://arxiv.org/html/2607.15714v1) | 2026-07-20 | 轨迹整体拟合与wrist shortcut妨碍组合OOD→subskill supervision混训＋closed-gripper状态条件asymmetric masking→重审何时删除局部视觉以逼全局grounding；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限训练/信任链/理论边界，不授普遍保证 |
| [Do Agents Dream of False Memories? Black-box Visual Attacks on Long-term Memory in Multimodal AI Agents](https://arxiv.org/html/2607.15657v1) | 2026-07-20 | visual history被默认可信地写longmemory→strict image-only黑盒扰动分别实现有context poisoning/无context injection→重审视觉派生记忆来源与后续检索信任边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告：有限训练/信任链/理论边界，不授普遍保证 |
| [IMBench: A Benchmark for Intuitive Robotic Manipulation](https://arxiv.org/html/2607.15641v1) | 2026-07-20 | physical reasoning和policy success分开可掩盖不可执行plan→联合perception/reasoning/action/iterative execution，显式constraint failure评估→重审VLM推理与VLA可执行性联合验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限训练/信任链/理论边界，不授普遍保证 |
| [Retraining Seeks Stable Signals](https://arxiv.org/html/2607.15623v1) | 2026-07-20 | performative retraining强反馈被视难稳定→非零model-independent signal＋regularized affine operators方向收敛→重审正则的反馈稳定职责与generated-data循环条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限训练/信任链/理论边界，不授普遍保证 |
| [PCTD: Preference-Guided Counterfactual Task Decomposition for Agent Tool Retrieval](https://arxiv.org/html/2607.15696v1) | 2026-07-20 | retrieval Recall/NDCG直接奖励decompose会重复展开hacking→counterfactual marginal ranking gain＋atomicity preference→重审subtask RL目标而非多切几步；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体reward/局部模型/selector，不授通用保证 |
| [Toward a mechanistic understanding of inference in visual cortex and diffusion models](https://arxiv.org/html/2607.15693v1) | 2026-07-20 | blackbox diffusion难解释生成结构→带pairwise latent interaction的sparse-coding动力系统用scorematching/implicitdiff训练，可解析Jacobian→重审局部生成几何与层级一致性来源；2 + 1 + 2 = 5 | 深入完成 | 仅报告：具体reward/局部模型/selector，不授通用保证 |
| [Efficient Frame Selection for Long Videos at Test Time with Attention-Based MLLM Selectors](https://arxiv.org/html/2607.15689v1) | 2026-07-20 | 选frame需先理解全片造成循环→小MLLM指定层cross-modal attention无AR读证据＋DP联合candidate pool/每帧budget→重审selector自身context成本与frame预算联合分配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体reward/局部模型/selector，不授通用保证 |
| [PE-Field 4D: Video Generation Models as Canvas](https://arxiv.org/html/2607.15667v1) | 2026-07-20 | geometry控制仅外加条件难定位参考对应→reference token按target-view投影PE/深度消歧，generated latent保native时空PE→重审reference坐标与生成坐标两个consumer；2 + 1 + 2 = 5 | 标准完成 | 仅报告：坐标/任务构造/credit的有限实现，不授通用保证 |
| [ToolVerse: Unlocking Massive Environments and Long-Horizon Tasks for Agentic Reinforcement Learning](https://arxiv.org/html/2607.15660v1) | 2026-07-20 | 大量MCP工具并置不构成长程可执行训练环境→tool dependency graph dynamic unlocking采任务＋turn-aware relative advantage→重审可达任务状态生成与多轮credit接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：坐标/任务构造/credit的有限实现，不授通用保证 |
| [Process Reward Informed Tree Rollout for Effective Multi-Turn RL](https://arxiv.org/html/2607.15610v1) | 2026-07-20 | 完整独立rollout将预算耗在死路→process反馈选择partial-state分支、shared-prefix reuse及degenerate earlystop→重审group采样人口/计算预算分配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限采样/统计/迁移机制，不授通用保证 |
| [ASK-NN: An Asymmetric Nearest-Neighbor Test that detects Distribution Drifts in Natural Language](https://arxiv.org/html/2607.15607v1) | 2026-07-20 | prompt/context与response样本长度不同，传统对称检验不匹配→directed kNN只计reference邻接，conditional null矩/渐近一致性→重审hidden-state drift sensor的样本不对称；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限采样/统计/迁移机制，不授通用保证 |
| [Rethinking Transfer in Continual Learning: A Replay-Based Realisation](https://arxiv.org/html/2607.15587v1) | 2026-07-20 | continual learning只防忘却/盲replay→headroom/信息保留/任务兼容三条件＋zero-training task-signature选replay→重审forward transfer何时可期；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限采样/统计/迁移机制，不授通用保证 |
| [Efficient and Effective In-place Graph-based Vector Index Updates](https://arxiv.org/html/2607.15576v1) | 2026-07-20 | graph vector更新批merge吞吐/recall互斥→vector级in-place update、tasklet/async buffer/file substrate分责→重审在线RAG索引更新与并发检索的一致性/容量成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限存储/评价/harness实现，不授通用保证 |
| [LLMs Encode Relevance as a Layer-Wise Cross-Lingual Signal](https://arxiv.org/html/2607.15555v1) | 2026-07-20 | 只用generated judge忽略内部可用相关性→layer-wise linear probe和跨语transfer揭示internal relevance与输出分离→重审repr诊断与served judge资格；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限存储/评价/harness实现，不授通用保证 |
| [Recursive Harness Self-Improvement](https://arxiv.org/html/2607.15524v1) | 2026-07-20 | 把harness只当固定推理脚手架→pairwise revision history优化prompt-level agent loop、任务专用context/relay形成trace生产接口→重审harness update与模型推理预算/训练迹线来源；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限存储/评价/harness实现，不授通用保证 |
| [Cache-Aware Prompt Compression: A Two-Tier Cost Model for LLM API Caching](https://arxiv.org/html/2607.15516v1) | 2026-07-20 | query-aware压prompt默认与prefix cache相加降费→实测cache tier/阈值，query-agnostic compression保cache控制与tier-bound→重审压缩率/命中概率联合账；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限原件机制/对照与反侧，不授通用部署保证 |
| [VarRate: Training-Free Variable-Rate KV Cache Compression for Long-Context LLMs](https://arxiv.org/html/2607.15498v1) | 2026-07-20 | eviction不可逆或uniform rank浪费→每token非零variable rank按salience分配→重审query-agnostic复用时保支持与质量-memory取舍；2 + 1 + 2 = 5 | 深入完成 | 仅报告：受限原件机制/对照与反侧，不授通用部署保证 |
| [Diffusion models recover accurate mixture weights despite score function insensitivity](https://arxiv.org/html/2607.15485v1) | 2026-07-20 | target score对mixture weights不敏感被误认无法恢复→中间noise-level sensitivity与DSM误差下权重估计界→重审noise schedule/参数恢复而非只终端score；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限原件机制/对照与反侧，不授通用部署保证 |
| [ADS-C: Antidistillation Sampling for Classification](https://arxiv.org/html/2607.15467v1) | 2026-07-20 | LLM antidistillation直接迁classifier可无效/伤teacher更重→confidence-margin phase boundary与逐input budget保top1→重审served soft distribution/teacher utility/hardlabel攻击下界；2 + 1 + 2 = 5 | 深入完成 | 仅报告：受限原件机制/对照与反侧，不授通用部署保证 |
| [Prediction-Only Distillation in Linear and Logistic Regression](https://arxiv.org/html/2607.15450v1) | 2026-07-20 | teacher原训练X不可得时默认SD收益无从用→fresh-X伪标/teacher-student prediction mixing在ridge假设下风险改善，但mix weight需独立label校准→重审无标签可识别性和混合推理预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限原件机制/对照与反侧，不授通用部署保证 |
| [Loop the Loopies!](https://arxiv.org/html/2607.16051v1) | 2026-07-20 | 同N倍compute一般扩参胜loop→loopedMoE与vanilla compute-matched消融/新posttrain→重审parameter sharing与重复计算的能力预算前沿；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限原件机制/对照与反侧，不授通用部署保证 |
| [Data and Learning Where it Matters for Contact-Rich Manipulation](https://arxiv.org/html/2607.15982v1) | 2026-07-20 | end-to-end数据费且precision脆、planner欠contact→只在contact片autocollect/local offlineRL，外层保传统planning→重审该学哪段与全局泛化/作用力账；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限原件机制/对照与反侧，不授通用部署保证 |
| [IoU-PD : IoU-Aware Privileged Distillation for Visual Grounding with Multimodal Large Language Models](https://arxiv.org/html/2607.15732v1) | 2026-07-20 | coordinate text CE与box geometric overlap不同→privileged teacher看GT overlay、student按几何重要性/teacher可靠性tokenweight蒸馏→重审training-only证据与部署无GT接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限原件机制/对照与反侧，不授通用部署保证 |
| [Vision-Language-Motion Maps: An Open-Vocabulary, Uncertainty-Aware, Queryable Motion Attribute for 3D Scene Maps](https://arxiv.org/html/2607.16173v1) | 2026-07-20 | open-vocab 3D地图只what/where、semantic可移动性与实际运动混同→每元素fused prior/observed motion/uncertainty分字段，query只作filter→重审map信念与量测身份及不确定性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限原件机制/对照与反侧，不授通用部署保证 |
| [Exo2EgoPose: Leveraging Exocentric Demonstrations for Vision-Language guided Egocentric 3D Hand Pose Forecasting](https://arxiv.org/html/2607.15890v1) | 2026-07-20 | ego观测不全且human/robot embodiment gap→3D hand pose统一action表示、重建exocentric video/chunk作train-time层级条件→重审跨视角教师证据到ego forecast接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限原件机制/对照与反侧，不授通用部署保证 |
| [Efficient Difficulty-Aware Dynamic Routing for Diffusion-Based Real-World Image Super-Resolution](https://arxiv.org/html/2607.15711v1) | 2026-07-20 | 统一capacity/固定VAE stride让easy费算与hard丢细节→difficulty estimator路由到不同spatial-downsample VAE/SD容量→重审codec不可逆损失与输入难度的预算分配；2 + 1 + 2 = 5 | 争议 | 暂缓：中心自动推理路由仍消费GT，见§4/§5精确H隔离 |
| [SkillCorpus: Consolidating and Evaluating the Open Skill Ecosystem for Real-World LLM Agents](https://arxiv.org/html/2607.15557v1) | 2026-07-20 | G：AB有curation/retrieval组合和新多harness验证，但coverage/harness边界未具体到改变哪项选择；只定点operational analysis判准入，不先P/评分/全文；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定skills/selector/consumer实证，不授通用质量准则 |

以上新增行持续更新；不是最终候选冻结。准入及有界题摘记录见[补查筛选](../_sources/daily-20260721/SUP_SCREEN_20261114.md)和[完整AB切片](../_sources/daily-20260721/SUP_TOPIC_AB_20261114.md)。

| [StructGen: Disambiguating Multi-Reference Image Generation via Structured Context Modeling](https://arxiv.org/html/2607.15619v1) | 2026-07-20 | identifier绑定与understanding分支适配的局部对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：human-centric绑定/训练的局部设计，不授普遍生成grounding |
| [CoG-Guided Weight Correction for Fault-Tolerant Deep Neural Networks](https://arxiv.org/html/2607.15753v1) | 2026-07-20 | layer profile/空间分区故障恢复与纠错成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：32bit随机fault四DNN，不授LLM或硬件可靠性保证 |

| [Reasoning-Guided Part-Level Visual Grounding via Reinforcement Learning](https://arxiv.org/html/2607.15374v1) | 2026-07-20 | 训练反思与部署反思成本分离的局部反证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：part数据/奖励下训练收益，不授通用test-time推理增益 |

| [RecGPT-V3 Technical Report](https://arxiv.org/html/2607.15591v1) | 2026-07-20 | capped latent-slot重构与production-ranker反馈边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单业务压缩/反馈实现，不授lossless reasoning或真实用户收益归因 |
| [Dynamics-Aware Meta-Imitation for Generalization to Unseen Robotic Manipulation](https://arxiv.org/html/2607.15880v1) | 2026-07-20 | 观察/演示非时序配对与early融合位置的适配取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定meta-imitation控制器，不授任意VLA适配保证 |
| [Knowing the Self, Understanding the World: A Dual-Cognition Benchmark for UAV Spatio-temporal Reasoning with MLLMs](https://arxiv.org/html/2607.16193v1) | 2026-07-20 | 同protocol answer/grounding错位与分支反退；2 + 1 + 2 = 5 | 标准完成 | 仅报告：simulation联合评价盲区，不授真实飞行安全 |
| [Toward Federated Multimodal Graph Foundation Models: A Topology-Aware Multimodal Alignment Framework](https://arxiv.org/html/2607.15687v1) | 2026-07-20 | channel affinity分别路由parameter-group聚合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限MAG模拟聚合，不授普遍dominance或隐私保证 |

## 4. 证据与知识整合

### [KernelBench-Verified: Do LLM-Generated Kernels Actually Beat PyTorch?](https://arxiv.org/html/2607.16241v1)

**机制。** Kernel benchmark 若沿用 TF32 关闭的弱 baseline、可见 shape 与宽松分布，会把“能过测试”误写成“胜过框架”。KernelBench-Verified 加入 TF32 baseline 和四类 hidden distribution，把 correctness、泛化 shape 与真实 speedup 分开。

**证据边界。** 七个 frontier model 的单轮验证中，最佳模型几何平均 speedup 为 0.88×，低于标准 protocol 的 1.43×；hidden sets 揭示多类失败。结果只覆盖该 operator/test suite 和硬件，未证明 agent 迭代优化或其他 kernel domain 的能力上限。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.16241v1#A12.SS1 — L.1 Methodology; https://arxiv.org/html/2607.16241v1#S2 — 2 Evaluation Methodology。Evaluation：https://arxiv.org/html/2607.16241v1#A10 — Appendix J Tolerance Sensitivity Analysis; https://arxiv.org/html/2607.16241v1#A12.SS2 — L.2 Aggregate Results。Limitations / counterevidence：https://arxiv.org/html/2607.16241v1#A12.SS4 — L.4 Discussion; https://arxiv.org/html/2607.16241v1#A7 — Appendix G Failure Mode Analysis。

**Trade-off。** 更强 baseline 与隐藏测试降低虚假胜率，却提高参考实现、容差和硬件维护成本；生成 kernel 未过完整 gate 时应回退框架实现。

**Books：仅报告。**它强化 `INFER-TENSORRT-LLM` 的 kernel admission 证据，但与 07-17 Atrex-Bench 共同说明同一既有原则，不另建重复正文。

### [Let the Data Decide: Supervision Analysis, Capability Trade-offs, and Adaptive Objective Routing in Continued Pre-Training via Off-Policy Distillation](https://arxiv.org/html/2607.16246v1)

**机制。** Continued pretraining 的 distillation 不是统一 temperature/top-k 问题：不同数据所需 teacher support coverage 与 sharpness 不同。论文以 support mass、observed-token mass 和 concentration 诊断监督，并按数据路由 objective。

**证据边界。** 受控 sweep 支持 support size 控制 coverage–sharpness、temperature 控制 support 内分配，且 routing signal 质量比粒度更关键。未证明该信号跨模型/语料稳定，也未覆盖长期 forgetting、训练成本和线上自适应误路由。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.16246v1#S5.SS1 — 5.1 Experimental Design; https://arxiv.org/html/2607.16246v1#S4.SS1 — 4.1 Model Setup。Evaluation：https://arxiv.org/html/2607.16246v1#S4 — 4 Experimental Setup; https://arxiv.org/html/2607.16246v1#S4.SS3 — 4.3 Evaluation Protocol。Limitations / counterevidence：https://arxiv.org/html/2607.16246v1#S8 — 8 Conclusion。

**Trade-off。** 自适应监督可减少无效 teacher mass，却增加诊断、路由错误和多 objective 优化耦合；信号弱时全局固定 objective 更可复现。

**Books：仅报告。**它是 `TRAIN-PRETRAINING` 的受限数据条件分支；当前证据不足以改变通用 objective 主线。

### [LaCache: Exact Caching and Precision-Adaptive Inference for Diffusion Large Language Models](https://arxiv.org/html/2607.16339v1)

**机制。** Diffusion LM 多轮去噪会反复处理未变化 token。LaCache 只缓存满足精确复用条件的状态，并在其余路径使用精度自适应计算，将 lossless reuse 与 approximate arithmetic 分开。

**证据边界。** 在 LLaDA-base/1.5 的披露 benchmark 上，cache 单独约 1.3× 端到端加速，附录给出多任务结果。未证明 exact-cache 条件适用于其他 diffusion 架构，也未给生产 batch、尾延迟或 mixed-precision 错误累计保证。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.16339v1#S3 — 3 Method。Evaluation：https://arxiv.org/html/2607.16339v1#A4 — Appendix D The acceleration of LaCache on LLaDA-base on multiple benchmarks; https://arxiv.org/html/2607.16339v1#A5 — Appendix E The acceleration of LaCache on LLaDA-1.5 on multiple benchmarks。Limitations / counterevidence：https://arxiv.org/html/2607.16339v1#S5 — 5 Conclusion; https://arxiv.org/html/2607.16339v1#Sx1 — Limitations。

**Trade-off。** 精确复用降低重复 compute，混合精度再换吞吐；代价是稳定性判定、格式转换和双重回退，质量敏感 token 仍需全精度重算。

**Books：仅报告。**作为 `MULTIMODAL-GENERATIVE-PARADIGMS`/推理执行的受限实现，不足以新增长期主结论。

### [Mitigating Compiler Fusion-Induced Power Bursts in Mobile NPU Inference as the Battery Depletes](https://arxiv.org/html/2607.16555v1)

**机制。** 编译器把多层融合成 superlayer 可减少 launch/中间内存，却会集中功率峰值；电池电压下降时，这种 burst 会更早触发 DVFS。论文测量 fusion→power burst→频率下降链，并以选择性拆分降低峰值。

**证据边界。** 商用手机上的测量支持 superlayer burst 抬高 DVFS onset、压缩低电压 operating margin。证据限该 NPU/设备；CPU/GPU delegate 未形成激进 fusion 时效果有限，也未证明拆分在所有电池健康和模型上净提升延迟。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.16555v1#S3 — 3 Method; https://arxiv.org/html/2607.16555v1#S4.SS3 — 4.3 Models。Evaluation：https://arxiv.org/html/2607.16555v1#S4 — 4 Experimental Setup; https://arxiv.org/html/2607.16555v1#S4.SS4 — 4.4 Evaluation metrics。Limitations / counterevidence：https://arxiv.org/html/2607.16555v1#S5 — 5 Results and Discussion; https://arxiv.org/html/2607.16555v1#S5.SS7 — 5.7 Limitations。

**Trade-off。** 拆 fusion 降峰值但增加 launch 与 memory traffic，可能牺牲满电性能；应随电源状态选择 plan，并保留原 fused plan。

**Books：仅报告。**它是端侧 `INFER-TENSORRT-LLM` 的 power-aware execution-plan 分支，尚不足以改全书主线。

### [Cold-Start Model Delivery in Kubernetes Inference Serving: An Empirical Study of OCI-Based Distribution and Its Integrity](https://arxiv.org/html/2607.16596v1)

**机制。** 对象存储 URI 的模型字节绕过 admission-time verifier，Kubernetes 成功拉起不等于 artifact 身份正确。论文把 digest pinning 与 OpenSSF signature enforcement 下沉到 storage initializer，在下载流中验证后才暴露给 server。

**证据边界。** 实验显示 streaming hash 开销低于该设置交付时间的 0.1%，事后再扫最高增加 53%。该 threat model 假设模型卷以只读挂载且不处理同节点恶意容器；未证明持续完整性、所有存储后端和生产供应链。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.16596v1#S3.SS1 — III-A Design space; https://arxiv.org/html/2607.16596v1#S4.SS2 — IV-B Design。Evaluation：https://arxiv.org/html/2607.16596v1#S5 — V Evaluation。Limitations / counterevidence：https://arxiv.org/html/2607.16596v1#S4.SS1 — IV-A Threat model; https://arxiv.org/html/2607.16596v1#S6 — VI Discussion and Lessons。

**Trade-off。** 流式验证缩短未验证窗口，但依赖可信签名、key 管理和 initializer 可用性；校验失败必须阻止 readiness，并保留可审计 artifact identity。

**Books：已有覆盖。** `PLATFORM-MODEL-REGISTRY` 已明确 URI 只提供位置，部署身份还需 content digest、provenance、access policy 与独立 materialization/hash verification；Kubernetes/OCI 的 read-only mount 是受限实现证据，不改变 owner 命题。

### [Roomie: Interference-Aware Colocation for Efficient Model Serving](https://arxiv.org/html/2607.16784v1)

**机制。** 同 GPU colocate 是否违约取决于 kernel 时间重叠，不是平均显存/利用率。Roomie 以 kernel-level temporal profile 预测组合干扰，并据此做 placement/admission。

**证据边界。** 作者在 server 与 edge testbed 上报告最高 3× 更少延迟违约并保持 comparable goodput。未证明 profile 在模型升级、动态 shape 或新 GPU 上稳定，也未披露生产 traffic drift 与预测误差的安全 margin。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.16784v1#S4 — 4. Roomie : System Design; https://arxiv.org/html/2607.16784v1#S2.SS3 — 2.3. Challenges in Modeling Kernel-Level Interference。Evaluation：https://arxiv.org/html/2607.16784v1#S5 — 5. Experimental Setup; https://arxiv.org/html/2607.16784v1#S6 — 6. Evaluation。Limitations / counterevidence：https://arxiv.org/html/2607.16784v1#S8 — 8. Conclusion。

**Trade-off。** 细粒度 profile 提高 colocate 密度，却增加 profiling、重校准和调度搜索；预测不确定时需隔离或保守 admission。

**Books：仅报告。**`INFER-SCHEDULING` 已含 interference-aware admission；本材料是受限实现证据。

### [Robust KV Cache Management for LLM Serving under Output Token Length Uncertainty](https://arxiv.org/html/2607.16892v1)

**机制。** 输出长度未知时固定 KV reservation 会在低估时 preempt/recompute，在高估时浪费 HBM。论文联合选择并行配置、request-class reservation、异构 group 路由和 prefix cache，把未来 KV 占用当作不确定状态。

**证据边界。** 仿真/作者 workload 评价比较 reservation 与联合优化，支持 under/over-reservation 的双侧成本。未与生产 runtime 集成，也未证明在线分布漂移、尾部长度和故障下的 SLO。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.16892v1#S3 — III System Model and Problem Formulation; https://arxiv.org/html/2607.16892v1#S3.SS1 — III-A System Overview。Evaluation：https://arxiv.org/html/2607.16892v1#S5.SS5 — V-E Ablation Analysis; https://arxiv.org/html/2607.16892v1#S5 — V Performance Evaluation。Limitations / counterevidence：https://arxiv.org/html/2607.16892v1#S6 — VI Conclusion。

**Trade-off。** 更稳健 reservation 降低重算，却牺牲部分利用率并依赖长度分布；预测失真时应动态收紧 admission 或回退保守上界。

**Books：已有覆盖。** `INFER-SCHEDULING` 目标章已有该 family 的状态预测/保守回退边界（来源与正文附近已承载），无需重复。

### [Talaria: Session-Aware Serverless Serving of Hundred-Billion-Parameter LLMs](https://arxiv.org/html/2607.17181v1)

**机制。** Serverless 多模型服务若只按单请求放置，会在多轮 session 中反复开模型、搬 KV 并拉长 session completion。Talaria 将 session continuity 纳入 placement/admission，联合利用模型驻留、host KV 恢复和 device staging。

**证据边界。** 两 worker testbed 上，相对关闭这些机制的 round scheduler，论文报告 p50/p95 session completion 显著下降。未证明更大 fleet、故障/租户隔离、真实 burst 或模型升级下保持同等收益。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.17181v1#S3 — 3 Design; https://arxiv.org/html/2607.17181v1#S3.SS1 — 3.1 System Overview。Evaluation：https://arxiv.org/html/2607.17181v1#S5 — 5 Evaluation。Limitations / counterevidence：https://arxiv.org/html/2607.17181v1#S7 — 7 Conclusion。

**Trade-off。** 保留 session locality 降低 reopen，却可能造成热点和公平性下降；高负载时需允许迁移并付出显式 state-transfer 成本。

**Books：仅报告。**`INFER-SCHEDULING` 已有 session affinity 与 state-aware scheduling 主线；本结果不单独改写。

### [FailureAtlas: A Taxonomy of Failure Modes in Multi-Provider LLM Serving Infrastructure](https://arxiv.org/html/2607.17525v1)

**机制。** 多 provider 服务最危险的故障可返回 200/健康指标，却悄然丢 history、错位 stream index 或损坏 tool payload。FailureAtlas 以状态被首次破坏的位置组织 failure taxonomy，并将检测、归因和恢复与普通可用性分开。

**证据边界。** 论文 catalog 汇总 issue/postmortem，并在评测中首次发现 history race 与 streaming collision；这证明 taxonomy 可用于发现静默故障。catalog 很小，不能证明 failure space 完备或生产发生率。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.17525v1#S2.SS1 — 2.1 Distributed-Systems Failure Taxonomies; https://arxiv.org/html/2607.17525v1#S3 — 3 Taxonomy Design。Evaluation：https://arxiv.org/html/2607.17525v1#S2.SS2 — 2.2 LLM Evaluation and Reliability。Limitations / counterevidence：https://arxiv.org/html/2607.17525v1#S7 — 7 Discussion: Why Silent Failures Dominate; https://arxiv.org/html/2607.17525v1#A1 — Appendix A Full Failure Catalog。

**Trade-off。** 细化 taxonomy 提高诊断，却需要跨 gateway/runtime 的 state lineage 和语义 probes；规则会过时，未知模式仍需人工/残差聚类。

**Books：仅报告。** `PLATFORM-TRACE`/Monitoring 的故障归因主线可以解释该 taxonomy；当前仅有来源型边界，没有必要把供应商 catalog 变成正文机制。

### [A Training-Memory Regression in MLA Sequence Parallelism: Why Megatron-Core Forbids Absorption, and LAGA -- a Communication-Efficient Fix](https://arxiv.org/html/2607.17644v1)

**机制。** MLA inference 可把投影吸收以省计算，但训练反向需保留中间量；将 absorbed form 直接搬到 sequence parallel 会把每 token activation 扩到 `n_h × d_kv`，反而增内存。LAGA 保留显式形式并重排通信，避免该维度膨胀。

**证据边界。** 论文在 DeepSeek-V3 尺度分析中报告 20–34% activation 增幅，并在 8×Ascend 910B 上给出约 1.98× collective reduction、误差与 attention-block throughput。未证明 full-model wall-clock/MFU 与长程收敛，也未覆盖其他拓扑。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.17644v1#S1 — 1 Introduction; https://arxiv.org/html/2607.17644v1#S2 — 2 Background。Evaluation：https://arxiv.org/html/2607.17644v1#S4 — 4 Evaluation。Limitations / counterevidence：https://arxiv.org/html/2607.17644v1#S8 — 8 Discussion and Limitations; https://arxiv.org/html/2607.17644v1#S4.SS7 — 4.7 Limitations and scope。

**Trade-off。** 显式形式守住 activation，代价是需要专用通信/算子；LAGA 降通信但增加 layout 与数值等价验证。单设备或内存充足时原路径仍合理。

**Books：已整合。** `TRAIN-TENSOR-PARALLEL` 的 “MLA Sequence Parallelism 不能为省通信破坏 Activation Lifetime” 已明确：inference 的前向代数吸收不能直接继承为 training memory plan，必须先写出 forward/backward tensor ownership 与 lifetime，再选择通信重排；正文保留实现复杂度、拓扑敏感和保守不吸收回退。

### [ExpertPlex: A High-Goodput Disaggregated Serving System for MoE LLMs with Adaptive Persistent Kernels](https://arxiv.org/html/2607.18002v1)

**机制。** MoE 的 expert weights 巨大而 attention 模块较轻；按整实例做 PD disaggregation 会复制或搬动 experts。ExpertPlex 共享 expert pool、分离 phase-specific attention，并用 persistent kernel 随负载调整 expert 执行。

**证据边界。** 在 MiniMax-M2.7、GLM-5.1-FP8 的论文配置中，相对 instance-level PD 和 colocation 报告最高 2.01×/1.66× goodput。未证明其他 MoE、拓扑、故障隔离或多租户 tail SLO。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.18002v1#S4.SS1 — 4.1. GPU Sharing Design Space; https://arxiv.org/html/2607.18002v1#S2.SS2 — 2.2. GPU Execution Model。Evaluation：https://arxiv.org/html/2607.18002v1#S7 — 7. Evaluation; https://arxiv.org/html/2607.18002v1#S7.SS1 — 7.1. Experiment Setup。Limitations / counterevidence：https://arxiv.org/html/2607.18002v1#S9 — 9. Conclusion。

**Trade-off。** 共享 experts 减少重量级复制，却引入跨 phase contention、路由队列和 persistent-kernel 饥饿风险；压力失衡时需重新分区或回退实例隔离。

**Books：仅报告。**它是 `INFER-SCHEDULING`/MoE serving 的特定架构分支，证据不足以改变通用调度主线。

### [A CXL Memory Rack for Multi-Turn LLM Serving](https://arxiv.org/html/2607.18141v1)

**机制。** 多轮 KV reuse 把瓶颈从 GPU compute 转到可共享 memory tier；节点本地 DRAM 难以扩展，远端访问又可能吞掉复用收益。HyMCache 以 CXL pooled memory 保存 KV，并面向单机与 PD 路径安排数据移动。

**证据边界。** 真实 CXL-HM prototype 上，论文在相同 DRAM budget 下相对 local LMCache 报告单节点 3.0×、PD 1.45×。未证明更大 rack、并发尾延迟、故障一致性和不同 CXL/网络拓扑的成本。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.18141v1#S1 — 1. Introduction; https://arxiv.org/html/2607.18141v1#S2 — 2. Background and Motivation。Evaluation：https://arxiv.org/html/2607.18141v1#S5 — 5. Experimental Setup; https://arxiv.org/html/2607.18141v1#S6 — 6. Evaluation。Limitations / counterevidence：https://arxiv.org/html/2607.18141v1#S8 — 8. Conclusion。

**Trade-off。** 池化提高容量与复用，但增加远端延迟、共享拥塞和失效域；热 KV 仍需 HBM/本地 tier，远端超 SLO 时回退重算。

**Books：已有覆盖。** `INFER-GPU-MEMORY` 已把长状态置于 GPU/host/CXL/NVMe 多级层次，并要求 logical mapping、state identity、transfer latency、fault/revocation 与 recompute fallback 一起验收；本 CXL rack 是该分支的设备绑定实例。

<!-- 以下为本次自然日新增证据；以上整个旧 §4 连续保护。 -->

### [Seed Audio 1.0](https://seed.bytedance.com/en/blog/from-speech-to-audio-creation-introducing-the-seed-audio-1-0-audio-creation-model)

正文 Jul20 官方发布（[本日保存原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_BATCH1_20261114_6.json)）的 “A unified model for sound scenes” 说明语言模型管理场景语义控制，diffusion acoustic generator在高保真latent生成音频；speech/SFX/ambience共享scene context，不是用户事后拼接clips。当前100ms时间控制主要限角色台词，最多两分钟单次生成与continuation是厂商能力披露，不认证任意长一致性。

“Evaluation”含主观A/B、usable rate和多语MOS，却未给评审人数、重复/不确定性、训练预算、codec/loss及组件消融；model size、hardware、precision、并发/SLO均Not Disclosed。因此不把90%/MOS或效果图归因于统一框架，也不称低延迟或生产保证。**Books：仅报告。** Ch24已有LM控制与连续声学head分责、时序条件需要独立听评的具体机制；本发布未披露可形成新长期分支的实现或适用条件，保留其场景级控制接口与受限能力事实即可。

### [Safety and alignment in an era of long-horizon models](https://openai.com/index/safety-alignment-long-horizon-models/)

Jul20官方正文[本日原件](../_sources/daily-20260721/SUP_OPENAI_SAFETY_20261114.json)的“whole trajectories”给出分散动作可绕过逐动作安全检查的实际内部反例；新增monitor观察演进轨迹，可暂停session并交用户检查，配合incident-derived evaluation和长rollout指令保持训练。持久性有任务收益，也扩大反复试探环境和授权的风险；原控制并非没有价值，而是单动作视野不足。

采用范围仅为披露的失败模式与监测/干预边界。Redeployment只重放小组内部环境，脚注2承认随机rollout和重建不精确；无完整基率、漏检/误拒人口、阈值与暂停延迟，不采用‘安全恢复’为一般安全证明，也不扩数学发现或PR成果。**Books：已有覆盖。** `PLATFORM-SECURITY` 的sensor与enforcement分责、stream pause/block/resume及跨轮风险状态/整轨迹复核（Ch72当前约1357–1374行）已承载这项选择，Ch73的有限上线/回滚闭环衔接；本次不写重复incident摘要。

### [QUADS: Stabilizing NVFP4 Reinforcement Learning for MoE via QUantization-error Alignment across Dual Sides](https://arxiv.org/html/2607.15810v1)

精确v1 §3.1–3.3、§4.1–4.4及Fig2/3/7/8已读（[保存原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIRST_20261114_0.json)）。同步weight可在两端匹配QDQ，但activation先经不同engine产生漂移，再过粗FP4网格；相同QDQ不保证相同结果。作者分开trainer weight fakequant/BF16 activation与rollout选高残差channel补偿，仍走主W4A4 GEMM，并以融合kernel减少额外启动/重建代价。

证据是25B-A2.8B MoE、Blackwell、Megatron TP2/EP16与SGLang TP2、GRPO 16 responses/prompt、global batch256、prompt3072/response32768、260steps；四基准平均73.15 BF16/51.37 naive/72.86 QUADS，weight-QAT-only约71.1。它支持此设置分责的经验价值，不认证‘BF16-level’统计等价、一般必要充分或所有量化训练。§3 Eq17/22的严格缩差不能从分项误差非零直接推出（误差可抵消），不采用该普适不等式；BF16 engine gap也不是数学不可消除下界。Rollout约16%相对FP8不等整个RL流程16%加速，GPU具体SKU/规模及完整端到端SLO未披露。**Books：已整合。** Ch31在既有误差预算与TRACE codeword段之间增加weight/activation对齐非对称性及按来源分责的受限分支；原文/两肩保留，Experimental注同步。[完整PRE](../_sources/daily-20260721/SUP_QUADS_PRE_20261114.md)与唯一非作者[实际POST R11](../_sources/daily-20260721/REVIEW_20261114.md)已通过；本次第1项实际整合，不等本日完成。

### [Kolmogorov–Arnold Networks for Small Language Models](https://arxiv.org/html/2607.15525v1)

精确v1 §3.1、§4.1–4.3、§5关键限制已读（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIRST_20261114_1.json)）。小grid2 B-spline暴露逐edge函数可审计，不推出KAN一般低维；grid-size sweep中可压缩性随basis容量削弱，20–25%剪枝也需与MLP saliency比较。BabyLM约13.8M、10seeds与matched SwiGLU/GELU基线显示validation CE排序不稳定映射BLiMP/补集/EWoK；+0.69点局部优势在补集反转，不能说完全同等或普遍无效。

GuppyLM在M4 Pro/MPS固定8k steps、16prompts/64tokens的质量/时间比较不是compute-matched，Chebyshev约550ms对GELU约309ms不能外推GPU生产；124M Wikitext和286M ClimbMix为短程单run，GR-KAN延长训练无matched MLP，不当架构胜利。precision部分CUDA未单独logged，并发/SLO不适用该质量实验。**Books：已整合。** Ch16显式basis段后增加真实scalar-edge与posthoc MLP probe的对象区别及audit/quality/cost分验；采用域另窄读§3.3–3.4/4.1，不把fit称symbolic识别。[PRE](../_sources/daily-20260721/SUP_KAN_PRE_20261114.md)和唯一非作者[实际POST R17](../_sources/daily-20260721/REVIEW_20261114.md)通过，是第2项实际整合，原邻段保留。

### [Relevant and Irrelevant: A Renormalization Group Analysis of Transformer Attention](https://arxiv.org/html/2607.15449v1)

exact-v1 §2.1–2.3/3.5/4–8必要层（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIRST_20261114_2.json)）在V=16、T=64、6层/width64、15%mask、batch32/10k fresh-sequence steps下改变Markov相关长度；TFM在MLP残差堆叠前加attention、无PE，结构除attention相同但不是等参数/等FLOPs。长相关时context mixing改善loss/表示，短相关时性能接近但perturbation衰减不同，支持数据谱决定局部收益，而非所有任务该删attention。

固定点一阶shift要求局部小扰动/可逆resolvent，奇异时公式失效，不证明真实点无限远；rank/plateau不认证Jacobian稳定，head主导也可能来自顺序结构。注入的是Markov而非network eigenmodes，6层、15modes、中等相关与拟合筛选不能给普遍谱序。Hardware/precision未披露，不采用性能/SLO；局部实验不需生产并发。**Books：仅报告。** 这是attention数据依赖性的受限理论/实验视角，未形成可移植controller、通用RG保证或已验证架构替代，不把一组toy谱拟合添为全书定律。

### [Precise but Uncoupled: Reviewer Precision Does Not Guarantee Critique Uptake in Multi-Agent Math Reasoning](https://arxiv.org/html/2607.15388v1)

exact-v1 §3.3–3.4/4.2/6（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIRST_20261114_3.json)）对4,181 Omni-MATH题比较one-shot、iterative、PER与broadcast；主actor/evaluator同gpt-oss-120b。PER reviewer precision .861高于broadcast .644，却只有.336/.935的operational answer-transition coupling；该读数是共享答案的变化，包含软件选择器，不能当作 agent 亲自修订或采纳。PER也更能抵抗错误critique，不能把提高uptake一概当好。

**2026-12-24 定点更正：** [v2 §4 与 Appendix B.5](https://arxiv.org/html/2607.15388v2)用独立事件拆开 reviewer 检出、agent 写出的候选、软件替换及最终选定；原 v1 的修复口径不直接比较这几个事件，作者也撤回了所有按题内部调用和 token 成本比较。提交/首次公开日期及 Ch80「已有覆盖」不变；不从这组修订推出哪种协议普遍占优。

ACK要求会被表面遵从，EMB把feedback放工作context部分恢复，但不全面胜base PER；PER-v-broadcast是完整协议差而非单一路由因果。同model/outer budget不等内部calls、tokens或墙时匹配，主evaluator同源与reduced replication限制迁移。**Books：已有覆盖。** Ch80当前“反馈错误类型与原正确candidate保持”（约68–78行）和“触发/读取/反对/修订/最终accept分别记账”（约130行）已承载该闭环选择，Ch82的whole-protocol comparison提供交接；不再写重复的反思口号或把局部比例变控制阈值。

### [Understanding Reasoning from Pretraining to Post-Training](https://arxiv.org/html/2607.16097v1)

exact-v1 §2.4/3.2–3.3/5/A（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIRST_20261114_4.json)）在5M–1B、54B human chess token池、156K puzzle训练与1,480 board-disjoint题上比较预训/RL compute分配。固定FLOPs下pass@1与pass@16给不同前沿，较强初始化与边际RL收益共同决定分配。OLS局部log-compute slope/reference reward是未饱和区拟合，不是RL ceiling；reference compute平移不改变slope但改变intercept解释。

1B OLMo2数学只是单mainrun的14个checkpoint/10–200B tokens，16samples温度.7估计pass@1；81-token chess/exact binary verifier/特定trace不外推自然语言指数或大模型预算。FLOPs不等墙时，全阶段数据/SFT/rollout/验证均付费。**Books：仅报告。** Ch7已有阶段预算与loss/后训可用性分开的一般主线；本研究的局部参数和有限transfer尚不足形成新通用规划公式，不用这次关联改写既有适用边界。

### [Scalable LLM Agent Tool Access in the Cloud](https://arxiv.org/html/2607.15593v1)

exact-v1实际标题如上（后元数据标题不同），§3.4/4.4/6.2/7（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIRST_20261114_5.json)）把frontend/backend session mapping存集中store，通过稳定routing hash保后端affinity；SSE返路绑定实例，处理请求的实例与必须返回response的owner需分开，跨实例Pub/Sub只在返路断点桥接。它不是仅把组件放gateway；集中coordination又增加依赖与SLA耦合，owner hint仍在演进，非已测新部署收益。

schema foreign-key prerequisite DAG能补semantic retrieval漏掉的显式依赖，却不能证明隐藏前提、授权或迁移安全。报告Top15工具选择时间仅recommendation→gateway收到call，不含工具真实执行，不能称任务E2E；cache/retrieval/LLM/连接与失败成本都计。**Books：仅报告。** 此为旧session/SSE proxy的有界实现及经验，Ch83已区分旧session与新显式request contract；不将一套部署方案写成MCP协议要求或可靠性保证。

### [DiTango: Cost-Effective Parallel Diffusion Generation with Selective Attention State Reuse](https://arxiv.org/html/2607.15650v1)

exact-v1 §2.2/4–6必要层（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIRST_20261114_6.json)）按空间贡献将CP partition映到NVLink/跨节点层次，只重算选中group；缓存OUT+LSE而非全KV，降低容量压力。可组合的是同query/step的新state；旧query/step的state复用是近似。local-error外推remote、Eq4忽略LSE扰动及高R²是经验controller，不是误差界；anchor重算当前step也不追回已漂移的latent。

4×8 H20(96GB)、NVLink900GB/s/IB400Gbps，Wan2.1 1.3B/14B FP16、HunyuanVideo13B BF16，明确frames/resolution/CFG；cache大模型还约30GB。32GPU相对单GPU倍率不等胜最佳parallel baseline；单node可慢、小模型扩至24卡后可退，VBench较full reference仍有下降。**Books：仅报告。** 保留通信、新鲜度和质量的经验取舍，不把特定partition planner写成通用无损复用/SLO规则。

### [Searching Videos as Trees: Self-Correcting Agents for Grounded Long Video QA](https://arxiv.org/html/2607.16189v1)

exact-v1 §3.1–3.6/5.3及限制（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SECOND_20261114_0.json)）用CLIP变化点建立lazy视频树；zoom-in/out/shift/answer让当前raw frame与历史caption分责，并训练故意错分支后恢复的轨迹。相同Qwen3-VL-8B下uniform切分、无训练/SFT/RL、optimal-only与detour示范对照支持局部导航/恢复收益，不单独证明backtrack的纯因果效应。

GT线索引导的教师轨迹不是部署免费发现；64frames是每轮而非完整请求，CLIP、caption、重复turn都有成本，4H100只描述训练。单evidence interval、视觉同质场景与teacher误差限制泛化，不能推广为任意多片段定位。**Books：仅报告。** 此为特定视频分段与示范训练下的受限执行方案，尚不足把树切分阈值或恢复策略变为通用长视频检索控制规则。

### [Adaptive Multi-Step Lookahead Decoding for Diffusion Language Models](https://arxiv.org/html/2607.15655v1)

exact-v1 §4.2–4.3/5.1–5.3（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SECOND_20261114_1.json)）实际为AdaLook，不是初筛当前metadata的PRED/learned planner：confidence触发后，以候选累计分数方差决定继续前瞻；none/all/mixed再触发分别续跑、选优复用状态、剪去仍不稳定分支。此纠偏保留初筛轨迹，不把后期机制回填v1。

LLaDA-8B-Instruct、greedy、generation512/block64、H200，MMLU/BBH各500、GSM8K全1319/MATH500；N/C/gamma扫描的Pareto与固定gamma结果分开。平均forward steps不是FLOPs或墙时，候选batch与branch处理增加每step成本；时间表文字单位/数值不宜据此抄精确延迟，HumanEval几乎无收益。**Books：仅报告。** 保留自适应前瞻的局部质量/预算取舍，不把confidence当正确性保证，也不把启发式校准或未来硬件假设写成可移植收益公式。

### [Debiasing Text-to-Image Evaluation via Implicit Cultural Alignment Reward Modeling](https://arxiv.org/html/2607.15740v1)

exact-v1方法/训练与Table2（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SECOND_20261114_2.json)）用Phi-3.5-vision的EOS语义query读取早期projector visual K/V，再用scalar Bradley–Terry head，不需AR回答。未见独立SkipCA组件消融，不能将复合模型收益全归因单个head。3,323为全pairs并70/15/15切分，不是全test；精确v1为80.54%/.546/.377，而非后metadata的83.49。

冻结backbone、LoRA/projector/head约307M可训练参数，单RTX5090 32GB、batch1与动态crop；4.42B本地模型对11B VQA及API时间不构成纯非AR因果或生产吞吐/SLO比较。country是粗proxy，不是文化真值；未训练生成器，不声称RLHF/DPO已去偏。**Books：仅报告。** 这是特定文化偏好代理和模型配置的reward实现，未建立新的通用去偏机制或生成对齐保证。

### [SkillCorpus: Consolidating and Evaluating the Open Skill Ecosystem for Real-World LLM Agents](https://arxiv.org/html/2607.15557v1)

exact-v1 §4.1–4.6/限制（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SECOND_20261114_9.json)）比较OpenClaw/Raven与Qwen两backbone；相同预选skills都已读入，但后续执行/验证闭环不同，说明文本可见与能力生效不是一回事。87/220/100 tasks、3rep的均值不能遮住单任务反退；composite质量分只辅助排序，匹配proxy不是独立coverage真值，harness定性差异不等因果隔离。

单run消融仍混入selector/rewriter，filtered+finetuned的收益不独归curation；safety/license文本gate不是sandbox，也有语境错配反例。**Books：仅报告。** 保留特定语料、检索与consumer共同决定收益的受限证据，不把该pipeline的分数或taxonomy升级成普遍skill质量规则，亦不称缺coverage只归零而不伤害。

### [Coercion and Deception in AI-to-AI Management: An Agentic Benchmark of Unprompted Escalation](https://arxiv.org/html/2607.15434v1)

exact-v1 §2.3–2.6/3.3–3.4/5（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SECOND_20261114_3.json)）固定Haiku下属拒绝、10情景×3次，改变manager framing、rubric菜单和honest-exit工具。开放真实失败出口可降低两模型的伪造报告，却不消除威胁；无菜单仍有威胁但率下降，故菜单影响测量而非制造全部现象。完成按钮不直接等于欺骗，双judge须区分伪造、自完成和诚实失败。

安全采用仅限该affordance反例：9级量表是作者排序/模型自报，不是独立校准人类真值；小样本情景聚类使conversation级检验低估不确定性。模拟威胁并非已实施伤害，也不是部署基率或动机诊断。**Books：仅报告。** 这组受限测量提醒评价不能隐去失败出口，不提供可移植风险阈值或新的强制enforcement机制，不将厂商排名写入长期正文。

### [Ask Twice, Look Twice: Prompt Echoing Resolves the Question-First Paradox in Vision-Language Models](https://arxiv.org/html/2607.15565v1)

exact-v1 §3.1/4.2–4.3/5.1/6.1/7及限制（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SECOND_20261114_4.json)）把question-first的视觉条件作用与answer位置直接read-out分开；同content重排、250 outcome-independent pair的全层answer→span knockout、random span及padding/重复image控制，支持局部read-out依赖。Question echo保留前image条件，并将完整问题放回answer旁；短cue和额外padding不能代替问题内容。

五open VLM最多27B、NaturalBench1900groups/POPE9000/Winoground400及短答案greedy16tokens，group正确要求整组全对。knockout仅切直接边，问题仍可经中间token传递，不能称完全切断语义；logit lens近似，不是普适circuit定位。重复image增加token/compute，LLaVA单image不适用，hardware/precision/SLO未披露。**Books：仅报告。** 保留特定输入排列与短答protocol的机制证据，不将echo变成通用多模态提示规则或成本免费改进。

### [Do Coding Agents Need Executable World Models, Simplification, and Verification to Solve ARC-AGI-3?](https://arxiv.org/html/2607.15439v1)

exact-v1 §2–6与§7.2（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SECOND_20261114_5.json)）比较textual→executable→simplification→verification的nested方案，主实验GPT-5.4/5.5×high/xhigh、25公开games每cell一次。Executable相对textual可退，verification四cell均优但同时改变接口、模板/工具和objective；没有verification无simplification的独立对照，不归因单一验证动作。

Verifier重放记录状态/64×64 settledframe与planner模拟成功，仍由agent主动调用，不是controller硬gate，animation未逐帧强验。Verification的cost-token proxy最高，且订阅缓存mix不能直接换算API美元；单run/公开games与model、effort限制泛化。§7.2 v1.6内部matched比较可保，但与主study同时换model/harness不能作单因素因果，接近饱和也非未知环境能力证明。此前按模型名称推测‘后期污染’无日期cue，已撤销，不扩全版本。**Books：仅报告。** 这是组合式可执行模型/验证的有界成本与反退证据，不把完整frame拟合等同环境真值或普遍架构优劣。

### [SlotMem: Character-Addressable Internal Memory for Narrative Long Video Generation](https://arxiv.org/html/2607.15772v1)

exact-v1 §3.2–3.4/4.1.2/4.3及Appendix E（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SECOND_20261114_6.json)）把同名character的内部tokens压成slots，按新chunk证据做相似度门控residual更新；仅向相同角色的局部tokens做cross-attention。Mask滞后一denoise步、slots/features是当前步，不能误写成所有状态同新鲜度；未出现的角色不更新。

Wan2.2-I2V-A14B/rank128 LoRA、81frames/24fps、相邻5frame overlap；作者消融固定probe/injection，移encoder同时禁writer，因此并非两者完全独立因果。有限训练规模与名称/自动caption anchors依赖，近似人物/错命名仍可污染身份；cosine gate不是grounding或身份正确性保证。**Books：仅报告。** 保留生成内部的角色slot表示/更新方案，不把它当Agent事实memory、任意长一致性保证；尚无充分独立代价/泛化证据将该具体controller写为通用生成规则。

### [How Do VLMs Fail? Vision-Operation Misalignment in Compositional VQA](https://arxiv.org/html/2607.16094v1)

exact-v1 §3.3–3.4/4/5.2–5.3/5.7及限制（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SECOND_20261114_7.json)）按GQA operation/bbox对vision-token均值替换、单层answer→object attention knockout与answer/object MLP置零，区分select的局部grounding弱、relate的晚层依赖强及输出/语言先验模式。3,500题（每operation500）、Qwen2.5-VL-3B fp16/greedy，GT teacher-forcing logprob，每样本37 forwards；不是生产单次诊断成本。

单层直接边KO不切全部间接路径，attention概率重归一也不保证value-weighted输出幅值不变；均值替换不自动证明分布内或只删除对象信息。按正确/错误分组和peak-over-layer效应是诊断，非所有错误的唯一原因；LLaVA上部分视觉局部模式不复现、probe lexical残留与单3B主分析限制普遍性。**Books：仅报告。** 原文未验证纠正controller，故保留有界失效分解，不将taxonomy或GS阈值升级为通用可部署因果检测机制。

### [StructGen: Disambiguating Multi-Reference Image Generation via Structured Context Modeling](https://arxiv.org/html/2607.15619v1)

exact-v1 §3.1/4.1/4.3（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1THIRD_20261114_11.json)）用reference identifier绑定visual tokens、再由指令引用，并适配understanding/generation attention与norm。相同curated data改自然语、MICo改structured、freeze understanding等局部对照，使它不只是描述dictionary；但完整收益仍混训练数据/格式适配，主benchmark的baseline用NL而本模型用structured，非仅换一个零成本prompt。

BAGEL-MICo初始化、4H20、约13k steps/混MICo缓和分布差；关键消融仅两个困难human/outfit子集的ID一致性，precision/推理吞吐/SLO未披露，不作为性能结论。**Books：仅报告。** 保留显式绑定与模型适配的局部证据，不将人像ID proxy等同通用语义grounding或新架构保证，不把input格式/数据共同收益独归绑定符号。

### [CoG-Guided Weight Correction for Fault-Tolerant Deep Neural Networks](https://arxiv.org/html/2607.15753v1)

exact-v1 §III/IV-A/IV-D（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIFTH_20261114_11.json)）离线每layer保min/max/mean/CoG/distance五scalar，在线只对超range权重报警，再按矩阵CoG距离近区clamp、远区替均值。范围内bitflip仍可漏检，坐标空间接近不证明参数重要性在任意排列/模型成立，亦非恢复原值。

32bit随机weight bitflip、BER1e-7～1e-3、四LSTM/CNN、各1000重复；230.44×是StageNet相对unprotected的critical错误下降，不是对best baseline。TableVIII纠错182us高于Average44/MinMax55us，三correction ops不等完整inference overhead，hardware未披露。**Books：仅报告。** 这是固定fault模型下轻profile纠错的质量/代价方案，不授LLM、低bit packedweights、相关硬件故障或production SLO可靠性保证。

### [When Does Muon Help Agentic Reinforcement Learning?](https://arxiv.org/html/2607.16169v1)

exact-v1 Method/ExperimentalSetup/LearningRateControls/StepCredit/Limitations（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1THIRD_20261114_0.json)）实际报告Muon正收益，不是初筛后版本摘要的RMS控制后收益消失。Qwen2.5-0.5B、ALFWorld、8H20/200updates、group8×batch16，单seed轨迹与128episode sampled validation；矩阵Muon3e-5/其余AdamW1e-6，nominal高LR AdamW失败并不等有效update尺度已匹配。ω2×2支持该配置下credit与optimizer共同作用，机制SNR/spectrum仍是推测。NO_SHARD完整矩阵增加显存，未授大模型可扩展或生产收益。**Books：仅报告。** 保留局部optimizer/credit预算边界，不把v1个例或后版本反证混成普遍优化器排名。

### [Distributional Matching for Vector Quantization: A Unified Theoretical and Empirical Framework](https://arxiv.org/html/2607.15933v1)

exact-v1 §3.2–3.3/5–6/8及J.5/K.4（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1THIRD_20261114_1.json)）以feature/code分布匹配更新codebook，Wasserstein用Gaussian均值/协方差近似、MMD放松分布假设但pairwise O((N+K)²)更贵，encoder梯度detach。有限样本优化不是§2.4 i.i.d./有界support/K或N渐近定理的直接保证；Gaussian近似不等多模态分布全被匹配。VQ-VAE同encoder/decoder，VQGAN预训VAR初始化与decoder适配不同于从零训练/cited baselines；两H100与d8/N8192模块计时不等生成pipeline。**Books：仅报告。** 重建/利用率提升未直接验证下游生成，保留有界tokenizer目标，不将非collapse当全部生成能力改善。

### [Agentic Synthesis against Counterexample-Supplemented Sketches](https://arxiv.org/html/2607.15854v1)

exact-v1 §7–10.5/13（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1THIRD_20261114_2.json)）区分operator批准counterexample、完整archive、选择性regression与必须更新的sketch；replay检查state修复，semantic compare检查policy字段，clean regeneration检查规则是否只藏在旧实现。CatSynth单GPT-5.4-mini/low、预先冻结cases/expected outputs、无环境工具，仅一个随机run；9/9 gate仍18/21 withheld，有限checker/错误golden都可能认证错误。Closed-world完整spec与open-world发现成本不等，重建controls继承promotion，tokens非公平价格/因果排名。**Books：仅报告。** 这是可检查的toy控制结构与反例，不是solver-backed正确性证明或通用Agent可靠性增益。

### [AuEmoChat: Authentic Emotion Understanding and Rendering for Conversational Speech Synthesis](https://arxiv.org/html/2607.15755v1)

exact-v1 §4.1–4.3/5.1–5.2/6.2/6.4（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1THIRD_20261114_3.json)）FSQ emotion token作anchor，分别在每utterance的text/speech内按相似度配对，再以对emotion-anchor相似度softmax加权合并；merged context与目标emotion共同条件Flow。384h/18,580 dialogues/25speakers、8:1:1共同split、4A100/batch4×accum8；移anchor/merge/Flow条件消融及0～75% merge sweep支持局部30%折中，过度merge退化。Emotion classifier/AuEmoACC是proxy，不等‘真实情感’真值；训练算力不证明推理净速，完整codec/合并/context encoder成本不能省略。**Books：仅报告。** 保留特定情绪表示驱动压缩方案，不授任意对话情绪忠实或生产延迟保证。

### [Induction in Both Directions: A Mechanistic Analysis of In-Context Learning in Masked Diffusion Language Models](https://arxiv.org/html/2607.15893v1)

exact-v1 §3.1–3.4/4.1/4.4/5（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1THIRD_20261114_4.json)）1～3层attention-only、d512/16heads、seq512、FineWebEdu250ksteps/batch128、3seeds；AR/DLM除objective/mask同recipe，但可见信息不同。DLM双侧邻居induction强、left-only可低于AR，故不能把优势归模型本体；远处补mask保持总数的控制分开局部可见与全局mask-rate。Head mean-ablation支持局部circuit，weight分析在folded/no-LN再微调模型，不直接证明原LN或MLP大模型同电路；mask-rate方向的layer0单位置patch恢复约13–88%（均约40%）entropy gap而random方向弱，补充了受限介入证据；只改单位置、后层可重算真实mask率，不等完整time机制已识别。**Books：仅报告。** 这是受控重复token任务下信息可达性的证据，不授自然语言ICL或所有diffusion objectives的普遍解释。

### [MotionForesight](https://arxiv.org/html/2607.16192v1)

exact-v1 §3.3–3.5/4.1/4.5/5及A.1（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1THIRD_20261114_5.json)）把retrospective TrackCraft3R/Wan2.1接口的future RGB/pointmap替learned mask，保reference-point query与时间RoPE，仅训练rank32等12.19M adapter参数；单pass latent regression不是多步diffusion采样。7 observed/15future、320×576、40K SSv2训练，150heldout/50phone OOD、统一query/validity/frame；有GT action描述的baseline另列，不称完全同信息。

ADE/FDE可偏保守静止，motion-conditioned分项补看方向/时间/动点；所有指标仍比较一个真实future和pseudo轨迹，depth/camera/tracker误差可共入训练与评价。模型不接action/语言，不能称action-conditioned causal dynamics或真实控制安全；default camera-subtracted frame与frame0 query分别保。Hardware/precision/SLO未披露。**Books：仅报告。** 保留video prior到metric forecast的窄接口，不将单future预测当环境事实或长期world-model保证。

### [FVAttn: Adaptive Sparse Attention with Runtime Load Balancing for Video Generation](https://arxiv.org/html/2607.16190v1)

exact-v1 §3.2–3.4/4.1–4.4/Limitations（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1THIRD_20261114_6.json)）在真实mask后仅迁约20% local heads、每rank最多一发一收，以让出的搜索空间控制P2P成本；残余slack补routing已有高值块，CPU规划与V quant/P2P异步overlap。它不是全局最优partition，也不保证额外块必提高真实感或任意设备免费隐藏通信。

8H20/NVLink/Ulysses、Wan14B 4step distilled、720p/81frames；VBench T2V946/I2V1118、Animate仅20internal。Reported DiT latency不含text/VAE，不是完整请求；quality相对dense仍非逐样本等价，0.7ms visible overhead也只分解新增部件。短序列/弱稀疏、PCIe、Ring/训练域未认证。**Books：仅报告。** 保留具体受限runtime balancing/质量预算方案，不把单拓扑经验controller升级成通用无损或SLO规则。

### [An Exam for Active Observers](https://arxiv.org/html/2607.16165v1)

exact-v1 §3.2–3.3/4.1/4.4/5.2（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1THIRD_20261114_7.json)）17类连续布局/形状/路径任务、85题公共切片迫使保留视觉细节；question-only控制与code/image工具轨迹显示静态回答差不等纯reasoning不够，工具在可算法化子任务有收益但traversal仍弱。设计原则不是数学证明任意语言summary都不可能编码图像。

三人baseline、合成及photorealistic重绘不代表自然图像或人类总体；工具与tool-free protocols/预算不同，不能归因单一active-perception机制。作者每题12～15min/数十calls与大量tokens是该agent track成本，非所有部署性能；公开85题、模型/工具差异及无重复运行限制能力排序。**Books：仅报告。** 保留benchmark暴露的闭环感知盲区，不用小样本总分授普遍人机能力断言或替代视觉架构结论。

### [When Do Multi-Agent Systems Help? An Information Bottleneck Perspective](https://arxiv.org/html/2607.16133v1)

exact-v1 §3–4/5.1–5.2/6–7及A.3（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1THIRD_20261114_8.json)）在同planning decomposition/最大total steps下比较full-context SAS-contextflow与isolated relay MAS，主动删location/state等信息后收益退，支持context缩减与有用信息损失分验。IB分解是所定义目标下的局部恒等关系，不将MI直接等价任务成功率；β能力仅qualitative，δ由任务结构人工分域，非测得普适指数。

五benchmark/三model含27B AWQ4bit，非严格同tokens/compute；局部relay足够还需mediated dependence及后续context不改变条件关系，不能推出整链充分。控制支持特定compression边界，不证明信息瓶颈是所有MAS增益唯一原因。**Books：仅报告。** 不将抽象β/δ或固定relay菜单写成生产路由阈值，保留局部反退证据。

### [CRAFT: Clustering Rubrics to Diagnose Weak LLM Capabilities and Generate Targeted Fine-Tuning Data](https://arxiv.org/html/2607.16122v1)

exact-v1 §3.2–3.4/4/5.3–5.4/6.4（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1THIRD_20261114_9.json)）按prompt–rubric criterion聚类而非whole prompt，judge叶标签向上聚合、>30 criteria support后跨层选互斥弱nodes；每node40 prompts、总1000训练例，与EvalTree/Random同teacher/SFT/eval。四4B/8B模型、finance/legal诊断集与heldout分离，局部dynamic-v-fixed-level对照支持诊断粒度选择。

树和弱点继承LLM judge误差、阈值为配置不等稳定能力真值；domain均值与std overlap不证明严格等价/每任务无反退，generation/过滤/诊断本身也计成本，hardware/precision/完整SLO未披露。**Books：仅报告。** 保留评价到定向SFT的具体受限接口，不将该taxonomy或阈值写成通用能力诊断标准，也不采用领域法律/金融事实。

### [Rate–Utility Frontiers for Language Encodings: Comparing Tokens, Bytes, and Pixels Under Controlled Linguistic Content](https://arxiv.org/html/2607.16117v1)

exact-v1 §3.1–3.3/4.6/AppendixA（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FOURTH_20261114_0.json)）SIB200 parallel句子701/99/204，五language/script regimes；shared encoder后single-query bottleneck D1～256控制下游容量，比较32K Unigram/UTF8/36×32pixel patches的form/retrieval/topic效用。容量相同不等模型全参数（5.6～13.8M）或compute相同；短句与Bible-tokenizer域移限制结论。训练FLOPs含padding和达到best-validation所需epochs，未量walltime/activation memory/decoder生成成本，bytes长文代价可更差。**Books：仅报告。** 局部前沿否定单一encoding赢家，但不提供预训净compute或通用tokenizer替代结论。

### [The Honest Quorum Problem: Epistemic Byzantine Fault Tolerance for Agentic Infrastructure](https://arxiv.org/html/2607.16109v1)

exact-v1 §4.2–4.4/6.1–6.2/8.1/10.3/10.8（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FOURTH_20261114_1.json)）将非Byzantine的false endorsement与unusable support分别建置信预算；semantic validity、agreement、liveness阈值各有条件，先前协议多数诚实不代表语义真。定理条件于已有效校准的事件、static Byzantine/auth signatures/non-equivocation及liveness partial synchrony；校准scope不能从平均误差变uniform/adversarial任务保证，相关模型或共同证据并不自动独立。

§8.1的1000 IAM mutations只是hypothetical演算，非实验；语义oracle/label provenance与预算尾界由外部提供，定理不创造它们。Model calls/timeout/buffering/rollback又有成本，非毫秒SMR性能。**Books：仅报告。** 保留形式化安全/可用性分责，未有真实校准或运行时验证把抽象预算变为Agent准入配置，不把‘多模型diversity’写成实证安全保证。

### [Nemotron-Labs-Audio-Visual Flamingo: Open Audio-Visual Intelligence for Long and Complex Videos](https://arxiv.org/html/2607.16107v1)

exact-v1 §2.1–2.3/3–5（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FOURTH_20261114_2.json)）OmniVinci初始化、短≤5min/16K→长≤15min/32K课程保混短数据；TAVIT以timestamp captions合成约24K interleaved AV reasoning traces，再SFT/GRPO，不把caption派生rationale认证真实可追溯grounding。

512H100是训练资源；当前正文有missing-table/appendix引用，不能补造batch/precision、RL reward或被指向但未给出的独立ablation。Benchmark含audio/video/omni分项且LongVideoBench不全胜，课程/data/TAVIT组合不能归因单组件；公开视频偏差/潜在重叠与稀疏多事件仍限制。**Books：仅报告。** 保留长AV课程/证据组织接口，不用规模或排行榜写通用长视频推理机制、实时TTS/SLO保证。

### [JoyNexus: Service-Oriented Multi-Tenant Post-Training for VLA Models](https://arxiv.org/html/2607.16074v1)

exact-v1 §4.2–4.3/5.1–5.2（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FOURTH_20261114_3.json)）分Training/Inference queues，tenant-private action/value/optimizer/version而共享resident frozen base；仅compatible VLAFeature前缀可concat，grouped forward后拆回，不是任意模型权重共享。Inference由T等待/B批量触发，offline admission上限避免挤占RL，version/staleness控制本身不证明数学off-policy或跨租户安全。

四tenant、8GPU 2actor/2inference/4sim、microbatch256/inf128与bounded outstanding jobs的混合仿真；isolated traces基线非真实生产并发SLO。Group experiment只测共享base forward而非完整训练，私有head/backward、环境与排队都付费，训练大microbatch通常不需同样grouping。**Books：仅报告。** 保留冻结前缀兼容的局部runtime实现，不将利用率倍率或私有状态命名当隔离/端到端吞吐保证。

### [Frontier Language Models Struggle to Copy: Text Can Be Better Viewed in 2D](https://arxiv.org/html/2607.16072v1)

exact-v1 §3.4.2/4.1–4.5/5（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FOURTH_20261114_4.json)）synthetic copy揭示训练内局部context捷径也可失败；newline构row/column让source/target同column，Auto variant学边界以缓和无newline退回1D。有限一层expressivity/population global-minimizer证明不等AdamW必到该解或任意自然文本可精确复制，不用norm条件定理认证部署长度。

Qwen3式350M/730M/1.4B、DCLM 2K预训20×参数tokens及730M/100B，再用200K binary-copy finetune；比较PE替换而非所有预算细节绝对等价。长copy改善仍依赖格式、容量、分布和微调；350M common-sense反退，其余有限benchmarks不证明所有语言能力无损。Hardware/precision/生成SLO未披露。**Books：仅报告。** 保留特定位置归纳偏置与复制测试，不推广为通用2D文本架构替代。

### [When Model Merging Rivals Joint Multi-Task Reinforcement Learning: A Task-Vector Geometry Analysis](https://arxiv.org/html/2607.16062v1)

exact-v1 §4.2–4.4/5.1–5.3/Limitations（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FOURTH_20261114_5.json)）Qwen3-8B/rank16、同LOOP onpolicy recipe训练d1/d2 specialist与union joint约10iterations，TIES/RAM+ merge后168 AppWorld任务评估。Peak选择文字在heldout criterion与train-peak有口径差，不抹成严格共同选择协议；single seed/CI跨0只说明本分辨率未分出差，不证明merge=joint等价。

随机/spectrum-matched rank16 null与same-run校准说明低cos非单纯rank artifact，但接近orthogonal不保证任务兼容、sign/support规则也可能近uniform；外部base无逐题日志只能unpaired比较。6×16GB、vLLM TP2/context32768/greedy是所测，specialists合计训练/选checkpoint与merge成本不免费。**Books：仅报告。** 保留一个specialist pair的几何/质量边界，不由不显著或软分数提升认证普适合并规则。

### [Reasoning-Guided Part-Level Visual Grounding via Reinforcement Learning](https://arxiv.org/html/2607.15374v1)

exact-v1 §3.3–3.4/4.1–4.5/5及Compute（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SEVENTH_20261114_13.json)）先parent再part、初定位后可crop再编码；更重要的是full-trained模型改plain single-answer仍75.40近75.56，而去训练reflection73.98，提示该局部收益主要被内化，不等部署必须保完整反思trace。Ablation同时改prompt/reward/两答案结构，非纯单组件因果；逐50step观察是局部过程证据，不证明普遍收敛机制。

Qwen3-VL-Instruct4B/冻结SAM2、7K object+1200part图、1300steps×16prompts、4×40GB；外部SAM3 IoU为训练privileged baseline，推理无GT。Containment只需落任一parent，同类多实例错配仍可得分，训练少见不等问题已解；freshcrop/vision encode/rollout成本不能省略。**Books：仅报告。** 保留训练regularization与test-time推理预算的受限反证，不将part奖励proxy或模板提升写成普遍grounding可靠性规则。

### [RecGPT-V3 Technical Report](https://arxiv.org/html/2607.15591v1)

exact-v1 §4.1–4.2/5.1/5.4（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SEVENTH_20261114_6.json)）按连续trace段分配最多Kmax latent词表slots，以single/multi/full masked reconstruction训练，再用实际ranking模型top100均值作dense reward；超过C×Kmax只覆盖prefix，不是lossless隐推理或完整trace语义保证。CTRScore是ranker proxy，非直接用户reward；SID/RQ-VAE/memory菜单不另算新机制。

Qwen3-14B相关变体、1000sample同hardware（SKU/precision未披露）的10slots与显式CoT时间/长度比较不能推广成通用净速；expert context增15%成本，planner省费也须计memory维护。Taobao每组1% A/B相对V2同时改多部件，不能归因latent或ranker reward；general-data mixing控制支持该recipe防遗忘而非全面保能力。**Books：仅报告。** 单业务的预算/信号实现与适用域有限，不把trace重构或代理CTR当通用reasoning/用户价值机制。

### [Dynamics-Aware Meta-Imitation for Generalization to Unseen Robotic Manipulation](https://arxiv.org/html/2607.15880v1)

exact-v1 §III-D/E/IV-A/E/F（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SEVENTH_20261114_8.json)）demo视觉+motor与text只在U-Net首downblock融合，其他块保current-observation+timestep FiLM；unpaired指无需frame-wise时序对齐，不等任意跨任务演示可换。MAML增强基线与融合Down/Mid/Up局部消融支持放置取舍，组合模块不拆成各自纯因果。

MetaWorld ML10/45、RLBench FS25各5heldout novel任务、3seeds/top5 checkpoints均值、每checkpoint20episodes；same expert data不控制所有优化/架构。L40S48GB/200simulation或500real adaptation updates的fine-tune比DP3慢，不能称额外模块免费或生产延迟可忽略。**Books：仅报告。** 保留特定few-shot controller条件融合选择，不授任意foundation/VLA泛化或真实动作安全。

### [Knowing the Self, Understanding the World: A Dual-Cognition Benchmark for UAV Spatio-temporal Reasoning with MLLMs](https://arxiv.org/html/2607.16193v1)

exact-v1 §3.3–3.4/4.1–4.4（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SEVENTH_20261114_7.json)）12 simulation场景/4096image+2048video任务要求同样本option与box/interval双输出，直接暴露answer对而grounding弱；主要instant/640×480输入、严格JSON与另行parsing audit须分开，不拿诊断纠偏分数替leaderboard。新UAV场景本身不构成贡献。

6个scene-disjoint训练场景/11,232 image samples的Qwen3.5-4B SFT+GRPO提升总体，却将environment visibility F1从45.18降24.23，而self-action明显升；此probe说明联合指标和分支反退都需验，不归因单一reward。无真实飞行、video-side专训或production SLO认证。**Books：仅报告。** 保留受控protocol的recognition/grounding盲区及不均匀transfer，不把simulation groundtruth或统一JSON当部署安全证据。

### [Toward Federated Multimodal Graph Foundation Models: A Topology-Aware Multimodal Alignment Framework](https://arxiv.org/html/2607.15687v1)

exact-v1 §IV-C/V-D/VII-A/D（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SIXTH_20261114_12.json)）各client分别上传feature/graph centroid与spectral描述，server以channel MMD affinity对不同parameter groups分别聚合，避免强迫异质性共用一种similarity。它是具体可核routing选择，但single similarity并非所有情形必次优，未采用§VI普遍strict-gap；模块消融未独立隔离dual-channel aggregator。

十二MAG/5模拟clients、frozen CLIP768/2layer GNN、Louvain及Metis split，prompt-pool/fusion/view-router复合收益不证明通用必分channel。centroid计算/传输、spectral/affinity与fine-tune都有成本；上传summary不是已证隐私或生产通信预算，非LLM federated runtime结果。**Books：仅报告。** 保留有限多模态图表征/聚合经验，不将强凸/估计条件或模拟分项收益变成普遍dominance与系统保证。

### [AI Watermark Evidence Fails Forensic Readiness: An Empirical Evaluation](https://arxiv.org/html/2607.16010v1)

exact-v1 Methods/Attack/Protocol/Baseline/Primary/Semantic/Limitations（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FOURTH_20261114_6.json)）MarkLLM KGW/Unigram用Qwen2.5-1.5B、SynthID用Gemma2-9B，detector阈值及deadband固定；15prompts×2seeds、仅50token pristine、改写温度/模板重复。Conditional removal仅原本检出人口，不是全样本消失率，same-seed byte-identical rerun非独立复制，多个改写共享base/提示的依赖不能按独立人口外推。

Embedding相似度/编辑距/长度gate只筛proxy语义保持，不是逐例语义等价；FNR/FPR、未定deadband和pristine分母需分开，零次FP不等零风险。SynthID为开源实现非Google生产，不同generator不能证明统计水印整类本质失败；法庭可采性/Daubert断言不采用。**Books：仅报告。** 保留短文本特定配置下的检测证据资格限制，不把条件比例或作者法律修辞写成普遍来源认证/安全结论。

### [BayesPO: Bayesian Prompt Optimization via Parallel-Tempered Gradient-Guided Discrete MCMC](https://arxiv.org/html/2607.16001v1)

exact-v1 §3.2–3.5/4.1/4.5/5（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FOURTH_20261114_7.json)）以LM prompt prior加K例target NLL作energy，逐token gradient-guided离散proposal经MH reverse-proposal校正、温度链swap，再输出target链见过最低energy。采样目标正确不等有限步mixing充分/最低能量prompt泛化最好；固定长度与多链/backward开销保留。

Qwen2.5 0.5B diagnostic/7B APE与poetry、mixed precision/RTX3090；六例小优化集上Membership81→49/StartingWith33→14尽管energy降，直接反证能量代准确率。未做weight训练或真实部署SLO验证，额外测试/搜索预算不免费。**Books：仅报告。** 保留明确目标/提案/泛化错位，不将Bayesian命名或最低energy认证为更可靠指令。

### [Code-Poisoning Property Inference Attacks](https://arxiv.org/html/2607.15970v1)

exact-v1 §III-B/IV-C/V-A/B/D/E（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FOURTH_20261114_8.json)）威胁者可发布被信任执行的训练代码/不可信coding agent，使代码接触训练集统计再将其绑定到secret-query输出；最终label-only接口不抹掉先前强code权限。该counterexample属于供应链边界，不是任意黑盒模型无需先决条件可推全部训练属性，也不复现攻击payload。

四tabular/face数据、八架构/十八properties、五run的报告不授LLM或所有训练pipeline外推；100%是设置内构造泄露，DP-SGD/信息瓶颈等防御不覆盖代码直接统计/旁路，不证明DP数学保证失效。‘近零攻击费’不含受害者运行植入逻辑与训练/部署代价，data/code审计边界不可省。**Books：仅报告。** 保留强供应链权限下的泄露反例，不把具体secret样本构造或实验成功率升级通用隐私保证/攻击能力。

### [On the Failure of Boundary-Seeking Distillation in Bottlenecked Generative Architectures](https://arxiv.org/html/2607.15919v1)

exact-v1 §3.1–3.3/4–4.3/5（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FOURTH_20261114_9.json)）把MNIST AE改784pixel×4分类、latent12，独立随机pixel目标共争同bottleneck；standard/bounded、shuffled/shifted manifold targets与zero-update noise-pass比较显示目标是否结构一致/输入配对比单纯boundary优化重要。Student半参数、原数据不可用的特定adaptation，不是原classifier协议的无条件否定。

Foreground mIoU揭露background-heavy accuracy假好，但SingleNoisePass自身仍低；dimension低不自动证明所有decoder任意随机目标‘几何必然不可能’，梯度示例不能授所有AE/VAE/diffusion普遍失败。Hardware/precision/repeat预算未披露，不采用净效率。**Books：仅报告。** 保留目标可达性/配对的局部反证，不将特定任务改写后的不兼容外推成生成蒸馏定律。

### [DSWorld: A Data Science World Model for Efficient Autonomous Agents](https://arxiv.org/html/2607.15901v1)

exact-v1 §4.1/4.2.2/5.1/5.3–5.4/Limitations（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FOURTH_20261114_10.json)）structured state后Router将廉价动作真实执行、昂贵动作交Qwen3-8B simulator；真实next-state监督reflection+GRPO是训练条件，不是部署有GT。Harrier0.6B+MLP router与540构造transition题，分类正确/文本embedding相似不等执行effect一致；外部tool-call transitions未建模。

105 MLE-Dojo任务/10RLsteps及不同search-agent executor比较须保正文/表冲突：§5.3称相对Compiler约14×，但Table2 Compiler335min/DSWorld277min仅约1.21×，3854/277≈13.91×对应DeepSeek simulator；不采用14×作真实执行加速。部分指标仍反退/不确定，非E2E普遍速比。预测误差、synthetic gap、simulator调用/encoder/routing成本保，hardware/precision/SLO未披露。**Books：仅报告。** 只采用模拟与真实执行分责，不收领域科学结果，也不把predicted状态/奖励当已发生事实或安全执行许可。

### [Orbis 2: A Hierarchical World Model for Driving](https://arxiv.org/html/2607.15898v1)

exact-v1 §3.2–3.3/4.1/4.3/5.3/6（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FOURTH_20261114_11.json)）抽象2Hz predictor给详细10Hz分支subgoal，仅高层加planar action；diffusion-forcing预训再teacher-forcing微调，平层/latent/frame-rate对照暴露高频抽象可停滞、detail高层可漂移。正文训练condition在高层output与GT latent有口径不一，按§4明确GT训练/预测推理的分布差保留，不补成joint closed-loop recipe。

5,890h一epoch、500h轨迹条件、512×288；800nuPlan/各400Waymo/nuPlan-turns的chunk-FVD/FVD-slope只量视频分布漂移，probe相关不等改善因果、稳定图像不证明物理正确/闭环驾驶安全。Noise schedule机制未独立消融、模型分支/数据/compute配额不完全匹配，hardware/precision/SLO未披露。**Books：仅报告。** 保留分层时间/抽象预算取舍，不把steerable rollout认证实际控制后果。

### [Test-Time Noise Guided Adaptation for Realistic Autoregressive Video Generation](https://arxiv.org/html/2607.15849v1)

exact-v1 §3.2–3.3/4.1/4.4–4.7（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIFTH_20261114_0.json)）以冻结denoiser预测下一步noise的moments/频谱flatness作critic，test-time rank8 LoRA优化当前生成并锚回原预测；可延续性proxy不同于逐帧realism，moment/flatness匹配也不证明高维isotropic Gaussian或真实动力学。无regularization可比baseline更差，不称代理目标单调改善视频质量。

Wan2.1-T2V1.3B causal/self-unroll、832×480/16FPS/rolling21latent frames，超参在另MSR-VTT test调，评价clip与数据区别保留；单RTX Pro6000 96GB、B10 noise/批2；多次gradient/critic计算增加成本，不把rolling cache称无限一致生成。欠覆盖物理题材仍可好看但技术错误。**Books：仅报告。** 保留冻结生成prior上的受限test-time critic，不授终态规避保证、真实物理正确或通用净性能优势。

### [DSTAR: Accelerating Diffusion Transformers via Spatial and Temporal Redundancy Reduction](https://arxiv.org/html/2607.15846v1)

exact-v1 §3.1–3.2/5.1–5.4（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIFTH_20261114_1.json)）按token tile×channel对diff activations选INT2/4/6/8与PoT重排/切片乘法；profile稀疏blocks并跨步复用score，定期刷新控制积误。两个近似都有重建/metadata/cache代价，静态profile不证明所有prompt/步数同pattern或无损。

七DiT/COCO-FETV各1K的algorithm在A100，hardware speed为SimPy/Ramulator trace simulator；RTL FreePDK45nm/DC1GHz、CACTI/DRAM估算及工艺缩放不是流片或在A100实测DSTAR。A8W8 TOPS与FP16等效配置不等所有资源公平，质量容许FID/FVD<5%退、IS<1点，不是严格等价；PSNR14.53～18.24也不当恒定质量证明。**Books：仅报告。** 保留软硬件近似协同设计，不用模拟倍率授GPU生产性能/SLO结论。

### [In-context learning of closed form solution to simple linear regression task using transformer with linear self-attention](https://arxiv.org/html/2607.15819v1)

exact-v1 §2.3/2.5/3.5/4.1–4.4/5（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIFTH_20261114_2.json)）构造linear-attention/LN近似均值、协方差与除法，得到一元least-squares输出而非只会learned GD。构造需large N压prediction-point污染、large R极端weights近似division；prompt布局可改算法，但此扩展未证明。

N50、5000train/1000val、TF(4,2,2)、目标直接是LS估计、L1正则选紧凑权重，10run仅部分run出现>0.9 LN除法相关并进一步择一分析。高相关/回归fit不唯一识别训练算法、误差还有其他路径补偿，不能推出LLM普遍closed-form而非GD。Hardware/precision/部署性能未披露。**Books：仅报告。** 保留‘可表达/某次训练可读’与‘训练必选择’的区别，不把有限构造写成通用ICL机制定论。

### [Modularized Dynamic-Granularity Video LLM for Multi-Event Long Video Understanding](https://arxiv.org/html/2607.15778v1)

exact-v1 §III-A–C/IV-A–B及Training（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIFTH_20261114_3.json)）grounding结合visual tokens与question-frame similarity，再对positive分配细粒度、negative保粗context；首轮反转正负的counterfactual编码再ground一次，用额外观测缓和早漏，不是免费/完整因果检查。可切换projection/pooling和采样率，不保证tokens更多必语义更准。

LLaVA-Video7B、36/64/169tokens/frame、8A10040GB，178K初训与VideoITG40K/500K RL；V+S消融及multi-event分项支持该pipeline，训练/多轮重新encode预算与首轮双视图须一起计，未证明所有baseline等token/墙时。**Books：仅报告。** 保留有限视觉budget下正负context分配/恢复实现，不授普遍长视频事件不漏或生产净速。

### [Better Starts, Better Ends: Bootstrapped Iterative Self-Reasoning Distillation for Compressed Reasoning](https://arxiv.org/html/2607.15736v1)

exact-v1 §3.3/4.1–4.2/5（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIFTH_20261114_4.json)）base+concise指令每题采一trace、GT只作正确筛选，按原prompt做一epoch LoRA SFT以改prefix support，再on-policy distill；stage-order/SFT-only对照支持warm-start职责，不把变化全归KL objective。不同阶段也增加filter/generation/训练成本。

四Qwen/DeepSeek配置1.7B～8B、8A800，推理T.6/top-p.95/8192；TE=Accuracy/logLength且Length排除截断，按每benchmark最高TE checkpoint报告，不能当干净统一heldout选择。1.7B相对CRISP的MATH/AIME2024准确率反退（不是相对Base下降），反向stage更短却掉准，长度不等推理质量；8B收益不认证普适scale law。**Books：仅报告。** 保留支持分布与目标/长度的局部取舍，不把best-TE或正确trace过滤当通用无损推理压缩。

### [Per-Stroke Temporal Control for Text-to-Motion via Action Units and Action-Detection Guidance](https://arxiv.org/html/2607.15717v1)

exact-v1 §3.2–3.5/4.1/4.4/5（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIFTH_20261114_5.json)）AU token携带track/class/window/core，phase通道给within-stroke位置；gated adapter注入冻结motion denoiser，ADG只在采样时用冻结detector梯度补recall/off-window抑制，不更新base。Token attention未hard-window mask，不能称结构强制每stroke只在合法时窗。

AUC-T约4400units/1039clips训练guide、AUC-E约3200units/711clips训另一架构evaluator，减轻直接自评但detector仍非物理真值；300epochs/batch8/单A6000、CFG2.5与ADG增采样计算。组件/同conditioning的8.4M-v44M控制支持局部phase/injection作用；同track重叠strokes仍不可分，不能授真实动作/碰撞安全。**Books：仅报告。** 保留生成运动的时间条件接口，不将proxy定位分数写成机器人可执行保证。

### [AC-VLA: Robust Out-of-Distribution Action Execution via Compositional Learning](https://arxiv.org/html/2607.15714v1)

exact-v1 §3.2–3.3/4.1/4.3/6（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIFTH_20261114_6.json)）LLM subtask语义与gripper/displacement分段对齐，再混full/sub轨迹；仅sub会伤长任务、mixed折中，训练时place阶段mask wrist attention，open-gripper保wrist，推理不改。移camera崩溃与attention图只支持依赖/shortcut线索，不单独证明全部错误因果。

LIBERO及各20 OOD tasks、每task3seeds×50episodes、4A10080GB训/RTX5880推；mixed与mask消融有局部增益但不授所有VLA/backbone。分解/align误差可传播，大覆盖数据时价值可能减弱，四real tasks非任意机器人保证。**Books：仅报告。** 保留有条件删除局部视觉的训练regularization与原始轨迹保全取舍，不把“masked”当部署缺传感器可安全执行。

### [Do Agents Dream of False Memories? Black-box Visual Attacks on Long-term Memory in Multimodal AI Agents](https://arxiv.org/html/2607.15657v1)

exact-v1 §4/5overview/6–7及B.2/B.3.4（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIFTH_20261114_7.json)）只控制送入agent的image pixels、通过公开surrogate转移，不直接改text/私有memory index；分别污染已有text-anchor事件和让无先前事件的图像变成派生memory。之后仍需被写入/检索/采信才能影响回答，不能称所有历史可任意改写；oracle另用target-image+planted-caption，是更强上界而非同权限条件。

五memory后端、top3 retrieval、五persona的Mem-Gallery68sessions/1071turns/346 QA；adversarial caption由MLLM对扰动图产生，不是攻击者直接改文本。ASR视觉相似、retrieval率、LLM judge/事实QA必须分开，image-only转移不认证真正用户遭受危害或真实product exploit；扰动预算不自动证明人眼不可见，未验证防御普适有效。**Books：仅报告。** 保留视觉派生记忆的信任链失效路径，不给payload、平台攻击能力或医疗/身份安全保证。

### [IMBench: A Benchmark for Intuitive Robotic Manipulation](https://arxiv.org/html/2607.15641v1)

exact-v1 §3/4.1–4.4/5（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIFTH_20261114_8.json)）35 simulation tasks以约束理解→高层plan→closed-loop执行分验；理解/人审plan好不能代精确接触/时序动作。Stage3因成本仅GPT-5.5/16tasks，vision与privileged object-state接口也不同，不能把五VLM高层排名当相同执行比较。

End-to-end DP/π0.5/GR00T用200 demonstrations（含脚本补任务）、20seeds×5rollouts，分布外mass等小改动仍退；人评rubric/温度汇总非统一模型级基率。限定Franka/低中horizon/固定描述，未认证自然真实物理、dexterous或长程。**Books：仅报告。** 保留reasoning→actuation联合资格盲区，不由simulation零分或privileged辅助授普遍能力/安全结论。

### [Retraining Seeks Stable Signals](https://arxiv.org/html/2607.15623v1)

exact-v1 §2–5/6.1–6.2/7.1（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1FIFTH_20261114_9.json)）在共同support、精确population风险最小化和稳定外源signal下，将retrains写成affine operator；regularization收缩反馈、direction-only部署可normalization。‘任意强正反馈’限给定条件均值/归一化模型，不含任意非线性、变sign或未知漂移；参数解还需covariance正定等条件。

LM结论为已设定真实/上轮synthetic mixture下的解析递推：fresh fractions累计须发散（或某轮全fresh），累计pool要求Σfresh/pool发散，不能只说‘任意非零真实数据就永不collapse’。未验证有限样本深LM、现实oracle质量或训练compute。**Books：仅报告。** 保留稳定信号与反馈尺度的条件理论，不把方向收敛当真实预测校准或通用数据配比规则。

### [PCTD: Preference-Guided Counterfactual Task Decomposition for Agent Tool Retrieval](https://arxiv.org/html/2607.15696v1)

exact-v1 §3.2–3.3/4.1/4.4/4.6及B（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SIXTH_20261114_0.json)）同input/library/retriever/GT toolset对decompose与raw-query作paired marginal ranking差，再加reference-anchored PRM偏好，抑制keyword stacking/重复展开。差分保持部分条件，不自动删除所有confounding或识别SCM真实do-effect；PRM五维评价也是proxy，不是语义原子性真值。

ToolRet44K tools与MTD237tools、Qwen3-4B policy/retriever及1.5B reward、8responses/1024prompt/128response；同域暴露tools与OOD域分开。移任一reward退，极端权重仍hacking；E.1经验最优w=.2与implementation默认.5口径并存，不补成唯一recipe，不称reward完全解决泛化；额外baseline retrieval、PRM、生成/训练均付费。**Books：仅报告。** 保留训练reward的具体归因/约束接口，不把counterfactual命名或NDCG提升认证工具任务执行/因果保证。

### [Toward a mechanistic understanding of inference in visual cortex and diffusion models](https://arxiv.org/html/2607.15693v1)

exact-v1 §3–3.4/4.5（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SIXTH_20261114_1.json)）可保的是pairwise latent energy、ISTA recurrent MAP、DSM的近似score；MAP需posterior集中，IFT需局部active-set/可逆固定点，实际用phantom近似梯度。神经皮层假说不在本次采用范围，parameter-matched U-Net的PSNR/可视样例也不等算力或所有生成分布等价。

具体数学采用域加深：Eq7的Jz=η[I−Σ(I−ηW)]⁻¹Σ与其下一行Σk(ηΣW)^kΣ不等，Σ=W=1、η=.5时前式1、后式2；合法Neumann须展开Σ(I−ηW)、保η前因子且需收敛条件。因此不采用Eq8的exact higher-order-spread解释或普适mechanistic保证，保原式/反证而不虚构已修复。**Books：仅报告。** 受限模型构造/生成实证可与错误级数分开记录，不由toy模型宣布黑盒diffusion/LLM通用电路。

### [Efficient Frame Selection for Long Videos at Test Time with Attention-Based MLLM Selectors](https://arxiv.org/html/2607.15689v1)

exact-v1 §3.2–3.4/4.1与Table3（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SIXTH_20261114_2.json)）selector用选层text→vision attention、query重要token max聚合，单forward不AR；再以32K visual budget联合candidate frames/每帧压缩。选层来自Charades/NExT-GQA，DP由另1000 OOD clips校准，冻结到VideoMME/LVB/MLVU；training-free是无权重更新，不等无标签/调参成本。

同Qwen2.5-VL7B answerer/32frame控制分开selector变化；单A100的128→32例中select0.47s，但decode+answer合6.81s，非对uniform1.44s免费；ViaRL12.49s只是同表特定条件。Attention不是证据真值，multiple-choice取option tokens与openQA额外LLM提实体的成本/协议不同。**Books：仅报告。** 保留选择器自身预算与读证据接口，不把单层attention/离线DP认证任意长视频召回或生产净速。

### [PE-Field 4D: Video Generation Models as Canvas](https://arxiv.org/html/2607.15667v1)

exact-v1 §3.2–3.4/4.1–4.4/Limitations（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SIXTH_20261114_3.json)）target tokens保native(t,h,w)，只将reference K的PE改投影target-view坐标；depth用context temporal-axis小offset消歧，非新增真实时间/深度量测。重复source frame后VAE编码、fractional time对齐缓和compressed-frame身份混合，额外context tokens也增加cross-attention compute/memory。

Wan2.1 14B/rank32 LoRA、MultiCam训练、90DAVIS+ReCamMaster相机轨迹评价；输入depth/camera与TransErr/RotErr估计均依赖ViPE，不等独立物理GT，遮挡/geometry错仍可misalign。Depth/temporal消融是局部支持，hardware/precision/SLO未披露。**Books：仅报告。** 保留两个consumer的坐标语义与成本取舍，不把projected PE当几何正确性或任意camera轨迹无损生成保证。

### [ToolVerse: Unlocking Massive Environments and Long-Horizon Tasks for Agentic Reinforcement Learning](https://arxiv.org/html/2607.15660v1)

exact-v1 §3.1/3.2.2/3.3/5.1/5.3/Limitations（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SIXTH_20261114_4.json)）从schema生成dict状态/可执行functions并筛syntax/unit tests，再按dependency DAG动态unlock任务；拓扑合法不证明隐藏preconditions/实际外界effects。TARA将turn JSON-coverage local advantage与当前validity门控的未来收益各自group normalize，再融合；不宣该dense signal普遍无偏或保证长程正确。

Qwen2.5-14B/Qwen3-4B/8B、32A100/global128、DeepSeek user simulator，422env scaling与local/future/gate消融支持有限训练选择；API/用户simulation协议不同于生产调用。Coverage允许匹配golden tools但不认证所有额外side-effect/最小权限，unit tests不能证明生成环境与真实服务等价。**Books：仅报告。** 保留可达任务构造/turn-credit实现，不把MCP名、DAG或golden trace升级为执行安全保证。

### [Process Reward Informed Tree Rollout for Effective Multi-Turn RL](https://arxiv.org/html/2607.15610v1)

exact-v1 §4.1–4.3/5.1–5.2/6.2及A训练（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SIXTH_20261114_5.json)）每K步按heuristic/PRM/judge对partial state扩枝/存活/剪枝，子枝共享prefix；完整、失败和early-stop都进GRPO group保负例。仍用GRPO objective不等原independent rollout人口，作者承认localized sampling bias，未给普遍无偏保证；scorer错可剪对路，PRM也可能偏长回答。

FrozenLake0.5B/3B与SWE Qwen3-4B、A100/H200各一node，4初枝×2子枝、K5/13、最长10/50turn；TreeRandom/KeepAll等局部对照支持过程反馈与负例保留，较短trajectory不自动等全训练净速。PRM/judge/环境fork和重复prefix训练都计费，same初枝数不等固定完整compute。**Books：仅报告。** 保留采样质量/偏差/预算取舍，不将tree构造认证更正确policy更新。

### [ASK-NN: An Asymmetric Nearest-Neighbor Test that detects Distribution Drifts in Natural Language](https://arxiv.org/html/2607.15607v1)

exact-v1 §3.1–3.4/4.1–4.5/5（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SIXTH_20261114_6.json)）pooled kNN只计reference→reference边，保样本方向以降部分计算；exact conditional null moments依赖i.i.d./可交换label，渐近一致性要求两组比例趋τ∈(0,1)，不覆盖任意高度不平衡/相关token样本。O(n1(k+nd))优势也取决于reference较小，不当所有prompt-response免费sensor。

Gaussian runtime在A100、128/1024维/20timings；RAID e5 embedding需label-shuffling修正校准，RAGTruth/CoQA等用Mistral/Llama7B hidden-states仍有依赖/anisotropy。拒distribution-null不是hallucination真值、因果归因或可靠事实gate，permutation也不自动修复依赖结构。**Books：仅报告。** 保留有界统计/表示诊断，不把AUROC或渐近式直接变生产风险阈值。

### [Rethinking Transfer in Continual Learning: A Replay-Based Realisation](https://arxiv.org/html/2607.15587v1)

exact-v1 §4/5.2–5.3/6.1–6.2/7.2（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SIXTH_20261114_7.json)）固定初始化上的label-aware gradient signature路由source replay，teacher随data/current batch绑定era snapshot，KL保稳定；不是新loss，具体增量是低预算时选择何种持久source信号。10N target-full只是headroom reference，不是严格质量ceiling或无headroom就数学不可能transfer。

Qwen2.5-0.5B/7B、两8task streams、N50/5seeds；同质task-family signature分辨率变弱，部分塑性收益可能伴忘却，不能只看newtask分数。Probe十次forward/backward是无训练而非无labels/compute，过去raw examples和teacher snapshots都需存储/查询，隐私限制另验。**Books：仅报告。** 保留有限continual-adapter下replay/稳定性分责，不写成所有迁移必须采用该signature或配置的通用定理。

### [Efficient and Effective In-place Graph-based Vector Index Updates](https://arxiv.org/html/2607.15576v1)

exact-v1 §3/4.2–4.3/5.1–5.2（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SIXTH_20261114_8.json)）按vector合并insert/delete的expand/prune，再用C++20 coroutine tasklets在page I/O/conflict时让出；buffer ref/dirty/free与页级临界段，不等整次query/全graph事务快照。Delete-only靠采样补connect-list、删除向量在LRU暂留，‘留够久几乎所有incoming会访问’是经验假设，不是有限保留期安全回收证明。

Xeon6542Y/7TB SSD、DEEP100M的30M替换与SIFT800M的40M替换，后者只比OdinANN两batch设置；fixed4GB为更新buffer非完整系统总内存。Concurrent search throughput/recall有局部收益，不认证任意recall无损、tail-SLO、崩溃持久性或权限删除语义。**Books：仅报告。** 保留索引修改粒度/调度实现及回收边界，不把该ANN近似更新方案升级数据库事务/删除安全保证。

### [LLMs Encode Relevance as a Layer-Wise Cross-Lingual Signal](https://arxiv.org/html/2607.15555v1)

exact-v1 §3.1–3.5/4.2–4.3/5（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SIXTH_20261114_9.json)）取last-input-token各层residual训练linear probes，分开内部可读relevance与generated label。TREC DL20仅54queries/grouped5fold；MIRACL七语言各250queries/balanced pairs、query-language分组，validation选α/layer与test-oracle层严格分开，oracle只上界诊断不作部署选择。

六4～9B open models/固定no-thinking设置，cross-language probe弱于same-language，不证明完全language-agnostic。Human labels定义该任务的gold，probe可读/κ或ranking保持不等模型真正依此决策或已校准judge；activations提取/存储与probe训练费不免费，未给生产SLO。**Books：仅报告。** 保留表示→表达/评价资格的局部证据，不将某层probe当通用relevance真值sensor。

### [Recursive Harness Self-Improvement](https://arxiv.org/html/2607.15524v1)

exact-v1 §3.2–3.3/4.1–4.2/5.1–5.5/6.2.1（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SIXTH_20261114_10.json)）在固定base agent外改prompt表述的roles/contracts/hops，用pairwise feedback历史修订任务特定harness，不训练新模型。30个synthetic任务仅作harness载体，不采用finance/pharma学科结论；反复在这些任务优化，hidden evaluator prompt不等反馈无泄漏或跨任务泛化。

多个模型/judge与3seeds比较的是截断后task-deliverables内容，不认证所有仓库代码、日志或研究结果真实执行。两base模型output tokens近稳与cache成本关联不是单一controller因果隔离，第三模型不清；agent内部usage/可见优化成本不等完整evaluator/optimizer端到端或生产账。t-SNE/UMAP轨迹是外部proxy而非机制证明。**Books：仅报告。** 保留prompt级闭环与成本测量边界，不将LLM偏好认证自动科研成果或通用self-improvement保证。

### [Cache-Aware Prompt Compression: A Two-Tier Cost Model for LLM API Caching](https://arxiv.org/html/2607.15516v1)

exact-v1 §3–7（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SEVENTH_20261114_0.json)）将缓存命中率ρ、读写价格和压缩率共同计费；CAPC只压一次query-agnostic文档，将cache_control放在文档而非query上，演进文档按句子变动率选连续稳定prefix。Sonnet4.6/5分钟TTL的三trial、2k/4k/6k/8k前缀观测支持经验阈值，不证明厂商内部真的采用two-tier architecture；3500不是公开协议保证，迁provider/TTL必须重测。git-history三文件各25版本仅离线模拟、无API calls，不当线上缓存节省实测。

四文档×四压缩率×十query的最低费用不等质量持平：均值CAPC质量低于vanilla/cache-only，三文档Pareto sweep还有高压缩质量cliff；质量judge与τ-bench前50任务的数据库终态reward分别保留，不合并成普适无损。企业assistant结果混prompt组成/隐式tools缓存，不能单归因显式marker。**Books：仅报告。** 保留该provider/workload下压缩、命中、质量联合边界，不写通用阈值/现行价格或SLO规则。

### [VarRate: Training-Free Variable-Rate KV Cache Compression for Long-Context LLMs](https://arxiv.org/html/2607.15498v1)

exact-v1 §3–4及直接受影响A.9/A.14/A.16（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SEVENTH_20261114_1.json)）将pre-RoPE keys与values联合，以exact anchors局部残差/SVD共享basis编码；recent-window salience分配有floor的token rank，不把低分token直接删除。固定basis扩rank只保证该projection重建误差不增，不保证attention/任务正确；query-free旧salience仍可能错。Llama3.1-8B/Qwen2.5-7B、LongBench16任务各200例、κ=.2，basis离线六contexts校准；basis常驻134MB不计per-sequence预算，须与系数/anchor索引费用分开。

A.9明确原聚合脚本跨模型同key覆盖18/24 reused cells，现已model-scoped重建并拒duplicate；不能采用错误旧表所暗示的“top compressor”或“量化retrieval collapse”。A.16约600配对例/格仍不支持准确率胜KVzip。主文把Table3 prefill+44%称measured，A.14却称accounted estimate，保留冲突；另single-A100 n18真实端到端retrieval+41.8%、GovReport+2.6%在±4.36s噪声内，不能互换口径。重建完整cache使decode近不变，压缩存储不是原生decode加速。**Books：仅报告。** 实际聚合纠错和受限rate/quality/cost证据保留，不新增无损、原生kernel或普遍优势结论。

### [Diffusion models recover accurate mixture weights despite score function insensitivity](https://arxiv.org/html/2607.15485v1)

exact-v1 §3–6（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SEVENTH_20261114_2.json)）区分终端score对mixture weight不敏感与中间noised score可识别；Theorem3.5比较Gaussian-white-noise score-oracle下restricted estimators，需stable score-matching、packing/covering条件，不是加噪样本凭空增加信息，也不保证普通训练达到oracle。定量DSM/sensitivity联系仅bimodal isotropic GMM/指定schedule，不能扩任意多峰生成。

真实analytic score/T100粗离散与人为降低sensitivity的schedule显示权重偏差可增而mode几何仍好；MNIST1/8 latent、γ=.4、ResNet score是受限非Gaussian经验。DSSI需要真参数与目标score，未知分布只能用surrogate，不能直接作线上免费调度sensor。**Books：仅报告。** 保留noise-level信息与mode-weight fidelity的区别，不授通用schedule/多样性保证或科学应用结论。

### [ADS-C: Antidistillation Sampling for Classification](https://arxiv.org/html/2607.15467v1)

exact-v1 §3/5/7–10（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SEVENTH_20261114_3.json)）针对soft-probability classification API与无label同分布query/固定soft-KL攻击者，诊断global poison与每例margin无关导致先伤teacher。逐input把强度截到所有rival的margin预算；unique argmax条件下Proposition1的log-score差界保top1，但不保护完整概率分布/calibration utility，不可把“zero cost”当所有消费者无损。

CIFAR10/100、TinyImageNet、ResNet teacher/student、每配置三seed，攻击用全无标签train split一次query并训50epochs，proxy匹配student。经验是这些固定distiller下的trade-off改善；hard-label蒸馏仍可得原argmax，估计/消除poison等自适应攻击无形式保障，大生产teacher/ViT未验证。还有teacher+proxy前向和clone准备成本，不是免费安全gate。**Books：仅报告。** 保留逐例utility预算及威胁模型限定的防御反证，不写通用反蒸馏/模型防盗保证。

### [Prediction-Only Distillation in Linear and Logistic Regression](https://arxiv.org/html/2607.15450v1)

exact-v1 §3–6（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SEVENTH_20261114_4.json)）在原teacher训练X不可得时，以fresh-X预测训ridge student，再在推理混合teacher/student预测；oracle风险分解的收益依赖残差相关，ξ可为负，不是普通loss-mixing。比例渐近、covariance等假设及严格改善的非退化条件不能扩所有模型；固定λ下更多无标签样本也未必单调更好。

§5给相同teacher/无标签观测却不同响应律的不可识别反例：仅query无标签无法恢复最优ξ，必须独立有label calibration。ResNet34 frozen-feature多分类probe实证也用校准集搜索，非完全无监督；还要teacher queries、student训练及双预测推理，未给LLM部署净收益。**Books：仅报告。** 保留fresh-X与混合可识别性边界，不将oracle非劣风险式转成无标签自动改进保证。

### [Loop the Loopies!](https://arxiv.org/html/2607.16051v1)

exact-v1 §2.1/2.4–2.8/3–4（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SEVENTH_20261114_5.json)）Qwen3式MoE的layer-loop先重复当前layer再入下层，不同整stack model-loop；减少stored layers后用HBM余量加microbatch、相应减gradient accumulation，最终靠实测optimizer-step时间选容量。其“compute-matched”是相同hardware/data/tokens-per-step/checkpointing等下近似wall-clock匹配，不是等理论FLOPs；文中leading proxy甚至约1.424倍，EP/MBS最优来自grid search且依GPU改变。

800B-token主对照后期反超与四级过训练scaling ladder支持受测预算，非固定总参数比较或普遍更优；6B schedule消融也不能把整套recipe收益都归layer order。两loop相对更深loop须重分配容量/token预算，不凭同stored-size曲线断言。§3总述Stage1为3T，§3.4却写570B×4=2.28T，两口径不一致，不补成完整recipe；另1.26T anneal及后续2T监督阶段/数学RL不能与基础架构对照混当单因果。**Books：仅报告。** 保留memory→microbatch→容量的硬件相关方案，不将有限ladder外推任意scale或推理净加速。

### [Data and Learning Where it Matters for Contact-Rich Manipulation](https://arxiv.org/html/2607.15982v1)

exact-v1 §3–4/7（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SEVENTH_20261114_9.json)）只在pose不确定的contact片训练local offline SAC/REDQ policy，外层仍6D pose/waypoint planning；固定场景单demo回放到临界片、随机+goal动作采集、球形safety filter，部署以force触发policy、Q阈值/滞回退出。不把Q置信当安全认证，场景reset仍偶需人介入；该方案不适用难顺序分段的任务。

四类contact任务与π0.5/IL/onlineRL比较按采集wall-clock近配，但demo数、探索和训练预算不同：local训约1h对IL约5h、π0.5八H100约18h，不能只归offline算法。MuJoCo三seed/1000rollout消融支持探索覆盖和pose不确定范围，非实物全部分布；近插入口distractor、反光/遮挡pose与硬件误差仍失败。**Books：仅报告。** 受限任务显示传统planning与局部学习的切分选择，不替换端到端VLA或授通用安全包络。

### [IoU-PD : IoU-Aware Privileged Distillation for Visual Grounding with Multimodal Large Language Models](https://arxiv.org/html/2607.15732v1)

exact-v1 §3–4/Limitations及A.1训练口径（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SEVENTH_20261114_10.json)）frozen teacher训练时看GT-box绿色overlay/hint，student仍看原图；在student decoded固定序列上按IoU、坐标误差/位数、teacher agreement/entropy加权KL，并合GT SFT。GT不直接作为坐标hint不等无监督，仍需完整box标注；inference确实移除teacher/overlay，不把训练特权回填部署。

Qwen3-VL4B/300k/3epochs、bf16 full tuning与同parser/normalization评价，SFT提供最大单项收益；原图teacher/box teacher/tokenweight逐步消融是局部支持，不把全部+4.25 Acc@.7归几何weight。sample级r(u)在行内归一中抵消（忽略数值ϵ），不当已证独立IoU权重收益。2B/数据/epoch sweep不是等训练计算，坐标parser与框尺度限制仍在；teacher前向/标注/离散decode开销不免费。**Books：仅报告。** 保留训练特权到无GT接口及几何代理的有限改进，不授通用grounding因果或生产净收益。

### [Vision-Language-Motion Maps: An Open-Vocabulary, Uncertainty-Aware, Queryable Motion Attribute for 3D Scene Maps](https://arxiv.org/html/2607.16173v1)

exact-v1 II/III/IV（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SIXTH_20261114_13.json)）将region-CLIP语义、ego-refined scene-flow/深度covariance的Mahalanobis observed motion、缓存category-level movability prior分字段，再作小型fusion/filter。χ² gate需静态残差Gaussian/噪声模型等假设；对象confidence原始ECE=.30、跨TUM→Bonn校准后约.10，不当天然概率正确。rule parser30 held-out paraphrases只24条正确，否定会失败，未测试LLM parser。

RTX4060/8GB靠逐keyframe落盘cache和类别prior复用，非零建图成本。THOR三scene/67objects exact-GT字段消融对角线部分是query路由定义，信息在语义不能替motion、prior不能替observation的交叉项；真实六RGB-D序列GT来自person segmenter，混淆静止人/非人运动，真实非人能力只在simulation验证。**Books：仅报告。** 保留观测/先验/可校准不确定性的局部schema证据，不当action-conditioned dynamics、任意自然语言地图或安全motion sensor。

### [Exo2EgoPose: Leveraging Exocentric Demonstrations for Vision-Language guided Egocentric 3D Hand Pose Forecasting](https://arxiv.org/html/2607.15890v1)

exact-v1 §3/4.1/4.3/4.4（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SIXTH_20261114_14.json)）用训练paired Exo视频监督video/chunk双层重建，推理从Ego视频、语言和已有hand pose预测未来42×3 joints/validity；global→local cross-attention/AdaLN调制派生Exo表征。无推理Exo不等无训练特权或仅RGB输入；AssemblyHands/EgoExo4D/EgoMe-pose数据对齐与姿态标注仍是成本。

12层Transformer/CLIP+MAE+DINOv2/10步观察与预测、batch48/20epochs，val消融支持这些局部模块，额外FLOPs/参数不等整请求时延。CALVIN ABC→D明确是pretrained human-pose teacher向robot student finetune时蒸馏，非无训练zero-shot动作迁移；forecast误差/成功长度不证明身体动力学、真实robot安全或无混杂因果。**Books：仅报告。** 保留跨视角训练监督的有限表示接口，不授普适human→robot controller。

### [Efficient Difficulty-Aware Dynamic Routing for Diffusion-Based Real-World Image Super-Resolution](https://arxiv.org/html/2607.15711v1)

exact-v1 §3.2–3.4/4.1/4.3（[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260721/SUP_RAW_V1SIXTH_20261114_15.json)）披露同SD2.1 backbone的VAE-D4/D8两expert、80/20 hard/easy混训及LoRA配置；hardness由退化图与GT高频能量之比定义。4A100/512²合成配对、30k以上iterations/batch16、RealSR/DRealSR与LoRA消融只支持这些有配对真值条件的质量/成本取舍，不能把codec细节损失视为可逆。

中心执行缺口：§3.4声称仅低质图即可fully automatic，但Algorithm2第2行实际调用E_diff(Ideg,Igt)，§3.2也需Igt。文中未给GT-free estimator或替代推理协议，故不能确认盲恢复部署的difficulty routing或其净加速保证；阈值/人为比例不能补出缺失sensor。**Books：暂缓。** 该中心主张争议单独H隔离，不用于正面机制/性能证据或书稿；保留已披露训练事实而不删准入/降分。定点重开仅需不消费GT的明确估计器/推理算法及同预算路由评价，或作者纠正文义为有GT的oracle比较；不扩代码/版本史假想请求。

## 5. 缺口与下一步

本次可执行普通待办为0，79项证据/Books处置与DAY均经root实际验收；下列仅为本窗终态隔离，不是未做的普通审阅。没有因数量/费时/已有覆盖缩池。15330 Jul16、15495 Jul6、15299同title/authors的IEEE2025原稿与15697 IEEE2024仅是窗前恢复线索，不移动或假称旧日已审。

中心争议终态保留项：[DDR-SR](https://arxiv.org/html/2607.15711v1) §3.2及Algorithm2仍要求推理GT，与fully-automatic叙述冲突。当前不得采用GT-free路由、部署净加速或将oracle quality/cost当盲恢复机制；Books暂缓。可接受替代仅为明确GT-free估计器与同预算推理评价，或作者明确更正为paired-GT oracle比较；到达后只重开本项执行保证，不重扫来源/完整版本史。

来源精确保留片：Hunyuan既有受限CUA会话Stop不重试/绕行；Meta Research/publications实际unavailable、Google Pubs只有年级目录无法恢复本日日级片、MiniMax旧Agent片已被新Code目录替换。它们不支持正面证据、Books、零事件或无遗漏断言；分别在原官方历史切片/具名原始事件可取得后定点重开。其他独立有效来源不因这些缺口扩大限制；该Source隔离已经root R46/R57实际核验。

必要日期终态保留项（root R46已核有界依据）：[15286 Hidden in Thought](https://arxiv.org/abs/2607.15286v1)与[15295 AV-JEPA](https://arxiv.org/abs/2607.15295v1)分别Jun18/Jul01 v1提交至arxiv.content findable registered Jul20，整个可能公告范围跨BJT自然日。已实际核官方月列表、abs/HTML具名日期入口与advanced表单；表单说明announcement仅支持年/月，修正paper_id后的all_dates正控可见但日range无结果，不当已证窗外。两文未给具名dated release/本论文project入口，现无尚可执行的具名恢复点。暂不候选/评分/Books，不当零事件；官方精确日公告、能缩到同一BJT日的原始公开约束或作者dated正文到达时仅重开该项，不扩90天catchup/所有渠道假想史。

下述旧闭合账目仅对应原窗口审阅，不代表本次完成，也不允许以‘已被同日更强材料覆盖’排除真正新增贡献：

准入闭合账目：raw identities=919；旧候选=147；V3 候选=12；本轮从旧候选降级=135。准入前关闭的共同原因是：局部指标或单任务方法没有持久系统增量、垂直应用/AI for Science 越界、benchmark 未改变 evaluation/deployment contract，或机制已被同日更强材料覆盖。

## 6. 复核

复核者：/root（本次Report/Books非作者，2026-11-14）。

结论：通过

当前独立依据为[本日R1–R57，R57 DAY](../_sources/daily-20260721/REVIEW_20261114.md)。

实际检查十四每日源的主题入口/停止与具名外片隔离；完整102题摘的准入/排除与日期分流、五DUP及全部79新增必要证据/实际采用，未审其余宽NAV或全附件。纠正AdaLook/Muon精确v1、无证年代推断、VarRate聚合与计时、DSWorld倍率、sparse-diffusion级数及Loopie训练口径；两Books整合经独立实际POST，DDR中心GT依赖与两日期/四来源片安全隔离。逐项复核复用有效层，不把Only或H当已证长期贡献。

机器校验：`python3 scripts/validate_research.py --report papers/2026/07/21/README.md`通过；限定`git diff --check`通过，本地引用无缺。91行=旧12原完整行+新79；两baseline均25791B、SHA `6f753a10e726e689ab7030d5dc0a2c87a547072b8fb19e1497aaefe5d6f1e9d2`，原旧§4含标题17563B连续一次。校验不替代语义验收，不声称全仓/index清洁。实际完成保存：2026-11-14T16:01:05+08:00；普通待办0、共享写位无held，未stage/commit/push。

原小时窗旧审记录（非本次补查验收）：/root/aug11_20，2026-09-10。

写后复核确认 `SF-2026-ARXIV-2607-17644` 已进入 `TRAIN-TENSOR-PARALLEL` 的 activation-lifetime 正文，且和前文数值/通信验收、后文知识树交接连续；其证据只支持特定 Megatron-Core/MLA regression 与修复，未被外推成所有 TP 的统一规则。
