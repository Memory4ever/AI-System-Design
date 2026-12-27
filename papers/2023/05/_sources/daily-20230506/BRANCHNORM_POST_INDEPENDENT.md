# 2023-05-06：BranchNorm 实际写后独立复核

复核者：本轮主协调，非 Ch17 实际写入者。结论：通过，仅写后，不代整日。实读 [Ch17 已存段及其前后文](../../../../../books/part-02-model/17-transformer-layer.md#从-pre-norm-到可控-post-norm问题不只在-norm-的位置)，唯一 `SF-2023-ARXIV-2305-02790`。介于前面固定比例及 Pre-Norm 适用边界，和后面 ResiDual 的独立累积路径，无覆盖原机制。核原 [v1 Eq.7–8/Table 1](https://arxiv.org/html/2305.02790v1#S3.SS2)：按实际训练进度只开变换支路，Norm、carry 不切换；保恢复阶段、宽深与预算及回退。29.7/30.7 只限 WMT17 En–De 的 50L/50L 重实现对照，没有统一稳定界，也不以 BLEU 签更快或 decoder-only。实际章内构造、前后依赖与拟采用内容一致，释放该局部位置。
