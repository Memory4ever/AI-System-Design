# 2025-01-07 Daily：发现与日期核验

报告日期 2025-01-07；覆盖 **2025-01-06 北京时间自然日**。与之对应的查询半开区间是 `[2025-01-05T16:00:00Z, 2025-01-06T16:00:00Z)`。原检查时刻 `2026-12-02T09:49:06+08:00`，本轮定点续查时刻 `2026-12-02T10:05:00+08:00`。未使用旧 Weekly 反推本窗。

## arXiv 来源与停止点

1. [DataCite DOI 查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2025-01-05T16%3A00%3A00Z%20TO%202025-01-06T16%3A00%3A00Z%5D&page%5Bsize%5D=600&page%5Bnumber%5D=1)：按 `client-id=arxiv.content` 和 `registered:[2025-01-05T16:00:00Z TO 2025-01-06T16:00:00Z]` 找登记身份。第 1 页 529 条、总共 1 页，编号 `2501.01429–2501.01957`；登记字段实际分布 `2025-01-06T02:11:14Z–02:24:15Z`，无边界秒误收。12 类 arXiv scheme subject 内跨类共 198 个唯一 DOI；分类命中 CL 29、LG 79、DC 4、AI 75、CV 69、RO 23、AR 6、PL 2、OS 0、PF 0、IR 2、MA 3，不相加作分母。再按下面主题题名初筛，85 条题名线索（含大量范围外，不是 85 个候选）。查询读到最后一页。
2. 主题检索：LLM/foundation model/Transformer/attention/long context/token/MoE；pretraining、fine-tuning、RL、preference/DPO、reasoning、LoRA、distillation；GPU、parallel、cache、inference、serving、kernel、compiler、accelerator、quantization、communication、runtime；multimodal、embodied、diffusion、world model、autoregressive、simulation；RAG、retrieval、embedding、Agent、benchmark 和 evaluation，并加已发现的非直观术语 EnerVerse、VITA、ICPC、Virgo。词只用于定位，语义准入单独做。仅领域应用、常规机器视觉/控制/推荐及暂缓的 AI for Science 不送入系统贡献队列。
3. [官方月目录示例 cs.CL](https://arxiv.org/list/cs.CL/2025-01?skip=0&show=250)：12 类同模板 `/list/cs.<CLASS>/2025-01?skip=0&show=250`；只补看登记编号区段内标题，不沿月目录扩池。第一页所见区段行数依上述分类顺序为 18、49、4、9、53、12、6、2、0、0、2、3。CL/LG/DC/AI/CV/RO/IR 各取第一页最多 250 条；AR/PL/OS/PF/MA 分别只有 119/75/22/48/140 条，读到首屏返回末尾；这里只是有界补检，因为更靠后的交叉列表与具体日公告不是同一对象。补看题名不显式说“大模型”的 [AR4D](https://arxiv.org/abs/2501.01722v1) 等，不以单词表代替判断。
4. [官方 OAI ListRecords](https://export.arxiv.org/oai2?verb=ListRecords&metadataPrefix=arXiv&from=2025-01-05&until=2025-01-06&set=cs) 对 Jan 5–6 UTC 做 last-modification 补检；1 页 281 条 CS 记录，无 `resumptionToken`。限定 12 类后，旧提交且题名碰到主题的 8 个身份为 `2306.16175`、`2309.10275`、`2312.04070`、`2410.05093`、`2410.10991`、`2501.00223`、`2501.01451`、`2501.01880`。前七分别是目标检测、传统路径规划、科学发现、液压机控制、方言测评、医疗知识库、脑机接口应用；不是把 8 条都认成重要修订。最后一项做定点日期恢复。OAI 不是历史事件日志，当前记录的后续修改可能改变可召回历史；只能作为补线索。没有把 OAI `datestamp` 写成首发或修订公告日。
5. [2025-01-06 版 arXiv 公告及发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)规定美国东部星期四 14:00 到星期五 14:00 提交的最早公告为星期日 20:00，公告前不发最终 ID。对精确 v1 核查单条身份的 [DataCite 字段含义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)：Jan 5 20:00 EST = Jan 6 01:00 UTC = Jan 6 09:00 北京时间；下面通过项的 `relationships.client.data.id=arxiv.content`、`state=findable`、匹配 arXiv DOI、唯一 `Submitted / v1`、`registered` 原字段均已检查。以 `scripts/arxiv_publication_date.py` 复算上下界。最早可能公告与最晚登记界均在本窗，才判定该 arXiv 公告日；这不是实际公告时刻或全球首次公开保证。个别标题后来改变，归属以 v1 内容身份和当期日为准。

## 已取得的精确日期字段

表中“通过”仅指 arXiv 公告界；有明确早稿或安全/纠错信号时另处理，不能仅凭此表认定候选。通过行的最早可能公告界统一为 `2025-01-06T01:00:00Z`；`registered` 的原精度为毫秒。

| DOI 尾号（`10.48550/arxiv.`） | v1 Submitted UTC | Registered UTC | 日期判断 |
| --- | --- | --- | --- |
| [2501.01792](https://api.datacite.org/dois/10.48550/arxiv.2501.01792) | 2025-01-03T12:51:37Z | 2025-01-06T02:20:18.000Z | 通过；v1 名为 HybridServe，非当前 CAPTURE 标题 |
| [2501.01956](https://api.datacite.org/dois/10.48550/arxiv.2501.01956) | 2025-01-03T18:59:23Z | 2025-01-06T02:24:14.000Z | 通过 |
| [2501.01895](https://api.datacite.org/dois/10.48550/arxiv.2501.01895) | 2025-01-03T17:00:33Z | 2025-01-06T02:22:46.000Z | 通过；[v1](https://arxiv.org/html/2501.01895v1)页首 January 01, 2025 是稿内署日，[作者项目页](https://sites.google.com/view/enerverse/home)无公开日，均不能证明正文提前公开 |
| [2501.01957](https://api.datacite.org/dois/10.48550/arxiv.2501.01957) | 2025-01-03T18:59:52Z | 2025-01-06T02:24:15.000Z | 通过；作者 [README](https://github.com/VITA-MLLM/VITA#-news) 另明示 Jan 6 技术报告，Dec 20 已有模型介绍，非同一事件 |
| [2501.01702](https://api.datacite.org/dois/10.48550/arxiv.2501.01702) | 2025-01-03T08:55:19Z | 2025-01-06T02:18:07.000Z | 通过；公开早稿线索 FDimWzmcWn 隔离，非确定当窗首公 |
| [2501.01765](https://api.datacite.org/dois/10.48550/arxiv.2501.01765) | 2025-01-03T11:34:28Z | 2025-01-06T02:19:39.000Z | 通过；公开早稿线索 GOoVzE9nSj 隔离，非确定当窗首公 |
| [2501.01625](https://api.datacite.org/dois/10.48550/arxiv.2501.01625) | 2025-01-03T03:46:51Z | 2025-01-06T02:16:14.000Z | 通过 |
| [2501.01926](https://api.datacite.org/dois/10.48550/arxiv.2501.01926) | 2025-01-03T17:56:28Z | 2025-01-06T02:23:31.000Z | 通过；v1 IMCCD，与后版 CMAC 命名不同 |
| [2501.01645](https://api.datacite.org/dois/10.48550/arxiv.2501.01645) | 2025-01-03T05:32:37Z | 2025-01-06T02:16:42.000Z | 通过 |
| [2501.01544](https://api.datacite.org/dois/10.48550/arxiv.2501.01544) | 2025-01-02T21:31:38Z | 2025-01-06T02:14:14.000Z | 通过；HTML 页眉异常，[精确 PDF](https://arxiv.org/pdf/2501.01544v1)首页与 arXiv abs 标题、作者一致 |
| [2501.01805](https://api.datacite.org/dois/10.48550/arxiv.2501.01805) | 2025-01-03T13:32:57Z | 2025-01-06T02:20:37.000Z | 通过 |
| [2501.01558](https://api.datacite.org/dois/10.48550/arxiv.2501.01558) | 2025-01-02T22:26:54Z | 2025-01-06T02:14:35.000Z | 通过；v1 标题用 Self-Queries |
| [2501.01668](https://api.datacite.org/dois/10.48550/arxiv.2501.01668) | 2025-01-03T06:50:06Z | 2025-01-06T02:17:18.000Z | 通过 |
| [2501.01821](https://api.datacite.org/dois/10.48550/arxiv.2501.01821) | 2025-01-03T14:09:46Z | 2025-01-06T02:21:00.000Z | 通过 |
| [2501.01904](https://api.datacite.org/dois/10.48550/arxiv.2501.01904) | 2025-01-03T17:14:16Z | 2025-01-06T02:22:59.000Z | 通过 |
| [2501.01709](https://api.datacite.org/dois/10.48550/arxiv.2501.01709) | 2025-01-03T09:10:34Z | 2025-01-06T02:18:18.000Z | 通过 |
| [2501.01790](https://api.datacite.org/dois/10.48550/arxiv.2501.01790) | 2025-01-03T12:45:22Z | 2025-01-06T02:20:15.000Z | 通过 |
| [2501.01722](https://api.datacite.org/dois/10.48550/arxiv.2501.01722) | 2025-01-03T09:27:36Z | 2025-01-06T02:18:37.000Z | 通过 |
| [2501.01849](https://api.datacite.org/dois/10.48550/arxiv.2501.01849) | 2025-01-03T14:59:38Z | 2025-01-06T02:21:40.000Z | 通过 |
| [2501.01741](https://api.datacite.org/dois/10.48550/arxiv.2501.01741) | 2025-01-03T10:08:49Z | 2025-01-06T02:19:04.000Z | 通过；邻日只作检索时区正对照；本窗仅留评价范围 |
| [2501.01872](https://api.datacite.org/dois/10.48550/arxiv.2501.01872) | 2025-01-03T15:40:03Z | 2025-01-06T02:22:14.000Z | 通过；仅留防御对照 |
| [2501.01818](https://api.datacite.org/dois/10.48550/arxiv.2501.01818) | 2025-01-03T14:03:14Z | 2025-01-06T02:20:55.000Z | 通过；仅留防守成本完整性设计反例 |
| [2501.01830](https://api.datacite.org/dois/10.48550/arxiv.2501.01830) | 2025-01-03T14:30:14Z | 2025-01-06T02:21:12.000Z | 日期通过；贡献排除见下 |
| [2501.01478](https://api.datacite.org/dois/10.48550/arxiv.2501.01478) | 2025-01-02T12:09:17Z | 2025-01-06T02:12:24.000Z | 跨日，最早界 `2025-01-03T01:00:00Z` |
| [2501.01473](https://api.datacite.org/dois/10.48550/arxiv.2501.01473) | 2025-01-01T12:37:12Z | 2025-01-06T02:12:16.000Z | 跨日，常规最早界 `2025-01-02T01:00:00Z`；节假日延期仍需直接证据 |
| [2501.01470](https://api.datacite.org/dois/10.48550/arxiv.2501.01470) | 2025-01-01T06:19:55Z | 2025-01-06T02:12:12.000Z | 同上，非本窗确认 |
| [2501.01457](https://api.datacite.org/dois/10.48550/arxiv.2501.01457) | 2024-12-31T04:50:15Z | 2025-01-06T02:11:54.000Z | 跨日，常规最早界 `2025-01-01T01:00:00Z` |
| [2501.01435](https://api.datacite.org/dois/10.48550/arxiv.2501.01435) | 2024-12-19T14:44:41Z | 2025-01-06T02:11:23.000Z | 常规最早界 `2024-12-20T01:00:00Z`；已按贡献排除，不为排除项继续定日 |
| [2501.01880](https://api.datacite.org/dois/10.48550/arxiv.2501.01880) | 2024-12-27T14:34:37Z | 2025-01-06T02:22:25.000Z | 跨日，常规最早界 `2024-12-30T01:00:00Z`；OAI 同日不能纠正 |

## 首批筛选校准

独立复核者 `/root` 实际核对精确 v1 摘要及增量：2501.01792（激活 checkpoint 局部重算与 DMA 重叠）、2501.01956（元数据前缀＋无前缀 cooldown）、2501.01895（chunk 内去噪、chunk 间 rollout 与可定位视图）可继续；2501.01429（常规推荐）、2501.01453（科学流预测，阶段暂缓）排除成立。Anthropic 仅在新增可定位的评测/运行约束、而不是只有 49% 时才准入。此为局部 PRE，非后续材料或整体最终复核。

代表性题摘排除理由另保留：2501.01483 目标是车牌高辨率恢复，不是通用多模态表示；2501.01540 是科学实验设计/模型发现应用基准，当前阶段暂缓；2501.01945 的核心是冷启动推荐任务综述，不改变本项目 RAG 生命周期；2501.01710 聚焦道路场景 AD 感知的迁移，不提供通用模型训练反例。未用这些排除代表所有 85 条线索。可能相关但跨日的题目保留在报告 §5，不能用范围或访问问题自动排出。

安全及设计反例的定点裁决（独立防御复核；只保留防御评价，无攻击方法、详细参数、样例或复现材料）：

- [2501.01818v1](https://arxiv.org/abs/2501.01818v1)，2025-01-06：§§5、8 及表 3–4 的防守对照和开销支持控制面成本完整性是独立于答案质量的评估对象；仅限作者受测路由，不作安全或成本保证。
- [2501.01741v1](https://arxiv.org/abs/2501.01741v1)，2025-01-06：§IV 的局部测试仅留等测试次数、四个量化开放模型及自动评估器佐小规模西欧人评的证据范围；预算次数相同不等于成本或生产覆盖相同。
- [2501.01872v1](https://arxiv.org/html/2501.01872v1)，2025-01-06：§5／表 3 两模型、三个数据集的防守对照只留识别请求意图和回答前复核的设计观察，不能作生产安全保证。
- `2501.01830v1`，2025-01-06：独立安全筛选确认主要新增是自动化利用搜索，不提供可独立采用、足以改变本项目防守设计的证据；排除，不打开或复述其工作流。
- [2501.01435v1](https://arxiv.org/abs/2501.01435v1)：完整题摘概述既有测评工作与未来问题，[作者所属研究组记录](https://cispa.saarland/group/fritz/publications/)列为 European AI Office 2024 workshop。与主题相关，但回顾本身未新增可独立采纳的防御机制、受控评估或设计反例，按贡献排除；稿内／会议信息不当作 arXiv 公告日。

[一项定点公开归属恢复](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs.CL%2Fnew&from=2025010600&to=2025010623&output=json&limit=2)：只查 2025-01-06 的官方 cs.CL 日列表快照，返回 `[]`，不补足 §5 旧提交日期。第三方定时采集显示 January 6 条目，但不能代替官方日公告原件。

## 机构来源与按需：已核的关键原件

- **OpenAI：** 实取[官方新闻 RSS](https://openai.com/news/rss.xml) XML，解析 1434 个带 `pubDate` 的 item、归一到 `UTC+08:00`；目标日前相邻项为 Dec 27 08:00（[公司治理](https://openai.com/index/why-our-structure-must-evolve-to-advance-our-mission)），之后为 Jan 14 17:00（[董事公告](https://openai.com/index/adebayo-ogunlesi-joins-openais-board-of-directors)）。无 Jan 6 BJT item；已定位的方法文为 Jan 22 18:00 BJT。研究目录的窗内定点查询和 RSS 均未给出所查主题命中；不据此断言未收录材料不存在。
- **Anthropic：** [Claude SWE-bench performance](https://www.anthropic.com/research/swe-bench-sonnet) 正文标 Jan 6，页面 `publishedOn=2025-01-06`、`article:published_time=2025-01-06T00:00:00.000Z`（CMS 可能按日填写，不拿作真实首发时分）；本窗是评测方法说明，不将此前模型发布日期移到本窗。
- **Google：** DeepMind [News 第 8 页](https://deepmind.google/blog/page/8/)从 2025 年 2 月 Frontier Safety Framework 进入 2024 年 12 月 FACTS Grounding；该页没有 Jan 2025 项。[Google Research Jan 2025 月归档](https://research.google/blog/2025/01/)实际三条 Jan 23、22、16；[Dec 2024 月归档](https://research.google/blog/2024/12/)最高 Dec 20。另试 [Pubs](https://research.google/pubs/) 的年度入口和窄主题查漏，页面的年度/正式发表字段非日级首公。没有并入用户明确停查的指定家族，也不以博客覆盖代替 Pubs 完整首公目录。
- **Moonshot：** 官方 Blog 的[逐日历史 changelog](https://platform.kimi.com/blog/posts/changelog)实际读到 Dec 2（资源管理等）→ Jan 13（视觉预览模型及组织管理）→ Feb 17（kimi-latest），前两项跨窗相邻。[当前 Docs changelog](https://platform.kimi.com/docs/changelog.md)的 1 月项同为视觉模型/组织变化，不用月级字段定日。Jan 下旬 Kimi-k1.5 排除于本窗，不作全站召回。
- **智谱：** [New Released](https://docs.z.ai/release-notes/new-released)当前索引实际可见运行至 2025-09-30，不贯通到 1 月；[中文开发文档](https://docs.bigmodel.cn/cn/guide/platform/intelligent-agent)是单一现已下线的产品介绍，不能恢复 GLM 研究历史序列。官方 Research、仓库与定日主题查漏没有可验证的 Jan 6 目录，不把目录缺失当零事件。
- **Seed：** 官方节目目录 GET `/api/get_article_list_v2?article_type=1|2&publish_year=2025&page_token=0&count=20&order_desc=false`，请求头 `x-tt-locale: US`；两组均到首条已超过窗口的边界，不需翻页。type 1 第一条时间字段 `2025-01-13T16:00:00Z`（1 月 14 日 BJT）；type 2 首项为 [ICLR 开放科学 Workshop 征稿](https://seed.bytedance.com/en/blog/call-for-papers-for-iclr-2025-workshop-promoting-open-source-sharing-and-reproducibility-of-foundation-models)，`2025-01-05T16:00:00Z`（1 月 6 日 BJT），第二项 `2025-01-19T16:00:00Z`。2024 使用相同两种类型、`order_desc=true`，首页所见最新日期分别为 12 月 19 日、12 月 12 日 BJT。征稿没有论文、机制证据或大会发布批次，不触发整届 OpenReview 扫描。
- **表外 NVIDIA：** [CES 官方预告](https://blogs.nvidia.com/blog/jensen-huang-to-keynote-ces-2025/) 确认 keynote 是 PST Jan 6 18:30（北京时间 Jan 7 10:30）。[Cosmos 公告](https://nvidianews.nvidia.com/news/nvidia-launches-cosmos-world-foundation-model-platform-to-accelerate-physical-ai-development) 引用同一 keynote，本窗不把美国媒体日期当北京时间；这也不裁定其技术报告的独立首发。
- **百度：** 实取[千帆官方历史动态](https://cloud.baidu.com/doc/qianfan/s/tmh4stryt)，页面中匹配 27 个去重的 `YYYY.MM.DD日更新` 标题，窗边相邻 Dec 28 RAG／Jan 25 Agent；在该节范围内无 Jan 6。它是应用平台日志，不包括文心语言/多模态全部研究发布；[文心博客](https://ernie.baidu.com/blog/zh/)和 [ERNIE releases](https://github.com/PaddlePaddle/ERNIE/releases)没有可用的当期技术目录，既有 API 限流不记零命中。
- **MiniMax：** 原[中文官方域](https://www.minimaxi.com/blog)跳转到 [minimax.cn](https://www.minimax.cn/blog)，目录实际最早项以及[英文原公告](https://www.minimax.io/news/minimax-01-series-2)同为 Jan 15 MiniMax-01；英文研究目录、Agent 技术博客和作者仓库没有将边界补到 Jan 6，保留历史早界缺口。
- **OpenReview 按需：** 只查 [AgentRefine forum FDimWzmcWn](https://openreview.net/forum?id=FDimWzmcWn)、[SaLoRA forum GOoVzE9nSj](https://openreview.net/forum?id=GOoVzE9nSj)，均有访问挑战；各自的直接 notes API 返回 403。早稿身份线索不能替代公开日或版本正文，等待同 forum 公开原件或等效可验证的作者记录。未访问用户停查家族，也不扫描整个 ICLR。
- **Qwen 版本：** [精确 v1](https://arxiv.org/html/2412.15115v1) 和 [精确 v2](https://arxiv.org/html/2412.15115v2) 的整段数均 88；归一化文字只见三个单段和末尾两个贡献者段不同，针对长上下文段差额回看原文，明确 MInference attribution；passkey/attention/TTFT 测试数字未变。未把提交作为公告日或把 OAI 最后变更当修订历史。
