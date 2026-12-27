# 04-27 作者写前提案（未写 Books）

以下仅交核源、章节差额和共享写入序列。未经独立 PRE 和主协调实际授权，不写书。

## Ch28 `TRAIN-PRETRAINING`

锚：[Ch28 原有优化诊断](../../../../../books/part-04-training-system/28-pretraining.md#动态逐层控制带来的新状态)：“做干预试验前，可以先在不改训练配置的情况下回看异常”之后、“动态逐层控制带来的新状态”之前。前文诊断同样 moments 下 epsilon 对实际更新和诊断比的影响。本项是用**新梯度对照当前累计二阶矩的时效**，且按张量限制更新，不将现有同状态诊断当成本次 RMS，也不替换它。[原证 v1 §§3.4–3.6 / Fig. 9–11](https://arxiv.org/html/2304.13013v1#S3.SS4)；int8 和模拟 FP8 不混入该段的因果对照。

> 即使不是 epsilon 主导，优化器的二阶矩也可能落后于梯度突然上升的速度。可在同一 tensor 上把当前平方梯度与累计二阶矩做比，再聚合为 RMS，检查较高读数是否与后续 loss 尖峰对齐。这是尺度时效信号，不是实际参数更新或普遍预警阈值。[StableAdamW 的有限对照](https://arxiv.org/html/2304.13013v1#S3.SS5)据此按 tensor 对 AdamW 梯度更新乘不大于一的因子，和先按全局范数裁剪梯度不是同一操作。作者只在所测 CLIP 配置的 patch embedding 日志中见到 1–8 步的先行案例；全局裁剪在对照中也能去掉不稳定，不从先后关系给唯一根因。先保原训练配置、梯度与二阶矩读数、实际更新和 loss 对齐的日志，再用质量及完整训练成本区分是否值得付逐 tensor 归约及改变训练轨道的代价。<!-- source-family:SF-2023-ARXIV-2304-13013 -->

## Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS`

锚：[Training / Inference mismatch](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#training--inference-mismatch)中的“训练与部署的空间支持也可能不同”段及其来源注之后、Framewise AR 段之前。既有段已有位置场与全图推理，增量是**随机尺寸与全图训练占比成为可实测预算/质量轴**，区别位置场或拼块推理。[原证 v1 §§3.1–3.4](https://arxiv.org/html/2304.12526v1#S3)、[§4.1](https://arxiv.org/html/2304.12526v1#S4.SS1)及 Tables 1、3。

> 位置场还能把“训练时看多大的一块”变成一条预算轴。用同一整图坐标系给随机尺寸的 crop 加条件，保留部分整图训练，让网络在局部损失之外偶尔读到跨区关系；推理仍对完整噪声图做全部去噪，不是逐块采样再拼接。[Patch Diffusion 的受限对照](https://arxiv.org/html/2304.12526v1#S4)中，只用局部训练的配置 FID 明显不利；保留全图后，部分所测小样本数据能以更短训练得到相同或更好 FID，但较大数据的表也出现训练更快而 FID 反退。要把尺寸抽样、整图比例、样本/迭代、生成的完整费用与全局构图独立验收；跨区依赖或质量预算不合时，保增加全图训练的退路，不能用相同采样步数或更少训练时间批准无损生成。<!-- source-family:SF-2023-ARXIV-2304-12526 -->
