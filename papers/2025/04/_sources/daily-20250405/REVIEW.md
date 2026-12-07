# 04-05 Daily：首批证据及 Books 处置

作者审阅。[首批准入](INDEPENDENT.md#首批准入校准通过)与[四项正式证据和处置](INDEPENDENT.md#首批四项正式证据与一处窄写前)均已通过本批独立复核；ZClip [实际 POST](INDEPENDENT.md#zclip-实际写后通过)已通过。原件均取当窗 exact v1，未运行代码或复现实验。

## PIM-LLM：标准，历史对照

[v1 §§II–III/Fig. 3](https://arxiv.org/html/2504.01994v1#S3)把低位投影权重驻留在 RRAM crossbar，激活输入经 DAC、结果经 ADC，回到 LPDDR；数字阵列消费较高精度的 attention MatMul。二值/三值权重不是所有 activation、attention 或非线性都一位。§IV 的数字基线为 45nm 综合、32×32 INT8 MAC、100MHz、8MB SRAM；PIM 是 MNSIM 2.0、256×256 RRAM 与 8 位 ADC 的建模。两边是综合/模拟组合，不是芯片实测或对商用 GPU 的可比吞吐；同精度下的任务质量、并发、p99 SLO 未披露或不适用。

§IV-A/B、Figs. 5–6：OPT-6.7B 的相对 TPU-LLM 模型速率在 128→4096 上下文从 79.2× 变为 5.71×；4096 时数字阵列占该混合原型估计延迟的 97% 以上，128 时 OPT-6.7B 的通信占 36.3%。§IV-C 的小模型短输入有数字 TPU 每能量占优的反侧；电池数是换算而非设备测试。比较应含 ADC/DAC、片外访存、跨阵列传输和任务质量，不把子阵列的低占比批准端到端可忽略。Ch54 §Physical Layout 与 Accessor View 可以分离已把设备/消费者与格式转换、质量和系统费用分验；此 RRAM 参数化点保留日报，不扩书。

## MegaScale-Infer：深入，已有覆盖

[精确 v1 PDF](https://arxiv.org/pdf/2504.02263v1) §§3–4/Figs. 3–4：现有 PD 基础上只研究 decode；Attention 节点持本地 KV 和 Attention 投影，Expert 节点持对应专家权重，各端可选不同 TP。每个 MoE 层内 A→E 发送路由激活、E→A 回传结果，靠其他 microbatch 交错，不消除同一批的因果依赖。式 (1)–(3) 用近似平衡的 `Ta≈Te`，并要求 `Tc<Tf`、`m·Tf≥2(Tf+Tc)`；`Tf=max(Ta,Te)`，共用网络时间假设。这是模型的重叠条件，不是任意路由/链路保证。§5/Figs. 6–7：发送控制 kernel 要先见流中输入就绪，CPU Core Sender/Receiver 仍发起/轮询完成，数据走 GPUDirect/RDMA、接收缓冲预注册；某布局可另 copy，不把少 CPU 拷贝写成没有 CPU 或同步。双向 ACK 排队和流量偏斜已实见，不能仅凭链路峰值批准。

§7.1–7.4：同构架为每节点 8×80GB Ampere、8×200Gbps IB，权重、activation、KV 均 BF16，生产回放中位输入/输出 571/159，TPOT 目标 150ms。Fig. 8 的 Scaled-MoE 相对 TensorRT-LLM 是 per-GPU decode 1.90×，比较含放置、基线 kernel/多节点差异，未隔离单一调度因果或证明 TTFT/p99。Fig. 12 固定微批大小而改变微批数，总在途请求随之变；Fig. 13 的 DBRX（m=3）在 Attention DP 约 8 后继续加副本反使专家成瓶颈、服务延迟升和 per-GPU 吞吐降。Fig. 9 异构 H20 Attention+L40S experts 用归一化购置价格作分母，不是同资源排名或 TCO。保双向网络、缓冲和副本费用。现 [Ch55 A/F 条件切分](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#从-pd-到-pdaf分离是条件化切分不是单向演进)已明确这不是 PD 单向演进、已有两池不同工作粒度、跨池激活通信、归并与小批量/链路反侧；[Ch56 稀疏专家章节](../../../../../books/part-05-inference-system/56-inference-scheduling.md#稀疏模型请求队列背后的-expert-working-set)负责运行时副本。保 early working point，不再写第二个 A/F 拓扑说明。

## ViLaMP：标准，历史对照

[v1 §§4.1–4.3](https://arxiv.org/html/2504.02438v1#S4)：CLIP 先算 query 相关性，候选依此排序，和已选帧过相似则跳过；不是简单最大化一个相减分数，也不是按物理时间间距硬筛。非关键帧不会整帧扔掉，patch 与配对关键帧比较，结合 query 相关性做加权汇聚为一 token；关键帧和汇聚帧分投影，按原时序拼给 LM。训练、全帧编码、检索/打分及连接器均计费。“mixed precision”在这里是粒度，不是数值量化。

§5/Table 2 给帧选择/非关键帧汇聚对照，10K 帧是 §5.3/Fig. 2 的作者 VideoNIAH 单 A100 可运行点，不等真实任意长视频、时间定位能力或实时 SLO。附 B.1/Table 3，8,192 帧相对 VideoChat-Flash：45,819 vs 92,034 MB、3,374 vs 2,730 ms TTFT；此表不是同模型单变量速度对照，跨表不配精度、并发或同设备容量。Ch23 现有查询相关分配、低相关时间锚及保留原证据的原则已在 Long Video 表示部分解释；只留每帧一 token 与高粒度关键帧的具体历史权衡。

## ZClip：标准，加读受影响算法时钟；Ch28 窄 PRE

[v1 §§2.3–4/Algorithm 1](https://arxiv.org/html/2504.02507v1#S2.SS3)：按 Algorithm 1，先暖启初始化范数均值/方差；用截至上步的统计读本步 raw norm 的单侧 z 分数，再决定本步是否等比例裁剪，异常越大时默认 reciprocal 修正后的范数越靠近历史均值；最后以实际修正后的范数更新 EMA。与 §2.3.1 式 (4)–(6) 的“用现步 raw norm 更新再打分”字面次序不同；不捏造成已核实现。式 (10) 和算法均用裁剪后读数回馈，既不吞全部异常值，也不是永久冻结统计。梯度异常阈值不是更新幅度上界，也不是显著性证书；分布漂移、暖启和长期偏大仍须分开处理。

§3/FSDP 4×8 H100、1B 16 层 LLaMA、50B SmolLM 样本、2048 长度与混合 BF16。Table 3 同 1e−3 的 spike count：固定 `c=1.0` 为 6，AutoClip 与 ZClip 均为 0；ZClip 的 test loss 2.18 vs 2.20，不从单配置声称独占消除尖峰。Table 2/ Fig. 5，5e−3 两者仍发散；7e−4 的 WinoGrande 54.14→52.72 反退；Fig. 4 的 18.6B token 差同时改变最高 LR，不能当单独换 clip 的节省或墙钟。保固定阈、保守 schedule、异常原因定位和可验恢复点；统计、范数归约、调参与独立任务回归都计费。

**PRE（已通过并获用户授权）**：`TRAIN-PRETRAINING` [Ch28 §Gradient Clipping 的正确边界与顺序](../../../../../books/part-04-training-system/28-pretraining.md#gradient-clipping-的正确边界与顺序)，现有“长期高频触发，应降低到根因诊断”之后、现有低范数 embedding 根因例之前。原章说明 unscale→norm→clip 与持续触发/根因；后文按当步 raw norm 调 EMA 再变坐标。只加一段“旧统计检测→径向压缩→修正值更新”这一反馈时钟反侧，不另造训练配方。原拟文：

> 固定范数阈值简单且易回退；若正常范数随阶段漂移，也可先用已经积累的范数统计判断本步是否异常，再等比例缩放当前梯度，并只在判断之后用修正后的范数更新统计。[ZClip 的受限对照](https://arxiv.org/html/2504.02507v1#S2.SS3)在伪码中把检测和写回分开，避免把尖峰原样抬高下一步阈值；异常样本不等完全跳过统计更新。这仍依赖可比的归约域、暖启和漂移速度，不证明当前异常一定有害或 Adam 的参数步长被同幅限制。作者 1B 对照中 AutoClip 也达到零观测尖峰，最高学习率档 ZClip 与固定阈值仍发散；范数统计、阈值校准和完整训练验证都计费。持续触发或恢复身份不可信时，保原固定裁剪、保守学习率和可验 checkpoint，转入根因诊断。

**实际写入已 POST**：仅在批准的位置增加一段，落盘时为 Ch28 第 1734 行，正文标记 `SF-2025-ARXIV-2504-02507`。作者回读前一段固定裁剪/根因诊断、后一段 embedding 根因及第 1742 行的原当步 raw norm/EMA 路径，并比较写前后差异；原有其它变更（含 CCE）和索引条目一致。非作者已按实际正文、邻接与 marker [独立签署](INDEPENDENT.md#zclip-实际写后通过)。
