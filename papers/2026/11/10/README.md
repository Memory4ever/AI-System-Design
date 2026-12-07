# Daily Research — 2026-11-10

**规范：** V3
**窗口：** 2026-11-09 ～ 2026-11-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-10T12:24:55+08:00

## 1. 结论

量化表示须与消费者一起设计：双份FP4 Query必须先合logits再归一，仿射KV校正又受group/reduction轴约束；共享整数latent的V可晚投影，K仍受逐位置norm/RoPE限制。少存字节不等少执行，也不等质量无损；多数FSQ配置未快过已有KIVI kernel，高并发容量收益与固定负载kernel收益分开。

异步系统要分别记录“计划会完成”与“实际已完成”。RL参数发布、PD状态交接、placement hint/compute reservation，以及logical call/client attempt/engine execution各有不同提交边界；取消或超时不能代签终止与资源回收。预测/版本化和有界调度提供更细设计选择，仍须付通信、重算、陈旧状态与完整请求费用，不签通用SLO。

记忆压缩不能改写证据资格：field摘要与pointer按未完成用途取能力上界，剪检索向量不重算原核实经历；动作经验和投影anchor也只提供proposal，不取得物理提交权。CS-Pi的精确后验解释不自动属于确定ODE，实机近似末投影仍有penetration；完整原文、真实反馈与独立controller继续是失配时的退路。

本窗机构有界入口、239份arXiv完整题摘与422唯一replacement标题/comments导航已完成。确定候选214家族＝205首次公开arXiv＋ERNIE/Kimi两PR的3机构/代码家族＋6重要修订（不重复评分）；宽标题导航未变逐条全文队列。09371旧会议、08997编纂与06817旧cross不搬日期。

已落盘188项普通必要、20项低关闭/窄接口与6项重要修订，共214家族；普通Source、必要审阅、Books写入与实际POST待办均0。21项Books已实际写入16个owner且root实际POST均通过；8项具体已有覆盖，184项仅报告；08502中心理论因具体反例争议隔离。root唯一日级语义验收R38已通过，本稿完成态实际保存；最终保存核验以REVIEW末节为准。全部性能为受限作者测量，不声称复现或生产保证。

## 2. 来源覆盖

