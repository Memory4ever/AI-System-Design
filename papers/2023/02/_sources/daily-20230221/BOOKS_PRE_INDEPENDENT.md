# 2023-02-21：三处 Books 提案独立写前复核

复核者：Lagrange（非 02-21 报告作者、非三处写入者）。对象为 [作者当次逐字提案](BOOKS_PRE_PROPOSALS.md) 及实际 owner 邻接；对照 [日报 §4](../../21/README.md#4-证据与知识整合) 及本窗原榜 New #6、#80、#211 的 exact-v1。只核数值通信、普通结构化答复与图像生成证据。

- **Ch36 / THC：PRE 通过。** [§§4.1–4.2、5、8.1](https://arxiv.org/html/2302.08545v1#S4) 的共享 offset/步长下，位置整数的和与实际贡献数足以还原受量化值的平均，并非「有损前的梯度 exact」。非等距索引先逐项查映射至较宽的共同整数格，PS 不需要逐 worker 完整浮点解码或重压缩，但必须做这一步 lookup；聚合后返还、跨 worker 对齐范围及位宽开销照计。4 worker、100G、默认 4-bit 是受测环境，不代表高效规模或任意拓扑。Fig. 4 标注 VGG19 与 §8.1 正文 VGG16 不一致，保持提案不写该模型倍率。实际 [Ch36 通信压缩段](../../../../../books/part-04-training-system/36-distributed-training.md#通信压缩必须把编解码写进-critical-path) 的逐跳 decode/add/re-encode 是别的实现；宜紧接其后、现有稀疏归约分支前，不将本方案替换所有 collective。
- **Ch66 / PAC prediction sets：PRE 通过，采用时把保证条件写实。** [§2.1、§§3–4.4、§5](https://arxiv.org/html/2302.08703v1#S3) 由 AST 子结构决定可替换位置、限制 hole 数，通过校准集上的参考程序包含关系选阈值。建议将「用独立校准标签限制参照程序不落在集合里的比例」写成「在同分布 i.i.d. 校准下，以高概率控制新样本的参照程序未被补全集包含的总体风险」，不是单条局部正确的保证。§5 的 SQL/Python 对完整 AST 引用评估，同覆盖下少删节点支持这一局部表达分支；优化约束不保证可填、可运行、所有语义等价程序均包含或具执行许可。实际 [Ch66 全答/全拒与级联段](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从测量分数到回答或拒答需要显式效用合同) 对这一「第三种交付对象」还未覆盖，保留全拒、人工确认与独立测试。
- **Ch24 / CDM：PRE 通过。** [§§3–5](https://arxiv.org/html/2302.09057v1#S4) 的实作目标确实从边际加噪样本出发，以自身反向随机转移在两个时间的 denoising 预测做条件期望一致性；不是两份采样必须逐路径完全一致，也不能直接换成边缘相同但条件不同的 solver。全局结论限保守 score 场及在某正时刻的开集精确匹配等条件，实验不验其全域。§5 短段是 6 步、约 1.5 倍训练时间；同二阶 sampler 的 CIFAR/AFHQ FID 属若干受测预算，FFHQ 150K+55K 分开；20% 近干净时段去 DSM 的对照不如全程二者并用。实际 [Ch24 DDPM 段](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标) 已分开分布、拟合、离散误差；拟插在有限步段之后、零末端 SNR 之前，可补训练人口而不改既有 solver 解释，位置不与 02-01 Flow Matching 重合。

三处以这些条件窄写；我没有编辑 Books 或作者日报。最终需按实际修改和完整邻接独立 POST，不能拿本 PRE 充数。
