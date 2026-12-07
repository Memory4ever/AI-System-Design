# 2024-01-17 Daily｜延期实证与机构首批

接力 `ASD-DAILY-2024-0102-RELAY`；本日窗口北京时间 2024-01-16。

## 实际公告

用共享 CDX 的 UTC 记录定位后，实取并解析下列三份原样重放的 dateline、三栏和全部 ID；总数都与页首相符。

| 快照 | 正文榜头 | New / Cross / Replace（去重后单页 ID） | SHA-256 |
| --- | --- | --- | --- |
| [20240116055751](https://web.archive.org/web/20240116055751id_/https://arxiv.org/list/cs/new) | Mon, 15 Jan 24 | 260 / 46 / 160（466） | `05c05abf7765d6c039cf7b5b29a2d009e5cf1a663fa1da4d1b3b0f05f264c9a6` |
| [20240116120500](https://web.archive.org/web/20240116120500id_/https://arxiv.org/list/cs/new) | Mon, 15 Jan 24 | 260 / 46 / 160（466） | `05c05abf7765d6c039cf7b5b29a2d009e5cf1a663fa1da4d1b3b0f05f264c9a6` |
| [20240117051941](https://web.archive.org/web/20240117051941id_/https://arxiv.org/list/cs/new) | Wed, 17 Jan 24 | 747 / 107 / 572（1426） | `40df47fa7206d352a1290a72487d56efd1e24cccf4adfcf8ff95688f9635d44b` |

[当期 arXiv 文档 13add154](https://raw.githubusercontent.com/arXiv/arxiv-docs/13add154e884df8501b38a929340c452660dac29/source/help/availability.md)记 01-15 ET 延期，对应北京 01-16 名义批次；北京 01-15 的 ET 周日晚公告不受此延期。上述原榜才是 01-16 仍旧榜、01-17 已出新榜的直接证据。不挪用旧/后榜的论文，不用 Catchup，不将延长的提交区间拆回本窗。后继榜只核日界，本稿未对那 1426 项做当日筛选。

## 机构首批及代表性判断

- [OpenAI 官方复盘](https://openai.com/index/democratic-inputs-to-ai-grant-program-update/)；[官方 RSS](https://openai.com/news/rss.xml)为 `Tue, 16 Jan 2024 08:00:00 GMT`，项目仓 [democratic-inputs](https://github.com/openai/democratic-inputs/tree/main) 目录列十组。复盘区分代表性、分歧聚合、采集周期与反馈输入；团队项目原型与后续模型训练计划不同。初判不把项目栏目或中央端到端计划当已验证机制；确定是否有本日新原型或特定证据再逐项锁日期。可向非作者抽检 “Democratic Fine-Tuning” 的 value cards/moral graph（表示原型与训练效果分开）、“Generative Social Choice” 的意见代表性（不单因有数学而入模型主线）。
- [智谱 DevDay 机构记录](https://www.zhipuai.cn/zh/news/8)明确北京 01-16 现场推出 GLM-4。作者官网对现场发布的记录能支持发布事件归属，当前网页时间不被改写为当日精确发布时间。拟做发布事实与实质机制两层判断：需恢复当期模型说明、工具接口或对照；仅发布声称不能核定模型架构、训练集或普遍性能。后续 GLM-4 论文/开源代码不是一月同日实现。缺口若仍无原件，隔离机制部分而不抹掉现场发布证据。

停点：机构候选需非作者首批校准，其他每日入口和按需触发须核。混元保持停止。

## 非作者首批准入校准队列

本轮作者接手 01-17 独占稿件。目标窗仍是北京时间 01-16，即 UTC `[2024-01-15T16:00:00Z, 2024-01-16T16:00:00Z)`。以下只提交初筛及校准判题，不是正式证据通过。复取/读取上三份原件，SHA-256 与原记录逐一相符；前两份三栏为 15 日、末项 `2401.06102`，后份三栏为 17 日、末项 `2401.06722`，均无下一页。北京 16 日 20:05 的快照已过冬令时下 ET 15 日 20:00 对应的北京 16 日 09:00 名义点，仍是旧榜；同期官方延期表与这两侧原榜合用，按该常规 CS 公告入口记本窗零公告。不回捞紧邻批次内容，后继 1,426 个 ID 不是候选池，不用 Catchup。

| 类型 | 具名事件、日期证据和判题 |
| --- | --- |
| 拟入选：智谱 DevDay「GLM-4 / All Tools」；1+2+2=5，标准 | [智谱官网现场回顾](https://www.zhipuai.cn/zh/news/8)正文明确北京 01-16 现场发布，[发布方署名 GLM 大模型的全文](https://developer.volcengine.com/articles/7324902081213497371)给出用户提供函数描述、模型选择/生成参数、消费函数结果，以及单次输入可多次调用；同稿将 Assistant API 称为邀请内测，MaaS API 的扩大开放为宣布，不据此赋予同日公开可用资格。供独核：一个发布家族，只收公开工具接口与产品可用性边界（`AGENT-TOOL-CALLING` / Ch78 方向）；不声称新发明 function calling、并行、真实执行/权限、长窗泛化、确定的模型内部设计或总体性能。 |
| 拟入选：OpenAI「Democratic Inputs to AI」项目复盘；1+2+2=5，标准 | [官方 01-16 原文](https://openai.com/index/democratic-inputs-to-ai-grant-program-update/)和 [News RSS](https://openai.com/news/rss.xml)吻合（08:00Z / 北京 16:00；解析 1,441 条，窗内仅此记录）。供独核：只拟收本次横向披露的输入采集时钟、招募偏向和跨语转录失配怎样改变可消费的反馈人口，以及过程卡与每轮记录的区别，定位 Ch66 的数据/测量边界；不是 10 篇模型成果、端到端训练/上线、安全能力或国别代表性证明。[代码与十组目录](https://github.com/openai/democratic-inputs)是发布旁证；仓创建元数据 2023-07-20 不是各子项目首次公开日期。 |
| 排除独立重计：Democratic Fine-Tuning / Moral Graph | 团队 [The First Moral Graph](https://meaningalignment.substack.com/p/the-first-moral-graph) 2023-10-24 已给 value cards、图、首轮参与者结果和开放数据，且将实际微调列为后续工作。1 月复盘引用该案例，不把原型转成训练结果，也不算 01-16 新方法。 |
| 排除独立重计：Generative Social Choice | [作者 01-16 报告](https://procaccia.info/GenSoc_OpenAI_report.pdf)有发布日期；但 [此前公开的 arXiv v2 §5 / 图 3](https://arxiv.org/html/2309.01291v2#S5)已有 11 月 1–2 日的 chatbot personalization 试验：100 人生成五条陈述、另 100 人验证，以及匹配责任。仅日期不同不算新的代表性或模型训练实验；数学保证的假设不替模型推断。 |
| 代表排除：Case Law for AI Policy；两类发布宣传 | [团队原始目录](https://social.cs.washington.edu/case-law-ai-policy/)已指向 NeurIPS 2023 workshop 的病例库机制。后续完整论文和当前 demo 不作为 01-16 正文；本轮暂不看作新增独立模型结论。OpenAI 的 Collective Alignment 招募/实施计划和智谱各基金、GLMs 展示不独立计为已部署训练、经验证机制或接口性能；GLM-4 的内部训练/架构与宣称综合倍率无同期受控对照，不作为正面采用。 |

请非作者先以该表校准两个拟入选和这些具有更早公开或范围边界的排除。作者同时处理其余注册每日入口及实际触发（已触发 grants 子报告/仓及 GLM-4 发布材料），不等待回执才做来源覆盖，但暂不投影这两项为已完成正式证据。

## 续跑：补充准入与具名排除

首批按 [INDEPENDENT_FIRST](INDEPENDENT_FIRST.md) 定案。智谱[署名全文](https://developer.volcengine.com/articles/7324902081213497371)的火山引擎 JSON-LD 为 `2024-01-17T16:00:23Z`（北京 01-18），不是 DevDay 发生时刻；[发布方活动回顾](https://www.zhipuai.cn/zh/news/8)和全文正文均落北京 01-16。官网所链同期微信原文未取到；不绕限。署名全文中的接口说明只支撑厂商现场披露；后来的[独立 Assistant API 开放说明](https://developer.volcengine.com/articles/7330235268145086490)只用于排除倒填。

| 处置 | 具名材料、原件与判题 |
| --- | --- |
| 补交拟入选：XVERSE-13B-256K，1+2+2=5，标准 | [发布方 README](https://github.com/xverse-ai/XVERSE-13B)和 [HF 精确模型卡 `9dc8165`](https://huggingface.co/xverse/XVERSE-13B-256K/raw/9dc8165302b96ffb3079a646b7cabce01a4547bb/README.md)明确 01-16 发布。子提交 07:15:22Z；与 01-15 `415f8` 父卡仅差旧条目行尾空格，父卡也明确 **01-16 发布**，早期工件提交及带未来日期的卡片不判定当时外部可见、也不把 01-16 算改版。拟收 32K 继续预训练与更长 SFT 分工，以及 LongBench 分项为什么不足以认证 256K 实效；不采 250,000「词」、统一基线胜出或 ABF / NTK 独立因果。判题：这是 01-16 已披露的工程组合与证据边界，还是只把已有 RoPE/长训练换到另一个模型？ |
| 补交代表排除：MiniMax abab6 全量发布 | [署名发布全文](https://developer.volcengine.com/articles/7324726629756829722)交代部分客户内测后开放、开放平台登记、性能宣传和限制；转载 JSON-LD 是北京 01-18，不作事件时间。[同期投资方日期记录](https://www.mingshivc.com/index/article?id=358)与[原公众号截图转录第 21 页](https://pdf.dfcfw.com/pdf/H3_AP202402221622748361_1.pdf#page=21)标示 01-16，后者是二手传递而非直接微信取证；[发行人港交所披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/11985589/sehk25122100318.pdf#page=2)只证实月份。不将登记等同免门槛可用或开权重；未给专家路由/激活参数及配平的成本或负载反证，MoE 标签、全量开放本身不改设计。也不采用「国内首个」或跨模型性能相当。 |
| Meta：MAGNeT 旧论文不重计；卡片变更关闭，初次工件上架隔离 | [论文原版](https://arxiv.org/abs/2401.04577v1)早于本窗。[官方 HF main 提交](https://huggingface.co/api/models/facebook/magnet-small-10secs/commits/main)含 01-10 checkpoint 提交、01-16 09:56:14Z 的 merge `2c908477…`；[PR #1](https://huggingface.co/facebook/magnet-small-10secs/discussions/1)当日开合、无描述。父/子 README 直接差分只有 `inference: true → false` 和新增 `audiocraft` tag，不改变模型、权重、实验，也不足以推出可用服务曾下线/上线。[AudioCraft 后来的模型说明](https://github.com/facebookresearch/audiocraft/blob/main/docs/MAGNET.md)及 [CHANGELOG](https://github.com/facebookresearch/audiocraft/blob/main/CHANGELOG.md)能核后续归档/包版本，不能倒推 Hub 何时公开；同期社区指称用于找线索，不认证首公开。只有带日期的公开权重访问记录或作者明确发布记录（对应 exact checkpoint）才能重开首发事件，并与早稿证据去重。 |
| DeepMind：三个普通博弈专域排除 | [GAES](https://deepmind.google/research/publications/24821/)摘要是伪博弈/竞争均衡近似，[随机优化 Nash](https://deepmind.google/research/publications/34213/)是 normal-form payoff 的 Monte Carlo 优化目标，[NfgTransformer](https://deepmind.google/research/publications/40173/)是 normal-form payoff 张量的置换等变表示以及均衡、偏离收益和排名。三者并无本项目 LM、基础模型训练/推理或 Agent 运行机制，不因存在 Transformer / multi-agent 词入选；未为域外条目另追日期或代码。 |
| DeepMind：两个旧家族，另一个必要公开日未证 | [DRaFT 原版](https://arxiv.org/abs/2309.17400v1)已有全采样链奖励反传、K 步截断与低方差 K=1；[机构当天标签](https://deepmind.google/research/publications/51081/)摘要无另一个受控增量，链接的 [OpenReview 论坛](https://openreview.net/forum?id=1vmSEVL19f)本次返回浏览器验证；不绕限，不把正式会议标签当新修订。[GKD 机构页](https://deepmind.google/research/publications/48050/)及 [OpenReview 公开会议稿](https://openreview.net/pdf?id=3zKtaqxLhW)核心仍是学生生成、教师标分布和散度选择；[arXiv v2](https://arxiv.org/abs/2306.13649v2)已含上述设计，v3 提交为 01-17 03:23Z，窗外。[GATS 机构页](https://deepmind.google/research/publications/67846/)虽标 01-16，但完整原文链接都指向 [2401.08525](https://arxiv.org/abs/2401.08525)，v1 提交 01-16 17:43:42Z（北京时间 01-17）；摘要页无可核的同期发布日期或独立全文。若有北京时间 01-16 的作者稿/可审版本重开该项，不将索引标签解释为首次全文。 |

## 每日入口与实际停止点

- **Anthropic**：[01-19 Research](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research) 32 个日期条目、首 2024-01-14 次 2023-12-07、末 2021-12-01，未见分页；[01-17 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news) 62 个日期条目、可见头部为 2023-12-19，只作旁证。安全题名只核日界，不提取操作。
- **Google / DeepMind**：[Publications 第 7 页](https://deepmind.google/research/publications/page/7/) 01-17 到 01-11 的排序截面有六个 01-16 标签，逐项处置见上；[Google Research 1 月博客](https://research.google/blog/2024/01/)可见日期跨过 01-16；[01-18 Publications 回放](https://web.archive.org/web/20240118124302id_/https://research.google/pubs/)只有筛选壳，无可核同期研究列表。本次只结算已枚举切片。
- **Meta / FAIR**：[01-13 Publications 回放](https://web.archive.org/web/20240113132033id_/https://research.facebook.com/publications/)只有年份入口、早于本窗，不能作负证据。另实际解析 [FAIR Publications 第 20 页](https://ai.meta.com/results/?page=20&content_types%5B0%5D=publication)本机保存原件 `/private/tmp/asd-0112-inst-meta-pubs20`，SHA-256 `a3278e11e1049c9a34ad56726d3bbbc687054a06aded1ad4c8e26ccffa8d7862`；按 publication 卡片的日期字段与纸面链接出 24 个互异条目（同卡移动/桌面重复日期不计）。近期段第 1 项 01-25，第 2–3 项两条 01-18 的纳米光子学，第 4 项 01-09 的 W4A16 Triton SplitK，第 5 项 01-06，余项不晚于 2023-12-26；检查全页日期防止旧项乱序带入，实际无 01-16 标签。停止于第 20 页夹窗切片，不从侧日借池，不重审 01-09 项；只结算此日期目录，不声称 Meta 所有渠道已穷尽。唯一具名同期信号 MAGNeT 的 release 仍按上表隔离；AudioCraft default-branch 日期 API 403。
- **Qwen**：[01-30 官方 Blog 回放](https://web.archive.org/web/20240130032147id_/https://qwenlm.github.io/blog/)五项，2024 头两项 01-25 与 01-23，其他三项 2022，无下一页。可见 blog 切片无候选；Qwen/Qwen-VL default-branch 日期 API 403。
- **DeepSeek**：[01-13 官网](https://web.archive.org/web/20240113134135id_/https://www.deepseek.com/)为壳，[现行主页](https://www.deepseek.com/)和 [API Changelog](https://api-docs.deepseek.com/updates/)未覆盖同期研究列表；[DeepSeekMoE v1](https://arxiv.org/abs/2401.06066v1)提交已在 01-11，作为旧稿身份线索而非本窗提交日证据。LLM/MoE 两仓 default-branch 日期 API 403。
- **Moonshot**：[Kimi Platform Blog](https://platform.kimi.com/blog) 当前卡片非同期，[可得最近回放](https://web.archive.org/web/20260330170939id_/https://platform.kimi.com/blog)在 2026；[团队当前公开研究目录](https://github.com/MoonshotAI)列 K1.5、K2 等后续材料，不是同期目录。
- **智谱**：[现行 Research](https://www.zhipuai.cn/zh/research)及[可得最近回放](https://web.archive.org/web/20260628180638id_/https://www.zhipuai.cn/zh/research)不还原 Jan16；[发布说明](https://docs.z.ai/release-notes/new-released)为新序列，ChatGLM3 default-branch 日期 API 403。DevDay 单独由官方回顾及署名正文闭合，不能推及整个 Research 切片。
- **Seed**：[Research](https://seed.bytedance.com/en/research)、[公开论文](https://seed.bytedance.com/en/public_papers)，最近可得论文回放为 [2025-08](https://web.archive.org/web/20250817203449id_/https://seed.bytedance.com/en/public_papers)。已保存的公开 `/api/get_article_list_v2` 响应按 US/CN、type 1/2、offset 0/20/40 对 `ArticleMeta.PublishDate` 复筛：US type 1 实体去重 47（19+18+10，报告 total 层 52），最早 2024-01-18 16:00Z；CN type 1 空；type 2 两 locale 各 2 条且晚于窗。空响应和 47/52 均不作同期完备证据。
- **ERNIE**：[现有技术博客](https://ernie.baidu.com/blog/zh/)及[最近回放](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)不落同期；[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)的默认分支窗口 API 200 `[]`，仅结算分支提交时间/范围，不代替博客、公告、全部 refs。
- **MiMo**：[发行人披露 p.3](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)明确首个开源 MiMo 推理模型 2025-04，[项目](https://github.com/XiaomiMiMo/MiMo)与现代报告属后来 MiMo 线；该注册主题 2024-01 不适用，不外推为当时小米没有其他 AI 工作。
- **MiniMax**：[英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Blog](https://agent.minimax.io/docs/techblog)当前可见路径、[最近可得英文回放](https://web.archive.org/web/20260601015052id_/https://www.minimax.io/blog)未还原 2024-01 原目录。已独立定位 abab6 具名发布；不能用该单项填满研究覆盖。
- 默认分支提交查询用 `since=2024-01-15T16:00:00Z&until=2024-01-16T15:59:59Z`；上列 403 为 API rate limit，另 OpenAI grants、XVERSE-13B 亦同，未重试绕过；已可审的发布正文/精确模型卡不依赖这些查询。混元暂停，未访问。除 DeepMind → 两具名 ICLR 正文核验，未见其他注册按需源的实际触发；HF 只用于 XVERSE 与 MAGNeT 具名工件。

OpenAI 仓的十组项目目录已作范围检查，独立可能改判断的早稿定点回溯：除上表 Moral Graph、GSC、Case Law，[Collective Dialogues v1（2311.02242）摘要和 Executive Summary](https://arxiv.org/pdf/2311.02242v1)早已给出 bridging 排序、把共识转为草拟条款、专家/公众两次修订和三次美国试验；不当作本窗新对齐方法或复盘额外家族。Rappler 的[团队原稿](https://www.rappler.com/technology/features/generative-ai-use-enriching-democratic-consultations/)本次未取到，采已实读 OpenAI 复盘的定性转录观察，不取得个人材料、不主张逐语 WER、全样本或因果。其他网站、资助团队题名和原型不构成独立的当窗新模型机制。

最终入选以 [独立补充回执](INDEPENDENT_FIRST.md#补充准入)结算：XVERSE 加入日表并完成第三项标准证据；MiniMax 具名排除。未改共享 Books。
