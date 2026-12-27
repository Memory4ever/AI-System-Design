# 2023-02-01：Pipe-BD v1 独立证据与 Ch38 写前复核

复核者：Lagrange（非报告作者、非书稿写入者）。仅针对 [实际日报 §4](../../01/README.md#4-证据与知识整合) 的 Pipe-BD 与 [Ch38 局部目标段](../../../../../books/part-04-training-system/38-pipeline-parallel.md#改变精确求值与更新目标的替代分支)。北京 01-31 [同期榜](https://web.archive.org/web/20230131025739id_/https://arxiv.org/list/cs/new) New #240 为 `2301.12443`；证据读精确 v1。

**证据通过，建议改精确引文。** [§IV/Fig. 3b–d](https://arxiv.org/html/2301.12443v1#S4.F3) 明确教师块把自己的输出转交下一块；当前学生和当前教师消费同一教师激活，学生局部目标是逼近当前教师输出。§IV-B 的无需等待是局部 backward 完成后的 parameter update，不是所有活动全异步：新 step 仍等教师到达、epoch 开头进行整模型验证时同步；最慢设备决定稳态。Fig. 5 是 §VII-B 的 GPU 类型/调度敏感性，不是 §IV 的机制图。实际 4×RTX A6000、PCIe 4.0 在 [§VI/Table I](https://arxiv.org/html/2301.12443v1#S6.T1)，NAS ImageNet 的 DP 62m21s 对 Pipe-BD 14m15s 是 [§VII/Table II](https://arxiv.org/html/2301.12443v1#S7.T2) 的单 epoch 值；§VII-C/Fig. 7 的 21.3% 是 NAS ImageNet 平均额外内存，并非逐 rank 峰值，不能推断同质量到收敛时间、LLM 或跨节点。

**PRE 通过：**在 Ch38 章末知识交接之前、既有「局部目标解除全局 backprop update locking」论证之后，限补一自然段。现文拥有局部目标一般性代价，但未解释何时能使相邻学生版本不再互相阻塞。可写冻结教师提供每个块的固定激活输入及其对应输出目标，跨设备传的是 teacher activation，不是学生新状态或向上游回传梯度；因而各学生只依赖自己局部反传即可更新。教师前向/传输、激活驻留、最慢块及组装后整网质量仍须验证；保留传统精确流水线和全局反传，用于必须拟合全局同一目标的场合。不授一般异步 PP、原模型梯度保持、同收敛耗时或 LLM 实测。

未写 Ch38、日报或共享状态。若作者按此窄范围落盘，需复核实际正文及邻接。
