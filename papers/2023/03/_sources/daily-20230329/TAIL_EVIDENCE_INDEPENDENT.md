# 2023-03-29 Daily：后十项首发和四项重要修订的独立复核

复核者：分区协作者 Sartre（非本日报、证据和 Books 作者）。只核北京时间 2023-03-28 [实际 §3/§4 后十项](../../29/README.md#4-证据与知识整合)。同期 Tue 28 Mar 公告的 #472/#476/#477/#505/#525/#529/#535/#541/#548/#554 逐个与确版 v1 对齐；沿用[前段回执](ROLLING_EVIDENCE_INDEPENDENT.md)的整页范围、分层排除和旧稿判断。不读隔离内容，不是日级通过或未写更版证据的预签。

- **#472、#476。** [Imagen 分类 v1 Fig. 3/p.5、Table 1/p.6](https://arxiv.org/pdf/2303.15233v1#page=6)上 CIFAR100 84.3 对 CLIP 68.6；ImageNet 62.7 则低于表列两档 63.4/75.1。共享随机数及逐步裁剪改变逐类调用数，只采用候选标签排序代理，不把统计读数当精确似然、判别前向或另一作者族的修订。[SEARLE v1 pp.6–8](https://arxiv.org/pdf/2303.15247v1#page=7)中 CIRCO 的多真值候选经该方法和目标近邻共同提供再筛，不能拿 mAP 当单目标 Recall 或独立去偏；FashionIQ 平均 R@10 的直接 XL 25.69 对逐图 XL-OTI 27.61，正文保留费用和性能反侧。Ch23 修改意图以参考身份、修改条件及正负支持分验，现有覆盖成立。
- **#477、#505。** [Active SSL v1 pp.7–8](https://arxiv.org/pdf/2303.15256v1#page=7) Fig. 3 是同 oracle 请求数下的最优线性读出的 MSE（合成同心圆，非实际人工 ImageNet 时延）；Fig. 4 则是已知标签数与 SSL 混合图权重，不宜把两图概括为同一「查询次数」对照。ImageNet Table 1 75.6 是引用的 NNCLR 基线，保留现有排重。[持续扩散 v1 §3.2/3.3](https://arxiv.org/pdf/2303.15342v1#page=5)确见系数 1、t=50 回放训练降而验证升；同 Fig. 2 的 t=700 没有同样过拟合，且优于直接微调，适合在正文明确新反侧，避免从早时刻外推。Ch28 Replay 已要求旧任务独立验证，未变写入权。
- **#525、#529、#535。** [EVA-CLIP 旧仓原对象](https://api.github.com/repos/baaivision/EVA/contents/EVA-CLIP/README.md?ref=f9ca2c364a7aa5c628e6a966b07a75f73afa88d1)于 03-22 的版本已经列 80.4 和权重链接、训练入口；[v1 Table 6](https://arxiv.org/pdf/2303.15389v1#page=5)同 40M、16×40 GB A100、ZeRO-1 四格为 132/76/64/55 min 和 33/26/18/16 GB，证据只覆盖配方消融。[DiffStyle v1 Table 1](https://arxiv.org/pdf/2303.15403v1#page=6)相加/线性/球插 FID 49.94/36.89/32.09、ID 0.3581/0.4040/0.4390，重建 FID 38.71 不是输入保真上限。[Text-to-3D v1 Table 1](https://arxiv.org/pdf/2303.15413v1#page=4)三行 0.2054/0.1963/0.1940 同为相邻视图 VGG 代理；后一路改提示，不与保提示同约束，不能作三维真实或语义不变证明。Ch28 目标和训练路径、Ch24 参考内容串扰已有边界，Text-to-3D 仅报告。
- **#541、#548、#554。** [KPEval v1 Table 2/Fig. 6](https://arxiv.org/pdf/2303.15422v1#page=8)：Table 2 短语级匹配支持语义法，但 Fig. 6 KP20k 对人的相关性上语义法只在 Precision/F1 领先，Recall 恰是精确匹配领先；应在正文并列。Table 4 及 KP20k/KPTimes 约 .6/.8 不认证绝对正确。Ch66 已分评价对象与量尺。[Stepwise SSL v1 Result 4.6/Fig. 2](https://arxiv.org/pdf/2303.15438v1#page=8)将小条件初始化、唯异谱的简化动力学与 STL-10 上有限非线性网络的定性观测分开；这里不是对任意网络的时间律。[SwiftFormer v1 Table 1](https://arxiv.org/pdf/2303.15446v1#page=6)替换注意力的 1.0 ms/79.7% 与完整块的 1.1 ms/80.9% 都是对比工作点，手机 CoreML batch 1 与独立 A100 吞吐不混；Ch49 既有按设备和执行账取舍的正文。未写 Books。

旁核前段 #396 的 [v1 Table 1 和评估说明](https://arxiv.org/pdf/2303.15078v1#page=6)：榜值属绝对 Pearson；MDRPE 为人工设计角色、仍由 LLM 打分，别读作人类评分基线。

请作者定点回填 #477 两横轴、#541 Recall 反侧；建议同时明确 #505 晚时步反侧和 #396 量尺/对照身份。不改变纳入、归属、Books。

## 作者后续落盘的四项修订和补正

原榜 Replace #849/#874/#898/#978 已对实际 §3/§4，以下均只签版本差额，不是日级 §6 签字。

- **#849 BiasBed。** [v2 p.7](https://arxiv.org/pdf/2211.13190v2#page=7)已有 DeepAug 方法行；[v3 pp.7–8 及附录 C](https://arxiv.org/pdf/2211.13190v3#page=7)新增 CAE/EDSR 的人口列、同源标记和逐次分布。ERM 的 ImageNet 73.8±0.2、ImageNet-R 22.8±0.4、CAE 44.4±0.3、EDSR 48.3±0.5 均核。不能视为单一纹理因素或同一人口比较；Ch66 已承载比较对象和 checkpoint 口径。
- **#874 PD-Quant。** [v3 Table 11/p.11](https://arxiv.org/pdf/2212.07048v3#page=11)给 W2A2/ResNet-18 256、4096 个校准例的 PD→PD+DC 46.76→47.28 与 55.30→55.33；同型号 [Table 10/p.8](https://arxiv.org/pdf/2212.07048v3#page=8)给单 A6000 制备 0.43/0.91/1.11 小时。建议分别链接两页；数值与处置正确，非线上内核时延。[v2](https://arxiv.org/pdf/2212.07048v2)已有 ViT W4A6，不重收；Ch49 的量化制备与实测区分不需要新段。
- **#898 Test of Time。** [v1 p.6](https://arxiv.org/pdf/2301.02074v1#page=6)已有 VideoCLIP/TACT 77.0；[v2 Table 6/p.15](https://arxiv.org/pdf/2301.02074v2#page=15)确增三骨干 53.0/54.1/57.5，指标为 Charades Atime。帧数、架构和预训一起变，仅跨骨干迁移反侧，不推帧数因果、旧目标新机制或需写 Books。
- **#978 Stochastic Interpolants。** [v1 §4](https://arxiv.org/pdf/2303.08797v1#page=28)已有 Schrödinger bridge 优化构造；[v2 §4/Eqs. 4.1、4.4、4.5](https://arxiv.org/pdf/2303.08797v2#page=28)确增从条件桥随机化端点、用单时刻密度接入输运的接口。Brownian 示例的等价限于单时刻边缘与对应生成方程，不是联合路径或有限步相等；一般桥不保证 h-transform 闭式，Ch24 已承载边缘与实际求解的分离。

前段 #89 已写清 V100/CPU、batch 1、5 次预热及 100 次迭代平均；#363 已把 Mr. TyDi Table 4 的 MRR@100 与 DeepQA Table 3 的 MRR@10 分开，并指出 w/o LR 部分仍使用词法数据。两处均已在实际正文读回，不用再审。§5 已有具体外部隔离及暂停来源，尚待上述两处后段口径补正和整日签字；不改报告或 Books。
