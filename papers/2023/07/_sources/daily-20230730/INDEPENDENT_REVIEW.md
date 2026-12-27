# 2023-07-30 Daily：来源与日期独立复核

复核者：主协调，非本日作者。窗口为北京时间 2023-07-29（UTC 自 07-28 16:00 至 07-29 16:00，不含末点）。检查覆盖 §2 四类原件、所有相关具名排除与仍未确日的制品；不把窗外清单逐条扩大成查阅队列。

## arXiv

独立重取[精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230728160000&to=20230729155959&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal%2Cdigest) 86 个索引，分组 27/42/17。独立重取 [16:09:56Z](https://web.archive.org/web/20230728160956/https://arxiv.org/list/cs/new)、[00:20:07Z](https://web.archive.org/web/20230729002007/https://arxiv.org/list/cs/new)、[02:27:28Z](https://web.archive.org/web/20230729022728id_/https://arxiv.org/list/cs/new)、[15:28:11Z](https://web.archive.org/web/20230729152811/https://arxiv.org/list/cs/new) 四份完整原件，核实捕获键；普通 02:27:28 回放先漂移到 02:32:28 且传输不完整，改精确 `id_` 取到原件。再用每个 `<dt>` 内的主 Abstract 链重算，四份均为 07-28 旧榜，273/48/169，全序哈希同为 `225713d2ce28695b` 前缀。[窗后换榜](https://web.archive.org/web/20230731004829/https://arxiv.org/list/cs/new) 是 224/34/152、哈希 `99d48edff2c5f1e6` 前缀。[DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-07-28T16%3A00%3A00.000Z+TO+2023-07-29T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1) 实取 `total=0,totalPages=0,page=1`。和历史周末公告日程相容，不用其证明没有个别更正或全网遗漏。没用 Catchup。

## 机构停止范围与具名排除

- 独立重计 [OpenAI RSS](https://openai.com/news/rss.xml) 1,481 个 pubDate、当窗 0，临近 07-26 / 08-01；同期 Research 是有限策展。重取并解压 [Anthropic 旧 News 原件](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)，最近同为 07-26 / 08-08；另读原始当窗 CDX `[]`，未拿 News 代 Research。
- 重取 Google 七月档和 [DeepMind RT-2](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action/)、[Google 官方版本](https://blog.google/innovation-and-ai/products/google-deepmind-rt2-robotics-vla-model/)，分别有 07-28 00:00Z 与 09:00Z 日期字段，都在窗前。其单篇属于已公开的 VLA/共同微调，关联 [arXiv v1](https://arxiv.org/abs/2307.15818v1) 的 07-28 21:18:02Z 提交在周五 cutoff 之后；[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2307.15818) 的 `arxiv.content/findable` 最晚界为 08-01 01:43:26Z，和名义最早界同属北京 08-01。未用其中任何一项推出当窗新增或实时系统表现。两方出版目录的精确 CDX 无原件，与官方博客分开。
- 独立取得 [FAIR 中段快照](https://web.archive.org/web/20230729030102/https://research.facebook.com/)，六张主出版卡；另读作者保存的两侧。相关卡复核 [多人动画原 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.20041) 为早件；[表示学习 PMLR 原文](https://proceedings.mlr.press/v202/zhang23b.html)与更早作者稿同家族。策展及会议不改公开归属，独立出版目录未恢复。
- 对 Qwen、DeepSeek、Kimi、智谱、ERNIE、MiniMax 复析已存十份网页原始状态的有界 `commitGroups=[]` 及日期范围，并独立复取 Qwen 样例；精确状态空、TLS 无响应和旧分支范围只各自证明实际情况。复析 Seed 两页 10+1、末页空 token，中英 Blog 均 0；第一页独立复取匹配 `total=11`，目录不能证明 2023 历史全集。复读 [MiMo 发行人原件第 3 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)，不适用限具名模型线；MiniMax 月级事件非逐日。暂停源未请求。
- [Together 官方正文](https://www.together.ai/blog/llama-2-7b-32k)保留的 `datePublished` 仅 07-28 无时区；独立取得两版树及 raw README，均为 12 路径、只 README OID 变化，唯一内容差异是许可标签，不判权重、配置、运行方式或法律关系改变。[HF 第 1 条讨论](https://huggingface.co/api/models/togethercomputer/LLaMA-2-7B-32K/discussions/1) 07-29 02:24:53Z；[直接链接作者文章的 HN 独立旁证](https://news.ycombinator.com/item?id=36916762) 07-29 04:01:29Z 更晚。两个都只是最晚已可见的上界，不排除北京 07-28 的更早同版公开。搜索未取得带时区的作者首发、具日部署日志或更紧同版界。按 §5 保留，相应材料不当候选或 Books 证据；Ch22 已分别衡量实际利用、位置和长度，不需写入这一未确日制品。

独立复核通过：0 个已确证候选，日期不确定项独立保留，非“所有来源均无发布”。未写 Books，未观察需要写前/写后复核的稿件。
