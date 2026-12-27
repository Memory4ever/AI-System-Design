# 2023-02-05 Daily：来源发现与首批零候选提案

来源窗为北京时间 2023-02-04，UTC `[2023-02-03T16:00:00Z, 2023-02-04T16:00:00Z)`。本文件是作者记录，不是独立复核。仅按约定寻找模型训练、模型计算/服务、多模态、检索与 Agent 机制，未扩大到完整学科榜。没有访问暂停的混元或 Catchup。

## arXiv 日期边界

- [本窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230203160000&to=20230204160000&filter=statuscode%3A200&output=json&fl=timestamp%2Cdigest%2Clength&limit=15)限首 15 个捕获，只用来找到可读回放。实际读 [16:49:02Z](https://web.archive.org/web/20230203164902id_/https://arxiv.org/list/cs/new)、[17:26:44Z](https://web.archive.org/web/20230203172644id_/https://arxiv.org/list/cs/new)、[20:33:15Z](https://web.archive.org/web/20230203203315id_/https://arxiv.org/list/cs/new)，并读[靠右端的 02-04 16:03:03Z](https://web.archive.org/web/20230204160303/https://arxiv.org/list/cs/new)。首尾页头 `announced Fri, 3 Feb 23`，四份均为 456 个同序、不同 ID，旧榜三个分段 New #1–269、Cross #270–309、Replace #310–456。前后原件可能有 UI/HTML 字节差别；实际比的是公告头和 ID 序列，不是同文件等价。首份 SHA-256 `90de7c4360db02fbdaeb91359f0a853b255516f21e0b25d83361023ca7102b18`。仅核日期与分段，不把窗外旧榜变成本日逐篇筛选。
- [同期官方日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)按 EST，北京周六对应纽约周五 11:00 至周六 11:00，无例行公告；下一例行美国周日 20:00 是北京时间 02-06 09:00。日期证据是公告回放、日程和履历共同约束，不将快照时刻当作公开日。
- [DataCite 精确 UTC 注册窗](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-03T16%3A00%3A00Z+TO+2023-02-04T15%3A59%3A59.999Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)为 HTTP 200，`total=0,totalPages=0,data=[]`，无下一页。只检查注册的 v1 线索，不覆盖修订/撤回或其它原发渠道。

## 机构入口与分层排除

- OpenAI [News RSS](https://openai.com/news/rss.xml)解析全部 1,492 个有效发布时间，精确窗零；仅 RSS 可见切片。定点第一方补检检得 OpenAI 社区中的产品操作讨论；它不是 Research 论文/技术原发，不进入候选。
- Google [Blog Atom 精确窗](https://blog.research.google/feeds/posts/default?published-min=2023-02-03T16%3A00%3A00Z&published-max=2023-02-04T16%3A00%3A00Z&max-results=50)实返一项，字段 `2023-02-03T10:05:00.013-08:00`（北京时间 02-04 02:05）。[原始主题](https://blog.research.google/2023/02/real-time-tracking-of-wildfire.html)为卫星观测追踪山火边界，属于领域应用，不是基础模型机制，不展开。旧 [DeepMind Blog 真回放](https://web.archive.org/web/20230204003105/https://www.deepmind.com/blog)可见主列表首组停在 2022-12-08；不代其完整论文目录。[Google Publications 同期题录载荷](https://web.archive.org/web/20230204013458/https://research.google/static/data/publications-dd98916a39a4ebf9a98874b445a9ed5935dc5b608962bec1365b9cbca1efe522.json)正常回放最终完整 19,968,089 字节，SHA-256 `934f291cafb9894e79fc26de07880503db1276aa734c62fbc045f33280654159`。JSON 中 15,015 对象，`year=2023` 共 71，所有字段均无公开日。只读主题相关的六项和具名含糊线索，不把 71 项或完整目录当日级分母。见下表。
- [Meta Newsroom 范围查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-03T16%3A00%3A00Z&before=2023-02-04T16%3A00%3A00Z&per_page=100&_fields=link,date_gmt,title) HTTP 200 空。[同时段 FAIR Publications 实体](https://web.archive.org/web/20230204111509/https://research.facebook.com/publications/)十卡中的最近夹窗标记是 02-01 与 02-07；可见保存有晚于快照的出版日期，所标日期不是首公开，也不代替下一页。分层只看普通研究卡片和日期，不打开攻防用例。
- [Anthropic Research 最近原件](https://web.archive.org/web/20230309171557/https://www.anthropic.com/research)在 03-09，最早可见 02-15 项，不当作 02-04 的实体或完整题录；早期的已知具体官方事件非本窗。未凭站内无命中把可见切片外写成零。
- [Z.ai GLM-130B](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-02-03T16%3A00%3A00Z&until=2023-02-04T15%3A59%3A59Z&per_page=100)与 [ERNIE develop](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-02-03T16%3A00%3A00Z&until=2023-02-04T15%3A59%3A59Z&per_page=100)返回 HTTP 403 rate limit，不是无事件；查现行 Research/Blog 及具名发布路线，尚未取得同期目录。不换账号或规避服务限制。
- [Seed 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)实取 `article_type=1,2,3,4` 的各第一页，HTTP 200 均 `total=0,has_more=false`；可见缺省路径回填，不外推中文/英文地区、其它发布主动源或全历史。
- Qwen/MiMo 分别有 [通义千问官方产品启动](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)、[小米 MiMo 首代正式披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)晚于本窗，仅限具名路线；Moonshot/Kimi [官方仓组织](https://api.github.com/orgs/MoonshotAI)建立于 03-28，不把同数据当更早团体全部研究史。DeepSeek、MiniMax 现有组织或后发版本不能代同期研究目录，需停在有界缺口。

原始响应缓存 `/tmp/asd-20230205/`。首批拟入选为 0；三个 arXiv 分段是同一期旧榜日期排除，另有领域应用、非研究产品讨论、目录/发布证据权限等分层样本。结论须由非作者独立校准，不以此代替整日 §6。

## 同期年级目录的具名日级核对

| 目录线索 | 编号、证据与处置 |
| --- | --- |
| Self-Consistency | [精确 v1](https://arxiv.org/abs/2203.11171v1) 2022-03，另有后续题录。即使目录标 ICLR 2023，也不重列首公开。 |
| Recitation-Augmented LM | [精确 v1](https://arxiv.org/abs/2210.01296v1) 2022-10 首版，目录是会议题录，不是本窗新技术事件。 |
| Teacher Supervision Complexity | [确版 v1](https://arxiv.org/abs/2301.12245v1)位于北京时间 01-31 直接原榜 New #157；目录无独立新版本事件，不重复正式候选。 |
| GPU-to-CPU Transpilation | [2022 同核心早稿](https://arxiv.org/abs/2207.00257v1)及[正式版馆藏](https://dspace.mit.edu/entities/publication/58ed4899-5188-4d5b-bebd-7ebb2453ff5a) 02-25。主对照为 Rodinia 的 CUDA→CPU 迁移，未识别本项目基础模型执行的新证据，亦非本窗首公开。 |
| Activation Sparsity | [OpenReview 会议版](https://openreview.net/pdf?id=TJ2nxciYCk-)和 [2022-10 arXiv v1](https://arxiv.org/abs/2210.06313v1)同核心作者、ReLU-MLP 节点分析与 T5/ViT 对照，不是初版归窗未决。论坛/API 403 且会议信息不足以证明有本日可采用增量，仅取得本日版差证据时重开会本。 |
| RepSet | [Google 目录](https://research.google/pubs/extracting-representative-subset-from-massive-raw-texts-for-training-pre-trained-neural-language-models/)的题名变体对回 [Elsevier 原件](https://www.sciencedirect.com/science/article/pii/S0306457322003508) 与 [Crossref 精确 DOI](https://api.crossref.org/works/10.1016/j.ipm.2022.103249)；期刊卷期是 2023-05，Crossref 创建时间 2023-01-12，未披露 `published-online`。不能用这两个字段替代首次公开正文日；如无更直接原件先隔离。 |
