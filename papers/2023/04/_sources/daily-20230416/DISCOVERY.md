# 2023-04-16 Daily：04-15 北京时间的来源与核查停点

检查于 2026-12-25T09:35:39+08:00，使用单日加载的 V3 入口、日期和 ROADMAP 主题。窗为 `2023-04-14T16:00:00Z` 至 `2023-04-15T16:00:00Z`（右开）。纽约当时为 EDT。

## 公告日证据

- [同期 2023 年规则](https://github.com/arXiv/arxiv-docs/blob/5bf2461bdc0a40e007fff29302c1ff39d52e36d5/source/help/availability.md)和[含 2023 实际延期的归档规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)均为周日到周四纽约 20:00，周五周六无常规公告，延期表无本窗口；最近前后时隙分别为北京 04-14 08:00 和 04-17 08:00。这是排程，不是论文身份依据。
- 共享 [CDX 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230415&to=20230415&output=json&filter=statuscode:200)给出真实捕获时间 `20230415013237`。[原始官方榜重放](https://web.archive.org/web/20230415013237id_/https://arxiv.org/list/cs/new)实得 [gzip 原件](20230415.arxiv.20230415013237.html.gz)，三个标题均为 `Fri, 14 Apr 23`，页首和页尾写 1–496。整页是 04-14 批次，绝不对这 496 条进行本窗审阅或冒计重发。
- [DataCite 批查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-04-14T16%3A00%3A00Z%20TO%202023-04-15T16%3A00%3A00Z%5D&page%5Bsize%5D=300)共享快照 1 页、total 0；只作登记旁证。日历与实际页面日期共同限定官方常规榜，不能证明任何站外正文日期或互联网完整覆盖。

## 机构入口

- OpenAI 官方 [News RSS](https://openai.com/news/rss.xml) XML 1492 项，按原始 `pubDate` 转 BJT 后该窗口 0；Google 官方 [Blog Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-14T16:00:00Z&published-max=2023-04-15T16:00:00Z&max-results=50) `totalResults=0`，两者只证发布流切片。未由当天没有候选取消任何已触发的表外来源；限域检索未发现相关新会议批次或明确机制 release 触发信号。
- 对 OpenAI Research、Anthropic Research/News、Google Publications、DeepMind Research/Blog、Meta Research/旧 Publications、Qwen 博客、DeepSeek、Kimi、智谱、Seed、文心与 MiniMax 中英文入口各做精确 CDX。参数：`from=20230414160000`、`to=20230415155959`、`output=json`、`fl=timestamp,original`、`filter=statuscode:200`、`limit=12`。实际 URL 分组见日报 §2。除 MiniMax 两路 TLS connect error 外，各所列查询 200 且数组为空。此处不是机构零发布证据。
- 补检只用目标日期、模型/训练/推理/多模态/Agent 概念与对应官方域名，不用当年通讯：`"April 15, 2023" "large language model" architecture after:2023-04-14 before:2023-04-17` 限 GitHub / Anthropic / DeepMind / Meta，`"2023年4月15日" 技术 大模型 训练 文心 MiniMax DeepSeek 字节 Seed` 限百度/中文 MiniMax/Seed，`"April 15, 2023" "research" "language model"` 同范围补 OpenAI/Google/阿里/智谱。未恢复可归属当窗的原始技术正文；百度百科搜索结果不是原始证据。
- 智谱 [主仓 UTC 限定查询](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-14T16%3A00%3A00Z&until=2023-04-15T15%3A59%3A59Z&per_page=100)仅两条；commit API 403 后读官方项目 [c34ad40 补丁](https://github.com/zai-org/ChatGLM-6B/commit/c34ad400929ffed96599054b11527343e634993d.patch)、[e182e13 补丁](https://github.com/zai-org/ChatGLM-6B/commit/e182e13cf51474b5f5a445a5f024a144a941d701.patch)。均只改 `ptuning/README.md`。前者加本地基座模型路径文字；后者只改列表 Markdown、同义措辞和可选量化注释，旧/新 checkpoint 及 config 示例此前已存在，未改变实现、checkpoint 协议或量化算法。日期字段是提交事实，不拿来宣布首公开。两次百度 ERNIE 项目 GitHub API（默认与 develop）403，不写成空列表。
- 按独立复核意见，另实取 [Seed 官方 2023 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)。`x-tt-locale: US/CN`；`article_type=1` 论文、`2` 博文。顺序 US 论文、CN 论文、US 博文、CN 博文，四路 `total` 与实际数组分别 11/0/0/0，皆 `has_more=false` 且 `next_page_token=""`。11 项的 `ArticleMeta.PublishDate` 为毫秒 epoch，全部转换到 `Asia/Shanghai`：02-20、05-25、06-13、08-28、09-09、10-20、11-18、11-27、11-29、12-04、12-12，均不在 04-15。无 locale 或用 `language=en` 的零结果不代英文目录。这是已核的现行可筛目录，不证明 2023 年所有潜在技术发布。

交接：作者无纳入项、无 Books 改动。要求独立复核者检查 1) 捕获日与公告批次差异；2) 两份官方 README 补丁是否遗漏兼容性实质变化；3) 原始入口不可得是否已在 §5 排除为本窗证据，不能代替覆盖结论。不签整日。
