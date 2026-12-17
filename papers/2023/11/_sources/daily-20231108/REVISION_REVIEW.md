# 2023-11-08 Daily：重要修订定点作者核

只比较 2023-11-07 CS Replace 原榜中的确版及其直接父版本；以下尚未独立验收。

- #957 [RA-DIT v2](https://arxiv.org/html/2310.01352v2#S4) → [v3](https://arxiv.org/html/2310.01352v3#S4)：§4 Commonsense/Table 3 的 v2 原行是 RA-DIT 65B 关闭 retrieval（74.5），v3 只是把这条重标为 w/o retrieval，新增打开 retrieval 的行（74.9）。BoolQ 86.7→85.6、OBQA 58.8 不变，不能把平均差当作逐任务正效。v3 尚保旧 caption 的 without retrieval，按行名和相邻正文共同解，不忽略 caption 滞后。§2.4 脚注只说明冻结 context encoder 使已有 index 无需重建，v2 已实际冻结，并已有双 encoder 效果对照；不是新冻结机制或新增索引成本测量。仅限新增对照，不重复评分，Ch76 仅报告，待非作者校准其为实质增量。
- #862 [Is RLHF More Difficult v1](https://arxiv.org/html/2306.14111v1) → [v2](https://arxiv.org/html/2306.14111v2)：v2 §3.1 在正文显写 beta=epsilon0²/4，但两个确版 Appendix B.3 的 Lemmas B.6/B.7 与 Theorem 3.4（v2 编为 4）的证明起点已用同一个 beta 与 m，oracle 查询上界也同。v1 已有两类归约、P-OMLE 白盒及 K-wise 讨论；这项参数声明排除为旧证据，不把题名、引用变化当作新算法。此核只关闭 P2R 参数与上界，不断言其余附录全等或证明能直接外推生产 RLHF。

下个停点：其余 Replace 按长上下文、检索、训练并行、量化、评估、推理关键词拓展，先判断累计重要性，再取精确父子全文，不把后版代入。#1035 仅医疗范围排除，不采专域训练细节。
