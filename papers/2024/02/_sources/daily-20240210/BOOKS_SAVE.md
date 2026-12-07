# 2024-02-10 Books 作者写后交接

依据[首批独立证据与窄 PRE](INDEPENDENT_EVIDENCE_FIRST.md#三个独立段落的写前许可)，三段已落盘。以下是实际位置和作者自查，不是独立 POST。

| Owner | 实际位置（本次落盘行号） | 复核重点 |
| --- | --- | --- |
| `MULTIMODAL-WORLD-MODELS` | [Ch25 Imagined rollout](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout) 第 133 行，`SF-2024-ARXIV-2402-05290`，MPC/actor 分工之后、WATO 之前 | 动作历史直接预测切掉预测器外的状态递推路径，策略仍逐步选动作；区分有限仿真、模型偏差和实际闭环，未写 benchmark 倍率。 |
| `MULTIMODAL-WORLD-MODELS` | [Ch25 Planning](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#planning怎样消费-imagined-rollout) 第 1249 行，`SF-2024-ARXIV-2402-05643`，DreamFormer 之后、对象 slots 之前 | 观察内并行和历史写入分开，临时预测槽不写递推状态；保留训练与想象的反向代价，不外推真实控制。 |
| `TRAIN-DPO` | [Ch34 KL-constrained 最优策略](../../../../../books/part-04-training-system/34-dpo.md#kl-constrained-最优策略) 第 82 行，`SF-2024-ARXIV-2402-05749`，有限可行集反例之后、Bradley–Terry 推导之前 | (f''(0)>0) 才有非零局部二阶约束；逐回答 log-ratio 不等 pair margin。Eq. 8 只在适当支持与可微条件下将样本梯度按当前策略取期望，不是移动采样分布下平方损失期望的全梯度。 |

两章的原暂存区身份未变；按 source-family 删除新增三段后，余字节与写前 SHA-256 一致，`git diff --check` 通过。请主协调者做独立 POST 并核实际邻接；作者继续已独立批准的补充证据。
