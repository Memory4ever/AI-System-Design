# 2023-04-26 FSDP 写前提案（未写 Books）

唯一拟写 owner：`TRAIN-ZERO` / [Ch39 FSDP 与 ZeRO 的关系](../../../../../books/part-04-training-system/39-zero.md#fsdp-与-zero-的关系)。放在 TP group 与 DP/FSDP group 可组合段后、下一 Offload 一级论证前。现有 Ch39 写何时需要 all-gather 和 prefetch，Ch36 的 caching allocator 段写地址规划/一般外碎片；两者都没有解决这里的生产者 stream 提前请求、消费者未完成导致不可及时复用的现场判定。正文原证 [FSDP v1 §3.4](https://arxiv.org/html/2304.11277v1#S3.SS4)、[§5.3/Fig. 6c](https://arxiv.org/html/2304.11277v1#S5.SS3)。本提案不追写模型分割配方、现代 API 动作或绝对速率，不将 2023 论文写成产品首发。

> 参数分片节省的是常驻副本，展开参数的临时缓冲仍有自己的生存期。FSDP 可以在通信 stream 先为下一组参数申请 AllGather 输出，再在计算 stream 使用已经展开的参数。若 CPU 提交远快于 GPU 消费，后一 stream 尚未用完的缓冲不能提前交回缓存分配器，通信侧可能继续占块；这时活跃参数本身放得下，也可能出现昂贵的分配重试。[FSDP 的受限对照](https://arxiv.org/html/2304.11277v1#S5.SS3)让 CPU 等待以限制在途 AllGather（论文设置最多两个），为复用腾出机会，同时保留预取重叠。它只在分配压力已经干扰关键路径时可能净赚；DeepViT 对照约慢 5%，而 RegNet 没得到提速。验收应共同看 allocator 重试、active 与 reserved 峰值、通信等等待和整步时间；没有这类重试且参数到达已成瓶颈时，保原预取或重新调度，不能凭限流或常驻字节数批准通用提速。<!-- source-family:SF-2023-ARXIV-2304-11277 -->

尚需非作者 PRE 和 Ch39 写入锁确认。无授权不写实际 Ch39。
