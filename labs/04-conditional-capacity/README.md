# Lab 04 — Conditional Capacity

**专家容量有限时，哪些 token 仍有完整输出？** Dense FFN 无需按专家分发 token。MoE 让每个 token 只激活部分参数，也要处理热点、溢出和结果回填。先固定路由，单独验证分发。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `MODEL-FFN` | Ch16 | Dense baseline |
| `MODEL-MOE` | Ch21 | Conditional compute owner |
| `TRAIN-DISTRIBUTED-TRAINING` / `TRAIN-TENSOR-PARALLEL` | Ch36～37 | Collective 与 shard handoff |
| `INFER-TENSORRT-LLM` | Ch49 | Grouped execution 与 regime cost handoff |

## Prerequisites

完成 [Lab 02](../02-token-to-transformer/README.md)。取[题 06 的八个 token](../../tasks/plan.md#二-同一个-token-要计算多少次留下多少状态)，无需训练路由器或等待多卡环境。

## A 机制验证

1. 固定四个专家的权重、每个 token 的两条路由及合并权重。不限容量时，逐条计算后加权求和作参考。将同一批输入按专家分组，计算后按原位置回填，对齐输出和梯度。
2. 只改容量，每个专家按输入顺序接收前四路，超出的贡献置零，其余权重不重新归一化。先手算，再用同一接收规则重算参考。记录每个专家的请求量、接收量、丢弃量和每个 token 剩余的路数。
3. 交换两条输出不同的路由的回填索引，保持总路数不变。检查逐 token 对照能否发现污染，恢复索引后复验。

## Acceptance Criteria

- [ ] 两种容量下分组执行各自对齐参考，错误回填被拒绝。热点及溢出能从路由记录复算。
- [ ] 每条路由都有去向。报告区分丢失的路数、完全无输出的 token 数和两路齐全的 token 数。

**选做**　单独改变 top-k 或溢出策略。专家放置和跨卡字节留给 Lab 09B 或 T20，实际执行耗时需另测。

## Next Lab Handoff

向 [Lab 09](../09-distributed-training/README.md) 和 Lab 10 交付固定的 token→专家映射、权重、容量策略及各专家的批大小，便于在同一负载下比较放置与调度。
