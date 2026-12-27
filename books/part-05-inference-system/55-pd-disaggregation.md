# 第55章 PD 分离

**Knowledge Tree:** Part V Inference System：为什么推理是 AI Infra 的核心战场
**Stable Knowledge Node ID:** `INFER-PD-DISAGGREGATION`
**Legacy Chapter:** Ch51
**Status:** 本版定稿

**Roadmap Intent:** Prefill 和 Decode 计算特征不同，为什么要拆分部署。

## 本章要回答的问题

如果 Prefill 和 Decode 都是同一个模型的推理阶段，为什么要把它们拆到不同资源池？PD 分离解决的是性能问题、成本问题，还是调度问题？

本章的核心判断是：**PD 分离利用 Prefill 与 Decode 在计算、memory、batch 和 SLO 上的差异实现独立资源规划，但必须用 KV transfer、跨池排队和更大故障面支付代价；它是否成立取决于 workload-specific break-even。**

第54章先把各类对象放回同一显存账本；本章在不突破容量与状态正确性的前提下，比较这些对象留在一起还是跨设备交接。先建立最简单的两池路径、交接状态和成本，再看精度、硬件、共驻与多轮会话怎样改变判据，不把“切得更细”当成进步方向本身。

## 两种阶段，两种节奏

Prefill 像一次大块作业：prompt 越长，计算越重，KV Cache 写入越多。它的目标是尽快完成上下文处理，控制 `TTFT`。

Decode 像持续小步循环：每一步生成一个 token，用户正在等待 stream。它的目标不是一次性做完大块计算，而是稳定、低抖动地产生 token，控制 `TPOT`。

如果一个 worker 同时处理大量长 Prefill 和正在 Decode 的请求，Prefill 的大计算可能影响 Decode 的 `TPOT`。

## 分离之后发生什么

PD 分离把系统拆成：

```text
Prefill workers:
  process prompt
  produce KV Cache
  hand off request state

Decode workers:
  consume KV Cache
  generate tokens
  stream output
```

这样可以分别优化两类资源池：Prefill 池追求大块计算吞吐，Decode 池追求稳定 token latency 和高效 KV 读取。

更准确的目标不是让两个池各自的峰值吞吐最大，而是在 TTFT 与 TPOT SLO 下提高 goodput。Prefill 池过快而 Decode 池不足，只会把请求堆积在 handoff 边界；Decode 池空闲而 Prefill 排队，同样无法改善端到端体验。

## 新问题：KV 怎么移动

分离不是免费优化。Prefill 产生的 KV Cache 必须被 Decode 使用。如果 Prefill 和 Decode 不在同一张 GPU，系统就要处理 KV transfer。

第 36 章已建立 `semantics -> algorithm/runtime -> transport -> topology` 的分析顺序。这里的稳定语义不是 group collective，而是带 request identity 与 ownership transition 的 point-to-point state transfer；具体 runtime 可以使用不同数据移动实现，但不能省略 source/destination completion 和 Decode visibility 契约。

这会引入新的瓶颈：

- GPU 间传输带宽是否足够。
- 网络拓扑是否支持高频 KV 迁移。
- 是否需要 KV connector / cache manager。
- Prefill 和 Decode 队列如何匹配。
- 请求失败或取消时 cache 如何回收。

因此 PD 分离只有在阶段差异带来的收益超过 KV 迁移成本时才值得。

KV transfer bytes 与请求已经建立的 cache 大小同阶，受 layer、token 数、KV heads、head dimension 和 dtype 影响。长 prompt 一方面让 Prefill/Decode 干扰更值得拆分，另一方面也让 handoff 更昂贵；这正是 PD 设计中的核心张力。

对标准、全层且未压缩的KV，若层数为`L`、前缀长度为`T`、KV heads数为`H_kv`、每head维度为`d`、每元素`b`字节，一份逻辑payload为`2·L·T·H_kv·d·b`，系数2来自K和V。它不包含页填充、对齐、metadata、副本或传输staging；并行布局会决定每条链路实际搬多少，不能拿总逻辑bytes直接当每rank峰值。这个式子把第19、45章的模型状态与本章的通信账本接起来。

Handoff 还必须转移所有权，而不只是复制 bytes。系统要明确哪个 worker 对 cache 生命周期负责，失败重试是否会重复生成或泄漏 cache，以及 Decode 在 cache 未完整到达时能否开始执行。

## Handoff 状态机

```text
PREFILL_RUNNING
-> KV_READY_AT_SOURCE
-> TRANSFER_IN_PROGRESS
-> KV_READY_AT_DESTINATION
-> DECODE_RUNNING
```

Cancellation 或 failure 可能发生在任一状态。Source 不能在 destination commit 前回收唯一 copy；destination 也不能在 transfer metadata 与实际 bytes 不一致时开始 Decode。

