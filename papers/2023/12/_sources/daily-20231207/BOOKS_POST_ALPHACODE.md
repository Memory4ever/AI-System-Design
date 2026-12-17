# 2023-12-07：Ch79 AlphaCode 2 写后复核

结论：**通过**。主对话写入 Ch79；本回执由非日报作者、非 Books 写者独立落盘，仅验 `SF-2023-GOOGLE-ALPHACODE2`，不代日报 §6。

- **确版与差额**：实读 [AlphaCode v1 §§4.5–4.6](https://arxiv.org/pdf/2203.07814v1#page=13) 及 [AlphaCode 2 Fig. 1、pp. 2–5](https://storage.googleapis.com/deepmind-media/AlphaCode2/AlphaCode2_Tech_Report.pdf#page=3)。旧版已有样例过滤、在附加输入上按运行输出分组、按簇大小从大到小各选一个，簇数不足可轮回。新版限定在最大的十个簇，另行微调的评分器在每簇挑一个代表；最多十次正式判题由 Codeforces 决定，评分不等于判题通过。
- **反侧与成本**：生成输入未必有效；同一簇只表示在已跑输入上未分开，簇大和分高都不是正确性证明。12 场 77 题的 43% 对 25% 比较的是两套系统，不是固定生成策略、数据和样本只换评分器。正文未移植成绩或宣称净收益，明确合计生成、执行测试、评分、终验的成本；覆盖或预算不合时仍可少量分散候选直接验证。
- **落盘与邻接**：对照 [PRE](BOOKS_PRE_ALPHACODE.md)、[Ch79 实际正文](../../../../../books/part-07-agent/79-planning.md#subtask-parallelism-与-trial-parallelism-解决的不是同一个等待) 和工作树中该段的 `git diff HEAD`。只插入一个知识段：前侧仍讲候选路线的执行风险与共错，新增段限定最终验证名额如何分配，后侧仍讲可重放环境的起点和轨迹，未把候选评分混成环境状态或验收。章节中另有不属于本回执的改动，未一并签收。Books 内该 source-family 标记仅一处，owner 为 `AGENT-PLANNING`。
