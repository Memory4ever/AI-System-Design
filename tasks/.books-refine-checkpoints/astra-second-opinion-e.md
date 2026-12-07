# Ch28 C/D 新差额第二意见 E

日期：2026-11-17。Owner：`TRAIN-PRETRAINING`，正文文件 `books/part-04-training-system/28-pretraining.md`。

## 结论与范围

限定复核结论：所核四处新差额未发现需要正文再修改的实质性问题。新限定准确，未发现原有有效机制或必要边界被删除，局部衔接自然。此结论不是 Ch28 全章、全书、既有论文主张或运行实现的通过证明。

只读核对了两份指定基线与当前正文的差额双方，以及必要的前后接缝；未读取既有 review 结论，未重审旧论文或扩大研究。遵循 `AGENTS.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`；知识 owner 以 `ROADMAP.md` 的 `TRAIN-PRETRAINING` 条目为准。按 `using-agent-skills` 的范围与证据纪律执行；仅新增本 receipt，不改正文、共享文件或 Git 暂存区。

## 逐项独立判断

1. **C：前向与后向误差传播（当前 1771–1773 行）。** 旧文把前向误差限制为当前输出尺度，又把后向误差描述成反复放大；新文明确前向表示误差也沿后续层传播，并把长 horizon 的后向影响改为可能累积。它没有把所有路径都说成必然放大，也没有抹去后向弱信号、抵消与累加精度的特殊敏感性。紧随其后的 precision policy 路径清单、softmax `dS` 抵消例子与敏感位置保高精度机制均保留，论证仍能成立。

2. **C：数值语义、轨迹与 batch 噪声（当前 1810–1816 行）。** 将含混的 `trajectory invariant` 改为数值语义和目标质量核验，并明确不要求逐点轨迹相同，避免把近似训练误写成精确等价验收。Full-precision reference、loss/gradient divergence、长程收敛、sequence length/batch/optimizer 对照和端到端 step time 都未删。Batch 的新限定与前文区分条件独立舍入、可平均的 weight-gradient 误差、共享权重偏差地板相容；没有把增 batch 当作必然掩盖或消除误差的通则。短 run 不足外推，以及高精度 backward、常规 mixed precision 与分区策略的共存边界均保留。

3. **D：budget → 学习动态/shift 阅读路标（当前 2079 行）。** 新段明确下面两个分支分别讨论 optimizer–activation coupling 与 deployment shift，并指向随后稳定性诊断；实际标题与顺序吻合。它没有改变前段生命周期成本目标，也未把两条分支写成 scaling law 的推论。后文仍分别保留初始化/激活/optimizer 的适用条件及 shift 方向失配时的回退，新增路标没有代替这些机制或制造技术谱系。

4. **D：tool-use mid-training 文本先验与已执行 workflow 证据（当前 2388 行）。** 新文承认 API 文档可用于学习 schema/调用先验，把执行验证要求限定到承担已执行 workflow 监督的数据；这纠正了旧文可能排斥有效文本训练的绝对说法。Schema、proposal、transition、receipt、失败修复及对应验证仍保留，未经执行材料不得混记成真实结果，runtime authority 边界也未放松。前文的 affordance/cold-start/provenance 解释与后文“真实 step 加未执行候选”的分支因此能够接上，候选不等实际执行或反事实收益的必要边界没有丢失。

上述检查没有新增论文、版本、数值或实验结论；判断仅针对这些文字差额是否准确收窄既有表达，不替代其原始证据审阅。

## 可复现输入与验证

- C 基线：`/private/tmp/books-ch28-c-20261117-qBZikz/28-before.md`，SHA-256 `d95483cbbe8883e7c4286fe3a466f72d0153577275befefa3ec48682cf1d998d`。
- D 基线：`/private/tmp/books-ch28-d-20261117-GaKNzq/28-before.md`，SHA-256 `a66cbeb643a82dc6d9a25e3667c5e42da81c70ef7c8c5bc1ff5a1487b3033572`。
- 本轮读取正文：SHA-256 `ffa077495384933a4c2175b32424cbd09c50b55566530997aeacba7cb80cf30f`。C 基线到正文包含全部四处差额；D 基线已含 C 修改，因此 D diff 只含后两处。
- 通过 `diff -u` 实读差额双方；接缝阅读覆盖 precision policy 之前的 batch 条件、policy 后续验证与 scale 分支、budget 后两个分支及稳定性入口、tool-use 前后段落。
- 不 stage、commit、push；保留运行前已有正文 `MM` 状态。只新增本文件。
- Receipt 已读回检查；`git diff --no-index --check /dev/null tasks/.books-refine-checkpoints/astra-second-opinion-e.md` 无 whitespace 错误输出（新文件差额使 no-index 返回 1）。正文前后 SHA-256 一致。
