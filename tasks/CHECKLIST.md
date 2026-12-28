# 学习清单

按[统一日历](STUDY_PLAN.md#执行日历)选择 T01～T24 模块。这里记录行动，逐章目标见[能力矩阵](CHAPTER_MATRIX.md)，实际等级见 [progress.yaml](progress.yaml)。

**先按周交付，再按模块验收。** 周交付只勾已验证的步骤，本模块必做项与 Gate 均通过才算完成。03A 等表示 [Lab 阶段](../labs/LAB_CONTRACT.md#完成门禁)，操作见[实验清单](todo.md)。A 可交接，B 未验的核心 Lab 仍未完成。T19–T22 各按[四柱要求](CHAPTER_MATRIX.md#四个-l6-anchor)独立验收。首轮、完整计划及投递各按[阶段门禁](STUDY_PLAN.md#阶段门禁)判定。

## 每周固定项

- [ ] 选工时档，写下本周必须交付的一项证据、前置依赖和超时先放下什么。
- [ ] 先对周表所列各章做闭卷诊断，记录首次回答。逐章核 L2，优先补 P0 的预测、源码与反例。
- [ ] 为所有实验先写 Hypothesis、Prediction、variables 和 control group。
- [ ] 先验证 correctness，再测性能或质量。
- [ ] 先写可证伪条件，核对错误注入和恢复。分开记录假设判定、阶段是否通过、方案是否采用。
- [ ] 完成一次中文闭卷讲解和一次英文摘要。若同题加英文追问，可共用[面试练习](../interview/CHECKLIST.md#每周固定要求)。
- [ ] 把 evidence、blocker 和 knowledge debt 写入 `progress.yaml`。
- [ ] 用[模板](templates/WEEKLY_REVIEW.md)记录四类实耗、等待时间和结转替换项。到期完成[双周复盘](templates/WEEKLY_REVIEW.md#双周复盘)。

## T01 学习合同与知识树

- [x] 写下 W01 中心问题和成功标准（见 [W01 已排日程](STUDY_PLAN.md#w01-已排日程)）。
- [x] 在 `progress.yaml` 填写 `start_date`、`current_week: 1` 和 `status: in_progress`。
- [x] 按 L1～L6 审计已有 LoRA、Labs、工作经验，不符合 Gate 的保持 `unassessed`。（[证据审计](reviews/2026-12-24-w01-evidence-audit.md)）
- [ ] 完成 Ch1～3 闭卷解释与 Stable Node 定位测试。
- [x] 完成 Lab 00 的可证伪实验合同和平均值误导反例。（[本轮 Lab00 验收](../labs/00-experiment-contract/cpu-baseline/ACCEPTANCE-2026-12-16.md)）
- [x] 输出个人 Top 10 knowledge debt，不按 Books 篇幅排序。（[Top 10 知识欠账](reviews/2026-12-24-w01-evidence-audit.md)）
- [ ] **Gate**　Ch1～3 逐章通过 L2，能独立定位节点和解释交付路径，实验身份与记录可复用。Ch1、3 的 L3 另验。
  - 2026-12-24：复盘完成、Gate 未通过（partial）；见 [W01 周复盘](reviews/2026-12-24-w01-weekly-review.md)。

## T02 学习、表示与 Scaling

- [ ] 闭卷推导经验风险和一步更新，标明归约、学习率及训练与评测分母。
- [ ] 01A 对齐手算与 autograd，验证错误归约能被发现，恢复后重放。
- [ ] 重载后只翻转捷径特征，记录配对结果。区分分布变化、过拟合和优化失败的证据。
- [ ] 用小数值例解释 scaling 外推条件和平均分的局限。额外训练曲线留给章节补证。
- [ ] **Gate**　01A 可重放，能分别回答“更新对吗”和“换分布还可靠吗”。

## T03 系统演化与输入表示

- [ ] 完成 Ch9～13 闭卷解释。
- [ ] 手工完成 BPE merge、embedding lookup 和 RoPE 数值例子。
- [ ] 追踪 `[B,T]→[B,T,d_model]`，标明 token/position identity。
- [ ] 将三项近期技术映射到系统演化路线和 Stable Node。
- [ ] **Gate**　输入表示链 shape 连续，位置性质不是靠记忆结论。

## T04 Transformer 主体

- [ ] 02A 手写关键 attention，对照框架实现，其余层复用。核对词表、监督位置、padding 与前缀不变性。
- [ ] 分别注入 mask 和 scale 错误，恢复后在干净进程重载，对齐激活、梯度与 logits。
- [ ] 按形状复算投影、FFN 和 KV 预算。记录 Ch16/17 层变体的证据缺口，评定 L5 时补对照。
- [ ] **Gate**　交出一个能被 03A、04A、07A 加载的确定性 Decoder 和参考输入输出。

## T05 Autoregressive、MoE 与 Long Context

- [ ] 03A 固定前缀比较 cached 与全重算 logits，检查 greedy、终止、错版本拒用。
- [ ] 重放随机状态和采样变换，区分已选、已喂回、已发出。固定长度移动关键信息，检查计算等价，保留位置组与真值给 T07。
- [ ] 用 02A 的可重载输入完成 04A。固定路由验证热点、容量与回填错误，分开算丢路和丢 token。
- [ ] **Gate**　03A 交接后即可开始 05A。T05 收尾需 04A，GPU 压力另在 T11 验。

## T06 多模态、World Model 与 VLA

- [ ] 闭卷解释 Ch23～26，沿同一网格记录文本、观测、动作与真值。
- [ ] 05A 比较自回归与迭代修正的提交轨迹，拒绝错时输入。
- [ ] 06A 回放两个动作与障碍变化，注入过期观测，核对安全暂停与恢复。
- [ ] **Gate**　核对 00A–06A 交接、两次预测复盘及 Ch1～26 的 L2。07A 只依赖 01A、02A，可先行。

## T07 Data、Pretraining、SFT 与 LoRA

- [ ] 07A 固定切分、目标、掩码与训练状态，拦截跨集合污染，短训后重载。
- [ ] 03A、07A 齐备后，用重载模型[回测同一批位置样本](../labs/07-training-lifecycle/README.md#a-机制验证)，分组报正确率。若模型尚未学会任务，记录结果，保留 Ch22 利用率缺口，不阻塞 07A 交接。
- [ ] 08A 同底座比较全参 SFT 与 LoRA，跟踪模板、可训练参数和旧任务回归。
- [ ] 复用既有 LoRA 审计，另验可用增量的合并与底座身份，不用缺失的旧权重做对照。
- [ ] **Gate**　07A 通过后即可交给 09A。T07 收尾核对位置回测记录与 08A 适配结果，精确续训在 T09 验。

## T08 Preference Optimization

- [ ] 画出 SFT、LoRA、DPO、PPO、GRPO 的监督、更新范围和状态。手算偏好差与恒奖组，标明未实跑的分支。
- [ ] 08A 验证独立判分。用合法错值、非法 JSON 和奖励捷径区分格式与任务正确性。
- [ ] **Gate**　08A 两类适配与负控齐全。列出偏好或 RL 候选路径，T21 单独验收 08B 的实跑和恢复。

## T09 Checkpoint、Collective 与 TP

- [ ] 07B 两处中断重启，对齐样本、参数、优化器、时钟与 RNG。坏快照拒载并回退。
- [ ] 09A 对齐拼批与两进程 DP 的梯度、权重，覆盖不等长、空 rank、全空组。
- [ ] 复算两档消息字节，TP 行列分片对齐前向、反向与更新。
- [ ] **Gate**　07B 恢复有轨迹，09A 两条并行路径有对照。流水与分片账留 T10。

## T10 PP、ZeRO、Megatron 与 DeepSpeed

- [ ] 09A 补 GPipe/1F1B 时序和 ZeRO 分片、通信与峰值账。标明模拟范围。
- [ ] 09B 同一全局 batch 在两档负载跑单卡与多卡 DDP，核对同步热路径、显存、利用率与扩展效率。
- [ ] 分别测试慢 rank 与中断。核验缺片拒载、重启后的下一步和终点。
- [ ] 按版本定位 Megatron 与 DeepSpeed 状态归属，解释多维并行的选择条件。
- [ ] **Gate**　07A/B、08A、09A/B 分别通过，Ch27～41 至少 L2，完成训练复盘。缺设备单列受阻。

## T11 Inference Request State

- [ ] 从 03A 取逐请求参考，换权重或引擎先重验。分开记录请求 ID、重试、实际到达与终止。
- [ ] 03B 在真实 GPU 做两组配对探针。固定生成步数改变提示长度，再固定提示改变生成步数。与自由生成分表，记录实际长度。
- [ ] 与 10B 共用低负载和压力档的引擎基线，按请求关联 Prefill/Decode、GPU 利用率、显存和 profiler 轨迹。
- [ ] 核算逻辑 KV、分配池与实测峰值。单独收紧再恢复容量，检查拒绝、回收与结果。
- [ ] **Gate**　03B 通过，能用长度探针、分档轨迹和恢复记录解释 TTFT、逐字间隔与容量差额。只做 CPU 回放时保留 03B 缺口。

## T12 Serving Engine

- [ ] 10A 复用两槽回放，比较串行、静态与补位。固定调度再验分页、共享、取消与回收。
- [ ] 对照目标独跑，逐步验证投机接受、拒绝、EOS、残差分布与回滚。
- [ ] 10B 共用 03B 引擎基线。两种请求组合各测两档负载，单改一个调度或分页参数，追踪请求到实际执行与返回。
- [ ] 单独注入突发或取消，复测恢复。分组核对全量分母、合格吞吐、尾延迟和最长等待。
- [ ] **Gate**　10A 提交语义可重放，10B 支持或推翻预先写下的判断。TensorRT-LLM、vLLM 的专项诊断分别在 T19、T22 核验。

## T13 Distributed Inference

- [ ] 11A 回放轮询、负载与状态感知路由，制造热点和过期摘要，推导共驻与 PD 预算。
- [ ] 11B 两进程传输两档 KV，校验身份、新鲜度和校验值，与重算对齐。注入坏包和源端中断，核对重试不重复交付。
- [ ] 按 Ch51、53、54 分别记录结构化生成、Gateway/EPP 源码和显存预算的已有证据与缺口。评定相应等级时再补专项。
- [ ] **Gate**　11A/B 分别验收。部署建议标明实测的单机范围与跨机假设。

## T14 Platform Control Plane

- [ ] 12A 关联制品、训练、服务、路由和资源申请。用重复、乱序与部分资源满足测试幂等和准入。
- [ ] 12B 在隔离环境启动两个版本并重启控制器，用客户端响应验证旧事件不能误放量。
- [ ] 沿所用版本定位协调、就绪和实际路由入口。按 Ch58～62 分记已验范围和集群专项缺口。
- [ ] **Gate**　12A 可交接给 13A，12B 的服务路径可重放，资源争用留 T15。

## T15 GPU Scheduling、Evaluation 与 Observability

- [ ] 12B 复验正常与受限配额下的等待、重启、回退和资源归还。区分进程模拟、集群与 GPU 证据。
- [ ] 13A 同一输入复算正常、关键分组退化与缺证三种决策，区分指标、日志和追踪的职责。
- [ ] **Gate**　12B、13A 各自通过。调度框架与评测章节的长期目标差距另列。

## T16 Production Governance

- [ ] 13B 在 12B 路由上对照正常与故障灰度。沿一条请求关联版本、指标、日志和 trace。
- [ ] 按真实请求分母复算成本与恢复时间。核对无权限读取被拒、记录脱敏。
- [ ] 回退后重放失败组，核对恢复的是兼容组合。
- [ ] [18a/b](todo.md#6-部署与最终取舍) 用同窗实测比较一对基线与候选。用一页写清成本持平条件或无交点原因、取舍和回退依据。
- [ ] [18c](plan.md#最终答辩) 暂时遮住原结论，请未参与者重放同一对照，独立复算到达数 A、合格交付数 U 与每个合格交付的成本，核对取舍理由。保留复核原件并解释差异。制品版本、请求和决策一致时可与 [I14](../interview/README.md#capstone-的验收范围) 共用复核记录。
- [ ] **Gate**　13B 的放量或回退决定可追溯，18a/b 的关键判断经 18c 复核，Ch42～73 至少 L2。Lab 16 全链复验另见 T23。

## T17 Agent Information State

- [ ] 14A 同一语料对照完整上下文、检索和派生记忆，验证信息过期、冲突、撤权和删除。
- [ ] 15A 用同一授权规则检查工具建议、执行与回执。注入超时或重复响应。
- [ ] **Gate**　14A 的引用与权限可追溯，15A 的工具测试未重复写入。

## T18 Agent Action Workflow

- [ ] 15A 执行前后分别注入故障，重启后按操作 ID 恢复，核对真实效果与补偿。
- [ ] 固定预算比较单 Agent 与一次委派，记录通信、时延和错误传播，允许保留单 Agent。
- [ ] 按 Ch79～84 登记规划、反思、工作流、委派、MCP 与平台证据及缺口。真实协议追踪留给 Ch83 升级，模拟消息不能证明协议兼容。
- [ ] **Gate**　03B、10–13 各阶段、14A 与 15A 分别通过，恢复有回执，Ch42～84 至少 L2。全书覆盖另在 T24 核验。

## T19 GPU 与 CUDA L6 Track

- [ ] 选择一个 GEMM 和一个 Attention workload，冻结 tensor shape 与 correctness。
- [ ] 使用 profiler 区分 occupancy、HBM、Tensor Core、launch 和 transfer。
- [ ] 锁定 TensorRT-LLM 版本，实际构建并运行引擎，把每份构建配置与对应制品的 kernel 事件对齐。
- [ ] 从 head、FFN、expert 或 shard 中选一项改变 shape，验证性能预测。需重新构建时保留两份制品和参数差异。
- [ ] 在隔离环境触发执行边界，例如提交超出已声明范围的 shape。核对预期拒绝或回退，恢复合法输入后复验输出与执行路径。
- [ ] **Gate**　独立通过 Ch49 新题，能按实测信号选择优化路径并说明失效边界。通用引擎 trace 不足以证明 TensorRT-LLM 路径。

## T20 Distributed AI L6 Track

- [ ] 为 TP/PP/EP/ZeRO/PD 建立统一 state/communication ledger。
- [ ] 复用 09A/B 的两档消息、慢 rank 和中断恢复记录。按 [T20 专项](../labs/09-distributed-training/README.md#t20-专项验证)对照两种实际互联路径，用逐卡轨迹解释差异。仅有一种路径时保留缺口。
- [ ] 按训练布局导出权重，重切分为服务布局并重载。对齐同一输入的参考 logits，验证缺片拒载与恢复。
- [ ] 连接 Expert 热点、All-to-All、placement 和 scheduler。
- [ ] **Gate**　拓扑实测与跨布局重载通过，独立通过 Ch36 新题，能解释通信预算、替代布局与恢复代价。

## T21 RL Infrastructure L6 Track

- [ ] 08B 一条真实偏好或 RL 分支完成两条件对照、更新、重载、独立评测与故障恢复。未做的分支只记推导。
- [ ] 比较 PPO/GRPO/DPO 的 state、通信和 stale-policy 风险。
- [ ] 注入 reward hacking、zero-gradient、length bias 或 evaluator drift。
- [ ] 追踪一个 VERL/Miles 类 runtime 的 rollout 与 weight-sync hot path。
- [ ] **Gate**　08B 的实跑证据齐全，Ch33 另有 GRPO 恒奖组或长度偏差实测，并独立通过新题。选其他分支时补 GRPO 证据。

## T22 Inference Runtime L6 Track

- [ ] 构造混合 prompt/output/concurrency/SLO workload。
- [ ] 按版本从 vLLM API 追到调度、KV、worker 和流式返回，核对请求进度与状态归属。
- [ ] Ch50 新题至少提出三个竞争假设，逐项给出可推翻它的信号。用观测排除不符的解释，标明仍无法区分的部分。
- [ ] 沿同一版本的请求追踪取消或 KV 压力处置，复验资源回收和下一条请求，条件吻合可引用 03B 或 10B。
- [ ] 比较 batching、paging、speculation、reuse、PD 的正交性。
- [ ] **Gate**　独立通过 Ch50 新题，依据 vLLM 请求轨迹给出诊断、改动与回退条件。四柱汇总另验。

## T23 End-to-End Capstone

- [ ] 先核对 00–15 必做阶段的证据和组合版本。缺项只演练子链。
- [ ] 从干净环境运行 Data→Training→Checkpoint→Registry→Serving→Evaluation。
- [ ] 接入一个受治理的 Agent action workflow，确认反馈只产生候选，回退后核对请求实际使用的版本。
- [ ] 分别注入计算、进程、状态、控制和权限五类故障，每类保留基线、故障轨迹、回退或恢复后的复验结果与未证明边界。
- [ ] 由未参与者按运行说明从干净环境独立复验。
- [ ] **Gate**　Lab 16 全链复现，输出可追溯到组合版本与发布决定，反馈不能绕过评测。

## T24 最终审计与下一轮

- [ ] 按[首轮分层抽样规则](STUDY_PLAN.md#t24-gate计划完成)核对 12 章闭卷记录，保留首答、失分和复验结果。
- [ ] 引用 [T16](#t16-production-governance) 的 18a/b 决策页与 18c 独立复核原件。版本、输入与判据仍适用时直接复用，仅补缺失或失效的证据。
- [ ] 核验一次中文和一次英文定量 System Design Mock，复用[正式场次](STUDY_PLAN.md#面试练习与场次)的白板、预算与追问记录，缺哪种补哪种。
- [ ] 逐项核对 T01–T23 的必做项与 Gate、17 个 Lab 的必做阶段、84 章实际等级和证据链接。按[实验判定规则](../labs/LAB_CONTRACT.md#判定规则)区分推翻假设与验收失败。
- [ ] 对未达标项区分 blocker、knowledge debt 和 target 过高。
- [ ] 输出 `5 principles + 10 trade-offs + 3 state/formulas + 1 system map`。
- [ ] 逐项列出长期目标差距。若需补验，按实际投入安排后续 4–8 周，标出依赖、复核者和预计日期。
- [ ] **首轮学习**　按[首轮标准](STUDY_PLAN.md#t24-gate计划完成)核对 84 章 L2、抽检、训练与推理核心实测及两项决策。单列不通过的判断与证据。
- [ ] **四柱验收**　Ch36、50、49、33 各有达到 L6 的累积证据及独立挑战记录。
- [ ] **完整计划**　首轮、T01–T23、四柱和 Lab 16 全链独立复验均通过，T24 审计项逐项完成。其余章节长期目标差距另列，面试按[岗位条件](../interview/CHECKLIST.md#投递条件)另判。
