# 2023-06-30 Daily：后批准入独立校准（第二切片）

复核日期：2026-12-22（北京时间）。复核者：06-28 作者，非 06-30 作者。本切片为 15 项 arXiv 中的 #16/#74/#87/#110，加一项 Google 官方邀请。与[上一切片](LATER_BATCH_REVIEW_20261222_PART1.md)合计已校准 6/15 篇 arXiv 及 Google 邀请；其余 9 篇、后批排除样本和 Replace 未在本切片判断。未重复 Meta 或 Seed 的作者覆盖工作。

## Google 邀请：准入仅限防御性评估协议

独立打开 [Google Research 原邀请](https://research.google/blog/announcing-the-first-machine-unlearning-challenge/)，原站明示 `June 29, 2023`，按原站日期粒度归属，不补写小时。准入的是公开的**删除后模型验收口径**，不是去学习算法首发：给定已训练预测器、retain/forget 两个数据分区，提交更新后的预测器权重；从头只用 retain 数据重训是参考。评价同时看指定遗忘要求和模型效用，不用单个成功分数替代二者；超过完整重训时间某个比例即拒绝，邀请未给比例数值。原文只宣布 toy starter kit；其链接的[官方仓 README](https://github.com/unlearning-challenge/starting-kit#unlearning-on-cifar10)现列 CIFAR-10 示例，只作 toy 起步基线，不等同正式任务、同期最终规则或结果。证据到此为止，不收任何攻击路径，不作模型隐私或生产验收保证。

## arXiv：逐项准入

复读先前独立取得的 [06-29 当期综合榜](https://web.archive.org/web/20230629004734id_/https://arxiv.org/list/cs/new)（SHA-256 `c618ebac38c7117f4fef8c9c1d4a26bda764a587d7a8561917afbf61c8b70dcd`）；New 榜位与下列 exact v1 相符。日期据榜单，不以提交时刻替代，不由本切片推断全部首公开。

| 对象 | 校准 |
| --- | --- |
| #16 [Multimodal Global Workspace，2306.15711v1 §§IV–V](https://arxiv.org/html/2306.15711v1) | **准入。** 单模态专用模型预训练后冻结，共享空间的转换器利用配对监督及全体样本上的循环/半循环一致性。Fig. 4 的半循环能在特定条件下带来部分对齐，但弱于显式对比损失；配对比例小也仍可在每批重采样同一对。该证据改变有限配对下是否加入未配对数据与哪些损失，不证明无配对可解决一般对齐。 |
| #74 [SpotEM，2306.15850v1 §§3、4.3 / Table 1](https://arxiv.org/html/2306.15850v1#S3) | **准入。** 廉价全视频索引先提供语义覆盖，只有被选中的片段才消费昂贵特征，训练还用完整路径的蒸馏弥补。InternVideo 在 Ego4D NLQ 的具体设置以约四分之一计算成本保留 96.5% 原 MR@1，计算含索引特征提取；这不是 96.5 个绝对百分点、片段保留率或实测端到端时延。 |
| #87 [Hybrid Distillation，2306.15876v1 §§3–4](https://arxiv.org/html/2306.15876v1) | **准入。** 关系目标来自掩蔽教师，判别特征目标来自监督或对比教师，两教师不是取平均 logits。Tables 1–2 都有 ViT-B 对照；迁移表中 MAE+DeiT 不在每列胜过单 CLIP，ViT-L 另有不同训练数据和步数。作者附录报告 ViT-B 双教师约 1.2 倍单教师训练时间；保留互补收益及代价，不把不同规模混算成蒸馏增量。 |
| #110 [Confidence-Calibrated Ensemble Dense Phrase Retrieval，2306.15917v1 §§3–4](https://arxiv.org/html/2306.15917v1) | **准入。** 对多个切分尺度分别编码，基于各尺度 top-k 分数做温度缩放的 softmax，再按置信度选专家；不是裸分数平均，也不是免校准。Table 3 的 F1 来自受限候选集合（9 个 hard negatives、20 个随机候选）；不能等同无条件全库检索，另计多索引代价。 |

可交父作者逐项证据审阅；未评分、未作 Books 判断、未签日报 §6。
