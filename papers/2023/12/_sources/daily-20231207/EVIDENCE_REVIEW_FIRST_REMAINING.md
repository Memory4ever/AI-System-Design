# 2023-12-07 Daily：首批剩余四节独立证据复核

复核者：Codex `01a25b22-1b90-7ee0-b169-d41976d98a09`，非当日作者。只对 [日报 §4](../../07/README.md#4-证据与知识整合) 已落的 Gemini、Claude、PEFA、TRICE 检查采用的命题和 Books 处置；不重做 [ASPEN/EDM2](EVIDENCE_REVIEW_TRAINING.md)、[AlphaCode 2 写后](BOOKS_POST_ALPHACODE.md)、[既有三项 Replace](REVISION_REVIEW_THREE.md) 或 [Pascal 的 Cross](CALIBRATION_CROSS.md)。

| 材料 | 独立核对及作者回填 |
| --- | --- |
| [Gemini 1.0 同期 60 页 PDF](https://web.archive.org/web/20231206151650id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_1_report.pdf#page=3) | 实取 27,000,203 bytes，SHA-256 `b3fdc05bfa178a2af49cff4f538a63b50a5138b46cba42d06b0bfcdadd15e3e8`。核 pp. 3–6 的 32K、交错序列、音频 USM 特征、图像离散输出与共同训练；训练基础设施明确 v5e/v4，Ultra 的大规模训练为 v4，不借 v5p。原文没有同基座/预算的冻结接入对照，不能隔离联合训练的因果贡献。[Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#多模态联合训练) 已明确 native 是共同适配合同而非从零重训，不改。 |
| [Claude 2.1 长上下文](https://claude.com/resources/articles/claude-2-1-prompting) | 官方原文标 12-06；27%→98% 绑定人工插入陌生句和预填回应引导。洗牌摘录中的自然原句是另一个相关性示例，不是把两点或其 90–95% 合并统计。没有给可用于推内部召回的独立测量，不重计 Claude 2.1 模型。[Ch22](../../../../../books/part-02-model/22-long-context.md) 已分窗口、有效读取与干扰，不改。 |
| [PEFA v1 §§3–4、T1–3](https://arxiv.org/html/2312.02429v1#S4.T2) | **正文须改**：现有 `70.68/85.19 → XS 83.45/92.22、XL 84.65/92.07` 确属 **NQ-320K T2，Recall@10/100**，底座为该数据集全参数微调后的 DPR-base，随后 PEFA 不更新其参数；不是 Trivia-QA @20。若保 [Trivia-QA T3](https://arxiv.org/html/2312.02429v1#S4.T3)，同 DPR-base 的 Recall@20/100 是 `60.69/73.80 → XS 82.97/91.06、XL 78.76/89.62`，这里为未在该数据集微调的底座，不与 NQ 合并人口。超参数消融在 §4.4/T4，不是 §4.2。XS 离线聚合、XL 查询侧多索引和线上 top-k 的机制不变。Ch76 已区分索引、工作负载、检索及端到端质量；仅报告，不推时延或生产 SLA。 |
| [TRICE v1 T1–2](https://arxiv.org/html/2312.02179v1#S4.T1) | §2/Alg.1 在提议不满足答案约束时保留该样本前一条已接受轨迹，控制变量是优化中的方差处理，不让正确答案担保理由忠实。T1 三条固定 Q-R-A 初始化的 73.4→76.7（greedy）及 75.2→77.6（自一致）、T2 同类 bootstrapped 的拒绝采样 77.9/87.0 对 TRICE+CV 74.7/82.3 与正文一致，不能把附加的非 bootstrapped 一行混进来。仅日报。此处复核机制和对照，不解除 [更早公开正文的归属限制](../../07/README.md#5-缺口与下一步)。 |

AlphaCode 2 的日报 §4 末句仍是写前用语；已有 [实际 POST](BOOKS_POST_ALPHACODE.md) 与 §3/§5 状态，建议作者补链接而不重复读书。#441/#475/#528 已出现在 §4，但当前 §3 尚无相应三行；应按原独立结论列重要修订/不重复评分/仅报告，避免证据段在正式候选外。此回执不关闭其他来源、后续准入或整日 §6。
