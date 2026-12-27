# 2023-05-22 日报发现与独立复核交接

## arXiv 公告与主题边界

- 本窗为北京时间 05-21；UTC 起止 `[2023-05-20T16:00:00Z, 2023-05-21T16:00:00Z)`。[同期公告规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)周日 20:00 EDT 公告应在北京次周一 08:00，不是北京时间周日。2023 假日日历未列 05-21 特殊批次。
- [精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230521&to=20230521&filter=statuscode%3A200&output=json&fl=timestamp,digest)定位回放，约 01:00 的请求实际重定向到 [00:56:57 UTC](https://web.archive.org/web/20230521005657id_/https://arxiv.org/list/cs/new)，第二份为 [15:42:30 UTC](https://web.archive.org/web/20230521154230id_/https://arxiv.org/list/cs/new)。两份原正文 `announced Fri, 19 May 23`，New、Cross、Replace 三栏重复该日，651 个 ID 唯一且序列相同，页脚 1–651/651（每页 2000），两份 SHA-256 为 `deb1d922372a9c79a1c4682cafdfda5643ac20930fc5b48011104eb424eaeaa1`。无新批次，不筛旧榜。
- [DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-05-20T16%3A00%3A00Z%20TO%202023-05-21T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)协调缓存 `fetched_at=2026-12-25T09:18:39.942570+08:00`，目标日 `total=0`、`data=[]`。旁证不证明所有可能的异常事件都在登记集合内。
- 主题界限：语言模型与模型训练/推理、GPU 执行、后训练与模型评价、基础多模态/生成/动作、长上下文/RAG/Agent；分类范围为 CL/LG/DC/AI、CV/RO、AR/PL、OS/PF、IR/MA。历史正文的安全排除仅限身份和处置，不收录相关机制细节。

## 官方目录和窗外条目

- 实读 [Google Research 官方 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-20T16%3A00%3A00Z&published-max=2023-05-21T16%3A00%3A00Z&max-results=50) `totalResults=0`、无 `entry`。同月官方 [Blog Archive](https://research.google/blog/2023/05/) 对应相邻日期标签 05-19 与 05-23，不拿时区未明确的日期标签代替 Atom 字段。
- [Google Publications 同期壳](https://web.archive.org/web/20230521225609id_/https://research.google/pubs/) 回读作者索引 [JSON](https://web.archive.org/web/20230520075545id_/https://research.google/static/data/publications-5e68ed40932c3b354ff91572e417b76c02b1311baf33c67cd1abf07175919510.json)：14951 项，2023 年 225 项，无 `day`、`published` 或能裁窗的 BibTeX 日期。仅检查字段以及若干 LLM/多模态/训练题名的会议日期口径，不以检索失败或年度索引断言没有论文。DeepMind 近邻新闻切片为 [第 11 页](https://deepmind.google/blog/page/11/)及[第 12 页](https://deepmind.google/blog/page/12/)，不代表日期精确的发表目录。
- [Meta Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-20T00:00:00&before=2023-05-22T23:59:59&per_page=100&_fields=link,date,date_gmt,title) 原返回 3 项，`date_gmt` 分别 05-22 `09:12:04`、`15:00:15`、`16:15:45` UTC，换算成北京时间后三条均落窗外。其中 [MMS 技术新闻](https://about.fb.com/news/2023/05/ai-massively-multilingual-speech-technology/)落北京 05-23 00:15:45；不拿站点 `May 22` 文案或新闻日替另一渠道论文赋值。WhatsApp 产品和数据监管声明无本项目核心技术贡献，且在窗外，无需读取超出此用途的正文。
- [OpenAI RSS](https://openai.com/news/rss.xml)近邻 `Thu, 18 May 2023 07:00:00 GMT` 与 `Mon, 22 May 2023 07:00:00 GMT`。 [Anthropic Research 同期回放](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)标题和日期列为 05-24 两项随后 05-04，本窗未见条目；这两个源各限已读索引。

作者交接：候选 0，无 Books PRE 请求。机构证据缺口见日报 §5；日窗、两端公告、Google 来源边界及 Meta 日期分歧见[非作者复核](FINAL_INDEPENDENT.md)。
