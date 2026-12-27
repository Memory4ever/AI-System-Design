# 04-29 作者写前提案（未写 Books）

只交主协调独立校准及书稿锁，不改书、不预签。

## Ch27 `TRAIN-DATA`

锚：[Ch27 数据选择邻接](../../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重)中“扩大数据选择规模时，要把候选池大小和实际选中量分开”之后、“固定小预算下，独立top-k”之前。已有池/子集轴和 selector 费用；[DataComp v1 §3.1/3.4/Table 2、Table 3](https://arxiv.org/html/2304.14108v1#S3.SS1)增加固定**实际被见样本次数**、不固定 epoch 或最终子集大小的比较，以及过滤组合的反向例子。

> 比较筛选强度时，不必强迫所有团队最后交出同样大的子集。可固定来源池、模型和下游训练所见样本总次数，让强筛后的少样本按相同曝光预算循环。这时强筛既剔掉候选，也提高保留项的重复次数，不能将提升都叫数据更干净。[DataComp 的组内对照](https://arxiv.org/html/2304.14108v1#S4.T3)中，small 档同看 12.8M 次样本，单用 CLIP 分数的子集约 3.8M、38 项均值 0.172，叠加图像过滤的约 1.4M 子集均值反降到 0.144；更大一档的同类组合方向可变。应保存池身份、子集、实际曝光与重复和分任务指标，筛选器计算、数据获取与去重仍单独计费；跨档换模型/预算或换源的结果不能当固定池的单因素因果。<!-- source-family:SF-2023-ARXIV-2304-14108 -->

## Ch28 `TRAIN-PRETRAINING`

锚：[Batch、tokens 与 optimizer steps](../../../../../books/part-04-training-system/28-pretraining.md#batchtokens-与-optimizer-steps-不是同一计量)的“增大 batch 可以提高矩阵规模和并行效率”段后、新的 batch 符号说明段前。原文已有相关 token 噪声和步数分账；本次受控比较**近乎消掉数据抽样噪声而 Adam 和 SGD 未收敛到相似行为**，不改 04-22/04-27 的尖峰诊断。原证 [v1 §§2–4、Appendix B.4](https://arxiv.org/html/2304.13960v1#S3)。

> 若怀疑两个优化器的差异主要来自随机梯度抽样，可把 batch 推到接近全数据，并单独关闭 dropout，再检查差距是否消失。[受限全批实验](https://arxiv.org/html/2304.13960v1#S3)在所测文本模型上仍见 Adam 比 SGD 的训练损失下降得更好；有些设置中带动量的坐标符号更新接近 Adam，较小 batch 却可更差。因此该差距并不需要抽样噪声才出现，尚未确定是哪种确定性更新几何产生优势，也不否定小 batch 噪声的作用。各档步数、总样本、调参和运行时间不同时，需分报每步进展、完整训练费用与泛化；图像带 BatchNorm 的分块累计也不能冒充精确全批。不要用全批反侧为大模型的 batch 或 optimizer 签统一配方。<!-- source-family:SF-2023-ARXIV-2304-13960 -->

## Ch66 `PLATFORM-EVALUATION-SYSTEM`

锚：[软件性能优化还要按输入验收](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#软件性能优化还要按输入验收)首段的逐输入验收之后、仓库级意图审计前。既有段分 workload 监测 patch，无 nightly 检测/定位两阶段及完整模型调用链；[TorchBench exact v1 §4.2.1–2](https://arxiv.org/html/2304.14226v1#S4.SS2)补这项，勿把旧工具当本日首发。不触碰其他 Ch66 的引用或 owner。

> 单算子变快仍可能绕开框架中真正回退的调用链。可在 nightly 用固定模型步分别测训练/推理、CPU/GPU 和时间/内存；超过预设回归阈值时，再在相邻提交之间缩小可疑范围，用原模型和 profile 检查具体栈，而不是每天对每个提交跑完整模型库。[TorchBench 的受限实例](https://arxiv.org/html/2304.14226v1#S4.SS2)找到过在小算子基准不显眼的重复检查及 workspace 未回收问题。二分依赖能够重演且回归区间确可划分，短暂回退后恢复或噪声可能逃过 nightly。应共同记录实际负载、依赖/设备、估计波动、重测及归因范围，留微基准用于定位但不由单核速度或同日无告警批准全框架性能够用。<!-- source-family:SF-2023-ARXIV-2304-14226 -->
