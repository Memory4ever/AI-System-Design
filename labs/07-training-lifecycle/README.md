# Lab 07 — Training Lifecycle

**能重载权重就能恢复同一次训练吗？** 短训练只保留最终权重，推理和热启动已够用。重做代价上升后，需要在保存开销和丢失工作量之间权衡，并保证数据与更新同步恢复。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `TRAIN-DATA` / `TRAIN-PRETRAINING` | Ch27～28 | Data/objective owner |
| `TRAIN-SFT` | Ch29 | Supervised training branch |
| `TRAIN-CHECKPOINT` | Ch35 | Recoverable state owner |
| `PLATFORM-MODEL-REGISTRY` | Ch59 | Artifact identity handoff |

## Prerequisites

使用 [Lab 01A](../01-learning-from-data/README.md) 的切分检查和 [Lab 02A](../02-token-to-transformer/README.md) 的小模型。A、B 都可用本地 CPU 真实训练。

## A 机制验证

用两个含不同有效标签数的微批，先算一次更新的分母和下一批样本 ID。训练器提交更新，快照写入器保存同一边界的完整状态。数据预取进度不能替代已消费游标。

1. 在极小集上固定样本 ID、切分、预处理、标签偏移和 loss mask。对照手算的有效 token 数，故意混入跨集合重复样本，验证加载前能检出。
2. 跑短训练并记录每步样本、损失、梯度和学习率。保存底座与训练快照，用干净进程加载权重，在同一输入上对齐 logits。
3. 列出参数、优化器、调度器、随机状态、数据游标和启用时的混合精度状态。区分可部署文件与精确续训所需状态。

**训练后回测 Ch22。** 用重载制品重放 [03A 的同一批位置样本](../03-autoregressive-runtime/README.md#a-机制验证)。先验证训练长度内的任务基线，再按表长分别比较首、中、尾的配对整题正确率，记录样本数和失败例。模型未学会时只报开发集观测，不推断长上下文利用率。两项就绪后回测，03A 和 07A 可各自交接。

## B 工程验证

1. 锁定训练器版本与保存、加载、取下一批的源码入口。保留不中断的完整轨迹作参考。另从同一初态分别在两个不同更新边界终止进程，从已提交快照恢复到同一终点。
2. 先比下一批样本 ID 和下一步梯度，再逐步比参数、优化器、学习率与损失。单独试一次仅恢复权重，记录首个差异或未分化的原因。
3. 截断快照副本或替换数据清单，验证启动时拒载。恢复正确配置并回退至上一个完整快照，核算重放量与恢复时长。

按快照大小和写入耗时核算保存成本，记录故障到首次有效更新的时间。区分已提交样本漏读、重复消费与回退后必要的重算。

## Acceptance Criteria

按[实验合同](../LAB_CONTRACT.md)分别验收。

- [ ] **A** 从底座追溯数据、目标与代码版本，重载结果在声明容差内，污染样本被检出。
- [ ] **B** 两处真实中断后均与连续训练对齐，不完整或不兼容快照被拒用，回退后能继续验证同一轨迹。

**选做**　改变精度、存储后端或并行布局，单列迁移和持久化保证。

## Next Lab Handoff

07A 向 [Lab 08](../08-post-training-branches/README.md) 交底座、切分和训练入口，向 [Lab 09](../09-distributed-training/README.md) 交逻辑状态清单。07B 的恢复轨迹与损坏拒载记录供分布式恢复和制品发布复核。

为 [Lab 12](../12-ai-platform-control-plane/README.md#双版本预检) 保留一份可重载的推理制品，关联训练 run ID、更新步、权重和词表版本，附重放命令、固定输入与参考输出。重载对齐只证明输出可复现，任务质量另列。
