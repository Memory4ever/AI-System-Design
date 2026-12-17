# 2023-12-08 Daily：RunLoRA 独立 Books 写后

复核者 Codex `01a25b21-8dc4-7211-8437-fa0c96534b52`，非日报作者及 Ch30 写者。**结论：通过。** 只验 `SF-2023-ARXIV-2312-03415` 与 [独立 PRE](BOOKS_PRE_RUNLORA.md)，不预签日级 §6。

- 实际读 [Ch30 完整 Step 预算](../../../../../books/part-04-training-system/30-lora.md#从可训练状态预算走到完整-step-预算)现行第 917 行，以及 MeSP 重算、稀疏适配两侧正文和稀疏反侧的下一段。两侧和下一段逐段 SHA-256 与 PRE 后、写入前所读一致，rsLoRA 的独立缩放段也不变。新段只插一处正文，源族标记唯一。[Review notes](../../../../../books/part-04-training-system/30-lora.md#review-notes)第 1554 行只有一条同源族说明，正确返回本日报和确版，未提前宣称独立写后。
- 回对 [exact v1 PDF](https://arxiv.org/pdf/2312.03415v1) §2/Eq.1–4、§3 与 [T2 第 4 页](https://arxiv.org/pdf/2312.03415v1#page=4)：两种结合顺序保持同一数学更新，实文明确 `X` 每行一 token，`W0+sAB` 是与基座同形的临时量而不是更改冻结权重；不保存 `XA` 不等没有计算或没有重算。前反向的形状选择、同参数版本核输出/输入与因子梯度、允许浮点舍入及回退都与 PRE 一致。实文只报单 A100 80 GB、bf16 的前反向受限结果，区分最大计时减幅与最大内存节省的两种配置；未声称相同收敛、完整 optimizer step、推理收益或已复现。写者说明的澄清没有引入额外机制或改变采用范围。