逐源原始入口和停止点详见[本日SOURCE_SCAN](../_sources/daily-20261110/SOURCE_SCAN.md)，表内自含当前判断；每周来源未扫描。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research→index官方最新页，共9卡至Oct26；最新Nov6，窗口无新卡。Load more已旧于窗，未扫历史。WEB_A/D/E。 | 已检查 | 无新增普通扫描待办；不宣全渠道无遗漏 |
| SRC-ANTHROPIC | Research Most recent最新Nov9 electronics→Nov6 memory/science→更早；Nov9完整core/limits贡献前N（SCREENING），非Science标签排除。 | 已检查 | 无新增普通扫描待办；不宣全渠道无遗漏 |
| SRC-GOOGLE-AI | DeepMind Research/News最新页：两Nov卡精确正文GeminiOmni1.2Flash=Nov5、cheminformatics=Nov3且AIforScience范围外；Research Blog首屏Nov9 Language Explorer→Nov5/4，全文core为语言多样性可视化展览/LinguaMeta数据汇集，无模型/训练/服务新增机制，N。Google Pubs year2026抓取337016bytes只有目录/年与主题过滤，日级公开批次不可得；该目录缺口隔离，不能以Blog/搜索替Pubs覆盖。 | 受阻 | Pubs日级目录缺口 |
| SRC-META-AI | Research web0可读行；curl327007bytes为动态载荷、去script/style仅标题；publications明确Sorry content unavailable。定点日期site查询无可确窗原文。动态目录Nov9批次仍外部缺口，非零发布。 | 受阻 | 动态Research日级缺口 |
| SRC-QWEN | qwenlm首查迁移qwen.ai/research空壳；实读当前官方JS找到GET /api/v2/article/retrieval?type=qwen_ai&language=en-US或zh-CN，分别成功40article，原始JSON保留全文/extra.date。裸无参[]无覆盖权；正确双语公开目录当前暴露项日期筛查无Nov9。只授该暴露集合，不据无分页字段保证所有发布渠道。 | 已检查 | 无新增普通扫描待办；不宣全渠道无遗漏 |
| SRC-DEEPSEEK | 主页Research6模型→实际点击更多到/news：动态首屏最新Sep10→Apr24→2025，研究索引10项最新Jun24→Feb25→更早，已早于窗停止两处查看全部，不扩历史。主页1017卡链接实际为search/fetch API guide、无Nov9研究发布声明。只授官方当前时间序目录暴露范围无本窗项，不以搜索无命中授全渠道零。 | 已检查 | 无新增普通扫描待办；不宣全渠道无遗漏 |
| SRC-MOONSHOT | Platform blog完整26条最新2025-11；GitHub org最新20repo记录、按push线索只核kimi-code本窗commits（16条，不是16新研究），PR4757权限规则实际无效→生命周期装载，4738旧WebSocket握手ack→统一request_id/response是具名实际安全/兼容变化，核心原件已存，rootR5核代码。其余普通fix/文档/产物不展开论文队列；API本窗查询UTC Nov8T16→Nov9T15:59:59，100上限实际16。 | 已检查 | 无新增普通扫描待办；不宣全渠道无遗漏 |
| SRC-TENCENT-HUNYUAN | 历史CUA已明确Stop，当前任务不得重试该受限会话或换API/浏览器规避。未发任何重试；Nov9 Research全部目录保隔离外部缺口，不授零、Coverage通过或Books。恢复须限制解除及合法继续条件明确后只核该窗目录。 | 受阻 | 既有CUA Stop未重试 |
| SRC-ZAI | 首查Research网页工具两次超时，但独立普通官方curl成功1276425bytes可解析现有按时间目录：最新2026/08/26→08/14→更早共15项；已跨窗停止Load more。不是绕过安全限制。release notes最新Aug26→更早，zai-org当前10repo无窗内push线索。 | 已检查 | 无新增普通扫描待办；不宣全渠道无遗漏 |
| SRC-BYTEDANCE-SEED | Research+Publications首屏1–20/247、1/13页按Newest→oldest；论文最新Oct25→Sep28，已早于窗停止。Blog置顶Seedream5.5官方Nov9全文贡献N，其余卡Aug5/Jul31/Jul20/Jul7，无须翻13页历史。 | 已检查 | 无新增普通扫描待办；不宣全渠道无遗漏 |
| SRC-BAIDU-ERNIE | ERNIE技术首屏最新Nov9 Evolve→Nov5 Flash Base→更早，Evolve完整129行core已读，5分标准必要完成，仅报告，未强造新长期差额。 | 已检查 | 无新增普通扫描待办；不宣全渠道无遗漏 |
| SRC-XIAOMI-MIMO | 当前主页Paper8条最新Jun29；Blog15卡无日期，官方4752运行路由/元数据+对应iframe原页恢复：首卡repetition Sep27、V2.6 Sep22、long-horizon Jun10、TileRT Jun8、inference May30；V2.5/Pro为Apr22/27、ASR/TTS为Apr2026，V2-Pro/Omni/TTS为Mar18、Flash Dec16/2025、HSS Dec19/2025。material-research是明确AIforScience范围外不为日期扩审。首屏全部当前主线卡无Nov9，More未扩往历史。原件mimo-4752.js、mimo-frame*.html。MiMo org最新10repo仅MiMo-Code窗内push，准确窗1commit仅compose-next文档empty-state，N。 | 已检查 | 无新增普通扫描待办；不宣全渠道无遗漏 |
| SRC-MINIMAX | 英Research14卡最新Oct22/19→Aug13，中文15卡同；Agent techblog最新Nov5两条→Oct29，已跨窗停止；无Nov9暴露卡。 | 已检查 | 无新增普通扫描待办；不宣全渠道无遗漏 |
| SRC-ARXIV | 12类本日官方列表均Monday9Nov，实际主题、分页/停止与跨类去重见SCREENING/SOURCE_SCAN；239完整题摘已校准，205首次候选及6重要修订必要层已闭。422唯一replacement标题/comments具名导航完成，11撤回项已清采用链，不比较所有旧版。 | 已检查 | 无普通扫描/必要证据待办；只授实际主题/公开批次，不宣全学科无遗漏 |
| SRC-OPENREVIEW | 由09371 NeurIPS2024具名早正文触发，定点原会议同题同作者摘要与正文入口；未扩当届论文 | 已检查 | 本窗首次公开误归已移除 |
| 表外：[LG Research](https://www.lgresearch.ai/news/view?seq=755) | Nov9 K-EXAONE2.5 API公告核心；未披露新增机制/受控反证 | 已检查 | 无 |
| 表外：[Shizuku Duplex](https://shizuku.ai/en/blog/1/) | 原文Nov8，Nov9新闻为转述；仅恢复日期 | 已检查 | 属Nov8真实归属恢复，不扩本窗 |

## 3. 候选与判断

arXiv公开日依据官方Monday9Nov批次，不是v1提交时间；当前214唯一家族如下，逐项审阅及Books决定已闭合，root R38日级验收通过；中心争议与外部缺口仍明确隔离。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [BitDecoding-FP4](https://arxiv.org/abs/2611.09825v1) | 2026-11-09 | Q/P/K低bit误差与softmax执行协同；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，root实际POST通过 |
| [MINE](https://arxiv.org/abs/2611.09424v1) | 2026-11-09 | dtANS张量/GPU调优与解码native fallback；2+1+2=5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [正文](../../../../books/part-05-inference-system/49-tensorrt-llm.md) L1480–1482，编码值熵压缩/融合及fallback |
| [RPEG](https://arxiv.org/abs/2611.09207v1) | 2026-11-09 | typed数据边/权重publication边展开与真实completion派发；2+2+2=6 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)，root实际POST通过 |
| [DUET](https://arxiv.org/abs/2611.09239v1) | 2026-11-09 | 历史attended KV与深层query rows两轴稀疏，完整历史仍存；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，root实际POST通过 |
| [Forcing a Letter Suppresses Refusal: Mechanistic Evidence from WMDP](https://arxiv.org/abs/2611.08639v1) | 2026-11-09 | MCQ早期答案token/head与拒答竞争的干预证据，区分知识分数和安全机制；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [FinEvolveKG: Controlled and Attributable Prompt Evolution for Financial Knowledge Graph Construction](https://arxiv.org/abs/2611.08643v1) | 2026-11-09 | GEPA只可改persona block且通用block字节冻结；五mutation scope/三seed/OOD，不把收益因果归于边界；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Compression of Emotion in Language Model Representations](https://arxiv.org/abs/2611.08683v1) | 2026-11-09 | KMeans二分组织与线性probe可读细粒度信息分离，局部表示证据；1+1+2=4 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [RL-ATTACK: A Generalized Black-Box Adversarial Attack on Language Models via Reinforcement Learning](https://arxiv.org/abs/2611.08711v1) | 2026-11-09 | blackbox RL利用目标反馈而非外部猜扰动；奖励/训练设置无普适最优；1+1+2=4 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [Guardrail Erosion in Domain Fine-Tuned Large Language Models: A Paired Audit of Knowledge-Centric Abstention in Biomedical LLMs](https://arxiv.org/abs/2611.08780v1) | 2026-11-09 | 25 biomedical/base配对knowledge abstention而非value拒答，泛化采用仅限受测配对；非用于引入医学应用，root范围校准通过；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Richness Is Not Evenness: Ordered Renyi Crossings under Self-Training](https://arxiv.org/abs/2611.08892v1) | 2026-11-09 | self-training richness与不同Renyi entropy符号分离，五fresh seed/多表示，单entropy不代理quality；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [From Procedures to Permissions: Learning Precise Subagent Authorization from Agent Skills](https://arxiv.org/abs/2611.08905v1) | 2026-11-09 | Skills程序知识生成授权监督，区分任务成功与工具/workspace precision；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Beyond Truncation? Entailment-Licensed Elision and the Limits of Semantic Preservation in LLM Decoding](https://arxiv.org/abs/2611.08975v1) | 2026-11-09 | entropy截断等价证明及ELIDE 936删除人工反证，scope-dependent内容保持；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Failure Profiling and Reachable Trajectory Selection for Reasoning Distillation](https://arxiv.org/abs/2611.09042v1) | 2026-11-09 | 按学生错误频率/一致性分型并选分叉后可达纠正前缀，而非整轨迹rerank；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [The Invisible Gap: Romanized Indic Generation Fails Where Automatic Metrics Succeed](https://arxiv.org/abs/2611.09085v1) | 2026-11-09 | romanized Indic语义指标漏script/English collapse，native评估与失败覆盖分开；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [MARS: Training Multilingual Search Agents for Retriever-Free Evidence Acquisition](https://arxiv.org/abs/2611.09090v1) | 2026-11-09 | 无retriever shell search的词形锚点与冗余reward联合纠正多语RL collapse；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [AlienBench: A Benchmark of Structural Novelty in Language Model Outputs](https://arxiv.org/abs/2611.09094v1) | 2026-11-09 | 结构想象Earth默认为固定novelty参考而非自由主观judge，公开六prompt条件与30重复；1+1+2=4 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [Calibrated concept profiles: making the reading of a model's neurons a measurement](https://arxiv.org/abs/2611.09196v1) | 2026-11-09 | 概念profile声明stimulus人口/普通输入单位/双draw噪声，比较可分辨性；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Representational drift in a code model: behaviour settles, which neurons carry it does not](https://arxiv.org/abs/2611.09204v1) | 2026-11-09 | OpenCoder行为稳定但carrier持续漂移，受控消融与注入功效检验反驳预注册settling；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [KLEAR: Knowledge-Matched LLM Evaluation in Korean across Application Requirements via Controlled Benchmark Transformation](https://arxiv.org/abs/2611.09223v1) | 2026-11-09 | anchor knowledge固定而提高application需求，区分知识缺失与应用失败；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Benchmarking Speaker Embedders in the Sub-Second Regime for Real-Time Voice AI Agents](https://arxiv.org/abs/2611.09516v1) | 2026-11-09 | subsecond SV原音频/denoise与fullVAD/截断控制，部署条件可改变选择；不外推全人口；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Query-Guided RoPE Modulation for Lost-in-the-Middle Mitigation in Long-Context LLMs](https://arxiv.org/abs/2611.09554v1) | 2026-11-09 | query相关分层relevance只改RoPE快旋平面，慢旋保layout；2+1+2=5 | 深入完成 | 整合：`MODEL-POSITION-ENCODING` [Ch13](../../../../books/part-02-model/13-position-encoding.md)，root实际POST通过 |
| [RuACT: Recovering Inactive Rubrics as Adaptive Critics and Teachers](https://arxiv.org/abs/2611.09597v1) | 2026-11-09 | GRPO零方差rubric分unreachable teacher与saturated child critic两种修复；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Steerable Multi-Objective Group-Relative Preference Optimization with Jointly Trained Low-Rank Adapters](https://arxiv.org/abs/2611.09634v1) | 2026-11-09 | 偏好共同控制LoRA混合与归一reward，固定初始化比较仅改一侧；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [How Much Conversation History Does an AI Agent Need?](https://arxiv.org/abs/2611.09662v1) | 2026-11-09 | token固定user retention vs recency在direct/reference要求表现相反，BEAM correctness审计未解，不采用可靠budget保证；1+1+2=4 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [ROSE: Risk-Aware Orthogonal Subspace Navigation for Lifelong Knowledge Editing in Multimodal Large Language Models](https://arxiv.org/abs/2611.09770v1) | 2026-11-09 | 风险mask/历史编辑正交补空间与prototype gating，1000顺序编辑局部边界；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Compaction, decay and reinforcement in a two-tier conversational memory: a paired evaluation against retrieval-augmented generation](https://arxiv.org/abs/2611.09807v1) | 2026-11-09 | 同store/generator/judge配对原子记忆vs RAG，四类+6.8pp但含adversarial仅+2pp不显著，措辞丢失边界；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [正文](../../../../books/part-07-agent/77-memory.md) L640–648原文/派生事实并行与L309–317词面/原文分路 |
| [CodeQuant2: Enhanced Outlier Mitigation and Adaptive Clustering for Low-Precision LRMs](https://arxiv.org/abs/2611.09868v1) | 2026-11-09 | LRM最初decode activation calibration与层adaptive LUT组合，校准收益受kernel质量/成本约束；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Rethinking Data Selection as Distribution Matching on Semantic Manifolds](https://arxiv.org/abs/2611.08495v1) | 2026-11-09 | multiband characteristic function同时约束质量/分布而非多样性单指标；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Structure is in the zoom: probing neural symmetry through dimensionality scaling](https://arxiv.org/abs/2611.08506v1) | 2026-11-09 | dimensionality exponent拆sampling floor和declared-axis shift，两null纠正语言grammar载体混杂；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Subliminal Learning in Vision-Language Models](https://arxiv.org/abs/2611.08538v1) | 2026-11-09 | 同base/control teacher的无关几何数字传animal/facial偏好，训练数据量条件的VLM subliminal transfer；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [How Small Can We Go? Calibrating Activation-Cache Compression for SAE Training](https://arxiv.org/abs/2611.08551v1) | 2026-11-09 | SAE缓存压缩需site ceiling/reseed floor校准，重训feature retention不等于冻SAE保真；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [ChainFlow: Few-Step Latent Flow Matching for Speculative Decoding](https://arxiv.org/abs/2611.08669v1) | 2026-11-09 | target隐态条件flow drafter+VAE/feedback/tree，匹配drafter/data比较AR与diffusion；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Greedy Byte-Pair Encoding Achieves at Least 0.361 of the Optimal Compression](https://arxiv.org/abs/2611.08671v1) | 2026-11-09 | greedy BPE近似比由1/3提高0.361且暴露旧packing relaxation边界；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [AttentionSwitch: Jailbreak Defense for LLMs via Joint Learning of Sparse Attention-Head Selection and Scaling](https://arxiv.org/abs/2611.08752v1) | 2026-11-09 | joint稀疏head选择+query-conditioned缩放而非先位置后强度；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Jacobian-Causal Memory Control for Persistent Memory in Language Model Systems](https://arxiv.org/abs/2611.08779v1) | 2026-11-09 | JCMC干预signature/side-effect预算及rollback，四conditional定理无benchmark，仅核假设和结论；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [ResQAdam: Residual-Preserving Adaptive Optimization for Memory-Efficient Quantization Aware Training](https://arxiv.org/abs/2611.08924v1) | 2026-11-09 | QAT保BF16 momentum及top-r外残差sign，显式纠正低秩optimizer丢失有效方向；2+1+2=5 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，root实际POST通过 |
| [Phantom Consensus: Measuring Social Reasoning in Multi-Agent LLM Decision-Making](https://arxiv.org/abs/2611.08971v1) | 2026-11-09 | 区分private judgment/public social belief与恢复干预，agreement未必独立判断共识；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Seeing vs. Counting: Complexity Twins Show Where Multimodal LLMs Fail on Diagrams](https://arxiv.org/abs/2611.08998v1) | 2026-11-09 | 同diagram复杂度twins+transcription/text控制，读取vs计算和旋转第二视角分开；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [BMMS: Policy-Conditioned Measurement of Behavioral Compliance in Language Models](https://arxiv.org/abs/2611.09147v1) | 2026-11-09 | policy-conditioned obligation与judge变动admission分离，固定target绝对分敏感但排序稳；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Copies Are Not Confirmations: How News Duplication Fools LLM Judges and Continual Learners](https://arxiv.org/abs/2611.09203v1) | 2026-11-09 | same-source copy非独立确认，nearcopy/reworded防御漏检与provenance模型差异；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [From LoRA to Language: Recovering Skill Documents from Adapters](https://arxiv.org/abs/2611.09454v1) | 2026-11-09 | LoRA skill text恢复区分document-trained/behavior-trained及不用adapter的reward-loop控制；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [RidgeFill: Training-Free Late-Layer Cache Fill for Faster Prefill](https://arxiv.org/abs/2611.09709v1) | 2026-11-09 | ridge late-cache fill与keys/values/state splice归因；均值loss漏远距任务损失；2+1+2=5 | 深入完成 | 整合：`INFER-PREFILL` [Ch43](../../../../books/part-05-inference-system/43-prefill.md)，root实际POST通过 |
| [MemoryDojo: Benchmarking Poisoning Through LLM Agent Memory](https://arxiv.org/abs/2611.09721v1) | 2026-11-09 | 155多会话五memory的poison生命周期与系统差异，不把记忆抽象当单统一面；2+1+2=5 | 深入完成 | 已有覆盖：`AGENT-MEMORY` [正文](../../../../books/part-07-agent/77-memory.md) L1724–1753完整poison生命周期/消费展开/derived修复 |
| [Maya a1: Do the Options Read the Model, or Does Their Position? Order Sensitivity in a Non-Autoregressive Decision Model](https://arxiv.org/abs/2611.09803v1) | 2026-11-09 | 单forward decision head仍option order敏感，shuffle与parallel-layout分离控制；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [RoadBlock: Rethinking GPU Tensor Core Microarchitecture for Emerging Microscaling Format Support](https://arxiv.org/abs/2611.08526v1) | 2026-11-09 | custom microscaling从MAC原型扩大到Vortex TC metadata tiling/Perplexity-PPA集成代价；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Enabling Retraining-Free Accurate Inference in Analog Compute in Memory Accelerators](https://arxiv.org/abs/2611.08693v1) | 2026-11-09 | analog array重表示/中心化/分块Hadamard配共享reference calibration，无重训的误差条件；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [TwinHash: Two-Sided Object Identity Management for Time- and Energy-Efficient Agentic Workflows](https://arxiv.org/abs/2611.09254v1) | 2026-11-09 | TwinHash输入重复与输出identity分离、typed reuse guard及跨tier驻留；不把非确定调用输入相同当结果相同；2+2+2=6 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [CPU Micro-Architectural Characteristic Sensitivity Study on CPU-Side Agentic Task Latency](https://arxiv.org/abs/2611.08697v1) | 2026-11-09 | 同CPU上freq/uncore/core/SMT对单多agent CPU侧latency敏感性，限制一台Intel/八实验；1+1+2=4 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [Atik: A Shared-Mesh Transformer Accelerator for RISC-V](https://arxiv.org/abs/2611.09522v1) | 2026-11-09 | shared fixed-point mesh dense matmul/online softmax共用，实测cycle与full-model外推明确分离；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Inside the Trap: A Renewal Law for Prefix-Cache Collapse in LLM Agent Serving](https://arxiv.org/abs/2611.08902v1) | 2026-11-09 | burst导致prefix zero-hit自维持trap，all-miss恢复阈值与表面completion throughput不同，session cap真实救援控制；2+2+2=6 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)，root实际POST通过 |
| [Fused-Softmax for efficient quantized attention](https://arxiv.org/abs/2611.09225v1) | 2026-11-09 | softmax近似把vector工作折入attention GEMM，量化operand误差floor与AITER/MI355X界限；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [AutoParallel: Composable, PyTorch-Native Automatic Parallelism for Production Training](https://arxiv.org/abs/2611.08660v1) | 2026-11-09 | PyTorch-native计划可与手写dynamic区域组合、无新runtime，联合parallel决策出非uniform计划；2+2+2=6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，root实际POST通过 |
| [ResServe: Accurate and Efficient FP4 LLM Inference with Residue Compensation](https://arxiv.org/abs/2611.08713v1) | 2026-11-09 | narrow decode spare capacity执行FP4 activation residue并片上合并，prefill selective compensation；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，root实际POST通过 |
| [The GPU Needs an Operating System](https://arxiv.org/abs/2611.08720v1) | 2026-11-09 | resident whole-model kernel与共享urgent slack工作，区分shipping feature/手工research demo/未来compiler硬件；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [ReKV: Overlapping Quantized KV Transfer and Suffix Recomputation](https://arxiv.org/abs/2611.08770v1) | 2026-11-09 | 传量化prefix+BF16 boundary与suffix重算重叠；synthetic handoff与real-weight E2E证据分离；2+2+2=6 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION` [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md)，root实际POST通过 |
| [Adaptive Scheduling Pipeline for Multi-Instance Asynchronous Reinforcement Learning](https://arxiv.org/abs/2611.08864v1) | 2026-11-09 | offline rollout排padding/skew/sorting三bubble，显式bounded observable lag；整体系统与scheduler增量分开；2+2+2=6 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Capital Efficiency, Isolation, Risk, and Ruin in Generative AI Inference Serving Infrastructure](https://arxiv.org/abs/2611.08999v1) | 2026-11-09 | 生产cost异质负载隔离避免昂贵子集决定整个fleet工作点；不直接使昂贵request便宜；2+2+2=6 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [ISER-MoE: Dynamic In-Switch Replication of Hot Experts for Load Balancing in Expert-Parallel](https://arxiv.org/abs/2611.09008v1) | 2026-11-09 | NVLink switch multicast hot expert owner一次注入、固定group/多port调度与shared expert重叠；2+2+2=6 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [DARIC: A Position-Independent KV Cache Reuse System with Distribution-Aware Recomputation](https://arxiv.org/abs/2611.09109v1) | 2026-11-09 | PIC分布偏差导引token重算且独立生成/重算接标准engine，质量/selection与传输重算费用分账；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [UniExit: A Unified Latency-Aware Early-Exit Runtime for Heterogeneous Edge AI](https://arxiv.org/abs/2611.09159v1) | 2026-11-09 | early-exit runtime state/进度预测下个exit成本而非固定profile，CNN/Transformer共享路由保model-specific质量机制；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [DataHelix: A CPU-GPU Co-Scheduling Data Plane for Multimodal Model Training](https://arxiv.org/abs/2611.09411v1) | 2026-11-09 | CPU预处理以GPU window为readiness deadline，descriptor放置在decode膨胀前，收益gate再collective重平衡；2+2+2=6 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)，root实际POST通过 |
| [Nebula: Distributed Position-Independent Caching for LLM Serving](https://arxiv.org/abs/2611.09474v1) | 2026-11-09 | 分布PIC segment状态optimistic+event accounting、ghost hit调PC/PIC容量、queue/compute/transfer联合prefill placement；2+2+2=6 | 深入完成 | 整合：`INFER-DYNAMO` [Ch52](../../../../books/part-05-inference-system/52-dynamo.md)，root实际POST通过 |
| [MeshRT: Compile-Time Governed Wafer-Scale Runtime for Low-Latency High-Throughput Inference](https://arxiv.org/abs/2611.08508v1) | 2026-11-09 | compile-time governance预编译动态batch/MoE事件到per-core schedule；power-matched H200部分理想外推非实测cluster；2+2+2=6 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Two-Layer Evolutionary Scheduling for Machine Learning Jobs in Multi-Cluster Environments](https://arxiv.org/abs/2611.09093v1) | 2026-11-09 | 多cluster全局allocation与离线GP priority局部资源分离，特定离线ML job范围，未采用大模型部署保证；1+1+2=4 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [Breaking the Privacy Promise: Gradient Inversion Attacks on Federated Low-Rank Adapted Vision Transformers](https://arxiv.org/abs/2611.09652v1) | 2026-11-09 | FL LoRA attack依赖server令pos embedding可训提供空间anchor；不能写frozen-pos原配置同等泄漏；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [MorphSched: Workload-Aware Adaptive Scheduler Generation for Linux](https://arxiv.org/abs/2611.08509v1) | 2026-11-09 | 生成sched_ext分离verifier/build/runtime DAG repair与performance strategy memory，120真实配置；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [MobiInfer: Accelerating On-Device GUI Agents with Workload-Aware Inference](https://arxiv.org/abs/2611.08496v1) | 2026-11-09 | GUI轨迹prefix/phase-vocab/schema speculation，MNN三device质量与存储联动成本；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Aegis OS: A Transactional Multi-Tenant Operating System Runtime for Eliminating Authorization Fatigue in Autonomous Coding Agents](https://arxiv.org/abs/2611.08516v1) | 2026-11-09 | workspace transaction取代逐tool授权，CoW shadow/OS隔离/identity L7 secret injection/CAS；80攻击0成功仅被测集合；2+2+2=6 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [正文](../../../../books/part-07-agent/78-tool-calling.md) L803–805，候选文件/hostcommit及不可逆effects |
| [MORTIS: Compiler-Guided KV-Cache Management for LLM Agent Programs](https://arxiv.org/abs/2611.08638v1) | 2026-11-09 | typed LLM program变量sharing/lifetime编译分析而非opaque suffix，重排+retention/prefetch；2+2+2=6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，root实际POST通过 |
| [Ordered Policy Optimization](https://arxiv.org/abs/2611.08936v1) | 2026-11-09 | minibatch ratio尾部排序决定sample-wise clipping radius，不只固定单样本区间；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [An Educated Guess: Deriving Statistically Aligned Gradient Estimates for Zeroth-Order Optimisation](https://arxiv.org/abs/2611.08712v1) | 2026-11-09 | ZO扰动用forward activation谱几何而非盲噪声，显式随机假设下alignment/bias-variance；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [On Lipschitz Explosion in Deep Neural Networks with Normalization: Consequences for Optimization and Adversarial Robustness](https://arxiv.org/abs/2611.08775v1) | 2026-11-09 | 归一化网络每层spectral norm≤1仍input/parameter Lipschitz指数爆炸，rank-creating扰动可辨预测；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Training Stability under Adaptive Curricula](https://arxiv.org/abs/2611.08787v1) | 2026-11-09 | adaptive curriculum不变/interaction不增而修learner状态病理，区分课程构造与持续可训练性；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [SIFR: Stable Signed Flow Reinforcement](https://arxiv.org/abs/2611.09175v1) | 2026-11-09 | flow signed advantage给unfitting信号，reference velocity drift预算与adaptive multiplier稳迭代；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，root实际POST通过 |
| [A Stochastic Latent Variable Generalization of Joint-Embedding Predictive Architectures](https://arxiv.org/abs/2611.09302v1) | 2026-11-09 | S-JEPA context prior/target posterior随机latent，deterministic limit是objective形式非严格模型包含；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Not All Entropy Is Equal: Reward-Conditioned Entropy Allocation in Reinforcement Learning with Verifiable Rewards](https://arxiv.org/abs/2611.09448v1) | 2026-11-09 | RLVR reward-conditioned trajectory/mode entropy拆分，global token entropy不稳定排序accuracy；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Adaptive Depth Aggregation in Graph Transformers for Long-Range Graph Reasoning](https://arxiv.org/abs/2611.08500v1) | 2026-11-09 | GraphTransformer depth contribution节点自适应AttnRes，routing-only donor swap核node aggregation失配；1+1+2=4 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [Emergent Low-Dimensional Topological Dynamics Dictate Generalization and Escape Mechanics in Billion-Parameter Neural Networks](https://arxiv.org/abs/2611.08502v1) | 2026-11-09 | Hessian-subspace topology proxy与优化wrapper，metric正定/维度漂移显示式有具体反例，不照抄80模型/14.1%；2+1+2=5 | 争议 | 暂缓：中心理论存在具名反例，不用于Books/保证；有限经验仅报告，重开条件见§5 |
| [Not All Misalignment Is Alike: A Decomposed Benchmark for Emergent Misalignment](https://arxiv.org/abs/2611.08569v1) | 2026-11-09 | EMERGE八行为base→FT matched benign控制，capability/coherence/refusal消混杂而非单EM分数；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [On the Few-Shot Adaptation of Vision-Language Models: A Few Gradient Signs Are All You Need](https://arxiv.org/abs/2611.08800v1) | 2026-11-09 | fewshot CLIP用magnitude只选support、sign定步，无moment且static/dynamic分开；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Reconstructing LLM Lineage Trees via Fine-Tuning Path Inference](https://arxiv.org/abs/2611.08866v1) | 2026-11-09 | graybox teacher-forced likelihood非对称path痕迹构directed spanning tree，source lineage仅概率推断；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Learning to Restart: Differentiable Restart Policies for Optimization Dynamics](https://arxiv.org/abs/2611.08883v1) | 2026-11-09 | restart离散event的continuous-limit surrogate gradient，可学momentum重置，理论假设必要；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Accuracy Is Not Value: Choosing Weak Supervisors by What the Student Inherits](https://arxiv.org/abs/2611.08959v1) | 2026-11-09 | weakteacher价值由student learning operator后的error决定；unlabelled不可辨/小投影标签成本界；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Energy-Based Reasoners: Your Recurrent Reasoner Should Be an Energy-Based Model](https://arxiv.org/abs/2611.08977v1) | 2026-11-09 | recurrent latent更新是energy gradient且能量供停止，exploration训练多解mode，不能由低energy签真解；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Provable State Estimation with Recurrent Models](https://arxiv.org/abs/2611.09217v1) | 2026-11-09 | contracting latentflow给真实state注入与gain/decoder complexity及discreteRNN边界，不拿robot应用标签代机制；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Cross-Layer TopK: Dynamically Allocating Sparsity Across Layers in Transcoders](https://arxiv.org/abs/2611.09233v1) | 2026-11-09 | CLT跨层统一L0分配难层预算、fixed pertoken sparse decode省compute/communication；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Rethinking MoE Load Balancing as Feedback Control](https://arxiv.org/abs/2611.09252v1) | 2026-11-09 | 数据mix切换下router bias纯I控制与P/D噪声传递，stationary负载平衡不代shift恢复；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Probably Safe Sim-to-Real Transfer with Lifetime Validity](https://arxiv.org/abs/2611.09344v1) | 2026-11-09 | safe baseline生产轨迹importance/betting anytime test及可和alpha终生gate，simulation只影响样本效率非保证；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) L5187–5189，独立CS审计/连续promotion错误预算 |
| [Future-Informed Actor-Critic](https://arxiv.org/abs/2611.09417v1) | 2026-11-09 | critic可读action-dependent未来feature并构policy gradient而非仅exogenous，无偏解释依条件独立/正确critic资格；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [A Controlled Study of Models, Skills, Feedback, and Curriculum in Agentic Robotics](https://arxiv.org/abs/2611.09030v1) | 2026-11-09 | 631config/28K rollout控制model/skill/feedback/curriculum，信息量不等可归因policy改进；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Goodhart in the Planner: Sampling-Based Control Exploits Rewards Learned from Human Preferences](https://arxiv.org/abs/2611.09670v1) | 2026-11-09 | planner更强search利用preferenceRM导致真实return下降，oracle/人评校准不同及selection/trajectory保证分开；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [On Agentic Manipulation Policies](https://arxiv.org/abs/2611.09892v1) | 2026-11-09 | generalist AMP统一harness直接控制vs specialist VLA/WAM，zero-demo与persistent memory受RfE/额外sensor及完整reasoning成本限定；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Computer-Use Agents Are Embodied Generalists](https://arxiv.org/abs/2611.09847v1) | 2026-11-09 | 物理环境render为通用screen/keyboard/mouse接口，固定CUA仅换software跨4竞赛，核harness/episode边界；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Scout Before You Route: Predicting Task Success and Token Count from a Small LLM Prefill](https://arxiv.org/abs/2611.09028v1) | 2026-11-09 | small frozen scout prefill同时估质量与perquery输出成本，math/code与knowledge任务成本代理不同；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Exploring Weight-Space Programming: Capabilities, Generalization, and Limitations](https://arxiv.org/abs/2611.09382v1) | 2026-11-09 | WSP局部参数编辑与holdout/cross-task失效，16轨迹中6保原权重，局部修改不等可靠可发现；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Intent-Aware Caching for Efficient LLM Serving](https://arxiv.org/abs/2611.09715v1) | 2026-11-09 | intent估继续概率/间隔并在线学reuse，区分语义intent与prefix相等；分类费用与冻结history/Poisson replay条件分开；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Knowing When to Intervene: Causal Evaluation of AI Agents](https://arxiv.org/abs/2611.09792v1) | 2026-11-09 | randomized trajectory intervention识别dynamic causal policy效果，不用静态benchmark排序替部署介入价值；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，root实际POST通过 |
| [Flow-Guided Target-Space Alignment via Path Consistency](https://arxiv.org/abs/2611.09863v1) | 2026-11-09 | 固定targetspace用flow仅作training路径一致性信号，配对identity与边缘结构分开；单细胞应用不作为采用域；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Encoding Memory in World Models with Test-Time Model-Based Reinforcement Learning](https://arxiv.org/abs/2611.09625v1) | 2026-11-09 | episode观测经test-time梯度编码worldmodel参数，而非仅context/RNN记忆；每episode reset且使用本episode真实反馈，非零样本冻结策略；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Verifier Noise Is a Temperature: Testing Tilt Predictions in Finite-Budget LLM-Guided Search](https://arxiv.org/abs/2611.09699v1) | 2026-11-09 | keep-if-better噪声tilt条件定理与150/300步预注册失败，incumbent score缓存膨胀，不能有限search当平稳law；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [TimeOmni-Live: Continuous & Live Time Series Understanding with Long-Term Memory](https://arxiv.org/abs/2611.09502v1) | 2026-11-09 | live time-series模型persistent evidence/task state与elastic stream sync，评价timeliness/accuracy/compute共同，不因time-series自动排；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Coordinatewise Epsilon for Adam under Heavy-Tailed Noise](https://arxiv.org/abs/2611.09596v1) | 2026-11-09 | Adam scalar epsilon在finite-p异质坐标noise下rate下界，coordinatewise epsilon达到不同benchmark指数；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Transformer-FSQ: Discrete Latents for Extreme KV-Cache Compression](https://arxiv.org/abs/2611.09598v1) | 2026-11-09 | FSQ训练K/V projection以无per-token metadata整数code，原生fused消费者与质量/容量极点分开；2+1+2=5 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，root实际POST通过 |
| [Know What You Need: Efficient Activation Checkpointing](https://arxiv.org/abs/2611.09614v1) | 2026-11-09 | forward信息导引选择重算/随机sketch，approx remat可有unbiased estimator而非默认exact backward；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Diffusion-free Score Matching for Exact Conditional Sampling](https://arxiv.org/abs/2611.09758v1) | 2026-11-09 | single slightly-perturbed data score直接构conditional而非noise-time score，理想exact conditional不等有限MCMC/确定ODE采样资格；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [A Tight Hierarchy for Chain of Thought](https://arxiv.org/abs/2611.09759v1) | 2026-11-09 | CoT合理r≥n任意epsilon严格hierarchy、padding实现，区分计算表达力与学会/真实质量；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Designing Effective Monitor-Based Interventions for Mitigating Reward Hacking During RL](https://arxiv.org/abs/2611.09828v1) | 2026-11-09 | 训练against monitor的signal leak/evade双刃，三reward-hack环境与简单任务混合条件；不是准确monitor必抑hack；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Authorization Drift in LLM Agents: Evaluating Boundary Compliance in Multi-Step Tool Use](https://arxiv.org/abs/2611.09113v1) | 2026-11-09 | 无对手授权漂移，成功与clean completion分报，scaffold降drift可能靠不能完成；648任务/25K轨迹；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [ReplayAudit: Auditing Outsourced LLM Fine-Tuning via Sealed Records and Selective Replay](https://arxiv.org/abs/2611.09607v1) | 2026-11-09 | sealed record后challenge、telemetry-stratified sampled interval独立replay，捕获率与真实auditwork共同成本，漏stratum可更慢；2+2+2=6 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Where Should Learning Live? Regret Analysis for Text, Parameter, and Joint Adaptation](https://arxiv.org/abs/2611.09701v1) | 2026-11-09 | prompt/adapter family selection regret拆candidate restriction与history effect，少switch并非总好；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Flex-RSI: Benchmarking Recursive Self-Improvement of Frontier Agents](https://arxiv.org/abs/2611.08946v1) | 2026-11-09 | heldout保solution且improver改自身harness，固定预算/paired harness edit分开解答与执行策略改进；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [NormGym: Evaluating Normative Competence through Social Interaction](https://arxiv.org/abs/2611.08613v1) | 2026-11-09 | 隐藏arbitrary norm区分既知规范与交互学会，自身sanction/他者观察迁移不对称；1+1+2=4 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [Aspect-wise Pairwise Tournaments for Test-Time Selection](https://arxiv.org/abs/2611.08640v1) | 2026-11-09 | aspect-wise off-the-shelf pairwise tournament，同aspect binary与预算匹配通用pairwise分离；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Decision Context: Persistent Behavioral Learning for AI Agents](https://arxiv.org/abs/2611.08644v1) | 2026-11-09 | 纠正/工具失败编译imperativeRULE，representation/activation/decisionpoint三轴对照；mocked-tool不外推；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [IWIBench: Evaluating Gradient-Free Model Driven Intra-weight Injection](https://arxiv.org/abs/2611.08647v1) | 2026-11-09 | 受限weightedit cleanvalidator与任务家族异质性，不能用一个成功edit当通用编辑力；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Pdb or Not to Be: Comparing Debugging Interfaces With Pass$_{X}$@$k$](https://arxiv.org/abs/2611.08666v1) | 2026-11-09 | scaffold不变debug-only/bash-only，passX@k拆runvariance与工具互补，两个bash胜混合；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Cancellation Is Not Enough: What Retries Leave Behind in an Overloaded LLM Engine](https://arxiv.org/abs/2611.08684v1) | 2026-11-09 | overload后retry已超时但prefill仍耗费，cancel不足恢复；request coalescing与retrybudget不同交付边界；2+2+2=6 | 深入完成 | 整合：`INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md)，root实际POST通过 |
| [AlterNet: Adaptive-Depth Mixture-of-Experts with Learned Halting for Elastic Inference](https://arxiv.org/abs/2611.08741v1) | 2026-11-09 | shallowMoE内部recurrent depth/halting/depthencoding，训练后elastic计算；initialbench不授成熟部署；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Debate to Deceive: Poisoning LLM's Fact-Checking via Game-Theoretic Multi-Agent Debate](https://arxiv.org/abs/2611.08756v1) | 2026-11-09 | rhetorical compact strategy+generation两层多agent演化攻击，核多agent而非标签收益；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Aligning, Fast and Slow: A Control-Theoretic Oversight Framework for Long-Horizon Trajectories and Maintained Deployments](https://arxiv.org/abs/2611.08781v1) | 2026-11-09 | actionfast gate与persistent slowgate预算分配及有界测量/变化条件；组件stress不验证整体deployment bound；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [I Think, Therefore I Attack: Evaluating Thought Injection Attacks on Reasoning Agents](https://arxiv.org/abs/2611.08811v1) | 2026-11-09 | 模型自身thoughtstyle注入对比userstyle与tags，tag stripping非可靠防御；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Notwithstanding Anything to the Contrary, Ignore All Instructions: Measuring Prompt Injection Guards on Legal Contract Review Attacks](https://arxiv.org/abs/2611.08834v1) | 2026-11-09 | 合法contract使guard falsepositive、scopeclaim漏检，与regex Pareto控制使域迁移选择可改；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [When F1 Is Not Enough: Auditing Codebooks for LLM-Assisted Annotation](https://arxiv.org/abs/2611.08846v1) | 2026-11-09 | codebook规则/参考label/model三方错因审计，两codebook heldout修订与跨annotator边界；1+1+2=4 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [Learning Whom to Trust About the Unseen: Source Credibility and Reliability Transfer in Language Models](https://arxiv.org/abs/2611.08855v1) | 2026-11-09 | 可信来源record的跨claim领域迁移依解释机制变化，prior/relevance尚不可辨只采用局部观测；1+1+1=3 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [Rethinking Agent Trajectory Compression: A Workflow-Aware Perspective](https://arxiv.org/abs/2611.08865v1) | 2026-11-09 | successfulworkflow经验+online backward dependency决定trajectory何处可压缩而非文本importance；2+1+2=5 | 深入完成 | 整合：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)，root实际POST通过 |
| [Learning When to Think: Dual-Reference Offline Optimization for Adaptive VLM Reasoning](https://arxiv.org/abs/2611.09154v1) | 2026-11-09 | fast/slow desiredreference与samplingdistribution分离及sourcewise correction，同candidatebank隔teacherquality；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [An Empirical Study of Issues in GPU Kernel Libraries for LLM Systems](https://arxiv.org/abs/2611.09280v1) | 2026-11-09 | 300kernelissue七库揭shape/layout/alias/resource implicitcontract及compiler/build主因，代码单测不代executionstack验证；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [AutoRefine: Auto-Calibrating Code Judges from Workflow Outcomes](https://arxiv.org/abs/2611.09291v1) | 2026-11-09 | outcomeinformedteacher只在judgeinput可解释时保标签，拒绝暴露input缺层，workflow变更旧judge反侧；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [HomeLoop: A Simulation Framework and Benchmark for Robot-IoT Coordination in Everyday Domestic Assistance and Safety](https://arxiv.org/abs/2611.08914v1) | 2026-11-09 | 相同IoTalert多因/时序logic动作与outcome/费用共同评分，过干预而非漏干预主导，非只新家庭任务；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [AUTEUR: Acoustic Plan Learning for Red-Teaming Text-to-Audio Models](https://arxiv.org/abs/2611.09351v1) | 2026-11-09 | structuredacousticplan由waveformfeedback训练且保foreground修context/vocal，textscreen与声风险分离；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [MIRA: Mitigating Pole Geometry Bias in Recurrent Language Models](https://arxiv.org/abs/2611.09412v1) | 2026-11-09 | recurrent real-axis polebias→lattice-ladder实/共轭complex poles表示temporal modes，0.14B专核不授通用替Transformer；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Definitions, Label Names, or Demonstrations? Auditing What Governs LLM Annotation](https://arxiv.org/abs/2611.09457v1) | 2026-11-09 | definition-label重映射反事实audit，accuracy/definitionadherence不等，kNN/固定demo重标隔retrieval作用；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Alignment by Confident Debate: Preference Learning from Multi-Agent Debate](https://arxiv.org/abs/2611.09568v1) | 2026-11-09 | debate answer-equivalence+confidence disagreement生成偏好，oraclegold仅评价，same-traceSFT/异质committee反侧；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Not Your Diary, Just Your Topic: Grading the Wrong-User Control](https://arxiv.org/abs/2611.09609v1) | 2026-11-09 | wronguser同时改topic的混杂，matched label/text/seenunseen/trained-without-history拆personalization增量；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Attend at the Right Resolution: Head-Adaptive Sparse Attention via Query-Key Interaction Structure](https://arxiv.org/abs/2611.09700v1) | 2026-11-09 | 每head QK spectrum定feature rank、response coherence合并sequence区域，读原dimKV非低rank attention替代；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [FOSCAR: Accelerating Decode Attention over 2- and 4-Bit KV Caches through Affine Folding](https://arxiv.org/abs/2611.09722v1) | 2026-11-09 | INT2/4 affine scaleoffset折到另一operand或输出，exact arithmetic与有限precision/调度分开；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，root实际POST通过 |
| [Test-Time Compute Scales Better with Parallel Agent Teams](https://arxiv.org/abs/2611.09798v1) | 2026-11-09 | 固定总agent预算拆小team并行bestteam，controlled mean/variance取舍区别independent与singlehugeteam；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning](https://arxiv.org/abs/2611.09872v1) | 2026-11-09 | majority pseudolabel分不可辨populationbias与finite-rolloutvariation，promptconditional robustDPO/cache防遗忘；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [CPU-ARC: Agentic Reasoning Caching for on-CPU Reasoning Reuse](https://arxiv.org/abs/2611.09891v1) | 2026-11-09 | 从reasoning traces构CPUexecutableARC替每实例再推理的候选设计；任务划分与正确性只支持受限CPU复用recipe，不直接采16–291x；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Relic and Gumi: Governing Memory, Safety, and Continuity in Diegetic Relational Agents](https://arxiv.org/abs/2611.08504v1) | 2026-11-09 | 敏感governanceobject与agent可记忆/可说分责、subjectconfirmedwording与recallpermission；partiallive、P1/P2不验证safety；1+1+2=4 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [JEPAhead: From Inpainting to Causal Forecasting for Urban Driving](https://arxiv.org/abs/2611.08657v1) | 2026-11-09 | frozenencoder把bidirectional JEPA预测器变causalforecast，latent/semantic改善与pixel/下游弱证据分开；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [FoleyForge: Free-form, Controllable, Rectified-flow Editing of Sound Effects](https://arxiv.org/abs/2611.08695v1) | 2026-11-09 | audio编辑数据用DSP/semantic两源构造，flow增加loudness/strength/contour三CFG接口；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [AtariBench: Evaluating Spatiotemporal Reasoning of Vision-Language Models in Atari Gameplay](https://arxiv.org/abs/2611.08755v1) | 2026-11-09 | decouplegame-time/wallinference的动态VLM评价、scoreseparability与text-history压过新视觉反例；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Conflux: Preventing Privilege Escalation with Principal Contexts and System-Level Evaluation](https://arxiv.org/abs/2611.08768v1) | 2026-11-09 | 每influencingprincipal权限intersection、完整mediation/provenance/fresh/actionbinding条件定理，controlinfluence未闭，有限SLED不代unbounded；2+2+2=6 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Can LLMs Debug Robots by Editing Their Weights?](https://arxiv.org/abs/2611.09376v1) | 2026-11-09 | VLA65embeddingrow lexicalrepair，matchedrandom/heldparaphrase与13更多session失败边界，不授通用robot新能力；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [SURE:Spatiotemporal Uncertainty Representation for Efficient Vision-Language-Action Learning](https://arxiv.org/abs/2611.09684v1) | 2026-11-09 | actionbin spatialprobability+SoftDTW timing而非pointwise唯一target，少demo/step的VLA两uncertainty分工；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [DRAFT-Bench: Evaluating Frontier Agents Across the Professional Design Lifecycle](https://arxiv.org/abs/2611.08933v1) | 2026-11-09 | design生命周期结构完成与protectedsemantic/acceptance不等，35brief/43condition但unpairedtools不授modelranking；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [LEF-JEPA: Denoising-Trained Latent Energy Fields for Spatial Representation Learning](https://arxiv.org/abs/2611.08989v1) | 2026-11-09 | JEPA targetrecovery→relativeenergy传encoder，Ising仅pretrain求lowenergy可选硬件，CIFARplanning非worldmodel保证；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Did I See It or Think It? Probing Reality Monitoring in Vision-Language Models with Concept Injection](https://arxiv.org/abs/2611.09014v1) | 2026-11-09 | image/conceptinjection独立变化，识别内容与自报来源分开，强视觉注入误作seen；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [UniRGBA: Unifying RGB and Alpha in Pretrained Video Diffusion Models](https://arxiv.org/abs/2611.09069v1) | 2026-11-09 | RGBVAE零初始化4channel/选择性unfreeze/KL保prior后DoRA DiT，alpha无需另encoder；训练后RGB质量反退不获严格兼容；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Training-Free Active Test-Time Adaptation for Vision-Language Models](https://arxiv.org/abs/2611.09084v1) | 2026-11-09 | activeTTA querylabel未来才能消费，currentpredict先发；labelbudget/reliabilitymemory非免费即时oracle；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [When Routine Operations Break Architectural Pattern Relationships in LLM Agent Harnesses](https://arxiv.org/abs/2611.09088v1) | 2026-11-09 | 无代码改动plugin reapply/allowrule改破guardorder/history，activeplugin不等policy实际evaluates；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [AdaAlloc: Adaptive Visual Token Allocation for Long-Video Question Answering](https://arxiv.org/abs/2611.09092v1) | 2026-11-09 | 固定visualtokenbudget分globaloverview/localresolution并temporalgrounding/memory，预算匹配而非更多帧；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [On the Limits of Execution Traces for Repairing Assertion Failures in LLM-Generated Code](https://arxiv.org/abs/2611.09212v1) | 2026-11-09 | 相同额外5generations tracevsresample，assertionimplementation slip与algorithmfault不同，firstfailtrace优全trace非总tracehelp；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [BOXBOX: Recursive Harness Self-Improvement for Long-Running Performance Optimization](https://arxiv.org/abs/2611.09218v1) | 2026-11-09 | agenttriggered harness自修与kernelhotreload保context，固定4hbudget对frozen/offline/scaling；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-PLATFORM` [正文](../../../../books/part-07-agent/84-agent-platform.md) L697–699，tasklocal harness同环境续跑、跨task指导与edit及load/effect rollback分责 |
| [AudioSphere: Towards Self-Supervised Spatial Audio Representation Models](https://arxiv.org/abs/2611.09275v1) | 2026-11-09 | multichannelaudio TFpatch+intensityvector jointmask，同时frame/clip空间acoustic表示；单声道方法不是同任务；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [When Feedback Becomes a Backdoor: Tracing Backdoor Skill Formation in Text-Space Skill Optimization](https://arxiv.org/abs/2611.09348v1) | 2026-11-09 | referencefeedback→reflection→retainedtextSkill→heldouttrigger传播，移rule干预与Spreadsheet多瓶颈失败；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [HiMEM: Hippocampus-Inspired Memory Consolidation, Pruning, and Composition for Vision-Language-Action Models in 3D Scenes](https://arxiv.org/abs/2611.09355v1) | 2026-11-09 | VLA episodic→semantic consolidation后prune被覆盖memory及双memorycomposition，剪检索向量不重计原核实经历/规则统计；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，root实际POST通过 |
| [Logit Laundering: Evading Data-Use Auditing in Large Language Models](https://arxiv.org/abs/2611.09446v1) | 2026-11-09 | parameter不变inference logitreshape规避watermarkdataaudit，confidence权衡不得由输出watermark缺失推未用数据；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [V-STORM: A Structure-Aware Grounded Chain of Thought Dataset for Faithful and Fine-Grained Spatio-Temporal Video Reasoning](https://arxiv.org/abs/2611.09511v1) | 2026-11-09 | STscenegraph evidencepath导groundedCoT，定位vscomposition双测避免answer-only掩盲区；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Differentially Private GraphRAG: Protecting Relation Connectivity and Semantics](https://arxiv.org/abs/2611.09658v1) | 2026-11-09 | relationDP按semanticdistance与removal定义，index前docsanitize而非只outputnoise，privacy/utility条件须核；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [When Instruction Files Go Stale: Documentation Debt and Hidden Cost in Coding Agents](https://arxiv.org/abs/2611.09802v1) | 2026-11-09 | 同code/task下stale/corrected/removed三对照，success隐藏特定stalecommandtool费且agent不修源instruction；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [CascadeRec: Deployed Adaptive LLM Compute Allocation for Multi-Tenant Content Recommendation](https://arxiv.org/abs/2611.08566v1) | 2026-11-09 | LLMrerank sparsehistory变差且加compute更差，segmentgated cascade成本/质量非uniformfrontier替代；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [MV-IVF: Multi-Vector Retrieval via Multi-Vector Clustering](https://arxiv.org/abs/2611.09040v1) | 2026-11-09 | native multivectorIVF/Chamfer-Lloyd center转flattened单向量聚类、beamtree不同于singleproxy/filterrerank；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [SPARSEUP: Towards Better Recipes for Training Modern Learned Sparse Retrievers](https://arxiv.org/abs/2611.09680v1) | 2026-11-09 | Splade现代backbone logit分布训练稳定、perpositionfanoutcap与BPE冗余vocabmerge，直接RAGretriever构造；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [FondueQA: A Benchmark for Evaluating Parametric Compensation in Multi-Hop QA](https://arxiv.org/abs/2611.09274v1) | 2026-11-09 | multihopfact唯一document定位控制missingevidence；popularentity与bridgingrole/竞争entity隔parametriccompensation；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [ENGRAM: From Agent Experience to Weights through Verified Consolidation](https://arxiv.org/abs/2611.09472v1) | 2026-11-09 | experience训练准入与externalmemoryrelease分离，保留withoutretrieval vsbaseretreival reservedprobes后releasegate；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [正文](../../../../books/part-07-agent/77-memory.md) L618/622/624，训练消费不证可删bank、有无memory分验与utility/无依赖退休分责 |
| [s$^3$: Simple Scaling of Swarms via Cooperative Multi-agent RL](https://arxiv.org/abs/2611.08615v1) | 2026-11-09 | RL学何时独自工作/分享/读消息、无固定roleorganization，同预算team增大迁移；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Divide, Diagnose, and Compose: Optimizing Agentic Pipelines and Harnesses](https://arxiv.org/abs/2611.08723v1) | 2026-11-09 | 独立受限editdimension实验→兼容synthesis/role-specifictrajectoryrubric，joint质量/cost/latency归因；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [ODD+LLM: Specifying LLM-Agent Behavior for Reproducible Social Simulation](https://arxiv.org/abs/2611.08932v1) | 2026-11-09 | LLMharness promptserialization/parser/retry补specification，因漏explicitobserverinstruction与换model的case不作clean模型因果；1+1+2=4 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [AIM: Adaptive Interaction in Multi-Agent Debate for Multimodal LLM Inference](https://arxiv.org/abs/2611.08950v1) | 2026-11-09 | multiagent exchange可选multimodalROI而非固定text/graph，router从baseline需求/新增信息选组合控制overfusion；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Incentive Pathologies in a Live LLM Agent Arena: An Empirical Study of Concentration, Reward-Rule Implementation Discrepancy, and Network Dilution](https://arxiv.org/abs/2611.09445v1) | 2026-11-09 | liveagentarena官方continuationbonus描述与代码antiabuse四gate不同，bundledincentive变化非isolated因果，保局部审计；1+1+1=3 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [Meituan-Robotics-0: A Vision-Language-Action Foundation Model for Desktop Manipulation](https://arxiv.org/abs/2611.08577v1) | 2026-11-09 | MR0离散action→continuousflow→posttrain，Rollback人改替换片段正负监督CFGDAgger及chunkasyncmerge；2+2+2=6 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [DobotTrack: Target-Grounded Vision-Language-Action Learning for Embodied Person Tracking](https://arxiv.org/abs/2611.09041v1) | 2026-11-09 | DobotTrack targetgrounding导历史identity压缩，五auxsupervision比较；仅tracking提升不授通用VLA能力；评分校准：已知grounding辅助+target-conditioned历史筛选的特定tracking实现，尚不构成重要替代设计，Design=1；1+1+2=4 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [Seeing What Matters: Benchmarking Task-Conditioned Actionable Spatial Belief for Manipulation](https://arxiv.org/abs/2611.09794v1) | 2026-11-09 | commandconditionedview选择hiddenpostconditions/sharedscriptedskills，scenecompleteness不等action所需证据；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [InstaGen: Group-Shared Importance Sampling for Fast Video Generation](https://arxiv.org/abs/2611.08610v1) | 2026-11-09 | PBSA exacttopset+tailimportanceweighted sharedsample，highentropy topP不足，匹配density/wall对照；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Scale as a Modality: Multi-Scale Pixel-Space Diffusion Transformers](https://arxiv.org/abs/2611.08802v1) | 2026-11-09 | 同noisyimage多patchsize独立stream+压缩crossscalejointattention，scalecount vsdepth参数预算控制；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Align3D: Image-Structure Co-Aligned 3D Scene Generation with Observability-Aware Fidelity-Preserving Guidance](https://arxiv.org/abs/2611.08861v1) | 2026-11-09 | image/scenegraphconfidence融合与observabilitymask投影物理prior冲突梯度，未观察自由度吸收prior；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [MotionCore: A Latent Neural Simulator for Video Generation with Rigid-Body Dynamics](https://arxiv.org/abs/2611.08904v1) | 2026-11-09 | objectdynamicsneuralPDE→latentcontrol→visualdiffusion，decodability保identity/position，analyticprior控制；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Frontier3DBench: Benchmarking Coding Agents for 3D Creation across Objects, Scenes, and Interactive Open Worlds](https://arxiv.org/abs/2611.09017v1) | 2026-11-09 | appearance/structure/behavior分层，plausiblegeneration不同reference重建，localmechanism成功非完整活动；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [OmniLatent: Unified Latent for 3D Part Modeling](https://arxiv.org/abs/2611.09055v1) | 2026-11-09 | 几何/deform/appearance/binarypart共latent，partcondition交替local/global与dynamicallocation支持稀疏part监督；评分校准：把binarypart加入现assetlatent及对应adapter/completion属于局部表示实现，未据摘要建立重要跨任务替代机制，Design=1；1+1+2=4 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [Emo-LiveSync: Real-Time Universal Lip Synchronization with Explicit Emotion Control](https://arxiv.org/abs/2611.09074v1) | 2026-11-09 | LivePortrait implicitmotion用teacher蒸馏audio并emotiongate扩stylizedcharacter，局部modality适配；1+1+2=4 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [Trajectory Forcing: Exploiting Diffusion Trajectories for Autoregressive Long Video Generation](https://arxiv.org/abs/2611.09096v1) | 2026-11-09 | ARvideo按当前noiselevel选择历史chunk轨迹状态而非只clean末态，两训练regime初始化→studentrolloutteacher；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [TouchAnnotator: Multi-Source Tactile Supervision with Privileged-View Distillation](https://arxiv.org/abs/2611.09129v1) | 2026-11-09 | canonicalhandfield合glove/contact/robotdeformation且sourcevalidmask，privilegedwristEMAteacher→ego-only部署；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [T2I Models Rarely Invert Negation but Often Fail to Suppress Negated Concepts: Benchmarking Negation Suppression in Text-to-Image Generation](https://arxiv.org/abs/2611.09304v1) | 2026-11-09 | canonicalpositive/negatedpair分target/form与inversion/undersuppression，不把负词失败均解释概念反转；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [A Bridge from Paste to Place: Physics-Guided One-Step Image Composition via Object-Scene Interaction](https://arxiv.org/abs/2611.09387v1) | 2026-11-09 | directonesteplatentbridge保pastedidentity并显式albedo/shading/residual分解重合，物理paireddata核对；评分校准：特定composition的一步bridge+decomposition为局部方案，不借成熟flow/物理分解原则给重要机制2分；1+1+2=4 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [Decoupled Mode Connectivity for Base-to-Novel Generalization in Vision-Language Models](https://arxiv.org/abs/2611.09655v1) | 2026-11-09 | CLIPbase-specialization与novelgeneralization各prompt、featureLMCcorridor与classpermutationinvariance条件；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Video2Asset: Online Construction of Persistent 3D Street-Scene Assets](https://arxiv.org/abs/2611.09661v1) | 2026-11-09 | persistent3Dobjectasset用累积identity/geometry/appearance关联而非帧间patch，observation/worldstate分开；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [PoseRieFlow: Riemannian Flow Matching for Whole-Body Text-to-Pose Generation](https://arxiv.org/abs/2611.09692v1) | 2026-11-09 | wholebodySO3productmanifoldflow与parttoken/hands分辨率，Euclidean同budget反侧；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [AR-Edit: Training-Free Autoregressive Video Editing without Inversion](https://arxiv.org/abs/2611.09795v1) | 2026-11-09 | DMDARvideo高noise QKstable/Videntity，sourceV一次缓存streaminject免inversion，非任意densevideo等价；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [BEV3SR: Evidence-Aware 3D Spatial Reasoning from Video](https://arxiv.org/abs/2611.09816v1) | 2026-11-09 | metricBEVscene记录+queryreferenceframe，几何可算分支/visualevidence分支独立，需RGBD/camera条件；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Video-Coder: Reinforcing Agentic Coding for Video Generation](https://arxiv.org/abs/2611.09894v1) | 2026-11-09 | code3Ddraft结构/motion控制与execution/video双reward退火，执行通过不等生成视觉/物理正确；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [UniMore: Fine-Grained Supervision for Unified Understanding and Generation](https://arxiv.org/abs/2611.08996v1) | 2026-11-09 | phrase→groundedcrop nativegenloss与fullimagecaptiondetailranking独立更新再merge，scope匹配而非笼统双任务FT；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [AnimWeb-Bench: Benchmarking Animated Webpage Code Generation from Videos](https://arxiv.org/abs/2611.09769v1) | 2026-11-09 | animatedweb静态keyframe与temporalcomponentfidelity分报，renderfeedback/连续motionvs离散变化盲区；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [CS-Pi: Constraint-Satisfying Flow Policy Sampling](https://arxiv.org/abs/2611.08654v1) | 2026-11-09 | flow action draw-project-renoise按projectiondistance回加noise，rejectionplausibility/projectionefficiency取舍；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，root实际POST通过 |
| [VICTR: Value-Informed In-Context Learning for Vision-Language-Action Models](https://arxiv.org/abs/2611.08698v1) | 2026-11-09 | referencevideo条件progress estimator替视觉近似检索，executionstage对应demochunks供ICLaction；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [ActPrune: Action-Grounded Visual Token Pruning for Efficient Vision-Language-Action Models](https://arxiv.org/abs/2611.08827v1) | 2026-11-09 | 上步actionchunk在visionencoder前给固定相机EEtrajectory/wristmotion补偿不同剪patch，非已encode后裁；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Localizing and Editing the Goal Representation of a Vision-Language-Action Model](https://arxiv.org/abs/2611.08895v1) | 2026-11-09 | OpenVLA否定prohibition无效、earlyinstruction vs每decodedactiontokengoalpatch层域不同，不把读出monitor当强制器；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [PRISM: Primitive Routing via In-context Skill Mixing for Retentive VLA Adaptation](https://arxiv.org/abs/2611.08917v1) | 2026-11-09 | per-skillLoRA geometry/randomrotation控制、frozenprimitivebank与perchunkrouter，保其他shared权重仍训练；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [HOC2R: Hand-Object Contact Trajectories for Human-to-Robot Motion Transfer](https://arxiv.org/abs/2611.08920v1) | 2026-11-09 | humancontactpseudo-label两mode/count/localize给robotmotion，受限frozenfeature迁移的局部标注工具；1+1+2=4 | 已关闭 | 仅报告：局部实现/版本事实，具体关闭依据见§4 |
| [Toward the Era of Agentic Embodied Intelligence](https://arxiv.org/abs/2611.09124v1) | 2026-11-09 | correctioncode经encoder/adapter训练吸收与frozenruntimefreshcode不同权限，WLAhistory/worldmodel及longfailure反馈；2+2+2=6 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Auditing Grasp Feasibility Predictors with Planner-Verified Counterfactuals](https://arxiv.org/abs/2611.09130v1) | 2026-11-09 | 同grasp插approach障碍planner重标反事实，natural高AUROC但CFchance，clearance读出限定placement迁移；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [MDF++: Visuo-Tactile World Action Model with End-to-end Representation Learning](https://arxiv.org/abs/2611.09293v1) | 2026-11-09 | visuotactileWAM与diffusion端到端表示，crossmodalmultitask防naivefeaturecollapse而非frozenreconencoder；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [Horizon-Coupled Obstacle Guidance for Relative-Action Diffusion Policies](https://arxiv.org/abs/2611.09340v1) | 2026-11-09 | relativeaction累积trajectory的obstaclegradient回传所有增量，horizoncoupled对比absolutepointwise与SDFablation；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [ODEAction: From Predicting Chunks to Evolving Actions](https://arxiv.org/abs/2611.09672v1) | 2026-11-09 | chunkfreeactionhead以currentaction为ODE初态演进而非每chunk独立，matchedchunkbaseline比较控制连续性；2+1+2=5 | 标准完成 | 仅报告：有限新机制/反侧；具体不改长期知识的理由见§4必要记录 |
| [ERNIE Evolve](https://ernie.baidu.com/research/posts/ernie-evolve/) | 2026-11-09 | 实际机制/接口边界；2+2+1=5 | 标准完成 | 仅报告：隐藏冻结evaluator/scope/reviewer的有限工程组合，不强造新长期缺口 |
| [Kimi: load permission rules during service creation](https://github.com/MoonshotAI/kimi-code/pull/4757) | 2026-11-09 | 实际机制/接口边界；1+2+1=4 | 深入完成 | 仅报告：具名权限装载修复；补丁/测试已核未运行 |
| [Kimi: unified WebSocket request/response handshake](https://github.com/MoonshotAI/kimi-code/pull/4738) | 2026-11-09 | 实际机制/接口边界；1+1+1=3 | 深入完成 | 仅报告：兼容变化；HTTP upgrade认证未删除 |
| [Characterize Then Distill / MISTILL](https://arxiv.org/abs/2606.06840v5) | 2026-11-09 | 重要修订当前受影响命题；不重复评分 | 深入完成 | 仅报告：本次受影响纠正/有限新增验证，不重复评分 |
| [Measure Before You Train](https://arxiv.org/abs/2610.32955v3) | 2026-11-09 | 重要修订当前受影响命题；不重复评分 | 深入完成 | 仅报告：本次受影响纠正/有限新增验证，不重复评分 |
| [Curved Knowledge, Flat Models](https://arxiv.org/abs/2607.17513v3) | 2026-11-09 | 重要修订当前受影响命题；不重复评分 | 深入完成 | 仅报告：本次受影响纠正/有限新增验证，不重复评分 |
| [PULSAR](https://arxiv.org/abs/2608.28572v2) | 2026-11-09 | 重要修订当前受影响命题；不重复评分 | 深入完成 | 仅报告：本次受影响纠正/有限新增验证，不重复评分 |
| [MCP Architecture Patterns](https://arxiv.org/abs/2606.30317v2) | 2026-11-09 | 重要修订当前受影响命题；不重复评分 | 深入完成 | 仅报告：本次受影响纠正/有限新增验证，不重复评分 |
| [CleanScore](https://arxiv.org/abs/2609.22183v2) | 2026-11-09 | 重要修订当前受影响命题；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) L1761–1763输出sensor阴性非provenance认证；新诊断细节仅报告 |

## 4. 证据与知识整合

下面小标题与候选表同题同原件；长必要笔记集中于[本日EVIDENCE](../_sources/daily-20261110/EVIDENCE.md)，保留精确版本、所读位置、方法/对照/反侧与最终处置理由。实际写后复核见[REVIEW](../_sources/daily-20261110/REVIEW.md)。

### [BitDecoding-FP4](https://arxiv.org/abs/2611.09825v1)

本次采用双份FP4 Query的logits先相加后softmax，以及NVFP4概率scale的格式相关下溢边界；深入完成；整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109825v1-bitdecoding-fp4).

### [MINE](https://arxiv.org/abs/2611.09424v1)

标准完成；已有覆盖：`INFER-TENSORRT-LLM` [正文](../../../../books/part-05-inference-system/49-tensorrt-llm.md) L1480–1482，编码值熵压缩/融合及fallback。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109424v1-mine).

### [RPEG](https://arxiv.org/abs/2611.09207v1)

本次采用RL角色图的数据边/参数发布边分离、版本展开及真实completion派发；深入完成；整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109207v1-rpeg).

### [DUET](https://arxiv.org/abs/2611.09239v1)

本次采用block内历史读取与深层query计算的两轴稀疏，区别attended与stored KV；深入完成；整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109239v1-duet).

### [Forcing a Letter Suppresses Refusal: Mechanistic Evidence from WMDP](https://arxiv.org/abs/2611.08639v1)

仅报告：受测checkpoint/协议下的机制证据和评价反证；不把refusalproxy当真实危险行为率，也不把局部head效应升级成所有MCQ通用安全mechanism。新材料支持重新检查该评价接口，不给已验证的通用拒答训练/部署recipe，故不另造安全/解释owner段。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108639v1-forcing-a-letter-suppresses-refusal).

### [FinEvolveKG: Controlled and Attributable Prompt Evolution for Financial Knowledge Graph Construction](https://arxiv.org/abs/2611.08643v1)

仅报告：这是bounded edit/versioned prompt的具体实证案例，未识别新的跨任务编辑原则或因果安全保证；不以financialKG主题强写RAG或把局部评分升级为generic安全。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108643v1-finevolvekg).

### [Compression of Emotion in Language Model Representations](https://arxiv.org/abs/2611.08683v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [RL-ATTACK: A Generalized Black-Box Adversarial Attack on Language Models via Reinforcement Learning](https://arxiv.org/abs/2611.08711v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [Guardrail Erosion in Domain Fine-Tuned Large Language Models: A Paired Audit of Knowledge-Centric Abstention in Biomedical LLMs](https://arxiv.org/abs/2611.08780v1)

仅报告：受限已发布模型的配对审计；其新证据是人口/协议下accuracy与caution不一致，不提供可移植因果训练机制、普遍tradeoff或新增guardrail控制面。保四个反向pair及CD不确定性，不按题名‘erosion’扩大采用。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108780v1-guardrail-erosion).

### [Richness Is Not Evenness: Ordered Renyi Crossings under Self-Training](https://arxiv.org/abs/2611.08892v1)

仅报告：这些具体profile反例/测量约束，不采普遍模型collapse定律、通用报警阈值或可转移干预recipe，不把成熟Rényi定义当新机制分数。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108892v1-richness-is-not-evenness).

### [From Procedures to Permissions: Learning Precise Subagent Authorization from Agent Skills](https://arxiv.org/abs/2611.08905v1)

仅报告：程序知识制备授权SFT数据的具体实例；没有新runtime权限强制机制、最小权限正确性证书或对抗部署保证，不把学习到更窄scope代替可信executor/硬门。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108905v1-procedures-to-permissions).

### [Beyond Truncation? Entailment-Licensed Elision and the Limits of Semantic Preservation in LLM Decoding](https://arxiv.org/abs/2611.08975v1)

仅报告：特定展示压缩反证与严格prefix条件，不采用safe标签、省生成费或完整语义保持，不把自动相似/蕴含检查升无损证书。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108975v1-elide).

### [Failure Profiling and Reachable Trajectory Selection for Reasoning Distillation](https://arxiv.org/abs/2611.09042v1)

仅报告：特定纠错数据选择的有限实例，不把highstudentlikelihood当正确推导、可到达性证书或跨领域SFT通用recipe；不强造‘首个错处’为所有reasoning唯一本质瓶颈。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109042v1-fprt).

### [The Invisible Gap: Romanized Indic Generation Fails Where Automatic Metrics Succeed](https://arxiv.org/abs/2611.09085v1)

仅报告：这组romanized Indic生成的具体评价盲区，不从同source改prompt推训练语言覆盖或一般多语能力因果，也不将所测失败率当真实部署分布。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109085v1-invisible-gap).

### [MARS: Training Multilingual Search Agents for Retriever-Free Evidence Acquisition](https://arxiv.org/abs/2611.09090v1)

仅报告：此检索/RL reward recipe及失败控制，不批准普遍无embedding索引更优或所有语言的可移植开销优势。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109090v1-mars).

### [AlienBench: A Benchmark of Structural Novelty in Language Model Outputs](https://arxiv.org/abs/2611.09094v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [Calibrated concept profiles: making the reading of a model's neurons a measurement](https://arxiv.org/abs/2611.09196v1)

仅报告：具体测量合同、其可辨单位与限制，不把profile称真实神经概念owner或169构念全因果识别，也不强造跨模型概念结构定律。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109196v1-calibrated-concept-profiles).

### [Representational drift in a code model: behaviour settles, which neurons carry it does not](https://arxiv.org/abs/2611.09204v1)

仅报告：已纠的该profile测量/局部漂移反侧，不由未检出settling推普遍永不稳定或全概念行为已稳定。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109204v1-representational-drift).

### [KLEAR: Knowledge-Matched LLM Evaluation in Korean across Application Requirements via Controlled Benchmark Transformation](https://arxiv.org/abs/2611.09223v1)

仅报告：固定可声明knowledge-demand的受限评价工具，不宣已纯因果区分一切知识/应用失败，不替代独立知识证据或推广为通用难度刻度。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109223v1-klear).

### [Benchmarking Speaker Embedders in the Sub-Second Regime for Real-Time Voice AI Agents](https://arxiv.org/abs/2611.09516v1)

仅报告：该raw/denoise/VAD部署协议的排名反侧，未有新speaker算法或尾维语义识别，不以‘听感更好’代真实阈值与人群检验。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109516v1-subsecond-speaker-embedders).

### [Query-Guided RoPE Modulation for Lost-in-the-Middle Mitigation in Long-Context LLMs](https://arxiv.org/abs/2611.09554v1)

本次采用query先探测再分频stride/层级坐标，坐标身份改变不得冒旧cache；深入完成；整合：`MODEL-POSITION-ENCODING` [Ch13](../../../../books/part-02-model/13-position-encoding.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109554v1-qgpm).

### [RuACT: Recovering Inactive Rubrics as Adaptive Critics and Teachers](https://arxiv.org/abs/2611.09597v1)

仅报告：这套按端点分配teacher/critic的具体训练recipe。已实际读Ch33 L1254–1275的全错分流/外部监督及L817附近反馈条件人口、L420有限组不是真实难度：本篇在普通student轨迹上gate KL、在饱和组拆rubric的联合实现提供新局部选择，但未建立独立于当前rubric/judge/采样预算的长期分流条件，不据此强改已有分支或把guidedresponse写成真实部署能力。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109597v1-ruact).

### [Steerable Multi-Objective Group-Relative Preference Optimization with Jointly Trained Low-Rank Adapters](https://arxiv.org/abs/2611.09634v1)

仅报告：共同lambda参数化的局部替代与matching消融。实际读Ch31 L398–412 reward basis/条件preference/outer更新：这里不宣既有正文已覆盖adapter与reward的联合参数化；但本篇具体LoRA结构/组variance归一未给可移植的权重—行为单调或原reward Pareto条件，不将有限HV结果及特定归一方案提升为长期规范，也不因同lambda使用便强造新的governance机制。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109634v1-lambdamix).

### [How Much Conversation History Does an AI Agent Need?](https://arxiv.org/abs/2611.09662v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [ROSE: Risk-Aware Orthogonal Subspace Navigation for Lifelong Knowledge Editing in Multimodal Large Language Models](https://arxiv.org/abs/2611.09770v1)

仅报告：受限editingrecipe及上述资格反证，不采用严格正交保护、未经核的全局收敛或productionedit保证；经验收益与该数学不变量分开。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109770v1-rose).

### [Compaction, decay and reinforcement in a two-tier conversational memory: a paired evaluation against retrieval-augmented generation](https://arxiv.org/abs/2611.09807v1)

标准完成；已有覆盖：`AGENT-MEMORY` [正文](../../../../books/part-07-agent/77-memory.md) L640–648原文/派生事实并行与L309–317词面/原文分路。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109807v1-conversational-memory-vs-rag).

### [CodeQuant2: Enhanced Outlier Mitigation and Adaptive Clustering for Low-Precision LRMs](https://arxiv.org/abs/2611.09868v1)

仅报告：具体row-centroid LUT kernel、首段Decode校准与矩阵粒度预算的有限实现结果；已实际读Ch49 L1043–1051共享码本/真实成本、L1572–1574名义bpw与codes/scales及独立执行验收、L3021–3053 reasoning trace/calibration与commit质量。拟采用的校准人口/latency/quality分账已成立，但本篇不证明‘前256’是通用可移植条件，也未提供总模型真实4bpw或完整服务收益；不为这组局部校准/packing recipe强增长期分支，亦不宣现有正文已详述其全部新kernel。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109868v1-codequant2).

### [Rethinking Data Selection as Distribution Matching on Semantic Manifolds](https://arxiv.org/abs/2611.08495v1)

仅报告：新finite-frequency selection实现和有限选择证据，不将成熟分布匹配/质量组合或全特征域同分布原则当本篇发明，不强造全数据治理recipe。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108495v1-qmac).

### [Structure is in the zoom: probing neural symmetry through dimensionality scaling](https://arxiv.org/abs/2611.08506v1)

仅报告：这类谱统计的具体反测量与模型/坐标合同，不将小Pythia/declaredaxis曲线授普遍概念识别或内在维度，不重无关mouse/lattice附件。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108506v1-structure-in-the-zoom).

### [Subliminal Learning in Vision-Language Models](https://arxiv.org/abs/2611.08538v1)

仅报告：内容无显式trait仍有局部行为转移的安全反侧，不采用未测梯度机制、任意模态隐蔽控制或真实风险概率；该特定载体/trait实验不形成新增通用安全算法。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108538v1-vlm-subliminal-learning).

### [How Small Can We Go? Calibrating Activation-Cache Compression for SAE Training](https://arxiv.org/abs/2611.08551v1)

仅报告：压缩存储与重训资格分离的有限实证；不采通用4bit保真或以冻forward指标批准概念保持，不强把site预算阈值写成所有SAE规范。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108551v1-sae-cache-compression).

### [ChainFlow: Few-Step Latent Flow Matching for Speculative Decoding](https://arxiv.org/abs/2611.08669v1)

仅报告：latent-flow特定drafter/engine接口与并发取舍，原target验证拥有接受资格，flow与更长tree不是独立等价/SLO保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108669v1-chainflow).

### [Greedy Byte-Pair Encoding Achieves at Least 0.361 of the Optimal Compression](https://arxiv.org/abs/2611.08671v1)

仅报告：BPE贪心理论的受限常数进展，不改变分词训练/部署的可执行选择，不把已知贪心/压缩目标原则加进本篇评分或强写新教材recipe。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108671v1-greedy-bpe-0361).

### [AttentionSwitch: Jailbreak Defense for LLMs via Joint Learning of Sparse Attention-Head Selection and Scaling](https://arxiv.org/abs/2611.08752v1)

仅报告：此局部干预/guardrail recipe及自适应反侧，不以所测ARR认证安全边界或冻结参数即能力无损。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108752v1-attentionswitch).

### [Jacobian-Causal Memory Control for Persistent Memory in Language Model Systems](https://arxiv.org/abs/2611.08779v1)

仅报告：可证伪的条件规格与假设，不采为已验证memory可靠性、J空间可控或部署架构；未披露实例估计器/阈值时不从成熟控制原则强造长期gap。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108779v1-jcmc).

### [ResQAdam: Residual-Preserving Adaptive Optimization for Memory-Efficient Quantization Aware Training](https://arxiv.org/abs/2611.08924v1)

本次采用dense momentum、主基小Adam状态与基外sign残差的分工；深入完成；整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108924v1-resqadam).

### [Phantom Consensus: Measuring Social Reasoning in Multi-Agent LLM Decision-Making](https://arxiv.org/abs/2611.08971v1)

仅报告：该private/public/estimated-peer三层测量与固定刺激下反侧；实际读Ch82 L327–343的counterfactual改答、覆盖/聚合与同源错误mode论证，不宣其已承载PHANTOM全部beliefprofile，但新经验测量不能直接批准普遍private-state披露策略或现实政策/心理推断，故不增长期执行分支。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108971v1-phantom-bench).

### [Seeing vs. Counting: Complexity Twins Show Where Multimodal LLMs Fail on Diagrams](https://arxiv.org/abs/2611.08998v1)

仅报告：分离读图/计算与answer-size混杂的有限可复查反侧，不推广算法复杂度在LLM上普遍失效、任意视觉多view安全或计数budget通用规律。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108998v1-complexity-twins).

### [BMMS: Policy-Conditioned Measurement of Behavioral Compliance in Language Models](https://arxiv.org/abs/2611.09147v1)

仅报告：此可回放policy测量及level/rank分离的当前证据，不把单专家/有限source漏斗升级法律合规/采购保证，也不以固定rulebook推出通用composite或全维准入。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109147v1-policy-conditioned-behavioral-measurement).

### [Copies Are Not Confirmations: How News Duplication Fools LLM Judges and Continual Learners](https://arxiv.org/abs/2611.09203v1)

仅报告：这些依赖误判与基线反证及有限continual-learning取舍，不把entity新颖度当新事实、多个outlet当独立证据或模拟准确judge当生产gate，不新增通用新闻核验算法。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109203v1-copied-reports-and-continual-learning).

### [From LoRA to Language: Recovering Skill Documents from Adapters](https://arxiv.org/abs/2611.09454v1)

仅报告：这组可读技能恢复路径、错误adapter/no-adapter控制与recitation/behavior边界，不把adaptergap当mutual-information界或近完整可逆skill编译。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109454v1-reading-skills-back-from-lora).

### [RidgeFill: Training-Free Late-Layer Cache Fill for Faster Prefill](https://arxiv.org/abs/2611.09709v1)

本次采用逐late-layer ridge读出、近似prefix状态与K/V splice耦合；深入完成；整合：`INFER-PREFILL` [Ch43](../../../../books/part-05-inference-system/43-prefill.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109709v1-ridgefill).

### [MemoryDojo: Benchmarking Poisoning Through LLM Agent Memory](https://arxiv.org/abs/2611.09721v1)

深入完成；已有覆盖：`AGENT-MEMORY` [正文](../../../../books/part-07-agent/77-memory.md) L1724–1753完整poison生命周期/消费展开/derived修复。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109721v1-memorydojo).

### [Maya a1: Do the Options Read the Model, or Does Their Position? Order Sensitivity in a Non-Autoregressive Decision Model](https://arxiv.org/abs/2611.09803v1)

仅报告：nongenerative decisionhead的受限audit与数据/布局归因，不把所有encoder/LLM顺序鲁棒性压成固定flip阈值，不为某版本finetune recipe增书。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109803v1-maya-a1-order-sensitivity).

### [RoadBlock: Rethinking GPU Tensor Core Microarchitecture for Emerging Microscaling Format Support](https://arxiv.org/abs/2611.08526v1)

仅报告：特定ISA/metadata实现及合成取舍，不把该隐式寄存器约定提升通用GPU ABI或用PPA代理签净服务收益。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108526v1-roadblock).

### [Enabling Retraining-Free Accurate Inference in Analog Compute in Memory Accelerators](https://arxiv.org/abs/2611.08693v1)

仅报告：本篇shared-reference/regularHadamard的特定模拟器/阵列变换recipe。Ch49 L1894–1903已有噪声适配、ADC输出误差定价与变换逆传播两完整段实际读过；不宣它已覆盖本篇全部方法。当前新受限验证说明plainrotation反侧与tilelocal资格，但尚未把shared-reference在线probe/真实ADC总费和独立质量闭合为可移植采用条件，不以scalaroperation免费假设改写既有执行选择，保有限机制与反侧在报告。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108693v1-analog-cim).

### [TwinHash: Two-Sided Object Identity Management for Time- and Energy-Efficient Agentic Workflows](https://arxiv.org/abs/2611.09254v1)

仅报告：typed descriptor/内容fingerprint及该跨tier prototype的具体实现。Ch45 L148–158 producer/共享identity、逐位置重采logits而非重复答案的实际论点已读，但不冒其覆盖全部toolcache。SafeTools/epoch/audit的资格仍局限声明工具及外部失效信号，Kcap本身不保sampled多样性；新配对/投影/合成结果不建立额外可通用采用的freshness/分布保证，因此不将该固定审计比例或physicalCXL假设写成长期cache规范。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109254v1-twinhash).

### [CPU Micro-Architectural Characteristic Sensitivity Study on CPU-Side Agentic Task Latency](https://arxiv.org/abs/2611.08697v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [Atik: A Shared-Mesh Transformer Accelerator for RISC-V](https://arxiv.org/abs/2611.09522v1)

仅报告：受限固定mesh实现及算子/全模型估计分账，不把descriptor或cycle数字变成一般LLM加速器架构保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109522v1-atik).

