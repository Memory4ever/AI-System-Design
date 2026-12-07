# 2026-08-09 日报来源补查：2026-08-08（北京时间自然日）

检查时间：2026-11-21T18:39:49+08:00。只补遗漏；旧日报的范围、空候选及复核记录见[原稿快照](baseline-before-supplement-20261121.md)。旧原稿 Git blob：`8ebffa5787c980c85a3702d4b26ee649b672aca8`。本次不查 Weekly，也不重开已存在的邻日结果。

## arXiv：先核有无公开批次

补窗为 `[2026-08-08 00:00, 2026-08-09 00:00)` 北京时间，折合 `[2026-08-07 16:00, 2026-08-08 16:00)` UTC、美东 `[8 月 7 日周五 12:00, 8 月 8 日周六 12:00)` EDT。[公告与发号规则](https://info.arxiv.org/help/availability.html)下，此窗无常规公告；相邻的常规边界是北京时间 8 月 7 日和 8 月 10 日各 08:00，均不在补窗。官方假日表两者之间没有例外；[状态页](https://status.arxiv.org/)只显示当前和计划状态，[官方博客](https://blog.arxiv.org/)与日期限界的延期公告检索未找到指向周六的公告，不把状态页或索引无命中单独当历史证据。

查 [DataCite 注册段](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.%2A%20AND%20registered%3A%5B2026-08-07T16%3A00%3A00Z%20TO%202026-08-08T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1&page%5Bnumber%5D=1)，`doi:10.48550/arxiv.*` 与 `registered` UTC 范围取交集，HTTP 200，`meta={total:0,totalPages:0,page:1}`，`data=[]`，第 1 页停止。附带正对照：8 月 7 日 UTC 全日同式查询为 1,227 条，返回样本 `2608.06064`、`registered=2026-08-07T02:04:42Z`、client `arxiv.content`。正对照只检验查询非恒空，不是候选池。`registered` 语义参见 [DataCite 文档](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。

| 精确 DOI 原件 | 精确 v1 提交记录（UTC） | DataCite registered（UTC） | 判断 |
| --- | --- | --- | --- |
| [2608.06377](https://api.datacite.org/dois/10.48550/arxiv.2608.06377) | [2026-08-06 17:59:58](https://arxiv.org/abs/2608.06377v1) | `2026-08-07T02:12:02.000Z` | 提交时间在周四 14:00 EDT 截止之前；按规则最早公告和登记都落北京 8 月 7 日，不是补窗。 |
| [2608.06378](https://api.datacite.org/dois/10.48550/arxiv.2608.06378) | [2026-06-05 12:53:07](https://arxiv.org/abs/2608.06378v1) | `2026-08-10T01:37:37.000Z` | 紧邻 ID 登记已跳到北京 8 月 10 日；6 月提交与 8 月登记跨日，只作登记边界对照，不反推该篇实际公告日。 |
| [2608.07009](https://api.datacite.org/dois/10.48550/arxiv.2608.07009) | [2026-08-07 09:22:17](https://arxiv.org/abs/2608.07009v1) | `2026-08-10T01:52:11.000Z` | 周四截止后、周五截止前提交；最早公告与登记落北京 8 月 10 日。只作主线样本边界核对，复用[既有归属](../../10/README.md#3-候选与判断)。 |

三条精确登记均为 `arxiv.content`、`findable`，未把提交日、登记时刻改写为官方公告时刻。无窗内 DOI 注册记录意味着未发现窗内新公告的登记证据；不能单凭登记段排除跨日登记、重要修订或别处先公开。因此另核公告节奏、延期线索、边界和有日期的机构入口。对 `cs.CL/LG/DC/AI`、多模态与 VLA（`cs.CV/RO`）、编译与运行时（`cs.AR/PL/OS/PF`）、检索与协作（`cs.IR/MA`）使用相同公开公告边界，不用提交日接口将周末稿件或邻批宽目录变成本日审阅队列。本次未发现指向本窗的更早正文、重要修订或延迟公开线索。

## 机构核对和检索停点

- OpenAI [Research](https://openai.com/research/index/)可见列表未到目标段；以其[官方公开 RSS](https://openai.com/news/rss.xml)中 `pubDate` 衔接。当前 1,421 条可解析日期，按北京时间补窗取交集为 0；最近前项 `2026-08-07T15:20:00Z`（北京 8 月 7 日 23:20），后项 `2026-08-10T00:00:00Z`（北京 8 月 10 日 08:00）。只主张 RSS 可见发布范围。
- Anthropic [Research](https://www.anthropic.com/research)首页及页码 3、5 的可见/内嵌记录没有到目标时段；`/rss.xml` 和 `/research/rss.xml` 均返回 404，[站点地图](https://www.anthropic.com/sitemap.xml)仅提供最后修改字段，不代替发布时间。保留原覆盖；定点核相邻发布与目标日官方域，[8 月 10 日的具名正文](https://www.anthropic.com/research/riemann-zeta)是数学应用且窗外，未发现能恢复补窗新增前段的官方历史目录或当时原始发布。Google 核 [DeepMind](https://deepmind.google/research/) 与 [Research](https://research.google/pubs/) 可见入口及确切日期的主线主题；[WeatherNext 正文](https://deepmind.google/blog/weathernext-ai-model-achieves-breakthrough-in-forecasting-cyclones/)为 8 月 6 日且属本项目暂缓范围，[Agent 征集](https://deepmind.google/blog/investing-in-multi-agent-ai-safety-research/)的 8 月 8 日只是申报截止，未构成首发事件。Meta 核 [FAIR](https://ai.meta.com/research/) 与具名原件，[WaiT](https://ai.meta.com/research/publications/wait-for-the-signal-simple-frequency-aware-flow-matching/) 8 月 4 日和 [Muse Code/Spark 1.2](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2) 8 月 5 日，均非补窗。
- Qwen 在[旧 Blog](https://qwenlm.github.io/blog/)可见日期较旧，核 [qwen.ai 官方文章源](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)完整返回 41 条的 `extra.date`，8 月目标日两侧是 `2026-08-03T10:00:00+08:00` 的 Qwen3.8-Max 和 `2026-08-26T20:30:00+08:00` 的 Qwen3.8-Flash-Next，无补窗条目。DeepSeek 核 [Research & News](https://deepseek.com/en/news/) 8 月段两侧和[变更日志](https://api-docs.deepseek.com/updates/)定点发布字段；6 月 24 日 V4 报告、9 月 10 日 V4.1 Flash 和 8 月 16 日定价生效不作 8 月 8 日研究事件。
- Moonshot 检查 [Kimi 平台 Blog](https://platform.kimi.com/blog) 可见目录及 [Kimi K3 官方仓库 release](https://github.com/MoonshotAI/Kimi-K3/releases)第 1 页（无 release）；Kimi Code 官方变更记录的 K3 条目为 7 月，日期为 8 月 8 日的精确项未发现。目录和具名仓库操作只覆盖相应公开切片。
- 混元原日报在旧窗口的观察仍有效；既有浏览器会话发出停止要求，本次未访问受限入口、重试或采用替代路线。没有覆盖补窗新增 `[00:00,09:00)` 的合法官方历史快照；不把这一源计入零遗漏结论。
- Z.ai [官方 Research](https://www.zhipuai.cn/zh/research)可见目录跨过 8 月 14 日和 6 月 16 日，另查[官方发布说明](https://docs.z.ai/release-notes/new-released)及目标日域内检索；无落窗标题。Seed [论文目录](https://seed.bytedance.com/en/public_papers)按时间从新到旧，第 1 页（共 14 页）从 8 月 12 日 Harness-IF 跨到 8 月 6 日 GST-Bench，已越过补窗；[官方 Audio Blog](https://seed.bytedance.com/en/blog_list/audio) 最接近的 SeedRealtime 是 8 月 5 日，保留旧归属。
- [ERNIE Blog](https://ernie.baidu.com/blog/zh/)可见列表跨过 11 月 5 日 5.5 Flash Base 与 5 月 9 日 5.1；[ERNIE releases](https://github.com/PaddlePaddle/ERNIE/releases)第 1 页只有 2025-06-30 的 ernie-4.5 tag。小米 [Paper/Blog](https://mimo.xiaomi.com/) Paper 区首条显示 6 月 29 日，Blog 定点日期查询和具名 [MiMo](https://github.com/XiaomiMiMo/MiMo/releases)、[V2-Flash](https://github.com/XiaomiMiMo/MiMo-V2-Flash/releases)、[V2.5-ASR](https://github.com/XiaomiMiMo/MiMo-V2.5-ASR/releases) release 首页面没有条目；不把首页无日期的宣传卡当历史归档。MiniMax 核[英文 Blog](https://www.minimax.io/blog) 与[中文 Blog](https://www.minimax.cn/blog)，邻近为 H3（英站 8 月 3 日、中文目录 7 月 31 日）与 Music 3.0（两站 8 月 13 日）；[Agent Tech Blog](https://code.minimax.io/docs/techblog)当前可见最早为 9 月 19 日，[H3 release](https://github.com/MiniMax-AI/MiniMax-H3/releases)无版本条目。
- 辅助检索范围限 8 月 7–9 日和精确 `August 8, 2026` / `2026-08-08`，以 Language/Multimodal Model、Training、Inference、Agent、Evaluation、Report 为主题；按机构官方域限定，只恢复具名原件，不以返回排序或目录收录日当首发证明。GitHub 精确组织搜索（`created:2026-08-07..2026-08-09`，MoonshotAI、PaddlePaddle、XiaomiMiMo、MiniMax-AI、QwenLM 分别第 1 页）均 `total_count=0, incomplete_results=false`，只查新仓库线索，不代表 release 或更新全量。没有实际触发按需来源，未扫描周频。

## 独立终审

`root`（非初稿作者）核对全部 14 个应到期来源及有界查询。用同一 `client-id=arxiv.content` 对 08-08 BJT 的 UTC 登记窗返回 0，以相邻公布期的 1,227 注册作有效正对照；周五/周六公告停顿、相邻 `06377` / `06378` 精确 DOI 及下一批 `07009` 已核，登记不冒充实际上架时刻。重新解析 OpenAI RSS 1421 条、Qwen 官方日期列表 41 条，均没有当窗公开命中；复读智谱夹窗日期和 DeepMind 具名征集的截止语义，未检查无关论题。其余机构用已有可查原件和目标窗口的作者记录，不把搜索漏索引或 GitHub 组织负查称作全量。Anthropic 必查未恢复状态从“检索受限”纠正为“受阻”；与混元的补窗 00:00～09:00 限制均按真实材料定点隔离，不重开已停表面。

逐字快照 Git blob 等于原稿 `8ebffa5787c980c85a3702d4b26ee649b672aca8`，原窗口及零候选状态复用。补窗无候选、证据审阅和 Books 的实际写入对象；保留两项外部缺口，整日语义通过。V3 与限定 `git diff --check` 通过。
