# Lab 06 — World Model & Embodied Loop

**预测看起来连贯，能否说明动作真的生效？** 直接根据当前观测决策适合短路径。提前推演下一步时，必须区分预测、控制器提交和环境反馈，避免把想象的位置写成事实。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `MULTIMODAL-WORLD-MODELS` | Ch25 | Action-conditioned state transition owner |
| `MULTIMODAL-EMBODIED-VLA` | Ch26 | Perception→action→feedback owner |
| `MULTIMODAL-REPRESENTATION` | Ch23 | Observation identity prerequisite |

## Prerequisites

完成 [Lab 05](../05-multimodal-representation-generation/README.md)。沿用同一 3×3 网格和目标，角色从中心出发。用可重置的离散环境和规则预测器即可。

## A 机制验证

1. 从同一初态分别向左、向右试走一步。回放动作时，对比沿用上一帧的预测与读取动作的状态转移。用环境返回的位置逐步判分，记录首个偏差。
2. 只改变环境，在计划经过的相邻格增加障碍，预测器仍按旧图推演。记录动作提议、控制器决定、实际位移和下一帧观测。依据新反馈修正预测，保留旧版本及其来源。
3. 重放时注入过期观测。控制器应暂停移动，收到新鲜观测并重新校验路径后才能恢复。核对暂停期间环境未执行该移动。

## Acceptance Criteria

- [ ] 同一初态换动作能区分两种预测。每一步都可回查观测、预测、修正和已提交动作，环境真值只由环境更新。
- [ ] 能从原始事件复算预测误差、安全拦截及恢复点。相同版本、初态和动作序列能重放同一轨迹。

**选做**　用学习型预测器替换规则，改变推演长度或控制频率，观察误差累积和反馈开销。

## Next Lab Handoff

向 [Lab 14](../14-agent-information-state/README.md) 和 [Lab 15](../15-agent-action-workflow/README.md) 交付带时间和来源的状态修订记录、动作回执与暂停恢复轨迹，供核查事实归属和执行权限。
