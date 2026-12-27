# 第52章 分布式推理 Runtime：以 Dynamo 为例

**Knowledge Tree:** Part V Inference System：为什么推理是 AI Infra 的核心战场
**Stable Knowledge Node ID:** `INFER-DYNAMO`
**Legacy Chapter:** Ch48
**Status:** 本版定稿

**Roadmap Intent:** 协调多 worker 的 request、control 与 KV state paths。

## 本章要回答的问题

vLLM、SGLang 和 TensorRT-LLM 已经能够执行模型，为什么还需要 NVIDIA Dynamo 这样的 distributed inference runtime？当 Prefill、Decode、KV Cache、routing 和 autoscaling 分散到多个 workers 后，谁维护请求路径、状态可见性和资源闭环？

本章的核心判断是：**Dynamo 位于 inference engine 之上，通过 request path、control path 和 KV state path 协调多个 worker pools；它优化的是分布式能力交付系统，而不是替代底层模型执行引擎。**

本章以 2026 年 7 月可见的官方 architecture 为边界。Dynamo 仍在快速演进，组件名、CRD 和 backend integration 可能变化；本章只保留架构不变量。

## 单个 Engine 为什么不够

单机 Serving engine 可以管理本地请求与 KV blocks。但规模扩大后会出现：

- 多个 replicas 中，哪个已经缓存目标 prefix？
- Prefill 与 Decode 是否应使用不同 GPU/parallel shape？
- KV state 怎样跨 worker 传递？
- Worker 扩缩容后，router 怎样发现新 capacity？
- Cache 是否应该进入 CPU/SSD 层级？
- Worker failure 后哪些 state 仍然有效？

普通 round-robin load balancer 只分散请求数，不理解 KV locality、phase、queue pressure 与 transfer topology。它可能把请求送到没有 prefix cache 的 worker，也可能让 KV 穿过代价很高的网络路径。

## 从 2025 Launch 到后续三路径架构

2025 年初始发布已经把 smart router、planner、distributed KV manager、PD disaggregation 与
NIXL 放在同一 distributed inference 问题中；后续文档才逐步把它们整理成 request、control、
state/events 三条路径。后者可以用于解释同一 source family 的演进，却不能证明 launch day 已有
相同 class、metadata schema、recovery 或 API stability。

这条演进背后的约束变化是：单 engine 的 local request/KV state 已不足以支持 phase-specific
pools、跨 worker reuse 与独立扩缩容。获得全局 locality 和 capacity feedback 的代价，是 index
freshness、transfer completion、planner oscillation、KV layout compatibility 与 partial failure 进入
正确性边界。短 prompt、低 reuse、高 network tail 或希望缩小 failure domain 时，aggregated engine
仍然是合理分支；Dynamo 不是单机 runtime 的替代声明。

## 三条系统路径

### Request Path

```text
client
-> frontend
-> router
   |-> aggregated worker: Prefill + Decode locally -> streamed response
   `-> Prefill worker -> compatible KV handoff -> Decode worker -> streamed response
```

这是 latency-sensitive data path。Frontend 归一化请求，router 根据 load、KV overlap 与 topology 选择 workers，底层 backend 可以是 vLLM、SGLang 或 TensorRT-LLM。

这里的 `router` 是逻辑职责，不要求永远与 frontend 同进程。规模扩大后，请求接入与
worker selection 的扩展维度不同：frontend 随连接和请求流量扩展，selection 则依赖全局
load、KV index、topology 和 policy state。将 selection 独立成服务可以让多个 frontends
共享决策状态，但也会在 request path 增加一次远程调用和新的可用性边界。

### Control Path

```text
runtime metrics
-> planner
-> desired Prefill / Decode capacity
-> connector / operator
-> worker placement and scaling
```

它不参与每个 token 的数值计算，而是根据需求持续调整 capacity。Control loop 必须足够快地跟踪 workload shift，也必须避免因 measurement delay 产生 oscillation。

### State / Events Path

```text
KV block lifecycle
-> KV events / visibility
-> KV-aware routing
-> KVBM tiers
-> NIXL transfer
```

Router 需要知道“哪里可能有 cache”，Decode worker 则需要真正获得 KV data。Metadata/event propagation 与 data transfer 是不同路径；看到 event 不代表 bytes 已经可读。

这条边界还可以再向前推进一步：workflow graph 中的普通 **data edge** 传递输入输出，而 **state edge**
传递可复用但带兼容条件的运行时状态。后者不能只携带地址；至少要绑定 model、tokenizer、position、
branch 等 compatibility identity，并定义 `fork / compose / transfer / evict / recompute` 的合法操作。
Scheduler 因而不只是“把已有 KV 搬到另一个 worker”，而要在 transfer 与 recompute 之间做显式选择，
并在 identity 不兼容时拒绝复用。数据量小、复用概率低或状态身份不可靠时，重新计算仍可能比迁移更便宜、更安全。

Agent workflow 可以声明哪个后继节点可能消费这条 state edge，却不拥有 KV 兼容性判定；兼容规则、
可见性和传输完成仍由 inference runtime 控制。这样 orchestration 能利用状态，而不会把 cache correctness
泄漏成 Agent 自述或图级 hint。

## NIXL 解决哪一层

NIXL 为 GPU、CPU 和 storage memory domains 之间的数据移动提供 transfer substrate，并可利用 NVLink、PCIe、InfiniBand/UCX 等路径。它解决“怎样移动 bytes”，不决定请求是否值得迁移、选择哪个 worker、何时 admission 或 cache 保留多久。

这些属于 router、scheduler、KVBM 和 planner policy。高速 transport 可以降低 PD 代价，却不能证明 disaggregation 对所有 workload 都更优。

用第 36 章的通信分层来看，NIXL 更接近面向 AI state 的 point-to-point data-movement runtime，而不是训练 collective 的下一代版本。AllReduce 先定义 stable group 的共同结果；KV transfer 则必须额外携带 request/state identity、layout、source/destination ownership 与 completion。NIXL 可以承载 data path，但不拥有这些服务语义，也不替代 MPI、NCCL 或 UCC 各自的 collective 边界。

## 一次 Disaggregated Request

```text
1. Frontend 接收并验证 request
2. Router 选择 Prefill worker
3. Prefill 计算 prompt KV
4. Prefill 返回 transfer metadata
5. Router 选择 Decode worker
6. KV 通过兼容 transport 转移或暴露
7. Decode 确认 state ready 后开始生成
8. Tokens 经 frontend 流式返回
9. KV events 更新后续 routing visibility
```

这里至少有两个提交点：Prefill complete 表示 KV 已在源端形成；Decode ready 表示目标端已获得与 kernel/layout 兼容的 KV。把第一点误当成第二点会产生 race，transfer completion 与 Decode scheduling 必须形成 happens-before。可读的 KV 也不产生第一个输出：若 Prefill 端已选词，目标端还得拿到这枚待输入的词元；否则还需能恢复末位读出并完成采样。

## 一个两池小例子

系统有 Prefill workers `P1/P2` 和 Decode workers `D1/D2`。请求 prefix 在 P1 已有较高 overlap，但 D1 queue 很长。可能选择 P1 复用后传给 D2、P2 重算后就近传给 D2，或在 aggregated worker 本地完成。

最优选择取决于 saved Prefill time、queue delay、KV bytes、network topology 和 SLO。框架名称不能替代 cost model。

先用不重叠的简化时钟比较，避免让“命中率高”直接变成答案：假设P1处理剩余prompt需10ms，向D2搬KV需20ms，D2排队5ms，则到首个Decode步骤可开始约需35ms；另一条聚合worker路径完整重算需25ms，排队5ms且不跨worker搬KV，则约需30ms。P1虽然省了计算，却不一定更快。这里的数值只作算例，实际还要计入P池排队、连接建立、首步执行及可证明的重叠，并在同一端到端时钟下比较。若缓存已失效，P1路线甚至没有这10ms资格，必须先回到重算分支。

比较这两条候选时，P1 的命中事件只是选择输入，P1 的 Prefill 完成是源端事实，D2 有相容、可读状态才是派发条件。即便观测时间恰好还是 `35 ms`，缺少最后一条就不能启动 Decode；若确认相容且把传输减到 `10 ms`，同样不重叠模型下才出现 `25 ms` 对 `30 ms` 的选择反转。下一节解释选择怎么受局部性和排队约束，再按[扩缩容反馈](#planner-是反馈控制)、[失效时能做什么](#failure-与正确性)、[小结](#小结)走完监督路径。中间的选择服务、分层缓存和其他迁移路线只在具体约束出现时深入。

## KV-aware Routing

可以用概念目标解释决策维度：

```text
route_score(worker)
= locality_benefit
 + conditional_compute_locality
 - queue_cost
 - transfer_cost
 - topology_penalty
