# L20 Post-training Run Report

- **Run ID:** `YYYY-MM-DD-stage-profile-seed`
- **Stage:** `SFT | Reward | DPO | PPO | RLOO | GRPO`
- **Process status:** `Not Run | Process Running | Process Failed | Process Exited 0`
- **Experiment Gate:** `Not Evaluated | Pending Evaluation | Accepted | Rejected`
- **假设判断**　支持 / 推翻 / 证据不足
- **后续决策**　采用 / 保留基线 / 补验证
- **Evidence level:** `E0 | E1 | E2 | E3 | E4`

## Hypothesis

提前写明唯一变化、适用条件、主指标、判定阈值与重复次数。按 [Lab 合同](../../../LAB_CONTRACT.md) 分别判断证据是否齐全、假设是否成立和方案是否值得采用。

## Workload Contract

| Dimension | Value |
| --- | --- |
| Git revision / dirty state | |
| OpenRLHF / container / driver | |
| Dataset digests and split | |
| Base / SFT / RM / reference identity | |
| GPU model, count and topology | |
| Precision / quantization | |
| Prompt / output length | |
| Batch / samples per prompt | |
| Seed | |
| Reward mode and verifier revision | |

## Correctness Gates

- [ ] Dataset validation passes and train/eval prompts are disjoint.
- [ ] Checkpoint can reload independently.
- [ ] Baseline and candidate use the same evaluation and decoding contract.
- [ ] Saved outputs match every evaluation ID exactly once. The independent verifier rejects a synthetic high-reward wrong answer.
- [ ] NaN/Inf, reward distribution, KL, entropy and generation length are recorded.
- [ ] Online stages record rollout-policy and update-policy checkpoint revisions.

## Results

附原始输出与评分报告路径。Exact 和 Strict JSON 使用独立评分器，分母包含空答和格式错误。默认 66 题需分别给出验证集回放（30）和三组 OOD（各 12）的分子与分母，注明哪些题参与过参数或 checkpoint 选择。

| Variant | Exact | Strict JSON | OOD Exact | Reward | KL | Entropy | Step Time | Peak HBM |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Base | Not Run | Not Run | Not Run | N/A | N/A | N/A | Not Run | Not Run |
| Candidate | Not Run | Not Run | Not Run | Not Run | Not Run | Not Run | Not Run | Not Run |

## Failure Injection

| Injection | Expected signal | Observed result |
| --- | --- | --- |
| Flip preference pairs | RM ranking or DPO objective may diverge from independent evaluation | Not Run |
| `REWARD_MODE=shortcut` | Verifier rejects a wrong answer containing `verified` even when its shortcut reward is high | Not Run |
| Reduce samples per prompt | RLOO/GRPO advantage variance or zero groups change | Not Run |
| Stale rollout checkpoint | policy-lag/KL signal changes | Not Run |
| OOD expressions | in-distribution improvement may not transfer | Not Run |

只填所选分支的适用项，补充故障解除后的复跑结果和原始记录。其余项保留 `Not Run`。

## Interpretation

记录观测、波动范围、新增成本、尚未证明的内容与保留基线的条件。

## Handoff

列出 checkpoint、optimizer、critic、reference、reward/verifier、rollout trace、metrics 和恢复状态的 owner 与 identity。
