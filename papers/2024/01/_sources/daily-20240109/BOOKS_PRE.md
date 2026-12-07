# 2024-01-09 Books 写前候选

作者提议；未获独立写前通过，未修改 Books。两项可分别接受、退回或判已有覆盖。证据与反侧见[日报 §4](../../09/README.md#4-证据与知识整合)，采用范围见[非作者准入](INDEPENDENT_FIRST.md)。

## PRE 1 · Infinite-LLM

- **唯一 owner：** `INFER-KV-CACHE`。[Ch45「从进程私有缓存到可寻址的分布式状态对象」](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从进程私有缓存到可寻址的分布式状态对象)现段从 request-local tensor 推到状态身份、placement、staged transfer 与目标端 commit，末段要求迁移能与计算重叠、短会话保留本地。下一段[「分布式 Prefix KV 是带复制与新鲜度的 materialized state」](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#分布式-prefix-kv-是带复制与新鲜度的-materialized-state)讨论已物化的前缀副本与新鲜度，不能代替同一活跃请求内各 KV 段原地参与一轮 decode。
- **拟插入：** 在上一小节末句“保持本地并在切换后重算仍可能更便宜”之后、进入 Prefix 复制之前，加一段，不另建章节。新差额：当活动 KV 已分散且各段驻留处有可用计算时，可以把本轮 query 发到段所在处，回收局部最大值、指数归一化和 value 加权和，按共同最大值重标定后合并；不需要把全部历史 KV 搬到 decode 主实例，也不等于免同步、CPU 执行或跨请求 prefix 命中。段的版本、位置与掩码必须一致，分段缺失不得把局部输出当完整输出。
- **取舍与邻接：** 主要新增的是“移动计算输入与可合并结果”对“迁移驻留状态”的选择，不重复 [Ch55「Handoff 状态机」](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#handoff-状态机)或 [P/D/A/F](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#从-pd-到-pdaf分离是条件化切分不是单向演进)；如需邻接仅从新段链接 Ch55 的角色切分，不在相邻章再写算法。局部计算、传输、写入新 KV、慢段等待与失败回退均计费，热点过密/链路吃紧时仍保留同驻、本地分片或迁移。
- **采用证据：** [N104 v1 §§4.2–4.6](https://arxiv.org/html/2401.02669v1#S4)，[§6.2 图 8](https://arxiv.org/html/2401.02669v1#S6.F8.fig1)比较不同长请求占比的作者环境，[§6.5 图 11–12](https://arxiv.org/html/2401.02669v1#S6.SS5)观察局部计算和链路开销。吞吐不写成通用收益，不用 S3 冷恢复证明所有迁移劣势，不声称逐位相同。

## PRE 2 · DVT

- **唯一 owner：** `MULTIMODAL-REPRESENTATION`。[Ch23「从主干表示到密集空间输出」](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从主干表示到密集空间输出)引导段已说明输出网格须与原图位置对应、上采样不能恢复已丢细节；[「网格读出与直接像素接口」](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#网格读出与直接像素接口)首段由浅层与末层特征构造多尺度读出、验 head 及解冻代价。两处均未在这个接口分开“输入特征已带网格身份的干扰”与“head 读出或上采样不够”。
- **拟插入：** 在「网格读出与直接像素接口」首段后、双时点变化检测段前，加一段，不增 head 列表。新差额：同原图坐标的多视图可辅助分离跨视图共享的内容、只随 encoder 网格变化的成分与残余；用离线逐图拟合作 teacher，在线在冻结 encoder 输出上加小去噪器，再交给原有类型的密集消费者。区别于提高输出分辨率、仅重训 head 或给底座加 register；单任务增益不证明特征变干净对所有 consumer 都有利。
- **取舍与邻接：** 和前段衔接：先检验位置已对齐但特征被污染，还是读出位置不足；先用同骨干、同评测的原特征做对照，再算逐图 teacher、学生训练、在线额外 block 与 head 重验，不从单前向推实时。保留原特征或专用 head，不触及 Ch25 的世界状态或 Ch26 的执行。
- **采用证据：** [N218 v1 §4 与图 2](https://arxiv.org/html/2401.02957v1#S4)，[§5 表 2、4](https://arxiv.org/html/2401.02957v1#S5.T2)。DeiT-III 的 ADE20K 改善同时伴随 NYUd RMSE 反退，DINOv2 单 block 带/不带位置结果接近；不把 PE 诊断写成所有视觉骨干的唯一因果，也不承诺冻结 backbone 与旧 head 任意组合兼容。
