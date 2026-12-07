# 2024-07-01 日报：来源检索原始记录

检查时间：2026-12-02 23:27–23:35（北京时间）。研究窗只含 2024-06-30 北京自然日，即 `[2024-06-29T16:00:00Z, 2024-06-30T16:00:00Z)`。定位日期由各原件给出，检索或回放日期不是发表日期。未运行 Catchup，不扫描每周源或暂停源。

## arXiv

- [2024-05-10 固定官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/b9ecc5e9cce6a2e1c4ad0044dc0384422b284ef5/source/help/availability.md)列 2024-06-19 和 2024-07-04 为节日，无 06-30 例外。北京窗口是美东夏令时周六 06-29 12:00 到周日 06-30 12:00；周五、周六无晚间公告，前一批是 06-27 周四 20:00 EDT（北京 06-28 08:00），后一批是 06-30 周日 20:00 EDT（北京 07-01 08:00）。
- [前份 Computer Science 原榜](https://web.archive.org/web/20240630115504id_/https://arxiv.org/list/cs/new)页眉 Friday, 28 June 2024，显示 New 365、Cross 56、Replacement 249；[后份原榜](https://web.archive.org/web/20240701040735id_/https://arxiv.org/list/cs/new)页眉 Monday, 1 July 2024，显示 New 291、Cross 45、Replacement 215，均显示完整份额。仅用邻榜页眉和区段确认排程，不将邻榜数算成本窗命中，不展开邻榜审阅。
- [当窗 DataCite 查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-06-29T16%3A00%3A00Z%20TO%202024-06-30T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1)条件为 `client-id=arxiv.content` 和登记的 UTC 毫秒闭区间；`meta.total=0`。同客户端、`registered` 查询 [06-28 00–16Z](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-06-28T00%3A00%3A00Z%20TO%202024-06-28T15%3A59%3A59Z%5D&page%5Bsize%5D=1) 为 862、[07-01 00–16Z](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-07-01T00%3A00%3A00Z%20TO%202024-07-01T15%3A59%3A59Z%5D&page%5Bsize%5D=1) 为 703。可复查的 07-01 样例 [2406.19748](https://api.datacite.org/dois/10.48550/arxiv.2406.19748)登记 `2024-07-01T01:31:45.000Z`、`findable`、`arxiv.content`，虽 ID 属 2406，仍不是当窗。登记对照不覆盖旧论文 Replacement 或其他发布渠道，不代替原排程。

## 有限恢复记录

- [Anthropic 同期 News 原件](https://web.archive.org/web/20240701032547id_/https://www.anthropic.com/news)解析内嵌 `publishedOn`；最新列出 `2024-06-26T17:20:00.000Z`，回放取样为 07-01 03:25:47Z。其 [Interpretability](https://www.anthropic.com/research/team/interpretability) 给出 [Circuits Updates – July 2024](https://transformer-circuits.pub/2024/july-update/) 的 06-28 栏目日期；标题中的 July 不是发布时间。官方第三方评测公告标 07-01，为新资助征集，不是评测证据或生产结果。
- Google Research 按 2024 年筛，检查第一页 1–15/730 及[第二页](https://research.google/pubs/?category=2024&page=2) 16–30/730 的目录字段；没有可做本窗排程的逐日首公开日期。Google/DeepMind 限于 06-28 至 07-02 的日期线索与基础模型／训练／系统／多模态主题，回到官方目录和具名 V2A、Gemma 2 原文，未把 49 页年度集合变成筛选队列。
- Meta 对 Blog p9 与混合搜索 p14–16 的 2024 可见历史段交叉检查。混合目录不同类型条目不是单调的完整发表清单；p15 具名 06-27 LLM Compiler→07-01 Behaviour Distillation 是相邻可见出版项，不是整机构发布日期全集。AudioSeal [版本日志](https://github.com/facebookresearch/audioseal/blob/main/CHANGELOG.md)已在 06-24 有 0.1.4；[AudioCraft 档](https://github.com/facebookresearch/audiocraft/blob/main/CHANGELOG.md)的 JASCO 训练/推理工件条目为 2025-01-14，不能因 06-18 公告有后续计划就归入 06-30。[AudioCraft 所查主分支](https://github.com/facebookresearch/audiocraft/commits/main/?since=2024-06-29&until=2024-07-01)无该段提交。
- DeepSeek、Mooncake、GLM-4 公开 GitHub API 匿名访问响应限额后改用各仓的日期窗 HTML 及 `react-app.embeddedData.payload.commitsRefRoute.commitGroups`，没有将限额当作空结果。DeepSeek 两仓为 0；Mooncake `39f7a07f` 的 `committedDate` 为 `2024-07-01T16:49:09+08:00`，仅补 Blog 链接。GLM-4 的 `b9d6d386`、`3dec01c6` 分别为 `2024-07-01T17:00:28+08:00`、`2024-07-02T01:00:12+08:00`。GitHub 两项的分组标题都是 Jul 1，不能把它当北京日期；提交日期也不能独立证明公开时刻。
- Seed 用 `publish_year=2024&count=20&order_desc=true`，`x-tt-locale: US`、类型 1 页标 0→20→40：`sub_article_list` 长度 19、18、10，末页 `has_more=false`，`total=52`。沿同一原始日期字段浏览从 07-09 三个刊载项到 06-18 SD-Eval；不把 `ArticleMeta.PublishDate` 当每篇首公开证据。类型 2 的中英文各在页 0 回 2 条、续页无正文，以原响应有明确结束为界；`total` 为中文 43、英文 31。中文类型 1 页标 0、20、40 均无 `sub_article_list`，不能用来补齐英文差额。[Seed 官方项目](https://github.com/ByteDance-Seed)只作当窗具名发布补查。
- MiniMax News 两语第 9 页 `hasMore=false`。英语最后一个元数据为 `2025-02-09T16:00:00Z`，中文为 `2024-10-23T09:11:47.380Z`。中文第 9 页的 WAIC 活动预告 `publishDate=2024-10-30T04:05:35.221Z`，但[官方原文章](https://www.minimax.cn/news/想与星野海螺ai主创团队近距离交流我来安排)显示 2024.07.03，正文讨论 07-04 行程；两日期均不入窗，且无新增的模型机制或实验。

## 代表性排除

| 线索与原件 | 本窗处置 |
| --- | --- |
| [OpenAI CriticGPT](https://openai.com/index/finding-gpt4s-mistakes-with-gpt-4/) | 官方 RSS `2024-06-27T10:00:00Z`，不因周末汇总、转载或搜索重现而重归。 |
| [Anthropic 扩大政务访问](https://www.anthropic.com/news/expanding-access-to-claude-for-government)、[第三方评测倡议](https://www.anthropic.com/news/a-new-initiative-for-developing-third-party-model-evaluations) | 06-26 可用性公告、07-01 资助计划，分别早于和晚于本窗；均不提供可当作本窗独立实验证据的新结果。 |
| [Google Gemma 2](https://blog.google/innovation-and-ai/technology/developers-tools/google-gemma-2/)、[V2A](https://deepmind.google/blog/generating-audio-for-video/) | 两份第一方发布分别标 06-27 和 06-17；相邻新闻不移入。 |
| [Meta FAIR 六项发布](https://ai.meta.com/blog/meta-fair-research-new-releases/)、[Behaviour Distillation](https://ai.meta.com/research/publications/behaviour-distillation/) | Chameleon 等由 Meta 在 06-18 已发布；后者 Meta 卡片标 07-01，但[早期 arXiv v1](https://arxiv.org/abs/2406.15042v1)与[正式论文](https://proceedings.iclr.cc/paper_files/paper/2024/file/36d13b71487b29965a2d3f5fcc109afc-Paper-Conference.pdf)已包含 HaDES 主张，不把目录收录当成新贡献或重要修订。 |
| [DeepSeek-V2-0628](https://api-docs.deepseek.com/updates/#date-2024-06-28) | 官方版本/API 改动归 06-28，不用基准数字反推 06-30 有新增训练路线。 |
| [Kimi Context Caching 教程](https://platform.kimi.com/blog/posts/enhance-kimi-api-bot-with-context-caching)、[公测](https://platform.kimi.com/blog/posts/context-caching)与[同日费用示例](https://platform.kimi.com/blog/posts/how-to-save-90-percent-with-context-caching) | 06-26 教程、07-01 公测和同日文章是不同发布日期；后两者的产品条件不倒写入 06-30。 |
| [千帆 2024 年 7 月记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B47%E6%9C%88) | ERNIE-3.5-8K-0701 由原更新日志明确记为 07-01，不能从编号或近邻发布时间平移。 |
