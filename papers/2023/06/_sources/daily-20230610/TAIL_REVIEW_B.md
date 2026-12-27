# 2023-06-10 Daily：尾批后十一项独立证据复核

主协调，未写下表证据段。窗口北京 06-09。榜号及三份原榜复用[非作者 A 批](TAIL_REVIEW_A.md)，只核后十一项；不代作者改前四处或整日签名。

| 原榜和精确原件 | 实查机制、证据和处置 |
| --- | --- |
| Cross #394 [Posterior Collapse v1](https://arxiv.org/html/2306.05023v1#S5.F2) | Theorems 1/4 与 Fig.2 是两种线性设置，3.331 对 CVAE，6.1739 对只有后一分量协方差可学习的两层 Markov latent；非线性 MLP 结果仅趋势。外部相关性、每层 KL 与重构不可互代，不采用任何通用阈值，只报告。 |
| Cross #408 [Matching Latent Encoding v1](https://arxiv.org/html/2306.05245v1#S4.T1) | 音频片段单调分配给词项的匹配与声学编码器分开。Table 1 Hard 对照 73.58→84.21 AUC、32.90→23.36 EER；图 2 的对齐设置是另一对照，不能给 DP 整体归因。词数受限，保时长与算量边界，Ch23 不另写。 |
| New #16 [ConceptBed v1](https://arxiv.org/html/2306.04695v1#S4.T3) | Table 3 的人评相关 CCD −.7488、CLIP .3486；DreamBooth CCD .0360 优于 TI-SD .1436 而人评 3.556 低于 3.694。只核普通图像组合评价。不能把参考 oracle 变成真实动作/关系标签、也不能据总体相关抹掉局部反侧。 |
| New #82 [Mixture-of-Supernets v1](https://arxiv.org/html/2306.04845v1#S5.T6) | 搜索配置消费超网权重不是逐 token 专家路由；En-De 预测误差 1.13/1.84 与 Kendall .71/.81 不同向。Table 6 的补训 31.0h vs 63.9h 不含完整超网准备，En-Fr 61.7h vs 60.1h 不省。只留条件复用案例。 |
| New #85 [Euclidean Distance Diffusion v1](https://arxiv.org/html/2306.04848v1#S5.T2) | 理论投影/流形对应依假设，实验模型和求解器不是直接验证该假设；CIFAR-10 10 NFE 3.85/16.86 与 CelebA 50 NFE 3.78/3.34 不属同人口，不拿同 NFE 替时钟或质量硬证。 |
| New #163 [MEME v1](https://arxiv.org/html/2306.04990v1#S6.T1) | Table 1 FFHQ256/200-step DDIM 三条指定行 11.64/9.20/8.52，平均 90.4G 与四份 82.9M 参数分列，非训练或端到端总费用。iU-LDM-L 9.14 转向局部反例；不以频率解释替每个专家的因果消融。 |
| New #173 [Mixed-TD v1](https://arxiv.org/pdf/2306.05021v1#page=6) | BFP-W8A8 内未压缩/压缩 69.3/69.1、702/1041 FPS 和 94/35 Mb；Table I 混硬件，不能拿原 FP32 的 69.7 当同误差。不凭算法名断言任意模型/后端同速、同质；本章已有分解与执行共设计。 |
| New #183 [TimeDiff v1](https://arxiv.org/html/2306.05043v1#S4.T4) | 真值混合只在训练，用 AR 初值和扩散整段为推断路径。ETTh1 两项消融和 Table 8 H=96 的 16.2/90.41 ms 计时是不同切片；未测监控/业务完整链路，不改通用条件生成。 |
| New #198 [Visual Prompt Tuning v1](https://arxiv.org/html/2306.05067v1#S5.T4) | Table 4 MAE 同 100 prompt tokens 的 CUB 42.15/65.46/70.56 与 Flowers 69.15/76.55/78.55，有门控与整形。不能因 token 计数相同推算力相等或每骨干同最佳层。 |
| New #203 [LM Integration v1](https://arxiv.org/pdf/2306.05077v1#page=4) | 内部语言模型是由模型拟合得来，非观测真值。IWSLT En-De 的 shallow 30.0、mini-self-attn 31.7、BT 34.1；联合后同 34.1，不把语音领域迁移直接当翻译通用胜出、也不以不同训练数据当同成本。 |
| New #249 [SyncDiffusion v1](https://arxiv.org/html/2306.05178v1#Sx1.T3) | 从每窗预测图构造感知距离回到当前 latent，不是免费拼合。偏好 66.35/33.65 是特定全景问题；计算附表基线 46.10s/FID 33.52 对 f=5 81.17s/FID 35.18，两数不支持免费改质量。 |

十一项处置通过，均不增加书稿；前批修正、实际分类和其它排除仍按日报停点处理。
