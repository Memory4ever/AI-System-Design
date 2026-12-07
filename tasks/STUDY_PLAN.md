# AI-System-Design：16 周学习、面试与 Lab 执行计划

**执行窗口：2026-12-07 至 2027-03-28（北京时间）；03-29～03-31 为验收缓冲。** 本页是三条线唯一的日历与排期，不需要再从旧周次换算或每周重排。

- **W01～W16** 是实际执行周；**T01～T24** 是下面的学习内容模块；**I01～I16** 是 [Interview](../interview/16-week-plan.md) 的内容模块。模块不是独立的一周；原清单里的 `Week n`（Tasks）或「第 n 周」（Interview）是模块的旧标签，保留用于查历史记录和原勾选。
- 用一条实验或设计路径生成配置、测量、报告和结论；分别对照 [Tasks Checklist](CHECKLIST.md)、[Interview Checklist](../interview/CHECKLIST.md)、[Lab 合同](../labs/LAB_CONTRACT.md)验收，不重复造产物，不重复计数。章状态仍只取 [progress.yaml](progress.yaml)，JD 能力编号与证据仍以[能力映射](../interview/capability-coverage.md)为准。
- **合计预算每周 18–22 小时。** 共享学习和实验 10–12h，面试专属 Coding、设计与表达 5–6h，复验与缓冲 3–4h。先根据 W01–02 实际工时验证预算。若实际只有 10–12h，不承诺全量 3 月完成；优先保面试就绪和依赖最强的实验，公开结转项，不降低门槛。Daily/Weekly Report 不纳入此排期。

## 16 周执行日历

| 日历周 | 执行窗口（北京时间） | Tasks 模块 | Interview 模块 | 实验与验收里程碑 |
| ---: | --- | --- | --- | --- |
| 01 | 2026-12-07～12-13 | T01；T02 两个前置 | I01 | Lab 00 实验合同、复现及证据卡；不提前验收 Lab 01。 |
| 02 | 2026-12-14～12-20 | T02–T03 | I02 | Lab 01 correctness / 泛化对照，token/embedding/RoPE；复用 GPU 微基准写诊断证据。校准实际工时。 |
| 03 | 2026-12-21～12-27 | T04–T05 | I03 | Lab 02 → 03 → 04，先验收 Decoder 与 KV/sampling 基线再进 MoE；W08 回测 Lab 03 的 Serving 指标。 |
| 04 | 2026-12-28～01-03 | T06 | I04 | Lab 05→06 多模态与行动反馈；collective 测量供 Lab 09 复用。 |
| 05 | 2027-01-04～01-10 | T07–T08 | I05 前置 | Lab 07→08：版本血缘和 RL 分支；训练扩展先准备工作负载和单卡控制，等待 Lab 09 出真实对照。 |
| 06 | 2027-01-11～01-17 | T09 | I06 前置 | Lab 09 第一段：collective、TP shape、checkpoint parity；固定 checkpoint 和样本用于后续验收。 |
| 07 | 2027-01-18～01-24 | T10 | I05–I06 完成验收 | Lab 09 第二段：并行策略、单机 scaling、训练恢复（G09–10）；不外推多节点。 |
| 08 | 2027-01-25～01-31 | T11–T12 | I07–I08 | 用 Lab 03 与 Lab 10 的同一基线覆盖请求生命周期、业务 SLO 与优化 A/B；保留原始样本。 |
| 09 | 2027-02-01～02-07 | T13 | I09–I10 | 请求级 profiler、Lab 11 路由/PD/容量决策；做全英文技术 Mock，G01–03/G06 检查。 |
| 10 | 2027-02-08～02-14 | T14–T15 | I11–I12 | Lab 12：registry、声明式发布与 GPU 配额；Lab 13 先做观测/eval 最小闭环。 |
| 11 | 2027-02-15～02-21 | T16 | I13 | Lab 13：metrics/log/trace、成本、多租户与回滚；核验 G05/G07–08。 |
| 12 | 2027-02-22～02-28 | T17–T18 | I14 | Lab 14→15，保留权限与工作流恢复门禁；Interview 复用 Lab 07/09–13 产物验收 Training-to-Serving 子链路，不算完整 Lab 16。 |
| 13 | 2027-03-01～03-07 | T19–T20 | I15 | GPU/CUDA 与 Distributed AI 两个 L6 challenge；Mock 用本周最薄弱的证据追问。 |
| 14 | 2027-03-08～03-14 | T21–T22 | I15 复测 | RL Infrastructure、Inference Runtime 两个 L6 challenge；复测主投未闭环项。 |
| 15 | 2027-03-15～03-21 | T23 | I16 预验收 | Lab 16 从干净环境复现 Data→Train→Serve→Agent→Feedback；练最终 Mock、整理双语 Portfolio。 |
| 16 | 2027-03-22～03-28 | T24 | I16 | 审计 84 章、四个 L6 Anchor、17 个 Lab 与全部面试就绪条件，补证据而非补勾。 |
| 缓冲 | 03/31 | 按未决项 | 按未决项 | 只修阻断收尾的复现／证据问题。仍未验证则明确未通过与新预测，不使用缓冲开启新模块。 |

