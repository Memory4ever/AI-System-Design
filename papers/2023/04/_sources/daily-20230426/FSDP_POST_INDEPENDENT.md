# 2023-04-26 FSDP 实际写后独立复核

复核者：主协调（未写 Ch39 新段）
结论：通过，释放此局部；不代整日报道。

独立读回 [Ch39 FSDP 与 ZeRO](../../../../../books/part-04-training-system/39-zero.md#fsdp-与-zero-的关系)，实际 `SF-2023-ARXIV-2304-11277` 唯一，在 TP/DP 组合段后和 Offload 前。新段正确保留先后两个 stream、最后消费完成、阻塞 allocator retry、预取/参数到达以及不能只看常驻模型字节的区别。 [v1 §3.4 和 Fig. 6c](https://arxiv.org/html/2304.11277v1#S5.SS3)的 RegNet 没提速和 DeepViT 慢的反侧已在真实正文；不把论文固定在途量或局部 T5 的加速写成所有框架保证。原 Offload 讨论和 Ch36 分工未变。
