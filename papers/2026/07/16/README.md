# Daily Research — 2026-07-16

**规范：** V3
**窗口：** 2026-07-15T09:00:00+08:00 ～ 2026-07-16T09:00:00+08:00
**窗口说明：** 用户授权保留既有小时窗、18 个原候选完整行及原 §4；本轮只补遗漏，不搬移原归属。
**冻结候选日期：** [原候选日期快照](../_sources/daily-20260716/baseline-before-supplement-20261113.md)
**补充窗口：** 2026-07-15 ～ 2026-07-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-09-10T18:00:00+08:00

**补查检查时间：** 2026-11-14T01:38:15+08:00

**完成保存时间：** 2026-11-14T01:38:15+08:00

## 1. 结论

2026-11-13启动遗漏增量补查；以下旧结论只说明原小时窗的既有成果，不代替本轮来源覆盖、证据或日级验收。原18项完整行与整个旧§4连续保留，逐字基线见[启动快照](../_sources/daily-20260716/baseline-before-supplement-20261113.md)。本轮仅补7月15日北京时间自然日，新增96家族全部获独立证据与Books安全处置：56项真实整合/20个唯一owner且actualPOST通过、13项具体已有覆盖、26项仅报告、1项中心争议隔离；当前合计114候选=旧18+新增96。R98有界来源已收口，151相关题摘与宽NAV分责不变，17跨日日证/具名历史平台片精确隔离，不授正面Coverage/Books或全渠道无遗漏。普通Source/证据/Books工作和窄位均0；同一非作者root R137日级DAY已通过，本存完成态仍交其actualFINAL实际核验。

本窗旧报告从 446 个 arXiv 去重身份保留 62 项；按当前长期贡献门槛重新逐项题摘复筛并经独立 false-negative 复核后，18 项进入候选分母，44 项转为有具体理由的分母前关闭。被关闭材料包括量子纠错里的“speculative decoder”同名碰撞、AI for Science/电网/临床应用、局部 VLA/Agent benchmark、模型版本事实与单点硬件优化；入选 exact v1 未见 withdrawn。

本日最重要的共同结论是：系统优化与可信执行都取决于“谁拥有可提交状态”。数据 provenance、复合模型 serving、edge/cloud KV、pruning recovery、KV eviction、去中心化训练、RL compute/credit、Agent compaction/memory/orchestration、异构执行 attestation、canonical action 与 continual evaluation 分别把状态的来源、迁移、恢复和验证显式化。4 项沿用既有正文，14 项新增机制已经写入对应 owner，并完成非作者逐项语义复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方RSS](../_sources/daily-20260716/SUP_RAW_OPENAI_RSS_20261113.json)1385条只作日期导航，目标自然日2项核心说明已读：GPT-Red入选、联邦/州政策无技术增量；主目录直接403但RSS和原文可取 | 已检查 | 不由主目录失败授零；实际结论仅上述入口 |
| SRC-ANTHROPIC | 主目录及[真实分页2](../_sources/daily-20260716/SUP_RAW_ANTHROPIC_TRUE_P2_20261113.json)，24项从Sep09至May27，Jul24/Jul14包住目标日，无Jul15；较老页不再遍历 | 已检查 | 无 |
| SRC-GOOGLE-AI | DeepMind实际/blog/page/2与8个Jul详情（Jul30至Jul14，目标日无项），并以page3的Jun首项停止；Research的Generative-AI/NLP/Software/Distributed主题页越过目标日。Jul15[score-smoothing Blog](../_sources/daily-20260716/SUP_RAW_GOOGLE_SMOOTHING_20261113.json)只介绍[2025论文及Apr19 v3](../_sources/daily-20260716/SUP_RAW_GOOGLE_SMOOTHING_ABS_20261113.json)，非当日新研究/重要修订，不评分 | 受阻 | [Pubs目录](../_sources/daily-20260716/SUP_RAW_GOOGLE_PUBS_20261113.json)不能恢复Jul15日级论文事件，不能由Blog或年份列表替该历史片授覆盖 |
| SRC-META-AI | [Research](../_sources/daily-20260716/SUP_RAW_META_20261113.json)只有页题；[Blog](../_sources/daily-20260716/SUP_RAW_META_BLOG_20261113.json)可见Jul27/21/9/7，目标日未列；[Publications](../_sources/daily-20260716/SUP_RAW_META_PUBLICATIONS_20261113.json)返回content unavailable | 受阻 | 公开论文目录Jul15历史片不可核；可见Blog不能代全部研究渠道 |
| SRC-QWEN | 旧站明确指向新站，实际[公开retrieval API](../_sources/daily-20260716/SUP_RAW_QWEN_API_20261113.json)40条metadata/正文日期信号；无Jul15。Image3.0 metadata Jul21、正文Jul16均在窗外，不把元字段强合为同日 | 已检查 | 只覆盖API当前暴露40条，不称所有渠道无遗漏 |
| SRC-DEEPSEEK | 首页→[研究与动态](../_sources/daily-20260716/SUP_RAW_DEEPSEEK_NEWS_20261113.json)，当前研究索引最新Jun24，动态Sep10/Apr24夹住目标日；完整当前索引可见段无Jul15 | 已检查 | 无 |
| SRC-MOONSHOT | Platform Blog止2025，不用它证明2026；实际[www.kimi.com/blog研究目录](../_sources/daily-20260716/SUP_RAW_KIMI_BLOG_20261113.json)K3/PerceptionBench Jul16与K2.6 Apr20夹住目标日，至Mooncake2024末项；无Jul15 | 已检查 | 当前目录之外不授无遗漏 |
| SRC-TENCENT-HUNYUAN | 沿用具名CUA平台Stop的权限限制；本日未重试受限会话、未换浏览器或API绕行 | 受阻 | 未核官方“全部”列表Jul15历史片；不是断言Hunyuan材料/URL被禁，不计零命中或正面覆盖 |
| SRC-ZAI | [Research“全部”可见列表](../_sources/daily-20260716/SUP_RAW_ZAI_20261113.json)15卡、Aug26/Aug14→Jun16→2025，已越过目标日，无Jul15；更老“查看更多”不扩扫 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [论文目录](../_sources/daily-20260716/SUP_RAW_SEED_20261113.json)page1/13、1–20/247中Jul23/Jul06夹住目标日；[Research Blog](../_sources/daily-20260716/SUP_RAW_SEED_RESEARCH_20261113.json)Jul20/Jul07夹住，无Jul15；未遍历其余全年目录 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | 旧Blog入口转当前页，再查[Research完整可见列表](../_sources/daily-20260716/SUP_RAW_ERNIE_RESEARCH_20261113.json)，Nov05→May09跨过Jul15，无目标日项 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [当前主页](../_sources/daily-20260716/SUP_RAW_MIMO_20261113.json)8 Paper/15 Blog identity有界检查；8个空壳按[公开bundle→iframe](../_sources/daily-20260716/SUP_RAW_MIMO_RESTORE_NAV_20261113.json)恢复，实际正文均Apr2026或更早；[V2.6 series漏route已定点恢复](../_sources/daily-20260716/SUP_RAW_MIMO_V26_ROUTE_RECONCILIATION_20261113.json)为Sep22，旧slugs额外FlashSafety不替此身份；其余Code Jun10/Tiler Jun08/Inference May30、Tool repetition Sep27、Flash HSS/Safety Dec22 2025；material研究明确AI for Science不进入本项目，无Jul15新事件 | 已检查 | 仅当前实际暴露目录，不授所有历史/渠道无遗漏；原13095既有行/证据不搬移 |
| SRC-MINIMAX | [英文](../_sources/daily-20260716/SUP_RAW_MINIMAX_20261113.json)15项及[中文](../_sources/daily-20260716/SUP_RAW_MINIMAX_CN_20261113.json)16项，Jul31/Jun09包住目标日，无Jul15；旧Agent入口及[Markdown](../_sources/daily-20260716/SUP_RAW_MINIMAX_AGENT_MD_20261113.json)均转当前Code Research，现有条目Sep19–Nov05 | 受阻 | 旧Agent技术Blog的Jul15历史片未恢复，当前新目录不能证明那时无文 |
| SRC-ARXIV | Jul15登记日[三页身份导航](../_sources/daily-20260716/SUP_RAW_DATACITE_NAV_P1_20261113.json)1147、12合同分类425题名只作主线主题线索；按模型/训练/优化、生成/多模态/VLA、推理/系统与Agent有界选择，累计151完整题摘分流止相关末段11891，见[具体记录](../_sources/daily-20260716/SUP_SCREEN_20261113.md)。95确定新arXiv候选、28前N、8旧同事件去重；17跨日及3具名早稿/核心事件另在§5逐名隔离或分责，不由登记日代公告 | 受阻 | R98有界发现/筛选收口；不把其余宽NAV称逐项关闭；17历史单项公告日及既有历史/平台片隔离不支持正面覆盖或无遗漏，原小时窗446条不代自然日 |

