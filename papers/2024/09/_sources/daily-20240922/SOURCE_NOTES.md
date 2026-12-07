# 2024-09-22 Daily 原始来源与版本证据

目标为北京时间 2024-09-21，UTC 左闭右开从 2024-09-20T16:00Z 到 2024-09-21T16:00Z。来源逐行止点见[日报](../../22/README.md)。

## arXiv 公告

[官方 Availability of submissions](https://info.arxiv.org/help/availability.html)以美东为准，周五、周六不发例行公告。本窗对应周五美东 20:00 的空档，不从提交时间推实际公开。

[09-21 03:01:29Z 回放](https://web.archive.org/web/20240921030129id_/https://arxiv.org/list/cs/new)与[09-20 03:21:17Z 回放](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new)均实获 1,844,915 bytes，SHA-256 c196218402fbdebd8a4db86266ba8af320b390f80e01be05d04cb32d7747b862。内部头均是 Friday, 20 September 2024，317 New、61 Cross、243 Replacement，以日期区分回放日和原公告日。推测时点的另一次回放曾报 429，覆盖判断依据为两份精确回放的实际相同字节。[CDX 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240920&to=20240923&output=json&filter=statuscode%3A200)中 09-20 03:21:17Z 后至 09-22 均为 VJZQ46NODBGQAZXKA7PGCHZI3MCOEGAC，09-23 01:47:57Z 换下一组。[DataCite 目标日](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-20T16%3A00%3A00Z+TO+2024-09-21T16%3A00%3A00Z%7D)回包 total=0，登记只作补证。

## 具名定点核验

- Qwen2-VL-72B Instruct 已由作者 [09-19 发布历史](https://github.com/QwenLM/Qwen2-VL#news)及[许可](https://huggingface.co/Qwen/Qwen2-VL-72B-Instruct/raw/main/LICENSE)确认发布。09-21T08:39:10Z [f400120e5 原 README](https://huggingface.co/Qwen/Qwen2-VL-72B-Instruct/raw/f400120e59a6196b024298b7d09fb517f742db7d/README.md)和[前版 90dedb51b](https://huggingface.co/Qwen/Qwen2-VL-72B-Instruct/raw/90dedb51b95297ff7bec3885e180b83cea06089c/README.md)只有一处 BibTeX 更新（标题、作者、arXiv 2409.12191）。归同一 [09-20 Daily](../../20/README.md) 家族，更新本身无可验证工件或机制增量。
- DeepMind [Learned feature representations](https://deepmind.google/research/publications/90369/)可读摘要、作者、TMLR，元字段 2024-09-21T00:00:00Z，后改 2025-12-10。Paper 和 Download 只指向 OpenReview 期刊身份 aY2nsgE97a，未发请求。[作者出版页](https://lampinen.github.io/publications.html)列 TMLR 与预印本，无能独立确定刊版精确原件的日级字段。[arXiv 历史](https://arxiv.org/abs/2405.05847)列 v1/v2/v3 提交为 05-09T15:34:15Z、06-06T15:22:31Z、09-20T23:11:44Z。定点比对 exact v2/v3 §§3.2–3.5、4.1–4.2、6.1–6.4 与 B.5/B.6，PCA、复杂度、顺序、不同输出位置及下游偏差已有旧证。v3 增加对观察口径及线性干预的充分性不排除其他实现的限制，提交日期不作本窗发表。当日刊方内容为独立待核项。

## 其他停止位置

- OpenAI Research/Research News、Anthropic Research/News、Google Research、Meta FAIR/AI Blog p9 与工程档、Z.ai News p3、ERNIE 和 MiniMax 中英 blog/news 均只按日期或当年可见切片核至 §2 所列位置。发布日志的范围限产品/API，不用它宣称机构当日未发布研究。
- Seed 按同源 api/get_article_list_v2，article_type 为 1、2，publish_year=2024，两个组各用 page_token 0、20、40，count=20。type 1 标 total 52、实际 0/0/0，type 2 标 total 43、实际 2/0/0，末页 has_more=false。从字段冲突的最后一页止，不以空项代表完整覆盖。Kimi 2024-09 联网搜索只有月标，旧当日本文未恢复。MiMo 于 2025 整体首发。腾讯混元全源与同身份未发请求。
