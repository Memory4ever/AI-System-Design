# 2025-07-22 Books 独立写后复核

复核者：主会话（非两处章节的写入者）；本记录只签实际 Books 正文，不代替日报独立验收。

- **NABLA / `MULTIMODAL-GENERATIVE-PARADIGMS`：通过。** 阅读[实际段落](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#current-step-adaptive-and-local-attention-support)及上、下相邻段，回查[固定 v1 §3.1.2–3.1.3](https://arxiv.org/html/2507.13546v1#S3.SS1.SSS2)。块内 Q/K 平均和逐头 CDF 只产生动态候选掩码；与 STA 的固定掩码取并集，在所选原始块上计算 attention。正文没有把这一做法混为跨步索引或缓存复用，保留掩码构造开销、质量和密度边界与完整 attention 退路；没有采用跨配置的加速对比。
- **DistFlow / `TRAIN-DISTRIBUTED-TRAINING`：通过。** 阅读[实际段落](../../../../../books/part-04-training-system/36-distributed-training.md#rl-stage-consumption-layout)及相邻轨迹身份、阶段队列段，回查[固定 v1 §6.2 和图 7–8](https://arxiv.org/html/2507.13833v1#S6.SS2)。DP 2→4、全局 64 条、下游每 rank 16 条以及跨节点分片、转发和拼接均符合原例。相同 DP 的本地快路径另设样本、rank 和节点映射前提；切片就绪及缓冲区回收明确是工程前提，不冒充论文验证的容错协议。未将数据面重分片当作 Planner、policy 身份、训练目标或收敛保证。

两处均有唯一 owner、正文机制增量、原有方案和回退边界、固定 v1 引用及 source-family 标记。未对其他章节或本日其余候选签收。
