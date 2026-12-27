# 2023-05-06：MSG Books 写前独立复核

复核者：本轮主协调，非日报/提案/书稿的作者。读过 [v1 §4.1.2 Eq.17–21、§4.1.4 Eq.27、§4.2.2 与 §5/Table 3](https://arxiv.org/html/2305.02869v1#S4) 及 [Ch28 训练状态上下文](../../../../../books/part-04-training-system/28-pretraining.md#一次-training-step-的状态流)。结论：新增合适，但仅一个段落，建议置于 Ch28 `模型结构在训练中扩容时` 的迁移清单之后、现有条件性 RMSNorm 例之前；不要在后半 GrowTAS/GrowCLIP 的多子网比较另写相同机制。

- Ch28 已写权重映射、统计分母不可静默变化、Adam 状态及回退，未具体说明新增 hidden 坐标可先**不进 LayerNorm 的均值/方差**，再随时间逐步加入，同时使旧路径零门控保持；因此对读差额是统计支路也受 growth schedule 管理，而不是“多一种零初始化”。只陈述 `mask=0` 的初始函数条件，不宣布逐步打开、optimizer 轨迹或最终质量等价。
- 同阶段新增旧/新参数的 optimizer moments 与 schedule 写法可点到：旧坐标复制 AdamW 两阶 EMA，新坐标起始为零；层数方案的 `mask=0` 用旧状态，论文另有插值，但无需重讲各算子。Table 3 的 BERT-base Full/Net2Net/MSG `26h10/14h36/14h32`，后两行同扩容日程，RTE `66.3/63.1`，不能把主要工时差归 mask 或出口保证。同一窗口 5,000 steps 打开，并有前两次 LR reset；不是独立训练机制、低成本凭证或 decoder-only 通用配方。
- Ch28 为唯一 owner `TRAIN-PRETRAINING`。同章实际已有接力内容要保留。修订仅此窄位置待主协调授权的本日作者写入，然后另做实际 POST；其他段不动。
