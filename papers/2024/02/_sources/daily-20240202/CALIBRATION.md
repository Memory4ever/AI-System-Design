# 2024-02-02 Daily｜首批准入

接力 `ASD-DAILY-2024-0102-RELAY`。本日报作者独占 02-02 与同日 `_sources`；窗口为北京时间 02-01，即 UTC `[2024-01-31T16:00Z, 2024-02-01T16:00Z)`。未找到本日旧草稿、候选或 §5。本页交非作者做准入校准，不是 §6 验收。

已读取[官方原榜缓存的存档入口](https://web.archive.org/web/20240201020529id_/https://arxiv.org/list/cs/new)的本地实体 `/private/tmp/asd240102-boards/20240201-20240201020529.html`，SHA-256 `c6f705839d67387da29501fd4b906c0b7c0dae57530fe507c3178961c95a7cf2`。标题 Computer Science，日期 Thu, 1 Feb 24；New 1–290、Cross 291–332、Replace 333–530，编号全返回，530 个不同 ID。期号能核 arXiv 公告日，不能单独证明此前没有公开正文。先按训练、架构、内存与执行、Agent/检索、多模态等题名补查；这不是 530 篇逐项审阅队列。

| 榜位 / 原始题摘 | 首批准入待校准 | 必须区分 |
| --- | --- | --- |
| N13 [Infini-gram v1](https://arxiv.org/abs/2401.17377v1) | 传统短 n 与预计算频表受存储/覆盖约束；后缀数组按需查最长已见上下文和计数，使精确语料匹配成为可比较的 LM 补充。 | 区分索引 construction/驻留成本、命中样本、与神经 LM 的融合基线，PPL 不代表所有生成任务获益。 |
| N118 [Real-World LLM Serving Workload v1](https://arxiv.org/abs/2401.17644v1) | 固定均值负载隐藏秒级 burst 与长度耦合，现场 trace 和可控重放使负载拟合成为 SLO/容量选择依据。 | 仅采用原版披露的采集对象、时间粒度和受控重放；trace 不是集群请求全貌或所有模型的故障因果。 |
| N279 [LongAlign v1](https://arxiv.org/abs/2401.18058v1) | 变长 SFT 同时有 padding 开销和 packed loss 取样偏置；按长度组织 batch 并恢复样本权重，可比较吞吐与长/短能力保持。 | 源数据、序列长度、packing、权重、评价模型是不同变量，不把综合提升归给单个开关。 |
| N287 [KVQuant v1](https://arxiv.org/abs/2401.18079v1) | 通用低位 KV 量化不能覆盖 K/V 异分布和 RoPE 前后长尾；选择 per-channel/pre-RoPE、敏感度码本和稀疏例外可改变误差与缓存预算。 | 不把 10M 可容纳的容量换算成长程质量/SLO；区分 v1、[02-09 日报的 v2](../../09/README.md) 与后期仓库 kernel。 |

代表性排除待抽核：N12 [阿拉伯语推文言语行为分类](https://arxiv.org/abs/2401.17373v1)，下游标签任务使用已有 encoder/ensemble，请核有无可迁移机制；N31 [经济选择预测实验](https://arxiv.org/abs/2401.17435v1)，重点是具体经济学外推，不能从学科任务表现推导通用模型设计；N201 [科学文本预训练模型综述](https://arxiv.org/abs/2401.17824v1)，按暂缓领域与非机制综述分流。N21/N38/N53 的攻击主题不提取操作证据，另做范围边界校准。N280 [RAPTOR v1](https://arxiv.org/abs/2401.18059v1) 有强机制信号，但见 [ICLR 同一家族](https://openreview.net/forum?id=GN921JHCRw) 早稿线索，先查原始版本公开性及差异，不在首批提前确认首次公开性质。
