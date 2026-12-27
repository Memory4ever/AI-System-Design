# 2023-05-04：Unlimiformer 实际写后交接

这是写入作者的磁盘读回，不是独立 POST，也不代整日验收。

- 主协调独立审 v1 §§2.1–2.3/Eq.2、§6.3/Fig.3/Table 6 及 Ch22 相邻 selector/MemOnce 内容后，授 `MODEL-LONG-CONTEXT` 单段写权。原提案：[UNLIMIFORMER_PRE](UNLIMIFORMER_PRE.md)。
- 实际写在 [Ch22](../../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择) hash selector 完整说明之后、pyramid 索引之前，唯一标记 `SF-2023-ARXIV-2305-01625`。读回行向量 Eq.2 的转置、每层每头各自 query 但共享 encoder-state 索引、只给选中项投影 value。ANN 漏选、Top-K 重归一和输入 chunking 各自限清；没有 decoder-only 因果 KV 外推。远处的 MemOnce 原段不变，它是压缩源及跨层复用同一个候选集合的另一设计。
- 后半保 WikiSum 的 TF-IDF/1,024-token 反例，完整编码、建索引、设备驻留/传输、逐步查询和端到端耗时，以及短输入重排和可负担的全量 cross-attention 回退。作者读了原段及两侧，实际 diff 比写前只新增这一个段落和必要空行，原其它改动保留。
- 整日交接：§3 与 §4 一一对应 24 个家族（22 个 v1、2 个重要修订），包括 MTrainS 前稿排除与 01547 外部日期隔离。请先独立核这一个实际 Ch22 段，再逐日核 §2–5；当前仍为进行中。
