# Daily 2025-02-06：来源与筛选

检查于 2026-12-02 13:37 起（北京时间）；本窗仅 2025-02-05，UTC 为 `[2025-02-04 16:00, 2025-02-05 16:00)`。工作只读 Daily 来源及具名原始材料；没有以历史 Weekly 反推。AI for Science 暂缓，不获取用户停查的混元及其关联材料或指定单一家族。

## arXiv：公告切片、查询和停止点

[同期 cs/recent 原榜](https://web.archive.org/web/20250207072115id_/https://arxiv.org/list/cs/recent?show=2000&skip=0)的目标段为 `Wed, 5 Feb 2025 (showing 535 of 535 entries)`，从编号 891 到 1425；下一标题是 `Tue, 4 Feb 2025`，不续扫。535 是整个 cs 公告段的 New/Cross 条目数，不是目标主题的初筛或候选分母。各条保留主类别、cross-list 标记和 arXiv ID；仅在 12 个约定的类别中查主题，按 ID 去重。活页不能代替同期日期列表。v1 提交时间用于辨明版本，不是公告时间；以[同期公告日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)解释本批日期，未虚构论文精确公开时分秒。尤其对 2502.01659、2502.01662、2502.01667 等提交更早的纸，以实际首条 New 记录为准，不能把最早可能公告日当实际公开日。

- 检索主题：`cs.CL/LG/AI` 的 LLM、reasoning、预训练/后训练、偏好、表示、长上下文；`cs.DC/AR/PL/OS/PF` 的 GPU、memory/通信/并行、kernel、serving、cache、调度；`cs.CV/RO` 的 multimodal、VLM/VLA、world model、生成/扩散/flow；`cs.IR/MA` 的 retrieval-augmented、检索缓存、语言 Agent/多智能体。查询先从该段标题中的近义词组合和少量系统类题目补浏览，具体包括 `language model`、`LLM`、`large-scale training/inference`、`test-time`、`chain-of-thought`、`speculative decoding`、`quantiz*`、`attention`、`foundation model`、`vision-language`、`multimodal`、`diffusion`、`autoregressive`、`RAG` 等。标题只发现线索；对相关或含糊者读完整题摘，对准入项回到历史精确 v1，并检查当前版的更名、撤回/纠错信号。非模型的传统算法、仅领域用法不逐篇建立关闭义务。
- 原榜没有 Replacements 分节。用 Wayback CDX 查询 `arxiv.org/list/{cs,cs.CL,cs.LG,cs.AI}/new` 和 `cs/new?show=2000&skip=0`、UTC 20250205010000–20250206005959、状态 200；五个查询均返回空数组。另一份 [cs/recent](https://web.archive.org/web/20250206055240id_/https://arxiv.org/list/cs/recent) 不补出目标日 Replacements；恢复的 02-07 抓取版 `cs/new?show=2000&skip=0` 页头明确为 Thursday, 6 February，不能作为 02-05 榜。定点核了拟入选项的[更名示例](https://arxiv.org/abs/2502.02581)、[近窗 LV-XAttn 修订](https://arxiv.org/abs/2502.02406)及 [CITER 修订](https://arxiv.org/abs/2502.01976)：后两项 v2 提交分别为 02-06 19:50:41Z、02-05 17:26:35Z，均已晚于本窗；不能倒用后来的方法、标题或结果。22 个入选家族的现行 arXiv 摘要与版本记录未见撤回标记，不等于已核所有修订或外部勘误。未获得目标批次的完整修订列表，不拿新版提交页或次日列表补零。

## 机构与派生日期

定点搜索用目标民用日期、官方域名与上列项目主题；搜索结果只作线索。相关上游停点、官方入口及其时间证据见报告 §2。本窗 GitHub REST 针对 Qwen2.5-VL、DeepSeek-R1、Janus、Kimi-k1.5、GLM-4、MiniMax-01、ERNIE 的 `commits?since=2025-02-04T16%3A00%3A00Z&until=2025-02-05T15%3A59%3A59Z&per_page=100` 首页均返回 HTTP 403；不把失败当空列表。改用可用的官方发布史及已有明确事件的原件，仓库日志不是机构目录，也不扩展到 Weekly 源。

- OpenAI [Deep Research 原文](https://openai.com/index/introducing-deep-research/)内 2 月 5 日更新只扩大 Pro 向英国、瑞士及 EEA 的可用范围；不是新的模型、训练、工具语义或证据，不为排除此项另追精确时区。原始发布不重算。
- Google [Gemini 2.0 Flash GA / Flash-Lite preview / Pro Experimental](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-updates-february-2025/)可见 `article:published_time=2025-02-05`，但同页 JSON-LD 给出 `datePublished=2025-02-05T16:00:00+00:00`，正好是北京 02-06；[开发者说明](https://developers.googleblog.com/en/gemini-2-family-expands/)只标 `datePublished=2025-02-05`，不给出更早的时区约束，不能据此将同一 API 事件提前算入本窗。CaPO、预训练相似性和 Google 一般软件质量评估另按各自 arXiv 正文处理，不按机构整体排除。
- Meta 官方 [Shuka 案例](https://ai.meta.com/blog/sarvam-india-audio-language-model-llama/)是对既有 Llama 音频模型的介绍；[作者模型](https://huggingface.co/sarvamai/shuka_v1)、[模型原始元数据](https://huggingface.co/api/models/sarvamai/shuka_v1)显示模型仓于 `2024-08-08T21:45:22.000Z` 创建，不能将 2025 年回顾中的冻结 encoder/decoder、只训 projector 当新模型技术首发。仓创建时刻本身也不证明权重在该秒公开。
- Seed 的 [CTRL](https://seed.bytedance.com/en/public_papers/teaching-language-models-to-critique-via-reinforcement-learning)和 [BFS-Prover](https://seed.bytedance.com/en/public_papers/bfs-prover-scalable-best-first-tree-search-for-llm-based-automatic-theorem-proving)目录标 02-05；[CTRL v1](https://arxiv.org/abs/2502.03492v1)是同期原榜 `Fri, 7 Feb 2025` 段编号 382，[BFS-Prover v1](https://arxiv.org/abs/2502.03438v1)是 `Thu, 6 Feb 2025` 段编号 459。目录摘要与同一论文指向不是已核实的更早独立正文事件。[Shot2Story 目录](https://seed.bytedance.com/en/public_papers/shot2story-a-new-benchmark-for-comprehensive-understanding-of-multi-shot-videos)同样标 02-05，但[原稿](https://arxiv.org/abs/2312.10300)和[作者项目的 2023–2024 发布史](https://github.com/bytedance/Shot2Story)早已包含分镜字幕、视频概述和评测核心，不因 ICLR 收录重计。本次只定点核 ICLR 同族是否更早，不开展会议扫描。
- [Satori 作者正文](https://satori-reasoning.github.io/blog/satori/)的发布字段是 02-01；[作者站可追溯版本](https://raw.githubusercontent.com/satori-reasoning/satori-reasoning.github.io/91e667e3e749558644ff480eec494df0b32f6c79/content/blog/satori/index.md)在 02-05 前的[提交](https://github.com/satori-reasoning/satori-reasoning.github.io/commit/91e667e3e749558644ff480eec494df0b32f6c79)即包含上述署期、COAT 与 RL 核心。当前作者发布正文和早版共同支持该内容不按本窗 arXiv 再采；提交时刻不是网站部署时刻，精确更早归属可由相应日核。

## 代表性排除和范围边界

| 身份 | 依据与处置 |
| --- | --- |
| [Rankify](https://arxiv.org/abs/2502.02464v1) | 完整题摘：现有 retriever、reranker 和 RAG 的统一实现与预检索数据，未明确改变检索算法、可比性协议或生命周期取舍；与本文实际入选的缓存组合机制不同。 |
| [Personalization Toolkit](https://arxiv.org/abs/2502.02452v1)；[Adaptive Self-improvement](https://arxiv.org/abs/2502.02534v1) | 前者把已有视觉检索与 visual prompting 组合于多概念个性化；后者以专门的 ML library 开发任务和基线给出增益，摘要未分出可迁移的执行契约或成本反证；本窗不把成熟流程重新包装当机制。 |
| [BARE](https://arxiv.org/abs/2502.01697v1)；[Distributional Transformers](https://arxiv.org/abs/2502.02463v1) | 前者少样本的 base proposal 与指令模型 refine 为合成数据的一种局部组合，题摘未隔离方案的多样性–过滤成本边界；后者是摊销的 Bayesian posterior 估计，未涉及大模型系统条件。 |
| [Metastable CoT](https://arxiv.org/abs/2502.01694v1)；[Constrained Belief Updates](https://arxiv.org/abs/2502.01954v1) | 前者的稀疏边界收益依赖先验已声明的 cluster/transition 结构，题摘未给现实生成模型上识别该转移的条件；后者的隐马尔可夫构造域是机制解释，未给出可用于当前多层 checkpoint 的状态干预或具体设计校验。不同于入选的 UHAT 正式复杂度下界，其假设与被排除的架构推论直接对应。 |
| [D-Attn](https://arxiv.org/abs/2502.01906v1) | 本窗标题为 Rethinking Homogeneity；当前版名和实验叙述不可倒用。历史 v1 的视觉对视觉对角化/分解另作同组初筛；相对于已读入选的 SAISA，未确认独立可采用的跨设定差额，不将两个视觉–视觉更新去除结果合成普遍规律。 |
| [Vulnerability Mitigation](https://arxiv.org/abs/2502.02153v1) | 本窗只考虑防御/治理边界；不收录任何绕过安全或攻击构造。其题摘针对一种去偏变化的局部分析，不能在此次受限证据内支撑通用安全或服务可用保证。明确攻击/窃取操作类题目不扩查不重现；压缩评审仅保自然能力和防御测试分轴。 |
| [Ilargi](https://arxiv.org/abs/2502.01985v1)；[Random Adaptive Cache Placement](https://arxiv.org/abs/2502.02349v1) | 关系表连接与传统矩阵 ML factorization、通用分布式缓存的策略，不提供大模型 token、KV/参数状态或训练执行契约的直接设计证据。 |
| [deCIFer](https://arxiv.org/abs/2502.02189v1)；[Mind the Gap](https://arxiv.org/abs/2502.02471v1) | 晶体预测科学应用、病理细胞分割应用均不作为当前模型机制证据。 |

小样本按发现范围、设计差额和排除理由复查；不将这些代表项外推成 535 条全量审阅或独立复核。日期、证据深度及 Books 结果以日报正文为准。
