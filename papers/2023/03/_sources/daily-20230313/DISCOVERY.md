# 2023-03-13 Daily：发现与首批准入校准

- 作者负责范围：仅报告 `2023-03-13`，来源窗北京时间 `2023-03-12`，UTC `[2023-03-11 16:00, 2023-03-12 16:00)`。核查于 `2026-12-26 09:16–09:20 +08:00`。首批准入提案：**0 项**，不是全站零发布断言；以下样本及来源边界待非作者校准。不处理暂停的腾讯混元、Weekly 或 Catchup。

## arXiv：无本窗例行批次

- [本窗 `/list/cs/new` CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230311160000&to=20230312155959&output=json&filter=statuscode:200&fl=timestamp,length&limit=12) HTTP 200，取首 12 条仅选回放，不作为穷尽查询。最早返回 `20230311161556`，[原榜](https://web.archive.org/web/20230311161556id_/https://arxiv.org/list/cs/new)页头 `announced Fri, 10 Mar 23`，分段标题均是 Fri 10 Mar（New/Cross-lists/Replacements）；本窗未把旧榜的宽列表打开成筛选队列。
- [后边界最近捕获](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Fnew&timestamp=20230312155959)给出 `20230312160538`（北京次日 00:05），[实取原榜](https://web.archive.org/web/20230312160538id_/https://arxiv.org/list/cs/new)与首份正文 SHA-256 同为 `70d3898aec67edbae05bd3eb3229bc26d1191ee40fbb5aab2a5769eba6275776`。[后一批原榜](https://web.archive.org/web/20230313010349id_/https://arxiv.org/list/cs/new)仅核公告头 `announced Mon, 13 Mar 23`，不读取该榜论文；首末分别是窗口所见的旧榜与窗外新榜。额外按小时收窄 CDX 发生 TLS 错误，使用可用性 API 定点定位而非把错误当空档。
- [历史官方规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L1-L45)无美东周五、周六例行公告，2023-03-12 美东切为 EDT。窗口对应美东周六 11:00 EST 至周日 12:00 EDT（不含终点）；下一例行公告周日 20:00 EDT 即北京 03-13 08:00。不是逐篇实际公告时刻。[DataCite UTC 有界查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-11T16%3A00%3A00Z+TO+2023-03-12T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)实际 HTTP 200，`total=0,totalPages=0,page=1,data=[]`，无下一页。它只补查 v1 DOI 登记，不证明撤回、替换或别处首公开不存在。非例行窗口内若出现具名异动，以有日期官方公告或精确版本公开证据定点重开。

## 机构与补检样本：提议排除

主题限 LLM/多模态架构、训练与适配、推理 kernel 与系统、检索/Agent 与评价，只按首公开事件；不做领域应用、宽题录逐条阅读或安全敏感内容处理。

| 样本 / 来源层 | 实际核查 | 排除原因与边界 |
| --- | --- | --- |
| 官方转载原榜：New/Cross/Replace 分段 | 窗内原榜和边界回放各一份，头及 SHA 一致；窗外下一榜仅头 | 整个旧榜是 03-10 公告，3 个分段均是日期排除，不逐论文复判或将抓取日当发布。无发现落窗的重要修订信号；不能用 DataCite 排除 replacements。 |
| OpenAI 多模态：GPT-4；Anthropic 助手：Claude | [GPT-4 官方发布](https://openai.com/index/gpt-4-research/)署 03-14；[Claude 官方发布](https://www.anthropic.com/news/introducing-claude)署 03-14，两者均为 03-12 窗外。已读取 [OpenAI Research 重放](https://web.archive.org/web/20230314085744id_/https://openai.com/research) 与 [Anthropic Research 重放](https://web.archive.org/web/20230315041757id_/https://www.anthropic.com/research) | 日期排除，无需逐项读技术报告；目标日目录快照不足，不用邻日目录等同完整覆盖。 |
| 表外补检，训练适配：Stanford Alpaca | [作者首发页](https://crfm.stanford.edu/2023/03/13/alpaca.html)署 2023-03-13 | 日期排除，范围相关不等于本窗；只核署日，不将帖子路径或后来讨论当本日证据。 |
| 智谱 GLM 实现、百度 ERNIE 工件 | [ChatGLM-6B 主支提交有界查询](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?until=2023-03-12T15%3A59%3A59Z&per_page=1) 和 [ERNIE 查询](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-11T16%3A00%3A00Z&until=2023-03-12T15%3A59%3A59Z&per_page=100) 都是 HTTP 200 `[]` | 只关闭具名仓的查询线索，commit graph 不等公开发布时间或研究目录。 |
| Meta 公共新闻 vs. FAIR 论文；Seed 当前年档 | [Meta Newsroom UTC 查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-11T16:00:00&before=2023-03-12T15:59:59&per_page=100&_fields=link,date_gmt,title) HTTP 200 `[]`；[Seed 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)同形 `article_type=1,2,3,4` 四次成功 `total=0,has_more=false` | 路线结果零而非全源无命中；前者不是 FAIR 索引，后者按当前回填范围提供，不证明全部历史条目。 |

## 原始入口恢复的停止位置

- OpenAI [官方 RSS](https://openai.com/news/rss.xml)解析全部 1,492 项，`pubDate` 最早 2015-12-11 UTC、最晚 2026-12-23 UTC，精确 UTC 半开窗 0；Research [近邻原件](https://web.archive.org/web/20230314085744id_/https://openai.com/research)仅可见专题卡，不是同日目录。Anthropic [近邻原件](https://web.archive.org/web/20230315041757id_/https://www.anthropic.com/research)实际取回 Research 页面而非窗内带发布日期的完整题录；只结合具名原文限定。
- Google 两路分开：[DeepMind 当窗 Blog 原件](https://web.archive.org/web/20230312053803id_/https://www.deepmind.com/blog)北京时间 13:38 可读，置顶/可见首组日期停在 2022 年 12 月，不等于查到同期全量底层论文。[Google Pubs 边界原件](https://web.archive.org/web/20230312194614id_/https://research.google/pubs/)于北京时间 03-13 03:46 回放，HTML 壳指定 [`publications-61ae…` 索引载荷](https://web.archive.org/web/20230312194614id_/https://research.google/static/data/publications-61ae2f37b8f242b0aab95efbc1de0b178a9ca1143cc6db3cee6091a6f4873f5b.json)，实际 HTTP 404；旧研究 Blog 时间 feed 亦 404，旧月页重定向现行主页，不算历史索引。Meta [近邻 FAIR Research](https://web.archive.org/web/20230314135625id_/https://ai.facebook.com/research/)与当窗 Newsroom 不可互相代替。
- [Qwen 官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)日期 2023-04-11；[Moonshot 发行人披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)注明公司 2023 年 4 月成立；[MiMo 项目](https://github.com/XiaomiMiMo/MiMo)和[组织元数据](https://api.github.com/orgs/XiaomiMiMo)定位至 2025 年项目路线。前两者不推广到各作者/母公司的无关研究，后者不排除小米其他研究。[DeepSeek 官方组织元数据](https://api.github.com/orgs/deepseek-ai)创建 `2023-10-18T09:17:52Z`，不用于证明公司成立日或更早资料不存在。
- [Z.ai Research](https://www.zhipuai.cn/zh/research)现页成功，最接近本窗的该精确 URL 存档检索只返回 2026 年捕获；[ERNIE Blog](https://ernie.baidu.com/blog/zh/)的最近捕获只返回 2025 年。[MiniMax 英文](https://www.minimax.io/blog)和[中文](https://www.minimaxi.com/blog)实取现行页，中文精确地址存档最近结果为 2026 年，GitHub 组织 `created_at` 为 2025 年；都不是 2023-03-12 公开题录。这些入口与当窗仓库、公开报道的具名时间核查不能相互替代。补检用主题+官方域+日期仅返回现行入口或窗外明确具名页，不给覆盖保证；无触发其他按需来源的本窗事件。

终审核查指出 DeepSeek 组织创建证据不能关闭官网。补查 [Wayback 最近捕获](https://archive.org/wayback/available?url=www.deepseek.com%2F&timestamp=20230312)，实际最近为 2023-02-01 UTC，HTTP 200 [正文](https://web.archive.org/web/20230201222427id_/http://deepseek.com/)只是一段要求 JS/Cookies 的中间页，无 Research 目录，不继续重放脚本。该源精确范围改为受阻，并在报告 §5 单列重开条件。

原始回放和 API 响应暂存 `/tmp/asd-march13-writer/`；本文链接、公开字段和分段范围为持久重查入口。首批独立准入已交 Schrodinger；最终声明只由其实际整日报告复核决定。
