# Lab 05 — Multimodal Representation & Generation

**图文输入指向同一个目标时，哪些生成结果还能修正？** 分别处理文本和网格便于独立复用，但错配的观测也可能生成合法坐标。先核对来源，再比较两种生成过程的提交时点。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `MULTIMODAL-REPRESENTATION` | Ch23 | Encoder、fusion、identity owner |
| `MULTIMODAL-GENERATIVE-PARADIGMS` | Ch24 | AR/Diffusion/masked generation semantics |
| `MODEL-SELF-ATTENTION` / `MODEL-DECODER-ONLY` | Ch14、18 | 文本 Transformer baseline |

## Prerequisites

完成 [Lab 02](../02-token-to-transformer/README.md) 和 [Lab 03A](../03-autoregressive-runtime/README.md)，复用前缀提交规则。03B 的显存与压力验证不阻塞本实验。

## A 机制验证

1. 生成一张 3×3 彩色网格，红、蓝目标各一格，行列均不同，中心留空。文本指定颜色，网格给出位置，分别编码后按颜色匹配，输出行、列。为文本和网格保留 episode、时刻、来源及模态。
2. 对同一目标，用确定性规则回放两条轨迹。AR 先提交行再提交列。掩码迭代先生成候选坐标，保留可编辑位，核对网格后修正并提交。注入同一错误行，记录何时仍可改写、何时只能显式失败或重启。
3. 只替换为另一时刻的网格。即使坐标合法，也应在融合前拒绝错配。恢复原观测后重放。

## Acceptance Criteria

- [ ] 两条正常轨迹的最终坐标都能用网格核对，错时输入被拒绝，已提交前缀不会被静默改写。
- [ ] 可复算各步候选、可编辑位、提交位及更新次数。这里只比较状态和逻辑工作量，模型质量和并行加速另测。

**选做**　固定编码器和输入，比较后期融合、早期拼接与跨模态注意力，另测模态缺失的影响。

## Next Lab Handoff

将同一网格、坐标约定、目标指令、观测身份和两条轨迹交给 [Lab 06](../06-world-model-embodied-loop/README.md)，直接用于动作回放。
