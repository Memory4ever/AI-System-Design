# 2023-03-11 Daily：第二批十一项实际证据与 Books 独立回读

复核者：Zeno，非本日日报作者。按[本组独立准入](ADMISSION_SECOND_INDEPENDENT.md)限定北京时间 03-10，读取现有日报 §3/4 十一项，与精确 v1 的方法、具名表、反侧和实际 Book owner 正文互核。不重审首批、重要修订、其它保留或整日终审；不修改报告或 Books。

| 项 | 复算与书稿处置 |
| --- | --- |
| #116 [Dynamic Token Halting/Table 3](https://arxiv.org/html/2303.05078v1#S6.T3) | 对：近距 [0,30) L1 92.2 对 92.2，远距 [50,∞) L2 40.8/41.2，扩容的 43.4 另列。代表身份未随 token 后续不更新而消失。Ch49 [稀疏与条件计算](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#稀疏与条件计算省掉工作前先保留执行身份)确有活跃执行行与持久身份、索引和布局成本的分工；已覆盖的是设计约束，不是同一视觉实现或 LLM 生产速度。 |
| #133 [SLCA/Table 3](https://arxiv.org/html/2303.05118v1#S4.T3) | IN21K-Sup 88.86→90.70、Cars 加 LN 67.90→67.73 均真；类均值和协方差仍是旧类状态。现案例限该类增量协议，末阶段汇总不能证每阶段无遗忘；仅报告成立。 |
| #134 [R-Tuning/Table 1](https://arxiv.org/html/2303.05122v1#S4.T1) | 16-shot 同组的 CIFAR10 AUROC 84.84→94.66，TinyImageNet 闭集准确 90.00→86.60，确为不同数据与指标；报告未由此选择通用报警阈值。仅报告成立，不带入后来的同名拒答工作。 |
| #136 [Cones/Table 1](https://arxiv.org/html/2303.05125v1#S4.T1) | 同单体文字 `.312→.361`、图像 `.744→.725` 均真；`.337/.698` 是双体配置，不当作同一指标人口。局部索引及表示相似度不证概念独占或净内存。只读数字和普通方法文字，未取样例图。仅报告成立。 |
| #207 [Replacement as Self-supervision/Table 5](https://arxiv.org/html/2303.05313v1#S4.T5) | RefCOCO+ 三列 58.5/65.9/46.3→59.0/67.1/47.3；整套训练变化不单独归因某个替换。Ch23 [全局匹配与真实消费者](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局匹配预测目标与真实消费者)的 HarmoCLIP 对照确实分别处理全图匹配和词/区域直接支持及身份；已有的是全局得分不能替局部支持或下游核验的判断，不暗示该书段已包含本论文的替换算法。 |
| #219 [MMCosine/Tables 2–3](https://arxiv.org/html/2303.05338v1#S3.T2) | CREMA-D 音频 probe 56.32→48.66、视觉 32.26→42.40；SSW60 的 mid-concat 73.32→75.95 是另一组数据和读出。Ch23 同小节的受限音视频分支实际区分 pooled、联合目标和各模态冻结 probe；机制覆盖是分别验读出，不把本论文的归一化当已在 Books 实现。未获取音视频。 |
| #232 [3DGen/Table 1](https://arxiv.org/html/2303.05371v1#S3.T1) | 图像条件头部类别 Chamfer-L1 `.219/.181/.172` 对应 3DILG、3DGen、额外预训练版，Shading-FID 是独立的外观统计。限定训练与输出、解码与渲染费用，不当作环境状态或可执行交互。仅报告成立，未取资产。 |
| #233 [Quantizing Code Models/Table II](https://arxiv.org/html/2303.05378v1#S4.T2) | cloud CodeGen-6B FP32/INT8 实为 27.1/7.9 GB 存储，7.81/4.02 s/prediction；同表 On Device 是 70.4/25.4 s/prediction，不混成同硬件，不冒同为常驻或运行碳观测。Ch49 [量化验收](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化验收不能只看平均分逐例一致性与分布漂移)确有绑定执行产物、硬件、输入输出和评价，以及逐例与整体分立的合同；不另写特定引擎配方。仅核普通生成统计。 |
| #245 [MathPrompter/Table 1](https://arxiv.org/html/2303.05398v1#S3.T1) | 92.5 对 89.0 的 PaLM 540B 自一致及 175B 8-shot CoT 93.0 不是同模型/同书中统一预算；175B 未显式标记的行由表注支持。一致性故障是两个求值器可共错，不当作证明。仅报告成立。 |
| #257 [Restoration-based Generation/Table 1](https://arxiv.org/html/2303.05456v1#S4.T1) | 无条件 CIFAR10 的 3.04 FID/4 NFE 与 2.47/7 NFE 是不同恢复配方和步数。Ch24 已实有更精准的 [分别改变退化、表示和计算主干](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从基线路径出发分别改变退化表示和计算主干)：前向路径、反向条件与完整费用分别验收，Warm Diffusion 对照明确少 NFE 不等墙钟。建议日报第 3 节改链这里；不把该原则等同 Ch24 已列 RGM 的 MAP 配方，无增写需求。 |
| #267 [Cal-QL/Tables 1–2](https://arxiv.org/html/2303.05479v1#S7.T1) | large-diverse CQL `.27→.84` 对 Cal-QL `.32→.94`，medium-play 最后 `.99` 对 `.98`，后者不是全面优势。`.22` 对 `.44` 是另表跨任务平均累计 regret，非每个任务或同一时刻。报告不把参考回报的训练约束当任意域准确值或实体控制间接保证；仅报告成立。 |

结论：本组 11 项作者证据通过，实际 Books 处置在上述窄命题范围成立；RGM 改链建议不需重做证据或 Books 写入。不代其它材料、覆盖关项或日级独立验收。
