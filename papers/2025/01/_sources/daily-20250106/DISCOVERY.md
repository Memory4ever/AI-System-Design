# 2025-01-06 Daily 来源记录

窗口为 2025-01-05 北京时间自然日；UTC 查询区间为 `[2025-01-04T16:00:00Z, 2025-01-05T16:00:00Z)`。检查执行于 2026-12-02 09:41（UTC+08:00）。以下只来自当窗或用于夹逼本窗的近邻入口，未读取 Weekly 的候选、评分或摘要。

## arXiv 公告与检索边界

1. 用 [2025-01-06 固定版官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)核公告时钟。美东周五、周六不排常规公告；周日公布批次为 20:00 EST，即 1 月 6 日 01:00 UTC / 09:00 BJT。本窗在美东落在 1 月 4 日 11:00 到 1 月 5 日 11:00（上界排除），不覆盖这次首版或替换公告。日历没有给出该段特殊加发批次；公告日不是提交日。
2. [DataCite 登记 API](https://api.datacite.org/dois)用 `prefix:10.48550 AND registered:[2025-01-04T16:00:00Z TO 2025-01-05T16:00:00Z}` 查询，`page[size]=1`，`total=0, totalPages=0, page=1`。原样保留这个登记时间字段，它不是论文的实际公开时刻。
3. 同一前缀下，再以 `subjects.subject` 精确标签 OR 限 12 分类：`Computation and Language (cs.CL)`、`Machine Learning (cs.LG)`、`Distributed, Parallel, and Cluster Computing (cs.DC)`、`Artificial Intelligence (cs.AI)`、`Computer Vision and Pattern Recognition (cs.CV)`、`Robotics (cs.RO)`、`Hardware Architecture (cs.AR)`、`Programming Languages (cs.PL)`、`Operating Systems (cs.OS)`、`Performance (cs.PF)`、`Information Retrieval (cs.IR)`、`Multiagent Systems (cs.MA)`。对每个下列主题分别增加 `titles.title:"term"` OR 子句，均使用 `page[size]=100`，首请求均为 `total=0, totalPages=0, page=1`，无下一页。

| 主题 | 标题查询项（OR） | 返回及停止 |
| --- | --- | --- |
| 模型与训练 | language model、foundation model、Transformer、mixture of experts、tokenizer、pretraining、distillation、reinforcement learning、context window、neural memory | 0，首请求 |
| 多模态 | multimodal、vision-language、world model、vision language action、diffusion transformer、video generation、visual tokenizer | 0，首请求 |
| 训练与推理基础设施 | inference、GPU、serving、attention、KV cache、quantization、sequence parallelism、kernel、state space model、accelerator | 0，首请求 |
| Agent 与评测 | agent、tool use、tool calling、retrieval、RAG、benchmark、verifier、language model evaluation、memory | 0，首请求 |

正对照只平移到下一北京时间自然日，并只用 cs.CL 限制：`registered:[2025-01-05T16:00:00Z TO 2025-01-06T16:00:00Z}`、`page[size]=1`，得 29 条登记身份；第 1 条 [2501.01741](https://api.datacite.org/dois/10.48550/arxiv.2501.01741)原登记为 `2025-01-06T02:19:04.000Z`，登记方 `arxiv.content`、状态 `findable` 经首批独立校准核对。该行只为查询与时区对照，未判论文的全球首公开，也未在本窗评价该论文。

修订补检：[OAI ListRecords](https://oaipmh.arxiv.org/oai?verb=ListRecords&from=2025-01-05&until=2025-01-05&metadataPrefix=arXivRaw&set=cs)的 `from=until=01-05` 限 UTC 自然日的 `datestamp`（记录最后修改日期），返回 `noRecordsMatch`，没有下一页，不是取回一份北京时间整窗的历史公告。请求 [cs.CL 当月官方分类目录](https://arxiv.org/list/cs.CL/2025-01?skip=0&show=25)首 25 条，只确认当前用月聚合、不能直接恢复目标日；[历史 catchup](https://arxiv.org/catchup/cs.CL/2025-01-04?showAbstracts=1)返回 HTTP 400。没有把整月目录或后面一个公告日转换成逐条待筛清单。官方规则覆盖首版、替换和撤回批次；仍不据此排除非常规或被后续元数据覆盖的具名历史事件。

## 机构来源的日期哨兵

- **OpenAI**：[RSS](https://openai.com/news/rss.xml)全部 1,434 条，`pubDate` 原值先按声明的时区解析，再转北京时间。邻接条目为 2024-12-27T08:00:00+08:00 的组织治理和 2025-01-14T17:00:00+08:00 的董事会公告；[研究索引](https://openai.com/research/index/)当前页辅助定位，不由其推出历史查全。
- **Anthropic**：[Research](https://www.anthropic.com/research)与[News](https://www.anthropic.com/news)读取序列化的 `publishedOn` 日期值，分别得到 63 和 97 个不同日期值（不是当期条目数）。研究页近邻 2024-12-19、2025-02-10；新闻页 2024-10-22、2025-02-14，研究/新闻可枚举切片均未见 1 月 5 日。现代切片不证明第三方合著正文的可见性。
- **Google / DeepMind**：[当年一月 Blog](https://research.google/blog/2025/01/)列 01-16、01-22、01-23 三项；[DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/)在 12-31 和 01-08 的日期卡片之间无条目。Google Research 年筛不等于可追回的日级公开列表。用户停查的 Google/OpenReview 指定家族、其镜像及替代源均未检索或打开，不据其他列表替其做处置。
- **Meta / FAIR**：[Blog 11 页](https://ai.meta.com/blog/?page=11)可见 12-20 最后一列常规卡片，[12 页](https://ai.meta.com/blog/?page=12)顶部常规卡片从 01-08 开始；页面内夹有日期不同的补卡，另看实际所列日期而非只依赖页序。01-08 为医疗应用报道，已可按原标日期判窗外，不把领域题名或日期当成对新模型机制的评价。
- **Qwen**：官方博客[第 4 页](https://qwenlm.github.io/page/4/)和[第 5 页](https://qwenlm.github.io/page/5/)标题条目中，最近末行和首行为 01-14、12-25；原页 `title` 日期字段带 `+0800`，没有目标日的博客日期。
- **DeepSeek**：[变更列表](https://api-docs.deepseek.com/updates/)的 2024-12-26 与 2025-01-20 项相邻。[官方 V3](https://github.com/deepseek-ai/DeepSeek-V3)与 [R1](https://github.com/deepseek-ai/DeepSeek-R1)作为具名身份。官方 GitHub 仓库检索用 `org:deepseek-ai created:2024-12-20..2025-01-20`、`per_page=30`，`total_count=2, incomplete_results=false`；仓库创建只是索引线索，不能代替模型事件。
- **Kimi**：[博客首页](https://platform.kimi.com/blog)可见正文卡片的最近上下界为 2024-09-02、2025-02-17；[开放平台发布记录](https://platform.kimi.com/blog/posts/changelog)的 2024-12-02 与 2025-01-13 两段相邻，[Kimi-k1.5](https://github.com/MoonshotAI/Kimi-k1.5)为具名窗外仓库。GitHub 同期查询 `org:MoonshotAI created:2024-12-20..2025-01-20`、`per_page=30`，仅一条，原 `created_at=2025-01-19T15:42:57Z`，并非报告公开证明。
- **Z.ai**：[Research](https://www.zhipuai.cn/zh/research)当前版找到 15 个可见日日期，始于 2025/12/09；[发布说明](https://docs.z.ai/release-notes/new-released)可抽出的最早日期为 2025-09-30；[官网大事记](https://www.zhipuai.cn/zh/about)列 2024 年 12 月 GLM-Zero Preview 和 2025 年 3 月 AutoGLM 沉思。GitHub 查询 `org:zai-org created:2024-12-20..2025-01-20`、`per_page=30`，仅 [ComplexFuncBench](https://github.com/zai-org/ComplexFuncBench)（`created_at=2025-01-16T11:32:30Z`）。这些都不补上 1 月 5 日日级目录。
- **百度**：从[中文入口](https://ernie.baidu.com/blog/zh/)转 [Research 归档](https://ernie.baidu.com/zh/research/)；[PaddlePaddle/ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)页面可见 2025-06-30，无目标日版本。[千帆 2025 年 1 月变更历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025年1月)由该月标题读到 2024 年 12 月标题：18 行中没有 01-05；靠近窗口的是 01-03 SDK 新支持 Qianfan-Agent-Speed-32K 等接口，以及 01-07 SDK 新支持用户记忆的控制字段和私有算力资源接口。01-03 行清楚写模型发布系 01-02；发布日期、SDK 支持日期均不挪到本窗。
- **MiMo**：[小米报告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)将首个开源 MiMo 推理模型定于 2025 年 4 月；[官方仓库](https://github.com/XiaomiMiMo/MiMo)页面中的仓库创建时间是 `2025-04-26T09:31:17Z`，只作一致性检查。该具名研究流不适用，非对小米整体研究的断言。
- **MiniMax**：[英文](https://www.minimax.io/blog)、[中文](https://www.minimax.cn/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)当前可见目录不能形成跨窗的旧日切片。题名定点确认视频族 [S2V-01](https://www.minimax.io/news/s2v-01-release) 标 01-10、[I2V-01-live](https://www.minimax.io/news/i2v-01-live-release) 标 01-12，语言/多模态族 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 标 01-15；GitHub 限时查询 `org:MiniMax-AI created:2024-12-20..2025-01-20`、`per_page=30`，仅见 MiniMax-01（创建 `2025-01-14T15:43:28Z`）。报告正文不把仓库创建与官方新闻日期合为一个字段，也不往回补 01-05。

## Seed 年筛边界

查询官方 `https://seed.bytedance.com/api/get_article_list_v2`，头 `x-tt-locale: US`，每次 `page_token=0&count=20`。以 `ArticleMeta.PublishDate` 毫秒值排序后，按北京时间自然日比较。四个实取首批均返回 `has_more=true, next_page_token=20`；每组日期方向已在首批核实，窗口被两年度边界夹住，不继续翻无关日期。

| article_type 和分组 | 实返回 / 目录 total | 邻近项 ID、原字段与北京时间 |
| --- | --- | --- |
| 1 论文；2024 降序 | 19 / 52 | 274：`1734537600000` → 2024-12-19 |
| 1 论文；2025 升序 | 19 / 94 | 178：`1736784000000` → 2025-01-14 |
| 2 Blog；2024 降序 | 2 / 31 | 2450：`1733932800000` → 2024-12-12 |
| 2 Blog；2025 升序 | 17 / 45 | 2458：`1736092800000` → 2025-01-06 |

代表性边界排除：ID 2458 是 ICLR 2025 Workshop 的征稿，目录日 01-06 落窗外，核心说明只开投稿渠道，不是已公布会议论文或新技术机制；不据此触发本窗会议扫描。ID 178 是单步视频生成研究，其目录日窗外，只作为日期边界；未在本窗审稿或把目录日升级为 v1 首公开日。

## 初筛与校准范围

没有确认落窗的首公开或实质修订需要进入贡献评分。首批独立校准核对 arXiv 当期排程、2501.01741 邻日正对照和代表性目录边界（Seed、Qwen、DeepSeek），认可不前移；当期公告证据的限制继续保留。百度、Meta、MiniMax 等随后完成的来源边界及停查/隔离项待最终独立复核。无源外 Weekly 尝试，无 Books 修改。除停查的 OpenReview 线索外，未见实际按需触发。
