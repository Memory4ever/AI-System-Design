# 2023-06-04 日报发现记录

本次窗口为北京时间 2023-06-03，UTC 从 06-02 16:00（含）到 06-03 16:00（不含）。执行日为北京时间 2026-12-12。

- [2023 年适用的 arXiv 公告说明](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L17-L40)限制通常的公告日在美东周日至周四晚，北京对应周一至周五。[当日索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230603&to=20230603&output=json&filter=statuscode%3A200)定点回放的 [01:13:16 UTC 原件](ARXIV_CS_PRIOR_20230603011316.html.gz)以及 11:18:41 UTC 同一 URL 原响应均保留 `announced Fri, 2 Jun 23` 和 817 项。原榜中的主题检索属于实际公告日，不在此重复计数。
- [arXiv OAI-PMH CS 单日 arXivRaw 回应](ARXIV_OAI_20230603.xml.gz)返回 `noRecordsMatch`。[DataCite 的精确北京日窗 DOI 登记询问](DATACITE_REGISTERED_20230603.json.gz)首末同一页，计数 0。这些是辅助交叉印证，OAI 以记录更新状态为查询字段，DataCite 只覆盖 DOI 登记。
- [Google 官方 Atom](GOOGLE_RESEARCH_BLOG_ATOM_20230603.xml.gz)按 UTC 界调用 `published-min=2023-06-02T16:00:00Z`、`published-max=2023-06-03T16:00:00Z`、每页上限 50。`totalResults=1`，读取全文与链接的 03 月 v1，处置见日报 §4。

## 机构补查

续跑于北京时间 2026-12-21。只处理 2023-06-03 当窗公开事件，既有 arXiv 周末和 AVFormer 结果不重做。下列计数均为索引响应或扫描范围，不是当窗新增或已做证据审阅的数量。密码分析、进攻性网络活动、生物双用和有害武器化属于本次范围外；不记录细节、不审阅原文。

### Google Publications

