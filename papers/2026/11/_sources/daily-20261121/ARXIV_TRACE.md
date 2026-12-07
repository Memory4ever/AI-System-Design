# 2026-11-21 Daily：六条 arXiv 交接线索

2026-11-21 14:12–14:17 +08；只验证交接的六个精确 ID，不扩大导航集合。六份官方 `abs` 均显示单一 v1，当前未见撤回/实质修订提示。以下五项先核完题摘、范围/贡献与评分，收到独立准入校准后才进入限定证据段；均不自称复现。PRKV 单独处理早公开资格，不占五项候选分母。

## 窗口核验

本窗为 2026-11-20 北京时间自然日。五项属美国东部时间 Wed 14:00–Thu 14:00 提交窗（UTC 11-18 19:00–11-19 19:00）。按 [arXiv 日程及发号规则](https://info.arxiv.org/help/availability.html)最早 Thu 20:00 EST 即 11-20 09:00 +08，五份精确 DOI 的 v1 `registered` 均为该日上界；身份完全一致，DataCite `relationships.client.data.id=arxiv.content`、`state=findable`、`version=1`。登记字段不是实际公开时刻。这与相关官方 Fri 20 日批次相符，不能单靠 arXiv 提交日归档。

| 精确 v1 | `Submitted` UTC | `registered` UTC（11-20） | 导航 |
| --- | --- | --- | --- |
| [25229 LSP-RAG](https://arxiv.org/abs/2611.25229v1) | 11-18 `22:01:25` | [`05:11:43.000Z`](https://api.datacite.org/dois/10.48550/arXiv.2611.25229) | [cs.IR pastweek](https://arxiv.org/list/cs.IR/pastweek) Fri 第 14 项 |
| [26613 AgentRoboCritic](https://arxiv.org/abs/2611.26613v1) | 11-19 `18:57:25` | [`05:46:44.000Z`](https://api.datacite.org/dois/10.48550/arXiv.2611.26613) | [cs.RO pastweek](https://arxiv.org/list/cs.RO/pastweek) Fri 第 1 项 |
| [25583 DriftGuard](https://arxiv.org/abs/2611.25583v1) | 11-19 `06:26:57` | [`05:20:44.000Z`](https://api.datacite.org/dois/10.48550/arXiv.2611.25583) | cs.AI；本行日期有精确官方提交与登记联合证据 |
| [25582 AutoRAGBench](https://arxiv.org/abs/2611.25582v1) | 11-19 `06:26:28` | [`05:20:42.000Z`](https://api.datacite.org/dois/10.48550/arXiv.2611.25582) | [cs.IR pastweek](https://arxiv.org/list/cs.IR/pastweek) Fri 交叉第 19 项 |
| [26565 PhyDEX](https://arxiv.org/abs/2611.26565v1) | 11-19 `18:33:43` | [`05:45:33.000Z`](https://api.datacite.org/dois/10.48550/arXiv.2611.26565) | [cs.RO pastweek](https://arxiv.org/list/cs.RO/pastweek) Fri 第 4 项 |

## 标准证据与停止位置

### LSP-RAG（25229）— 2 + 1 + 2 = 5，AGENT-RAG

[v1 §III、§IV-C–I](https://arxiv.org/html/2611.25229v1)。KG 多跳候选若只与初始问题或当前一步比相似度，会混淆单步相关与跨步路径一致。共享冻结 backbone 上的独立 perspective soft prompt 产生多种候选三元组评分，context soft prompt 则注入问题与已探索三元组路径，再自适应融合；不是多跑几个不同大模型或人为规定每个视角的语义。§IV 使用 MetaQA（1/2 hop）、WikiMovies、WebQSP；同 KG 与实体链接器，ToG 匹配 hop/选择预算，五随机种子按实体答案准确率；冻结 LLaMA2/3、Flan-T5 检索骨干，仅训练提示与轻量评分类组件。§IV-I 的两个单项删除都降低若干图问答设置的效果、Figure 3 的视角数比较显示从 1 增至中等数量改善，但再增加不稳定（有倒退），支持保留两类条件而不是越多越好。该比较没有等量在线成本，也不能把较小 backbone 当实测省 GPU/延迟；额外视角、实体链接质量、图覆盖与跳数都有限制。建议仅报告图检索的具体设计对照，不冒充通用 RAG 速度或必要的 Books 更新。

### AgentRoboCritic（26613）— 2 + 2 + 2 = 6，MULTIMODAL-EMBODIED-VLA

[v1 §4.2、§5 Table 1、附录 E/F](https://arxiv.org/html/2611.26613v1)，只审诊断。episode 成功率不能识别具体动作的意图、结果和失败归因；把局部意图和动作前后观测交给评价者，结果与失败类别分开标注。§5 同输入对比人工标注与 critic、去局部意图消融；结果覆盖 400 次标注动作，失败分类分母只含失败子集，去意图后不少动作不可判，支持局部意图对诊断有用。附录 F 表明评估按 episode 切分且标签样本不是部署中的自然频率；作者对模型与初始人工标注分歧复查后的更高一致率不是独立原始一致率。实际失败随任务而不同并不证明 critic 可以预防它们。额外人工标签/上下文提供和模型评估有成本；不采纳真实环境推广、安全保证、控制机制或部署建议。建议仅报告评估可观察性案例。

### DriftGuard（25583）— 2 + 2 + 2 = 6，AGENT-MEMORY

[v1 §4.1/4.3/4.4、§5.1/5.3/5.6、限制](https://arxiv.org/html/2611.25583v1)，只审防护与评价。文本相关性不能表明某条记忆是否改变执行；作者用受控离线反事实归因形成监督，部署时让仅看动作前上下文的估计器筛查需要复核的记忆，不在线执行反事实重放。§5.1 数据按轨迹切分，将阈值在验证集确定后固定，比较分类指标；§5.3 去掉或打乱执行上下文使排序评价恶化，提示不能只用记忆文本分数。§5.6 在同一 100 项保留任务子集与其他防护比较额外耗时/消耗，在线运行更轻的结果限该设置，离线标注成本仍随候选记忆与剩余路径扩大。各数据集独立校准且标签依赖指定的配对和估计假设；作用是风险筛查而非生产因果证明或授权判断，不能保证泛化、零漏报或不影响正常任务。只记录这个防护分层，不读其攻击材料/代码，不保留样本、阈值或复现细节；建议仅报告，未将研究评估提升为 Books 保证。

### AutoRAGBench（25582）— 2 + 2 + 2 = 6，PLATFORM-EVALUATION-SYSTEM

[v1 §V-C/E、§VI Table II 与开发轨迹](https://arxiv.org/html/2611.25582v1)。以固定检索系统填榜不等于测量一套设计是否能由 Agent 从空仓迭代出来。九个 RAG 开发任务采用开放代码空间、清晰的单 H800 / 六小时 Agent 开发预算和统一检索接口；冻结截止版本，最终用五个保留回答模型评分，组内比较是这个程序部署/评测约束下的可比研究。反侧：Human-SOTA 是适配后逐任务取最好的复合参照，24 小时开发上限也不同于 Agent 的六小时；它不是一个可部署系统或人类能力上限，不可宣称普遍超过工程师。论文另看受预先定义配置限制的搜索参照；开发分数的增益不是保留测试的可靠代理，成本也随模型和工作量变化。结论限评价协议、实验隔离与冻结条件，不保留排行榜数字、跨场景生产效率或优越性主张；建议仅报告。

### PhyDEX（26565）— 2 + 1 + 2 = 5，MULTIMODAL-EMBODIED-VLA

[v1 §4.3、§4.4 *Effect of Physical Properties*、§5](https://arxiv.org/html/2611.26565v1)，只审非操作性测量。单个成功率既混合早期执行失败也混合隐藏物理属性缺失；论文比较外观不可区分的不同物性及已知物性条件，并按阶段报告失败。在测试模型与模拟任务中，已知物性有改善但不消除失败，减少分布变化后仍残留困难，支持双方因素不能用同一个二值 outcome 粗分成“懂/不懂物理”。额外感知、真实物性和按阶段标签在部署不免费；模拟比较不能等同现实泛化或安全性，附带现实检查只说明其报告中的局部失败模式。未核、未记录平台控制、轨迹数据/参数、优化、物体投掷操作或复现；仅报告评价设计约束。

## PRKV（24969）：官方 arXiv 公告日已确认，早公开关系单独处理

[唯一 arXiv v1](https://arxiv.org/abs/2611.24969v1)提交 `2026-11-16T02:29:03Z`；[DataCite 精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.24969)的 `registered=2026-11-20T05:05:13.000Z` 单靠组合不能把可能区间缩到 11-20。[官方 cs.CL /pastweek 第 2 页](https://arxiv.org/list/cs.CL/pastweek?skip=50&show=50)在 Fri 20 Nov `continued, last 46 of 96` 的第 60 项直接确认这次 arXiv 公告。

同时 [NeurIPS 官方 poster 153209](https://neurips.cc/virtual/2026/loc/sydney/poster/153209)经正常公开 HTTPS 读取成功：页面 JSON-LD `CreativeWork` 给相同标题、两作者、`datePublished=2026-09-25`、`dateModified=2026-11-17`，实际公开正文摘要与 arXiv 同一核心（无训练、多跳 Personalized PageRank 的 attention 转移图用于 KV 淘汰、同类评估主张）。这是早期公开技术核心证据，不等于相同精确 PDF/version 内容已逐字对齐。会场页链接的代码仓公开元数据 404，[OpenReview 对应 N1gDvQ8d8n](https://openreview.net/forum?id=N1gDvQ8d8n)要求浏览器校验、API 返回 403，未绕过。不能把同芯晚 arXiv 归为新机制或宣称不同版本没有差异；若有早期完整正文及可复核的 11-20 新增技术/评价 delta，只重开该事件。现不占本窗候选，不评分、不采用任何性能、不进入 Books。
