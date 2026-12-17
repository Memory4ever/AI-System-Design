# 2023-12-26 Daily：Books 独立写后复核

- 复核者：Codex `01a25b22-0d3a-7032-a3dc-dc7be61cbeec`，非 12-26 日报作者，非三处 Books 写入者。Books 写入者：主对话用户。
- 对照 [BOOKS_PRE.md](BOOKS_PRE.md) 三项采用边界、确版论文、实际工作树段落、双侧相邻正文和限定差异。仅确认下面三项写后通过，不签日报 §6，也不为本日其余候选或覆盖背书。

| source family / owner | 实际段落及相邻上下文 | 写后判断 |
| --- | --- | --- |
| `SF-2023-ARXIV-2312-14820` / `MODEL-SELF-ATTENTION` | [Ch14 · Mask 定义哪些边可以存在](../../../../../books/part-02-model/14-self-attention.md#mask-定义哪些边可以存在)：在 causal/padding 与合法前缀解释之后、MXFP8 尾部扰动反例之前。段落先区分固定矩阵、无序测度和带位置条件的测度；原固定形状例仍用于独立检查因果约束。 | **通过。** [v1 §3.4，Def. 3.7 / Prop. 3.7](https://arxiv.org/html/2312.14820v1#S3.SS4) 只在位置边际相同的条件下使用有限位置条件运输距离；边际不同设为无穷是距离定义，不是输出误差发散或对任意增删、重排、扩窗的有限界。实际段落没有外推。 |
| `SF-2023-ARXIV-2312-14232` / `MULTIMODAL-REPRESENTATION` | [Ch23 · 表示生产者的目标与来源](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源)：接在 Web-DINO 的同池目标比较之后，再回到 InternVideo-Next 的分阶段编码器监督。这里补的是训练数据入选的评分可能偏向嵌字重合，不把它混入编码器架构结论。 | **通过。** [v1 §§6.1–6.2，Tables 2–5 / Figures 6–7](https://arxiv.org/html/2312.14232v1#S6) 支持按 OCR/非 OCR 拆开评价及保留有字但低重合的对照；不支持同源真实切片是独立数据，或删字、提纯阈值普遍单调改进。实际段落保留去字改变内容与分布的限定。 |
| `SF-2023-ARXIV-2312-14589` / `MULTIMODAL-GENERATIVE-PARADIGMS` | [Ch24 · Flow Matching：先指定概率路径，再学习移动方向](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#flow-matching先指定概率路径再学习移动方向)：位于 CFM 学习向量场与 ODE 求解器的分工之后、混合速度势和 OU/Kac 例之前；保留现有 ODE 论证及其相邻扩展。 | **通过。** [v1 §3.2 Eq. (8) / Appendix A](https://arxiv.org/html/2312.14589v1#S3.SS2) 的共用扩散系数和当前状态条件加权，在定理正则性条件下匹配的是各时刻边际，不是整条路径联合律或原起终点耦合。实际段落把这个恒等式与估计漂移、有限步积分的误差分开，不承诺性能。 |

上述 source family 标记在 `books/` 中各出现一次，均在 ROADMAP 对应 owner；限定差异显示三个目标段落各一处插入，紧邻正文保留。三个 Books 文件的 `git diff --check` 通过。复核未写入 Books、ROADMAP、共享索引或 Learning State。