```

这不是 Dynamo 官方固定公式。`conditional_compute_locality` 表示不同请求即使 KV overlap
相同，真实 service time 仍可能因 adapter、model state 或 MoE expert working set 不同。
ELDR 论文使用 Prefill expert activations 预测后续 Decode working set，是这一项的实验性
实例，不是所有 router 都必须实现的算法。

若过度偏好任何 locality，hot prefix、adapter 或 expert signature 都可能把流量集中到单个
worker；若只追求负载均衡，则会丢失可复用状态。系统需要比较复用收益、预测置信度与
imbalance cost，并记录决策理由。

对同一请求，路由器还需要知道估算负载何时从 prompt 转为逐 token 生成。[Dynamo 0.4.0 的路由改动](https://github.com/ai-dynamo/dynamo/pull/1895)分别估算执行候选接纳后的活跃 token 和 KV blocks。首个输出到达前，请求按预计未命中的 prompt tokens 计入活跃 token，选路时还会估算新请求的未命中部分。首个输出触发一次更新，将前者换成一个活跃 decode token，随后继续按块边界更新 KV blocks。这样两项计数可以为计算负担和 KV 占用分别提供估计。重复释放、迟到输出或请求取消都可能使账目偏离实际 worker 负载，需要单独验收。若请求身份或事件的完整性无法验证，保留已验收的负载路由。

### 从逐请求反应到控制周期内的稳定亲和计划

逐请求读取 queue 与 KV index 能快速响应变化，但如果每次选择都改变目的地，router 本身会破坏刚建立的
prefix residency。反过来，永久 sticky mapping 虽然稳定，却会把 key-rate skew 原样变成 queue skew。两者之间的
设计分支，是在较慢控制周期内依据 key arrival rate 与 destination capacity 生成一张有限期 affinity plan：

```text
recent key-rate and capacity observations
→ admit only keys whose expected reuse can repay affinity cost
→ assign one or a bounded set of destinations by expected load
→ keep assignment stable inside the control interval
→ route cold tail with load-aware fallback
→ shadow replay observed traces before the next plan is published
```

这里 planner 拥有 assignment revision，request router 只在已发布的 candidate set 内选择，engine 的原生 KV
cache 与 eviction policy 仍拥有实际 residency；计划不能预留、迁移或保证某段 KV 一定存在。稳定窗口换取 cache
reuse，却新增 warm-up、plan churn、rate-estimation drift 和 burst lag。窗口太短会退化为 reactive routing，太长又会
让过期热度制造热点；当 recovered KV work 很少、key 分布突变或 workload 没有稳定 prefix 时，load-only routing
仍可能更好。因此上线 gate 不能只看历史 hit-rate 预测，而要用目标 model、precision、fleet size、queue policy 与
SLO 做 shadow replay，并允许回退到无亲和分支。

CacheRoute 的 60×H100、Llama-3.3-70B FP8 实验为这条分支提供受限证据；其主工作负载中所有 key 实际都只映射到
一个 destination，且两个 32B 反例中收益很小或消失。它证明的是“稳定计划在特定重复与负载分布下可以优于逐请求
平衡”，不是固定 affinity、复制热 key 或某个 headline throughput 对所有集群成立。

Agent harness 还能提供 session、blocked/resume、priority、estimated output length、TTL 或 subagent lifetime
等 workflow hints，使 router 与 KV manager 不必只从 tokens 猜测价值。演进层次是：

```text
workflow-owned lifecycle signal
→ typed hint with provenance and confidence
→ router / admission decision
→ engine and KV-manager action
→ observed outcome and calibration feedback
```

Hint 是优化建议，不是 cache identity、authorization 或 correctness authority。错误 output-length 估计会造成
placement 偏差，priority 会引入 starvation，TTL 会造成 cache capture，stale lifecycle 会让已结束 session
继续占用 tier。因而需保存 producer、revision、tenant、confidence、expiry 与最终 decision trace，并提供忽略
hints 的 load-only fallback。NVIDIA 的 Dynamo agentic-inference 技术文章证明这种跨层 interface 与部分组件
存在，但不同性能数字来自不同 traces/index tests，不能合并为通用 speedup；文章中的 future-tense retention/
prefetch 也不能倒写成当时已落地行为。短请求、低 reuse 或 metadata 不可信时 round-robin/local LRU 仍合理。

细粒度片段的目录还应区分“预计会有一个副本”与“确有尚未结束的计算”。派发时可先登记预期位置，使后续请求等待同一在途结果，而不重复计算；worker 的 store/evict 事件再确认或撤销实际位置。未确认 location 可以有 TTL，过期只表示不能再把它当可靠查找线索；对应 task 的 compute reservation 却不能随同超时释放，因为该任务可能仍在队列或执行。只有确认完成或确定不会执行，才去重释放一次 reservation；迟到 store 也可重新登记位置，不能让一次目录超时伪造空闲算力。<!-- source-family:SF-2026-ARXIV-2611-09474 -->

[该受限分布式 PIC 设计](https://arxiv.org/html/2611.09474v1#S5)以额外 task/location 状态、worker 事件、TTL 与去重维护，换更及时的查找和更可信的负载视图，仍不让乐观命中取得可读资格。Combine 必须等所需 KV 真正可用，位置无关复用的近似与重算质量仍归具体 backend。两机 7P1D 的对照只生成一个输出 token；目录、配额与 placement 的局部收益不能签发完整 Decode、任务质量或任意多租户 SLO。事件丢失、身份不合或预期过期时，应撤销预期命中、重新确认或重算，保守保留尚未确认终止的负载，而不靠 TTL 同时清空两类状态。

## Selection Service 与状态索引的扩展边界

当多个 frontends 各自保存完整 KV map，状态事件量大致会同时随 frontend 数量和 cache
churn 放大。独立 selection service 可以集中消费 events，并通过压缩前缀树或分片 index
维护“哪些 worker 可能持有哪些状态”：

```text
frontends
→ selection queries
→ sharded state index + load / topology view
→ worker assignments
```

分片解决容量与 event-processing 吞吐，不自动解决正确性。系统仍需定义：

- prefix 或 state identity 怎样映射到 shard，热点如何 rebalance；
- event 的 generation、ordering 与 freshness，过期命中怎样降级；
- shard failure 时是拒绝、回退到 load-only routing，还是从 workers 重建；
- selection result 在 request 真正到达 worker 前是否需要重新验证；
- control-plane backpressure 是否会反向阻塞 request admission。

Dynamo v1.3 的 standalone selection service 与 branch-sharded KV indexer 是这条演化的
版本证据。长期结论不是固定的组件名，而是：**一旦 routing 依赖分布式状态，selection
本身就成为需要 sharding、consistency、failure handling 与 observability 的 control
plane。**

### Request path 与 Monitor 是同一状态的两个写者

只由 telemetry loop 更新 worker availability 时，`load observation → derived free set → publish` 的单写者模型
简单且合理。但 request path 可能比下一次 metrics 更早收到 `ResourceExhausted`，为了立即 backpressure 而把
worker 标为 overloaded。此时 client-side routing state 与 monitor cache 已成为同一逻辑状态的两个写者：若
monitor 只比较自己的旧、新 observation，可能误判“没有变化”并抑制 publication，使 request-path mark 永久
自锁。

```text
request-path overload event
→ mutate routing availability immediately
→ mark reconciliation required
→ next authoritative load observation
→ recompute complete availability set
→ publish even when monitor-local diff is empty
→ clear reconciliation obligation
```

关键不是增加一次健康检查，而是显式保存**外部写入造成的 reconciliation obligation**。Request path 拥有快速
保护，load producer 拥有容量事实，monitor 拥有 authoritative republication；任一方都不能把自己的局部 cache
当作完整真相。相同原则适用于 circuit breaker、draining、lease expiry 与 manual quarantine：只要多个 plane
可以改变 routing eligibility，就必须定义 generation、dirty/reconcile signal、authoritative source 与 clear
condition。

Dynamo v1.4.1 修复的 self-latching overload mark 是这一 failure mode 的版本化证据；官方 release 与 PR 说明
request path 的 immediate mark 原本可能因 monitor 抑制空 diff 而无法清除。该 patch 仍依赖后续 live load event
触发 reconcile，并不证明 metrics stream 中断、producer 停止或所有 topology change 下都能恢复；timer/lease
或重新订阅仍可能是更完整设计需要的分支。因此长期结论是多写者状态必须可对账，而不是某个 `AtomicBool` 就等于
通用恢复协议。

## KVBM 与多层 Cache

当 HBM 不足，KV blocks 可以进入 host memory、local storage 或更远层级。基本决策是：

```text
reuse benefit
> retention + eviction + transfer + consistency cost
```

保留低复用概率 cache 会挤占更有价值状态；频繁 offload/recall 则可能让 NIC、PCIe 或 CPU bandwidth 进入 critical path。Cache tiering 必须结合 workload reuse distribution，而不是只追求命中率。

KV已经不可变时，还可以把存储布局与发布时点一起固定，而不在每层cache间反复搬运：[FlatCake的受限分支](https://arxiv.org/html/2610.38355v1#S3)按session作write-once绑定peer DRAM/SSD，只有write callback完成后才publish key，回收又须等reader refcount允许，不能把“已发起写入”当作可读。GDS本身不消除eviction后的离散块，仍需sort/merge为layer segments、GPU双buffer与scatter；后续turn追加新段，故不能把理想O(layers)读数推广为任意多turn全前缀单extent，两层staging window也不是全部cache/并发内存O(1)。DRAM-ready与SSD-preparing按最慢media分流、再按原arrival重入，profile/aging不授任意过载有界SLO。有限trace/固定budget/engine版本中GDS对照在16K可相当，布局、placement与transport一起变化，不能把全部收益归一项；remote routing也未获多节点性能、持久化/故障恢复或tenant授权实证。所有segment metadata、写callback/读引用、排序/搬运、双buffer与回归均付费；低reuse、GDS不支持或完成资格不明时保原tier/普通I/O与已提交frontier，不由flat布局批准可恢复性或无条件净速。<!-- source-family:SF-2026-ARXIV-2610-38355 -->

## Planner 是反馈控制

Prefill capacity 更受 input tokens、prefix hits 与长 context 影响；Decode capacity 更受 active sequences、output lengths 和 KV occupancy 影响。Planner 不能只按 request QPS 等比例扩容两个池。

```text
observe queue / latency / KV / throughput
-> estimate demand and bottleneck
-> choose P/D replica targets
-> actuate scaling
-> wait for model load and readiness
-> observe again
```

扩容不是瞬时动作。模型加载、GPU scheduling、worker registration 和 cache warm-up 都有 delay。控制策略要考虑 delay、cooldown 和 stale metrics。

假设每 10 秒观测一次，刚申请的 worker 需要 60 秒才就绪。先把请求看成等量工作，不丢弃也不取消。每步开始积压 `Q` 条，又到达 `A` 条；已就绪的池子在这一步最多处理 `X` 条，步末就剩 `max(0, Q + A − X)` 条。起初队列为空，扩容在第 1 步开始时发出，直到第 7 步才可多处理 2 条：

| 每步 10 秒 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 可处理上限 | 10 | 10 | 10 | 10 | 10 | 10 | 12 |
| 每步到 12 条，步末积压 | 2 | 4 | 6 | 8 | 10 | 12 | 12 |
| 仅前两步到 12 条，此后每步到 8 条，步末积压 | 2 | 4 | 2 | 0 | 0 | 0 | 0 |

第 2 步末都积压 4 条。仅看这次观测，控制器还不知道是持续过载还是短时突发。第一种情况即使新副本到位，也只是止住增长。若要求再用三步清掉 12 条，每步要能处理 `12 + 12/3 = 16` 条。第二种情况原池就能消化突发，继续追加副本会留下空闲。若启动只需 20 秒，第一种情况从第 3 步起就能维持收支平衡，留下的积压也只有 4 条。请求长短差别大时，要改用各池预计的剩余工作量，不能按条数套算。

因此，在途容量不能加进本步的 `X`，却必须带着预计就绪时间进入下一次决策。否则控制器可能把六次观察都当成扩容失败，连续申请六批，等它们陆续到位又过量缩容。固定冷却时间也分不出表中的两种负载。已就绪的副本还要核对实际接纳余量；缩容时先停止向它路由新请求，完成或明确终止在途请求，再释放状态。目标副本数可以先改，实际删除却得等这些依赖解除。

## 分布式执行的替代分支：移动哪些状态

主路径至此已经闭合：路由选择worker、传输交付可读状态、planner改变未来容量。以下分支改变这条路径的切分粒度，而不是让所有部署都必须变成同一种架构。每次改变都要重新问：谁拥有推进权、传什么、何时才可消费、何时旧副本才可回收？

跨worker分工还可发生在同一个Decode内部，而不只把Prefill和Decode分成两池：让较强设备保留dense算子与Prefill，把完整KV-head及其query组的Decode attention分派给异构设备，本地完成各head的softmax后再汇回结果。[Hetis的受限系统](https://arxiv.org/html/2509.08309v1)按seq/position/head管理状态，新请求到来不全面重排旧请求，负载或容量失衡时才有限再分派并复用重叠head的KV。这样可以利用较弱卡的带宽/容量，却增加profiling、整数group分配、索引与跨卡搬运/同步；本布局中GQA不能拆散共享KV的query组，聚合空闲内存也不证明每卡都能接纳新布局。低优先stream只减少迁移竞争，不是零开销或原子ready保证，局部吞吐/参数扰动试验也不授无OOM和生产尾SLO。旧新head归属、布局与完成状态应一并验收；低负载、弱互联、profile失配或迁移收益不足时，保留同驻/静态并行和成熟PD路径，不让资源均衡proposal直接推进尚未ready的Decode。

<!-- source-family:SF-2025-ARXIV-2509-08309 -->

并行方式的切换也可先约束为共享状态布局，而不每次迁移已生成的KV。在固定设备组中，一条[受限执行分支](https://arxiv.org/html/2509.16495v1#S3)预备Ulysses式sequence parallel与tensor parallel两条路径，让它们按同一rank/head顺序保存KV，再按本轮实际token行数选择执行配置；这里的sequence parallel包含attention前后的all-to-all，不能借同名替换成任意序列切分。共享KV只省掉这份状态的重排，不会让两种路径的权重分片、communicator、CUDA Graph和临时buffer自动相同；受测实现保留两份不同分片的权重，低延迟因而要用额外驻留空间支付。混合分组或GQA的head不足时，还可能需要KV复制和interleave，切换前须核相同位置、head归属、更新frontier与数值配置，而非由shape相合签逐bit等价。阈值应绑定token形状、当前负载和目标设备，request数或一次profile不能替任意traffic；权重加载/预热、逐层collective、padding和质量回归均计费。状态映射不合、额外容量挤占KV、长历史attention或高负载净收益不足时，保留静态TP/SP、独立DP池和显式迁移/重算，不把共享KV批准为免费、任意并行切换或生产SLO。

<!-- source-family:SF-2025-ARXIV-2509-16495 -->

若同一设备组还要在多份低TP实例与一个高TP实例之间合并、拆分，并释放重复权重空间给长请求，切换就不只是换一条kernel路径：KV的head归属、权重分片和可复用地址必须一同转换。一个条件分支按块与head优先组织KV，使迁出的head范围更易回收；分阶段all-to-all确认完成后，才把已释放地址交给后续KV迁入。对预定TP集合，在MLP权重分片边界预留padding，还能减少运行时为对齐而复制大权重；但padding占用也必须先从可用容量扣除。逐层错开变换并让在途请求跨越明确的模块边界，可以缩小一次切换的停顿，却不替代旧新状态及collective完成关系的验收。[当前精确v1返回材料的有限对照](https://arxiv.org/html/2509.19729v1)只覆盖所测同机TP、模型和页映射配置，更多可用KV与更少搬运不等零额外内存或任意流量SLO。权重驻留/padding、迁移metadata、通信与SM竞争、profile及完整请求回归都付费；布局、容量、数值或净费用不合时，保留静态TP池、drain后重启或重算，不让未来可释放的地址提前取得ready资格。

<!-- source-family:SF-2025-ARXIV-2509-19729 -->

分派到哪个worker之后，还可按已验证可复用的远端KV块选择“搬cache、送query到holder后合并partial、或本地重算”。压缩query与稀疏块会改变两端字节比，但[受限跨实例测量](https://arxiv.org/html/2606.01502v1#S4)显示，选择还须共同结算probe、传输、holder计算、返回和online-softmax合并；host固定费用可吞掉小batch的wire优势，热门holder又会饱和。连续重定位的语义fetch须付位置适配/拼接，原位置上的稀疏选择则不能照搬这一操作；bytes-back微基准也不等已完成可消费KV。布局/位置、partial统计与数值一致性先验收，再按当前fabric和形状校准成本；profiling、索引、merge、网络与故障恢复全计费。校准失效、热点或共享资格不成立时，保留同驻、完整迁移或重算，不由较小query批准任意KV复用、总延迟或生产SLO。<!-- source-family:SF-2026-ARXIV-2606-01502 -->

### 从静态 Striping 到声明式 Slice Transfer

链路稳定、故障显式且数据对象较大时，把一次 KV transfer 固定到单一路径或预先划分的 striping plan 最容易预测；上层只需等待完成事件。Disaggregated serving 同时面对拥塞、grey failure 和多路径带宽变化后，这种静态执行计划会把 transfer intent、切片方式、路径选择与重试绑死，局部慢路径还可能造成 head-of-line blocking。

更稳健的 data-movement contract 先声明 source/destination、buffer identity、完成语义和 deadline，再由 transport control plane 把对象切成带身份的 slices，依据路径健康分派、重试或重路由。控制面拥有 slice lineage、path observation 与最终 completion；数据面只执行已 admission 的 transfer，request router 仍只能在收到完整 ready evidence 后推进 Decode。收益是适应异构路径和局部故障，代价是更细的状态、观测、重组与控制面故障面。

切片过细、路径信号失真、重路由成本超过收益，或控制面不能证明 exactly-once completion 时，应回退静态或单路径传输。公开实验只支持作者披露的 SGLang HiCache、拓扑和故障设置，不证明任意生产网络的吞吐、P90 TTFT 或长期容错收益。

<!-- source-family:SF-2026-ARXIV-2604-00368 -->

### 从一次性模型 Offload 到迭代 Latent-State Placement

把整次请求固定在设备或服务器上，是最容易推理的 placement。`all-local` 保留隐私、离线可用性和故障域，代价是设备算力与能耗；`full-remote` 把执行集中到服务端，代价是 radio latency、连接可用性和数据暴露。固定 layer split 则把模型各层长期分配给两侧，逐 token forward 仍可反复跨越同一切分边界；固定的是执行分工，不是整份请求只通信或交接一次。下面的 recurrent placement 进一步让迭代进度成为可选择的切分点。

链路长期断连时，整请求offload还可以拆成“当前能否在本地接纳”与“下次连通要补哪份输入”。本地先查受限archive，以图文相似和记录数作支持门，再生成并用token概率的聚合分数作接纳门；任一未过就缓存原query等待远端。[受限间歇连接原型](https://arxiv.org/html/2510.24242v1#S3)还把较新待办列为priority，先传并先处理，将其远端检索记录按ID去重、只补本地缺项；较旧secondary分批传但只在远端推理，不回填同样的archive内容。本地最终回答、未完成请求和可替换的检索archive因而是三类状态，不是整模型/KV迁移，也不由archive命中取得输出提交权。

相似支持不等信息充分，token概率亦非校准正确率；远端省去同样两门只是另一接纳规则，不认证其答案为真。最近优先不等最早deadline，持续新任务可能饿住旧队列；收ID/分块完成与删除本地项的叙述还不能补成原子提交、持久ACK或exactly-once。应一起绑定query/影像身份、archive与阈值、队列状态及真实完成证据，断连后保Unknown/明确待办与受控重试，不让旧相似影像变成当前观测。Jetson与服务器加TLE/tc的模拟连接、被压短的轨道周期及不同模型/archive对照，只支持作者有限质量—等待取舍，不是实星实时、等预算唯一因果或最坏延迟界。全部本地检索/生成、缓存/重传、远端模型与archive回补、阈值校准及独立答案/尾延迟回归均计费；支持、吞吐或状态一致性不合时，保全本地/明确异步远端、固定archive和可信任务检查，不由更低平均时延批准高风险输出与生产可靠性。

<!-- source-family:SF-2025-ARXIV-2510-24242 -->

若模型通过 recurrent reasoning units 反复更新 latent state，placement 就从一次性切分变成每个迭代都可能重新决策的 frontier：设备执行 prelude，服务器执行若干 recurrent steps，再把最终 latent 交回设备侧 coda。传输对象因此不能只是“一个 tensor”，而要绑定：

```text
request identity
+ model / tokenizer revision
+ prelude / recurrent / coda revision
+ latent dtype / shape
+ completed step frontier
+ source / destination ownership generation
```

Uplink completion 才允许服务器取得该 generation 的执行权，downlink completion 才允许设备 coda 消费结果。资源策略可以选择 local、remote 或 hybrid placement，却不能改写 latent 的语义 identity，也不能把“已发送”当成“目标端可安全提交”。超时和断连必须定义是重试同一 step、回退到 all-local/full-remote，还是终止请求；否则重复执行会产生两个互不兼容的 latent generations。

这条分支把网络状态纳入推理 placement，但新增了 partition compatibility、privacy、retry 和 tail-latency 责任。当前实验性证据来自作者给定的 server hardware、无线模型和资源分配 benchmark；它没有证明真实 handset energy、radio tail、生产故障恢复或隐私性质。网络稳定、模型适配且迭代足够长时，hybrid placement 才可能摊薄 transfer；短任务、弱连接或不兼容切分仍应保留 all-local/full-remote。跨请求 admission 与 fleet 资源策略交给第 56、63 章，本章只拥有 distributed inference state 的 identity、data path 与 commit boundary。

### 通信发起、推进与可消费是三个时点

在 send、receive 与两个 microbatch 共用同一 compute stream 的 dual-batch overlap 实现中，通信是否可隐藏还取决于 send 何时释放这个 stream，而不只是 send 到 receive 的总耗时。默认由 GPU 推进 dispatch 时，send 返回之前，排在该 stream 上的另一 microbatch 独立计算尚不能继续；另一条分支让 GPU 只提交描述符、或把后续 send progress 交给 host，再由 NIC/host 推进传输。它把一部分暴露前缀换成可与该计算重叠的在途区间，**早返回不等于网络完成，更不等于下游所需 token 已 ready**；这不推断多个 stream 的任意 DBO 都有同样瓶颈。

[受限 NCCL-EP 对照](https://arxiv.org/pdf/2611.12362v1)以 send/receive 间插入 GPU delay 检查可覆盖窗口，支持该释放点与 progress 分责；vLLM 端到端对照更换了完整 backend，低并发还混有 split/unsplit 和 eager 条件，不能把全部差额归给 transport。比较应固定 DBO、形状/负载、backend integration 与同步边界，计入描述符、CPU progression、PCIe/NIC 和覆盖计算的竞争；原研究尚未给出 CPU 饱和或任意 fabric 的保证。窗口不足、资源竞争或完成语义不合时，保留已验的 GPU-driven 路径、较简单同步或关闭 overlap，不由较短 send kernel 签发 TPOT/SLO。<!-- source-family:SF-2026-ARXIV-2611-12362 -->

互联提供全局可寻址内存时，数据路径仍要明确发布与消费协议，不能把共同地址当零拷贝或缓存一致性。可以为每rank保managed data与metadata区，以event、offset和token count发布本轮输入，再由目标等齐所需metadata后拉取，经过本地buffer和搬运引擎进入计算区。Attention池与expert池数量不对称时，还可让一部分expert rank先接收再中继，减少每个attention rank的metadata fan-out；新增中继和第二跳仍须计费，不能只以bulk带宽选择MTE、DMA或分组。

[FlowServe的受限SuperPod实现](https://arxiv.org/pdf/2508.02520v1)将请求内处理与输出下放DP-local stack，但保TE-shell全局路由/健康/负载协调，prefill还由leader收集状态分batch；独立处理请求不等整个系统已无中心或MoE dispatch/combine无栅栏。主机jitter、慢rank与专家偏斜仍会放大全局等待，故局部通信完成、全层同步和请求stream恢复是三项验收。原910C配置的吞吐/TPOT点不外推任意fabric，冲突的芯片数/局部时延口径不择数，故障处理亦不授exactly-once。Metadata/轮询、buffer/搬运、中继、host调度与恢复回归均付费；拓扑、发布完成语义或质量/SLO不合时，保成熟collective、较小固定组和显式请求终止/重试，不由全局地址或去中心命名批准无等待和无损恢复。

### 从跨 Rank 同步到独立推进：移动请求还是移动权重

MoE 的 Expert Parallel 把 token 送往持有专家的 rank；在负载接近、专家权重难以移动时，统一的 all-to-all 边界便于协调。但请求长度、KV 命中和 expert 热度一旦偏斜，每层的慢 rank 就会拖住同组请求。另一条条件分支是复制较小的 attention weights，把各层 expert weights 分布在 peer GPU，让每个 rank 保留自己的请求进度，并在执行下一层前拉取所需权重。执行流从“同步移动 token”变成“异步预取权重、在本地消费”；权重驻留仍由第 54 章的 memory owner 管理，本章只讨论跨 rank 的执行与完成边界。

预取可以与本层 MoE 和下一层 attention 重叠，却不能省略依赖：下一层 MoE 必须等对应权重到达。它去掉的是集体栅栏，不是通信和等待；peer 出口、HBM/L2、copy engine 与功耗竞争还会让被重叠的计算变慢。只有 peer 带宽足够、层间计算窗口能覆盖搬运，且独立推进的收益超过权重流量时才值得选用。小窗口、弱互联、权重搬运显著或需要简单故障域时，原有 Expert Parallel 仍合理。`arXiv:2604.01621v1` 在作者的 DeepSeek-R1、GB200 NVL72、NVFP4/FP8 KV、8K 输入/1K 输出和 20–100 TPS/user 对照中报告收益；它不证明 Decode、跨节点或生产 tail SLO 同样受益。同一端到端对照固定 Decode pool、减少 Prefill GPU 时，output TPS/GPU 提高仍伴随 median TTFT 上升：20–30 TPS/user 区间由2538ms升至8314ms；170–180 TPS/user 区间的 output TPS/GPU 比值还降为0.97。资源效率、单卡吞吐与首 token 服务率因此要分别验收，不能由少用 GPU 推出 TTFT 改善。

<!-- source-family:SF-2026-ARXIV-2604-01621 -->

移 token 与移权重之间还存在联合计划，而不必只选一种。保持模型的 expert choices 不变，runtime 可把 GPU/NIC 的容量均衡作为约束，直接优化通信关键路径：利用专家副本增加节点覆盖，拆分或合并网络流，再在节点内重排计算与交换权重。这样“各 GPU token 数相近”只是可行条件，不是最快完成的充分条件；同构 GPU、等大专家下 token 数的 compute 代理也不能直接用于异构部署。<!-- source-family:SF-2026-ARXIV-2610-11158 -->

[受限 BF16、A100/H100 的实现](https://arxiv.org/html/2610.11158v1)还支付 routing/metadata、额外专家槽与 weight movement，消费须同时等待 token 和权重到达。小 batch 的搬运难隐藏，端到端 decode 收益可趋近持平，逐层速度不签发 tail SLO。副本预算、热度漂移、NIC 与节点内互联需联合验收；弱互联、计划难摊销或恢复优先时，固定 EP 与成熟 balance 仍合理。本章拥有这条跨 rank 执行路径，不由副本优化改变模型 router 或请求 admission。

### Adapter也可以成为独立的远程执行路径

共享base与adapter同驻engine，省掉每层远程调用，在adapter工作集小或互联弱时合理；MoE的expert-specific adapter增大后，它们却与KV争用HBM，并随base replicas重复放大。另一条分支保留base与请求KV在engine，将adapter权重和低秩计算交给共享LoRA server：传出activation、并行计算base与adapter，再等远程低秩结果相加后推进下一依赖算子。它分离的是base/adapter，不是Prefill/Decode；scheduler的预取hint也不等于权重已经ready。

独立池可以扩大adapter working set，却从同卡加法变成逐层通信、参数加载与结果同步。GPU发起通信、layer-wise loading和compute overlap只是隐藏部分成本；朴素拆分在作者消融中反而增加尾延迟。server容量饱和会重新排队，占用专用GPU还减少base实例数。Cache概率模型可辅助资源计划，但立即可接纳比例不等于一般TTFT保证，还需实际冷加载、计算和网络预算。

[InfiniLoRA](https://arxiv.org/html/2604.07173v1)支持这一受限执行分支；其TTFT明确排除Prefill，不能当用户端到端首token延迟。固定Hopper/InfiniBand、MoE与模拟多租户请求的结果也不证明任意popularity、故障或隔离性质。Adapter少、rank低、网络尾部显著或独立池不能可靠恢复时，同驻或静态merge仍合理；第51章继续拥有本地adapter readiness，本章拥有跨worker依赖与结果回流。<!-- source-family:SF-2026-ARXIV-2604-07173 -->

## Failure 与正确性

分布式 inference 扩大失败面：源 worker crash、transfer 部分完成、stale cache event、不兼容 layout、active request 被 scale-down、client retry 造成重复 stream。

系统需要 request id、state generation、worker readiness、draining、transfer timeout 和 retry boundary。生成过程通常不能像幂等 GET 一样任意重放；重试可能得到不同 sampling 结果，已返回 token 也无法收回。

回到 P1→D2，假设目录刚报命中，P1 随即驱逐了那段前缀。路由器可以撤销亲和偏好，改让 P2 重算；D2 不能把目录项当成可读地址。如果 P1 已经开始传输，只是 D2 的确认迟到，问题就不同了：超时只说明发送方没等到答复，不能证明 D2 未开始生成。

一种保守的处理是给接管尝试编号，前端只接收当前获准代次的结果，先查已交付前缀和仍在途的读写，再决定是否换人。旧代次的结果不能追加到新流上，旧缓冲却仍要等实际访问结束才可复用。若无法确定客户端已经收到哪里，宁可标明中断、由调用方显式重试，也不要静默拼接两次采样。这是检验接管协议的故障例，不是对某一版引擎自动去重的承诺。

进程失败与设备上已提交模型分配的寿命也可以分开。一个受限恢复分支由独立 GPU memory 服务保留只读权重及 reader lease，让尚未接流量的 shadow engine 预建自己的 context、communicator 和 graph；engine 崩溃而设备与 memory 服务仍健康时，提升 shadow、建立新的请求 KV，再按请求策略 replay。它保留的是模型驻留，不是旧 engine 的请求进度；未提交 allocation 不能发布，GPU reset 或模型状态损坏仍需 cold fallback。

寿命分离用额外 private execution state、HBM 和故障判别复杂性换更少模型重载；事后归类为 device-preserving 的故障日志不是实时完整性证明。[Dynamo 受限恢复实验](https://arxiv.org/html/2609.25451v1)主要注入进程 SIGKILL，不能推出所有故障的可用性或外部 effect 的 exactly-once。其 Table 3 中 snapshot-only 的 DSV4-Pro 比 warm restart 更慢，所有 snapshot 项也慢于 shadow；但 shadow 从 failure injection 起计，其他路径从 container start 起计，不可混作完整恢复时钟或普遍因果倍率。lease、设备完整性或恢复预算不成立时，整组重启、健康副本和显式请求终止/重试仍是合理路径。<!-- source-family:SF-2026-ARXIV-2609-25451 -->

另一条恢复分支不把 attention 与 expert 放在同一 collective failure domain：attention worker 保留每个请求的 KV 与生成进度，expert worker 只执行给定 metadata、token embeddings 与专家版本下的无状态计算。以逻辑 expert ID 到健康副本的路由表间接寻址，point-to-point datapath 可以只重路由受影响的 expert 调用；在计算确定且副本相容的条件下重放同一输入，而不要求健康 attention workers 一起重启或重建整个 communicator。失去 attention worker 则不能只重放 expert：需从外部 store 恢复该请求已提交的 KV frontier，再由新的 attention owner 续做。<!-- source-family:SF-2026-ARXIV-2601-01310 -->

异步写 KV 时，后到的 segment 不一定是最新可恢复状态；序号与 commit record 必须先界定完整 frontier，目标 worker 按 committed token、KV 大小和兼容布局恢复，传输完成后才继续。备用 expert 消耗剩余 HBM，checkpoint store、持续 KV 流量和恢复注入增加独立资源与故障面；用 attention 计算期间的链路空档搬运只在该 workload 有足够 slack 时成立。此分支的原证据限于 fail-stop 和各组件一致、可延迟的故障视图，不覆盖 Byzantine、store/控制面共同失效，也不证明客户端 token stream 的 exactly-once 或采样状态完全恢复。无法确认副本、frontier 或可用带宽时，整组重启、请求终止及显式重试仍是必要回退；它与下述 collective membership 恢复是不同条件下的分支。

### Wide-EP 的部分 Rank 恢复是一项联合 Runtime Contract

普通 worker failure 可以把请求迁走并重算；宽 Expert Parallel MoE 中，一个 rank 丢失还会同时改变 live membership、
expert coverage、通信 group 与已捕获 CUDA graph 的执行身份。只让 membership service 删除失败 worker 会留下 expert
空洞；只复制 expert 又可能让旧 graph、buffer address 或 collective topology 继续引用失效 rank。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-10670:start -->
可恢复路径需要把三个提交合成一个 epoch：先冻结受影响请求，收缩 live membership；再从具备正确 model/expert
revision 的冗余状态恢复 coverage；最后重建 collective、buffer 与 CUDA-graph execution identity，全部通过后才发布
新 routing epoch。旧请求若已产生不可撤回 token，只能按 stream policy 终止或显式重试，不能假装无缝迁移。

这用冗余 expert state、额外 HBM、reconfiguration latency 与更复杂的 admission 换 partial-rank survival；它只覆盖
预先声明的故障模型，无法处理模型状态共同损坏、控制面分区或不足以恢复 expert coverage 的多点故障。小规模 EP、
无冗余预算或恢复时间超过 SLO 时，整组重启和请求级 fallback 仍更清楚。公开实验只支持其 partial-rank failure 与
给定 serving stack，不构成任意 MoE fleet 的 availability 保证。[受限证据：arXiv:2605.10670v1]
<!-- semantic-body-binding:SF-2026-ARXIV-2605-10670:end -->

可计划的 EP 收缩不一定要销毁全部执行身份。若先建立最大 worker 集合的通信 parent domain，后续可派生 active subgroup，并同时切换点对点可达 mask；worker 保留进程、executor 与 CUDA Graph，虚拟地址不变而物理页可释放。专家先在存活组中补齐、请求迁出或按规则重建 KV，再在 safe point 一起提交 request routing、expert mapping 与 active membership。清空本地请求队列不是 quiescence：远端仍可能向该 worker 的 experts 或通信 buffer 发起访问，必须先撤销 reachability 并 drain 在途操作，才允许 unmap/reuse；扩容则须先恢复页面与内容，再重新发布可达性。<!-- source-family:SF-2026-ARXIV-2610-18451 -->

[FastEEP 的受限实现](https://arxiv.org/html/2610.18451v1#S4)用保留结构换更快切换，但仍支付 host 备份、专家复制、KV迁移/重算与预初始化最大拓扑的成本；专家slots也限制最小active组。16张H20-3e、EP2–16的有限对照不证明任意拓扑与SLO，closed-loop示例的8→4→8切换仍有4.2/7.3秒零输出期，不能叫无中断。超出parent域、无法保地址/正确内容或停顿超预算时，保留整组重建、固定EP与显式请求终止/重试，而不是让结构复用替状态有效性签字。

另一条有计划的重配置分支保留的不是整个 worker，而是内存分配的 owner：固定 TP 布局时，可让持久服务持有权重与 KV 的设备分配，短生命周期的 execution 实例通过 IPC 附着已有内存，改变 DP/EP 所需的新设备和专家页另行准备。协调器等目标内存与执行环境都 ready，再停止旧实例摄入新请求、等待旧在途请求完成后切换；原映射保留到切换后才释放。[受限 MoE 扩缩容机制](https://arxiv.org/html/2510.02613v1)据此减少重复分配和初始化，但没有证明任意在途请求可跨新布局无缝续算。

原设备复用不等全局零拷贝：新设备/专家仍需传输与分配，CPU 预初始化、warmup、IPC 生命周期、临时驻留和切换排队都计费；内存 owner 存活也不许可两套 engine 无协调写同一状态。该实现的切换期间仍停止新摄入且吞吐下降，“零 downtime”不是零等待、满吞吐或生产 SLO 保证。fixedTP、布局身份或准备容量不成立时，保留固定配置、drain 后重建与显式请求回退；Ascend 实测和 barebones CUDA PoC 不能互相代签性能移植。<!-- source-family:SF-2025-ARXIV-2510-02613 -->

### Stateful Elasticity 必须迁移可验证的 Environment State

无状态 worker 通过重试或重算即可扩缩；World Model 或 edge/cloud split 持有无法在交互 deadline 内重建的 latent/KV/activation state 时，placement 变化成为一次 state transaction。源端只可导出带 model/runtime/precision/schema identity 的快照，传输层负责认证、完整性与 deadline，目标端在验证成功后原子接管 lease；失败时旧 owner 保持服务或回退本地执行，不能出现双方都认为已提交的 split-brain。

精确迁移减少重算并允许弹性，却消耗带宽、加密和 pause budget；state 太大、链路不可信或目标版本不兼容时，stateless recompute 仍更安全。作者的 World Model 与 edge/cloud 实验只证明各自环境、链路和 threat model 下的可行性，不提供通用迁移阈值。

<!-- source-family:SF-2026-ARXIV-2607-10389 -->
<!-- source-family:SF-2026-ARXIV-2607-13093 -->

为什么同样大的状态，有时能边生成边搬，有时必须停下来？设开始有 8 GiB 待搬，可用带宽为 4 GiB/s，第一轮需 2 秒。若每秒有 1 GiB 已复制区域变旧，且这些修改互不重叠，第二轮要补 2 GiB，耗时半秒，之后只剩 0.5 GiB。若每秒就有 4 GiB 不重复的区域变旧，第二轮仍要搬 8 GiB，后台复制并未缩短最后的暂停。

这是固定速率的示意。反复覆写同一页可能只需补一次；只追加新状态、逐步填满窗口、原位改写整个窗口的待补量也不同。要量的是每轮结束时必须重传或补传的不同字节，而非模型写了多少次。先冻结再搬运，暂停覆盖整次复制；先预拷贝再冻结，也要为最后一轮、安装与校验留时间。[Worldline的受限测量](https://arxiv.org/html/2607.10389v1#S4)据此把dirtyrate与deadline合看，但平均流量公式不保证突发、竞争和全部尾延迟，用户暂不操作也不代表模型已停止写状态。接收端口和校验器又是不同容量：并发搬迁即使逐次完整性检查通过，也可能因incast或receive-path校验干扰错过截止期；应按实际路径/receiver fan-in与校验位置测完整wall，再决定串行、分散接收、预热或拒绝。Manifest/同步点、完整控制状态、runtime/数值与布局身份须共同验收；CRC匹配及有限continuation对照不等无碰撞证明、任意跨架构bitwise或所有未来输出相同。全部shadow/prewarm驻留、pack/传输/校验/安装、失败重试和服务竞争都计费；高dirty、无临时空间、校验尾部或净收益不合时，保冻结迁移、固定placement、可承受的重算/重启或明确拒绝，不能用更快wire、分量codec测量或模型外推授生产连续性。

<!-- source-family:SF-2026-ARXIV-2607-10389:dirty-verify -->

### Live PP 重配置先验收临时状态，再提交新布局

固定 pipeline 划分在负载稳定时省掉权重和 KV 的搬运，也最容易限定故障面；Prefill/Decode 比例或设备可用性改变后，目标划分可能更合适，却不能立即释放旧层，因为当前请求还在使用旧配置。在线原地重配置必须先按每个 GPU 上“当前层集合∪目标层集合”的双驻留权重计算临时 KV 容量；若在用 blocks 已超过最小可行容量，就拒绝此次重配置，而不是靠后台迁移掩盖容量不足。CPU 预驻留目标权重和必要磁盘回退也属于资源预算，不是零成本的弹性。<!-- source-family:SF-2026-ARXIV-2604-12171 -->

支持缩扩的布局可以用 block-address 间接表解除逐层连续大 buffer 的限制，只整理空 slot 的指针，并把多层 KV 叠放在同一物理分配单元以减少碎片；层叠粒度越大，迁移和释放的粒度也越粗。推理继续执行时，dirty physical-slot bitmap 标记新增写入，迁移器增量补齐目标状态；scheduled/applied token counter 只能描述追赶进度，不能单独证明 slot lineage 或请求状态完整。切换前仍要在同步点补齐尾部写入，再原子提交目标 PP 配置并删除旧层。推理通信和迁移通信分属两个 NCCL group 时，还要按 GPU 互斥及 ACK/try-lock/reject 握手避免交叉等待；增加一个通信组并不自动消除 deadlock。

[作者的受限在线重配置实验](https://arxiv.org/pdf/2604.12171v1)支持这一临时容量—布局—增量写—最终提交的执行链，不决定何时重配置或哪个 target 最优。A10080GB/L40S48GB 跨节点、Llama3-70B/Qwen3-30B与有限长短输入/输出模式中，target 由 profiling 选择，Qwen 的 TTFT 又可比静态 balanced 配置更差；precision、生产 SLO 和任意故障恢复未建立。因此应把临时显存、后台带宽竞争、cutover pause 和状态一致性分别验收。负载短暂波动、迁移赶不上写入、无双驻留空间或需要简单恢复时，固定 PP、drain 后重启或请求级重算仍合理；第53章可声明目标拓扑，却不能替代这条 runtime admission 与 commit 链。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05718:start -->
## 跨组织 Cooperative Inference 先要解决 Representation Alignment

不同组织即使都预测同一组类别，内部表示也未必通用。甲能把一张图映成向量，并不意味着乙的分类头知道每个坐标代表什么。若允许共享原输入，各自前向再合并可比输出最简单；若原输入和参数都不能交换，怎样让乙也能作答？

[CE-FI 首版 §III](https://arxiv.org/html/2605.05718v1#S3)用各方都可访问的无标签样本训练两道接口。先用对比学习把不同模型对同一样本的中间特征映到共同表示，再让各端的读出层从这种表示拟合本地教师的 logits。推理时，持有输入的一方发出映射后的特征，其他参与方各自读出预测，发起方再决定如何选取或合并。对齐的是中间表示；若输出坐标可比，平均 logits 仍是备选。各方仍持有自己的推理状态，对齐映射不替代隐私策略或最终选择。

这种接口保留模型与输入边界，却把 representation mismatch、共享数据选择、通信与隐私攻击变成新瓶颈。作者在 image、text 与 time-series 上的结果不证明大规模通信效率、advanced privacy 或任意模型可对齐。alignment/calibration 或隐私 Gate 失败时，应回退 solo inference、同构 ensemble 或受控 parameter federation，而不是强行平均不可比表示。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05718:end -->

## 从机制演进到系统设计

把 Dynamo 类分布式 runtime 的 request/KV协作进一步推广到显式 state edge 时，data edge 与 KV-state edge 必须分别表达 compatibility、fork、compose、transfer、evict 与 recompute policy。edge/cloud split 还要求把语义 work 与网络/算力资源联合路由，而不是把模型切分当成固定部署常量；这些是本章比较的设计分支，不等于某个 Dynamo release 已经统一实现所有分支。

显式状态编排提高复用和可迁移性，却增加全局 index、epoch、无线/网络预测和失效一致性。状态 identity 或资源模型失准时，应回到本地执行、固定 split 或无共享路由；本章拥有 runtime plane，具体 PD handoff 继续交给第 55 章。

## 与第55章的边界

本章回答 Dynamo 怎样组合 routing、state transfer、cache tiering 和 planner。第55章从第一性原理回答 PD separation 何时值得，以及 transfer/interference 的 break-even。Dynamo 是一种实现，不是 PD 有效性的证明。

## 本章在知识树中的位置

```text
Serving engines
-> distributed request path
-> KV-aware routing and transfer
-> capacity control loop
-> Dynamo
-> Kubernetes / platform integration
```

第49～51章仍以 engine/runtime 为核心。本章把它们放入多 worker system；第53章进一步讨论 Kubernetes 上如何声明和协调 topology。

在 Scheduling 横线上，第 46 章拥有单 engine 的 iteration-level token scheduling，本章把决策扩展到 worker routing、KV locality 与 capacity planning，第 53、56 章再分别处理声明式 topology 和跨时间尺度策略。这里是调度责任的分层，不是一个全局 scheduler 取代所有局部 scheduler。

在 Memory 横线上，第 47 章拥有单 engine 的 KV block mapping，本章扩展到多 worker transfer 和多层 cache，第 54、55 章再分别给出总 HBM budget 与 PD handoff break-even。Runtime tiering 改变 state placement，不改变 KV 的模型语义。

## 自检问题

1. Round-robin 为什么不能充分服务 KV-stateful requests？
2. Request、control 与 state paths 各负责什么？
3. KV event 可见为什么不等于 KV data ready？
4. NIXL 解决什么，又不负责什么？
5. KV-aware routing 为什么可能产生 hot spot？
6. Planner 为什么不能只按 QPS 等比例扩 P/D workers？
7. Disaggregated request 中两个提交点是什么？
8. Dynamo 与第55章的职责边界是什么？
9. Frontend 与 selection service 为什么可能需要独立扩展？
10. 状态索引分片解决什么，又新增哪些正确性和故障问题？

## 小结

Dynamo 将多个 inference engines 组织为分布式 runtime：request path 负责低延迟执行，state path 负责 KV 可见性与移动，control path 负责 capacity adaptation。其价值不只是 PD，而是让 routing、memory 与 scaling 围绕同一 request lifecycle 协作。

下一章进入 Kubernetes 声明式控制面，观察 LLMInferenceService 怎样把 Gateway、intelligent routing、worker topology 和生命周期表达为可协调资源。

## Review notes

- `SF-2026-ARXIV-2610-38355` — Daily2026-10-31/Oct30，原2+2+2=6；root实际读exact-v1 §3–5.4/currentabs/notice/Fri30组，作者复用必要域，不冒称同附件亲读。仅writecallback/publish、readerrefcount与layersegment存储布局差额，appendturn/GDS联合效应与无故障恢复/多节点保证及全费近正文；未核实现/复现。依root双锚窄授真实保存、完整新增/直接双侧/本人注自读，待一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-24242`，Daily2025-10-30补Oct29，2+2+2=6具体gap深入；exact-v1 §3–5/Alg1必要R201。仅整请求本地双门/断连待办双队列/priority检索payload回补分责，保sat20imageLRU非充分、概率非校准/ground不复验非truth、latest非deadline/secondary饥饿与ID去重非durableACK。Jetson+8×3090/TLE+tc且压短周期非在轨/95min原周期/最坏界，PETALS固定30s与模型/archive不同非等预算；全费/Unknown退路保。未核代码/轨道部署/复现，完整PRE/SAVE/自读/唯一POST据实际后到层。

