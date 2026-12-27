# 04-20 Books 实际写入回执

[独立写前回执](BOOKS_PRE_INDEPENDENT.md)已通过，主协调授权两个局部独占位置。作者已读回实际正文与前后邻文，两段分别待主协调独立 POST；本文件不是整日验收。

| Owner | 实际落点与唯一标记 | 写后复核边界 |
| --- | --- | --- |
| `INFER-KV-CACHE` | [Ch45 高命中率段](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#高命中率首先是统计口径不是端到端加速比例)中，ASM 的对照段之后、流式 Session State 小节之前；`SF-2023-ARXIV-2301-09262` | 不改 ASM 的 `(a,Z)` 固定前缀定义。实际新增段为跨序列近邻取归一化 APM 再乘当前 `V`；矩阵大小、库驻留、检索及阈值反侧均保留。使用 [AttMemo v2 §6.8/Table 8](https://arxiv.org/html/2301.09262v2#S6.SS8)的稀疏模型组，不从 LLaMA 相似性诊断推启用后的性能。 |
| `INFER-TENSORRT-LLM` | [Ch49 量化前诊断分布](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果)中，WHT 多消费者段之后、SpinQuant 段之前；`SF-2023-ARXIV-2304-09145` | 不改旋转或整数 zero-point 规则。实际新增段使用 [Outlier Suppression+ v1 Eq. 3–4 / Table 4](https://arxiv.org/html/2304.09145v1#S4.T4)的独立平移与仿射补偿；列向量 `x'=x-δ` 对应 `b+Wδ`，BERT INT4 与 OPT-66B INT6 不混算，保需覆盖所有仿射消费者与非线性、残差、偏置不支持时的分责。 |
