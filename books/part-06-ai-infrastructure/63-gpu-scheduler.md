# 第63章 GPU Scheduler

**Knowledge Tree:** Part VI AI Infrastructure：从工具到平台
**Stable Knowledge Node ID:** `PLATFORM-GPU-SCHEDULER`
**Legacy Chapter:** Ch59
**Status:** 本版定稿

**Roadmap Intent:** GPU 是稀缺资源，调度决定利用率和公平性。

## 本章要回答的问题

为什么把 GPU 注册成 `nvidia.com/gpu: 8` 仍不足以调度 AI workload？GPU scheduler 如何同时处理设备能力、拓扑、gang、队列、公平性与碎片？它与第 56 章推理调度的边界在哪里？

本章的核心判断是：**GPU scheduling 是受硬约束的多维 placement 与时间分配问题。先保证设备、拓扑和 gang 可行，再在 queue、fairness、utilization 和 SLO 之间优化；任何单一利用率指标都会丢失关键约束。**第 36 章说明 collective algorithm 必须映射到真实 topology；本章从控制面回答 scheduler 怎样为这种映射保留可行的 device、node、switch 与 failure-domain placement。

[第 62 章](62-gateway.md)可以把问答请求交给合资格端点，却不能为 `R2` 安排一组新设备。设灰度副本需要同节点两张兼容卡，并与 `R1` 及其他 workload 共用集群。先沿[容量的逐层收缩](#为什么调度会成为-ai-平台的核心问题)、[先过滤再评分](#filterscore-与-bind)、[空卡与可用形状](#fragmentation-为什么会发生)读到[整组与队列](#gangqueue-与-fairness)：这条主线能解释为什么两张卡能启动一个服务副本，却不一定能支持需要更大形状的训练作业，也不保证请求按时完成。若不做调度器实现，可从这里接到[与推理调度的边界](#与推理-scheduler-的边界)和[小结](#小结)。

有额外约束时再深入：[设备共享](#gpu-sharing-的语义不同)与 [DRA](#dra-带来的资源表达)回答“请求怎样表达，真正隔离了什么”；[预测与重排](#从合法放置到预测与重排)和[弹性配置](#从固定-job-shape-到-elastic-configuration-portfolio)回答“已可行的候选怎样优化”；[供电](#power-budget-是分层资源契约)、[回收](#可回收资源需要-lease-与-reclaim-protocol)和[等待界](#等待时间界必须绑定稳定性与分布假设)回答“容量会变化时承诺怎样兑现”。

## GPU 不是同质标量

同型卡、独占分配、作业互不通信时，按张数调度是可解释的基线。到了宿主要同时容纳在线副本与通信组，普通 CPU workload 那样较连续的份额也不能表达设备形状。GPU 请求背后可能包含：

- device model、HBM capacity 与 compute capability；
- full GPU、MIG slice、time-slicing 或其他 sharing mode；
- NVLink/NVSwitch、PCIe、NUMA 与 RDMA topology；
- driver、CUDA/runtime compatibility；
- ECC/Xid、thermal throttling、link degradation 与设备健康状态；
- local data/cache 与 model artifact locality；
- 最小成员须共同取得可运行资源的 gang。

两个节点都显示 8 GPU，不代表能运行同一个 8-way TP job。跨慢速网络拼出 8 张卡，数学上满足 count，性能上可能不可接受。

## 为什么调度会成为 AI 平台的核心问题

平台采购或接入的 GPU 数量只是 installed capacity。真正能转化为训练进度或在线 SLO 的容量，会经过多层收缩：

```text
C_installed
>= C_healthy_and_compatible
>= C_topology_feasible
>= C_policy_admitted
>= C_useful
```

`C_healthy_and_compatible` 排除了故障设备和不满足 architecture、HBM、driver/runtime 要求的资源；`C_topology_feasible` 只保留能组成目标 TP/PP/EP 或 gang shape 的设备；`C_policy_admitted` 再应用 queue、quota、priority 与 isolation；`C_useful` 最终要求 workload 真正取得训练进度或兑现 Serving SLO，而不是只显示 GPU 已分配。

这些 `C` 不是脱离 workload 的固定集群常数，而是针对某个 workload contract 和某个资源快照计算的可行容量。同一批设备对 single-GPU notebook 可能充足，对要求单 NVSwitch domain 的 8-way TP workload 却可能为零。

因此，“集群还有 64 张空卡”不等于某个 64-GPU job 可调度，“GPU utilization 很高”也不等于平台产出了有效工作。部分 gang 占卡等待、跨慢链路 collective、热降频、错误重试或在线请求大量违反 SLO，都可能让 allocated capacity 与 useful capacity 分离。

评估很多数据集时，GPU 闲等也可能是作业划分造成的。把「下载同一权重、生成、评分」包在每个独立任务里，数量少时最简单；任务同时启动后却可能重复争用节点的存储网卡，生成结束后又占着 GPU 等 CPU 评分。[Acme 的评估协调器](https://arxiv.org/html/2403.07648v1#S6.SS2)先在已选节点把 checkpoint 放入共享内存，让多个生成任务本地加载；把生成结果落文件后释放 GPU，另排 CPU 评分。负载较小的数据集可同批共用加载，大数据集可拆分；这里改变的是阶段、资源和产物交接，评分口径仍由评估系统定义。实际接入要让中间产物绑定 checkpoint、样本和生成配置，并计入本地驻留、文件写读、调度和重试开销；否则腾出了 GPU，也可能重跑或错配评分。论文只比较其内部集群的离线评估完工时间，不是在线请求尾延迟。可用数据集少、产物很大、或切分成本更高时，保留单作业路径。<!-- source-family:SF-2024-ARXIV-2403-07648 -->

调度决策还具有放大效应。训练作业可能运行数小时或数周，一次错误拓扑会持续支付通信税；在线副本放在错误设备或 failure domain 上，会把局部放置问题转化为 tail latency 和可用性问题。抢占也不是免费回收整数张卡：训练需要保存 optimizer、RNG 和 data progress，推理需要处理已加载权重、engine、adapter cache、in-flight request 与 KV state。

多租户平台最终还必须通过调度兑现组织政策。配额、借用、公平、优先级、reservation 和 preemption 若不进入统一资源决策，只能停留在文档约定。GPU scheduler 因而不是 AI Platform 的一个边缘插件，而是把 workload contract 映射为物理执行条件的核心控制面。

## Filter、Score 与 Bind

Kubernetes scheduler 的基本过程是：

```text
unscheduled Pod
→ Filter feasible nodes
→ Score feasible nodes
→ Reserve / Permit
→ Bind
```

AI workload 在此基础上增加 job-level admission。单 Pod placement 可行，不代表整个 gang 可行；现在放下一张卡，也可能让未来 8-card job 永远无法形成连续拓扑。

可将决策写成约束优化：

```text
maximize
  w1 * useful_utilization
+ w2 * fairness
+ w3 * locality
- w4 * fragmentation
- w5 * preemption_cost

subject to
  device compatibility
  memory and topology requirements
  gang minimum
  queue quota / policy
  isolation constraints
```

权重不是普适常数。训练、interactive notebook 和 online inference 具有不同等待成本与抢占代价。

## Fragmentation 为什么会发生

假设两台节点各有 8 张同型 GPU，单节点内都满足例子的互联和显存要求。把四个各需 2 GPU 的任务（例如 `R2` 的灰度副本和三个同规格 workload）平均铺到两台节点，每台剩 4 GPU。集群尚有 8 GPU 空闲，但一个要求单节点 8 GPU 的训练任务无法运行。如果原来四个小任务都允许同置且没有故障域或争用限制，把它们放在同一节点能给另一节点留出完整 8 卡；若 `R1/R2` 或其他工作负载的冗余策略要求隔开，不能为腾出整机违反该约束。这里改变的是小任务的放置，不是通过挪动不可迁移的活跃实例免费腾卡。

把新来的八卡训练任务换成允许跨节点的两个四卡组，空闲的 `4+4` 又变得可行。是否现在就跑，还得把多付的通信时间和少等的时间放在一起：假设两种放置只差每步 2 ms 的未隐藏通信，还要跑一万步，分散放置就多用 20 秒。等整机只需 5 秒时值得等，需 2 分钟时结论反转。若要求单机是硬条件，算出的时间差再大也不能越过过滤这一步。

这就是 capacity 与 allocatable shape 的差异。调度器需要在 spread、bin-pack 与未来需求之间权衡：

- bin-pack 可释放完整节点，便于大 gang 与缩容；
- spread 可降低单节点故障和资源争用；
- topology-aware packing 可提高 collective 性能；
- 过度保留大块资源会降低短期利用率。

大规模 fabric 中，“同一节点/同一交换域”还可能不足以表达连续拓扑。调度器可以把可用 nodes 组织成
topology segments，在 gang placement 时优先选择满足规模与链路约束的 segment，再决定 pack/spread：

```text
device and failure-domain inventory
→ versioned topology segments
→ gang-size / communication-shape feasibility
→ segment selection
→ node placement and bind
```

Segment 减少跨低带宽边界的 collective traffic，却会因 nodes-down、库存变化和多作业竞争产生 stale segment、
内部碎片与 starvation。Slurm topology-aware scheduling 的大规模 simulator 只在作者 20,000-GPU、job trace、
七天与 failure contract 下支持该 policy 分支，不证明真实生产效率或所有 topology 都应采用固定 segment。

当同机或同 rack 只是可放宽的偏好时，应分开决定两件事：作业愿意等多久才接受较远的资源，以及多个作业竞争近邻资源时谁先收到 offer。前者可按 GPU 需求和拓扑层级统计历史等位时间，到时只放宽偏好，不放松硬约束；后者可按已运行时间内的实际迭代进度相对理想计算进度排序，给进度折损较大的作业优先机会。这一比值不是网络因果测量，也没有计入 checkpoint 和重启代价。[Dally 的受限对照](https://arxiv.org/html/2401.16492v1#S4.SS3)在同一 trace 驱动的模拟设定内比较策略，部分机架规模和到达方式仍出现退化；历史均值加两倍样本标准差只是等位计时启发式，不是 P95 估计或排队保证。

若“留在同一拓扑域”是已经对作业兑现的硬约束，恢复时就不能重新当作偏好打分。[Ray 2.56.0 的 placement group 调度](https://github.com/ray-project/ray/blob/ray-2.56.0/src/ray/gcs/gcs_placement_group_scheduler.cc#L57-L112)记录选中的域标签值；还存在已放置的 bundle 时，补齐缺失 bundle 只能在原域找资源，另一域即使有空位也不能单独接走它。全部 bundle 都未放置时，才允许清除旧域并重新选择满足约束的域。这个取舍用恢复等待换既有拓扑约定，跨域时的模型状态恢复仍由应用处理。标签必须与真实故障域和网络约束对齐；[合成拓扑回归](https://github.com/ray-project/ray/blob/ray-2.56.0/python/ray/tests/test_bundle_label_selector.py#L382-L443)只验证放置状态，不能证明设备或作业无损恢复。

<!-- source-family:SF-2026-RAY-2-56-0-PLACEMENT-DOMAIN-RECOVERY -->

进入一个可用 segment 后，还要把训练通信组真正映射到设备，而不是只让整个作业尽量靠近。节点内 TP 固定后，跨节点 DP 与 PP 是交叉的组，两者未必能同时最小化跨交换域范围；例如两份数据副本各有前后两段流水线，分别记作 A₁、A₂ 和 B₁、B₂。两个交换域各放两个单元。让 A₁ 与 A₂ 同域、B₁ 与 B₂ 同域，流水线送激活不跨域，但同一段的副本同步都要跨域；改成 A₁ 与 B₁ 同域、A₂ 与 B₂ 同域，跨域的变成流水线通信，副本同步则留在域内。两类通信的数据量和能与计算重叠的时间未必相同。如果两类通信都不许跨域，顺着四个单元的连接就会发现它们得挤进同一个域，容量却只有两个。

因此可先按模型、GPU 和并行配置测量通信/计算以及 DP/PP 的相对代价，再以通信组为放置单位，权衡两类组的最大 spread，并让训练框架按该 placement 建立 rank/group。[Arnold 的受限分支](https://arxiv.org/html/2509.15940v1#S5)依赖同步、近同构长作业及事先 profile，不能把某个 H800 配置下偏重 PP 的结果写成普遍规则；另一硬件/精度配置可以偏重 DP，拓扑改进还会经 NCCL channel 和 SM 竞争使部分计算 kernel 变慢。Profile、求解、资源预留与执行映射都有成本，故按全 step 和排队/闲置一起验收，不由较小 spread 直接签发吞吐提升或故障恢复；短作业、配置变化太快或净收益不合时，保留原 segment、bin-pack/gang 与保守队列策略。<!-- source-family:SF-2025-ARXIV-2509-15940 -->

通信组各自放得近，也不代表多个作业放在一起时没有冲突。两个训练作业即使占用不同 GPU，仍可能经过同一条上联；只看每轮平均带宽，会漏掉两个 collective 恰好同时进入高流量阶段的情况。[Cassini 的做法](https://arxiv.org/html/2308.00852v1#S4.SS2)是在 worker 数和基线公平目标相同的可行放置之间，按链路的周期性负载再排序。若选定放置需要错峰，节点侧 agent 延后作业的下一轮迭代，再按实际漂移调整；不是在每次 collective 前重新排队，也不替代 gang 准入。

如果一个作业经过多条共享链路，它在一条链路上错开之后，可能在另一条链路上形成新的重叠。因此不能各链路单独选偏移，再假定能同时执行。该原型对作业与共享链路构成的二分图求一致偏移，并略过图中有环的放置；这不证明有环必然无解。既有放置策略依然适用于链路有余量、通信节奏不稳或测量与等待抵消收益的场景。验收时同时看作业进度和拥塞尾部，不能以平均兼容分保证每条链路都不拥塞。<!-- source-family:SF-2023-ARXIV-2308-00852 -->

如果通信没有足够稳定的周期，调度器仍可用同一作业独占运行与并置运行的吞吐之比判断减速，再在合法放置之间比较；另一种选择是暂不启动，让已有作业先推进。这个比值混入了共用设备和链路带来的影响，不是链路拥塞的因果测量。空卡不总该填满，但等待也不是免费：[DeepShare 的分负载对照](https://arxiv.org/html/2310.20209v1#S6)中，低通信工作负载下原有队列策略与在必要时改用贪心放置的混合策略表现相近；更强的争用惩罚在另外的负载下可缩短平均完成时间，却降低占用率。应把 profile、队列等待、抢占的 checkpoint 与恢复、平均/尾部完成时间共同核算；负载不敏感或 profile 不可靠时，保留原队列策略，不按已占用 GPU 比例推断实际训练进度。<!-- source-family:SF-2023-ARXIV-2310-20209 -->

错峰保留了链路共享。如果跨叶训练作业必须与其他作业隔离链路，准入就要同时找到 GPU 和能为该作业预留的网络子拓扑。[vClos 的受限设计](https://arxiv.org/html/2308.05692v1#S5.SS2)联合选择设备、链路和端口，再按已分配的路径路由；作业间链路不重叠，不等于作业内每条流都有独占路径。此时空卡足够也可能因链路碎片而排队。可重连空闲光链路来恢复部分放置机会，但不能免费移动运行中作业的路径，还要计入重配置时间和可靠性。若业务只要求降低而非隔离争用，仍可采用共享链路上的测量与错峰，避免为隔离缩小可放置集合。<!-- source-family:SF-2023-ARXIV-2308-05692 -->

## Gang、Queue 与 Fairness

`Gang scheduling` 解决“任务最小成员能否共同获得可运行资源”。Queue 解决“谁先获得机会、可借多少、何时归还”。Fairness 解决“长期共享是否符合组织政策”。继续上例，训练队列即使还有 8 卡配额，分处两台的 `4+4` 空卡在原单机要求下仍无法兑现所需形状。反过来，即使凑出了完整 8 卡，也可能要为线上 SLA 容量留出余量而暂不准入。对 `R2` 的两张卡执行 bind 仍不证明模型已加载或路由已经切入。

常见公平模型包括 quota、weighted fair share 与 Dominant Resource Fairness。GPU 集群中不能只看 GPU 数量；CPU、memory、network、storage bandwidth 也可能成为 dominant resource。

例如集群有16GPU和200CPU，A占8GPU/40CPU，资源份额为0.5/0.2，dominant share为0.5；B占4GPU/160CPU，份额为0.25/0.8，dominant share为0.8。只数GPU会说B用得少，但 B 的主导资源是 CPU，按主导份额看，B 的 0.8 反而高于 A 的 0.5。这个例子解释比较坐标，不代表异构GPU可按张数等价，也不让长期公平自动保证每个gang都有可放形状或每个在线请求达标。

这里的主导份额衡量资源占用，不能据此诊断 B 的训练瓶颈。换个问题：两份单卡作业各拿到一张 GPU，交换一下会怎样？假设 X、Y 两种卡各有一张，作业 A、B 在两种卡上都能运行。固定各自的批量和训练配置，用下面这组假设的独占速率手算：

| 作业 | X 上每秒处理的本作业样本数 | Y 上每秒处理的本作业样本数 |
| --- | ---: | ---: |
| A | 8 | 4 |
| B | 2 | 6 |

把 X 给 A、Y 给 B，按 A、B 的顺序记下速率是 `(8, 6)`，交换后是 `(4, 2)`。前一种放法让两者都更快，按卡数记账却看不出差别。若只把 B 在 X、Y 上的速率改为 8、2，两种放法就变成 `(8, 2)` 和 `(4, 8)`。这次两者都想要 X，给谁都要牺牲另一方的进度。两种作业的样本含义不同，不能把样本数直接相加来裁决。

如果让它们轮流用 X 呢？[Gavel（OSDI 2020，§3.1）](https://www.usenix.org/system/files/osdi20-narayanan_deepak.pdf#page=5)给出了一种估算有效吞吐的办法：若同一卡上没有作业共置，就看每个作业在各卡型上运行的时间占整个调度窗口的比例，再按这些比例对它的速率加权。沿用修改后的速率，在窗口中点交换设备，暂不计迁移损失，A 平均每秒处理 `(8 + 4)/2 = 6` 个自己的样本，B 处理 `(2 + 8)/2 = 5` 个。若以各自独占最快卡为基准，等时轮换给了 A 基准速率的 `6/8`，却只给了 B `5/8`。要保障相同的卡时，还是相同的相对进度，须由公平策略决定。实际轮换时，保存、迁移与恢复造成的停顿不产生训练进度，但仍计入整个窗口的时长。

异构 GPU 上，同一张卡对不同训练任务的加速比也不一样，因此换成统一的卡型权重仍可能掩盖差异。[OEF](https://arxiv.org/html/2403.18545v1)先用代表任务测各租户在各卡型上的相对吞吐，再以这些系数换算租户从候选份额获得的有效训练速率，在物理容量内按选定的公平约束求分配。分数份额是长期目标，不是在一轮里切出分数张卡：placer 记录理想份额与实际整卡分配的累计差额，后续轮次纳入补偿。当本轮所得不足以启动任何一个 gang 时，可以先不分配并累积差额，但拓扑、整卡数量和作业最小规模仍决定何时真正可放。公平目标不能签发单轮启动、故障恢复或在线尾延迟保证。代表任务不稳、性能随通信或共置变化时，要重测和验证净收益；没有可靠 profile 时，按资源容量做保守的 quota/DRF 仍有用。<!-- source-family:SF-2024-ARXIV-2403-18545 -->

借用空闲 quota 能提升利用率，但需要 reclaim/preemption 规则。抢占一个训练任务的成本取决于最近 checkpoint；抢占一个 serving replica 的成本取决于剩余 capacity、KV state 和 SLO。Scheduler 必须看到 workload class，不能把 victim 只表示成“释放 8 GPU”。

缩容还要读取尚未满足的 gang 需求。仅看当前利用率时，一个已有节点可能因为其余节点尚在启动而持续空闲。先回收它会令刚扩出的容量仍凑不齐同一个 gang。[Ray 的一项修复](https://github.com/ray-project/ray/pull/51122)先把 pending placement groups 转为带形状约束的资源请求，再把估算中可满足这些需求的现有节点排除在 idle 回收之外。这个保留集合只授暂缓缩容的资格，最终放置仍交给调度器共同验收。保留会延迟释放容量，需求过期或估算失配时还可能保护无用节点，因此需求快照和回收资格需要按控制周期重算。作者的模拟回归用两份 CPU bundle，初始只有一台 worker，只验证所测回收条件。GPU 拓扑、云上启动延迟与队列公平仍应分别检验。<!-- source-family:SF-2025-RAY-2-45-0 -->

预测作业work量还可改变抢占节奏，而不只是SJF排序：从预测量对应的几何work层开始，只有累计work越过下一milestone才升级队列；异构机器分支先按虚拟公平速率组成epoch，再舍入为受限非抢占片段。[PMLF/SNAP的条件分析](https://arxiv.org/html/2605.23255v1#S2)把completion与抢占次数共同约束，主设定需全部job在t0可用、known rates及underprediction，overprediction另需数量上界/reset。这里checkpoint是累计work门槛，不是持久化训练checkpoint，次数少也不证明GPU迁移便宜；求解/rounding、预测与真实保存恢复仍计费。未知arrival、rates或预测失配时，保留FIFO/保守quota、已验reclaim和真实workload成本测量，不把synthetic job保证当LLM serving SLO。<!-- source-family:SF-2026-ARXIV-2605-23255 -->

静态 quota 和借用规则容易解释，却难让租户私有的当期 SLO/迁移代价与运营方私有的供电、冷却、维护和拓扑压力持续协调。一条条件分支允许租户在运行中提出保留、放弃或重议现有 allocation 的 proposal，由运营方把物理压力折成价格或回收信号，并保留最终匹配、事务与紧急硬约束仲裁权。价格传递的是受限资源压力，不赋予租户设备所有权，也不证明报价等于真实效用或分配全局公平。<!-- source-family:SF-2026-ARXIV-2604-22509 -->

持续重议会支付 profile、控制面通信、价格波动与 checkpoint/migration 成本；重配置太贵时，原固定 quota 或先来先服务仍可能更稳妥。租户报价不可信、硬电力/故障约束需要立即执行，或作业不可安全迁移时，operator 的 quota、lease、硬安全和保守 reclaim 必须优先于软价格。作者 trace/profile 模拟覆盖所测 LLM serving、训练与 batch analytics，不是生产云 A/B，也未证明 request-tail SLO、策略真实性或隐私保证。

## GPU Sharing 的语义不同

几种“共享”不能互换：

| 机制 | 隔离/分割 | 适合场景 | 主要风险 |
| --- | --- | --- | --- |
| MIG | 硬件级实例 | 可预测的小型 workload | profile 碎片与重配置 |
| time-slicing | 时间复用 | 开发、低占用任务 | 显存与性能隔离弱 |
| MPS | 进程并发执行 | 可配合的 CUDA workloads | fault/isolation 语义受限 |
| application batching | 应用层合并 | 在线推理 | 需要 runtime 理解请求 |

第 46 章 continuous batching 是 application scheduling，不是 cluster GPU sharing。二者都提高利用率，但作用层不同。

硬分区还会产生一种不能由“剩余显存够不够”解释的碎片：MIG profile 除了占用若干 compute/memory slices，还只允许落在特定起始索引。零散空位总量足够，甚至局部连续，也不保证目标 profile 有合法布局。已有租户不能迁移、到达和寿命又未知时，可以对总空闲 slice 足够的各 profile 枚举合法起点，将冲突位置按 memory slices 加权形成碎片分数，再对每个可行 GPU/index 做假想放置，比较前后分数、选择增量较小者；这是一条不搬动已运行工作负载的在线分支，而不是最优未来布局。枚举和重配会消耗控制面预算，指标也不能代替排队、公平或模型 SLO。[受限 MIG 调度模拟](https://arxiv.org/html/2511.18906v1#S6)只覆盖100张A100与合成 profile 到达/寿命，对被拒绝任务直接丢弃；较多大 profile 时收益收窄，没有测生产重配置和推理尾部。若无法及时维护真实布局、重配不可行或净收益不足，应保留静态 profile、已有 index-aware best-fit 与保守队列，而不由接纳率推导吞吐或隔离保证。<!-- source-family:SF-2025-ARXIV-2511-18906 -->

若允许搬动已运行的实例，MIG碎片还可从避免新增冲突推进到主动重排：先按目标profile和合法起点建立可行布局，分别比较只在空闲位置放置、compact后放置，以及容量仍不足时的CPU offload。重排回收的是合法分区形状，不是让空闲slice总量自动变成可用实例；[受限A100模型调度](https://arxiv.org/html/2512.16099v1)中新建副本再终止旧副本也没有证明KV、会话和外部effect透明迁移。迁移与offload共用PCIe时，单项隔离profile不能代共存时的传输/等待预算；须共同保存profile布局、模型驻留、复制与终止顺序、offload流量及实际请求。四A10040G、有限OPT/Bloom和到达trace的结果中，“makespan”采用等待加执行时间，不与全局调度跨度混用，也不授任意模型、精度或生产尾SLO。全部profile、布局搜索、复制/冷启动、offload与独立质量/延迟回归均计费；迁移状态不明、链路拥塞或净收益不足时，保不迁移index-aware placement、静态profile/较大分区与保守排队，不以碎片下降签发无中断或隔离保证。<!-- source-family:SF-2025-ARXIV-2512-16099 -->

共享还需单独验数值资格：fractional GPU 额度只是 placement 记账，MPS 并发也不认证输出正确。应把实际 model-forward batch、dtype、GPU/driver 与 client active-thread 设置绑定后，分别比较输出和共置吞吐；低 utilization 或没有 NaN 都不足以放行。[UniRL 作者的 H20/535.247.01 受限对照](https://github.com/Tencent-Hunyuan/UniRL/pull/492)中，轻量 scorer 可能受益，瓶颈 scorer 或小 batch 也会变慢，低于 100% active-thread 的半精度结果还出现有限但错误的输出。这不是所有 MPS 配置的定律；其合入配置也没有 PR 正文声称的 dtype/scorer 硬拒绝，文档建议不能替代执行约束。逐配置 parity、warm-up、共置测量与恢复检查都有成本；版本、负载或输出资格未知时，应退回已验证 profile 或独占，不把作者局部实验写成通用共享收益或安全保证。

硬分区的容量可预测，也可能把“只差一点显存”的任务推到下一档更大的 compute/memory profile。一个有条件的折中是保留小 MIG 实例，将超出 HBM 的部分工作集放在 cache-coherent host memory，由实际访问频率与链路成本决定是否值得；调度器选择的是已经验证的 profile 与 offload policy，不是只看占用率。[Grace Hopper 的受限对照](https://arxiv.org/html/2604.08451v1)中，Llama3 的 FP16 offload 并不在偏重性能的策略下胜出，短内存突发的 FAISS 更有利，不能把更少空闲容量当作更高吞吐。Host 容量与 C2C 带宽、allocator/spill、跨实例链路竞争和共享功率都进入费用及干扰账；无法满足实际质量与 SLO、链路不可用或数据访问过频时，应保留更大 profile、原 HBM placement 或独占。分区的地址与算力边界不签发功率、端到端能耗或时序隔离保证。<!-- source-family:SF-2026-ARXIV-2604-08451 -->

计算分割也不自动形成时间隔离：即使按 SM 划分进程的执行范围，共享的功率上限、频率变化与其他资源压力仍可能改变共置后的完成时间。验收时因此要同时记录 SM 布局、功率与时钟状态、并发模型和到达负载，而不能把独占条件下测出的稳定提交频率当成 deadline 合同。有限样本中没有 timeout，只支持该 profile 人口下的观察，不是 worst-case execution time 证明；边缘 GPU 上六个分类模型的共置结果尤其不能直接外推到 LLM Serving。更高功率余量与更大内存带宽同时变化的设备对照，也不能只归因于其中一个因素。这条责任链增加遥测、并发对照、重新校准与保守 headroom 成本；若共置后仍不能满足时间预算，应降低并发、调整布局或退回独占，而不是从计算分区推导未测得的时序或安全保证。<!-- source-family:SF-2026-ARXIV-2601-07600 -->

功率之外，还需解释 kernel pair 如何争用 L2/HBM 与同一 SM。完整 GPU 共置增加 block placement、packing 与同 SM 资源争用，SM 分割也不能消除共享带宽竞争。一条预测式分支用隔离 profile 分别重建这些干扰，再把已完成、in-flight、预期 overlap 和剩余独占执行合成高优先级请求的完成预算；只有预计仍在 slowdown target 内才放行 best-effort kernel。完整 GPU 与 Green Context 分区先按 workload pair 和目标离线比较，分区自身的减速也占预算，不能以“允许更多 kernel”代替实际 best-effort 吞吐。Runtime 拥有 launch admission，不获得硬件抢占或故障隔离权。<!-- source-family:SF-2026-ARXIV-2610-07504 -->

这条分支支付 profiling、逐设备校准、预测与缓存成本；紧预算可能几乎没有共置经济收益。[Mosaic 的受限评价](https://arxiv.org/html/2610.07504v1)中四类 GPU 支持 predictor，scheduler 只在 H100 固定 batch 的五类模型测试，MobileNet 仍有超过目标的尾部请求。模型假设相同 CUDA stream priority，未显式处理功率降频；新设备、优先级或负载越出校准范围时，应重测并留 headroom，必要时退回保守分区、时间复用或独占，不将经验 p99 写成 worst-case deadline 保证。以下协作式 HBM gate 是另一种执行控制，不因预测准入而自动得到。

这类 predictor 的监督还要先隔离“少分到 SM”与“并置额外变慢”：将共置时长除以目标在同一 SM 份额下的独占时长，才得到后者。固定目标与份额时，不同 co-runner 仍能产生不同减速，单一 compute/memory 标签不足；可用双方逐 operator 的时长、连续利用率或 memory-path counters 表示这种方向性，而不只输入目标模型或把整段统计求和。较长区间按短窗口配对组合，又隐含两流进度近似相容，不能自动成为任意 overlap 的精确时序模型。<!-- source-family:SF-2026-ARXIV-2610-23086 -->

[PairSight 的受限消融](https://arxiv.org/html/2610.23086v1)支持双方细粒度输入，但连续 compute/memory utilization 可达到相同平均误差，MLP也可与树持平，不授某组 counters 或 learner 唯一有效。单 A100、双任务的测试总体误差不等 Llama 子集或新模型误差，未适应 Llama 的高优先级误差30.2%，补样后仍13.5%；批1k候选摊销的查询微秒也不是单次 scheduler 决策时延。逐份额 profile、counter采集、并置训练/适应、窗口与实际端到端回归均付费；尚无真实调度 SLO 收益证据。新模型、重叠进度或误差超出校准时扩大 headroom、重测或回保守分区/独占，不由较准预测批准隔离与deadline。<!-- source-family:SF-2026-ARXIV-2610-23086 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2610-02522:start -->
短周期 latency-critical 工作与 best-effort ML 共置时，还需把 SM 选择与 HBM traffic 控制分开。预创建互补 compute contexts 可以把运行时变更缩成 slot 边界的后续 launch 选择，但已经运行的 blocks 仍留在原 context，不是任意线程抢占；经验 latency profile 与 tail reserve 也不是硬 deadline 证明。Disjoint SMs 仍共享 HBM，一条协作分支让每个高优先级 block 在需要带宽的区间独立置位共享 bitmap，最后一个 protected block 清位后才解除保护；只用 kernel-wide 单 bit 会因 blocks 不同速而提前解除。

可获得 PTX 的低优先级 kernel 再在 memory-producing threads 都会经过的安全 gate 前轮询，暂停的是新 traffic，不能撤回 in-flight requests；HBM-light 区间可以继续执行。Profile、binary rewrite、同步与 co-tenant 降速因此属于同一分享合同，而非硬件安全隔离。[Beaver 的 Aerial/vLLM 受限评价](https://arxiv.org/pdf/2610.02522)支持该组合在披露单 GPU workload 下保护 p99.9，若干全栈与跨设备切片仍只达到 miss rate低于0.1%，不授绝不超时、多租户恶意行为或任意 opaque kernel 都可改写。缺少合法 PTX/gate、profile 越界、co-tenant 不协作或严格硬隔离优先时，独占/MIG 与保守固定分区继续成立；下一段的 launch 粒度控制并不代替这条 HBM 责任链。
<!-- semantic-body-binding:SF-2026-ARXIV-2610-02522:end -->

共享策略还可以在driver与device两层共同编程，而不让每份应用自己争用资源：host在memory/queue hook提出eviction、prefetch或timeslice决定，device各lane先聚合局部信号，由warp leader执行一次受限handler再broadcast，经分片map把统计送回host。[gpu_ext的受限分支](https://arxiv.org/html/2512.12615v1#S4)将policy与trusted enforcement分开：程序可重排但不能移除driver的eviction候选，压力下driver仍保回收权。标准eBPF检查另加warp-uniform控制/更新key、禁全局同步及hook资源预算，不认证任意native policy、fairness或deadline；可信管理员、verifier/compiler、driver/firmware仍在TCB。逻辑统一map采用snapshot/异步merge的eventual状态，不是host/device强一致，陈旧统计不可接管内存完整性。应绑定hook/helper、PTX重写/执行版本、warp聚合、map刷新及真实租户/负载，分别验数值、资源和全请求质量。特定超售MoE的decode提升可伴prefill退步，错误prefetch/stealing也会更慢，空hook低开销不代完整policy。全部验证/JIT/初次重写、handler、map驻留/flush、传输/选参和共置回归均费；合法PTX、策略或净收益不足时，保原driver默认、已验offload/固定分区与独占，不由可编程、静态通过或动态更换批准恶意租户隔离、跨vendor支持和生产尾部保证。<!-- source-family:SF-2025-ARXIV-2512-12615 -->

时间复用还受正在执行的 kernel 粒度约束：高优先级请求到达，并不意味着低优先级工作可以立即停下。一条软件分支先把合法 kernel 的 block grid 切成较短子任务，以 PTX 中的 offset 保持原 blockIdx 语义，再按目标设备 profile 选择能饱和计算或带宽的最小粒度；host 只保持有限的待执行队列，以预测的 kernel tick 推进下一次 launch。这里回收的是后续 launch 的权限，等待边界仍受当前子 kernel、队列深度与预测误差约束，不是中断任意运行线程的硬件抢占。cuBLAS/cuDNN 无可提取 PTX 时须另换兼容的 CUTLASS 实现，persistent kernel、跨 block 同步等路径不能直接切分，仍需重构或保留原执行器。

细分会增加 launch 成本并降低低优先级吞吐；若观察到高优先级工作间有大 bubble，可以临时合并回较大 kernel，却同时取消了原细粒度等待边界，突发请求必须重新接受较长等待。因而 splitter、profile、tick/队列与 consolidation 策略要作为同一 sharing contract 验收，并把预测失准、库替换和低优先级减速计入成本。显存 offload 的带宽竞争又是另一条压力，不能从计算回收推出地址或故障隔离。受限 trace/SLO 下的收益不授任意 GPU、kernel 或生产尾延迟保证；无法满足合法拆分与等待预算时，原 kernel、保守时间复用或独占 GPU 仍是回退路径，故障域继续由下述独立责任链处理。

<!-- source-family:SF-2026-ARXIV-2605-26461 -->

合法小 launch 提供了回收时点，还可以决定回收哪部分计算容量。[一种空间共享分支](https://arxiv.org/html/2504.15465v1#S4.SS3)将空闲 TPC 暂借低优先级任务；高优先级工作入队时停止给后续小 launch 借位，已经在途的块仍要收尾，再调整之后的放置。切分时保原网格语义，只让指定 block 范围实际执行，不等于可以中断任意运行线程。借用收益取决于预测、有限排队和可合法拆分；分片和排队也可能拖慢低优先级，且 TPC 边界不隔离 L2/HBM 或故障。无法在预算内归还、kernel 不可拆或要求硬隔离时，退回验证过的固定分区、保守时间复用或独占。<!-- source-family:SF-2025-ARXIV-2504-15465 -->

若不能拆出合适的停点，另一条分支是暂停低优先级调用，之后从其入口重放。但「可重放」是**这次调用**的资格，不是 kernel 名称的属性。比如相同的向量加法，写到与输入不重叠的新数组时，重复写出同一个值；换成写回尚将被读取的输入，重启便可能读到上一轮的部分更新。这里要检查的不是是否有一次写入，而是重启会不会读到已被这次调用覆盖、且原执行仍需要的旧值。

[受限的 launch-time 验证](https://arxiv.org/html/2410.23661v1)离线建立读写范围表达式，启动时才代入实际参数并保守检查可能覆盖的地址；表达不了的访问不按安全重放放行。这样可为部分调用省掉保存中间执行状态的费用，但把验证延迟、误拒和非幂等调用的等待或保护成本带入调度。论文验证的是相应 GPU 内存模型中的单次调用，不覆盖外部副作用、并发写入或跨 kernel 恢复；不能由局部检测时间推出端到端抢占界。范围不明确时保留自然完成、受验证的拆分停点或显式状态保存，而不是把静态分类当作重放授权。<!-- source-family:SF-2024-ARXIV-2410-23661 -->

若再用 quantile predictor 与留出残差校准选择下一档 SM profile，还须区分“校准人口下的误差覆盖”与“自适应选择 profile 后的条件 deadline 保证”。[ScaleRAN 的受限共置实验](https://arxiv.org/html/2610.23072v1)在每条新 trace 前段校准、后段评估，支持相应人口的经验尾部控制；它不证明时序漂移、反复选档或任意 co-runner 下仍有硬实时保证。实际协作库在 inference/LDPC iteration 边界同步旧 stream 后才切档，等待交还、遥测与完整控制路径的尾部都须计费，batched predictor 的摊销时延不能替代这些成本。宽 MLP 的反侧说明单看整体 inference 时长或 SM 份额都不足；LLM 单工作 scaling 也不是 LLM 共置 SLO。无法维持校准条件或及时交还时，应留更大 headroom、回保守固定 profile 或独占，而不由一次 residual coverage 签发隔离保证。<!-- source-family:SF-2026-ARXIV-2610-23072 -->

MPS 之类的进程级共享在 workload 彼此可信、错误可通过重启整卡恢复时，能以很低的管理成本提高利用率；但当多租户进程共享 SM 与上下文后，“地址访问隔离”和“致命设备错误后的恢复”成为两条不同责任链。MMU 可以限制越界地址影响，却不能保证 fatal SM fault 后其他 client 的 runtime state 仍可继续使用。

因此 production sharing 需要显式 fault-domain contract：硬件/驱动拥有地址隔离，node runtime 负责检测 fatal fault、冻结受影响 allocation、重建 MPS client 与 context，scheduler 再依据恢复结果决定 rebind 或迁移。它以 recovery controller、重建延迟和更复杂的健康状态换取更细故障域；若驱动无法证明 client-level containment，或 workload 无 checkpoint / replay，MIG、独占 GPU 或整节点失败回退仍更可靠。单一软件栈的 fault-injection 结果不能外推为所有 GPU、driver 与 kernel 组合的隔离保证。

故障已被硬件截停，也不意味着整个 client 的所有 streams 都停止。该 MPS 家族当前 v2（10月2日提交）的安全修订要求先禁用共享 TSG 的 channels，并确认 preemption request 已 pending，再重定向故障地址、servicing/replay；追加 fault 仍在冻结状态下处理，直到硬件报告 preemption complete 才把它当作进程级执行 barrier。随后由 MPS daemon 安全终止目标，只重新启用 surviving clients，不能把 replay completion、发送 SIGKILL 或只停 faulting stream 当作完成隔离。这里的顺序不是 May v1 已证明的充分机制。SM fault 的恢复又是另一条链：outside-MPS standby 以独立 context 和 VMM 引用保住仍可用的 GPU pages，但应用还须定义可复用 state、metadata 与可恢复边界；共享物理页不修复已损坏状态，也不回滚外部 effect。Driver 修改、冻结/重复 servicing、预热 standby、metadata 发布及恢复都计费；整卡 reset、边界不明或无法安全停止时，保留 MIG/独占和完整重建，不从有限 witness、无错窗口或故障到恢复的某一个延迟签发通用隔离与 exactly-once。<!-- source-family:SF-2026-ARXIV-2605-26461-supp -->

### Cross-API Sharing 要同时拥有 Scheduling Domain 与 Address Space

time-slicing、MPS 与 MIG 都假设 runtime 与隔离边界相对明确；当 CUDA 与 Vulkan 等不同 API 共享同一设备时，空间复用还会引入跨 API 的 allocation、同步与地址可见性问题。平台不能只把两类进程放在同一 GPU 上就宣称共享成功：scheduler 要拥有可审计的 resource partition，driver/runtime 要拥有 synchronization 与 memory-safety contract，workload identity 还必须绑定 API、context 和 device state。

这种分支可以提高碎片利用率，却把隔离证明、故障归因和 driver 兼容性变得更难。任何同步超时、越界可见性或驱动不支持都应回退为单 API、time-slicing 或硬隔离；MIG 等旧方案在强租户隔离和可预测 SLO 优先时仍然更合适。

<!-- source-family:SF-VUDA-CUDA-VULKAN-SHARING -->

设备在远端时，先核执行资格，再给候选排序。沿 API 依赖链分开计入必须等应答的网络往返、实际跨网传输，以及能与计算重叠的部分；只有能维持句柄、顺序和状态确认语义的调用，才可移出同步关键路径。跨网 I/O 与等待必须符合本次执行预算，分配、释放和错误后的状态也必须可核。[GPU API Remoting 的受限对照](https://arxiv.org/html/2401.13354v1)中，同一模型更换 batch 后，组合优化的远端路径未必仍快于本地。条件不明或预算不合时，保本地或整卡执行；这不是跨 GPU collective 或 Prefill/Decode 拆分的准入规则。<!-- source-family:SF-2024-ARXIV-2401-13354 -->

## 从合法放置到预测与重排

共享模式规定可以怎样使用设备，预测器则在这个合法域内比较候选。以下优化再分别支付profile、迁移和快照成本，不能从“预测更快”跳到“本次已经放得下”。

异构设备上的Score还可由提交时的性能预测提供，而不把每类模型永远绑定同一种GPU。[一条受限生产预测分支](https://arxiv.org/html/2611.04057v1#S2)先由launcher确定兼容候选，再为每种设备构建配置与历史特征，按预测throughput相对成本返回偏好；scheduler仍按真实容量决定最终placement。历史统计可与预测器一起存成有版本的snapshot，避免在启动路径另查可变服务，但job-family归一、数据截止、缺值与recency必须一致，cold start不能伪装成零吞吐，失败时可返回“无偏好”交原调度策略。

这条分支的验收要区分预测误差、候选排序、实际placement与最终成本。按attempt计的容差准确率可能主要代表小作业，排名覆盖也不等按首选设备运行；硬件规格落在已见范围内，仍不代表新硬件或新model-family可可靠外推。滚动重训应在之后的日期评估，并持续核offline/served特征、snapshot与实际运行资格；estimated saving不能替代受控收益。数据join、历史与模型制备、发布回退及新设备probe全计费；无可靠历史或特征失配时，保留查表、显式reservation和原scheduler，不由一个高预测分签发容量、deadline或公平性保证。<!-- source-family:SF-2026-ARXIV-2611-04057 -->

Fragmentation 也要区分两种 owner。Job 的 GPU 数与 node 形状天然不整除时，剩余空间是 workload-induced；调度器把本可合并的 jobs 分散到更多 partial nodes，则是 scheduler-induced。只最大化当前可行 placement 会把后者藏进“总空闲 GPU”指标。一个更可审计的策略以 anchor node 表示可复原的紧凑布局，在 arrival/departure 时显式执行 place/remove/compact，并把迁移成本和 gang feasibility 纳入决定。它用重排、状态迁移与控制面开销换取未来可用的连续拓扑；作者 trace/testbed 不能证明任意 workload 都值得 compact。迁移昂贵、作业不可抢占或空闲量主要来自不可避免形状时，应保留 best-fit/queueing，而不是为了指标强制搬迁。

新的逻辑放置改变，并不总意味着运行中的作业必须搬设备。[Tesserae 的受限放置策略](https://arxiv.org/html/2508.04953v1#S4.SS1)在同质资源上先匹配前后两轮的节点和 GPU，尽量让仍存续的作业留在原设备；不冲突的标签映射可消掉一部分表面变化。只有保留拓扑、分配、租户与资源资格的映射才可置换。确实要移的作业还要另计 checkpoint、传输、warmup 和停止执行的时间，不能把求解器的迁移次数代理当实际代价；当映射不可交换或预估不稳时，保留原合法放置或按已测恢复预算重排。<!-- source-family:SF-2025-ARXIV-2508-04953 -->

失败后的 restart 也不是固定常数。只按瞬时 goodput 排序会反复延后长等待 job，并忽略 checkpoint load 已经支付的成本；age key 与分解后的 restart factor 可以分别表示等待债务、productive time 和 reload overhead，再与 goodput 一起进入每轮效用。它改善的是 starvation/restart-aware frontier，不授予某套权重跨集群通用性。OAK 的 12-GPU 仿真与 4-V100 实验只支持披露 failure/load 模型；预测漂移、不可抢占 job 或硬优先级存在时，应回退显式 reservation、FIFO/DRF 或保守 restart policy。

对可重排的离线独立任务，重新加载成本还可以由运行时状态复用改变，而不只调整抢占分数：把模型、代码和依赖按用户声明的计算context常驻在worker进程中，让快设备从共享队列领取更多小批任务；初始化不再随每批重付，batch便可缩小，以减少撤回资源时丢失的在途工作。[有限机会GPU对照](https://arxiv.org/html/2509.13201v1#S6)支持这一批粒度分支，但context不是Prompt/KV，也不是中间token checkpoint或外部副作用的exactly-once保证。常驻显存、环境制备/分发、cache失效、重入队与全部失败重算都计费；不同资源规模或同时改变batch的收益不能全归缓存。任务不可重排、状态无法可靠重建或质量/总费不合时，保留较大批、完整恢复与固定专用资源，不由高机会吞吐批准在线尾SLO。
<!-- source-family:SF-2025-ARXIV-2509-13201 -->

价格波动再把这个效用扩展到跨区域的 spot 寿命与 deadline：单区域、不迁移的策略在 checkpoint 昂贵或可选区域少时仍合理；有足够 slack 的固定 gang 才可能把整组迁移成本摊回便宜资源。[SkyNomad 的受限控制器](https://arxiv.org/html/2601.06520v1)用探测与存活时间估计剩余 spot 寿命，将 cold start、checkpoint 传输/egress 费用和剩余进度的 deadline 压力一起比较，并用迟滞避免反复切换；寿命预测不是容量预约，便宜区域也必须满足数据位置和完整 gang 的可行性。Checkpoint 的一致性与恢复语义仍由 Ch35 负责，调度器只决定何时承担迁移。其保守 on-demand 回退依赖事先已知工作量、启动时间界及 on-demand 始终可用等前提，不是无条件 deadline 保证；探测、预测漂移、大 checkpoint 或很小 slack 会吃掉节省，应保留单区域 reservation/on-demand 路径并报告其真实成本。有限云实验与 trace 模拟不能证明全局最优或任意工作负载的收益。<!-- source-family:SF-2026-ARXIV-2601-06520 -->

<!-- source-family:arxiv:2609.18519v1 -->
<!-- source-family:arxiv:2609.19024v1 -->

### 从 Pod Placement 到 Workload Snapshot

单 Pod 的 Filter/Score/Bind 在成员彼此独立时最简单；gang、分布式训练或有依赖的服务若逐 Pod 决策，早到成员
可能占住资源，而剩余成员永远不可行。Workload-aware scheduling 因而需要把静态 template 与一次调度尝试的
runtime snapshot 分开：

```text
versioned workload template
→ instantiate PodGroup / dependency state
→ freeze one cluster snapshot
→ evaluate whole-group feasibility and score
→ atomic commit or reject / retry
```

同一 snapshot 避免成员在不同 cluster state 上各自“可行”，组级 commit 避免把尚未达到最小集合的计划当作成功；代价是 search
space、snapshot staleness、reservation contention、rollback 与 fairness。Template owner 决定 workload intent，
scheduler 拥有 placement attempt，resource drivers 拥有 inventory，queue policy 仍决定谁先获得机会。成员独立、
资源充足或低延迟单 Pod admission 更重要时，普通 Pod scheduling 仍合理。Kubernetes 1.36 的
Workload-Aware Scheduling v1alpha2 是实验性实现证据，不证明 dependency-heavy placement 已有完整搜索或
production fairness guarantee。

这里的 atomic commit 指本次组级调度决策，不是多节点启动的原子事务。[1.36 的官方说明](https://kubernetes.io/blog/2026/05/13/kubernetes-v1-36-advancing-workload-aware-scheduling/)中，满足 `minCount` 后，可调度成员一起进入 binding，额外不可调度成员仍可留在队列；后续组尝试失败也不会自动撤销已经绑定的成员。[Scheduling Framework](https://kubernetes.io/docs/concepts/scheduling-eviction/scheduling-framework/)又明确 binding cycles 可以并发且会失败。因此“gang 已放行”不证明镜像启动、driver prepare 或训练 world 已全部就绪；workload controller 仍须按真实成员状态协调超时、重试与恢复，不能把调度原子性升级为运行时 all-or-nothing。

抢占让出全局配额，不保证让出任务需要的拓扑域。[Kueue v0.11.0](https://github.com/kubernetes-sigs/kueue/blob/v0.11.0/pkg/scheduler/scheduler.go#L462-L485)在启用拓扑感知、分配走抢占且任务要求拓扑或队列只接受拓扑感知任务时，会在快照中模拟移除已选目标，重新计算放置，再恢复原占用。无目标时另按空集群假设推算预留需求，防止后续低优先级任务先占；这不是实际清空集群。验收应分别核配额、各域余量和真实 Pod 落点，不能把模拟放置当成已驱逐、原子预留或已绑定。<!-- source-family:SF-2025-KUEUE-4418 -->

## 从固定 Job Shape 到 Elastic Configuration Portfolio

传统 scheduler 接收一个固定 GPU request，只决定放在哪里；但 training/inference job 可能存在多个合法配置，
例如不同 replica、memory mode、batch 或 single-GPU sharing。若 workload owner 先固定 shape，scheduler 看不到
“换一种配置便可避免碎片或共置干扰”的选择。

```text
workload-declared configuration portfolio
→ feasibility under memory / topology / SLO
→ shadow-price choice across jobs
→ interference-aware placement
→ drain / checkpoint / migrate when configuration changes
→ observe actual performance and update predictor
```

这要求严格分责：workload template 声明语义等价的可选 shape；optimizer 选择 portfolio；scheduler bind devices；
runtime 实施 memory limit、sharing 和迁移。预测器不能把“可能共置”变成安全事实，migration 也必须绑定 checkpoint、
in-flight request 与 rollback。ElastiCo 的 64×A100、single-GPU configuration scope 证明的是 joint choice 的受限可行性，
没有覆盖 multi-GPU collective、predictor drift、migration failure 或 online tail SLO。固定 shape 在 distributed
collective 强耦合、迁移昂贵或 performance isolation 优先时仍成立。

放开 shape 之后，如果平台为每个候选绑卡都重新搜索 TP、DP 和流水线，预测成本本身会淹没调度收益。[Crius 把搜索分成两层](https://arxiv.org/html/2403.16125v1#S4.SS2)：先用卡型、数量等资源分配和固定的流水线阶段形成一个候选单元，平台消费单元的预计训练速度来放置作业；选中后，训练框架才在该资源与流水线约束内调试各阶段的 DP／TP。估计时分别看计算、通信及流水线瓶颈，据此缩小后续搜索。它没有消掉异构通信与跨阶段负载差，也可能剪掉最佳组合，因此要记录拓扑、可用并行配置、预测与实测差，并把调参、重启和重配置计入完成时间。若卡型单一、训练很短或合法并行形状早已固定，直接使用已验计划仍可能更省。<!-- source-family:SF-2024-ARXIV-2403-16125 -->

在可重配的分布式训练里，配额不一定要保证同一组设备，也可以保证原方案所代表的训练进度。[Rubick 的受限原型](https://arxiv.org/html/2408.08586v1#S5)保持全局 batch 不变，先以用户原执行计划和所请求的资源估计吞吐下限，再在通过显存与并行切分约束的 DP/TP/PP、ZeRO 等计划中找可达此下限、且各资源维度不超过原请求的组合；找不到就保留原分配和计划。先满足受保障作业的最低需求，再按单位资源预计增加的吞吐分配余量，是启发式次序，不保证全局最优，也不是作业完成时间承诺。64 张 A800 的实验使用抽样改造的 trace；未见配置的预测误差、checkpoint 与重启耗时应分别验收，短程 loss 对照也不证明不同执行计划逐位等价。若预测不可靠、checkpoint 迁移不安全或重新启动无法摊销，固定计划与资源配额仍然合理。 <!-- source-family:SF-2024-ARXIV-2408-08586 -->

配置组合会随负载与stack漂移，校准还可同时保存中介与最终结果：先声明配置→KV/通信等telemetry→latency/throughput的有限关系及适用scope，再将部署后的两类residual分别回写；预测对但结果错，与两者一起错，不应沉成同一条“成功经验”。[受限Koi闭环](https://arxiv.org/html/2610.24355v1#S5)让模型只提候选，容量/配置约束与joint selector决定提交，慢环再调整探索、风险带和换配惩罚。Beta计数、残差带与重复部署不自行证明因果关系、联合SLO或最终收敛；候选接近最优和长期稳定在该文仍是前提，profile替代也会失准。Telemetry、试部署、校准、搜索及冷启动/并行/退出均计费，更多探索还会侵占正在服务的容量。Scope或净收益不稳时回固定portfolio、保守headroom和原deterministic调度，不让自然语言机制或较高composite score获得迁移/质量降级权限。
<!-- source-family:SF-2026-ARXIV-2610-24355 -->

共享 GPU 上并行安排重训与在线服务时，配置还改变了新模型何时能接手，而不只改变当秒的吞吐。[MIGRator 的受限设计](https://arxiv.org/html/2407.13126v1#S4.SS1)将一个窗口内的按时请求数按旧、新模型的预测正确率分段折算：训练未完成，增加推理份额只能多处理旧模型结果；早点完成重训则让后续更多请求使用新模型，但会暂时争夺推理份额。该方案把启动后的重训视为不可中断，并从可服务时间中扣掉 MIG 实例重配与装载；预热也要先有空闲资源。折算得到的是分类任务的期望量，不是逐条正确或自回归生成的 SLO。重训收益不稳、重配难以摊销或不能停旧实例时，静态分片或独占仍有价值，平台调度也不能代替模型评估与发布批准。<!-- source-family:SF-2024-ARXIV-2407-13126 -->

Compound inference 还可能把模型质量纳入配置选择：不同 task 的 variant 并不语义等价，只有 workload owner 明确允许质量退让，资源 optimizer 才能沿 DAG 路径联合分配 latency、variant 与 MIG/MPS 配置。此时“选更多小 slice”必须与整条路径的输出质量一起验收，而不是把每个 task 的局部最优相加。[有限 GPU 对照](https://arxiv.org/html/2603.08797v1)用局部 p95 和 task-accuracy 乘积作预算代理；异质指标的乘积不是校准后的端到端正确率，局部尾延迟之和也不证明联合尾 SLO。离线 profiling、求解、共享干扰和停机重分割均有成本，逐时间点稳态试验不代表连续线上迁移，也不授自回归 LLM 或多 GPU collective 的性能。质量不可组合、需求预测失配或重配置不能 drain 时，应保留固定 variant/shape、独立端到端评价与更保守的资源预留；scheduler 只执行已批准的配置，不自行取得质量降级权限。<!-- source-family:SF-2026-ARXIV-2603-08797 -->

软评分预测器的部署，也属于调度可用性约束。远端模型服务便于独立升级，但若它也等待同一个 scheduler 分配资源，服务故障可能让恢复它自己的调度先失去必要输入。一条条件分支把能在调度进程内低成本运行的预测器随 scheduler 测试和发布，而不是为评分再次请求被调度的 Serving 服务。[LAVA 的机构说明](https://research.google/blog/solving-virtual-machine-puzzles-how-ai-is-optimizing-cloud-computing/)采用了这种 binary 部署，并在 VM 增删或 host 预期寿命到期时刷新分数缓存；这是普通 VM 系统的接口证据，不证明 GPU placement 最优。它减少网络依赖和重复预测，却把模型升级、回滚和缓存 freshness 与控制面耦合；工程上仍须绑定模型/特征与资源状态版本，不能把预测寿命当 reservation 或硬安全事实。模型不可验证、缓存身份失配或发布失败时，保留不依赖它的原 Filter 与保守 Score 路径；这是由控制面恢复责任推导的退路，不是作者已验证的任意故障保证。<!-- source-family:SF-2025-GOOGLE-LAVA-OCT17 -->

## DRA 带来的资源表达

传统 extended resource 主要表达计数。Kubernetes Dynamic Resource Allocation 允许通过 `ResourceClaim`、device attributes 和 driver 描述更丰富的设备请求与分配。

Kubernetes 1.34 的 core DRA APIs 升为 stable `resource.k8s.io/v1`，说明设备调度的基础对象已
从“Pod 消耗整数个 opaque resource”演进为：workload 声明 claim 与约束，driver 通过
`ResourceSlice` 广告设备属性，scheduler 选择 allocation，kubelet/driver 再完成 node-local
prepare。这里的核心收益是 **request 与具体 device identity 解耦**，而不是 GA 自动意味着
所有 GPU sharing 能力稳定。

此前 v1.33 beta 的 [structured parameters](https://kubernetes.io/blog/2025/04/23/kubernetes-v1-33-release/#structured-parameter-support) 已把设备广告的连续性与分配恢复分开。`ResourceSlice` 切分的是 driver/pool 的设备清单，不是设备身份或分配记录；需要完整视图的消费者按 pool 取最高 generation，再核该 generation 的分片是否达到声明数量，不把部分更新当成完整可分配清单。驱动滚更不必删除再创建这些广告对象，但齐套检查不是跨对象原子快照，广告可见也不等 `ResourceClaim` 分配、节点 prepare 或工作负载可一并恢复。进入 1.34，核心 API 的稳定也不改变这些责任边界。<!-- source-family:SF-2025-KUBERNETES-133-DRA -->

同一版本的扩展恰好说明稳定级别必须拆开：

- Core DRA 已 GA，可作为设备 claim/allocation 的基础 contract。
- Consumable capacity 在 1.34 仍是 alpha；它允许多个 claims 按 memory、bandwidth 等
  capacity share 同一设备，并要求总消费不超过 driver 广告容量。
- Resource health reporting 仍是 alpha；driver 通过 kubelet 把 `Healthy`、`Unhealthy` 或
  `Unknown` 写入 Pod/container status，提供诊断事实，但不自动定义驱逐或恢复 policy。

这条演进把 GPU sharing 从预定义 partition 再推进到多维容量分配，却引入新的 owner 和
failure modes：driver 必须准确广告/执行 capacity，scheduler 的 admission state 必须与设备
实际状态一致，health 从变化到控制动作之间还可能有延迟。MIG 等硬 partition 仍适合需要强
隔离和固定 profile 的 workload；consumable capacity 更灵活，但其隔离、计量和超售语义取决
于具体 driver。

截至 2026 年，DRA API 与具体 GPU driver 能力仍需按 Kubernetes/driver 版本、feature gate
和 device class 核验。它改善资源表达与可观测性，不自动提供 queue fairness、gang、性能
隔离或 AI-specific policy。

## 与推理 Scheduler 的边界

```text
Chapter 56 inference scheduler
  request / token / KV / iteration, millisecond scale

Chapter 63 GPU scheduler
  Pod / gang / device / node / queue, seconds-to-minutes scale
```

二者通过 autoscaling、resource requests、topology 和 metrics 连接。把 token queue 直接塞进 kube-scheduler 会产生高频耦合；让 runtime 完全看不到 cluster topology 又会产生错误 placement。

## Power Budget 是分层资源契约

只给每张 GPU 设置独立 power cap，在单租户、固定供电域中容易实施；机架、集群与租户同时受不同
上限约束后，局部调节可能让上层预算不可行。调度器需要在每个控制周期求一个满足层级 capacity、
租户 entitlement 与设备边界的可行分配，再把 setpoint 交给节点执行；budget owner 拥有约束，
optimizer 只拥有分配 proposal，硬件 telemetry 反馈下一周期。该路径用求解与控制延迟换可组合预算，
并会引入测量漂移、不可行输入与震荡；规模小或预算独立时，静态 cap 仍更可靠。作者模拟/实验支持
其算法范围，不证明任意 GPU fleet 的功耗—性能关系或生产稳定性。
<!-- source-family:SF-2026-ARXIV-2605-01837 -->

把setpoint交给设备前，还须区分“固定clock”与“只设功率天花板”：若自然负载功耗低于cap，降低cap可能尚未改变执行；固定graphics频率则直接改变所测执行区间，memory clock、CPU协作与thermal状态仍须绑定。一个[受限GPU测量分支](https://arxiv.org/html/2607.00819v1#S3)用baseline/线性与高频曲率分段解释MD和stress负载的energy-to-solution与EDP，不让低瞬时功率自动成为最低能耗或deadline合格。拟合小RMSE不证明域外最优，原含(f−ft)²的高频模型所印最优式又忽略shift条件，不能把它当通用clock求解器；LLM仍只是未来负载，不迁移其MHz或吞吐收益。Sweep/稳态与全流程计量、GPU/CPU和设施meter、全部profiling与回归都付费，board功耗不含固定node开销；profile、时钟或服务质量失配时，保独立硬cap、原频率/保守容量与可信admission，按目标workload实测完整能耗—时延前沿，而不由HPC的节能点批准AI服务SLO。<!-- source-family:SF-2026-ARXIV-2607-00819 -->

当供电容量随站点变化时，固定 GPU power cap 或停机可以守住电力上限，却可能把服务能力和排队尾部一起压垮。另一条条件分支把功率预算先变成站点可用执行配置，再以实际延迟、KV占用和队列状态调节并发/实例资源，并把这份可用容量交给跨站点请求路由；本地硬功率限制与全局请求分配是两层控制，不能只用总GPU数或平均利用率代替。

[XWind 的作者试验](https://arxiv.org/html/2605.23348v1#S4)在64张A10040GB上模拟三个风电站点，支持这种telemetry驱动的组合接口；反应式指workload控制，不代表无需功率信息或profiling。其15分钟功率轨迹为oracular并线性插值，站点间WAN延迟被忽略，本地阈值也依赖profile，因此不据此保证真实风电预测、WAN或生产P99。控制采样、实例配置、profile和跨站点协调增加成本并可能滞后/振荡；功率或服务状态不可靠时，保留保守cap、固定容量和可拒绝的admission，不以局部尾延迟收益授权超出设施边界。<!-- source-family:SF-2026-ARXIV-2605-23348 -->

还可不延后已获准请求，而在已有异构模型池间改变新流量：先由质量、权限和时延合同确定哪些请求只能去某池、哪些两边均合资格，再在各池容量约束的交集内选择分配。若实测功率从 idle 到 active 跃升、随后随 concurrency 增长趋缓，把合资格负载集中到较少实例可能降功率；但小模型不是天然等质，power target 也不能放宽请求资格。[受限 query-routing 分析](https://arxiv.org/html/2611.05148v1#S3)用工作负载均长与迭代时间 profile 估 mean residence/capacity，再映射 concurrency 到 board power；这是稳定无增长队列下的平均模型，不是长尾 SLO 或所有到达过程的安全界。负载太高时两池 headroom 收缩，可行集可能为空；目标在范围外只能报告最近可达值，不能悄悄排队并继续承诺原服务。

分配只作用于新 arrivals，原实例上的 resident 请求仍继续执行，故 power 不会瞬间降到新 setpoint，排空还受剩余输出长度控制。Profile、KV/concurrency cap、到达与长度分布变化都需重验；局部四平台校准的低平均误差，不把一周 trace 驱动的万卡模拟变成实机设施履约。原文 facility overhead/PUE 为设定，较快 board 响应也不认证 facility meter、sub-second 电力服务或输出等质；反馈纠偏还可能增加功率波动与响应时间。全部路由与 profile、idle/动态功率、驻留排空、遥测/控制及独立质量和尾延迟回归都计费；资格、容量或功率预测不可信时，回保守 cap、固定合资格 route 与可拒绝 admission，由设施侧独立确认履约，而不以“不延后请求”批准无限流量或任意降幅。<!-- source-family:SF-2026-ARXIV-2611-05148 -->

把 GPU 数量当唯一容量会遗漏供电链的四个不同 owner：设计 provisioning 决定理论上限，rack validation 证明安装边界，operational cap 留出可靠性余量，runtime scheduler 才能消费瞬时 swing。调度器应依据可用功率而非铭牌功率 admission，并保留测量延迟与降级策略；收益是提高基础设施利用率，代价是 telemetry、控制稳定性和故障域耦合。功率波动不可测或业务不能容忍 throttle 时，静态保守 cap 仍更合理。单个大规模集群的测量不能外推为所有硬件和冷却拓扑。

<!-- source-family:SF-2026-ARXIV-2605-24461 -->

统计上的功率余量，只有在负载可以按约定降载时才能转成可接纳容量。[POLCA v1](https://arxiv.org/html/2308.12908v1#S5)的受限回放在同一 PDU 下的一行机架聚合功率接近阈值时优先限制低优服务，比较两类请求的尾延迟。即使总功率守住了，承载可降载低优负载的服务器占比不够时，高优请求的 P99 仍可能越线；多装机器不保证高优服务的可用容量一起增加。接纳时要同时核负载构成、遥测和控件响应速度、两类服务的延迟限额；条件不够就退回保守的静态容量，不以调度代替机房硬保护。论文使用生产环境采集的功率迹线驱动回放，这不是已上线扩容的结果。<!-- source-family:SF-2023-ARXIV-2308-12908 -->

即使机房总功率有余量，某台服务器仍可能因为所在冷却通道、供电行或本机进风温度而不适合放置新负载。这些约束未必边界重合，候选位置必须同时可行。[TAPAS 的受限部署](https://arxiv.org/html/2501.02600v1#S4)还把**放置之后能调什么**带进选择：运营方可以为自管推理实例改路由或实例配置，却不能假设对不透明的租户 VM 有同样控制权。为后者保留更冷的位置，在同一物理域保留可调实例，才有机会在故障或热峰时通过调整可控负载腾出余量。设施硬保护和紧急限功率是另一道边界，不授运营方任意改变租户模型的权限。

这样做依赖站点拓扑、负载与温度预测，也要计入为路由或重配付出的排队、模型重载和可能的质量成本。该研究把局部实机与更大范围仿真分开，不能用仿真超额部署比例替代现场的冗余或保护验收。预测、可调权限或回退能力不足时，仍保守放置、留静态余量，必要时拒绝接纳。这里拥有的是机房内放置/接纳的可行性；实例内的热状态和调度时序见[第 56 章](../part-05-inference-system/56-inference-scheduling.md#thermal-headroom-是带时间常数的-capacity)，规划侧的可部署容量见[第 70 章](70-cost.md#installed-power-不是可部署-ai-capacity)。
<!-- source-family:SF-2025-ARXIV-2501-02600 -->

### 从削峰响应到 Grid-responsive Compute

只把功率当容量上限，在电价和供电条件平稳时足够；MW 级 AI/HPC 负载接入电网后，能源可用性会在秒级到小时级变化。Scheduler owner 需要把 job deadline、checkpoint/elasticity、设施安全边界和 grid signal 分成不同时间尺度，由三层 controller 决定降频、迁移或延后，而不是让电网直接控制 workload。收益是把 compute 变成可验证的柔性负载，代价是吞吐损失、控制复杂度与 SLA 风险；信号丢失或 safety island 触发时必须回退本地安全功率。exact-v1 只支持 GridPilot 披露的 cluster/grid interface 与实测环境，不证明任意数据中心或电网均有相同收益。<!-- source-family:SF-2026-ARXIV-2605-26384 -->

柔性负载的验收位置还要与执行位置分开：GPU board cap 只改变 IT 侧功率，冷却、泵、风机与固定设施开销使同样的 IT 降幅未必成为同样的 facility-meter 降幅；使用负载/温度相关 PUE 的调度器只能提出设施侧履约估计，实际承诺仍需外部计量与独立验收。GridPilot 的有限原型把慢速 host/cluster 决策与独立于 Python supervisor 的实时 C dispatch 路径分开，但 100Hz 观测与条件性的实时线程 liveness 不认证 200Hz 控制的硬 deadline；90次合成触发中的最大101.1ms也不是严格sub-100ms保证。bursty跟踪误差超出其5%带不能因改称diagnostic而当作通过；MW级PUE/碳强度回放亦不是实测冷却或真实电网资格。遥测、隔离core、cap生效/settling、冷却校准与未来资源重配全都计费；外部meter、信号或延迟条件不可靠时，保留本地保守cap、静态容量与可拒绝admission，不以board响应、模型减碳或少量成功触发批准设施履约。<!-- source-family:SF-2026-ARXIV-2605-26384-supp -->

### 共享 Power Cap 会把独立训练 Job 耦合成相位系统

两个训练 Job 即使没有通信，也可能在共享功率上限下相互影响：一方进入高功耗 phase 后触发 throttling，改变另一方的 step duration，长期反馈可能让 phase 锁定并放大尾部。Scheduler 不能只把平均功率相加，而应观察 phase、throttling、step-time 与 cap event 的联合 trace，再决定错峰、功率配额或隔离。

错峰可降低同步峰值，却可能延长单 Job 完成时间；动态 cap 又会增加控制振荡。负载低、功率 headroom 足或硬件隔离时，普通 bin packing 仍成立。作者的共置实验只证明特定模型、GPU 与 cap 设置下的 coupling mechanism，不是任意集群的固定现象。

<!-- source-family:SF-2026-ARXIV-2607-19638 -->

## 可回收资源需要 Lease 与 Reclaim Protocol

机会型 host/member 资源若只有“可用/不可用”标签，回收会在 checkpoint、网络迁移和流量切换之间制造竞态。更完整的契约包含 lease、成员身份、目标网络、reclaim notice 与 deadline；scheduler 负责选择目标，workload controller 负责 checkpoint，traffic owner 负责连接排空。收益是利用闲置资源，代价是恢复状态、控制面消息和尾延迟增加；短任务或不可迁移状态仍应使用保留资源。现有证据支持一种 voluntary resource protocol，不证明跨集群回收天然无损。

<!-- source-family:SF-2026-ARXIV-2605-28872 -->

### Reclaimable Sharing 需要 Entitlement 与 Interference 的联合 Assurance

静态配额易解释却降低利用率；可回收共享允许借用空闲 GPU，但调度器必须同时追踪 entitlement deficit、reclaim latency/preemption risk 与 colocated interference。借用者拥有可撤销 lease，不取得永久容量；归还路径与受影响作业的 SLO evidence 必须先于更高 oversubscription。<!-- source-family:SF-2026-ARXIV-2609-16682 -->

要把这项借用做成可核账的服务，还须区分**计入预算的占用**和**不计预算的机会回填**。在 [Ai2 的调度实践](https://allenai.org/blog/impactful-scheduling)中，前者按回看窗口的实际占用相对已分配 GPU 时间排序，用量记账，并在作业声明的最短有效运行期内不抢占；期满仍可继续，是否让出取决于当前排序。零保护期的回填不扣预算，但随时可被回收；只有可恢复的作业才适合被自动重排。衡量交付时按小时以 `min(实际需求, 预算)` 作分母，再与总设备占用率和恢复成本并列，才不会把空置团队预算或可随时收回的 GPU 时间当成同一种承诺。该机构的 30 天前后观察不是随机对照，也不保证更大 gang 更容易凑齐或会话状态可恢复；恢复条件不明时，保留硬配额或更保守的借用。<!-- source-family:SF-2026-AI2-IMPACTFUL-GPU-SCHEDULING -->

预测式 reclaim 提高利用率也会放大误判、checkpoint 成本和性能干扰。模型置信不足、作业不可安全抢占或集群差异超出校准范围时，应回退硬配额、隔离 placement 或保守 headroom；作者结果不能提供通用 oversubscription 比例。

## 可编程策略与等待时间：优化仍受执行资格约束

预测、借用与功率控制扩展了可选策略，但不会把策略提出者变成执行或承诺的最终owner。最后分开两个问题：谁能修改实际调度动作，以及在什么假设下才能给出等待估计。来源补充记录在章末，具体限制仍随正文保留。

语义控制器不应直接进入 kernel hot path。一个有界分支先由人和 verifier 发布已验证策略库，运行时 Agent 只能选择 `policy_id`，内核再通过范围检查执行已有动作；reasoning plane 拥有 proposal，kernel owner 保留 execution authority。它用有限策略空间换安全与常数级切换，无法处理库外情形；策略不足或 selector 不可信时，应回退固定 scheduler，而不是允许模型生成任意 kernel 行为。

<!-- source-family:SF-2026-ARXIV-2609-12276 -->

### 等待时间界必须绑定稳定性与分布假设

多租户 GPU admission 不能只依据当前空闲卡数。对同时消耗 GPU、显存、带宽或拓扑的 workload，应先用 vector packing 估计有效 server count，再判断到达率与服务分布是否处于稳定区；只有稳定且模型假设可接受的队列，才有资格给出等待界。unfeasible workload 应触发重配置、降级或拒绝，而不是输出看似精确的 ETA。

队列模型以可解释 bound 换来分布、独立性和服务时间假设；M/G/k 或 stochastic domination 的理论结果不等于生产 SLA。系统应持续用观测校准假设，在 burst、相关失败或资源碎片超界时撤销 bound，回退保守 admission 与实测 percentile。

长期稳定只说明某个模型下队列不持续发散，不等于每个请求都有固定最大等待，更不自动保证平均等待有限。要承诺均值、高分位或逐请求deadline，必须分别检查相应矩条件、尾部分布或确定性资源界；必要时通过reservation、超时拒绝或显式降级保护承诺。不能用一个平均利用率低于1的数字代替这几种不同结论。

<!-- source-family:SF-2026-ARXIV-2607-28223 -->

## 从机制演进到系统设计

GPU scheduler 最初按卡数和显存做 placement；异构 accelerator、MIG、拓扑与动态并行出现后，资源必须表达 capability、locality、sharing mode、health 和可重配置成本。调度器选择 placement，runtime 决定算子和通信，二者通过可验证 profile 交接，而不是互相猜测。

更精细的 typed resources 提高利用率，却增加碎片、reconfiguration latency、profile drift 和 fairness问题。capability 不可验证、拓扑快速变化或隔离要求严格时，应回退整卡、静态 pool 或保守 quota。理论可放置不等于满足训练/推理 SLO。

## 本章在知识树中的位置

本章建立 GPU scheduling 的稳定问题模型。下一章用 Volcano 映射 batch/gang/queue 机制，再用 KAI 观察 AI-native queue 与 GPU sharing 的另一种工程组合。

## 自检问题

1. 为什么 GPU count 相同不代表节点等价？
2. Pod placement 可行为什么不代表 gang 可行？
3. capacity fragmentation 与真实空闲量有何不同？
4. Gang、queue 和 fairness 分别解决什么问题？
5. MIG、time-slicing 与 continuous batching 为什么不能混为一谈？
6. 推理 scheduler 与 GPU scheduler 的时间尺度有何不同？
7. 为什么 DRA core GA 不等于 consumable capacity 与 health policy 都已稳定？
8. 为什么 installed capacity、topology-feasible capacity 与 useful capacity 不能混为一谈？

## 小结

GPU scheduler 的任务不是简单填满设备，而是在设备/拓扑硬约束下形成可执行 workload，并维持长期公平与可接受抢占成本。上例还留下一个不能由逐 Pod 打分回答的问题：8 个训练成员已具备各自候选，怎样在不押注剩余成员一定能放下的情况下推进整组？[第 64 章](64-volcano.md)以 Volcano 的 PodGroup、Queue、actions 和 plugins 说明这个决策如何落地。

## Review notes

- `SF-2025-KUBERNETES-133-DRA` — [v1.33.0 ResourceSlice/ResourcePool](https://github.com/kubernetes/kubernetes/blob/v1.33.0/staging/src/k8s.io/api/resource/v1beta2/types.go#L41-L57) 与 [1.33 官博](https://kubernetes.io/blog/2025/04/23/kubernetes-v1-33-release/#structured-parameter-support)；限 beta 广告对象、完整视图和滚更，不推 claim/prepare 恢复或其他 gate。未跑集群，独立写后见 [W17](../../papers/2025/weekly/2025-W17/README.md#6-复核)。

- `SF-2025-KUEUE-4418`：[W12 确版证据](../../papers/2025/weekly/2025-W12/_sources/EVIDENCE.md#kueue-v0110拓扑感知抢占与快照)、[#4171](https://github.com/kubernetes-sigs/kueue/pull/4171.diff)与 [#4418](https://github.com/kubernetes-sigs/kueue/pull/4418.diff)。仅采模拟占用和放置复算，不认定已驱逐、已绑定或线性化提交；未运行调度回归。

- `SF-2026-AI2-IMPACTFUL-GPU-SCHEDULING` — [Ai2 原文，2026-10-09](https://allenai.org/blog/impactful-scheduling)，Budgets、Fair-share、Scheduling contract、Results/Challenges。只采用预算内保护/记账与机会回填分账、按需求封顶的交付率；真实观察、人工构造模拟和恢复成本不可混为单个线上收益，未复现。

- `SF-2025-ARXIV-2509-15940` — Singer，Daily2025-09-23补Sep22；exact-v1§2–7/A/B/E/I必要域，2+2+2=6。仅DP/PP交叉组spread、profile依赖affinity与真实rank映射，保H800/L20反侧、局部通信变好而compute变慢/solver和reserve费用，不采1.67x为吞吐、通用10.6%或已实现failover。必要Source已Sartre R8通过，具体owner/原三项纯PRE已R17通过；root本轮fresh窄授后原段及本人注已实际保存，Sartre R21唯一实际非writer POST通过，指定窄位生效释放，不授DAY。未核代码、全部像素或复现。

- `SF-2025-ARXIV-2509-13201` — author18，Daily2025-09-18补Sep17；[exact-v1](https://arxiv.org/html/2509.13201v1)§4–6/8、T1/2与Figs4–7正文图注必要，2+2+2=6，常驻状态/小批失效预算差额深入。保受控20GPU/SmolLM2/FEVER条件、pv5 batch与淘汰顺序混杂、异资源98.1%非cache因果；precision/长度/质量parity/SLO未披露，不采token续接、exactly-once、生产保证。未核图全部点/实现或复现。

- `SF-2026-ARXIV-2610-24355` — Daily2026-10-21、Oct20窗；[exact-v1](https://arxiv.org/html/2610.24355v1) §4–7必要，2+2+2=6。仅scope的中介/结果残差与proposal/selector分权；保同源非因果、近优/收敛Assumptions、真实/模拟分账及全费。root R-A16/独立R113必要Source、actualowner、完整PRE通过，已原样真实保存并自读完整直接两侧/本人注，非writer实际写后复核R117已通过并生效释放，仅行政同步；未核代码或复现，不预日级。

- `SF-2026-ARXIV-2605-26384-supp` — Daily2026-05-28补May27；作者与独立reader实际[GridPilot v1](https://arxiv.org/html/2605.26384v1)§3–7必要机制/评价及反侧，2+2+2=6 meter/control边界差额深入。仅GPUboard执行与facilitymeter验收、慢决策/独立dispatch分责；保3V100/90synthetictrigger、max101.1ms非strictsub100、100Hz观测/conditionalFIFO liveness非200Hzharddeadline、bursty11.08%/MWsyntheticPUEreplay/E5仅design及全费，不授设施履约/真实冷却减碳/TSO资格。未核artifact/复现，不扩法规；root授原family段后/共享PowerCap前本单段及本人note，实际POST见本日SUP/REVIEW，不预DAY。

- `SF-2026-ARXIV-2605-26461-supp` — Daily2026-05-28补May27；作者与独立reader实际[v1](https://arxiv.org/html/2605.26461v1)§5–6与[current-v2（10月2日提交，非公开日）](https://arxiv.org/html/2605.26461v2)§4–8/T2–7必要安全修订，2+2+2=6。仅process-wide preemption barrier与surviving-GPU/application-state恢复资格；保旧SIGKILL充分性未证、RoF单独multi-stream继续、9MMU/5SM有限fault与device reset outscope、metadata/standby全费，不把Oct新增实现/试验倒灌May或授exactly-once/对抗隔离。355ms outage与H100 catchup不合并，未核代码/复现；root授原fault-domain两段后/portfolio前本单段及本人note，实际POST见本日SUP/REVIEW，不预DAY。

- `SF-2026-ARXIV-2605-23255` — Daily2026-05-26补May25；[Parsimonious preemption exact-v1](https://arxiv.org/html/2605.23255v1) §1.1–3.3/5/6必要，2+1+2=5，completion/preemption联合条件界具体差额深入。保allavailablet0/knownrates/underpredict、overpredict g/reset、m10n100 synthetic/heuristic与workmilestone非durableckpt；不搬未采用malleable证明，不授GPU迁移费用/LLM SLO。reader必要Source/actualowner/逐字PRE通过，root授一段及本人注，指定reader已实际重读保存正文、完整直接两侧与本人注，唯一非writer POST通过，窄位生效释放；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2610-23072` — Daily2026-10-20窗Oct19；[exact-v1](https://arxiv.org/html/2610.23072v1) IV-A～E/V校准/VI-A～E/VII必要原域由core非笔记作者实际独核，2+2+2=6，落实差额定点深入。仅增校准人口边际覆盖≠adaptive profile条件deadline及同步交还全费；时序条件未证明是评阅推断，不冒称论文定理。保宽MLP反侧、LLM无共置SLO、batched非全控制尾部、固定profile/独占回退。root已授本单段/本人note窄写；作者已实际顺读完整新增/直接两侧/本人note，root随后实际非writer POST通过；本人note已行政同步，本窄位释放，未核代码或复现，不授DAY。

- `SF-2026-ARXIV-2610-23086` — Daily2026-10-20窗Oct19；exact-v1 II–IV/TableI–II必要原证实际独核，2+1+2=5。systems作者必要Source由oct20_author_resume非作者通过；实际当前SM sharing/Mosaic/Beaver两侧比较，仅加same-SM监督分母、双方operator连续输入及窗口进度条件。保util/MLP等效反侧、Llama不同人口/适应、批查询摊销与profile全费；非硬隔离/真实scheduler SLO或实现复现。root授Ch63新内容窄写，oct20_author_resume保存两段及自身注，已实际完整顺读新增/直接两侧/本人注，root已真实非writer POST通过，指定新增位释放，不授DAY。

- `SF-2026-ARXIV-2604-08451` — [exact-v1](https://arxiv.org/html/2604.08451v1) III、V-B1、VI-A–C；仅fixed-MIG-profile与cache-coherent-host-spill容量/性能折中。保GH H10096GB/CUDA12.4/driver550.54.15、Llama3Q8与FP16配置不合并、FAISS短burst/性能policy权重α反侧、共享power/C2Clink与全部spill/校验费；不授普遍速度、全能耗、租户安全或时序保证，未核代码/复现。

- Daily `2026-10-08`：`SF-2026-ARXIV-2610-07504`，[Mosaic v1](https://arxiv.org/html/2610.07504v1) §4–7；kernel interference→request budget admission与mode选择，四类GPU predictor/仅H100 scheduler分账。同stream priority、未显式功率降频、MobileNet尾部越目标与profile成本近正文，不授worst-case deadline或隔离安全。

- `SF-2026-ARXIV-2604-22509`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.22509v1) §2.3、§4.1–4.5、§5.1/5.5、§7；Daily 2026-04-27。只吸收租户私有效用与运营方私有物理约束通过持续重议接口分权的条件分支。8–23% 属作者 trace/profile 模拟及其同租户 autoscaler/预算对照；高重配置成本可退近 FCFS，不作生产 SLO、strategy-proofness 或 privacy 保证。未复现实验，待独立写后与整日 Gate。

本章只定义通用机制，不绑定具体 scheduler。自检答案回填增加了从 installed capacity 到 useful capacity 的约束收缩链，说明 GPU 调度为何是平台控制面的核心问题。它承接第 60 章的 training gang、第 56 章的 inference state，并为第 64～65 章提供统一比较坐标。

Primary-source 与官方入口：

- Kubernetes scheduler: https://kubernetes.io/docs/concepts/scheduling-eviction/kube-scheduler/
- Kubernetes Scheduling Framework: https://kubernetes.io/docs/concepts/scheduling-eviction/scheduling-framework/
- Dynamic Resource Allocation: https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/
- Kubernetes v1.34 DRA GA: https://kubernetes.io/blog/2025/09/01/kubernetes-v1-34-dra-updates/
- DRA consumable capacity: https://kubernetes.io/blog/2025/09/18/kubernetes-v1-34-dra-consumable-capacity/
- DRA resource health: https://kubernetes.io/blog/2025/09/17/kubernetes-v1-34-pods-report-dra-resource-health/
- NVIDIA Slurm topology-aware scheduling simulation（Official Engineering Evidence）:
  https://developer.nvidia.com/blog/?p=117052
- Dominant Resource Fairness: https://www.usenix.org/conference/nsdi11/dominant-resource-fairness-fair-allocation-multiple-resource-types
- ElastiCo（elastic configuration portfolio 与 interference-aware placement；Status: Experimental）:
  https://arxiv.org/abs/2608.07971

### Daily integration evidence trace

#### Source-specific Review notes

- SF-2026-ARXIV-2606-25098: `arXiv:2606.25098v1`; exact-v1 URL=`https://arxiv.org/html/2606.25098v1`; Method=`https://arxiv.org/html/2606.25098v1 — §3 Architecture for Power-Flexible AI Infrastructure`; Evaluation=`https://arxiv.org/html/2606.25098v1 — §4 Experimental Demonstration; 5 Grid Services; 6 Geo-Load Shifting`; Non-proof=`130 kW GPU cluster 与展示的 dispatch/geo shift 不证明 hyperscale、所有训练 checkpoint 或数据主权条件；telemetry/model 失准时回退静态 power cap 和 locality policy。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-26341**：Primary `arXiv:2606.26341v1`；Method `https://arxiv.org/html/2606.26341v1 — §Many Problems One GPU batching and nonlinear-optimization execution design`；Evaluation `https://arxiv.org/html/2606.26341v1 — §GPU scaling experiments across problem families`；未证明边界 `https://arxiv.org/html/2606.26341v1 — §Only disclosed nonlinear solvers/problem shapes; no cluster-level scheduling or isolation proof`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-06—08）

- `SF-2026-ARXIV-2601-04071` — Daily `2026-01-09`；[Hummingbird exact-v1](https://arxiv.org/html/2601.04071v1) §4.2–4.4、§5、§6.1–6.3。原6分因sharing合法执行粒度缺口深入受影响证据，只采用PTX/grid splitter、profile/tick有限队列、bubble consolidation与unsupported原路径分责。A10080GB/SXM4、CUDA12.6/禁DVFS、INT8 llama.cpp与BurstGPT replay/有限LP workload、exclusive P99 TTFT/TPOT合同，不授任意硬抢占、闭源库皆可拆、无条件400µs或生产SLO；LithOS为作者重建非原artifact。未运行代码或复现；root必要原源/owner写前通过，jan01_v3实际顺读正文、前后邻接与源注，非作者POST通过（此次POST不冒称重读root已核原源）。

- `SF-2026-ARXIV-2601-07600` — Daily `2026-01-14`；[Peformance Isolation exact-v1](https://arxiv.org/html/2601.07600v1) §III、§IV-A–C/Alg1、§V-B–D。原2+2+2=6，设计反证受影响内容深入；仅采用 compute partition 与 power/frequency 压力、有限 IMS profile 与 deadline 权限分账。作者以1000次中最差5次均值初估、提高直至超时、退回并检验3×1000次，是有限稳定频率测试而非 WCET。A10040GB/CUDA12.1/PyTorch2.4.1 与 Jetson Nano/AGX/JetPack6.2/TensorRT 的六个 ImageNet 分类模型配置不同，AGX同时改变功率及带宽；未测分类 accuracy、LLM/KV/Serving SLO，precision/warmup/输入分布/重复置信区间 Not Disclosed。不采用 exclusive-SM、MIG 保证或单变量功率因果外推；未运行代码/复现。root 实际必要原源与当前 owner 写前通过，并实际顺读正文、前后邻接与源注，非作者 POST 通过。

- `SF-2026-ARXIV-2601-06520` — Daily `2026-01-14`；[SkyNomad exact-v1](https://arxiv.org/html/2601.06520v1) §4.1–4.7、§5、§6.1–6.2.5。2+2+3=7，仅采用固定 gang 的 spot 寿命/迁移开销/egress/deadline 效用分账与条件回退，不承担 checkpoint correctness 或无条件 deadline/最优保证。AWS Qwen3-4B/14B，4L4/8A100/4A10G，30h工作/45h截止、100/500GB checkpoint、6min cold start；GCP H100 14day 与 AWS V100 trace 模拟20jobs不冒充生产承诺。无 slack 全回退、单 region 无选址增益、区域数收益饱和、大 checkpoint 反侧保留；headline 10% 不能覆盖部分11/12%结果，地理 eligibility 非法规合规认证。精度、训练 batch 与完整质量/成本未披露，未运行实现/复现；root 必要原源与实际 owner 写前通过，root 已实际顺读正文/前后邻接/末注，非作者 POST 通过，日级 Gate 待验。

- `SF-2026-ARXIV-2603-08797` — Daily `2026-03-12`补遗漏；[JigsawServe exact-v1](https://arxiv.org/html/2603.08797v1) §3–5/7、Eq1–14。2+2+2=6，质量非等价 variant 与 DAG/GPU配置差额深入；PAS与局部p95仅代理，逐点稳态不授线上迁移，自回归LLM/多GPU仍未覆盖，profiling/求解/停机费用近文。mar12_independent_continue 非作者必要 Source/date/actual owner/逐字 PRE 通过，root 窄写单段与本人末注；非写入者实际顺读完整局部及末注、回对原证与逐字 PRE 的 POST 通过，窄锁释放。未核全图、代码或复现，不授 DAY。

- `SF-2025-GOOGLE-LAVA-OCT17` — Daily `2025-10-18`补Oct17；[Google原机构披露](https://research.google/blog/solving-virtual-machine-puzzles-how-ai-is-optimizing-cloud-computing/)必要L111–151/原Oct17日期及身份，旧有效Blog采用域复用，不冒全部paper/实现或复现。2+2+2=6因控制面部署依赖/cache具体gap深入；只采用能低成本在调度进程运行的predictor随binary发布与VM增删/预期寿命到期刷新。原普通VM接口证据非GPU placement最优，model/feature/resource版本回归与保守Filter/Score退路为工程推断，非原作者任意故障保证；不采9µs/780x、NILAS生产与LAVA/LARS模拟混合或全球首发。root本日独核§2必要Source/唯一owner/最终逐字PRE通过；作者本次仅一段与本人note，root非writer实际完整正文/邻接/末注POST§4通过并释放窄锁，实际整合1非DAY/FINAL；作者只行政同步既成结果，未改机制正文或他注。

- `SF-2026-ARXIV-2605-23348` — Daily2026-05-26补May25；[XWind exact-v1](https://arxiv.org/html/2605.23348v1) §4/Alg1–2、§5.1–5.4/T1、§7，2+2+2=6，site-local容量控制接口具体差额深入。64A10040GB/TP2/Llama3.1-8B/3emulatedsites，保oracular 15min power/线性插值、忽略WAN与profile依赖；不授真实预测/生产P99或全路径控制保证。指定reader必要Source/actualowner/逐字PRE通过，root授本两段及本人注，指定reader已实际重读保存正文、完整直接两侧与本人注，唯一非writer POST通过，窄位生效释放；未核实现/复现，不预授DAY。

- `SF-2026-ARXIV-2611-05148` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.05148v1#S3)，2+2+2=6；sole S93必要/实际gap深入/S94完整PRE；仅已qualified新流量两pool容量交集与resident排空，保mean稳定队列非tail/qualityflex外部假设、四平台NVML实测-v-万卡trace sim、board-v-facility/PUE设定、PID均误差降但SD/t90反退与全费，不授grid资格/16%万卡实机。作者亲读实际完整双肩接受窄SAVE/fullselfread，sole实际POST只据后到本日记录，不预I/DAY；未核实现/复现。

- `SF-2026-ARXIV-2611-04057` — Daily2026-11-05窗Nov04；2+2+2=6；root R85 exactv1 §2/3/4.1/4.4/6必要与预测/placement实际gap深入；历史snapshot随artifact冻结、coldstart与失败无偏好/容量bind分权，保attempt容差非ranking/GPUhour、heldout硬件退与featureparity未闭/3%估算和全费。作者实际读当前完整双肩及相邻交接接受唯一完整PRE；未核代码/实现或复现，窄SAVE/fullselfread后root sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2607-00819` — Daily2026-07-03补Jul02；exact-v1§2–5及仅Eq2→3具名代数核验，2+1+2=5，same sole R45 Source。仅device frequency-v-cap与baseline/nonlinear-regime profile差额深入，保f²=ft²+W0/a2条件而不采用缺shift最优式；只MD/stress硬件机制，LLM future不外推。三repeat/100ms/稳态-v-nodebaseline、CPU与全费保；未核artifact/复现，same sole R48完整PRE通过，root指定窄位许可后作者实际SAVE/完整受影响段自读，actualPOST待same sole。

- `SF-2025-ARXIV-2511-18906` — Daily2025-11-26补Nov25；exact-v1§IV–VI/Alg1–2，2+1+2=5，MIG合法索引与无迁移dry-run具体gap深入。仅profile接纳/碎片增量，保100A100/四合成分布/500次与拒绝即丢弃、skew-big反侧/枚举与重配全费；不采10%普遍收益、生产driver/runtime、模型吞吐/尾SLO或隔离保证。未核代码/复现；same sole完整PRE与实际POST仅以后到真实记录为准。

- `SF-2025-ARXIV-2512-12615` — Daily2025-12-17补Dec16，2+2+2=6；R141/§118 exact-v1§4/5/6.1/6.2LLM与micro/6.3/6.4/7必要标准，host-device权限/净费反侧受影响域复用，仅受限policy→warp聚合/eventualmap→trusteddriver enforce gap深入。保Linux6.15/NVIDIA实现/可信加载TCB、GPTOSS-MXFP4-5090超售decode4.8×但prefill−13%、QwenFP8-100并发与双租户.2RPS分母、空hook.2%非完整费/策略可退；不采任意native安全/强一致/跨vendor/普遍SLO，未核源码/运行复现，Source/PRE/SAVE/selfread/solePOST各按实际。

- `SF-2025-ARXIV-2512-16099` — Daily2025-12-20补Dec19；2+2+2=6，R29 exact-v1 IV-A–E/V-A–E标准充分，仅MIG合法布局→重排/offload共用传输预算gap深入。保4A10040G/OPT-Bloom/filteredBurstGPT-Poisson、wait+execution定义/precision与尾SLO缺披露及完整费用；未核KV/session迁移实现或复现。完整PRE/实际SAVE/selfread/solePOST依本日真实记录，不预签。
