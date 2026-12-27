# 2023-05-25：Sophia 实际写后复核

复核者：主协调，非本日报与该段作者。实际顺读 [Ch28 一次训练 step](../../../../../books/part-04-training-system/28-pretraining.md#一次-training-step-的状态流)，新增段接住 AdamW 统计并非真曲率、后接从另一路减少状态的 AdamS。对照 [exact v1 §2.2–2.3、Table 1](https://arxiv.org/html/2305.14342v1#S2.SS2)及[窄写前票](SOPHIA_PRE_INDEPENDENT.md)，确认 H、G 两种估计及逐坐标上下限未被等同范数裁剪，3.25/3.40/3.42 只作 770M/A100 逐步开销，达标轨迹、刷新与恢复预算另计。实际标记 `SF-2023-ARXIV-2305-14342` 单处，保 AdamW 回退，未许诺普遍净收益、任意负曲率安全或新优化器兼容。通过该实际段，不代整日。Ch28 的两处本批写权均已释放。
