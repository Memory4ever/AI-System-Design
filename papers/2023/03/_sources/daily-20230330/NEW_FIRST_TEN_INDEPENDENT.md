# 2023-03-30 Daily：前十项及 LLaMA-Adapter 独立复核

复核者：Laplace（非作者）。实际 §3–§4 前十项的准入、证据范围及 Books 处置通过；#315 的事件日期、证据和两处口径修正均已回读通过。本件不代其余十五项、Pauli 的 Replace 或整日通过。

## 原件

北京时间 2023-03-29，UTC `[2023-03-28T16:00:00Z,2023-03-29T16:00:00Z)`。独立重取 [01:04:57Z](https://web.archive.org/web/20230329010457id_/https://arxiv.org/list/cs/new) 与 [05:43:22Z](https://web.archive.org/web/20230329054322id_/https://arxiv.org/list/cs/new) 两次回放，均 HTTP 200，SHA-256 分别为 `2647574bbc49fe2308cd1cd5b1393325e2650f3a2bee65cd64bd264bd1f58ca3` 与 `65f4035b2982b66c599cb8f4a3b88ef80ea9f1488c7bf7329c822efb443ac101`，对应作者两份实物。只定点取下列号码，不把公告的 570 项当审阅队列。独立取得并读完整 arXiv 确版题摘；下列位置用作者保存的精确 PDF 原件/文本定位并与实写段对照。无图像或音频附件。

| 原榜和确版 | 对实际正文的独立裁定 |
| --- | --- |
| #6 [Robustness of Utilizing Feedback](https://arxiv.org/pdf/2303.15453v1#page=1) | 通过。Table I 无老师、未见物体 13.0/13.3/18.5 与已见物体 35.2/40.6/33.9 是相同列口径下的反向排序；混合反馈训练不能由单一比例背书。只保模拟结果和外部取证边界，Ch26「动作可以先为取证服务」实际分开获取证据与最终任务。 |
| #17 [SMKD](https://arxiv.org/pdf/2303.15466v1#page=7) | 通过。跨同类图的全局和 patch 蒸馏依赖小量确有类别标签。Tables 4–5 的同名 ViT-S 对照、1/5-shot 读数与阶段及 epoch 不匹配的训练时钟都保留；不把 HCT 转述变成同一复跑或把差额归给单一 patch 机制。 |
| #29 [HA-Fedformer](https://arxiv.org/pdf/2303.15486v1#page=7) | 通过。Table 1 CMU-MOSEI 的 43.8/48.6 Acc7、.702/.638 MAE，以及简化版 Acc7 49.1 但 Acc2 78.5 低于 79.1，均确在原表。客户端与输出的模态分开，收益不作隐私或通信保证。 |
| #55 [CP-ViT](https://arxiv.org/pdf/2303.15569v1#page=9) | 通过。Table 3 自然图像 CIFAR-100 比的是连接比例、拓扑及准确率；100/88.96/87.50% 与 91.10/91.32/91.11 对应，非单调也不是实机内核延时。排除医疗专项，不以生物类比作额外正面证据。 |
| #61 [EXPRES](https://arxiv.org/pdf/2303.15591v1#page=7) | 通过。可训练输出提示、冻结块内残差和 VPT-deep 不是同一路径。Table 1 natural 与 structured 宏均值增幅不同；提示数量寻优、附加 token、残差与训练费用留在限定。 |
| #73 [ChatGPT 摘要事实性评价](https://arxiv.org/pdf/2303.15621v1#page=7) | 通过。Table 2 两种提示下 CoGenSum 63.3→74.3 与 XSumFaith 64.7→63.1 方向不同；不与 Table 3 的排序或严重度拼成一个评分。Ch66「Scorer 不是绝对真相」实际保留评价器权限和独立人评，不将 LLM 声称的解释当证据。 |
| #82 [StyleDiffusion](https://arxiv.org/pdf/2303.15649v1#page=6) | 通过。Table 1 与 DDIM 对照中 SDist/NS-LPIPS 降但 CLIPScore 84.2→79.3%，与 Null-text 的 CLIPScore 方向相反。只保值侧反演和空间/结构反侧；非所有基线净优、非端到端净速，不取素材。 |
| #94 [DisWOT](https://arxiv.org/pdf/2303.15678v1#page=7) | 通过。排序代理的 72.36 低于 Synflow 74.61，而该 CIFAR-100 蒸馏对照 73.99→75.25。搜索 48k 迭代、完整蒸馏、线上推理各自成本，不采用摘要观感上的“全程免训练／180 倍”。 |
| #102 [Multilingual Fairness Evaluation](https://arxiv.org/pdf/2303.15697v1#page=13) | 通过。合语种 BERT 的年龄 MUED .0306→.0159 与其他属性/方法的结果区分，只消费聚合防御性公平评价，不使用个体推断。Ch66 分布约束段与该分量分账相容。 |
| #112 [Explicit Planning for Logical Reasoning](https://arxiv.org/pdf/2303.15714v1#page=7) | 通过。Table 1 Entailment Bank I，Base→A 的 AUROC .56→.87 与负侧 .78→.54 并存，B 为 .94/.82。限形式任务的观察与验证，不证自主工具权限、物理事实或任何证明路径可用；Ch79 管的是前瞻候选与实际证据的权限差别。 |

## #315：已存在的家族与本窗论文增量

- [03-20 作者仓实际回放](https://web.archive.org/web/20230320155856id_/https://github.com/ZrrSkywalker/LLaMA-Adapter)已明确名为 Zero Attention 的机制、52K 示范和权重入口。[03-25 回放](https://web.archive.org/web/20230325064905id_/https://github.com/ZrrSkywalker/LLaMA-Adapter)也有上述描述，另见 1.2M 参数和 50 分钟。[03-29 同窗回放](https://web.archive.org/web/20230329054213id_/https://github.com/ZrrSkywalker/LLaMA-Adapter)明确链接 `2303.16199`。三份都检查实际仓内容而不只用 CDX；前两份可见 README 不足以证历史门控实现细节、旧树或权重文件确实可运行，也不排除曾有其他未查渠道。
- [v1 §5.3 Tables 4–5](https://arxiv.org/pdf/2303.16199v1#page=8)实证符合正文窄用边界：ScienceQA 验证 10/20/30 层 55.95/73.36/83.85（参数 0.97/1.37/1.79M），随机/零初始化为 40.77/84.04。分开两个表，避免用 1.2M 概述跨同预算或把下游反侧说成底座知识保持；Ch29 只承载冻结模型和窄软接口的既有判断，具体两表仅保日报。
- 事件归属：**旧机制日期不动**。回读实写 §3–§4 已明确旧仓只证明名为 Zero Attention 的设计，具体门控以 v1 原稿为准；表中为同家族新增论文证据（arXiv v1，原榜 New #315），明示非 arXiv Replace，保留合同用的「同家族重要修订」与「不重复评分」。两处修正均通过。