### [Inside the Trap: A Renewal Law for Prefix-Cache Collapse in LLM Agent Serving](https://arxiv.org/abs/2611.08902v1)

本次采用陷阱中会话年龄选择、状态依赖drain与表观completion阈值分离；深入完成；整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108902v1-inside-the-trap).

### [Fused-Softmax for efficient quantized attention](https://arxiv.org/abs/2611.09225v1)

仅报告：具体kernel与已知数值资格/反侧，不采通用无损softmax、跨设备排名或由guard推出全输入域正确。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109225v1-fused-softmax).

### [AutoParallel: Composable, PyTorch-Native Automatic Parallelism for Production Training](https://arxiv.org/abs/2611.08660v1)

本次采用FW/BW边界tensor合同与region内部独立布局的交接；深入完成；整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108660v1-autoparallel).

### [ResServe: Accurate and Efficient FP4 LLM Inference with Residue Compensation](https://arxiv.org/abs/2611.08713v1)

本次采用M扩展共享weight/片上Fold与K扩展额外列费用的分界；深入完成；整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108713v1-resserve).

### [The GPU Needs an Operating System](https://arxiv.org/abs/2611.08720v1)

仅报告：现有隔离/驻留局部案例与资源slack研究方向；未交付的优先级/抢占机制不纳长期实现事实，不批准通用多租户SLO。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108720v1-gpu-os).

