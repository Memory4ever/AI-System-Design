# 2023-07-10 Daily 独立复核

复核者：Dalton（非作者；主协调执笔）。结论：**候选准入、标准证据、Books 分流及来源的有限判断通过；当前主稿整日未通过，仅待下列两处同步。** 没有发现尚可执行的窗内证据搜索，不把真正外部保留当成继续搜索的理由，也不预签尚未落盘的正文。

## 窗口、公告与停点

- [日报](../../10/README.md)的默认窗是北京时间 2023-07-09，UTC `[2023-07-08T16:00:00Z, 2023-07-09T16:00:00Z)`。逐行对照 Daily 来源注册表确认 14 个固定 ID 均在表内，另有表外 Ollama。按约定主题查本窗，不将宽榜、旧目录或院站首页扩成逐项队列；未见需另起按需扫描的具名发布信号。未重跑 07-09 日报、未用 Catchup、未访问暂停的腾讯源。
- 实取[当窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230708160000&to=20230709155959&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&limit=220)得 73 条、三个 digest（44/15/14），未到 220 条上限。直接复取 [DISCOVERY 所列四份](./DISCOVERY.md#公告与登记)，分别为 `20230708160052`、`20230708162011`、`20230708172214`、`20230709155847`；三组标题均为 Fri 7 Jul 23。逐组提取有序 ID，四份均为 New 260、Cross 36、Replace 188，换行连接后的哈希前缀分别为 `dbfad424c9a5d2a4`、`53d79bdfe326f313`、`8923d294c8202079`。这些是旧公告在窗内被抓取，不是窗内新增、交叉收录或修订。[含 2023 假日日程的官方档](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)也支持周五、周六美东不公告，下一常规 Sunday 20:00 EDT 对应北京 07-10 08:00，已越过本窗；日程不是单篇发布证据。[DataCite 同窗登记](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-07-08T16%3A00%3A00.000Z+TO+2023-07-09T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1)实得 0，只独立支持所查登记，不替代 Replace 或其它制品。关闭实际公告切片，不签每类、每篇都无遗漏。

## 机构范围与可恢复边界

- **Google AI**：复读 [7 月 Blog](https://research.google/blog/2023/07/) 07-07/07-10 两个相邻原标日期；实取 [07-09 Pubs 壳](https://web.archive.org/web/20230709001619id_/https://research.google/pubs/)及它指向的 [07-09 JSON](https://web.archive.org/web/20230709001620id_/https://research.google/static/data/publications-243d17e80d1366dfe061cf6ffd7d91f7df05ae13fae06f8f3301ba4b157ecbb0.json)，与[指定 07-07 同 URL 原档](https://web.archive.org/web/20230707014927id_/https://research.google/static/data/publications-243d17e80d1366dfe061cf6ffd7d91f7df05ae13fae06f8f3301ba4b157ecbb0.json)解压后逐字节一致，SHA-256 前缀 `243d17e80d1366df`；15,017 个不同 `pk`、295 条 `year=2023`，无统一日字段。DeepMind 的旧、新域名 Publications 精确键均正常空。关闭 Blog 可见切片和指定两次 JSON 的比较，不称整日 Pubs 为零；到手同期可定日出版档、可比较的实际变化目录或具名同期官方正文时才重开。
- **Meta / FAIR**：精确根键复取三条并实读 [22:13:52Z](https://web.archive.org/web/20230708221352id_/https://research.facebook.com/)、[03:12:41Z](https://web.archive.org/web/20230709031241id_/https://research.facebook.com/)、[06:29:50Z](https://web.archive.org/web/20230709062950id_/https://research.facebook.com/)；三份选中 publication/blog 原链接按首次出现有序去重均为 13，哈希前缀 `91a7ac669bf1`，包括菜单入口，不是 13 篇论文。另读 [Meta AI Research 回放](https://web.archive.org/web/20230708225822id_/https://ai.facebook.com/research/)。抽核旧 FAIR 三条 [Pose-Guided Diffusion](https://arxiv.org/abs/2303.17598)、[Reasoning over Public and Private Data](https://arxiv.org/abs/2203.11027)、[Fast Point Cloud Generation](https://arxiv.org/abs/2212.01747)，另两条 [NLLB](https://arxiv.org/abs/2207.04672) 与 [LLaMA](https://arxiv.org/abs/2302.13971)，已有窗前原件；[CM3Leon 的机构日期](https://ai.meta.com/research/publications/scaling-autoregressive-multi-modal-models-pretraining-and-instruction-tuning/)是 07-14。已点验旧 FAIR `/publications`（有、无尾斜杠）、`ai.facebook.com` 和 `ai.meta.com` Publications 精确键，均正常空；精选板块不能做当日出版目录。重开只接可定日的同期 FAIR/Meta 目录、新版本线索或同工作作者原件。
- **OpenAI / Anthropic**：实解析 [OpenAI RSS](https://openai.com/news/rss.xml) 1,481 条，按 `pubDate` 转北京日期后 0；旧 Research 确键正常空。Anthropic Research、News 确键分别正常空；[Claude 2 官方发布](https://www.anthropic.com/news/claude-2)标 07-11，排除本窗。前者只签可见 Feed，后者只签已检键与具名排除；分别以同期可定日 Research/News 原档或具名官方技术发布重开。
- **Qwen / DeepSeek / Moonshot / MiniMax**：独立复得同窗官方首页、旧根、平台博客和英文博客的 CDX 有效空数组。只签所查档案键，不写机构零产出或当时不存在；有同期具日目录或具名作者制品才重开。**腾讯混元**维持用户暂停，不发请求、不计覆盖；仅授权解除再处理。**小米 MiMo**：核[厂商披露第 3 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)，首代具名开源推理模型为 2025-04，只对该来源线签不适用。
- **Z.ai / 百度 ERNIE / Seed**：Z.ai Research、ERNIE 中文博客确键正常空；以相同 UTC 边界查 [ChatGLM2 main](https://api.github.com/repos/zai-org/ChatGLM2-6B/commits?sha=main&since=2023-07-08T16%3A00%3A00Z&until=2023-07-09T15%3A59%3A59Z) 与 [ERNIE develop](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-07-08T16%3A00%3A00Z&until=2023-07-09T15%3A59%3A59Z) 各 0；[ChatGLM2 `7610833`](https://api.github.com/repos/zai-org/ChatGLM2-6B/commits/7610833)为 07-08 02:31:56Z 的 README 联系方式改动，不是发布。Seed [英文论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)和[博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=20&page_token=0&order_desc=true)，`x-tt-locale: US` 分别得 11/0、`has_more=false`；论文邻界 ID 15、29 对应北京 06-13、08-28。当前回填和单分支切片不作同期零发布结论；分别等待同期可定日原始目录、官方技术正文或版本制品。

以上抽检覆盖代表性的旧稿、窗外具名发布、普通提交、模型线不适用与目录边界；不读整个历史论文库，不把摘要推荐或空目录当实质排除。未发现这些已读取材料中需重开准入的修订或纠错信号。

## Ollama v0.0.1：准入、证据、Books 处置

[GitHub 原 Release API](https://api.github.com/repos/ollama/ollama/releases/tags/v0.0.1) `published_at=2023-07-08T17:25:48Z`，即北京 07-09 01:25:48；`created_at=17:18:34Z` 不是发表。原件称 early preview，非 draft；[存续列表最早页](https://api.github.com/repositories/658928958/releases?per_page=100&page=3)首见 v0.0.1（不证明全球最早公开）；[附件原页](https://github.com/ollama/ollama/releases/expanded_assets/v0.0.1)仅两份 Darwin arm64 二进制附件，另两份是源码归档，不把文档安装路径当二进制发布。

[生成处理 L39–123](https://github.com/ollama/ollama/blob/v0.0.1/server/routes.go#L39-L123)解析请求，查目录元数据后选择本地路径或 `~/.ollama/models/*.bin`，每请求 `llama.New`，退出 `defer model.Free`，可套 prompt 模板；预测回调经 channel，`c.Stream` 逐项 JSON 编码并在 L116–119 加换行、写出。L60 只是写死 `NGPULayers=1`，不是实际 GPU 驻留或性能证据。[注册及 pull L125–179](https://github.com/ollama/ollama/blob/v0.0.1/server/routes.go#L125-L179)、[模型获取实现](https://github.com/ollama/ollama/blob/v0.0.1/server/models.go#L39-L75)显示模型权重下载由 `/api/pull` 负责；`generate` 可以查远程目录的元数据，但不会替该请求下载权重。只核确版静态实现，未运行、未复现，不采跨请求常驻、KV 复用、现代调度、吞吐或低 TTFT。

同意 `2+2+1=5` 与标准审阅：把模型获取、本地执行和可逐步消费的 API 拼成实际交付，跨制品、运行时与客户端，但长期通用约束并未改变。对照 `INFER-REQUEST-LIFECYCLE` 的 [Ch42 朴素 HTTP 模型调用与流](../../../../../books/part-05-inference-system/42-what-happens-during-inference.md#从加载模型然后调用开始)，该版是请求、消费与模型生命周期分界的具体历史实例，不需改 Books；维持「仅报告」，无 Books 写后项。

## 主协调可立即完成的两处同步

1. §4 用「查远程模型目录元数据后，在本地路径或已拉取缓存中加载；下载权重由 `/api/pull` 另行负责」替换歧义的「解析本地文件或下载模型目录」。生成代码链接扩至 L123，覆盖真正逐行写出的 L116–119；旁链 L125–179 或 `models.go` 支撑取得制品的独立路由。§2 的「原始上传日期」宜同步为「Release 公开日期」；发布时间与附件上传时间不混称。
2. §5 将已完成的独核待办移至 §6，明确写「无剩余可执行的本窗原件查询」，再按 §2 与本回执把不足日级的档案收束为**外部保留**，把腾讯单列为授权保留；附上精确重开条件，不用于正面证据、Books 或覆盖完整性。同步后只读回 §2/§4 措辞、§5/§6 及状态；不回跑 07-09，不重做 14 来源。

`python3 -B scripts/validate_research.py --report papers/2023/07/10/README.md` 的 V3 结构与一致性检查通过，不能代签上述语义差额。本次仅写本回执。

## 最终日级独立复核

复核者：Dalton（非作者）。结论：**通过，2023-07-10 Daily 可以结案**，窗口仅为北京 2023-07-09。本条关闭前次列出的两处局部同步，不重跑原始来源或制品。

- 实读修订版 [§2、§4](../../10/README.md#4-证据与知识整合)：Ollama 行改为 Release 公开日期；正文区分目录元数据、本地路径或已拉取缓存与 `/api/pull` 下载权重，生成引用已到 L123，包含 JSON 行写出，pull/注册另引 L125–179。唯一候选维持标准完成、仅报告；无 Books 写入或写后复核项。
- 实读 [§5、§6](../../10/README.md#5-缺口与下一步)：§5 已写明无剩余可执行的本窗原件查询，把历史档不足单列为不支持正面证据、候选、Books 或无遗漏的终态保留，注明只凭同期可定日原档或具名作者技术材料定点重开；腾讯仅解除暂停后重开。§6 记录非作者独核及此前待读回阶段，由本条正式结清。主协调可将报告头改为「完成」、§1 移除等待独立回读的表述、§6 同步「通过」并链接本条；这是已通过结果的同步，不是待查证据。

本次所读主稿 SHA-256 `a55524d6477ec2a601490b1156382f320787712b70faff2df707fe6462a035b7`，`DISCOVERY.md` 未重跑；V3 结构与一致性检查通过。只写本 sidecar，不触碰其它日期、主稿或 Books。
