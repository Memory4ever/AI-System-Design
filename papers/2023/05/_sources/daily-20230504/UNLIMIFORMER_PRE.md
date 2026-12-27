# 2023-05-04：Unlimiformer Books PRE 提案（尚未批准）

- Owner：`MODEL-LONG-CONTEXT`，只建议在 [Ch22 保留可寻址历史](../../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择)的 query-aware selector 与层次索引之间补一个短段，不改其它章。现有小节已写 hash selector、pyramid keys 及路由召回和执行税，但未在此处写 encoder-decoder 可通过换被索引对象省去头／层私有索引。
- exact [v1 §§2.2–2.3/Eq.2](https://arxiv.org/pdf/2305.01625v1#page=3)把 `(h_d W_q)(h_e W_k)^T` 重排为 `(h_d W_q W_k^T) h_e^T`。固定 encoder 尾层表示作为一个索引，层和头各有自己的组合 query 权重，收到候选才投影成需要的 value。保留的是相同分数目标和可寻址状态，改变的是度量被实现在哪侧、在哪儿存表示。相同内积不是 ANN 候选或 Top-k softmax 与原 dense 完全等价，不使 decoder-only 因果 KV 可同样复用。
- [§6.3–6.4/Table 6/Fig.3](https://arxiv.org/pdf/2305.01625v1#page=7)明确有 WikiSum 的 TF-IDF/1,024-token 反例和全输入编码、建库及查询费用。保持相同文档、命中率、摘要质量门槛与输入分段，加总 CPU/GPU 内存、跨设备取数和端到端耗时；不采用「无限上下文」「免费检索」、任意注意力或无损延迟外推。质量或整机成本失配可用较短可信上下文、重排或保原完整读取。
- 原件 `/tmp/asd-may01-10/0503/2305.01625v1.pdf`。请非作者核实证据边界、章节已有内容和写权分配。当前只写报告和 sidecar。