[官方目录](https://research.google/pubs/?category=2023)使用网站实际参数 `category=2023&category=<主题>&search=<词>&page=<页>`。裸 `year=2023` 不起作用。年筛选结果 830 条是混合主题发现目录；本次只检查以下切片，不把年目录变成逐项审阅队列。翻到每组最后响应项，验证页上实得行数与末端范围吻合。

| 目录主题 | 查询（结果数；末页） |
| --- | --- |
| natural-language-processing | language model（23；2，16～23），Transformer（3；1），retrieval（10；1） |
| machine-intelligence | language model（31；3，31～31），diffusion（12；1），fine-tuning（3；1），speech recognition（2；1） |
| machine-perception | multimodal（5；1），diffusion（16；2，16～16） |
| speech-processing | Transformer（4；1） |
| distributed-systems-and-parallel-computing | training（1；1），machine learning（0；1） |
| software-systems | inference（0；1），compiler（1；1） |
| hardware-and-architecture | accelerator（0；1） |
| robotics | language model（2；1） |

共 113 个列表位置，按官网详情 URL 去重为 85，取 80 个详情页读年份、出版入口及摘要位置；其余明确不在主线的领域题名就地排除。这是日期查漏，不是对 80 篇原稿逐项评分。条目的年份、会议届次、有时甚至目录筛选年与正文 `citation_publication_date` 都不能视为首公开日。例如 [VideoPoet](https://research.google/pubs/videopoet-a-large-language-model-for-zero-shot-video-generation/)在 2023 切片返回、详情记录 2024 发表；[作者公开原稿](https://arxiv.org/abs/2312.14125v1)不在窗内。

| 代表性近题/近窗命中 | 精确排除依据 |
| --- | --- |
| LAIT | [2305.19585v1](https://arxiv.org/abs/2305.19585v1)提交 `2023-05-31T06:09:59Z`，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2305.19585) `registered=2023-06-01T01:07:47.000Z`，`arxiv.content` / `findable`；从美东 05-31 20:00 名义公告至登记均是北京 06-01，不用 [ACL 7 月版](https://aclanthology.org/2023.acl-long.571/)给预印本定日。 |
| KAFA / LayoutGPT / Discriminative Diffusion Models / ReGen | 分别回查 [2305.18373v1](https://arxiv.org/abs/2305.18373v1)、[2305.15393v1](https://arxiv.org/abs/2305.15393v1)、[2305.10722v1](https://arxiv.org/abs/2305.10722v1)、[2305.10703v1](https://arxiv.org/abs/2305.10703v1)。各 DOI 的 DataCite `registered` 分别为 `2023-05-31T01:02:28.000Z`、`2023-05-25T01:22:24.000Z`、`2023-05-19T00:57:09.000Z`、`2023-05-19T00:56:42.000Z`，均早于本窗；未据此认定其他出版事件的日期。 |
| Distilling Step-by-Step / Attribution–Fluency / Arithmetic Sampling | [2305.02301v1](https://arxiv.org/abs/2305.02301v1)、[2302.05578v1](https://arxiv.org/abs/2302.05578v1)、[2210.15458v1](https://arxiv.org/abs/2210.15458v1)先于本窗公开；DOI 登记分别为 2023-05-04、2023-02-14、2022-10-28 UTC，不以 2023 会议归档作为首次正文。 |
| LMCodec / Disentangling Speech / ConvT-SC | [LMCodec 2303.12984v1](https://arxiv.org/abs/2303.12984v1)已在 3 月，[Disentangling Speech 精确 IEEE 条目](https://xplorestaging.ieee.org/document/10096435)记录 `Date Added to IEEE Xplore: 05 May 2023`，均不能用 ICASSP 的 06-04～10 会期定日；[ConvT-SC 的 AES 10668](https://aes.org/publications/elibrary-page/?id=22249)标正式公开版 2023-10-06，不是 ICASSP 论文。 |
| Structured Operations / SPAE | [Springer 同 DOI 的 Crossmark](https://crossmark.crossref.org/dialog/?doi=10.1007%2F978-3-031-31445-2_10)记录 2023-05-10 online（LCPC 2022 是会议版标识）；[SPAE 2306.17842v1](https://arxiv.org/abs/2306.17842v1)提交为 06-30，登记为 `2023-07-03T01:11:21.000Z`，另有更晚 NeurIPS 版。均不是本窗新增。 |

机构 Atom 只有已去重的 AVFormer；年度主题目录不提供同步日级新增流。只在出现可指向本窗的旧编辑记录、正式改版公告或已具名正文时定点重开，不将年目录无日标的剩余条目计为已证实的窗外事件。以上精确会议页面仅用于单篇身份和日期，未触发整会扫描。

### Meta / FAIR

- [06-02 18:10:07 UTC 当窗 Blog 首页](https://web.archive.org/web/20230602181007id_/https://ai.facebook.com/blog/)与 [06-04 20:39:43 UTC 窗后首页](https://web.archive.org/web/20230604203943id_/https://ai.facebook.com/blog/)回放均可读，最新具日项均为 [MMS 官方帖](https://ai.meta.com/blog/multilingual-model-speech-recognition/) 05-22；同页 [Meta AI Infrastructure / MTIA](https://ai.meta.com/blog/meta-ai-infrastructure-overview/) 05-18。06-02 的[原研究落地页](https://web.archive.org/web/20230602181045id_/https://ai.facebook.com/research/)有回放，但不提供可重放的按日完整论文列表。两份博客快照只界定当期可见首页。
- [旧 Blog CDX](https://web.archive.org/cdx/search/cdx?url=ai.facebook.com%2Fblog%2F%2A&from=20230602&to=20230603&output=json&filter=statuscode%3A200&collapse=urlkey&limit=200)首响应 23 个 URL 记录，严格 UTC 窗内 17 个（含首页、同帖追踪参数或回放变体）。按原始路径定点复核：[DINOv2](https://ai.meta.com/blog/dino-v2-computer-vision-self-supervised-learning/) 04-17，[LLaMA](https://ai.meta.com/blog/large-language-model-llama-meta-ai/) 02-24，[Segment Anything](https://ai.meta.com/blog/segment-anything-foundation-model-image-segmentation/) 04-05，[Meta Lattice](https://ai.meta.com/blog/ai-ads-performance-efficiency-meta-lattice/) 05-11，[Making Transformer Networks Simpler](https://ai.meta.com/blog/making-transformer-networks-simpler-and-more-efficient/) 2019-03-15；抓取发生在 06-02/03 不表示新发布或修订。
- [MEGABYTE v1](https://arxiv.org/abs/2305.07185v1)对应 [arXiv DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2305.07185) `2023-05-15T00:45:19.000Z`，与本窗无关。现行 FAIR 入口和定点补检用来寻找原稿，不当作同期完备目录。CDX 主题范围外条目跳过，不改写为研究或安全结论。

### ByteDance Seed

- 现行官方接口 [倒序起页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=10&page_token=0&order_desc=true)与[末页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=10&page_token=10&order_desc=true)用官网前端请求头 `x-tt-locale: US`：`total=11`，0 页 10 项且 `next_page_token=10`，10 页 1 项且 `has_more=false`。[正序一次取 12 项](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=12&page_token=0&order_desc=false)仍是同样 11 个 `ArticleMeta.ID`：52、51、13、27、24、16、17、29、15、18、22（倒序）。无请求头的年度请求返回 0，不能拿作无命中证据。
- [CDX 检索](https://web.archive.org/cdx/search/cdx?url=seed.bytedance.com%2Fapi%2Fget_article_list_v2%2A&from=2025&to=2026&output=json&filter=statuscode%3A200&filter=urlkey%3A.%2Apublish_year%3D2023.%2A&limit=100)返回 12 个捕获。[2026-11-14 回放](https://web.archive.org/web/20261114051229id_/https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=20&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)的 `total=12` 但 `sub_article_list` 是上述 11 个 ID，`has_more=false`、token 空；[2026-09-08 回放](https://web.archive.org/web/20260908085209id_/https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=12&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)只返回 total 与空 token。[历史 offset 12 回放](https://web.archive.org/web/20261121105342id_/https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=12&count=20&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)仍无正文。其余记录为仅计数、空页或回放超时。不能从计数差推断缺项是某篇论文、也不能推断必在或必不在本窗。

| 目录 ID | 目录北京日期 | 作者正文与结果 |
| --- | --- | --- |
| 18 | 05-25 | [Efficient Neural Music Generation v1](https://arxiv.org/abs/2305.15719v1)提交 `2023-05-25T05:02:35Z`，[对应 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.15719)登记 `2023-05-26T01:04:44.000Z`；公告约束落在北京 05-26，非目录日期，也非本窗。 |
| 15 | 06-13 | [PolyVoice v1](https://arxiv.org/abs/2306.02982v1)提交 `2023-06-05T15:53:15Z`，[对应 DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.02982)登记 `2023-06-06T01:46:23.000Z`；公告约束落在北京 06-06。06-13 另有 v2 提交历史，目录日不是首公开。 |
| 22 | 02-20 | [ByteTransformer v1](https://arxiv.org/abs/2210.03052v1)提交 `2022-10-06T16:57:23Z`，[对应 DOI](https://api.datacite.org/dois/10.48550/arXiv.2210.03052)登记 `2022-10-07T01:07:04.000Z`；残页旧条目，不是缺项或本窗新稿。 |

三条 DOI 的登记方/状态均为 `arxiv.content` / `findable`。按当时规则，从提交对应的最早名义公告到登记界区分 v1 与编辑日期；不将登记时刻改名为公开时刻。只待能核回旧计数对应实体的官方材料。

### 其余机构

- **Qwen：** [阿里云 06-01 公测日志](https://help.aliyun.com/zh/tingwu/release-notes)与[阿里集团同期公告](https://www.alibabagroup.com/zh-HK/document-1601023145790144512)同证听悟接入通义千问的日期；公开的是转写、章节和摘要的产品功能，不是 06-03 的模型机制。前有 04-11 通义千问发布，后有 [08-03 开源 Qwen](https://qwenlm.github.io/blog/qwen/)。限定通义千问、听悟及 06-02～03 的官方主题查漏。
- **DeepSeek：** [Coder 仓库实体](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder) `created_at=2023-10-20T06:38:01Z`；首提交 [a4ba628](https://github.com/deepseek-ai/DeepSeek-Coder/commit/a4ba628dfdc2e56f1fd6cdd86df103ce4d3df73e)作者及提交者时间均为 `2023-11-02T14:07:09Z`（截至 11-10 查询返回 56 条、一页封顶 100），不当作公开时刻或公司成立日。定点查官方站与该作者仓的早期架构及模型材料，未见本窗具日原件。
- **Moonshot：** [公司原始里程碑](https://www.moonshot.ai/about)记录 2023 春天成立，[作者组织元数据](https://api.github.com/orgs/MoonshotAI)记录 `created_at=2023-03-28T07:05:43Z`；官方站内里程碑原始数据将 Kimi 初亮相列为 2023 年 10 月。查官网/平台 Blog 和作者 GitHub 的 2023-06 长上下文、模型、Agent 主题，未见当窗技术原件；组织创建和产品上线均不证明同期所有论文的边界。
- **Z.ai：** 对 [ChatGLM-6B](https://github.com/zai-org/ChatGLM-6B)默认分支查 commits API，固定 UTC 窗、`per_page=100`、第一页 `[]`；06-01 至 06-05 00:00 UTC 的诊断窗也返回空。近邻 [05-28 InferLLM 合并](https://github.com/zai-org/ChatGLM-6B/commit/9c71c05b3bd44171e2c7696254fddbcc1eb886ec)与 [06-05 lyraChatGLM 链接维护](https://github.com/zai-org/ChatGLM-6B/commit/35122e39444a4671106ba13af1fe41729ae86c0e)是窗外仓库活动；[ChatGLM2-6B 仓实体](https://api.github.com/repos/zai-org/ChatGLM2-6B)创建时间 `2023-06-24T06:21:34Z`。提交和组织元数据不用于补造公开日。
- **百度：** [ERNIE 原仓分支](https://api.github.com/repos/PaddlePaddle/ERNIE/branches?per_page=100)核默认 `release/v1.5`，以及 `develop`、`legacy/develop`、`legacy/repro`、`legacy/release/r2.0`、`legacy/release/r2.1.0`；分别查 commits 固定 UTC 窗、`per_page=100`，均为空。限于可见分支的提交时间；[第二季报告](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-second-quarter-2023-results)说 5 月上线 ERNIE 3.5，不据此给未披露的技术材料定日。
- **MiniMax：** [机构原始招股书第 212 PDF 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)记录 5 月 abab5.5、6 月 Talkie 平台、11 月首款列名语音模型。Talkie 仅有月级产品发布证据，当前可见材料没有提供属于该日的新训练、推理或多模态机制；以贡献不足排除产品条目，不将月份强定到某日。现行双语博客、官网和该产品名定点补检未发现当窗技术稿。
- **腾讯混元：** 保留旧定位，按用户要求暂停，不做新查询、不用暂停记作检查完成。
