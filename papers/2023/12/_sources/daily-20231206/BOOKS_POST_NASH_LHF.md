# 2023-12-06：Ch31 Nash-LHF 独立写后复核

复核者：Codex `01a25b22-1b90-7ee0-b169-d41976d98a09`，非当日作者、非该段写者。结论：**通过**。只验 `SF-2023-ARXIV-2312-00886` 的实际 Books 写入，不代日报 §6。

- **实物和衔接。** 对读 [独立 PRE](BOOKS_PRE_NASH_LHF.md)、[Ch31 实际段落](../../../../../books/part-04-training-system/31-rlhf.md#reverse-kl-会把找到高奖励收缩成单一路径)、[章末 Review notes](../../../../../books/part-04-training-system/31-rlhf.md#review-notes) 及工作树相对于 `HEAD` 和索引的限域差异。新增一段，确在 DNO 段后、HRC 段前；两侧原文与 `HEAD`、索引逐字相同。正文先承接「偏好信号随对手池变」，再说明两套策略与权重固定也不能省略采样定义，不重复固定正则、COMAL、DNO 或 HRC 的原论证；同节原有的奖励重权及全序列归一段保留。
- **确版和边界。** 重取 [v1 §7.1](https://arxiv.org/html/2312.00886v1#S7.SS1) 并对照 [§6 Eq.3](https://arxiv.org/html/2312.00886v1#S6)。原版实验的词表归一因子依赖所经前缀，整条回复几何混合是给定 prompt 的一个共同分母；正文记录两套策略、混合权重和归一化单位，并计双策略求值，未将逐 token 近似赋予表格收敛保证。末注只收该输入/采样边界，链接回 [本日报](../../06/README.md)，不采用 v1 的采样 KL 写法，不承诺人类偏好或通用效果，未运行或复现。
- **身份和限定范围。** Books 中正文 source-family 标记仅一处，另有一条同族 Review note；唯一 owner 为 `TRAIN-RLHF`。工作树该章另有无关改动，不在本次签收。正文行及末注行（各含末换行）的 SHA-256 分别为 `1b9296c09a4b152932e8830098b1148f113fd4a9522e543d1198a6f18597818f`、`8d85f63e90997d8dbd7af8d130c119587bd75c3eededfeb66d64b4ed3a1e78f1`。
