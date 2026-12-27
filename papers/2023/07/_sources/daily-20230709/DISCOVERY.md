# 2023-07-09 Daily 当窗来源与停止位置

北京时间 2023-07-08，UTC `[2023-07-07T16:00:00Z,2023-07-08T16:00:00Z)`；对应[日报](../../09/README.md)。

## 公告与登记

[精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230707160000&to=20230708155959&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&limit=220)返回 27 条、三种归档 digest，首 `20230708030055`、末 `20230708153743`；没有超出页长。实际重放[03:00:55Z](https://web.archive.org/web/20230708030055id_/https://arxiv.org/list/cs/new)、[04:27:57Z](https://web.archive.org/web/20230708042757id_/https://arxiv.org/list/cs/new)、[04:34:13Z](https://web.archive.org/web/20230708043413id_/https://arxiv.org/list/cs/new) 与[最末回放](https://web.archive.org/web/20230708153743id_/https://arxiv.org/list/cs/new)。均为 Fri 7 Jul 23，New 260、Cross 36、Replace 188；按 `dt/itemN` 对 ID、组内顺序和 SHA-256 前 16 位 `dbfad424c9a5d2a4` / `53d79bdfe326f313` / `8923d294c8202079` 一致。只比较公开榜身份，不重跑上一公告的题摘或版差。

[DataCite 最小查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-07-07T16%3A00%3A00.000Z+TO+2023-07-08T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1) 为 0。登记不覆盖 Replace，判断以公告实际原件为据，不靠周末推断或 Catchup。

## 发布日期与机构边界

- [PyPI 单版 JSON](https://pypi.org/pypi/chatglm-cpp/0.2.0/json)仅见 `chatglm-cpp-0.2.0.tar.gz`，2,502,582 字节、`upload_time_iso_8601=2023-07-08T04:34:37.436295Z`。版本历史当前可枚举从 0.2.0 到后续版本；0.1.0/0.1.2 的 JSON 均 404，不能证明已删除版本从未有过。07-02 的作者 [PR #11](https://github.com/li-plus/chatglm.cpp/pull/11)明确已有格式更新与 ChatGLM2 对接。GitHub Release API 查询失败不冒充空制品；PyPI 自带的分发时刻独立足够裁定此发布事件。
- Ollama [发布原件](https://github.com/ollama/ollama/releases/tag/v0.0.1) 的 HTML `relative-time datetime=2023-07-08T17:25:48Z` 归下一窗，不将原站 08 Jul 显示直接照搬到北京时间。次窗只核这个确版 Go server 与 llama.cpp/客户端接口，不倒用当前功能。
- CDX 当窗精确键 60 行上限。Anthropic Research、Google Publications、Qwen、DeepSeek、Moonshot、Z.ai、百度、MiniMax 英文键有效 JSON 空；OpenAI Research、Anthropic News、旧 DeepMind Publications、FAIR Research 与新 Meta Publications 一次并发、一次顺序复取均遇 TLS，无有效 JSON。需用可复演同期官方目录或具名发布补证，不能用网络异常证明没有研究。
- [OpenAI 官方 RSS](https://openai.com/news/rss.xml)实解析 1,481 条，按 `pubDate` 筛 UTC 半开区间无条目。结果只覆盖现有 feed，不替代失效的旧 Research 档。
- 带 `x-tt-locale: US` 的 [Seed 2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实取 11 条、`has_more=false`、空 token。将 `ArticleMeta.PublishDate` 的 UTC 毫秒换为北京日期，目标窗两侧最近的是 ID 15（06-13）和 ID 29（08-28）。[同口径技术博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=20&page_token=0&order_desc=true)总量为零、无下一页。两者是当前回填目录，不证明同期历史完整；取得同期分组或具名可定日原件才重开。

## 独立回执指出的具名核查

- [独立回执](INDEPENDENT_REVIEW.md#公告与覆盖边界)实复 OpenAI Research 两键、旧 Anthropic News 与三类旧/现 DeepMind Research 键，均返回有效空 JSON；Anthropic 2024-01-17 快照的 58 个日期以 06-29、07-11 夹窗，仅覆盖可见目录。arXiv 同窗 12 个登记专类的精确键也为有效空，不代综合公告回放。
- 实复 Meta Research 的[前三个可读中间快照](https://web.archive.org/web/20230707231817id_/https://research.facebook.com/)（另 [02:34:24Z](https://web.archive.org/web/20230708023424id_/https://research.facebook.com/)和 [04:58:09Z](https://web.archive.org/web/20230708045809id_/https://research.facebook.com/)），及[末个](https://web.archive.org/web/20230708073440id_/https://research.facebook.com/)。四份页面字节不同，但去重出版/博客链接的有序列表均 13 个、SHA-256 前 12 位 `91a7ac669bf1`。相关出版卡可回到较早的 [pose-guided view synthesis](https://arxiv.org/abs/2303.17598)、[straight-flow point clouds](https://arxiv.org/abs/2212.01747)及 [ConcurrentQA](https://arxiv.org/abs/2203.11027)作者稿；未见新版本发布信号。首页有相关卡不等当天公开，且不能补具日出版目录缺口。
- [ChatGLM2 主支历史切片](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-07-07&until=2023-07-09)的三条中，唯一在窗提交 [`7610833`](https://github.com/zai-org/ChatGLM2-6B/commit/7610833fb0fdd1ea355324a1d309d00ebb96bf95.patch)是北京时间 07-08 10:31:56，只换 README 的商用许可联系地址，许可条款、模型、代码均未变。两条 07-07 北京日期提交在窗外。[官方更新年表](https://github.com/zai-org/ChatGLM2-6B#news)具名事件为 07-04 微调脚本、07-25 CodeGeeX2；git 日期不证明首次发布。
- [ERNIE develop 历史切片](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-07-07&until=2023-07-09)当前网页无提交，API 返回 403。[官方可见发行](https://github.com/PaddlePaddle/ERNIE/releases/tag/ernie-4.5)实际 `datetime=2025-06-30T01:15:24Z`，不证明当窗技术公告为空。只在恢复当期技术公告/作者工件时重开，不追绕 API 限制。