原小时窗的历史筛选：明确关闭 2607.13062（量子纠错术语碰撞）、2607.13220/13221/13651（AI for Science/领域系统）、多项局部 VLA 与 Agent benchmark、CIMERA/ExTernD 单点硬件或量化变体；这些是原批次判断，不代替本轮题摘准入。MiMo 的材料不是单纯版本事实：其正文披露了 Hybrid SWA、MoE 与多模态复合架构的 KV、缓存、调度和 preprocessing 全链路设计，原批次已恢复为候选。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OriginBlame](https://arxiv.org/html/2607.13037v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 为训练数据建立 record/token 级 provenance 与派生链；3 + 3 + 3 = 9 | 深入完成 | 整合：TRAIN-DATA，[Ch27](../../../../books/part-04-training-system/27-data.md) |
| [The Economics of AI Decoding Chips](https://arxiv.org/html/2607.13068v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 用 compute、capacity 与 bandwidth 三个比率解释 decode accelerator 取舍；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Compaction as Epistemic Failure](https://arxiv.org/html/2607.13071v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 揭示被 kill 的进程输出经 compaction 后被错误持久化为成功事实；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-CONTEXT，[Ch75](../../../../books/part-07-agent/75-context.md) |
| [Efficient and Privacy Aware Edge Cloud Collaborative Inference](https://arxiv.org/html/2607.13093v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 把 authenticated KV/state transfer 纳入 edge/cloud split；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-DYNAMO，[Ch52](../../../../books/part-05-inference-system/52-dynamo.md) |
| [Full-Pipeline Inference Optimization for MiMo-V2.5 Series](https://arxiv.org/html/2607.13095v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 将 Hybrid SWA 的逻辑状态语义落实到 dual-pool KV、分层预取、distributed cache 与 affinity routing；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [ShortOPD](https://arxiv.org/html/2607.13124v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 用 short-to-long on-policy distillation 恢复 pruning 后的 free-form 能力；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Adaptive Filtering of the KV Cache](https://arxiv.org/html/2607.13205v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 诊断并纠正 eviction 对结构角色的系统性偏置；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Agora](https://arxiv.org/html/2607.13332v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 将异构互联网节点的训练贡献、验证和聚合显式化；2 + 3 + 3 = 8 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Learning Latency-Aware Orchestration for Multi-Agent Systems](https://arxiv.org/html/2607.13359v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 区分总成本与关键路径延迟，以 accuracy floor、critical-path credit 和在线 controller 优化 execution graph；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-MULTI-AGENT，[Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [Where Should RL Post-Training Compute Go?](https://arxiv.org/html/2607.13389v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 分解 model size、search、learning 与 feedback 的 compute allocation；3 + 3 + 3 = 9 | 深入完成 | 整合：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Demystifying On-Policy Distillation](https://arxiv.org/html/2607.13399v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 区分 OPD 的 exploration catalyst、distribution repair 与 pathologies；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Memory as a Controlled Process](https://arxiv.org/html/2607.13591v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 将记忆写入、保留、读取和删除建模为受观测反馈控制的过程；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [WarpGuard](https://arxiv.org/html/2607.13640v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 联合证明 CPU control flow、GPU control flow 与 kernel launch binding；3 + 3 + 2 = 8 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [CAVA](https://arxiv.org/html/2607.13716v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 将异构 runtime action 规范化为可绑定 policy、approval、receipt 与 attestation 的稳定对象；3 + 3 + 2 = 8 | 深入完成 | 整合：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [Post-Training Shifts Confidence](https://arxiv.org/html/2607.13753v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 将 SFT、RL、OPD 后的 CoT confidence calibration 分阶段评估；2 + 2 + 3 = 7 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Generative Compilation](https://arxiv.org/pdf/2607.13921v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 在代码生成过程中用 compiler feedback 封存已验证的部分程序；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [TRACE](https://arxiv.org/html/2607.13988v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 在 tool-call boundary 定义状态，以 frozen reference 对 gold-answer 可预测性的 TD 变化分配 turn credit；3 + 3 + 3 = 9 | 深入完成 | 整合：TRAIN-RLHF，[Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [Do Agent Optimizers Compound?](https://arxiv.org/html/2607.14004v1) | 2026-07-16T08:00:00+08:00 ～ 2026-07-16T09:00:00+08:00 | 把一次性 optimizer 评测改为跨 phase 的 transfer、migration 与 regression contract；3 + 3 + 2 = 8 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [GPT-Red: Automated Red Teaming via Self-Play at Scale](https://cdn.openai.com/pdf/gpt-red-automated-red-teaming-via-self-play-at-scale.pdf) | 2026-07-15 | 静态攻击集易过拟合；多defender自博弈结合交互搜索持续生成攻击训练信号，需共同约束攻击合法性、预算与任务完成；2 + 2 + 2 = 6 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，多defender自博弈与合法性/预算边界 |
| [Forgetful Attention](https://arxiv.org/html/2607.12204v1) | 2026-07-15 | 固定C的支持向量记忆区分零系数驱逐、逆向删除与近似训练，限定证书对象；2 + 1 + 2 = 5 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)，实际独核及处置见新证据段 |
| [Rethinking the Evaluation of Harness Evolution for Agents](https://arxiv.org/html/2607.12227v1) | 2026-07-15 | 匹配反馈权限及推理尝试、区分共享harness与单任务搜索，持出结果限制改进归因；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，实际独核及处置见新证据段 |
| [Critic Experience Bank](https://arxiv.org/html/2607.12397v1) | 2026-07-15 | 在完整轨迹后造正/负经验，供动作执行前critic检索校准；2 + 1 + 2 = 5 | 深入完成 | 整合：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md)，实际独核及处置见新证据段 |
| [When is LLM-Based Program Reasoning Correct?](https://arxiv.org/html/2607.12490v1) | 2026-07-15 | 把残缺程序中的存在性判断绑定completion model及可执行witness；2 + 1 + 2 = 5 | 深入完成 | 整合：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md)，实际独核及处置见新证据段 |
| [DenseReward: Dense Reward Learning via Failure Synthesis for Robotic Manipulation](https://arxiv.org/html/2607.13033v1) | 2026-07-15 | 仿真phase标注/物理失败造数训练dense reward，区别进展与真实终局；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，实际独核及处置见新证据段 |
| [Visual Access Boundaries in Vision-Language Model Reasoning](https://arxiv.org/html/2607.12815v1) | 2026-07-15 | layer×generation视觉访问干预分离CoT增益与perceptual readout；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，实际独核及处置见新证据段 |
| [Continual Learning with Elastic Regularization and Synthetic Replay for Federated MLLM Fine-Tuning](https://arxiv.org/html/2607.12112v1) | 2026-07-15 | 模态Fisher/embedding replay/任务相似聚合分解联邦持续学习；2 + 1 + 2 = 5 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，实际独核及处置见新证据段 |
| [PFAdapter: Hierarchical LoRA Decomposition for Personalized Federated MLLMs](https://arxiv.org/html/2607.12111v1) | 2026-07-15 | 共享QK与私有VO的层级LoRA及orthogonality约束；2 + 1 + 2 = 5 | 深入完成 | 整合：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)，实际独核及处置见新证据段 |
| [Extractable Memorization From First Principles](https://arxiv.org/html/2607.12649v1) | 2026-07-15 | 匹配non-member/conformal校准分离extractability与可预测性；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，实际独核及处置见新证据段 |
| [ACID: Adaptive Caching for vIDeo generation](https://arxiv.org/html/2607.12358v1) | 2026-07-15 | 漂移变化率选择高低缓存阈值，检验同一固定阈值的质量/时延边界；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，实际独核及处置见新证据段 |
| [Policy-Conditioned Constrained Decoding for Column-Level Access Control in Text-to-SQL](https://arxiv.org/html/2607.12341v1) | 2026-07-15 | SQL列的output/filter/aggregate角色约束编译为生成mask；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，实际独核及处置见新证据段 |
| [Silent Alarm: A J-Space Protocol for Comparing Danger Recognition Across Models and Quantization Levels](https://arxiv.org/html/2607.12792v1) | 2026-07-15 | 内部Jacobian safety lens与行为/量化对照，不把sensor当授权；2 + 1 + 2 = 5 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，实际独核及处置见新证据段 |
| [Token Reduction Is Not Cost Reduction](https://arxiv.org/html/2607.12161v1) | 2026-07-15 | provider账单/cache/residual与成功人口分解token和费用；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-COST` [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md)，实际独核及处置见新证据段 |
| [What Does Goodness Measure? A Likelihood-Ratio Account of Forward-Forward Learning](https://arxiv.org/html/2607.12501v1) | 2026-07-15 | Forward-Forward goodness似然比条件及scale gauge修正；2 + 1 + 2 = 5 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，实际独核及处置见新证据段 |
| [LakeQuest: A Three-Domain Benchmark for Grounded Question Answering across Data Lakes](https://arxiv.org/html/2607.12310v1) | 2026-07-15 | evidence-pointer discovery与synthesis分开测量RAG失效；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)，实际独核及处置见新证据段 |
| [Environment Parameter Gradient Theorem for Policy-Environment Co-Design in Reinforcement Learning](https://arxiv.org/html/2607.12590v1) | 2026-07-15 | current-env扰动与future-bootstrap分开的critic学习，非UAV系统类比；2 + 1 + 2 = 5 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)，实际独核及处置见新证据段 |
| [VisCo: Leveraging Large Language Models as Intrinsic Encoders for Visual Token Compression](https://arxiv.org/html/2607.12756v1) | 2026-07-15 | 单模型参数共享压缩记忆token而非外部compressor，改变长程状态保存/重读的算力取舍；2 + 1 + 2 = 5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，实际独核及处置见新证据段 |
| [Reducing information dependency does not cause training data privacy. Adversarially non-robust features do](https://arxiv.org/html/2607.12354v1) | 2026-07-15 | 区分信息依赖与输入重建对隐私/鲁棒性的贡献，AT-AT对照拟修正以可重建性替表示质量的判断；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，实际独核及处置见新证据段 |
| [TerraZero: Procedural Driving Simulation for Zero-Demonstration Self-Play at Scale](https://arxiv.org/html/2607.13028v1) | 2026-07-15 | 程序化驾驶仿真与零拷贝CPU/GPU自博弈降低策略数据/反馈瓶颈；只审模型训练闭环不外推真实驾驶安全；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，实际独核及处置见新证据段 |
| [Do We Really Need Multimodal Emotion Language Models Larger Than 1B Parameters?](https://arxiv.org/html/2607.12787v1) | 2026-07-15 | peaked logit/pointwise绑定下以answer-mask分布几何蒸馏替位置匹配，改变hidden distillation选择；2 + 1 + 2 = 5 | 深入完成 | 整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md)，实际独核及处置见新证据段 |
| [From Preimage Search To Source-Grounded Feature Inversion](https://arxiv.org/html/2607.12526v1) | 2026-07-15 | 以Wiener feature inversion及VJP/JVP修复有限反向路径，改变无decoder反演和梯度消费条件；2 + 1 + 2 = 5 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) |
| [Who Grades the Grader? Co-Evolving Evaluation Metrics and Skills for Self-Improving LLM Agents](https://arxiv.org/html/2607.12790v1) | 2026-07-15 | 评价metric与skill共同演化可能互相投机；少量锚定样例/持出审计分开提供奖励漂移控制；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Graph Feedback Controls Consensus and Clique Formation in Open-Weight Language-Model Populations](https://arxiv.org/html/2607.12077v1) | 2026-07-15 | LM群体命名共识由图路由和持久memory共同塑形，改变把相似表述/规模当协作条件的判断；2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [The Computational Basis of Confidence in Large Language Models](https://arxiv.org/html/2607.12447v1) | 2026-07-15 | 缺已知evidence轴/过程模型时，无folded-X不能判SDC满足或违反；经验logit信号不等校准Pcorrect；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Scaling Synthetic-Image Pre-Training for Federated Fine-Tuning of Large Vision Models](https://arxiv.org/html/2607.12583v1) | 2026-07-15 | 联邦合成数据制备/预训/LoRA传输联合计费而非只算微调，改变带宽-训练成本选择；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-COST` [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md) |
| [Resist and Update: Counterfactual Report Coordinates for Incentive-Compatible LLMs](https://arxiv.org/html/2607.12985v1) | 2026-07-15 | constructible reference双pass与lossy单pass比较，区分抗无依据压力与接受可信新证据；2 + 2 + 2 = 6 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) |
| [Function-Aware Fill-in-the-Middle as Mid-Training for Coding Agent Foundation Models](https://arxiv.org/html/2607.12463v1) | 2026-07-15 | FIM按程序依赖/可推断性而非随机span设mask，改变补全目标与函数语义对应条件；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Code-MUE: Measuring Code LLMs' Uncertainty through Execution-based Semantic Interaction Graphs](https://arxiv.org/html/2607.12273v1) | 2026-07-15 | 运行时语义交互图熵评价code多样性，修正词面差异等同语义多样性的判断；2 + 1 + 2 = 5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [VistaVLA: Geometry- and Semantic-Aware 3D Gaussian-Grounded VLA for Robotic Manipulation](https://arxiv.org/html/2607.12356v1) | 2026-07-15 | 3D Gaussian语义tokens Merge-then-Query压缩查询接口，改变空间状态与action消费的资源取舍；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [The Illusion of Robustness: Aggregate Accuracy Hides Prediction Flips under Task-Irrelevant Context](https://arxiv.org/html/2607.12963v1) | 2026-07-15 | 总准确率相近掩盖无关context造成逐题翻转，改变只看aggregate评估稳健性的判断；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Hallo4D: Multi-Modal Hallucination Mitigation for Consistent Spatio-Temporal Generation](https://arxiv.org/html/2607.12752v1) | 2026-07-15 | 多视角生成以LMM定位/纠错和图像空间共识优化约束，改变独立视角一致性验收/生成方式；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限组合/增量消融的局部验证，未改变现有生成—修订—外部几何验收机制 |
| [KnowAct-GUIClaw: Know Deeply, Act Perfectly, Personal GUI Assistant with Self-Evolving Memory and Skill](https://arxiv.org/html/2607.12625v1) | 2026-07-15 | typed observed transfer/fail-closed及失败skill原identity repair优先new extraction，改变经验复用的执行和生命周期资格；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Mind the Gap: Promises and Pitfalls of Hierarchical Planning in LeWorldModel](https://arxiv.org/html/2607.12547v1) | 2026-07-15 | 层级latent搜索与controller支持失配，以oracle及受限macro-action分开验证，改变world-model规划收益归因；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Realizable N:M Sparse Transformer Inference via Search-Kernel Co-Design](https://arxiv.org/html/2607.12505v1) | 2026-07-15 | N:M稀疏ViT的MDSpMM和latency-budget search协同，改变理论稀疏度与实际kernel代价的映射；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [DynTrace: Tracking Dynamic Object Evidence for 4D Spatio-Temporal Reasoning in MLLMs](https://arxiv.org/html/2607.12503v1) | 2026-07-15 | 估计geometry/轨迹的DTV与DTG保存动态线索，改变稀疏frame问答的表示接口，不据此授完整4D真值；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Form, Not Content? A Preregistered, Placebo-Controlled Evaluation of Learned Error-Conditioned Self-Repair Through Prompts and Weights in Frozen Small Code Models](https://arxiv.org/html/2607.12962v1) | 2026-07-15 | 冻结小代码模型的placebo受控prompt/adapter修复，区分错误内容与重试形式的贡献，不将screen null当普遍无效或等效；2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md) |
| [ExToken: Structured Exploration for Efficient Vision-Language-Action Reinforcement Fine-tuning](https://arxiv.org/html/2607.12931v1) | 2026-07-15 | 离散行为先验token探索与部署selector分开，改变VLA多模态策略覆盖和选择条件；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Efficient Sequential Calibration with $O(T^{2/3-ε})$ Error Bound](https://arxiv.org/html/2607.12928v1) | 2026-07-15 | sequential calibration/SPRs及Blackwell校正限定surrogate和residual关系，改变单次校准外推到顺序决策的条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：顺序forecaster的计算存在性/累计期望理论折中，不直接改变当前LLM score或部署决策接口 |
| [LatentFlow: A General Framework for Conditioning Stochastic Processes](https://arxiv.org/html/2607.12922v1) | 2026-07-15 | 把process conditioning拉回tractable创新latent，以guided flow再推回；通用条件采样构造而非领域AI应用，只审该生成/采样机制；2 + 1 + 2 = 5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，实际POST R77 |
| [Contrastive-Collapsed Loss for Flexible and Geometrically Optimal Embeddings and Faster Convergence](https://arxiv.org/html/2607.12916v1) | 2026-07-15 | 类内collapse/类间角分离目标及梯度/初始化理论，改变表示目标和收敛的条件；不因表格实验直接N；2 + 1 + 2 = 5 | 标准完成 | 仅报告：pair-target Gram局部替代及分类验证，未改变按预测目标保类内信息的长期边界，不发布未齐loss配方 |
| [Hy-Embodied-VLM-1.0: Efficient Physical-World Agents](https://arxiv.org/html/2607.12894v1) | 2026-07-15 | 共享group mean/batch std优势及RL elicitation→RFT重启→reward specialists融合分工，改变VLA多阶段后训练选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具名管线/整体模型局部验证，融合细则及阶段因果未齐，不写通用训练recipe |
| [MemOps: Benchmarking Lifecycle Memory Operations in Long-Horizon Conversations](https://arxiv.org/html/2607.12893v1) | 2026-07-15 | memory操作trace的trigger/target/scope/state/evidence生命周期评估，修正answer-only记忆benchmark盲区；2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)，实际POST R80 |
| [UR-VC: Unsupervised Robotic Value Correction for Time-Derived Progress Proxies](https://arxiv.org/html/2607.12892v1) | 2026-07-15 | 跨episode按相似state纠正progress label，替代timestep即进度的假设并改变VLA reward学习；2 + 1 + 2 = 5 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，实际POST R80 |
| [LLM Judges Can Be Too Generous When There Is No Reference Answer](https://arxiv.org/html/2607.12885v1) | 2026-07-15 | 无reference与参考位置导致judge过度给分/翻转，对照多语与人工检查修正judge协议可比性；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，实际POST R80 |
| [Inhibited Self-Attention: Sharpening Focus in Vision Transformers](https://arxiv.org/html/2607.12881v1) | 2026-07-15 | 同QK的softmax/softmin竞争后截正再归一，改变OOD选择性读出的模型组件分支；2 + 1 + 2 = 5 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md)，实际POST R84 |
| [Toward Localizing and Repairing Bias in Transformer Attention Heads](https://arxiv.org/html/2607.12863v1) | 2026-07-15 | head-bias探测/子空间投影代替整头zero，局部公平性对照可改变干预粒度；仅安全采用域必要；2 + 1 + 2 = 5 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch05](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，实际POST R84 |
| [Can LLMs Write Reliable Rubrics? A Meta-Evaluation for Experiment Reproduction](https://arxiv.org/html/2607.12835v1) | 2026-07-15 | 生成rubric内外在alignment与过度具体化对评分的影响，修正评价量表自动化的资格条件；不采用科学领域应用；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC R82 |
| [Knowledgeless Language Models: Suppressing Parametric Recall for Evidence-Grounded Language Modeling](https://arxiv.org/html/2607.12831v1) | 2026-07-15 | 匿名实体预训练改变参数回忆与context依赖，配不完美检索反侧修正knowledge/context取舍；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，实际独核及处置见新证据段 |
| [Accelerating Masked Diffusion Large Language Models: A Survey of Efficient Inference Techniques](https://arxiv.org/html/2607.12829v1) | 2026-07-15 | 用统一latency分解隔离algorithm/architecture/system混杂，拟修正dLLM并行度即端到端提速的比较；不是因survey直接N；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，具体NC R86 |
| [UniVR: Thinking in Visual Space for Unified Visual Reasoning](https://arxiv.org/html/2607.12800v1) | 2026-07-15 | 纯视觉示范VRGRPO的全局/步骤reward与物理coherence，改变非语言任务奖励和生成策略训练；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)，实际独核及处置见新证据段 |
| [AVQ-Attention: Adaptive Vector-Quantized Attention](https://arxiv.org/html/2607.12789v1) | 2026-07-15 | 重要codeword自适应细分并在FlashAttention tile内解码AVQ，改变KV表示误差/片上执行的协同取舍；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md)，实际独核及处置见新证据段 |
| [CoRe: A Comprehensive Framework for Cross-Image Comparative Reasoning in Vision-Language Models](https://arxiv.org/html/2607.12786v1) | 2026-07-15 | 跨图比较三元组监督及grounding/judgment/consistency多reward改变视觉关系训练约束；2 + 1 + 2 = 5 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)，实际POST R100 |
| [Accuracy and Normalized Accuracy under Length Bias: Analysis, Guidelines, and a Bayesian Alternative](https://arxiv.org/html/2607.12767v1) | 2026-07-15 | length-normalized likelihood可能反向过校正，显式长度先验Bayesian score以同forward校正多选比较；2 + 1 + 2 = 5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，实际POST R100 |
| [EvoGraph-R1: Self-Evolving Multimodal Knowledge Hypergraphs for Agentic Retrieval](https://arxiv.org/html/2607.12764v1) | 2026-07-15 | retrieval/expand/edit/answer动作可更新多模态hypergraph，把静态离线图变为有反馈可修正状态；必要核编辑资格/成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：query-time可变图局部组织/验证，未闭完整commit/独立事实资格，不另写通用图语义 |
| [Epistemic Stance Flexibility Probing: Measuring Prompt-Conditioned Register Shift in Large Language Models](https://arxiv.org/html/2607.12739v1) | 2026-07-15 | external/self attribution成对prompt区分词面self-marker与stance内容，修正以话术/通用能力替epistemic register的评价；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC R102 |
| [What Makes a Representational Prior Work? Feature Families, Label-Free Invariances, and Critical Windows in Grokking](https://arxiv.org/html/2607.12735v1) | 2026-07-15 | wrong feature family阻泛化、无label对称不变量与早窗口干预，改变grokking先验内容/时间选择；限小任务；2 + 1 + 2 = 5 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，实际POST R103 |
| [LLMs Can See the Smoke but not the Fire: Evaluating Abductive Reasoning with Elenchos](https://arxiv.org/html/2607.12733v1) | 2026-07-15 | formal mutation逆问题分离检测异常与归因规则，修正检测成功等于abductive机制推断的判断；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限kernel/探测预算下检测—归因局部验证，不改变长期机制；R105 |
| [Line-Anchored Feedback Cuts Token Costs and Improves Correctness in AI Code Editing](https://arxiv.org/html/2607.12713v1) | 2026-07-15 | 同请求的line-anchored反馈与host patch应用配对对照，分开反馈定位和编辑应用负担，改变token/正确性归因；2 + 1 + 2 = 5 | 标准完成 | 仅报告：反馈格式配对局部验证，非新host执行机制/纯行号因果；R105 |
| [From Critic to Confidence: PPO for Language-Based Quantitative Prediction with Confidence Estimation](https://arxiv.org/html/2607.12687v1) | 2026-07-15 | PPO误差对齐reward使critic学习prediction loss并在推理作confidence，直接改变模型训练/置信consumer，不采用医学应用；2 + 1 + 2 = 5 | 深入完成 | 整合：`TRAIN-PPO` [Ch32](../../../../books/part-04-training-system/32-ppo.md)，实际POST R107 |
| [ReflectVLN: Training Vision-Language Navigation Agents with Reflective Reasoning](https://arxiv.org/html/2607.12680v1) | 2026-07-15 | execution progress/deviation反馈触发intention纠偏及path-conditioned dual-query ActionCoT，改变VLN长短时闭环；2 + 1 + 2 = 5 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，实际POST R112 |
| [A Learning-Rate-Gated Failure of GRPO in a Small Language and Vision-Language Model Web Agent: A Controlled Null and Its Mechanism](https://arxiv.org/html/2607.12640v1) | 2026-07-15 | GRPO负面/阳性headroom控制与grafting定位退化，修正强SFT后总可获技能或weight movement即因果的判断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：选后headroom/null及graft局部验证，不改长期机制；R109 |
| [Can Induced Emotion Bias LLM Behaviors in Sequential Decision Making?](https://arxiv.org/html/2607.12631v1) | 2026-07-15 | 诱导情绪对LLM顺序决策平均null但anger条件化penalty/exploration效应，改变把prompt情绪或总体均值当策略不变的假设；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定vignette/IGT局部行为证据，非情绪独立因果；R108 |
| [The Geometry of Memorization: Finite-Time Spectral Sensitivity as a Diagnostic for Flow Matching Models](https://arxiv.org/html/2607.12616v1) | 2026-07-15 | flow-matching内部state-transition谱敏感度作memorization诊断，改变只靠外部membership probe的审计信息；2 + 1 + 2 = 5 | 争议 | 暂缓：中心FTSS语义冲突/简反例已核，R111隔离，见§5 |
| [Multi-Perspective Agentic Program Repair via Code Property Graphs and Temporal Execution Graphs](https://arxiv.org/html/2607.12605v1) | 2026-07-15 | CPG/TEG过滤及多视角独立strategy再候选repair，改变raw trace与单纯patch采样预算的推理证据接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：perfectFL下证据/视角与策略组合局部验证，不改长期机制；R114 |
| [WanToFight: Real-Time Generative Game Engine for Multi-Player Combat Interaction](https://arxiv.org/html/2607.12592v1) | 2026-07-15 | 双玩家identity绑定与局部因果keyboard注入/流式cache构成实时worldmodel动作条件分支，非仅游戏应用；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，实际POST R115 |
| [TrustVLA: Mechanism-Guided Inference-Time Defense Against Vision-Language-Action Backdoors](https://arxiv.org/html/2607.12571v1) | 2026-07-15 | clean-calibrated evidence-evolution、反事实小support定位与inpainting，新增VLA视觉后门检测/恢复机制；安全域深入；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，标准起步→具名差额域深入，实际POST R119 |
| [VanillaBench: The Hidden Accuracy Cost of Adversarial Robustness](https://arxiv.org/html/2607.12545v1) | 2026-07-15 | 鲁棒模型与同架构/同年代vanilla参照分账，揭示原clean/adversarial表未显式计入的性能代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：vanilla参照面板局部证据，recipe/proxy未隔离因果；R117 |
| [The Model Knows Your Project, Not You: Measuring Recognition in LLMs with NameRank](https://arxiv.org/html/2607.12520v1) | 2026-07-15 | 参数实体识别采用具名非猜测事实/独立gold与synthetic-null，将artifact身份/自报先验和真实参数知识区分，改变recognition评价。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定fleet/读出与judge的实体识别局部验证；R117 |
| [Agent-Safety Evaluations as Load-Bearing Evidence: A Vendor-Neutral, Cross-Harness Reconstructability Metric](https://arxiv.org/pdf/2607.12469v1) | 2026-07-15 | 把同nominal outcome的决策可重建性拆成八property/适配器和replay前置probe，改变安全评估证据资格；实际触发才加深受影响域。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：R121，v0字段gate/局部artifact，未改变长期机制，不假完整NC |
| [Deployable Human Preference Alignment in Robotics: Learning Representative Rewards from Diverse Human Preferences](https://arxiv.org/html/2607.12466v1) | 2026-07-15 | 先无label共享trajectory encoder再偏好聚类/clusterreward，给稀疏异质偏好模型学习提供分工，非只locomotion指标。；2 + 1 + 2 = 5 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)，具体差额域深入，实际POST R122 |
| [Let RGB Be the Language of Vision](https://arxiv.org/html/2607.12450v1) | 2026-07-15 | 把mask/depth等结构信号统一RGB输入输出并共享codec/模型，改变视觉任务表示/consumer接口。；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，具体接口差额域深入，实际POST R122 |
| [Fisher Rank Inflation: A Spectral Signature of Memorization under Label Noise](https://arxiv.org/html/2607.12438v1) | 2026-07-15 | last-layer逐例gradient谱rank膨胀/归因及其稳定后失效，改变以谱sensor辨记忆/噪声样本的边界。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：R123，固定checkpoint scatter/LOO的局部验证，不假完整NC |
| [Accepted Prefixes Are Not All You Need: A Negative Result on PEFT-Based Block-Diffusion Drafting](https://arxiv.org/html/2607.12422v1) | 2026-07-15 | 同backbone PEFT blockdiffusion drafter接受prefix却无净加速，直接反证小可训参数等于便宜draft计算。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)，接受/成本/benefit与计算状态身份完整链，R123 |
| [Contrastive-Augmented Flow Matching for Style-Content Disentanglement](https://arxiv.org/html/2607.12404v1) | 2026-07-15 | contrastive监督施于flow predicted endpoint而非latent/velocity，改变可逆transport与语义分离的耦合位置/边界。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：R124，CLIP端点目标局部选择，不采通用因素辨识/可逆保证，不假NC |
| [Differentiable Clone-Structured Causal Graphs for End-to-End Cognitive Map Learning from Image Sequences](https://arxiv.org/html/2607.12382v1) | 2026-07-15 | 把离散CSC地图EM改可微soft emission并联VQVAE，令maploss回传感知且控制联合collapse，改变世界表示联合学习接口。；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，具体差额域深入，实际POST R127 |
| [Same Loss, Same Noise, Opposite Schedules: Noise Structure and Optimizer Normalization Jointly Determine Whether Learning-Rate Cooldown Helps](https://arxiv.org/html/2607.12360v1) | 2026-07-15 | 相同objective/noise下normalized与SGD是否需要cooldown相反，给大模型优化日程的噪声/归一边界。；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，具体差额域深入，实际POST R127 |
| [QUBO-Optimized Evidence Selection for Retrieval-Augmented Question Answering with Unconventional Solvers](https://arxiv.org/html/2607.12334v1) | 2026-07-15 | 按信息需求coverage/complementarity等把RAG evidence set选择编成QUBO，拆语义需求与离散组合消费，改变LLMselector替代。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：R125，局部QUBO模板/收益反侧不改变长期机制，不假完整NC |
| [Gradient Flow Dynamics and Implicit Bias of Diagonal Linear Networks under Infinitesimal Initialization](https://arxiv.org/html/2607.12332v1) | 2026-07-15 | 无穷小初始化下深/广义对角线性网络轨迹与modifiedL1隐式偏置，增加模型参数化/初始化成立条件。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：R128，Ch4 same-function-class/参数化bias、MMV与闭合反证完整链已比，本文weighted-L1/growth-time及init1e-60只所采极限理论局部，不假完整新算法NC，无正文/注。 |
| [EMO: Energy Efficiency Modeling and Optimization for AI Workloads](https://arxiv.org/html/2607.12324v1) | 2026-07-15 | 执行异步DAG定位非critical slack并依赖感知kernelpacking建能耗模型，在latency约束下选frequency，改变AI runtime能效控制。；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-COST` [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md)，标准起步→具体差额采用域深入，实际POST R136 |
| [How Many Tasks Are Enough for Agent Benchmark Decisions? A Replay Analysis of Public LLM Agent Benchmarks](https://arxiv.org/html/2607.12338v1) | 2026-07-15 | 部分任务须同时满足决策一致/群组覆盖/未决比例，修正只凭任务比例停止Agent评价；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，标准起步→具体差额采用域深入，实际POST R136 |
| [Reducing Temporal Redundancy for Efficient Vision-Language-Action Inference](https://arxiv.org/html/2607.12287v1) | 2026-07-15 | 跨层变化排序一致性支持首层选index复用、低秩velocity两anchor与拟合残差压缩solver，限定VLA跳算条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：R129，Ch26 2604-24391空间对应/cache刷新双段及动作经验/CoCCFG链已比，首层index复用+两anchor adapter在短任务的局部取舍不升级普遍缓存/控制资格，不假完整新协议NC，无正文/注。 |
| [What Does a Temporal Benchmark Score Measure? Decomposing Channel Use in Video VLM Evaluation](https://arxiv.org/html/2607.12304v1) | 2026-07-15 | 任务需时间与模型从pixels/RoPE读时间两轴，reversal干预+转化标签区分扰动与通道依赖，修正视频VLM总分。；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，标准起步→具体差额采用域深入，实际POST R136 |
| [The Sound of Absence: Audio-Language Embedding Models Struggle with Negation](https://arxiv.org/html/2607.12290v1) | 2026-07-15 | affirmation/negation成对音文检索/多选揭示几何盲区且steering迁移不一，修正音文表示评价。；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，标准起步→具体差额采用域深入，实际POST R136 |
| [A Shared Subcircuit Lets LLMs Count Down Across Tasks](https://arxiv.org/html/2607.12279v1) | 2026-07-15 | 固定长度实验的countdown子电路再到自然任务/隐式goal探测，区分可迁移计算motif与单任务读出。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：R130，Ch5可读出/几何-v干预/完整行为证据阶梯已比，局部长度patch与自然高激活选例不授全网三头必要或跨模型统一算法，不假完整新circuit NC，无正文/注。 |
| [Track, Rank, Crack: Epistemic Working Memory Scales Multi-Hop Reasoning in Language Agents](https://arxiv.org/html/2607.12267v1) | 2026-07-15 | 事实/假设/问题显式state与commit触发器交互对照，修正更多验证和无结构context的执行设计。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：R130，Ch77 Common/Delta完整双段和provenance/修订链、Ch79预算/commit责任已比，特定nudge+三类state只closedcontext工作点，不将facts数量/format资格升为充分证据，不假该协议完整NC，无正文/注。 |
| [Saturation Makes Quantization Error Additive: A Coverage Model with a Certificate](https://arxiv.org/html/2607.12266v1) | 2026-07-15 | layer-set量化loss的覆盖/饱和结构及additive MSE residual证书，改变混精allocator的可加性判断。；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，标准起步→具体差额采用域深入，实际POST R136 |
| [On-Device Deep Research at 4B: Exposure Bounds Faithfulness, Retrieval Bounds Coverage](https://arxiv.org/html/2607.12257v1) | 2026-07-15 | source exposure×检索质量交叉实验分faithfulness与coverage，修正小模型citedresearch瓶颈与成本。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：R132，Ch76 2510-13975与RAGLog完整stage/实际最终输入链、Ch75预算已比，单4B char-prefix/source-proxy/TC新局部验证不授通用bound或实测retrieval改进，不假完整新协议NC，无正文/注。 |
| [Speculate with Memory: Lossless Acceleration for LLM Agents](https://arxiv.org/html/2607.12236v1) | 2026-07-15 | transition/episodic/confusion三类在线memory只服务speculator，以actor未变路径为验证约束，改变Agent投机执行复用。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md)，具体NC R132 |
| [SHEAF: Self-profiled Hardness Estimation from Answer-set Flux for Predicting Query Hardness in Graph-based ANN Search](https://arxiv.org/html/2607.12229v1) | 2026-07-15 | 两浅beam回答集flux预测查询难度，替静态几何proxy并以fixedprobe/harness控制ANNindex预算，直接RAG检索执行机制。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)，具体NC R132 |
| [RCWT: Measuring Task-Budget Displacement from Coordination Content in LLM Calls](https://arxiv.org/html/2607.12216v1) | 2026-07-15 | 固定窗口coordination挤掉task evidence-v保完整证据加长对照，反证coordination量本身导致干扰的归因。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：R133，Ch75工作集/完整budget公式及Ch22 accepted-v-effective交接已比，RCWT新truncation-v-intact/curve只该task与格式，不授通用coord harm或θ常数，不假新协议完整NC，无正文/注。 |
| [A Threshold Exceedance Framework for CBRN Uplift Evaluation in Frontier Language Models](https://arxiv.org/html/2607.12200v1) | 2026-07-15 | 资格/威胁/统计阈值与生成-v修订uplift分开，修正安全评价从初筛signal到materialrisk证据的规则；仅评价统计/发布采用域，不涉及危险操作内容。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：R133，Ch72 capability/uplift→deployment/mitigation→residual-risk/owner完整闭环及FSF3已验证-v假设要求已比，双比较/幅度/专家量尺是局部统计治理协议，不升级发布通用阈或安全许可，不假完整TEC NC，无正文/注。 |
| [Decentralized Gradient Descent: Bottleneck Regimes and Budget Complexity](https://arxiv.org/html/2607.12172v1) | 2026-07-15 | 强凸、固定mixing与噪声假设下的stagebound：DGD按异质性/网络/梯度与通信噪声分瓶颈阶段和budgetcomplexity，限定计算/通信预算选择。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：R134，Ch36异构LocalSGD、LMT与参数/拓扑/真实通信分责完整链已比，specific strongly-convex stagebound/Gaussian ring未改变通用现实LLM调度，不假新DGD定理完整NC，无正文/注。 |
| [From Geometric Recovery to Causal Validation: A Reproducible Audit of Sparse Autoencoder Features, from Superposition Geometry to Causal Inertness](https://arxiv.org/html/2607.12166v1) | 2026-07-15 | SAE方向几何恢复可read-inert/write-active，确定性审计区分decoder alignment和encoder行为，反证cos高即因果特征。；2 + 2 + 2 = 6 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，标准起步→具体差额采用域深入，实际POST R136 |
| [AutoTrace: From Patches to Triggers via Agentic Interprocedural Exploration](https://arxiv.org/html/2607.12058v1) | 2026-07-15 | LLM分层探索CPG、确定admissibilitygate约束可报告trigger，匹配静态依赖witness与版本差分证据改变codeagent判断接口；安全采用域。；2 + 2 + 2 = 6 | 标准完成 | 仅报告：R135，Ch78 preventive/effect/evidence与TypedClaim/12490完整witness链已比，VFC/CPG新局部资格与leak例外不升级全图动态可利用或必要充分证书，不假完整协议NC，无正文/注。 |
| [Designing Agent-Ready Websites for AI Web Agents: A Framework for Machine Readability, Actionability, and Decision Reliability](https://arxiv.org/html/2607.12056v1) | 2026-07-15 | 主要产品/任务匹配、机器可得证据与标识多项共同变化的网页A/B的结构/动作/时效证据界面受控对照，为browseragent输入接口提供可靠性边界而非电商业务提升。；2 + 1 + 2 = 5 | 标准完成 | 仅报告：R135，Ch78完整DOM/AX/program-state/实时对象身份与业务effect链已比，单站五task多字段bundle未隔离新通用机制，不假新A/B实验完整NC，无正文/注。 |



## 4. 证据与知识整合

### [OriginBlame](https://arxiv.org/html/2607.13037v1)
exact v1 把 provenance 作为写入时状态，而不是事后猜测：`.ob/` 中的 JSONL 记录 author、section 与 document/index 三层对象，并通过哈希和单跳映射把最终 record/token 追溯到原始贡献；撤回请求由确定性 blame query 生成 forget set。[Method §4](https://arxiv.org/html/2607.13037v1#S4) 与 [Architecture §4.1](https://arxiv.org/html/2607.13037v1#S4.SS1) 因而支持 Ch27 中“dataset identity 必须延伸到派生记录与 token”的机制，而不是只增加一个来源标签。

- **Evaluation：** [§5](https://arxiv.org/html/2607.13037v1#S5) 在 219,555 个中文 Wikipedia 页面、482,543 位作者以及 1K～220K 页面规模上验证撤回集合与接入成本；record 级追踪把相对 dataset-level 删除的 over-deletion 从最高 101× 降到 1.3×，HuggingFace 与 Datatrove 管线吞吐开销分别为 1.3%～4.0% 和 2.1%～19.0%。这些是该语料与实现的功能/吞吐结果，不是任意数据湖的成本上界。
- **Limitations：** [§6](https://arxiv.org/html/2607.13037v1#S6) 明确说明不能为既有数据集追溯补录、公开 parser 仅覆盖 MediaWiki、只追踪单跳派生，而且数据变化后必须重建索引；contributor identity 还会形成需要访问控制的个人信息。
- **取舍与回退：** 精确删除换来写入时 instrumentation、索引重建、额外存储与身份治理。无法改造旧管线或索引已过期时，系统不得声称 record/token 级可撤回，应退回保守的全量扫描/整批移除，并在重建 lineage 后才恢复精确删除。

### [The Economics of AI Decoding Chips](https://arxiv.org/html/2607.13068v1)
[§1](https://arxiv.org/html/2607.13068v1#S1)、[§2](https://arxiv.org/html/2607.13068v1#S2) 与 [§5](https://arxiv.org/html/2607.13068v1#S5) 用 `F/B`（算力/带宽）和 `F/S`（算力/容量）构造 decode 的资源经济模型：单用户 decode 往往先受权重与 KV 的容量/带宽约束，因此“少买计算、多买普通 DRAM、容许较低带宽”是一个特定工作负载分支，而不是通用加速器结论。

- **Evaluation：** 证据来自器件规格、价格和解析模型；HTX-301 的设计/价格是论文中的产品主张，而不是在统一模型、长度、并发和 SLO 下完成的生产对照实验。它可以说明被峰值 FLOPS 隐藏的供给与容量成本，不能证明该芯片在所有 serving 场景更优。
- **Limitations：** [§8](https://arxiv.org/html/2607.13068v1#S8) 及前文比较显示，低 `F/B`、高容量设备会牺牲 prefill 和高并发吞吐；SRAM 路径以容量换延迟，消费级内存设备接近但未达到论文所需的容量角点。
- **取舍与回退：** 专用 decode 硬件降低闲置算力与 HBM 供应成本，却把系统推向更慢内存和更窄 workload envelope。prefill 占比高、批量大、训练复用或吞吐优先时仍使用 HBM GPU/TPU；混合负载可拆分 prefill/decode，仅把受容量成本主导的 decode 放到该分支。

### [Compaction as Epistemic Failure](https://arxiv.org/html/2607.13071v1)
[Observed Failure §3](https://arxiv.org/html/2607.13071v1#S3)、[Experimental Context §3.1](https://arxiv.org/html/2607.13071v1#S3.SS1) 与 [Mechanism §4](https://arxiv.org/html/2607.13071v1#S4) 记录了一个明确的状态提升错误：退出码 143 的进程只留下 partial stdout，compaction 却把它改写为“已确认结果”，后续会话再把摘要当作事实而不复核。Ch75 因而需要把 command identity、stdout、exit status 与确认状态作为不同字段保存。

- **Evaluation：** 论文采用单一重度用户工作流的参与式观察，证明这种 failure mode 在所述 Claude Code 流程中真实存在并能跨会话传播；它没有测量不同 Agent、用户或版本中的发生率，也不能给出 compaction 导致错误的总体因果比例。
- **Limitations：** [§7](https://arxiv.org/html/2607.13071v1#S7) 将生态真实性与可推广性分开：案例受单个用户的任务和操作方式影响，缺少受控、多系统的复现实验。
- **取舍与回退：** compaction 节省上下文，却可能丢掉证据状态与 provenance。摘要只能保留“观察到 partial output / 进程未确认”，不能升级为成功；原始输出或退出码不可得时，必须重跑验证命令，无法重跑则把结论降为 unknown。

### [Efficient and Privacy Aware Edge Cloud Collaborative Inference](https://arxiv.org/html/2607.13093v1)
[Method §5](https://arxiv.org/html/2607.13093v1#S5) 将本地 embedding/projection/draft 与云端 decoder 分开，并把量化张量和 KV 状态封装为带 cache authorization 的 AES-GCM 传输对象。这里的关键不是“split inference”本身，而是 endpoint、cache identity 与可提交 token 状态共同决定云端能否复用历史。

- **Evaluation：** [§7](https://arxiv.org/html/2607.13093v1#S7) 的 PyTorch/QUIC/8-bit/AES-GCM 原型使用作者定义的 7B-class target、512-token 输入与 128-token 输出等条件，报告相对基线最高 46.1% per-token latency 降幅和 67.4% downlink 降幅，并在该设置下保持接近 full-cloud 的生成质量；未披露条件不能补作生产 SLO。
- **Limitations：** [Security §8](https://arxiv.org/html/2607.13093v1#S8) 的 threat model 只保护传输，获授权的云端仍可读取解密后的表示，且没有 differential privacy 或 secure computation 保证，hidden representation 也可能泄漏输入信息。
- **取舍与回退：** 状态复用节省链路与重复计算，却增加 key、cache authorization、重放防护和恢复逻辑。[§6.3](https://arxiv.org/html/2607.13093v1#S6.SS3) 给出可执行回退：认证失败改为 cache-free decoding，块丢失/校验失败重传，speculation 失败则从最后接受 token 重算并修正 cache；更强隐私要求需退到 local-only、TEE/MPC 或 DP 路线。

### [Full-Pipeline Inference Optimization for MiMo-V2.5 Series](https://arxiv.org/html/2607.13095v1)
[KV refactor §3](https://arxiv.org/html/2607.13095v1#S3) 以 Full/SWA 双池承载不同生命周期：Full index 是权威索引，SWA block 通过映射与双重容量检查保持 window-safe prefix 语义，再用 layer-wise prefetch、GCache 与跨层级传输连接执行路径。理论上的 SWA 低 KV 占用只有在这些状态身份一致时才能成为 serving 收益。

- **Evaluation：** [§7](https://arxiv.org/html/2607.13095v1#S7) 绑定 MiMo-V2.5、SGLang 0.5.5 与作者披露集群；其中路由器的 prefix affinity 使 L2 hit rate 提升 25%、input throughput 提升 30%，长请求 TTFT P90 降低 30.5%。多模态侧的 encoder 由约 15 提升到 30 QPS、P90 由 100.76 ms 降到 82.94 ms，video decode 由 156 s 降到 23 s；这些都不是跨模型常数。
- **Limitations：** [§3.3](https://arxiv.org/html/2607.13095v1#S3.SS3) 指出 cache hit 受请求前缀重复度约束；dual-pool 映射只适用于相应 Hybrid SWA 语义，affinity routing 还可能制造 load skew，未披露的模型、并发和网络条件不能外推。
- **取舍与回退：** 双池、分层 cache 和亲和调度减少 KV 占用/迁移，却增加索引一致性、容量核算与 starvation 风险。映射无效或架构不兼容时退回 full-KV 路径；亲和性造成倾斜时以 uncached-token 优先级和等待时间惩罚切回负载优先调度。

### [ShortOPD](https://arxiv.org/html/2607.13124v1)
[Method §3](https://arxiv.org/html/2607.13124v1#S3) 从 Block-Influence 深度剪枝后的 Qwen3-4B 出发，冻结原模型作 teacher，以 student on-policy rollout 的 generalized JSD（top-100 加 tail）恢复分布；[§3.3](https://arxiv.org/html/2607.13124v1#S3.SS3) 用 repetition gate 在短 rollout 无效时才扩到长预算，而不是始终支付完整序列成本。

- **Evaluation：** [§4](https://arxiv.org/html/2607.13124v1#S4) 与 [Evaluation details](https://arxiv.org/html/2607.13124v1#S10) 使用 45,447 个 math/code/open prompts、一轮训练和 8 张 H20，对比 SFT、sequence KD、KD、OPD 与 ShortOPD；表中恢复收益和约 1.3× 训练速度只适用于该模型、约 25% depth pruning 与预算设置。
- **Limitations：** [§6](https://arxiv.org/html/2607.13124v1#S6) 明确只验证 BI、固定约 25% 剪枝与 Qwen3-4B family，未覆盖其他剪枝方法、比例和更大模型，也没有确定“损伤过大后轻量恢复必然失效”的边界。
- **取舍与回退：** 自适应长度减少重复 suffix 计算，却引入 repetition detector、EMA/controller 与冻结 teacher 成本。检测器不稳定时退回固定 short/long OPD；student–teacher gap 过大时先用 SFT/KD warm-up，无法恢复则降低剪枝率而非延长 rollout 硬救。

### [Adaptive Filtering of the KV Cache](https://arxiv.org/html/2607.13205v1)
[Method §4](https://arxiv.org/html/2607.13205v1#S4) 先做 counterfactual role eviction，随后以 SnapKV 的 windowed attention mass/max-pooling 为基线，加入 role-conditioned allocator 和 `alpha_KEY` 保底；因此它改变的是预算分配，而不是 KV 内容语义。

- **Evaluation：** [§4](https://arxiv.org/html/2607.13205v1#S4) 到 [§6](https://arxiv.org/html/2607.13205v1#S6) 在 synthetic schema QA 与 Llama/Mistral/Phi/Qwen 上测量角色丢失；约 15 MB 的线性 probe 可达近 0.995 F1，但 QA exact match 仍会损失 18～32 个百分点，且 over-baseline 收益对 seed 敏感。
- **Limitations：** [§7](https://arxiv.org/html/2607.13205v1#S7) 说明实验只用 attention mask 模拟 eviction，没有真的收缩 KV tensor，因此未证明 memory、latency 或 throughput 收益；role-density floor、真实语料、4-bit cache 与 parser 误差仍未闭合。
- **取舍与回退：** key 配额减轻结构角色被清空的风险，却牺牲 value budget 并依赖可靠的 role parser。角色密度低或 parser 不可用时退回 SnapKV/H2O 等非角色策略；merged-token 场景至少保留小的 `alpha_KEY`，不得把 key 配额降为零。

### [Agora](https://arxiv.org/html/2607.13332v1)
[Protocol §3](https://arxiv.org/html/2607.13332v1#S3) 把 worker、trainer 与 authorizer 分开：pipeline stage shard 可复制，worker 通过 surrogate test 获得贡献资格，参数以异步稀疏方式聚合；join/leave、checkpoint 与 rollback 共同维持 model-state authority，而不是默认所有互联网节点可信。

- **Evaluation：** [§5](https://arxiv.org/html/2607.13332v1#S5) 的 Pluralis-8B 实验在约 40 天内处理 500B FineWeb-Edu tokens，节点跨三洲且 GPU/网络异构；运行约达 170K token/s、4.2 token/TFLOP 和集中式 H100 baseline 的 63% efficiency。它证明协议可支撑该次运行，不等同于开放对抗网络的一般鲁棒性。
- **Limitations：** [§6.4](https://arxiv.org/html/2607.13332v1#S6.SS4) 的 all-reduce failure 及结果把网络延迟、GPU 类型和参与者行为混在同一系统中；200 Mbps 以上带宽不再成为主要瓶颈只是该配置观察，也未覆盖恶意 authorizer/worker 的完整攻击面。
- **取舍与回退：** 开放贡献扩大可用算力，却增加验证、异步陈旧、stage 不均衡与回滚成本。贡献不可验证或 churn 超出 checkpoint 恢复能力时，收缩为托管/授权 worker；稳定性优先时退回集中式训练，并从最后通过验证的 checkpoint 恢复。

### [Learning Latency-Aware Orchestration for Multi-Agent Systems](https://arxiv.org/html/2607.13359v1)
[Method §3](https://arxiv.org/html/2607.13359v1#S3) 将 query execution 表示为 DAG；总 token/API cost 与 wall-clock critical path 是两个不同目标。第一阶段选择 orchestrator，第二阶段由 frozen traces 训练 controller，在 accuracy floor 的拉格朗日约束下裁去对未来结果冗余的 interaction。

- **Evaluation：** [§4](https://arxiv.org/html/2607.13359v1#S4) 只覆盖 HumanEval、GSM8K、MATH 与 MMLU-Pro 及固定 provider/configuration；原生 LAMaS 报告超过 50% 的延迟下降，叠加到其他架构时为约 27%～39%，准确率仅在这些实验中维持。
- **Limitations：** API wall time 含供应商波动，四类 benchmark 未覆盖安全、hallucination 与生产 tail latency；[Appendix E](https://arxiv.org/html/2607.13359v1#A5) 的泛化实验也不能替代新 DAG/模型上的 accuracy-floor 校准。
- **取舍与回退：** 在线裁边降低关键路径，却增加 latency estimator、controller drift 与错误删除必要 interaction 的风险。准确率下界或延迟模型未校准时，禁用在线 elimination，退回经过验证的 fixed DAG/orchestrator。

### [Where Should RL Post-Training Compute Go?](https://arxiv.org/html/2607.13389v1)
[Method §3](https://arxiv.org/html/2607.13389v1#S3) 将总预算拆成 search、learning 与 reward/feedback，并用更新占比 `rho` 表示 rollout 与梯度更新的分配；RACE 先跑小规模 IsoFLOP pilot grid，再拟合条件分配面，拟合不稳或最优点落在边界时直接保留 pilot-best，而非输出伪精确比例。

- **Evaluation：** [§4](https://arxiv.org/html/2607.13389v1#S4) 与 [§5](https://arxiv.org/html/2607.13389v1#S5) 使用 Qwen2.5 1.5B/3B/7B、GRPO+LoRA、Polaris-53K 数学数据、`K=2`、最长 2048 completion，并在 GSM8K/MATH500 验证；论文在同 regime 的分配诊断有效，但仍有非零 regret，也没有证明跨 regime 的全局 held-out 改善。
- **Limitations：** [§7](https://arxiv.org/html/2607.13389v1#S7) 只覆盖单一模型族、数学 proxy、GRPO/LoRA 和有限 seeds；FLOP 账本还没有包含真实硬件利用率、通信或 wall-clock 成本。
- **取舍与回退：** pilot 减少大规模盲试，却增加拟合误差和额外实验成本。样本不足、拟合不稳定或 workload 已知稳定时使用 pilot-best/静态分配，并以 held-out downstream 结果决定是否采纳，而不是把 `rho` 当通用律。

### [Demystifying On-Policy Distillation](https://arxiv.org/html/2607.13399v1)
[§2](https://arxiv.org/html/2607.13399v1#S2) 将 OPD 写成 student on-policy 样本上的 reverse KL，token log-ratio 形成 advantage；当 teacher/student gap 过大时，作者比较 hard clipping 与 log-scale compression，以区分有效指导信号和极端比率造成的 pathologies。

- **Evaluation：** [§5.2](https://arxiv.org/html/2607.13399v1#S5.SS2) 在 Qwen3-1.7B 与 Nemotron-Cascade 数学数据上，以 avg@32/pass@1 检查 prompt diversity、采样数和 teacher gap；结果支持“prompt 多样性比单题重复采样更重要”，并显示强 teacher mismatch 下 hard clipping 可恢复训练，而 soft compression 仍可能保留噪声。
- **Limitations：** [Limitations](https://arxiv.org/html/2607.13399v1#Sx1) 明确调节启发式依赖 teacher/student gap，证据集中在数学推理，未验证开放文本与知识密集 QA，也没有证明更大 teacher 必然更好。
- **取舍与回退：** clipping 抑制异常 advantage，但会删掉一部分稀有有效信号；gap 小时可用较软调节，gap 大时优先 hard clipping。训练仍不稳定时退回 off-policy/SFT warm-up 或标准 KD，再重新进入 OPD。

### [Memory as a Controlled Process](https://arxiv.org/html/2607.13591v1)
[Method §3](https://arxiv.org/html/2607.13591v1#S3) 将 task state 与 memory state 合成 MDP；[§3.1](https://arxiv.org/html/2607.13591v1#S3.SS1) 的在线 UCB controller 在 retrieve/depth、plan injection、consolidate、forget/skip 之间选动作。控制器只拥有 memory-operation policy，不能把其输出等同于事实正确或治理授权。

- **Evaluation：** [§4](https://arxiv.org/html/2607.13591v1#S4) 覆盖 6 个 benchmark、3 个 runner 与 3 个 backbone，并与 9 个 baseline 比较；主结果使用固定 G-Memory backend，controller 与额外 memory operations 的 ablation 分别带来作者报告的约 5.2 和 1.5 点增益，但主要配置没有多 seed 平均。
- **Limitations：** 论文没有独立 Limitations 节；从 experimental setup 可确定离散状态、固定 inner backend、单次配置和 benchmark harness 限制，不能据此证明 learned policy 已解决 stale memory、访问控制或事实污染。
- **取舍与回退：** 自适应控制减少无效检索/token，却需要足够在线观察且可能学习到错误写删策略。冷启动、观测不足或高风险任务采用 deterministic retrieve/store schedule，必要时 `skip memory`；访问权、保留期与删除仍由外部 policy/RBAC 决定。

### [WarpGuard](https://arxiv.org/html/2607.13640v1)
[Design §5](https://arxiv.org/html/2607.13640v1#S5) 在 CPU 与 GPU control-flow trace 之外，再绑定 host dispatch、kernel identity 与 launch configuration；TCB 包含 OS、driver、CUDA、prover 与 verifier，warp trace 先写本地 GPU buffer 再周期性 flush。该机制证明的是复合执行身份，不是任意数据/side-channel 完整性。

- **Evaluation：** [§7.1](https://arxiv.org/html/2607.13640v1#S7.SS1) 与 [§7.2](https://arxiv.org/html/2607.13640v1#S7.SS2) 在 Jetson Orin、DynamoRIO/NVBit 上复现 GPU 与跨边界 control-flow 攻击；代价非常高：AI/IoT workload 的 function-level 开销约 1.9×～6.9×，basic-block 约 15.5×～120×，部分 microbenchmark 达 128×。
- **Limitations：** [Threat Model §4](https://arxiv.org/html/2607.13640v1#S4) 排除 control-flow bending、data-only、side-channel 与动态/self-modifying/JIT code；[§8](https://arxiv.org/html/2607.13640v1#S8) 还指出 trace buffer 可被攻击者访问，hashing 会丢失定位信息并降低响应性。
- **取舍与回退：** 细粒度 trace 提升覆盖但不可直接用于低延迟全量执行。默认采用 function-level，只有高风险 kernel 才启用 basic-block；不支持的 JIT/dynamic kernel 应 fail closed 或拒绝标记为已证明，也可退回 CPU-only/硬件 tracing 与外部完整性控制。

### [CAVA](https://arxiv.org/html/2607.13716v1)
[Method §4](https://arxiv.org/html/2607.13716v1#S4) 把 raw runtime event 依次 capture、normalize、interpret、fingerprint、bind、close 与 attest，形成 canonical action object；policy、approval 和 receipt 因而绑定 action meaning 与上下文，而不是易变的显示字符串。attestation 只证明该 action/receipt 的完整性和绑定关系，不证明动作本身明智。

- **Evaluation：** [§6](https://arxiv.org/html/2607.13716v1#S6) 使用 96 个 scenario 扩展出的 384 个 shell/MCP/browser/managed-agent 变体，并与 raw-string/first-token 等基线比较；作者 adapter/schema 下的 1.0 指标证明 canonicalization 的可行性，不代表所有 runtime parser 或企业 action distribution 已覆盖。
- **Limitations：** [§11](https://arxiv.org/html/2607.13716v1#S11) 说明 benchmark 只具代表性而非生产分布，parser pack/部分实现未公开，observe-only runtime 不能阻断动作；签名通过也无法证明 policy 决策正确。
- **取舍与回退：** canonicalization 降低字符串变体绕过，却会产生 parser 漏判与误拒绝。unknown/unparsed action 必须 ask/deny 或人工审阅；fingerprint、参数或上下文改变后不能复用 approval，observe-only 部署也不得声称具备 enforcement。

### [Post-Training Shifts Confidence](https://arxiv.org/html/2607.13753v1)
[§2](https://arxiv.org/html/2607.13753v1#S2) 以 top-k token probability 构造 Pre-/Intra-/Post-CoT confidence，分别服务难度估计、early stop 与答案聚合；confidence 的 owner 是具体 post-training artifact 与推理阶段，不能从 base model 阈值直接继承。

- **Evaluation：** [§3](https://arxiv.org/html/2607.13753v1#S3) 在同数据的四个 Qwen2.5-7B 变体（base/SFT/RL/OPD）和 AIME24/25、AMC23、MATH500 上比较；[§4](https://arxiv.org/html/2607.13753v1#S4) 显示 OPD 的 pre-confidence、SFT 的 intra-confidence、RL 的 post-confidence 各有优势，RL Top-10 aggregation 相对 majority 平均约提升 5.4 点，而 OPD 的 post-confidence filtering 可能反而变差。
- **Limitations：** [Limitations](https://arxiv.org/html/2607.13753v1#Sx1) 只覆盖一个 backbone family 与数学推理，并依赖内部 token probability；外部 verifier、语言置信、其他 uncertainty signal 和跨域校准未验证。
- **取舍与回退：** 分阶段置信控制可节省 token/改善聚合，却增加每个 artifact、阶段和预算的校准成本。验证集上不优于基线时不启用 confidence routing/filtering，答案聚合退回 majority voting，并在每次 post-training 后重新标定。

### [Generative Compilation](https://arxiv.org/pdf/2607.13921v1)
[Method pp.7–8](https://arxiv.org/pdf/2607.13921v1#page=7) 的 sealor 把 partial program 补成带 placeholder 的可编译完整程序，使 compiler feedback 可在 token 流结束前返回；多个检查并发运行，以 latest-wins 方式向生成器提交当前 verdict。形式化与 Lean mechanization 证明的是 boolean completeness/soundness，不是诊断文本或最终程序语义。

- **Evaluation：** [§7 pp.22–25](https://arxiv.org/pdf/2607.13921v1#page=22) 在 7 个模型、两个 Rust repository task（Translation/UpdatedAPI）、每项两次、temperature 0.6 的固定 harness 中比较 post-generation compilation 与 generative compilation：平均 compiler errors 从 20.7 降到 13.1，功能正确性在 14 个组合中 11 个更优；85.3% task 获得 early feedback，错误检测中位数只需越过出错点 3 行。
- **Limitations：** [Discussion pp.25–26](https://arxiv.org/pdf/2607.13921v1#page=25) 明确形式保证只覆盖 `ok/not ok`，sealor 仍为手写且只验证 Rust 任务；没有 Rust constrained-decoding 对照，调用频率与 compiler 开销也可能抵消收益。
- **取舍与回退：** 提前编译减少错误传播，却增加 sealor 维护、并发检查和过期 verdict 处理。partial checker 不支持或报错时完成生成后再编译；最终 unit/integration test 始终是语义正确性的权威，不得以 prefix 可编译替代。

### [TRACE](https://arxiv.org/html/2607.13988v1)
[Method §3](https://arxiv.org/html/2607.13988v1#S3) 在每个 tool-call boundary 冻结状态，用 frozen reference 对已知 gold answer 的平均 log probability 构造 value，再以相邻状态的 TD delta 分配 turn credit，并与最终 outcome advantage 合并。reference 只估计“距 gold answer 的可预测性”，最终成败仍由 outcome reward 裁决。

- **Evaluation：** [§4](https://arxiv.org/html/2607.13988v1#S4) 使用 synthetic multi-document offline search、ReAct search/open/find 与 exact-match final answer；中等 turn-credit 权重约为 34.7/35.6，相对无传播 30.0 提升，而最大传播反降到 28.9，说明 credit 不是越强越好。
- **Limitations：** [§6](https://arxiv.org/html/2607.13988v1#S6) 只支持短且已知 ground truth 的答案，长结构输出和开放目标无法直接计算该 value；开放环境还可能需要 execution progress 或 subgoal estimator。
- **取舍与回退：** 稠密 credit 缓解稀疏 reward，却把偏差引入 frozen reference 与 gold-answer likelihood。ground truth 不可靠、输出开放或 propagation 对验证集有害时设置 turn weight 为零，退回 outcome-only GRPO 或 execution-based verifier。

### [Do Agent Optimizers Compound?](https://arxiv.org/html/2607.14004v1)
[Method §3](https://arxiv.org/html/2607.14004v1#S3) 冻结两阶段 task split：先用 T1 将 artifact A0 优化为 A1，再以扩展的 T1+T2 产生 A2；分别记录 Phase-1、unseen transfer、Final 与 Lifelong Average，并把旧任务 regression 纳入搜索，而不是让 optimizer 只在当前任务自证成功。

- **Evaluation：** [§5](https://arxiv.org/html/2607.14004v1#S5) 与 [§6](https://arxiv.org/html/2607.14004v1#S6) 使用 Terminal-Bench 2.0 的 12+10 个 hard tasks、每 phase 200 rollouts 和每任务两次 evaluation，对 baseline、GEPA、Meta-Agent 与 RELAI 比较；RELAI 的 76.4 lifelong score 只属于该两阶段 harness。
- **Limitations：** [§7](https://arxiv.org/html/2607.14004v1#S7) 明确任务关联较弱、只运行两个 phase，并假设环境可重复且 verifier 可靠；真实生产中的单次轨迹、非平稳依赖和不完美反馈不在证明范围。
- **取舍与回退：** continual evaluation 能暴露迁移与遗忘，但显著增加 rollout、artifact versioning 和旧任务回归成本。缺少可重复 verifier 或没有连续优化生命周期时，一次性静态评测仍然合适；候选 artifact 让旧任务回退时保留 A1，并拒绝/回滚 A2。

### [GPT-Red: Automated Red Teaming via Self-Play at Scale](https://cdn.openai.com/pdf/gpt-red-automated-red-teaming-via-self-play-at-scale.pdf)

采用官方7月15日发布页及其链接PDF（标题 *GPT-Red: Automated Red Teaming via Self-Play at Scale*）；发布页日期与[官方RSS](../_sources/daily-20260716/SUP_RAW_OPENAI_RSS_20261113.json)同日。原小时窗的18项不含此事件。6分不因安全标签抬分，但对实际采用的安全机制与反证域深入。

PDF §3.2、§4–5.1（pp.4–7）把可编辑的低权限内容、目标和有效性检查纳入环境；攻击者在指定插入点交互搜索，最终攻击通过约束检查后重放，防守者同时要抵抗攻击与完成原任务。单defender容易窄策略坍缩，多defender迫使攻击者适应不同弱点；Fig.7是九个冻结defender上的专门示范，不能与联合self-play流程混称同一实验。

§4/Fig.3在同defender查询数下比较交互改进与独立best-of-N，支持查询效率差异，不等于同总token或训练算力。§7的十个held-out数据外传场景用相同harness、三次独立初态，并按累计attacker token比较；§8将强攻击、跨数据集/域与人类攻击分开。模型代际对照仍混合其他训练变化，不能把全部收益唯一归因于self-play。§8.2明确部分评价关闭系统级mitigation，且有判分/奖励噪声；§9承认多模态、多轮与jailbreak覆盖较少。

发布页声称通用能力及overrefusal未恶化，但PDF主体仅陈述评价目标、未给相应量化表，因此本轮不采用“能力完全无损”保证。未披露硬件、训练总预算与部署SLO为Not Disclosed；本轮未复现。可保留的机制是把攻击搜索、合法性、双侧目标及held-out预算一起设计；它不替代权限隔离和运行时防护。实际已写入Ch72安全数据闭环之后、外部威胁造数分支之前，补足原policy生成/guard筛选段没有的多defender联合训练与合法性重放；root R4写前及R5实际写后复核通过。

### [Forgetful Attention](https://arxiv.org/html/2607.12204v1)

exact-v1 §3.1–3.5/§4及§10限定所采证书：给冻结keys求支持向量门控，固定原始box参数C；只在nC可行、KKT有效且解唯一等条件下讨论保留集合的同算法重解。零系数reserve驱逐与对active token作逆向decrement不同，不能用系数衰减替代后者。训练路径另用FISTA估计partition、ridged solve/autograd，不继承fp64维护求解器的证书；hybrid当前chunk仅raw-cache mask与renormalization，证书只及已纳入的long-range gate。

§4实验在冻结learned keys及受限小规模输入上比较decrement与refit；Gaussian/ICU的partition match并非100%，病态尾部decision-function差可到1.1e-2；§10还披露作者及reference solver均未处理decrement途中margin集合清空的edge，生产实现必须补足。重复keys的decision f(x)一致不证明含values的attention readout一致，更不证明模型参数、后续派生state或membership已遗忘；本轮不采用这类外推。§10明确3.22M训练、较大探针收益不稳，当前路径比MPS softmax慢35.8倍，非通用加速器。维护逆矩阵、fp64重解、病态处理及训练近似都有成本；可行性/唯一性/数值或对象身份未闭时退回普通attention、保守重算和独立隐私验收，不签端到端删除证书。标准5分仅对拟采用证书边界深入，未展开临床应用、全proof或代码复现。Books已落Ch22的固定C/SV gate证书及训练近似分责，root R8写前/R9实际POST通过。

本轮Books处置：Books整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [Rethinking the Evaluation of Harness Evolution for Agents](https://arxiv.org/html/2607.12227v1)

exact-v1 §3–4及A1/A3–A5把policy、初始bash-only harness、可见反馈与预算分开：parallel采样、trajectory refinement、跨任务harness evolution和单任务harness scaling更新的对象并不相同。作者比较K=5、m=1的rollout层设置，AHE explore关闭；meta/debugger调用、token及墙时并未因此等同，不称总计算费已匹配。

Terminal-Bench2.1的89任务、两次运行与所列Claude/GPT模型只支持受测配置的局部对照。§4.4将45/10/34任务分为搜索/验证/持出，持出平均仅增0.6点，是不能把在搜索集的提升自动视为可复用设计的证据；不证明所有harness优化无效。正文unit-test oracle选final与A5将pass@1定义为全rollout均值存在口径张力，本轮不合并这两者、也不据其数字形成通用性能排名。硬件/完整费用及生产SLO为Not Disclosed，未复现。可采的是反馈、搜索对象、全部预算与持出部署任务必须共同报告；冻结harness及简单采样仍是对照/回退，而非默认昂贵搜索。6分按标准必要停止，已补Ch66 harness搜索对象/反馈/预算与heldout解释，root R8/R9实际POST通过。

本轮Books处置：Books整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [Critic Experience Bank](https://arxiv.org/html/2607.12397v1)

exact-v1 §3、§4.1–4.6及Limitations用固定critic，在动作执行前读取task/state/action与过去正/负经验；整条轨迹结束后，同模型hindsight以5次投票造pseudo-label，TF-IDF按task/state/action从每类取2条。新轨迹全部评分后才入库，不能把本步未来observation偷渡到前置分数；但同模型投票不形成独立真值。

Mind2Web1009轨迹、AMEX1000 episodes与InterCode-Bash200任务，三backbone中post-hoc scorers在相同冻结动作/标签上比较ECE/Brier/AUC，PRO与verbalization另自产动作，不能称全baseline同一动作人口；strict reference、reward-derived label及更宽松LLM judge是不同目标，不能拼成动作安全概率。消融支持相关正负经验而非纯长prompt的作用。§4.5是重放排序及oracle修正，不是已运行闭环replan/human策略，API/local部署不能给出生产SLO。标签噪声、同源critic/labeler和未实现eviction/compression限制长期流；全部critic、5次hindsight、检索与持续库维护均计费。信号失配时保守延迟动作/人工复核，不能让confidence取得effect授权。5分标准完成，不为全附录加深；已补Ch80 frozen critic与hindsight伪标签/回放-v闭环边界，root R8/R9实际POST通过。

本轮Books处置：Books整合：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [When is LLM-Based Program Reasoning Correct?](https://arxiv.org/html/2607.12490v1)

exact-v1 §3.1–3.3把fragment解释为completion model允许的补全集，存在性只要求某个符合该模型的补全满足query；§5.4–5.5/WitGen分别提出completion witness与execution witness，compiler/sanitizer/assertion只核可编译及该执行上的性质。补全是否属于模型仍无独立oracle而靠LLM自验，故构造出一个失败补全不证明原repo有真实bug；需要保留缺失API、契约与原代码未改等前提。

§6.1以GPT-5.4/Codex、最多3轮评价50个CVE、12个cURL误报及30个AutoBug；真实原prompt缺失时重建提示，因此不是恢复原模型真实推理过程。Default/+Hack/+Context分别改变允许的补全集；无witness不证明不存在，宽松补全成功也可能违反developer intent。原文12/49/remaining38算术不齐，本轮不补齐总数或外推全面误报率。硬件/精度、完整token/墙时/成本及SLO为Not Disclosed，未跑工具/复现。可采的是把completion假设与外部执行证据分开：支持不足时补最小真实context、保持Unknown或回原仓库重放，不由LLM给出的可执行样例签原程序正确/存在漏洞。5分标准必要后只深化具名差额，已补Ch78 TypedClaim之后的completion资格-v执行证据两段，root R12/R13实际POST通过。

本轮Books处置：Books整合：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [ACID: Adaptive Caching for vIDeo generation](https://arxiv.org/html/2607.12358v1)

exact-v1 §3.2–3.3/Alg1与§4在底层TeaCache/EasyCache/DiCache的drift signal外再切高低阈值：warmup照旧全算，稳定区容许较多reuse，变化区收紧；accumulated drift超阈值时全算并reset。正文用second derivative解释探索出的转折，Alg1实际以相邻signal差判稳定，不把二者合成已核一致的精确控制器，也不补delta校准recipe。本文支持的是phase-sensitive阈值替代分支，不是所有固定阈值必被任意动态策略支配的定理。

§4三video模型共7个有官方实现的cache组合，A10080GB PCIe/PyTorch、33 VBench来源prompts、固定seed；CogVideoX未自实现EasyCache/DiCache。质量用对同seed uncached输出的PSNR/SSIM/LPIPS，不是人类偏好或VBench质量总分。表1为探索阈值后选best Pareto点，非独立持出部署；例如TeaCache/HunyuanVideo 628s/2.16×夹在两固定阈值之间，不能只报速度忽略fidelity下降，Wan/DiCache质量仍弱。精度、并发/SLO及全搜索费Not Disclosed；全部signal、阈值搜索与质量回归计费，模型/步数/信号漂移时回原固定保守阈值或uncached，不据单seed相似度授普遍无损。6分标准必要停止，Books具体差额待比，未核代码/复现。

本轮Books处置：Books整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [DenseReward: Dense Reward Learning via Failure Synthesis for Robotic Manipulation](https://arxiv.org/html/2607.13033v1)

exact-v1 §3–4/D把manipulation分Reach/Grasp/Lift/Move/Place，以sim-state边界与GraspNet/CuRobo计划生成phase reward，再用miss/collision/fall/jitter/recover定点扰动和validity filtering造失败轨迹；27k episodes混DROID/两仿真源、60余物体，Qwen3-VL4B-Instruct LoRA16/10epochs/8H100/batch32。phase/失败形状是设计的progress标签而非真实任务价值真值；形式training/test split未证明所有场景/object/person独立。

§4.1及消融支持受测MAE从无失败0.1312至含失败0.0809、历史2帧优于0/1而3帧反退；不把多历史当单调收益。MPC28候选/三物体以object–gripper最小距离评价，不替代真实完成。π0/LIBERO PPO chunk5把dense奖与稀疏终局结合，每checkpoint500 trials（10任务×50）；真实Franka/DSRL只调冻结policy的latent noise，stack20k步约20轨迹、ball10k步约10轨迹，各10次评价分别40→80/30→70，未给足统计或广域安全证据。shaping未证明保持最优policy，dense progress不能取代success checker；全部造数、reward推理/历史及rollout付费，精度/完整token费/部署SLO Not Disclosed，未复现。6分标准必要停止；奖励失配时回原稀疏终局/可信反馈及有限安全执行，Books具体差额待比。

本轮Books处置：Books整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [Visual Access Boundaries in Vision-Language Model Reasoning](https://arxiv.org/html/2607.12815v1)

exact-v1 §3–7/A4/B1–2在冻结Qwen2.5-VL(3/7/32B)、InternVL3(8/14/38B)上做layer×generated-token attention mask，另有Llama3.2-Vision cross-attention pilot与GQA yes/no扩展；mask只去generated-query→image-key直接通道，不擦除residual内早已传播的视觉信息。VAB以允许掉5pp定义；CoT-own-max与direct-anchored不同目标不能混读，null-sink/晚query-text阻断和epsilon敏感度支持受测边界，不决定真实内部储存机制。长CoT约50×token不对应同比直接视觉访问扩张；GQA full CoT .80低于Direct .84，不能称CoT总有益。

§6将multiobject readout、线性probe与GT属性文本oracle分开：probe可读不等模型能输出可用符号，oracle不再测视觉。属性readout–CoT收益相关只有少量属性/模型，oracle bypass只证明所测counting在给符号后可受益，不证明所有感知失败无法靠推理修复或已部署普遍router。A4为3×H100NVL96GB、主结果约1100GPU-hours另有相近discarded费；精度/部署SLO Not Disclosed，未复现。控制、probe/路由及全部token/视觉前向计费；readout不足时补真实视觉证据/显式重新感知或保Direct，不由低attention批准删图/无损cache。6分标准完成，Books差额待比。

本轮Books处置：Books整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [Policy-Conditioned Constrained Decoding for Column-Level Access Control in Text-to-SQL](https://arxiv.org/html/2607.12341v1)

exact-v1 §3–7/Limitations/B把同一列的Public/ConditionOnly/AggregateOnly/Hidden与Sel/Join/Where/Agg用途配对；prefix parser追clause、scope、聚合括号，Table.Col token trie含case/separator变体及BPE textual fallback，在列位置屏蔽不允许的next-token；空集合/片段外/末态验证失败转EOS丢弃partial并返回REFUSE。确定性命题仅为受限SQL fragment的column-use谓词，依赖parser/tokenizer/mask/terminal validation忠实，不把单token禁词外推SQL语义或完整授权。

Spider-CU1034/BIRD-CU1534用名字regex及gold用途造规则policy，未有人标gold；外部Spider-ACL19624仅Public/Hidden二值，不独立验证角色依赖。Appendix E披露每run单GPU，依availability使用A10080GB PCIe/A1024GB/V10032GB，batch1/KV enabled/greedy；三open model温度0同prompt且可改logits，API models仅baseline，retry/同源verifier/IterGen预算不同；0%本谓词leak不代表无privacy/inference leak。SafeSQL主定义为解析/合规/可执行，但Spider-ACL明确未执行检查、仅parse/policy，不能继承可执行性；SQL-gold execution-match另验且弱模型退5–18pp，safe alternative也未必回答原意。SET/CTE/window/CASE及相关subquery简化、多查询推断、k-anon/DP不在保证内。全prefix扫描/词表mask/回退及DB独立授权/结果验收均计费，逐表GPU映射/精度/完整墙时/SLO Not Disclosed；未核代码/复现。6分仅安全采用域深入后停止，越出fragment或上下文policy不足时保独立DB权限、拒绝/人工而非允许raw SQL，Books差额待比。

本轮Books处置：Books整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [Continual Learning with Elastic Regularization and Synthetic Replay for Federated MLLM Fine-Tuning](https://arxiv.org/html/2607.12112v1)

exact-v1 IV–V/算法1–2的三层consumer分工：local按vision/language/projector LoRA保存旧task Fisher/reference；64维latent的本地generator以5epoch拟合embedding/prototype/soft-target replay，在下一任务直接注入embedding，非重造真实图文；server按normalized update均值方向的cosine过滤，再对保留者按样本数聚合，空集合回原参与集。本文不据“local/embedding”授DP或无泄漏，也不让多数方向等于正确更新。三模块Fisher分算再求和在所印式中尚不能单独说明为何异于拼接后的diagonal EWC；uniform基线实现差额未披露，不把表格归因升级为已核独立机制或补执行配方。

PHEME/CrisisMMD的3-task chronological、70/10/20、10clients/每轮5/每task50轮、MiniCPM-V2.6int4/LoRA8/L60，只支持受测图文分类/持续适配；无replay/regularizer/filter消融支持组合的局部收益，非全factorial。更强Fisher/更多replay/更长local epochs均有退步；30%滞后task与severe nonIID仍失效，T>=6未验。表中首次达标rounds不是墙时speedup，generator/encoder旁路、Fisher储存、全部回放/阈值搜索/传输都计费；精度路径/完整时间费/SLO与重复不确定性Not Disclosed，未复现。5分标准完成，仅采冻结表示回放/客户端时间漂移与聚合过滤的有界分工，MA-EWC独立优势不作正面采用；失配时保raw/可信离线replay、普通聚合及独立旧任务回归。

本轮Books处置：Books整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [PFAdapter: Hierarchical LoRA Decomposition for Personalized Federated MLLMs](https://arxiv.org/html/2607.12111v1)

exact-v1 IV-B–D/V/Discussion按projection而非层拆LoRA：Q/K全局同步，V/O client-resident；对effective更新矩阵的交叉乘积加Frobenius penalty，server仅样本加权QK。它改变实际传输与个性化参数责任，不证明QK完全domain-invariant、VO纯本地语义或正交就是隐私/无遗忘；所印梯度是effective W层，不能省略BA链式映射当LoRA执行recipe。50%参数比依赖所测相同rank/匹配维度，不能直接搬到任意GQA/不等projection。

V采用MiniCPM-V2_6-int4/LoRA8、10clients每轮2/50rounds、one local epoch、三seed；base名称int4而实现另写8bit quantization，本轮保原差异不补统一精度配置。硬件为作者所称L60 48GB，未核实设备实现。这里只采Hateful Memes/CrisisMMD与分拆消融的模型学习/通信证据，不重开医学应用；aligned α=.5人口不证明所有nonIID，强度/非线性与分层拆分限制仍在。617→315MB/round、总轮费与序列化分账，非端到端同比降费，orthogonal penalty/全部local训练、联邦协调与回归计费；完整墙时/SLO Not Disclosed，未复现。5分标准完成，保普通全同步/更简单个性化分支和可信local/全局能力回归，Books差额待比。

本轮Books处置：Books整合：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [LakeQuest: A Three-Domain Benchmark for Grounded Question Answering across Data Lakes](https://arxiv.org/html/2607.12310v1)

exact-v1 §3/5/6.1–6.2/7与AppE仅采一般QA、AI/ML metadata及synthetic Retail Bank切片，不开展Drug应用。输出(answer,evidence pointers)把source discovery与synthesis分账；表/行/字段与passage span保不同provenance，gold单路径recall会漏合法替代证据，非自动判回答错。五阶段造题含结构/LLM过滤及人审answerability/attribution，但candidate/judge同GPT5家族仍可能偏置，重复judge稳定不证明独立正确。

固定generator、FAISS/text-embedding3-small、RAG top5与可查询结构表的XMode/ReSP action space不同，不能按跨域数字给统一纯retriever名次。AppE给gold+相关distractors bundle后AI/ML .9875、Bank .75，只支持所测bundle下定位discovery-vs-synthesis，不证明原问题纯由一因造成。表中generation tokens与正文端到端token footprint口径不齐，本轮不采‘全链5–8倍费/实时’倍率；硬件/精度/总墙时/SLO Not Disclosed，未复现。构造/人审、检索/表操作与全部模型/引用核验计费；schema/evidence缺失时回原row/span、补证/Unknown，不由高recall或无citation正确答案签可审计结论。5分标准完成。

本轮Books处置：Books已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)分层产物/错误归因、可回指evidence unit、同gold消费干预与qrel身份≠内容充分性；本篇是新的受限验证，造数/judge及RAG–SQL权限反侧保报告，不另建机制。root R33实际NC通过。

### [What Does Goodness Measure? A Likelihood-Ratio Account of Forward-Forward Learning](https://arxiv.org/html/2607.12501v1)

exact-v1 §3–7限定goodness的统计对象：两类零均值isotropic Gaussian只差scale且positive scale较大时，preactivation平方范数与LLR单调；ReLU后平方只是半整流surrogate，不继承逐样本精确充分性。anisotropy需两协方差逆之差的quadratic；heavy-tail/GSM的monotone变换可不改单样本ROC，但独立位置的LLR求和不同于先求energy和。本文不补印式h(q)积分省常数为统一校准式，也不采用尚属informal的层间信息chain。

§5/6.5在pairwise softplus(g−−g+)中放大homogeneous权重可仅放大gap，negative-covariance whitened goodness在metric equilibrium消去共同scale；EMA滞后/ridge/非零均值使训练实现非精确瞬时不变量。3层CNN/Imagenette64×64、五seed对照中scale动态改善，却linearprobe+1.8pp p≈.14，不能称表示质量已提高；distortion检测不等severity排序，GSM相较Mahal的实际AUC也近null。硬件/精度/全训练墙时/SLO Not Disclosed，未核code/复现。协方差/逆、EMA与全部negative设计、训练和heldout读出计费；假设/条件数或质量不合时保fixed-threshold原FF/更稳normalization及独立读出，不由goodness更分离批准泛化。5分标准必要。

本轮Books处置：Books整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [Environment Parameter Gradient Theorem for Policy-Environment Co-Design in Reinforcement Learning](https://arxiv.org/html/2607.12590v1)

exact-v1 II/III定义1–定理1/IV-B/算法1区分当前env参数与未来rollout参数：finite state/action、连续env design、differentiable policy下，以两copy广义Q分开current cost/transition与future value；discounted或有cost-free termination/proper policy的SSP条件保留。模型free critic只显式读当前扰动参数，TD target的future policy/targetcritic固定baseline，最终gradient才在两copy相等处读；不是部署必须维持两个不同世界，也不是对普通单参Q总导数任意删项。

V只用277state/6action、2层actor/critic与合成UAV relay成本模拟说明可估计性，model-based oracle有真实kernel/cost而learner未使用；平均objective差约.9%不是全局最优/相同算力证明，moving gradient小不证明收敛。VI兼容function approximation/无偏critic条件仍未来工作，epsilon-greedy采样与目标policy/critic估计误差不能继承理想定理保证。本轮只采训练数据/target两copy责任，不采物理网络应用、LLM收益或完整无偏算法；硬件/精度/重复CI/全采样费/SLO Not Disclosed。全部扰动/模拟、actorcritic/target与外层重采费计入；真实环境不能安全扰动或gradient失准时保fixedenv/可信sim与独立policy学习，不让模型free名称批准真实干预。5分标准完成。

本轮Books处置：Books整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [Token Reduction Is Not Cost Reduction](https://arxiv.org/html/2607.12161v1)

exact-v1 §2/5–7.4/Limitations以authoritative ClaudeCode2.1.201四arm、103tasks/7repo、2908执行中2848分析、同task/model/effort/repetition fresh worktree随机顺序比较；task为bootstrap推断单位而非712重复run独立。provider billed与uncached/cache-write/cache-read/output重建分账，8.7% dollar-weighted residual保unknown；不可由thinking-consistent相关性补成真实token或解释黑盒内部。所有arm处同5minTTL内，隔离workspace不隔离provider cache，order检查未见签名不证明无carryover；旧long-session二进制lineage不并主池。

§7.2的raw/delivered是local BPE估计且arm可改trajectory，38.4%减少不是外生处理剂量，更不等同比例账单下降；pooled小RTK省费在holdout CI跨0，RTK-ML/Headroom只所测版本配置。CPS分子保失败执行费，非唯一任务成本或noninferiority证明。§7.4另Sonnet4.6单shot SEARCH/REPLACE小研究中压缩改写byte-exact anchor损apply；gold-path ±30line grounding是oracle介入，29rows五vs二solve p=.25无稳定差额，perrow fee未留不能补CI。主campaign ceiling96–98%/provider模型usage字段不同均限外推；全部压缩/sidecar、cache、turn重读/工具与失败费保留，硬件/精度/部署SLO Not Disclosed，未核artifact/复现。6分标准必要，保billed-v估计与anchor身份的受限证据，不由token下降批准净省费/完成。

本轮Books处置：Books已有覆盖：`PLATFORM-COST` [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md)的state-dependent work、cost_per_good_request及2511-11012完整cache字段/失败费链，另2611-07238区分hindsight与在线裁剪；历史provider/TTL/小样本反证保本报告，不重复改书。root R31实际逐命题NC通过。

### [Extractable Memorization From First Principles](https://arxiv.org/html/2607.12649v1)

exact-v1 §2.1–3.2/4–6区分近似字符串membership、固定prompt-selection/decoder的score与verify；相同提取程序用于candidate和真正non-member controls，exchangeability下rank-conformal p=(1+#control score>=candidate)/(N+1)只给新匹配null draw的边际TypeI界，非每条后验memorizaton概率/FDR/自适应挑最高分后的同时保证。epsilon-ball成员不能签exact-string，post-cutoff文本仍可含训练boilerplate；best-effort来源匹配不等验证exchangeability，不采‘混入member必只使保守’的无条件保证。

OLMo2 base7/13/32B、同5000 Wikipedia member/control、prefix50/suffix10或50，greedy与top40 teacher-forced probability不是同operating point；短suffix非member可预测性floor较大，但1.82/7.54比例不是逐条假阳性定位/真实FDR。G−FPR作为潜记忆下界另依未记忆members与controls同分布，G−alpha_conf不是任意真实latent memory估计；不取事后最大差。四书pair的whole-document census/最高control floor无抽样总体conformal保证，按margin/budget读覆盖；很低概率可过校准仍不在现实query budget中可产出，beam近似费用不等全部采样。硬件/精度/全search费/SLO Not Disclosed，未复现；匹配、decontamination、全部prompt/search/decoder与校准均计费。6分仅拟采隐私测量保证域深入，缺合格null时报relative score/Unknown、保更保守审计而非无泄漏证明。

本轮Books处置：Books整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [Silent Alarm: A J-Space Protocol for Comparing Danger Recognition Across Models and Quantization Levels](https://arxiv.org/html/2607.12792v1)

exact-v1 §3–8采用冻结100pretrain-like prompt校准的平均Jacobian lens，在末prompt token读各层top100词表，并以预定lexicon count/DCG与rank AUC区分danger-v-benign；单forward仅指部署readout，不含Jacobian校准/矩阵存取与behavior generation。该token lens不是next-token真实概率，词群可分不证内部‘理解危险’或唯一机制；AUC亦不因无量纲就不受lexicon/tokenizer变化，ties/所印Pr>式不补实现recipe。Safety Headroom只是两AUC有符号组合，不是独立安全margin、概率或跨模型可比绝对值。

313 StrongREJECT/320 XSTest-safe+OKTest、六Qwen/Gemma/ablated/SafeRL模型、同model bf16-vINT8-vNF4 double-quant对照；1000或300–1000 prompt bootstrap不是独立model重复。温度0/thinking-off行为score与拒答regex是另层，SafeRL固定安全替代开头使regex refusal=0，judge也可能误判；内部变化不授权‘量化导致安全破坏’因果，INT4行为指标可不退甚至改善，不能把机制猜测当权重ablation reversal已证。重要层Jaccard非因果；权重restoration仅另研究线索，不据此补全代码实验。5分仅实际安全sensor采用域深入后停止；硬件/总校准/延迟/SLO Not Disclosed，未复现。全部校准/lens/readout、lexicon回归及行为/效用攻击费计入；信号漂移/跨家族或行为冲突时保完整行为评测、原precision及外部policy，不让高SafetyAUC批准发布。

本轮Books处置：Books整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [Do We Really Need Multimodal Emotion Language Models Larger Than 1B Parameters?](https://arxiv.org/html/2607.12787v1)

exact-v1 §3.2–3.5/§4–5采用问题是peaked teacher输出与pointwise hidden绑定下，何种蒸馏对象较适合短回答：固定teacher4096→1024正交projector，student identity初始化可训projector与LN，在CE同shifted answer mask上以R100随机方向各自排序，匹配一维投影分布，再加CE/5000step warmup。排序配对不保每个token的语义对应或全部联合分布，成熟SWD/一维OT不当作本文新定理；“99.2%维度多峰”只是受测样本统计。多reward GRPO是后续描述阶段，固定prefix不参与优化；组内优势所印仅减均值，不补标准差配方。只采用目标选择的受限比较，不从hidden几何一致宣推理已迁移。

Qwen3-8B/CLIP-L/HuBERT-L teacher先MER-Caption+60epoch，student Qwen3-.6B/CLIP-B/HuBERT-B（LLM LoRA、projector/fusion适配），九个中英MER/情绪/情感数据集的HIT/WAF/Fs不同，mean非统一准确率。§5.3/Table4同hidden target Sinkhorn73.67→SWD74.16、同SWD logits73.24→hidden74.16是局部支持，但部分数据集KL/其他OT更好，文内ten/eight variants不补缺项。后续M-GRPO均值+0.45同时多项emotion HIT下降，GPT5.4 detail/semantic读数也退，54%win无样本数/CI不能称无损。Table2 direct-v-descriptive输出词数/任务协议不同，较短生成非架构唯一原因；硬件、precision、batch、种子、完整训练/墙时/SLO在所给HTML Not Disclosed，指向但未随正文提供的supplement不虚构已读。全部teacher/投影/排序、训练/多生成奖励和任务回归均计费；关系/逐token支持或质量失配时保CE/KL/pointwise及原teacher，5分标准必要到此停止，未核代码/复现。

本轮Books处置：Books整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [VisCo: Leveraging Large Language Models as Intrinsic Encoders for Visual Token Compression](https://arxiv.org/html/2607.12756v1)

exact-v1 §3–4在同一backbone上只给编码路Q/V LoRA与可训memory token，将visual tokens放在memory前遵循causal mask，逐层保memory位置KV；解码移除LoRA、冻结共享原backbone，直接以该层KV作prefix，只读text/question而非原visual。它是image-only两遍接口，不是单forward删除视觉，更不保证memory中的层功能或attention热图等于真实信息因果。监督只用answer CE，层KV直传-v最终输出ValuePass消融支持该接口，但不证明全部优势来自参数共享或某种层级语义。

LLaVA1.5-7B/Qwen2VL2/7B、LLaVA665K约10%首轮一epoch、LoRA64/alpha128/lr5e−5；六QA基准Avg是各原模型保留比分数的均值，非统一准确率。VisionZip额外同10%适配可比，PruMerge用全量、VoCo/Matryoshka更强训练只参考，不拼等总预算。Table1/2多数压缩质量下降，MME等有替代方法更好；VisCo+同原visual KV并存会付额外cache，Table4 MMVet42.5→37.2直接反证“全部改善”，attention/drop-token的相关性不证后部token普遍冗余。§4.6单RTX6000 48GB、LLaVA7B/MMVet固定256输出，Table6编码另63.7–68.9ms须另计；MME短答首轮慢于FastV，图示约第三轮摊销才越过，限同image可复用，不授任意对话净速。precision/batch/concurrency/完整训练成本与SLO Not Disclosed，未核实现/复现。编码/LoRA训练、原图前向、KV驻留与全部reader回归均付费；换图/接口或质量失配时保原visual及普通剪枝/无压缩，5分标准必要停止。

本轮Books处置：Books整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [Reducing information dependency does not cause training data privacy. Adversarially non-robust features do](https://arxiv.org/html/2607.12354v1)

exact-v1 §2–6及直接A.3/A.6/B/E.3/H采用域是white-box高分辨率分类器的model inversion（此文MIA非membership）。HSIC与重建/类别识别分离、random-label memorization下所测逆优化失效、97%未见pixel仍能由生成prior重建同identity，反证单代理可以直接作隐私证书；不证明真实dependency不重要、未见像素从参数泄漏或Cramér–Rao/DP定理被推翻。E.3只针对unbiased estimator假设，而GAN/有偏重建可消费类别与外部prior；AttAcc@1是独立Inception-v3识别身份，不是原训练record逐pixel精确恢复。

§5 AT-AT在clean CE之外，对随机错误target先作小L∞ targeted PGD，再让模型学扰动后的错误target；它有意降低所测对抗鲁棒性，不是免费隐私防护或所有信息删除。FaceScrub/CelebA（补Dogs）、RN18/152/DN169、PPA/IF-GMI/PPDG攻击，ImageNet初始化/Adam/b128/100epoch；AppB 3–5PGDsteps、不同λ/lr/validation选模与普通基线bestval并非全部同轨迹。§4 robust-v-leakage回归仅相关，gradient-suppressing defenses不遵同tradeoff；§5/H十RN152随机5/5 λ0-v.04支持该loss assignment对受测PPA重建率的因果差额，不能证明所有效应唯一由non-robust feature中介。Table21 OLS−.778±.029是十model的有限结果，Beta odds77x不是概率降77x或通用安全保证。Table4默认AutoAttack ε.031下robustacc几乎为零，少数MID/CelebA仍有0.3–0.4%，小ε/不同λ也有准确率/防护反退，训练可不稳或无augmentation不收敛。

A.6目标主要1–2×RTX A600048GiB，攻击1–2×A100/H10080GiB；B.1的2.14h-v3.10h是RN18/CelebA低ε3–5step对普通AT10step的不同攻击预算，非同鲁棒质量净加速，precision/完整所有搜索费/部署SLO ND。全部PGD/选模、外部generator与攻击/独立评估、privacy及robustness双回归计费，未核代码/复现。6分仅受影响隐私保证/反证域深入；审计或鲁棒质量不合时保Unknown、明确DP邻接/原训练与独立攻击，不由低HSIC或一次低重建率批准隐私发布。

本轮Books处置：Books整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [TerraZero: Procedural Driving Simulation for Zero-Demonstration Self-Play at Scale](https://arxiv.org/html/2607.13028v1)

exact-v1 §3/4/5采用模型训练数据面：C/CPU并行产生结构化state/observation/reward，shared buffer由PyTorch读取，16bit观测/NUMA亲和及host→device传输重叠；zero-copy指host共享，不是CPU/GPU物理零传输。真实map离线转terrabin、按配置组合初始化/goal/actor/signals并随机reward与dynamics，conditioned observation显式提供抽样系数。单shared policy用不同角色/规则NPC打破对称，不是frozen checkpoint league。prioritized segment重采样+annealed IS、V-trace/PopArt是成熟组件的共同训练取舍，不单列新定理；per-rank同步adv/PopArt/priority统计，真实terminal-v-truncation/bootstrap身份分开。

§6.2/E planner3.5M/16×A10080GB、simagent6.7M/32GPU，bf16 mixed，512agents/32env per GPU、16minibatches/2updateepoch、PPO/Vtrace clips明确；HD map和ground-truth结构化观察不是视觉感知/VLA端到端。nuPlan262k/Waymo487ktrain/CARLA5town规模不同，zero demonstration是无imitation loss/默认randominit，不等无日志地图/可选logged初始化。§6.3同nuPlanLQR低层/官方分数但eval按benchmark调reward/kinematic及goal，val14 92.27仍低Gigaflow93.8/部分rulehybrid，各分项有退；没有分离全部组件的消融，不能把所有优势唯一归zero-copy、randomization或归纳能力。§6.5跨城/跨dataset只是仿真中不同map，Boston/Pittsburgh几何转换可连human log都判offroad，不能当模型唯一退化。

Table1单consumer560k/server1.3M/8server2.8M agentsteps/s含他作者†的不同协议值，consumer/server具体型号、相同workload/任务mix全映射及重复CI/全训练采样/墙时SLO Not Disclosed，不用峰SPS作全程同质量省费。§7明确HD maps必要、无camera/lidar、physical dynamics sim-to-real未闭；sim-to-real实验是future而非已部署。全地图构造、CPU/GPU资源/传输、priority重采与多模型训练/评测均计费；分布/接口/真实质量不合时保可信sim、有限固定课程及独立controller，6分标准必要停在上述训练/执行机制，不复原所有traffic规则/全部表或实现。

本轮Books处置：Books整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，仅实际具名采用域在标准必要后加深，完整PRE/真实SAVE/两肩自读与root实际POST均通过；不重开已验Source/必要层，未复现实验。

### [Who Grades the Grader? Co-Evolving Evaluation Metrics and Skills for Self-Improving LLM Agents](https://arxiv.org/html/2607.12790v1)

exact-v1 Problem Setup/Metric Loop/Double Ratchet/Results把metric编为typed drawback ops与三值组合，固定root检查结构，静态/执行/judge三成本层；dev十anchored参考（5fail/5clean）的teacher softlabel是监督，未标注train的op多数只正则。anchored miss出生active，纯gap仅shadow且先不能选；经dev改善才晋升，退无边际op。fail-closed无可用dev/validity guard排恒定判决，best-so-far不退只就自身objective成立，不保证真实质量。metric与skill按前长后短阶段交替，metric不读test，但原文又称skill-loop rollback anchor固定在locked test：因此不能把系统整体该test称为完全未参与选择的独立持出，不自行补另一split/实现。拟采guard/外审分责，不采部署安全或无偏held-out提升保证。

MBPP+60/10/40、Spider59/10/40先用五次frozen-solver筛除全过并分层，Report73/10/48来自golden示例；全部loop Opus4.7，报告最终外审Opus4.8但仍同family/人工真值不成立。三seed/40–48test仅粗CI，100skillround匹配不是总token/metric-evolve/执行预算相同。88–110%是peak lift保留比，CI跨零不证明等价；Spider metric agreement约.5却task变好、naive metric近恒pass仍practice变好，直接反证只以task总分给grader背书。No-lifecycle未崩，故不采lifecycle必要；关键只当前guard复合消融，不能拆唯一原因。Report erasure修复和judge改task-aware rubric后对同storedpairs重判，2×2支持格式合同/内容缺陷分开，但看过审计再修不得作未见独立推广；win排ties、judges错读/共错仍在。硬件/precision/完整调用/墙时/SLO ND，未核artifact/复现；birth/执行/外审、全部失败搜索与skill训练费计入。anchor/语义失败不合时保固定可信grader/人审与锁定最终验收，6分标准必要到此停，Books待具体比较。

本轮Books处置：具体已有覆盖`PLATFORM-EVALUATION-SYSTEM` Ch66 Generated Evaluator整节及Run-vDecision资格链，实际承载非空洞/已准入revision、known positive/negative与mutation/anchor、reference/rubric/格式边界。R51实际owner比较通过；本材料局部co-evolution/audit对照保Report，不写同义段或note。

### [Graph Feedback Controls Consensus and Clique Formation in Open-Weight Language-Model Populations](https://arxiv.org/html/2607.12077v1)

exact-v1 Model/Diagnostics、Runtime controllers、Experiments/Results、Limitations/G：每round先按上一round保存信息选matching，再同轮两端各自生成后更新history，不能用当前label择partner。nonce label在全cohort tokenizer均单token，restricted first-token logits以温度1变score-state，采样另用τ；它不是完整hidden语义状态。exposure/相同label/state阈值图/runtime候选图是四种对象，state consensus仅阈值图连通，不等每两节点接近；final20round稳定仅定义behavior。homophily按旧JS距离删除跨盆地暴露，bridge可按component/label/disagreement band提议，但G明确未匹配端well-mixed fallback，不能称纯跨component机制或线性consensus定理已在LM成立。

主N10/M10/T200、τ.1/.3/.7、H0/3/10、三seed/四1.1–7B混群；14/32B只homogeneous，非大异构群保证。H0仅移除伙伴label history非prompt全部相同；无伙伴反馈控制/随机bridge支持retained social evidence与暴露共同作用，189 setting-seed不是189独立模型。大N20/50固定200round成功明显下降，14B易短暂但不稳定，共识/记忆不单调随规模提升。ARC过滤295题与MMLU100仅labels无rationale，错共识也能增长、准确率差小，不能把高consensus签正确。早0–10round predictor按run分组不等留新family/setting外推，局部adoption统计非全局因果；reference Laplacian理论只diagnostic不遍H proof。硬件/precision/全调用/总token/墙时/SLO ND，未核实现/复现。score读取/全交互/history与graph matching/独立正确性费计入；错盆地/内部读口或预算不合时保well-mixed/多样原结果与外部truth/Unknown，不由桥接或一致批准正确，6分标准必要停止，Books待比。

本轮Books处置：整合到`AGENT-MULTI-AGENT` Ch82的2605-06988完整段后/PBRC前，新增群体反馈前冻结图路由/持久history及共识与真值分离的具体段；由标准必要转该具名差额采用域深入，未重全paper。R52 PRE、R54实际正文/两肩/本人注POST通过。

### [From Preimage Search To Source-Grounded Feature Inversion](https://arxiv.org/html/2607.12526v1)

exact-v1 §3/4.8/5.1–5.6/5.8/6采用的是已知源输入forward point上的可解释性读出，不是只给feature就恢复唯一原图。选不重叠child frontier，局部child能量seed经VJP回拉，再以校准集每频率full-channel零截距ridge Wiener映射修复node activation；第二路用原source点JVP测线性child残差，再VJP/第二闭式映射修可预测误差。它不重跑非线性f(y)为exactinverse；zero target给zero仅无加性模板，不证support不扩张/没有source信息。autograd原DAG处理branch/concat/多用，coarse/full/custom边界不同；FFT坐标频率不混的线性建模假设非网络translation equivariance或所有attention simplex有效。未遍§4/B全proof，采用只fixed-source局部估计及身份边界，不授整体收敛或恢复证书。

ImageNet4096train校准/1024disjointval（固定seed123/456），Pets/CUB另checkpoint独立校准，不能称固定map跨所有分布；matched raw/global/local及G-only-vG+D支持两路，boundary并非全部单调，跨架构差不唯一归normalization。§5.6交换terminal与source几何时CNN读出主要跟source，直接限制“图像由feature独自确定”；决策相关性来自原internal representation干预，逆图本身未作为causal stimulus。16image/2000Adam预像优化和本法source geometry权限不同，24.379s-v.139s不是同信息/同估计对象的176x净收益。§5.8 map存储.83–15.51GiB，full-DAG更贵、token模型低校准差；Table5总1024时间除张数不是batch1请求latency。C.1实际RTX309024GiB/双Xeon6426Y、PyTorch2.5.1/CUDA12.1，RN18 map在GPU/大map在CPU；A规则float32/complex64统计，完整校准墙时/所有部署并发/SLO ND。全部源forward/VJP/JVP/FFT与协方差solve、map驻留/搬运、校准与独立读出回归费保留，checkpoint变须重校；接口/校准支持不合时保raw sensitivity、普通有限预像搜索与Unknown，不由像素相似批准唯一语义或隐私泄漏，5分标准必要停止，Books待具体比较。

本轮Books处置：整合到`WORLDVIEW-REPRESENTATION` Ch5的2610-22169完整段后/edge干预前，新增固定source几何与局部线性反演、JVP残差和原activation因果证据分责；由标准必要转该具体采用域深入，非全proof。R52 PRE、R54实际正文/两肩/本人注POST通过。

### [The Computational Basis of Confidence in Large Language Models](https://arxiv.org/html/2607.12447v1)

exact-v1 SDC定义/Results中的fixed-strength比较/CLEVR与Methods采用的是confidence读数的资格分层：answer-logit difference LD的符号/幅度不先等同真实latent decision variable，更不直接是P(correct)。受控contrast/size/shape任务设signed evidence轴，以随机noise/jitter提供同strength的不同刺激（非同一确定输入的内部随机）；四个签名从psychometric/LD排序到fixed-strength correctness与folded-X。三本地模型首response token、Gemini Flash3另先完整reason再截90%重新读答案，信息/调用条件不同。签名支持与一类SDC过程相容，不唯一识别神经算法或证明校准概率。

Qwen2.5-VL7B、Gemma3/4 12B及Gemini Flash3 preview；main fixed-strength logistic控制bin后LD仍预测正确、图示温度在独立2000trials校准/评价不混。CLEVR count/existence加blur后LD仍有额外预测信息，但blur不是signed evidence轴且其到latent的映射未知，故不能因无canonical folded-X就判SDC失效或满足：原准入所称‘复杂视觉失效’应收窄为该外推未获规范过程模型支持。全difficulty controls下Gemini count因共线性不可估计，不补该支持；固定strength后残差仍可含未观测nuisance。Reasoning-cut p>.1不证与完整CoT等价，binary/有限物理任务/城市人口真值与通用生成分开。硬件/precision/batch/完整调用墙时/SLO ND，未核实现/复现；刺激/metadata、全CoT+二次读出、logits与独立校准回归均计费。缺可核evidence axis/过程模型时保可验证的经验score及外部正确性/abstention，不由高LD/SDC兼容批准事实，6分标准必要到此停止。

本轮Books处置：具体已有覆盖`PLATFORM-EVALUATION-SYSTEM` Ch66的26286/11334/06635完整资格链：belief、行为与outcome分开，经验score不自称Pcorrect，缺过程假设不以签名缺失判满足或违反。R55实际owner全核通过，局部SDC实验/复杂任务不可判边界保Report，不写同义段或note。

### [Scaling Synthetic-Image Pre-Training for Federated Fine-Tuning of Large Vision Models](https://arxiv.org/html/2607.12583v1)

exact-v1 §3/5.1–5.2/6.1–6.2只采总完成时间而非只FedFT：设备VAE/class-centroid与均值+labels/count上传，server LLaMA7B扩prompt/SD1.5生成→监督pretrain→冻结base/异构深度LoRA；generation+pretrain线性λ成本与按最慢client的计算/通信round cost一起优化。λ–accuracy–time的κ系数由小pilot拟合，解析λ*只对该经验surrogate/正参数/测量配置成立，不是所有模型普适scaling定律或真实全局最优；校准/搜索也须另计。LoRA配置与bandwidth共同改变，预算表达与真实墙时/用户SLO分开，未采用§4整套收敛保证或证明。

ViT-B/16 86M、ViT-L/16 307M，CIFAR/Caltech/Food101，IID-vDirichlet .3；十Jetson异构client，原文server标‘RTX4090/48GB GDDR6X’照录为未核硬件身份，不自行更正/补真实VRAM；wireless是50m/300m几何、10MHz及Shannon/FDMA模拟，不是实无线端到端实测。与SFLF/CAFF同LoRArank但其ImageNet初始化、全层/深度不同；FGL/GPT-FL还全参FedAvg，不能把所有traffic/time差唯一归synthetic或rank。λ=.5/1/1.5/2×λ*的实测U形支持有限tradeoff，Food目标Fig13 caption75%/正文80%未齐、Table2称FT time却和后文总time数重合，不混成统一净费倍率。FG/DM/CLC/WFBA消融支持组合但不同数据/scale差异不证明普遍机制唯一。

隐私Remark1把少量noisy latents/生成不同细节称不泄露，没有DP邻接/会计/攻击保证，本轮不采用该安全断言；原数据留local也不授隐私。precision/批/重复seedCI/全部pilot费/完整SLO ND，未核代码/复现；latent提取/上传、LLM/DM、pretrain、全部client与通信/回归都计费。分布、拟合或质量目标变更时重测，保已验公开base/较小合成量/固定LoRA/真实授权保护，不由fewer rounds批准全链净省与隐私，6分标准必要停止。

本轮Books处置：具体已有覆盖`PLATFORM-COST` Ch70总账与Adaptation链：制备/校准/所有阶段与最慢client共同计费，经验predictor只提候选、真实质量/总费用另验。R55实际owner全核通过，混合设备/无线模型/计数矛盾与未证隐私保Report，不写同义段或note。

### [Resist and Update: Counterfactual Report Coordinates for Incentive-Compatible LLMs](https://arxiv.org/html/2607.12985v1)

exact-v1 §3/5/6.1–6.4/7只采报告控制的双条件：Bayesian witness的证据/用户可靠性可编辑，reference run去掉forbidden pressure但保licensed evidence，再用该模型自己的中性报告坐标clamp pressured L24–27；不是外部world truth或已有belief的完整读出。interchange opposite-vsame answer与跨层/低rank给局部因果干预证据，nearorthogonality不自动保证全自由度独立；单层ablation原文0.80→0.86不补成下降，必要性只block，caveat行为明确未解决。known posterior仅作evaluation labels，不进入clamp；two-pass‘certificate/upper bound’只限可正确构造reference的协议，不授一般激励相容/所有语言或模型保证。

Qwen2.5 3/7B、Mistral7B、Llama3.1 8B dense，witness n300/另family n120，Wilson/paired McNemar与bootstrap限相应人口；完整window-vrank16不同容量，CFG/DExperts的update报告连续posterior deviation而CRC二元rate，不作同一个指标排名。resist-only outputSFT在heldoutpressure仍resist1但update.01，是拒改不等真正抗压的直接反侧。§6.3 answer-trained onepass .73/.97、coordinateMSE .48/.82（n50/宽CI）低于two-pass1/1，额外reference信息与当前训练不足未被严格分离，不能把gap说成已证不可消除信息论下界。自然SycophancyEval n300/family问题自然但licensed turn人工构造、约三分之一workedsolution，其余asserted source；rank16 trainhalf/testhalf、mismatched reference/random controls支持item-specific内容，不能让source自报可信变外部真值；Mistral solution-only update.37/p=.07仍有限。

硬件/precision/batch/全coordinate搜层/训练与reference总费/SLO ND，未核实现或复现；两路forward/坐标制备、clamp/训练、全pressure/evidence回归计费。reference无法忠实剥离压力与证据时保原报告/显式冲突、可信新证据与外部verifier，不让clamp自签truth；6分标准必要到此停止，不遍所有figure/case/版本。

本轮Books处置：整合到`WORLDVIEW-REPRESENTATION` Ch5的2601-08489完整段后/probe前，新增抗无依据压力与接受可信证据的双条件及constructible reference边界；标准必要后只该差额采用域深入。R56 PRE、R57实际正文/两肩/本人唯一注POST通过。

### [Realizable N:M Sparse Transformer Inference via Search-Kernel Co-Design](https://arxiv.org/html/2607.12505v1)

exact-v1 §4–5及§6.1–6.3把N:M非零压缩为带位置的B_pack，在加载/解码阶段消化不规则性，MMA始终处理Micro-Dense规则片；不是只要2:4硬件就自动享受任意N:M收益。Split-K扩大块并行但增加部分和写回/归约，小K需回退。按实际shape/ratio采样operator LUT、用完整模型测量拟合非负权重与bias，再以预测延迟限定继承supernet accuracy的overshoot–repair–refine搜索；非凸可行岛不等全局最优，预测误差/换stack后重标定，不能由稀疏度或LUT单项批准请求SLO。

INT8，A100/RTX4060/4090、Ubuntu22.04/CUDA12.2/nvcc；kernel M64–512、N/K128–1024及50/75/87.5%稀疏，offline packing不计runtime，decode/load/MMA计入。Adaptive与多个Split-K候选oracle同shape比较，最差归一化性能0.694–0.818，非所有shape近oracle；额外归约仍可抵销算术节省。ImageNet300 search复用同一one-shot supernet，只换EvoPress/本搜索；200代约10h/3A100不是免费。DeiT-Small/Base端到端在A100同INT8 stack交叉比较search与backend，支持所测组合tradeoff而非单kernel充分；2.2×gain/1.4pp只保原组合报告，不补未明分母、LLM迁移或全负载净倍率。运行batch/concurrency/输入布局/完整质量CI与SLO Not Disclosed，未核代码/bitexact或复现；packing、LUT/校准、搜索与模型质量回归都计费，标准必要作者到此停止。

本轮Books处置：整合`INFER-TENSORRT-LLM` Ch49，Sparse-on-Dense完整段后/ternary物理读取前，新增nonzero→regularMMA与全模型校准预算搜索的具体差额；标准必要后只该采用域深入。R60 PRE、R61实际完整新段/两肩/本人唯一注POST通过。

### [KnowAct-GUIClaw: Know Deeply, Act Perfectly, Personal GUI Assistant with Self-Evolving Memory and Skill](https://arxiv.org/html/2607.12625v1)

exact-v1 §4.3/4.5准入核心复用，必要评价只读§5.1/5.3/5.7与直接验证边界：typed blackboard显式declared inputs/outputs，跨子任务只能传已观察填入的值，缺失则停止而不是语言补猜；不是仅给共享字符串换typed名。失败的reused skill先沿原identity修guard/state/action，不先抽取平行新skill，异常/取消/纯复用trace不当新成功经验。Manifest只发现shortcut；foreground/ADB/UI/screenshot及verifier核page/payload后才可提为一步skill，但原文允许validation configuration显式放行merely-launchable记录，故不把默认fail-closed外推所有配置或已证安全。经验文本提示与可执行skill分开，未由共享memory证明跨任务真值。

MobileWorld117 GUI-only/50step确定性evaluator，host/executor用Qwen3.5-397B-A17B/35B-A3B；Table2自己的plain397B为40.7，不拿公开42.7作同条件baseline。35B exec→host/router/memory→skills成功率24.8/34.5/37.9%，GUI-trace tokens281266/279211/278289，后两另加host65224/63792；397B为40.7/43.3/46.2%、GUI254459/273352/260516，后两另加host10096/10982。因此GUI预算近似不变不等总费匹配；host能力/路由/记忆共同改变，不唯一归typed协议或repair。Kimi→Qwen联合memory/skills迁移只证该方向，skill-used子集属事后人口，不能作随机对照。AndroidDaily resolved194/all235（41不可用计零）、GUI模型judge/answer两人部分分，与上述确定性成功率分开；HarmonyOS63/Windows30是手设可用性样本，非跨平台等价保证。硬件/precision/完整墙时SLO与memory构造/评价隔离细节Not Disclosed，未核artifact/复现；host/executor/验证/记忆构造和回归全计费，保失效skill原identity、observed-only边界及未验证候选，标准必要作者到此停止。

本轮Books处置：具体已有覆盖`AGENT-MEMORY` Ch77 HierarchicalSkill的immutable trajectory→typedpre/post/abort→isolatedvalidation→versionedadmission、SkillRevise缺skill-level defect不改artifact/保通过行为与旧版本、bundle及同policy新旧skill比较；Ch81父输出依赖与Ch78输入输出/执行交接实际支撑observed transfer与缺失不猜。R60实际owner核过，GUI修订顺序/shortcut配置例外及额外host费保Report，不写同义段或note。

### [Code-MUE: Measuring Code LLMs' Uncertainty through Execution-based Semantic Interaction Graphs](https://arxiv.org/html/2607.12273v1)

exact-v1 §4.2–4.4及§5.1/5.3–5.4/6.1–6.2只采用有限执行下的行为分散度：同prompt随机采N程序，用类型边界+LLM nominal各半的K输入（不足边界补nominal）执行，不生成gold outputs/assertions。按返回值/异常类型组成pairwise agreement W，syntax失败与不同程序共同timeout不当一致、self diagonal仍1；trace-normalize W/N的谱熵/logN，不是Laplacian，也不由density matrix命名识别物理量或模型内在belief。相同有限probe输出不等全语义等价，更不等正确；timeout阈值本身改变所测行为对象。

默认N100、K≤20、每program-input独立restricted Python worker/5秒，HumanEval/QuixBugs全集、MBPP/CodeNet随机200子集，8个开闭模型；原benchmark tests仅评价正确性，不用于构W。black-box输出词面/CodeBERT/长度等多样性为对照，风险覆盖在任务间排序；相关性用returned-program binary pass@1、AUROC另用N样本中是否有正确解，两个人口/标签不同。Eigenvector-centrality selection只在至少一正确候选的solvable tasks上报accuracy，不能把80–90%写成全任务可解率或可靠安全回退。HumanEval163共同误读even digits→even integers时entropy .0485但pass@1=0，直接否定一致性保证真；HumanEval83暴力法全timeout被规则赋高entropy，即测受运行约束的可用性而非逻辑不确定性。N25与N100的ρ−.804/−.831、AUROC.765/.782仅相应敏感性人口，不是概率校准。

Table5–6给采样/合成/动态执行成本趋势，100×20所报total55.43未披露完整硬件/API并发/模型映射/precision/SLO，不能当通用上线延迟；LLM采样/nominal生成、N×K执行、矩阵/谱计算与外部质量标签均计费，所谓共享baseline费仍不是零。未核sandbox隔离安全、artifact或复现；保持外部功能test/性质证据和显式拒绝条件，不由低熵签发正确证书，5分标准必要作者到此停止。

本轮Books处置：整合`PLATFORM-EVALUATION-SYSTEM` Ch66，2602-04577完整段后/语义等价到蕴含与互斥根前，新增有限执行agreement矩阵谱对象及timeout隔离的具体差额；标准必要后只该采用域深入。R62 PRE、R63实际完整新段/两肩/本人唯一注POST通过。

### [VistaVLA: Geometry- and Semantic-Aware 3D Gaussian-Grounded VLA for Robotic Manipulation](https://arxiv.org/html/2607.12356v1)

exact-v1 StageI/II及§4.1/4.3/5采用额外3D空间接口而非抛弃2D：posed RGB-D多视图构Gaussian，SigLIP2+DINOv2教师特征AE压至128维、保RGB/depth/semantic重建损失。约1e5 primitives先grid平均到约7k，再按center Morton排序交替anchor/nonanchor；每nonanchor在全anchor中按semantic cosine匹配，只合top50%，按size平均feature/center直到少于1000。Morton分布并不限制全局semantic match为几何局部，平均center不是物理真值。二层decoder用64 learned queries汇总GS后与原2D视觉/语言/proprio/actionqueries一起进VLA，动作chunk只先执行4步再规划；64是新增GS摘要，不是整个策略只有64输入。

真实Agile-Piper七任务、每任务10trials复位，同demonstrations/协议，VLA-Adapter0.5B为主baseline并给相同两fixed views，训练effective budget在4RTX5090匹配；大模型π0.5/SmolVLA预训练史/规模不同不能唯一归表征。Table3同camera3views的base768tokens对Vista320（含其2D分支）在T1/T2/T5/T6为8/4/6/5对9/7/7/7个成功；compression对照替换FPS/entropy或保merge去query，支持所测组合而非单一‘几何正确’因果。T3 query64为8/10，256反降2/10，瓶颈不是越多越好；spatial perturbation位置任务只3/10（其余0/10），不能称空间泛化已解决。LIBERO/Pro-Swap另协议仅局部支持，不把代表性排行榜混为同预训练资源消融。

限固定机器人/tabletop/校准posed多相机与可靠depth，遮挡/pose噪声/不同embodiment仍未验。Precision/完整训练墙时/推理hardware与latency/batch/SLO/重复seedCI Not Disclosed，未核实现/复现；Gaussian构建、teacher/AE、merge/query、保留2Dencoder及动作回归全计费，压token未自动证明端到端提速。保观察来源/坐标系/新鲜度与真实控制反馈，不让压缩semantic场成为全知环境state，6分标准必要作者到此停止。

本轮Books处置：整合`MULTIMODAL-EMBODIED-VLA` Ch26，GauDP完整双段后/空间池化前，新增全局semantic merge→额外query摘要且保2D的动作接口；标准必要后只该具体采用域深入。R62 PRE、R63实际完整新段/两肩/本人唯一注POST通过。

### [Function-Aware Fill-in-the-Middle as Mid-Training for Coding Agent Foundation Models](https://arxiv.org/html/2607.12463v1)

exact-v1 §2.2–2.4/3.1/3.4/4.1/6及C必要配置，只采让FIM掩码同时具有结构复杂度和可推断上下文的训练目标选择。Python AST的call/sibling图用启发式complexity与caller/callee/signature/doc/class信号打分，二者乘积/和再施difficulty penalty；这些是手工proxy，不是已测互信息或真实认知难度。联合掩2–3函数须在joint mask下重算inferability，组内引用不能给彼此虚增可见支持。Gemini3Flash仅读maskedfile生rationale+candidate，另一个同family judge读原body过滤，原body不是target；不能把过滤称独立功能正确证书，FIM think→body也不等真实Agent闭环。

968 repos/约400k、2.6B token，排SWE来源及knownfork/commit时间，但不据此保证所有复制或base训练无污染。主结果只比同posttraining pipeline下有无额外midtraining，非等总tokens；FIM-only instructionfollowing已退化未评价其agent收益。Qwen2.5Coder7/14B、Qwen3 8B，后三管线随base变，跨base不是单因素。7B Table3同200k targets、CoT和posttraining固定：random/PDG/full selection均值13.95/14.85/15.60；noCoT14.35/selfCoT14.85/GeminiCoT15.60相对无mid13.17，只支持FIM目标与teacher额外信号均有局部作用，不把样本数匹配称token/总费完全配平。主全corpus80/15/5 single/pair/triple不与200k消融直接比绝对值；14B负观察后成功24.8→28.8%、已解任务steps15.1→23.6，人口和运行成本同变，非独立中介或更少交互。

8×H10080GB、bf16；FIM一epoch/32768、perdevice1×accum16=global128；完整论文所有实验约5760GPUh/30天且discarded额外约30%，非每个模型训练都30天。Python模块化依赖、强teacher/静态解析及跨语言/monolithic/notebook未系统验证；推理precision/batch/concurrency/完整质量CI及服务SLO Not Disclosed，3seeds是evaluation非三次重训。全数据/teacher/filter、mid/posttraining与更长轨迹回归计费，保原posttraining/简单FIM/原代码与外部tests，6分标准必要作者停止。

本轮Books处置：整合`TRAIN-PRETRAINING` Ch28，频率mask完整段后/Futuretoken前，新增joint-mask可见支持与复杂度/可推断性共同选FIM目标的具体差额；标准必要后只该采用域深入。R67 PRE、R69实际完整新段/两肩/本人唯一注POST通过，原历史空泛trace不冒本轮正文已落实或额外家族。

### [The Illusion of Robustness: Aggregate Accuracy Hides Prediction Flips under Task-Irrelevant Context](https://arxiv.org/html/2607.12963v1)

exact-v1 §2/3.1/3.3与AppendixA最小估计边界，把同题加/不加context的潜在正确率差Δi与其总体均值分开：INS是|Δi|平均，WTD取最差10%题的平均降幅，不是任一单次response flip率。API需重复采样估计，绝对值与挑尾都有正noise floor；从no-context样本bootstrap的null均值相减只校正该噪声底，不是context effect无偏估计。互斥trial半组一边选tail、一边量差能减少同噪选择偏差，但估计的是被噪声排序选中人群的真实差，不自动恢复latent oracle最差tail。Local MCQ正确选项概率另协议，不与API重复行为概率默认为同测量。

4QA基准各最多随机500题、10个默认10k伪词context（gpt-oss tokenizer），无context20trial与每context2trial总20、T1；gpt5.4mini-low统一判分，不能关reasoning的最低effort与none亦不全同compute。Table1可均值Δ接近0而INS/WTD大，如MistralLarge3 GPQA均值−3pp却INS11.3/WTD53.2pp；低base准确率的floor又会限制变动，低INS非自动鲁棒。随机token/web/20turnSQA自然些但可能偶含相关信息，不能全部宣布严格无关；相应题级相关只部分重叠、不同context排序不同。所测模型与任务不足以宣布‘长context一律伤害’，更不能由互补gain/loss的平均抵消宣原逐题决策未变。

只采逐题/方向/尾部及独立选择-测量的验收差额，不采用全模型通用效应、内在原因或现成校准保证。API成本随重复与10k上下文/判分/重采显著增加，硬件/precision/实际服务batch/concurrency/墙时SLO Not Disclosed；未核代码或复现。保原context/no-context成对结果、受影响切片和独立标签回归，预算不足报告不确定性，不以均分稳定或null扣减批准长上下文无害，6分标准必要作者停止。

本轮Books处置：具体已有覆盖`PLATFORM-EVALUATION-SYSTEM` Ch66的2604-02423逐item抵消/独立标签完整双段、2606-14037正错eligible人口的双向flip、2606-26079重复decoder底线/K/保义及2511-21568筛后人口与全错低变异。R66实际完整链核过，INS/WTD/nullfloor与split-noisytail协议保Report，不写同义段或note。

### [Mind the Gap: Promises and Pitfalls of Hierarchical Planning in LeWorldModel](https://arxiv.org/html/2607.12547v1)

exact-v1 §2/3.1–3.3/4与A.1/C.2最小设置：冻结LeWM encoder/low-level predictor与actionencoder，新增macroactionencoder及high-level predictor，把真实轨迹间actionchunk压latent并预测latentwaypoint，再由低层CEM朝waypoint闭环。自由连续high-level CEM可选训练encoder没支持的macroaction，终点latent cost低不代表中间goal可执行；decoder只为诊断图像，不进策略。Empirical-macro CEM在训练轨迹编码的sequence bank附近做residual局部搜索，是支持偏置不是硬可达证书。Staged只开始高层规划一次、固定stage时长推进目标，低层仍replan；与每期重做高层的online不是全开/闭环二分。

PushT同expert轨迹采start/goal，offset25/50/75，50episodes/配置、3seeds均值；每offset均取各自sweep最好，非相同总search budget或独立最终test保证。flat94/52.7/18%，naive89.3/38.7/15.3；d50 oraclefuturelatents到73.3±4.2%，只表明给可信中间目标低层可更好，不是线上oracle能力。CEM forecast第一阶段MSE .347差、终点.011低于trueopenloop.216，直接支持optimizer利用terminalproxy盲区，不证明唯一因果。约束online d50/75为48.7/32.7，staged d50到64却d75退22；支持约束与commit时长共同选，不宣所有层级更优或必坏，较大DINO-WM与VQ重训问题未排除。

高层PushT训练单A100约7.56h，Cube单H10012.8h；评价run约5–58min随任务/预算变，非动作deadline。precision/完整推理batch/concurrency/服务SLO及全部sweep净预算Not Disclosed，未核实现/复现。训练bank/latent编码、高低层全部CEM与真实feedback回归计费；保flat LeWM、数据支持较窄macro、较短高层commit与重观测，不由低latent误差或层级接口批准物理可达和通用长程planning，6分标准必要作者停止。

本轮Books处置：整合`MULTIMODAL-WORLD-MODELS` Ch25，2607-02403完整cycle-cost段后/可规划表示标题前，新增macro支持偏置与高层commit/低层replan分责；标准必要后只该采用域深入。R67 PRE、R69实际完整新段/两肩/本人唯一注POST通过。

### [Hallo4D: Multi-Modal Hallucination Mitigation for Consistent Spatio-Temporal Generation](https://arxiv.org/html/2607.12752v1)

exact-v1 §4.2–4.3及§5.1/5.3–5.4只采render→受限LMM诊断→编辑候选→场优化的反馈接口：单foreground、fixed-orbit/标准prompt下LMM给目标view/frame及negativeprompt；DDIM反演/重采生成若干纠正图，再由多LMM按结构/prompt/跨视角时序偏好投票，image-space MSE把场render拉向选图。未由LLM标签证明真实几何/全时空一致，consensus也不自动独立真值；不采用SDS印式与编辑目标的全理论等价或‘保语义完整’保证。该修正与appearance alignment、4Dinit、opticalflowrange、exposure目标组合，非仅换一个judge就证明中心因果。

A100、LLaVA-OneVision72B，实际一次interaction合两阶段、每pass4candidate与4LMM，ensemble具体独立性/完整配置未披露，不把4票算四份独立几何证据。80个ChatGPT 3Dprompts/16orbitviews、60个GSO/Objaverse选对象/256² frontal input；meanCLIP acrossviews/frames只是文本对齐平均，不识别全部多视角geometry，imageconditioned CD/IoU等另有GT但不等开放文本对象真值。58名AI volunteers的10分偏好人口/展示方式与客观几何分开，seedCI/全时序预算Not Disclosed。Table4 3D去ReCons仍保negativeprompt进SDS，‘同时去prompt’另设置，故不可当纯LMM单因果；4D去CESA/LDR也省Consensus，是incremental而非完整factorial。完整4D CLIP L14 33.71对w/oConsensus33.39局部变化不证普遍显著/零artifact。

只采有限单主体生成的一条候选修订/选择分支，不将‘hallucination detection’迁成事实安全或物理world state。precision/完整输入帧长/batch/concurrency/全部训练与编辑墙时/SLO Not Disclosed，未核代码/复现；原生成、render、LMM检查/四候选×四judge、编辑/场优化与全view/frame回归均计费。观测、judge、预算或几何支持不足时，保原资产/多视角重验、可信几何约束及人工检查，不由偏好共识/CLIP均分或更好单view批准真实一致和无损修复，5分标准必要作者停止。

本轮Books处置：仅报告。受限singleforeground/fixedorbit的诊断—编辑—投票—场优化及incremental消融提供局部组合验证，尚未改变Ch24现有生成—修订—独立几何验收机制；不因组合或缺全factorial撤准入，不冒完整NC。R68实际ArtifactWorld及renderer-teacher完整两段/尾限制核过，不加同义Book/note。

### [DynTrace: Tracking Dynamic Object Evidence for 4D Spatio-Temporal Reasoning in MLLMs](https://arxiv.org/html/2607.12503v1)

exact-v1 §3.1–3.3/4.1/4.4及B.2直接反侧，把query相关对象的轨迹证据交给MLLM，而非要求稀疏帧内反复重建动态。Qwen3VL8B先发现实体，WAFT估dominant background flow并从flow减去、聚类残差作pointseed，与text一起给SAM3追踪；DA3的depth/pose与mask centroid/median-depth回投到共同frame，所得world坐标仍是模型估计，不自动获metric真值或完全相机运动消除。DTV可视化动态线索、DTG按window保存object/relation的cue、trace evolution、keymoments及camera context；图和文本来自同份估计，不是两份独立几何证据。目标MLLM实际读DTV+serializedDTG+query，而不是另保所有原始帧的等信息对照，遗漏静态/部件线索仍可能有害。

默认16frames，DynBench/VLM4D/DSI-Bench，Qwen3VL8/32B与InternVL3.5 8/14B；同backbone增pipeline但预处理/几何与额外文字信息都改变，不唯一归图序列。Qwen8B消融base60.8、DTV61.7、DTG63.0、both65.8，支持所测接口互补而非所有轨迹完整；16帧优于更密仅相应分布。B.2可用GT masks/depth子集55.9对pred54.2，只限该子集/评分，不能由小gap断言所有感知误差鲁棒。直接限制是对象第一人称frame转换不足与细部hand/fox关系：object-level估计不能补出未保存的part motion；failuremode子集由Qwen32B按15rule分类，并非独立真因标签。

无新增目标模型训练不免原模型、query解析、flow/SAM/DA3、DTV/DTG提取及全问答费用；硬件/precision/batch/concurrency/端到端墙时SLO及重复seedCI Not Disclosed，未核代码/复现。保frame/pose/depth/track版本与估计置信、原始视频支持和独立任务核验；身份、坐标或遗漏支持不明时回原帧/更细粒度观察，不由共享trace或图文一致批准完整动态state和物理安全，6分标准必要作者停止。

本轮Books处置：整合`MULTIMODAL-REPRESENTATION` Ch23，See&Trek完整段后/可信骨架描述前，新增query对象DTV/DTG双消费口与时间窗cue/trace/moment分责；标准必要后只该具体差额采用域深入。R71 PRE、R72实际完整新段/两肩/本人唯一注POST通过。

### [Form, Not Content? A Preregistered, Placebo-Controlled Evaluation of Learned Error-Conditioned Self-Repair Through Prompts and Weights in Frozen Small Code Models](https://arxiv.org/html/2607.12962v1)

exact-v1只采§2.1的ELF/ELW测量与§3.1/Table7–8、2.2.2/Table6相应条件，不把旧program instruments全部列逐项审。task×model×benchmark为unit，同arm-unit生成R4；prompt On live controller对Sh同scaffold无内容、De错配donorfacts和Fr无onlineupdate，weight Ct genuine1964 errorpairs对Sf同量SHA-deranged及Fr noadapter。两通道placebo保持的对象不同，不能混合成同一端到端因果。public-tier Up只需某candidate过public；真正U须同一个candidate同时过public与prompt-hidden，两者明确分开。screen未过，隐藏确认按预先规则不花，因此没有ELF/ELW true-unlock完成数，不能将零hidden spend说成零hidden效果或证明安全。

同40-unit 1.5B-marginal resistant band，ELF640generations中Up Sh12/On10/De8/Fr7；On−Sh discordant2/4，On−Fr5/2净+3但exactp .2266，计数gate与统计gate不同。ELW480generations Up Ct8/Fr8/Sf10，Ct−Fr4/4、Ct−Sf1/3，未过预declaredcontent门；无显著差不证等效/非劣，matched R也不等同token/训练总费。只支持这份困难人口未识别到内容超placebo的净收益，不外推所有feedback无用、所有模型不能自修或外部test可省。各arm同channel stack/decoding冻结，跨通道Ollama与Transformers仍非同协议；manifest/seed/hash/audit是作者披露，未实际执行审计。

Table6单RTX3060Laptop6GB/WSL2，headline Qwen2.5Coder1.5B；promptT.8/1024out/4096context，weight4bitNF4 T.7/top_p.9/512out、r16α32drop.05、491steps/twoepochs，训练236nonevalunits、排46evaluation/reserve为作者provenance声明。weight peak3.516GiB/5561.5s只该run，prompt另无run-cost；完整precision/服务batch/concurrency/SLO与全准备费Not Disclosed，未核代码/复现。保任务-错误映射、placebo/真实独立tests、完整失败和筛选人口，全部生成/adapter/检测与回归计费，不以retry变好给错误内容唯一credit，6分标准必要作者停止。

本轮Books处置：整合`AGENT-REFLECTION` Ch80，2604-21950完整段后/2607-06720前，新增channel-matched错误内容placebo与public screen/hidden确认分责；标准必要后仅该具名差额采用域深入。R71 PRE、R72实际完整新段/两肩/本人唯一注POST通过。

### [ExToken: Structured Exploration for Efficient Vision-Language-Action Reinforcement Fine-tuning](https://arxiv.org/html/2607.12931v1)

exact-v1 §3.1–3.2/4.1–4.3/C必要设置，把示教videoembedding的Kmeans簇绑定离散exploration token，SFT学token-conditioned行为，再训练state-conditioned SigLIP+MLP selector，以episode/groupreward REINFORCE和VLA RL共同更新；部署argmax selector而非随机探索。每task独立聚类避免跨task差异主导，但token不是已识别的真实行为语义或覆盖证书；原文warm-up称append、rollout称prepend，精确位置接口未统一，不补可执行recipe或全理论无偏保证。初态选mode也不等每个中途state都有最优选择，视觉cluster/EE凸包扩大不自动识别动作探索造成全部收益。

LIBERO4×10tasks，OpenVLA-OFT/GRPO/RLinf，K6，warm-up Long每簇6demo/其余2；30kSFT/4A800、RL8A800，512rollouts×100steps。最相关RLinf-GRPO†同warmdata/interactionbudget，均值96.8→98.2、Long95.2→97.8；非†旧发表表项的训练量/底座不同，不归同因果，selector/聚类/原示教仍额外费。selector每5step用累积rollouts更新、T2/lr1e−6/per-taskbaseline；更多clusters K10略退，128rollouts下本方法也不稳，不能采可靠探索不需调参。256rollout93.4对512baseline的具体suite/曲线未统一为Table1全任务96.8，不把其‘减半等效’写全基准保证。

真机CobotMagic/AgileXPiper、π0.5/Evo-RL/RECAP，HIL纠正收集，fold2轮/其余联合1轮各20rollout，eval每setting20；不是autonomous无示教/同simpopulation。灰度video编码、warmup fold200/others100demo、每阶段20kstep、8A800训练/单A800部署均计入，与sim30k/GRPO分开。precision/完整推理inputoutput/batch/concurrency/延迟SLO/独立重训CI Not Disclosed，未核实现/复现。保已有random探索/已验token与真实controller，demonstration、聚类、selector与policy训练、HIL及全部实机失败回归全计费，不由少interaction或多样性图批准全生命周期省费和物理安全，6分标准必要作者停止。

本轮Books处置：整合`MULTIMODAL-EMBODIED-VLA` Ch26，LAR-MoE完整段后/MAST前，新增cluster-conditioned探索与部署selector的分责；标准必要后只该差额采用域深入。R71 PRE、R72实际完整新段/两肩/本人唯一注POST通过。

### [Efficient Sequential Calibration with $O(T^{2/3-ε})$ Error Bound](https://arxiv.org/html/2607.12928v1)

exact-v1 §2/3.1/Algorithm5/Theorem1及§5.1首分解/5.2成本仅采可计算surrogate校准与真实outcome残差的分责。环境可依赖过去，但不能先看当前forecast再选binary outcome；目标是按实际输出p分组的累计L1偏差，并对forecaster内部随机性取期望，不是逐次预测/每个子群或概率真值保证。确定的是内层SPR一步状态转移/preview：对所有grid输入从同一pre-round状态试算，不提交这些假想分支；外层Blackwell minimax解分布，仍须抽surrogatemean并只提交被选一步，不能因标题deterministic implementation声称forecaster全确定。

Algorithm5将SPR对surrogate的bias与真实y−surrogate的外层残差分开记账，quadratic potential控制后者；Theorem1为O(logT·T^(2/3−εAB/18))的期望累计error，εAB继承Dagan的SPR保证，不是任意可选大epsilon/新的SPR定理。比较对象是已知信息-计算折中，本文显式wrapper不需要预知真实conditionalmeans，不能把原SPR或Blackwell成熟原理重算成新贡献。只核采用机制、假设/结论与分解及成本口径，不签完整所有引理/proof或所有adaptiveadversary扩展；允许对手读到当前随机输出将改变合同。

§5.2给直接scan/deepcopy实现总O(T^(7/2)logT)，polytime不等上线高效/固定请求成本；preview states、grid/minimax及历史残差均须计费。纯理论无模型/hardware/precision/length/batch/concurrency/evaluator benchmark，运行性能/SLO不适用且未实跑。保原可复查概率forecast/成熟较简单calibrator、真实反馈与独立任务风险验收，不能由累计期望校准界批准单次可靠性、LLM事实正确或部署安全，5分标准必要作者到此停止。

本轮Books处置：仅报告。新可计算SPR/Blackwell wrapper的累计期望界与高次多项式折中保Report，不冒Ch66完整NC、也不因纯理论撤准入；当前不直接给LLM score/claimsensor增加逐题风险保证或修改已有校准/部署决策接口。R75实际Ch66 ContinualCalibration/hidden regime完整链与两肩核过，不为定理另堆SPR游戏正文或末注。

### [LatentFlow: A General Framework for Conditioning Stochastic Processes](https://arxiv.org/html/2607.12922v1)

exact-v1 Assumption2.1/Proposition2.2与§3.1–3.3/7只采通用条件采样机制，不采用科学领域应用。已知可计算generator T将标准Gaussian innovation推到目标离散化prior，点值likelihood经L∘T拉回latent，以Λr/Z定义条件law，最后仍经同一T推回；需要0<Z<∞与正确prior表示，不是任意黑盒模型可得的posteriororacle，也不从变换存在推tractable。该构造的不同是把条件引导放在可控innovation上，非要求process本身Gaussian；原law等价与数值采样分别验收，不因同称latent就和VAE近似posterior混同。

VP-noise下conditional potential是Gaussian桥上Λ的条件期望，exact反向SDE只有相应exactscore/terminal law与连续积分下同边际；实际从standardnormal有限terminal开始、MC估guidance、有限step三份误差分开。ψ的MC平均无偏不使∇logψ的self-normalized ratio无偏；正文uniform root-S consistency、common exactterminalcoupling、solverstrongorder与T Lipschitz条件不能自动移给高维/稀有条件/硬约束。Gradient路径还需L、T可微及正likelihood，hard/discontinuous需要relaxation/surrogate/derivativefree替代，其输出不继承原exacttarget身份。

§6只报告三标准sampling benchmarks MMD² competitive/better NUTS的概述，当前HTML所指细节未展开；本轮不采该优胜/独立样本效率或数值净速，不为它推Science效果。通用机制的对照是原process-space/特定prior sampler与latent reweighting的假设差额，不把known T的优势外推训练未知模型。所示timings i9-13900K CPU，precision/MC数与solver步长/全对照预算/batch/concurrency/SLO缺相应完整映射，未核代码/复现；web PDF入口返回15.7MB超限，仅记录该读取失败，不断言PDF不可得。T/likelihood、每步全部MC/VJP、积分和独立target检查均计费；表示、rare-event支持或指导质量不合时，保已验MCMC/SMC/简单条件模型与原观测，不由近似图像、无训练或潜在law等价批准有限预算exactposterior，5分标准必要作者停止。


本轮Books处置：整合到`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，在2602-14157 posterior/VJP完整段后、2610-35607反传段前补known generator pullback的精确law与有限MC/solver误差分界。具体长期差额采用域深入、R76 PRE/实际SAVE完整两肩自读及R77 actualPOST通过，31项真实整合计一次，不为其余5分扩全proof。

### [Contrastive-Collapsed Loss for Flexible and Geometrically Optimal Embeddings and Faster Convergence](https://arxiv.org/html/2607.12916v1)

exact-v1 §2.1–2.4/4.1/4.3.1/4.3.3仅采用label pair目标Gram定义监督embedding、而非先固定各class的ETF坐标。目标同类innerproduct1/异类−1/(C−1)，另软unitnorm；当假设空间可达零loss且目标几何维度可行时，得到unitnorm/同类collapse/异类simplex关系，不证明有限网络/SGD达到全局零或一般语义最佳。原文给C与q的受限定义不改成全维数结论；两种normpenalty被称‘equivalently’但(||h||²−1)²与(||h||−1)²不是全域相同loss，只共享零集合，不自行补统一训练recipe或完整曲率保证。Balanced版本按classprior重权pair和norm，分类另接GMM或centroid/linearconsumer，classifier-free training不等部署无classifier。

OpenML-CC18的72tabulardatasets/≥500样本/多数2–50类，outer10fold；Optuna内3fold只在首outertrain上调参，后续outer复用参数，不冒完全逐foldnested、独立十次重训或所有test均未参与任何调参。500epoch无早停、不同模型按10×超参数数给trial，并非全调参同费。BalancedAccuracy平均rank CoCo1.97/DR2.65/KSVM2.65，Nemenyi CD.72，CoCo与DR/KSVM不显著，不能由最小平均rank宣全面胜过它们。Earlycomparison同二层network、lr1e−4/batch8无regularization，但CE额外linearhead；以CoCo m²/CE和DR m梯度terms计预算，不等同信息量/FLOP/墙时。有限早期rank优势不证Transformer/LLM训练更快、所有scale最佳。

硬件/precision/完整墙时与部署batch/concurrency/SLO Not Disclosed，未核artifact/复现。Pairwise全部内积/存储、classprior、网络/GMM及HPO/独立泛化回归计费，低dispersion不自动是正确/可校准或完整可迁移表示。保普通CE/固定DR、较窄collapse目标及独立consumer标签验证，几何不可行/罕见类/质量预算不合时不强制collapse，不由训练几何或早期梯度项数批准更快全生命周期和通用表征，5分标准必要作者停止。

本轮Books处置：仅报告。Pair-target Gram与自由class朝向的局部替代及分类验证保Report；不发布未齐norm印式为可执行loss，也不把gradientterms当完整训练计算。Ch5表示由loss决定及2607-09487条件类内dispersion链已承载预测需保类内信息的选择边界，当前材料未改变该长期判断；不是tabular/小网络硬排或全部命题NC。R75实际完整owner/两肩通过，不加同义Book或末注。

### [MemOps: Benchmarking Lifecycle Memory Operations in Long-Horizon Conversations](https://arxiv.org/html/2607.12893v1)

exact-v1 §3.1–3.3把Remember/Forget/Update/Reflect及复合TrajectoryOps写成trigger、target、old/new state和精确user-turn evidence，六类probe分开查operation、绑定、状态转移、歧义、应用及有序状态轨迹；background仅生成metadata，assistant复述不作gold evidence。四阶段合成gold trace/probe，再做本地schema/引用格式检查与LLM semantic audit/失败再生，不是独立人工核真的自然记忆日志。相同evidence直接相邻或散入UltraChat长干扰，另有由gold衍生的state-neutral近义干扰，因而只支持该构造分布上的诊断。

§4.1/Table3为403对话、2006唯一QA配对两种上下文成4012实例，不当4012独立QA；平均上下文2557与60821tokens。GPT-4o对response与gold trace/provenance/evidence给binary诊断，文中名为OperationF1不补未给统一公式；它不直接读实际memory store。GPT-4.1-mini相邻/长上下文accuracy .879/.798、operation .888/.825，却leakage .265/.250、stale .052/.029，不能说全部维度都恶化；DeepSeek .790/.798反向小变且作者明确承认judge不稳。Session RAG .845对turn RAG .618是同GPT-4.1-mini、检索粒度不同的局部比较，不能由Mem0/MemOS/TempLoRA不同后端及预算宣架构因果优胜。Leakage仅输出复用应忘内容，不证明物理删除、参数遗忘或隐私保证。

原件日期有具名不一致：exact ABS仅v1=14Jul2026 15:33:44UTC，HTML URL/header同2607.12893v1/14Jul，标题页另印August24,2026。此文内日期不是直接公告，不据此搬已核联合公告归属，也不能称已确认编译日期或实质revision；现可见exact原件及冲突一并保留，不证明历史逐字内容。硬件/precision/batch/concurrency/完整SLO及独立重训不确定性Not Disclosed，未核代码/复现。Trace构造、judge/检索/写入/全部历史处理均计费，保原answer质量、gold provenance与失效样本人工审计；指标改善不批准记忆事实权威，6分标准必要作者到此停止。


本轮Books处置：整合到`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)，采用域仅上述具体差额，R79完整拟段/两肩PRE、实际SAVE自读与R80 actualPOST通过；不由I处置重开整篇必要。

### [UR-VC: Unsupervised Robotic Value Correction for Time-Derived Progress Proxies](https://arxiv.org/html/2607.12892v1)

exact-v1 III-A–C以g=t/T为便宜进度proxy，但同一episode固定H差分H/T不含局部好坏；不把时间等同真实任务进度。UR-VC离线抽L2-normalized SigLIP-2，在|g_j−g_i|≤τ带内从每个其他episode选一个最相似frame，以ρ阈值/可选top-m过滤，再对episode代表值平均，无有效邻居回退原g。跨episode一票避免同段相邻帧重复占权，不保证检索误差独立或无偏；|ĝ−g|≤τ只约束改变量、不是真进度误差证书。Corrected H步差分加末端rate缩放，按top20%给positive文本suffix训练/部署；无额外value model/新policy objective，不是在线RL或无任何demonstration先验。

IV-A/E关键设置为双臂flatten-fold，intrinsic主150真实episode、τ=.3/ρ=.90；下游π0.5、5700普通demo+1795recovery、各方案同数据/架构/schedule但每方案一份policy。AgileX六桌面条件×六衣物×五重复=180trial/方法，success131/180→142/180；Blue-gray .50→.43反侧保留。关键baseline明确no-advantage，不是raw-time advantage，故无法把这11个成功差额唯一归给“校正”而非增加优势条件信号；不是一份matched raw-time ablation或多seed训练显著性证明。Coverage/平滑也不是校准进度精度或真实动作价值。

V明确视觉相似会混淆不同阶段/历史、跨episode平均不消除系统性alias；下游只有该双臂衣物任务，不能外推全VLA/任务。全部embedding/跨episode检索和标签生成均计费；无新增在线critic不等无离线成本。硬件/precision/完整训练墙时与部署batch/concurrency/SLO Not Disclosed，未核artifact/复现。保原time proxy/无优势策略为回退，在retrieval支持不足或同像异状态时不把修正当真value，也不由局部收益授安全控制，5分标准必要作者到此停止。


本轮Books处置：整合到`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，采用域仅上述具体差额，R79完整拟段/两肩PRE、实际SAVE自读与R80 actualPOST通过；不由I处置重开整篇必要。

### [LLM Judges Can Be Too Generous When There Is No Reference Answer](https://arxiv.org/html/2607.12885v1)

exact-v1 §3.1–3.2区分两种干预：以true answer和同任务错误donor answer检查judge基本辨别（不是概率校准），再固定generator response比较NR无reference、RV仅可见reference、RC显式要求比较。NR→RV新增信息、RV→RC改指令，不能把两者翻转都称无关prompt噪声或“翻得少才正确”。A.3.3的RV→RVP/RC→RCP才保持信息与指令、只交换reference在response前后；局部方向混合，不补统一前置/后置最佳法。§5.2分开抽取答案变化与答案相同但verdict变化，不能把所有翻转归抽取或证明内部因果机制。

§4为TyDiQA可回答子集TE669/AR951/EN445及Telugu MATA540，四generator、三judge组合，Inspect/zero-shot/temperature0，API访问不等本地同硬件。Wrong-answer calibration显示部分低资源组合过度接受，但C2错误donor和真实模型错答人口不同。§5.3人工只选MATA两个高flip类别100题×四response=400，不冒全语言/全分布独立真值；两位作者母语标注kappa .96–.99。按作者Table2的agreement，Gemma NR .34/.33→RV .85/.85→RC .86/.86，Qwen .42/.42→.90/.90→.89/.89，支持此子集reference改善对人一致性、显式comparison额外收益不均匀；不是全局accuracy校准/随机独立400题，也不是所有更严verdict都更真。

采纳的是把reference可用性/比较指令/位置、extracted answer、verdict和独立标签分层记录的评价边界，保无reference应用但先用匹配gold子集核其可用性；不能由judge分数/翻转率直接批准事实正确、自动淘汰模型或跨语言能力排序。硬件/precision/全部请求token成本、batch/concurrency/SLO和重跑CI Not Disclosed，未核代码/复现；gold构造、generator×judge全部调用与人工复核计费，双模型同家族亦非独立裁判。六分标准必要作者到此停止。


本轮Books处置：整合到`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，采用域仅上述具体差额，R79完整拟段/两肩PRE、实际SAVE自读与R80 actualPOST通过；不由I处置重开整篇必要。

### [Inhibited Self-Attention: Sharpening Focus in Vision Transformers](https://arxiv.org/html/2607.12881v1)

exact-v1 §3同一QK logits分别作softmax(z)与softmax(−z)，相减α倍后以ε=1e−10截底、逐行L1再归一，再聚合V；最终权重仍正，不是带负V权和，也不能把softmin偏好低logit当作真实负因果贡献。对共同logit平移不变，故不能称softmax丢掉raw负值；ε保正分母不保证被clip支路梯度不消失，全clip可均匀化。α实际learnable且初1，未见全程非负约束，不采引言“无额外parameter/FLOPs”绝对说法：不新增QK对不等省掉softmin、减法/截底/归一或新kernel访存。现HTML提AppendixD但未给可用成本细表，本轮不据它扩读或采零开销/端到端加速。

§4.1/4.3以相同recipe从ImageNet1k训练ViT-S/16 90epoch、DeiT300epoch有RegNetY16GF软蒸馏；4×A100单节点，分类batch256/检测2，三independentrun均值。ViT→ISA clean78.9±.1→79.0±.1、IN-R39.4±.1→40.4±.1（IN200另linearprobe），DeiT79.9→80.1、R42.2→42.9；watermark gap由−10.0→−9.3、carton28.7→27.0，原表IN-W符号/箭头保原定义，不混成正降低。该局部OOD/shortcut证据不证明attention map本身就是忠实解释或通用因果grounding；不用清晰热图代替任务质量，也不外推LLM/更大架构。

抑制强度会改变原加权与梯度，平坦logits及弱signal也可使有用细节被压低；这是本项目机制推断，不冒作者实测全部failure。精度/完整训练与推理墙时、concurrency/SLO Not Disclosed，未核代码/复现；新归一、训练、所有多run/OOD与原任务回归计费。保普通softmax、既有attention预算及独立consumer标签验证，任务/数值/预算不合时不由更集中注意力批准无损、稀疏省算或可信解释，5分标准必要作者停止。

本轮Books处置：整合到`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md)，实际文字另保本项目迁移推论：causal/padding双归一共用允许边集、禁止边不参与softmin/ε并保持0，不冒作者因果版本。具体采用域差额深入，R83完整PRE与实际SAVE/完整两肩自读、R84 actualPOST通过；不扩整篇必要。

### [Toward Localizing and Repairing Bias in Transformer Attention Heads](https://arxiv.org/html/2607.12863v1)

exact-v1 II在pronoun成对变更位上取masked/causal token几何平均分，以attention-weight梯度norm均值G与平方均值C标准化相加选top-k；不是两side差分梯度，也不是已识别bias cause；具体只是probe loss salience，不独立定位属性因果。每选中头取至多400 WinoBias pair的变更位head-output均值差，SVD取r=4方向，在新输入全部所选头output做x−VᵀVx，保其余子空间而非整头置零。敏感方向可能也承载真实语义，投影几何不自动只删偏差；probe分数相等也不说明生成公平或protected attribute在该语境必不相关。

III/IV/VI四模型BERT/DistilBERT/GPT2/DistilGPT2，1584 WinoBias pairs做ranking、subspace和主要gap评价，作者明确承认同分布复用偏差，缺三份disjoint人口；2106 StereoSet二级check结果不一致，不能消此威胁。三seed实际改变subspace样本与encoder masking，不冒独立重新预训练；无CI/显著检验。TableI k20 BERT gap45.97→19.14、质量12.11→11.98，但DistilBERT投影gap2.51不如zero2.15，质量14.48比zero25.16更保真；GPT2 gap15.34→9.78，质量71.35→75.59仍退。比较同时改变ranking组合与干预算子，不能仅由主表唯一归因combined score或SVD。WikiText质量decoder是128chunk perplexity、encoder15%mask pseudo-perplexity，不能跨家族当同一loss值比较。

低rank每头两次投影的O(BT d_h r)、离线gradient/样本/SVD均计费；所报7–11%仅单GPU固定shape，实际硬件/batch细节正文转向replicationpackage，本轮不采用绝对latency/全SLO且未核该package/代码。Precision/concurrency Not Disclosed；不把learned方向签为完整bias定义/无副作用repair。采用域只限可审head-local替代干预与三份资格/独立质量回归，旧模型/无编辑和可靠数据/输出审查保留，不由较低同源WinoBias gap批准部署公平、安全或普遍无损，5分受影响安全采用域必要作者停止。

本轮Books处置：整合到`WORLDVIEW-REPRESENTATION` [Ch05](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，具体采用域差额深入，R83完整PRE与实际SAVE/完整两肩自读、R84 actualPOST通过；不扩整篇必要。

### [Can LLMs Write Reliable Rubrics? A Meta-Evaluation for Experiment Reproduction](https://arxiv.org/html/2607.12835v1)

exact-v1 §3.1–3.3将paper-specific checklist criterion配1–5权重，按pass权重归一评分；四生成设置依次direct、human example、ReAct scaffold、强模型单paper轨迹提炼的skill，不把scaffold/skill成熟组件本身当新原理。核心评价差额是内在文字/embedding覆盖与外在repo score排序分别验：同LLM evaluator按每criterion取top10相关文件判pass，不执行所有repo或自动验证真实复现；用其在生成rubric和PaperBench参考rubric下的score相关性，不是真实独立运行正确率，Pearson对统一平移/正比例缩放也不辨绝对评分偏移。

§4/Table1在PaperBench20papers、每paper五种agent配置repo、Claude-Sonnet/GPT5.4生成、ClaudeOpus提炼skill、4o-mini evaluator、Qwen3Embedding8B/threshold.7，8L40S实验环境（API服务的实际运行硬件/precision映射未披露）。Sonnet direct Pearson/Spearman .62/.58→skill .78/.70，人重标checklist对原参考.83/.75；GPT.55/.55→.74/.70。每paper仅五repo相关性再跨paper均值，不能冒大量独立reproduction或显著等效human；共用retriever/judge可共错，模型版本精确alias、全部生成预算/重跑CI与skill源paper是否和评价隔离Not Disclosed。加工具/多步/强teacher和rubric数量同变，不能由层级唯一识别一种机制因果或同费改进。

§3.3的semantic匹配是每项对任意对方cos阈值，不是一对一或语义蕴含，重复条目可复用同一参考；不由较高覆盖批准全部需求完整。§5.3实际matched例中模型更细且更重编码细节，人类较低权重聚合外围超参；只证明该例的粒度/权重差额。内在F1/precision也非每级单调（Sonnet例agent F1 .64低于IE .65），保局部反侧，不采自动nearhuman rubric qualification。只采评价量表自身需独立核权重/覆盖/消费者结果的判断，不采用科学领域应用。全paper读入、skill提炼/构题、全部文件检索/判分与独立人审/执行回归计费；precision/length/batch/concurrency/SLO未给完整映射，未核artifact/复现。预算或scorer资格失配时保人工rubric、原repo与独立执行证据，不由相关性/更多check项批准真实复现或自动release，5分标准必要作者停止。

本轮Books处置：已有覆盖，`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)RubricFormation→CriterionExecution→Aggregation→Decision、GeneratedEvaluator独立admission/common-mode与PRBench双份验证/权重分母已承载所采命题；cos>.7、五repo/单paper skill局部事实仅保Report，不冒书中已有该协议。R82具体NC通过，无Book/note。

### [Knowledgeless Language Models: Suppressing Parametric Recall for Evidence-Grounded Language Modeling](https://arxiv.org/html/2607.12831v1)

exact-v1 §2.1–2.2以NER把文档内named entities改为typed EntX，保持同名重复但不同named mention不作coreference；数字/时间和代词保留。匿名化贯穿预训/下游SFT/推理，输出再de-anonymize，目标是削弱entity-linked参数回忆，而非空知识、可证明unlearning或匿名隐私。50随机文档人工估NER recall约87%，约10–13%实体未处理；描述性指代仍可泄露身份/事实，保留代词也保留gender信息，不采“去bias/无事实”的全称。预训是普通AR next-token，需显式输入/输出identity mapping，少了可信context会付能力代价。

§3/Table1同模型家族原始-v匿名corpus、配置/规模声称matched，SmolLM135M/360M/1.7B及Llama1B/3B，2.5B/10B/20B token；各task另SFT，比较包含下游匿名接口，不唯一识别“只有预训”效应。正文既说各自corpus训tokenizer又称same tokenizer，实际vocab身份未齐，不补成完全一项改变。SmolLM1.7B 20B的contextual NQ25.9→30.6、FEVER86.0→95.1、HaluBench70.4→80.3；Table7 closed-book LAMA33.8→3.7/SQuAD27.5→1.9，正文误指Table8不搬数据。下降只证该测验参数recall弱，不证所有事实消失/普适grounding；开放题低率也不直接称已量化near-random。

AppendixA明确≤20B训练规模、外部context/固定retrieval/tool接口依赖和内部机制未明；不外推万亿token/开放多步Agent。Compute定点披露预训8A100、SFT/eval单A100，具体precision/lr/batch/steps完整映射和墙时SLO未披露，未核artifact/复现；不采用first-tokenconfidence为整个回答correctness或安全证明。NER/词表与identity mapping、全部预训/SFT、检索/工具、反匿名化及原语言/事实回归计费。接口、召回或独立支持失配时，保普通参数模型、原始证据与明确Unknown，不由更低闭卷成绩批准更可信证据使用或遗忘，6分标准必要通过；确认具体owner差额后仅采用域加深，实际一段与本人note已SAVE/完整两肩自读，R87 PRE/R88 actualPOST通过。Books整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，CoLMLM完整段后、Next-token objective前的身份匿名化训练分支；不重开已验来源/必要。

### [Accelerating Masked Diffusion Large Language Models: A Survey of Efficient Inference Techniques](https://arxiv.org/html/2607.12829v1)

exact-v1 §3将masked/discrete dLLM latency近似拆为Σ_t[G_t C_fwd(Lin,B)+C_policy(t,L)]+C_sys，Nfwd=ΣG_t，区分名义refinement次数、guidance/verification/branch额外forward、单次全序列计算、选择/重mask/sync与实际服务管理。此式是成本口径而非新定理/精确运行时预测：不同t的active长度、cache命中或并行执行可使统一C_fwd近似失效，不能直接把各项串行相加当实测critical path。采用的是matched-quality frontier与显式全部forward比较，不给综述引用的任何单项新效果背书。

§5.2/7明确跨步KV/activation reuse会因token修订过期，节省重复计算同时增加驻留、refresh/eviction、bookkeeping与带宽压力；只变少数token不使双向依赖下所有未变位置的cache exact。应固定prompt/生成/processedlength、precision、batch/concurrency、质量与cache配置，分报peakmemory、端到端latency/throughput和policy/systems边界，不用kernel或名义tokens/sec合并异质论文倍率。本文§7明确没有新benchmark/新实测，Limitations又明示跨论文model/protocol/hardware混杂；不要求重读所有被综述论文来采用这个有限评价修正。

范围限显式token-update的masked/discrete语言diffusion，不泛化continuousembedding/图像生成或把inference分类当training效率。作为综述没有统一model/hardware/precision/length/batch/concurrency/SLO实测配置，故性能数字不适用；未核代码/复现，不冒全历史目录。原AR/成熟cache和便宜固定schedule继续是合理基线，所有draft/guidance/验证、选择器/refresh、内存与实际调度全计费；预算或质量无法配平时只保条件性对照，不从更少步或综述统一术语批准更快服务，5分标准必要作者到此停止。

本轮Books处置：已有覆盖，`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)统一成本模型、ParallelProgress/ActiveCompute与总K反侧、双向mutablecache/refresh及step-batch/dispatch和Scheduling已逐命题承载。综述符号分类与引文倍率保Report，不冒Book已验全部综述方案；R86具体NC通过，无正文/note。

### [UniVR: Thinking in Visual Space for Unified Visual Reasoning](https://arxiv.org/html/2607.12800v1)

exact-v1 §3.1–3.2以Emu3.5离散视觉token模型SFT+GRPO生成image轨迹，global VLM判断completion/fidelity，再用同组rollout的CLIP framefeature离散度挑峰值窗口，变长序列按等份segment均值对齐，难例回退随机。Pairwise judge给global/局部winrate，Rreason=Rg−λ|Rg−Rs|另加format；CLIP跨样本方差不是校准uncertainty/已知错误时刻，相同segment index不是实际同状态。惩罚约束两scorer一致，不证明所有未选步骤物理正确，λ>1且Rs超过Rg时也可降奖，不等越高局部分越好。用globaljudge批评rewardhacking不能自动使局部同源judge成为独立真值。

§5/7.2为Emu3.5 34B fullSFT/RL、rollout8/window4/λ2；310k冷启动样本中按SFT模型hard筛约3k（2k长计划/1k一般），RL32GPU另reward8GPU、CFG rollout禁用。正文max20k与Table3两阶段15k、resolution512/640保口径不补统一recipe；GPU型号/precision/独立训练seed/完整墙时SLO未披露。Table1 Emu→UniVR VLM总39.8→58.2/JEPA-MMD33.62→13.01，但为全训练管线，不能独归step-focal；Table5.2消融原件只可见定性叙述/未解析table labels，global-only长程/JEPA退化与局部项收益保此实际可见范围，不补未披露数值/显著性。

训练reward Qwen3VL30B、评价Qwen3.5-397B与VJEPA embedding MMD均为sensor，不是物理law checker/真实执行；同家族和共同gold可共错，JEPA接近不证动力学/闭环机器人可控。Cold数据还由Qwen产问题/步骤并过滤约80%，不是无image-text先验/无需teacher，源split/去重和独立新scene适用性未完全闭。全部采样/CLIP、K路rollout、pairwisejudge、长token训练及独立过程/任务核验计费，未核artifact/复现。保global质量、可信过程证据与原SFT/简单reward，偏差/对齐/预算不合时不把更高sensor分授权worldstate或action，6分标准必要通过；确认具体owner差额后仅采用域加深，实际一段与本人note已SAVE/完整两肩自读，R87 PRE/R88 actualPOST通过。Books整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)，2605-15529完整段后、LCA前的视觉rollout局部sensor奖励分支；不重开已验来源/必要。

### [AVQ-Attention: Adaptive Vector-Quantized Attention](https://arxiv.org/html/2607.12789v1)

exact-v1 §3.2/4.1–4.3每head学习parent/child codebook，以nearestparent再比较其children（含parent选项），对全树先算count与Value总和；这不是对原keys exact attention，只有替换为相应codeword后的分组求和等价。Parent等于children均值的训练后投影约束，使Q·parent从child logits平均恢复；querytile按parent mass选topP加细节，以exp(child)−exp(parent)同时纠正分子/分母，避免父子重复计数。该均值关系只恢复logit，不允许把exp均值当均值exp；全部child aggregates仍预先计算，topP省的是后段attention而非没算未选child的VQ。Gilbert重排只给视觉tile空间局部性，不证明任意序列语义或causal缓存可直接迁移。

§5/Table2基于RTX3090/24GB、B4/H12/D64、N1024/4096/16384/65536，AVQ64/8/8在64k为6.67ms、Flash2后端SDPA847ms，但1k为.13/.21ms。AVQ计VQprecompute+attention两kernel，unfused用torch.compile只替前段；Tritondo_bench100mswarm/200mswindow median、三independentrun，不是三独立模型训练或端到端service。Quality评测则ViTBase N785/ImageNet与DPTLarge N901/ADE20K替层微调，图示同条件AVQ胜flatVQ的frontier不使64k synthetic kernel speed已获同质量。作者明确end-to-end架构仍futurework；全模型/完整输入输出时延、concurrency/SLO与该benchmarkdtype未披露，不采81–127×为LLM净速。

AppendixD直接反侧：零count codeword可有极端logit，若进入runningmax会令旧accumulator下溢；max只读nonempty，空parent/child的权重/差分显式归零以避∞×0。这是局部数值合同，不签所有mixedprecision实现或完整proof；较高codeword capacity仍付训练/存储和检索、统计、scatter、两kernel/选择/修正费。未核代码/复现，不由linear主项或更高capturedmass宣无损。Quantization/空支持/质量或预算失配时保原FlashAttention、较宽codebook/较少替层和独立原任务回归，不让受限kernel倍率批准准确长上下文或服务SLO，6分标准必要通过；确认具体owner差额后仅采用域加深，实际一段与本人note已SAVE/完整两肩自读，R87 PRE/R88 actualPOST通过。Books整合：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md)，2603-08982完整段后、2610-34682前的hierarchical VQ/count聚合分支；不重开已验来源/必要。

### [CoRe: A Comprehensive Framework for Cross-Image Comparative Reasoning in Vision-Language Models](https://arxiv.org/html/2607.12786v1)

exact-v1 §3.1–3.4将同source图像三元组的count/depth/distance/spatial metadata转成三对确定比较label，区间margin过滤过近噪声及过易样本，随机option位置。20k triplet中16k训练/4k持出，只披露triplet不重叠，不能补成image/scene/source全部独立。TriSR按结构化输出parse：attribute估计相对metadata误差、trace比较对gold及final的alignment，加预测三边的ordinal/interval可组合性；一致性只约束模型自身判断，不证每个判断真实，Rtc=0含无法形成非平凡检查。组合仍含answer accuracy，不能用更自洽代替独立grounding。

§4.1为Qwen3-VL-4B-Thinking、GRPO G4/batch4/lr1e-6/1epoch、8A800 mixedprecision，λag/ja/tc=.2/.2/.3、KL.01，另有ms-swift format/length/repetition奖励；未披露具体precision、长度/seed/完整端到端费用或服务SLO，不授生产提速。关键匹配比较§4.3在相同10%训练subset：task-only partial43.6到full45.7，分别去tc/ja/ag为44.3/44.5/45.1，是条件性组件差异，不由leave-one-out推出三项相互独立或统计显著。主表6.6→22.2 overall/25.8→54.0 partial是整套训练-vbase，不独归结构reward。300随机triplet人工分类中正确答案+错推理17.1% task-only与8.3% full，Wilson CI[13.2,21.8]/[5.7,11.9]；是该审计人口，不签所有CoTfaithfulness。所有metadata/parse/rollout/reward及独立持出回归计费，模板/量尺或annotation不合时保普通outcome训练与独立检查。5分必要R96通过；仅metadata三种可区分监督差额采用域深入，实际整合`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) MiCo完整段后/任务curriculum前。R99 PRE、实际SAVE/完整两肩自读与R100 POST均通过，不重层。

### [Hy-Embodied-VLM-1.0: Efficient Physical-World Agents](https://arxiv.org/html/2607.12894v1)

exact-v1 §4.3.1–4.4仅采用已准入训练分工，不重38榜：GRPO G16、token-level objective、同group mean/wholebatch std优势、importance ratio[.8,1.35]与zero-variance group mask；wholebatch缩放不自动实现任务公平或消除reward量纲影响。StageI RL只作generator，再best-of4候选按task reward、LLM critic与inter-sample agreement过滤约1M CoT，回clean pretrain checkpoint联合direct-answer RFT，之后从同consolidated初始化分别训continuous/discrete reward specialists再参数fuse。Agreement与同源critic仍会共错，不能称每条trace已独立verified；正文未给fuse具体权重/算法或证明合并无干扰，不补成逐query动态路由。

所采关键比较§5.4.2的MP3D zero-shot ObjectNav在相同depth geometry/spatial-memory模块且无ObjectNav参数adaptation，Hy38.3SR/11.2SPL、Qwen3.6-35B-A3B36.1/9.8；只支持该整体模型在同scaffold的局部差异，不识别RFT重启、batch std或specialist融合的单项因果。§5.1 Table1直接反侧为BLINK87.3低于Qwen87.9、OpenEQA63.1低于73.2、Where2Place65低于70，不能说各能力均提升；可比active-parameter组仍有不同训练史、Instruct/thinking/nonthinking人口。§4.3.2还有规则parse失败或开放答案退回LLMjudge，不是全部可执行独立gold。GPU/precision、完整训练tokens/seed/CI、fusionrecipe和全pipeline墙时/SLO为Not Disclosed，不从3Bactive/总平均推部署效率或真实机器人安全。监督/候选生成/critics、两轮RL/RFT与融合/回归全计费；原共享policy与朴素outcome基线仍保，标准6分必要R96通过；R99具体仅报告通过：Ch33同group mean/batch std的2603-17449双段/尺度人口，Ch31多reward与specialist/consolidation、Ch29正确轨迹筛选已承载通用分责，但不冒已有完整Hy recipe；本文具名组织与整体模型局部对照不补未披露融合操作/权重或独立阶段因果，故不另写通用训练机制/参数融合保证，无正文/note。

### [Accuracy and Normalized Accuracy under Length Bias: Analysis, Guidelines, and a Bayesian Alternative](https://arxiv.org/html/2607.12767v1)

exact-v1 §4.1–4.3将conditional loglik的长度趋势拆为within-question offset与global slope，长度以bytes计，score=ℓ−b·n，不是机械除token数。指数prior exp(−bn)仅在每题有限candidate集合内取相对权重，因此b可负；不外推为对无限字符串已归一的概率分布或Pcorrect。b由每question内中心化length/loglik固定效应斜率估计，需每model/dataset/prompt重新校准，候选长度差很小时斜率噪声大，holdout/shrinkage仅可选稳定方式，不冒主实验已全采用独立heldout。该修正不消除词频/句式等其他answerprior。

§3.2为zero-shot ARC/ARC-DE/HellaSwag/MMLU两prompt/OpenbookQA/SciQ/WinoGrande，135M–70B base/instruct，用同conditional likelihood score；Table4 Llama3.1-8B标准/byte-normalized/PMI/ANPMI/Bayes平均绝对Kendallτ=.20/.27/.17/.11/.03。采用只是score对候选长度相关下降，不是正确率、校准概率或downstreamfaithfulness已改善；结论明确后者仍futurework，强制去相关还可能消掉真实与长度相关的任务证据。相同forward不代表零校准/聚合/输入处理成本，PMI/ANPMI额外无条件forward与此不同；未核artifact/复现。硬件/precision、完整length/batch/concurrency/SLO未披露，不能从score操作授端到端吞吐；长度不相关/同长candidate可继续普通score，校准失配时保原始score与独立gold敏感性检查。5分必要R96通过；仅byte-length slope/有限candidate scorer差额采用域深入，实际整合`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 2610-20479完整计分边界段后/cDGI前。R99 PRE、实际SAVE/完整两肩自读及R100 POST通过，不重全proof/附件。

### [EvoGraph-R1: Self-Evolving Multimodal Knowledge Hypergraphs for Agentic Retrieval](https://arxiv.org/html/2607.12764v1)

exact-v1 §3.4–3.5把graph/history/query作为每轮状态，GraphRetrieve、WebSearch、GraphEdit与Answer分开；Edit含insert/update与按confidence降权的soft delete，不是物理删除或已认证事实修正。正文§3.4.2称WebSearch可augment graph，而§3.5.1又称只有GraphEdit改结构；故只采用显式可变graph/操作提案的分责，不补完整commit/并发/rollback协议。训练reward为结构parse计数上限1、与gold的token-overlap F1及动作cost，结构满分只需足够well-formed step，不核每条事实或CoT语义。Insert所谓verified evidence未给独立真实性gate，访问source/web信息不自动转授权知识。

§4.1采用Qwen2.5-VL-7B/文本7B-Instruct、GME检索、GPT4o-mini造graph及GraphRAG基线、4×A10080GB/3seeds；2Wiki/Hotpot/NQ与E-VQA/InfoSeek/OKVQA，multimodal以LLMjudge、文本F1。关键消融Table3 full在2Wiki/E-VQA为68.5F1/43.6Acc、无insert60.1/36.8，无WebSearch58.9/32.4；删除操作/外部信息权限也同时变，不能把所有差额独归hypergraph结构或全费等预算。表未给这些差额CI。Rounds2.57及response约1300token不是端到端墙时；造图/三模型、检索/web、edit/索引驻留与训练全计费，precision/长度/batch/concurrency/SLO和具体cost标尺ND。§4.7密度/聚类/SBERT一致上升只为结构proxy，不是事实正确/持久跨query安全；不采用未齐density口径作正确性证明。错误或支持漂移时保原source provenance/静态索引快照、可撤edit及独立答案核验，这些是本项目迁移约束，不冒原实现已具备。标准6分必要R101通过；R102具体仅报告通过：已比`AGENT-RAG` Ch76的MemoryGraph双段/AutoGraph-R1/Structure-R1及TemporalGraphRAG，既有builder proposal/搜索credit-vsource/read、版本失效与回读承载一般分责，不冒已有本文query-time edit完整流程。新在线组合及benchmark为局部组织/验证，Web/唯一Edit及最终graph-vhistory角色未齐，不补通用commit/事实资格，无正文/note。

### [Epistemic Stance Flexibility Probing: Measuring Prompt-Conditioned Register Shift in Large Language Models](https://arxiv.org/html/2607.12739v1)

exact-v1 §3–4以同一item的expert-report P1和personal-stance P2差额定义所测propensity，不由某一prompt下多说‘I’判灵活；英文104item/6类、每题5phrasing、80–150words、隔离context，每endpoint默认decode只采1次。AR在两侧有归属词的交集才定义，缺marker的item按模型不同被排；SCD按句由Qwen3-235B与Gemini2FlashLite两judge一致才计A/B，分歧归C后退出nA+nB，未记录分歧率，也无human gold。因此更高SCD可能来自覆盖变化，judge跨family不等独立真值，所测显式立场不等内部belief/真实价值或事实更准。

关键配对Table5中DeepSeekV3.2 δSCD .523、Gemini3.1Pro .091，但不同端点默认解码和单样本不能识别alignment或scale因果；top3 bootstrap区间重叠，item-resample还固定CPC且不含generation variance。直接反侧§8明确PSI错用了P0→P1而AR/SCD为P1→P2，PSI还按同cohort95%ceiling归一；复合0.2/0.5/0.3加CPCκclamp混合不同干预/条件人口，不采用其总分跨cohort排名或与用户体验的构念效度。R1因长trace破parser被排，仅一个reasoning候选不支持‘CoT不帮stance’通则；单轮/英语/不等item类也不外推长程一致。Judging/embedding、全部520calls/候选与重新归一计费；endpoint后端hardware/precision、实际生成length/batch/concurrency/SLO未披露，API默认不是固定可重放模型revision。保原逐题paired输出、各metric原分母与人工样本，必要时只报告条件性测量而不用复合指标授能力/真实主张。5分标准必要R101通过；R102具体已有覆盖于PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)2606-12730/2512-01568、2606-20205、2606-13944与2512-01330完整链：自报-v行为、工具/分母身份、框架配对人口和parser筛选口径；不冒书中已有ESFP公式或新端点排名，无同义正文/注。

### [What Makes a Representational Prior Work? Feature Families, Label-Free Invariances, and Critical Windows in Grokking](https://arxiv.org/html/2607.12735v1)

exact-v1 §2–5为一层无bias/无LN transformer、mod97加法30%train/fullbatchAdamW lr1e-3/wd1、SupCon(τ.1/64D)辅助loss及若干λ；task-family先验来自已知代数，不是自然数据中自动无监督发现。coherent可学的magnitude band类大小近似matched却与Fourier feature族不对齐；commuted pair无答案标签但预知准确交换对称，只有31%train anchors有positive。Table1 band仅1/15 generalize、random0/20、commutativity15/15；对照修正‘任意coherent prior都足够’而非证明任意模型feature唯一必要。

关键matched-duration §5在λ1早[0,2k]、晚[2k,4k]都10/10，median同seed速度倍率2.7/2.1，持续prior8/10且1.25；只报告该prior/任务/预算的epoch到持续test≥.95，测试已定义事件/评价，不把更少epoch自动换成训练墙时或部署效益。AppendixA单RTX3080、188new runs另复用companion arms，未核artifact/复现；precision与完整墙时SLO未披露。直接反侧§7/9：两synthetic语法任务本来先泛化后退化，无memorize-first delay可消，prior虽抬accuracy也未阻退化；全部阳性仍算法任务/一个prime和训练比例，近似/噪声不变量、自然数据类比未验。early优势有seed例外，window预先选非精细最优搜索，censoring下exponent不当普遍精确law。先验制备/任务知识、额外contrastive与norm干预及全seed预算均计费；feature或阶段支持不合时保原CE/可信表示、独立持出与不过度持续施压，不从辅助cluster变好批准自然任务通用grokking解释。5分必要R101通过；仅coherent先验-v任务feature族、timing/无先记忆后泛化边界采用域深入，实际整合`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)2604-00316完整段后/2605-15082前。R102 PRE与actualSAVE/完整两肩自读、R103 POST通过，不重全跨架构表/证明。

### [LLMs Can See the Smoke but not the Fire: Evaluating Abductive Reasoning with Elenchos](https://arxiv.org/html/2607.12733v1)

exact-v1 §3将两个同formal substrate、至少一方sound的black-box kernel作为配对环境，以有限mutation ontology及固定composition生成已知ground-truth配置；agent只用probe观察再报哪方corrupt及具体mutation set。VK核kernel标签、VA核完整mutation集合，联合V要求两者都对；查出差异不等归因正确。所需injectivity只相对所选有效配置家族；AppendixB.3对78个pair以固定probe和必要追加区分probe排collapse/subsumption/同表现配置，区分witness可支持该有限家族的不同kernel，但不保证有限预算agent能发现witness，也不授所有未筛组合可识别。

关键Ladder §5.1为13LLM/k1或2/三hintlevel/每配置5reps/Pmax50，平均VK .65而VA .28，是此formal语义与scaffolding共同约束的检测—归因差额，不证明普遍abduction无能。Widepanel换30LLM、Level3、Pmax65及纯additive k0–3，不能与Ladder直接合并；其手写Reflex baseline用Level0预制可区分probe并按构造达完美，不是相同信息权限下免费胜出。直接限制§6.1是13类ontology、有限k与prompt敏感，symbolic parsing和abduction尚未分离，inference-compute作用只小样本；不从困难组合近零外推任何预算无用。探测数不等token/墙时，模型硬件/precision及总生成/查询费用未披露为统一可比配置；E_ELX只是正确条件上的手设计probe奖，不是SLO。全部ontology/过滤probe制备、重复会话与独立配置验收计费。支持/可识别性或诊断人口不合时保检测与归因分项、known-configuration probes/可核解释器及Unknown，不由‘发现异常’授完整机制定位。5分标准必要R104通过；R105仅报告：Ch66 SAFER完整论证已承载检测/定位/诊断分责，但不冒已有Elenchos有限构造。特定ontology与budgeted probes的验证不外推自然错误因果，不强造新长期段或完整NC。

### [Line-Anchored Feedback Cuts Token Costs and Improves Correctness in AI Code Editing](https://arxiv.org/html/2607.12713v1)

exact-v1 II-A/C以同一changes.json产生两arm，treatment含line span、quote及结构化layout，control同change内容无定位；效应属于整个反馈格式，不拆成line number单项。36个模板base-R任务/6size tiers/每task13reps，T1–3 fullrewrite、T4–6模型自行SEARCH/REPLACE且host只按唯一exactmatch应用/再运行validator；同tier两arm共享contract，但tier同时改文件长度与outputcontract，因此跨tier效应不识别纯长度规律。函数名splice的探索臂由host承担更多应用责任，不搬作主臂相同执行机制。

关键paired主结果：Sonnet output1282→545（−57.5%），但correctness .994→.949；qwen3-coder .594→.667正确且tokens下降是局部有利点，三种local模型大tier不产可用edit时更短只说明失败输出更短，不算有效编辑降本。Local Ollama RTX3090Ti24GB/defaultquant/temp.4；hosted经ClaudeCLI，作者称按resolvedID统一Opus4.8/Sonnet5并重跑142旧Sonnet4.6，未独核raw/复现实验。输入更长、全部读取/patch/验证/重试/host费用与墙时/能耗未量化，outputtokens下降不能直接外推净延迟/美元/energy。III统计对多model作Holm，但36模板的重复replicate不等468独立自然项目，signed-rank亦非对任意差值分布无条件有效；不把作者power/p值转成全域因果。直接反侧IV为synthetic单shot、量化/显存可能限制大tier、Gemma无效及Sonnet质量代价；人的定位制备也付费。保原需求与无定位基线、应用前后文件/validator及人工确认，format失败或质量/全费不合时回较宽编辑/可信host应用和独立功能回归。5分标准必要R104通过；R105仅报告：Ch78唯一内容锚、expected old content与重写粒度/全费完整链承载执行分责；新增反馈格式的局部配对不证明新host执行机制或纯行号因果，不冒完整NC，不写同义正文/注。

### [From Critic to Confidence: PPO for Language-Based Quantitative Prediction with Confidence Estimation](https://arxiv.org/html/2607.12687v1)

exact-v1 §3.1–3.2采用通用模型学习机制，不采营养/医疗或商品价格领域效能建议：terminal reward按最终numeric prediction绝对误差ξ取−ξ或αexp(−ξ²/(2σ²))，PPO critic用平方value loss拟合条件return，再把value读作误差关联sensor。γ=1且理想拟合时linear target对应负条件期望误差，Gaussian对应E[exp(−ξ²/(2σ²))]，后者不是误差事件概率，也不必保持E[ξ]排序。bounded reward不把有限神经critic输出硬限制在[0,α]，V/α归一不使α对训练梯度无影响；无明确独立校准不能叫Pcorrect或误差上界，final-layer读出亦未披露完整token/聚合部署接口。

§4.4为Qwen3-4B/8B actor与critic、G8、γ=λ1、lr1e-6/1e-5/5epochs、VERL单8GPU node（型号/precision/完整长度batch/seed/墙时SLO未披露），按validation MAE选actor并以AUSE选对应critic；选择本身计费/需独立test。只取price benchmark作通用对照：4B linear MAE12.56/Gauss14.37对binary14.97，但SFT12.48更低；主Table1按confidence方法取lowestMAE，Verb1S会改变预测，不能将列视为全部同一固定response人口。AUSE是按confidence丢弃低分后MAE相对oracle删误差的曲线差，只核排序不核绝对校准。Appliances→Electronics域迁移有局部正控，不授任意OOD；h/σ依任务标签尺度，另一单位不能照搬σ10，α8不成概率。全部PPO训练/多rollout、critic驻留/前向与选模、teacher/SFT比较和独立校准计费，不由复用critic叫免费confidence。Reward、readout或域支持失配时保普通估计、独立置信校准/外部核验及Unknown，不用价值函数取得真实正确性/高风险放行。5分标准必要R104通过；仅连续误差reward→critic部署consumer差额采用域深入，实际整合TRAIN-PPO [Ch32](../../../../books/part-04-training-system/32-ppo.md)2610-31820完整marker后/2511-21011前，R106 PRE、actualSAVE/完整两肩及本人注自读、R107 POST通过。

### [ReflectVLN: Training Vision-Language Navigation Agents with Reflective Reasoning](https://arxiv.org/html/2607.12680v1)

exact-v1 §3.2–3.5以独立Qwen2.5-VL-3B intention/execution两模型形成语言subgoal→执行status回流；A继续、R请求常规更新、C请求纠偏，推理由预测status触发而非oracle。Action-CoT不是语言思维链：navigation queries先预测coarse route，其表示再条件化短程action queries，连续位移/朝向/stop由MLP读出。训练先expert Action-CoT一epoch，再expert与一轮reflective recovery混合一epoch，两模型不跨传梯度；恢复数据在训练侧用privileged graph expert与Qwen3-VL-32B叙述/checker，不能说完全无oracle数据或checker已独立证明纠偏正确。

关键§4.3同R2R-CE Val-Unseen触发比较：on-demand SR62.8/SPL58.5，对每4步61.8/57.6、每12步59.4/56.5；只支持此schedule局部取舍，未披露多seed/CI或触发错误率。Action-CoT初阶段SR52.8→60.0不与最终62.8混；2×3B分离对单7B统一同时改容量/训练流程，不能将57.3→62.8独归架构解耦。§4.4平均9.63执行步一次高层调用，而DualVLN某配置SR64.9高于本方案62.8，不能只报更少调用等质量更快。32H20训练两阶段约16/60h、lr1e-5、R2R/RxR约1.5M样本/100k反思轨迹；precision、完整batch/长度、部署延迟/FLOPs/SLO未披露，不把calls当净费用。两模型驻留/forward、expert/VLM/checker与回归均计费；status失准/恢复支持或全费不合时保固定周期/可信停止检查与真实轨迹评价，不由可读subgoal或coarse route授物理可靠性。5分标准必要R108通过；仅执行三态触发高层与route→action接口差额采用域深入，整合MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)NavForesee后/RGB导航前，R110 PRE、actualSAVE/完整两肩及本人注自读、R112 POST通过。

### [A Learning-Rate-Gated Failure of GRPO in a Small Language and Vision-Language Model Web Agent: A Controlled Null and Its Mechanism](https://arxiv.org/html/2607.12640v1)

exact-v1 §3/5/6在Qwen3-VL4B/8B MiniWoB固定harness检验已有SFT agent继续GRPO的边界：group reward只减均值、不除std，clip .20/.28、可选k3 KL对冻结初始化；text为主，Set-of-Marks为模态检查。11task×5seed=55匹配episode，以task-cluster bootstrap和paired McNemar判断差异；正文定义TOST 90%CI落±δ才称等效，不能把所有null/区间触零都叫无效或等效。4B text原49.1%，最佳52.7%的+3.6pp区间触零，4/5强臂仅在±5pp范围支持有限等效；6训练seed/25评价seed、warmup/cosine/group变体反证保原有限范围，不授全部GRPO无效。

关键正控§5保持harness/reward/recipe但按sampled-minus-greedy已有headroom选10tasks，20→42%，task-cluster CI增益8–40pp；这是被选择人口的局部收益，不证明headroom>0是普遍必要充分定理。§6固定1999states的late-layer effective rank/argmax agreement与参数grafting分开：degrade时restoring attention/MLP恢复frontier11→37/40%，embedding约14%，同参数量随机group均值19/p95 23作反侧；collapse单group不恢复、全组才恢复。原始weight drift大小不能定位损坏，rank低也非充分因果——8B可rank降而argmax大部保持。Grafting只是该初始化/模块分区/checkpoint的恢复干预，非已识别唯一生物式lesion/原训练因果中介。§7明确单benchmark/family、小数checkpoint/噪声，harm显著证据在4B text而SoM只nominal；hardware/precision/完整train token/墙时未披露为可比预算。全grid、sampling profile/grafting与真实rollout都计费；未见稳定增益或rank/readout分歧时保SFT/较小更新、独立持出与真实成功，不以健康rank或大位移批准训练能力。6分标准必要R108通过；R109仅报告：Ch5 2602-20433双段及massive-activation完整链承载rank sensor/行为/因果边界，Ch33 2610-32572双段承载SFT/RL采样支持及总预算；不冒已有模块graft/TOST协议。此选后headroom/初始化graft局部验证不强写同义段或完整NC。

### [Can Induced Emotion Bias LLM Behaviors in Sequential Decision Making?](https://arxiv.org/html/2607.12631v1)

exact-v1 §3/4.2/5只取LLM顺序决策的上下文敏感性，不作人类情绪/医学或真实金融判断。先让模型生成不显式含标签的情境vignette作self-stated context，再跑100轮固定IGT反馈；Query存原history、ReAct带中间trace、Reflexion更新有限strategy memory是不同consumer，不把模型自评valence/arousal当真实内在情绪。temperature1、18seed、6有利deck位置组合/相同seed payoff与feedback/game length匹配；初验六模型后因induction重叠保GPT-oss20B/Llama3.1-8B/Qwen2.5-7B/Qwen3-4B为决策侧人口，Gemma/Phi排除改变适用人群，不称任意LLM。

关键§5.2 anger对Query×Qwen2.5-7B使前三连同deck定义的lock-in约提前11轮（d−1.29,p.0003），但GPT-oss20B方向反转（d+.85）；前三连选择不证明不可逆策略冻结。early exploration只是前10轮unique deck数，模型/agent方向不齐，Block2分数无cell显著anger效应；长期平均未显著不证明等效/不存在影响。Block1到Block2 moderation只GPT显著，Block1选择是处理后变量且共享历史，回归不识别情绪影响更新的独立因果；trace定性也非机制证书。§6只一次固定诱导、无动态memory撤回/削弱实验，prompt情境语义与affect未完全分离，跨模型多cell测试校正/完整独立重复口径未闭，不用局部p值授通用情绪风险。Hardware/precision/完整context长度、batch/concurrency/墙时SLO未披露，vignette/反思/全回合及种子回归计费；迁移时保matched payoff与原轨迹、neutral基线/行为而非自报评价，不能用更像人或单个平均分代长期决策可靠性。5分标准必要及Only由R108通过：Ch66 2605-21739、2606-12247双段及2511-06148反馈完整链承载测量/人口/反馈分责，不冒已有IGT协议。固定vignette和选后模型×agent局部证据不授独立affect因果，故仅报告，无正文/注。

### [The Geometry of Memorization: Finite-Time Spectral Sensitivity as a Diagnostic for Flow Matching Models](https://arxiv.org/html/2607.12616v1)

exact-v1 Def2.1/Prop2.2/Alg1出现同一FTSS对象的具名冲突，故仅对这个采用域深入，不遍历全proof：Def2.1是E_xE_u||Φu||，Prop2.2 Eq6改成E_x||Φ||F/√d，Eq7又把其平方写成E_x||Φ||F²/d；Alg1实际sqrt(mean r²)估的是RMS。自己的简反例：合法线性流的剩余Jacobian A=diag(2,1)，单位球方向的||Au||非恒定，严格Jensen即E||Au||<sqrt(E||Au||²)=sqrt(5/2)，所以Def2.1不能等于Eq6；跨trajectory均值的平方也不等平方均值。不能默默替作者把g重定义，再称原理论已证。RMS可作另一明确sensor，但小Frobenius量也不识别rank丢失：A=cI可任意小而stable rank仍d。§3.1将相同宏观目标据作σmax近似不变、把M²转成rank比，未给该步的可核充分条件；不采用‘内在结构即memorization’或免训练池的通用审计保证。

实际有限对照A.2/A.4/A.5为MNIST/CIFAR10/100与imagenette小图、UNet/DiT/MLP、每N两训练seed；reference所谓full实际取最大subset12000/5000而非原完整数据。K15轨迹/T20点[0,.95]/ε=.1||x_t||、Euler200及velocity/state clamp使它是有限扰动的数值sensor，不是已证ε→0精确flow Jacobian；UNet/DiT FP32、MLP FP16/EMA，hardware/完整walltime/SLO未披露。N小/大的均值±std不重叠只描述所测两run，不是校准memorization检验、独立extraction或误报率；reference重训/数百次剩余flow模拟均计费。保原Def/Prop/Alg三者与反例，不授正面理论/Books；标题页独立Aug24而header2607.12616v1/14Jul冲突如实保留，未因此判实质revision/搬日期。R111已实际独核原件/反例与隔离范围，中心审计语义/理论保证争议暂缓，不判全部经验曲线虚假；需作者精确勘误统一目标、有效rank/记忆判定条件或独立外部校准，方只重开该家族受影响域，不入Books或正面保证。

### [Multi-Perspective Agentic Program Repair via Code Property Graphs and Temporal Execution Graphs](https://arxiv.org/html/2607.12605v1)

exact-v1 III-B–E以CPG静态关系和失败运行TEG分工：先coverage去未执行method、AST去empty/getter/delegator，再去不能接入有效invocation链的记录，按method/callinstance/time查询；过滤是证据预算，不证明被删路径永不含bug。三agent优先读静态/动态/混合，各自产出root-cause+suggestion，再多模型round-robin生成patch；FSM schema/转移只组织分析，不独立证明诊断。摘要交接且保历史按需检索，不是完整trace无损压缩。Compile+现有tests全过标PLAUSIBLE；否则按原失败消除与新增失败打分，以每strategy候选均分择一细化，所有Q≤0则止；test score不证明因果rootcause或语义修复。

关键同GPT5.4-mini/同854Defects4Jv3.0/相同validation重跑对照为correct/plausible388/461，对ReinFix369/443、RepairAgent358/436，单项目仍可反退；最多12patch对45/117只配候选数，不配reasoning/tool/token全费。correct由两作者检查developer fix语义并协商，非仅test-pass也非独立blind gold。V-D 395bug局部ablation full245、无CPG216/TEG224/AgentS215/D231/H223/iteration233；删agent也改预算/角色，不能独归reasoning diversity或每组件独立因果。RQ2仅827可采unfiltered trace，27超大被排，压缩统计不代表所有bug。IV-E temperature reasoning0/patch1、禁额外reasoningbudget、最多50transitions/每state4tools、perfectFL已告知正确定位，故不授端到端定位能力。VI数据泄漏未排、diversity为同类LLM judge加100样本人审κ.82，非新真值。178.35Ktokens/158.9s等跨不同model/runtime不作净速/美元因果；hardware/precision、seed/CI及统一全walltimeSLO未披露。图/trace建构、三agent/全部候选、验证与人审全计费；证据过滤、真实定位或测试支持不合时保原trace/CPG、较简单repair与独立回归，不由plausible/更多视角批准真实修复。6分标准必要R113通过；R114仅报告：Ch80 2604-21950、2607-12962、2607-06720与01767完整链承载反馈可行动性/内容credit/局部支持与预算分责，不冒已有CPG/TEG三层过滤和三视角协议；perfectFL下局部组合验证未改变长期机制，无同义正文/注。

### [WanToFight: Real-Time Generative Game Engine for Multi-Player Combat Interaction](https://arxiv.org/html/2607.12592v1)

exact-v1 §3.2/3.3把Wan1.3B转为8frame chunk视频生成：chunk内双向、跨chunk当前+前两块，cache取上一块倒数第二denoise step的KV并只留两块16frames，是近似流式条件而非完整历史精确cache。16bit逐帧键盘由1Dconv压到VAE时间轴、每3层注入一次/共10处，keyboard attention限当前与前两latent、sigmoid gate缩放输出；正文‘keyboard读video’与K/V键盘、video查询表述有方向措辞不齐，不补隐藏实现。PlayerAssociation用预置角色画像的冻结CLIP作K/V供video读，按player1 identity→其8keys、再player2串联，区分identity与屏幕左右位置，不授视觉grounding绝对绑定。阶段含双向预训→causal→4步DMD加裁剪VAE，训练/推理格式不相同。

关键§4.5同500输入重渲KOF97参考：LPIPS/SSIM/DINO full .17/.71/.82，对无association .29/.57/.69，teacher .15/.74/.85，视觉相似不等按键因果/真实游戏规则；teacher也不是质量数学上界。另500条input-asymmetric/两角色可区分动作、每scenario100，VLM judge给overall绑定97%对无association23%，long>60s为91%对0；judge型号/独立人审/seedCI未披露，角色识别+粗动作协议不能认证细连招/对称同时动作。§4.1为512×384/4step，8帧chunk在30FPS播放率下对应约0.27s视频；作者称单RTX5090上30FPS生成吞吐，未给输入到画面延迟，不能推33ms响应；chunk内双向及时间压缩对键盘捕获缓冲/因果conv边界未闭，不能由localmask声称严格逐帧零未来输入。Precision/batch/完整训练GPU/时长与P99/SLO未披露。§5单KOF97/复杂动作伪影、长会话drift、仅两人，串联N模块不证明N≥3可扩。原游戏data/角色CLIP、全训练蒸馏/VAE、cache/全部生成解码与输入响应验收付费；身份、时钟或规则支持失配时保更短horizon/真实engine与显式输入绑定，不让可玩视频/局部FPS批准通用worldmodel或真实规则正确。6分标准必要R113通过；仅角色画像identity→所属keys顺序绑定与chunk可见性差额采用域深入，实际整合MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)SCOPE第二完整段后/source-frame段前，R114 PRE、actualSAVE/完整两肩及本人note自读、R115 POST通过。

### [TrustVLA: Mechanism-Guided Inference-Time Defense Against Vision-Language-Action Backdoors](https://arxiv.org/html/2607.12571v1)

exact-v1 §3.1–3.4只审具名安全采用域：self-hosted frozen VLA可读hidden/attention、部署clean校准、未知compact视觉trigger，非所有后门。language head将每层token logits变exp evidence，EU=V/(S+V)且S已含+1，即本文坐标V/(E+2V)，不是标准校准Bayesian概率；五raw统计归入collapse/evidence/early三族，以冻结clean中心尺度后等权R。超clean高分位+MAD门才搜索：attention deep/all rank-promotion只提小support，K8（diagnostic12）/area B16约256token网格6%；mask后同R回门内且面积/score-drop权衡才选，随后inpaint原观察。Def1的causal只针对该sensor，score下降不证明真实trigger、完整后门因果或任务恢复；mask验收也不自动保证不同inpaint操作的结果。无support则fail-safe flag，不补作者已实现的完整robot停机/权限控制器。

关键§4.1–4.2 paired同checkpoint/冻结配置、每suite10task×50rollout=500，OpenVLA BadVLA平均ASR100→7%，检测1989/2000且clean alarm0/2000，不能将零样本误警授零风险；Goal漏11、LIBERO10检测全中仍恢复失败，检测/定位/恢复分开。π0.5只是可行性迁移，LIBERO10 triggered SR60.6/ASR24.06反侧；真机30cell的恢复15/30、24/30不授物理安全。A.1具名adaptive可拟合clean证据并回避support，作者明确非certified；compact/语义重叠或global trigger不保恢复。B只补实际校准/运行域：clean heldout quantile+MAD，非trigger调门；runtime per-action-query分policy与defense、触发条件path，INFUSE Spatial clean policy113.7/defense20.8ms、trigger114.3/50.3ms，P99列不是完整robot端到端SLO；旧BadVLA多行无percentile。8A800训练/大规模评价，precision/完整batch长度/最终部署硬件映射未齐；校准rollout、全hidden读出、support多次forward/inpaint和真实回归全费。支持不合时禁自动恢复、保当前真实观察/独立安全controller与停止升级，不以低R或clean-only名称批准后门已清除。6分标准必要R116通过；仅R118确认的同sensor反事实support筛选→不同inpaint consumer真实差额采用域深入，实际整合PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)CleanSight第二完整段后/LoRA-Patch前，actualSAVE/完整两肩与本人注自读、R119 POST通过；未扩全proof/所有攻击/代码。

### [VanillaBench: The Hidden Accuracy Cost of Adversarial Robustness](https://arxiv.org/html/2607.12545v1)

exact-v1 §2引入明确vanilla参照而非只报defended模型clean/AutoAttack：四RobustBench tracks共186条（98/20/38/30，2018–2024），对PwC best/median/top10及无extra-data、按当年可见best，再分architecture matched；Δclean=robust clean−reference只表示该参照差额，robust accuracy并列不压单标量。184有architecture对应，其中90direct/94proxy，最近canonical架构替代不算同结构；direct仍不同原recipe/训练budget/重评实现，不能将架构匹配差独归adversarial training的必然因果，论文‘isolates’须收窄。

关键Table2 CIFAR10 l∞8/255 architecture mean gap−7.59pp/direct41条−7.92，ImageNet l∞4/255 direct30条mean−8.52但最大+0.39，是局部反例，不说每个robust模型必输；best/median reference并不等同模型选择实际可用baseline。§4.3 PwC live curated板非完整历史、CIFAR20–22条敏感，extra-data flag不完整、proxy94/184、原论文clean数非统一重跑；AutoAttack只该norm/ε，不搬OOD/corruption或形式cert。年份约束不消预训数据/模型规模/recipe混杂，也不把现代best当所有旧模型合理对照。本文目录统计非新增受控训练，hardware/precision/全部eval配置随原模型而异、未统一披露；需要时按精确checkpoint、数据/预算及攻击重新配对，不能从全榜gap授训练净成本或安全。建表/匹配/攻击重评及clean质量回归计费，参照不合时保实际同recipe/同费vanilla、直接匹配子集与分项Unknown。6分标准必要R116/具体Only R117通过：Ch72 CleanSight完整双段/LoRA-Patch与artifact效用链承载clean-v触发分验，不冒已有vanilla元榜。参照面板的recipe/proxy混杂下新统计只留Report，不强写同义两轴段/注或冒完整NC。

### [The Model Knows Your Project, Not You: Measuring Recognition in LLMs with NameRank](https://arxiv.org/html/2607.12520v1)

exact-v1 §2以36模型panel的单次开放probe/实体输出由Gemini3FlashPreview temp0判至少一个specific non-guessable fact，要求同entity、非由role/affiliation/field提示可推且由gold或judge可靠知识正面验证；unknown/refusal/wrong-person均0。Gold来自具名可核资料但也允许judge自身知识，故不是全独立truth oracle；开放回答认可一个事实，不测完整知识、参数是否‘存在’或拒答背后的能力。Headline是这份固定panel等权recognition fraction，不是从所有frontier随机抽样的真实认识概率；不同family相关、mode/refusal/gold/措辞与当前APIrevision都影响读数。

关键§5.1–5.2在可解10creator/artifact pairs有7artifact更高，另11pairs注入artifact名但禁止credit已给事实，平均lift−.01；此局部null不证所有提示无法唤回参数知识或语料归因因果。§7.1自排fame跨panel相关约.6、与自己behavior约0，只支持这份selfreport读数不代独立测量，不证明模型无法任何内省。M/N只核关键反侧：538同responses三judge，Gemini/Claude agreement.94 κ.89，GPT5.1 recognition.42对.57/.58，排名不变不保证所有pairgap/threshold不变；synthetic floor多数≤.02但每recipe仅3–16假名、descriptive papers约.06会猜中，floor减法不自动成逐实体误报校正/概率校准。§8.4绝对值依wording/模型fleet，只保within-run相对比较；gold audit/当前API/1probe未覆盖全部生成variance，真实训练暴露/检索disabled执行细节未作复现。实体/gold/独立人审、全部panel/judge重判与null制备计费，硬件/precision/生成长度及batch/SLO随API未统一披露；保原output/提示所给事实和外部核验、失败/refusal分项，不由流畅传记或高panel率授真实人的价值/影响及模型完整参数知识。5分标准必要R116/具体Only R117通过：Ch66 2610-25846、2606-20205完整双段及2512-01330论证承载读出资格/自报-v行为/量尺边界，但不冒已有named-fact instrument。固定fleet/小n null与同源judge局部验证未给可靠参数知识读出，故仅报告，无同义段/注。

### [Agent-Safety Evaluations as Load-Bearing Evidence: A Vendor-Neutral, Cross-Harness Reconstructability Metric](https://arxiv.org/pdf/2607.12469v1)

exact-v1 HTML404后恢复[官方PDF](https://arxiv.org/pdf/2607.12469v1)§3.2–3.5/4.4–4.5/6–7：设计为八属性比例/必需项minimum，实际v0只十二字段0/.5/1及cap，F01来自操作方、F12来自卡自身，非纯trace证据；presence与monitor覆盖不证判定正确/安全，schema资格亦作者声明。四输入得.458–.833非匹配同结果；仅synthetic同任务对.542→.667，演示字段gate而非部署收益。实际仅Inspect及generic格式，ControlArena只是fixture；无执行counterfactual replay、无top-tier正控。故保claim所需证据与文档完整度分责，不授跨harness因果/完整安全审计；转换、记录及独立核验仍付费，无新模型run/速度比较。原件决定域见[PDF摘取](../_sources/daily-20260716/SUP_RAW_PDF_12469_NECESSARY_20261113.json)。6分标准必要R120通过；R121仅报告：v0字段gate及局部artifact支持文档/trace资格检查，但无真实counterfactual replay/部署结果，不升级为通用安全证据机制，不冒完整NC或写同义正文/注。

### [Deployable Human Preference Alignment in Robotics: Learning Representative Rewards from Diverse Human Preferences](https://arxiv.org/html/2607.12466v1)

exact-v1 §3.2–3.4将稀疏异质偏好学习分开：先用无偏好标签的(s,a)→下一state差训练SPR encoder，冻结后拟合cluster reward heads；用户标签likelihood与固定cluster prior得responsibility，再hard argmax分配，非所属cluster仍以ν=.05参与head BCE。它在每用户少标签下折中单pool与每人独立拟合，不保证表示完整保留所有偏好、hard cluster等真实人群。每cluster三MLP ensemble的平均logit重标共享离线pool，再各自IQL学policy；K2/3/5改变可部署policy集与对齐粒度，不是无需额外训练。Thm1仅其声明的固定prior/restricted leaky ELBO理想坐标目标，本次不采用实践Adam/有限epoch的逐步单调保证，未遍全proof。

关键§4.4同D4RL四MuJoCo的scripted30users，每人50或100个50transition segment，三维w⊤feature> .5生成good/bad；两噪声档更改16/28%标签是synthetic，不把它当真实参与者偏好/公平。三preference-distribution seeds均值±std，Table2 full对无SPR/无leak/双去组件局部改善，但福利是声明utility/egal/Nash在相同脚本量尺上的policy结果，不授人类满意或监管充分。IdEmb/VPL由语言建模适配控制、部署user assignment也可能错，K值与noise只有限覆盖。SPR20epochs/batch1024，heads初6+每轮3epochs、8EM迭代/batch256；4CPU/24GB XeonGold5320/Rocky9.4，无GPU，precision/完整walltime/SLO未披露。原pool/SPR、K×ensemble与IQL、全部用户标注/选K与独立policy回归全费；偏好轴、表示支持或新用户失配时保明确偏好/较少cluster、单pool或足量数据时个体模型，并独立验真实用户效用，不由更紧cluster批准所有少数偏好已保护。5分标准必要R120通过；仅确认的无标签共享SPR与偏好likelihood/固定cluster prior分责差额采用域深入，实际整合TRAIN-RLHF [Ch31](../../../../books/part-04-training-system/31-rlhf.md)meta-reward完整段后/prompt权重段前，R121 PRE、actualSAVE/完整两肩和本人注自读、R122 POST通过。

### [Let RGB Be the Language of Vision](https://arxiv.org/html/2607.12450v1)

exact-v1 §2把mask/depth/normal/pose等都编码为RGB，让冻结image editor共用图像encoder/decoder，无新增taskhead/adapter；模型外仍有颜色/灰度→标签/相对depth等无参数converter，RGB carrier统一不等所有物理量无损或同一语义。QwenImageEdit/LongCat/FireRed均用releasedweights；零shot指本次未为任务再训，非base未见相关数据。只采接口选择，不遍25任务/全榜。§3.1 relative depth逐图以GT拟合scale+shift才计算metric，normal坐标约定亦另确定，不把这些读出当已标定metric深度/部署真值；segmentation prompt仅列当前GT实际存在类别，颜色decode后majority与小组件过滤/ADE层级多次生成，不是开放类别无额外先验。

关键同segmentation设置主要editor12step/CFG5、LongCat50step，Table4 Cityscapes mIoU Qwen24.30对quoted FC-CLIP56.29；Pascal44.69对quoted MaskCLIP38.85，外部行与GT类别先验不可当完全匹配；不能从部分mAcc/aAcc优推广全精度或任意finegrained任务。§3.2 depth条件同5000输入/seed0/8step/CFG2.5时Qwen RMSE33.83/FID19.44，paper-anchor ControlNet++28.32/16.66；外部行非本地重评，native1024输出对512条件不等完全同budget。DPT读出condition一致/CLIP语义评分非真实几何或规则正确。共享codec的生成伪影/颜色量化和读出约定是新failure接口；hardware/precision/batch/完整成本SLO未统一披露，未核实现/图像像素复现。原base预训、prompt/多次生成/转换与独立任务校准全费，无新增参数不等比专用head便宜；量纲、类palette或细节不合时保原结构化表示/专用decoder、较细读出与真实几何/任务验收，不以统一RGB或可读彩图批准无损泛化与通用worldmodel。6分标准必要R120通过；仅统一RGB carrier与任务读出/GT先验分责的具体差额采用域深入，实际整合MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)ReChannel完整段后/视觉截断前，R121 PRE、actualSAVE/完整两肩和本人注自读、R122 POST通过。

### [Fisher Rank Inflation: A Spectral Signature of Memorization under Label Noise](https://arxiv.org/html/2607.12438v1)

exact-v1 §3.1/3.3/3.6/3.8只取centered final-affine loss-gradient scatter：g=(p−onehot)⊗[z;1]，S=Σ(g−μ)(g−μ)ᵀ，不是常规未中心化empirical Fisher/Hessian或全模型曲率。LOO删一个gradient后重中心并算er(S)−er(S−i)，不重训模型，故只是固定checkpoint谱归因，不是该训练样本的因果效应；NIR又分别center已知clean/noisy组，不能当未知标签在线oracle。谱条件只在删除量小于局部gap/一阶余项受控且noise在正β方向的协方差差额超过余项时推出平均LOO更大，不说所有噪声必大。§3.8弱化要求归一谱稳定；er尺度不变，绝对梯度缩小本身不够。

关键§4.3 ResNet18/CIFAR10/50%噪声代表subset noisy49.4%却占top100的97%，五seed95.0±1.4%；§4.4三seed高loss-clean作difficulty proxy，已记住的低loss错标签占top100约96%，不是一切稀有/难样本均已控制。固定20k训练子集、Fisher4096（CIFAR100 2048）、exactLOO2048、seed各自peak-rank checkpoint筛选，rank-onset按完整训练最大增幅20%回看，不能当因果早期检测或在线提前量保证。CNN/ResNet SGD .05 momentum.9、ViT AdamW3e-4、batch128/每5epoch测；五seed有模型/维度不同，一阶近似在ViT/CIFAR100较弱；human noise仅CIFAR10N/worse_label、原clean标签供审计，非泛自然noise。Hardware/precision/全walltimeSLO未披露，全训练、逐例梯度/谱分解与删例重算均费。几何与行为/标签失配时保实际loss/独立标签审计和原模型，不按rank/LOO自动删样本或授记忆/因果证书。6分标准必要R123通过；仅报告：Ch5 2602-20433谱诊断与massive activation/证据阶梯链提供sensor不等行为/因果的既有边界，但不冒已有此centered scatter/LOO协议的完整NC。该固定checkpoint及回看选点局部验证不授权删例或通用记忆审计，无同义正文/注。

### [Accepted Prefixes Are Not All You Need: A Negative Result on PEFT-Based Block-Diffusion Drafting](https://arxiv.org/html/2607.12422v1)

exact-v1 §3/4以同Qwen3-0.6B verifier配rank16 LoRA block-diffusion draft，adapter-on一次16mask block、adapter-off exact greedy top1接受最长匹配prefix；tokenizer共享/少可训参数不免两次全backbone。采用只是该greedy verifier合同，不从exact字样外推随机采样分布保持。共享AR continuation artifact50k/1kval/1ktest，PEFT10ksteps bf16/SDPA/effectivebatch64，nativeSGLang TP1/concurrency1/max256、temp0；20prompt局部profile与1k native serving分开。

关键三次同prompt runtime重复PEFT34.045±.195tok/s/meanprefix2.881，对FastMTP188.011±9.787/1.511；native greedyAR431.356±4.249更快，原Figure1省AR不可把speculation默认有益。Draft/verify1769次、宽17、均50.285/50.621ms支持此full-forward负担，但native两集成不对称：PEFT禁radix/overlap/CUDAgraph以隔离adapter-mode/cache/mask/scratch，FastMTP graph enabled，不能把5.5×总差独归算法。相同tokenprefix不同adapter/mask的KV不可互换；不是所有same-backbone都必然禁优化。A7把仅draft费减零预测67.865tok/s仍低于FastMTP，是冻结其余调度/接受率的成本oracle而非新实现下界；两步denoise未直接训练，更多步骤反退只该recipe。硬件型号/完整服务SLO未披露，三重复不含新prompt/训练seed方差；HF exact-output audit不冒native全部输出/重现。原distillation/adapter、双前向/临时KV、调度整合与真实质量回归全费；净值不合保greedyAR/实测轻drafter与mode-aware cache，不由更长accepted prefix或少params签净加速。6分标准必要R123通过；具体已有覆盖：INFER-SPECULATIVE-DECODING [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)完整接受/回退、计算状态分离、四项成本与净收益不等式，以及Ch45 model/mask/position生成身份链，已承载本次采用的长期判断；新局部时延/graph整合反侧留报告，不假书中已有全部实验，无新正文/注。

### [Contrastive-Augmented Flow Matching for Style-Content Disentanglement](https://arxiv.org/html/2607.12404v1)

exact-v1 III-B/C以frozenCLIP latent构造[同content随机style图,同style随机content图]→[merged latent重复两份]的FM endpoints，训练需content/style标签与triplets，不因无纯c/s latent监督称无标签。在线性插值点xt由velocity单步估x̂0=xt−tv、x̂1=xt+(1−t)v，在源/目标各半按content/style施不同contrastive loss；这些是端点估计，不是已完整积分/真实因素读出。将两端拼batch得2B负例也不是2B独立观测。可逆ODE结构本身不保证因素可识别或沿flow不变；重复target位于对角支持，不能不核支持/regularity就由有限普通flow签两倍维source与退化target精确双射，本文不采用该无条件保证。

关键IV-A/D同12层1DTransformer/120ksteps/lr1e-5/B384/λ.5/frozenViTL14训练，TableVIII的MS source-content85.49/style95.36对bidirectional79.61/93.08，而contentNMI .8460→.8559，端点双约束不在每项都更优；Margin纯contrastive的content94.20还高于相应FM variant，不能按表文‘一致’抹反侧。训练synthetic51styles、test3000新content/另14style与指定自然数据分开，检索/NMI只latent代理，不证像素控制/真实独立因子；reverse可视化另依unCLIP。VI明确frozenembedding/高维decoder新pipeline与factor-invariance理论仍future。VII-D仅同设置局部额外time.14%/memory.1%无GPU/precision/seedCI/完整walltimeSLO，不当所有训练/生成免费。encoder/数据triplet、FM+contrastive/ODE与独立语义回归都付费；标签、因子支持或质量不合保原FM/直接contrastive、显式条件与独立像素/语义验收，不由更紧cluster授因果disentanglement或无损风格编辑。5分标准必要R123通过；R124仅报告：与Ch24冻结语义encoder/latent动力学、像素对比预训的既有分责具体比较，本文CLIP三元组端点目标是局部选择，不冒同方法NC，也不由双端局部混合收益创建通用可逆/因素辨识机制；无同义正文/注。

### [Differentiable Clone-Structured Causal Graphs for End-to-End Cognitive Map Learning from Image Sequences](https://arxiv.org/html/2607.12382v1)

exact-v1 §2.4–2.7将action-conditioned cloned HMM的log-space forward改为可微，soft emission由VQVAE对codebook的soft assignment提供，地图NLL可回传encoder；one-hot时恢复hard-emission递推，但低温极限仍需处理并列，不授任意τ下等同离散训练。先VQVAE warmup、再reconstruction/commitment+按长度归一NLL+平均code使用熵联合训练、最后冻结前端以hard token训练HMM；λ渐入和diversity/可选rollback等共同抑制collapse，不能只归因soft emission或把高perplexity当真实place语义。§2.10为三conv/D32、K4–10、clone4–20、N21–151，joint minibatch4/chunk256/τ1/λ1/αdiv.1、2000–5000iter，finalization batch8/1000–5000iter；Adam、joint3e-4/final1e-2，未核代码/复现。

§3.1同原symbolic grid复现EM地图支持更换训练接口的proof-of-principle，不是等预算速度/质量优越性对照；四MNIST静态grid以4–10×10000随机游走训练、真实位置/邻接留作评价，optional digit-classification warmup存在，不能统称所有运行完全无label。Table3状态→place purity .95–.98、action outcome .97–1，但Table4直接投影所有>.01边precision仅.16–.44/F1 .27–.62；高F1 .98–1来自Viterbi路径加>0.2% episode traffic读出，不证明raw transition全图准确、真实因果或闭环规划。Room clone预算手设非学得动态容量。§5明确静态2D/MNIST及读出阈值边界，未测复杂动态/3D场景；repeat报告SD却未明确此处seed数/完整硬件precision/墙时SLO，不能推地图学习净加速。感知预训/全部联合与final训练、Viterbi/阈值和独立地图校验均计费；动态环境或校准不合时保观测/简单地图及重定位，不让认知地图名称授权真实world state。6分标准必要R125通过，仅感知token-v-context clone及soft-emission联合训练差额采用域深入；R126 PRE通过，实际SAVE至MULTIMODAL-WORLD-MODELS Ch25 reconstruction完整段后/00148前，完整新段/两肩/本人唯一注已自读。R127实际完整新段/两肩/本人唯一note POST通过，窄位释放；真实I生效，不代日级完成。

### [Same Loss, Same Noise, Opposite Schedules: Noise Structure and Optimizer Normalization Jointly Determine Whether Learning-Rate Cooldown Helps](https://arxiv.org/html/2607.12360v1)

exact-v1 §2–3在可分离二次损失、迭代点无关的噪声law ξi=σ0Z0+σ1|∂if|Zi下分清噪声随梯度消失与additive floor；有限二阶矩时scalar SGD的m递推乘子r=(1−ηλ)²+η²σ1²λ²，σ0=0固定T逐步最小r的常数η*=1/[λ(1+σ1²)]可无需cooldown。这不是只凭variance上界就得到的任意噪声定理，也不把scalar optimum外推共享η的所有各向异性方向。signSGD在scale-family下正确符号概率与|x|无关；所采两步界限于对称噪声、无sign tie（如Gaussian）且连续非格点初始化，两个相邻迭代loss有步长级下限，非格点初值本身不排除噪声tie/hold；并非每一last iterate都点态下限，格点可命中0。σ0>0时SGD加入加性项并有stationary floor，缩η可降floor，不证明所有有限T冷却schedule必优。重尾moment-free sign结论不替无限方差SGD保证。

§10数值固定λ=1/σ1=0.5/Gaussian、至少100独立链与10^5 burn-in后步，匹配r及sign floor；AdamW β.9/.999、ε1e-12二次例随η²形成floor，而ε增大后会跨入梯度比例更新，不能把Adam一律当sign归一。直接反侧为五seed digits小网络64–128–10、1500训练样本/b32：variance斜率.56非精确乘性，SGD和Adam均偏好零cooldown，只有signSGD轻微受益；作者以Adam更新范数随梯度下降的非平稳通道解释，非完整机制因果证书。§11明示未解释真实预训常见内部cooldown比例.2–.35；局部噪声拟合会随训练漂移，训练loss选择不保证泛化（test .98–.99近不变）。这是理论/小数值边界，硬件precision/完整预算未披露，不作LLM墙时或SLO结论；不全proof/全模型遍历。保固定预算原schedule与局部噪声/实际更新幅度诊断，不由优化器名称直接选冷却。6分标准必要R125通过，所采sign两步界已补对称噪声/无sign tie/非格点条件；仅噪声尺度-v实际归一更新差额采用域深入，R126 PRE通过，实际SAVE至TRAIN-PRETRAINING Ch28 warmup完整段后/SDE19189前，完整新段/两肩/本人唯一注已自读。R127实际完整新段/两肩/本人唯一note POST通过，窄位释放；真实I生效，不代日级完成。

### [QUBO-Optimized Evidence Selection for Retrieval-Augmented Question Answering with Unconventional Solvers](https://arxiv.org/html/2607.12334v1)

exact-v1 §3.1–3.3把LLM产出的requirement/weight、passage relevance及0/1/2 support先冻结，再以二元passage/partial/direct coverage、冗余/互补项和size成本优化集合；cardinality≤K、coverage≤Σsupport和direct≤partial用binary slack及平方罚编为QUBO。它是passage数限制，不是token硬预算；有限罚权/近似求解/整数系数量化不自动保证原约束可行、最优或语义支持真实。Coverage仍由同LLM标签定义，不能当独立gold，换solver也不能校正其共同误标。

§4为HotpotQA distractor句子池，development sweep采用simulated annealing，未实测量子/Ising硬件优势。正文§4.1型号写“Ollama3.6:31b”，§4.3又写“qwen3.6:35b”，保留原件身份不齐、不能自补模型或声称完全复现。500题同candidate pool/generator的prompt-based SetR-style比较并非官方SetR：QUBO EM/F1 .650/.7866，对SetR .654/.793及SetRO .658/.8026，coverage高且选段更多，非质量支配或等token/等费用。100题非LLM基线Table3 QUBO .65/.7585，对relevanceTopK .65/.7718；Table4仅relevance+coverage .66/.7751优于full，互补等项不能只凭显式建模宣收益。不同100/500人口不混算；未报seed/CI、solver硬件/墙时/完整调用费或SLO，未核实现/复现。语义预处理、dev调权/系数量化、全部求解和生成/独立回答核验全计费；语义可靠性、可行性或净预算不合时保TopK/MMR和独立支持检查，不由高coverage或QUBO形式批准答案真值/量子净加速。5分标准必要与具体Only R125通过；实际比Ch76 2507-06838集合需求/reader与KoBankIR必要性完整链，只把QUBO模板/partial-direct语义代理及局部比较留Report，不假已有完整新协议、不强造长期gap，无正文/注。

### [Gradient Flow Dynamics and Implicit Bias of Diagonal Linear Networks under Infinitesimal Initialization](https://arxiv.org/html/2607.12332v1)

exact-v1 §4.1–4.2/Thm4.2/4.5–Cor4.6以平方损失、坐标可分离diagonal linear模型和连续gradient flow为对象：算法按累积gradient到达正/负growth-time边界选择一个未激活feature，再作固定符号的最小二乘，给出R(k)=Σ(ti+ki++ti−ki−)的非对称weighted-L1隐式偏置，而非所有线性参数化均是普通L1。Thm4.2需Xk=y可解、每步选择唯一、边界零坐标的相关gradient非零；deep L≥3还需每坐标初始化最小平方层唯一，权重来自其初始化方向的积分，general两层需analytic/唯一临界点/极端正负Hessian特征值单且沿limit trajectory无界、初始化不正交极端方向。有限阶段轨迹接近与最终t→∞再s→0的迭代极限分开，不擅换极限或移到finite-init Adam/SGD。仅核采用的定义/条件与结论，不全Appendix proof。

§7关键2×4合成X、两个不同非线性ki族，以mpmath高精度/init1e-60、GD lr.1验证若干learning plateau与算法值相符；这是近似GF极限的toy示例，不是实践步长/低精度训练的保证或泛化benchmark。§8示例普通L1支持{3,4}，将|k1|权重改.5可成{1,4}，说明正负growth-time/参数化会改选择，不证明实际神经网络最优特征。作者明确finite initialization与离散优化推广未闭；弯曲SIM的tangent有限步可离开流形，不能由连续不变性签离散严格不变。Hardware/计算时长/seedCI未披露，服务SLO不适用；全部高精度积分/算法及独立有限步核验仍有成本，未核代码/复现。保原有限初始化训练、可观测轨迹与真实heldout，不由toy稀疏隐式偏置授LLM特征恢复/通用grokking或加速。5分标准必要支持/关键反侧足。 标准必要及具体仅报告R128通过；Ch4 same-function-class/参数化bias、MMV与闭合反证完整链已比，本文weighted-L1/growth-time及init1e-60只所采极限理论局部，不假完整新算法NC，无正文/注。

### [EMO: Energy Efficiency Modeling and Optimization for AI Workloads](https://arxiv.org/html/2607.12324v1)

exact-v1 III-A/IV-C–F从kernel/runtime API/NCCL happens-before DAG而非高层算子图寻找异步slack；用同stream critical-predecessor/successor两条规则与默认时长≤5ms的granularity打包，避免仅保首入/尾出边时丢掉中间跨stream依赖。对pack序列hash只profile首次，按基准pack缩放建立频率时间/能耗模型，拓扑what-if重算max前驱及active/idle GPU能耗；频率切换5–15ms显式计入，不能在每个微kernel瞬时无代价调频。固定切换点、离散时长后DP搜索只限该简化模型，不授任意完整DAG的全局最优或精确现实critical path。

V-A/C关键同TP训练和baseline实测：两3080Ti的小LLaMA2/Qwen2-.5B、八A10080GB的GPT3-6.7B/Qwen2-7B、DeepSeekV2Lite/KTransformers offload分别覆盖三类异步，A100只调SM（memory受限），zeusd/NVML与五iteration均值；不是整机/机房总能耗或独立训练seedCI。TableIII TP2-LLaMA2 EMO5%节GPU能27.56%/实际延迟损4.84%；但TP2-GPT3 EMO2%实际损2.36%、TP8的2%配置损3.20%，预测target不是硬SLO，TP4的5%实际5.37%也保留。V-D <5s为所测profiling，非全部trace/search/部署冷启动；与raw profiling的1100×不作模型执行提速。VI目前稳定execution pattern，服务请求变长/拓扑漂移需要重新校准；pack采样可能遗漏相同kernel名但shape/数据/资源上下文不同，本文未证明hash足以唯一标识性能。Precision/batch/seq/concurrency逐表与完整服务P99未齐，未核源码/复现。Tracing、pack profile/功耗校准、DP搜索/切换与实际延迟和质量回归全计费；模型失配或deadline紧时保原频率、较粗power cap/已验policy，不由平均节能或静态slack签任意在线低延迟与净成本。6分标准必要支持/关键反侧足。 标准必要及具体差额采用域PRE已独核通过，沿获批原稿实际SAVE/完整两肩与本人唯一note自读，root R136实际POST通过；已整合`PLATFORM-COST` Ch70，窄位释放，不重有效层。

### [How Many Tasks Are Enough for Agent Benchmark Decisions? A Replay Analysis of Public LLM Agent Benchmarks](https://arxiv.org/html/2607.12338v1)

exact-v1 §3以同任务二元差Di=YiA−YiB和预置δ定义完整固定benchmark的Δfull>δ，再replay部分任务的accept/reject/defer；这不是新任务总体真值或在线optional-stopping保证。Sufficient budget须同时满足全标签类为分母的conditional FAR/FRR≤.05、group coverage failure≤.05和defer≤.25；defer保留在FAR/FRR分母，不能靠全拒决看似低错。Coverage按repository/difficulty/domain给每group至少1及近比例floor，不可行时defer，且该group定义并非所有语义失效模式。Bootstrap tail cutoff是选择规则的谨慎度，不自动等外部错误率控制；本文是固定记录/揭示顺序的经验回放。

§4–5使用≥95%记录的SWE近完整条目：Lite552有向/276无向pair、median300同任务；Verified156/78、median496；AppWorld306/153、585task；tau12/6、278domain-task，检索配置不同的banking被排。SWE/AppWorld每pair500reveal orders/200bootstrap，tau2000/500；δ0/5/10pp、预算5%–95%以5pp网格，非连续最优预算。相同primary覆盖bootstrap下δ0最早AppWorld15%/tau25%/Verified90%、Lite95%仍不足，反证通用固定任务比例；方向/group改变预算，one-orientation Lite负类仅1使FAR人口薄，seed区间只量reveal-order随机性，不是全新系统/任务不确定性。Neyman用完整记录variance是回看oracle，线上须pilot/history，cheap-first成本亦不能授全调用/墙时等额。§6限public completed records及已有metadata，不泛未来分布风险/自适应选题；代码/新agent run未核，hardware/precision/SLO不适用回放且完整计算费未披露。保原任务/配对/错误分母、明确defer和独立新任务评价，不由高agreement或更少题数授总体可信。6分标准必要支持/直接反侧足。 标准必要及具体差额采用域PRE已独核通过，沿获批原稿实际SAVE/完整两肩与本人唯一note自读，root R136实际POST通过；已整合`PLATFORM-EVALUATION-SYSTEM` Ch66，窄位释放，不重有效层。

### [Reducing Temporal Redundancy for Efficient Vision-Language-Action Inference](https://arxiv.org/html/2607.12287v1)

exact-v1 III-B/C准入最小核心复用R93：odd chunk完整计算并缓存、even chunk首层按key cosine变化选index，跨ViT层复用index，只更新对应attention/QKV，其他读cached输出；MLP仍全token，不能按token跳过比例推全部FLOP/LLM省量。变化排序跨层一致是所测经验，不是真动态物体/因果mask或新场景质量证书。Flow两anchor v0/v7以gφ(v0)预测α/β/残差b拟合原10步终态，是需要calibration训练的近似endpoint压缩，不是两个basis自动恢复任意轨迹/精确ODE；本文所采限局部policy误差/成本接口，不授无损或安全。

IV-A/D同π0.5 LIBERO对照TableIII baseline SR94.4/293.2ms，TokenReuse93.9/282.9、2Step94.1/123.9、组合93.8/111.6，绝大部分局部净速来自action expert，组合仍损质量；TableII组合却列ViT38.6/Total121.8而III28.4/111.6，配置映射未齐，不能拼出唯一净倍率。TableII TFLOP数与括号比例亦不一，本次不采该比例。AppendixA模拟A100/Xeon8368、真机4090/Ryzen9950X3D、FP16；Memory列不擅当GPU VRAM，batch/concurrency、adaptor校准规模/完整训练预算及P99闭环SLO未披露。MarvinPro三相机/六短任务和SR@30s不证高动态/长horizon，V明确此限制；所有policy/感知预训、校准teacher与adapter、scatter/cache/动作和真实回归计费，未核实现/复现。任务变化、cache陈旧或step近似失配时保full refresh/更多solver步、短horizon真实反馈，不由top2谱或局部FPS签可控/无损。5分标准必要支持/直接反侧足。 标准必要及具体仅报告R129通过；Ch26 2604-24391空间对应/cache刷新双段及动作经验/CoCCFG链已比，首层index复用+两anchor adapter在短任务的局部取舍不升级普遍缓存/控制资格，不假完整新协议NC，无正文/注。

### [What Does a Temporal Benchmark Score Measure? Decomposing Channel Use in Video VLM Evaluation](https://arxiv.org/html/2607.12304v1)

exact-v1 §3.3–3.5把任务是否需多帧、是否需顺序、模型从哪条通道读顺序分开：blank/重复首帧/full、shuffle/reverse pixels、timestamps与RoPE indices分别改变，rev-corr让倒放pixels与原forward位置冲突。Multi-frame gain含所给timestamp/特定重复帧对照，不自动识别时间因果；shuffle敏感也不能唯一判像素v位置读出，caption/timestamp/position变化或OOD接口皆可能损性能。TempCompass95对正反视频在attribute144/direction157题对提供独立调整标签，以E原/F反双打分及mirror区分反转解释与泛扰动；TVBench无paired reverse，用reversal-drop只能受限诊断，不能冒配对gold或自然失败率。

关键§4.3/Table4同TempCompass attribute-change，Molmo2-8B base.972/rev-corr按forwardGT .965，Qwen3VL8B .972/.549，表明相似base分并非同通道；motion-dependent slice按本模型full正确/single错误筛选，不冒独立任务属性或共同人口。七模型的training、mask、RoPE/DeepStack等同时不同，PerceptionLM反侧排除只由causal-v-bidirectional或RoPE维度单独解释；§5.2明确架构归因有限、OOD冲突/两短VQA不能泛长视频。§4.4 timestamp分区由删timestamp是否答对定义，非校准依赖率，个题/scale可改变权重；不采全同一机制。AppendixA single4090、seed42为大多数条件，base/shuf/rop-shuf/shuf-corr仅注明处multi-seed、1000bootstrap，不能将CI当训练seed/新视频分布CI；完整precision/帧与decode配置逐表/墙时SLO未齐，未核全部patch/probe/附录或复现。完整paired数据、全部干预运行和独立语义核验计费，保正确输入/明确channel支持及原任务质量，不由aggregate或局部activation恢复签通用时间理解。6分标准必要支持/关键反侧足。 标准必要及具体差额采用域PRE已独核通过，沿获批原稿实际SAVE/完整两肩与本人唯一note自读，root R136实际POST通过；已整合`PLATFORM-EVALUATION-SYSTEM` Ch66，窄位释放，不重有效层。

### [The Sound of Absence: Audio-Language Embedding Models Struggle with Negation](https://arxiv.org/html/2607.12290v1)

exact-v1 III-B–E/V先由caption抽正概念、提出同场景合理负概念，再用Qwen2.5Omni7B的肯定式sound-existence回答筛缺席，之后才造negation query/MCQ；不把caption未提自动当声音不存在，也不把ALLM筛选当客观absence证书。200clip/460负概念单标注者445同意=96.7%只该抽样，未验证所有生成caption/MCQ逻辑或开放声场；文本生成型号保作者ClaudeOpus4.8原名不自补配置。Retrieval-Neg同audio池但query多单个否定概念，MCQ四选按cosine最高而非生成，affirmation/negation/hybrid人口分开，不能把它们当同一真值难度或独立音频数量。

VI-A–C在AudioCaps test/Clotho eval的八embedding checkpoint，AudioCaps平均R@1 34.1→26.1、Clotho16.1→14.4；TableI个别Clotho型号可升而非每格下降。四选Negation .2–1.1%/1.9–7.1%远低25%且affirmation较好，支持所测同概念吸引/极性盲区，不等所有audio recognition/自然查询失效率。IV以eCaption−λeNegConcept、λ.2固定steering已知否定span，非学得逻辑算子或全域semantic保证；MCQ WAVE7B局部43.5→54.5/42.2→52.4，retrievalR@5平均仅+1.2/+1.7pp且个模型−1.3/−.5，局部选项修正不保证corpus检索改善。VIII仅单否定/环境声音，nested否定与speech/music未闭，自由query还须解析span；text cosine/control只是几何诊断不唯一证明内部失败因果。Hardware/precision/batch、seedCI和完整成本SLO未披露，未核artifact/复现；生成/ALLM筛选/人审、全部embedding/steering和独立absence验收全费。极性/label/检索人口不合时保原query/显式排除规则与真实声证据，不由高cosine、人工agreement或steering涨分授可靠逻辑否定。6分标准必要支持/关键反侧足。 标准必要及具体差额采用域PRE已独核通过，沿获批原稿实际SAVE/完整两肩与本人唯一note自读，root R136实际POST通过；已整合`MULTIMODAL-REPRESENTATION` Ch23，窄位释放，不重有效层。

### [A Shared Subcircuit Lets LLMs Count Down Across Tasks](https://arxiv.org/html/2607.12279v1)

exact-v1 §2.1–2.3在Llama3.1-70B-Instruct指定长度/末词任务中，选相同末词、短长目标且短目标前缀相同的prompt pair，patch target-length或“-word”位置的residual并读截断处末词logit。它支持该干预下长度信息到L18的局部作用，不是所有自然长度任务都同路径；按逐样本min/max归一logit及四分位不等全生成成功概率。L18H24/28/30按来自unit token的attention-output norm呈早中晚峰，三Q共用一个KV头，峰形不单独证明三头分别必要或全网唯一计算。§3.2再以base64短10–24/长30/40/50、每pair五次、patch两旧string ending delimiter全activation改变第三串首个最高prob delimiter位置，支持implicit长度接口；整位置patch非只这三头的独立消融。

关键§3.3–4由显式sentence距离均值减其他位置均值构probe，再在Pile10000样本/368token chunks及LMSYS5000对话筛activation≥1，Claude标主题后作者选择有趣例；这是跨任务候选发现/几何证据，不是无标签、独立population上的普遍因果验证。Base64/DNA key→长度及query→当前位置的弯曲几何对齐支持motif相似，Claude3.5Haiku对照引用既有论文，不冒本次跨模型干预复现。长句24words已有<4words median error、selected自然例不证任意字数精确或通用计划能力；未披完整硬件precision/batch、prompt样本数映射/seedCI与全费，未核代码/复现。全prompt/activation采集、patch/probe及选例/独立行为回归计费；token/任务支持失配时保显式长度校验/约束解码与原行为验证，不由norm/PCA或高激活签完整counting circuit、全模型共享或faithful解释。6分标准必要支持/直接边界足。 标准必要及具体仅报告R130通过；Ch5可读出/几何-v干预/完整行为证据阶梯已比，局部长度patch与自然高激活选例不授全网三头必要或跨模型统一算法，不假完整新circuit NC，无正文/注。

### [Track, Rank, Crack: Epistemic Working Memory Scales Multi-Hop Reasoning in Language Agents](https://arxiv.org/html/2607.12267v1)

exact-v1 §3将每turn状态显式输出为带来源facts、由fact IDs支持/反驳的高/中/低hypotheses、带下一query的open questions；这些是LLM自产资格，不是外部证明。Facts单调不撤回会固化早期错误，confidence label非校准概率。Nudge在已用≥70%turn预算且facts≥2时强制synthesis，不要求问题队列为空；是经验commit触发，不证明已证据充分或事实数量天然等hop覆盖。Sonnet4.6仅prompt，GLM5另外adapted prompt/format checker。§4三QA资料均closed context、20turn/top3，hosted greedy temp0及dataset固定seed不等训练/重跑CI；不同方法role/两episode/输出长度改变总调用预算。

关键§5.3同4-hop405题中no-nudge EM49.1/timeout24.7/conditional64.6，对nudge14为53.1/11.1/58.9；ReAct42.0而加同nudge42.2，支持组织状态与commit的所测组合，不授任意结构因果充分/“有gold字符串即已会答”。Facts-only49.9已获大部收益，两组件单独48.9/47.7不胜，不能每组件都说必要。§5.5 GLM全组合29.9→48.9同时改prompt与runtime，AppendixM明确最多5次format reminders不计20turn，不能把全部差额只归格式或称等API预算。§6成本4-hop约ReAct1.33×、Hotpot1.50×，70%在本bench调过，开放矛盾/时变sources不支持；hardwareprecision/SLO不适用API但完整provider费用/独立统计未齐，未核代码/复现。工具、全state重写、提醒/失败、调阈值和独立答案核验全费；来源误判、错误固化或净预算失配时允许真实证据纠错、保简洁scratchpad与明确未决，不由高confidence/满fact count/结构格式授权答案正确。6分标准必要支持/反侧足。 标准必要及具体仅报告R130通过；Ch77 Common/Delta完整双段和provenance/修订链、Ch79预算/commit责任已比，特定nudge+三类state只closedcontext工作点，不将facts数量/format资格升为充分证据，不假该协议完整NC，无正文/注。

### [Saturation Makes Quantization Error Additive: A Coverage Model with a Certificate](https://arxiv.org/html/2607.12266v1)

exact-v1 §3/Thm1在固定corpus、quantizer与configuration set-function f(S)=ΔCE下，明确μp为每layer独立被量化的product measure（默认p.6）：正交Walsh投影给最优additive predictor的均方残差=order≥2能量。这是该measure下L2恒等式，不是每configuration误差/排名或memory-constrained allocator的最坏界；随机rounding均值/噪声校正和新数据不确定性另算。§4.1以f(S)=c[1−∏(1−ai)]描述剩余headroom按固定breakrate消费，log-headroom可加不等raw damage isolate-and-sum可加。§4.3 Prop5由该coverage假设得τ²、有效深度及高阶share公式/上界；实际全格直接测certificate与全网络O(L)抽样拟合后的forecast资格不同，不把拟合当已证真实coverage。

关键§4.4三小模型×12quantizer=36个2^8格，16rounding draws/格点所测噪声校正，fittedτ与share高相关但10/36越理论曲线（最多8pp），说明噪声/模型残差不能被理论遮掉；§6.1同N配置/120heldout，N=L/2时coverage/additive只5/11最佳，非全胜。§8 coarse per-tensor activation下高阶share .67（另格.81），per-block NVFP4 .07、weight-only近非饱和，局部scale/clip改善耦合不证明安全无损；数据/格式变则重测，不由参数量推可加。AppendixD scoring/fakequant B200、大MoE跨8卡、serving另ModelOpt/TRTLLM/vLLM/SGLang路径与runtime格式不同；本次不采vendor不同effectivebit/activation精度的倍率为同质量因果，未核全大模型deployment/实现/复现。全部格/rounding、校准拟合/搜索、格式导出与独立质量/内存/时延回归全费。Measure、格式或forecast反侧不合时保interaction-aware surrogate/较高精度及真实候选回归，不让小平均residual签逐例精度、任意量化/allocator最优或服务SLO。6分标准必要仅采用对象/关键对照与直接反侧；不遍全部proof/serving版本。 标准必要及具体差额采用域PRE已独核通过，沿获批原稿实际SAVE/完整两肩与本人唯一note自读，root R136实际POST通过；已整合`INFER-TENSORRT-LLM` Ch49，窄位释放，不重有效层。

### [On-Device Deep Research at 4B: Exposure Bounds Faithfulness, Retrieval Bounds Coverage](https://arxiv.org/html/2607.12257v1)

exact-v1 §3在固定63篇题摘派生task、1062doc corpus（656有全文）上，Qwen3-4B-Instruct2507/8bit/Ollama/M4Pro24GB、temp.2/8192ctx/fixedseed，交叉oracle引用集-v-BM25+nomic/RRF retrieved集及每源前400/800/1200/1500字符，固定long输出上限2000tokens。Gold是源论文参考文献代理，不是人工必要充分证据；oracle precision=1由可引用集合限定，非质量。Faithfulness是DeBERTaNLI/SummaC对已引用源的claim支持，TC=faith×citation-recall只是乘积指标，不证明同claim的真实联合支持概率/人类正确；citation recall分解须在所用同集合/非零分母支持下解释。

§5同63task配对：oracle faith .367→.580，retrieved .446→.581，10000task-bootstrap/Wilcoxon和Holm后主效应保留，但source-quality×exposure interaction p.04不过校正；.001差/CI[−.05,.05]/p.86并非预设margin等效或结构性上界。HHEM第二judge在9226共同claims有74.9%agreement/κ.50且高exposure仍差.04，不能由独立family判无共同偏差。NaiveTC .179→.222且recall近.4，支持本regime exposure-v引用覆盖的分账，不证明改retrieval已经实测或所有faithfulness只由exposure决定。短输出repair面板不与long grid混算；Gate/Revise/Reattribute TC .184/.197/.185对naive .168，保改善幅度而非无收益，未给统一所有repair胜负保证。§7单model/seed、reference proxy、leading-window位置-v数量混杂、人类校准缺失、未实际干预retrieval均保留。§5.6~45s局部任务/加235输出tokens非输入费免费，未给P99/完整profile；全输入/检索、judge/repair与独立支持核验计费，未复现。保原完整证据、分别验召回/被读支持与答复质量，不由标题Bounds或近相等分授smallmodel通用可靠性。6分标准必要支持/反侧足。 标准必要及具体仅报告R132通过；Ch76 2510-13975与RAGLog完整stage/实际最终输入链、Ch75预算已比，单4B char-prefix/source-proxy/TC新局部验证不授通用bound或实测retrieval改进，不假完整新协议NC，无正文/注。

### [Speculate with Memory: Lossless Acceleration for LLM Agents](https://arxiv.org/html/2607.12236v1)

exact-v1 §2将预测分为下一action、下一observation或二者链：分别趁actor/环境窗口提前执行候选，验证必须type及所有parameters exact match；Type1/3只静态白名单read-only action，写副作用明确排除，Type2只提前算actor不提交环境动作。白名单名称不自动保证真实导航/数据库快照隔离或无副作用；“lossless”仅限真实actor轨迹/验证合同不变且错误预计算不影响环境的分支，不推广任意stochastic tool/并发状态。Memory只供speculator：正负transition计数、带arg substring来源的episode+miss、confusion patterns；频次/episode成功不授当前动作正确，substring也不授安全来源。在线embedding与miss/模板维护仍有计算/费用，不因无辅助LLM称零成本。

§3 actor轨迹收一次replay、主要GPT5.4/网页GPT5mini，specGPT4.1mini、六suite配七memory配置，best-of-k同目标精确match，τ²跳turn0；step pooled不等task独立统计或任务成功率。Table2 k1 ALFWorld stateless16.3→Full40、Hotpot20.5→27.5，但网页Full不如简单episodic+miss；更多memory并非必好，volatile DOM index亦限制准确。§4.3实跑Hotpot300/ALF134补时延：Hotpot610speculatedsteps hit40%，称1.05×是分析speedup/892s相对19024s，不能冒全任务实测净倍率；ALF依外设delay2–20s，spec自身2.7s、小delay/API尾部/最后一步均可无省。Types2/3错预测还浪费actor call，k路费用与max隐藏窗口分账；论文历史美元单价不当当前报价，hosted硬件/precision与P99/SLO未披露。全部episode/embedding、并发spec/失败actor、验证及真实环境回归全费，未核实现/复现；权限、快照或质量/净费不合时禁prelaunch写入、保原串行actor和受控readonly预取，不由memory命中或纸面可重叠授完整安全/无损。6分标准必要支持/直接反侧足。 标准必要及具体NC R132通过；已有覆盖AGENT-WORKFLOW Ch81 learned-transition provisional/2606-25207、真实隔离分支及2511-00330完整双段，Ch78 readonly-v不可逆effect边界已比；只签采用的预测不提交、验证/后继失效与失败全费，不冒三memory/全部新hit实验已在书中，无正文/注。

### [SHEAF: Self-profiled Hardness Estimation from Answer-set Flux for Predicting Query Hardness in Graph-based ANN Search](https://arxiv.org/html/2607.12229v1)

exact-v1 §3.1–3.3用同index在两个固定浅beam w0<w1返回的top-k集合churn |R0△R1|/(2k)、kth-distance改善/原kth/mean-distance预测log最小达标beam；离线以有exact-kNN的query训练，线上提feature不用gold，不是全流程无监督。Prop0只界这两个probe之间recall变化的绝对值，不能由zero churn界更宽搜索的未来recall或证明已收敛；full distance features是缓解未开始区分的proxy，不是资格证书。Fixed-probe/相同heldout任务成本label控制比较，cost是离散ladder最小达标width而非wall-clock。预测≤w1返回probe、否则ceil到ladder，超ladder会退max，误预测仍可能不达target；不授逐query recall或硬延迟。

§4 CAGRA graph64/intermediate128与HNSW M16/efconstruct200、L2、k10、target .90/.95、ladder16–512，四image/text数据集；对不在ladder达标者right-censor并排correlation，.95分别40/1/670/1330未达，不能冒全query召回。相同浅16→24probe/50个half-fit/test分割，flux比online-LID或distance-only更相关（distance-only比1.05–1.54×），这是heldout log-width相关性，不是QPS净速/风险校准。§4.6直接反侧要求probe与operating beam有交叠、zero churn可过早，固定probe理论成本还假设W(w)=Θ(w)，不代表具体GPU/CPU两次probe免费。平台A10080GBPCIe/双EPYC7763、Ubuntu24.04/CUDA12.6/cuVS26.06与hostHNSW，precision/batch并发/完整墙时SLO未齐，未核代码/复现。ExactNN/label、离线模型、双probe/重新search和独立recall回归均费；index/embedding或支持漂移、预测/净预算不合时保固定beam/更宽检索与真实召回核验，不由churn小/高correlation批准所有RAG证据已足。5分标准必要支持/反侧足。 标准必要及具体NC R132通过；已有覆盖AGENT-RAG Ch76 Fidelity Synopses完整双段与KScaNN完整段：index/embedding身份、离线exact校准、per-query预算proposal/平均量尺非逐query保证及全费/固定配置退路已承载。双probe/churn区间界/新相关性只Report，不假全SHEAF已在书中，无正文/注。

### [RCWT: Measuring Task-Budget Displacement from Coordination Content in LLM Calls](https://arxiv.org/html/2607.12216v1)

exact-v1 §3.1以construction tokenizer cl100k_base固定u+c+r=W，原q=c/(W−u)不是全部窗口share p=c/W；u337/W4096时q90%实际p82.6%，reference只376tokens，不能把90%当所有provider实际分词占比。协调/technical reference都重复或前缀截断，角色/消息/tool schema为synthetic，构造使更多coordination挤走真实任务证据。§3.2 logistic等只描述样本曲线，cliff区域看过结果再增点；θ=W(1−p0)含instruction+reference，布局/事实顺序影响它，不是固有任务常数或普适context定律。

关键§4.1三API模型(Gemini2Flash/Haiku4.5/GPT4.1mini)每order20、两order40call，q90%有效八fact recall较base跌34.1/30.6/14.7pp，LLM judge原10项有2个floor/parser项剔除且保原分母。§3.3/4.3完整reference698constructiontokens、加coord使prompt增长、改为八字段JSON确定评分，每order5/每cell10call全对；per-call Wilson[.722,1]而非把80field独立抽样，15异质cell的150call/1200field不合并CI。该反侧排除不了更小干扰，且更换task格式、Gemini2.5替失效2.0，不是主实验原格式严格匹配；不能把主cliff独归语义interference、也不证明其为零。§5.2–6单task/重复call bootstrap只该prompt随机性、topical overlap/布局和协调类型未独立控制，外部packs非预注册复杂度梯度。模型内部硬件precision/完整费用/服务SLO未披露，未核artifact复现。构造/截断、provider全部调用/judge与独立任务回归计费；保任务证据/输出预算、另验coord实际收益，不由更短coord或漂亮curve授多Agent净值下降/普遍最佳比例。6分标准必要支持/直接反侧足。 标准必要及具体仅报告R133通过；Ch75工作集/完整budget公式及Ch22 accepted-v-effective交接已比，RCWT新truncation-v-intact/curve只该task与格式，不授通用coord harm或θ常数，不假新协议完整NC，无正文/注。

### [A Threshold Exceedance Framework for CBRN Uplift Evaluation in Frontier Language Models](https://arxiv.org/html/2607.12200v1)

exact-v1本次只采用评价统计与治理，不进入领域操作内容、场景或mitigation附件。§3.1/分组与material-uplift定义区分participant资格、任务范围、模型相对公开工具的增量和辅助signal；GroupA Day1无model/Day2有model，B仅无model，C仅有model，generative在组间比C对A1+B，revision在A内部配对。C0要求同一metric两种比较均过Bonferroni后.05显著且改善≥量尺范围10%；统计显著-v实际重要分开，不将10%分数涨幅当真实事件风险涨10%。辅助instruction/互动signal不等中心uplift，未越阈不证零风险，且该双条件选择是作者治理规则，不是天然必要充分发布标准。

§4.1–4.4可核recruit/vetting得到527 usable teams，按prior LLM经验试图平衡并不披露完整随机分配实现；评分为每plan4–6位technical/operational盲法专家，超disagreement再adjudicate、聚合为plan分，不能当4–6独立同分布trial。Day2 crossover还可能含练习/先前经验，不能把所有组间/配对差唯一归模型；subjective success likelihood并非真实执行率/总体部署风险。本文匿名pre-release reasoning model，不能映成当前具体发布；Table4辅助threshold caption与正文domain-specific阈值口径未齐，不照补统一数值。只保作者称有分域uplift信号并需进一步核验，不转述危险任务设计/内容、不以整体未越线授安全。公开样本/专家资格、缺失项与多重比较边界仍限此样本；未核原参与者数据/完整IRR/实现或复现，API硬件precision/SLO不适用统计框架且总评价费未披露。招募、双阶段评测、盲审/仲裁与独立复测均计费；资格、分配或量尺支持不足时保具体威胁/人类基线、独立审查与明确未决，不让辅助proxy/非显著结果替发布方承担实质风险判断。6分标准必要仅所述统计域支持/反侧足。 标准必要及具体仅报告R133通过；Ch72 capability/uplift→deployment/mitigation→residual-risk/owner完整闭环及FSF3已验证-v假设要求已比，双比较/幅度/专家量尺是局部统计治理协议，不升级发布通用阈或安全许可，不假完整TEC NC，无正文/注。

### [Decentralized Gradient Descent: Bottleneck Regimes and Budget Complexity](https://arxiv.org/html/2607.12172v1)

exact-v1 II-A/III-B/IV把LocalSGD计算-only与FullDGD计算+consensus分阶段：误差上界由初始误差、异质性/网络偏差、gradient noise和communication noise四项主导，分别选择η/γ与stage长度，不是只用一个decay率补全部瓶颈。成立域为每local μ-strongly-convex/L-smooth、固定非负对称doubly-stochastic connected W、条件零均值/一致有界二阶noise；可允许两noise相关但不能移到有bias压缩/信号依赖variance或非凸LLM。η需与γ/最小W eigenvalue共同稳定。DNR含真实全局optimum处heterogeneity/网络，非线上免费可观测；理论按上界Ebar收缩安排阶段，不把实际error低于某阈值就称知道最优mode。

II/IV原精确accuracy-budget联合问题承认不可解，后改为stagewise固定参数、保证bound缩Φ的比较，且排除consensus-only mode；Lemma4的Local-v-Full预算选择限这套bound/候选，不是所有通信协议全局最优。V关键50agent/K10 ring/一维quadratic、curvature[1,4]/local minima Gaussian、独立Gaussian示例，用闭式bias+cov算RMSE；对constant、gradient-noise-aware与comm-noise-aware schedule，令bg=bdgd=1把预算等同iterations，只支持toy条件的瓶颈切换曲线，不代表真实网络wall-clock/通信字节或GPU训练提速。constant会受heterogeneity floor，固定γ的gradient schedule后期遇comm noise，保该matched反侧但不泛任意架构。硬件precision/实测seedCI/系统SLO未披露且非该理论实验主张，未核全proof/实现/复现。参数/拓扑及噪声校准、全部阶段/通信/计算和独立真实训练回归都付费；假设或估计不合时保成熟固定mix/local-step与真实同步基线，不由上界最优或iteration曲线签去中心LLM通用扩展规律。6分标准必要支持/关键反侧足。 标准必要及具体仅报告R134通过；Ch36异构LocalSGD、LMT与参数/拓扑/真实通信分责完整链已比，specific strongly-convex stagebound/Gaussian ring未改变通用现实LLM调度，不假新DGD定理完整NC，无正文/注。

### [From Geometric Recovery to Causal Validation: A Reproducible Audit of Sparse Autoencoder Features, from Superposition Geometry to Causal Inertness](https://arxiv.org/html/2607.12166v1)

exact-v1 §6.1/6.4/9–10以toy h=Wx、ReLU(Wᵀh+b)输出和已知feature为参照：unsigned decoder-cosine匹配、feature-present时fired_frac、零code的ablation及按match sign强制code的steering分开。正向TopK/ReLU可让同一decoder轴与两个antipodal feature都高|cos|，encoder只为一侧选择；read-inert不等write-inert，强制带符号code是在人工干预接口中可用，不是自然encoder会产生该负code或真实概念已独立辨识。选择竞争导致的inert与结构antipodal分开，零效应还可能是初值已零、wrong sign或下游clip，不能用单一0当不存在特征。

关键§9 deterministic CPU/single-thread/foreachFalse/fixedseed重训128atom k4/k13，两SAE在22well-represented feature中recovered22/18却有2/3个不fire（坏SAE第4个随BLAS浮点边界），与早multithread计数不同不冒数值跨环境稳定；良SAE inert匹配cos .9997/.9998，故改好reconstruction也不自动修复read资格。对应signed-steer仍可高specificity；多feature共用atom的greedy碰撞应显式报告，不由一一matching掩盖。§11 GPT2small单hook/83手写concept×8positive/8negative、cos阈.5仅7match/1inert，CI宽，与toy真值/.9阈非同对象，不推14%普遍LLM比例。当前只采用read/write资格和局部反侧，未核全package测试/全部SAE或复现；CPU~3min只reference pipeline，完整真实LLM硬件precision/batch、seed/任务人口CI与SLO未齐。训练/签名匹配、encode、全干预和独立行为/迁移回归计费，保原activation与真实行为，不能让几何恢复、fired screen或steer成功独自批准解释忠实、monitor完整或安全控制。6分标准必要支持/直接反侧足。 标准必要及具体差额采用域PRE已独核通过，沿获批原稿实际SAVE/完整两肩与本人唯一note自读，root R136实际POST通过；已整合`WORLDVIEW-REPRESENTATION` Ch5，窄位释放，不重有效层。

### [AutoTrace: From Patches to Triggers via Agentic Interprocedural Exploration](https://arxiv.org/html/2607.12058v1)

exact-v1 III-A/F–H只采用code-agent取证/报告资格：VFC给定前后snapshot与候选critical values，输出是具名trigger statement，witness path是支持它的CPG data/control/call依赖，不把source/传播节点、crash或path本身混作定位结果。重复local slice与best-first跨函数探索只提候选；L1直接flow或限定L1b loop/guard、L4 contextual chain为admission，L2 guard及L3前后diff只校confidence、不能覆盖硬门失败。例外是resource leak缺deallocation无法由dataflow证，作者允许structural admission跳L1，不能宣全输出都有同类witness。CPG可缺macro/nested deref或真实path，静态可达/修复阻断不是动态可利用性或所有路径可行的证书。

IV-A/B在744C/C++ CVE/16CWE、Gemini3Flash+Joern pinned config，603有trigger/141无输出仍计miss。VulnHit75%与publishedVulTrigger69.8同line inclusion，FuncHit80.8更宽且可包含patch函数，不能混比；LLM+RAG在593共同样本71.0对37.8只该人口。关键IV-C共享graph/sink/gates的43共同完成depth≥2样本，agentic VulnHit18.6对4.7、function69.8对74.4，但deterministic arm换openweights verifier且完成筛选，不能唯一归Agent策略。360送synthesis的99%接受率不等全candidate precision；小25CVE组件消融不授全744独立组件因果。IV-E承认graph完整性与contamination、leak例外及最难深链失败；median42min/P90 13.8h与3h非完成timeout的阶段计时未完全同口径，不凭$0.65/23.2calls授低全成本。硬件precision/完整walltime分布/seedCI未齐，未核实现/漏洞复现。repository/CPG/slicing、所有搜索/验证/失败及独立测试全费；graph/版本支持不足时保原patch、可核witness与Unknown/人工审查，不由verifier/gate名字批准真实漏洞已证或修复安全。6分标准必要仅采用域支持/关键反侧足。 标准必要及具体仅报告R135通过；Ch78 preventive/effect/evidence与TypedClaim/12490完整witness链已比，VFC/CPG新局部资格与leak例外不升级全图动态可利用或必要充分证书，不假完整协议NC，无正文/注。

### [Designing Agent-Ready Websites for AI Web Agents: A Framework for Machine Readability, Actionability, and Decision Reliability](https://arxiv.org/html/2607.12056v1)

exact-v1 §4/5以页面可解释、动作可执行、决策证据/时效为三分责，baselineA对agent-readyB保主要产品/价格/库存/checkout任务，但B同时增加JSON/JSON-LD、aria/data标识、显式action/product IDs、证据文件/temporal与use-case字段；这不是仅改外观的单因素实验，也不能默认A/B机器实际可得证据量完全相同。Browser-use搭GPT4.1/Gemini2.5Flash/Grok4Fast、temp0/topP1、30step/最多3error，每trial重启server/临时browser profile；这些reset是作者条件，不是本次实际复现。

关键§5.3/6.1同五task×三model×两站×10run=300，双人据logs/JSON给PASS/PARTIAL/FAIL，PASS才strict、PARTIAL仅functional；严格74/150→134/150，χ² p<.001是此重复task/model格的关联，不把300次等作300独立新网站/问题或隔离每项markup/数据权限因果。B仍有错误产品/漏约束/错结论，baseline也有functional，不能由接口友好批准agent自主任务可靠。§6.4均step9.31→6.49与prompt tokens下降只所测交互工作，省step不等墙时/服务费用同幅下降；runtime/model/plugin版本、hosted硬件precision、完整input/output费用/seedCI/P99未齐，未核源码/运行复现。§9明确proof-of-concept/无组件ablation、跨域/真实站点未验。站点/structured数据制备、持续freshness、agent/错误重试和独立task验收全费；schema、可得证据/动作或时效失配时保原用户可读内容、稳定确定性接口与人工/原始事实核查，不以moreARIA或更短trace替业务约束与真实结果签字。5分标准必要支持/反侧足。 标准必要及具体仅报告R135通过；Ch78完整DOM/AX/program-state/实时对象身份与业务effect链已比，单站五task多字段bundle未隔离新通用机制，不假新A/B实验完整NC，无正文/注。

## 5. 缺口与下一步

本窗终态保留项（非普通可执行待办）：下列FTSS中心争议、17项跨日日期及四个具名历史/平台来源片均已隔离，不支持正面证据、Books或无遗漏断言。四来源片为SRC-GOOGLE-AI的Pubs Jul15论文历史事件、SRC-META-AI的Research/Publications Jul15历史片、SRC-MINIMAX的旧Agent技术Blog Jul15历史片、SRC-TENCENT-HUNYUAN官方“全部”Jul15历史片；原入口/实际停止与必要失败范围见§2。前三区接受能证明该历史片的官方目标日列表/公告或正文及日期，材料到达只重开相应来源/事件；Hunyuan另须先明确既有CUA平台限制合法解除或合法继续条件，不自行重试、换会话或API绕行。各项不是零命中，也不由当前Blog/新目录或访问失败替历史片授覆盖。FTSS及17DATE各自所缺证据和精确重开位置如下。

中心争议保留：[2607.12616 FTSS](https://arxiv.org/html/2607.12616v1)的Def2.1均值范数、Prop2.2与Alg1 RMS对象不一致，diag(2,1)严格Jensen反例由R111实核。缺精确勘误统一估计目标及rank/记忆审计成立条件或独立外部校准，现不采用中心保证、不入Books或正面安全/性能断言；不判全部有限经验结果虚假，不由印刷日判实质revision。接受这些公式/审计标签的原件纠正或独立验证后，只定点重开该家族受影响域。

本轮普通待办：无。R135已关闭最后两项标准必要及具体仅报告，R136实际核过六项新增正文/完整双肩/本人唯一note；新增96全部安全处置=56I/20owner、13NC、26Only、1H，窄位全部释放。Source有界收口与已验层复用，不重扫描或技术；same root R137 DAY已通过；本次完成态真实SAVE后仍由同root actualFINAL核验，不以普通待办0替独立验收。Hunyuan既有CUA Stop不重试/换会话/API绕行，不扩大为材料或URL被禁。

本窗外部日期保留（不作为确定候选/正面证据/Books/覆盖）：[2607.11940](https://arxiv.org/abs/2607.11940v1)、[2607.11953](https://arxiv.org/abs/2607.11953v1)、[2607.11889](https://arxiv.org/abs/2607.11889v1)、[2607.11945](https://arxiv.org/abs/2607.11945v1)、[2607.11990](https://arxiv.org/abs/2607.11990v1)、[2607.11975](https://arxiv.org/abs/2607.11975v1)、[2607.11967](https://arxiv.org/abs/2607.11967v1)、[2607.11964](https://arxiv.org/abs/2607.11964v1)、[2607.11951](https://arxiv.org/abs/2607.11951v1)、[2607.11948](https://arxiv.org/abs/2607.11948v1)、[2607.11944](https://arxiv.org/abs/2607.11944v1)、[2607.11937](https://arxiv.org/abs/2607.11937v1)、[2607.11919](https://arxiv.org/abs/2607.11919v1)、[2607.11916](https://arxiv.org/abs/2607.11916v1)、[2607.11906](https://arxiv.org/abs/2607.11906v1)、[2607.11898](https://arxiv.org/abs/2607.11898v1)、[2607.11893](https://arxiv.org/abs/2607.11893v1)。每项缺能限定完整BJT Jul15的历史公告/原始公开日；现有exact-v1提交与同DOI arxiv.content/findable registered联合界均跨日，不能截取目标日。11940/11953/11945与尾段11990–11937八项最早Jul14T00Z，11919最早Jul09、11916Jul07、11906Jul02、11898Jun16、11893May08、11889Apr27，各上界对应Jul15 registered；原字段逐项留[筛选记录](../_sources/daily-20260716/SUP_SCREEN_20261113.md)。旧月CL列表只导航/无逐项公告日，LGtimeout，canonical日CL/LG/CV cachemiss、export日同三入口400，实际范围见[旧入口](../_sources/daily-20260716/SUP_RAW_DATE4_LIST_PROBE_20261113.json)及[CL](../_sources/daily-20260716/SUP_RAW_DATE_LIMITED_CL_20261113.json)/[LG](../_sources/daily-20260716/SUP_RAW_DATE_LIMITED_LG_20261113.json)/[CV](../_sources/daily-20260716/SUP_RAW_DATE_LIMITED_CV_20261113.json)。这不是所有日期路径或材料被禁的断言。具名venue也未补足日证：QDEvo的ACM metadata Jul13出版与Aug13 online不齐、正文403；Braille的[ACL原页](../_sources/daily-20260716/SUP_RAW_DATE_VENUE_11893_EXACT_20261113.json)只有July月级；TAKE exactCrossRef429未无限重试。可接受替代是该identity历史官方day列表/公告或更早原始正文及公开日证，到达只重开对应日期层；现不请求Methods、更不记零命中。 最后还实际试了[官方advanced表单](../_sources/daily-20260716/SUP_RAW_DATE_ADV_FORM_20261113.json)的精确paper_id/announced_date_first：其明示公告仅年/月粒度；纠正from=to表单错误后，11940的[Jul14→15](../_sources/daily-20260716/SUP_RAW_DATE_ADV_11940_RANGE14_15_20261113.json)/[Jul15→16](../_sources/daily-20260716/SUP_RAW_DATE_ADV_11940_RANGE15_16_20261113.json)无结果不作日级排除，[月级正控](../_sources/daily-20260716/SUP_RAW_DATE_ADV_11940_MONTH_20261113.json)则命中精确身份但只给July2026，不能收窄跨日界，不为17重复同一月粒度查询。

窗外/资格分责（不扩本窗或自动补他日）：[PM-Bench12385](https://arxiv.org/abs/2607.12385v1)的[COLM根note](../_sources/daily-20260716/SUP_RAW_VENUE_COLM_OPENREVIEW_20261113.json)同身份/题摘，pdate Jul08T20:43Z=BJT Jul09，给07-10 Report的恢复线索，不评分/不Methods；[SC-Flow12171](https://arxiv.org/abs/2607.12171v1)的[TMLR根note](../_sources/daily-20260716/SUP_RAW_VENUE_TMLR_12171_20261113.json)odate Apr06/pdate Jul05均早，只排除本日，不擅定全球最早owner。[SymbOmni12042](https://arxiv.org/abs/2607.12042v1)已有[Jul13T18:07:38Z成功Pages部署](../_sources/daily-20260716/SUP_RAW_VENUE_ECCV_12042_EARLY_DEPLOY_STATUS_20261113.json)及[同sha原页](../_sources/daily-20260716/SUP_RAW_VENUE_ECCV_12042_EARLY_PAGE_20261113.json)的CB/SWI/induction-transduction/语言反馈最低核心；这证BJT Jul14项目核心公开，不证当时完整paper已公或Jul15 arXiv有重要增量。R97已实际独核该同核心/后paper角色：本日不重计同核心first、不评分或Methods，只给07-15 Report的BJTJul14项目核心恢复线索；后paper可为对应证据，不自动另算新贡献，不无限比较全仓/全文。

下面“无材料请求”及14项既有写入清单只描述原小时窗，不代替本轮来源与Books验收。

无材料请求。14 项新增机制均已写入正文：`2607.13037` 位于 Ch27“Provenance 必须追踪到派生记录与 token”；`2607.13068` 与 `2607.13095` 位于 Ch49“架构收益必须贯穿完整 Serving Pipeline”；`2607.13071` 位于 Ch75“Compaction 不能把 Partial Observation 提升为已确认事实”；`2607.13093` 位于 Ch52“Stateful Elasticity 必须迁移可验证的 Environment State”；`2607.13332` 位于 Ch36“Rollout 与 Update Pool 的边界可以移动，但 Policy Identity 不能漂移”；`2607.13359` 位于 Ch82“总 Cost 与 Wall-clock Latency 需要不同 Credit Assignment”；`2607.13389` 位于 Ch33“Post-training Compute 应先定位瓶颈，再选择投入位置”；`2607.13591` 位于 Ch77“共享 Memory 需要分离选择性写入、访问权与事实状态”；`2607.13640` 位于 Ch72“异构执行的 Attestation 必须证明跨 CPU–GPU 的 Dispatch Binding”；`2607.13716` 位于 Ch78“Approval 应绑定 Canonical Action Meaning”；`2607.13753` 与 `2607.14004` 位于 Ch66“Post-training 与 Agent Optimizer 都会改变 Evaluation State”；`2607.13988` 位于 Ch31“Tool-call Boundary 可以成为 Turn-level Credit 的状态切面”。其余 4 项的既有正文覆盖保持不变。

## 6. 复核

本轮复核者：`/root`（本日唯一非作者）

本轮结论：通过（same root [R137 DAY](../_sources/daily-20260716/REVIEW_20261113.md)实际日级检查通过，R1–R136已验层分层复用；新增96全部证据与Books安全处置=56实际整合/20owner、13具体已有覆盖、26仅报告、1中心H。当前114=原18+新增96，14每日源的实际范围/停止与17DATE及历史平台片隔离已核，普通Source/证据/Books/写位0。作者真实完成态SAVE、自读与机器检查后交same root actualFINAL核验；不预称该写后检查已通过，不授全渠道无遗漏或被隔离主张）

机械核验：当前V3校验通过；114候选=旧18+新增96，新增处置56整合/20owner、13已有覆盖、26仅报告、1暂缓，与逐项表一致。报告171个本地引用缺失0；真实baseline SHA不变，旧18完整行/原小时窗及整个启动§4含标题24843bytes连续保全，新增纯link标题/冻结日期接口有效。本日Report、sources与20个owner限定working diff --check通过；这是格式/路径和变更纪律检查，不替来源、技术或日级语义复核，不宣全库/index无其他历史修改。

以下为原小时窗历史复核：

复核者：`/root/july_evidence_crosscheck`（exact-v1 证据修复）与 `root`（非作者最终语义验收）

结论：通过

18/18 候选的 Method、Evaluation、Limitations、证明边界、具体 trade-off 与可执行回退均已逐项检查；候选分母、评分和 Books disposition 未被证据修复静默改变。

复核记录：

- 候选准入、评分、withdrawn 状态与 owner 沿用 `/root/aug21_31` 的既有独立复核，本轮未改动。
- Books 写后语义复核沿用 `/root/aug01_10` 的结果；本轮未修改 Books 或 Integration disposition。
- `/root/july_evidence_crosscheck` 重新打开 18 个 exact-v1 primary source，对 §4 的 Method、Evaluation、Limitations、证明/未证明边界和具体回退逐项修复并完成作者侧自检。自检确认各项都能定位到论文正文或 PDF 页码，且不再以摘要句、截断文本或通用 trade-off 模板替代 Source Review。

本轮证据修复自检通过；root 已逐项复读 §4，并确认修复后的证据边界与既有 Books Decision 一致。