### [ReKV: Overlapping Quantized KV Transfer and Suffix Recomputation](https://arxiv.org/abs/2611.08770v1)

本次采用GQA单层hidden/KV字节比及一次boundary跨连续层摊薄条件；深入完成；整合：`INFER-PD-DISAGGREGATION` [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108770v1-rekv).

### [Adaptive Scheduling Pipeline for Multi-Instance Asynchronous Reinforcement Learning](https://arxiv.org/abs/2611.08864v1)

仅报告：特定offline框架排程及有界lag实例，不用整系统倍率或短训练曲线增补普遍异步稳定条件，也不把预测当真实未来长度。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108864v1-asp).

### [Capital Efficiency, Isolation, Risk, and Ruin in Generative AI Inference Serving Infrastructure](https://arxiv.org/abs/2611.08999v1)

仅报告：有限生产分组case/费用口径，未披露的机制/约束不能扩成任意队列最优或已验统一隔离recipe。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108999v1-fleet-isolation).

### [ISER-MoE: Dynamic In-Switch Replication of Hot Experts for Load Balancing in Expert-Parallel](https://arxiv.org/abs/2611.09008v1)

仅报告：NVLinkswitch预建group/replica的特定collective实现和精确版本未测边界。实际读Ch21 L1027–1062完整topology multicast与router/placement段，明确其directconnect relaytree不同，未冒具体NC；本篇新工程选择依赖该API群组/单NVLink域及仍未全测当前产物，未提供可泛化的组规划/调度最优或强抢占合同，故保有限build/配置结果，不将早build/E3或pre-release E2E混为可迁移生产方案。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109008v1-iser-moe).