- `SF-2025-ARXIV-2510-02613` — Meitner，Daily2025-10-07补Oct06；[ElasticMoE exact-v1](https://arxiv.org/html/2510.02613v1)§4–7/Table1/A.1Table2/B/C/D.4–5/E必要由Boole R13首备，作者只接actualowner；2+2+2=6，fixedTP persistent allocation/短命execution与drain切换差额深入。保切换降吞吐/停摄入、单active/无任意在途迁移、新设备P2P与全preinit/warmup费、0.11x/80.9%冲突和累积消融限制，不授零等待/零拷贝全局或CUDA完整移植。未核图像点值、源码或复现；PRE/SAVE/POST按本日canonical实际记录，不预签。

- `SF-2025-ARXIV-2509-19729` — Aristotle，Daily2025-09-26补Sep25；root五日期首备→作者15实际采用→Einstein13角色复用，Einstein14首次2+2+2=6通过。[当前返回exact-v1](https://arxiv.org/html/2509.19729v1)为Gyges，DataCite保旧Amoeba，当前PDF首页亦Gyges；不认证2025历史逐字内容/只改名或倒填v2。必要§2–6/Alg1–2/T1–4及直接caption/实验说明首次读足，仅TP变化时head/page释放与KV/MLP变换消费者差额。保MLP为主/其余权重重复、有限FFN/映射支持、padding0–14%驻留、Alg helper/变量不闭、输入非最坏输出界、跨方案/计时/架构混杂及全费/静态退路，不授任意SLO、无OOM或数值无损；未核图像素/实现/实机或复现。必要Source/当前owner/完整原三项经Einstein15整体纯PRE通过，root本轮actual fresh完整正文与真H2侧组后明确本项新窄授；原段/独立marker/本人注现已真实保存，完整新增/直接两侧及本人注自读与限定检查记录见Daily本日作者20。Einstein16本项唯一actualPOST已实际通过，指定正文与本人注位生效释放；本尾只同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-16495` — Socrates，Daily2025-09-24补Sep23；exact-v1 S2.SS2/SS4、S3.1–3.4/E1/Alg1–3、S4.1–4.6/T3–5与S6有限必要R98首备→作者91唯一actual采用→R99角色闭合，原2+2+2=6。只UlyssesSP/TP预备共同KV映射与双权重/collective执行分责；保混合SP组印式冲突不补rankrecipe、GQA复制、阈值n非单requestcount、双驻留/图与全部费用、DP峰值更高/长history反侧、SwiftKV与speculation混杂，不采任意切换或逐bit无损。未核图像素/插件源码或复现；作者130原三项/Helmholtz R150整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R186唯一actualPOST已实际通过，I25生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-01502`：2+2+2=6；exact-v1 §2–5必要，query/fetch/local完整成本与host反侧，保canonical位置/可复用资格、legacy driver/微基准非全服务；不采通用倍率或SLO。 未核代码或复现。非writer必要Source/owner/逐字PRE通过，root实际保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2025-ARXIV-2509-08309` — Carson，Daily2025-09-12补Sep11，exact-v1§3–7必要，2+2+2=6。Zeno39首Source与Carson非请求者必要核实际完成，仅异构dense/完整head-group分工与受限redispatch，GQA不拆组只限本布局；保整数/逐卡容量/LP口径、低load/threshold反侧、全费及ready分验，不授全局最优/零迁移/无OOM/SLO。Ch52具体gap深入，Zeno49正式采用/原逐字PRE已过；root新授完整两个提交点段后/静态Striping标题前原一段/独立marker/本人注已存，仅按root允许与Zeno请求补“本布局中”四字。Zeno54实际完整新增/完整两侧/本人注/限定差额及唯一措辞POST已过，生效释放，无需root第三读/新收据，未DAY。未核实现/复现。

- `SF-2026-ARXIV-2604-01621` — 04-04去重补查：原04-03同v1/7分/Ch52采用复用，不新增家族/评分/I；仅按[精确v1 PDF](https://arxiv.org/pdf/2604.01621v1)§5.3/Table5–6在原canonical论证补固定D/减少P资源效率与medianTTFT反侧。reader必要差额/逐字PRE通过，root窄锁，作者实际原段/完整局部邻接与本注已读；supp_apr04_reader实际完整局部邻接/原段与本注nonwriter POST通过，锁释放。无复现/代码/生产SLO保证。

- `SF-2026-ARXIV-2601-01310`：[Tarragon exact-v1](https://arxiv.org/html/2601.01310v1) §3.3、4.1–4.2、5.1–5.4、6.1–6.2、7.1–7.4。采用 AW stateful/committed-KV 与 EW deterministic replay 分责、ERT/P2P 及 seq/commit 的恢复边界；额外 store/剩余 HBM/链路空档均付成本。作者 Mixtral-8×7B、H200/RDMA、有限单-worker fail-stop 测试不授通用可用性、Byzantine 或 stream exactly-once。6分实际知识缺口深入；root 非作者必要源与 owner 提案复核通过，root 非作者实际正文、邻接与末注写后复核通过；未复现实验。

- `SF-2026-ARXIV-2604-12171`（Experimental）：[官方 PDF exact-v1](https://arxiv.org/pdf/2604.12171v1) §4/Algorithm1、§5–6、§7.2–7.3。当前∪目标层集临时预算、live blocks admission、block-address/layerstack、dirty-slot增量patch、final sync+atomic commit、两NCCL互斥握手；counter非slot lineage证明，无任意故障恢复。A10080GB+L40S48GB跨节点IB、Llama3-70B/Qwen3-30B、512/16与128/512及200请求的pattern-shift、profiling选择目标；Qwen TTFT可退化，precision/production SLO未披露。HTML headline与PDF-v1不同，本项仅以PDF为采用证据。6分实际缺口深入，必要源/owner非作者复核通过（root），实际正文及相邻交接写后非作者复核通过（root）；未复现实验。

- [InfiniLoRA 2604.07173v1](https://arxiv.org/html/2604.07173v1)，Experimental；§2.2–2.3/footnote1、§3–5、§6.1–6.4。采用独立adapter计算、关键路径与容量代价，不采用IAR与P95TTFT的一般等价或生产保证。相同总GPU预算但base实例数不同；Zipf1.2/Poisson到达/BurstGPT长度、五MoE、Hopper96GB/400Gbps IB、P95 decode-first-token .25s/平均TPOT .1s，精度未披露。原v1多幅图保留作者draft caption，未独立运行artifact。

- **TENT（arXiv:2604.00368v1；Status: Experimental）**：exact-v1 将 transfer intent 与 slice/path execution 分开，并报告其受测 SGLang HiCache 设置中的吞吐、P90 TTFT 与透明绕障结果。证据不覆盖未披露拓扑、多租户、生产 SLO 或长期控制面故障；旧的静态/单路径传输仍是明确 fallback。https://arxiv.org/abs/2604.00368v1

本章基于 2026 年 7 月官方 architecture 从初始占位稿完整撰写。只保留 frontend/router、planner/operator、KV events/KVBM/NIXL 等稳定职责；具体 metadata、flags、CRD 和性能数字均视为版本相关内容。

时效性边界：2026 年 7 月 27 日核验时，官方 latest/stable 文档标记为 Dynamo `v1.3.0`，并继续使用
Request Plane、Control Plane、Storage & Events Plane 描述整体架构。本章不
把该版本号或 Kubernetes realization 当作永恒接口。

Official / primary entry points：

- Dynamo Overall Architecture: https://docs.nvidia.com/dynamo/design-docs/overall-architecture
- Dynamo Disaggregated Serving: https://docs.nvidia.com/dynamo/design-docs/disaggregated-serving
- Dynamo Planner: https://docs.nvidia.com/dynamo/latest/components/planner/planner-guide
- Dynamo v1.3.0 release: https://github.com/ai-dynamo/dynamo/releases/tag/v1.3.0
- NVIDIA Dynamo launch（2025 historical boundary）:
  https://developer.nvidia.com/blog/introducing-nvidia-dynamo-a-low-latency-distributed-inference-framework-for-scaling-reasoning-ai-models/
- NIXL: https://github.com/ai-dynamo/nixl
- DistServe: https://arxiv.org/abs/2401.09670
- ELDR: Expert Locality-Driven Routing for Disaggregated MoE Serving:
  https://arxiv.org/abs/2607.00466
- MORES（iterative latent-state placement；Status: Experimental；作者无线/资源模型证据）:
  https://arxiv.org/abs/2607.08116v1
- AAFLOW+（typed distributed KV state edge；Status: Experimental）:
  https://arxiv.org/abs/2607.10987v1
- CacheRoute（periodic prefix-affinity planning；Status: Experimental）:
  https://arxiv.org/abs/2608.19677
- Dynamo v1.4.1 release（request-path overload reconciliation boundary）:
  https://github.com/ai-dynamo/dynamo/releases/tag/v1.4.1
- Dynamo PR #13432（overload mark reconciliation and remaining event-stream boundary）:
  https://github.com/ai-dynamo/dynamo/pull/13432

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2607-08116:start -->
- `SF-2026-ARXIV-2607-08116` — Daily `2026-07-10`；primary `arXiv:2607.08116v1`；Books review `books-review:SF-2026-ARXIV-2607-08116`。

  **已吸收的语义增量：** 新增证据边界：Split a reasoning process into device-side prelude/coda and server-side recurrent reasoning units, then jointly route semantic work and wireless/compute resources rather than treating network placement as a fixed model split. 该 delta 已进入 `books/part-05-inference-system/52-dynamo.md#L114`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-08116:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-10987:start -->
- `SF-2026-ARXIV-2607-10987` — Daily `2026-07-14`；primary `arXiv:2607.10987v1`；Books review `books-review:SF-2026-ARXIV-2607-10987`。

  **已吸收的语义增量：** 新增证据边界：Stateful operator tuple and graph separate data edges from KV-state edges; compatibility identity, fork/compose/transfer/evict/recompute policies make cache movement an explicit orchestration decision. 该 delta 已进入 `books/part-05-inference-system/52-dynamo.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-10987:end -->

- Daily2026-11-11（Nov10BJT）：`SF-2026-ARXIV-2611-12362` exact-v1 PDF必要II–III/IV-C/V，root原件审阅与R11窄PRE后作者复用。只同一compute-stream DBO的send释放/网络progress分责；保完整backend换测、低并发split/eager与CPU/PCIe未知，不采任意SM阻塞/多stream外推或生产SLO。未核代码/复现；作者实际保存/邻接自读，actualPOST以后到本日REVIEW为准。
- 2026-11-14：2607.10389v1（Worldline）原7分，仅深入relocation/dirtyrate/verification采用域，核§2–5/6.1–6.5/8及直接反侧；保2A800 live迁移与独立100Gb mover的不同证据，compressed整move和100Gb live-serving组合未建，不采无碰撞/任意架构T0或生产零miss。Owner INFER-DYNAMO，原state transaction双段与Live PP完整肩部不改。

- SF-2025-ARXIV-2508-02520 — Maxwell，Daily2025-08-06补Aug05；exact-v1 PDF§2–6，2+2+2=6，仅globaladdress→metadata/pull/trampoline与DPlocal-vglobalbarrier消费者gap深入。保UB/MTE/DMA真实拷贝、TE-shell/DP0与dispatch/combine同步、18server288die/2k+2k/ignoreEOS/MTP.9性能人口与prod另人口、786-v768/.7ms-v700ns冲突/全费；v1已有2400tok/s不冒后版，不授GPU/任意fabric或exactlyonce，未核实现复现，PRE/SAVE/POST依实际。
