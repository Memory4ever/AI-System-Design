# 2023-12-21 Books 实际写后独立复核

复核者：Nearest（非 12-21 日报作者、非两处共享书稿写入者）。按[写前回执](BOOKS_PRE.md)复读工作树中的标记、实际正文、前后论证及两篇确版原文。这是两处实际写后状态，不签日报 §6，不复核 12-22 的不同改动。

| 材料与实际落点 | 独立写后结论 |
| --- | --- |
| LatestEval，`PLATFORM-EVALUATION-SYSTEM`，[Ch66 污染校正](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#污染校正需要主动干预而不是事后猜测)，`SF-2023-ARXIV-2312-12343` | **通过。** [精确 v1 Human Evaluation / T3](https://arxiv.org/html/2312.12343v1#Sx6.SSx3)确为 200 文档对应 783 题，每题至少三次评分；参考答案对来源忠实度、遮蔽后可答性、再现答案可直接抄录性是不同诊断。实际书稿把抽查、隔离及独立留出复测写成设计建议，不冒称原流水线已执行三道实时过滤。前段保留 clean twin、lineage 和重测覆盖/排名，后段仍分开估计疑似重叠影响；新鲜、低重叠与正确作答都不认证未知训练库无污染。 |
| LLM in a flash，`INFER-GPU-MEMORY`，[Ch54 Storage 层级](../../../../../books/part-05-inference-system/54-gpu-memory.md#模型大于内存时storage-成为显式权重层级)，`SF-2023-ARXIV-2312-11514` | **通过，原限定已销项。** [v1 §3.2](https://arxiv.org/html/2312.11514v1#S3.SS2)实有同一 FFN 神经元的上下投影合包，也报告共激活邻居合包反复读取热门项的反例。[§4.1/T2](https://arxiv.org/html/2312.11514v1#S4.T2)是 OPT 6.7B、16-bit、M1 Max、DRAM 6.5 GB，列中 Flash→DRAM 均显示 0.2 GB，I/O 164→87 ms，只支持按表精度相近和 I/O 差异，不是逐字节相同或端到端时延。已在 Ch54 正文第 649 行复读写入方的新句，实际改为 OPT 6.7B、16-bit 权重和 M1 Max 的 I/O 对照，不再假定单序列、批大小或并发。前次已通过的相邻边界不重做：相邻 token 权重差集、PowerInfer-2 的 Gate 后补段、热/冷 CPU/GPU 分处执行仍是不同分支。 |

两个精确 `source-family` 标记在 Books 各出现一次，均不在索引缓存区的差异中；前次两章节的 `git diff --check HEAD --` 通过，本次 Ch54 同项复查通过。未修改共享书稿或日报。Ch66 和 Ch54 两处均可登记整合；本回执不是日报 §6。