## W01 已排日程（12/7–12/13）

**中心问题：**能否闭卷用 Ch1～3 讲清模型从 Demo 走到生产的路径，并用 Lab 00 证明一个实验结论可以复现？

**验收产物：**一张闭卷画出的 Demo→生产状态流图，标出发布门槛；一份可复现的 Lab 00 实验记录，含假设、对照、复跑证据和结论边界。此处确认目标，不代表周末验收已通过。

| 日 | 主任务 | 轻量项与边界 |
| --- | --- | --- |
| 周一 | 已做多 LoRA 白板 Mock，保留已完成项 | 确认 Week 1 中心问题与成功标准，不重复做已完成的 JD 整理。 |
| 周二 | 自练合并区间／课程表；时间有限先做课程表 | 整理主案例原报告与配置的证据入口，不写未核实结果。 |
| 周三 | Lab 00 实验合同和 CPU baseline | 盘点环境、版本、容器与 profiler，未知就写未验证。 |
| 周四 | Ch1～3 闭卷和主题图；面试参考 ROADMAP Part IV～VI | 仍以 Week 1 Gate 为主，不叠加新 Lab。 |
| 周五 | **原 Tasks W2 前置**：20 分钟 Ch4 loss→gradient→update + 三类数据切分用途 | 自练 Top K（从周二挪到周五）；加班先保主线，本项可归还原 W2。 |
| 周六 | Lab 00 的多 seed、反例、故障与干净环境复现 | 记录证据与未验证边界；第二环境复现若缺，保留 blocker。 |
| 周日 | 双语总结、知识欠账、证据与两条 Gate | **原 Lab W2 前置**：仅在 Lab 00 通过后用 20 分钟写 Lab 01 的 seed、合成数据/split、手算梯度对照；不算 Lab 01 完成。 |

## 固定日程：从 W02 到 W16 不重排

下表已经排定每天的主任务，以同周的模块 Checklist 为验收细目。周一读要求＋写预测；周二先做推导／短自练；周三跑最小正确性实验；周四做设计／闭卷；周五轻量补证据；周六复现、故障或压测；周日写双语摘要、工时和验收结果。每周四道 Coding（其中一次限时）由本人分在周二、周五和周末小块，W01 延用已安排的 LRU／合并区间／课程表／Top K；这不是给每个 I 模块再叠一份题量。

