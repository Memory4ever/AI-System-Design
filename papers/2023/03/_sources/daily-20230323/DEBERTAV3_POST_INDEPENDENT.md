# 2023-03-23 DeBERTaV3：实际书稿写后复核

复核者：总协调（非实际书稿写入人），仅负责此段；结论：通过。

- 读回 [Ch28 实际段与上下文](../../../../../books/part-04-training-system/28-pretraining.md#目标扩展与训练计算路径)及相应 Git hunk：上段 METRO-T0 负责哪些位置/事件各受何种监督，新增段接着区分生成器表与判别器残差的读写，后段再切入词表投影成本。未复述别章 embedding 定义，主命题无需产品名也成立。对应 `SF-2021-ARXIV-2111-09543`，没有复制成第二 owner。
- 核 [v3 §3.3](https://arxiv.org/html/2111.09543v3#S3.SS3)：`stop_gradient(E_G)+E_delta` 前向依赖生成器表，RTD 对两份 embedding 参数只更新残差、不更新 `E_G`；这并未否定 RTD 也更新判别器其它参数。[v3 A.3](https://arxiv.org/html/2111.09543v3#A1.T13)中 ELECTRA 重实现的 ES/NES/GDES MNLI-m 次序及 87.9/86.3/88.3 与正文一致。保留残差、采样、判别路径成本，不把该对照写成 decoder-only 通用结果或整步提速。
- 实际采用的旧机制与新增证据区分见[写前回执](DEBERTAV3_PRE_INDEPENDENT.md)：停梯度参数化并非 v3 才出现，修订的增量是同配方重实现对照。此次复核不替代日报 §6，也不关闭新增的独立修订分支。
