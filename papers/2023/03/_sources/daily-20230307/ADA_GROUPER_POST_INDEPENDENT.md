# 2023-03-07 Daily：Ada-Grouper 实际写后复核

复核者：本对话协调者（非日报和书稿作者）。对照[写前签字](ADA_GROUPER_PRE_INDEPENDENT.md)、[精确 v1 §§4–5](https://arxiv.org/html/2303.01675v1#S4)、[§6.2.1/Fig.6](https://arxiv.org/html/2303.01675v1#S6.SS2.SSS1)，实际读回 [Ch38 1F1B 后、Interleaving 前的相邻论证](../../../../../books/part-04-training-system/38-pipeline-parallel.md#1f1b缩短-activation-lifetime)与 `SF-2023-ARXIV-2303-01675` 的新段。

结论：此项 Books 写后通过，不是全日终验。新段承接现有 activation 最后消费者/提交边界，先给同 stage 较大前后向组的可运行重叠，再交还虚拟 stages 的路径；内部变化没有混成 stage 切分或权重重布局。实际文字保留提交/版本、同有效批量与归一化、P2P 依赖、完整步时和峰值显存门槛；共用第一轮 1F1B 基线明确不是实时匹配，没把整除写成所有 k 的有效批量等式，也不保证最优或等训练结果。原 1F1B 与固定组仍作为不合适时退路。
