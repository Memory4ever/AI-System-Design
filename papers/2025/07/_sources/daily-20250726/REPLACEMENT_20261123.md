# 07-26 · 重要修订与最后的具名筛选

作者定点检查 2025-07-25 BJT。使用本窗原公告 295 条 Replacement 的主题与撤回、纠错、修订信号，只看所列原件和可判别差额，不把词表当完整覆盖。

- Replacement #70 **DEFAME**：[v3](https://arxiv.org/html/2412.10510v3#S5.SS2)→[v4](https://arxiv.org/html/2412.10510v4#S5.SS2) Table 2 的 GPT-4o 两格，MOCHEG 59.5→59.2、VERITE 84.5→83.9，与同版 Table 3 的相应均值对齐。在所读表中其余骨干/数据格及 Table 3 结果不变。只保正式评价更正，不当重新训练、新实验或新的技术家族；不倒填已归档日期。
- Replacement #244 **LingBench++**：[v1](https://arxiv.org/html/2507.16809v1#S5.SS2)→[v2 §5.2/Table 7](https://arxiv.org/html/2507.16809v2#S5.SS2) 增补单 Agent 多轮、OpenAI-o4-mini guided 对照以及 6 轮的对照，作者明确每档仅一次。Gemini-2.5-pro 的 MoA 3 轮 0.453→4 轮 0.449，不是逐轮单调；等价设定的单次得分亦不同，未作显著性检验，表中有效题数并不完全一致。不从一次跑比较证明多轮增益、角色单独效应或等预算结论。按旧家族重要评价差额仅报告，不改正文已验机制。
- Replacement #294 **Alternative Loss Function**：[v2 §§3–4](https://arxiv.org/html/2507.16548v2) 的表格勘误对应BTC Transformer 回测的 `IR***` 派生指标；没有发现可独立迁移至本项目训练、服务或评估主线的更正，不引入任何投资结果。
- New #1 [Dual-Agent Protocols v1 §§2–3.2/Table 1](https://arxiv.org/html/2507.17753v1#S2)：同 GPT-4o、700 道 level-5 MATH、三个独立运行，Table 1 有四种双 Agent 角色提示对照与零样本单 Agent；没有按调用/token/轮次配平的单 Agent 判别，也没有把角色与提示、对话行为的因果效应拆开。题摘所指的互动语言频数是观察结果，并非反馈机制增量；不以排名支持新协作合同，不纳本窗正选。若出现同预算/独立反馈角色消融，才可重新作技术候选。
- New #327 [Sandwich 的独立来源限制](INDEPENDENT_ENTRY.md#L76)沿用：本窗 New 已知，作者页日期与 DAC 2026 条目并存且 PDF 都指同一 arXiv。只有定日的同核心旧正文或明确当窗增量重开；本窗不采用、不挪既有归属。
