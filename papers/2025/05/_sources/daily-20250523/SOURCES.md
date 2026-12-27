# 2025-05-23 Daily：原始来源与筛选记录

窗口 2025-05-22（北京时间），UTC `[2025-05-21T16:00Z, 2025-05-22T16:00Z)`。历史复查始于 2026-11-23 13:12 +08:00。只在前后窗口定点检查同一事件的时间或版本，不从旧 Weekly 候选、评分或五月旧归属字段反推。

## arXiv 发现、范围和停止位置

- [Export API](https://export.arxiv.org/api/query) 探针 `(cat:cs.CL OR cat:cs.DC OR cat:cs.RO) AND submittedDate:[202505201800 TO 202505211759]`，`max_results=2`，返回 `Rate exceeded.`。已保存的官方 Atom 原始快照 [前片](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/05/_sources/daily-v2.1-replay-202505/arxiv-20250521.xml)、[后片](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/05/_sources/daily-v2.1-replay-202505/arxiv-20250522.xml) 比对候选身份、类别和提交时间；各 1 页覆盖所请求提交切片，不是当日公告，不能用于归属。
- [DataCite 原始查询快照](../datacite-arxiv-202505-created/manifest.json) 前缀 `2505.13***–2505.17***` 各第 1 页（每前缀 1000，实际停止页 1）；截取 `registered` 在 UTC 5 月 22 日 00:00–16:00 的近邻提示。按以下三组 subject 与标题词选切片；扫描所得是去重后的**检索提示**，不是已核的窗内事件，三组互有重叠。

| 主题 | 分类和标题线索 | 实际提示 |
| --- | --- | ---: |
| 模型、训练与 Agent | CL/LG/AI；`language model/LLM/transformer/reinforcement/decoding/attention/reasoning/agent/MoE/pretraining`，兼顾位置、学习机制、可验证评价和 Agent 信息流 | 181 |
| 多模态与世界模型 | CV/RO；`world model/vision-language/multimodal/diffusion/video generation/foundation model/visual token/robot learning/VLA`，关注基础生成、观测与控制 | 50 |
| 系统与检索 | DC/AR/PL/OS/PF/IR/MA；`LLM/inference/language model/transformer/GPU/accelerator/kernel/attention/schedul*/agent/retrieval/serving`，关注真实状态、设备与检索协议 | 18 |

上列先看标题做范围筛选，然后对相关或含混项读原题摘。目录通过不同标题命名和日期通知做查漏，不以词命中直接准入，不把历史宽列表当逐项关闭队列。论文出于独立主题，不因已有候选数量停止。当前版页面仅轻查撤回、勘误和修订信号；报告取精确版本正文，不采用更新后标题或追加模型结果。发现通类一般任务、医学生物或攻击导向的提示时不扩展其实现或样本；只保留安全边界和必要排除理由。

## 日期原字段

[时段适用公告与发号原件](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)与 [DataCite 定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。单项用 `curl -LsS https://api.datacite.org/dois/10.48550/arXiv.{id} | python3 scripts/arxiv_publication_date.py - --arxiv-id {id}`，同时核精确 `abs/{id}v1`；报告采用方均为 `arxiv.content` / `findable` 对应精确 DOI。UTC earliest 只随 arXiv 当时公告日程推得，不是历史实际公开时刻，registered 是 DOI 界。旧快照去掉了部分登记者字段，仅供发现，不能代替单项 REST 原件。所有下列字段时间均为 UTC。

| arXiv v1 | Submitted v1 | 最早可能 | Registered | 北京公告日 |
| --- | --- | --- | --- | --- |
| [2505.14708](https://arxiv.org/abs/2505.14708v1) | 05-17 04:34:34 | 05-20 00:00:00 | 05-22 01:48:51 | 跨 05-20～22 |
| [2505.14741](https://arxiv.org/abs/2505.14741v1) | 05-20 06:58:40 | 05-21 00:00:00 | 05-22 01:49:36 | 跨 05-21～22 |
| [2505.14808](https://arxiv.org/abs/2505.14808v1) | 05-20 18:15:49 | 05-22 00:00:00 | 05-22 01:51:12 | 2025-05-22 |
| [2505.14840](https://arxiv.org/abs/2505.14840v1) | 05-20 19:12:43 | 05-22 00:00:00 | 05-22 01:51:57 | 2025-05-22 |
| [2505.14969](https://arxiv.org/abs/2505.14969v1) | 05-20 23:12:16 | 05-22 00:00:00 | 05-22 01:54:57 | 2025-05-22 |
| [2505.15548](https://arxiv.org/abs/2505.15548v1) | 05-21 14:12:30 | 05-22 00:00:00 | 05-22 02:08:41 | 2025-05-22 |
| [2505.15659](https://arxiv.org/abs/2505.15659v1) | 05-21 15:33:27 | 05-22 00:00:00 | 05-22 02:11:23 | 2025-05-22 |
| [2505.15781](https://arxiv.org/abs/2505.15781v1) | 05-21 17:32:10 | 05-22 00:00:00 | 05-22 02:14:17 | 2025-05-22 |
| [2505.15809](https://arxiv.org/abs/2505.15809v1) | 05-21 17:59:05 | 05-22 00:00:00 | 05-22 02:15:01 | 2025-05-22 |

定点日期恢复：DraftAttention 和 ParaStep 以完整题名、项目名和 arXiv ID 搜寻直接公告、作者公开页与早稿；能找到 abs 提交时间、DOI 及 [DraftAttention 作者仓库](https://github.com/shawnricecake/draft-attention)。该仓库的 `createdAt=2025-05-10T19:52:46.000Z` 不能证明含同核心正文的 commit 当时公开；HF Papers 只显示提交型元字段。没有取得两份正文的历史日公告；不采用相邻 ID、旧账或 created 代填。

后批 29 项同窗、4 项跨日定点，下列保留相同的 DOI / v1 校验原字段。

| arXiv v1 | Submitted v1 | 最早可能 | Registered | 北京公告日 |
| --- | --- | --- | --- | --- |
| [2505.14709](https://arxiv.org/abs/2505.14709v1) | 05-17 05:00:39Z | 05-20 00:00:00Z | 05-22 01:48:52Z | 跨日 |
| [2505.14728](https://arxiv.org/abs/2505.14728v1) | 05-20 01:11:17Z | 05-21 00:00:00Z | 05-22 01:49:18Z | 跨日 |
| [2505.14733](https://arxiv.org/abs/2505.14733v1) | 05-20 02:35:59Z | 05-21 00:00:00Z | 05-22 01:49:25Z | 跨日 |
| [2505.14744](https://arxiv.org/abs/2505.14744v1) | 05-20 08:23:46Z | 05-21 00:00:00Z | 05-22 01:49:40Z | 跨日 |
| [2505.14810](https://arxiv.org/abs/2505.14810v1) | 05-20 18:18:01Z | 05-22 00:00:00Z | 05-22 01:51:14Z | 2025-05-22 |
| [2505.14824](https://arxiv.org/abs/2505.14824v1) | 05-20 18:39:56Z | 05-22 00:00:00Z | 05-22 01:51:34Z | 2025-05-22 |
| [2505.14826](https://arxiv.org/abs/2505.14826v1) | 05-20 18:41:34Z | 05-22 00:00:00Z | 05-22 01:51:37Z | 2025-05-22 |
| [2505.14864](https://arxiv.org/abs/2505.14864v1) | 05-20 19:52:57Z | 05-22 00:00:00Z | 05-22 01:52:32Z | 2025-05-22 |
| [2505.14884](https://arxiv.org/abs/2505.14884v1) | 05-20 20:15:42Z | 05-22 00:00:00Z | 05-22 01:53:00Z | 2025-05-22 |
| [2505.14925](https://arxiv.org/abs/2505.14925v1) | 05-20 21:21:09Z | 05-22 00:00:00Z | 05-22 01:53:56Z | 2025-05-22 |
| [2505.14996](https://arxiv.org/abs/2505.14996v1) | 05-21 00:56:09Z | 05-22 00:00:00Z | 05-22 01:55:37Z | 2025-05-22 |
| [2505.15009](https://arxiv.org/abs/2505.15009v1) | 05-21 01:26:44Z | 05-22 00:00:00Z | 05-22 01:55:55Z | 2025-05-22 |
| [2505.15055](https://arxiv.org/abs/2505.15055v1) | 05-21 03:24:11Z | 05-22 00:00:00Z | 05-22 01:57:00Z | 2025-05-22 |
| [2505.15117](https://arxiv.org/abs/2505.15117v1) | 05-21 05:09:43Z | 05-22 00:00:00Z | 05-22 01:58:29Z | 2025-05-22 |
| [2505.15134](https://arxiv.org/abs/2505.15134v1) | 05-21 05:39:11Z | 05-22 00:00:00Z | 05-22 01:58:56Z | 2025-05-22 |
| [2505.15141](https://arxiv.org/abs/2505.15141v1) | 05-21 05:56:31Z | 05-22 00:00:00Z | 05-22 01:59:06Z | 2025-05-22 |
| [2505.15201](https://arxiv.org/abs/2505.15201v1) | 05-21 07:26:36Z | 05-22 00:00:00Z | 05-22 02:00:32Z | 2025-05-22 |
| [2505.15240](https://arxiv.org/abs/2505.15240v1) | 05-21 08:16:18Z | 05-22 00:00:00Z | 05-22 02:01:28Z | 2025-05-22 |
| [2505.15269](https://arxiv.org/abs/2505.15269v1) | 05-21 08:47:15Z | 05-22 00:00:00Z | 05-22 02:02:07Z | 2025-05-22 |
| [2505.15270](https://arxiv.org/abs/2505.15270v1) | 05-21 08:49:03Z | 05-22 00:00:00Z | 05-22 02:02:09Z | 2025-05-22 |
| [2505.15347](https://arxiv.org/abs/2505.15347v1) | 05-21 10:20:46Z | 05-22 00:00:00Z | 05-22 02:03:55Z | 2025-05-22 |
| [2505.15380](https://arxiv.org/abs/2505.15380v1) | 05-21 11:17:04Z | 05-22 00:00:00Z | 05-22 02:04:42Z | 2025-05-22 |
| [2505.15404](https://arxiv.org/abs/2505.15404v1) | 05-21 11:45:29Z | 05-22 00:00:00Z | 05-22 02:05:16Z | 2025-05-22 |
| [2505.15536](https://arxiv.org/abs/2505.15536v1) | 05-21 13:58:13Z | 05-22 00:00:00Z | 05-22 02:08:24Z | 2025-05-22 |
| [2505.15589](https://arxiv.org/abs/2505.15589v1) | 05-21 14:46:41Z | 05-22 00:00:00Z | 05-22 02:09:42Z | 2025-05-22 |
| [2505.15612](https://arxiv.org/abs/2505.15612v1) | 05-21 15:03:26Z | 05-22 00:00:00Z | 05-22 02:10:15Z | 2025-05-22 |
| [2505.15660](https://arxiv.org/abs/2505.15660v1) | 05-21 15:35:57Z | 05-22 00:00:00Z | 05-22 02:11:24Z | 2025-05-22 |
| [2505.15670](https://arxiv.org/abs/2505.15670v1) | 05-21 15:48:30Z | 05-22 00:00:00Z | 05-22 02:11:38Z | 2025-05-22 |
| [2505.15778](https://arxiv.org/abs/2505.15778v1) | 05-21 17:29:15Z | 05-22 00:00:00Z | 05-22 02:14:13Z | 2025-05-22 |
| [2505.15791](https://arxiv.org/abs/2505.15791v1) | 05-21 17:44:37Z | 05-22 00:00:00Z | 05-22 02:14:35Z | 2025-05-22 |
| [2505.15801](https://arxiv.org/abs/2505.15801v1) | 05-21 17:54:43Z | 05-22 00:00:00Z | 05-22 02:14:50Z | 2025-05-22 |
| [2505.15807](https://arxiv.org/abs/2505.15807v1) | 05-21 17:59:01Z | 05-22 00:00:00Z | 05-22 02:14:58Z | 2025-05-22 |
| [2505.15810](https://arxiv.org/abs/2505.15810v1) | 05-21 17:59:09Z | 05-22 00:00:00Z | 05-22 02:15:03Z | 2025-05-22 |
| [2505.14906](https://arxiv.org/abs/2505.14906v1) | 05-20 21:00:08Z | 05-22 00:00:00Z | 05-22 01:53:30Z | 2025-05-22 |
| [2505.15185](https://arxiv.org/abs/2505.15185v1) | 05-21 07:03:16Z | 05-22 00:00:00Z | 05-22 02:00:08Z | 2025-05-22 |
| [2505.15334](https://arxiv.org/abs/2505.15334v1) | 05-21 10:05:33Z | 05-22 00:00:00Z | 05-22 02:03:37Z | 2025-05-22 |
| [2505.15472](https://arxiv.org/abs/2505.15472v1) | 05-21 12:48:16Z | 05-22 00:00:00Z | 05-22 02:06:54Z | 2025-05-22 |

[FastCar](https://github.com/shawnricecake/fast-car) 原仓库可证明材料对应的产物线索，现行内容与 ICLR 2026 不等五月公开证明。对 FastCar、MORALISE、Energy Cost of Reasoning、TIIPS 用 arXiv ID 和当时原题名定点查日公告/作者发布；只找到作者库/数据集现行入口、提交字段和第三方聚合日期，不能关掉日期跨界。MORALISE 只保留评价维度/视觉与文本归因线索，不复查敏感样本。TIIPS 使用 14744 精确 v1 题名，现行 Beyond Either-Or Reasoning 为后修订。

## 筛选与版本处置

| 类别 | 原件或发现身份与停止理由 |
| --- | --- |
| 主题补检 | 官方 Atom 前后提交切片只浏览本批相关 `kernel/tensor-parallel/world model/policy learning/speculative/GPU/cache/pipelined/tokenizer/reward/gradient/scaling law` 标题，交叉 11 类并 ID 去重。可见首尾 14806–15801；发现 [LiveVLM](https://arxiv.org/abs/2505.15269v1) 直播 KV 与 [LASER](https://arxiv.org/abs/2505.15612v1) 可核长度奖励，两条不从此前拟纳列表倒推。分类目录仅作相关词的有界查漏，本日不是遍历宽目录的任务。 |
| 范围外：一般任务 / 行业化 | 2505.15076（面向表格预测的特征工程）是任务组合；2505.15171（一般云任务调度）不提供模型状态、资源约束或切阶段的证据；2505.15213 目标是通用 Linux 调度策略，不是 LLM runtime；2505.15108 医学专用评价 ontology，仍不扩展暂缓范围。 |
| 范围边界：多模态 / world | 2505.15206 内镜任务专用闭环；2505.15528 以扩散合成植物资产的垂直例子。按具名风险和相关性终止，不按 diffusion/robot 标题自动加入。 |
| 独立复核后的定点改判 | 14906 原以垂直实体抽取排除，实际有固定 schema 下编码复用与阶段并行；15185 原以非 World Model 排除，实际对照了跨视角表示与冻结/跨域差异；15334 原以非通用表示排除，实际核对了因子学习率分组的适配边界；15472 原以领域应用排除，实际是多模态模型的分项评价和不同模型排序反证。按上述精确 v1 及单查 DOI 字段改为标准审阅、仅报告。 |
| 安全范围 | 2505.15130、2505.15216、2505.15337、2505.15406、2505.15656、2505.15805 有显式攻击/恶用评估信号：不访问或展开相关 exploit、攻击步骤、提示、复现与制品，不由该限制推导安全保证；2505.15404 只取防护强度、普遍效用、过拒绝的条件对照。 |
| 内容版本 | 当前 abs 与 v1 页轻查撤回/纠错；BanditSpec v2 声明修正拼写和作者单位、ICML 接收，不据此确定有当窗机制修订。SpanTrain v1 与 DeepCEE v2、LS-attention v1 与 2026 v2、Polar Sparsity v1 与后续加入其他模型的版本必须分开；[15009 v3](https://arxiv.org/abs/2505.15009) 明示新增 softmax attention 结果并改标题，晚于本窗，故报告只采用 v1 线性/ReLU 的原结论。 |
| MMaDA | 公布的 [v1 PDF](https://arxiv.org/pdf/2505.15809v1) 18,260,347 bytes，SHA-256 `86727233fe096ba4db0579447d66f52d7015c0af76f8321be0fb54410bae883c`，本次按原 PDF 标记核 §§2–4 与关键反侧；JSON/HTML 访问失败不构成证据缺失。Gen-Verse 作者库记录 05-22 的 release，计同一材料家族；后续 checkpoint/源码不当作五月完整实现。 |

## 机构和显式触发原件

固定入口按 May 21–23 公历邻界作站内日期/题名受限检索；仅以原件判断 UTC 边界和机制，搜索结果截尾不证明完整。下面列近邻和定点复核，不回扫历史档案。

- **OpenAI**：[Research](https://openai.com/research/)、[五月产品公告](https://openai.com/index/new-tools-and-features-in-the-responses-api/)、[开发者社区原始 JSON](https://community.openai.com/t/1266973.json)。社区主题 `2025-05-21T16:29:40.843Z` 与首帖 Edwin Arbus `2025-05-21T16:29:40.916Z` 都属 05-22 北京；作者原帖记载具体新增能力。社区 `staff` UI 字段为 `false`，不是雇佣证据；不给它正式部署／开始可用时刻的证明权限。[博文](https://openai.com/index/new-tools-and-features-in-the-responses-api/) 只标 05-21，[Changelog](https://developers.openai.com/api/docs/changelog) 五月 20 日期级记录不是实测部署。SDK [1.79.0](https://github.com/openai/openai-python/releases/tag/v1.79.0) 05-16 19:49:23Z、[1.80.0](https://github.com/openai/openai-python/releases/tag/v1.80.0) 05-21 16:40:09Z、[1.81.0](https://github.com/openai/openai-python/releases/tag/v1.81.0) 05-21 18:39:42Z，只作为客户端事件，不能代证后台服务部署。MCP 协议与 Agents SDK 已有的 MCP 支持亦不重记；只考虑此公告确认的 Responses API 能力组合。
- **Anthropic**：[Research](https://www.anthropic.com/research)、[Claude 4](https://www.anthropic.com/news/claude-4)、[部署防护公告](https://www.anthropic.com/news/activating-asl3-protections)。两页源 `publishedOn=2025-05-22`、`<time dateTime="2025-05-22">`；输出 `datePublished` 与 `article:published_time` 为 `2025-05-22T00:00:00.000Z`，同为从 date-only 字段投影至午夜，不能用于宣布发布发生在午夜。[官方 X 发布帖原始嵌入 JSON](https://cdn.syndication.twimg.com/tweet-result?id=1925591505332576377&lang=en&token=0) `created_at=2025-05-22T16:36:05.000Z` 属 05-23 北京；[AWS 原公告](https://aws.amazon.com/blogs/aws/claude-opus-4-anthropics-most-powerful-model-for-coding-is-now-in-amazon-bedrock/) `2025-05-22T12:47:29-07:00` 与 [Vertex 原公告](https://cloud.google.com/blog/products/ai-machine-learning/anthropics-claude-opus-4-and-claude-sonnet-4-on-vertex-ai) `2025-05-22T17:00:29-0700` 也属 05-23 北京。X/AWS/Vertex 是它们自己的发布，不能排除同主站公告/Card 在截止前先公开。TIME 的早时点是外部媒体采访发布线索，不用作作者原件日期、能力或防护证据。等待作者稿实际公开时间或同核心更早官方事件，已定点停止，不按模板午夜收录。
- **Claude 4 独立事件核对**：[Anthropic 官方直播](https://www.youtube.com/watch?v=EvtPBaaykdo)视频 microformat 记录 UTC 05-22T16:04:16Z～17:44:21Z，整段属于后窗北京时间 05-23；它与后窗的 X 同为官方事件，不作主站正文已于该时点上架或此前未公开的证明。
- **Google / Meta**：查 [DeepMind Research](https://deepmind.google/research/)、[Google Research Publications](https://research.google/pubs/)、[Meta Research](https://ai.meta.com/research/) May 21–23 原站检索及近邻标题。在具名 I/O 条目中，[Google I/O](https://blog.google/innovation-and-ai/technology/ai/io-2025-keynote/) May 20 17:45Z 属北京 05-21；Vertex Claude 4 同族伙伴发布在后窗，不是新的 Google 模型机制。当前 Google 与 Meta 入口不保证可恢复完整历史投稿日期。本次不查指定 OpenReview 材料及其替代。
- **Qwen / DeepSeek**：[Qwen Blog 第 2 页](https://qwenlm.github.io/blog/page/2/) 至[第 3 页](https://qwenlm.github.io/blog/page/3/)跨过目标日；[Qwen3 主公告](https://qwenlm.github.io/blog/qwen3/) 04-29。[Qwen-TTS](https://qwenlm.github.io/blog/qwen-tts/) 的版本字符串 `qwen-tts-2025-05-22` 不是公开日；[Model Studio](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/newly-released-models) 明列对应版本在 06-26 发布记录，团队 06-27 公告。DeepSeek [主页](https://www.deepseek.com/)和 [API News](https://api-docs.deepseek.com/news/news250528/) 公开可见版本表中 03-25 V3 到 05-28 R1，目标日无具名机制发布。
- **Moonshot / Z.ai**：[Kimi Platform Blog](https://platform.kimi.com/blog) 可见日期目录无五月条目，结合 [MoonshotAI](https://github.com/MoonshotAI) 的具名研究项目，只按目标日检索，不把动态索引当完整日志。[智谱 Research](https://www.zhipuai.cn/zh/research) 首查“全部”及时间排序，[发布说明](https://docs.z.ai/release-notes/new-released) 和机构项目 date query 辅助定点；窗口论文日期归档未完全恢复，未发现可确认的当窗机制增量。
- **Seed / ERNIE**：[Seed Research](https://seed.bytedance.com/en/research/) 与[论文目录](https://seed.bytedance.com/en/public_papers) 及 [模型组合](https://seed.bytedance.com/en/seed_model_portfolio) 检查 05-21～23；[Seed-Coder 作者页](https://seed.bytedance.com/en/blog/seed-coder-open-sourced-llm-based-code-data-building-method-validated) 标 05-19，不把之后的入口重复收作模型首发。[ERNIE 中文博客](https://ernie.baidu.com/blog/zh/) 与 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 有界查找同日期模型、开放权重和技术报告；目录没有足够完整的当年五月序列，记检索限制。
- **MiMo / MiniMax**：[MiMo](https://mimo.xiaomi.com/) 中 05-12 具名原件及 [MiMo 作者库](https://github.com/XiaomiMiMo/MiMo) 05-30 RL update，均不属本窗；[MiniMax 国际博客](https://www.minimax.io/blog)、[中文站](https://www.minimax.cn/blog)、[Agent Tech Blog](https://code.minimax.io/docs/techblog) 及 GitHub 窗口定点，现行列表历史月份覆盖有限，未发现有效当窗原件。
- **明确停止**：腾讯混元及其替代来源、指定 Google OpenReview 原件及其替代未查，不把该限制记为没有发现。MCP 只核 OpenAI 披露的依赖链，不把发布方支持视为出现一次协议新版本，不开启周度扫描。没有另行触发会议或其他运行时批次。

## 首批准入校准

独立复核者 root 对七篇 exact-v1 题摘、两项跨日日期保留和首批范围排除完成准入校准。明确约束：14808 为线性低秩几何，14840 为受限近似复杂度而非实机，14969 为路径特异状态不止因果 mask，15548 为受测训练 logit 机制，15659 训练 future latent 不等部署执行未来状态，15781 双向缓存只能是有代价的近似，15809 统一目标不等无 modality codec。此为 PRE，不是全日独立 DAY/FINAL。
