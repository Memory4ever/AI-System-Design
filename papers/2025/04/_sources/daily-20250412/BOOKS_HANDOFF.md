# 2025-04-12 Books 写前交接：残差分支的初始尺度

Owner：`MODEL-TRANSFORMER-LAYER` [Ch17「尺度、几何与训练路径的条件控制」](../../../../../books/part-02-model/17-transformer-layer.md#尺度几何与训练路径的条件控制)。只拟一段及其 Review notes，一次修改。读稿 SHA-256 `8e17d9cdfed911fbbbd0a10bc409962b5aa6359d051631da2ffdad7ad6702d76`；若别人修改同一处则先重新比较。相邻上下文为本节导语（「特别要分开前向状态有界、单条carry路径不放大与完整Jacobian稳定」）和 `Norm 的位置不仅能在残差入口和出口之间选择` 的投影重参数化段；上文诊断区分 Parameterization 与 optimizer，下文把增益推进到投影内部。本稿不重复写训练系统或硬件数字。

拟在导语与投影重参数化段之间插入：

> 保留 residual 的直接路径后，仍要选择每次写回多少。Pre-Norm 规范的是分支读到的状态，不能直接限制分支输出的尺度。Sandwich-Norm 在 Attention、MLP 各自写回前再归一化输出；随着层数增加，即使每次写回的尺度一致，累积结果仍取决于更新方向及相关性。一条[受限设计](https://arxiv.org/html/2504.07866v1#S2.SS1)将这第二次归一化的可学习增益初始化为 `c_branch / sqrt(L)`，其中 `L` 是 block 数，`c_branch` 是各分支的初始尺度系数。它调的是分支初始写入，不是把 identity 路径乘小，也不固定训练之后的尺度。作者的 13B 对照同时改变了 Norm 位置与初始增益；另一个 94 层、1.6B 模型在同一 Sandwich 位置去掉深度因子，才提供区分这两种改动的局部损失对照。两组都不证明任意宽度、深度、优化器或任务下没有 loss spike。分支多一次归约、旧 checkpoint 的尺度也不自动兼容；已有 Pre-Norm 训练稳定，或新增成本未经同预算回归验证时，原方案仍合理。<!-- source-family:SF-2025-ARXIV-2504-07866 -->

拟加 Review notes 一行：

> - `SF-2025-ARXIV-2504-07866`：2025-04-11 公开首版，[Eq. 1、Fig. 7–8/Table 5](https://arxiv.org/html/2504.07866v1#S5.SS4)；深度缩放的是分支输出 Norm 的可学习初始增益，13B 与 94 层 1.6B 对照分别回答整体位置变化与去除因子的局部影响。未核实际训练实现、独立复现、模型来源或 NPU 整栈性能，不采用 TinyInit 与 MFU 归因。

截至写前交接，未写 Books；实际写前、写后复核只记在独立记录，不把此稿当整合。
