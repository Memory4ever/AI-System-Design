# Lab 01 — Learning from Data

**一次更新算对了，模型就能泛化吗？** 规则在特征关系稳定时很可靠。数据里的捷径也能降低训练损失，因此要把更新正确性和分布变化分开检验。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `WORLDVIEW-WHY-MODELS-LEARN` | Ch4 | 学习与 optimization 原理 |
| `WORLDVIEW-REPRESENTATION` | Ch5 | 表示与可分性 |
| `TRAIN-DATA` | Ch27 | 数据身份、split 与质量 |
| `TRAIN-PRETRAINING` | Ch28 | objective 如何生产能力 prior |

## Prerequisites

复用 [Lab 00 回执](../00-experiment-contract/cpu-baseline/ACCEPTANCE-2026-12-16.md)。[第一节实操](../../tasks/plan.md#第一节实操)先闭卷计算，再核对[数据与手算预案](PREFLIGHT-2026-12-24.md)。预案仍是 E0。

## A 机制验证

1. **单步梯度。** 用预案的 A、B 两条样本，比较手算与 CPU float64 autograd。固定初值与学习率，仅将反向归约从 mean 换成 sum。仍按 mean 复评，判断损失下降能否发现错误。
2. **配对偏移。** 换用每组 8 条的泛化数据。以只读 x 的规则作参照，训练一个读 x 和捷径特征 s 的线性分类器。冻结权重，逐条只翻转 s，保留 x、标签及配对 ID。比较各组混淆矩阵、模型置信度和配对翻转率。规则应保持不变，模型的敏感程度由结果决定。

## Acceptance Criteria

- [ ] 手算与 autograd 的梯度、更新后权重、复评 loss 满足预设容差。错误归约被同一断言拒绝，恢复 mean 后复验通过。
- [ ] 切分 ID 无交叉。重载小快照后能重放配对预测，解释偏移、过拟合和优化失败分别还需要哪些证据。结论限于这组合成数据。

**选做**　比较 MLP、容量、学习率或标签噪声时，每次只换一个变量，另存学习曲线。

## Next Lab Handoff

向 [Lab 02](../02-token-to-transformer/README.md) 和 Lab 07 交付切分清单、梯度断言与重放记录。分类器权重只用于本实验复验。
