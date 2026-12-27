# 04-29 三项 Books 写前独立复核

复核者：主协调（非提案、非段落拟写者）。仅确认本次知识差额和放置；写后另核。

- Ch27 `TRAIN-DATA` 通过：[DataComp v1 §3.4 / Tables 2–3](https://arxiv.org/html/2304.14108v1#S4.T3)的固定 12.8M 是同档训练所见总次数，不是唯一配对数。3.8M/0.172、1.4M/0.144 是该档两行，子集筛选和对应重复率共变。接实际 Ch27 大候选池/子集两轴段，后文照旧解释集合冗余。不将该论文采用为模型/工件首披露，不改历史日期，不把倍率跨档归单因素。
- Ch28 `TRAIN-PRETRAINING` 通过：[2304.13960v1 §3 与 Appendix B.4](https://arxiv.org/html/2304.13960v1#S3)减少极少量样本以构造同一整批，并另禁 dropout，Adam/SGD 差距未消失；受限实验的 momentum sign descent 不证明唯一机理，图像 LN/BN 和累计条件另算。接现有 batch 扩大后的步数与梯度噪声段，不挪动已有优化器稳定性章节。Ch28 等当前独占写入完成、写后验收后再授权。
- Ch66 `PLATFORM-EVALUATION-SYSTEM` 通过：[TorchBench v1 §4.2](https://arxiv.org/html/2304.14226v1#S4.SS2)明确 nightly 全模型回归和发现告警后的当日 commit 二分是两个成本阶段，workspace 例属于内存未回收；bound check 的开销为原报告中的具体模型回归，不承诺二分总找到主因。接 Ch66 按参数化输入验收段，后文意图/行为审计照旧。不重复证明工具首公开或所有硬件质量。
