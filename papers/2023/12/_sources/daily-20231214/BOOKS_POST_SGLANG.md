# 2023-12-14 SGLang 独立写后核验

复核者：Codex（未写本日报作者正文或目标书稿）。仅核 [PRE](BOOKS_PRE_SGLANG.md) 授权的实际历史差额和邻接，复用[非作者确版证据](EVIDENCE_REVIEW_FIRST_BATCH.md)，不代 §6。

结论：通过

- `INFER-SGLANG` [Ch51 Prefix Tree 小节](../../../../../books/part-05-inference-system/51-sglang.md#prefix-tree-怎样节省-work) 中 `SF-2023-ARXIV-2312-07104` 唯一。实际 diff 只加一段：上接 v2 的引用计数、叶 LRU、长匹配优先，下接同 token 前缀、结构化状态与跨 worker 的导航；相邻文本和原适用边界未改。
- 复核 [v1 §5.2](https://arxiv.org/html/2312.07104v1#S5.SS2) 和 [§6.4.1](https://arxiv.org/html/2312.07104v1#S6.SS4.SSS1) 的责任链：后端查的是已存在的树，不为整条等待队列建共享索引；解释器遇到显式 `fork` 识别高概率公共前缀，先做前向并由后端入树，后续分支才有可复用状态。仅把前缀网络请求先发出去不意味着它已计算或仍驻留；落盘段将兼容身份、物理 KV 和可消费资格留给后端，未授提示或任意 API 命中保证。
- 新段保热前缀/少分支/争算力时的回退，没有混入 v1 §6.3.2 的 CPU 到 GPU 预取、v2 语法约束或现版默认能力；也没有从 Fig.10 推公平性、SLO 或通用速度。`git diff --check -- books/part-05-inference-system/51-sglang.md` 无输出。未改共享章节或日报状态。