| 执行周 | 周一 | 周二 | 周三 | 周四 | 周五 | 周六 | 周日验收 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| W02 | 核对 Lab 00 门槛、固定 split | empirical risk / 手算 gradient | Lab 01 梯度与 autograd | BPE、RoPE 和输入 shape | 记 GPU inventory、带宽预测 | 跑泛化对照和 GPU 微基准 | 审 T02/T03/I02 与两周工时 |
| W03 | 冻结 Decoder 参考配置 | 推导 MHA/GQA 和 KV 容量 | Lab 02 逐层对照 | Lab 03 cache/sampling 状态与 Design | 核对 parity、预注册 MoE 对照 | Lab 04 路由失衡与复现 | 审 T04/T05/I03 |
| W04 | 多模态输入/动作身份 | 推导 modality/state 边界 | Lab 05 最小多模态路径 | Lab 06 action feedback 与 Design | 预设 collective 消息大小 | 回放动作；采 collective 对照 | 审 T06/I04 与模型主干 |
| W05 | dataset/objective 合同 | SFT/LoRA 与偏好目标比较 | Lab 07 版本回放 | 训练平台 Design | 锁定 global batch 与对照 | Lab 08 的 RL 分支和失败样本 | 审 T07/T08；I05 只登记前置 |
| W06 | checkpoint 状态清单 | collective/TP shape 与预算 | Lab 09 保存、停止与续跑 | 训练恢复 Design | 核对 data cursor、RNG 与容差 | 与不中断轨迹复验并注入中断 | 审 T09；I06 不提前关项 |
| W07 | 确认单机拓扑和 baseline | 推导 PP/ZeRO 的状态账本 | 固定 global batch 跑单卡／多卡 | 选择并行策略与故障边界 | 合并 scaling 与恢复证据 | 独立复验训练代价、恢复与局限 | 审 T10/I05/I06 |
| W08 | 冻结服务 workload 与业务分母 | 拆 TTFT、TPOT、E2E | Lab 03 与 Lab 10 的请求及 KV 基线 | multi-LoRA / scheduler Design | 记录 cache、批形状和失败样本 | 受控 A/B 与边界反例 | 审 T11/T12/I07/I08 |
| W09 | 固定 request ID 与 trace 口径 | 计算 KV 传输盈亏平衡 | Lab 11 单机路由/PD 原型 | 定量容量 Design | 复验 trace、标出多节点假设 | 全英文 Runtime 技术 Mock | 审 T13/I09/I10 与 G01–03/G06 |
| W10 | 固定 registry/artifact ID | 推导 quota、gang、fairness | Lab 12 发布和可回滚路由 | GPU 控制面 Design | 校验 metrics/log 证据 | 测争用与 Lab 13 最小 eval gate | 审 T14/T15/I11/I12 |
| W11 | 产物、发布策略和 owner | 成本、SLO、tenancy 边界 | Lab 13 request trace/release gate | Production readiness Design | 核对回滚依据 | 演练故障、回滚与复验 | 审 T16/I13 与 G05/G07–08 |
| W12 | 核对 Agent scope 和交接接口 | Context/memory/authority 推导 | Lab 14 信息状态 | Lab 15 效果与恢复 Design | 核查 retry、重复动作与身份 | 独立复现面试 Capstone 子链路 | 审 T17/T18/I14；不等于 Lab 16 通过 |
| W13 | GPU／分布式陌生题与预测 | 拆 kernel shape 和 collective | trace、failure injection | 定量 System Design Mock | AI 深度和源码路径 Mock | 限时 Coding、全英文 Behavioral Mock | 审 T19/T20；收集 I15 重测项 |
| W14 | 锁定 RL／Runtime 未知负载 | rollout 与调度状态推导 | 两项 L6 challenge 对照 | 复测影响最大的两个面试弱项 | 复核反例和证据边界 | 四柱综合核验 | 审 T21/T22/I15 |
| W15 | 锁定 Lab 16 版本和复现环境 | 在白板贯通身份与权限 | 完整 Lab 16 首跑 | 双语项目讲解与简历证据 | 最终 Coding/AI 深度 Mock | 干净环境独立复现 | 审 T23；核对 Lab 00–15 前置 |
| W16 | 审计 84 章、17 个 Lab 和欠账 | 抽检四柱与 12 章闭卷 | 复核或复现最后一项关键证据 | 最终全英文 System Design Mock | 复核 8 个双语故事、简历与边界 | 最终全英文 Behavioral Mock | 审 T24/I16；不把未过写成完成 |

**累计量预先锁定：**W01＋W03–W13 各一份完整 System Design，凑齐 12 份（W13 计 Mock 的设计产物，不再另起同一题）；W05–W12 各从当周案例整理一份双语故事，W16 统一核验 8 份，可追加真实佐证但不杜撰。全英文 Mock 排在 W09、W13、W16 两场；每次 Mock 单独记录，同一场不重复计数。其他总量继续按 Interview 最终门槛复核。

## 目标

这部分定义学习内容和验收，不另行排日历。

完成全部 24 个学习模块时：

