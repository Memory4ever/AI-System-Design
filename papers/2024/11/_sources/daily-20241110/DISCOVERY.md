# 2024-11-10 Daily：发现与日期边界

检查时间为 2026-12-02，本日报只处理 `2024-11-09` 北京时间 `[00:00, 次日00:00)`。不使用旧周报、Catchup 或暂停材料。

## arXiv

- [2024 年规则原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)：通常周日到周四美东 20:00 公告，周五、周六不公告。目标窗已经是标准时；上一常规公告映射到 11-08 北京 09 时，下一常规公告映射到 11-11 北京 09 时。
- [11-08 原榜](https://web.archive.org/web/20241108024618id_/https://arxiv.org/list/cs/new)和[11-11 原榜](https://web.archive.org/web/20241111023832id_/https://arxiv.org/list/cs/new)的历史 HTML 标题分别是 Friday, 8 November 2024 与 Monday, 11 November 2024。CDX 在这两份归档之间没有周六目标原榜，归档缺席单独不用于作此判断。没有把两份邻榜中的论文拉入本窗。
- [本窗 DataCite DOI 核查](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-11-08T16%3A00%3A00Z%20TO%202024-11-09T15%3A59%3A59.999Z%5D&page%5Bsize%5D=10)返回 `total=0,totalPages=0`，仅为公告假设的辅助证据，不把登记时钟当全球首发。

## 机构日期与可复查的停止点

- [OpenAI 原 RSS](https://openai.com/news/rss.xml)的 `pubDate` 回读按 `+08:00` 筛查；10-31 18:00 ChatGPT Search 后、11-13 08:00 客户案例前无索引项。单独的论坛讨论（社区报错、产品效果主观比较）没有原始技术分析证据，不入选。
- [Anthropic Research 11-09 21:41 UTC 回放](https://web.archive.org/web/20241109214127id_/https://www.anthropic.com/research)的研究卡片最近 `publishedOn` 仍为 10-30 23:25 UTC；[News 旧档](https://web.archive.org/web/20241106134958id_/https://www.anthropic.com/news)回读 10 月末条目；API 11-06 记退役、11-13 记 PDF 可用性扩展，均不倒填本日。网页文件的 11-06 更新字段不是新研究。
- [Google Blog 月档](https://research.google/blog/2024/11/)可确认本月最早日标为 11-11，[Publications 11-07](https://web.archive.org/web/20241107184410id_/https://research.google/pubs/)早于本窗且传输对回放有截断，[DeepMind 11-13 回放](https://web.archive.org/web/20241113193922id_/https://deepmind.google/research/)不提供当窗汇总。指定 OpenReview 家族未查。另 [Meta 11-09 19:51 UTC 回放](https://web.archive.org/web/20241109195127id_/https://ai.meta.com/research/)能取得正文，未提供可核当日文章表；站内日期查询无具名确认，仍保留缺口。
- [Qwen 原 Blog](https://qwenlm.github.io/blog/page/5/)、[DeepSeek 原 changelog](https://api-docs.deepseek.com/updates/)窗口附近技术发布段；[Kimi 日志](https://platform.kimi.com/blog/posts/changelog)只有 11-04 与 12-02 相邻标题，旧研究档和 [MoonshotAI 官仓](https://github.com/MoonshotAI)并不能复原日级论文视图。
- [Seed 论文 p0](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)与[论文 p20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=20&order_desc=true)使用 `x-tt-locale: US`，取 `ArticleMeta.PublishDate` 换算本地日期。p0 为 19 项，11-06 与 11-11 夹窗；p20 18 项最晚 10-02，不应继续向旧页挖本日。[Blog p0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)仅 10-11、12-12 两条，[p20](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=20&order_desc=true)空；只证明可访问目录切片，不外推隐藏发布。
- [百度千帆 2024 年 11 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月)在本页 `h2` 的 `2024年11月` 到 `2024年10月` 切片有 28 条日期行；最近 11-07（4 条）、11-12（2 条），没有 11-09。全页唯一匹配 11 月 9 日的数据管理 API 行实际上位于 `2023年11月` 下，独立复核纠正跨年误取；下游链接也只能说明目前入口。当前 [ERNIE Blog](https://ernie.baidu.com/blog/zh/)、[Z.ai Research p2](https://www.zhipuai.cn/zh/research?page=2)不足以回到当日。MiniMax [12-07 中文 News](https://web.archive.org/web/20241207232637id_/https://www.minimaxi.com/news)可获得约 78KB HTML、未提供可确指 11-09 的技术记录；具名 [Video-01](https://www.minimax.io/news/video-01)的 `2024-08-31` 独立于本窗。[MiMo 官仓](https://github.com/XiaomiMiMo/MiMo)首代发布在 2025 年 4 月，因此不适用；`2025-04-26` 的建仓字段不是发布日期。
- Seed 独立复核确认英文查询及两侧题录；中文论文 p0/p20 无展示列表，中文 Blog p0 同两条、p20 空却有 `has_more=true`，不能当作中文来源零命中。§2 的结论只覆盖英文可访问切片。
