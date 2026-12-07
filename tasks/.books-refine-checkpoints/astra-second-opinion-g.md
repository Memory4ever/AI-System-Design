# Astra 限定第二意见 G

日期：2026-11-17。只读复核，由 root 授权限定于本轮 Ch33 五处高风险修订和 Ch35 AdamW 缩放条件；未改 Books、共享 State 或 todo，未 stage/commit/push，未恢复 Research，未另派 agent。

## 实读边界

- 完整读取 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`；State 只读 1–8 行当前授权。
- Ch33 精确目标及接缝：894–910、1545–1580、2082–2097、3215–3263、3791–3813。核心落点为 900、1561–1564、2086–2090、3244–3248、3804–3806。较宽邻域曾随命令输出，但存在截断；不将截断输出或未读到的中段记为完成复核。
- Ch35 精确目标及接缝：289–317，核心 309–311。
- 未读取私有 before 快照或旧审阅 notes；因此本记录不做整章保全证明。
- 使用 `using-agent-skills` 的范围纪律与实际读回要求。Memory 精确关键词检索无相关命中，未将历史结论作为证据。

## Required：同一 taskstd 段有两处事实边界须补

### G-R1：平滑不等于历史统计

位置：`books/part-04-training-system/33-grpo.md:3806`，“历史 pass-rate”。

当前段的 RMS 更正成立，但这一接缝仍把平滑写成时间历史依赖。[GoLongRL §4.3，式 (6)](https://arxiv.org/html/2605.19577v1#S4.SS3) 将题均值与当前 batch 同 task 均值插值作为阈值，再统计组内高于阈值的比例；不是跨训练时间的历史 pass-rate/EMA。

最小修补：将“历史 pass-rate”替换为“当前 batch 的题/任务均值与平滑阈值统计”。保留现有 RMS 和难度权重的主线，不新增实现 recipe。

### G-R2：数据规模验证不等于算法跨规模验证

位置：同文件 3806，“现有证据只覆盖……Qwen3 4B/30B”。

该句紧接 TMN-Reweight 分支，容易把两规模都作为此算法的验证范围。[§5.3](https://arxiv.org/html/2605.19577v1#S5.SS3) 明确算法在 4B 验证，MoE 集成留作后续；30B 的表格列使用 vanilla GRPO。

最小修补：拆为“23K/九类数据的对照覆盖 Qwen3 4B/30B；本归一化与难度重权分支的验证限于 4B，不能由 30B vanilla GRPO 的数据收益外推算法有效性。”现有 taxonomy/阈值外推限制可保留。

## 其余具体落点：未见新增 Required

1. **终奖广播与因果贡献（900）**：`∇E[R] = E[R Σ_t ∇log π(a_t|s_t)]` 允许 score 项共享终奖，不要求各动作具有相等因果贡献。现有改写保留方差/信用分辨率限制，不再把广播本身宣布为错误。这里只核该数学边界，未重审 inner-critic 论文全貌。
2. **GSPO 几何均值（1561–1564）**：[原文式 (8)](https://arxiv.org/html/2507.18071v1#S4.SS1) 是 joint ratio 的 `1/L` 次幂，即 token ratios 几何均值。正文称 surrogate 并排除 joint IS，成立；后续 entropy-group 与 outer-length 接缝未冲突。
3. **Episode shuffle（2086–2090）**：固定完整条件、优势、mask、权重及同一次参数更新时，加性目标可换序；打散造成关联丢失、提前算孤立奖励，与仅重排求和是不同操作。正文已区分 optimizer-step 边界，不授 bitwise 或任意 SGD 顺序等价。
4. **ReMind 与 held-out（3244–3248）**：[§3.3](https://arxiv.org/html/2606.03087v1#S3.SS3) 支持训练流全对题概率入队、current-policy 新 rollout、仍全对出队、退化回队尾及预先替换 rollout 配额。正文没有把 held-out 失败题回流训练，也没有把有限组全对当成真实成功率一。未把零新增 rollout 外推零总成本。
5. **taskstd RMS 本身（3804）**：同 task 各题 std 的 RMS 与 GoLongRL 式 (5) 一致，不是 pooled rewards 的 std；正仿射尺度抵消已限定忽略稳定项。Required 仅为上述相邻统计身份和实测范围。
6. **AdamW 对称缩放（309–311）**：[§3.2 式 (3)–(4)](https://arxiv.org/html/2610.18085v1#S3.SS2) 支持 `m/c, v/c², cη, ε/c, decay/c`。代入后自适应方向保持、实际步幅乘 c、decay 乘积保持；正文已经限定精确正尺度对称、未裁剪数据梯度、无额外参数惩罚与计数器/随机性。这里的等变是该 AdamW 约定下的数学状态关系，不是生产 bitwise resume 认证；上下段已保留这一边界。

## 未覆盖与状态

不覆盖 Ch33/35 全章、全部来源及版本、邻章、运行实现、benchmark 重现或全书保全。没有测试运行或改书事实可报告。结论为：六个限定核心落点的修订方向成立，但 taskstd 相邻段仍有 G-R1/G-R2 待 root 最小修补；不能据此签发整章通过。

## Root 修补后的限定读回

2026-11-17 再次接到限定读回请求后，仅实读 Ch33 当前 3799–3808 行。3806 已明确统计来自当前 batch 内题/任务均值及平滑阈值，且排除时间历史/EMA，G-R1 关闭；同段已将 4B/30B 的数据加 vanilla GRPO 对照，与仅在 4B 验证的 TMN-Reweight 算法及未完成的 30B MoE 集成区分并给出来源，G-R2 关闭。3804 的 task std RMS 主线保留，与修补后的接缝一致。

最终状态：本 G 批两个 Required 均已实际读回关闭；没有遗留的本批 Required。该结论仅涵盖本记录限定落点，不授 Ch33/35 整章或全书通过。仍未修改 Books、共享 State 或 todo。
