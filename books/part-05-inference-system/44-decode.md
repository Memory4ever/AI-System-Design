# 第44章 Decode

**Knowledge Tree:** Part V Inference System：为什么推理是 AI Infra 的核心战场
**Stable Knowledge Node ID:** `INFER-DECODE`
**Legacy Chapter:** Ch40
**Status:** 本版定稿

**Roadmap Intent:** 逐 token 生成阶段串行性强，延迟敏感。

## 本章要回答的问题

Prefill 已经并行读完整段 prompt，为什么不能一次性生成完整答案？Decode 每一步读取和写入什么？为什么它常表现为 memory-bandwidth-sensitive，又为什么增大并发有时能改善效率、同时恶化单请求 latency？

本章的核心判断是：**Decode 是受 autoregressive dependency 约束的逐 token 状态机；单请求每一步的矩阵维度很小，却需要读取大量 weights 和历史 KV，因此性能由 memory movement、batch composition 与 iteration cadence 共同决定。**

本章使用 `R` 表示本轮 active requests，`T_r` 表示请求 `r` 当前历史长度，`d_model` 表示 hidden dimension，`V` 表示 vocabulary size。

## 为什么不能并行写出未来 Token

令 `K = T_generated` 为实际生成序列的长度。语言模型把这条序列的概率分解为：

```text
p(y_1,...,y_K | x)
= product_(i=1..K) p(y_i | x, y_<i)
```

要计算 `y_i` 的分布，必须先知道实际选择的 `y_<i`。Sampling 可能使下一 token 不等于当前最高概率 token，stop conditions 也会动态结束请求。因此不能把未知的未来 positions 当作 Prefill 中已知的 prompt positions 一起 exact 执行。

这不是 GPU 不够强，而是计算图中存在真实 data dependency。

