# 2024-02-24 Daily：十项实质修订的独立证据复核

复核者：本对话主协调者，非报告作者。沿用 [Replace 原榜与准入](INDEPENDENT_ADMISSION_REPLACEMENTS.md)，定点比较受影响精确版本，核对报告 §3/4；不是十次新首发或另行打分。未核无关版本、外部附件、系统部署或复现。

| 修订 | 实读及验收范围 |
| --- | --- |
| R508 [PriDe v4](https://arxiv.org/html/2309.03882v4#A3) | v3 后段明确缺 65B/70B 5-shot；v4 Table 4 的 ARC 70B 同一比较确含 5% 档低于默认、80% 档反过来改善，成本是设计倍率。只保普通评价的预算反证，不采用其他用途的示例或流程。 |
| R512 [ReConcile v2](https://arxiv.org/html/2309.13007v2) | v1 已有多模型投票；v2 §6 的 MATH/ANLI 专长组合和相应基线读数支持新的受限评价，不局部归因于对话或承诺等调用、等成本。仅报告。 |
| R522 [Reverse Chain v3](https://arxiv.org/html/2310.04474v3#S4.T4) | 人口由 v2 的 126/492 扩至 825 API/1550 条，不是同人口性能倒推。Table 4 的三种填参对照为 92.06/74.19/38.71；作者的 200 人校样本 89% 关系不等全库精度。不取任务执行、扩展目标或自动操作说明。 |
| R525 [FLATTEN v2](https://arxiv.org/html/2310.05922v2) | v1 的 flow-guided attention 早已有；v2 Table 5 中两法分别加 DDIM inversion 和 sampling 得 7m37s / 7m10s。附录扰动和估计器对比主要是定性结果；不是训练、预处理或端到端总账。仅报告。 |
| R543 [DoIT v2](https://arxiv.org/html/2310.19651v2) | §4.3/Fig. 7 的两类 proxy 分别预测参数与数据敏感性，不从归一化相关推普遍因果；§7/Fig. 9 的 1000 样本与主文 64 样本有额外投入。母稿已有分能力增长，新增仅保报告。 |
| R549 [Monkey v3](https://arxiv.org/html/2311.06607v3#S3.T5) | v2 已有分块和 adapter；v3 Table 5 的 49.634/28.542 行同时改 shape 和 adapter，TextVQA 67.5/67.3，不能说一变量造成吞吐差；App. G 的全局特征另算。 |
| R553 [GistScore v2](https://arxiv.org/html/2311.09606v2) | v1 逐示例排序；v2 Table 3 的集合覆盖三列均值 72.1/71.3/75.7，拟合条件重要，不认证任意未见任务或集合选择净加速。[Ch75](../../../../../books/part-07-agent/75-context.md#L166)已区分两种目标。 |
| R563 [SparQ v2](https://arxiv.org/html/2312.04985v2) | v1 附录已提出双 K 布局；v2 Table 3 新实测 A100 40GB 的 49/38/16 μs 与 A10G 的 128/79/31 μs，固定 B64/S4096/r32/k128。另外一份 K 是 K+V 的额外驻留，再加融合和硬件条件；不能拿理论传输因子证明生产净速。 |
| R582 [MuGI v2](https://arxiv.org/html/2401.06311v2) | 保已有家族和日期，v2 Table 3 的 OOD 初检 BM25 43.7/49.2 与 AMBv2 重排 48.5/48.4 拆开。不是规模提高会贯穿所有阶段，不需将有限工作点写入 Books。 |
| R586 [E²-LLM v3](https://arxiv.org/html/2401.06951v3) | v2 的训练窗 R 表和 v3 的 Gmax 表不是同一对象；v3 短窗 Table 7 在共同 4096 口径下两项下降而均值上升。App. A.4 的 200K 是指定 PPL 观察，不从中补推配方。只检查本窗版本差额，不验收到 01-18 的原事件。 |
