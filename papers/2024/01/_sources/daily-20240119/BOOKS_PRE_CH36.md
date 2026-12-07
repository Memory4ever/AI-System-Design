# 2024-01-19 Daily｜Ch36 作者拟稿，待独立 PRE

- Owner：`TRAIN-DISTRIBUTED-TRAINING`。[Ch36「Arrival Bias 与 Stale Direction 是两种独立误差」](../../../../../books/part-04-training-system/36-distributed-training.md#arrival-bias-与-stale-direction-是两种独立误差)末段及 HeLoCo 来源标记（当前 L2144）之后、`### 异步异构优化必须把 Runtime Heterogeneity 与 Objective Heterogeneity 分账`之前只插一段，保留原两段和两侧邻接。
- **现有覆盖与差额**：前文让 aggregator 保存当前 outer momentum 作为方向参考，决定哪些到达的增量要做方向校正，并将最终提交留给 outer optimizer；这并没有承诺方向参考何时刷新。新段只区分一次参数提交与一次动量刷新，不重写到场偏差校正、方向门控或 grace period，不写 DyLU 配方。
- **确版证据**：[异步 Local-SGD v1](https://arxiv.org/pdf/2401.09135v1) §5 / Alg.3 的两个分支都写 `theta`，只有每 N 次 server update 才刷新动量；旧 Async. Buffer 则等到缓存门槛才改参数。§7/T3 的 C4 困惑度是 DN+DyLU 联合对照，不能把质量差唯一归于刷新时钟；§3.2 的时间轴用真实设备统计生成确定性模拟时长，不是实跑集群墙钟。未改共享书稿。

**拟插入正文：**

方向参考用来判断如何接纳更新；另一项选择是参数何时提交、动量何时刷新。[一个受限的异步 Local-SGD 对照](https://arxiv.org/pdf/2401.09135v1)在每次接纳 worker 的更新时都推进全局参数，同时累积伪梯度；只有达到约定的更新次数才刷新动量，间隔内保留旧动量状态。这不同于等缓冲满了才提交参数，也不意味着外层动量始终反映最新参数轨迹。恢复时要分别知道参数版本、上次动量刷新位置和尚未用于刷新动量的累计量；更低的等待时间不能代替同质量对照，模拟时间也不能当作真实集群净加速。<!-- source-family:SF-2024-ARXIV-2401-09135 -->
