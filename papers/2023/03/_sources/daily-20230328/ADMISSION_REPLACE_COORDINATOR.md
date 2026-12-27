# 2023-03-28 Daily：具名 Replace 独立核定

复核者：主线程，非本日报作者。实际 [Mon 27 Mar 原榜](https://web.archive.org/web/20230327003122id_/https://arxiv.org/list/cs/new)的 Replace 按编号只复查[发现列出的相关差分](DISCOVERY.md#已识别的-replace-队列)。各项用直接前版和本窗相邻确版，不以提交时刻或卷会年份当公告。以下保持原首发日。

- **#379 SAM v2**：[v2 §6.4/Fig.15](https://arxiv.org/pdf/2208.14610v2#page=12)对 [v1](https://arxiv.org/pdf/2208.14610v1#page=12)新增了固定非零数而改变维度下的 ExTensor 重放，v1 的已有架构说明不被抹掉。只收 tile、跳空与受测模拟的条件，不授实硅、其它算子或模型吞吐。通过。
- **#387 VLM bags-of-words v3**：对 [v2 Table 6](https://arxiv.org/pdf/2210.01936v2#page=18)与[v3](https://arxiv.org/pdf/2210.01936v3#page=20)，VG-Relation 的 CLIP 基线 .63→.59，CLIP-FT .63、NegCLIP .81 均未变。只收相对描述被更正及附带评价口径，不从数字变动推所有方法重训或证明内在原因。通过。
- **#397 TaskRes v2**：[v2 p.14](https://arxiv.org/pdf/2211.10277v2#page=14)对 [v1 p.14](https://arxiv.org/pdf/2211.10277v1#page=14)新增同 4-shot、完整 50k ImageNet 的 W2R/R2W。TaskRes 3037/1702，CoOp 4161/4599，CLIP-Adapter 3542/2925。两方向共同解释净得失，保旧正确和修旧错误不等同；不重报原残差法。通过。
- **#414 IRL Misspecification v2**：[v2 §2–4](https://arxiv.org/pdf/2212.03201v2#page=7)相对于 [v1](https://arxiv.org/pdf/2212.03201v1#page=7)，定理重述强调固定 MDP 的正缩放、potential shaping 与转移奖励重分配；不同转移条件的具体反例才是实质补充。只读普通 MDP 与量词，不变成 RLHF 真实奖励或真实控制。通过。
- **#423 Analogical Reasoning v2**：[v2 Fig.4](https://arxiv.org/pdf/2212.09196v2#page=5)与[v1 Fig.4](https://arxiv.org/pdf/2212.09196v1#page=5)对完发现原版已经有数字矩阵与另一图形 SPM 数据的趋势比较；v2 扩展图注，把 80 个 SPM 与 40 个 Digit Matrices 的分母和无三规则项标明，并调整说明与展示。只报**评价口径澄清**，不得写成新增两个实验人群或首个跨任务对照，不能用图表说明模型内在人类机制。若仅按新增效果列则不入；可保人口分母澄清在排除记录，不须额外候选。
- **#446 Synthetic Diversity v3**：[v3 §4.2 p.5](https://arxiv.org/pdf/2302.03298v3#page=5)对[v2](https://arxiv.org/pdf/2302.03298v2#page=5)明确新增对真实 CIFAR10 评估的两种特征抽取 35.01% / 52.6%，改变了合成条件与组合组织，不是只改已测 entropy。原段写作者自己每类抽样并给 60 条，精确口径保原文，不将 60 同整套训练数据、照片或真实人口混淆。只收训练标量和统计对照，不取图。通过。
- **其余具名边界。** #371 与 #489 未核得新关键对照；#435 标签分数与少数类消融原版已见，#454 已有算法与 OOD 主对照，不从更版标题推数据。#485 Sparks v2 不展开可能涉及受限的操作性内容，只有作者能独立定位的普通评价差额才具名核；目前隔离，不做正面证据、Books 或无漏声明。

不签证据完成、Books 或日终。语义验收必须复查作者实际版本及本回执对 #423 的窄化。
