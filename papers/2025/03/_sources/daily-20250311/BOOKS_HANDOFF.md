# 2025-03-11 Daily：Books 对比与独立 PRE 请求

作者判断，不是独立意见。Beyond RAG 已按批准落盘，见[实稿复核边界](#实稿复核边界)；本记录不签 POST 或整日，也不把知识已有覆盖当候选排除理由。

| 候选与唯一 owner | 现文与实际差额 | 作者判断 |
| --- | --- | --- |
| Beyond RAG，`INFER-KV-CACHE` [Ch45 稀疏 KV 派生状态](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#稀疏-kv-保留的是派生状态不只是被抽样的-token) | 写前已有派生 KV、读出、血缘、原文回退及后部 query-aware 选择。[Ch22](../../../../../books/part-02-model/22-long-context.md) 已把语料依赖与单点查找分开，[Ch76](../../../../../books/part-07-agent/76-rag.md) 已讲集合覆盖，不重讲。新增是实际请求到达前，固定任务说明能否确定一份可复用状态，以及何时摊销。 | 唯一整合已写，待独立 POST。不采普适的检索/压缩胜负和净费用结论。 |
| Capacity-Aware Inference，`MODEL-MOE` [Ch21](../../../../../books/part-02-model/21-moe.md) 容量示例 `E=4,k=2` 及其 dispatch/combination 邻接 | 现文已明示有空位不等同计算、drop 删除 expert 贡献、reroute 改 expert 函数、dropless 承担热 rank，及 padding 的不同含义。本文增加实现择优及有限量化，未改变这套发布逻辑。 | 已有覆盖；不为小端到层级倍率增加段落。 |
| SpecServe，`INFER-SPECULATIVE-DECODING` [Ch48 Accepted Progress](../../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本) 及「预算选择还包含两个互相耦合的问题」段 | 现文直接分开 depth 与 verification-size，其后另写 per-request control 与 batch barrier，target 提交权始终不变。本案额外实现是以预测器施加两轴控制与步级 TPOT；Table 2 有反侧，原件没有钉死任意移除时的连续依赖及校正。 | 仅报告这套窄实现；两轴设计已覆盖，不能把剩下部分写成部署配方。 |
| LING，`TRAIN-DISTRIBUTED-TRAINING` [Ch36 跨地域异构训练](../../../../../books/part-04-training-system/36-distributed-training.md#跨地域异构训练要同时平衡-work-与-update-meaning) | 现文明确 local work 与 global update weight/目标共同版本化。[Ch35](../../../../../books/part-04-training-system/35-checkpoint.md)承担持久 commit 与恢复。案例的时钟式聚合与 Listing/CRC/分散 writers 提供分阶段例证，未改变二者通用契约。 | 仅报告；不把多个子环节合成为等质量省费或完整恢复。 |
| Multi-Sample Speculative Decoding，`INFER-SPECULATIVE-DECODING` [Ch48 并行草稿依赖](../../../../../books/part-05-inference-system/48-speculative-decoding.md#并行草稿的条件依赖与训练目标) | 现文已有 proposal 和 commit 分责、target 自采再匹配，以及同模型旧窗口不能继承新 proposal law。换成同请求其他轨迹是新候选来源，尚无匹配样本数的全流程成本或联合采样验证。 | 仅报告候选来源，不增平行节。 |
| OpenAI CoT monitoring，`PLATFORM-SECURITY` [Ch72 CoT Monitor](../../../../../books/part-06-ai-infrastructure/72-security.md#cot-monitor-是-policy-bound-sensor不是-authority) | 现文把可观测、忠实与可控性分离，直接把告警变成训练目标会改变信号，动作和实际结果仍是独立证据。两组当年实验是限定佐证；不归 Ch31 再写一份。 | 已有覆盖；不倒填详细稿。 |
| Dilu，`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) GPU 共享段，Ch56 只作相邻路由边界 | Ch63 区分 MPS、MIG、隔离与干扰，Ch56 有未来容量与快/慢节奏。不重复写。Dilu 的差量是用当下软件份额暂接突发，再补服务副本；现有共置和大规模模拟不能签强隔离及 tail。 | 仅报告这一实现；没有第二项 PRE。 |
| HoH，`AGENT-RAG` [Ch76 时效接纳](../../../../../books/part-07-agent/76-rag.md#temporal-retrieval-要在-admission-前验证事实有效期) | 现文分别验旧资料被取回、metadata 有效性及 reader 是否实际改变权重，并有配对与误用反例。 | 已有覆盖；维基样例不产生另一个读口。 |
| Proximity，`AGENT-RAG` [Ch76 Passage Cache](../../../../../books/part-07-agent/76-rag.md#passage-cache-与-answer-cache-需要不同复用资格) | 现文明示近邻阈值不拥有证据充分资格，身份绑定、退回全库和答案缓存不同。Proximity 复用整个旧检索集是这合同的窄实例。 | 已有覆盖；合成流量/检索单项性能不另写。 |
| Ext2Gen，`AGENT-RAG` [Ch76](../../../../../books/part-07-agent/76-rag.md) 支撑跨度与充分性 | 可用自己生成的支持句帮助审计，不能自签。原文造对导致抽取 precision/recall 不同，仍没有独立支持门，也没有隔离训练与线上全部费用。 | 仅报告；不抄造对配方或多加训练章。 |
| RAG Spurious Features，`AGENT-RAG` [Ch76](../../../../../books/part-07-agent/76-rag.md) 的固定 evidence/query 与 reader 测量 | 合成成对对照与正负翻转有诊断价值，但并未证实实际事实完整保持或给生产故障率；现文已要求固定准入身份、分开选择和使用，时间受控比较另有成文。 | 仅报告；不把一项 RR 当新全量指标。 |
| COMET 开源，`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#moe-多维并行必须共享一份-token-dispatch-contract) | 实稿已有按消费依赖选切分轴、过细损失和只证前向。窗内是代码开放，不是新的并行机制。 | 已有覆盖；原日不重开，未复现实例。 |
| Sentence-level Reward，`TRAIN-RLHF` [Ch31](../../../../../books/part-04-training-system/31-rlhf.md) 的 credit assignment 与「过程判分的粒度也应与策略实际消费的 reward 粒度分开」 | 现文已区分评分和消费的粒度；同一 RM 的句边界与整答比较是具体训练实例，没有新的句级监督真值。 | 仅报告受限实现，不把句子等同步骤或按更快奖励曲线改默认策略。 |
| Lightweight Diffusion Decoders，`MULTIMODAL-REPRESENTATION` [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)「生成器已经训练好时」段 | 已写冻结 VAE encoder、保持 latent 坐标、重训小 decoder，分别验重建、时序、最终生成及费用。不重述 Ch24 的生成机制。 | 已有覆盖；受限质量反侧和 Table 3 冲突只进日报。 |
| Rewarding Curse，`MODEL-SAMPLING` [Ch20](../../../../../books/part-02-model/20-sampling.md) 的 Coverage/Selection 与「候选频率也可先成为 reward 排序的支持门」 | 已给候选覆盖增长而选择可退、频率不是真值、原多数/可信 verifier 的回退。OCTS 具体的频率加总与扩树只是受测实现；诊断依赖正确答案分层，不是新基础契约。 | 已有覆盖；不在 Ch31 重复搜时评价，也不照抄 OCTS。 |
| UnifiedReward，`TRAIN-RLHF` [Ch31](../../../../../books/part-04-training-system/31-rlhf.md) 的异质偏好与奖励强度 | 现文已分可排序、强度与人群/任务配置。混合训练接入造对是窄实例，数据不平衡，局部对照不能证明共享尺度或通用独立阈值。 | 仅报告；不在 Ch34 另写同一个数据生产机制。 |

## 唯一 PRE 请求：Ch45 的任务条件化离线状态

**写前锚点与原拟文：** [Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#稀疏-kv-保留的是派生状态不只是被抽样的-token) 的「高风险证据或兼容性不足时，FullKV / 重新 Prefill 仍是正确基线。」之后，「#### 摘要文本不一定是派生 KV 的充分恢复材料」之前。后节已对比已知 query 的单次读取与未知 query 的历史保留；拟文只增加已知任务描述时构造可跨请求复用的状态，并单独算构建费。不复述 lineage，不在 Ch22 或 Ch76 开第二处。

> 压缩时已知什么，决定这份 KV 能复用给谁。按具体 query 选择保留项，要等这条请求到达；若语料快照稳定、已知任务类型但不知道具体 query，则可以先用任务描述与可选的少量示例逐块压缩语料，每块结合先前保留的 KV 和新读入的内容做选择，让同一任务的新 query 复用构建结果。[Beyond RAG 的受限对照](https://arxiv.org/html/2503.04973v1#S4.SS2)中，ZS/FS 不看当前请求，FS+Q 则在压缩时使用当前 query，不能算作同一份离线缓存。比较时应按单点查找和分散证据组合分别验收，并把在线首 token 时间与离线构建、驻留和更新的摊销分开；论文里的 Full Context 对照在输入超窗时会截掉中段，不能当作完整读取的上界。语料或任务变了就重新核验覆盖；单点证据的检索已达标、需要精确回引原文，或复用次数不足以摊销构建时，仍保留检索或原文回读，不把任务条件化压缩当作通用替代。

上段为写前拟文。[独立 PRE](./INDEPENDENT.md#beyond-rag-独立证据及写前复核)通过差额，用户批准按同一边界拆为两段。DeFT v4 对照 `INFER-SPECULATIVE-DECODING` Ch48 的计时成本与树验证邻接：没有 v3 数字或同名正文待修，纠错留日报，不重排既有稿。

## 实稿复核边界

只验 [Ch45 实际两段](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#稀疏-kv-保留的是派生状态不只是被抽样的-token) 及两侧原文；起句「压缩时已知什么」，下一节仍为「摘要文本不一定是派生 KV 的充分恢复材料」。第一段区分固定语料、任务和配置的离线 ZS/FS 与按当前 query 构建的 FS+Q；第二段区分 [实验 Fig. 12 TTFT](https://arxiv.org/html/2503.04973v1#S8)、离线构建/驻留/更新和生产 SLO，保 LongBench v2 超窗截断及检索/原文回退。作者未改两侧或 Ch45 其他 hunks。请由非作者定点 POST；本节不作验收签字。
