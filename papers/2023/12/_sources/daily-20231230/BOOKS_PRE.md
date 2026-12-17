# 2023-12-30 Daily：Ch28 作者写前提案

- 家族：`SF-2023-ARXIV-2312-16903`；唯一 owner：`TRAIN-PRETRAINING`，[Ch28 §训练稳定性是多层系统问题](../../../../../books/part-04-training-system/28-pretraining.md#训练稳定性是多层系统问题)。2023-12-29 BJT New #294。作者仅提交 PRE；共享章由主对话协调，随后须另一名非写入者实际 POST。书稿当前无该家族 marker。
- 已读[非作者实核](EVIDENCE_REVIEW_RUNTIME.md)。[v1 §3.1／Fig. 2](https://arxiv.org/html/2312.16903v1#S3.F2)的残差对照先抑制归一化反向的混杂；[§3.2／Fig. 3](https://arxiv.org/html/2312.16903v1#S3.SS2)再看缩放初始化下浅层 LayerNorm 的输入尺度。[§4.2–4.3／Figs. 4–5](https://arxiv.org/html/2312.16903v1#S4.SS2)区分保持前向、只削弱回到 embedding 的梯度，与改变 LayerNorm 前的输入尺度。[§5.1／T2](https://arxiv.org/html/2312.16903v1#S5.T2)的 24 层 Pre-LN/C4、350M/1.7B 跨学习率结果有反侧：低 LR 的 350M Vanilla 某些下游读数更好，高 LR 的 1.7B Vanilla 未完成。未运行；不以原近似证明所有梯度尖峰或普遍更优。
- **只插入一段，不替换上下句。** 前锚：OLMo 2 段完整结尾「两组数来自不同实验，不能合算收益，也不能把尖峰分数当通用停训阈值。」及其 `SF-2025-ARXIV-2501-00656` marker。后锚：紧邻标题「### Activation Pattern 可以预警训练状态，但不能单独控制 Optimizer」，首句「loss 与 accuracy 从训练外部观察结果，常在层内结构已经恶化后才出现明显信号。」保持其后 shadow 与写权限描述。两侧分工仍是跨设置的稳定性/收敛，以及通用监控；中间只增一次受控分流诊断。

## 拟插入正文

同一类浅层梯度尖峰也可能需要两种相反的尺度处置：压小残差分支写回，未必处理了归一化的输入。对 [Spike No More 的受限 Pre-LN 对照](https://arxiv.org/html/2312.16903v1#S3)，深度相关的残差初始化先缓和残差支路的放大；固定这项后，浅层 LayerNorm 输入方差过小仍可在反向放大梯度。只衰减传回 embedding 参数的梯度、保持前向值不变，与先改变 embedding 输出、再把它交给浅层 LayerNorm，不是同一个干预。排查时应把残差写回幅度、归一化输入尺度和可观测的逐层梯度一起对齐；保持初始化和训练日程，分别改前向尺度与只改 embedding 梯度，再独立回归同预算下的收敛与任务质量。证据限论文所测模型和日程；一个峰值下降不等于共因已消失，也不能据此固定换 embedding 方案。<!-- source-family:SF-2023-ARXIV-2312-16903 -->

## 写后检查点

核一个 marker、一个段落、实际前后段未变；核不把 Embed Detach 误作前向变更，不把 OLMo 2 的 Q/K 或写回归一化当同实验，在实际 diff 上确认没有连带元数据、其他章、索引或 Learning State 改动。本提案不是写入或最终验收。
