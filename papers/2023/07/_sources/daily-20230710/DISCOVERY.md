# 2023-07-10 Daily 当窗来源与停止位置

北京 2023-07-09，UTC `[2023-07-08T16:00:00Z, 2023-07-09T16:00:00Z)`；对应[日报](../../10/README.md)。

## 公告与登记

[当窗精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230708160000&to=20230709155959&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&limit=220) 返回 73 条、3 种归档 digest（44/15/14），首 `20230708160052`，末 `20230709155847`，未超过页长。实际回放[最早](https://web.archive.org/web/20230708160052id_/https://arxiv.org/list/cs/new)、[第二种](https://web.archive.org/web/20230708162011id_/https://arxiv.org/list/cs/new)、[第三种](https://web.archive.org/web/20230708172214id_/https://arxiv.org/list/cs/new)及[最晚](https://web.archive.org/web/20230709155847id_/https://arxiv.org/list/cs/new)均写 Fri 7 Jul 23。按榜单条目逐组解析 ID；New 260、Cross 36、Replace 188，各组有序 ID 的 SHA-256 前 16 位相同：`dbfad424c9a5d2a4 / 53d79bdfe326f313 / 8923d294c8202079`。只确认相同公开事件，不重跑 Fri 公告的题摘与版本差。[DataCite 注册查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-07-08T16%3A00%3A00.000Z+TO+2023-07-09T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1)总量 0，不能代替 Replace 公告或工程发布。

## 发布与机构边界

- [Ollama v0.0.1 原发布](https://github.com/ollama/ollama/releases/tag/v0.0.1)的 `relative-time` 字段为 `2023-07-08T17:25:48Z`，即北京 07-09 01:25:48。 [原版附件](https://github.com/ollama/ollama/releases/expanded_assets/v0.0.1)两个 darwin-arm64 工件加两份源码 archive；版本文档列其他平台路径，但附件不支持推断都有预编译发布。 [路由原码](https://github.com/ollama/ollama/blob/v0.0.1/server/routes.go#L39-L112)与 [README](https://github.com/ollama/ollama/blob/v0.0.1/README.md#api-reference)说明同一 Go HTTP 服务既持有模型工件的获取入口，又把模型生成回调流式返回。原函数每次 `llama.New`，请求结束 `Free`；不外推常驻调度、连续批或 GPU/平台性能。
- [OpenAI RSS](https://openai.com/news/rss.xml)实解析 1,481 项，按 `pubDate` 筛本窗零项。旧 Research 当窗精确 CDX 正常空，只证明这个归档查询没有回放。
- [Google Research 7 月](https://research.google/blog/2023/07/)月页可见 07-07 与 07-10 为相邻日期，缺旧出版目录的日级证明。Anthropic Research 当窗 CDX 正常空，旧 News、Google Pubs、旧 DeepMind Publications 与 FAIR/Meta Publications 的查询均未取得有效 JSON；不把 TLS 失败当空档或无发布。
- Qwen 首页、DeepSeek 旧根、Kimi 平台博客、Z.ai Research、ERNIE 中文技术博客、MiniMax 英文博客首次并发 CDX 为 TLS 失败；当窗完全相同起止与 60 条上限，按原键顺序复取均为有效 JSON 空列表。只能说明精确键未存 HTTP 200 回放；可用同期原始目录或授权作者具名发布来恢复。
- [Seed 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)和[博客目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=20&page_token=0&order_desc=true)分别以 `x-tt-locale: US` 完读。论文 11 条无下一页，按北京 `PublishDate` 最近两侧为 ID 15（06-13）及 ID 29（08-28）；博客 0 条。相同请求下 CN 参数两类均返回 0，不证明无本国语言记录。只关闭可读取的当前回填切片，不把它当成历史目录。

## 当窗补取机构原件

- Anthropic 旧 News、旧 DeepMind Publications 的同窗 CDX 改顺序复取后为有效空。Google 的 [07-09 00:16:19Z 确切页面](https://web.archive.org/web/20230709001619id_/https://research.google/pubs/)和其[00:16:20Z 的原始 JSON](https://web.archive.org/web/20230709001620id_/https://research.google/static/data/publications-243d17e80d1366dfe061cf6ffd7d91f7df05ae13fae06f8f3301ba4b157ecbb0.json)均实取，分别解 gzip。JSON 15,017 个唯一 `pk`，295 条 `year=2023`，无统一日字段。指定旧 URL [07-07 版本](https://web.archive.org/web/20230707014927id_/https://research.google/static/data/publications-243d17e80d1366dfe061cf6ffd7d91f7df05ae13fae06f8f3301ba4b157ecbb0.json)实际正文同 SHA-256 前 16 位 `243d17e80d1366df`，无必要把这批相同目录重当当天队列。需日级目录或精确制品才能重开。
- 旧 FAIR `research.facebook.com/` 精确 CDX 为三条：[22:13:52Z](https://web.archive.org/web/20230708221352id_/https://research.facebook.com/)、[03:12:41Z](https://web.archive.org/web/20230709031241id_/https://research.facebook.com/)、[06:29:50Z](https://web.archive.org/web/20230709062950id_/https://research.facebook.com/)。全部实际回放，出版/博客入口按原 URL 有序去重 13，SHA-256 前 12 位 `91a7ac669bf1`。另 [Meta AI Research](https://web.archive.org/web/20230708225822id_/https://ai.facebook.com/research/)一份当窗可读，精选如 [NLLB](https://arxiv.org/abs/2207.04672)及 [LLaMA](https://arxiv.org/abs/2302.13971)可回溯到早稿，无按日可枚举出版记录。现 Publications 精确键有效空，不能说明机构当日无发布。
- [ChatGLM2 主支查询](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-07-08&until=2023-07-10)现可读的唯一记录 `7610833` 为北京 07-08 10:31:56，只改联系方式，早于本窗。 [ERNIE develop 日期切片](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-07-08&until=2023-07-10)无可见提交，限已查分支；不拿现代版本列表否定 2023 年真实技术发布。
