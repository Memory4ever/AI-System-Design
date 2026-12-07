# 2024-11-24 历史 Daily：来源原始依据

执行于 2026-12-02（北京时间），目标日仅 `2024-11-23`。窗为 `[2024-11-23T00:00:00+08:00, 2024-11-24T00:00:00+08:00)`，UTC 为 `[2024-11-22T16:00:00Z, 2024-11-23T16:00:00Z)`。仅检查每日来源及实际触发项；没有跨日扫描、Catchup 或使用其他报告推导。

## arXiv 公告边界

- [历史时点官方规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)：美东周日到周四 20:00 例行公告，周五、周六不公告；覆盖 new、replacement、withdrawal notice 和 cross-list。2024-11-28 Thanksgiving 延期不属于本窗。11 月采用 EST（UTC−05:00），美东周五 20:00 等于北京时间周六 09:00，但不是例行时点。
- [此前列表 20241122025103](https://web.archive.org/web/20241122025103id_/https://arxiv.org/list/cs/new) 的响应标题行是 `Showing new listings for Friday, 22 November 2024`；[此后列表 20241125023439](https://web.archive.org/web/20241125023439id_/https://arxiv.org/list/cs/new) 为 `Showing new listings for Monday, 25 November 2024`。这两个是实际页面的公告标签，而非根据 Wayback URL 推断的发布日。前一时点为美东周四晚/北京时间周五，后一时点为美东周日晚/北京时间周一。只核页眉，不读相邻 new/cross-list/replacements 正文，也不为本日空跑各主题搜索。
- [DataCite 登记旁证](https://api.datacite.org/dois?client-id=arxiv.content&state=findable&query=registered%3A%5B2024-11-22T16%3A00%3A00Z%20TO%202024-11-23T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1)：`client-id=arxiv.content`、`state=findable`、`query=registered:[2024-11-22T16:00:00Z TO 2024-11-23T15:59:59.999Z]`，以毫秒表示右开整日，响应 `meta.total=0`、`totalPages=0`、`data=[]`，未分页；含下一日零时的复核查询也返回 0。查询形状正控为目标窗外的 `registered:[2024-11-21T00:00:00Z TO 2024-11-21T16:00:00Z]`，同一 client 返回 `total=812`，只查看返回首项的 DOI/`registered`/`state` 字段，未扫该日榜。这里的 `registered` 不是公开时刻，且不证明没有修订，仅为官方日程判空作旁证。

## 日期夹点与代表排除

| 原始入口 | 读取边界与处置 |
| --- | --- |
| [OpenAI News RSS](https://openai.com/news/rss.xml) | 原 RSS 保留跨年条目；按 item `pubDate` 局部排序切出目标日，`2024-11-21T18:30:00+08:00`（红队研究）和 `2024-12-04T18:00:00+08:00`（客户案例）包围本窗，0 条。没有把其他日期的 RSS 条目算作原始候选。 |
| [Anthropic Research 20241120012651](https://web.archive.org/web/20241120012651id_/https://www.anthropic.com/research)、[News 20241122192428](https://web.archive.org/web/20241122192428id_/https://www.anthropic.com/news) | 实取两份历史 HTML 并验证标题。News 中 [AWS/Trainium](https://www.anthropic.com/news/anthropic-amazon-trainium) 的 `publishedOn=2024-11-22T13:00:00.000Z` 对应北京时间 11-22 21:00；同一封面卡和 CTA 的 `updatedAt` 晚于 UTC 16:00，但不是正文公开字段，也未见独立修订发布。官网 [评测统计](https://www.anthropic.com/research/statistical-approach-to-model-evals) 11-19、[MCP](https://www.anthropic.com/news/model-context-protocol) 11-25，为窗外夹点，非覆盖证明。 |
| [Google Research 2024 Blog](https://research.google/blog/2024/)、[DeepMind News p8](https://deepmind.google/blog/page/8/) | Research Blog 的 11-25 三条之后是 11-21 目录夹点，无 11-23；未打开用户指定项。DeepMind p8 的两条 11 月记录在目录即标 Science，按暂停边界不展开，紧接进入 10 月。另核 Research Publications 当前为年份筛选，以及 Wayback 请求跳到 `20241122221327`；日期邻近不能证明涵盖次日剩余窗口。 |
| [Meta Blog p13](https://ai.meta.com/blog/?page=13)、[SPDL 原文](https://ai.meta.com/blog/spdl-faster-ai-model-training-with-thread-based-data-loading-reality-labs/) | 目录显示 12-06 后接 11-13。SPDL 官网标 `November 22, 2024`，不补造时区；[冻结项目 README](https://github.com/facebookresearch/spdl/blob/e215941784896b096d2dd99352823e93141475f6/README.md) 已明确基于线程并行的数据加载，GitHub 原始提交字段 `2024-10-31T16:37:57Z`，不把 11-22 博客当作核心机制的首次公开。未见独立落窗的新技术发布；不评技术分。 |
| [Qwen Blog RSS](https://qwenlm.github.io/blog/index.xml) | 只取相邻 `pubDate` 与窗内行：Qwen2.5-Turbo `2024-11-15T00:00:03+08:00`、QwQ `2024-11-28T00:00:03+08:00`，窗内 0 条。 |
| [DeepSeek API 更新日志](https://api-docs.deepseek.com/updates/) | 日期栏 `2024-12-10` 后接 `2024-09-05`；另核 11-20 R1-Lite 原文，不混作 API 日志上的发布；Research 列表仅到 2025-05，不能覆盖历史全部研究。 |
| [Kimi 官方平台发布记录](https://platform.kimi.com/blog/posts/changelog) | 核相邻标题 `2024年12月2日` 和 `2024年11月4日`，窗内无日志项。当前 Blog 可见的 2024 标注为 5–9 月，未把平台日志当作模型发布历史。 |
| [百度千帆 2024 年 11 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月) | 查看相邻 `11月25日` SDK、`11月22日` 模型管理 API 两行；SDK 行同时指向更早的模型身份，不当成同期首次发布。ERNIE 博客的 Wayback 查询实际跳到 `20250630092452`，故没有得出技术博客全覆盖。 |
| [小米 MiMo 发布回顾](https://mimo.mi.com/docs/en-US/news/latest/v2.5-open-sourced) / [MiniMax-01 公告](https://www.minimax.io/news/minimax-01-series-2) | 前者确认该系列首个开源推理模型在 2025-04；后者只指向 2025-01-15 的单一发布，不能推出 MiniMax 在 2024 无相关内容。 |

SPDL 可见性旁证：[GH Archive](https://www.gharchive.org/) 的 `github_events` 以 `repo_name='facebookresearch/spdl'`、`created_at >= '2024-10-01 00:00:00'`、`created_at < '2024-11-25 00:00:00'` 排序 `ORDER BY created_at LIMIT 10`，可见 `WatchEvent 2024-10-01T18:06:30Z`、`PushEvent 2024-10-02T21:12:06Z refs/heads/ffmpeg7.1`。事件说明仓库当时公开可见；机制内容以冻结作者 README 为据，不由事件类型推出。

## Seed 论文与技术博客

原始入口为 [论文目录](https://seed.bytedance.com/en/public_papers) 与 [Research / Blog](https://seed.bytedance.com/en/research)。取目录访问所用公开 JSON：[type=1 首游标](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)。相同参数替换 `article_type`（`1` 论文、`2` Blog），`page_token` 为 `0`、`20`、`40`。`ArticleMeta.PublishDate` 为毫秒时间戳，按北京时间换算；日期以目录字段计，不用索引重新定义首公开。只看相关主题切片和日期夹点，不逐项关闭全年清单。

- Header `x-tt-locale: US`：type1 `p0` 返回 19 条、日期降序；紧邻窗子的 `ArticleMeta.ID=245`（DiG）为 `2024-11-25T16:00:00Z`，`ID=166`（DSTC）为 `2024-11-19T16:00:00Z`，即北京时间 11-26 / 11-20。`p0` 最旧条目已到北京时间 10-03，`p20` 最晚为 10-02，确认停止边界；无需读取更旧论文。type2 `p0` 仅有北京时间 12-12 / 10-11 两条，`p20` 返回空、`has_more=false`。
- Header `x-tt-locale: CN`：type1 三游标正文均空，`p40 has_more=false`；type2 `p0` 仅 12-12 / 10-11 两条，之后 `p20` 和 `p40` 空，`p40 has_more=false`。后台 `total` 不是语言过滤后的实返回条目数。英文、中文目录只证明可见切片没有本窗日期，不对隐入、移除或未收录的事件作保证。
