# GenRet：实际写入交接

- [独立 PRE](BOOKS_PRE_INDEPENDENT.md)通过，主协调只授权 `AGENT-RAG` Ch76局部单段。已写入[对应小节](../../../../../books/part-07-agent/76-rag.md#码的可区分性生成覆盖与对象曝光是三份分母)，标记 `SF-2023-ARXIV-2304-04171` 位于视觉 SID 段标记之后、对象曝光段之前；作者从磁盘逐段读回，未改前后段。
- 精确 [v1 §3.3.1](https://arxiv.org/html/2304.04171v1#S3.SS3.SSS1)支持训练下一位时保持已有 prefix，不等推理位置掩码或跨版本兼容；§5.4/Table 5 碰撞返回所有匹配项并任意打乱，部署不可代排序；§5.5/Table 6 的索引时间不含神经训练，在线的 Top-K 与费用独立验。
- 主协调已独立读实际段落、唯一标记和相邻两段，见[独立 POST](BOOKS_POST_INDEPENDENT.md)。授权位置已释放，不再写 Ch76；不代整日通过。
