# 2023-04-26 FSDP 写前独立复核

复核者：主协调（非提案与拟写书者）
结论：通过 Ch39 窄幅写入，写后另核实际正文。

- [v1 §3.4](https://arxiv.org/html/2304.11277v1#S3.SS4)明确将提前分配的通信端和读展开参数的计算端分 stream；分配的生命周期边界是最后消费 kernel，不是 CPU 提交成功。仍不能复用时新增常驻块，若消费 stream 的分配失败，需要可能阻塞的 allocator retry。双在途是论文实现的局部限制，不宣称所有现代 FSDP 路径和硬件都固定为二。
- [§5.3/Fig. 6c](https://arxiv.org/html/2304.11277v1#S5.SS3)给实际负例：RegNet 9B 未获提速，DeepViT 8B 约增加 5% 开销，T5 11B 情况受益。量化叙述须绑节点/模型/batch 的具体口径；写书可不引用倍数。allocator retry、active/reserved 峰值、参数到达等待与整步时间均是不同观测，不能从分片后的常驻字节倒推净加速。
- 实读 [Ch39 位置](../../../../../books/part-04-training-system/39-zero.md#fsdp-与-zero-的关系)前后。放在 TP/DP 组织区别后、Offload 前，只处理展开缓冲与预取时序，不另写 Ch36 的通用 allocator 或更慢层状态放置。不将此文当产品首发。
