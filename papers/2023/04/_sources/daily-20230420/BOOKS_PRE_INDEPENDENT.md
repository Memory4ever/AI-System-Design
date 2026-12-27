# 04-20 两处 Books 写前独立复核

复核者：主协调（非提案或写入者）。两处窄段通过；写后分别复核，不是日报终验。

- Ch45 `INFER-KV-CACHE`：[AttMemo v1](https://arxiv.org/html/2301.09262v1)原有语义近邻索引和 APM 复用，不把 v2 当首次；[v2 §6.8/Table 8](https://arxiv.org/html/2301.09262v2#S6.SS8)补高稀疏基座的保守、激进对照，准确率 90.31→89.69/82.97。当前 Ch45 的 ASM 固定 prefix 后复用分块聚合统计；用不同序列的归一化 APM 与当前 V 不同，也不是 exact KV；须说明反侧、索引权重矩阵的尺寸与驻留，以及质量不好时回精确路线。不要由 v2 的 LLaMA 相似性诊断推出真正启用、大模型吞吐或生产指标。
- Ch49 `INFER-TENSORRT-LLM`：[Outlier Suppression+ v1 Eq. 3–4 与 Table 4](https://arxiv.org/html/2304.09145v1#S3.SS1.SSS1)保持列向量 `x'=x-δ` 时使用 `b+Wδ`，分开为了消除偏移与压缩范围。原 WHT/SpinQuant 旋转之间没有已写的通道重居中与全消费者仿射偿还，BERT INT4 和 OPT-66B INT6 保不同口径，不把低位对照叫无损。支持能吸收的仿射消费边界，拒绝跨残差等不具备条件的直接移植；仅写对应一段，不取代旋转或原零点规则。