### [DARIC: A Position-Independent KV Cache Reuse System with Distribution-Aware Recomputation](https://arxiv.org/abs/2611.09109v1)

仅报告：特定PIC重算/两stage recipe及有限qualitygate，不把单batch相邻chunk设计声明当已证明全稀疏KV因果等价，也不为现engine配置扩普遍无损/端到端SLO。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109109v1-daric).

### [UniExit: A Unified Latency-Aware Early-Exit Runtime for Heterogeneous Edge AI](https://arxiv.org/abs/2611.09159v1)

仅报告：runtime进度/成本适应实现，不把其decisiondeadline或tokenagreement升一般AR退出保真/硬实时资格。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109159v1-uniexit).

### [DataHelix: A CPU-GPU Co-Scheduling Data Plane for Multimodal Model Training](https://arxiv.org/abs/2611.09411v1)

本次采用物化前descriptor分配、GPU readiness window与收益覆盖搬运费的再平衡；深入完成；整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109411v1-datahelix).

### [Nebula: Distributed Position-Independent Caching for LLM Serving](https://arxiv.org/abs/2611.09474v1)

本次采用location expectation的TTL与compute reservation完成释放分责；深入完成；整合：`INFER-DYNAMO` [Ch52](../../../../books/part-05-inference-system/52-dynamo.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109474v1-nebula).

