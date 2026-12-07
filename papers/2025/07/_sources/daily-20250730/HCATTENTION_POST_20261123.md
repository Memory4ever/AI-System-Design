# 07-30 · HCAttention 独立实际写后

复核者：主会话，非本日报和 Ch45 段落写者。已对 [实际 Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#eviction-与-offload)、[实际拟文及证据](EVIDENCE_BATCH_01.md#hcattention--250719823)和 [v1 §3.2 Eq. 2–5](https://arxiv.org/html/2507.19823v1#S3.SS2)。

**通过。** `SF-2025-ARXIV-2507-19823` 唯一实际段在磁盘索引取回完整 K/V 后、视频段前。选中位置与近似权重发送到 CPU，完整 V 留在冷端，加权结果才返回 GPU；不替选中项重做 softmax，少读不等永久逐出。发布时间与在途读取是书稿建议的生命周期条件，不是论文声明复现过原子协议。全评分、排序、传输、等待、驻留和随机读取都计费；未用 4M 容量作长文质量或 P99。只签这处实际新增及邻接，不签整日。
