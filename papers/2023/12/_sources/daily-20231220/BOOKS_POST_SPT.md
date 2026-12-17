# 2023-12-20 SPT：独立 Books 写后核验

复核者：相邻日期作者，非本段写者。2026-12-10 BJT。结论：**本项实际写后通过**，不代日报 §6。

- 实读 `TRAIN-SFT` [Ch29「监督位置与反向计算路径也要分开」](../../../../../books/part-04-training-system/29-sft.md#监督位置与反向计算路径也要分开)末段、直接邻接及 [Review notes](../../../../../books/part-04-training-system/29-sft.md#review-notes)。本项实际增加一段和一条末注，正文只有一个 `SF-2023-ARXIV-2312-10365` 标记。目标两侧保留 loss 和反向路径的区分、下一节的输入 corruption support；其它 worktree 差分不属本次复核。
- 对照 [PRE](BOOKS_PRE_SPT.md)及 [v1 §4、§5](https://arxiv.org/html/2312.10365v1#S4)：PQ 码字匹配是先选候选的近似信号，不是直接归一化匹配分数；注意力仅在保留项重算权重，FFN 按共享中间块把 token 收拢做矩阵乘法。新增段只说明实际前后向计算支持变化，不把它当梯度置零或参数适配本身。
- [§6.2/T3](https://arxiv.org/html/2312.10365v1#S6.SS2)的方法自述固定 512 与 Full 无 OOM 上限 256 的张力、OPT 的质量回落、索引/码本/重排成本及密集回退均保留；未引性能倍率。目标文件 `git diff --check` 无输出。未运行代码，未改共享书稿或日报。
