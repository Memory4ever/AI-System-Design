# 2023-05-02：Books 写前提案

原作者 PRE 提案。主协调随后独立核对 [精确证据](EVIDENCE_AUTHOR.md)并授权下述两处窄位；不授权 Learning State、索引或其他书稿。实际写入与待非作者 POST 见[作者写后交接](BOOKS_WRITEBACK.md)。

## PLATFORM-EVALUATION-SYSTEM：检验未见表单模板

- 位置：Ch66 [训练污染、行为记忆与运行时泄漏是三份证据](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) 的入口段之后；原章已区分血缘、行为和运行时，但尚未在这段明确页级抽样会让共享版式跨拆分。
- 最小差异：预测模板中的新记录与识别之前未见版式是两个评价任务。固定模板族/商家映射并整族划分；同时报告独立文档与模板族两个人口，保留近似匹配规则、阈值/人工核验与重新训练预算。例证 [2304.14936v1](https://arxiv.org/pdf/2304.14936v1) §§3.2,4：在 SROIE 用 business group、FUNSD 用字段名集合相似加人工校准；重划后 F1 发生不等幅退步。商家、词汇、分布也换了，不能把降幅都归为版式因果，或把监督集模板重合改称未知预训练污染。保留旧划分测熟悉模板性能，不给它签发跨模板泛化。

## MODEL-TRANSFORMER-LAYER：单路位置取舍与双状态读出

- 位置：Ch17 [从 Pre-Norm 到可控 Post-Norm](../../../../../books/part-02-model/17-transformer-layer.md#从-pre-norm-到可控-post-norm问题不只在-norm-的位置) 的单路 carry/transform 对照后。现有例子调同一路 carry scale，不能表达把相同分支增量写入独立未逐层 Norm 的累加状态。
- 最小差异：[ResiDual v1](https://arxiv.org/pdf/2304.14802v1) §2.2/Fig.1 拆为主路径归一状态与第二条增量累积状态，主路供下一子层读，第二路在末端归一后与主读出合并。不是两套计算或所有梯度的绝对直通保证；需付额外状态/加法和末端归一，理想化初始化/分布假设与 IWSLT/WMT 实验限域分别说明。匹配深度、初始化与 warm-up 才可比较；不替换原可控 Post-Norm 案例，不由 MT 结果承诺 LLM。
