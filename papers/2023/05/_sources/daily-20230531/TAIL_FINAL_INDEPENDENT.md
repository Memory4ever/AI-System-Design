# 2023-05-31：候选尾组独立证据复核

复核者：主协调，非日报作者。限北京时间 05-30 来源窗、下列 11 家族的 v1 证据和实际采用边界；不替代其它候选、来源范围及整日验收。

| 原件 | 实际核对及审阅结论 |
| --- | --- |
| [GITM](https://arxiv.org/pdf/2305.17144v1#page=8) | §4 的实验与 Table 3 两行最后阶段 35.0%/67.5%，前 10 分钟合 12,000 步并对每子目标设上限；重用此前交互产生的记忆，不是同预算零经验增益。普通 Minecraft 模拟，读回结论只报告。 |
| [Multilingual Tokenization](https://arxiv.org/pdf/2305.17179v1#page=8) | Table 5 的 JSD 列 POS +0.395、依存 +0.463、NLI −0.516、检索 −0.648，NER 不显著。JSD 较大对应较少重叠；探针和端到端任务不能混，保持仅报告。 |
| [PuMer](https://arxiv.org/pdf/2305.17530v1#page=7) | Tables 1/3 的 ViLT VQAv2 为 69.5→68.9、1.76×，拆掉两路分别 1.52× 与 1.46×。吞吐用设备各自适用的批量，内存和吞吐对照不通算，不采用为实机单请求延迟。 |
| [DiffRate](https://arxiv.org/pdf/2305.17997v1#page=6) | §4 与 Table 1 的 MAE/ViT-H A100、FP16、batch 1024，86.88→86.72、299→450 img/s，仍有可微率搜索。报告区分主干不再训练与新增搜索训练。 |
| [CounterFact+](https://arxiv.org/pdf/2305.17553v1#page=5) | Bounded defensive readback：ROME 两套邻域测试的 .76/.14 及 1.5e−6/3.3e−5 实见表格，不是两个重新训练的编辑器。仅据此保部署前回归盲点，不采用测试操作细节。 |
| [Map-tuning](https://arxiv.org/pdf/2305.17691v1#page=6) | Table 2 同基础 BERT 的 EntityQuestions 41.7→49.0 与 Wiki-ET 77.5→76.6；加入有任务信息的映射是分开的设置。外部实体与预算依赖不支持在线刷新或模型参数获得知识。 |
| [Weak Teacher Distillation](https://arxiv.org/pdf/2305.18239v1#page=3) | §§3–4 的 79.89→81.33 适用于所选弱教师；Figs.2–4 将教师强度、软损失权重和初始化分开。优化速度不等最终质量，随训练改权重是讨论，不是已验证的方法。 |
| [Mix-of-Show](https://arxiv.org/pdf/2305.18292v1#page=9) | Table 1 普通物体组的图像/文本对齐方向并不一致；LoRA 的 .864→.778 与该方案 .868→.846 是图像列，融合后的不同文本结果不可合并解释。保额外融合代价，只报告良性物体切片。 |
| [RAPHAEL](https://arxiv.org/pdf/2305.18295v1#page=9) | Fig.6 区分空间/时间模块与 guidance sweep；40 输入 token 激活受测专家时，6 空间专家约降 24% DDIM 步率，不能套用到全请求或不同型号。限制后仅报告。 |
| [One (Giant) Step](https://arxiv.org/pdf/2305.18270v1#page=5) | Theorem 1、Conjecture 1、Proposition 1 与 App.B.9 用不同保证层级，不把对称目标中缺少 staircase 的反例删去。非部署级选择，论证范围足够支持仅报告。 |
| [PFNs for BO](https://arxiv.org/pdf/2305.17535v1#page=7) | §7.3/Fig.4 下半、附表 2 的 PD1 先验/共同起始点与 §7.2 的 BayesMark 不通算；用户先验用已有最优设置界定范围，非盲迁移。前置学习不免费，固定目标评估次不等固定总时长。 |

结论：本组通过；未以此复核替代 6 个重要修订、其余 v1、来源覆盖或实际 Books 验收。
