# 2023-12-21 Daily：两处 Books 写前协调

当前为日报作者提案。[首批独立证据](EVIDENCE_RECHECK.md)已支持两个窄差额；落点及共享写入仍由主对话批准和分配。本文件不授权写入、不声称已经整合。

## LatestEval · Ch66 · PLATFORM-EVALUATION-SYSTEM

- 拟接在[污染校正需要主动干预](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#污染校正需要主动干预而不是事后猜测)的 surface-shortcut / clean twin 论证旁。现有段说明如何探测捷径、留 lineage 和重测语义；补的是每次刷新时，遮蔽操作须分别验「保留文本仍可答」「不能原样抄答案」，另验参考答案对来源忠实，不能以来源够新或一个总分替代三个责任。
- 证据：[精确 v1 人评表 3](https://arxiv.org/html/2312.12343v1#Sx6) 的 200 文档/783 题、每题至少三次评分；三类错误是不同诊断。标记 `SF-2023-ARXIV-2312-12343`。不得说原流水线已用这三道实时过滤，不拿低重叠或任一探针负例认证闭源训练污染为零。保既有直接数据血缘、留出与人审费用。

## LLM in a flash · Ch54 · INFER-GPU-MEMORY

- 拟接在[模型大于内存时 Storage 成为显式权重层级](../../../../../books/part-05-inference-system/54-gpu-memory.md#模型大于内存时storage-成为显式权重层级)的按相邻 token delta 读取论证之后、MoE 转段之前。现有段说明少搬字节及预取/误取；补的是总读取字节在报告精度下相近也可能不同 I/O，单神经元上投影行和下投影列合包有连续读收益，但按共同激活合包反可使热门项被多包重复读取。
- 证据：[精确 v1 §3.2、Table 2](https://arxiv.org/html/2312.11514v1#S4)：OPT 6.7B、16-bit、M1 Max、DRAM 6.5 GB，移动量表中均报 0.2 GB，I/O 164 → 87 ms；不声称严格逐字节相等，也不把 I/O 改写成端到端、并发、现代量化或生产 SLA。与后文 PowerInfer-2 的先读 Gate 再补权重，以及独立的热 GPU／冷 CPU 执行分支保留区别。标记 `SF-2023-ARXIV-2312-11514`。
