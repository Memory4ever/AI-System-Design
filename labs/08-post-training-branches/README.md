# Lab 08 — Post-training Branches

**模型学会了任务，还是学会迎合奖励？** 示范充分时全参 SFT 便于建立基线。LoRA 改变可训练参数的范围，DPO、PPO、GRPO 改变监督与更新方式。离线偏好受样本覆盖限制，在线采样则增加生成、同步和判分成本。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `TRAIN-SFT` / `TRAIN-LORA` | Ch29～30 | Demonstration 与 parameter-efficient branch |
| `TRAIN-RLHF` | Ch31 | Preference/reward signal contract |
| `TRAIN-PPO` / `TRAIN-GRPO` / `TRAIN-DPO` | Ch32～34 | Online trajectory 与 offline preference branches |
| `PLATFORM-EVALUATION-SYSTEM` | Ch66 | Outcome/verifier evidence handoff |

## Prerequisites

取得 [Lab 07A](../07-training-lifecycle/README.md) 的可加载底座、数据切分和训练入口。固定独立评测集、评分规则和旧任务回归样本。

## A 机制验证

先评估未适配底座。改变可训练参数与改变监督信号分开做。用一条格式正确但数值错误的回答，预先写出训练奖励、格式检查和任务正确性各自应怎样判分。

1. 同底座、样本顺序、模板、掩码和更新预算跑全参 SFT 与 LoRA。核算可训练参数和优化器状态，用同一增量验证合并前后输出，拒载错误底座。
2. 为 SFT、LoRA、DPO、PPO、GRPO 列出监督对象、训练状态和故障点。用一对偏好与一组奖励复算信号，标明哪些只有推导。
3. 分开实现训练奖励与最终判真，对同一输出按样本 ID 核对冻结真值，分报格式合规和任务正确。算术套件严格解析完整回答，只接受仅含一个 `answer` 字段且值为整数的 JSON 对象。用非法前导零、附加文本和合法错值做负控。

## B 工程验证

1. 从同一已记录起点选一条偏好或 RL 路径，优先 GRPO-like。锁定版本，沿源码定位取样或配对、目标计算与参数更新。实跑一次从数据到更新、保存、重载和独立评测的闭环，小模型可在 CPU 执行。
2. GRPO-like 固定生成预算比较两种组大小，追踪策略版本、组内方差和有效更新。若选 PPO-like，比较两种轨迹时效并检查旧策略概率与价值基线。若选 DPO-like，固定偏好对比较两档 β，核查参考策略差值。
3. 对所选分支注入恒奖组、过期轨迹或偏好翻转之一。核验预定的跳过、拒收或梯度方向，恢复有效输入后复跑。与同起点对照一起评估新旧任务，报告不确定性。

按切片报告任务正确率、格式、旧任务回归、训练 token、时间和状态字节。在线路径另报生成量与策略漂移。缺失或重复样本不得缩小评测分母。

## Acceptance Criteria

按[实验合同](../LAB_CONTRACT.md)分别验收。

- [ ] **A** 全参和低秩适配有同条件对照，能识别身份错误和评分漏洞，五类机制的实测与推导有明确标识。
- [ ] **B** 一条实际偏好或 RL 更新可重放，给出两种条件、故障与恢复证据，能解释独立评测结果和适用范围。

**选做**　扩展至五路训练，统一数据和预算后再比较。[L20 Post-training Learning Suite](l20-rl-suite/README.md) 提供独立的算术任务与作业配置，GPU 实验仍为 E0。

## Next Lab Handoff

08A 的训练状态表供 Lab 09 估算分片开销。向 Lab 13 交付独立裁判、版本和回归样本，区分已见诊断题与未参与调参的盲测题。08B 的权重、更新轨迹与独立评测只支持已运行的分支。
