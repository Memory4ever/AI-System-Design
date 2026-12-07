# 2024-01-30 Daily：实际 Books 写入独立复核

复核者：主协调者（非日报作者及本次 Books 写入者）。对照[写前采用边界](INDEPENDENT_BOOKS_PRE.md)和实际日报 §3/§4。

- [Ch37「TP Degree 的约束」](../../../../../books/part-04-training-system/37-tensor-parallel.md#tp-degree-的约束)：实际新增为列表及固定模型选较小 TP 后的一段；以未冻结结构为条件，待交付的不同目标各验至少一套可行布局。没有指定同一个 `p` 或把 6/8 GPU、tile 或 FLOPs 变成通用最优规则；权重重分及数值回归、KV 复制、通信、实际 kernel 和资源条件均在。后续 SP/CP 的分责未改。与 [v1 §§III、V、VII-A](https://arxiv.org/html/2401.14489v1)及日报落点相合。通过。
- [Ch76「先拆开证据交付、实际消费与评价人口」](../../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口)：实际插在四条件诊断之后、EviCast 分层校准之前；固定同一题、reader 和支持，区分相关无支持、随机无关和位置，不把检索训练改成 reader 诊断。由 [v1 Tables 1–2](https://arxiv.org/html/2401.14887v1#S5)核有限任务有相反读数，等 token 和单独验 citation/拒答明确为工程建议而非原实验；截断和线上禁外推保留。与日报落点相合。通过。

两个 `source-family` 标记在对应正文各出现一次，作用域内差分和空白检查无新增问题；保留工作树原有其它更改。仅两个实际机制通过，不替代日级来源与候选复核。
