# 2023-03-11 Daily：DSQ 实际写后独立复核

复核者：Zeno，非 03-11 日报及该段书稿作者。对照[写前回执](DSQ_PRE_INDEPENDENT.md)，实际读回 [Ch28 Activation checkpointing](../../../../../books/part-04-training-system/28-pretraining.md#activation-checkpointing-移动了什么瓶颈) 的 `SF-2023-ARXIV-2303-05295`（读回时第 2110 行）。新段确在 Adacc 有损保存之后、在线 rematerialization 之前；前者仍是逐对象保存/重算取舍，后者仍是逐出与重放策略。未替换两侧论证。

- [v1 §3/Fig. 2](https://arxiv.org/html/2303.05295v1#S3.F2)把前向运算 `q0` 和跨前反向保存副本 `q1` 分作两个位置。实际新段只允许换阶段后新写入副本的格式；在途副本按原格式和 scale 解码，读回升位不是恢复精度。“不改前向计算精度”在此是可解耦的设计选择；不能复述为论文已经做了固定 `q0`、只动 `q1` 的收益消融，[App. B](https://arxiv.org/html/2303.05295v1#A2)明列联合设置。采用验证 loss 停滞或升高为信号的限制也实际写入，不把它当量化故障诊断或强制升位法则。
- [v1 Table 1](https://arxiv.org/html/2303.05295v1#S4.T1)六层 IWSLT2017 的 DSQ/固定 BFP stash/FP32 分别 34.81/34.78/35.22 BLEU，正文没有从近似分数宣称质量等价；Appendix B 的 IWSLT14 标记和固定低位反侧不并进该组。原文算术和 DRAM 是成本估计，且可被实际后向融合改变；新段明确不是 GPU 实测，保编解码、scale、存活状态、峰值、达到同质量的训练时间与保守退路。未写入未经验证的位宽、加速、推理或普适收益主张。

结论：Ch28 单段实际写后通过。只签该段及其上下文，不代 03-11 候选或整日验收；未编辑书稿或日报。
