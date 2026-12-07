# 2024-01-18 Daily：首批十一项独立证据与 Books 写前复核

复核者：本对话主协调者，非报告作者。沿用[真实 01-17 官榜和首批准入](INDEPENDENT_FIRST.md)，对比现有 §3/4 与精确 v1、对应表公式及直接边界。下列三处 Books 为写前许可，不是写入或验收证明。

| 对象 | 已复核的采用边界 |
| --- | --- |
| N78 [E²-LLM](https://arxiv.org/html/2401.06951v1#S5.T4) | g 调密度，t 保首锚改变后段相对位置；Tables 4–6 的尺度消融也改变测试支持，训练窗增大某档可退，PPL 非长问答。有限作者配置留报告，非 position 默认。 |
| N167 [QST](https://arxiv.org/html/2401.07159v1#S4) | Table 1 47.0→24.4 GB、84.4→83.0 同 OPT-2.7B；Table 2 的 70B 不是同一台架行。§3 仍做基础前向、层读出及旁路，区别于冻结却保留主干梯度路径。Ch30 写前条件见下。 |
| N235 [ELLA-V](https://arxiv.org/html/2401.07333v1#S4.T3) | Tables 2/3 两个群体的 WER 分别比较，插入/删除变化与停止代理分开；仅采普通合成条件时序聚合，不采身份、声音复刻、工件或操作。 |
| N423 [Extensible Tokenization](https://arxiv.org/html/2401.07793v1#S4.T3) | Table 3 固定终段评估，32k 行的 online/offline 时间不能略掉预制费用；Table 4 部分 PPL 和证据丢失反侧仍在。Ch22 已把表示宽度、保存原文与消费失败分开。 |
| N460 [Learned Best-Effort](https://arxiv.org/html/2401.07886v1#S4.T3) | 选择档位的 normalized reward 同时含截止与任务质量，不能写成请求通过率。Tables 3/4 同载荷统计在门限 .96 与严格 1.00 时反向；滚动窗口及合成 Poisson 设定不外推线上。 |
| N473 [Cross-dataset duplication](https://arxiv.org/html/2401.07930v1#S4.T2) | 表 I 的训练语料交集、表 II 任务难度控制和表 III 检索 MRR 三份读数；CodeTrans 19.98 比控制 28.61，旧模型因果不能靠同句近重叠认定。Ch66 已有三类证据责任。 |
| N633 [Inferflow](https://arxiv.org/html/2401.08294v1#S4.T5) | Table 5 同 FP16 Falcon-40B、四 V100、batch 1 中 hybrid 的吞吐居中，Decode 和 TP 读数相同；单点不改变轴归属或一般推理 layout 选择。 |
| N640 [RoTBench](https://arxiv.org/html/2401.08326v1#S2.T2) | §2.3 是连续通过三个检查的累计分数，不是上一步成功条件下的概率；普通工具评估和 Medium 反侧只留报告，不管真实授权或执行。 |
| N665 [ExFlow](https://arxiv.org/html/2401.08383v1) | §IV-A 明确在开始共享上下文，后续一次迭代结束共享新 tokens；不是保证已移交所有 cache state 或去掉全部通信。§V 的带宽、设备、局部占优和规模条件不外推。Ch21 写前条件见下。 |
| N747 [MultiPLY](https://arxiv.org/html/2401.08577v1#S5.T2) | Table 1 检索含 oracle 辅助，Table 2 的 41.6 vs 32.1 是模拟任务，不能以观察假设授实机验收。Ch26 已有动作取证和独立观察反馈。 |
| [AlphaGeometry](https://pmc.ncbi.nlm.nih.gov/articles/PMC10794143/) | 正式 01-17，Methods/Fig. 3、Table 1、Fig. 6；人设启发 DD+AR 18/30 是更强对照，14/30 为纯 DD+AR；缩数据与缩搜索分开。只核有限形式几何的辅助构造监督和实际 checker。 |

## 写前许可

- `MODEL-MOE` [Ch21](../../../../../books/part-02-model/21-moe.md#router-选择-expertplacement-决定这次选择能否低成本执行)：邻接过渡已讲层间亲和，不再重写调度。从 ExFlow 仅采用用上下文同轮一致性把返回原 rank 的一次层内交换变成迭代边界同步的分责；保请求 owner、可读条件、容量/同步/布局与逐层派发开销，不臆测 KV 格式、迁移协议和生产速度。兼容不成立时保留现有两段交换。一个段落。
- `AGENT-PLANNING` [Ch79](../../../../../books/part-07-agent/79-planning.md#训练计划生产者也要训练并验证消费者)：邻节已说明独立检查权，当前缺的是用同一套可执行规则从已证依赖向后挑出「证明才需要」的辅助构造，作为提议监督。保真实语义转写、规则覆盖、搜索和合成预算限制；不能直接证自然语言、一般数学或环境正确。放训练小节，局部验证分责不重写。一个段落。
- `TRAIN-LORA` [Ch30](../../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储)：QLoRA 的冻结权重与主干反传不是一对等价事件。把任务梯度留在一个依赖冻结前向特征的窄旁路，省的是部分基础层反传/活化保留而不是原前向；同 OPT GLUE 质量反侧、显存口径和推理保留旁路必须分开。一个段落。

实际成稿后需核三个位置的正文、邻段以及报告 §3/4 的链接与陈述，再作独立 POST。
