# 2023-12-30 Daily：Ch28 实际写后独立复核

- 复核者：Codex `01a25b22-0d3a-7032-a3dc-dc7be61cbeec`，非本日报作者、非该书稿写入者。Books 写入方：主对话。
- 对照[作者 PRE](BOOKS_PRE.md)、[首批独立原文核验](EVIDENCE_REVIEW_RUNTIME.md)、现有工作树及原始 v1。只验 `SF-2023-ARXIV-2312-16903`，不签日报 §6。

**写后通过：** `TRAIN-PRETRAINING` [Ch28「训练稳定性是多层系统问题」](../../../../../books/part-04-training-system/28-pretraining.md#训练稳定性是多层系统问题)。实际差异只插入一段及空行，marker 在 `books/` 唯一。前段 OLMo 2 的短 warmup 压力测试与独立的写回归一化/QK RMSNorm 仍是两组试验；后段 Activation Pattern 标题、首句、shadow 和优化器写权限均未变。现文不把两个论文的实验合并，也没有改原监测门槛。

- [v1 §3.1–3.2 / Fig. 2–3](https://arxiv.org/html/2312.16903v1#S3)：深度相关初始化约束 residual branch 放大；控制该项后，浅层 LayerNorm 输入尺度仍可能放大反传。实际段落写的是受限 Pre-LN 对照和诊断，不是充要条件或适用于任意归一化的推导。
- [v1 §4.2–4.3 / Eq. (14), Fig. 4–5](https://arxiv.org/html/2312.16903v1#S4.SS2)：Embed Detach 前向值不变，只有回到 embedding 的梯度缩放；Embed LN 和 Scaled Embed 改的是进入浅层的前向尺度。实际段落明确这是不同干预，保留固定初始化/日程、分别对齐逐层观测的条件。
- [v1 §5.1 / Table 2](https://arxiv.org/html/2312.16903v1#S5.T2)的反侧严格限 **350M、LR 1e-4、Vanilla 对 Scaled Embed**：WikiText 34.51 对 35.66，LAMBADA 32.49 对 37.14（越低越好）。不写成 Embed LN 对照、其他规模或所有下游胜出；不与常规 LR 的表 1 或 1.7B 高 LR Vanilla 未完成混用。实际正文只用受限反例分离尖峰与效果，未给通用配方或收益承诺。

已检查目标 Ch28 的限定 diff、marker 唯一性、本回执 Markdown 链接与空白。未运行模型训练，未修改 Books、作者稿、ROADMAP、Learning State 或其他共享文件。
