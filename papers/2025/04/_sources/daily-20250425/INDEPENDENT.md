# 2025-04-25 独立复核

## Dirac 首批五项准入与两项重要修订

复核者：本日非作者 Codex。限 [发现账](DISCOVERY.md#首批等独立校准)、[来源账](SOURCES.md) 对应证据和 [日报 §3](../../25/README.md#3-候选与判断) 中的首批五项与两项拟收修订。**五项准入通过，维持原分；两项重要修订可进入定点深入，不重复评分。** 此处不签正式证据、整日覆盖、代表排除、#662 MoE Parallel Folding 或其他待核线索，也不签 Books 决定、PRE、POST。

北京时间 04-24 为 UTC `[04-23 16:00, 04-24 16:00)`。独立解析两份保存的官方 CS 页面 [02:34:10Z](https://web.archive.org/web/20250424023410id_/https://arxiv.org/list/cs/new) 和 [05:35:43Z](https://web.archive.org/web/20250424053543id_/https://arxiv.org/list/cs/new)：均 2,121,893 B，SHA-256 `df4251378a0142fc780361f5ecc0f7e1390650725a1075b336b63b13bf8d269c`，页头 Thursday, 24 April 2025；重数 New 388 / Cross 52 / Replacement 272，共 712 个不同 ID。实读下列具名行与精确 v1 / v2–v3 页面。两条 Replacement 的官方版本史均显示 v3 提交于 04-23 UTC、位于这批公告之前；用榜内替换事件定日，不把提交时钟或档案抓取时钟写成首公开时刻。New 只证明该次 arXiv 公告，不是全球早稿排查；712 不代表逐项查读。

| 材料 | 准入结论及正式审阅边界 |
| --- | --- |
| [Anthropic SDF](https://alignment.anthropic.com/2025/modifying-beliefs-via-sdf/#basic-science) | **2 + 2 + 2 = 6。** 官方作者文标 April 24, 2025，按官方日期精度，无冲突时刻可据。只核 Basic Science 的非敏感评价：固定选择、开放作答和提供两种情境的辨别可以给出不同结论；开放作答结果以已回答为条件，不能当全样本准确率或内部信念真值。标准审阅限无害测量与失败边界；未审双用部分、训练配方、代码或规避。 |
| New #17 [HPU v1](https://arxiv.org/html/2504.16112v1) | **3 + 2 + 2 = 7。** Abstract、Table I 和 §V-A 确认这是把访存压力大的 attention 放到专用设备、保 GPU 做其余计算的实际异构方案。AMD Alveo U55C + L40S 是 PCIe 原型，Table I 的目标 HPU 是另一列。深入核 §VI 的原型实测/推算标注、批大小与序列长、MHA/GQA 边界和 PCIe 代价；不把摘要最高倍率直接归给板卡实测。 |
| New #204 [QuaDMix v1](https://arxiv.org/html/2504.16511v1#S3) | **2 + 2 + 2 = 6。** Abstract 与 §3.1–3.3 确认固定训练额度时，同一采样函数按文档质量及域标签调权，不是质量过滤之后独立调域配额。标准审阅分开代理模型/回归搜索成本与最终训练，核对 §5 对照及预算，不能把代理预测视为证明处处最优。 |
| New #277 [Multilingual Training Data v1](https://arxiv.org/html/2504.16677v1#S3) | **2 + 2 + 2 = 6。** §3、Fig. 1 与 Appendix B：主实验是 Aya 23 7B/35B 的任务、数据量和单/多任务对照；Llama 3.1 8B 为附录的单任务补充，不是两个家族都跑同一套单/多任务矩阵。固定英语样本再增加非英语样本，不等于总样本固定。标准审阅须分实际任务、seen/unseen 语言和指标，不外推统一配比。 |
| New #278 [Offline Robotic World Model v1](https://arxiv.org/html/2504.16680v1#S4) | **2 + 2 + 2 = 6。** Abstract、§§4–5 的候选增量是用模型集成分歧惩罚想象转移，使策略消费与预测精度成为两件事。§5.4 的物理 ANYmal D 离线数据和部署不替代 §5 其余仿真比较；原文 Limitations 与 App. A.4.3 给出数据覆盖、长 rollout 误差及专家轨迹缺失败样本的适用限制，不作真实安全保证。 |
| Replacement #590 [EAGLE-3 v2 Table 4](https://arxiv.org/html/2503.01840v2#S4.T4) → [v3 Table 4](https://arxiv.org/html/2503.01840v3#S4.T4) | **收重要口径纠错。** v2 对 H100 / LLaMA-Instruct 3.1 8B / MT-Bench 三行 158.34、244.10、373.25 tokens/s 的引出句、表题、列名均写 latency；v3 改为 batch=1 吞吐，数值及单位不变，无新增 latency 测量。无树、链长 3 的条件在 §4.3 明指 Table 3，不能推给 Table 4。v3 §4.4 仍写 RTX3090、Table 5 仍标 A100，不做卡种性能归因。 |
| Replacement #622 [MegaScale-Infer v2 §5](https://arxiv.org/html/2504.02263v2#S5) → [v3 §5](https://arxiv.org/html/2504.02263v3#S5) | **收重要实现披露。** v2 已有预注册 RDMA buffer、接收侧轮询及可选的布局拷贝。v3 正文补露发送完成队列、接收确认之后的 GPU 可见性 flush、计算流等共享 flag，并移去旧正文的可选拷贝叙述；仅说明论文差额，不证明代码何时引入、拷贝何时移除或没有同步。§7.1 另补 vLLM 0.6.6.post1 / TensorRT-LLM 0.15.0，版本披露不是重跑。 |

本轮止于准入与两条修订的直接证据。Dirac 可按上表继续四项标准、一项深入与两项修订定点深审；日级来源和 Books 保持原状态。

## 首批七项正式与 Books 回读

复核者：主会话（非本日日报、正式证据或书稿作者）。只签本组，保留前述身份与时窗，不复查整榜。下列实际比对固定 HTML/原官文和相应 owner；Books 未写。

- **Anthropic SDF，标准通过，已有覆盖。** [Basic Science](https://alignment.anthropic.com/2025/modifying-beliefs-via-sdf/#basic-science)的可比较对象是无害玩具评估中似是知识的输出条件。多选允许直接看到候选，开放题条件于模型已经回答，两说法同时给也改变信息；与被供给说法相同不是真实命题正确，更不识别内部信念。额外判分、采样和复测不免费。Ch66 已将候选机会与诊断行为分开，不取训练实施或双用实验。
- **#17 HPU，深入通过，仅报告。** [v1 Table I、§§IV–VI](https://arxiv.org/html/2504.16112v1#S5)的 144 GB/4,900 GB/s 是目标而非 U55C，实际 L40S + FPGA 链用 CPU 域连接并以不同子批并行；每步传输与初次 KV 转移分账。4.1× 是四板 B64 对 GPU-only B16 的跨可运行批比较，不是相同批次速度，合成 prompt/output 都为 1K。目标 H100 组合另为估计，不能把 GQA 口头支持或扣 idle 的能耗当普适实测。Ch54 近数据/池化讲了放置、搬运和资源条件。
- **#204 QuaDMix，标准通过，仅报告。** [v1 §§3–5](https://arxiv.org/html/2504.16511v1#S3)用 token 加权质量曲线与域标签一起定采样。530M、500B 实训 token 固定，30B 指筛后可采池而这里只能重复采样，不是少训练 470B。30B 的 FineWeb-Edu/OH/BMK 平均 37.4/39.0/39.5，Table 3 的 HellaSwag 56.5→56.1 是反侧，BMK 又涉及评价任务的训练集。保代理百千项预测、3000 次小规模实训和最终全训的真实开销，Ch27 recipe search 未有可替代的简单通则。
- **#277 Multilingual Data，标准通过，仅报告。** [v1 §§3–5 与 App. B](https://arxiv.org/html/2504.16677v1#S3)拆 Aya 多任务与 Llama 附录单任务。Aya 35B 以 11k 而不是 18k 数学样本达到作者 68% 峰值时加了其他任务，7B 在最优均值反而下降；翻译数据、附加非英语样本、judge 及 seen/unseen 须保。Ch29 不新增混合固定配比或跨语等价。
- **#278 Offline Robotic World Model，标准通过，仅报告。** [§4 与 §5.2–5.4](https://arxiv.org/html/2504.16680v1#S4)共享骨干上各头条件方差与跨头均值离散分开，后者是对 imagined reward 的代理惩罚，不是物理风险概率；对照中太小可利用模型误差，较大可让策略停住。真机的离线专家数据不具失败覆盖、所缺接触信号不由 rollout 补出，和仿真组分开。Ch25 未获通用安全或长序列误差消失的新证据。
- **#590 EAGLE-3 / #622 MegaScale-Infer，深入差分通过。** v2/v3 Table 4 三个 EAGLE-3/SGLang 率逐字同值，变的是 latency 到 throughput 及其 case 标签，未新增真正时延；Table 3 的链形状不能转给 4。MegaScale 的 [v3 §5](https://arxiv.org/html/2504.02263v3#S5)按发送完成、接收确认、GPU 可见性和下一计算消费拆开，代码引入或去拷贝日期均未证；只是补了基线版本，不是性能重跑。Ch48 已有覆盖；MegaScale 仅报告，Ch55 的交接职责已有且对象是传的 MoE 中间张量。

## 四项定点续筛

独立解析 [04-24 官榜](https://web.archive.org/web/20250424053543id_/https://arxiv.org/list/cs/new)的实际本机 HTML：712 条，#80/#180/#270/#372 对应下列精确 v1。已有同核官发或其他工件不移日期、不就同一比较重计；只确认明确的新增结果范围。

- **#80 [TeLLMe](https://arxiv.org/html/2504.16266v1#S4)，6 标准通过，仅报告。** §§III–IV 查表消费分组激活，另有 INT8 attention（不是整模型矩阵都三值）。Table IV prefill/decode 的 DSP 122/134，top-level 传输单列 120 BRAM；0.7B KV260 的 64-token prefill 0.55 s 与 Table V decode peak 9.51 并非 1024-token 条件（Fig. 9 约 8）。对比手机存在 decode 更快的方案，FPGA 6.72W 是特定板卡口径，不据异模型/节点耗电分母排全端优先级。Ch49 已分查表分组与两相责任。
- **#180 [ManipDreamer](https://arxiv.org/html/2504.16464v1#S4)，6 标准通过，仅报告。** Tables 1–2 的 seen FID 7.014→6.252、unseen 7.336→7.433，另有像素误差改善但 FID 反退；用动词/介词节点给生成条件而不是硬件控制，首帧另进视觉支路。Table 3 六个 RLBench 模拟任务 0.480→0.503 不是图结构的单因素量，也不替实机安全。Ch25 仍按想象、观测及动作条件各自验收。
- **#270 [Skywork R1V2](https://arxiv.org/html/2504.16656v1#S4.SS4)，6，定点深入通过，仅报告。** Table 2 的 SSB 10% 把非零优势的路径引入当前样本，<40%→>60% 随人口改变；MathVista 两行均 74.0，不能用正文 73.8。MMMU 73.4→73.6，另一 Table 3 的 MPO+GRPO 既提升若干能力又让作者幻觉率 8.7→9.1，不证各维单向改善或旧样本无偏。归属 release 与 HF 创建分别列。Ch33/32 已分有效组、rollout 工作与训练预算；只留有界缓存反例。
- **#372 [AIMO-2](https://arxiv.org/html/2504.16891v1#S4)，6，标准通过，仅报告 Fig. 2 变预算对照。** CoT、TIR 的多样性与直接多数、生成式筛选分开；筛选一次最多看 16 个答案摘要，最终取八次选择多数。超过 32 个候选的反侧不能改为固定部署阈，匹配训练含正反对的选择器不等补出缺失答案；摘要和选择调用另计。现行早标发布页与 Table 7 的固定比较有重合，作者明确只投影 Fig. 2 在本榜可见的额外主张，不报既有资源首次公开或整模型首发；若更早同图实证可定点重开。Ch80 已分合并和验证预算。

## 六个新见修订与一处关闭

明确定位同榜 #522/#533/#541/#592/#601/#626/#662，不用版本变更推日期或模型效果。以下六项只作为重要修订，均为必要差分深入并仅报告。

- **#522 [MSSBench v2](https://arxiv.org/html/2410.06172v2#A1.SS1)：** Appendix A.1 添类别跟随，旧二分类移位，主表 Claude unsafe 的 chat 从 35.0 到 43.5、embodied 16.8 到 13.4，换版反侧存在。两种任务、标注和按钮回归分开，不从表变化认证模型权重或真实行为更安全；仅用聚合防御评价。
- **#533 [Sufficient Context v3](https://arxiv.org/html/2411.06037v3#A2.T3)：** Table 3 去掉 Llama 训练组、Mistral 五行原值保留。MuSiQue 的 28.8/11.8/59.4 到 23/2.2/74.8 反侧仍有效，比例来自有 reference 的评估，不能换作在线可直接测的真假；适用范围收窄不是正式撤回。
- **#541 [Critic-V v5](https://arxiv.org/html/2411.18203v5#S9)：** 基座、29,012 样本和评估表不变，全参 DPO/1024/β=.1 改为 LoRA 8/2048/β=1.0 等。这是同表带不同使用条件的证据限制，不推断重跑、误写还是实改，也不授 4 A100 旧成本新资格。
- **#592 [Reactive Diffusion Policy v3](https://arxiv.org/html/2503.02881v3#A0.T6)：** 新 peeling 输入消融表，default 0.95、only normal 0.48、symmetric 0.58；先后扰动及处理架构均需条件说明。不能单独归因剪切、扭矩或 token 时间步；保持旧节拍机制不重复计数。
- **#601 [MAST v2](https://arxiv.org/html/2503.13657v2#S3.SS3)：** 固定 taxonomy 再做两新增系统/任务；报告所引 κ=0.79 的描述既按 IAA 又写成与人工，不能补造参与者，不与旧开发一致性或 o1 评委 κ 拼成一条曲线。框架、任务和较大总体轨迹数改变，不能用失败率直接评框架。仅保外部可复验的新比较。
- **#626 [EMPO v2](https://arxiv.org/html/2504.05812v2#S4.T2)：** Table 2 用 MMLU-Pro Base 替旧 Instruct 自然问答，32.1→50.1 与 5-shot 46.8／Instruct 55.2 分开，Humanities 34.6 低于 5-shot 36.3。相对旧表不是同测试；数学表未变，奖励虽不用目标标准答案仍依赖 grouping 和生成分布。
- **#662 [Parallel Folding v2](https://arxiv.org/html/2504.14960v2)：** 独立检查 v1/v2 的机制和表，不将编辑/作者变化算新技术；未经验证的资产不主张全字节相同。
