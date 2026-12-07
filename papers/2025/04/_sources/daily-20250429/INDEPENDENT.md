# 2025-04-29 首批独立准入

复核者：主会话 Codex，本日非作者。窗口只为北京时间 04-28。[实际原榜](https://web.archive.org/web/20250428050542id_/https://arxiv.org/list/cs/new)的本机原响应复算 SHA-256 `d6a7eae671245e307c2bd1afd8772774e11854627907d01c88e2bedf8653051f`，三组各 357/39/252。按 New 实际位置读取下列完整题摘，精确链接与原榜 ID 同一。六项均准入，仍待正式证据、Books 判断及整日复核；不为重复覆盖重写书。

| 具名精确版本 | 独立准入及必须核实的边界 |
| --- | --- |
| #47 [Token Sequence Compression](https://arxiv.org/abs/2504.17892v1) | **2+2+2=6，标准。** 聚类聚合与注意力删 token 属不同操作，须核插点、分辨率、同实际保留率和定位类反退；聚类收益不可替端到端时延。 |
| #99 [Streaming, Fast and Slow](https://arxiv.org/html/2504.17999v1) | **2+2+2=6，标准。** 可用的窄问题在用户消费节拍与服务供给如何分账。[用户实验](https://arxiv.org/html/2504.17999v1#S4)用提前生成文本和模拟 streaming 界面；不得称其测到 GPU 暂停、后台容量释放或生产净省算力。把计算估算的前提与读者偏好分开。 |
| #176 [EcoServe](https://arxiv.org/html/2504.18154v1#S3.SS2) | **3+2+2=7，深入。** 本实例周期性先后运行 P/D，在多实例间错峰保证接入机会，不把同请求 KV 跨 P/D worker 搬运当本路径。保 TTFT/TPOT、错峰错失的等待以及普通以太网和模型的实测边界；[Ch55 已有同源段](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#L540)，作者先比差，不因高分重复整合。 |
| #223 [Efficient Single-Pass Training](https://arxiv.org/abs/2504.18246v1) | **3+2+2=7，深入。** 复制 response 并定制遮罩，解决当前目标有 reasoning token、未来轮输入删掉它们，两种可见性共存。核 [v1 PDF](https://arxiv.org/pdf/2504.18246v1)、经上一轮隐藏表示间接泄漏的可能、位置坐标、训练目标归一与实际成本；不能直接声称任意实现与多次训练逐 bit 等价。官方 v1 的 Friday 提交字段不是 Monday 公告时钟。 |
| #300 [BitNet v2](https://arxiv.org/abs/2504.18415v1) | **3+2+2=7，深入。** 原生 1-bit 权重并未解决激活 outlier；以在线 Hadamard 后做原生低位激活训练。核 8-bit 参照、4-bit 下质量退步、旋转与匹配 kernel/硬件代价；计算量估算不能代生产吞吐。官方旧 v1 提交与真实周一原榜分开。 |
| #324 [FAST](https://arxiv.org/abs/2504.18458v1) | **2+2+2=6，标准。** 以问题难度调 reward/KL 而非统一长度 cap；须核相同底座、奖励与 KL 各自消融、不同难度和生成预算。更短输出与难题能力提升均需对照，不能由代理难度推通用效度。 |

代表排除：#24 [EduBot](https://arxiv.org/abs/2504.17824v1)的 20 个场景是递归提示驱动的真实应用，题摘没有隔离新执行控制或独立故障验证机制，不为工程案例重复入选，不推广为教育 Agent 无价值。未独立回读 #84 全文，也未独立定案其它作品、Replacement 或 Kimi PDF 差分；无需用本回执替代这些工作。不改主稿、Books、State 或 Git。
