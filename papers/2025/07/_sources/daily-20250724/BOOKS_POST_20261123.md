# 07-24 STWeaver 独立写后复核

复核者：主会话（非写入者）。实际读回[Ch36 训练组合峰值](../../../../../books/part-04-training-system/36-distributed-training.md#training-memory-contract-必须覆盖组合峰值)的新增 STWeaver 段及两侧正文，回查[精确 v1 §§4–5、7–8](https://arxiv.org/html/2507.16274v1#S4)和[写前回执](INDEPENDENT_EVIDENCE_20261123.md#stweaver-写前窄范围)。**通过。** 新段分清生存区间与地址规划、动态复用／fallback、实在活对象与 allocator 峰；不会把计划看到的 free 当跨流完成，也没有把容量改进和不同可执行配置造成的吞吐差当同布局优化。相邻段仍依次说明总峰、阶段交接和 host offload，没有重复占有 Ch54。保原在线分配退路和成本，只签实际书稿，不签日级。