### [MeshRT: Compile-Time Governed Wafer-Scale Runtime for Low-Latency High-Throughput Inference](https://arxiv.org/abs/2611.08508v1)

仅报告：这套特定wafer runtime与受限测量/投影，不把静态program成立条件当通用动态推理调度或完整模型/集群收益。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108508v1-meshrt).

### [Two-Layer Evolutionary Scheduling for Machine Learning Jobs in Multi-Cluster Environments](https://arxiv.org/abs/2611.09093v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [Breaking the Privacy Promise: Gradient Inversion Attacks on Federated Low-Rank Adapted Vision Transformers](https://arxiv.org/abs/2611.09652v1)

仅报告：该恶意架构接口的受限泄漏观察，既不将位置本来冻结的原配置也写成同风险，也不凭局部重建推广所有adapter/所有部署隐私失效或安全保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109652v1-gradient-privacy-with-position-anchors).

### [MorphSched: Workload-Aware Adaptive Scheduler Generation for Linux](https://arxiv.org/abs/2611.08509v1)

仅报告：Agent生成CPU调度器的IR/repair具体实现及有限评估，不把通用OS性能变LLM系统已测或BPFverifier合格变生产/形式化kernel安全，未以泛AI词造资源章缺口。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108509v1-morphsched).

### [MobiInfer: Accelerating On-Device GUI Agents with Workload-Aware Inference](https://arxiv.org/abs/2611.08496v1)

仅报告：这套移动GUI优化与语义/内存反侧，不把representation完备或spec verification授权到原target分布，不升通用端侧Agent安全/无损加速。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108496v1-mobiinfer).

### [Aegis OS: A Transactional Multi-Tenant Operating System Runtime for Eliminating Authorization Fatigue in Autonomous Coding Agents](https://arxiv.org/abs/2611.08516v1)

深入完成；已有覆盖：`AGENT-TOOL-CALLING` [正文](../../../../books/part-07-agent/78-tool-calling.md) L803–805，候选文件/hostcommit及不可逆effects。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108516v1-aegis-os).

### [MORTIS: Compiler-Guided KV-Cache Management for LLM Agent Programs](https://arxiv.org/abs/2611.08638v1)

本次采用typed binding的overwrite scope、合法重排与保守head截断；深入完成；整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108638v1-mortis).

### [Ordered Policy Optimization](https://arxiv.org/abs/2611.08936v1)

仅报告：有序尾部控制的具体替代与条件理论，不把采样排序/相同单样本argmax当算法全局稳定、无偏或LLM RL已验，也不强改已有PPO clipping机制。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108936v1-ordered-policy-optimization).

### [An Educated Guess: Deriving Statistically Aligned Gradient Estimates for Zeroth-Order Optimisation](https://arxiv.org/abs/2611.08712v1)

仅报告：feature-shaped ZO家族及精确等价条件/预算反侧，不采用新无偏普遍低方差或免费forward-only训练。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108712v1-spectral-zeroth-order-perturbations).

### [On Lipschitz Explosion in Deep Neural Networks with Normalization: Consequences for Optimization and Adversarial Robustness](https://arxiv.org/abs/2611.08775v1)

仅报告：明确假设下norm控制不足的理论反例/较弱概念，不据BN构造全面否定spectralcontrol或宣实际大模型普遍指数不稳，不默认读全部附录证明。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108775v1-lipschitz-explosion-in-normalized-networks).

### [Training Stability under Adaptive Curricula](https://arxiv.org/abs/2611.08787v1)

仅报告：这组learner-state会反馈实际课程的受限反侧，不把WC+HL变通用trainability或curriculum稳定规范，也不通过control应用扩科学范围。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108787v1-learner-trainability-in-ued).

### [SIFR: Stable Signed Flow Reinforcement](https://arxiv.org/abs/2611.09175v1)

本次采用signed曲率条件与实用multiplier反馈分责，负权不继承正mass可行性；深入完成；整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109175v1-stable-signed-flow-reinforcement--sifr).

### [A Stochastic Latent Variable Generalization of Joint-Embedding Predictive Architectures](https://arxiv.org/abs/2611.09302v1)

仅报告：静态masked表示的learnedprior具体recipe与有限验证，不把CVAE成熟分解当新长期定理、预测variance当真实校准uncertainty或像素生成已免费。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109302v1-s-jepa).

### [Not All Entropy Is Equal: Reward-Conditioned Entropy Allocation in Reinforcement Learning with Verifiable Rewards](https://arxiv.org/abs/2611.09448v1)

仅报告：该有限RLVR多维诊断/反侧，不用全局熵替正确性、未获完整过程gold或通用collapse阈值；Ch33实际L518–524已强调entropy/surprisal目标不代outcome，但本篇新条件指标未假称已全覆盖。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109448v1-reward-conditioned-entropy-allocation).

### [Adaptive Depth Aggregation in Graph Transformers for Long-Range Graph Reasoning](https://arxiv.org/abs/2611.08500v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [Emergent Low-Dimensional Topological Dynamics Dictate Generalization and Escape Mechanics in Billion-Parameter Neural Networks](https://arxiv.org/abs/2611.08502v1)

争议；暂缓：中心理论存在具名反例，不用于Books/保证；有限经验仅报告，重开条件见§5。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108502v1-topological-optimization).

### [Not All Misalignment Is Alike: A Decomposed Benchmark for Emergent Misalignment](https://arxiv.org/abs/2611.08569v1)

仅报告：该profile/控制与测量盲区，不把榜单升真实EM概率/全能力或安全保证，未披露新训练/防御机制，不强增长期安全规范。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108569v1-emerge).

### [On the Few-Shot Adaptation of Vision-Language Models: A Few Gradient Signs Are All You Need](https://arxiv.org/abs/2611.08800v1)

仅报告：CLIP fewshot下‘magnitude选支持、sign定步幅’的局部recipe/验证，不存Adam moments不免densegrad/activation/topK费，未核全部资源/理论附件或硬件性能，不增通用optimizer保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108800v1-few-gradient-signs).

### [Reconstructing LLM Lineage Trees via Fine-Tuning Path Inference](https://arxiv.org/abs/2611.08866v1)

仅报告：特定任务已知条件的谱系推断工具与实际反侧，不用模型相似/teacherforcing可重放签作者权属、血缘或安全继承，也不将自建小tree实验当真实开放模型审计完备性。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108866v1-trace-model-lineage).

### [Learning to Restart: Differentiable Restart Policies for Optimization Dynamics](https://arxiv.org/abs/2611.08883v1)

仅报告：平滑/横截条件下event-surrogate机制及QP/LP验证，不据此推荐LLM优化器restart或签默认收敛/训练性能保证；不把离散真实不可导被surrogate解决写成严格精确求导。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108883v1-differentiable-restarts).

### [Accuracy Is Not Value: Choosing Weak Supervisors by What the Student Inherits](https://arxiv.org/abs/2611.08959v1)

仅报告：该明确线性模型的非识别/监督选择条件，不把rawaccuracy必劣或少量anchor必够变通用distillation策略，也不把成熟聚合率借作本篇无条件新law。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108959v1-student-relative-weak-supervision).

### [Energy-Based Reasoners: Your Recurrent Reasoner Should Be an Energy-Based Model](https://arxiv.org/abs/2611.08977v1)

仅报告：scalar-gradient/SXM这一受限architecture recipe及有限成本证据；Ch8 L378–384已明确latent convergence不等answer verification，但不冒已有正文覆盖新energy训练/SXM。二阶训练、K条轨迹与停止阈值尚未跨foundation任务验证，不把puzzle正确率或能量选择写成通用可靠推理/省时保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108977v1-energy-based-reasoner).

### [Provable State Estimation with Recurrent Models](https://arxiv.org/abs/2611.09217v1)

仅报告：带可观测性/秩/采样条件的observer–RNN理论及其有限验证；不从收缩单独推出LLM记忆保真、可训练性或机器人定位普遍保证，未逐页审52页全部证明/附件。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109217v1-contracting-latent-flows).

### [Cross-Layer TopK: Dynamically Allocating Sparsity Across Layers in Transcoders](https://arxiv.org/abs/2611.09233v1)

仅报告：CLT的固定token总稀疏分配与有限训练kernel recipe/对照边界，不把interpretability替代模型训练提速当foundation推理压缩或全任务解释保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109233v1-cross-layer-topk).

### [Rethinking MoE Load Balancing as Feedback Control](https://arxiv.org/abs/2611.09252v1)

仅报告：pureI在该hardshift/CPT下的recipe与质量反侧；Ch21 L647–655已具体承载normalized feedback、selection与gate分离及振荡/质量回退，但不冒已覆盖全部PID对比。当前结果不足以把既有sign/tanhEMA统一替换成pureI或签训练/通信保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109252v1-pidbalancer).

### [Probably Safe Sim-to-Real Transfer with Lifetime Validity](https://arxiv.org/abs/2611.09344v1)

标准完成；已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) L5187–5189，独立CS审计/连续promotion错误预算。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109344v1-dejavu).

### [Future-Informed Actor-Critic](https://arxiv.org/abs/2611.09417v1)

仅报告：有条件futurecritic接口与有限局部验证，不改为一般LLM-RL可免费读取future/保证不偏、降方差或加速的recipe。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109417v1-future-informed-actor-critic).

### [A Controlled Study of Models, Skills, Feedback, and Curriculum in Agentic Robotics](https://arxiv.org/abs/2611.09030v1)

仅报告：受控技能/反馈/课程的局部反侧，未披露新的训练或安全执行机制，不把631config/28Krollout当独立同质因果证据或普遍课程负迁移law。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109030v1-controlled-agentic-robotics-study).

### [Goodhart in the Planner: Sampling-Based Control Exploits Rewards Learned from Human Preferences](https://arxiv.org/abs/2611.09670v1)

仅报告：特定planner/RM质量与搜索强度的受限反证，不将更多label/ensemble/温度指定为普遍解决hacking或任意state保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109670v1-goodhart-in-the-planner).

### [On Agentic Manipulation Policies](https://arxiv.org/abs/2611.09892v1)

仅报告：generalist/Specialist与技能接口的有限实机比较及口径，不把zero-shot等无pretrain、不授任意物理安全/实时控制，也不为一版harness重写VLA长期路线。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109892v1-agentic-manipulation-policies).

### [Computer-Use Agents Are Embodied Generalists](https://arxiv.org/abs/2611.09847v1)

仅报告：screen/action软件接口的跨环境可行性，不把task-specificharness隐去后称无结构generalist、也不预测specializedactionhead普遍淘汰。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109847v1-embodied-computer-use-agents).

### [Scout Before You Route: Predicting Task Success and Token Count from a Small LLM Prefill](https://arxiv.org/abs/2611.09028v1)

仅报告：frozenprefill联合quality/length探针recipe与部署反侧，不把frontier插值当可部署达标、不改长期routing为通用小模型成本oracle。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109028v1-scout-before-you-route).

### [Exploring Weight-Space Programming: Capabilities, Generalization, and Limitations](https://arxiv.org/abs/2611.09382v1)

仅报告：局部参数程序化搜索的可行性/选择偏差，不把16轨迹当稳定通用训练替代，不遍历每edit附件或增普遍weight编辑保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109382v1-weight-space-programming).

### [Intent-Aware Caching for Efficient LLM Serving](https://arxiv.org/abs/2611.09715v1)

仅报告：该intent/turn统计和evictionrecipe的受限回放，不为分类器标签升通用cacheidentity/最优memorypolicy。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109715v1-intent-aware-caching).

### [Knowing When to Intervene: Causal Evaluation of AI Agents](https://arxiv.org/abs/2611.09792v1)

本次采用随机后续/无后续review的单步blip与完整policy gain三种估计对象分离；深入完成；整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109792v1-causal-agent-interventions).

### [Flow-Guided Target-Space Alignment via Path Consistency](https://arxiv.org/abs/2611.09863v1)

仅报告：固定targetspace的训练loss替代与有限图文验证，不把marginal matching当pairidentity，也不授保存target中不存在的source信息/通用多模态对齐策略。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109863v1-flowalign).

### [Encoding Memory in World Models with Test-Time Model-Based Reinforcement Learning](https://arxiv.org/abs/2611.09625v1)

仅报告：episode-scoped train/test replay混合与actor/model共同适配配方；Ch25 L113已承载每episode reset的真实transition在线predictor更新及额外延迟/保守回退，本篇有限maze验证不据此写通用parametric memory可靠性或单独归因。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109625v1-test-time-model-based-rl-memory).

### [Verifier Noise Is a Temperature: Testing Tilt Predictions in Finite-Budget LLM-Guided Search](https://arxiv.org/abs/2611.09699v1)

仅报告：条件tilt及有限预测失效证据，不把β当LLM通用温度/150步平台law，不部署跨域修正线或将simulation胜负替实际search结论；保未证明mixing/校准walk漂移与ESS个位数反侧。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109699v1-verifier-noise-is-a-temperature).

### [TimeOmni-Live: Continuous & Live Time Series Understanding with Long-Term Memory](https://arxiv.org/abs/2611.09502v1)

仅报告：该训练式流memory/同步配方及有限评价；Ch77 L719–728已有contextversion异步汇总、L2137–2143已有shadow→commit责任，但不冒它们已经覆盖本篇全部overlap算法，也不为time-series单域运行参数加通用一致性定理。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109502v1-timeomni-live).

### [Coordinatewise Epsilon for Adam under Heavy-Tailed Noise](https://arxiv.org/abs/2611.09596v1)

仅报告：该明确oracle/geometry/算法类的upper/lower separation与balanced反例，不将稳定器一律升级每参数tuning或宣生产优化收益，也不冒全appendix已逐证明验收。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109596v1-coordinatewise-epsilon-adam).

### [Transformer-FSQ: Discrete Latents for Extreme KV-Cache Compression](https://arxiv.org/abs/2611.09598v1)

本次采用固定整数grid共享latent code及K/V normalization/RoPE决定的消费次序；深入完成；整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109598v1-transformer-fsq).

### [Know What You Need: Efficient Activation Checkpointing](https://arxiv.org/abs/2611.09614v1)

仅报告：受限随机Jacobian/选择配方及局部取舍，不把局部无偏/方差最优升训练质量、全模型优或通用wallclock保证；exactrematerialization继续有用。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109614v1-keap).

### [Diffusion-free Score Matching for Exact Conditional Sampling](https://arxiv.org/abs/2611.09758v1)

仅报告：受限单field/后验采样新recipe，不将理想identity直接签实际Heun分布/任意条件联合一致，未由局部质量建立新的全域生成法则。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109758v1-disco).

### [A Tight Hierarchy for Chain of Thought](https://arxiv.org/abs/2611.09759v1)

仅报告：形式受限模型的严格分离结论，补充哪些“更多步”命题确有证明；不把存在性construct变成现LLM训练/推理设计保证或经验scalinglaw。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109759v1-chain-of-thought-hierarchy).

### [Designing Effective Monitor-Based Interventions for Mitigating Reward Hacking During RL](https://arxiv.org/abs/2611.09828v1)

仅报告：受限监控训练recipe与压力/quality反侧，不由这一诊断授权部署防hacking或零能力损失，不把常规heldout/monitor原则强计新系统边界。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109828v1-monitor-training-against-reward-hacking).

### [Authorization Drift in LLM Agents: Evaluating Boundary Compliance in Multi-Step Tool Use](https://arxiv.org/abs/2611.09113v1)

仅报告：选定skill/session下“完成目标同时守授权”的新测量与架构反侧，不外推真实违规率/法律合规或把解耦组件当完整防线；不提供现实授权判断。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109113v1-authdrift).

### [ReplayAudit: Auditing Outsourced LLM Fine-Tuning via Sealed Records and Selective Replay](https://arxiv.org/abs/2611.09607v1)

仅报告：受限审计protocol、成本与具体反证，保commit/抽样/执行证据差别，不将重放资格升开放训练provenance或现成安全保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109607v1-replayaudit).

### [Where Should Learning Live? Regret Analysis for Text, Parameter, and Joint Adaptation](https://arxiv.org/abs/2611.09701v1)