- 84 章全部通过 L2，能闭卷解释问题、机制、trade-off 和知识树连接；
- 核心机制达到 L3～L5，有推导、源码或实验依据；
- GPU/CUDA、Distributed AI、RL Infrastructure、Inference Runtime 各有一个 L6 Anchor；
- 至少完成一个跨 Training → Serving → Platform → Agent 的可复现 Capstone；
- 每个“掌握”声明都能回到 `tasks/progress.yaml` 中的证据，而不是 Books 篇幅。

## 双轨结构

### Track A：章节主干

T01～T18 按知识依赖完成 84 章第一轮。每章至少完成 L1～L2，表中更高目标分阶段推进。

### Track B：问题纵深

T19～T22 不再顺章阅读，而是用四个问题串联多个章节：

1. Tensor shape 为什么决定 GPU kernel 和模型架构的效率边界？
2. 模型、状态和通信怎样跨设备分工并在失败后恢复？
3. 偏好优化怎样改变分布，rollout/runtime 怎样保证训练证据可信？
4. 请求、KV、scheduler 和 workers 怎样共同决定 Serving SLO？

## 每周执行协议

每周只选择一个中心问题，按下面顺序执行：

```text
闭卷基线
→ Books / primary source
→ 推导或源码追踪
→ 写下实验预测
→ 受控实验 / scenario challenge
→ 解释 prediction gap
→ 压缩为原则与决策表
→ 更新 progress.yaml
```

工时预算与日程以上方统一排期为准，不再为 Tasks 和 Interview 各开一份计时。

如果实验超过预算，只完成最小可证伪路径并记录 blocker；不得用没有 control group 的长时间运行换取虚假 L5。

## Tasks 模块目录与验收

| 模块 | 中心主题 | 章节 | 实验 / 任务 | 模块交付 |
| ---: | --- | --- | --- | --- |
| T01 | 学习合同与 AI System 地图 | Ch1～3 | Lab 00；审计已有成果，不自动计分 | 基线 Level、知识树定位测试、第一份周复盘 |
| T02 | 学习、表示、Scaling 与能力 | Ch4～8 | Lab 01；训练/测试反例 | 最小训练循环、表示边界和 scaling 外推反例 |
| T03 | 系统演化与输入表示 | Ch9～13 | BPE、embedding、RoPE 数值练习 | Text→embedding+position 的 shape/identity contract |
| T04 | Transformer 主体 | Ch14～18 | Lab 02 | 可逐层对齐的 Decoder-only checkpoint |
| T05 | 自回归状态、MoE 与长上下文 | Ch19～22 | Lab 03/04 的 CPU baseline | Cache parity、sampling replay、router imbalance 证据 |
| T06 | 多模态到环境行动 | Ch23～26 | Lab 05/06 最小路径 | modality/state identity 与 action feedback trace |
| T07 | Data、Pretraining、SFT、LoRA | Ch27～30 | Lab 07；审计现有 LoRA run | data/objective/adapter/checkpoint lineage |
| T08 | RLHF、PPO、GRPO、DPO | Ch31～34 | Lab 08 toy branch | 五类监督对象、状态成本和 proxy failure 对照 |
| T09 | Checkpoint、collective 与 TP | Ch35～37 | Lab 09 第一阶段 | recovery parity、collective trace、TP shape 预算 |
| T10 | PP、ZeRO 与训练 runtime | Ch38～41 | Lab 09 第二阶段 | 并行状态账本和组合选择表 |
| T11 | 请求、Prefill、Decode 与 KV | Ch42～45 | 完成 Lab 03 | 单请求 runtime state machine 与 phase metrics |
| T12 | Batching、paging、speculation 与 engines | Ch46～50 | Lab 10；vLLM/TensorRT-LLM 源码入口 | 单 engine controlled benchmark 与 commit invariants |
| T13 | 分布式推理与 SLO 调度 | Ch51～56 | Lab 11 | routing/KV transfer/PD/scheduling break-even |
| T14 | AI Platform control plane | Ch57～62 | Lab 12 第一阶段 | artifact/workload/service/traffic desired-state trace |
| T15 | GPU 调度、Evaluation 与观测 | Ch63～68 | Lab 12/13 第一阶段 | queue/fairness/evaluation Gate 和 metrics/log boundary |
| T16 | Trace、Cost、Tenancy 与 Production | Ch69～73 | 完成 Lab 13 | 可追溯发布、成本模型、threat model 与 rollback |
| T17 | Agent information state 与 tools | Ch74～78 | Lab 14 | context/RAG/memory/tool authority 对照 |
| T18 | Planning 到 Agent Platform | Ch79～84 | Lab 15 | durable workflow、multi-agent 成本和协议边界 |
| T19 | GPU / CUDA 纵深 | 回读 Ch14、16～17、21、37、43～44、49、54 | GEMM/Attention shape、profiler、kernel path | Ch49 L6 challenge；GPU bottleneck decision tree |
| T20 | Distributed AI 纵深 | 回读 Ch21、35～41、52～56、63～65 | collective/EP/TP/PD/topology/failure | Ch36 L6 challenge；跨训练与推理通信预算 |
| T21 | RL Infrastructure 纵深 | 回读 Ch27～35、66 | dataset→rollout→reward→update→checkpoint | Ch33 L6 challenge；算法与 runtime failure tree |
| T22 | Inference Runtime 纵深 | 回读 Ch19～22、42～56 | vLLM/SGLang request trace 和 SLO diagnosis | Ch50 L6 challenge；未知 workload 诊断 |
| T23 | End-to-End Capstone | 横跨 Ch27、35、42、56、59、61、66、73、81、84 | Lab 16 | 可复现 lifecycle、五类 failure 和 evidence chain |
| T24 | Compression 与最终验收 | 全部 | 闭卷抽检、双语讲解、System Design Mock | Level 审计、知识债务、下一轮 12 周计划 |

