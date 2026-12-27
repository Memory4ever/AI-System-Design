# 第19章 KV Cache

**Knowledge Tree:** Part II 模型：一个 Token 如何变成答案
**Stable Knowledge Node ID:** `MODEL-KV-CACHE`
**Legacy Chapter:** Ch19
**Status:** 本版定稿

**Roadmap Intent:** 为什么生成时要缓存历史 Key/Value，它如何改变推理系统设计。

## 本章要回答的问题

沿用[第18章](./18-decoder-only.md#从训练前向到逐步生成)：`[BOS, The, sky, is]` 产生用于选择 `blue` 的 logits；选出 `blue` 以后才能把它作为下一次 forward 的输入。如果旧四个位置的 K/V 都已经算过，为什么下一步还要重投影？哪些状态能保留，哪些必须随这一步重新生成？

本章的核心判断是：**KV Cache 用逐层保存历史 Key/Value，避免自回归 Decode 重复计算不变前缀；它用显存与状态管理换取更少计算。**本章解释 cache 的模型来源和 shape；Part V 第45章负责 runtime capacity、生命周期、复用与 offload，第47章负责分页映射，第56章负责调度。

## 不使用 Cache 会重复什么

假设 prefix 已有 `t` 个 tokens，要生成第 `t+1` 个 token。最朴素做法是把完整 prefix 再送入所有 `L` 个 Transformer layers：

```text
[x_1,...,x_t]
-> recompute Q/K/V for every historical token
-> recompute all layer hidden states
-> use last position logits
```

下一步 prefix 变成 `t+1`，系统又从头处理 `[x_1,...,x_(t+1)]`。历史 token 的表示在 causal model 中不会因未来 token 出现而改变：位置 `i` 不能读取 `j>i`，因此它对应的 K/V 是可复用的。

完整重算的好处是不用跨调用保存逐层状态，路径简单，适合短序列验证、参考实现或不愿保留 cache 的内存约束场景。如果仍反复重算，生成越长，重复工作越多；输出变长或并发增加后，才更值得用持久状态交换这部分计算。

这个复用结论依赖第17章的前缀不变性（prefix invariance），而不只是配置里有三角 mask：参数和 adapter、前缀 token 与位置、读取规则不变，且执行路径没有跨未来位置的统计或状态污染。固定推理条件下，追加后缀才不会改变已缓存前缀。Cache 是对这份计算结果的复用，不能使本来会变化的结果强行不变。

逐层看，这个不变量可以递推：历史位置的输入 embedding 与位置不变，第一层在相同合法前缀上得到相同输出；下一层又接收相同历史输入，因而历史 K/V 继续不变。逐位置的 Norm 与 MLP 不打破这条链。它说明为何要缓存每层的 K/V，而不是只保存第一层的投影；若某个组件会跨未来位置汇总统计，这个递推就不再成立。这里的“相同”先指相同模型函数；不同数值精度或 kernel 求值次序仍可能带来浮点差异，不保证逐 bit 一致。

把“追加”换成“改写”就能看到这条链在哪里断。假设把第三个 token `sky` 换成另一个单 token `sea`，第四个仍是 `is`。在第一层投影前，`is` 的输入和位置没变。设一个教学用的头对这四个位置打分相同，四个 Value 在某一维为 `[0,0,4,0]`；只把第三项换成 0，`is` 这一行的加权和就从 1 变成 0。于是第二层给 `is` 投影出的 K/V 也可能变，不能因为它的 ID 没变就把原来的第四行接回去。按完整的逐层前缀复用，安全的做法是留下前两行，从改动处重算。

## 为什么缓存 Key 和 Value

第14章单 head Attention：

```text
Attention(q_t,K_<=t,V_<=t)
= softmax(q_t K_<=t^T / sqrt(d_h) + mask) V_<=t
```

处理当前位置 `t` 的输入 token 时，`q_t` 读取历史位置及自身的 K/V，最后得到用于选择 `x_(t+1)` 的 logits；此时并没有 `q_(t+1)`。历史 K/V 已由各自 hidden state 投影得到，可以追加保存：

```text
K_cache = [k_1,k_2,...,k_t]
V_cache = [v_1,v_2,...,v_t]
```

当 `x_(t+1)` 已被选出并送入下一次 forward 时，新一步才计算：

```text
q_(t+1), k_(t+1), v_(t+1)
```

然后：

```text
K_cache <- append(k_(t+1))
V_cache <- append(v_(t+1))
```

本层的 `q_(t+1)` 随后读取 `K/V_<=t+1`，其输出再进入后续层；全部层处理完，才得到用于选择 `x_(t+2)` 的 logits。下面的 Prefill/Decode 一节会把这段逐层过程放回完整生成时序。

## 为什么不缓存历史 Query

Query 表示“当前位置要读取什么”。处理输入 `x_(t+1)`、为再下一个 token 计算 logits 时，需要的是新位置的 `q_(t+1)`；历史 `q_i` 已经完成过自己的读取，不会被未来位置再次用作 Key 或 Value。

同理，历史 Attention output 和 MLP output 也不直接供新 Query 匹配。标准自回归 Attention 跨 Decode 步读取的是每层历史 K/V，因此这份 cache 保留的是它们；位置、有效长度和请求身份等控制元数据仍不可缺少。

这不是说其他中间状态毫无价值，而是它们不属于标准自回归 Attention 的最小可复用状态。

## 每层 Cache 的 shape

设：

- `B`：当前 cache batch/request 数。
- `T`：已缓存 sequence length。
- `H_kv`：Key/Value head 数。
- `d_h`：每个 head dimension。
- `L`：Transformer layer 数。

每层逻辑 shape 通常表示为：

```text
K_cache_l [B,H_kv,T,d_h]
V_cache_l [B,H_kv,T,d_h]
```

若旧 cache 已有 `T` 个位置，新输入的 Query 为 `[B,H_q,1,d_h]`，其中 `H_q` 是 Query head 数；加上当前位置 K/V 后，每个 Query head 的 score 行覆盖 `T+1` 个合法位置。GQA/MQA 按第15章的映射共享 KV heads，不要求 `H_q=H_kv`。

有些实现使用 `[B,T,H_kv,d_h]` 或分块 layout。逻辑元素数量相同，物理 layout 会影响 kernel 和 memory manager。

整个模型需要为每个 Attention layer 保存一组 K/V：

```text
KV elements = 2 * L * B * T * H_kv * d_h
```

若每个元素占 `b` bytes：

```text
KV payload bytes = 2 * L * B * T * H_kv * d_h * b
```

公式里的 `2` 表示 Key 与 Value，不是 double buffering。

该式以所有 `L` 层都使用全历史 Attention、相同 KV head 数、K/V 维度和 dtype 为基线；若各层结构不同，应逐层求和。滑动窗口、不同 K/V 宽度或混合 recurrent state 不能直接套用这一同构公式。

这里数的是模型需要保留的 K/V。`2 * H_kv * d_h` 表示一个 token、一个 layer 留下两组各含 `H_kv * d_h` 个数值的状态；乘以元素字节数得到它们的有效载荷，既不是 runtime 的实际分配量，也不是 Shannon entropy。KV dimensions 可能相关或冗余，不能单凭 shape 推出多少 bit 是独立、可压缩或对任务有效的信息：

```text
logical elements       = 2 * H_kv * d_h
K/V payload bytes      = logical elements * b
effective information  = cannot be derived from tensor shape alone
```

这个写法假设 batch 内每个请求都按同一长度 `T` 计量。若活跃请求长度分别为 `T_r`，更准确的逻辑元素数是：

```text
KV elements = 2 * L * H_kv * d_h * sum_(r=1)^B T_r
```

`B*T` 可以是等长 batch 的精确值，也可以是按最长请求补齐后的槽位数。逐请求求和会把共享前缀重复计入逻辑载荷；实际分配要按不同的物理块计数，再考虑块内空位、对齐、副本和元数据。

## 一个容量小例子

取一个极小模型：

```text
L = 2
B = 1
T = 4
H_kv = 2
d_h = 3
b = 2 bytes
```

KV Cache 为：

```text
2 * 2 * 1 * 4 * 2 * 3 * 2
= 192 bytes
```

这个模型每个位置的 K/V 合计 48 bytes。若各层按 16 个位置一块预留，4 个位置只写入 192 bytes，两层合计却已预留 `16 × 48 = 768 bytes`（不计对齐与元数据）。将 `T` 从 4 增到 8，有效载荷增至 384 bytes，仍不需要新块。模型解释载荷为何随长度增长；[第47章](../part-05-inference-system/47-pagedattention.md)解释分配粒度和跨请求共享怎样改变显存占用。

## Position 与 Cache 的一致性

采用 RoPE 的模型通常缓存已旋转的 K；采用其他位置机制时，应按其实际作用位置解释缓存，不是所有机制都把位置信息写入 K。Decode 新 token 必须使用正确 position index，否则新 Query 与历史 Keys 的相对几何错误。以从 0 开始连续编号的 prompt 为例，`is` 在 3，接下来的 `blue` 应在 4。即使这次输入只有一行，把它误编号成 0，也会把 Query 与 `is` 的位置差从 `4−3=1` 改成 `0−3=−3`，并把错误的旋转写进 `blue` 的 K。反过来，只要历史位置和旋转规则不变，同一请求继续追加并不要求重算旧 K。

跨请求的 Prefix reuse 则更严格：模型配置、token ids、position ids、adapter 和相关 Attention 语义都要兼容。文本看起来相同但 normalization、special tokens 或起始 position 不同，cache 都未必可复用；除非模型与 runtime 明确定义并验证了位置变换，不能把位于不同 offset 的 K 当作同一对象。Prefix Cache 是对这段已验证 KV state 的物理复用索引，不是另一种 Attention 语义，也不是“按文本相似度命中”的语义缓存。

## Prefill 与 Decode 怎样写 Cache

Prefill 已知完整 prompt，可以并行计算 `T_prompt` 个 positions：

```text
prompt ids [B,T_prompt]
-> all layers
-> write K/V for every prompt position
```

完成后，每层 cache 长度为 `T_prompt`。

这里有两个出口：最后一个有效位置的一整行 logits 供选择首个新 token `y1`，逐层 K/V 则只覆盖已经处理的 prompt。把 `y1` 填入 token 序列，并不会自动把它填进 cache；若继续生成，将它送入下一次前向，才会写入它的逐层 K/V，并得到选择 `y2` 的 logits。若选出 `y1` 就停，不必再运行一次前向。下面“一个新 token”指本步输入，不是本步尚未选择的输出。

Decode 每步只有一个新 token：

```text
new token [B,1]
-> compute one new K/V per layer
-> read historical cache plus the current position K/V
-> append new K/V
-> cache length T <- T+1
```

因此 Prefill 主要批量创建状态，Decode 逐步读取并增长状态。Part V 会进一步分析两阶段的 compute、bandwidth 与调度差异。

物理上可以先追加再读取，也可以让 kernel 读旧 cache 时直接使用当前 K/V，随后完成写入。后一种情况下，某层已算出新行，其他层可能还没写完；只有各层都写好，下一步才能把新位置当作完整的历史来读。两种次序都要让当前 Query 看到当前位置，不能因为伪代码先后而漏掉自注意力的对角项。

把开篇的四个 prompt 位置代回极小模型，按普通单步生成算到停止、尚未回收的时刻。Prefill 写入 `4 × 48 = 192 bytes`。接下来只数**又有几个位置实际走过前向**：

- 若第一步选中 EOS 就停，EOS 没有作为输入送回，逻辑载荷仍是 `192 bytes`。
- 若先选中 `blue`，刚选出时也还是 `192 bytes`。把 `blue` 送回后，它的 Query 读取五个位置，各层为它合计新增 `48 bytes` 的 K/V，并产出下一 token 的 logits。此时选中 EOS 就停，输出虽有两个新 ID，却只多写了一个位置，合计 `240 bytes`，不是 `288 bytes`。

两种情况下，前面按 16 个位置预留的块都还够用。[第45章](../part-05-inference-system/45-why-kv-cache-speeds-up.md)会继续核对 runtime 的字节、生命周期和释放条件；[第47章](../part-05-inference-system/47-pagedattention.md)负责实际页映射与安全回收。

## 计算复杂度怎样变化

沿用上面的时序，用 `t` 表示这次前向结束时的前缀长度，包含刚处理的输入。无 cache 时，重新运行长度 `t` 的完整序列。每个头有 `1+2+…+t=t(t+1)/2` 对因果上可见的 Query 和 Key，成对计算随 `t` 平方增长，MLP 和投影也对全部 `t` 个位置重做。

已有前 `t−1` 行的 cache 时，只需为新 token 做投影和 MLP。最后一行的 Query 仍要和 `t` 个 Key 打分，再加权读取 `t` 个 Value。每次匹配和加权的向量宽度为 `d_h`，所以：

```text
per-step attention ~ O(t * d_h) per head
```

跨输出长度求和仍随总生成长度近似二次增长，因为每个新 Query 要读取更长历史；KV Cache 没有让 Attention 变成常数成本。它消除的是对历史 token projection 与 hidden states 的重复计算。

所以应避免模糊地说“KV Cache 把所有推理从 O(n^2) 变成 O(n)”。必须注明是在比较单个 Decode step、Attention 部分还是完整生成过程。

以回灌 `blue` 为例，一层一个头完整重算会做 `1+2+3+4+5=15` 对有效匹配，缓存路径只做最后的 5 对。这里的 5 对包含 4 对旧历史和 1 对自身，不表示从显存搬了 5 行旧 cache。若首步就是 EOS，两条路径在 Prefill 后都不必再做匹配，也就没有重复计算可省。

一般地，固定 prompt 长 `P`，之后处理 `N` 个新输入位置，单头的有效匹配对数为 `sum_(i=1)^N(P+i)=NP+N(N+1)/2`，再乘以头宽度可估算主要计算量。无 cache 若每步都重跑完整前缀，成对项则随 `sum_(i=1)^N(P+i)^2` 增长。这两笔账都只算生成段，不含初次 Prefill。还要加投影、MLP、词表读出和状态搬运；这个算式解释重复工作，不直接预测墙钟倍率。

## MHA、GQA、MQA 怎样影响容量

这里用 `H` 简写前面的 Query 头数 `H_q`。第15章已经定义：

```text
MHA: H_kv = H
GQA: 1 < H_kv < H
MQA: H_kv = 1
```

在其他变量相同时，KV bytes 与 `H_kv` 成正比。假设 `H=32`：

```text
MHA H_kv=32
GQA H_kv=8   -> cache约为MHA的1/4
MQA H_kv=1   -> cache约为MHA的1/32
```

在中间一行，4 个 Query 头共用一组 K/V，仍会用各自的 Query 算出 4 行分数。因而账面缩到四分之一的是持久 K/V 的元素数，不是注意力的匹配对数；实际读几次还取决于内核是否复用同一份数据。这个比较也不含对齐、分块和元数据。减少 KV 头可能影响模型质量与训练方式，属于架构取舍，不是运行时免费压缩。

## Cache 没有解决什么

第一，它不减少模型权重。Decode 每步仍要执行每层 projection、MLP、Norm，并读取大量 weights。

第二，它不消除自回归依赖。下一 token 仍要等待上一步 token 被选择。

第三，它不消除历史读取。每步 Query 仍要访问已有 K/V，长上下文会增加 memory bandwidth。

第四，它不保证容量可管理。不同请求长度、生命周期和并发会造成动态分配、碎片和调度问题。

KV Cache 把重复计算问题转化为显存与状态问题，而不是让推理免费。

首次阅读可从这里继续到[运行时要接走的状态](#从模型状态到-runtime-对象)和[生成循环的另一个出口](#本章在知识树中的位置)。下面的投影位置变更以及[架构级状态分支](#哪些状态可以省掉必须由模型决定)，都要重新证明模型接口不被破坏；它们不等于引擎在不改模型时可以随意缩短原 KV。

如果保留的是投影前的输入，容量比较还会反转。设每层输入宽度为 `H × d_h`，各表示精度相同。对上面的 32 头 MHA，一个位置存输入只要 `32 × d_h` 个数，显式 K/V 则要 `64 × d_h` 个；但换成 8 个 KV 头的 GQA，显式 K/V 只需 `16 × d_h` 个，存输入反而贵一倍。即使在 MHA 上少读了一半历史数据，每次读取都要从原层输入重新投影 K 和 V。

[OptiDecode 的受限光电设计](https://arxiv.org/html/2611.19279v1#S4)探索用常驻权重的专门矩阵阵列承担这份再生，这并不说明在普通 GPU 上重算也能获益。按输入维分片时，同一位置的分数是各片贡献之和；例如两个位置在两片上分别得 `[2,0]` 和 `[0,2]`，相加后 `[2,2]` 应各得一半概率。若各片拿自己的 softmax 加权自己的 V 分量，第一片会偏向前者，第二片偏向后者。必须先合成完整 QK 分数再归一，把同一份概率交给各 V 分片并合并输出。

只有转换、重放和归约都跟得上输入激活的读取速度，带宽才可能决定流水线速度。还得计入启动与排空、重投影、转换、片上驻留、权重配置、缓冲和校准的成本。GQA 或低维表示已经缩小了 K/V，不能照搬 MHA 上的容量收益。数字计算的等式也没有考虑光学噪声，仍要验证数值误差和完整任务质量。光学模型与 roofline 估算都不能代替实物设备或完整服务的测量；条件不合时，保留各层显式 K/V 与已验证的数字路径。<!-- source-family:SF-2026-ARXIV-2611-19279 -->

## 从模型状态到 Runtime 对象

模型公式只要求 K/V 可访问，生产 runtime 还必须决定：

- Cache 放在哪张 GPU。
- 怎样分块、分配与释放。
- 请求能否进入 batch。
- Prefix 是否可以复用。
- 是否 offload、迁移或跨 Prefill/Decode worker 传输。
- 抢占和失败时怎样处理状态。

这些属于第45～47章及后续推理系统。本章不提前展开 PagedAttention 或 scheduler，只建立它们必须管理的对象来源。

## 哪些状态可以省掉，必须由模型决定

前面让多个 Query 头共用一组 K/V。沿着这一思路继续问：还有谁能共用一份历史？在刚处理完四个 prompt 位置的小模型里，删掉第二层的 K/V 立刻能省 96 bytes，却让该层的下一个 Query 无处读取。能否少存，取决于谁能替第二层产生它要读的内容。接下来分别看跨层共享、改变表示与跨模型消费，最后再看旧位置的可见性是否真的稳定。

其中 latent 指用较窄的数值表示保存历史内容，再由与之匹配的读取函数消费，不是自动保真的压缩文件。另一项反复出现的前提是 looped 模型：同一层栈对一个 token 重复执行多轮，参数虽共享，各轮 hidden state 却不同，朴素实现仍需分别保存各轮 K/V。以下比较会区分“不同层共享”“不同 loop 共享”和“改写状态表示”，不把它们当作同一种优化。

### Depth-wise KV Sharing 是 Model Contract，不是 Runtime Eviction

假设训练时让第二层学会读取第一层的 K/V。回灌 `blue` 时，第一层先给它写出新行，第二层用自己的 Query 读第一层的五行，而不再维护第二份历史。按这个新模型，缓存只从 96 增到 120 bytes，但两层各自的 Query 头数没变，依旧分别计算注意力。原模型第二层是在第一层输出上做投影，直接换成第一层的 K/V 即使形状正确，数值和含义也未必相同。

```text
trained routing/sharing policy
+ layer/head/model revision
→ physical KV ownership and layout
→ decode reads under the same mapping
```

因此运行时只应按 checkpoint 允许的映射确定存哪几层。训练时也可以让 Query 随机读取本层或更早层的 K/V，以适应多种共享布局；部署时则选定留存层，未留存层读最近的前序留存层。[Stochastic KV Routing](https://arxiv.org/html/2604.22782v1) 给出的是这种训练适应性的实验证据，不保证任意布局都能保住质量，尤其不能套在未经这种训练的模型上。

少存一份历史可降低常驻容量，能否少搬一份还取决于不同层能否复用已加载的值。若共享映射变了，旧前缀也可能来自另一条计算路径；必须重新核对模型版本、层和头的归属、缓存身份、内核分派与图捕获。需要逐层保真、没有兼容的权重或后端不支持这种布局时，保留各层独立 K/V。

**谁写出下一行？** 若所有重复执行的核心层都想读最后一轮最后一个核心层产出的 K/V（称为 donor），当前 token 在较早层还拿不到自己的 donor。一种做法是只向 donor 借历史，当前位置仍用本层 K/V。训练时先按普通注意力算完一遍，留下整段 donor；再从同一初始状态重跑，让每个核心层读取第一遍的历史。

把两个已知 token `a,b` 接在同一前缀后。训练第二遍处理 `b`，读的是普通注意力写出的 `a`；部署处理 `b`，读的却是 `a` 在共享历史上算出的新 donor。即便两次都喂真实的 `a`，缓存也可能不同。训练末段可惩罚两遍 donor 的差异，约束的是见过的历史上的局部误差，不能保证误差在递归续写中不累积。

[FineWeb 上的对照](https://arxiv.org/html/2610.33360v1#S4.SS3)固定共享读取规则，反复用上一遍结果更新 donor，增加一致性约束后，下一遍的损失升幅变小。这支持缓存历史会影响损失，不能据此把差距全归给这一个因素。在逐步喂入真实 token 的续写实验中，相对完整缓存的额外损失缩小了，但使用完整缓存时的损失本身也略有上升。作者还测到过少存 K/V 却让 Decode 更慢的情况。两遍训练、辅助目标和临时工作区都有代价，验收时要测逐步续写的损失与延迟，不能只看并行分块的损失或缓存份数。若历史失配或质量不稳，就保留逐层、逐轮独立缓存。<!-- source-family:SF-2026-ARXIV-2610-33360 -->

也可以不重训，只在现有循环模型上试一种近似。把一轮中所有核心层的 K/V 合称一个平面（plane）。对最近 W 个历史位置，Query 读取与自己同轮的平面；更老的位置只留最深轮的平面，所有轮都读它。参数共享并不保证这个近似足够好。在测误差之前，先要保证运行时真的执行了这条规则。

**整块验证能否复现逐个验证？** 把入口 token 和 γ 个草稿放在一块，模型按轮推进。以 γ=2 为例，块为 `[x,a,b]`。在第一轮处理 `b` 时，`x` 的第一轮 K/V 已经可用，最深轮的却还不存在。若只保留最近一个位置的全套状态（W=1），按逐 token 规则，`b` 对两步外的 `x` 应读最深轮。这时改读第一轮就换了规则。把 W 增至 2，块内最大距离也只有 2，所有块内读取都只需当前轮。

一般地，W ≥ γ 足以覆盖块内依赖。块外某位置若对块中任一 Query 仍在窗口内，它离块入口只会更近，所需各轮状态在入口就已保存，必须保留到读取完成；更远的位置始终能读最深轮。在因果计算、相同已提交前缀和逐位置初始化、关闭随机层的条件下，两种调度在精确算术下复现的是**同一近似策略**，不是原来的逐轮完整缓存。浮点内核的执行形状改变仍可改变轨迹。这里没有假定草稿正确，哪些位置能提交由第48章的接受算法决定。

[平面共享研究首版](https://arxiv.org/html/2610.34436v1#S4)在固定后续 token 的重放中观察到，近期窗口能减少少数位置的大误差。[修订版](https://arxiv.org/html/2610.34436v2#S5.SS3)把窗口放进真实解码循环后，并未得到相应的端到端收益；在另一个模型上，敏感的 prompt 位置大多早已滑出小窗口。近期位置未必是最需保真的位置。

应固定平面读取规则、前缀与新增 token 的组成、数值参考和提交边界，分别验证原模型质量、物理容量和完整的草稿及验证开销。模拟缓存行为或算出理论容量，不能替代显存和吞吐实测。若敏感位置漏保、浮点偏差过大或没有净收益，仍可用逐轮显式 K/V、训练过的共享布局或普通逐 token 解码。重放的 KL 散度变小和同策略调度一致，都不证明这种窗口普遍无损。<!-- source-family:SF-2026-ARXIV-2610-34436 -->

**谁收到梯度？** 让深层直接复制浅层 K/V，分别训练两次：一次让损失沿这条读取路径回传，另一次在复制处截断梯度（detach）。同一组参数下，两者前向读到的值相同，反向时却只有前者能让浅层投影直接收到深层的这份梯度。若许多层共读少数全局锚点，梯度会集中到锚点；换成分散的远距配对，受影响的生产层也会改变。[DepthGraft 的复制对照](https://arxiv.org/html/2611.03142v1#S4)在所测设置下支持保留这条反向通路，K/V 有效秩的相关变化本身不能解释质量改善。

该设计进一步把浅层和中层的 K/V 按通道加权组合，重建深层 K/V。对旋转的一对 Key 通道，同一来源在两维上共用一个系数，才能让这次缩放与 RoPE 旋转交换次序。历史所需的源状态都准备好后，深层不必处理整段 prompt；但要得到选择 `blue` 的 logits，最后的 `is` 仍须经过深层。Decode 时也要付重建费用。

增加来源或阶段并不总能改善质量。源状态驻留、重建系数、训练和流水线各阶段的放置都要算，特定虚拟流水线（VPP）中的共置不保证别的拓扑也能免通信。缓存或 Prefill 时间减少不能代替完整显存、服务速度和训练稳定性验证。若数据、拓扑、位置规则或质量预算不合，保留原模型的逐层显式 K/V，或选已验证的共享、低维表示分支。
<!-- source-family:SF-2026-ARXIV-2611-03142 -->

### KV 的逻辑最小状态可以由训练结构重新定义

GQA/MQA 仍为每组头保留显式 K 和 V。能否只存 V，查询时再得到 Key？若直接令 K 等于 V，就强迫同一组特征既负责被找到，又负责被读出。[Grouped Value Attention](https://arxiv.org/html/2609.13285v1#S3) 给每个 Query 头学习一个映射 `M`，让该头的内容 Key 成为组内 Value 的线性变换。把向量写成行向量，对任一历史位置 `j`：

`k_j = v_j M`，于是 `q k_jᵀ = q (v_j M)ᵀ = (q Mᵀ) v_jᵀ`。

这一步只需变换一次当前 Query，就能直接和整组历史 V 打分。如果在重建 K 后再按每个位置旋转，式中就多了随 `j` 变化的旋转，不能照搬同一个变换。该设计把旋转留给独立的位置通道，将其打分与内容分相加，再按完整宽度缩放并归一。因此每层每位置仍须存 `H_kv × d_h` 个 Value 分量和一份跨头共享的位置 Key。这条恒等式以 `k_j = v_j M` 为前提；重构函数、分组布局、位置表示、模型版本和解码内核必须匹配，不能对原 GQA 直接删 K。<!-- source-family:SF-2026-ARXIV-2609-13285 -->

[原文 §4–6](https://arxiv.org/html/2609.13285v1#S6) 在 350M 参数、30B 训练 token 上比较：直接令 K 等于 V 时训练损失高于 GQA，学习映射并保留 16 维位置通道时，五项任务平均分接近 GQA。作者称已开发专用解码内核，但该版没有报告端到端吞吐、峰值显存与批容量。收益是理论缓存量减少，仍要支付训练、变换和内核实现的代价；无法验证质量与延迟时，保留 GQA/MQA 的显式 K/V。

**能否从已有 GQA 转换？** 另一条路不把内容 K 限定为 V 的函数，而是保留全部 token，单独聚合位置 Key，让内容 K 和 V 都从低维表示重建。文字和图像的统计不同，可以在重建前分别加映射，并按模态、层位分配不同的维度预算。

难点在于原模型若逐头做 QK-Norm，映射就未必能直接合并。以忽略小稳定项的 RMS 归一化为例，非零向量 `x` 和 `2x` 归一化后相同，而固定的线性变换对 `2x` 的输出是对 `x` 的两倍。只有当目标输入上的范数足够集中，用固定尺度替换动态尺度的误差也通过校准，才有依据作这种近似。向量维度高本身不保证无损。

[M²LA 的转换实验](https://arxiv.org/html/2606.12195v1)还需恢复训练和长上下文训练。保留 token 数不等于保留原函数或细节，部分任务仍有退步。单卡长 Prefill、固定长度 Decode 的容量与速度不能外推到任意输出长度、批量或服务目标。还须计入校准、重训、模态映射、低秩重建和新旧能力回归。若范数分布、位置、模态或预算不匹配，保留原 GQA、加宽低维表示或采用已验证的 token 选择路径。缓存更小也不保证 Agent 使用这些信息时可靠。
<!-- source-family:SF-2026-ARXIV-2606-12195 -->

**能否让 Query 也共用投影？** [联合分解的做法](https://arxiv.org/html/2510.16292v1)将 Q/K/V 三个投影矩阵并排后一起做低秩分解。设当前层输入是 `x`，用共享的降维矩阵 `D` 算一次 `c=xD`，再由三个不同的升维矩阵得到 `cU_Q、cU_K、cU_V`。这一步用完 Query 就可以丢掉，只缓存 `c`，后续重新算 K 和 V。与 K、V 各自存一个宽度为 `r` 的低维向量相比，共用同样宽度的 `c` 只存 `r` 而非 `2r` 个数；但丢掉的方向现在可能同时影响查询、打分和读出。

这是对原权重的近似。经验梯度表现出低秩，或单头推导满足某个秩阈值，都不保证全网最优，更不能直接推广到任意 GQA、RoPE 或多模态位置规则。各层的秩、共享基、位置处理、重建方式与训练后量化（PTQ）校准要共同版本化。计入分解、梯度估计与校准、旋转量化、每步投影和重建，再实测质量、数值与整次请求开销。即使免掉卸载也未必更快；不合要求时，保留显式 K/V、独立投影或较宽的低维表示。
<!-- source-family:SF-2025-ARXIV-2510-16292 -->

**循环模型应当汇集各轮，还是逐轮覆写？** 同一层栈反复运行时，每轮输入不同，朴素缓存仍按轮数增长。一种办法是把一个位置各轮的状态合写成一份低维表示，第一轮另有一份较小的表示。后续各轮的 Query 直接在对应的低维空间打分、加权，再把结果映回输出，不为全历史重建逐轮 K/V。

近期位置除低维表示外，还保留逐轮的精确 K/V。读远处用低维表示，读近处用精确值，两部分要共用一个 softmax 分母。假设远、近两段的指数分数和分别为 1 和 3，分别归一化得到的读出映回同一空间后，合并时就应取四分之一和四分之三。若把两段直接平均，远处在总输出中的权重就翻倍了。远处的历史没有被丢弃，近期位置也没有被计两次。

这种设计要增加读写映射、追加训练、位置对齐和固定窗口的成本。[HLA 的实验](https://arxiv.org/html/2610.07940v1)中，Ouro 模型循环 4 轮，在 A100 80GB、16 位精度下，单序列短上下文反而更慢。作者将其归因于两路读取和映射带来的固定开销。实验里整段提示一次算完，提示内部使用精确注意力，由这次计算写入低维表示和窗口；生成时才按远近分两路读取。作者对 HLA 和完整缓存都关掉了前缀复用和分块 Prefill，否则相同 prompt 可能因为切分不同而走不同的读取路径。扩大可容纳的批量后测出的吞吐收益，不代表同批量延迟或生产 SLO。低秩拟合也不保证保真，16K 之外尚未测。不能追加训练、布局不兼容或质量回归失败时，逐轮显式 K/V 和已验收的共享布局仍可用。<!-- source-family:SF-2026-ARXIV-2610-07940 -->

另一种办法不等所有轮结束再汇集。固定一层和一个位置，令 `h` 为上一轮留下的状态，`x` 为本轮输入，每个通道用学到的门值 `z` 更新为 `z × h + (1−z) × x`，再投影成 K/V。门值接近 1 时多保留旧内容，接近 0 时多写入新内容。这样一个位置只需一行持久历史，容量不随循环深度增长，仍随序列长度增长；更新也改变了原模型函数。

代价是下一 token 得等这个位置完成最后一轮才能读取最终状态。即使训练时已知所有 token，直接并行也可能读到半成品。[MELT 的迁移实验](https://arxiv.org/html/2605.07721v1)将序列分块，块内并行读当前轮状态，块间依次传递最终状态。块越小，越接近部署时序，训练并行度也越低。迁移还需插值过渡、教师对齐、各轮训练和回归；部分任务仍不及原逐轮缓存。仅估算权重加 K/V 不能代表完整显存或同质量下的服务表现。

还要区分提前选哪一轮的 logits，和后续轮次是否真的不执行。在作者所查的 Ouro 默认配置下，提前退出只改变选用的 logits；MELT 的自适应深度也尚未验证。更新次序、训练或质量不满足要求时，可保留逐轮显式 K/V、已验证的 HLA 共享布局或普通解码器。<!-- source-family:SF-2026-ARXIV-2605-07721 -->

### 跨模型的学习变换不是原样复用

KV 还可以被另一模型作为条件输入，但这不表示两个 checkpoint 的 cache 天然兼容。可先让两模型对同一输入各自 prefill，再用专门训练的投影、残差融合和分层门把源 KV 写入接收方的表示空间，后续生成继续读取这份融合前缀。[有限跨模型构造](https://arxiv.org/html/2510.03215v1)在冻结两模型后训练中间 fuser，改变的是接收方实际消费的条件函数，不是把源缓存当作接收方本来会算出的精确状态。

原文表 7 对比了仅投影、保留接收方原状态并融合、再加逐层门控三种路径。融合优于单纯投影，门控又提高了四个任务的平均分，但 MMLU 单项反而略降。能把源向量投影到同一宽度，不代表应该覆盖接收方原有的读出依据。

token 与层仍需显式对齐；最长字符串覆盖、模板 padding 或末层配对都不证明语义等价，形状相同、散点图靠近或有效秩增大也不是无损证书。接口应绑定两端 checkpoint/tokenizer、对齐策略与 fuser revision，并重新验目标质量；这是兼容性要求，不是论文已实现的完整生命周期协议。双路 prefill、学习/回归、融合、搬运与驻留均计费，省掉中间文字生成也不保证网络总费、并发或 SLO 更优。对齐、净质量或预算不满足时，保留原单模型 KV、文字交接或分别重算，不让学习到的 cache 取得事实、隐私或行动授权。<!-- source-family:SF-2025-ARXIV-2510-03215 -->

若只想诊断微调改变了什么，就不应再训练一个融合器。让同一底座的原权重和微调权重轮流充当源与接收方，输入和 token 位置不变。沿用开篇四个位置，比较三种干预：

- 只换前三行。接收方在借来的历史上处理 `is`，用自己的 logits 选择首个输出，留下自己算出的 `is` 的 K/V。
- 连第四行也换。接收方仍须处理 `is` 来提供首个输出的 logits，源模型也处理它，提供留给后续步骤读取的第四行。若首词选中 `blue`，回灌它时才会读到这份不同的第四行。
- 后续每步继续替换。每个新增位置也要两边都算，接收方负责当前选择，源模型提供下一步读到的历史。

前两种只差最后一个 prompt 位置的缓存归属，却可能让后续行为明显变化。微调后的响应倾向可能已写进一次 prompt 计算形成的状态，不能一律归为生成时持续读取的新参数知识。[KVpatch 的受限实验](https://arxiv.org/html/2610.41480v1)中，一些行为倾向更易随 cache 迁移，能力任务则常更依赖权重，但更强微调会改变这种分工，不构成通用能力定位定律。

诊断的 teacher-forced 分布接近还须与自由生成分开验：持续替换状态的分支每步运行 source 和 target，部分任务仍出现不连贯或循环，hybrid 模型还要处理 recurrent state，而不只是形状相同的 K/V。应保存两端权重/adapter、输入、替换位置与层位、状态类型及生成协议，分别测目标行为、原能力和安全回归；cache 也可能带走本来要保留的安全倾向。全部微调、双路求值、替换与回归都付费，不由一次行为迁移批准免 adapter、任意 cache 兼容或 Serving 加速；状态或质量失配时，保留各 checkpoint 自产的完整缓存与原生成路径。<!-- source-family:SF-2026-ARXIV-2610-41480 -->

### 流式追加需要共同定义位置与可见性

如果翻译尚未读完整句就要输出，不能每来一个源词，就把已有译文整体向后挤。以 [ExPosST 的三槽例子](https://arxiv.org/html/2603.14903v1#S2) 为例，略去模板，假设每词一个 token，从 1 编号：先读两个源词，位置 3 空着，首个译词从位置 4 开始。第三个源词到达就填位置 3，旧译词仍在 4；槽用完后，下一组输入位置在当前序列末尾分配。

这时索引小并不表示到得早。若训练时仅按位置套三角掩码，位置 4 就能看到位置 3。但若系统在第三个源词到来前就已处理首个译词并写入 K/V，这条读取边在当时并不存在。训练时必须按实际读写策略屏蔽当时不可见的词。这样既不挪旧位置，也不追溯改变旧行依赖，才有复用的依据。

[受限流式翻译对照](https://arxiv.org/html/2603.14903v1)支持这种分支，预留长度不合适或训练和推理的读写策略失配会损失质量；算法延迟与 FLOPs 不等端到端吞吐或 SLO。这里预留的是位置编号，不代表必须提前写入 K/V；位置空间、专门微调和掩码管理都有成本。不能重训、输入模式不匹配或质量回归时，保留普通因果追加、必要重计算或已验收的 encoder–decoder 分工，不静默改变通用模型的 cache 语义。<!-- source-family:SF-2026-ARXIV-2603-14903 -->

## 本章在知识树中的位置

```text
Decoder-only autoregressive loop
-> historical K/V are invariant
-> per-layer KV Cache [B,H_kv,T,d_h]
-> Prefill writes / Decode appends
-> GPU memory manager and scheduler
```

本章解决了生成循环中哪些历史计算可以复用，但保存状态还不能决定下一步输出什么。[第20章](./20-sampling.md)因此接手最后一个有效位置的 logits，选择 token 并判断是否停止。只有还要继续生成，才把选出的 token 送回本章的追加过程。本章也连接 Part V：第45章从 runtime 生命周期重新审视 cache，第47章改变其物理 placement，第54～56章再把它纳入 HBM、PD 与调度约束。

从 State 横线看，本章定义 KV state 的模型来源；第 35 章转向训练状态的一致提交，第 42、45 章再把在线生成表示成 request-owned state machine。这里连接的是“状态语义怎样出现”，不是把 KV Cache 与 training checkpoint 视为同一种状态。

## 自检问题

1. 保持 causal mask，但更换 adapter 或让某条状态路径读取未来位置，旧 K/V 还可复用吗？分别指出哪一项前缀不变量不再成立。
2. 为什么缓存 K/V 而不缓存历史 Query？
3. 每层 K/V 的逻辑 shape 是什么？
4. `KV bytes` 公式中的各变量分别表示什么？
5. 小例子中 `T` 从 4 增到 8，为什么逻辑载荷翻倍，预留量却不变？
6. Prefill 与 Decode 怎样写入 cache？若首步选中 `blue` 就达到输出上限，和回灌它再选中 EOS 相比，可见文本可能相同，缓存长度也相同吗？
7. 为什么 KV Cache 没有让完整生成变成线性或常数成本？
8. GQA/MQA 通过哪个变量降低 cache？
9. Position id 错误为什么会污染 cached K？
10. 第19、45、47、56章分别负责 KV Cache 的哪一层问题？
11. 为什么 `2 * H_kv * d_h` 是元素数量而不是信息熵？
12. RoPE 为什么不妨碍同一请求复用历史 K，却会约束跨请求 Prefix reuse？

## 小结

KV Cache 利用因果模型的前缀不变性：在模型与读取规则不变、只追加新位置的条件下，未来 token 不会改变历史 K/V。保存逐层状态后，Decode 只处理新输入，但新 Query 仍要读取历史和当前位置。刚选出的 token 若不再送回，就不占一行已写入的 K/V。

生成越长，这样省掉的重复计算越多，但也让每个请求拥有随长度增长的显存状态。`L`、`T`、`H_kv`、`d_h`、dtype 和并发共同决定容量，这正是模型架构开始约束推理 runtime 的位置。

## Review notes

- `SF-2026-ARXIV-2610-41480` — Daily2026-11-03，exact-v1 §2–4/AppC来源与三level枚举经sole reader实际核准；actual Ch19 gap为FT权重/cache诊断互换，不是已训练fuser兼容。root授03215后/Position前两段+本注；未复现/未认证部署，作者SAVE自读后一次actual POST另记canonical，不预签。

- `SF-2026-ARXIV-2610-33360` — Daily2026-10-28，精确v1 §2.2–2.3/3/4.3/6，2+2+2=6，donor生产历史差额深入；保teacher-forced非采样生成、局部一致性非全递归等价、full-cache质量成本、双遍训练与decode变慢反侧。唯一v1+官方Oct27日段+findable DOI registered Oct27 04:02:02Z限定本窗；未复现实验，实际独核见本日REVIEW。

- `SF-2025-ARXIV-2510-03215` — Meitner，Daily2025-10-07补Oct06；[C2C exact-v1](https://arxiv.org/html/2510.03215v1)§3–5/Table3–4/7及A.1.1–2/A.3.1–5/A.4.2–3必要，2+2+2=6，跨模型学习KV条件而非exact reuse差额深入。保heuristic对齐、oracle非免费、t-SNE/rank非语义证、gate局部反退、异构训练/输出长短混杂与完整费用，不采任意cache兼容、2x普胜、网络/隐私/未来VLA或specdecode实现。未核代码/像素/复现；PRE/SAVE/POST按本日canonical真实状态，不预签。

- `SF-2026-ARXIV-2606-12195` — Daily2026-06-12补Jun11，supp_jun12；[exact-v1](https://arxiv.org/html/2606.12195v1)，2+2+2=6。§3.2/恢复训练、5.2/5.4/7限定必要；只QK-Norm条件近似/模态latent迁移，保token流非函数无损、局部H200 B1 BF16固定长decode与全费；不授普遍质量/安全或SLO，未核代码/复现。唯一reader jun12_review_finish canonical§45实际必要/actual owner/原两段PRE通过并窄授，作者按原稿真实SAVE，jun12_review_finish唯一§51实际POST已通过，指定窄位已释放，仅同步既成状态，不预DAY。

- `SF-2026-ARXIV-2605-07721` — Daily2026-05-12补May11，MELT exact-v1必要§3/4/T1–4/5/C/F1–2，2+2+3=7。仅perlayer latent loop覆写/final-loop后token依赖和chunk训练分责；保非context常数/非dropin、weights+KV非完整VRAM、质量反侧、Ouro配置earlyexit producer与MELT adaptive未验，全部teacher/loop/重训费。未核代码/完整proof/复现；reader Source/actual owner/唯一修版PRE通过，root单段窄授后保存，actual非writer POST待执行。 截至本轮后续有效结论：本项独立reader已实际完整新增/直接两侧/本人注非writer POST通过，root已接纳并释放指定窄位；此前“待”仅过程时态，本次纯行政同步、不重Source/正文、不预授DAY。

- `SF-2026-ARXIV-2603-14903` — Daily `2026-03-18` 补03/17；[ExPosST exact-v1](https://arxiv.org/html/2603.14903v1) §2–4及AppA；2+2+2=6，流式位置预留与policy-consistent mask具体差额深入。保持输入/输出position与可见性合同、重训/slot/质量回退成本，LAAL/FLOPs不授端到端SLO。root必要Source/实际owner/逐字PRE通过并授Ch19窄锁；作者正文与完整局部邻接顺读，root实际225–247正文/完整邻接与本人注299非writer POST通过。未核实现/复现，不授日级验收。

- Stochastic KV Routing（training-time depth-wise KV sharing；Status: Experimental）:
  https://arxiv.org/abs/2604.22782

本轮联章 Review 补充了变长请求下按 `sum T_r` 计算的逻辑容量，避免把等长 batch 公式误当成所有 runtime 的实际占用。本章仍只负责 KV Cache 的模型推导、shape、容量与 Prefill/Decode 写入语义。分页、碎片、prefix caching、offload、调度和 PD 传输保留给 Part V。

Primary-source 校验入口：

- Noam Shazeer, "Fast Transformer Decoding: One Write-Head is All You Need", 2019: https://arxiv.org/abs/1911.02150
- Reiner Pope et al., "Efficiently Scaling Transformer Inference", 2022: https://arxiv.org/abs/2211.05102
- Joshua Ainslie et al., "GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints", 2023: https://arxiv.org/abs/2305.13245
- Hugging Face Transformers, [How caching works](https://huggingface.co/docs/transformers/cache_explanation)：用于核对当前输入位置的 Query、下一 token logits、逐层 K/V 更新及 past/current 可见性，不据此认证某个 backend 的数值等价或性能。

- SF-2025-ARXIV-2510-16292 — Socrates，Daily2025-10-22补Oct21；Tesla R23 exact-v1必要/R52实际差额复用，共享Q/K/V downprojection对compute/cache/PTQ合同深入。保empirical rank与single-head阈值条件、GQA/RoPE资格、分解/校准/量化/重建全费与局部质量反侧；不采无损/全网最优/E2E保证，未核实现/复现，整体PRE/SAVE/完整自读/solePOST以同日实际层为准。

- `SF-2026-ARXIV-2610-34436` — Daily2026-10-28；首事件[exact-v1](https://arxiv.org/html/2610.34436v1) §2/3.1–2/4–5/7/A，2+2+2=6；current真实改题/反向设计信号补[exact-v2](https://arxiv.org/html/2610.34436v2) §4/5.3–4/7，不另评分或倒灌首公开。仅显式plane读取策略/W>=γ同策略调度证明与replay非decoder资格。保初始化/causal/prefix驻留/随机层/精确算术前提、非fullcache/bf16、v1window未实际decoder/v2模拟storage与own-context小样本无equivalence、Ouroprompt反侧非所有window/未EOS不等错、预算不同/全费。不采v1字节公式少一项2的错误；未核代码/档案或复现。root授33360后精确两段/note，本日reader必要/实际修订信号/日期/actualowner/完整稿PRE通过，实际SAVE/POST以后到记录为准。

- `SF-2026-ARXIV-2611-03142` — Daily2026-11-04（Nov03BJT）；[DepthGraft exact-v1](https://arxiv.org/html/2611.03142v1)，2+2+2=6。消费root R259首次必要§3.1–4全core、§4设置/主要copy-detach控制与反侧、A共同训练选点/F cache-prefill/参数/PP placement；不重Methods，不采未全核C几何定理/全部task表或代码。只跨层KV共享的前向/反向路径与训练耦合，保RoPEpair/最后prompt token、source/重建/PP共置和所有训练回归费，完整硬件dtype/token表未披不补；未复现。作者实际读联合QKV前肩/loopedHLA完整双段后肩后按root完整稿PRE窄授SAVE，完整新增/两肩/本人注selfread，实际POST待root，不预I/DAY。

- `SF-2026-ARXIV-2611-19279` — Daily2026-11-18窗Nov17；[exact-v1](https://arxiv.org/html/2611.19279v1#S4) §2/4/5/6.1/6.2/6.4/6.6/8有限必要，2+2+2=6，仅activation-state再生与完整score/流水资格差额深入。保denseMHA/B1、group replay/fill/residency、GPU实测组件vs光学模型/full-layer roofline、转换器能耗/噪声质量与GQA未证；无实芯、源码核验或复现，不将局部约2×写为E2E。全部再投影/转换/驻留/buffer/校准与完整任务回归费；R116窄PRE，作者实际SAVE/fullselfread后待唯一root actualPOST，不预DAY。
