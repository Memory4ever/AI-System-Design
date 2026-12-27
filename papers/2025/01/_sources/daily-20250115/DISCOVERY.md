# 2025-01-15 Daily：发现与筛选记录

- 2026-12-02 10:45（UTC+08:00）启动。只有北京时间 `2025-01-14`，UTC `[2025-01-13T16:00:00Z, 2025-01-14T16:00:00Z)`；不使用旧 Weekly 的候选及结论。
- 腾讯混元整源和 Google/OpenReview `FDruZlKWUb` 家族按用户指示停查，不访问或绕查，不作为空命中，也不用于 Books、证据或覆盖结论。其余 Google 材料仅按本窗相应主题检查。

## 首批贡献校准（独立复核通过）

已读三篇具名 arXiv v1 完整题摘，当前页面未标撤回。拟继续证据审阅：

| 原始材料 | 约束 → 原文增量 → 设计取舍 | 初评分 |
| --- | --- | --- |
| [Mell v1](https://arxiv.org/abs/2501.06709v1) | 长短请求的 KV 占用随请求演进产生局部显存紧张 → 自适应迁移和在线装箱同时计入传输、重算与迁移次数 → 不能把最小 GPU 数与迁移费用分别优化。 | 2 + 2 + 2 = 6 |
| [MPCache v1](https://arxiv.org/abs/2501.06807v1) | 私密推理的密态动态选 KV 并不等价于明文快速 Top-K → 一次静态驱逐接查询感知动态选择，并让相似度近似、层级聚类、跨层复用共同削减密态选择成本 → 系统设计比较时须把选择本身算进通信和延迟预算。 | 2 + 2 + 2 = 6 |
| [FPGA Tensor-Compressed Optimization v1](https://arxiv.org/abs/2501.06663v1) | 端上更新 Transformer 被中间量与训练状态卡住 → 双向张量收缩与片上驻留共同让小模型的前后向/更新能在受限 FPGA 中执行 → 判断可行性需看收缩顺序造成的中间量与训练状态，而不是参数压缩比。 | 2 + 2 + 2 = 6 |

代表性排除/窗外复核：

- [Seed APT v1](https://arxiv.org/abs/2501.08316v1) 的对真实数据做对抗式后训练以替代多步去噪有机制增量，不能按贡献排除；官方原始提交 `2025-01-14T18:51:48Z` 已是北京时间 01-15。Seed 目录日期线索须区分独立作者早发与索引出现，待核目录原字段及作者项目、不要用品质或 arXiv 提交日假装定案。
- [Qwen 中文发布](https://qwenlm.github.io/zh/blog/qwen2.5-math-prm/) 官方日级 `2025-01-14`，英文稿扩展展示两款模型的 BoN 和首错定位；[ProcessBench v1](https://arxiv.org/abs/2412.06559v1) 在 2024 年 12 月已公开同一数据定义及主要失效证据。不能把旧论文当作本日新贡献，也不能直接排除本日的权重/实验事件；待对比精确工件和新增对照，再定准入。

## 首批日期原件

三篇 v1 位于历史[官方公告政策](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)周五 14:00 至周一 14:00（EST）提交档，最早可能公告 `2025-01-14T01:00:00Z`，北京时间 09:00。官方公告规则与[登记字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)一起约束归档自然日，不声称估得实际公告时分。

| arXiv 精确 v1 | v1 提交 UTC | 同一 DOI 的 `registered` UTC（`findable`） | 北京时间界限 |
| --- | --- | --- | --- |
| `2501.06663v1` | `2025-01-11T23:29:51Z` | [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.06663) `2025-01-14T03:38:13.000Z` | 01-14 09:00–11:38:13 |
| `2501.06709v1` | `2025-01-12T04:29:39Z` | [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.06709) `2025-01-14T03:39:25.000Z` | 01-14 09:00–11:39:25 |
| `2501.06807v1` | `2025-01-12T13:18:04Z` | [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.06807) `2025-01-14T03:41:56.000Z` | 01-14 09:00–11:41:56 |

上述仅指 arXiv v1 公告；独立作者、会议先公开的同核心正文需按具体线索另查。v2 不作为当日证据。

首批独立准入结果：`/root` 重开三篇 v1 题摘及 arXiv / DataCite 原件、复算落窗，均确认继续标准审阅；FPGA 只限端侧小模型，MPCache 仅限原设定的私密推理代价与精度，不外推安全模型。Qwen 的真正本日增量是 [Lessons exact v1](https://arxiv.org/abs/2501.07301v1) 连同 Qwen 官报及新权重，旧 ProcessBench 不重复计数；`/root` 独立核过题摘及公告，确认按 `3 + 2 + 2 = 7` 深入审阅。

## arXiv 主题检索实际停止点

[DataCite DOI API](https://api.datacite.org/dois) 使用 `client-id=arxiv.content`、`prefix:10.48550 AND registered:[2025-01-13T16:00:00.000Z TO 2025-01-14T15:59:59.999Z]`。宽切片仅用 `page[size]=1` 试接口，返回 `meta.total=1388`，并未全取或逐篇筛；它是所有学科首登元数据量，不是本日研究数。用于题目发现的四组子查询均为 `page[size]=100`，读完第 1 页（均 `totalPages=1`）；只对可能相关或标题歧义项开启完整题摘，并以 arXiv 原件和精确 DOI 联合决定日期。

| 主线 | `subjects.subject` 分类切片（OR） | `titles.title` 代表词组（OR） | 原始命中 / 停止 |
| --- | --- | --- | --- |
| 模型结构和训练 | cs.CL、cs.LG、cs.AI | language model、transformer、mixture of experts、process reward、instruction tuning、chain of thought、long context、foundation model、language modeling、model merging、reinforcement learning | 36；第 1/1 页 |
| 多模态与世界模型 | cs.CV、cs.RO、cs.LG、cs.AI | multimodal、vision language、video generation、image generation、world model、embodied、diffusion model、robot foundation、vision-language-action | 21；第 1/1 页 |
| 训练/推理系统 | cs.DC、cs.AR、cs.PL、cs.OS、cs.PF、cs.LG | language model、KV cache、attention kernel、foundation model、GPU kernel、distributed training、model parallel、LLM serving、GPU scheduling、accelerator、speculative decoding | 6；第 1/1 页 |
| 检索与执行 | cs.IR、cs.MA、cs.AI、cs.CL | agentic、language model agent、tool use、tool learning、retrieval augmented、model driven、language agent、multimodal agent、multi-agent | 9；第 1/1 页 |

主题查询以标题为发现条件，标签会产生噪声及重叠（如将车流预测带进系统切片）；不由关键词决定是否入选。它不恢复历史公告中的修订、撤回、纠错，也不覆盖只有摘要后出现的罕见术语。在首批准入校准之后继续基于直接 v1 原件做语义与日期判断。

## 代表性排除与恢复线索

| 线索 | 处置 |
| --- | --- |
| [ChatGPT Scheduled Tasks 历史发布日志](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) | 官方日志日期 `January 14, 2025`，核心说明是一次或重复计划、面向部分套餐 beta。没有披露重试幂等性、交付语义、状态一致性或故障隔离对照；现行帮助页不能倒灌为上线时的契约。不因 Agent 名词入选。 |
| [Meta AI Blog 第 12 页](https://ai.meta.com/blog/?page=12) 1 月 14 日 Saama 案例 | 标题与摘要指向既有 Llama 在个性化医疗/临床流程的使用，不是公布 Llama 架构、后训练机制或新系统边界。项目明确暂缓科学应用，不为其正文细节拓宽范围。 |
| [Shake-VLA v1](https://arxiv.org/abs/2501.06919v1) | 读完题摘：瓶体/标签识别、转录、LLM 指令与抓取/液体量估计拼装到双臂调饮任务。题摘新增的是专用设备和流程演示，未显示可修正通用 VLA 行动或反馈边界的独立证据。 |
| [Multi-Agent Collaboration Mechanisms v1](https://arxiv.org/abs/2501.06322v1) 与 [Lifelong Learning of LLM Agents v1](https://arxiv.org/abs/2501.07278v1) | 完整摘要分别给出协作主体/拓扑/协议分类和感知—记忆—行动路线图；分类/综述不等于新执行、状态所有权或故障条件的证据。 |
| [Guided Code Generation v1](https://arxiv.org/abs/2501.06625v1) | 题摘报告将生成拆成受引导的步骤并与单次生成对比，仅据此不能区别拆解机制与更高调用预算，也未显示新的错误归因或状态/权限保证；在核心流程定点检查后再确定。 |
| [TiEBe v1](https://arxiv.org/abs/2501.07482v1) | 完整摘要给出时变/各地区事实集合与回忆偏差；候选判断取决于能否把时间窗口与题目群组成分离，可定点核对构造及评测，不按排行榜增补。 |
| [Seed APT 目录条目](https://seed.bytedance.com/en/public_papers/diffusion-adversarial-post-training-for-one-step-video-generation) | Seed 存档 `PublishDate=1736784000000` 写目录归属 01-14，条目外链指同一 arXiv ID，未提供另一同核心正文；arXiv v1 提交为 `2025-01-14T18:51:48Z`，同 DOI `registered=2025-01-15T02:51:50.000Z`，arXiv 公告限定 01-15 BJT。目录元字段及目录更新不能证明首发正文。 |

## 追加日期和版本

以下每项记录 arXiv exact v1 的唯一提交原字段与同一 DOI 登记。登记主体 `arxiv.content`、状态 `findable`，未使用 `created`。均在同一 1 月 13 日 20:00 EST 批次档的最早界 `2025-01-14T01:00:00Z` 后登记，全部可能区间留在 1 月 14 日（北京时间）。

| 具名 v1 原件 | v1 提交 UTC | 精确 DOI 登记 UTC |
| --- | --- | --- |
| [Lessons](https://arxiv.org/abs/2501.07301v1) | `2025-01-13T13:10:16Z` | [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.07301) `2025-01-14T03:54:52.000Z` |
| [GWT](https://arxiv.org/abs/2501.07237v1) | `2025-01-13T11:35:09Z` | [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.07237) `2025-01-14T03:53:15.000Z` |
| [LEO](https://arxiv.org/abs/2501.06986v1) | `2025-01-13T00:29:55Z` | [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.06986) `2025-01-14T03:46:26.000Z` |
| [FERMAT](https://arxiv.org/abs/2501.07244v1) | `2025-01-13T11:52:55Z` | [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.07244) `2025-01-14T03:53:25.000Z` |
| [RoboHorizon](https://arxiv.org/abs/2501.06605v1) | `2025-01-11T18:11:07Z` | [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.06605) `2025-01-14T03:36:46.000Z` |
| [MiniRAG](https://arxiv.org/abs/2501.06713v1) | `2025-01-12T04:44:06Z` | [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.06713) `2025-01-14T03:39:30.000Z` |
| [MVoT](https://arxiv.org/abs/2501.07542v1) | `2025-01-13T18:23:57Z` | [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.07542) `2025-01-14T04:06:04.000Z` |
| [Motion Consistency Loss](https://arxiv.org/abs/2501.07563v1) | `2025-01-13T18:53:08Z` | [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.07563) `2025-01-14T04:06:37.000Z` |
| [Audio-CoT](https://arxiv.org/abs/2501.07246v1) | `2025-01-13T11:54:40Z` | [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.07246) `2025-01-14T03:53:28.000Z` |
| [Progressive Prompts](https://arxiv.org/abs/2501.07070v1) | `2025-01-13T05:48:32Z` | [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.07070) `2025-01-14T03:48:33.000Z` |

- Qwen 由[中文版作者发布](https://qwenlm.github.io/zh/blog/qwen2.5-math-prm/) 支持日期级 1 月 14 日。Hugging Face 的 [7B 历史](https://huggingface.co/api/models/Qwen/Qwen2.5-Math-PRM-7B/commits/main) 初始空提交 `2025-01-13T13:00:06Z`、上传目录 `2025-01-13T16:07:23Z`；[72B 历史](https://huggingface.co/api/models/Qwen/Qwen2.5-Math-PRM-72B/commits/main) 初始 `2025-01-13T12:59:59Z`、上传目录 `2025-01-13T15:59:14Z`。这些内部提交/创建字段不证明那一刻库已对外开放，也不移动有独立日期证据的论文与模型公告。同 12 月的 [ProcessBench DOI](https://api.datacite.org/dois/10.48550/arxiv.2412.06559) `registered=2024-12-10T04:21:56.000Z`，该论文既有数据定义及既有 PRM 跑分没有再算独立首发。
- MiniRAG [官方仓库 Issue #1](https://github.com/HKUDS/MiniRAG/issues/1) 原始页面公众用户提交 `createdAt:2025-01-13T16:42:29Z` 已在 1 月 14 日北京；可证明当时项目已可被公众访问，不能证明另一个更早日期同核心论文可获得。GitHub 匿名提交与 release API 涉速率限制，未把不存在输出当不存在历史。
- Mell 的 [HKUST 机构版本记录](https://researchportal.hkust.edu.hk/en/publications/mell-memory-efficient-large-language-model-serving-via-multi-gpu-/) 指 INFOCOM 会议 5 月、出版日期 7 月 1 日；不是 arXiv v1 的前置发布。FPGA 的作者站可见的是 [TCAD 正式稿](https://web.ece.ucsb.edu/~zhengzhang/journals/2025-TCAD-on-FPGA-tensor-transformer.pdf)，未见更早同核心稿；MPCache 后续 NeurIPS 论文和现行仓库不替代本日 v1。精确题名和作者入口补查未发现可改变三项日期的原件。
- [Microsoft Research](https://www.microsoft.com/en-us/research/publication/imagine-while-reasoning-in-space-multimodal-visualization-of-thought/) 给 MVoT 月级 `January 2025`，[项目仓](https://github.com/chengzu-li/MVoT) 的现行 README 和后续刊载不证明更早正文；[Motion 作者出版列表](https://zhangxinyu-xyz.github.io/publications/) / [Audio-CoT 作者主页](https://ziyang.tech/) 的具名查漏未定位早于 arXiv 的同核心出版。未用转载标题替代日期。
- 准入校准：`/root` 重开 GWT、LEO、FERMAT、RoboHorizon、MiniRAG 题摘／原始 DOI，确认标准优先级；对后一批 MVoT、Motion、Audio-CoT 确认实际新增分别是中间视觉状态、指定步骤 guidance 的代价、困难题的反证，非堆名词。最后的候选事实以日报为准。

## 机构与按需停点

- OpenAI：Research 正常访问；限词为 execution / scheduling / agent / model，日期锚为 ChatGPT 变更日志 1 月 14 日 beta、1 月 15 日 Canvas、以及 [1 月 23 日 Operator](https://openai.com/index/operator-system-card/)。没有把当前帮助文档的交付语义倒推到 beta。
- Anthropic：Research 与 Alignment Science 目录 2025-01 段；直接打开关联原文确认 1 月 10 日 → 1 月 21 日间隙，另以本窗前后日期的模型、对齐、Agent 词做官方域补检。不是所有后续年份条目的扫描。
- Google：DeepMind Publications 第 3 页相关日期 01-08 → 01-17；Blog 第 8 页跨窗两侧；Research 1 月 Blog 最早 01-16；Research Publications 用官方域、前后两日与模型/多模态/训练/推理词定点补检。指定家族完全未收录，不为它另找副本。Meta：历史 Blog 第 12 页及 Research 入口已核；当期 FAIR 论文完整列表不能通过现今卡片恢复。
- Qwen：Blog 第 4 页尾条 01-14，第 5 页首条 2024-12-25。DeepSeek：平台日志 2024-12-26 至 01-20 无同类记录，1 月 15 日 App 另核是产品报道。
- Moonshot：[平台变更](https://platform.kimi.com/blog/posts/changelog) 的 1 月 13 日 → 2 月 17 日；[当前研究 Blog](https://www.kimi.com/blog/) 对应 [Kimi k1.5](https://arxiv.org/abs/2501.12599v1) 条目标 1 月 20 日，仓库入口和目标日前后官方域补检。未把今天的产品帮助当 1 月 14 日资料。
- 智谱：[Research](https://www.zhipuai.cn/zh/research) 的现行目录和 [发布说明](https://docs.z.ai/release-notes/new-released) 未提供目标日列表；核[官方历程的 2024、2025 边界](https://www.zhipuai.cn/zh/about)及 GLM 架构、Agent、推理、训练 1 月 14 日官方域限日线索，未恢复当期研究日页。
- Seed：[Blog 正序 `count=20,page_token=0`](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&count=20&page_token=0&order_desc=false) 共 17 个子记录（`total=49,next_page_token=20`），可见 01-06（ICLR 征稿）→ 01-20（实时语音）；[论文同参数](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=0&order_desc=false) 本次实时只给元字段（`total=94,next_page_token=20`），而[同参数保存原响应](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/05/_sources/daily-20250503/SUP_SEED_PAPER_2025_US_20261011.raw) 可见首条 APT（原标签 1 月 14 日）及下一条在窗外。打开 APT 专属官方目录页确认它只有摘要及后来的 arXiv 完整正文入口；也以题名、作者定点查漏，没有恢复本窗同核心全文。
- 百度：ERNIE 技术博客、研究列表与仓库入口，按 2025-01-13～15 / 文心、LLM、MoE、训练/推理主题补检。现行页无当期分页。小米：MiMo 官方仓、作者模型记录、[初代报告 v1](https://arxiv.org/abs/2505.07608v1) 均远晚于窗口；不使用时间戳推它的精确开源时刻。MiniMax：I2V 2D 产品在 01-12、MiniMax-01 架构在 01-15；目标日英文/中文站定点查同题研究来源，不往后搬归属。
- 按需：[ICLR 年度时间表](https://iclr.cc/Conferences/2025/CallForPapers) 录用决定日期为 1 月 22 日，并非本日批次；定点查作者所指版本和同核心全文，不展开全会或每周入口。按 1 月 14 日与 inference/LLM/RAG/release 主题补检，没有需要新开常规代码 release/RFC 分类的具体相关事件；MiniRAG 仓库是候选证据线索，不是全仓触发。

## 日期未决及不另入选

- [Transformer² v1](https://arxiv.org/abs/2501.06252v1) 提交 `2025-01-09T01:19:21Z`，政策最早可能 BJT 01-10，同 DOI [登记](https://api.datacite.org/dois/10.48550/arxiv.2501.06252) `2025-01-14T03:27:48.000Z`，跨日；[Sakana 官报](https://sakana.ai/transformer-squared/)标 01-15。不能按去重或新意关闭 01-14 论文的日期问题，亦不把 01-15 博客改日；仅接受同期 arXiv 公告或明确关联 v1 内容的公开原件。
- [MinMo v1](https://arxiv.org/abs/2501.06282v1) 提交 `2025-01-10T15:55:27Z`，政策最早可能 BJT 01-13；[登记](https://api.datacite.org/dois/10.48550/arxiv.2501.06282) `2025-01-14T03:28:32.000Z`，跨日。[作者项目](https://funaudiollm.github.io/minmo/)和组织代码入口无可独立落实窗内首发稿的日级证据；匹配音频稿若有历史公开版本即定点重开。
- [Utility-inspired Reward Transformations v1](https://arxiv.org/abs/2501.06248v1) 提交 `2025-01-08T19:03:17Z`，政策最早可能 BJT 01-10；[登记](https://api.datacite.org/dois/10.48550/arxiv.2501.06248) `2025-01-14T03:27:42.000Z`，跨日。题名、共同作者论文入口均没有支持时间范围缩到本窗的原件；暂不把对多指标奖励变换的具体机制建立在未经核实的 1 月 14 日上。
- [LLM360 K2 v1](https://arxiv.org/abs/2501.07124v1) 的 checkpoint、训练与 65B 报告不是首次在本窗公开：[作者 2024-05-29 文章](https://www.llm360.ai/news/several-new-releases-to-further-our-mission.html) 已链同 K2 训练报告。没有新公开的训练机制或协议变化信号，不因 arXiv 另发报告重复计入。
- [TiEBe v1](https://arxiv.org/html/2501.07482v1) §3–4：同一 GPT-4o 参与基准问答生成与后验判答；分组的事件选择、时段和地区人口不等，报告只说明所构造集合的分组诊断。没有足以支持时态退化或持续学习因果的新匹配对照；不追附录。
- [RAG Best Practices v1](https://arxiv.org/html/2501.07391v1) 初判为待核比较。§3 Q7、§5 表 2–3 的主张最强结果用同一评测集合内的正误问答作检索库，只排当前查询；对照是不同语料类型的百科资料，不能分辨收益来自对比示例还是近同分布的参考答案。Focus Mode 的句数、候选池及任务同时变化；材料最多提供这两套语料/评分设置的参数现象，没有形成可改变独立检索、上线证据预算或标注设计的可采增量。不按标题统排综述，是具体原文对照后关闭。
- [Guided Code Generation v1](https://arxiv.org/html/2501.06625v1) §II–III 确认把独立生成、上下文分块与另一模型审查串起来，公开 headline 对照是单次生成，未形成同调用预算的特定失败反证；不会将常规审核环节泛化成新状态、权限或故障隔离机制。关闭原记录中的定点待办。
- [Online Update RAG v1](https://arxiv.org/abs/2501.07063v1) 与 [RADKA-CSS v1](https://arxiv.org/abs/2501.06467v1) 题摘：前者组合记忆、蒸馏、索引和门控网络，未提出可与这些组件分别比较的生命周期变更证据；后者在单个表达型 TTS 任务组合语义/风格检索与风格聚合，题摘未给能改变通用检索或生成接口的反例。没有靠日期排除这两条。ChartCoder 的 code backbone / 分片目标是特定图表重绘管线，不采其图表转代码时所谓无损表示，因作者文本以恢复质量衡量、不是可逆性证据。
