# 2024-02-24 Daily：末批九项的独立证据复核

复核者：本对话主协调者，非报告作者。沿用[原榜与准入](INDEPENDENT_ADMISSION_LAST.md)，核九项 §3/4 实际版本、核心对照与 Books 判断。不是复现实验，不代既有 27 项的回执。

| 原件 | 确版核对与 Books 处置 |
| --- | --- |
| N44 [Multi-Reward Weighting](https://arxiv.org/html/2402.14146v1#S4.T2) | 60.25/56.80 是同双风格两分类器联合通过，PPL 与 bigram 各另验。稀少/冲突组合的失败及判别器分布限制保留，只报告普通聚合。 |
| N154 [OpenTab](https://arxiv.org/html/2402.14361v1#S5) | Table 5 的正确表条件、累积消融与 Table 6 的 open/top2 对比正确；不能把结果已返回当 SQL 语义或完整回答正确。[Ch76](../../../../../books/part-07-agent/76-rag.md#L118)已有检索与交付分别验收，不需另写专用管线。 |
| N181 [VPDD](https://arxiv.org/html/2402.14407v1#S5.T1) | 10 demonstrations / 25 episodes per task / 3 random seeds 为 Table 1 的模拟口径；包含两向反例且 RGB 输入和对照 RGB-D 不对称。[Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-conditioned-transition)已分视频表征与动作监督及反馈，不取实际操作或安全外推。 |
| N315 [Q-Probe](https://arxiv.org/html/2402.14688v1#S6.T1) | Tables 的 464 道训练题与 48 候选是不同分母，有限候选、API 表征和带中间层的实验不互换。[Ch20](../../../../../books/part-02-model/20-sampling.md#L679)已按有限 proposal 支持、评分输入和总费设边界，普通代码任务数值留报告。 |
| N338 [Causal Structure](https://arxiv.org/html/2402.14735v1#S4) | Theorems 1–2 是受限构造、有效长度和非退化的当分布/OOD 定理；χ² 互信息信号属于初始阶段和相应成对项。多父例不继承同一个训练保证，不推广语言因果。 |
| N350 [OOD Preference Learning](https://arxiv.org/html/2402.14760v1#S4) | §3 的双层学习与目标域策略更新并存；Fig. 3 用四域分组分类器，Table 3 是对另外主题用代理评议，不据摘要总数重组异质分母。只报告各自比较，不承诺跨域无须适配或人类真值。 |
| N351 [MT-Bench-101](https://arxiv.org/html/2402.14762v1#S3.T2) | Table 2 的 13/1388/4208 与 §4 的最差轮聚合和 Fig. 6 的金标/自生成历史对照匹配。分数随轮变化不等自由滚动质量或对齐方式的因果。 |
| N372 [CriticBench](https://arxiv.org/html/2402.14809v1#S4) | Fig. 6 判原答的相关性不延续到修订后准确，Fig. 8 相对各模型自评零点是批评分数。只读普通聚合；[Ch80](../../../../../books/part-07-agent/80-reflection.md#L158)已有 judge 与最终修复净值分责。 |
| N374 [Entity Tracking](https://arxiv.org/html/2402.14811v1#S4.T1) | Table 1 是同基座上的回路与基线；随机 0.01 和原回路 .73/.72 与完整 .82 报在正确行，Fig. 4 是受控移植不是普遍机制不变。仅报告。 |
