# Astra 第二意见 D：Ch28 本轮两处差额

日期：2026-11-17。结论：**限定范围内无新增实质问题；无必须修改项。** 这不是全章、全书或原论文的重新验收。

## 范围与证据

- 知识 owner：`TRAIN-PRETRAINING`，ROADMAP 中 Ch28。
- 已读 `AGENTS.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md` 与 ROADMAP owner 条目；未读取既有 review 结论。
- 对读当前 `books/part-04-training-system/28-pretraining.md:398–408` 与基线 A `/private/tmp/books-ch28-a-20261117-A1iA5X/28-before.md:398–404`，并读必要的前后接缝。
- 对读当前同文件 `1137–1159` 与基线 B `/private/tmp/books-ch28-b-20261117-B64xgf/28-before.md:1137–1159`，并读前接 replay、后接 state allocation 的必要内容。
- Primary 定点依据：[MESH exact-v1 §3](https://arxiv.org/html/2608.04407v1#S3) 与 [§4](https://arxiv.org/html/2608.04407v1#S4)。没有扩大到其他论文或完整实验复核。

## 对抗性核验

1. **KL 方向与支持条件。** 当前 402 行的两个条件 KL 公式及其概率权重正确。对有限离散输出，forward 有限需要 teacher 支持包含于 student 支持，reverse 则反向；零质量事件按标准约定处理。正文没有把两方向的有限性默认等同，而明确限于所需支持和有限性条件。mode coverage/seeking 被写成压力，不是有限模型的必然结果。
2. **Prefix 来源不等于 KL 方向。** 当前 404 行先分开固定 prefix 的条件目标，再说明外层 prefix 权重；相同 teacher 不足以指定同一训练目标，同一批 prefix 上也可独立切换 KL 方向。没有把 student rollout 自动等同于 reverse KL，也没有声称这是某个完整序列 KL 的无条件分解或提供缺失的梯度估计配方。
3. **时间平滑与非线性归一化。** 当前 1148 行的顺序是对原始 expert 梯度形成 `H_t`，再生成归一化方向，不是缓存最终 update。MESH §4.2 的 accumulator 本来就没有 `(1−β)` 系数；因此正文此处不是把标准 EMA 系数漏写。通常不交换的表述也没有夸大为任何输入都不相等。
4. **状态与适用范围。** 当前 1150 行将 temporal smoothing 限定为该分支及有限对照支持的选择，不再把它宣告为所有条件参数优化器的必要条件；与后接“experts 只保留 factored variance”的另一个实验性分支不构成逻辑矛盾。MESH §4.2/4.4 区分 buffer 承载与 optimizer-state dictionary 承载，正文也明确 buffer 中仍有跨步状态，没有将此算作物理内存消失。
5. **删除重复与章节推进。** 原 1139–1141 行的两段预告被新路标替换；目标配方重搜、额外成本、有限证据、不授普遍排名及回退边界仍分别留在 1139、1143、1150 行及后接状态分配段落。未发现本轮删除导致必要独有机制丢失。没有把可选的术语展开或排版改写当作 bug。

## 验证与限制

- 目标正文运行 `git diff --check -- books/part-04-training-system/28-pretraining.md` 无输出、退出码 0；这仅是空白格式检查，不代替上述语义审阅。
- 仅新建本 receipt，未修改正文、ROADMAP、LEARNING_STATE 或其他 shared 文件；未 stage、commit、push，也未运行训练实验。
- 本结论不认证其余 Ch28 内容、旧论文实验数字、生产实现或实际显存/质量收益。