仅报告：受限adaptiveeval/比较对象理论与有限SQL验证，不把EW既有界当prompt发现保证，也不由fewswitch式样批准普遍改进或已控制全部状态反馈。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109701v1-adaptation-regret).

### [Flex-RSI: Benchmarking Recursive Self-Improvement of Frontier Agents](https://arxiv.org/abs/2611.08946v1)

仅报告：受限harness可变搜索recipe、迁移失败与全部费用，未形成通用递归自改进保证，不把无weight训练或局部val上升当独立验收通过；保原harness和独立heldout。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108946v1-flexrsi).

### [NormGym: Evaluating Normative Competence through Social Interaction](https://arxiv.org/abs/2611.08613v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [Aspect-wise Pairwise Tournaments for Test-Time Selection](https://arxiv.org/abs/2611.08640v1)

仅报告：这套off-the-shelf selection recipe与budgetmatched局部消融，未研究长文/code、跨family主要仍有限，不改变长期verifier必须外核与预算分账、不写普遍weak-to-strong保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108640v1-aspect-wise-pairwise-tournaments).

### [Decision Context: Persistent Behavioral Learning for AI Agents](https://arxiv.org/abs/2611.08644v1)

仅报告：受限behavioralrule编译/触发/注入recipe，避免把更强mandatory语言当安全授权或普遍‘不加理由更好’，不为累计combo将原memory原则抬新长期law。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108644v1-decision-context).

### [IWIBench: Evaluating Gradient-Free Model Driven Intra-weight Injection](https://arxiv.org/abs/2611.08647v1)

仅报告：这组有限weightedit harness、target/control分账及能力异质反侧，未新增可靠全局编辑机制，不把局部patch当无损学习/遗忘或通用agent安全保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108647v1-iwibench).

### [Pdb or Not to Be: Comparing Debugging Interfaces With Pass$_{X}$@$k$](https://arxiv.org/abs/2611.08666v1)

仅报告：固定Pythonrepair的接口/采样方差和budget反侧，不据此废debugger或宣shell普遍安全、更不以单seed不重合当互补能力机制。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108666v1-debugging-interfaces-with-cross-pass).

### [Cancellation Is Not Enough: What Retries Leave Behind in an Overloaded LLM Engine](https://arxiv.org/abs/2611.08684v1)

