# 第51章 结构化生成 Runtime：以 SGLang 为例

**Knowledge Tree:** Part V Inference System：为什么推理是 AI Infra 的核心战场
**Stable Knowledge Node ID:** `INFER-SGLANG`
**Legacy Chapter:** Ch47
**Status:** 本版定稿

**Roadmap Intent:** 让 program structure、prefix reuse、structured output 与 scheduling 进入同一执行系统。

## 本章要回答的问题

如果 vLLM 已经能高效 serving，为什么还需要 SGLang？SGLang 解决的是普通单轮 completion 的问题，还是复杂 LLM 程序的执行问题？RadixAttention 为什么适合 agent / workflow 场景？

本章的核心判断是：**SGLang 将 language-model program 的结构暴露给 runtime，使 prefix reuse、structured generation 与并行分支不再只是应用层偶然模式，而能成为 KV management 和 scheduling 的输入。**

这些程序经常共享长 prefix。如果每个分支、每一轮都重新 Prefill，系统会浪费大量计算。

第50章从单个请求的状态循环理解引擎；本章再问，请求之间已知的共同结构能否减少重复执行？这是 SGLang 论文的历史切入点，不是项目能力的完整边界。本章2026-07核验的官方资料已将它定位为通用高性能 Serving framework，覆盖 continuous batching、paged attention、speculative decoding、PD disaggregation 和多种并行能力。下面保留 RadixAttention 与 structured programs 作为理解线索，不把 SGLang 限定成“只服务 Agent 的 runtime”，也不把后述研究分支默认归入其产品实现。

## 为什么适合 Agent

Agent / Workflow 场景天然有大量结构化上下文：

- system prompt 固定。
- tool schema 固定。
- few-shot examples 固定。
- RAG 检索结果可能部分共享。
- 多轮对话会保留历史上下文。
- planning / reflection 可能产生多个分支。

这些都让 prefix reuse 有价值。

SGLang 不只是 runtime，还提供面向 structured language model programs 的表达方式。前端让开发者描述生成、并行、控制流、结构化输出；后端 runtime 则尝试把这些程序高效执行。

但 Part V 只负责这些结构怎样影响 inference execution。Tool selection、planning、memory semantics 和 Agent correctness 仍属于 Part VII，不能因为 runtime 支持相关 primitives 就提前写成 Agent 平台。

## 从共享 prefix 开始

假设一个 agent workflow 有共同 system prompt、工具说明、用户上下文，然后分出多个候选计划。每个候选计划前面的大部分 prompt 都相同，只有后续分支不同。

朴素做法是每个请求都完整 Prefill：

```text
shared prefix + branch A
shared prefix + branch B
shared prefix + branch C
```

这会重复计算 shared prefix 的 KV Cache。

更自然的做法是把 shared prefix 的 KV Cache 复用起来，只为分支部分补充新的 K/V。这就是 RadixAttention 想解决的问题。

## RadixAttention 的直觉

RadixAttention 可以理解为用 prefix tree 组织请求之间的共享前缀。不同请求的 token 序列如果前面相同，就可以复用已有 KV Cache；只有分叉之后的部分需要新增计算和缓存。

这里的相同必须落实到经过 tokenizer 和模型配置处理后的 token prefix，而不是字符串“看起来相同”。Cache key、adapter、模型版本、position 与租户安全域都可能影响是否允许复用。错误复用不是性能下降，而是正确性或数据隔离问题。

这和 PagedAttention 的关注点不同：

```text
PagedAttention: 解决 KV Cache 怎么存、怎么分页、怎么减少碎片
RadixAttention: 解决多个请求之间哪些 KV Cache 可以复用
```

一个偏 memory allocation，一个偏 prefix-aware compute reuse。实际系统里二者都可能重要。

## Prefix Tree 怎样节省 Work

设请求 A、B 的 token sequences 分别为：

```text
A = prefix length 1000 + branch A length 50
B = same prefix 1000 + branch B length 80
```

完全独立 Prefill 需要处理 `1050+1080=2130` 个 token positions。若 1000-token prefix 已缓存且身份兼容，第二个请求只需补充分叉后的 80 positions；可跳过的 work 取决于实际 cache hit，而不是树中是否存在相似字符串。

若 A 首次建出公共前缀、B 在它还有效时到达，这两次合计推进 `1050+80=1130` 个新位置，比两次独立执行少 `1000`。若 B 换了会改变这段 K/V 的 adapter 或父节点的可读页已经归还，这 `1000` 又变成待计算工作，树里留下的旧索引不改变结果。即使命中，两条分支也可以选不同输出语法；共享的是模型前缀状态，不是 parser 的当前状态或外部任务权限。

Radix tree 以 token sequence 的最长公共前缀组织 cache entries。插入、lookup、split、evict 都必须同步更新引用与 KV ownership；tree metadata 命中但 physical blocks 已被回收，不能被算作有效 hit。

2130只是输入位置的计数，不是 Attention FLOPs 或延迟的等比例估计：分支仍要读共享前缀的 K/V，也仍需执行自身的层计算。树的作用是找到可复用的状态边界；第47章的页表负责这些状态实际存在哪里，两种索引不能互相替代。例如两条路径共享 Token `[a,b,c]`，随后分别是`d`和`e`，分叉后的可写页必须独立，或由copy-on-write保护；不能因为它们有同一父节点，就让一个分支覆盖另一个分支的未来。

同一个例子也能说明 radix 的“压缩”是什么：最初可以用一条标记为 `[a,b,c,d]` 的边代表整段历史；插入 `[a,b,c,e]` 时，匹配停在边内，把它拆成公共边 `[a,b,c]` 和后继 `[d]`、`[e]`。拆边改变索引边界，相应 KV 区间仍指向已计算状态，不是重新计算公共部分；只有新增分支的未命中位置需要执行模型。

