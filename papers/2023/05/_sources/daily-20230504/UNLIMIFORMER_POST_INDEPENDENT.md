# 2023-05-04：Unlimiformer 实际写后复核

复核者：主协调，非日报或书稿作者。实际读回 [Ch22 对应小节](../../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择)，与 [exact v1 §2.3 和 §6.3–6.4](https://arxiv.org/pdf/2305.01625v1#page=3)、[作者写后交接](UNLIMIFORMER_POST_HANDOFF.md)对照。结论：通过。`SF-2023-ARXIV-2305-01625` 紧邻 hash selector 与层次索引，区分共享存储的对象与每头／层的独立查询；矩阵转置和仅为选中项生成 value 符合原式，原输入分块、近邻候选误差和 softmax 的分母仍分开。WikiSum 反侧及编码、建库、跨设备和完整生成成本贴在机制处，不把它变成 decoder-only KV、任意长度有效或生产速度保证。该章本日报写权释放；此回执不代整日验收。
