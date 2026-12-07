# 2024-02-10 首批 Books 写前提议

只读比较，[首批准入](INDEPENDENT_FIRST.md)与[作者证据](../../10/README.md#4-证据与知识整合)不代独立 PRE。三项可分别拒绝、判断已有覆盖或授权写入；未改共享 Books。

## N82 AWM

- **唯一 owner：** `MULTIMODAL-WORLD-MODELS`，[Ch25「Imagined rollout」](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout)。现文先用 Lipschitz 上界解释预测状态误差如何逐步传播，再区分在线 MPC 与用想象轨迹训练 actor；紧邻 WATO 已说明冻结模型仍能向输入传 Jacobian，但未区分同一模型内部的 attention 路径与下一步再消费自产状态而形成的外部梯度链。后文「Planning」的两步训练已有 detach/混合 context，讨论的是预测监督，而非这里的策略梯度接口。
- **拟插入：** 在“能 imagined rollout 与每次行动都做 lookahead planning 不能画等号”之后、WATO 参照优化段之前。对照两种接口：从预测状态递归展开并反传，或给初态和已生成动作历史直接预测后态，切除预测器自身的状态间迂回路径；不切除策略逐步决定动作的因果性。把梯度条件性、模型偏差和任务回报分开验，不宣称高质量梯度是无偏的。
- **可采用证据：** [§3–4.2](https://arxiv.org/html/2402.05290v1#S4.SS2) 的确定性、policy stop-gradient 条件和指定自注意力的上界，[§5 图 4–5](https://arxiv.org/html/2402.05290v1#S5.F5)的低维仿真，加 [App. F.1–F.2](https://arxiv.org/html/2402.05290v1#A6.SS1) 的 detach 与 LSTM 反侧。保留动作历史覆盖、长序列计算及独立真实反馈费用；WATO 继续叙述局部优化解的敏感性，不迁入本段或 Ch26/79。

## N248 POP

- **唯一 owner：** `MULTIMODAL-WORLD-MODELS`，[Ch25「Planning：怎样消费 imagined rollout」](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#planning怎样消费-imagined-rollout)。现有 DreamFormer 段区分“一个时间位置”与其携带的 2048 维状态，下一段转入多个对象 slots 的身份匹配。这两段讨论缩短输入序列或分配表示容量，未说明保留多个观察 token 时可采用何种输出因子分解，以及哪些临时读口不得进入下一步历史。
- **拟插入：** 紧跟“缩短想象的 attention 序列，还要区分一个时间 position 与它承载的状态维数”段、在“保留多个状态位置时”之前。同一观察的多槽可并行预测，由独立状态更新提交选定观察与动作；预测槽不进入 recurrent history，不借此改变环境步因果或无损复刻帧内自回归。既有对象化段继续拥有定位与匹配，不另讲 RetNet 内核或 LLM cache。
- **可采用证据：** [§2.3–2.4 图 4–6](https://arxiv.org/html/2402.05643v1#S2.SS3)和 [§3.2 图 9–10](https://arxiv.org/html/2402.05643v1#S3.SS2)。仅报告调用边界、临时槽隔离、模型训练变重与想象变快的取舍；不把 15.4× 当同 tokenizer 或整轮收益。预测表征、状态、策略更新、模型训练和独立回归全费；质量/时延失配保顺序观察解码或缩短 horizon。限普通模拟及聚合证据。

## N289 GPO

- **唯一 owner：** `TRAIN-DPO`，[Ch34「KL-constrained 最优策略」](../../../../../books/part-04-training-system/34-dpo.md#kl-constrained-最优策略)已区分闭式理想解和有限模型族内的 pair 拟合解，末段用受限可行集的反例说明两者即使各自解到最优也可不同；下一节「从 Reward Difference 到 Policy Difference」进入同 prompt log-ratio 差。这未回答即使理想参考可达、沿着离线损失下降为什么仍不能把漂移当成已验在线 KL。
- **拟插入：** 在有限可行集反例之后、Bradley–Terry 推导前，用一段区分不同反例。离线分布固定，当前策略会在训练中移动；在光滑损失且 margin 近零时近似为局部平方正则，但换成当前策略采样才有相应的逐回答 KL 梯度恒等式，不是同一个 loss。尾部的停/继续和系数需联合看，不以同一 `beta`、离线 proxy 单调下降或更低 pair loss 签发在线 KL/SLO。
- **可采用证据：** [§4.1–4.3](https://arxiv.org/html/2402.05749v1#S4)的近零近似、固定 `μ` 与 `πθ` 采样差额、共同全局参考却异地局部极小的反例；[§5 及 App. A.3](https://arxiv.org/html/2402.05749v1#S5)只支撑有限摘要数据与模型评判。保留重采样、对照选参和质量/漂移监测费用。Ch31 继续拥有 online KL 目标，不重复闭式推导。
