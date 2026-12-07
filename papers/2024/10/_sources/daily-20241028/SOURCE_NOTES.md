# 2024-10-28 原件和公开日期记录

北京时间窗口 2024-10-27；UTC `[2024-10-26T16:00:00Z,2024-10-27T16:00:00Z)`。

## arXiv 周末原件

- [本窗原页](https://web.archive.org/web/20241027060712id_/https://arxiv.org/list/cs/new) 10-27T06:07:12Z 实际回出 `Friday, 25 October 2024`，411 New、52 Cross、279 Replacement。大小 2,191,277 bytes，原 SHA-256 `e180b7fa0e3f7b2ac38e483e2be6fbc9dad87cfe6c659fd522dfd939ecf46894`。这 742 条是前期列表，未作为本窗候选重扫。
- [同窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20241026160000&to=20241027155959&output=json&filter=statuscode%3A200) 192 条，首 `20241026165038`，尾 `20241027154512`，全为 `6CVR7JNKNFY2PRZEDMTCOOJYG4HZH4VO`。两个边缘回放 TLS EOF；同角色中部原档可读。近邻正常公告由[原日程](https://info.arxiv.org/help/availability.html)限定，按当时 EDT，星期日晚 20:00 是 10-28T00:00Z/北京时间 10-28 08:00，已超本窗。无周六美东公告，不把美国星期日误作北京时间星期日同窗。
- [DataCite 原注册检索](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-26T16%3A00%3A00Z+TO+2024-10-27T15%3A59%3A59.999Z%5D&page%5Bsize%5D=100&sort=name)首次读取超时，正常复核回原 JSON HTTP 200，253 bytes SHA-256 `c19078c6395a1f76e24e6b341f03d0f1093e1bb53ed83e26183b90f22fd2b894`，`total=0,totalPages=0`。这是查询的登记集合，无单独公告角色。
- [官方 OAI `set=cs`](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-10-27&until=2024-10-27&set=cs) HTTP 200，36 条，无翻页，每条元数据 datestamp 是 10-27，所见真实版本提交较早，最后一份提交至 10-02。示例 `2403.07223v4`、`2403.16953v2`、`2404.15213v3` 原版本日期不同；不把 OAI 回溯 metadata 作为新公开、修订或截尾遗漏。

## 机构件和代表性排除

- [GLM-4-Voice #32 GitHub API](https://api.github.com/repos/zai-org/GLM-4-Voice/pulls/32)列 `created_at=2024-10-27T11:23:03Z` 与 `merged_at=2024-10-28T09:32:32Z`。同期[完整 GH Archive](https://data.gharchive.org/2024-10-27-11.json.gz) 63,561,807 bytes，压缩 SHA-256 `69a9dadacaba342d7870ae7bd5df78cf1b275b3b2b6e1e0ffc250ab1bb4e829a`，事件 `43242359017 public:true action:opened` 时刻 11:23:05Z，head `b5530eeb57d03861aefbf0f66c490bc120816496`、base `149b49e9502b4b32955c8fdbde1e585be4ccafd3`。按[精确实现](https://github.com/zai-org/GLM-4-Voice/commit/b5530eeb57d03861aefbf0f66c490bc120816496.patch)可核两文件，代码只取 NF4 且强制 GPU 0，未见 8-bit 和开关。两时钟均落窗。下一日 merge `88c5c5236829d64a8e311260063fe9900e576838`。实际逆改提交 `e4fb10a` Git 作者时钟 10-28 19:30:50+08。维护者另写 `053118d4f45d…` 的 CLI 代码对象是 10-29 00:00:27+08，不能作为本窗功能或运行测试。
- [GLM-4-Voice #33](https://api.github.com/repos/zai-org/GLM-4-Voice/pulls/33)10-27T14:18:04Z 开，改 README 公开模型名称，不改模型/执行机制，次日关闭且未合入；[#3](https://api.github.com/repos/zai-org/GLM-4-Voice/pulls/3)10-25T07:38:50Z 开、10-28 合入，职责是表达修正。当天 [CogVideo #432](https://api.github.com/repos/zai-org/CogVideo/pulls/432)查询可见的是 10-18T17:13:47Z 开、10-28T06:09:07Z 合入；[完整 patch](https://github.com/zai-org/CogVideo/pull/432.patch)只改三份语言 README 的链接和项目列示。GLM-4 通用仓有后窗 4.46 兼容名称，当前查询时间字段晚于本窗。Voice 既有 model/tokenizer/decoder 现存作者仓历史末次 10-25；本窗记录新增 contributor 提案的独立角色。
- OpenAI RSS 及 API 10-17→10-30。Anthropic 可读 API 段最后 2024 项 10-22、具名 Analysis author 10-24，原报告已按实际角色收录；桌面应用探针 `/news/claude-for-desktop` 404，不据此作排除。Google 研究目录第 3 页含 10-18→11-22；Blog 第 8 页现仅显示月，资料 [音乐工具](https://deepmind.google/blog/new-generative-ai-tools-open-the-doors-of-music-creation/)原作者日期 10-23，[语音/多说话人](https://deepmind.google/blog/pushing-the-frontiers-of-audio-generation/)作者页 10-30，均分窗。Vertex 10-22→10-28，Gemini 10-03→10-31。Meta 技术索引第 10 页见 10-24 量化，11 页可见 11-08 后，先前量化权重门禁仍不访问。
- Qwen 原博客第 5 页夹 09-19→11-12；DeepSeek 接口日志夹 09-05→12-10；Moonshot 日志夹 09-30→11-04。只表实际可读目录的阴性。
- Seed API 两组每组 0、20、40，type 1 total=52 但三份无正文，type 2 total=43 且仅首页实际带两已定窗外对象（北京时间 10-11、12-12）。本窗范围正证未见，目录历史保留。ERNIE 官仓 tag `ernie-4.5` 显示 2025-06-30，现存 releases/分支不能覆盖 2024 同日写作，网页上述日戳多为后续。MiniMax 中英分页实回无文章壳和现代博客，GitHub/Agent 的可见段没有本日同期历史，保留限制。MiMo 官方作者 2025 对应系列晚于本窗。腾讯混元和旧论坛已停身份没有任何新访问。

## 非作者定点补检

- [Seed 2024 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)的 US 语言段可读 19/18/10，最后结束，但仅 47/52。博客类 2/0 为末页。夹界出现 AutoKaggle，精确 [Seed 作者目录](https://seed.bytedance.com/en/public_papers/autokaggle-a-multi-agent-framework-for-autonomous-data-science-competitions)写 10-27，并链接同一 arXiv；[精确 v1](https://arxiv.org/abs/2410.20424v1)中提交为 10-27T12:44:25Z，而同 DOI 的 [arxiv.content 首登记](https://api.datacite.org/dois/10.48550/arXiv.2410.20424)为 10-29T03:14:17Z。该作者目录未显示独立可读的同期原始技术稿，GitHub API 回 403 后停止。只保目标窗的归属限制与 10-29 公告恢复线索。
- [MiniMax 中文 API 第 9 页](https://www.minimaxi.com/api/news?page=9&locale=zh)同两边真实分页实得 6/5/0，p9 已末，最早 2024-10-23T09:11:47.380Z；[英文第 9 页](https://www.minimax.io/api/news?page=9&locale=en)同为 6/5/0，最早 2025-02-09T16:00:00Z。保留第 8–10 页停点与数据来源边界。
