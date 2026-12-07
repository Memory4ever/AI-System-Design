# 08-27 · arXiv 原公告与首批校准

08-27 日报只处理 2025-08-26 北京自然日。重新加载当日适用流程和范围，不复用相邻日报候选。按 [官方页面的存档定位](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250826120000)取 [原榜](https://web.archive.org/web/20250826120549id_/https://arxiv.org/list/cs/new)，HTTP 200，`Memento-Datetime: Tue, 26 Aug 2025 12:05:49 GMT`；页头 Tuesday, 26 August 2025。解压正文 4,391,049 bytes，SHA-256 `1f170cb129d96664d0d1ef538cd1654b39a1fe0cf59b436d4dc05e505d7f4a78`。869 New、78 Cross、517 Replacement，合 1,464 个不同 ID。公告用于定 arXiv 事件的日期，不以存档捕获时间充作单篇首公开分钟。不用 Catchup，不请求混元。

## 首批完整题摘

当前只作原榜题名定位和下列具名候选/代表排除的题摘初筛，待独立校准；不计正式候选、不声称宽榜或机构流完成。

| 榜位 / 固定身份 | 提议和下一处必要证据 |
| --- | --- |
| #84 [GPT-OSS-20B deployment analysis](https://arxiv.org/abs/2508.16700v1) | 窄提议：H100 BF16 同负载把 TTFT、TPOT、峰值驻留与能耗分账；核 2048/64 的采样和显存条件，模型不同、作者不测正确率，无因果依据单独归因 MoE active 参数。 |
| #110 [Fairness–utility frontiers](https://arxiv.org/abs/2508.16752v1) | 窄提议：用多目标阵面代替厂商默认配置的单点判断；只核良性生成集合中定义明确的两类代理、人口与泛化，指标霸占不认证社会公平或画面意图。 |
| #210 [RuscaRL](https://arxiv.org/abs/2508.16949v1) | 窄提议：评分表用于采样时支架和事后评分是两份合同；只读通用训练方法、校准和良性非临床比较，不取诊疗数据或临床结果外推。看是否给这两阶段的可识别对照、留出支持与预算。 |
| #349 [TokenLake](https://arxiv.org/abs/2508.17219v1) | 窄提议：把共享前缀段落的存储责任和请求调度解耦，成本转为额外数据路径、连带性和热段负载；核模型、设备、链路、并行、请求 trace、失效与容量边界，不复述摘要倍数。 |
| #440 [DashboardQA](https://arxiv.org/abs/2508.17398v1) | 窄提议：静态单图与交互面板任务不能按同一个观测人口评分；只读公开良性面板的数据定义及离线结果，不取操作执行。核 112 面板/405 条问题的聚合与流程差异。 |
| #477 [MoE-Inference-Bench](https://arxiv.org/abs/2508.17467v1) | 窄提议：按负载和专家配置分开量化、融合和并行影响；核 H100 的测试矩阵、同负载对照和统计口径，不把不同底座合并成通用排序。 |
| #480 [T2I-ReasonBench](https://arxiv.org/abs/2508.17472v1) | 待证评分先判理由再判生成质量是否增加可识别差额；定点核不同阶段的独立 judge、人工标签和失败拆分，不由四个任务标签自动准入。 |

代表排除：#131 的 Mean-Anchored MoE 是用外部回归均值做概率回归，不是大模型 token router/dispatch；#290 仅作植物学疾病识别任务边界，不取领域过程；#318 的正交自然梯度以 `PermutedMNIST`／`RotatedMNIST` 对照，摘要仍不足以形成大模型多阶段训练的可迁移决策。如独立校准发现同口径反证，可仅重开相应判断。

后续继续同一窗口的主题及重要修订切片、日频机构具名记录和上述正式证据；本页不替日报或独立复核。