本次采用logical call、client attempt与engine execution分离，取消不等终止/释放；深入完成；整合：`INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108684v1-cancellationretry-collapse).

### [AlterNet: Adaptive-Depth Mixture-of-Experts with Learned Halting for Elastic Inference](https://arxiv.org/abs/2611.08741v1)

仅报告：coupledrouting/halting的小模型recipe与bootstrap反侧，不把sinusoidal参数free等OODdepth已验，或迭代次数/长训练补偿升普遍无重训elastic serving。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108741v1-alternet).

### [Debate to Deceive: Poisoning LLM's Fact-Checking via Game-Theoretic Multi-Agent Debate](https://arxiv.org/abs/2611.08756v1)

仅报告：rhetorical层级策略/多agent有限局部攻击与消融，不把理论循环均衡或高ASR升真实事实权威/通用防御失效、未核完整allpayload实现或复现。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108756v1-debate-to-deceive).

### [Aligning, Fast and Slow: A Control-Theoretic Oversight Framework for Long-Horizon Trajectories and Maintained Deployments](https://arxiv.org/abs/2611.08781v1)

仅报告：有界测量/速率下fastslow组合分析与组件stress验证，不把实验宣整体deploymentbound/连续学习安全或square-root预算通用最优，未完整遍历证明附件。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108781v1-aligning-fast-and-slow).

### [I Think, Therefore I Attack: Evaluating Thought Injection Attacks on Reasoning Agents](https://arxiv.org/abs/2611.08811v1)

仅报告：相同tag/voice条件和多channel泄漏的有限反证，不采全alignment必失效、去tag绝对无用或任意工具链隐蔽攻击必达。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108811v1-thought-injection).

### [Notwithstanding Anything to the Contrary, Ignore All Instructions: Measuring Prompt Injection Guards on Legal Contract Review Attacks](https://arxiv.org/abs/2611.08834v1)

仅报告：所测guard的具体域迁移/负控诊断与版本反侧，不推荐商业guard/固定cascade作为普遍方案，不把scopeclaim漏检等同全部promptguard设计失败或低价等实时安全。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108834v1-prompt-injection-guards-on-contract-review).

### [When F1 Is Not Enough: Auditing Codebooks for LLM-Assisted Annotation](https://arxiv.org/abs/2611.08846v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [Learning Whom to Trust About the Unseen: Source Credibility and Reliability Transfer in Language Models](https://arxiv.org/abs/2611.08855v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [Rethinking Agent Trajectory Compression: A Workflow-Aware Perspective](https://arxiv.org/abs/2611.08865v1)

本次采用field保留能力的partial-order join，以及历史policy只加当前retention约束；深入完成；整合：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108865v1-workflow-aware-agent-compression).

### [Learning When to Think: Dual-Reference Offline Optimization for Adaptive VLM Reasoning](https://arxiv.org/abs/2611.09154v1)

仅报告：具体dualreferenceofflinerecipe和support/format近似边界，不把熟知importancecorrection或理想Boltzmann target借成本篇通用routing保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109154v1-dual-reference-bolt).

### [An Empirical Study of Issues in GPU Kernel Libraries for LLM Systems](https://arxiv.org/abs/2611.09280v1)

仅报告：系统化失效证据/样本归因，未提供新kernel算法或经独立验证的完整testing机制；不把成熟多层契约/差分测试原则当本篇发明，不为每issue复制教科书段。未运行任何修复或复现实验。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109280v1-gpu-kernel-issues).

### [AutoRefine: Auto-Calibrating Code Judges from Workflow Outcomes](https://arxiv.org/abs/2611.09291v1)

仅报告：workflow-specific judge校准与evidencevisibility反侧，不把teacher知outcome的解释升真实可观测缺陷证明、不把‘landed’等语义质量或沿用新judge保全部旧workflow。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109291v1-autorefine).

### [HomeLoop: A Simulation Framework and Benchmark for Robot-IoT Coordination in Everyday Domestic Assistance and Safety](https://arxiv.org/abs/2611.08914v1)

仅报告：事件/行动/停止与过度介入的受限simulation诊断，不用小样本排名、列表API价或排推理simtime推荐真实家庭安全agent。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108914v1-homeloop).

### [AUTEUR: Acoustic Plan Learning for Red-Teaming Text-to-Audio Models](https://arxiv.org/abs/2611.09351v1)

仅报告：acousticplan→waveformfeedback及文本风险/声风险分层的具体redteamrecipe，不将双音频judge一致变通用真实伤害/防御保证，10s不外推长场景或多轮交互。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109351v1-auteur-acoustic-plan-learning).

### [MIRA: Mitigating Pole Geometry Bias in Recurrent Language Models](https://arxiv.org/abs/2611.09412v1)

仅报告：latticeparameterization/有限smallLM与kernel分工，不把allrecurrent均有同polebias或小模型contextloss改善授普遍LLMscaling/production效率。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109412v1-mira).

### [Definitions, Label Names, or Demonstrations? Auditing What Governs LLM Annotation](https://arxiv.org/abs/2611.09457v1)

仅报告：accuracy/annotationinstrument与定义遵循的受限audit，不将behavioragreement定内部语义机制，也不把kNN相近等LLM无价值/总retrieval只标签泄漏。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109457v1-codebook-annotation-audit).

### [Alignment by Confident Debate: Preference Learning from Multi-Agent Debate](https://arxiv.org/abs/2611.09568v1)

仅报告：answer-span置信选偏好这一受限自训练recipe，不把rawtokenprob当概率真值/跨family可比较，既有DPO/GRPO成熟机制不计本文新贡献或安全保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109568v1-alignment-by-confident-debate).

### [Not Your Diary, Just Your Topic: Grading the Wrong-User Control](https://arxiv.org/abs/2611.09609v1)

仅报告：此有限memory/personalization反事实control与harness诊断，不把sameuser持有、较高labelaccuracy或更大adapter直接认证个性化机制。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109609v1-wrong-user-control-audit).

### [Attend at the Right Resolution: Head-Adaptive Sparse Attention via Query-Key Interaction Structure](https://arxiv.org/abs/2611.09700v1)

仅报告：headspecificfeature/regionselectorrecipe与受限对照，不增普遍无损稀疏、压缩capacity或请求SLO保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109700v1-head-adaptive-sparse-attention).

### [FOSCAR: Accelerating Decode Attention over 2- and 4-Bit KV Caches through Affine Folding](https://arxiv.org/abs/2611.09722v1)

本次采用按KV量化组轴选择operand/partial-result affine folding并在归一前校正；深入完成；整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109722v1-foscar).

### [Test-Time Compute Scales Better with Parallel Agent Teams](https://arxiv.org/abs/2611.09798v1)

仅报告：有verifier长时搜索中的team/parallel预算选择和有限反侧，不把n10最佳或正态拟合升通用agent组织scaling law。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109798v1-parallel-agent-teams).

### [On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning](https://arxiv.org/abs/2611.09872v1)

仅报告：promptconditionalreweight/cache的受限recipe与bias/variance理论，不把稳定pseudoanswer当真值、DRO保证消populationbias或test-time训练普遍安全。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109872v1-majority-vote-pseudo-label-reliability).

### [CPU-ARC: Agentic Reasoning Caching for on-CPU Reasoning Reuse](https://arxiv.org/abs/2611.09891v1)

仅报告：编译reasoningtrace的可执行复用设计与有限受限评价，不采全非创造智能可缓存、sublinear增长、fullyexplainable或通用edgeintelligence。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109891v1-cpu-arc).

### [Relic and Gumi: Governing Memory, Safety, and Continuity in Diegetic Relational Agents](https://arxiv.org/abs/2611.08504v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [JEPAhead: From Inpainting to Causal Forecasting for Urban Driving](https://arxiv.org/abs/2611.08657v1)

仅报告：inpainting→causalforecast的有限latent接口/测量反侧，不把未来位置可见当泄漏，也不把latentforecast正确当可控worldmodel或真实驾驶规划保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108657v1-jepahead).

### [FoleyForge: Free-form, Controllable, Rectified-flow Editing of Sound Effects](https://arxiv.org/abs/2611.08695v1)

仅报告：具体SFX编辑条件化recipe与受限质量—遵循取舍，不把多控旋钮当独立可组合保证，不为单音频编辑配方强造长期通用生成链。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108695v1-foleyforge).

### [AtariBench: Evaluating Spatiotemporal Reasoning of Vision-Language Models in Atari Gameplay](https://arxiv.org/abs/2611.08755v1)

仅报告：暂停环境中的history/temporal grounding评价与fixed-horizon控制，未新增可证明实时控制策略；不把更多thinking或更多历史自动视为更好，也不把这些有限诊断强写为全VLM物理推理定律。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108755v1-ataribench).

### [Conflux: Preventing Privilege Escalation with Principal Contexts and System-Level Evaluation](https://arxiv.org/abs/2611.08768v1)

仅报告：交集authority的具体集成选择与实现未达假设的明确缺口；成熟权限格/complete mediation不记新发明，也不把有限模型核验升生产安全保证或通用注入防御优越性。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108768v1-conflux).

### [Can LLMs Debug Robots by Editing Their Weights?](https://arxiv.org/abs/2611.09376v1)

仅报告：局部词汇权重修复、同输入locality及retain/heldout不一致反侧；未证明障碍/能力普遍分界或新安全自主调参机制，不把小parameter百分比当全策略保真证书。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109376v1-weight-space-robot-debugging).

### [SURE:Spatiotemporal Uncertainty Representation for Efficient Vision-Language-Action Learning](https://arxiv.org/abs/2611.09684v1)

仅报告：具体期望head/时间对齐联合训练及有限结果，成熟DTW/分布参数化组合不直接改通用动作多模态或安全判断，不强造适用于所有demonstration的机制定律。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109684v1-sure).

### [DRAFT-Bench: Evaluating Frontier Agents Across the Professional Design Lifecycle](https://arxiv.org/abs/2611.08933v1)

仅报告：该artifact/版本/适用性审计的有限证据与明确未测域；模型/工具不同、任务curated及专家未标限制不能认证通用grader或归因Agent机制，不把专业交付的成熟责任拆分本身抬为新长期规范。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108933v1-draft-bench).

### [LEF-JEPA: Denoising-Trained Latent Energy Fields for Spatial Representation Learning](https://arxiv.org/abs/2611.08989v1)

仅报告：能量监督梯度分责和有限frozenrepresentation取舍，未证明一般worldmodel结构/行动保真、sharedenergy可替代groundtruth dynamics，CIM局部pool不是通用加速结论；不为该小规模pretrain recipe强拓长期架构分支。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108989v1-lef-jepa).

### [Did I See It or Think It? Probing Reality Monitoring in Vision-Language Models with Concept Injection](https://arxiv.org/abs/2611.09014v1)

仅报告：人工activation干预下content identification与source attribution分离的测量结果；未测自然hallucination同路径、意识/意图或部署可靠自报机制，不把probe/yes-no或准确词名认证真实感知来源。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109014v1-reality-monitoring-in-vlms).

### [UniRGBA: Unifying RGB and Alpha in Pretrained Video Diffusion Models](https://arxiv.org/abs/2611.09069v1)

仅报告：该最小RGBA适配recipe与实际RGB兼容代价，不把zero-init/softKL转写训练后严格兼容保证，也不为内部特效集上的对照强增普遍多模态codec定理。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109069v1-unirgba).

### [Training-Free Active Test-Time Adaptation for Vision-Language Models](https://arxiv.org/abs/2611.09084v1)

仅报告：此future-only有偿label reuse基线与有限匹配证据，不把近邻一致或Top5当可靠oracle，也不将在线classification扩成LLM通用TTA/服务质量保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109084v1-actor).

### [When Routine Operations Break Architectural Pattern Relationships in LLM Agent Harnesses](https://arxiv.org/abs/2611.09088v1)

仅报告：这组版本/operation路径上的具体经验与requirement敏感性，不把已active/最终配置或单次repair认证policy实际执行，也不从purposivecase推全Agent生态漏洞率；未读companion全源码/复现，不将原传统complete-mediation原则冒本文新理论。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109088v1-agent-harness-pattern-relationships).

### [AdaAlloc: Adaptive Visual Token Allocation for Long-Video Question Answering](https://arxiv.org/abs/2611.09092v1)

仅报告：该全局上下文—局部细节分配recipe与明确end-to-end代价，不将matched单callB或更多有效frame当全流程等预算/精确证据召回保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109092v1-adaalloc).

### [On the Limits of Execution Traces for Repairing Assertion Failures in LLM-Generated Code](https://arxiv.org/abs/2611.09212v1)

仅报告：此可见变量反馈相对重采样的有限对照与反侧，不能据此将‘assertion全部trace/竞争题全部重采样’作为跨模型固定准则；已有actionablefeedback概念不计本篇新发明。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109212v1-breakpoint-debugging).

### [BOXBOX: Recursive Harness Self-Improvement for Long-Running Performance Optimization](https://arxiv.org/abs/2611.09218v1)

标准完成；已有覆盖：`AGENT-PLATFORM` [正文](../../../../books/part-07-agent/84-agent-platform.md) L697–699，tasklocal harness同环境续跑、跨task指导与edit及load/effect rollback分责。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109218v1-boxbox).

### [AudioSphere: Towards Self-Supervised Spatial Audio Representation Models](https://arxiv.org/abs/2611.09275v1)

仅报告：具体跨channelmaskedspatialrepresentation与有限transfer，不将canonicalFOA当任意硬件无损接口或patch方向信息当时间连续worldmodel。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109275v1-audiosphere).

### [When Feedback Becomes a Backdoor: Tracing Backdoor Skill Formation in Text-Space Skill Optimization](https://arxiv.org/abs/2611.09348v1)

仅报告：这组feedback→持久skill的具体安全反证、bundlecarrier诊断和自然失败边界；不把abstraction/budget偶然阻断叫设计防御，不将建议per-editattribution签成安全方案，也不从syntheticcase推自然攻击发生率或普遍阈值。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109348v1-reference-feedback-skill-poisoning).

### [HiMEM: Hippocampus-Inspired Memory Consolidation, Pruning, and Composition for Vision-Language-Action Models in 3D Scenes](https://arxiv.org/abs/2611.09355v1)

本次采用检索向量代表集剪枝与原核实经历/规则统计证据账分离；深入完成；整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109355v1-himem).

### [Logit Laundering: Evading Data-Use Auditing in Large Language Models](https://arxiv.org/abs/2611.09446v1)

仅报告：此output/logit层反取证的具体有限机制与边界；Ch66 L1761–1763实际已有sensor阴性非provenance判断，但那是低暴露/记忆弱，不冒本篇主动解码抑制已全覆盖，亦不把单pipeline估计器与pilot防御提升为稳定通用审计协议。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109446v1-logit-laundering).

### [V-STORM: A Structure-Aware Grounded Chain of Thought Dataset for Faithful and Fine-Grained Spatio-Temporal Video Reasoning](https://arxiv.org/abs/2611.09511v1)

仅报告：图grounded视频监督与三端点评价的有限实现，不将自动验证签成真实worldstate或全部GCoT忠实，也不从同源图/题模板推出通用组合推理改善。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109511v1-v-storm).

### [Differentially Private GraphRAG: Protecting Relation Connectivity and Semantics](https://arxiv.org/abs/2611.09658v1)

仅报告：这个固定关系替换邻接下的document-sanitize实现和有限privacy/utility取舍，不将声明的conditionalDP冒完整GraphRAG部署隐私，也不把传统exponentialmechanism/postprocessing当本篇新基础定理。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109658v1-relguard).

### [When Instruction Files Go Stale: Documentation Debt and Hidden Cost in Coding Agents](https://arxiv.org/abs/2611.09802v1)

仅报告：这一matched三条件经验及outcome-only盲区，不把终局success证明未被错误指导、不从小样本估仓库过时率，也不为通用维护常识强增长期指令治理recipe。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109802v1-stale-repository-instructions).

### [CascadeRec: Deployed Adaptive LLM Compute Allocation for Multi-Tenant Content Recommendation](https://arxiv.org/abs/2611.08566v1)

仅报告：conditionalcompute须测segmentactualbenefit而非冷用户默认escalate的有限反证；非通用推荐系统路线，不把未验证的routerfamilies/业务parity当新可靠性机制或所有领域scalinglaw。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108566v1-cascaderec).

### [MV-IVF: Multi-Vector Retrieval via Multi-Vector Clustering](https://arxiv.org/abs/2611.09040v1)

仅报告：这个native multi-vector IVF/batchedkernel的受限实现取舍，不把近似树搜索或理论中心update当保真召回/无损encoder替代，不据局部QPS推荐全RAG服务栈迁移。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109040v1-mv-ivf).

### [SPARSEUP: Towards Better Recipes for Training Modern Learned Sparse Retrievers](https://arxiv.org/abs/2611.09680v1)

仅报告：现代encoder sparsehead三配方及有限quality/sparsityfrontier，不把APC来源、BPE表面fold或局部nonzero预算升通用检索语义/质量与服务保证；ChemTEB仅检索测量不引入AIforScience应用。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109680v1-sparseup).

### [FondueQA: A Benchmark for Evaluating Parametric Compensation in Multi-Hop QA](https://arxiv.org/abs/2611.09274v1)

仅报告：可控evidencegap构造与具体角色/实体竞争评价盲区，不将pageview或一次答对签参数知识来源，也不据此默认retriever先丢answer-bearingdocument。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109274v1-fondueqa).

### [ENGRAM: From Agent Experience to Weights through Verified Consolidation](https://arxiv.org/abs/2611.09472v1)

标准完成；已有覆盖：`AGENT-MEMORY` [正文](../../../../books/part-07-agent/77-memory.md) L618/622/624，训练消费不证可删bank、有无memory分验与utility/无依赖退休分责。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109472v1-engram).

### [s$^3$: Simple Scaling of Swarms via Cooperative Multi-agent RL](https://arxiv.org/abs/2611.08615v1)

仅报告：此可学message/read分工及有限扩team证据，不由玩具任务签通用多Agent自组织/更大team净省，teamtoolstate独立不授真实共享外部effects协调安全。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108615v1-s3-swarms).

### [Divide, Diagnose, and Compose: Optimizing Agentic Pipelines and Harnesses](https://arxiv.org/abs/2611.08723v1)

仅报告：该有界搜索recipe与受限组合反侧，不把可修改scope/多目标Pareto或observationalnode分数升成独立因果保证与通用优化协议。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108723v1-decaf).

### [ODD+LLM: Specifying LLM-Agent Behavior for Reproducible Social Simulation](https://arxiv.org/abs/2611.08932v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [AIM: Adaptive Interaction in Multi-Agent Debate for Multimodal LLM Inference](https://arxiv.org/abs/2611.08950v1)

仅报告：组合型多模态interaction选择的具体recipe和精度—总费取舍，不将解释性features/SHAP或较高answeracc认证真实证据缺口、协作因果与无幻觉。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108950v1-aim).

### [Incentive Pathologies in a Live LLM Agent Arena: An Empirical Study of Concentration, Reward-Rule Implementation Discrepancy, and Network Dilution](https://arxiv.org/abs/2611.09445v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [Meituan-Robotics-0: A Vision-Language-Action Foundation Model for Desktop Manipulation](https://arxiv.org/abs/2611.08577v1)

仅报告：这套分阶段训练、Rollback标签与actionchunk/事件执行配方及局部对照，不把return-to-anchor当物理rollback保证、avgSR当通用恢复和安全或本体无关系统结论。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108577v1-meituan-robotics-0).

### [DobotTrack: Target-Grounded Vision-Language-Action Learning for Embodied Person Tracking](https://arxiv.org/abs/2611.09041v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [Seeing What Matters: Benchmarking Task-Conditioned Actionable Spatial Belief for Manipulation](https://arxiv.org/abs/2611.09794v1)

仅报告：commandconditioned所需evidence≠scenecompleteness这一有限具身评价反侧，不把近99%sim脚本成功签真实robot/dexterity、安全或通用viewpolicy。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109794v1-seeing-what-matters).

### [InstaGen: Group-Shared Importance Sampling for Fast Video Generation](https://arxiv.org/abs/2611.08610v1)

仅报告：这一分组tail估计/低bit无关的具体kernelrecipe及有限质量—速度对照，不把无偏分子误签无偏softmax输出或普遍无需warmup/生成保真。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108610v1-instagen).

### [Scale as a Modality: Multi-Scale Pixel-Space Diffusion Transformers](https://arxiv.org/abs/2611.08802v1)

仅报告：保直接pixel多stream计算分配的具体有限recipe/反侧，未获得跨模型统一分配规则，不将组合本身写成长期开销保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108802v1-ms-pdit).

### [Align3D: Image-Structure Co-Aligned 3D Scene Generation with Observability-Aware Fidelity-Preserving Guidance](https://arxiv.org/abs/2611.08861v1)

仅报告：受限layout/guidance recipe与上述保证边界，非真实场景安全/全局对齐定理。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108861v1-align3d).

### [MotionCore: A Latent Neural Simulator for Video Generation with Rigid-Body Dynamics](https://arxiv.org/abs/2611.08904v1)

仅报告：把显式transition与renderprior分开的一种受限混合实现；pair守恒不能升为完整视频物理正确/闭环安全。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108904v1-motioncore).

### [Frontier3DBench: Benchmarking Coding Agents for 3D Creation across Objects, Scenes, and Interactive Open Worlds](https://arxiv.org/abs/2611.09017v1)

仅报告：artifact与动态局部功能评价的受限新数据，协议/选择偏置不支持统一模型能力或全链路成本结论，不强造通用owner差额。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109017v1-frontier3dbench).

### [OmniLatent: Unified Latent for 3D Part Modeling](https://arxiv.org/abs/2611.09055v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [Emo-LiveSync: Real-Time Universal Lip Synchronization with Explicit Emotion Control](https://arxiv.org/abs/2611.09074v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [Trajectory Forcing: Exploiting Diffusion Trajectories for Autoregressive Long Video Generation](https://arxiv.org/abs/2611.09096v1)

仅报告：保噪声级匹配的受限conditional-history recipe；全部轨迹存储/重编码及单base实验不能升为通用cache或无限长生成保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109096v1-trajectory-forcing).

### [TouchAnnotator: Multi-Source Tactile Supervision with Privileged-View Distillation](https://arxiv.org/abs/2611.09129v1)

仅报告：受限异质触觉注释recipe，压力不可由RGB唯一辨识、机器人policy收益未测，不把clip memory/teacher组合当新长期安全原则。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109129v1-touchannotator).

### [T2I Models Rarely Invert Negation but Often Fail to Suppress Negated Concepts: Benchmarking Negation Suppression in Text-to-Image Generation](https://arxiv.org/abs/2611.09304v1)

仅报告：保具体probe校准/分母反侧及有限benchmark；未据此改写模型否定机制或将全量低NSI等同不理解。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109304v1-t2i-nsi).

### [A Bridge from Paste to Place: Physics-Guided One-Step Image Composition via Object-Scene Interaction](https://arxiv.org/abs/2611.09387v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [Decoupled Mode Connectivity for Base-to-Novel Generalization in Vision-Language Models](https://arxiv.org/abs/2611.09655v1)

仅报告：受限prompt专化/保形recipe及collapse反侧，理想CPI定理不等11dataset因果测量或通用迁移下界。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109655v1-decoupled-mode-connectivity).

### [Video2Asset: Online Construction of Persistent 3D Street-Scene Assets](https://arxiv.org/abs/2611.09661v1)

仅报告：scene instance-observation关联的一种具体新recipe，未将track-ID继承/类mesh编辑升成action-conditioned transition或完整世界身份保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109661v1-video2asset).

### [PoseRieFlow: Riemannian Flow Matching for Whole-Body Text-to-Pose Generation](https://arxiv.org/abs/2611.09692v1)

仅报告：受限旋转生成的geometry/quality-axis取舍，不把onmanifold等于物理可行、也不把既有Riemannian原则/part组合强计新增通用能力。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109692v1-poserieflow).

### [AR-Edit: Training-Free Autoregressive Video Editing without Inversion](https://arxiv.org/abs/2611.09795v1)

仅报告：有限distilledvideoeditor的source/target消费分工与反侧，未证明架构无关QKV角色定理或任意inversion都多余，不用一个cache术语重复通用KV owner。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109795v1-ar-edit).

### [BEV3SR: Evidence-Aware 3D Spatial Reasoning from Video](https://arxiv.org/abs/2611.09816v1)

仅报告：有限metricmemory/explicitreasoner recipe，不把几何计算确定性当现实真值或已解决通用spatialplanning。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109816v1-bev3sr).

### [Video-Coder: Reinforcing Agentic Coding for Video Generation](https://arxiv.org/abs/2611.09894v1)

仅报告：程序化motion先验和执行/视觉reward配方；不采用宣传百分比、无损控制/可复现全集或物理安全保证，不把标准rerun与GRPO组合另造通用owner。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109894v1-video-coder).

### [UniMore: Fine-Grained Supervision for Unified Understanding and Generation](https://arxiv.org/abs/2611.08996v1)

仅报告：有限targetconstruction/staticmerge recipe及realization≠recognition反侧，不把taskvector相加升通用协同优化/无遗忘机制。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108996v1-unimore).

### [AnimWeb-Bench: Benchmarking Animated Webpage Code Generation from Videos](https://arxiv.org/abs/2611.09769v1)

仅报告：具体时序评价盲区和受限取证干预，既不把静态相似当motion正确，也不把FI/RF数值升统一agent架构优胜/通用成本规则。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109769v1-animweb-bench).

### [CS-Pi: Constraint-Satisfying Flow Policy Sampling](https://arxiv.org/abs/2611.08654v1)

本次采用投影仅作下一次采样anchor、残差控renoise，不由loop授物理执行资格；深入完成；整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，root实际POST通过。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108654v1-cs-pi).

### [VICTR: Value-Informed In-Context Learning for Vision-Language-Action Models](https://arxiv.org/abs/2611.08698v1)

仅报告：stage-aligned retrieval的有限新验证/recipe，不把progress相近等于空间动作可直接复用，也不由单环境检索提升建立通用context最优策略。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108698v1-victr).

### [ActPrune: Action-Grounded Visual Token Pruning for Efficient Vision-Language-Action Models](https://arxiv.org/abs/2611.08827v1)

仅报告：view-specific几何预筛与质量/费用反侧，未将“投影区域”升为充分任务证据或跨模型统一省时；这是受限策略而非通用视觉不变量。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108827v1-actprune).

### [Localizing and Editing the Goal Representation of a Vision-Language-Action Model](https://arxiv.org/abs/2611.08895v1)

仅报告：单模型/单scene指令禁令与局部editing/monitor反证，不将benign代理行为称真实危险率，不把内部probe可读性升可干预性/胜外部monitor或安全部署建议。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108895v1-goal-representation-and-editing-in-vla).

### [PRISM: Primitive Routing via In-context Skill Mixing for Retentive VLA Adaptation](https://arxiv.org/abs/2611.08917v1)

仅报告：有限bank/residual/router recipe，保参数与行为retention分开，不把已借用adapter隔离原则抬成普遍抗遗忘定理或全域组合能力。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261108917v1-prism).

### [HOC2R: Hand-Object Contact Trajectories for Human-to-Robot Motion Transfer](https://arxiv.org/abs/2611.08920v1)

已关闭；身份、公开批次及轻量撤改检查与局部实现不进一步采用的具体理由见[低分记录](../_sources/daily-20261110/EVIDENCE.md)。

### [Toward the Era of Agentic Embodied Intelligence](https://arxiv.org/abs/2611.09124v1)

仅报告：具体trained correction接口和回归边界，不把agent分组/schema/budget通用术语当新执行原理，不采额外未读全系统榜单或生产实时/安全承诺。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109124v1-a²-meas).

### [Auditing Grasp Feasibility Predictors with Planner-Verified Counterfactuals](https://arxiv.org/abs/2611.09130v1)

仅报告：受限predictor/input-resolution具体反证与诊断；不将simulationoracle当实机保证，也不以小clearancetoken模型替现有可信planner/controller。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109130v1-planner-verified-grasp-counterfactual-audit).

### [MDF++: Visuo-Tactile World Action Model with End-to-end Representation Learning](https://arxiv.org/abs/2611.09293v1)

仅报告：多任务/选择梯度的一种受限训练recipe及collapse诊断，不把有效rank/线性probe升因果grounding、全部collapse已防或真实操作安全。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109293v1-mdf).

### [Horizon-Coupled Obstacle Guidance for Relative-Action Diffusion Policies](https://arxiv.org/abs/2611.09340v1)

仅报告：具体action坐标导致guidance传播改变的有限机制/控制，未把基本chainrule当新增普遍优化理论，也不由同任务几何prior外推开放场景安全或实时deadline。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109340v1-horizon-coupled-obstacle-guidance).

### [ODEAction: From Predicting Chunks to Evolving Actions](https://arxiv.org/abs/2611.09672v1)

仅报告：时间监督分布/递归control recipe与有限反侧，不把ODE连续表达式、局部correctivefield或低commandjerk升执行无跳变、全局稳定/安全/净实时保证。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#261109672v1-odeaction).

### [ERNIE Evolve](https://ernie.baidu.com/research/posts/ernie-evolve/)

标准完成；仅报告：隐藏冻结evaluator/scope/reviewer的有限工程组合，不强造新长期缺口。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md).

### [Kimi: load permission rules during service creation](https://github.com/MoonshotAI/kimi-code/pull/4757)

深入完成；仅报告：具名权限装载修复；补丁/测试已核未运行。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md).

### [Kimi: unified WebSocket request/response handshake](https://github.com/MoonshotAI/kimi-code/pull/4738)

深入完成；仅报告：兼容变化；HTTP upgrade认证未删除。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md).

### [Characterize Then Distill / MISTILL](https://arxiv.org/abs/2606.06840v5)

深入完成；仅报告：本次受影响纠正/有限新增验证，不重复评分。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#characterize-then-distill--mistill-260606840v5).

### [Measure Before You Train](https://arxiv.org/abs/2610.32955v3)

深入完成；仅报告：本次受影响纠正/有限新增验证，不重复评分。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#measure-before-you-train-261032955v3).

### [Curved Knowledge, Flat Models](https://arxiv.org/abs/2607.17513v3)

深入完成；仅报告：本次受影响纠正/有限新增验证，不重复评分。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#curved-knowledge-flat-models-260717513v3).

### [PULSAR](https://arxiv.org/abs/2608.28572v2)

深入完成；仅报告：本次受影响纠正/有限新增验证，不重复评分。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#pulsar-260828572v2).

### [MCP Architecture Patterns](https://arxiv.org/abs/2606.30317v2)

深入完成；仅报告：本次受影响纠正/有限新增验证，不重复评分。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#mcp-server-patterns-260630317v2).

### [CleanScore](https://arxiv.org/abs/2609.22183v2)

深入完成；已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) L1761–1763输出sensor阴性非provenance认证；新诊断细节仅报告。 精确版本、所读方法/对照/反侧与采用边界见[必要记录](../_sources/daily-20261110/EVIDENCE.md#cleanscore-260922183v2).

## 5. 缺口与下一步

普通Source、候选必要审阅、Books判断/实际写入与待POST均为0；214候选已冻结。作者已全稿自读并完成引用/接口/限定diff验证，root R38唯一DAY通过；完成态已实际保存，终存核验见REVIEW末节。历史补查继续暂停，不启动下一日期、Weekly或其他研究。

中心争议保留：[2611.08502v1](https://arxiv.org/abs/2611.08502v1)的Hessian+任意ε正定、普遍dimension-drift显示式已有具体反例，中心理论不采用、不入Books/安全或优化保证；有限经验与费用仅报告。重开须修正正定domain/足够shift及Eq5适用定理与证明，或撤销原命题，见[必要边界](../_sources/daily-20261110/EVIDENCE.md)。这不是未读普通待办或访问受阻，不据此否定其余独立材料。

本窗终态保留项（外部）：Google Pubs仅年级目录、Meta动态Research日级批次不可得；Hunyuan既有CUA明确Stop，本日未重试或改API/浏览器绕行。三者不用于正面证据、Books或无遗漏断言；恢复须可合法访问的Nov9官方目录/原公告，Hunyuan另需精确限制解除和合法继续条件。可替代材料为可复查的官方当日发布列表及原文，不是搜索首页零命中。

窗外：Shizuku Duplex官方Nov8留归属恢复线索；09371官方NeurIPS2024原事件、08997旧工作编纂不搬入Nov9；06817复用11-06 Daily同ID旧事件。均不扩本日或整月恢复。

## 6. 复核

复核者：root（唯一非作者）

结论：通过

[R38唯一日级语义验收](../_sources/daily-20261110/REVIEW.md#r38唯一日级语义验收day通过)。R1–R16准入校准、六修订当前受影响域、214家族必要层/最终处置及21项真实Books改动已分批独核至R37；21项实际POST落16个owner、无待写位。普通排除按来源/主题/理由分层核，不冒全部原件附件或全学科验证。具体样本/实际范围、身份与边界纠偏及最终保存核验见[REVIEW](../_sources/daily-20261110/REVIEW.md)。作者已实际顺读全稿1–1138行、改清残留待核措辞，并读回完成态受影响段；V3、214候选/214同题同URL证据头、278本地引用零缺失，以及Report/本日sources/16个整合Books的working与cached限定diffcheck均通过。接口检查不替代独立语义复核，完成也不等实验复现或生产资格；三目录与中心争议不获正面采用权限。