标准自回归不能并行提交任意后继 token；若任务允许把答案表示成共享前缀后无需互读的分支，改变的却是模型看见的依赖图，而不是计算同一条序列的新捷径。[ASPD v1](https://arxiv.org/html/2508.08895v1#S3.SS3)经适配学会分叉，分支内逐 token 生成，分支共享主前缀、彼此不可见；同一时刻可以用同一个位置 ID，合流后主序列才按展开顺序续写。分支身份、位置和 KV 可见域要分别验，合流等待、适配和批状态都计费，需要重排或回退时还要计重算。位置或可见性不兼容时不能直接复用合流前状态；分支依赖、内容质量或净收益未过门时保串行，不由较高 TPS 认定同分布或无损。

<!-- source-family:SF-2025-ARXIV-2508-08895 -->

## 一次 Decode Step

对每个 active request，本轮输入通常只有最新 token：

```text
new token ids       [R, 1]
new hidden states   [R, 1, d_model]
Q_new               [R, H, 1, d_h]
K_new, V_new        [R, H_kv, 1, d_h]
historical K/V      variable T_r
next logits         [R, V]
```

逻辑流程是：

```text
read latest token
-> run all Transformer layers
   in each layer:
     compute current Q/K/V
     attend to prior K/V plus current K/V under the causal mask
     write current K/V to its logical cache slot
-> produce logits
-> sample / constrain a candidate next token
-> commit this round's valid KV progress and next-token or finish decision
-> stream only the confirmed text
```

Runtime 可能使用 packed token representation，因此物理 tensor 不一定真有 `[R,1,...]` 形状；逻辑上每个 request 仍只推进一个或少量 verified positions。

本轮被写入KV的是作为输入的token，不是刚从logits采出的下一个token。新采token先进入sequence，下一轮forward才产生它自己的K/V；第19章已解释这半步差。本章关心的是两份progress怎样一致提交，不能因sequence已有某个token，就把它误标为已经完成KV计算。

延续第43章的 `[a,b,c]`：Prefill 结束时 `y1` 已被选中但没有自己的 KV。若为 `y2` 执行下一轮，此轮消耗 `y1`、读取可见的 `[a,b,c,y1]`；若 `y2` 是 EOS 就此关闭本次生成，不用为了让状态表面齐平再写一份 `KV(y2)`。实际完成前仍须核对在途事件与 stream。首读可先跳到[权重和 KV 为什么仍要读](#kv-cache-消除了什么)，再用[节奏](#tpot-与-decode-cadence)与[结束条件](#decode-的结束条件)完成这条路径；跑源码时再回到下面的 metadata。

## nano-vLLM：把一个 Decode Step 落到 Runtime Metadata

本节沿用第42章2026-07-30实现快照的案例边界，“当前”不指今天的main分支，也不把该实现的graph与调度policy当作Decode定义。

在 nano-vLLM 当前实现中，scheduler 从 `running` 队列选择 sequences，为每个
sequence 设置 `num_scheduled_tokens=1`，必要时为即将跨 block boundary 的 token
分配新 KV block。`prepare_decode()` 随后并不重传完整序列，而是为每个 active
request 构造：

```text
input_id      = last_token
position      = len(sequence) - 1
context_len   = len(sequence)
block_table   = logical history -> physical KV blocks
slot_mapping  = current position -> physical write slot
```

五项 metadata 分别回答“算哪个 token”“它处于哪个逻辑位置”“能看多长历史”
“历史 K/V 在哪里”和“新 K/V 写到哪里”。模型语义只要求当前 Query 能看到正确
的 causal history；paged KV layout 则要求 runner 额外提供后两项物理映射。

还是 `[a,b,c,y1]`。假设每块放两个位置，块号和位置都从 0 开始，块表为 `[7,2]`。旧缓存只有三行：`a,b` 在块 7，`c` 在块 2 的第一个槽。现在算的是 `y1`，故 `position=3`，本轮含自身的 `context_len=4`，写槽却是 `2×2+1=5`。若下一次重排把这条请求从 batch 的第 0 行移到第 3 行，变化的是用哪一行取它的块表，不是它的历史位置。若用槽号 5 代替位置 3，位置编码就错了；若只读三项，又漏掉当前项。

执行之后，sampler 为 batch 中每个 sequence 返回一个 token id。`postprocess()`
先提交本轮 KV progress，再将 sampled token 追加到 sequence，使它成为下一轮的
`last_token`：

```text
last_token_i
-> prepare Decode metadata
-> model forward / KV append
-> logits_i+1
-> sample token_i+1
-> append to Sequence
-> next iteration
```

到达 EOS 或 `max_tokens` 时，sequence 转为 `FINISHED`，block manager 递减其所有
blocks 的引用计数并把无其他引用的 blocks 放回 free list。这个同步快照在本地 postprocess
合并了请求完成与解除引用；它不要求基于异步队列的服务在客户端收到 final 的同时回收物理页。
其他设备引用尚未退役时还得等待；如果最终没有回收，长时间运行的服务仍会耗尽 KV capacity。

这个案例还解释了 CUDA Graph 为什么更自然地服务 Decode。当前 runner 对非 eager、
batch token 数不超过其捕获上限的 Decode 路径按可容纳的 batch size replay graph；
Prefill 或超出该边界的执行走普通 model path。稳定原因不是“Decode 必须使用
CUDA Graph”，而是 Decode 的单步 shape 边界更容易预捕获，而变长 Prefill metadata
更动态。

## KV Cache 消除了什么

KV Cache 避免对历史 tokens 重算 K/V 和完整 layer forward，但当前 Query 仍需读取历史 K/V 并完成 Attention。随着 `T_r` 增长：

- 新 token 的 projection/MLP work 大致不随历史长度增长。
- Attention 读取的 KV bytes 与 `T_r` 近似线性增长。
- Cache 本身也每步追加。

所以“有 KV Cache 后 Decode 是 O(1)”是错误的。它消除大量重复 work，却没有消除新 Query 与完整历史交互。

## 为什么单请求难以喂满 GPU

单请求每步只提供一个 token 的 dense projections。大权重矩阵需要从 HBM 读取，但矩阵的一侧很窄，weight reuse 有限。GPU compute units 可能在等待数据。

将多个 requests 合并后，同一份 weights 可以服务更多 tokens：

```text
single request: X [1, d] * W [d, 4d]
R requests:     X [R, d] * W [d, 4d]
```

`R` 增大通常提高 arithmetic intensity 和 token throughput，但会增加 KV 占用、每轮 work 和排队。更高吞吐并不自动意味着更低 TPOT。

先只看这一个投影。矩阵 `W` 有 `4d²` 个权重，每个占 `b` 字节。把 `R` 个 token 合成一次矩阵乘法，按一次乘加计两次浮点运算，工作量约为 `2R × 4d²` FLOP。若整批只读一次权重，忽略其他流量，算术强度约为 `(2R × 4d²)/(4d² × b) = 2R/b`。当 `b = 2`，把 `R` 从 1 增到 16，强度就从 1 增到 16 FLOP/byte。这个估计只解释了权重复用；实际还要看 KV 和激活的读写、缓存命中、通信与矩阵执行效率。

那么，一直往这一轮里加请求，就能让计算取代访存成为主要约束吗？先看一笔不能靠组批摊掉的开销。按[第19章的 KV 形状](../part-02-model/19-kv-cache.md)，单条请求、单层已有 128 个位置，头宽 64，每个元素 2 字节。把 8 个 KV 头改成 2 个，历史载荷从 `2×128×8×64×2 = 256 KiB` 降到 `64 KiB`。但若查询头仍有 8 个，每个头仍要跟 128 个历史位置打分，另算当前位置。共享 KV 需要重新验证质量；即使通过，内核若把共享头展开后反复读，也兑现不了同比例的流量节省。

现在把核算范围从单个投影扩大到同一轮的一组算子。假设请求等长、各有独立历史，每条做 `f` 次浮点运算，在 HBM 上另有 `k` 字节的读写；整批只读一次的权重共 `W_bytes` 字节。这里数的是跨过 HBM 接口的字节，不能直接把上面的载荷填给 `k`。要碰到[第54章的计算与带宽交点](54-gpu-memory.md#装得下之后还要检查搬得动) `r`，每条请求的字节预算要同时容纳独有流量和分摊的权重流量：

```text
R·f / (W_bytes + R·k) ≥ r    ⇔    W_bytes/R + k ≤ f/r
```

举个独立的流量算例。取 `W_bytes = 12 MiB`，每条做 `100 × 2²⁰` 次浮点运算，`r = 50 FLOP/byte`，每条预算就是 2 MiB。若 `k = 1 MiB`，剩下 1 MiB 分摊权重，至少要 12 条。若扣完固定开销只剩 32 MiB 给活跃请求，每条同时要驻留 4 MiB，就只能放 8 条，强度最多到 `800/(12+8) = 40`。这里的 4 MiB 是占用量，不是每轮读写量。

即使显存足够，若只把 `k` 增到 2 MiB，预算已被用完，再多请求也摊不掉最后那点权重流量。一般地，`W_bytes > 0` 时，只有 `f > r·k` 才存在有限解 `R ≥ r·W_bytes/(f−r·k)`，还要向上取整。实际拉长历史时，打分工作与读写都会变，要一起重算。这个估计只比较两条理想上界；它没有算排队，也没有说明 GPU 能否跑满。

请求不够多时，还能把一条查询拆给更多计算单元。假设一条查询要读四块历史。一个工作单元顺序读完四块，不需要跨单元归并；拆成两份同时读，能把每份的读取降到两块，却要等两边交齐统计量。若已有足够多的独立查询占满设备，这个等待就未必换得回时间。所以只看历史长度设切分门槛，会漏掉短历史、小批量、少 KV 头时仍有空闲的情形。

一条[Hopper 上的局部 FA3 decode 分支](https://arxiv.org/html/2604.00028v1)在 query length=1、四个 key-block、低 tile 供给的受测形状上放宽 split，较短或已饱和形状保持原路径；它增加并行工作，同时增加分块统计与合并成本，不减少完整 Attention 的数学工作。metadata 预计算后才有清楚的 kernel 收益，将它放回完整路径后改善很小，因此历史长度、batch、KV heads、tile 预算、metadata 与合并必须共同作为 guard 和成本身份。纯 BF16 kernel 对照不授任意 short-context、完整 TPOT 或服务 SLO；实际请求无净收益、shape 越界或数值验收失败时保留原 kernel 配置。<!-- source-family:SF-2026-ARXIV-2604-00028 -->

分出足够的 tiles 之后，还有一个归并选择：常规路径按局部最大值稳定地算，再按最大值校正各块量纲；也可让同一个 query 的各块预先使用**同一参考常数**，各自累加加权 value 和权重和，最后相加相除。参考常数在分子、分母中抵消，所以在精确算术里没有改变 Attention；省的是跨块协调指数尺度，不是最终归约。[FlashDecoding++ v1 §3](https://arxiv.org/html/2311.01282v1#S3)把这个选择绑定到有限精度的数值区间：任一有效 score 越界就回退稳定路径，重算该行；作者也因实测范围较宽而没在 OPT-6.7B 使用这条分支。单个 score 落在区间的比例不能当请求回退率。采用时以实际 dtype、累计误差和请求形状验收结果，并把检查、重算和尾延迟算进预算；无法证明数值边界或净收益时保留稳定归并。<!-- source-family:SF-2023-ARXIV-2311-01282 -->

历史 KV 已沿序列分到多张卡、每个请求每步却只产生少量 Query 时，选择就从卡内 tiles 变为**跨卡传什么**。让 K/V 留在各自设备，把 Query 交给持有分片的卡，再把各卡的局部输出按其 softmax 归一统计统一尺度后归并。分片必须恰好覆盖本步可见历史，不能平均各卡的归一化输出；这在精确算术下仍是同一个 Attention，不代表不同归约顺序在有限精度下逐位相同。与让 K/V 绕环相比，这个方案仍读取和保存所有历史，省的是反复跨慢链路搬运历史分片；新增的是 Query 分发、每步 collective 的启动与等待。[Tree Attention v1 的受限对照](https://arxiv.org/html/2408.04093v1#S6)使用单个 BF16 Attention block，不能替完整服务签收 TPOT。历史可放在单卡、跨卡消息太小而同步占主导，或大量 Query 可把 KV 搬运与计算重叠时，单卡分块或原有搬运路径仍应保留为对照。<!-- source-family:SF-2024-ARXIV-2408-04093 -->

低比特还会把单请求瓶颈从读权重推向同步，而不必等到权重全部进入缓存。多NUMA CPU把权重放在读取线程所属节点后，逐算子全局barrier仍会让快线程等待慢线程及节点leader；因此“没有跨节点reduction”并不保证更快。将head与FFN中间维按节点分开，可以用少量partial-sum reduction换取更局部的数据流和较少leader串行量化，但收益不能只归因于barrier数量：等待谁、每线程工作怎样分割，以及KV放置，都属于同一decode执行计划。

[同kernels的受限NUMA对照](https://arxiv.org/html/2610.28620v2#S5)通过增加global barrier和替换跨节点写入分别检查这些解释，显示barrier数只解释部分差距；等量本地rows为何仍出现晚到线程，作者尚未确定。证据限两代双socket Intel、最多四NUMA节点与指定Llama结构的单stream decode，既不包含prefill/batching，也不保证greedy逐token相同；小模型还可能主要读L3，共享机干扰影响绝对等待量。改分工、节点缓冲和归约都需计费并回归数值；多请求可充分摊薄开销、结构不兼容或净延迟无收益时，成熟runtime、较少线程和普通batching仍是合理路径。<!-- source-family:SF-2026-ARXIV-2610-28620 -->

## MoE 怎样改变 Decode 的执行形态

第 21 章说明 MoE 只激活部分 experts，第 40 章说明训练时 Expert Parallel 需要
token dispatch 与 All-to-All。这个模型契约会继续进入推理：每个 Decode
iteration 的 active tokens 先经 router 形成 expert assignments，再被发送到
持有目标 experts 的 ranks，执行较小的 expert GEMMs，最后合并回原 token
顺序。

```text
decode token states
-> router top-k assignments
-> expert dispatch / All-to-All
-> expert compute
-> combine outputs
```

单请求 Decode 的 token 数很少时，expert batch 可能过小，communication 和
launch overhead 更难摊薄；Continuous Batching 可以增加同轮 active tokens，
却也可能产生 expert load imbalance。MoE 降低的是每 token active parameter
compute，不自动降低权重驻留、跨 rank communication 或 TPOT。推理 runtime
可以重新选择 `TP/EP` layout，但不能改变 checkpoint 定义的 router 和 expert
语义。

历史很长时，单层的 Attention 和 FFN 也不必沿用同一种分片。Attention 在更多卡上重复少量投影，可以将占主导的历史 KV 沿序列切开；各卡局部求值后，用归一化统计量合并局部结果，不需要把历史 KV 搬到每张卡。到了输出投影与 FFN，同一组 GPU 再按权重或 experts 分工。[Helix 的分阶段分片](https://developer.nvidia.com/blog/asking-an-encyclopedia-sized-question-how-to-make-the-world-smarter-with-multi-million-token-real-time-inference/)的关键不是换节点或改 Attention 语义，而是两段访存压力分别选择布局。它与 Prefill/Decode 分池不同：代价是在一次 Decode 的每层内部重排数据并通信。厂商对 DeepSeek-R1 671B、假设百万 token 历史、Blackwell FP4 的结果是仿真；短历史、互联较弱或批内并行不足时，减少读取未必抵得上重复投影和通信，固定分片仍是合理基线。

<!-- source-family:SF-2025-NVIDIA-HELIX -->

## Depth 与 Session 都可以成为 Decode State

标准路径让一个请求按完整深度推进一个token；下面的分支分别改变深度进度、额外计算或跨输入的状态寿命。它们并不取消前面的条件依赖，而是要求runtime保存更多坐标，再决定本轮可以提交到哪里。

<!-- semantic-body-binding:SF-N-VIUM-MIXTURE-OF-EXITS-TRANSFORMER-FOR-ACCELERATED-EXACT-GENERATION:start -->
Early exit 通常减少每 token 计算却改变分布；mixture-of-exits 可以先让不同 token 在不同深度前进，再对需要的 token
补做 upper-layer compute，以保持目标 sampling contract。Runtime 由此同时调度 token × depth state。收益来自提高
有效并行度，代价是 deferred state、负载不均和硬件相关收益；补算或 exactness 条件不成立时回退完整深度。
<!-- semantic-body-binding:SF-N-VIUM-MIXTURE-OF-EXITS-TRANSFORMER-FOR-ACCELERATED-EXACT-GENERATION:end -->

如果不想在后续补算历史，跳整层就不能只看当前 token 能省多少。令 $E_t$ 为生成位置 $t$ 实际运行的层集合；对 $E_t$ 中每一层，所有可见的历史 token 都必须已写好该层自己的 KV。完整 Prefill 后，只要仍可见的 KV 保持有效且未被丢弃，让 $E_{t+1}\subseteq E_t$ 就能保证这一点。只保证层数减少并不够；新启用的层若缺少任何仍可见历史 token 的同层 KV，就仍须补算。[SkipDecode](https://arxiv.org/html/2307.02628v1#S2)保留固定低层和一段可收缩的上层后缀，随位置推进扩大中间跳层。采用同一计划且处于同一生成位置的请求可以合批，但这不等于不同进度可以任意合批。若重新启用已跳过的层而缺少历史 KV，须沿目标路径重放同一前缀，或切回这个前缀已有的完整目标路径状态，不能借用别层 KV。原实验的活跃层数和任务质量只支持这项计算—质量取舍，不等于实测吞吐或时延；要求原全深度输出合同的请求，应从一开始保留全深度。<!-- source-family:SF-2023-ARXIV-2307-02628 -->

若只想少算一部分 FFN，不必让 token 提前离开整个 layer 栈。[FFN-SkipLLM](https://arxiv.org/html/2404.03865v1#S3)保留开头的生成步和敏感层；之后在选定层区间，用已执行 FFN 的残差输入/输出相似度决定这个 token 后续哪些 FFN 可绕过。每层 attention 仍用本层输入写自己的 KV，不必拿别层状态补空位。但绕过 FFN 会改变更深层输入，所以后续 KV 不是原模型的数值快照，采样也不再保证等价。校准和分支调度要计入总成本，个别事实问答的近似保持不能代替长生成与真实 batch 回归；质量无法确认时保完整深度。<!-- source-family:SF-2024-ARXIV-2404-03865 -->

如果难点是同一 token 要等太多层，而不是某层太慢，还能选择**保留算子、改变它们读取的状态**。[CQIL](https://arxiv.org/html/2404.06709v1#S4)让一组选定层的 attention 共读组入口；给各 FFN 加回一部分组内 attention 输出，最后再把本组增量汇到残差。这保留部分信息流，却不恢复原先逐层进入非线性的组合，不能像 tensor parallel 那样把已验 checkpoint 的算式直接拆开。可并行的收益要与同步、更多设备及适配成本一起算；原作者对照只支持在其 LLaMA 配置中用质量换关键路径，不承诺等价、吞吐或服务尾时延。需精确行为或没有富余设备时，保串行层语义和已验的层内并行。<!-- source-family:SF-2024-ARXIV-2404-06709 -->

### Decode-only Compute Branch 仍必须尊重单一 KV Owner

某些额外计算只在 decode 阶段有价值，可以绕开 prefill 以降低总成本；但它不能暗中维护第二份不一致的历史状态。主模型 KV 或等价 recurrent state 应有唯一 owner，decode branch 只读取版本化快照并产出可验证的增量。这样保留 phase-specific 优化，同时避免 prefill/decode 分叉后出现无法解释的状态漂移。
<!-- source-family: arxiv:2608.12385v1; semantic-body-binding: decode-only-branch-single-state-owner -->

若同一任务允许多个推理分支协作，它们可以共读原前缀、各自追加生成状态；只有明确发布并进入另一分支的可见历史后，状态才影响对方。[Hogwild! Inference v1](https://arxiv.org/html/2504.06261v1#S3)让解码分支直接读取同伴已发布的 KV，并按该分支读到的位置重旋 Key；这只校正位置，不会重算旧表示。逐 token 可见更及时，也会读到未完成思路；等一个推理步骤再发布可减少干扰，却会把协作推迟。两种读视图都改变下一 token 的条件，不是相同 prefix 的缓存命中，也不继承原串行采样或确定性。QwQ-32B 的初步对照里，短预算下仅按步骤发布较弱，长推理里仅按 token 共享的效率又会掉；比较还要计所有分支的 forward、KV 读写和最后答案汇总，不从预算轴宣布墙钟或资源都更省。任务强依赖串行、可见性不稳定或全成本未过门时，保留单分支，或让独立采样只在答案层汇合。<!-- source-family:SF-2025-ARXIV-2504-06261 -->

### 持续输入先维护同一份增量历史

<!-- semantic-body-binding:SF-ATTENTION-ONCE-IS-ALL-YOU-NEED-EFFICIENT-STREAMING-INFERENCE-WITH-STATEF:start -->
持续输入若每次把全历史重新 Prefill，query latency 随 session 增长。Stateful session 可让 runtime 持久推进 KV，只对
新 observation 和 query 执行增量 attention；这要求 session identity、model revision、position、expiry、tenant 与
recovery 全部显式化。它减少重复 Prefill，却增加长寿命显存、stale state 和跨 turn 隔离风险；短会话、更新模型或
无法证明 cache lineage 时仍应重新 Prefill。
<!-- semantic-body-binding:SF-ATTENTION-ONCE-IS-ALL-YOU-NEED-EFFICIENT-STREAMING-INFERENCE-WITH-STATEF:end -->

### Stateful Session 把 History Advance 与 Query 分开

每次查询重放完整历史，计算随会话长度增长，却保持实现简单和状态可回收。持久 session KV 可以在新事件到来时提前 advance history，查询只追加短 query 并直接 decode，把历史 Prefill 移出查询关键路径；但完整 Attention 仍须让长度为 `|q|` 的新 query 与历史 K/V 交互，固定头维时这部分工作为 `O(|q|*T_r)`，后续每个输出 token 也仍读取历史 KV。持久会话本身不能推出与 context 长度无关的延迟；代价还包括 cache revision、权限、失效和恢复都成为长期状态。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13784 -->

预先 advance 可能对永不发生的查询浪费计算，模型或 prompt 更新也会使缓存失效。受限原型结果不代表生产 workload；session identity 不确定、缓存过期或恢复校验失败时，应回退重放原始 history，由原始事件日志保留真值。

### 可枚举动作可把推理从事件关键路径前移

交互式 decode 通常在 observation 到达后才规划动作；在短暂 GUI event 或严格 deadline 下，即使最终 action 正确，也可能因 reasoning 太晚而失败。若候选 action 可预枚举，可在空闲期生成 bounded policy tree，为每个 branch 绑定 observation guard、deadline、权限范围与 invalidation condition；事件发生后在线路径只做轻量匹配和已授权提交。

这不是通用的“预生成答案”。它用额外预计算、状态监测、tree invalidation 和误路由风险换低 decision latency，且预授权只能覆盖明确 effect boundary。开放 action space、环境快速漂移或 guard 无法可靠观测时，reactive decode 仍是必要分支；任何 guard 失败或树版本过期都应回退在线推理而非强行提交。

<!-- source-family:SF-2026-ARXIV-2607-28399 -->

### 如果已填的位置还能改写，该数哪一种进度？

[第24章的异步掩码生成](../part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#多给一轮计算改顺序还是重写已经填好的位置)给出一个反例。旧段尚在修订时，下一段已经可以沿分叉时的版本试填。运行时把共享前缀的分支组批、继承前瞻草稿，能减少调用；但旧段若改写，后段读到的缓存就可能过期，仍需刷新。于是最远试填位置、已经稳定的前缀、实际流出的文本必须分开数，不能把一次调用提前当作一次提前交付。

还有一种进度甚至不是整数。[逐位置步长的解码分支](https://arxiv.org/html/2606.29066v1#S3)从 mask 向量开始，令某位置的当前进度为 `t`、向量为 `x`，本轮最可能 token 的嵌入为 `e`。未完成时，速度是 `(e−x)/(1−t)`，策略给出的步长为剩余进度的 `a` 倍，即 `a(1−t)`，相乘后这一步只走 `a(e−x)`。预测改变时方向也可变。作者用置信统计和进度训练步长策略，还允许置信下跌时重改、优先固定高置信项；不能把这次混合更新当作追加一个已确定的 token。它要求模型能读懂中间向量。首版在两种 LLaDA、HumanEval 和 MBPP 上，四分之一步数预算优于同预算的掩码基线，却仍低于全预算对照；这不是四倍墙钟加速。若要求稳定逐字流出，又不能认证哪些位置不再变，就等完整结果或沿用串行自回归。

## TPOT 与 Decode Cadence

一次 Decode iteration 的 wall time 不一定等于请求的 token interval。请求可能因 priority、preemption、KV transfer 或资源不足跳过某轮。

沿用[第42章](./42-what-happens-during-inference.md#tpot)的可见时间戳：首个和最后一个可见输出之间的时间除以 `T_visible−1`，才是该请求的平均间隔（`T_visible>1`）。在前面的例子里，若只展示 `y1`、隐藏作为 EOS 的 `y2`，这次生成用了一个 Decode 步，客户端却没有第二枚 token 可计时。下式分解有两个相邻可见输出时的一个间隔；重叠阶段按关键路径计一次。

```text
one visible token interval
= scheduled execution time
 + waiting between eligible iterations
 + sampling / detokenization / streaming overhead
```

Engine kernel 变快若没有改变 queueing 与 eligibility，用户 TPOT 改善可能有限。

## 一个小规模调度例子

| Request | 历史长度 | 剩余上限 | 状态 |
| --- | ---: | ---: | --- |
| A | 100 | 2 | decoding |
| B | 1000 | 20 | decoding |
| C | 50 | 0 | finished |

本轮只应调度A、B，C退出active set并按生命周期释放KV。若每轮推进一个token，A至多再运行两轮就触及剩余上限，也可能更早遇到EOS或其它停止条件；空出的token/memory budget可以接纳新请求，不必等B结束。

假设两条历史独立，表中长度不含正在送入的 token。只跑 A 时，一个头读 100 个旧位置；一起跑 A、B 时，同一投影的权重可在两行间分摊，旧键值却要处理 `100+1000=1100` 个位置，另有两行当前项。若批末才一起返回，A 也得等 B。用假设时间算：单跑 A 一轮 4 ms，合跑一轮 6 ms，且每条每轮都交付一个 token、轮间无等待，批吞吐从 250 升到约 333 token/s，A 的下一次交付却慢了 2 ms。要判断是不是历史拖慢了它，先固定同批成员和调度规则，只把 B 的历史缩到 100，比较 Attention 读流量、轮时和 A 的可见间隔；若轮时没变，转查漏调度或流式缓冲。

Static batch 会让 A 的空位一直跟随 B；iteration-level scheduling 则在每轮重新形成 active batch。

## Decode 的结束条件

模型侧包括 EOS、stop token/sequence、最大输出长度和 grammar state 终止；系统侧包括 client cancellation、deadline、quota 和 worker/transfer failure。

结束条件必须与 sampling、detokenization 和 stream 一致。例如 stop string 可能跨 token boundary，系统不能只检查最后一个 token id。

### Output Length 是随机工作量，不是固定配置

长文本服务如果只看平均输出质量，会掩盖 output-length distribution 的波动：少数异常长响应可以占住 KV、推高 TPOT 尾部并拖慢同批请求。decode admission 因此需要同时估计期望长度与方差，并把 hard token budget、stop contract 和超限行为写入请求身份。logits-level mitigation 可以改变长度倾向，却也可能改变内容分布，不能替代服务侧预算。

收益是把不可控的生成尾部变成可观测、可调度的 workload；代价是截断风险、预测误差和更复杂的用户契约。当长度估计不可靠时，系统应回退到保守预算、分段生成或显式续写，而不是用平均值承诺 SLO。固定上限在短回答、严格协议输出中仍然是更简单的选择。

<!-- source-family:SF-LONG-FORM-LENGTH-VOLATILITY -->

### Structured Output 要在预算耗尽前证明可完成

先确定语法究竟约束哪一段。直接要求每个新 token 都是最终协议的合法前缀，适合只需选字段或枚举值的短任务；若模型需先产生中间步骤，这样也会阻止它写出用于后续计算的工作文本。[CRANE 的受限构造](https://arxiv.org/html/2502.09061v1#S3)用显式边界区分临时工作段与正式答案段，只在答案段施加任务语法。论文形式结果依赖模型计算能力和给定语法，不保证现有 checkpoint 一开开关就变强；实验也不能把合法语法等同于可编译或任务正确。服务端须另付生成长度、解析状态和结束检查的成本：边界没出现或被截断时，不把工作段提交给工具或下游；缺少语义验收或额外预算不合算时，保留全程约束或先生成后校验的已验分支。<!-- source-family:SF-2025-ARXIV-2502-09061 -->

<!-- semantic-body-binding:SF-TRUNCPROOF-A-GUARDRAIL-FOR-LLM-BASED-JSON-GENERATION-UNDER-TOKEN-LENGTH-:start -->
Grammar-constrained decoding检查当前一步是否合法，却不自动保证剩余Token预算足以闭合JSON。[TruncProof v1 §IV-A](https://arxiv.org/html/2605.13076v1#S4.SS1)还维护lexer余项与LL(1) parser栈，预计算词表Token通过终结符DFA的代价及非终结符的补全代价；对每个候选，把已用Token、完成当前余项与消解栈中剩余符号的代价一起检查，再生成mask。

关键是候选之后仍有预算内的可实现补全，而不只是某个乐观lower bound较小：任意下界未超预算本身不足以证明能完成。代价和mask必须对应同一tokenizer、grammar及终止约定；额外预计算、parser状态与较窄输出空间换来语法闭合，仍不证明schema语义或事实正确。无硬预算、自由文本或不支持的grammar时，普通constrained decode与后验校验仍是合理分支。
<!-- semantic-body-binding:SF-TRUNCPROOF-A-GUARDRAIL-FOR-LLM-BASED-JSON-GENERATION-UNDER-TOKEN-LENGTH-:end -->

### 约束生成还要维护Parser与未来支持

举个只有两条路的例子。下一枚只能选甲或乙，原概率各半；选甲后原模型能在预算内合法结束的概率为 1，选乙后却只有 0.1。只看当前合法性，甲乙仍各半；若从原模型生成的完整序列里只留合法结果，两路留下的质量是 0.5 和 0.05，甲应占 `10/11`。于是有了三个不同问题：谁能走、走下去能否按时闭合、怎样才能按原模型在合法结果中的比例取样。

CPU 维护 trie/parser、GPU 只计算 logits 的 constrained decoding 在词表小、beam 少时足够；beam、grammar 与候选集合扩大后，host round-trip 和候选 materialization 会进入每步 critical path。GPU-native 分支把 parser state、trie transition 与候选扩展合并到设备 kernel，但必须保持每个 beam 的独立状态、dead-end fallback 以及对 CPU reference 的等价检查。它用更高显存与实现复杂度换取更少同步，开放生成或小约束集仍适合旧路径。

不管 parser 放在什么设备上，先区分**语法怎么表示**和**允许什么输出**。有界重复若写成一串独立的可选项，一段相同输入可能对应多条解析路径；[llama.cpp 的一次转换修订](https://github.com/ggml-org/llama.cpp/commit/ab9a3240)先写必需前缀，再把后续重复嵌套为连续可选尾部，保留允许的计数而减少等价分支。但同一版本新增字符串长度约束、限制数字各段长度，改变的是接受域，不是同语言重排。验收分别比较旧新语法接受的输入、parser 资源及边界用例；差分和转换测试不证明任意 grammar 更快，也不保证 JSON 的业务含义。只有确认为表达变化且净收益成立才换 lowering；真正缩窄接受域时，调用方须显式验证兼容或保留旧配置。<!-- source-family:SF-2024-LLAMA-CPP-6555 -->

同一语法允许两个下一 token 时，若其中一路大多数后续会使输出无效，只按本步原概率归一就会给它过多权重。[Grammar-Aligned Decoding 的条件分布](https://arxiv.org/html/2405.21047v1#S2)要求把当前原 token 概率乘以给定新前缀时原模型最终合法终止的概率，再在候选间归一。目标条件事件必须有正概率，合法终止和输出上限按同一协议定义。[ASAp](https://arxiv.org/html/2405.21047v1#S3)以 1 作为尚未探索的合法前缀的未来概率上界，每次适配采样后沿前缀树用原 token 概率和 parser 判定收紧上界，再用更新的上界做下一轮重权。它在原文假设下以重复采样收敛，有限预算中仍可能偏离目标分布，合法输出的任务正确性还要另验。全样本推理、前缀树和 parser 更新计入成本，复用须绑定模型、prompt、tokenizer、语法和终止状态。只要求格式闭合或样本预算不足时，逐步 mask 仍是可用分支，其抽样分布要独立记录。 <!-- source-family:SF-2024-ARXIV-2405-21047 -->

约束生成还可以估计“当前候选之后仍能满足事件的概率”，而不只遮掉立即不合法的token。一个[受限lookahead分支](https://arxiv.org/html/2511.16054v1#S3)用LM的prefix hidden预测HMM latent-state prior，continuation的emission/transition则跨prefix共享，encoder与decoder可共同学习；这里fixed指共享参数，不是decoder从不训练。每步只运行一次prefix encoder，再用batched HMM forward同时评分全部next-token候选；给定HMM、约束/DFA和horizon的future backward信息可预计算。这样不必对V个候选各跑LM，也不必每prefix生成一套新HMM再重算backward，但encoder/词表、decoder、约束状态、剩余长度和缓存身份仍须共同保存，改变其中任何一项不能盲复用旧表。

HMM内对受支持事件的精确求和，不等于原LM的精确条件分布：实际用surrogate future probability重权原logits，按prefix重设prior及一次HMM更新的候选评分也不自动等于分别神经编码每个新prefix。有限DFA约束不覆盖任意语义安全，零支持/不可满足事件的归一与退路未完整给出，不在此补发100%保证。CommonGen的128beam/重排、VLM detox的外部分类器与Perspective代理各有预算和权限，毒性代理降低仍可伴fluency退步，模型revision口径不齐不拼同一配置；本v1不回填后版14%开销。蒸馏/encoder与HMM训练、状态/词表矩阵、约束与backward表、每token候选重权、beam及独立质量/安全回归全计费，缓存不等零推理或服务净速。事件支持、surrogate或质量费用不合时，保原LM、显式grammar/可靠约束检查与独立输出审核，不让tractable或exact名称代替真实任务和安全资格。
<!-- source-family:SF-2025-ARXIV-2511-16054 -->

不估计未来概率，也可以在完整候选上校正取样。逐步遮掉不能补成合法输出的 token 再归一，在合法支持和结束条件满足时可保证结果合法，却不等于按原模型在完整合法集合上取样。[DISC 的有限集合分支](https://arxiv.org/html/2504.09135v1#S3.SS1)先沿逐步 mask 生成一条候选，再把沿途每步保留的原模型概率质量相乘，作为整条候选的接受概率。每步合法支持完整且总合法质量为正时，接受的候选服从目标条件分布；达到尝试上限仍未接受，则用额外候选做重要性重采样，不能把有限预算的整体输出称为无偏。总合法质量小时，反复生成整条候选的成本会上升；GPU 并行前缀校验若只查 top-`M`，还可能遗漏低排名合法 token，不再满足完整支持。只要求格式合法或重采样成本不合时，逐步 mask 仍是合理路径，但要明确它采用不同的分布。
<!-- source-family:SF-2025-ARXIV-2504-09135 -->

如果部分约束在生成完成前就能可靠判定，还可以把未花掉的生成预算让给其他前缀，不必等完整候选都跑完才重排。[受限粒子解码](https://arxiv.org/html/2504.13139v1#S3.SS2) 用便宜的 parser 条件构造提议分布，按各扩展段的中间目标校正权重；子句具备所需信息时，再把延后才能评估的约束计入权重，并可在终点前重采样；例如有了 `FROM` 才能检查引用的表列。提议必须覆盖目标支持集，有限粒子仍会丢掉有用分支，语法合法也不等于执行正确。作者的 Spider 对照没有把重采样与完整候选加权的准确率区间分开，也没有证明全链净省。约束检查、粒子的实际生成、保留与复制都要计费；只需格式时，普通 mask 仍合适，约束只能在末端判定或粒子预算太小则可保留终局校正。<!-- source-family:SF-2025-ARXIV-2504-13139 -->

### 停止与恢复信号的执行边界

生成合法、预算足够和内容值得继续是不同判断。下面的信号只能提出停止、调整或恢复请求；服务策略还要核对输出是否已交付、协议能否闭合和剩余总预算。实验限制保留在各自机制旁，Review notes只补充来源与审阅边界。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-15070:start -->
#### Request-local Stop Sensor 不能取得最终停止权

固定 token budget 在请求难度稳定、停止条件可由 EOS 或协议边界表达时最简单；reasoning workload 的新约束是，继续生成可能只重复既有推理，却持续占用 KV、batch slot 和 deadline。Runtime 因而可以把 attention-state 或其他经过校准的中间信号当作 request-local sensor，在普通继续、提前退出、logit intervention 与受限 jump 之间提出切换，并把信号版本、阈值和已消耗预算写入 Decode state。最终停止权仍属于服务策略与输出协议，模型内部信号不能自行突破预算或宣称答案正确。

这条分支用减少无效 token 换取 monitor 开销、误停和分布漂移风险；作者实验只支持其受测 reasoning model、任务和干预方式，不证明 attention-state 是普适“思考完成”真值。信号离开校准分布、结构化输出尚未闭合或高风险答案仍需验证时，应回退 hard budget、标准 EOS 或显式 verifier；短回答与固定格式任务继续适合旧路径。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-15070:end -->

<a id="deepconf-trace-admission"></a>

先生成完整轨迹再按最低窗口置信度筛选时，可以用同一题的完整热身轨迹先定门并冻结。只要沿用同一评分和窗口规则，且只追加完整窗口，已见窗口的最小分数就不可能回升；一旦有窗口跌破门槛，就可结束这条已不可能入选的轨迹。[DeepConf 的受限对照](https://arxiv.org/html/2508.15260v1#S3.SS3) 把单轨迹停止与全局采样上限、最终投票共识分开。确定性只属于固定筛选规则，不属于正确性：高置信错误仍可入选，正确轨迹也可能提前被删。这道门不裁决答案，也不更改已交付输出；全局投票何时可停仍由[第 56 章](56-inference-scheduling.md#parallel-voting-的提前停止必须覆盖未完成-trace-的最坏移动)的调度层负责。热身、截断前缀、保留轨迹与校准回归都计费，受测题集仍有退步；门槛或评分漂移、稀有正确路径易丢失、或净成本未验时，退回完整采样、固定预算与独立核验。<!-- source-family:SF-2025-ARXIV-2508-15260 -->

重复告警也可以触发一次受限的继续生成，而不直接结束整份答案：在chunk边界读取与当前模型配套的hidden-state classifier，连续告警达到条件后截去指定尾段、附上恢复提示，再给continuation一份明确预算。[WordSaladChopper的受限分支](https://arxiv.org/html/2511.00536v1)提供这条detect—chop—regenerate路径，但训练标签来自embedding相似度及截点后的重标，不是每段语义无用的独立真值，更不证明模型自知。Runtime须共同保存delimiter/tokenizer、读出/阈值、长短chunk计数、精确截断点、已生成/已交付token与KV身份、恢复prompt及剩余总预算；异步告警还要处理在途token，已向客户端流出的内容不能假装未发生。分类器快于一步decode不等全链零开销，裁去的生成、hidden提取/同步、再prefill、恢复和独立质量验收都计费；有限任务仍有误停、准确率反退与恢复后再循环。信号、输出闭合或净收益不可靠时，保原decode、hard budget/EOS与显式验证，不让重复分数自行批准答案、无限再生或不可撤销的输出改写。<!-- source-family:SF-2025-ARXIV-2511-00536 -->

### Reflection Marker 只能提出局部 Decode 干预

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23074:start -->
固定采样策略在 reasoning path 稳定时最容易复算；当反思、回溯或确认类 marker 表示局部路径竞争发生变化时，可以把 marker type 与附近分支分数作为一次 logit-adjustment proposal。这个分支只改变下一步方向，最终是否启用仍由质量、长度与任务回归 Gate 决定，不能把“出现反思词”当作推理正确的证明。

状态感知干预可能减少无效延伸，也会引入 marker 误判、长度偏置和不同模型间的校准漂移。现有证据只支持作者披露的 marker、模型与 evaluation；类型未知、局部竞争不稳定或质量回归时，应回退原始 sampling policy，并保留未干预 trace 供诊断。arXiv:2605.23074v1
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23074:end -->

### 序贯退化监测只能提出回退

类似地，token log-probability 便宜，却不一定能检测量化或近似执行引起的 reasoning degeneration。序贯 monitor 可以对经校准的行为信号积累 evidence，并在越过阈值时回退高精度路径；monitor 只拥有切换 proposal，不拥有正确性真值。校准分布、false alarm budget 与检测延迟必须进入版本身份，否则一个漂亮的 e-CUSUM 曲线不能成为通用安全阈值。

<!-- source-family:SF-2026-ARXIV-2607-10044 -->
<!-- source-family:SF-2026-ARXIV-2607-11317 -->

## 常见优化分别改了什么

| 优化 | 主要改变 |
| --- | --- |
| Quantization | 降低 weights/KV bytes，可能增加转换或精度风险 |
| Continuous Batching | 提高跨请求 weight reuse |
| PagedAttention | 改善 KV allocation 与并发容量 |
| Speculative Decoding | 一次 target verification 有机会推进多个 tokens；草稿首项即被拒时可能只推进一个 |
| Prefix Cache | 跳过重复 prefix 的部分 Prefill |
| PD Disaggregation | 隔离 Prefill 对 Decode cadence 的干扰 |

它们都没有否定 autoregressive dependency，而是在计算、memory 或 scheduling 层改变执行方式。

## 工程观测

只监控 GPU utilization 不足以判断 Decode，还需观察：

- iteration latency 与 scheduled tokens。
- active / waiting requests。
- 每请求历史长度分布。
- KV utilization、allocation failure、preemption。
- TPOT P50/P95/P99。
- tokens/s 与满足 TPOT SLO 的 goodput。
- sampling、detokenization 和 stream queue latency。

高 utilization 可能来自一个长 iteration；如果它阻塞大量请求，系统仍可能交付较差的 tail latency。

## 端侧 Decode 的测量边界

服务器上常把更长 Context 或更大 KV 直接等同于更高 Decode latency；端侧 backend 却可能在不同长度跨过 kernel、tiling、memory mapping 或 accelerator fallback 的执行区间，延迟因而不是单调函数。测量工具本身还可能改变线程调度、缓存或功耗状态。可复现合同必须同时冻结 device/OS、backend、模型与量化、输入输出长度、batch/concurrency、warmup、功耗状态和 instrumentation mode，并报告 regime transition，而不只给一个平均 TPOT。

更完整的 contract 提高了定位能力，却增加实验矩阵和设备依赖；论文里的单设备曲线不能外推到其他 SoC、runtime 或热状态。服务端 workload 稳定且 profiler 干扰可忽略时，传统 latency sweep 仍然合理。[受限证据：arXiv:2605.08913v1]

<!-- source-family:SF-2026-ARXIV-2605-08913 -->

### 端侧融合必须围绕真实 Tile / Dataflow Contract

把量化 GEMM、GEMV、反量化与 layout conversion 作为一串通用 kernel，在算子覆盖面优先、shape 稳定时最容易维护；端侧 NPU 的 tile、片上存储和数据流约束更强后，逐算子往返和重复布局转换可能反而成为 Decode 主成本。此时可以围绕目标 NPU 的 tile contract 融合混合精度算子，让中间值尽量留在片上，并把量化格式、tile shape、layout 与 fallback kernel 一起编入 execution identity。

这条分支减少 launch 与搬运，却以平台专用代码、受限 shape、量化误差复验和更大的编译/运行时测试矩阵为代价；模型级正确性仍由完整推理回归拥有，kernel library 不能凭局部吞吐越权提交模型结果。目标算子或 shape 不受支持、热状态变化、量化质量未过 Gate 时，应回退通用 kernel 或更高精度路径。`arXiv:2606.11357v1` 只支持作者在所列 AMD NPU、模型和 workload 上的 TileFuse 机制与实验，不构成跨 SoC 或生产 SLO 保证。

<!-- source-family:SF-2026-ARXIV-2606-11357 -->

## 本章在知识树中的位置

```text
Prefill
-> initial KV state
-> repeated Decode iterations
-> logits / sampling
-> commit the input position's KV and the selected next token
-> finish or reschedule
```

本章承接第43章的 Prefill 输出，并把“逐 token 推进”交给第45章解释其核心状态。第46章将解决不同长度请求如何共享 GPU。

同轮两项提交不是对同一个新 token 同时做两件事：`y1` 写 KV，`y2` 被选中；只有下一轮实际消费 `y2`，才会计算其 KV。[第45章](./45-why-kv-cache-speeds-up.md)将以这条状态边界核对多请求的容量与回收。

## 从机制演进到系统设计

Decode 从逐 token kernel loop 演进成长期驻留的状态推进器后，故障恢复也从重启整个服务下沉到 token/KV/checkpoint boundary。Persistent kernel 或 JIT checkpoint 可以减少 launch 和恢复成本，但必须记录最后已提交 token、KV revision 与外部 stream effect，避免恢复后重复输出或重复副作用。

以本章的 `y1` 为例。它已经流给客户端，设备却在计算 `KV(y1)` 时失效。若最后一致的快照止于 `[a,b,c]`，而独立的提交记录确认了 `y1` 的身份和交付进度，恢复时应把原来的 `y1` 作为输入再算一次，不重新抽样，也不再发送一次。仅有一页看起来已经写满的 K/V，既不能证明所有层都算完，也不能证明客户端看到了哪一项。

[Concordia 首版](https://arxiv.org/html/2606.23521v1#S3)解决的是其中的设备状态恢复。在参与者进度一致的通信边界，常驻执行器触发针对已登记区域编译的处理程序。能从分配器知道哪些块改过，就沿提示找；否则在 GPU 上与影子副本比较，只把变化页和版本等信息追加到主机可见日志，最后写提交标记。重放从基准快照开始，丢弃没有标记的尾段。省的是整区回传给 CPU 再比较的流量，仍须支付扫描、影子显存、日志整理与同步成本。

[§5 的三组实验](https://arxiv.org/html/2606.23521v1#S5)不能互相代替：表 5 每次只改一个 4 KB 页；Qwen3-0.6B 的 50 token 实验在预热后报告零脏页，不能用来证明每步 KV 变化都已捕获；RTX PRO 6000 与 RTX 5090 经 PCIe 做真实 AllReduce 时，四层十步的更新是模拟的，日志在主机 DRAM。设备失效而日志仍在，与主机也失效是两种条件；上述对照没有证明跨主机容灾、客户端只收一次或快于已捕获的 Decode 图。

更细恢复粒度换来 device-resident metadata、checkpoint overhead 和更复杂的 communicator failure handling。状态无法证明一致或客户端已观察的输出不可撤销时，应回退请求级重算或终止，而不是猜测续跑。短请求和低故障率 workload 仍可能不值得承担持续 checkpoint 成本。

## 自检问题

1. Autoregressive factorization 为什么造成真实时间依赖？
2. Decode 的 logical shape 与 Prefill 有何不同？
3. KV Cache 消除了哪些 work，又保留了什么？
4. 为什么单请求 Decode 常难以充分复用 weights？
5. 增大 active batch 为什么可能同时提升吞吐并恶化 TPOT？
6. Iteration latency 为什么不必然等于请求 TPOT？
7. Speculative Decoding 是否消除了 autoregressive dependency？
8. Decode runner 为什么必须同时携带 `position`、`context_len` 与 `block_table`？
9. 为什么 sampled token 只能在本轮 KV progress 提交后成为下一轮输入？

## 小结

Decode 把模型推理变成持续的状态推进问题。每个请求内部必须按 token 顺序执行，但多个请求可以共享每轮模型执行。性能不只取决于 kernel，还取决于谁进入这一轮、携带多长历史以及何时再次获得资格。

下一章聚焦最重要的持久状态：KV Cache 为什么正确、节省了什么，以及它怎样把计算优化转化为显存管理问题。

## Review notes

- [SkipDecode v1](https://arxiv.org/html/2307.02628v1#S2)，[Daily 2023-07-08 独立写后](../../papers/2023/07/_sources/daily-20230708/INDEPENDENT_REVIEW.md#ch44-格式差额复核)。只采用有有效同层历史 KV 时的嵌套执行层条件，不采等价生成、任意合批或服务性能结论。

- `SF-2025-ARXIV-2508-15260` — Daily 2025-08-23（窗 08-22 BJT），[正文](#deepconf-trace-admission)；[DeepConf v1 §3.3](https://arxiv.org/html/2508.15260v1#S3.SS3)、[表 2](https://arxiv.org/html/2508.15260v1#S4.T2)。只采同题冻结门与最低完整窗口的单轨迹筛选；HMMT25 反侧和已生成 token 全费保留，不授正确性、全局停票或服务 SLO。未核实现或复现。[独立 PRE](../../papers/2025/08/_sources/daily-20250823/INDEPENDENT_BOOKS_PRE_20261123.md)及[非作者实际 POST](../../papers/2025/08/_sources/daily-20250823/INDEPENDENT_EVIDENCE_POST_20261123.md)通过，非日级验收。

- `SF-2025-NVIDIA-HELIX`：Daily 2025-07-09，NVIDIA 技术博客 2025-07-08 BJT，精确近窗存档与 Figure 4。2+2+2=6，采用同一 GPU 池在 Attention、FFN 阶段的分片差额；不采用生产倍率，不用博文倒推同版论文首公开。写前及实际写后状态见[当日交接](../../papers/2025/07/_sources/daily-20250709/AUTHOR_HANDOFF_20261122.md)。

- `SF-2025-ARXIV-2511-16054` — Daily2025-11-22补Nov21；exact-v1，2+2+2=6；sole R79实际§2–5/Eq1–8/T2–3/A–C/T4必要与安全/精确权限层完整实际采用，writer另核§3.p1–3/3.1/3.2.2形成消费。仅prefix prior/共享HMM/batched candidates与backward缓存gap深入，保surrogate非base exact、零支持/不可满足未齐、toxicity-v-fluency/预算与全费；不回填v2 14%或授通用安全/复现。

- `SF-2026-ARXIV-2610-28620` — Daily2026-10-22，[exact-v2](https://arxiv.org/html/2610.28620v2)§3–7/Table2–5/Fig6–8；v2只软件名格式，不另计重要修订。2+2+2=6，具体NUMA同步与分工差额深入；保leader量化、late-thread根因未明、KV公平baseline、小模型L3/共享机干扰及greedy非bitexact，不采普遍加速。作者E1/B1.1、reader R17/19 Source/owner/PRE通过；实际写后另见当日REVIEW，未核部署或复现。

- `SF-2026-ARXIV-2604-00028` — [v1](https://arxiv.org/html/2604.00028v1) §2～5/Table1，2+1+2=5，具体decode shape guard深入；LQ=1、C++nblk4/LK512、batch1/HKV1or2低tile split3，≤384与饱和保原。H100 BF16 CUDAgraph交错A/B，precomputed metadata约1.21/1.24×，全路径约1～1.05×，非通用short-context或TPOT/SLO。未核代码、合并或复现。

本轮补齐 autoregressive factorization、logical shapes、TPOT 时间边界和 batch 小例子，并明确“Decode memory-bound”是由 workload 与 arithmetic intensity 决定的工程判断。

2026-07-30 增补 nano-vLLM Decode step，把 `last_token`、position、context
length、block table、slot mapping 与 sequence/KV state commit 串成完整闭环，并将
CUDA Graph 保留为该实现的 execution optimization，而非 Decode 语义。

Primary-source entry points：

- Orca: https://www.usenix.org/conference/osdi22/presentation/yu
- DistServe: https://arxiv.org/abs/2401.09670
- Speculative Decoding: https://arxiv.org/abs/2211.17192
- nano-vLLM Decode preparation and CUDA Graph path:
  https://github.com/GeeeekExplorer/nano-vllm/blob/main/nanovllm/engine/model_runner.py
- nano-vLLM Decode scheduling, completion and KV release:
  https://github.com/GeeeekExplorer/nano-vllm/blob/main/nanovllm/engine/scheduler.py
- nano-vLLM sequence progress:
  https://github.com/GeeeekExplorer/nano-vllm/blob/main/nanovllm/engine/sequence.py

### Daily integration evidence trace

#### Source-specific exact-v1 Review notes

- SF-2026-ARXIV-2606-29066 — primary arXiv:2606.29066v1; exact-v1 URL=https://arxiv.org/html/2606.29066v1; Method=https://arxiv.org/html/2606.29066v1 — §Training objective; 4 Training; 4.2 Step-Size Policy Training; Evaluation=https://arxiv.org/html/2606.29066v1 — §5 Experiments; 5.3 Code Generation Evaluation; Setup; Non-proof=https://arxiv.org/html/2606.29066v1 — §7 Conclusion; Limitations.；该 exact-v1 只证明论文所述 workload、model/runtime 与 evaluator 范围内的结果，未证明跨模型族、硬件、数据分布、未测 failure mode 或生产 SLO 的普遍成立。。

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-23521` — primary `arXiv:2606.23521v1`; Method=`arXiv:2606.23521v1 — §3. Design; §Host-mapped memory.; §4.3. Optional Cross-Architecture Execution and GPU-Initiated Networking`; Evaluation=`arXiv:2606.23521v1 — §2.4. Motivating Experiment: Host-Side Dirty Detection; §5. Evaluation`; non-proof=`arXiv:2606.23521v1 — §7. Discussion; §7.5. Limitations and Future Work; §8. Conclusion`; fallback=该 family 的 failure pressure 是：Losing this state after a GPU or communicator failure can discard minutes to hours of work, yet existing recovery mechanisms either restart the whole serving stack or require application-specific checkpoint logic inside every attention and runtime component. 披露的 evaluation signal 是：The persistent kernel consumes a lock-free ring buffer of compute, checkpoint, append-log, and recovery tasks, so the same always-on executor triggers dirty-page detection, stages deltas, and appends committed records to a CPU-visible log in CXL memory or host DRAM. 证据只支持 exact-v1 在披露 workload/model/hardware 范围内的机制与结果，不证明生产尾部、未测分布或形式安全；前提、identity 或预算越界时停止新路径，回退到该 owner 已验证的旧路径并保留失败回执。旧路径在其原约束成立时继续共存。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-08411:start -->
- `SF-2026-ARXIV-2606-08411` — Daily `2026-06-08`；primary `arXiv:2606.08411v1`；Books review `books-review:SF-2026-ARXIV-2606-08411`。

  **已吸收的语义增量：** AsyncLane 用 lane tree 把 DLM 的 prefix refinement 与 frontier advancement 解耦，并以 shared-prefix batching、lookahead reuse 与 cache refresh 管理异步依赖。
<!-- daily-books-trace:SF-2026-ARXIV-2606-08411:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15070:start -->
- `SF-2026-ARXIV-2606-15070` — Daily `2026-06-14`；primary `arXiv:2606.15070v1`；Books review `books-review:SF-2026-ARXIV-2606-15070`。

  **已吸收的语义增量：** 用 attention-state 判断推理是否收敛，再在 exit、logit injection 与 jump intervention 之间切换，把 overthinking 从固定 token budget 演进为 request-local control。
<!-- daily-books-trace:SF-2026-ARXIV-2606-15070:end -->

- `SF-2025-ARXIV-2511-00536` — Daily2025-11-05补Nov04BJT；[WordSaladChopper exact-v1](https://arxiv.org/html/2511.00536v1)§2–4/T2–8/Limitations/B–D/F/H–I必要，2+1+2=5，仅连续告警→截尾→受限regen的decode state差额深入。保派生重标非语义真值、符号/箭头不齐、长短streak、错误截断/准确率反退、异步时序及.4%估算/全费，不采自知/无损或零服务开销。未核全G/J/像素/代码/复现；完整PRE/SAVE/fullselfread/sole实际POST仅本日canonical后到事实，本注不预签。
