# 2023-06-07 Tutel #815：Ch36 独立写前

复核者：本轮主协调，非拟文作者。复核 [单段拟稿](TUTEL_PROPOSAL.md)并实读 [v1 §§3.2–3.4](https://arxiv.org/html/2206.03382v1#S3.SS2)与[v2 §3.1、Table 4](https://arxiv.org/html/2206.03382v2#S3.T4)、[§3.3](https://arxiv.org/html/2206.03382v2#S3.SS3)、[§4.1](https://arxiv.org/html/2206.03382v2#S4.SS1)和 [Fig.12](https://arxiv.org/html/2206.03382v2#S5.F12)。v1 已让不同计划分享常驻权重布局并在线选流水深度和算法；v2 的数学等价比较只在相同已接纳 token 以及同一权重切片上成立，增量为中间并行级、以临时组内参数聚合换 token 副本及预建联合配置字典。图与模型不能支持全训练最优或无额外费用。若变更容量上限导致接纳集合不同，比较对象已不同；不混入论文所述的另一种 admission 选择。

[Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#moe-多维并行必须共享一份-token-dispatch-contract)现有顺序先定路由/capacity 再定传输和并行；后文局部 tile 就绪不是同一层决策。Ch35 保持资产/恢复分责，Ch37 仍解释算子级分片，[ROADMAP](../../../../../ROADMAP.md) 中此处唯一 owner 为 `TRAIN-DISTRIBUTED-TRAINING`。批准 Epicurus 只在拟稿所列两段之间写一个自然段；不改任何其它已存在内容。建议将末尾成本句紧收，保持后文能从选好执行计划过渡到 tile readiness。本回执仅为写前，实写后由非写入者读回新增正文和两侧再决定。

## 实际写后通过

非写入者实际读回 [Ch36 新增单段及前后](../../../../../books/part-04-training-system/36-distributed-training.md#moe-多维并行必须共享一份-token-dispatch-contract)。旧段保联合拓扑配置的收益和风险，新段限制在当前步骤相同已接纳的 token 分配，拆清逻辑准入、常驻分片和运行时通信，保留 v1 到 v2 的版本差额、同工作回退和全成本；下一段继续说明怎样按 tile 合法消费，不把更早就绪解释成可改变归约。没有重复另一 Books owner 或覆盖原段。通过实际写后，释放 Ch36 局部写权限；不签 §6 其余项目。
