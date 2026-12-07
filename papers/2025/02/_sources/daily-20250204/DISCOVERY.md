# 2025-02-04 Daily：发现、日期与筛选

执行：2026-12-02，Asia/Shanghai。材料窗口为北京时间 **2025-02-03**，非 arXiv 提交日期。
用户排除的整组来源和具名单篇不取全文、不镜像、不替换；其余 Google/Tencent AI Lab 研究按同一门槛。
AI for Science 暂缓。安全论文只处理防御、评价边界与失效判据；不保留规避细节、例子、操作流程或可复现攻击路径。

## arXiv：直接原榜与辅助恢复

- 原榜 A：[arXiv 全 cs recent，skip=1942, show=50](https://web.archive.org/web/20250207015110id_/https://arxiv.org/list/cs/recent?show=50&skip=1942)，标头 `Mon, 3 Feb 2025 (showing first 50 of 455 entries)`，行号位置 1943–1992，响应 SHA-256 `de6057bd91db90e11c7ed15b4e7ab67cfff2035ffe0f1dfca0fd717afc287bd7`。
- 原榜 B：[arXiv cs.AI recent，同日 13:11:44 UTC](https://web.archive.org/web/20250203131144id_/https://arxiv.org/list/cs.AI/recent)，标头 `Mon, 3 Feb 2025 (showing first 50 of 112 entries)`，位置 1–50，响应 SHA-256 `43455d8c0fa5b46ea5cc391b94ce96eabd5898e014c0c6762ca623e268afa447`。
- A 与 B 有 16 个相同 ID；84 个唯一榜单位置是跨列去重后的 title 发现范围，不是 84 篇入选或 84 个彼此独立的首公开事件。
  先看路线相关标题，再对可能推进模型、训练、推理、Agent、评测、多模态或动作模型的条目读取**精确版本**完整摘要；
  分类和关键词不直接决定是否收录。对本窗早稿或修订信号再定点检查。首版具体角色由日段 + 原榜的版本链接/精确 abs 核定。
- [全 cs 索引原件](https://web.archive.org/web/20250206055240id_/https://arxiv.org/list/cs/recent) 的窗口导航从 `skip=1942` 到下一日段 `skip=2397`。
  A 后尚有 405 个**榜单位置**；B 后还有 62 个分类位置，可能与全 cs 重叠，不能相加。存档检查了全 cs 的余下分页
  `skip=1992,2042,…,2392`（`show=50`）、宽页以及本窗相邻的 cs/new；没有得到包含其余本日正文的可用同期原件。
  不要求逐项闭合这些宽榜位置；主题窄化后仍缺的覆盖与具名日期见报告 §5。
- [arXiv OAI-PMH](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXiv&from=2025-02-03&until=2025-02-03&set=cs)
  返回一页 364 个记录、无 `resumptionToken`，SHA-256 `d8048d2adcd26db69aa92ef96aff8c0b38fc6126169f708658ebd1d6f3c77600`。
  OAI datestamp 是当前导出的记录变更日期，不是历史逐条的公告日期，并且经历后续更新的记录会落到别日；用于有界题名补检和修订线索。
- [DataCite 2501.18*](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2501.18%2A&page%5Bsize%5D=1000&fields%5Bdois%5D=doi%2Ctitles%2Csubjects%2Cdates%2Cdescriptions%2Curl%2Ccreated%2Cregistered)
  和 [2501.19*](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2501.19%2A&page%5Bsize%5D=1000&fields%5Bdois%5D=doi%2Ctitles%2Csubjects%2Cdates%2Cdescriptions%2Curl%2Ccreated%2Cregistered)
  各到最后页 1/1。从 `.18598` 到 `.19407` 的 810 个 DOI 登记落在 2 月 3 日 UTC 约 02:32–02:52，其中 368 个记录涉及清单的 12 类；
  这些是**元数据定位范围**，不是入选/穷尽的题摘队列，不用现在题摘替代精确首版。
  两份响应 SHA-256 分别为 `2dcc268a96da8cd54d74fb35681710776d883d2c34f8ceaf180cc7e6a1b603c4` 与 `37b341f4443c18a9e240fd2472fc1920441bb80c4810e34fdddd478de122bcfa`。
- 具名复算：[AQUA-KV 精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.19392) 的资源是 `arxiv.content` / `findable`，
  v1 Submitted `2025-01-31T18:47:42Z`，Registered `2025-02-03T02:51:54.000Z`。
  [2025 年时生效的原始规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)
  推导 2 月 3 日 01:00Z 作为最早界；`python3 -B scripts/arxiv_publication_date.py --arxiv-id 2501.19392 -`
  返回 `unresolved / id_month_conflict`，不能删去 veto 或用 `Updated/created` 替代。A 明列此 ID 及 v1，故以**直接原榜**裁定。
  对其他精确 ID 只有两种同等来源合格的恢复：明确的同期原榜条目，或原作者明确可定日的公开正文（网页目录转链、搜索时间、第三方索引记录、仓库 commit 作者时钟均不足）。

主题入口：cs.CL / cs.LG / cs.DC / cs.AI 检索 LLM 架构、attention/long context、RLHF、PEFT、test-time scaling、decoding/quantization、Agent 规划和推理系统；
cs.CV / cs.RO 检索 VLM、pixel-vs-symbol、生成及 action model；cs.AR / cs.PL / cs.OS / cs.PF 只查大模型硬件执行、压缩、kernel/资源；
cs.IR / cs.MA 只查检索证据、记忆、agent 协作。DataCite 和 OAI 的补检按这些词组及相邻机制浏览，不以所有命中为待审队列。

## 机构查询范围与停止

以北京时间 2 月 3 日归属，站内日期搜索用 2025-02-02～02-05 近邻做时区和停止校验；
对当前页面只核目标时段相关项目、近邻发布和重大变更，不用当代首页无相关条目代替历史覆盖。
站点搜索为有界召回入口，发布日、正文、声明只从官方条目或作者同窗材料核验。

| 来源 | 入口与停止位置 |
| --- | --- |
| OpenAI | [Research](https://openai.com/research/) 和研究/发布页，关键词 `deep research, agent, reasoning, model, system card`。首发作者页自标 2 月 2 日；[东京官播](https://www.youtube.com/watch?v=YkCDVn3_wiw)的 `publishDate=2025-02-02T16:26:51-08:00`，即北京时间 2 月 3 日 08:26:51，只是官播归属而非产品上线秒数。[官方预告](https://x.com/OpenAI/status/1886149471249264675)给出东京/太平洋时间。核发布正文停于首发产品和能力：2 月 25 日单独 System Card 及后续额度/渠道更新不计入本窗。 |
| Anthropic | [Research](https://www.anthropic.com/research) 与 `classifier, safeguards, Claude, agent`。只一具名安全家族需日期证据：[官方页](https://www.anthropic.com/research/constitutional-classifiers)显示 Feb 3，当前 JSON-LD 的午夜字段和标签不当作实发钟；[最接近的作者页存档](https://web.archive.org/web/20250203181104id_/https://www.anthropic.com/research/constitutional-classifiers)晚于本窗上界。后续增补不是首发证据。 |
| Google | [DeepMind](https://deepmind.google/research/)、[Google Research](https://research.google/pubs/) 与官方博客；限定 model / language / attention / multimodal / agent，不扫全年或被排除的材料。[Gemini 2.0 API 发版](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-updates-february-2025/) 2 月 5 日越窗；单篇与作者目录定点去重见下。 |
| Meta | [FAIR Research](https://ai.meta.com/research/)、[Meta 发布目录](https://ai.meta.com/blog/)，限定 Llama / open models / LoRA / training；[FAIR 一批具名产物](https://ai.meta.com/blog/machine-intelligence-research-new-models) 2 月 7 日外，不能用目录日期给 arXiv 项目归属。 |
| Qwen | [官方 Blog](https://qwenlm.github.io/blog/)、[News](https://qwen.ai/news)，限定 Qwen2.5、上下文、多模态、MoE；VL（1 月 26 日）、1M（1 月 27 日）、Max（1 月 28 日）明确窗外；目标时段主题截面中没有新的合格发布。 |
| DeepSeek | [Research](https://www.deepseek.com/)、[官方更新记录](https://api-docs.deepseek.com/updates/)中 R1 1 月 20 日与 V3 3 月 25 日为近邻可核版本。组织新仓搜索无返回，不能证明旧 repo 无更新。 |
| Moonshot | [Kimi 官方 Blog](https://platform.kimi.com/blog)、[MoonshotAI](https://github.com/MoonshotAI) 的 Kimi-k1.5 / long context / agent 定点项；k1.5 已有 1 月稿，无独立的窗内技术事件。 |
| Z.ai | [中文 Research](https://www.zhipuai.cn/zh/research)、[官方 Release Notes](https://docs.z.ai/release-notes/new-released)，定点 GLM / CogAgent / AutoGLM / 推理与多模态；无具名可核窗内发布。 |
| Seed | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)，定点 LLM / VLM / video diffusion / 训练与推理；无具名可核窗内机构发布，不把第三方作者文章一律归 Seed。 |
| ERNIE | [官方技术 Blog](https://ernie.baidu.com/blog/zh/)和 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 的 ERNIE / MoE / VLM / 训练推理，现代仓库不能代替该日历史；未见具名窗内技术发布。 |
| MiMo | [MiMo-7B 官方项目确切仓库](https://api.github.com/repos/XiaomiMiMo/MiMo) 的 `created_at=2025-04-26T09:31:17Z`，当前系列公开期在目标日之后；历史窗口不适用。 |
| MiniMax | [官方 Research](https://www.minimax.io/blog) 和组织仓库，定点长上下文 / multimodal / Agent / MiniMax-01；[原发 MiniMax-01](https://www.minimax.io/news/minimax-01-series-2)为 1 月 15 日，不重收。 |

GitHub REST 仓库发现补检：`/search/repositories?q=org:<org> created:2025-02-02..2025-02-04&per_page=25`；
deepseek-ai、MoonshotAI、zai-org、ByteDance-Seed、PaddlePaddle、XiaomiMiMo、MiniMax-AI 各返回 `total_count=0, incomplete_results=false`。
这个补检只覆盖组织新建的公开仓，不替代已有模型的技术发布、原文、release 日期或代码变更。

## 筛选与家族

OpenAI ↔ SoftBank 的 [同日企业合作公告](https://www.softbank.jp/en/corp/news/press/sbkk/2025/20250203_01/) 明确为合作与未来部署计划；
没有已经工作且可核的系统机制，按贡献关闭。OpenAI [Trading Inference-Time Compute for Adversarial Robustness](https://openai.com/index/trading-inference-time-compute-for-adversarial-robustness/)
已随 1 月 24 日官方原始文章提供报告全文；`2501.18841` 本窗元数据不另作为首发，无具体实质差分信号，不提取攻击材料。

直接榜单候选和重叠位置：

| 公告入口 | 精确 arXiv v1 家族 ID |
| --- | --- |
| A 与 B 重复，合并为 1 家族/ID | `2501.19324`、`2501.19383`、`2501.19393`、`2501.19399`、`2501.19400`、`2501.19306` |
| A | `2501.19392`、`2501.19309`、`2501.19358`、`2501.19389`、`2501.19339`、`2501.19406` |
| B | `2501.19215`、`2501.19201`、`2501.19266`、`2501.19180`、`2501.18784`、`2501.18668` |

DeepMind 的 [Decoding-based Regression](https://arxiv.org/abs/2501.19383v1) 在 A/B 均明确链接首版；作者目录的 2 月 2 日标签指向相同 arXiv PDF，未见不同的更早公开正文，故不是第二家族或新的机构事件。
Simulation Streams 依同日 cs.AI 首版条目，未发现具体的更早公开原文线索；不是任何被排除家族的代用项。
RSD 的[作者同日讨论](https://huggingface.co/papers/2501.19324)有公开评论时间（`2025-02-03T04:10:16Z`），可相符佐证，不把 HF 的 arXiv `publishedAt`/提交时间当成首公开。

### 代表性筛掉与版本冲突

| 精确身份或边界 | 筛掉理由 / 所见信号 |
| --- | --- |
| `2501.19317v1`（感情文本量化） | 小型情感生成场景的精度设置和分类器相关指标；题摘仅有十个 seed prompts，不支持新的量化机制或普遍服务决策；不能用它替代同窗 AQUA-KV 配置。 |
| `2501.19316v1`（Reverse Probing） | 仅单个指代消解目标的被冻结/聚合特征对照；初版未建立其他任务也能适用的设计边界，不用探针效果宣称因果。 |
| `2501.19378v1`（TableMaster） | 检索表格、语义文字化与文字/符号推理切换的任务 recipe；特定 WikiTQ 指标不孤立支持一个新的执行权、可靠性或迁移设计。 |
| `2501.19318v1`（MINDSTORES） | 把示例状态、任务、计划、结果嵌入用于 MineDojo 记忆检索是应用原型；题摘未给出记忆提交、校准或泛化的新约束，未把此类“mental model”当成 world dynamics。 |
| `2501.19403v1` | Jan 首版与当前题名已不同；首版是通用图像分类遗忘的评价方法，没有介入本日基础语言/多模态系统，不借新版或攻击式细化重新入选。 |
| `2501.19337v1`（Homogeneity Bias as Differential Sampling Uncertainty） | 精确首版的提示与条件化的 token 确定性相关性在测到的几个模型不一致；不认作统一 sampling 机制解释。现版题名和人口/测量都变了，明显不能填回首版，不在本窗当新修订。 |
| `2501.19398v1`（The Chameleon Game） | 只采用当日题摘判断。特定隐藏身份游戏表现不能直接证明 Agent 的规则遵循、实际权限或保密能力；现版扩展模型和机制不是 2 月 3 日的首版证据。 |
| `2501.19405`、`2501.19374`、`2501.19353` | 题名明确为医学、天气或科学图表应用；未读全文，按 AI for Science/领域应用边界不进入队列。 |
| `2501.19388`、`2501.19382`、`2501.19401` | 通用博弈/机器人局部感知/统计 bandit，没有新的 LLM action、VLA 或系统知识；分类命中不足入选。 |
| `2501.18657v1`、`2501.18817v1` | 前者把外部符号压缩和微调合用，但题摘不分模型/编码成本与指标真值；后者给小模型预制通用策略和重复修正，不提供独立的状态/执行机制；不把压缩率或样本少当证据。 |
| 攻击导向的安全题名命中 | 窄范围单独以防御、监测、评估结论与限制识别；无必要安全授权的进攻/可复做操作不扩读、不保存，不能改记成无安全研究。 |

### 具名日期保留项

以下均为窄主题候选线索，不进入日报的候选或 Books；只有原榜相同精确 ID/版本或同日可核作者正文恢复才重开。
若能证实出现更早有效正文，重新定位真实归属而非在本窗补候选。仅标签、提交/Updated 时钟、现版摘要、搜索时间和未检完的宽表均不能解锁。

| 具名身份 | 为什么需补与重开所需证据 |
| --- | --- |
| Anthropic [Constitutional Classifiers 2501.18837v1](https://arxiv.org/abs/2501.18837v1) | 防御训练与成本/误拒导入系统判断；DataCite Submitted `2025-01-31T01:09:32Z`、Updated `2025-02-03T01:55:16Z`、Available `2025-01`、registered `2025-02-03T02:38:23Z` 同源日期不独立消掉 ID 冲突。须找 v1 同日公告，或可定落窗的作者公开防御正文；只保防御边界。 |
| [2501.18867v1](https://arxiv.org/abs/2501.18867v1) UP-VLA；[2501.18858v1](https://arxiv.org/abs/2501.18858v1) BRiTE | 前者视觉预测/理解与动作模型共训，后者在线构造理由与用训练重新消费；需按精确 v1 核实当日公告和是否早有同核心公开稿。 |
| [2501.18771v1](https://arxiv.org/abs/2501.18771v1) 数据污染；[2501.18914v1](https://arxiv.org/abs/2501.18914v1) 私有 LM scaling | 前者把翻译污染拆为成对与单边信息，后者研究 DP 预算与规模选择；需要精确历史公开证据才作独立评价/训练取舍。 |
| [2501.19243v1](https://arxiv.org/abs/2501.19243v1) DiT Error-Optimized Cache；[2501.19252v1](https://arxiv.org/abs/2501.19252v1) Diffusion Latent Beam Search | 候选线索分别是缓存差值抑误与生成中间轨迹的搜索预算；需要缺失的同日榜段或作者首稿，不混同 language-model KV 回收。 |
| [2501.19057v1](https://arxiv.org/abs/2501.19057v1) TeZO；[2501.19090v1](https://arxiv.org/abs/2501.19090v1) Pivoting Factorization；[2501.19135v1](https://arxiv.org/abs/2501.19135v1) Tensor-Train FPGA LLM | 跨步梯度子空间、已低秩矩阵的二级压缩和硬件部署的受限时延三个不同可追候选；须先恢复确切 v1 公告，图表与受测硬件需后续独立核验。 |

OAI 当前元数据另检索版本/纠错信号：例如 `2403.04960` IsolateGPT 的会议接收与 `2403.06833` 指令/数据分离的会议归档；`2410.02755` 数据过滤、`2410.08458` reward distillation、`2410.09760` 防御、`2411.01703` 多模态防御、`2501.17974` 推理预算的精确 abs 页面只定位到 vN 提交/会议信息。版本号、作者接受评论及 datestamp 非实质变化证据，不能作为首版，也不写作“所有修订已对比”。如后续获得同日 replacement list/官方变更说明，方针对有实质设计、纠错或安全边界差分的版本重开；不扩散到旧版目录。
