# 2023-05-20 TrueTeacher Books 写后独立复核

复核者：05-21～05-31 切片作者（非本日日报及该书稿段落作者）

结论：通过；`PLATFORM-EVALUATION-SYSTEM` Ch66 此单段写入点可释放。不授日级通过。

- 按 [独立 PRE](./BOOKS_PRE_TRUETEACHER_INDEPENDENT.md) 逐项读回 [Ch66 实际正文](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)。新增仅一个段落，实读位置为第 468 行；该行含 LF 的 SHA-256 为 `9655c01afa6126ac4f89adb20ba82d07b29aa2cc4c6cf0d2169ffcd9990e2da6`。`SF-2023-ARXIV-2305-11171` 正文标记在 Books 唯一。读了直接两侧完整段：前为二元 ROC/AUROC 与 ECE 定义，后为长答分布和选择性 F1；新增承接训练数据对排序迁移的影响，不替代两侧的测量口径。
- 重读 exact-v1 [§2/Fig. 2](https://arxiv.org/html/2305.11171v1#S2)、[§3.3](https://arxiv.org/html/2305.11171v1#S3.SS3) 和 [§4.2/Table 3](https://arxiv.org/html/2305.11171v1#S4.T3)。确证参考摘要扰动与生成器自身产出再由教师比对原文是不同来源。共同 T5-11B；增加的合成样本各 100K、标签平衡且来自 CNN/DailyMail 文档，非全部训练数据只来自该域。不增广指 ANLI-only。域内/XSum 域外平均 AUROC 分别是 Falsesum+ANLI 87.8/75.4、TrueTeacher+ANLI 87.9/86.0、ANLI-only 81.1/85.0；正文保留的例外可定点回到 QAGS-X 的 87.8 对 88.0，没有混用 Table 2 全量训练。
- 确认正文没有把教师输出当独立真值，也没有把差额归为标注者单一因果。独立人工持出、生成器及错误分层、生成/标注/复核成本、域移复验与另验校准及阈值均保留；这些是工程验收要求，不是论文已验证的生产放行结果。未复现，不扩展到其他任务或工作点。

仅写本回执，未改 05-20 日稿、Books、索引或 Learning State。
