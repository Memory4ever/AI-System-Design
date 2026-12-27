# 2023-02-07 Daily：FourierLearner 实际写前复核

复核者：本对话协调者（非本日作者）。实际读 [Ch13 相对位置→ALiBi](../../../../../books/part-02-model/13-position-encoding.md#为什么还需要相对位置)与 [Ch22 核化读写](../../../../../books/part-02-model/22-long-context.md#线性attention的最小读写桥梁)。前者介绍 pair 偏置，后者管 kernel state，没有解释位置函数如何适配这个接口。现有 Ch13 的近似 Fourier 位置曲线是已训练 RoPE 激活的诊断，不是显式学习谱生成位置特征；不重复该段。

读 [v1 §3.2 / Eqs.3–5](https://arxiv.org/html/2302.01925v1#S3.SS2)、[语言对照](https://arxiv.org/html/2302.01925v1#S4.SS1)和[表3](https://arxiv.org/html/2302.01925v1#S4.T3)。可采：位置项为坐标差函数，其频谱经可采样且可计算密度的分布做有限估计，再入增广 Q/K；之后指数相似度还另经核特征近似，不能说分解普通点积就等价精确 softmax。长度项线性要固定内容和位置特征宽度，误差、训练、测到的步率及可适配原模型是另账。WikiText-103 的相对困惑度与普通图像 ImageNet/Places 上 TPU 步率反退并存。只采用一般序列位置和常规视觉对照，不扩域。

结论：限 Ch13 相对位置小节结尾、ALiBi 之前单段通过，不改 Ch22、已有章节状态或其他正并行内容。须保正确性/成本与回退，不能只以可分解或更低困惑度承诺通用性。作者落盘后另做实际 POST。
