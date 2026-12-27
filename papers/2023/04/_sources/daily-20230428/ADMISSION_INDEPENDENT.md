# 2023-04-28 首批非作者准入

复核者：主协调（非本日报作者）。覆盖指定题摘和明确修订，不作整日证据签收。

- [04-27 10:31:33Z 原榜](https://web.archive.org/web/20230427103133id_/https://arxiv.org/list/cs/new) 953653 bytes，SHA-256 `39a8ef8ac045eab240880127b334a4f4ff5be931b95955cb89e16b0f1d4f9934`，三栏同为 Thu 27 Apr，507 个原位。下表六项均读对应 v1 完整题摘，据原始 New 独立对位；列表只作主题筛查，未作全部候选。#285 ACT 对照 [03-23 作者页](https://web.archive.org/web/20230323171107id_/https://tonyzhaozh.github.io/aloha/)中的同题、摘要与 action chunking 原句，不拿 04-27 arXiv New 移动同核心早稿的日期。

| 材料与原位 | 准入与下一证据 |
| --- | --- |
| [VP²](https://arxiv.org/abs/2304.13723v1) #291 | 通过。视觉代理与控制端执行的实测关系要在固定 planner、仿真任务和输入条件下比较，不能说图像指标无价值或保证物理安全。 |
| [Generative Relevance Feedback](https://arxiv.org/abs/2304.13157v1) #45 | 通过。生成扩展取代依赖初检的 PRF，但生成片段只供 BM25 等检索，不是事实；核相同检索器、模板与成本。 |
| [Objectives Matter](https://arxiv.org/abs/2304.13089v1) #13 | 通过。两类训练目标在相近架构上改变空间/全局读出的具体反侧，必须注明冻结 linear probe/密集下游和微调的不同。 |
| [SCM](https://arxiv.org/abs/2304.13343v1) #129 | 通过，限外部存储、回取与有界读取；真实上下文有效容量、读取错误、prompt 和额外调用须和可存长度分开。 |
| [CBR-ApSQL](https://arxiv.org/abs/2304.13301v1) #114 | 通过，限良性获授权查询。案例适用性及 fallback 的对照不同于 DIN-SQL 的任务分解；不得泛化许可或授权。 |
| [免训位置控制](https://arxiv.org/abs/2304.13427v1) #168 | 通过。空间信息在冻结生成器内如何影响区域以及检测代理是否等于正确布局，需独立核条件质量和图像质量。 |

- #409 [LMQL v1](https://arxiv.org/html/2212.06094v1)→[v2](https://arxiv.org/html/2212.06094v2#S6)明确新增 text-davinci-003 的有限远程集成对照，Odd One Out 42.86%/42.86%，Date 85.29%/86.10%。准入的是版本适用边界及同实验的对照，不重评分，不把有限 API 输入约束当本地 logits 能力。
- 代表排除：#115 HiQ 是确有实现的 Python 追踪，但题摘和有界例子不足以改变同一 serving 层的瓶颈归因；控制型 [2301.04783 v1](https://arxiv.org/html/2301.04783v1)→[v2](https://arxiv.org/html/2301.04783v2)的已见修订未添可配平新基准；#480 依官方撤回记录不进入候选或 Books。Google Atom 仅报告当窗有一个范围外条目，不等 DeepMind 论文目录为零。
