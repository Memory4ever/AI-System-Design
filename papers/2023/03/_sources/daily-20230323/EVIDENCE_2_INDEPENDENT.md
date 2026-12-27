# 2023-03-23：后九项及明确修订排除的独立复核

复核者：03-03～03-12 写作子任务，非本日报作者及 Books 写入人。仅北京 2023-03-22 来源窗；复用[前八](EVIDENCE_1_INDEPENDENT.md)、[首批日期和准入](ADMISSION_INDEPENDENT.md)与[DeBERTaV3 写前](DEBERTAV3_PRE_INDEPENDENT.md)。本回执不签日级终态或实际 Books 写后。

## 证据读回

| 原件 | 独立判断 |
| --- | --- |
| [3D-CLFusion v1](https://arxiv.org/html/2303.11938v1#S4.T1) | 通过。Table 1 的 18.1/18.4/55.5 秒及正面渲染 CLIP 分，限同 64 提示、FFHQ 条件的 StyleNeRF/EG3D 生成器和 200 次局部优化对照；速度相对约三倍而不是摘要跨系统百倍。部署时不做该逐提示优化，但训练潜码生成器和多视角先验并非免费。 |
| [ViC-MAE v1](https://arxiv.org/html/2303.12001v1#S4) | 通过。共享编码器的局部重建与相隔帧的池化对比确是不同监督；Table 2 的 63.86→67.66 是同所测线性 ImageNet readout，不拿不同预训练数据的 1.58pp 转移比较作归因。接受仅报告。 |
| [T-Dex v1](https://arxiv.org/html/2303.12076v1#S5) | 通过。2.5 小时 play 与少量任务演示职责分开；Table I 同硬件普通五项任务 22/48/76，预训练时长及第一接触仍有限。实际 Ch25 已把真实触觉直入策略和未来接触预测分离；具体控制的 owner 仍在 Ch26，不把本论文当世界模型预测或实际安全。 |
| [InDI v1](https://arxiv.org/html/2303.11435v1#S6.F9) | 通过。Table 1 同去模糊协议的 FID 和 PSNR 方向不同，Fig. 9 非同一点同时最佳。#330 的确版公告日已独立复算；无需显式解析退化模型仍需成对监督，不能认证失去的真实细节。接受在既有 Ch24 论点下仅报告案例。 |
| [Universal Smoothed Score v1](https://arxiv.org/html/2303.11669v1#S5) | 通过。独立等方差通道的均值和解析残差是学习/表示分解；不证明多通道快速混合或任意分布条件数。§5 最佳 FID 14.15 属单通道，125 条 Markov 链各取 400 样本而不是 50K 独立实测调用。 |
| [DeBERTaV3 v3](https://arxiv.org/html/2111.09543v3#A1.SS3) | 通过，独立写前见单独回执。v3 加同 ELECTRA 再实现的对照，不把 v2 的 GDES 当新机制，不为训练壁钟或任意后端背书。 |
| [SAQ v5](https://arxiv.org/html/2111.12273v5#S4.SS3) | 通过。对读 v4/v5 后新增的是复用训练上次的正交梯度方向，实际 Table 6 的完整/复用/普通 SGD 比较确为 841/1454/1632 images/s、75.1/75.0/74.4 Top-1，仅同批次 4×V100、4-bit ResNet-34。不是推理吞吐或通用 QAT 推荐。 |
| [Denoised MDPs v5](https://arxiv.org/html/2206.15477v5#A2.SS5) | 通过。v4 的 B.5 将对照概称 2b/2c；v5 实际明确 2b 承载全部主文结果、对照只用删掉 y 到 z prior 直接输入的 2c 改型。表行和主结果未变；不比较完整 2c，不把时长假说或 latent 分类写成普遍可舍弃观测。 |
| [PRedItOR v2](https://arxiv.org/html/2302.07979v2#A6) | 通过。v1 无该附录的小型对照，v2 新增 20 底图各 5 条手写指令的 CLIP/LPIPS/结构距离，用于判定编辑强度影响而非替代真实结构或公平人评；作者明确指标/人口有限。现有 Ch24 输入约束与不可见内容边界不需为此改稿。 |

## 两处须重开的 consequential exclusion

1. **#467 PromptCap v2**：[v2 §5.3.2 / Table 4](https://arxiv.org/html/2211.09699v2#S5.T4) 有 [v1](https://arxiv.org/html/2211.09699v1) 不含的 Flan-T5-XXL 对照，不只是更新旧任务数字。固定 PromptCap 后，Flan-T5-XXL 与 GPT-3 的准确率分别为 OK-VQA 42.0/60.4、A-OKVQA dev 41.5/56.3、VQAv2 70.9/74.1。读者改变对知识型与普通视觉问答的影响幅度不同；16-shot 与另一示例预算、模型及规模共变，不能归因于某单一变量。建议按重要修订纳入，只报告读者/任务依赖，不重复原视觉转写机制、不改 Books。
2. **#528 Vid2Seq v2**：[v2 Table 8](https://arxiv.org/html/2302.14115v2#S4.T8) 在 [v1](https://arxiv.org/html/2302.14115v1) 已有的 YT-Temporal-1B 结果之外，新增无额外视频预训练与 HowTo100M 预训练两行，同为 314M Vid2Seq。三个条件的 CIDEr 分别 MSR-VTT 57.2/61.5/64.6、MSVD 120.3/140.6/146.2；原版主表不变不能覆盖该新对照。只报告 clip-captioning 迁移边界，语料或总训练预算未隔离，不推出密集时间定位、最优数据源或通用扩量收益。不把 03-17 博文的旧机制作为本次改版。

其余具影响的原记录已核：#394 ANCE/ANCE-PRF 的引用编号改变但关键分数保留；#423 Merak 与 #566 ElasticViT 的对比正文和表项相同；#488 的主要具身策略表是脚注引用序号变化而非成功率或反馈机制变化；#575 确实多分类示意，没有新受控实证。首批一般排除见准入回执，不重扫整榜。未阅读或转交受限材料。

机构与退出：重算本窗 Google [带时区 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-21T16%3A00%3A00Z&published-max=2023-03-22T16%3A00%3A00Z&max-results=50) 回 0，不能否定 Pubs 目录中因无日字段无法核定的事项。按 §2 和 DISCOVERY 对 Research 回放、机构近邻、年份目录及年档做切片验收，不把阴性、年份页或日后捕获当日级全覆盖。Sparks 官方 WP 原件复读 `date_gmt=2023-03-22T13:30:25`，只能签题录元数据；现材料不证本窗同核心正文可读，§5 精确隔离及重开条件成立。Hunyuan 用户暂停，不查。

阶段结论：后九项证据通过；须定点处理上列两个旧排除后再核整日候选及 DeBERTaV3 的实际书稿和独立 POST。复用前八项已落实的定点修正，不要求重复审阅。
