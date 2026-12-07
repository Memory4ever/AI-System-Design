# 2024-10-17 日报来源范围

本次仅用北京时间 2024-10-16，即 UTC 10-15 16:00 至 10-16 16:00（不含末端）。[返回日报](../../17/README.md)。

## 历史 arXiv 公告及独立记录

- [arXiv 公告时刻](https://info.arxiv.org/help/availability.html#announcement-schedule)的周二美东 20:00 为本窗周三北京时间 08:00。逐条核 [官方 cs 月榜 4750](https://arxiv.org/list/cs/2024-10?skip=4750&show=250) 至 [6000](https://arxiv.org/list/cs/2024-10?skip=6000&show=250)。只以所含日期段作停止位置。中间 5250/5500/5750 顺序分别为 2410.10653–11185、11186–11682、11683–12193。月榜不重建原日公告的身份标签。
- 历史原榜核 [cs 的 CDX 10-16～17](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20241016&to=20241017&output=json&filter=statuscode%3A200) 及 cs.AI/CL/LG/CV/DC/AR/RO、stat.ML 同窗，9 项均返回 HTTP 200 空结果。cs Availability 核 UTC 08:15、11:30、14:30、15:45、18:45、22:30，8 个分类核 13:00 UTC。返回邻期包括 cs 10-20 16:00:56Z、部分分类 10-07／09，未获得本窗原名单。保留 23 条真实回执。未重试现期已受限的 Atom。
- [官方 OAI arXivRaw，cs 日期 2024-10-16](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-10-16&until=2024-10-16&set=cs) 实取 508 条，响应无续页 token。它按当前 datestamp 截面返回，能交叉确认存在或版本关系，无法复原历史更新后移出的记录或 New / Cross / Replacement 角色。
- [DataCite 注册双页](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-15T16%3A00%3A00Z+TO+2024-10-16T15%3A59%3A59Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1&sort=doi) 1000 + 21 个唯一 DOI，ID 2410.10822–11842，注册 UTC 02–03Z。时间语义单独核 deposit 的 v1 Updated 及可读精确原文。初筛按主题定位 201 个首版，目标题摘后定点发 121 个精确原件请求。多数仅需当窗 v1 的首版角色，另查 Liger、Mini-Omni2、LAPA 可能的旧公开边界。该结果不等全日公告数。
- 旧版本以 [DataCite 更新日期](https://api.datacite.org/dois?client-id=arxiv.content&query=dates.date%3A%222024-10-16%22) 加两个 00Z、01Z 时间短语独立取全页，原组 1260 / 1297 / 406 条，合并 2911 个 DOI。逐条只取真实 BJT 当窗且包含 Updated v≥2 的 603 个版本对象，其中主题命中 129；针对 85 个有贡献线索或提及重要版本的家族展开前后版，实际 169 个原件请求。不凭原榜缺失把整池当待审全文。重要差额与分层排除在[论文附记](PAPER_NOTES.md)。

## 独立复核的 arXiv 日期证据

对较早提交的 13 个采用 v1，仅按理论公告下界与 findable DOI 的上界可能跨日。独立取各精确版本的官方 PDF，实际 HTTP 200，PDF 首页同时核 exact ID 与早期作者提交日期。下表的 `Last-Modified` 是该精确原件的服务器表示时间，和 arXiv 一方 DataCite 的 v1 `Updated`、首个 `registered` 形成同一发行批的日期证据。它们不等同于公告时分或全球首公开。PDF 边栏日期按 [arXiv 官方标记规则](https://info.arxiv.org/help/arxiv_identifier.html)只表示提交，不能覆盖出件日期。6 个仍可见于现 OAI 10-16 截面且仅有 v1 的身份为 .10846、.10849、.10854、.10858、.10894、.10912。其余 7 个不以 OAI 当前未列为反证。

| 精确官方 PDF | v1 Submitted（UTC） | v1 Updated（UTC） | PDF Last-Modified（UTC） | findable 登记（UTC） | 已读字节／SHA256 开头 |
| --- | --- | --- | --- | --- | --- |
| [2410.10846v1](https://arxiv.org/pdf/2410.10846v1) | 2024-10-01T16:10:21Z | 2024-10-16T00:00:50Z | 2024-10-16T00:01:24Z | 2024-10-16T02:05:52Z | 3,767,419／`71d2f532cd634f57` |
| [2410.10849v1](https://arxiv.org/pdf/2410.10849v1) | 2024-10-06T04:33:06Z | 2024-10-16T00:00:56Z | 2024-10-16T00:01:01Z | 2024-10-16T02:06:02Z | 297,261／`b7860f59dd20eb65` |
| [2410.10854v1](https://arxiv.org/pdf/2410.10854v1) | 2024-10-06T19:04:24Z | 2024-10-16T00:01:04Z | 2024-10-16T00:01:16Z | 2024-10-16T02:06:18Z | 965,880／`f911d96429b87035` |
| [2410.10855v1](https://arxiv.org/pdf/2410.10855v1) | 2024-10-06T20:13:11Z | 2024-10-16T00:01:05Z | 2024-10-16T00:01:14Z | 2024-10-16T02:06:20Z | 3,295,047／`2c93040458685016` |
| [2410.10858v1](https://arxiv.org/pdf/2410.10858v1) | 2024-10-07T06:37:25Z | 2024-10-16T00:01:10Z | 2024-10-16T00:01:22Z | 2024-10-16T02:06:28Z | 633,481／`aaf6d37a0c98729f` |
| [2410.10870v1](https://arxiv.org/pdf/2410.10870v1) | 2024-10-08T13:41:08Z | 2024-10-16T00:01:35Z | 2024-10-16T00:01:44Z | 2024-10-16T02:07:26Z | 558,408／`34d81927d73ac4e3` |
| [2410.10872v1](https://arxiv.org/pdf/2410.10872v1) | 2024-10-08T20:54:40Z | 2024-10-16T00:01:38Z | 2024-10-16T00:01:45Z | 2024-10-16T02:07:32Z | 826,178／`58aefcd1634deb429` |
| [2410.10877v1](https://arxiv.org/pdf/2410.10877v1) | 2024-10-09T10:07:55Z | 2024-10-16T00:01:46Z | 2024-10-16T00:01:56Z | 2024-10-16T02:07:56Z | 1,982,492／`4264a88037ac994f` |
| [2410.10879v1](https://arxiv.org/pdf/2410.10879v1) | 2024-10-09T11:54:41Z | 2024-10-16T00:01:49Z | 2024-10-16T00:01:54Z | 2024-10-16T02:08:05Z | 643,163／`6bf73c3821bd147a` |
| [2410.10894v1](https://arxiv.org/pdf/2410.10894v1) | 2024-10-12T09:20:06Z | 2024-10-16T00:02:09Z | 2024-10-16T00:03:31Z | 2024-10-16T02:09:11Z | 18,840,054／`c077965f1a007fdf` |
| [2410.10912v1](https://arxiv.org/pdf/2410.10912v1) | 2024-10-14T03:35:11Z | 2024-10-16T00:02:41Z | 2024-10-16T00:02:56Z | 2024-10-16T02:10:12Z | 2,422,220／`51574d505901a0be` |
| [2410.10926v1](https://arxiv.org/pdf/2410.10926v1) | 2024-10-14T15:05:51Z | 2024-10-16T00:03:20Z | 2024-10-16T00:03:34Z | 2024-10-16T02:11:05Z | 1,384,871／`eb9a8b460f874c80` |
| [2410.10934v1](https://arxiv.org/pdf/2410.10934v1) | 2024-10-14T17:57:02Z | 2024-10-16T00:03:33Z | 2024-10-16T00:03:49Z | 2024-10-16T02:11:31Z | 5,521,871／`52810e160debf177` |

对于其余采用的 57 个原稿，按正常时钟、作者提交和 arXiv 的 first findable 注册，最早和最晚约束都在本窗。[.11059v1](https://arxiv.org/pdf/2410.11059v1) 单独适用该联证：10-14T20:08:40Z 提交，最早公开 10-16T00:00:00Z，findable 登记 10-16T02:19:50Z，原版 PDF Last-Modified 10-16T00:10:33Z。该 PDF 194,400 B，SHA256 `ece1d1458c42b146961d233c178d6858294f11c92be46354c297ae8bb953699e`。日后 v1 Updated 元数据现为 2025-01-22，无证据指向新版正文，另列不充作该初版的公告日。

11 个替换的精确版本 PDF HEAD 均 HTTP 200，`Last-Modified` 位于 10-16T00:05:59Z～01:14:48Z，与作者提交和版本级 `Updated` 同合于本窗。正文仍以精确前后版 HTML 的机制与结果对读，不把首次 DOI 登记当旧版本公开时间。另检查 10-15～17 的 arXiv 五个聚合／主要分类 RSS、三个原官方主机的 CDX 共 15 次，以及 10-16～22 的同五个 `recent` 索引，均是 HTTP 200 空回，保持原日 New／Cross／Replacement 清单缺口。

## 机构已证角色与止点

- [Anthropic 0.36.1 发行](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.36.1) 2024-10-15T18:41:55Z，[PyPI wheel](https://pypi.org/pypi/anthropic/0.36.1/json) 18:42:26.981985Z，均为本窗。对 [0.36.0](https://pypi.org/pypi/anthropic/0.36.0/json) 及[合并补丁](https://github.com/anthropics/anthropic-sdk-python/compare/v0.36.0...v0.36.1.patch) 核实两只 wheel 实得 939,722 / 939,813 bytes，SHA256 9183b9eaa0f409f2047244d7ef02c9c3eb916959c0b2960f7605dcb6cabbf548 / 908968f89ecdf9747c34cf632e2099668ee515a38293d455ef7ad79a3d4f527c。包内共同路径仅 _version.py、batches.py、prompt_caching/messages.py 字节不同，另有 dist-info 版本目录。RSP [作者公告](https://www.anthropic.com/news/announcing-our-updated-responsible-scaling-policy) 的具日元数据为 10-15，未采为 10-16。
- [Mistral 作者公告](https://mistral.ai/news/ministraux/) 2024-10-16T02:00:00.000Z；[8B 工件提交 55fcc08d4124](https://huggingface.co/mistralai/Ministral-8B-Instruct-2410/tree/55fcc08d4124) 10-16T14:14:11Z，[该提交参数](https://huggingface.co/mistralai/Ministral-8B-Instruct-2410/raw/55fcc08d4124/params.json) 284B。3B 同名 HF 接口返回 401，现有旧 API 说明入口未回有效正文，停止。四种角色分开，公告模长、当时 vLLM 路径、公开可读配置、实际运行结果。
- [Movie Gen 10-16 当前目录](https://ai.meta.com/research/publications/movie-gen-a-cast-of-media-foundation-models/) 链接 PDF 14,101,550 B，SHA256 ac261030583982cb9670ae01adfc402e710e120d91844e251190cdf2451f7ee2，文本 4,022 行。与 [10-04 原作者件](https://ai.meta.com/research/movie-gen/) 已读文稿对比，§3.5.2 的视频 Benchmark 1,000 提示改 1,003 及公开／未精挑说明，部分训练、分辨率和评测说明字节也变。10-15～21 官方目录历史 CDX 空。相同部分措辞出现在后来的 [2410.13720v2](https://arxiv.org/html/2410.13720v2)，其 [v1](https://arxiv.org/abs/2410.13720v1) 则为下一日期区间；[作者视频数据历史](https://huggingface.co/api/datasets/facebook/MovieGenBench/commits/main) 的可见初始与实际上传 10-17T16:15:34Z／16:24:06Z，已是北京时间 10-18。[GitHub 主线记录](https://github.com/facebookresearch/MovieGenBench/commits/main/) 当前可见首记录 10-19。音频数据入口 401 停。缺同期可绑定该 PDF 版本的证据，目录标注日期与当前挂件不能合并成当日修订。
- [GLM-4 #563](https://github.com/zai-org/GLM-4/pull/563) 10-16T09:36:19Z 合入，9 月 17 日当次公开的 [原补丁](https://github.com/zai-org/GLM-4/pull/563.patch) 实质仍是纯文本训练参数补 freezeV 字段。记录合入渠道，不重复归入机制。CogVideo 主线日期页及 PR 更新夹界已核，非机构史全量。
- [Janus HF 初始源码／工件记录](https://huggingface.co/api/models/deepseek-ai/Janus-1.3B/commits/main) 10-18T04:19:26Z、05:23:43Z，[作者仓](https://github.com/deepseek-ai/Janus)现可见首提交 10-18 11:58:52+08。NVIDIA [Nemotron 70B model card 历史](https://huggingface.co/api/models/nvidia/Llama-3.1-Nemotron-70B-Instruct/commits/main) 有较早上传与 10-15 卡更新，后邻 10-17，本日未证独立事件。[BitNet 作者仓](https://github.com/microsoft/BitNet) 的 1-bit inference 角色行至 10-17，无独证证实本窗先发。
- [Seed 2024 分类 1 第 0 页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) 与类型 2 均再查 20、40，初始地区响应实返回对象 0／2。独立复核用公开 US locale，论文 0→20→40 实得 19／18／10（末页无更多，声明 52），博客 0→20 实得 2／0（声明 31）。论文日期邻接 10-10→10-22，博客已读含 10-11，但缺未显示 5 论文和 29 博文的历史目录。Baidu 现站 sitemap、ERNIE 代码 develop 日期片和 releases 已查；Qwen、Minimax、Google、Meta 和 Anthropic 的可读目录夹界仅按 §2 所列。Tencent Hunyuan 未请求，OpenReview 未触发。

## sCM 精确首版的定点原件

[精确 v1 摘要](https://arxiv.org/abs/2410.11081v1)的原字段 Submitted `2024-10-14T20:43:25Z`，已超过星期一 14:00 EDT 截止。[公告日程与发号说明](https://info.arxiv.org/help/availability.html#announcement-schedule)给正常最早公告 `2024-10-16T00:00:00Z`；[DataCite 原 DOI 记录](https://api.datacite.org/dois/10.48550/arxiv.2410.11081)的 client `arxiv.content`，state `findable`，registered `2024-10-16T02:21:06.000Z`。同记录标 `Updated v1=2024-10-16T00:11:28Z` 作交叉验证。可复算整段时间在 BJT 10-16，未恢复日榜序号。10-23 [作者博客](https://openai.com/index/simplifying-stabilizing-and-scaling-continuous-time-consistency-models/)是后来独立的作者实验披露。
