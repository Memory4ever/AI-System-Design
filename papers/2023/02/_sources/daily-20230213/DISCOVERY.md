# 2023-02-13 日报：源窗与零候选提案

本窗是北京时间 2023-02-12，UTC `[2023-02-11T16:00:00Z, 2023-02-12T16:00:00Z)`；核查的是本窗，不把邻日报的候选搬来。不用 Catchup，也未访问暂停的 Hunyuan。

## arXiv 公告边界

- **非作者复取后的当前结果**：[独立终审回执](FINAL_INDEPENDENT.md)重新取得精确 CS CDX 为 HTTP 200 `[]`，前后 02-10 / 02-13 两份实际回放亦均 HTTP 200、分别闭合到 #440/#443。下列 TLS 35 是作者早先实测留痕，不是当前查询的返回。空 CDX 仍只陈述存档切片，不代替官网或非例行活动覆盖。

- [精确时间 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230211160000&to=20230212155959&output=json&filter=statuscode%3A200&fl=timestamp%2Clength&limit=12) 经具名重试为 TLS 35，无 HTTP 正文，不是空索引；同窗 `/list/stat.ML/new` 为 HTTP 200 `[]`，后者不代 CS。 [Archive Availability](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20230212080000) 成功给出最近 `20230213210638`，不证明每个时点无捕获。
- 逐份读回缓存的两个真实临近页头：[前件 02-10 10:52:46Z](https://web.archive.org/web/20230210105246id_/https://arxiv.org/list/cs/new)为 `announced Fri, 10 Feb 23`；[后件 02-13 21:06:38Z](https://web.archive.org/web/20230213210638id_/https://arxiv.org/list/cs/new)为 `announced Mon, 13 Feb 23`。二者都是窗外，用于时间边界，不导入其 New/Cross/Replace。直接重新取得后件遇 TLS 35；相同实际回放原件在前次定点取得后保留并重新查页头。后件的存档时分不是公告时刻。
- [2023 年历史日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)下本窗为纽约周六 11:00 至周日 11:00，下一例行周日 20:00 对应北京周一 02-13 09:00，未列本日延期。[DataCite UTC 登记查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-11T16%3A00%3A00Z+TO+2023-02-12T15%3A59%3A59.999Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) HTTP 200，`data:[] / total=0 / totalPages=0`。日程、实际页头和登记查询仅支持无本窗例行公告证据，不支持涵盖非例行事件与所有修订的绝对零。

## 机构实查及排除

- [OpenAI News RSS](https://openai.com/news/rss.xml) 本次实取 1,492 项，按原时区 `pubDate` 转北京时间，02-12 零项。Research 同期 CDX 抓取失败，News 不承担历史 Research 完整性；Plus 地区开放注记不是可纳入的技术机制，即使处于日期边界也不列候选。
- [Google Research Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-11T16%3A00%3A00Z&published-max=2023-02-12T16%3A00%3A00Z&max-results=50) `totalResults=0`，无下一页。独立 Archive Availability 查询分别只获得 [Google Pubs 02-06](https://web.archive.org/web/20230206211302/https://research.google/pubs/) 与 [DeepMind Blog 02-16](https://web.archive.org/web/20230216145333/https://www.deepmind.com/blog)。前者是可见年级而非公开日，后者不是同期；两者不替 Atom 外来源。
- [Meta Newsroom UTC 窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-11T16%3A00%3A00Z&before=2023-02-12T16%3A00%3A00Z&per_page=100&_fields=link%2Cdate_gmt%2Ctitle)返回空；[FAIR 02-12 09:00:42Z 原回放](https://web.archive.org/web/20230212090042/https://research.facebook.com/publications/)返回 200，首屏十条用 `data-utime` 解析，最邻本窗的标签为 02-08 与 02-27（其余有晚于快照的卷会，不能视作首公开）。动态后续分页不可由第一页推断；检索另出现的 [FAIR 具名旧题录](https://ai.meta.com/research/publications/emergence-of-maps-in-the-memories-of-blind-navigation-agents/) 原机构页标 02-01，只作日期分层排除，不查窗外方法。
- Anthropic Research 最近取回提示为 [03-09](https://web.archive.org/web/20230309171557/https://www.anthropic.com/research)，[具名 Claude](https://www.anthropic.com/news/introducing-claude) 的 03-14 日期是窗外，属原发边界补证。必要同期目录仍缺；机构主题检索未取得能归窗候选，不拿搜索空代替原源。
- [Seed 2023 年官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) 独立实取四种 `article_type=1,2,3,4`，均 `total=0/has_more=false`；只闭当前回填入口。GLM-130B 与 ERNIE 默认分支的当窗原 API 均 403 限额，不绕、不按空项推零；其官方历史项目存在但需同期可读目录。[MiniMax](https://ir.minimax.io/corporate-information/company-profile)窗前已成立、[DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder)及[Kimi 的现网页](https://www.kimi.com/en/help/new-user-guide/overview)晚，不能由其中某一现存入口或队列数推当年完整研究时间表。各自需同期官方目录/具名原件。
- [Qwen 所属通义公开路线](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)为 2023-04-11，开放 Qwen 模型也晚；[MiMo 首代披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)为 2025-04。只关闭各指定路线，不代表集团其它 AI 研究。
