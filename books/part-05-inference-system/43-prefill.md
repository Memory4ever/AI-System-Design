# 第43章 Prefill

**Knowledge Tree:** Part V Inference System：为什么推理是 AI Infra 的核心战场
**Stable Knowledge Node ID:** `INFER-PREFILL`
**Legacy Chapter:** Ch39
**Status:** 本版定稿

**Roadmap Intent:** Prompt 阶段一次性处理上下文，计算密集、可并行度高。

## 本章要回答的问题

第42章把请求描述为带有 token progress 和 KV ownership 的状态机。本章进入它的第一次模型执行：请求变成 token ids 后，为什么不能直接进入逐 token 输出？Prefill 究竟计算了什么、写入了什么状态？为什么它常被概括为 compute-intensive，却不能在所有模型、长度和硬件上机械地称为 compute-bound？长 prompt 又为什么会伤害正在 Decode 的请求？

本章的核心判断是：**Prefill 将整段 prompt 映射为第一个 next-token distribution 和逐层 KV state；它利用 token 维度并行换取高 GPU efficiency，但工作量、显存峰值和调度占用会随 prompt 长度快速增长。**

本章使用 `B` 表示 sequence batch size，`T_p` 表示 prompt length，`d_model` 表示 hidden dimension，`L` 表示层数，`H_kv` 与 `d_h` 表示 KV heads 和 head dimension。

## 如果逐个 Token 读 Prompt

最直接的办法是像 Decode 一样，从 prompt 第一个 token 开始逐个运行模型。它在语义上可行；在输入逐步到达、或只想复用一条最简单的执行路径时，也容易维护正确的历史状态。但 prompt 已完整到达时，这种做法浪费了 causal attention 已知的并行性。

训练阶段已经能在 causal mask 下同时计算所有位置：位置 `t` 不读取未来 token，但不同位置的矩阵运算仍可一起执行。Prefill 复用了这条结构，把 `T_p` 个已知 tokens 一次送入模型。

这里的并行不是取消依赖，而是把依赖限制在同一层的可见输入上。以单个 head 为例，令 `X` 为该层输入，`Q=XW_Q`、`K=XW_K`、`V=XW_V`；把未来位置遮成负无穷后：

\[
A_{ij}=\operatorname{softmax}_{j}\!\left(\frac{q_i k_j^\top}{\sqrt{d_h}}+M_{ij}\right),
\qquad M_{ij}=\begin{cases}0,&j\le i\\-\infty,&j>i,\end{cases}
\qquad o_i=\sum_{j\le i}A_{ij}v_j.
\]

本层全部 `X` 已由上一层产生，因此可同时计算全部 `q_i` 及其允许读取的 K/V；不需要等位置 `i-1` 在本层产生输出才开始位置 `i`。模型层之间仍须依次推进。第44章面对的则是尚未采样出来的输入 token，不能复用这个已知输入前提。

```text
input ids        [B, T_p]
-> embedding     [B, T_p, d_model]
-> L layers      [B, T_p, d_model]
-> final logits  [B, T_p, V]
```

Serving 通常只需要最后一个 prompt position 的 next-token logits，但每一层、每个 prompt position 的 K/V 都要为后续 Decode 保留。

图中的 `[B,T_p,V]` 表示完整逻辑读出；生成服务可以只对最后位置执行最终 vocabulary projection，而不是一定物化整张 logits。它不能据此略去中间位置的层内表示：后面的层仍要由这些表示形成历史 K/V。

## Prefill 的两个输出

最后一个位置的 logits `[B,V]` 经过第20章的 sampling policy 得到第一个 output token。第一个 token 可见前经历的主要模型计算正是 Prefill。

每层还要写入：

```text
K_l, V_l: [B, H_kv, T_p, d_h]
```

物理 layout 可能因 kernel 和 runtime 不同而变化，但逻辑维度必须一致。Prefill 结束后，request 从“拥有 prompt ids”升级为“拥有可继续 Decode 的 position 与 KV history”。

## 一个 Shape 小例子

设：

```text
B       = 2
T_p     = 4
d_model = 8
H_kv    = 2
d_h     = 4
```

输入 hidden states 是 `[2,4,8]`。某一层产生的 K 和 V 各为 `[2,2,4,4]`。Prefill 完成后，每个请求拥有 4 个历史 positions 的 K/V；Decode 第一轮只需为新 token 计算一个 position，并读取这 4 个 positions。

更具体地说，Prefill 用第4个 prompt position 的 logits 采样出 `y_1`，此时缓存还没有 `y_1` 的 K/V；下一轮把 `y_1` 送入模型，才形成它的 K/V 并预测 `y_2`。因此“首个 token 已输出”和“首个生成 token 已被模型消费”不是同一状态边界。这也解释了为何中间 prompt chunk 不应提交生成输出。

Batch 中 prompt 长度不同时，padding 会做无效工作；packing 或 ragged/paged representation 能减少浪费，却提高 kernel 与 metadata 复杂度。把第42章的 `[a,b,c]` 拆成 `[a,b]` 和 `[c]`，第一块可先把历史交给第二块，但不能把 `b` 的 logits 提交为第一个生成 token：`c` 是已经给定的输入。当多个请求竞争时间时，拆块的收益是早一点重新取得调度机会，不是在同一个 causal attention 里删除本来合法的连接。

反过来，若 `[a,b,c]` 的每层 K/V 都命中，能立即采样吗？最后一层的 K/V 来自该层的输入，采样却要读 `c` 经过该层 Attention、残差和 FFN 之后的输出。只存 K/V 就还缺这次读出。一个精确做法是只把 `[a,b]` 当作已消费前缀，在原位置重跑 `c`：每层读前两项和当前项，不能让旧的 `c` 再多占一个可见位置，也不能覆盖别人正在共享的槽。若另存了可直接送入词表投影的末行，就只差投影；若连原始 logits 也保存了，才可直接按本次策略采样。三条路径得到的是同一位置的预测，缓存命中数却不能告诉你还要做多少计算。

## 计算量从哪里来

忽略常数和不同 Attention 变体，一层 dense Transformer 的主要工作可粗略拆为：

```text
linear / MLP projections: O(B * T_p * d_model^2)
prompt self-attention:    O(B * T_p^2 * d_model)
```

短到中等 context 下，大模型的 projection 与 MLP 可能占主要 FLOPs；`T_p` 很长时，Attention 的二次项变得重要。FlashAttention 降低中间矩阵对 HBM 的 IO，并不把 exact full Attention 的数学计算改成线性。

第一个量级来自把 `B*T_p` 行 hidden states 与权重矩阵相乘；第二个来自每个 query 与可见 keys 打分，再把 attention weights 乘 V。Causal mask 将 token pairs 减为约一半，但不改变二次阶数。相同权重可以被多行 token 共同复用，正是 Prefill 比单请求单-token Decode 更容易形成高算术强度的原因；这并不消除写入初始 KV、读取权重或跨设备通信的成本。

因此“Prefill 是 compute-bound”是一条 workload-dependent heuristic。它通常比单-token Decode 拥有更大的矩阵维度和更高 data reuse，更容易利用 GPU compute；是否真正达到 compute roofline，还取决于模型、kernel、precision、`T_p`、batch、通信和硬件。

## TTFT 不等于 Prefill Kernel Time

```text
TTFT
= frontend + queueing + tokenization + admission
 + Prefill execution
 + first-token sampling + first stream delivery
```

