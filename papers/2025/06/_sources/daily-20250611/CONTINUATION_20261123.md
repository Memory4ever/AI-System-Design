# 2025-06-11 Daily：11 月 23 日续跑证据

只检查北京时间 2025-06-10 日窗及必要的相邻发布日期。上一轮的 [原始证据](RESEARCH_20261122.md)保留使用；没有重跑已处置证据、没有用旧 Weekly 推候选。下列是续跑发现、必要的版本事实及具体恢复条件，不代替 [日报](../../11/README.md) 正文或独立日级复核。

## 日期、前史和代表性排除

- **SpatialLM**：作者[主仓](https://github.com/manycore-research/SpatialLM)记三月已经发布项目与两款初始模型；[API releases](https://api.github.com/repos/manycore-research/SpatialLM/releases?per_page=100)的 `v0.1.0/1` 两 tag 发行分别为 `2025-06-10T17:28:01Z` / `17:34:26Z`，是北京时间 06-11，不能用标签页的 06-10 归本窗，亦不能用六月回补 tag 反推三月权重未发布。仅收 `2506.07491v1` 首次可核的分辨率与训练对照披露：旧项目介绍不是正文 Table 3/4 的原始对照。
- **MemoryOS**：[作者仓历史](https://github.com/BAI-LAB/MemoryOS#-latest-news)明记 2025-05-30 初版，其短/中/长记忆与自动更新同核心；v1 提交也在 05-30，但不把提交和发布当同一事件，不用 06-10 DOI 登记重新计数。单独的 MCP 版作者标 06-15。
- **dLLM-Cache**：[作者 Zhiyuan Liu 上传的完整早稿](https://www.researchgate.net/publication/392169456_dLLM-Cache_Accelerating_Diffusion_Large_Language_Models_with_Adaptive_Caching)由载体明确标 `uploaded … May 29, 2025`，早于窗口；与 [v1](https://arxiv.org/abs/2506.06295v1)作者、主机制（分开 prompt 稳定缓存与 response 相似性更新）及所报负载同核心。不以第三方 DOI 或 arXiv 登记反推六月首公开，不重复收录。
- **Apple The Illusion of Thinking**：[作者页面](https://machinelearning.apple.com/research/illusion-of-thinking)显示 June 2025，当前同一条目 CMS `published=2025-06-11`，不能覆盖更早正文。独立复核从 [Apple 官方 PDF 的历史快照索引](https://web.archive.org/cdx/search/cdx?url=ml-site.cdn-apple.com%2Fpapers%2Fthe-illusion-of-thinking.pdf&from=202506&to=20250610&output=json&fl=timestamp,original,statuscode,mimetype,digest&filter=statuscode:200&limit=8)取得 `20250606023748` 的 `200 application/pdf` 档（北京时间 06-06 10:37:48）。索引的内容摘要 `D2VQTUU7VHT76CHIZAQWNOP26RDD5BGV` 与[现存官方 PDF](https://ml-site.cdn-apple.com/papers/the-illusion-of-thinking.pdf)本体的 base32 SHA-1 一致；独立复核又实际读取[快照 PDF](https://web.archive.org/web/20250606023748id_/https://ml-site.cdn-apple.com/papers/the-illusion-of-thinking.pdf)与现件，SHA-256 同为 `cb4c72f922d3eb75d5fa10c371818027374bf8b592453fc569003a0dfff12a0d`。该全文至迟在快照时已可公开读取。虽 [arXiv v1](https://arxiv.org/abs/2506.06941v1) 与 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2506.06941)的公告界是 06-10 BJT，未发现这次归档独立披露的系统技术增量；按同核心旧正文去重，不作为当窗首次公开或候选，也不据最早可见快照判断全球首次公开日或改动其他日报。
- **PagedAttention + FlexAttention**：[v1](https://arxiv.org/html/2506.07311v1) §III 是在 IBM FMS 的必要页表/掩码接口实现，§IV–V 的主要 latency 对比是有/无全局 KV cache，峰值显存单步又主要由权重和激活决定。没找到能区分页式布局与简单缓存、相同负载下直接改变一般选择的对照；按这次增量不足关闭，不采该论文摘要的扩展趋势。无须为这一否决额外追首次发布。
- **Diffuse Everything**：[v1](https://arxiv.org/abs/2506.07903v1)提出连续/离散模态独立噪声日程，arXiv 夹界成立，但 [PMLR](https://proceedings.mlr.press/v267/rojas25a.html)链接的同核 [ICML OpenReview `AjbiIcRt6q`](https://openreview.net/forum?id=AjbiIcRt6q) 存在可能早稿。公开浏览返回 challenge，`api.openreview.net` 与 `api2.openreview.net` 的 `notes?id=AjbiIcRt6q` 都返回 `ChallengeRequiredError` 403；PMLR 七月正式日期不能替换根稿。只有取得该 note 的首次公开字段与同核 PDF、或可公开定日的作者档案才重开；这是本条限制，不涉及用户已停止的 Google 原稿，不计零命中。
- **Meta V-JEPA 2 与 MVP**：[官方 Publications 第 8 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=8)在本月 06-11 / 06-10 / 05-14 的相邻区间将两者索引为 06-10（无时区）。[FAIR 发布](https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/)及[Meta Newsroom](https://about.fb.com/news/2025/06/our-new-model-helps-ai-think-before-it-acts/)明确写 06-11 同时介绍模型与三个评估；两篇 arXiv v1 [2506.09985](https://arxiv.org/abs/2506.09985v1)、[2506.09987](https://arxiv.org/abs/2506.09987v1)均至 06-11 UTC 才提交，不能成为 06-10 北京时间的公开原件。官索引页无历史快照来证明更早正文；以 06-11 同次发布为窗外线索，只有取得 北京时间 06-11 前已公开的 FAIR PDF 快照/作者公告，才重开两项的首公开归属。不把 FAQ/二次发布日期补为模型和论文同日。

## 末批精确日期回读

各精确 DOI 接口为 `https://api.datacite.org/dois/10.48550/arXiv.<id>`，回读均为 `arxiv.content`、`findable`。下列 v1 均处于周五 EDT cutoff 之后、周一 cutoff 之前，公告最早界为 `06-10T00:00:00Z`，`registered` 上界均未跨北京时间自然日。`2506.06446` 的 DOI 现题为 v2 的计费主题，按精确 v1 和 submission history 对齐同一 ID，而不把 DOI 的题名/摘要回填 v1；v2 不进入本次审阅。

| 精确 v1 | 提交 UTC | DOI 登记 UTC |
| --- | --- | --- |
| [2506.07527](https://arxiv.org/abs/2506.07527v1) ReLIFT | 06-09 08:11:20 | 06-10 03:10:56.000 |
| [2506.08011](https://arxiv.org/abs/2506.08011v1) ViGaL | 06-09 17:59:57 | 06-10 03:22:33.000 |
| [2506.07223](https://arxiv.org/abs/2506.07223v1) RRARA | 06-08 17:09:26 | 06-10 03:03:33.000 |
| [2506.06522](https://arxiv.org/abs/2506.06522v1) Fixing It in Post | 06-06 20:34:06 | 06-10 02:46:52.000 |
| [2506.06446](https://arxiv.org/abs/2506.06446v1) Canonical Autoregressive Generation | 06-06 18:09:10 | 06-10 02:45:06.000 |
| [2506.07936](https://arxiv.org/abs/2506.07936v1) Mimicking or Reasoning | 06-09 16:55:32 | 06-10 03:20:48.000 |
| [2506.07177](https://arxiv.org/abs/2506.07177v1) Frame Guidance | 06-08 14:54:41 | 06-10 03:02:27.000 |
| [2506.07962](https://arxiv.org/abs/2506.07962v1) Correlated Errors | 06-09 17:37:18 | 06-10 03:21:25.000 |
| [2506.06632](https://arxiv.org/abs/2506.06632v1) E2H | 06-07 02:41:54 | 06-10 02:49:27.000 |
| [2506.06884](https://arxiv.org/abs/2506.06884v1) FREE | 06-07 18:26:58 | 06-10 02:55:29.000 |
| [2506.07416](https://arxiv.org/abs/2506.07416v1) LiteVLM | 06-09 04:30:25 | 06-10 03:08:08.000 |
| [2506.07961](https://arxiv.org/abs/2506.07961v1) BridgeVLA | 06-09 17:36:34 | 06-10 03:21:23.000 |
| [2506.06472](https://arxiv.org/abs/2506.06472v1) TERAIO | 06-06 18:57:20 | 06-10 02:45:42.000 |

最后六个具名点里，Frame Guidance、Correlated Errors、E2H、FREE 的限定增量进入 §3–4；没有继续扩池。Correlated Errors 的 [ICML 正式条目](https://proceedings.mlr.press/v267/kim25e.html)是七月发表，不存在把当前正式出版日期挪入本窗的理由；没有取得具体早于 arXiv 的作者记录。

- **LiteVLM**：v1 §3–4、表 1 在 NVIDIA DRIVE Thor 记录多视角筛选、输入 token 压缩和草稿 decode 的逐阶段耗时。能够定位作者组合在其 workload 的收益，不能把视图筛选、压缩（包括已做任务适配）和 speculative head 当统一新机制；没找到由单独改变两种可选运行策略、且质量和代价配平而产生的现有设计反证。不采用组合倍率，关闭本次贡献筛选。
- **BridgeVLA**：[v1 精确 PDF](https://arxiv.org/pdf/2506.07961v1)直接提取正文 §3、§4.1–4.2 图 3；项目[作者仓](https://github.com/BridgeVLA/BridgeVLA)记 06-15 项目介绍晚于 v1 夹界。原文把点云投影成多张正交图，并以同平面的热图回投动作；图 3 实机消融关的是热图预训练，不是同预训资源下对齐/非对齐的输出表示比较，跨方法还改变训练栈。核心“投影对齐使样本效率提高”未得到单独对照，留作设计线索、按本次所需贡献不足关闭，不采用实机领先数字或能力保证。
- **Towards Efficient Multi-LLM Inference**：[2506.06579v1](https://arxiv.org/abs/2506.06579v1)完整题摘自述综述已有单次 routing 与分级 cascading、比较指标和待研方向，未提出新的预算协议、计算机制或能改变选择的反证。作者与 root 都读了精确题摘；按贡献排除，无须额外追首公开日。

## arXiv 分主题补检与停止位置

- 2026-11-23（+08:00），在原轮结构基础上补同义表达。[DataCite DOI 查询](https://api.datacite.org/dois)使用 `client-id=arxiv.content` 和 `registered:[2025-06-10T00:00:00Z TO 2025-06-10T15:59:59.999Z]`，各组使用 `titles.title` OR、`page[size]=100`、停在第 1 页；模型/多模态/系统/Agent 共返回 88/31/2/4 条计数，有跨组重叠和明显非主线条目，不当成日公开量或审阅队列。
- 模型：`large language models`、`tokenization`、`reinforcement learning`、`post-training`、`in-context learning`；多模态：`visual reasoning`、`vision-language`、`world model`、`video understanding`、`diffusion models`；系统：`expert duplication`、`expert parallelism`、`paged attention`、`KV-cache`、`GPU inference`、`serving large models`、`speculative sampling`、`GPU kernel`、`pipeline parallelism`、`tensor parallelism`；Agent：`agent memory`、`agentic memory`、`tool use`、`collaborative agents`、`retrieval augmented`、`retrieval-augmented`。
- `cs.DC/AR/OS/PF/PL` 原始 Atom Query 尝试 `submittedDate:[202506061800 TO 202506091800]` 加 `speculative decoding/expert parallelism/LLM serving`，`max_results=2`，10s 超时无响应；不当成已读空列表。补查只核了这条查询、上述四页与各具名 v1，不声称恢复逐日官方公告列表。Model/HF 有限题名补线含申报分类跨 `cs.AI/LG/CL/CV/MA/AR` 的材料；日期逐项按合同复算。
- 续查 [cs.DC](https://arxiv.org/list/cs.DC/2025-06?skip=0&show=2000)、[cs.AR](https://arxiv.org/list/cs.AR/2025-06?skip=0&show=2000)、[cs.OS](https://arxiv.org/list/cs.OS/2025-06?skip=0&show=2000)、[cs.PF](https://arxiv.org/list/cs.PF/2025-06?skip=0&show=2000)、[cs.PL](https://arxiv.org/list/cs.PL/2025-06?skip=0&show=2000) 官方月页，对可恢复的 ID 体 `2506.06295–2506.08013` 仅按 LLM/语言模型、attention、expert parallel、KV-cache、speculative decoding、GPU、Transformer、serving 定向查标题；范围不是窗内公告明细，延迟登记/早稿仍走独立日期核。相应月页含 312/149/21/65/61 个 `<dt>/<dd>` 记录，不以它们为当天论文计数。`2506.06472` 同现 cs.DC/cs.PF 已去重纳入 TERAIO；`2506.06579` cs.DC 是多 LLM 路由综述，题摘排除；`2506.07126` 是芯片设计 DRC 违规检测，按明确领域应用排除，未补日期。`cs.OS/cs.PL` 所测 ID 范围未出现这些词对应条目，不主张全月、全系统零覆盖。
- 代表性排除：[2506.06704](https://arxiv.org/abs/2506.06704v1)是动态/参数 RAG 教程，不提出新机制与因果评价；[2506.07820](https://arxiv.org/abs/2506.07820v1)将验证过的经验转成并行指南、再逐步聚合，题摘的性能与消融不区分额外搜索/多路径计算的贡献，具体同预算条件待判，不因工作流/名字本身收录。

## 每日机构切片

以下记录确切目录、查到的邻年/邻日（不补造时区）和未复原范围。除实际命中项外，官方入口定点域名检索限 `after:2025-06-08 before:2025-06-12`，主题为 LLM、multimodal、inference、agent、release；搜索为补线，不以空结果替代目录。GitHub 日期补查用 `api.github.com/search/repositories?q=org:<org> created:2025-06-09..2025-06-11` 第 1 页、`per_page=30`；返回 `MoonshotAI`、`deepseek-ai`、`XiaomiMiMo`、`MiniMax-AI` 和 `zai-org` 各 0、`ByteDance-Seed` 1（SeedVR，created `2025-06-10T10:41:54Z`）。它不是旧项目的 release 或可见性记录。

| 来源 | 已检查的具体区间与边界 |
| --- | --- |
| OpenAI | [官方 RSS](https://openai.com/news/rss.xml) 1,422 条，逐条将 RFC822 `pubDate` 转 `+08:00`，06-09～11 唯一 `2025-06-09T18:00:00+08:00`；RSS 无 06-10 新条，不能排除老页更新，另在 [Model Release Notes](https://help.openai.com/en/articles/9624314-model-release-notes)定点核 06-10 o3-pro 并排除。初始 [Research Index](https://openai.com/research/index/)及 `?page=20` 仍只读到 2026，改用 RSS 恢复历史。 |
| Anthropic | [Research 历史 JSON](https://www.anthropic.com/listing/research/default/6) `posts=24`，09-17→04-18，所测当窗附近相邻条目的 `publishedOn` 为 06-13 / 05-29；`default/5`、`default/7` 确认不跨本窗另页。`team-engineering/1,2` 在 06-13 后接 04-18，`team-alignment/1,2` 06-16 后接 04-24，`team-interpretability/1` 覆盖 2026-07→2023-10（页内无 2025-06），逐一核 `publishedOn`；[Alignment 历史索引](https://alignment.anthropic.com/)六月三条中，[Why Do Some Language Models Fake Alignment](https://arxiv.org/abs/2506.18032) v1 直到 06-22 提交，[Unsupervised Elicitation](https://alignment.anthropic.com/2025/unsupervised-elicitation/)原 HTML `data-published="June 11, 2025"`、该技术稿到 06-11 才提交；[Cost-Effective Constitutional Classifiers](https://alignment.anthropic.com/2025/cheap-monitors/)只取得月份级索引，无原文日级字段、亦不在所查 Research 分页中。只有该文带日级的初版作者公告、公开快照或官方 CMS `publishedOn` 可重开。06-11 AWS 合规审批不作研究机制稿。 |
| Google AI | [DeepMind Blog p7](https://deepmind.google/blog/page/7/)定位 2025 June 段；[DeepMind Publications p2](https://deepmind.google/research/publications/page/2/)实际相邻为 06-20 AuPair 与 06-01 理论稿；[Google Research 六月目录](https://research.google/blog/2025/06/)有关主题在 06-06 Trip Planning 与 06-25 MUVERA 相邻。按既有用户停止不查询 `FDruZlKWUb`；公开列表的范围不改这一保留。 |
| Meta FAIR | [Publications p8](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=8) 定位本窗附近，实际检查 06-10 标记的 V-JEPA 2/MVP 两条与同次发布，见上；旧 `05-14 UMA` 属暂缓的科学主题，不作进入候选的替代。 |
| DeepSeek | [Transparency Center](https://deepseek.com/en/transparency/)模型时序与 [API 更新史](https://api-docs.deepseek.com/updates/)补证 05-28 R1-0528 至 08-21 V3.1；GitHub `deepseek-ai/DeepSeek-R1`、`deepseek-ai/DeepSeek-V3` 两仓分别在 06-27 08:39:13Z / 08:46:37Z 有 `v1.0.0` release，邻近区间无 06-10 release（`releases?per_page=100`，取 05-27～07-01 ）。不等当日每个已有 repo 的普通提交审计。 |
| Moonshot | 按原 [Kimi Research](https://www.kimi.com/en/blog/)可见 04-26 与 06-17/20 邻近、[平台博客](https://platform.kimi.com/blog)目录补线；`MoonshotAI/Kimi-VL` `releases?per_page=100` 在 05-27～07-01 无发行 tag，GitHub 新项目查询当窗附近无。当前目录没有据此证实非 GitHub 的另一研究披露。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research)首页初始 SSR 读到 2025-12-09、`nextPage=2,hasMore=true`。根据公开“查看更多”请求的 `page` 参数，[第 2 页](https://www.zhipuai.cn/zh/research?page=2)与 [第 3 页](https://www.zhipuai.cn/zh/research?page=3)实核服务端载荷均 `hasMore=false`，可见数据最低 2025-12-07；[发布页](https://docs.z.ai/release-notes/new-released)只显示近期版本，[zai-org/GLM-V](https://github.com/zai-org/GLM-V)明记 07-01 GLM-4.1V-9B-Thinking 首发。需 06-10 可定位的官方历史目录、发布记录或原文，不能宣布零命中。 |
| ByteDance Seed | [论文官方 JSON](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=true&count=20&page_token=20) 与 [Blog JSON](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=true&count=20&page_token=20)，`x-tt-locale: US`，核 token 0、20、40 夹住目标窗，并用 60 检验停止边界；论文 token20 返回 20 条、按 `ArticleMeta.PublishDate` 转 BJT 跨 06-20→05-20，无 06-10 条目。Blog token20 返回 18 条、06-18→02-12，`PublishDate=1749484800000` 为北京时间 06-10 的 [CVPR 汇总](https://seed.bytedance.com/en/blog/meet-seed-at-cvpr-2025-12-papers-accepted-and-2-talks)，不是论文首发；Seedance Blog `2025-06-10T16:00:00Z` 则为 BJT 06-11。`ByteDance-Seed/Seed1.5-VL` 邻近区间无发行；SeedVR 仓 06-10 创建但 Releases API 空。独立题稿 [SeedVR2 v1](https://arxiv.org/abs/2506.05301v1)／[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2506.05301) 06-05 17:51:05Z（Thu EDT cutoff 前）提交、06-06 02:05:07Z 登记，arXiv 公告 BJT 06-06，不将创建算本窗首次公开或推断发版权重。 |
| Baidu ERNIE | [博客 p2](https://ernie.baidu.com/blog/zh/page/2/)历史尾的 06-30 4.5 有 [GitHub release](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100) 对应：`ernie-4.5` 发布 `2025-06-30T01:15:24Z`，是 05-27～07-01 该 API 切片唯一 release。更早的官方公开研发稿目录不从 repository 2019 创建日推断。 |
| Xiaomi MiMo | [研究官网](https://mimo.xiaomi.com/)邻近 06-04 MiMo-VL，`XiaomiMiMo/MiMo` 与 `XiaomiMiMo/MiMo-VL` 的 `releases?per_page=100` 在 05-27～07-01 无 tag 发布，org 创建切片没有新增项目。限该站相关模型页和这两个 release 入口。 |
| MiniMax | [中文研究](https://www.minimax.cn/blog)公开当前列表的早端 01-15 MiniMax-01、邻接 10-27 M2；[英文 Research](https://www.minimax.io/blog)原响应可提取最早 10-27，[Agent Tech Blog](https://code.minimax.io/docs/techblog)未提供本窗活动证据。中英文 `/blog`、`/news` 加 `?page=2` 均 HTTP 200，但无更早可见研究条目（Blog 日期块与初页相同），两域 sitemap 亦不提供本窗历史版本。中英文具名 [M1](https://www.minimax.cn/news/minimaxm1)、Hailuo 02、[Agent](https://www.minimax.cn/news/minimax-agent)发布分别 06-16/18/19，`MiniMax-M1` GitHub 仓窗后创建；Hailuo 原文嵌套的 06-10 partnership 内容不含技术发布，关闭。需官方 06-10 日期档或该时段具体技术原件才扩大断言，不把复核过的邻近发布补成当日零命中。 |

## 独立回查事实

- `root（独立分项证据）`：MiniCPM4 与 OneIG-Bench 已独立回读，前七项原记录未变继续复用。新增 10 项 root 分两批检查正文、表格与边界，通过后要求 Graph-KV 表 2 归属修正，MoQAE 不把通用环境写成 Table 5 的确切 workload，修正已入日报。Fixing It in Post、Canonical Autoregressive Generation、Mimicking or Reasoning 独立回读通过；最后四项也回读图 4 的局部解码和代价、错误条件分母及判分机制、课程表 2 的反侧、FREE 的参数量比例代理；26 项独立分项通过不代替整日复核。
- `resume_june11（Ch11 非作者写后复核）`：实际回读[两段新增、前后相邻论证](../../../../../books/part-02-model/11-tokenizer.md#分词路径与模型概率不是同一件事)和 v1 §2.6、§3.1–3.2、§4、附录 A/B/F。通过：相对概率比、支持、构造训练及字节/EOS 的边界准确，前接字符串路径计量，后接改变条件模型的 latent 路线，未增加第二 owner 或宣称采样质量已过。此非日报 DAY/FINAL。

## 续跑停点

- 独立复核 `june11_day_final` 已核 TERAIO v1 及 DOI、实际机构切片与代表排除，并做 Ch11 写后反审；27 项证据与日级验收结论见[日报 §6](../../11/README.md#6-复核)。旧 `RESEARCH_20261122` 的普通停点已处理，由本节与[日报 §5](../../11/README.md#5-缺口与下一步)承接；不重复执行。
- 外部材料缺失的 MiniMax、Z.ai 日窗档、`cheap-monitors` 日级来源、Diffuse Everything 早稿以及两个停查项，各按日报 §5 的具名条件定点重开；Apple 同文已由档案佐证为窗外，不属于本窗的缺件。`2506.07820` 不因工作流重新命名而重开，只有出现具体同预算对照才改变处置。
