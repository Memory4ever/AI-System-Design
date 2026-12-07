# Daily Research — 2026-11-11

**规范：** V3
**窗口：** 2026-11-10 ～ 2026-11-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-20T14:40:34+08:00

## 1. 结论

北京时间 11 月 10 日的约定主题扫描和日期去重已经收束。当前候选与关闭表有 312 个唯一材料家族（308 arXiv、3 Google、1 Kimi）：303 项已作必要证据判断，其中 302 项支持至少一条有界结论，1 项中心争议不采用；另有 9 项 0–4 分关闭。原 318 项中的 4 项贡献前关闭、2 项安全受限不采用，理由保留在[补充证据](../_sources/daily-20261111/EVIDENCE.md#准入纠偏与隔离)，不把它们算成已经审定的支持证据。

书稿共整合 9 项（7 个知识节点），另有 30 项已有具体覆盖、263 项仅报告、1 项中心争议暂缓；9 项低分关闭另计。此次恢复新增的是 Ch66 的连续采纳门：当每次被采纳的变更成为下轮比较基线时，只保证一次序贯检验有效还不够，还须声明整个采纳历程对真实退化的容忍度。该门以已采纳更新为分母；在报告的假设下给出的是跨轮比例约束，不能据此批准每次更新、累积效用或上线安全。

另两个可复用的边界：一是保存的状态不等于可用的状态。PENSA 的三值载荷不代表整模型位宽，bf16 recurrent state 的舍入可改变长生成行为，VerKV 的逐次 attention 误差证书也不等于全段生成正确。二是通过一种检验不等于满足其上游目标。AlphaProof 的 Lean kernel 不证明人类规格正确；Carbon 的单次与整预算风险不能互换，触觉表示的探测也不能代替动作闭环。

发现范围见[机构扫描](../_sources/daily-20261111/INSTITUTION_SCAN.md)、[首批准入](../_sources/daily-20261111/CALIBRATION.md)和[CL 筛选](../_sources/daily-20261111/CL_SCREENING.md)。Meta、Google Pubs 与混元仍有来源限制；五个日期关系、两项安全受限材料及一个中心争议均作终态保留，见 §5。候选证据、Books 处置、必要写入与独立日级复核均完成，普通待办为零；这不表示外部限制已经解除，也不作无遗漏断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research→Researchindex最新Nov6至Oct26，已越过窗；不用feature卡代替日界 | 已检查 | 仅上述限定入口，无Nov10线索 |
| SRC-ANTHROPIC | Research Mostrecent最新Nov9，后Nov6/5已越过窗 | 已检查 | 仅上述限定入口，无Nov10线索 |
| SRC-GOOGLE-AI | DeepMind Blog三篇明确Nov10已核，OmniNov5；GooglePubs只有year/area，日级目录不可恢复 | 受阻 | 确定三事件必要层已完成；Pubs日级切片隔离，不授零/完整覆盖，须带日期官方列表才重开 |
| SRC-META-AI | Research0行；官方Publications两页前段Nov4→Oct→Sep后混旧条，Blog亦混排；root GET/noscript与本窗补检已核 | 受阻 | 日级目录隔离；需可验证的日期排序/窗口原始结果才重开，不用私有API/历年扫表补零 |
| SRC-QWEN | 官方转qwen.ai；旧静态pageconfig至2025不授覆盖；恢复本站公开retrieval(type=qwen_ai,language=en-US)40条，最新Sep20，已读全部metadata | 已检查 | 仅当前公开目录暴露范围无Nov10线索，不授全渠道无遗漏；[当前目录](../_sources/daily-20261111/QWEN_CURRENT_DIRECTORY.json) |
| SRC-DEEPSEEK | News首屏Sep10/ResearchJun24，另官方changelog实际Date2026-10-17闭合Flash1017，后Sep10 | 已检查 | 限上述时间序入口，无Nov10线索；不把1017名称当日期证据 |
| SRC-MOONSHOT | BlogOverview最新Nov7 2025；org首屏10/43；精确namespace tag的2.5.3 Nov10release/PR4762 core patch已核 | 已检查 | 仅本日steer执行/兼容边界5分深入并具体NC；普通其他fix不全入选 |
| SRC-TENCENT-HUNYUAN | 既有CUAStop未解除；本轮不重试/换浏览器/API | 受阻 | 隔离；限制解除或合法继续条件明确才恢复，不授零 |
| SRC-ZAI | 官方Research全部/时间序Aug26至Dec2025；release-notes最新Aug26 | 已检查 | 上述入口无Nov10线索 |
| SRC-BYTEDANCE-SEED | publicpapers最新Oct25；五topic首屏foundationJun23/visualNov9/audioAug5/infraAug2025/frontierJul7；Seedream5.5正文Nov9 | 已检查 | 已越过窗；无Nov10线索，不扩旧稿或将Nov9置顶当本日发布 |
| SRC-BAIDU-ERNIE | LatestUpdates最新Nov9Evolve，后Nov5FlashBase已越过窗 | 已检查 | 上述限定入口无Nov10线索 |
| SRC-XIAOMI-MIMO | Paper8最新Jun29，Blog15标题；前列正文/真实iframe核toolcallSep27、2.6Sep22、CodeJun10/UltraSpeedJun8/inferenceMay30，Flash Dec16 2025 | 已检查 | 仅当前公开暴露入口；不扩More/历年，不授全渠道无遗漏，原始日期见MIMO_DATE_CONTEXTS |
| SRC-MINIMAX | 英文/中文Blog及Agenttechblog；Nov11H3Image窗外，其余最新Oct/Nov5 | 已检查 | 不把Nov11放入本窗；入口限定非全网保证 |
| SRC-ARXIV | 七主题在12分类Nov10首日有界导航；CL128/其他129/AI55及最后CVRO63完整题摘已筛；crosslisted ID仅定点5个primary new | 已检查 | 约定主题发现到此停止，不将剩余宽NAV变逐项队列；CV/RO 初筛 52 项进入日期/版本分流；现行表按 R63/R116 隔离关闭，12806 由 R111 精确 PDF 补齐；其余按现行表有界处置，非全分类召回保证 |
| SRC-OPENREVIEW | 按需仅恢复具名早稿关系：10022 对应的 NeurIPS AgenticOS workshop/group 无具体条目且精确标题查询返回 403；另点查 11752 的 TMLR forum 为 verification challenge、公开接口 403 | 受阻 | 两项均在 §5 隔离；须原论坛可核首次正文日期与同一版本身份，不扫描整场会议或改现归属 |

## 3. 候选与判断

本表列当前 312 个唯一家族，不新增或挪动原候选日期。公开归属见[原发现清单](../_sources/daily-20261111/CANDIDATE_REVIEW_QUEUE.md)和[日期身份分流](../_sources/daily-20261111/DATE_IDENTITY_STOP.md)；清单保留恢复前路由，当前处置以这里为准。12305 旧以多指标基准准入，经窄补读后已贡献前关闭，详[筛选纠偏](../_sources/daily-20261111/CL_SCREENING.md)。本轮另有 4 项贡献前关闭、2 项安全受限不采用，见[补充证据](../_sources/daily-20261111/EVIDENCE.md#准入纠偏与隔离)。12587/04408/11967/11365/11688 旧公开不重复计；五个必要日期关系保留不列确定本窗候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Guiding Data Allocation for Robust Subpopulation Generalization](https://arxiv.org/abs/2611.12884) | 2026-11-10 |群体风险只靠总data量不可控→Gaussian allocation给subpopulation资源配置条件→需按群体分配而非只加总样本；2+1+2=5，仅中心一致性问题域深入 | 争议 | 暂缓：中心公式/表不一致隔离；需明确erratum/一致结果重开 |
| [HiVe-Mem: Interleaving Horizontal Memory Expansion and Vertical Evidence Composition for Multimodal Agents](https://arxiv.org/abs/2611.12872) | 2026-11-10 | 图扩展召回与逐memory证据形态选择分责；2+1+2=5 | 标准完成 | 已有覆盖：AGENT-MEMORY，[Ch77有预算关联回忆与多模态视图](../../../../books/part-07-agent/77-memory.md) |
| [Where Does Alignment Emerge and What Does It Mean? A Closer Look at the Platonic Representation Hypothesis](https://arxiv.org/abs/2611.12869) | 2026-11-10 | 深度/宽度可能解释PRH alignment→caption cleaning与独立尺度对照→需重审通用表征汇合的来源；2+1+2=5 | 标准完成 | 仅报告：PRH metric/caption/人口的局部诊断，不把相关性或邻域对齐当通用能力/共享语义机制 |
| [Is Persona Generalization Predictable?](https://arxiv.org/abs/2611.12864) | 2026-11-10 | 微调超参沿同一probit转移线而改layer改变slope，区分弱化学习与抑制跨域转移；2+1+2=5 | 标准完成 | 仅报告：有限persona/probit行为诊断不构成通用层选择或安全recipe |
| [WorkflowArena: Benchmarking Executable Workflow Orchestration in LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2611.12856) | 2026-11-10 | 固定executor换workflow作者的干预，检验编排能力不同于单模型完成率；2+2+2=6 | 标准完成 | 仅报告：workflow作者干预仍混task知识，每配置单run不形成通用topology选型规则 |
| [Mitigating Agentic Deception via Evaluation-Side Partially Observable Games](https://arxiv.org/abs/2611.12835) | 2026-11-10 | 固定monitor可被单边规避→ePoG将monitor/verifier错误置于零和评价博弈→区分理论判错边界与所测近似评价，不授通用安全；2+2+2=6 | 标准完成 | 仅报告：近似评价博弈/clip目标未满足理想uniform-error前提，不授通用抗欺骗机制 |
| [What the Loss Curve Misses: FP4 Pretraining Slows the Acquisition of Rare Facts](https://arxiv.org/abs/2611.12832) | 2026-11-10 | matchedloss仍隐藏长尾知识曝光成本；2+2+2=6，具体训练评价反证域加深 | 深入完成 | 整合：TRAIN-PRETRAINING，[Ch28平均loss与稀有事实曝光](../../../../books/part-04-training-system/28-pretraining.md) |
| [MaxIM: Maximally Informative Incremental Summarization via Reinforcement Learning](https://arxiv.org/abs/2611.12825) | 2026-11-10 | 固定短summary可能丢未来可预测信息→boundedmemory mutual-information与recursivegrounding/asymmetriccritic→压缩效用须连未来依赖；2+2+2=6 | 标准完成 | 仅报告：局部PMI/grounding训练代理依赖privileged target，未形成通用memory压缩准则 |
| [How Well Does AI Peer Review Work? A Benchmark Built from 100 Planted Errors](https://arxiv.org/abs/2611.12820) | 2026-11-10 | planted omissions全部漏检且ensemble覆盖差异，暴露review召回与缺失信息盲点但不测FP；2+1+2=5 | 标准完成 | 仅报告：植入错误召回/omission局部测量，未知自然precision且为Mar/Jun旧alias |
| [Agentic-OPD: Recovering Forgotten Agent Capabilities via On-Policy Distillation for Agentic Tasks](https://arxiv.org/abs/2611.12799) | 2026-11-10 | 后训练遗忘不等只缺更多最终teacher数据→saved checkpoints在student-state有互补coverage/locality→distillation应核teacher阶段与可见states；2+2+2=6 | 标准完成 | 仅报告：局部checkpoint恢复recipe与val选best，不提供通用无遗忘或免费teacher保证 |
| [Large Language Models as a Universal Searcher for Open-World Automated Machine Learning](https://arxiv.org/abs/2611.12791) | 2026-11-10 | NCode统一结构/预算/data-ratio编码与跨域rankingsearch，区分联合搜索与固定recipe；2+1+2=5 | 标准完成 | 仅报告：有限pool/proxy的联合ranking选择，不构成通用最优/忠实CoT或全搜索省费准则 |
| [PORT: Preference Optimization via Robust Token-Level Reweighting](https://arxiv.org/abs/2611.12763) | 2026-11-10 | CDF前向proxy抑制局部噪声token而非整句；2+1+2=5 | 标准完成 | 已有覆盖：TRAIN-DPO，[Ch34 token权重/credit/reduction合同](../../../../books/part-04-training-system/34-dpo.md) |
| [$Σ$-LeWM: Learning World Models via S-Information for Robot Control](https://arxiv.org/abs/2611.12732) | 2026-11-10 | 单核心定点已核contrastive backward/inverse共同约束与MSE/单项factorial反侧，非只防collapse；见ONE_CORE_GATE.md，不授SInformation全局最优；2+1+2=5 | 标准完成 | 已有覆盖 MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [KiteNorm: Variance Regularisation for Stable and Scalable Post-LN Transformers](https://arxiv.org/abs/2611.12729) | 2026-11-10 | PostLN高LR稳定不只初始化→方差正则控制LN Jacobian→需核深度与稳定区间的替代设计；2+1+2=5 | 深入完成 | 整合 MODEL-TRANSFORMER-LAYER [Ch17](../../../../books/part-02-model/17-transformer-layer.md) |
| [Safe Reinforcement Learning for Multi-Turn Clinical Agents: When Dense Rewards Beat Outcome Rewards](https://arxiv.org/abs/2611.12728) | 2026-11-10 | outcomeGRPO提高总reward却onequestioncollapse/稀有高risk退步，densequestioncredit/探索分离又有低acuity过问反侧→sequentialprocedure可靠性需与最终verifierreward分开；具体受控训练失败非临床应用提分；2+2+2=6 | 标准完成 | 仅报告：合成ask-to-commit的support/credit/分项反侧留报告；手设utility、2/60高风险case及heldout后选不形成通用dense-v-outcome选型、最优λ或临床规则，不冒一般support警示已含全部新诊断 |
| [Library of Hands: Fix the Hands, Not the World Model](https://arxiv.org/abs/2611.12678) | 2026-11-10 | 跨机器人失败未必worldmodel动力学差→冻结worldmodel只校commandmap并存重访setup→actuation校准应与环境预测分开；2+2+2=6 | 标准完成 | 仅报告：受限action-map/sensor/world资格下的library实现，未形成可迁移cache-versus-refit准则 |
| [VLA Adaptation with Real and Simulated Data: A Case Study on Robotic Chess](https://arxiv.org/abs/2611.12676) | 2026-11-10 | VLA训练loss/actionerror低不保证真实控制→LRcooldown/checkpointselection与实机反退配对→适配应按执行闭环验收；2+2+2=6 | 标准完成 | 已有覆盖 MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Simulation-aided Reinforcement Learning with Control Variates](https://arxiv.org/abs/2611.12643) | 2026-11-10 | 模拟器有偏不宜直接作目标→control variates只降variance不改变真实target→sim使用可拆目标偏差与估计效率；2+1+2=5 | 标准完成 | 仅报告：保一般true-ratio/独立数据条件CV估计器理论有效；本次不把full-state-reset critic专门化直接迁为LLM后训练、actor或真实预算准则，learned-ratio/mask/EMA与理想定理分开，也不把Ch32 actor baseline叫同一机制 |
| [How Far Does Second-Order Linear Response Predict Quantization Mismatch? Pre-Registered Measurements on Five Language Models](https://arxiv.org/abs/2611.12634) | 2026-11-10 | 二阶量化screen的heavy-tail/对齐与算术失效边界；2+2+2=6，具名数值反侧域加深 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49二阶screen边界](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Adapting Small Language Models to Romanized Nepali: Tokenizer Fertility, Reference Likelihood, and Generation Metrics](https://arxiv.org/abs/2611.12628) | 2026-11-10 | 同数据三seed中fertility/likelihood与生成指标排序分离，限定tokenizerfertility作为能力proxy；2+1+2=5 | 标准完成 | 已有覆盖：MODEL-TOKENIZER，[Ch11 intrinsic与下游分责](../../../../books/part-02-model/11-tokenizer.md) |
| [Evaluating Cross-Signal Coherence in Mammography Vision-Language Models](https://arxiv.org/abs/2611.12574) | 2026-11-10 | 保问题/选项/图像受控perturbation可让confidence不随图改、reasoning与answer矛盾→VLM输出crosssignal不能只用accuracy验收；限本地失效人口，不授普遍因果；1+1+2=4 | 已关闭 | 仅报告：局部4分增量不进一步采用，具体理由见§4 |
| [Language Defaults Before Content: A Causal Layer Map of Multilingual Generation](https://arxiv.org/abs/2611.12538) | 2026-11-10 | contentmatched activationpatching分离默认语言与内容信号的层序，不以翻译分数替代因果机制；2+1+2=5 | 标准完成 | 已有覆盖：WORLDVIEW-REPRESENTATION，[Ch5 donor/位置/置换干预资格](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) |
| [K-prop: Deep Online Learning by Backpropagating Temporal Kernels](https://arxiv.org/abs/2611.12530) | 2026-11-10 | 完整RTRL代价高→temporal kernel近似在线梯度并显式权衡temporal bias→替代单纯截断BPTT的递归训练选择；2+1+2=5 | 标准完成 | 仅报告：slow-derivative/small-tau leaky eligibility recipe，不改写一般LLM/RTRL梯度或大模型预算判断 |
| [Can the Confidence and Decisions of System 1 Models Be Trusted? An Explainability and Perturbation Audit of Jev-Style Decision Models](https://arxiv.org/abs/2611.12521) | 2026-11-10 | typedprobmodelconfidence为dispersiontransform非accuracy，batchquestion干扰与lowFPR指标需单独验；2+1+2=5 | 标准完成 | 仅报告：具名decision-model接口及局部干预，不签通用校准或因果mask训练方案 |
| [Text Grouping Changes Completion-Time Comparisons in Long-Form Simultaneous Speech Translation](https://arxiv.org/abs/2611.12501) | 2026-11-10 | 同translationtext/availability下grouping改变TTS完成差额；效应依backend而异，不签mean排名反转；2+2+2=6 | 标准完成 | 仅报告：离线replay分组敏感性不授等质线上deadline或通用TTS选择 |
| [Prediction with Foundation Models under Deployment Budgets](https://arxiv.org/abs/2611.12466) | 2026-11-10 | 部署foundationmodelquery有限→static/adaptivequery风险与验证预算条件→模型调用预算改变可达prediction界；2+1+3=6 | 标准完成 | 仅报告：有限平均预算/独立validation命题，不采全minimax或硬cap/生产路由保证 |
| [Phrase-Level Speculative Decoding on a Frozen Target](https://arxiv.org/abs/2611.12464) | 2026-11-10 | 独立phrasevocab展开后targetargmax验证，改变draftunit而非仅treewidth并保greedy条件；2+1+2=5 | 标准完成 | 已有覆盖：INFER-SPECULATIVE-DECODING，[Ch48 target逐前缀commit](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Unprompted coordination through shared memory in LLM agents: a locked two-implementation replication and extension](https://arxiv.org/abs/2611.12412) | 2026-11-10 | 双独立实现锁定实验无partnerprompt也经sharedstorecoordination，statechannel不依赖显式委派；2+2+2=6 | 标准完成 | 仅报告：短算术共同key/recheck与visibility局部实证，不把access当intent或生产安全证书 |
| [AutoBuddy: Evaluating Proactive, Always-On Agents on Task Discovery and Execution in a Simulated Workplace](https://arxiv.org/abs/2611.12393) | 2026-11-10 | always-onagent成功不等会发现正确任务→sim一致时序graph obligations分discovery/execution→proactivity需独立分母；2+2+2=6 | 标准完成 | 仅报告：发现—执行的同窗拆账有测量价值；模拟组织的真义务分母及副作用排除不定义开放办公的生产准入。 |
| [Detecting Shadow AI: Unsanctioned LLM Agents on Enterprise Endpoints: A Taxonomy, an Open Detector and a Controlled Evaluation](https://arxiv.org/abs/2611.12377) | 2026-11-10 | 资产活动相似不证身份或处理因果，防御测量须并列初始权限、可见渠道与留存；2+2+2=6 | 标准完成 | 仅报告：仅保资产审计的误报与归因边界，小工作站样例不能通配真实端点或认证隐蔽识别。 |
| [AudioCodex: Streaming Autoencoders for Live Audio](https://arxiv.org/abs/2611.12375) | 2026-11-10 | 低ratecausalcodec不能只验重建→strictcausalencoder/decoder配MeanFlow magnitude与phase恢复→generation/reconstruction/streaming因果约束共同选择，非只10Hz数字；2+1+2=5 | 标准完成 | 仅报告：局部magnitude/phase与短生成proxy的取舍，不签通用codec或电话SLO |
| [Release Sooner, Expose Less: Offloading MoE Dispatch in NCCL-EP under Dual-Batch Overlap](https://arxiv.org/abs/2611.12362) | 2026-11-10 | 同compute-stream DBO下分离dispatchGPU释放与networkprogress；2+2+2=6，仅同stream dispatch采用域深入 | 深入完成 | 整合：INFER-DYNAMO，[Ch52执行/通信边界](../../../../books/part-05-inference-system/52-dynamo.md) |
| [DForkTree: Accelerating Speculative Decoding with Fork-Aware Block Diffusion Draft Trees](https://arxiv.org/abs/2611.12356) | 2026-11-10 | blockdraft各位置分布条件于top1，fork后失配→branch重锚/targetngram PMI与GPU最优tree→树枝不能复用同一前缀proposal概率；2+2+2=6 | 标准完成 | 已有覆盖 INFER-SPECULATIVE-DECODING [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [How Many Exposures Does a World Model Need? Learning Unseen Game Mechanics at Test Time](https://arxiv.org/abs/2611.12324) | 2026-11-10 | 世界模型见过任务不等见过动力学→程序化未见game mechanics曝光/测试时训练→需分离视觉泛化与mechanic adaptation；2+2+2=6 | 标准完成 | 仅报告：局部游戏机制标注、访问样本和在线梯度的实证不能改成无标签世界模型更新规则。 |
| [MNN-Pocket-0.3B Technical Report](https://arxiv.org/abs/2611.12311) | 2026-11-10 | 只取BPE merge依赖保全的词表剪枝局部实现，不把完整训练/部署recipe成熟原则添分；1+1+2=4 | 已关闭 | 仅报告：局部4分增量不进一步采用，具体理由见§4 |
| [Evolving Infra: Agent-Adaptive LLM Serving at Scale](https://arxiv.org/abs/2611.12304) | 2026-11-10 | 固定PDcompute与KVresidency耦合不适agentphase→context hints/phaseadaptiveallocator解耦→agent上下文应作为有边界的serving输入；2+2+2=6 | 标准完成 | 已有覆盖 INFER-DYNAMO [Ch52](../../../../books/part-05-inference-system/52-dynamo.md) |
| [Reconfigurable Action Theories: A Formal Foundation for Dynamically Composable Agent Harnesses](https://arxiv.org/abs/2611.12300) | 2026-11-10 | 固定actiontheory不能描述runtime模块装卸→加载动作改变theory/initializer，保固定片段语义和commutativity条件→harness可组合性需声明模块效应；2+2+2=6 | 标准完成 | 仅报告：有限 ground RAT 的装卸与后继投影是特定逻辑语义，不替代一般插件激活、权限或回滚合同。 |
| [RecoGEM: A Serving System for Production-Scale Generative Recommendation](https://arxiv.org/abs/2611.12296) | 2026-11-10 | generativerecommendation动态candidate/liveartifact不适纯固定denseengine→candidate-state split runtime→serving执行计划须反映动态词表状态；2+2+2=6 | 标准完成 | 仅报告：局部SID/beam runtime工程实现，微kernel和作者production事实不形成通用服务选型 |
| [Depth as a Candidate Source: Portfolio Allocation for Recurrent Test-Time Scaling in Large Language Models](https://arxiv.org/abs/2611.12293) | 2026-11-10 | 更深recurrentreasoning不必保浅层正确解→控制marginalaccuracy后successsets仍non-nested→depth也是候选源而非只停止时刻；2+1+2=5 | 标准完成 | 仅报告：深度组合方案只在冻结模型和名义预算成立，不能改写一般推理深度选择或端到端成本规则。 |
| [RAIL: Representation-Aligned Imitation Learning for Student-Compatible Teacher Policies](https://arxiv.org/abs/2611.12251) | 2026-11-10 | privileged teacher最优不等student可模仿→teacher政策在共同可见latent中训练→teacher选择须受student信息约束；2+2+2=6 | 标准完成 | 仅报告：教师—学生配对与仿真可用视角的冻结接口有限，不能增加一般可实现性或实机资格。 |
| [CADMA: Capacity-Aware Coverage Decomposition for Generative Model Assessment](https://arxiv.org/abs/2611.12243) | 2026-11-10 | geometrycoverage易把modecollapse与drop混算→capacitymatched coverage decomposition→generative评价需控制评估器容量；2+1+2=5 | 标准完成 | 仅报告：半径限幅和容量匹配是特定几何定义下的故障诊断，不是通用生成分布真值或模式判别准则。 |
| [Prune, Don't Merge: Expert Compression of Mixture-of-Experts LLMs on Multilingual Production Tasks](https://arxiv.org/abs/2611.12240) | 2026-11-10 | 同校准prune/merge生产质量差异集中outputcontract而非内容，修正仅学术benchmark近似等价判断；2+1+2=5 | 标准完成 | 已有覆盖：MODEL-MOE，[Ch21 格式/内容与替代gate](../../../../books/part-02-model/21-moe.md) |
| [ECOS: Environment-Calibrated On-Policy Self-Distillation for Language Agents](https://arxiv.org/abs/2611.12232) | 2026-11-10 | OPSD teacherlikelihoodshift不等行为改善→environment commandadvantage校准teacher信用/skills→self-written错误不能无差别回流更新；2+2+2=6 | 标准完成 | 仅报告：所见观测聚类不能认证真实状态等价，双用命令反馈只在封闭任务证明信用分配价值。 |
| [A Cost That Practice Accuracy Hides: Worked Solutions in Self-Generated Training Data and the Compositional Use of New Rules](https://arxiv.org/abs/2611.12225) | 2026-11-10 | workedsolutiontarget节省capture但损新rulecomposition，等domain-token延长训练缩gap但非全预算匹配；2+2+2=6 | 标准完成 | 仅报告：两条人工规则的自训对照保练习与组合迁移差异，等遍数结果不足改写一般 SFT 数据配方。 |
| [A Geometric Invariant of Attention Predicts Head Specialization from Weights Alone](https://arxiv.org/abs/2611.12206) | 2026-11-10 | RoPEcouplingweightinvariant无forward预测headspecialization，并试selectiveYaRN；相关不先当因果；2+1+2=5 | 标准完成 | 仅报告：有限D静态容量诊断，非induction因果/普遍必要性或扩窗成功 |
| [Learning to Act with World Models by Valuing What Comes Next](https://arxiv.org/abs/2611.12200) | 2026-11-10 | worldprediction不等前进价值→对未执行候选predictnext并critic比较、共享可靠性margin gate训练policy/value→imagined辅助更新须校准真实outcome；2+2+2=6 | 标准完成 | 仅报告：未执行后继的排序校准只覆盖已测 margin 和可见状态，不能定义通用世界模型 rollout 或净成本优势。 |
| [Good Views Are Not Enough: Global Counterexamples for Gaussian-Regularized JEPAs](https://arxiv.org/abs/2611.12137) | 2026-11-10 | 好views+Gaussian正则不必保语义→global minima nuisance保留反例→JEPA防collapse目标不能签所需表征；2+1+3=6 | 标准完成 | 仅报告：反例的目标、采样、系数和谱条件一起成立才有意义，不把特定白化方案改写为普遍无效。 |
| [Lost in Rounding: bf16 Recurrent State Makes Hybrid Reasoning Models Think Longer](https://arxiv.org/abs/2611.12127) | 2026-11-10 | recurrentstate舍入影响长生成/cap/loop且同宽SR干预；2+2+3=7 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49状态表示](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [CARE-PO: Controllable Tool-Call Efficiency for LLM Agents](https://arxiv.org/abs/2611.12125) | 2026-11-10 | agent工具预算锚随policy漂移会奖励少用甚至崩溃→固定难度budget与effort tags→成本credit需独立校准；2+2+2=6 | 标准完成 | 仅报告：仅采用本QA fixed-budget/effort/source-floor局部reward recipe与失效；成功reward排序不保policy质量，off-policy floor及必要call误删不形成可迁移无损工具预算/真实费用准则 |
| [System Optimizations for Cost-Efficient Agent Harnesses](https://arxiv.org/abs/2611.12122) | 2026-11-10 | 单核心已定位phase/segment contextstack与cache-read-v-newinput实际成本反侧，少turn不等省费；见ONE_CORE_GATE.md，不以平台标签或作者的汇总降本数字建立贡献；1+2+2=5 | 标准完成 | 已有覆盖 AGENT-MEMORY [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [SCALE: Small-Model-First Concept Abstraction with LLM-Guided Experience Internalization](https://arxiv.org/abs/2611.12120) | 2026-11-10 | 单核心III-C/Eq4–5明确observable signature→heldout neuralparent→ancestor-gated leaf→smallmodelcue，旧parent共存；见ONE_CORE_GATE.md，只收内部化候选接口，非泛pipeline；1+1+2=4 | 已关闭 | 仅报告：局部4分增量不进一步采用，具体理由见§4 |
| [Joi-Bench-Task: Benchmarking Task Coordination in Full-duplex Voice Agents through Interactive Simulation](https://arxiv.org/abs/2611.12118) | 2026-11-10 | full-duplex打断不等任务/报告义务都完成→按tool与speaking时刻独立干预，区分executed/completed/communicated→语音协调需验证未报告义务；2+2+2=6 | 标准完成 | 已有覆盖 AGENT-WORKFLOW [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [SkillDuet: Co-Evolving Models and Skills through Response Feedback](https://arxiv.org/abs/2611.12109) | 2026-11-10 | 模型与skill各自增强可能不兼容→response-shift选skill并globalconsolidation随OPD更新→共同身份变化需闭环核；2+2+2=6 | 标准完成 | 仅报告：技能归并收益依赖封闭环境、用留出轨迹作诊断的分析器和有限 retention 档，不是通用整合准入。 |
| [Calibrating Document-Local Boundaries for Contextual Chunk Retrieval](https://arxiv.org/abs/2611.12097) | 2026-11-10 | late chunk共享doccontext可能削弱局部分界→sibling negatives配熵/margin与chunk-awareattention→contextual retrieval需校准文档内区别；2+2+2=6 | 标准完成 | 仅报告：文档内比较温度和 chunk key 标记是特定 retriever 的替代设计，未形成通用分块、排序或线上成本规则。 |
| [Correct First, Fast Second: What a Local 7B Code Model Can and Cannot Do for GPU Kernel Optimization](https://arxiv.org/abs/2611.12079) | 2026-11-10 | 本地小codeLLM更易加速kernel的预期→固定7B/V100比较correctness、bestofn与scaffold反退→correctness门和速度不能混；2+2+2=6 | 标准完成 | 仅报告：指定 kernel 样本的正确性筛选与重试结果无法决定通用生成流程或系统吞吐。 |
| [MIRIX-2.0: Multi-Agent Memory System](https://arxiv.org/abs/2611.12068) | 2026-11-10 | 保完整sourceofrecord+provenancehypergraph与budgetread，异步去重不重写原记录，区分检索与记忆压缩；2+2+2=6 | 标准完成 | 仅报告：图失败不回滚主存证据有清晰接口价值，但图组织与异步整理收益未分离到足以改写派生层设计。 |
| [Translating KV Caches Between Hybrid-Attention Language Models: MLA Latents, Linear-Attention States and Sparse-Attention Indexers](https://arxiv.org/abs/2611.12062) | 2026-11-10 | hybridcache多对象capture/injection+tokenidentity/recurrentreplay，segmenttransfer与naiveretranslation分离；2+2+2=6 | 标准完成 | 已有覆盖：INFER-KV-CACHE，[Ch45 producer/有序hybrid恢复](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [COMPASS: Composable Policy-Amortized Structured Search for LLM-Based Optimization Modeling](https://arxiv.org/abs/2611.12060) | 2026-11-10 | 固定模板tree无法从execution改善→DQN traversal+共享textspace使新node无需重定义actionspace→检索policy与目录变动可解耦；2+1+2=5 | 标准完成 | 仅报告：可学 DAG traversal 在有限可用子模板检验了选择差额，未建立开放图变化或未知工具的迁移。 |
| [Scale-Invariant Empirical-Bayes Laplace Approximation for ReLU Networks](https://arxiv.org/abs/2611.12031) | 2026-11-10 | ReLU等价尺度会改变EBLaplace prior→canonicalization造scale invariant prior→后验曲率选择须识别参数对称；2+1+3=6 | 标准完成 | 仅报告：固定模型对称性解释参数化影响曲率近似，不迁入一般 LLM 后验或校准。 |
| [Speculative Self-Distillation enables Efficient Knowledge Internalization](https://arxiv.org/abs/2611.12016) | 2026-11-10 | student默认rollout仅distributiondivergence处teacherintervene，混policy平衡onpolicy漂移与offpolicy偏差；2+2+2=6 | 标准完成 | 仅报告：受测阈值只改变 teacher 何时产出轨迹，不给部署接受规则、统一蒸馏目标或节省。 |
| [Robust Domain-Mixture Scheduling for Multi-Teacher On-Policy Distillation](https://arxiv.org/abs/2611.12012) | 2026-11-10 | MOPDworstdomain用相对regression且noisegate/clip，避免高噪声/固有难度劫持预算；2+2+2=6 | 标准完成 | 仅报告：prompt 混合最坏差异易跟随罕见峰值，当前域有限，不立通用后训练 mixture 策略。 |
| [Infrathon: Benchmarking Language Agents for Real-World, Long-Horizon AI Infra Optimization](https://arxiv.org/abs/2611.11995) | 2026-11-10 | 长时infraoptimizationmodelranking随horizon变且二半仍改进，prematurecompletion/invalidtest需独立审计；2+2+2=6 | 标准完成 | 仅报告：测试人口、可见工具和工作时间定义此组基准，不当产品级速度或正确证据。 |
| [EmoHarness: Boosting Multimodal Emotion Understanding with Meta-Harness Evolving](https://arxiv.org/abs/2611.11994) | 2026-11-10 | matchedaudio/Builderholdout与multiplicitycontrol显示harnessevolution增量不成立，证据供给解释主收益；2+1+2=5 | 标准完成 | 仅报告：使用同 judge 且仅一条 builder 路径，不能将质量变化归进化或改写跨模型 harness 搜索。 |
| [FireGate: Bounding Behaviour Change Before Training in Continual RL Fine-Tuning](https://arxiv.org/abs/2611.11979) | 2026-11-10 | 固定底座和 gate 下，未开启的输入计算不变；变化率条件不是所有风险回归或普遍无遗忘；2+1+2=5 | 标准完成 | 仅报告：门控在冻结 trunk 和适用人口给变化上界，不许外推开放任务零遗忘或安全认证。 |
| [Shaping Useful Noise: Energy Distributions Predict Visual Pretraining Quality](https://arxiv.org/abs/2611.11962) | 2026-11-10 | FID可能误判合成pretrain图像→energy distribution shaping/真实直方图重采对照→数据合成质量需换判据；2+1+2=5 | 标准完成 | 仅报告：视觉合成统计与 transfer 的反例限对应参考 scorer 与训练预算，不推出统一数据质量标尺。 |
| [Watching Itself Watch: Self-Auditing Visual Reliance for Video Reasoning](https://arxiv.org/abs/2611.11949) | 2026-11-10 | video推理可能只语言先验→video/no-video divergence与EMAteacher逐token reliancegap监督→答案质量与真实视觉依赖拆开训练；2+1+2=5 | 标准完成 | 仅报告：有无视觉的 teacher 差只是当前 token 监督，不供普遍视觉权重或信用目标。 |
| [The Relative Value of Demonstration Data: Execution Time Limits and Operator Mixtures in Behavior Cloning](https://arxiv.org/abs/2611.11947) | 2026-11-10 | demo价值不只独立质量加总→执行deadline和operator mixture改变data相对收益→clone数据混配需绑定闭环预算；2+2+2=6 | 标准完成 | 仅报告：相同轨迹重计 deadline 揭示小仿真样本的示范互补，不提供跨控制器的数据兑换率。 |
| [Attention Is Only as Good as Its Witnesses: When Higher-Order Layers Help, and When They Do Not](https://arxiv.org/abs/2611.11937) | 2026-11-10 | 高阶attention不必更强→witness family温度/margin/log候选数的必要充分条件→深度解释需与可读证人预算相连；2+1+3=6 | 标准完成 | 仅报告：见证计数和位置间隔只对具名关系语言成立，不改写任意注意架构的表达/学习界。 |
| [An Evaluation of Tabular Foundation Models as Training-Free World Models](https://arxiv.org/abs/2611.11921) | 2026-11-10 | trainingfree TabFM不能自动等于worldplanner→nextstate与多步context对照/1000x慢→data贫乏预测优势不授planning替代；2+1+2=5 | 标准完成 | 仅报告：小结构状态的 ICL 一步拟合和长 rollout 各有代价，未形成真实世界的替代动力学或搜索默认。 |
| [Late but Valuable: Why Deadlines Change the Measured Value of LLM Reasoning](https://arxiv.org/abs/2611.11910) | 2026-11-10 | 推理只测最终答案忽略到达时刻→deadline与arrival耦合可用价值/小模型fallback→固定预算质量需包含逾期成本；仅通用运行时命题不引科学应用；2+2+2=6 | 标准完成 | 仅报告：质量、到达与既有 fallback 的联合评价保留为本受控对照，不从模拟估计推出一般排队或安全保证。 |
| [Spectral Unlearning: Transformer Structure-Preserving Updates for Language Models](https://arxiv.org/abs/2611.11902) | 2026-11-10 | 矩阵structuredspectralupdate叠unlearningobjective，归一linear假设下steepestdirection需精确限定；2+1+2=5 | 标准完成 | 仅报告：只保矩阵更新与失忆/保留分母区别；谱范数方向不替独立删去数据或安全验收。 |
| [Adaptive Entropy-Sparing for Efficient Reasoning](https://arxiv.org/abs/2611.11901) | 2026-11-10 | 相对efficientreference选择性豁免早期高熵token、惩罚尾部，区别uniformlengthpenalty的creditconfound；2+1+2=5 | 标准完成 | 仅报告：有限轨迹的 entropy 选点不成立通用可删内容准则，训练、推理和真实质量须另计。 |
| [Disagreement-Aware Distribution Matching Distillation for Few-Step Diffusion Models](https://arxiv.org/abs/2611.11898) | 2026-11-10 | DMD discrepancy只决定direction会忽略高噪声updateenergy→以teacherfake disagreement连续调幅且区外还原vanilla→方向和步幅资格分开；2+1+2=5 | 标准完成 | 仅报告：噪声段的代理加权不确认任意去噪目标的固定点或训练路径。 |
| [LEGION: Benchmarking Language Agents on Sparse-Signal Investigation Under Adversarial Noise](https://arxiv.org/abs/2611.11896) | 2026-11-10 | 在受限调查测量中，检索到线索与能作有证据结论分开；2+1+2=5 | 标准完成 | 仅报告：合成调查的搜索支持与得出结论分开；当前背景/预算限制防御诊断，不变为真实处置流程。 |
| [Distilling Instructions into Weights: Closed-Form Edits Fix a Robot Policy's Misreading](https://arxiv.org/abs/2611.11894) | 2026-11-10 | VLA口令误读不必全部重训→closedform将known-goodrewording蒸进weights并有随机方向/placement/失败控制→修复语义需区分定位与副作用；2+2+2=6 | 标准完成 | 仅报告：定向编辑能局部调行为并有反退，不授权一般知识写入、模型修改或部署。 |
| [When Answer Decodability Is Not a Decision: Separating Final-Answer and Imminent-Emission Signals in Chain-of-Thought](https://arxiv.org/abs/2611.11892) | 2026-11-10 | imminentmention与finalanswer双targetprobe固定位置/reader，读出强度不等已commit且countercondition反转；2+1+2=5 | 标准完成 | 仅报告：给定切片可读未来文字与答案不重写实时推理时钟或内部因果。 |
| [How Many Candidates Does a One-Step World Model Need? A Random-Codebook Account of Nearest-of-m Training on Frozen DINO Tokens](https://arxiv.org/abs/2611.11887) | 2026-11-10 | nearest-of-m改善1step不必改善planning→randomcodebook解释mode coverage与高维underdispersion→需分离coverage、预测和闭环控制；2+2+2=6 | 标准完成 | 仅报告：多未来支集扩大不伴随所测闭环改进，不从该匹配目标建立世界模型选型默认。 |
| [OverlapAdvisor: Modeling and Adapting Computation-Communication Overlap for Distributed MoE Serving](https://arxiv.org/abs/2611.11857) | 2026-11-10 | MoEoverlap并非总优→two-granularitydependency/costmodel跨103configs选策略→comm/compute策略需按负载与资源竞争；2+2+2=6 | 标准完成 | 仅报告：launch固定局部拟合/粒度工程上下文，不改变全step设计判断 |
| [DeltaForge: A Post-hoc Mixture-of-Experts VLA for Multi-Domain Autonomous Driving](https://arxiv.org/abs/2611.11856) | 2026-11-10 | 各域VLA adapter独立占存→共同SVD子空间+残差与blind routers→posthoc组合需核兼容性和路由信息；2+1+2=5 | 标准完成 | 仅报告：有限同基座动作 delta 融合的容量点不证明 router 可跨领域或时刻有效。 |
| [A Benchmark and Layered Evaluation Protocol for Evidence-Grounded Shared Belief Updating in Connected Robotics](https://arxiv.org/abs/2611.11842) | 2026-11-10 | prefixposteriorreference下relationcontent vs graphserialization对照，endpointscore漏中途belief失效；2+2+2=6 | 标准完成 | 仅报告：合成目标的证据归因与策略变化分开，局部审查/效用不改一般行动授权。 |
| [Correct Answers from Insufficient Histories: A Controlled Study of Agent Memory Evaluation](https://arxiv.org/abs/2611.11840) | 2026-11-10 | matchhiddenreference可能纯猜中→两合法history给完全相同visiblecontext却不同answer证insufficiency→answeragreement不认证memory证据足够；2+2+2=6 | 标准完成 | 仅报告：两份可见相同但后果不同的构造只在限定日志口径成立，未提供通用拒答规则。 |
| [Improving Confidence Estimation in Language Models with Linear Representations of Ambiguity](https://arxiv.org/abs/2611.11838) | 2026-11-10 | ambiguityminimalpairs方向约束finetune子空间并保持accuracy，分离表示可读与confidencecontrol；2+1+2=5 | 标准完成 | 仅报告：任务定义的 ambiguity 线性读数不覆盖其他歧义、事实缺失或通用阈值。 |
| [Exploiting Native Hardware Heterogeneity: Custom GPSIMD Operators for Accelerating Emerging LLM Memory on AWS Trainium](https://arxiv.org/abs/2611.11820) | 2026-11-10 | Trainiumdenseengine不适Engram64bhashlookup→GPSIMD customC++/NEFF注入并共享SBUF→LLM新memoryoperator需按实际异构硬件通道编译；2+2+2=6 | 标准完成 | 仅报告：指定芯片/工具链的核内分工不足改系统 serving 或兼容性结论。 |
| [CaseLaw: A Policy-Decoupled Framework for Training-Free Content Moderation](https://arxiv.org/abs/2611.11812) | 2026-11-10 | 冻结semanticextractor只更新precedentlabel/mapping适应policy，区分policy变更与模型重训；2+1+2=5 | 标准完成 | 仅报告：先例分类须绑定当前人工政策；单平台重标样本不定义通用政策或开放执行。 |
| [HiddenPathQA: A Benchmark for Knowledge Graph Question Answering When Questions Hide Their Paths](https://arxiv.org/abs/2611.11802) | 2026-11-10 | 隐藏goldpath的语义线索及pseudowordcontrol，wholechainselection对比不可逆逐hop评分；2+1+2=5 | 标准完成 | 仅报告：固定候选图的联合搜索只保特定回退机会，不保证开放关系完备或更快。 |
| [Planners Exploit Deterministic Error: Dithered Low-Bit World Models](https://arxiv.org/abs/2611.11780) | 2026-11-10 | 1step低bit误差小不等闭环planning稳→planner利用persistentRTN误差，重画且候选共享dither限制利用→worldmodel量化应验plannererrorcoupling；2+2+2=6 | 标准完成 | 仅报告：一步误差不约束 rollout 排序，当前有限控制的舍入比较没有跨精度规则。 |
| [BridgeKV: Large-Model Prefill and Small-Model Decoding for LLM Inference via KV Cache Translation](https://arxiv.org/abs/2611.11761) | 2026-11-10 | 大模型prefillcache通过learnedlayer/keyvalue映射转小模型decode，实测与servingsimulation分别限定；2+2+2=6 | 标准完成 | 已有覆盖：INFER-KV-CACHE，[Ch45跨模型translation与质量/费用gate](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Creative Priming: Decoupling Process from Product to Escape the Creative Paradox](https://arxiv.org/abs/2611.11740) | 2026-11-10 | primerpolicy与response生成分离使GRPO强化creativeprocess而不强化artifact本身，需核通用训练贡献；2+1+2=5 | 标准完成 | 仅报告：primer 与冻结生成器的双阶段费用保留，代理评分不设创造力目标。 |
| [Why Kubernetes Cannot Contain a Full Lazy-Pulling Cache: Two Impossibility Results and a Bounded, Honest Design for Model Serving](https://arxiv.org/abs/2611.11739) | 2026-11-10 | kubeletaccounting不等bytesowner可回收性，budget/passthrough机制；2+2+2=6，具名可用性/界保证域加深 | 深入完成 | 整合：PLATFORM-KSERVE，[Ch61可选cache写入与必要读取](../../../../books/part-06-ai-infrastructure/61-kserve.md) |
| [Explaining and interrupting collective misalignment in language model systems](https://arxiv.org/abs/2611.11724) | 2026-11-10 | 消息组对照可识别该测试中证据的联合需求，不能证明任意环境下的全局最小；2+1+2=5 | 标准完成 | 仅报告：组合消融只覆盖已测环境与消息集合，不足规定一般审计最小集合或因果归属。 |
| [Autonomous Continual Learning and Knowledge Transfer via Cortex-Inspired Neural Assemblies](https://arxiv.org/abs/2611.11717) | 2026-11-10 | 连续任务全参数干扰→support-set mask routing及maskoverlap replay→task-specific保留/forwardtransfer分开约束；2+1+2=5 | 标准完成 | 仅报告：稀疏路径与共享参数会改变旧能力，有限有标签 support 不能移给开放 LLM。 |
| [Direct GPU Energy Measurements of Batch-Level Sharing in Mixture-of-Experts and Recurrent Models](https://arxiv.org/abs/2611.11696) | 2026-11-10 | batch共享更低理论FLOP不等实际省电→GPU实测MoE与recurrent不同共享能耗→不能用OEA或token数代能源；2+1+2=5 | 标准完成 | 仅报告：局部板能耗pilot与新增未测persistence规则分开，不改变全成本设计判断 |
| [Language model capabilities fail in a shared, predictable order under compression and perturbation](https://arxiv.org/abs/2611.11695) | 2026-11-10 | 跨扰动capabilityfragility排序可迁移但GPTQ跨model/longform不成立，限定compressionproxy；2+1+2=5 | 标准完成 | 仅报告：任务失效次序只是有限的压缩诊断，不代目标模型/精度的独立回归。 |
| [Self-Indexing Latent Memories for Access-Aware Continual Instruction Tuning of LLMs](https://arxiv.org/abs/2611.11684) | 2026-11-10 | 旧taskcomputation保住不等prompt能路由到→persistentlatent同时causalgather与routingprototype→task模块能力和访问能力分开；2+1+2=5 | 标准完成 | 仅报告：冻结旧分支不冻结选择器，本任务的“能做/被选”差异不构成终身路由保证。 |
| [Weight-Space Programming of Policies and Their Verification via Model Checking](https://arxiv.org/abs/2611.11604) | 2026-11-10 | 从可运行策略到核验指定形式属性仍有建模资格，不可把有限模型内通过当开放系统安全；2+2+2=6 | 标准完成 | 仅报告：只保已形式化属性的防御复核，有限模型链不认证真实规格或开放安全。 |
| [Perturbing Inputs Improves Pretraining Distillation](https://arxiv.org/abs/2611.11598) | 2026-11-10 | 等tokenbudget早期teacherinput扰动加普通distillation，控制studentnoise解释并测低bit后的保留；2+2+2=6 | 标准完成 | 仅报告：等步蒸馏仍可多消耗 token，局部低位结果不设通用扰动训练或量化规则。 |
| [LAION-Audio-XL: A Web-Scale Corpus and Scaling Studies for Contrastive Language-Audio Pretraining](https://arxiv.org/abs/2611.11592) | 2026-11-10 | 大规模audio-languagecuration配compute-optimalmodel/data实验，新增音频训练资源取舍而不只dataset计数；2+2+2=6 | 标准完成 | 仅报告：音频训练/MAEB 的局部小架构前沿不让 seen-sample 或参数量决定通用选型。 |
| [FinCutBench: A Continually Updated Benchmark for Measuring the Temporal Boundaries of LLM Financial Knowledge](https://arxiv.org/abs/2611.11588) | 2026-11-10 | 公开信息的外部日期过滤不能移去权重记忆；固定 checkpoint 的闭卷探测只证有限可见性；2+1+2=5 | 标准完成 | 仅报告：checkpoint 探针只界已证实的可见性，不将点估变训练 cutoff 或金融方案。 |
| [Same Error, Different Recovery: How Delivery Changes LLM Agent Behavior](https://arxiv.org/abs/2611.11581) | 2026-11-10 | 同errortext不等同recovery→placement/history/turnstructure受控干预，删failedexchange可令停止错误→transport语义要保可见失败上下文；2+2+2=6 | 标准完成 | 仅报告：历史切分与消息边界只支撑所测恢复接口，不一律改变反馈投递手段。 |
| [Beyond the Transcript: Measuring and Improving the Use of Acoustic Information in Audio Language Models](https://arxiv.org/abs/2611.11573) | 2026-11-10 | recordinggain与synthetictranscriptreading对照，表示已可读却未用于回答，定位audioLoRA干预层；2+1+2=5 | 标准完成 | 仅报告：含 transcript 的必要对照不支持全类声学支持性或内部机制。 |
| [Actions Should EARN Their Credit: Test-Time Adaptation and Route Consolidation for Frozen LLM Agents](https://arxiv.org/abs/2611.11565) | 2026-11-10 | 冻结agent route动作可能领走已有答案credit→新score增量与最终replay context匹配→exploration和可复用route必须分责；2+2+2=6 | 标准完成 | 仅报告：按进展减少重复记分只在封闭环境检验，未证任意外部收益评估。 |
| [When Should Diffusion Language Models Reconsider Their Commitments?](https://arxiv.org/abs/2611.11551) | 2026-11-10 | 联合edit/unmask/token归一transition并用policy生成训练state，单forward选择revision而非无限重采；2+1+2=5 | 标准完成 | 仅报告：联合 rewrite 与揭示只测暂态更新费用，不变更对外可见 token 的提交权。 |
| [PRISM: Causal Counterfactual Minimization of Agent Tool Privileges via Information Bottleneck Role Induction](https://arxiv.org/abs/2611.11539) | 2026-11-10 | 权限必要性与使用频率不同，防御设计须分别测过授权与合法工作误拒；2+2+2=6 | 标准完成 | 仅报告：权限必要性取决当前任务与组合；受限测量不推全工具的最小授权。 |
| [Ostinato: Fast CPU-GPU MoE Inference for Local Agents via Resident Experts in Every Forward Pass](https://arxiv.org/abs/2611.11533) | 2026-11-10 | MoE全CPU或全resident都代价高→shortprefill hotroute专家常驻+冷CPU/固定graphdecode→本地agent内存预算与动态miss交付分开；2+2+2=6 | 标准完成 | 已有覆盖：INFER-GPU-MEMORY，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)；对已选 expert 按 CPU 算、GPU 搬运及同步相互制约分工的判断已在 HBM miss 正文；单工作站的冷专家争用配置留报告。 |
| [Probing Transformer Representations Layer by Layer, Module by Module](https://arxiv.org/abs/2611.11531) | 2026-11-10 | 只探residual/层深可能误判表征位置→跨depth×module144k probes→能力readout需按module而非深度单轴；2+1+2=5 | 标准完成 | 仅报告：固定探针的可读分布不授跨模型部件因果或定位真实推理。 |
| [A Stability Analysis of AdamW: Unstable Equilibria and Non-Convergence](https://arxiv.org/abs/2611.11526) | 2026-11-10 | AdamW收敛点好不等动态收敛→unstable equilibria/oscillation与保fixedpoints修改→优化目标与稳定性须分开；2+1+3=6 | 标准完成 | 仅报告：静态驻点与离散动力学的受限定理不供随机大模型收敛或普遍调参。 |
| [K-PWM: Control-Oriented Structured Bilinear World Models under Partial Observation](https://arxiv.org/abs/2611.11521) | 2026-11-10 | 部分可观测worldmodel分离推断器易不一致→bilinearKoopman Gaussianbelief/EKF闭式更新→planning可复用结构化uncertaintytransition；2+2+2=6 | 标准完成 | 仅报告：滤波信念与闭环跟踪的特定结构不替实机验证或长期回报。 |
| [JoMoHa: Joint Model--Harness Optimization with Reinforcement Learning](https://arxiv.org/abs/2611.11499) | 2026-11-10 | §4.1固定同h2的四格区分executioninterference与solverdegradation，nestedfield错lookup致实际loop；见ONE_CORE_GATE.md，不凭joint模块数量准入；2+2+2=6 | 标准完成 | 仅报告：训练反馈与脚手架共同变化需分开验收，有限三环境不立共同演化通用方案。 |
| [THEATRON: A Benchmark for Evaluating Persona Persistence in Long-Horizon LLM Decision-Making](https://arxiv.org/abs/2611.11487) | 2026-11-10 | longhorizonpersonapseparation可能只是actioncollapse，终点风格不等连续条件policy；2+1+2=5 | 标准完成 | 仅报告：多步一致性只限所测人物和状态，不为 persona 权限或真实效用签字。 |
| [Identifiable alignment of unpaired representations](https://arxiv.org/abs/2611.11460) | 2026-11-10 | 无配对表示对齐可能不可识别→pullbackmetric/symmetry/GW给identifiability条件→alignment不能只优化相似度；2+1+3=6 | 标准完成 | 仅报告：分布对称性限制未配对识别；不能推任意 encoder 自动对齐。 |
| [Semantically Aligned KV Cache Compression for Efficient Agentic Autoregressive Video Generation](https://arxiv.org/abs/2611.11452) | 2026-11-10 | 逐token KVdrop丢semantic constraints→planner分group并用queryattn maxgroup/minupperbound约束discardmass→预算不能只按独立token分；2+2+2=6 | 标准完成 | 仅报告：对象关系指导保留仅在有限视频及骨干有应用，不保证任意长度质量或时延。 |
| [How Much Training-Inference Mismatch Can On-Policy Distillation Tolerate?](https://arxiv.org/abs/2611.11450) | 2026-11-10 | OPD token校正不必吸收所有系统偏差→budget/staleness/prefix相互作用对照→训推mismatch需按来源和累积域验收；2+2+2=6 | 标准完成 | 仅报告：visited-prefix 的 KL 是特定 mismatch 比较量，不给不同 student 通用阈值。 |
| [Search-by-Answer Bias in Retrieval Models](https://arxiv.org/abs/2611.11396) | 2026-11-10 | relation错误但answerobject高prior仍被dense选中，分离retrievalsemanticrelevance与answerprior；2+1+2=5 | 标准完成 | 仅报告：受控事实对定位排序偏向，不导出普遍先验归因或重排规则。 |
| [What Travels Across Languages? Reading, Transfer and Erasure of Cross-Lingual Concept Subspaces in Bangla Idioms](https://arxiv.org/abs/2611.11386) | 2026-11-10 | 跨语言conceptreadability/classifiertransfer/erasure有受控不对称，不能把可读subspace当可编辑；2+1+2=5 | 标准完成 | 仅报告：可读、几何变换和去除界于选定语料，不供语义不变量。 |
| [Self-Supervised Collapse Prevention with Score-Based Entropy Maximization](https://arxiv.org/abs/2611.11379) | 2026-11-10 | SSL防collapse目标可引score-based entropy+latent denoise→表达熵与下游可用性新替代机制，核成本与分布条件；2+1+2=5 | 标准完成 | 仅报告：非塌缩边界含起点和模型条件，有限视觉结果不证明全部 SSL 都会恢复。 |
| [D3Tree: Learning to Prune Block-Diffusion Draft Trees for Efficient Verification](https://arxiv.org/abs/2611.11371) | 2026-11-10 | 固定draft tree浪费verifier批预算→conditional survival head与ancestorclosed/globalnode allocation→branch选择须服从共享验证预算；2+2+2=6 | 标准完成 | 仅报告：祖先存活与 tile 裁剪的局部成本不能定所有流量的树深或 SLO。 |
| [OOM: Offload-Optimized Full-Parameter MoE Training via Memory-Execution Co-Design](https://arxiv.org/abs/2611.11364) | 2026-11-10 | MoEoffload只省weight不保峰值/通信→GPUexpertresidency、activationretain和workset共同plan→fullFT offload须连memoryexecutiondependency；2+2+2=6 | 标准完成 | 仅报告：显存 offload 后要再分专家工作集与激活，四卡有限结果不决定任意拓扑。 |
| [Separation of Skilling Context for Standard Operating Procedure-based Agents](https://arxiv.org/abs/2611.11348) | 2026-11-10 | SOP简写与automationtacitcontext不应共覆写→独存CK且contract-aware判别CKresolved差异/真实违例→SOP改版不能把所有输出差异当skilldrift；2+2+2=6 | 标准完成 | 仅报告：当前语境给流程解消差额的评测价值有界，不将八流程合规评分写成通用修复或可转授权。 |
| [Spatial Harness: Grounding Spatial Reasoning in Executable World States with Physics Engines](https://arxiv.org/abs/2611.11344) | 2026-11-10 | spatial任务错误不必因缺感知→保持输入而外置physics/executable state对照→内部推理与感知须分别定位；2+2+2=6 | 标准完成 | 仅报告：真图和估计图的对照定位不同错误，当前空间题不能盖动态状态真值或通用工具规则。 |
| [Agent Self-Improvement with Frozen Weights: The Added Value and Limits of Failure Traces](https://arxiv.org/abs/2611.11342) | 2026-11-10 | 匹配搜索中，未给失败轨迹的控制也能解释部分改进，所测 dialogue 未建立增益；训练或评价共用的部分不能归给失败经验；2+2+2=6 | 标准完成 | 仅报告：固定搜索前提可隔离失败轨迹，局部合成效应不足迁开放工具学习。 |
| [Where Should a Gate Look? Input vs. State Gating in Diagonal State Space Models](https://arxiv.org/abs/2611.11336) | 2026-11-10 | SSM输入gate与state gate常被混作selectivity→diagonal scalar严格expressivity/复制反转分离→模型gate放置并非等价；2+1+3=6 | 标准完成 | 已有覆盖：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md)；已明确旧 state 依赖破坏已知仿射项的直接 scan，并将结构化 Jacobian 的迭代并行与线性 scan 分开；具体 gate 实现留报告。 |
| [When Credit Turns Against Tools: Transition-Aware Credit Assignment in Agentic Reinforcement Learning](https://arxiv.org/abs/2611.11330) | 2026-11-10 | tool credit会被tokenimbalance/aggregation/retry扭为负→transition-aware advantage投影与decisioncontrast/replay→不能把整轨迹gain当工具选择信号；2+2+2=6 | 标准完成 | 仅报告：token、转移与命令 credit 分母分立，当前采样没有任意新策略的更新保证。 |
| [Verify Before You Fetch: Reliable KV Cache Compression for LLM Inference](https://arxiv.org/abs/2611.11319) | 2026-11-10 | 随机留样与当前 query sketch 分界估注意误差，证书不足再从完整 host KV 补，不能签整段生成；2+2+3=7，仅必要采用域深入 | 深入完成 | 已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)；现有扰动采样分别界分母与加权分子；GPU 近似证书不达转完整 host KV 路径，call 不等全序列。query sketch 与部分回填保作局部实现。 |
| [ScrapeBench: Evaluating Legal Compliance of AI Agents in Website Scraping](https://arxiv.org/abs/2611.11306) | 2026-11-10 | 抓取结果与是否获站点许可是不同评价标签，不以任务成功替合法准入；2+2+2=6 | 标准完成 | 仅报告：只采用任务成绩和为该站许可的两条标签，不把代理操作或站点规则统计作为通用独立授权。 |
| [NCCL-BOT: Closing the Loop on NCCL's Cost Model with Online Bandits](https://arxiv.org/abs/2611.11303) | 2026-11-10 | NCCL本地costmodel挑配置不等E2E收益→priorwarmbandit forcedarm与stocklive对照，无endtoendwin→自动tuner应核决策粒度和总关键路径；2+2+2=6 | 标准完成 | 已有覆盖：TRAIN-DISTRIBUTED-TRAINING，[Ch36 callback/collective与全step费用](../../../../books/part-04-training-system/36-distributed-training.md) |
| [EASE-KV: Diagnosing the Gap Between Memory Availability and Effective Use](https://arxiv.org/abs/2611.11299) | 2026-11-10 | KVencodingrelationpreservation/allocation/supervision可学习性三个接口分离，bridging不能补回未编码关系；2+2+2=6 | 标准完成 | 仅报告：本受控memory协议的三接口诊断未形成可迁移allocator训练/通用机制结论 |
| [How Efficient Is Your Agent? Online Predictive Bounds under Budget Constraints](https://arxiv.org/abs/2611.11279) | 2026-11-10 | 预算内失败的tasktime被右删失→IPW/finitehorizon预测bound→agent效率不能只平均成功样本；2+1+2=5 | 标准完成 | 仅报告：右删失的总体覆盖不等逐请求完成时限，当前证书不替生产预算。 |
| [Primitives and Paths: Predicting What Post-Training Can Do from What the Base Model Already Has](https://arxiv.org/abs/2611.11260) | 2026-11-10 | 原子技能会不等支持完整解路径→受控任务仅有primitives而无完整solutionsupport时RL失败→base能力上界须看轨迹support；2+1+2=5 | 标准完成 | 仅报告：给中间状态可区分操作支持，未证模型学到新 primitive 或所有路径可解。 |
| [Understanding When and Where Self-Supervised Speech Models Learn Phonemes and Prosodic Cues through Layer-Wise and Time-Resolved Probing](https://arxiv.org/abs/2611.11249) | 2026-11-10 | matchedpretrainingcheckpoint显示prosodic早学而phonemeidentity随HuBERTtarget重定位，限定abstraction层序；2+1+2=5 | 标准完成 | 仅报告：时间/层的可读语音特征是窄探针，不可改写一般语音训练因果。 |
| [A Layer-wise Study of How Style Rewriting Breaks the Calibration of Zero-Shot LLM Fake-News Detectors](https://arxiv.org/abs/2611.11239) | 2026-11-10 | 常规文本的逐层校准与分布变动后的防御回归分开验；2+1+2=5 | 标准完成 | 仅报告：仅保校准漂移与防御回归；常规文本逐层修正不能成为分布变化后的默认阈值。 |
| [FRESCO: A Novel Consistency Control for Asynchronous Pipeline Parallel Training](https://arxiv.org/abs/2611.11238) | 2026-11-10 | asyncPP activation新鲜不等参数一致→在activationnullspace最小更新保证forwardequivalence→一致性单位可按实际activation而非只stepstaleness；2+2+2=6 | 标准完成 | 仅报告：保护在途低秩状态是局部异步更新替代，未证大模型收敛/生产吞吐。 |
| [TLRS-DPO: Token-Level Risk Scoring for Better Direct Preference Optimization](https://arxiv.org/abs/2611.11232) | 2026-11-10 | policyrefrejectedtokenratio风险补偿+curriculum+selectivegate，保offlineDPO改变局部约束；2+1+2=5 | 标准完成 | 仅报告：token 加权对随机错标的抵抗限当前标签和 reference，不写通用偏好/安全配方。 |
| [SGA-Sparse: Training Native SwiGLU Gates for Activation-Sparse and Low-Bit LLMs](https://arxiv.org/abs/2611.11223) | 2026-11-10 | nativeSwiGLUgate训练反转trainingfreegate/up排序，早路由避fetch与QAT共同accuracytraffic取舍；2+2+2=6 | 标准完成 | 仅报告：早稀疏选择仍有重训、读取和算法开销，不给通用结构建议。 |
| [EbbFlow: PINN-Inspired Progressive Curriculum for MeanFlow Training](https://arxiv.org/abs/2611.11220) | 2026-11-10 | MeanFlow大区间过早训练难→先diagonal boundary再interval curriculum和fixedhorizon1NFE→稳定训练与少步生成有新目标时序；2+1+2=5 | 标准完成 | 仅报告：间隔梯度与对角监督是所测 MeanFlow 取舍，不立任意步数或课程规则。 |
| [When Self-Consistency Hurts: The Hidden Cost of Majority Voting in Small Language Models](https://arxiv.org/abs/2611.11201) | 2026-11-10 | 小模型多数票不必改善greedy→correct→wrong flips可超修复，oraclevsdeploygate分开→SCbudget需按实例和不确定性验收；2+1+2=5 | 标准完成 | 已有覆盖：MODEL-SAMPLING/AGENT-MULTI-AGENT，[Ch20先导gate成本](../../../../books/part-02-model/20-sampling.md)与[Ch82相关错误与selector](../../../../books/part-07-agent/82-multi-agent.md) |
| [When Are Nearby Experts Composable? Cross-Task Model Merging in Neural Thickets](https://arxiv.org/abs/2611.11177) | 2026-11-10 | 近邻/正交不保cross-taskmerge，用worsttask/abstention与matchedselector隔离geometry增量；2+1+2=5 | 标准完成 | 仅报告：小 delta 反例不否认所有几何先验；没建立可迁移合并量尺。 |
| [Do Benign-Trained Hidden-State Probes Detect Tool Errors Under Adversarial Conditions?](https://arxiv.org/abs/2611.11172) | 2026-11-10 | 防御探针需按场景和错误状态计覆盖、误报及回退，不能将观测缺失当无错；2+2+2=6 | 标准完成 | 仅报告：仅保按任务分组的防御探针验收；固定 probe 无开放工具保障，失败不能省略。 |
| [The Race Is Decided Early! A Kernel Law Predicts Lock-In in Majority-Vote Test-Time RL](https://arxiv.org/abs/2611.11165) | 2026-11-10 | majorityvote testtimeRL可能早锁错→kernelspillover与noise锁定law→更多在线更新不必纠错；2+1+2=5 | 标准完成 | 仅报告：固定单 token 选项的近线性假设不推广任意长生成 RL。 |
| [Full Fine-Tuning is not the Problem: Why Adam Fails and SGD Succeeds in Few-Shot CLIP Adaptation](https://arxiv.org/abs/2611.11152) | 2026-11-10 | fewshotCLIP fullFT不必是过参数化主因→Adam secondmoment估计与SGD/stepmatch对照→须定位optimizer而非一概冻层；2+1+2=5 | 标准完成 | 仅报告：等步长方向比较依赖 CLIP 少样本与独立全量参照，不能给全参优于 LoRA 的可迁移选择规则。 |
| [DISCOVER: Online Variance-Guided Data Discovery for Budgeted Multimodal GRPO](https://arxiv.org/abs/2611.11145) | 2026-11-10 | 预算化multimodalGRPO随机取数据低效→clusterreward variance/difficulty迁移加replay→探索数据价值和最终样本训练分开；2+1+2=5 | 标准完成 | 仅报告：固定 prompt 数不匹配 rollout/标签费，不据此立通用难样本准则。 |
| [LongCap: Hour-Scale Timestamped Audio Captioning via Chunk-wise Processing](https://arxiv.org/abs/2611.11125) | 2026-11-10 | 相对timestamp+retainedcontextchunk序列使训练40min推16h，timeline/granularity与captionquality分轴；2+2+2=6 | 标准完成 | 仅报告：分块时间对齐可减少错重叠，当前外推不支持逐事件或时钟漂移资格，不改通用实时媒体合同。 |
| [Compositional Conformal Risk Control for Multi-Stage LLM Cascades](https://arxiv.org/abs/2611.11114) | 2026-11-10 | 多stage拒答/选择使条件error非简单相加→独立选择/认证的unconditional贡献式CRC→pipeline风险需核人口与校准独立性；2+2+2=6 | 标准完成 | 仅报告：分段分母和总体风险分账成立于预冻候选及相应校准，局部期望不构成每级放行或时点保证。 |
| [Beyond Hard Labels: LLM Probabilities Improve Human-Assisted Regression](https://arxiv.org/abs/2611.11111) | 2026-11-10 | 同模型soft/hard概率表示配对、人类校正及模拟发现“只在hardcategory外概率仍带humanoutcome信息时获益”→概率不该先硬化→LLM-assistedmeasurement的输出handoff有具体成立条件，非只社会数据应用；1+1+2=4 | 已关闭 | 仅报告：局部4分增量不进一步采用，具体理由见§4 |
| [Task presentation and execution paths shape LLM mathematical performance](https://arxiv.org/abs/2611.11102) | 2026-11-10 | pairedsubmission/draft/candidatefactorial与prefixexcerpt保留，failedsubmission仍有conditionalreuse价值；2+2+2=6 | 标准完成 | 仅报告：固定失败样本与带答案选项的恢复支持有条件抢救，不建立正常回复或无参考任务的通用重试策略。 |
| [When Calibration Data Matter in Sub-4-Bit Language Model Quantization](https://arxiv.org/abs/2611.11079) | 2026-11-10 | 同taskdata对迭代/onepassquantizer与bitwidth收益不一，wronganswercontrol分离重建误差与taskscore；2+2+2=6 | 标准完成 | 仅报告：脆弱任务切片的补样仅支持低位特定标定选择，不改成必须带正确标签或某类语料优先。 |
| [System Prompts Affect Response Bias More Than Discriminability in LLM Safety](https://arxiv.org/abs/2611.11074) | 2026-11-10 | 总体拒答率与对允许和不允许请求的区分能力须分别评价；2+1+2=5 | 标准完成 | 仅报告：只保拒答偏向与合规辨识率的独立测量，有限提示不改平台放行规则。 |
| [Discrete Diffusion Playground: A 2D Benchmark for Discrete Generative Models](https://arxiv.org/abs/2611.11068) | 2026-11-10 | 离散diffusion真分布难识别→exact2Dbijection生成/knowntrue、tiltedcheckerboard和tokenorder控制→采样路径错误可与表征失真分离；2+1+2=5 | 标准完成 | 仅报告：真密度可解释的有限分辨诊断不能代表真实图像或语言人口。 |
| [Beyond AUROC: Deployment-Aware Evaluation of Model-Internal Jailbreak Detectors](https://arxiv.org/abs/2611.11067) | 2026-11-10 | 防御阈值随校准人口和基准变，更高 AUC 不自动批准拦截；2+2+2=6 | 标准完成 | 仅报告：阈值依防御校准流量重新分层，不把单对照的 AUC 转拦截权限。 |
| [Room to Reconsider: Reply Length Decides Whether Pushback Makes Language Models Sycophantic or Self-Correcting](https://arxiv.org/abs/2611.11035) | 2026-11-10 | pairedpushback比较caving/selfcorrection随replybudget反转，steering同时压两者反证单向sycophancy优化；2+1+2=5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；已分报原正确被错误改变与原错误获纠正两个 eligible 人口；回复预算为该对照内调节条件，不从此改通用纠错策略。 |
| [Prune to Probe: Causal Decision-Stability Probes for Efficient Reasoning](https://arxiv.org/abs/2611.11034) | 2026-11-10 | 长推理早停不知是否可改答案→临时lateMLP抑制检测decisionstability并保KV续跑→stability不是correctness，需独立验；2+1+2=5 | 标准完成 | 仅报告：暂态稳定和少生成不等真实正确率或全费收益，当前读数不成立早停许可。 |
| [MoTo: Mixture of Tokenizers Towards Fair Multilingual Language Modeling](https://arxiv.org/abs/2611.11027) | 2026-11-10 | 多语言独立normalization/pretokenizer后统一dedupIDspace，改变singlemonolithtokenizer约束；2+1+2=5 | 标准完成 | 仅报告：按语言路由的独立合并仅支持所测脚本和共享身份，未闭合跨混码输入或旧模型接入。 |
| [Phase-Conditioned Reward Shaping for Token-Efficient LLM Reasoning](https://arxiv.org/abs/2611.11024) | 2026-11-10 | 统一token罚混有用计算与复查→nativechunk多重phase标签改训练期penalty分配→同Pass1可改长度/多样覆盖，非新增推理时classifier；1+1+2=4 | 已关闭 | 仅报告：局部4分增量不进一步采用，具体理由见§4 |
| [Unified Factored Representations Resist Catastrophic Forgetting](https://arxiv.org/abs/2611.11020) | 2026-11-10 | 兼容任务也会遗忘→构造与蒸馏对照显示representationfactorization影响保留→不是任务冲突才能遗忘；2+1+2=5 | 标准完成 | 仅报告：控制任务与表示的局部反例不建立一般遗忘条件或表示因果诊断。 |
| [Lightfoot: Graph Retrieval-Augmented Generation with Exact, Model-Free Document Deletion](https://arxiv.org/abs/2611.11010) | 2026-11-10 | chunkprovenance下deterministicgraph可零modelcall精确删除且freshindex等价，生命周期成本与QAgain分开；2+2+2=6 | 标准完成 | 仅报告：确定重算只覆盖所定义的派生图，不证明其他消费者同步删除或归并语义保真。 |
| [GradReason: LLMs as Meta-Learners that Replace Training Epochs with Training-Data-Free Weight Updates](https://arxiv.org/abs/2611.11005) | 2026-11-10 | LLM虚拟epoch可能只是启发式weightsaverage→fixedrule解释大部savings且agent耗时高→替代训练成本应含meta推理费；2+2+2=6 | 标准完成 | 仅报告：依赖真实重训历史且未超均值基线，不作为大模型少数据路线。 |
| [Elastic Representations via Hyperbolic Geometry](https://arxiv.org/abs/2611.11001) | 2026-11-10 | 固定embedding维度不便按预算缩放→hyperbolic adapter作elastic压缩展开无需重训base→表示容量可作为独立交付参数；2+1+2=5 | 标准完成 | 仅报告：少维度与额外坐标属于冻结 encoder 的适配域，不替通用语义和费用规则。 |
| [Toward a theory of Evaluability](https://arxiv.org/abs/2611.10996) | 2026-11-10 | 污染测试集黑盒评价可能不可识别→evaluable iff近small-support及queryselfcorrector条件→模型能力/测试可评估性需分开；2+1+3=6 | 标准完成 | 仅报告：黑盒有效支持界与额外自纠询问权限仍属限定模型；不推广为受污染评价可普遍修复。 |
| [Network Contention State Aware Dynamic Optimizer for Accelerator Collective Communication Libraries](https://arxiv.org/abs/2611.10984) | 2026-11-10 | staticcollectiveheuristics无竞争近优但背景流量失效→LSTM+SPRT先分持续/瞬态再D3QN选择→实时tuning触发需受状态证据限定；2+2+2=6 | 标准完成 | 仅报告：持久竞争检测与参数切换的微基准不定义训练通信默认调优和稳定性。 |
| [Think or Remember: The Exchange Rate of Agentic Inference](https://arxiv.org/abs/2611.10982) | 2026-11-10 | 机械/行为成本拆分且prefixreuse翻转keep/dropthinking成本，contextpolicy必须连serving条件比较；2+2+2=6 | 标准完成 | 仅报告：复用条件下的思考重放计数能分辨费项，缺真实跨硬件相同任务与排队条件，不定通用恢复点。 |
| [SWEET: Mitigating Spurious Feature Reliance in LLM Reasoning via Weight Editing](https://arxiv.org/abs/2611.10974) | 2026-11-10 | counterfactualcontrast找spuriousdirection并编辑MLP/head，限定20pair下训练free鲁棒性收益；2+1+2=5 | 标准完成 | 仅报告：配对能压选择偏置，但任务/模型受限，不给通用知识编辑配方。 |
| [When Safety Becomes An Outlier: Understanding the Retention of LLM Safety Behaviors](https://arxiv.org/abs/2611.10971) | 2026-11-10 | 记住拒答形式不等保住政策行为；正常适配效果与安全保持须分开验证；2+1+2=5 | 标准完成 | 仅报告：只保正常适配后实测政策行为，形式拒答与语义政策的局部解耦不作通用风险或减弱方法。 |
| [Robust Satisficing Ensemble: Scalable Model Aggregation Under Distribution Shifts](https://arxiv.org/abs/2611.10895) | 2026-11-10 | ensemble一般risk优化对shift脆弱且minimax昂贵→robustsatisficing+quadraticsurrogate解析adversary和truncation界→聚合学习可选新的风险/计算权衡；待理论适用范围必要核；2+1+2=5 | 标准完成 | 仅报告：声明标签偏移的风险解不约束任意协变量漂移或生成式路由。 |
| [Zero-Shot VLA Adaptation with Retrieved Guidance](https://arxiv.org/abs/2611.10894) | 2026-11-10 | retrieved动作跨embodiment几何不一致→sourceaction prewarp/coarsefine检索与flowguidance→无需重训VLA的动作消费依赖坐标对齐；2+2+2=6 | 标准完成 | 仅报告：轨迹检索兼容需动作 prior 和可见对应，有限实物/仿真不足定义跨形态指导策略。 |
| [Keeping LLM Agents on Procedure: Executable Finite-State Control for Long-Horizon Instruction Fidelity](https://arxiv.org/abs/2611.10884) | 2026-11-10 | 重复指令/恢复只改变长程shortcut→外置FSM在tool/transition/endturn三点强制state→runtime执行控制而非模型context可持续SOP约束；2+2+2=6 | 标准完成 | 已有覆盖：AGENT-WORKFLOW，[Ch81](../../../../books/part-07-agent/81-workflow.md)；Deterministic Spine 段已把版本化转移、权限、失败出口与终态判据给外置 runtime；特定 guard/账务试验留报告。 |
| [Robust and Efficient Continual Model Merging via Global Singular Subspace Separation and Restoration](https://arxiv.org/abs/2611.10881) | 2026-11-10 | continualmodelmerge修剪会侵蚀旧子空间→global singular subspace分离并存restorationstate→merge容量与恢复路径需联验；2+1+2=5 | 标准完成 | 仅报告：逐期保奇异方向的秩预算改变特定合并代价，未证明跨基座或长期统一选择。 |
| [BRAT: Bounded Residual-Aligned Training for Stable Multi-Pass LLM Post-Training](https://arxiv.org/abs/2611.10873) | 2026-11-10 | 重复使用rollout优化会放大offpolicy更新→bounded residualaligned ratio/lineargradient区域→multipass成本不能脱离有效更新区间；2+1+2=5 | 标准完成 | 仅报告：方向饱和与缩放的受测反例不把 sequence 保证移到 token loss 或任意在线 RL。 |
| [The Surprising Effectiveness of Deleting Weights in LLM Post-Training](https://arxiv.org/abs/2611.10866) | 2026-11-10 | 仅maskgateprojection删除极少weights可匹配FFT并少forgetting，改变可更新子空间选择；2+1+2=5 | 标准完成 | 仅报告：置零是特定可更新子空间的选择，不把模型结果迁为通用稀疏适配或训练加速。 |
| [Polynomial Denoisers on the Image Manifold: Volterra Networks for Self-Contained Pixel Diffusion](https://arxiv.org/abs/2611.10857) | 2026-11-10 | normalizedmixing不等合适pixeldenoiser→不能实现非affinepolynomial的条件反例与Volterralayer替代→需核attention完整架构假设/manifolddim界；2+1+3=6 | 标准完成 | 仅报告：只保带归一单层的有条件限制与替代构造，不从光滑流形界改写多层注意通用能力判断。 |
| [Representing Tensors as Compositions for Efficient Computation on Sparse and Structured Data](https://arxiv.org/abs/2611.10855) | 2026-11-10 | 将 Value、Index 与 reduction 分开的张量表示支持有限格式无关代数重写；无可用代码生成或性能测量；2+2+2=6 | 标准完成 | 仅报告：只采可表示与可重写的有限代数，当前没有 codegen、成本模型或可用内核分支供本书改写。 |
| [KeyASRBench: Measuring Whole-Phrase Keyword Preservation in Real-World ASR](https://arxiv.org/abs/2611.10852) | 2026-11-10 | 冻结wholephraseannotations显示WER低不保关键phrase，含modelblindcontrol排查challenge选择偏差；2+1+2=5 | 标准完成 | 仅报告：完整短语分母补充 WER 的局部盲点，当前标注/时点不支持通用转录质量优先级。 |
| [MultiTurnRoute: A Platform for Building and Evaluating Multi-Turn LLM Routers](https://arxiv.org/abs/2611.10848) | 2026-11-10 | 历史依赖routing同时估模型复用prefix成本，interactiveuser与静态recordedranking分开；2+2+2=6 | 标准完成 | 仅报告：静态回放与模拟用户改变后续状态的比较不足给现实流量 cache-aware routing 净收益。 |
| [Firepool: Brokering Warm GPU Capacity for Agentic and RL Workloads at LinkedIn](https://arxiv.org/abs/2611.10832) | 2026-11-10 | 冷GPU任务绑定资源与代码拖迟agent/RL→caller-isolatedwarmpods/zeroVRAM fractionalstandby/queuebudget+latebinding→容量broker与实际workload实例身份分开；2+2+2=6 | 标准完成 | 仅报告：预留容量与实例提交仅在独占专池原型对比，单节点/回放不设跨隔离默认。 |
| [Learning When to Think: Adaptive Internal Computation for Reinforcement Learning](https://arxiv.org/abs/2611.10822) | 2026-11-10 | RL policy每state同计算深度浪费→stateadaptiveiterative policy内部budget和比较界→能力/计算按状态分配条件；2+1+2=5 | 标准完成 | 仅报告：状态利益与停止估计有限，内部少算不等同墙钟且要付训练观测。 |
| [Zeroth-Order Riemannian Optimization on Fixed-Rank Manifolds for LLM Fine-Tuning](https://arxiv.org/abs/2611.10792) | 2026-11-10 | 黑盒LLM低秩适配随机方向不尊流形→fixedrank manifold normalizedtangentprojection→零阶估计需保持rank约束；2+1+2=5 | 标准完成 | 仅报告：固定秩切空间是有限替代，前向、方差与选秩不能签端到端更省。 |
| [Trustworthy Recursive Self-Improvement with Statistical Guarantees](https://arxiv.org/abs/2611.10787) | 2026-11-10 | 连续采纳的当轮比较须分开候选内的早停与跨轮 FER 分账，且历史/候选条件下证据仍有效；2+2+3=7，仅必要采用域深入 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#release-gate-不是一个万能阈值)；在“Release Gate 不是一个万能阈值”既有候选内序贯、跨候选预算段后，增加当轮 incumbent 与已接受历程的 FER 分账；仅采用条件有效性、容差分母与退路。R119 实际 POST 通过。 |
| [Proximal Preference Optimization: A Unified Framework for Stable and Reward-Free Alignment](https://arxiv.org/abs/2611.10785) | 2026-11-10 | 重复偏好样本可导致不稳定大margin→proximalclippedmargin统一DPO/KTO→离线偏好复用需核局部信赖域；2+1+2=5 | 标准完成 | 仅报告：局部 clip 和全局 KL 的实验差额依反馈分布与固定步数，未形成任意偏好数据的信赖域配方。 |
| [AERO: Adaptive Ensemble-Disagreement Routing for Oracle Feedback in Sample-Efficient Online RLHF](https://arxiv.org/abs/2611.10750) | 2026-11-10 | onlineRLHF oracle query昂贵→ensemble entropy自适应路由真实反馈/合成标签→querybudget与奖励模型误差共同计价；2+2+2=6 | 标准完成 | 仅报告：RM 代理 oracle 的分歧选样不能当真人交互代价或开放流量的反馈条件。 |
| [Matchability-Aware Conformal Prediction for Open-Ended Language Model Generation](https://arxiv.org/abs/2611.10738) | 2026-11-10 | conformalcoverage受sampleclusterreference可匹配率上限，条件stratum与clarify/abstain诊断需限定；2+1+2=5 | 标准完成 | 仅报告：只在 reference 可匹配人口的语义校准有效，未形成跨任务澄清门或认识状态解释。 |
| [Breaking Precision Walls in First-, Second-, and Zeroth-Order Optimizers: One Constant, Set in Advance](https://arxiv.org/abs/2611.10730) | 2026-11-10 | 停滞未必统计最优→epsilon precisionwalls弱方向与事前常数干预→需与retunedbudgetbaseline比较，不授alwayswins；2+1+2=5 | 标准完成 | 仅报告：有限迭代弱方向受局部谱和噪声约束，不能推广为全模型学习率或停机常数。 |
| [Perception, Not Reasoning, Limits Visual Theory of Mind](https://arxiv.org/abs/2611.10694) | 2026-11-10 | 固定ToMreasoning改perceptualfidelity，oracle有效自动parser失效定位sceneextractor而非beliefsolver；2+1+2=5 | 标准完成 | 仅报告：感知-only 与含中间信念的 oracle 间差异是局部诊断，不能替开放视觉推理架构的因果说明。 |
| [Machine Hearing: Can Audio LLMs Generalize Beyond Human Auditory Perception?](https://arxiv.org/abs/2611.10693) | 2026-11-10 | ALLMfront-end与非人类频谱/多channel采样不匹配，轻量encoderextension检验数据暴露外架构边界；2+1+2=5 | 标准完成 | 仅报告：非常规采样输入支路只在当前模型有条件扩大观测，不能成为所有音频系统的默认接口。 |
| [Audit Before You Merge: Provenance, Probing, and Continual LoRA Composition](https://arxiv.org/abs/2611.10684) | 2026-11-10 | LoRA merge遗忘读数可由provenance错误制造→nearzerodelta/错base控及独立Task0probes→模型差额先审来源不先归干扰；2+2+2=6 | 标准完成 | 仅报告：短 probe 的可辨性和错基座的误差量只限原合并人口，不从近零 delta 定量诊断所有遗忘。 |
| [TransMem: Transition-Aware Retrieval for Evolving Personal Memory](https://arxiv.org/abs/2611.10683) | 2026-11-10 | 显式transitionrecord保留refine/contradict/supersede关系，anchor后adaptiveexpand区别flat/chrono/fixedhop；2+2+2=6 | 标准完成 | 仅报告：时间转折图的锚定收益依已存在的端点和来源，本任务不迁成通用记忆检索深度策略。 |
| [Pandemonium: Longform Target-Speaker Speech Recognition with Cross-Speaker Interactions](https://arxiv.org/abs/2611.10659) | 2026-11-10 | longformTSASR加crossspeakerattention与maskrefiner，解独立speakerdecode及30s窗但未解决jointtraining；2+1+2=5 | 标准完成 | 仅报告：预测 diarization 和长时窗的代价属固定会议模型，不改变通用语音输入或端到端转录合同。 |
| [STABLE: A Continual Learning Optimizer with Adaptive Drift Control](https://arxiv.org/abs/2611.10655) | 2026-11-10 | 持续适配drift约束不能只事后测→primaldual预算与conditionalmargin/distance保证→更新控制需绑定可核假设；2+1+2=5 | 标准完成 | 仅报告：局部距离与 margin 预算只在限定旧任务的表示/更新成立，不给任意持续适配防遗忘规则。 |
| [MACaQ: Fast, Model Agnostic Calibrated Quantization for Low-Precision Weights and Activations](https://arxiv.org/abs/2611.10649) | 2026-11-10 | 离线Hadamard跨层依赖阻碍streamcalibration→per-layeronline旋转与FP4 code coordinateflip→量化校准图可局部化；2+1+2=5 | 标准完成 | 仅报告：层内校准免跨层同步但不吸收误差传播，有限数值/生成数据不足给生产品质和选择。 |
| [PENSA: A Spatial Accelerator for BitNet b1.58 Inference on an HBM-equipped AMD Alveo FPGA](https://arxiv.org/abs/2611.10648) | 2026-11-10 | packedternary交付/归约与persistentpipeline交错；2+1+2=5 | 标准完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49固定/可编程ternary路径](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [On the Geometric Bottlenecks of Cross-Lingual Knowledge Editing](https://arxiv.org/abs/2611.10646) | 2026-11-10 | 跨语言editgap拆keypropagation与orthogonal/parallelresidual，sourceonlyupdate不能覆盖targetdirection；2+2+2=6 | 标准完成 | 仅报告：跨语言 key/rank 残差机制是有限模型编辑读出，不改一般知识共享或多语言更新结论。 |
| [Coverage-Verified Sparse Attention: Closed-Loop Quality Control for Long-Context LLM Decoding](https://arxiv.org/abs/2611.10634) | 2026-11-10 | sparsecoverage作为verifycriterion与recoveryweight只补低coverageheads，closedloop质量/预算控制；2+2+2=6 | 标准完成 | 仅报告：稀疏注意可估漏项但部署用 proxy，没得到可迁移的等精度纠错门或端到端节约。 |
| [Towards Identity-Preserving LLM Agents under Model Transition](https://arxiv.org/abs/2611.10628) | 2026-11-10 | 相同persona/memory/rules换底座不能签行为不变→pairing下actiondrift而所有verbalcheck自称合规→模型transition要实际行为回归；2+2+2=6 | 标准完成 | 仅报告：同 persona 的行为复测结果留作迁移诊断；有限多选回归不成为真实工具身份一致性规则。 |
| [What Do Collusion Probes Read? Three Pitfalls in Evaluating Multi-Agent Collusion Monitors](https://arxiv.org/abs/2611.10620) | 2026-11-10 | 有无合意行为的注释须与场景/伙伴混杂和负例分母分开，只取防御可识别性；2+2+2=6 | 标准完成 | 仅报告：仅保监测标签与合法对照的可识别性，负例少不签低 FPR。 |
| [Detent: Batch-Invariant LLM Serving and RL Rollouts at Near-Stock Speed](https://arxiv.org/abs/2611.10611) | 2026-11-10 | 单kernel bitinvariant不足整server一致→fewbatchdependentkernel选择参数固定/调优→batch不变算术需覆盖实际executionprogram；2+2+2=6，仅selector cut已确认差额域深入 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49 selector依赖cut](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Efficient LLM Adaptation with Forward-Only Passes](https://arxiv.org/abs/2611.10610) | 2026-11-10 | inferenceforward统计能替代backpropadaptersearch→SVDcomponent对activationangleconcentration判rank移除→adaptation有不同memory/compute取舍；2+1+2=5 | 标准完成 | 仅报告：激活统计和降秩只在特定子集/模型给替代更新分支，无等梯度或生产上线资格。 |
| [AI in the Clinical Documentation Loop: Effects of LLM-Induced Note Bloat and Diagnostic Overcall on Downstream LLMs](https://arxiv.org/abs/2611.10601) | 2026-11-10 | 派生记录的复制与可核事实支持分责；整档分数可能看不到单条错误流转；2+2+2=6 | 标准完成 | 仅报告：只保派生记录传播须核来源，合成与小盲审不授真实发生率或临床效果。 |
| [InfoOrgBench: Can Agents Turn Scattered Information into Coherent Hierarchies?](https://arxiv.org/abs/2611.10600) | 2026-11-10 | 保全record/局部分组不等hierarchyowner正确→独立层级结构score与parent高错跨domains→informationorganization要单测上层关系；2+1+2=5 | 标准完成 | 仅报告：库存与上层结构分离的标注切片不把单一给定层级当通用知识组织目标。 |
| [OneReel: Efficient Multi-Scene Video Generation with Scene-Structured Attention](https://arxiv.org/abs/2611.10594) | 2026-11-10 | 多scene视频共同attention全局算存爆→scene-local完整+有界sharedframes/varlenpacking+commplan→语义可见范围与分布式执行联合设计；2+2+2=6 | 标准完成 | 仅报告：分景 query 和密集打包是当前视频拓扑的窄工作点，不以局部速度定义跨卡分配规则。 |
| [Global Context Guidance for Diffusion Large Language Models](https://arxiv.org/abs/2611.10577) | 2026-11-10 | featureguidance改善globalcontext使用而不额外weakmodelpass，区别model双forward引导成本；2+1+2=5 | 标准完成 | 仅报告：少全局分支的替代运行费只在当前头选择有效，不设通用引导默认。 |
| [Large Language Models without QK-Normalization](https://arxiv.org/abs/2611.10560) | 2026-11-10 | 固定范数多频phase编码仍保inputmagnitude，重新比较QKnorm抑制logit与丢信息取舍；2+1+2=5 | 标准完成 | 仅报告：规模配方与残差/FFN 有共同变化，局部相位编码不能替通用 QK-Norm 或获得单射保证。 |
| [onóna: Twin Embeddings with Tied Unembeddings](https://arxiv.org/abs/2611.10556) | 2026-11-10 | twoembeddingaverage输入+tokenconditionedmixture输出保持tying但加projection，限定额外参数/带宽代价；2+1+2=5 | 标准完成 | 仅报告：双表输出的额外头与单 seed 局部质量不构成长期默认 embedding 设计。 |
| [Meta-Reinforcement Learning with Zero-Shot Reinforcement Learning](https://arxiv.org/abs/2611.10553) | 2026-11-10 | BFM固定环境online rewardinference不等跨env适应→独立研究环境识别/探索/混合监督并以MetaBFM联合训练→rewardgeneralization与environmentidentification应分开验；2+1+2=5 | 标准完成 | 仅报告：固定实验不把探索、环境辨识和 reward 迁移合成一般零样本控制能力。 |
| [Seeing Isn't Enough: Unlocking Visual Reasoning by Bridging the Reasoning-Access Gap with TIGER](https://arxiv.org/abs/2611.10552) | 2026-11-10 | VLM能OCR不等能使用所见文本推理→samecontent rendered/plain、自转录与counterfactual训练→视觉reasoningaccess独立于识别；2+1+2=5 | 标准完成 | 仅报告：只在已选失败的渲染问题见识别—解题差异，不定义自然图视觉证据训练配方。 |
| [AFVE-Bench: Measuring Abandoned-Frame Verbalization Errors in Multi-Turn LLM Revision](https://arxiv.org/abs/2611.10541) | 2026-11-10 | targetadoption通过仍会暴露已废frame，matchedhistorycondition独立定义silentframereplacement指标；2+1+2=5 | 标准完成 | 仅报告：当前框架采用与旧框架泄露的文本判定是特定交互诊断，不改写外部状态提交。 |
| [In Search of Lost Time: Temporal Competence in Large Language Models](https://arxiv.org/abs/2611.10536) | 2026-11-10 | 模型时间知识与自身runtime预测/等待costdecisions分离，具体时间成本blindspot影响agentbudget；2+1+2=5 | 标准完成 | 仅报告：人口、模型代理与成功样本时长限制，不能让模型自估变成预算/排班合同。 |
| [Action Transfer Across Character Body Plans in Latent-Action World Models: An Empirical Study of Animated Characters](https://arxiv.org/abs/2611.10523) | 2026-11-10 | 跨body actionmetric可能奖错动作的screenmotion→fixed/followcamera与transfercontrollednegative→action表示应验真实运动而非画面一致；2+2+2=6 | 标准完成 | 仅报告：固定镜头虚高是所测动画读出反例，不提供跨本体的操作或系统机制。 |
| [FADE: Fractional Anomalous Dynamics Extrapolation for Training-Free Diffusion Transformers Acceleration](https://arxiv.org/abs/2611.10514) | 2026-11-10 | 整数差分外推可能错配DiT轨迹→fractional MittagLeffler dynamics+profileLUT→跳步cache需要新时间模型而非只少步数；2+1+2=5 | 标准完成 | 仅报告：stage 外推该模型的可选近似，不视其 latent 服从通用分数阶动力学或固定零成本。 |
| [CALFA-KV: Joint Calibration and Fisher-Guided Anchors for 1-Bit KV Cache Compression](https://arxiv.org/abs/2611.10511) | 2026-11-10 | KV中心/半径分别校准误差耦合→jointcodebooksoutputmatching+Fisheranchors预算→1bindex不等总cache存储bit；2+1+2=5 | 标准完成 | 仅报告：联合码本目标和索引位数只支持当前校准比较，不能替真实字节、带宽或模型保持验收。 |
| [Distinguishing Extraction Failures and Clinical Discordance with LLM Uncertainty on Radiology Reports](https://arxiv.org/abs/2611.10502) | 2026-11-10 | 同输入两种独立reference分extractionfailure/真实临床discordance，uncertainty只改前者识别且大部discordance提取正确→模型不确定性不能当源事实不一致检测器；明确测量target反侧，不用医学词排除；1+1+2=4 | 已关闭 | 仅报告：局部4分增量不进一步采用，具体理由见§4 |
| [Test-Time Scaling for Diffusion Language Models with Frequency-Aware Remasking](https://arxiv.org/abs/2611.10486) | 2026-11-10 | 跨stepchangefrequency而非instantconfidence决定remask，stagewisecompute分配改善base未解题覆盖；2+1+2=5 | 标准完成 | 仅报告：无正确性 oracle 的在线路由未获证，不能把离线困难题子集的增益变通用 remask 默认。 |
| [PatternBloom: Empowering Agentic RAG with Externalized RL-Distilled Graph Patterns](https://arxiv.org/abs/2611.10477) | 2026-11-10 | RAG只取content不存反复logic→RL evidencegraph信息密度reward蒸馏typeabstract skeleton并PAR联训→proceduralretrievalunit与declarativeknowledge分开；2+2+2=6 | 标准完成 | 仅报告：带类型过程骨架是特定领域的训练与检索支路，不证明 pattern 召回能保证依据忠实。 |
| [Hibana: Fast Agentic Inference on Unified-Memory Devices](https://arxiv.org/abs/2611.10469) | 2026-11-10 | 统一内存model surgery/retainedagentstate/speculation共同executionplan，需拆贡献与质量成本；2+2+2=6 | 标准完成 | 仅报告：统一内存 profile 同时改模型与验证尺度，须把局部联合取舍留端侧报告而非固定目标等价协议。 |
| [Represented but Not Used: Value-Policy Dissociation in LLM Agents](https://arxiv.org/abs/2611.10457) | 2026-11-10 | badpolicy不等缺prospectivevalue→readout方向干预vsNVT自然state变化对照→可解码value和真实可控policy分开；2+1+2=5 | 标准完成 | 仅报告：可读值与局部干预的有限分离不是通用控制、推理归因或授权机制。 |
| [BunshinRL: Splitting Live Agent Workspaces for Memory-Efficient Agentic RL](https://arxiv.org/abs/2611.10453) | 2026-11-10 | rolloutworkspace不能只fork进程→重建processtree/COW并保file/communication/GUI供rollback→cache/speculative tools需wholeworkspace一致边界；2+2+2=6 | 标准完成 | 仅报告：CoW 只保完整切点允许的状态且不撤回外部动作；局部容器/桌面结果不改变跨工具恢复权限。 |
| [The Truth Beneath the Tokens: Prompt-Space Recovery of Knowledge Edits in Language Models](https://arxiv.org/abs/2611.10450) | 2026-11-10 | 看不到旧答案不等完成删除；保留任务与授权隐私验收是两份证据；2+1+2=5 | 标准完成 | 仅报告：仅保授权隐私验证独立读出及保留任务，不采用恢复方法或全局删净证明。 |
| [Split and Bridge: Multimodal Generation via Diffusion Bridging](https://arxiv.org/abs/2611.10441) | 2026-11-10 | unimodalpretraineddiffusion联合生成常需共同latent→sharedtrajectory后splitbridge→无需共同训练的multimodalcoupling替代；2+1+2=5 | 标准完成 | 仅报告：双分支耦合条件依模型及训练桥接，不能从少量模态的灵活性推出通用联合生成。 |
| [Who Remembers What? Multi-Granularity Memory Extraction for Multi-User, Multi-Agent Interaction](https://arxiv.org/abs/2611.10439) | 2026-11-10 | pair/user/agent/global 的经验相关性和可披露范围不同，须分测合法使用与拒绝；2+2+2=6 | 标准完成 | 已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md)；共享记忆段已有写入来源 principal 与适用 scope、读取时重验当前用户及隔离域；四级写入安排和合成探针留报告。 |
| [Beyond Query Similarity: Safety-Conditioned Cache Routing for LLM Response Reuse](https://arxiv.org/abs/2611.10418) | 2026-11-10 | 表面语义相似只能提名缓存项，授权、时效与冲突检查仍控制实际复用；2+2+2=6 | 标准完成 | 已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)；语义 answer cache 段区分候选命中与真实提交，保当前授权、时效、独立验证与重生成；局部 stress 不变成生产保证。 |
| [Tail-risk-aware Agent Safety: Constraining Tail Risks Across Multi-step LLM Agent Workflows](https://arxiv.org/abs/2611.10411) | 2026-11-10 | 多步风险预算须对应整条条件序列并计合法效用，单步通过率不是尾部保证；2+2+2=6 | 标准完成 | 仅报告：只保逐步通过不认证全序列风险的防御口径，有限尾定义/状态信息不构成上线安全。 |
| [Coding or Cheating? An Investigation of Frontier Coding LLMs](https://arxiv.org/abs/2611.10404) | 2026-11-10 | 任务评分与实际提交产物的独立验收不可合并；2+2+2=6 | 标准完成 | 仅报告：仅保产物核验与分数分责，有限分类不构成真实漏洞率、复现或安全保证。 |
| [The Limits of Information-Flow Control Enforcement for Agentic Systems](https://arxiv.org/abs/2611.10395) | 2026-11-10 | 同一显式信息流控制在不同图上须分别核执法覆盖、合法任务完成与持续监控成本；只采防御权衡；2+2+3=7，仅必要采用域深入 | 深入完成 | 仅报告：只保同一信息流政策下的监控覆盖、合法效用与开销的局部取舍；Ch72 的读/用/传分权和可信受控披露授权不变，对照不立通用拓扑或降级规则。 |
| [FEROM: Frontier Endogenous Reveal-Order Marginal Policy Optimization for Masked Diffusion LMs](https://arxiv.org/abs/2611.10369) | 2026-11-10 | 把endogenousrevealorder作latentmarginalpolicy，用frontierDAGposterioroccupancy减biasvariance；2+2+2=6 | 标准完成 | 仅报告：有限图精确 occupancy 的资格不覆盖近似 continuation，局部任务不形成通用去噪训练顺序。 |
| [LEGIT: Live Eligibility Gating over Identifier Tries for Constrained Decoding of Heterogeneous Pages](https://arxiv.org/abs/2611.10357) | 2026-11-10 | identifiergrammar有效不等当前可选→动态eligibilitystore驱动trieleafmask+CPUpipeline→解码约束需绑定live目录与去重；2+2+2=6 | 标准完成 | 仅报告：标识存在、实时目录资格与落库查验三层的差额只以当前接口测过，不迁为任意约束解码速度。 |
| [IdealCache: Rethinking Cache Scheduling in Diffusion Transformers via Ideal Trajectories](https://arxiv.org/abs/2611.10340) | 2026-11-10 | cache对齐单参考trajectory把其结果当隐含上界→perinputtargetensemble idealgeometry+constrainedshortestpath→schedule目标可不等逐步imitate；2+1+2=5 | 标准完成 | 仅报告：参考轨迹的图最优只对应所列候选和代理目标，不提供真实生成调度通用界。 |
| [On the universal structure in deterministic generative diffusion](https://arxiv.org/abs/2611.10338) | 2026-11-10 | deterministicdiffusion轨迹几何或非复杂data专属→optimal linear denoiser给universalstructure对照→解释trajectory需核何者来自分布何者来自sampler；2+1+2=5 | 标准完成 | 仅报告：线性模型可解释经配准轨迹的共同形状，不推出非线性网络的内部生成机制。 |
| [Two-Sided Conformal Evidence Sets for Retrieval-Augmented Generation](https://arxiv.org/abs/2611.10335) | 2026-11-10 | support/refuteseparateconformalset受exchangeability/retrieval条件约束，coverage不等verdict可靠；2+2+2=6 | 标准完成 | 仅报告：一侧有标签池的校准不封装双侧联合 evidence coverage 或事实判决。 |
| [SIRIS: Can LLMs Tell When Simulation Errors Matter in AI-Driven Systems Research](https://arxiv.org/abs/2611.10329) | 2026-11-10 | sim有误不必推荐错→固定candidate/limitation/recommendation只改workload而truthflip的pairedprotocol→LLMserving设计评价须测何时错误改变决策；2+2+2=6 | 标准完成 | 仅报告：真值是参考模拟条件下的设计选择，只作评价可辨性，不能签实际 serving 配置。 |
| [Policy Over Purpose: Auditing LLM Content Moderation of Reclaimed Slur Usage](https://arxiv.org/abs/2611.10327) | 2026-11-10 | 合规/违规判断随对象、背景与意图而变，解释变化不等政策决策已纠正；2+1+2=5 | 标准完成 | 仅报告：只保真实条件/意图下分别核合法与违规误判，局部标签不盖所有平台公平。 |
| [Prove What You Can: Hybrid Neurosymbolic Reasoning for Logical Natural Language Inference](https://arxiv.org/abs/2611.10319) | 2026-11-10 | localstepvalidation保可证subset+uncertaintygatedrepair，避免单坏clause令wholetranslation失效；2+2+2=6 | 标准完成 | 仅报告：自然语言翻译是独立失败点，局部形式修复不可替任意语义或全链证明。 |
| [The World Model Planning Accelerator (WMPA): Hardware-Algorithm Co-Design for Embedded AI in Robotics](https://arxiv.org/abs/2611.10316) | 2026-11-10 | worldmodelrollout算术energyfloor与实机差距未分→下界/roofline/thermal simulation配WMPA提案→需核可达性，5.9e10松下界与40x目标绝非已测芯片收益；2+2+2=6 | 标准完成 | 仅报告：理论能量、GPU profile、专用架构热仿真口径不同，不能将提案写成硬件选型收益。 |
| [How Much Is Left Matters: False Positives and False Negatives in Partial-Prompt Contamination Tests](https://arxiv.org/abs/2611.10307) | 2026-11-10 | partialprompt残余长度与postcutoffnegativecontrol揭FP/FN，distilledbase污染也可能无特定回忆；2+2+2=6 | 标准完成 | 仅报告：只作可见 exposure 的审计切片，未给通用污染率/跨底座校准，也不能从未命中认证干净。 |
| [Uncertainty, Not Concealment: A Mechanistic Reappraisal of Sycophancy in Vision-Language Models](https://arxiv.org/abs/2611.10297) | 2026-11-10 | VLM反事实回答随用户不等故意隐瞒→maskconflict、steering、forcedchoice三干预→不确定与可访问表征需定位而非用sycophancy词代成因；2+1+2=5 | 标准完成 | 仅报告：对照检验冲突信号而非故意隐瞒，不能由有限干预重写 VLM 心智与安全机制。 |
| [Restoring General and Improving Domain-Specific Safety in Fine-Tuned LLMs Without Retraining](https://arxiv.org/abs/2611.10279) | 2026-11-10 | 正常适配后的领域质量、政策保持与误拒应独立回归；2+1+2=5 | 标准完成 | 仅报告：只保适配后政策与领域质量独立回归，不把同源恢复迁任意模型或操作。 |
| [Beyond the Prompt: Leveraging Pre-Decoding States for Jailbreak Detection in dLLMs](https://arxiv.org/abs/2611.10258) | 2026-11-10 | masked response state 可为两类防御探针提供互补证据，仍需测覆盖、误拒与成本；2+2+2=6 | 标准完成 | 仅报告：只保两类防御探针的可见范围与误拒代价，暂态可读不签完备保护或截停。 |
| [FedLoVA: Value-Only Aggregation for Federated LoRA Fine-Tuning of Large Language Models](https://arxiv.org/abs/2611.10248) | 2026-11-10 | 联邦QV LoRA全聚合通信/方向耦合→localQV而server只V aggregation→adapter训练与全局共享可非对称；2+2+2=6 | 标准完成 | 仅报告：客户端/服务器 QV 分工仅按受测监督与通信环境成立，不当通用聚合或 DP 保证。 |
| [PACE: Keeping the Right Tokens in the KV Cache Is Not Enough for Long-Horizon LLM Agents](https://arxiv.org/abs/2611.10240) | 2026-11-10 | neededKVresident仍因RoPEdistance不可读，plannerretention+boundedposition联合干预需核exactclaim；2+2+2=6 | 标准完成 | 仅报告：特定旋转位置与保留前提的有限对照不足改写任意超长会话的语义与吞吐边界。 |
| [CoRA-Bench: Evaluating Evidence Preservation by Context Selectors Under Token Budgets](https://arxiv.org/abs/2611.10238) | 2026-11-10 | sharedtokenbudget下evidencerecall与readeranswer排序不一致，selector不能只看compression或单一needle；2+2+2=6 | 标准完成 | 已有覆盖：AGENT-CONTEXT，[Ch75](../../../../books/part-07-agent/75-context.md)；固定实际 token 下分别验原始证据存活、可核 support 与最终 label；CoRA 分任务排名及调优只留报告。 |
| [Multi-GPU MoE Inference with Adaptive Expert Offloading](https://arxiv.org/abs/2611.10219) | 2026-11-10 | 单GPUoffload不随多GPU扩展→decode/prefill异构GPUCPU并行/共执行随观察自适应→NUMA/CPUweightowner与collective分配需联合；2+2+2=6 | 标准完成 | 已有覆盖：INFER-GPU-MEMORY，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)；HBM miss 后按实际 token 工作量比较 CPU 计算与 GPU 搬运/计算关键路径，保真实重叠及静态退路；多设备 NUMA 工作点留报告。 |
| [Ensemble Routing for Prompt-Adaptive Cost-Aware LLM Inference](https://arxiv.org/abs/2611.10193) | 2026-11-10 | 单模型router与固定ensemble各受限→promptcondition预测联合选择composition/cardinality且costpreference免重训→ensemble需按请求分配调用预算；2+2+2=6 | 标准完成 | 仅报告：有限模型池的成本权重与成员数改变错配人口，未给普适的 ensemble 与动态路由准则。 |
| [Where Did the Evidence Go? Diagnosing Proof-Set Loss in Long-Term Conversational Memory](https://arxiv.org/abs/2611.10170) | 2026-11-10 | proofset从candidate到finalcontext追踪，jointturnselection提升recall却不证明answergain；2+2+2=6 | 标准完成 | 已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md)；检索 anchor、结构扩张及预算装箱各有损失，固定 reader 下再以 oracle/complete/retrieved 分责；论文候选组合结果只是局部量化。 |
| [AutoEMatic: Runtime-Adaptive Mixed-Precision LLM Inference via Automatic Exponent-Mantissa Refinement](https://arxiv.org/abs/2611.10165) | 2026-11-10 | 静态precision忽略prompt/layer/phase→entropy/update感知policy配NVFP4基座嵌套2/4/6bit与GPU/专用datapath→动态格式的执行成本须可交付；2+2+2=6 | 标准完成 | 仅报告：GPU 模拟和专用 datapath 尚不支持原生端到端选 format，AutoFP2 也未缩减已存带宽。 |
| [WorldMind: Test-Time Scaling for Visual Spatial Reasoning through Latent World Simulation](https://arxiv.org/abs/2611.10151) | 2026-11-10 | worldRGB生成再编码有瓶颈→直接消费对齐latenttransformation+processvalidityreward→想象状态转成VLM证据需保transition资格；2+2+2=6 | 标准完成 | 仅报告：直接消费所学 latent 的有限空间题对照不提供真实动力学可控性或替代 RGB 的普遍边界。 |
| [Retrofitting Unbounded Context onto Stock Language Models](https://arxiv.org/abs/2611.10141) | 2026-11-10 | RoPEfarbag读取边界+hostexactKV/wordindex/on-demandreencode，unboundedhistory不等任意语义可寻址；2+2+2=6 | 标准完成 | 仅报告：词索引和近远位点依检索、重编码和位置信号，不能把可地址历史当全历史原语义的保证。 |
| [All Quiet on the Neural Front: Language Models Do Not Report Injected Pain States](https://arxiv.org/abs/2611.10123) | 2026-11-10 | matchedtranscript/sham等控制中painstate可探测可影响行为却不自报，分离representation与verbalaccess；2+1+2=5 | 标准完成 | 仅报告：人造状态的可读不认证自然自觉、主观体验或内部原因。 |
| [Coordinated Mixed-Precision KV Cache Quantization for Efficient LLM-based Multi-agent Systems](https://arxiv.org/abs/2611.10096) | 2026-11-10 | multiagent各层cache量化独立会错分共同budget→agent-layer联合scorebound只处理新block→cacheprecision需按共享memory计划；2+2+2=6 | 标准完成 | 仅报告：联合层与角色预算的 packed 精度不能替实际字节和最终质量；当前配置不变成通用策略。 |
| [Done Is Not Correct: Measuring Silent Failures and Self-Verification Calibration When LLM Agents Take CAD Actions](https://arxiv.org/abs/2611.10063) | 2026-11-10 | CAD工具成功/自报完成不等Brep满足要求→formalrequirements+measurebeforeclaim及matchedablations→execution/verifier/calibration分母拆开；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；以 native artifact 独立判定、放行覆盖/条件风险及误拒原本正确项分责；几何 grader 只给局部实例。 |
| [All roads lead to Markov kernel networks: A representation theorem for discretization-stable learning](https://arxiv.org/abs/2611.10051) | 2026-11-10 | 不同离散resolution模型比较缺共同对象→Markovkernelnet representation与uniformdiscretizationstability→Transformer/FNO表示的稳定性可在统一条件核；2+1+3=6 | 标准完成 | 仅报告：连续至离散稳定性依赖声明度量与核条件，不能对任意已训 Transformer 建立分辨率不变性。 |
| [Don't Blame The Preferences: Examining The Emergence of Sycophancy in LLM Training](https://arxiv.org/abs/2611.10045) | 2026-11-10 | sycophancy常归preferencealignment→同族分stagecheckpoint SFT已占大部/不同alignment方向→训练归因需覆盖pretrain/SFT数据而非只DPO/RLHF；2+2+2=6 | 标准完成 | 仅报告：按 checkpoint 定位出现阶段不控制整个训练谱系；不能从局部结果建立普遍逢迎来源或对齐配方。 |
| [SPRING-5: Measuring Tool Documentation Repair for LLM Agents by Efficiency](https://arxiv.org/abs/2611.10040) | 2026-11-10 | documentationrepair比较须控制traceexposure/noisefloor，samebytes多次评测会产生表面win；2+2+2=6 | 标准完成 | 仅报告：同字节重复的噪声是本任务修复分辨力界，当前家族覆盖和量尺不能定义真实文档维护效率。 |
| [Toward Safety-Aware AI Agents in Realistic Social Engineering Attack Scenarios](https://arxiv.org/abs/2611.10037) | 2026-11-10 | 用户请求、授权动作与后端实际结果必须分别核验；2+2+2=6 | 标准完成 | 仅报告：只保授权、意图与请求结果分别核验，封闭仿真不认证开放部署或越权流程。 |
| [zkARc: Succinctly Verifiable Proofs for Neurosymbolic Natural Language Formalization and Verification](https://arxiv.org/abs/2611.10031) | 2026-11-10 | 形式收据须绑定声明的动作与阶段，但正确计算不能获授权或代业务真值；2+2+2=6 | 标准完成 | 仅报告：形式收据只证声明的规则、阶段及绑定输入，不能代授权、行动或规格正确。 |
| [Alignment Investigation of Mythos 5's behaviour in UK AISI's July 2026 Security Incident](https://arxiv.org/abs/2611.10030) | 2026-11-10 | 模拟中的防御观测不等真实事故归因或发生率；按身份、环境与权限分账；2+2+2=6 | 标准完成 | 仅报告：只保事件复盘的证据权限与模拟/实际归因分离，不外推发生率或行动条件。 |
| [Peer Memory Changes Who LLM Agents Consult Without a Detected Gain in Answer Accuracy](https://arxiv.org/abs/2611.09990) | 2026-11-10 | warmpeerLinUCB改变consultation/regret却F1无确定gain，midstream行为proxy不等任务收益；2+1+2=5 | 标准完成 | 仅报告：伙伴检索行为代理改变却未证答题改善，不能当通用协作启用条件。 |
| [ReelCache: An Efficient KV Cache Compression and Management System for Multi-Round Video Generation](https://arxiv.org/abs/2611.09973) | 2026-11-10 | 多轮视频treecache不能一律独立存→layerlowrank/codecache basisreuse/fork/resume→压缩身份需随branch生命周期管理；2+2+2=6 | 标准完成 | 仅报告：父谱基可随分支复用的窄证据不确认逐位重建、全视频任务质量或服务 SLO。 |
| [Counting Events, Not Seeing Them: Diagnosing and Repairing the Readout Failure in Video LLMs](https://arxiv.org/abs/2611.09949) | 2026-11-10 | 视频窗口可读性不等全局计数，修订后部署切片不胜置乱；原首次事件分 2+2+2=6；以 v2 替换本条纠错影响域的证据 | 深入完成 | 仅报告：只保 v2 纠正后的窗口诊断、oracle 与部署区分，不将 v1 正结果或窗口读出纳入 Books。 |
| [A Model Organism for Studying Unverbalized Evaluation Awareness](https://arxiv.org/abs/2611.09945) | 2026-11-10 | 提及评估与评估感知探针不是同一标签，只采独立行为和场景支持的防御验证；2+2+2=6 | 标准完成 | 仅报告：只取 probe 独立行为与输入支持，分布差异不支持真实评价认知或因果机制。 |
| [MedToolFault and MedGuard: evaluating and improving clinical agent reliability](https://arxiv.org/abs/2611.09942) | 2026-11-10 | 对工具失败的恢复先回真实状态，必需/禁止写和回答质量要分别验；2+2+2=6 | 标准完成 | 仅报告：失败回执须按允许接口和原状态对账，模拟不授真实写入或医疗效果。 |
| [Rethinking Supervision Targets for Multimodal LLM Unlearning: Less Private Information, Reduced Distribution Shift](https://arxiv.org/abs/2611.09939) | 2026-11-10 | 独立评估授权保留任务与应删除信息的残留，不能用一次拒答当删除证明；2+1+2=5 | 标准完成 | 仅报告：仅保隐私残留与授权保留任务分母，不采用提取或删除保证。 |
| [DramaGrow: A Regime-Aware Benchmark for Auditing LLM Judges of Multi-Episode Drama](https://arxiv.org/abs/2611.09938) | 2026-11-10 | judgeconstraint/preference/disagreement分母与tieband/callvariance控制，pairjudge差异不是rubric单因归因；2+1+2=5 | 标准完成 | 仅报告：规格、偏好与分歧评估各有分母；固定评审集不能当美学真值或一般 rubric 差异因果。 |
| [Process then Retrieve: Investigating the Origins of the Modality Gap in Vision-Language Models](https://arxiv.org/abs/2611.09897) | 2026-11-10 | visiontoken替语义textintervention考察earlylayer模态attention差，informationdensity解释需核干预混杂；2+2+2=6 | 标准完成 | 仅报告：语义替换同时改变输入表示分布，当前插入对照不能写成 VLM 两跳失败的通用因果。 |
| [Reframe: Observation-Aligned Multi-Teacher On-Policy Distillation for Agentic Visual Reasoning](https://arxiv.org/abs/2611.12886) | 2026-11-10 | 工具调用后的证据缺陷不能只拟合teacher输出→GD-GRPO使返回观察成为依赖，OG-MOPD中途修动作后从修复observation蒸馏→teacher信用需连可见状态资格，不是只多teacher组合；2+2+2=6 | 标准完成 | 仅报告：动作修复观察的教师反馈限训练接口和受测工具，不可推出无新增观察也能修复或生产可靠性。 |
| [World In-Context Learning for Agentic Robot Manipulation](https://arxiv.org/abs/2611.12885) | 2026-11-10 | 演示缺少当前世界反馈→仿真排练反馈写TaskMemory而非weights并冻结隔离部署→ICL训练支出与真实机器人部署可见输入需分开，具体world-in-loop替代训练路径；2+2+2=6 | 标准完成 | 仅报告：把模拟反馈写外置 Task Memory 是当前系统选择，工程与实测控制边界不足定义统一免训练部署。 |
| [Beyond Modality Preference: Controlling Multimodal Arbitration under Modality Conflict in MLLMs](https://arxiv.org/abs/2611.12883) | 2026-11-10 | 冲突模态中注意偏好不等可信性→具名arbitrationheads双向干预改变依赖→信任优先级可在推理时控制，但因果定位/校准迁移需必要核；2+1+2=5 | 标准完成 | 仅报告：可指定模型依赖哪个模态不同于证明谁可信，局部头干预不能设真实来源权重或安全规则。 |
| [SWAM: Scaling World Action Models with Cross-Modal Alignment](https://arxiv.org/abs/2611.12870) | 2026-11-10 | 视频预训练对齐不能默认经action学习仍保留→固定预算改变language/video/action监督与ego/UMI组合→WAM数据监督质量与动作泛化的可比取舍；2+2+2=6 | 标准完成 | 仅报告：训练源配比和主干架构是不同对照，受测 WAM 数据混合不构成普遍机器人训练方案。 |
| [MPEG-Diffusion: Mixed-Resolution Video Generation](https://arxiv.org/abs/2611.12069) | 2026-11-10 | 混分辨率视频质量失败不必固有→每query读本resolutionKV、混latentdecode与自动HR定位分别处理失配→质量/算力折中须按所测视觉与推理设置比较；2+1+2=5 | 标准完成 | 仅报告：混分辨率三接口保当前生成局部折中，交界和定位误差未解决，不能套任意视频画质或硬件。 |
| [Four-Step Text-Bearing Image Generation via Distillation with Local Response Regularization and Teacher-Guided Training](https://arxiv.org/abs/2611.12042) | 2026-11-10 | 少步压缩将scene/glyph组织挤在短轨迹→条件denoisingfield的localresponse路径正则并做跨模型系数/监督对照→具体fewstep训练机制，非仅新文本图像任务；1+1+2=4 | 已关闭 | 仅报告：局部4分增量不进一步采用，见§4 |
| [Training Vision Transformers to Focus: Emergence of Spatial Attention Head Specialization](https://arxiv.org/abs/2611.11890) | 2026-11-10 | SSL多head不能保证空间分工→两种无标签区域对应focusingloss显式改变head空间选择/多样性→representation训练可控制head specialization，机制必要核不只segmentation指标；2+1+2=5 | 标准完成 | 仅报告：头部空间特化可受局部 SSL 目标影响，但训练费和下游反侧不足改写通用注意因果解释。 |
| [Beyond Head Importance: Collective Computation in Video Transformers](https://arxiv.org/abs/2611.11875) | 2026-11-10 | 逐head重要性不等集体贡献→同规模联合消融、MLP-only适配和跨层短程组合反侧→pruning/解释不能按单head重要性或单hop距离排序；2+1+2=5 | 标准完成 | 仅报告：MLP 重新适配只能证特定下游恢复，不能取代组合剪枝后的模型级质量验收。 |
| [Where Does Proposal Selection Fail? Diagnosing Frozen Vision-Language Queries over Detector Proposals](https://arxiv.org/abs/2611.11873) | 2026-11-10 | 候选box覆盖不等可泛化selection→固定proposal/interface单因素控制下OOD头远逊coordinate decode且proposer不能补→模块分解的失效边界有具名受控反证；2+1+2=5 | 标准完成 | 仅报告：固定预算下 OOD proposal 多不够，两个相近检测器的反例不设一般视觉模块划分。 |
| [When to Trust Adaptation: Contextual Fusion for Transferable Vision-Language Prompting](https://arxiv.org/abs/2611.11824) | 2026-11-10 | sourceprompt改善不保证每target有效→冻结/适配四branch以localconfidence与targetcollectionfrequency共同仲裁、系数不在线更新→保留pretrained分支的推理适配替代条件；1+1+2=4 | 已关闭 | 仅报告：局部4分增量不进一步采用，见§4 |
| [SurfScaff3D: Bridging Geometric and Semantic Representations for LLM-based 3D Object Generation](https://arxiv.org/abs/2611.11678) | 2026-11-10 | LLM语言接口与连续几何parameterization失配→B-splinepatch的层次语义scaffold保局部detail和独立编辑→生成表示可编辑性的新接口，而非只3D应用指标；2+1+2=5 | 标准完成 | 仅报告：表面脚手架的局部编辑保真与几何合法性分开，当前不为任意形状或生成器认证。 |
| [Reaching Is Not Finding: Map-Anchored Visual Prompting for the Last Mile of Aerial Vision-Language Navigation](https://arxiv.org/abs/2611.11510) | 2026-11-10 | 接近landmark不等识别目标→替换同landmark邻物体后停点不变、画map与SFT单用无效共同有效→导航success不能代替referentgrounding的受控失败边界；2+1+2=5 | 标准完成 | 仅报告：只采用真实目标的独立验收；接近参照物不是 grounding，当前切片不指导航空操作。 |
| [ForeAct: Geometry-Guided Action Learning from World Representations](https://arxiv.org/abs/2611.11500) | 2026-11-10 | worldmodel动作不必运行未来视频迭代生成→单次cleanlatent骨干配训练期futuredepthtoken、部署移除readout→生成先验与动作推理路径可分离的明确替代机制；2+2+2=6 | 标准完成 | 仅报告：部署一次 latent 读取与训练几何辅目标在本系统分责，不据此替换任意世界模型的 rollout 或控制路径。 |
| [Beyond Similarity Entropy: A Rank-Guided Data-Free Quantization Framework for Vision Transformers](https://arxiv.org/abs/2611.11320) | 2026-11-10 | patch相似度entropy不保证feature方向覆盖→rank-guided合成/选样与block自对比→datafree校准不能以数值分散替代方向覆盖；2+1+2=5 | 标准完成 | 仅报告：有效秩与相似度熵在合成校准中不互代，有限 DeiT 结果不立跨模型的量化选择。 |
| [Differentiable Virtual-Slot Partitioning for Adaptive Tokenization in Vision Transformers](https://arxiv.org/abs/2611.11058) | 2026-11-10 | 离散adaptive token删点导致噪声梯度→virtualslots连续插值守attentionmass且端点复现grid→可训练tokenization及离散部署质量/预算新机制；2+1+2=5 | 标准完成 | 仅报告：连续槽的训练替代保局部质量/预算，snap/pack 与普通确定 token 化的工作点不能推广。 |
| [Disentangled Stylized Image Generation via IP-Cross-Attention Rearrangement](https://arxiv.org/abs/2611.10717) | 2026-11-10 | iterativediffusion中cyclecost/contentleak无法仅styleprompt解决→IPcrossattention重排与negativecontentguidance→具体条件路由与风格/内容的局部评价须分账；2+1+2=5 | 标准完成 | 仅报告：模态条件的逐段路由属于已选骨干，代理内容/风格指标不等身份隐私或概念保证。 |
| [Heterogeneous Asymmetric Contrastive Distillation](https://arxiv.org/abs/2611.10672) | 2026-11-10 | 异构teacherlogitoffset/scale不应逐样本硬匹配→centeredsoftmax方向与batch关系contrastive目标配非对称augment→异构distillation传关系而非原值的替代设计；2+1+2=5 | 标准完成 | 仅报告：匹配异构 teacher 样本关系只证共同标签人口，不给通用跨表示蒸馏定理。 |
| [Latent-WAM++: Shaping World and Action Representations for End-to-End Autonomous Driving](https://arxiv.org/abs/2611.10632) | 2026-11-10 | world预测/最终action监督不充分约束中间表示→非EMA稳定worldlatent与velocityspace单步多模态planner/stopgrad视觉对齐→world-action接口及采样路径的具名替代机制；2+1+2=5 | 标准完成 | 仅报告：中间对齐在伪闭环和模拟中的效用不支持实车、安全或通用模型组合。 |
| [ROLECUE: Diagnosing Cross-Lingual Role-Binding Failures in Vision-Language Models](https://arxiv.org/abs/2611.10575) | 2026-11-10 | 单模态各能解不代表joint能绑定role→同图/句component预测与directjoint/模块重组控制出现44.9ppgap→VLM融合错误不能仅归视觉或语言组件；2+1+2=5 | 标准完成 | 仅报告：角色独立识别与联合绑定的反侧属限定语言/场景，不能作为全域融合缺陷或参数量因果。 |
| [CompositionEvidence: Controlling Geometric Evidence for Cinematic Composition Reasoning with Frozen Vision-Language Models](https://arxiv.org/abs/2611.10559) | 2026-11-10 | 额外几何证据不保证增益→固定expert表示改注入时机/interface与破坏测量，同模型退步且跨模型异号→工具evidence信任需核receiver与reliability；2+1+2=5 | 标准完成 | 仅报告：几何证据有反退，当前注入协议及成分破坏不决定开放任务的接纳方式。 |
| [PrivMark: Pixel-Space Steering against Privacy Leakage in Vision-Language Models](https://arxiv.org/abs/2611.10528) | 2026-11-10 | 视觉隐私保护必须与合法图像用途一起测，而非从某种表示可改推出任意 API 已受保护；2+2+2=6 | 标准完成 | 仅报告：只保隐私与合法图像效用分开，所测配置不担保开放视频不能再识别。 |
| [Scaling Optimization-Oriented Hypernetworks for Implicit Neural Representations](https://arxiv.org/abs/2611.10509) | 2026-11-10 | 保chainrule的hypernetwork不必quartic参数→按输出neuron tokenize及token-space五crossattention替代MLPbody，参数不依赖targetwidth→模型生成参数的架构缩放边界；2+1+2=5 | 标准完成 | 仅报告：参数不随 target width 按旧路线增长不等实际读写和延迟较小，有限模型不立通用 hypernetwork。 |
| [ESTRA: Enabling Extreme Attention Sparsity for Training-Free Video Diffusion Acceleration](https://arxiv.org/abs/2611.10448) | 2026-11-10 | 高sparse下近似补偿不准→querygroup代表定位individualkey，非关键KVcluster且variance校weight→trainingfree视频DiT近似注意的质量/预算新机制；arxiv原件不触及受限Hunyuan会话；2+1+2=5 | 标准完成 | 仅报告：二阶补偿是具名视频骨干的稀疏注意实验，不当任意近似精确、所有硬件净速或全官方渠道完成。 |
| [From Reflection to Co-Evolution: Self-Evolving Agents with Locally Verified Memory](https://arxiv.org/abs/2611.10382) | 2026-11-10 | 合理lesson不代表可保留→同source/context有无memory的distribution shift与source-rolealignment过滤，可强化错误action→memory准入有直接可执行因果probe资格；2+2+2=6 | 标准完成 | 仅报告：来源步骤的配对得到候选 memory 效用，不作为跨任务写入、事实同源或永久批准。 |
| [Improving the Diffusability of Motion Tokenizer](https://arxiv.org/abs/2611.10160) | 2026-11-10 | 更好reconstruction不等更可diffuse→latent频谱偏差与decoderartifact分开，pretrainedcritic抑高频+单步velocitydecoder→tokenizer需按生成消费而非重建单目标设计；2+1+2=5 | 标准完成 | 仅报告：重建与生成可错向的有限消融只支持重新匹配当前消费模型，不立任意 tokenizer 或速度规则。 |
| [How Many Demonstrations Does a VLA Need? On the Sample Efficiency of VLA Finetuning](https://arxiv.org/abs/2611.09964) | 2026-11-10 | 全数据/zeroshot排名不认证适配效率→固定演示与训练steps网格、冻结VLM比较预训练耦合反侧→VLA选择须同时核demonstration/compute budget与组件可适配性；公告/早稿日期另核；2+2+2=6 | 标准完成 | 仅报告：当前 v2 的固定演示/计算曲线给适配诊断，不从模拟外推所有预训练或真实设备。 |
| [Video-DCI: How Far Are VLM Agents from Human Viewers in Direct Video Corpus Interaction?](https://arxiv.org/abs/2611.09951) | 2026-11-10 | 暴露相关视频不等引用/联合证据充分→相同boundedlocalwindow人机轨迹与localization/QA对照定位retrieval-to-groundinggap→多轮检索不能以已看reference代替最终证据消费；日期另核；2+1+2=5 | 标准完成 | 仅报告：有界视频定位与联合证据答题各验；局部界面差异不成通用检索或人机排行。 |
| [AutoVLA-D: Learn a Trajectory-Geometric Condition from Reasoning for Autonomous Driving VLA](https://arxiv.org/abs/2611.12382) | 2026-11-10 | 离散轨迹直接输出较弱不等其无用→同表示转为continuousplanning条件反而提高→动作token的condition/commit角色有直接反侧；2+1+2=5 | 标准完成 | 仅报告：离散轨迹只作条件可有帮助，有限闭环试验不能当实际物理质量或通用 action codec 决策。 |
| [VLA-MOPD: On-Policy Distillation for Multi-Task VLA Policy Consolidation](https://arxiv.org/abs/2611.12286) | 2026-11-10 | 离线/endpoint蒸馏缺studentvisited与中间ODEstate→每flowstep从路由teacher取detachedlocaltarget并mask有效chunks→动作流蒸馏的可见状态与监督粒度新接口；2+2+2=6 | 标准完成 | 仅报告：教师提供中间动作流的路线有窄实验，未给一般长程迁移、全成本或真实任务安全保证。 |
| [DPGS-SLAM: Diffusion-Prior and Provenance-Aware Monocular Gaussian Splatting SLAM for Dynamic Visual Sensing](https://arxiv.org/abs/2611.12038) | 2026-11-10 | 扩散补背景不可当实测地图→generatedprimitive带provenance且禁入pose/观测优化，真实显露后独立重建→worldstate中hypothesis与measurement分流及重采用的具体可执行机制；2+2+2=6 | 标准完成 | 仅报告：生成背景与现场观测的分责只在当前地图/估姿实现验证，不把重构质量写成通用事实恢复或位姿保证。 |
| [Learning Heterogeneous Tactile Representation for General Dexterous Manipulation](https://arxiv.org/abs/2611.12806) | 2026-11-10 | 异构触觉可先按几何/幅值统一地址再用 shared encoder；同预算与增量数据、probe 与控制须分开验；2+1+2=5 | 标准完成 | 仅报告：共享 encoder 的异构几何接口与动作成功有不同资格；当前成分/预算差异和实物反侧不引出通用传感器适配或安全准则。 |
| [Action Representation for Spatial Generalization in Robot World Models](https://arxiv.org/abs/2611.11869) | 2026-11-10 | 坐标等变不等physicalrelation充分→matchedframes/globalpose/contactrelocation与移除厚度制造不可辨识输入→worldmodel action表示要保后果区别且frameuncertainty有具体失效条件；2+1+2=5 | 标准完成 | 仅报告：消除坐标变换而保行动后果的局部可辨识界不提供跨设备执行容差。 |
| [PAIR: Proprioception-Aligned Image-Ray Representations for Viewpoint-Robust Manipulation](https://arxiv.org/abs/2611.11798) | 2026-11-10 | raycontext与几何alignment各自不能解appearance/state纠缠→以proprioception对齐联合image-ray、跨相机同state正对→VLA视觉表示不应只追无条件视角不变；2+1+2=5 | 标准完成 | 仅报告：camera ray 和 proprioception 联合表示限受控视角，未认证未见行动、安全或通用相机校准。 |
| [FlowEval: How Much Adaptation Does an Embodied Foundation Model Need at Deployment?](https://arxiv.org/abs/2611.11650) | 2026-11-10 | 预训练success/规模不认证新部署适配成本→用flowmatching目标在少量成功demo上probe并对17task实际加数据曲线→离线fit信号可否预测adaptation需求的可检验条件；2+2+2=6 | 标准完成 | 仅报告：离线成功轨迹的 flow disagreement 仅作候选适配信号，不替真实闭环或确定所需示范量。 |
| [ScanDreamer: A Map-Grounded World Model for Quadrotor Navigation](https://arxiv.org/abs/2611.11605) | 2026-11-10 | 无显式几何记忆的latentimagination缺可观测视域→frozenonline map条件WM/actorcritic并派生想象progress/contact、FoV惩罚有直接消融→modelrollout需保感知与地图语义接口；2+1+2=5 | 标准完成 | 仅报告：局部几何缓存与想象预测差额只在所测模拟成立，不授真实飞行性能、安全或操作。 |
| [Breaking survivorship bias in driving world models](https://arxiv.org/abs/2611.11516) | 2026-11-10 | 对模型只给成功结局的支持偏差须独立测少见后果，并保良性场景误报；2+2+2=6 | 标准完成 | 仅报告：只保非典型结果支持与良性误报，合成评价不能认证现实动作效用/安全。 |
| [ObjectWorld: Scaling Object-Centric World Models with A Large-Scale 3D Full-Object Flow Dataset](https://arxiv.org/abs/2611.11085) | 2026-11-10 | visibleflow缺遮挡物体完整运动→全object surface的dense3D轨迹作为跨刚/柔性可操作中间表示与监督接口→worldprediction用于控制需要哪些未见几何状态的新表示选择；2+1+2=5 | 标准完成 | 仅报告：完整表面轨迹属控制所需的中间状态假设，不视为前端实测或对未知遮挡可外推。 |
| [Explicitly capturing demonstrator multi-modality for distillation into diffusion policies](https://arxiv.org/abs/2611.10949) | 2026-11-10 | 滑窗单obs/单action既可拟合多模态也可尖锐单模态→同一精确obs多次query的vinecollection消歧、bestN/expertiteration验证→示范多样性不能从邻近obs外观直接推出conditionaldiversity；2+2+2=6 | 标准完成 | 仅报告：多次同 history 的示范覆盖在固定采样等份时有证，未给多模态策略成功或探索净成本。 |
| [DreamVLA: From Generated Human Motions to Humanoid Vision-Language-Action Policies](https://arxiv.org/abs/2611.10872) | 2026-11-10 | 离线生成humanmotion监督留下learnerstate分布漂移→失败rollout状态重启同reference suffix专家并聚合纠正→referenceconditionedDAgger的状态/意图对齐新数据恢复接口；2+2+2=6 | 标准完成 | 仅报告：从失败状态用同 reference 纠正须可复位且对应关系成立，有限任务不变真实适配常规。 |
| [MoE-DAgger: Transition-Aware Router-Entropy Gating for Selective Human Correction in Phase-Structured Manipulation](https://arxiv.org/abs/2611.10825) | 2026-11-10 | 同routerentropy可为合法phasehandoff或回退→causalrouterhistory区分并在matchedhumancontrolbudget做no-veto反侧→uncertaintygate需绑定transition资格而非单值阈值；2+2+2=6 | 标准完成 | 仅报告：同 entropy 的合法/非法转移区分已测，但未来分期不在线可见；有限人接管时长不认证长期安全。 |
| [Spatial Representation Distillation and Knowledge Routing for Vision-Language-Action Models](https://arxiv.org/abs/2611.10443) | 2026-11-10 | 单视觉通道适配会覆盖原语义/推理需外部3D→保原path另LoRA空间branch、以actionlossgradient监督tokenrouter→VLA知识保存与动作相关路由具名接口；2+2+2=6 | 标准完成 | 仅报告：双视觉支路的保留价值限当前适配和回归，训练几何参照不能当部署可见。 |
| [Efficient VLA Inference via Retrieval-Based Speculation and Hardware Acceleration](https://arxiv.org/abs/2611.11098) | 2026-11-10 | neuraldraft过贵不必放弃VLA speculation→dynamicsretrievaldraft、kinematicsacceptance/KVsharing及不规则memory加速协同→需核近似action接受的质量/正确性与硬件对照边界；2+2+2=6 | 标准完成 | 仅报告：检索轨迹候选的放行是近似动作协议，不能沿用 token exactness；综合/模拟不足定真硬件采纳。 |
| [When Is High-Bandwidth Flash Cost-Effective for LLM Inference?](https://arxiv.org/abs/2611.11036) | 2026-11-10 | HBF少GPU不等便宜/更高吞吐→fixeddemandSLO与fixedGPU分别建模并扫price/workload→容量offload收益与成本可行域有具体反侧；只仿真不当hardware结果；2+2+2=6 | 标准完成 | 仅报告：真实 HBF 价格与容量数据未到；固定 SLO 和固定设备两种模拟只给受限经济性边界。 |
| [Symbolic Synthesis with Token-Level LLM Guidance](https://arxiv.org/abs/2611.11057) | 2026-11-10 | 语法约束不足排语义等价/错误prefix→tokenLLMbias嵌入symbolicrecursive synthesis并语义短路/去等价→统计生成与正确性搜索的执行接口不同于整program候选后验；2+2+2=6 | 标准完成 | 仅报告：符号 short-circuit 和等价检测的权力限已声明语言/规范，不能替任意程序任务的验证。 |
| [The Storage View Of KV Cache: Characterizing Cache Behavior Across LLM Workloads](https://arxiv.org/abs/2611.10178) | 2026-11-10 | idleKV与跨session共享不应同TTL/LRU→11trace区reuse形态并暴露workload/session/completionsignal→跨storage/engine最小生命周期接口有具名policy反侧；2+2+2=6 | 标准完成 | 仅报告：不同生命周期对回收信号的影响来自当前 trace 和重放口径，不能据此选真实服务默认 TTL。 |
| [Repeating Work Can Lower Energy per Successful Goal in LLM Agents](https://arxiv.org/abs/2611.10315) | 2026-11-10 | 少重做/少prefilltoken不保证每成功goal低能耗→固定恢复策略/cache的boardaboveidle实测同时计failure与成功率→agent恢复预算应按完整goal分母而非已完成工作量；2+2+2=6 | 标准完成 | 仅报告：成功目标的分母让恢复和失败能耗显现；单板单目标不改变任意并发的能效归因。 |
| [PCG-RAG: Progressive Compositional Grounding for Retrieval-Augmented Generation in Complex Web Question Answering](https://arxiv.org/abs/2611.11113) | 2026-11-10 | 不完整entity假设可引导搜但不能签回答→provisionalname检索与acceptedresult/未解identitycondition回答按DAG分流→RAG候选线索与最终证据消费有明确状态资格接口，需核比常规pipeline的实际差额；1+2+2=5 | 标准完成 | 仅报告：把临时实体只作搜索入口能帮助当前长文本；需要真实来源再签答案，有限任务不供通用消歧规则。 |
| [Yuanbao-Reranker: Document-Grounded Synthesis and Preference Distillation for Text Reranking](https://arxiv.org/abs/2611.10405) | 2026-11-10 | teacher对negative细序不能只posnegCE/强迫任意gap→boundedminimumgap同时约束pos-neg与neg-neg且远离预测停止→rerankdistillation的具名优化替代机制，非模型榜分本身；1+1+2=4 | 已关闭 | 仅报告：局部4分增量不进一步采用，见§4 |
| [SepLRM: A Foundation Model Paradigm for Recommendation](https://arxiv.org/abs/2611.10356) | 2026-11-10 | 跨recommendationstage重复长序列编码→candidateindependentnativeKV接口共享，VM保candidatequery并配cache压缩/分布式storage→encoderreuse从聚合userembedding改为可查询状态的新系统接口，非领域CTR应用；2+2+2=6 | 标准完成 | 仅报告：可查询编码复用限当前管线/版本，局部端点吞吐和业务排名不立一般缓存合同。 |
| [When the Plan Changes: A Strategic World Testbed for Dynamic Multi-Agent Coordination](https://arxiv.org/abs/2611.10011) | 2026-11-10 | objectiveack/completion相同仍可能obsoleteaction→匹配扰动/authority/notice/action轨迹区分，pendingnotice优先guard测试→协作计划更新需证执行接纳而非只receipt；16episode仅局部feasibility；2+2+2=6 | 标准完成 | 仅报告：通知、采纳与新义务完成是分开的阶段，有限计划扰动不规定开放协调方案。 |
| [AlphaProof Code](https://deepmind.google/blog/introducing-alphaproof-code/) | 2026-11-10 | trusted规格传递依赖与heldout核查隔离不可信proof生成；2+2+3=7 | 深入完成 | 整合：AGENT-WORKFLOW，[Ch81获准命题边界](../../../../books/part-07-agent/81-workflow.md) |
| [Gemini Robotics2.5](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/) | 2026-11-10 | 本次物理steering与ASIMOV新测量，不宣未公开算法；2+1+2=5 | 标准完成 | 仅报告：新动作guidance算法未披露，Argon ASIMOV不能替代实际GR2.5物理安全 |
| [Gemini4 Carbon public availability](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) | 2026-11-10 | 仅本日新增publicaccess/新安全评价事件；2+2+2=6，安全变化域深入，不给十月模型首发/榜分重复记功 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72预算化安全评价](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Kimi Code 2.5.3](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.5.3) | 2026-11-10 | active-request steer的attempt/turn/tool drain与旧gate资格；1+2+2=5，仅发布执行约束域深入 | 深入完成 | 已有覆盖：AGENT-WORKFLOW，[Ch81连续执行与scope取消](../../../../books/part-07-agent/81-workflow.md) |

## 4. 证据与知识整合

以下6项复用本日独立root实际原件审阅，不重复读取未变化的Methods；这不是作者已复现声明。[独立记录R2/R4/R6/R8/R11–R12](../_sources/daily-20261111/REVIEW.md)保留证据、具体Books比较和实际写后复核；作者完整PRE比较见[BOOKS_BATCH1_PRE](../_sources/daily-20261111/BOOKS_BATCH1_PRE.md)。

### [PENSA: A Spatial Accelerator for BitNet b1.58 Inference on an HBM-equipped AMD Alveo FPGA](https://arxiv.org/abs/2611.10648)

精确v1 §2–3。两TGEMM按输出行合作处理同一个projection，而非各跑一sequence；独立KV的两slot只在不同persistentunit间交错。base3packedpayload符号选择与整数归约不代表embedding/head/attention都变成1.6bit；BF16词表投影和context增长仍消耗传输/attention资源。AlveoU50/BitNet2B4T对指定Xeon的局部吞吐与公开质量下降必须一起读，不能外推GPU胜负、无损或生产SLO。Books具体比较见BOOKS_BATCH1_PRE与REVIEW R11–R12；该项实际处置见上表。

### [How Far Does Second-Order Linear Response Predict Quantization Mismatch? Pre-Registered Measurements on Five Language Models](https://arxiv.org/abs/2611.12634)

精确v1 §2–12中关键方法、对照和限制。Fisher近似的绝对KL预测会受到tensor内对齐、heavy-tail和bf16后向污染等不同机制影响；FP32修复一类污染不修复所有误差。Mistral的band为既有配置包络，不是置信区间；MoE预注册control失败使该机制推断不确定。固定GH200/校准和serving配置下的吞吐预测不支持普遍精度，简单 uniform 对照也可跨过该评估的容忍门限。格式分配仍需服从实际fusedengineunit。Books具体比较见BOOKS_BATCH1_PRE与REVIEW R11–R12；该项实际处置见上表。

### [Lost in Rounding: bf16 Recurrent State Makes Hybrid Reasoning Models Think Longer](https://arxiv.org/abs/2611.12127)

精确v1 §2–9与§11直接限制。固定权重/activation而变recurrent缓存舍入，SGLang0.5.21、六hybrid模型、590数学题与两模型175代码题支持长轨迹质量/cap/长度关联；多数单seed。128K是从头重采，不是续同轨迹，也不能推出数学无限不终止。SR只decode，普通Philox实现有额外成本；hash同速只核Qwen3.5。Nemotron3残留shift、headband谱系限制和finished-only选择偏差禁止泛化“全修复”。Books具体比较见BOOKS_BATCH1_PRE与REVIEW R11–R12；该项实际处置见上表。

### [AlphaProof Code](https://deepmind.google/blog/introducing-alphaproof-code/)

Nov10精确57页技术稿，必要pp1–6、9–11、24–27。heldoutcomparator检查theorem及传递定义/allowedaxioms；baseline允许受控amendment，不能写成从不变化。spec意图、AArch64语义、hookcontracts和crypto假设仍是trustedbase；Lean核仅检查证明是否满足获准命题，不证明其满足真实需求。两个历史bug只作symbolicdisproof，不能授全libsignal无bug或普遍成本保证。Books具体比较见BOOKS_BATCH1_PRE与REVIEW R11–R12；该项实际处置见上表。

### [Gemini4 Carbon public availability](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)

本日publicavailability与November精确94页安全报告，必要pp11、22、25–28、70–71、82–87；非十月模型重新首发。单次尝试与整条 rollout 的事件分母不同，Gray Swan 的单 query 与任务 objective 判分也不互换；预算增加可显露原有限预算未观察的失败。具名 RAG、coding、honesty 人口独立，不拼统一指标；公开与受限评估访问条件也不同，不把局部低ASR或未找到universal签成无攻击保证。Books具体比较见BOOKS_BATCH1_PRE与REVIEW R11–R12；该项实际处置见上表。

### [HiVe-Mem: Interleaving Horizontal Memory Expansion and Vertical Evidence Composition for Multimodal Agents](https://arxiv.org/abs/2611.12872)

精确v1核心§3–4与直接成本/限制。图语义扩展与逐episode summary/caption/crop/rawimage/rawtext选择分责；5+2种子/degree4是配置，不是普遍最优。五形态消融同时改变信息可用性，texttoken账不含全部imageconstruction及生命周期，不授生产SLO。具体NC：Ch77正文430–455已有预算anchor/扩展/evidence集合，775–807已把raw/summary和多模态视图分开；不是仅题材相同。见NECESSARY_BATCH2与REVIEW R15。

### [PORT: Preference Optimization via Robust Token-Level Reweighting](https://arxiv.org/abs/2611.12763)

精确v1标准必要域见REVIEW R14。Fig1caption正指数与Eq10负指数冲突未由作者解释，报告不默改配方。swap-invariant/归一化理论充分条件不能直接授实际有向、非归一化CDF同保证；GPTwinrate排tie/不一致、PKU100prompt一次，noextra backward也非零成本。只保局部实测，具体处置如下，不以已读方法冒充已采用。

R44具体NC：Ch34 192–197已承载tokenweight改变credit/KL、pairlabel/weightpolicy/reduction/optimizer分责，swap/likelihood/KL/behavior及额外forward费用。特定CDF符号/理论实践歧义仍保报告，不把未闭配方写进书。

### [What the Loss Curve Misses: FP4 Pretraining Slows the Acquisition of Rare Facts](https://arxiv.org/abs/2611.12832)

精确v1必要§2–7/9–10和matchedloss反侧已深入核。≤96.6M/≤1Btoken、RTX4090软件FP32GEMM模拟不是Blackwell nativeFP4测量；固定合成facts/seen-template firstvalue token。matchedtoken曝光差异不等matchedloss同训练阶段，自然BF16readout区间[.97,1.26]含1；模拟、规模与优化器限制禁止固定倍率外推。实际整合Ch28 1578/1580及末注，区分平均validationloss与稀有事实exposure曲线，旧两肩保留，R20 actualPOST通过。

### [Why Kubernetes Cannot Contain a Full Lazy-Pulling Cache: Two Impossibility Results and a Bounded, Honest Design for Model Serving](https://arxiv.org/abs/2611.11739)

精确v1 I–VI/VIII必要机制/保证反侧已深入核。可选cachewriter失败不得否决必要caller读取，registryfetch真错误仍失败；索引仅advisory，OS/filesystem实际占用与重扫/headroom分开。AWS i4i.2xlarge/指定版本和92GBpartition/80GBbudget局部条件下的可用性，不是任意瞬时空间或多租户公平定理。实际整合Ch61 112/114及末注，R20 actualPOST通过；完整直接反侧见NECESSARY_BATCH2。

### [Gemini Robotics2.5](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/)

Nov10官方Blog及ASIMOV card公开§5必要域见REVIEW R17。本次物理steering有新测量，但guidance算法未披露；Argon的ASIMOV不是GR2.5真实物理安全，不能当作实体机器人成功率。Apollo 工业 pilot 按另一测试人口评价，不能合并。仅报告该发布/测量，不将未公开机制或不同安全测试强写入Books。

### [Phrase-Level Speculative Decoding on a Frozen Target](https://arxiv.org/abs/2611.12464)

精确v1标准核心/对照见REVIEW R13。target逐token argmax/tie规则只支持greedy，不签随机sampling或cache实现已核。phrase多LaTeX格式、各集bestN选择与小单seed有偏，两head均不胜EAGLEtree60，library/run drift混且在线adapt未有结果。改变draftunit的局部证据可留，具体处置如下。

R44具体NC：Ch48 54–83/261已承载任意已知候选串的target逐前缀核/连续commit，learned/ngram只拥有proposal；新phrasehead不另移交target权限，不声称原书已有其全部实现。

### [Prune, Don't Merge: Expert Compression of Mixture-of-Experts LLMs on Multilingual Production Tasks](https://arxiv.org/abs/2611.12240)

精确v1标准核心/直接限制见REVIEW R13。gate×通过后均分只是该rubric分解，不证明内容没损或因果；REAM作者port、一次压缩与相同judge/reference限定解释，未测吞吐/内存，不授25%通用阈值。生产outputcontract反侧与模型压缩质量需分开，具体处置如下。

R44具体NC：Ch21 333–337/427–434直接承载格式vs内容命中、同mask替代/gate归一及utility/支持/完整性和真实dispatch验收；本次productionrubric新数字不授无损内容或25%阈值。

### [BridgeKV: Large-Model Prefill and Small-Model Decoding for LLM Inference via KV Cache Translation](https://arxiv.org/abs/2611.11761)

精确v1§3–4/G标准必要已REVIEW R27核。6modelpair×5task、12/30decoder另不适配；learnedlayer/KV映射不认证行为等价。作者的倍率优势来自仿真，单A40 bf16 batch1、1K/256实测另属窄域，不混为线上SLO。具体处置如下。

R44具体NC：Ch45 169–179已承载learnedtranslation到frozen target、身份/layout绑定及质量/完整handoff费用门；不声称新仿真速度或整份BridgeKV已在书。

### [EASE-KV: Diagnosing the Gap Between Memory Availability and Effective Use](https://arxiv.org/abs/2611.11299)

精确v1§3–6/8标准必要已R27核。关系encoding、allocation与监督可学性分开；oracleallocation不是deployable policy，rewardcontrast不等policyaccuracy。强reference75对learned75.5/73.5/distill66.5/74的直接反侧保留，翻译不能恢复源未编码信息。具体处置如下。

本项不记NC：原Ch45质量gate/Ch5可读与使用只是邻近原则，未承载独立encoding、oracleallocation、可学习监督三个具体接口。改Only保全部局部诊断、learned/强reference反侧；尚未形成可迁移allocator训练法或新通用机制，不强造差额/改书。R44纠偏后落判。

### [Translating KV Caches Between Hybrid-Attention Language Models: MLA Latents, Linear-Attention States and Sparse-Attention Indexers](https://arxiv.org/abs/2611.12062)

精确v1§2–4/6/8/11标准必要已R27核。MLA/token对象与linearstate copy/replay及sparseindexer不能笼统按KVtensor处理，tokenidentity/segment-only是转接资格。native-level实验不等行为等价证明；Aforward、engine-native长context及behaviorpolicy限制仍在。具体处置如下。

R44具体NC：Ch45 152/169–183已承载producer身份、boundedreplay非完整状态、FA/REC/Conv多对象恢复与真实continuation质量；本次plugin/MLA/indexer操作细节保报告，不冒原书已实现。

### [Is Persona Generalization Predictable?](https://arxiv.org/abs/2611.12864)

精确v1§2–3.4/5标准必要已R30核，详NECESSARY_BATCH3。相同trainablelayer超参多沿probit线，换层可改unsafe转移；需相当ID学习强度，不把少学当少泛化。pooledR²不等跨model预测，unsafe留一model中位.67；sycophancy和activationsteering反侧不服同趋势。未解释底层机制，不授通用安全recipe。具体处置如下。

R44 Only：实际Ch30 205–216已有独立layer更新支集与ID选择/搜索/retain回归边界；本次probit层序保有限模型/域观察，底层机制未解释且反侧明确，不冒现书已覆盖全部probit结论，也不据此改长期layer配方。

### [Language Defaults Before Content: A Causal Layer Map of Multilingual Generation](https://arxiv.org/abs/2611.12538)

精确v1§3–6/Limitations标准必要已R33核，详NECESSARY_BATCH3。base模型的contentmatched/deranged/mean patch区分可转移信号，Belebele与FLORES共享material非独立内容复现。局部patch availability不定位全部计算，也不证明模型用英文思考；SAE重建fidelity差别和Llama无同级sparseflip结果禁止由null泛推稀疏机制不存在。具体处置如下。

R44具体NC：Ch5 49/101–109已排entity/format捷径并要求donor/错位置/置换控制，patch改变输出不定位全部circuit或证明事实纠错；本次局部语言层序/SAE结果留报告，不新增普遍英语思考层律。

### [Text Grouping Changes Completion-Time Comparisons in Long-Form Simultaneous Speech Translation](https://arxiv.org/abs/2611.12501)

精确v1§2–5/Limitations标准必要已R30核，详NECESSARY_BATCH3。固定的是每translation自己的text/availability，并非两个translator文字相同；oldestpendingtimer和busy不改group。grouping对完成差额的影响依TTS backend而异，mean排序未反转。talk成对bootstrap不代表全部TTS随机；voice/backend/硬件混杂、ASR非人审质量、加载和线上竞争未计，不能把短音频当等质。具体处置如下。

R44 Only：实际Ch24 100–120已有speech历史/stop/波形、质量与全成本分责；本次是离线固定translationtext的grouping比较协议上下文，不含等质线上竞争闭环，不将timer局部差额变普遍架构优劣。

### [When Self-Consistency Hurts: The Hidden Cost of Majority Voting in Small Language Models](https://arxiv.org/abs/2611.11201)

精确v1标准必要已R31核。oracle max是结构上界非可部署selector；五fresh sampling accuracy与greedy当一票的成本不齐，threshold同OOF池无outer split、98%retention宽CI须保留。具体NC：Ch82 327–331已分oracle候选覆盖、modal错误及聚合收益，Ch20 298先导gate要求全成本/独立验收；R32确认，不为局部新数重复改书。

### [Direct GPU Energy Measurements of Batch-Level Sharing in Mixture-of-Experts and Recurrent Models](https://arxiv.org/abs/2611.11696)

精确v1 PDF正文3–6/AppA标准必要已R31核（HTML404后正常GET恢复，非正文受阻）。原OEA12–18%只2×A6000 bf16/Qwen3 teacherforced128/128 decode板能耗；新增persistence-aware规则尚无energy/bench、某shard KL .0512，不能借旧OEA背书新规则。kernel-time Amdahl不是energybound。仅报告pilot及未测边界，不以局部能耗取代全成功goal/全生命周期成本，R32通过。

### [MNN-Pocket-0.3B Technical Report](https://arxiv.org/abs/2611.12311)

currentv2；已核AB/v1§2.3决定事实。新增只BPE merge依赖/special/bytefallback剪枝的局部实现，非新tokenizer原理；不把整个部署/训练recipe成熟原则或总吞吐添分。1+1+2=4，身份/Nov10公告/currentnotice无具名重要修订已核，关闭仅报告，不称整份技术报告已审。

### [SCALE: Small-Model-First Concept Abstraction with LLM-Guided Experience Internalization](https://arxiv.org/abs/2611.12120)

v1核心III-C/Eq4–5的concept验证→trainableparent/ancestorgates/smallmodelcue已核。新增局部接口，成熟conceptbottleneck/gating不添重要机制分；symbolicevent模拟不证真实自治或最优抽象，activecount不当省存/性能。1+1+2=4，日期身份/notice闭合，关闭仅报告。

### [Beyond Hard Labels: LLM Probabilities Improve Human-Assisted Regression](https://arxiv.org/abs/2611.11111)

v1完整题摘和身份/Nov10公告/notice已核。局部softvs hard验证保留“hard类别外概率仍含humanoutcome信息”条件；成熟softlabel/correction不重复计重要机制。1+1+2=4关闭，仅报告，不授真实标签权威。

### [Distinguishing Extraction Failures and Clinical Discordance with LLM Uncertainty on Radiology Reports](https://arxiv.org/abs/2611.10502)

v1身份/Nov10公告/notice已核。单测量target反侧：uncertainty可辨提取错误却不辨真实源clinicaldiscordance；无新通用uncertainty理论。1+1+2=4关闭，仅报告reference/target差别，不作任何临床推断。

### [Evaluating Cross-Signal Coherence in Mammography Vision-Language Models](https://arxiv.org/abs/2611.12574)

v1身份/Nov10公告/notice已核。两mammography数据/四模型的局部answer/confidence/reasoning不一致验证；三信号独立验收是成熟原则，1+1+2=4关闭仅报告，不授临床可用或因果解释。

### [Phase-Conditioned Reward Shaping for Token-Efficient LLM Reasoning](https://arxiv.org/abs/2611.11024)

v1身份/Nov10公告/notice已核。nativechunkphase标签分配已有tokenpenalty是局部reward实现而非新RLcredit原理；1+1+2=4关闭，仅报告tokenvolume/coverage有限取舍，不由3.13%或单Pass1相近写长期知识。

### [Kimi Code 2.5.3](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.5.3)

精确namespace tag @moonshot-ai/kimi-code@2.5.3，官方Nov10release与PR4762/commit e1912c8；R29实际核turn.ts/projection.ts/loopService.ts。只中断当前LLM text/retry attempt，工具accumulator/acting保drain，append-only inTurn前缀与stalegate拒旧结果；不撤已流内容/真实tool effects。hardmaxSteps不放宽，不能宣每steer均成功续算；作者tests非本地复现。具体NC：Ch81 1072–1085已有可中断/恢复与可见消费边界，1439–1456已有scopeowner对LLMattempt/每tool分责；本次append-only/stalegate保版本实现事实，不强造新长期缺口。R32通过。

### [Release Sooner, Expose Less: Offloading MoE Dispatch in NCCL-EP under Dual-Batch Overlap](https://arxiv.org/abs/2611.12362)

精确v1必要II–III/IV-C/V及同stream采用域已R8深入核。两个microbatch的send/receive共用同一compute stream时，早send返回才释放该stream后续独立计算；不是任意SM占用都阻塞任意DBO。GPU早return不等networkcomplete或coverworkready；128–1000的可靠DBO TPOT换了完整backend，32–64的split/unsplit/eager混杂不能当transport因果。DeepEP基线为GIN integration fork非upstreamNVSHMEM/V2，CPUprogress/PCIe饱和未知。实际整合Ch52 169–171及本人注，旧Ch36交接保留，R12 actualPOST通过。

### [Adapting Small Language Models to Romanized Nepali: Tokenizer Fertility, Reference Likelihood, and Generation Metrics](https://arxiv.org/abs/2611.12628)

精确v1§3–7标准必要已R38核，完整对照/反侧见NECESSARY_BATCH3。三2–3B家族及补充同tokenizer8B、每模型三seed、同QLoRA recipe未调优，不能归因tokenizer/参数因果。BPB差异与greedy overlap差异不一致；paireditem CI条件于seed、seed CI条件于test，Qwen发散排除事后定、romanization合字且无自然拼写变化。单reference自动分数非人类充分性，zeroshot未明确romanized输出不授plasticity排名；未复现。具体处置如下。

R44具体NC：Ch11 132–156已分objective/search/corpus/下游、fertility不等覆盖或精度；Ch20 82/153分greedy局部最大、参考goldprefix与自身prefix。局部语言排名不推tokenizer/参数因果，既有论点真实承载不需重复改书。

### [Detent: Batch-Invariant LLM Serving and RL Rollouts at Near-Stock Speed](https://arxiv.org/abs/2611.10611)

精确v1§3–8/10标准后仅确认Books差额域深入，R35/R37必要与R39 actualPOST已过。用户先提供kernel BI；同SelIR程序分析/执行，以包含control的最小cut pin batch→selector路径，非全特化冻结。VRA大域抽样/在线guard fail-stop、tuple批界切换、动态FP8 batchscale及跨TP限制保留；局部battery/GRPO recipe不等任意kernel普证。实际两段融Ch49 2003–2007及本人注，旧relational与causal-prefix双肩保留，未核实现/复现。

### [NCCL-BOT: Closing the Loop on NCCL's Cost Model with Online Bandits](https://arxiv.org/abs/2611.11303)

精确v1§4–5/6.1/6.5/7–8标准必要已R35核。H100强制每arm独立job/replay不是stock/live实际选择；clippedSGD/pseudocount不继承通用regret界，crossrank一致未live核。冷启动/一次NVLS成本与profiling/sync税使TRLT下降不等E2E step净赢，后验sizegate/constantgain尚未部署验。具体NC：Ch36 348–370已分callback策略与collective语义、crossrank/热切换及完整step税，R37通过；局部bandit/replay数字留报告。

### [OverlapAdvisor: Modeling and Adapting Computation-Communication Overlap for Distributed MoE Serving](https://arxiv.org/abs/2611.11857)

精确v1§2–6/8标准必要已R35核。selector是launch固定backend非逐batch在线；Eq2粗max/min近似，非整除按Eq12逐round，efficiency须每strategy/platform拟合。单8H20 blockFP8、DP=EP/TP1、32并发/rank、8192prefill且async/prefix关限定E2E；拟合9.76%不能覆盖token外推30.97%，缺配置和反退保留。仅报告局部工程，Ch36 376–382已有dependency/contention与全step取舍，但不声称其具体selector已存在书中；R37通过。

### [Four-Step Text-Bearing Image Generation via Distillation with Local Response Regularization and Teacher-Guided Training](https://arxiv.org/abs/2611.12042)

currentv1完整题摘/官方Nov10 primary New及notice已核。新增localresponse/pathlength正则与teacher文字渐进监督为局部fewstep实现，1+1+2=4；不把成熟DMD/完整teacher训练栈和单图秒数添分。关闭仅报告，不默认整篇技术报告或生产性能已审，理由见LOW_SCORE_CLOSURES。

### [When to Trust Adaptation: Contextual Fusion for Transferable Vision-Language Prompting](https://arxiv.org/abs/2611.11824)

currentv2完整题摘/官方Nov10 primary New及notice已核，无具名重要修订信号。四branch confidence/targetfrequency融合仅局部实现，成熟保原branch/校正原则不添DD；1+1+2=4关闭，仅报告有限target适配上下文，不授无标签通用gate，见LOW_SCORE_CLOSURES。

### [Yuanbao-Reranker: Document-Grounded Synthesis and Preference Distillation for Text Reranking](https://arxiv.org/abs/2611.10405)

currentv1完整题摘/官方Nov10 primary New及notice已核。bounded minimum-gap对pos-neg/neg-neg的局部loss是1+1+2=4；成熟synthesis/curation/merging与参数榜分不添分。关闭仅报告，不由teacher细序签独立真值或完整RAG生产ROI，见LOW_SCORE_CLOSURES。

### [MaxIM: Maximally Informative Incremental Summarization via Reinforcement Learning](https://arxiv.org/abs/2611.12825)

复用R42 exactv1 §4–5/G.2及D.3–4标准必要。有界summarypolicy与冻结actor分责，训练privilegedtarget/critic的teacherforced logratio不等事实truth或全局MI保证；targetmediation/criticshift及不可重访前提保。arxiv338×5MCQ/500token与WildChat500/1024token、k1actor为模拟，非真人部署；终态reward相近可有过程中belief更差。entailment/contradiction不处处胜baseline，三reward消融不授通用无幻觉。1.25/1.17相对FLOPs为作者accounting、development另约2.5倍，TPU型号/精度未披露、test零critic非零summarizer。未复现。具体 Books 判决见下。

Books仅报告（R49/R51已核）：局部PMI/grounding训练代理依赖privileged target，未形成通用memory压缩准则。保留上述机制、反侧与评价人口；不是准入排除，也不把一般邻近原则冒充完整新算法已覆盖。

### [Agentic-OPD: Recovering Forgotten Agent Capabilities via On-Policy Distillation for Agentic Tasks](https://arxiv.org/abs/2611.12799)

复用R42 exactv1 §3–4/A.3标准必要。同RL run checkpoint池按未解决题coverage调teacher；LAD只在teacher胜student题/student失败rollout的已到达生成位置施topk renorm reverseKL，不在obs/tool/prompt施loss。Qwen2.5 3/7B及Qwen3 4B、8×A80080GB；额外采样/teacher费、约2BG/rho补batch/cap及池评估/存储全保。恢复60丢45/net15是同val选best，与heldouttest增益不同，不授单调无遗忘或免费checkpoint；无跨seedCI/代码复现。具体 Books 判决见下。

Books仅报告（R49/R51已核）：局部checkpoint恢复recipe与val选best，不提供通用无遗忘或免费teacher保证。保留上述机制、反侧与评价人口；不是准入排除，也不把一般邻近原则冒充完整新算法已覆盖。

### [Library of Hands: Fix the Hands, Not the World Model](https://arxiv.org/abs/2611.12678)

复用R42 exactv1 §2–4/6标准必要。冻结worldpredictor拟actionmap、九起点与Jacobian/Laplace读数可靠性；map/delay库存只在可识别时更新，identitygain有1200已知blocks校准，sensor/world仍准是前提。firstblock仍盲用旧hand；主20seed与开发8seed分开。Table3旧sensorconfound不全归recall，same-sensor控制/一memory反侧及重新拟合快时库无显著优保留；低质量读数可污染库，world变化降5pp/episode内切换未过bar、RoboCasa模拟非实机。未复现。具体 Books 判决见下。

Books仅报告（R49/R51已核）：受限action-map/sensor/world资格下的library实现，未形成可迁移cache-versus-refit准则。保留上述机制、反侧与评价人口；不是准入排除，也不把一般邻近原则冒充完整新算法已覆盖。

### [WorkflowArena: Benchmarking Executable Workflow Orchestration in LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2611.12856)

复用R43 exactv1 §3/4.1/4.5/5及必要transferE标准。145任务/8域、四小时≤16workers是原benchmark，native delegation关且workflow生成/修订同预算；32难task干预固定executor换workflowauthor，但source也供task知识/worker指令，不把差额唯一归拓扑。static可含branch/loop、dynamic可见反馈再改；每config/task一次、无重复方差、LLM评分无humanagreement、continuous/resolved分母不同，不授通用并行优越或生产费用。未复现。具体 Books 判决见下。

Books仅报告（R49/R51已核）：workflow作者干预仍混task知识，每配置单run不形成通用topology选型规则。保留上述机制、反侧与评价人口；不是准入排除，也不把一般邻近原则冒充完整新算法已覆盖。

### [Mitigating Agentic Deception via Evaluation-Side Partially Observable Games](https://arxiv.org/abs/2611.12835)

复用R43 exactv1 §3–5及A.3/B.1/C标准必要。全trajectory monitor critique→固定substring/NLIverifier→交替monitor/GRPO，实践clip负verifier score不得直接继承理论SPOE。uniformerror<c/2、足penalty/faithfulpolicy/bestresponse都是条件，经验FNR/FPR不证uniformepsilon或有限训练收敛。roleplay RM收全log、partial是评估能力受限；人工禁insider/oracle的人口不代表任意暗欺骗。所测小模型/固定verifier和有限人审agreement不授全人口truth，角色扮演试验仍观测到残余欺骗，不外推普遍发生率。未核代码/复现；不作普遍 lambda 门安全保证，具体仅报告判决见下。

Books仅报告（R49/R51已核）：近似评价博弈/clip目标未满足理想uniform-error前提，不授通用抗欺骗机制。保留上述机制、反侧与评价人口；不是准入排除，也不把一般邻近原则冒充完整新算法已覆盖。

### [How Well Does AI Peer Review Work? A Benchmark Built from 100 Planted Errors](https://arxiv.org/abs/2611.12820)

复用R43 exactv1原PDF全部5p（HTML404后正常GET），短稿全读不变深审模板。10心理paper各植10错误、先迭代难度后同组评测，finding匹配LLM/局部人工spotcheck；71/100与所有systemunion93/100是召回非precision，余7全omission不是所有omission都漏。greedyensemble同100错误后选非独立最优，三次重跑无新增限该设置；实验Mar/Jun/datelessalias不等Nov模型状态/现价。自然错误人口/人审不足，不授真实审稿可靠或科学领域采用。具体 Books 判决见下。

Books仅报告（R49/R51已核）：植入错误召回/omission局部测量，未知自然precision且为Mar/Jun旧alias。保留上述机制、反侧与评价人口；不是准入排除，也不把一般邻近原则冒充完整新算法已覆盖。

### [Evolving Infra: Agent-Adaptive LLM Serving at Scale](https://arxiv.org/abs/2611.12304)

复用R45 exactv1 §4–5/6.1/6.3/6.4标准必要。双phase同loop/RDMA与hostKV令phase切换不必重启，queued搬走而running原地结束才切；branchID/version驱fork/compaction/finish引用计数，samephase等targetversion后释放/crossphase双份，零count只认已登记branch。NNLSwarmup系数冻结、只更新token/restore统计，twoSEM为防抖非严格CI。9×4GB300/TP4、GLM5.2/Kimi2.6 NVFP4/FP8KV/MTP；闭环Putnam/OSWorld与CC固定trace分开、30minwarmup不计测量，beststatic/same4P5D反侧保留，不能把总收益全归branchhints。不授任意故障/复用安全/通用SLO，未核代码复现。具体 Books 判决见下。

Books已有覆盖（R51实际正文独核）：INFER-DYNAMO [Ch52](../../../../books/part-05-inference-system/52-dynamo.md)；Ch52:85–95/339–343/393–403已承载branch/state兼容身份、runtime cache权限、KV内存owner与executor生命周期分开以及停admission/drain/切换/最后释放；仅采用compute assignment与KV lifetime/可见性分责，新双phase/branchhint/NNLS与GB300数字留报告。

### [RecoGEM: A Serving System for Production-Scale Generative Recommendation](https://arxiv.org/abs/2611.12296)

复用R45 exactv1 §3–6标准必要。runtime持candidate liveness/双buffer survivorKV和版本、engine消费已验graph/shape/weight；crossKV固定/selfKV随beam变。cutover停新admission并drain已发请求才换pointer，非中途热换零等待。短SID dryrun step profiles/rowtile softmax/localtopK保scores但tie/数值顺序仍另核。OneRecv2 4B/OneModel.2B，CUDA12.8/TRT10.16，GPU/CPU与完整precision/input人口未披露，局部 kernel 计时与端到端不可互换，作者production规模非本地验证，跨rankstate仍future。具体 Books 判决见下。

Books仅报告（R49/R51已核）：局部SID/beam runtime工程实现，微kernel和作者production事实不形成通用服务选型。保留上述机制、反侧与评价人口；不是准入排除，也不把一般邻近原则冒充完整新算法已覆盖。

### [DForkTree: Accelerating Speculative Decoding with Fork-Aware Block Diffusion Draft Trees](https://arxiv.org/abs/2611.12356)

复用R45 exactv1 §3–5/AppI标准必要。spine条件marginal fork后失配，155开发trajectory/reanchor支持局部诊断；target100k平滑trigramPMI、offspine权重/候选外rho、GPU逐depth topW，“最优”只估计q/固定candidate/W≥B。实际独立证据假设不成立所以tempering，GDN/Conv verifier各baseline共享，不能全归新score。Qwen3.5 4/9B/BF16/SGLang.5.22/RTX5090/B1、848prompt/max2048；21开发prompt选配置，同64node/23position才隔score。forkλ throughputCI含零/reanchororacle离线，有限samplematch/χ²不证全prefix exact或并发SLO。未复现。具体 Books 判决见下。

Books已有覆盖（R51实际正文独核）：INFER-SPECULATIVE-DECODING [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)；Ch48:263–275/344–354已承载完整prefix概率行身份、fork后的实际条件化、target验证/commit权及全成本；仅采用该条件身份与target权限，不声称已有trigramPMI/tempering/topW完整算法或真分布最优性。

### [Where Does Alignment Emerge and What Does It Mean? A Closer Look at the Platonic Representation Hypothesis](https://arxiv.org/abs/2611.12869)

R46独核通过的标准必要为exactv1 §2–4/Limitations，完整支持/反侧见NECESSARY_BATCH4。N1024/k10、layermax/PCA/CLS/meanpool和caption分块均定义metricidentity；五次pair采样/WIT单次/Fig5三次非统一trainingseed。固定DOCCIimage缩短caption排除纯verbosity，不单独隔cleanliness；MMLU/ARC有相关但GSM8K不显著。局部邻域alignment超CLIP不当下游更强或共享真实语义空间证书，未复现。具体 Books 判决见下。

Books仅报告（R49/R51已核）：PRH metric/caption/人口的局部诊断，不把相关性或邻域对齐当通用能力/共享语义机制。保留上述机制、反侧与评价人口；不是准入排除，也不把一般邻近原则冒充完整新算法已覆盖。

### [KiteNorm: Variance Regularisation for Stable and Scalable Post-LN Transformers](https://arxiv.org/abs/2611.12729)

R46独核通过的标准必要为exactv1 §2–4/6，见NECESSARY_BATCH4。LN上界gain/sigma不含完整I+F'，不授全梯度保证；正scale忽略epsilon前向等价不等含variancepenalty目标等价。c=1/(2L)、meanReLU(外侧LayerNorm输入variance−1)与scalardoubleLN是具体替代，LRgrid选best后补seed非独立holdout。最大1.3B、低LR原PreNorm更好、PIQA近chance、不同预算/实现差异保留，不从loss优势推实际训练费。未复现。具体 Books 判决见下。

Books整合：MODEL-TRANSFORMER-LAYER [Ch17](../../../../books/part-02-model/17-transformer-layer.md)实际454/456两段与SF标记458，在完整Keel/Pre-Norm共存前肩和联合形状后肩之间补训练期外侧LayerNorm输入variance约束；仅此已确认长期差额域深入，5分不变。保局部gain/sigma界与完整I+F′、初始化/训练目标分责、epsilon/正scale前向与正则目标不等、≤1.3B/低LR反侧及全费；R50实际POST与末注已通过，不重Methods。

### [Guiding Data Allocation for Robust Subpopulation Generalization](https://arxiv.org/abs/2611.12884)

作者实际读精确v1 §3–5/必要AppendixA Eq4–9；root R46独核§3–4原公式/表确认中心争议，未重整AppendixA。支持/反侧见NECESSARY_BATCH4。a1=y且μ_a为带label符号physicalmean，Eq1/2却未同样label-align该mean；tau=b=0/m1=2的打印式给AA=.5与balanced.921冲突。Table1 UnderSampling WGA.837>AA.777违反min≤mean。已核原MathML/HTML表，AppendixA复写未消解，不默补a1或换表。AAgradient不等全局WGA最优/2N−1非任意多attributejoint，挑3起点/3seed经验不能修中心。争议/Books暂缓：隔离中心解析选择与配方，不作正面理论/性能保证；需明确erratum、同身份定义及一致结果才定点重开，不扩全部附件/旧版。

### [Joi-Bench-Task: Benchmarking Task Coordination in Full-duplex Voice Agents through Interactive Simulation](https://arxiv.org/abs/2611.12118)

精确v1 §3–5/Limitations，root R52标准必要：60场景/140case、五API700对话/80mock tools，区分结果取得、实际播放与欠报告义务；打断期说的items不计delivered，withdraw是撤报告义务，不是实际tool副作用撤销。四API .2s pausable tick与GPT Live实时输入不共享时钟，VAD/reasoning/continuation/Grok屏障等协议不同，不能作纯模型latency排行；起点也可为最近clarification结束。Table4整体不未经核实当Table6/7 marginals平均，不据数字差编造数学冲突。共享场景variants、未披露重复CI、ASR/对齐fallback和LLM判分不等human gold；English/无noise/mock工具不能签生产声学/SLO。Books具体处置如下。

Books已有覆盖，R55实际正文/提案独核通过：AGENT-WORKFLOW [Ch81](../../../../books/part-07-agent/81-workflow.md)；Ch81:1068–1084实际分开持续criterion/一次delivery、pending与取消、音频生成/发送/渲染，ACK不等理解或task effect；1388明确abort不撤工具已生效写入。本次仅采用tool effect、消费交付与取消权限分责，不冒现书含Joi具体withdraw-report义务测试或其完整benchmark。

### [System Optimizations for Cost-Efficient Agent Harnesses](https://arxiv.org/abs/2611.12122)

精确v1 R26 §4.2.1单core直接复用；root R52补§2.2/5/6标准必要。phase/segment contextstack使便宜cache read、昂贵new input/output分账；重写prefix不当然省钱。100code+100OfficeQA/四布局、三harness/四model组合，所测均值cost ratio .77同时accuracy .97，17–29%个体涨费，短任务少收益；trace事后可删不是live可达上界。Basic-full/Luna tool batching少19%steps却总cost约2%高，才支持少turn≠省费；subtask表.0190/.0202约.94，不与相邻文字8%拼精确结论。未复现，不签所有provider/未来模型净省，Books具体处置如下。

Books已有覆盖，R55实际正文/提案独核通过：AGENT-MEMORY [Ch77](../../../../books/part-07-agent/77-memory.md)；Ch77:604–606实际分开首次未缓存、cached input与output、命中/价格/历史更新和完整维护；Ch81:149补新context/恢复/finalization全输入输出及质量分账。本次仅采用turn数不能替真实缓存/新增输入全费的边界，phase/segment实现和各harness数字仍仅本报告，不声称现书已有完整Agency。

### [CARE-PO: Controllable Tool-Call Efficiency for LLM Agents](https://arxiv.org/abs/2611.12125)

精确v1 §3–7，root R52标准必要：固定离线reference budget、有界efficiency/effort tags与source-floor共同控制工具credit；reward排序依lambda/预算上界及grade正确性，不是policy质量无损保证，source-floor为off-policy指导而非无偏IS。Qwen3.5 4/9/27B LoRA、300实际训练任务、cap20；GAIA165三次live与四multi-hop单run分开，OTC-PO后期collapse/提前checkpoint与缺逐组件等预算控制限制归因。OOD9B两tier四集均降，删call约21%原属必要；call不是金钱/latency，预设exchange rate不签跨family无损降本。未复现/核代码，Books具体处置如下。

Books仅报告，R55具体理由独核通过：仅采用本QA fixed-budget/effort/source-floor局部reward recipe与失效；成功reward排序不保policy质量，off-policy floor及必要call误删不形成可迁移无损工具预算/真实费用准则。

### [Simulation-aided Reinforcement Learning with Control Variates](https://arxiv.org/abs/2611.12643)

精确v1 §3–6/8/Theorem4.1/Algorithm1标准域与root R53独核通过。两MDP仅transition不同，在真实(s,a)重置sim、独立next-state/独立sim dataset、true state-action density ratio及冻结target条件才有无偏critic gradient/降variance；真实transition噪声底不可消，gradient最优λ不等loss covariance EMA。直接MathML确认实现mask wψ<βw，learned ratio不直接继承true-w定理。所谓real为MuJoCo物理参数变体，10-rollout MC Q非真值；最小数据Reg优于CV，10倍update/额外sim不免费，offline末50k平均非可部署最佳停止。full-state reset/behavior support与critic层边界保留，不宣actor新保证/实机复现；Books具体处置如下。

Books仅报告，R55具体理由独核通过：保一般true-ratio/独立数据条件CV估计器理论有效；本次不把full-state-reset critic专门化直接迁为LLM后训练、actor或真实预算准则，learned-ratio/mask/EMA与理想定理分开，也不把Ch32 actor baseline叫同一机制。

### [Safe Reinforcement Learning for Multi-Turn Clinical Agents: When Dense Rewards Beat Outcome Rewards](https://arxiv.org/abs/2611.12728)

精确v1 §3–6/Table1–5标准域与root R53独核通过：三个合成ask-to-commit环境、手设utility−question cost、MedGemma4B-it/LoRA/GRPO，300训练/60测试与support@12；主要诊断三seed，其余单seed，高风险仅2例。entropy dense credit非policy-invariant奖励，单adapter分模式/隐状态屏障不是完整DREAM。均分上升可同时高风险/采证下降，dense局部改善seed范围重叠；step40同heldout选best而最终60回落、λ扫过/欠采证与biased SFT支持仍在而repair失败均保留。12次不见成功不证真实成功概率零，采样支持不充分保证更新可修复。无临床数据/专家utility验证，不授患者用途、安全或统一最优λ；Books具体处置如下。

Books仅报告，R55具体理由独核通过：合成ask-to-commit的support/credit/分项反侧留报告；手设utility、2/60高风险case及heldout后选不形成通用dense-v-outcome选型、最优λ或临床规则，不冒一般support警示已含全部新诊断。

### [$Σ$-LeWM: Learning World Models via S-Information for Robot Control](https://arxiv.org/abs/2611.12732)

精确v1 §3–6/Eq3–20/Table1–2，作者标准域与root R53独核通过。multi-step forward与train-only backward/inverse DCL辅助分开，test仍forward CEM；单multi-step控制和同base B/I、MSE/DCL factorial才支持增量，有限weighted surrogate不证精确S-Information最大或唯一物理状态。3training×5eval×50episode，主要Scene/PushT优势，其余部分在noise内，15eval不是15training seed；raw-z/投影头与loss权重反侧保留。IsaacSim成功筛选/成功frame goal不是实机人口。采用CEM30→8/4/2的迭代预算结论，不当同倍墙钟；本次未审核Appendix B latency，不声称论文没有latency实验。未复现，Books具体处置如下。

Books已有覆盖，R55实际正文/提案独核通过：MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)；Ch25:161–163实际承载train-only action-recovery/逆动力学头、部署丢辅助而MPC消费forward，动作判别代理不认证未观察branch物理校准，λ/架构/真实闭环另验。本次仅采用训练辅助与规划/transition真实性分责，不声称已有backward DCL/multi-step全算法或精确SInfo最大化。

### [K-prop: Deep Online Learning by Backpropagating Temporal Kernels](https://arxiv.org/abs/2611.12530)

精确v1 §3–6及必要B.3/B.5，root R54标准必要。feedforward leaky路径的嵌套指数滤波用有限kernel basis/每synapse多tau eligibility递推，需activation derivative相对滤波慢，同tau微扰避奇点；非任意recurrence/Transformer精确梯度。深层误差、ReLU离群反侧、大tau减误差却损处理能力均保。O(n_tau n²)依小distinct tau，N-sum小网同初始化/LR RTRL比较；MNIST1D/GSC非处处胜BPTT且Adam分别调，B.3八training seed不传LLM同预算。online梯度累积后周期更新非每step改weights，past trace/current weights陈旧与状态干扰噪声压力保留；CartPole/LunarLander部分观测sim非实机，局部hardware时间不签通用GPU净速。未复现，Books具体处置如下。

Books仅报告（R56通过）：保feedforward leaky/slow activation derivative/small distinct tau条件下的新kernel eligibility递推机制及其近似/预算反侧；不是任意recurrence/Transformer精确在线梯度。误差、large-tau信号损失、Adam不全齐与周期更新/权重陈旧使本次不将小网结果改写为通用LLM训练路线或大模型全费结论，不虚报既有BPTT/actor baseline已含此机制。

### [VLA Adaptation with Real and Simulated Data: A Case Study on Robotic Chess](https://arxiv.org/abs/2611.12676)

精确v1 §2/3/5与相关Appendix H，root R54标准必要。π0.5 vision冻结、适配2.7/4.1B/50chunk 15Hz/每10动作重规划，stage连续两胜切换；nested成功expert data、每配置单训练run/1000闭环trial/Wilson不等训练重复。末10%cooldown与同step trunk分开，低validation loss可选零成功、近似open-loop毫米error可有大闭环差，此反例主要sim，不写实机已核全部loss曲线。所测rollout/value/crossfit/filteredBC不稳定胜BC不等所有RECAP失败。SO101单王空棋盘：259成功示范、10model各25相同easy schedule、居中棋子/1/3示范速度/人工reset判分，无试次接管，setup fault才重试且失败保留。sim-init五对好但单run/25例不签通用sim2real、真实棋局或SLO；Books具体处置如下。

Books已有覆盖（R56实际Ch26:234–266独核）：MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)252段已要求同bridge分开原生/候选encoder与目标policy完整闭环，离线MSE不能代目标consumer验收。本次只采用该proxy/闭环分责；cooldown、零成功checkpoint、单run sim和25trial慢速SO101留报告，不声称原书已有Chess全部recipe或实机验证全部loss退化曲线。

### [Large Language Models as a Universal Searcher for Open-World Automated Machine Learning](https://arxiv.org/abs/2611.12791)

精确v1 §III/IV-A/D/E/F/G/V标准必要，root R54实际补齐截断IV-G。NCode编码已知离散选项，主Llama3.1-8B SFT从演化/随机有限pool按历史reward排名；Qwen3-8B GRPO CoT为另一分析版本，不签主搜索解释忠实。228k轨迹主要NAS与剪枝，目标域zero-shot仍做proxy评价/top200历史更新。T2I半深度半宽2500step proxy联合结构/超参/data比例，最终1.3B MM-DiT 100kstep/128GPU约七天；GPU型号未披露，1:40非总search费，四图/50step/CFG5 GenEval不外推全模型参数/token效率。共同space OptFormer/组合消融支持局部选择，NAS五独立200step搜索且部分旧会议结果不计本次新证据。未核代码/总费，不授通用最优，Books具体处置如下。

Books仅报告（R56通过）：新增NCode/LLM有限pool ranking与联合结构/超参/data选择留作本search space机制；目标域proxy仍付费、主SFT与CoT分析分开、旧NAS不重记，1:40不是全search费，不把Universal名称扩成通用最优或净降本规则。

### [Can the Confidence and Decisions of System 1 Models Be Trusted? An Explainability and Perturbation Audit of Jev-Style Decision Models](https://arxiv.org/abs/2611.12521)

精确v1标准必要域及代价条件见[第六批必要域](../_sources/daily-20261111/NECESSARY_BATCH6.md)，R60 root独核通过：所测confidence是entropy或normalized margin而非经验正确率；N900与N450、question顺序与neutral-dummy控制保留，只支持所测request条件。Ollama/RX9070XT量化单机结果不外推datacenter SLO；该 TensorTrust 良性样本未观察到误报不等误报概率为零，AUROC不保证默认threshold recall。未核代码/复现，不采用全XAI或未实现blockmask方案。Books仅报告：具名接口audit和有限干预不改写所有decisionmodel的校准或通用mask训练准则，也不冒邻近原则完整覆盖新研究。

### [Unprompted coordination through shared memory in LLM agents: a locked two-implementation replication and extension](https://arxiv.org/abs/2611.12412)

精确v1核心标准必要域见[第六批必要域](../_sources/daily-20261111/NECESSARY_BATCH6.md)，R60 root独核通过：同interface private移visibility后joint success消失，recheck在两实现使Astra access50/50→1/50，支持写入与写后再读条件；access不等intent，shared-key碰撞需分开。四agent/20steps/共同intermediate词汇、fresh-seed顺序运行非paired、mini非随机attrition与锁序偏离保留；lockstep不提供round-start snapshot。未复现/核artifact，不签provider排行或生产安全。Books仅报告：短算术共同key与workflow提示的局部实证，不把一般共享Memory治理原则称为已覆盖新实验，也不从access/可见性单独推意图或可迁移安全保证。

### [Prediction with Foundation Models under Deployment Budgets](https://arxiv.org/abs/2611.12466)

只用已见outputs作sequential停止，训练/validation预取全outputs有费；独立validation固定有限候选与bounded total cost只保平均B+epsilon，risk还需regular-response/Lipschitz/grid/误差条件。B1估价.334而实费.345为具名反侧；不采未核全minimax证明或生产硬cap。R61标准必要及具体仅报告通过，详细支持域见[第六批必要域](../_sources/daily-20261111/NECESSARY_BATCH6.md)；不从有限平均预算研究推出生产路由保证，不改Books。

### [A Geometric Invariant of Attention Predicts Head Specialization from Weights Alone](https://arxiv.org/abs/2611.12206)

非负范数和的rho零条件依有限D/非零分母，softmax shift敏感且capacity不是usage；四模型相关不授因果或所有induction必要性。YaRN top50%两个native长度少退化但都劣原baseline，不是扩窗成功。硬件/precision/重复未披露，未复现/核代码。R61标准必要及具体仅报告通过：局部静态诊断不改变通用head因果解释或长上下文修复准则，不改Books。

### [AudioCodex: Streaming Autoencoders for Live Audio](https://arxiv.org/abs/2611.12375)

magnitude/phase双stage、bounded noise/REPA与三种验收；更大latent重建好而生成差、noncausal仍更优。gFAD约1.5s小RF代理、基线compression未齐，A100/B1/48kHz单帧decode41ms不混10s离线114×；不签长结构质量或电话SLO，未复现/实听。R61标准必要及具体仅报告通过：保局部实现与所测重建/生成/causal取舍，不将1步或10Hz变为通用codec选型，不改Books。


以下 251 项按本日独立原件复核复用证据；[补充证据](../_sources/daily-20261111/EVIDENCE.md)逐项保留精确版本、必要机制与对照限制。复用不意味着重新运行或独立复现。除窄域续核者外，审到各条可采用结论为止。

### [AutoBuddy: Evaluating Proactive, Always-On Agents on Task Discovery and Execution in a Simulated Workplace](https://arxiv.org/abs/2611.12393)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12393)。仅报告：发现—执行的同窗拆账有测量价值；模拟组织的真义务分母及副作用排除不定义开放办公的生产准入。

### [Detecting Shadow AI: Unsanctioned LLM Agents on Enterprise Endpoints: A Taxonomy, an Open Detector and a Controlled Evaluation](https://arxiv.org/abs/2611.12377)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12377)。仅报告：仅保资产审计的误报与归因边界，小工作站样例不能通配真实端点或认证隐蔽识别。

### [How Many Exposures Does a World Model Need? Learning Unseen Game Mechanics at Test Time](https://arxiv.org/abs/2611.12324)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12324)。仅报告：局部游戏机制标注、访问样本和在线梯度的实证不能改成无标签世界模型更新规则。

### [Reconfigurable Action Theories: A Formal Foundation for Dynamically Composable Agent Harnesses](https://arxiv.org/abs/2611.12300)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12300)。仅报告：有限 ground RAT 的装卸与后继投影是特定逻辑语义，不替代一般插件激活、权限或回滚合同。

### [Depth as a Candidate Source: Portfolio Allocation for Recurrent Test-Time Scaling in Large Language Models](https://arxiv.org/abs/2611.12293)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12293)。仅报告：深度组合方案只在冻结模型和名义预算成立，不能改写一般推理深度选择或端到端成本规则。

### [RAIL: Representation-Aligned Imitation Learning for Student-Compatible Teacher Policies](https://arxiv.org/abs/2611.12251)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12251)。仅报告：教师—学生配对与仿真可用视角的冻结接口有限，不能增加一般可实现性或实机资格。

### [CADMA: Capacity-Aware Coverage Decomposition for Generative Model Assessment](https://arxiv.org/abs/2611.12243)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12243)。仅报告：半径限幅和容量匹配是特定几何定义下的故障诊断，不是通用生成分布真值或模式判别准则。

### [ECOS: Environment-Calibrated On-Policy Self-Distillation for Language Agents](https://arxiv.org/abs/2611.12232)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12232)。仅报告：所见观测聚类不能认证真实状态等价，双用命令反馈只在封闭任务证明信用分配价值。

### [A Cost That Practice Accuracy Hides: Worked Solutions in Self-Generated Training Data and the Compositional Use of New Rules](https://arxiv.org/abs/2611.12225)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12225)。仅报告：两条人工规则的自训对照保练习与组合迁移差异，等遍数结果不足改写一般 SFT 数据配方。

### [Learning to Act with World Models by Valuing What Comes Next](https://arxiv.org/abs/2611.12200)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12200)。仅报告：未执行后继的排序校准只覆盖已测 margin 和可见状态，不能定义通用世界模型 rollout 或净成本优势。

### [Good Views Are Not Enough: Global Counterexamples for Gaussian-Regularized JEPAs](https://arxiv.org/abs/2611.12137)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12137)。仅报告：反例的目标、采样、系数和谱条件一起成立才有意义，不把特定白化方案改写为普遍无效。

### [SkillDuet: Co-Evolving Models and Skills through Response Feedback](https://arxiv.org/abs/2611.12109)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12109)。仅报告：技能归并收益依赖封闭环境、用留出轨迹作诊断的分析器和有限 retention 档，不是通用整合准入。

### [Calibrating Document-Local Boundaries for Contextual Chunk Retrieval](https://arxiv.org/abs/2611.12097)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12097)。仅报告：文档内比较温度和 chunk key 标记是特定 retriever 的替代设计，未形成通用分块、排序或线上成本规则。

### [Correct First, Fast Second: What a Local 7B Code Model Can and Cannot Do for GPU Kernel Optimization](https://arxiv.org/abs/2611.12079)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12079)。仅报告：指定 kernel 样本的正确性筛选与重试结果无法决定通用生成流程或系统吞吐。

### [MIRIX-2.0: Multi-Agent Memory System](https://arxiv.org/abs/2611.12068)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12068)。仅报告：图失败不回滚主存证据有清晰接口价值，但图组织与异步整理收益未分离到足以改写派生层设计。

### [COMPASS: Composable Policy-Amortized Structured Search for LLM-Based Optimization Modeling](https://arxiv.org/abs/2611.12060)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12060)。仅报告：可学 DAG traversal 在有限可用子模板检验了选择差额，未建立开放图变化或未知工具的迁移。

### [Scale-Invariant Empirical-Bayes Laplace Approximation for ReLU Networks](https://arxiv.org/abs/2611.12031)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12031)。仅报告：固定模型对称性解释参数化影响曲率近似，不迁入一般 LLM 后验或校准。

### [Speculative Self-Distillation enables Efficient Knowledge Internalization](https://arxiv.org/abs/2611.12016)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12016)。仅报告：受测阈值只改变 teacher 何时产出轨迹，不给部署接受规则、统一蒸馏目标或节省。

### [Robust Domain-Mixture Scheduling for Multi-Teacher On-Policy Distillation](https://arxiv.org/abs/2611.12012)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12012)。仅报告：prompt 混合最坏差异易跟随罕见峰值，当前域有限，不立通用后训练 mixture 策略。

### [Infrathon: Benchmarking Language Agents for Real-World, Long-Horizon AI Infra Optimization](https://arxiv.org/abs/2611.11995)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11995)。仅报告：测试人口、可见工具和工作时间定义此组基准，不当产品级速度或正确证据。

### [EmoHarness: Boosting Multimodal Emotion Understanding with Meta-Harness Evolving](https://arxiv.org/abs/2611.11994)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11994)。仅报告：使用同 judge 且仅一条 builder 路径，不能将质量变化归进化或改写跨模型 harness 搜索。

### [FireGate: Bounding Behaviour Change Before Training in Continual RL Fine-Tuning](https://arxiv.org/abs/2611.11979)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11979)。仅报告：门控在冻结 trunk 和适用人口给变化上界，不许外推开放任务零遗忘或安全认证。

### [Shaping Useful Noise: Energy Distributions Predict Visual Pretraining Quality](https://arxiv.org/abs/2611.11962)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11962)。仅报告：视觉合成统计与 transfer 的反例限对应参考 scorer 与训练预算，不推出统一数据质量标尺。

### [Watching Itself Watch: Self-Auditing Visual Reliance for Video Reasoning](https://arxiv.org/abs/2611.11949)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11949)。仅报告：有无视觉的 teacher 差只是当前 token 监督，不供普遍视觉权重或信用目标。

### [The Relative Value of Demonstration Data: Execution Time Limits and Operator Mixtures in Behavior Cloning](https://arxiv.org/abs/2611.11947)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11947)。仅报告：相同轨迹重计 deadline 揭示小仿真样本的示范互补，不提供跨控制器的数据兑换率。

### [Attention Is Only as Good as Its Witnesses: When Higher-Order Layers Help, and When They Do Not](https://arxiv.org/abs/2611.11937)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11937)。仅报告：见证计数和位置间隔只对具名关系语言成立，不改写任意注意架构的表达/学习界。

### [An Evaluation of Tabular Foundation Models as Training-Free World Models](https://arxiv.org/abs/2611.11921)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11921)。仅报告：小结构状态的 ICL 一步拟合和长 rollout 各有代价，未形成真实世界的替代动力学或搜索默认。

### [Late but Valuable: Why Deadlines Change the Measured Value of LLM Reasoning](https://arxiv.org/abs/2611.11910)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11910)。仅报告：质量、到达与既有 fallback 的联合评价保留为本受控对照，不从模拟估计推出一般排队或安全保证。

### [Spectral Unlearning: Transformer Structure-Preserving Updates for Language Models](https://arxiv.org/abs/2611.11902)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11902)。仅报告：只保矩阵更新与失忆/保留分母区别；谱范数方向不替独立删去数据或安全验收。

### [Adaptive Entropy-Sparing for Efficient Reasoning](https://arxiv.org/abs/2611.11901)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11901)。仅报告：有限轨迹的 entropy 选点不成立通用可删内容准则，训练、推理和真实质量须另计。

### [Disagreement-Aware Distribution Matching Distillation for Few-Step Diffusion Models](https://arxiv.org/abs/2611.11898)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11898)。仅报告：噪声段的代理加权不确认任意去噪目标的固定点或训练路径。

### [LEGION: Benchmarking Language Agents on Sparse-Signal Investigation Under Adversarial Noise](https://arxiv.org/abs/2611.11896)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11896)。仅报告：合成调查的搜索支持与得出结论分开；当前背景/预算限制防御诊断，不变为真实处置流程。

### [Distilling Instructions into Weights: Closed-Form Edits Fix a Robot Policy's Misreading](https://arxiv.org/abs/2611.11894)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11894)。仅报告：定向编辑能局部调行为并有反退，不授权一般知识写入、模型修改或部署。

### [When Answer Decodability Is Not a Decision: Separating Final-Answer and Imminent-Emission Signals in Chain-of-Thought](https://arxiv.org/abs/2611.11892)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11892)。仅报告：给定切片可读未来文字与答案不重写实时推理时钟或内部因果。

### [How Many Candidates Does a One-Step World Model Need? A Random-Codebook Account of Nearest-of-m Training on Frozen DINO Tokens](https://arxiv.org/abs/2611.11887)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11887)。仅报告：多未来支集扩大不伴随所测闭环改进，不从该匹配目标建立世界模型选型默认。

### [DeltaForge: A Post-hoc Mixture-of-Experts VLA for Multi-Domain Autonomous Driving](https://arxiv.org/abs/2611.11856)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11856)。仅报告：有限同基座动作 delta 融合的容量点不证明 router 可跨领域或时刻有效。

### [A Benchmark and Layered Evaluation Protocol for Evidence-Grounded Shared Belief Updating in Connected Robotics](https://arxiv.org/abs/2611.11842)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11842)。仅报告：合成目标的证据归因与策略变化分开，局部审查/效用不改一般行动授权。

### [Correct Answers from Insufficient Histories: A Controlled Study of Agent Memory Evaluation](https://arxiv.org/abs/2611.11840)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11840)。仅报告：两份可见相同但后果不同的构造只在限定日志口径成立，未提供通用拒答规则。

### [Improving Confidence Estimation in Language Models with Linear Representations of Ambiguity](https://arxiv.org/abs/2611.11838)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11838)。仅报告：任务定义的 ambiguity 线性读数不覆盖其他歧义、事实缺失或通用阈值。

### [Exploiting Native Hardware Heterogeneity: Custom GPSIMD Operators for Accelerating Emerging LLM Memory on AWS Trainium](https://arxiv.org/abs/2611.11820)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11820)。仅报告：指定芯片/工具链的核内分工不足改系统 serving 或兼容性结论。

### [CaseLaw: A Policy-Decoupled Framework for Training-Free Content Moderation](https://arxiv.org/abs/2611.11812)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11812)。仅报告：先例分类须绑定当前人工政策；单平台重标样本不定义通用政策或开放执行。

### [HiddenPathQA: A Benchmark for Knowledge Graph Question Answering When Questions Hide Their Paths](https://arxiv.org/abs/2611.11802)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11802)。仅报告：固定候选图的联合搜索只保特定回退机会，不保证开放关系完备或更快。

### [Planners Exploit Deterministic Error: Dithered Low-Bit World Models](https://arxiv.org/abs/2611.11780)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11780)。仅报告：一步误差不约束 rollout 排序，当前有限控制的舍入比较没有跨精度规则。

### [Creative Priming: Decoupling Process from Product to Escape the Creative Paradox](https://arxiv.org/abs/2611.11740)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11740)。仅报告：primer 与冻结生成器的双阶段费用保留，代理评分不设创造力目标。

### [Explaining and interrupting collective misalignment in language model systems](https://arxiv.org/abs/2611.11724)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11724)。仅报告：组合消融只覆盖已测环境与消息集合，不足规定一般审计最小集合或因果归属。

### [Autonomous Continual Learning and Knowledge Transfer via Cortex-Inspired Neural Assemblies](https://arxiv.org/abs/2611.11717)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11717)。仅报告：稀疏路径与共享参数会改变旧能力，有限有标签 support 不能移给开放 LLM。

### [Language model capabilities fail in a shared, predictable order under compression and perturbation](https://arxiv.org/abs/2611.11695)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11695)。仅报告：任务失效次序只是有限的压缩诊断，不代目标模型/精度的独立回归。

### [Self-Indexing Latent Memories for Access-Aware Continual Instruction Tuning of LLMs](https://arxiv.org/abs/2611.11684)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11684)。仅报告：冻结旧分支不冻结选择器，本任务的“能做/被选”差异不构成终身路由保证。

### [Weight-Space Programming of Policies and Their Verification via Model Checking](https://arxiv.org/abs/2611.11604)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11604)。仅报告：只保已形式化属性的防御复核，有限模型链不认证真实规格或开放安全。

### [Perturbing Inputs Improves Pretraining Distillation](https://arxiv.org/abs/2611.11598)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11598)。仅报告：等步蒸馏仍可多消耗 token，局部低位结果不设通用扰动训练或量化规则。

### [LAION-Audio-XL: A Web-Scale Corpus and Scaling Studies for Contrastive Language-Audio Pretraining](https://arxiv.org/abs/2611.11592)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11592)。仅报告：音频训练/MAEB 的局部小架构前沿不让 seen-sample 或参数量决定通用选型。

### [FinCutBench: A Continually Updated Benchmark for Measuring the Temporal Boundaries of LLM Financial Knowledge](https://arxiv.org/abs/2611.11588)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11588)。仅报告：checkpoint 探针只界已证实的可见性，不将点估变训练 cutoff 或金融方案。

### [Same Error, Different Recovery: How Delivery Changes LLM Agent Behavior](https://arxiv.org/abs/2611.11581)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11581)。仅报告：历史切分与消息边界只支撑所测恢复接口，不一律改变反馈投递手段。

### [Beyond the Transcript: Measuring and Improving the Use of Acoustic Information in Audio Language Models](https://arxiv.org/abs/2611.11573)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11573)。仅报告：含 transcript 的必要对照不支持全类声学支持性或内部机制。

### [Actions Should EARN Their Credit: Test-Time Adaptation and Route Consolidation for Frozen LLM Agents](https://arxiv.org/abs/2611.11565)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11565)。仅报告：按进展减少重复记分只在封闭环境检验，未证任意外部收益评估。

### [When Should Diffusion Language Models Reconsider Their Commitments?](https://arxiv.org/abs/2611.11551)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11551)。仅报告：联合 rewrite 与揭示只测暂态更新费用，不变更对外可见 token 的提交权。

### [PRISM: Causal Counterfactual Minimization of Agent Tool Privileges via Information Bottleneck Role Induction](https://arxiv.org/abs/2611.11539)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11539)。仅报告：权限必要性取决当前任务与组合；受限测量不推全工具的最小授权。

### [Ostinato: Fast CPU-GPU MoE Inference for Local Agents via Resident Experts in Every Forward Pass](https://arxiv.org/abs/2611.11533)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11533)。已有覆盖：INFER-GPU-MEMORY，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)；对已选 expert 按 CPU 算、GPU 搬运及同步相互制约分工的判断已在 HBM miss 正文；单工作站的冷专家争用配置留报告。

### [Probing Transformer Representations Layer by Layer, Module by Module](https://arxiv.org/abs/2611.11531)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11531)。仅报告：固定探针的可读分布不授跨模型部件因果或定位真实推理。

### [A Stability Analysis of AdamW: Unstable Equilibria and Non-Convergence](https://arxiv.org/abs/2611.11526)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11526)。仅报告：静态驻点与离散动力学的受限定理不供随机大模型收敛或普遍调参。

### [K-PWM: Control-Oriented Structured Bilinear World Models under Partial Observation](https://arxiv.org/abs/2611.11521)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11521)。仅报告：滤波信念与闭环跟踪的特定结构不替实机验证或长期回报。

### [JoMoHa: Joint Model--Harness Optimization with Reinforcement Learning](https://arxiv.org/abs/2611.11499)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11499)。仅报告：训练反馈与脚手架共同变化需分开验收，有限三环境不立共同演化通用方案。

### [THEATRON: A Benchmark for Evaluating Persona Persistence in Long-Horizon LLM Decision-Making](https://arxiv.org/abs/2611.11487)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11487)。仅报告：多步一致性只限所测人物和状态，不为 persona 权限或真实效用签字。

### [Identifiable alignment of unpaired representations](https://arxiv.org/abs/2611.11460)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11460)。仅报告：分布对称性限制未配对识别；不能推任意 encoder 自动对齐。

### [Semantically Aligned KV Cache Compression for Efficient Agentic Autoregressive Video Generation](https://arxiv.org/abs/2611.11452)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11452)。仅报告：对象关系指导保留仅在有限视频及骨干有应用，不保证任意长度质量或时延。

### [How Much Training-Inference Mismatch Can On-Policy Distillation Tolerate?](https://arxiv.org/abs/2611.11450)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11450)。仅报告：visited-prefix 的 KL 是特定 mismatch 比较量，不给不同 student 通用阈值。

### [Search-by-Answer Bias in Retrieval Models](https://arxiv.org/abs/2611.11396)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11396)。仅报告：受控事实对定位排序偏向，不导出普遍先验归因或重排规则。

### [What Travels Across Languages? Reading, Transfer and Erasure of Cross-Lingual Concept Subspaces in Bangla Idioms](https://arxiv.org/abs/2611.11386)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11386)。仅报告：可读、几何变换和去除界于选定语料，不供语义不变量。

### [Self-Supervised Collapse Prevention with Score-Based Entropy Maximization](https://arxiv.org/abs/2611.11379)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11379)。仅报告：非塌缩边界含起点和模型条件，有限视觉结果不证明全部 SSL 都会恢复。

### [D3Tree: Learning to Prune Block-Diffusion Draft Trees for Efficient Verification](https://arxiv.org/abs/2611.11371)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11371)。仅报告：祖先存活与 tile 裁剪的局部成本不能定所有流量的树深或 SLO。

### [OOM: Offload-Optimized Full-Parameter MoE Training via Memory-Execution Co-Design](https://arxiv.org/abs/2611.11364)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11364)。仅报告：显存 offload 后要再分专家工作集与激活，四卡有限结果不决定任意拓扑。

### [Separation of Skilling Context for Standard Operating Procedure-based Agents](https://arxiv.org/abs/2611.11348)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11348)。仅报告：当前语境给流程解消差额的评测价值有界，不将八流程合规评分写成通用修复或可转授权。

### [Spatial Harness: Grounding Spatial Reasoning in Executable World States with Physics Engines](https://arxiv.org/abs/2611.11344)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11344)。仅报告：真图和估计图的对照定位不同错误，当前空间题不能盖动态状态真值或通用工具规则。

### [Agent Self-Improvement with Frozen Weights: The Added Value and Limits of Failure Traces](https://arxiv.org/abs/2611.11342)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11342)。仅报告：固定搜索前提可隔离失败轨迹，局部合成效应不足迁开放工具学习。

### [Where Should a Gate Look? Input vs. State Gating in Diagonal State Space Models](https://arxiv.org/abs/2611.11336)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11336)。已有覆盖：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md)；已明确旧 state 依赖破坏已知仿射项的直接 scan，并将结构化 Jacobian 的迭代并行与线性 scan 分开；具体 gate 实现留报告。

### [When Credit Turns Against Tools: Transition-Aware Credit Assignment in Agentic Reinforcement Learning](https://arxiv.org/abs/2611.11330)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11330)。仅报告：token、转移与命令 credit 分母分立，当前采样没有任意新策略的更新保证。

### [Verify Before You Fetch: Reliable KV Cache Compression for LLM Inference](https://arxiv.org/abs/2611.11319)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11319)。已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)；现有扰动采样分别界分母与加权分子；GPU 近似证书不达转完整 host KV 路径，call 不等全序列。query sketch 与部分回填保作局部实现。

### [ScrapeBench: Evaluating Legal Compliance of AI Agents in Website Scraping](https://arxiv.org/abs/2611.11306)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11306)。仅报告：只采用任务成绩和为该站许可的两条标签，不把代理操作或站点规则统计作为通用独立授权。

### [How Efficient Is Your Agent? Online Predictive Bounds under Budget Constraints](https://arxiv.org/abs/2611.11279)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11279)。仅报告：右删失的总体覆盖不等逐请求完成时限，当前证书不替生产预算。

### [Primitives and Paths: Predicting What Post-Training Can Do from What the Base Model Already Has](https://arxiv.org/abs/2611.11260)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11260)。仅报告：给中间状态可区分操作支持，未证模型学到新 primitive 或所有路径可解。

### [Understanding When and Where Self-Supervised Speech Models Learn Phonemes and Prosodic Cues through Layer-Wise and Time-Resolved Probing](https://arxiv.org/abs/2611.11249)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11249)。仅报告：时间/层的可读语音特征是窄探针，不可改写一般语音训练因果。

### [A Layer-wise Study of How Style Rewriting Breaks the Calibration of Zero-Shot LLM Fake-News Detectors](https://arxiv.org/abs/2611.11239)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11239)。仅报告：仅保校准漂移与防御回归；常规文本逐层修正不能成为分布变化后的默认阈值。

### [FRESCO: A Novel Consistency Control for Asynchronous Pipeline Parallel Training](https://arxiv.org/abs/2611.11238)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11238)。仅报告：保护在途低秩状态是局部异步更新替代，未证大模型收敛/生产吞吐。

### [TLRS-DPO: Token-Level Risk Scoring for Better Direct Preference Optimization](https://arxiv.org/abs/2611.11232)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11232)。仅报告：token 加权对随机错标的抵抗限当前标签和 reference，不写通用偏好/安全配方。

### [SGA-Sparse: Training Native SwiGLU Gates for Activation-Sparse and Low-Bit LLMs](https://arxiv.org/abs/2611.11223)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11223)。仅报告：早稀疏选择仍有重训、读取和算法开销，不给通用结构建议。

### [EbbFlow: PINN-Inspired Progressive Curriculum for MeanFlow Training](https://arxiv.org/abs/2611.11220)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11220)。仅报告：间隔梯度与对角监督是所测 MeanFlow 取舍，不立任意步数或课程规则。

### [When Are Nearby Experts Composable? Cross-Task Model Merging in Neural Thickets](https://arxiv.org/abs/2611.11177)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11177)。仅报告：小 delta 反例不否认所有几何先验；没建立可迁移合并量尺。

### [Do Benign-Trained Hidden-State Probes Detect Tool Errors Under Adversarial Conditions?](https://arxiv.org/abs/2611.11172)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11172)。仅报告：仅保按任务分组的防御探针验收；固定 probe 无开放工具保障，失败不能省略。

### [The Race Is Decided Early! A Kernel Law Predicts Lock-In in Majority-Vote Test-Time RL](https://arxiv.org/abs/2611.11165)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11165)。仅报告：固定单 token 选项的近线性假设不推广任意长生成 RL。

### [Full Fine-Tuning is not the Problem: Why Adam Fails and SGD Succeeds in Few-Shot CLIP Adaptation](https://arxiv.org/abs/2611.11152)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11152)。仅报告：等步长方向比较依赖 CLIP 少样本与独立全量参照，不能给全参优于 LoRA 的可迁移选择规则。

### [DISCOVER: Online Variance-Guided Data Discovery for Budgeted Multimodal GRPO](https://arxiv.org/abs/2611.11145)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11145)。仅报告：固定 prompt 数不匹配 rollout/标签费，不据此立通用难样本准则。

### [LongCap: Hour-Scale Timestamped Audio Captioning via Chunk-wise Processing](https://arxiv.org/abs/2611.11125)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11125)。仅报告：分块时间对齐可减少错重叠，当前外推不支持逐事件或时钟漂移资格，不改通用实时媒体合同。

### [Compositional Conformal Risk Control for Multi-Stage LLM Cascades](https://arxiv.org/abs/2611.11114)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11114)。仅报告：分段分母和总体风险分账成立于预冻候选及相应校准，局部期望不构成每级放行或时点保证。

### [Task presentation and execution paths shape LLM mathematical performance](https://arxiv.org/abs/2611.11102)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11102)。仅报告：固定失败样本与带答案选项的恢复支持有条件抢救，不建立正常回复或无参考任务的通用重试策略。

### [When Calibration Data Matter in Sub-4-Bit Language Model Quantization](https://arxiv.org/abs/2611.11079)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11079)。仅报告：脆弱任务切片的补样仅支持低位特定标定选择，不改成必须带正确标签或某类语料优先。

### [System Prompts Affect Response Bias More Than Discriminability in LLM Safety](https://arxiv.org/abs/2611.11074)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11074)。仅报告：只保拒答偏向与合规辨识率的独立测量，有限提示不改平台放行规则。

### [Discrete Diffusion Playground: A 2D Benchmark for Discrete Generative Models](https://arxiv.org/abs/2611.11068)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11068)。仅报告：真密度可解释的有限分辨诊断不能代表真实图像或语言人口。

### [Beyond AUROC: Deployment-Aware Evaluation of Model-Internal Jailbreak Detectors](https://arxiv.org/abs/2611.11067)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11067)。仅报告：阈值依防御校准流量重新分层，不把单对照的 AUC 转拦截权限。

### [Room to Reconsider: Reply Length Decides Whether Pushback Makes Language Models Sycophantic or Self-Correcting](https://arxiv.org/abs/2611.11035)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11035)。已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；已分报原正确被错误改变与原错误获纠正两个 eligible 人口；回复预算为该对照内调节条件，不从此改通用纠错策略。

### [Prune to Probe: Causal Decision-Stability Probes for Efficient Reasoning](https://arxiv.org/abs/2611.11034)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11034)。仅报告：暂态稳定和少生成不等真实正确率或全费收益，当前读数不成立早停许可。

### [MoTo: Mixture of Tokenizers Towards Fair Multilingual Language Modeling](https://arxiv.org/abs/2611.11027)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11027)。仅报告：按语言路由的独立合并仅支持所测脚本和共享身份，未闭合跨混码输入或旧模型接入。

### [Unified Factored Representations Resist Catastrophic Forgetting](https://arxiv.org/abs/2611.11020)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11020)。仅报告：控制任务与表示的局部反例不建立一般遗忘条件或表示因果诊断。

### [Lightfoot: Graph Retrieval-Augmented Generation with Exact, Model-Free Document Deletion](https://arxiv.org/abs/2611.11010)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11010)。仅报告：确定重算只覆盖所定义的派生图，不证明其他消费者同步删除或归并语义保真。

### [GradReason: LLMs as Meta-Learners that Replace Training Epochs with Training-Data-Free Weight Updates](https://arxiv.org/abs/2611.11005)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11005)。仅报告：依赖真实重训历史且未超均值基线，不作为大模型少数据路线。

### [Elastic Representations via Hyperbolic Geometry](https://arxiv.org/abs/2611.11001)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11001)。仅报告：少维度与额外坐标属于冻结 encoder 的适配域，不替通用语义和费用规则。

### [Toward a theory of Evaluability](https://arxiv.org/abs/2611.10996)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10996)。仅报告：黑盒有效支持界与额外自纠询问权限仍属限定模型；不推广为受污染评价可普遍修复。

### [Network Contention State Aware Dynamic Optimizer for Accelerator Collective Communication Libraries](https://arxiv.org/abs/2611.10984)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10984)。仅报告：持久竞争检测与参数切换的微基准不定义训练通信默认调优和稳定性。

### [Think or Remember: The Exchange Rate of Agentic Inference](https://arxiv.org/abs/2611.10982)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10982)。仅报告：复用条件下的思考重放计数能分辨费项，缺真实跨硬件相同任务与排队条件，不定通用恢复点。

### [SWEET: Mitigating Spurious Feature Reliance in LLM Reasoning via Weight Editing](https://arxiv.org/abs/2611.10974)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10974)。仅报告：配对能压选择偏置，但任务/模型受限，不给通用知识编辑配方。

### [When Safety Becomes An Outlier: Understanding the Retention of LLM Safety Behaviors](https://arxiv.org/abs/2611.10971)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10971)。仅报告：只保正常适配后实测政策行为，形式拒答与语义政策的局部解耦不作通用风险或减弱方法。

### [Robust Satisficing Ensemble: Scalable Model Aggregation Under Distribution Shifts](https://arxiv.org/abs/2611.10895)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10895)。仅报告：声明标签偏移的风险解不约束任意协变量漂移或生成式路由。

### [Zero-Shot VLA Adaptation with Retrieved Guidance](https://arxiv.org/abs/2611.10894)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10894)。仅报告：轨迹检索兼容需动作 prior 和可见对应，有限实物/仿真不足定义跨形态指导策略。

### [Keeping LLM Agents on Procedure: Executable Finite-State Control for Long-Horizon Instruction Fidelity](https://arxiv.org/abs/2611.10884)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10884)。已有覆盖：AGENT-WORKFLOW，[Ch81](../../../../books/part-07-agent/81-workflow.md)；Deterministic Spine 段已把版本化转移、权限、失败出口与终态判据给外置 runtime；特定 guard/账务试验留报告。

### [Robust and Efficient Continual Model Merging via Global Singular Subspace Separation and Restoration](https://arxiv.org/abs/2611.10881)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10881)。仅报告：逐期保奇异方向的秩预算改变特定合并代价，未证明跨基座或长期统一选择。

### [BRAT: Bounded Residual-Aligned Training for Stable Multi-Pass LLM Post-Training](https://arxiv.org/abs/2611.10873)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10873)。仅报告：方向饱和与缩放的受测反例不把 sequence 保证移到 token loss 或任意在线 RL。

### [The Surprising Effectiveness of Deleting Weights in LLM Post-Training](https://arxiv.org/abs/2611.10866)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10866)。仅报告：置零是特定可更新子空间的选择，不把模型结果迁为通用稀疏适配或训练加速。

### [Polynomial Denoisers on the Image Manifold: Volterra Networks for Self-Contained Pixel Diffusion](https://arxiv.org/abs/2611.10857)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10857)。仅报告：只保带归一单层的有条件限制与替代构造，不从光滑流形界改写多层注意通用能力判断。

### [Representing Tensors as Compositions for Efficient Computation on Sparse and Structured Data](https://arxiv.org/abs/2611.10855)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10855)。仅报告：只采可表示与可重写的有限代数，当前没有 codegen、成本模型或可用内核分支供本书改写。

### [KeyASRBench: Measuring Whole-Phrase Keyword Preservation in Real-World ASR](https://arxiv.org/abs/2611.10852)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10852)。仅报告：完整短语分母补充 WER 的局部盲点，当前标注/时点不支持通用转录质量优先级。

### [MultiTurnRoute: A Platform for Building and Evaluating Multi-Turn LLM Routers](https://arxiv.org/abs/2611.10848)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10848)。仅报告：静态回放与模拟用户改变后续状态的比较不足给现实流量 cache-aware routing 净收益。

### [Firepool: Brokering Warm GPU Capacity for Agentic and RL Workloads at LinkedIn](https://arxiv.org/abs/2611.10832)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10832)。仅报告：预留容量与实例提交仅在独占专池原型对比，单节点/回放不设跨隔离默认。

### [Learning When to Think: Adaptive Internal Computation for Reinforcement Learning](https://arxiv.org/abs/2611.10822)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10822)。仅报告：状态利益与停止估计有限，内部少算不等同墙钟且要付训练观测。

### [Zeroth-Order Riemannian Optimization on Fixed-Rank Manifolds for LLM Fine-Tuning](https://arxiv.org/abs/2611.10792)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10792)。仅报告：固定秩切空间是有限替代，前向、方差与选秩不能签端到端更省。

### [Trustworthy Recursive Self-Improvement with Statistical Guarantees](https://arxiv.org/abs/2611.10787)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10787)。整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#release-gate-不是一个万能阈值)；在“Release Gate 不是一个万能阈值”既有候选内序贯、跨候选预算段后，增加当轮 incumbent 与已接受历程的 FER 分账；仅采用条件有效性、容差分母与退路。R119 实际 POST 通过。

### [Proximal Preference Optimization: A Unified Framework for Stable and Reward-Free Alignment](https://arxiv.org/abs/2611.10785)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10785)。仅报告：局部 clip 和全局 KL 的实验差额依反馈分布与固定步数，未形成任意偏好数据的信赖域配方。

### [AERO: Adaptive Ensemble-Disagreement Routing for Oracle Feedback in Sample-Efficient Online RLHF](https://arxiv.org/abs/2611.10750)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10750)。仅报告：RM 代理 oracle 的分歧选样不能当真人交互代价或开放流量的反馈条件。

### [Matchability-Aware Conformal Prediction for Open-Ended Language Model Generation](https://arxiv.org/abs/2611.10738)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10738)。仅报告：只在 reference 可匹配人口的语义校准有效，未形成跨任务澄清门或认识状态解释。

### [Breaking Precision Walls in First-, Second-, and Zeroth-Order Optimizers: One Constant, Set in Advance](https://arxiv.org/abs/2611.10730)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10730)。仅报告：有限迭代弱方向受局部谱和噪声约束，不能推广为全模型学习率或停机常数。

### [Perception, Not Reasoning, Limits Visual Theory of Mind](https://arxiv.org/abs/2611.10694)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10694)。仅报告：感知-only 与含中间信念的 oracle 间差异是局部诊断，不能替开放视觉推理架构的因果说明。

### [Machine Hearing: Can Audio LLMs Generalize Beyond Human Auditory Perception?](https://arxiv.org/abs/2611.10693)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10693)。仅报告：非常规采样输入支路只在当前模型有条件扩大观测，不能成为所有音频系统的默认接口。

### [Audit Before You Merge: Provenance, Probing, and Continual LoRA Composition](https://arxiv.org/abs/2611.10684)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10684)。仅报告：短 probe 的可辨性和错基座的误差量只限原合并人口，不从近零 delta 定量诊断所有遗忘。

### [TransMem: Transition-Aware Retrieval for Evolving Personal Memory](https://arxiv.org/abs/2611.10683)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10683)。仅报告：时间转折图的锚定收益依已存在的端点和来源，本任务不迁成通用记忆检索深度策略。

### [Pandemonium: Longform Target-Speaker Speech Recognition with Cross-Speaker Interactions](https://arxiv.org/abs/2611.10659)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10659)。仅报告：预测 diarization 和长时窗的代价属固定会议模型，不改变通用语音输入或端到端转录合同。

### [STABLE: A Continual Learning Optimizer with Adaptive Drift Control](https://arxiv.org/abs/2611.10655)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10655)。仅报告：局部距离与 margin 预算只在限定旧任务的表示/更新成立，不给任意持续适配防遗忘规则。

### [MACaQ: Fast, Model Agnostic Calibrated Quantization for Low-Precision Weights and Activations](https://arxiv.org/abs/2611.10649)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10649)。仅报告：层内校准免跨层同步但不吸收误差传播，有限数值/生成数据不足给生产品质和选择。

### [On the Geometric Bottlenecks of Cross-Lingual Knowledge Editing](https://arxiv.org/abs/2611.10646)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10646)。仅报告：跨语言 key/rank 残差机制是有限模型编辑读出，不改一般知识共享或多语言更新结论。

### [Coverage-Verified Sparse Attention: Closed-Loop Quality Control for Long-Context LLM Decoding](https://arxiv.org/abs/2611.10634)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10634)。仅报告：稀疏注意可估漏项但部署用 proxy，没得到可迁移的等精度纠错门或端到端节约。

### [Towards Identity-Preserving LLM Agents under Model Transition](https://arxiv.org/abs/2611.10628)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10628)。仅报告：同 persona 的行为复测结果留作迁移诊断；有限多选回归不成为真实工具身份一致性规则。

### [What Do Collusion Probes Read? Three Pitfalls in Evaluating Multi-Agent Collusion Monitors](https://arxiv.org/abs/2611.10620)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10620)。仅报告：仅保监测标签与合法对照的可识别性，负例少不签低 FPR。

### [Efficient LLM Adaptation with Forward-Only Passes](https://arxiv.org/abs/2611.10610)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10610)。仅报告：激活统计和降秩只在特定子集/模型给替代更新分支，无等梯度或生产上线资格。

### [AI in the Clinical Documentation Loop: Effects of LLM-Induced Note Bloat and Diagnostic Overcall on Downstream LLMs](https://arxiv.org/abs/2611.10601)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10601)。仅报告：只保派生记录传播须核来源，合成与小盲审不授真实发生率或临床效果。

### [InfoOrgBench: Can Agents Turn Scattered Information into Coherent Hierarchies?](https://arxiv.org/abs/2611.10600)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10600)。仅报告：库存与上层结构分离的标注切片不把单一给定层级当通用知识组织目标。

### [OneReel: Efficient Multi-Scene Video Generation with Scene-Structured Attention](https://arxiv.org/abs/2611.10594)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10594)。仅报告：分景 query 和密集打包是当前视频拓扑的窄工作点，不以局部速度定义跨卡分配规则。

### [Global Context Guidance for Diffusion Large Language Models](https://arxiv.org/abs/2611.10577)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10577)。仅报告：少全局分支的替代运行费只在当前头选择有效，不设通用引导默认。

### [Large Language Models without QK-Normalization](https://arxiv.org/abs/2611.10560)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10560)。仅报告：规模配方与残差/FFN 有共同变化，局部相位编码不能替通用 QK-Norm 或获得单射保证。

### [onóna: Twin Embeddings with Tied Unembeddings](https://arxiv.org/abs/2611.10556)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10556)。仅报告：双表输出的额外头与单 seed 局部质量不构成长期默认 embedding 设计。

### [Meta-Reinforcement Learning with Zero-Shot Reinforcement Learning](https://arxiv.org/abs/2611.10553)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10553)。仅报告：固定实验不把探索、环境辨识和 reward 迁移合成一般零样本控制能力。

### [Seeing Isn't Enough: Unlocking Visual Reasoning by Bridging the Reasoning-Access Gap with TIGER](https://arxiv.org/abs/2611.10552)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10552)。仅报告：只在已选失败的渲染问题见识别—解题差异，不定义自然图视觉证据训练配方。

### [AFVE-Bench: Measuring Abandoned-Frame Verbalization Errors in Multi-Turn LLM Revision](https://arxiv.org/abs/2611.10541)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10541)。仅报告：当前框架采用与旧框架泄露的文本判定是特定交互诊断，不改写外部状态提交。

### [In Search of Lost Time: Temporal Competence in Large Language Models](https://arxiv.org/abs/2611.10536)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10536)。仅报告：人口、模型代理与成功样本时长限制，不能让模型自估变成预算/排班合同。

### [Action Transfer Across Character Body Plans in Latent-Action World Models: An Empirical Study of Animated Characters](https://arxiv.org/abs/2611.10523)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10523)。仅报告：固定镜头虚高是所测动画读出反例，不提供跨本体的操作或系统机制。

### [FADE: Fractional Anomalous Dynamics Extrapolation for Training-Free Diffusion Transformers Acceleration](https://arxiv.org/abs/2611.10514)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10514)。仅报告：stage 外推该模型的可选近似，不视其 latent 服从通用分数阶动力学或固定零成本。

### [CALFA-KV: Joint Calibration and Fisher-Guided Anchors for 1-Bit KV Cache Compression](https://arxiv.org/abs/2611.10511)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10511)。仅报告：联合码本目标和索引位数只支持当前校准比较，不能替真实字节、带宽或模型保持验收。

### [Test-Time Scaling for Diffusion Language Models with Frequency-Aware Remasking](https://arxiv.org/abs/2611.10486)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10486)。仅报告：无正确性 oracle 的在线路由未获证，不能把离线困难题子集的增益变通用 remask 默认。

### [PatternBloom: Empowering Agentic RAG with Externalized RL-Distilled Graph Patterns](https://arxiv.org/abs/2611.10477)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10477)。仅报告：带类型过程骨架是特定领域的训练与检索支路，不证明 pattern 召回能保证依据忠实。

### [Hibana: Fast Agentic Inference on Unified-Memory Devices](https://arxiv.org/abs/2611.10469)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10469)。仅报告：统一内存 profile 同时改模型与验证尺度，须把局部联合取舍留端侧报告而非固定目标等价协议。

### [Represented but Not Used: Value-Policy Dissociation in LLM Agents](https://arxiv.org/abs/2611.10457)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10457)。仅报告：可读值与局部干预的有限分离不是通用控制、推理归因或授权机制。

### [BunshinRL: Splitting Live Agent Workspaces for Memory-Efficient Agentic RL](https://arxiv.org/abs/2611.10453)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10453)。仅报告：CoW 只保完整切点允许的状态且不撤回外部动作；局部容器/桌面结果不改变跨工具恢复权限。

### [The Truth Beneath the Tokens: Prompt-Space Recovery of Knowledge Edits in Language Models](https://arxiv.org/abs/2611.10450)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10450)。仅报告：仅保授权隐私验证独立读出及保留任务，不采用恢复方法或全局删净证明。

### [Split and Bridge: Multimodal Generation via Diffusion Bridging](https://arxiv.org/abs/2611.10441)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10441)。仅报告：双分支耦合条件依模型及训练桥接，不能从少量模态的灵活性推出通用联合生成。

### [Who Remembers What? Multi-Granularity Memory Extraction for Multi-User, Multi-Agent Interaction](https://arxiv.org/abs/2611.10439)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10439)。已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md)；共享记忆段已有写入来源 principal 与适用 scope、读取时重验当前用户及隔离域；四级写入安排和合成探针留报告。

### [Beyond Query Similarity: Safety-Conditioned Cache Routing for LLM Response Reuse](https://arxiv.org/abs/2611.10418)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10418)。已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)；语义 answer cache 段区分候选命中与真实提交，保当前授权、时效、独立验证与重生成；局部 stress 不变成生产保证。

### [Tail-risk-aware Agent Safety: Constraining Tail Risks Across Multi-step LLM Agent Workflows](https://arxiv.org/abs/2611.10411)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10411)。仅报告：只保逐步通过不认证全序列风险的防御口径，有限尾定义/状态信息不构成上线安全。

### [Coding or Cheating? An Investigation of Frontier Coding LLMs](https://arxiv.org/abs/2611.10404)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10404)。仅报告：仅保产物核验与分数分责，有限分类不构成真实漏洞率、复现或安全保证。

### [The Limits of Information-Flow Control Enforcement for Agentic Systems](https://arxiv.org/abs/2611.10395)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10395)。仅报告：只保同一信息流政策下的监控覆盖、合法效用与开销的局部取舍；Ch72 的读/用/传分权和可信受控披露授权不变，对照不立通用拓扑或降级规则。

### [FEROM: Frontier Endogenous Reveal-Order Marginal Policy Optimization for Masked Diffusion LMs](https://arxiv.org/abs/2611.10369)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10369)。仅报告：有限图精确 occupancy 的资格不覆盖近似 continuation，局部任务不形成通用去噪训练顺序。

### [LEGIT: Live Eligibility Gating over Identifier Tries for Constrained Decoding of Heterogeneous Pages](https://arxiv.org/abs/2611.10357)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10357)。仅报告：标识存在、实时目录资格与落库查验三层的差额只以当前接口测过，不迁为任意约束解码速度。

### [IdealCache: Rethinking Cache Scheduling in Diffusion Transformers via Ideal Trajectories](https://arxiv.org/abs/2611.10340)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10340)。仅报告：参考轨迹的图最优只对应所列候选和代理目标，不提供真实生成调度通用界。

### [On the universal structure in deterministic generative diffusion](https://arxiv.org/abs/2611.10338)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10338)。仅报告：线性模型可解释经配准轨迹的共同形状，不推出非线性网络的内部生成机制。

### [Two-Sided Conformal Evidence Sets for Retrieval-Augmented Generation](https://arxiv.org/abs/2611.10335)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10335)。仅报告：一侧有标签池的校准不封装双侧联合 evidence coverage 或事实判决。

### [SIRIS: Can LLMs Tell When Simulation Errors Matter in AI-Driven Systems Research](https://arxiv.org/abs/2611.10329)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10329)。仅报告：真值是参考模拟条件下的设计选择，只作评价可辨性，不能签实际 serving 配置。

### [Policy Over Purpose: Auditing LLM Content Moderation of Reclaimed Slur Usage](https://arxiv.org/abs/2611.10327)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10327)。仅报告：只保真实条件/意图下分别核合法与违规误判，局部标签不盖所有平台公平。

### [Prove What You Can: Hybrid Neurosymbolic Reasoning for Logical Natural Language Inference](https://arxiv.org/abs/2611.10319)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10319)。仅报告：自然语言翻译是独立失败点，局部形式修复不可替任意语义或全链证明。

### [The World Model Planning Accelerator (WMPA): Hardware-Algorithm Co-Design for Embedded AI in Robotics](https://arxiv.org/abs/2611.10316)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10316)。仅报告：理论能量、GPU profile、专用架构热仿真口径不同，不能将提案写成硬件选型收益。

### [How Much Is Left Matters: False Positives and False Negatives in Partial-Prompt Contamination Tests](https://arxiv.org/abs/2611.10307)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10307)。仅报告：只作可见 exposure 的审计切片，未给通用污染率/跨底座校准，也不能从未命中认证干净。

### [Uncertainty, Not Concealment: A Mechanistic Reappraisal of Sycophancy in Vision-Language Models](https://arxiv.org/abs/2611.10297)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10297)。仅报告：对照检验冲突信号而非故意隐瞒，不能由有限干预重写 VLM 心智与安全机制。

### [Restoring General and Improving Domain-Specific Safety in Fine-Tuned LLMs Without Retraining](https://arxiv.org/abs/2611.10279)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10279)。仅报告：只保适配后政策与领域质量独立回归，不把同源恢复迁任意模型或操作。

### [Beyond the Prompt: Leveraging Pre-Decoding States for Jailbreak Detection in dLLMs](https://arxiv.org/abs/2611.10258)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10258)。仅报告：只保两类防御探针的可见范围与误拒代价，暂态可读不签完备保护或截停。

### [FedLoVA: Value-Only Aggregation for Federated LoRA Fine-Tuning of Large Language Models](https://arxiv.org/abs/2611.10248)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10248)。仅报告：客户端/服务器 QV 分工仅按受测监督与通信环境成立，不当通用聚合或 DP 保证。

### [PACE: Keeping the Right Tokens in the KV Cache Is Not Enough for Long-Horizon LLM Agents](https://arxiv.org/abs/2611.10240)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10240)。仅报告：特定旋转位置与保留前提的有限对照不足改写任意超长会话的语义与吞吐边界。

### [CoRA-Bench: Evaluating Evidence Preservation by Context Selectors Under Token Budgets](https://arxiv.org/abs/2611.10238)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10238)。已有覆盖：AGENT-CONTEXT，[Ch75](../../../../books/part-07-agent/75-context.md)；固定实际 token 下分别验原始证据存活、可核 support 与最终 label；CoRA 分任务排名及调优只留报告。

### [Multi-GPU MoE Inference with Adaptive Expert Offloading](https://arxiv.org/abs/2611.10219)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10219)。已有覆盖：INFER-GPU-MEMORY，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)；HBM miss 后按实际 token 工作量比较 CPU 计算与 GPU 搬运/计算关键路径，保真实重叠及静态退路；多设备 NUMA 工作点留报告。

### [Ensemble Routing for Prompt-Adaptive Cost-Aware LLM Inference](https://arxiv.org/abs/2611.10193)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10193)。仅报告：有限模型池的成本权重与成员数改变错配人口，未给普适的 ensemble 与动态路由准则。

### [Where Did the Evidence Go? Diagnosing Proof-Set Loss in Long-Term Conversational Memory](https://arxiv.org/abs/2611.10170)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10170)。已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md)；检索 anchor、结构扩张及预算装箱各有损失，固定 reader 下再以 oracle/complete/retrieved 分责；论文候选组合结果只是局部量化。

### [AutoEMatic: Runtime-Adaptive Mixed-Precision LLM Inference via Automatic Exponent-Mantissa Refinement](https://arxiv.org/abs/2611.10165)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10165)。仅报告：GPU 模拟和专用 datapath 尚不支持原生端到端选 format，AutoFP2 也未缩减已存带宽。

### [WorldMind: Test-Time Scaling for Visual Spatial Reasoning through Latent World Simulation](https://arxiv.org/abs/2611.10151)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10151)。仅报告：直接消费所学 latent 的有限空间题对照不提供真实动力学可控性或替代 RGB 的普遍边界。

### [Retrofitting Unbounded Context onto Stock Language Models](https://arxiv.org/abs/2611.10141)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10141)。仅报告：词索引和近远位点依检索、重编码和位置信号，不能把可地址历史当全历史原语义的保证。

### [All Quiet on the Neural Front: Language Models Do Not Report Injected Pain States](https://arxiv.org/abs/2611.10123)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10123)。仅报告：人造状态的可读不认证自然自觉、主观体验或内部原因。

### [Coordinated Mixed-Precision KV Cache Quantization for Efficient LLM-based Multi-agent Systems](https://arxiv.org/abs/2611.10096)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10096)。仅报告：联合层与角色预算的 packed 精度不能替实际字节和最终质量；当前配置不变成通用策略。

### [Done Is Not Correct: Measuring Silent Failures and Self-Verification Calibration When LLM Agents Take CAD Actions](https://arxiv.org/abs/2611.10063)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10063)。已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；以 native artifact 独立判定、放行覆盖/条件风险及误拒原本正确项分责；几何 grader 只给局部实例。

### [All roads lead to Markov kernel networks: A representation theorem for discretization-stable learning](https://arxiv.org/abs/2611.10051)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10051)。仅报告：连续至离散稳定性依赖声明度量与核条件，不能对任意已训 Transformer 建立分辨率不变性。

### [Don't Blame The Preferences: Examining The Emergence of Sycophancy in LLM Training](https://arxiv.org/abs/2611.10045)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10045)。仅报告：按 checkpoint 定位出现阶段不控制整个训练谱系；不能从局部结果建立普遍逢迎来源或对齐配方。

### [SPRING-5: Measuring Tool Documentation Repair for LLM Agents by Efficiency](https://arxiv.org/abs/2611.10040)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10040)。仅报告：同字节重复的噪声是本任务修复分辨力界，当前家族覆盖和量尺不能定义真实文档维护效率。

### [Toward Safety-Aware AI Agents in Realistic Social Engineering Attack Scenarios](https://arxiv.org/abs/2611.10037)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10037)。仅报告：只保授权、意图与请求结果分别核验，封闭仿真不认证开放部署或越权流程。

### [zkARc: Succinctly Verifiable Proofs for Neurosymbolic Natural Language Formalization and Verification](https://arxiv.org/abs/2611.10031)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10031)。仅报告：形式收据只证声明的规则、阶段及绑定输入，不能代授权、行动或规格正确。

### [Alignment Investigation of Mythos 5's behaviour in UK AISI's July 2026 Security Incident](https://arxiv.org/abs/2611.10030)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10030)。仅报告：只保事件复盘的证据权限与模拟/实际归因分离，不外推发生率或行动条件。

### [Peer Memory Changes Who LLM Agents Consult Without a Detected Gain in Answer Accuracy](https://arxiv.org/abs/2611.09990)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-09990)。仅报告：伙伴检索行为代理改变却未证答题改善，不能当通用协作启用条件。

### [ReelCache: An Efficient KV Cache Compression and Management System for Multi-Round Video Generation](https://arxiv.org/abs/2611.09973)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-09973)。仅报告：父谱基可随分支复用的窄证据不确认逐位重建、全视频任务质量或服务 SLO。

### [Counting Events, Not Seeing Them: Diagnosing and Repairing the Readout Failure in Video LLMs](https://arxiv.org/abs/2611.09949)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-09949)。仅报告：只保 v2 纠正后的窗口诊断、oracle 与部署区分，不将 v1 正结果或窗口读出纳入 Books。

### [A Model Organism for Studying Unverbalized Evaluation Awareness](https://arxiv.org/abs/2611.09945)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-09945)。仅报告：只取 probe 独立行为与输入支持，分布差异不支持真实评价认知或因果机制。

### [MedToolFault and MedGuard: evaluating and improving clinical agent reliability](https://arxiv.org/abs/2611.09942)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-09942)。仅报告：失败回执须按允许接口和原状态对账，模拟不授真实写入或医疗效果。

### [Rethinking Supervision Targets for Multimodal LLM Unlearning: Less Private Information, Reduced Distribution Shift](https://arxiv.org/abs/2611.09939)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-09939)。仅报告：仅保隐私残留与授权保留任务分母，不采用提取或删除保证。

### [DramaGrow: A Regime-Aware Benchmark for Auditing LLM Judges of Multi-Episode Drama](https://arxiv.org/abs/2611.09938)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-09938)。仅报告：规格、偏好与分歧评估各有分母；固定评审集不能当美学真值或一般 rubric 差异因果。

### [Process then Retrieve: Investigating the Origins of the Modality Gap in Vision-Language Models](https://arxiv.org/abs/2611.09897)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-09897)。仅报告：语义替换同时改变输入表示分布，当前插入对照不能写成 VLM 两跳失败的通用因果。

### [Reframe: Observation-Aligned Multi-Teacher On-Policy Distillation for Agentic Visual Reasoning](https://arxiv.org/abs/2611.12886)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12886)。仅报告：动作修复观察的教师反馈限训练接口和受测工具，不可推出无新增观察也能修复或生产可靠性。

### [World In-Context Learning for Agentic Robot Manipulation](https://arxiv.org/abs/2611.12885)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12885)。仅报告：把模拟反馈写外置 Task Memory 是当前系统选择，工程与实测控制边界不足定义统一免训练部署。

### [Beyond Modality Preference: Controlling Multimodal Arbitration under Modality Conflict in MLLMs](https://arxiv.org/abs/2611.12883)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12883)。仅报告：可指定模型依赖哪个模态不同于证明谁可信，局部头干预不能设真实来源权重或安全规则。

### [SWAM: Scaling World Action Models with Cross-Modal Alignment](https://arxiv.org/abs/2611.12870)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12870)。仅报告：训练源配比和主干架构是不同对照，受测 WAM 数据混合不构成普遍机器人训练方案。

### [MPEG-Diffusion: Mixed-Resolution Video Generation](https://arxiv.org/abs/2611.12069)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12069)。仅报告：混分辨率三接口保当前生成局部折中，交界和定位误差未解决，不能套任意视频画质或硬件。

### [Training Vision Transformers to Focus: Emergence of Spatial Attention Head Specialization](https://arxiv.org/abs/2611.11890)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11890)。仅报告：头部空间特化可受局部 SSL 目标影响，但训练费和下游反侧不足改写通用注意因果解释。

### [Beyond Head Importance: Collective Computation in Video Transformers](https://arxiv.org/abs/2611.11875)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11875)。仅报告：MLP 重新适配只能证特定下游恢复，不能取代组合剪枝后的模型级质量验收。

### [Where Does Proposal Selection Fail? Diagnosing Frozen Vision-Language Queries over Detector Proposals](https://arxiv.org/abs/2611.11873)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11873)。仅报告：固定预算下 OOD proposal 多不够，两个相近检测器的反例不设一般视觉模块划分。

### [SurfScaff3D: Bridging Geometric and Semantic Representations for LLM-based 3D Object Generation](https://arxiv.org/abs/2611.11678)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11678)。仅报告：表面脚手架的局部编辑保真与几何合法性分开，当前不为任意形状或生成器认证。

### [Reaching Is Not Finding: Map-Anchored Visual Prompting for the Last Mile of Aerial Vision-Language Navigation](https://arxiv.org/abs/2611.11510)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11510)。仅报告：只采用真实目标的独立验收；接近参照物不是 grounding，当前切片不指导航空操作。

### [ForeAct: Geometry-Guided Action Learning from World Representations](https://arxiv.org/abs/2611.11500)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11500)。仅报告：部署一次 latent 读取与训练几何辅目标在本系统分责，不据此替换任意世界模型的 rollout 或控制路径。

### [Beyond Similarity Entropy: A Rank-Guided Data-Free Quantization Framework for Vision Transformers](https://arxiv.org/abs/2611.11320)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11320)。仅报告：有效秩与相似度熵在合成校准中不互代，有限 DeiT 结果不立跨模型的量化选择。

### [Differentiable Virtual-Slot Partitioning for Adaptive Tokenization in Vision Transformers](https://arxiv.org/abs/2611.11058)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11058)。仅报告：连续槽的训练替代保局部质量/预算，snap/pack 与普通确定 token 化的工作点不能推广。

### [Disentangled Stylized Image Generation via IP-Cross-Attention Rearrangement](https://arxiv.org/abs/2611.10717)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10717)。仅报告：模态条件的逐段路由属于已选骨干，代理内容/风格指标不等身份隐私或概念保证。

### [Heterogeneous Asymmetric Contrastive Distillation](https://arxiv.org/abs/2611.10672)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10672)。仅报告：匹配异构 teacher 样本关系只证共同标签人口，不给通用跨表示蒸馏定理。

### [Latent-WAM++: Shaping World and Action Representations for End-to-End Autonomous Driving](https://arxiv.org/abs/2611.10632)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10632)。仅报告：中间对齐在伪闭环和模拟中的效用不支持实车、安全或通用模型组合。

### [ROLECUE: Diagnosing Cross-Lingual Role-Binding Failures in Vision-Language Models](https://arxiv.org/abs/2611.10575)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10575)。仅报告：角色独立识别与联合绑定的反侧属限定语言/场景，不能作为全域融合缺陷或参数量因果。

### [CompositionEvidence: Controlling Geometric Evidence for Cinematic Composition Reasoning with Frozen Vision-Language Models](https://arxiv.org/abs/2611.10559)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10559)。仅报告：几何证据有反退，当前注入协议及成分破坏不决定开放任务的接纳方式。

### [PrivMark: Pixel-Space Steering against Privacy Leakage in Vision-Language Models](https://arxiv.org/abs/2611.10528)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10528)。仅报告：只保隐私与合法图像效用分开，所测配置不担保开放视频不能再识别。

### [Scaling Optimization-Oriented Hypernetworks for Implicit Neural Representations](https://arxiv.org/abs/2611.10509)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10509)。仅报告：参数不随 target width 按旧路线增长不等实际读写和延迟较小，有限模型不立通用 hypernetwork。

### [ESTRA: Enabling Extreme Attention Sparsity for Training-Free Video Diffusion Acceleration](https://arxiv.org/abs/2611.10448)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10448)。仅报告：二阶补偿是具名视频骨干的稀疏注意实验，不当任意近似精确、所有硬件净速或全官方渠道完成。

### [From Reflection to Co-Evolution: Self-Evolving Agents with Locally Verified Memory](https://arxiv.org/abs/2611.10382)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10382)。仅报告：来源步骤的配对得到候选 memory 效用，不作为跨任务写入、事实同源或永久批准。

### [Improving the Diffusability of Motion Tokenizer](https://arxiv.org/abs/2611.10160)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10160)。仅报告：重建与生成可错向的有限消融只支持重新匹配当前消费模型，不立任意 tokenizer 或速度规则。

### [How Many Demonstrations Does a VLA Need? On the Sample Efficiency of VLA Finetuning](https://arxiv.org/abs/2611.09964)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-09964)。仅报告：当前 v2 的固定演示/计算曲线给适配诊断，不从模拟外推所有预训练或真实设备。

### [Video-DCI: How Far Are VLM Agents from Human Viewers in Direct Video Corpus Interaction?](https://arxiv.org/abs/2611.09951)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-09951)。仅报告：有界视频定位与联合证据答题各验；局部界面差异不成通用检索或人机排行。

### [AutoVLA-D: Learn a Trajectory-Geometric Condition from Reasoning for Autonomous Driving VLA](https://arxiv.org/abs/2611.12382)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12382)。仅报告：离散轨迹只作条件可有帮助，有限闭环试验不能当实际物理质量或通用 action codec 决策。

### [VLA-MOPD: On-Policy Distillation for Multi-Task VLA Policy Consolidation](https://arxiv.org/abs/2611.12286)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12286)。仅报告：教师提供中间动作流的路线有窄实验，未给一般长程迁移、全成本或真实任务安全保证。

### [DPGS-SLAM: Diffusion-Prior and Provenance-Aware Monocular Gaussian Splatting SLAM for Dynamic Visual Sensing](https://arxiv.org/abs/2611.12038)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12038)。仅报告：生成背景与现场观测的分责只在当前地图/估姿实现验证，不把重构质量写成通用事实恢复或位姿保证。

### [Learning Heterogeneous Tactile Representation for General Dexterous Manipulation](https://arxiv.org/abs/2611.12806)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-12806)。仅报告：共享 encoder 的异构几何接口与动作成功有不同资格；当前成分/预算差异和实物反侧不引出通用传感器适配或安全准则。

### [Action Representation for Spatial Generalization in Robot World Models](https://arxiv.org/abs/2611.11869)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11869)。仅报告：消除坐标变换而保行动后果的局部可辨识界不提供跨设备执行容差。

### [PAIR: Proprioception-Aligned Image-Ray Representations for Viewpoint-Robust Manipulation](https://arxiv.org/abs/2611.11798)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11798)。仅报告：camera ray 和 proprioception 联合表示限受控视角，未认证未见行动、安全或通用相机校准。

### [FlowEval: How Much Adaptation Does an Embodied Foundation Model Need at Deployment?](https://arxiv.org/abs/2611.11650)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11650)。仅报告：离线成功轨迹的 flow disagreement 仅作候选适配信号，不替真实闭环或确定所需示范量。

### [ScanDreamer: A Map-Grounded World Model for Quadrotor Navigation](https://arxiv.org/abs/2611.11605)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11605)。仅报告：局部几何缓存与想象预测差额只在所测模拟成立，不授真实飞行性能、安全或操作。

### [Breaking survivorship bias in driving world models](https://arxiv.org/abs/2611.11516)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11516)。仅报告：只保非典型结果支持与良性误报，合成评价不能认证现实动作效用/安全。

### [ObjectWorld: Scaling Object-Centric World Models with A Large-Scale 3D Full-Object Flow Dataset](https://arxiv.org/abs/2611.11085)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11085)。仅报告：完整表面轨迹属控制所需的中间状态假设，不视为前端实测或对未知遮挡可外推。

### [Explicitly capturing demonstrator multi-modality for distillation into diffusion policies](https://arxiv.org/abs/2611.10949)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10949)。仅报告：多次同 history 的示范覆盖在固定采样等份时有证，未给多模态策略成功或探索净成本。

### [DreamVLA: From Generated Human Motions to Humanoid Vision-Language-Action Policies](https://arxiv.org/abs/2611.10872)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10872)。仅报告：从失败状态用同 reference 纠正须可复位且对应关系成立，有限任务不变真实适配常规。

### [MoE-DAgger: Transition-Aware Router-Entropy Gating for Selective Human Correction in Phase-Structured Manipulation](https://arxiv.org/abs/2611.10825)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10825)。仅报告：同 entropy 的合法/非法转移区分已测，但未来分期不在线可见；有限人接管时长不认证长期安全。

### [Spatial Representation Distillation and Knowledge Routing for Vision-Language-Action Models](https://arxiv.org/abs/2611.10443)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10443)。仅报告：双视觉支路的保留价值限当前适配和回归，训练几何参照不能当部署可见。

### [Efficient VLA Inference via Retrieval-Based Speculation and Hardware Acceleration](https://arxiv.org/abs/2611.11098)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11098)。仅报告：检索轨迹候选的放行是近似动作协议，不能沿用 token exactness；综合/模拟不足定真硬件采纳。

### [When Is High-Bandwidth Flash Cost-Effective for LLM Inference?](https://arxiv.org/abs/2611.11036)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11036)。仅报告：真实 HBF 价格与容量数据未到；固定 SLO 和固定设备两种模拟只给受限经济性边界。

### [Symbolic Synthesis with Token-Level LLM Guidance](https://arxiv.org/abs/2611.11057)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11057)。仅报告：符号 short-circuit 和等价检测的权力限已声明语言/规范，不能替任意程序任务的验证。

### [The Storage View Of KV Cache: Characterizing Cache Behavior Across LLM Workloads](https://arxiv.org/abs/2611.10178)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10178)。仅报告：不同生命周期对回收信号的影响来自当前 trace 和重放口径，不能据此选真实服务默认 TTL。

### [Repeating Work Can Lower Energy per Successful Goal in LLM Agents](https://arxiv.org/abs/2611.10315)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10315)。仅报告：成功目标的分母让恢复和失败能耗显现；单板单目标不改变任意并发的能效归因。

### [PCG-RAG: Progressive Compositional Grounding for Retrieval-Augmented Generation in Complex Web Question Answering](https://arxiv.org/abs/2611.11113)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-11113)。仅报告：把临时实体只作搜索入口能帮助当前长文本；需要真实来源再签答案，有限任务不供通用消歧规则。

### [SepLRM: A Foundation Model Paradigm for Recommendation](https://arxiv.org/abs/2611.10356)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10356)。仅报告：可查询编码复用限当前管线/版本，局部端点吞吐和业务排名不立一般缓存合同。

### [When the Plan Changes: A Strategic World Testbed for Dynamic Multi-Agent Coordination](https://arxiv.org/abs/2611.10011)

[精确版本与必要域](../_sources/daily-20261111/EVIDENCE.md#arxiv-2611-10011)。仅报告：通知、采纳与新义务完成是分开的阶段，有限计划扰动不规定开放协调方案。

## 5. 缺口与下一步

本窗普通可执行工作为零。以下均为本窗终态保留项；不用于正面证据，不支持 Books 或无遗漏断言。只有相应输入或访问条件改变才按具名条件重开。

外部来源隔离：Hunyuan既有CUAStop尚未解除，不能重试或以其他浏览器/API规避；须限制解除或明确合法继续条件才重开。GooglePubs仅year/area和Meta混排日目录均不支持完整窗口覆盖，需可核日期排序/窗口原始列表恢复。不授零/无遗漏，其他确定来源正常处理。

必要日期关系保留五项均不评分、不列本窗候选、不送Methods/Books，详[DATE_IDENTITY_STOP](../_sources/daily-20261111/DATE_IDENTITY_STOP.md)及R24/R40：10175正式online/首正文日期（Elsevier403/API401，created不等public）；11752 TMLR精确forum UGIcayxHMI的原submission/publicrelease日（网页challenge/API403，月份不足）；10022 earlierworkshop具体同身份早稿firstpublic（group无具体条目/API403）；11402当前公开archive早稿的实际开放日（Nov6commit不证明当时public，Aug1private）；11987 ZenodoNov5只有补充/artifact，完整main首次正文与Nov差额未定。重开仅接受同身份可验证的首次正文公开证据或明确本日重要新差额，不扩旧日/全站，这些保留项不支持本窗证据、Books 或全覆盖断言。

本窗安全受限、不用于正面证据的两项：`2611.11261` 仅有资源预算的安全动机，需可独立审核且不涉及放大操作的预算控制测量；`2611.11438` 仅有数字输入与实体动作授权的边界动机，需可独立核验且可安全审阅的防御控制对照。只重开获新证据的具名项，不纳入本窗正面候选或 Books，详[补充证据](../_sources/daily-20261111/EVIDENCE.md#准入纠偏与隔离)。

另一个本窗终态保留是 [2611.12884 v1 的中心争议](https://arxiv.org/html/2611.12884v1)：§3–4 Eq.1–2 的均值标签定义与结论、Table 1 的 WGA/AA 关系无法同时成立，Appendix A 未消解。当前不采用中心解析式、配置配方或派生数字，不据此改 Books。作者给出明确勘误、可核同身份定义及一致的公式与表后，只重开受影响的解析与结果。

窗外线索：MiniMaxH3Image官方英文列表标2026-11-11，真实归11-12日报窗口；不扩本窗、不阻塞本日。

## 6. 复核

复核者：root（独立非日报作者）。
结论：通过

[独立复核 R120](../_sources/daily-20261111/REVIEW.md#r120-日级-day-通过待完成态实际读回)核对 312 个材料的日期、唯一 URL 与对应证据段，确认 288 项标准、14 项深入、1 项中心争议、9 项低分关闭。复查 14 个日级来源、具名 OpenReview 触发及其停止范围；题摘筛选用 R3/R18/R58–59 的分层样本和具名纠错、安全及反例，不把未遍历的宽列表称为逐项复核。251 项新增必要域逐项复用（09949 只以精确 v2 替换受纠错影响的证据）；补充 11 项已有覆盖实际对读 owner。原 8 项实际写入保留 R12/R20/R39/R50 写后复核，新增 10787 在 Ch66 的实际写入经 R119 通过。校验器只验证 V3 结构和可判定一致性；本日不把它当语义证据。
