# cuSync：独立写后核对

复核者：主协调，非段落作者。实际读回 [Ch49 正文](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合范围与调度粒度都受真实资源约束)，唯一标记 `SF-2023-ARXIV-2305-13450` 位于行内归约与 block cluster 例之间。原文 [v1 §IV.B–D、V 和 Fig.3](https://arxiv.org/pdf/2305.13450v1#page=5)支持“取得执行资格”和“数据块就绪”两个信号分责；写入没有把等待 kernel 的退出称为完整生产或任意工作负载的前进保证。省略等待只限原作者的同 wave 资源条件，报告与书稿仍未把局部测量当完整 Serving 净利。相邻 RMSNorm 的部分和与 cluster 的相位约束保留；保显式顺序及成熟融合回退，未发现范围漂移。

结论：通过。只验收该实际 Books 段与采用边界，不代替整日报复核。
