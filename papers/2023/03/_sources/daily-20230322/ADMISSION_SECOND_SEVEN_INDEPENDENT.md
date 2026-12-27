# 2023-03-22 Daily：第二组七项独立准入

复核者：Laplace（非本日报作者）。限 #301、#318、#394、#400、#485、#507、#512，不审 Replace、其他日期、Books 或 §6。复用[独立重取公告和日期边界](ADMISSION_FIRST_NINE_INDEPENDENT.md)；七条均为实际 `announced Tue, 21 Mar 23` 的 New，完整题摘已核，按 arXiv 第一版定位，不以当前合并版本替代。六份 exact-v1 HTML HTTP 200，MigBERT exact-v1 HTML 404，官方 PDF 实取 200；缓存 `/tmp/asd-march22-audit/`。未取图像、视频、音频或数据集。

| 原榜 / exact v1 | 独立裁定与核验边界 |
| --- | --- |
| [#301 RAFFLE](https://arxiv.org/html/2303.10859v1#S2.SS3) | **保留。** §2.2–2.3 分别定义先无奖励交互、后给定奖励作无新交互规划，区分 near-optimal value、按访问分布衡量的转移误差和表示恢复。只认普通 episodic、有限动作、rank-`d` 且可实现模型类；§6.2 的表示结果还需可达性/覆盖，不把前三者写成同一个指标、精确可辨识、全状态保证或实际控制安全。样本复杂度的比较应保留它所匹配的变量，不称全参数匹配。 |
| [#318 MigBERT](https://arxiv.org/pdf/2303.10893v1#page=4) | **保留。** PDF §2 和 Table 2/8 区别输入单位、词表与掩码监督：40K WP 输入而不是只在旧字词表上 whole-word masking；用混合粒度掩码/监督再做消融。1M steps 并不把词表、语料、初始化和资源都控成一致；正文明确 base 在若干阅读理解上不胜 MacBERT，日本语的 NER 反侧也保留。不能照摘要写通赢或跨语言同一 tokenizer。 |
| [#394 Diffusion h-space](https://arxiv.org/html/2303.11073v1#S4.SS1) | **保留实际分析差分。** 原文 §2–3 承认既有 denoiser bottleneck h-space，不重收坐标本身；§4.1 对多生成样本在各时刻作经验 PCA，§4.2 Eq. (6)–(7) 只在给定当前 noisy input 下对 h 做 Jacobian/SVD，是单样本局部响应、不是跨样本主方向或因果分解。把某步方向用到全轨迹是经验选择，范围限普通几何/表征，不取图像或属性材料。 |
| [#400 Knowledge Base Completion](https://arxiv.org/html/2303.11082v1#S5.T2) | **保留。** WD-Known 抽已知事实作受控覆盖比较；Table 2 的 R@P90 例如 `hasCapital` 从 LAMA-T-REx .60 到 WD-Known .01，说明抽样人口可改变估计，不是模型有或没有这类知识的绝对比例。§6.1 是另一个按可接受类型生成缺失对并交人工的评估，不把缺记录当假、预测当已回填事实，也不使用或传播具体个人事实。 |
| [#485 MeBT](https://arxiv.org/html/2303.11251v1#S5.T2) | **保留。** §§3.1–3.3 跨注意力将可见视频 token 汇入固定 latent slots，再供被掩码位置读出；线性只在瓶颈大小/内部处理固定时描述规模关系，不把多轮解码、位置覆盖、codec 或总内存消掉。Table 2 同 128 槽，显存 18.2→7.4 GB 的同时 16 帧 FVD 92.2→95.2；Table 3 的 128 帧/配置另比，不把两表合并签任意长度或实际生产吞吐。未取影音。 |
| [#507 Localized Shape Variation](https://arxiv.org/html/2303.11306v1#S5.SS2) | **保留限普通形状。** §§4.1–4.2 固定种子限域中区别去噪阶段与条件内容，普通示例中保原 prompt 的 Key、换指定阶段的 Value；§5 的注意力局部限制/背景保留是另一个责任。§6.2 的注意力局部与整体注入比较主要为定性，不能赋通用几何/分割真值、非目标区域逐像素保证或统一时间窗；不取媒体。 |
| [#512 Context-faithful Prompting](https://arxiv.org/html/2303.11315v1#S4.SS2) | **保留。** §3 分开叙述者归属和用于校准的上下文冲突示范；Table 1 知识冲突的任务与 Table 2 的 NoAns/全体不同。RealTime QA 零样本 NoAns 30.6→87.8%，但该筛得的 HasAns 人口各方法皆 100%，不是所有可答问题上的准确率改善，也没证明上下文为真或能防外部指令。只采普通问答与聚合，不引用合成误导样例。 |

结论：指定七项可进入确版证据审阅，按表内边界采用。不改作者日报或 Books，不签日级完成。
