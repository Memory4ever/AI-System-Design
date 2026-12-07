# 2024-01-26 Books 写后独立复核

复核者：主协调者，非日报作者、非 Ch63 段落写作者。实际检查 [Ch63 Cross-API Sharing](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#cross-api-sharing-要同时拥有-scheduling-domain-与-address-space) 的 `SF-2024-ARXIV-2401-13354` 正文、前后论证及 [日报 §4](../../26/README.md#4-证据与知识整合)，对照[写前判定](INDEPENDENT_BOOKS_PRE.md)及 [v1 §§2–5](https://arxiv.org/html/2401.13354v1#S2)。

结论：书稿写后通过。段落位置从同卡共享的合法条件转到远端执行资格，再进入合法范围内的预测排序；同步往返、传输、可重叠部分分开，没有把所有 API 延迟视为可隐藏。句柄/顺序、分配释放、错误后状态是工程验收前提，不冒称在论文中证明故障可恢复。v1 Table 5 的 A100/GPT-2 本地相对 RDMA+opt，batch 1 是 83.7 对 71.3 ms，batch 512 是 385.4 对 393.4 ms，支持净增益符号可以随 workload 变化，不支持资源层 SLA 或新网络算法保证。书稿留出本地/整卡回退，没有混同远程 API、collective 与 P/D。只覆盖本日一处实际书稿写入；不能代替其余候选和整日验收。
