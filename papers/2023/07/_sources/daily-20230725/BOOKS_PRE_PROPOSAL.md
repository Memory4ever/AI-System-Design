# 2023-07-25：Books 写前拟案

作者提案，只有一段；未改 Books，未签独立 PRE/POST。写入前请非作者重新读实际目标、直接两侧及精确版本，决定是否真的填补长期差额。作者对读时 Ch49 SHA-256 为 `053edce43870c75761774f62c0857e21f19680cc170c5b2e637719f87d5d3ae6`；不是共享写入锁。

## Chrion：把延迟做目标或把延迟做约束

- 唯一 owner：`INFER-TENSORRT-LLM`，[Ch49「异构 Kernel Placement 先证明依赖，再决定放置」](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#异构-kernel-placement-先证明依赖再决定放置)。
- 拟插入：在 Tessera 的 `SF-2026-ARXIV-2604-10180` 标记后、「不规则形状还可能迫使执行计划拆开**同一个**算子」前。前面两段已经讲了依赖建立、跨边等待、关键路径成本和容量验收；再前的 Tensor Placement 已讲 profile、可用容量、跨阶段 switch。后面的 HeteroLLM 是同一个算子的拆分，不是这个全图目标的换法。Ch54 管物理预算，Ch56 管服务 admission，不重复索引。
- 证据：[Chrion v1 §3、Eq.2/4/5，§§6.2–6.4 Table 6、Fig.10/Table 7](https://arxiv.org/pdf/2307.11339v1#page=10)。两计划同图而目标不同：显存优先是在已选延迟上限内改善显存，不是最短关键路径顺带最省；Fig.10 over-offload 失效，Table 6 batch 16 / I/O 128 行显示该求解未获得可用的混合显存优先结果。Table 7 是不同负载，不作一般 SLO 承诺。

拟加入的原段：

同一张图的最低延迟计划也未必是显存压力下要运行的计划。若已有可接受的单图延迟上限，可以先把跨设备边的搬运计入各前驱到达时间，再和目标设备空闲时刻取较晚者；在这些可执行的候选里，分别比较最快计划与延迟达标时峰值显存较低的计划。[Chrion v1 的受限 RNN 对照](https://arxiv.org/pdf/2307.11339v1#page=10)中，增加 CPU 放置可以少占显存，但更大的 batch 或 I/O 会让混合路径比纯 GPU 慢，不能把两套计划的最好值合成一个结果。算子画像、CPU 占用、PCIe 搬运及峰值缓冲都应计费；找不到测得满足延迟的混合计划时，保留已验的单设备方案或降低负载，不从单图结果承诺多请求尾延迟。<!-- source-family:SF-2023-ARXIV-2307-11339 -->

## 不改 UP-DP

`TRAIN-DATA` [Ch27](../../../../../books/part-04-training-system/27-data.md#post-training-data-selection-是当前-policy-的在线控制环) 的在线 teacher/student 段已把样本覆盖从选择分数与标签可信度中拆开；随后 Google 高保真标注段已把原池、选后池、专家标注和自然留出分开，REFINE 又明确比较等标注预算与全流程成本。UP-DP 不是两种旧方法的同实现，但把 BLIP-2 选池与另一个冻结 CLIP 线性头分开及 Caltech101 反侧，足够作日稿的历史对照，不再插一段重讲已有分工。

R-FAST 仅留日稿证据：Ch36 的异步图 SGD 已经要求显式区分混合和本地梯度参与，随后 EControl 也已分别拥有通信后的重建与未送增量状态。本窗新增的是八卡单机仿真的定量反侧以及共享根等具体假设，未达到另加长期段落的证据强度。