这里和[第42章的客户端可见时间](./42-what-happens-during-inference.md#ttft)使用同一观察边界；相加的是关键路径上互不重叠的区间，不把重叠执行或传输的耗时各加一次。

优化 Prefill kernel 只减少其中一项。若请求仍在 queue 中等待 KV blocks，用户 TTFT 不会按 kernel 加速比例下降。反过来，prefix cache hit 可能跳过部分 Prefill work，即使模型 kernel 没有变化。

## 长 Prompt 为什么会干扰 Decode

Prefill 往往以较大 token block 占用 GPU。若同一 worker 同时承载延迟敏感的 Decode iterations，一个超长 prompt 可能延后后续 Decode step，造成 TPOT 抖动。

朴素方案是让 Prefill 一次跑完整 prompt，优点是大矩阵效率高，缺点是 scheduler 无法在中间插入 urgent Decode work。

### Chunked Prefill

Chunked Prefill 把 prompt 分成多个 token chunks：

```text
T_p = c_1 + c_2 + ... + c_n
```

每个 iteration 只调度部分 prompt tokens，使 scheduler 可以在 chunks 之间安排 Decode。它减少 head-of-line blocking，却带来更多调度边界、较小矩阵、复杂的 KV reservation，并可能增加单请求 TTFT。

所以 chunk size 是 throughput、TTFT 和 TPOT interference 之间的 policy，不是越小越公平。

假设当前 chunk 有 `c` 个新 token，前面已有 `P` 个位置；单个 causal head 的有效 query-key pairs 为 `c*P + c*(c+1)/2`。例如 4-token prompt 分成两个 2-token chunks，前块处理3对、后块处理7对，总计仍为10对，等于完整 causal Prefill。Chunking 改变占用时间粒度与瞬时工作集，不凭空删除完整 attention 的数学工作。

但如果显存上限不够给每条请求留完整历史，只切块仍会在最后接近全长 KV。可以在两块间改变可见历史：[Batch-Max 的受限实现](https://arxiv.org/html/2412.05693v1#S3)先填到每个样本、每个 head 的 KV 容量上限；需要处理下一批新 token 时，先淘汰一批旧位置，再用保留 KV 计算下一块。位置仍按原序列编号，淘汰依据只看已有查询的统计，不能看见尚未计算的 prompt 后段。这与先完整 Prefill、直到 Decode 才淘汰不同：它降低构建阶段的驻留量，可以容纳更多并行样本，但后段 Prefill 本身就已是近似，被删位置之后仍可能有用。

应在固定任务上同时比较峰值 KV、批量、整段吞吐和质量；不能用替换前后不同 batch 的吞吐推论同请求路径已更快。挑选与搬移、同步 padding 及后续 Decode 同样计费。原文的受测摘要结果和另一长文 QA 不授普适质量；若后段必须完整回读、淘汰点无法可靠选或在线延迟更重要，保留精确 chunking/完整先构建，或用 offload 承担容量压力。<!-- source-family:SF-2024-ARXIV-2412-05693 -->

为什么不在每个输入块算完时就压缩它？假设有三块输入，最后一块才提出问题，决定第一块里的哪一句有用。过早删除第一块的键和值，最后一块就失去了供选择的对象。若等整网算完再选，又得让许多层的完整历史同时留在显存里。

可以交换两重循环。原来拿一块输入走完所有层，再拿下一块；现在留在同一层，按因果顺序走完三块。最后一块算完，这一层就有了全篇的选择依据，也为下一层的每个位置算好了隐藏状态。此时只打包本层为后续生成选中的 K/V，把整段隐藏状态交给下一层。这样改变的是完整历史**同时驻留的层数**，没有让前面的 token 看到未来。[受限构建分支](https://arxiv.org/html/2610.24499v1#S4)还用两遍分块评分避免完整query×prefix临时矩阵；当前层的完整 K/V 和跨层传递的整段隐藏状态仍随长度线性增长。

相同的选择器与预算不证明压缩本身无损，精确算术下的causal路径等价也不替代真实kernel数值检查。多次dispatch、bridge读写、两遍评分、gather和层间同步都计费，较低构建峰值仍可增加TTFT；单请求首token可行更不等多请求或长输出SLO。预算宽裕、延迟更紧或selector不支持层末接口时，原token-major chunked/full prefill与显式offload仍合理。<!-- source-family:SF-2026-ARXIV-2610-24499 -->

#### 等长 Chunk 也不代表等量工作

固定 token 数切块便于实现和容量记账，但同一 prompt 的后续 chunk 会访问更长的前缀 KV；同样的
`q_len` 因 `k_len` 增长而承担更多 Attention 工作。这里有两个不同的切分轴：chunk 切 token，pipeline
stage 切模型层；每个 chunk 都要经过全部模型层，而不是一个 chunk 对应一个 stage。

动态改变 chunk 大小可以均衡工作量，却可能增加小算子和调度边界。另一条实验性分支保持等长 chunk，
把模型层分成四个 virtual stages，首尾放在同一物理 rank，中间两个放在另一个 rank。每个 chunk 的路径是：

```text
Ck: s0(pp0) → s1(pp1) → s2(pp1) → s3(pp0)
```

当 Attention 主导、各 chunk 的 stage 耗时近似线性增长时，中间 chunk 的两个中段可与前一 chunk 的出口、
后一 chunk 的入口近似配平。异步变体只在所需 prefix KV 就绪后重排操作以重叠通信，不在运行时迁移模型层；
跨请求 packing 则用下一请求的开头填当前请求的 drain bubble，不意味着请求间共享历史 KV。

收益换来更复杂的依赖、双向通信和在途 batch 管理。若耗时增长不再近似线性，仍会出现 bubble；短 prompt、
原流水已均衡时，传统 CPP 仍是简单基线，动态 chunk 也仍是另一条均衡分支。该案例不改变 causal Attention
语义，作者配置中的收益不能外推成通用并行训练结论。

如果只做 Prefill 且不留跨请求缓存，某个 stage 处理完最后一块、所有消费者都已读毕，就能释放本请求的局部 KV。于是前段快写满时，后段可能还有空间；等后段写满，前段又可能已开始下一请求。单看总容量会漏掉这一错峰。[MOCAP 的做法](https://arxiv.org/html/2606.22968v1#S4)是把相隔半条流水线的 stage 固定配对、物理相邻放置，让压力大的一方把部分 KV 暂存到另一方。这样不必随热点重配、反复搬家，但读回时对方也要花时间响应，可能耽误自己的计算。因而先按前缀增长估算各块的计算时间，再扰动块边界，把远端阻塞与可容纳的 batch 一起算进请求时延。

[原文 §5](https://arxiv.org/html/2606.22968v1#S5)在 4×4 晶圆级芯片、片间带宽 5 TB/s 的设定下，用基于 ASTRA-sim 2.0 的事件仿真在 70B～405B 模型上将这一方案与 GPipe、Terapipe 比较。较少的大块给错峰借用留下更多空间，却会延长流水线填充；序列增长时，读回开销也会侵蚀收益。含排队的平均时延不能当作 GPU 实测尾延迟。若还要为 Decode 保留整段历史，先重新核实哪些空间确实能借；没有错峰或链路太慢，就保留本地 KV 和普通切块。

## Batch Prefill 的权衡

将多个 prompts 合并能提高 GPU utilization，但等待凑 batch 会增加 queueing。长度差异还会造成 padding 或不规则 shape。

Runtime 可以按长度分桶、使用 token budget、chunk prompts 或将 Prefill 与 Decode 混合调度。它们都在回答同一问题：本轮处理多少新 prompt tokens，才能不牺牲过多 Decode cadence？

初读可以跳到[工程验证](#工程验证)，把同一个 prompt 的语义与时延两笔账算清，再接 Decode。后文的源码、MoE placement、稀疏访问和丢弃历史用于解释特定条件下的替代机制，不是一个普通 Prefill 必须经过的步骤。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-02960:start -->
MoE Prefill 还增加了一个 placement 分支。最直接的方案让 token activation 通过 all-to-all 到固定 expert placement；它在 batch 小、expert weight 很大或链路足够快时最清楚。长 Prompt 与大 batch 会拉长每个 expert 的计算窗口，此时可以反过来异步 all-gather 本轮需要的 expert weights，让 token 留在本地计算，以消除 activation dispatch 的冗余交换。

```text
prefill batch + routed expert demand
→ predict active expert-weight working set
→ asynchronously gather weights under the compute window
→ execute local expert work
→ fall back to activation dispatch on miss or drift
```

这不是普遍替代：weight transfer 的固定成本必须被足够长的 Prefill compute 隐藏，路由分布、batch arrival 和可用带宽共同决定 saturation threshold。错误预测会复制无用 weights，突发流量还可能同时放大显存与网络压力；Decode、小 batch、低带宽或路由漂移强时，固定 expert placement 与 activation all-to-all 仍更稳定。该阈值属于 scheduler/runtime state，不能从单次离线吞吐直接写成部署常数。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-02960:end -->

## nano-vLLM：Prefill 不是“总把完整 Prompt 再跑一遍”

nano-vLLM 的 `prepare_prefill()` 把逻辑定义具体化。对每个 sequence，它先计算：

```text
start    = num_cached_tokens
q_len    = num_scheduled_tokens
end      = start + q_len
k_len    = end

input_ids = token_ids[start:end]
positions = [start, ..., end-1]
```

这里 `q_len` 表示本轮真正需要计算的新 Query 数，`k_len` 表示这些 Query 可见的
累计历史长度。没有 cache hit 且不分块时，`start=0`、`q_len=k_len=T_p`；有 prefix
hit 或前一轮已经完成一个 Prefill chunk 时，runner 只输入 `[start,end)` 的新
tokens，却通过 block table 读取 `[0,start)` 的已有 K/V。

随后，scheduler 与 runner 共同完成三件事：

1. `BlockManager` 先为逻辑 token blocks 找到可复用 prefix 或分配 physical
   blocks，并把已命中的完整 blocks 计入 `num_cached_tokens`。
2. Runner 为新 tokens 构造 `cu_seqlens_q`、`cu_seqlens_k`、positions 与
   `slot_mapping`；前两者描述 ragged attention 边界，后者规定新 K/V 写到哪些
   physical slots。
3. `postprocess()` 在本轮执行完成后增加 `num_cached_tokens`。如果 prompt 仍未
   完成，则不把本轮 sampler 结果追加为 completion token；只有最后一个 chunk
   完成时，首个生成 token 才被提交，请求才进入稳定 Decode 循环。

第三点尤其重要。Chunked Prefill 的中间 chunk 虽然执行了模型，但它的职责是
推进 prompt state，不是产生对用户可见的多个输出 token。**计算完成量、缓存完成量
与生成完成量是三种不同进度。**

当前实现只允许本轮第一个 Prefill sequence 被剩余 token budget 截短，并且只要
本轮存在 Prefill work 就不再安排 Decode。这是一个便于理解的具体 scheduler
policy，不是 Chunked Prefill 的通用定义，也不能据此外推生产引擎的 fairness 或
TPOT 表现。

这条跨请求持久 KV 复用之外，还有一种只在当前 forward 内消除重复的位置算子分支：若同一 batch 多条序列共享完整 causal prefix、位置和模型身份，可按 prefix trie 把这些 hidden states 压成唯一节点，让 normalization、Q/K/V projection 与 MLP 只计算一次；不能仅因 token/position 相同，就合并来自不同 prefix 的状态。Sequence-mixing attention 仍需原来的 ragged layout，因此在 attention 前 scatter Q/K/V、之后 gather 输出，再回到 compact space，而不是把 attention 本身也改成独立逐 token 运算。这种分支不保存跨请求 KV，却增加 CPU index 构建、copy 和 O(N) 索引内存；低冗余时应旁路，长上下文 attention 主导或持续 autoregressive Decode 时，原有 KV cache 更合适。[RadixMLP 的受限实验](https://arxiv.org/html/2601.15013v1#S3)只支持披露的 H100/fp16、prefix-sharing 与 TEI workload；vLLM 在 4B/8B 对照仍更快，shape 改变也可能因非 batch-invariant kernel 引入数值差异，不由可微 gather/scatter 推出大规模训练或通用无损、固定倍率加速。<!-- source-family:SF-2026-ARXIV-2601-15013 -->

## 跨 Runtime 必须保留的身份

Prefill 产生的 KV state 只能由兼容的 Decode 继续使用。至少需要一致：

- Model weights、revision 与 adapter。
- Tokenizer、chat template 和 token ids。
- Position ids 与 RoPE configuration。
- KV dtype、layout、block size。
- TP/PP 等 parallel layout。

在单 worker 内，这些通常被 runtime 隐含保证；进入 PD 分离后，它们成为跨进程、跨节点的显式 transfer contract。

## 不少算，也能改变数据放置与执行顺序

Prefill 的原始优势来自已知 prompt 的 token 并行；长 Context 与异构硬件把瓶颈进一步推向 memory orchestration、chunk pipeline、weight movement 和 cache blocking。执行计划因此从单个大 GEMM 演进到按 chunk、memory tier 和 device topology 安排工作，同时仍要产生与 dense Prefill 相同的初始 logits 与 KV identity。

更细粒度的 pipeline 可以降低峰值和通信等待，却增加调度、packing、跨 chunk依赖及专用 kernel 成本。shape、hardware 或 cache assumption 改变时必须重新 profile；短 prompt、通用硬件或可移植性优先时，普通 dense Prefill 仍更合适。

把同一序列切到多卡时，先问哪一边的状态更适合移动。全量 Prefill 的 query 多，在各卡保住本地 Q、把各段 K/V 沿环轮转，便于把下一段通信藏在当前段 Attention 后面。若很长的前缀已在各卡驻留，新进 Q 很少，反过来保持 K/V 原处、轮转新 Q 可以少搬许多历史状态；但局部结果必须按原请求和位置送回，并带各段的归一化统计合并，不能直接平均分段 softmax。[同一分布式推理实现中的两条路径](https://arxiv.org/html/2411.01783v1#S3)都保留完整 Attention 的支持集，并不承诺不同归约顺序逐位相同。

切换点不只由命中率决定：还取决于 query/KV 头的比例、链路、Attention 可覆盖的通信量及返回部分结果的 collective。作者在特定 H100 分片及固定长上下文的对照只说明两条路径的成本确会交叉；不能把该点抄成所有网络、分片或负载的阈值。前缀短、跨卡代价过高或一致性未验收时，保留本地 dense 或已经验证的环路径。<!-- source-family:SF-2024-ARXIV-2411-01783 -->

对于一条必须用多卡处理的长 prompt，如果每个进程都能持有相同的冻结权重，还可以把连续位置段分给不同进程，让该层前缀只向后传。[KV-Runahead](https://arxiv.org/html/2405.05329v1#S4)先在每个进程为本段投影 Q、K、V，收到前一进程形成的同层前缀后拼接。拼好的 K/V 可在本段 softmax 完成前继续向后发送，但本地 Attention 的输出仍要完成才能推进到下一层。每段保留完整的因果可见集，最后一段负责首 token。改掉的是全段 K/V 同步交付的路径，点对点仍按跳搬送不断增长的前缀，需支付权重复制、接收等待及连续缓冲成本。首段过大会拖延下游，末段过大会加重最长历史上的 Attention。作者的单机 A100 对照中，短上下文和不均衡切分可抵消收益；链路或负载形状不合时，沿用已经验证的环式或本地 Prefill。<!-- source-family:SF-2024-ARXIV-2405-05329 -->

### 权重路径与状态路径为何可以分开

前面的 chunking 改变了何时执行，MoE weight gather 改变了移动什么；两者都先保留完整模型语义。相同思路还可以延伸到算子放置和 cache hierarchy。来源身份与审阅记录留在章末，机制的代价与适用边界在此一同说明。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-25353:start -->
Prefill 可把 weight execution 与 attention state 分成独立放置路径，使权重吞吐和 KV/attention locality 分别优化。解耦增加跨路径同步与 layout compatibility；收益不足或 state identity 不一致时回退共置执行。

原因在于两类数据的复用对象不同：权重随模型共享，KV 随请求与位置增长；把它们强制放在同一资源上，可能无法同时满足吞吐和局部性。解耦并不消除计算依赖，projection 产生的中间表示、attention 的返回结果和状态写入仍须对齐；若这条数据路径比省下的等待更贵，共置执行就更合理。这是放置取舍，而不是另一种 Attention 数学定义。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-25353:end -->

在只接受固定形状的端侧后端，给整个 prompt 预编译一张图最简单，但变长输入会付出 padding；每个 chunk 各编一张完整图则可能重复构图与权重。可以复用同一 chunk 形状的 Linear／Norm 子图和权重，让 Attention 按当前 chunk 可见的累计历史选择对应形状。共享的是执行资产，不是各请求的 activation、位置或 KV；仍须按原 causal 依赖读取前缀。[mllm-NPU 的图共享与消融](https://arxiv.org/html/2407.05858v1#S3.SS2)只支持所测移动端原型，朴素 offload 在该对照甚至慢于 CPU，短输入仍有 padding；INT8 与 host 分流须另外验数值与搬运费用。形状、设备支持或净收益不合时，保留已验固定图或普通 CPU／GPU Prefill。<!-- source-family:SF-2024-ARXIV-2407-05858 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-25426:start -->
三层 cache blocking 与 weight pre-packing 把 Prefill 的数据复用显式映射到目标 cache hierarchy。它以 shape-specialized packing 和额外 artifact 换内存效率；模型形状、硬件或 precision 变化后必须失效重建，并保留通用 kernel fallback。

Blocking 把大矩阵乘法切成可在较近 cache 中反复使用的 tiles：外层控制较大的工作集，内层反复消费较小的权重与 activation 区块。Pre-packing 则提前把权重排成消费 tile 需要的顺序，避免每次调用重复整理。它们少搬运或少重排的是同一份数学工作；packing 的制备和驻留仍需计费，不能只拿已热身、已打包的 GEMM 去替代冷启动 TTFT。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-25426:end -->

<!-- semantic-body-binding:SF-2026-VPP:start -->
同一 prompt 内等长 chunk 的 Attention 成本随前缀增长，可能使传统 CPP 失衡。上文的实验性分支保持 chunk 大小，改变模型层的固定折返放置，并在 prefix KV 依赖满足时重排操作；代价是依赖与通信管理，不是模型层迁移。近似线性耗时条件不成立时，均衡收益不能保证。
<!-- semantic-body-binding:SF-2026-VPP:end -->

## 只返回一个 Token 时，KV 不必为后续 Decode 常驻

普通生成通常要保留逐层 KV 以避免下一轮重新计算，因为预测下一枚输出 token 时，各层仍要读取历史状态。如果接口明确只读取本次 Prefill 产生的一个 label token，连 EOS 都不需要再生成，那么同一请求没有下一轮来消费这些 KV。每层当前的稠密 Attention 仍要为可见输入准备所需的 K、V；在这一层的最后一个消费者完成后，未选作跨请求缓存的 KV 才能释放。[PrefillOnly](https://arxiv.org/html/2505.07203v1#S4) 进一步把可分块的逐位置算子分块执行，限制其临时张量峰值；否则即便释放 KV，最大输入长度仍可能卡在别处。可复用的前缀另按收益与显存预算保留，不把“本请求不再读”当作“未来所有请求都不再读”。

固定输出长度消除的是 Decode 工作量的不确定性，不是排队、前缀命中和设备运行时间的波动。在每次选下一请求前，可根据输入长度与此时的前缀命中重新估计服务时间；前一次执行写入或驱逐缓存，都可能改变等待请求的命中。服务时间估计与已经排队多久是两个量，[调度器](./56-inference-scheduling.md)可以结合二者排序，而不是把估计当成实际完成时刻。单 token 标签或只读分数的协议适合这条路径；若标签可能分成多个 token，或接口允许续写并承诺复用同次 Prefill，就须保留后续 Decode 所需的状态，不能按这个例子直接丢弃 KV。允许重算的接口也可释放，但恢复费用需要单独计入。

<!-- source-family:SF-2025-ARXIV-2505-07203 -->

## 改变输入或复用算子：先区分两种近似

到这里，优化主要改变执行安排。若完整工作量本身超过预算，就必须明确准备放弃什么：删去输入会改变模型看见的证据，借用其他输入的 attention map 会改变当前算子；二者都不能继承 exact chunking 的语义合同。

另一个减负轴不是少算同一输入，而是先改变输入。轻量 draft 可以用 attention importance 选择原文 spans，再让较大 target 只 prefill 这份缩短视图；draft 与 target 不必属于同一模型家族，但各自 token IDs 不能直接互换。[跨家族 speculative prefill 的受限证据](https://arxiv.org/html/2603.02631v1#S3)先在 draft token 域选择相邻 chunks，映回文字并标记省略间隔，再用 target tokenizer 重建序列及连续 positions。这里转移的是原文选择结果，不是可直接交接的 target KV；它是有损输入压缩，也不同于第48章经验证保持 target 输出分布的 speculative decoding。

压缩率因而同时改变 Prefill 成本与可见证据。长代码的低 keep rate 在作者测试中明显降准，saliency 低不等于依赖可删除；恢复原文跨度或完整 prompt 是质量回退，不应只补一个“省略”标记便当作信息仍在。检验时须分别结算 draft/scoring、文字映射、retokenization、target Prefill 与最终任务质量，并绑定 delimiter、position policy 和两模型身份。该论文的 RULER full-prompt 对照还使用了 KV compression，TTFT 测于 custom RDU，不能据此推出同等完整证据条件下的 GPU 普遍加速。严格保真、分散依赖或选择成本抵消节省时，完整输入与现有 chunked/sparse Prefill 仍各有合理位置。<!-- source-family:SF-2026-ARXIV-2603-02631 -->

前文的 logits 与 KV 两个输出是后续要 Decode 的生成请求合同；若任务只取输入的 embedding、分类或多选读出，另一个 Prefill-only 分支可以不物化继续生成所需的 K。它先用训练好的 projector 检索其他输入的逐层 attention maps，命中后用取回的 map 乘当前输入的 V，跳过本次 Q/K 与 softmax；未命中仍完整计算。这是近似 attention 算子的复用，不是同 prefix KV 或答案复用，语义相近也不是命中正确性的证明；模型/layer/head、tokenizer、长度 shape、position/mask 与 map 版本均须相容，并单独验任务质量。

[AttnCache的受限对照](https://arxiv.org/html/2510.25979v1#S3)用长度相关的代理选择map，但代理阈值不认证不同shape合法或新人口无误差。库中的完整map仍有二次容量，检索失败也增加费用；少算K的路径不能直接继续常规autoregressive Decode。作者超DRAM情形的计时假设所需map已在内存，不能作为真实HDD访问或生产并发加速证据，量化/更激进复用亦有质量反退。全部map制备/存储、projector训练、检索与搬运都计费；shape、质量、库容量或净收益不合时，保本次dense Prefill、较保守复用或直接embedding路径，需要生成时回到完整KV合同。<!-- source-family:SF-2025-ARXIV-2510-25979 -->

## Sparse Prefill：少算 Attention 之前，先要付出 Selection Cost

Sparse Prefill 不是一个统一机制。先要分清三个决策：选择哪些 token pairs、如何执行这些被选中的 pairs，以及是否进一步跳过层或其他算子。固定 window/block pattern 保持规则访问；query-dependent selector 每层或每 head 重新选 token；phase-aware layer plan 则只在 Prefill 跳过部分层，同时为 Decode 物化这些层所需的 KV projection。最后一种利用 Prefill/Decode 的工作负载不对称，却要求 boundary token、跳层 profile、KV completeness 与 model revision 共同进入 contract。下面先从最局部的 attention support 开始，再进入跨层执行和永久裁剪，避免把这些分支混称为同一种“少算”。

Dense FlashAttention 保留 exact full-attention semantics，通过 IO-aware tiling 避免物化完整 score matrix。
当 context 继续增长，另一条实验性分支是只计算被认为重要的 query-key blocks。它改变的不只是 kernel，
而是把 Prefill 拆成 discovery 与 execution 两段：

```text
Q/K
-> approximate block scoring
-> normalization + selection policy
-> causal / sink / local safety constraints
-> compact active-block indices
-> index-driven sparse attention
-> validation or dense fallback
```

旧的 Top-k 让每行保留固定数量 blocks，resource envelope 较可预测，却在不同长度和不同 attention pattern
下可能保留过多低贡献块或删掉有用长尾。Top-p 能按累计质量自适应，但需要排序或 cumulative selection。
相对 row maximum 的 threshold 可以避免 attention-score 的全局 ranking，并让 retained density 随输入变化；
代价是 compute budget 不再固定，还必须校准 threshold，并保留 local window、attention sinks 等 safety floor。
这三条路线是不同的 budget policy，不是新方法线性替代旧方法。

对一个 query，令 dense softmax 权重为 `a_j`，所选集合为 `S`，被删质量为 `ε=Σ_(j∉S) a_j`。若只在 `S` 上重新归一，则保留项的权重变为 `a_j/(1-ε)`，而不是原来的 `a_j`；这就可能改变输出。若所有 value 满足 `||v_j||≤M_v`、且 `ε<1`，三角不等式给出局部界：

\[
o=\sum_j a_jv_j,\qquad
\hat o=\frac{\sum_{j\in S}a_jv_j}{1-\varepsilon},\qquad
\|o-\hat o\|\le 2M_v\varepsilon.
\]

为什么是两份 `ε`？删掉的项最多带走 `ε M_v`；保留项的总权重又从 `1−ε` 补到 1，最多再移动 `ε M_v`。两项相加才得到上界；若所有 value 相同，二者恰好抵消，权重变了输出也可以不变。这个推导需要真实 dense mass，proxy selector 往往只估计它；它也只约束当前 attention 输出，不自动约束后续层或整段答案。于是 selection 的成本与误差是同一个问题的两面：若为准确验 mass 而先完整计算全部 attention，就可能付回原本想省的费用。

即使不压缩 Q/K，选块和真正算权重也可能需要不同的位置坐标。[Qwen2.5-1M 原报告 §5.2](https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen2.5-1M/Qwen2_5_1M_Technical_Report.pdf#page=8)中，分块位置映射使一条对角线在块界出现跳变。为了先识别应保留的列和对角线，选择器让相对位置沿对角线尽量一致；选完后，稀疏注意力仍用模型原本的分块位置规则，不能把选块的坐标用来提交权重。离线再用目标长度的样本，在**相同的最终打分规则**下比较所选位置与全量位置的 softmax 分母，检查真实保留比例，并按层、按头补足预算。短窗校准未必迁移到长窗；计算全量参照是离线成本，保留比例也不能代替长任务、因果可见域和完整 TTFT 的验收。质量或支持失配时，应扩大保留范围，或回到已验的分块稠密路径。<!-- source-family:SF-2025-ARXIV-2501-15383 -->

还要问 proxy **从哪几行 query 估计**。若校准总把问题放在输入末尾，偏向末段 query 的选择器可能在这份题集上表现很好；用户题后又附上一段工具结果时，真实问题可能不再可见于抽样的那些行。一个[定点对照](https://arxiv.org/html/2612.28503v1)保留题和证据、只在题后追加文本，并让 dense 与 sparse 跑同一输入；两条路径的分差由此和原模型自身的退步分开。比较等保留密度之外，还要在含索引构造的实际 TTFT 下看是否仍值得选。该对照中的新 selector 移除了显式末段偏好，但相同密度更慢且有任务仍不及 dense；不能承诺任意追加或新内容下质量维持。题后典型输入引发回归时，扩大选择范围或保留已验证的 dense 退路。<!-- source-family:SF-2026-ARXIV-2612-28503 -->

Approximation 若先把 key blocks pool 成 proxy，再由 query tiles 估计 block energy，能够让 discovery 比完整
attention 便宜；但 selection 本身仍产生 score workspace、normalization、mask merge、active counts、index
compaction 和 kernel launches。即使不对 attention scores 做 Top-k sort，压缩 sentinel-filled indices 也可能
需要稳定整理。故系统收益必须满足：

```text
T_sparse_end_to_end
= T_discovery + T_selection + T_index_build
 + T_sparse_attention + T_fallback
< T_dense_attention
```

这里的 `end_to_end` 只覆盖被替换的 attention 执行路径，不是完整请求 TTFT；其他层内算子、queueing 和 Decode 仍需另行计入。Fallback 也要按实际触发比例结算，不能同时假设永不回退的低费用与随时回退的质量保障。

Query-dependent选择还可先压缩打分代理，而不压缩实际被消费的KV：沿序列平均Q/K，可再跨head平均，以小矩阵softmax和block mass提出Top-P集合，最终仍让原Q/K/V执行所选稀疏块。[UniSparse的受限分支](https://arxiv.org/html/2512.14082v1#S4)把selector成本与真实attention分开，但平均与softmax不交换，跨head共用mask会丢异质偏好，proxy mass也不认证保住关键token。更严格的AR因果性还要求selector本身不读未来：同queryblock的较晚Q若能改变共同mask，最终token三角遮罩也不能使较早输出保持prefix不变；原粗块公式和valid-range说明尚未闭合这份producer接口，不在此批准因果drop-in。应绑定Q/K/head压缩率、pool边界、Top-P归一/广播、真实可见域与kernel，分别验选择误差、prefix invariance和任务质量。全部pool/打分/选块、原KV驻留和稀疏执行均计费，单H200长prefill attention倍率不是完整TTFT，decode仍保全KV/dense。支持、因果或净收益不合时，保原dense/已验prefix-safe selector与较保守压缩，不由局部99%质量或kernel可调用批准精确保真、cache缩容和服务SLO。<!-- source-family:SF-2025-ARXIV-2512-14082 -->

Discovery 还可以先减少参与打分的 query：每个 head 在固定 stride 内取不同位置，再让 sampled queries 读取 pooled keys，由 proxy softmax 选 key blocks。这利用 head 间采样多样性降低 probe 成本，却不保证单个 head 看到了全部 queries；stride 超过 head 数时，跨 head 也无法覆盖所有位置。pooled-logit softmax 不是原 token attention mass，保护末 query block 的完整计算仍须入账，prefill 的稀疏选择也不自动改变 dense decode。[RRAttention 的 exact-v1 方法与对照](https://arxiv.org/html/2602.05853v1)只支持所测模型、任务和 H100 设置中的这条受限分支；大 stride 的退步和个别视频切片低于 full attention，要求重新校准 query sampling、保留阈值与 protected region。质量或覆盖不足时，增加采样、扩大保留范围或回退 dense；attention microbenchmark 不能代替包含 discovery、其他算子与 decode 的 request 墙钟。<!-- source-family:SF-2026-ARXIV-2602-05853 -->

稀疏化也可以保留完整QK打分，只在看见当前块的最大score后决定是否继续读取V、计算指数与PV，并把被跳过块从running max和normalizer中一并排除。[BSFA的受限分支](https://arxiv.org/html/2512.07011v1)因此改变后半块与保留支集上的归一，不是exact dense输出，也没有消掉QK的二次工作。Raw block maximum不等每row被删概率质量，很多小项仍可累积；离线少量样本校准的阈值、diagonal保留、padding与更长长度复用均需随层/head、shape及kernel绑定，不等硬TopK预算或运行时质量证书。实际较大倍率可以伴质量退让，严格质量门下收益较小，单任务检索也不能代全套长上下文。全部校准/阈值驻留、QK/max、选择分支和独立质量/计时均费，不能把被剪tile的部分算术比例当全模型节省。分布、质量或净预算失配时，扩大支集或回退dense，按包含其它算子和decode的真实请求重新验收，不由同为Flash kernel或近似阈值签发普遍无损与服务SLO。

<!-- source-family:SF-2025-ARXIV-2512-07011 -->

当 proxy budget 继续收紧时，binary mask 不只表达“保留哪些 block”，还可以表达“先处理哪些 block”。
按价值排序的候选让 kernel 先消费高置信页面，再利用 online-softmax 的运行统计决定是否跳过剩余 value work。
这把 selection policy 与 kernel state 连接起来，收益来自二者协同，而不是静态稀疏率继续提高；代价是 mask
order、page mapping 与 softmax state 都进入 execution identity。短上下文、selection overhead 占优或
correctness contract 更严格时，dense Prefill 仍是正确分支。

进一步把 pattern 固定成单一 window/block 仍会错配输入：同一层的不同 head/segment 可能分别更适合 A-shape、
vertical、block-sparse 或 dense。受限的 conditional branch 可以用共享 sampled-attention probe 估计候选 utility、
omitted mass 与 uncertainty，再按实测 kernel latency、regrouping/launch overhead 联合选择 pattern 和离散 budget；
不确定项扩大预算或回退 dense。提交的 execution plan 必须绑定 input shape、head/segment、hardware profile、
worst-slice quality、fallback rate 与 runtime revision，不能只保存理论 FLOPs。

Omitted attention mass 可以给单层 attention-output error 一个局部上界，但 probe 只估计该 mass，校准误差、后续层
传播和最终生成都不在这个保证内。现有结果只覆盖单个 Llama-3.1-8B、BF16、128K 与 A100 80GB；6.5×、6.8%
fallback 和 worst-decile 曲线不是跨模型或任意 distribution shift 的配置常数。

<!-- source-family:SF-2026-ARXIV-2608-29058 -->

Active indices 是当前 invocation 从 `Q/K` 派生的 ephemeral execution state，不是可跨请求复用的 KV
identity。错误 index 可能静默删除 evidence，而不会像越界访问一样立即失败；因此还要记录 model/revision、
layer/head、threshold policy、sink/window、kernel revision、`q_len/k_len` shape 和 fallback reason。

选中集合相同也未必意味着相同读取成本：不同 query 可能需要重叠 pages，逐行执行重复搬运 KV，而共享 union/tile 又要保存原 query ID、causal 边界和各自 membership mask。保持 support 不变的分支只重组消费顺序，并用有界在线 grouping、容量上限与 identity fallback 控制准备成本；共享 buffer 必须等全部消费者完成才复用。另一分支还按 indexer 分数裁剪 query-specific tail，这已改变 attention support，须单独验收质量，不能将两者都称为等价 kernel 优化。<!-- source-family:SF-2026-ARXIV-2610-11134 --><!-- source-family:SF-2026-ARXIV-2610-11201 -->

[NPU 的共享加裁剪证据](https://arxiv.org/html/2610.11134v1)与 [GPU 的 support-preserving 证据](https://arxiv.org/html/2610.11201v1)是不同实现，不能合并性能数字。前者仍有任务退步及低共享率/SP 短分片的准备成本；后者整体 kernel 优势不等 query regroup 的增量，在线准备与更强 native backend 可取消收益，受测服务 8K context 甚至反退。Support 不变亦不消除 FP8 数值误差，logical page visits 不等实际 HBM bytes。短上下文、共享少或准备难摊销时，原 kernel/dense 路径更合理；随后才考虑跨层执行变化。

### 从 Query-major 访问到 Block Union 与 KV-major 消费

每个 query block 独立选择历史 KV，语义局部且容易实现，但相邻 query 常反复选择近似集合，造成索引、加载和 kernel launch 重复。可在一个 chunk 内合并候选 block，形成可复用的 union，再由 dense target attention 在该集合内计算；selector 只拥有候选，不能改变 target score。

例如两个 queries 选中 `{1,2}` 与 `{2,3}`，union 是 `{1,2,3}`，可以共用 block 2 的读取；若目标是保持原 support，就仍须保留各 query 的 membership。若把 union 中全部 blocks 都交给两个 queries 且不再施加各自 mask，就不只是调换加载顺序，而是扩展了它们原来的 attention support，须按这份新计划验收。所谓在候选内 dense 计算，仍不是恢复候选外的完整 dense 语义。

Union 提高 KV locality，却可能因过度合并带来 overfetch，或因 selector 漏召回损伤质量。收益必须绑定 chunk/block、上下文长度、稀疏率、模型、硬件和 TTFT；selector 未校准或 union 接近全量时回退 dense chunked prefill。

选择完成后，还可把稀疏索引反转为“每个KV block有哪些head/query消费者”的有限job图，按KV block顺序处理，减少同一block被不同query反复gather。由已确定的job图保存remaining-use，消费后递减，归零才允许释放；有限缓存可按剩余复用分hot/cold tier，并在容量允许时有限lookahead预取。这改变的是访问/驻留schedule，不是target score或selector authority；remaining-use只对当前已冻结索引有效，不预测后续请求、Decode或未建图的访问。<!-- source-family:SF-2026-ARXIV-2602-20515 -->

[单FPGA原型](https://arxiv.org/html/2602.20515v1)说明这种schedule需与index construction、packing、banked accumulation和低精度算子协同；更少gather不自动保持原浮点质量，也不推出通用GPU/在线batch收益。其W8A8对照在RULER明显低于BF16，缓存空间与专用逻辑接近硬件预算；应分别验收selector/数值误差、job构建费、KV驻留、TTFT与完整request费用。索引变化、缓存pressure或净费用不合适时重新建图、减小复用范围或回退原query-major/dense路径，保留block-union的简单方案。

<!-- source-family:SF-2026-ARXIV-2605-16839 -->

### Flat Token Index 之后：Hierarchical Index 也有可见的错误预算

当 sparse Attention 已把 value 读取从 dense pair 降为 top-k token 时，逐 query 扫描全部 token-level index
可能反过来成为 TTFT critical path。把 prefix 先分块、聚合 indexing key，再执行 block shortlist → token
refinement，可以把 index search 从单层扫描变成层级选择：

```text
incremental KV write
→ block-level index state
→ query selects candidate blocks
→ token-level refinement inside selected blocks
→ sparse attention read
```

这不是免费的复杂度改写。Block pooling 可能淹没少数关键 token；block size、block budget 与 token budget
共同决定 recall、index memory 和 launch overhead。Index 还必须与 model revision、layer/head、position、KV
layout、prefix identity 和 cache invalidation 联合版本化。短 context、dense kernel 已接近带宽上限，或 workload
不能容忍 selection false negative 时，flat index 甚至 dense Attention 仍然合理。

HISA 的作者实验只证明其层级 index 在披露模型、硬件与 sparse-attention contract 下的受限收益；它不证明
所有长上下文模型都应改用相同 pooling、block size 或 top-k，也不把 isolated index speedup 等同端到端 TTFT。

这条机制也不能与 Chunked Prefill 或 prefix cache 直接相加后宣称同等收益。完整 Prefill 常有
`q_len == k_len`，而 prefix hit 或后续 chunk 是 `q_len < k_len`；ragged batch、并发和 mixed-length traffic
还会改变 discovery workspace、index distribution 与调度公平性。短 context、严格 exactness、pattern drift
或不支持该 shape 时，dense FlashAttention 仍是可靠基线；固定 Top-k 仍适合硬 compute budget；trained
sparse architecture 则把稀疏性写进模型 contract，换来训练与 portability 成本。

重复检索同一文档时，还有一种索引可以跨请求保留。若文档前插入另一篇材料，旧 K/V 未必合法，但原来高分的位置仍可作为候选。[SIFT 首版 §4](https://arxiv.org/html/2606.09441v1#S4)离线逐篇做稠密 Prefill，按层和头用两串位分别标记文档内部的高分块、值得后续文档回看的键页。在线按本次拼接顺序展开索引，用当前表示重算选中的**文档内和跨文档**注意力。复用的是去哪里算的建议，不是上一次的分值；换了前文，没被标记的块也可能变得关键。

这笔账要把离线编码、元数据读取和索引展开算进去。作者在单机 8×H200 的 LongBench 对照把文档 KV 放在 SSD、索引放在主存，节省了搬运；相对完整重算，Llama 8B 在 32K 上首字更快，Musique 的分数却有退步。热 KV 已在设备上、文档很少复用或多文档证据频繁漏选时，要重新比较精确前缀命中和完整重算。

### 选择结果能否跨层复用

当每层都独立选择 sparse indices 时，若每个 query 只保留 `k` 个 keys，core attention 的 token-pair 数可从 `T_p^2` 降到 `T_p*k`，selection 本身却可能继续对
全部历史 token 扫描，并沿 layer depth 重复。若相邻层的候选集合有稳定重叠，可以把 index tensor 提升为
一类跨层 execution state：少数 Full layers 计算并缓存 top-`k`，后续 Shared layers 复用最近结果。

```text
per-layer selection
-> measure cross-layer critical-token stability
-> full/shared layer execution plan
-> cached indices + explicit invalidation
-> fallback to independent selection
```

这里不能只用平均 cosine similarity 或 top-k overlap 决定共享。少量 critical token 的错配可能在后续层级联，
所以 pattern 应由端到端 loss/quality、校准集或训练期 distillation 决定，并与 checkpoint、sparse-attention family、
context policy 和 quantization revision 共同版本化。Index reuse 消除重复 selector work，却新增 calibration cost、
domain drift、layer criticality change 与 silent wrong-index failure；无法建立稳定 pattern 时，每层独立 selector
仍是更安全的旧方案。因而 cache 的对象不只是 KV，也可能是 execution decision，但二者的 identity 与
invalidation 规则不能混用。

### Phase-aware layer execution：Prefill 与 Decode 不必共享同一计算图

跨层共享 indices 仍让每层执行其算子；下一条分支开始改变层本身的执行。关键不再只是“选中了哪些 keys”，还包括后续 Decode 将读取的逐层 KV 如何产生。

<!-- semantic-body-binding:SF-2026-ARXIV-2602-03295:start -->
完整模型在 Prefill 与 Decode 使用同一层图，最容易维持表示和 KV 一致性；但这也假设两个阶段的层重要性相同。若校准证据表明某些深层对 prompt token 的边际贡献较小，一条实验性分支可以只让 `x[1:N-1]` 在 Prefill 跳过这些层的 Attention 与 FFN，同时独立计算被跳层的 K/V projection；最后一个输入 token `x[N]` 以完整层图处理并产生首个新 token 的分布，由此把近似限制在 Prefill，而不把残缺 KV 带入 Decode。

independent KV projection 只补齐 Decode 所需状态，并不消除跳层造成的 representation mismatch；跳层也仍需加载完整权重，所以它减少的是特定 Prefill compute，而不是自动降低 peak VRAM。layer plan 必须绑定 model、modality、校准集、跳层 ratio、KV projection 规则与 runtime revision，并分别检查 prefill quality、first-token boundary、后续 decode quality 和 TTFT。模型层冗余不足、输入分布漂移、PD 分离使状态交接更复杂，或 strict fidelity 优先时，完整层图仍是正确基线。
<!-- semantic-body-binding:SF-2026-ARXIV-2602-03295:end -->

层的执行顺序也可以由训练好的状态依赖直接决定。[YOCO 首版](https://arxiv.org/html/2405.05254v1#S2.SS3)的前段 Self-Decoder 为每个提示位置生产一份全局 K/V，后段各 Cross-Decoder 层以自己的 query 读取同一份因果历史。填充提示的前 `N−1` 个位置时，执行到共享 K/V 形成即可，因为后段的历史位置输出不会写入后续所需状态。最后一个提示 token 然后走后段以产生首个新 token 的分布，此后每个 Decode step 仍执行两段。这个依赖属于该模型图，替换普通 decoder 的 Prefill 路径需要另行验证。前段可用固定窗口或递推状态，但全局 K/V 仍随历史增长，后段查询的读成本仍在。共享表示及各层读取的取舍见[长上下文的全局历史与计算深度](../part-02-model/22-long-context.md#共享全局历史与增加计算深度可以分别设计)。比较时需要分别验提示填充、首 token 边界和随后 Decode 的质量与费用。<!-- source-family:SF-2024-ARXIV-2405-05254 -->

[SwiftKV 首版的 SingleInputKV](https://arxiv.org/html/2410.03960v1#S3.SS2)用同一个分界层输出，经各深层自己的 K/V 投影提前填好缓存。Prefill 中只有最后一个输入 token 继续走深层 Attention 和 FFN，以产生首个输出 token 的分布，而这次深层读取已经依赖近似的历史 KV。共享的是投影输入，各层仍有独立 K/V。另一项 AcrossKV 才将相邻若干层的缓存合并为一份。作者冻结共享基底并蒸馏后段注意力投影；分界选得太浅、共享范围过大或质量回归不合时，保留完整 Prefill。少执行的深层算子、实际分配的缓存和首 token 延迟需要分别核算。<!-- source-family:SF-2024-ARXIV-2410-03960 -->

另一种 Prefill 分工是让小型辅助模型读完整提示，再把它自己形成的 K/V 转成目标模型可读的缓存。[KV Prediction 首版](https://arxiv.org/html/2410.08391v1#S4)为每个目标层指定辅助层并训练线性映射。目标模型仅用完整层图处理提示末 token 来产生首个输出 token，之后由目标模型为新 token 追加自己的 K/V。此前写入的提示历史仍是近似值，末 token 走完整层图也不能消除这份误差。辅助权重和缓存暂存、投影和目标缓存物化都要计入 TTFT 与峰值驻留。原文 OpenELM 的任务准确率、估算 FLOPs 与 M2 Pro CPU 上的 TTFT 是三项证据；换模型、输入分布或设备后应分别验证，精度或净时延不合时回退完整目标 Prefill。<!-- source-family:SF-2024-ARXIV-2410-08391 -->

跳层后的KV也可以从估计的深层输入生成，而不直接把同一个浅层state交给所有深层projection。先对校准文本保存split输入与各目标层输入的配对统计，为每一深层求一份ridge映射；Prefill时大部分prefix只执行split以下层，再用各层映射恢复其输入、经过原norm和K/V projection。最后一段tail及少数选定prefix rows仍走完整层图，但它们会读到其他位置的近似KV，因此‘tail精确计算’不等tail输出与原模型相同。Hybrid的递归层还须按顺序消费预测输入，误差进入共同terminal state，而非只停在独立KV行。<!-- source-family:SF-2026-ARXIV-2611-09709 -->

[受限ridge填充与splice对照](https://arxiv.org/html/2611.09709v1#S6.SS6)显示K/V误差会耦合：单换精确K有时反而变差，QK-norm模型也不能直接套未归一模型的key-scale修复。Query-aware行选择、额外probe、完整tail和映射本身须一起计费，新问题不自动继承旧问题所选行的资格；这不是删除KV，映射还增加驻留或host搬运。单A100的27B量化部署只有约1.2–1.3倍warm TTFT且质量仍有退步/宽区间，reference的浅split甚至可比不填充损失更大，不由均值loss或needle命中率批准通用保真。分布、关键token、跨问题支持或净预算失配时，保更深split、更多精确行或完整Prefill，并分别回归first-token、Decode质量与真实内存。

### Block-conditioned FFN working set：从少算 Token Pair 到少算 Channel

<!-- semantic-body-binding:SF-2026-ARXIV-2602-00397:start -->
Sparse Attention 减少 token pair，却没有处理短到中等 context 下可能占主要 FLOPs 的 FFN。Decode 常用的逐 token neuron mask 又会破坏 Prefill 的块并行；相反，等完整 prompt 表示生成后再选择，已经错过当前 block 的执行时机。细粒度分支因此先聚合一个 prompt block 的表示，由轻量 predictor 提议共享的 FFN neuron working set，再以 structured sparse FFN 执行；逐层 error compensator 用于限制近似误差累积，但它本身也是需要训练和版本化的 approximation state，而不是免费精度恢复。

这种路线把 `block size / predictor / compensator / layer-wise sparsity budget / kernel implementation` 一起带入 execution identity。预测和 mask selection 会进入 TTFT，少数 token 需要的 neuron 可能被 block aggregate 淹没，动态 weight gather 也可能把 FLOPs 节省换成带宽瓶颈。公开实验只说明特定 LLaMA/Qwen、LongBench、稀疏率与 A100/A5000 组合中的受限收益，不证明在线 batch 或其他加速器同样成立。短 prompt、通用 dense kernel 更快、校准已经漂移或 correctness-first 时，dense FFN 继续作为 fallback。
<!-- semantic-body-binding:SF-2026-ARXIV-2602-00397:end -->

跳层并未自动降低 peak KV capacity，也可能只减少部分 layer compute；动态 selection 则新增 scoring、compaction 与 irregular gather。完整 Prefill 在 prompt 短、实现简单性或 correctness-first 时继续成立。任何 sparse/skip plan 都必须分别报告 selection cost、KV materialization、TTFT、Decode quality 与 fallback，而不能只引用 attention FLOPs。

### Hybrid Block：让稀疏决策穿过后续算子

Hybrid-attention 模型还暴露一个更深的边界：若 selector 只让 full-attention layer 少算，却让后续
linear/sliding attention、projection 与 FFN 继续处理全部 token，稀疏收益会停留在单个 kernel。另一条
实验性分支把 full-attention block 产生的 token mask 作为 block-local execution state，令未选 token 的旧
hidden state 旁路后续 sublayers，并在下一个 full-attention block 重新合入：

```text
full-attention importance estimation
→ protected sink / recent window + selected token blocks
→ propagate active-token map through downstream sublayers
→ carry inactive hidden states unchanged
→ reconstruct full sequence at the next full-attention boundary
```

这把优化从 sparse attention 推进到跨层 token-state propagation，也把 correctness contract 从一个 mask 扩展为
`request/layer/query-start/active-token/KV-slot` 的联合 identity。Tensor-parallel ranks 必须提交一致 mask，
continuous batching 必须为每个 request 保存 layer-aware drop history；否则错误可能表现为静默语义偏差。
收益是回收后续 GEMM/FFN work，代价是 importance、top-p、collective、packed-index、reconstruction 与 fallback。
短输入、strict exactness、不支持的 hybrid order 或 metadata path 不完整时，dense Prefill 仍是正确基线。

## 永久裁剪：省下后续工作，也失去重新读取的机会

前面的跨层 token map 会在指定 block 边界恢复完整序列；永久裁剪则不再为被删位置保留相同的后续计算机会。因此先要回答何时裁剪，再回答如何选择与验收，不能仅从序列变短推出证据仍完整。

另一个选择不共享后续层的 indices，而是决定在多深的位置永久缩小本次 Prefill 的 token support。可观察前面若干层 attention 的相对方差，以校准门槛选择执行裁剪的层位：单遍路径先完整执行前层，再让剩余层只处理所保留的 token；两遍路径则先取得 selector 结果，再从第零层重启压缩输入。前层已支付的完整计算、额外观察/score workspace 与重启预算必须分别计入，不能把更晚的 selection depth 当作更多 index reuse，也不能只用剩余 token 数推总 TTFT。方差稳定只是选择代理，不证明删去的 token 没有证据价值；不同门槛、输入人口与层位仍有质量反侧，Full-before 与两遍压缩对照也不是同一执行图。校准漂移、早删证据或总成本不合适时，保留逐层独立选择、原共享计划或完整 Prefill，而不是让一次永久裁剪继承缓存失效规则。<!-- source-family:SF-2026-ARXIV-2601-07667 -->

选定永久裁剪的层位后，保留策略还可以让 selector 和 backbone 一起适配，而不只离线设阈值。在一条[受限可训练裁剪分支](https://arxiv.org/html/2610.26754v1#S4)中，gate 在某层 mixer 后、MLP 前读取状态，保留指定 non-prunable tokens，并停止未选 document tokens 的后续计算；保留项的 score 再作为上层 attention 的 per-key 权重（等价加 log-bias），让选择信号参与训练。Top-k 集合仍离散，不能把该梯度当作对集合选择的精确梯度；full/pruned 双分支 loss 及 LoRA 共同适配也不等于保持原 checkpoint。低层 full-attention 默认仍保存完整 prompt KV，上层 full-attention 只建立保留项与生成项的 KV，原位置编号和后续生成位置不可随裁剪任意重排；recurrence 的低层 summary 又不能逐 token 删除。训练与 scorer、bias/kernel/graph 和全部 forward 均计费，同任务平均质量接近也可伴随具体人名、地点或证据遗漏，不能授逐例无损；任务漂移、不愿重训或净质量—费用失配时，扩大保留量、回原启发式或完整 Prefill，训练 loss 不替代后面的独立丢弃误差验收。<!-- source-family:SF-2026-ARXIV-2610-26754 -->

若要让永久裁剪具有可解释的误差预算，选择提案与验收观察还须分开：预先固定候选、阈值和监测层，用独立的 query-position 样本审计每个 head 的丢弃 attention mass，并同时控制所有可选层，才不会把“挑到一层看起来稳定”当作固定检验通过。这个界只管指定观察分布下的期望丢弃概率质量，不管最坏位置、事实真值或未来 Decode；浅层集中而深层重新读取被删证据的反例，阻止它升级为无条件输出保证。[条件理论](https://arxiv.org/html/2610.09757v1)还需要后层 support-transfer 与算子界，足够 margin 也只保证同一 greedy 首 token，不保证整段生成。Observer、统计提取、gather 与物理页/传输都计费，逻辑删 token 不等按同一比例释放 bytes；论文没有实测加速或非劣质量。界太松、独立性破坏或后层条件无法验证时保留完整 Prefill，不用更积极的 entropy 排名代替验收。<!-- source-family:SF-2026-ARXIV-2610-09757 -->

视觉 token 的永久裁剪还可以用 head 间表示的谱分散度提出保留集合，而不是用 attention mass 或相对方差打分。一条条件分支先从校准样本的逐层 matrix entropy 找到下降层位，再把该层每个 token 的 head features 中心化、逐行归一，按 trace-normalized Gram 的谱熵保留高分 token；非零行条件下，较小的 head×head 双 Gram 与 feature×feature Gram 具有相同非零谱，减少的是这个 scorer 的 eigendecomposition 维度。[EntropyPrune 的必要方法与同层对照](https://arxiv.org/html/2602.17196v1)并不由 entropy 下降证明被删 token 没有语义价值，零中心行的数值 guard 也未披露，不能代造完整无损实现。所谓64×是128/32维矩阵立方复杂度比，不是完整请求加速；在 A6000/LLaVA 的受测 MME 设置，prefill/latency 约1.6×/1.4×仍伴随分数下降，同层192-token 对照也只约束有限任务。前层完整执行、中心化/归一/构造Gram、谱计算和剩余 decode 均进入成本，层位、feature state、保留数与数值条件须共同绑定；语义、数值或总预算失配时扩大保留范围、回到既有 selector 或完整 prefill，不把谱等价签成任务正确性。<!-- source-family:SF-2026-ARXIV-2602-17196 -->

保留集合还可以按“加入这个token能补多少尚未代表的内容”逐轮构造，而不只取独立显著性最高的K个。先为所有视觉token计算相似度，以每个原token到已选集合的最大相似度定义覆盖，再用候选的CLS attention调节新增覆盖的分数，贪心加入下一项。[受限集合裁剪分支](https://arxiv.org/html/2510.24214v1#S3)把局部显著性与集合冗余分开；用于诊断的阈值邻域覆盖率又不同于运行时sum-max目标，不能将两者都叫coverage便当成同一验收。选择发生在视觉编码之后，原encoder计算并未省去，保留位置、crop/frame及坐标映射仍须交给后续语言模型。

cosine覆盖大量背景也可能丢掉决定答案的小字或相反属性，query-agnostic CLS不保证每问充分；候选权重乘边际增益也不能自动继承普通coverage贪心最优界，负cos与零初始化的边界未闭不补配方。全部pair相似构造和多轮候选比较可能增加平方级工作，training-free不是免费选择。受测归一均分接近仍伴OCR/视频或具体模型反退，POPE计时601.9到188.8秒同时由86.4降至81.3，不签等质量净速。完整视觉编码、scorer/选择与驻留、后续Prefill/Decode和独立细节/稀有目标回归均计费；覆盖、位置或净质量失配时扩大保留集合、保完整视觉输入和原模型，不让较分散选点或较短序列批准语义完整与执行安全。

<!-- source-family:SF-2025-ARXIV-2510-24214 -->

补足集合覆盖还可利用视觉encoder不同深度的读取结构，而不只在同一层把相似度最低的点补进来：先以较晚层attention提出global代表，再把这些位置作为parent，沿较早层的attention寻找并去冗余地补充局部detail索引。[BtsPruner的受限分支](https://arxiv.org/html/2611.04537v1#Sx4)最后合并去重、恢复原索引次序，从同一份encoder末层feature中取值交给projector；早层只提供选择依据，不意味着混入早层feature或免掉完整视觉编码。层间attention集中变化可提出选择边界，却不是global/local语义分工的因果证书，固定budget下还须分别验全局关系、小字/局部细节及真实任务。

跨层attention收集、相似度候选筛选、递归和索引驻留也要计费，transition多解、去重后不足预算及projector适配未闭时不补成通用执行配方。原局部组件对照支持补充detail的可行性，不证明统一mix最优或逐例无损；高分辨率某预算的CUDA倍率与另一模型极少token的质量保留不可拼接，较宽预算也有慢于同类selector的反侧。完整encoder、选择、Prefill/Decode和细粒度回归须一起验收，层位、source/crop身份或净质量费用不合时，扩大保留量、回单层已验选择器或完整视觉输入，不由角色名称、多层观察或短序列批准无损语义和服务SLO。<!-- source-family:SF-2026-ARXIV-2611-04537 -->

### 视觉裁剪之后，为什么还要检查 Grounding

图像编码、视觉 token 选择和语言 Prefill 是三段不同的成本与状态边界。前面的集合覆盖、谱分散度和跨层索引尝试保住视觉证据，却不能代替目标定位检查；反过来，需要重新观察时，也不一定要改动整个 Decode 算法。

把 grounding 错误只归因于 decode，会错过视觉目标在第一次表示构建时已经丢失的情况。层级干预显示，目标选择的关键状态可能在 prefill 形成；attention-guided second prefill 可以重新读取候选区域，再让 decode 消费更新后的 grounding state。<!-- semantic-body-binding:SF-2026-ARXIV-2605-12549 -->

重复 prefill 增加计算与尾延迟，attention signal 也不等于正确坐标。所测 GUI 模型与任务不能外推所有 VLM；second pass 没有稳定改善定位或超出预算时，应回退单次 prefill、外部 detector 或显式 region proposal。

## 稀疏 Prefill 从算法走向 Engine Contract

固定稀疏掩码能直接调已有 kernel，但同一 head 在不同输入上未必读取相同位置；任意逐 query 找 Top-K 则可能把省下的计算还给索引构建和不规则访问。[MInference v1 §3.2](https://arxiv.org/html/2407.02490v1#S3.SS2)把两个决定分开：离线在相近的实际 kernel FLOPs 预算下，为每个 head 选择结构和参数（首部加局部窗、全局列和斜对角线，或块稀疏）；需要动态位置的分支再按当前输入估计坐标，把索引交给匹配的 GPU kernel。这不要求重训骨干，也不必为每个输入冻结同一组稀疏位置。等 FLOPs 不是等墙钟，校准样本不能为长尾输入签字；代理会漏位置，索引构建与布局开销也不能由较稀掩码自动抵消。短 prompt、模式变化或目标设备上的索引净收益不足时，规则静态掩码或 Dense Prefill 仍是基线。<!-- source-family:SF-2024-ARXIV-2407-02490 -->

多模态 prompt 还要区分：稀疏模式在哪个维度跨过模态边界。若仅 Q 侧发生断点，只需把同模态查询行分组供 kernel 消费；若 Q 和 K 两侧都断开，[一个联合分组分支](https://arxiv.org/html/2504.16083v1#S3.SS2)还要成对重排 K/V，并按查询与键的模态对选择读取域；其无断点或仅 K 断点分支并不走同样重排。物理行列改变后，逻辑位置、允许读取的跨模态键和 Q 的回写位置都不能跟着改变，直接对新顺序套三角 mask 会让可见集合变错。分组只处理布局，按模态末段近似选择索引仍可能删掉证据；掩码、索引元数据和回退计入成本，质量分别以位置可辨和实际视频问答检验，失败回到更保守选择或 Dense Prefill。<!-- source-family:SF-2025-ARXIV-2504-16083 -->

动态稀疏只定义“算哪些 attention”，还没有解决低精度数值修正、GQA packing、paged KV 与 continuous batching 如何共存。进入 serving engine 后，selector 输出必须绑定 page layout 和 batch identity，FP8 等低精度路径还需 correction；否则算法级稀疏会被 page fragmentation、batch divergence 或错误选择抵消。

运行时应把 selector 当近似建议：可检测的 miss、数值异常或经校准的风险信号越过预算时回退 dense prefill，离线质量回归则决定该路径是否准入。不能假设 engine 实时知道真实答案或被遗漏的证据；没有可观测触发器时，dense replay 并不是自动存在的质量保证。该路径适合长上下文且稀疏结构稳定的 workload；短 prompt、模式漂移或 fallback 频繁时，dense kernel 仍可能更快、更可预测。

生产合同还要明确 selector 构建时间、索引 residency、batch/page layout、命中置信、fallback rate 与 dense replay cost。论文级“少算了多少 Attention”若没有把这些状态放进 TTFT、goodput 和 tail SLO，就不能证明 serving 收益；selector 漂移或 page fragmentation 使净收益转负时应自动回退 dense。<!-- semantic-body-binding:SF-2026-ARXIV-2608-19758 -->

## 工程验证

Prefill benchmark 应同时记录 `T_p` 分布、batch tokens、queueing、kernel time、first-token sampling 与 TTFT 分位数。正确性验证则应比较 chunked/non-chunked、cached/non-cached 路径在相同 sampling 条件下的 logits 或 token sequence。

这里要把两类验收分开：仅改变 layout、执行顺序或缓存读取的路径，应检查相同位置与历史下的数值一致性，并说明浮点容差；稀疏、跳层、预测 KV 和永久裁剪已经引入近似，应在相同任务与证据条件下检查质量、关键细节和后续 Decode，而不是要求形式上相同的 tensor shape 就算通过。两类路径都需把预处理、校准产物、索引和 fallback 的费用纳入各自适用的冷/热边界。

不能仅凭 GPU utilization 判断配置。一个长 Prefill 把 GPU 跑满，同时让所有 Decode 请求错过 TPOT SLO，仍是系统层失败。

比较上例的整段与拆块时，先固定相同 artifact、token IDs、位置与精度，验 `c` 的输出和后续读取在容差内保持；再测同一真实流量的时间。若只是排队让首输出变慢，优化单个 kernel 不会直接解决；若是其他请求两次 Decode 的间隔被长块拉大，才值得比较 chunk 带来的不同节奏。先读主线到此已可进入[第44章](./44-decode.md)，读完 KV 写入，再决定是否需要返回压缩或有损选读的分支。

## 本章在知识树中的位置

```text
request admitted
-> prompt tokens [B,T_p]
-> Prefill parallel compute
-> first-token logits
 + initial per-layer KV state
-> Decode loop
```

[第42章](42-what-happens-during-inference.md)定义完整请求状态机，本章负责从 tokenized request 到可 Decode state；[第45章](45-why-kv-cache-speeds-up.md)接手持久 KV 的容量与复用，[第55章](55-pd-disaggregation.md)接手跨设备 PD 部署。[第44章](44-decode.md)将先解释为什么后续输出不能继续沿用同样的大块并行方式。

## 自检问题

1. Prefill 为什么能并行计算所有 prompt positions 而不违反 causal mask？
2. Prefill 的两个核心输出是什么？
3. 为什么只使用最后位置 logits，却必须保存所有位置 K/V？
4. 主要计算项如何随 `T_p` 增长？
5. 为什么“compute-bound”必须注明 workload 条件？
6. Chunked Prefill 在 TTFT、TPOT 和 throughput 之间怎样取舍？
7. PD handoff 前为什么要验证 model 与 KV layout identity？
8. Prefix hit 或 chunked prefill 下，为什么 `q_len` 可以小于 `k_len`？
9. 为什么中间 Prefill chunk 不能把 sampler 输出提交为 completion token？
10. Sparse Prefill 的 selection overhead 为什么必须进入 TTFT，而不能只比较 attention kernel？
11. 为什么完整 Prefill 上验证的 sparse index path 不能直接外推到 `q_len < k_len`？
12. Hybrid block 中复用 active-token map 为什么会改变 per-layer KV-slot identity？

## 小结

Prefill 利用已知 prompt 的 token-parallelism，高效形成第一个生成分布和初始 KV state。它比 Decode 更容易形成大矩阵计算，但长 prompt 会增加 work、显存和 scheduler occupancy。

因此要先区分两类优化：chunk、packing、放置与访问重排主要重新安排完整工作；输入压缩、稀疏 support、跳层与永久裁剪则改变模型消费的证据或近似状态，必须额外承担质量与失效预算。是否值得采用，最终取决于包含准备、状态构建和回退在内的请求成本，而不是孤立的 FLOPs 或 kernel 倍率。

Chunked Prefill 不改变模型语义，而是重新安排 work 的时间粒度。下一章进入 Decode，观察瓶颈怎样转向逐 token 访存与调度。

## Review notes

- `SF-2025-ARXIV-2501-15383` — [Daily 2025-01-28](../../papers/2025/01/28/README.md)，[随发布给出的原报告](https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen2.5-1M/Qwen2_5_1M_Technical_Report.pdf#page=8) §5.2、图 5、式 2–4/算法 1。只采用位置信号分责与按目标长度离线校准；不从宣传长度或多优化组合采性能倍率，未复现。

- `SF-2025-ARXIV-2510-24214`，Daily2025-10-30补Oct29，2+1+2=5；exact-v1 §3/§4关键/C3–5/F必要R132；限saliency-v-集合覆盖边际选择，保阈值诊断-v-summax/负cos初始化/非最优保证、allpair与K轮费用、OCR/Qwen/video反侧和POPE质量随计时退，不采完整recipe/语义完备/等质净速。4A100/b1有限，不补precision/请求SLO，未核全图像素/源码/复现；完整PRE/SAVE/自读/唯一POST据本日后到实际层。

- `SF-2025-ARXIV-2510-25979` — Daily2025-11-01补Oct31；AttnCache exact-v1 §3–6/Alg1–2/T1–8与必要图说明，2+2+2=6，prefill-only跨输入map×当前V具体gap深入；不采approx map=KV/semantic truth、常规decode或headline净速。保检索/长度shape未闭、二次map容量、virtual-big-DRAM计时与质量反退/协议分账及全部制备运行费。未核代码/图像素/复现，必要/PRE/SAVE/POST只依本日唯一reader真实记录。

- `SF-2026-ARXIV-2610-24499` — Daily2026-10-21，exact-v1 §3–5/6.4–6.6/T6/8/9，6分；construction/live peak、O(S)/finiteprecision/TTFT反侧及单请求范围；R76必要Source/owner/PRE通过，无code/复现，实际POST另见本日REVIEW。

- `SF-2026-ARXIV-2610-26754` — Daily2026-10-21，exact-v1 §3.1/§4.1–4.3/Eq3–10/§5.2–5.4与AppB/C2/C4/D1/D4/E必要域，2+2+2=6，具体可训练永久裁剪差额深入。Source分担见本日EVIDENCE_BATCH B2；保手选层位、non-prunable、FA/recurrence状态区别、top-k非精确可导、co-adaptation非原checkpoint保持及局部遗漏。未采用未闭温度lowering/训练设备口径或倍率保证，未核实现/复现。reader实际必要原件/当前owner/三处收窄逐字PRE通过，reader R25已实际核验新增、完整两侧与本人注，写后通过，不授日级。

- `SF-2026-ARXIV-2610-09757` — Daily `2026-10-09`；[exact-v1](https://arxiv.org/html/2610.09757v1) §2～6/8～9必要理论与反例，2+2+2=6。root作者必要Source/实际owner/PRE由supplement_20260311非作者独核通过；仅独立observer同时层验收、后层条件与首token保证的边界，不认证实现、实测收益或整段生成。原ASL与视觉谱裁剪分支保留，root只写已核单段；supplement_20260311非writer实际164～198完整邻接、新180及本注回对有效原证，POST通过。

- `SF-2026-ARXIV-2602-20515` — Daily `2026-02-26`；[FAST-Prefill exact-v1](https://arxiv.org/html/2602.20515v1) IV-B/C、TableI–III与V必要方法/反侧。原2+2+2=6，finite job图与remaining-use驻留具体差额深入；只selection后KV-major schedule，非未来请求oracle/全float语义证明。W8A8相对BF16质量退步、CPU indexing混杂、cache/95%URAM与构建/packing全费近正文；未核代码或复现，不授通用GPU/batch/SLO。root actual必要源/owner PRE及正文398/400、完整388–410/自身439末注非作者POST通过，锁释放；不授日级Gate。

- Fast Forward / predictive FFN sparsity（block-conditioned Prefill FFN working set；Status: Experimental）:
  https://arxiv.org/abs/2602.00397

- Virtual Pipeline Parallelism（prefix-growth-aware virtual stage mapping；Status: Experimental）：
  https://arxiv.org/abs/2608.26523v1
  - 证据边界：作者结果绑定其 MoE、并行配置与硬件；不证明 virtual mapping 在任意 chunk、pipeline 或线上
    arrival/SLO 下都有收益，也不改变 causal dependency 与 KV correctness contract。

- HISA（hierarchical sparse index；Status: Experimental）: https://arxiv.org/abs/2603.28458
- CoSA（ordered proxy mask 与 online-softmax kernel refinement；Status: Experimental）:
  https://arxiv.org/abs/2607.25291v1

本轮补齐 Prefill 的 tensor contract、FLOPs 边界、TTFT 分解、chunked prefill 与长 prompt interference。章节不再无条件称其 compute-bound，也不提前展开 KV 容量和 PD deployment。

2026-07-30 增补 nano-vLLM 的 Prefill data path，说明 cached progress、
scheduled progress、Query/Key 长度和 physical KV slots 如何对齐；项目的具体
Prefill-first policy 不提升为通用结论。

2026-W10 的 FlashPrefill 案例用于补全 discovery/selection/index-build cost、ephemeral index ownership、
approximation failure 与 dense fallback。公开实现与作者实验主要覆盖 batch-1 native forward，并对
`q_len == k_len`、关闭 chunked Prefill/prefix cache 等条件有明确限制；正文不保留峰值倍率，也不把
row-relative threshold 写成跨模型默认策略。

Primary-source entry points：

- DistServe: https://arxiv.org/abs/2401.09670
- Sarathi-Serve, chunked-prefills: https://arxiv.org/abs/2403.02310
- FlashAttention: https://arxiv.org/abs/2205.14135
- Qihang Fan et al., "FlashPrefill: Instantaneous Pattern Discovery for Sparse Attention", 2026
  （Status: Experimental）: https://arxiv.org/abs/2603.06199
- FlashPrefill official implementation: https://github.com/qhfan/FlashPrefill
- Token Sparse Attention（reversible per-layer/per-head Prefill sparsity；Status: Experimental）: https://arxiv.org/abs/2602.03216
- POP / Prefill-Only Pruning（phase-aware layer execution；Status: Experimental）: https://arxiv.org/abs/2602.03295
- UniPrefill（hybrid block token-state propagation；Status: Experimental）:
  https://arxiv.org/abs/2605.06221
- nano-vLLM model runner (`prepare_prefill`):
  https://github.com/GeeeekExplorer/nano-vllm/blob/main/nanovllm/engine/model_runner.py
- nano-vLLM block allocation and prefix reuse:
  https://github.com/GeeeekExplorer/nano-vllm/blob/main/nanovllm/engine/block_manager.py
- nano-vLLM Prefill scheduling and state commit:
  https://github.com/GeeeekExplorer/nano-vllm/blob/main/nanovllm/engine/scheduler.py

### Daily integration evidence trace

- `SF-2026-ARXIV-2603-02631`：[exact-v1](https://arxiv.org/html/2603.02631v1) §3/Alg1、§4–5/Tables1–4、Appendix A.1/A.3/A.5；采用跨 tokenizer 的原文 span 映射与 approximate input identity，不采用无损、原 KV 复用或原 positions 恢复主张。lookahead8、chunk32/pool13，CodeDebug chunk128及 //omitted；15% keep 的 V3.1/R1 精度分别从 67.51/74.37 降至 59.13/62.44。RULER 128k→16k 对照的完整输入另用了 SnapStream，18× TTFT 仅 custom RDU；模型之外的硬件具体配置、batch/concurrency、计时重复/不确定性及 draft/scoring 的独立成本拆分未完整披露，不能把该数当作 GPU 端到端收益。作者必要正文审阅完成；root 已实际对读必要原文、两段与邻接，非作者 POST 通过；未本地复现。

- `2026-05-04 / SF-2026-ARXIV-2605-02960` — exact-v1 `arXiv:2605.02960v1`；正文吸收 Prefill-only MoE 的 weight-gather 条件分支、saturation/drift state 与 activation-dispatch fallback。

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22968` — primary `arXiv:2606.22968v1`; Method=`arXiv:2606.22968v1 — §MOCAP: Wafer-Scale-Chip-Oriented Memory-Orchestrated Chunked Pipelining Framework for Prefill-Only LLM Inference; §3.1 Memory Imbalance Limits Feasible Sequence Length; §4 MOCAP Framework`; Evaluation=`arXiv:2606.22968v1 — §5 Evaluation`; non-proof=`arXiv:2606.22968v1 — §7 Conclusion`; fallback=该 family 的 failure pressure 是：For long-context prefill, communication overhead grows with sequence length and quickly becomes a bottleneck on conventional GPU systems, making wafer-scale chips (WSCs) a promising substrate due to their high communication bandwidth and large aggregate compute and memory capacity. 披露的 evaluation signal 是：It further incorporates Latency-Balanced Chunk Partitioning (LBCP) to balance chunk execution cost under both attention-cost growth and KV reallocation overhead, improving pipeline efficiency. 证据只支持 exact-v1 在披露 workload/model/hardware 范围内的机制与结果，不证明生产尾部、未测分布或形式安全；前提、identity 或预算越界时停止新路径，回退到该 owner 已验证的旧路径并保留失败回执。旧路径在其原约束成立时继续共存。

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-25353**：Primary `arXiv:2606.25353v1`；Method `https://arxiv.org/html/2606.25353v1 — §3 Architecture; 3.1 Weight-Attention Decoupled Organization; 4 Implementation`；Evaluation `https://arxiv.org/html/2606.25353v1 — §5 Experiment Setup; 6 Evaluation`；未证明边界 `https://arxiv.org/html/2606.25353v1 — §7 Discussion; 7.2 Future Works`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。
- **SF-2026-ARXIV-2606-25426**：Primary `arXiv:2606.25426v1`；Method `https://arxiv.org/html/2606.25426v1 — §3 Method; 3.1 Three-level cache blocking; 3.2 Weight pre-packing`；Evaluation `https://arxiv.org/html/2606.25426v1 — §4 Evaluation; 4.1 Experimental setup; 4.7 End-to-end prefill GEMM measurement`；未证明边界 `https://arxiv.org/html/2606.25426v1 — §6 Conclusion; Limitations`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-09441:start -->
- `SF-2026-ARXIV-2606-09441` — Daily `2026-06-09`；primary `arXiv:2606.09441v1`；Books review `books-review:SF-2026-ARXIV-2606-09441`。

  **已吸收的语义增量：** RAG 重复文档的 prefill 可保存 selective index 而非整份 KV。按首版 §4.1–4.4 校正：离线编码局部块与跨文档页，在线两类选中项都重算，并非只重算 query-sensitive cross attention；存储层次与质量边界见 §6–7。
<!-- daily-books-trace:SF-2026-ARXIV-2606-09441:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607.25291:start -->
- `SF-2026-ARXIV-2607.25291` — Daily `2026-07-29`；primary `arXiv:2607.25291v1`；Books review `books-review:SF-2026-ARXIV-2607.25291`。

  **已吸收的语义增量：** 新增证据边界：Direct Evolution: binary proxy mask -> ordered candidate mask -> online-softmax kernel refinement -> budget-aware sparse prefill. 该 delta 已进入 `books/part-05-inference-system/43-prefill.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607.25291:end -->

<!-- daily-books-trace:SF-2026-VPP:start -->
- `SF-2026-VPP` — Daily `2026-08-28`；primary `arXiv:2608.26523v1`；Books review `books-review:SF-2026-VPP`。

  **已吸收的语义增量：** 区分 token chunk 与模型层 stage，说明固定折返放置、就绪操作重排及其配平条件；2026-09-05 纠正原先的跨请求历史复用与迁移成本误述。
<!-- daily-books-trace:SF-2026-VPP:end -->

- `SF-2026-ARXIV-2601-07667` — Daily `2026-01-14`；[ASL exact-v1](https://arxiv.org/html/2601.07667v1) §4.1–4.2、§5/Tables2–9及必要成本反侧。原2+1+2=5，selector-depth与index-reuse具体缺口深入，限方差代理决定永久support裁剪、单遍Full-before与两遍重启的执行身份和预算；不采用B.2小数成本或attention排名=证据。未运行代码/复现；root必要原源/具体owner写前通过，jan01_v3实际正文156–184/新增176及506末注非作者写后复核通过；未授日级Gate。

- `SF-2026-ARXIV-2601-15013` — Daily `2026-01-23`；[RadixMLP exact-v1](https://arxiv.org/html/2601.15013v1) §3.1–3.4、§4.1/4.3–4.4、§5.1–5.2，2+1+2=5；批内 position-wise compact 与持久 KV 复用差额深入。同 causal history/position/model、attention 原布局、copy/index 与低冗余旁路、数值和 vLLM 反侧近正文；不授通用5×或训练已验证。未运行代码或复现实验；root实际必要原源/owner写前通过及正文/前后邻接/末注POST修正通过，root日级语义验收通过（完成态机器检查见Daily）。

- `SF-2026-ARXIV-2602-17196` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17196v1) §3.2–3.5/Eq7–14、§4.6–4.7/Table6与B.3。2+1+2=5，head-centered/row-normalized dualGram scorer 差额深入；nonzero 行条件/guard缺、entropy非语义贡献、64×非端到端及质量/成本反側近正文。root必要源/actual owner PRE通过；作者实际正文/完整邻接已读，root非作者实际正文175–187/末注516 POST通过。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2611-04537` — Daily2026-11-05窗Nov04；2+1+2=5；helper S153 exactv1 Sx3–6/T1–6必要与actualcrossdepth选择gap深入、S154完整两段PRE；作者实际读集合coverage两全前段/HierarchicalIndex完整引导与成本回退及Ch42/44交接接受。仅跨depth循attention取互补索引、统一末层值，保attention非因果/transition和不足budget规则未闭、不同质量-v-速度配置及640反慢/完整encoder全费；未核像素/代码或复现。窄SAVE/fullselfread后sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2025-ARXIV-2512-07011` — Daily2025-12-10补Dec09，2+2+2=6，sole R100 exact-v1§4.1–4.4/Alg1/5.1–5.2/T1–2/5.2.1–2/6标准充分复用，仅exactQK后剪V/exp/PV与normalizer gap深入。保16RULER校准、A10080G/CUDA12.1/FP16/BM128-BN64/Llama3.1-8B、十样本十计时非生产；v1摘要1.10与正文1.13/1.16真实存在但各质量不同、严格≥99%对应1.03/1.05/1.06、不把50%tile算术或NIAH局部换算全服务。未核全代码/附件/复现，不授dense等价或普适99%，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-14082` — Daily2025-12-18补Dec17；2+2+2=6，same sole R52/63标准与真实causal域，writer§4.2–4.3/Alg1/§5必要，仅compressed proxy-v-original QKV消费者gap深入。保future-query影响共享mask/prefix-safe producer未闭、head/压缩配比反退、H200 attention非E2E/decode全KV与全费；未核selector代码/复现，不采因果drop-in/普适99%或缓存缩容。完整PRE/SAVE/fullselfread/actualPOST依本日事实。
