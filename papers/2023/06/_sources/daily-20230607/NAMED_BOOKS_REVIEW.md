# 2023-06-07：具名漏项的独立 Books 复核

复核者：本轮主协调对话，非 [拟稿](BOOKS_PRE_NAMED_MISSES.md)和下列 Books 段落写入者；写入者 `01a29bc9-62d7-70f3-a6b1-fe7ffaa97261`。实际通过只对记录的段落，不代表 06-07 整日在 §6 通过。

## 首批精确写前与实际写后均通过

先读确版及直接相邻论点，给作者修订意见，并将可写范围限制在五个具体 owner；落盘后重读实际 diff 的新增段和两侧，未将既有 IFactor、Tutel 或 LOMO 改动混入本次。

| 确版与 Books 位置 | 实际写后检查 |
| --- | --- |
| [#149 v1 §§2–3](https://arxiv.org/pdf/2306.02003v1) → [Ch62](../../../../../books/part-06-ai-infrastructure/62-gateway.md#学习式路由先限制候选再优化效用) | AutoMix 的调用路径 → 本次 cache miss 成本 → Cache & Distil 重训用途，三个角色未混。段内保有限请求支持、固定分布、同容量、精确命中、命中成本零，不声称生产最优。 |
| [#535 v1 §§3、4.3](https://arxiv.org/html/2306.02824v1#S4.SS3) → [Ch21](../../../../../books/part-02-model/21-moe.md#路由条件与打分几何改变匹配依据) | 前一段 ClusIR 是条件匹配，本段双硬化才取得 support bound，后一段 router/expert 参数耦合。实际保留两软阶段反例和实测 dispatch，不把 `k` 承诺为必达或加速。 |
| [#57 v1 §§3.1–3.2](https://arxiv.org/html/2306.01828v1#S3) → [Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#next-observation-generation) | 实文拆开固定后帧改前帧的示踪与固定前帧把选中块挪到假设后帧的共动；紧邻状态阈值诊断及未来关系预测，无真实动作语义或控制保证。 |
| [#938 v2 Fig.2、Appendix B](https://arxiv.org/html/2301.10448v2#A2) → [Ch76](../../../../../books/part-07-agent/76-rag.md#reranking-与-context-packing) | LAIT 的评分消费者保留，增加的是生成 reader 活层、token 级 passage 状态和 decoder 不免费。冻结/部署计时的 MQA 配置差写在实际正文，没有当成主实验的等量 FLOPs。 |
| [#1019 v2 §4.4/Fig.7](https://arxiv.org/html/2303.14633v2#S4.SS4) → [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#training-memory-contract-必须覆盖组合峰值) | 紧随整步组合峰值后、内存碎片实例前，写的是可行档位的选择；4/8 A100 比较按单步算，明确达到目标的步数和硬件费仍需另算。 |

#1091 [DecompX v2 Table 3](https://arxiv.org/html/2305.10614v2) 的 personal/possessive pronoun 低于近邻基线；[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#重建解释预测与干预效度分别验收)确有内部还原、外部干预分责，赞成不改。

## 后批三项实际写后通过

非同一作者在上一回合核 [三个写前稿](BOOKS_PRE_REMAINING_NAMED_MISSES.md)、确版和实际段落，批准后才写。再次从磁盘读完整新增段及两侧；本次未改 Books。

- #80 [VisualGPTScore v1 §4、Table 2](https://arxiv.org/html/2306.01879v1#S4) → [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#calibration-必须寻找隐藏-regime)。先讲对象在场的视觉/先验控制，再讲每张图均要选对字幕的配对 Text Score，不假装 Group Score 或名义去偏；后续 CRG 的概率估计是另一个案例。语言固定排序不能过互换的严格条件，未把倒数校正当普适。
- #178 [ODE vs. SDE v1 §§3.4–3.5](https://arxiv.org/html/2306.02063v1#S3) → [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#终点偏好人口控制与逐步反馈对应不同目标)。从 AdaSDE 的有限步随机误差转到小扰动注入时刻，再进入精确 score 下的有限步检查。实际保强凸等条件、受测末段反例和「上界不证明普遍更差」，无部署单值建议。
- #295 [SWEET v1 §§4.1–4.2](https://arxiv.org/pdf/2306.02307v1#page=6) → [Ch17](../../../../../books/part-02-model/17-transformer-layer.md#停止器需要训练与部署两份信息边界)。停机先验之后紧接共享前向/梯度只归本段、低数据分类及深出口反侧，再转 Ouro 的 gate 训练；实文没有把少经过层数当生产延迟。

三段各只有一处该来源标记，稿件中的其它待复核候选不随本回执签收。
