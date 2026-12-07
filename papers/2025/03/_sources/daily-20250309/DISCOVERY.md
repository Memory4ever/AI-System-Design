# 2025-03-09 Daily 作者发现记录

- 窗口：北京时间 2025-03-08；等价 UTC 区间 [2025-03-07 16:00, 2025-03-08 16:00)。下列时刻只为换算公开日期，不是入选所需的时间精度。
- 开始核验：2026-12-02 12:00 CST (UTC+08:00)。仅本日；混元继承暂停，不访问、不替代；不使用 arXiv Catchup。
- [首批独立复核](./INDEPENDENT.md)已落盘：Gemini 准入、证据、Books 已有覆盖通过；MPAW 准入及现件读法获核，初版缺口仍在；START 日期排除获核。未作整日签收。

## 首批准入与代表排除

下表保留初筛理由；Gemini、MPAW 和 START 的最新处置以首批独立复核原件及日报为准。

| 家族 / 本次事件 | 处置 | 依据 |
| --- | --- | --- |
| [Gemini Embedding 实验版 API](https://developers.googleblog.com/en/gemini-embedding-text-model-now-available-gemini-api/) | 作者核到窗内公告，待独立校准 | 博文原字段 `datePublished=2025-03-07`，无时区/时刻；作者 [Logan Kilpatrick 发布帖](https://x.com/OfficialLoganK/status/1898081742767919384) 的 [平台原始字段](https://cdn.syndication.twimg.com/tweet-result?id=1898081742767919384&token=0) 为 `created_at=2025-03-07T18:42:06.000Z`、`user=OfficialLoganK`，即北京时间 03-08 02:42:06；内容宣布当时开始滚动放出同一实验模型，和 Google Blog、发行日志的版本及规格相符。不把帖时当 API 首次开放精确时刻。固定维度把检索质量与索引存储绑定 → Gemini API 实验版提供可截短的 MRL 前缀与 8K 输入上限 → 同一模型可按实际检索任务选择索引维度与 chunk 粒度，不能直接继承满维排行榜。2+2+2=6，作者标准审阅见报告；既有 MRL 原理不计为该发布发明。 |
| [START: Self-taught Reasoner with Tools v1](https://arxiv.org/abs/2503.04625v1) | 日期排除，非贡献排除 | 完整摘要说明推理中插入工具提示，以及从有工具轨迹筛选并蒸馏，确实相关。v1 提交 03-06 17:11:51Z；按生效日程公告最早 03-07 01:00Z。[DataCite 精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.04625) 的 client `arxiv.content`、`state=findable`、`registered=2025-03-07T03:14:36.000Z`；整个可行区间落北京时间 03-07。v2 提交 03-07 18:13:22Z 已过纽约周五 14:00 cutoff，常规最早北京 03-11，不因北京时间 03-08 的提交或媒体报道当作本文窗公开。 |
| [OpenManus-RL](https://github.com/OpenManus/OpenManus-RL#-news) 03-08 项目消息 | 排除该消息本身 | 项目 README 对该日的描述是合作公告；合作意向不是已实现的 rollout、credit assignment 或工具环境机制。[仓库日期段](https://github.com/OpenManus/OpenManus-RL/commits/main/?since=2025-03-06&until=2025-03-09)中首屏可见的当地 03-08 下午更新转为北京时间 03-09，不拿后续实现倒推。原 [OpenManus 的 get_text](https://github.com/FoundationAgents/OpenManus/commit/6b77a9944822fd9a4b3b500bc04cb0afd2ba4957)、[read_links](https://github.com/FoundationAgents/OpenManus/commit/7090490f75f9671fade64585ce3bb7b954e1c104) 是给现有浏览器工具增加读取动作；不构成新的规划、执行或资源边界。 |
| [Student1.0 公告](https://www.studentone.tech/announcements) 03-08 | 贡献排除 | 官方内容是未来发布基于金融数据微调的 3B 模型的计划，没有发布可审的训练机制、对照或模型；不追时区。 |
| [OpenAI 开发者论坛：模型文档对比页](https://community.openai.com/t/new-models-docs-page-compare-models-side-by-side/1138078) | 贡献排除 | [帖子元数据](https://community.openai.com/t/1138078.json)为 `created_at=2025-03-07T22:11:20.470Z`，落北京时间 03-08；正文只介绍在一个页面比较已有模型的功能。不是新模型、推理接口、评估协议或既有技术结论的纠错。评论里关于 DALL-E 2 文案的报告不是该公告的技术改变。 |
| [MPAW: Multi-Preference Alignment through Weak Model Collaboration](https://openreview.net/forum?id=zMtCKA4APY) | 增补拟入选，待校准与初版定位 | OpenReview 论坛直接标 `Published: 08 Mar 2025`、`Last Modified: 23 Apr 2025`、SSI-FM Poster / Everyone。读完完整摘要：固定权重或重训使多目标偏好调整昂贵 → 用分别对齐的小模型在解码时聚合偏好信号 → 将目标权重从固定训练配置变成服务时可调量，但额外代理开销和代理尺度/冲突仍须核验。日期先按官方公开日期，不能把 04-23 PDF 的内容默认回填 03-08；继续取公开历史、早稿和同批主线题摘。初评 2+2+2=6，最终待精确版本确认。 |

## arXiv 公告边界

- [2025-01-06 官方版本（raw）](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：纽约周日至周四 20:00，常规周五和周六不发；新增、替换、撤回与交叉列表随公告；延迟另核。2025-03-06 周四 20:00 EST = 北京 03-07 09:00；2025-03-09 周日 20:00 EDT = 北京 03-10 08:00。官方列表日期并非纽约晚间公告的本地钟面日期。
- [cs.CL /new 20250308204234](https://web.archive.org/web/20250308204234id_/https://arxiv.org/list/cs.CL/new) 官方页实际页头为 Friday, 7 March 2025，原页标 69 new / 13 cross / 67 replacement，共 149。同期 [cs.CL /recent 20250308204307](https://web.archive.org/web/20250308204307id_/https://arxiv.org/list/cs.CL/recent) 第一数据页头为 Fri, 7 Mar 2025，并标第一段可见 50/82。两页是同一旧批次的两种视图，不相加、不将 149 条作为本日候选；抓取时刻本身也不是公告时刻。
- [cs.CL March 2025](https://arxiv.org/list/cs.CL/2025-03) 和 [cs.DC March 2025](https://arxiv.org/list/cs.DC/2025-03) 月目录只显示月份与分页，无日公告页头，不能代替上面的快照或作本日发现池。

以下仅保存页头证据，未把相邻批次送入逐篇初筛。用 Internet Archive availability 的 `timestamp=20250308` 查询 `arxiv.org/list/<分类>/new`，只接受实际打开并读到的原 HTML 页头，非仅目录指针。补充分类无当期 `/new` 用 `/recent`。

| 分类 | 原页快照 | 观察到的标题及停止处 |
| --- | --- | --- |
| cs.CL | [20250308204234 /new](https://web.archive.org/web/20250308204234id_/https://arxiv.org/list/cs.CL/new) | Fri 7 Mar；69/13/67（new/cross/replacements，下同）。 |
| cs.LG | [20250308160848 /new](https://web.archive.org/web/20250308160848id_/https://arxiv.org/list/cs.LG/new) | Fri 7 Mar；74/83/129。 |
| cs.DC | [20250308230508 /new](https://web.archive.org/web/20250308230508id_/https://arxiv.org/list/cs.DC/new) | Fri 7 Mar；4/9/7。 |
| cs.AI | [20250308152917 /new](https://web.archive.org/web/20250308152917id_/https://arxiv.org/list/cs.AI/new) | Fri 7 Mar；20/103/113。 |
| cs.CV | [20250308145336 /new](https://web.archive.org/web/20250308145336id_/https://arxiv.org/list/cs.CV/new) | Fri 7 Mar；86/16/93。 |
| cs.RO | [20250307174026 /new](https://web.archive.org/web/20250307174026id_/https://arxiv.org/list/cs.RO/new) | Fri 7 Mar；41/10/39。 |
| cs.AR | [20250307205506 /new](https://web.archive.org/web/20250307205506id_/https://arxiv.org/list/cs.AR/new) | Fri 7 Mar；4/1/1。 |
| cs.PL | [03-06 /recent](https://web.archive.org/web/20250306004342id_/https://arxiv.org/list/cs.PL/recent)、[03-16 /recent](https://web.archive.org/web/20250316202743id_/http://arxiv.org/list/cs.PL/recent) | 前一快照较早，首批 Wed 5 Mar；后一快照可见 Fri 14 至 Mon 10 Mar，Mon 10 六条。 |
| cs.OS | [03-14 /recent](https://web.archive.org/web/20250314121419id_/https://arxiv.org/list/cs.OS/recent) | 页头 Fri 14 至 Mon 10 Mar，Mon 10 一条；未恢复靠窗的前侧页。 |
| cs.PF | [20250308020851 /recent](https://web.archive.org/web/20250308020851id_/http://arxiv.org/list/cs.PF/recent) | Fri 7 Mar 首批 3/3，其后至 Mon 3 Mar。 |
| cs.IR | [20250308154508 /new](https://web.archive.org/web/20250308154508id_/https://arxiv.org/list/cs.IR/new) | Fri 7 Mar；4/3/6。 |
| cs.MA | [20250307202132 /recent](https://web.archive.org/web/20250307202132id_/https://arxiv.org/list/cs.MA/recent) | Fri 7 Mar 首批 9/9，其后至 Mon 3 Mar。 |

后侧边界结合 cs.OS/PL 的实际 Mon 10 Mar 批及纽约日程；本次没有从旧批或月榜抽本日正文。以 `site:status.arxiv.org`、`site:blog.arxiv.org` 和 2025-03-07..09 的 deferred/announcement 词定点补检，没有找到与实际页头冲突的该窗延迟。没有从搜索未命中单独推出无公告；没有用提交 API 作为公开列表。

## 按需 OpenReview

- [SSI-FM 官方录用列表](https://sites.google.com/berkeley.edu/selfimprovingfoundationmodels/accepted-papers)从 Can Language Models Falsify? 读到 Scaling Inference-Time Search with Vision Value Model；这是标题目录，不是同日公告。仅定位偏好对齐、推理扩展、Agent 自动改进和训练/推断差异的相关线索。[Publication Chairs](https://openreview.net/group?id=ICLR.cc/2025/Workshop/SSI-FM/Publication_Chairs)只有 Loading；notes API v1/v2 返回 `403 ChallengeRequiredError`；论坛在线页触发验证，Revisions 列表只出 Loading。检索缓存可读的官方 MPAW 论坛日期，不替其他论文历次日期。
- 重发校准样本：[Zhepeng Cen 的 OpenReview 作者索引](https://openreview.net/profile?id=~Zhepeng_Cen1)同时列 Bridging the Training-Inference Gap 的 03-08 SSI-FM 与 01-29 已公开 TMLR；[Charlie Snell 作者索引](https://openreview.net/profile?id=~Charlie_Victor_Snell1)列 Value-Based Deep RL Scales Predictably 的 03-08 SSI-FM 与 02-28 WRL；[Shengran Hu 作者索引](https://openreview.net/profile?id=~Shengran_Hu1)有 Automated Capability Discovery 同核心 03-05 BuildingTrust、03-06 FM-Wild 和 03-08 SSI-FM。已有较早公开，会议收录不作为新首发，尚无 03-08 实质改动证据。Demystifying Long CoT [arXiv:2502.03373](https://arxiv.org/abs/2502.03373)是 2 月已公开家族，需确切的 03-08 版本增量才另收。
- [SICA 论坛](https://openreview.net/forum?id=rShJCyLsOr)的[官方现存稿](https://openreview.net/attachment?id=rShJCyLsOr&name=pdf)和后出 [arXiv v1](https://arxiv.org/abs/2504.15228v1)证明身份，摘要支持“更新工具框架代码而非模型参数，并以回归结果保留变更”的可核增量；[Assessing Diversity Collapse 论坛](https://openreview.net/forum?id=AMiKsHLjQh)的[官方现存稿](https://openreview.net/attachment?id=AMiKsHLjQh&name=pdf)摘要涉及 Pass@1 上升但 Pass@k 下降的设计反证。两条均缺原论坛正式公开日，不能套同批日期、不能当零命中或先列进 §3。查其 Published/pdate、最初公开 PDF 和更早同核心正文时定点重开。
- [Seed 主办的 SCI-FM CFP](https://seed.bytedance.com/en/blog/call-for-papers-for-iclr-2025-workshop-promoting-open-source-sharing-and-reproducibility-of-foundation-models)标通知 03-05；这个 [SCI-FM 论坛](https://openreview.net/group?id=ICLR.cc/2025/Workshop/SCI-FM)不是 SSI-FM。未见 03-08 公开批次的同等证据，保留入口局限，不向其他 ICLR workshop 泛扫。

### SSI-FM 正反样本与停止点

[独立初审原件](./INDEPENDENT.md)已确认 Gemini 的公告日期、MRL 评估边界、Ch76 已有覆盖，以及 MPAW 官方索引日期与现件证据边界。OpenReview 验证不重试。以下读取官方录用标题、已索引作者稿的指定页、作者项目记录或精确早稿；聚合页只定位家族，不采时间或分数。

| 样本 | 具体增量和日期处置 | 停止 / 重开 |
| --- | --- | --- |
| [SICA](https://openreview.net/forum?id=rShJCyLsOr) | [SSI-FM 稿 p1–2](https://openreview.net/attachment?id=rShJCyLsOr&name=pdf#page=2)的机制是把自改对象落在 agent harness，并用同一回归任务评测更新；这是可审的执行机制，不只因用编程工具而准入。一次 benchmark 子集的改善不证明新任务泛化或开放环境安全。作者 [README](https://github.com/MaximeRobeyns/self_improving_coding_agent#self-improving-coding-agent)说明迭代与归档；仓库最早可见 [提交](https://github.com/MaximeRobeyns/self_improving_coding_agent/commit/19c2bb7e37115963bfbcb9c9912e7bbdf8b0faee)为 04-13 18:59:34+01，后出的 arXiv v1 也只证明那一渠道较晚。 | 保留为有贡献潜力但公开日未核的线索；停于作品身份/作者日期记录，不拿 workshop 出席、现存 PDF 或 Git 提交代签 03-08。 |
| [Assessing Diversity Collapse in Reasoning](https://openreview.net/forum?id=AMiKsHLjQh) | [匿名稿摘要和 Appendix E.2](https://openreview.net/attachment?id=AMiKsHLjQh&name=pdf#page=1)把单次成功和多样本覆盖分开；后者下滑是有价值的反证，oracle 以已知末答案分布为参照，不是部署算法。后出的 [Weight Ensembling](https://arxiv.org/abs/2504.10478)为相关后续研究，不能替代论坛版本。另一论文 [ProRL v1 引文 14](https://arxiv.org/html/2505.24864v1#bib.bib14)将这份同名同作者稿标为 2025 年 2 月，是具名早稿线索，尚不是公开日证据。 | 停于已知引文和稿件；只有可得的较早公开原稿或本论坛 pdate/版本映射才能定日期和修订。2 月引用信号不能被 03-08 批次推断掩盖。 |
| [ARCHON](https://openreview.net/pdf?id=DnawNTy9rz#page=1) | Workshop 摘要仍是按预算搜索和组合生成、校验、融合等推断构件；[arXiv exact v1](https://arxiv.org/abs/2409.15254v1)已含同核心机制，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2409.15254)登记 2024-09-24T03:51:04Z，远早于本窗。 | 关闭首发判断；只有明确属于本窗、会改变预算或选择结论的实质修订才重开。未重评会议后版的收益。 |
| [Scaling Flaws of Verifier-Guided Search](https://openreview.net/pdf?id=L6BmXfeUMF#page=1) | 对较大样本，verifier 误排剪掉有效路径、使搜索让位于重复采样，是设计反证，不是性能数字不足而排除。[Workshop §4.1–4.2](https://openreview.net/attachment?id=L6BmXfeUMF&name=pdf#page=4)的 Mistral/DeepSeekMath、GSM8K/MATH、OVM/PRM 与 [arXiv exact v1](https://arxiv.org/abs/2502.00271v1)早已有同核心条件与反证；[登记](https://api.datacite.org/dois/10.48550/arXiv.2502.00271)为 2025-02-04T04:13:36Z。 | 日期去重，不是排除负面贡献。未发现 03-08 的新增实验或更正证据；不因后来版扩实验重开本日。 |
| [Improving Test-Time Search with Backtracking](https://openreview.net/forum?id=L7j60QSf4U) | [作者索引](https://asap7772.github.io/)和 [Stanford IRIS](https://irislab.stanford.edu/publications.html)同指具名工作；[Reasoning and Planning 官方会议页](https://workshop-llm-reasoning-planning.github.io/index.html)也列同题同作者。潜在差异是用过程判断选择回退位置，少重做已接受前缀，而非只看最终答案。两个名单没有提供较早正文的公开日期，不能替代 SSI-FM pdate；不采第三方的速度数字。 | 日期与较早版本未决；只需这两场会议的具名论文首公开记录和正文版本，不扩扫另一 workshop。 |
| [Think, Prune, Train, Improve](https://openreview.net/notes/edits/attachment?id=ciSsumtyN5&name=pdf#page=1) | SSI-FM 稿读至摘要，对同模型生成的轨迹按已知答案筛选再迭代微调，有机会解释弱模型在何种数据/筛选条件下能改进；更高 Pass@1 本身不足以证明普适扩展。[后出 arXiv v1](https://arxiv.org/abs/2504.18116v1)作者表较长且在 4 月提交，不能作为该 workshop 稿首公开日。 | 只保留线索，待该编辑附件对应论坛的 pdate 或有日期的作者早稿。在版本未落窗前不作打分或标准审阅完成声明。 |

停止点：上述六个具名样本和先前 MPAW/重发样本处理到日期或贡献判定所需层级，未封 SSI-FM 候选池。

### 扩展组：检索表示与偏好数据

范围仅 [SSI-FM 官方录用目录](https://sites.google.com/berkeley.edu/selfimprovingfoundationmodels/accepted-papers)指定的 HEAL、OpenRAG、RMBoost。逐项核官方目录身份、作者稿完整摘要、决定同核的必要方法点，以及旧版精确 arXiv/DOI；未重试 OpenReview 验证、未扩大到 DATA-FM 或 FM-Wild 的其他论文。本组三项均不新增已核窗内候选。

| 材料 | 贡献对照与日期证据 | 本日处置与停止点 |
| --- | --- | --- |
| [HEAL](https://openreview.net/pdf?id=99N6iYSVFD#page=1) | [SSI-FM 作者页](https://www.maksimeren.com/publication/bhattarai_iclr2025/)及现存稿的分层聚类、按深度的对比损失和惩罚，与 [arXiv v1](https://arxiv.org/html/2412.04661v1)完全相同的核心。精确 [DataCite 记录](https://api.datacite.org/dois/10.48550/arXiv.2412.04661)为 `arxiv.content`、`findable`、`registered=2024-12-09T02:37:47.000Z`，足以确证更早公开。 | 关闭首发；没有本窗新增机制、反证或更正信号，不把会议归档或作者页的月份当新贡献，不继续比较各域结果。 |
| [OpenRAG：Jiawei Zhou、Lei Chen](https://openreview.net/pdf?id=WX0Y0rBsqo#page=1) | [作者主页](https://jzhoubu.github.io/)将三个 workshop 版本列为同一工作。原稿把传统 IR 的相关性与生成器实际用到的上下文效用分开，用后者监督检索器；后出 [arXiv v1 §3.3、附录 F.1](https://arxiv.org/html/2503.08398v1#S3.SS3)的限域反证是答对率升而部分 IR top-1 指标降，不能据此说所有检索指标都不适用。v1 提交于 `2025-03-11T13:04:05Z`，适用日程的公开下界为 `2025-03-12T00:00:00Z`；精确 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2503.08398) `arxiv.content`、`findable`、`registered=2025-03-12T02:33:42.000Z` 给上界，整个区间属于北京 03-12。 | 只关 arXiv 事件，不关论文家族首发。Workshop 作者页和索引到的 [FM-Wild](https://openreview.net/pdf/5c46e418abffd55112f6c044187b1741e8afa048.pdf#page=1) / [DATA-FM](https://openreview.net/pdf/fcf3ff40e8b547a227a2d6ca369a5579d892ad32.pdf#page=1)稿未给逐篇公开日，故保留日期缺口；需最早公开正文日期及与 SSI-FM 的版本映射。未将后出 arXiv 证据回填 03-08，不入候选、不作 Books 采用。 |
| [RMBoost](https://www.cs.emory.edu/~jyang71/files/rmboost.pdf#page=1) | Workshop 摘要及[§4.1](https://openreview.net/pdf?id=pcehmKPjX5#page=4)把先生成一答、预选偏好方向，再按指定方面条件生成另一答作为核心；同一机制已见 [arXiv v1 §4.1](https://arxiv.org/html/2407.16008v1#S4.SS1)。精确 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2407.16008)为 `arxiv.content`、`findable`、`registered=2024-07-24T01:43:47.000Z`。[arXiv 版本史](https://arxiv.org/abs/2407.16008)标 v2 为 SSI-FM 版，提交于 03-14。 | 关闭首发。03-14 提交不是 03-08 的版本证据；没有来源显示会议稿在本窗实质修订，不把合成偏好标签直接认作真值，也不无条件继承 workshop 的对照数字。 |

## 每日机构来源边界

来源按 README §2 列序。定点搜索以官方域和 03-07 至 03-09 的边界日期为主，搜索结果只用于定位官网、归档或原件。

| 来源 | 归档入口、查询与停止位置 |
| --- | --- |
| OpenAI | [03-07 18:28Z 指数快照](https://web.archive.org/web/20250307182836/https://openai.com/research/index/)首项 02-27 GPT-4.5 System Card，快照在窗口内，不能单独关闭；[03-16 快照](https://web.archive.org/web/20250316130241/https://openai.com/research/index/)实际首两张为 03-10 Detecting misbehavior、02-27 GPT-4.5 System Card。再读 [API Changelog](https://developers.openai.com/api/docs/changelog) March 段，止于 03-03/03-11 相邻边界，不滚查无关时期。 |
| Anthropic | [03-10 Research](https://web.archive.org/web/20250310194539/https://www.anthropic.com/research)可读主标题与精选块，无窗内卡；[03-11 News](https://web.archive.org/web/20250311095258/https://www.anthropic.com/news)从首两张 03-06 Console 和 OSTP 开始，到 02-24 Claude 3.7 与 visible extended thinking 即停止。 |
| Google AI | [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/)跨 03-10 TIPS 到 03-05 KiVA；Gemini API changelog 有 03-07 测试版。对 [Google Research](https://research.google/pubs/)试 `?year=2025`，页面的年份输入未选中，无日层获据；[03-12 快照](https://web.archive.org/web/20250312163842/https://research.google/pubs/)仅确认目录，不是可定位的日级技术清单。作者后出的 Gemini [arXiv v1](https://arxiv.org/abs/2503.07891v1)提交流 03-10 22:16:45Z，最早 03-12 00:00Z；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.07891) `arxiv.content` / `findable` / `registered=2025-03-12T02:21:22.000Z` 限定该 arXiv 事件为北京 03-12，和目录 03-11 标签及 API 两码事。 |
| Meta / FAIR | [Blog p5](https://ai.meta.com/blog?page=5)读 03-12、03-06、03-05 相关卡；病理应用只是使用已知 DINOv2。Research Publications 现页无目录，availability 的最近指针为 2026-10-06，不是同期材料；不能以 Blog 按月边界替代论文库。 |
| Qwen | [03-06 官网归档](https://web.archive.org/web/20250306114012/https://qwenlm.github.io/)和 [03-15 归档](https://web.archive.org/web/20250315100738/https://qwenlm.github.io/)首项均为 QwQ-32B，正文 time title `2025-03-06 00:00:04 +0800`；旧侧紧接 02-25 QwQ-Max-Preview。官网仓库日段看到 `df6cca1` 03-06 02:58:56+08 合并，已覆盖窗口前后；不把 commit 当比原文更精确的公开时刻。 |
| DeepSeek | [API changelog](https://api-docs.deepseek.com/updates/)读 03-24 至 01-20；[官方工程索引](https://github.com/deepseek-ai/open-infra-index)读到 2 月开源周 Day 6/4 月下一工程报告。DeepEP/DeepGEMM 仅定点查 Releases 与开源周原始条目，未出现当窗发布；没有扩大到逐提交。 |
| Moonshot | [平台 Blog](https://platform.kimi.com/blog)从 04-07 到 03-03 Muon 后停止；在 [官方 GitHub](https://github.com/MoonshotAI)对应到 [Moonlight](https://github.com/MoonshotAI/Moonlight) / [MoBA](https://github.com/MoonshotAI/MoBA) 已有项目与之后的 [Kimi-VL](https://github.com/MoonshotAI/Kimi-VL)。[Kimi-VL 权重目录](https://huggingface.co/api/models/moonshotai/Kimi-VL-A3B-Thinking)创建于 04-09，是后续 artifact 的存在边界，不是 3 月公开证明。 |
| Z.ai / GLM | 现 Research 分页停止在 2025-12 的“查看更多”，归档 availability 只定位到 2026；[CogView4](https://github.com/zai-org/CogView4)日期有 03-04 和 03-24 两端。核 [zai-org](https://github.com/zai-org) 与旧 [THUDM](https://github.com/THUDM) 只能定位系列，历史 GLM 公告边界仍缺。 |
| Seed | [04-27 官方研究页快照](https://web.archive.org/web/20250427134132/https://seed.bytedance.com/en/research)读 SSR Catalog `PublishDate` 与对应 `TitleKey`，在 `seedream-2-0-a-native-chinese-english-bilingual-image-generation-foundation-model` 的 `1741536000000`（北京 03-10）与下一项 `the-rise-and-down-of-babel-tower-...` 的 `1740931200000`（北京 03-03）间跨窗，已读到下项 TC-MoE（02 月末）即停。[Seedream 2.0 独立页](https://seed.bytedance.com/en/seedream2_0)原文日期 03-11，不用 Catalog 的日期覆盖正文。现站论文目录及 GitHub 组织页仅作指向已知主题项目，不扩扫仓库。 |
| ERNIE | [中文技术博客](https://ernie.baidu.com/zh/research/)和[官方仓库](https://github.com/PaddlePaddle/ERNIE)的可见历史入口未下探到 03-08；百度作者方[同期通稿](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)核 03-16，后续[开源公告](https://ernie.baidu.com/zh/research/posts/ernie4.5/) 06-30，不能由相邻的已知模型版本替代本窗历史索引。 |
| MiMo | [项目首批初始化](https://github.com/XiaomiMiMo/MiMo/commit/13f6091d654e35e86c306d95a543751a1dce6218)字段 `2025-04-30T08:24:06.000+08:00`；[官方首批 RL 权重](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-RL) `createdAt=2025-04-29T23:48:55.000Z`，双证均晚于窗口。不泛化为小米公司此前无 AI 研究。 |
| MiniMax | [旧中文 News](https://web.archive.org/web/20250307185309/https://www.minimaxi.com/news)快照可见 News 标题和本地化文本（含 MiniMax-01），未见带日期的卡列表，且只覆盖到 03-07 18:53Z；03-12 请求仍指向同一快照。现中/英文研究博客和 Agent Tech Blog 不能到同期；[MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01)及[后出的 MCP 发布](https://www.minimax.io/news/minimax-mcp)只给项目边界，不可替代该窗历史清单。 |

未对混元发出访问或替代查询。未用每周源常规补齐；除 OpenReview、DeepEP、DeepGEMM 外未遇需另开固定按需源的当窗明确触发。当前需要独立校准与签收，本文不构成签收记录。