## 阶段门禁

### T06 Gate：模型机制主干

- Ch1～26 全部至少 L2。
- Token→Transformer→Decode 的 shape/state 连续。
- 至少两个 prediction 与 observation 不一致，并形成更新后的 mental model。

### T10 Gate：能力生产

- Ch27～41 全部至少 L2。
- 能区分 data/objective/optimizer/system/evaluation signal。
- checkpoint 和并行策略均有 state ownership，而不是框架功能描述。

### T18 Gate：能力交付、治理与 Agent

- Ch42～84 全部至少 L2。
- Training artifact 能连续追踪到 Serving、Platform evidence 和 Agent action。
- Labs 10～15 至少各完成一条 correctness baseline；未到 E2 的不计 L5。

### T22 Gate：四柱纵深

- 四个 L6 Anchor 均通过 fresh-context challenge。
- 每个方向至少有一个 profiler/trace、一个 failure injection 和一个替代设计。
- 能解释什么时候不选择当前最熟悉的框架或优化。

### T24 Gate：计划完成

- `progress.yaml` 有 84 个唯一 Stable Node，全部 `current_level >= 2`。
- 所有达到 L5/L6 的章节都有实验或 challenge 证据链接。
- Lab 16 可从干净环境复现；失败和 toy-workload 边界没有被隐藏。
- 随机抽取 12 章闭卷讲解，其中四柱各至少两章。

## Paper、Books 与学习状态的关系

- Paper 只有在解决当前 question、挑战 prediction 或修正 mental model 时计入学习证据。
- Daily/Weekly 的 `Must Read`、Source Review 或 Books Integration 不自动提升个人 Level。
- 学习后发现 Books 缺口，可以单独进入 Research→Books 流程；本周 Checklist 不以产生 Books diff 为完成条件。
- 每四周执行一次 Compression Pass：`5 principles + 10 trade-offs + 3 formulas/state machines + 1 design map`。

## 中断与恢复

- **正常按表推进，不重新排周。** 前置 Gate 未过时，把它放进表内最近的周五或周末缓冲；仍不通过就标明阻塞，只暂缓依赖它的任务，独立任务保留日期。不提前把后续模块整体移上来。
- 硬件不可用时，先完成 CPU/reference、trace simulation 或 quantitative model，并将 GPU 结论标记 `blocked`。
- 上游框架 major version 改变时，相关 L4～L6 设为 `refresh_due`，L1～L3 的长期机制不自动失效。
- 若连续两周有关键 Gate 结转且实际投入不足，或单个阻塞已威胁 3 月目标，再一次性重估验收日和结转范围；不在每周 Review 重排，也不降低既定 Level、correctness 或证据标准。
