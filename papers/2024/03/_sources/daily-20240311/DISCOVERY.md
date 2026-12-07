# 2024-03-11 Daily 来源记录

窗口为北京时间 2024-03-10 自然日（UTC `[2024-03-09T16:00:00Z, 2024-03-10T16:00:00Z)`），2026-12-03 北京时间重建。不把近邻条目或后来版本作为当天候选。

## arXiv：周日批次不落入本窗

- [公告规则](https://info.arxiv.org/help/availability.html)及[历史规则版本](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：新稿、替换、撤回和 cross-list 走常规公告过程。纽约 2024-03-10 改为夏令时；本窗从纽约 03-09 11:00 EST 到 03-10 12:00 EDT（不含右端）。纽约 03-10 20:00 EDT 是 03-11 00:00Z / 北京 03-11 08:00，已越窗。
- [历史原榜 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240309160000&to=20240310155959&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cstatuscode)返回 100 个 HTTP 200 捕获时间（首 `20240309160233`，末 `20240310154920`）。取本窗 [03-10 00:03 UTC](https://web.archive.org/web/20240310000352id_/https://arxiv.org/list/cs/new)和 [15:49 UTC](https://web.archive.org/web/20240310154920id_/https://arxiv.org/list/cs/new)：`cs/new` 的 New、Cross-lists、Replacements 均标 Fri 8 Mar；窗后 [03-11 04:03 UTC](https://web.archive.org/web/20240311040328id_/https://arxiv.org/list/cs/new)三栏已标 Mon 11 Mar。100 是快照数，不是公告或论文数。
- [DataCite 本窗](https://api.datacite.org/dois?client-id=arxiv.content&state=findable&query=registered%3A%5B2024-03-09T16%3A00%3A00.000Z+TO+2024-03-10T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1)固定 `client-id=arxiv.content,state=findable`，精确到毫秒的闭区间，`meta.total=0,totalPages=0` 且空数组。[北京 03-08](https://api.datacite.org/dois?client-id=arxiv.content&state=findable&query=registered%3A%5B2024-03-07T16%3A00%3A00.000Z+TO+2024-03-08T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1)同查询为 810，[北京 03-11](https://api.datacite.org/dois?client-id=arxiv.content&state=findable&query=registered%3A%5B2024-03-10T16%3A00%3A00.000Z+TO+2024-03-11T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1)为 770。这里只作日切旁证，不能用登记量代替版本事件、搜索召回或站外首次公开。
- 因无当窗常规公告，不把周五或次班上的 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 送入全量题摘队列。机构页具名稿件仍单独核对；本窗没有核实可归入的 arXiv 候选。

## 每日机构来源的有界检查

仅查模型机制、训练/推理系统、多模态和 Agent；搜索命中回到原机构页面或精确作品，未命中不是目录原件。

| 来源 | 实际入口、界限与筛选 |
| --- | --- |
| OpenAI | [Research](https://openai.com/research/) → [Research Index](https://openai.com/research/index/)，补 `site:openai.com/index`、March 2024、03-08～03-13、研究/模型。[03-08 治理报告](https://openai.com/index/review-completed-altman-brockman-to-continue-to-lead-openai/)和 [03-05 文章的 03-11 更新](https://openai.com/index/openai-elon-musk/)分别是董事会治理与案件程序更新，不提供技术增量；03-13 新闻合作在窗外。 |
| Anthropic | [Research](https://www.anthropic.com/research)和[同期 News 历史回退](https://www.anthropic.com/news?subjects=alignment)，日期序列 [03-13 Haiku](https://www.anthropic.com/news/claude-3-haiku)→[03-04 Claude 3](https://www.anthropic.com/news/claude-3-family)→02-29，已越窗。 |
| Google AI | [DeepMind Research](https://deepmind.google/research/)、[Publications](https://deepmind.google/research/publications/)、[Google Research Publications](https://research.google/pubs/)；官网窄搜 03-08～03-13、训练/Agent/多模态，[Google Research 月档](https://research.google/blog/2024/03/)近窗 03-11 Chain-of-table→03-08；[03-11 DeepMind 条目](https://deepmind.google/research/publications/41182/)及 [03-13 SIMA](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/)均不在本窗。 |
| Meta / FAIR | [研究页](https://ai.meta.com/research/)→[出版列表](https://ai.meta.com/research/publications/)，官方域定点查 03-08～03-12、FAIR/开放模型/表示学习；[3 月新闻档](https://about.fb.com/news/2024/03/)近窗 03-14→03-04，[V-JEPA 原文](https://ai.meta.com/blog/v-jepa-yann-lecun-ai-model-video-joint-embedding-predictive-architecture/)官网日期 02-15。未把只有月份的机构材料算作当日机制。 |
| Qwen | [Blog](https://qwenlm.github.io/blog/)按页至日期边界；第 7 页最低 04-25，[第 8 页](https://qwenlm.github.io/blog/page/8/) `04-16 → 04-02 → 03-28 → 02-04 → 01-25`，在此停止；[RSS](https://qwenlm.github.io/blog/index.xml)确认近邻 [03-28 MoE](https://qwenlm.github.io/blog/qwen-moe/)和 [02-04 Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/)。 |
| DeepSeek | [官网](https://www.deepseek.com/)、[DeepSeek-VL  Release 栏](https://github.com/deepseek-ai/DeepSeek-VL#2-release)与 [论文 v1](https://arxiv.org/abs/2403.05525v1)。仓库标 03-11 模型家族发布；论文 v1 提交于 03-08 18:46Z，03-11 历史原榜出现原稿且 [arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2403.05525)登记 03-11 01:48:11Z，两条事件均不是本窗。 |
| Moonshot / Kimi | [Blog](https://platform.kimi.com/blog)和[平台更新](https://platform.kimi.com/docs/changelog)现行档未达当日；官方域定点查 2024-03、长文本和发布。GitHub 仓库查询 `q=org:MoonshotAI created:2024-03-08..2024-03-12`、`per_page=5`、`incomplete_results=false`，仅 [Koishi 插件](https://github.com/MoonshotAI/koishi-plugin-moonshot-api)，索引创建时间 03-08 05:13:32Z，库页创建字段更早，均在窗外。README 仅为 API 适配，[窗口主线查询](https://github.com/MoonshotAI/koishi-plugin-moonshot-api/commits/master/?since=2024-03-10&until=2024-03-11)为空且无后页。保留当窗公告档缺口。 |
| 腾讯混元 | 暂停，未访问入口或替代来源。 |
| 智谱 | [中文 Research](https://www.zhipuai.cn/zh/research)和[英文 Research](https://www.zhipuai.cn/en/research)可读响应当前最早字段 2025-12-08；[更新栏](https://docs.z.ai/release-notes/new-released)不达 2024。用 March 2024、ChatGLM、CogView 定点回查，[CogView 仓](https://github.com/zai-org/CogView4)、ChatGLM3 代码未见当日具名事件；同形状 `org:zai-org` 返 0（`incomplete_results=false`）只反映现存库创建，历史档仍有缺口。 |
| ByteDance Seed | [论文](https://seed.bytedance.com/en/public_papers)、[Research Blog](https://seed.bytedance.com/en/blog_list/frontier-research)及下表 API；同形状 `org:ByteDance-Seed` 仓库查询 0（`incomplete_results=false`），只反映现存库创建。 |
| 百度 ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)当前是近期内容；官方域补查 [千帆历史台账](https://cloud.baidu.com/doc/qianfan/s/tmh4stryt)近窗 `2024.03.13日更新 → 2024.02.28日更新`，至早端停止；[ERNIE release](https://github.com/PaddlePaddle/ERNIE/releases)首项是 2025-06-30 ERNIE 4.5。不据此排除所有产品动作。 |
| 小米 MiMo | [MiMo](https://mimo.xiaomi.com/)、[同名官方仓](https://github.com/XiaomiMiMo/MiMo)与[小米财报第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认同名首个开源推理模型在 2025 年 4 月出现；不适用仅限注册系列。 |
| MiniMax | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)、[正式组织仓](https://github.com/MiniMax-AI)及日期限定官网搜索。发行人[里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)给 abab6 为 2024 年 1 月，不替代逐日档。同形状仓库搜索 API 403，搜索页面未返回可验证结果计数，没有据此写零。 |

### Seed API 分页

[官方接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)固定 `publish_year=2024,count=20,order_desc=true`，用英文网页语言头 `x-tt-locale: US`，只改 `article_type` 与 `page_token`；计数取实际 `sub_article_list`，`ArticleMeta.PublishDate` 毫秒转北京时间。

| 目录 | 页标、停止点与差额 |
| --- | --- |
| 论文 `article_type=1` | 0/20/40 各 19/18/10，最后 `has_more=false`、`next_page_token=""`；自报 52、实返 47。末页已从 03-10 越过 03-02 到 01-19。 |
| Blog `article_type=2` | 0 页 2 个（12-12 联合实验室、10-11 联合研究中心），20 页无 `sub_article_list`、`has_more=false`、`next_page_token=""`；自报 31、实返 2，两项均窗外。 |

唯一 03-10 标签 [Painting with Words](https://seed.bytedance.com/en/public_papers/painting-with-words-elevating-detailed-image-captioning-with-benchmark-and-alignment-learning)，ID 220、`PublishDate=1710000000000`（2024-03-09 16:00 UTC / 北京 03-10）、`Journal=ICLR 2025`，标题/作者与外链 [arXiv:2503.07906v1](https://arxiv.org/abs/2503.07906v1)匹配。v1 提交为 **2025**-03-10 22:53:56 UTC，[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.07906)的 `arxiv.content` 登记在 2025-03-12 02:21:43Z，[ICLR 2025 正文](https://proceedings.iclr.cc/paper_files/paper/2025/file/c6af791af7ef0f3e02bccef011211ca5-Paper-Conference.pdf#page=1)确认身份。完整题摘有细粒度 caption 评价/对齐增量；未发现 2024 标签对应独立技术事件或同期原件，不据冲突字段入选。差额保留在日报 §5。

## 按需触发：llama.cpp

[主线提交列表](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-10&until=2024-03-11)的 `react-app.embeddedData.payload.commitsRefRoute.filters.pagination` 自索引 0 至 22 且 `hasNextPage=false`。页面 23 条只截 `committedDate` 转北京后为 03-10 的 3 条，并逐条核 PR timeline；不按界面日期分组回填其余。

| PR / 合入版 | 合入时钟（UTC）与筛选 |
| --- | --- |
| [#5959](https://github.com/ggml-org/llama.cpp/pull/5959#event-12065794004) / [bcebd7d](https://github.com/ggml-org/llama.cpp/commit/bcebd7dbf62fd7b293d5ed089023e4e733269c71) | 03-10 15:56:30（北京 23:56:30）；[squash patch](https://github.com/ggml-org/llama.cpp/commit/bcebd7dbf62fd7b293d5ed089023e4e733269c71.patch)提供确切运行时及示例增量。同家族 [GRIT v1](https://arxiv.org/abs/2402.09906v1)提交 02-15 12:12:19Z，[arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2402.09906)登记 02-16 02:38:38Z，v2 04-17 才提交；不重新分配论文日期。 |
| [#5950](https://github.com/ggml-org/llama.cpp/pull/5950#event-12065718127) / [2960eae](https://github.com/ggml-org/llama.cpp/commit/2960eae847f8dbde23be6d170a61bcf44ebf32de) | 03-10 15:17:44（提交时间 15:17:43）；改动是解析结束的局部规则引用校验与显式错误处理，不新增有效 grammar 的控制语义、评价边界或可靠性保证。核对纠错信号后不入池；不留触发输入或复现细节。 |
| [#5969](https://github.com/ggml-org/llama.cpp/pull/5969#event-12065647159) / [c785414](https://github.com/ggml-org/llama.cpp/commit/c78541479cf835dd9eb568ccd9a2083198a7203d) | 03-10 14:43:08；只有 Nix flake 锁文件更新，不改变模型运行、资源或评价边界。 |

邻期触发判别：[MLPerf 正式公告](https://mlcommons.org/2024/03/mlperf-inference-v4/)在 03-27，[MLSys 2024 日历](https://mlsys.org/Conferences/2024/Dates)会议在 05-13～05-16，[NSDI 2024](https://www.usenix.org/conference/nsdi24)在 04 月；[JAX changelog](https://docs.jax.dev/en/latest/changelog.html#jax-0-4-25-feb-26-2024)相邻 0.4.25（02-26）→0.4.26（04-03），[TensorRT-LLM 0.8.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.8.0)（02-29）和 [0.9.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.9.0)（04 月）的具名发布不在本窗。其余按需源无触发信号，未扫每周来源。

## 校准和恢复点

首批独立校准保留 #5959 实现，排除 #5950、#5969，Seed #220 不认定为 2024 技术事件。深度与处置见正文，日级独立终审仍待记录。外部缺口仅按[本日报 §5](../../11/README.md#5-缺口与下一步)重开，不用于正面证据。
