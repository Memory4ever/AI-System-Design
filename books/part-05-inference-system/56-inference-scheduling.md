# 第56章 推理调度

**Knowledge Tree:** Part V Inference System：为什么推理是 AI Infra 的核心战场
**Stable Knowledge Node ID:** `INFER-SCHEDULING`
**Legacy Chapter:** Ch52
**Status:** 本版定稿

**Roadmap Intent:** 如何在吞吐、延迟、公平性、成本之间取舍。

## 本章要回答的问题

为什么 LLM 推理调度不是简单的请求队列？调度器到底在调什么：请求、token、GPU、KV Cache，还是成本？为什么每一种加速技术最终都会改变调度器的状态空间？

本章的核心判断是：**推理调度不是单一优先队列，而是一组跨时间尺度的决策：admission 决定是否承诺服务，iteration scheduling 决定下一轮 token work，routing/placement 决定计算与 KV 在哪里，autoscaling 决定未来 capacity。**

上一章已经说明，[P/D 分离](./55-pd-disaggregation.md)把阶段干扰换成两池容量与一条状态交接路径，却没有替我们决定下一次请求该交给谁。本章沿着一次请求继续追问：能否接纳，接纳后每轮推进多少，状态放在哪里，以及容量不够时怎样退让。先建立单 engine 的时间与显存账，再扩展到模型选择、稀疏专家和多阶段任务；这些扩展是在不同约束下增加状态，并不是要求每套服务都实现全部控制器。

## 调度对象从 request 变成 token state

普通 Web 服务调度通常看 request。LLM Serving 不能只看 request，因为一个请求会持续生成很多 token。

FIFO 并没有因此失效。请求短、长度相近、显存宽裕时，先来先服务能保持顺序、少做预测，也便于排查故障。变化在于：生成何时结束事前未知，已运行请求的 KV 还在增长，多个请求又共享同一次模型执行。让一个新请求越过队首，不只是改变它自己的等待，也会改变整批执行时间和其他请求未来能否扩容。因此调度器必须同时描述“还欠多少工作”和“已承诺多少状态”。

调度器需要理解：

- 请求处于 Prefill 还是 Decode。
- 已经生成多少 token。
- 还可能生成多少 token。
- KV Cache 占用多少显存。
- 是否共享 prefix。
- 是否正在 speculative verification。
- 是否需要跨 worker handoff。

这意味着 LLM 调度对象是“带 runtime state 的 token generation process”。

一个完整 Serving 系统通常同时存在四层决策：

```text
admission control      请求是否可以进入，是否有 SLO 与 memory budget
iteration scheduling  下一轮执行哪些 token work
routing / placement   请求、KV 与 model workers 放在哪里
autoscaling           未来需要多少 workers 和哪类 capacity
```

只优化其中一层，可能把瓶颈推给下一层。例如 iteration batch 很满，但 admission 让长请求无限排队，系统吞吐看起来很好，用户 SLO 仍然失败。

## 目标函数不止吞吐

调度器至少要平衡四个目标：

`Latency`：`TTFT` 和 `TPOT` 要可控。

`Throughput`：GPU 上要尽量有足够 batch，避免空转。

`Fairness`：长请求不能永远占资源，短请求也不能被无限延迟。

`Cost`：单位 token 的 GPU 时间、显存占用和能耗要可接受。

比较两套调度策略时，先按[第42章的 goodput 口径](./42-what-happens-during-inference.md#throughput-与-goodput)问：同一流量与质量门槛下，每秒完成了多少满足适用延迟目标的请求？若两者使用的资源不同，再用同一达标数除以各自分配的 GPU·秒。前一个数说明服务交付速度，后一个数说明资源效率；都不能替代达标率。

这些目标会冲突。为了吞吐攒 batch，会增加等待；为了低延迟小 batch，会降低利用率；为了公平打断长请求，会增加状态管理成本。

因此先定服务合同，再比较策略：TTFT 约束首 token，TBT/ITL 约束相邻输出间隔，平均 TPOT 则不能直接证明每一间隔都达标；完成时间、消费者缓冲允许的进度包络又是不同合同。报告达标率时，请求人口必须包括被拒绝、取消和未完成项；报告单位资源 goodput 时，失败工作消耗的资源也不能从成本账中消失。下面的分支只有在使用同一质量门槛、请求人口和时间口径时，才构成可比较的取舍。

逐间隔达标还会受发布动作本身影响。在相同生成轨迹上，把已生成的 token 留在缓冲区，踩着相邻间隔的截止点才交付，可以让测得的 TBT 更平顺，却延后消费者真正看到内容的时间。把有一次违约的整个请求归零，还可能让中途放弃在评分上更划算。[受限的 Smooth Goodput 对照](https://arxiv.org/html/2410.14257v1#S4.SS2)因此用同一请求起点确定逐位置期限，让已交付内容积累进度，并用最大迟到惩罚而不是让后续追上抵消此前的违约。最大迟到与累计等待不同，采用时还需声明全提前的零下界、服务端生成与客户端交付时钟，以及消费者缓冲与阅读速度假设。仍应一并报告原 SLO、完成／取消人口和已耗资源，个别负载下较好的分数不能替代真实用户体验。 <!-- source-family:SF-2024-ARXIV-2410-14257 -->

## 一个冲突小例子

当前有两个请求：

| Request | Queue age | Prompt tokens | Deadline | Prefix hit |
| --- | ---: | ---: | ---: | ---: |
| A | 100 ms | 4000 | 800 ms | 90% |
| B | 20 ms | 200 | 200 ms | 0% |

为使这个示例可算，假设表中 Deadline 都是从各自到达起算的首 token 预算；此刻 A 还剩 700 ms，B 还剩 180 ms。若命中部分确实有效，A 仍需新算约 400 个 prompt token，B 为 200 个；但 A 还可能要恢复 3600 个 token 对应的远端 KV。这个换算只说明输入工作，不知道所在设备、传输与整批成本时，仍不能算出谁应先运行。

只按 prefix reuse 会偏向 A，只按最早 deadline 会偏向 B，只按 arrival time 也偏向 A。正确 policy 取决于预计剩余 Prefill、可用 KV、Decode load 和两者 SLO，而不是某一个字段。

FCFS 保护到达顺序，shortest-estimated-work 偏向尽快释放资源，EDF 偏向最早到期；三者分别回答不同问题。可以先排除不满足资源和状态资格的候选，再以 deadline、预计工作量与 aging 排序。若两者已无法同时兑现，应明确拒绝、降级或说明等待，不以调整优先级伪装出不存在的容量。

Scheduler 应记录选择理由与 counterfactual signals，否则线上只能看到结果，无法解释 fairness 或 tail regression。

先做一个能反转选择的简化：两条请求此刻都已就绪，到可见首 token 的剩余阶段共用一个不可并行的执行位；假设 A 要 `120 ms`、B 要 `60 ms`，不是从 token 数推出来的。若 A 先跑，B 恰好用完 `180 ms` 余量；若起始再增加一次不可重叠的 `10 ms` 开销，B 就得等 `190 ms`。换成 B 先跑，B 在 `70 ms`、A 在 `190 ms` 可见，仍分别满足 `180 ms`、`700 ms` 的预算。若 B 状态还不可读，不可仅凭 deadline 派发；若 A 的远端载入能与 B 并发，则应重画关键路径。这题要分开的，是预计时钟、资源资格和执行机会。

### 平均服务时间没变，为什么还要多等？

刚才只给 A、B 排了一次先后。若请求不断到来，先保留一个简单的基线：一个执行位，按到达顺序服务，开工后不抢占。想象在随机时刻推门进来，先不看排队的人，只看执行位上这一单。一次 2 秒的服务占据的时间是一次 1 秒服务的两倍，因而也有两倍的机会被撞上；一旦撞上，平均剩余时间还是后者的两倍。

以时间为横轴，画出这个执行位上当前请求的剩余服务时间。一次服务用时 `S` 秒，这条线从 `S` 匀速降到 0，留下一个面积为 `S²/2` 的三角形；空闲时高度为零。假设到达是速率为 `λ` 的外生泊松过程，服务时长独立同分布、独立于到达且二阶矩有限，只要有活就不停工，不丢请求，繁忙比例 `ρ = λE[S] < 1`。稳态下平均每秒完成 `λ` 次服务，所以时间平均的剩余服务时间是 `λE[S²]/2` 秒。泊松到达所见的平均值也正是它。

前面还可能有人没开工。若平均排队时间为 `Wq`，只数排队者，[Little 关系](https://pubsonline.informs.org/doi/10.1287/opre.9.3.383)给出平均人数 `λWq`。先来先服务不按时长挑人，这些人平均各要占用 `E[S]` 秒。把两笔等待相加，就得到[单服务台 M/G/1 的平均排队时间](https://web.mit.edu/modiano/www/6.263/lec8.pdf#page=5)：

```text
Wq = λE[S²]/2 + λWq·E[S]    ⇒    Wq = λE[S²] / (2(1−ρ))
```

每秒到达 0.5 条，若每条都跑 1 秒，平均等 0.5 秒；若等概率跑 0.5 或 1.5 秒，均值和繁忙比例不变，二阶矩却从 1 增到 1.25 秒²，平均等 0.625 秒。若连正在执行的也数上，平均在系统内的请求数是 `λ(Wq + E[S])`，分别为 0.75 和 0.8125。把这两个数当成排队人数，就多算了执行位上的那一份。

可见，缩短少数长请求的服务时间，也可能让短请求少等。这个均值不能预测 P99。回到[第46章的连续组批](46-continuous-batching.md#一个-iteration-小例子)，成员变化会改变整轮耗时，多条请求不再各自独占执行位；若[新副本还在启动](52-dynamo.md#planner-是反馈控制)，服务能力也随时间变化。这时就要用实际到达与执行轨迹比较调度方案。

首读路线：先看各优化怎样改变调度输入，再用[SLO admission 的开篇](#slo-aware-admission)算一次余量；随后分别读[单轮选择](#iteration-scheduling)和[跨 worker 路由与扩缩](#routingplacement-与-autoscaling)的基本判断，到[工程观察](#工程实践中的观测)与[小结](#小结)。每处首读只需基础说明和对应算例，其后的特定实现，以及更复杂的动态计算、专家工作集、复合任务和功耗，按实际压力选读。

## 每个优化如何改变调度

KV Cache 让调度器必须做 memory-aware admission：不是有 compute slot 就能进，还要有 KV memory。

Continuous Batching 把调度粒度从 batch-level 推到 iteration-level。

PagedAttention 让调度器可以用 block 视角管理 cache，减少碎片对 admission 的影响。

Speculative Decoding 让一个请求一次 iteration 可能推进多个 token，也可能回退，token 进度不再均匀。

这里回退的是未通过验证的 provisional work，不是撤销已经提交给用户的 token；调度器分别计入草稿/验证成本和真正提交的进度，接受语义仍由第 48 章拥有。

SGLang / RadixAttention 让调度器要考虑 prefix reuse，复用机会本身也成为调度信号。

PD 分离让调度器分成 Prefill、Decode 和 handoff 三层。

Long Context / ShadowKV / offload 让调度器还要考虑数据位置：KV 在 GPU、CPU、远端节点，成本完全不同。

这些信号不能在组合时独立计价。以 speculative decoding 和低位权重为例：验证宽度增加后，一次矩阵乘法同时处理更多待验证位置，权重读取可由更多行摊销。原先在少行 Decode 上测到的低位权重收益，到了这个形状不一定还占主导；反过来，降低权重读取成本也会改变值得验证多少位置。单开关实验仍适合定位瓶颈，但不适合把各自最优设置直接叠用。[一个受控组合对照](https://arxiv.org/html/2612.29477v1)分别搜索 Decode 与端到端的配置，发现前者的赢家在后者不必最优。调度器仍需按目标硬件和请求分布测组合：在相同质量和输出条件下，查看验证成本、真正提交的 token、排队与 SLO 尾部；没有足够胜算时保留简单基线，不用单项加速比预支容量。<!-- source-family:SF-2026-ARXIV-2612-29477 -->

## SLO-aware Admission

先把上例的“还有多久”写清。令 \(d_i\) 为当前服务目标的绝对截止时刻，\(t\) 为当前时间，\(\widehat R_i(t,a)\) 为采取候选动作 \(a\) 后的预计剩余关键路径时间，\(m_i\) 为保守余量，则预计 slack 为：

\[
\widehat s_i(t,a)=d_i-t-\widehat R_i(t,a)-m_i.
\]

\(\widehat R_i\) 必须包括会阻塞该目标的排队、计算、状态恢复和传输；能重叠的工作按依赖关系结算，而不是重复相加。首 token、下一 token 和整请求完成应分别选自己的 \(d_i\)。非负 slack 只表示在当前估计下仍有机会，不是已保证按时完成；新请求还不能使已承诺请求失去可行路径。

若系统只在 HBM allocation 失败时拒绝，请求可能已经排队很久。Admission 应在入口估计：

```text
predicted_queue + predicted_service + conservative_margin
<= remaining_SLO_budget

predicted_KV_growth
<= allocatable_KV_budget
```

这里的 `remaining_SLO_budget` 是 `d_i-t`，并非绝对 deadline；`predicted_service` 计入排队之后相关的、未重叠的状态恢复与传输。`allocatable_KV_budget` 不是标称 `M_HBM`，而是第 54 章
`M_KV_usable` 在扣除已有 resident requests 和 admission margin 后的剩余部分。
量化只有在对应 artifact、kernel 和目标硬件路径实际生效时，才能改变 weights
或每请求 state 的容量估计；scheduler 不能根据文件名中的 `4bit` 标签假设收益。

预测不可能完全准确，因此需要 conservative margin、ongoing correction 和 overload policy。早期 reject 可能比接受后超时更诚实，也能保护已承诺请求。

时间与容量必须是两道门。时间门通过，仍可能因目标 KV 尚未复制完成而不能执行；当前 KV 可放下，也可能因后续输出增长而很快进入死路。以下先区分计划账与物理账，再讨论长度不确定性、会话驻留和资源价格，最后回到每轮真正执行的工作。

入口决定是否承诺请求之后，每轮batch仍须决定先推进谁：可依据下一次Decode的剩余间隔和在线batch时长估计，把接近期限的Decode列为critical，再用剩余预算运行不可中断的Prefill，最后填入非critical Decode。Prefill用已知prompt长度排序能减少短请求等待，却可能伤长尾；经验offset与平均执行时间只提供调度余量，不是最坏执行时间或每token硬期限证明。

[SLAI的受限单卡对照](https://arxiv.org/pdf/2508.01002v1)将这类critical-first启发式与RAD的吞吐稳定性理论分开：后者依赖到达、长度、tiling与可用KV等假设，不能给前者自动签deadline保证。应绑定用户TBT类别、SPF/FCFS、offset、batch估计与完整请求人口，分别报告medianTTFT、token级P99TBT及达标容量，不将用户混合或排序变化的全部收益归给一个机制。Mistral7B/RTX Ada6000与受限长度Poisson对照不认证生产尾部；profile、监控和调度均计费，估计漂移或过载时保FCFS/aging、保守chunk与明确拒绝/降级，不由当前高吞吐批准全部请求可按时交付。

扣掉交付开销后，一次迭代还剩 20 ms，以下只算关键路径上不能重叠的时间。已有 Decode 预计用 12 ms，能否再放进预计用 8 ms 的 Prefill？若最近相似批次的实际耗时在尾部比预测多 3 ms，这样装满会把停顿直接交给用户。先留出 3 ms，只给 Prefill 5 ms，才可能吸收这类误差。若 Decode 实际仍用 12 ms，另有无法重叠的 10 ms 主机停顿，即使拿掉全部 Prefill 也救不回这一轮。

预留多少，取决于用户按什么判失败。假设每条回答有 100 个相邻 token 间隔，一次超时就算整条失败。在给定负载下，若每个间隔超时的概率都不超过 0.01%，那么由并集界，至少一次超时的概率至多为 `100 × 0.01% = 1%`，不需要假设各次停顿独立。这是一个充分条件。把所有迭代混在一起测得 P99 达标，并不能推出这个前提；若每条允许少数间隔超时，风险预算又可以放宽。

这里有个反馈环：调度器用近期迭代拟合成本，用包含主机停顿的实际残差估计余量，余下的时间才分给 Prefill。换了排序或批次组成，下一批用于校准的样本也跟着变，旧余量就可能失配。[一条尾部校准分支](https://arxiv.org/html/2611.18392v1#S3)把这份预算与剩余Prefill优先组合，要求分别验每请求自身的gap尾部与首token期限，不能让大量平滑流把少数停顿流淹没。最近成本拟合、较长残差窗口与起始floor是不同状态；连最小batch也吸收不了的stall仍须计入不可行和失败，而不是由经验quantile承诺硬期限。在线校准有追赶滞后，稳定工作点的固定margin也可匹配它；过度缩batch又会损TTFT和长请求公平性。所有到达、超时、cache支持、model/engine与reference-load须绑定，profile、host采样、拟合和重排全部计费；突发尾部、窗口或净达标容量不合时，保离线保守margin、aging/原队列、较小chunk与明确拒绝或降级，不以平均迭代更快或一个单卡模拟shard批准全模型生产SLO。<!-- source-family:SF-2026-ARXIV-2611-18392 -->

对会重入同一服务的Agent session，排空条件还取决于当前cache与会话年龄分布，不能只把当时的completion rate当成服务容量。突发请求挤走prefix后，后续turn可能反复走all-miss路径；FIFO又使较年轻、turn较短的session更容易先结束，因此即使观察到的完成率高于stationary all-miss能力，长session的backlog仍可能增长。新call到达率回落也不自动恢复原reuse工作点；应分别保存新session/重入turn到达、活跃session年龄、reuse/miss成本与队列变化，而不是由一段高completion读数宣布已可排空。<!-- source-family:SF-2026-ARXIV-2611-08902 -->

一种受限恢复分支是在已经陷入时限制同时活跃的session，让等待移到客户端侧，以恢复cache可复用的工作集；它不是让每个session的工作变少，也不免除外部排队与公平性成本。[有限单GPU对照](https://arxiv.org/html/2611.08902v1#S5)支持这种状态依赖的恢复选择，却不提供任意engine的统一阈值、自动触发器或必然收敛保证；回顾样本与读预测后调整规则也不能当盲检。随机token、固定tool延迟及少数dense模型的结果须留在本工作点内，实际采用仍应联验用户等待、完成时限与reuse恢复；模型或流量失配时保留原队列、保守准入与明确拒绝/有界重试，不用当前吞吐或九次恢复替所有负载签保证。

缓存与队列的耦合也会跨 replica。把一个正在排队的续轮发到看起来空闲的副本，如果其前缀没有同步过去，就会把一次可能的命中换成冷 Prefill；当过载会话集中迁移时，这份新增工作能再挤走健康副本的前缀。[同一研究的扩展稿](https://arxiv.org/html/2612.29390v1#S5)在四个同型、无共享前缀的副本中观察到小突发可以被分流吸收，而更大突发会扩散；给分流加上按副本的活跃会话上限后，四个工作集都保持命中；黏性路由加单一全局上限的对照仍有一个副本陷入塌陷。其 FCFS/LRU 模型用深队列的全未命中容量给出稳定性边界，但不直接适用于不同驱逐、部分命中或任意流量。运维应先单独测冷 Prefill 与后续 turn，再按本地工作集决定是否允许转移；过载时在外部排队、限流和有资格的定点转移间比较，对用户等待和拒绝仍要计费，不把统一 session 数或热缓存吞吐当容量保证。<!-- source-family:SF-2026-ARXIV-2611-08902 -->

多实例共享同一节点时，计算准入通过也不表示下一次 KV 扩容已经可执行。可以把每实例最紧的累计输出期限交给迭代调度，并在接收新请求前模拟它的 Prefill、对既有请求的延误及下一轮 Decode；同时为内存保留两种视图：计划账允许先记入待完成的缩容，物理账仍保留其旧占用。扩容只有在物理余量真实足够后才能发出，否则等待完成通知再重新检查，不能把已排队释放当作已可分配。[一条受限异构共享分支](https://arxiv.org/html/2507.00507v1)将这两道门与提前扩容、延迟缩容和实例整理共同使用，但累计输出预算不等每个 token 间隔的硬界，历史平均长度与经验时间余量也不保证突发负载安全。CPU/GPU 各自的模型、长度/批量 profile、当前队列与真实 KV 占用须保持同一调度身份，优先级和影子模拟不替代 runtime 对复制、回收、抢占及完成状态的确认；大模型或饱和负载会削弱共享收益。Profiling、模拟、状态搬移与重调度均付费，预测失准、物理容量未释放或质量/时延回归时，保留固定隔离、保守 reservation、原队列与拒绝/抢占退路，不让较高利用率或局部达标数批准超卖。<!-- source-family:SF-2025-ARXIV-2507-00507 -->

Host也可从被动KV spill变成独立推进decode的执行tier：CPU/GPU各保队列、clock与KV管理，每个request同一时刻只有一个engine拥有，CPU batch不必等待GPU给出可重叠窗口。[受限双engine分支](https://arxiv.org/html/2610.33501v1#S4.SS1)仍让prefill走GPU，转入CPU队列要等真实KV copy完成；两调度器独立不等容量可分别超卖。Host准入须同时结算materialized、已计划、本地decode余下增长与GPU将来可能evict的迁移义务，队列身份与物理完成必须一致。所列finish-peak如何从实际max-output bound构造、超界如何处理未完整披露，不能把定义中的maximum当线上长度oracle或容量硬保证，更不能把预测余量当已释放空间。

CPU-owned请求还可在显式model-stage边界借GPU做不读KV的dense部分，返回原CPUbatch，不进入GPUrequest队列、不取得长期HBMKV，也不因此移交调度权。GPU只在当前stage结束后服务assist，不抢占已经运行的kernel；无可达assist配置时保wholeforward，profile只选择FullCPU/末head assist/逐layer assist的局部路线，不能签静态最优或tail deadline。AMX/CPU与GPU副本、hostKV、全部搬运/通信、assist等待及被扰动GPU主队列都付费，少驻留迁移不等零数据移动。容量、profile或公平性失配时，保原GPUresident/保守offload、FullCPU与明确拒绝/回迁策略，不由独立clock批准无阻塞、同等质量或生产SLO。<!-- source-family:SF-2026-ARXIV-2610-33501 -->

### 当前能放下，不等于未来可完成

从第 54 章的可用 KV 预算继续，令 \(K_{\mathrm{unique}}(t+\tau\mid a)\) 表示候选动作之后、未来偏移 \(\tau\) 处仍需驻留的唯一 KV 物理字节。一个保守的规划检查是：

\[
\max_{\tau\in\mathcal H}\widehat K_{\mathrm{unique}}(t+\tau\mid a)
+K_{\mathrm{reserve}}\le K_{\mathrm{budget}}.
\]

这里 \(\mathcal H\) 是声明的规划窗口，\(K_{\mathrm{budget}}\) 是扣除权重、workspace 等非 KV 占用后的整个 KV 区预算；不同于入口的剩余余量，左侧包含已有请求与新候选的共同占用。\(K_{\mathrm{reserve}}\) 留给误差或恢复。共享 prefix 按真实引用计一次，搬运期间暂时存在的源/目标副本却都要计入；预计会释放的页不能提前当作物理可用。输出长度未知时，帽号正是待校准的预测，不是通过这条不等式就获得硬保证。

LLM request 的 KV footprint 会随未知输出长度增长。因此 admission 只检查“现在还有 blocks”可能
接受一组稍后必然不可行的 requests。更强的不变量是：在明确的 output estimate、preemption 和
reserve 假设下，当前选择之后的 future KV growth 仍有可行路径。

这里有两种不可见的信息，不能混为一谈。[KV 在线调度模型的理论结果](https://arxiv.org/html/2502.07115v1#S6)假定每个请求一到达就能知道其完整输出长度；不可见的是之后的到达。即使给了调度器准确长度，在作者的单 worker、等长输入、单位步长模型里，若到达序列可由对手选择，确定性在线策略的平均完成时延相对事后最优仍没有与 KV 容量无关的常数竞争比。这个结论不是在未知长度或真实引擎上测得的。<!-- source-family:SF-2025-ARXIV-2502-07115 -->

实际服务连当前请求的输出长度也需要预测。Shortest-estimated-work 可能缩短平均 flow time，却会饿死长请求；更保守的 future-feasibility check 减少容量死路，却降低利用率；reserve 吸收预测误差，也直接减少可售容量。实际系统还须根据真实物理页对账，保留拒绝、回收或重计算退路，并把 prefix reuse、chunked prefill、tenant fairness、tail SLO 和预测校准放进同一 workload contract。理论模型中的可行性不能为 vLLM/SGLang 的生产负载作保证。

点估计驱动的 SJF 在生成长度集中、估计器校准良好时仍是低成本的队列基线；但同一 prompt 也可能因采样产生重尾长度，两个均值相近的请求会有不同的占用尾风险。此时可以让预测器给出**有上限且经过校准的长度分布**，由调度器在均值上加入随队列压力变化的尾部风险项来排序，并用等待时间递增优先级以避免长请求饿死；实际生成 token 仍由 runtime 计数，再交给下文的在线对账，而不是把入队时的分布当作承诺。分布拟合、异步预测和频繁重排都耗资源，重尾模型失配还可能误伤长请求；长度稳定、轻载或尾部预测不可验证时，应回退点估计加 aging、FIFO 或保守 reservation。[一项基于 log-t 分布与 CVaR 的 SJF 实验](https://arxiv.org/pdf/2604.00499v1)只支持其 vLLM 0.11.1、Llama-3 8B/70B、FP16、8×A6000、指定数据与负载的比较；高 TTFT 下的每 token 延迟收益不能写成常规生产 SLO 保证。<!-- source-family:SF-2026-ARXIV-2604-00499 -->

入队时的长度预测还可在 Decode 进行中由进度信号更新：对已有完整轨迹用归一化token位置训练轻量hidden-state读数，再从当前读数序列外推结束位置，给出带request、model/layer、训练人口与生成策略身份的长度proposal。它使用已经生成的状态，不是只看prompt就知道这次随机采样的终点；监督为线性进度也不证明模型内部有原生“fuel”。调度器可据更新后的proposal调整未来KV reservation，但实际已占页、扩容/回收与硬cap仍由runtime确认；斜率不稳定、读数越界、生成策略或模型改变时，应停止外推，回到实际页增长、保守reserve与既有抢占/拒绝路径。

[Fuel Gauge的有限方法与评价](https://arxiv.org/html/2603.10335v1)支持这个在线长度sensor分支，但其跨全部生成步骤的平均预测误差和HF小块基线的allocation次数，不等初始时刻的尾部校准、真实碎片/OOM、并发容量或生产SLO。较大reservation可能减少重分配却挤占其他请求，hidden读取、拟合、同步与扩容也都有费用，应在同一allocator和质量/并发人口上验收预测与实况、浪费与underprediction。稿中另一个隐藏态steering分支改变生成过程，不能与被预测的原轨迹混作同一收益分母；方向/目标及联合开销尚未闭合时，保留不干预生成、普通paged增长的基线，不以独立predictor吞吐宣称端到端免费。<!-- source-family:SF-2026-ARXIV-2603-10335 -->

若域移首先发生在入队长度预测，可以保留 frozen prefill feature 与 source 标准化，只让线性读出从已完成请求获得反馈。Source-anchored RLS 将新标签与原域参数约束共同计入；在固定已纳入反馈集合、精确算术及所声明初始化下，它对应 anchored quadratic 的更新，不是任意有限精度下自动精确的无遗忘学习。反馈的可用时点也属于接口：运行中的请求没有最终长度，served output cap 下的完成标签不是无上限真实终点；未凑足批的标签不自动触发拟合。<!-- source-family:SF-2026-ARXIV-2610-41359 -->

[LEAP 的必要方法与评价](https://arxiv.org/html/2610.41359v1)把 D2H、CPU更新与服务异步重叠，但发布须携带 request/version，调度器只消费仍存活且身份匹配的结果；未就绪时保留旧估计或 output budget 退路，不能让迟到 prediction 获得请求复活权。4096维 inverse 约64MiB，不能把4097个读出权重约16KB当作全部在线 state。真实单卡服务、排 predictor runtime 的 cached-domain模拟与独立评分吞吐是三种证据：短作业优先仍可伤长尾，某些域 RLS 也反退。Source标签生成、统计矩阵、CPU队列/传输、调参和完整服务成本均需计入；校准或并发尾部收益不稳时，保留 FIFO/aging、原长度预测和保守 reservation，不由 predictor 每秒分数签发 LLM goodput。

在线长度proposal还可以改变请求所在的Decode worker，而不只扩大原地reservation：周期性读取当前hidden state预测剩余生成量，将未来token负载与已占KV、可用目标容量和迁移代价一起比较，并把“不迁移”保留为候选。[ARES的受限部署](https://arxiv.org/html/2510.13668v1)用这份反馈修正入队时无法知道的后续占用，不让预测值获得真实完工或内存释放权。预测器须按request划分训练/验证人口，绑定model、layer、采样策略和更新周期，不能将同一轨迹的不同token随机分散后称独立泛化；持续读取、判断、KV复制与stream衔接均计费，20步间隔的局部低开销不是所有硬件免费。原4×4090D/1P3D、7B W8A8的迁移与改造baseline只支持所测workload，10Gbps下TBT明显受损，8–256规模oracle模拟也非真实predictor伸缩。代理保持stream不证明故障后的exact-once；预测、网络、容量或尾时延失配时，停止迁移，保原地Decode、静态路由/保守reserve与已有抢占退路，不由更平衡token负载自签服务SLO。

<!-- source-family:SF-2025-ARXIV-2510-13668 -->

树式解码还会让同一请求的 branch width 在每个 iteration 改变其他请求的外部成本。调度器可以读取当前 co-batch 剩余 slack 与 latency predictor，只把能被 slack 吸收的 branches 加入本步；prefix KV 仍由 cache owner 共享，verifier 仍拥有最终提交。这样 branch width 从固定生成参数变成 per-step admission state，而不是让请求一次性占满最大搜索宽度。<!-- semantic-body-binding:SF-2026-ARXIV-2605-06914 -->

动态宽度以更多搜索并行换 predictor drift、branch 相关性和尾延迟风险。预测不稳、SLO 紧张或共享前缀收益不足时，应回退固定 cap、串行 branch 或普通 decode。exact-v1 的 10 小时 trace、Qwen3-32B 和单节点实验支持作者 operating point；其 goodput 与 SLO 数字不外推其他 topology、模型或生产流量。

同一轮树搜索内部还有另一种空隙：短beam已经完成当前步、长beam尚未返回时，可让空出的槽先生成短beam的下一步，但只把它视为未来epoch的proposal。一个[受限边端TTS系统](https://arxiv.org/html/2509.00195v1)先服务普通waiting beams，队列空时才按此前verifier分数给未来工作排序；当前步仍独立验证/择优，新请求或内存抢占到来便停止这些future。Prefix分组与generator/verifier的KV份额共同改变重算预算，不让缓存命中或预测分数获得当前选择权。原对照的采样顺序与部分路径长度仍改变，Top1/pass@N接近不证明搜索分布等价；平均每beam token/时间也不是正确答案或SLO goodput。有限单卡数学负载和基于固定work/长度的prefix分析不授动态全局最优，内存充裕时额外调度可不值、个别verifier阶段还会变慢。草稿/验证、未采用future、抢占回收、两模型驻留和CPU传输/重算均计费；净收益、epoch身份或公平性不稳时，保留固定beam预算、常规按步barrier与原KV份额，不以隐藏等待批准额外正确性或副作用提交。

<!-- source-family:SF-2025-ARXIV-2509-00195 -->

### 不确定输出长度下的 Future-state Reservation

固定 P90/P95 reservation 在流量稳定、类别近似同分布时简单而有效；当请求类别、GPU group、prefix reuse 与 output-length drift 同时变化时，单一 quantile 会把未来 KV 风险与 routing、queue 和 preemption 割裂。调度面应把 per-class reservation 写成 admission contract：由 preemption cost 与浪费 cost 决定 critical fractile，再在分布漂移下用 robust uncertainty set 联合求解 GPU configuration、routing、reservation 与 cache policy，并由 rolling telemetry 触发重估。

runtime 仍只拥有实际 page、queue 与 preemption state；hard fairness、安全隔离和拒绝边界必须留在优化目标之外的 policy constraints。稳健 headroom 会降低并发，求解与校准也有成本；现有证据来自 trace simulation，不能写成生产收益保证。

保守预留也会留下暂时没人写入的尾部：只有计入借方预计完成前原请求还会增长的用量，剩余空间仍能放下借方的 prompt、预计输出和缓冲时，才可考虑在同一实例内暂借。[CacheOPT 的受限分支](https://arxiv.org/html/2503.13773v1#S3.SS3.SSS1)只借已预留但尚未使用的容量，在两者预计进度之间留余量；若借方没能在原请求真正需要这段容量之前完成，就抢占借方并回收空间。这不是复用另一请求已经生成的 K/V，也不能仅凭预计完成便把同一页同时交两方写入；调度决策后仍要确认实际可写和释放状态。净收益要把较少的空置与长度误差、抢占后的恢复及尾延迟一起算；隔离要求或漂移不合时，保留专属预留或另设共享应急池，而不承诺同实例必然可以借。<!-- source-family:SF-2025-ARXIV-2503-13773 -->

多模型 routing 若把每个模型的 latency 当常数，容易在固定部署、轻载下使用；但改变 tensor parallel placement、MPS active-thread cap 或导入流量后，同一模型会进入不同服务区间。一条联合选择分支先对每个候选 setup 测 latency–load 曲线，再按 traffic fraction w_i 读取该模型的实际输入率 λw_i，并把预测质量与负载代价共同优化。部署可行性仍须分别核 shard placement、显存和计算cap，MPS比例不是硬隔离或实测利用率；模型setup或流量人口改变后，旧profile不能自动复用。<!-- source-family:SF-2026-ARXIV-2604-10907 -->

request-level average 的加权 latency 与 tail percentile 是不同约束；即使固定份额下可用 assignment dual prices 选模型，完整部署/份额/latency目标也不能因此取得全局最优或生产SLO保证。[RouterWise v1 的有限对照](https://arxiv.org/html/2604.10907v1)使用vLLM profile与RouterBench预测质量评估候选配置，不是全配置实测交付；筛除低aggregate cap配置也改变比较人口。逐setup profiling、router训练、配置搜索与迁移均付费，quality proxy、插值或共享干扰失准时，保留固定部署、保守负载路由与实际SLO门控，先重验曲线和完整费用再接纳新配置。<!-- source-family:SF-2026-ARXIV-2604-10907 -->

### Session Admission 是驻留时间上的容量承诺

只按瞬时显存 footprint 准入，会忽略长会话占用时间并把后续请求推入不可恢复的排队。应把 footprint 与预计 residency 联合为 session capacity commitment，在不确定性过大时限流或降级；训练数据 mixture 与 freshness 仍由训练系统拥有，推理调度只消费其运行时影响。更保守的 admission 降低峰值利用率，却保护尾延迟、租户公平和恢复空间。
<!-- source-family: arxiv:2608.11152v1; semantic-body-binding: session-admission-footprint-times-residency-commitment -->

队列也不必对首轮和续轮做同一种承诺。若一条新会话只是排队等首 token，它还没贡献可复用历史；把新会话长时间留在入口队列，会在流量回落后仍留下首轮积压，后到会话也要等前面的首轮腾位。一个做法是在首轮预测整段会话的平均 KV 需求并留波动余量，容量不足就立即拒绝；一旦接纳，则把续轮留在已承诺的池内。[同引擎过载对照](https://arxiv.org/html/2612.11196v1)把这个边界与无界停放及短超时区分开。这样用首轮拒绝和保守余量换续轮进展；拒绝必须进入端到端分母，客户端重试也要受约束。它预防新的积压，不保证修复已经退化的工作集；负载漂移或会话估计错时，仍要靠下面的恢复措施。<!-- source-family:SF-2026-ARXIV-2612-11196 -->

Session寿命还可能是服务拥塞的结果，而非可外生固定的输入：调用变慢使tool等待期间仍可能复用prefix的会话更久存活，持续到达扩大工作集，cache miss与重算再压低departure，恢复原到达率也未必回到健康状态。[受限闭环回放与干预](https://arxiv.org/html/2611.02543v1#S5)以真实删除残留burst和仿真相同post-state只改后续到达支持这条反馈；流体双交点依经验命中曲线与平均context/toolgap，17个cache-first全命中仍误报8个decode-first，不是通用稳定性定理。因而可先在gateway停住新session，把tool期和已驻留人口计入admission，再由runtime确认实际页占用；持续到达超过departure峰值仍须扩容或拒绝。原型真实采用arrival-order/current-context，预计peak预留与size优先完整策略只在模拟，不能把它们的倍率拼成已部署收益；预测误差、无resident时超预算head例外和有限越队也不提供硬容量/等待界。Memory lending只借cache容量，hybrid层状态须完成后可读、decode可回收且失败重算，不是借出decode算力。受测Qwen3.6 FP8/SGLang、H200/H100 trace回放的goodput包含gateway等待与被拒人口；H100的ITL违例模拟0.5%却实测13.6%，composition模拟收益也高估，故不作生产SLO。Profile、预测/排队、状态传输/同步、失败重算及完整质量尾部回归均付费；负载或profile失配时保FIFO、保守concurrency/实际context准入与扩容退路，不由高cache命中或模拟cliff批准服务承诺。<!-- source-family:SF-2026-ARXIV-2611-02543 -->

预防过载与从已退化状态恢复，还需要不同的控制对象。触发burst已经结束，不代表已接纳会话的工作集会自行缩小；只挡住新session，仍可能让原有会话持续互相驱逐prefix并重算。[受限配对恢复实验](https://arxiv.org/html/2611.13412v1#S6)中，按容量暂停部分已接纳会话比只限新到达更可靠；暂停发生在turn边界，不中断正在执行的turn，也不是撤销工具副作用。需求估计可保守双计共享prefix，不能当实际物理页占用或严格稳定性证明；原文也没有逐block eviction测量来独证反馈的每一环。Park后仍有排队、KV保留或重算及恢复公平性费用，不能把较快离开退化区写成所有任务更早完成。新负载或状态估计失配时，保守限流、较低active-session额度、扩容或拒绝仍须保留，不让cache命中率单项认证恢复。

<!-- source-family:SF-2026-ARXIV-2611-13412 -->

### User Retrial 是 Endogenous Arrival，不是独立新请求

经典 queueing 假设到达过程不受路由和等待体验影响；对话服务中，不满意用户的 retrial 会同时表达对模型的隐式偏好，并把新工作量反馈回 backlog。因而 scheduler 应把 `request lineage / retry interval / prior route / observed completion / queue state` 作为联合状态，路由策略用隐式反馈更新模型选择，但仍由队列稳定与 aging 约束拥有提交权。

这条 contextual queueing-bandit 分支减少显式打分摩擦，却会把网络重试、双击、放弃或客户端 bug 误当偏好，forced exploration 也会临时伤害 SLO。无法可靠关联 retrial identity 时，应回退显式反馈、静态路由与 FIFO/EDF/aging；作者的后悔界和离线/合成实验不证明生产多租户队列的稳定性。<!-- source-family:SF-2026-ARXIV-2602-02061 -->

内生用户行为还要求分开 provider 与 user 的目标：provider 可能最小化 compute 加 abandon penalty，用户却比较成功价值与累计 latency。在固定两模型、iid 成功率、订阅用户无逐调用价格的受限模型中，改变 latency 可以使用户更早放弃，减少 provider 后续 compute；因此按 provider cost 排出的 route，不一定最大化用户效用。 [模型内的反例](https://arxiv.org/html/2602.09902v1)给出低 abandon penalty 下慢化可降低 provider 目标而伤害用户的存在性条件，不是声称真实厂商已采取这种策略。<!-- source-family:SF-2026-ARXIV-2602-09902 -->

这与“重试增加到达负载”是不同责任：route 既改变排队工作量，也改变谁承担等待与弃用损失。固定 iid、已知 route/value、stationary abandon 和单用户条件不能直接移植反馈学习、多租户或付费 API；原文附录部分代数未闭合，不据此发布通用阈值或所有 cascade 无效的结论。效用/弃用参数估计、真实反馈与公平/SLO 验收均付费；无法观察目标冲突时保留透明 route、用户效用切片和保守 latency 约束，而不只验 provider 的成本榜。<!-- source-family:SF-2026-ARXIV-2602-09902 -->

### Drop 决策从超时后的反应演进为剩余预算准入

只有请求已经超时才 drop，容易实现且不依赖预测，在轻载或短 pipeline 中完全合理；多模型 pipeline 里，失败请求
可能在到达 deadline 前已消耗多个 stage，反应式丢弃既回收不了过去的 compute，也可能保留了更不可能完成的请求。
主动策略把剩余 latency budget、下游 queue、当前 workload intensity 与 request progress 合成 risk signal，分别回答
“何时应取消”和“取消哪一个”。

这里 stage telemetry 只能提出风险；pipeline admission/scheduling owner 才能提交 cancel，并负责释放 KV、intermediate
state 和 reservation。Product policy 继续拥有 tenant priority、不可饥饿约束与不可丢弃类别。更早释放容量可提高
deadline goodput，却把预测误差、fairness 和 wasted-work accounting 引入控制面：误杀会损失本可完成的请求，偏向
短请求会造成 starvation，取消传播不完整还会留下 orphan state。预测未校准、低并发或强完成保证场景应退回
deadline-aware admission 加保守的 reactive drop，而不是让 learned policy 越过硬约束。
<!-- source-family:SF-2026-ARXIV-2602-08747 -->

若调用方允许异步等待，入口不必把所有积压塞进引擎再决定 drop。可由资源附近的准入门只保留足以补满批次的短队列，以有明确容量原因的快速拒绝反馈给上游；上游持久队列保留工作，并由每个容量域的一个控制器调整派发率。[受限生产对照](https://arxiv.org/html/2611.24891v1#S4)表明这比用未归因超时驱动降速更容易区分执行容量和网络故障；超时、延后计量的额度及节点重启可能给出不同信号，不能一律当容量变化。拒绝请求仍费网关与重试，租约、重复交付和各优先级等待要另验；严格优先且无老化可长时间饿住低优先任务。[这组对照](https://arxiv.org/html/2611.24891v1#S6)同时改变准入与派发，不证明单一控制器独立收益，也不替同步会话的期限或硬公平合同。

<!-- source-family:SF-2026-ARXIV-2611-24891 -->

### 从 Request Count 到 Token-pool 资源合同

只按 request 数量分配队列或并发槽，在输出长度相近、请求完成快且资源占用差异很小时足够简单；输入长度、`max_tokens`、KV 占用和 SLO 分化后，相同的一个请求名额可能代表完全不同的未来负担。更细的 admission contract 可以同时声明吞吐、KV 容量与并发，并在请求开始前检查 `input tokens + max_tokens` 是否落在 entitlement 的剩余预算内。这里的 token budget 是准入上界，不是 runtime 每生成一个 token 都更新的在线账本。

执行完成后，gateway 再通过 callback 上报实际 token 消耗和 latency，由授权/配额层更新 burst 与 service-debt 状态，为后续请求排序。这条反馈把“执行前的保守准入”和“执行后的实际成本核算”连接起来，但没有改变当前请求已经提交的 token，也不能把 completion callback 误解为逐 token 控制。作者实验支持的是选择性拒绝低优先级新请求以及 elastic workload 的 debt-based fair-share；preemptible service class 虽定义了终止 active request、回收 KV 和杀死 pod 的分支，却未在该实验中验证，本文也未建立 requeue 语义。

更细粒度合同会支付未来长度高估、capacity calibration、debt 参数和跨 replica 状态同步成本。请求同质、运行时间短或缺少可靠预算模型时，静态槽位与简单队列仍是更容易验证的基线；现有 exact-v1 证据也不支持把单 replica、Qwen3-8B-NVFP4 的结果外推为 PD 分离或生产公平性结论。

<!-- source-family:SF-2026-ARXIV-2603-00356 -->

### 从队列启发式到时间耦合的资源影子价格

Round Robin、least-queue 或固定优先级在轻载、请求长度接近、资源余量充足时便宜而合理；它们只需要
当前队列状态，也容易解释和回退。约束变化发生在输出长度异质、KV 随 Decode 增长、一次 admission 会占用
未来多个 iteration 的 batch slot 与 memory，同时 TTFT、有效输出长度、throughput 和 tail SLO 彼此冲突时。
此时两个 queue 同样长，不代表接受下一个请求的未来成本相同。

一种更显式的控制方式，是把每个候选请求的 SLO benefit 与其未来资源机会成本分开：

```text
request identity + predicted output / KV growth
→ SLO-weighted immediate benefit
→ worker-time batch and KV occupancy vector
→ resource shadow price × future occupancy
→ admit / route only when benefit exceeds opportunity cost
→ update price from residual capacity and historical predicted action columns
```

Product policy 拥有 SLO 权重与不可违反的 fairness/security 约束；router 拥有短期 shadow-price state、history
freshness 与 admission 决定；runtime 才拥有实际 batch/KV occupancy；Evidence Plane 必须对比 predicted 与
realized service、拒绝原因和 SLO 结果。价格是可解释的 congestion signal，不是资源真值，也不能越权修改
runtime state。

这里必须拆开两条控制链。论文 v1 的 dual-price update 使用 residual capacity 与历史 predicted action
columns；它在实验中注入 output-length prediction noise，但没有把 predicted-vs-realized error 反馈进价格更新。
生产系统仍需由独立的 length predictor / calibration loop 消费实际完成长度并校准预测，这属于把论文机制接入
真实 serving 的补全责任，而不是论文已经证明的反馈算法。

这条路线用可调的多目标控制和跨时间 scarcity accounting，换来 decode-length prediction、price calibration、
history reset、控制延迟和权重治理。价格陈旧可能在 workload shift 后误拒或过度接纳；只优化加权总分可能掩盖
tenant starvation；把 tail indicator 加权也不等于获得形式化 percentile guarantee。轻载、短且同质的 Decode、
预测不可校准或强公平规则必须硬约束时，RR、least-load 或保守 reservation 仍更容易验证。

Online LP routing 的 v1 证据来自四张 A100 上的 Vidur simulation 与作者事件时 artifact；正文未披露足以外推的
完整 model、precision、batch/concurrency 和生产 SLO contract，公开 artifact 也只部分对应论文的 noisy-length
与 tail-objective 表述。因此这里只吸收“benefit 与未来机会成本分离”的长期机制，不吸收作者 headline 数字，
也不把它写成生产默认策略。

还需先确定调度收益在哪个终态获得：只在请求完成 Decode 后记收益，与 Prefill 和 Decode 分别记收益，优化的不是同一目标。后者可能奖励上游完成而把拥塞留给下游，Prefill 吞吐因而不能直接代表交付吞吐；多类长度下，应把阶段耦合的服务率、完成收益以及平均公平和 TPOT 约束放进同一容量规划，再由运行时门控对齐稳态目标。流体模型中的渐近最优、平均公平和 TPOT 约束不提供有限系统的 tail SLO 保证，也不能取代实际 queue 与 KV 容量校验。这增加收益定义、类别参数校准和阶段门控状态；参数失准、负载快速变化或假设不适用时，仍应回退可验证的 queue policy 与保守 reservation。<!-- source-family:SF-2026-ARXIV-2602-02987 -->

### 从静态优先级到可消费的 SLO 预算

固定 FIFO、优先级或 shortest-job-first 在服务时间稳定时足够简单；当请求还会触发 KV restore、prefetch、retain 或 recompute 时，调度器需要一个能跨这些动作比较的控制量。沿用[准入时的余量](#slo-aware-admission)，在当前时刻分别估计不同执行顺序和状态放置方案还剩多少时间：

```text
slack budget = (deadline - now) - predicted remaining critical path - margin
→ admit / order request
→ retain, restore, prefetch or recompute KV
→ observe prediction error and storage contention
```

例如关键路径上有一段 15 ms 的计算，下一步还要等一次 20 ms 的 KV 恢复。若两者同时开始且没有其他阻塞，恢复就只让这一步多等 5 ms。若已把这 5 ms 算进预测，就不再扣第二次。下一次决策用新的时刻和未完成的工作重算，而不是沿用上次剩下的数。

它以预测器、跨层 telemetry 和公平策略换更高 SLO goodput；服务时间漂移、深层存储拥塞或租户长期被挤压时，预算会失真。保守 reservation 和简单公平队列在预测不可校准或监管优先级固定时仍成立。

剩余预算也可以决定请求进入哪一类完整服务实例，而不一定拆开Prefill与Decode。[一条受限双池分支](https://arxiv.org/html/2504.20828v1)让吞吐池先推进已有Decode、按紧迫度重排等待Prefill；预测将要违约而尚未开始Prefill的请求，仅带prompt转往优先Prefill的低等待池，所以不需要搬移该请求的驻留KV。这里换走的是排队位置而非已执行状态，备用池仍会积压，抢先Prefill也可能延迟自己的Decode，不能把预测deadline或平均TBT达标签成硬保证。预测校准、备用容量、控制器、重排与拒绝回退均付费；阈值过早会挤满备用池，过晚又无法补回等待，模型/长度与负载漂移还会使估计失准。两池没有足够余量、Decode受损或收益不抵容量成本时，保留普通公平队列、保守admission和明确过载拒绝；完整统计转移、丢弃与未完成请求，不只展示优先池的成功子集。
<!-- source-family:SF-2025-ARXIV-2504-20828 -->

同一个模型的服务实例也可按请求的期限分档，而不改变模型或 Prefill/Decode 分工。常态在本档选预计仍合格的实例；较宽松的请求只有在本档饱和且严格档仍有合格余量时才可单向借用，不反向借用。[受限的按档调度](https://arxiv.org/html/2507.17769v1#S4)先按 TTFT 约定首 token 的绝对期限，再用 TPOT 为后续 token 累加期限，这不等于每对相邻 token 都有同样的硬间隔上限。过早借用可能迫使严格档提前扩容，借用未排空也会拖住缩容。分别验各档期限达标、等待、未接纳、在途请求、预留和排空时间；仿真或 profile 不保证尾延迟或硬隔离。预测或供方余量不稳时，回到隔离池、保守准入与明确拒绝。

<!-- source-family:SF-2025-ARXIV-2507-17769 -->

同一 replica 内若同时承诺严格与宽松的请求期限，除了按活跃 Decode 的期限余量限制本轮 Prefill 量，还可把待做 Prefill、已经或预计本轮会错过原 TTFT／TTLT 的请求转入机会服务队列，等有余量再继续，优先把本轮资源留给仍可能达标的请求。这既不是取消，也不是把原期限改成宽松档：[Niyama 的受限对照](https://arxiv.org/html/2503.22562v1#S3)给出了这种延期动作；即便稍后完成，仍在原请求档和原 SLO 分母按受影响的期限记违约，另记延期债的积压、队龄、排空、未完成与低优先级饥饿，不以事后完成替换按时交付。保护哪些请求由服务合同决定；预测、重排与积压都付成本，有限负载实验不能保证硬期限或延期队列总能排空。余量预测不稳、延期不被允许或无法守住公平边界时，保固定小 chunk、保守准入／明确拒绝与隔离分池。<!-- source-family:SF-2025-ARXIV-2503-22562 -->

若请求本来允许降级，剩余预算还可以改变这一轮实际做的计算，而不只是选择在哪条队列等待。一个[受限 MoE 服务分支](https://arxiv.org/html/2507.17133v1#S4.SS3)保留原 router 和专家，在部分降级路径中，把完全降级原会省略的部分专家计算交给预先蒸馏的组专家；若组专家只会接到一个原专家的负载，该分支仍用原专家。组专家改变计算结果，不能当作等价路由。负载抬升时可快调降级阈值，换组却涉及不同权重的驻留和搬运，不该把两者做成同一控制周期。

有限突发测量中两个阶段违约率降低，但另测的任务质量已随降级退步，且不同题集的下降不同。部署设计应先确定哪类请求可变更计算，再共同记录原专家与组权重身份、实际降级触发、分阶段尾时延和同人口质量；蒸馏、驻留、换入及独立验收均计入成本。未获质量许可、模型/负载失配或总账不成立时，仍用原专家配合拒绝、排队或保守准入，不把更短的阶段时延当成端到端SLO。
<!-- source-family:SF-2025-ARXIV-2507-17133 -->

多阶段 RAG/Agent workflow 还要求把 embedding、retrieval、reasoning、memory 和 upsert 表为有资源类型的 operator DAG，再用 bounded queue、persistent worker 与 CPU/GPU overlap 调度。这样可减少框架间复制和冷启动，却把 backpressure、state commit 和跨 operator failure 带入同一 runtime；远程 index、高并发 tail 或不同模型会改变实验收益。

把检索和生成排成流水还不够：两段的服务率不同，强制同一批量可能让一侧长期等另一侧。若还共用设备与存储，检索索引、模型权重、KV 和 workspace 会占同一驻留预算。[一种单卡分支](https://arxiv.org/html/2504.15302v1#S4.SS2)先离线找出可共存的配置范围，再让检索和生成各自按积压选批量，在各自批间调整驻留，生成阶段另以异步预取重叠搬运与计算；这是两条有依赖的队列，不是把同一请求的检索和生成顺序打乱，也不是全局原子搬迁。索引质量与模型版本要固定，设备、主存、磁盘、换入和等待一起计；底层 I/O 吃掉重叠、工作组合越界或积压失控时，保固定预算、保守串行或隔离驻留，不由少一次等待推导端到端尾部 SLO。<!-- source-family:SF-2025-ARXIV-2504-15302 -->

优秀的调度器不是让某一个指标最大化，而是让系统在目标 workload 下稳定地取舍。

面向聊天的低延迟系统、面向批量生成的吞吐系统、面向 agent workflow 的 prefix reuse 系统、面向长上下文的 memory-constrained 系统，需要不同调度策略。

这也是为什么 AI Infra 不能只学框架参数。真正的判断力来自理解 workload、硬件和 runtime state 之间的关系。

## Iteration Scheduling

Admission 只是承诺服务，iteration scheduler 才决定下一次执行。最简单的固定 batch 在离线、同长度任务上容易获得高效率；长度和到达时间异质后，第 46 章的 continuous batching 才让完成请求及时退出、新请求及时进入。但 token budget 只限制工作量，不直接限制时长：同样多 token，长 context 的 Attention、Prefill 的矩阵形状和 verification 的接受进度可能完全不同。

因此每一轮先找出依赖已满足、KV 可用的工作，再尝试把 Prefill chunk、Decode 和验证工作组合成批。对每个候选批次，把这轮执行以及它让其他请求多等的时间算进各自的剩余关键路径，检查受影响请求的[预计 slack](#slo-aware-admission) 是否仍非负。比如上例中若 B 只剩 80 ms，先跑 B 需要 70 ms，暂不留安全余量，预计还宽裕 10 ms。不能再要求这 10 ms 装下那 70 ms。选定批次后，用实际完成情况更新下一轮状态。

更小 chunk 提高让出机会，却降低算子效率；更大 chunk 摊薄调度成本，却可能挡住正在等 token 的用户。后面的细粒度抢占、phase switch 和 prefix 分组，都是在这条矛盾上改变控制边界，而非消除代价。

每轮要在 token budget 内选择 Prefill chunks、Decode tokens 和 speculative verification。常见 policy 倾向包括 FCFS、priority/deadline、shortest-estimated-work 或 fairness-aware sharing。

ready work 的单位也可以是同一条回复内的独立段，但前提是模型与 runtime 共用一份分支约定。[APAR 首版](https://arxiv.org/html/2401.06761v1#S2)在段落树上训练模型，只让分支读取沿祖先路径可见的 token；模型发出专用分支 token 后，runtime 才能把依赖已满足的段分别放进 ready 集合。在支持共享前缀的实现里，分支共享祖先 KV；一个分支结束只回收它独占且不再被读取的 KV，最终按树顺序还原线性输出。这里并行的是不同段各自的自回归生成，不是验证草稿，也不能按普通 decoder 的文字标题拆出可并行工作。树维护、KV 引用、分支长尾与输出缓冲都要计入；缓存 token 数下降不等于显存同比下降，也不等于用户更早收到内容，换过训练的模型也不能假定质量不变。若一段需要读取另一分支的结果，就按依赖顺序交付上下文后再开始，不能仅等待而沿用原分支读域；分支失衡、按序流式交付抵消收益或质量退步时，保留原串行路径。 <!-- source-family:SF-2024-ARXIV-2401-06761 -->

### 从单轮填满到跨轮进度

固定TBT约束要求每次输出间隔都短；若消费者接受的是相对到达时刻的TTFT/TPOT进度包络，提前生成的token却可以积累余量，让后到的Prefill暂借计算。[一种受限批处理分支](https://arxiv.org/html/2510.14392v1#S3)按下一token期限与当前进度计算slack，用新tokens和总context共同预测batch时间，再优先紧迫Decode、Prefill及非紧迫Decode。它改变的是SLO合同与容量单位，不是让Decode永远停顿也算公平：预算下限、预测误差和过载均可能越过期限，不能由平均误差签硬保证。上层可接收并扣减Prefill准入预算，但仍有状态延迟；拒绝请求须留在全人口分母。测量、校准、路由与控制费用都计入，消费者不能平滑输出、模型漂移或tail失准时保留严格TBT、固定chunk和保守准入，不能把两种SLO混为同质量吞吐。

<!-- source-family:SF-2025-ARXIV-2510-14392 -->

若不同客户及首个/后续token的服务价值不同，进度包络还可变成调度目标：把按时交付的token按声明权重计gain，其deadline固定相对请求到达时刻，而不随上一token实际完成时点重置。[ProServe的受限分支](https://arxiv.org/html/2512.12928v1#S4)再把最紧剩期限交给batch时间估计器，按预测负载区分urgent与normal：前者偏gain/预计执行时间密度，后者偏早期限，借chunkprefill填预算。它把度量与执行接口接通，不使预测预算成为硬期限；未完成prefill不产生首tokengain，分块也不让所有实际工作成为可分线性背包。上层路由进一步按目标实例的localpolicy模拟加入前后gain差，再在近最好候选中保留轻节点、优先利用中负载节点，为未来长/高权请求留余量；这不同于只按队长均衡，却依赖异步prefill列表/时间戳及decode计数，不能把预测候选当实时可行或硬reservation。原共驻估计假设decode均达标而只计prefillgain，分离模式decode又只按空闲blocks选点，均不批准全token公平/无饥饿；未来收益不可达时固定deadline也不能单独阻止放弃请求。权重、输出长度人口、buffer后用户实达时刻、profile/localpolicy及实际入队状态须共同记录，分验各优先级/全部失败分母与真实SLO。全部profile/校正、排序与逐实例模拟、信令/buffer/KV搬运和新负载质量/公平回归均费；受测权重升高会损低权SLO，平均预测误差亦非tail界。价值定义、状态或净预算不合时，保简单EDF/固定chunk、保守admission与独立公平份额，不由更高加权gain或近最优预测批准真实业务净优和服务保证。<!-- source-family:SF-2025-ARXIV-2512-12928 -->

输出长度未知使 shortest-job policy 只能基于估计；只偏好短请求可能 starvation 长请求。Age、tenant quota 或 virtual time 可以作为公平性信号，但会牺牲部分吞吐。

每轮还须区分“当前能放多少”与“跨轮怎样分配更合算”：较大的Prefill chunk虽能用满本轮Decode slack，也可能挤掉下一轮预算，使两轮都落在低效batch区间。一条[受限两轮展望分支](https://arxiv.org/html/2606.05933v1#S3)先从当前队列与各类batch的延迟预测估算当前/下一轮预算，再搜索两轮预测总成本，执行一轮后重算；它不预知未来到达，有限搜索也不是全局最优或硬截止证明。Profile/预测器版本、队列/context、预算与真实batch完成时间须共同留存，不能把当前最大可行chunk当跨轮效率最优。

请求进入batch也不表示其TTFT已获保护：它仍需等整批结束。若预测整批会让部分请求超时，可逐个以风险请求作anchor，用其slack约束总容量、扣除Decode工作后强制完成anchor的剩余Prefill，再从不更早到期者选择有价值的可完成子集；这与简单按顺序填满token预算不同。预测/队列模拟、预算搜索与组合选择均有费用，均值误差不提供尾部上界，保护尚可达标者还可能恶化已超时者尾延迟。因此必须连同全部请求、KV资格、过载与公平性另验；不从较高达标数签硬SLO。预测漂移、搜索收益不抵控制成本或尾部不合时，保固定/单步chunk、保守EDF/admission与独立公平队列，不让优化器替runtime确认资源。<!-- source-family:SF-2026-ARXIV-2606-05933 -->

当控制器用上一轮观测调整下一轮的混合 Prefill chunk，先要确认观测与它要约束的执行完成是同一事件。Host 调度回调间隔可能只反映调度节奏或队列活动；异步执行将两个时钟拆开后，回调间隔很短，设备上仍可能有前一轮排队未完。一个受限分支只调整与 Decode 重叠的 Prefill，保留孤立 Prefill 的原路径，并同时对账首 token 与后续 token 的尾延迟。[DLFP 的配对对照与反证](https://arxiv.org/html/2609.38386v1#S6)中，单 A100 / BF16 Qwen3-0.6B 的合成 Agent 负载下 P99 ITL 下降，但 P99 TTFT 上升；更大模型及双卡测试没有复现这个净收益。使用设备完成事件是待验的后续设计，不是已证更好的控制器。设备事件采集、轮次对齐与控制开销都要计费；时钟无法配对、负载漂移或 TTFT 预算不合时，保留固定或更保守的 chunk，并以真实 token 交付和端到端 SLO 重新比较。<!-- source-family:SF-2026-ARXIV-2609-38386 -->

靠近本轮时间目标，也未必让未完成Prefill有效前进：Decode优先后，过多Prefill可能各得极小chunk，反复支付调度与kernel开销。一条[受限活跃控制分支](https://arxiv.org/html/2606.09061v1#S3.SS3)先按剩余sequence slots、token预算与有效chunk粒度限制本轮活跃Prefill数，再检查单请求进展；没有活跃Prefill时另有warm-start，不能把它等同于继续缩小预测chunk。其warm-start公式并不在所有路径重验人口上限或达到最小粒度，预测时间目标也不是硬SLO。作者单GPU/Qwen3-8B、49:1短长prompt对照支持减少碎片这一局部取舍；一般负载下时间预测调度本身还可能慢于固定token预算，不能推广为普遍增益。状态采集、搜索、控制、KV/slot资格和长请求等待共同验收；人口/进展限制不合负载或预测失准时，保固定chunk、保守admission与独立公平队列，不让局部时间误差替runtime签资源安全或有界等待。<!-- source-family:SF-2026-ARXIV-2606-09061 -->

多组副本以相近时刻开始一段不可抢占的 Prefill，可能使新请求同时等所有组空闲。可以把部分等待显式留在调度入口，错开各组启动并按实际已就绪的接收者和剩余 chunk 预算派发，而不是立即把请求送到仍忙的设备队列。[SBS 的受限分支](https://arxiv.org/html/2512.16134v1#S4)改变的是下一次提交机会的分布；均匀错峰的等待式依赖到达与时钟理想条件，调度轮询和 watchdog 不认证有界等待。Decode 的 KV 压力和可接收负载另计，token 数不是实时可用内存。应共同保存到达、入口与设备队列时间，计入就绪信令、空转和重派，并验长短 prompt、过载拒绝、P99 和公平；Prefill 平均改善与 Decode 吞吐是不同实验。在状态与时限不合时保已验固定提交与保守准入，不由平均较快批准所有负载的端到端 SLO。<!-- source-family:SF-2025-ARXIV-2512-16134 -->

预测短请求优先能改善均值，却可能长期挤压长请求；无限加大aging又会反过来拖慢短请求。一条受限折中把“等够久取得资格”和“已经欠一次晋升”分开：每完成 `k` 个短prefill admission赚取一个debt（chunk continuation不计），debt在最老eligible长请求实际admit前保持pending，不能被更多短请求冲掉；但decode、continuation与KV安全仍可延后它。因此quota限制晋升频率，不承诺任意流量下的有界墙钟等待。[QBA的trace-driven模拟](https://arxiv.org/html/2610.17795v1#S3)支持均值—尾部折中而非线上SLO保证：FCFS在部分高负载tail更强，长度误判还可能让均值改善同时两类tail恶化。计数/debt、历史分位数及分类误差需共同记录与校准，不能以M/G/n近似认证真实engine稳定；预测失准或tail优先时保留FCFS、保守fair queue与独立过载控制。<!-- source-family:SF-2026-ARXIV-2610-17795 -->

Prefix命中又会让同长度请求需要的新算工作相差很大：纯FCFS保到达次序，命中优先可减少当前Prefill，却可能让持续到来的廉价命中反复越过旧miss。一个受限折中用缓存收益相对未缓存token数评分，并加入等待时间相对完整prompt基准服务时间的aging；另保到达序列，与快队列按未缓存工作量交错，而不只按请求个数晋升。[Fairway exact-v1](https://arxiv.org/html/2611.02082v1#S4)复用成熟stride思想，但每个step重置计费：它约束本步排在最老请求前的工作量，只有剩余token预算、KV资格与请求槽都满足时才保证其开始Prefill，不承诺跨时间GPU份额、墙钟上界或任意大请求无饥饿。相对aging保护短请求还可能恶化大请求尾部，miss保护会提高高命中流量延迟；近等长时绝对aging已足够，持续过载时median也可能劣于命中优先。Prefix查询、profile、重排与额外cache压力均计费；单卡、单输出token的作者TTFT对照不替正常Decode、tenant公平或生产SLO验收。命中收益不稳、KV紧张或尾部取舍不合时，保FCFS/简单aging、原保守admission与独立过载策略，不让缓存命中率或单步工作界代替服务保证。
<!-- source-family:SF-2026-ARXIV-2611-02082 -->

按请求等待时间晋升能保护一条老请求，却不限制同一个客户在多个请求上累计用了多少服务。也可以把这个公平约束放在缓存排序之前：[DLPM 的受限实现](https://arxiv.org/html/2501.14312v1#S4)为每个客户维护可续补的服务额度，只在有余额且 KV 和 batch 放得下的请求中按最长命中前缀排序。新算的输入 token 在准入时扣账，输出 token 随步扣账；复用的前缀不按重新计算收费。额度暂时不足的客户不能靠更长命中反复加入新请求。当所有排队客户都没有正余额，再补给一轮额度；已准入的请求可继续，因而单轮可超扣，理论约束依赖单请求输入上限与单步批容量。

这个分支约束的是持续有积压的客户之间**按工作计的服务差**，不是请求等待时间、逐 token 延迟或缓存租用公平。命中有利的客户可以用相同工作量完成更多请求，因此验收时要分开测实际算量、请求结果、队列尾延迟和缓存占用。记账权重或工作画像不匹配、需求本来就以等待时间衡量，或跨副本无法及时归并状态时，保留按等待晋升、简单公平队列或有界的本地优先，再按自己的合同重新验收。<!-- source-family:SF-2025-ARXIV-2501-14312 -->

按已获服务排序还有一个回流问题：计数较小，可能是一直在等却没得到服务，也可能只是此前没在等。[VTC 首版的回流校准](https://arxiv.org/html/2401.00588v1#S4.SS1)在客户没有请求留在等待队列、此时新来一条时，才把其计数抬到不低于当前等待客户的最小值；若整个等待队列为空，则以最后离开该队列的客户计数为下界。客户在运行批里还有请求也不改变这个触发条件。比如回流计数为 20，等待客户最小为 80，就在 80 重新参与竞争；抬升的 60 不是实际服务。准入按最小虚拟计数选客户，批容量和 KV 资格仍须满足；输入 token 在加入运行批时计费，输出在生成时计费，二者分别加权。这不是按轮补额度，也不套用上面的缓存计费例外。该服务差界只适用于同一 worker 上两客户在整个观察区间都持续有等待请求，约束随最大输入工作和单客户可占批容量变化，不是尾延迟界。验收应分别记录回流、持续积压、区间实际工作与队列尾延迟；身份或计数跨副本无法及时对齐，或服务目标首先是有界等待时，保留本地公平队列、按等待晋升或保守准入。<!-- source-family:SF-2024-ARXIV-2401-00588 -->

Age 只计等待多久，不能区分新请求逼近 TTFT 上限与已运行请求的 token 间隔快要违反 TBT。过载且 KV 无法全驻留时，可以分别用等待时长相对 TTFT allowance 的虚拟滞后、距上次输出 token 的 TBT 滞后来排列 waiting/rotary queues，在真正 OOM 前主动轮转；当前运行队列也必须参与比较。调度不仅受 HBM admission 限制，还要把本轮实际可搬运 bytes 纳入预算，避免为追赶一个 deadline 引入更长的换入换出阻塞。KV 能全放下时，简单 FCFS 仍可省掉这层轮转。

第一次换出要保存恢复所需的 KV，但换回 GPU 后不必立刻丢弃 host 副本。若同一请求反复轮转，[FastSwitch 的受限实现](https://arxiv.org/html/2411.18424v1#S3.SS3)只写回新增段或 host 已失效的段；这复用的是同一请求的有效副本，不是跨请求的 prefix 命中。独立推进的数据搬运可以和其他请求的计算重叠，但目标块遇到在途冲突要等事件，恢复请求也只有在所需块换入完成后才能重回可运行集合。收益取决于 host 能保留多少有效副本以及轮转频率；测试床的模拟优先级与局部传输对照不证明调度公平或生产尾时延。副本经常被覆盖、有效性不好判断或轮转少时，整份换出换入或受控重算仍更简单。<!-- source-family:SF-2024-ARXIV-2411-18424 -->

还可以把第一次搬运前移：只把已经充分写入、不会继续被当前执行改写的 KV blocks 先复制到 host，抢占时再处理尚未同步的部分，并避免并发复制读到写入中的 block。这里的策略由 scheduler 选择，block 有效性仍由 cache/executor 维护。[SuperInfer v1 §3–6](https://arxiv.org/html/2601.20309v1)在 GH200 与受测 LLaMA/Qwen/Mixtral、ShareGPT/LMSYS 到达负载上支持这种联合机制；Grace 内存的双向传输仍共享实际带宽，不能把 NVLink 标称双向峰值直接作为预算。两类 SLO 的权重改变新请求与老请求的取舍，转移元数据、提前复制和控制开销也会使收益消失；它不是任意负载的公平性或硬 SLO 保证。

<!-- source-family:SF-2026-ARXIV-2601-20309 -->

在线与best-effort请求共用Dense算子时，ready也可以细到layer而非整条request。一个异步分支让BE的attention在CPU执行，在线batch继续前进；只有BE对应layer的attention结果已返回、依赖状态有效，才把其后续Dense工作搭入后续iteration同layer的GEMM。runtime须保存request/layer对应的residual与结果，scheduler只选择已ready工作；不能因一份batch能进入GPU，就把仍等待CPU的BE层视为已完成，也不能将不同layer或token frontier静默拼接。<!-- source-family:SF-2026-ARXIV-2603-12831 -->

[OmniServe的受限证据](https://arxiv.org/html/2603.12831v1)用模块级latency模型预算BE搭载，而非把平均GPU空隙当固定headroom；CPU attention、KV与QKV/结果传输、残差驻留和重组同样计费。作者BF16 Yi34B/Llama70B与A100/多host、指定Poisson在线流量支持该分支，不证明突发负载的硬SLO；无拒绝压力实验与admission实验也不能合并成相同goodput。异步状态不可靠、链路/CPU瓶颈或在线slack不足时，停止接纳BE搭载，保留普通mixed batching、等待ready或专用容量，不由GEMM利用率批准最终token或服务保证。<!-- source-family:SF-2026-ARXIV-2603-12831 -->

### 抢占先定义状态恢复，再选择控制边界

当资源不足时，调度器还必须定义 preemption 语义。被暂停请求的 KV 是保留、swap、offload 还是释放后 recompute，会决定恢复延迟、显存回收速度和公平性。Preemption policy 因而是 memory policy，不只是队列优先级。

如果资源不是暂时让给别的请求，而是将在云方指定的时刻被撤回，解码和搬迁就共享同一个截止时间。收到撤回通知后，[SpotServe v1 §4.1–4.2](https://arxiv.org/html/2311.15566v1#S4)先从撤回前的剩余时间扣除估计搬迁耗时，只安排能在余额内完成并提交的完整解码迭代。低估解码耗时或搬迁耗时，可能让执行错过最迟可搬迁时点；高估搬迁耗时则会提前停下解码，少提交原本来得及完成的进度。若余量只够产生很少的 token，或请求到达稀疏，直接重路由可能比为这点进度付出搬迁代价更合算。KV 转移失败时，退回在健康实例上重算；如果某个必需权重分片的所有副本也已丢失，就必须从存储冷读该分片。

有了可恢复的 KV 状态，才有资格比较两个开工条件：等到有足够容量完成请求，还是先用现有空间生成，必要时驱逐并重算。前者省恢复费，却可能让本可执行的请求空等；后者有机会缩短首 token 等待，却可能拉长后续 token 间隔。[InferMax 的受限对照](https://arxiv.org/html/2411.07447v1#S4.SS5)在内存紧张的单卡负载中用已知输出长度做离线搜索，观察到短输入可从先开工获益，长输入的重算费用则能使结论反转。附录的小规模 vLLM 实验另行观察到部分趋势，不等于在线能知道输出长度，也不证明存在通用的长度阈值或生产收益。比较时须共同计入排队、重算、两段延迟和长请求被反复推迟的风险；恢复成本高或尾部无法兑现时，应保留更保守的准入。<!-- source-family:SF-2024-ARXIV-2411-07447 -->

恢复本身也不能被算成新的服务进度：若刚换回或重算的长请求立即再次成为抢占对象，调度器可能不断支付恢复费而没有输出。可在restore开始前给予短期保护，直到实际生成声明数量的新tokens才释放，并另用age把久等请求变为eligible；[Stint的受限实现](https://arxiv.org/html/2611.20106v1#S5)以此把恢复工作与fresh progress分开。Age门限不是等待上界，保护又会推迟其他请求；host snapshot碎片、有限scatter段数和剩长预测都会改变实际可恢复集合与费用。有限BF16长推理重放中，最坏停顿降低同时median gap、TTFT和pooled tail ITL可变坏，固定输出重放也不检验生成质量；不能把单一最大间隔改善当全人口公平或硬TBT保证。预测训练、host backing、搬移和全部恢复均计费；短输出、无抢占、状态或尾部取舍不合时，保简单FCFS、recompute或原已验offload，不把reload完成当服务已交付。<!-- source-family:SF-2026-ARXIV-2611-20106 -->

抢占频率还须同请求已经累积的状态一起建模，而不只从无切换费的短job优先结论选择。可用单server、只保当前运行请求的受限模型，把随attained service增长的footprint、越过容量后的降速与恢复同一请求的附加工作分开；这时按原计算量估计的负载可能仍低于一，加入慢速尾段与恢复后却不再可稳定服务。[受限排队分支](https://arxiv.org/html/2610.33923v1#S2)提供的是这个分析接口，不是对真实batching、多请求共同KV驻留或swap/recompute流水的完整模型。

一个候选是只在有限的attained-service门限换级，级内服务到下一门限或完成，最后一级运行到完成；新到短请求也不能立即打断当前quantum。更细门限可更早让短job前进，却增加恢复工作，甚至消耗稳定余量；更粗门限与FCFS仍可能在恢复昂贵或状态很大时更合算。原文intrinsic-work与slowdown后service-time的门限时钟未统一，落地前须重定单位与恢复费，不将其完整公式或Algorithm直接当可执行配置。参数分布、footprint/降速与恢复费须按实际model/runtime校准，原分析即使无其他请求也在门限主动抢占的费用口径不能换成免费。监测、队列、KV搬移/重建与所有完成/等待人口一起计费，不由有限门限、单server平均响应或零quantum反例授全局最优、公平、真实tail SLO或生产容量；模型/到达失配时保原非抢占、较粗边界与保守admission。<!-- source-family:SF-2026-ARXIV-2610-33923 -->

不知道最终会生成多少 token，并不意味着第一次入队只能把所有请求放在同一级。若队列给高优先级留的服务量子较短，而首轮迭代必须完成产生首 token 所需的工作，让装不下这一轮的长输入先占高优先级会堵住该队列。[FastServe v1 §4.1](https://arxiv.org/pdf/2305.05920v1#page=5)根据已知 prompt 长度与该模型在目标硬件上的 profile 估计首轮，只进入能覆盖预计首轮的最高优先级队列。后续耗尽量子再结合下一轮估计调整队列，等待门限触发晋升；这用于缓解饥饿，不是等待上界。首轮估计不是实测耗时，也不预测完整请求；入队等级不代替 KV 恢复或执行粒度。轻载、估计漂移或恢复成本占主导时，仍应保留简单队列作对照，分开计排队、搬运和请求完成的尾部。<!-- source-family:SF-2023-ARXIV-2305-05920 -->

### Prefill 的抢占边界不应等于执行 Chunk 边界

把长 Prefill 切成固定 chunks，能在 chunk 结束时让出 GPU，也让 batching 容易实现；但 chunk 越大，短请求越可能被长 chunk 阻塞，chunk 越小又会增加重复调度与 kernel 效率损失。更细的分支把抢占点下沉到 operator completion event：executor 在已经完成的算子边界保存可恢复状态，event-driven scheduler 再根据 SLO slack、剩余 Prefill work 和 ready queue 决定继续、换入或重组 batch。执行粒度仍可为较大的高效 chunk，控制频率不再被它锁死。

这里 scheduler 只拥有下一次 dispatch 与 preemption decision；model executor 仍拥有 operator dependency、已物化 activation/KV 与恢复正确性。每个 operator 边界只检查轻量信号，完整的优先级排序与 batch 选择由请求 arrival/completion 触发，不能把细检查等同于每算子重做全套调度。Tensor Parallel 的各 rank 还须通过同步的 iteration counter 到达同一安全边界再共同暂停；独立暂停 rank 可能停在不同通信点并造成 deadlock。细粒度控制会付出 event、queue synchronization、resume state 和 host scheduling 开销，过于频繁的抢占也可能破坏吞吐；正在执行的单个 operator 仍不可中止，其运行时间构成等待下界，极长输入因此仍可能需要与 chunking 并用。`arXiv:2602.16603v1` 的 exact-v1 只支持 FlowPrefill 在作者披露的模型、trace、SLO、vLLM 实现与硬件上的 operator-level preemption、event-driven scheduling 和实验结果，不证明任意 kernel 或 workload 都能提高 goodput。请求同质、HoL 很弱、event 开销不可忽略或恢复状态不可证实时，应回退固定 chunk、普通 chunked prefill 或 P/D 隔离。

<!-- source-family:SF-2026-ARXIV-2602-16603 -->

GPU让出计算，也不意味着Decode已经获得下一段输入：在跨节点Pipeline中，一份Prefill activation可能比一次Decode消息大得多，若整包占住较慢链路，下游仍会因传输队头阻塞而空闲。可以把Prefill的activation分成固定传输块，块间先发已ready的Decode消息；这里切的是通信payload，不是重新定义Prefill的计算chunk，也不允许下游在依赖不完整时提前消费。Pipeline微批数也不必等于stage数，可按compute profile与当前链路延迟/带宽增加在途微批，以额外驻留和调度费换覆盖bubble的机会。[MoLink的受限实现](https://arxiv.org/html/2507.05043v1#S4)展示这两个互补选择，不证明profile搜索最优或优先Decode没有Prefill饥饿；executor仍需维护分块重组、请求/层/iteration身份和接收ready边界。固定chunk、序列化、队列/CPU推进、全部profile和跨节点状态都计费，过多微批或过小传输块也可能抵消收益。其裁短Azure trace、两4090与固定链路下的平均TTFT/TPOT不是生产尾SLO，租卡/收入估算亦非通用净成本；链路、内存或公平性不合时，保较少微批、整包/较大块、保守准入或本地部署，不由GPU忙碌率批准整个请求已就绪。

上述分支默认输入在 request 到达时已确定；检索、爬取或外部观察继续向同一请求追加、替换 context 时，输入到达本身成为新的调度事件。可以先仅分析优先级、可执行 token 与资源可行性，不分配块或改变执行状态；第二阶段才获取资源、选择未调度的抢占对象，并依实际成本比较 swap 与 recompute。与此同时，按新旧 token 序列的 longest common prefix 保留已有 KV、失效其后的依赖后缀；已经 swap 到 CPU 的后缀也要先失效，不能在恢复时将旧块重新带回。这里是输入状态的修订，不是把一个早已完整的 prompt 切成更多 chunks；可复用状态的具体身份仍由第 45 章承担。

这种两阶段计划/提交给 streaming-context 留出重算与分配取舍，但输入越靠前或更新越频繁，LCP 越短，失效重算和控制成本就越大。作者 H100/H200、Llama-3.1-8B/TP2 与检索 traces 的证据仅测 P/D 分离中的 Prefill 实例，DefaultStream 的 median 改善同时有 P99 退步，不支持完整 TPOT、吞吐或生产 SLO 优势。输入稳定、增量收益不抵重算或失效顺序无法核实时，应回退等待输入冻结、普通 chunked Prefill 或明确重启请求；不能用“流式”名称承诺端到端更快。

<!-- source-family:SF-2026-ARXIV-2604-16395 -->

### 在线优先的抢占必须同时移交 Compute 与 KV

在线和离线请求共用同一推理服务时，离线生成可以提前为抢占准备恢复点。[ConServe 的受限实现](https://arxiv.org/html/2410.01228v1#S4.SS4)在后台把每轮新增的 KV 增量复制到主机，GPU 上的工作副本继续服务离线请求。在线请求需要容量时，可先释放已有可核主机副本的 GPU 块；尚未确认的镜像必须按实际保留状态走重算或常规换出。恢复时可在另一批离线请求 Prefill 期间预取，待数据就绪再合批 Decode。主机驻留、链路带宽、同步和负载画像均要计入预算；容量或尾部余量不合时保留常规换出、重算或专用容量。<!-- source-family:SF-2024-ARXIV-2410-01228 -->

上面的 operator boundary 适合由 executor 保存恢复点；在线请求突发到达、离线 Prefill 又很长时，等待这个边界仍可能太慢。另一条条件分支把控制点下沉到 GPU channel：运行时暂停离线 compute，再将待回收 KV 页映射到共享 quarantine page、回收物理 handles，并把失效 block IDs 交回框架。**无 page fault 不等于 KV 内容仍有效**；框架必须丢弃受影响请求的中间状态，只保留输入和此前已生成 tokens，随后重算恢复。调度器拥有让出与恢复决策，driver/runtime 拥有暂停及映射，模型框架仍拥有语义正确性；[Valve 的受限实现](https://arxiv.org/pdf/2604.07874v1)正是用这个次序解耦安全回收与算子边界。

只让出一次 compute 也不意味着内存干扰只有一次。离线恢复可等待持续 idle 超过校准的 Decode 间隙，避免每步反复唤醒；在线 KV headroom 再用压力反馈调整，回收 handles 时按新增重算 token 成本选择受影响请求。这用 driver 依赖、KV 失效与重算、冷却期空转和反馈漂移换取更快抢占。上述实现依赖 Pascal+ channel context save，多 GPU 优化另需 Turing+ driver flag 修改；压力控制不是任意突发的硬 SLO 保证。硬件路径不可用、强租户隔离优先或恢复正确性未验证时，框架边界抢占及专用容量仍更合理；物理内存层次继续由[第 54 章](./54-gpu-memory.md)承载。

<!-- source-family:SF-2026-ARXIV-2604-07874 -->

### Exclusive Batching 的 Phase Switch 是 Workload-dependent State

Mixed batching 在 Prefill 与 Decode 可以高效共批、硬件带宽充足时减少空隙，是现代 serving 的合理默认；若 engine 只能 exclusive batching，或 Prefill–Decode interference 抬高 mixed step 的边际成本，固定“优先 Decode”或“空出一个 slot 就 Prefill”都会忽略 phase switching 的真实代价。此时调度对象不仅是等待请求，还包括当前 busy/idle slots、保留的 KV、输入长度分布、输出 completion hazard、GPU bandwidth、model size 与 memory headroom。

exclusive scheduler 可以把切换阈值 `k` 定义为 Decode 阶段累计空闲 slots 的数量：过早切换会让少量新请求承担固定 Prefill 开销，过晚切换则让 slots 空转并增加排队等待。在线 controller 从近期输入、输出长度窗口估计 workload，再联合选择 threshold 与 memory-safe batch size；只有通过 KV-aware feasibility gate 的 batch 才能进入下一 Prefill phase。若 bandwidth、model 或 workload crossover 改变，hybrid policy 还可在 mixed 与 exclusive mode 间切换，而不是把某一种模式升级为全局真理。

收益是把 phase interference、空槽浪费与 KV 容量放入同一个调度决策；代价是 hazard estimation、滑动窗口和 mode-switch 成为新的控制状态，分布骤变、估计误差、固定点振荡或尾延迟偏置都会让理论 threshold 失效。论文的吞吐收益绑定 RTX PRO 6000/H200、受测模型、token budget、batch-size sweep 与 saturated workload；它也明确不支持 mixed 或 exclusive batching 的普适支配关系。高带宽大模型、并发不足、严格 tail-SLO 或估计尚未校准时，普通 mixed batching、固定阈值或 P/D 分离仍是应保留的 fallback。

<!-- source-family:SF-2026-ARXIV-2606-00516 -->

若同一组 GPU 还按模型层组成流水线，切换成本就不只是少数空槽。Prefill 与 Decode 频繁交替可能让旧微批排空、新微批重新填满各 stage；反过来，长期不切换也会让逐渐变薄的 Decode 微批占住流水线。[TD-Pipe](https://arxiv.org/html/2506.10470v1#S3)在离线任务中延长同类阶段：用预测输出长度估算未来采样点的 KV 峰值，限制可接纳的 Prefill；Decode 中暂留较大微批的部分请求，再补给较小微批，以请求数近似负载，最后比较继续处理低利用率微批和承担切换气泡的代价。

这里是同一组设备上按时间分开两阶段，不是把 KV 交给另一组设备；按层流水线仍有卡间激活传输。预测少量采样点也不是显存硬保证，批内上下文长度差异会削弱按请求数均衡的效果。作者只在单节点 PCIe 的 L20/A100 配置上以整批离线吞吐评价，不能替代在线 TTFT、TPOT 和公平等待验证。如果不能让新请求等到下一段 Prefill，或预测与切换开销不合负载，应保留分块共批、普通流水线或物理分池等已有路径。

<!-- source-family:SF-2025-ARXIV-2506-10470 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-37626:start -->
Phase 与batch可以切换，Attention 的并行布局却常在启动时固定；同一批轨迹不断增长后，原 TP/DP/CP operating point 也可能不再合算。另一层 controller 将 projection weights 的分片与 KV ownership 分开，例如让 head-free MLA history 按请求归属，同时对 projections 做 TP，并交换 query/output；它增加一种并行选择，不普遍取代 TP 或 CP。切换前先比较权重/KV manifest，复用兼容状态、只迁移差集，并在 decode-step 或 batch boundary 的完整 snapshot 上让所有 ranks 共同交接。迁移必须包括 causal prefix、position、indexer及模型所需附加状态，传完且提交后才释放源页。

Feasibility gate 要同时满足目标稳态与转移中峰值 HBM，再结算测得的 step cost、switch cost 与 hysteresis，不能因目标布局长期可放就允许短时超配。[SPLASH v1 §3–5](https://arxiv.org/html/2609.37626v1)的低切换占比以特定长 Context 的目标-ready Prefill step 为分母，不是通用 Decode overhead；部分可计时目标仍因内存不可行而不能被调度。布局优势依赖 Attention/head 结构、batch与互联，短请求、模式稳定、状态不兼容或迁移成本高时，启动固定布局仍更简单。基础并行原语归第36章；本章拥有的是 live-layout 选择、容量验收与共同 handoff，而非改写模型状态含义。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-37626:end -->

Speculative verification 还要求 scheduler 比较 expected accepted progress 与 batch opportunity
cost。固定 verify length 可能让低 prefix-survival 的 suffix positions 挤占其他请求的
Decode capacity；动态 policy 又依赖 calibration 和 engine throughput profile。第 48 章
定义其语义与局部机制，本章只负责把 verification work 放进全局 token budget。

### Decode Batch 的 Critical Path 还取决于 Prefix Length

Continuous batching 先解决了“整批等待最慢请求结束”的空洞，但同一 iteration 中按 arrival 或 request count 混合请求，在 attention 长度接近时才近似合理。共享 batch 中的 resident prefix/KV 长度高度异质后，较长序列会抬高该轮 attention work，并让较短请求跟着最重路径等待；因此 slot 数相同不再代表 iteration cost 对齐。

Speculative Decode 还可以逐请求改变 draft 长度，但这些长度共同组成一次 target verification batch：某请求的局部接受率或吞吐最优点，并不独立决定这轮所有请求的 latency。可先离线 profile 阶段费用，再用在线不确定性模型提议长度，以执行中的 batch 时间修正选择；draft 与 verification 分 stream 或分配不同 SM 资源，只改变执行排布，不消除共享 HBM、cache 和队列竞争。

[有限分阶段调度实例](https://arxiv.org/html/2604.20503v1)支持这种 request-control 与 batch-cost 的分责，局部 GP-LCB 目标不是全局 SLO 证明。提前剪掉 draft suffix 后 pad 回 shape，也不自动保留 target sampling law；误剪时的完整 target logits、拒绝残差和 frontier 恢复必须由验证器另行闭合，不能由 layout 相容代签 lossless。两小时 profiling、context pool、探测与全部共享资源都计费；负载漂移、恢复语义不明或净费用回归时，回到固定/保守 draft 长度、完整 verification 与原 continuous batching。

共享 batch 还存在 max-driven 成本外部性：一个超长 active context 会提高整步 KV traffic，却可能只按自身 token 付费。调度器可以限制同 batch 的 context 差距，或在成本与公平目标间采用 size-aware 顺序；这会损失部分 work-conserving throughput，也可能延迟长请求。FCFS 仍适合需要可解释先来先服务的场景，只有资源外部性成为主要瓶颈时才切换。
<!-- source-family: arxiv:2608.02244v1; daily: 2026-08-04; semantic-body-binding: max-driven-batch-cost-fairness -->

prefix-aware regrouping 把每个请求的当前 KV length、增长速度和 batch membership 交给 iteration scheduler，在不改变请求语义和 KV owner 的前提下，尽量让相近长度的 Decode work 同轮执行。它能减少 batch 内部 padding/critical-path 浪费，却会增加重组频率、queue fragmentation 和短请求偏置；长度分组过强还可能牺牲 tenant fairness、prefix locality 或 deadline。scheduler 因而必须把 regroup 与 aging/EDF、KV residency 和实际 iteration telemetry 联合，而不能把“prefix 更接近”当作唯一目标。

如果异质性已持续跨过单个 worker 的批内调度域，可以进一步让不同实例承接不同长度区间。自回归前缀随生成增长，请求可以在越过边界后携带 KV 交给较长区间，不必一直混进原组。[L4 的受限实现](https://arxiv.org/html/2512.19179v1#S4)用慢时标调整长度边界，快时标按 token 负载协调迁移；目标没有空闲槽、搬运并发额度耗尽时留在源端继续。这不同于只换一批同轮请求：迁移前后仍须保持同一生成进度，目标 KV 落位且接管完成才可释放源状态，双侧驻留与链路竞争都要计入净收益。

同栈单组对照没有利用长度分工，每实例一组的长链又因交接和失衡反退，组数并非越多越好。原测是 vLLM 原型、FP16、H20/L40 与 ShareGPT 派生 Poisson 到达；其 SLO 以轻载 TTFT/TPOT 倍数构造，不能代线上绝对目标。流量低、长度相近、显存压紧或迁移无法在延迟预算内摊销时，保留普通连续批处理或不迁移的局部 regrouping。 <!-- source-family:SF-2025-ARXIV-2512-19179 -->

若接管发生在端侧与云端的不同模型之间，能够延续的是用户已经收到的前缀，不是源端的 KV。[DiSCo 的受限流式分支](https://arxiv.org/html/2502.11417v1#S4.SS3)先决定请求从哪一端开始，再在生成中决定是否交接；接收端依据交接前缀准备续写，前缀可包括源端尚未交付的缓冲输出；已交付给用户的部分保持不变。论文在同词表时传 token ID；词表不兼容时，工程上须改用可对齐的文本等表示并验重分词。缓冲用来覆盖接管等待，源端先继续，目标就绪后才换提交权。不同模型的后续分布可以不同，所以要另外验文本质量与重复／漏发；双端并行、重建前缀、网络和队列都要计费。网络波动超出缓冲或端侧模型不能可靠续写时，保原单端或只在新请求改变路由。<!-- source-family:SF-2025-ARXIV-2502-11417 -->

这里还要区分“长度相近”与“prefix 相同”。较大的异质 batch 可以提高名义 occupancy，却可能破坏 shared-prefix KV locality；较小但 prefix-homogeneous 的 batch 反而减少重复读取和执行。一个受限 controller 可用 prefix tree/哈希索引维护候选簇，再让 scheduler 在 batch size、prefix reuse、等待时间与 fairness 之间选点；索引只提供 locality proposal，runtime 仍以真实 KV identity 和 iteration telemetry 验证收益。它用更高的队列碎片、树遍历与 workload-dependent policy 换潜在 locality，热点 prefix、低并发或分布漂移时会饥饿冷门请求；越界时回退普通 continuous batching、aging/EDF 与更大的混合 batch。exact-v1 的 RL scheduler、Chunked Hash Tree 和 vLLM/SGLang 结果只属于作者披露模型、硬件、prefix 分布与并发，不给出通用 SLO 最优点。

<!-- source-family:SF-2026-ARXIV-2605-06046 -->

请求稀少、长度相近、严格 FIFO/tenant isolation 或 regroup 成本高于节省时，普通 continuous batching 仍是更稳的 fallback。`arXiv:2605.23389v1` 的 §3 与 §5 支持作者 prefix-aware batching 机制和披露 workload 中的评估，§6 不证明跨模型、硬件、并发分布或 tail-SLO 的通用最优调度。

<!-- source-family:SF-2026-ARXIV-2605-23389 -->

离线批量服务能等一批请求再排队，因而可利用在线请求不常有的自由：相同前缀的请求连做，能省下重复 prefill；但整段队列若都偏算力或都偏显存带宽，另一种资源可能闲着。[BlendServe 的有限方案](https://arxiv.org/html/2411.16102v1#S3)在前缀树的子树上附加算力相对内存的用量估计，优先拼接互补子树，仍尽量成簇复用前缀。预测和重新排序本身有成本，互补也可能被长度偏差、峰值显存或前缀失效抵消。它解决的是延迟较宽松的吞吐取舍，不证明在线排队和公平性也能获益；负载相近或延迟约束变紧时，保普通前缀批处理或带优先级的在线调度。<!-- source-family:SF-2024-ARXIV-2411-16102 -->

全批已知时还可以缩短共享 KV 的寿命，而不只提高命中率。[BatchLLM](https://arxiv.org/html/2412.03594v1#S4.SS2)先计算前缀树各分支的 token 复用收益，再将候选折成单层前缀组，以牺牲部分多层复用换取更简单的批内依赖与算子。组内先算共享前缀，再消费各请求的独有后段；组完成即释放共享 KV，不靠事后 LRU 判断还有没有消费者。重排是另一项决策：可让估计 Decode 相对 Prefill 更重的组提前，再用 KV 水位和 token chunk 上限决定一轮能补多少 Prefill，而不以固定请求数替代显存核算。全批 prompt 可知不意味着每条输出长度已知；组内结束时间分散时，共享状态仍可能被慢请求占住。

因此要把树预处理、组重排、剩余驻留和额外 kernel 成本都计入作业吞吐。原文 v1 的离线对照以有前缀缓存与 chunked-prefill 的 vLLM 为参照，不同共享长度与 GPU 的收益不同，不证明流式尾延迟或租户公平。如果窗口里看不到足够完整的批、前缀重合不足或在线请求等不起成组，仍保留逐请求 admission、可复用缓存与原先的优先级策略。<!-- source-family:SF-2024-ARXIV-2412-03594 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2610-03088:start -->
Length-aware 分组也可以只改变同一 iteration 内的 attention 执行，而不改变参与请求集合：先按已物化的 context length 形成 cohorts，KV 更新和 dense/MoE traversal 仍执行一次，仅分别启动 attention。这样区别于把长请求排到下一轮；新增 launch、较小 cohort 与 kernel shape 的成本必须进入同一 profile，只有保守预测的净收益足够才拆，否则执行原整批。工具返回后的 logical ready 也只是 eligibility，恢复 KV、补齐 prefill 与容量可行性仍决定能否进本轮；state-preparation cost 可与 ready-wait aging 联合排序，但 oldest-first guard 只能保护当前候选 frontier 中 HBM-feasible 的请求，不能许诺所有请求的硬等待上限。

这种细分用额外 profile、launch 与状态准备账本换更短 critical path；模型、KV 表示、GPU、拓扑或 engine 改变时要重校。[Coda 的受限实现](https://arxiv.org/html/2610.03088v1)只验证披露 FP8 Qwen/A100 与 agent trace，SSD tier 未配置；TA-only 在一个低负载切片的 SLO throughput 反退，完整方案相对 vLLM 的一个 p95 TBT 切片也变差，因此吞吐改善不等尾延迟处处下降。长度接近、低并发、额外 launch 无净收益或 profile 越界时，保留普通 continuous batching 与整批 attention；request/KV owner 和 token commit 语义不随 cohort 选择改变。
<!-- semantic-body-binding:SF-2026-ARXIV-2610-03088:end -->

长度异质性还可以在一个 attention route 内处理，而不先把请求分成多次独立 launch：直接沿原生 block table，为每个 row、共享 KV head 和非空序列 split 发出紧凑 task，再以真实 row length 限定读取范围，最后归并各 split 的 online-softmax 统计。它保留整批请求与分页身份，却避免精确长度分桶的 launch 膨胀及矩形 split grid 的空工作；代价转移到工作表构造、临时归并状态和额外 merge kernel，不能只用并行 CTA 数替净延迟签字。

[PersistentKV v1 的受限调度对照](https://arxiv.org/html/2606.26666v1)在 RTX3060、FP16、固定 GQA/page shape 与合成 8K–64K traces 中，冻结校准参数后只测一份 held-out seed；这是 attention harness 的同步 wall time，不是完整模型或生产 SLO。单次 FlashInfer kernel 仍更快，B4 的 merge/launch 成本不能摊薄，CUDA graph 与 atomic fused merge 也未解决，故保留原 kernel fallback；B1/B8 的局部收益不授权普遍替换。结构 launch 计数不是硬件 occupancy 实测，profile、metadata、全部 merge 与质量检查都付费；GPU、形状或流量变化后重新校准，无净收益时执行原整批 native-paged 路径。<!-- source-family:SF-2026-ARXIV-2606-26666 -->

不论选择哪条拆分路径，试算的任务数都要和实际工作表对得上。[FlashInfer 0.2.0.post2 的 prefill 修正](https://github.com/flashinfer-ai/flashinfer/pull/728.diff)中，KV 为空但仍有 query tile 的请求，每个 query tile 仍需一个 KV 占位任务。旧试算把空 KV 算成零块，因而低估展开后的 batch；修正只给试算中的 KV 长度加下界，使空行计数与任务构造一致。占位不增加可读的 KV，kernel 仍按真实长度限定读取。验收要把空 KV 行和极端长短请求放在同一批，分别核对试算块数、实际任务数与 workspace；其他 backend 的空行规则须单独确认。<!-- source-family:SF-2025-FLASHINFER-728 -->

工作表分开，并不要求 GPU 分开启动两个 kernel。[FlashInfer 0.2.4 的 POD](https://github.com/flashinfer-ai/flashinfer/blob/v0.2.4/flashinfer/pod.py) 把单条 Prefill 的 Q/K/V 和一批 Decode 的 Q 与 paged KV 交给同一个 kernel，分别返回两侧输出。它只执行上层已经排定的工作，不决定请求准入或 KV 槽位，也不合并两侧状态。[当版构建差分](https://github.com/flashinfer-ai/flashinfer/pull/956.diff)暂去掉 POD 的 AOT binding 和相关 CUDA 源文件的预编译，Python 仍保留按 URI 的 JIT 分派；这既不等于完全不可用，也不承诺给定制品和环境必能编译。应分别核对任务形状、实际构建路径和完整请求的 TTFT、TPOT；前提不满足时仍可用独立 kernel 和原调度方式，不用合并一次调用代替收益验证。<!-- source-family:SF-2025-FLASHINFER-024-POD -->

### 从固定 Workload 隔离到 SLO 约束的 Co-serving

为峰值流量预留的 inference GPU 在低谷期会留下计算余量。最稳妥的旧方案是把 inference 与 fine-tuning 放在不同设备：状态和故障边界清楚，tail latency 容易解释，在容量充足或 SLO 极严时仍应优先。约束变化出现在 GPU 稀缺、流量突发且持续需要 LoRA adaptation 的环境；粗粒度 time-slicing、MIG 或独立 batch 无法跟随 sub-second request fluctuation。

Co-serving 不能把“当前利用率低”直接等价为“可以启动训练”。Inference prefill 与 LoRA forward 可以共享冻结 weights 和部分执行结构，但 backward 会占用 compute、memory、activation 和较长 kernel window。调度器必须先估计保留给未来 inference 的 headroom，再对 fine-tuning work 做可暂停的 admission：

```text
observed inference load
+ TTFT / TPOT SLO slack
+ graph-aware latency profile
+ training forward / backward cost and memory
→ admit, throttle, pause or resume fine-tuning
→ online correction from measured interference
```

推理的计算余量可能一轮就变，若训练只能以完整序列为单位执行，估出来的短租约就用不上。[FlexLLM 的 token 窗调度](https://arxiv.org/html/2402.18789v1#S6)先排推理，再按估计的本轮余量选择 PEFT 前向或反向的窗口大小。前向保留因果 Attention 需要的 Q/K/V；反向从末窗向前，[先累加后续 token 对较早 K/V 的梯度](https://arxiv.org/html/2402.18789v1#S7)，轮到较早窗口时才能用完整贡献继续反传。这里切分的是工作，不是 optimizer step，也不能把训练的梯度缓冲当成推理 KV。窗口以及保留的 activation、K/V 梯度要占显存，训练与推理仍会相互干扰；原文的 A100 受限混合负载只说明该实现能利用部分余量，不证明任意流量的尾延迟达标。预测不准、显存不足或观测到 SLO 风险时，应缩小训练配额、暂停训练或回到专池。<!-- source-family:SF-2024-ARXIV-2402-18789 -->

这是一种受 SLO 约束的 alternative branch，不是训练 scheduler 接管 inference。Inference runtime 仍拥有 request admission、batch 和 KV；training runtime 拥有 optimizer、gradient 和 adapter commit；co-serving controller 只拥有二者之间的瞬时资源租约。它增加 latency-model drift、CUDA graph/eager path 差异、activation residency、preemption granularity 和故障隔离风险。只有在实际 trace、目标 engine、adapter workload 和 tail-SLO 下重新校准后，才能把空闲算力视为可用容量。

同卡共置时，队列优先级并不能撤回已经运行的线程块，也不能让两个 kernel 不再争用同一份带宽。若普通 kernel 的工作映射可重排，可以改变 block 的线程占用，为关键任务在同一 SM 留下驻留空间。还可以限制每次提交的 grid 分片，以缓解多个 SM 同时访问共享缓存和显存造成的争用。[Miriam 的受限对照](https://arxiv.org/html/2307.04339v1#S8)在 RTX 2060 与 Jetson Xavier 上运行闭环关键 AlexNet 与普通 CifarNet；两台设备的总吞吐都提高了，但相对各自的顺序执行基线，关键任务端到端延迟分别增加 21% 和 28%。分片选择、额外 launch 和剩余干扰都要计入；内核不能安全变换或延迟预算过紧时，保留有界顺序执行或隔离。这里的延迟对照不是尾延迟、生产 LLM 共置或硬时限的保证。<!-- source-family:SF-2023-ARXIV-2307-04339 -->

## Routing、Placement 与 Autoscaling

单个 engine 内安排好一轮，并不表示集群知道该把请求送往哪里。下面三类控制读取相近的负载证据，却拥有不同时间尺度和提交权限。

本节先看异构与全局负载，再把 prefix 的计算收益与迁移/驻留成本放回同一选择。一个可用的 router 应比较“新增请求以后”的队列与状态，而不是只看路由前的空闲数；目标 endpoint 最终仍可因容量、状态未就绪或 SLO 风险拒绝提案。

入口回压和副本并发还应分别记账。[Ray Serve 2.10.0 的 Router](https://github.com/ray-project/ray/blob/ray-2.10.0/python/ray/serve/_private/router.py#L451-L493)可以给一个调用方的待分配请求设限，计数覆盖解析上游依赖、挑副本到派发，退出该分配流程就归还；请求随后仍可能占用副本的执行额度。默认不限；局部限额只控制这部分积压，不给全局并发、排队时限或 SLO 作保证。验收时分别看派发前阻塞、拒绝、派发后在跑与完成；否则下降的入口积压可能只是把工作移到了副本。<!-- source-family:SF-2024-RAY-2-10-0-ROUTER-BACKPRESSURE -->

Routing 选择已有 endpoints，考虑 queue、KV locality、adapter 与 topology；placement 决定 model workers/parallel groups 位于哪些 GPUs/nodes；autoscaling 根据较慢时间尺度的 demand 改变 endpoint 数量。

把三者混成“调度”会导致错误控制。例如 EPP 把请求路由到某 Pod，不能替代 Kubernetes GPU scheduler 为 Pod 找节点；engine scheduler 让 token 进入下一 iteration，也不能创建新 GPU capacity。

但扩缩容看到的忙闲，并不只由请求量决定。对一次性、不可抢占的 DNN 请求，设备空闲时立刻派发能缩短当前等候；若每批的固定开销很大，连发小批却可能先把设备跑满、再耗尽达标吞吐。[一种有界等待策略](https://arxiv.org/html/2308.07470v1#S4.SS3)先从最紧的完成期限扣掉网络预算，再减去多接一个请求时的批执行估计，得到等下一项的最晚时点。批已足够大、估计不稳或期限逼近时，保留立即派发当前可行批的选择；允许短等不等于占住设备，估计也不保证按时完成。弱合批的 BERT 工作点几乎没有收益；[容量信号对照](https://arxiv.org/html/2308.07470v1#S5.SS3)来自模拟 GPU 和指定到达过程，不是流式 LLM 扩缩阈值。验容量应共同看批大小、全请求尾延迟和拒绝、达标吞吐及设备忙闲，并把等待、测量、传输与副本重配置计入成本。<!-- source-family:SF-2023-ARXIV-2308-07470 -->

### Heterogeneous Offload 必须同时预算 Preemption 与 State Transfer

固定放置在同构 GPU 上最容易预测；设备异构或显存紧张后，offload 可扩大可服务集合，但 scheduler 必须拥有算子/权重 residency、迁移时间与 preemption checkpoint，不能只按空闲容量路由。收益是提高利用率，代价是迁移抖动、恢复状态和尾延迟；SLO 紧或迁移成本不可测时回退静态 placement。<!-- source-family:SF-2026-ARXIV-2605-19593 --> exact-v1 §3–5 只验证其异构设置，§6 不支持通用 offload 阈值。

抢占后的去向还取决于单机内的异构执行条件。[一条受限共享内存SoC分支](https://arxiv.org/html/2506.24045v1)将可静态编译的token算子融合、分块交给NPU，动态attention与部分Decode留给iGPU，再让runtime依据kernel profile、reactive优先级及共享DDR压力选择下一次dispatch与proactive搭载。这里优先级、已ready依赖、带宽余量和恢复状态必须同时满足，而不只找一个空闲加速器；当前kernel仍要跑完，layer进度、KV与前驱activation的指针有效也不证明全切换零成本。单reactive、不过RAM、工具不争NPU与graphics预留是受限前提，standalone profile、chunk尺寸和估计slack不是任意突发的硬deadline。应共同保存HEG/编译与kernel版本、真实带宽/驻留、优先及aging状态，分别验reactive首响应、后续输出与proactive完成/丢弃人口；均值TTFT改善不能盖住后台吞吐代价。编译profiling、协调、缓存及异构执行全计费，估计漂移、资源超订阅或状态不可恢复时，停止机会搭载，保留保守队列、固定映射与独立容量，不由共享地址或局部CPU对照签发普遍SLO与总费用优势。
<!-- source-family:SF-2025-ARXIV-2506-24045 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20723:start -->
边缘设备上的 partitioned inference 还要求 scheduler 显式管理依赖与 residency。CROWDio 类路径让设备一次
JIT-load 一个 DistilBERT partition，按 1:1 依赖流式传递并压缩 payload，再以分层策略给异构 Android 节点派工；
这样把“模型放不下”转成可调度阶段，却增加 cold start、zlib CPU、网络和单 partition 保守驻留成本。论文仅覆盖
五台设备与线性 partition topology；依赖图更复杂、链路不稳或高内存设备被保守策略浪费时，应回退本地完整
模型、静态划分或云端执行。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20723:end -->

连续输入还需把“每个请求多久交付”与“多久能交付一份新结果”分成两个SLO，而不是由模型名称选择并行方式。在单次模型可装入设备时，可先以batch或多任务共享资源；模型本身放不下或单次太慢时才引入分片。若连续帧或交互输入之间允许独立处理，还能将不同输入交替派给多个完整模型/分片组，用request-level副本并行满足更新频率；跨帧凑batch则以额外等待换利用率。[EPARA的受限edge分支](https://arxiv.org/html/2511.00603v1)把这两层选择与较慢的service placement结合，不能由更高aggregate rate推出每个输入低延迟、状态化帧可任意交错或最新输出仍属于当前请求。请求/帧序号、模型与KV身份、交付频率和基础deadline须共同保存，取消或过期结果仍由runtime处理。<!-- source-family:SF-2025-ARXIV-2511-00603 -->

预先放置把在线候选缩到已有endpoint，却也使路由依赖周期状态：过期的空闲能力会多转发，扩副本和重加载尚未完成时不能先承诺容量。频率目标按完成比例计出的goodput与逐请求deadline成功是不同分母，应并列报告超时/拒绝、结果时效、全部模型与副本费用；跨帧等待、profiling、MPS干扰、同步、offload和权重搬移都占预算。有限旧GPU testbed与跳过实际网络/模型计算的扩规模模拟不组成线上SLO保证，也不让资源近似界代替实际执行。输入依赖、状态新鲜度或净容量不足时，保留有序单路径、较保守batch/固定placement与明确defer/reject，而不靠更多副本或比例goodput签发正确交付。

多个模型共享固定 GPU 池时，逐模型只看 queue、KV 占用或 token/s 也不能直接决定谁该拿下一张卡：不同模型每卡的服务能力不相同。可先在同一测量窗口把需求换算成相对其本模型已校准服务能力的 deficit，再由容量控制面选 donor 与 receiver，先做有界的紧急救援、后做慢速再平衡；routing 只在新 endpoint 可接收后切流，旧副本排空才释放资源。这样获得跨模型可比较的容量信号，代价是校准漂移、热切换延迟、状态排空和频繁搬移风险。单模型稳定负载仍可用独立 autoscaler；校准失效或没有安全 donor 时不能借走别人的 SLO 容量。[共享 GPU 受限实验](https://arxiv.org/html/2609.29160v1)覆盖披露的 A100 集群与三模型 trace，尚不证明 PD 拆分或大规模 fleet 的 tail SLO。
<!-- source-family:SF-2026-ARXIV-2609-29160 -->

整卡转移之外，长尾模型突发不同步时，也可以让同一张卡内的 KV 预算随请求流动。[Prism 的受限分支](https://arxiv.org/html/2505.04021v1#S5.SS1)让各引擎保留独立的虚拟范围和模型布局，按需映射物理页；页变空后才解除映射，把可用容量归还共享预算，并非共享 KV 内容或任意抢占在用页。全局用 SLO 加权请求率与剩余 KV 容量估算压力，以此建议模型放置、闲置驱逐和重新激活；真正接纳哪个请求，仍由本卡共享队列结合紧迫度与可用 KV 决定。压力比不是已保留的页或尾延迟保证，重新放置也不免权重重载、映射、排队与在途状态处理。现有对照限定在 H100 上回放两类生产轨迹，不能把达标改善单独归给页映射。模型稳定独占、租户需要隔离或切换开销吞掉收益时，静态配额或独立实例仍有优势。这里调节的是同时服务期间的 KV 容量，和后文冷启动交接期间暂借空页来装载权重是不同决策。<!-- source-family:SF-2025-ARXIV-2505-04021 -->

同质、Prefill/Decode 共驻的副本池中，路由还可用一个简单乘积把 prefix 复用与当前负载联动。令 `P` 为候选副本需要新算的 prompt tokens 加已排队的 Prefill tokens，`B` 为其等待和运行中的请求数，选择较小 `P×B`，使少算 Prefill 只有在 Decode 负担也合适时才成为优势。这是两个代理量的组合，不是精确新增请求延迟，也不替代 endpoint admission；异构模型、独立 P/D 池或形状差异明显时，下面的显式延迟模型仍有必要。

乘积仍会被热门 prefix 的小 `P` 吸向热点。若某类请求占比为 `x`，持有它的副本为 `M`，其余副本为 `Mbar`，`x/(1−x)>|M|/|Mbar|` 表示该类流量相对可承载副本过密；这只是简化流量模型的危险条件，不是稳定性定理。可先以短窗口发现高命中类，再在首警报后观察这些副本仍被连续选择且 multiplicative score 继续偏小，才将它们暂时排除，但新增窗口、门槛和指标延迟都要验收。[同质 co-located 对照](https://arxiv.org/html/2603.15202v1)中也有平均 TTFT 退步，故 proxy 漂移、热点未受控或 SLO 不达标时，应回退已校准的负载阈值或延迟预测策略，不能把少调权重写成无参数、无条件的最优路由。<!-- source-family:SF-2026-ARXIV-2603-15202 -->

### 全局 Routing 需要延迟模型，不是只广播 Queue Length

单集群且 worker 近似同质时，轮询、power-of-two choices 或局部队列最短路由已经合理；跨 cell、跨地域及异构 model/hardware 后，同一个 request 的 service time 与队列影响不再由一个实时负载数概括。更完整的控制链使 root router 只负责跨 cell proposal，leaf router 收集 server capacity 与 probe evidence，版本化 latency model 估计“此刻新增一个 request”的边际延迟，再由 routing policy 在允许拓扑上提交选择。

分布式 probing 消除集中控制面的响应瓶颈，但只能生成带 freshness 和 uncertainty 的 observation；它不能成为强一致库存，也不能替代 endpoint 的最终 admission。学到的 latency function 能吸收 model、hardware 和 request-shape 差异，却会引入 delayed feedback、探测开销、模型漂移和拥塞振荡；当反馈过期、network partition 或未知 workload 超出校准域时，应回退到保守容量阈值、本地队列或静态 cell affinity。`arXiv:2609.21079v1` 提供了 Google DLB 的两层 router、P2P probing、延迟模型、流式/离散 routing 分支与 22 个月部署案例；作者的 latency 降幅只属于披露的迁移和内部基础设施，不是通用 SLO 保证。

<!-- source-family:SF-2026-ARXIV-2609-21079 -->

延迟预测器若持续从在线请求学习，训练人口也会被自己的路由改变：选择影响后续 prefix 驻留与负载，只有被选 endpoint 才产生这次实测 TTFT，未选项不是反事实真值。一条受限分支将决策时请求/实例快照与观测负 TTFT 对齐，用固定大小的近期 FIFO 加按残差与表示多样性保留的 replay 联合更新共享预测器，再异步替换推断版本；这避免只留近期而遗忘旧工况，或保存全部历史却让旧分布与训练费用无限增长。独立 gateway 事先计算 heuristic，冷启动、特征越训练范围或 RPC 失败时回退，但逐特征范围不认证联合分布内、实际 cache hit 或容量可接收。[有限在线对照](https://arxiv.org/html/2606.00946v1#S5.SS5)支持这种更新分工，不保证无偏、普遍收敛或全局最优：贪心 TTFT 仍可能驱逐未来共享 KV，长 prefix 的候选收拢也需另付校准与局部拥塞代价。状态采集、推断、训练/回放、数据库与专用资源均计费；反馈陈旧、cache/工况失配或净预算不合时，保留原 prefix/load heuristic、固定池与 endpoint admission，不由学得即时奖励替代 TPOT、完整响应和 SLO 验收。<!-- source-family:SF-2026-ARXIV-2606-00946 -->

### 低带宽拓扑要联合预算 Hops、Bytes 与 Steps

单数据中心、高带宽互联中，固定 pipeline placement 与局部通信优化通常足够，稳定拓扑也让故障和 tail latency 更容易解释。GPU 分散在低带宽、跨地域节点后，只看空闲显存或单跳带宽会失真：少放一个 transformer block 可能增加每个 decode step 的跨节点 hops；为了减少 hops 而 offload KV，又会引入 host-memory traffic；lossless compression 改变每跳 bytes，speculative decoding 则可能改变完成同样输出所需的串行 decode steps。

因此 placement planner 应在同一 GPU-memory constraint 下联合选择 block consolidation、KV residency/offload、pipeline hops、micro-batch overlap、lossless communication representation 与 speculative-work budget。Planner 只提出 versioned plan；cache owner 确认 KV location，communicator 确认 payload/epoch，runtime 才在 plan boundary commit，autoscaler仍负责未来 capacity。第 48 章仍拥有 draft、verify、acceptance 与 committed-token correctness；本章只把已定义的 speculative work 纳入低带宽全局计划，不能把这些 authority 合并成一个吞吐分数。

联合优化可以在低带宽环境减少通信暴露，却把 host CPU memory、压缩/解压、dynamic-program cost、拓扑漂移和故障恢复带进 serving contract。高带宽同构集群、KV offload 反而更慢、压缩收益不足或 topology/SLO 无法准确建模时，固定 placement 与普通 pipeline 仍更可验证。论文结果只绑定其 internet-scale testbed、模型和公开配置，不证明通用去中心化服务优势。

<!-- source-family:SF-2026-ARXIV-2604-21072 -->

固定流水线也不必让每个阶段长得一样。同构、高带宽时，等层数和等 TP 度是容易校准的起点；在固定异构 GPU 池中，它们却可能让某个阶段装不下，或者让较慢的计算组限制整条流水线。[HexGen](https://arxiv.org/html/2311.11514v1#S3)允许不同 PP stage 选择不同层数、GPU 型号和 TP 度，但同一 TP 组内仍是同型号 GPU、等分张量；阶段之间由各组的 leader 交接激活，再由接收组广播。作者在同一异构池和同一副本分配搜索方法下比较允许与禁止这种不对称布局，只说明在该配置和请求条件下，放宽阶段约束可以找到更好的计划。选型仍要逐卡验权重、KV 和工作区，核对最慢组、跨阶段流量和端到端 SLO；若画像或执行引擎不支持计划，就保留已验证的对称布局，仍不达标则不部署。能装载、能满足 SLO、能迁移在途请求是三个不同的结论。<!-- source-family:SF-2023-ARXIV-2311-11514 -->

放置计划与请求路径还可以使用不同的更新尺度：先把连续layer段及其副本放到容量允许的节点，再把每个layer副本视为DAG节点，按当前计算/链路画像为新请求选一条顺序完整的路径，并在该session内固定。一条[受限去中心推理分支](https://arxiv.org/html/2509.26182v1#S3)用这种分责避免每次到达都重做全局放置；周期目录只是快照，不能认证负载永远最新。路径上的权重revision、layer坐标、精度与请求KV/position仍须相容，重新公布副本或为后续请求重选路径，不等已迁移在途KV或恢复失联session；这些一致性与恢复是执行要求，不是最短路算法自带的证明。副本驻留、画像/DHT流量、路径搜索、跨网队列和重放置都付费，snapshot代价最短也不保证突发负载下最优。目录失效、状态不相容或恢复证据不足时，保留固定同构pipeline、静态亲和及明确失败/重试边界，不把规划耗时或有限异构测试倍率当完整生成SLO。

<!-- source-family:SF-2025-ARXIV-2509-26182 -->

完整路径也可以按全局规划的流量分配。当连续层段放到不同设备上时，把设备计算能力和相邻层间合法传输都换算为 token/s，再用最大流评价一套权重放置。运行中按计划里的出边流量做交错加权轮询，逐段形成一条请求路径，另外用 KV 估计过滤预期饱和的去向；已确定的路径保留该请求的阶段和 KV 归属。[Helix 的受限证据](https://arxiv.org/html/2406.01566v1#S4)只支持这种放置、路径和显存估计的分工。画像陈旧、输出长尾或队列争用都可能使计划偏离实况，规划、激活传输、逐路径显存保留及重新画像都需计费。原单集群实测与跨集群、更多 GPU 类型的仿真分开；同构稳定时仍可保留固定流水线，在线期限另按真实排队和生成耗时验。<!-- source-family:SF-2024-ARXIV-2406-01566 -->

设备—边缘 split inference 的预算还可从任务级 reference 落到 packet 的实际消费：先按任务条件下的 accuracy–feature-ratio profile 给出 split、bandwidth 与 reference power，传输控制再按 queue、剩余 deadline 和 feature importance 逐步发送，server 用 interim inference/entropy predictor提出 stop。Reference 是计划，不是每个 packet 已兑现的消耗；entropy 也不是该 sample 已答对，deadline 到来可能只留下不足的 features。[受限 CNN/channel simulation](https://arxiv.org/html/2601.08135v1)不能直接套为 LLM 通信协议或长期零能耗超额保证。应把设备传输、server 重复 inference、预测器训练/读取与通信费用一起核算，并版本化 split、feature/parser 与预测 profile；信道或人口漂移、剩余 deadline 不足时回退预先验收的固定 split/完整特征路径，无法履约则 defer/reject，而不以 queue/reference 跟踪替代任务质量验收。<!-- source-family:SF-2026-ARXIV-2601-08135 -->

去中心化 prefix cache 进一步改变了调度状态的可靠性要求。集中目录能提供较新的全局视图，却会增加协调延迟和单点压力；节点只维护本地 radix tree 并周期性交换摘要，则能让路由控制面随 peer 数量扩展。这里的关键不是强行让所有副本同步，而是把弱一致性的失败语义限定为“可能错过一次 cache hit”，不能让陈旧目录影响 token correctness。Scheduler 因而可以把 cache metadata 当作带 epoch 和 freshness 的优化提示：命中前仍由目标节点验证 prefix identity，anti-entropy 只改善未来路由；peer failure、元数据过期或 affinity hotspot 时回退普通负载均衡。

这种分支以较低协调成本换较差的 cache-hit 可预测性。现有证据只覆盖低通信延迟、prefix 偏斜的模拟 workload，不能推出生产 tail SLO；高 RTT、频繁 churn 或强租户隔离场景仍可能更适合集中目录或静态 shard。

<!-- semantic-body-binding:SF-2026-ARXIV-2606.17059 -->

### vPod：把异构 NPU 能力变成可验证的 Placement Contract

异构 accelerator 只暴露型号与数量时，scheduler 很难判断同一 model/sequence/parallel plan 在不同代际上的 latency、energy 与 cost。静态 instance type 在硬件同质、模型少时足够；代际混部后，capacity 需要成为 typed contract，而不是名称字符串。

vPod 类抽象可以绑定 NPU generation、数量、interconnect、memory、parallel layout 与 compiler profile，再用经校准的 roofline/modeling 筛选满足 SLO 的 Pareto configurations。routing 选择现成 replica，placement 选择 contract，autoscaling 决定何时 materialize/retire；三者共享 workload estimate，却不能合并为一个瞬时 score。scale-up readiness、model loading 和 migration delay 必须进入 admission。

抽象会因 compiler、firmware、trace 和 sequence-length prediction 漂移而失真；校准模型失效时，best-fit placement 可能违反 SLO。硬件同质、冷启动昂贵或预测不可靠时，保守固定 pool 仍成立。当前结果以作者 simulator 和有限真实 TPU 子集为边界，不能外推到任意 accelerator 或云故障恢复。

### Prefix 放置必须联合计算、传输与驻留

共享 prefix 被识别出来以后，调度仍不能只把请求路由到“已有缓存”的副本：首次构造、跨副本复制、网络传输、显存驻留和未来复用共同决定真实代价。更完整的 planner 在一个 epoch 内冻结 prefix identity、replica residency 与拓扑版本，再在 local-copy、transfer、recompute 和新增 replica 之间选择；收益是减少重复 Prefill 与无效搬运，代价是预测误差、规划开销和拓扑漂移。复用弱、请求高度动态或状态版本不稳定时，局部重算仍更稳妥。`arXiv:2608.01655v1` 的证据来自作者 workload 与集群配置，不证明其放置策略对任意网络和 tail-SLO 最优。<!-- source-family:SF-2026-ARXIV-2608-01655 -->

固定 Prefill GPU 池内，即使路由能选对已有 worker，持续变化的长短请求比例也可能让池中没有足够的合适并行度。高 context parallel (CP) degree 缩短大请求的计算路径，却占用更多卡；同样长的输入若能复用较多前缀，也未必需要高 degree。[Vertumnus 的受限设计](https://arxiv.org/html/2609.04774v1#S5)因此按请求联合估排队、该 worker 的前缀复用后服务时间和额外 GPU 秒；在更慢的时间尺度上，才根据多窗需求把一组大 worker 拆成两个小 worker，或反向合并，不增加池内 GPU。先移除准入、迁走排队请求、让进行中的 Prefill 按旧拓扑排空；只有各 rank 和控制面切到新版本才重新接单。物理 KV 仍驻留并不等于新 layout 能读：缺块在首次复用时从有效副本补齐，没有有效副本就重算。跨 degree 的复制还可把瞬时排队从偏好估计中移除，按缺失块能减少多少服务时间计需求；这与实际命中次数是两个信号，不应把拥堵造成的路由直接当长期复用需求。

[同后端对照](https://arxiv.org/html/2609.04774v1#S9)分别测了固定 worker 组合下的复制与回收整体收益，以及长短请求比例变化时的重组成本。重组仍需排空和首次缺块补齐，配置切换不等于切换零成本；采样回放、预建通信组、同一模型和非瓶颈 Decode 约束了结果，输入 token 加权达标率也不是按请求达标率。画像失准、复制不合算或负载变化快过重组时保留已验固定池、常规路由与缺失重算。<!-- source-family:SF-2026-ARXIV-2609-04774 -->

即使两个副本都有所需前缀，估计剩余 token 总数也相同，等到首 token 的时间仍可能不同：活跃请求的长短、所在阶段及分块形状决定了下一轮如何争用服务，而总数抹掉了这些差异。[ServiceDebt 的受限对照](https://arxiv.org/html/2612.15521v1#S3)先用匹配前缀和总量的探针复现这种差异，再用活跃请求集合预测额外等待，将其与新请求的未缓存工作分别估计。工程上要把预测器与模型、调度实现、负载和队列遥测一同校准；结果不证明任何负载下都有收益，也不是准入保证。样本外或状态遥测过旧时，回退到可验证的 token pressure 近似，并继续独立测首 token 尾延迟。<!-- source-family:SF-2026-ARXIV-2612-15521 -->

### Cache Reuse 不能越权承诺 Accelerator Deadline

共享 cache 的 locality predictor 最初服务 CPU core 时，只需判断未来复用；accelerator request 还携带排队、执行与 deadline 状态。若 predictor 因预期 reuse 强行 admission，一个高命中请求仍可能错过 accelerator SLO。调度器应联合预测 reuse benefit 与 deadline feasibility，在 admission/bypass 时保留 accelerator queue 的最终 commit authority；cache predictor 只提供 locality signal。

联合策略提高有效复用，却增加 cost model、跨设备时间估计与误预测；deadline 紧、模型不稳定时应 bypass cache 或使用保守 admission，吞吐优先且负载稳定时 locality-first 路径仍可共存。[受限证据：arXiv:2605.08908v1]

<!-- source-family:SF-2026-ARXIV-2605-08908 -->

预测命中也不能同时抵扣容量需求。若 Decode rank 的快照已把可驱逐的 prefix 页算作可用空间，一旦命中又须把这些页锁住；再按未命中后缀计需求，会把同一批页算成两份余量。[EvoDP 的受限分支](https://arxiv.org/html/2612.26085v1#S4.SS1)按完整冷进入需求取整到页，分别核立即可用容量和含有限输出预算的生成预算。派发先记在途预留；等 worker 的新快照已纳入请求且累计确认覆盖连续序号，才从控制器账本扣除。同一个请求只记在一侧，估计命中只用于排序，实际锁页和分配仍由 worker 执行。这样避免一次同步 RPC，却多了快照时效和预留记账；快照过期停派发、等新快照，超出输出预留仍可被暂停，不把入口检查当整段生成容量或 SLO 保证。<!-- source-family:SF-2026-ARXIV-2612-26085 -->

远端 prefix 命中减少 Prefill 计算，却不一定减少当前请求的主要服务成本。没有远端 KV 恢复时，由 compute loop 集中推进流程简单而合理；高命中长 context 把瓶颈转向网络与 PCIe 后，可以分别让远端 DRAM→本地 DRAM、本地 DRAM→HBM 的 loading stage 自主推进。执行器只有在源块 ready 且目标空间已经分配时才搬运，低层 dispatcher 可以提前提出上层空间分配请求，让不同请求的传输与计算在依赖满足后重叠；提出请求本身不是成功分配或事务性 reservation。HBM 余量不足时退回 reactive allocation，KV 内容与 handoff 有效性仍由第55章的 owner 核验，而不是由优先级认证。<!-- source-family:SF-2026-ARXIV-2603-21257 -->

这还要求 service estimate 分别校准待加载 context 的传输成本与未缓存 query 的计算成本，再用于短作业或 deadline slack 排序；仅按 Prefill token 数排序可能错估高命中请求。[CALVO 的局部 Prefill 对照](https://arxiv.org/html/2603.21257v1)支持上述接口，但提前分配占用更多 HBM，多stage队列与profile漂移也付费。作者使用400Gbps RDMA、长context与Poisson到达、单request Prefill对照和相对无干扰TTFT定义的SLO，不证明一般多资源调度最优、正常Decode的TPOT或生产尾延迟。远端复用少、内存紧张或profile失准时，保留集中推进、reactive loading与保守队列，不把cache命中率当服务保证。<!-- source-family:SF-2026-ARXIV-2603-21257 -->

### 同一 Fabric 的流优先级应跟随数据消费阶段

请求的剩余 SLO 预算还会经过网络。共享 fabric 上统一 FIFO、按 bytes 排序或固定流类别，在低争用、消费时刻接近时简单可控；远端 prefix 恢复、当前层 collective 与 P→D KV handoff 同时出现后，流大小相同却不代表阻塞同一段计算。一个 stage-aware 分支将目标消费层、当前执行层、剩余 bytes 与剩余时间交给网络调度：暂时不阻塞计算的流先延后，随依赖层推进或预算收紧再提升优先级，避免把未来可重叠的传输持续压在当前 collective 前面。请求调度器提供 deadline 与 batch 身份，executor 提供实际层进度，网络控制面通过 permit、completion 和有限优先级 classes 执行；优先级不能代替第55章的 KV 有效性与 handoff 提交。<!-- source-family:SF-2026-ARXIV-2603-17456 -->

延后/提升用离散阈值减少连续重排，却新增 profile、traffic matrix、host 协调与陈旧状态风险。过载时按瓶颈负载把部分请求转入在网络空闲或实际延迟低于保守估计时机会服务的低优先级队列，可以保护主队列，却必须连同这些延后请求、已耗计算/传输和最终完成共同计费，不能把主队列的 TTFT 达标率当全人口 goodput。[MFS exact-v1 §3–7/B](https://arxiv.org/html/2603.17456v1)支持这个网络阶段接口；作者真实 RTX3090 集群将输出限制为1个 token，较大规模为模拟，不能据此保证正常 Decode 的 TPOT、多模型公平性或生产 SLO。理想单链路、无成本抢占模型中的最小相对层序结果，也不是共享网络的普遍最优证明。网络优先级不可用、预测漂移、争用很弱或隔离要求更强时，固定队列、保守 admission、rate limit 或第55章的物理隔离仍是合理分支。<!-- source-family:SF-2026-ARXIV-2603-17456 -->

### 部分 KV 传输先满足最低可用效用

带宽不足时平均分配 KV 字节看似公平，却可能让所有请求都低于可用阈值。调度器应先为每个用户建立最小效用锚点，再按边际收益分配剩余传输；连锚点都无法满足时应拒绝、降级上下文或切换无复用路径。该策略会牺牲部分吞吐和简单性，但比产生“公平而无效”的碎片更可审计。
<!-- source-family: arxiv:2608.10545v1; semantic-body-binding: minimum-utility-anchored-partial-kv-transfer -->

### Network Cost Oracle 只提交 Placement Score

已有 KV 的 Decode 实例未必是最便宜的目标：跨域迁移会占用关键链路，本地重算有时反而更快。

比较各条合资格路径时，先用 KV 位置、字节数与拓扑版本选取匹配的传输估计，再把传输或重算、目标排队和服务按依赖排成时间线。只将关键路径用时与剩余 TTFT 预算比较；能与排队重叠的传输不能再完整加一次，首词已发则改验后续间隔。由调度器在 local hit、remote transfer、recompute 与 reject/degrade 之间选择。Cache manager 拥有 residency 和 transfer
receipt，network oracle 只提供代价，scheduler 才能提交 decode placement。

网络感知选择减少盲目搬运，却依赖拓扑、带宽和队列测量；cost model 漂移、传输失败或 placement 后发生拥塞时，会增加
重路由、重复 KV 和尾延迟。网络不可观测、KV 很小或复用弱时，locality-first、least-loaded 或直接 recompute 仍更稳。
exact-v1 只支持作者 fat-tree、prefill/decode pool 与插件式 scorer 的实验，不证明对任意集群或生产 SLO 最优。

<!-- semantic-body-binding:SF-NETKV -->

### P/D 两池边界可以暂借容量，但 Decode 必须保有否决权

第 55 章的固定 Prefill/Decode 分池让两阶段各自优化并隔离干扰，在负载比例平稳时仍然清晰可靠。Agent 工具回调、prefix 命中与输出长度波动使未缓存输入和 Decode work 的比例变化快于整台 replica 重新分配；此时一池排队而另一池有余量。与频繁改变节点角色不同，调度器可以在 Prefill 拥塞时向 Decode 节点短暂借用**经测量的 SLO 安全余量**：节点公布有时效、可撤销的 compute、KV、传输和预计输出预算，集群控制面按请求形状及 cache locality 原子预留，节点执行前再按真实 Decode batch 校验，并在 Decode 压力上升时暂停尚未发出的 Prefill chunk。没有有效租约或预期收益时走原分池路径；首 token 之后的输出权和 prefix 覆盖记录只能由当前 Decode owner 提交，失败不能制造双重生成。

这把“静态 pool ratio”变为“固定角色上的受控容量边界”，代价是干扰建模、短租约过期、集群级保留余量与局部调度一致性。平均 GPU 利用率不足以证明可借容量，因为同样的总 Decode 负载会因 context、batch 和候选 Prefill 形状而产生不同 ITL。Crossflow 的作者实验在 SGLang、GPT-OSS-120B/GLM-5.2、GB300、指定 trace、2P4D 等配置下比较了 Static/PPD 等策略；报告的吞吐与 TTFT 收益只在其回放负载和 SLO 设置中成立，不能外推任意模型、精度、并发或生产尾延迟。若负载平稳、租约估计失准、网络或 KV 容量紧张，固定两池和保守 admission 仍是更可验证的分支。<!-- source-family:SF-2026-ARXIV-2609-27085 -->

如果节点角色本身可以变化，调度边界就不同了。[LoongServe](https://arxiv.org/html/2404.09526v1#S4)把同一请求的序列维度分给多个实例：长输入可由更多实例共同做 Prefill，随后较少实例继续 Decode。收缩不一定得等全部 Prefill 做完再统一搬运 KV：提前选定继续执行的实例，让它们从正常轮传的分片里保留以后负责的 KV，复用既有通信来形成新的归属布局。这只省这条路径上的额外搬运，调度仍要计入原有实例间通信、KV 容量和并行协作代价。这个选择改变的是同一请求跨阶段的序列分片与资源归属，不是向固定 Decode 池临时借用计算余量。输入较短、负载平稳或链路不佳时，固定并行度仍可能更合适；作者集群结果不证明任意网络和负载下都值得收缩。<!-- source-family:SF-2024-ARXIV-2404-09526 -->

### Topology、Escalation 与 Priority 都是受约束的运行时决策

MoE serving 不能在假定资源已就绪后只优化单次 all-to-all：expert placement、token skew、传输字节、network tier、replica cost、重配置时间与 failure domain 必须联合进入 placement identity。便宜 topology 只有在热点与重配置风险仍满足 SLO 时才成立；固定 placement 在负载稳定、重配置成本高时仍是合理 fallback。

<!-- source-family:SF-2026-ARXIV-2605-00254 -->

黑盒服务路由还面临部分可观测性。是否升级到更强模型不能由自报 confidence 单独决定，而应从可验证的局部 observation 更新 belief，再将期望可靠性增益、额外成本与停止预算共同 admission。Verifier 未校准或 workload 漂移时，controller 必须保留强路径或人工升级，不能把 proxy 当正确性证书。

<!-- source-family:SF-2026-ARXIV-2604-27536 -->

类似地，priority 只改变排队顺序并不保证高优请求更快；并发执行会把 queue delay 转成 GPU contention。调度器需要按 co-runner、batch shape 与 hardware revision 维护 interference-conditioned latency estimate，并在估计失效时降级隔离或保守并发。三条路线共同表明：topology、escalation 与 priority 都只是 proposal，最终 commit 由 workload、state 与 SLO evidence 联合决定。

<!-- source-family:SF-2026-ARXIV-2604-28175 -->

### 多模型 Serving 必须分离离线模板与在线分配

为每个模型固定一种 GPU 配置，在需求稳定且硬件同构时简单可靠；多模型、异构 GPU 与不同 SLO 叠加后，placement 和 allocation 会互相影响。一个可维护的分层是离线生成经过 profile 的 serving templates，在线控制器只在模板集合中根据到达率、成本和 per-model SLO 调整副本与放置。这样缩小在线搜索空间，却引入 profile stale、迁移抖动和模型间资源干扰；流量突变超出模板边界时需要安全的保守配置和 admission shedding，而不是无限重排。[受限证据：arXiv:2605.04357v1]

<!-- source-family:SF-2026-ARXIV-2605-04357 -->

当多套权重能同时驻留同一 GPU 组时，调度自由度还可以从“选哪套模板”细化到“哪个模型的哪个阶段何时跑”。[MuxServe](https://arxiv.org/html/2404.02015v1#S3)先按各模型热度和容量选择共置组，再分别安排 prefill 和 decode 的批次与计算份额，利用不同阶段的压力互补。在同一放置内，同模型的两个阶段可读同一份权重；不同模型则可由统一管理器借用空闲 KV 块容量，但不共享 KV 内容或请求身份。这与把一个模型的 P/D 固定拆到两套 GPU 不同，也不等于混合模型权重。MPS 提供计算并行的手段，不自动隔离显存容量和带宽；进入队列、阶段交接、共置争用及每个模型的尾部 SLO 必须一起检验。热度失配、驻留不下或延迟约束过紧时，专用副本或更保守的共置仍是有效基线。<!-- source-family:SF-2024-ARXIV-2404-02015 -->

#### Chain Capacity 必须同时预留共享权重与独占 KV

先加载更多权重副本、再按空闲程度路由，在低负载时最简单；模型被连续 blocks 分布到多个 worker 后，权重能被多个请求共享，每请求 KV 却独占，增加副本不等于同比例增加并发。一个 memory-bound 分支在离线共同选择连续 block placement 与每条 chain 的 KV reservation，将其固化为可行的 service rate / concurrency capacity；线上才在这些已可行的虚拟 job servers 中选择最快的有余量 chain，全满则进入中央队列。更长 chain 可能释放单机 KV 容量，却增加跨段服务时间，不能只优化权重放置或独立估算“空闲 GPU”。

可独立服务是所采用静态模型的合同，不是物理共享硬件在任意动态 batching 下都无争用。`arXiv:2604.14993v1` 固定每 job cache、memory-bound、无迁移/抢占；离线 steady-state surrogate 与 Poisson/exponential 分析不证明任意 trace 的精确最优。PETALS 改造实验是3×A100 80GB划为9个MIG实例、固定输入2048/output28，虽有作者 P95/P99 结果，仍非生产 tail-SLO 保证。动态 KV 增长、profile 漂移、失效重建或突发越过预留范围时，应重新 admission 或退回保守 placement，不把过期 chain 容量继续出售。

<!-- source-family:SF-2026-ARXIV-2604-14993 -->

离线可行的chain也可按瓶颈阈值构造，再把请求交给较快时间尺度的队列选择，而不在每次到达时重划全部layers。[Hyperion首版的受限分支](https://arxiv.org/html/2511.14450v1#S3)先把有序decoder blocks划为跨tier的连续非空段；在固定block计算/内存画像、tier内同质硬件与固定通信张量下，对候选阈值做DP可行性检查、二分较小的最大stage计算时间。在线固定这些段，仅在当前tier可容纳的节点中，以FIFO剩余work加本次work、除以对应计算能力的完成时间估计选节点。它不是在线跨tier重分割，也不由逐tier最早完成得到全路径动态最优。

静态优化必须交付可检查的可行分割，而不只返回一个小阈值。原Alg1把分割初始化为null；若上界恰为最小可行阈值，所有中点仍不可行，或初始区间已不大于epsilon，循环都可能没有保存任何可行witness。调用者须先核可行上界并保留其分割，或明确失败，这是采用条件而非作者已实现的修复。原式以max(stage计算)+通信称E2E，也不能解释首请求的串行完成时间：两段各1s、零通信仍至少2s，而该代理为1s。它至多在声明条件下刻画瓶颈/稳态周期，不替代实际arrival、排队、prefill及逐token生成的测量。

段权重预驻留、activation与每请求KV/位置身份应同可用memory、队列快照及保留结果绑定；原完整段memory与在线activation口径未闭，不补唯一驻留recipe，空可用集合须允许null/排队/拒绝。O(K)选择还依赖每节点已维护可核的剩余work聚合，否则要计队列求和与状态通信。有限Jetson部署加TC链路仿真中的对照，同时改变划分或设备数量，不能隔离两阶段因果；未披权重精度、profile与测时分母时，也不把固定memory或作者倍率当KV恒定、真实尾SLO和净速。全部画像/DP重算、副本-KV-activation驻留、通信、队列状态与失败重排及独立生成质量/完整SLO回归都计费；画像漂移、可行witness/状态或净收益不合时，保已验静态分割、固定队列/HEFT、较少tier或单节点和显式拒绝，不由低层本地计算授数据安全。<!-- source-family:SF-2025-ARXIV-2511-14450 -->

离线划定 chain 是负载可预期时的合理基线；遇到短时 KV 峰值且设备上仍有多份相同权重，也可从实际冗余的参数内存借空间，而不是先驱逐正在生成的请求。[KunServe 的受限分支](https://arxiv.org/html/2412.18169v1#S4)从协作组各实例释放不同层的重复参数，组内仍保有完整模型；新请求按保留层流水执行，旧请求的 KV 仍与自己的前缀绑定，尚未迁到计算对应层的一侧时，先把查询送到 KV 所在端执行 attention，再按层迁移并恢复本地访问。压力下降后重新装入参数并调整 KV 布局。这里实际改变了物理驻留，不是下面仅切换 TP view；可借容量必须由真实释放及组内层覆盖确认。原实验在指定突发负载下改善 TTFT 尾部，部分配置却拉长 token 间隔，逐层交换也可能拉长全部搬移时间。跨实例通信、生成停顿和重新装载都要计费；带宽不足、参数没有可释放冗余，或恢复不能在下一次高峰前完成时，保留固定副本、保守准入或可控的 KV 抢占。<!-- source-family:SF-2024-ARXIV-2412-18169 -->

### TP Degree、PD Split 与 Deadline Risk 是联合控制面

固定 tensor parallel degree 简化部署，却会在请求长度、模型 tier 与设备压力变化时产生资源浪费。runtime 可以把 TP degree 与 prefill/decode split、batch 和 placement 联合选择，前提是 KV/state transfer、communicator rebuild 与切换成本都进入计划。收益是按请求形态调整并行度；代价是 reconfiguration、碎片和更难预测的尾延迟，证据不足时回退固定实例。

边缘多模型场景进一步要求优化系统级 deadline risk，而非逐模型平均吞吐。scheduler 要同时考虑 model choice、early exit、batch 与剩余 slack，并在超载时执行可解释降级。预测失准或关键请求不能降级时，保守 reservation 仍优于激进复用。

提前**回包**也不一定提前**停止计算**。[Apparate 的受限做法](https://arxiv.org/html/2312.05385v1#S3.SS2)在浅层分类结果过阈值时先回给用户，但让当前 batch 继续经过完整模型；末层结果留作同请求参照，用来检查早出阈值是否随流量漂移。用户等待可能缩短，GPU 工作量却没有随回包结束，还得支付早出头和监控。这里测到的是与原模型的一致性，不是对真实标签的正确率。调度器应分开记录回包时间和资源释放时间；若目标是实际释放算力、请求不能接受误差，或旧模型不适合作参照，就不能把这条路径当成计算早停。<!-- source-family:SF-2023-ARXIV-2312-05385 -->

#### DP↔TP 切换是带版本的在线状态转换

离线为每个 replica 固定 DP 或 TP，在流量稳定时最容易验证；突发并发、优先请求与超长 Context 会连续改变复制吞吐、单请求并行和 KV capacity 的优势区间。在线切换不能只改一个 parallelism flag。Flying Serving 的受限分支让每个 engine 仍持有完整 weights，TP 仅激活相应 slice/view，并不因切到 TP 而释放这份完整权重；KV adaptor 固定物理 block 字节，按 TP degree 同时改变每块 token capacity 与本地 head/stride 解释。Communicator pool 只预建拓扑中连续、对齐的支持组，不枚举任意 GPU 组合；scheduler 要保持参与 engines 的请求顺序一致，并只在共同 safe point 转换。这里原源披露的是这些逻辑接口，不把 generation tag 或 epoch 协议归因给作者。

这种分责减少 cold restart，却支付完整权重驻留、memory view、预建通信组和抢占恢复成本。Soft preempt 在等待期间先用 DP 推进待 TP 请求，切换后需要重算其 KV；hard preempt 则保留暂停 DP 请求的 KV 后恢复，不能笼统宣称所有切换都无需重算。`arXiv:2602.22593v1` 的 §3～§6 仅覆盖单节点多 GPU、所列模型与 workload，§5.3.2 不覆盖需多节点 model parallelism 的模型；低负载相对静态 TP 仍有额外开销，context capacity 也低于静态 8TP。15ms live switch 不是完整请求延迟或生产 tail SLO。工程采用时仍须独立验收 weight/KV/communicator 一致性与恢复；实现也可用 block generation 与 configuration epoch 检查旧引用和通信组的一致性，这是本章的条件性工程推论，不是原论文披露的协议或唯一实现。状态未就绪、切换成本超过剩余 slack 或质量/容量回归时，应保留静态 DP/TP 或 cold restart，而不能部分提交转换。

<!-- source-family:SF-2026-ARXIV-2602-22593 -->

## 追加计算：选择谁来算、算多久、何时停止

此前把模型与每请求预算看作给定，现在允许它们也参与选择。固定模型、固定预算仍是最容易复算的基线；困难之处不是“多算通常更好”，而是当前请求继续计算的边际质量收益，能否抵过追加调用、KV 驻留和其他请求等待的成本。Confidence、难度、可解性与这个边际收益不是同一个量。

可以把候选动作理解为 \(a=(\text{model},\text{reasoning budget},\text{search width},\text{verification policy})\)。质量估计器提出 \(\mathbb E[\Delta Q\mid\text{state},a]\)，调度器只在仍满足时延、容量和硬预算的动作中比较收益；停止、继续、升级和 abstain 都应保留。这个表达是决策框架，不是声称这些反事实收益在线可知。以下依次讨论预算与停止、模型交接、估值成本及校准；独立答案验收不交给调度分数。

例如，同一道数学题先让模型直接答两次。若两个结果都能提取、规范化后相同，就交付该答案；否则才开思考模式。[DART 首版 §2](https://arxiv.org/html/2606.23181v1#S2)把一致性用来选择路径，而非给答案验真。对有分歧的题，它用草稿的平均预测熵，在独立校准集上拟合到思考长度的单调映射，另留余量；推理预算用完仍单独生成最终答案。若固定预算基线却把最后作答一起截断，就混入了测量偏差。

[Qwen3-8B 的 MATH-500 错例](https://arxiv.org/html/2606.23181v1#S5.SS2)中，59 次错误有 36 次是直接答案一致却错了，另 23 次才是进入思考后失败。给后一条路加预算，救不了前一条路没有送来的题。选项很少时，偶然撞上同一答案更容易；应另测错误放行率，并把两次草稿、提取、等待和最终作答都计费。若任务无法可靠比较答案，或误放代价高，就保留固定思考或独立验证。<!-- source-family:SF-2026-ARXIV-2606-23181 -->

### Reasoning Budget 必须进入调度与评估身份

当 runtime 可以选择 thinking effort、强制 continuation 或 route 到不同 capability/cost path 时，
`model_name` 已不足以定义服务对象：

```text
serving subject
= checkpoint and tokenizer
 + route / effort policy
 + reasoning token budget and stopping policy
 + tool and harness configuration
```

更高 budget 可能改善部分任务，也会增长 KV、占用 Decode slots 并扩大 tail cost。Router 根据请求
选择快/慢路径可以提升 portfolio goodput，却新增归因问题：一次评测究竟测到了哪个 model path？
因此 route decision 与实际 budget 必须写入 trace 和 Evaluation Run。自然 EOS、固定单模型路径在
低延迟、易诊断场景仍成立；新 policy 是增加可控分支，不是自动取代旧路径。

<!-- semantic-body-binding:SF-LLMS-KNOW-WHEN-THEY-KNOW-BUT-DO-NOT-ACT-ON-IT-A-METACOGNITIVE-HARNESS-FO:start -->
模型内部可能产生与正确性相关的 feeling-of-knowing/judgment-of-learning signal，却不会自动把它变成停止、追加计算或升级的控制动作。Metacognitive harness 把 monitor 与 reasoner 分开：monitor 提议 confidence/state，scheduler 在校准、budget 与 SLO 下选择 continue、verify、route 或 abstain。收益是把 test-time compute 投向不确定样本，代价是 monitor 误校准、额外调用和 self-assessment 共因偏差；无 held-out calibration 或高风险任务时回退固定预算加独立 verifier。
<!-- semantic-body-binding:SF-LLMS-KNOW-WHEN-THEY-KNOW-BUT-DO-NOT-ACT-ON-IT-A-METACOGNITIVE-HARNESS-FO:end -->

不用held-out阈值的停止规则，也不意味着不用成立条件。可对逐chunk signal相对慢趋势的位置和下降速度分别积累e-process，以可预测bet和非负wealth定义commit/abstain门；[受限序贯分支](https://arxiv.org/html/2610.25212v1#S3)在指定signal增量条件均值不正的null下控制曾经越界的概率，双门联合还需合并错误预算。这个界不是“提前回答会错”的概率，null也不会因监测器存在自动成立；答案一致或高signal仍可能共同错误。中间答案提取、追加suffix及probe解码须计入费用，节省很少生成时反可不如无probe路径。需要task-level可靠性时仍须独立验答案或另行校准，signal条件/净质量失配时保固定预算、保守停止与独立verifier，不把calibration-free写成无需验证或由α签发事实正确。<!-- source-family:SF-2026-ARXIV-2610-25212 -->

同一检索分数在不同类别上未必代表相同可靠性，因此“低confidence才追加推理”还要说明统计来自哪里。一条受限视觉识别分支先用有标签support构建图文prototype和类别检索统计，线上同时读取top候选得分、类别支持量与候选歧义，再选择检索直答或把图像和有界候选交给VQA。可复用错误经验只是后端上下文，不是已验证事实；底座不更新也没有免除support标注、原型生成与路由统计费用。改变的是追加计算的控制输入，不是视觉表示自动取得正确性权限。<!-- source-family:SF-2026-ARXIV-2603-17729 -->

[类别条件触发的有限对照](https://arxiv.org/html/2603.17729v1#S2.SS3)还要求分开检索得分、统计置信界与实际已输出子集：图文softmax再加rank-fusion不自动是概率，复用构建原型的support统计也不等独立校准。候选未含真类会限制后端，类别漂移、少量support或更多经验带来的噪声可能使门失准；困难任务几乎全部触发时，节省还可能消失。应分别验直接接受与追加路径的质量、候选覆盖及完整成本，不能由容易子集准确率认证全集或tail SLO；支持不足时保留固定路径、独立校准或人工核验，不照录未闭合的概率公式作安全门。

追加大模型也可以由“当前输入是否被既有来源支持”触发，而不先把小模型confidence当成任务难度：对序列中每个event，取它与source表示集合的最大相似度，再以最弱event的得分决定整条序列交给小模型还是另一LLM消费者。[GeneralLog的有限跨系统对照](https://arxiv.org/html/2511.05882v1#S2)使用这条判据，但它只度量声明encoder/解析与source人口下的支持，不能认证真实知识归属或异常。扩source会使最大值不降，添event会使最小值不升，模板规模、序列长度和单个解析错误因而都可能改变路径；应共同保存这些身份、阈值与实际路由比例。另一消费者读取小模型自标的target示例时，标签仍是伪标签，两路可同错，不能因为来自同系统就赋真值。局部F1改善未拆开全部路由、训练适配与检索收益，也未给完整调用费和tail时延；无训练只形容路由规则，不免source监督/meta训练、全source比较、伪标签index、检索与LLM生成费用。支持、伪标签或净质量费用不稳时，保原始输入、可信标签/独立校准、固定路径与Unknown，不由相似度阈值批准全流程零监督、可靠异常判断和净省费。<!-- source-family:SF-2025-ARXIV-2511-05882 -->

停止也可以从 reasoner 自主提议、由外部 classifier 接受，而不让生成的 stop marker 自行终止。一条受限接口先用完整答案一致性与 gold-verified 截断样本训练 mid-CoT proposal，再由 LightGBM 根据局部 answer/trace 特征判是否接受；policy 更新后重新采轨迹并刷新 classifier 的标签人口。部署不见 gold，一致性与 classifier 分数都只支持经验接受，不是正确性证书。 [必要训练/部署分界](https://arxiv.org/html/2602.10004v1)。<!-- source-family:SF-2026-ARXIV-2602-10004 -->

proposal policy、截断位置、answer extractor、classifier 与阈值须作为一组校准身份，不能更新 reasoner 后沿用旧接受门。局部 answer plateau 不上界整个未来分布，未知 tail variation 也不是可在线计算的停止保证；错误轨迹修正与标签过滤会改变训练人口，额外 answer branch、刷新及判别均付费。受限阈值对照显示覆盖/质量取舍和任务反退，不能由 token 缩短推出墙钟加速；校准漂移、污染/标签支持不明或风险较高时，保留固定预算、独立 verifier 与不接受 proposal 的退路。<!-- source-family:SF-2026-ARXIV-2602-10004 -->

提前结束的分支还会改变接下来把算力花在哪里：若分类器估计的是当前前缀能否稳定提取正确短答，可先终止连续高分分支并保存答案，再将空出的槽按仍活跃分支的分数抽样复制，复用相同前缀后继续生成。这不是按低分取消分支，也不是增加了等量独立证据；共享祖先会让后续回答相关，按相同答案数或已完成数退出时，必须保留完成票与活跃槽的不同人口。[受限分支编排对照](https://arxiv.org/html/2509.24957v1#S3)支持比较这一反馈环，不把离线多次强制取答的稳定正确标签当自然继续成功概率；模型、提取协议或阈值变化须重验，误早停仍可能损失原可正确的分支。标签与多条完整轨迹、隐藏态读取、分类器、额外短答、fork状态及全部失败分支均付费；较少输出token和给定队列下较低延迟不自动是总成本或难题SLO改善。分数失准、答案相关性或质量/公平不合时，保留固定self-consistency预算、独立验答与原容量调度，不用多数票自行批准正确性。

<!-- source-family:SF-2025-ARXIV-2509-24957 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06908:start -->
Reasoning gate 不能预设 uncertainty 或 difficulty 与追加计算价值同向。Scheduler 应把 environment、backbone、base/rollout policy、reward 与 counterfactual utility 一起写入 gate calibration：先区分“需要更多计算”与“当前状态适合通过 rollout 获益”，再学习该 slice 的方向。这样能避免 wrong-direction gate 专门挑中会被 rollout 伤害的状态，却增加探索成本、稀疏特征漂移与 reward 依赖；方向不稳、样本不足或高风险时，回退固定预算、独立 verifier 或保守不追加计算。受限证据只覆盖 `arXiv:2605.06908v1` 披露的环境、模型、reward 与实验条件，不把观察到的关联方向写成通用因果机制。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-06908:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-07686:start -->
即使 reasoning budget 已版本化，若 reasoning trace 与 final answer 共用一个 max-output 上限，延长可见 CoT 仍会挤占答案空间：轨迹可能推理正确，却在结论写完前被截断。Scheduler 应分别保存 reasoning allowance、answer reserve、stop/extract policy 与 truncation receipt；split-budget 分支先在有界 reasoning 通道生成 trace，再以独立的非思考 extraction pass 产出答案。

它用第二次 prefill/forward、选择偏差和更复杂的请求状态换较少的 answer crowd-out，但不证明更长推理会单调提高结果。任务很短、无需可见 CoT、trace 本身就是交付物，或 tail SLO 紧张时，共用简单预算仍成立；task crossover 尚未校准时，应同时保留 no-thinking 与 coupled baseline。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-07686:end -->

#### Reasoning Budget 应按可解收益而非主观难度分配

固定 token budget 对请求公平、延迟可预测；按模型感知的 difficulty 增配计算，则可能在无解问题上持续消耗。更合适的 scheduler state 是在给定 budget 下的 solvability 与边际收益，允许立即作答、继续推理或 fold/abstain；模型只提出这些信号，预算与发布控制仍由外部策略持有。

自适应分配提高平均计算利用率，却依赖可校准的 solvability 估计，并新增误放弃可解题、对高估样本过度投入和延迟抖动。强实时 SLO、校准不足或任务成本相近时，固定预算仍更安全。`arXiv:2605.11625v1` 的 §3–§4 与 Appendix G 只支持作者任务和 budget 设置，不证明模型主观 confidence 可直接成为生产调度依据。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11625 -->

单请求的边际收益还漏掉它对后续请求的等待成本。若任务类别独立抽取，并满足[前面推导的单执行位模型](#平均服务时间没变为什么还要多等)的假设，可以把各类 reasoning budget 映射为服务时间 S，再用 E[S] 与 E[S²] 联合计算平均等待：λE[S²]/(2(1−λE[S]))。这使给一类请求追加 token 同时改变其他类别的等待，预算不再逐请求独立选；到达率、类别比例、budget→时间/准确率拟合和稳定余量都成为目标身份。这里仅采用[受限预算目标](https://arxiv.org/html/2601.10274v1)中按类别分配预算、用二阶矩核算排队代价的做法，不把平均等待当作尾延迟保证。

作者用 Qwen3-8B/A100 80GB 的六类任务拟合，再做一万请求的 Poisson 模拟；它不是 continuous batching、PD、多 GPU 或实际生产 queue 的验证。准确率的单调凹形与服务时间的仿射拟合需要另验，校准、生成和求解成本也不能省略。必须先留稳定余量，整数预算调整后重新检查 λE[S]<1；投影到 token 上限 box 本身不保证稳定，原全-box solver/rounding 保证不在这里采用。拟合漂移、真实 arrival/service 不符或 tail 要求紧时，保留固定预算、保守 admission/reservation 与实际队列测量，不从有限模拟授全局最优。<!-- source-family:SF-2026-ARXIV-2601-10274 -->

预算之外，同一请求的 reasoning 与最终 answer 还可能具有不同的交付节奏：内部推理较慢不一定立即影响用户阅读，但答案开始后，连续可读的输出更重要。一种 phase-aware 分支将两个阶段分队列，在 answer 阶段用 Pacer 保存可交付 token 的节奏余量，利用尚可容忍的暂停选择抢占，而不是对所有 Decode 请求一视同仁；reasoning→answer 的阶段转换再按目标 worker 的 memory 状态选择放置或迁移。[Pascal 的受限机制](https://arxiv.org/html/2602.11530v1)把阶段身份、队列优先级、Pacer 与迁移联成一条调度链，不把“可以暂停”解释为用户体验无代价。

这条分支新增 phase 识别、缓冲、抢占和迁移状态，必须支付 cache 移动与内存不足时的退路。作者评价主要是 profile 驱动的模拟，QoE 采用 TPOT，另列 TTFT；它不是已实现的 time-to-first-answer gate 或生产 SLO 保证，trace 与模型的匹配限制也不能省略。短答案难以摊薄阶段控制和迁移开销，Pacer 余量不足或目标 worker 无可用内存时，应保留原地执行、较保守的抢占或统一队列。阶段优先级改变了等待分配，仍需实际测量首答案等待、输出间隔与整体 goodput，不能由单一 QoE 数字宣布调度全面胜出。<!-- source-family:SF-2026-ARXIV-2602-11530 -->

同一 answer 阶段内部，还可把“已生成”与“正在被消费”分开：非抢占式持续 Decode 在消费很快、负载不拥塞时简单可靠；当生成快于阅读且新请求排队，尚未消费的 token buffer 提供了一段可暂停时间。调度器可按 buffer 与客户端指定消费率估计余量，但只有余量足以覆盖 KV 移出、恢复、排队和重调度时才抢占。一个[受限文本流式分支](https://arxiv.org/html/2510.02758v1)让 KV manager 持续增量写回 host，并按下一轮计算时间分块安排传输，以减少临时抢占的集中搬运；恢复仍须比较实时 I/O 排队与重算，不能把“计划已写回”当成物理复制完成。

这种协同以 CPU 副本、PCIe 带宽、监测和额外调度换较早服务新请求，消费率失准或传输争用则可能耗尽 buffer。低争用、很快的消费者、短输出或状态不可确认时，保留连续执行、较保守的抢占和原 FCFS/内存准入；总需求超出容量也不能靠延后 Decode 消除。论文 effective throughput 对过量预生成 token 降权，是特定消费效用而非任务成功或通用 SLO goodput；其单机 GPU–CPU 实验、消费率显式输入及对照重实现不支持分布式、无卡顿或全面性能保证。<!-- source-family:SF-2025-ARXIV-2510-02758 -->

### 长推理可以把跨轮状态与完整历史分开

一条自回归 reasoning trace 始终保留完整历史，最容易解释，也不会因为摘要或截断丢失早期证据；只要上下文能放下、
总生成长度可控，它仍是首选。多轮推理的 active KV 随历史持续增长后，单 trace 会同时推高每轮 attention 成本、
显存驻留和 batch 互相阻塞。此时可以把一次推理拆成若干有界 round：每轮只读取已经提交的 tail state 与本轮输入，
生成下一段工作，并在 round boundary 原子提交新的 tail。

```text
committed tail + round input
→ bounded reasoning stage
→ candidate next tail
→ scheduler commits round state
→ next stage or final answer
```

这里 scheduler 拥有 round boundary、batch membership 与 state commit；model runtime 拥有本轮 token/KV 的执行；
tail 只是显式携带的推理状态，不是“被丢弃历史已无用”的证明。它能限制 active context，却不限制总 decoded tokens，
也会新增 tail sufficiency、跨轮 provenance、失败恢复和状态版本问题。尾部截断可能丢掉必要证据，旧状态与新模型版本混用
还会让后续轮次稳定偏航。因此只有在 tail contract 可验证、round transition 可追踪时才采用；精确回忆重要、context
仍可容纳或无法证明 tail 足够时，回退单条 full-history trace。现有 exact-v1 证据只覆盖作者披露的 8B、DP+CP 与
Markovian RSA 设置，不支持跨模型的质量或成本保证。

<!-- source-family:SF-2026-ARXIV-2605-05365 -->

### 搜索预算不仅能在找到好答案时退出

固定搜索预算容易复算，但多路径的验收单位往往是一整题，并不是每条生成请求。没有可认证的 verifier 时，也可以先用已完成答案的分歧程度作为**可错的预算信号**：例如 self-consistency 对答案归并后估计熵，再按该任务和模型的校准门决定是否继续采样。请求所属 program 另影响实际调度；[Dynasor 的受限实现](https://arxiv.org/html/2412.20993v1#S5)优先把同题请求靠近执行以减小慢支拖尾，不要求所有路径同时就绪，也不是原子启动。预算门与组优先级是两道判断；低熵可能只是共同犯错，MCTS 的 reward 信号也不能直接沿用这一阈值。

频繁检查需要把原可并行的采样拆成多轮，token 变少时墙钟仍可能变长；一味优先同组或短任务也要校验其他任务的等待。应在相同总体负载下分看质量、整题完成时间与排队，跨题型或漂移未校准时保固定预算与成熟调度。若系统能获得有正确性语义的判断，才进入下面更强的早停分支。
<!-- source-family:SF-2024-ARXIV-2412-20993 -->

对并发 MCTS 请求，positive early exit 在候选已越过可信阈值时节省后续 rollout；若一直没有好候选，它不能阻止低价值搜索占住尾部容量。一个条件分支是先检查所用轨迹评分是否具有单调上界：若所有可扩展 leaf 的上界均低于接受阈值，可停止该搜索，再把释放的并行 rollout 槽分给其他仍有价值的请求。搜索树和 verifier 拥有分数/上界语义，scheduler 只拥有可重分配的 GPU 预算；不能把“当前低分”本身误作“未来不可能改善”。<!-- source-family:SF-2026-ARXIV-2604-00510 -->

这条 negative exit 分支能减少徒劳工作，却可能在评分器失准或上界假设不成立时过早放弃；boosting 也会增加并行协调、抢占其他请求和质量波动。保留固定 rollout budget 与只做 positive exit 的可复算基线，并同时验收准确率、吞吐和 p99。该论文摘要称维持准确率，但 exact-v1 Table 1 中完整方案在其 amc23/Qwen 小样本上由 Vanilla 72.5% 降至 65.0%，Math500 两模型也略降；因此只能吸收条件化资源管理机制，不能写“无损精度”或通用 SLO 收益。

并行 trace 的 KV 增长还可能先触及显存边界，而不是搜索价值的上界。[另一条资源触发分支](https://arxiv.org/html/2601.09093v1)在 reasoning step 边界读取 hidden state，用轻量 scorer 累积估计轨迹质量；无法为下一轮 decode 分配 KV 时，按这个估计取消低分 active trace 并释放其 KV。它不是前述有单调上界条件的 negative exit：scorer 用整条回答最终正确与否给各 step 弱标注，并不证明某一步正确或后续无法翻转。已经完成的答案与 voting 状态必须另存，不能因为释放 active KV 就抹掉已完成证据，也不能照抄未闭合的候选集合 bookkeeping。<!-- source-family:SF-2026-ARXIV-2601-09093 -->

取消会改变完成答案的人口、覆盖率与 vote 权重，scheduler 因而要记录初始/取消/完成 trace、触发显存状态、scorer revision 与最终聚合规则，再比较质量、完整 latency 和成本，而不只比较生成 token 数。Weak-label 训练、hidden-state 暴露、评分同步与错误抢占都有代价；作者数学任务与有限模型的局部反侧不支持普遍质量保留，memory 阈值的 slice 也不能充当生产 SLO 保证。评分失配或目标质量不可验收时，保留固定预算 self-consistency、普通容量调度/抢占与拒绝过量并发的退路。

对长程Agent主动中止时，质量预算还应绑定“原本最终成功的episode能否活过全部门”，而不是分别给每轮一个看似很高的保留率。一个[受限早停分支](https://arxiv.org/html/2607.06503v1)对仍活跃轨迹的action末token hidden训练分轮failure probe，分别校准门，再在另一划分搜索跨轮预算，将剩余token节省与整条轨迹success recall共同评价；晚门面对的成功人口和剩余工作都已变化，局部门不能直接相乘成全局承诺。这里默认margin只是经验缓冲，逐候选的binomial下界也不会因复用同一validation搜索就自动成为同时有效的certificate；同task重复episodes的依赖、分布漂移与在线hidden读取条件仍须核验。所报两模型/TextCraft的offline截断重放不证明已部署净省wallclock或释放算力后的任务总收益，未达到形式证明的数据资格不靠漂亮均值补齐。应保原始完整轨迹、task分组、所有候选/选中门、取消前后人口与独立终局检查，并计入probe训练/activation暴露、全搜索/校准及误杀和运行时同步成本；质量或独立验收不足时保不abort、固定预算与普通容量控制，不由一个早期高AUC或单点置信界签发成功保留和生产SLO。<!-- source-family:SF-2026-ARXIV-2607-06503 -->

### Verification Granularity 也是可调度的计算状态

把 verifier 固定成逐步检查或整题检查，在任务难度、验证器准确率和预算稳定时简单而合理；约束变化后，过细验证会把预算耗在低风险步骤，过粗验证又可能让早期错误一路传播。调度器因此可以把 verification granularity 与 rollout 数、推理深度并列为 request-scoped compute state：模型或 profiler 只提出难度与错误风险，scheduler 在预算内选择检查单元，verifier 仍拥有证据判定，不能由被验证模型自行提交正确性。

这种自适应以更有针对性的验证换取 granularity calibration、额外控制状态和错误聚合风险；验证器不准时，选择器还会把计算集中到错误位置。固定粒度在任务同质、预算窄或 verifier 未校准时仍是可复算基线。现有证据限数学推理实验与定理假设，没有披露生产硬件、并发和尾延迟，因此只支持“验证粒度进入调度状态空间”，不支持通用吞吐或 SLO 收益。
<!-- source-family:SF-2026-ARXIV-2606-19354 -->

### 先在请求边界选择已验执行模式

不改模型也可以先在请求边界选择一份已测执行模式，而不是让所有请求共用同一配置：prompt/预期输出长度、prefix 复用、memory/batch 压力提出量化、speculation、cache 或 batching 的固定组合，整个请求随后保持该模式。这里“phase-aware”只是特征描述，不是 Prefill/Decode 中途切换；更细粒度控制还需要另验 KV 与执行状态兼容。已知 benchmark 标签可以帮助原实验分类，却不应默认为未知线上流量可得的信息。

[ModeSwitch 首版的有限对照](https://arxiv.org/html/2605.23057v1#S4)说明模式选择应验最终 latency/energy/quality，而不是仅最大化匹配 oracle 标签的准确率；较高分类命中可被 router 开销或越过质量约束抵消。但单A10040GB/Llama3.1-8B 的均值收益不认证生产尾部，部分量化在长输入与memory-pressure的质量代理明显退步，CPU决策时间也不等完整模式装载/切换费。应独立验证真实质量、配置驻留与全部请求成本；特征或质量证据不足时，保留固定已验配置及FP16退路，不让便宜规则或平均accuracy批准所有请求。<!-- source-family:SF-2026-ARXIV-2605-23057 -->

### Model Switch Point 是生成中的版本边界

请求开始前选择单一模型是合理的 routing baseline：artifact、KV、计费和故障归因都保持单一身份。但长回答的难度
并不恒定，始终使用大模型会把简单 suffix 也按最昂贵路径执行；仅按输入分类又看不到生成过程中才显现的难点变化。
一种 training-free 分支先离线校准模型在不同生成状态下的 token-probability margin 等 switch cues，再让 scheduler
在 segment boundary 决定后续片段是否交给较小模型，而不是把两个模型的 token 任意交错。

```text
committed segment + calibrated switch cue
→ scheduler selects next model revision
→ establish compatible context / state
→ generate next segment
→ quality guard or route back to larger model
```

控制权必须保持分层：offline profiler 拥有 cue calibration artifact；scheduler 拥有 switch decision；当前 runtime
拥有已提交 prefix 与 KV；目标模型拥有后续 token distribution。若 tokenizer、position semantics、prompt template 或
KV representation 不兼容，handoff 必须重算 context，不能把旧 cache 当成新模型的 state。收益来自只让大模型处理
困难片段，代价是 profile drift、状态迁移、额外首 token 延迟和错误切换造成的质量下降。cue 未校准、输出短、模型
不兼容或严格一致性任务中，请求级单模型 routing 仍是可靠 fallback。这不是 exact speculative decoding：没有 target
逐 token 验证时，模型切换明确改变输出分布。<!-- source-family:SF-2026-ARXIV-2602-06454 -->

当这种交接细到每个 token，反复把返回调用当作新请求，会重做 prefix matching 和 KV 分配；把所有模型绑在共同 Decode barrier 上，又会让快模型等待慢模型。一条运行时分支让每个模型拥有独立 batch 与私有 KV pool，交接时将本地请求从 `running` 改为 `pending`：本地暂停调度而保留服务状态，收到对端结果后追加已提交 token，再恢复或结束。它保留的是各模型自己的状态，不授跨模型 KV 可移植性，也不改变前述输出接受条件；等待、取消与失败仍须由请求生命周期回收，不能让 `pending` 无限占有容量。<!-- source-family:SF-2026-ARXIV-2610-12242 -->

独立进度还留下组批问题：立刻运行每个零散返回 token 可能制造许多窄 batch，适度等待同模型工作则能摊薄启动与准入成本。但等待阈值过大也会增加早到请求延迟、饿死另一模型，甚至令所有子服务等待彼此。[受限 token-routing 系统](https://arxiv.org/html/2610.12242v1)用固定并发、路由概率与步延迟的稳态模型选择吞吐阈值，并给出对应消融；它不是未知负载下的 tail-SLO 保证，其朴素重准入或缺少动态组批的比较器也不能代表一切现代服务。实际策略须连同驻留KV、额外通信、超时与公平性结算；低并发、路由漂移或严格延迟任务中，即时执行或请求级固定模型仍合理。

模型交接决定下一段由谁生成，另一条更细的分支则把每一步的“选谁”和“生成什么”分开。只在固定专家输出间选择，保持专家分布身份清楚，却无法产生所有专家都缺少的纠正信号；让 router 同时输出专家选择和补充 logits，可以在共同已提交 prefix 上融合两路信号再选下一 token。此时 router 不再只是 scheduler 的选择器，它也取得了生成分布的部分控制权；应共同版本化 router、被选专家、tokenizer 与融合规则，并为专家变化重新建立正确的 prefix/KV，而非沿用前述片段交接的单模型成本账。<!-- source-family:SF-2026-ARXIV-2601-05106 -->

这提高了候选生成能力，也引入 router 与专家两次 forward、状态驻留/重建和额外后训练费用。FusionRoute 的受限对照支持这一局部替代，但部分任务弱于单一专家；其 log-probability 相加未完整写出归一化，策略目标也存在前缀 normalizer 口径问题，不能从这一路径推出严格 DPO 等价、原分布无损或一般最优性。routing head 用专家分歧位置监督，后续 base 表示更新还会改变选择输入；混合后的实际质量必须单独验收。共同前缀无法可靠重建、router 迁移失准或双路开销抵消收益时，请求级单专家或已校准的片段交接仍更合适。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-07182:start -->
请求级选择一个固定模型切片，最容易保证 artifact、KV 与故障归因一致；但 reasoning 与 answer extraction 对深度、宽度和 latency 的需求可能不同。若一个 checkpoint 提供嵌套子模型，可以把 `checkpoint revision × slice mask × phase × precision × KV compatibility` 固化为执行身份，由 scheduler 只在已声明的 phase boundary 选择下一切片，runtime 为切换产生 receipt，并在状态不兼容时重算 Context，而不是复用含义已经变化的 cache。

它用 phase-scoped 弹性减少简单阶段的计算，却引入 phase 识别错误、切换延迟、精度漂移、编译 profile 与 KV 迁移风险；子模型也未必保持父模型的 calibration。作者结果只支持其嵌套架构和所测任务/硬件，不证明任意模型都能安全裁剪。phase 不可靠、切换成本超过节省、输出短或一致性要求高时，应回退固定父模型；若切片不是同一版本化 checkpoint，则按独立模型路由处理。<!-- source-family:SF-2026-ARXIV-2605-07182 -->
<!-- semantic-body-binding:SF-2026-ARXIV-2605-07182:end -->

共享 core 的 loop 模型还可把循环预算分到 prompt 内部、prompt 末端与 Decode，而不只在请求阶段间换模型切片。[LoopDuet 的受限分支](https://arxiv.org/html/2611.07211v1#S3)固定 Decode 深度，减少内部 prompt 的循环，仅让末端 prompt 与生成位置继续；runtime 必须 compact 仍需循环的位置，并声明浅层历史怎样供深层 query 读取。shared KV 是近似选择，不由共用 core 自动保持原函数；queue age 只在离线筛过的预算范围内调节，不提供 runtime 正确性反馈。离线选择、compaction、状态驻留与真实 TTFT/质量同计，支持或净收益失配时回统一深度，不以少循环批准等质量服务。
<!-- source-family:SF-2026-ARXIV-2611-07211 -->

#### 从逐步强模型轮询到事件触发交接

持续让强模型评价每个 partial reasoning step，在验证器可靠、检查成本低时直接；不完整步骤难以判定且跨端调用昂贵时，可以让强模型先生成初始计划，随后让小模型自主执行，只在经校准的异常事件出现时重生成当前步骤，或接管有限后续步骤再交还。低 perplexity 比例与连续 hesitation 只是交接 proposal，不是错误真值或接受证书。scheduler 必须记录共同 prefix、当前步骤是否仍 provisional、触发版本、替换/接管范围和返回点，并沿前述模型身份与 context 兼容门提交，不能把一次重生成变成两个同时有效的输出。

事件触发减少轮询，却增加误触发、漏检、双模型状态和切换成本；省下的大模型 token 比例不是省下的 wall-clock。`arXiv:2604.14847v1` 的 TrigReason 本地实验限 8×RTX4090/SGLang 0.4.9、TP4、温度0.6、每题16次采样，主评价不测 latency；ARC accuracy .948 低于纯大模型 .957，API edge-cloud 也有2.49百分点退步。其 PPL=1/p≥1 与默认 τ=.85 的说明互相冲突，不把该阈值发布成可执行配置。触发无法可靠校准、context 重算昂贵或强一致性要求高时，应保留单模型或必要的持续 verifier；这条混合生成不是 exact speculative decoding。

<!-- source-family:SF-2026-ARXIV-2604-14847 -->

事件触发还可以消费 process reward model 的步骤评分，但低分不自动意味着强模型在当前一步能挽救整条路径。一条受限路由分支把当前评分、此前最差评分、步长与位置作为决策输入，用策略或可恢复性 belief 在接受本步与让强模型重生成本步之间选；后者仍 provisional，完成后交还弱模型续推。累积风险在这里影响追加计算的收益估计，不是不可恢复错误的通用判定，更不赋予 PRM 正确性或 effect 授权。[TRIM exact-v1](https://arxiv.org/html/2601.10245v1)的 POMDP 还假设早期错误不可恢复，必须把该模型假设与实际 reasoning 能否改错分开。

路由成本须包含 PRM、重读 prefix、求解/查表与调用，而非只算强模型 decode token。作者 Qwen2.5-3B/Claude3.7 的 API 路径未实现跨模型 KV overlap，SARSOP 每次约五秒求解及“可能用 lookup”也不等于当前零开销；另一本地双 H100/vLLM 测速不能与 API 质量合并成一条收益曲线。CPT95% 指填补强弱模型分数差的95%，不是95% accuracy，较高预算下另一策略也可能更好。未校准 recovery、分布漂移或切换开销抵消收益时，保留单模型、固定 budget 和必要的持续 verifier，再单独验收完整输出与真实延迟。<!-- source-family:SF-2026-ARXIV-2601-10245 -->

交接还可能让两个模型消费不同的文本视图，而不仅是同一 context 的不同 KV。[token-span relay 的局部实现](https://arxiv.org/html/2601.05167v1)让小模型保留调用command的历史，强模型则消费去掉该command的上下文、生成有限span，再把结果交还；command只是控制proposal，不是答案或正确性证书。由此推导的handoff记录须区分共同已提交文本、每个模型的template/command rendering、实际送入的prefix，以及返回span的模型/停止原因和接续点；不能把“共享history”解释为逐token条件相同或cache可移植。它新增context rendering、prefill、调用与失败重试成本，call/token ratio也不等端到端节省；训练过滤人口、teacher和span长度改变后还要重做质量验收。视图无法可靠重建、teacher迁移退步或重算抵消收益时，回退同一模型/已校准固定交接，而不让控制token获得最终输出acceptance权限。<!-- source-family:SF-2026-ARXIV-2601-05167 -->

### 当前 Confidence 不等于继续计算的 Residual Value

假设两组题现在都答对了 60 道，各有 100 道。给每道题同样多的额外计算，甲组有 12 道由错转对、2 道由对转错，乙组有 3 道由错转对、8 道由对转错。继续算完，甲组净增 10 道，乙组反而少答对 5 道。一个能完美预测两组当前正确率的指标，仍然不能替调度器做出这两个相反的选择。

推理越长，正确率未必越高：中间答案很稳定，后续仍可能纠正；当前置信度低，也不保证更多 token 有价值。决定是否提前退出，需要在同一批前缀上比较现在停和再算一段的结果，估计还能挽回多少错误，也要记下会损失多少正确答案。结合额外成本和校准数据，才能把净收益转换为继续、停止或升级 verifier 的决策。估计器漂移时应退回固定预算或独立验证，不能让自信模型自行拥有停止权。
<!-- source-family: arxiv:2608.27964v1; semantic-body-binding: future-recovery-compute-value -->

固定 token cap 下，量化不仅改变权重 artifact，也会改变 halting controller 读取的 uncertainty 与 trace-stability sensor。运行时必须把 precision 写入 controller/calibration identity：由 bit-conditioned rescaling 与 post-marker confirmation horizon 共同决定是否提前终止；signal 未校准时回退固定预算或经该 precision 验收的保守阈值。这样可减少过早停止，却增加 hidden-state/logit hook、校准与确认 token 成本，并可能因模型或任务漂移而失效。

证据仅覆盖 greedy 4-bit Qwen2.5-Instruct 7B/14B、GSM8K 小型子集（N=54/35）、B=512；作者报告有限统计功效，不证明其他量化方法、模型、任务或生产尾延迟。 INFER-TENSORRT-LLM 只保留 precision/artifact handoff；本节拥有在线 halting control。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05561 -->

#### Parallel Voting 的提前停止必须覆盖未完成 Trace 的最坏移动

等所有 reasoning traces 完成再 majority vote，结论清楚但浪费已不可能改变胜者的 token；只看当前 margin 又会忽略 active traces 之后可能改票。一个 risk-controlled stop 先估计每条 trace 的 answer-switch probability，再用 adversarial bound 计算未完成票数的最坏流向；scheduler 只有在当前 leader 对该上界仍安全时，才能取消剩余生成。

提前停止节省计算，却增加 warmup、estimator drift、风险阈值和 cancellation state。分布变化、估计未校准或高风险任务中，应回退 full-budget vote。作者在三种 reasoning model 和数学 benchmark 上的节省不证明生产并发、其他任务或任意置信目标下保持准确率。
<!-- source-family:SF-2026-ARXIV-2606-12935 -->

并行未完成票之外，顺序采样还有一个不同的停止对象：是否已经识别固定生成分布的 mode，而不是答案是否正确。一个[有先验的聚合分支](https://arxiv.org/html/2602.05395v1)只保留最常出现的 \(L-1\) 个答案计数，将剩余答案聚合为 tail，再计算当前 leader 是真实 mode 的 posterior；这减少了对完整答案分配的枚举，却仍依赖固定有限答案支持、IID 采样、唯一 mode，以及已知频率或包含真实频率分布的候选 prior bank。Answer 等价规则、model/prompt/decoding、prior 人口和聚合级别因此要共同版本化；这是部署身份要求，不是任意生成系统已满足的假设。错误答案也能成为 mode，posterior 阈值只能授权停止继续采样，不能取得事实验收或外部 effect 的提交权。\(L=3\) 的渐近效率结论不等有限预算最优，prior 错配、共享轨迹或相关采样会破坏对应条件；prior 准备、维护与 posterior 的动态规划也有成本。公开评价从每题40份缓存答案形成经验分布，再有放回模拟100步，并非 live serving 或生产 SLO 验证，部分模型的 answer accuracy 低于原停止基线。只在该统计合同及独立质量回归成立时使用此 alternative，否则保留固定预算 vote、原停止规则与外部 verifier。

### Committee 扩大 Proposal Coverage，不自动提高 Verdict Soundness

让多个弱 reasoning path 并行可以提高至少一个候选命中答案的概率，但只有错误足够异质且 selector 能识别正确候选时，
整体质量才随 committee 增长。scheduler 拥有候选数量、并发与预算，local verifier/selector 只排序，独立 evidence 才能
提交结论。收益是覆盖，代价是 token、延迟、相关错误和 selector overfit；覆盖或校准不成立时，应回退单模型、独立
verifier 或 abstention。论文 boosting 分析与实验不证明开放任务中任意 ensemble 都可靠。

<!-- source-family:SF-2026-ARXIV-2605-14163 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22873:start -->
请求级 reasoning route 也可由 early probe 提议：先观察前若干 token 的 entropy trajectory，再预测继续使用当前
模型/预算还是升级另一条路径。Probe 只拥有 route proposal，质量与预算 Gate 才拥有 commit，并必须保存模型、
slice、阈值和 fallback revision。它用少量前缀开销换避免整段错误预算，却会受 domain drift、confident-wrong 与
probe latency 影响。3B–8B 开源文本模型和作者 15 个 benchmark 不证明生产通用性；校准越界时回退固定模型、固定
预算或保守升级。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22873:end -->

### Value Estimation 本身也有成本

#### Cascade 与 Pregen Router 的成本坐标不同

先让廉价模型生成，再决定是否升级，能利用已观察答案的不确定性，适合难度事前不可预测的请求；但一旦升级，系统已经
支付廉价模型成本。生成前 router 虽然证据更少，却能直接把请求送到目标模型。因此调度器不能只比较“升级后的质量”，
而要比较已支付成本、继续调用的边际质量、剩余延迟/预算与弃用前一答案的代价：

```text
post-generation cascade = cheap generation already paid + possible escalation
pre-generation routing   = routing uncertainty + one selected generation
```

Pregen routing 用更低累计成本换事前误判，cascade 用额外生成换更丰富的难度证据。应在同一 workload 上联合报告质量、
平均/尾延迟、总 token/compute、升级率和 fallback；现有理论与实验不提供通用 latency 结论。请求分布稳定、路由特征可靠
时优先 pregen；高风险、难度不可预测或廉价答案本身可复用时 cascade 仍合理。
<!-- source-family:SF-2026-ARXIV-2605-06350 -->

固定实例池适合先验证级联是否回本；一旦调整升级阈值，各层收到的请求量和长度分布也会变，原来的实例数与并行度可能不再合适。[Cascadia 的受限设计](https://arxiv.org/html/2506.04203v1#S3)先根据一组阈值和负载画像给各层分配实例与并行度，内层比较的是各模型层级的模拟延迟最大值，不是单个请求的端到端尾延迟，也不是串行各段之和；外层再改变阈值，比较这些配置在代理质量和时延之间的取舍。部署时应把阈值、流量画像、模型与资源配置一起版本化，单独测升级后请求的质量、排队和 SLO；代理评分不能替代请求级正确性。离线测量、反复求解和潜在的实例重配都要付费，画像漂移、迁移成本或质量未验证时，可沿用已验的固定配置和保守升级，不能把模拟更优直接当成在线重配许可。

<!-- source-family:SF-2025-ARXIV-2506-04203 -->

生成前路由还可以为每个model独立学习hard/easy classifier，再校准后选topK，而不假定一份全局难度能代表全部能力。开放模型可用自身hidden，commercial模型则只能用external embedding proxy；[VeriDispatcher的受限分支](https://arxiv.org/html/2511.22749v1)要求把这两种支持身份分开，外部代理和难度概率不等模型自知或功能正确。共享reference的功能改写再80/20划分，未按design家族隔离时只支持该家族内迁移，不授全新设计泛化；温度校准也不消除训练支持依赖。topK模型数与pass@k采样数是不同预算轴，oracle union不是可交付单答，最后独立功能验证仍必要；单强model可更优，原量尺/边界未闭不补精确recipe。应保存design/改写谱系、标签与验证协议、各embedding/classifier/校准版本及候选预算；40%云call不是全部token/费用，open-only如外送embedding仍会披露任务。全部改写/工具标注、模型prefill/selector、多模型驻留和最终回归全费；支持、权限或质量预算失配时，保固定强model、保守升级与最终验证，不由少调用批准隐私、免验证与净SLO优势。
<!-- source-family:SF-2025-ARXIV-2511-22749 -->

模型能力固定时，失败日志只需帮助更新 router 与升级阈值；若便宜 tier 的失败集中在可训练的局部任务，可把失败簇用于定向蒸馏，再**重训 router、重估每 tier 阈值**。这时模型版本、训练选例、路由策略与校准集是同一个闭环版本，不能改了便宜模型却沿用旧估计。训练数据与更新由模型 owner 承担，scheduler 拥有重新校准、发布和 fallback；失败日志有选择偏差，教师质量、训练费用、校准漂移与回滚都要单独验收。不可训练的新任务或校准证据不足时继续升级，不能用蒸馏代替风险控制。[RouteNLP exact-v1](https://arxiv.org/html/2604.23577v1)的定向选例对照来自 benchmark；其八周 shadow pilot 没有 A/B，也未在生产失败日志运行该训练环，因此成本/P99 观察不是闭环训练的因果收益。

<!-- source-family:SF-2026-ARXIV-2604-23577 -->

失败经验也能在不重训模型的情况下改变可选路径。仅按原请求路由时，选择是直接交给小模型或大模型；若小模型能从历史示例中获益，就多了「加示例后再用小模型」的选项。[EchoLM 的受限分支](https://arxiv.org/html/2501.12689v1#S4)先按语义相似缩小历史请求—回答对的候选集，再估计示例对这个请求和小模型的帮助；路由器结合示例和当前负载，选择加示例的小模型或大模型。例子只是这一次的输入，不是缓存答案，也没有改权重。语义相似可能选到无帮助的例子；历史记录的读取授权仍独立于效用分，不能由命中批准跨租户复用。

这条路径要把示例检索、效用打分、增加的 prefill 和离线筛选成本都计入，再比较最终质量、排队和尾延迟。[作者对照](https://arxiv.org/html/2501.12689v1#S6)支持特定模型与负载中的质量—成本取舍，平均评审分不担保难例或尾部 SLO。如果合法且有用的示例稀少、质量预估失准或增加的输入成本过高，直接按原请求路由或保守升级仍更合适。这里检索是在构造一条可选执行路径；下面讨论的是已知候选是否值得再花钱检查。
<!-- source-family:SF-2025-ARXIV-2501-12689 -->

最便宜的 router 只用 prompt embedding、静态规则或小模型估计 endpoint value，适合目标少、差异稳定和严格
latency budget；更强的 estimator 可能需要 partial reasoning、retrieval、probe execution 或额外模型调用。若默认
对所有候选都运行最贵 estimator，routing quality 可能提高，inspection cost 却先吞掉收益。因而 routing policy
需要把“是否继续检查某个候选”也作为决策：

```text
zero-cost request features
→ cheap value estimates for candidate endpoints
→ compare expected value of better information with inspection cost
→ selectively open expensive estimator(s)
→ route or retain an unopened fallback
→ record decision trace and realized outcome
```

Reservation-price / value-of-information 模型提供一种可解释近似：只有预期改进超过检查成本才展开候选，并允许在
成本过高时直接使用 cheap-only 路线。它新增 value calibration、conditional-independence/model-form bias、
heavy-tail error、estimator freshness 与 exploration debt；成本也必须包含额外 latency、tokens、tool/API charges 和
SLO risk。集中 router 能统一 welfare，却成为 calibration owner；让 specialists 自报 value 可降低中心知识要求，
也会引入 strategic bias，不能把局部 utility 当成系统最优。候选只有一个、cheap estimate 已可靠或 inspection
deadline 极紧时，固定 routing 仍更合理。

#### 效用预测与委派率预算需要分别校准

不确定度可以指出小模型犹豫，却不能证明升级会改善结果；专家平均更强，也不代表对当前请求有正增量。一个替代分支在有真实标签的独立历史样本上，拟合 expert 与 probe 分配给真实类别的概率差，在线只用该 delegation-value predictor 提出升级建议。标签未知时不能直接计算真实差值，预测也不拥有真值 authority；模型、群体和错误代价改变后，应重新核标签、损失与调用成本，而非沿用旧 confidence。

若控制目标是总体委派率，还要将预算门与效用训练分离。`arXiv:2604.14251v1` 的 CTD 用独立数据分别训练 safety probe、差值 predictor 和校准门，先在 estimation split 筛选阈值，再在独立 testing split 固定顺序做 binomial 验收。IID、有限且与测试独立的阈值集合条件下，PAC 保证约束总体期望 delegation rate，不是逐请求、逐 batch 或美元总额 hard cap；performance 是经验优化，不从预算保证推出同强度的安全风险保证。检查/训练/标签与专家调用均有成本，弱专家也只在部分输入有用。校准漂移、收益不可识别或预算紧时，冻结门或回退固定路由，实际计费、硬预算与 SLO admission 继续独立否决。

<!-- source-family:SF-2026-ARXIV-2604-14251 -->

#### Model Routing 与 Test-time Scaling 必须结算同一个 Budget

先选择模型、再为已选模型固定 reasoning/sample budget，在 endpoint 很少且每个模型的 quality-cost curve 稳定时容易缓存和
解释；当不同请求在“小模型多算”与“大模型少算”之间的最优点变化时，两个独立 controller 会重复消耗 exploration budget，
也可能各自满足局部阈值却共同越过 latency/cost SLO。Scheduler 应把 `model endpoint × test-time budget` 视为联合 action，
以同一 request features、quality estimate、token/latency price 和剩余 deadline 在线选择，并把 route revision、budget、
停止条件与 realized outcome 写入一个 decision trace。Model runtime 执行已准入 action，但不能自行扩大预算。

联合优化可以在共享约束下重新分配 compute，却新增组合 action space、online calibration、non-stationary reward、exploration
regret 和 tail-risk；质量 estimator 偏差会同时误选模型与预算。固定路由/固定 budget 是必须保留的 canary 和 fail-safe，
当 estimator drift、样本不足或 deadline 紧时应直接回退。`arXiv:2605.30898v1` 的 §3、§4 只支持 UniScale 在作者披露
models、tasks 与 cost model 下的 online joint optimization；§6、§7 不证明统一 policy 跨 endpoint、价格、并发和生产 SLO
仍占优，也不使离线 routing 或固定 scaling 失效。

<!-- source-family:SF-2026-ARXIV-2605-30898 -->

### 从经验 confidence threshold 到有条件的 Risk Contract

多层模型 cascade 的 routing 可以从经验 confidence threshold 演进为带假设的 risk contract。每个 tier 用 held-out calibration 把 response frequency 或 logprob 转成 conformal prediction set；只有集合足够小才 commit，否则升级到更强模型。这样把误差预算与预计 cascade cost 放进同一调度状态。

这不是无条件置信度。Finite-sample coverage 依赖 exchangeability，更紧的 cascade-level bound 还依赖 selection-preservation；open-ended output 需要额外 answer clustering。重复采样、标注 calibration 与 drift monitoring 都是成本。Domain 漂移、严格 latency 或缺少标签时，保守阈值或直接使用大模型仍是可成立分支。第 66 章拥有 calibration set 与 evaluator identity，本章只拥有 commit / defer、tier selection 和 cost accounting。

<!-- semantic-body-binding:SF-2025-ARXIV-2511-07396:start -->
级联也可以把昂贵模型的答案当作一致性参照，再用生成后confidence决定是否继续，而不声称直接预测真实正确率。一条[受限成本约束分支](https://arxiv.org/html/2511.07396v1#S4)分别用一份数据比较参照regret、另一份数据估计各候选阈值policy的成本分位数；但最昂贵模型也会错，低regret既可能保留共同错误，也会惩罚便宜模型独有的正确。固定policy在exchangeability下的边际分位数资格，不自动传给复用同一校准集筛选出的policy，更不是给定已通过筛选后的条件预算保证；候选搜索、ties、分位数越过样本上界和无可行候选的返回都需明确，不能由一个conformal名称补齐。模型价目、输入/输出长度与多次采样共同定义成本，不能将单模型固定价或阈值搜索时间代为完整费用。全模型制备、候选搜索/校准、每tier已发生的生成及独立质量/预算回归均付费；参照、人口或预算资格失配时，保固定阈值、单一已验模型与真实runtime限额，不由高agreement、少数经验超限或局部API美元节省批准正确性、概率预算和生产SLO。<!-- source-family:SF-2025-ARXIV-2511-07396 -->
<!-- semantic-body-binding:SF-2025-ARXIV-2511-07396:end -->

同一 cascade 进入分布式、逐行的二值语义查询后，原先先看完整数据再定全局阈值的做法会挡住流式执行。此时每个 worker 可在自身 partition 内保留 proxy 分数、已向高成本 oracle 询问的标签和两个 accept/reject 阈值，随着 batch 到达更新；全局质量约束须说明各 worker 的失败概率如何合成，而不能把局部准确率直接当作全局保证。若用户有明确 precision 与 recall 下限，可用抽样和逐批阈值修正换取受假设约束的联合保证；若只给成本—质量偏好，可用经标签校准的概率选阈值，但不再声称同一种形式保证。分区无通信减少同步，却使小 partition、类别不均衡和校准漂移成为新失败面；缺足够标签或高风险时仍应升级 oracle 或停止近似。这个[受限实现](https://arxiv.org/html/2604.00660v1)只评估二值 row predicate 的 semantic SQL，不证明开放文本生成、任意集群并发或生产 SLO 的级联收益；第 66 章继续拥有标签与评估合同，本章只决定逐行委派和跨 worker 的 admission 预算。<!-- source-family:SF-2026-ARXIV-2604-00660 -->

### 近重复 Workload：先验证兼容，再执行代表项

当 workload 含大量近重复请求时，调度器可以把“逐项执行”推进为“先验证语义兼容，再对代表项执行”。兼容键不能只有 embedding 距离；至少还要绑定模型与 embedding revision、阈值、必须精确匹配的业务属性和 evaluation epoch。代表项随后只替代已通过兼容门的成员，不能把近邻关系直接升级为输出等价。

该分支用更少的下游调用换取 proxy drift、分区内比较和错误合并风险。高风险、长尾、分布漂移或 equivalence 无法验证的 item 仍应回退逐项执行；proxy 的校准与错误率由第 66 章拥有，本章只拥有执行 admission、分组和 fallback。

### 模型集合的制备与选择时点

模型选择还可以先在任务到达前构造可复用portfolio，而不对每个请求运行完整大模型或在线微调：从同一generalist分别在不同数据分区posttrain小specialists，再用目标任务的一段有标签validation窗口比较全部成员，冻结一个模型或小ensemble供后续预测。[Chroma的受限分支](https://arxiv.org/html/2510.06419v1#S3)改变可选资产与选择时点，不是逐输入可得的oracle，也不能把成员训练未见该dataset称为全流程无目标标签。必须分开基础训练、全部specialist制备/驻留、全N验证与后续选中成员的forward；只有足够重复使用且分布稳定时，选择费才可摊销，FLOPs近似更不等加载、墙钟或tail SLO。单best在部分规模/指标胜过ensemble，更多成员或参数不必单调；validation选点与合成bias分解也不证明选到了真实最小误差。制备、选择、刷新与独立未来质量回归全部计费，目标漂移、标签不足或摊销不合时，保单generalist、较小固定集合与重新校准/原推断路径，不由少active参数批准普遍scaling、免费适配和生产最优路由。<!-- source-family:SF-2025-ARXIV-2510-06419 -->

<!-- source-family:SF-NITSUM-SERVING-TIERED-LLM-REQUESTS-WITH-ADAPTIVE-TENSOR-PARALLELISM -->
### Heterogeneous Model Pool 与 Routing Policy 要独立版本化

按模型名称硬编码路由，在候选少、能力差异稳定时直接；模型池频繁变化后，query classifier 与具体 deployment 绑定会导致每次换模型都重训策略。更稳定的接口先预测多维 capability requirement，再与配置化 model profile 做 shortfall matching：

```text
query → capability requirements
model pool revision → capability profiles
→ feasible matches → cost/SLO selection
```

Router 拥有选择权，不拥有模型能力真值；profile 需要持续由独立 evaluation 更新。解耦提高替换与跨语言复用，却会产生 profile 漂移、不可辨识维度和错误 shortfall；高风险任务或证据不足时回退固定强模型/显式 allowlist，不能把线上部署声明当作普遍质量证明。

<!-- source-family:SF-2026-ARXIV-2605-17106 -->

### 多轮 Routing 是带剩余预算的序列决策

逐轮选择最便宜或最强模型，在各轮独立时足够；多轮会把早期选择写入 context，并改变后续成功率与剩余预算。Routing owner 应保存 session state、累计成本和终局效用，把模型选择建模为有限 horizon MDP，并从离线轨迹学习 policy。收益是优化整段会话而非单轮准确率，代价是 counterfactual coverage、离线分布偏差和策略漂移；日志覆盖不足时应回退规则路由或保守强模型。exact-v1 只支持 SeqRoute 披露的任务、日志与成本模型，不证明任意在线流量下的最优性。<!-- source-family:SF-2026-ARXIV-2605-25424 -->

### Calibration 是在线 Routing State

多模型路由把静态 confidence 当作可比较分数，在模型、流量与反馈分布稳定时足够；线上漂移会让同一分数在不同模型和置信区间表达不同风险。Router identity 应包含 per-model/per-band calibration factor、feedback delay、selection policy 与 forgetting schedule；calibrator 只更新 routing evidence，admission controller 仍按 SLO 与安全约束决定派发。

校准也可以支持一个离线定义、线上只读取小模型结果的升级分支：validation 中按 small-model confidence 分箱，在每个箱估计 large 相对 small 的平均 calibrated-confidence advantage，选出增益较小的 K 个箱保留 small；线上先让 small 完整生成，再按所在箱决定是否调用 large，而不是每次先跑两模型才路由。这里两模型各自的 marginal calibration 不证明 large 在 small-confidence 条件箱内仍已校准，[有限实验](https://arxiv.org/html/2601.07965v1)的 accuracy—small-use ratio 也不是完整 latency 或 SLO 证书。离线双模型生成与校准、small 已沉没的 Prefill/Decode，以及升级后的 large 重新 Prefill/生成均应入总账；bin 人口、模型或 confidence extractor 漂移时冻结该策略，回退经真实标签验收的固定强模型与原 admission Gate。该分支改变的是何时升级，不把高 confidence、双模型 agreement 或清洗用 pseudo-label 提升为答案真值。<!-- source-family:SF-2026-ARXIV-2601-07965 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22949:start -->
在线校准提高适应性，却受到 chosen-answer feedback bias、冷启动和反馈延迟影响，也可能形成自强化路由；反馈稀疏时应冻结校准或回退保守静态策略。arXiv:2605.22949v1 的方法与实验只支持论文模型、反馈与路由设置，不证明在线 confidence 可直接视为真实正确概率或跨模型通用尺度。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22949:end -->

当反馈只在少数已选模型或用户不满意时出现，平均 reward 还会掩盖 selection bias，并把满意度底线误当成可用成本交换的软目标。Router 应把反馈方向、缺失机制、model-selection propensity 与 per-user satisfaction debt 一起版本化，只在置信下界仍满足 SLA 的可行集合中最小化成本；探索策略只能更新 evidence，不能越过硬资格、安全或延迟 Gate。

这种 constrained online routing 用更少显式标注换持续适配，却依赖可行性、反馈诚实性与校准假设；delayed/strategic feedback、冷启动用户或候选模型整体不达标时，理论保证不再成立，应回退固定强模型、显式反馈或人工策略。`arXiv:2606.19376v1` 的成本与满意度结果只绑定作者 benchmark、反馈模型和候选池，不构成生产 SLA 保证。

<!-- source-family:SF-2026-ARXIV-2606-19376 -->

即使质量反馈可用于更新 router，固定的成本 penalty 仍会在价格或模型池变化后失校准。预算感知路由需要把三个反馈周期连起来：按请求上下文估计模型质量、以实际计费更新平均成本与 dual price、在模型加入或移除时重新探索其质量—成本位置。Router 只拥有带版本的选择策略与估计；平台计费拥有真实价格，admission 仍拥有 hard SLO、总账上限和最终派发。`per-request 平均成本目标`不是每一请求的实际费用上限，更不能替代账期总额限制。<!-- source-family:SF-2026-ARXIV-2604-00136 -->

闭环 pacing 能适应漂移，却支付探索流量、标签延迟、成本模型误差和控制振荡；反馈稀疏或价格更新不可信时，应冻结策略或回退经校准的静态路由。该分支仅有作者固定 reward matrix、注入漂移、三模型离线实验；它没有证明 live 流量、延迟/SLO、账期总额或 formal bandit regret，因此不能把模拟中的预算遵守写成生产保证。

当候选模型表现为一个大 adapter library、设备又只能驻留少量 adapter 时，Calibration 与 Placement 不能各自把对方当作外生常数：resident set 改变 cold probe 的成本，router 的选择又决定哪些 adapter 能取得反馈、进而影响下一次驻留估计。一条条件分支用快时标的质量/不确定性与 cold penalty 选择请求路径，慢时标再调整 resident set；显式 probe 窗口给被当前估计长期压制的 adapter 收集反馈，逐渐拉长 epoch 则减少反复加载与 cache churn。调度 owner 联合保存反馈、选择历史和 residency，驻留 bytes 与具体换入执行仍交给运行时，路由分数不能替代安全或 SLO admission。

这个闭环增加强制探索流量、冷加载和慢层求解成本。受限 sublinear regret 依赖 IID/full-rank context、可辨识 hot set 的 coverage/margin/separability 以及 exact cache optimizer，不能给常用 greedy 实现或任意漂移流量贴同一保证；作者以 adapter 加载校准和合成请求/utility 作评估，也未给完整 Serving TTFT/P99/SLO 验收。质量已知、驻留集合稳定或全部 adapter 能放下时，静态映射与普通路由仍合理；反馈或可缓存性不足时应冻结驻留计划或回退受控探测，而不是让一次质量误估持续自我强化。

<!-- source-family:SF-2026-ARXIV-2604-16583 -->

驻留计划决定哪些 adapter 留在 GPU，但不决定一次冷请求是否必须空等。[CaraServe v1 §4、§7.2、§7.5](https://arxiv.org/html/2401.11240v1#S4)让 GPU 继续计算基座，CPU 临时只算 Prefill 的 LoRA 增量 `xAB`，同时把同一 revision 的 adapter 加载到 GPU，实际就绪后才切回 GPU。重叠只能隐藏部分等待：每层 activation 往返、同步和 CPU 排队仍要计入。单 A10、Llama2-7B、9 请求/秒、rank 64 的合成对照中，平均 TTFT 仍比 GPU 已热的 Cached 基准高 22%；八卡调度实验用的是 Cached 后端，不能当作 CPU 冷路径与调度联动的实证。CPU 或链路预算不足时，保留等待加载的路径；adapter 已热时直接走 GPU。<!-- source-family:SF-2024-ARXIV-2401-11240 -->

已profile各rank满足指定SLO的吞吐工作点后，放置还可按rank需求预测与物理副本状态共同调整：用前时段TPS估各rank负载，计算server budget、round/分箱，再排列新assignment靠近旧放置，同步提出概率router和adapter map。[LoRAServe的受限分支](https://arxiv.org/html/2511.22880v1)主要聚合host memory，远端取用仍要source host→GPU→RDMA→destination GPU，并在请求后回存destination host，不是远端host零copy。成功才更新map、无旧流量才删副本，是状态次序而非完整并发一致性证明；epoch/lease和失败恢复未披时不补协议。应绑定base/adapter revision、rank/TP、profile-SLO、预测窗口与实际复制完成，分验质量、隔离、队列和burst；heuristic不授全局最优或强SLO。四instance各TP4不是四GPU，weak scaling、重标伪adapter/压时戳和不同TTFT门限不拼同流量收益。全部驻留/profile、估计放置、host/GPU复制/RDMA/回存、失败和独立质量/隔离回归均费；预测、可用副本或净预算失配时，保静态已验映射、保守副本/路由与原admission，不由少GPU或确定性名称批准故障一致、净零copy和任意突发时限。
<!-- source-family:SF-2025-ARXIV-2511-22880 -->

#### Answer 前 Routing 只能预测反事实效用

总是调用最强多模态模型可以避免选择误差，但成本和延迟最高；基于 prompt embedding 的路由在候选模型差异稳定时更便宜。answer 前的 router 实际预测的是“若调用某模型，预期效用如何”，这是带选择偏差的 counterfactual proposal，不是已观察质量。路由状态应绑定请求表示、候选模型版本、训练反馈和校准区间，admission controller 再结合成本、SLO 与风险决定派发。

这种预测减少全量试跑，却会遭遇未选模型缺反馈、分布漂移和模态特征遗漏；高风险、冷启动或校准区间重叠时应回退最强模型、并行比较或人工策略。`arXiv:2605.11301v1` 的 §2–§4 和 Appendix E 只支持作者候选池与多模态 benchmark，不证明 router score 是真实正确率或跨模型通用尺度。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11301 -->

路由标签本身还须区分“达到质量下限”“相对另一模型胜出”与“两者都失败时避免额外费用”：若把最后一种也标成选择小模型的正类，classifier即使准确预测该标签，也没有预测小模型达到下限的概率。[ECVL的受限定义](https://arxiv.org/html/2510.27256v1#S3)允许cloud低于MES时直接取这类正标签，因此较高本地份额也可能来自共同失败，不能解释为难题上小模型更强、问题本身不可解或安全区扩大。MES/rubric、模型对/版本、标签规则和阈值须共同绑定，并独立报告选中答案的达标率与两者皆失败人口；正文另述正类口径未闭时不照补完整训练recipe。相对偏好、judge分数与真实任务成功分开，流量share也不代实测能耗、价格或隐私。全部双模型制标签、人审、router编码/训练/选参、选中模型及网络和独立质量回归都计费，同卡离线均值不认证真实端云或tail SLO；标签支持、质量底线或净费用失配时，保真实标注校准、明确失败/Unknown、经独立验收的固定模型或人工处理，不让较便宜的选择分数代签答案合格。
<!-- source-family:SF-2025-ARXIV-2510-27256 -->

按prompt预测的理想质量级，还不一定符合当前worker容量。可以先用离线profile估每请求需要的近似级，慢时标联合分配各级worker与吞吐份额，再把近期理想级的直方图迁移到可承接的容量份额，快时标才按迁移概率选级、按队列与处理时间选worker；一条[受限图像服务分支](https://arxiv.org/pdf/2511.06724v1#page=6)据此分开质量预测、容量计划和当次派发。迁移可能把部分请求降质，profile中的平均损失不授逐prompt保真或硬deadline；按级距贪心亦不因每个源的损失随距离增长，就取得任意跨级代价矩阵的全局最优。近似级还须绑定实际执行身份：语义近邻命中旧中间noise后用新prompt续去噪，不是精确同输入cache；整model替代是另一策略，不能默认为两者任意联合的最优配置。应保存模型/solver与近似级、profile人口/质量分母、历史H/容量F、概率归一和队列时钟，连同缓存/网络/加载失败的原模型路径；临时双驻留和背景恢复仍付费。只对SLO内成功请求计算的质量，须与所有请求的超时、吞吐及失败分母联报，不能由选择后均分签全人口质量。全部变体造图/判分、classifier训练/漂移重训、容量求解/迁移、存储网络/重加载和独立质量/尾SLO均计费；预测、容量或切换资格失配时，保已验固定级、原模型与保守admission，不由平均少违约或近似级有序批准任意质量最优、故障无损和生产净速。<!-- source-family:SF-2025-ARXIV-2511-06724 -->

反事实质量 profile 的标签取得也有两项独立压力。用模型合成 profiling queries 和参考答案可减少人工标注，但生成问题是否覆盖部署难度，与生成答案是否正确不是同一风险；弱生成器可能同时偏向容易的问题并提供错误标签。一条受限替代用合成问题调用候选池，按答案一致性与模型分数建立局部 skill profile，避免把生成器答案直接当 gold label。Consensus 消除了这项标签依赖，却没有消除 query 覆盖偏差或候选池的相关共同错误，agreement profile 仍只是路由证据。<!-- source-family:SF-2026-ARXIV-2601-09692 -->

这要求 profile 一起绑定 generator、query 人口、候选模型池、答案 extractor、聚类与训练期统计；更换其中一项就可能改变 score 的含义。离线生成、全池答题、embedding/聚类和在线多模型调用均付成本，不能把 annotation-free 当免费或正确概率已校准。作者受限离散答案任务中，BBEH 的合成与真实技能排序出现负相关，过滤更多合成数据也有退步，不能靠 consensus 或扩大数据量自动修复。真实 held-out 标签不足、query 覆盖失配或共同错误不可控时，保留真实标注校准、固定可信模型或原保守 router，而不让 agreement 越过派发与 SLO Gate。

路由信号也可以从小模型自己的 Prefill 中取得，而不另跑一个 query classifier。一条受限接口在 prompt 尾追加专用 introspection token，只让该位置使用局部 LoRA，读取其 hidden state 预测是否留在本地；原 prompt 路径保持冻结，生成仍从原来的最后一个 prompt token 启动，并将专用 token 的 KV 排除在 Decode 之外。这里“保持原生成路径”依赖 token mask、adapter 作用位置与 KV 排除合同，不是任意 batch/backend 的 bitwise 等价或回答正确性保证；预测目标仍由任务、judge、解码及标签人口定义。<!-- source-family:SF-2026-ARXIV-2601-03511 -->

这个分支先支付小模型 Prefill：留本地可复用其 prompt KV，升级则强模型还要重新 Prefill，不能把内置预测称作决策前的免费 router。专用 token、adapter 与分类头的训练、校准和额外计算也须计入总预算。[必要方法与反侧](https://arxiv.org/html/2601.03511v1)的延迟分析采用特定运行时测量与平均长度代入，reliability 又把升级回答视为正确，因而不能由该分析直接授生产端到端时延或真实正确率。接口失配、校准漂移或升级成本过高时，仍可回退外部轻量 classifier、静态强模型路由或独立质量验收；原本的派发与 hard SLO Gate 不交给 introspection 分数。

### Learned Router 必须绑定它所在的 Deployment Calibration

learned router 的 feature、cost constant、SLO、pool topology 与 deployment calibration 是一个版本化决策身份；模拟器或另一资源池上的策略排名不能直接发布。小 pool、极端 scarcity、输出分布漂移或 calibration 失效时，应回退 queue-count、spreading 与保守 admission。<!-- source-family:SF-2026-ARXIV-2609-16206 -->

作者 A40、vLLM/NIXL workload 中输出长度主导路由，不构成跨模型因果定律。在线策略只有在观测与训练分布一致、且 fallback 能满足 SLO 时才取得调度权。

### Inference-time Process Guidance 也是可调度资源

训练期 process reward 把监督写进参数；另一分支在 inference 中检索参考过程或让 reward Agent 对当前 trajectory
给在线 guidance。它把 guidance model、retrieval index、call budget、evidence freshness 与 target trajectory 变成
新的 request-scoped resources：

```text
current state + task identity
→ retrieve/reference process evidence
→ guidance proposal
→ target Agent accepts, rejects or requests more
→ outcome verifier
```

Scheduler 需要决定何时调用、最多几次、是否并行，以及 guidance latency 是否仍在 SLO 内。额外 Agent 可能产生
错误 authority、同源偏差、循环调用和成本放大；训练期 reward、固定 rubric 或无 guidance 的单 Agent 在低预算、
短任务和 verifier 已充分时仍成立。Process Reward Agents 提供 Experimental case，不证明在线 guidance 普遍优于
训练或简单 reranking。

## 稀疏模型：请求队列背后的 Expert Working Set

对 Dense 副本，固定权重驻留后，队列长度与 context 往往已能解释大部分负担。MoE 增加了一份随 token 路由变化的 working set：两组请求即使 token 数相同，也可能需要完全不同的 expert 权重读取与通信。调度优化的对象因而要区分三个层次：把请求送往哪里、逻辑 expert 的哪个物理副本执行，以及哪些权重提前驻留；模型 router 的 top-k 语义保持不变。

均分请求不保证专家的接收负载均匀。假设在同一 MoE 层，两个 rank 各发起 8 个派发条目，每个条目对应一个 token 选中的一个逻辑 expert。若这些 expert 都只由 rank 0 承载，两端的发出量是 8/8，收到量却是 16/0。这里计的是派发条目，包含同卡交付，不是网卡传输量。固定这一批 token、路由和放置时，只换发送者不会改变接收端合计；重新分批则可能改变这一批的负载。如果同一逻辑 expert 有可用的物理副本，可以把部分条目派给另一副本来分摊接收负载，但不改模型的 top-k；副本驻留、通信以及重新放置都有成本。

因此不能用一个计数指挥两侧。[DeepSeek V3/R1 的历史披露](https://github.com/deepseek-ai/open-infra-index/blob/3122a25220273cb0806f591e52c4171bd869d8ad/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md#achieving-optimal-load-balancing)在 Prefill 分看 Attention 计算和作为发送量代理的输入 token 数；Decode 分看作为 Attention 负载代理的 KV 使用量和作为发送量代理的当轮活跃请求数；专家端另看最重接收 rank。排查时，把条目、实际字节和完成时间对齐到同一模型、阶段、MoE 层、迭代及路由与放置版本，再用可比服务窗口的 TTFT、TPOT 和 goodput 验证改派或重配是否有效。披露没有隔离各策略的性能收益；负载稳定、观测不可靠或重配不抵成本时，原来的队列和静态放置仍是合理做法。

下面先讨论既有副本的选择与 KV/weights 联合容量，再讨论预测搬运、设备变化和故障恢复。它们分别改变数据位置或执行形态，不让更高 locality 越权成为 token 正确性证明。

### MoE Decode：从 Queue Length 到 Expert Working Set

假设两张卡都放得下专家甲和乙的副本，一轮有六份工作送往甲、两份送往乙。把每种工作都平分，每卡处理四份，却都要读两套权重。改成一张卡只跑甲、另一张只跑乙，每卡只读一套权重，最忙的卡却要处理六份工作。若瓶颈是把等大的权重各读一遍，后者有利；若瓶颈是逐份计算，或者每卡最多接四份，选择就会反过来。这里固定模型选出的专家，只改变由哪个副本接单。

已有expert副本和placement固定后，还可改变同一轮各expert究竟由哪个副本处理，而不改模型选出的top-k身份。计算受限时均分token通常合理；小batch的memory-bound阶段，等大小expert的权重读取更接近每卡实际activated expert数量，集中同一expert的token可少读副本，却可能加重该卡token计算/容量压力。[METRO的受限分支](https://arxiv.org/html/2512.09277v1#S3)按此目标选择副本，实际greedy不同于求得ILP最优；全局token收集、重复top-k、计数/锁与dispatch一致性也是成本和正确性前提，相同输入不证明各rank并发tie顺序必给同一计划。应冻结checkpoint/top-k、replica placement、batch与执行epoch，先验每个token的完整派发/合并，再量memory、计算和网络瓶颈；低batch转网络latency-bound时旧TP/固定路由仍可更合适。有限A100实测与B200大模型模拟分开，4.11倍是模拟固定归一TPOT、允许更大batch的点，不授同batch实测或tail SLO。全部副本驻留、collective、planner/kernel/graph padding、模拟校准与独立数值/全服务回归计费；容量、跨rank计划或收益不闭时保原EPLB/静态派发，不由少activated experts、无deadlock或层内省时批准最优、无drop和生产净速。<!-- source-family:SF-2025-ARXIV-2512-09277 -->

#### Context Parallel 与 Expert Communication 必须分开建模

固定 Context Parallel degree 在 workload 稳定时易部署；MoE Decode 同时受 KV placement 与 expert all-to-all 压力控制，二者随 request 长度和 routing 分布变化。Request-level plan 因而要绑定 topology、KV placement、collective epoch 与迁移 frontier，由 scheduler 选择 CP 形态，而 cache/collective owner 分别确认状态可用性。

动态调整能避开单一瓶颈，却支付 replan、KV migration、collective reconfiguration 与尾延迟抖动；收益不覆盖迁移成本或 epoch 无法对齐时，应保持固定 CP。`arXiv:2605.21100v1` 的 §3 与 §5 只支持作者 MoE decode 实现；§6 不证明任意模型、互联或多租户 SLO 都能获得净收益。

<!-- source-family:SF-2026-ARXIV-2605-21100 -->

<!-- daily-20260621:infer-scheduling:start -->
### Expert weights 与 KV 的联合 working set

专家少驻留一块，省出的空间可以容纳更长的上下文，却可能让下一步多搬一块权重。[WiSP](https://arxiv.org/html/2606.21868v1#S3)把两者放进同一显存预算：先保住目标并发和上下文所需的 KV 下限，再据访问历史估计给各池多一字节能少等多久。若同一用户反复触及少数专家，给更多冷专家留位置的收益就可能低于留给 KV。

这也解释了为什么预测准不等于应当抢先传。论文单流 Decode 对照里，单个 token 的计算太短，推测传输难以隐藏，反倒挤占必需的 PCIe 搬运，打开预取后吞吐下降。用预测来调驻留上限和用它预取下一层是两项决定，完整在线控制器的轨迹仿真（表 5）与排空边界上的双池调整实测（表 6）也应分开看。

**Trade-off、failure、共存与回退。** Qwen3/Kimi 的受限设备结果是在 94 GiB H100 上用 gpu-memory-utilization cap 模拟，并非真实小卡；预测错误还会同时触发 expert miss 与 KV pressure，质量保持也不等于 tail SLO。 若预测频繁落空，先固定 KV 余量，恢复原有专家驻留与按需调入策略；在相同请求轨迹下分别核对缺页等待和逐词间隔，再决定是否让两类状态重新竞争空间。

#### Source evidence boundary

- `SF-2026-ARXIV-2606-21868` — primary `arXiv:2606.21868v1`；exact-v1 URL=`https://arxiv.org/html/2606.21868v1`；Method=`https://arxiv.org/html/2606.21868v1 — §3 WiSP`；Evaluation=`https://arxiv.org/html/2606.21868v1 — §4 Fig. 2; §5 Evaluation`；Non-proof=`https://arxiv.org/html/2606.21868v1 — §5 Setup and honest scoping; §6 Conclusion`。
<!-- daily-20260621:infer-scheduling:end -->

### 请求 Locality 与 Expert Placement 是两道决策

Dense Decode 中，least-queue 或 shortest-load routing 常能近似 worker 的下一轮成本；MoE 改变了 service-time
来源：同样数量的 requests，若它们共同激活较少 experts，weights 更可能留在近端 cache/HBM；若 expert union 很大，
即使 queue 一样短也会产生更多 weight traffic。因此 routing state 需要从 request cardinality 扩展为条件服务成本：

```text
prefill observes expert activations
→ summarize them under the same KV-block lifecycle
→ map request to an expert-locality region
→ within a bounded locality band choose the less-loaded decoder
→ reconcile completion, eviction and worker-epoch changes
```

离线聚类可以把相近 expert signatures 映射到同一 decoder，在线 band 则防止纯 locality 把热点集中到单 worker。
Signature 若与 KV block 同 index 和生命周期，partial prefix hit、eviction 与 block reuse 才不会产生两份相互漂移的
身份状态。Per-decoder expert placement 还可以继续利用同一统计，但它属于执行布局，不应被 routing policy 暗中修改。

Prefill signature 适合给新请求选择 decoder，但不能直接替代历史 decode 的条件服务分布。另一个受限分支先聚类历史 decode 请求、把相近 cluster 分给 device group，再用条件 expert 使用量 `U[d,e]` 选择各组的 expert placement；新请求的组选择与组内布局因此是两个独立决策。全局热门 expert 不一定在每组都热门，而静态离线布局也不能证明在线均衡。cluster、模型/数据版本、group 映射与 placement epoch 必须一起校准；新增元数据、重聚类和迁移成本要计入吞吐与 tail SLO。分布漂移、冷启动或容量约束失配时，回退全局 hotness/静态 EP 与 least-load。[条件化 placement 的 exact-v1](https://arxiv.org/html/2604.23150v1)支持受测离线工作负载，不证明 prefill 信号对所有 decode 阶段都可靠。

<!-- source-family:SF-2026-ARXIV-2604-23150 -->

这条分支用较小 expert working set 换来 calibration corpus、reclustering、signature metadata、topology epoch 与
load/locality 冲突；model、domain 或 decoder 数变化都会使旧 centroid 失效。ELDR 的作者结果绑定特定 MoE、
MI300X/ROCm/vLLM、P/D 拓扑和离线 workload，不能变成普遍吞吐常数。Dense model、domain structure 弱、低负载、
worker churn 频繁或普通 queue 已满足 SLO 时，least-load routing 仍更简单可靠。

#### MoE 调度从事后搬运到预测性 Working-set Control

<!-- semantic-body-binding:SF-2026-ARXIV-2602-00509:start -->
跨请求 locality 仍然依赖已经发生的路由统计；当语义分布快速变化或 expert 无法全部驻留时，reactive hotness 天然落后一层。预测性分支把当前层 activation 作为下一层 router workload 的 proposal，在有限的 transfer-hiding window 内联合决定 expert replicas、token reassignment、copy bytes 与 compute/All-to-All overlap，再让下一层消费已提交的 placement。这里 predictor 只提出候选；planner 必须同时满足 replica slots、设备 compute、网络 ingress/egress 和可隐藏时间窗，不能把高预测概率直接当成可执行计划。

`predictor / planner / replica buffer / routing assignment / execution epoch` 因而是一组一致性状态。预测 miss 会浪费带宽并保留 straggler，transfer 超窗会反过来进入 critical path，split-phase transmission 还可能与 All-to-All 争用；planner 超时、CUDA Graph 不兼容或 buffer 不足时必须回退静态 expert placement。作者实验只覆盖其 8×Hopper/NVSwitch、Qwen3-MoE 与 GPT-OSS、BF16 及特定 SGLang/DeepEP/NVSHMEM 组合，且没有独立 Limitations 章节；稳定 workload、专家全部驻留或迁移代价更高时，静态 EP 仍更简单可靠。
<!-- semantic-body-binding:SF-2026-ARXIV-2602-00509:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2610-03203:start -->
A/F 分离还有一种不依赖预测的 lookahead：attention worker 的当前 gate/top-k 已产生，但相应 FFN 尚未执行，控制面可以提前取得这个 target 的真实 expert demand。Planner 应用 tile 而非 token count 估计 makespan，并从计算收益中扣除 `max(0, copy duration - available overlap window)`，仅净收益为正才增加副本。真实 demand 也不自动授予复制权限：mailbox/plan 必须绑定 step、layer、microbatch 与 source identity，旧计划拒绝；共享 plan buffer 要等全部 reader 取走，destination 不覆盖仍活跃的 expert weights，目标计算仍以 copy completion event 为消费边界。

这个分支把“预测是否准确”换成早到 demand、计划分发与安全 copy window 的维护成本；固定 primary、有限 replica slots 和原 top-k occurrence/组合权重仍是执行不变量。[AFORE 的两节点 16×A100、GLM-4.5-Air 对照](https://arxiv.org/html/2610.03203v1)支持该实现的收益，324 个迁移 target 未暴露 copy 只是一组样本，EP128 的 planner 回放也不是 128 GPU 端到端验证。窗口不足、metadata 失配、复制争用或净收益不正时，不安装新副本并保留静态 placement；A/F 拓扑是否值得仍由第55章的完整部署账本判断。
<!-- semantic-body-binding:SF-2026-ARXIV-2610-03203:end -->

确定专家放在哪里之后，仍要决定何时推进每个 token。专家负载接近时，同轮 All-to-All 简化了交换和批次管理；路由偏斜时，快设备也要等最慢分支。[AMoE 的层级异步分支](https://arxiv.org/html/2505.08944v1#S3)用点对点传输和每层就绪队列替代这个跨设备屏障：运行时按请求与目标层归集张量，同一请求的注意力与 KV 留在原 attention rank。被拆给多个专家的 token 仍须等齐该层所有选中专家的结果，并按原权重合并，才可继续；放开的是不同 token 之间的共同步进，不是单条序列的依赖，也不是第 21 章的路由语义。

没有屏障也不等于批次会更大。只选当前队列最长的层，可能使上一层迟到的一小批 token 落单；一味照顾最早层，又可能让持续到来的新请求压住已有工作。该原型同时看本层队列量和后续层的队列积压，在聚合批次与等待之间取舍。解码对照以预填的模拟 KV 跳过 Prefill、人工调节 Mixtral 的路由偏斜，并将对照双方的 GQA 都换成 MQA。保留原 GQA 时，两套实现在受测配置下表现接近：KV 容量受限会让专家得不到足够并发。这样的条件性取舍不证明异步机制的独立收益，也不保证端到端 SLO。负载轻、专家偏斜小，或点对点消息与重组开销吃掉收益时，同步 EP 仍是合理的选择。
<!-- source-family:SF-2025-ARXIV-2505-08944 -->

### Expert Mapping 还要吸收设备速度的时间变化

按平均负载固定 expert placement 在设备稳定时合理；频率、干扰和通信带宽变化后，同样 token count 会产生不同完成时间。runtime 应用 measured service rate 更新 expert-to-device mapping，并限制迁移频率；收益是降低 straggler，代价是测量噪声、迁移成本与控制震荡。变化慢时保留静态映射。<!-- source-family:SF-2026-ARXIV-2605-19945 --> exact-v1 §3–5 只支持作者设备与模型，§6 不证明所有 variability 都能在线补偿。

平均速度还可能掩盖负载强度的影响：名义相同的 GPU 在接近功耗上限时可出现不同耗时曲线，应在固定 kernel 与执行条件下逐卡校准 token 负载到耗时，再结合每层 expert demand 估计最慢卡完成时间，而不只均分 token。[ViBE 的受限对照](https://arxiv.org/html/2606.00735v1#S5)支持这条放置分支，但单点速度生成的 greedy 布局不保证非线性目标最优；低负载或 Decode 中，热点同卡的内存/通信争用还可能使其反退。纯量级变化不一定改变路由向量角度，因此仅有 cosine 漂移信号不足以签发 profile 仍有效，实际耗时误差与搬迁尖峰须另验；这里不采用其尚未闭合的完整在线增量 recipe。更多 EP 设备也会减少每卡专家数和放置自由度，逐卡 profile 投影不能当大规模服务实测。采样、校准、规划、迁移与回归全计费；条件失配或净收益不足时，保留原 token-balanced/static placement 与独立 SLO 压测，不改 router 语义或授普遍加速。<!-- source-family:SF-2026-ARXIV-2606-00735 -->

### MoE 并行形态从部署配置演进为运行时状态

当请求并发长期稳定时，部署阶段固定 tensor parallel 或 expert parallel 是合理的：它减少运行时重排并让容量规划可预测。约束变化在于 MoE decode 的并发会连续跨越两种并行方式的优势区间，静态选择会把阶段性通信瓶颈固化。因而调度状态需要增加并行形态、切换阈值、byte-identical expert weight/KV 的固定地址映射和 in-flight request epoch，由运行时只在 decode step 边界提交切换。论文在 8×H200、Qwen3-235B-A22B 上报告 215–434 ms 切换、2.4% memory overhead 与 RL rollout 1.16–1.25× 吞吐收益；这不证明未测模型、互联、并发轨迹或生产 tail latency 下仍安全。切换成本、地址一致性和抖动是新增 failure mode；证据不足或状态校验失败时继续使用静态 TP/EP，旧路径与动态路径按稳定性区间共存。

如果变化来自同机请求从 Prefill 转入 Decode，而不是 Decode 并发变化，调度器还可以让两阶段共用 Attention 布局、保留 KV 所在分片，只重新挑选专家布局。[HAP 的有限对照](https://arxiv.org/html/2508.19373v1#S3)分别估算 Attention、Expert 与 collective 的时延，再在显存约束内联合选择，而不是让两段各自选算时最短的布局。专家重新分片的通信，或从 CPU 上传备份再反量化的时间，都要计入切换；低比特备份反量化为 BF16 也不继承前一方案的逐字节一致保证。求解的最优只是代价模型下的最优，仍须在相同输入输出分布上验证净时延和质量。短输入、长输出且换布局不能收回成本时，静态 TP 仍合理；这条分支不拆物理资源池，也不代替第 55 章的跨池 KV 交接。

<!-- source-family:SF-2025-ARXIV-2508-19373 -->

#### MoE Failure Recovery 必须拥有 Request 与 Expert Generation

整组 replica 失败后统一重启，在故障少、模型小且恢复窗口宽时最清楚；disaggregated MoE 中，attention state、expert weights、block table、communicator 与 captured graph 分属不同生命周期，部分恢复若没有共同 generation 会把旧请求送入新 collective 或让新 worker 读取损坏 expert。recovery coordinator 应先冻结受影响 request frontier，确认 failure scope 与 weight integrity，再恢复 sequence/block-table state、重建 communicator/graph，最后以新的 execution epoch 重新接纳请求。detector 只报告故障，cache/expert owners 回报状态，scheduler 才提交 role switch 或 replay。

局部恢复可以缩短停机，却增加 false detection、状态复制、role-switch capacity、通信重建和重复 token/side effect 风险；允许缺失 expert 继续服务还会把 availability trade-off 变成质量变化。state receipt 不完整、请求带不可重放副作用或恢复超过 SLO 时，应失败终止、切换完整健康副本或上游重试，而不能从某个局部 checkpoint 猜测全局一致性。

<!-- SF-2026-ARXIV-2602-21140 -->

#### 不规则 TP 恢复还要重新平衡 Head 与 KV

整组重启或降到受支持的较小 TP 组，在故障少、恢复时间宽时简单可验；但少一张卡后继续用剩余设备，会遇到 attention head 数不能整除参与数的问题。按层轮转 head 与 KV 的放置可以平摊跨层显存，却不能消除单层 collective 等待较重 rank 的停顿。一条受限恢复分支把能均分的 heads 留作 TP，将余下 heads 复制到各卡、以不同请求分担其计算；再按待处理 token 负载路由并构造分块 Prefill batch，而不是由请求数相同推导工作量相等。<!-- source-family:SF-2025-ARXIV-2511-14116 -->

[FailSafe 的必要方法与对照](https://arxiv.org/html/2511.14116v1#S3)还把正常路径的 host KV 备份与故障时的必需权重重载分开：重用存活状态，只补丢失分片，并利用相连 FFN 中间维的一致重排减少重复搬运，而不是假设任意矩阵可交换。备份完成性、请求 frontier、映射与通信组仍须独立确认；异步复制本身不证明任意故障都能精确续写。复制 head、host 容量、常态 PCIe 流量、路由和重建全部计费；单机 H100 的固定失效卡数对照、一台机器模拟多节点的 trace 与恢复子过程计时，不能拼成真实跨节点故障或生产 SLO 保证。TP5 的 Prefill 可没有改善，内存平衡也不必改善计算受限阶段；容量不足、备份不完整或互联/NUMA失配时，保留健康完整副本、受支持的较小 TP/EP 配置与冷重算退路。

推理进程退出时，仍健康的设备可能保有可恢复的权重和 KV。AnchorTP 把这份设备内存交给独立 daemon 管理，新进程通过带版本的 IPC 句柄取得仍有效的区域。目标 TP 布局按连续区间与存活分片求交，能在原卡读取的继续本地使用，其余从可达的 peer 复制，缺失范围才从可靠来源重载。确定逻辑方案之后才按拓扑分配目标空间和安排实际搬运。在已知存活区间、固定目标布局及逐字节重载贵于 peer 复制的前提下，这个方案减少的是重载字节。恢复前还须验请求前沿、KV 分组和新通信组。保留内存、重新分配和溢出时淘汰缓存都有代价；如果 daemon 或设备已失效、版本或 KV 快照无法确认，应改用有效备份、健康副本或重新计算。[AnchorTP v1 §§III–V 及限域](https://arxiv.org/html/2511.11617v1#S3) <!-- source-family:SF-2025-ARXIV-2511-11617 -->

#### Request、Engine 与 Expert 决策需要共享一份调度状态

先用 request queue 选择 engine、再由 engine 排序 request、最后独立放置 expert，在各层负载近似独立时便于模块化。但均分请求不保证均分专家通信：同样繁忙的两个 engine 若把不同数量的 token 送往同一组 expert，热点仍会在下一层汇合。[Gimbal v1 §3–5](https://arxiv.org/html/2606.15177v1#S3) 因此把请求/KV 压力与后端专家压力都给 engine 选择器；另一方面，专家放置按层记录从各 DP source 发往各 expert 的流量，同时考虑专家负载、跨设备成本和权重迁移。两层交换依据，不意味着一次调度会原子地提交两层状态，也不改变模型的专家选择。

联合观测能避免把压力从队列转到互联，却引入遥测时效、统计维度和迁移开销。更新放置还须核对实际生效的版本；统计陈旧、专家全部驻留或重配置不划算时，保留固定布局和可独立验证的请求调度。<!-- source-family:SF-2026-ARXIV-2606-15177 -->

### Expert就绪状态可以驱动层内请求调度

Expert offload的cache越大，剩下未驻留的需求未必越容易预测：已经缓存的往往是易预测专家，再为固定coverage猜剩余集合，precision反而可能下降。少量并发独立请求提供另一条路径：某请求选中expert已就绪就执行该层及下一层常驻attention/router，暴露真实下一层missing需求；GPU计算其他ready请求时再取这些已确认expert，而不靠预测修改路由。长prefill或大batch几乎需要全部expert时，层级streaming仍可能更合理。

Runahead拆批会重复读取共享权重，不能只最大化overlap。启用还要求cache无需依赖请求间恰好共享expert，就能同时容纳每个并发请求选中的experts，避免相互pin住而无槽fetch的deadlock。[Bevy的受限策略](https://arxiv.org/html/2611.04794v1#S4)优先最低层ready工作，将该层当前ready请求合批，fetch也先照顾较落后层、只在同层按remaining misses打破平局，并以pending-fetch共享与引用pin保护尚未消费的expert；它仍有token-step共同起止，不是无barrier异步生成。统一内存SSD平台/Q4模型测量不授离散GPU-hostoffload或生产P95；warmup、SSD慢步剔除和调度/缓存全部费用都要显式保留。容量、pin或公平性不符时，保整batch按需读取与原层级方案，不由cachehit或GPU忙碌率签token完成与SLO。
<!-- source-family:SF-2026-ARXIV-2611-04794 -->

若目标是离线清空一批请求，而 attention 的 KV 与中间态使整模型 batch 放不大，可先用较小 attention 微批产生路由后的状态，再把多个微批的同层 expert 工作汇合，顺序执行专家并为下一份权重预留搬运窗口。[受限单 GPU 对照](https://arxiv.org/html/2503.09716v1#S4)改变的是积累和搬运粒度，不改专家路由。把 KV 留在 host 能换来更大的积累空间，却增加主存驻留、双向链路和等待；CPU 分担 attention 仅在减少的 KV 搬运能缩短计入 CPU 计算、缓冲和链路竞争的完整关键路径时有利，所测 DeepSeek-V2 路径就未启用它。分别验 attention 和 expert 的实际批宽、峰值驻留、加载与整批清空时间；低负载、显存足够或面向流式延迟时，仍保原请求批处理、常驻 KV 或按就绪取权重。离线吞吐不代线上排队和尾部验收。 <!-- source-family:SF-2025-ARXIV-2503-09716 -->

### Ready Set 可以跨层，也可以下沉到 Device

单层 expert imbalance 不一定需要迁移参数。若相邻层存在可执行的 ready window，调度器可以交错不同层的 expert work，用负载互补填平空闲；代价是 deferred state、依赖跟踪和更复杂的错误恢复。依赖窗小或 layer load 同向偏斜时，传统逐层执行更可靠。

<!-- source-family: arxiv:2608.07964v1; daily-trace: papers/2026/08/11/README.md; semantic-body-binding: cross-layer-expert-ready-set -->

把 Agent control decision 放到 GPU 也需要两道 gate：当前是否有足够 deadline-feasible ready cohort，以及 decision state 是否真的常驻 device。若 host 仍参与关键决策，固定 device graph 只会增加往返和同步。控制面下沉应按端到端 deadline、cohort size 与 state residency 验收，而不是按单 kernel latency。

### Reasoning Stage 可以成为 MoE Residency Hint

长 CoT 内的 expert popularity 可能在局部阶段保持稳定。调度器可以检测 stage boundary，在阶段内联合 expert cache、token repacking 与 CPU fallback，减少每 token 独立换入造成的抖动。它把 token-local LRU 演进为短期 residency plan，但 stage detector 只提供 hint，不能改变 routing correctness。

阶段不稳定、response 很短或 host link 已拥塞时，检测和 repacking 会得不偿失，应回退普通 LRU 或静态 placement。任何吞吐收益都必须绑定模型、GPU memory、CPU 执行和 detector overhead。

### Expert Residency Controller 只能优化 Placement，不能重写 Router

Expert 全驻留时，scheduler 只需分配请求；模型大到单节点容量不足后，按需 materialization 可把冷 Expert 放到较慢层级，online predictor 再根据后续 demand 主动搬运 hot weights。Router 仍拥有逻辑 Expert choice，residency controller 只根据预测、容量、拓扑与 transfer deadline 决定是否可低成本满足；miss、抖动或带宽拥塞时应回退 remote execution、较小 batch 或保守常驻集合。

Learned policy 可以改善 demand prediction，却不能独自承诺 SLO。独立 verified guard 应维护最小 queue/latency/capacity floor，在 proposal 越界时接管 admission 或回退静态策略。这样用保守拒绝、双重控制和验证成本换取 failure containment；workload 稳定、全部 Expert 可驻留或 guard 假设不成立时，静态 placement 仍更合适。

<!-- source-family:SF-2026-ARXIV-2607-08782 -->
<!-- source-family:SF-2026-ARXIV-2607-09686 -->
<!-- source-family:SF-2026-ARXIV-2607-09992 -->

## 复合任务：从调用就绪到整条 Workflow 完成

前面的请求可以独立衡量完成时间；复合任务则会在模型调用之间等待检索、工具、其他模态或并行分支。此时单次 TTFT 改善不一定缩短终局：提前运行非关键节点，还可能占住下游急需的状态。因此必须增加 workflow dependency、critical path、工具状态和跨调用驻留，但不把应用语义调度与 engine 的 token 调度合并成一层。

这里有三个不同的门：依赖满足只使节点 eligible，外层 release 决定何时向 engine 承诺工作，实际完成才允许下游消费和资源回收。预测后续调用可以提前准备容量，却不能让未发生的 branch、未完成的工具或未确认的 KV 变成事实。下面先建立 stage/readiness 合同，再看 program、conversation 与跨 workflow 复用怎样扩展它。

### 异质 DAG 需要 Readiness、Residency 与 Deadline 共享一条控制链

单模型 request queue 假设请求进入后沿相似路径推进，Continuous Batching 只需在 token iteration 间选择谁获得执行机会。实时多模态生成把输入流、编码、生成和输出 chunk 连接成异质 pipeline 后，同一请求的不同 stage 会以不同 cadence 就绪；只优化单个 kernel 或只看队列长度，会让上游占满中间状态而下游错过 deadline。Scheduler 因而需要同时持有 stage readiness、chunk frontier、deadline、memory lease 与 backpressure，并在阶段准入时决定 batch composition：

```text
stream / request identity
→ stage and chunk readiness
→ deadline- and memory-aware admission
→ stage-local batching and execution
→ downstream publication or backpressure
```

这提升异质阶段之间的利用率，却增加取消、partial result、队列传播和中间状态失效；离线、同质且无严格 deadline 的生成仍适合静态流水线。`arXiv:2603.05800v1` 只在 §4.7 Implementation、§5 Evaluation 与 §7 Conclusions 所披露的模型、设备和请求分布上支持这条机制，不证明跨集群、多租户或生产 SLO。<!-- source-family:SF-2026-ARXIV-2603-05800 -->

即使当前批已就绪，下一段计算和连接它的传输也可能没有同一个可用窗口。候选设备有多条路径时，[受限的流水调度](https://arxiv.org/html/2507.18748v1)先寻找发送端上行和接收端下行同时可用的传输区间，再检查传输之后下游 GPU 有无可用区间；批确定后，先预留同一路径上的这些区间再发出，队列未凑满时只等到最后可行时点，连单个请求也无法赶上期限时丢弃最旧请求；不把各池分别可用当成整条链可接纳。profile、组合选择、等待和预留占空都计费；负载或链路变化后仍须重估，不能由特定图像网络对照批准长生成或硬 deadline。剩余容量不可验证时，保固定路径、保守预留与背压。
<!-- source-family:SF-2025-ARXIV-2507-18748 -->

当一个阶段发射后不能抢占时，只看已经排队请求的 deadline 仍可能过早开工。可在保护已就绪的紧截止请求之外，按响应预算对近期到达分组，估计下一批可能更早到期的工作，并在发射候选阶段前检查其是否仍有裕量。当前执行进度与校准的并发干扰用于估计剩余时间，不等于已经观测到未来到达；每发射一段就更新保护与运行状态，不能让多个候选重复消费同一裕量。[XInfer 的限定对照](https://arxiv.org/html/2611.14969v1)依赖阶段驻留、固定模型与受限机器人请求回放，延迟尾部和 goodput 在负载混合变化时并不总同向。预测失配时保留保守准入、资源隔离与控制侧降级，不把预测可行当成硬实时或物理安全保证。<!-- source-family:SF-2026-ARXIV-2611-14969 -->

Stage能执行之前，还可能先串行支付加载库、host weights、GPU weights与dummy-kernel warmup，不能把它们合成一个免费的Ready位。[GearUp的受限分支](https://arxiv.org/html/2610.38196v1#S4)由profile估计latest start time，再减去各加载阶段费用安排预启动；预测低估仍会延长critical path，把负启动点截为零也不使原计划变可行。Reuse按image/modelconfig选择，只提供兼容提名，不证明任意数据/tenant状态可共享；timeout retention目标是费用surrogate，非真实idle内存积分最优。两DAG、319根请求/一条300分钟trace与500ms batchwindow只支持该staged-readiness/load路径，不是LLM/KV或TTFT/TPOT SLO，去slack的总allocation未必更差、更多worker的tail也可退。Profile、预载驻留、全部timeout/重用与端到端回归均付费，memory图排idle时须与integrated allocation分账；加载预测、兼容或净费用失配时保按需加载、固定keepalive与保守stage admission，不用提前load替平台route eligibility或硬deadline签字。<!-- source-family:SF-2026-ARXIV-2610-38196 -->

同一多模态请求内部，stage就绪还须保留输入序列的前后关系。等全部图像编码后再Prefill最易维护依赖，却会让早已可用的文本前缀和前面图像等待后续编码；可以按请求维护embedding原位置与就绪状态，只把自身已就绪、且所有前序token已处理或同样可调度的连续前缀送入chunked Prefill，不能让后置文本越过未编码的图像。Encoder仍按不可拆分的模态item组批，多个请求的可调度前缀再共同消费token budget：前者决定编码效率与重叠窗口，后者决定Prefill组批，二者不是同一个粒度。已交Prefill的中间embedding可缩短驻留，但异步消费完成与释放仍须由runtime确认；更小编码批可能降低设备效率，额外encoder、传输、tracker与排队也必须计费。[受限v1证据](https://arxiv.org/html/2509.24381v1#S3)的伪码未闭合item/token阈值与部分调度细节，固定单输出token的平均TTFT对照也不证明完整Decode、严格等价或硬SLO；依赖、净收益或质量不合时，保留整批编码后Prefill、既有chunked路径或共驻部署。

<!-- source-family:SF-2025-ARXIV-2509-24381 -->

#### 迭代生成与流式会话需要显式 Progress State

异质生成 DAG 还可以拆开“允许启动”与“允许消费某个输入”。等待所有上游张量后才启动节点最容易检查依赖，却会把模型载入、独立前序工作与 ControlNet 等并行分支串行化；deferred-input 分支只在非延迟输入就绪后启动，把实际消费延迟张量的读点作为等待边界。Runtime 仍须确保 producer 已发布、张量可见且消费者读取的是同一 request 的状态，不能把提前启动当作忽略依赖。模型调用成为独立节点后，scheduler 可按 model identity 跨 workflow 组批，再共同比较模型驻留、数据取回和推理成本；这不同于将整个 pipeline 当成只能独占加载的一个服务实例。<!-- source-family:SF-2026-ARXIV-2604-08123 -->

细化节点扩大共享与重叠空间，也引入中间张量存储、跨设备传输、ready-set 状态和重执行成本；deadline admission 依赖剩余关键路径与队列估计，拒绝新请求仍须计入所有到达请求的服务合同，不能只评价已接纳项。作者的受限扩散工作流实验说明这种粒度可以有用，却未证明生产 SLO、完整故障恢复或任意模型都获益。独立前序很少、张量传输主导或恢复语义难以验证时，完整 pipeline 与静态分配仍合理；若同时启用近似缓存或延迟加载 LoRA、从而改变早期 denoising 计算，还须单独验收输出质量，不能沿用纯调度重排的等价性假设。

自回归 token scheduler 假设每轮 work 的语义相近；Diffusion Transformer、流式视频生成和边缘协同推理却携带 denoising step、partial latent、playout slack 与 per-chunk fidelity。若仍只按 request 或 token 排队，局部 batch 可能让一个 chunk 及时完成，却使后续播放断流，或让 relay/re-homing 的状态迁移吞掉剩余 slack。Scheduler 因而要把 `request phase / iteration step / chunk frontier / partial-state residency / deadline slack / quality floor` 编成同一 progress identity，再联合选择 batch、sequence parallelism、relay placement、preemption 与降级；模型 runtime 仍拥有 denoising/生成语义，发布面拥有最终质量 Gate。

连续视频还可把短chunk长度与同时在途的stream batch一起选择，再把去噪level与DiT层分块交给多设备流水，而不让每张卡等待整段clip完成。[一条受限交互流水分支](https://arxiv.org/html/2511.07399v1#S4)按stage测时调块并重叠compute/P2P，因果VAE保每层卷积state作短块编解码；这以额外buffer、通信和版本状态换稳态节拍，VAE首末不均仍可限制全链收益。首帧fill/收集等待、稳定出帧率和每帧age/deadline须分账：处理率匹配输入、不消费未来帧，不证明旧帧未排队超时；memory-bound近似和稀疏硬件峰值也不认证dense运行的精确roofline。进度须绑定chunk/帧、denoiselevel/层、latent与VAE/KV状态、prompt和位置版本；刷新sink或重置RoPE改变条件坐标，不能从boundedcache继承无限历史或质量保证。不同分辨率、步数、模型与互联的FPS/TTFF不可拼成一个操作点，motion/noise与warp/CLIP代理亦不是真实运动或等质证明，可选质量微调另计。全部buffer/VAE、各步与分块/通信、cache/refresh/profile和可选训练及逐帧质量/超载回归都付费；动态重分块的在途切换协议未闭时，不补生产调度recipe。链路、状态、画质或deadline失配时，保静态分块、较小batch/短片与显式有界队列/defer，不由一次低TTFF、高稳态FPS或局部多卡倍率批准严格全帧SLO、混卡普适与无限稳定。<!-- source-family:SF-2025-ARXIV-2511-07399 -->

混分辨率图像请求还可把“给单个请求多少GPU”与“这一轮服务谁”分成两步：先按模型、分辨率与拓扑的每步profile，生成满足剩余期限且少耗GPU时间的并行度候选，再把每请求的候选作为一组，在固定时长round内联合packing。固定SP在同质负载或重配昂贵时仍简单可靠；这种细化则用round长度换取响应速度与调度开销。[受限DiT首版](https://arxiv.org/html/2510.01565v1#S4)用最快SP的剩余时长下界判断请求下一轮是否“已经必然迟到”，但未被排除只表示仍可能可行，不保证未来争用下取得最快配置或最终按时完成，也不授全局最优。常用通信组以外的首次warmup、buffer驻留、latent搬移与顺序VAE decode都应回到完整费用；原实现将latent传输排除deadline计费，不能沿用为任意拓扑下的免费假设。FLUX/H100与SD3/A40的有限负载对照中，小图固定SP可略胜，过细或过粗粒度也会退步；应按实际全部请求、质量与deadline结果验收，profile失配或转换费用吃掉slack时保留固定SP、较粗round与保守队列。

<!-- source-family:SF-2025-ARXIV-2510-01565 -->

当图像与视频扩散请求共置于同一 GPU 池，问题进一步从“单类请求如何抢占”变成两类 deadline 的联合分配：FCFS 会让长视频堵住短图像，永远优先图像又会饿死视频。若两套权重可驻留且每步状态可保存，调度器可在 denoising-step 边界保存视频的 latent、prompt 条件和 step index，暂停或恢复视频；同时在图像侧按截止时间组批，并在视频侧按剩余 slack 调整 sequence-parallel degree。Step-level pause 只提供可修订状态，并不保证被暂停的视频仍赶得上 deadline；某些负载里图像成功率提高的同时，视频尾延迟会恶化。因此 admission 要同时对账两类请求的 deadline attainment、state residency 与恢复成本，不能只报总体吞吐。该分支目前只由作者在单机 8×RTX PRO 6000、SD3.5 Medium/Wan2.2 T2V 及合成 100-request trace 下验证，不证明生产 tail-SLO；负载稳定或状态恢复不可靠时，固定池/静态 reservation 仍更可预测。<!-- source-family:SF-2026-ARXIV-2604-04335 -->

显式 progress state 提高跨 stage 利用率并允许受控降级，却增加 partial-state 迁移、controller lag、低保真传播、跨 chunk 一致性和取消恢复成本。离线生成、step 数稳定、单设备足够或 state handoff 无法验证时，静态 reservation、固定 parallelism 与本地完整执行仍更可靠。`arXiv:2606.13501v1`、`2606.15319v1`、`2606.17378v1` 与 `2606.19271v1` 只支持各自披露的 DiT、流式视频、edge relay、GPU topology 和评估合同，不提供跨模型、跨硬件或生产 tail-SLO 的统一最优策略。

<!-- source-family:SF-2026-ARXIV-2606-13501 -->
<!-- source-family:SF-2026-ARXIV-2606-15319 -->
<!-- source-family:SF-2026-ARXIV-2606-17378 -->
<!-- source-family:SF-2026-ARXIV-2606-19271 -->

即使所有请求共享同一 MLLM，输入模态也会让 Prefill 前的 preprocessing、encoding 时间和显存需求相差数个数量级。FCFS 在纯文本服务时间相近时公平且简单；视频等重请求进入同一队列后却会同时占住 compute、encoder state 和 KV capacity，形成 head-of-line blocking。但资源等级不能由模态标签代替：长文本可能比短视频更重，同一图像在不同 encoder 与语言 backbone 上的费用也不同。一条单节点分支为 model–modality 建立隔离 profile，以预计 prefill latency 与 KV footprint 联合形成 resource classes，分类器、预处理与 engine 版本共同决定这一调度接口。<!-- source-family:SF-2026-ARXIV-2603-26498 -->

各资源队列内部保持 FCFS，再以动态优先级让轻量交互请求越过重请求；等待时间进入有上界的 aging 项，却不构成任意过载下重请求不可饥饿的证明。Class 只是一种 scheduling hint，不得改变 modality pipeline 或 request correctness；profile drift、误分类、aging 参数与多队列 starvation 都必须可观测。它用交互 TTFT 换取顺序语义和大请求尾延迟，离线吞吐、单一模态或严格 arrival-order 场景仍适合 FCFS/chunked prefill。<!-- source-family:SF-2026-ARXIV-2603-26498 -->

[RPS-Serve 的 vLLM 0.8.4、单 A100 对照](https://arxiv.org/html/2603.26498v1)中，直接按模态分级会误伤部分大请求；按资源分级能改善所测混合流的轻请求响应，却仍让较重请求承担延迟，在小 KV 预算下尤其明显。其 SLO 按无竞争 E2E 时间的倍数定义，不是固定生产期限；§3.1–3.7 的设计与 §4.1–4.4 的有限 request mix、memory pressure 不证明任意模态比例或生产负载同样改善。隔离 profiling、模型校准、重排/抢占与全部完成请求都计费；分布漂移、重请求公平性或总 goodput 不合格时，保留统一队列、保守 admission/EDF、rate limit 或物理隔离，不由轻请求 TTFT 批准全人口服务保证。<!-- source-family:SF-2026-ARXIV-2603-26498 -->

若应用明确允许省略某些模态，并为任务设定最低质量要求，调度器才可把通过该任务验证的模态组合作为不同执行计划，而不只是调整原请求的顺序。[MOSEL v1 的有限对照](https://arxiv.org/html/2310.18481v1#S4)按模型、输入组合和批量估计准确率与耗时；后续任务面临超时时，可以为队列中尚未执行的前序任务选择更快的合格计划，不能据此从在途请求静默移除输入。这和[第23章](../part-03-multimodal-world-models/23-multimodal-representation.md)按问题判断需读何种证据不同：这里只在应用允许的候选内分配队列时间。验证集准确率不保证逐请求质量；验收时以全部到达请求统计准时完成、拒绝和丢弃，另以有输出的请求统计准确率。任务、模型、模态或负载变化时要复测，低并发也不能假定优化耗时可被重叠。没有授权、质量证据不足或估计失配时，保留完整输入，改用显式 admission、保守排队或资源隔离。<!-- source-family:SF-2023-ARXIV-2310-18481 -->

MoE 进一步让 stage 内的权重也具有稀疏生命周期。所有 experts 常驻 GPU 在热度稳定、冷启动昂贵时最直接；长尾 experts 大量闲置后，可以把 expert 映射为弹性实例，让 dense shared path 保持常驻，而 scheduler 根据 router heat、instance readiness、weight movement 与 cold-start budget 决定稀疏路径放置。Router 仍拥有 token→expert 语义，elastic controller 只拥有实例生命周期和 placement；回收降低 idle cost，却把冷启动和跨节点传输带入 token critical path。高且稳定的 expert 利用率、网络较弱或 tail SLO 严格时，常驻 expert 仍更可靠。`arXiv:2603.06350v1` 的边界仅为 §3.2 Architecture and Workflow、§6 Evaluation 与 §8 Conclusion 所披露的 serverless workload。<!-- source-family:SF-2026-ARXIV-2603-06350 -->

条件计算还会改变后续stage的实际到达率，而不只是某个expert的权重热度：顺序early-exit模型应先按给定质量阈值测每阶段的条件退出人口，再比较全VM、全FaaS与浅层VM/深层FaaS的切点，把剩余流量、跨边界activation与冷启动一起计价。[SERFLOW的受限分支](https://arxiv.org/html/2510.27182v1#S3)再用平滑负载规划常驻容量、以FaaS承接超额请求；稳定流量不等于各深度都稳定，预测的条件人口变化后旧配置也可能失效。原文条件exit递推与费用式的累计口径未闭，不照录统一最优recipe；早退置信分也不自动是目标质量证书。离线profile、常驻idle、所有调用/冷启动、压缩/传输和独立质量/流量回归均付费，有限CPU分类批均值不能换成LLM/MoE实现、GPU收益或线上tail SLO。质量门槛、退出分布或扩容时效失配时，重新测配置、保全深度或固定容量与保守admission，不由较低估算费用批准任意stage放置和服务保证。
<!-- source-family:SF-2025-ARXIV-2510-27182 -->

当一个请求展开成固定的 compound-inference task graph，逐模型独立部署会把端到端 latency、accuracy 与 GPU cost 的联合约束拆散。JigsawServe 先注册 graph、各 task 的 model variants 与 SLO，profiler 保存 variant × batch × MIG/MPS segment 的测量表，MILP controller 再选择 variant、replica 和 GPU spatial partition，并在 workload 变化时触发重配置；frontend 与 workers 只在该配置内路由和执行。它把局部资源选择对齐到端到端目标，却引入 profile 成本、求解与重配置开销；图简单、variant 单一或负载稳定时，固定部署仍更可控。`arXiv:2603.08797v1` 的机制定位是 §3.1–§3.3，§4–§5 只证明所测 compound workloads 和 GPU 配置，不支持 runtime dependency frontier、中间 artifact residency 或任意动态 Agent graph。<!-- source-family:SF-2026-ARXIV-2603-08797 -->

资源计划中的质量约束也不能直接由各阶段的准确率相乘得到：上游 variant 改变了下游实际收到的输入分布。若阶段有可测的中间质量信号，可以按相邻 variant pair 记录“输入质量分桶 → 输出质量分布”的条件转移，用它估计候选计划的端到端质量并排序。减少逐计划实测的代价是分桶和状态充分性假设：同一桶可能混合不同错误，跨段入口需重新标定，循环复用转移矩阵还可能丢失历史依赖。因此预测只帮助搜索，选中的计划仍需端到端验证；小配置空间或缺少可靠中间信号时，直接测量完整计划更简单。质量预测也不补齐网络、排队、逐卡 placement 等资源模型中省略的约束。
<!-- source-family:SF-2026-ARXIV-2609-04513 -->

Agent 请求从外部工具返回后会产生 resume prefill；若把它与 cold prefill、decode 放进同一无反馈队列，长上下文恢复可能破坏交互请求的 TPOT。AgentServe 因而显式区分 cold prefill、resume prefill 与 decode，并由 feedback scheduler 根据观测 TPOT 调整 resume-prefill token budget 和保留给 decode 的 SM 数；CUDA Green Contexts 用于两类 kernel 的 SM 资源分区，不保证带宽隔离、并发执行或 forward progress。它以 feedback oscillation、SM fragmentation 和单机调参成本换取恢复阶段的 tail control；prefill 很短或 GPU 不拥塞时，普通调度仍更简单。`arXiv:2603.10342v1` 的机制只由 §III-A–§III-C 支持，完整评测边界是 §IV 的单 consumer-GPU testbed，不证明多 GPU 或生产隔离。工具状态、action 与外部副作用仍由 Ch81 Workflow 管理，不能从该来源推导 checkpoint/resume 语义。<!-- source-family:SF-2026-ARXIV-2603-10342 -->

Any-to-any 多模态模型把上述问题扩展为跨模型的分布式数据流，但不能把所有决定都笼统交给一个 scheduler。Cornserve 中 Gateway、Resource Manager 与 Task Managers 管理 graph deployment 和 replicas，Task Dispatcher 只拥有 invocation routing；每个 GPU 的 Sidecar 管理 intermediate-tensor transfer/completion，Task Executors 才拥有执行与 batching。分层可以减少异质资源失配，却扩大 backpressure、transfer failure 和中间数据生命周期。其 record-and-replay 优化还要求同一请求的 composite task path 可确定；data-dependent control flow 必须留在 application 层，用真实结果决定下一步。`arXiv:2603.12118v1` 仅由 §2.1–§2.2 支持该控制面/数据面分工，§3 只覆盖所测模型与集群；纯文本、固定 modality 或动态分支占主导时，独立 engine 或 application orchestration 仍可能更合适。<!-- source-family:SF-2026-ARXIV-2603-12118 -->

执行计划的 attribution 会影响调度判断，但诊断本身不拥有 admission 或 placement；TaxBreak 的 canonical mechanism 因此归 Ch49 的 execution stack，而本章只消费其 profile 结果。

最后，异构资源不应因为“空闲”就自动进入容量池。CPU Attention 可以在 GPU request 间隙 piggyback，前提是 online controller 同时执行 admission、核算 SLO slack 和资源占用，并通过 task queue 与 residual correction 保持 CPU/GPU 分支的输出一致性。它以状态同步、预测误差和 tail-risk 换取混合负载下的有效容量；同质负载、GPU 未饱和、NUMA/transfer 不可预测或 deadline 很紧时，单 GPU 路径仍更可控。`arXiv:2603.12831v1` 的 §3.3.2–§3.3.6 支持 online scheduling/admission，§4 支持 queue 与 residual correctness，§5 只证明其 A100/CPU testbed；§6 之外不能外推到其他 topology、model 或生产 SLO。<!-- source-family:SF-2026-ARXIV-2603-12831 -->

### Relational Query Plan 把 KV Residency 变成 Pipeline State

独立请求的 LLM Serving 只需在 request/token 层 admission、batch 和维护 KV lifetime；上层应用若串行执行多个
semantic operators，最简单的旧方案是把每个 operator 当作独立请求，阶段完成就释放状态。它隔离清楚，却会重复
Prefill、丢失跨 operator reuse，也无法利用 query-plan 中的依赖和选择率。关系式 semantic query 把执行对象改成
有状态 operator DAG：

```text
relational query plan + operator dependencies
→ token-bound memory / selectivity estimate
→ operator-granular admission
→ engine-local request scheduling and batching
→ cross-operator KV pin / release
→ downstream readiness, fallback or deadlock recovery
```

这里必须分开两个 scheduler。Pipeline runtime 拥有 operator readiness、query-plan dependency、admission 与跨阶段
KV residency；LLM engine 继续拥有已准入 requests 的 token iteration、batch 和 kernel execution。若外层强行规定每个
token 顺序，会破坏 engine locality；若内层忽略 operator dependency，又可能让上游占满 KV、下游永远无法 admission。
Memory estimate 因而需要上/下界和 reserve，pinning 要有 owner、lease 与 release condition，循环等待时还要能够
降级为物化中间结果、重新 Prefill 或串行执行。

收益来自减少跨 operator 重复计算并按 pipeline critical path 分配容量；代价是 query-plan state、token estimation
误差、长期 pinned KV、deadlock、head-of-line blocking 和 workload-specific heuristics。作者证据绑定披露的
Llama-3.3-70B、vLLM 与 Lotus/Palimpzest workload，不证明任意 semantic UDF、模型、硬件或生产 tail-SLO。
Operators 独立、pipeline 很短、reuse 很低或故障隔离优先时，普通 request scheduling 仍更合理。

流式数据处理包住 inference engine 时，这条分界还要进入外层扩缩容信号：engine 的buffered/running请求数或预分配KV利用率，不等可持续completion capacity。可用已完成请求、in-flight concurrency与时间窗估计worker处理能力，再与active/dispatchable keys及backlog共同校准，而不是因短暂饥饿就推断GPU永久变慢。按prefix分组又会减少可并行keys：单key若受exactly-once状态语义约束，新增worker不能自动拆它；只有应用允许的sharding/merge才能以少一些cache locality换并行。CPU前处理与GPU池可独立扩缩，但read-step memory threshold与各池上限必须共同限制下游积压。<!-- source-family:SF-2026-ARXIV-2610-22731 -->

[Accelerated Dataflow 的受限对照](https://arxiv.org/html/2610.22731v1)以30分钟completion/concurrency窗口而非单个utilization支撑这种反馈接口，仍依赖key分布可分散；该窗口和backlog multiplier不是任意traffic的稳定性定理。Qwen2.5-7B-AWQ/vLLM prefix分组在低负载增加latency，图中BigQuery输出与Little估计也不等直接测得tail；CPU/GPU拆池省51.1%GPU-hours的试验反而有更高tail，纯GPU的另一组结果不能替它抵消。Flink对照同时改变prefix/政策和可调downscale参数，不构成框架固有排名。分组/IPC、采样、排空重平衡、startup/stockout与重试全付费；CPU很轻、key不可分或反馈失准时保留同worker执行、固定容量与保守dispatch，不由较省GPU批准exactly-once外部副作用或生产SLO。<!-- source-family:SF-2026-ARXIV-2610-22731 -->

### Semantic Predicate 的 Token Cost 应成为 Query-planner State

含 LLM semantic filter 的 relational plan 不能只按传统 selectivity 估算：谓词顺序既改变进入后续 LLM operator 的
rows，也改变 token 花费。执行器可以在线学习 selectivity，并在每一行保持精确 predicate ordering，从而把
`expected surviving rows × expected token cost` 作为可更新的 planner state；模型调用仍只是 operator，不能接管
query correctness。该分支以额外 profiling、在线估计与重规划换 token 成本，分布漂移会使 estimate 失效。
在谓词便宜、数据稳定或 LLM filter 很少时，静态 optimizer 仍更可复算。作者三类真实与三类 synthetic workload
报告的 `3x～19x` token-cost overhead 只说明错误顺序可能昂贵，不是通用硬件、latency 或 SLO 结论。

### Barrier-synchronized Worker 不能只按 Request Count 均衡

Round-robin、FCFS 或 least-queue 在请求可迁移、service time 相近或 worker 独立前进时便宜而合理。PD 后的
Decode request 往往携带 sticky KV；若多个 workers 还在每步 barrier 汇合，iteration time 接近最重 worker
的 active work。此时 request 数相等，不代表 resident KV、attention length 或 token work 相等，早期
placement error 会在整个 lifespan 中反复制造 idle。

更强的 routing state 是当前 resident-work contribution，并可在短 lookahead 内考虑即将完成的 requests：

```text
free slot / arrival event
→ snapshot per-worker resident work and capacity
→ choose waiting requests to minimize predicted barrier max-load
→ bind request and KV to worker
→ update with actual progress / completion
```

短 horizon 可预见 capacity release，长 horizon 却更依赖未知 output、future arrivals 与尚未做出的决策。
这个原则与 KV-locality routing 是叠加关系：前者减少 barrier idle，后者减少 transfer/recompute，必须进入同一
SLO objective。它新增 centralized waiting、snapshot freshness、optimization latency、TTFT waiting、tenant
fairness 和 control-plane failure。低负载、无 barrier、迁移便宜或负载均匀时 FCFS/RR 仍更简单。

现有理论只在 sticky、non-preemptive、overloaded、特定 workload drift 和足够 waiting-pool diversity 等
假设下证明 imbalance 性质；公开 serving 结果主要来自 simulator，能源也由 power model 推导。因此正文只
吸收“barrier 下按 resident work 而非 cardinality 决策”的机制，不把论文的 throughput/energy 数字写成
production 结论。部署前还必须验证近似 solver 能否在 routing deadline 内完成。

这个目标可进一步收窄成可在线求值的 admission 分数：令同一 barrier 域的 worker 数为 G，当前域内最大 resident work 为 M，目标 worker 为 L，安全余量 m=M−L；加入等待请求的总增量 Δ 时，用 `F=Δ−G·max(0,Δ−m)` 比较填平余量与抬高全局最大值的非对称代价，再在有限候选子集中搜索。空槽数只决定可接多少请求，不证明其 resident-work 余量足够；即使只加一个长请求也可能 overflow，必须按实际 Δ 与 m 核对。短 horizon 可用带折扣的投影余量替代当前值，但 oracle 剩余长度只是分析参照，部署应保留实际 termination 预测及失配时的无预测回退。

[BalanceRoute 的受限实现](https://arxiv.org/html/2605.06113v1)在 stateful proxy 汇集 active set、等待池与真实 decode 进度，代价包括晚绑定 KV transfer、状态陈旧、候选搜索与中心控制失败；所测 Azure 切片只含较长输出和重载，共享 barrier 假设不能传给独立前进的 replicas。拓扑计数存在正文冲突、扩规模部分又使用 oracle，故不由这些数字承诺生产 SLO、全局最优或通用扩展比。等待人口不足、预测漂移或路由预算不合时，保留无预测 resident-work 分数或原简单路由，并独立验收 TTFT、TPOT 与完整成本。 <!-- source-family:SF-2026-ARXIV-2605-06113 -->

#### Boundary-latched Membership：Requested Set 不等于本轮 Participant Set

静态 gang 在成员很少变化、需要最简单的 barrier correctness 或认证成本占主导时仍然合理；直接允许 scheduler
在 token 中途增删成员则不安全，因为不同 workers 可能对 barrier participant count 持有不同视图。可验证的
弹性必须把“平台希望使用哪些资源”和“本 token 已确认使用哪些资源”拆成两个状态：

```text
platform requests a membership set for epoch e
→ each worker parks conflicting work and ACKs epoch e
→ token boundary snapshots requested ∩ ACKed workers
→ immutable generation-tagged participant latch
→ barrier waits on the latched count
→ late ACK joins only a later token
→ owner CAS + idempotent release closes failure paths
```

Scheduler 拥有 requested membership 与 tenant migration；worker 拥有自己的 epoch ACK；generation latch 拥有
当前 token 不可变的 participant set；inference engine 仍拥有 row assignment 与 token commit。缺席 worker 的
row work 可以由已 latch 成员 work-steal，但这不能让迟到成员越过 token boundary。该分支以 epoch/latch state、
迁移延迟、work-stealing imbalance 和更复杂 teardown 换取 hard barrier 下的安全 elasticity。

现有 exact-v1 证据只在单台 AMD Zen 5 CPU、两个 Q4_0 模型和作者 OS/kernel 路径上证明 bit-exact churn 与
相应 policy frontier；它不证明 GPU serving、跨架构 correctness、生产 fairness 或任意 barriered operator。
因此这里吸收的是 boundary-latched membership protocol，不吸收作者吞吐数字，也不替代静态 partition。

### Infrastructure-aware Multi-Agent Orchestration 必须消费同一状态

多 Agent 拓扑规划、逐步 model routing 与单模型 queue scheduling 若各自读取不同时间的负载快照，会产生局部都合理、全局却超预算的决策。应把 queue depth、KV pressure、observed latency 与 remaining budget 编成带 freshness 的 infrastructure state：planner 只提出拓扑，executor 选择逐步模型，scheduler 拥有最终 dispatch，并在每次状态变化后重新核对 SLO。

基础设施感知可以避免昂贵拓扑在高负载下放大尾延迟，却增加遥测一致性、预测校准和控制开销。状态过期、观测不可得或 orchestration overhead 超过收益时，回退静态图与保守 model routing。作者在五个 benchmark 上的结果只属于其模型池、负载和系统配置，不能外推为任意多 Agent 服务的准确率或 SLO 保证。
<!-- source-family:SF-2026-ARXIV-2606-11440 -->

即使各层消费同一份当前负载，普通推理 API 仍只看见孤立请求，无法知道一次 Agent 调用处于哪条 workflow、哪一轮、哪个角色。一个受限的预测式分支让编排层仅提交 workflow 类型、session 与 role 身份；Serving profiler 自己从已完成轨迹推断常见后续阶段、预计输出长度与下一轮 prompt 的依赖片段，再把 forecast 同时交给 prefix-cache owner、请求优先级与副本容量控制。工程上还应给 forecast 标明流程版本与有效期：它把应用的流程语义变成资源**提案**，不是让 Agent 直接承诺 KV 驻留、抢占顺序或 GPU 布局；cache owner 仍核对真实 token/prefix 身份，scheduler 仍按当前队列、容量、公平和 SLO 决定 dispatch。<!-- source-family:SF-2026-ARXIV-2604-25899 -->

这种前瞻可在角色稳定、阶段突发可预测时减少过早驱逐与后续冷启动，却增加轨迹采集、预测维护、Host 预取和错误预留成本；少数路径被剪掉后，后续实际分支可能需要重算，预测式 scale-down 还可能损害别的 workflow。冷启动、流程版本漂移、开放或对抗式循环，以及每租户尾延迟无法由总体均值代表时，应回到反应式缓存/调度、保守容量和显式 SLO 约束。经验输出长度分位数只有在当前流量上校准出相应尾概率时，才能进入联合容量风险预算；求和界本身不把历史估计变成无分布假设的未来硬保证。现有证据来自真实 Agent 轨迹映射到单机八张 A100 的受限服务试验，不证明原生产系统或任意工作流的端到端 SLO。

预测工作流之外，还可让 harness 与 engine 显式双向交换 intent、execution requirement、runtime state/capability 与 outcome，并按消息作用域绑定 request、context revision 或 serving instance；协议只定义语义，两层既有策略仍独立决定具体 cache/priority/mode policy。Intent 不是 control，preference 不等 requirement，旧 observation 不等当前 guarantee，accepted 更不等 completed；实际消费时仍核真实 prefix、容量与支持能力。[HEAR 的受限协议/策略对照](https://arxiv.org/html/2610.06597v1#S3)支持这条跨层接口，但缓存重用可伤最大TTFT，100%负载下复合策略吞吐还低于FCFS；Guard不签任意负载hard SLO。Role-to-mode 来自开发期profile后冻结，citation precision/recall仍有下降，aggregate judge相近不证质量等价。消息/状态维护、在线协调与离线profile均计费；状态过期、不支持、净收益或任务回归失败时，返回明确outcome并保留普通请求、反应式缓存/公平调度，不把接口连通授为执行完成或生产保证。<!-- source-family:SF-2026-ARXIV-2610-06597 -->

稳定流程的预测可以先准备prefix和副本，但动态branch尚未确定时，最终输入与复用key也尚未形成。一个更窄的提前执行分支先用稳定的decision坐标提出候选，只有模板声明可重复、无外部副作用的确定stage才能fill；完成后保存不可见shadow。分支选中只是排掉候选，之后真实canonical demand还须匹配realized input、模型/执行配置及完整fresh read-set才可消费；不同请求满足同一guard也可复用该单次producer结果。采样、mutation、依赖不全或guard不确定时继续miss/正常执行，不能让完成本身代替需求与权限。

[DynBranch的有限服务试验](https://arxiv.org/html/2609.31047v1)还将是否花钱生成候选、是否执行某fill分两道admission：前者计setup及整branch回报，后者计当前load下slot/KV代价、选中且及时可用的概率，并按producer对迟到反馈修原trial。预测更准不保证更及时，取消不能收回GPU成本，miss与拥塞会耗尽重叠窗口；ReAct负载下早fill收益近零、加深预测与扩大drafter也有反退。该合同依赖determinism、同步失效与稳定坐标，不证明stateful工具或开放SLO；窗口短、流量/price漂移或依赖不可追溯时，回退只复用已确认结果、原反应式调度/固定cap。<!-- source-family:SF-2026-ARXIV-2609-31047 -->

流程可预测之外，复合服务还要显式建模各模型的cold readiness。按单个用户入口请求量统一扩容，在模型调用比例稳定时简单；当graph分支对embedding、LLM或classifier的调用率和启动时间不同，入口触发可先提出下游并行warmup，关键路径模型常驻，非关键模型按需scale-to-zero。预热只创建资源提案：runtime必须核对各模型真正ready，queue与scheduler再按当前容量、依赖和SLO授权消费，预测的ready时间不替代实测。

这种分层可缩短依赖路径上的等待，却增加graph版本、预测、浪费预热和容量保留；新动态分支、预测错或同时冷启会把收益变成争用。冷启总时延按依赖路径计，不是把各模型时延相乘；作者给定graph中的改善也不能仅由并行化公式推出。受限生产日志再合成的回放和多工具质量结果不证明真实突发率或服务机制的唯一因果收益。高持续利用率、流程不稳定或预热不合算时，保留固定常驻模型、独立扩容与反应式冷启动，并以端到端实测验收。 [原文必要机制与限制](https://arxiv.org/html/2604.25724v1)。
<!-- source-family:SF-2026-ARXIV-2604-25724 -->

多模型准备还可共享尚未承诺给请求的worker：idle先预热若干模型的前层，命中后转成排他实例并继续装后层；旧实例进入grace后不接新请求，却仍完成旧decode，其未用KV物理页暂借给新weights，真终止后才恢复共享准备。[WarmServe的有限分支](https://arxiv.org/html/2512.09472v1#S3)因此耦合预热、逐出与页映射，不只是缓存weights；进程、comm group、model虚地址/物理页与实际loaded状态须共同ready，预测重叠不能证明映射零成本、无race或不OOM。按历史average/peak选择nested/disjoint GPU sets只是配置提案，KV reservation不界未来长度，预测式与文字不齐处不补通用recipe。两server/host常驻weights/FP16与合成混合trace的命中条件TTFT、固定负载P99不能代所有请求SLO，轻载和不同预测窗口仍有反退。全部host驻留、历史profile、进程/comm、PCIe预热、页映射、grace/逐出重载和独立内存/质量回归计费；支持、页安全或净预算不合时，保明确常驻/普通独立冷启、受限pool与admission，不由高hit率或较低TTFT批准普遍零干扰、无OOM和TCO净省。<!-- source-family:SF-2025-ARXIV-2512-09472 -->

Ready 的身份核对之外，容量何时开始增加还受启动时延限制：若只在当前排队已经增长后扩容，新副本到达时负载可能已经过去。一个预测式分支先把 Prefill/Decode 的 token demand 换成已校准的副本容量，再朝实际启动 horizon 前看；预测器、lookahead、有限 uncertainty margin 与实际运行/等待状态应作为不同控制因素分别验收，不能把它们合成一个“更智能扩容”的分数。该分支限定同构、Prefill/Decode colocated 的完整模型副本，真实验证为 TP1；controller 只提出未来 replica target，新副本真正 ready 后才进入路由，误差 margin 则支付额外常驻容量。它不替代异构 placement 或 PD 拆分的容量模型。<!-- source-family:SF-2026-ARXIV-2609-20874 -->

更复杂预测器并不自动有更好的 cost–SLO 取舍：受限重尾 burst 模拟中，Kalman 并未相对 EWMA 稳定占优，平稳负载的固定容量仍可能更便宜；但对照 Static 使用事后调优容量，不是已交付的在线策略。复杂模型是否值得使用要看 startup horizon、观测和 margin 的配对消融。作者五 seed 模拟的 absolute TTFT 对另一 simulator 有约两倍偏差，真实 A100/vLLM/Qwen2.5-7B 测试又只以 running+waiting demand 与人工 60 秒启动延迟验证 lookahead timing，没有复现完整 token-decomposed policy 或五 seed 验证。因此该证据支持分开测试控制因素，不给生产 SLO 保证；预测不稳、容量 premium 过大或 horizon 失配时，保留反应式扩容、保守 pool 与 admission 降载，而不是认定 Kalman 在所有负载中无用。[必要机制与反证](https://arxiv.org/html/2609.20874v1)。

### Workflow Critical Path 与 Prefix Residency 必须联合决策

只最大化 prefix hit 会长期保留共享状态，却可能拖慢 workflow critical path；只按 shortest remaining work
或 deadline 又会逐出即将被下游节点复用的 prefix。Multi-Agent DAG 需要比较“现在执行谁”之后的状态，而不只
比较当前队首：

```text
candidate schedule decision
→ predicted post-decision queue / KV state
→ longest remaining workflow path
+ downstream prefix reuse value
+ movement / preemption cost
+ aging and fairness constraints
→ execute, retain, move or evict
```

Runtime 仍拥有真实 page、queue 与 completion state，workflow graph 只提供 dependency 与 critical-path hint。
这条路线用更复杂预测、DAG metadata 和错误估计风险换潜在 makespan/cache 收益；单请求、低共享率、图不可信
或强 deadline isolation 时，FIFO/EDF 与普通 prefix-aware policy 仍更稳。

异构模型池还会使同一个 workflow 的剩余工作依赖所选 model，而不是仅依赖当前调用长度。一条受限分支先用离线任务标签训练 model-success 代理，在首次调用时结合各 engine 的预测在途 token 量与校准 decode 成本选择 model；同一 program 后续阶段沿用该分配，避免频繁重新路由和丢失locality。再由包含 workflow/stage/model 身份的 length predictor 估当前及后续阶段的总输出量，供 shortest-total-work 排序；它不是已经观测到的剩余时间，也不能把后来每个 stage 宣称为独立重新最优选模。<!-- source-family:SF-2026-ARXIV-2603-22206 -->

[Chimera 的必要方法与异构对照](https://arxiv.org/html/2603.22206v1)将预测负载保留到当前 request 完成才移除，并以相对最快load代理的slack/quality margin选择模型，而非提供绝对deadline证书。Router与QRF batch服务、等待和校准均付费，按iteration aging也不保证wallclock公平；decode占主导时忽略Prefill的近似不能迁到长输入低输出。[受测APPS/MATH](https://arxiv.org/html/2603.22206v1#S4)的平均E2E per-token latency/任务分数与oracle剩余差额只支持局部机制，不授P99或生产SLO。固定affinity、质量/长度代理失准或控制费用过大时，保留已校准固定model、保守负载路由和engine-local队列。<!-- source-family:SF-2026-ARXIV-2603-22206 -->

有的前缀在上游已经确定，正式消费请求却要等后续阶段才能发出，消费实例也随之晚定。只提前计算，不能保证状态活到消费，也不能保证消费者就地读到它。[RelayGR 的限定案例](https://arxiv.org/html/2601.01712v1#S3)把不依赖候选的长历史与后到的排序候选分开，只为预测会遇到预算压力的请求提前计算前者；对预计算速率和等待消费的 HBM 驻留分别设上限。路由试图把两次请求引到同一实例；正式请求还要核对本机有效状态，确实缺失或失配时按原路径重算，不让跨机取缓存成为关键路径的依赖。短历史、资源已满或等待时间过长时，按需计算仍可能更便宜。这个权衡来自特定排序系统，不是通用尾延迟保证。<!-- source-family:SF-2026-ARXIV-2601-01712 -->

批量工作流若已知 prompt 模板，还可把静态 token 与等待上游输出的 placeholder 放进前缀树，同时保留叶节点之间的依赖图。这样，调度不只问“哪两个 ready calls 当前前缀相同”，而能让内层按同一 query 连续执行以复用动态上下文，外层按共享静态前缀组织不同 query；离线输出长度统计只提出软顺序，runtime 仍在依赖满足后按真实 queue 与 KV 容量调整。一个[受限同模型 DAG 系统](https://arxiv.org/html/2603.16104v1)还预填静态 KV，并在确定性且身份兼容的输入上用缓存结果替代整次 operator：前者省 prefill，后者改变计算依赖为读取依赖，不能混称同一种缓存。模型、template、数据 freshness 或副作用无法保持时，结果缓存不得替执行；预热、profile、保留容量、查询规划与驱逐重算都计费，greedy 也不自行保证跨 runtime 数值身份。动态循环、外部工具时延或低共享率使计划失准时，保留普通 engine-local prefix cache、依赖就绪调度与必要重算，不把 token-cost 模型的局部最优差距当作真实墙钟或多租户 SLO 保证。<!-- source-family:SF-2026-ARXIV-2603-16104 -->

如果 placeholder 由仍在 Decode 的前驱产生，等待整槽结束再向后继交付不一定是唯一选择。模板已固定且前驱只追加时，后继可以在自己所属的 Prefill worker 上，只消费从首槽开始连续已产出的输入块；前一槽尚未封闭，后一槽即使已有 token 也不能越过。所有槽和尾部都就绪后才能启动后继 Decode。[受限的多 Agent 交接](https://arxiv.org/html/2512.18126v1#S4.SS3)把只预填和最终生成分开，避免每次增量都把 KV 传给 Decode；即使共享 tokenizer，也要核实际模板拼接后的 token 前缀；身份不能确认时重建后继输入，只复用仍稳定的前缀，不能把独立编码片段或前驱 KV 直接交给后继。

增量块越小，理论上可隐藏越多前驱 Decode 等待，却会增加 Prefill 调用、局部 KV 驻留与多轮排队。作者单并发 SGLang 时延与 vLLM 大批任务评价是不同设置，不把早停或整套拓扑的总倍率归给这条路径。前驱可能撤回、插槽乱序、缓存无法保留或碎片调用无净收益时，保留依赖完全就绪后预填和原普通前缀复用。 <!-- source-family:SF-2025-ARXIV-2512-18126 -->

#### LLM Program 把 Workflow、KV 与 Tool State 变成联合调度对象

只给每轮 LLM request 附 session ID，能够维持对话路由，却看不见同一 Agent program 正处于 Prefill、Decode、等待工具还是环境初始化。Program-aware runtime 将 program identity、control-flow phase、KV residency、tool/environment lifecycle、backend cache capacity 与 queue state 放进同一个可版本化 `ProgramState`；scheduler 据此决定等待、运行、保留或驱逐，并让工具返回与资源释放成为显式 transition，而不是用固定 timeout 猜测。workflow 提供 dependency，cache manager 拥有真实 blocks，tool runtime 拥有外部资源，只有 scheduler 提交跨域 plan。

联合状态可减少跨 program KV thrashing、节点 memory imbalance 和工具资源泄漏，也会引入 program metadata stale、不可预测 tool time、全局队列瓶颈、过早 eviction 与跨层故障传播。`arXiv:2602.13692v1` 的 exact-v1 只支持 ThunderAgent §4.1～§4.4 披露的 abstraction、cost model、policy/tool management 及作者 §5 workload；§B.1 只说明 middleware 接口，不是机制本身的唯一证据。program identity 不可信、tool lifecycle 不可观测、全局状态过期或 workflow 很短时，应回退 engine-local queue、普通 prefix-aware routing 和独立 tool orchestration。

有了 program identity，即使还不知道多久能结束，也能避免长程序每发一轮调用就重新取得短请求的优先级。[Autellix v1 §4.2](https://arxiv.org/html/2502.13965v1#S4.SS2)从已获得的模型执行服务量计费：串行链累加已完成调用的运行时间；有并行分支时，目标是沿最长依赖路径计费，而不是把并发分支的服务时间全相加。实际实现未追踪完整依赖图，而是让新调用继承程序表中已观察到的最长路径估计，再由完成的调用更新它。这只是用历史进度分配优先级，既不是剩余时间预测，也不负责判定哪些任务可运行；分支就绪仍由 [Ch81 的 workflow runtime](../part-07-agent/81-workflow.md#并行-workflow-需要分离-dagtaskplacement-与-commit) 负责。

先服务已消耗较少的程序有助于减轻串行阻塞，却可能推迟长程序；等待时间校正与抢占是补救，不是硬公平承诺。切换还要付 KV 换入换出及批次重组的代价。作者的程序级延迟按生成 token 归一化，并行分子使用关键路径响应；它不是租户尾延迟或完成时间的硬 SLA。单轮、程序身份缺失或切换成本过高时，普通请求级队列或保守抢占仍有价值。<!-- source-family:SF-2025-ARXIV-2502-13965 -->

“工具正在运行”仍不是足够的 progress state。调用前的历史均值、工具名或 self-declared duration 无法知道本次何时完成，长调用的排序甚至可能反转；若工具在 stdout、artifact 或 protocol notification 中已经暴露阶段进度，harness 应在 KV retain/offload/restore 决策点读取这一信号。工具只拥有自身 progress observation，cache manager 仍拥有真实 KV residency，scheduler 才能提交迁移计划。无流式信息、输出不可解析或人工等待时，系统必须承认 opaque state，回退保守 lease/timeout，而不是制造精确 ETA。公开证据只覆盖四个工具生态与三个 serving extension，生产收益受 signal coverage 限制。

停等期间释放KV还须通过一份时间上的准入，而不只确认当前没有Decode：预计工具空隙应足以覆盖卸载、恢复以及借用这份空间的其它工作，否则搬运可能延长恢复关键路径。可先卸出未共享历史，再按预计回调时点渐进预留和预取；复制已发出、旧GPU块已能重用、恢复状态已可消费是不同事件，真实完成前不能重复分配。[TokenCake的受限实现](https://arxiv.org/html/2510.18586v1)支持这一空间—等待联合分支，但工具调用在评价中由模拟时长替代，预测误差、CPU容量和双向传输争用仍会使收益消失，混合优先级也不保证所有任务公平。时长预测、驻留副本、预留和实际搬运均计费；调用短、ETA不可靠或恢复延迟超预算时，保留原驻留、保守预留和反应式恢复，不由停等标签或平均吞吐批准生产SLO。

<!-- source-family:SF-2025-ARXIV-2510-18586 -->

多租户公平也不能只按长期 token share 衡量。更强的隔离合同把每个 token 在独占 fair-share 资源下的预计完成时刻作为 baseline，并要求共享执行最多增加可配置的 `δ`；scheduler 据此产生 per-token deadline，同时把 compute waiting 与 KV eviction/restore delay 一起计入。它用模型误差、保留部分 KV、可能降低 packing 效率的代价，换取 TTFT、TBT 与 TTLT 的上界；当前 SGLang 实现与 `δ=3s` 实验不证明跨 GPU、跨 workload 或任意性能模型都满足保证。估计失准或硬件缺乏细粒度隔离时，应回退静态 partition、保守 admission 或更宽的 request-level SLO。

<!-- source-family:arxiv:2609.18849v1 -->
<!-- source-family:arxiv:2609.18112v1 -->

<!-- source-family:SF-2026-ARXIV-2602-13692 -->

<a id="从局部结果到可执行的系统边界"></a>

### 工作流释放一批请求后，谁会更久地占住缓存

<!-- body-source:SF-2026-ARXIV-2606-22327 -->
多个节点都已就绪，按预计输出最短者优先，是否释放内存最快？设提示长 s，预计输出 o，按每步多占一个位置计算，在生成的各步分别占用 `s+1,…,s+o` 个位置。相加得到 `v=s·o+o(o+1)/2`。提示长 100、只答两步的请求占 203 个位置步，提示长 10、答四步的只占 50。前者先结束，后者的累计占用却更小。这里的单位不是实测字节秒；前缀共享、每步异速都会影响换算。

[SVF 首版 §2、算法 1–2](https://arxiv.org/html/2606.22327v1#S2)按预计体积从小到大排，再按 KV 容量准入；轻量版只判长短，以所属类别的代理长度代入。§3 分析理论边界，**截止时间余量是本章另外检查的约束，不在这个体积公式里**。若长作业一再被插队，仍须检查等待上限，预测不稳时保留按到达顺序和保守准入。

[§4 表 1](https://arxiv.org/html/2606.22327v1#S4)在单机 A100 上比较 Llama-3.1-Instruct 8B 单卡与 70B 八卡 TP，报告 FP16/BF16、LMSYS 与 LongBench、突发及另测的泊松到达（2–128 QPS）。表中每词元时延按整次请求耗时除以输出词元数，并非相邻输出间隔。突发 70B LongBench 上，SVF 相对 FCFS 的均值和 P95 都下降；换到突发 70B LMSYS，按均值选会偏向 SVF，按 P95 选却会偏向只判长短的 1-bit SVF。用平均值选队列不能代替逐请求期限验收，也不能外推到其他引擎、分层 KV 或多租户优先级。

实际验收时，在同一到达轨迹上分长短两组数失约、拒绝和仍未完成的请求。若新短请求每次都能插队，已接长请求的剩余工作却快耗尽全部时限，再改排序也造不出时间。应先保留兑现旧承诺的执行机会，限制新短请求准入，再看长组少失约多少、短组为此多等或多拒了多少。

### 工具返回让 Admission 与 Placement 成为联合快照问题

Agent 等待工具时可以释放GPU，返回后却要重新竞争容量；只按token数排队，或先选session再找node，都可能放弃有价值的prefix复用。一个替代分支先冻结候选、各node余量与资格，分别估计node-specific旧cache credit、短时间内的tool-return readiness与token footprint，再联合选择session–node assignments。估值可以按三元组的字典序比较，但“cache优先、readiness次之、token数最后”是一项明确策略选择，不是最低延迟或公平性的自然定律。Cache age折扣只降低旧观测的信用，不改变engine实际有效性；预测到期也不等工具完成，过期预测只给予有界probe机会。<!-- source-family:SF-2026-ARXIV-2610-37230 -->

[有限tool-aware调度对照](https://arxiv.org/html/2610.37230v1#S3)用向上取整的成本、向下取整的容量求解多node DP，只对该冻结离散问题exact，可能排掉原连续可行方案。异步搜索超预算回启发式，执行前再校验live-state资格和容量；这些都不认证全局online最优或无饥饿。所测SWE/Terminal工具负载有latency反退，history margin也不是单call覆盖保证；记录的planner work/run未计exhausted searches与fallback，不能当完整CPU开销。观测采集、预测、搜索/回退、重验与KV恢复全计费；工具时长漂移、状态过期或容量/净收益不可靠时，保留observed-completion、保守admission和已验cache/load启发式，而不是让ready分数绕过endpoint决定。

### 跨 Workflow 复用必须建立 semantic node identity

多个并发 workflow 含有相同模型调用、retrieval 或工具节点时，逐请求独立执行最容易隔离，却重复消耗 GPU 与外部服务。调度器可在结构和输入依赖等价时合并节点，把一次结果作为带版本的 materialization 供多个 workflow 消费，再按下游 critical path 联合决定优先级。

复用会扩大租户隔离、取消传播、freshness 与故障影响面；文本相似不能证明语义等价。只有 node type、model/tool revision、输入 digest、policy 与输出合同均兼容时才合并，任一 consumer 的状态过期或权限不同即回退独立执行。受限仿真/工作流结果不能给出通用收益，长期价值在于把 reuse admission 与 joint scheduling 放进同一状态机。

<!-- source-family:SF-2026-ARXIV-2607-22578 -->

### Agent Serving 把调度单位从单次 Query 扩展为 Conversation 与 Task DAG

公平的计量单位也会随调用链改变：同样生成一个token，长prefix请求占用的KV更多；一项应用又可能连续发起多次推理，因此只计token数或某一刻的footprint，都不能代表它在整个生命周期中消耗的缓存时间。固定模型与每token存储、近似均匀token耗时的条件下，可把一次推理的逐步KV占用累加为token-time，再按应用累计；[一条受限公平队列分支](https://arxiv.org/html/2510.17015v1#S3)预测这份应用成本，以共享服务的virtual time和预测finish tag决定先后，同时让实际engine承接可运行推理。这里重排的是应用服务份额，不是由预测器生成真实执行图，也不是把每次inference随时抢占。

父request的历史还可进入多级反馈队列：计算segment耗尽token quota便降级，较早让出执行去等tool则升级，同队列再以累计等待与预计当前服务时长的response ratio排序。[Astraea的受限分支](https://arxiv.org/html/2512.14142v1#S4)只在segment/batch边界重选，已经开始的segment并不逐token被抢占；aging也不是所有未知工作流的硬公平界。Tool等待时保KV、丢弃后重算或搬到CPU是另外一项驻留选择，队列优先级不能让未完成搬运或未来释放提前有效。该评价用当前segment真实输出长度oracle与API类别均值，故局部平均JCT收益不能认证线上未知长度、tool tail或TTFT/TPOT。应共同保存父子身份、quota/等待时钟、预测权限、可运行与I/O状态及实际KV动作，计入profiling、预测、重算/双向搬运、全部排队和尾部回归；0.132ms局部决策不代表全请求费。预测、内存或公平性失配时，保FIFO/aging、原segment边界与保守驻留，不由历史分类、较低平均JCT或“抢占”名称批准全局最优、免费状态恢复和Serving SLO。<!-- source-family:SF-2025-ARXIV-2512-14142 -->

预测成本与已经发生的占用仍须分开保存：prompt/输出长度、应用调用人口、KV布局和服务速率改变，都会使原finish tag失准；较少平均完成时间也可能以部分应用更晚完成为代价。成本预测、队列更新、cache保存/交换和完整推理都付费，理想GPS参照及其delay推导不能直接变成有预测误差、动态batch和未知后续调用的硬公平或SLO保证。成本不可校准、应用身份不稳定或公平要求更强时，保留token计量、aging/配额与保守reservation，并以全应用完成和尾部等待验收，而不由较低平均JCT宣布所有租户都获益。

<!-- source-family:SF-2025-ARXIV-2510-17015 -->

公平账本也可以量“被共享拖慢多少”，而不是量用了多少 KV 时间。先在同一部署的独占条件下估计各次 prefill/decode 的本征时间，再把理想服务份额在当前有未完成请求的根任务间等分；同一任务内有未完成请求的 Agent（包括此时活跃的根 Agent）平分该份额，每个最多一名 worker 的处理速率。在各 Agent 的请求排队或执行时累计其理想份额，不计这个 Agent 只等待工具的时间；所得的理想服务量除以完成的独占等效工作，再按独占工作量合并到根任务。[一项受限的实测分支](https://arxiv.org/html/2611.23558v1#S3)用这个相对量控制准入与运行时排序，但用绝对 slowdown 触发扩容。这样不会只因任务本身计算量大或高负载下公平分享而判它被亏待，却也不等于量了关键路径上的端到端耗时。等待过久可以放宽软工作集上限，不改变显存能否分配；校准、监测、驱逐、重算与扩容都要计费。长 prefill 干扰下实测仍有公平性退步；换模型或硬件后须重测独占基线，无可信任务身份或估计漂移时保原排队、保守准入及真实的尾部观测，不承诺硬公平或线上 SLO。

### 动态 Workflow 可以先按模型需求份额分配，但统计 Pipeline 不是执行图

为任意分支、循环和 fan-out 精确重建执行图，在控制流稳定时能保留 critical path；当框架多样、单次轨迹差异很大时，可先用实际 traces 估计每个模型的平均调用次数 n 和同模型平均并行度 p，再重放请求取得不同 TP/负载的性能曲线。工作流到达率 λ 给模型带来约 λn 的调用负载，其延迟贡献以 n/p 缩放，吞吐由各模型容量除以 n 后的最小值约束。这个 aggregate pipeline 只是分配预测器，不会把实际 DAG 改成串行图；控制器据此共同搜索 GPU fraction、TP 与 replica count，再由拓扑感知 placement 判断配置能否放置。

这种压缩换来更小的配置搜索，却丢失跨不同模型的并行 critical path；同一模型的双峰调用人口和不可忽略的 tool time 也会使代理失准，分位延迟直接相加更不是整体 tail 保证。[Scepsy v1](https://arxiv.org/html/2604.15186v1)的16张RTX A6000、100Gb InfiniBand及两类工作流只支持受测范围，baseline的prefix cache/engine版本差异、低负载Ayo略优与128GPU搜索约70秒均限制 headline 的解释。Tracing、逐TP profiling、搜索、放置与MPS共驻干扰需要另计，实际completion/queue/KV仍由runtime拥有；统计失配时保留逐阶段trace、显式tool预算和已测保守allocation，而不向任意Agent程序承诺吞吐或SLO。<!-- source-family:SF-2026-ARXIV-2604-15186 -->

如果整批问题及其候选模型调用已经确定，控制面还能使用更窄的离线分支：把每种模型的载入成本、生成成本估计、worker 放置与整数 prompt 分片共同优化，只有预计生成工作足以摊销额外载入时才增加副本。一项[受限多模型批处理](https://arxiv.org/html/2606.03014v1)让每张 GPU 一次驻留一个模型、顺序执行多个 session；它不是模型内部 MoE 的 expert routing，也不改变上游选择哪些模型。全部复制虽然减少 straggler idle，却可能使短输出模型承受重复载入与过小 batch 的吞吐损失，因此 prompt 数均衡或把所有模型平均分四份都不是充分条件。<!-- source-family:SF-2026-ARXIV-2606-03014 -->

前段排程与后段减少聚合调用还须分别结账：一致答案可以作为经验旁路信号，但不是已校准正确率；保留的争议样本通常更长，跳过大部分调用也不同比例缩短聚合墙钟。该离线四卡对照的激进旁路在部分题集损失准确率，不能用近似相同平均分签发无损服务，更不能把线性成本代理的最优排程当真实 batching 或在线 tail 的最优。上游选择、校准 profiling、求解、重载、全部专家生成、答案提取/聚合和回归均计费；路由人口、长度、硬件或质量条件漂移时，重测 profile/阈值，保留完整聚合与简单已验 placement，不让共识或较低 makespan 取得答案真值和 SLO 权威。<!-- source-family:SF-2026-ARXIV-2606-03014 -->

### Ready 只表示可释放，不能自动把工作提交给 Engine

前文的 control-plane capacity 先回答“能否可靠发现并送达这么多执行单元”；进入 Agent DAG 后，下一问才是“哪些已就绪工作
现在应该送达”。把两者混在一个扩容数字里，会让 healthy data plane 掩盖 release queue 已经失控。

Agent DAG 的旧实现常在 dependency 满足后立即提交 turn；低负载时它 work-conserving、状态也最少。高并发下，已释放但
尚未完成的 turn 已离开 workflow scheduler 的重排范围，却仍占用 engine queue、KV 与后续 critical path；readiness 因而
必须拆成“eligible”与“released”。Workflow scheduler 拥有 ready set、age、估计 token-equivalent work 和动态 release
budget，engine 只拥有已 commit turns；完成回执再从 outstanding work 中扣除。按 age-sensitive mean/CVaR 排序并依据 queue
pressure 调整预算，可以保护尾部 flow time，但 starvation horizon、idle-progress exception 与预算版本必须显式保存。

延迟释放新增 centralized waiting、估计误差、饥饿与 controller oscillation；轻载、短 DAG 或 telemetry 失效时，应回退
eager release、FIFO/aging 或保守固定预算。`arXiv:2609.10964v1` 在 vLLM 0.20.2、三组 Qwen/Llama GPU 配置及两个
SWE workflow 数据集上支持 ordering 是主要收益、adaptive budget 另有有限增量；结果仅有单 seed，未证明质量、吞吐、
任意 DAG 或生产多租户 SLO。最高 `3.5x` P95 改善只属于其 70B、到达率与实验合同。

<!-- source-family:SF-2026-ARXIV-2609-10964 -->

### Conversation Placement 用已观察状态替代逐 Turn 预测

逐请求选择最空闲 decoder 在无状态流量中合理；Agent 会话携带长寿命 KV，逐 turn 重路由会反复支付状态传输。更稳定的
分支在首次 placement 时冻结 conversation identity、decoder revision 与 KV transfer receipt，完成一次传输后把后续 turns
固定到同一 decoder；只有容量、故障或 SLO 触发迁移，迁移失败则回到逐 turn routing 或重算。调度器拥有 placement，
runtime/cache owner 仍拥有真实 KV 和完成状态。

这条分支还依赖会话内的实际相位差，而非只把pinning周期拉长。若首次输入很长、后续只追加少量tool结果，可把首turn送到prefiller，用当前活会话KV占用选择decoder并完成一次KV交接，让后续append与decode留在该处；首输入的离线prefill曲线回答入口负载，KV占用回答长期驻留压力，等待tool的活会话也不能从后者消失。[受限ConServe回放](https://arxiv.org/html/2606.01839v1#S4)支持这一机制，但其decoder有意过配、对照的逐turn误路由是模拟设定，容量规划仍依赖decode/驻留profile，不是任意流量无需估计；全分离还可取得更低最后turn TBT。长append、驻留偏斜或prefill/decode容量失衡时，应重验split与admission，保留collocated或逐turn迁移，而不由较低会话TTFET批准所有tail指标。<!-- source-family:SF-2026-ARXIV-2606-01839 -->

pinning 减少预测误差与重复搬运，却可能造成长期热点、tenant skew 和故障放大；必须用 residency、conversation age、
queue pressure 与迁移成本联合 admission。作者实验只覆盖其 disaggregated engine、模型、网络和 agent traces，不证明对任意
会话长度或 tail SLO 最优。

<!-- source-family:SF-CONSERVE-CONVERSATION-PLACEMENT -->

### Task-DAG Simulator 只能校准 Capacity Plan，不能承诺线上 SLO

单 query 的 TTFT/TPOT 无法表达多模型 Agent 的 tool wait、并行分支和下游 join。容量规划应把 task DAG、per-node model、
token shape、dependency、tool-time distribution 与资源拓扑冻结为 workload identity，再用 trace-driven simulation 比较
routing/placement 计划；最终 owner 是端到端 task completion 与 deadline，单节点指标只是子阶段证据。

仿真扩大了可比较配置，却会受 trace representativeness、相关到达、tool tail 与模型版本漂移影响。计划必须用线上
shadow/canary 校准，并在误差超界时回退保守 capacity、aging/FIFO 或实测 routing；作者 simulator 的有限任务和集群结果
不是生产容量保证。

<!-- source-family:SF-GAIATRACE-VIDUR-AGENT -->

还要区分**复现共享关系**与**复现运行顺序**。若初始状态和完整块的访问次序固定，且替换策略连同其比较和同分处理在一致重命名所有块标签后保持等变，则共同前缀可用匿名块标签表达，并保留串行命中结果。改成并发后，较长请求可能在另一条请求申请缓存时仍持有页，使后者被延迟或拒绝；客户端提交时间不能决定这个时序。把命中完整块数分别除以已接纳并服务请求、所有到达请求的完整块总数，另报拒绝率，避免把留在样本中的高命中误读为整体改善。[固定轨迹与并发模拟对照](https://arxiv.org/abs/2612.07778v1)支持这些边界；模拟器的准入次序不是实际 serving engine 的准入日志。<!-- source-family:SF-2026-ARXIV-2612-07778 -->

### 把 Context Transformation 变成可提交的 Best-effort Work

Agent context 的 offload、summarization 或 sub-agent isolation 常在达到 hard threshold 后同步执行。它们改变
后续可见 Context，因此同步 commit 最容易保证语义；但 transform 本身和 transformed prefix 的重新 Prefill
会直接落在 TTFT critical path。若 transformation 能按已经完成的 segment 独立计算，可以把执行时间提前：

```text
main context state
├─ latency-critical generation continues
└─ best-effort lookahead transforms completed segments
                 ↓
        semantic trigger / commit point
        → validate freshness and completeness
        → promote transformed KV or synchronous fallback
```

Lookahead state 不是 main state 的事实副本。它必须携带 source segment、transformation policy、model/tokenizer、
KV layout、generation 与 expiry；只有 hard trigger 到达、输入仍一致且结果完整时才能原子 promotion。取消、tool
产生新事实或 policy 更新都可能让预计算失效。不能 segment-decompose 的 global rewrite 仍应同步执行。

在 shared serving 中，这类工作应作为 best-effort queue，只消费 latency-critical Prefill/Decode 的可证明 slack。
Admission 不能只看新增 token 数；长 Context 下 attention cost 还随 resident KV 增长。它获得 transform latency
hiding，却新增 profiling drift、foreground interference、stale work 和 promotion deadline。SmoothAgent v1 为这条
机制提供作者实验，但其 headline speedup 绑定特定模型、framework、context policy、concurrency 与部署拓扑；
本章只吸收 state/commit/SLO contract。低 QPS、transform 很少或预测不准时，同步路径继续更简单。

### Agentic Serving 要优化整条 Trajectory，而非单次 Request

Chat serving 常以 TTFT/TPOT 排除某些 pipeline-parallel 配置；Agent workload 还包含多轮调用、prefix reuse、tool wait 和 trajectory makespan。是否采用 PP 必须在 prefill/decode balance、MTP、cache reuse 和 fleet accounting 下重新比较 non-dominated frontier，而不是沿用单请求经验。<!-- source-family:SF-2026-ARXIV-2609-16491 -->

这会增加 workload replay 和资源归因成本。两种 360B+ MoE、64×H800 的 deterministic trace 不证明 PP 普遍最优；短对话或低复用 workload 仍可能由单机/TP 路径占优。

## 连续消费者：调度期限来自外部状态

Workflow 的 deadline 可以来自用户请求；连续视频和机器人还要服从外部消费者的节拍。一次计算即使完成，也可能因画面过期、action buffer 耗尽或控制环境变化而无用。因此这类服务不是把文本队列换个模型名称，而是把源时间、消费进度和安全边界纳入准入。Serving 可以决定何时再生成，不能延长低层 controller 的安全承诺。

以语音对话为例。甲已经听到了回答，但可播放的音频只剩一小段；乙还在等第一声；丙的缓冲足够再播几秒。只看谁先到，可能让甲在一句话中间断掉。[LiveServe 首版 §4–5](https://arxiv.org/html/2606.22983v1#S4)先在可执行工作中保护接近断流的会话，再照顾尚未发出第一包音频的请求。下游用已生成量减播放进度估算余粮，上游则从下游待处理量估计。丙刚算完，缓存虽新，却可能很久不用；一旦用户插话，原预测就失效。检测到新语音时可以抢先回载会话 KV，但后台传输不能挤掉正在交付的工作。

[§7 的对照](https://arxiv.org/html/2606.22983v1#S7)在八卡服务器上比较 Qwen3-Omni、Ming-Flash-Omni 2.0 与对应的 vLLM-Omni 有、无卸载路径，默认不模拟插话，另做插话敏感性实验。首包更快不等于中途不断流，少换入也不等于误预取免费。若拿不到可信的播放进度，先保守限制后台搬运，分别记录首包等待、断流和取消后浪费的传输。<!-- source-family:SF-2026-ARXIV-2606-22983 -->

### 生成预算必须先扣除交付路径

内容生成之后还需交付到客户端时，质量预算应先扣除这段传输，而不让GPU调度独占整个deadline。一条[受限扩散服务分支](https://arxiv.org/html/2511.19847v1#S2)先按每请求下行带宽估计交付时间，将余量交给按步合批与去噪次数选择，再比较带宽分配；更大的batch摊薄启动费，却也可能让紧期限请求少走有效步骤。这要求共同保存请求deadline、内容大小/信道估计、批次成员与已完成步数及完整交付结果，分开模型的质量–步数代理与真实任务质量。固定小图DDIM/静态信道的拟合和模拟不认证在线流量、普遍最优或真实尾SLO，搜索、调度、等待、失败计算与全部传输都计费；估计漂移、过载或质量不合时，保守预留传输余量、固定已验步数与明确admission，不由较低meanFID或GPU利用率批准全请求可交付。<!-- source-family:SF-2025-ARXIV-2511-19847 -->

### 连续 Edge Inference 需要跨窗口携带 Violation-risk Budget

逐请求 admission 在任务相互独立、设备容量稳定且 deadline 只属于当前请求时足够。Continuous edge inference 往往由
视频帧、传感器流或周期任务持续到达；一次延迟会压缩后续窗口，burst history 与设备状态又让风险随时间演化。只看
当前 queue length 或平均 latency，会把“本轮可执行”误当成“未来仍能守住违约上限”。

因此一条 risk-budgeted 分支让 scheduler 携带 evolving-horizon state：predictor 给出未来 arrival/service uncertainty，
risk accountant 计算在当前动作后 deadline violation 的剩余预算，online policy 只接纳仍在预算内的工作，并在风险
不足时降级、延后或回退保守 policy。

```text
stream identity + burst / device history
→ evolving-horizon arrival and service estimate
→ deadline-violation risk consumption
→ admit, degrade, defer or reject
→ realized latency updates risk state
```

Risk budget 不是成功概率真值，也不能取代 hard safety deadline。它用更高 utilization 与及时完成率的机会换预测误差、
distribution drift、风险相关性和跨流公平性；低估 burst 会连续透支，过度保守则长期闲置设备。独立请求、宽松 deadline、
稳定设备或 predictor 未校准时，EDF、固定 reservation 与 hard-cap admission 仍更透明。AEGIS 的 exact-v1 只支持其公开
的 continuous edge workload、risk assumptions 与实验指标，不证明任意模型、硬件、并发或安全控制周期。

<!-- source-family:SF-EDGE-CONTINUOUS-INFERENCE-RISK-BUDGET -->

共享内存端侧还会出现另一种双目标冲突：前台传感器处理有毫秒级 deadline，其产出的 observation 又是后台 LLM 的输入；一直让 LLM 等待虽然能减轻争用，却可能让输出在交付前过期。这里不能只携带前台风险预算，还要从 observation 的源时间扣除输入准备、等待、剩余推断和解析交付，形成独立 freshness slack。[EdgePace 的受限分支](https://arxiv.org/html/2610.37307v1)先按后端真实依赖把 Prefill/Decode 切为可独立提交的安全 sublayer quanta，保留中间状态，并以 FIFO event 区分已提交和已完成工作；Hold 只停止新提交并让在途工作排空，不抢占正在执行的 kernel。按模型、phase 和进度缓存的实测 runtime 可指导下一次准入，却不是 WCET；更细边界也要支付切图、初始 profiling、缓存加载与排空/恢复费用。

风险判断也不只看总带宽：前台线程的 LLC miss 强度与密度表征 demand，memory stall 比例表征已经受阻的执行，再与前台剩余 slack 组合；带时间与有效性标记的监控快照不能把陈旧或无效样本伪装成低压力。这些量是调度代理，不是 deadline-miss probability，也不独立证明阻塞来自 LLM。低、中、高风险分别改变普通提交、逐 quantum 准入与 Hold，但 freshness 紧迫时会重新 Admit，显式牺牲部分前台保护而不是签发双目标硬保证。所测 Jetson/手机的相机与跟踪负载仍有 miss，吞吐也可能下降，且手机 NPU 与 Jetson GPU 配置不可拼成统一排名；机器人案例中 LLM 不决定动作。只有源时间、合法边界与全部监控/恢复费用都可核对时才采用这条协调分支，不能用观测到的 freshness 达标替代安全控制周期的独立验收。<!-- source-family:SF-2026-ARXIV-2610-37307 -->

### Physical AI 把 Execution Horizon 变成调度状态

<!-- semantic-body-binding:SF-KAIROS-A-SCALABLE-SERVING-SYSTEM-FOR-PHYSICAL-AI:start -->
文本服务在生成 token 后即可把结果交付；机器人等 Physical AI workload 却要经历
`generate -> execute -> observe -> correct` 的闭环。固定 action chunk 在环境稳定、控制频率固定时简单，
但当策略更新的置信度和环境变化速度波动时，过短 horizon 会频繁回到昂贵生成阶段，过长 horizon 又会让
陈旧计划继续驱动物理系统。于是 execution horizon 不再只是模型输出格式，而是由 policy signal 提议、由
scheduler 在 deadline、robot queue、accelerator capacity 与 safety envelope 下共同裁决的运行时状态。

这里必须分开三种所有权：模型只提出 action 与不确定性信号；低层 controller 拥有实际 control frequency
和 emergency stop；serving scheduler 拥有何时重新生成、哪些 robot 进入下一轮以及等待预算。收益是能够把
生成资源留给确实需要更新的闭环，代价是 confidence calibration、simulator/real-world drift、跨机器人公平性
和错误 horizon 导致的 stale action。传感状态不足、控制风险高或校准漂移时，应回退短 horizon 与确定性
controller，而不能让吞吐目标延长动作承诺。现有证据来自有限模型、模拟器与真实机器人配置，只支持这条
control/serving contract，不构成跨 embodiment 的性能保证。
<!-- semantic-body-binding:SF-KAIROS-A-SCALABLE-SERVING-SYSTEM-FOR-PHYSICAL-AI:end -->

当一群机器人长期共享多种模型时，还可先按职责拆容量：安全/进度监测按声明频率与延迟profile保留必要资源，动作和规划模型再在剩余GPU中联合选择placement、batch与各任务request rate。[受限集中服务分支](https://arxiv.org/html/2607.01088v1#S3)把同步的推理等待、真实action执行及摊销规划时间纳入下一轮可产生请求的速率，而非让每台机器人持续尽快发包；模型profile的尾percentile检查与闭环平均速率是不同约束，均不能变成硬deadline或物理安全证明。已知fleet、固定调用比与每GPU单model使静态搜索合理，异类任务的frontier/合并仍是启发式；新到达先保placement验已有/新增SLO，失败再重排，预载standby则以闲置GPU费用换较快改路由，不授零丢失/零恢复时间。小负载下限速可能更慢，大负载仍有尾SLO未达标，合成观察回放的fleet吞吐不等真实工厂任务成功。全部profile/solver、网络/排队、各model执行、备用容量和物理控制回归计费；流量、profile或状态漂移时缩减准入、回保守静态池与本地controller/停止，不让加权action产率延长过期动作或替安全检查签字。<!-- source-family:SF-2026-ARXIV-2607-01088 -->

### 从 Token Queue 到受外部状态约束的 Admission

普通 LLM serving 可以用 token budget、queue age 和 SLO 排序；远程 VLA serving 还受每台机器人 action buffer 的消费速度约束。调度晚于 buffer 耗尽会让控制环停顿，过早生成又会因 observation 过期而浪费。因此 deadline 应来自剩余 action horizon 与网络延迟，异质 fleet 才需要 state-aware batching；同质、低负载场景继续用简单队列更稳妥。
<!-- source-family: arxiv:2608.00337v1; daily: 2026-08-04; semantic-body-binding: action-buffer-aware-vla-serving -->

## 从逐配置压测到校准后的配置搜索

上述决策都依赖“如果这样运行会花多久”的估计；估计又依赖实际部署形态。因此回到更慢的控制环：测量可实现配置、搜索候选、验证上线，再用实际完成纠偏。模型只应减少试错范围，不能把纸面可行直接变成线上 capacity；细化到 operator 或下沉到 device 时，控制面自身也要支付启动和协调成本。

降低压测成本时，先检查代理保留的是**配置选择**，不必要求每次请求的估计都一模一样。三次彼此独立的生成可以一起发；三次调用若后一步要读取前一步，则同样的调用数也有不同的就绪时间、可用并发和等待。把后一种请求按前一种回放，即使模型与总 token 数相同，也可能选中不同的部署配置。[依赖保真的受限代理对照](https://arxiv.org/html/2612.04608v1)用实际校准和未参与选择的工作负载比较选中配置，部分测试组合出现选择退化，另一些没有复现；预设主假设未过，保留依赖的回放也不是全局最优证明。稳定且请求独立时简化 replay 仍可能合算；有反馈链时，应保调用的因果顺序，再验选中配置的实际达标交付，别只对齐单次调用误差。<!-- source-family:SF-2026-ARXIV-2612-04608 -->

在用少量配置实测拟合性能模型前，可以用版本化的接口文档提出第一轮参数范围，再让实测结果纠正后续取样，而不凭语言模型给定最终配置。[LLM4Perf 的受限软件实验](https://arxiv.org/html/2512.16070v1#S3)如此区分猜测、测量与在未采配置上的预测校验。文档没突出一个开关，不说明它在某组合中无效；多个建议模型投票也不等独立测量。应保被剪参数和未采交互的覆盖，绑定上游版本和 workload，并在同测量预算下比较。预测误差变小不等找到最佳配置或端到端净省；至少还需计记录/解析、全部建议和失败实测、重拟合及最终部署验证。支持或净收益不合时，保有代表性的非模型采样、完整关键参数和直接压测，不由代理低误差放行真实容量。<!-- source-family:SF-2025-ARXIV-2512-16070 -->

Routing、placement 与 autoscaling 之前还有一个更慢的决策层：在给定 model、hardware、runtime、
parallelism、KV budget、workload 和 SLO 下，哪些配置值得部署。逐项启动服务并压测最接近真实 silicon，
在配置空间较小时仍是最可信的方案；但框架开关、并行度、chunk size、batch 和 PD 拓扑组合增长后，
穷举的加载与测量成本会变成瓶颈。

更可扩展的路线不是取消 benchmark，而是把它变成校准与验证环节：先测量 versioned primitive/operator
database，再用 iteration model 组合 GEMM、attention、communication 与 memory cost；根据 workload
descriptor、topology 和 SLO 生成候选，筛选 Pareto frontier，最后只对高价值配置做 silicon validation。

```text
manual exhaustive benchmark
-> calibrated primitive database
-> iteration- and queue-aware prediction
-> SLO-constrained candidate / Pareto search
-> version-compatible launch contract
-> targeted silicon validation and rollback
```

Prefill/Decode 分池时，配置器还必须分别估计两侧 service rate，把 KV transfer 修正纳入 TTFT，并以
较慢一侧做 rate matching。它说明 PD 不是固定拓扑选择，而是受 arrival、ISL/OSL、TTFT/TPOT 与
transfer contract 约束的双队列配平。

模型的可靠性取决于 calibration identity。数据库至少要绑定 GPU/driver、runtime/kernel revision、
model/precision、shape range、parallel mapping、workload distribution 与 SLO；任何一项漂移都可能令
推荐失效。Prediction uncertainty、outlier policy、freshness detector、fallback 和 rollback 因而也是
配置系统的一部分。未校准硬件、新 kernel、强 tail-SLO 或 queueing regime 改变时，直接压测仍不可替代。

### 先冻结可实现域，再排序候选计划

分析模型先枚举配置、再预测成本，在编译器、框架和 kernel 能力稳定时是合理的：搜索器可以把硬件时间留给少量候选。但当计划同时跨越 parallelism、schedule、kernel 与训练/推理 phase 时，满足显式 memory 或 topology 约束，不再等于当前工具链真的能生成并启动该计划。

此时搜索必须先定义一个由 emitter 拥有的可实现域：复用正式 code emitter 做 dry-run，记录 buildability 与拒绝原因；再对候选做 launch probe，验证 static check 看不到的 allocator、runtime 与 memory failure；最后把 measured realization tax 回写 cost model，才在可实现域中排序。这样获得的是更少的不可执行“最优解”，代价是 search 与 emitter version 耦合、launch probe 占用真实硬件，且有限探测仍不能证明生产期可行。

新硬件、新 kernel、强 tail-SLO 或跨节点通信尚未校准时，targeted profiling 与保守固定 plan 仍不可替代。训练侧 parallel plan 交给 Ch41，lowering 合法性交给 Ch49；本章只拥有 fleet-level 候选 admission 与 ranking。

### Admission 也可以联合选择 Model、Quantization 与 Placement

Replica 已固定时，scheduler 只需在同构候选中 placement；边缘设备、精度容忍和带宽差异同时出现后，请求真正选择的是 `(model family, size, quantization, device)`。先为 accuracy、latency、resource 与 response size 建立版本化预测，再在 request tolerance、capacity、bandwidth、concurrency 与 deadline 下联合 admission，可以避免把一个质量不满足的快速配置误当可行解。

预测器只是 proposal state，不拥有结果真值。其 identity 必须绑定 query/task slice、model artifact、quantization、device/runtime、measurement window 与 calibration error；调度后还要把 realized quality/latency 回写，触发 drift、fallback 或重新校准。联合搜索扩大了可行空间，也新增 predictor staleness、组合爆炸、deferred-queue starvation 与模型切换成本。Catalog 小、quality contract 固定、tail SLO 强或缺少可靠 per-query evaluator 时，预先认证的少量静态配置仍更容易验证。

对多阶段workflow，质量候选还可以是一组完整模型配置，而非到达时选定唯一最便宜模型：昂贵的输入条件预测先提出能达到目标质量的DAG配置集合，runtime再按当前各engine槽位为就绪stage联合分配，走完一段便删除与已执行prefix不相容的后续配置。[受限Agent-serving分支](https://arxiv.org/html/2511.20975v1#S3)以共享embedding/binary routers、有限beam与look-ahead FIFO保存这种灵活性，但大模型升级近单调只是经验，预测集合不是逐请求正确性证书，绕过阻塞也不独立证明全局公平。离线配置标注/训练、router/搜索、驻留与重校准均付费，所测八卡/特定workflow的容量提高不授任意SLO；集合误判、分布漂移或切换费用超过slack时保预认证静态workflow、原FIFO与保守admission，不把更多可选配置当免费quality-preserving调度。<!-- source-family:SF-2025-ARXIV-2511-20975 -->

检验调度方案的模拟器，也必须保留这条状态反馈链，而不只把请求长度换成平均执行时间。可以按prefill、decode、attention或FFN角色连接完成与传输事件，让scheduler先决定batch，再由kernel/通信模型给出本轮代价，更新KV余量、token进度与下一轮准入。CUDA Graph既改变padding形状又移除launch开销，prefix hit改变待计算块，speculation改变验证与提交进度；若只乘一个静态加速系数，这些变化就不会反馈到排队和抢占。[受限模拟器研究](https://arxiv.org/html/2605.21312v1)将它们放回同一闭环，是为了检验某项调度选择，而不是让模拟替runtime承诺服务。

校准也须跟随影响决策的变量：相同总token数可以有不同请求长度分布，相同MoE容量可以有不同专家负载，权重之外的activation、通信workspace和graph占用也会改变可用KV块数。应分别核算kernel与host开销、通信依赖、容量和整段请求结果，并披露超出profile支持的切片。小集群实测、离线标定和更大集群模拟不是同一级证据；强制acceptance或预定tool延迟也不是实际模型行为。新增profile、模拟与维护费用仍计入选择，CPU开销/后端或流量漂移时回到实机测量、保守余量和已验队列，不用平均误差给尾SLO、所有框架或大规模部署签保证。<!-- source-family:SF-2026-ARXIV-2605-21312 -->

请求分布也可以先进入离线编译的执行图，而不等每轮线上队列再决定所有映射：把microbatch与layer构成带依赖的节点，共同选择microbatch大小、layer分段和chip分配，只在前驱和目标chip都可用时排执行。[Compass首版受限分支](https://arxiv.org/html/2512.06093v1)以两份长度trace搜索/验证静态映射，基因遍历次序不是运行顺序；请求分布、serving形态与预设TP分区变了，就须重新估计，不能自动继承SLO。计算、DRAM和NoP模型的重叠假设须连同权重复用/通信保存，模拟对模拟的小误差不是实硅净收益；原能量求和与reload flag还有局部记号未闭，不补成已验实现。全部profile、population搜索、图/placement存储与真实质量/设备回归都费，平均EDP不代GPU尾时延。流量、数值或硬件失配时，保原已测映射、保守admission和真实队列回归，不由离线找到低成本图批准线上自适应最优或所有请求可交付。
<!-- source-family:SF-2025-ARXIV-2512-06093 -->

### 从线性外推到 Saturation-aware Capacity Model

校准数据库仍需要一个能跨 batch、sequence length 与 parallel configuration 组合观测的模型。最简单的
linear/roofline estimate 在 compute-bound 或未饱和区间足够便宜；但 Decode 的 active-context traffic 会随
batch 与上下文增长逼近 memory-bandwidth ceiling，继续线性外推会误判 TP、replica 和 admission capacity。

更细的模型可以把 Prefill compute、Decode dense compute 与 Attention memory traffic 分开，并用少量实测点拟合
saturation term：

```text
single-point profiling
→ linear / roofline estimate
→ saturation-aware component model
→ memory- and SLO-constrained configuration search
→ online observation, recalibration and silicon canary
```

这里必须分开三个 owner：runtime profiler 拥有带 hardware/model/kernel/workload revision 的 calibration；capacity
planner 选择候选 batch、parallelism 与 replica plan；online scheduler 仍拥有 admission、queue、fairness 与实际
SLO。模型建议不能越权成为 admission truth，实测也不能只用于训练模型后被永久丢弃。

轻量模型减少 profile-everything 的成本，却新增 model-form bias、calibration drift、near-boundary SLO error 与
planner/scheduler control-loop interaction。MoE、异构 GPU、network-heavy PD、quantized kernel 或多租户干扰超出
校准域时，应退回 targeted profiling 和 canary。SLIM 的 Qwen 32B/72B、2/4 张 H100 实验只为这条分解提供
受限机制证据，不证明其预测精度可以跨 runtime 与 workload 外推。
<!-- source-family: arxiv:2607.29575v1; daily: 2026-08-03; semantic-body-binding: decode-saturation-aware-capacity-model -->

同一延迟模型同时供引擎选择本轮batch、供路由比较目标副本，可以减少两层各算一份负担的错位，但还要检查模型中的“容量”是否真正有共同尺度。若延迟写成工作量除吞吐，再加固定开销，而工作量系数与吞吐上限一起拟合，那么将两者同时放大相同倍数，预测时间可以完全不变；拟合误差很小仍不能单独辨认绝对吞吐上限。[一个受限双层方案](https://arxiv.org/html/2509.23384v1#S4)因此只支持把共享的时延、排队工作与KV估计作为路由和batch提案，不能仅凭拟合参数大小比较异构设备的真实容量。跨副本比较还需固定工作量单位、参考测量和有效配置，并用新请求的实际完成持续校准；这些是消费模型时的额外要求，不是高拟合度已经提供的保证。共享预测仍支付测量、后台重拟合、状态上报及陈旧反馈成本，均值目标也不控制每个请求的尾延迟；尺度未定、状态过期或预测越出支持范围时，保留实测容量表、保守队列与本地admission，不让软路由分数承诺尚未释放的物理资源。

<!-- source-family:SF-2025-ARXIV-2509-23384 -->

### Estimate 必须持续与 Observed Runtime State 对账

当配置变化会改变下一轮 batch、KV 驻留或迁移路径时，给每个 request 贴一条固定 service-time 曲线还不够：模拟的 scheduler/memory manager 应先根据当前状态决定本轮工作，再生成对应 operator DAG、KV load/store/transfer 与 collective 依赖，交给执行模拟器结算 contention，完成结果再反馈下一轮决策。否则 routing/cache 策略改变了资源竞争，却仍消费旧时间表，规划器便无法观察自身选择的后果。[LLMServingSim 2.0 v1 §3–4](https://arxiv.org/html/2602.23036v1) 支持这种反馈接口；A6000/H100 的有限校准中，聚合时长误差小于时间序列误差，不能用平均误差认证 tail SLO。Profile 的模型、kernel、batch 与运行身份、GPU/host 的不同 KV 粒度都须绑定，CXL/PIM 分支仍是模拟而非实芯部署。采样 profiling、任务图构建和详细 contention 模拟也有费用；状态或 profile 失配、费用难摊销时，保留较粗容量估计并用真实 trace/shadow 对账，不把可模拟的硬件配置视为生产能力。<!-- source-family:SF-2026-ARXIV-2602-23036 -->

降低profile成本还可先按实际kernel身份建立少量anchor，再只迁移工作量与部署结构。[一条受限serving预测分支](https://arxiv.org/html/2611.04032v1#S3)保留不可随TP缩小的固定step成本，只缩可分的余量，并按真实captured graph阶梯定价；跨节点则先测单节点可行形态，再加回通信、pipeline与host成本。Anchor须共同绑定checkpoint、精度、engine/build、GPU、attention/MoE与graph路径，配置字段相同仍不是kernel trace等价证明；新shape或backend改变实际执行时应重测，不能让宽度公式越过资格检查。

请求级模拟再结算到达、会话thinktime、chunking和prefix/KV淘汰，才能观察同一计划如何改变TTFT、ITL与排队；admission时钟不能冒用户arrival时钟。已覆盖anchor的绝对误差与仅供排序的外推分别报告，平均throughput更准也不认证tail或更换GPU后的SLO。采集须用真实weights、关闭污染长度扫描的prefix复用并记录支持范围；harvest、状态回放、搜索和独立实测全付费。身份、范围或误差不合时，保原profile/较粗保守计划，对短名单重测，而不由模拟排名或精美拟合批准生产容量。<!-- source-family:SF-2026-ARXIV-2611-04032 -->

### Token Drift 改变剩余工作时，要重算队列承诺

Admission 时按预测长度给请求排序，在分布稳定时是便宜的基线；当某类请求的实际输出持续偏离估计，可以把完成后的观测长度与该类基准长度之比做平滑，更新其 bias，再供后续请求的 admission estimate 使用。[受限漂移校正实验](https://arxiv.org/html/2606.02982v1#S2.SS10)把语义类别、估计工作量与 tenant 策略分开，但这不是按当前 Decode 进度持续重排已入队请求：该在线 reclassification/reordering 仍列为未来工作。Estimator 只提交估计，scheduler 才拥有顺序；若要消费当前 request 的 remaining work，还须另验进度 sensor、重排时效与实际 runtime state。

误差变小也不能直接签发尾延迟收益：该实验的输出长度是空白分词代理而非 tokenizer-exact token，bias 开/关对照报告估计误差，SJF 与 FIFO 的延迟比较则均启用 bias，因而未隔离校正本身对尾延迟的贡献。SJF 的整体延迟改善还伴随长请求等待增加和 Premium 服务差异变弱，不能把全局平均排序等同 tenant QoS。校准流量、遥测、状态维护与队列操作均计费，模型或流量漂移时重验长度口径、误差、调度及各租户结果；证据不足或净收益不成立时，保留静态基准、带 aging 的队列、FIFO/EDF 或保守 reservation，不以收敛 bias 代替硬 SLO。

<!-- semantic-body-binding:SF-DRIFTSCHED-TOKEN-DRIFT -->

扩缩容还要区分每个阶段的容量单位，而不只沿用每秒请求数或平均GPU利用率。相同到达请求数可以携带完全不同的输入与输出工作；Prefill消耗输入tokens，网络搬运对应KV，而Decode只有完成请求后才释放该请求持续占用的状态，因此生成速率与状态排空速率不能混用。[TokenScale的受限分支](https://arxiv.org/html/2512.03416v1#S3)按模型/硬件和输入—预测输出长度桶profile阶段容量，再用当前到达与容量的比率提出P/D实例需求；短时突发由预留的一小组可执行受限Prefill的Decoder吸收，避免等待整台新实例初始化。这个缓冲底座、权重驻留、chunk干扰与KV余量仍占资源，不是免费或无冷启动。

长度预测和profile是控制器输入，不是未来工作量或SLO的oracle；同样的生成吞吐，也可能因长请求尚未完成而不能及时回收KV。原评价用模拟的约85%输出桶预测准确率、缓存权重与指定A100/H100和trace，只支持条件性的容量估计/缓冲机制，不能外推任意网络或生产尾延迟。应共同保存长度桶、预测误差、阶段profile、当前队列与真实释放事件，计入profiling、预留GPU、启动和全部排队成本；漂移、KV/网络瓶颈或Decode干扰失配时，保固定分池、保守reservation和明确等待/拒绝，再由实际完成重验容量，而不是由token-rate名称批准无违约扩容。<!-- source-family:SF-2025-ARXIV-2512-03416 -->

控制器提出实例数之后，缩容还要决定何时停止接流量、何时真正回收资源。立即终止在负载平稳、预测余量充足时简洁，但误判后须重新加载并预热。[HeteroScale 的可撤销缩容](https://arxiv.org/html/2508.19559v1#S3.SS6)先将实例从服务发现移除、保留运行，观察 SLO 后才终止。若观察到性能退化，可以重新纳入发现。预调度在同一轮从拓扑树虚拟扣减新分配，也等下一轮按真实集群状态重建容量才重新计入已释放资源。这样做需要支付保留实例的 GPU、权重与观察期成本；发现状态、在途请求与实际释放仍须分别确认。作者在有限模型流量下比较扩缩容信号，子集群的实施细节未展开。负载或拓扑误判、请求排空与释放信号不可核实时，沿保守留池及显式交接执行。<!-- source-family:SF-2025-ARXIV-2508-19559 -->

副本不再接流量，不等于它的指标历史会自动释放。按查询做窗口裁剪对仍活跃的副本简单，但退场后若再无读者，旧记录可能留下。[Ray Serve 2.20.0 的 handle 侧采样修补](https://github.com/ray-project/ray/pull/44877)在写入周期按回看窗回收过期样本和不再刷新的 key；仍有在途请求的副本可以继续采样。用副本反复增减的测试分别核对退场记录、仍有在途请求的记录和清理工作量，不把周期清扫当成硬内存上限，也不据此推断扩缩容策略或指标含义改变。<!-- source-family:SF-2024-RAY-44877 -->

### 目标权重也属于慢时标控制状态

多目标权重还可以变成跨 epoch 的协商状态，而不每次只求一个固定加权分数：各单目标 actor 先提出计划，critic 对混合计划给出效用 proposal，再经有限 refinement 与投影；带边界的资本状态决定各方后续影响，超过阈值的反对才把计划拉回己方提案。[MARLIN 的受限仿真](https://arxiv.org/html/2605.13496v1)支持比较这种慢时间尺度控制分支，不使资本成为公平性或真实效用，更不证明 Nash、个体理性或任意混合计划可行。Reward 方向、归一化、离散映射与 veto 后约束未闭时，不照搬完整执行 recipe；最终请求仍由实际 admission 与 runtime 资格决定。其 trace 只提供到达 pattern，能源/碳水和所谓 TTFT 来自模拟/profile；将总执行时间除输出 token 数不能替代 prefill、排队及逐请求尾延迟。不同单目标配置的收益不能拼成一次同时达标，Balanced 在延迟/碳项还可弱于对照；候选、critic、模拟、预测和迁移/装载全费也未由较高 Pareto proxy 抹去。模型、freshness、真实 SLO 或总预算不通过时，保留固定可解释权重、保守余量与原 admission，不让协商同意替用户 deadline 或物理资源验收。<!-- source-family:SF-2026-ARXIV-2605-13496 -->

### 重调度触发与计划算法要作为一对策略验收

固定周期或负载阈值配合一个稳定 planner，在工作负载和设备变化缓慢时最易诊断。但连续服务不会在求解和迁移时暂停：求得更好的计划，可能已经让旧计划多服务了一段失配负载；更频繁地重算，又可能把时间消耗在求解和重配置上。因此可把策略接口拆成共享同一 workload、设备与当前计划快照的两个函数：`should_reschedule(ctx)` 决定何时值得重算，`schedule(ctx)` 提出新计划。二者应联合比较旧计划继续执行的失配成本、真实求解时间、迁移成本和新计划服务成本，而不是各自优化触发准确率或单次计划质量。

一条实验性分支允许控制面异步搜索这对函数的代码：从有界运行轨迹窗口回放候选，实际计时调度函数，用服务与迁移模型估计其余成本，并将各项成本而不只是总分反馈给下一轮搜索。候选代码和正在执行的计划是两种状态；新代码在下一个监控点替换，只改变后续触发与求解，不等于立即取消在途计划或迁移其 KV。执行面的计划提交、状态交接与容量否决仍由原 owner 负责，平台章继续拥有代码 artifact 的发布与回滚责任。

搜索得到的策略受 trace 窗口、成本模型、生成器和计算预算约束。短窗口易追随瞬时噪声，长窗口可能掩盖新 regime；候选 timeout 只能限制计算或丢弃坏 fitness，不能证明资源安全、租户公平或发布正确性。这里的原始证据是 [Autopoiesis 的受限实现与评价](https://arxiv.org/html/2604.07144v1)，包括其 roofline 回放模型与合成波动增强的特定集群轨迹，不构成任意生产 tail-SLO 保证。稳定负载、无可信回放模型、生成成本高或代码尚未通过独立准入时，固定触发器和经过验证的 planner 仍是更合适的路径。

<!-- source-family:SF-2026-ARXIV-2604-07144 -->

### 弹性粒度从 Model Replica 下沉到 Operator DAG

Model-level autoscaling 把完整模型副本作为最小单位。它容易定义 readiness、failure isolation 与 rollback，也适合
operator latency 相近、traffic 变化慢或极低延迟 megakernel；但它把 attention、linear/expert、normalization 等
operator 的异质 sensitivity 绑定在一起。短序列可能由 linear/expert path 主导，长上下文转而由 attention 主导，
统一复制整图会同时扩容非瓶颈 operator，并承担整份 weights 与 engine control-plane startup。

扩容若仍以完整副本为单位，应比较「等待本地」与「在空闲远端加载」各自何时能接单，而不是仅按 checkpoint 是否在本地排序。[ServerlessLLM 的受限对照](https://arxiv.org/html/2401.14351v1#S6)把实际可读的存储层、I/O 排队和加载时间纳入放置；若还要交接在途请求，目标副本就绪后可用已生成前缀重算 KV 并追齐源端进度，另计重算和交接等待，不等于直接复制 KV。缓存位置未必抵过排队；不能可靠重建前缀或迁移代价过高时，保暖副本或原路径服务。这是完整副本的接单决策，不是下面的临时分层流水。<!-- source-family:SF-2024-ARXIV-2401-14351 -->

即使无需扩容，模型已在主存、函数已经保活，也还有逐请求的放置选择：权重已在空闲卡就直接执行；只在繁忙卡上有副本时，链路和目标显存允许才把权重传到空闲卡。在 [FaaSwap 的单节点 GPU 池](https://arxiv.org/html/2306.03622v1#S5.SS3)中，没有设备副本才从主存装入；优先选择共享 PCIe 路径上邻卡未在换入的目标，其次选邻卡只在换入低开销模型的目标。驱逐也会改变下次请求的可选路径：优先保留仅剩一份、且经 PCIe 流水换入相对无换入执行开销高的设备副本，同一优先级先逐出最久未使用者。该策略不迁移已在执行的请求或 KV；对应权重组实际装入后，计算才能读取，放置不等于就绪。已预热的 V100 试验中，共享链路并发换入对不同模型的影响不一；队列、主存副本、pinned staging、跨卡副本并存及传输都要计入。链路忙或热点稳定时，保暖副本、本地排队和经验证的主存装入仍是合理选择，不能从命中率推通用 SLO。<!-- source-family:SF-2023-ARXIV-2306-03622 -->

完整副本仍是稳定服务的单位，但加载完成不一定要等到每个接收节点都持有完整参数。[λScale 的受限冷启动路径](https://arxiv.org/html/2502.09922v1#S4)用高速 RDMA 分发互补层块，一组节点的就绪层合起来覆盖整模型时，先用临时流水执行；缺层不能开始，也不把单个接收节点当完整副本。随后若节点已有完整模型，可让它在本地运行；切换在途请求时，原设计用已生成前缀重算 KV，省多对多搬运但不免重复计算。源节点带宽、临时流水的 activation 流量、bubble 和重算都要计入。部署稳定、链路慢或临时链缺段时，等完整副本就绪或保暖池仍是合理基线；局部冷启收益不是所有负载的尾延迟保证。<!-- source-family:SF-2025-ARXIV-2502-09922 -->

从临时流水切回完整副本，另一条分支是迁移而非重算。[ParaServe v1 §4–6](https://arxiv.org/html/2502.15524v1#S6)先并行加载不同层块，由一组已具备完整执行路径的 worker 接单；权重补齐后，调度器停止提交旧组的新计算批，等飞行中的批次返回，再按 cache block manager 的记录把**仍未结束的请求**所用分层 KV 汇聚到留任 worker。这不是等所有请求自然完成，也不是文件挂载就具备本地接单资格。已有 KV 可兼容且前缀长时，迁移可省去重放；它需要目的端预留，并承担暂停、汇聚带宽和状态交接。链路忙、状态不兼容或重算更便宜时，仍可保留原组、重算前缀或等待完整副本。<!-- source-family:SF-2025-ARXIV-2502-15524 -->

固定的 Prefill/Decode、Attention/FFN 拆分先暴露了大阶段的独立 service rate。再向下推进一层，可把运行模型看成
有状态 operator DAG：保留最小完整 base replicas，额外 capacity 只复制当前 critical path 上的 bottleneck operators，
并联合决定 batch、parallelism、replica count 与 physical placement。

```text
monolithic model replica
→ stage-level disaggregation
→ consecutive layer-segment replication
→ boundary activation scatter / gather
→ partitioned KV migration
→ scheduler topology transition
→ workload-profiled operator DAG
→ critical-path capacity adjustment
→ interference / locality-aware placement
→ runtime validation against end-to-end SLO
```

Layer-segment replication 是 stage 与任意 operator DAG 之间的一条中间分支。Controller 先选择可行的
per-layer replication configuration；scheduler 把 sub-batch 分散到连续 layer segments 的 replicas，跨边界
交换 activations，并在配置切换时重新分配受影响的 KV partitions。这说明细粒度 elasticity 不是“多启动几个
kernel”，而是同时迁移 compute ownership、KV ownership 与 activation data flow。

论文 v1 到此只定义了 configuration transition 与 scheduler topology update，没有定义 atomic publish、route
version 或“state transfer + SLO check 后提交”的协议。后者是本书从生产 correctness 推导出的补全责任：真实
系统必须给配置分配 identity，并防止尚未完成权重/KV 转移的 topology 被新请求观察；但不能把这项工程要求
写成该论文已经实现或证明的机制。

细粒度并不会自动节省 GPU。Operator profiles 必须绑定 model、kernel、precision、batch/sequence range、SM share
与 fabric；colocation 会产生 SM/HBM/interconnect interference，分开放置又增加 activation transfer。Logical plan
只有在映射到实际 topology 后仍满足 TTFT/TPOT 才能发布。Scale-down 还需证明 queue 稳定，scale-up 需等待新
operator ready；resharding 因 weight redistribution 通常比增加 replica 更重。

当前可见证据只在四张 NVLink 互联 H20、Nano-vLLM 原型和若干 Qwen3 模型上验证了该分支；precision、
trace 中完整长度分布、request concurrency 与公开实现 commit 均未披露。PCIe/Ethernet fabric、异构设备、
partial failure recovery 与任意 graph 划分仍未被证明。因此在需求平稳、fabric 较慢、模型难以整齐切分或
故障恢复成本占主导时，完整 model replica 仍是更可验证的单元。

另一种模块放置的分叉是复制与迁移。复制后保留原模块，可给同一计算位置增容；迁移则在目标就绪后释放旧模块，目标不是增加该模块的稳态副本数。[受限模块放置分支](https://arxiv.org/html/2507.18006v1#S3)可重定向模块输入和结果，整层迁移时另决定关联 KV 是否一起移动。权重、在途序列状态与路由提交是三件事；若不迁 KV，仍需明确请求在哪执行或怎样排空旧状态。分别验复制后的持续驻留与迁移期间的目的端预留、双驻留、传输和回滚；无法守住在途一致性或端到端预算时，保留旧路由、分批排空或完整副本。不由模块字节或局部迁移计时批准在线无暂停和原子切换。

<!-- source-family:SF-2025-ARXIV-2507-18006 -->

这条路线把快速 elasticity 换成更多 ownership：谁版本化 profile，谁拥有 operator replica registry，谁对 route
中的 partial failure、backpressure、fairness 与 stale plan 负责。Ultra-low-latency fused path、低 QPS、小模型、
operator heterogeneity 很弱或 multi-tenant interference 未建模时，完整模型副本仍是更好的故障域。Operator-level
elasticity 是 stage disaggregation 的继续细化，不是无条件的下一代替代。

### Operator-level Disaggregation 需要 Planner 与 Runtime 分权

模型/Stage 级 placement 简单但粒度粗；把调度下沉到 operator DAG 可以独立摆放计算与状态密集节点，却使 topology、state transfer 与 commit 成为 runtime responsibility。Planner 只提交基于当前 cost model 的 placement proposal，runtime 必须用实时链路与迁移结果确认；拓扑漂移或 transfer 超界时回退 stage/model-level placement。<!-- source-family:SF-2026-ARXIV-2609-14237 -->

### GPU 调度之前，Host Control Plane 也要有容量合同

多 GPU 推理常把 CPU 当作近似免费的发射器；host 线程、tokenization、collective progress 和进程间状态广播充足时，这个抽象确实成立。但 GPU kernel 缩短、卡数增加或 Agent 前后处理变重后，CPU run queue、launch delay 与 collective progress 会直接制造 GPU idle。此时 scheduler 不能只看 HBM 和 GPU utilization，还必须为每个 replica/phase 记录 host-core affinity、launch queue、tokenization budget、shared-memory channel 与 progress-thread reservation：

```text
request stage + GPU execution plan
→ host work and launch/progress budget
→ CPU affinity / isolation / queue admission
→ GPU kernel and collective submission
→ attribute GPU idle back to host or device cause
```

增加 CPU 或隔离核心只在 host path 已成为 critical path 时有效；它会提高成本、降低 consolidation，并可能把瓶颈移回 GPU、NUMA 或 fabric。薄 host path、GPU 本就饱和或异步 runtime 已能覆盖 launch 时，原来的 GPU-first capacity model 仍成立。`arXiv:2603.22774v1` 的证据只覆盖 §IV、§V 与 §VI-C 的多 GPU workload 和 CPU bottleneck characterization，不证明任意模型、拓扑或 CPU 配比的通用收益。<!-- source-family:SF-2026-ARXIV-2603-22774 -->

统一内存设备上，CPU 检索还可能与 GPU 生成争同一 memory 带宽，而不是仅让 kernel 发射线程排队。可按离线校准的 prefill/decode caps 控制新检索 admission，并分别记录获准检索调用与仍在运行的 active work；非抢占的检索调用获准后仍须 drain，关闭 gate 不会立即消除争用。[PhaseGate 的受限对照](https://arxiv.org/html/2610.04537v1)中，同 caps 的定时 gate 不能替 phase alignment，decode 切换仍有可测 drain 和短暂 active 超限；high-admission 比例也不等 active-work 超限比例。证据为 M4 等设备上的固定 token 合成 LLM trace 与独立 CPU 检索吞吐，不是端到端 RAG，也未验检索排队尾延迟。Phase信号、调度、检索等待及全部生成费用应一起计入；转换不可信、drain太长或真实SLO未过时保留核心隔离、保守检索caps与独立容量，不由 admission gate 签发硬带宽或E2E保证。<!-- source-family:SF-2026-ARXIV-2610-04537 -->

诊断也必须沿 request lifecycle 逐层下钻，而不是从宏观退化直接归因 GPU kernel。Host co-tenant 让 scheduler、
batch construction 或 submission thread 失去 CPU 后，GPU 可能收到更少、更小的工作；此时 kernel latency 甚至下降，
而 TTFT、TPOT 与 throughput 已严重恶化。Evidence Plane 应先比较 queue、scheduler step、batch construction、
model execute 与 forward 的分位数，再用 OS run-queue、affinity、NUMA 和 GPU timeline 验证因果；CUDA counter 只能
说明 device 端现象，不能替代服务阶段证据。

隔离 core、绑定 NUMA 或临时提升关键线程优先级都应由测量驱动的 controller 在最小权限、有限租期内提交，并保留
co-tenant utility、调度权限和回退记录。`arXiv:2609.05425v1` 在单机多 GPU 服务器上以单 GPU vLLM/SGLang
实例、三类约 7B/8B 模型和指定 CPU 背景负载支持这种分层诊断；它报告的强相关、干扰幅度和 selector 结果绑定
作者 workload、root/cgroup/RT 权限及 tracing 配置，不证明多租户生产环境可安全复用阈值。缺少权限、trace 成本
过高或 host 不是瓶颈时，普通 affinity、容量 headroom 与 GPU-first 调度仍应保留。

<!-- source-family:SF-2026-ARXIV-2609-05425 -->

在 host 隔离仍不足、且模型和执行图可驻留 device 时，还可以改变控制权的放置，而不只是增加 CPU 配额：host 只负责启动时加载模型、捕获图；DPU 上的 ARM cores 处理 HTTP、tokenization 与网络传输；GPU persistent scheduler 通过 RDMA ring 接收请求，拥有 continuous batching、KV 管理、图选择及生成状态发布。这里是移除 server-host CPU 的稳态往返，不是“系统没有 CPU”，也不同于仅让 GPU 执行 host 已决定的 operator descriptor。长运行还须处理 device launch 的有限额度，保留 request/KV/ring 状态并切换调度图实例，而不能假定一次 persistent launch 永远涵盖所有运行约束。<!-- source-family:SF-2026-ARXIV-2604-07609 -->

这条路径减少 host 干扰暴露，却占用 GPU 控制资源，并把队列、RDMA 可见性、设备图生命周期与 DPU 容量变成新的故障和兼容边界。作者单 GPU H100/BlueField-3、FP16、ShareGPT 四模型实验支持其实现分支；为了比较，chunked prefill、prefix caching 与 CPU offloading 均被禁用，多 GPU 扩展仍是未来工作，不能据此宣称完整 serving 功能下普遍更优。需要动态执行图、host offload、多设备控制或缺少兼容 SmartNIC 时，host-owned scheduler 配合容量预算和隔离仍更直接；迁移控制权应以端到端 tail latency 和已支持功能验收，而不是仅凭 kernel launch 时间。

单机 host bottleneck 被控制后，扩展到批调度 HPC 的下一重压力是 **serving control plane 自身的复杂度**。按完整模型副本
扩展 data plane 在节点少时直接可靠，但若每次 actor announcement 都让每个 proxy 重新解析全部 replica，控制状态会形成
近似 `replica × replica` 的发现开销；所有 streaming response 再汇聚到单一 head endpoint，数据面即使继续扩容，入口也会
先饱和。Scheduler 因而必须分别拥有 replica discovery、head/endpoint capacity、stream/non-stream path 与 bring-up deadline，
MPI 或批调度器只负责节点集合和启动，不应被误当作健康的 serving control plane。

把启动热路径交给 MPI、延长 actor timeout 或增加 endpoint shard 可以恢复特定规模，却增加 rank failure sensitivity、
生命周期分裂和运维状态；小规模、弹性强或故障频繁的集群仍适合原生 actor/control-plane 路径。`arXiv:2609.10812v1`
在 Aurora 256 节点达到约 27.1k QPS 的 non-streaming 结果，同时观察到单 HAProxy streaming 路径约 4.7k QPS 平台期、
控制面调用增长和 512 节点启动失败；这些数字只属于其 Ray/vLLM fork、Llama-3-8B、PVC、ShareGPT 与披露 SLO，不能外推
为任意 HPC 或生产集群的容量保证。

<!-- source-family:SF-2026-ARXIV-2609-10812 -->

<a id="trade-off"></a>

## 功率与热状态：Capacity 还随时间变化

容量计划不仅受 GPU 数和 HBM 限制，也受供电与散热包络限制。功率是当前可调的执行条件，热状态却累积过去动作的影响；同一个 batch 在不同热历史下可能经历不同频率和完成时间。因此要把快时标的调频/微批与慢时标的冷却、地点和容量配置区分开，并让硬件保护始终保有否决权。

### Power Envelope 也要按推理阶段分配

固定功率上限在 workload 稳定、供电边界严格时最可预测；Prefill、reasoning 与 answer Decode 的 compute/memory/KV 压力不同，同一 cap 会在某阶段浪费 headroom、在另一阶段破坏 SLO。Scheduler 可把瞬时 power authority 与 latency/throughput budget 共同分到各阶段，并保留 power-gating、降级或 priority shedding 的 fail-safe。在线调节用 profile drift、控制延迟与跨请求干扰换取能效，不能以平均能耗替代 instantaneous envelope。`arXiv:2608.21719v1` 的 SGLang 与 production-trace 结果只支持披露 GPU、grid 和 Flex-SLO 条件，不证明其他硬件或负载有同样收益。

<!-- source-family:SF-2026-ARXIV-2608-21719 -->

频率控制还会改变路由的代价曲线：同一Decode实例增加一个请求，可能跨过kernel的批边界或触发升频，因此最少请求或均匀分流未必最省能。一条受限分支按各频率校准请求数、KV长度与单轮时间，在有积压时使用高频，无积压时选择预测能满足该阶段剩余预算的候选频率；路由再模拟新增请求后的状态，允许有限不对称来避开升频边界，而不是让路由与调频各自优化。[VoltanaLLM的受限对照](https://arxiv.org/html/2509.04827v1)只对Decode执行这种路由，Prefill仍轮询，预测可行不等实际尾延迟或联合SLO保证；最低频也不天然最省总能量。Profile、状态通信、控制进程、频率切换与排队都应计费，不能只结算GPU计量的Joules；预测漂移、拥塞或频率生效延迟失配时，恢复已校准固定频率、普通负载路由与保守admission，最高频也不能替过载拒绝或容量扩展。
<!-- source-family:SF-2025-ARXIV-2509-04827 -->

频率作为控制量时，还应核实设备是否把计算时钟与内存时钟分别暴露：只把其中一项固定为最大，再扫描另一项，会漏掉二者共同决定的能量—时延可行集合。可先按设备、模型和实际可用的双频组合校准功率与服务时间，再在真实deadline下选候选；[有限端侧DNN对照](https://arxiv.org/html/2509.17970v1)支持这条画像接口，不证明由单轴拟合得到的可分离模型在整个网格成立，时间模型局部凸也不使能量乘积或离散卸载选择自动全局最优。可用频率范围很窄或deadline贴近最短服务时间时，联合选择的收益会缩小，甚至不如原policy；device传输能量更不等完整edge服务能量，返回、排队和server计算不能消失。双频画像、电源与热态测量、切换、通信及端到端质量/时限回归均计费；候选须绑定画像版本和计量边界，漂移或无可行点时保留已验固定频率/本地或edge基线与保守拒绝，不由设备平均节能签发LLM通用收益或硬SLO。

<!-- source-family:SF-2025-ARXIV-2509-17970 -->

Operating point也应随真正执行的阶段绑定，而不让CPU、GPU和内存各自追局部利用率：在共享移动SoC上，一侧等待另一侧时的高频可能只增加能耗，Prefill与Decode又有不同瓶颈。可先为模型/长度桶和阶段离线测量CPU–GPU频点，再在runtime阶段边界应用已验组合；[FUSE的受限移动测量](https://arxiv.org/html/2507.02135v1#S6)据此用profile换协同调频，不是无需profile的在线全局最优器，原搜索也不代表任意三频联合优化。频点、governor/设备、模型精度与相位必须共同绑定，设备直流能耗与服务排队分账；无队列的阶段TTFT/TPOT改善不能给并发SLO签字。Profile、切频和完整请求及独立热/质量回归均计费，热漂移、输入分布或设备失配时保默认已验governor、保守频点和硬保护，不由局部省电批准任意负载同延迟。<!-- source-family:SF-2025-ARXIV-2507-02135 -->

### Thermal Headroom 是带时间常数的 Capacity

只把 GPU 温度当作越界告警，在散热余量稳定、功率变化缓慢时简单可靠；机箱级液冷和突发 LLM workload 同时存在后，coolant 与器件的热惯性会让“当前温度安全”和“未来仍能完成”成为两个不同命题。调度器可以把经过校准的 thermal state 转成有限 heat budget，并与延迟、KV 和 compute budget 一起检查：

```text
sensor history + cooling / chassis identity
→ calibrated power, heat and service-time estimate
→ thermal-state transition under candidate action
→ choose admission, micro-batch, DVFS and placement
→ hard temperature / SLO verification
→ commit | degrade | reject | emergency fallback
```

传感器和 thermal model 只提供 estimate；scheduler 拥有候选 operating point，runtime 拥有实际 queue/batch，硬件保护与站点 policy 始终拥有温度上限和 emergency action。热惯性可以把暂时未使用的散热能力转为吞吐或能效机会，却新增 site-specific calibration、sensor freshness、控制延迟与振荡风险。低估热积累会造成 throttle 或 SLO 违约，过度保守则长期浪费 capacity；遥测失真、模型漂移或安全 envelope 不明确时，应回退固定 power cap、保守 admission 和硬件 fail-safe。

HeatCache 的 exact-v1 §3 支持 reduced-order RC heat budget、job-level electrical-regularized predictor 及 batch/DVFS/placement 的联合 controller；§4 的节能和 SLO 数字只属于其 4×RTX 4090、单 chassis AIO、给定模型与负载。Appendix C 不覆盖 rack-scale、多租户、HVAC 联合控制或其他冷却技术；这里因此只吸收“thermal inertia 进入 versioned scheduling state”的机制，不外推作者收益。<!-- source-family:SF-2026-ARXIV-2609-12449 -->

若冷却系统本身也可控，thermal headroom 还须区分站点的慢 actuator 与 compute 的快执行权：较慢的 workload forecast 与 TP/pool 配置先给出容量和耗电计划，冷却控制调整供气温度/流量，runtime 再按实际 job class 执行 DVFS。两者协同的对象是带周期与可行域的计划，不是让负载预测替硬件签发温度保证；compute 与 cooling 分账还须加入 forecast/controller、TP 重配置、KV/通信状态转换和启停费用。[有限 V100/Llama2 对照与 trace simulation](https://arxiv.org/html/2601.08113v1)不覆盖任意站点，平均 latency 改善不是 P99/SLO，原温度边界口径也不作可执行 recipe。Forecast 失配、控制响应滞后或转换成本不能闭合时，冻结冷却/并行配置，回退站点固定安全设置、保守 power cap/admission 与独立硬保护，而不是让两个优化器互相放宽安全余量。<!-- source-family:SF-2026-ARXIV-2601-08113 -->

### Thermal Schedule 要同时控制 Cooling、Frequency 与 Microbatch

固定 cooling 和 GPU frequency 易运营，但浪费随时间变化的 thermal headroom。带 thermal dynamics 的 scheduler 可联合选择 cooling setpoint、GPU frequency 与 microbatch，把 SLO slack、model revision 和温度状态交给同一 owner；收益要扣除 calibration、控制延迟与能耗。模型漂移或温度预测失准时，应回退固定 cooling/DVFS 和保守 admission。<!-- source-family:SF-2026-ARXIV-2609-15230 -->

多地点部署还要把“少用电”与“少增排”分开：同一能量在不同地点和时段有不同的locational marginal emission。一个条件分支先在较慢时钟上，根据预测负载、请求长短分区、GPU/TP工作模式与地点容量选worker计划，再在快时钟调频和按预计剩余服务时间计算laxity。内部紧迫性窗口是调度代理，不是用户SLO本身；预测输出长度、服务profile和电网信号都必须绑定计划，不能用平均能耗最优替逐请求完成验收。

快层控制也有反向收益：[FREESH的受限对照](https://arxiv.org/html/2511.00807v1)中，低争用时LLF抢占与调度开销反而使FCFS更省能、违约更少，较高负载才有缓解拥塞的价值；提高频率可改善延迟，却可能增加能源费用。慢层一天模拟、有限时段的实测和假定多地点不能拼成真实跨地域生产保证，LME估计也不是完整生命周期碳核算。预测、profile、优化求解、调频和迁移/抢占都计费；负载轻、预测失准或全路径SLO不能验收时，保留FCFS、固定TP/频率与保守容量，而不是让更多控制旋钮自动接管服务。<!-- source-family:SF-2025-ARXIV-2511-00807 -->

## 工程实践中的观测

性能剖析也应按决策顺序获取证据。先用低成本 counters 判断瓶颈属于 queue、compute、memory、communication 还是 host control，再只对会改变 placement/admission 的分支启用昂贵 trace 或 microbenchmark；一次性全量 profiling 容易让观测开销改变原 workload。Profiler 只缩小候选，不直接拥有调度权，最终决定仍需在相同 workload identity 下复测。<!-- semantic-body-binding:SF-2026-ARXIV-2608-19659 -->

推理调度不能靠感觉优化，需要观测指标：

- request queue time
- TTFT
- TPOT
- tokens/sec
- batch occupancy
- KV memory usage
- block fragmentation / reuse rate
- Prefill / Decode worker utilization
- rejection / acceptance rate for speculative decoding
- accepted tokens per verification position / target-step
- cache hit rate for prefix reuse
- admission rejection reason and predicted cost
- preemption/recompute/offload counts
- routing decision and KV-transfer time
- SLO attainment / goodput by tenant and workload class

没有这些指标，系统只会看到“慢”，但不知道慢在 compute、memory、queue、network 还是 scheduler。

## 能力生产与能力交付不能互相替代

回看 Part I～IV，推理 scheduler 接收的是上游已经定义好的 contract：

```text
Part I   capability / reliability / governance boundary
Part II  token, model, logits, KV and sampling semantics
Part IV data, objective, adapter and deployment artifact identity
Part V  request state, memory, execution and SLO decisions
```

调度可以选择何时、在哪里执行 token work，不能修复训练分布、Reward Model、
chat template 或 artifact conversion 的错误；Sampling 和 speculative
verification 也不能创造 checkpoint 中不存在的能力。反过来，训练 loss 或
checkpoint 正确也不能证明在线 TTFT、TPOT、fairness 和 cost 达标。

训练 `TP/PP/CP/EP` layout 与推理 `TP/PP/EP` layout 是两个映射问题，通过
global tensor identity 和 conversion validation 连接，而不是直接继承。
Tokenizer、adapter、quantization 和 KV layout 则共同形成 request/cache
identity。Part VI 要治理的正是这些跨层契约，而不是用 Kubernetes 对其进行
重新定义。

### 条件化机制分支与共存边界

回看各节，分支是否成立取决于它新增的状态能否被可靠观测、估计和提交。实验限制已随具体机制就近说明，章末 Review notes 只补来源与审阅记录；不能因控制面看见了一个分数，就把预测、资源准备与执行完成合成同一事实。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-25467:start -->
在线编排不能把请求与资源需求拆成两个独立队列；orchestrator 应共同维护请求—资源耦合、admission、降级与 SLO slack。预测误差会造成错误拒绝或过载，因此 hard cap、aging 和保守 fallback 仍需独立存在。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-25467:end -->

## 本章在知识树中的位置

```text
Prefill / Decode
→ KV Cache
→ Batching / PagedAttention / Speculative Decoding / SGLang
→ PD 分离
→ 推理调度
→ GPU Scheduler / Cost / Observability
```

推理调度把 Part V 和 Part VI 平台治理连接起来。

这里的边界必须保持清楚：本章调度 token-generation process；第63～65章的 GPU/Kubernetes schedulers 调度 Pod、gang、queue 和 cluster resources。前者的毫秒级 state 不应直接塞进后者，二者通过 metrics、resource requests、autoscaling 和 topology contract 连接。

## 从机制演进到系统设计

推理调度从 FIFO/静态 batch 演进到持续观察 token progress、KV residency、runtime drift 与 SLO slack；Agent 和多模态 workload 又把 owner 上移到 conversation 或 workflow DAG。scheduler 不再只决定“下一个请求”，还要权衡 critical path、prefix reuse、movement、thinking budget、thermal/energy 与 fairness。

更丰富的 state 可以改善 makespan 和资源利用率，却增加预测误差、饥饿、tenant interference 和控制面成本。真实 queue/page/completion state 仍由 runtime 拥有，workflow 只提供 dependency hint；估计失准时回退 aging、EDF、FIFO 或保守 admission。局部 prefix hit、平均 throughput 或单请求 latency都不能单独成为全局目标。

## 自检问题

1. 为什么 LLM 调度不能只看 request count？
2. KV Cache 如何改变 admission control？
3. Continuous Batching 为什么要求 iteration-level scheduling？
4. Speculative Decoding 会给调度器增加什么状态？
5. Routing、placement 与 autoscaling 的时间尺度有什么不同？
6. 为什么 early rejection 有时优于接受后超时？
7. 推理 scheduler 与 Part VI GPU scheduler 的对象分别是什么？
8. 为什么推理调度必须和 observability 一起设计？
9. Operator-level elasticity 相比完整模型副本增加了哪些 profile、placement、failure 与 fairness 状态？

## 小结

Part V 最终把 inference 还原为一个受状态与约束驱动的调度系统。模型结构定义每步计算，KV Cache 定义 request memory，runtime mechanisms 改变可执行 work，Serving engines 管理单个执行域，Dynamo/KServe LLM 扩展到分布式控制面。弹性粒度可以从完整模型副本下沉到阶段乃至 operator DAG，但每次细化都会把更多 profile、interference、routing 与 failure state 带入控制面。

推理调度负责在这些机制之上兑现 SLO，而不是让某个局部指标最大化。下一部分进入 AI Infrastructure，继续讨论模型、服务和 GPU capability 怎样被平台统一治理。

这也给出了向[第 57 章 AI Platform](../part-06-ai-infrastructure/57-what-is-ai-platform.md)的交接：毫秒级的 request、token 与 KV 决策留在服务执行域，平台稳定模型产物、租户、资源和服务版本的身份，并用 evidence 驱动准入、回滚与容量治理。它们通过合同相连，而不是把所有时间尺度塞进一个全局队列。

## Review notes

- [Daily 2023-06-08](../../papers/2023/06/08/README.md#4-证据与知识整合)：FaaSwap v1 §§4.3、5.3–5.4、7 支持请求放置与权重副本驱逐联动；不采 KV 迁移或通用时延结论，未核实际实现或复现。

- `SF-2024-RAY-2-10-0-ROUTER-BACKPRESSURE`：固定 [local queue guard](https://github.com/ray-project/ray/blob/ray-2.10.0/python/ray/serve/_private/router.py#L87-L116) 和 [分配路径](https://github.com/ray-project/ray/blob/ray-2.10.0/python/ray/serve/_private/router.py#L451-L493)；只采用待分配计数的作用域和归还时点，不推全局配额、默认限流或尾延迟。[2024-W12 原件与周审](../../papers/2024/weekly/2024-W12/README.md)。

- `SF-2024-RAY-44877` — [W18 确版证据](../../papers/2024/weekly/2024-W18/_sources/FIRST_PASS.md#首批校准与代表排除)、[Ray 2.20.0 记录入口](https://github.com/ray-project/ray/blob/ray-2.20.0/python/ray/serve/_private/router.py#L267-L289)及[回收函数](https://github.com/ray-project/ray/blob/ray-2.20.0/python/ray/serve/_private/metrics_utils.py#L139-L166)。只采用 handle 侧写入周期与退场副本历史的回收边界；不推控制器决策、硬内存上限或性能收益。未运行历史回归。

- `SF-2025-FLASHINFER-728` — [W05](../../papers/2025/weekly/2025-W05/README.md#4-证据与知识整合)；[精确 diff](https://github.com/flashinfer-ai/flashinfer/pull/728.diff)、[`v0.2.0.post2` 试算](https://github.com/flashinfer-ai/flashinfer/blob/v0.2.0.post2/include/flashinfer/attention/scheduler.cuh#L98-L108)、[任务构造](https://github.com/flashinfer-ai/flashinfer/blob/v0.2.0.post2/include/flashinfer/attention/scheduler.cuh#L504-L535)及[paged prefill 区间](https://github.com/flashinfer-ai/flashinfer/blob/v0.2.0.post2/include/flashinfer/attention/prefill.cuh#L1858-L1866)。采纳空 KV 的占位计数与读取边界；不推广到其他 backend、decode 或性能收益。仅静态核对，未运行 GPU 或混批实验；写后独立复核另记。

- `SF-2025-ARXIV-2501-14312` — [Daily 2025-01-28](../../papers/2025/01/28/README.md)，[精确 v1](https://arxiv.org/html/2501.14312v1#S4) §3–4/算法 1/定理 4.1、§6。只采用单 worker 上的客户额度与前缀排序分责；不推广为跨副本合同、墙钟公平或通用性能，未复现。

- `SF-2025-ARXIV-2501-12689` — [Daily 2025-01-24](../../papers/2025/01/24/README.md)，[EchoLM 精确 v1](https://arxiv.org/html/2501.12689v1#S4) §4.1–4.3、§6。采用请求级示例构造与路由的分责，不采用后续版本标题、性能倍数、跨租户复用或生产质量保证；未复现。

- `SF-2026-ARXIV-2601-01712` — [RelayGR 精确 v1](https://arxiv.org/html/2601.01712v1#S3)，2026-W02；§2.3／§3.1–3.4、§4。采用稳定前缀的提前计算、消费前驻留与算力分账，以及晚到请求的同位与本地失配回退。只保具名排序负载的边界，不采跨机一致性、任意硬件/负载的 SLO 或性能倍数；未运行制品或复现。

- `SF-2026-ARXIV-2611-14969` — Daily 2026-11-14（Nov13 窗）；exact-v1 §3–6、Algorithm 1、§C.3 仅采用不可抢占阶段派发与预计更早截止请求的检查；保近期到达预测、并发画像、受限回放及负载混合的尾部/goodput 反侧，不承诺硬实时、部署容量或真机安全，未复现。

- `SF-2026-ARXIV-2611-20106` — Daily2026-11-18补Nov17；[exact-v1](https://arxiv.org/html/2611.20106v1) §5/6/8；restore非fresh progress与保护资格，保age非上界、host碎片/预测费、重放非质量与median/tail反退。标准必要经独立核验；R14源→owner精确PRE后按稿窄写。未核artifact/运行复现，实际SAVE/selfread与sole POST依后到记录，不预支日级完成。

- `SF-2026-ARXIV-2611-24891` — Daily 2026-11-20（11-19 窗）；[exact-v1](https://arxiv.org/html/2611.24891v1) §4–6/9，3+3+2=8。采用资源边界可归因的拒绝、外部耐久等待、同容量域派发闭环与拒绝成本分账；39/68 H100 是合并方案，对照高峰低优先等待反退，固定率/回放与真实线上分开。不授交互 SLO、严格公平或 exactly-once，未复现。

- `SF-2025-ARXIV-2507-05043` — Daily2025-07-09窗July8；exact-v1 §3/4.1～4.2/5/T2～4，2+2+2=6；仅PP微批在途数与activation wire chunk/Decode优先两资格gap深入，不混compute chunk/PD KV。保7BFP16两4090/裁input256 output512 Azure/10ms，平均非尾SLO，1Gbps部分退步与70BAWQ异构/表间数不齐、收入/额定功率估算及全费；未核代码/恢复质量或复现，PRE/SAVE/自读/POST只以后到实际记录。

- `SF-2025-ARXIV-2508-01002` — Maxwell，Daily2025-08-06补Aug05；exact-v1PDF§6–7与必要RAD假设，2+2+2=6，仅iteration critical队列与入口准入gap深入。保RTX Ada6000/Mistral7B/ShareGPT长度Poisson/总长≤8192，medianTTFT与tokenP99TBT分责、SPF/offset/用户mix混杂；不把RAD吞吐定理转SLAI硬deadline，未核全证明/代码/复现。PRE/SAVE/POST以本日实际记录为准。

- `SF-2025-ARXIV-2507-02135` — Daily2025-07-05；exact-v1 §3/6.1及6.2必要已读部分，2+2+2=6，仅移动SoC CPU/GPU phase-profile与governor耦合差额；保Pixel7 TensorG2/4bit/顺序ShareGPT/Monsoon与queue-excluded TTFT、先GPU后CPU且内存近默认、profile/热漂移和全费，未采未读real-trace余段或通用SLO/最优。未核代码/复现。独立PRE通过，实际SAVE/自读及same sole POST见本日过程/复核记录。

- `SF-2025-ARXIV-2512-09472` — Daily2025-12-12补Dec11；2+2+2=6/R22，R91 exact-v1 §3–6/Alg1/7.1–7.5/T1标准必要。唯一Ch56universal→dedicated/grace KV页暂借-v真实ready gap局部深化；保两server各8GPU但型号未披、FP16/hostweights/TP1–4、Azure混合trace/轻载反退及所有prepare费，不补预测/memory-model recipe或无OOM。未核实现复现，完整PRE/SAVE/自读/sole POST据本日。


- `SF-2025-ARXIV-2512-09277` — Daily2025-12-12补Dec11；3+2+2=7/R20，R75 exact-v1 III-A–B/IV-A–C/Lemma1/Alg1/V/VI-A–C/TI–II/F6/8–13/VII必要深入。唯一Ch56固定placement/top-k下replica dispatch的activated-expert目标gap；保原ILP无token/容量/网络、greedy锁/跨rank一致性未披、实Qwen30B/8A10040G-vsim大模型B200、4.11×固定归一TPOT/扩大batch与全费，不补exactly-once recipe/尾SLO。未核代码运行复现，完整PRE/SAVE/自读/sole POST据本日。
- `SF-2025-ARXIV-2511-20975`：same Daily，exact-v1 §3–5必要，6分/真实viable-set-stage gap深入；保预测集合/prefix收缩/共享slot边界，近单调反侧、Poisson/八H100/Qwen与总资源配平、离线全费与未披露真实SLO，不授普适quality/公平或最优，未核实现/复现。 Same sole R17完整PRE通过；实际写后复核另记本日独立记录，不以本注代POST。

- `SF-2026-ARXIV-2611-07211` — Daily2026-11-07/Nov06；exact-v1，消费 SYSTEM 对应必要证据及 nov07_arxiv_training 独立核准的具体 owner/最小 PRE，仅此差额深入。正文保有限配置、关键反侧、完整费用与回退；未核代码/复现或普遍保证。作者真实 SAVE/全段双肩/本人注自读后交该非 Source 作者 actual POST。

- `SF-2025-ARXIV-2511-14116` — Cicero，Daily2025-11-20补Nov19BJT；[FailSafe exact-v1](https://arxiv.org/html/2511.14116v1) §2.2/3/Alg1/4.1–4.3/T1–3/6必要，2+2+2=6。仅层间KV轮转与层内剩余head-DP/按负载路由差额深入；保FFN配对重排非任意矩阵交换、host完成性/全费、TP5反侧、单8H100模拟64卡与固定7卡online/恢复子计时分责，不授跨节点精确恢复或生产SLO。未核图像素/代码/复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层。

- `SF-2025-ARXIV-2511-14450` — Cicero，Daily2025-11-20补Nov19BJT；Hyperion v1，currentv2Dec1不回填，R6联合日界/旧完整AB与窄P复用。writer§313首次正式必要前2+2+2=6→§314 III-A–D/IV-A–B核心→§315另调用V-A–E/VI/T1–3/Alg1–2，sole R502有限独核；实名HypSplit-DP/HypSched-RT纠旧BSDP/ARTS保先后。仅静态瓶颈DP可行witness→固定段/同tier在线queued-work-EFT消费者gap及max-v串行E2E、Alg1可行上界仍null反侧深入。固定f/m/T非空/tier内同质/常通信前提保，不造maxC/M异node反例；检查上界存witness是采用条件非原实现。Eq18全m-vAlg2 activation、KV/context亲和/状态保留、空node null与队列聚合费用未补recipe。Nano3×67TOPS8GB/NX3×157-16/AGX2×200-32，Llama3-8B32blocks4096/Phi3-medium14B40-5120，input64/output128/Poissonλ.2/TC1Gbps-100Mbps；TOPS非实测FLOPs，精度/checkpoint/kernel/B并发/profile/seedCI/完整wall与测时对象ND。TII Llama24.8-27.2/Phi38.7-42.0s有限，14tasks637/451/312相对降低51.02/30.82%不反写baseline高；Phi38.7比24.8高56.05%，原35.9%分母错，2/3/4tier同时5/8/10node非同资源因果。未Fig5–12像素/全trace/code/新仿真，不冒纯仿真或本任务实跑/安全/精确最优及净E2E。全画像搜索/驻留KV通信/队列/失败/生成及独立质量SLO费与静态原路退路保；PRE/SAVE/fullselfread/sole实际POST仅真实后到，不预签。

- `SF-2026-ARXIV-2611-04794` — Daily2026-11-05补Nov04；nov05_source_slice首次必要exact-v1 §1/2.2–2.4/3–5/7，2+2+2=6，cache-prediction反证深入；仅剩余需求precision、真实router runahead与lag-aware动态合批。保不依sharing的同时expert容量、pin完成/共享fetch、stepbarrier、共享权重重复读与统一内存SSD/Q4/剔除慢步人口，不授prefetch全废/任意无死锁/离散offload/SLO。未核实现/复现；nov05_independent_slice REVIEW_SLICE S2–S3必要/actualowner/同次容量修正PRE通过，本人真实SAVE/局部自读后待同sole actualPOST，不预DAY。

- `SF-2026-ARXIV-2611-02082` — nov04_admission_calibration，Daily2026-11-04窗Nov03，2+1+2=5。本人首次必要exact-v1 §3–5/Alg1/T1–2与A单步界/Corollary/Scope，slice17-02082原件；仅cache-benefit/uncached-work计费、相对aging与每step重置的工作量界，保预算/KV/slots条件、长请求tail与cached flood反退、单卡单输出token/precision ND及全费。未核完整附件/代码/复现，不授跨时间share、无条件无饥饿或生产SLO。root具体PRE采纳后按授权单段及本人注实际SAVE；完整新增/两肩/本人注自读，实际POST待root，不预I/DAY。

- `SF-2026-ARXIV-2611-02543` — Daily2026-11-04窗Nov03，3+2+2=7。root R69首次必要exact-v1§3/5/6/7.1–10/9与身份由作者消费，不重复同Methods；R77实际owner/拟段窄授。只session人口→miss/recompute→departure维持反馈及control证据权限，保fluid假设/误报、真实arrival-order/current-context与模拟peak/size分离、H100 ITL严重低估、head例外与全费；非生产SLO/恢复时限/无饥饿。未核artifact/复现。已SAVE，完整新增/直接两侧/本人note自读后交唯一root实际POST，不预DAY。

- `SF-2025-ARXIV-2510-27256` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27256v1) §3.1–3.2实际标签/概率接口，R49 §3–7/A2–4/B1–4必要反侧复用，2+2+2=6，达标/相对偏好/共同失败标签分责差额深入。保Eq2-v-§5.1 recipe未闭、MES judge非真值、CA share非能耗/隐私、同卡非端云/部分反退及全费，不授质量概率/安全/全域最优。未核像素/代码/端云或复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2026-ARXIV-2610-41359` — Daily2026-11-03 窗 Nov2，2+2+3=7；exact-v1 §3/4/7/A2/B1/C5/C6必要 Source 与 R57 actualowner 独核通过。仅 frozen prefill feature、completed capped-label 的 anchored RLS 与异步 request/version 发布具体差额；保64MiB inverse、短任务排序长尾与域反退、真实服务/cached模拟/评分吞吐分账和全费，未核代码/复现。root窄授 FuelGauge完整第二段后/ARES前两段及本人note，真实SAVE/完整自读后唯一actualPOST以本日REVIEW为准，不预签。

- `SF-2025-ARXIV-2510-27182` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27182v1) §2–3接口实读，§2–5/Alg1–4直接必要及反侧复用sole R33，2+2+2=6，conditional exit人口与VM/FaaS切点差额深入。保beta递推-v-累计冲突/单位口径隔离、质量降低/CPU有限批次、coldstart/动态重profile未实现和全费，不采统一最优recipe/LLM部署或tail保证。未核源码/云账单/复现；完整PRE/SAVE/全自读/solePOST只本日canonical真实后到，不预签。

- `SF-2026-ARXIV-2610-38196` — Daily2026-10-31/Oct30，原1+2+2=5；root实际读exact-v1 §4–7/currentabs/notice/Fri30组（窗后v2未倒用），作者复用其必要域，不冒称同附件亲读。仅四阶段load按LST预启动/兼容与驻留费用差额，非平台Ready/LLM/KV或硬SLO；trace/batchwindow/timeout surrogate与反侧近正文。未核实现/复现，依root双锚窄授真实保存、完整新增/直接双侧/本人注自读，待一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-37307` — Daily2026-10-29/Oct28窗；exact-v1 §3采用域直核，root R72首次必要§3–4复用，2+2+2=6。PF Oct28 new36/uniquev1与当前Comments已核；仅安全提交粒度/需求与stall代理/双时效预算，保Hold非抢占、freshness可覆盖risk、观察非WCET/硬实时、配置差异与全费。未核代码/复现。root授AEGIS marker后两段及本人注，已SAVE并完整自读；实际POST待独立reader，不预DAY。 后到行政同步：root R81 实际POST现已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2026-ARXIV-2610-37230` — Daily2026-10-29；[exact-v1](https://arxiv.org/html/2610.37230v1) §3/4/AppA/B/I，2+2+2=6，采用接口深入。采用lex-value/frozen-DP/live-revalidate分责，不授全局online最优、margin校准或完整planner开销；root必要层/actualowner与完整PRE通过，R14实际完整新增/双侧/本人注POST通过。未核代码/复现。

- `SF-2026-ARXIV-2606-26666` — Jun27补Jun26同ID gap恢复；旧Daily2026-06-26原2+1+2=5，保原日期/评分，不重计新family。[PersistentKV exact-v1](https://arxiv.org/html/2606.26666v1) §3–5/Table1–3必要。仅native-paged非空row/head/split工作表与校准fallback；保RTX3060/FP16固定GQA/page、单heldout合成attention harness、B4/atomic merge反侧及全费，不倒灌v2或认证完整serving SLO，未核artifact或复现。

本人注：`SF-2025-ARXIV-2510-18586` — Locke，Daily2025-10-23补Oct22；exact-v1 §3–7.4必要，2+2+2=6。仅工具停等窗/其它可填工作与KV搬运准入深入；保工具模拟、优先级方向/公平未闭、CPU/网络全费，不授真实tool分布或生产SLO。未核实现/复现，整体PRE/真实SAVE/完整自读/sole actualPOST仅按本日canonical实际层。

- `SF-2025-ARXIV-2510-13668` — Daily2025-10-17补Oct16；R3唯一必要exact-v1 S3–6，2+2+2=6，仅持续剩长proposal/不迁移选项与迁移全费差额深入。保request70/15/15、20步间隔0.38%口径、vLLM0.9.2/4×4090D/1P3D/R1DistillQwen7B W8A8/ShareGPT-Alpaca、10Gbps TBT反侧、8–256 oracle模拟和stream非exact-once；未核实现/复现，PRE/SAVE/完整自读/solePOST按实际canonical。

本人注：`SF-2025-ARXIV-2510-14392` — Schrodinger采用；Galileo首次必要R3，exact-v1 §2–5/Alg1，2+2+2=6，SLO-envelope/slack与time-context容量差额深入。保budget下限非硬deadline、PAB拒绝分母、表文倍率冲突/宽SLO退步及全费；不采用理论保证/普遍90.1%收益。未核实现/复现，整体PRE/真实SAVE/全自读/solePOST以本日canonical实际层为准。

- `SF-2025-ARXIV-2510-02758` — Meitner，Daily2025-10-07补Oct06；[TokenFlow exact-v1](https://arxiv.org/html/2510.02758v1)§3.2–8/Eq1–6/Table1–2及图caption文字；2+2+2=6，消费buffer/KV预换接口差额深入。保Eq3方向未闭、消费率显式输入、effective throughput权重/输出长度身份、Fig13模型不一致、Andes重实现和全费，不授headline/硬SLO/跨节点或无卡顿。未核图像点值/源码/复现；实际PRE/SAVE/POST按本日canonical各自真实结果记录。

- `SF-2025-ARXIV-2510-06419` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06419v1)，2+2+2=6，A51完整抵达决定域S3–5/B–F/G2/G4必要，Jason R66限定采用/反侧通过；两HTTP200/exit28/第二643703B于G5T11截断保失败，不冒整HTML成功且不再抓无关尾。仅预制portfolio/有label选择/固定未来消费与摊销；保(N+1)/(N+2.5)总费vsamort、单specialistset/换5generalist、T1选择优ensemble及显著性口径未闭、合成bias非通用underfit，A10G制备/驻留/selector全费。未核尾表/曲线像素/源码/复现，不采scalinglaw/唯一bias或SLO；整体PRE/SAVE/selfread/solePOST只实际后到，不预签。

- `SF-2025-ARXIV-2510-01565` — Hilbert，Daily2025-10-04补Oct03；exact-v1 §3–6/Alg1必要文字，2+2+2=6，具体两层候选/round-survival差额深入。保LB非deadline证、cold-group/latent/VAE全费及fixed-SP小图反侧，不授NP-hard印式、全局最优、strict-quality或生产SLO；未核图像素/code/复现。必要Source/actual owner/整体PRE与实际POST只按reader真实记录同步，不预签。

- `SF-2025-ARXIV-2509-24957` — Singer，Daily2025-10-01补Sep30；[DUCHESS exact-v1](https://arxiv.org/html/2509.24957v1)§3–5/T1–2/F2–6caption、A1/A2文字必要，R74原2+2+2=6/R82有限必要通过。只forced-answer稳定性代理→高分早停/空槽加权fork→完成票人口反馈，不授oracle/独立票/硬SLO；保MLP非linear、离线未来标签与线上分责、beta口径/早停质量反侧/单run与CI范围、难度prefill/公平及全部标签轨迹/训练/提取/驻留/采样费用。未核全曲线像素、代码/真实服务或复现。A96原三项经Sartre R86整体PRE通过；root本轮独立新窄授后，Singer逐字真实SAVE并完整新增/直接两侧/本人注自读，交Sartre本项唯一actualPOST；Sartre R93本项唯一actualPOST已通过，整合即时生效且指定正文/本人注窄位释放；本尾仅同步既成事实，不第三研究或授DAY。

- `SF-2025-ARXIV-2509-23384` — Singer，Daily2025-10-01补Sep30；[SynergySched exact-v1](https://arxiv.org/html/2509.23384v1)§3–7/Eq1–9/Alg1/T1–2/F7–11caption文字，R41日门/2+2+2=6与R58必要通过，不回填后版NexusSched。只共享延迟模型的消费者与Pmax/Work同尺度不可辨识边界；保一般二分单调反例、mean/SLO不同、T2聚合三字段联合不合、partialFlow回放与引擎/状态对照共变、异构实例/30秒unknown非生产容灾、全部profile/refit/CPU/UDP与请求回归费用。不授原公式执行recipe、硬SLO/全局最优/高R²即容量真值；未核图像素/代码或复现。R66原三项整体PRE已过，本轮root独立新窄授后按原稿真实SAVE，Sartre R76本项soleactualPOST已通过，整合生效且指定位释放；仅同步既成行政事实，不第三研究或授DAY。

- `SF-2025-ARXIV-2509-26182` — Daily2025-10-02补Oct01；[Parallax exact-v1](https://arxiv.org/html/2509.26182v1)§3–4/F1–5caption，2+2+2=6。root A9首备→Helmholtz R10有限必要采用；只连续layer放置与snapshot/session路径选择分责，保DP终态印式未闭、1–2秒DHT非强实时、配置BF16/FP8参数数/FP16冲突、7卡公网测试与256卡planner分账，全部副本/规划/搬载/恢复费；不授在途KV恢复、全局最优、净生成倍率或生产SLO，未核实现/复现。R34原稿通过后真实保存，Helmholtz R38实际写后通过，指定段与本人注已生效释放。本尾只同步既成结果，不第三审阅或授整日完成。

- `SF-2025-ARXIV-2509-24381` — Singer，Daily2025-10-01补Sep30；[RServe exact-v1](https://arxiv.org/html/2509.24381v1)§2.1.2–4.4/Alg1–2/Table1与有限F12a配置。原2+2+2=6，R2日期/准入、R4有限必要有效；仅ordered ready-prefix与不可分MM item/跨请求token budget分责差额深化，不授伪码完整recipe/异步释放安全证明。保PP4vsPP4+E1额外E卡、输出1token/平均TTFT、低粒度编码反侧、传输与高load差缩及全部费用，MMMU微退不作严格质量等价。未核代码/复现；原三项R7整体PRE通过，root本轮独立fresh新窄授后A16已逐字真实保存并完整自读全部新增/完整两侧/binding及本人注；Sartre R14唯一actualPOST通过，本段整合I1生效、指定正文/本人注窄位释放，仅同步既成行政态，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-09061` — Daily2026-06-10补Jun09；[exact-v1](https://arxiv.org/html/2606.09061v1)§3–4必要，2+2+2=6，round-local active-prefill人口/有效进展差额深入。保Eq14 warm-start不全路径重验cap/粒度、regular LPRS反退、单GPU/Qwen3-8B/APC49:1局部与全控制费，不授硬SLO/全局resident cap/有界等待。jun10_review必要/actual owner/唯一literal§25/29通过，root授05933两段后/QBA前本单段及本人注，作者已真实保存并顺读完整直接两侧，待唯一实际POST；未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2606-01839` — Daily2026-06-03补Jun02；supp_jun03_close。正式2+2+2=6（R186定点撤原D3，无独立纠错对象；非工作量/Books改分）。首turn相位/两观测量与一次KV交接，时序只保支持分工不签原文不齐的完整绑定协议；保decoder过配、模拟AMPD、FullPD TBT反侧及容量profile/全部费用。必要原证见本日SUP_CLOSE_BATCH5_20261025.md；R183必要/actualowner及明确收窄经root授权后真实保存，作者已完整自读实际新增/完整直接两侧与本人注，非writer唯一实际POST R187通过，整合生效/本窄位释放；未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2509-17970` — Socrates，Daily2025-09-24补Sep23BJT；[exact-v1](https://arxiv.org/html/2509.17970v1) II–V/式1–4/TI–II与必要caption，作者22首备→Helmholtz R27一次必要采用，原2+2+2=6。仅独立memory/core clock候选画像与deadline/计量边界；保单轴拟合不证明全网格独立、能量非自动凸/全局最优、Orin/紧deadline反侧、IV-B模型身份口径冲突与device-TX非整服务能量及全部费用。未核曲线像素/实现/trace或复现；作者29原三项/Helmholtz R34整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R166唯一actualPOST已实际通过，I5生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-05933` — jun06_continue，Daily2026-06-06补Jun05；R19AB/date/准入复用，2+2+2=6/唯一INFER-SCHEDULING Ch56。exact-v1 §2.2–5.5/Alg1–2/式2–22/表1–5必要，只两轮预算与批整体完成/anchor subset分责。保搜索无全局保证、inner/outer目标不同、tail/过期降级、百分点/峰谷比/分位口径差额与全费；未核图像素/代码/复现，硬件predictor与端到端范围不混，不授硬SLO/公平或完整后端兼容。R25必要/正式6/actualgap/原两段PRE通过，root本轮fresh新窄授后A31真实SAVE及完整自读，R26唯一非writer actualPOST实际通过，I10生效/指定窄位释放；本尾仅同步既成，不第三必要/正文或授DAY。

- `SF-2026-ARXIV-2606-00735` — Daily2026-06-03补Jun02；exact-v1 §3–5/T2与A.2/Alg1–2，2+2+2=6。R124必要/实际Ch56具体差额/原单PRE通过，root实际保存，R126唯一非writer实际POST通过，整合生效。仅负载条件逐卡耗时曲线/EP placement静态分支；保FP8单节点/阶段代理、低QPS/Decode反退、非线性greedy非最优、cosine量级盲区、动态增量表述张力、迁移尖峰/rack投影与全费，不采完整在线recipe、质量等价或普遍SLO。未核像素/代码或复现。

- `SF-DRIFTSCHED-TOKEN-DRIFT`：Daily2026-06-04补Jun03，exact-v1 II–V必要域，2+1+2=5因旧samefamily attribution冲突局部深入；仅完成后类别bias→未来admission，queued reclassification/reordering仍future，不继承旧Decode-progress实测归因。保wordproxy非exacttokens、ON/OFF误差与ON调度延迟两人口、单L4/单模型/三run与长job/tenant反侧及全费。不授因果尾SLO、完整EMA recipe或实现复现；R31必要Source/actualowner/原两段PRE通过，经本轮新授真实保存，独立reader R32唯一实际POST通过，指定窄位生效释放；仅同步既成事实，不第三Source/授DAY。

- `SF-2026-ARXIV-2606-03014`：2+2+2=6；exact-v1 §2–5/7/A2/A4/A5/A6，finite offline modelcall placement/count/replica与residualaggregation分账；保分片非线性、4A100/vLLM.7.1/单驻留与RR条件、MMLU激进-.62pp/表文±.1不齐、K2解释不授最优和全部profiling/load/recruit费用。未核figure像素/实现或复现。独立reader R25–26已完成唯一实际POST并通过，指定窄位生效释放；仅行政同步既成层，不第三审或预DAY。

- `SF-2026-ARXIV-2610-25212` — Daily2026-10-21，exact-v1必要域与完整反侧见本日AUTHOR Resume R-A6；R85必要Source/actual owner/完整PRE通过，无代码核验/复现，实际POST见本日REVIEW。

- `SF-2026-ARXIV-2605-21312`：Daily 2026-05-22遗漏补查，Frontier exact-v1 §3.1–3.4/4/5、Tables4–6及§7，2+2+3=7。仅采用角色事件、scheduler→batch→cost→KV/admission反馈与分层校准；16 H800/vLLM0.10.2 V1有限实测，MTP强制acceptance、AFD离线标定、1024 GPU仅模拟，CPU与profile外切片未获保证。§3.4最坏PP profile与§5.1代表切片漏最坏、§5.2 E2E p95与§5 makespan口径张力均隔离，不采用数值强保证。root SUP_REVIEW R6已实际必要Source/日期/owner/PRE通过；本两段保存，待一次真实非writer POST，未声称实验复现。 保存态完整新增、完整直接两侧与本人注已由root真实非writer POST通过（本日SUP_REVIEW R9），指定窄位释放；前述待POST仅历史过程时态。本次仅同步既成事实，不重开Source/正文或预授DAY。

- `SF-2026-ARXIV-2610-22731` — Daily2026-10-20窗Oct19；2+2+2=6，exact-v1 §2.3–2.5/4.2–4.3/5.1.1–3/7必要原证实际独核。只采outer autoscale消费inner completion/concurrency与key sharding/backpressure条件；Eq2 key数/每秒口径未建立一般量纲，故不采用公式为通用capacity定律。保低负载group退步、Little估计非实tail、51.1%与纯GPU不同人口、Flink组合配置、startup/failover与全费。当前Ch56 518/821host/919–946双scheduler实际比较，新两段补反馈/stream-key差额，Ch63不重复写。oct20_author_resume独立Source reader兼writer，root授新位，已实际完整顺读新增/直接两侧/本人注，root已实际非writer完整读取新增、直接两侧及本人注，POST通过、窄位释放，不授DAY；未核实现/复现。

- Daily2026-05-09补May08：2605.06113v1§2–6，只用共享barrier下safe-margin F-score/短horizon与实际预测回退；空slot不能证明safe，96/144NPU正文计数不一致，scaling/sweep使用oracle、Azure筛长输出/重载，不采精确部署扩展比/SLO保证；未核代码或复现，唯一INFER-SCHEDULING。

- `SF-2026-ARXIV-2603-12831` — Daily `2026-03-17`补03/16；[OmniServe exact-v1](https://arxiv.org/html/2603.12831v1) §3.2–3.3/4/5.1–5.4。2+2+2=6，layer-ready→后轮同layer Dense搭载及request/layer residual依赖桥具体差额深入；原generic piggyback/admission/CPUqueue段保留，不误称首次引入CPUoffload。BF16 Yi34B/Llama70B、4A100/5Xeon与Poisson在线及两类BE负载限域；传输/CPU/KV/slack全部计费，无拒与admission实验不混。root必要Source有效复用，review_mar17_18 actual owner/完整邻接及两段PRE通过，root授两段与本人注窄锁；作者fresh确认LMetric段/注并写后顺读；review_mar17_18非writer actual371–404完整邻接、新385/387、原samefamily880及本人1586/LMetric邻注回对PRE/原证，POST局部通过，非DAY。未核artifact/复现。

- `SF-2026-ARXIV-2603-15202` — Daily `2026-03-18` 补 `03-17`；[LMetric exact-v1](https://arxiv.org/html/2603.15202v1) §3/4.1/5.1–5.2/6，2+2+2=6，P-token×queued/running requests 在同质co-located池的组合与热点条件具体差额深入。detector第二阶段为首警报后>2×|M|连续该类请求在hot副本仍有较小multiplicative score，不是BS第二次超过其他2倍。Rust框架重实现对照、16H20和trace半capacity下的局部结果；ToolAgent TTFT反退/TPOT改善分账，proxy非精确边际延迟/稳定性保证、全费用与回退近文。root非准备者必要Source/actual owner/邻接及逐字两段PRE通过并授本两段及本注窄锁；作者实际写后顺读完整局部，root 非 writer 实际顺读475–501完整邻接、新486/488及本人注1576–1588，回对原证，POST局部通过，不授DAY。未核artifact/实现或复现。

- `SF-2026-ARXIV-2603-10342` — 2026-03-13补查；[AgentServe exact-v1](https://arxiv.org/html/2603.10342v1) §III-A–C/Alg1、IV-A–E/TableI必要设计与资格由mar13_supplement及mar13_admission_review实际独核。2+1+2=5，必要深入后具体已有覆盖；本次只收窄原Green Context句，不重复整合机制。[官方CUDA12.4.1](https://docs.nvidia.com/cuda/archive/12.4.1/cuda-driver-api/group__CUDA__GREEN__CONTEXTS.html)仅SM资源分区且无并发/forward-progress保证，root实际原文核验；论文5090/core/driver平台资格不采用为已证，不据此否定全部局部设计。mar13_admission_review实际完整邻接、修句和本人末注回源POST通过，窄锁释放；未核实现/复现，不授生产SLO或DAY。

- `SF-2026-ARXIV-2603-10335`，Experimental：[exact-v1](https://arxiv.org/html/2603.10335v1) §4–6/Alg1/Eq2–6/Tables1–4、AppendixA/D。归一化位置监督与在线长度外推只作proposal；单A6000/HF小块allocation次数不证明碎片、并发或SLO收益，原steering方向/target与训练口径冲突未采用。2+1+2=5；作者mar13_supplement及非作者mar13_admission_review实际必要Source/Ch56差额/逐字PRE通过，root窄写两段；mar13_admission_review实际非writer POST通过（新增/完整邻接及本人末注回源），窄锁释放。不授代码核验、复现或DAY。

- `SF-2026-ARXIV-2601-05106`（Experimental）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.05106v1) §2–4/Eq1–7/Alg1与§5–6/Table1–2。只采用expert选择与complement logits双权限及双forward/prefix成本；Eq1 log/log、Eq2/7缺归一化与global coverage假设不采为DPO等价/最优性保证。Llama3/Gemma2受限任务反侧与训练预算保留，完整precision/并发/SLO Not Disclosed。独立必要源/实际owner PRE通过；root窄写，jan10_books_audit核原证、实际正文、邻接及末注POST通过，未复现。

- `SF-2026-ARXIV-2601-05167` — Daily `2026-01-10`；[RelayLLM exact-v1](https://arxiv.org/html/2601.05167v1) §2.1–2.3、§4.1–4.4及§5.2–5.5。原2+2+2=6，具体双rendered-view/handoff缺口深入；只采用保留/去除call-command的不同上下文及return lineage分责，不授KV兼容、exact speculation、difficulty真值或call ratio=总成本。filter/warmup人口、span重训练和换teacher反侧保留，工程receipt/fallback为推断，未复现。root必要原源和实际owner写前通过，feb01_v3实际正文276–295及本注非作者POST通过，仅写后范围不重复原源，日级Gate待验。

- `SF-2026-ARXIV-2602-05395` — Daily `2026-02-07`；[Bayesian Stopping exact-v1](https://arxiv.org/html/2602.05395v1) §2/IID唯一mode、§3 head/tail聚合与§4 candidate-prior假设及坏例、§5 FEval-TTC。2+2+2=6，具体serial stopping gap深入，仅采用coarsened观测/prior身份与mode≠truth分责；不授L3有限最优、未知任意分布的confidence或生产SLO。40cached draws→经验π→有放回100模拟，known-prior用该query全部40，uncertain-prior采用70/30划分且候选包含假设未由划分自动证明；Llama answer accuracy退步及prior准备/DP成本保留，不采所有数据Pareto或单位采样数等latency。未运行代码/复现；root必要原源/owner写前通过，实际正文671、661–680邻接与1510末注POST通过，日级Gate未验。

- `SF-2026-ARXIV-2604-25899`（Status: Experimental）：[Pythia exact-v1](https://arxiv.org/html/2604.25899v1) §4.1–4.2/§5/§7。采用 workflow/session/role 低权限身份→服务端共同可降级预测→cache/priority/replica plan 分权，不采经验分位数的 distribution-free 硬容量保证。生产 trace 映射到 3B–14B 模型及单机 8×A100 试验台，Autellix/ThunderAgent 基线有重实现或修改；不采通用倍率/原生产 SLO。04/29 Daily 作者 apr20_resume 已完成必要源与 Ch56 owner 对读；root 写前与实际正文写后均非作者定点通过，并将 forecast 有效期明示为工程推断而非论文实现事实。未复现实验，未通过整日 Gate。
- `SF-2026-ARXIV-2604-16395`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.16395v1) §4.1–4.4/§6.1–6.4。采用 streaming-input arrival 的分析/分配两阶段、token LCP 后缀失效与 swap-state 顺序；H100/H200、Llama3.1-8B/TP2、Prefill-only、median/P99 反向与未测 TPOT/SLO 保留。root source→owner 已实际独立通过；实际正文及相邻衔接写后非作者复核通过（root）。实验未复现。
- `SF-2026-ARXIV-2604-16583`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.16583v1) §3/Alg1–2、§4.2 Assumptions1–2/Theorem4.2、§5.1–5.4。采用 quality-routing/residency 的两时标反馈与 forced cold-probe；IID/full-rank/hot-margin/exact SolveCache 条件不赋给 greedy，合成 utility 与加载校准不推真实 Serving SLO。root source→owner 已实际独立通过；实际正文及相邻衔接写后非作者复核通过（root）。实验未复现。

- `SF-2026-ARXIV-2604-14251` — [CTD v1](https://arxiv.org/html/2604.14251v1)，Daily `2026-04-17`。采用 Eq3/§4.1–4.2 的 delegation benefit predictor / 独立预算 testing 分权，PAC 仅总体委派率，不是硬费用或安全性能同界保证；复用 apr01 必要来源/当前owner窄gap PASS，root已实际顺读正文及邻接，复用未变化必要v1采用证据后写后独立PASS；真实整合，Ch56锁释放。
- `SF-2026-ARXIV-2604-14993` — [Chain-structured Jobs v1](https://arxiv.org/html/2604.14993v1)，Daily `2026-04-17`。采用 §2.1–2.2/§3.1–3.2 的共享权重、独占KV与可行 chain capacity；§4.2/Table1 保留固定cache/MIG/trace/P95-P99边界。复用 `V3_ORDINARY_TEN_TWO_INDEPENDENT_AUDIT.md` §6前置 PASS，root已实际顺读正文及邻接，复用未变化必要v1采用证据后写后独立PASS；真实整合，Ch56锁释放。
- `SF-2026-ARXIV-2604-14847` — [TrigReason v1](https://arxiv.org/html/2604.14847v1)，Daily `2026-04-17`。采用 §3.2 的事件触发重生成/有限接管，不将 proxy 当真值，不采用矛盾τ默认；§4.1/§4.5–4.6的质量退步与SMT非wall-clock保留。复用 `V3_ORDINARY_TEN_THREE_INDEPENDENT_AUDIT.md` §2前置 PASS，root已实际顺读正文及邻接，复用未变化必要v1采用证据后写后独立PASS；真实整合，Ch56锁释放。

- LegoDiffusion（Status: Experimental，SF-2026-ARXIV-2604-08123）：[exact-v1](https://arxiv.org/html/2604.08123v1) §4.1–4.3/§5.1–5.3/§7.1–7.5/§8。采用 deferred input 的启动/消费依赖分离及 model-level 跨workflow组批；不采用完整fault-tolerance或通用SLO保证。12工作流、SD3/SD3.5Large/FluxDev/Schnell、4–50steps，8–32H800实测/256GPU模拟；默认deadline=2×solo、生产trace缩放rate/CV、FCFS，多个机制bundle。图像分辨率/precision及完整网络条件未在采用段披露，不能外推性能headline；Flux小ControlNet收益较小，150ms额外执行开销绑定2–20s工作流。§7.1免quality验证论述不能外推§7.4近似cache/asynclora。作者必要源/正文已核，待root独立写后；未复现实验。

- Blink（Status: Experimental，SF-2026-ARXIV-2604-07609）：[exact-v1 PDF](https://arxiv.org/pdf/2604.07609v1) §4.1–4.4、§6.1–6.4、§7。采用 host provisioning/DPU frontend/GPU token-loop 的控制权分离和设备图状态续接，不把 DPU ARM 隐去为“零 CPU”。单 H10096GB、BlueField-3/200Gbps RDMA、10Gbps client、FP16/paged attention；ShareGPT mean input1019/output463，offered1–32req/s、每点60s，四模型和作者基线配置。chunked prefill/prefix caching/CPU offloading 均禁用，几何平均 p99 绑定 Blink-defined load range，不保证任意 SLO 或多 GPU。作者侧必要源与正文已核，待 root 非作者写后复核；未运行实现或复现实验。

- `SF-2026-ARXIV-2604-07144`（Status: Experimental）：[exact-v1 HTML](https://arxiv.org/html/2604.07144v1) §4、§5.2–5.4、§6 与 §7/AppB/I 支持成对触发/计划函数、真实调度计时与模型成本回放、异步代码替换及 snapshot-window 取舍。AppB 当前可读的是解析成本公式；不将其概括为全部 regime 已独立证明的模拟 fidelity。§7 的同构32 H100、异构64 GPU与弹性A100配置、Llama模型和增强trace仅限定作者实验，不采 headline 通用收益。写后 root 已独立重读必要原文、实际正文与相邻交接，通过本项复核；不代替整日报告 Gate。

- `SF-2026-ARXIV-2604-07874`（Status: Experimental）：[官方 PDF v1](https://arxiv.org/pdf/2604.07874v1) §4–5 支持 channel pause、持续 idle 冷却、quarantine remap、失效 IDs 与重算恢复、MIAD-style headroom 和边际重算成本回收。§7 的作者生产部署和受测 workload 结果不保证所有突发或跨硬件 SLO；摘要 8,054 与正文 8,045 的 fleet 数量不一致，本章不采用统一精确规模或无条件性能数字。冷却校准漂移、跨租户隔离和恢复验收是实现时的系统责任。

- `SF-2026-ARXIV-2604-00510`（Status: Experimental；摘要与表格存在表述张力）：[exact-v1 HTML](https://arxiv.org/html/2604.00510v1) §4.3–4.5 支持基于特定分数聚合上界的 negative exit 与并发 rollout 槽重分配；§5.2–5.4 提供作者 vLLM/Qwen-2.5/Llama-3.1 设置下的延迟、吞吐和准确率。Table 1 的 amc23/Qwen 72.5→65.0，且 amc23 只有 40 题，不支持摘要“maintaining reasoning accuracy”的无条件说法。

- `SF-2026-ARXIV-2604-00136`（Status: Experimental）：[exact-v1 HTML](https://arxiv.org/html/2604.00136v1) §3.2–3.6 支持 mean cost feedback、geometric forgetting 与 model-registry hot-swap 的组合；§4 只在 1,824 prompts、三模型、固定 reward matrix 和注入漂移下评估；§6 明确无 live delayed feedback、aggregate dollar cap、latency/SLO，§3.2 的变体也不继承经典 BwK regret bound。这里仅吸收控制环责任分界。

- `SF-2026-ARXIV-2605-06914`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2605.06914v1) 支持以 co-batch slack 和 latency predictor 做 per-step branch admission；作者 10 小时 trace、Qwen3-32B 与单节点结果不证明跨 topology、相关分支或生产流量的通用收益。

- `SF-2026-ARXIV-2609-04513`： [Atlas exact-v1](https://arxiv.org/html/2609.04513v1) III–V、VI-A/B/F、VIII 支持分桶条件质量传播和受限计划选择。Markov/循环误差、中间信号可用性与端到端确认必须保留；未采用表文冲突的统一最低 regret 宣称，亦不把忽略通信和排队的模型当作生产 p99 保证。Status: Experimental。

- `SF-2026-ARXIV-2602-13692`（Status: Experimental）：exact-v1 §4.1～§4.4 支持 program abstraction、cost model、program-aware scheduling 与 tool resource lifecycle，§5 支持作者所列 agentic workloads；不证明跨 engine/工具生态、生产多租户或任意 tool-time distribution 下的通用收益。https://arxiv.org/html/2602.13692v1

- `SF-2026-ARXIV-2602-16603`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2602.16603v1) §5.1～§5.2 支持 operator-level preemption、TP 同步 counter 与 arrival/completion-driven 排序，§6 给出作者 vLLM、模型、trace 与 SLO 实验；单 operator 仍不可中止，QwenTrace 仅采用长度/到达信息与随机 tokens，不同 SLO 结果不能合并为通用界。Daily `2026-02-20` 在已有论证中补充上述具体安全条件，root 非作者 PRE 与实际正文/完整邻接/末注 POST 通过，窄锁释放；未核实现或复现，不授日级完成。

- `SF-2026-ARXIV-2602-22593` — Daily `2026-02-28`（Experimental）：[exact-v1](https://arxiv.org/html/2602.22593v1) §4～§6。2+2+3=7，既有小节事实纠正：每 engine 完整 weights、固定 block 字节/逻辑容量、aligned communicator groups、soft KV 重算与 hard 保留分开；generation/epoch仅条件性本章工程推论，不归因paper；单节点、低负载/容量反侧与成本近正文。root 必要原源/actual owner PRE 通过；实际两段、完整邻接与自身末注经 root 非作者 POST 通过，窄锁释放。未核实现/复现，不授日级完成。

- `SF-2026-ARXIV-2602-06454`（RelayGen；Status: Experimental）：exact-v1 的 `Profiling Method`
  定义离线校准 model-specific switch cues 与 segment-level intra-generation switching，§5.2 给出作者 workload
  的 evaluation，`Limitations` 不证明跨 tokenizer/KV schema 的无损 handoff，也不构成 exact speculative
  verification。https://arxiv.org/html/2602.06454v1
- `SF-2026-ARXIV-2602-08747`（PARD；Status: Experimental）：exact-v1 的 §5.1 定义基于 pipeline runtime
  state 的 proactive dropping policy，§5 报告作者 pipeline evaluation，§3.1 说明 reactive dropping 的局限；
  证据不证明预测在任意 workload shift、tenant fairness 或 hard completion contract 下都安全。
  https://arxiv.org/html/2602.08747v1

- `SF-2026-ARXIV-2602-21140`（Status: Experimental）：exact-v1 的 §3.1～3.6 定义 failure detection、sequence/block-table recovery、weight integrity、communicator 与 graph 重建，§4.1～4.3 评估 recovery time、lost-expert accuracy 和 role switching；§6 不证明所有故障、不可重放请求或生产集群均可局部恢复。https://arxiv.org/html/2602.21140v1

- PROBE（MoE next-layer predictive prefetch / placement；Status: Experimental）:
  https://arxiv.org/abs/2602.00509

- **BloomBee（arXiv:2604.21072v1；Status: Experimental）**：支持在 GPU-memory constraint 下联合优化 inter-node hops、per-hop volume 与 decode execution 的 communication-centric design。其结果限于作者低带宽环境、模型与系统配置，不证明跨地域生产 SLO、故障恢复或任意拓扑下的普遍收益。https://arxiv.org/abs/2604.21072v1

- Larch（arXiv:2606.07923v1；Status: Experimental）：用于把 online selectivity 与逐行 semantic-filter ordering 纳入 planner identity；证据限于作者 3 real + 3 synthetic workloads，不证明生产 latency/SLO 或通用 cost model。https://arxiv.org/html/2606.07923v1

- `SF-2026-ARXIV-2606-22327` — primary `arXiv:2606.22327v1`；Method=`arXiv:2606.22327v1 §2 Method，式 (1)–(2)；§3 Theoretical Guarantees`；Evaluation=`arXiv:2606.22327v1 §4.1 Evaluation; §4 Experiments`；Non-proof=`arXiv:2606.22327v1 §5 Conclusion`；Artifact=`Not Disclosed — exact-v1 manuscript does not name a separate artifact used for this review`。

- TOPAS（workflow-aware prefix-state scheduling；Status: Experimental）：
  https://arxiv.org/abs/2608.25523v1
  - 证据边界：支持 post-decision state、workflow longest-remaining-path 与 prefix reuse 联合目标；作者
    synthetic DAG / SGLang 结果不能外推不同图、cache pressure、fairness 或生产 tail-SLO。

- Conformal cascade routing（prediction-set commit / defer 与有限样本 marginal coverage；Status: Experimental）：https://arxiv.org/html/2607.25018v1

- Kalypso: Relational LLM Serving（arXiv:2607.23815v1；Status: Experimental）：https://arxiv.org/html/2607.23815v1
  - 证据边界：支持 exact-v1 披露的 relational query-plan、operator admission、token-bound memory estimate 与 KV pinning 机制；不证明任意 semantic UDF、模型、硬件或生产 tail-SLO，且没有 immutable public implementation commit。

- Efficient Clustering with Provable Guardrails for LLM Inference at Scale（arXiv:2607.19704v1；Status: Experimental）：https://arxiv.org/html/2607.19704v1
  - 证据边界：支持论文披露的算法、set-cover guardrail 与 workload 结果；不证明语义或输出等价、安全保持、通用 alpha，亦不证明在分区数随 `n` 增长时仍保持线性复杂度。

- Cascade（SLO slack 与 KV lifecycle 联合调度；Status: Experimental）: https://arxiv.org/abs/2608.06557
- OpRAG（resource-typed multi-stage RAG runtime；Status: Experimental）: https://arxiv.org/abs/2608.08340

- Process Reward Agents（retrieval-grounded inference guidance；Status: Experimental）:
  https://arxiv.org/abs/2604.09482

本轮 Review 将调度拆成 admission、iteration、routing/placement 与 autoscaling 四个时间尺度，并加入 goodput 与 preemption/KV state policy。本章作为 Part V 收束，不再展开单个算法，而是统一 TTFT、TPOT、KV memory、batch occupancy、prefix reuse、speculative acceptance、PD handoff 和 cost。

校准式配置搜索的边界参考 AIConfigurator 的公开系统论文。其结果只支持所披露的 NVIDIA hardware、
TensorRT-LLM/vLLM 版本、模型与 workload 区间；部分 outlier 被过滤，分离式预测也存在显著误差。本章
吸收“calibration -> model -> constrained search -> validation”的控制结构，不把论文数字外推为普适精度。

Primary-source 校验入口：

- Orca, iteration-level scheduling: https://www.usenix.org/conference/osdi22/presentation/yu
- PagedAttention / vLLM: https://arxiv.org/abs/2309.06180
- SGLang / RadixAttention: https://arxiv.org/abs/2312.07104
- Speculative Decoding: https://arxiv.org/abs/2211.17192
- DistServe / goodput 与 PD resource allocation: https://arxiv.org/abs/2401.09670
- Mooncake / SLO-aware KV-centric scheduling: https://arxiv.org/abs/2407.00079
- Online Scheduling for LLM Inference with KV Cache Constraints:
  https://arxiv.org/abs/2502.07115
- s1: Simple test-time scaling（reasoning-budget bounded case）:
  https://arxiv.org/abs/2501.19393
- "AIConfigurator: Lightning-Fast Configuration Optimization for Multi-Framework LLM Serving"
  （校准式配置搜索的受限案例）: https://arxiv.org/abs/2601.06288
- A Universal Load Balancing Principle and Its Application to LLM Serving
  （Status: Emerging；sticky barrier model 与 simulation evidence）:
  https://arxiv.org/abs/2601.17855
- SLIM（saturation-aware serving model；Status: Experimental；受限硬件与 workload contract）:
  https://arxiv.org/abs/2607.29575
- OpScale（operator-level provisioning/autoscaling；Status: Experimental；single-model、A100/GB200 evidence）:
  https://arxiv.org/abs/2608.13499
- Pandora's AI Model Routing Box（costly value estimation；Status: Experimental）:
  https://arxiv.org/abs/2608.20316
- DeltaServe（Inference 与 LoRA fine-tuning 的 SLO-aware co-serving；Status: Experimental）:
  https://arxiv.org/abs/2607.28848v1
- Online Linear Programming for Multi-Objective Routing in LLM Serving（time-coupled batch/KV shadow-price routing；Status: Experimental；Vidur-only evidence）:
  https://arxiv.org/abs/2607.03948v1
- NeuScale（vPod、roofline-guided placement 与 heterogeneous NPU autoscaling；Status: Experimental）:
  https://arxiv.org/abs/2607.16488v1
- Robust KV Cache Management（future-state reservation；Status: Experimental；trace simulation，不是生产 SLO 保证）:
  https://arxiv.org/abs/2607.16892v1
- LMEdge（per-query model/quantization/device joint admission；Status: Experimental；edge testbed，不证明生产 tail-SLO）:
  https://arxiv.org/abs/2607.17175v1
- Searching for Plans You Can Actually Build（exact v1；Status: Experimental）：https://arxiv.org/html/2607.18631v1
  - 证据边界：2×RTX4090 与 8×H800 单节点；四个 phase/hardware cell 中 H800 training 未通过作者 0.98 gate；v1 未给公开 artifact URL。

### 2026-06-26 source-specific Review notes

- `SF-2026-ARXIV-2606-26607` — Moebius: Serving Mixture-of-Expert Models with Seamless Runtime Parallelism Switch; primary=`arXiv:2606.26607v1`; Method=`arXiv:2606.26607v1 — §4 System Design; §Appendix B End-to-End Training Projection`; Evaluation=`arXiv:2606.26607v1 — §6 Evaluation; §6.1 Experimental Setup`; counterevidence/non-proof locator=`arXiv:2606.26607v1 — §2.2 Real World Workloads Cross the Boundary; §8 Discussion; §9 Conclusion`; claim boundary=证据来自 8×H200 上的 Qwen3-235B-A22B serving 与 RL rollout；215–434 ms 切换、2.4% memory overhead 和 1.16–1.25× 吞吐收益不外推到未测模型、互联、并发轨迹或生产 tail latency。; fallback=switch epoch、地址映射或阈值证据不足时保持静态 TP/EP。

### Daily integration evidence trace

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22983` — primary `arXiv:2606.22983v1`; Method=`arXiv:2606.22983v1 — §3. OmniCast Architecture`; Evaluation=`arXiv:2606.22983v1 — §7. Experimental Evaluation; §7.1. Experiment Settings; §7.3. Analysis`; non-proof=`arXiv:2606.22983v1 — §9. Conclusion`；§4–5 分别给出播放余量排序、按下次使用驱逐和预载。默认无插话，不能替代中断压力测试。
- `SF-2026-ARXIV-2606-23181` — primary `arXiv:2606.23181v1`; Method=`arXiv:2606.23181v1 — §DART: Draft-Agreement Routing for Training-Free Adaptive Thinking Budgets in Hybrid Reasoning Models; §2 Draft-Agreement Routing for Thinking; §2.2 Self-Consistency Routing`; Evaluation=`arXiv:2606.23181v1 — §5 Analysis; §5.2 Error Analysis; §Oracle routing analysis.`; non-proof=`arXiv:2606.23181v1 — §7 Conclusion; §Task scope.; §Appendix F Multiple-Choice Task Scope`；§2.3 的熵映射只处理送入思考的题，§5.3 对照须单独保留作答预算。
- FlexServe 来源更正：June 误重复上传的版本已[由作者官方撤回](https://arxiv.org/abs/2606.23370)，不再作为独立入选或采用证据；官方指向有效的 March 家族 `SF-2026-ARXIV-2603-09046`。碎片页管理权与明文访问权分离、设备 DMA 与可信 I/O 边界的机制由 [Ch72 Security](../part-06-ai-infrastructure/72-security.md#weight-streaming-的保密边界在片上明文状态才结束) 唯一承载。旧 note 的无条件性能概括不保留为正文结论；本次未迁移任何 Daily 的既有日期或候选。

#### Source-specific Review notes

- SF-2026-ARXIV-2606-25040: `arXiv:2606.25040v1`; exact-v1 URL=`https://arxiv.org/html/2606.25040v1`; Method=`https://arxiv.org/html/2606.25040v1 — §3 Methodology; Sparsity Reuse; Latent Feature Reuse`; Evaluation=`https://arxiv.org/html/2606.25040v1 — §4 Experiments; Mask Quality and Routing Overhead`; Non-proof=`2.16x 来自论文 I2V workload/default config；相似度误路由、场景突变、跨模型 mask 不兼容和 feature boundary artifact 未证明，低置信时回退在线 mask/full compute。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-25467**：Primary `arXiv:2606.25467v1`；Method `https://arxiv.org/html/2606.25467v1 — §III Request-Resource Coupling Model; IV RQ-SAFE Online Orchestration`；Evaluation `https://arxiv.org/html/2606.25467v1 — §V Experimental Evaluation; V-A Experimental Setup`；未证明边界 `https://arxiv.org/html/2606.25467v1 — §D-B Runtime Boundary and Fallback; G Implementation Scope Clarifications`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-EDGE-CONTINUOUS-INFERENCE-RISK-BUDGET:start -->
- `SF-EDGE-CONTINUOUS-INFERENCE-RISK-BUDGET` — Daily `2026-05-05`；primary `arXiv:2605.02179v1`；Books review `books-review:SF-EDGE-CONTINUOUS-INFERENCE-RISK-BUDGET`。

  **已吸收的语义增量：** continuous edge inference 的 admission state 需要跨窗口保存 burst history、evolving-horizon estimate 与 deadline-violation risk budget；risk predictor 只能约束调度 proposal，不能替代 hard safety deadline。
<!-- daily-books-trace:SF-EDGE-CONTINUOUS-INFERENCE-RISK-BUDGET:end -->

<!-- daily-books-trace:SF-CONSERVE-CONVERSATION-PLACEMENT:start -->
- `SF-CONSERVE-CONVERSATION-PLACEMENT` — Daily `2026-06-02`；primary `arXiv:2606.01839v1`；Books review `books-review:SF-CONSERVE-CONVERSATION-PLACEMENT`。

  **已吸收的语义增量：** 补 conversation-lifetime placement：一次 KV transfer 后固定 decoder，以可观察 state 取代逐 turn prediction。
<!-- daily-books-trace:SF-CONSERVE-CONVERSATION-PLACEMENT:end -->

<!-- daily-books-trace:SF-DRIFTSCHED-TOKEN-DRIFT:start -->
- `SF-DRIFTSCHED-TOKEN-DRIFT` — Daily `2026-06-03`；primary `arXiv:2606.02982v1`；Books review `books-review:SF-DRIFTSCHED-TOKEN-DRIFT`。

  **已吸收的语义增量：** 补 admission estimate 与 runtime token drift 的持续 reconciliation、SJF/aging coexistence。
<!-- daily-books-trace:SF-DRIFTSCHED-TOKEN-DRIFT:end -->

<!-- daily-books-trace:SF-GAIATRACE-VIDUR-AGENT:start -->
- `SF-GAIATRACE-VIDUR-AGENT` — Daily `2026-06-02`；primary `arXiv:2606.01725v1`；Books review `books-review:SF-GAIATRACE-VIDUR-AGENT`。

  **已吸收的语义增量：** Agentic serving 的 SLO owner 必须上移到 task DAG；per-query TTFT/TPOT 只能作为子阶段证据。
<!-- daily-books-trace:SF-GAIATRACE-VIDUR-AGENT:end -->

<!-- daily-books-trace:SF-NETKV:start -->
- `SF-NETKV` — Daily `2026-06-03`；primary `arXiv:2606.03910v1`；Books review `books-review:SF-NETKV`。

  **已吸收的语义增量：** We consider a GPU cluster organised as a multi-tier fat-tree [ 20 ] , which is the dominant datacenter network architecture for AI workloads. The cluster consists of N N GPU instances partitioned into a prefill pool 𝒫 \mathcal{P} and a decode pool 𝒟 \mathcal{D} . Instances are organised into locality domains determined by the physical topology and indexed by tier. Boundary: NetKV is a scoring plugin rather than a scheduler replacement. In llm-d, the natural integration target is the inference scheduler’s pluggable scorer chain [ 5 ] : existing scorers expose a Score(ctx, pods) → \to map[Pod]float64 interface in the Endpoint Picker, and NetKV implements one more such scorer alongside the prefix-cache, load, and session-affinity scorers. In Dynamo, the equivalent integration point is the KV-aware router’s scoring function.
<!-- daily-books-trace:SF-NETKV:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-05933:start -->
- `SF-2026-ARXIV-2606-05933` — Daily `2026-06-05`；primary `arXiv:2606.05933v1`；Books review `books-review:SF-2026-ARXIV-2606-05933`。

  **已吸收的语义增量：** SLO-aware sliding-window chunking changes batch construction, latency prediction and fairness state under shared inference contention.
<!-- daily-books-trace:SF-2026-ARXIV-2606-05933:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-06924:start -->
- `SF-2026-ARXIV-2606-06924` — Daily `2026-06-08`；primary `arXiv:2606.06924v1`；Books review `books-review:SF-2026-ARXIV-2606-06924`。

  **已吸收的语义增量：** Exact-v1 adds a source-specific mechanism and evaluation boundary not fully represented by the current owner proposition. The delta remains bounded by exact-v1 and does not transfer commit authority to an adjacent owner.
<!-- daily-books-trace:SF-2026-ARXIV-2606-06924:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-09613:start -->
- `SF-2026-ARXIV-2606-09613` — Daily `2026-06-09`；primary `arXiv:2606.09613v1`；Books review `books-review:SF-2026-ARXIV-2606-09613`。

  **已吸收的语义增量：** agent serving simulator 的执行单位必须从独立 request 提升为 program，显式模拟 turn dependency、tool gap、session affinity 与跨 HBM/host/CXL 的 KV residency。
<!-- daily-books-trace:SF-2026-ARXIV-2606-09613:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-12950:start -->
- `SF-2026-ARXIV-2606-12950` — Daily `2026-06-12`；primary `arXiv:2606.12950v1`；Books review `books-review:SF-2026-ARXIV-2606-12950`。

  **已吸收的语义增量：** LLM-MAS serving scheduler 必须持有 workflow/stage identity、output-length与memory预测、分层weight cache/elastic memory、跨集群routing及全局workflow priority
<!-- daily-books-trace:SF-2026-ARXIV-2606-12950:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-13501:start -->
- `SF-2026-ARXIV-2606-13501` — Daily `2026-06-12`；primary `arXiv:2606.13501v1`；Books review `books-review:SF-2026-ARXIV-2606-13501`。

  **已吸收的语义增量：** Diffusion Transformer serving 应联合管理 request phase、denoising-step work、cache locality 与 batch admission，而非套用自回归 token scheduler
<!-- daily-books-trace:SF-2026-ARXIV-2606-13501:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15177:start -->
- `SF-2026-ARXIV-2606-15177` — Daily `2026-06-14`；primary `arXiv:2606.15177v1`；Books review `books-review:SF-2026-ARXIV-2606-15177`。

  **已吸收的语义增量：** MoE serving 要协调 DP-engine request pressure 与 expert/communication pressure，并让 expert placement 消费 source-aware traffic profile。
<!-- daily-books-trace:SF-2026-ARXIV-2606-15177:end -->


<!-- daily-books-trace:SF-2026-ARXIV-2606-15319:start -->
- `SF-2026-ARXIV-2606-15319` — Daily `2026-06-14`；primary `arXiv:2606.15319v1`；Books review `books-review:SF-2026-ARXIV-2606-15319`。

  **已吸收的语义增量：** streaming video generation 应把 playout slack 作为动态 SLO state，用于 preemption、re-homing、elastic sequence parallelism 与 per-chunk fidelity selection。
<!-- daily-books-trace:SF-2026-ARXIV-2606-15319:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15555:start -->
- `SF-2026-ARXIV-2606-15555` — Daily `2026-06-15`；primary `arXiv:2606.15555v1`；Books review `books-review:SF-2026-ARXIV-2606-15555`。

  **已吸收的语义增量：** continuous batching必须把decode期间KV持续增长视为service-induced congestion state，并在admission/eviction前控制同步limit cycle
<!-- daily-books-trace:SF-2026-ARXIV-2606-15555:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16106:start -->
- `SF-2026-ARXIV-2606-16106` — Daily `2026-06-16`；primary `arXiv:2606.16106v1`；Books review `books-review:SF-2026-ARXIV-2606-16106`。

  **已吸收的语义增量：** edge inference governor 必须把独立 memory clock、tail latency、decode horizon 与 co-tenancy occupancy 纳入 deadline feasibility state
<!-- daily-books-trace:SF-2026-ARXIV-2606-16106:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17378:start -->
- `SF-2026-ARXIV-2606-17378` — Daily `2026-06-16`；primary `arXiv:2606.17378v1`；Books review `books-review:SF-2026-ARXIV-2606-17378`。

  **已吸收的语义增量：** edge collaborative diffusion serving 需要 relay placement、partial denoising state 与 online queue/SLO scheduler 共同决策
<!-- daily-books-trace:SF-2026-ARXIV-2606-17378:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17787:start -->
- `SF-2026-ARXIV-2606-17787` — Daily `2026-06-17`；primary `arXiv:2606.17787v1`；Books review `books-review:SF-2026-ARXIV-2606-17787`。

  **已吸收的语义增量：** Serving failure recovery 应联合决定 KV checkpoint placement、interrupted-request redistribution 与 model-reload期间的 draft capacity，而非各自局部优化。
<!-- daily-books-trace:SF-2026-ARXIV-2606-17787:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-18431:start -->
- `SF-2026-ARXIV-2606-18431` — Daily `2026-06-17`；primary `arXiv:2606.18431v1`；Books review `books-review:SF-2026-ARXIV-2606-18431`。

  **已吸收的语义增量：** LLM scheduler 应直接优化 tail risk，以 cache-aware preemption与完成风险信号决策，而不是依赖易漂移的 output-length point predictor。
<!-- daily-books-trace:SF-2026-ARXIV-2606-18431:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-18600:start -->
- `SF-2026-ARXIV-2606-18600` — Daily `2026-06-18`；primary `arXiv:2606.18600v1`；Books review `books-review:SF-2026-ARXIV-2606-18600`。

  **已吸收的语义增量：** 异构 spot serving 必须联合决定 GPU pool、每 stage TP/PP 与不等层分配；中断时以输出重算恢复 request，并让 replacement initialization 与旧 pipeline 服务重叠。
<!-- daily-books-trace:SF-2026-ARXIV-2606-18600:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-18741:start -->
- `SF-2026-ARXIV-2606-18741` — Daily `2026-06-18`；primary `arXiv:2606.18741v1`；Books review `books-review:SF-2026-ARXIV-2606-18741`。

  **已吸收的语义增量：** runtime parallelism 变更要把 topology 与 request state 解耦，并以二维 KV migration 将旧 TP/PP shard 映射到新 topology，再原子切换流量。
<!-- daily-books-trace:SF-2026-ARXIV-2606-18741:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-19808:start -->
- `SF-2026-ARXIV-2606-19808` — Daily `2026-06-19`；primary `arXiv:2606.19808v1`；Books review `books-review:SF-2026-ARXIV-2606-19808`。

  **已吸收的语义增量：** `Think Again or Think Longer? Selective Verification for Budget-Aware Reasoning` 路由到 `INFER-SCHEDULING`：SEVRA 把额外推理视为 serving allocation：冻结 solver 先产出 attempt，recoverability gate 决定保留、验证或 bounded retry；scheduler 拥有 token budget 和 harmful-flip 审计。较长 initial budget 在部分任务更优，因此 controller 必须与 no-verify/longer-solve 路径共存。
<!-- daily-books-trace:SF-2026-ARXIV-2606-19808:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-19849:start -->
- `SF-2026-ARXIV-2606-19849` — Daily `2026-06-19`；primary `arXiv:2606.19849v1`；Books review `books-review:SF-2026-ARXIV-2606-19849`。

  **已吸收的语义增量：** `ViCoStream: Streaming VideoLLMs Can Run Beyond 100 FPS with Stage-Wise Coordinated Inference` 路由到 `INFER-SCHEDULING`：ViCoStream 将 video preprocessing、encoder、token drop、prefill/decode 统一到 chunk scheduler，以 CUDA-stream overlap、bounded visual attention 和 query retrieval 控制每 chunk 计算/内存；调度器拥有 stage backpressure，降载时通过 token retention/attention scope 回退，而非让单模块各自最大化。
<!-- daily-books-trace:SF-2026-ARXIV-2606-19849:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21101:start -->
- `SF-2026-ARXIV-2606-21101` — Daily `2026-06-20`；primary `arXiv:2606.21101v1`；Books review `books-review:SF-2026-ARXIV-2606-21101`。

  **已吸收的语义增量：** 推荐模型推理的 stream scheduler 应按 embedding、interaction 与 dense 阶段的资源轮廓编排，而不是只按请求 FIFO
<!-- daily-books-trace:SF-2026-ARXIV-2606-21101:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21401:start -->
- `SF-2026-ARXIV-2606-21401` — Daily `2026-06-20`；primary `arXiv:2606.21401v1`；Books review `books-review:SF-2026-ARXIV-2606-21401`。

  **已吸收的语义增量：** 大规模 Agent swarm 的调度对象是带依赖和状态的 task graph，placement、重试与资源隔离要由平台而非 coordinator prompt 持有
<!-- daily-books-trace:SF-2026-ARXIV-2606-21401:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21712:start -->
- `SF-2026-ARXIV-2606-21712` — Daily `2026-06-20`；primary `arXiv:2606.21712v1`；Books review `books-review:SF-2026-ARXIV-2606-21712`。

  **已吸收的语义增量：** BatchGen 用 sequence coroutine 暴露生成状态并跨请求组装 batch；scheduler 必须拥有 coroutine lifecycle、fairness 与 memory backpressure
<!-- daily-books-trace:SF-2026-ARXIV-2606-21712:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-00151:start -->
- `SF-2026-ARXIV-2607-00151` — Daily `2026-07-02`；primary `arXiv:2607.00151v1`；Books review `books-review:SF-2026-ARXIV-2607-00151`。

  **已吸收的语义增量：** 新增证据边界：When a context rewrite is segment-decomposable, its transformed KV can be prepared as best-effort lookahead and promoted only at the semantic commit point. This removes work from the critical path without changing context policy, but requires separate main/lookahead state, freshness and cancellation semantics, latency-aware admission and synchronous fallback when slack disappears. 该 delta 已进入 `books/part-05-inference-system/56-inference-scheduling.md#L483`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-00151:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-04181:start -->
- `SF-2026-ARXIV-2607-04181` — Daily `2026-07-07`；primary `arXiv:2607.04181v1`；Books review `books-review:SF-2026-ARXIV-2607-04181`。

  **已吸收的语义增量：** 新增证据边界：A full model replica is not the only elastic unit. A controller can choose replication counts for consecutive Transformer layer segments; the scheduler scatters sub-batches across those replicas, gathers boundary activations and redistributes affected KV partitions during a configuration transition. This reduces whole-instance startup pressure on the evaluated topology but turns activation boundaries, KV ownership and transition coordination into correctness-critical scheduling state. The v1 manuscript does not define atomic configuration publication, route-version semantics or a state-transfer-plus-SLO commit protocol. 该 delta 已进入 `books/part-05-inference-system/56-inference-scheduling.md#L255`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-04181:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-04668:start -->
- `SF-2026-ARXIV-2607-04668` — Daily `2026-07-07`；primary `arXiv:2607.04668v1`；Books review `books-review:SF-2026-ARXIV-2607-04668`。

  **已吸收的语义增量：** 新增证据边界：A generation increments a global epoch; a core joins only after parking its tenant and ACKing that epoch. Each token snapshots requested intersect current-ACKed cores into one generation-tagged participant latch, and barriers wait on the latched count rather than named cores. A core that misses the latch is outside the token, while row work stealing absorbs the missing share. Owner CAS plus idempotent teardown keeps failure paths from leaving a live gang. Scheduler owns requested membership and tenant migration; each core owns its epoch ACK; the generation latch owns the immutable per-token participant set; the inference engine owns row assignment and token commit. Control changes occur only at generation/token boundaries, while model rows and partial sums remain on the token data path. 该 delta 已进入 `books/part-05-inference-system/56-inference-scheduling.md#L358`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-04668:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-00466:start -->
- `SF-2026-ARXIV-2607-00466` — Daily `2026-07-02`；primary `arXiv:2607.00466v1`；Books review `books-review:SF-2026-ARXIV-2607-00466`。

  **已吸收的语义增量：** 新增证据边界：MoE Decode 的成本不仅由 queue length 决定，还由 batch 激活的 distinct expert working set 决定。把 prefill expert signature 与 KV block 生命周期绑定，再在 locality band 内做 load-aware routing，可以复用 expert weights；代价是 calibration/reclustering、signature metadata、load-locality conflict 和 prefix/worker epoch consistency。Dense 或 expert locality 弱时，普通 least-load routing 仍更合理。 该 delta 已进入 `books/part-05-inference-system/56-inference-scheduling.md#L209`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-00466:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-07923:start -->
- `SF-2026-ARXIV-2606-07923` — Daily `2026-06-07`；primary `arXiv:2606.07923v1`；Books review `books-review:SF-2026-ARXIV-2606-07923`。

  **已吸收的语义增量：** Online selectivity learning plus exact per-row ordering makes semantic-predicate token cost query-planner state rather than an opaque LLM charge. 只补这一条机制、non-proof 与旧路径共存边界。
<!-- daily-books-trace:SF-2026-ARXIV-2606-07923:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21868:start -->
- `SF-2026-ARXIV-2606-21868` — Daily `2026-06-21`；primary `arXiv:2606.21868v1`；Books review `books-review:SF-2026-ARXIV-2606-21868`。

  **已吸收的语义增量：** WiSP 把低资源 MoE inference 表述为 expert-weight 与 KV cache 的联合 working set：预测近期 active experts，按相同内存预算在 expert residency、KV 保留与 transfer 间分配。
<!-- daily-books-trace:SF-2026-ARXIV-2606-21868:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-03948:start -->
- `SF-2026-ARXIV-2607-03948` — Daily `2026-07-07`；primary `arXiv:2607.03948v1`；Books review `books-review:SF-2026-ARXIV-2607-03948`。

  **已吸收的语义增量：** 新增证据边界：When output length is heterogeneous and KV grows over time, a queue snapshot cannot express the opportunity cost of admitting a request across future batch and memory capacity. An online controller can compare SLO-weighted benefit with time-indexed batch/KV shadow prices and update those prices from residual capacity plus historical predicted action columns. This makes cross-time commitment explicit but adds a separate production responsibility: output-length calibration must compare predicted with realized service without being misrepresented as the paper's price-update mechanism. 该 delta 已进入 `books/part-05-inference-system/56-inference-scheduling.md#L97`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-03948:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-16488:start -->
- `SF-2026-ARXIV-2607-16488` — Daily `2026-07-18`；primary `arXiv:2607.16488v1`；Books review `books-review:SF-2026-ARXIV-2607-16488`。

  **已吸收的语义增量：** 新增证据边界：Heterogeneous accelerators need a scheduler abstraction that exposes effective compute, memory and communication capabilities without pretending device generations are interchangeable. Best-fit placement must be recomputed across request shape, output-length uncertainty and scale transition delay. 该 delta 已进入 `books/part-05-inference-system/56-inference-scheduling.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-16488:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-16892:start -->
- `SF-2026-ARXIV-2607-16892` — Daily `2026-07-21`；primary `arXiv:2607.16892v1`；Books review `books-review:SF-2026-ARXIV-2607-16892`。

  **已吸收的语义增量：** 新增证据边界：A control-plane optimizer jointly selects GPU groups, per-class KV reservations, routing and prefix reuse; critical-fractile costs and Wasserstein distributional robustness replace one fixed output-length quantile. 该 delta 已进入 `books/part-05-inference-system/56-inference-scheduling.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-16892:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-17175:start -->
- `SF-2026-ARXIV-2607-17175` — Daily `2026-07-20`；primary `arXiv:2607.17175v1`；Books review `books-review:SF-2026-ARXIV-2607-17175`。

  **已吸收的语义增量：** 新增证据边界：replica placement -> joint per-query model/config/quantization/placement admission 该 delta 已进入 `books/part-05-inference-system/56-inference-scheduling.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-17175:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-18631:start -->
- `SF-2026-ARXIV-2607-18631` — Daily `2026-07-22`；primary `arXiv:2607.18631v1`；Books review `books-review:SF-2026-ARXIV-2607-18631`。

  **已吸收的语义增量：** 新增证据边界：The search IR spans parallelism, schedule and kernels. A dry-run reuses the code emitter as the realizability predicate, launch probes catch memory/runtime gaps the static predicate misses, and measured realization overhead is priced back into the search rather than represented as a separate rule list. 该 delta 已进入 `books/part-05-inference-system/56-inference-scheduling.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-18631:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-19704:start -->
- `SF-2026-ARXIV-2607-19704` — Daily `2026-07-23`；primary `arXiv:2607.19704v1`；Books review `books-review:SF-2026-ARXIV-2607-19704`。

  **已吸收的语义增量：** 新增证据边界：Layering / Dependency: request-level semantic coalescing -> representative inference -> member-level reuse under explicit guardrails 该 delta 已进入 `books/part-05-inference-system/56-inference-scheduling.md#L195`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-19704:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-23815:start -->
- `SF-2026-ARXIV-2607-23815` — Daily `2026-07-28`；primary `arXiv:2607.23815v1`；Books review `books-review:SF-2026-ARXIV-2607-23815`。

  **已吸收的语义增量：** 新增证据边界：A relational query plan becomes a stage/operator DAG; the runtime performs operator-granular admission while the LLM engine retains request scheduling, with token-bound memory estimation, KV pinning and deadlock/fallback control. 该 delta 已进入 `books/part-05-inference-system/56-inference-scheduling.md#L304`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-23815:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-25018:start -->
- `SF-2026-ARXIV-2607-25018` — Daily `2026-07-29`；primary `arXiv:2607.25018v1`；Books review `books-review:SF-2026-ARXIV-2607-25018`。

  **已吸收的语义增量：** 新增证据边界：Direct Evolution: raw confidence threshold -> held-out conformal calibration -> prediction-set commit/defer -> multi-tier risk/cost scheduling with explicit assumptions and fallback. 该 delta 已进入 `books/part-05-inference-system/56-inference-scheduling.md#L189`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25018:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-06557:start -->
- `SF-2026-ARXIV-2608-06557` — Daily `2026-08-07`；primary `arXiv:2608.06557v1`；Books review `books-review:SF-2026-ARXIV-2608-06557`。

  **已吸收的语义增量：** Cascade 将 deadline 减去预测剩余服务时间定义为 per-request latency budget，并让调度顺序与 KV restore/prefetch/retain/recompute 共用这一控制量。三模型 production trace 支持作者范围内的 goodput/SLO 结论；服务时间预测误差、深层存储拥塞和跨租户公平性仍会改变收益。
<!-- daily-books-trace:SF-2026-ARXIV-2608-06557:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-08340:start -->
- `SF-2026-ARXIV-2608-08340` — Daily `2026-08-11`；primary `arXiv:2608.08340v1`；Books review `books-review:SF-2026-ARXIV-2608-08340`。

  **已吸收的语义增量：** OpRAG 将 embedding、retrieval、reasoning、memory 和 upsert 降为 resource-aware operators，并用 Arrow zero-copy、persistent worker、bounded queue 与 CPU/GPU overlap 构成确定性执行图。作者在两种 7B/8B 模型和 32K chunks 上测得的增益不能外推到不同 index、并发、尾延迟或远程存储。
<!-- daily-books-trace:SF-2026-ARXIV-2608-08340:end -->

<!-- daily-books-trace:SF-2026-TOPAS:start -->
- `SF-2026-TOPAS` — Daily `2026-08-27`；primary `arXiv:2608.25523v1`；Books review `books-review:SF-2026-TOPAS`。

  **已吸收的语义增量：** 当前书稿 diff 已把以下长期机制写入该 owner：联合选择保留的 prefix 与执行请求，以最长剩余服务路径收益、下游 prefix reuse、迁移/抢占成本和 task aging 评分 post-decision state；并保留边界：结果依赖 synthetic DAG、特定 workflow 与共享 KV budget；生产 fairness、负载漂移和 tail-SLO 未证明。 相邻章节对读：books/part-05-inference-system/55-pd-disaggregation.md#L300;books/part-06-ai-infrastructure/57-what-is-ai-platform.md#L61。PD 只拥有阶段 handoff，平台章只拥有 control-plane contract；跨 workflow 的 prefix-retention/request joint choice 属于 Inference Scheduling。
<!-- daily-books-trace:SF-2026-TOPAS:end -->

- `SF-2026-ARXIV-2602-02987`：[exact v1](https://arxiv.org/html/2602.02987v1) §2.2–7，尤其 bundled/separate 收益与 §4.2；采用阶段收入和完成收益会诱导不同拥塞的目标边界。均质 GPU、固定 chunk/slots、代表长度、Poisson arrivals 与指数 service/patience 是模型条件；流体渐近/平均约束不是 tail SLO 保证。作者硬件校准后事件驱动 simulation 仅为机制说明，不当生产 benchmark。必要原源与具体差异已 root 非作者核，root 实际写后复核通过，日级 Gate 待验；未复现实验。

- `SF-2026-ARXIV-2601-03511` — Daily `2026-01-09`；[IntroLM exact-v1](https://arxiv.org/html/2601.03511v1) §3–6、Appendix B–D.1。原2+2+2=6，Prefill 专用 token 局部 adapter/Decode KV 排除和本地复用—升级重处理是具体接口缺口；生成路径条件不授任意 batch bitwise、标签真值或强模型必正确。§5.3 reliability 假设、分析式时延与训练/校准预算限制保留，未运行代码或复现。jan01_v3实际必要原源与owner写前通过，并实际順读正文、前后邻接与源注POST通过；日级Gate未验。

- `SF-2026-ARXIV-2601-09093` — Daily `2026-01-16`；[exact-v1](https://arxiv.org/html/2601.09093v1)，必要原段见本日PRIMARY/EVIDENCE。6分memory-trigger heuristic取消trace/KV释放具体gap深入；whole-trace弱标签非steptruth，与证明上界negativeexit分开，完成votes与取消人口分别记录。不照抄空T bookkeeping、不授production SLO。root必要源/owner写前通过，root actual正文/邻接与末注POST通过，锁释放；未运行artifact或复现。

- `SF-2026-ARXIV-2601-10274` — Daily `2026-01-17`；[exact-v1](https://arxiv.org/html/2601.10274v1) §II–III必要模型/稳定域、TableI及§IV。2+1+2=5，标准要求、具体owner gap必要深入；只采用 single FIFO/Poisson 条件下 budget 与 service 二阶矩耦合，不采 full-box solver/rounding、global optimum 或生产 batching/PD/tail 保证。实际拟合/模拟及校准费用、稳定退路相邻。未运行实现或复现；root必要源/owner写前通过，root实际两段/前后邻接及末注非作者POST通过，锁释放；日级Gate未授。

- `SF-2026-ARXIV-2601-10245` — Daily `2026-01-17`；[TRIM exact-v1](https://arxiv.org/html/2601.10245v1) §3–5/Table1及A/B1/D1/E/G必要段。2+2+2=6，PRM/累积风险到 recoverability belief 与成本决策的具体接口 gap 深入；不授 PRM 真值、exact sampler、CPT95% accuracy 或 API-KV 零开销。主 API与局部 H100 测速人口分开、solver及prefill/弱模型费用和原策略退路相邻。未核实现或复现；root必要源/owner写前通过，root实际两段/前后邻接及末注非作者POST通过，锁释放；日级Gate未授。

- `SF-2026-ARXIV-2601-09692` — Daily `2026-01-16`；[exact-v1](https://arxiv.org/html/2601.09692v1) §2–4/Tables2–4/A1–2。2+2+2=6，synthetic query覆盖与generated answer标签两独立失效的具体gap深入；consensus profile非truth，generator/pool/extractor/clustering训练统计、完整成本与BBEH负相关/过滤反退相邻。不采用zscore精确recipe或校准正确率保证；未核artifact/复现。root必要原源/owner写前通过并授Ch56窄锁，root实际两段/前后邻接1031–1048及本末注非作者POST通过，窄锁释放；日级未验。

- `SF-2026-ARXIV-2602-09902` — Daily `2026-02-12`；[Routing/User Choice exact-v1](https://arxiv.org/html/2602.09902v1) §3–7/C必要。2+2+2=6，具体owner差额深入：provider/user目标分权与有限慢化存在性；固定iid订阅两model，不称真实throttling；未核实现或复现。必要source独立通过、root实际owner写前通过；实际正文、邻接与末注经root非作者POST通过，窄锁释放；非日级Gate。

- `SF-2026-ARXIV-2602-10004` — Daily `2026-02-12`；[ESTAR exact-v1](https://arxiv.org/html/2602.10004v1) §3–6/A1–2/A5。2+2+2=6，具体owner差额深入：stopproposal/外部acceptance与policy更新后的标签刷新；plateau非correctness/额外branch与费用近正文；未核实现或复现。必要source独立通过、root实际owner写前通过；实际正文、邻接与末注经root非作者POST通过，窄锁释放；非日级Gate。

- `SF-2026-ARXIV-2601-20309` — Daily `2026-01-30`；[SuperInfer exact-v1](https://arxiv.org/html/2601.20309v1) §3–6。2+3+2=7，仅采用TTFT/TBT虚拟滞后主动轮转、实际传输预算與充分写入blocks提前同步；GH200 Grace共享带宽、权重取舍与engine耦合保留，不采SB/SF原prose对调符号、不授通用公平性/硬SLO。必要原源/owner已 root 非作者 PRE 通过；root 实际正文/邻接/末注 POST 通过，未运行代码或复现，非日级 Gate。

- `SF-2026-ARXIV-2602-11530` — Daily `2026-02-14`；[exact-v1](https://arxiv.org/html/2602.11530v1) §III–IV/Alg1–2、§V。只采用 phase 队列/Pacer 抢占与 memory-aware 阶段迁移，保留模拟、trace/model 匹配、短答案及迁移成本；QoE/TPOT 与 TTFT 分账，不授 TTFAT gate 或生产 SLO。 root 必要源/具体 owner PRE 通过并授单文件两段窄锁；实际两段正文、前后邻接与本末注经 root 非作者 POST 通过，窄锁释放；已落实。未运行代码或复现实验，非日级 Gate。

- `SF-2026-ARXIV-2602-23036` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23036v1)，必要原证与实际 owner 差额见当日对应 core/owner packet。新执行者非旧packet作者定点独核后在获锁 owner 窄写；作者已顺读正文与完整前后邻接，root 非写入者实际正文、完整邻接与自身末注 POST通过，窄锁释放。仅采用正文限定机制与反侧，不授代码核验、实验复现或日级 Gate。

- `SF-2026-ARXIV-2601-07965` — Daily `2026-01-15`补充；[exact-v1](https://arxiv.org/html/2601.07965v1) §2.1–3.5、Appendix D/Alg1。2+1+2=5，offline small-confidence-bin uplift到online full-small-answer升级分支具体差额深入；marginal非conditional校准、有限accuracy/ratio非SLO、双模型离线与沉没small生成/重prefill费用近文；cleaning pseudo-label不传真值。review_jan15_delta必要原源/actual owner PRE通过，root授单段+自身末注锁；作者实际正文/完整邻接及本末注已顺读，review_jan15_delta非作者actual正文/完整邻接及本末注POST通过，锁释放。未核实现/复现，非DAY。

- `SF-2026-ARXIV-2601-08113` — Daily `2026-01-15`补充；[exact-v1](https://arxiv.org/html/2601.08113v1) §III-C/D、IV-A–D、V/A。2+2+2=6，主动cooling慢actuator与TP/DVFS快执行差额深入；forecast失配、双费用账本、重配置/KV transition与独立硬保护近文，不采冲突温度recipe/平均latency→P99。review_jan15_delta实际原源/owner PRE通过，root授单段/自身末注锁；作者actual正文/完整邻接顺读，review_jan15_delta非作者actual正文/完整邻接及本末注POST通过，锁释放。未核实现/复现，非DAY。

- `SF-2026-ARXIV-2601-08135` — Daily `2026-01-15`补充；[exact-v1](https://arxiv.org/html/2601.08135v1) §III/Alg2、Eq23–28/IV。2+2+2=6，task-reference→packet actualconsume/deadline与渐进stop差额深入；entropy非percase正确、重复server/MLP/传输费用与deadline不足退路近文，不采用Eq25冲突recipe/M²零超额推断。review_jan15_delta实际原源/owner PRE通过，root授单段/自身末注锁；作者actual正文/完整邻接顺读，review_jan15_delta非作者actual正文/完整邻接及本末注POST通过，锁释放。未核实现/复现，非DAY。

- `SF-2026-ARXIV-2603-16104` — [Helium exact-v1](https://arxiv.org/html/2603.16104v1)必要§2 Scope/3–7/Tables1–5/9；采用模板前缀树+依赖与nested soft schedule、KV/输出缓存分责，限定同model/local/static批量结构。Greedy不授跨runtime exact identity、token-cost MILP不授physical/SLO最优，预热/profile及跨baseline路径、metadata抽象差异保留；未核代码/复现实验或精确AppB复杂度证明。

- `SF-2026-ARXIV-2603-17456` — [MFS exact-v1](https://arxiv.org/html/2603.17456v1) §3–7/A.1/B；采用 relative-layer/剩余预算驱动 Defer/Promote 的网络接口与 soft Scavenger 人口分账，不采全局 LLF 最优、全人口硬 SLO、正常 Decode 收益或 headline 倍率。RTX3090 实测1个输出 token/TTFT 与256 server模拟分开；保留 controller、预测、软延后最终完成及全费用边界。未核代码或复现实验。

- `SF-2026-ARXIV-2603-17729` — Daily `2026-03-20`补查；[SARE exact-v1](https://arxiv.org/html/2603.17729v1)必要§2–4/Limitations、A.1/T4–6及C。2+1+2=5，仅类别support/候选歧义共同路由；保非归一rank得分、统计人口未闭不采Hoeffding证书、support自评非独立校准、候选/经验反退、高触发和全费用，不采全集可靠、免费训练或在线SLO。未核代码/未显示prompt图片或复现实验。

- `SF-2026-ARXIV-2603-21257` — Daily `2026-03-25`补03-24；[exact-v1](https://arxiv.org/html/2603.21257v1) §3.1～3.2、§4.1 footnote3、§4.2～4.3、§5。2+2+3=7，仅采用stage自治与ready/allocated前提、proactive allocation请求及context/query成本分估；80GB GPU/400Gbps、TTFT-only、baseline单request、Poisson/SLO定义与HBM回退保留，不采跨资源SJF/LSTF普遍最优或Decode收益。未核实现或复现实验。

- `SF-2026-ARXIV-2603-22206` — Daily `2026-03-25`补03-24；[exact-v1](https://arxiv.org/html/2603.22206v1) §3/Alg1、§4/Figs5～7/Table1；2+2+3=7，model-conditioned总剩余token、首次routing/后续affinity与prediction-lifetime接口；APPS/MATH平均per-token而非P99，aging iteration无wallclock保证，真实router/predictor费用与漂移保留。未核实现或复现实验。

- `SF-2026-ARXIV-2603-26498` — Daily2026-03-31补03-30；[exact-v1](https://arxiv.org/html/2603.26498v1) §2–4/Fig8/Figs10–15，2+2+2=6。仅 per-model latency×KV 资源分类与队列/aging 分责，保 naive 分类/重请求反退、bounded aging 非 formal guarantee、相对 SLO 及全部 profiling/preemption 费用；不授54%/78.5%普遍数字或多节点生产保证，未核实现或复现。

- `SF-2026-ARXIV-2604-10907` — Apr15补Apr14；[RouterWise exact-v1](https://arxiv.org/html/2604.10907v1) II/III/IV-B–D/Prop1–3/Alg1–3、V–VII。2+2+2=6具体setup latency-load×traffic份额接口缺口深入；保mean非tail/quality proxy及profile模型非全配置实测、MPS cap非隔离/实利用率、搜索过滤人口与profiling/训练/迁移费用，不照全局最优/Alg3初始化顺序/87%通用收益。A10080GB PCIe/vLLM有限profile；precision/长度/并发/p99未披露，未核实现/复现。root必要Source/date/current owner/逐字PRE通过授两段+本人注窄锁，root实际正文/完整邻接/本人注非writer POST通过，作者仅同步本注并实读回，Ch56窄锁释放，不授DAY。

- SF-2026-ARXIV-2604-15186 — Daily2026-04-18补Apr17；[Scepsy exact-v1](https://arxiv.org/html/2604.15186v1) §3–6/Eq1–2、§7.1–7.5/§9。仅trace-derived n/p统计需求→fraction/TP/replica共同分配与拓扑放置，不改实际DAG/不授tail保证；跨LLM并行、bimodal/tool限制、16RTXA6000/100GbIB、baselineengine/prefix差异与低load/search反侧保留。root必要Source R2、日期/实际owner/逐字PRE R4及实际小标题/两段/完整局部邻接/本注非writer POST R5通过；作者只同步本注并实际读回，窄lease已由root R6实际释放。未核代码或复现，不授DAY。

- `SF-2026-ARXIV-2604-20503` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20503v1)A5必要机制/评价与直接反侧，2+2+2=6，A7具体owner差额深入。有限命题/失败退路与全费近文，不授全部主张/安全或生产SLO；root必要Source、实际插点/逐字PRE通过并授两段与本注窄lease，作者已保存并顺读完整邻接；root非writer实际新正文/完整前后/本人注POST通过，窄lease释放，仅行政同步；未核代码/复现，不授DAY。

- `SF-2025-ARXIV-2504-20828` — Daily2025-05-01补Apr30；[Ascendra exact-v1](https://arxiv.org/html/2504.20828v1)§3.3–8/Alg1/Table2/§10必要Source，2+2+2=6，双池状态边界差额深入。仅未开始Prefill请求换池/无已生KV移动，保两池仍Decode、HP积压/抢占、meanTBT非tail、有限配置/丢弃人口及完整容量/profile费用；不授通用无费迁移或生产SLO。Newton§44/46实际Source/具体owner/逐字PRE通过，root授预算失准段后指定单段/marker/本人注；Godel按稿保存，Newton§51一次非writer实际完整新增/两侧/本人注POST通过，root实际消费接纳并释放指定单段；本注仅同步既成事实，未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2506-24045` — Daily2025-07-02补Jul1；[exact-v1](https://arxiv.org/html/2506.24045v1)§2.4/3–9及current必要域，2+2+2=6，HEG/恢复边界/双负载带宽dispatch具体差额深入。仅受限SoC接口，保单reactive/不过RAM、kernel不可中断、258V profile与125H实验差、CPU-only baseline/均值TTFT人口与后台吞吐反侧，全部费用近文；v2更强AB不回填，未核代码/图像点值/复现，不授硬实时/零开销/通用效果。Newton§7必要Source/6分与具体gap通过，root已核逐字PRE与当前完整邻接并授本单段及本人注窄位；Godel按许可保存并顺读新增/完整两侧/本人注，Newton§11一次非writer实际完整新增/前后/本人注及限定diff POST通过，root已实际完整消费接纳并释放指定窄位；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2507-00507` — Boyle，Daily2025-07-03补Jul2；[LLM-Mesh exact-v1](https://arxiv.org/html/2507.00507v1)§2–8/式1–2必要，2+2+2=6，compute shadow准入/异步KV计划与物理完成双视图差额深入。保mean长度/经验margin非硬界、累计期限非逐token保证、CPU/饱和/混大模型反侧与profile/迁移全费；不授通用PagedAttention复制/无OOM或SLO保证，不回填currentSLINFER。未核全曲线/代码/复现。root§34必要Source/唯一owner/38.1逐字PRE通过并授本位，Boyle已按批准稿保存本段与本人注，root§35已实际完整新增/完整两侧/本人注非writer POST通过并接纳，本指定窄位生效释放；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2509-00195` — Noether，Daily2025-09-04补Sep3；[exact-v1 FlashTTS](https://arxiv.org/html/2509.00195v1)§4–6.4/A.1–A.2必要假设，2+2+2=6。未来epoch/普通queue优先与memory/prefix预算，仅此Ch56差额；v1题名不混v2 FastTTS，不采随机exactness、prefixglobal/roofline最优或Cloud匹敌/SLO通则，保采样/长度/指标人口/个别退步/全费及按步barrier退路，未核实现或复现。Ohm§17/19必要Source/分数/具体owner/PRE通过，root已协调仅06914完整第二段后/Future-state Reservation前本单段/独立marker/本人注；作者已实际保存并完整自读；Ohm§22一次真实非writer完整新增/完整直接两侧/本人注POST通过，按root协调授权本指定窄位已生效释放；仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-13496` — Daily2026-05-15补May14；[exact-v1](https://arxiv.org/html/2605.13496v1)§3–6/Eqs1–11/必要Alg描述与直接反侧，2+2+2=6/慢时间多目标proposal与capital控制具体差额深入，readerR79一次必要评价/actualowner独核。保仿真/TTFT surrogate非逐requestSLA、reward/投影/veto资格未闭、Balanced反退/PHV人口与全费；不授公平/IR/Nash/生产节能，current仅v1，未核实现/复现。

- `SF-2026-ARXIV-2610-06597` — Daily2026-10-07 Oct6；exact-v1 §3–4/T1–6/A1–4/B4必要；harness-engine消息作用域/意图需求能力结果分责，保100%load吞吐反退、citation质量差异、开发profile冻结与全部协调费用，2+2+2=6。未核artifact/复现；oct11_missing必要Source/date/owner及修订后逐字PRE通过，root总窄授权，作者已保存并自读；实际非作者POST另记，不预整日验收。

- `SF-2026-ARXIV-2610-04537` — [exact-v1](https://arxiv.org/html/2610.04537v1)，Daily2026-10-07/Oct6窗，2+2+2=6；§2–5/T1–4/A1–5，UMA phase-admission/drain双账，cap≠active/TimeGate反侧/非E2ERAG。reader2 R2-11必要Source/date/owner通过，literal PRE/实际POST另记，未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2509-04827` — Carson继任Noether，Daily2025-09-09补Sep8；exact-v1 §3–6/Eq4–10/T1/A–C必要域由Noether/Ohm16实际读，Source/六分/具体owner/逐字PRE复用Ohm23，2+2+2=6。仅离散freq/batch边界的Decode路由与阶段控制分责，保PrefillRR、预测非SLO/最优、T1反侧/吞吐与全费，GPU能量非设施总量；不采用Eq2/3指数recipe。未核代码/复现；root本次授本单段/独立marker/本人注，已真实保存，Zeno33一次实际完整新增/完整两侧/本人注非writer POST通过，本指定位生效释放；仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-23057` — Daily2026-05-26补May25；[ModeSwitch-LLM exact-v1](https://arxiv.org/html/2605.23057v1) §4–6/T1–3，2+2+2=6，具体请求级mode差额深入。只采用请求边界固定模式与最终目标/路由分类分责；保known benchmark标签、质量反退、完整装载成本和固定配置/FP16退路，不倒灌后版RequestRouter。指定reader必要Source/actualowner/逐字PRE通过，root授本两段及本人注，指定reader已实际重读保存正文、完整直接两侧与本人注，唯一非writer POST通过，窄位生效释放；未核实现/复现，不预授DAY。

- `SF-2026-ARXIV-2606-00946` — root，Daily2026-06-03补Jun02，exact-v1 §4–5/B必要，2+2+2=6；必要Source/actual-owner与原单段PRE经独立reader R100通过。只policy-dependent决策快照/所选反馈、有界近期/多样回放与heuristic退路；保range非OOD保证、贪心/cache反侧、tie配方边界、V100功能混杂与专用资源/全费，不采无偏/普遍收敛、完整调度recipe、全局最优或生产SLO。未核图像素/代码/复现，原单段已实际保存并完整自读，R102唯一非writer实际完整新增/直接两侧/本人注POST通过，实际I生效、窄位释放；未授DAY，不第三有效Source/PRE。

- SF-2025-ARXIV-2510-17015 — Socrates，Daily2025-10-22补Oct21；exact-v1 §3–5/IV-B/C必要，2+2+2=6，仅应用KV token-time成本→virtual finish tag调度差额。保固定模型/均匀耗时、预测误差与非抢占粒度、部分JCT反退和全费；不采cmax单位/误差未闭的硬delay或公平SLO，未核代码/复现。整体PRE/真实SAVE/自读/sole actualPOST见本日canonical实际层。

- `SF-2026-ARXIV-2610-33501` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.33501v1) 首次必要3–5/A1–2/B/6.1–4/C直接反侧由sole独核，2+2+2=6。Author只4.1–2拟采authority/KV账/assist与2507.00507→CALVO两完整肩/Ch55/57交接，不第三Methods。Finishpeak最大值未明从实际max-output bound构造/超界处理，不把hardtokenlimit字眼当bhat线上oracle/全KV容量硬保证；CPU可等unreadyFIFOhead/migrationreserve，assist等当前GPUstage，非无阻塞/fairness/worstcase证。BF16 bothpaths/AVX512+oneDNN，hostregister/CPUReady→GPURunning→GPUDone、copy全layerready/deferredswapin mark不改owner/CPU下一batchyield、prefillcopygroupdrain后才复用staging均保。Azure首2000是length-preserving syntheticprompts/重复tokenID禁prefixcache，fixedseed exponential重定rate，非原productionarrival/质量验证；vLLM0.22.1无hostoffload、NEO Qwen兼容patch/新kernel不能唯一归scheduler。Code短22output时Qwen vLLM normalizedlatency优，Conversation vLLM P99ITL/TPOT更低，host120→240GiB plateau/30–60ITL更低。P99ITL逐tokenarrivalgap vsTPOT逐requestavg，thresholdinterpolate不extrapolate，无独立runCI；assist hostlaunch/CUDA可重叠，barstack非串行总wall，NUMA/CPU TP/profile不授全局tail最优。DOIregistered27 04:05:12Z/title/findable/arxiv.content联唯一v1Sat24 07:10:20UTC/NoComments闭BJT27。未核代码/实际模型质量或复现；root只授00507后/CALVO前两段及本人注，actualPOST以后到REVIEW为准。

- `SF-2026-ARXIV-2610-33923` — Daily2026-10-28补Oct27；[Queuing for Inference exact-v1](https://arxiv.org/html/2610.33923v1)§2–4/5/A/B拟采用域首次必要，2+1+2=5，仅single-server只running-job驻留的growth/slowdown/restore-work共同建模与有限门限候选；Poisson/iid/知分布不知individualsize，不授真实batch/crossrequest占用或LLM集成。§2 a为intrinsic work、S=q(L)，§4用S>rθ却costγg(rθ)时钟不统一；ellC1/β.5/θ3/L2.5得S4会触发而intrinsic未达3，若用Sclock须g(q^-1(3))=g(2)，此为缺口说明不是私补实现，不采用式9/完整MRT/最优θ。StrictDHR/tie/zeroquantum/c(a)>0才无限switch反例，不影射有限quantum Gittins必不稳；γ0不严格缩stable。MLPT级内FCFS/nonpreemptive/末级完成、Remark1即无其他job也demote+restore，arrivaldependent另策略不授等价。§5 simulation100k+20kwarmup/8seeds/pairedtrace/1SE，lognormal(5,.9²)/β.39/γ.1；未真实g/C/β/γ校准、queuecap/HW/quality/tail验证，θ数值搜索/经验区间不作通用knob，轻载近同/高cost粗quantum或FCFS退路保。唯一v1Sat24 21:29:03UTC/NoComments，DOI findable/title/arxiv.content registered27 04:14:39Z联合公告界BJT27。未核代码或复现；sole首次必要/date通过，root授preemption完整段后/ContextTransformation前两段+本人注，author实际SAVE与完整新增/两肩/note自读，待sole一次actualPOST不预I。

- `SF-2025-ARXIV-2511-00807` — Daily2025-11-05补Nov04BJT；[FREESH exact-v1](https://arxiv.org/html/2511.00807v1)§2–4/式1–6/T2/A.3/T4、C.1必要，2+2+2=6，多时间尺度LME/partition与LLF低争用反侧差额深入。保simulation/testbed、预测/内部deadline非SLO、MIAD理论非任意离散收敛、原T2百分比对调不采、全费与FCFS退路；未核代码/图像素/部署复现。PRE与实际SAVE/fullselfread/sole-readerPOST只依本日canonical真实记录，不由本注预签。

- `SF-2025-ARXIV-2511-00603` — Daily2025-11-05补Nov04BJT；[EPARA exact-v1](https://arxiv.org/html/2511.00603v1)§3–5/B必要，2+2+2=6，仅input频率/单请求deadline与request副本/service分片两级调度差额深入。保frequency比例goodput、frame/KV/过期结果、陈旧目录/加载/全部offload费、baseline支持差异与sim/testbed分层；未核A完整证明/全图像素/代码/复现，不采近似界/2.1x生产或MPS隔离保证。完整PRE/SAVE/fullselfread/sole实际POST仅本日canonical后到事实，本注不预签。

- `SF-2026-ARXIV-2611-04032` — Daily2026-11-05窗Nov04；2+2+2=6；root R86 exactv1 §3.1/3.2/3.4/3.6/5.1/5.4/5.6/5.7/5.10/7/E必要与actualgap深入；固定step-v-可迁工作/graph阶梯/anchor资格及请求DES，保fieldcheck非kernel等价/filters与covered人口、MI355X非跨GPU/误差分层/推断MTP与全费。作者实际读当前完整双肩及相邻交接接受唯一完整PRE；未核代码/实现或复现，窄SAVE/fullselfread后root sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2025-ARXIV-2511-07396` — Daily2025-11-12补Nov11；C3PO exact-v1 §3–5/C/C1/D/F/G必要由same sole R83首次实际备、writer消费，2+2+2=6，参照regret-v-truth及Cal筛选后成本资格gap深入。保固定policy交换性/多候选后选择、C等事件与k>N/空可行集、D联合概率和真可行集缺层、MPM弱/多预算反退与API美元非latency/全费；不采原中心cost/PAC最优/全域或净服务保证。未核全E/G/H、图像素/代码或复现；完整PRE/真实SAVE/fullselfread/sole实际POST仅本日后到事实，不预签。

- `SF-2025-ARXIV-2511-07399` — Daily2025-11-12补Nov11；StreamDiffusionV2 exact-v1 §3–6/T1–2/A–C及官方PDF18页中Fig9/10/11/16/17/18必要由same sole R108首次实际备、writer消费，2+2+3=7，仅短chunk/streambatch、去噪/层流水与VAE瓶颈/时限分责gap深入。保一步-v-四步/480p-v-512²数字原冲突、H100 NVLink-v-4090 PCIe、FP16/BF16峰值1979含sparsity、BT供给非deadline证书、KV/convstate刷新与可选训练/全费；不采全负载严格SLO、混卡nearlinear、无限质量/零训练或普遍净速。未核其余全部图/演示/代码或复现；全文PRE/真实SAVE/fullselfread/同sole实际POST仅后到层，不预签。

- `SF-2025-ARXIV-2511-06724` — Daily2025-11-12补Nov11；Argus exact-v1 PDF§2–6/Eq1–3/Alg1/pp6–8公式实际渲染由sole R260首次必要、writer消费，2+2+2=6，仅理想quality H-v-worker容量F-v-概率迁移/派发gap深入。保PickScore相对阈非truth、AC近邻noise非exactcache/SM单策略、loadcost未入规划、打印binary×flow非纯线性和任意D最优反例52-v-5；不反更强共同convex/Monge资格也不补实码。8A10080/FP16/768²/50steps/b1与Twitter/SysX到达-DiffusionDB prompt、成功内quality分母/退步/故障及186人范围保，全profile/训练/网络/加载/回归费。未核其余图像素/源码/系统复现，不采逐请求质量/全故障透明/通用最优或净速；PRE/授权SAVE/fullselfread/same sole实际POST以后到canonical。

- `SF-2025-ARXIV-2511-05882` — Daily2025-11-12补Nov11；exact-v1首次必要writer/sole R309，2+2+2=6，仅逐event最大source相似→sequence最弱支持→两consumer gap深入。保sourcegold/target未标非全无监督、minmax目录/长度依赖、正BCE印max方向未闭、targetgeneral预测label RAG非truth、g1高recall/选中人口与阈值选择/全消融和费用未齐；未来proprietary回训不作已有机制。未核图像素/源码或实训，全部解析/embedding/meta/index/LLM/回归费保；全文PRE/窄SAVE/fullselfread/sole实际POST仅本日canonical真实层。

- `SF-2026-ARXIV-2607-01088` — Daily2026-07-03补Jul02；2+2+2=6，exact-v1§3–4必要，same sole R72 Source。仅obligation-v-goal容量与同步physical-loop rate差额深入；保p99profile-v-meanloop、低负载cap反退/64robot97.23%、合成fleet-v-Franka功能和全部profile/solver/standby费用。未核源码/生产/故障注入，不授硬SLO/控制安全；PRE/SAVE/POST依后到事实。

- `SF-2026-ARXIV-2611-13412`：Daily2026-11-12，exact-v1 §2–8/T1–3，2+2+2=6/R11标准；仅已接纳人口的turn-boundary park与新admission恢复差额深入。保传统working-set策略非新算法、D非物理页真值、无逐block eviction证据、有限单卡trace-shape及全费，不授生产稳定/SLO；未核代码/复现。

- `SF-2025-ARXIV-2511-19847` — Daily2025-11-27补Nov26，exact-v1 II–V/Alg1/Eq1–20必要、2+2+2=6；只最终内容传输-v-生成step/batch共同预算gap深入，保RTX3050/DDIMCIFAR10拟合、20device/静态等size模拟、PSO非全局证明/失败population与全费。不授在线真实尾SLO/普遍最优，未核代码或复现；PRE/实际POST只本日后到记录。

- `SF-2026-ARXIV-2607-06503` — Daily2026-07-09补Jul08；原2+2+2=6，exact-v1 Method/Alg1、ExperimentalSetup、全部主要Results/Discussion必要；只episode需活过全部门的success-recall/各round暴露与剩余成本差额深入。保100tasks×8episodes/20划分非独立训练数据、hidden teacher-forcing重放、默认margin经验、validation搜索46656候选不能由逐点CP授同时保证、同task重复相关与全费；不采用未闭global certificate/通用低数据阈值、无损质量或tokens=wallclock，未读无关A/B全附件或执行复现。完整PRE/实际POST依本日后到，不预I。

- `SF-2025-ARXIV-2512-03416` — Daily2025-12-05补Dec04；exact-v1 III–VI/Algorithm1/TI–II必要，2+2+2=6，阶段容量单位/模拟长度predictor差额深入。仅到达-v-profiled释放容量与固定convertible缓冲分责；保模型/TP/BF16/SLO/预缓存、模拟85%预测、baseline预算差和全费，不采统一80–96%、任意网络或生产保证；未核实现/复现。PRE/SAVE/POST依本日本轮canonical真实后到层。

- SF-2025-ARXIV-2511-22749 — Daily2025-12-02补Dec1；2+2+2=6，R106必要通用标准/R208实际gap，§152仅model-specific hard/easy hidden-v-externalproxy与topK路由资格深入。保referencefamily/量尺未闭、oracleunion非单答/强model反优、云calls非全费/openonly非隐私，不采新design泛化/免验证；未核代码复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-22880 — Daily2025-12-02补Dec1；2+2+2=6，R121必要标准/R212实际gap，§155仅rank需求profile/预测-v-物理hostpool副本及router/map深入。保远端两GPU中转回存/更新非完整协议、4instanceTP4/weakscale/伪adapter与SLO分责及全费，不采最优/强SLO/零copy；未核代码服务复现。PRE/SAVE/POST据实际。

- `SF-2025-ARXIV-2512-06093` — Daily2025-12-10补Dec09；R62 exact-v1 §3–7/Alg1/T1–3/Fig7–9caption标准有效复用，原2+2+2=6；仅请求分布/serving形态→离线microbatch×layer-chip图映射Ch56差额深入。保36chiplet/12nm1GHz/GPT3与ShareGPT/CNN-DM、120×200搜索/约5min/全费，非current-v3 Bayesian硬件采样；未核实硅/全部实现/复现，不授SLO，完整PRE/SAVE/fullselfread/solePOST以后到事实。

- `SF-2025-ARXIV-2512-14142` — Daily2025-12-18补Dec17；2+2+2=6，same sole R32标准必要，writer另读§4.1–4.4/Alg1，仅父request事件队列/segment抢占粒度gap深入。保输出长度oracle、API均值、GPT-J6B单A10080/Vicuna13B双A10080/1–5QPS/30–90%可用内存、平均JCT非tail与全部状态/搬运费；不采NP-hard proof/全最优/硬公平或生产SLO。未核实现/复现；完整PRE/SAVE/selfread/actualPOST依本日事实。

- `SF-2025-ARXIV-2512-12928` — Daily2025-12-17补Dec16，2+2+2=6；§41/R58/R279标准与§172 exact-v1§2/E1–3/4.1–4.4/E4–9必要接口复用，仅固定tokengain→local时间/urgent密度→按localpolicy全局边际gain及保容量交接gap深入。保首tokenbuffer/固定deadline非反弃用公平保证、fractionalknapsack假设与tbudget分母/online校正未齐、异步状态/colo仅prefillgain、低权反退/同xLLM非官方全framework及全费；不采硬SLO/真实全局最优或净倍率，未核全部图像素/实现/运行复现，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2026-ARXIV-2611-23558` — Daily 2026-11-20（11-19 窗）；[exact-v1](https://arxiv.org/html/2611.23558v1) §3、§5、§6–7，2+3+2=7。仅采用根/活跃子任务共享理想服务额度、独占工作加权与相对公平/绝对扩容信号分责。主实验 15 个真实 GPU/trace 组合仍有 Azure/H100 公平性退化及吞吐低于基线；大规模是无 host offload 的模拟，不证明关键路径端到端、硬公平或在线保证。未核实现或复现；独立复核以本日原始记录为准。

- `SF-2026-ARXIV-2611-18392` — Daily2026-11-17；exact-v1 II-B/C、III/IV、B/C/H/K必要，2+2+2=6，仅policy-conditioned residual人口校准budget差额深入。保8kfit/200krank与floor/fmin、逐请求gap/allarrivals、frozenV4匹配、PD低于90/单pair与TTFT反侧、shard非全文质量和完整成本；A只statement非全proof，不采代码/复现/通用SLO。PRE/SAVE/POST依真实后到层，不预I。
- `SF-2025-ARXIV-2512-16134` — Daily2025-12-20补Dec19；2+2+2=6，R106 exact-v1 §3.2/4–6/T1。仅错峰不可抢占Prefill、真实就绪和入口分账；保 H800/DeepSeekV3、3P1D/TP4 DP8 EP32、不同短长chunk、低负载mean及独立decode15%不能相加，保全信令及回归费，不采全局liveness。
- `SF-2025-ARXIV-2512-16070` — Daily2025-12-20补Dec19；2+1+2=5，R109 exact-v1 §3–6。仅文档候选、实际反馈采样和 heldout RMSE 分账；保四传统程序/2vCPU/4GB/10次/10seed/RQ2、X264反侧、77/112与89/112非同口径、题名Copy非撤回及全费用，不采近期版本或真实LLM净调优承诺。

- `SF-2026-ARXIV-2609-04774` — Daily 2026-09-08（补 09-07），[exact-v1](https://arxiv.org/html/2609.04774v1) §5.2–7.2、§8、§9.1–9.4，2+2+2=6，仅固定 Prefill GPU 池的跨时间尺度重组、pending KV 重校与跨 CP degree 复制差额深入。保同预算回放、预建组、排空和非瓶颈 Decode；缓存消融是复制与回收整体，未核代码或复现，不授逐请求或生产 SLO。独立复核见本日记录。

- `SF-2026-ARXIV-2609-38386` — Daily 2026-10-02（补 10-01），[exact-v1](https://arxiv.org/html/2609.38386v1) §3–4、§5.1/Table 1、§6、§9，3+2+2=7。只吸收 mixed prefill 反馈时钟错配的反证；保合成 16,384/256 token、1 请求/s、单 A100 BF16 0.6B、三组配对、P99 TTFT 反退与 8B/32B/双卡未泛化。完成事件反馈是待验设计，未运行实现或复现，不授生产、端侧或通用 SLO。独立写后判断见本日复核。

- `SF-2025-FLASHINFER-024-POD` — [W13](../../papers/2025/weekly/2025-W13/README.md#4-证据与知识整合)；[`v0.2.4 pod.py`](https://github.com/flashinfer-ai/flashinfer/blob/v0.2.4/flashinfer/pod.py) 的 plan、run 和 URI 分派，[#956](https://github.com/flashinfer-ai/flashinfer/pull/956.diff) 撤 AOT binding/build。只采 kernel 执行与上层准入/槽位分责；源码 03-29、PyPI 首件 03-30，不混作同日可用性。未运行 JIT/GPU 或混批，不授默认开启、兼容性或性能；写后独立复核另记。
