# 第46章 Continuous Batching

**Knowledge Tree:** Part V Inference System：为什么推理是 AI Infra 的核心战场
**Stable Knowledge Node ID:** `INFER-CONTINUOUS-BATCHING`
**Legacy Chapter:** Ch42
**Status:** 本版定稿

**Roadmap Intent:** 动态合并请求，提高 GPU 利用率。

## 本章要回答的问题

接着看[第45章的请求](./45-why-kv-cache-speeds-up.md#一个容量小例子)：A 有 5 个 prompt token、实际输出 2 个；B 有 8 个 prompt token、实际输出 6 个。两条请求已经完成 Prefill，各采样出第一个输出，接下来 A 只需再运行一轮，B 却还要运行五轮。此时 C 带着 12 个 prompt token 到达。A 结束后，为什么不能让 C 立即接上？进了 batch 就能获得 GPU 时间吗？

**Continuous Batching 把换批的边界放在 iteration 之间，而不是整个 batch 完成之后。**它让 C 有机会在 B 结束前取得执行资格，但空出来的一个请求名额还不是可执行计划：调度器必须同时结算本轮能算多少 token、有哪些 KV 写入位置，以及已有请求何时还要再次执行。

## 从 Static Batching 的问题开始

一次 forward 即可结束的模型，把一组输入收齐、一起运行、一起返回，是自然的选择。即使运行 LLM，若请求的输入与生成长度都接近，同进同退也容易实现，固定形状还便于执行与测试。问题出在 Decode 把一次执行延长成未知轮数的循环：成员在第一轮进入，完成时刻却由各自的输出决定。

在固定两槽 batch 中，A 第 1 轮就完成，C 仍要等 B 第 5 轮结束。这期间有 4 个原可用于计算的槽次，固定成员使 C 不能使用；这不等于 GPU 一定实际计算了 4 行空结果。有的实现会 mask 掉空位，甚至让 kernel 少算；问题是腾出的机会仍不能给别的请求。用三份各需 2、4、6 轮的请求复算，固定三槽的 18 个槽次中只有 12 个有效推进，也是同一种容量机会的计数。

仅仅让批大小可变，能收回这些空槽吗？[Clipper 的预测组批（2017，§4.3）](https://www.usenix.org/system/files/conference/nsdi17/nsdi17-crankshaw.pdf#page=7)会根据模型服务的延迟特性调整每批最多从队列取多少条查询。若每条查询只做一次前向，这时仍值得权衡等多久、凑多大一批，却没有请求内的下一轮可以换人。对上面的长短请求，即使每次开批都能选不同的大小，只要一开批就等全部成员结束，C 仍然用不上那 4 个槽次。

## Continuous Batching 的直觉

要让 C 不必等 B，调度器不必打断 GPU 正在运行的一轮。只需在本轮结束时，根据各自实际返回的 token 提交进度，移出已完成的 A，再重新构造下一轮。B 仍按自身的 token 依赖往前走，且本轮没有选中的请求不一定要退出系统。这里的关键是 **iteration-level scheduling**，不是更大的 batch，也不是把新工作插进已经提交的 kernel。

每轮选出的工作不是相同长度的请求列表：普通 Decode 每次通常输入一个待处理 token，Chunked Prefill 可以读一段 prompt，speculative verification 还可以验证一组候选。一次 iteration 是调度器同执行引擎约定的一个可重新调度的工作单元；在它的边界上可以换成员，不意味着本轮每条请求都恰好产出一个 token。

## 为什么 LLM 特别需要它

即使 prompt 同样长，短答和长报告的输出轮数仍可能差很多；调度器在接入时只知道规则和上限，不知道它们会在哪一轮命中 EOS。单轮 Decode 的输入又很小，权重有机会被同轮工作摊销。如果空槽跨很多轮一直补不上，昂贵的 GPU 就反复失去这种机会。但如果为填满一轮而继续等新请求，首 token 和两次输出之间的等待都会受影响。能换成员只是提供机会；要不要等、要不要补，仍要在请求时限和本轮预算下决定。

## 它和 KV Cache 的关系

C 和 B 即使能放进同一个 batch，前者只带来待处理的 prompt，后者还带着之前写好的 KV 以及刚采样、等待输入的 token。两者都要占用本轮算力，还要写入自己的新 KV。若先打包，再发现 B 当前的尾页已满、下一个位置无处可写，这个 batch 从一开始就不是合法计划。所以调度器必须从 KV 管理器拿到可兑现的空间，runner 则要为这组 token 带上其请求、位置与读写映射。

这里区分两种决定：**准入**是让一个 waiting 请求成为可执行的在途请求，并为即将进入的工作取得所需资源；**选入本轮**还要检查该请求当前是否就绪、能否与本轮其他工作合批。准入成功不代表从此每轮必跑；暂不选入也不意味着关闭请求或回收其状态。动态调度之所以通常与分页配合，是因为每轮计划中的 KV 扩容必须足够便宜、足够可预测，而不是因为分页替调度器决定了优先级。

## 从 Batch Size 到 Token Budget

固定 `batch_size=32` 不能完整描述一次 iteration。一个 Decode request 通常只推进一个 token，而一个 chunked Prefill request 可能推进数百个 tokens；两者的计算量、workspace 和 KV 增量不同。

更稳定的调度约束是：

```text
sum_r scheduled_tokens_r <= token_budget
new_KV_blocks <= free_or_reclaimable_blocks
```

第一行数本轮实际送给模型的 token，不数将来会采样多少；第二行数这些工作执行时必须新取得的 KV block，只将能在写入前安全兑现的页计入预算。即使 A 和 B 都只推进一个 token，A 可能写进已有尾页，B 可能恰好跨页，需要一个新 block。反过来，一个 Prefill chunk 可能需要多张新页，即使还没有产生第一个输出。另设 active request 上限或预留下一轮增长空间，都是 admission 的策略，不能替代这两本账。

Scheduler 先从 running 和 waiting 中选本轮 work，runner 再据此打包。Token budget 太小，GPU 可能吃不饱；太大，单轮变长会使已经在 Decode 的请求更晚拿到下一 token。即使两轮的 scheduled tokens 相同，历史长度、phase 和 kernel 形状不同，耗时也未必相同。这两个不等式是可执行计划的必要资源约束，不是 TTFT 或 TPOT 的充分保证；更一般的 SLO 决策见[第56章](./56-inference-scheduling.md)。

打包结果还要保存本轮row到request、位置和KV映射的对应关系。若slot 3原属于A，A取消后又被B复用，旧GPU任务返回的“第3行结果”不能直接提交给B；必须核对它来自哪轮计划、哪个请求状态。动态batch改变的是成员，不是允许执行结果失去身份，模型完成、状态提交与资源释放仍有先后边界。

## 一个 Iteration 小例子

接着回放 A、B、C。假设最多同时接纳两条请求，每轮最多处理 8 个输入 token；这条轨迹里 KV 管理器能满足下表的写入，具体页数留给下一章。选工作时优先保留已就绪的 Decode，再让刚准入的 C 用剩余 token 预算做 Chunked Prefill。该策略允许不同 phase 同轮执行，并不是 Continuous Batching 的定义。用 `a1`、`b1`、`c1` 表示各请求采样的第一个输出：

| 轮次 | 本轮真正执行 | Token 账 | 提交后的状态 |
| --- | --- | ---: | --- |
| 1 | A 输入 `a1`；B 输入 `b1` | 2 | A 输出 `a2` 并结束；B 输出 `b2`；C 尚未准入 |
| 2 | B 输入 `b2`；C Prefill 前 7 个 prompt token | 8 | B 输出 `b3`；C 还剩 5 个 prompt token，不采样 |
| 3 | B 输入 `b3`；C Prefill 剩余 5 个 prompt token | 6 | B 输出 `b4`；C Prefill 完成，采样 `c1` |
| 4 | B 输入 `b4`；C 输入 `c1` | 2 | B 输出 `b5`；C 输出 `c2` 并结束 |
| 5 | B 输入 `b5` | 1 | B 输出 `b6` 并结束 |

第 1 轮还有 6 个未用 token，却没有第三个在途名额，C 只能等。第 2 轮 A 已提交完成，名额可以给 C；但和 B 同轮时只剩 7 个 token，不能把 C 的 12 个 prompt token 一次送进去。第 3 轮才处理 C 的最后一个 prompt 位置，从它的 logits 得到 `c1`；第 4 轮输入 `c1` 才写入 `c1` 对应的输出位置的 K/V。这就是第45章状态游标在 batch 中的用法。若 A 的页尚不能安全复用、其他可用页也不足以支持第 2 轮 B 与 C 的计划，C 即使有名额，也只能减少 chunk 或继续等。若还有请求 D 在等，C 第 4 轮完成后，D 可在页与 token 预算允许时于第 5 轮继续补位。

把第 1 轮到第 2 轮的变化拆开看。左图是调度器换成员，右图是执行器在同一层里组织这 8 个输入位置。假设 B、C 使用相同的投影权重，且各自只做普通的因果自注意力：

```text
谁能参加下一轮？             第 2 轮的哪些行可以一起算？

第 1 轮 [A, B]，C 等待        [B: b2 | C: 前 7 个输入]
           ↓                            ↓
       A 完成，B 继续              一次 QKV 投影（8 行）
           ↓                      ↙                 ↘
       C 取得名额            B：1 行查询          C：7 行查询
           ↓                读自己的 10 位       各读自己的 1～7 位
第 2 轮 [B, C]                    ↘                 ↙
                                  合回 8 行做输出投影
```

B 先前缓存了 8 个 prompt 位置和 `b1`，本轮连同 `b2` 共 10 个位置。C 的第一个位置却只能看自己；若把拼接后的 8 行当成一条普通因果序列，C 就会误读排在前面的 `b2`。投影逐行使用同一份权重，Attention 则须保留各自的历史边界。[Orca 的选择性组批（2022，图 5）](https://www.usenix.org/system/files/osdi22-yu.pdf#page=7)在 Attention 前按请求拆开，之后再合并。即使用一个 kernel 处理多段，也要隔离可见范围。右图借用的是这个分工，7 个位置的分块来自本例的预算，并非原图的调度策略。

这样排不必让 B 等一整段 C 的 Prefill，但 B 在混合轮里仍可能受较长 chunk 影响。C 的排队时间与 B 的输出间隔是两项指标，不能用「每轮都选中了 B」来证明后一项达标。

如果换成[早期 Sarathi 的单块策略](https://arxiv.org/html/2308.16369v1#S4.SS3)，每个混合轮先放一个 Prefill chunk，再用其余请求槽带上 Decode；两种 token 共用线性层的权重计算路径，Attention 仍按请求与阶段分别处理。在简化模型中，令 `P` 为可调度的 Prefill token 总量，`C_chunk` 为每块 token 数，`B_slots` 为每轮的请求槽数。如果恰好整分且 Decode 请求始终就绪，`P / C_chunk` 个混合轮最多附带 `(P / C_chunk) × (B_slots - 1)` 个 Decode token。这里一个槽只推进该请求的一步，不能用一条请求的多个未来 token 把空槽填满。上一例有两个槽和两个 Prefill chunk，因此只有两步 Decode 能随 C 混入，并不覆盖 B 的剩余生成。

块变小能提供更多混合机会，却可能让矩阵变窄并增加历史 KV 重读；反过来，如果没有足够的 Decode 工作，腾出的请求槽也不会自动产生收益。这是受就绪请求、token 预算、可写页与模型形状约束的机会数，不是 TTFT 或 TPOT 预测。[原文配比实验与限制](https://arxiv.org/html/2308.16369v1#S5.SS1.SSS3)也把纯批、调整分块与混合批视为不同负载下的选择；调优时应核输出间隔和排队，不把混合批增加的边际时间当作单请求 Decode 延迟。下面用独立 Prefill batch 的实现作为对照。<!-- source-family:SF-2023-ARXIV-2308-16369 -->

## nano-vLLM：机制与具体 Policy 的分界

本例沿用第42章2026-07-30的实现范围；下文“当前”描述该快照，不据此断言今天main分支的行为。

nano-vLLM 当前 scheduler 提供了一个简化对照：

```text
waiting queue --Prefill / recompute--> running queue
running queue --one-token Decode-----> running queue
running queue --finish---------------> release
running queue --preempt--------------> waiting queue
```

每次 `schedule()` 先扫描 `waiting`。只要选到至少一个 Prefill sequence，就返回
Prefill batch；只有没有 Prefill work 被选中时才构造 Decode batch。因此它实现了
iteration 边界上的动态 membership，却没有实现本章前述 `Decode + chunked Prefill`
同轮混合示例。两者不冲突：前者说明 Continuous Batching 的最小机制，后者说明
token-budget scheduler 可以采用的一种更一般 policy。

当 Decode 需要追加 block 而 free blocks 不足时，当前实现会 preempt sequence：
清空其 block table、把 `num_cached_tokens` 归零并放回 `waiting` 队首。恢复时要重新
走 Prefill，属于 **release-and-recompute**，不是 swap 或保留 KV。这个选择代码短、
ownership 清楚，却会把 memory pressure 转化为额外计算与 TTFT/TPOT 抖动。

这个案例提醒我们评估 scheduler 时必须分三层：

| 层次 | 问题 | nano-vLLM 当前选择 |
| --- | --- | --- |
| Mechanism | 是否在生成循环内部重新选择 work | 是 |
| Policy | Prefill/Decode 谁优先、能否同轮混合 | Prefill-first，同轮 phase-exclusive |
| State disposition | 抢占后 KV 怎么办 | 释放并 recompute |

所以不能只凭“支持 continuous batching”推断公平性、混合策略或抢占成本。必须继续
读取目标版本的 scheduling 与 block-management policy。

## Preemption 不是删除队列元素

KV 不足时，把请求从 running 移回 waiting 需要选择 state policy：

- 保留 KV：占 memory，恢复便宜。
- 释放后 recompute：节省 memory，恢复需要额外 Prefill。
- Offload：消耗 transfer bandwidth 与远端容量。

假设在第 3 轮末暂停 C。保存它的 12 个提示位置和已经采到的 `c1`，恢复时只需输入 `c1`。若释放全部缓存，至少要保住原提示和这次选词的记录，按原模型与位置重建前缀；重新采一个首词可能改写已经交付的内容。若每次刚重建到这里就又把 C 赶出显存，GPU 会一直有事做，客户端却再也收不到 `c2`。

因此 preemption policy 同时影响计算、memory 和 latency。反复抢占同一个长请求还可能形成 livelock-like thrashing；runtime 需要通过 reserve、watermark 或 admission 约束避免没有请求真正前进。

## Trade-off

Continuous Batching 有机会提高 GPU 利用率，但代价是调度器更复杂。

它需要更细粒度的请求状态管理。每个请求不再只是 pending / running / finished，而是处在 Prefill、Decode、waiting、swapped、finished 等不同状态中。

当 KV memory 不足时，调度器还要决定 admission、preemption 与 recomputation/swap policy。把一个请求从 running 集合移出并不免费：它已经占用的 KV Cache 要么保留、迁移、释放后重算，都会消耗不同资源。

它也会带来公平性问题。如果调度器总是优先填充容易完成的短请求，长请求可能被拖慢；如果总是照顾长请求，短请求的 tail latency 可能变差。

此外，Continuous Batching 和 Prefill 的关系也要小心。Prefill 通常计算密集，Decode 通常访存敏感。如果把大量 Prefill 请求直接插入 Decode batch，可能打乱 Decode 的稳定 token 输出节奏。因此实际系统常常需要区分 Prefill scheduling 和 Decode scheduling，甚至进一步走向 PD 分离。

## 工程实践中的判断

若吞吐偏低，先把同一段请求轨迹按轮摊开：有 waiting work 却留下空 slot，可能被成员边界、合批资格或 admission 拦住；token 预算有余但 KV 已满，应查物理页与引用，而不是扩大 batch size；Decode 每轮都被选中却仍出现 TPOT 长尾，重点检查 Prefill chunk 是否占了太久，以及两次选中之间的等待。把 TTFT、TPOT 与整体吞吐放回同一次执行对照，才知道是调度没有给出机会，还是给出的计划没有换来目标延迟。

## Batch 饱和后，请求数不再是容量尺度

在 Decode 阶段，active KV length 会改变每步 DRAM traffic。随着 batch 增大，系统可能先获得更高并行度，随后进入 bandwidth plateau；继续增加 request count 只会扩大排队、HBM 占用与尾延迟。调度器因此应同时观察 active sequence、KV footprint 与 bandwidth headroom，而不是把“大 batch”视为单调更优。

旧的固定 batch 在短上下文、同质请求或尚未饱和时仍然简单有效。在相同流量下，若扩批的边际吞吐接近零，已在运行的请求还开始错过交付期限，就应停止扩批，把新请求留在队列或路由到其他 replica。该规则依赖真实硬件 profiling，不能从某个模型的饱和点外推通用阈值。

## 按调度约束深入

到这里，已经可以去[第47章](./47-pagedattention.md)追踪 A 退出和 C 进入时实际归还、借走了哪些页。若要继续调整本章的 scheduler，先区分是 GPU 上的工作不够互补、请求不兼容，还是一次工作自身的边界发生了变化：

- 已能合批，但工作互相干扰：接着看[设备内执行与工具等待](#同轮执行怎么重叠等待期间怎么处置-kv)。
- 不确定哪些请求的工作能拼在一起：看[计算深度、权重与状态效果](#合批资格还取决于计算深度与状态效果)。
- 需要增加验证队列，或改变「一轮算什么」：看[候选搜索](#搜索与验证引入新的工作类型)、[确定性验证](#selective-determinism把-verify-变成第三类-iteration-work)、[Block Denoising](#生成语义决定调度粒度从-token-iteration-到-block-denoising)和[多组件反馈](#多组件生成把-batch-变成-pipeline-feedback-control)。它们各自改变可调度的工作，不能只靠填满普通 Decode batch 获得同样的结果。

若只想核对成员变化，另取四槽、各轮预算充足且补位请求已能执行的 Decode 示例。它剥离了前面 C 的 Prefill，只保留“什么时候可以更换成员”：

```text
iteration 1: A B C D
iteration 2: A B C D
iteration 3: A B   D   # C 完成
iteration 4: A B E D   # E 补位
iteration 5:   B E D   # A 完成
iteration 6: F B E D   # F 补位
```

这里空槽表示本轮收尾时相应请求已退出，不表示它没用过这一轮的执行机会。若 E 尚未就绪，或 F 的下一次写入无法兑现，即使有空槽，补位也要延后；这就是四槽示意不能替代前面两本预算的原因。

### 同轮执行怎么重叠，等待期间怎么处置 KV

凑够全局 batch 以后，还能改变这一轮在同一设备上的执行粒度：把已接纳的工作分成小批，让某一批就绪的 GEMM 与另一批的 attention 访存或 TP 集合通信重叠；各小批内部仍按数据依赖推进。这不是把模型的不同层分配给不同设备的 pipeline parallelism。拆小会降低 GEMM 效率，只开多个 stream 也可能争用同一批执行资源。[NanoFlow v1 §4.3、§5.1、§6.5](https://arxiv.org/html/2408.12757v1#S4.SS3)在 A100 上把不切分、只切分而不重叠、切分后限制各算子的执行资源再重叠分开比较；只切分有额外开销。因而应按实际形状、显存和通信量测算整体迭代与请求时延；资源不互补或长尾受损时，保留原批次的顺序执行。<!-- source-family:SF-2024-ARXIV-2408-12757 -->

即使把 Prefill 和 Decode 放进同一个 batch，注意力 kernel 的资源互补也要发生在实际运行的位置。不同 CUDA stream 或静态指定两种 CTA 只提供重叠机会，不能决定它们落在同一 SM。[POD-Attention v1 §4](https://arxiv.org/html/2410.18038v1#S4) 先确定两个阶段的 CTA 配额，硬件派发后由 CTA leader 读取 SM ID 和本地计数动态绑定阶段，某一阶段名额用尽时转向另一阶段。两阶段仍竞争 SM 的执行资源和 HBM 带宽。为 Decode 使用较小的 tile，并把其工作分给较小的虚拟 CTA，可以少占共享内存资源。Prefill 的 KV 切分还需要上限，避免重复读取 KV 抵消同置收益。应分别量注意力 kernel 时间、批次步耗时和请求尾部。形状或驻留资源无法形成互补、或线上节奏回退时，保留已验证的独立阶段执行。<!-- source-family:SF-2024-ARXIV-2410-18038 -->

进入工具等待的请求还会影响本轮 runnable 队列的先后。两个请求预计生成同样多的 token，其中一个要在慢调用期间保留已增长的 KV，另一个能以较低代价释放并在返回时重算或换回，它们对同批请求的资源压力就不同。[LAMPS v1 §4.2–4.4](https://arxiv.org/html/2410.18248v1#S4.SS2) 以等待前长度与调用时长估算三种处置造成的 GPU KV 驻留时间面积，将选定处置下的预计占用计入迭代排序。多次调用只按下一段重估，等候过久的请求用独立计数提权。这是局部排序信号，物理可用块和恢复依赖仍要另验。把长调用估得过短会使已保留的 KV 继续阻挡其他请求，计数提权也不保证期限。应把预测、队列重排、重算和传输的代价计入同一端到端对照，分别看 TTFT、完成长尾和吞吐。工具时长不稳或显存宽裕时，可退回已经验证的到达顺序或长度排序及保守的 KV 处置。<!-- source-family:SF-2024-ARXIV-2410-18248 -->

请求在工具等待后重新到达，不能只把它当作释放了一个 batch slot：前次完成时刻与工具时长共同决定再次到达，服务配置改变后 arrival 序列也会改变。编译时固定 bucket 的 backend 又按可用容量向上取整，单步成本可能主要是固定项；等待把原本同步的请求打散后，即使总 padding 更少，也可能执行更多 decode steps 而更慢。配置应共同结算实际 membership、选中 bucket、步数、未缓存 prefill 与生成节奏，不把 padding ratio 单独授予效率结论；同 input plan 也不等于同一组外生 arrival 时刻。

若 padding dummy 与真实请求共用 KV block pool，补齐形状本身还会改变 cache 生存和重新 prefill 的压力；同一 slot ID 再出现不证明原内容仍在，应核 generation、实际 cached tokens 和请求轨迹，而不是只信 hit counter。[ToolWait v1 §II–III](https://arxiv.org/html/2609.34663v1) 的有限静态 backend 干预支持这些反例，不证明一般动态引擎都如此；slot 与 batch limit 联动、chunk 到达间隔和重建 device time 也不能分别冒充单因素因果、逐 token ITL 或硬件占用证书。增加 slots/buckets 会付出编译、驻留和调参成本，扩大池后 prefill 仍可能支配；条件不匹配或收益不足时保留原 bucket、保守接纳与已验证 cache policy，重新校准完整执行而非只追更低 padding。<!-- source-family:SF-2026-ARXIV-2609-34663 -->

## 合批资格还取决于计算深度与状态效果

同一模型与 Decode phase 也不自动意味着能共享一次 forward。端云按 layer 固定切分时，各 session 的 hidden state 可能从不同深度到达；分别按 cut 分组最简单，却让共同后缀重复读取权重。另一条分支在 ready window 内选择最深 cut：各 cut 组先推进自己的缺失区间，到达共同深度后才合并 hidden states 与后缀 KV，执行一次 shared-tail forward，再按 row identity 拆回 session。权重常驻、每 session 的 cut 与 layer-KV owner 保持不变；它不是重算已经在 edge 执行的 prefix，也不是在线迁移 cut。<!-- source-family:SF-2026-ARXIV-2610-08268 -->

对齐仍要支付 private-range compute、padding、KV merge/split 与等窗成本；共同 tail 太短、切点成簇或长 context 时，合并可能慢于 exact-match，低并发 interleaving 也可能更好。[DySCo 的受测多端](https://arxiv.org/html/2610.08268v1)只在受控单服务器、固定 cut 与 unbatched prefill 下支持该分支，不能拼接单端 WAN 结果授跨地域部署或 tail SLO。调度应分别检查时间 readiness、layer-depth 兼容性和状态搬排成本；收益不足时回到同 cut batching、interleaving 或单 session 执行。能否放进一个batch先由执行兼容性决定，再检查前面定义的Token与KV资源预算。

逐token早退出会产生另一种不同深度：同一batch中一部分已达到退出阈值，另一部分仍须计算深层。可让前者先提交token，把后者按row身份留在逻辑buffer，累计到合适规模或接近等待预算时再flush；按profile比较浅层节约与重组费用，不划算时宁可继续完整层，不能为凑batch强迫未达阈值者退出。[受限EE运行时](https://arxiv.org/pdf/2512.15705v1#page=5)只改hidden/KV的索引视图来重组，并把退出层KV以readonly虚拟alias供缺层读取；它没有重算真实深层KV，也不保持原full-depth模型函数。零强制退出只保证遵守该阈值，不认证置信正确或任务无损；受测BERTScore和尾完成时间仍可能反退。退出层、buffer年龄/row、alias生命周期、驱逐后offload/recompute与调度完成须共同维护，profile、同步、等待与恢复均计费。置信、状态兼容或净时延不合时，保全层/同路径batch与保守flush，不把iteration估计的SLA条件当任意到达下的硬时限。
<!-- source-family:SF-2025-ARXIV-2512-15705 -->

当不同深度反复用的是同一组循环权重，计算兼容性又不同：浅循环的新 token 可填补刚退出的 slot，与已循环多次的 token 共批，而不必等待全部走到同一深度。把进入循环、循环体和退出后处理分队，退出判定可提前一轮为下批准备；KV 仍要按 token 和循环语义保存，共享覆盖旧 K/V 不等于保留每一深度的状态。[受限运行时对照](https://arxiv.org/html/2608.09444v1#S6)用同代码与固定长度、相同退出轨迹比较补位与不补位；这只隔离部分调度成本，不能由 replay 吞吐证明相对全深度生成的等质量。重的入口/出口和低负载会让边界小批、等待及空 slot 耗尽收益。应对真实请求另验退出质量、KV 行为和尾时延；没有可补工作或净收益不合时保留只剔除不补位，或原 token 粒度与保守全深度执行。 <!-- source-family:SF-2026-ARXIV-2608-09444 -->

### 只读权重也可能有合批限制

固定模型只有一组有效权重，调度器不必用权重身份再拆 batch。允许请求各选 LoRA 后，即使基座、输入形状和计算阶段都相同，也要看后端能在哪个粒度切换 adapter。[llama.cpp b4406 的 server 路径](https://github.com/ggml-org/llama.cpp/blob/0da5d860266c6928b8c9408efbd264ae59fedda6/examples/server/server.cpp#L1218-L1220)用同一 batch 参照 slot 的因果模式、adapter 对象次序和 scale 决定合批资格，再将这组 adapter [一次应用到共享执行上下文](https://github.com/ggml-org/llama.cpp/blob/0da5d860266c6928b8c9408efbd264ae59fedda6/examples/server/server.cpp#L2945-L2950)。这个粒度只有一组有效权重，不能把不同 adapter 的请求混在一起后假设每行都使用了自己的权重。

按 adapter 分组容易验证，但请求分散到多个组时更难填满 batch。若后端能按 token 行执行对应的低秩增量，可合并这些组，但要承担行到 adapter 的映射、驻留与 kernel 布局成本，见[第 50 章](50-vllm.md#dynamic-lora-进入-runtime-后改变了什么)。合批和缓存复用仍是两道独立检查：b4406 在 slot 更换 adapter 时清空其[已缓存 token 的记录](https://github.com/ggml-org/llama.cpp/blob/0da5d860266c6928b8c9408efbd264ae59fedda6/examples/server/server.cpp#L1896-L1903)，不以文本相同复用旧状态；跨 adapter KV 的身份和近似条件由[第 45 章](45-why-kv-cache-speeds-up.md#跨-adapter-复用要分开语义近似与物理共享)承载。这是特定执行路径的实现证据，不是性能测量，也不要求所有后端按相同方式拆组。下面的情况进一步允许请求写入模型状态，除了读哪份权重，还要限制更新提交到哪里。

同基座的增量也不一定是低秩 adapter。若已经拿到全参微调的权重，可以对相对同一基座的差值另做量化或稀疏化。[DeltaZip 的受限分支](https://arxiv.org/html/2312.05215v1#S4.SS3)可以合批计算公共基座，再逐模型计算压缩差值并加到对应请求的输出；也可先把差值展开并加回权重，省去运行时混合 kernel，但增加加载与驻留。此处必须分别验差值压缩造成的质量回退、实际解包/组批成本和完整生成：作者原型中，长输出由 attention 主导时两种服务方式的差距缩小。相同基座只允许共享公共计算，不能混用差值或已有 KV。<!-- source-family:SF-2023-ARXIV-2312-05215 -->

### 请求内可写参数必须保持私有

Continuous batching 通常假设每步只读 model state、只写 request-owned KV/token cursor；只要 request state 不混淆，任意兼容请求都可拼入同一 iteration。Test-time training 一类生成路径会在请求过程中更新私有参数或适配状态，此时调度键还必须包含 state owner、version、phase 与本步 READ/WRITE effect。只有 effect 兼容的请求才能共批，每次更新也只能提交到对应 request 的状态对象，不能因共享 kernel 把一个请求的学习结果泄漏给另一个请求。

Typed effect batching 保留利用率，却增加 copy-on-write、状态存储、phase fragmentation 和 rollback；更新版本错配会产生比 KV 串扰更隐蔽的语义污染。普通 immutable-weight decode 仍使用现有 continuous batching；私有状态很小或并发低时，逐请求执行可能比维护复杂 effect scheduler 更可靠。exact-v1 只支持披露 TTT workload 的 batching 约束，不证明所有在线学习算法可安全合批。

### 计算前沿可以按层组推进

当MoE的小token chunk分散激活许多expert、却难以摊薄各自权重读取时，prefill还可以沿连续layer groups跨轮推进：每轮只有一组混合prefill与decode，其余组只服务已有decode，新请求走完全部组后才取得完整prefill身份。[一项受限分组分支](https://arxiv.org/html/2510.08055v1#S3)改变的是计算前沿，不是普通chunked prefill会重算全部prompt，也不是decode跳过剩余层。须把group边界hidden、逐层KV、请求cursor、admission/preemption与graph shape共同保存；每轮都有decode工作，不保证长prefill组、attention或TP通信不造成TBT违约。层组可与较大token chunk组合，TTFT与TBT却仍可能背向变化，有限MoE负载上的容量不授dense模型、突发到达或所有并发SLO。分组/graph构建驻留、跨轮状态、全部排队/失败、真实权重和通信以及质量/SLO回归均费；expert计数器不等HBM或跨GPU流量，混合能耗分母也不认证每输出token净节能。状态、负载或尾时限失配时，保固定token chunks、保守admission与原调度，不由stall-free名称批准零干扰。

<!-- source-family:SF-2025-ARXIV-2510-08055 -->

如果主要等待来自同一 MoE 层中尚未执行的 expert，调度器还可以在下一批 expert 工作提交前让出，不必等整层组走完。[QLLM 的受限实现](https://arxiv.org/html/2503.09304v1#S3)在 Attention 和路由之后按 expert 排队；低优先请求可留下未完成的工作，让已就绪的高优先工作先发，但不打断已提交的 kernel。恢复时要按请求、token 与层找回本次 top-k 选择及路由权重，保留已完成的 expert 输出和待补的工作；该 token 的所有必需输出齐备后，才按原权重合并，进入下一层的就绪检查。这用层内状态驻留、队列及小批执行开销换较早的让出机会；原型在单卡混合负载下改善高优先 TTFT 的同时拉长了低优先请求的周转，不能把同一结果外推到多卡。部署时还须核对跨 rank 的分发、回收与同步依赖，并分优先级看首字和完成尾延迟。状态难以保留、低优先等待或完整费用超出预算时，保留整轮或层组调度。<!-- source-family:SF-2025-ARXIV-2503-09304 -->

## 搜索与验证引入新的工作类型

在[第20章两步搜索](../part-02-model/20-sampling.md#greedy-decoding每步取最大值)的第二轮，宽度 2 的同一请求要输入 `a` 和 `b` 两行，最终却只交付一条路径。沿用[下一章](./47-pagedattention.md#prefix-sharing-与-copy-on-write)的每页 4 槽，假设两条分支共用恰好写满的一页前缀，各分配一页写入新位置。选中 `bx` 后先撤去 `a` 分支，共享页的分支引用从 2 减到 1；等 `b` 分支也退出才归零。

若改成第二轮已经下发、还没返回时取消整个请求，两条分支都不再续写，迟到的结果也不能发给用户。但即使没有其他引用或缓存保留策略，也要等在途读写结束才能把三页全部归还。沿[第50章的请求循环](./50-vllm.md#一个-request-的-engine-流)查在途工作，沿[第51章的前缀树](./51-sglang.md#prefix-tree-怎样节省-work)查共享引用，才能判断这轮真正腾出了多少空间。

多候选搜索又会把逻辑样本数与实际工作数分开。相同模型、prefix 和 sampling 条件下，可以只算一次 logits，再按该 prefix 代表的候选数独立抽样；相同 next token 继续共享，分歧时才分裂。这不同于只共享 KV 却仍逐候选 forward：scheduler 须保存 multiplicity 和各候选状态，不把共用 logits 变成共用随机 draw。PRM 验证另是一类 Prefill work，可跨请求排队，用测得的 token 规模、同 parent 兄弟完成和单样本最大 defer 次数，分别控制吞吐、步骤等待与低负载饥饿。

验证排队会推迟淘汰、扩大活跃 KV，batch 过大也可能反而降吞吐；计数阈值不是墙钟 deadline。已验证 step score 低于当前 k 个更高者时，可按该 step 规则剪枝，但满分早停会改变 tie 选择，PRM 分数也不是答案真值。[SpecScale 的受限数学搜索](https://arxiv.org/html/2609.39334v1)展示这组执行分工，高负载下 naive speculation 与部分质量切片仍会退步。固定小 beam、短路径或没有足够验证工作时，同步验证与普通独立候选更简单；无法固定数值路径、尾延迟或候选语义时，回到原搜索与采样并分别验收质量、成本，不把局部近似准确率签成 lossless search。<!-- source-family:SF-2026-ARXIV-2609-39334 -->

## Selective Determinism：把 Verify 变成第三类 Iteration Work

禁止 dynamic batching 可以得到最清楚的数值重放，batch-invariant kernels 则让所有 shape 使用固定 reduction
路径；前者损失利用率，后者把 determinism 的 kernel 税施加给全部请求。若只有 evaluation、audit 或 CI
traffic 需要复现，可以把 determinism 从 batch-wide execution mode 改成 request policy：普通 Decode 先走
高吞吐 fast path，标记请求积累固定窗口后进入 fixed-shape verifier。

为什么要为批次无关的执行固定归约边界？即使同一序列的 KV 完整，按新旧两段分别计算，也可能让请求何时入批、在哪里命中缓存改变浮点加法的括号。以每块 32 个 token 为例，分别归约 80 个已缓存和 48 个新 token 会各保留一个掩蔽尾块，共处理 `⌈80/32⌉ + ⌈48/32⌉ = 3 + 2 = 5` 块；在 attention 前先写入新 KV 并更新 page table，按同一逻辑序列归约时只需 4 块。Decode 的 Split-KV 还应固定每份 KV 的长度，让分份数随序列长度变化，避免按当前 query 数或其他并发请求调整归约边界。这个布局约束要用同一模型、精度和运行栈下的不同并发、分段长度与命中位置检验，另记写入顺序、固定切分造成的占用变化和实际吞吐。[一份 vLLM/FlexAttention 实验](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/#batch-invariant-attention)给出固定模型贪心生成的对照，其中部分 FlexAttention 修改未随首版库发布。超出已验算子或切分条件时，回到固定 batch 或独立重放；训练与采样栈的数值一致性另验。

```text
committed deterministic prefix
→ ordinary dynamic-batch decode produces private candidates
→ fixed-shape replay verifies a window, padded when necessary
→ commit longest matching prefix plus verifier's next token
→ overwrite candidate KV with verifier KV at the same boundary
→ discard suffix and resume after mismatch
```

这里 candidate tokens 在 commit 前不能 stream 给用户；只比较 token 也不够，因为 fast-path KV 可能已含数值
漂移，token length、stream cursor、block table 和 verified KV prefix 必须作为同一事务前进。Verifier 因而是
与 Prefill、Decode 竞争 token budget 和 GPU time 的第三类 work，window/group size 在 verification
arithmetic intensity、rollback length 与普通请求 tail SLO 之间取舍。

这条机制复用了 speculative proposal/verify/rollback 的结构，但目标是 reproducibility，不是用小 draft
减少 target serial steps。它还要求 model/tokenizer、precision、kernel/runtime、attention/collective config、
parallel topology、sampling parameters 与 seed 共同进入 determinism identity。全量 deterministic traffic、
prefix sharing 必须保留、rollback 不可接受或 verifier 干扰严重时，batch-invariant stack 仍是合理分支；
固定 batch 仍适合小规模 debugging。单一 SGLang/H100 prototype 不能证明跨 GPU、跨版本或 quantized/MoE
runtime 的 bitwise equivalence。

<!-- source-family:SF-2026-ARXIV-2605-28053 -->

固定窗口验证便于界定复现范围，却可能把大量不会翻转的词元也验一遍。[另一条路径](https://arxiv.org/html/2605.30218v1#S3)先用 BF16 生成请求私有的候选和暂存 KV，计算最高和次高 logit 的差 `g`。若 `g≥τ`，直接提交快速路径的词元和暂存 KV；若 `g<τ`，才由确定性参考路径裁决。两者选词一致时沿用原结果，不一致时同时修正该词元和本步 KV 列，不能只改输出文本。调度器还得为这些稀疏的验证工作预留时间；它们可能集中出现在少数轮次，拖长其他请求的等待。

在 token flip 稀疏时，这能少付 verifier 税；代价是 margin calibration drift、near-tie 漏检、reference path 成本和
尾延迟，高 margin 也只表示局部排序稳定，不表示语义正确。Audit/CI、flip 密集、quantized/MoE 或校准 OOD workload
应回退 always-on verifier、batch-invariant kernel 或固定 batch。exact-v1 只覆盖论文披露的五个模型、数据、BF16 与
batching 设置，不证明跨 kernel、硬件或版本的 bitwise equivalence。

<!-- source-family:SF-2026-ARXIV-2605-30218 -->

不能接受回滚、但可以固定长度类与批次几何时，还有一条受限分支：在共享 Prefill 中钉住受保护请求的行、位置与归约路径，让不受保护的工作适配这些约束。[BlockLock](https://arxiv.org/html/2611.06977v1#S3)的 Rows 分支保持固定宽度行并继续批量 Decode，Pack 分支则在终端锚定 packing 后提取目标 KV，只 Decode 该目标；两者不能混成所有请求都保留动态合批收益。该选择不要求全部算子对任意动态 batch 不变，却依赖 repeat-stable 的合格 backend，以及固定 B/W、长度类和完整软硬件/精度身份；padding、受保护布局和目标独立 Decode 都要计费。已验 dense greedy 范围不授跨硬件、MoE、prefix-cache 或 chunked-prefill 组合的确定性。几何、重复稳定性或净收益失配时，应回固定 batch、batch-invariant 路径或原 verifier/rollback，而不由保护某一请求签发全服务可复现。
<!-- source-family:SF-2026-ARXIV-2611-06977 -->

## 生成语义决定调度粒度：从 Token Iteration 到 Block Denoising

Autoregressive Decode 的已提交状态每步只追加一个 token，因此 token iteration 是自然的 scheduling quantum。Diffusion LM 的状态不同：一个 block 会经历多轮 denoising，同一轮中的请求可能处于不同 refinement step，也可能在不同时间完成当前 block。若仍把整个 batch 当成同步 token step，较早收敛的 block 会等待 straggler，已完成的 capacity 也不能及时回收。

对应的 Alternative Branch 是把一次可重调度 work unit 改成 block-denoise cycle：

```text
mutable blocks at heterogeneous denoising states
→ pack one denoise cycle under token / memory bounds
→ execute dense mixed-state layout
→ commit completed blocks and reclaim their slots
→ admit or advance the next blocks
```

这里 scheduler 拥有 block lifecycle 与 packing，generation algorithm 仍拥有 denoising semantics 和 completion rule。Block identity 至少要绑定 request、block position、denoise step、model revision 与 committed/mutable generation；只有完成规则成立后才能把 block 从 mutable state 变成输出，并释放对应 slot。

更小的 block 提高回收粒度，却增加 scheduling、metadata 和 denoising overhead；更大的 block 更容易形成高效 kernel，却会放大 straggler 和并行近似的质量风险。Mixed-state layout 还要求 kernel 能解释每个 block 的 step state。现有受限案例只覆盖单张 H200、BF16、离线 batch 和给定 diffusion models，没有证明 online arrival、fairness、tail SLO 或 multi-GPU。因而 AR 模型继续使用 token iteration；diffusion 分支只有在 block completion 和 mutable-state packing 的收益超过复杂度时成立。生成范式归第 24 章，本章只拥有 serving scheduling quantum。

上一例的离线 block 回收不是在线容量管理的全部。即使把 block-denoise cycle 作为调度单位，整序列刷新与只更新活动 block 的轮次也不等价：前者占较大的 query workspace，后者可以让出部分并发预算。除了每轮 query token 上限，还可沿待投影 token 轴分块，每块计算完整词表 logits，逐块采样并释放临时张量；只有经 profile 证实释放的空间才划给 KV pool。[dLLM-Serve 的受限实现](https://arxiv.org/html/2512.17077v1#S4.SS4)将两种轮次装入同一批，另保 logits 上限。当前轮能容纳不等下一轮也能容纳：多个在跑请求可能同时刷新，局部贪心会推迟后续工作。投影分块、稀疏 KV 质量、重排和未来刷新预留都要单独验收；负载稳定或峰值无法可靠估计时，保更保守的静态批和容量余量，不以离线或单卡吞吐承诺硬尾延迟。

## 多组件生成把 Batch 变成 Pipeline Feedback Control

自回归 LLM 的 iteration 通常由同一 decoder 推进；图像 diffusion serving 还包含 denoiser 与 VAE 等性能形态不同的组件。若只让 denoiser 满载，VAE backlog 会把已完成 latent 堵在队列里；若为 VAE 预留过多资源，又会降低 denoising throughput。Continuous Batching 因而从单队列 token admission 演进为 component-aware control：同时观察 denoising step、UNet/DiT work、VAE latency、共享资源 contention 和下游 queue feedback，再决定新请求进入、阶段切换与资源份额。

这一分支改善 pipeline balance，却新增跨组件状态、反馈振荡和公平性问题；作者 workload 的吞吐收益不能外推到不同分辨率、steps、hardware 或 SLO。单组件瓶颈稳定时，静态分区或普通 iteration-level batching 仍更简单。[受限证据：arXiv:2605.08835v1]

<!-- source-family:SF-2026-ARXIV-2605-08835 -->

## 本章在知识树中的位置

Continuous Batching 连接了 Decode、KV Cache 和推理调度：

```text
Decode
→ KV Cache
→ Continuous Batching
→ PagedAttention
→ vLLM / SGLang
→ 推理调度
```

它不是一个孤立优化，而是现代 LLM serving engine 的基本调度方式之一。

## 从机制演进到系统设计

Continuous Batching 的调度量子最初是 autoregressive token iteration；block diffusion 等生成范式要在 denoise cycle 之间保留尚未定稿的状态。一个 block 完成后，计算位置可以用来处理下一个 block；请求 slot 何时可归还、KV 页何时可收回，则另看调度和引用边界。scheduler 必须同时约束 token、memory 与 provisional-state budget，而不是只数 active requests。

调度更细，不等于让 host 更频繁改批。[ChronoServe](https://arxiv.org/html/2612.21600v1#S4)让 GPU 在预先租用的页和固定形状的区间内推进：块已收敛，才把当前结果确认为已完成，下一块仍是临时状态。Host 在区间边界处理请求进出和资源回收；需要特殊停止规则时走显式回退。这把常见块转换移出 host 往返，但会为预租页、设备状态表和异常切换付费；完成块也不等于已经把输出交给客户端。<!-- source-family:SF-2026-ARXIV-2612-21600 -->

循环模型在一个 token 内反复运行部分层，遇到的是另一类变化：请求的深度分岔，同时影响下一波执行和能读的 KV。[LoopServe](https://arxiv.org/html/2612.20507v1#S4)仍保留外层按 token 组织请求，host 的 Control Core 是唯一 Step State 写入者，共同发布退出决定、下一波计划，以及按 loop step 和 token 定位的 KV 映射。设备可以执行预发计划，并不取得第二份提交权。相比每个 token 固定深度，这能更早腾出不再需要继续计算的位置，却增加波次编排、KV 映射和跨深度同步；提前退出是否等价，也要在实际执行模式下另验。两种设计都把“谁能推进”与“谁拥有可回收资源”分开，不能用同一个块边界替代两者。<!-- source-family:SF-2026-ARXIV-2612-20507 -->

更细的 slot reuse 提高 occupancy，却增加异质状态对齐、临时结果与 commit boundary。denoise state 不兼容、质量合同不清或 batch 重排成本过高时，应回到同阶段 batching 或普通 AR iteration；determinism 与 preemption 仍需独立验证。

## 自检问题

1. Static Batching 为什么会在 LLM Decode 阶段浪费 GPU？
2. Continuous Batching 的“continuous”具体指什么？
3. 为什么 output length variance 会影响 batch 效率？
4. Continuous Batching 为什么必须理解 KV Cache？
5. Token budget 为什么比固定 batch size 更适合混合 Prefill/Decode？
6. Preemption 后三种 KV state policy 分别付出什么代价？
7. Continuous Batching 会带来哪些公平性和延迟 trade-off？
8. nano-vLLM 为什么属于 iteration-level scheduling，却不等于 mixed-phase batching？
9. Release-and-recompute 抢占把 memory pressure 转化成了什么代价？
10. 轨迹第 1 轮还剩 6 个 token，为什么 C 不能跑？第 2 轮准入后，又为什么只处理了 7 个 prompt token？

## 小结

Continuous Batching 让调度器在每轮结束后重新决定成员；它通过移出已完成请求、补入兼容的工作，增加一起执行和摊薄权重读取的机会。同轮混合 Prefill 与 Decode 是可选策略，是否改善 TTFT、TPOT 或吞吐仍取决于负载与后端。

A 结束释放了一个在途请求名额，却没有承诺释放多少 KV；B 和 C 的每轮增长也不能只按新增 token 数折算成可用页。下一章沿同一条请求轨迹解决 memory 一侧：怎样在不依赖大块连续显存的前提下，让 A 的私有页安全归还、B 继续追加、C 逐步写入自己的历史。

## Review notes

- `SF-2026-ARXIV-2608-09444` — Daily 2026-08-12 补窗 08-11，exact v1。§4、§6–7；采用共享循环权重跨深度合批和边界队列；固定输出与退出 replay 不授等质量或生产 SLO。见[日报证据](../../papers/2026/08/12/README.md#4-证据与知识整合)；未核实现或复现，2026-11-21 由父任务独立审阅者实读正文、相邻交接与本注，写后通过。

- `SF-2025-ARXIV-2512-15705` — Daily2025-12-19补Dec18；原v1PDF§4–7必要，2+2+2=6，仅EE未退出buffer/阈值/flush与缺层alias消费gap深入；保A10013/14B/H20070B、CNN/DM2160、BERTScore/尾RCT反退、7.3排版方向未采用及全费用。未核实现/复现，不以currentv2倒填；PRE/SAVE/POST依真实。

- `SF-2026-ARXIV-2611-06977` — Daily2026-11-07/Nov06，exact-v1，2+1+2=5；消费 SYSTEM 原必要与独立 reviewer nov07_arxiv_training 的具体 owner/PRE。仅保护请求的固定 B/W/class 几何分支，保 Rows 全批 Decode/Pack 仅目标 Decode、eligible repeat-stable backend、padding 和完整部署身份；不授跨硬件/MoE/prefix/chunk 保证，未核实现或复现。作者真实 SAVE/完整两肩自读后交该非 Source 作者实际 POST。

- Daily `2026-10-08`：`SF-2026-ARXIV-2610-08268`，[DySCo v1](https://arxiv.org/html/2610.08268v1) IV–V；只采用固定cut的depth-aligned shared tail。BF16 greedy、3B模型、8ms/max8受控多端，unbatched prefill、clustered/4K/短tail反侧近正文，不将单端WAN与同服务器多端拼为真实WAN多端或SLO保证。

本轮 Review 明确了 iteration-level scheduling 的稳定定义，并补充 admission、preemption 与 KV state 处置。Continuous Batching 的核心不是维护一个动态数组，而是在每个可重调度边界共同决定 token work 与 memory residency。

2026-07-30 用 nano-vLLM 区分 mechanism、policy 与 state disposition：它展示
动态 iteration membership，同时采用 Prefill-first、phase-exclusive batch 与
release-and-recompute preemption。上述三项均作为版本化实现事实，不改写
Continuous Batching 的通用定义。

Primary-source 校验入口：

- Orca: A Distributed Serving System for Transformer-Based Generative Models, USENIX OSDI 2022: https://www.usenix.org/conference/osdi22/presentation/yu
- nano-vLLM scheduler:
  https://github.com/GeeeekExplorer/nano-vllm/blob/main/nanovllm/engine/scheduler.py
- nano-vLLM KV block manager:
  https://github.com/GeeeekExplorer/nano-vllm/blob/main/nanovllm/engine/block_manager.py
- LLM-42（selective deterministic decode/verify/rollback；作者系统实验边界）:
  https://arxiv.org/abs/2601.17768
- BlockServe（block-grained diffusion-LM batching；Status: Experimental；单 H200 离线证据）:
  https://arxiv.org/abs/2607.08930v1

Orca 论文中的 iteration-level scheduling / selective batching 是机制来源；vLLM、TensorRT-LLM、SGLang 的具体 state machine 与 batch construction 属于各自版本实现。本章只保留机制不变量，不用某个引擎的参数或类名定义 Continuous Batching。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2607-08930:start -->
- `SF-2026-ARXIV-2607-08930` — Daily `2026-07-13`；primary `arXiv:2607.08930v1`；Books review `books-review:SF-2026-ARXIV-2607-08930`。

  **已吸收的语义增量：** 新增证据边界：Change the continuous-batching quantum from an autoregressive token iteration to a diffusion block-denoise cycle. Reclaim completed block slots immediately, align requests at heterogeneous denoising states in one dense layout, and admit work under a token/memory bounding box. 该 delta 已进入 `books/part-05-inference-system/46-continuous-batching.md#L88`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-08930:end -->

- `SF-2025-ARXIV-2510-08055` — Aquinas，Daily2025-10-11补Oct10；Godel R83 exact-v1 §3–5/完整T1–8及4.4首次必要完整消费，171511B原件。2+2+2=6，仅layer-group prefill frontier与每轮全层decode的调度差额深入；保普通chunk非全prompt重算、hidden/KV/graph身份、负载/TBT反侧、计数器非物理流量与能耗分母冲突及全费，不采零干扰/统一净能耗或普遍SLO。未核全像素/外部runtime代码/运行复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。