先用同一份 `1 GiB` KV 走通正常与取消两条路。源端产出 KV 只是可以开始传输；即使网络已经投递，目标端仍须确认布局、generation 与最后的写入就绪，才把请求交给 Decode。若客户在中途取消，目标端可以终止该请求的后续消费，却不能把尚有旧写入在途的槽位交给另一请求。下面的研究与实现段用于比较怎样兑现这些条件；先读机制可转到[交接代价下界](#transfer-cost-下界)，再看[两池容量](#xpyd-capacity-不是固定比例)、[是否值得拆开](#break-even-思维)和[小结](#小结)。

反向的生命周期同样要验收：Decode 因超时 Abort 一个尚在 Prefill/传输中的请求，即使自己不再消费它，也不能立即把目标 KV 槽位分给新请求。若旧 Prefill 已提交的 RDMA 写仍在途，迟到的 bytes 会越过槽位复用边界，覆盖新请求的 KV，而新请求的元数据和 checksum 未必能定位这条旧写入。安全的回收路径应先把 Abort 传给原 Prefill owner，待其确认相关写尚未开始，或所有已提交写均完成，Decode 才将该 generation 的槽位标为可复用；没有确认时应等待、隔离槽位或走保守重试，不能把本地超时当成远端写入完成。<!-- source-family:SF-2026-ZAI-SCALING-PAIN -->

这为高并发、长 Context 的 P/D 服务补上 `abort → remote-write-retired → slot-reclaim` 顺序，却增加 ACK 往返、超时保留容量和 Prefill 失联时的清理成本。没有跨节点在途写入或使用同步 handoff 的简单部署，仍可采用较轻的回收路径。智谱公开案例只报告其 GLM-5 Coding Agent 负载中该竞态及修复后的异常变化，不证明这一握手消除了所有异常、对所有 RDMA/引擎均必要，或在任意尾延迟预算下无代价。

如果系统还用租约限制保留时长，截止值必须属于实际执行回收的时钟。调度器自己的单调时钟足够管理本地队列；跨节点直接比较两个时钟读数，却可能让 worker 在远端还在读时提前重用块。[vLLM 的 NIXL 修正](https://github.com/vllm-project/vllm/pull/50326)随截止值发送同一源时钟的采样值，让 worker 先求剩余时长，再从收件时自己的时钟起算。这样不依赖两个节点的时钟起点一致，付出的代价是传播开销可能延长保留、占住更多容量。只修正期限的解释不等于收到远端完成确认；在途操作的回收仍须遵守上面的所有权和隔离边界。

<!-- source-family:SF-2026-VLLM-NIXL-LEASE-CLOCK -->

跨 worker correctness 应验证 model revision、adapter、KV dtype/layout、block size、position 与 parallel mapping，而不仅是 checksum。

不过并非随请求过来的每项数据都必须像 KV 一样完整到达。可在 Decode 端重算的派生状态，应该有自己的可用判定和降级路径。[SGLang v0.5.15.post1 的 GLM-5.2 MTP 修正](https://github.com/sgl-project/sglang/pull/30839)把上一已验证位置的稀疏索引种子随请求交接，Decode 只接受当前请求中有效的种子；若没有，就在本地重算，不把复用缓冲中的旧值当种子。这样以单独的元数据和缺失时的计算成本换取安全复用。KV 完成不等于辅助状态已就绪，但辅助状态缺失也不意味着要丢掉完整的 KV；[推测解码](./48-speculative-decoding.md)仍负责决定哪些草稿可以提交。

<!-- source-family:SF-2026-SGLANG-0-5-15-POST1-PD-INDEX-SEED -->

如果可共享的 KV 由不依赖 adapter 的冻结路径生成，连 Prefill worker 的部署也不必复制 Decode 的全部权重。adapter 会影响前缀计算时，让两侧都加载同一 adapter 仍是稳妥的；只有验证实际生产路径不变后，才可让 Prefill 不带适配器，把已验证的共享 KV 交给持有目标 adapter 的 Decode，由它重建局部状态并继续生成。[Mind Lab 的 Multi-LoRA 部署分支](https://www.mindlab.im/updates/toward-zero-cost-scaling-of-multi-lora-serving-on-causal-encoder-decoder-models)将两类状态的交接和 adapter 槽位分开。这样少复制一侧的权重，却把 adapter 驻留、换入和相应容量压力留给 Decode；配对重放中完成吞吐相近，不等 TTFT、TPOT 或冷换入没有成本。模型、缓存身份或 adapter 就绪不能核实时，应回到兼容的重新 Prefill 或双侧已验配置，不让共享缓存命中代替可继续执行的判定。<!-- source-family:SF-2026-MINDLAB-MULTILORA-PD -->

传输结束后，还要区分两种回收：KV 槽位可以重用，不代表通信库已撤销对应的内存注册并回收失效记录。网卡注册有固定成本，地址长期稳定、会反复传输时，将注册结果保留是合理的；缓冲频繁变动时，延迟清理却可能让记录积压，即使 Python 堆或显存指标未指向增长，宿主进程的常驻内存仍可能上升。[一次 vLLM／NIXL／UCX 的 P/D 部署调查](https://mistral.ai/news/debugging-memory-leak-in-vllm/)把增长定位到注册缓存的失效队列；相关 progress 已调用，但该部署中为何没有及时清理仍未解释。这条证据支持分别监测有效 KV、待注销状态和宿主驻留，而不是为所有部署禁用缓存。可重复使用一整块长寿命区域时，显式注册能缩小状态范围；必须支持许多短寿命缓冲时，更适合保留注册复用、限制待清队列，再验收清理开销和尾延迟。不把槽位 ACK、提交成功或单项监测值当成三层回收都已完成。<!-- source-family:SF-2026-MISTRAL-NIXL-REGISTRATION-LIFECYCLE -->

## Transfer Cost 下界

设需要传输的 KV bytes 为 `M_transfer`，有效链路带宽为 `BW_effective`，固定协议与排队开销为 `t_fixed`，理想化下界为：

```text
t_transfer
>= M_transfer / BW_effective + t_fixed
```

若传输 1 GiB，假设有效带宽为 100 GiB/s，仅 serialization 下界就是约 10 ms，尚未包含排队、注册、同步与 topology contention。这只是说明公式的数值例子，不是任何产品性能承诺。

长 prompt 同时提高两侧：它增加 co-location interference 的潜在收益，也增大 handoff bytes。不能只用“prompt 很长”得出必须分离。

## xPyD Capacity 不是固定比例

设有 `x` 个 Prefill workers、`y` 个 Decode workers，已接纳请求的平均到达率为 `lambda`（requests/s）。令 `W_p`、`W_d` 为每请求实际交给两池的 token-position 工作量，`M_h` 为每请求实际 handoff bytes；在相同模型、长度分布和 batch policy 下测得两池持续处理率 `C_p(x)`、`C_d(y)`（positions/s），交接路径可用处理率为 `C_h`（bytes/s）。平均负载至少要留出以下余量：

```text
lambda * E[W_p] < C_p(x)
lambda * E[W_d] < C_d(y)
lambda * E[M_h] < C_h
```

若首 token 由 Prefill 产生，随后普通 Decode 每次只处理一个位置，且无重算、作废或额外验证，`W_d = max(T_generated − 1, 0)`。这里数模型实际生成的 token，不数客户端看见多少：[第44章的隐藏 EOS 例子](./44-decode.md#tpot-与-decode-cadence)只有一个可见输出，却仍用了一步 Decode。推测验证、取消后仍在途的工作等不满足这条简式，应按池实际执行的位置计。`W_p` 也应按真实命中后仍需计算的位置计，而不是直接用 prompt 长度。

Active requests 是存量，不能直接和每秒处理率比较；它另受 KV 驻留与执行时长约束。共享 fabric 还须对每条瓶颈链路检查相应流量，不能用总带宽掩盖局部热点。上述均值条件只是容量筛查，不是队列稳定性或 P99 SLO 的充分证明：突发、长短请求混合、调度与状态容量还要单独验证。

Input/output length distribution 或 prefix hit 改变后，最优 `x:y` 也会变化。静态 1:1 只是 topology，不是 capacity proof；Dynamo Planner 等控制层正是试图根据观测调整这一比例。

## Break-even 思维

可以把 PD 值得采用的必要条件写成概念不等式：

```text
saved_interference
+ specialization_gain
+ independent_scaling_gain
>
transfer_cost
+ extra_queueing
+ coordination_and_failure_cost
```

这些项不能只从模型参数推导，需要请求到达、输入与生成长度、cache hit、network topology 和 SLO 数据。应在相同 workload 与总 GPU budget 下，比较合池和拆池每秒完成的达标请求数，并报各自的 SLO 达标率。

若回放已测出隔离可少等 `15 ms`，在前例中仅数据传输的理想下界就花 `10 ms`；其他交接费用要低于 `5 ms` 才可能净省，等于 `5 ms` 仅在恰好达到下界时打平。若可用带宽减半，下界变成 `20 ms`，即使其他成本为零，单纯指望少等 `15 ms` 也不够。这是同一不重叠关键路径的预算示意；拆池还可能改变容量或在途重叠，必须分别实测，不把这道算术当生产阈值。

这多出的 10 ms 会落在哪个指标上？先固定两端的排队和计算，假设传输不能重叠。若 Prefill 端取到第一个词就把它送给客户端，Decode 端要等 KV 才能算第二个词，增加的是前两个可见词之间的间隔，TTFT 不变。若协议要求 Decode 端接管后才交付第一词，额外等待已经落到 TTFT，后续间隔未必变化。决定测量结果的不是哪张卡抽到了第一个词，而是客户端能看到它之前还要等谁。

## 工程判断

适合考虑 PD 分离的场景：

- Prompt 很长，Prefill 明显影响 `TTFT`。
- Decode token stream 对稳定性要求高。
- Prefill 和 Decode 的最优 batch size 差异很大。
- 有足够高带宽的 GPU / node interconnect。
- 系统愿意引入更复杂的调度和 cache handoff。

不适合的场景：

- 请求较短，Prefill 占比低。
- KV 迁移成本过高。
- 集群规模小，简单 co-location 更稳。
- 团队还没有足够的观测能力定位阶段瓶颈。

## 降低 Handoff 成本：布局、表示与传输时序

前面的下界假定已经选定payload、链路与完整到达规则。下面分别改变这些条件；它们减少的不是同一种成本，也不自动保持同一精度与提交语义。

异构接收端还可能让“同一元素顺序”和“同一可消费 tensor”分离：若目标按 DRAM channel 显式分配 tensor，普通单连续 RDMA buffer 会留下跨 channel 重排，甚至某些 channel 先耗尽而总容量仍有空闲。可以按目标 channel 分配注册区，在发送侧先把各区片段聚成较大的连续块，再以对应 RDMA 请求完成落位；这用发送侧变换、额外 buffer/metadata 与注册管理换少一次到站重排，不是零 copy 或只接通 RDMA 即可。Prefill 的带宽余量、目标 layout 与 channel 映射须实测，completion 后的 tensor lifetime、取消/重试与回收仍另有责任。有限 GPU–NPU 对照支持这一交接分支，不把芯片功耗估计或设备价格比当整机能耗/TCO保证；布局、生命周期或净收益不合时，保留显式 staging/转换和同构已验路径。 [受限机制与证据](https://arxiv.org/html/2610.29873v1)。<!-- source-family:SF-2026-ARXIV-2610-29873 -->

Prefill 和 Decode 的张量并行宽度不同时，甚至相同的本地形状也未必代表相同的全局内容。以 GQA 为例，本地看到一个 KV head，可能是不同全局 head 的分片，也可能是多个 rank 持有同一个 head 的副本；按本地维度直接拼接，会把复制误作分片。[SGLang v0.5.11 的 NIXL 路径](https://github.com/sgl-project/sglang/blob/v0.5.11/python/sglang/srt/disaggregation/nixl/conn.py#L519-L570)用全局 KV head 数区分这些关系，按源、目标 rank 计算要复制的区域；[递归状态路径](https://github.com/sgl-project/sglang/blob/v0.5.11/python/sglang/srt/disaggregation/nixl/conn.py#L742-L787)则分别依据各状态张量的分片维度和本地字节宽度，不沿用 Attention 的 head 布局。这样接收端才能按逻辑身份检查数据是否齐全，而不只看传输通知。异构部署多付元数据、区域映射和核对成本；元数据不足时，兼容 fallback 不证明布局仍匹配，优先限定为同布局交接、显式重排或重算。

<!-- source-family:SF-2026-SGLANG-0-5-11-ASYMMETRIC-TP-HANDOFF -->

算对区域以后，仍要决定是发多笔小传输，还是先聚集再成批搬运。直发省一次重排，在区域少或临时区紧张时合理；[SGLang v0.5.12 的 NIXL staging 路径](https://github.com/sgl-project/sglang/pull/22536)为了减少细碎传输，先在发送端收集片段，批量送到接收端的临时区，再由目标 GPU 写入实际 KV 布局。一笔传输完成只意味着数据到达临时区，不能让 Decode 提前读取，也不能让生产者提前覆盖这块空间。[接收端](https://github.com/sgl-project/sglang/blob/v0.5.12/python/sglang/srt/disaggregation/common/staging_handler.py#L256-L283)检查本地 scatter 的 CUDA event，才回收相应区间并更新可用边界；请求还要等末块和其余在途片段均完成。这样用两侧 GPU 搬运与临时区换更粗的传输；空间不足时退回按区域搬运，不能把传输通知当作完整请求的可消费证明。

<!-- source-family:SF-2026-SGLANG-0-5-12-KV-STAGING-HANDOFF -->

有了可用的传输粒度，还要决定哪一侧先占用 KV 容量。[KVDirect 的推送与拉取对照](https://arxiv.org/html/2501.14743v1#S4.SS3)中，逐层推送要让 Decode 在 Prefill 开算前先预留目的块，换来逐层搬运与计算重叠的机会；如果目的端抢不到空间，源端也得等。拉取则允许 Prefill 先完整生成 KV 并公布块索引，Decode 取得容量后再分配本地块并一次发起读取。源端要持有 KV 直到收到目的端完成读取的确认，连同 Decode 等槽位的时间一起占源显存；目的端只从实际分配起承担驻留。改变的是**排队期间的容量由谁占用**，不是少传一份 KV。块索引也不等于读取完成，真正的可消费和回收仍按前面的状态机验证。<!-- source-family:SF-2025-ARXIV-2501-14743 -->

目的端的 KV 容量较紧、跨节点搬运已足够快时，推迟目的端预留可以减少空占；若源端更紧，或传输很长且能被逐层计算有效隐藏，提前留槽与推送仍有合理性。比较两条路径应分别观察两端从分配到释放的时段、因容量排队的比例、网络传输和全请求 TTFT/TBT，而不只看复制带宽。作者的随机权重与受限请求重放支持其系统工作点，不是模型质量、任意互联或生产尾延迟保证。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-01708:start -->
即使不改变 KV 数值，也可以利用其表示冗余降低 transfer bytes。普通通用压缩 codec 容易维护，却可能让编码/解码吞吐和临时 buffer 进入关键路径；一种受限分支针对浮点 KV 的 exponent redundancy 使用固定 dense code，并把无法编码的值放入 sparse escape stream。它保持 bit-exact handoff，因此不改变 Decode correctness owner，但要求 destination 在消费前重建并校验同一 tensor identity。

codec 是否值得启用应按完整 handoff 结算：

```text
transfer time saved by reducing exact KV bytes
> encode + decode + metadata + small-payload fixed overhead
```

长、连续 payload 更可能摊薄固定成本；短 chunk、低并发或高速本地互联可能反而更慢。codebook、escape layout、dtype、block shape 与 codec version 都要进入 transfer identity，任何 decode/CRC 不匹配都回退未压缩精确传输。作者受限结果只能支持其披露模型、精度和链路，不能把压缩率外推成 PD goodput。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-01708:end -->

异构decoder也不必共用一个压缩策略：高速同域目标可收完整KV，弱链路目标则在迁移边界一次编码成可截断的残差码本层，接收后还原到正常decode格式。Depth选择须同时计索引、scale、codec与链路费用；多保几层可改善重建，却延长到达。接收端若确实空闲，还能并行重算prompt prefix、只接收suffix，但source仍可能完整prefill，两条路径都ready才可消费，不因少传bytes就删掉重复计算。

[HyCoInfer的有限GPU–FPGA原型](https://arxiv.org/html/2611.22086v1#S3)按目的端保transfer ID、prompt identity与layer-ready，并在繁忙时关闭prefix预计算，支持这组条件接口；shaped弱链路不是所有WAN，FlightLLM量化与lossy RVQ也不授原模型exact续写。请求goodput、异域质量集与估计accelerator energy各有分母，不能合成全系统保证。Profile/码本制备、GPU全prefill、FPGA重复prefix、encode/transfer/restore与队列都计费；目标质量、负载或链路支持不合时，保完整同域传输、原codec与GPU路径，不由缓存ready或一次带宽适配批准所有任务SLO。<!-- source-family:SF-2026-ARXIV-2611-22086 -->

压缩状态的恢复还可以改变计算放在哪里，而不只改变线上传多少bytes。若host解压与GPU反量化同正常推理竞争，可让可编程网卡接收压缩chunk，在自身解压单元与处理器上恢复，再以点对点DMA送入GPU；[受限远端prefix-cache分支](https://arxiv.org/html/2509.16857v1#S4)把这几段组织成流水，目标是减少恢复工作对原推理资源的占用，不是取消host管理、GPU分配或最后的scatter。量化造成的近似也不会因后接无损Deflate而变回原KV，压缩格式与attention消费格式须分别验收。网卡内部的网络、解压和反量化仍可能争共享内存带宽；专用core、chunk缓冲、polling和DMA有容量与排队费，更多重叠不自动降低完整TTFT或TPOT。应绑定request/prefix、模型与KV格式版本、chunk次序和destination completion，只有实际落位可见的状态才交给消费者；恢复prefix也不直接提供最后token的logits。全部压缩制备、网络/处理器、额外显存与scatter、排队和质量回归都计费，短payload、高带宽或资源不匹配时，保留普通host/GPU恢复、原精度传输与重算，不从单路径100%远端命中或吞吐改善签发零干扰和服务SLO。

<!-- source-family:SF-2025-ARXIV-2509-16857 -->

接收端不一定要把压缩 KV 先恢复成整块浮点数组。若两端共同采用一份可由 Decode 算子消费的表示，Prefill 可以传量化码与分组偏移/尺度，Decode 保存并复用组内和，用整数点积与仿射修正近似 `QKᵀ`，经 softmax 后再以相同思路近似 `PV`。[HACK 首版 §5–7](https://arxiv.org/html/2502.03589v1#S5) 在局部把 2-bit 存储码展开为 INT8 计算，不是原生 2-bit 算力或无损续写；Value 沿不断增长的序列分组，最后未满组保留 FP16，组满才量化，避免每添一个 token 就改变整组尺度。链路少传字节能否抵消打包、元数据、尾块、接收队列与新 kernel 成本，必须按两端共同的版本、形状和实际请求检验。质量或端到端费用不过线时，仍可用精确 KV 直传、兼容算子的压缩后恢复，或同机执行，不把压缩率当作交付吞吐。<!-- source-family:SF-2025-ARXIV-2502-03589 -->

### 从 Full Transfer 到 Demand-corrected Selective Transfer

在弱链路、但目标仍有可用计算时，完整 KV 与原 token 全重算之间还可混合：部分层发送输入 activation，由目标用相同层权重重构 KV，其余层直接传 KV，并尝试把重构与后续传输重叠。这让目标计算与带宽共同决定分界，不因 activation 较小就自动胜出。[受限边缘迁移实验](https://arxiv.org/html/2610.22172v1)未认证完整 serving tail 或无损续写；其两个成本式对 startup/drain 的处理不一致，不能将简化最大值式或近似比保证当精确物理计划。保留 activation、重构、调度和启动/排空都付费，模型、adapter、dtype、position 及 destination completion 另须一致；身份或净预算不可靠时，保留全 KV、已验重算和原 handoff，不由实验迁移时间签发状态安全。<!-- source-family:SF-2026-ARXIV-2610-22172 -->

选择 activation 还是 K/V 还须先核实形状，而不能假定 activation 总更小。设同一层、同一精度的 hidden width 为 `n_h·d_h`，有 `n_kv` 个 KV heads，则一份 boundary hidden 与该层 K/V 的字节比为 `n_h/(2n_kv)`；GQA 中它可能大于一。带宽相同且投影时间非负时，若 `n_h ≥ 2n_kv`，为单层发送 hidden 再投影不会比直接发送该层 K/V 更便宜。一条替代分支只传一次中间 boundary，由 Decode 端从它执行连续后缀层，其余前缀 K/V 独立传输；同精度下，重算后缀的层数必须超过上述字节比，才仅在通信量上摊薄 boundary，仍未保证延迟更低。<!-- source-family:SF-2026-ARXIV-2611-08770 -->

[该受限 handoff 分支](https://arxiv.org/html/2611.08770v1#S2)还允许量化所传前缀，并将 boundary 到达后的后缀执行与前缀接收/恢复重叠；量化、boundary 和两支汇合都不能从关键路径中消失。近似只在传输前缀，后缀 exact-arithmetic 的等价条件仍需固定权重、位置、mask 和相同 boundary，不能升级成量化后的完整缓存无损。模型形状的合成 Q8 handoff、另测的真实权重 BF16 首 token 和固定质量集是不同证据，不能拼成真实低比特连续服务结果；短 Context、高带宽或质量门失败时，保留全传输或原重算，按实测共同选精度与切点，而不按理想两支最大值式直接签发最优计划。

Full KV transfer 在链路充足时仍是最清楚的 baseline。受 profile 支持时，可以先 proactive 发送预测重要的 exact KV；Decode consumption 作为最终 demand signal，并行修复缺失 entry，再用 early-decode behavior 做 bounded speculative prefetch。Importance drift、metadata、remote-fetch tail 与 wasted transfer 是新增代价；低负载或 prediction 不稳时必须回到 full transfer。

链路异构后，“统一使用 RDMA”也只是实现基线，不再是完整 placement policy。更严格的 handoff plan 应读取 source/destination 的 topology epoch，为 NVLink/NVSwitch、PCIe、RDMA 或 TCP 选择可用 transport，并可按 layer 形成 `produce → transfer → consume` 流水；只有该 layer 的 destination completion 已确认，Decode 才能读取。这样能把部分传输隐藏在剩余 Prefill 后面，却新增拓扑发现、并发上限、重试、跨层完成顺序与故障恢复状态。拓扑同构、payload 很小或 transfer 不在 critical path 时，统一传输仍更简单。

现有证据只提供基于公开硬件参数校准的 analytical model、component implementation 与 projected analysis；作者没有异构多节点+CXL testbed，因而不能把 3～18× headline 当作生产 goodput。这里吸收的是 topology-aware transfer contract 与异步生命周期，而不是其投影性能。<!-- source-family:SF-2026-ARXIV-2607-28633 -->

交接的 KV 不必直接写入一台预先指定的 Decode GPU。如果 Prefill 将新 KV 发布到双方可访问的内存池，同一块可以既供当前请求的 Decode 取回，又供后续请求匹配前缀。[TraCT 的受限实现](https://arxiv.org/html/2512.18194v1#S3)先等 GPU 写 DMA 完成，再有序发布 READY 元数据；命中的旧块不必为本次交接再写一份，目标 GPU 仍须读取已就绪的内容。共享地址和互斥都不等可见性；非一致内存的跨主机锁、元数据顺序及分配回收由 [Ch54 的物理共享层](54-gpu-memory.md) 承接，这里只约束两个消费者不能读半发布状态，也不能把已可缓存误作 Decode 已收齐。

这条路径用共享池带宽、元数据同步和故障面换去部分点对点复制。作者只测两台 A6000、Dynamo/vLLM 与 DeepSeek-R1-Distill-Llama-8B，禁用 GPU 前缀缓存；相比等容量 LMCache 与相比无缓存 NIXL 是两个归因问题，固定三输出 token 与合成负载也不合并。并发隔离、跨节点恢复或缓存共享回收不可信时，保留直接传输、本地缓存或重算，按完整请求验证。 <!-- source-family:SF-2025-ARXIV-2512-18194 -->

### 从共享链路调度到物理 Traffic-class Isolation

最简单的部署让 KV transfer、Tensor Parallel collective 和其他数据面流量共享同一 fabric，再由优先级、chunking
或 rate limit 控制竞争。这在硬件固定、流量较轻或角色经常变化时最灵活；但当 decode collective 与大块 KV
handoff 同时占用同一关键链路，软件调度只能改变等待顺序，不能创造独立带宽。

一种硬件协同分支是给两类流量不同的物理路径：例如让垂直封装链路承担 KV transfer，让 lateral device links
保留给 decode Tensor Parallel collective。它把 traffic-class isolation 从 scheduler policy 下沉为 topology contract，
可以减少 head-of-line interference，却必须支付额外 link、logic die、封装面积、热密度、yield 和固定 mapping 成本。
角色比例或模型布局变化后，专用链路也可能闲置。

3DLS 的作者结果来自 in-house simulator，对 Llama-3 8B/70B、OPT-175B、指定 traces 与 iso-bandwidth 配置进行
比较，没有制造芯片或生产服务证据。正文因此只吸收一个条件判断：**当两类 critical traffic 的共享争用已成为
主瓶颈，物理隔离可以成为软件调度之外的分支；它仍不能省略 KV ownership、queue、completion 与 failure contract。**

内存丰富的封装还须按prefill与decode的compute-memory比例共同配置：联合选择3D堆叠、systolic-array放置与事件调度，并把热/refresh约束放回延迟比较。[LaMoSys的受限模拟](https://arxiv.org/html/2512.08731v1#S3)将硬件与workload mapping接在一起，不让decode局部收益代签prefill或全请求；原A100被写HBM3的参照口径应按官方datasheet保HBM2e，不延续错误硬件解释。

全部结果来自in-house simulation而非制成芯片，TTFT/TETRIS与长输入负侧须保；最大设计power不是J/request，未闭的layer搜索范围不补完整最优配置。建模/校准、设计搜索、封装/冷却及全工作负载调度成本均须计入。热、布局或流量支持失配时，保成熟GPU/内存系统与软件调度、真实端到端测试，不由3.5D名称或模拟倍率批准能效、生产SLO与制造可行。<!-- source-family:SF-2025-ARXIV-2512-08731 -->

<!-- semantic-body-binding:SF-2026-ZAI-ZCUBE-INFERENCE-NETWORK:start -->
物理隔离也不一定要求为每类流量新增专用封装链路。传统 Clos/ROFT 借助多层交换与 ECMP 吸收静态、近似对称的流量波动，在通用集群中仍有最成熟的冗余和恢复路径；P/D 解耦后，跨节点 KV 与请求流量可能呈非对称、时变形态，多条“等价”路径反而会集中成热点。此时 topology 与 route 应成为版本化部署 artifact：flat topology 可以结合 single-rail/multi-rail hybrid，为关键 traffic class 建立受验证的最优路径；network controller 拥有 topology/route revision，request scheduler 只能在已批准路径上分配请求。

减少交换层级和光模块能够降低成本与排队，但唯一最优路径也减少冗余，放大 rail mapping、链路健康和故障恢复压力。traffic mix、NIC locality 或 topology epoch 偏离验收域时，应回退 Clos/ROFT 多路径、ECMP、保守共置或带宽隔离。ZCube 官方案例只支持同 GPU、软件与应用条件下的 GLM-5.1 coding workload、千卡迁移和作者报告的两周运行及性能/成本数字；缺少逐请求原始 telemetry 与独立复现，不能外推到任意模型、网络规模和故障率。
<!-- semantic-body-binding:SF-2026-ZAI-ZCUBE-INFERENCE-NETWORK:end -->

不改Clos交换机时，长KV flow也可在sender侧避开已知热点，而不只等ECMP随机分散。先按已知五元组hash建立本peer到spine的source-port候选，再用短期reservation协调路径；冲突按约定顺序裁决、败者重选，全部占用时回ECMP。[ARK的受限协议](https://arxiv.org/html/2610.41160v1#S3)利用长flow摊薄控制成本，但异步预约仍有短暂碰撞，端口可控不证明全局无冲突或任意hash可逆。拓扑、hash和reservation epoch须绑定transfer计划，KV可消费仍等接收端completion。<!-- source-family:SF-2026-ARXIV-2610-41160 -->

Hash探测、预约广播、时钟/端口与QP管理均付费；失release、链路变化和更深拓扑会使旧表失效。CPU查表微秒数不含完整NIC/控制网络，基于RDMA和Serving profile的模拟不是实机端到端TTFT/SLO。长flow、可核hash与受控竞争之外，或净收益无法验证时，保普通ECMP、批准的静态route与带宽隔离，不由单flow FCT下降取消回退和故障处理。

### Remote-memory 依赖链可以下沉，但只能执行受限程序

把 page-table walk、lock、KV block gather 或 MoE expert gather 拆成多次 host RPC，在依赖短、远端内存访问少时清楚且易调试；当一次 PD handoff 或 remote PagedAttention 需要串行追随多级指针时，网络 RTT 会被依赖深度放大。一个可选分支是在 memory-side NIC 上预注册静态可验证的 compact program，把受限的 load、compare、branch 与 gather 链压缩为一次 request，由 compiler 证明 ISA、地址范围与终止条件，再由 NIC 执行。

减少 RTT 的代价是缩小表达能力、扩大 NIC trusted computing base，并把 program/version、buffer bounds、completion 与 replay 语义加入 handoff identity。复杂动态逻辑、验证失败或 NIC 状态不可恢复时必须回退 CPU/RPC；该分支也不能替代 KV generation、destination ownership 和 end-to-end SLO 验证。`arXiv:2606.13708v1` 只支持作者 FPGA prototype、所列 graph/page-table/lock/MoE/PagedAttention workload，不证明任意 SmartNIC 或生产网络都能获得相同收益。

<!-- source-family:SF-2026-ARXIV-2606-13708 -->

### 从完整到达再执行到 Progressive Verified Handoff

在讨论何时提前执行之前，先区分传输格式与接收端驻留格式。Q4序列化包可以减少被搬动的payload，却仍可能在注入时恢复FP16 `past_key_values`，因此不自动节省接收端attention的驻留空间或算术。应分别计量打包、搬运、反量化/注入和下一次forward，并将重Prefill与原生cache恢复都作为参照。[受限多Agent交接原型](https://arxiv.org/pdf/2605.03884v1)恰采用这种Q4→FP16兼容路径，且与基线runtime不同、时延仅两次测量；它支持拆账与重Prefill取舍，不证明原生低比特attention、拓扑分配优于局部策略或生产PD加速。逐hop质量误差与兼容metadata也要另验，费用或误差不划算时仍保留完整cache复制或重算。这里复用的是handoff原理，不把多Agent原型等同于PD实现。<!-- source-family:SF-2026-ARXIV-2605-03884 -->

传统 handoff 以完整、精确的 KV 为 commit unit：destination 只有收到全部 bytes 并验证 metadata 后才开始 Decode。
它浪费了传输与计算可重叠的机会，却最容易证明 correctness。若低比特近似能够较早到达，可以把 handoff 拆成
provisional 与 committed 两条 frontier：

```text
request + KV generation identity
→ send prioritized low-bit representation
→ begin provisional computation
→ stream higher-fidelity refinements
→ verify drafts against the declared target model / KV distribution
→ correct / replay when needed
→ advance verified commit frontier
```

“验证通过”必须说明相对哪个 target。[Lynx v1 §4.3–5](https://arxiv.org/html/2607.01831v1#S4.SS3)以 Residual 到齐后重建的 `Q_full` 验证草稿，原型说明为更高精度 INT8 KV；相对这个 target 的分布保证，不等于逐字恢复原 BF16 KV，也不因任务准确率接近就成为 BF16 分布等价。若只按容许误差接受近似结果，还须另声明质量合同，不能把它命名为 exact commit。第48章拥有 acceptance/correction 的算法条件，本章只延续其 target identity 与提交边界。

这不是让近似 KV 静默成为新真值。Destination 必须记录每个 layer/block 的 fidelity、generation、verification
结果与 correction ownership；取消、retry 和 worker failure 也要区分 provisional buffers 与 committed state。
如果误差率高、verification 接近重算成本、网络无法与计算重叠，或 tail SLO 不允许 rollback，完整到达再执行仍更好。

Lynx 的作者实验在披露的长上下文模型/任务与 Ascend-oriented LMCache/vLLM 路径上支持分层量化、优先传输和
verify/correct 的受限收益，但没有覆盖生产并发、独立复现或跨硬件稳定性。它提供的是一个 `Alternative Branch`：
用 speculative work 换 handoff latency，而不是证明所有 PD 服务都应以近似状态启动 Decode。

## Split Inference 的 Activation 也需要可恢复传输身份

把模型 head/tail 放在可信端、middle layers 放在云端，会让边界 hidden state 成为每次调用的通信瓶颈。若历史 token span 可精确匹配，可将它作为 Prefill reference；同轮已重建 activation 可供返回路径复用，Decode 则只能用 causal predictor 提供 provisional reference。发送端必须按实际 wire format 自行重建 reference，再编码对齐 residual，避免两端状态逐轮漂移；reference miss、校准失效或质量门失败时传原始 activation。它用索引、预测与残差解码换带宽，不能把隐私边界或近似质量当作已证明。`arXiv:2608.04991v1` 只在三模型、九个 model-link pair 上支持该分支。<!-- source-family:SF-2026-ARXIV-2608-04991 -->

另一条分支允许训练 split body 与 codec，把通信率和下游语言任务损失共同优化；此时压缩对象不再必须逐元素重建原 activation，而是学习满足任务质量的有损表示。量化 latent、hyperprior 与 entropy model 一起决定 wire bits，rate 权重改变后还要重新训练相应模型。因而它既不是给冻结 checkpoint 套一个通用无损 codec，也不同于上面的 reference/residual 复用：质量责任已扩展到模型训练与 codec 配对，split 层、模型 revision、量化及 entropy 格式必须共同冻结，不能把不同训练点的 perplexity/bit-rate 曲线当作原模型零损失压缩。<!-- source-family:SF-2026-ARXIV-2601-22002 -->

自回归传输还要求 side information 可追加：当前 token 的 hyperprior 只能依赖当前及此前可用输入，接收端沿同样顺序解码并保留对应状态，不能为了更强 entropy prediction 借未来 token 或整段重编码。这个接口用 side bits、预测网络与 CPU arithmetic coding 换带宽，是否合算仍取决于完整路径。[GPT-2 Small/OpenWebText 的受限实验](https://arxiv.org/html/2601.22002v1)中，独立训练的高 rate 权重点会不稳定；受测 CPU/GPU codec 虽比 Deflate 快，却明显慢于 Zstandard。带宽交点来自固定协议开销假设，不是线上 SLO 测量。因此原始 activation、通用 codec 或不同 split 层仍是合理回退；执行层与下一章 scheduler 必须把质量预算、codec service time、追加状态和链路竞争一起结算。

## 从 P/D 到 P/D/A/F：分离是条件化切分，不是单向演进

阶段边界还会随 attention algorithm 改变。Dense attention 的 quadratic compute 与大 KV footprint 可能适合 HBM-rich GPU；subquadratic attention 与 FFN 的 arithmetic intensity、state footprint 和 SRAM reuse 不同，最优 A/F placement 不再等于传统 P/D 切分。重新分片可提高异构资源利用，却增加跨设备 activation、graph 与故障域；模型小、链路慢或 co-location 已满足尾延迟时，原有 P/D 或单池仍更合理。

<!-- source-family:SF-2026-ARXIV-2609-13134 -->

P/D 按请求阶段切开 worker，但每个池内部仍同时执行 Attention 与 FFN。随着 model、batch、
KV width、MoE sparsity、precision 或 hardware 改变，这两个算子的资源画像也可能继续分化：

```text
Prefill-Attention   compute 随 prompt pair 交互增长
Prefill-FFN         主要随 processed tokens 线性增长
Decode-Attention    持续读取不断增长的 KV state
Decode-FFN / MoE    读取 dense 或 selected expert weights
```

这使 A/F 分离或四池 `P/D/A/F` 成为一种候选拓扑。但它不是 P/D 的自然下一版本，而是对
execution graph 的进一步 factorization。每多切一条边，既可能把不同算子映射到更匹配的
compute、bandwidth、capacity 或 power domain，也会新增 activation/state transfer、跨池排队、
同步、ownership transition 与故障恢复。更一般的判据是：

```text
resource_specialization_gain
+ reduced_interference
+ independent_capacity_or_power_control
>
new_state_and_activation_movement
+ queueing_and_synchronization
+ control_and_recovery_cost
```

因此 topology 必须由 workload contract 与端到端 SLO 选择，而不能按“池越细越先进”排序。
Co-location 在小规模、低异质性或链路受限时仍最简单；P/D 在 phase interference 占主导且 KV
handoff 可承受时成立；A/F 或 P/D/A/F 只有在算子级差异足以覆盖新增边界成本时才值得。

MoE的A/F切分还须共同选择消息粒度与容量单位：每GPU的Attention实例可保完整Attention权重和本请求KV，另一池各GPU承载多份experts；将gate放在expert侧，发送完整activation，可能用更多bytes换少routingmetadata、重排和细碎传输。[Janus的受限分支](https://arxiv.org/html/2512.13525v1#S3)先在node内聚合，再依目的数量/流量选择直接跨池发送或一对一进入目标node后multicast，返回亦先本地归约；不是取消collective、搬运或所有同步。两池独立增减实例可避免同幅扩容非瓶颈部分，却须同replica驻留、网络及staging预算一起验；低batch多Attention实例反可更慢，大batch大多expert均被激活时副本选择的余量又缩小。Expert侧可复用[第56章按activated-expert工作集选择副本的分工](./56-inference-scheduling.md)，但各GPU重复计算同一计划必须消费同batch/top-k、layout/实例epoch和确定顺序，小时级更新不免在途重配置一致性；distinctexpert数均衡也不保证热expert的token负载或真实时间均衡。原replica分配未显式约束每expert副本数不超过可放GPU数，与每GPU至多一份的placement条件可冲突，swap的槽计数/标识亦未闭，不据这些伪码批准完整allocator或动态迁移安全。有限H100/BF16/短输入对照报告的是不同A:E预算下perGPU效率，模拟两天弹性省GPU不冒实测整链；异构/TP/PD组合也不是本v1已测。全部profile/调参、更多activation/节点内collective、replica/staging/重复调度、统计重配/排空搬运和完整质量/尾SLO回归均费；通信、小batch或epoch/冗余支持不合时，保原单体/固定A:F比、已验placement与保守scale，不由少消息、细扩容或一条TPOT目标批准零状态代价、普遍净速和服务保证。<!-- source-family:SF-2025-ARXIV-2512-13525 -->

选定 Attention/Expert 两池以后，同一组请求也不必在两端切成一样的工作块。[FinDEP](https://arxiv.org/html/2512.21487v1)让 Attention 侧按请求分批，Expert 侧按已路由 token 另切工作块；Attention 侧的共享专家与远端稀疏专家读取同一激活，前者不必阻塞向后者发送，最终归并仍要等两份结果。这样固定 GPU 分组时，也能随工作长度调整两端粒度及先后顺序；但切得过小会多付启动、传输、暂存与归并，经验时间模型不代替真实排队或 SLO。在裁层模型与作者重实现 PPPipe 的比较中，Qwen/H20 单机的固定分组收益近持平，部分多机配置的收益也不能回填为尾延迟改善。链路快或负载不足时，原较粗的流水仍可保留。<!-- source-family:SF-2025-ARXIV-2512-21487 -->

### Q-first 依赖重排可让 Memory Sweep 与 Compute 重叠

常规 block 依赖让 Attention 完成后才进入 FFN，边界清楚且兼容既有 checkpoint；若 memory-side KV sweep 与 compute-side projection/FFN 可被模型结构重排为独立前沿，两类设备可以同时推进，再在明确 join point 合并。它缩短 critical path，却不是透明 runtime rewrite：训练、checkpoint 与算子语义必须兼容，join buffer、数值等价和失败恢复也进入 handoff identity。模型不可重训或单设备路径已足够时，原顺序仍正确。`arXiv:2608.15473v1` 只支持 Q-First 的作者模型、硬件与实验，不证明任意 Transformer 或 P/D 拓扑都获益。

<!-- source-family:SF-2026-ARXIV-2608-15473 -->

### 同一 Sequence 内也可以隐藏跨设备空闲

传统 PD 通过不同请求并行隐藏阶段差异；若 Attention 与 FFN 分居不同设备，同一 sequence 的数据依赖仍会让一侧等待。通过最小 block 重排，query 可以在 compute 侧继续工作时先发送，当前 K/V 随后作为非阻塞 cache write，从而把阶段串行改为协议级 overlap。

这种重排改变了模型执行顺序，需要训练或数值验证，不能作为已有 checkpoint 的透明优化。质量风险不可接受、网络无法异步或 stock runtime 不支持时，原始顺序仍是基线。收益还必须结算通信、cache write 与 pipeline bubble，而不能只看单算子空闲。

### 用异步 Expert Pipeline 缩小全局等待

<!-- body-source:SF-2026-ARXIV-2606-22541 -->
同步MoE Prefill把不同Attention DP组挡在共同barrier前，便于对齐，却让快组等待慢组。[ASAP §3～4](https://arxiv.org/html/2606.22541v1#S3)在PD部署的Prefill内部进一步分离Attention与MoE设备：发送方写目标buffer后发布ready flag，接收方等本DP组所需输入齐备再计算，消费后清flag；原buffer未清则backpressure，combine也等本组所需expert结果。去掉的是跨DP组全局栅栏，不是本请求数据依赖。

异步会碎化batch并让不同组乱序访问不同层。该分支用长度感知batch、双batch交错及设备侧layer-ID/权重地址表保持执行效率；通信与计算仍争L2/HBM，原实现因此未在Attention侧全面启用三stream重叠。

[首版 §5](https://arxiv.org/html/2606.22541v1#S5)在 CloudMatrix384 上固定 32 个 NPU die，比较同步基线与拆开 Attention、MoE 的配置。同步侧按 8K 分块也能减轻长短不一造成的等待，却仍要等同轮最慢组；异步侧同时改了设备分工和排程，不能把全部差额归给一面栅栏。两边原本就分离了 P 和 D，只测 Prefill 实例：按生产轨迹抽长度、排除超过 32K 的请求、模拟泊松到达，在 CANN 8.3、PyTorch 2.1 环境看平均 TTFT 与 5 秒门槛下的吞吐。这不能单独证明拆池胜过合池，也不保证 Decode 或端到端尾时延。新增buffer、轮询、调度与状态身份均有成本；stale/misroute、效率下降或slack耗尽时回同步/隔离路径，旧方案不被局部收益静默覆盖。


### Disaggregation 也重新定义 Failure Domain

Monolithic replica 把 Attention、KV 与 FFN/Expert 放在同一 worker group，故障时整组 restart 的语义简单，
但会丢弃所有 in-flight KV。A/F 或 MoE attention/expert 解耦后，状态不再对称：Attention worker 持有
per-request KV，Expert worker 主要持有可重载权重并执行无请求持久状态的函数。于是恢复可以按 role 分化：

```text
logical expert id --routing epoch--> physical expert worker
request id + KV generation --checkpoint--> recoverable attention state

expert failure    -> reroute / replay on shadow or replacement expert
attention failure -> restore committed per-request KV, then resume decode
```

这能把 service-wide restart 缩小为 worker/request-level recovery，却不是天然 correctness。Orchestrator 必须原子
协调 membership、expert-routing epoch、KV checkpoint generation 与 in-flight layer/token frontier；destination
不能把旧 routing table 下的 expert result 与新 epoch 的 KV commit 混合。异步增量 checkpoint 还持续占用 spare
memory、store 和 network，shadow experts 用闲置显存换取更短 reload，checkpoint/store 自身则成为新故障面。

Tarragon 在单故障、fail-stop、固定 H200 topology 与 Mixtral workload 上展示了 role-specific recovery，未覆盖
多点故障、partition、checkpoint-store failure、duplicate token 或 Byzantine behavior。正文因此只吸收
“stateful/stateless role → recovery policy”的机制，不外推其 stall/restore 数字。规模小、故障少、checkpoint
traffic 昂贵或严格 exactly-once 优先时，monolithic restart 仍可能是更可验证的旧方案。

2026 年两项 preprint 提供了互补但仍受限的证据：AFlex 在披露的 A800、模型、trace 与 SLO
条件下实现 A/F pool 和独立 power control；HeteroPanacea 用 component-level simulator 搜索
P/D/A/F、quantization、parallelism 与异构 NPU allocation。前者是有限平台实现，后者不是
cycle-accurate 或端到端 serving validation，代码也尚未公开。两者支持上述 `Principle Reuse`，
不能证明四池拓扑是跨硬件、跨模型的默认答案，也不能用作者峰值数字替代真实集群测量。

### 局部加速必须通过完整部署账本

即使某个 A/F kernel、pool 或 hardware pair 在局部测量中更快，也不能直接推出整个 deployment
更高效。公平的问题不是“一个固定的 co-located baseline 能否被新拓扑击败”，而是：在相同的
model、workload、input/output 分布、TPOT SLO、总预算、hardware catalog 与 runtime capability
下，各自允许独立优化后，最好的 disaggregated plan 是否仍优于最好的 co-located plan。

A/F 分池还会产生一项容易被局部 benchmark 隐藏的 **request-bearing-capacity tax**：用于纯 FFN
角色的 device 不再保存完整 request state 或 KV，因此不能独立承接请求。移除 attention/KV
memory、扩大 role-specific batch 或选择更适配的 hardware 所获得的收益，必须先偿还这部分
resident capacity 损失。Replica 数、worker ratio 和 device count 又是离散变量，设计空间会出现
threshold 与 near tie，而不是一条平滑的“局部加速越大、部署收益越大”曲线。

完整 provisioning 因而至少包含两层：先用 role-specific analytical/profile model 缩小候选
hardware pairs，再对候选完成端到端 placement、replica、parallelism、queue 与 budget 规划。
Analytical pruning 只减少搜索成本，不拥有最终 deployment authority；当两个方案的预测差距小于
profile 或模型验证误差时，应视为 near tie，并用真实 workload replay、canary 与持续 telemetry
裁决，而不是宣称架构胜负。

AFD-Ledger 在 Qwen3-235B-A22B 与 DeepSeek-V3.2 的有限 catalog、budget 和 TPOT SLO 组合上
进行了 analytical study，并用三组 LongCat 2.0 physical deployments 校验决策方向与预测误差。
这些结果支持“同 contract、best-vs-best、完整预算账本”的方法，但只覆盖 steady-state saturated
decode；installed-hardware reuse、elasticity、failure isolation、tail behavior 与生产中的 catalog
漂移仍未被证明。它是对前述 conditional factorization 的 `Direct Refinement`，不是证明 A/F
disaggregation 应成为默认部署。

### Model Switch 不能把 Weight State 与 Request State 混成一次迁移

固定为每个模型保留一组常驻实例，在模型集合小、HBM 充足时最可靠；多模型与 MIG 分区并存后，重复装载 weights 会让切换时间支配请求延迟。C2C 路径可以在设备分区间转移权重或复用已驻留副本，使 model switch 不必经 host reload，但 control owner 必须分别跟踪 weight revision/residency、KV/request state 与 MIG topology：前者可共享，后两者仍需逐请求交接。收益是降低切换停顿，代价是 C2C 带宽竞争、拓扑依赖和 stale-weight 风险；小模型、低切换频率或无隔离 DMA 时，独立常驻/host load 仍是更清楚的 fallback。

<!-- source-family:SF-2026-ARXIV-2605-19481 -->
exact-v1 §III–V 只证明论文的 C2C weight/state 路径，§VI–VII 的 MIG/hardware 结果不证明任意设备、模型或 KV 迁移都能获得相同收益。

## 调节资源池：Role、Precision 与共驻不是同一个旋钮

`x:y`只描述两个池有多少worker。下面再区分调度借用、专用硬件、数值/参数身份与同卡共驻，它们改变的约束不同，不能由一个“分离收益”合并归因。

### 从静态 Pool Ratio 到耦合的 SLO Control State

只按单池 queue length 调整 `x:y`，在 cache locality 弱、网络余量足且 P/D 两阶段近似独立时成本最低；hierarchical KV cache、routing affinity 与共享 fabric 同时存在后，一个请求在局部选择最短队列，可能把 handoff、cache miss 和另一池拥塞的 externality 留给全局。控制器需要在同一 epoch 中观察 P/D capacity、per-request SLO slack、KV affinity、handoff queue 与 routing congestion，再联合决定 admission、placement、multiplexing 以及何时从 cache-affinity 切换到 load-balance。

这不是要求每次波动都重排 pools。联合状态能在接近 saturation knee 时保护 tail budget，却增加服务时间预测、遥测新鲜度、控制振荡和跨租户公平风险；所需信号缺失或突发超出校准域时，应退回隔离队列、保守 admission 与固定 role ratio。`arXiv:2606.16264v1` 和 `arXiv:2606.17081v1` 分别为 SLO-aware multiplexing 与拥塞 externality 提供受限证据；它们的特定请求混合、三节点 B200 拓扑和吞吐/尾延迟结果不能外推为通用阈值。

<!-- source-family:SF-2026-ARXIV-2606-16264 -->
<!-- source-family:SF-2026-ARXIV-2606-17081 -->

若瓶颈只是网关看不到 Prefill 实例此刻是否可接单，不一定先改池比例。低争用时，本地短队列便宜；当动态 batching、前缀命中与持久流式连接使排队或连接数难以预测 Prefill 余量，[P/D-Serve 的有界转发](https://arxiv.org/html/2408.08147v1#S3.SS5)取消实验路径的本地等待队列，把 SSE 连接数降为候选排序，把接单权交还 Prefill：没有空槽就拒绝，由网关在 timeout 内顺序尝试少数候选；已算完但仍等 KV 交接的请求继续占槽，不算空闲。这样避免请求先落入忙实例的本地队列，却把重试流量和等待移到网关。设计时应把重试计入剩余 TTFT 预算；只有明确拒绝才允许顺序改派，超时或状态未知不等于尚未接单，不能据此迁移或重复执行。重试超预算应停止并沿既有过载路径处理。作者在 Ascend/MindSpore 的 Pangu 场景给出有界负载与归一化结果，不证明任意并发或网络下的新 SLO，也不改变上文 KV 所有权与故障清理。<!-- source-family:SF-2024-ARXIV-2408-08147 -->

### 从固定角色边界到 SLO-bounded Prefill Deflection

固定 Prefill/Decode pools 让 capacity、故障域和 ownership 简单，却可能出现一侧排队、另一侧保留短时 headroom。
直接把 Prefill 丢给任意空闲 Decode worker 会改善 TTFT，却可能阻塞下一轮 token step，破坏更敏感的 TBT/TPOT。
因此 deflection 必须是一次带证明义务的临时借用，而不是看到空闲率就迁移角色：

```text
observe prefill queue + decode active batch
→ estimate native-prefill TTFT
→ predict decode step latency under candidate prefill chunks
→ reserve safety margin against TBT SLO
→ schedule only the largest safe chunk sequence
→ continuously re-check state; reject or fall back when stale
```

控制器至少要绑定 prediction model/revision、observation timestamp、chunk schedule、TBT budget、tenant fairness 和
fallback。预测误差与 stale telemetry 会把“可借用 headroom”变成 SLO violation；中心 dispatcher 还会成为新的
延迟与故障点。负载稳定、pool ratio 容易调整，或 Decode SLO 极紧时，固定 role boundary 仍更稳健。

Kairos 的作者实现基于 vLLM 0.18.1，在 A100、DeepSeek-v2-Lite、bursty trace 与所列 P95 TTFT/TBT 合同中验证
该机制；它未覆盖 request migration、prefix-cache interaction 或分布式 dispatcher。因此这里保留的是
“用 Decode slack 前必须证明每一步仍满足 SLO”的控制原则，不外推作者吞吐数字。

### 阶段专用硬件与可改派余量

阶段拆分还可以深入计算数据流，而不只是把同样的 GPU 分成两池：Prefill 的大矩阵可使用 systolic array，包含 SSM 的模型还须安排局部 recurrent state 的保留与递推；小 batch Decode 则可能更适合 vector reduction、局部状态与更高内存带宽。这样用阶段专用计算换取更多硬件类型、封装和 KV/state handoff 耦合，不取消两池排队和资源匹配责任。[受限硬件设计](https://arxiv.org/html/2603.15530v1)的收益来自 RTL/周期仿真，计算峰值与内存配置也不等同 GPU 对照，并假设两池吞吐匹配而未模拟多请求调度；不能据此授生产 SLO 或将全部差距归给数据流。专用硬件不可得、handoff 或突发负载抵消收益时，同构 GPU 分池或原共驻路径仍是合理基线。<!-- source-family:SF-2026-ARXIV-2603-15530 -->

相位专用化还须为未来workload漂移留退路，而不只最大化当前P:D配比的峰值：按目标trace联合选择阵列、vector/cache与内存，在削减非主相位资源时仍保留跨相位可运行能力，部署后才可能将已有chip逻辑改派。[SPAD的受限设计](https://arxiv.org/pdf/2510.08544v1)用这份余量降低专用资源搁浅风险，不是重新制造芯片，也未免除KV所有权、drain/warm-up、双端权重驻留与软件支持。Prefill的短batch或极长prompt、Decode的大batch可能改变瓶颈，改派还可降低可承受请求率，不能从两个专用配置推任意重配都更好。应共同冻结模型/精度、输入输出人口、互连、池比例与各相位可执行范围，以完整质量和SLO重验。模拟器预测与die/memory价格模型不是新芯片实测或含封装/设计的采购TCO，TDP估算也不是energy/token；全部设计/验证、配置搜索、软件/kernel、状态交接和回归都付费。漂移、资源或接管费用失配时，保同构分池、较通用硬件与原共驻路径，不由相位专用或可复用名称批准普遍降价、降能耗和生产时限。

<!-- source-family:SF-2025-ARXIV-2510-08544 -->

不换芯片时，也可以把较重的部署计划和较轻的相位改派分开。[ThunderServe 的受限云 GPU 设计](https://arxiv.org/html/2502.09334v1#S3)先用实测配置和链路模型联合选择副本分组、并行方式及 P/D 配对，避免便宜的局部算力被慢链路传输 KV 的等待抵消。在线负载变化后，固定仍可用副本的权重与分片，只改 Prefill / Decode 角色和交接路径；这样省去重新加载参数，不表示已有 KV 可随意交给任意副本，也不恢复已经丢失的状态。作者的撤掉 Decode 副本对照只支持该配置的重规划，不是跨地域或任意故障下无中断的证明。须计监测、重路由、在途 KV 接管和临时排队；存量副本不能接管、布局或 SLO 不满足时，仍要完整重规划、补副本或退回共驻。<!-- source-family:SF-2025-ARXIV-2502-09334 -->

权重可被两个阶段读取还不够，临时改派的实例若没有**现成且够新的请求状态**，仍要等整份 KV 搬运。一个[受限的配对副本方案](https://arxiv.org/html/2411.05555v1#S4.SS1)在容量许可时让 Prefill 方保留原 KV 副本，Decode 方每步把新增的 KV 回传。Prefill 闲时即可在同一对实例间分担不同请求的 Decode；这不是让两方同时给同一条序列追加。回到 Prefill 前，新的状态要能交给另一侧继续使用；副本位置、已提交 token 与同步水位决定可改派集合，不能以两个空闲同模型实例替代这份条件。

它用额外驻留和持续同步换去角色切换时的大块搬运；状态落后、显存紧张或网络不能吸收增量时，宁可少复制、固定 Decode owner 或按原交接重建。作者的 Llama2-70B/H100 等结果来自系统模拟，不是线上改派或故障接管的证明。<!-- source-family:SF-2024-ARXIV-2411-05555 -->

同一对 Prefill/Decode worker 也可保持请求角色不变，只把一部分请求的 **Decode Attention** 交给与 Prefill 共卡的执行器。[Adrenaline v1 §3–4](https://arxiv.org/html/2503.20552v1#S3)将这些请求的 KV 放在远端执行器，Decode 仍负责其 projection/FFN，每层发送本步 Q/K/V、等待远端 Attention 输出回到本地批次；所以这既不是拿着最新 KV 副本改派整请求，也不是固定建第三个算子池。能否回借取决于远端 HBM 容量与带宽、为 Prefill 达成 TTFT 留出的 SM 余量，以及 Decode 侧非 Attention 可承受的 batch；通信或远端 Attention 超过本地可重叠窗口会逐层停等。原作者只在单机 A100/NVLink、Llama-2 FP16 与所测请求混合上比较：低载吞吐近似，ShareGPT 的高卸载比例反退（§4.3、Fig. 15 题注），不保证跨机或尾延迟。计入 KV 驻留、通信、共驻竞争和排队后，余量不可靠时仍保原 PD 的本地 Decode Attention，不因 Prefill 表面空闲自动卸载。<!-- source-family:SF-2025-ARXIV-2503-20552 -->

若 Attention 从长历史读取大量 KV，而其余算子仍需要较强的计算能力，可以长期为这两类工作分配不同设备。[Lamina v1 §5](https://arxiv.org/html/2405.01814v1#S5)让内存设备保存请求 KV 并计算 Attention，计算副本保存权重并交替运行 Attention 之间的模型片段。固定错峰让每批请求保持原计算副本，Attention 期间副本等待，控制较简单。旋转错峰则让同一批的下一片段交给另一计算副本，让多个 batch 交错使用共享内存设备池，KV 继续留在该池。能否填满空档取决于各片段的耗时能否配平，以及送回 Attention 结果和交接残差等上下文所需的通信能否重叠。作者用同型 A100 划分两类角色测原型和链路，低价内存设备的经济性来自估计。小 batch 时轮转会增加等待和传输的相对负担，片段失衡或链路不足时可保固定错峰或恢复共驻。<!-- source-family:SF-2024-ARXIV-2405-01814 -->

对于已有 token 级稀疏注意力的模型，还有一种切分：Decode 继续执行本步计算，但不必把所有历史 KV 都占在 Decode 侧。[UnifiedKV 的受限实现](https://arxiv.org/html/2612.15197v1#S4)用同一 NVLink 域内的 Prefill 余量 HBM 存冷历史，热点才整页晋升；Decode 按本步选择结果只拉需要的冷 token，并在两条读取分支的贡献上合并 Attention 统计量。这里共享的是可读容量，不是把 Prefill 与 Decode 混回一个迭代队列，也没有删除逻辑历史。在流量变化时，若借出的 HBM、带宽或计算会压低 Prefill 自己的达标率，就要先限借或退回独立池。原型只在受测的原生稀疏模型、同域链路及调度配置下报告收益，不能移植成跨机网络或 dense Attention 的结论。<!-- source-family:SF-2026-ARXIV-2612-15197 -->

### Precision、布局与参数身份分别验收

阶段差异也可能进入 precision policy。统一高精度最易验证，却放弃新硬件的低精度吞吐；全流程低精度最简单，
但 Prefill 对 prompt evidence 的压缩误差与 Decode 对 recurrent KV/weight read 的敏感性未必相同。条件化分支是：

```text
uniform precision
→ phase-specific Prefill / Decode precision
→ initial KV written in a Decode-compatible layout
→ typed handoff with quantization and kernel identity
→ end-to-end quality, TTFT, TPOT and goodput gate
```

局部 Prefill kernel 变快不等于 TTFT 变快，更不证明 PD topology 的总收益；conversion、KV transfer、queue 和
fallback 都必须计入。Mix-Quant 的作者结果仅支持指定 Blackwell/vLLM、模型和 isolated Prefill contract，
不能把约 3× operator latency 外推为服务收益。Co-located single precision、weight-only Decode 或更高精度
Prefill 在兼容性、链路成本或质量 evidence 不足时仍成立。

阶段布局也可以在生成KV时就保留一份最终owner，而不等prefill结束再全量搬成decode格式。对每block先固定canonical shard，在早期容量宽松、未来复用多时增加临时replicas；随着历史增长和剩余复用减少，只收回这些额外copy。[受限progressive-layout分支](https://arxiv.org/html/2610.34731v1#S3.SS1)由此把可变读取locality与固定最终所有权分开，收敛不是重新迁移owner数据，也不是已经完成跨P/D pool的状态交接。

副本数下降也不应立即让在途attention失去输入：先标draining、停止向新chunk派发，待已有依赖完成才释放buffer，最后只剩原owner shard供decode读取。这里的安全条件是每份copy的真实依赖与每node实际容量，不是平均replica-factor公式；即使factor降到一，owner-only不fit仍须缩context/另分片或拒绝，不能由max(1,·)补成容量保证。临时复制、目录/引用、drain等待、通信buffer和后续归约全付费，KVstationary也不免query/partialstate跨网；布局或净预算不合时，保staticsharding、显式转换/完成检查与原较短请求，不从减少末端转换批准无迁移成本、任意大context或生产SLO。<!-- source-family:SF-2026-ARXIV-2610-34731 -->

阶段分工还须区分改变数值格式与改变已学习参数。只在 Decode 关闭 activation quantization，仍可沿用一套权重；若分别训练适合 compute-native Prefill 与 weight-only Decode 的参数，交付对象就成为经过共同训练或兼容训练的 prefiller/decoder pair。KV 必须绑定产生它的权重、量化和执行路径，不能仅凭 layout 与 token history 相同就授权重建替换：Decode 已生成的 assistant token，其 cache 未被证明等于后来用 Prefill 参数回放所得的 cache。

双参数 artifact 用更专门的阶段计算换额外存储、训练与加载状态。[Disaggregated Quantization 的受限实验](https://arxiv.org/html/2609.26333v1)验证单机、batch 1 和给定格式的质量/性能，本地按 block 借用 Decode buffer 加载 Prefill 权重并非任意稀疏 MoE 的通用方案；短 prompt 的切换成本更难摊薄，多轮 cache 重建也未测。末端多个 checkpoint 的误差条不是独立训练 seed。参数 pair、cache producer 身份或端到端收益未通过时，保留 format-only、单参数 co-located 或较高精度路径，不从阶段速度推统一 SLO 保证。<!-- source-family:SF-2026-ARXIV-2609-26333 -->

多个同架构的任务模型还可以保留各自 Prefill 参数，却共享一个冻结的 Decode 模型，使不同任务的生成请求进入同一 Decode batch；这不是把任意 fine-tuned Prefiller 的 KV 直接交给 base Decoder。Prefiller 须通过冻结 Decoder 的生成损失学习兼容的 prompt KV，而后续 token 与新 KV 仍由该 Decoder 产生。不妨只看两个历史位置。若各自的 Q、K 在同一套坐标里一起交换两个通道，点积不变；若只换了交来的 K，冻结端的查询 `(1,0)` 原本在键 `(1,0)`、`(0,1)` 上打出 1、0，现在就变成 0、1。两份缓存形状相同，读的重点却反了。这里用换坐标说明接口风险，不假定微调实际只做了置换。

[SUN 的受限实验](https://arxiv.org/html/2603.02599v1)中，直接组合任务 full-finetuned Prefiller 与 base Decoder 明显降质，兼容训练也并非在每个任务都达到独立 full-finetuning 的质量。这个分支用额外任务训练、Prefiller 驻留与 handoff 状态换跨任务 Decode 复用；证据只涉及同架构、同尺寸的任务变体，不能推到任意跨家族模型。质量、KV producer 身份或实际端到端收益不成立时，保留独立 Decoder 或单模型路径，而不以每个 Decode GPU 的吞吐改善替代整个服务的 GPU 成本与 SLO 验收。<!-- source-family:SF-2026-ARXIV-2603-02599 -->

若共享压力主要在长 prompt 的重复处理，而不是跨任务 Decode batching，参数分工还可以反过来：冻结一个共享 Prefiller，训练各任务 Decoder 消费它产生的 KV。[PrefillShare 的受限机制](https://arxiv.org/html/2602.12029v1)因此与前述冻结 Decoder 的分支方向相反，并非任意 fine-tuned 模型天然共用 base KV。Decode 生成的新 token 及其新 KV 由任务 Decoder 产生；后续轮次若交回共享 Prefiller，需回放这些新增 token，不能把两种 producer 的状态静默视为同一缓存。兼容训练和多轮回放是接口成立的成本，token history 与 layout 一致仍不足以证明语义等价。

这个分支用额外任务训练、Decoder 驻留及回放/传输成本换共享 Prefill 的计算与状态复用。作者证据限定于同架构任务变体，质量结果并非所有任务都无损；低负载时收益可能接近原独立路径，极高负载又可能受 handoff 限制。不能把减少 Prefill 重复计算外推为整个服务免费或普遍更快。应绑定真正的 KV producer、训练 pair 和回放策略验收质量与端到端 goodput；身份、质量或收益不足时保留各模型独立 Prefill/Decode。<!-- source-family:SF-2026-ARXIV-2602-12029 -->

## 共驻与分离之间：把同一资源池分时或分区使用

独立池隔离了部分执行干扰，却不总值得付出整份权重和跨设备交接。下面的分支保留阶段分工，但改变其物理边界；逻辑队列、SM份额或API代理各自只控制一部分资源，仍须核共享HBM、通信和在途状态。

若 transfer 与第二份模型容量过贵，也可以在同一组 GPU 上复用 weights/KV，并让 P、D 分段交错执行。
但分布式 MoE 不能只靠本地 stream 排序：例如 D 的 AllGather 使用 `{0,2}`、`{1,3}`，P 的 AllReduce 使用
`{0,1,2,3}`，不同 rank 若先驻留不同 collective，就可能互相等待。独立 communicator 只隔离各自状态，
不建立跨 communicator 的全局顺序。一个受限方案在安全分段边界对齐各 rank 的 enqueue 阶段，并用一致的
device order 排列冲突调用；不冲突的计算仍可重叠，不必等待整个 P 完成。

同时，P、D 可共享权重与 KV，却必须分开会被通信 kernel 修改的 buffer、counter、workspace 和 transport
状态；取消后的半完成操作不能立即把存储交给下一请求。[AInfer-PD](https://arxiv.org/html/2609.00993v1)
为相交 collective 与 DeepEP 双路径提供了这种实现证据，但只在匹配参与者、健康传输与 backend progress
假设下消除所识别的等待环，不证明任意拓扑无死锁。新增同步与状态开销也要进入上面的不等式：rollout
完成更快仍可能让 TTFT 变差。无并存 P 工作、缺少合法切换边界或尾延迟更重要时，串行执行或物理分池仍合理。

共用设备还不必让两个阶段采用同一并行度。只要 weights 与 feature 分片兼容，可以在 dense linear 算子中拼接本 rank 的 Prefill/Decode tokens、共用 GEMM，再在 Attention 处分路：Prefill 走跨 rank sequence parallel，Decode 保持本地执行，之后重新汇合。[Conflux Parallelism 的受限实现](https://arxiv.org/html/2610.37810v1#S4)由此在统一并行 co-batch 与物理分池之间增加一条选择；它复用 linear 的权重流量，而不是让彼此不同的 Attention layouts 强行进入同一个 kernel。

新边界仍有成本：固定 base TP、分段 graphs、独立 streams 与 SM 预算需要共同校准，Prefill 完成后也仍须将 KV 汇聚到选定 Decode rank；block aliasing 共享存储视图不等于零搬运。Dispatch 要兼顾当前 Decode load、TBT-safe chunk 和真实 KV 容量，profile contention 也会漂移。作者证据限 NVLink 内单 XP instance、指定模型/trace 与逐 token deadline 的 goodput，未验 global routing；Decode-heavy trace 的收益更小，异步调度也非免费。布局不兼容、干扰或净 SLO 收益不足时，保留统一并行的 chunked prefill、串行同池或 PD 分离，不把算子可拼接推成任意集群的默认拓扑。<!-- source-family:SF-2026-ARXIV-2610-37810 -->

同一批GPU也可以保留两种chunk配置，而不把每个worker永久固定为只做Prefill或Decode：大chunk侧更利于Prefill，小chunk侧减少Decode干扰，两侧都可执行mixed batch。再把请求的两个阶段与实例角色分开，才有机会用某些请求尚余的TTFT/平均TPOT预算换另一些请求的达标资源；这是对固定共驻和固定分池的混合分支，不需要先假设异型号GPU。

[一种受限latency-shifting实现](https://arxiv.org/html/2508.01989v1#S3)先让Decode进入低干扰实例，再把当前已生成较长、尚有平均TPOT余量的请求迁到大chunk侧，接近界限时回流；Prefill则按排队、执行和传输估计选择仍可达标的实例。KV迁移、离线搜索和分钟级重配均付费，频繁回流是配置失配信号，平均TPOT也不保证每步TBT。八A100/NVLink、FP16与合成到达的联合SLO收益不授任意负载最优；空可行集的实验随机派发不能冒已实现拒绝策略。预测、链路或净goodput不合时，保固定chunk共驻/分池与明确过载处置，handoff身份仍按本章原合同验收。

多模态请求还会在 Prefill 前增加 Encode，阶段拆分因此要联动入口等待和局部共驻配置，而不是只调整两个池的数量。Encode 可把输入积成 microbatch，在 batch 满、到达间隔超过阈值或首请求等待过久时执行；按到达率设置间隔阈值依赖 Poisson 等流量假设，age 上限也只限制该 batch 的等待，不是全程 TTFT 上界。部分 Prefill 可以与 Encode 共驻，剩余请求远程 Prefill；按请求计数控制分流偏差，不等于按 token 或模态计算量均衡。离线容量代理和 batch profile 可以缩小配置搜索，再用真实流水线 trial 验证，但 throughput 最大、平均延迟 tie-break 与显式 SLO goodput 优化是不同目标。[EAServe §2–4 的受限机制](https://arxiv.org/html/2609.31551v1)

软件 TPC mask 约束 SM 份额，却不隔离 HBM 带宽，共驻仍会争夺内存，因此 Decode 保持专池，视频等 workload 也可能不适合 Encode–Prefill 共驻。Profile 与搜索有准备成本，突发到达或输入尺寸漂移还会改变容量模型；作者单机、指定模型与合成到达实验中，吞吐小幅变化并不阻止 tail TTFT 明显退化。不能由 microbatch age、阶段峰值或配置搜索宣称生产 SLO 已保证。端到端 goodput、传输和质量未达标时，保留 co-located、独立 Encode/Prefill/Decode 或更保守的批等待配置，而不是强制所有模态采用同一分离比例。<!-- source-family:SF-2026-ARXIV-2609-31551 -->

若独立 Decode 池在视觉负载变化时空转，还可以把逻辑拆分保留到进程与状态边界，但让三个阶段使用同一组 GPU：在同一执行域对 Encode 和 Prefill 分别限量、串行发出计算重的块，独立的 Decode 进程仍能与它们重叠。预处理到 Encode 要交接 patch，Encode 到 Prefill 要交接视觉 embedding，Prefill 到 Decode 则交接 KV；不同缓冲的就绪和回收条件不能因物理共驻而合并。[UnifiedServe 的受限对照](https://arxiv.org/html/2512.17574v1#S4.SS5)中长视频收益还包含独立视频解码路径，短视频才用相同解码器对照；低成本图像的达标率可由原共批取得更好结果，完全分池仍能给出更低的 Decode 尾间隔。应联合验证各阶段预算、图像/视频混合流量、共享带宽和完整 TTFT/TBT；严格隔离或干扰难以预测时，保物理分池或原共批。

异构设备还可在一个请求的Prefill内部按token边界分工，而不只把完整请求送入不同池：较弱设备先为prompt前缀计算全层KV，较强设备接收这些状态，再补算剩余后缀并承担后续Decode；这不是将模型层划成pipeline。[受限部分分离分支](https://arxiv.org/html/2509.17357v1#S3)还尝试把后缀chunk与高端设备已有的Decode批重叠，让前端和后端的实际服务时间共同决定前缀长度。前缀KV必须绑定同一请求、位置、权重和并行布局，并在后缀消费前完成交接；先在弱卡计算并没有免去强卡最终保存完整历史的容量。切得更多既会改变弱卡排队与传输，也会改变强卡补算对Decode的干扰，不能用一次两段时间相等的profile签发最优partition或硬TPOT。应按输入/输出长度、当前Decode批、硬件与链路校准切点和chunk，并保存估计新鲜度与回退条件；双端权重、全部KV驻留/搬运、后缀计算、排队和同步均计费。长输出或Decode已饱和时，弱卡分担更多Prefill未必带来收益；模型、状态或净预算不合时，保留完整PD、原chunked共批或同驻路径，不由异构利用率和局部吞吐提升批准普遍更快。

<!-- source-family:SF-2025-ARXIV-2509-17357 -->

请求的交接点还可以越过首个生成 token，不必固定在 Prefill 结束时。[DynaServe 的 Lead/Follow 分支](https://arxiv.org/html/2504.09285v1#S3.SS3)既能让 Follow 补完剩余 prompt，也能让 Lead 先生成几个 token 再由 Follow 续写。改变的是这一请求的分工，不是给两台 GPU 改派常驻角色。切到生成阶段后，除可继续执行的 KV 和 token 位置外，接收端还要知道哪些输出已经提交给客户端，续写不能重发这些 token。让 Lead 多做几步可减轻 Follow 的 Decode 压力，却也会延后交接，增加前段驻留并改变两侧批处理；应把排队、搬运和输出间隔计入同一请求的预算，预算不合时保留固定切点或共驻。
<!-- source-family:SF-2025-ARXIV-2504-09285 -->

当主要压力是同一GPU内的阶段干扰，而不是跨池容量不足，还可把Prefill和Decode拆成独立队列与stream，在同一GPU内动态分配SM份额，而不要求两套完整设备池。[一种受限实现](https://arxiv.org/html/2507.06608v1#S4)以kernel饱和profile和KV流量代理估计阶段代价、调整SM份额，并以请求长度和年龄修正Prefill排序；这区别于让Decode继续专池的Encode–Prefill共驻，但SM划分仍不隔离共享显存带宽。模型估计与异步重配也不提供任意负载的硬SLO：单独把资源偏向Decode可推迟Prefill，短请求优先又可能伤长尾，两者须按同一请求人口共同验收。profile、layout准备、重配/调度、拆批重复权重读取与所有KV状态均付费，不能把不同GPU数量的基线或局部迭代延迟当同预算goodput。成本模型失配、重配不稳定、队列公平性或尾延迟不过关时，保留静态份额、chunked共批或独立PD池，并绑定实际producer/consumer及状态恢复边界，不由逻辑阶段分离宣称带宽、内存或输出正确性已隔离。
<!-- source-family:SF-2025-ARXIV-2507-06608 -->

当 SM 份额在 worker 启动时固定，同一组 GPU 上调整 P/D 比例也可能需要换进程。若权重和 KV 由被替换的 worker 持有，计算份额调整就会顺带触发状态搬运或重算。[一种 MPS 实现](https://arxiv.org/html/2504.19867v1#S4.SS3)由常驻进程持有共享权重与 paged KV，先初始化采用新份额的 worker，再让旧 worker 完成本轮迭代、保留已生成 token，并让新 worker 接续原有页映射。跨进程共享页仍需原子分配，交接时还要核对最后提交的位置和并行布局，才能继续使用原 KV。

该方案的多卡原型要求 P、D 采用相同的 TP/PP 并行布局，新旧 worker 短时间共存也会争抢共享资源。作者在受限的 Llama 和 DeepSeek 实验中观察到不同负载下的收益，MATH-500 的 DeepSeek-V3 设置仍有 P90 TTFT 反退。这里能采用的是计划内换进程与常驻状态分离的机制。故障恢复、不同布局间的续跑和任意负载下的尾时延需要另验。状态不能安全交接时保留固定份额、原共批或显式移交状态的分池。<!-- source-family:SF-2025-ARXIV-2504-19867 -->

同一设备还可以把 Prefill 和 Decode 分成较长的连续时段。单副本分时容易让新请求等到下一次 Prefill，[EcoServe](https://arxiv.org/html/2504.18154v1#S3.SS3)把多个副本的 Prefill 时段错开，并根据各副本已生成的 token、累计的平均 TPOT 余量与预估 TTFT 选择接收新请求的副本。已在途的请求和 KV 继续留在原执行实例。这个选择用副本之间的相位协调换取更短入口等待，并增加状态上报、画像和保护旧请求的责任；状态过期时，新批 Prefill 仍可能耗尽旧请求的余量。

作者以预计阶段切换和两种 SLO 衡量准入，原型不保证每个 token 的间隔或任意负载的尾时延。短输入实验也有原共批路径占优的情况。实例数不足、流量突发或状态不够新时，可以保留原 chunked 共批、固定时段或物理分池，再按同一负载的 TTFT 与 TPOT 验收。<!-- source-family:SF-2025-ARXIV-2504-18154 -->

同GPU内的空间分工也不必每轮都开启：先把本轮query、cached context与通信成本共同纳入latency预测，预计mixed batch可满足Decode间隔时仍用原chunked共批，只有预计超界才为Prefill/Decode分别分配SM。[一种受限条件切换](https://arxiv.org/html/2511.04791v1#S4)还预留多个未来Decode步的KV和metadata，在一批Prefill期间先发Decode graph、连续推进k步，以减少CPU同步造成的空窗；这同时扩大提前承诺的状态，EOS、取消、新请求及实际KV完成仍须executor处理，不能从预排metadata推断已完成token。SM mask不隔离共享HBM，预测td小于阈值也不认证硬尾延迟；所测平均TBT/吞吐与lightload TTFT反退须分别保留。Profile、graph/调度、额外预留与通信均计费，成本模型或多步状态不合时回退逐步同步、固定份额、原chunked共批或独立PD池，不由较少CPU停顿批准任意负载的隔离与SLO。<!-- source-family:SF-2025-ARXIV-2511-04791 -->

缺少可用空间分区时，阶段控制还可以下沉到应用与设备之间的runtime API，而不必先改模型或把每个worker永久绑定专池。可在API边界截获内存、stream/event和launch等操作，用虚拟handle表示应用所见对象，由每设备用户态daemon映射真实对象并接收轻量描述符；大tensor不穿过控制通道。Prefill/Decode保持逻辑分开，再按各队列积压、近期执行时间和带宽压力调整派发份额。[一项AscendCL分支](https://arxiv.org/pdf/2606.04415v1)采用这种时分/stream控制，不把“更多派发机会”等同硬件空间隔离；stream/event顺序、异步完成、对象寿命与错误回传仍须另验，虚拟handle也不自动证明KV迁移或故障恢复正确。

这条路径把侵入框架的代价换成API覆盖、映射、IPC、排队和profile成本，而不是获得零开销或通用SLO。其有限NPU对照同时改变PD实例布局或进程分离，不能把全部差额唯一归给动态ratio；小模型backlog表中长输入TTFT仍约8秒以上，与正文“全部亚秒”不同，均值吞吐也不证明尾延迟、质量和公平性。应绑定runtime/API版本、虚拟—物理对象、同步与phase识别协议及实际设备/并行布局，联合验完整请求质量和TTFT/TPOT；强隔离、live migration与故障恢复不能由透明代理代签。覆盖不足、映射或完成边界不明、控制振荡或净收益不合时，保直接runtime路径、固定共置/chunked执行或已验独立PD池，不让“无需改应用”免除状态与端到端验收。<!-- source-family:SF-2026-ARXIV-2606-04415 -->

SM 份额之所以不能代表带宽份额，还因为 Decode 为发出足量并行内存请求，可能需要占用不少 SM，即使算术本身很轻。[一种共享 DRAM 的硬件替代分支](https://arxiv.org/html/2610.26131v1#S4)把完整 Decode 计算放在 HBM logic-die 的 PNM，让 GPU 处理 Prefill；两路共享原 DRAM/TSV，由同一 memory controller 决定请求时序，payload 按已排定时序直接转发，不等于绕过仲裁或凭空增加带宽。共享只读参数也约束两阶段采用相同 TP/EP mapping，mutable KV 仍须按阶段单 owner，并在交接时保证 GPU 写入对 PNM 可见；少一次搬运不等于取消 handoff。Prefill 优先可缓解其饥饿，却会短暂阻塞 Decode，batch 失配与较长输出也会改变收益。证据来自 cycle 模拟、综合缩放和指定热模型，另加 PNM 计算、buffer/控制与功热成本，不是同总硅预算的实机胜负；无对应硬件、需要独立 mapping 或净质量/SLO 不合时，原 SM 份额、chunked 共驻和同构两池仍合理。<!-- source-family:SF-2026-ARXIV-2610-26131 -->

多模态切分还须先声明搬运的对象。把encoder留在独立tier、只把其输出embedding交给语言模型，与Prefill完成后搬全层KV是两条不同边；embedding只覆盖编码后的模态序列，而KV还随语言模型层数、KV-head形态及文本与模态总token数增长。因此embedding交接可能改变可用链路和encoder placement，却不能把一条standard-KV比较推广成所有内部cut的最优证明；bytes、dtype、model/encoder revision与消费者身份仍要实测匹配。<!-- source-family:SF-2026-ARXIV-2603-12707 -->

[HeteroServe的受限机制](https://arxiv.org/html/2603.12707v1)支持比较这两类payload，不支持“更小embedding自动消除vision排队”或同预算的普遍吞吐优势。跨tier还要支付encoder queue、权重驻留/复用、transfer与辅助执行；若work stealing接管整条sequence，相应KV、后续语言计算和assist状态不能只按embedding bytes计费。原文延迟/timeout与经济表口径不一致时，不采用性能保证；输入、链路或完整成本不匹配时，保留原Encode–Prefill共驻、独立E/P/D或单池，并按完整TTFT/TPOT与goodput决定拓扑。<!-- source-family:SF-2026-ARXIV-2603-12707 -->

## Power 成为可调资源后，Role Ratio 不再是唯一旋钮

固定 P/D ratio 与统一 power cap 在负载稳定时容易验证。可是在节点总功率受限时，Prefill 的
compute sensitivity 与 Decode 的 memory-bandwidth behavior 可能对降功率呈现不同响应；“每张 GPU
分到相同瓦数”不再等于“两个阶段损失相同”。此时控制器可以先在固定角色间重新分配 power budget，
只有持续违反 TTFT/TPOT 时再改变 GPU role：

```text
observe prefill/decode queues + TTFT/TPOT + device power
-> adjust per-role power caps within node budget
-> wait for cooldown and measure response
-> if imbalance persists, reassign GPU role
-> transfer/restore request state
-> validate SLO and rollback if needed
```

这把 power cap 从静态设施参数提升为 serving control-loop state，也引入 sensing delay、actuation delay、
hysteresis、oscillation 与 role-transition downtime。Controller 必须固定 telemetry window、SLO statistic、
safe min/max power、cooldown、node budget、role epoch 和 rollback；否则短时 queue spike 会触发反复迁移。
Power plane 可以约束节点总预算，但 request/KV ownership 仍由 serving runtime 负责，两者必须以明确接口
协作，不能让设施控制器直接推断请求状态。

这条路线只在 phase 对 power 的响应差异足以覆盖控制和迁移成本时成立。稳定 workload、功率不受限、
模型需跨多 GPU 或 role shift 很慢时，固定 ratio/统一 cap 更简单。单节点、小模型、特定 GPU 与 trace
上的实验不能外推到 rack/facility 协调；跨节点还要处理 power-domain failure、network contention 与
多模型公平性。

### P/D 分离以后，功率旋钮也应按阶段拆开

统一 GPU power profile 在同构 workload 中最容易部署，但 P/D 已把 compute-bound Prefill 与 memory-bound Decode 固定到不同 lane，
继续给两者使用同一 actuator 会丢掉这项结构信息。Prefill 的 SM clock floor 可以直接约束计算时长；Decode 的功耗曲线在带宽饱和点
以上较平，适合用经实测校准的 power cap 让设备自身调频，并把 operating point 放在吞吐/延迟 cliff 之上。

```text
fingerprint(model, quantization, engine, topology)
-> calibrate Prefill clock window and Decode power cliff separately
-> select an SLO-bounded operating mode
-> guard ITL-p99 and prompt latency
-> invalidate calibration when fingerprint changes
```

控制器拥有 calibration artifact、lane actuator 与 SLO guard，不拥有 request/KV state。收益是把未使用的 latency headroom 转成能效，
代价是校准成本、telemetry delay、cliff 漂移和 profile invalidation。公开结果只覆盖单节点 8×B200、两种 Qwen3 MoE、指定 FP8/NVFP4、
Dynamo/SGLang runtime 与 closed-loop concurrency；dense model 的收益显著更小，跨节点 power shifting 也未验证。因此无法校准、模型/引擎变更
或 tail SLO 失守时，应退回 vendor profile 或未限功率基线。

<!-- source-family:SF-2026-ARXIV-2609-11133 -->

## 跨地域与多轮请求：交接边界怎样延续

两池基线为单轮完整Prefill建立了交接点；地域拉长链路、多轮引入增量输入后，需要延续同一份状态与输出权，而不是每次重新假设请求从零开始。

### 跨地域 PD 的 Handoff 需要一个临时 Decode Authority

同机房 PD 可以等 KV transfer 完成后再切换；跨 WAN 时，这个空档可能直接吞掉 TTFT/TPOT 预算。一个受限分支让源端在传输期间继续 relay decode，远端只接收 token delta，并在 KV 与 token frontier 同时对齐后原子接管。这样临时 decode owner、已确认 token、KV revision 与去重规则必须进入 handoff identity，不能让两端都认为自己拥有输出权。<!-- source-family:SF-2026-ARXIV-2609-13161 -->

它用额外 relay compute、重算和一致性状态换取隐藏 WAN 延迟，只在长输入短输出、带宽受限且 handoff 可验证时合理。输出很长、WAN 成本过高或 frontier 无法证明一致时，应回退同机房 PD、保持源端 decode，或重新 Prefill；作者 H100/H200 与 WAN workload 不构成通用收益保证。

### 多轮交互把 Prefill 重新变成可路由的增量任务

初始 prompt 固定进入 Prefill pool、后续 Decode 固定留在 Decode worker，在单轮请求或历史短时拥有清楚的 role boundary；多轮 Agent session 中，Decode worker 已持有历史 KV，而每一轮新增 prompt 又需要少量 Prefill，强制远端 Prefill 会重复搬运 history，全部留本地则可能让 Decode queue 被 Prefill 干扰。session scheduler 可以把每次 initial/incremental Prefill 独立路由：根据预计 TTFT、Decode interference 与 KV transfer cost 选择本地 Decode worker 或远端 Prefill worker；远端路径只有被选中时才 lazy-read 历史 KV，并在有界 lookahead 内重排队列，超过 starvation bound 必须执行。

session binding owner 继续拥有 KV 与 conversation generation，router 只拥有本轮 Prefill placement，destination completion 后才能推进同一 session。动态路由改善多轮复用，却增加离线 profile 漂移、local interference、remote transfer、lookahead fairness 与 worker failure state；短 session、负载稳定或 profile 不可信时，固定 PD 路由仍更易验证。`arXiv:2602.14516v1` 的 exact-v1 只支持 AMPD 披露的本地/远端决策、lazy KV read、bounded queue reordering 和作者配置结果，不证明任意 Agent trace、topology、P:D ratio 或 SLO 下的通用最优性。

<!-- source-family:SF-2026-ARXIV-2602-14516 -->

### 混合状态组不能用一个 Prefix-hit 长度替代恢复合同

纯 full-attention 的 block cache 可以沿 prefix 部分命中，混合模型却可能同时包含长度敏感的 recurrent state。此时按统一命中 token 数选择远端 Prefill，会把“某些层可复用”误当成“整个模型可恢复”。一种受限实现按 state group 管理：full-attention 支持 block 级部分命中，作者采用的 linear/SWA 状态要求 cached length 精确匹配，各组使用对齐 block size 和共享 allocation pool，但恢复资格仍分别验收。跨请求复用的 prefix-cache block 必须填满；一次 P→D handoff 的尾块只承担 transfer 生命周期，在 transfer 完成且满足前述 destination commit 条件后才回收，不能提前丢弃唯一副本。

这把路由输入从总 prompt 长度改为扣除合法 prefix 后的 incremental prefill length，并联同实际 state bytes、cache placement 和可用带宽判断远端 Prefill 是否值得；任何单组 hit 都不是全模型命中。额外代价是 state-group metadata、精确快照、热点再平衡与网络拥塞。`arXiv:2604.15039v1` 的 PrfaaS 使用内部 1T 混合模型、远端 32 H200 / 本地 64 H20 及约 100 Gbps 跨 VPC 路径；吞吐分析由实测 profile 输入稳态模型，不是 bursty workload 的端到端 goodput，也未披露可泛化的 precision 合同。这里的 SWA 管理方式不是所有滑窗实现的普遍定理；状态不兼容、链路不稳或增量短时，本地 PD 与完整重新计算仍是清楚的回退边界。

<!-- source-family:SF-2026-ARXIV-2604-15039 -->

### 单一路径为什么会在高复用 Agent Workload 下失衡

最初的 PD 数据面通常把所有 KV movement 都交给同一条路径：Prefill miss 时从存储读取 prefix，Prefill
完成后再把新 KV 传给 Decode。这个设计在 cache hit 不高、请求 turn 少或网络带宽富余时最简单，identity、
retry 与回收也只有一套状态机。可是在长多轮 Agent workload 中，短增量 prompt 可能反复命中大 prefix；此时
Prefill compute 下降，storage-to-Prefill 的 read traffic 却未同比下降，原本为 P→D handoff 规划的 NIC/PCIe
路径会与 cache restore 争用。

一种条件化演进是保留两条可选择的存储读取路径。普通路径先把 hit KV 读到 Prefill 的 host buffer，再逐层送入 Prefill HBM 计算 miss tokens；另一条路径先由 Decode 的 host buffer 代读 hit KV，仍逐层经 compute network 送回 Prefill HBM 完成 miss 计算，只把新增 miss KV 传回 Decode 与已有 hit 合并。两者都在 Decode buffer 形成完整 prompt KV 后，再 H2D 到 Decode HBM 开始生成；代读并没有让 Decode 绕过 Prefill 直接消费尚不完整的层状态。它改变的是由谁承担 storage restore，而不是 KV 的语义或 Prefill 的计算责任：

```text
request + cache identity + predicted hit / turn shape
→ choose Prefill-side or Decode-side storage read
→ reserve NIC / PCIe / HBM and destination blocks
→ stream layer state with per-layer completion
→ finish miss Prefill and assemble complete prompt KV
→ H2D to Decode, then admit generation
→ reconcile cancellation, miss and fallback
```

Decode 代读可池化闲置的 storage NIC，却新增 host buffer、DRAM/PCIe/compute NIC 流量、双路径公平性与完整 prompt readiness。一个受限实现还让本地 H2D/D2H 经过配对 CNIC 的 RDMA 路径，与 model collectives 一起进入 InfiniBand virtual-lane QoS；这提供统一的 traffic-class 控制入口，不证明任意拓扑都无干扰。较低 hit、较少 turns、共享拥塞或 host memory 不足时，单路读取与重算仍更可验证。[精确路径与评价边界](https://arxiv.org/html/2602.21548v1#S3)仅支持作者 Hopper/3FS/400G compute NIC 的配置；零 tool gap 的评测低估真实交互 working set，部分外部 baseline 的并行/实现也不匹配，不能外推吞吐为不同 `P:D` ratio、topology、SLO 或 cache policy 的普遍收益。<!-- source-family:SF-2026-ARXIV-2602-21548 -->

## Diffusion Serving 的角色切分不是 LLM P/D 的直接复制

把 diffusion 请求放在同构实例同步执行，负载小且 step 数稳定时合理；生产内容管线的异步 stage、不同 model component 和弹性实例使单队列出现阻塞。Serving owner 可把去噪、条件编码与后处理的状态显式化，用异步 pipeline 和 hybrid instance scheduler 分配资源。收益是提高利用率和弹性，代价是跨 stage handoff、队列抖动与质量/版本一致性风险；流量低或拓扑简单时同构部署仍更可靠。exact-v1 只支持论文披露的 diffusion topology、硬件和质量/时延实验，不能外推到任意生成模型或 SLO。<!-- source-family:SF-2026-ARXIV-2605-25550 -->

## 和调度的关系

PD 分离把原本一个调度问题拆成两个调度问题：

- Prefill 调度：哪些 prompt 先处理，如何控制 `TTFT`。
- Decode 调度：哪些请求进入 Decode batch，如何控制 `TPOT` 和 throughput。

中间还多了 handoff 调度：Prefill 完成后，哪个 Decode worker 接手，是否有足够 KV memory，是否要跨节点搬运。

这就是为什么 PD 分离不只是部署拓扑，而是 serving scheduler 的扩展。

## 从机制演进到系统设计

P/D 分离从固定两池演进到网络、KV tier、MoE expert、power 与 accelerator 都参与的条件化切分后，handoff state 必须绑定 request、segment、KV format、precision、pool epoch 与 fabric path。Spectrum/heterogeneous/async 分支分别移动字节、角色与 barrier，但都不能改变已提交 token 语义。

分离可改善阶段利用率，却增加传输、量化、拥塞 externality、pool ratio 与 failure recovery。handoff 成本超过计算收益、共享 fabric 饱和或 state identity 不一致时，应回到 colocated serving、固定角色或重算；P/D/A/F 是共存分支，不是层层取代。

## 本章在知识树中的位置

```text
Prefill
→ Decode
→ KV Cache
→ PD 分离
→ 推理调度
→ 大规模 LLM Serving
```

PD 分离是从单机 runtime 优化走向集群级 serving architecture 的关键一步。

沿 Communication 横线，本章把第 36～40 章面向稳定 rank groups 的 tensor communication 转换为 request-scoped KV state transfer；第 63 章再从平台控制面确保 source、destination 与 network topology 的 placement 可行。这是语义变化与分层依赖，不是 collective library 的版本演进。

## 自检问题

1. Prefill 和 Decode 的资源画像为什么不同？
2. PD 分离为什么可能改善 `TPOT`？
3. KV Cache handoff 会引入哪些新成本？
4. 什么场景下 PD 分离不一定值得？
5. Transfer 下界由哪些变量决定？
6. 为什么长 prompt 同时提高分离收益和迁移成本？
7. `x:y` 为什么必须随 workload 改变？
8. PD 分离为什么必须和调度器一起设计？
9. 继续把 Attention 与 FFN 分池时，新增的 specialization gain 必须覆盖哪些边界成本？
10. 为什么局部 kernel 或 MFU 提升不能替代同预算、best-vs-best 的完整 provisioning 比较？
11. Attention/Expert 分离后，为什么 routing epoch 与 KV checkpoint generation 必须共同提交？

## 小结

PD 分离把一个共享 worker 的 interference 问题改写成两个独立 capacity pools 加一条 state-transfer path。它可以改善 TTFT/TPOT goodput，也可能因 KV movement、排队和 failure handling 得不偿失。

第56章将收束这些选择：scheduler 怎样在 phase、memory、locality、SLO 与成本之间做分层决策。


## Review notes

- `SF-2025-ARXIV-2501-14743` — [Daily 2025-01-29](../../papers/2025/01/29/README.md)，[精确 v1](https://arxiv.org/html/2501.14743v1) §4.3 图 10–11、§5.1–5.2。采用 push/pull 把两端 KV 预留和排队分开；不采用随机权重实验的通用质量、SLO 或性能倍率。未复现。

- `SF-2026-MISTRAL-NIXL-REGISTRATION-LIFECYCLE` — Weekly 2026-W04，作者 01-21 工程调查的 `Identifying the role of UCX’s memory hooks`、`Solving the issue`。采用通信注册缓存失效与 KV 槽位回收分责；保留清理未及时发生的原因未定、特定单区适用条件和宿主观测边界。未复现，不采用配置或吞吐为通用结论；写后复核见周报。

- `SF-2026-ARXIV-2611-22086` — Daily2026-11-19；exact-v1 §III–V标准必要，2+2+2=6，仅迁移边界nestedcodec与idleprefix双支gap深入。保GPU全prefill/重复prefix、quantFlightLLM/RVQ非exact、shaped独立弱链路、四taskSLO与另quality集、估accelerator能耗非全系统；未核代码/复现。root R38证据/R41 PRE通过，actualPOST以后到独核为准。

- `SF-2025-ARXIV-2508-01989` — Maxwell，Daily2025-08-06补Aug05；exact-v1§3.1–3.5/§4.1–4.5，2+2+2=6，仅chunk-role/request-flow gap深入。保8A10080GB/NVLink FP16 Qwen2.5-14B/32B(TP2)、Poisson/90%jointSLO、TPOT非TBT及迁移/搜索/重配费；空feasible实际随机派发，不采任意SLO最优/硬deadline。未核代码/复现，PRE/SAVE/POST以本日实际记录为准。

- `SF-2025-ARXIV-2511-04791` — Daily2025-11-11补Nov10；[DuetServe exact-v1](https://arxiv.org/html/2511.04791v1)§2–5/Alg1必要，2+2+2=6，条件mixed/spatial与k步预排具体差额深入。保共享HBM/预测非硬SLO、EOS取消未披露、Alg1边界、平均指标/TP2对1P1D拓扑和全部费用；未核图像素/代码/复现。完整PRE及真实SAVE/fullselfread/same solePOST仅本日canonical，不预日级。

- SF-2026-ARXIV-2610-41160 — Nov03 author，Daily2026-11-03/BJTNov2；exact-v1必要Source R22–24有效，R45 actualowner核具体gap、root七原双锚lease后仅两段与本人note真实SAVE；保canonical采用限定/直接反侧与全费，不采无损/全局最优/生产SLO。作者SAVE后完整自读新增与双侧，待sole-reader唯一actualPOST，不预完成或重复PRE。

- `SF-2026-ARXIV-2610-37810` — Daily2026-10-31，exact-v1 §4/6.1–6.4/7/8.1–8.5，2+2+2=6，operator分相位并行具体gap深入。保共享linear/异构attention、KV真实transition与alias区别、singleXP/no globalrouting、precision ND/逐token SLO及decode-heavy仅1.1反侧，不采普遍倍速，未核code/复现。root首次必要通过并授AInfer-PD后两段/本注，实际SAVE/完整直接两侧自读后POST据本日REVIEW后到记录，不预签。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2509-17357` — Socrates，Daily2025-09-24补Sep23；exact-v1 S3–6/A1/A2有限必要R121首备→作者109唯一actual采用→R126角色闭合，原2+2+2=6。只同请求prefix全层KV/强端suffixchunk及Decode消费分工；保512候选局部时间balance非强最优、np变量/Alg映射与HL/LH文字未闭不补完整recipe、强端最终全KV容量、throughput/latency不同arrival协议、DP更高与长输出反侧及全双端/网络/队列费。不采层PP、GPU利用率ratios、任意工作点SLO或净成本普效；未核图像素/代码或复现。作者134原三项/Helmholtz R154整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R185唯一actualPOST已实际通过，I24生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-16857` — Socrates，Daily2025-09-24补Sep23；exact-v1 S2–7/A1有限必要R114首备→作者104唯一actual采用→R119角色闭合，原2+2+2=6。只远端prefix接收/Deflate/Arm反量化/P2P及GPUscatter的资源与completion分责；保先前量化有损、NIC共享DDR争用、专用core/polling/额外1GiB与最后token仍算、loopback/RAM/100%hit受限和短输出高带宽反退，不采跨租户hash安全/完整生产PD/零干扰、TPOT免排队或网络59%宣传。部分命中/多GPU/PD仍未来，不投已实现；未核图像素/源码/硬件复现。作者128原三项/Helmholtz R148整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R184唯一actualPOST已实际通过，I23生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2610-29873` — Daily2026-10-23，Oct22公开；SOURCE_SYSTEM2.md V5必要exact-v1/actual owner及逐字PRE经独立oct23_live_org通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_org已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-26131` — Daily2026-10-21；exact-v1 §3–6，2+2+2=6，Source B8。保共享原DRAM/MC时序、相同TP/EP、mutable单owner/可见性及饥饿反侧；cycle/DRAMSim3、28→7nm/HotSpot非实硅，同GPU/HBM不等同总compute/面积/功率。未采用吞吐/能耗/温度或生产SLO保证，未核实现/复现；唯一reader必要Source/当前owner/完整稿PRE通过，reader R40实际新增、完整两侧及本人注写后通过，不授日级。

- `SF-2026-ARXIV-2605-03884` — [exact-v1 PDF](https://arxiv.org/pdf/2605.03884v1) §4.2/6–7；2+2+2=6。Q4 CacheCard注入恢复FP16、uniform时延n=2/runtime不同，topology优于local未证；多Agent原型仅原理复用，不是生产PD或原生Q4驻留证据；未核实现或复现。

- `SF-2026-ARXIV-2610-22172` — Daily2026-10-17窗10-16；[EdgeFlow v1](https://arxiv.org/html/2610.22172v1) §III-A/B、IV前部及V-A/B必要，2+2+2=6。root Source经ORG_B S42独核；仅采layer混合ACT重构/directKV，不采Eq5/9物理精确与未核2-approx，保状态身份、startup/drain和全部费用；实际非作者写后复核通过（ORG_B S47），未复现。

- `SF-2026-ARXIV-2603-12707` — Daily `2026-03-17`补03/16；[HeteroServe exact-v1](https://arxiv.org/html/2603.12707v1) §4/Alg1/§5.3.4–5/§6/Table8/§6.5必要反侧。2+2+2=6，embedding与全层KV切点的payload/whole-sequence assist差额深入；不授所有cut最优、vision零排队、冲突timeout/经济表或同预算普遍速度。root必要Source有效复用，review_mar17_18 actual Ch55邻接与两段PRE通过，root授两段/本人注窄锁。作者fresh确认DUET段/注保留，实际写并顺读完整局部；review_mar17_18非writer实际65–99完整邻接、新76/78及本人568/DUET邻注回对原证，POST局部通过，非DAY。未核artifact/复现。

- `SF-2026-ARXIV-2603-15530` — Daily `2026-03-18` 补 `03-17`；[DUET exact-v1](https://arxiv.org/html/2603.15530v1) §3.2–3.3/4.1–4.5，2+2+2=6，阶段专用compute dataflow的差额深入：Prefill systolic/局部SSM state与Decode vector/HBM分工，不复制模型SSM推导。RTL/synthesis和周期仿真，不是物理芯片或实测B200；每chiplet192arrays×16、96vectors×8、峰值/内存资源不等。4.4假设两池吞吐匹配而不模拟multi-request scheduler，完整handoff/资源/费用与同构/共驻回退近文，不授生产SLO。review_mar17_18必要Source/actual Ch55/邻接与逐字一段PRE通过，root授本段及本注窄锁；作者写后顺读完整局部，review_mar17_18 非 writer 实际顺读15–37完整邻接、新22及559–570本人注并回对原证，POST局部通过，不授DAY。未核artifact或复现。

- `SF-2026-ARXIV-2603-02599` — [SUN exact-v1](https://arxiv.org/html/2603.02599v1)，Daily `2026-03-05`；必要 §3.1–3.3、§4/Tables1–2、Appendix A.1–A.2。仅采用冻结共享 Decoder 下训练任务 Prefiller 的兼容与多任务复用边界；DGX-A100/vLLM、固定长度/到达分布的作者吞吐按 Decode GPU 归一化，不等整体 GPU 预算、生产 SLO 或跨模型家族保证。摘要与正文交互退化口径不同，不采用统一百分比；未复现或审读 artifact。root已实际对读必要源、新增正文与邻接，非作者 POST 通过。

- `SF-2026-ZAI-SCALING-PAIN` — [智谱官方《Scaling Pain》](https://www.zhipuai.cn/zh/research/159)，2026-04-29 16:00 北京时间；§BugFix#1 的 Decode Abort 未传播、旧 Prefill/RDMA 写覆盖已复用 KV 槽位、Prefill safe-to-release ACK。只采 Ch55 反向回收时序；§BugFix#2 的 Indexer read-before-ready 属 Ch54 已有 tier readiness 的受限实例，LayerSplit 的 CP rank 按层驻留/广播另由Ch54承载并已非作者root实际写后通过，同一来源家族不拆计数。不采用作者异常率为跨引擎保证；root 已对照官方正文与 Ch55 相邻交接完成非作者实际写后复核，未复现实验。

- `SF-2026-ARXIV-2604-15039` — [PrfaaS v1](https://arxiv.org/html/2604.15039v1)，Daily `2026-04-17`。采用 §3.2–3.4 的 hybrid state-group 恢复、完整 prefix / transfer-tail 生命周期和 incremental-length 路由；§4.1–4.2 限于 measured-profile-fed 稳态模型与作者硬件/链路。前置必要原文/owner 独立 PASS 复用 `V3_ORDINARY_TEN_TWO_INDEPENDENT_AUDIT.md` §9；root已重开必要v1/实际正文及两侧交接写后独立PASS，真实整合；Ch55锁释放。

- `SF-2026-ARXIV-2602-14516`（Status: Experimental）：exact-v1 支持 AMPD 的 session-bound KV ownership、per-turn local/remote Prefill routing、lazy history-KV read 与 bounded-lookahead queue reordering；证据限于作者 workload/profile/拓扑，不证明跨系统最优路由或生产 failure/fairness。https://arxiv.org/html/2602.14516v1

- `SF-2026-ARXIV-2606-22541` — primary `arXiv:2606.22541v1`；Method=`arXiv:2606.22541v1 §3 ASAP Design`；Evaluation=`arXiv:2606.22541v1 §5 Evaluation`；Non-proof=`arXiv:2606.22541v1 §6 Discussion and Conclusion`；Artifact=`Not Disclosed — exact-v1 manuscript describes the PyTorch 2.1/CANN 8.3 implementation but this review did not use a stable public artifact locator`。

- Selective KV Transfer（arXiv:2607.28150v1；Status: Experimental）：https://arxiv.org/html/2607.28150v1
  - 证据边界：exact-v1 支持 profile-guided proactive exact-KV transfer、decode-demand repair 与 bounded prefetch 的作者实现；不证明 importance 在 workload drift 下稳定，也不证明 metadata、remote-fetch tail 与 wasted transfer 在任意 PD topology 中均优于 full transfer。

本轮 Review 将 PD 分离的目标收敛为 TTFT/TPOT SLO 下的 goodput，并补充 KV transfer bytes、队列匹配、cache ownership 与失败语义。Prefill/Decode 的常见资源画像是设计动机，不是证明分离必然更优的充分条件。

Primary-source 校验入口：

- DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving: https://arxiv.org/abs/2401.09670
- Splitwise: https://arxiv.org/abs/2311.18677
- Mooncake: https://arxiv.org/abs/2407.00079
- AFlex（Status: Experimental）: https://arxiv.org/abs/2608.01891
- HeteroPanacea（Status: Experimental）: https://arxiv.org/abs/2608.03741
- AFD-Ledger（Status: Experimental）: https://arxiv.org/abs/2608.04502
- "Power Aware Dynamic Reallocation For Inference" / RAPID（Status: Experimental）:
  https://arxiv.org/abs/2601.12241
- Tarragon（Status: Experimental；role-specific MoE serving failure recovery）:
  https://arxiv.org/abs/2601.01310
- DualPath（Status: Experimental；exact-v1 §3.2/§5/§6）：https://arxiv.org/html/2602.21548v1 。Decode host buffer 代读后仍逐层回 Prefill 计算 miss，完整 prompt 合成/H2D 后才 Decode；CNIC QoS 增流量，外部并行配置不匹配及零 tool gap 工作集反侧不授通用吞吐。未核实现或复现。<!-- source-family:SF-2026-ARXIV-2602-21548 --> 非原 packet 作者必要原证/actual owner PRE 与窄写完成；root 已实际顺读正文、完整邻接与自身末注，POST 通过。
- Mix-Quant（phase-aware precision 与 compatible KV handoff；Status: Experimental）:
  https://arxiv.org/abs/2605.20315
- 3DLS（KV transfer / TP collective 物理 traffic-class isolation；Status: Experimental）:
  https://arxiv.org/abs/2607.01617
- Lynx（progressive verified KV handoff；Status: Experimental）:
  https://arxiv.org/abs/2607.01831
- Kairos（SLO-bounded Prefill deflection；Status: Experimental）:
  https://arxiv.org/abs/2607.02043

后续定稿需结合目标版本的 vLLM / SGLang / Dynamo 等系统，区分论文设计、实验性能力与生产支持，不从某一实现反推 PD 分离的通用定义。

### Daily Books delta trace（2026-06—08）

- `2026-05-05 / SF-2026-ARXIV-2605-01708` — exact-v1 `arXiv:2605.01708v1`；正文只吸收 bit-exact codec 与完整 handoff critical-path 结算，未外推压缩率为服务 goodput。

<!-- daily-books-trace:SF-2026-ARXIV-2606-08635:start -->
- `SF-2026-ARXIV-2606-08635` — Daily `2026-06-08`；primary `arXiv:2606.08635v1`；Books review `books-review:SF-2026-ARXIV-2606-08635`。

  **已吸收的语义增量：** SpectrumKV 将 PD 之间的 KV 传输从 token keep/drop 二元决策改为 per-token mixed precision，使网络字节、量化误差与重算成为同一控制面。
<!-- daily-books-trace:SF-2026-ARXIV-2606-08635:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-10493:start -->
- `SF-2026-ARXIV-2606-10493` — Daily `2026-06-10`；primary `arXiv:2606.10493v1`；Books review `books-review:SF-2026-ARXIV-2606-10493`。

  **已吸收的语义增量：** 在 Decode 章节补一段本地 MoE 的 CPU–GPU ownership：stream-loaded prefill、node-local PD separation 与 dual-batch overlap；保留 5090/AVX-512 边界及 30s/20 tok/s 只是论文 reference goals。
<!-- daily-books-trace:SF-2026-ARXIV-2606-10493:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-13708:start -->
- `SF-2026-ARXIV-2606-13708` — Daily `2026-06-11`；primary `arXiv:2606.13708v1`；Books review `books-review:SF-2026-ARXIV-2606-13708`。

  **已吸收的语义增量：** Remote-memory indirection 可用 memory-side NIC 上预注册、静态可验证的 compact ISA 执行，把依赖链从多 RTT 收敛为一次 request。
<!-- daily-books-trace:SF-2026-ARXIV-2606-13708:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17081:start -->
- `SF-2026-ARXIV-2606-17081` — Daily `2026-06-12`；primary `arXiv:2606.17081v1`；Books review `books-review:SF-2026-ARXIV-2606-17081`。

  **已吸收的语义增量：** PD disaggregation controller应联合感知P/D pool、hierarchical KV cache与routing congestion的externality，并在saturation knee后切换cache affinity/load balance
<!-- daily-books-trace:SF-2026-ARXIV-2606-17081:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17104:start -->
- `SF-2026-ARXIV-2606-17104` — Daily `2026-06-15`；primary `arXiv:2606.17104v1`；Books review `books-review:SF-2026-ARXIV-2606-17104`。

  **已吸收的语义增量：** accelerator evaluation必须拆开Prefill TTFT与Decode TPOT/throughput，并把batch/network条件带入heterogeneous PD placement决策
<!-- daily-books-trace:SF-2026-ARXIV-2606-17104:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16264:start -->
- `SF-2026-ARXIV-2606-16264` — Daily `2026-06-16`；primary `arXiv:2606.16264v1`；Books review `books-review:SF-2026-ARXIV-2606-16264`。

  **已吸收的语义增量：** disaggregated serving 的 multiplexing 应联合 admission、prefill/decode placement 与 per-request SLO slack，避免局部利用率吞噬 tail budget
<!-- daily-books-trace:SF-2026-ARXIV-2606-16264:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-01617:start -->
- `SF-2026-ARXIV-2607-01617` — Daily `2026-07-03`；primary `arXiv:2607.01617v1`；Books review `books-review:SF-2026-ARXIV-2607-01617`。

  **已吸收的语义增量：** 新增证据边界：When PD KV transfer and decode collectives share a fabric, software scheduling cannot eliminate head-of-line interference. Mapping the two traffic classes to physically distinct link domains can protect the handoff critical path, but it spends packaging area, thermal/yield budget and topology flexibility; it remains an architecture-specific branch rather than a default PD requirement. 该 delta 已进入 `books/part-05-inference-system/55-pd-disaggregation.md#L97`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-01617:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-01831:start -->
- `SF-2026-ARXIV-2607-01831` — Daily `2026-07-03`；primary `arXiv:2607.01831v1`；Books review `books-review:SF-2026-ARXIV-2607-01831`。

  **已吸收的语义增量：** 新增证据边界：A PD handoff need not wait for the last exact KV byte before doing any work. A progressive protocol can transmit an approximate low-bit view first, execute speculatively, then verify and correct against later refinements. It converts transfer latency into provisional computation, but requires generation identity, verification authority, rollback/correction and an exact commit frontier. 该 delta 已进入 `books/part-05-inference-system/55-pd-disaggregation.md#L112`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-01831:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-02043:start -->
- `SF-2026-ARXIV-2607-02043` — Daily `2026-07-03`；primary `arXiv:2607.02043v1`；Books review `books-review:SF-2026-ARXIV-2607-02043`。

  **已吸收的语义增量：** 新增证据边界：Static PD role boundaries can waste decode headroom while prefill queues violate TTFT. A controller may deflect chunked prefill onto decode workers only when a calibrated per-step model proves remaining TBT slack, with safety margin and fallback. This improves temporary capacity matching but couples estimation error, stale state and fairness to both SLOs. 该 delta 已进入 `books/part-05-inference-system/55-pd-disaggregation.md#L250`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-02043:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-28150:start -->
- `SF-2026-ARXIV-2607-28150` — Daily `2026-07-31`；primary `arXiv:2607.28150v1`；Books review `books-review:SF-2026-ARXIV-2607-28150`。

  **已吸收的语义增量：** 新增证据边界：Profiled proactive transfer, decode demand fetch and speculative prefetch cooperate; low load falls back to full transfer. 该 delta 已进入 `books/part-05-inference-system/55-pd-disaggregation.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-28150:end -->

- `SF-2026-ARXIV-2601-22002` — Daily `2026-01-31`；[Rate-Distortion Optimization exact-v1](https://arxiv.org/html/2601.22002v1) §3.1、§4.1–4.4、B.4/C。2+2+2=6，split activation 的 joint body/codec task-distortion 与 append-only hyperprior 接口差额深入；不同 λ 重新训练、CPU codec/Zstandard 反侧和假设带宽交点近正文，不授冻结 checkpoint 无损、37.77Mbps 线上或更深 entropy 必然更好。A40/bf16 训练与 RTX2080Ti/i9 单核 codec 测量分账；未核实现/复现。root 必要源及实际 Ch55 owner PRE 通过，实际 Ch54/55/56 handoff 已读；两段正文、前后及本末注经 root 非作者实际 POST 通过，窄锁释放，不授日级 Gate。

- `SF-2026-ARXIV-2602-12029` — Daily `2026-02-14`；[exact-v1](https://arxiv.org/html/2602.12029v1) §3.1–3.3、§4.1–4.3/Table1–2。只采用冻结共享 Prefiller/任务 Decoder 的反向分工、新生成 token 回放与 KV producer 身份；同架构、额外训练及负载/质量反侧保留，不授无损或任意模型 KV 共用。 root 必要源/具体 owner PRE 通过并授单文件两段窄锁；实际两段正文、前后邻接与本末注经 root 非作者 POST 通过，窄锁释放；已落实。未运行代码或复现实验，非日级 Gate。

- `SF-2025-ARXIV-2507-06608` — Godel，Daily2025-07-11补Jul10；[v1必要原域](https://arxiv.org/html/2507.06608v1)§3–6/Alg1–2/8，2+2+2=6。仅PD独立队列/单GPU SM份额/共享HBM与端到端取舍，保成本模型/异步重配/可行出口及SPF长尾限制，不采headline/同预算或SLO/输出等价保证；current v5只核完整AB/history且不回填v1优先权。未看图像/核代码/复现，runtime状态绑定与回退为项目推导；Newton9/11实际Source/逐字收紧PRE通过，按root协调保存profile/KV调SM而age修正排序稿，Newton§19已实际完整新增/两侧/本人注非writer POST通过，指定单段已生效释放；不授整日DAY。

- `SF-2026-ARXIV-2606-04415` — supp_20260605_author，Daily2026-06-05补Jun04；[FlexNPU exact-v1](https://arxiv.org/pdf/2606.04415v1) §3.1–3.5/4.1–4.4/T1–4必要、p9完整像素，正式2+2+2=6。仅AscendCL虚拟对象/shared-memory描述符→daemon的无空间分区phase temporal dispatch接口；保selected API/phase识别/控制周期与同步完成error语义未闭、布局和两进程混杂、T4长输入8秒以上非全部亚秒、两run无CI不签噪声内、全费/原路径与静态共置或独立PD退路。live migration/恢复及强隔离不由代理代签；未核全部图曲线/代码/复现或服务SLO。reader R105–106首次必要/6分/actual Ch55小gap与原两段PRE逐字通过无修句；root本轮fresh完整双锚新窄授后A107按原稿真实SAVE于Bullet完整段和独立marker后/PNM完整段前，reader R107唯一非writer actualPOST已通过，整合生效/指定窄位释放，新增I22＋旧Kimi1合23；本注仅行政同步，不授DAY。

- `SF-2025-ARXIV-2510-08544` — Aquinas，Daily2025-10-11补Oct10；Godel R98 exact-v1官方PDF p3–14 §3–7/T2–8/A/B1–3首次必要完整消费，4277243B原件；HTML404不冒论文。2+2+2=6，仅设计时保跨相位余量/部署后逻辑改派以减资源搁浅差额深入；保全模拟/成本排除项、TDP非实测能耗、长度/batch/改派rate与TDP反侧及全部费，不采已实现迁移/实测芯片/统一省费或SLO。未核全像素/模拟器源码/RTL/硬件运行复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2026-ARXIV-2610-34731` — Daily2026-10-28补Oct27；[MCF/MARS exact-v1](https://arxiv.org/html/2610.34731v1)§3.1/4/5接口/6.1–6.6必要，2+2+2=6，仅固定canonical owner永存、临时prefill replica标draining/阻止新调度/等待在途依赖后回收到owner-only的布局生命周期；不是跨P/D pool已交接。式9 sum内r(c)与generation-block r(i)含混，平均容量不防placement skew/通信buffer；r(C)=1不独立证明旧copy全退役，max1也不救owner-only不fit，不采用hard admission或完整精确最优recipe。Bstar最小覆盖通信不等总体最快，γ/α/路由/引用完成参数未完整披露。FPGA Qwen2.5-1.5B weights/KV INT4未给accuracy/bitwise质量，6.2≤8K为同computeinterface数据流baseline，6.3/6.5 logical8/16nodes物理映射未说明，既不称实测16physical也不造模拟；6.6仅明确4 KR260实集群17.3tok/s，4.52W/rank与表.81tok/J口径未闭不采能效倍率。shortprompt可反退，16node总traffic5.12GiB>ring4.40，criticalpath减少非总bytes减少；人口/重复/seed/batch/计时/全费用ND不授生产SLO。唯一v1Mon26 02:30:02UTC/无Comments早正文信号，精确DOI findable/title/arxiv.content registered27 04:33:02Z联合公告界BJT27，不补全球first。SoleR89首次必要/date通过，root精确授MixQuant末段后/dualparam首段前两段及本人注；author实际SAVE后完整新增/两肩/note自读，待sole一次actualPOST，未预I。

- `SF-2025-ARXIV-2512-08731` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/官方A100datasheet纠错/soleR73复用；仅prefill-decode/stack-SA/event/thermal联合gap深入。保simulation/长输入反侧/最大power非J与全费，不授chip/SLO；未核实现/制造/复现。

- `SF-2025-ARXIV-2512-13525` — Daily2025-12-17补Dec16，2+2+2=6；§55/R80/§185/R304 exact-v1§3.1–3.4/E1–2/Alg1–2/4/5.1–5.4/6–7标准必要域复用，仅Attention/expert两池容量、gate位置/小消息两阶段通信与distinctexpert/metadata消费交接gap深入。保更多bytes换消息、确定顺序/epoch与重配未闭、ri>N最小不可行/Alg2标识槽计数、低batch多A反慢/无冗余或全expert激活余量弱、perGPU不同预算/两天trace模拟非实测及全费；不补完整allocator/动态组安全/异构TPPD已测或v4倍率，未核曲线像素/代码/硬件复现，PRE/SAVE/fullselfread/solePOST依实际。