[SGLang 论文 v2 §3](https://arxiv.org/html/2312.07104v2#S3)的历史设计让活跃请求用引用计数保护节点，只从未被使用的叶子开始按 LRU 驱逐，先保住可能继续共享的祖先；请求结束后缓存不必立即丢弃，但会与新请求争用同一容量。调度又优先处理匹配 prefix 较长的等待请求，减少反复切换导致的 cache thrashing。这样树、驱逐和请求顺序才形成闭环；代价是长命中请求可能持续插队，不能把离线命中率结论当在线公平性或 deadline 保证。

仅匹配已有树，还有一个冷启动空档：几个分支都在排队，但公共前缀还没计算。[SGLang 首稿的解释器](https://arxiv.org/html/2312.07104v1#S6.SS4.SSS1)能从显式 `fork` 看出这个依赖，先提交公共前缀的前向，再发送可复用的分支。该版后端没有给整个等待队列建立共享前缀索引；程序结构因此补的是**何时准备状态**，兼容身份和物理 KV 仍由后端核对。若共享前缀已经热、分支很少，或提前执行会挤占别的请求，提示未必有净收益，直接发送分支仍合理。这是历史设计的分工，不是所有 SGLang 版本或 API 的调度保证。<!-- source-family:SF-2023-ARXIV-2312-07104 -->

先把相同 token 前缀和独立消费者分清，再去看[结构化生成状态](#structured-generation-也是-runtime-state)，到[责任边界](#更强编排带来的责任边界)和[小结](#小结)接多 worker。若缓存不是普通 KV，或想复用的不是严格相同前缀，则进入下文的状态类型与依赖分支，重新核能否实际恢复。

## Cache Tree 统一的是 Identity，不是所有状态的物理语义

标准 Attention 的 prefix state 主要是逐层 K/V blocks；sliding-window attention、linear
attention、Mamba/SSM 或 hybrid model 还可能带 window、recurrent/compressed state、
额外 buffer 与不同 replay boundary。把它们都挂到同一 radix index，可以统一 prefix
identity、reference count 和 eviction policy，却不能假设 physical state layout 或命中后的
恢复动作相同。

```text
shared token-prefix identity
-> model-state-specific cache payload
-> state-specific restore / replay
-> generation and validity check
-> Decode becomes visible
```

SGLang v0.5.16 将 unified radix tree 扩展为多类模型的默认路径，同时包含 recurrent state
reset、KDA prefix cache、PD retraction 与 CUDA graph replay 的修复。这个 release 只证明
对应版本实现发生了变化；长期结论是：**统一索引层越通用，state adapter 的 ownership、
reset、generation 与 rollback contract 越要显式。**Metadata 命中但额外状态 stale，和
KV block 已被回收一样，属于 correctness failure 而不是一次普通 cache miss。

清空缓存前要确认哪些请求仍可能持有旧树节点。串行路径用等待队列和当前运行批次判断空闲；运行时启用流水、重叠或 Prefill/Decode 分离后，上一批、当前批、待消费的重叠结果和各段微批也可能延长旧节点的寿命。[SGLang 0.5.4.post2 的清理门](https://github.com/sgl-project/sglang/pull/12107)将这些状态纳入检查，并按角色检查 Prefill 的引导及在途队列、Decode 的预分配和传输队列。释放引用时沿节点回溯，根节点身份的断言用于报出旧树混用。该检查仅覆盖调度器已知状态，额外后端的完成事件和迟到回调仍须核实。无法确认旧引用均已退出时，应延后清理并等待有明确完成边界的停机。<!-- source-family:SF-2025-SGLANG-0-5-4-POST2 -->

训练与 rollout 交替使用同一块 GPU 时，恢复显存占用不等于恢复在途请求。[SGLang 0.4.1.post6 的固定实现](https://github.com/sgl-project/sglang/blob/b3e99dfb2292ee9de83ca1a29800dff900da19af/python/sglang/srt/managers/scheduler.py#L1556-L1568)在 release 时保存模型的 `named_buffers`、暂停受管理的显存，再尝试清理缓存；该调用路径不检查 `flush_cache()` 的返回值，不能把 release 返回当作已排空或已清理。Resume 恢复受管理的显存占用并写回缓冲区值；[同版测试](https://github.com/sgl-project/sglang/blob/b3e99dfb2292ee9de83ca1a29800dff900da19af/test/srt/test_release_memory_occupation.py#L62-L80)还显式重载同一模型的参数后才重新生成，不证明旧 KV 或在途请求可续跑。应用侧应先停接并确认在途消费结束，再分别验收显存占用、模型状态和新请求生成；不能确认时保留独立资源或显式重建引擎。

批处理聚合多个请求时，缓存键必须和被缓存值的生产范围一致。分块 Prefill 逐请求切出媒体项，再为该切片计算 embedding。如果用整批媒体项摘要查找和写入，每次循环会用同一个键对应不同请求的结果。[SGLang 0.5.5.post1 的修正](https://github.com/sgl-project/sglang/pull/12984)改用本请求切片中按顺序排列的媒体项 hash，再组合并查找。该处差分确认了请求范围和顺序。如果系统要跨模型、预处理配置或表示版本共用这一缓存，还应把决定 embedding 的条件纳入兼容性检查。无法确认缓存值与计算输入一致时，按当前请求重算。<!-- source-family:SF-2025-SGLANG-0-5-5-POST -->

### 持久布局与恢复粒度

当radix对应的KV工作集继续落到磁盘，prefix身份还要映射到可批读的持久布局，而不是每个对象各占一个文件。一个[受限LSM后端分支](https://arxiv.org/html/2511.16138v1#S3)让有prefix顺序的索引只保存file-id/offset，把不可变tensor追加到独立日志，再以probe和batch put/get接回原radix runtime。Index compaction不重写大tensor，却不等整个系统零写放大：后台tensor-file merge仍需搬数据、更新映射；先写payload再写metadata的顺序，也不自动证明全部crash、并发读取和旧文件回收正确。

读写比例变化时，controller可按近期操作统计提出size ratio/runs调整，随自然flush/compaction逐步生效，避免每次重建整树；它优化的是存储访问成本proxy，不接管model/token/position的合法复用身份。原权重记号、模型配置与运行条件未齐处不补完整recipe；合成hit阶段、warmup和有限平均TTFT只支持该布局/控制取舍，不能把file数瓶颈、命中提升或更大可存容量授生产SLO。序列化/codec、索引、tensor写读/merge、参数转移和全部重算都计费；映射、身份或净I/O支持不稳时，保原file backend/内存KV、完整重算与保守容量，先验收restore完成再让decode可见。<!-- source-family:SF-2025-ARXIV-2511-16138 -->

持久层预取还要处理排队请求先行取消。Scheduler 可以停止交付请求，预取登记仍需由缓存管理器负责，直到知道操作是否取得 host 槽位索引、能否完成或终止 IO。[SGLang v0.5.2rc1 的取消路径](https://github.com/sgl-project/sglang/pull/9874)将这些动作接起来，却会在检查槽位前移除登记。[v0.5.2rc2 的修订](https://github.com/sgl-project/sglang/pull/9927)先读取登记再检查索引。已开始的取消路径终止预取，等待适用的 TP 组，释放 host 节点引用后才移除登记，再把已完成的槽位交给释放队列并减去预留计数。释放队列仍有自己的消费时点。缺索引的分支保留登记，此改动未验证迟到事件或重复取消能闭合。应分别核对未启动、已部分完成以及跨 rank 取消后的登记和实际空闲页；账目无法闭合时，保留已验收的缓存路径或关闭持久层预取。<!-- source-family:SF-2025-SGLANG-0-5-2RC2 -->

混合模型的恢复还存在读写量不对称：KV可以匹配整个prefix，但有损recurrent state不能由较晚checkpoint向前截断；恢复只读不晚于命中边界的一份状态，再重放后缀。因此较冷、固定大小的state checkpoint与较热、随prefix增长的KV可以分tier和回收，不因统一radix索引就绑成同一对象。[HiState的有限分支](https://arxiv.org/html/2610.41508v1#S3)保segment末端并独立管理中间checkpoint；只读一份不免去保存多份的容量与写入成本，也不表示SGLang各版本已实现同一policy。<!-- source-family:SF-2026-ARXIV-2610-41508 -->

间隔及tier应消费真实hit边界、大小、驻留与搬运带宽；uniform命中和EMA假设下的间隔估算不是任意轨迹最优。SSD冷state可释放热KV容量，却新增I/O、重算、磨损和尾延迟，有限TTFT收益还混合tier与policy，部分中位数反退。Checkpoint、KV、generation与restore/replay完成须共同验收；分布、带宽或净时延失配时，保较密checkpoint、同tier或完整重算，不由metadata hit和局部p99收益批准所有负载SLO。

### Hybrid SWA 的命中还要通过窗口有效性检查

完整 Attention 的 exact-prefix reuse 原本就要求模型、位置、mask 与前缀身份兼容，且对应物理 KV 仍然存活；token 相同从来不能单独保证状态可读。Hybrid SWA 在这一合同上再增加一条独立生命周期：Full Attention 层保留完整历史，SWA 层却可按窗口回收。即使 radix node 仍表示一整段 token，所需尾部窗口的槽位也可能已经释放或覆盖。因此匹配结果应是“仍有有效 SWA 尾部的可复用长度”，不是逻辑最长公共前缀；不满足窗口安全长度时截断命中并重算，不能让 scheduler 消费一个伪命中。

一种实现分工让 Full KV 与 SWA KV 使用独立物理池，树节点保存 Full 段索引及 SWA 映射，上层仍看到同一 sequence identity。Admission 同时检查两池容量；长 Prefill chunk、Decode 与请求结束按各自边界回收窗口外 SWA，SWA 部分的跨层搬运只恢复有效窗口，Full 层仍需完整且兼容的前缀状态。它把局部窗口的容量优势交给真实 cache manager，却增加双索引、独立驱逐与异步一致性成本：device 的有效窗口不证明 host/远端层已经补齐，完成事件和当前映射都要在复用前验证。[MiMo 的官方工程说明 §2.1](https://mimo.xiaomi.com/blog/mimo-v2-5-inference)支持这份实现取舍，不证明所有 SGLang 版本已具备它，也不把架构容量比例或线上命中率变成通用吞吐保证。低复用、短请求或新状态路径尚未验收时，保留成熟完整缓存与重算路径；窗口安全检查失败则按 miss 处理。<!-- source-family:SF-2026-MIMO-V25-INFERENCE -->

共享前缀还可以从“命中后分别续跑”推进到“同次前向中的独立分支”，但前提是每个问题仍执行自己的 standalone prompt，而不是插入一个分隔符改变输入。把同一 request 的公共 trunk 及其问题铺到扁平 token stream 后，完整 Attention 按 request、branch 与原位置限制可见集；Gated DeltaNet 则须先计算 trunk 的递归矩阵和 causal-convolution 尾窗，再让各问题通过索引从同一边界出发。后者没有可供 masking 的完整历史矩阵，单靠 tree attention mask 不能隔离兄弟分支。增量复用也须共同保存 KV、递归状态与 convolution window，不能只恢复其中一种 payload。

[Flide v1 §3–4](https://arxiv.org/html/2610.42148v1#S3)进一步把可变树形放进 GPU metadata，让多种请求组合共享按扁平长度分桶的 captured graph；超过容量时分批或退回非 graph 执行。等价证明针对 causal model 的精确算术，普通浮点 reduction 仍可随 batch 改变；固定 reduction 模式也只承诺同硬件/软件栈上的限定行为。单 H200、BF16、多题共享前缀的作者实验支持这条分支，单题高负载时优势收窄，baseline 的模板及 graph/cache 设置也并非全部相同。Metadata、checkpoint、图容量与正确性回归都付费；分支少、复用低或新状态适配未验收时，原 prefix-cache 后独立续跑仍更简单，不将局部加速或精确算术提升为所有 SGLang 版本的实现与服务 SLO。<!-- source-family:SF-2026-ARXIV-2610-42148 -->

## 从 Exact Prefix 到 Dependency-Aware Reusable Blocks

Exact prefix reuse 保持原 causal order，因此语义最容易验证。但结构化 workload 可能反复引用同一批
对象，却改变对象顺序；Text-to-SQL 的 tables、RAG documents 或 tool descriptions 都可能出现这种情况。
把每个对象独立预计算再任意拼接虽然提高命中率，却会切断对象之间原本存在的 causal attention，
“token 相同”不再足以证明 KV 可以组合。

在 dependency 可显式取得的窄领域，可以沿如下路线扩展：先用 schema/graph 恢复必须联合编码的依赖，
离线生成带版本的 reusable KV blocks；在线根据全局顺序重新施加 position semantics，再由 CPU/GPU
residency manager load、evict 和 prefetch。Batch scheduler 可以在有限窗口内按 block-set locality
rerank，同时用当前 micro-batch compute 覆盖下一批 transfer。

```text
exact token-prefix reuse
-> independent reusable blocks
-> dependency-aware joint encoding / selective recompute
-> position-correct composition
-> residency-aware reranking and prefetch
```

这不是通用 prefix cache 的替代。Dependency graph 只有在来源可信、版本稳定且能表达主要交互时才有用；
unstructured documents 没有 primary/foreign-key 这样的 oracle。Cache identity 至少要包含 model、tokenizer、
adapter、RoPE/position、object/schema revision、permission domain 与 encoding dependency。Schema 更新或权限
变化必须 invalidation；错误组合会产生静默语义偏差，而不是普通 cache miss。

Reranking 还用 locality 换取 arrival-order fairness 与 deadline risk，prefetch 则用 CPU storage、PCIe
bandwidth 和预测准确性换取 latency hiding。低 reuse、schema 高频变化或 SLO 不允许重排时，在线 Prefill
与 exact prefix reuse 仍更合理；依赖无法可靠恢复时，selective recompute 比直接拼接更安全。

## 异步加载把 Adapter Readiness 变成调度前置条件

同步加载 adapter 会阻塞 admission，却最容易保证“请求开始时权重已经可见”。为了隐藏 I/O，runtime 可以在
独立 stream 中预取 LoRA，并让其他请求继续执行；此时 adapter 不再只有 loaded/unloaded 两态，而要经历：

```text
ABSENT → LOADING → READY(generation) → IN_USE → EVICTABLE
                    └→ FAILED / CANCELLED
```

Scheduler 只能把 request 绑定到与 base model 兼容、目标 modules 完整且 completion event 已可见的 generation。
GPU buffer、load stream event、cache slot 与 request reference 的生命周期必须共同提交；取消或 eviction 不能在
consumer stream 尚未结束时复用 slot。异步加载可减少 adapter churn 的阻塞，却新增 event 泄漏、stale readiness、
failure fan-out 和跨 stream use-after-free。静态 merge 或同步加载在 adapter 集合小、更新少或 correctness 优先时
继续合理。

SGLang v0.5.9 的 release 与相关 merged PR 提供了这一版本化实现案例，也包含 stream/buffer lifetime 修复。
这只能证明对应 code path 的存在，不能把厂商的 LoRA headline 外推为不同 rank、working set、batch 或硬件下的
通用吞吐保证。

## Structured Generation 也是 Runtime State

JSON schema、grammar 或 finite-state constraint 会限制每一步允许的 tokens：

```text
model logits
-> grammar state filters valid tokens
-> sampling
-> token updates grammar state
```

这使 request 不只携带 token position 与 KV blocks，还携带 constraint state。若约束计算在 CPU 上成为瓶颈，GPU 即使空闲也无法推进；若多个 requests 的 grammar paths 不同，batch 后处理也会更复杂。

所以 structured output 不是简单的响应校验。生成后再解析只能发现错误，constrained decoding 则在每一步改变合法 token set。

把这种变化写出来更容易看出代价。设原模型下一 Token 的分布为 `p(t|h)`，约束状态为`s`，允许集合为`A(s)`，则采样分布是 `p'(t|h,s)=p(t|h)·1[t∈A(s)]/Σ_{u∈A(s)}p(u|h)`，分母必须非零。每次选中`t`，约束状态也要按该 Token 解码出的完整字符序列推进。一个 Token 可能含有`"}`等多个字符，因此不能只把最后一个字符送给状态机；beam分叉、回退或拒绝候选时，KV、文本与约束状态也必须回到同一边界。允许集合为空时应报告死路或执行已定义的回退，不能把空集合静默当作成功结束。

先让两条请求走到完全相同的前缀，原始候选 `a,b,c` 的概率为 `0.6,0.3,0.1`。A 的语法允许 `a,b`，B 只允许 `b,c`，那么同一个 `b` 在 A 里被抽到的概率是 `0.3/0.9=1/3`，在 B 里却是 `0.3/0.4=3/4`。两条请求即使恰好都选中 `b`，下一步也要分别推进各自的语法状态。反过来，若 B 换了会改变历史表示的适配器，即使语法完全相同，也不能先拿 A 的分布再换一张掩码。

在这样的状态机里，**探测候选**不等于**提交 token**。默认路径可以暂时构造候选值、触发必要检查、再撤销；只比较最终文本和 mask 会漏掉 rollback 后仍保留的缓冲容量，它可能改变后续预算耗尽的时间和错误。两个语义 JSON 引擎的[受限对照](https://arxiv.org/html/2612.26115v1#S3)只在候选不能完成当前字符串、不会通知语义观察者且能维持原有资源检查时，省去临时值写入和部分撤销工作；一个实现保留所需的预留，另一个只在容量已足够时走快路。选中后的提交仍走原路径，不能证明前置条件时退回原探测。验收应同时比较 mask、资源失败及顺序、保留空间和回放，不把固定模型和两种实现的对照扩到其他 schema、物理分配失败的时序或 SGLang 的现行行为。<!-- source-family:SF-2026-ARXIV-2612-26115 -->

既然约束已经知道某些固定文本，是否还要为每个字符片段逐轮采样？论文的 [compressed FSM（v2 §4、附录B）](https://arxiv.org/html/2312.07104v2#S4)将连续唯一转移合成长边，沿确定文本 jump forward，再把这段已知输入批量送入模型以补齐 KV。省掉的是多次串行解码，不是这些位置的模型计算。字符路径也不等于 token 路径：原设计用同一 tokenizer 重编码已有文本与新文本，边界变化后须使 KV 与新 token 序列重新对齐。该稿还明确保留 tokenization 引起的概率失真问题，不能由格式合法推出与上述逐 token 采样分布完全等价；无确定路径或对齐未验证时，仍用逐 token 约束执行。

当输出可被有限typed plan承载时，还可以把串行工作移出token decoder，而不只跳过grammar已知的字符：一次模型前向给schema项、有限literal与结构slot打分，再从同一份factorized scores枚举候选，由确定编译器补关系并执行，最后让独立全query scorer检查局部slot无法看到的组合。[LuthorSQL的受限分支](https://arxiv.org/pdf/2611.17780v1)因此省的是生成器的逐token选择，不是整个请求只跑一次模型；候选、数据库执行、第二adapter与结果分组都仍付费。有限grammar会排除真实问题，最短join或可运行query也不等语义正确，同一数据库上结果相同更非所有数据上的程序等价。比如“至少买过一次的顾客数”，在每人恰好一笔订单的测试库里，数订单行和数不同顾客都会答对。只给老顾客多添一笔订单，前者增加，后者不变。按原库结果给候选分组可节省比较，却没有消除这种语义歧义。

应保存schema/值与grammar版本、候选预算、compile/timeout/live过滤和scorer身份，分验域覆盖、候选正确率、最终选择与全链费用；训练内枚举分数不能直接当部署概率或正确性保证。更自由的任务、缺少关系约束或预算不合时，保逐token GCD、完整SQL/普通生成加verifier或受控Agent回退；不能在部署借gold判断超grammar，也不把小样本median、少API调用或合法输出签成全面净速。这里承载结构化runtime的替代接口，不宣称SGLang已实现该论文。<!-- source-family:SF-2026-ARXIV-2611-17780 -->

先界定 schema 能约束哪一段。如果模型原生输出含角色标记、分析通道和最终通道，不能让同一个 JSON schema 从第一个生成 token 开始约束整条消息。[llama.cpp 的一个精确版本](https://github.com/ggml-org/llama.cpp/commit/32732f2459a598606055f0403f0e4ec148d06d68)将可选分析段和最终段的外壳编进 grammar，只在最终段的载荷调用用户 schema；这是通用的组合边界，不声称 SGLang 使用这条实现。原实现另有 tools 分支可替换 grammar，单独验过 JSON 与工具调用不表示组合可用。应以模型模板、tokenizer、stop 与 parser 的同一版本检验进入及离开载荷的边界；组合不支持时明确拒绝，或拆成有独立验收的阶段。即使整条消息解析无误，载荷也仍需任务验证。
<!-- source-family:SF-2025-LLAMACPP-GPTOSS-RESPONSE-FORMAT -->

下面分开讨论三种变化：改变合法集合内的采样偏好、降低集合计算的开销、增强约束本身的表达力。它们可以组合，但前者不增强合法性，后者也不自动保证内容正确。

### 偏好探索与约束执行开销

如果每步都用完整语法栈尝试整个词表，允许集合虽容易说明，计算却可能卡住采样。[XGrammar 的受限做法](https://arxiv.org/html/2411.15100v1#S3)在下推自动机的每个局部位置先缓存不依赖栈外上下文的 token 判定；必须知道外层语法栈的少数候选仍在本请求在线验证。分叉或回退可共享栈祖先，但不能共享错误的当前栈；预计算也须绑定语法和 tokenizer。能重叠的 CPU 判定可和 GPU 前向并行，实际 mask 仍要在采样前与本步状态对齐。动态语法、缓存空间或在线检查占主导时，保留及时算 mask 的简单路径；局部 mask 缓存不证明语义正确、通用端到端提速或当前 SGLang 的具体实现。<!-- source-family:SF-2024-ARXIV-2411-15100 -->

合法输出也可能反复走过同一小片语法空间。若目的是构造测试样本池，可在原合法token mask之外保存两种历史：跨有效样本累计DFA状态对访问数，给较少访问的转移提议额外logit奖励；单样本内另记已访状态，对可能继续循环的奖励作衰减，每个新样本重置。一个token可能跨越多个字符状态，统计与候选更新须使用同一tokenizer/automaton映射；跨样本历史使后续draw不再独立同分布，不能与单请求的constraint/KV状态混为一份可任意复用cache。

[受限DFA探索研究](https://arxiv.org/html/2511.11018v1#S4)只改变合法集合内的偏好，不保证有限预算覆盖全部合法输出或必然终止；只计完成有效样本又会排除截断失败人口，状态对覆盖也不等完整路径或语义多样性。Counter、合法logit范围/缩放、样本顺序、重置与失败处理应共同保存，工程上还须明确这份样本池历史的隔离范围。全部表构建、counter维护、候选评分、失败生成和独立质量回归均付费；所测吞吐下降、部分自然语言PPL变坏，语法接受更不等库配置接受或内容安全。支持、隔离或净质量预算不合时，保原syntax mask、普通独立采样与生成后verifier，不由更多coverage批准语义正确、无损效率或生产SLO。本章只吸收状态接口，不声称SGLang已实现该方法。<!-- source-family:SF-2025-ARXIV-2511-11018 -->

当一个 token 更新会把多个约束标为 dirty 时，固定检查顺序最容易复查，但可能先执行昂贵、剪枝很少的 propagator。学习式调度可以根据 constraint-variable graph 选择下一项，把 domain reduction 与操作成本作为反馈；它改变的是既定 propagator 语义下的工作次序，不因此获得重新定义合法 token 的权限。在有限 beam、时间或计算预算下，顺序还可能改变实际保留下来的候选人口，不能把同一组约束名称当作等价的搜索过程。若 runtime 要提交一个用于采样的 mask，工程上仍须明确本步哪些必要约束已经检查、依赖更新是否完成，以及采用何种 closure 或保守提交规则；仅挑中一个高价值约束不建立完整合法性保证。

这也使“剪枝多”与“推理便宜、结果正确”成为不同的验收对象。Domain reduction 或 primitive-operation proxy 可以指导优先级，却不能替代真实调度、图编码、propagation 与采样的端到端成本；policy entropy 触发的 fallback 也不是所有错误的检测器。比较固定次序与学习式次序时，应保持 grammar、tokenizer、constraint state、policy checkpoint 和 fallback 的身份可追溯，并分开记录有限预算造成的搜索损失、约束满足与任务正确性。[MetaJuLS v1 §3.1–3.2/4.3–4.4](https://arxiv.org/html/2601.00095v1) 支持这一调度分支与有限实验，不披露完整 mask commit 实现；这里的提交要求是由合法性与调度分责推导的工程边界，不是该稿已实现正确性、速度或碳收益的保证。<!-- source-family:SF-2026-ARXIV-2601-00095 -->

对固定长度、可枚举的合法 ID 集合，还可把约束本身编译成静态张量：浅层 prefix 使用 dense mask，深层 trie 则扁平化为 CSR 的 row pointer、token 与 next-state 数组，每个 beam 保存当前节点，以固定最大分支宽度 gather，再用 padding mask 排除不存在的边。这用预处理和更多驻留状态换取无需每步 CPU 往返、可进入 static-shape 编译的约束路径；beam 选择后必须同步继承对应节点，终止节点、越界与重复 token 的处理也须绑定实际实现，算法图并不自动证明代码等价。[STATIC v1 §4–5](https://arxiv.org/html/2602.22647v1) 的单 TPU v6e、3B、固定 SID/beam 对照只支持约束附加开销，不是完整请求的千倍收益；只检 top-50 的近似对照也不能与 exact mask 合并。Dense 前缀随词表/深度膨胀，深层 gather 随最大 fan-out 增长，HBM、编译和索引更新均有费用。集合频繁变化、分支过宽、状态身份不匹配或目标 kernel 未验收时，保留 CPU trie/较浅约束或生成后 verifier；这是约束执行的替代分支，不声称 SGLang 已实现该稿。<!-- source-family:SF-2026-ARXIV-2602-22647 -->

约束的固定部分还可以预先编译，在线只为字面值等可变span执行动态检查；这比每个token重走完整grammar更适合反复出现的模板，却要求按实际tokenizer而非字符边界划分职责。一个token可能跨越固定文本与变量span，边界附近的上下文就须重新交给动态约束，否则离线合法的片段拼接仍可能错误。[模板约束的受限SQL对照](https://arxiv.org/html/2604.28028v1#S3.SS3)支持这项分工，但选择了错误模板时，格式合法并不挽救任务语义。模板编译、匹配、动态检查与cache身份都付费；模板少复用、语义匹配不可信或边界处理未核时，保留完整在线GCD或普通生成加verifier，分报正确性、质量和端到端延迟，不把省掉mask计算当作无损全链加速。<!-- source-family:SF-2026-ARXIV-2604-28028 -->

约束语言若含上下文词法或外部 scanner，当前文本还可能停在一个尚未决定边界的 lexeme 中；仅保存 parse stack 不足以恢复候选。可把字符位置、lexer 状态和外部 scanner 的暂停调用与各条 GLR parse 分支共同保存，在更多 subword 字符到达后继续推进，并让拒绝候选同时恢复文本缓冲与整份词法—解析快照。[受限 formal-engine 设计](https://arxiv.org/html/2606.25987v1#S3)用这类 lattice 协调最长匹配与多个语法假设，但外部状态能否完整克隆、token 解码与 EOS 是否一致仍是实现条件，不由保留了一条分支就签发任意语言的可完成性。编译、暂停状态/分支驻留、拒绝重试和最终检查都有费用；扫描协议、边界或预算未验时，保较简单 grammar、保守约束与生成后 parser/compiler，明确失败而不把语法合法批准为程序功能或安全。本章承接状态接口，不宣称 SGLang 已实现该引擎。<!-- source-family:SF-2026-ARXIV-2606-25987 -->

### 输出 Span 还可以绑定输入序列

JSON 合法并不保证抽取字段逐字来自输入。对 NER、拼写检查或错误定位，一条约束分支在进入 text 字段后先选择输入中的候选起点，再只允许沿匹配的输入前缀继续复制或关闭字符串。Runtime 因而要维护输入序列、候选位置和复制状态，并处理同一文本的多种 tokenization、引号与字段边界；“允许输入词表里的 token”不足以保证连续 span。它改变的是输出与输入的绑定接口，不是给 schema 添加一个新类型。<!-- source-family:SF-2026-ARXIV-2601-16946 -->

这仍不认证语义标签或重复文本的 occurrence identity：同一 span 出现多次时，额外的 occurrence index 也要独立验证；格式约束可能改变模型的推理方式，循环输出也仍可耗尽预算。[LogitMatch exact-v1 §3.4–6](https://arxiv.org/html/2601.16946v1) 的有限抽取任务显示这种绑定可减少 span mismatch，但不证明所有模型质量都提高或任意接口都支持 logits mask。无法取得 logits、状态实现不完整或标签判断优先时，保留 tagging、显式位置输出及生成后 parser/verifier；本章吸收约束状态边界，不声称 SGLang 已实现该论文。

结构列表的停止单位也可以是完整记录，而不是重复token：先解析并规范化已完成对象，将类别与坐标等payload作为记录key，遇到第一个exact重复时保留此前prefix并结束列表。[有限dense-grounding对照](https://arxiv.org/html/2606.14507v1#S4)中，同类别可合法出现多次，token n-gram阻断会伤格式或漏对象，记录级停止则提供另一种质量—终止取舍；但相同物体的不同坐标不是exact重复，停止后的新对象也可能被漏掉。Request因而须同时保存parser/规范化版本、已见记录集合、保留边界与真实结束原因，不能将提前闭合冒充完整召回或任务成功。自然语言数量预算、格式合法、exact记录重复与定位质量应分别验收，较高F1或不重复也不授语义正确。Adapter训练、全部生成与记录检查、预算选择和独立定位回归均计费；前缀无效、等价规则失配或召回下降时，保留原生成、较保守预算与parser/verifier，不由有限样本的parse通过或重叠置信区间批准通用无损和实时收益。本章吸收记录状态接口，不声称SGLang已实现该分支。
<!-- source-family:SF-2026-ARXIV-2606-14507 -->

### 语义前缀的安全剪枝不等于可完成性

Syntax mask 在格式约束明确时最简单；加入类型与名称绑定后，prefix oracle 只应拒绝无法被后续输入修复的稳定语义矛盾。未完成前缀仍可能是 Live，却没有任何合法 completion，因此“没误剪一个可完成前缀”与“每个保留前缀都可完成”是两个合同。后者另需 grammar 的可生成性、类型需求覆盖与左到右约束流；字符级结论移到 token 序列，还须精确拼写和词表覆盖。Decoder 的 mask 不拥有程序行为正确性的认证权。

维护增量约束与候选检查增加 CPU 状态、采样和验证成本；错误实现、未覆盖类型或有限 proposal search 仍可停在死路。[Semantic Prefix Oracles v1 §2–4/6](https://arxiv.org/html/2609.35425v1) 的有限 differential tests 不等于实现的机械证明，STLC/tool 的实验分支也没有统一可完成性保证。条件不成立时保留 syntax-only、生成后 compiler/verifier 或明确失败，不能因一组零 false-prune 就承诺任意 tokenizer 或程序都有效。<!-- source-family:SF-2026-ARXIV-2609-35425 -->

语义约束也可以改变runtime的主artifact，而不只为文本prefix增加一个判定器：与已生成文本并行维护typed partial graph，将元素区分为certain、possible、absent与error；对syntax允许的token先尝试refine图，再检查模型约束，只让未出现已知error的候选进入mask。[Projectional Decoding的有限DSL原型](https://arxiv.org/html/2605.30054v1#S3)说明这种不确定状态接口，却不保证每份保留图都有completion，死路仍可能导致提前结束和无效输出；图约束合法也不证明任务答案正确。四值状态、metamodel、token-to-graph映射、checker与真实终止原因须共同保留，不能把possible静默当certain或把无候选当成功。逐token候选refinement、graph检查与全部生成均付费，作者相对per-token时费不是完整请求SLO；接口不完整、死路或净质量失配时保syntax-only、明确失败、backtracking或生成后compiler/verifier，不把此原型当SGLang已实现的通用语义保证。<!-- source-family:SF-2026-ARXIV-2605-30054 -->

更强的语义分支可以把“是否存在满足声明性质的 completion”作为关系约束问题，而不是仅检查当前已知错误。[AGDecode 的受限设计](https://arxiv.org/pdf/2610.36105v1)让 residual attribute grammar 保留未生成 holes，把语义属性及 least-fixed-point 规则编成 CHC 等关系系统，交外部 SMT/CHC solver 求解；各属性必须共享同一结构 production/path 选择，不能分别用互不相容的补全满足。语言 grammar 与 safety specification 定义合法性，solver 只负责该编码下的可满足性。相对理想 oracle 的 soundness/completeness，仍依赖规范、编码和词法/token 接口正确，不因用了固定点或证明助手就取得任意程序的安全。

实际 oracle 还有 Unknown/timeout：保守拒绝可守住所声明 soundness 却误丢合法候选；推测先收只容许生成继续，必须由后续成功重核才能取得相应验证资格，不能把暂时已输出的 token 标作已安全提交。所测选定 C 子集只覆盖声明的路径敏感性质、没有完整 memory model，实验推测模式中大量 query 达到 timeout，并未给出全任务功能或安全通过证书；保留 doomed prefix 也未必能仅靠追加修复。约束生成、solver、拒绝/重试、最终程序重核与任务评价都付费，局部 query latency 不等完整请求净费。Unknown 长期不解、规范不覆盖或预算不足时，保留明确未验证/失败、保守 mask 或生成后 verifier；本章只吸收语义状态与提交责任，不声称 SGLang 已实现该论文或程序可无条件执行。<!-- source-family:SF-2026-ARXIV-2610-36105 -->

对可由 solver 精确缩减变量取值域的任务，还可以把当前 residual feasible domain 编译为本步的值 grammar，singleton 直接传播，其余值再交 LM 选择。若初始规范可满足、domain 计算精确且 grammar/token 接口等价，每个所选 prefix 才能保有某个满足**该规范**的补全；这不同于仅不误剪，也不保证自然语言原意已忠实形式化，或所有合法解都可生成。<!-- source-family:SF-2026-ARXIV-2610-41511 -->

[SureGen 的受限分支](https://arxiv.org/html/2610.41511v1)又让模型的偏好 probe 触发 backtracking：它会全局排除变量的当前整个 domain，而非只学习一个局部冲突 clause，因此可能误删符合原意的可行分支。随后 P-Unsat 只表示累积排除后的问题无解，不证明原 prompt/spec 不可满足；有限域的有界排除也不授权一般连续域有限终止。Domain 分析、grammar 重建、solver、偏好提问和重生成均付费；solver timeout、偏好或语义失配时，保留原规范、明确 Unknown/未验证并回退前向约束或生成后检查，不把模型不喜欢升级为形式无解。本章只吸收 runtime 状态与失败资格，不声称 SGLang 已实现该方法。

## 从 Language Program 到异构多模态执行图

Prefix tree 和 grammar state 已经说明 runtime 可以消费比“单个请求”更丰富的结构；多模态 pipeline 又改变了
结构的边界。LLM、Vision encoder、Diffusion、Audio 与 decoder 不只共享 control dependency，还会交换
intermediate tensor、hidden state、KV 与 weight。把这些关系都塞进一个应用 DAG 虽然容易开始，却让调度、
data ownership 和 physical execution 纠缠在业务代码中。

更可维护的分解是让三个平面各自拥有一类状态，再在 frame / page 的 commit boundary 汇合：

```text
Control Flow: graph topology, activation, join, stream and cancellation
Data Flow: tensor / KV identity, placement, tiering, reference and recovery
Compute Flow: engine adapter, kernel path, weight layout and physical execution
```

Control Flow 可以提前解析静态依赖并在运行时处理循环、OR-AND join 与 streaming frame；Data Flow 统一管理
跨进程、跨节点和多层存储中的 slot、layout 与 provider；Compute Flow 只在拿到完整、版本兼容的数据后执行。
这让 engine 不再天然拥有 KV 的全生命周期，但也把正确性责任上移到 framework：global metadata 命中必须与
physical page、layout generation、active reader 和 eviction transaction 同步，不能把 Redis 或 graph entry 当成
可用数据本身。

这种 takeover 只有在跨角色复用、异构 pipeline 变化和分布式 transfer 足以覆盖治理成本时才值得。单模型、
单 engine、低复用场景继续由 engine 本地管理更简单，也拥有更小故障域。现有 Omni-Flow v1 证据只证明三个
平面的公开设计和若干支持场景；论文没有受控 performance benchmark，并明确把性能、更多 attention/parallel
variants 与 cache-aware scheduling 留作后续，因此不能把“统一”外推为更高吞吐。

[v2 的对照](https://arxiv.org/html/2606.31093v2#S6)区分了两层节省：引擎缓存命中可以避免重算历史状态，但客户端仍可能要重新构造并发送整段多模态历史。服务端持久会话让后续请求只提交新增一轮，代价是服务端负责会话的驻留、恢复和生命周期。在固定 Qwen3-Omni-30B-A3B、BF16、两张 H20-3e 的比较中，三套系统都复用历史编码与模型状态；Omni-Flow 单轮配置的聚合完成时间略高，规定的 50 轮对话中均值较低。长历史仍增加 attention 成本，跨系统差值也不能全归给避免重发。短对话或状态无法可靠恢复时，客户端保存并重发历史依然合理；应按实际轮数、模态和并发分别测客户端完成时间与状态占用，再决定何时让服务端持有会话。<!-- source-family:SF-2026-ARXIV-2606-31093 -->

## Trade-off

Prefix reuse 的收益取决于 workload。如果请求之间几乎没有共享前缀，RadixAttention 的收益就有限。如果共享前缀很长，且请求模式稳定，收益会明显。

代价是 runtime 需要维护 prefix tree、cache 生命周期和 eviction 策略。多租户场景还要处理不同用户上下文之间的隔离，不能为了复用而跨越安全边界。

结构化输出也有代价。JSON decoding、grammar constraint、FSM 等机制提高可控性，但会改变 token selection 和调度形态，需要 runtime 支持。

### Framework 到 Engine 的配置适配不能静默丢弃参数

直接把上层 recipe 的参数字典传给目标 engine，在双方版本完全一致、参数集合很小且由同一团队维护时最简单。
但 framework 往往还包含自己的控制键，而 engine 的 live schema 会随版本变化；只用静态 allowlist 过滤，既可能把
framework-only key 误传给 engine，也可能把 typo、version skew 或已经删除的选项静默丢弃。后者尤其危险：任务能
正常启动，却没有执行用户以为已经启用的配置。

适配层因此需要以目标版本实际暴露的 schema 做显式差集，并区分三类状态：framework 自有键由上层消费；已知
engine 键完整转交；其余未知键形成可观察的兼容性失败。探索或低风险环境可以先告警，让 recipe 继续运行；当参数
影响 correctness、security、并行布局或资源上限时，应 fail closed，在 engine 创建前拒绝启动：

```text
recipe keys + framework-owned keys + target-engine live schema
→ classify every key and preserve its value
→ warn for explicitly tolerated unknowns
→ reject high-risk unknowns before engine admission
```

这条边界用更严格的升级检查换取“配置实际生效”的可证明性。过度严格会让目标 engine 新增参数后，上层 wrapper
尚未更新就无法启动；过度宽松则把配置漂移变成 silent semantic change。合理 fallback 不是无声删除，而是固定经过
验证的 engine 版本、显式移除或改写未知键，并把最终生效配置写入 run identity。这里采用的是 UniRL 对 SGLang
`ServerArgs` 过滤路径的官方修复所揭示的长期合同，不把单个 wrapper 实现写成 SGLang 本身的稳定 API。

<!-- source-family:SF-2026-UNIRL-SGLANG-SERVER-ARGS -->

配置传到 engine 后，还要核对它实际选出的同步组。采样结果应在处理同一请求、持有同一逻辑 token 的 attention 副本组内同步，而不是默认整个模型 TP 组都在处理同一批请求。[SGLang 0.4.2 的 #3062 修复](https://github.com/sgl-project/sglang/pull/3062.diff)在启用 `enable_dp_attention` 时，把这条采样同步路径的组改为 attention TP 组；普通 TP 路径不因这处修复而改变。验收时应分别核对两种配置下的实际组成员和 token 对齐，不能只看 collective 是否成功，也不能从这处差分推断其他 DP attention 路径都已验证。

### 一个 Release 可能同时改变三种不同 Ownership

Runtime release 的功能表不能直接变成一条演进线。以 SGLang v0.5.10 为版本化案例：piecewise CUDA Graph
改变 graph/eager boundary 的 ownership；Elastic NIXL-EP 处理 membership 变化后的 expert ownership；PD
staging buffer 则把分散 GQA head slices 聚成连续 transfer buffer。三者分别属于 execution、failure recovery 与
state movement：

```text
piecewise graph: capture segment identity + eager fallback
elastic EP: membership epoch + expert reassignment + recovery
PD buffer: KV/head layout + contiguous staging + transfer completion
```

它们不能由一个 throughput headline共同证明。Piecewise capture 增加 shape/graph cache pressure；elastic
redistribution 新增 epoch/freshness 与 in-flight request semantics；staging 降低碎片化却增加 copy/buffer lifetime。
固定 graph、restart recovery 和直接 scatter/gather 在各自约束下仍合理。这里保留版本化责任边界，不把 release
行为外推为所有 backend 的稳定 contract。

<!-- semantic-body-binding:SF-2026-ARXIV-2609-37062:start -->
固定图也不一定要求所有 token 执行相同深度。逐 token 跳过内部层可以减少算法计算，却会破坏规则 batch，并留下该层 KV 和 row metadata 的一致性问题。一条条件分支以 device-resident row tape 区分 RUN 与 Project-Only cohort，让 captured graph 把变化的路由当作输入；即使跳过 Attention/MLP，该层仍用自己的投影生成本层 KV。所有 route-dependent gather/scatter、page map 与 Attention metadata 都从当前 cohort 重建，不能复用上一层或上一轮的映射，否则请求可能静默读取另一请求的 KV。Prefix reuse 也必须区分执行 mode，而不只看相同 token 字符串。

重组和路由有固定成本，所以先分别判断 Prefill/Decode 是否盈利；skip 比例低或权重带宽主导时，少 FLOPs 未必更快。Decode 的 dense→routed promotion 会改变生成中途的计算，需直接验收 served hybrid，不能只测始终路由。[vSkipper v1 §3–4](https://arxiv.org/html/2609.37062v1)以 matched-output-length 性能与自然停止分开，服务未出现可分辨的额外质量损失不等于 skipper checkpoint 本身无损，部分模型/负载也无 resolved 吞吐提升。阈值随硬件、模型与skip policy重新结算；盈利不足、模型不支持本层投影或 metadata 无法保持一致时，完整 dense path 仍是合理回退。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-37062:end -->

## 更强编排带来的责任边界

前述异构执行图分支把 language program 与 Radix cache 延伸到跨角色编排后，workflow activation、tensor/KV identity 与 physical execution 需要由可分离但可提交的 Control Flow、Data Flow、Compute Flow 共同表达。全局 KV takeover 可以复用更多状态，却不能模糊 owner 与 eviction authority；这是一种条件分支，不是所有 SGLang 版本已经采用同一架构的声明。回到这一对请求：取消 B 可以停止它的解析和后续派发，却不能以此收回 A 还在读取的公共页；移到其他工作进程后，发起取消的一方甚至未必能看见最后一次读取何时结束。

更强 orchestration 增加 metadata、layout compatibility、atomic eviction、故障恢复与 runtime coupling。跨角色状态无法证明兼容时，应回到阶段内 cache、显式 data edge 或独立 engine；一次 pipeline 成功不能替代受控性能与恢复验证。

## 和 vLLM 的关系

vLLM 和 SGLang 都可以承担通用 LLM serving。更稳定的区分是它们的历史抽象重点：vLLM 从 KV block management 与 scheduling 切入，SGLang 论文从 language model programs、RadixAttention 和 structured decoding 切入。当前产品能力已经大量重叠，选型应基于目标版本的模型支持、硬件、稳定性、运维接口和实测 workload。

在 AI System 知识树里，SGLang 是 Part V 和 Part VII 的交叉点：它既是 inference runtime，又直接服务 Agent / Workflow。

## 本章在知识树中的位置

```text
KV Cache
→ Prefix reuse
→ RadixAttention
→ SGLang
→ Workflow / Agent Platform
```

SGLang 说明推理系统的边界正在从“服务单次模型调用”扩展到“执行复杂语言程序”。

沿 State 横线，本章拥有单 engine 内 prefix、grammar 与 model-specific cache state 的
validity；第 52 章的 distributed selector 只能消费带 generation/freshness 的可路由摘要，
不能成为 recurrent/KV payload 的事实 owner。命中远端 index 后，目标 engine 仍必须按本章
定义的 state adapter 重新验证 layout、generation 与 restore/replay 完成。这个 handoff 把
SGLang v0.5.16 的 typed-state 经验与 Dynamo 的 state-aware selection 连接起来，同时避免
把“全局看见状态”误写成“全局状态已经可用”。

## 自检问题

1. 为什么复杂 LLM 应用会产生大量 prefix reuse 机会？
2. RadixAttention 和 PagedAttention 的问题边界有什么不同？
3. SGLang 为什么和 Agent / Workflow 更接近？
4. Prefix cache 复用会带来哪些隔离和生命周期问题？
5. 为什么 structured output decoding 也属于 runtime state 问题？
6. Prefix tree metadata 与 physical KV blocks 为什么必须保持一致？
7. SGLang 与 Part VII Agent 的职责边界是什么？
8. Distributed selector 看见 prefix/state metadata 后，为什么目标 engine 仍需重新验证？

## 小结

SGLang 展示了 runtime 可以利用比“独立请求”更丰富的结构：token-prefix tree、program branches 和 grammar state。RadixAttention 主要减少共享 prefix 的重复 Prefill，structured generation 则把输出约束带入每个 Decode step。

下一章将视角从单个 Serving engine 提升到分布式 inference runtime：多个 engine pools、KV transfer、routing 与 autoscaling 怎样形成系统级 control loop。

## Review notes

- [2025-W03](../../papers/2025/weekly/2025-W03/README.md#6-复核)／[2025-W05](../../papers/2025/weekly/2025-W05/_sources/HANDOFF.md)：采用 `b3e99df` 的显存与缓冲区交接边界，以及 #3062 的 DP attention 采样同步组修正。主执行者已读回正文，两者仅据固定源码与测试定义，未运行测试，不把读回复核当整周验收。

- `SF-2025-LLAMACPP-GPTOSS-RESPONSE-FORMAT` — [Daily 2025-08-24](../../papers/2025/08/24/README.md)，[#15494 合入](https://github.com/ggml-org/llama.cpp/commit/32732f2459a598606055f0403f0e4ec148d06d68) 与 [b6248](https://github.com/ggml-org/llama.cpp/releases/tag/b6248)。仅采用消息包络和 final schema 作用域分离；保 tools 组合未验及单例边界。未运行复现。

- `SF-2026-ARXIV-2606-31093` — 09-25 Replacement [v2](https://arxiv.org/html/2606.31093v2#S6)：§6.1–6.3/Fig. 9–10 新增同模型配置单轮与 50 轮对照；仅采客户端历史重发与引擎复用分账、单轮开销与长会话摊销的分界。未独立复现，不裁定单模块因果、跨工作负载吞吐或生产 SLO。

- `SF-2025-ARXIV-2511-16138` — Avicenna，Daily2025-11-22补Nov21BJT；SGLang-LSM exact-v1 §3/§4.1–3/AppendixA–C，事前2+2+2=6，仅prefix-aware metadata/tensor日志→batch/probe与lazy compaction的radix后端gap深入。保tensor-merge仍搬写、提交顺序非全crash证明、权重/模型配置缺层、synthetic hit/100Mtoken warmup/平均TTFT与全费，不采通用10倍/精确recipe或生产SLO。未核匿名repo/运行，完整PRE/真实SAVE/fullselfread/sole实际POST以后到层，不预签。

- `SF-2025-ARXIV-2511-11018` — Daily2025-11-18补Nov17；exact-v1 §3–5/7/Eq10–16/Alg1/T1–9必要，2+1+2=5，跨有效样本转移history-v-本地loop/constraint状态gap深入。保state-pair非全路径、正bonus衰减/零range非硬保证、截断人口/顺序隔离、TPS/PPL反退及全费；不采全CFG/任意安全/无损或SLO，未核实现/复现，非SGLang现有功能声明。完整PRE/现场位核/SAVE/fullselfread/同sole实际POST以后到canonical为准。

- `SF-2026-ARXIV-2610-41511` — Daily2026-11-03，2+2+3=7；仅 exact residual-domain→value grammar/singleton 与 global preference-domain deletion；保 P-Unsat 语义、finite/continuous 条件、selected population与全费，不授实现。 Source已独核、R53 actualowner通过，root原双锚lease后SAVE；作者完整新增/直接双侧/本人note自读，待sole reader唯一actualPOST，不预DAY；未核代码或复现。

- SF-2026-ARXIV-2610-41508 — Nov03 author，Daily2026-11-03/BJTNov2；exact-v1必要Source R22–24有效，R45 actualowner核具体gap、root七原双锚lease后仅两段与本人note真实SAVE；保canonical采用限定/直接反侧与全费，不采无损/全局最优/生产SLO。作者SAVE后完整自读新增与双侧，待sole-reader唯一actualPOST，不预完成或重复PRE。

- `SF-2026-ARXIV-2610-42148` — Daily2026-11-03；exact-v1 §3–4/AppA/B，2+2+3=7。只采用 Attention/GDN/conv 共同 fork 与 metadata-only flat-graph 的接口差额；保精确算术/固定 reduction、超容量回退、baseline 配置及完整成本边界。未运行实现或复现；Source/owner 已独立复核，实际写后验收见本日 REVIEW。

- `SF-2026-ARXIV-2610-36105` — Daily2026-10-29/Oct28；root R77首次必要PDF§5–7/图表采用域复用，作者只核PDF14–17结构/CHC与19–20Unknown采用；2+2+2=6，安全深入。SE Oct28 new188/uniquev1/currentComments已核。仅spec/solver与三态/提交分责；保idealoracle、无完整memorymodel、selectedC/timeout/全费，不授SGLang实现/全C安全/净快。未核代码或复现；root授30054后两段/note，真实SAVE/完整自读后actualPOST待独立reader。 后到行政同步：root R85 实际POST现已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2026-ARXIV-2606-14507` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14507v1)§2–8/10/T1–6必要，2+2+2=6，记录级终止/定位权限差额深入。保exact≠同物体/完整召回、nonbbox固定shape混杂/不同adaptersteps与metric选择、bootstrap非trainseed及全部费用，不授通用合法/无损/SGLang现有实现；未核图像素/code/复现。作者唯一首备，reader§142必要/actualowner/整体PRE通过并直接窄授，作者已真实SAVE，reader§144唯一实际POST通过、窄位释放；本注仅行政同步既成，不预DAY。

- `SF-2026-ARXIV-2605-30054` — Daily2026-05-30补May29，2+2+2=6；exact-v1必要Source/当前owner/A43原PRE经reader R78通过。只typed partialgraph四值状态与token-refine检查接口。保无已知error≠有completion、死路/提前终止、CLEVR原型与质量反退/全费，不声称SGLang已实现。未核实现/复现。root明确授本单段+本人note，已真实保存，唯一reader R82实际完整新增/直接两侧/本人注POST通过并释放。

- `SF-2026-MIMO-V25-INFERENCE` — Daily2026-05-31补May30；[官方工程说明](https://mimo.xiaomi.com/blog/mimo-v2-5-inference)页面及bundle均标2026-05-30，当前HTML§2.1/2.2/2.3。3+2+3=8，采用window-safe长度、双索引/双池与异步restore分责；Full Attention仍需完整identity/物理存活，不授通用7倍、93%命中率或生产SLO。未核代码/实验复现；root非作者必要Source与逐字PRE通过，获窄位后实际写入；root本日R5实际完整正文/两侧邻接/本人note及SWA主语澄清读回POST通过，窄位释放。

- `SF-2026-ARXIV-2604-28028` — May02补May1，v1§3/Algo2–3/4.1/5.3–5.5，6分，static/dynamic分区及跨边界token缺口深入；保误配/质量/速度反侧，不采layernorm因果或全局倍率。未核实现/复现；非writer D11必要Source/owner/逐字PRE通过，root窄写本段与本人note，非writer D12实际新增正文、完整邻接与本人note POST通过；root仅行政同步并释放窄lease，不授DAY。

- `SF-2026-ARXIV-2601-16946` — Daily 2026-01-27；[LogitMatch exact-v1](https://arxiv.org/html/2601.16946v1) §4.1–4.3、§5–6/Limitations。2+1+2=5，因输入 span 与 constraint state 的具体接口缺口定点深入并重开准入；采用复制状态与 tokenization/occurrence/标签分责，不采用通用质量或性能保证。未运行实现或复现实验；root 非作者实际原源→134–138正文/邻接及本注写后复核通过，日级 Gate 待验。

- MetaJuLS exact v1 §3.1–3.2/4.3–4.4：learned priority、propagator 语义与 mask commit 分责；不采用有限表格的通用性能或正确性保证。root 必要原源与 owner 复核通过，root 实际正文与邻接写后复核通过；日级 Gate 尚待。

- UniRL SGLang 参数适配修复（Status: Version Fact）：[官方 commit](https://github.com/Tencent-Hunyuan/UniRL/commit/07ac948a5d70a1a08777920fd191390fc0556ac2) 将未知 `ServerArgs` 从静默丢弃改为默认告警，并提供严格模式拒绝启动；它支持 framework/engine 配置边界必须显式处理 live-schema 差集，不证明该 allowlist 覆盖其他 SGLang 版本或其他 engine。

- SGLang v0.5.10（piecewise graph、elastic EP、PD staging 的版本化边界）:
  https://github.com/sgl-project/sglang/releases/tag/v0.5.10

本轮 Review 区分了 SGLang 论文的历史切入点与当前 Serving framework 的能力边界；补充 prefix reuse 的正确性和租户隔离条件；并取消“vLLM 通用、SGLang 只面向 Agent”的静态二分。

时效性边界：截至 2026-07，SGLang 官方文档仍将其定位为通用高性能
Serving framework，并列出 RadixAttention、structured outputs、continuous
batching、speculation、PD 与多维并行等能力。本章只用这些信息界定当前边界，
不把 feature list 当作架构定义。

Primary-source 校验入口：

- SGLang paper: https://arxiv.org/abs/2312.07104
- SGLang official documentation: https://docs.sglang.io/
- SGLang official repository: https://github.com/sgl-project/sglang
- SGLang v0.5.16 release（版本化 cache/runtime 案例）: https://github.com/sgl-project/sglang/releases/tag/v0.5.16
- "TableCache: Primary Foreign Key Guided KV Cache Precomputation for Low Latency Text-to-SQL"
  （结构化领域受限案例）: https://arxiv.org/abs/2601.08743
- SGLang v0.5.9 release（版本事实与异步 adapter 案例）:
  https://github.com/sgl-project/sglang/releases/tag/v0.5.9
- SGLang PR #15512（LoRA weight-loading overlap）:
  https://github.com/sgl-project/sglang/pull/15512

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-31093:start -->
- `SF-2026-ARXIV-2606-31093` — Daily `2026-07-01`；primary `arXiv:2606.31093v1`；Books review `books-review:SF-2026-ARXIV-2606-31093`。

  **已吸收的语义增量：** 新增证据边界：多模态 pipeline 不能只把异构模型串成应用 DAG：workflow activation、跨角色 tensor/KV identity 与 physical execution 必须由可分离但可提交的 Control Flow、Data Flow、Compute Flow 共同拥有。框架级 KV takeover 提高跨请求、跨角色和跨层级复用，却新增全局 metadata、layout compatibility、atomic eviction、failure recovery 与 runtime coupling；v1 没有提供受控性能 benchmark。 该 delta 已进入 `books/part-05-inference-system/51-sglang.md#L150`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2606-31093:end -->

- `SF-2026-ARXIV-2602-22647` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22647v1)，必要原证与实际 owner 差额见当日对应 core/owner packet。新执行者非旧packet作者定点独核后在获锁 owner 窄写；作者已顺读正文与完整前后邻接，root 非写入者实际正文、完整邻接与自身末注 POST通过，窄锁释放。仅采用正文限定机制与反侧，不授代码核验、实验复现或日级 Gate。

- `SF-2026-ARXIV-2606-25987` — Daily2026-06-26补Jun25；[exact-v1](https://arxiv.org/html/2606.25987v1)§3–6/Alg1必要，原2+2+2=6/correctness深入。仅lexical continuation/GLR分支与buffer-lattice rollback分责；保minus-only boundary/外部scannerclone与token/EOS条件，不采fullTreeSitter exact保证或已验runtime。RWS/onlineCE只报告，不授heldout无偏/无过拟合/独立参数或SLO；全部CPU/状态/拒绝和训练费用保。未核artifact/实现/复现；root R84完整稿/actualowner PRE后窄SAVE，source_a唯一actualPOST以后到记录为准。
- `SF-2026-ARXIV-2611-17780` — Daily2026-11-17窗Nov16，exactv1primaryPDF pp1–9/15–16/19–21必要，2+2+2=6；仅factorizedplan→compile/exec→独立scorer的结构化执行差额深入。保grammar/goldcoverage/validator组合限制、候选与第二adapter全费；cascade负结果/dirtysplit/私有注册/成本协议反侧留报告，不授SGLang原生实现、hiddenlatency拼接或部署安全。未核图像素/代码/复现；PRE/SAVE/fullselfread/same soleactualPOST仅后到实际层。
