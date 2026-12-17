# 2023-12-15 SwitchHead 写前核验

协调方：主对话。消费 [非作者精确证据](EVIDENCE_PERFORMANCE_THREE.md)，并复看 [v1 §2.2 Eq. 7–10、§3.1/T1 与 §3.3](https://arxiv.org/html/2312.07987v1#S2.SS2)，不重复做同家族首公开判定。

唯一 owner 为 `MODEL-MULTI-HEAD-ATTENTION` [Ch15](../../../../../books/part-02-model/15-multi-head-attention.md#一个-gqa-分组例子)，在「这一区别决定了该比较什么」的训练型共享评分说明之后和「如果不能重训已有 MHA checkpoint」的请求内近似之前。现有 GTA 定义公共评分后从同组 latent 取方向，CHAI 定义已有运行时近似；独立增量是把专家容量绑到源 token 的 V 和目标 token 的 O 而不为每个专家另造 score matrix。论文的通用方案可以把 Q/K 也专家化，主配置经过消融后保留每头的一对固定 Q/K 投影，不把它写成所有头共享。保序列二次依赖、已测规模/局部反例和布局费用，不添加推理速度数字，不把选择 V/O 写成任意 MHA 权重的无损转换。另找非写入者实查保存后的相邻和原文边界。
