# 2023-02-07 Daily：首批准入校准

复核者：本对话协调者（非本日作者）；范围为 [本日发现](DISCOVERY.md)中的首批和代表排除，不签全覆盖、证据或 §6。窗口是北京时间 2023-02-06 全天。回读 [当天的 New/Cross/Replace 原始榜](https://web.archive.org/web/20230206202202id_/https://arxiv.org/list/cs/new)，SHA-256 `4b1cafb60a3d524aa7a0f2e2ba5c2e3adec84e575b5ca1390175d08507b0d1b9`，三段均 Mon, 6 Feb 23；不用回放时刻代发布日期或把全榜 423 个 ID 作为审阅队列。

| 原榜 | 首批处置 |
| --- | --- |
| New #12 [Mixed Precision PTQ v1](https://arxiv.org/abs/2302.01382v1) | 准入。完整确版题摘是张量精度分配、三种敏感性代理引导两种搜索方式，不是通用的逐层最低 bit 启发式；证据按 v1 PDF 方法、敏感度比较及正确率/实际执行支撑分开。未检到 v1 HTML 不等于无原文。 |
| New #83 [Intermediate Layer Distillation v1](https://arxiv.org/html/2302.01530v1#S3.SS1) | 准入。Fig.2 的 20 次、四任务、从 BERT-base 底六层截取，与 Fig.3 的已预训练小学生对照有实质区别，不能从一个初始化推所有蒸馏层“越少越好”；另核辅助任务和自一致性费用，EACL 五月不是这次公告。 |
| New #99 [DEPS v1](https://arxiv.org/html/2302.01560v1#S3.SS3) | 准入。Minecraft 的解释→重规划与仅对当前可执行目标集合按预测完工步数排序是不同责任；§4.3 增反馈轮次和选择器分别比较，原例 MT5 在少轮次先反退、MT8 即使高轮次仍接近零。报告只能限游戏预算、现有 controller 与误差，不外推现实执行。 |
| New #225 [AdaptDiffuser v1](https://arxiv.org/html/2302.01877v1#S5) | 准入，只读普通 Maze2D/MuJoCo 的合成→筛选→回训和有界任务结果；源存在已有 expert 数据、可再消费奖励及任务特定判据，不能把该闭环签为真实额外交互、所有新任务零样本或物理安全。 |

排除抽核：New #20 扩散概述没有原创比较；#146 是 NFT 售价任务应用；#194 读完整原榜题摘，受限低资源任务的答案重排、文本简化及单应用的输出选择器没有足以更新通用训练路径的明确增量。#113 [ACL 2022 同题同作者原文](https://aclanthology.org/2022.blackboxnlp-1.21/)早于这次 arXiv，核心受控先验对照重复。机构来源、实际有意义版本差分与全部证据仍由作者继续，不从这里签整日。
