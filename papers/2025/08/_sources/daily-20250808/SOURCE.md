# 2025-08-08 Daily 来源与停点

窗口为 2025-08-07 北京自然日，即 UTC [08-06 16:00, 08-07 16:00)。作者接续 [首批采证](CALIBRATION.md)，检查于 2026-11-22 晚（+08:00）。这里只记本日入口、日期、覆盖边界与定点重开。未用 Catchup，周频未扫，混元零请求。

## arXiv 公告与主题停点

[官方 CS 公告历史原件](https://web.archive.org/web/20250807120650id_/https://arxiv.org/list/cs/new)复取 HTTP 200；页头 Thursday, 7 August 2025，New 515/515、Cross 69/69、Replacement 343/343，无列表分页余项。按 [2025 适用的公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md#announcement-schedule)，用公告日，不用提交时刻、抓取时刻或当前版本字段。该东部夏令时公告批次落在 08-07 BJT。

- 两轮从同一份原件按主题/分类取交集，并人工在匹配标题中选择需要题摘判断者。核心入口为 cs.CL/LG/DC/AI，补入口为 cs.CV/RO、cs.AR/PL、cs.OS/PF、cs.IR/MA；主类或交叉类命中均可，不因 cs.HC 首列漏掉兼属 cs.AI 的 GUI Agent。
- 第一轮题名入口：LLM/VLM/多模态与 foundation model、Transformer/MoE/长上下文/attention sink/KV、speculative decoding/serving/prefill/低比特/GPU 并行、pre/post-training/LoRA/PRM/GRPO/preference、agentic/tool/RAG、world model/VLA/video diffusion。首批四条显式加入。匹配为 New 97、Cross 6；其中 New 65 实读历史完整题摘，其他匹配按标题范围关闭。Cross 六条均为分子动力学、医学影像或通用负二项回归，未作正文队列。初次 Replacement 撤回/勘误等标题信号零命中。
- 第二轮以注意力稀疏/缓存、算子与编译、调度/显存、上下文压缩/检索/记忆、长程智能体、指令遵循、动作条件和离散生成等别名补查同页。新增 New 3 条，均实读题摘；相关 Replacement 命中 XSpecMesh 1 条并比对 v1/v2；无新增 Cross。68 指历史题摘数，不是候选数；927 仅是三栏原始宽名单，不作逐条关闭。原件页尾、所列补检主题和特定官方事件处停止，不扫所有学科或历史版本。
- 复查入口可从 [New](https://web.archive.org/web/20250807120650id_/https://arxiv.org/list/cs/new#item1)、[Cross](https://web.archive.org/web/20250807120650id_/https://arxiv.org/list/cs/new#item516) 和 [Replacement](https://web.archive.org/web/20250807120650id_/https://arxiv.org/list/cs/new#item585) 进入；[题摘筛选](SCREENING.md)保留本批身份、结论和原因。安全只在非操作的防护、评价与权限边界停点，不进入攻防构造、操作或复现。

## 机构来源

搜索仅用于发现。在项目官方域限定窗口附近及主题；仅有当前目录、搜索无命中、存档索引或 HTTP 200 均不构成历史覆盖。

| 来源 | 实取的窗口邻域、停点与限度 |
| --- | --- |
| OpenAI | [Research 当日附近快照](https://web.archive.org/web/20250807200555id_/https://openai.com/research/)实际解析到 GPT-5 相关 08-07 档；再见下节网页、开发者页、卡、API changelog、官方直播的分离。留网页先后缺口，不用发布会填回所有制品。 |
| Anthropic | [08-07 15:16Z Research 快照](https://web.archive.org/web/20250807151651id_/https://www.anthropic.com/research) HTTP 200，附近的明确版本是 [Opus 4.1](https://www.anthropic.com/news/claude-opus-4-1) 08-05。已检当时 Research 落地页和领域日期检索；落地页非全量可按日翻页的研究时序，另实取[现行 Research](https://www.anthropic.com/research)：可见列表只到 2026-09；首响应原 HTML 未给 `rel=next`，其中 2025 年 8 月 ISO 日期只出现 News 卡 Opus 4.1 的 08-05，不是这段历史目录。未恢复连续目标日分段，不报零。 |
| DeepMind / Google Research | [DeepMind Research 08-07 08:20Z](https://web.archive.org/web/20250807082022id_/https://deepmind.google/research/)和[出版列表第 2 页](https://deepmind.google/research/publications/page/2/) HTTP 200，后者日期跨 08-08/08-01；[Genie 3](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/)为 08-05。[Google 8 月官方档](https://research.google/blog/2025/08/)从 08-06 至 08-12 的条目含 08-07 主动选样稿，已读正文；[Google Research Publications 08-07 18:48Z](https://web.archive.org/web/20250807184821id_/https://research.google/pubs/)解析到索引，不见可靠目标日轴。只为该论文子流保缺口。 |
| Meta / FAIR | [可取得的 08-02 Research 快照](https://web.archive.org/web/20250802235858id_/https://ai.meta.com/research/) HTTP 200、早于窗口；[博客第 3 页](https://ai.meta.com/blog/?page=3) HTTP 200，所取正文未解析出落窗日期，官方域主题检索亦未恢复本窗原件。缺窗内/后邻研究时序段或具名原证。 |
| Qwen | [官网](https://qwenlm.github.io/)相关历史文章相邻为 [Qwen-Image](https://qwenlm.github.io/blog/qwen-image/) 08-04 与 [Qwen-Image-Edit](https://qwenlm.github.io/blog/qwen-image-edit/) 08-19。博客层查到两侧，没有目标日条目；另一个博客存档入口超时不作零命中依据。 |
| DeepSeek | [官网附近快照](https://web.archive.org/web/20250808163506id_/https://www.deepseek.com/)首次返回站点，后解析请求 TLS 失败；[官方版本时间轴](https://api-docs.deepseek.com/updates/)相邻为 05-28 R1 和 08-21 V3.1，API 发布流无目标日项；没有把 API 时间轴扩大成全研究论文覆盖。 |
| Moonshot / Kimi | [Kimi Platform Blog](https://platform.kimi.com/blog)实际 `time` 相邻 08-01、08-22；07-17 K2 报告不移日。Platform Blog 层到此；GitHub 历史事件另限组织项目的明确 release 或作者原件。 |
| 腾讯混元 | 用户明确停止。不请求官网、GitHub、搜索、缓存或代理；本日覆盖受限，只有用户解除才重开。 |
| Z.ai | [官方 Research](https://www.zhipuai.cn/zh/research)与[开发者发布索引](https://docs.z.ai/release-notes/new-released)当前响应可见，未恢复目标日历史目录；Research 可得最近存档落在 2026，不用当前清单反推历史为零。 |
| ByteDance Seed | [Research](https://seed.bytedance.com/en/research)、[08-17 历史论文目录](https://web.archive.org/web/20250817203449id_/https://seed.bytedance.com/en/public_papers) HTTP 200；新增实取[英文 Publication 日期流](https://seed.bytedance.com/api/get_article_list_v2?locale=en&article_type=1&publish_year=2025&page_token=0&count=100&order_desc=true)和[英文 Blog 日期流](https://seed.bytedance.com/api/get_article_list_v2?locale=en&article_type=2&publish_year=2025&page_token=0&count=100&order_desc=true)。均已读到本窗前，08-07 无该目录条目；原始字段和停止见下。两侧具名正文保原日期，不将目录标签当全球首公开。 |
| ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/)实取当前目录；技术报告 [ERNIE 4.5](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf) 原题面 06-29、[FastDeploy 2.0](https://ernie.baidu.com/blog/zh/posts/fastdeploy2.0/) 08-14。06-30 的目录近似存档早于窗，复取还有 TLS 失败。缺目标日历史论文目录/项目原始事件，不用两篇之间假定零。 |
| MiMo | [官网](https://mimo.xiaomi.com/)实取当前入口，历史查询最近入 12 月，日期主题检索未恢复本窗研究条目。缺当时技术报告索引或项目级原始公开事件。 |
| MiniMax | [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)及[Agent 技术博客](https://agent.minimax.io/docs/techblog)实取当前索引；英文/中文技术文章范围未保足目标日连续历史。 [Speech 2.5](https://www.minimax.io/news/minimax-speech-25)读核心正文：语言/音色与演示产品边界，无独立生成机制、可比成本或授权控制增量，不入选；`datePublished=00:00Z` 不外推实际发布时刻。缺本窗原始研究目录，不影响此贡献排除。 |

代码辅查的窗限为 `since=2025-08-06T16:00:00Z` 到 `until=2025-08-07T15:59:59Z`，GitHub 公共 commits API 分别查询 `MoonshotAI/Kimi-K2`、`zai-org/GLM-4.5`、`ByteDance-Seed/VeOmni`、`PaddlePaddle/ERNIE`、`XiaomiMiMo/MiMo-VL`、`MiniMax-AI/MiniMax-M1`、`QwenLM/Qwen-Image`：均 HTTP 403 / rate limit，在这批停止。没有把空数据或普通 commit 解释为发布；可凭恢复后的原始窗口结果或确有相关性的官方 release 回执定点复核。

[Google 主动选样稿](https://research.google/blog/achieving-10000x-training-data-reduction-with-high-fidelity-labels/)在月档、现页和[实取的最近历史件](https://web.archive.org/web/20250807213825id_/https://research.google/blog/achieving-10000x-training-data-reduction-with-high-fidelity-labels/)都标 August 7。历史件 HTTP 200，能读 Curation process 与 Cohen’s Kappa 正文，快照时间为 08-08 05:38:25 BJT，仅给已可见上界，不能自行转换发布时刻或判为窗外。没有其他可靠精确时间，按合同保留 08-07 官方日期级收据，不推断小时；见筛选送审。

### Seed 站方日期原子流补证

使用官方网页 bundle 声明的只读 `get_article_list_v2`，`locale=en`、站方客户端地区头 `x-tt-locale: US`，`publish_year=2025&order_desc=true`。解析英文对象的 `ArticleMeta.ID, PublishDate` 与 `ArticleSubContentEn.TitleKey`，而非搜索展示日。两条首批与 token 20 都 HTTP 200、状态码 0。

| 子流 | 首批实际页与相邻条目（北京时间的目录日期） | 实际停止点 |
| --- | --- | --- |
| Publication (`article_type=1`) | token 0，`total=94`、18 个英文对象、`next_page_token=20`；12-15 至 06-26 单调。ID 859 M3-Agent 的 `1755014400000` 为 08-13 00:00+08:00；下一项 ID 305 Seed Diffusion 的 `1754236800000` 为 08-04 00:00+08:00。 | token 20 首项为 06-20、20 个对象、下一 token 40；只验证分页方向，不再翻。 |
| Blog (`article_type=2`) | token 0，`total=45`、18 个英文对象、`next_page_token=20`；12-24 至 06-25 单调。ID 2003 VeOmni 的 `1755100800000` 为 08-14 00:00+08:00；下一项 ID 303 RoboCup 的 `1753977600000` 为 08-01 00:00+08:00。 | token 20 首项为 06-18、18 个对象、下一 token 40；不再翻。 |

午夜毫秒是站方编码的目录日期，而非已证明的部署/发布秒；`total` 不是英文实取条目数。两个子流均跨过 08-07，无同日条目；未声称清单以外的论文、仓库或媒体也无发布，原 GitHub 日期探查仍按限流停点保留。

## GPT-5：展示日、制品、正式发布分开

| 同一家族的事件/制品 | 本次实际读到的时间 | 本窗处置 |
| --- | --- | --- |
| [官方直播](https://www.youtube.com/watch?v=0Uu_VJeVVfo) | 复用首批实取原始 `startTimestamp=2025-08-07T16:50:42+00:00`、`publishDate=2025-08-07T11:36:07-07:00`，对应 08-08 00:50:42、02:36:07 BJT。 | 官方直播发布事件窗外，不能据其判断任一网页此前绝未公开。 |
| [产品发布文历史件](https://web.archive.org/web/20250807174456id_/https://openai.com/index/introducing-gpt-5/) | HTTP 200，有两个 `time[datetime]=2025-08-07T10:00`，网页显示 August 7；字段无 offset，首次可核存档是 08-08 01:44:56 BJT。 | 时间与同期太平洋时间发布节奏相符，但历史页面字段无时区，不证明网页首公开在窗内或窗外；不入当窗候选。 |
| [API 开发者文历史件](https://web.archive.org/web/20250807171344id_/https://openai.com/index/introducing-gpt-5-for-developers/)及 [API changelog](https://developers.openai.com/api/docs/changelog) | 历史件 HTTP 200，`2025-08-07T10:00` 无 offset；存档 08-08 01:13:44 BJT。API changelog 仅 Aug 7；带该日的模型型号/快照名不是 API 首次可用时间。 | 未确认独立 API 首公开的 BJT 日；不拿产品直播回填。已有发布说明足以区分 ChatGPT 运行时自动路由与 API 模型访问，不以材料不落窗推断没有这项差别。 |
| [System Card 历史入口](https://web.archive.org/web/20250807171409id_/https://openai.com/index/gpt-5-system-card/) | HTTP 200，`2025-08-07T00:00` 无 offset；存档 08-08 01:14:09 BJT。当前卡仍只显示 Aug 7。 | 日期字段精度/语义不足，不当作午夜真实首公开，不把直播时间移给入口、PDF 或防护数据。仅看防护口径：产品路由、部署级控制与安全评价要分开；不引入有害内容或测试操作。 |

三份历史件由 Wayback Availability 针对各官方 URL 查询 `timestamp=20250807155959` 给出最近命中后真实 GET；最近存档是「至迟已可见」，不是首公开下界。另查 [First Look](https://openai.com/index/gpt-5-first-look/) 显示 Aug 7 但无可用首公开时刻或新增工程命题，[工作场景稿](https://openai.com/index/gpt-5-new-era-of-work/)只作同发布宣传旁证，未找到足以单独前移工程材料的具名早档。跨日只点核 08-10 日报的 AMA 故障记录是另一个事件；未移动任何旧归属。重开限同一制品的有时区官方发布记录、窗截止前带正文的快照，或把日期级字段与官方发布时区/时序可靠绑定的原信号。

## 实际触发与停止

- COLM/OpenReview：仅为 KVSink [具名 OpenReview 论坛](https://openreview.net/forum?id=gIqb6zWZoO) 和已见的[会议 PDF](https://openreview.net/pdf?id=gIqb6zWZoO)。论坛遇浏览器校验，停；PDF 上的 COLM 2025 不能证明 08-07 前已公开，后到[独立日期回执](REVIEW_MENCIUS.md#kvsink-来源复核--colm-批次先后)用 07-14 具名录用名单与 08-27 BJT 正文已开放公告关闭会议批次先后；不据此称逐件精确首发。不另扫会议批次。
- IEEE/ICDSNE 仅具名早公开校验：[GanitBench 出版方](https://ieeexplore.ieee.org/abstract/document/11089442)登记 07-30；[HVT 作者早稿](https://www.researchgate.net/publication/393518748_Hierarchical_Verification_of_Speculative_Beams_for_Accelerating_LLM_Inference_Objectives_of_the_Work_Motivation)与 [arXiv v1](https://arxiv.org/pdf/2508.03726v1) 比核心及表 3，[Springer](https://link.springer.com/chapter/10.1007/978-3-032-07735-6_19)正式版 First Online 11-24；出版社付费全文非必要，不再请求。
- ACL Anthology：仅沿 `2508.04390v1` 的关联 DOI 查[具名出版记录](https://aclanthology.org/2025.fever-1.22/)的同作者、关键摘要和 `dateIssued=2025-07`；不扫会议，不把出版月解释成实际上线时刻。候选处置仍因任务复用与评分协议不同比较能力有限。
- MCP 仅作为 TURA 论文采用的接口，不是明确当日协议事件，不扫周频 MCP；Agent 源码与论文 appendix 只在独立准入后按主张定点核。无其他已确认的会议、协议或重大 release 触发，不列仓库遍历为待办。llama.cpp 单个具名 release 作窗口线索探查未取得可支持本窗相关变更的原字段，不追普通 PR 或 tag 批次。

## 后到状态与安全停点

- 2026-11-23 BJT，沿本日初筛限定队列补读精确原证；只在已采证 arXiv 家族轻查当前官方 abs 的版本/说明，不开未触发的当前正文。[XSpecMesh v2](https://arxiv.org/html/2507.23777v2) 新链接处说代码将发布，是未来式而非制品事件；维持 v2 非实质的有限比较，不另请求 GitHub 侧代证。
- 当前官方元数据 export.arxiv.org/api/query 单批 16 秒无数据停止；原家族页面的限定轻检中，`04660`、`04460`、`04149`、`04329`、`04324` 的 abs 元数据请求超时，当时保 v1 已实读原证；当前状态见下条具名恢复。其余经本批读到的当前页面中，[04339 明确撤回](SCREENING.md#当前事件局部重开)关闭；04403 有人评勘误并已定点核。仅出现新版本、录用或代码说明不移动本日。
- 具名恢复：前述 5 项 abs 暂时超时后，仅用各自 [04660](https://arxiv.org/abs/2508.04660)、[04460](https://arxiv.org/abs/2508.04460)、[04149](https://arxiv.org/abs/2508.04149)、[04329](https://arxiv.org/abs/2508.04329)、[04324](https://arxiv.org/abs/2508.04324) 的官方原页补读状态栏和 Submission history，5/5 可读；未见撤回或明确勘误标记，不声称比过后续正文。`04329v2` 提交为 08-07 08:30:41 UTC（周四 04:30:41 EDT），按[官方公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)最早周四 20:00 EDT，已到 08-08 08:00 BJT；提交落窗不等替换公开落窗。其余新版首次提交即在窗外。没有新增本窗版本事件，也未改用后续版本的实验。
- KVSink 只读同一 [arXiv v1](https://arxiv.org/html/2508.04257v1) 的必要技术域；COLM 批次线索已闭；只有具名且可核窗前正文才定点重开归属，不另走论坛限制。Seed 英文 Publication/Blog 已越窗；对已触停止的日频域不走受限替代。混元严格零请求，无周频或 Catchup。
- [防护批](EVIDENCE_BATCH_05.md)只保可写出的非操作性论点；[五项隔离](EVIDENCE_BATCH_05.md#非操作证据隔离)不取操作域、附件或测试流程，不作任何正面保证。GPT-5 的官方直播、显示日和制品时点继续分别记，不重开操作性安全正文。

## 整日独立复核来源交接

- **原件、分母和分层。** 只按 08-07 BJT。十四日频见[日报 §2](../../08/README.md#2-来源覆盖)，实际触发见本页上节。CS New/Cross/Replacement 三栏 515/69/343 到尾；两轮主题筛选、68 个 New 完整题摘及 XSpecMesh 的单次修订记录均维持原范围。见[筛选及归属](SCREENING.md#候选身份与交接)与[局部排除](SCREENING.md#局部排除)。53 个 New 初拟收入与 Google 组成 54；其中 48 候选、1 项正式撤回、5 项非操作隔离。13 个初筛排除、2 项早公开另列。非初选的公告不组成逐项阅读队列；日级复核按原因分层抽样并定点核重要反侧/修订。
- **核得的日期与仍隔离的日期。** Google 仅取博客官方 08-07 日期级候选；Seed 英文 Publication／Blog 已夹窗，不替仓库事件；KVSink 的 COLM 录用名单与后来会议正文分开；GPT-5 官方直播明确为 08-08 BJT，产品文、开发者文、System Card 的单件日期仍待有时区官方记录、窗前带正文快照或等价原证，不采作本窗正面证据。早公开或窗外家族不移日期。
- **外部限制及重开。** 日频机构未恢复的历史目录，只凭可核目标日原始索引或具名官方制品定点恢复；GitHub 403 和 OpenReview 论坛校验均已停，不绕行。混元保持用户止步、零请求。未核得的材料不支撑候选、Books、无遗漏或性能／安全保证；本交接不盖 Coverage 或 DAY 章。
- **作者分层回抽。** [新抽 5 项及具体原件](SCREENING.md#作者补充分层回抽)不扩宽列表或改变候选分母。Qwen／Kimi 的可读博客邻域与 GitHub 辅助检索失败分列；COLM 正文批次的身份已靠具名记录闭合，OpenReview 论坛仍不请求。Anthropic 的现行入口并未提供可用的目标日连续资料，历史缺口继续隔离。
