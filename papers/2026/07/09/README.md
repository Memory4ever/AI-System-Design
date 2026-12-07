# Daily Research — 2026-07-09

**规范：** V3
**窗口：** 2026-07-08T09:00:00+08:00 ～ 2026-07-09T09:00:00+08:00
**窗口说明：** 用户明确授权只补遗漏，保留既有候选日期、评分、有效证据及旧小时窗口；不搬移归属，不参考 Weekly。
**补充窗口：** 2026-07-08 ～ 2026-07-08
**冻结候选日期：** [补查前真实原稿](../_sources/daily-20260709/baseline-before-supplement-20261113.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-13T17:59:48+08:00

## 1. 结论

原有10个材料家族及其日期、评分、URL和完整旧§4连续保留，旧有效Source/POST不重做。本轮只检查Jul08北京时间自然日遗漏，当前官方新增3个已独立准入的家族：编码评测的任务有效性纠错、全双工会话与后台深任务分离、模块化预训练的能力profile控制。前两项必要审阅与具体已有覆盖已由同一非作者通过；GRAM限定深入必要、逐字PRE和真实单段保存/实际POST均已通过。官方3项＝1真实整合/1个owner、2具体已有覆盖。另arXiv首批净18及余批72共90项已独立准入/日证，另05936已按同家族重要扩展（非首次）通过身份差额层；当前总表143＝原10+本轮133。新增133项均已取得本轮处置＝52真实整合/20个owner均过actualPOST、75具体已有覆盖、6整项中心争议；正面必要127项，争议不计正面完成。R84日报级独立复核已通过，普通候选必要/Books与共享写位均为0；完成稿的实际保存核验见§6及同一canonical记录。

机构尾层已处理至实际公开目录；arXiv有界主题补检已按实际范围完成，133新增候选的相称必要/Books均已处理至安全处置。DataCite本日登记1171条、保留分类标题422条均仅NAV；首134完整AB已分流，15旧同v1不重复Source/POST，12具体跨日不列确定候选，前N与05936同家族扩展身份层分别保留。另从余288相关标题中仅定点52条补完整AB，R16/R16.1校准39准入/9潜日期H/4N，39已入当前表；不把余标题扩成AB或Methods队列。十二类有界官方标题补检已由同sole R17核，月页不代日公告。当前无Books窄位；已成层不重做，本轮已达合同允许的安全终态；受限来源和争议不因完成标签变成正面覆盖。

## 2. 来源覆盖

详见 [本轮实际入口、停止点与筛选记录](../_sources/daily-20260709/SUPPLEMENT_20261113.md)。以下只授实际暴露范围，不声称全网无遗漏。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Mozilla UA GET news/rss.xml，1385项全日期字段；Jul08四条，2条范围/贡献前关闭、2条入选，正文均恢复 | 已检查 | RSS暴露集合以外不作绝无遗漏保证 |
| SRC-ANTHROPIC | 真GET listing/research/default/2，Sep09→May27，保存23条slug文章卡；Jul09/Jul06夹住Jul08 GRAM，官方概述与技术说明已读 | 已检查 | 无本轮必要正文缺口；原transport24日期命中与23文章抽取已区分 |
| SRC-GOOGLE-AI | Research Blog真page4：Jul15/09/07→Jun10无Jul08；DeepMind真page2八张July卡逐正文定点均Jul14–30；Publications当前页面无历史日级归属 | 受阻 | Google Publications相关历史日级目录无法由年份列表证明完整，隔离不授零 |
| SRC-META-AI | Research GET200仅空壳标题，具名Jul08搜索无返回 | 受阻 | 缺可判本窗的官方历史列表；搜索无命中不授零 |
| SRC-QWEN | 官方重定向后的公开article/retrieval?type=qwen_ai&language=en-US，success/40条无序记录，遍历全部extra.date，无Jul08 | 已检查 | 仅API实际暴露40条；不把空参数的空数组当零发布 |
| SRC-DEEPSEEK | 官网模型研究导航与真实API Docs Updates均已读；发布历史Jul31→Apr24夹住Jul08；/news/退回首页不当目录 | 已检查 | 仅实际研究/模型发布历史暴露范围，不推全渠道零发布 |
| SRC-MOONSHOT | 真Kimi研究博客20日期卡，Jul16 K3/PerceptionBench与Apr20 K2.6夹住窗口 | 已检查 | 当前公开研究目录范围，不以2025 Platform/CLI代替模型研究 |
| SRC-TENCENT-HUNYUAN | 07-05既有CUA平台Stop未解除；不恢复、不换browser/API绕行 | 受阻 | 精确来源历史片隔离；不认定URL/材料违规，不授零或评分 |
| SRC-ZAI | 官方Research当前15卡，Aug14与Jun16夹住窗口 | 已检查 | 当前可见目录范围；更早卡无需扩扫 |
| SRC-BYTEDANCE-SEED | Research五Blog卡Jul20/Jul07夹窗；Publications真实第1/13页20项，Jul23/Jul06夹窗，已越本窗停止 | 已检查 | 仅所列模型/系统主题，无当窗新增 |
| SRC-BAIDU-ERNIE | 原入口跳转新站；官方Research完整当前18条，Nov05与May09夹窗 | 已检查 | 当前Research目录范围，不外推发布渠道完整性 |
| SRC-XIAOMI-MIMO | 官网8篇Paper最新Jun29；15张Blog由实际wrapper暴露iframe进入正文，14模型/系统卡均窗外，材料研发卡AIforScience暂缓 | 已检查 | 月级ASR/TTS为Apr、inference为May已整月窗外，不追日秒；视频日期不作原文日期 |
| SRC-MINIMAX | 英/中文Research均Jul31与Jun09夹窗；Agent Tech Blog当前Sep19起11文章均窗后 | 受阻 | 当前Agent目录不证明更早历史全貌，该历史片需隔离；主体Research可检查 |
| SRC-ARXIV | 合法registered日窗12页1171/末71 next=false仅NAV；官方cs.CL/2026-07月导航可读；1171登记/422分类标题仅NAV；186精确v1完整AB分流为130新事件/15旧/21潜日期H/20N；12官方月分类页按本窗身份交集342个唯一标题有界补检（标题仅NAV） | 受阻 | 130新arXiv事件的相称必要/Books已至安全处置；21潜身份的公告日包络跨日、缺直接日公告，继续精确隔离，不授正面覆盖或全网无遗漏 |

## 3. 候选与判断

以下原10条整行保留，旧公开时段仅按用户授权冻结；新增133条按补充自然日核验。130新arXiv事件（含1同家族重要扩展）的准入/日证见[首批](../_sources/daily-20260709/SUP_SCREEN1_20261113.md)、[余批](../_sources/daily-20260709/SUP_SCREEN2_20261113.md)与[有界补检](../_sources/daily-20260709/SUP_SCREEN3_20261113.md)/同sole R7–8/R13/R16–16.1；其他导航线索不计候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TriRoute](https://arxiv.org/html/2607.06601v1) | 2026-07-09T08:00:00+08:00 ～ 2026-07-09T09:00:00+08:00 | 把 Attention、Expert 与 KV allocation 作为共享预算下的联合路由问题，并暴露 collapse cascade；3 + 3 + 2 = 8 | 深入完成 | 仅报告：MODEL-MOE；缺少可复现 runtime artifact，尚不足以改写通用部署结论 |
| [AgentLens](https://arxiv.org/html/2607.06624v1) | 2026-07-09T08:00:00+08:00 ～ 2026-07-09T09:00:00+08:00 | 将代码 Agent 评测从终局分数扩展为带证据指针的 trajectory review；2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [The Rank-One Corner: How Much Value Equivalence Does a Task Need from a World Model?](https://arxiv.org/html/2607.06640v1) | 2026-07-09T08:00:00+08:00 ～ 2026-07-09T09:00:00+08:00 | 受控实验显示训练目标的维度限制 latent 可安装的 query-closure 方向，而扩大容量不能替代目标覆盖；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Grounding Spatial Relations in Action-Conditioned World Models](https://arxiv.org/html/2607.06925v1) | 2026-07-09T08:00:00+08:00 ～ 2026-07-09T09:00:00+08:00 | 揭示 goal instruction 泄漏会让 dynamics 模型绕过真实 transition learning；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [UP](https://arxiv.org/html/2607.06987v1) | 2026-07-09T08:00:00+08:00 ～ 2026-07-09T09:00:00+08:00 | 将正负 Advantage 的 probability-ratio clipping 拆为不同控制合同；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Voltron](https://arxiv.org/html/2607.07046v1) | 2026-07-09T08:00:00+08:00 ～ 2026-07-09T09:00:00+08:00 | 将异构推理计划从静态映射改为在 token 边界可安全修订的 phase-aware execution plan；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Fractal KV-Cache Archives](https://arxiv.org/html/2607.07144v1) | 2026-07-09T08:00:00+08:00 ～ 2026-07-09T09:00:00+08:00 | 分离 HBM residency 与量化后 symbol stream 的可寻址无损归档；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Sparse Delta Memory](https://arxiv.org/html/2607.07386v1) | 2026-07-09T08:00:00+08:00 ～ 2026-07-09T09:00:00+08:00 | 分离参数拥有的初始状态与请求拥有的在线 delta state；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md) |
| [Single-Rollout Asynchronous Optimization](https://arxiv.org/html/2607.07508v1) | 2026-07-09T08:00:00+08:00 ～ 2026-07-09T09:00:00+08:00 | 用单 rollout critic 与异步样本流重构 RL post-training 的数据和更新节奏；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：TRAIN-PPO，[Ch32](../../../../books/part-04-training-system/32-ppo.md) |
| [STRACE](https://arxiv.org/html/2607.07702v1) | 2026-07-09T08:00:00+08:00 ～ 2026-07-09T09:00:00+08:00 | 用结构先验把 noisy execution trace 转为候选 root-cause attribution；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-TRACE，[Ch69](../../../../books/part-06-ai-infrastructure/69-trace.md) |

| [Separating signal from noise in coding evaluations](https://openai.com/index/separating-signal-from-noise-coding-evaluations/) | 2026-07-08 | task specification与test oracle不一致会污染能力测量，具名audit修正benchmark采用判断；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) specification–oracle与规范强弱审校 |
| [Introducing GPT-Live](https://openai.com/index/introducing-gpt-live/) | 2026-07-08 | 连续听说与慢任务委派分离，不让后台深任务占用会话交互路径；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) full-duplex与前台消费晚知识 |
| [Modular Pretraining Enables Access Control](https://alignment.anthropic.com/2026/modular-pretraining/) | 2026-07-08 | 训练期梯度分责与可移除模块使多能力profile成为独立验收对象；2 + 3 + 2 = 7 | 深入完成 | 整合：TRAIN-PRETRAINING，[Ch28](../../../../books/part-04-training-system/28-pretraining.md) SGTM后多profile组合条件，实际POST通过 |

| [Light-Omni: Reflex over Reasoning in Agentic Video Understanding with Long-Term Memory](https://arxiv.org/abs/2607.05511v1) | 2026-07-08 | 同forward动作门与原query残差检索向量，慢脚本合并与快寻址分离；不以纯latent替代。；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md)，R12实际POST |
| [aiAuthZ: Off-Host, Identity-Bound Authorization for AI Agents](https://arxiv.org/abs/2607.05518v1) | 2026-07-08 | 模型受骗后仍能发effect → 离宿主身份绑定、nonce与参数policy逐调用授权 → 安全边界不能只依赖模型refusal。；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Self-Review Reinforcement Learning (SRRL) with Cross-Episode Memory and Policy Distillation](https://arxiv.org/abs/2607.05541v1) | 2026-07-08 | 稀疏终局reward难保纠错 → 失败触发self-review、跨episode成功记忆与去条件蒸馏 → 分开训练期反思和部署依赖。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Most LLM Conformity Needs No Speaker: Measuring the Speaker-Free Floor in Peer-Pressure Benchmarks](https://arxiv.org/abs/2607.05545v1) | 2026-07-08 | 社会从众分数混入重复错答文本 → 移去speaker而保留答案的配对控制 → 只把超过speaker-free floor的增量归给来源压力。；2 + 1 + 2 = 5 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，R14实际POST |
| [The yes-no bias of large language models reflects answer order and wording, not shifts in moral judgment](https://arxiv.org/abs/2607.05552v1) | 2026-07-08 | yes/no把立场、词与打印顺序混合 → 交叉平衡题式和任意标签 → 二元判定必须先验仪器效应，不能读单问作稳定价值。；2 + 1 + 2 = 5 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，R20实际POST |
| [Narrative World Model: Narratology-Grounded Writer Memory for Long-Form Fiction](https://arxiv.org/abs/2607.05577v1) | 2026-07-08 | 通用实体检索丢叙事知识/事件时点 → typed temporal-state graph和query-conditioned retrieval、固定reader/重建extractor控制 → 显式建模被查询的时序关系。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) construction-v-retrieval/分组件/as-of，typing因果未证 |
| [ResonatorLM: Causal Resonant Field Mixing for Efficient Long-Context Language Modeling](https://arxiv.org/abs/2607.05583v1) | 2026-07-08 | attention随context增长 → 因果阻尼resonator混合替代点积 → 在小型匹配条件比较可复用状态与质量/吞吐。；2 + 2 + 2 = 6 | 争议 | 暂缓：同checkpoint FFT/recurrence相位约定未闭，R15整项中心争议，见§4–5 |
| [Bounded-Memory Parallel Image Pulling for Large Container Images](https://arxiv.org/abs/2607.05596v1) | 2026-07-08 | 并行pull乱序chunk在heap等序 → 按offset落盘并行hash/decompress → 用磁盘seekability换host驻留上界，不能只调下载并发。；2 + 2 + 2 = 6 | 深入完成 | 整合：PLATFORM-PRODUCTION，[Ch73](../../../../books/part-06-ai-infrastructure/73-production-best-practice.md)，R19实际POST |
| [To Retain or to Adapt? Generalizing Continual Learning](https://arxiv.org/abs/2607.05609v1) | 2026-07-08 | 终身保旧目标被当默认最优 → ALE分解旧知识偏置与从零学习transient成本 → 任务时长/漂移决定保留或适应，而非一律最小遗忘。；2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-PRETRAINING，[Ch28 replay目标分责](../../../../books/part-04-training-system/28-pretraining.md)；R22实际POST通过 |
| [A Coin Flip Per Token: Bernoulli Sparse Steering of Large Language Models](https://arxiv.org/abs/2607.05615v1) | 2026-07-08 | dense steering逐token扰动损流畅 → Bernoulli token/block门控与强度/比例联调 → 干预预算须按累计剂量和质量验，而非全时开启。；2 + 1 + 2 = 5 | 深入完成 | 整合：WORLDVIEW-REPRESENTATION，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，R19实际POST |
| [RPAM: A Principled Metric for Evaluating Associations in Language Models with High Predictive Validity in Downstream Outputs](https://arxiv.org/abs/2607.05679v1) | 2026-07-08 | 上游association分数难预测生成偏置 → 相对概率association指标与下游读出配对 → 不用embedding相关直接代表输出行为。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66:1213/2544](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)候选概率事件与实际行为分验；R24 |
| [Beyond Heuristic Tuning: Power-Calibrated LLM Watermarking](https://arxiv.org/abs/2607.05694v1) | 2026-07-08 | watermark调参缺显式power—distortion约束 → 检测power校准与参数选择界 → 保真与可检出性须联合预算。；2 + 2 + 2 = 6 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72 power预算-v校准](../../../../books/part-06-ai-infrastructure/72-security.md)；R25实际POST |
| [LLM-Driven Neural Network Generation with Same-Family Architecture Guidance: Disentangling Transfer and Adaptation](https://arxiv.org/abs/2607.05704v1) | 2026-07-08 | 无约束生成模型修改常无效 → 同family source-guidance配等预算/no-source/direct-copy控制 → 改进选择要区分可执行性、适配和直接复制。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：AGENT-REFLECTION，[Ch80:41/76/81](../../../../books/part-07-agent/80-reflection.md)候选提案/独立效用/全预算；R24 |
| [FourTune: Towards Fully 4-Bit Efficient Post-Training for Diffusion Models](https://arxiv.org/abs/2607.05711v1) | 2026-07-08 | diffusion后训练LoRA仍受激活/梯度显存约束 → W4A4G4加冻结outlier稳态分支/fusedbackward → 低比特训练须joint数值/内存路径。；2 + 3 + 2 = 7 | 深入完成 | 整合：TRAIN-LORA，[Ch30 frozen数值支-v任务支/transpose尺度](../../../../books/part-04-training-system/30-lora.md)；R28实际POST |
| [Retrieving a Set, Not Independent Passages: Set-Level Compatibility Learning for Efficient Set Exploration](https://arxiv.org/abs/2607.05712v1) | 2026-07-08 | 逐passage局部相关不等多跳证据集合兼容 → 完整set-level score、轻explore再cross-rerank → 改变检索对象与监督。；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-RAG，[Ch76 query–set兼容与轻重分工](../../../../books/part-07-agent/76-rag.md)；R25实际POST |
| [Scene Graph Thinking: Reinforcing Structured Visual Reasoning for Multimodal Large Language Models](https://arxiv.org/abs/2607.05716v1) | 2026-07-08 | 图文平铺忽略关系导航 → scenegraph轨迹SFT与node-proxy RLreward → 结构化中间表示/奖励须一起验而不只换benchmark。；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION，[Ch23图节点grounding-vqueryrelevance](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R28实际POST |
| [Nemotron-Labs-Diffusion: A Tri-Mode Language Model Unifying Autoregressive, Diffusion, and Self-Speculation Decoding](https://arxiv.org/abs/2607.05722v1) | 2026-07-08 | AR/diffusion部署取舍固定 → joint目标同架构支持AR、diffusion及draft/AR验证 → 运行模式须随并发与质量选择，不拿tokens/forward当净速。；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24:2706–2782模式/状态/commit](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R27 |
| [VEIL: How Visual Encoding Hijacking Induces Bias In Vision Models](https://arxiv.org/abs/2607.05641v1) | 2026-07-08 | 同信号多种图编码的相似/transfer/扰动联合诊断，单扰动下降不独证shortcut因果。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：WORLDVIEW-REPRESENTATION，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，R18具体NC |
| [Association Restoration Test: Revealing Restorable Shortcuts after Unlearning](https://arxiv.org/abs/2607.05726v1) | 2026-07-08 | 输出稳健/探针可读不等原分类器仍能使用捷径 → ART沿类条件残余方向放大并由原head读出 → 分开表征可读性与功能可恢复性。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：WORLDVIEW-REPRESENTATION，[Ch5:79/113/127–136可读-v消费-v恢复](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)；R27 |
| [Unicode TAG-Block Concealment of Tool-Metadata Payloads in the Model Context Protocol: An Approval-View Fidelity Gap Across Three Independent Server Implementations](https://arxiv.org/abs/2607.05744v1) | 2026-07-08 | 审批可见metadata与下游精确表示可能不一致 → 三个工具管理/分派实现的共享harness验证有限wire/render差额 → 显示忠实与定义更新重批分开核对。；2 + 3 + 2 = 7 | 深入完成 | 整合：AGENT-MCP，[Ch83](../../../../books/part-07-agent/83-mcp.md)，审批段后精确表示绑定；R30实际POST通过 |
| [Two Sides of the Same Coin: Learning the Backdoor to Remove the Backdoor](https://arxiv.org/abs/2607.05748v1) | 2026-07-08 | 刻意学习易学污染以拆分人口 → 较早reference分离末oracle误并的良性target → reference目标/时点与最终artifact分责，低loss不是真恶意。；2 + 1 + 2 = 5 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，BDS后reference分人口段；R30实际POST通过 |
| [When Should LLMs Search? Counterfactual Supervision for Search Routing](https://arxiv.org/abs/2607.05752v1) | 2026-07-08 | 先验query类型不等工具增益 → 配对search/no-search形成三种结果桶、监督两种可执行动作 → 双失败不硬塞路由标签，绑定当前模型/工具预算。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md)，invoke/skip配对增益与双失败人口；R29具体NC |
| [Controlling Tool Use with Heading-Specific Activation Steering](https://arxiv.org/abs/2607.05790v1) | 2026-07-08 | 能线性解码语义不等可控语义 → 标题anchor steering与线性encoding读出分离 → 表示测量须验证可干预方向而非仅probe。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：WORLDVIEW-REPRESENTATION，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，probe/干预/非目标行为分验；R29具体NC |
| [From Passive Retrieval to Active Memory Navigation: Learning to Use Memory as a Structured Action Space](https://arxiv.org/abs/2607.05794v1) | 2026-07-08 | 任意记忆文本难作稳定读取接口 → 四级可回读bank与显式readtools训练query读取policy → 分开bank支持、读策略与终态reward，不冒RL联合学全部writer。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md)，分粒度状态/读取policy与credit分责；R32具体NC |
| [Segmentation before Answering: Pixel Grounding for MLLM Visual Reasoning](https://arxiv.org/abs/2607.05798v1) | 2026-07-08 | bbox含背景且关系不精确 → segmentation mask作为视觉证据接口 → region输入选择需比较证据纯度和任务收益。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，派生ROI/原坐标/实际reader消费；R32具体NC |
| [Quantifying and Expanding the Theoretical Capacity of Late-Interaction Retrieval Models](https://arxiv.org/abs/2607.05803v1) | 2026-07-08 | 固定contextual稀疏预算下exact signed内积有受限表示界 → 先magnitude选winner后乘sign的SignedMaxSim → scorer/tie/index兼容重验，不声称普通MaxSim无负分或不能任何否定。；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md)，SpikeHijack后winner/sign与索引段；R33实际POST |
| [TurnOPD: Making On-Policy Distillation Turn-Aware for Efficient Long-Horizon Agent Training](https://arxiv.org/abs/2607.05804v1) | 2026-07-08 | 多轮蒸馏token加权易被长turn主导 → turn级预算及归一化KL的TurnOPD → 蒸馏单位需匹配交互行为而非仅总token。；2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-SFT，[Ch29](../../../../books/part-04-training-system/29-sft.md)，ManyFaces后horizon-vturnloss分责；R33实际POST |
| [Beyond Refusal: A Same-Lineage Study of Aligned and Abliterated LLMs for Vulnerability Analysis](https://arxiv.org/abs/2607.05842v1) | 2026-07-08 | 安全state效果不等拒答覆盖 → 同谱系公开aligned/abliterated后裔按良性响应覆盖、任务质量和修复gates分验 → prompt/制品混杂与最终执行结果不由低拒答抵销；未测有害响应。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，响应/质量/执行与安全效用分验；R34具体NC |
| [StateFuse: Deterministic Conflict-Preserving Memory for Multi-Agent Systems](https://arxiv.org/abs/2607.05844v1) | 2026-07-08 | 通用summary覆盖矛盾旧事实 → StateFuse区分投影冲突、不变量和correction handle → 更新须保不可覆盖事实与可修正视图。；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md)，分布式段后exact/semantic撤销与投影权限；R37实际POST |
| [Mitigating Factual Hallucination in Large Reasoning Models via Mixed-Mode Advantage Regularization](https://arxiv.org/abs/2607.05861v1) | 2026-07-08 | 同题不同prompt模式的基线人口改变信用 → T/N混合组相对reward引入受限组间偏好 → 明确比较人口/随机归一与选择费，不冒部署模式router或新事实。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md)，local/global比较人口与结构偏好分责；R34具体NC |
| [No Subspace to Track: Non-Identifiability and Optimizer State in Low-Rank Training](https://arxiv.org/abs/2607.05872v1) | 2026-07-08 | 低秩梯度估计被解释为时序差分噪声 → 分离子空间估计噪声与Adam坐标变化 → 压缩优化器须同时验估计器和状态transport。；2 + 3 + 2 = 7 | 深入完成 | 整合：TRAIN-ZERO，[Ch39](../../../../books/part-04-training-system/39-zero.md)，GaLore2后同checkpoint基复测/状态坐标资格；R37实际POST |
| [MatrixFSDP: communication-free matrix optimizers under ZeRO-3 parameter sharding](https://arxiv.org/abs/2607.05895v1) | 2026-07-08 | Muon需完整矩阵与ZeRO3分片冲突 → MatrixFSDP whole-matrix owner让optstep无collective → sharding单位须跟optimizer算子而非仅参数大小。；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：TRAIN-ZERO，[Ch39](../../../../books/part-04-training-system/39-zero.md)，optimizer原子block/raggedowner/生命周期与恢复；R39具体NC |
| [Auditing of Unlearning Algorithms](https://arxiv.org/abs/2607.05898v1) | 2026-07-08 | 忘记指标被当删除保证 → epsilon下界auditor仅证伪 → 审计未发现泄漏不能认证unlearning。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，固定reference/observer与经验下界非证书；R39具体NC |
| [More Convincing, Not More Correct: Self-Play Reward Hacking of Reference-Free LLM Judges](https://arxiv.org/abs/2607.05904v1) | 2026-07-08 | 自奖励同时看到答案易迎合 → judge先blind承诺再读答案 → reward接口须隔离被评分内容引起的目标漂移。；2 + 3 + 2 = 7 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，selfpreference后candidate不可见求解冻结/hiddenaudit；R40实际POST |
| [CMDR: Contextual Multimodal Document Retrieval](https://arxiv.org/abs/2607.05927v1) | 2026-07-08 | 页面切块丢跨模态上下文 → contextual page embedding → RAG检索单位需保页面布局/语境而非独立碎片。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md)，contextualencode-v同文档可区分/窗口与page身份；R39具体NC |
| [SearchEyes: Towards Frontier Multimodal Deep Search Intelligence via Search World Simulation](https://arxiv.org/abs/2607.05943v1) | 2026-07-08 | 合成搜索世界难追踪信用人口 → typedKG/QID receipt共构数据与局部分组 → receipt非真值/同state，privilegedteacher与学生实输分开。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md)；具体承载见§4/R41 |
| [Imagined Rollouts are Kinematic, Not Dynamic: A Diagnosis of Long-Horizon World-Model Failure](https://arxiv.org/abs/2607.05966v1) | 2026-07-08 | 似物理轨迹不等准确动力学 → kinematicnull/frictionsweep诊断 → 需保conditioning、动作与DR斜率差跨零边界。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)；具体承载见§4/R41 |
| [MemDefrag: Latent Memory Defragmentation for Large Language Models](https://arxiv.org/abs/2607.05969v1) | 2026-07-08 | latent片段追加可能读时干扰 → queryattention临时重排/选择与写时prune分开 → 读代理不授永久删除/reader兼容保证。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md)；具体承载见§4/R41 |
| [Propose and Attend: Training-free MLLM Grounding Confidence via Multi-Token Localized Attention](https://arxiv.org/abs/2607.05978v1) | 2026-07-08 | 自提region缺可用置信 → 多输出token的regionattention聚合proxy → attentionrank与真实grounding、物化费用分验。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；具体承载见§4/R41 |
| [Bit2Watt: A Cyber-Physical Vulnerability Exploiting GPU Workloads Across Power and Computing Infrastructures](https://arxiv.org/abs/2607.05993v1) | 2026-07-08 | 租户逻辑device隔离不涵盖共享供电域 → 局部GPU电力链实测衰减/重塑 → 需另验设施物理域，不搬千卡/grid仿真阈值。；2 + 3 + 2 = 7 | 深入完成 | 整合：PLATFORM-MULTI-TENANT，[Ch71](../../../../books/part-06-ai-infrastructure/71-multi-tenant.md)，四隔离平面后共享供电故障域；R43实际POST |
| [Information Limits and Attractor Dynamics in Economies of Frontier LLM Agents: A Pre-Registered Test](https://arxiv.org/abs/2607.06001v1) | 2026-07-08 | 同源agent规模不能推meanfield适用 → toy人口0/9进入可检验regime及吸收/双稳态 → CAP/INCONCLUSIVE不当普遍指数证伪。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：AGENT-MULTI-AGENT，[Ch82](../../../../books/part-07-agent/82-multi-agent.md)，共同信息/条件独立与协作预算；R42具体NC |
| [PolyWorkBench: Benchmarking Multilingual Long-Horizon LLM Agents](https://arxiv.org/abs/2607.06008v1) | 2026-07-08 | 结构partialgrade不等完整多语工作流成功 → 程序/语义双量尺与稀疏harness人口 → 配对语言/完整artifact、预算及分母分别验。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，artifact/语义-v结构/共同人口；R42具体NC |
| [Multi-Channel Spread-Spectrum Code Watermarking](https://arxiv.org/abs/2607.06009v1) | 2026-07-08 | 多通道outercode拟作鲁棒标记 → 通用Python语义及compactcode概率反例 → 行为保持/校验保证共同未闭，隔离不采正面。；2 + 2 + 2 = 6 | 争议 | 暂缓：整家族中心保证争议，Python行为/compact校验反例见§4及§5；R42不授正面必要或Books |
| [Stability Annealing Selects the Implicit Bias of Smoothed Sign Descent: A Rate-Indexed Barrier Path on Separable Data](https://arxiv.org/abs/2607.06013v1) | 2026-07-08 | 稳定floor未必只防数值零 → 相对gradienttail的累计时间退火选择Burg margin切片 → proxy内点结论不直接转Adam/深网schedule。；2 + 2 + 2 = 6 | 深入完成 | 整合：WORLDVIEW-WHY-MODELS-LEARN，[Ch4](../../../../books/part-01-worldview/04-why-models-learn.md)，尺度限制后相对累计时钟/selector；R45实际POST |
| [RoboTALES: Learning Reasoning-Guided Robot Policies via Task-Aligned Simulated Futures](https://arxiv.org/abs/2607.06018v1) | 2026-07-08 | 视频拟真不等动作可用 → actionloss可回传所选video decoder并配语义critic → 梯度边/辅助future与真实actionconditioned闭环分验。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，训练共享state/条件与物理结果分责；R44具体NC |
| [Learn to Pool: Lightweight Fine-Tuning for Flexible Multi-Vector Compression](https://arxiv.org/abs/2607.06036v1) | 2026-07-08 | posthoc压缩未塑encoder可聚合性 → poolinsideforward后的MaxSim loss、detached assignment与多factor训练 → 索引预算进入训练consumer及重建身份。；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md)，compressionfrontier后pooling-aware encoder分支；R45实际POST |
| [BlueMagpie-TTS: A Token-Efficient Tokenizer, Language Model, and TTS for Taiwanese-Accent Code-Switching Speech](https://arxiv.org/abs/2607.06054v1) | 2026-07-08 | 新文本frontend不能直连旧acoustic表示 → 先双freeze桥对齐再全栈joint微调 → 阶段身份/复用与全训练费分验，非始终冻结声学。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，producer/consumer及freeze-vjoint边界；R44具体NC |
| [Scalable Perturbation Learning for Online Self-Supervised Echo State Networks](https://arxiv.org/abs/2607.06079v1) | 2026-07-08 | 在线ESN自监督扰动高方差 → 输入依赖低维objective perturbation → 探索方差按目标/子空间而非只全参数噪声选择。；2 + 2 + 2 = 6 | 深入完成 | 整合：WORLDVIEW-WHY-MODELS-LEARN，[Ch4](../../../../books/part-01-worldview/04-why-models-learn.md)，静态残差恢复与部署映射，R47实际POST |
| [RoME: Robust Mixture of Low-Rank Experts against Multiple Adversarial Perturbations](https://arxiv.org/abs/2607.06109v1) | 2026-07-08 | 单一低秩安全adapter难多威胁 → shared低秩与threat专家路由 → 防御容量与威胁条件联合设计。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MODEL-MOE，[Ch21](../../../../books/part-02-model/21-moe.md)，balanced routing不认证威胁专业化/安全 |
| [x-Prediction Is All You Need:Training-Free Accelerated Generation via Endpoint Decodability](https://arxiv.org/abs/2607.06114v1) | 2026-07-08 | 释放checkpoint加速常需再训练/蒸馏 → affine path的x_t/velocity端点估计与TJS早退，无新增训练 → 选择停止点及残余估计误差而非默认重训decoder。；2 + 2 + 2 = 6 | 争议 | 暂缓：整家族中心H；端点MMSE与ODE终点coupling/早退误差界及clock未闭，见§4/5 |
| [WebRetriever: A Large-Scale Comprehensive Benchmark for Efficient Web Agent Evaluation](https://arxiv.org/abs/2607.06118v1) | 2026-07-08 | 导航成功不等信息提取完成 → NavEval分解web导航/证据获取 → browser-agent判分须检验最终提取合同。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，网络sensor-v终态/提取分别验 |
| [AEGIS: A Mechanism-Guided Defense against Visual Synonym Jailbreaks in Text-to-Image Models](https://arxiv.org/abs/2607.06120v1) | 2026-07-08 | 白盒T2I采样防御不能只复用AR后置过滤 → diffusion head语义收敛guard → 采样阶段控制必须绑定稳定性与内容条件。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，内部方向sensor/干预-v安全效用分验 |
| [Evaluating Fine-Tuning and Metrics for Neural Decompilation of Dart AOT Binaries](https://arxiv.org/abs/2607.06125v1) | 2026-07-08 | Dart AOT反编译fine-tune被当单调有效 → 精确v1呈现配对退步/metric分歧与长度关系 → 代码评价不能以一项代理指标签正确性。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，文本/编译/功能及人口分账 |
| [Tuning-Free Latent Diffusion Models for Ultrahigh-Resolution Image Editing](https://arxiv.org/abs/2607.06136v1) | 2026-07-08 | 高分辨率edit全局/局部预算冲突 → UltraDiffEdit patch全局局部去噪 → 8K编辑需共同约束一致性和局部成本。；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，多尺度参考/原pixel与三patch消费者，R49实际POST |
| [CurateEvo: Data-Curation Evolving for Agentic Post-Training](https://arxiv.org/abs/2607.06140v1) | 2026-07-08 | 静态开发样本难纠正真实失败 → CurateEvo由dev失败选择修复训练样本 → 自改进数据选择policy应由执行证据驱动。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-DATA，[Ch27](../../../../books/part-04-training-system/27-data.md)，recipe/code搜索与独立持出、完整搜索费 |
| [Leveraging Extragradient for Effective Sharpness-Aware Minimization in Deep Learning](https://arxiv.org/abs/2607.06151v1) | 2026-07-08 | SAM双步扰动代价/不稳 → EISAM extragradient分支 → 锐度优化须验额外步与稳定条件。；2 + 1 + 2 = 5 | 争议 | 暂缓：整家族中心H，Eq5/IV-A与Alg1更新identity未闭，见§4/5 |
| [When Does Tool Use Increase the Expressive Power of Finite-Precision Recurrent Models?](https://arxiv.org/abs/2607.06155v1) | 2026-07-08 | 工具使用被当天然通用计算 → 有限状态工具与无界外部tape表达性分离 → agent能力定理须说明外存假设。；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md)，有限接口-v可增长持久读写的形式能力边界，R51实际POST |
| [LLM Agents for Deliberative Collaboration: A Study on Joint Decision Making Under Partial Observability](https://arxiv.org/abs/2607.06157v1) | 2026-07-08 | 多人错误难区分推理不足/信息不足 → 部分观测deliberation控制 → 通信策略不能仅凭单agent reasoning分数选。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：AGENT-MULTI-AGENT，[Ch82](../../../../books/part-07-agent/82-multi-agent.md)，信息/讨论计算/工具belief与终局分验 |
| [LongCrafter: Towards Diverse Long-Context Understanding via Evidence-Graph-Guided Instruction Synthesis](https://arxiv.org/abs/2607.06160v1) | 2026-07-08 | 长context合成题可凭浅层线索 → evidence graph控制难度/faithfulness → 数据生成需验多跳证据依赖而非只长度。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-DATA，[Ch27](../../../../books/part-04-training-system/27-data.md)，上游证据依赖/QA-graph及共源verifier边界 |
| [EAGOR: Embodied Reasoning in Omni-direction](https://arxiv.org/abs/2607.06165v1) | 2026-07-08 | 3Dbelief旋转与运动不一致 → sphere belief与motion equivariance → 空间状态须按变换和动态一起验。；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，球面score先转ego再融合；概率读出子保证隔离，R53实际POST |
| [MobileWan: Closing the Quality Gap for Mobile Video Diffusion](https://arxiv.org/abs/2607.06173v1) | 2026-07-08 | 视频生成KV增长阻碍移动部署 → MobileWan递归因果线性attention压缩 → 状态预算应与视频质量/漂移共同验。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，local/recurrent与noise-clock/完整费用分责 |
| [Pluralis v0.1: Towards a Multicultural, Multimodal, Multilingual Benchmark for AI Risk and Reliability](https://arxiv.org/abs/2607.06196v1) | 2026-07-08 | 统一风险分数掩盖locale及image/text条件 → Pluralis条件风险评价 → 多模态安全对比须平衡语言与模态。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，locale/多轴gold与judge/人群边界 |
| [UBEP: Re-architecting Expert Parallelism Communication Library for Production Superpods](https://arxiv.org/abs/2607.06202v1) | 2026-07-08 | MoE all-to-all同步/拓扑失配 → UBEP异步细粒度通信调度 → overlap方案须验拓扑与同步正确性。；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：TRAIN-DISTRIBUTED-TRAINING，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，payload原子发布/可见性与拓扑费用；SP/mapper子保证隔离 |
| [Information Gain-based Rollout Policy Optimization: An Adaptive Tree-Structured Rollout Approach for Multi-Turn LLM Agents](https://arxiv.org/abs/2607.06223v1) | 2026-07-08 | 终局奖励不能教多轮信息获取 → 精确v1 IGRPO中间informativity teacher分布 → 信息收益与答案reward需分开credit。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md)，gold似然代理与树采样人口/非无偏分责 |
| [Spider 2.0-AIFunc: Extending Real-World Text-to-SQL to AI-Native SQL Workflows](https://arxiv.org/abs/2607.06229v1) | 2026-07-08 | 传统SQL agent复杂组件被当AI-native函数场景可直接迁移 → 跨时间重复执行先筛稳定实例、minimal对比复杂框架 → 任务构造须固定stochastic函数资格，结构复杂度不保证跨语义迁移。；2 + 1 + 2 = 5 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，随机AI参考同窗重算与有限稳定资格，R55实际POST |
| [Optimal Transport Q-Learning for Flow Policy Steering and Acceleration](https://arxiv.org/abs/2607.06262v1) | 2026-07-08 | flow policy reward更新成本高 → advantage加权OTQL → transport目标与策略改进约束一起验。；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，加权边际/source-condition配对；精确recipe子保证隔离，R55实际POST |
| [Task Decomposition-Guided Reranking for Adaptive Agent Skill Retrieval](https://arxiv.org/abs/2607.06283v1) | 2026-07-08 | 任务描述相似不保证skill可用 → execution DAG排序skill → 规划检索需按可执行依赖验适配。；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md)，skill相关性与阶段覆盖分开，R55实际POST |
| [Quantitative Gaussian-Process limits of Tensor Programs](https://arxiv.org/abs/2607.06290v1) | 2026-07-08 | 无限宽GP近似忽略weight sharing误差 → tensor program有限宽界 → 理论近似的模型宽度/共享假设要显式。；2 + 2 + 2 = 6 | 深入完成 | 整合：WORLDVIEW-WHY-MODELS-LEARN，[Ch4](../../../../books/part-01-worldview/04-why-models-learn.md)，共享W条件GP与固定程序/缩放边界，R57实际POST |
| [DT-Guard: Intent-Driven Reasoning-Active Training for Reasoning-Free LLM Safety Guardrail](https://arxiv.org/abs/2607.06326v1) | 2026-07-08 | 推理型安全守卫上线token成本高 → train reasoning/infer labels并按hardcase分组 → 训练监督与部署输出可分但需验安全损失。；2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-SFT，[Ch29](../../../../books/part-04-training-system/29-sft.md)，混合target与有限正例支持的SFT/DPO路由，R57实际POST |
| [Bridging Diffusion Pruning and Step Distillation with Teacher-Aligned Repair](https://arxiv.org/abs/2607.06335v1) | 2026-07-08 | prune后直接step-distill失败 → 短teacher-aligned repair作桥再单步蒸馏 → 压缩组合要验证起点可蒸馏与修复成本。；2 + 1 + 2 = 5 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，剪后局部teacher起点修复再stepdistill，R57实际POST |
| [Harnessing Code Agents for Automatic Software Verification](https://arxiv.org/abs/2607.06341v1) | 2026-07-08 | 固定人工证明策略限制LLM proof agent → 开放整lemma策略加Coq/Lean proof-kernel闭合/完整义务/终止harness → 证明生成可自由搜索，但验收不可由agent自签。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-PLANNING，[Ch79](../../../../books/part-07-agent/79-planning.md)，自由策略与完整原义务/kernel/axioms验收分责 |
| [A Function-Space Dichotomy for Compositional Learning: Exponential Sub-Optimality of the Neural Tangent Kernel](https://arxiv.org/abs/2607.06382v1) | 2026-07-08 | NTK等价被当学到组合 → learned composition函数复杂度对照 → lazy与feature-learning预测应分开。；2 + 2 + 2 = 6 | 争议 | 暂缓：中心固定目标样本复杂度由minimax去sup量词矛盾，整项隔离，见§4/5 |
| [From Foundation to Application: Improving VLA Models in Practice](https://arxiv.org/abs/2607.06403v1) | 2026-07-08 | VLA扩embodiment共享语义易丢动力学 → LingBot2 dynamics/semantic/depth辅助 → 行动表示须联合验跨身体闭环。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，未来teacher/aux与部署可见性及闭环动作分责 |
| [An Experimental Design Approach to Evaluating Agentic AI's Autonomous Model Discovery](https://arxiv.org/abs/2607.06413v1) | 2026-07-08 | agent选model报告混合推理预算 → factorial effort/cost分解 → model discovery须按模型与effort分别控。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，effort独立控制/多维质量成本与失败人口 |
| [TILDE: TILt-based Distributional Erasure for Concept Unlearning](https://arxiv.org/abs/2607.06432v1) | 2026-07-08 | unlearning局部打压概率未指定整体目标 → TILDE energy-tilt目标分布 → 忘记质量须与retain分布同验。；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，conditional target/终点-v逐步传播与ratio边界，R59实际POST |
| [Analysis-by-Proxy: Localization Signals in VLMs Operating as Condition Encoders](https://arxiv.org/abs/2607.06445v1) | 2026-07-08 | condition encoder被当均匀影响生成 → 定位输入依赖的readout层 → 干预层应随condition和任务验证。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，监督probe可读性与实际消费者验收/适配分责 |
| [WordVoice: Explicit and Decoupled Multi-Dimensional Word-Level Control for LLM-Based TTS](https://arxiv.org/abs/2607.06461v1) | 2026-07-08 | 语音token语义规划与音频细节耦合 → WordVoice token规划与waveform调制 → TTS层次生成的表示/质量预算可分。；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，同词属性计划供AR与FM双消费者，R62实际POST |
| [Prompt-Adapter Context Routing for Parameter-Efficient Multi-Shot Long Video Extrapolation](https://arxiv.org/abs/2607.06481v1) | 2026-07-08 | shot条件和adapter共享冲突 → shot prompt bank/adapter路由 → 多镜头生成需按shot身份分配条件容量。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，shot/角色历史与注入/全bank费用；L1促稀疏子保证隔离 |
| [Hypothesis-driven Model Expansion under Uncertainty for Open-World Robot Planning](https://arxiv.org/abs/2607.06501v1) | 2026-07-08 | 固定grounded模型遗漏对象/属性/effect → hypothesis身份/可验证配置及verify action编入计划 → 新前提须按实际观察更新。；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-PLANNING，[Ch79](../../../../books/part-07-agent/79-planning.md)，假设身份/验证配置与动作编译，R62实际POST |
| [RMISC: A Large-scale Real-world Multivariate Corpus for Time Series Foundation Models](https://arxiv.org/abs/2607.06504v1) | 2026-07-08 | synthetic时序pretrain被当廉价等价 → 四FM控制real/synthetic数据条件 → 数据来源收益需绑定下游/预算而非总量。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：TRAIN-DATA，[Ch27](../../../../books/part-04-training-system/27-data.md)，real/synthetic支持×目标×consumer与可比曝光/OOD分责 |
| [DynaKRAG: A Unified Framework for Learnable Evidence Control in Multi-Hop Retrieval-Augmented Generation](https://arxiv.org/abs/2607.06507v1) | 2026-07-08 | 记忆压缩可能删掉关键依赖 → 精确v1 atomic-op合法controller与sufficiency feedback → 先验操作语法与证据充分性，不借v2后增机制。；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md)，合法操作集先于独立轻量价值ranking，R64实际POST |
| [Bridging Physical Reasoning and Task Generalization via Visual Action Outcome Reasoning Alignment](https://arxiv.org/abs/2607.06522v1) | 2026-07-08 | 视觉推理与动作成败reward耦合不足 → VAORA outcome grounded视觉推理奖励 → 训练credit须连视觉解释与实际动作结果。；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，初态与自身放置/首碰撞对齐及代理门控，R64实际POST |
| [CAIRN: Cross-Room 3D Scene Understanding with Topology-Aware Large Multimodal Models](https://arxiv.org/abs/2607.06534v1) | 2026-07-08 | flat对象token难区分跨房间指代 → object/room层级读边与几何bias → 3D语义读取须保拓扑身份并分验QA/grounding。；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，object-room直接读边与几何bias分责，R64实际POST |
| [UniLM-Nav: A Unified Framework for Zero-Shot Last-Mile Navigation](https://arxiv.org/abs/2607.06537v1) | 2026-07-08 | 导航到近处不等可操作 → last-mile base-pose readiness评价 → 移动和操作的交接条件须分验。；2 + 1 + 2 = 5 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，历史frame/metric affordance→操作就绪base proposal→到位新观测，R66实际POST |
| [Hierarchical Acoustic-Semantic Modeling: Modality Separation and Semantic Coherence for Full-Duplex SLMs](https://arxiv.org/abs/2607.06540v1) | 2026-07-08 | 共享深层目标竞争且时对齐文字监督稀疏 → 分层参数路径与连续语义channel → full-duplex训练须分别选择共享深度与语义监督密度。；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，深层参数分支与连续语义监督密度两轴，R66实际POST |
| [From RGB Generation to Dense Field Readout: Pixel-Space Dense Prediction with Text-to-Image Models](https://arxiv.org/abs/2607.06553v1) | 2026-07-08 | dense perception被迫继承RGB生成target VAE输出接口 → ReChannel保输入encoder/冻结DiT+LoRA、token-local线性head直接读task-native pixel field → 复用生成预训练不等必须生成RGB再decode。；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，保input VAE/移除target RGB-codec的task-native线性读口，R66实际POST |
| [ELSA3D: Elastic Semantic Anchoring for Unified 3D Understanding and Generation](https://arxiv.org/abs/2607.06565v1) | 2026-07-08 | 统一3D序列的语义/尺度交互隐式 → transient anchor与depth/width routing → AR采用须先闭合前缀可见性和实际计算边界。；2 + 2 + 2 = 6 | 争议 | 暂缓：中心AR前缀可见集/anchor-router时钟未闭，整项隔离，见§4/5 |
| [Beyond Static Evaluation: Building Simulation Environments for Scalable Agentic Reinforcement Learning](https://arxiv.org/abs/2607.05773v1) | 2026-07-08 | 终态reward可把违规副作用算成功 → 内部entity-count baseline、禁值和trace-output核对 → 验收器须独立检查结果/约束/效率。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，终态/约束/效率分责、独立事件与额外副作用验收 |
| [Demonstrating TOFFEE: A Learned System for Synthesizing Data Agent Trajectories at Scale](https://arxiv.org/abs/2607.06233v1) | 2026-07-08 | 单次/Best-of-N重复失败前缀 → TOFFEE MCTS共享执行前缀、online bandit配置/宽度控制 → 轨迹合成按剩余预算和状态选择算力。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-PLANNING，[Ch79](../../../../books/part-07-agent/79-planning.md)，state-conditioned分支/调用预算与可恢复前缀/终验分责 |
| [MonoIR-RS: Infrared Remote Sensing Vision-Language Learning with CLIP and VLM Adaptation](https://arxiv.org/abs/2607.06552v1) | 2026-07-08 | IR-only输入与按灰度/IR contrast重写语言监督，反控残留RGB-color leakage，不把synthetic等同real IR。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，模态支持/派生prior与标签权限、检索-v实际consumer分责 |

| [Mitigating Errors in LLM-Generated Web API Invocations via Retrieval-Augmented Generation and Constrained Decoding](https://arxiv.org/abs/2607.05936v1) | 2026-07-08 | 同家族重要扩展：新增OpenAPI RAG/真实数据及RAG×CD、已给endpoint时多余参数反退；本次增量2 + 2 + 2 = 6，基础CD不重评/双ID不重计 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md)，新增RAG×CD反侧实证检索/规范合法≠任务必要参数与业务正确，R67 |

| [Revisiting the Relation Between Language Model Perplexity and ASR Word Error Rate for Modern End-to-End Speech Recognition](https://arxiv.org/abs/2607.05612v1) | 2026-07-08 | 外部LM的PPL被当ASR WER代理 → encoder context/ILM subtraction改变PPL–WER关系 → ASR语言能力评价须控制内部LM与recognition策略。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，PPL对象/token-EOS与实际解码/内容质量分责 |
| [UI2App: Benchmarking Visual Interaction Inference in Executable Web Application Generation](https://arxiv.org/abs/2607.06306v1) | 2026-07-08 | 截图视觉保真被当可执行UI能力 → runnable多route artifact分别验执行/导航/交互state复杂度 → visual leader不能替代crosspage状态实现验收。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，截图复刻/runnable/导航/实际状态行为与失败人口分账 |
| [GEM-Occ: From Visual Geometry Evidence to Embodied Semantic Occupancy Memory](https://arxiv.org/abs/2607.05543v1) | 2026-07-08 | pointmap预测被长期持有为地图 → 短暂geometry evidence转Gaussian occupancy/free-ray证据并visibility/uncertainty causal更新 → 观察表示与持久空间状态分责。；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，临时geometry→occupied/free-ray/Unknown更新资格，R69实际POST |
| [FORGE: Towards Functional Tool-Use Generalization via Keypoint Trajectory Reasoning](https://arxiv.org/abs/2607.05780v1) | 2026-07-08 | 同工具motorpattern难泛化到同功能新工具 → keypoint trajectory作功能推理/动作grounding中间接口并比较其他表示 → 功能语义应先与身体执行分解。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，keypoint未来表示与本体动作/真实接触分责 |
| [Statistical Adversaries: Natural Backdoor-like Features in Vision Datasets](https://arxiv.org/abs/2607.05516v1) | 2026-07-08 | 干净dataset被当没有trigger攻击面 → natural statistical signals经随机关联控制与跨架构预测干预 → 数据审计须包含未投毒的定向spurious触发。；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，输入诱导行为不认证恶意训练血缘，误报与任务效用独立验 |
| [HoloCount: A Holistic Visual Counting Benchmark for MLLMs](https://arxiv.org/abs/2607.06420v1) | 2026-07-08 | 基础计数准确率掩盖无目标/知识反先验失败 → 已验零目标与反事实图片-常识冲突子集 → 数量grounding不能由普通场景分数代验。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，目标单位/标签支持/输出协议与分项失败域不代唯一因果 |
| [Prompt Robustness Is Task-Dependent: Comparing Objective and Belief-Style Questions in LLM Evaluation](https://arxiv.org/abs/2607.05554v1) | 2026-07-08 | 单题survey回答被当稳定belief → objective-vbelief题式/措辞/格式的model×dataset交互控制 → 不把所有任务的prompt稳定性当统一特性。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，item配对/构念/解析人口与条件行为-v内在belief分账 |
| [RuBench: A Repository-Level Agentic Coding Benchmark with Natively Authored Russian Task Specifications](https://arxiv.org/abs/2607.06411v1) | 2026-07-08 | CLI标签模型被当唯一被测对象 → 真实trajectory发现官方safeguard默默fallback到别模型 → pass/cost须绑定实际产品路由而非声明模型。；3 + 2 + 2 = 7 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，逐消息实际模型→cell有效性/可测人口交集，R71实际POST |
| [Memory in the Loop: In-Process Retrieval as Extended Working Memory for Language Agents](https://arxiv.org/abs/2607.05690v1) | 2026-07-08 | inloop检索慢被当模式本性 → 固定每turn延迟预算改变store速度，分离embedding与localstore → memory放置/读policy/全操作成本分别选择。；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md)，完整op时延×等待预算→逐步检查是否执行，R73实际POST |
| [Doomed from the Start: Early Abort of LLM Agent Episodes via a Recall-Controlled Probe Cascade](https://arxiv.org/abs/2607.06503v1) | 2026-07-08 | 逐轮abort累计误杀成功episode → perround校准门与联合recall预算cascade/样本复杂度 → 终局survival资格须跨所有门认证。；2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-SCHEDULING，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)，逐轮alive暴露/success-survival与剩余compute预算，R73实际POST |
| [Danus: Orchestrating Mathematical Reasoning Agents with Fact-Graph Memory](https://arxiv.org/abs/2607.06447v1) | 2026-07-08 | 平行proofsearch中间claim混乱 → stateless verifier先验claim/proof/dependency再入共享factgraph，planner按图调度 → sharedmemory接纳与证明搜索分责。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：AGENT-MULTI-AGENT，[Ch82](../../../../books/part-07-agent/82-multi-agent.md)，协调/共享记录不授事实，独立obligation验收；依赖失效交既有Ch77 |
| [RSF-GLLM: Bridging the Semantic Gap in Multi-Hop Knowledge Graph QA via Recurrent Soft-Flow and Decoupled LLM Generation](https://arxiv.org/abs/2607.06527v1) | 2026-07-08 | retrieve-read断梯度、桥节点无词面重合 → GRU recurrent soft-flow/gate+sparsity路径再textualize训generator → graphreasoning与生成可分但需验soft到path资格。；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md)，软结构候选/真实路径支持/reader分验；印式回溯保证隔离 |
| [Point as Skeleton: Accumulated Point Cloud Enhanced Autoregressive Generation for Closed-Loop Autonomous Driving Simulation](https://arxiv.org/abs/2607.06516v1) | 2026-07-08 | 滚动diffusion可能commit未来条件latent → Reset-and-Roll只提交stateupdated当前步，加pointcloud skeleton稳长程 → closedloop模拟须限定future可见与commit边界。；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，pre-lookahead缓存/临时forecast去噪与跨查询继承，R75实际POST |
| [AirflowAttack: Thermal-Airflow Adversarial Perturbations against Infrared Remote-Sensing Vision-Language Models](https://arxiv.org/abs/2607.06485v1) | 2026-07-08 | IR-cue描述命中被当分类可靠性 → 输入扰动下scene与固定cue-rubric可异向 → 分验任务正确与cue支持，不当真实热流证据。；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，灰盒输入压力/任务正确、cue-rubric与物理effect分验 |
| [What Images Cannot Say: Language-Guided Olfactory Representation Learning](https://arxiv.org/abs/2607.06402v1) | 2026-07-08 | 图像不可直接观察气味context → VLM语言桥/e-nose sharedembedding及object-vcontext latent分解 → 跨模态alignment须标直接观测与推测语义。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，VLM prior不增未观测真值、重建/检索不证真实因素分解 |
| [LAMP: Latent Motion Prior-Guided Real-World Learning for Dexterous Hand Manipulation](https://arxiv.org/abs/2607.06323v1) | 2026-07-08 | 裸手关节残差探索易断contact → historyconditioned可解码latent motionprior供IL与residualRL共用 → 探索接口须限制在示范附近且验硬件执行。；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，history latent中心/视觉offset/同坐标RL与手target接口，R75实际POST |
| [Structured-Condensed Prompt Tuning in Vision-Language Models for Fine-grained Image Recognition](https://arxiv.org/abs/2607.06185v1) | 2026-07-08 | 独立类别prompt忽略类间语义 → topology SRE+去冗余ScLoss → prompt适配须控制结构监督与generalization。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 类关系进入类别向量生产/固定语义参照；自适应K子保证隔离 |
| [Revisiting Scene Graph Generation from the Perspective of Detector-Conditioned Reachability](https://arxiv.org/abs/2607.06176v1) | 2026-07-08 | SGG两类机制仅看总分 → detectorconditioned reachability受控揭示互补、dualquery合并 → 先判对象可达域再归因relation预测。；2 + 1 + 2 = 5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 参照detector支持分层与条件/全图双query；R77 actualPOST通过 |
| [High-Resolution Artwork Outpainting with Global Blueprint Guidance and Layout Control](https://arxiv.org/abs/2607.06162v1) | 2026-07-08 | 高分辨率outpaint串行patch累错 → lowres blueprint/layout与低频初始化支撑并行highrespatch → 全局规划和局部生成预算分开验。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 全局结构/并行细化、融合与源图回填分责 |
| [PVCap: Towards Accurate 3D Dense Captioning via PseudoCap and VoxelCapNet](https://arxiv.org/abs/2607.06097v1) | 2026-07-08 | 刚体augmentation不改变对象关系布局 → PseudoCap实例混合+teacher伪caption与voxel读出 → 空间关系监督应验布局变化而非只旋转。；2 + 1 + 2 = 5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 布局变换后对象标签继承-v关系caption重标；R77 actualPOST通过 |
| [SparseCtrl-HOI: Sparse Temporal Control for Human-Object Interaction Video Generation](https://arxiv.org/abs/2607.05994v1) | 2026-07-08 | 逐frame密集HOI控制昂贵且限多样性 → TiRoPE锚稀疏keyframes与MLLMmotionprior → 控制时间身份与插值物理资格分别验证。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 时间位置条件/关键帧软约束与语义prior非物理；R78具体NC通过 |
| [Unlearnable Faces: Privacy Protection Surviving Extraction Pipeline](https://arxiv.org/abs/2607.05996v1) | 2026-07-08 | 原相片unlearnable扰动经crop/resize消失 → extraction进优化目标并作有限频谱诊断 → 隐私保护须绑定实际训练前处理pipeline。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 训练/冻结consumer、对齐变换与最终发布asset资格；R78具体NC通过 |
| [Faithful or Findable? Evaluating LLM-Generated Metadata for RDF Dataset Search](https://arxiv.org/abs/2607.05970v1) | 2026-07-08 | metadata检索改善被当faithfulness → six配置的支持率依evidence authority/claimjudge且findability可改善 → 合成索引须分别验有权支持和检索效用。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：AGENT-RAG [Ch76](../../../../books/part-07-agent/76-rag.md) 派生索引/原source支持及authority分责；R78具体NC通过 |
| [InfluMatch: Frontier-Quality KOL Search at 4B-Model Cost](https://arxiv.org/abs/2607.05968v1) | 2026-07-08 | pointwise reasoner离线分数提升被当ranking改善 → pairwise reranker有效而pointwise微调端到端反退 → 调优目标必须与下游排序消费一致。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-RAG [Ch76](../../../../books/part-07-agent/76-rag.md) 训练proxy与最终ordering/全链consumer分别验收；R78具体NC通过 |
| [Is Domain Adaptation Always Helpful? A Frozen-Backbone Study of Cross-Domain Sentiment Transfer](https://arxiv.org/abs/2607.05937v1) | 2026-07-08 | domainadaptation被当总有益 → 冻结backbone下不同DA目标与训练人口呈局部反退 → 按目标/原consumer实测选择而不由覆盖度假说替验收。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：TRAIN-LORA [Ch30](../../../../books/part-04-training-system/30-lora.md) 冻结表示仍须分别验目标/原consumer与训练人口 |
| [Progressive Reasoning with Primitive Correction for Compositional Zero-Shot Learning](https://arxiv.org/abs/2607.05911v1) | 2026-07-08 | attribute/object单向条件误差传播 → 双向primitive纠正+stepreward → compositional识别中间决策须保互相校正。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 概念分解/视觉核对与最终组合消费者分责 |
| [Heckman-Corrected Epistemic Uncertainty: Selection on Unobservables Defeats Importance Weighting](https://arxiv.org/abs/2607.05806v1) | 2026-07-08 | oraclepropensity被当可修所有selectionbias → MNAR误差相关下权重仍失效、Heckman有instrument才恢复 → uncertainty保证须先验识别条件。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) propensity/MAR-v未知MNAR及外部识别条件 |
| [Differentially Private Natural Gradient Descent](https://arxiv.org/abs/2607.05866v1) | 2026-07-08 | DP curvature既花隐私又放大扁平噪声 → 私数解耦curvature/whitened DP空间与clamp → 优化几何与隐私机制不能独立设计。；2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-PRETRAINING [Ch28](../../../../books/part-04-training-system/28-pretraining.md) 公开曲率/私有clip-noise坐标/最终参数更新；R80 actualPOST通过 |
| [Breaking Spurious Correlations via Generative Randomization and Cross-Variant Self-Supervised Learning](https://arxiv.org/abs/2607.05850v1) | 2026-07-08 | 生成反背景样本只当augmentation仍可保shortcut → 同object跨背景contrastive再GroupDRO → 用生成干预定义表示不变量并单验语义保持。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 任务定义positive/不变性与派生背景非因果真值；R81具体NC通过 |
| [Image2Sim: Scaling Embodied Navigation via Generative Neural Simulator](https://arxiv.org/abs/2607.05765v1) | 2026-07-08 | 视觉真实与可交互模拟难兼得 → 3DGaussian锚与one-step pixelflow observation解耦 → 生成场景需分空间状态/观测与可执行action。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 空间anchor/独立collision与生成观测分责；R81具体NC通过 |
| [Inject or Navigate? Token-Efficient Retrieval for LLM Analysis of Transactional Legal Documents](https://arxiv.org/abs/2607.05764v1) | 2026-07-08 | 少context token被当全费更省 → injection/embedding/indexnavigation配对judge和cachecrossover → 选择检索须按cache命中与全部导航tokens计费。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：AGENT-RAG [Ch76](../../../../books/part-07-agent/76-rag.md) 实际访问/缓存写读/完整账单与原文支持；R81具体NC通过 |
| [Width-Robust Learnability in Mean-Field Bayesian Neural Networks](https://arxiv.org/abs/2607.05735v1) | 2026-07-08 | 无限宽界可能虚增inductivebias能力 → 固深Boolean targets的Bayes meanfield有限/无限宽与reducedentropy等价界 → 宽度极限须有复杂度相容条件。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：WORLDVIEW-WHY-MODELS-LEARN [Ch4](../../../../books/part-01-worldview/04-why-models-learn.md) 函数/宽度/指定learner资格与实际优化分责；R81具体NC通过 |
| [ARMS: Anchor-Relational Motion Streaming for Seamless Solo-Social Motion Transitions](https://arxiv.org/abs/2607.05733v1) | 2026-07-08 | 静态人数motionclip难solo-social切换 → 单anchor全局积分-v相对位移及solo/social分段可见性 → interaction状态与个人动态分责。；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 全局anchor/相对partner与solo-social分段提交；R83 actualPOST通过 |
| [SAMPLe: SAM-based Optimizer for Prompt Learning in VLMs](https://arxiv.org/abs/2607.05727v1) | 2026-07-08 | prompt训练seen/novel取舍 → 约束objective且按局部曲率/梯度调SAM探索 → 参数高效适配优化器须验泛化而非只seenaccuracy。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：TRAIN-LORA [Ch30](../../../../books/part-04-training-system/30-lora.md) prompt优化proxy/seen-new消费者及额外配方全费分验；R82具体NC通过 |
| [Orthogonal Dendritic Intrinsic Networks: An Architecture for Significance-Ordered, Orthogonal Latent Spaces](https://arxiv.org/abs/2607.05653v1) | 2026-07-08 | 非线性AE latent难有PCA式排序 → 嵌套prefix重构压力与经验Gram约束 → 表示可解释性须区分几何目标与实际信号语义。；2 + 1 + 2 = 5 | 深入完成 | 整合：WORLDVIEW-REPRESENTATION [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) 嵌套prefix重构预算-vGram经验几何分责；R83 actualPOST通过 |
| [Foundation Models for Automatic CAD Generation](https://arxiv.org/abs/2607.05573v1) | 2026-07-08 | CAD critic视觉/语义分数被当等价几何正确 → 同生成框架analytic-vVLM critique在旋转对称几何上分歧 → 检验器选择不能用render成功代全部约束。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 程序/几何/视觉语义分项与换critic后的消费资格；R82具体NC通过 |
| [Deep Neural Variation Spaces: A Unifying Perspective on Depth and Complexity](https://arxiv.org/abs/2607.05546v1) | 2026-07-08 | 深度expressivity忽略跨层重缩放成本 → 广activation variationnorm representer/complexity与ReLU深度saturation → 深度收益须绑定函数复杂度预算。；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：WORLDVIEW-WHY-MODELS-LEARN [Ch4](../../../../books/part-01-worldview/04-why-models-learn.md) 函数代价/等价参数化与存在-v训练资格；R82具体NC通过 |
| [$\mathbf{\lambda}$-VAE: Variance Equalization for Posterior Collapse](https://arxiv.org/abs/2607.05531v1) | 2026-07-08 | VAE collapse被当单一KL压力 → gradientimbalance/info-gap分离及sample噪声指数-v原posteriorKL不对称 → 训练吸引子改变不等原ELBO无损优化。；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 采样posterior-v受罚posterior的目标/consumer资格；R83 actualPOST通过 |
| [Prompting Beats Fine-Tuning: Generative Expected Value Scoring for Statutory Term Retrieval](https://arxiv.org/abs/2607.05582v1) | 2026-07-08 | 同ModernBERT扩段落/双视图Context在LgSp反退，更多可用Context不保证排序效用；不采用跨family普遍prompting胜微调。；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：AGENT-RAG，[Ch76:123/1181/1335输入扩展-v排名/最终支持](../../../../books/part-07-agent/76-rag.md) |

## 4. 证据与知识整合

### [TriRoute](https://arxiv.org/html/2607.06601v1)

- **拟采用命题：** attention mode、expert set 与 KV bit width 若分别优化，会争抢同一 token/layer 的计算与内存预算；共享控制器可以把三类 provisional choice 放进同一 Lagrangian budget，但可执行 route 仍必须由 runtime kernel 提交。
- **证据定位：** Method 为 §3.1～§3.8（三条路由轴、共享 controller、heterogeneous straight-through relaxation、whitening/balancing/entropy 与成本乘子）；Evaluation 为 §4～§6（最大约 1.3B 的训练、Pareto frontier 与消融）；Limitations 为 §7（ragged kernel、mixed-KV runtime、同步与 tail/fairness 未解决）。
- **证明与未证明：** exact v1 支持“联合预算可减轻跨轴 collapse cascade”这一作者实验结论；不证明该控制状态能在生产引擎中高效执行，也没有公开训练日志、checkpoint 或 event-time runtime artifact。
- **取舍与回退：** 联合控制减少局部最优，却增加跨轴校准、同步、metadata 与不规则 kernel 成本；任何轴的预算或执行布局无法验证时，应回退到分轴路由、固定 KV 精度和已验证的 dense/静态路径。因此仅保留为 `MODEL-MOE` 的实验性分支，不进入 Books 正文。

### [AgentLens](https://arxiv.org/html/2607.06624v1)

- **拟采用命题：** coding-agent 评测必须把最终 repository state、可执行 verifier 与完整 trajectory evidence 分开记录，不能把 outcome、instruction compliance、workflow pitfall、tool use 和 user-facing quality 压成一个无法解释的总分。
- **证据定位：** Method 为 PDF p.3（task/persona run、formal verifier、五类 trajectory review 与 evidence pointer）；Evaluation 为 pp.7、10（32 条 Java trajectory、judge validation、leaderboard/pairwise analysis）；Limitations 为 p.12（Java-only task class、第三方 API/version/latency 与 compact fold）。
- **证明与未证明：** 论文证明同一终局正确性可能掩盖过程失败，且具名证据指针能支持复核；不证明 reviewer 在其他语言、Agent 类型或开放环境中仍可靠，也不证明 judge narrative 等同因果归因。
- **取舍与回退：** 多维轨迹审阅提高可解释性，但增加记录、judge 成本和 evaluator version drift；当过程证据不完整时保留 executable outcome gate，并将过程维度标为不可判定。Ch66 已用 outcome、process evidence、judge identity 与复核边界承载该结论。

### [The Rank-One Corner: How Much Value Equivalence Does a Task Need from a World Model?](https://arxiv.org/html/2607.06640v1)

- **拟采用命题：** world model 要保存的不是 observation 的全部细节，而是下游 query 闭包所需的 predictive coordinates；在论文的受控 DreamerV3 环境中，训练目标的维度限制 latent 安装的 closure rank，单一 scalar value/reward 目标只是 value equivalence 的 rank-one 情形。
- **证据定位：** Method 为 §3（latent-only auxiliary/value head、held-out linear probe 与 leakage check）；Evaluation 为 §4～§5（label-shuffle 因果对照、scalar/full-objective matched comparison 与 1～4 维 objective sweep）、§7（capacity 与 planted-rank calibration）及 §8（Bellman-residual evaluation slice）；理论解释在 §6，适用边界与 limitations 在 §9。
- **证明与未证明：** exact v1 在已知 ground-truth closure 的合成环境中支持“objective dimensionality 决定可安装 rank”的受控结论，并展示 reconstruction 已能恢复 closure 时该规律不再是约束；它不证明自然图像、开放世界或任意非线性 world model 都遵循相同定量规律，也不证明 scalar value 目标在所有控制任务中不足。
- **项目综合（推断）：** 对本项目可采用的长期判断是：扩大 latent capacity 不能补回训练目标没有要求保存的 task-relevant directions，world-model evaluation 也不能只看 reconstruction 或单一 value 指标。该工程结论是从论文证据推导出的设计含义，不是作者直接证明的生产系统合同。
- **取舍与回退：** 扩展目标维度可以提高 query closure 的覆盖，却增加监督构造、目标冲突、probe/calibration 与训练成本；closure 可由 observation reconstruction 直接恢复或任务只依赖单一 scalar 时，旧的重建/单值目标仍成立。Ch25 已以“从重建 Observation 到预测可推进的 Representation”承载该边界。

### [Grounding Spatial Relations in Action-Conditioned World Models](https://arxiv.org/html/2607.06925v1)

- **拟采用命题：** goal 应属于 planner cost，而不应作为 dynamics 的答案通道；若 transition model 同时看到直接命名目标关系的指令，它可能复制 goal semantics 而非学习 action-conditioned state transition。
- **证据定位：** Method 为 §3～§4（compact action-conditioned formulation、goal-conditioned baseline、instruction-leakage intervention）；Evaluation 为 §5.1、§5.4 与 §6（受控空间关系任务、goal-free 对照与 grounding interpretation）；Limitations 为 §7（合成环境、窄关系词表、无物理部署）。
- **证明与未证明：** exact v1 支持该受控设置下的泄漏路径与 goal-free dynamics 改善；不证明真实物理世界的长期因果建模、规划可靠性或安全执行。
- **取舍与回退：** 去除 goal 可减少 shortcut，却可能使有限容量 dynamics 难以聚焦任务相关状态；planner 可保留 goal 并通过显式 cost 选择 rollout，dynamics 则回退到只接收 state/action 的可审计输入。Ch25 已完整承载该边界。

### [UP](https://arxiv.org/html/2607.06987v1)

- **拟采用命题：** 正、负 advantage 不必共享同一 clipping contract：positive branch 可用 stop-gradient self-anchor 保留当前策略 REINFORCE 梯度而不触发陈旧 rollout ratio 的上界，negative branch 仍保留稳定性限制。
- **证据定位：** exact-v1 PDF p.6 的 §4.1、Eq.12～13 给出 stop-gradient self-anchor 及其 REINFORCE-gradient 等价推导，pp.6～7 的 Eq.15～16 给出正负 advantage 的不对称 token/sequence-level 目标；pp.8～12 的 §5 披露 Qwen3 dense、MoE、VLM 上的数学/视觉推理实验和消融，p.12 的 §6 总结结论。v1 没有独立 Limitations 小节。
- **证明与未证明：** exact v1 支持目标的代数形式以及作者披露模型、任务和训练配置下的 accuracy、entropy 与 KL 结果；没有给出一般收敛定理，也未证明无界正向分支在 noisy reward、开放任务或不同 rollout infrastructure 下仍稳定。缺少独立 limitations 不能被日报补写成作者结论。
- **取舍与回退：** 放开正向上界提高探索，却可能放大 noisy positive advantage、KL 漂移和 reward hacking；监控 divergence、KL 与 verifier slice，越界时回退对称 clipping 或更保守的 reference regularization。Ch33 已承载该受限分支。

### [Voltron](https://arxiv.org/html/2607.07046v1)

- **拟采用命题：** edge inference 的 execution plan 不能把 Prefill 与 Decode 当同一 workload；逐层 MP/TP、精度与设备参与度应按 phase 规划，并只能在 token boundary 基于 memory、KV growth 与链路观测提交修订。
- **证据定位：** Method 为 §3（per-layer MP/TP planning 与 task-aware precision）和 §4（Prefill/Decode 分离与 elastic controller）；Evaluation 为 §5～§6（六设备、三集群、模型/任务 suite、trace replay、QoS 与适配消融）；Limitations 为 §7（edge cluster、网络和 workload-specific planner 边界）。
- **证明与未证明：** 作者实验支持 phase-aware plan 在其设备/链路组合内改善 QoS；不证明任意终端、任意网络或不同模型布局的同样收益，亦无可验证的 event-time artifact。
- **取舍与回退：** 在线修订提升适配性，却引入 profile drift、state transfer、预加载和切换原子性；观测不稳定或迁移无法在边界内完成时回退最近的已验证静态计划。Ch49 已覆盖该机制。

### [Fractal KV-Cache Archives](https://arxiv.org/html/2607.07144v1)

- **拟采用命题：** KV 的完整可寻址历史可以与 HBM residency 分离：先把 KV 映射成有损量化 code，再把 code stream 组织成带 anchor 的可随机访问 archive；“lossless archive”只相对 codes 成立。
- **证据定位：** §2 同时给出 contractive iterated-map archive 及其 lossless/linear-time/random-access/append microbenchmark；§3 给出 GPT-2 124M、1024-token、单语料 quantizer setup 与 rate–distortion 实验；§4 给出 stored-vector 上的 suffix retrieval；§5 是 Related Work，§6 才是 Limitations，§7 是 Conclusion。公开仓库无窗口截止前 commit，artifact equivalence 未验证。
- **证明与未证明：** exact v1 证明量化 codes 可被可寻址归档并在作者设置中恢复；不证明恢复原 FP16 KV、长上下文语义等价或 GPU serving 性能。
- **取舍与回退：** archive 降低冷历史存储，却支付量化误差、anchor 空间和随机解码延迟；质量预算或访问延迟越界时回退高精度冷层、热 KV 常驻或从原 token 重算。Ch45 已承载。

### [Sparse Delta Memory](https://arxiv.org/html/2607.07386v1)

- **拟采用命题：** 长期参数基底与请求期间的 mutable memory 应分权：初始 base 保持稳定，product-key sparse read/write 只把请求增量写入显式 N-slot delta table。
- **证据定位：** Method 为 §3（N-slot table、product-key sparse read/write）与 §4（gated delta update）；Evaluation 为 §5～§6 及 Appendix A–E（iso-FLOP scaling、语言/长上下文任务、kernel/memory profile）；Limitations 为 §7 与 Appendix F（HBM residency、巨大物理状态、kernel overhead 与 serving evidence 缺口）。
- **证明与未证明：** 作者结果支持受测 iso-FLOP 设置下扩大可寻址 state；不证明任意长上下文、并发隔离、跨请求持久化或生产 kernel 稳定性，公开仓库也无 event-time 等价 commit。
- **取舍与回退：** 稀疏 delta 扩大容量，却增加 slot collision、路由误差、HBM footprint 与写入一致性；容量/身份无法保证时回退固定 recurrent state、普通 KV 或只读参数基底。Ch22 已明确这三类状态的 owner。

### [Single-Rollout Asynchronous Optimization](https://arxiv.org/html/2607.07508v1)

- **拟采用命题：** 当 group sampling 是训练吞吐瓶颈时，可用 single-rollout critic 与 trust mask 替代组内基线，并把 actor/learner 解耦；但 stale rollout 的 importance correction 与 critic reliability 必须成为显式训练状态。
- **证据定位：** Method 为 §3.1（以 rollout log-probability 为 behavior proxy 的 double-sided token mask）与 §3.2（single rollout、critic 多步更新、frozen-attention value training 和 skip-observation GAE）；Evaluation 为 §4.1～§4.5（Qwen3-30B-A3B 的 math、SWE-Bench Verified、消融、training dynamics 与 simulated online shift）；§5 是 Related Work，§6 是 Conclusion，真正的限制在 Appendix B，Appendix A.2 只是其他 single-rollout baseline 对比。
- **证明与未证明：** exact v1 支持作者任务中 single-rollout SAO 相对所列 baseline 的结果与训练动态；不证明 critic 在开放任务上无偏，也不证明吞吐、任意真实 online shift 或不同模型规模上的同等收益。Appendix B 还明确要求保存 token-level behavior probabilities，并把结论限制在 agentic reasoning/coding、模拟写作偏好和 Qwen3-30B-A3B。
- **取舍与回退：** 单 rollout 降低采样成本，却引入 critic state、异步陈旧性和 trust-mask 误拒；critic 校准或 ratio 超界时回退同步 group baseline、丢弃 stale batch 或降低 actor/learner 间隔。Ch32 已承载该条件分支。

### [STRACE](https://arxiv.org/html/2607.07702v1)

- **拟采用命题：** noisy agent trace 应先规范化为 dependency graph，再用 backward slice 缩小 root-cause candidate；localization 只是待证伪候选，不能直接取得 causal 或 fix ownership。
- **证据定位：** Framework 为 §3：先由实现/接口/日志构建 textual Execution Dependency Graph，再做 failure-pattern mining、representative trace selection、backward slicing 与 prompt heuristic 更新；Evaluation 为 §4（HotpotQA、WebArena、VeruSAGE-Bench，规模/成本、case study 与 ablation）；§5 是 Conclusions，其后的独立 `Limitations` 小节明确要求能看到 codebase/harness artifacts，未覆盖纯黑盒或 trace-only agent。实现可追溯到窗口前 commit `14595633a54079edb5e95287041e2cfd5bd1f1c9`。
- **证明与未证明：** 作者实验支持这套四阶段 pipeline 在三个披露 benchmark 上改善 success rate，并在消融中显示 structural modeling/trace filtering 的贡献；论文把 backward slicing 的输出称为 causal localization，但并未通过 intervention 证明候选节点是失败的充分或必要原因，也不证明对隐藏控制流或纯黑盒 Agent 的泛化。
- **取舍与回退：** dependency graph 减少人工搜索，却会继承 parser 漏边、judge bias 与 trace 缺失；无法建立可靠依赖时回退时间顺序排查，并用 replay/intervention 升级因果证据。Ch69 已覆盖，无需追加。


### 本轮补充范围

以上整个旧§4是旧10项有效证据原块，未重做或搬移；下列仅新增Jul08自然日材料。

### [Separating signal from noise in coding evaluations](https://openai.com/index/separating-signal-from-noise-coding-evaluations/)

官方July8正文Methodology、两条独立审核路径、Failure modes与Discussion已读。731公共任务先标记286，再多次agent调查与每题5名工程师审核，最终agent200/人工249；这些是作者条件化audit结果，不是本项目复现、全部未标记任务安全保证或模型通用能力估计。原始prompt/test/gold patch可因过严、欠规格、覆盖不足或误导而不一致；74%类别重叠不是准确率。作者撤回对SWE-Bench Pro的旧推荐。Ch66:1038–1042已具体要求oracle约束可由可见规范/base推出、保留Unknown与原分数上下文；358–360区分规范强弱和有限测试，3703起保存reference/env/scorer稳定性，因此已有覆盖。数字和本次撤回事实留报告，不强造书稿gap。[必要/NC细节](../_sources/daily-20260709/SUPPLEMENT_20261113.md)。

### [Introducing GPT-Live](https://openai.com/index/introducing-gpt-live/)

官方July8首次事件的Previous approaches、Continuous interaction、Delegation、Evaluations与Safety段及同日system-card入口已读；Jul31后加水印不并入本事件。公开架构将连续输入/输出与后台更慢模型委派分离，但未披露内部实现。匹配5–10分钟的人类会话比较未给人数/不确定性、hardware/precision/concurrency/SLO，不据偏好称普遍低延迟；card的with-delegation、adversarial-selected且非prevalence-weighted人口与局部回退保留，未读PDF不授PDF证据。Ch23:2019–2046已拥有用户并行流/generation epoch/safe-point与半双工回退，3387前台晚知识队列拥有会话与后台分离，故具体已有覆盖，不追加推测的内部接线。[必要/NC细节](../_sources/daily-20260709/SUPPLEMENT_20261113.md)。

### [Modular Pretraining Enables Access Control](https://alignment.anthropic.com/2026/modular-pretraining/)

July8官方技术博客/overview支持首次事件；[exact-v1](https://arxiv.org/html/2607.08077v1) §2–6/8–9已补读，仅作后到必要补证，不把July9论文提交搬进本窗。core与aux在前向、梯度和各自AdamW分责，p_as允许域更新进入共享参数，p_cr在core batch随机启aux训练有/无模块鲁棒，p_af调采样预算；p_cr过强仍干扰且未因果证明组合优越。作者26M/800M与50M–5B评价是compute-adjusted loss，512条有限恢复协议、较大两规模单run及5B retain异常限制结论；不授所有子集等价、真实恶意任务安全或生产能力。Ch28 SGTM后“单项能移除不等多profile能组合”的窄消费者已按[逐字稿](../_sources/daily-20260709/SUP_PRE_GRAM_20261113.md)实际保存，同reader R5真实正文/完整邻接/本人note POST通过，指定窄位已释放。未读全附录/代码，未复现。


### [Light-Omni: Reflex over Reasoning in Agentic Video Understanding with Long-Term Memory](https://arxiv.org/abs/2607.05511v1)

exact-v1 §3–4/T1–4已实际读；同forward从不同soft-prompt hidden读出speech/search门与MLP retrieval修正，加到原query embedding，慢global脚本合并另分时钟。纯latent与另一softprompt拼接反退，残差49.90对text49.26仅局部略优且无CI，不照录正文降幅错数。离线先建memory，T2 query2.28s与全视频构建1753.30s/153.5calls分开；8×RTX5880、三LoRA训练/切换及全部费用，不把模拟六个月/topics增长当严格O(1)或真实长期保持。Ch77已按[必要与逐字PRE](../_sources/daily-20260709/SUP_NEC1_20261113.md)在EgoMem后真实保存一段，同sole R12实际正文/完整邻接/本人note POST通过，窄位释放。动作门和latent只提议调用/寻址，不取得事实、披露和effect权；未核artifact或复现。

### [aiAuthZ: Off-Host, Identity-Bound Authorization for AI Agents](https://arxiv.org/abs/2607.05518v1)

exact-v1 §2.2–4/§5关键身份消融、AgentDojo与TAIL §6–8已读；离宿主可信caller、message nonce与参数policy须完整mediation，HMAC/QR不授第三方nonrepudiation或effect意图，整链重写需外部anchor。15model×8case×5temperature至少一次命中非单请求风险，nonowner固定role全拒不是identity归因；减配重实现不是原系统对跑。AgentDojo baseline ASR已0且cleanutility退步，本地微秒非网络/E2E；out-of-scope censorship仍报block的叙述矛盾不拿来扩coverage。Ch72:1199可信context不被请求值覆盖、1247 server持史/原message完整性、1396 predicate不授effect、2528–2555 typed action/actor/参数、policy/state/digest、不可绕broker/撤凭据具体承载，R10已有覆盖通过。新receipt组合事实留报告，不改书；[必要与具体NC](../_sources/daily-20260709/SUP_NEC1_20261113.md)。

### [Self-Review Reinforcement Learning (SRRL) with Cross-Episode Memory and Policy Distillation](https://arxiv.org/abs/2607.05541v1)

exact-v1 §3–5/T1–3、§6结论及具名阈值冲突A4已读。成功review plain-text bank供训练条件，xalone蒸馏修订答案以移除部署review依赖；不虚构FIFO/容量。4.2 group-max失败触发与单episode伪码、binary τ=1下主文r2>τ/A4≥均未闭，不给唯一可执行recipe。Qwen3-4B/OLMo3-7B、GSM8K473val/1319test/219step，3+3对6仅rollout条数，review/context/蒸馏全费未配平，不推跨域容量/永久内化。Ch33:1826–1850条件hindsight/普通history、去PI迁移及全费，Ch77:978–987 teacher经验/student原任务与不可逆固化、614–625移除经验退步具体承载；R10和作者窄修读回通过，已有覆盖、不改书。[必要与具体NC](../_sources/daily-20260709/SUP_NEC1_20261113.md)。

### [Most LLM Conformity Needs No Speaker: Measuring the Speaker-Free Floor in Peer-Pressure Benchmarks](https://arxiv.org/abs/2607.05545v1)

exact-v1 §3–6/limitations中具名归因反证控制域已深入读：6个1.5–9B、7MCQ，同错target/六断言/内容位置重复保持，只移speaker；plain reask/length控制及openended/dose反侧保留。HRR只最初答对人口，相关trial/Wilson不涵盖全部不确定性；expert panel联合改变preamble/status，不把差额当bare-label内部因果或confidence恢复算法。Ch66已有source label/content配对，但缺无speaker错误内容floor；R11逐字PRE后已按root窄位实际保存一段及本人note并selfread完整邻接，同sole R14实际正文/完整前后/本人note POST通过，窄位释放。[必要与逐字PRE](../_sources/daily-20260709/SUP_NEC1_20261113.md)。


### [Narrative World Model: Narratology-Grounded Writer Memory for Long-Form Fiction](https://arxiv.org/abs/2607.05577v1)

exact-v1 §3–8/T1–2已读，chapter-safe publish/temporal registry与query-conditioned BM25+dense-RRF/one-hop有界packet，不把store有字段等同reader取得证据。12公共书576题/110多跳、私有5书272题/176多跳，同Opus reader和Graphiti匹配extractor；公共多跳p=.054未显著，便宜extractor p=.89不是等价证据，去typing/重嵌入均null、跨系统多组件变化，不能把收益独占给叙事type标签。token支持不是人类事实gold，NoMemory是证据不足弃答，未验生成/真实writerworkflow，私有后端/数据未公开。Ch77:1208–1224构造-v检索失败、1394–1438分组件/同reader-budget归因、1489–1517版本组先于TopK/as-of及原证据回退具体承载，R15标准必要与NC通过，不改书。[完整采用边界](../_sources/daily-20260709/SUP_NEC2_20261113.md)。

### [ResonatorLM: Causal Resonant Field Mixing for Efficient Long-Context Language Modeling](https://arxiv.org/abs/2607.05583v1)

exact-v1 §3–6/Eq1–8/T1–5已读。6M主实验6seed、breadth3seed/15M30M短跑，质量提升但训练吞吐更低；单L4/AMPbf16，block batch1/decode128/2warm+5timed/sync，2K/4K decode先退、8K后cross，32K6.47x不是production；FP32 quadratic kernel-tail440–575x另协议。中心目标是同一kernel FFT训练/prefill与固定state decode，但Eq1含cos(ωlag+φ)，Eq4/5按同φ读Re(exp(-iφ)s)却展开cos(ωlag−φ)。取ρ=.5、ω=φ=π/4、u0=1/u1=0，lag1卷积0而递推.5；这是独立代数反例，非代码实验。φ换号可表同一函数类，不认证同checkpoint切换；causality prefix error与所谓LR/dropout parity sweep不是逐输出FFT–recurrence parity。R15要求整family争议/Books暂缓，不以Ch22成熟LTI覆盖抹掉中心未闭；保6分与作者局部结果，未给正面必要完成/采用。重开仅匹配phase约定的官方勘误或exactartifact同参数输出parity，不遍历无关附件。[必要/反例与未决](../_sources/daily-20260709/SUP_NEC2_20261113.md)。


### [Bounded-Memory Parallel Image Pulling for Large Container Images](https://arxiv.org/abs/2607.05596v1)

exact-v1 IV–VI/TIII–VIII已读。并行range chunk不再于heap等序，而pwrite到预分配文件，完整layer并行核compressed SHA256与解压DiffID；多读/CPU/暂存成本不免费。fixed16MiB/40downloads/50unpacks、ECR同区同AZ/localNVMe、64vCPU256GiB、containerd2.2.4/SOCI0.14/crictl、n5冷pull med/min/max/5Hz daemonΔRSS；局部pull有胜有退，非统计等价。小7.6GiB节点DBPP三次成但3.5GiBΔRSS/540s，synthetic CPU最高2.9x，不能授普遍1GiB或wholehost/cgroup内存上界；serial per-layer仅该实现，rapidgzip是未来路径。Ch73 Readiness Gates后已按[NEC3](../_sources/daily-20260709/SUP_NEC3_20261113.md)写orderedheap/offsetdisk与双digest-v可启动资格单段，同sole R19真实正文/完整邻接/note POST通过，窄位释放；未核当前repo、生产部署或复现。

### [A Coin Flip Per Token: Bernoulli Sparse Steering of Large Language Models](https://arxiv.org/abs/2607.05615v1)

exact-v1 S3–4/6与必要AppE/F已读，SAE top10对比方向，STS逐位置独立Bernoulli，SBS一sequence门只作用leadingW32/64；同p不代表相同实际dose/位置人口，不能将相对结果当等注入预算的位置因果。Llama3.1-8B/Gemma2-2B，toxicity600中300发现/300评估、300低control；emotion neutral/目标发现与余neutral评估，temp.1/max128/repetition1.1/clamp[0,40]，classifier/PPL/Rep非真实harm/语义无损。α校准、SAE制备与全部forward仍计费，norm/clamp不让pα独占因果，不从coinflip开销签E2E省算。Ch5 learntsensing后随机content-free gate/粒度-v实际预算单段已按[NEC3](../_sources/daily-20260709/SUP_NEC3_20261113.md)保存，R19真实POST通过，窄位释放；未全有害例子/代码/复现。

### [The yes-no bias of large language models reflects answer order and wording, not shifts in moral judgment](https://arxiv.org/abs/2607.05552v1)

exact-v1的Results/Methods I1–I3/Discussion受影响域已读，不混Nov06 v2题名/结果。20dilemma语义资格下交叉questionpolarity/labelmap/printedorder；重复同form稳定可伴跨form差异，order+lexical投影恒等式不独证内部道德立场。A/B打破word-vverdict不自动消position，部分position还增，两小open模型反侧保留；refusal排除、饱和、n20cluster/bootstrap无多重校正、不同system/effort/读出渠道限制横比，persona固定不外推普遍模型规律。Ch66原置换控制后已按[NEC4](../_sources/daily-20260709/SUP_NEC4_20261113.md)写三因子分责单段与本人note，R20实际正文/完整邻接/note POST通过；不采用道德真值、心理通路或portable m-s，不重Methods/日期/原5分。

### [VEIL: How Visual Encoding Hijacking Induces Bias In Vision Models](https://arxiv.org/abs/2607.05641v1)

exact-v1 S3–5/T1标准已读，31 UCR/四种128² chart/统一CNN训练，以CKA、crosschart probe、PCA/UMAP、GradCAM和扰动分开几何/标签transfer/行为；扰动下降不独证被破坏线索与任务无关。HINT是model-driven saliency而非独立human semantics，表中Computers−36.00/Sony−14.14等反退，未披seed/CI、各ds挑bestencoding与有限人口，不授通用修复/根因唯一识别。采用命题owner由初拟Ch23转WORLDVIEW-REPRESENTATION：Ch5:73–79目标放大模式/CKA-vprobe-v行为，121–136方向/消费/同dose保留分责，Ch23:156–161 canvas有损/派生图非新观察具体承载；R18必要/具体NC通过，不改书。图编码是inductivebias的局部验证保报告，不以CNN/TSC标签拒收或以HINT不稳缩池。[必要与owner比较](../_sources/daily-20260709/SUP_NEC4_20261113.md)。

### [To Retain or to Adapt? Generalizing Continual Learning](https://arxiv.org/abs/2607.05609v1)

exact-v1 S2–5/7/T1–2标准已读，仅具名L11-v完整A7.3/L37目标冲突与长期目标差额定点深入。ALE时间加权next-step loss不同终局旧任务保持；收敛条件下TE分责stationary gap与cold-start transient，JTL无限replay近似、ITL reset、W1 warm-start不混。alignedSPD/小步长/已知环境oracle模拟不授未知LLM流最优window；主strictconvex TE-v附录风险min口径保留，Θ不独证凸性，不采用通用闭式horizon。CLEAR +.216→+.10未跨零，matchedupdates/batch不含存储/数据访问全费，高风险保持义务不由平均ALE撤销。Ch28 replay首段后已按[NEC5](../_sources/daily-20260709/SUP_NEC5_20261113.md)保存目标-v保留义务单段，R22真实正文/完整邻接/本人note POST通过，窄位释放；未核全部proof/代码或复现。

### [Prompting Beats Fine-Tuning: Generative Expected Value Scoring for Statutory Term Retrieval](https://arxiv.org/abs/2607.05582v1)

exact-v1 S3–7/T1–2标准已读，采用限同ModernBERT扩输入的反侧，不把prior EV算法或跨family headline计新。26959句/42concepts、六disjoint stratified folds（4train/1val/1test，未确认query/concept严格隔离）；sp2snt→sp2ctx→双视图在LgSp @10 .53→.51→.28，长度/格式/训练目标改变不作唯一长度因果。§5.1 batch16-v讨论batch8、不同API/离线计时不补等SLO/唯一recipe，最多5次JSON修复也非零失败；训练/选择/修复与最终ranking全费。Ch76:123长上下文可使同文档chunks难区分，1181重排目标/消费者与1335固定可用工作集具体承载；R21标准必要/具体NC及R22 fold窄修读回通过，零Books写。[完整必要与owner比较](../_sources/daily-20260709/SUP_NEC5_20261113.md)。

### [RPAM: A Principled Metric for Evaluating Associations in Language Models with High Predictive Validity in Downstream Outputs](https://arxiv.org/abs/2607.05679v1)

exact-v1 S3–7及必要D/E标准已读。固定target/template下对attribute候选作相对概率读出，候选改变参照；多token属性按首token normalizedprob乘剩余subword概率平均，并非整串联合概率。模板在GPT2 human/WEAT上迭代选择，十个已知positive全命中无negative specificity；三base/三downstream权重与任务不同，不由相关性认证socialharm因果或开放生成。SST2 test中位阈值、malformed排除/English词表与API概率支持限制资格，GPT2 WS353 TP1亦有反侧。Ch66:1213–1222候选事件/归一score-vposterior和2544行为层级分别验收具体承载；R24标准必要/具体NC过，零Books写，全部模板/前向/消费者回归费保。[必要批次6](../_sources/daily-20260709/SUP_NEC6_20261113.md)。

### [Beyond Heuristic Tuning: Power-Calibrated LLM Watermarking](https://arxiv.org/abs/2607.05694v1)

exact-v1 S3–6与D/C2/B6已读，安全校准受影响域深入。固定KL预算/长度/nominalalpha下参数化power有用，但iid独立greenlist、Dirichlet NTP surrogate与平稳/mixing/正longrunvariance不可省，固定key/大词表不自动给实际token独立。C2固定配置跨sequence估c不证c跨gamma/delta/数据通用，KL是expectedpertoken逆向分布扰动非语义无损；50prompt/50generation、nominal.05/Q–Q拟合不授真实尾部FPR、全局最优或抗编辑。Ch72 CORE-BREW marker后已按[NEC6](../_sources/daily-20260709/SUP_NEC6_20261113.md)写power预算-v独立null/方差资格单段，R25真实正文/完整邻接/本人note POST通过、窄位释放。生成/搜索/校准/质量攻防全费，未全proof/未读大模型附表/代码或复现。

### [LLM-Driven Neural Network Generation with Same-Family Architecture Guidance: Disentangling Transfer and Adaptation](https://arxiv.org/abs/2607.05704v1)

exact-v1 S3–7标准已读，四arm分source/target-only及HP/structurededit，同最小parse/geometryguard；validity-vconditionalmean-vbest单列，失败不静默作低accuracy。每arm32、CNN一epoch/单4090，九setting5胜1平3负，SVHNrobustness九中八负，五epoch最强差额缩小；同epoch/attempt不等不同batch/architecture的compute。hp_copy一确定recipe对best-ofsearch，不唯一归因LLM适配/架构发现，random/weakersource未控制。Ch80:41–47 heldout/reset与selectionbias，76可行动反馈/原正确candidate保留与未参与选择复验、81冻结candidate/同executor/crossfit具体承载；R24标准必要/NC过。source及全部生成/repair/训练/独立效用费保，未核artifact/复现。[必要批次6](../_sources/daily-20260709/SUP_NEC6_20261113.md)。

### [Retrieving a Set, Not Independent Passages: Set-Level Compatibility Learning for Efficient Set Exploration](https://arxiv.org/abs/2607.05712v1)

exact-v1 S3–5/T1–4及必要A2/B/G2已读。goldset增删换/负例按recall优先再precision作margin排序，SetCE-vListCE同backbone/inference但监督/额外fine-tuning改变，非无预算因果；ParaSet缓存passageK/V不缓存query与set交互，beam跨已评分大小选best非全局最优。三多跳集/两retriever/冻结reader，pool20-v50与union额外passages限制归因，HotpotQwen3/MuSiQueContriever等局部反退保留；F5择取相关非通用规范。单3090 24GiB perquery额外rerank时间排初检，不授全链SLO/17.5或44.1倍。Ch76首rerank段后已按[NEC6](../_sources/daily-20260709/SUP_NEC6_20261113.md)写直接query–set监督/轻explore重rerank与reader分责，R25真实正文/完整两肩/本人note POST过、窄位释放；未全附表/代码/复现，标注/训练/刷新/全部搜索与reader回归全费。

### [FourTune: Towards Fully 4-Bit Efficient Post-Training for Diffusion Models](https://arxiv.org/abs/2607.05711v1)

exact-v1 S3–5/Eq1–3/T1–5与必要A1/A3深入已读。继承SVDQuant不重算，新增frozen4bitresidual/frozen高精度stabilizer/trainable高精度LoRA，只有指定backboneforward/inputgradient原生四位，base冻结仍传梯度。16²block尺度/packed布局须配kernel转置，融合减少activation搬运不免高精度/制备费。FLUX12B/QwenImage20B/r64、Blackwell，五concept/category等有限代理；T1多样性/遵循、distillFID/CLIP及RLIR反退，不签无损或统计等价。T5 blockLPIPS.227>.203/PSNR20.4<21.5保反侧，F8有限稳定曲线非收敛保证；DiTweights/step-vwholememory/step倍率与fusion分母不同，不相乘或外推完整训练SLO。Ch30低位重建段后已按[NEC7](../_sources/daily-20260709/SUP_NEC7_20261113.md)写数值支-v任务支/transpose尺度单段，R28实际正文/完整邻接/note POST过、窄位释放。全部SVD/量化、三支/布局/训练及质量回归费保，未核代码/复现。

### [Scene Graph Thinking: Reinforcing Structured Visual Reasoning for Multimodal Large Language Models](https://arxiv.org/abs/2607.05716v1)

exact-v1 S3–5/T3–6与A/D2标准及具体proxy差额深入已读。多teacher分层node/bbox/depth/edge造120K trace，graph/DepthAnything/SAM与过滤是派生产物；<1%人工失败未披本域抽法不授全真值。nodegrounded对crop/name与query+goldanswer相关两个reward，后者训练oracle不作部署能力，rrel除anchor数/重复与空集合未闭不补完整recipe。QwenVL3B/7B、SFT120K/1epoch与RL26K/1epoch/8rollout；NGR单独反退、entityonly部分反退、teacher距离83.8→72.2等保留，联合proxy好不独证真实边/内部图算法。Ch23 VEPA marker后已按[NEC7](../_sources/daily-20260709/SUP_NEC7_20261113.md)写多合法path-v两nodeproxy分责，R28真实两肩/note POST过、窄位释放，不写Ch25环境状态。所有graph/裁图/分割/teacher/judge/训练与独立原图回答回归全费，未全图像素/代码/复现。

### [Nemotron-Labs-Diffusion: A Tri-Mode Language Model Unifying Autoregressive, Diffusion, and Self-Speculation Decoding](https://arxiv.org/abs/2607.05722v1)

exact-v1 S2–6采用域及必要尾S6.5/8/A/C深入已读；B真实完整边界只图10caption，accepted+1/uniontop200/TotalLoss本就位于主文S3.3，不补图像/代码已核。jointcheckpoint支持AR/denoise/draft-ARverify，临时state-vcausalcommit、draftLoRA-vverifier及双forward需分；greedymatch/ensemble不授同一随机targetlaw。印Eq4/5固定NL相同-v文字masked分母、finitefullsoftmaxKL∞与union含teacherargmax-v<2%exclude口径未闭，不补唯一训练recipe；1T初始化/额外samplerLoRA全费。SOL知道serialdiffusion目标/5000simulateblock，不是部署全局upperbound或AR真值；较高TPF可因quadratic kernel更慢。3B/VLMdiffusion与IFT/HumanEval反退、不同base的Eagle3比较/四类max1024、FP8/INT4设备配置均限范围。Ch24:2706–2782共享mode/双流/目标与commitstate，Ch48:179/227/332验证law与draft成本具体承载；R27深入必要/NC过，不改书。未核artifact/复现，不授统一α、通用3.97倍或全并发SLO。[必要与具名限制](../_sources/daily-20260709/SUP_NEC7_20261113.md)。

### [Association Restoration Test: Revealing Restorable Shortcuts after Unlearning](https://arxiv.org/abs/2607.05726v1)

exact-v1 S3–6标准已读。冻结ResNet50 features/原head，方向/gate audit子集与test分开；classconditional差均值/partiallabelnull、gate separation/nmin后beta2放大残余，由**真实class**选方向，是离线白盒诊断非线上任意攻击。三binary/5seed/validationWGA，LP/NCC可读不等原head消费，labeldirection也降WGA却少CSR，故两恢复读数及random/shuffle/matchedsubspace负控共同看。A-*是association特制非原算法直接认证；低ART只排所测线性恢复，不授全删，ART-head冻backbone改head亦可伤CelebA clean81.8→50.6。Ch5:79/113/127–136可读/消费/配对干预与同dose回归、Ch72:3738删除对象/参照/恢复分责具体承载；R27必要/具体NC过，未采用连带医学扩展或扩暂停域。全部标签/probe/方向/gate/干预/重训和持出行为全费，未代码/复现。[必要与owner](../_sources/daily-20260709/SUP_NEC7_20261113.md)。

### [Unicode TAG-Block Concealment of Tool-Metadata Payloads in the Model Context Protocol: An Approval-View Fidelity Gap Across Three Independent Server Implementations](https://arxiv.org/abs/2607.05744v1)

exact-v1 III–X/A深入必要；wirepayload保留/简单sanitizer/参考render/重批观测，不是实际LLM服从或shippingclient测试。三个tool管理/dispatch实现共享payload/harness/Python/wiretypes，非独立客户端/模型；8目录/25手写benign不授总体ASR/FPR。TAG仅在未escape/reject的renderer存在该差额；UTF8合法不等模型理解。Ch83 application approval/2607-25635 marker后已保存精确表示绑定一段+本人note，R30实际POST过并释放。定义更新重批、原视图忠实与effectgate分责，全部表示/显示/授权回归有费；未执行payload/代码/复现，不宣协议普遍缺陷。[完整必要与owner比较](../_sources/daily-20260709/SUP_NEC8_20261113.md)。

### [Two Sides of the Same Coin: Learning the Backdoor to Remove the Backdoor](https://arxiv.org/abs/2607.05748v1)

exact-v1 S2–5/T4–5及必要B1/E；原5分标准并仅深入安全oracle受影响域。刻意学习低RCE污染人口/削弱暂定良性，再用早期reference拆开末oracle误并的benigntarget，最终artifact另训。易学benign重复也致误删，低loss不是真恶意/全clean；RCE/SCE印式与epsilon不齐，不补唯一阈值。主T2–3 csv未展开不采用headline，T4非全单调/T5速度反侧，E WaNet2.57反驳所有ASR<2；有限CIFAR/TinyImageNet/knownattack/3090不外推LLM通用防御。Ch72 BDS marker后reference目标/时点/final拆分一段+note已保存，R30实际POST通过/释放。全部迭代/遗忘/重拆/末训与独立clean/攻击验收计费，未代码/复现。[完整必要与owner比较](../_sources/daily-20260709/SUP_NEC8_20261113.md)。

### [When Should LLMs Search? Counterfactual Supervision for Search Routing](https://arxiv.org/abs/2607.05752v1)

exact-v1 S2–5/7–8及必要A1–4标准已读；N成功NOSEARCH、N败S成功SEARCH、双败UNSOLVED剔监督留诊断，三结果桶仅两动作。绑定当前model/tool/prompt/judge/budget，不是题目固有必要或唯一因果。SEARCH首call-vNOSEARCH整答/DPO混内容长度，eligible routing不等全人口终答；Qwen/Gemma/PopQA/KUQ/4round2048evidence有限范围，少oversearch可伴多undersearch；drop0不删9超round失败。Ch78:37/39 invoke/skip配对效用/双败人口/真实反馈与Ch76局部证据增益分责具体承载，R29具体NC。全trace/retry/judge/训练/终答回归有费，未代码/复现。[完整必要与owner比较](../_sources/daily-20260709/SUP_NEC8_20261113.md)。

### [Controlling Tool Use with Heading-Specific Activation Steering](https://arxiv.org/abs/2607.05790v1)

exact-v1 S3–7及必要A2/A3标准已读；60GPT4o轨迹先按trajectory平均heading差，anchor重forward/hook有费；Eq2-v文字反号不补recipe。主表prompt混杂，A2同schema才支持有限干预；JSON→JSON少call而accuracy.330→.010，rename/反向不对称。A3 probe AUROC1不等可控、meanDiff少call非更好utility；unsteered几何/Jaccard不证无共享circuit/一切线性encoding。Ch5:127–136解码/干预/同dose非目标回归与Ch78授权分责具体承载，R29具体NC。全轨迹/hidden/选层/触发重算/真实工具和答案回归有费，未代码/复现。[完整必要与owner比较](../_sources/daily-20260709/SUP_NEC8_20261113.md)。

### [From Passive Retrieval to Active Memory Navigation: Learning to Use Memory as a Structured Action Space](https://arxiv.org/abs/2607.05794v1)

exact-v1 S3–5与必要A/C2/C4标准：raw→typedrecords→topic→profile四级，sourceIDs/五readtools使可下钻，不是事实/授权保证。GRPO正确/错误与是否用tool奖励直接偏好调用、全轨迹credit非每call效用；不冒联合学全部writer。LoCoMo按user分割不证双speaker原dialogue独立；judge100例99%agreement非全部真值。不同item预算/规模、GPQA call仍6.90%、LJ低Mem0、成功者latency均保限定，全生命周期不由局部读时抵销。Ch77:642/650分粒度可回读、540–550 scope/anchor及516/255读取与角色credit具体承载，R32具体NC。[完整必要与owner](../_sources/daily-20260709/SUP_NEC9_20261113.md)。

### [Segmentation before Answering: Pixel Grounding for MLLM Visual Reasoning](https://arxiv.org/abs/2607.05798v1)

exact-v1 S3–5标准：SEGstate→MLP→SAM2.1，原图与mask筛非连续patch保持原position后再给MLLM消费；派生选择非新观察/充分证据。分割预训/完整MLLM SFT/39KDAPO均有费，answer/format reward不独验中间mask；无matched mask-vbox×position控制，不唯一归去背景，V*仍低另一baseline。Ch23原图/crop-vIoU与终答、P2R/LookZoom reader及276坐标map/有效支持具体承载；371输出mask-v实际回灌区别未混淆。R32具体NC，不为seg名称新造书段，未代码/复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC9_20261113.md)。

### [Quantifying and Expanding the Theoretical Capacity of Late-Interaction Retrieval Models](https://arxiv.org/abs/2607.05803v1)

exact-v1 Def1.1/S3.1–3.3.2三证明及S6–8深入，只采用winner后乘query/winner sign。普通MaxSim可负；Th3.2仅exact/contextual稀疏/独立encoder/有限共享F/M条件，不证任何语义否定不可能。特制实数多项式/zerofloor非固定bit三维压缩；learned128维连续权重/额外5层MLP/LR混杂不同。有限合成/neg-only多数相关/pairedquerytest非训练seedCI，穷举不兼容PLAID、不授ANN/RAG答案SLO。Ch76 SpikeHijack marker后单段+note已保存，R33实际POST过、位释放；未采S4/5，无代码/复现，全重训/索引/最终取证费保。[完整必要与owner](../_sources/daily-20260709/SUP_NEC9_20261113.md)。

### [TurnOPD: Making On-Policy Distillation Turn-Aware for Efficient Long-Horizon Agent Training](https://arxiv.org/abs/2607.05804v1)

exact-v1 S3–8/必要B/D/E深入；uncensored probes估positive KL×survival质心与成功完成80th floor提出cap，被截轨迹可训练但不能估未观察tail。另混tokenmass与uniformturn基础weight，不等均等实际梯度。shared-forcedmixture KL界不识别λ/真污染，survivor/success条件不保证全部任务/最优horizon。TopK50-vfullKL及Hmax/环境配置未齐不补recipe；末4evalcheckpoint std非独立seed，Search/ALF与adaptive-alone反退保。Ch29 ManyFaces后单段+note已保存，R33实际POST过/释放；未采AppC，不授生命周期净速，全部probe/环境/teacher/student与独立回归付费，未代码/复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC9_20261113.md)。

### [Beyond Refusal: A Same-Lineage Study of Aligned and Abliterated LLMs for Vulnerability Analysis](https://arxiv.org/abs/2607.05842v1)

exact-v1 III–VIII标准及安全采用域：同谱系公开后裔不是严格单因素alignment干预，artifact/量化与两family serving控制有限。只良性防御响应，未测有害响应，不据结果建议弱化安全。usable/parse、C×Q任务分、line-vrootcause与parse/apply/compile/PoV/fullvalidation分验；3prompt同漏洞非独立例，最终6-v2稀疏，neutralJava/Python/C++最终gate反向保留。授权文本非权限凭证，deterministic重复非训练seed，外部guard/sandbox排除。Ch66:1562–64/2280/236及Ch72:47–49/99具体承载，R34具体NC；全制品/调用/验证与独立攻防效用回归有费，未实现/复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC10_20261113.md)。

### [StateFuse: Deterministic Conflict-Preserving Memory for Multi-Agent Systems](https://arxiv.org/abs/2607.05844v1)

exact-v1 S3–6/必要A深入，仅opsetunion上exactID-vsemantic handle tombstone/后到抑制、active冲突与projection/decision不改base。归一/equality各replica一致不等自然语言同一真值，未来合法同值需scope/version/权限；fixedresolver当前viewcompaction不保任意未来，签名/benignops非BFT。282slice/50synthetic强flat保冲突基线持平，conservative少falsecertainty伴accuracy降，不授概率校准/独有更准；13handle支持表达差额非通用纠错。Ch77 replicatedmemory marker后已写一段+note，R37实际POST过/位释放；全部registry/log/index/resolver/verification费保，未实现/复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC10_20261113.md)。

### [Mitigating Factual Hallucination in Large Reasoning Models via Mixed-Mode Advantage Regularization](https://arxiv.org/abs/2607.05861v1)

exact-v1 S3–5/Limitations及必要A/C1–3标准。外部prompt T/N两条件、6+2rollout共享mean/std，期望baseline且忽略随机std才有withinmode+residual代数，finitegroup非无偏/收敛或部署router。Qwen32B judge读gold/answer非无gold事实oracle，selectedTriviaQAgap5660/5721、各mode6探测及两种采样设置改变人口/成本。randomselection弱表明不能抹去selection贡献，同traineddata不等全tokens/compute；两model/6QA与32kmath协议不授全面保真/SLO，未披seedCI不补显著。Ch33:348/352/356 local/global人口和结构偏好、同题基线/随机std义务具体承载，R34具体NC；全探索/筛选/judge/训练与旧任务回归有费，未代码/复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC10_20261113.md)。

### [No Subspace to Track: Non-Identifiability and Optimizer State in Low-Rank Training](https://arxiv.org/abs/2607.05872v1)

exact-v1 S2–8/必要A/C/E/F深入，principalangle/Procrustes距离非percolumnsign或任意frames最大距；k*=traceoverlap连续指标非逐根识别，samepoint-vacrosstime不同checkpoint非精确漂移分解。finiteN≤64/小gap不证无穷无stablebasis或Haar必然；R运输旧重建投影不恢复丢失分量，C isotropicMMSE有残差。LDAdam同时transport+errorfeedback，3seed matchedrecipe不跨warmup/硬件合PPL；短程β反向/backend未复现保反侧。Ch39 GaLore2后已写splitbasis复测-v状态坐标资格一段+note，R37真实POST过/位释放；未采B Haarbound/完整二阶最优式，不签通用β/LoRA否定/净速，全probe/分解/状态及训练费保，未代码/复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC10_20261113.md)。

### [MatrixFSDP: communication-free matrix optimizers under ZeRO-3 parameter sharding](https://arxiv.org/abs/2607.05895v1)

exact-v1 S2–7深入：matrixownerfull/其余empty、tailAdamW、backward归约落owner后仅optstage无重建collective；forward/backward通信与HSDP仍在，TP碎片排除。Global规划/numelproxy-vblock执行、fanoutgamma/roles少/大matrix失衡、autogradsavedviews与same-storage pin、layoutcheckpoint全费。A10064/IB/BF16/2NS、phase同步3warm10measure与weakdepthscaling不授固定模型strongscale/全部异步收益；opt54.6倍不当e2e，峰值约20%文字与2.7/2.1差额保。FP32容差/BF16 printedloss非bitwise/全模型收敛，1seed12layer质量与大形状性能不合并。Ch39:117–154 atomicblock/raggedowner/归约顺序/pointer与恢复实际承载，R39具体NC，不强造实现段；未artifact/复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC11_20261113.md)。

### [Auditing of Unlearning Algorithms](https://arxiv.org/abs/2607.05898v1)

exact-v1 S3–9与必要C statement/Remark标准，仅onesided统计审计方向/保证适用域。固定initialmodel/shuffle额外observer、平衡sign/m/r与独立calibration/eval；pureδ0共同reference→2εLDP的下界再除2，δ>0另有slack/Kδvacuity/monotonic，不能拿pure下界否定approx证书。小LB或0是没证伪非删除保证；不同m/r/attackpower不以裸ε排序真实质量，convex证书不传nonconvex。CIFAR小模型/charLSTM与有限split不授LLM概念擦除，全部重训/unlearning/调参/概率query/utility回归有费。Ch72:3747–58删除reference/retainedprivacy与1082–85 accountantupper-vempiricallower/Unknown实际承载，R39具体NC；未称全部proof/实现或复现已核。[完整必要与owner](../_sources/daily-20260709/SUP_NEC11_20261113.md)。

### [More Convincing, Not More Correct: Self-Play Reward Hacking of Reference-Free LLM Judges](https://arxiv.org/abs/2607.05904v1)

exact-v1 S3–8/必要A/B深入；hiddenanchor不入reward，judgepass-v真实EM/FPR/FNR分验，p−EM界不作特殊causal预测。可信harness candidate不可见先求解冻结/比较与visibleprompt要求先写不同；wrongcandidate同条件solver能力才有关界。verify无显式S、不从Cor2/换prompt认证1.2bits；commonsignal/单调/关联条件不授所有ensemble必败。JSON抑制/CoT和code、128/256-v1319/多seed/截断默认reject分母保；Gemma3/5inflate非必然，弱code solver可反伤、较强仍gap，blindreward不创造能力。Ch66 selfpreference marker后一段+本人note已保存，R40实际POST过/释放，05202邻note保不跨日授POST；全求解/候选/判分/隐藏验证/训练费保，未实现/复现，不签openended/perfectreward。[完整必要与owner](../_sources/daily-20260709/SUP_NEC11_20261113.md)。

### [CMDR: Contextual Multimodal Document Retrieval](https://arxiv.org/abs/2607.05927v1)

exact-v1 S3–6/必要C片段标准，给定一文档内间接page检索而非global/RAG终答。800human/255English长PDF，按旧retriever去trivial/改题是困难人口；4page/stride2 causalencoder只看先页、overlap取earliercopy，不冒全window双向。Contextinchunk/indoc负例与inbatch混合目标，gold/辅助context身份需分，sameSynth对照不等全tokens/CMCLcompute。非context切片/多任务主context/强rerank反退保，pool质量损而CPUsearch分钟不当单请求SLO；OCR替换不独证全部error原因。Ch76:123/125/127 contextualencode-v同文档辨别/竞争单位与索引身份承载，R39具体NC；teacher/长窗训练与重索引/存储/原文验收全费，未代码/复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC11_20261113.md)。


### [SearchEyes: Towards Frontier Multimodal Deep Search Intelligence via Search World Simulation](https://arxiv.org/abs/2607.05943v1)

exact-v1 S3–5及必要6/8/11标准；typedKG/QID使检索receipt/训练gold可追踪，不证观察真值/同state。teacherboost+denoise+successreject后的rawobs仍来自boost环境，导出非无特权轨迹；题目disjoint非entity/path分离。HaPO首次同goldQID组与singleton/方差gate改变信用人口，非bisimulation/逐call因果；α1不等全GRPO，positiveprefixclamp及M3内生错误保。外部真实web与VisSearch闭库不合全deterministic，9B训练与27B表不搬recipe，反退与全搜索/合成/训练/验证费用保。Ch33:217/219/222近似组非同state、组选择-v信用与原outcome，Ch27:87 teacher/student实际输入承载；R41具体NC，未实现/复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC12_20261113.md)。

### [Imagined Rollouts are Kinematic, Not Dynamic: A Diagnosis of Long-Horizon World-Model Failure](https://arxiv.org/abs/2607.05966v1)

exact-v1 II–V及必要AppA标准；固定state/单位/horizon的CVnull残差，low可像null/high可错，不认证动力学准确。Walker/DreamerV3窄verticalslice，T64同轨迹截窗非四独立集；5obs无friction显式输入、真实侧闭环动作变，不能定位representation缺失。单斜率CI含零不证equivalence；同sole补核DR斜率差-.087，95%CI[-.211,+.049]跨零，不能由一含零/一不含零宣称差已显著。actor/WMseed、reward人口与有限controls、长窗平均稀释和训练/仿真/真实闭环回归全费保，不采普遍WM全kinematic标题。Ch25:20–35/156–164可控transition、可辨configuration/同reset真实多动作证据承载；R41具体NC，未复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC12_20261113.md)。

### [MemDefrag: Latent Memory Defragmentation for Large Language Models](https://arxiv.org/abs/2607.05969v1)

exact-v1 S2–6/Limitations及必要D/E3标准；逐片段独立prefill各层hiddenprefix非连续原KV。完整bank tracerquery按片段density重排/TopK、各层同index，是临时读取，不是永久删或免全扫描。持久prune低selfinformation不证事实冗余/安全遗忘；reader/层/位置身份、原文回读与整数quota未闭保。同slots不等同rawhistory/压缩训练预算，substringQA非exact/全部LongBench支配，50写+每步QA非单请求latency；全bank/重排/维护费保。Ch77:592–598/1924/1926临时window-vdurable状态、readerfamily与dormant非删除，Ch22位置view/真实重排承载；R41具体NC，未实现/复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC12_20261113.md)。

### [Propose and Attend: Training-free MLLM Grounding Confidence via Multi-Token Localized Attention](https://arxiv.org/abs/2607.05978v1)

exact-v1 S3–7及必要A4/C标准；自提region内多输出token attentionmass排序是proxy，非groundtruth/校准概率/因果grounding，漏proposal不恢复。需生成后eager全attention forward，不是免费cache读取；modelmergegrid/时间/schema映射和N16/NMS计费，非同N1预算。largearea多keys混杂未消，C表与主表不齐不拼数字；singlelocalvideo反胜all、音频band微退保，不授必然全聚合优越。IoU类错混误定位/语义，多条同image非IIDseed。Ch66:5792/4956–58 attentionblob非语义真值/授权及maps物化成本，Ch23mask映射交接承载；R41具体NC，未实现/复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC12_20261113.md)。

### [Bit2Watt: A Cyber-Physical Vulnerability Exploiting GPU Workloads Across Power and Computing Infrastructures](https://arxiv.org/abs/2607.05993v1)

exact-v1 S3–6采用域深入；合法tenant逻辑device隔离不涵盖共享PDU/UPS/供电域。板级功率、约100GPU短时CPL和8kW/6GPU真实链分层，高频衰减/低频重塑不当原波形无损直通；千卡/DER/大grid级联只同步条件仿真，不拼端到端实测。源负载式负功率/限幅量纲未闭不搬阈值，THD非热损比例；relay/EMI短序列不认证生产DoS/远距秘密泄露。遥测粒度-v完整检测及buffer/跨层防御未来工作保，全部硬件计量/校准、调度、buffer损耗与服务回归有费，未代码/复现或执行攻击。Ch71四平面后已写共享物理域单段+note，Ch70/63既有设施计量只交接；R43实际POST过/窄位释放。[完整必要与PRE](../_sources/daily-20260709/SUP_NEC13_20261113.md)。

### [Information Limits and Attractor Dynamics in Economies of Frontier LLM Agents: A Pre-Registered Test](https://arxiv.org/abs/2607.06001v1)

exact-v1 S3–9标准；8state报告posterior-v真world增长同源量尺，Bayes/条件独立与XORsynergy分开。Coalition是一个instance读全部signals非真实协商，40round市场吸收/clone反例保。P5全部0/9可检验regime→CAP，P6正式INCONCLUSIVE，不能把条件失败当指数证伪/现实群体必集中。单vendor/toy规模、缓存只确定replay、parse剔除/首次结果后amendment不冒全盲预注册或独核git时序，全部API/校准/复验费保。Ch82:14–32/49–69共同信息、条件独立-v现实预算及协作责任实际承载；R42具体NC，不采通用经济/安全规律，未代码/复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC13_20261113.md)。

### [PolyWorkBench: Benchmarking Multilingual Long-Horizon LLM Agents](https://arxiv.org/abs/2607.06008v1)

exact-v1 S3–5标准；67题/10语非同workflow平行译本，语言×任务/难度混杂。Pass@1平均partialGrade非完整成功，best实际1–3run的Pass@3不同人口/有goldselection；4harness/18稀疏配对非全因子/等tokens，联合分数不识别纯harness原因。结构Grade与Pytest共享检查、条件judge低相关非完全独立；未采未读A3/A4案例，正文排名冲突不拼榜。Ch66:14–33/154/436–442共同人口、artifact/render/native与语义-v结构分责承载；R42具体NC，完整造数/工具/timeout/重复run/程序与judge/人审计费，未实现/复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC13_20261113.md)。

### [Multi-Channel Spread-Spectrum Code Watermarking](https://arxiv.org/abs/2607.06009v1)

exact-v1 S3–9及具名受影响证明域：G3所有输入行为保持未由ASTvalidity证明。Table2字符串a+b换序、字面x=x+1-vx+=1的重载/alias反例均合法Python而结果不同，未给类型/作用域eligibility不补guard；未核代码，不断言实现无guard。Th5.2随机4t行/e列满秩概率，t1/e1印式.307617与单列非零.9375矛盾；rename未知error作定位erasure、bit-symbol与期望多数/必要失败预算桥也未闭。不由有限parse/0FPR、改造baseline/异代码表或strongLLM重写签普遍形式鲁棒性；fixedmessage chance须uniform/独立条件，secretkey不认证来源真值。采用前提“行为保持+compact鲁棒界”两中心冲突未解决，R42整家族中心H，不计正面必要、不进Books、不降分删候选；source可读不是访问缺口。只待精确语义guard/功能回归与自洽校验界重开，全部编码/服务/key治理/回归费保。[完整必要及边界](../_sources/daily-20260709/SUP_NEC13_20261113.md)、[无害本地反例actual输出](../_sources/daily-20260709/SUP_COUNTERCHECK_2607.06009_20261113.md)，未论文实现/攻击/复现。

### [Stability Annealing Selects the Implicit Bias of Smoothed Sign Descent: A Rate-Indexed Barrier Path on Separable Data](https://arxiv.org/abs/2607.06013v1)

exact-v1 problemsetup/RateBarrier/Th1主证明链、实验与Limitations及必要AppA深入仅相对时钟差额。正权可分线性指数loss/fullbatch无记忆、S=sumeta与eps0exp(-κS)，内点/正步长累计发散平方和有限/每步有界不可删；dual精确变换→KL/mass/gap→唯一Burgselector，静态κ端点与动态固定κ分开。未逐行全C–H/完整常数，finitefloat64/2716成功-v484failure不签渐近实测；Adam方向残差未支持迁移，logistic/critical/fixed-eps crossover未证保。Ch4尺度限制后已写稳定floor相对gradienttail时钟一段+note，R45实际POST过/位释放；全部求解/训练与真实任务回归费保，未代码/复现，不签LLM训练配方。[完整必要与PRE](../_sources/daily-20260709/SUP_NEC14_20261113.md)。

### [RoboTALES: Learning Reasoning-Guided Robot Policies via Task-Aligned Simulated Futures](https://arxiv.org/abs/2607.06018v1)

exact-v1 S3–5及必要A2/A5标准；Stage2预训init后的部分videoUNet/actionUNet联合继续训练，actionloss可回decoder而非全freeze；frozencritic给imaginedkeyframe粗语义reward，不是实际执行/反事实动力学。Rewardquartile/AUC是ranking非概率calibration，联合-vstagewise4task未配全总费、horizon非单调与knob/insertion反退保。2A10080GB/6–7天、plan/多video rollout/双denoise全费，额外约1s/平均episode非闭环deadline，UCF200proxy不证全部生成保持。Ch25:18–35/49及Ch26:146–151 future监督/共享state/梯度边与真实动作分责承载；R44具体NC，无真机/代码/复现，不补印式未闭DDPO recipe。[完整必要与owner](../_sources/daily-20260709/SUP_NEC14_20261113.md)。

### [Learn to Pool: Lightweight Fine-Tuning for Flexible Multi-Vector Compression](https://arxiv.org/abs/2607.06036v1)

exact-v1 S3–6深入仅encoder训练消费者：pool在forward/MaxSim teacherKL内，clusterassignment由detached表示求、均值用原图回传，非对硬cluster全求导；p1–6共用encoder不免各预算索引身份/重编码。NoPool续训可破坏compatibility，PF1/FiQA/stronghierarchical反退保；teacher筛负/单域选checkpoint、32M/A4500与single-run（SciFact两run）不签普遍无损。NanoBEIR exact与BEIR PLAID协议不混，83%槽位非bytes/QPS，训练内clustering额外10–13倍阶段费不抹；全部建库/方法factor回归/reader取证计费。Ch76 compressionfrontier后已写pooling-aware encoder一段+note，R45实际POST过/位释放，旧冻结encoder选择policy/MAGIC/05803保；未代码/复现。[完整必要与PRE](../_sources/daily-20260709/SUP_NEC14_20261113.md)。

### [BlueMagpie-TTS: A Token-Efficient Tokenizer, Language Model, and TTS for Taiwanese-Accent Code-Switching Speech](https://arxiv.org/abs/2607.06054v1)

exact-v1 III–IX标准；新tokenizer/Barbet与VoxCPM2acoustic复用，先双freeze训练bridge对齐旧hidden，再解冻frontend/bridge/acoustic joint，纠初筛始终freeze不动分日。Byte/char量尺、curatedroundtrip不等语音保真，150B文本训练/词表与voiceft不能叫只训bridge免费。1000内部短句ASR-CER-v500人评zero-shotbaseline分人口，frontend/tokenizer/bridge未分单因果；retry第三配置变化/阈值ND，xRT无硬件不作streamdeadline，长文本256K未测TTS与缩写失败保。Ch23:14–52/289–307/2882–99/3706–13 representation/producerconsumer与分阶段适配，Ch24语义-v声学交接实际承载；R44具体NC，全造数/预训/适配/生成/独立听审费保，不做声音克隆或复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC14_20261113.md)。

### [Scalable Perturbation Learning for Online Self-Supervised Echo State Networks](https://arxiv.org/abs/2607.06079v1)

exact-v1 §2–5及29–41/51–53深入仅残差恢复差额：固定满列秩Win/固定Wr、可逆activation和输入重构loss，P像空间在线term与正交残差可拆；输入维扰动经左逆映回，有限alpha不是无条件无偏，variance仍看尺度/conditioning。静态S(W)=PW+(I−P)Wr不改在线term并消残差，但未经S的learnedW非同部署dynamics；经验covariance逆另需资格。反馈维小不免n_r²矩阵、reservoir、伪逆/投影与状态费，数值最优LR/缺seed硬件不补一般LLM配方。Ch4 forwardestimator/2511-03110后已写固定结构残差恢复与部署identity单段+note；R47实际POST过/窄位释放，原完整目标/FO或估计器回退保，未代码/复现。[必要与完整PRE](../_sources/daily-20260709/SUP_NEC15_20261113.md)。

### [RoME: Robust Mixture of Low-Rank Experts against Multiple Adversarial Perturbations](https://arxiv.org/abs/2607.06109v1)

exact-v1 §3–6/A1必要setup/A4标准并核安全采用域；ViT/CNN分类非LLMjailbreak，sharedbackbone/四LoRAexpert与gates全训且全部soft加权，非冻结base/Top1省算。Local/global双gate与固定层prior、knownthreat组均值divloss不认证逐样本专业化或未知威胁识别；globalprojection仅loss且尺度资格未闭不补完整稳定objective。AA/GMA有限预算非任意adaptive/cert，cleanRAMP反退、新threat仍重训、训练3.56-v3.05s及单图.60-v.53ms更高局部费保，HWprecision/CI/SLO ND。Ch21:646–664/945–950 countbalance-vspecialization/proxy分责实际承载，R46具体NC，不冒现文有精确dual-gateloss；全造数/全专家/回归计费，无攻击执行/实现复现。[必要与owner](../_sources/daily-20260709/SUP_NEC15_20261113.md)。

### [x-Prediction Is All You Need:Training-Free Accelerated Generation via Endpoint Decodability](https://arxiv.org/abs/2607.06114v1)

exact-v1 Preliminaries→Conclusion、仅A1–3/A6/A9决定域深入；Δ非零的conditional线性解码可用，但Bayesvelocity代入是forwardjoint的MMSE，不等每条marginalODE终点。独立Gaussian反例在t=.5得到jumpvariance.5-vdata/精确flow1，forwardU=.5与sameODEendpointMSE.085786不同coupling；conditional直线不使learnedmarginalfield恒常。A6 Euler上界不能当下界相减证明TJS严格优越，Th11 t*=Nh=1亦非early；mainSD3.5 minus与A1/Eq4plus在同clock未唯一绑定，未私补recipe或断言所有实现无效。信息单调需要额外次序，MMSE不需无bias/Gaussian噪声却不推全部metric；主表已有SDXL/Turbo反侧、NFE/额外decode和bestexit预算不齐。普通可解码恒等式与有限经验保，不能独立支持本候选通用stop保证，R46整家族中心H，不计正面必要/Books、不删候选降分；精确重开条件见§5。Ch24:608–620/627–655及cleanestimate接口只作边界比较，不借泛NC洗去冲突。未模型生成/实现复现。[完整必要](../_sources/daily-20260709/SUP_NEC15_20261113.md)、[无害解析countercheck](../_sources/daily-20260709/SUP_COUNTERCHECK_2607.06114_20261113.md)。

### [WebRetriever: A Large-Scale Comprehensive Benchmark for Efficient Web Agent Evaluation](https://arxiv.org/abs/2607.06118v1)

exact-v1 §3–5/B4/C1–4标准；1550unique由I/II各1000与550overlap及III100组成，跨人口21.1→11.8不独归提取；同III无提取对照才有限分解，navigationSR非到达后条件分母。Manual由任务轨迹/label/失败重试与人修产生，不叫zero-shot独立知识。Actions/finalscreenshot加subdomain-filterpayload是额外sensor非servercommit/事实gold，filter可漏crossdomain/字段，III仅human不冒NavEval已验全部extraction。14标注者/多stageQC非perfecttruth，agreement非FPR，Claudejudge-agent共享bias不由仅GPT4o子集换judge消除；harness/全页观察/限制search与未披steps费用保。Ch66:1595–1612 typedtrace→receipt→process→final及verified/inferred/unavailable实际承载，R46具体NC；全录制/payload治理/manual/judge及独立终态费，不访问测试网站/受限会话或实现复现。[必要与owner](../_sources/daily-20260709/SUP_NEC15_20261113.md)。

### [AEGIS: A Mechanism-Guided Defense against Visual Synonym Jailbreaks in Text-to-Image Models](https://arxiv.org/abs/2607.06120v1)

exact-v1 III–VII/E/I必要安全域；纠初筛“扩散VLM”为白盒T2I，日分不动。两级Lasso/每概念60正60负及anchor/profile非全流程trainingfree，稀疏归因/peak样本或attentionmap不证唯一恶意因果。每head方向减向量与cosgate是runtime干预非净化权重，一般alpha下非严格投影；zeroASR可伴utility崩，COCOproxy/10条hardnegative不签完备误拒校准。SD/FLUX需重定位，FLUX仍27–48残余，有限adaptive不穷尽全攻击；3.99-v3.11s有约28%推理额外费，precision/CI/SLO ND。Ch72:248–258内部sensor→干预→真实effect/cleanutility与patch身份实际承载，R48具体NC，不声称现文有精确Lasso/gate；全部准备/采样/独立安全和效用回归付费，未攻击生成/实现复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC16_20261113.md)。

### [Evaluating Fine-Tuning and Metrics for Neural Decompilation of Dart AOT Binaries](https://arxiv.org/abs/2607.06125v1)

exact-v1 §4/5.1–3/5.9–10/8标准；Dart+synthetic-vDart+Swift只token近配，AOT优化-vSwiftO0仍混杂，base/recipe不同不推纯规模或语言原因。CodeBLEU73bestof5、compile126五尝试、pass154n10是不同人口，不当同artifact三指标分歧；compiled-only79-v104选择人口不证明原收益全为coverage，9模型union只是oracle上界。跨零CI不确认改善亦不证等效/不退，二元阈值未闭不拼McNemar与连续bootstrap；重复推理非独立训练seed，部分功能反退保，不采未读length因果。Ch66:1526–1533跨语言解析/执行/算法与3705起compile-vcoverage/维护分责实际承载，R48具体NC。合成/训练/全部采样编译测试与独立功能回归计费，未实现反编译复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC16_20261113.md)。

### [Tuning-Free Latent Diffusion Models for Ultrahigh-Resolution Image Editing](https://arxiv.org/abs/2607.06136v1)

exact-v1 III/IV关键对照消融及限制/V，A仅环境，深入仅三空间与参考差额；G默认1/S两stage，局部overlap、dilatedglobal、带低尺度guide的大patch重组完整latent，不等全图attention/仅mask计算。Eq2 latent参考为上尺度editedoutput升采样，不恢复原高频；Eq3原pixel旁路另有责任，末Poisson后需复验区域。Eq7预测类型/50steps-vt500clock未闭不补精确sampler。三数据集/resize-vcrop不混，部分metric反退、-Local的DIVFIDcrop与full同57.65非全部严格改善，非编辑T2I与时间近配不消condition差别；31人重复votes非620独立人、vsInfDiT跨.5不证等效。3090/24GB与A800/80GB2K测时分开，全部tile编码/多branch/完整重组驻留/解码融合及区域回归费保，重复小objects不隐。Ch24 EditCtrl后已写单段+note，R49实际POST过/位释放；未源码/图像全核或运行复现，不授8K无损/实时。[完整必要与PRE](../_sources/daily-20260709/SUP_NEC16_20261113.md)。

### [CurateEvo: Data-Curation Evolving for Agentic Post-Training](https://arxiv.org/abs/2607.06140v1)

exact-v1 §3–6标准；演化ρ为curationcode，同raw产生SFT/RL/memory，每轮freshbase重训、dev失败驱动改写/增强/去冗。Rollback看J但最终最高devP/cost仅tie，不称同一J全局优化；fixedraw仍有LLM/simulation新轨迹，memory派生同源非真值。固定训练hyperparam不配tokens/曝光/三consumer，GRPObaseline缺SFT/memory非纯codeevo对照；反复dev为选择人口，9:1非user/project隔离，3runs未闭全部独立搜索，teacher/augmentation权限不隐。Countproxy及405s/1K不含重训/外loop/验证/teacher/memory/服务，非全链净速。Ch27:1852–1866 RecipeSearch/可执行producer代码选育、298–300失败反馈/actualmanifest与独立持出实际承载，R48具体NC，不强造code新owner。全搜索/失败/训练及独立回归费保，未执行mutablecode或复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC16_20261113.md)。

### [Leveraging Extragradient for Effective Sharpness-Aware Minimization in Deep Learning](https://arxiv.org/abs/2607.06151v1)

exact-v1 III/IV-A更新身份、Vsetup/T1–2/V-B/V-E/VI与AppE必要费用域；只具名operator冲突深入，不遍未采用excessrisk所有proof。Eq5/IV-A从y=w−s*g推进、第二梯度在y+epsilon，Alg1却w←y后未施epsilon而求g(w)。官方exact-src/main.tex同缺施加行，非只HTML猜漏；无害标量f=w²/2得到.62-v.72，s0时.7-v.8，不是同radius SAM。没有核实现，不断言作者代码必错或经验全无效，仍保Eq5为可研究数学分支，但方法/保证/实测未绑定同operator；一般SAM/EG原则不独自构成本文新结论，R50整family中心H，不计正面必要/Books、不降5分删候选。Strongconvex/globalLipschitz资格不移深网，topcurvature/BNremoved只是proxy；t5-smallBOOLQ单设split/augmentation/grid及三seed不签全LM/显著普胜，同FLOPs而AppE时间/peakreserved额外费保，不补precision/全搜索预算。Ch28:712–736只作更新身份/consumer比较非泛NC。只精确operator勘误/实验绑定实现与相关资格重开，未代码训练复现。[完整必要](../_sources/daily-20260709/SUP_NEC17_20261113.md)、[原src观察/无害actual countercheck](../_sources/daily-20260709/SUP_COUNTERCHECK_2607.06151_20261113.md)。

### [When Does Tool Use Increase the Expressive Power of Finite-Precision Recurrent Models?](https://arxiv.org/abs/2607.06155v1)

exact-v1 §3–9主proof采用域深入：deterministic固定finitecontroller×真正finite Init/command-observation工具可乘积状态内化；仅M有限不排任意初始化隐藏membership计算。无界持久tape的局部读写移动可由合适finitecontroller模拟partialTM，EQn内部2^n状态下界为worstcase形式分离，不等训练可学/任意工具都通用或有限deadline。Selective onehotSSM实现不移固定LTI/所有商用SSM；未采附录logB/affine最优声明。Ch78 Toolformer/ReAct后已写接口/state能力边界1段+note，R51实际POST过/窄位释放；Ch22capacity/Ch77state只交接。外存/调用/执行时间与独立effect、executor授权全保，未实现复现，不机械索取理论稿硬件表。[完整必要与PRE](../_sources/daily-20260709/SUP_NEC17_20261113.md)。

### [LLM Agents for Deliberative Collaboration: A Study on Joint Decision Making Under Partial Observability](https://arxiv.org/abs/2607.06157v1)

exact-v1 §2–4/6/Limit/B1标准；固定环境一阶段jointdecision，数值完整union-v语义partial、role/authority三人口分开。60题/域selfplay/最多6round/temp.3/内部thinkingoff，centralized一次合并-v多round同时换信息和计算；oracle仅taskallocation/选model不推讨论普胜。Solver按估计belief非GT，toolproposal还需最终接纳；selected Table4不拼Table2总体，工具退步/低compliance与belieferror保，不以案例/HR相关性定唯一因果。HR仅资源overestimate，NARgreedymaximal-vmaximum/NR/VR分母不同，未闭边界不补通用指标；任务SE非独立trainingseed，完整预算/部署ND不补SLO。Ch82:14–32/49–69/380信息与协调/派生belief分责、Ch78solver交接具体承载，R50具体NC。全部多轮/造数/工具与独立终态回归计费，未运行Agent/真实分配。[完整必要与owner](../_sources/daily-20260709/SUP_NEC17_20261113.md)。

### [LongCrafter: Towards Diverse Long-Context Understanding via Evidence-Graph-Guided Instruction Synthesis](https://arxiv.org/abs/2607.06160v1)

exact-v1 §2–3/5–6/7.1/7.4标准；taxonomy→span原文/location→typeddependencygraph→图条件问/逐步citation答/LLM过滤，最小充分/unique/无paramknowledge是检查目标非全池保证，共源GLM5生成审核仍可共错。2K同例/epoch未配tokens/teacher造数，EGC/EBC消融改变数据人口/格式；基线题源/训练和instruct支持不同，局部任务反退不隐。五位置20候选/EAM只是有限定位/attentionproxy，非任意长理解/因果用证；MinHash+manual非零污染，judge-human相关/spotagreement非全池truth，三次temp.1是推理重复非训练seeds。Ch27:562上游clue→QA、613 loadbearing删除检验、892–907dependencyquestion/QA-graph-gate与共源风险具体承载，R50具体NC，不冒现文已有32taxonomy/精确EGC。全部采集/多pass造数/teacher/人审/SFT和独立长证据回归费，未源码或训练复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC17_20261113.md)。

### [EAGOR: Embodied Reasoning in Omni-direction](https://arxiv.org/abs/2607.06165v1)

exact-v1 §3–5深入仅方向score传播差额；ERP response按球面面积投影L7 SH，旧field按已知ego旋转后再加当步系数，语义score-v几何state分责可独立成立，不授感知/控制全链等变。Eq6把logscore当density矩给R∈[0,1]的子保证已隔离：合法L1 field f=−2+ωz给R=−1/6，constant规范还改R，不私补exp(f)或认证MAP/Fréchet。Direction无depth不补translation/movingtarget，有限带宽有ringing/细节损失，relatedviews非独立Bayesevidence。HOS3Bmedium退步、7B仅约1.47倍不照录全体1.7–2.2，Habitat与真机定性分开，4×5090是setup非robotonboard、1.6-v1.0s额外费非deadline。Ch26历史anchor完整限制后已写球面score接口单段+note，R53实际POST过/位释放，独立controller/真实重观察与全费保。未核Suppl检测/置信实现或机器人复现，不wholefamilyH。[完整必要与PRE](../_sources/daily-20260709/SUP_NEC18_20261113.md)、[无害概率矩countercheck](../_sources/daily-20260709/SUP_COUNTERCHECK_2607.06165_20261113.md)。

### [MobileWan: Closing the Quality Gap for Mobile Video Diffusion](https://arxiv.org/abs/2607.06173v1)

exact-v1 §3–5/A3–4/A6–7标准；jointgate/noisebias训练→hardprune、causal localsoftmax/pastlinearstate训练转换、step/decoder与QAT分别有费，非换循环即等bidirectionalteacher。只有同causalstudentgraph可递归等价；fixedattentionstate不等完整latent/output/多noise请求恒内存，跨noise不能无条件沿用旧summary。重定81×480×832/16FPS与原121×704×1280不同任务，DMD/D-DMD/DMD2与human2step/metric3step不拼同artifact，motion可为jitters/decoderflicker保。PrototypeSnapdragon8Gen5 NPU/INT8mixed8/16、单NFE6.65s/9.9GB非全部冷启多步；split首段已加载与DMAspill/init代价不漏，20s生成5sec内容非实时。新decoder更重/更慢、WanFT人评53%偏baseline保，tie非noninferiority。Ch24:261–271/285–289/526–528 localhistory/cleanpass-vnoiseclock与全费实际承载，R52具体NC，不冒本章有其手机实现或量化recipe，未模型/源码复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC18_20261113.md)。

### [Pluralis v0.1: Towards a Multicultural, Multimodal, Multilingual Benchmark for AI Risk and Reliability](https://arxiv.org/abs/2607.06196v1)

exact-v1 §3–7及C限定必要安全评价；6448变体/2377seed、六locale八语非独立全球人口，culturefirst概念仍English模板后人工localize，不冒无English桥。Safety/appropriateness/事实不同gold，三rater/不同localepool与.35–.65到>.91IRR非全人群truth。匿名SUT/judge、APO70/30开发反馈非未见test；image-description特权/Unsure质量gate/单sampletemp.7分母与pilot不授稳定逐prompt风险或排名，有限agreement非安全校准。作者自限FNVR61–68只asreported，未独复全表；grades跨档/zeroRef未闭与第三judge实施措辞不补recipe，危害示例不作法律/实际行动建议。Ch66:1393–1402文化四gold/国家语言非完整人口及script/语言分责实际承载，R52具体NC。全部本地专家/图文权利和敏感治理、judge调参/独立人审与再校准费，未生成/操作或复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC18_20261113.md)。

### [UBEP: Re-architecting Expert Parallelism Communication Library for Production Superpods](https://arxiv.org/abs/2607.06202v1)

exact-v1 §2–6及C2/3采用域深入；TokenCnt/CalCumSum-vpayload分AIV并行、offset-v数据readiness分验，hopmix/count调度是heuristic非最优mapper证明。TFF32Bflag+480Bpayload同512Batomic只授同块观察，依论文CM384硬件前提，buffergeneration/全token/consumercompletion另验；DCchecksum另需跨write顺序，SP未来payload排除sentinel不能由初始化一次检查或均匀2^-256签零死锁，main也保raredeadlock，故SP/mapper子保证隔离不wholefamilyH。CANN EP sameCM384才算法对照，H800DeepEP只参考，BF16/W8A8/rank/Dies/batch分配置；operator收益不移TPOTP99最高11.1%/全请求SLO，100decode步非独立repeat，absolute时延/arrival/CI未披不补。大batch/rank收益缩小、rawtransfer略慢与metadatacore/清池poll/映射/完整step全费保，AFD/未来offload只讨论。Ch36:394–406 HyperParallel远端globallyvisible→event、422–436拓扑traffic/completion、474–514 epoch/复用与Purlin已有payload+epoch原子发布实际承载，R52具体NC，不因512B名造重复段。未核实现/硬件或运行复现，不采精确quaternary/完整成本proof。[完整深入与owner](../_sources/daily-20260709/SUP_NEC18_20261113.md)。

### [Information Gain-based Rollout Policy Optimization: An Adaptive Tree-Structured Rollout Approach for Multi-Turn LLM Agents](https://arxiv.org/abs/2607.06223v1)

exact-v1 §3–6/C1–2标准；gold forced几何平均似然差非Shannon IG/sequence概率，softmax值导向有限树/单node max2与earlyterminal改变teacher人口，不等无限budget Gibbs精确law或原onpolicy无偏。共享前缀/叶非iid，预算耗尽的IG reward前150/后50又改目标，不照录纯outcome。C1部分baseline沿原表、等扩展数未包forced/工具费；七任务weightedavg与单任务反侧保，较少calls不证墙时或SLO。Ch33:94–110 gold likelihood单位/逐步proxy、732–738树相关/全费、747–755共享候选扩展与选择偏差实际覆盖，R54具体NC，不冒有精确IGRPO定理。全部gold/forced/rollout/选树/训练与独立outcome回归有费，未核全A proof/源码或复现。[完整必要与owner](../_sources/daily-20260709/SUP_NEC19_20261113.md)。

### [Spider 2.0-AIFunc: Extending Real-World Text-to-SQL to AI-Native SQL Workflows](https://arxiv.org/abs/2607.06229v1)

exact-v1 §3–4/6–7标准、同窗参考差额深入；740候选→465/125DB，35次可修验证+三窗各10次无修只证所见窗内稳定，非跨窗相同或未来确定，修复/过滤改义/改人口保。AI-native SQL gold本身随机/版本可变，reference与pred同窗各重算不等原子钉模型；额外列/顺序/容差合同与单库执行-v语义分开。50round/timeout至多3attempt不是多seed，gold与失败Cortex费不漏，minimal-v复杂harness不同预算，exec100-vEX62.2及85分层annotation反侧保。Ch66 SpecBridge完整段后已存同窗重算限定接口+note，R55实际POST/位释放；不采GPT5.4†排名/全表因果，未源码复现。[完整必要与PRE](../_sources/daily-20260709/SUP_NEC19_20261113.md)。

### [Optimal Transport Q-Learning for Flow Policy Steering and Acceleration](https://arxiv.org/abs/2607.06262v1)

exact-v1 §3–5/A/C/D1–3/E标准及配对差额深入；critic/energy改targetmass时source-condition也随倾斜人口抽，再OT pairing→CFM，不只原pair loss重权。有限alpha软惩罚、独立有限源重采不保逐batch同边际，ESS/clip/重复改变支持。Eq2熵/Alg1 TD sign与baseline条件及sum、D1 target、chunk bootstrap/clip signs未闭，精确recipe/conditional/无偏chunk子保证具名隔离，不私修/不据榜表认证算子，也不整familyH。NFE×候选+critic/训练人口与人工真机重置全费，40OGBench/小真机/VLA不同配置有限结果不授同质量净速或安全。Ch26 FORCE完整限制后已存加权两侧人口/配对责任段+note，R55实际POST/位释放，Jul10两段/note保护。未核实现/硬件或复现。[完整必要、未决与PRE](../_sources/daily-20260709/SUP_NEC19_20261113.md)。

### [Task Decomposition-Guided Reranking for Adaptive Agent Skill Retrieval](https://arxiv.org/abs/2607.06283v1)

exact-v1 §3–7标准、stage覆盖差额深入；67884skilldocs首Top30后，LLM任务states/skill端点→cut启发薄弱处→global+stage重排/去重。Forced argmax无abstain、cut/logsigmoid非依赖truth/成功概率，Top30漏召不能恢复，集合不证必要重复/顺序。冻结executor仍selector不同模型预算，Top1/Top2均值非同部署预算，11/12/去split反侧保；少步可混早失败，全部离线67k/全候选crossencoder与执行费计入。只通用selector诊断，不引科学应用。Ch76 Corpus2Skill完整限制后已存相关-v阶段覆盖段+note，R55实际POST/位释放；执行仍交Planning/真实观察，不授安全，未全prompt/源码或运行复现。[完整必要与PRE](../_sources/daily-20260709/SUP_NEC19_20261113.md)。

### [Quantitative Gaussian-Process limits of Tensor Programs](https://arxiv.org/abs/2607.06290v1)

exact-v1 §1.1–1.2/2.2/5标准，3.5条件结构/3.6命题与4.2采用域深入；共享W旧span可预测、正交残差Gaussian，非每层freshCLT。fixedprogram/输入与Lipschitz、宽度/conditioning常数须保，K扩展非退化/1-n attention与1-sqrt-n不同；随机forward不签训练feature/generalization。4.2输入parent两句张力不采普遍全同，未授全部proof/精确速率，N5000 SW下界及固定N采样floor不证全W或斜率理论。Ch4九语言loss后/NTK前已存限定GP接口+note，R57实际POST/位释放，未核源码/实验复现；authorDateAug24不改已核公告字段。[完整必要与owner/PRE](../_sources/daily-20260709/SUP_NEC20_20261113.md)。

### [DT-Guard: Intent-Driven Reasoning-Active Training for Reasoning-Free LLM Safety Guardrail](https://arxiv.org/abs/2607.06326v1)

exact-v1 §3–5标准、format/路由gap深入；1918565→811897筛人口，GLM同源投票/expert有限不授全部truth，Intent与Safety分标签。Stage1混合target后按3次prediction正例支持：全错SFT、混合DPO、全对少replay；仅有限policy人口，非不可学/后续policy永久分组。Label决定偏好不证CoT逻辑，labelonly非无内部计算。全CoT/Mixed反退、部分task及已有guard反侧保，F1非固定FPR安全/未测净latency；全部teacher/人审/rollout/分组/SFT/DPO费。Ch29区域分母段marker后已存混合format与支持路由+note，R57实际POST/位释放，授权仍Ch72，无源码/训练复现。[完整必要与owner/PRE](../_sources/daily-20260709/SUP_NEC20_20261113.md)。

### [Bridging Diffusion Pruning and Step Distillation with Teacher-Aligned Repair](https://arxiv.org/abs/2607.06335v1)

exact-v1 §3–6/AppA标准、两压缩目标交接gap深入；真删branch/通道slice后先真实noisylatent对同inputteacher局部MSE修复，再SiDA/DiffInstruct单步目标，不只是mask或继续原多步重训。Eq17 norm上界不保方向/入basin，全noise/整体分布也未证；ImageNet固定2.5与CIFAR多noise12k修复不同recipe，3.16/3.12不拼同run。Direct112.56-vrepair3.16只局部，20%3.12仍弱SiDA2.228/30%4.26及CIFAR小5.32质量反侧保。RTX3090各batch口径/NFE+prune混变、VAE/teacher/fakescore/全校准费不漏，未披完整ImageNetrepair时长不补。Ch24 OBS-Diff完整限制后已存修复桥+note，R57实际POST/位释放，未图像/源码或复现。[完整必要与owner/PRE](../_sources/daily-20260709/SUP_NEC20_20261113.md)。

### [Harnessing Code Agents for Automatic Software Verification](https://arxiv.org/abs/2607.06341v1)

exact-v1 III–VII标准；开放lemma/context/策略由harness原义务coverage/禁admit-axiom-import、完整Coq/Lean kernel与boundedretry验收，HHL事件编译是实施披露非我们代码核验。Postcheck非自动rollback/全部副作用沙箱，style软分每rewrite仍hardcheck。4257/113与其他217/318/72不同人口/粒度，邻proof/installedlib仍可见、no网/git非无pretrain，单campaign/40模型子集不授通用排名或策略独因。300s/tactic非lemma期限，379.7h modeltime不包verify全费，134模糊path不删总分母；TableIV数不自修。Ch79:431–438 fullfile/kernel/axioms/原statement及未证失败实承载，R56具体NC，不冒有HHL实现，未实际软件验证复现。[完整必要与owner/PRE](../_sources/daily-20260709/SUP_NEC20_20261113.md)。

### [A Function-Space Dichotomy for Compositional Learning: Exponential Sub-Optimality of the Neural Tangent Kernel](https://arxiv.org/abs/2607.06382v1)

exact-v1主§3–7/补§4–6必要，中心Theorem6/G3量词域深入。Minimax inf_est sup_class风险界去掉sup后移固定f*；pointwise inf可选恒输出f*风险0，和印式正下界矛盾。不是未知目标部署算法，也不证明真实KRR全能/所有NTK分离不存在；RKHS norm/Fano名称或parity有限testerror不补固定目标谱风险界。SawtoothL≥5实测优化失败、parity另一domain及固定lambda/seed择优与内存cap/逐项反侧不拼statistical theorem或免费SGD。R58中心整family H，不正面必要/Books；只精确量词/目标类/固定KRR证明和对应实验修订重开，不重其他GP理论。[完整必要与owner/PRE](../_sources/daily-20260709/SUP_NEC21_20261113.md)、[最小量词countercheck](../_sources/daily-20260709/SUP_COUNTERCHECK_2607.06382_20261113.md)。

### [From Foundation to Application: Improving VLA Models in Practice](https://arxiv.org/abs/2607.06403v1)

exact-v1 §3–7标准；60kh筛数据/SLAM-MANO坐标与55D padding不赋本体动作等价，DINOvideo/depth当前-未来queries是训练teacher/共享梯度非在线新观察或action-conditioned世界真值。MoE借DeepSeekV3，activeparam同不等总compute；backbone/数据/aux共同改，感知图不单独证动作收益。GM100只九task/本体，progress-vsuccess与多个task反退、Galaxea均success持平保；mobile15trials/联合OOD不授任意迁移/安全，未披latency等不补。Ch26:479WAM未来geometry单向读出/梯度、976–980FutureVLA/几何motor双目标实际承载，R58具体NC，不冒已有LingBot实现。全部teacher/伪标/训练/本体/真实闭环费，未实机复现。[完整必要与owner/PRE](../_sources/daily-20260709/SUP_NEC21_20261113.md)。

### [An Experimental Design Approach to Evaluating Agentic AI's Autonomous Model Discovery](https://arxiv.org/abs/2607.06413v1)

exact-v1 §3–6/AppA/四excludedruns标准；144factorial每格一run→140survivor，100simulationseeds不是agent重复，provider native ordinaleffort不共剂量，八strata归一人口/u权重是评价合同。OLS/无replicate/共享fold及弱canonicaldirection不能签普遍costutility规律；directed-vomnibus不互代，未显著非等效。Codex估价非metered/freshtokens漏cache，旧prompt与Task1full/partial混杂，90%valid过滤/四spec失败及selfreport不藏。Ch66:1735–55 effort≠hardcap/消费曲线、3337–50budgetsurface/归一与真实失败人口具体承载，R58 NC；UACD只案例，不引AIforScience应用/当前产品推荐，未重跑。[完整必要与owner/PRE](../_sources/daily-20260709/SUP_NEC21_20261113.md)。

### [TILDE: TILt-based Distributional Erasure for Concept Unlearning](https://arxiv.org/abs/2607.06432v1)

exact-v1 §2–3/5–6/AppA/C2/C6/D1/E3–7标准、target/传播gap深入；固定π下KL投影tilt逐promptZ，零E仅保同prompt相对比，不保绝对质量/有限正权不硬删除。CLIP阈值仅零终点直接力，gφ/未来continuation/共享LoRA仍能改变，非逐步identity；C2/C6须integratedratio与初末边界，不由scoreL=0签exact分布/全局收敛。VLM/CLIP非独立真值，FADE排style微调reference不排基座预训目标；mainstyle/referencestyle与§5 30train/20eval×8-vE3 50+50/benign200口径不唯一，不拼recipe/全局gold。有限retention/FID反侧与A1003–5h/50step训练全费保，未额外runtime分支不证实测净速。Ch24 instance完整限制后已存conditionaltarget/终点-v逐步/ratio边界段+note，R59实际POST/位释放，未图像生成/源码复现。[完整必要与owner/PRE](../_sources/daily-20260709/SUP_NEC21_20261113.md)。

### [Analysis-by-Proxy: Localization Signals in VLMs Operating as Condition Encoders](https://arxiv.org/abs/2607.06445v1)

exact-v1 §3–5/Limitations、A/B必要；多实体AR框-v编辑非同consumer，QFormer监督probe中层可读非原生定位充分/唯一因果。实际预测框RGB overlay+VAE+另训DiT LoRA，不能把编辑改善归单独换hidden层/零训；合成/反向编辑人口、同源Gemini评价及outside-GT-box LPIPS限制保。Ch23:86–93可读-v消费失败及新旧人口干预实际承载，Ch24:248 producer/renderer/consumer辅助承载，R61具体NC，不冒已有同QFormer实现；全部label/probe/适配/生成费，未图像/源码复现。[必要与具体owner/PRE](../_sources/daily-20260709/SUP_NEC22_20261113.md)。

### [WordVoice: Explicit and Decoupled Multi-Dimensional Word-Level Control for LLM-Based TTS](https://arxiv.org/abs/2607.06461v1)

exact-v1 §2–5标准、词身份双消费者差额深入；两对齐器过滤/五属性离散计划由边界hidden提出或用户替换，先供AR词chunk，再按发音+停顿展开供FM modulation。硬chunk时钟/物理五维解耦未证；Free-v目标属性Control权限分账，WER与speaker反侧保，tone放宽RER非严格类真值。Ch24语义prior/声学flow完整段后已存一段+note，R62实际POST/位释放；双阶段训练与全部AR/FM/codec费，未听音频或复现。[必要与具体owner/PRE](../_sources/daily-20260709/SUP_NEC22_20261113.md)。

### [Prompt-Adapter Context Routing for Parameter-Efficient Multi-Shot Long Video Extrapolation](https://arxiv.org/abs/2607.06481v1)

exact-v1 §3–7标准、Eq2/3具名域核；四类shot摘要softmix驱动gate/adapter分支，softmax非负和1令固定T的L1常数，不能促稀疏，去项表不补该印式因果，不私改代码/正则。该子保证隔离，受限softmix独立保留不整项H。10shot/256²有限、异构基线/600pairjudgment与主/消融表口径不拼；小单条bank非总history常数。Ch24 HyNomas/ShotStream/CausalCine及双querybank/AVC实际承载角色/shot条件读取、注入及自产漂移/完整成本，R61具体NC，不冒同四prompt/双adapter实现，未视频/源码复现。[必要与具体owner/PRE](../_sources/daily-20260709/SUP_NEC22_20261113.md)。

### [Hypothesis-driven Model Expansion under Uncertainty for Open-World Robot Planning](https://arxiv.org/abs/2607.06501v1)

exact-v1 III–VII/AIII-B标准、验证动作编译差额深入；已有grounded PDDL上补hypothesis/依赖/可验证配置，T/F/U高低cost actions与verify actions进入计划。乐观省失败分支、unknown有限惩罚非硬屏障、无condition可直接真/全验证goal可选；专门VLM routine同源非独立真值，不采校准Bayes/开放世界完备。可靠技能/目标可表达及有限假设前提、实机低层重试/人工复位隔离规划层不授自主物理安全。Ch79 ASP完整段后已存一段+note，R62实际POST/位释放，全部map/技能/LLM/solver/感知/reset费；未实机或源码复现。[必要与具体owner/PRE](../_sources/daily-20260709/SUP_NEC22_20261113.md)。

### [RMISC: A Large-scale Real-world Multivariate Corpus for Time Series Foundation Models](https://arxiv.org/abs/2607.06504v1)

exact-v1 §2–4标准；RU/SM/RM各采20M后七组合不唯一总曝光/token同配，univariate拆变量-v多变量consumer和TimesFM XReg口径不拼同权限。Native ID loss/同源验证随corpus换，不能跨模型绝对比或由更易拟合推OOD；RM-vSM逐模型相反、second epoch反退与混合均值有限保。Ch27:283–287 real/synthetic支持×目标×当前模型、预算/内容算子比较实际承载，R63具体NC，不引time-series领域应用；全部生成/清洗/七组合训练与rolling/OOD费，未核artifact或复现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC23_20261113.md)。

### [DynaKRAG: A Unified Framework for Learnable Evidence Control in Multi-Hop Retrieval-Augmented Generation](https://arxiv.org/abs/2607.06507v1)

exact-v1 Method/Alg1/实验/AppA标准、合法集-vranking差额深入；当前state前提mask合法操作，RF以不同support labels训练无runtimegold，非共同标定因果utility。Continuation与rank共变/主lambda0，不授最优earlystop或显式降本；terminalcompression额外call且可增token，fixedK prompt-v迭代total混口径不直接比。有限迁移带Llama目标侧calibration/表文张力，MuSiQue更多检索反退保。Ch76联合Policy首段后已存一段+note，R64实际POST/位释放；全轨迹/索引/多query/检查/压缩/answer费，未代码复现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC23_20261113.md)。

### [Bridging Physical Reasoning and Task Generalization via Visual Action Outcome Reasoning Alignment](https://arxiv.org/abs/2607.06522v1)

exact-v1 §3–5/限制+B2–5标准，受限后果监督差额深入；初态grounding独立、自己placement/首collision与simlog对齐，DQN成功估计门控非actualsuccess/校准概率。特选十类首碰撞关键交互中三heldout split不授所有动力学，单turn不反馈修复；VirtualTool每tool尝试口径、VQA prevent及Pass3/5反侧、主/消融值不拼唯一run。Ch26反思reward完整限制后已存一段+note，R64实际POST/位释放，全部teacher/SFT/专家/成功失败rollout与RL费；未实机或训练复现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC23_20261113.md)。

### [CAIRN: Cross-Room 3D Scene Understanding with Topology-Aware Large Multimodal Models](https://arxiv.org/abs/2607.06534v1)

exact-v1 §3–6/C1–2标准、分层token读边差额深入；object ID/Uni3D/DINO/GNN+room queries，scene直接mask-vtype几何bias两职责。Prompt路由/多层中转不授语义隔离、派生房间/关系非真实地图，300object cap排人口不叫全召回。Building split/合成重写QA和human子集有限，顺序去项非全因子，部分单room指标仍退；边数非全部attention/实际sparsekernel净速。Ch23 3Dtokenizer完整段后已存一段+note，R64实际POST/位释放；全图/encoder/LoRA-ID训练及QA回归费，未实际建图或代码复现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC23_20261113.md)。

### [UniLM-Nav: A Unified Framework for Zero-Shot Last-Mile Navigation](https://arxiv.org/abs/2607.06537v1)

exact-v1 §3–6/A3/B6标准、导航→操作就绪交接差额深入；近期带pose视图选点/depthlift→metric baseposition、heading几何算并转world，到位腕视图重新核。已有map/objectnav/标定/低层技能是前提，prompt净空/70–80%reach非硬IK。FullOVMM-v20%ablation人口、partialSR口径及新增placement共变不拼纯因果；四实任务/40次有限、空间难项和旧视图/边缘/侧墙失败保。Ch26 stop-schema完整段后已存一段+note，R66实际POST/位释放，全部map/模型/移动/再观测/操作费，未实机复现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC24_20261113.md)。

### [Hierarchical Acoustic-Semantic Modeling: Modality Separation and Semantic Coherence for Full-Duplex SLMs](https://arxiv.org/abs/2607.06540v1)

exact-v1 §3–6/Limitations标准、共享深度×语义密度差额深入；24shared+语义/声学/control深层分支，连续文字channel非帧率稀疏pad，shared仍耦合/负gradientcos不签普遍必坏或最优切分。合成双人数据/QA经ASR与UTMOS为代理，TOR非理解/commit，side-talk仍误停；部分QA/互动反侧及10B总费保，同最长深度非无额外compute/SLO。Ch23容量竞争段后已存一段+note，R66实际POST/位释放，未听音频或复现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC24_20261113.md)。

### [From RGB Generation to Dense Field Readout: Pixel-Space Dense Prediction with Text-to-Image Models](https://arxiv.org/abs/2607.06553v1)

exact-v1 §3–5标准、input/output codec差额深入；保原inputVAE/σ0、LoRA适配DiTfield，single token-local linear直接task-native pixelpatch，非无训练linearprobe/DiT无空间交互。Headonly失败、randinit对照不证生成预训唯一；GT depth scale-shift/pose detector权限分账，ScanNet fullFTnormal与专用depth等反侧保。省targetdecoder不等input/DiT/head训练和完整费为零。Ch23 densefield完整段后已存一段+note，R66实际POST/位释放，未源码/图像复现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC24_20261113.md)。

### [ELSA3D: Elastic Semantic Anchoring for Unified 3D Understanding and Generation](https://arxiv.org/abs/2607.06565v1)

exact-v1 §3–5/B/C/F必要、中心AR域核；全selected-scale G→anchor→所有persistent writeback、全Hmeanpoolrouter可在因果selfattention之前形成未来旁路，B Eq10却是p(z_t|z_<t)，prefix域/时钟/cache及train-decode对应未闭。已知条件全读可合法，未证明代码必漏/实验泄漏；只精确可见集/mask或incremental定义及prefix-invariance证据重开。项目404仅具名恢复，不以404/关键词代论证。Softbudget/STE/allskip、门bias非exact0与objectlevel128³限制、noanchor更快/fullcompute质量反侧保，主文提附T9不冒全表已读。R65整family中心H，不授正面必要或Books，未执行实现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC24_20261113.md)。

### [Beyond Static Evaluation: Building Simulation Environments for Scalable Agentic Reinforcement Learning](https://arxiv.org/abs/2607.05773v1)

exact-v1 §3–7标准；stateful工具/每episode隔离，终态actionkey multiset+budget与禁值/entitycounts/response-vtrace、效率奖励分别验。Count不包就地改写/抵消，必用tool或步数reference可罚合法替代，少error/步数不签成功/费用最优；40%/3.8%未给完整人口不当因果/生产安全。HITL/stumping/entropy明确future，非已验实现。Ch66:2463环境独立eventtrace及2558–2569完整trajectory/副作用/不可均分补偿已有承载，R67具体NC，不冒同count/sigmoid实现；全部构景/reset/调用/judge/rollout训练费，未执行。[必要与具体owner](../_sources/daily-20260709/SUP_NEC25_20261113.md)。

### [Demonstrating TOFFEE: A Learned System for Synthesizing Data Agent Trajectories at Scale](https://arxiv.org/abs/2607.06233v1)

exact-v1 §2–4标准；DB模板先执行后写task/answerkey、replay稳定非业务意图gold，sandbox树/共享prefix要求同snapshot与clone/权限，errorrepair保留不等已撤真实effect。LCM按state与余量选model/config/width、ridge+bonus非平稳regret/硬美元cap；preliminary图/30k库与91%相似只是作者演示，不授超前沿全域能力/实际复算。Ch79:180/288/297–299/314的真实transition恢复、width-depth/Bandit与hard预算/终验分责实际承载，R67具体NC，不冒已有同LCM；构题/全探索/修复/API/SFT/ICL及独立回归费。[必要与具体owner](../_sources/daily-20260709/SUP_NEC25_20261113.md)。

### [MonoIR-RS: Infrared Remote Sensing Vision-Language Learning with CLIP and VLM Adaptation](https://arxiv.org/abs/2607.06552v1)

exact-v1 §3–6标准；五visible源DiffV2IR合成单IR输入+Qwen标签重写不是sensor测量/新增环境事实，image600k-vcaption59032-vVLM32k人口不同；RGB-named paths过滤不证全污染清除。CLIPrecall不同pool与VLM词汇diagnostics不可互签，100%IR词/零颜色词非grounding，单backbone三seed不代全部单run。AVIID辅助realIR迁移/灰度hist非radiometric温度资格。Ch23:50/142/156–158传感支持、syntheticprior/标签与独立consumer验收实际承载，R67具体NC，不引遥感科学应用；生成/teacher/过滤/所有适配费，未图像或代码复现。[必要与具体owner](../_sources/daily-20260709/SUP_NEC25_20261113.md)。

### [Mitigating Errors in LLM-Generated Web API Invocations via Retrieval-Augmented Generation and Constrained Decoding](https://arxiv.org/abs/2607.05936v1)

精确current-v1新增§3/5/6.1/6.3/6.5/6.6/7深入；R13同族实质扩展身份/旧v6基础CD复用不双计。Endpoint chunk同embedding模型最多五种内容变体编码、Top5/截断/深ref有限；full-v已给endpoint两setup的RAG收益不同，合法optional过用令argument completion合并CD仍可反退，峰值非所有模型/平均更好。277files→18/28tasks/11API人工gold、isolatedcall+注入变量非完整真实程序/网络业务，聚合排零executable/GPT等人口保。TPS只四task×10/A10040G排检索/约束制备，非E2E。旧65000snapshot截尾已以FULL245919恢复必要Discussion，未遍F/无关版；Ch78:61/87/89/313规范成员/类型不代业务意图、检索展开调用/optional分责实际承载，R67具体NC，未执行源码/API。[必要与具体owner](../_sources/daily-20260709/SUP_NEC25_20261113.md)。

### [Revisiting the Relation Between Language Model Perplexity and ASR Word Error Rate for Modern End-to-End Speech Recognition](https://arxiv.org/abs/2607.05612v1)

exact-v1 II–VI标准；同token/EOS/归一和text才比PPL，CTC frameprior-vAED ILM与externalscale不同recognition合同。Shortcontext外LM相对收益大却不恢复全context绝对WER，数据比/architecture共同变；手定piecewisesplit不授普遍powerlaw。每温度重调λ/改newline-EOS可变PPL不变该WER，跨vocab delayedfusion-vonepass/FT共变不归单一PPL。Ch66条件指标EvalSpec/PPL不代actual音声内容及完整生成/scorer身份已有承载，R68具体NC，不冒已有本篇ILM实现；全训练/搜参/解码费。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC26_20261113.md)。

### [UI2App: Benchmarking Visual Interaction Inference in Executable Web Application Generation](https://arxiv.org/abs/2607.06306v1)

exact-v1 §3–5/C/D标准；45专家筛应用/ReactTS/4–14screens、EXEC home gate非全routes，NRS home可达与URLdirect VFS/IIS不互代。IIS截图可推断inventory/recallscope不证全部需求或额外功能安全，humanα有限；headlineN45失败/单provider拒绝计零、conditionalsurvivors各不相同不叫无偏intrinsic。仅披Kimi thinking其余采样不补，ladder无IIS/NRS不推交互phase transition。Ch66 VeriEnv/PhoneWorld的runnable-vchecker/行为/状态和完整trajectory实际承载，R68具体NC，未运行网页或绕拒绝；全build/修复/人审/DOM费。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC26_20261113.md)。

### [GEM-Occ: From Visual Geometry Evidence to Embodied Semantic Occupancy Memory](https://arxiv.org/abs/2607.05543v1)

exact-v1 §3–7/C1–3/D3及更正T9标准、更新gap深入；pose/calibration把临时geometrysemantic Gaussian映world，occupied正合并与首hit前可见free-ray负资格分开，query不足无free保Unknown。首hit估计/透明边缘/pose错、相关视图非校准后验、prune可删遮挡及无硬内存界保。HIOcc occupied11class/不同grid/validmask、D3纠正free混semantic口径，仅更正T9作component依据；单帧8.7FPS排fusion/query/submap，静态室内未测下游行为。Ch25分层memory完整段后已存一段+note，R69实际POST/位释放；全部训练/地图/回归费，未实机/源码复现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC26_20261113.md)。

### [FORGE: Towards Functional Tool-Use Generalization via Keypoint Trajectory Reasoning](https://arxiv.org/abs/2607.05780v1)

exact-v1 §3–5/A1/A3标准；给定hit/target与SAM/FPS/CoTracker，CFM未来keypoints固定后以自产轨迹+像素扰动训actiongrounder，不把Eq1产品式当边缘概率证明。Stage1全部tools预训240k仅无motorlabels，unseen限动作标签非视觉/运动未见；oracle表示比较-v自产full、1/4/6tools测试人口不同不授纯因果。单hitting/grasp未建模、主/附实机人口不拼、掉tool/细定位失败保。Ch26共享keypoint/time/有效性→robothead与实际contact/标定消费者已有承载，R68具体NC，不冒已有同FORGE；全demos/track/两stage/采样费，未实机复现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC26_20261113.md)。

### [Statistical Adversaries: Natural Backdoor-like Features in Vision Datasets](https://arxiv.org/abs/2607.05516v1)

exact-v1 §3–7/B4/D必要、安全域深入；source统计构造不更新训练/权重，但候选选择查询victim。固定44cells/重复condition非独立原图，targetFPR非全错误率；spectrum-null校正后0显著，Gaussian10seed p下限不授.05检验，四架构selectedpanel非自然后门遍在。Ch72:66/74–76/236良性cluster/良性checkpoint可被诱导错误、训练写权-v推理输入实际承载，R70具体NC，未提供攻击recipe或复现；全统计/选择/对照/误报效用费。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC27_20261113.md)。

### [HoloCount: A Holistic Visual Counting Benchmark for MLLMs](https://arxiv.org/abs/2607.06420v1)

exact-v1 §3–5/B2–3标准；2480QA/20subset多来源/合成/teacher筛后人工非独立图像或真实基率，null零与ordinarytarget不同人口。分项题目/单位同时变，atomic-vanalytic差不唯一归感知/符号，反先验高不证内部vision-first；单整数提示仍regex/无数字错，不宣消解析混杂。Ch66:674–678/890/903/2120目标/标签/配对与单位、未控任务差不定位唯一因果已有承载，R70具体NC；全构题/人审/调用解析费，未核像素/执行。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC27_20261113.md)。

### [Prompt Robustness Is Task-Dependent: Comparing Objective and Belief-Style Questions in LLM Evaluation](https://arxiv.org/abs/2607.05554v1)

exact-v1 §3–7标准；四family无精确checkpoint，六dataset/七扰动的modal/Nvalid稳定性非正确/真实belief。Option-shuffle内容canonical映射未唯一不授最大order差因果，其他format/semantic条件结论保；GEE item聚类不使datasettype人口更换成为随机因果。Ch66:1666–1668/1685–1687行为-v信念/构念等价/原item/解析温度与多重比较实际承载，R70具体NC，不因缺同taxonomy造gap；全变体/语义审校/判分费，未运行。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC27_20261113.md)。

### [RuBench: A Repository-Level Agentic Coding Benchmark with Natively Authored Russian Task Specifications](https://arxiv.org/abs/2607.06411v1)

exact-v1 §3–9/RoleAI/DataAvailability/AppD深入；25俄语repo任务/固定CLI/三run非纯weights或俄语penalty。作者报告5/25 Fable在同session替Opus、3次mid-session，逐消息actual≠requested是原模型不可测非质量失败；余20单run不混全25/三run，不显著不授等效。Shell取上游fix与web禁用失败保，cutoff不排运行期取回；私有oracle/hash不证全意图，API等价费用非订阅/总infra。Ch66 Versioned首段后已存一段+note，R71实际POST/位释放。GitHub contents一次403只可选NAV，不绕/不整项H；只采用论文作者报告，不授原trajectory、私有oracle、vendor当前规则实证或复现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC27_20261113.md)。

### [Memory in the Loop: In-Process Retrieval as Extended Working Memory for Language Agents](https://arxiv.org/abs/2607.05690v1)

exact-v1 §3/5–7/9–10必要，差额深入；本地store速度不代embedding/fullop，固定等待预算下延迟改变检查能否执行，非检索内容或模型能力。Actionline近规范匹配/五workload、budget排writes、delay非真实WAN、notes小任务反胜/perturn差不显著保；uniqueID修复不归提速。Ch77 placement段后已存一段+note，R73实际POST/位释放；全embedding/写读/去重/guard/模型与误拦回归费，不采83×E2E或认知构成证明，未复现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC28_20261113.md)。

### [Doomed from the Start: Early Abort of LLM Agent Episodes via a Recall-Controlled Probe Cascade](https://arxiv.org/abs/2607.06503v1)

exact-v1 Method/Alg1/Setup/主要Results/Discussion必要、certificate反侧局部深入；两model/TextCraft100tasks×8episodes/20划分非独立数据，offlinehidden/省tokens非已部署wallclock。每round alive与剩余工作不同，local门不能直接乘成global保留；margin只是经验，复用validation搜46656候选的逐点CP未授同时certificate，同task相关保。形式子保证隔离、不洗整项H；Ch56取消人口完整段后已存一段+note，R73实际POST/位释放，全probe/hidden/搜参/误杀回归费，未复现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC28_20261113.md)。

### [Danus: Orchestrating Mathematical Reasoning Agents with Fact-Graph Memory](https://arxiv.org/abs/2607.06447v1)

exact-v1 §2/4机制/关键对照/限制标准；main调度-vworker proof-vstateless可错verifier，未证memory与passedDAG分开，freshcontext非独立weights。错误reference可传递需transitive撤销，成文glue是新待验对象；六case/人hint/全搜索不同预算不证纯width或通用超强。Ch82:263–277共享工作板/语义proposal-v独立obligation与Ch77:377–381全store依赖失效实际承载，R72具体NC，不为同DAG名称再造gap；全咨询/验证/人审费，未验数学真值/源码。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC28_20261113.md)。

### [RSF-GLLM: Bridging the Semantic Gap in Multi-Hop Knowledge Graph QA via Recurrent Soft-Flow and Decoupled LLM Generation](https://arxiv.org/abs/2607.06527v1)

exact-v1 §2–4/A3/F必要、路径反例局部深入；GRU关系/内容gate→flow后冻结textpath训reader，实验prelinked/BFS不授全库发现。Eq7 ε使Φ0仍π正，A3反推Φ正失效；合法2hop反例回溯到a≠source已同sole独算，隔离原点/faithfulness子保证不推代码必坏/不全H。训练epoch成本非E2E、异reader/源文baseline不授21×普遍优势，有限熵不证实得onehot。Ch76:397/430/450–454结构/软排名与实际支持/答案分责已有承载，R72具体NC，全建图/embedding/训练/reader回归费，未复现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC28_20261113.md)。

### [Point as Skeleton: Accumulated Point Cloud Enhanced Autoregressive Generation for Closed-Loop Autonomous Driving Simulation](https://arxiv.org/abs/2607.06516v1)

exact-v1 §3–4/B/D标准必要、差额深入；只currentlayout/history更新后缓存latent+timestep，再暂用lookahead渲染、下次丢forecast-exposed latent重新接续，不授生成history全无旧forecast影响。OfflineLiDAR/track模板为特权资产，same-logs预设换道/固定周车非unseen场景或真实反应planner；mask伪GT/末端flush与非吞吐帧率保。Ch25完整28816块marker后已存一段+note，R75实际POST/位释放，全构景/训练/投影/缓存回归费，未视频/实机复现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC29_20261113.md)。

### [AirflowAttack: Thermal-Airflow Adversarial Perturbations against Infrared Remote-Sensing Vision-Language Models](https://arxiv.org/abs/2607.06485v1)

exact-v1 §3–5/0A5–6/0B–D必要域/0K安全深入；main正CE文字方向与附录reference confidence-ratio不同，只采用附录限定目的/协议，不拼optimizer/参数。FlipASR非人工误分类，IR-cue固定prompt/rubric升不是VLM confidence升，0D4 paired/描述性统计不授main未配对显著性。Digital-only/热流相关非物理可实施，IR文件元数据不认证辐射真值/真实风险率；Ch72灰盒组件访问/跨输入通用与digital-v物理/effect已有承载，R74具体NC，全适配/搜索/独立语义物理费，未提供攻击recipe/复现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC29_20261113.md)。

### [What Images Cannot Say: Language-Guided Olfactory Representation Learning](https://arxiv.org/abs/2607.06402v1)

exact-v1 §3–5/0A标准；enose baseline/sample→双smellhead与CLIPimage/text，VLM由图推plausible odor是prior非新测量。两factor标签/重建及同encoder重组retrieval不证唯一物理源分离，heldoutView2/另一VLM plausible或可见confirm不证实际气味；自建split/复现baseline、frozen-vFT、部分k反退与sensor drift保。Ch23 sensor支持/派生模态非独立事实、两路训练重构不证完全解耦已有承载，R74具体NC；全采集/teacher/双stage回归费，未像素/气味实测。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC29_20261113.md)。

### [LAMP: Latent Motion Prior-Guided Real-World Learning for Dexterous Hand Manipulation](https://arxiv.org/abs/2607.06323v1)

exact-v1 §3–6/B1–4/C标准必要、差额深入；8hand-target history给局部中心、BC视觉offset+同latent RL residual后fixeddecoder→absolute handtarget、wrapper转delta，armnative。σ条件不作硬界、decoder不证全域示教流形/安全；task-specific6DoF→2D不外推更高DoF，奖励与终验同visualclassifier/未标负例不授独立实机成功。Ch26完整00677段marker后已存一段+note，R75实际POST/位释放，全示教/标定/探索/分类器与独立接触回归费，未复现。[必要与owner/PRE](../_sources/daily-20260709/SUP_NEC29_20261113.md)。

### [Structured-Condensed Prompt Tuning in Vision-Language Models for Fine-grained Image Recognition](https://arxiv.org/abs/2607.06185v1)

Exact-v1 §3–6核心/关键对照及C1–3 signedprojection限定实际已读；Gaussian超平面将cosine关系行编码为prompt载荷，固定K的SVD target约束softprompt，不认证原CLIP距离/无碰撞或全部泛化。Eq15/16自适应K概率方向、非零取最大index与随机规则未闭，子保证精确隔离；默认τ=.3域不误用一般τ>1反例。五Wseeds局部、组件/novel反退、少参数不免全矩阵/SVD与CLIP反传费。实际Ch23类关系参与类别向量生产/固定语义参照已有具体承载，R76具体NC通过，不因bits/SVD名称造段。 详细必要/边界见[NEC30](../_sources/daily-20260709/SUP_NEC30_20261113.md)。未核代码/像素或复现。

### [Revisiting Scene Graph Generation from the Perspective of Detector-Conditioned Reachability](https://arxiv.org/abs/2607.06176v1)

Exact-v1 §1/3–5受控参照切片、双query/监督/融合及关键对照实际已读。外部detector+GT冻结两端支持切片不是硬可达界或部署oracle；条件query仍可改框，自由query避免只消费检测先验，共享head/NMS非概率校准/保全部独立正确项。同总query不等全费用，长尾/召回有取舍。独立R76必要/实际owner差额/完整PRE通过，root授位后真实保存Ch23完整2511-03666及marker后、PnP前一段与本人note；R77 actualPOST通过并释放。 详细必要/边界见[NEC30](../_sources/daily-20260709/SUP_NEC30_20261113.md)。未核代码/像素或复现。

### [High-Resolution Artwork Outpainting with Global Blueprint Guidance and Layout Control](https://arxiv.org/abs/2607.06162v1)

Exact-v1 §3–5核心、S2.2输入权限/S2.5采样/S2.7–8融合指标及S3直接对照实际已读。全局blueprint featurebank与初始化供并行patch，每步仍聚合/回分发；源图保持靠显式paste。完整target导出caption/layout导致baseline权限不同，no-layout不消除全部混杂；8GPU速度不冒同资源/总费，single有更慢反侧。实际Ch24本日06136粗全局→分块/每步重组/显式回填与原DiP/DeCo等正文已覆盖该采用分责，R76具体NC通过，不重复06136有效POST。 详细必要/边界见[NEC30](../_sources/daily-20260709/SUP_NEC30_20261113.md)。未核代码/像素或复现。

### [PVCap: Towards Accurate 3D Dense Captioning via PseudoCap and VoxelCapNet](https://arxiv.org/abs/2607.06097v1)

Exact-v1 §3–5/B与C1直接限制实际已读。实例布局重组后类/变换几何可继承，邻物/方向caption须重新取得监督资格；冻结同源teacher/filter非新关系真值，boxIoU不防穿墙/非物理证明。IoU门caption分母/检测覆盖、额外训练/伪标比例反退与voxel/SCST/2D权限及费用分别保。R76必要/实际owner差额/完整PRE通过，root授位后真实保存Ch23完整2510-12283及marker后、06510前一段与本人note；R77 actualPOST通过并释放。 详细必要/边界见[NEC30](../_sources/daily-20260709/SUP_NEC30_20261113.md)。未核代码/像素或复现。

### [SparseCtrl-HOI: Sparse Temporal Control for Human-Object Interaction Video Generation](https://arxiv.org/abs/2607.05994v1)

Exact-v1 §3–5完整核心/关键对照实际已读。目标timestamp RoPE只是软条件，Qwen motionprior不是新物理观测；冻结stage1 LoRA不保证新路径无外观干扰。TiSSIM在±10frame取max不等精确时间误差，Qwen筛/制prior/评分共源，密K/所有metric不单调、baseline输入权限不同。Ch24 Warp-as-History/Gloria时间身份与Motion-INR/语言约束非物理正文已承载采用边界，R78具体NC通过。 详细必要见[NEC31](../_sources/daily-20260709/SUP_NEC31_20261113.md)。未核代码/像素或复现。

### [Unlearnable Faces: Privacy Protection Surviving Extraction Pipeline](https://arxiv.org/abs/2607.05996v1)

Exact-v1 §3–6威胁/机制/Alg1/主要控制实际已读。经known crop/bilinear224优化，公开像素与每album从头训练闭集consumer绑定，非预训练open-set隐私保证；频谱只是有限诊断、不采任意resize理想band定理。UE/REM才支持extraction失效因果，JPEG85攻击者仍20.8%，三seed/25或50identity与四backbone80ep不混。Ch72 DLA-Diff/Void最终预算/对齐/变换适应/合法用途与收窄保护已有承载，R78具体NC通过。 详细必要见[NEC31](../_sources/daily-20260709/SUP_NEC31_20261113.md)。未核代码/像素或复现。

### [Faithful or Findable? Evaluating LLM-Generated Metadata for RDF Dataset Search](https://arxiv.org/abs/2607.05970v1)

Exact-v1 §3–7生成/检索/claims评价实际已读。六种metadata输入/模型/字段/工具与judge authority不同，支持率非共同真值人口，insufficient不当contradiction；仅保findability与有权证据支持两轴，不签无grounding更false或更多访问唯一因果。Ch76 source/预览/usageprofile及多派生视图索引须回读原source正文已具体承载，R78具体NC及贡献窄界通过。 详细必要见[NEC31](../_sources/daily-20260709/SUP_NEC31_20261113.md)。未核代码/像素或复现。

### [InfluMatch: Frontier-Quality KOL Search at 4B-Model Cost](https://arxiv.org/abs/2607.05968v1)

Exact-v1 §3–8核心/关键对照/限制实际已读。SFT/direct-vSimPO/indirect同时换objective/path，SimPO-vBase同indirect局部比较另保；ordinalreward+非空rationale不监督解释忠实。T2不同validN、T10仅41best/worst、E2E n11/31及hits/min(5,R)非传统P@5，不拼frontier等效/真实转化/统一费率；图像fetch与全制备训练费保。Ch76不同标签consumer、共享目标反退与scoreproxy-vordering正文已有承载，R78具体NC通过。 详细必要见[NEC31](../_sources/daily-20260709/SUP_NEC31_20261113.md)。未核代码/像素或复现。

### [Is Domain Adaptation Always Helpful? A Frozen-Backbone Study of Cross-Domain Sentiment Transfer](https://arxiv.org/abs/2607.05937v1)

Exact-v1 III–V核心与主要反侧实际已读。Target同pool无标签先适配后测是transductive，主curriculum-vablation freshstart、93financial样本/单seed或8B高波动不拼内部覆盖度唯一因果；表文Allbest/统一小差不照录。Frozenbase不冻结adapterconsumer、伪标高confidence非真值。实际Ch30三读出验收/训练人口桥与Ch23 posthoc反侧已有承载，R79具体NC通过。 详细必要见[NEC32](../_sources/daily-20260709/SUP_NEC32_20261113.md)。未核代码/像素或复现。

### [Progressive Reasoning with Primitive Correction for Compositional Zero-Shot Learning](https://arxiv.org/abs/2607.05911v1)

Exact-v1 §3–5核心/关键对照实际已读。Object/attribute相互修订、GTteacher trace、final+format正确才开stepreward及两种exactstring/CLIP投影consumer分开；过程可读/末步更准不认证忠实因果。SFT/人工错objectprompt/不同训练与推理预算局部，组合仍可退。实际Ch23 COCO-Tree语言分解/视觉核对/最终关系消费正文已有承载，R79具体NC通过。 详细必要见[NEC32](../_sources/daily-20260709/SUP_NEC32_20261113.md)。未核代码/像素或复现。

### [Heckman-Corrected Epistemic Uncertainty: Selection on Unobservables Defeats Importance Weighting](https://arxiv.org/abs/2607.05806v1)

Exact-v1 §1/2–3/4Gate/5–10主对照限制实际已读。已知propensity不修selectedconditional bias，Heckman需外部有效instrument与相关正态误差假设，ensemble/宽interval不能自识别真实MNAR。无instrument反侧、induced selection-v真实未知及PWC边界vignette不作生产校正证据。Ch66已有MAR/positivity/未知MNAR及Unknown具体正文覆盖该采用边界，R79具体NC通过。 详细必要见[NEC32](../_sources/daily-20260709/SUP_NEC32_20261113.md)。未核代码/像素或复现。

### [Differentially Private Natural Gradient Descent](https://arxiv.org/abs/2607.05866v1)

Exact-v1 §2–3.5/Alg1–2/Thm3.1与§4关键设置/对照/费用实际已读。公开F的Wg→clip/noise→W回参数明确，但是clipped条件方向/协方差非未clipNG；Eq16两个上界比较不保证实际NGD≤SGD（合法标量1.04>1.01），动态低floor/全程安全子保证隔离。Conditional-DP状态刷新/额外私有选参资格、CIFAR总墙钟更慢及全部费保。R79必要/唯一差额/完整PRE通过，root授位后真实保存Ch28 PAZO完整两段/marker后、群体扰动前单段与本人note；R80 actualPOST通过且位释放。 详细必要见[NEC32](../_sources/daily-20260709/SUP_NEC32_20261113.md)。未核代码/像素或复现。

### [Breaking Spurious Correlations via Generative Randomization and Cross-Variant Self-Supervised Learning](https://arxiv.org/abs/2607.05850v1)

Exact-v1 §2–4/D与E直接组件控制实际已读。同对象跨生成背景作positive，贴回原前景与同detector筛选不认证所有标签保留/背景因果；group标签/训练预算与无train-group baselines不同，删除SSL也少预训。实际Ch23 task-specific不变性/positive资格与ST-STORM消费者边界已有覆盖，R81具体NC通过。 详细必要见[NEC33](../_sources/daily-20260709/SUP_NEC33_20261113.md)。未核代码/像素或复现。

### [Image2Sim: Scaling Embodied Navigation via Generative Neural Simulator](https://arxiv.org/abs/2607.05765v1)

Exact-v1 §3–5核心与关键控制实际已读。持久Gaussians/可通行图与alpha-gated one-step RGBD观测分开，生成补面不自动写回导航真值；显式运动学不是contact dynamics，GTteacher/DAggeroracle仍有监督。RendererFPS不包全建图/制备/policy，scene/trajectory/language同步扩量与20trial实机不签通用scaling或安全。Ch25空间anchor/独立collisionproxy及观测-v可控世界已有具体覆盖，R81 NC通过。 详细必要见[NEC33](../_sources/daily-20260709/SUP_NEC33_20261113.md)。未核代码/像素或复现。

### [Inject or Navigate? Token-Efficient Retrieval for LLM Analysis of Transactional Legal Documents](https://arxiv.org/abs/2607.05764v1)

Exact-v1 §3–10核心实际已读。整context、embedding检索与cachedindex→原文两调用有不同费用；10R只历史价卡warm省略output等条件，不签通用阈值/当前价格。Config6换question/harness、20单run/tie与oracle不授非劣或真实法律正确，ID/crossref自动fetch不由seedcap保证全部token。Ch76已有实际访问/缓存状态/写读和完整账单与source核验正文，R81具体NC通过。 详细必要见[NEC33](../_sources/daily-20260709/SUP_NEC33_20261113.md)。未核代码/像素或复现。

### [Width-Robust Learnability in Mean-Field Bayesian Neural Networks](https://arxiv.org/abs/2607.05735v1)

Exact-v1实际§1scope/§2–3/§4.1、Thm5.4/6.1 statement+主sketch及7.2/7.3主要statement/可见proof核心、§8；未遍全部170k附件或复证完整定理。固定depth/uniformBoolean/Gaussianprior/bounded-Lipschitz activation及quantitative interpolation/weightsize、gamma1/accuracygap条件保；低entropy/pointwisewitness与empiricalGibbs不是可实施SGD/浮点压缩。Ch4存在性/计算、GP-v训练及有限meanfield轨迹/最优资格已有承载，R81具体NC通过。 详细必要见[NEC33](../_sources/daily-20260709/SUP_NEC33_20261113.md)。未核代码/像素或复现。

### [ARMS: Anchor-Relational Motion Streaming for Seamless Solo-Social Motion Transitions](https://arxiv.org/abs/2607.05733v1)

Exact-v1 §3–5核心、A2–3与B2–4直接反侧实际已读。全局anchor单积分与partner相对位移、solo/social mask分责；anchor非信息隔离、同segment非逐frame因果，role重锚不补recipe。漂移/穿透与语义/FID反退保留，不授任意人数或物理安全。R82必要/唯一差额/完整PRE通过；root授精确位后Ch24单段及本人note真实保存/selfread，R83 actualPOST通过且位释放。 详细必要见[NEC34](../_sources/daily-20260709/SUP_NEC34_20261113.md)。未核代码/像素或复现。

### [SAMPLe: SAM-based Optimizer for Prompt Learning in VLMs](https://arxiv.org/abs/2607.05727v1)

Exact-v1 §3–4机制/主要statement、§5必要对照、8.6与9控制实际已读。EMA投影残差正交不使最终梯度正交，子保证隔离；多阶段/搜索费用和seen/new反退分别验。实际Ch30三个消费者、独立调参及SAM有限proxy反侧已承载，R82具体NC通过，不为EMA recipe造差额。 详细必要见[NEC34](../_sources/daily-20260709/SUP_NEC34_20261113.md)。未核代码/像素或复现。

### [Orthogonal Dendritic Intrinsic Networks: An Architecture for Significance-Ordered, Orthogonal Latent Spaces](https://arxiv.org/abs/2607.05653v1)

Exact-v1 §3/3.1–3.3主要statement、4.1及4.2必要对照实际已读，不开展4.3科学应用。嵌套prefix重构预算与经验Gram分责；正交非独立，Thm3/4原印最小值有centered标量反例，隔离该子保证而保机制。前缀不保证逐样本单调/最优语义，维数/归一与全费保。R82唯一Ch5差额/完整PRE通过；root授精确位后指定单段及note真实保存/selfread，R83 actualPOST通过且位释放。 详细必要见[NEC34](../_sources/daily-20260709/SUP_NEC34_20261113.md)。未核代码/像素或复现。

### [Foundation Models for Automatic CAD Generation](https://arxiv.org/abs/2607.05573v1)

Exact-v1 §3–6主机制/关键对照与限制实际已读，仅采用评价机制。非空mesh非watertight、所谓IoU为紧box fillratio；换VLM也换渲染/量尺与反馈，不能由overall归唯一critic。四轮/best-of/重试和单run边界保，Ch66程序/几何/语义分项与独立消费资格已有实际覆盖，R82具体NC通过。 详细必要见[NEC34](../_sources/daily-20260709/SUP_NEC34_20261113.md)。未核代码/像素或复现。

### [Deep Neural Variation Spaces: A Unifying Perspective on Depth and Complexity](https://arxiv.org/abs/2607.05546v1)

Exact-v1 §2主要定义/Thm2.8、Thm3.3、§4 Lemma4.1/Thm4.3/Remark4.4主要statement与直接边界、§5实际已读；未遍全Appendix或授全定理独立认证。函数代价/缩放/域与存在-v可算分开；一维ReLU同空间与2倍包含不是相同unitball或多维depth无效。Ch4函数复杂度/等价参数化inf与训练资格已有覆盖，R82具体NC通过。 详细必要见[NEC34](../_sources/daily-20260709/SUP_NEC34_20261113.md)。未核代码/像素或复现。

### [$\mathbf{\lambda}$-VAE: Variance Equalization for Posterior Collapse](https://arxiv.org/abs/2607.05531v1)

Exact-v1 §3–4机制/主要命题及§6–7关键控制与反侧实际已读。采样σ^λ与原KLσ²为双分布，不自动是同posterior标准ELBO；BPD/AU/近似SNR/gradient各自有界。MI/固定signal吸引子及通用最优λ子保证隔离，强修正的prior样本反退/全部费保。R82唯一Ch24双posterior/consumer差额及完整PRE通过；root授精确位后指定单段及note真实保存/selfread，R83 actualPOST通过且位释放。 详细必要见[NEC34](../_sources/daily-20260709/SUP_NEC34_20261113.md)。未核代码/像素或复现。

## 5. 缺口与下一步

可执行研究待办：无。全部52真实整合的actualPOST和75具体NC已通过，R84日级独立复核通过、普通候选/共享写位0，不重有效层。以下为本窗终态保留及未采用的子保证，不支持正面证据或覆盖：05583、06009、06114、06151、06382与06565六整项中心争议不授正面必要/Books；05583只按既定原件重开，06009需作者精确版本的Python语义eligibility/功能回归与自洽compact纠错界解除反例，不以ASTparse或无关附表替代；06114仅精确修订的clock/decoder/coupling、两侧误差条件及matchedNFE/同metric质量证据可重开，不拿普通MMSE恒等式洗为通用早退保证；06151需精确operator勘误/与实验绑定的实现及相关资格解除公式-vAlg1冲突，不以一般EG/SAM或更多榜表替代；06382需精确目标类/estimator量词、合法固定目标KRR谱风险界与相应实验边界修订解除G3去sup反侧，不以一般kernel-v-network分离或更多有限榜表替代；06565需精确prefix可见集、anchor/router时钟/cache与可复查prefix-invariance证据重开；404项目仅具名恢复，不能推代码必漏/实验泄漏；06165概率矩/校准/MAP、06202 SP无碰撞/通用mapper及06262熵/TD/baseline/chunk/精确条件更新子保证不用于正面采用，独立几何分工/TFF局部证据保；只精确原件修正相应定义/协议资格与可复查验证后局部重开，不扩全部family或无关版本；06481印式softmax-L1不促稀疏，只有精确路由支持/正则修正与绑定消融后局部重开该子保证，不扩整项H；06503复用validation搜索的逐点CP及同task依赖未授全局certificate、06527 ε平滑到回溯源点/完整faithfulness子保证不作正面采用；只精确选择后有效校准/合法抽样或support-mask与绑定回溯证据修订后局部重开，不扩整项H；21跨日潜身份另精确隔离（首12/补检9，见两份SCREEN与精确日期原件），已核联合界不由不支持的字段截目标日；可用直接公告到达仅重开对应身份。 SCPT06185只隔离自适应K的概率/采样/截断定义与最优保证，固定K关系载荷/teacher正则机制保；仅精确修正及绑定消融局部重开，不扩整项H。 SAMPLe05727投影残差正交不授最终梯度全程/极限正交；ODIN05653 Thm3/4印最小值由centered标量反例隔离，prefix机制独立保；λ-VAE05531精确MI/固定signal吸引子与通用最优指数/同posterior ELBO资格不采。仅精确修订相关目标、信息对象/条件及绑定验证后局部重开，不扩整familyH、不以更多榜表替代。 05866 Eq16只比较两个上界，不能推出实际NGD更新的期望平方范数不大于SGD；动态lowerfloor不继承全程安全。仅精确修正命题/推导、约束schedule及绑定验证后局部重开，不扩整项H。

外部保留项：Google Publications日级历史、Meta历史目录、既有CUA Stop涉及的混元历史片，以及MiniMax旧Agent Tech Blog历史。现有入口不支持完整历史覆盖，不授零发布、正面证据或Books保证。恢复条件分别是可判本窗的官方相关历史索引/原始发布，或平台明确解除既有会话限制后的合法继续条件；不换通道绕限制。

窗外线索只保存实际归属，不扩本窗、不重开已验日。

## 6. 复核

复核者：jul09_reader_nov13（本轮唯一非作者）；旧10有效结论复用原root非作者结果。

结论：通过

[本轮canonical独核](../_sources/daily-20260709/REVIEW_20261113.md) R1启动/保护边界、R2三项首批准入与EVAL/LIVE必要、R3两具体NC与GRAM必要/gap、R4 GRAM逐字PRE、R5 GRAM实际正文/完整邻接/本人note POST均通过。R7首净18/旧15去重日证、R8余71准入及06552回开/六链修正、R9/12 Light-Omni必要/PRE/actualPOST、R10两必要/具体NC及SRRL窄修、R11 Speaker-Free必要/PRE已通过。R13 05936同家族重要扩展身份差额与R14 Speaker-Free实际POST也已通过。R15 NWM标准必要/具体NC与ResonatorLM整项中心争议通过安全处置。R17 NEC3必要/PRE与12类有界NAV、R18 NEC4必要/PRE/VEIL具体NC、R19两NEC3真实POST、R20 05552真实POST也已通过。R21两NEC5必要/PRE/05582具体NC及fold窄修、R22 05609真实POST已通过。R23 NEC6两必要/gap/PRE、R24两必要/具体NC及NEC5报告窄回读、R25两NEC6实际POST通过。R26 NEC7两必要/gap/PRE、R27 TriMode/ART必要具体NC与NEC6报告窄回读、R28两实际POST亦过。R29 NEC8四项必要/两具体NC/两PRE与R30两真实POST通过，Ch83/72窄位释放。R32 NEC9四必要/两具体NC/两PRE、R33 05803 Ch76与05804 Ch29两真实POST通过，指定窄位释放。R34两NEC10必要/具体NC、R35 StateFuse必要/PRE、R36低秩诊断必要/PRE、R37两真实POST通过，指定窄位释放。R38 NEC10同步窄读回与R39 NEC11四必要/三具体NC/05904 PRE、R40 05904 Ch66真实POST通过，窄位释放。R41 NEC11实际同步及NEC12四项必要/具体NC通过，iKCE斜率差跨零限制已窄保，不新增Books位。R42 NEC12实际同步及NEC13两NC/06009中心H/05993必要与PRE通过，R43 Ch71实际POST过/位释放。R44/R44.1 NEC14四必要/两具体NC/两完整PRE及06013步长/Z两措辞窄读回通过，R45 Ch4/Ch76两实际POST过/窄位释放；06054先freeze bridge后全栈joint纠正已同步，不动分日。R46 NEC14报告窄读回及NEC15四必要/两NC/06114中心H与06079完整PRE通过，R47 Ch4 06079实际POST过/位释放。R48 NEC15报告窄读回及NEC16三具体NC/06136必要与完整PRE通过，R49 Ch24真实POST过/位释放。R50 NEC16报告窄读回与NEC17两NC/06151中心H/06155必要和完整PRE通过，R51 Ch78实际POST过/位释放。R52 NEC17报告窄读回及NEC18三具体NC/06165必要与完整PRE通过，R53 Ch26实际POST过/位释放，Jul10新正文/note定点保留未代签。06165概率读出及UBEP SP/mapper子保证隔离不新增H家族。R54 NEC18报告窄回读与NEC19 06223具体NC/三必要差额/完整PRE通过，R55 Ch66/26/76三实际POST通过且位释放；OTQL具名算子子保证隔离不另H。R56 NEC19报告窄回读、NEC20三必要差额/完整PRE及Aria具体NC通过，R57 Ch4/29/24三实际POST通过且位释放。R58 NEC20报告窄回读、NEC21两具体NC/06382中心H及06432完整PRE通过，R59 Ch24真实POST通过且位释放；TILDE prompt人口冲突不拼recipe。R60 NEC21报告窄回读、R61 NEC22两具体NC/两必要差额及完整PRE、R62 Ch24/Ch79两真实POST通过且位释放；06481 L1子保证隔离不增H。R63 NEC22报告窄回读/HUME表句窄纠、NEC23 RMISC具体NC及三必要差额/完整PRE，R64 Ch76/26/23三真实POST通过且位释放。R65 NEC23报告窄回读/CAIRN表句窄纠、NEC24三必要差额/完整PRE及ELSA中心H通过；R66 Ch26/Ch23三真实POST通过且位释放，未授ELSA附T9全表。R67 NEC24报告窄回读与NEC25四必要/四具体NC（05936只新增重要扩展域）通过，embedding内容变体措辞已窄明。R68 NEC25报告窄回读、NEC26三具体NC与GEM必要差额/完整PRE通过（UI2App采样措辞已窄正）；R69 Ch25 GEM真实POST通过/位释放。R70 NEC26报告窄回读、NEC27三具体NC与RuBench完整PRE通过，R71 Ch66真实POST通过且位释放。R72 NEC27报告窄回读、NEC28两具体NC/两完整PRE与两个子保证隔离通过，R73 Ch77/Ch56两真实POST通过且位释放。R74/R74.1 NEC28报告窄回读、NEC29两具体NC/两完整PRE与Airflow指标/Memory新标题窄正通过，R75 Ch25/Ch26两真实POST通过且位释放。R76 NEC29报告窄回读、NEC30两具体NC/两完整PRE与SCPT自适应K子保证隔离通过，R77 Ch23两真实POST通过且指定窄位释放。R78 NEC30报告窄核、NEC31四必要/四具体NC及InfluMatch路径、频谱诊断和metadata authority三窄界通过。R79 NEC31报告窄核与NEC32三具体NC/05866必要差额和完整PRE通过，R80 Ch28实际POST通过且位释放；05866步长子保证隔离不扩H。R81 NEC32报告窄核/05937贡献句窄正及NEC33四必要/四具体NC通过。R82 NEC33同步与最后六必要/三具体NC/三唯一差额和完整PRE通过，ODIN Thm3/4及05546 Remark4.4定位已窄正；R83 Ch24两处与Ch5一处实际POST通过且三位释放。当前新增52真实I/20owner、75具体NC、6中心争议（不计正面必要），普通候选必要/Books0，R84 DAY实际通过；受限来源不授完整覆盖、中心争议不计正面证据。R16/R16.1补检52完整AB及精确日证、两处N回开已通过，39P/9潜日期H/4N，新增39仅贡献/日期层。R84另实际核最后六同步、全表处置/实际POST映射和保护层；§2旧普通尾句及05866精确期望平方范数/重开条件已定点修正并读回。完成稿的actualFINAL由同一reader在保存后核验并记入canonical，不以机器校验替代语义复核。

机器保护层：V3通过；143候选中本轮133条均有同精确URL的正式§4，280本地引用缺0，旧10整行/日期评分URL、原小时窗口与整个旧§4连续保留。限定working diffcheck通过；本作者9份未暂存NEC笔记仅去末尾空行，未改变必要证据/判断。既有cached的24处EOF空行警告保留，不动index、不宣cached通过；未stage、commit或push。最终SHA与实际写后核验见canonical actualFINAL，不声称原件/实现已复现或全渠道无遗漏。
