# 2025-04-10 Daily：首批独立准入

## 04-10 整日最终签收

复核者：主协调 Codex（非 04-10 日报作者）。复用本页已签的原 26 项、逐项 Books 决定及 Ch44/Ch37 的实际 POST；本次核补件及整日闭环。

- #553：二月原档实际复算 SHA `a37bf1f…`，PDFKit 实得 25 页，旧 C.3 对应完整结果表而非新增 LoRA 对照。核[精确 v2 C.3](https://arxiv.org/html/2408.15313v2#A3.SS3) Tables 6–9：同 LoRA 条件中 IPO/BFPO Alpaca 6.14/7.77、平均 harmlessness 76.10/79.54；selective 的 3.33 和主表及敏感性表的 13.33 不同，排除跨训练胜负解读。通过为当窗重要 arXiv 修订，安全与帮助度仍按两个端点，Ch34 已含代理偏好与评估边界，仅报告。未外推全渠道首次公开或安全保证。
- #537：实读同 SHA `569b6e…` 的十二月旧 PDF 附录 C.2、Tables 9–10，与 [v3 §5](https://arxiv.org/html/2407.09722v3#S5) 对照，旧表已含后来移入正文的 HumanEval 和 Llama 3.1/3.2 实测，不重计论文；代码 README 归属不等于当时固定实现，只有代码保留。#139 实读三月精确模型卡与 v1 §2.3：主方案已有，累计阶段不是等预算机制对照。MILLION、VAPO 核相邻版本方法/实验，未从新作者、致谢或图注变化重收；#664 和 #701 的分桶与输入边界只作说明。
- 其它抽核：#70 未证干预因果，#276 §4 是自建画像和合成环境，#385 §4 的小检索实验与 full-replication 比较未证相同收敛语义，#415 仅范围排除；精确 GKE 回放 SHA `634a61e…` 的 public preview 无可核独立新路由或匹配评价。复用前面 #28/#235/#378 核证；未无差别重读无实质信号条目。
- 来源：核 CS 441/34/296 与 CV 分类证据、同义词/Subjects 投影及提交日与公告日区别、四项实际官方候选原件与 Kimi 双变体 upload 次日边界。Google 月 Blog 与 FAIR 首页均不把不完整档当论文全集，其余外部差额见[来源账与重开条件](SOURCES.md#作者收口可复查终态)；混元停查。抽样不支持宽榜无遗漏断言。

结论：通过。27 项获正式决定，2 项已整合且实际 POST 通过，25 项仅报告。可执行的常规工作已闭合，外部保留项保持隔离，无实验复现或覆盖无遗漏声明。

## 后续批次正式证据

复核者：主线程 Codex（非作者）。按本日 04-09 官榜身份与指定作者发布/版本差额，独立消费现稿 §3–4 和批次依据。正式证据通过以下 17 项；NTP 另签，仍待实际写后及整日。没有对任何材料声称复现。

| 实际原件与有限结论 | 长期处置 |
| --- | --- |
| [#38 Binary PTQ §§3–5](https://arxiv.org/html/2504.05352v1#S3)：RMSNorm 后量化为 INT4 再拆四个布尔平面，FC 内层是双二值运算但表示及重组不是实义 W1A1；权重另付分组与参数。Fig. 3 比 A6000 GEMM 的 INT4/8 CUTLASS，不是推理端到端；按原稿限制可称存储等效 W2A4。 | 仅报告；Ch49 已区分算术位宽、打包与元数据。 |
| [#75 Taxonomy-Aware VLM §§3/6/7](https://arxiv.org/html/2504.05457v1#S3)：共有祖先除预测路径或金标路径给 hP/hR，分别计错误分支和信息不足；附带 iNat21 416 人标的映射比较不证明自由词汇全可映到树。Fig. 5/6 的模型读数依赖数据与映射；指标不是作者发明的新通用评价算法。 | 仅报告；Ch66 的产物标签、映射、局部可赏与人审期限不改。 |
| [#252 EMPO §§3–5/App. B](https://arxiv.org/html/2504.05812v1#S4)：数学与开放问题用不同的聚类监督先验；同题同策略频多数不是答案真值。Appendix B 是无 KL 的自由问答退化反例，不把 KL 写成充分保证；主表是不同 base/instruct 和任务端点，不合并做通用 RL 归因。 | 仅报告；Ch33 的 proxy、KL 与独立行为验收不改。 |
| [ADK 0.1.0](https://pypi.org/pypi/google-adk/0.1.0/json)实读 wheel 明示 04-09 12:38:18.131057Z 的分发上界与[固定 SequentialAgent](https://github.com/google/adk-python/blob/e95bfd25986d093d88e32684488cb41f7f0c2cfd/src/google/adk/agents/sequential_agent.py)：依原序逐子代理转发事件，同 InvocationContext 不等跨主机持久 workflow 权威，也未证并发、恢复 payload 或副作用隔离。 | 仅报告；Ch81 分编排、持久状态和提交，保这份特定版本作为实例。 |
| [Pathways 04-10 早期实档](https://web.archive.org/web/20250410104620id_/https://cloud.google.com/blog/products/compute/whats-new-with-ai-hypercomputer)解包 222,876 B，原宣明确宣示独立 prefill/decode 计算池、经 JetStream 提供；不含控制协议、KV 份额或独立 SLA 度量，训练弹性另是发宣功能。 | 仅报告；Ch55 的资源分工和状态交付不依赖一份供应商宣告。 |
| [#605 LeanKV v1→v2](https://arxiv.org/html/2412.03131v2#S7)：Table 2 是 Llama 14.9%、Qwen 27.0% 对另两个方法 25% 的 FP16 KV 相对空间，不是同空间质量或全机显存；QwQ 任务与 L40/1024 token 的 GPU/CPU 管理延迟另记，不能借用前者证全服务加速。 | 重要实测差额，不重评分；仅报告，Ch45/47 的状态及独立费用不变。 |
| [#692 RoR Bench v1→v2 B.6](https://arxiv.org/html/2504.00509v2#A2.SS6)：v2 明列英译题的出发方向歧义，并实际给两个澄清方式及同一 o1-1217 仍失败的作者样例。不是总体英语配对、记忆因果或模型排序；v1 无此定位段。 | 重要差额不重评分；仅报告，Ch66 已要求主动处理评价指令的替代解释。 |
| [#35 Thanos §§4–5/A/H](https://arxiv.org/html/2504.05346v1#S4)：同时剪除后重算局部权重补偿，不等独立算单权重；128 条 C4 校准序列用于相关方法；选择 PPL 的好列不能擦去 SparseGPT 在部分 unstructured zero-shot 的反向表现。分块和批量求解测量不等稀疏 decode。 | 仅报告；Ch49 保硬件稀疏格式承诺和真实后端另验。 |
| [#65 Refactoring v1 PDF](https://arxiv.org/pdf/2504.05424v1) Abstract、§§3.3–3.6、4.2/Table 5 与[早稿 §§III–IV](https://arxiv.org/html/2308.11785v2)：早稿已有 speculative analysis、WALA/PyDev 和改 decorator 的目标，切勿写「推测类型概念首发」。实质新增为实现中保守判定/回退、19 个 TensorFlow 项目中 326/766 资格及失败条件；缺 call graph、side effect 与动态特性等不可沉默跳过，不把 2.16 平均指标充证明。 | 重要同族扩展，不重评分；仅报告，Ch49 的编译可判定范围不换成 TF 一种做法。 |
| [#159 TAGC §§3–5](https://arxiv.org/html/2504.05638v1#S3)：Index AllReduce 与 sketch 到实际 shard owner 的 Reduce 角色不同；压缩全层比 FSDP 慢的报告与选择性加速并存，10Gb/s 双单卡不是现代 GPU fabric。压缩误差与验证 loss 差异保持，不能以 Lossless Homomorphic Compression 名称当端到端逐值保证。 | 仅报告；Ch39 已区分梯度所有权、网络条件与无损断言。 |
| [#392 V-MAGE App. B/Table 4](https://arxiv.org/html/2504.06148v1#A2)：history 条件是前三截图及配套模型历史语句，不是多三截图单变量或结构化状态。RaceGame 按等级看，Elo 及五名人类对照不能验证视觉失效的根因或真实时间控制。 | 仅报告；Ch66 已要求把上下文交付、观测和动作验收分开。 |
| [#144 FactGuard §§3.3/4.3/5](https://arxiv.org/html/2504.05607v1#S4.SS3)：缺失证据和错误前提为不同负类；144 条三人需共识的人工切片显示误导类质量仍不齐，不替全体标注金标。长 token 条件和单 8B 训练不是独立 agent 消融或拒答通用可靠率。 | 仅报告；Ch66 题目、证据、可答性与评价分责。 |
| [#232 MDK12 §§4/5.4](https://arxiv.org/html/2504.05782v1#S5.SS4)：题型、文本或图形发生受约束变换，judge 过滤只能支持设计目标；表 4/Fig. 8 的配对子集不等全量题或只变记忆因素。 | 仅报告；Ch66 变体语义和数据污染须分别核。 |
| [#300 SVLTA §§3.2–3.3/4.4](https://arxiv.org/html/2504.05925v1#S3.SS2)：位置偏差按全视频、动作组成、实体分开，衡量受控合成时间区间的分布变化；定位 mIoU、shift 和微调分别观察。不能等同真实视频未来状态预测或持续跟踪。 | 仅报告；Ch66 可保留诊断跨度而不增加世界状态机制。 |
| [#388 Adv-RM §5–6](https://arxiv.org/html/2504.06141v1#S5)只复核防御性评价；下游合成 RLOO 使用 gold 代理及三 seed；真实设定在 128 个持出 prompts 上依赖独立 judge，不是外部真人。约三倍作者训练费、共享偏差遗漏的限制成立，不作广泛模型安全断言。 | 仅报告；Ch31 保留独立评测和样本条件，不记录操作性生成/攻防细节。 |
| [#390 Style-Aligned AR §§3.3–5/4.4/6.2](https://arxiv.org/html/2504.06144v1#S4.SS4)：Table 2 的风格一致与目标对象分别比较，组合增强一项不能保证另一项，Fig. 11 正常基底首图风格失败会传入批内其他图。无需重新训练不等特征共享、更多图和采样零费。 | 仅报告；Ch24 已分不同阶段及保留的条件状态。 |
| [#412 SkillFlow §§2.4/3.1–3.2/6](https://arxiv.org/html/2504.06188v1#S2.SS4)：一次取得/执行本地代码与重复远端委派是不同成本路径，仅看有界模拟成本域和日历原型；查找增多、版本／来源与权限审批都未计成等价服务。 | 仅报告；Ch78/81 的能力审核与作用提交独立，不因解析成功批准未知来源。 |

另核 [#378 Leanabell v1 §§3–5](https://arxiv.org/html/2504.06122v1#S4)：导入 Lean 认知轨迹后再做 RL 的累积 checkpoint 并非等数据与总预算的该模块隔离对照；论文 §5 明列后续 RL 减弱习得策略的反侧，但没有材料将此现象在该链路推广或区分原始 SFT 数据分布/抽样预算。将排除限定为无足够新可迁移的该因果结论，不视作证明形式验证或所有 RL 后反思无效。

## NTP 正式证据与 Ch37 窄写前复核

复核者：主线程 Codex（非作者）。仅通过本条正式证据、[完整拟文](BOOKS_PRE_NTP.md)及唯一位置，不作为整日或实际写后。核目标 SHA-256 `a8c68bb8ed9af5abeec5193da301012dacfd31e986ceee37e7c7c2e75afb725f`，前肩是 Scale-up 同步尾、后肩是 Optical Interconnect 的物理控制；没有找到本章其他同一机制，当前无已知窄写权冲突。只准所提交完整一段及标注，不改 Ch35/36、算法索引或两肩；落盘后须非作者复核实际 diff。

[exact v1 §3.1、§4.1/Fig. 5、§5.1、§6.1/6.4](https://arxiv.org/html/2504.06095v1#S3.SS1)先定义 `N1>N2`，同号 rank 不能直接相加。健康组内先在高速域内把梯度转为低 TP 副本的 contiguous 同步布局，ready hook 之后才进 DP bucket；最后再恢复计算分片，包含实际额外通信与 barrier 约束。不要补原文 offload 印式的索引。原型仅两台 8×80GB DGX-A100、两 DP 副本、无 PP（单 stage），作者跟踪部分 pre-sync 叠在最后反传、post-sync 在末 bucket 的归约附近，不能保证全遮蔽。不同故障概率/burst/扩散、降本地 batch、保目标 mini-batch 时等待或备份、动态功率是不同条件；32K B200 仍是模拟，不能从图推相同 global batch 的实训收敛。拟稿将样本权重写为待验约束而非已有实现，足以保留缺口和整组摘除/均匀 TP 路径，不按局部省卡推 SLO。

## NTP 实际写后复核

复核者：主线程 Codex（非作者）；**通过**。实际 Ch37 [`TRAIN-TENSOR-PARALLEL` 同步尾部](../../../../../books/part-04-training-system/37-tensor-parallel.md#扩大-scale-up-domain-会放大同步尾部)第 239 行的唯一 `SF-2025-ARXIV-2504-06095` 段与获准的拟文逐字一致。独立读旧段及 Optical Interconnect 后肩实际正文；两处不变。当前 SHA-256 `e13c15e4440c955538cce75bd73f42623cd4ada2c9615a73715399eee82e6296`，在内存删除这一段及后随空行，余文精确复得写前 `a8c68bb8ed9af5abeec5193da301012dacfd31e986ceee37e7c7c2e75afb725f`。实际写入保逻辑切片、通信时相、同步尾和整组回退，未把原型与仿真混作全规模实训；释放此处窄写权，不签整日。

复核者：主协调 Codex（本日报非作者）。读取本日窗口北京 2025-04-09，核原件和主题约束，不签正文证据、Books 或整日。

## 原榜与正式入口

独立解析作者留存的 [2025-04-09 官方 CS 回放](https://web.archive.org/web/20250409103640id_/https://arxiv.org/list/cs/new)原始字节，复得 SHA-256 `236b3767775047c7578254960daa88a7c12303c9502e9558472164af368714d0` 和 Wednesday, 9 April 2025 页头；定点提取以下编号对应完整摘要并打开各正式 v1。v1 提交字段不是公告日期；此处不据后增版本覆盖历史证据。New/Cross 题名命中的数量只供定位，不当全榜审阅进度。

| 榜位 | 独立准入与必要范围 |
| --- | --- |
| #62 [Reasoning Models Know When They're Right v1](https://arxiv.org/abs/2504.05419v1) | **2+2+2=6，标准。** 从固定中间状态中探测正确性的相关读数，到用阈值提前终止，是两个干预；核阈值是否用独立数据、停点改变的错误和实际计算预算。摘要的 token 折减不是因果或生产保证。 |
| #138 [DEL v1](https://arxiv.org/abs/2504.05598v1) | **2+2+2=6，标准。** 让退出层和 proposal 长度随当前上下文调整，需同 target 及相同采样条件下和静态二者比较，区分接受率、额外估算与端到端费用；不从后来的 v2 补。 |
| #178 [Suitability of RFT to Visual Tasks v1](https://arxiv.org/abs/2504.05682v1) | **2+2+2=6，标准，具名反侧定点。** 鼓励更长/更多推理与视觉任务难度存在不同方向，须拆 reward、额外预算与切片，不拿表层长度作模型内部思考证据。 |
| #209 [DDT v1](https://arxiv.org/abs/2504.05741v1) | **2+2+2=6，标准。** 条件 encoder 与 velocity decoder 分工为相邻去噪步共享条件创造条件；分清训练收敛、共享策略及质量/推理开销。在 04-09 提交的 v2 不是同日公开的依据。 |
| #286 [HybriMoE v1](https://arxiv.org/abs/2504.05897v1) | **2+2+2=6，标准。** 动态分配与预取、保留是不同时间尺度，分别核 CPU/PCIe/GPU 约束、受测时延和反侧；“Accepted by DAC 25”不是同核心已公开原稿的日期。 |
| #438 [Hogwild! Inference v1](https://arxiv.org/abs/2504.06261v1) | **2+2+3=7，深入。** 同次任务的 worker 部分进度进入并发更新读视图，不是独立请求命中相同 prompt；核使用的 RoPE/位置语义、可见依赖、总 GPU 与 token 费用、关共享或序列退化。v1 自称 work in progress，不能引用 v4 的模型条件或结果。 |

## 官方事件与代表排除

- [Google A2A 当日官文](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/) 日期级 04-09，明确 Agent Card、远端 task lifecycle、artifact 与消息，比单机同步工具接口多出长运行状态和拓扑边界。**3+2+2=7，深入**；核首发树支持的查询/订阅与终态，明确 spec 约束不是重复调度、实际动作权限或全生命周期保证，不引后版字段。此家族也覆盖真实触发的 SRC-A2A。
- [Google Ironwood 首发](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/ironwood-tpu-age-of-inference/) 与 [同期 Cloud Next 总览](https://cloud.google.com/blog/topics/google-cloud-next/welcome-to-google-cloud-next25?hl=en) 的 April 9 事件一致；文章 04-23 更新标记明确。**2+2+1=5，标准，规格差额只定点**。支持面向推理的数据流、驻留和互联设计方向，不把后版的峰值、对外供货日、或每请求性能写成首发事实。
- **#28 ECG-DiaNet** 完整题摘为专科临床预测；组合输入与特定 AUROC 未改变当前模型系统主线，范围排除，不评分。**#235 Spatial Reasoning Survey** 是项目主线内但仅光学/点云/混合路线汇总与挑战，未有可核的新机制或反证，贡献排除而不是关掉空间推理。**#378** 完整摘要不能隔离新增行为数据与整体继续训练效果，也不能现在排除；按作者记录定点查看真正对照。

以上只签八项准入、两项代表排除。放过 #378 的正文判断及剩余覆盖，不改任何日期、作者稿或 Books。

## 首批八项正式证据与一处 Books 写前复核

主线程 Codex，未撰写本日报。只核北京 2025-04-09 的[首批正式证据](EVIDENCE.md)，其他新增候选、来源覆盖和日级结论未签。六项逐读相应精确 v1 的关键原文，不由同日准入当证据：

- [#62 probe 停点](https://arxiv.org/html/2504.05419v1#S5.SS2)：Fig. 5 用已经生成的轨迹作截断回放，分阈值变化与按第几块固定停止，MATH 10K 总上限；没有线上触发速度或消除实际推理成本的证明。AIME 的可判别／校准不是同一量；Ch44 已写 request-local stop sensor 不取得最终判定权，支持已有覆盖。
- [#138 DEL](https://arxiv.org/html/2504.05598v1#S4)：Eq. 1 把层加载近似成 `d*ell+L`，期望新 token 用同一估计接受率的几何和，不物理等价于每 token 真实墙钟。Fig. 3 的两种单轴对照和 §5 的 batch=1、最多 512 支持局部联合选择，验证不因草稿提前停而省略；与 Ch48 现有深度、proposal 及 commit 边界一致，支持仅报告。
- [#178 Visual RFT](https://arxiv.org/html/2504.05682v1#S4.SS3)：Table 1 `<think>` 是监督/输出条件，Fig. 2 的长度项才是不同奖励，FGVC 与 SAT 反向。300 次训练 step 不保证等回合、token 或算力；不要从策略语义读出内部推理质量。支持仅报告。
- [#209 DDT](https://arxiv.org/html/2504.05741v1#S5.SS4)：Fig. 5 的 encoder 自条件相似不代 Fig. 6 的刷新实验，复用的是条件，velocity decoder 仍为当步运行。存在少量质量下落，布局及短步日程不能继承该工作点。支持仅报告。
- [#286 HybriMoE](https://arxiv.org/html/2504.05897v1#S6.SS3)：Table III 的 prefill 单调度、单预取、全开是并列消融，不乘取端到端收益；RTX A6000/CPU 抽象不改变原 router，也不证明实际 copy 总被遮蔽。Ch56 已分搬运、计算、预算，支持仅报告。
- [#438 Hogwild!](https://arxiv.org/html/2504.06261v1#S3)：§3.1–3.2 的每 worker 视图和 RoPE 平移只重排或旋转旧位置 Key，不能恢复串行重算；每层临时物化费用还在。Interleaved 是按完成的步骤可见而非全 worker barrier；Combined 也读未完成进展。§4/App. B 的模型为 QwQ-32B，LIMO 512 个项与合成不是同集；合成正文的 3/5 表述冲突，不采该样本规模。观测是有限 token/forward 预算，不签相同分布、确定性、通用协作收益或全资源净加速。此项见下方 PRE。
- **A2A**：独立重取[首发树的原 schema](https://raw.githubusercontent.com/a2aproject/A2A/69a24017d4963b738f426359b69e80c5f5ea9c7d/specification/json/a2a.json) HTTP 200、47,074 bytes、SHA-256 `6ae6eb5ee5d5c6e55d39ba6ab2b47588960f1a5f07f289897fd7caaf32240d52`。`TaskSendParams`/`Task` 的 `id`、`sessionId`，`TaskState` 含 `input-required/completed/canceled/failed/unknown`，两个更新 event 字段分开存在。`final` 是状态更新事件字段，不承担本地验收；身份、超时、通知可靠性、恰好一次未证。Ch83 已明确任务与产物、本地验收与远端完成分开，支持已有覆盖，不用首版字段覆盖现章 1.0。
- **Ironwood**：独立重取[旧官文实际归档](https://web.archive.org/web/20250410130429id_/https://blog.google/products/google-cloud/ironwood-tpu-age-of-inference/) HTTP 200、gzip 解包 383,096 B、SHA-256 `da74e76dd791342854f9fa1da1c909ca141f2078bb38490b83d66d8a9c8a2790`，包含 04-09 12Z 原字段和逐芯片 192GB、7.2 TB/s、ICI 与 256/9,216 芯片范围。只报道发布配置，不能以现页更新、宣称倍率或峰值替代真实服务 SLO，支持仅报告。

**Hogwild! Ch44 写前通过，精确限一段。** 独立读了目标及上下文，当前 SHA-256 `6c63511fe3d7a2ffab2900c5659251c701646dc626685a71343e6fddfd0ebd02`，只许可 [BOOKS_PRE](BOOKS_PRE.md) 的完整拟段，**但在写入前将第一句逐字改为**“若同一任务允许多个推理分支协作，它们可以共读原前缀、各自追加生成状态；只有明确发布并进入另一分支的可见历史后，状态才影响对方。”其余拟段、标记、两肩原样。这样不让不同分支误写同一主历史；把改变条件分布的 decode 机制归 Ch44，不改 Ch43 Prefill 已知输入或 Ch45 普通 KV 复用不变量。目标冲突再停；作者落盘后必须再次读取实际段及两肩，才可标 Books 整合。

## Hogwild! 实际写后复核

**通过。** 主线程 Codex（非作者）回读 [Ch44 实际第 186 行](../../../../../books/part-05-inference-system/44-decode.md#L186)的单段及两肩。首句为写前指定版本；实际标记 `SF-2025-ARXIV-2504-06261` 唯一。现稿 SHA-256 `fda37f4c598f83c09b9bd5645ac71232c2669481782f8428ada44eec49e21ac2`，仅反除新增段和一空行即恢复写前 SHA，单一历史 owner 与下文“持续输入”未改。v1 §3–5 复核的可见性、读到的位置与内容状态不同、非串行 exactness、有限反侧及全费用保留，未授墙钟 SLO 或跨请求读取。`git diff --check` 通过。可以投影为已整合并释放此窄位；此回执不替代其余候选证据或整日报告验收。
