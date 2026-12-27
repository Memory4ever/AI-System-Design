# 2023-03-15 Daily：OCCL 实际写后复核

复核者：主线程，非日报或本书段作者。实际读 [Ch36 的新增段](../../../../../books/part-04-training-system/36-distributed-training.md#并行策略怎样消费通信原语)及 NCCL、FlowMoE 两侧原段，对照[写前](OCCL_PRE_INDEPENDENT.md)、[确版 §3.1](https://arxiv.org/html/2303.06324v1#S3.SS1)与[论文测量](https://arxiv.org/html/2303.06324v1#S5.SS2)。

通过。段落实际落在 NCCL 本地提交顺序之后、尚未开工的 FlowMoE 块重排之前。新增的责任是已启动 collective 的安全让出和同身份重续：保存动态 chunk/primitive/slice，沿用对应承载已提交读写的 connector，仍保持 ranks、算子、buffer 独占和完成回收；并明确参与方 progress、状态与常驻资源开销、端到端回退和不等于训练 checkpoint／超时回滚。前后段职责未改，不承诺任意执行器可抢占、无死锁保证或速度。日报原 §5.2 小缓冲历史反侧只留为现有证据，不迁为书内速度结论。此次正文采用的源族 `SF-2023-ARXIV-2303-06324` 未扩范围。
