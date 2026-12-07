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

这个复用结论依赖第17章的完整prefix invariance，而不只是配置里有三角mask：参数/adapter、前缀token与位置、读取规则不变，且执行路径没有跨未来位置的统计或状态污染。固定推理条件下，追加suffix才不会改变已缓存前缀。Cache是对这份计算结果的复用，不是使本来会变化的结果强行不变。

逐层看，这个不变量可以递推：历史位置的输入 embedding 与位置不变，第一层在相同合法前缀上得到相同输出；下一层又接收相同历史输入，因而历史 K/V 继续不变。逐位置的 Norm 与 MLP 不打破这条链。它说明为何要缓存每层的 K/V，而不是只保存第一层的投影；若某个组件会跨未来位置汇总统计，这个递推就不再成立。这里的“相同”先指相同模型函数；不同数值精度或 kernel 求值次序仍可能带来浮点差异，不保证逐 bit 一致。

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

同理，历史 Attention output 和 MLP output 也不直接供新 Query 匹配。标准自回归Attention跨Decode steps读取的是每层历史K/V，因此这份cache保留的是它们；位置、有效长度和请求身份等控制元数据仍不可缺少。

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

采用 RoPE 的模型通常缓存已旋转的 K；采用其他位置机制时，应按其实际作用位置解释缓存，不是所有机制都把位置信息写入 K。Decode 新 token 必须使用正确 position index，否则新 Query 与历史 Keys 的相对几何错误。位置编码不会阻止同一请求继续复用 cache：历史 token 在后续 Decode steps 中仍处于原位置，所以它的 K 不需要重算。

跨请求的 Prefix reuse 则更严格：模型配置、token ids、position ids、adapter 和相关 Attention 语义都要兼容。文本看起来相同但 normalization、special tokens 或起始 position 不同，cache 都未必可复用；除非模型与 runtime 明确定义并验证了位置变换，不能把位于不同 offset 的 K 当作同一对象。Prefix Cache 是对这段已验证 KV state 的物理复用索引，不是另一种 Attention 语义，也不是“按文本相似度命中”的语义缓存。

## Prefill 与 Decode 怎样写 Cache

Prefill 已知完整 prompt，可以并行计算 `T_prompt` 个 positions：

```text
prompt ids [B,T_prompt]
-> all layers
-> write K/V for every prompt position
```

完成后，每层 cache 长度为 `T_prompt`。

要把“已生成”和“已写入cache”错开半步理解。Prompt的最后一个logit已经能选择首个新token `y1`，此时cache仍只包含prompt；将 `y1` 输入下一次forward，才写入它的逐层K/V，并得到选择 `y2` 的logits。如果在选择 `y1` 后就停止，不必为它再运行一次forward。这也解释了下面“一个新token”指本步输入，不是本步logit尚未选择出的输出。

Decode 每步只有一个新 token：

```text
new token [B,1]
-> compute one new K/V per layer
-> read historical cache plus the current position K/V
-> append new K/V
-> cache length T <- T+1
```

因此 Prefill 主要批量创建状态，Decode 逐步读取并增长状态。Part V 会进一步分析两阶段的 compute、bandwidth 与调度差异。

物理上可以先append再读取，也可以让kernel把当前K/V与旧cache共同消费后再完成写入；关键是当前query的合法支持必须包含当前位置，不能因为伪代码先后而漏掉self-attention项。

把开篇的四个 prompt 位置代回上面的极小模型：采样出 `blue` 时仍是 `192 bytes` 的逻辑载荷。继续执行才为 `blue` 多写一个位置的 `48 bytes`，由它的 Query 读取五个位置，并产出下一 token 的 logits。如果选中的是 EOS 并结束，不能因为输出序列多了一个 ID 就把缓存记成 `240 bytes`。[第45章](../part-05-inference-system/45-why-kv-cache-speeds-up.md)会继续核对 runtime 的字节、生命周期和释放条件；[第47章](../part-05-inference-system/47-pagedattention.md)负责实际页映射与安全回收。

## 计算复杂度怎样变化

无 cache 时，第 `t` 步重新运行长度 `t` 的完整序列。仅 dense Attention 的前缀成对计算约为 `O(t^2)`，MLP/projection 也对全部 `t` 个 positions 重做。跨多个生成 steps 累积会非常昂贵。

有 cache 后，第 `t` 步只为新 token 做 projection 和 MLP，并让一个 Query 读取 `t` 个 Keys/Values：

```text
per-step attention ~ O(t * d_h) per head
```

跨输出长度求和仍随总生成长度近似二次增长，因为每个新 Query 要读取更长历史；KV Cache 没有让 Attention 变成常数成本。它消除的是对历史 token projection 与 hidden states 的重复计算。

所以应避免模糊地说“KV Cache 把所有推理从 O(n^2) 变成 O(n)”。必须注明是在比较单个 Decode step、Attention 部分还是完整生成过程。

例如固定prompt长 `P`，之后处理 `N` 个新输入位置，单head的cache读取主项随 `sum_(i=1)^N(P+i)=NP+N(N+1)/2` 增长，再乘以head宽度；这是生成段，不含初次Prefill。无cache若每步都重跑完整前缀，对应成对项则随 `sum_(i=1)^N(P+i)^2` 增长。两者都还要加投影、MLP、词表读出和状态搬运；这个算式解释重复工作，不直接预测墙钟倍率。

## MHA、GQA、MQA 怎样影响容量

第15章已经定义：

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

这是逻辑元素数比较，不含 alignment、block allocation 和 metadata。减少 KV heads 可能影响模型质量与训练方式，属于架构 trade-off，不是 runtime 免费压缩。

## Cache 没有解决什么

第一，它不减少模型权重。Decode 每步仍要执行每层 projection、MLP、Norm，并读取大量 weights。

第二，它不消除自回归依赖。下一 token 仍要等待上一步 token 被选择。

第三，它不消除历史读取。每步 Query 仍要访问已有 K/V，长上下文会增加 memory bandwidth。

第四，它不保证容量可管理。不同请求长度、生命周期和并发会造成动态分配、碎片和调度问题。

KV Cache 把重复计算问题转化为显存与状态问题，而不是让推理免费。

首次阅读可从这里继续到[运行时要接走的状态](#从模型状态到-runtime-对象)和[生成循环的另一个出口](#本章在知识树中的位置)。下面的投影位置变更以及[架构级状态分支](#哪些状态可以省掉必须由模型决定)，都要重新证明模型接口不被破坏；它们不等于引擎在不改模型时可以随意缩短原 KV。

缓存对象也可在同一层的投影前选择：对标准 dense MHA，每个历史输入向量可以在读取后重新产生 K 与 V，省去分别读取两份投影结果，却要重复投影并保存原层输入。[OptiDecode 的受限光电设计](https://arxiv.org/html/2611.19279v1#S4)探索用常驻权重的专门矩阵阵列承担这份再生，不是把普通 GPU 重算自动变快。按输入维分片时，必须先合成完整 QK score 再 softmax，不能各片独自归一；概率再交给各 V 分片并合并输出。只有各转换、重放和归约阶段都跟得上 activation 读取，流水才可能受该读取主导，首尾填充、片上保留和权重配置仍要付费。该容量动机依赖 MHA 形状，GQA/latent 已缩小 KV 后不能照搬；数字部分代数相容也不认证光学噪声下原模型质量。全部再投影、转换/驻留、buffer、校准和完整数值/任务回归须计入实际费用；原研究中的光学模型及roofline估计不是已造设备或完整服务加速，条件不合时保各层显式 KV 与已验数字路径。<!-- source-family:SF-2026-ARXIV-2611-19279 -->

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

减少 `H_kv` 是沿 head 维共享，继续压缩还可以考虑 depth 维或 K/V 的表示方式。但这些分支都先改变模型允许复用的对象，再由 runtime 执行，不能从显存紧张直接推导出丢弃状态的许可。

前面的基线已经闭合：为何可复用、存什么、怎样追加、仍需付出什么。下面才改变这份状态合同，依次看跨层共享、latent表示与跨模型消费；省掉对象必须与生产它、读取它的计算一起定义，不能只从字节公式倒推许可。

其中 latent 指用较窄的数值表示保存历史内容，再由与之匹配的读取函数消费，不是自动保真的压缩文件。另一项反复出现的前提是 looped 模型：同一层栈对一个 token 重复执行多轮，参数虽共享，各轮 hidden state 却不同，朴素实现仍需分别保存各轮 K/V。以下比较会区分“不同层共享”“不同 loop 共享”和“改写状态表示”，不把它们当作同一种优化。

### Depth-wise KV Sharing 是 Model Contract，不是 Runtime Eviction

标准 KV Cache 默认每层拥有独立 K/V，因为不同层表示不同 computation stage。若训练时显式学习某层读取自身
KV、相邻层 KV 或共享 source layer，模型可以减少 depth 维的 KV states；runtime 随后只 materialize 被 checkpoint
允许的 sharing strategy：

```text
trained routing/sharing policy
+ layer/head/model revision
→ physical KV ownership and layout
→ decode reads under the same mapping
```

这与运行时根据 pressure 任意丢弃层 KV 不同：后者会改变已训练函数。Sharing 减少 memory/bandwidth，也增加
checkpoint compatibility、prefix/cache identity、kernel dispatch 和 graph capture 复杂度；错误 mapping 会返回
形状正确但语义错误的 state。通用已训练模型、需要 layer-local fidelity 或 backend 不支持该 layout 时，per-layer
KV 仍然成立。Stochastic KV Routing 是训练期 adaptive sharing 的 Experimental 证据，不支持 post-hoc 套用于任意模型。

共享策略还必须对齐缓存的生产历史，而不只对齐读取地址。一个共享core的分支在训练中先用普通Attention生成供后续读取的donor KV，再从同一seed（初始状态）重跑、让所有core blocks读取它；部署时，新token却通过共享历史计算并写回下一份donor，后续token继承的是递归生成的缓存。即使输入始终给ground-truth token，两种hidden-state历史也不相同。可在训练末段约束两遍产生的donor接近，但这只在训练所见历史上施加局部一致性，不认证全部递归历史等价。

[受限FineWeb对照](https://arxiv.org/html/2610.33360v1#S4.SS3)支持减小continuation损失，仍有full-cache质量代价；较少持久KV也曾对应更慢的实测decode。双遍训练、辅助目标与workspace都要付费，纯并行chunk loss或cache集合数不能替代真实continuation与延迟验收；生产历史失配或质量不稳时，保留逐层/逐loop独立缓存。<!-- source-family:SF-2026-ARXIV-2610-33360 -->

对既有looped checkpoint作后验共享时，还要把近似策略和调度合同分开。每轮原有一份prefix K/V，把该轮所有core层的K/V合称一个plane；可提出让较旧位置只保最深plane、近期W个位置保全planes，但这是改变读取函数，不由参数共享自动获得许可。

调度问题出现在先提出草稿、再用完整模型批量验证的分支：验证块含γ个草稿加一个入口token，要比较的是整块验证与逐token执行能否读取同一份状态，而不是提前假定草稿正确。若W至少为γ，则块内前序token都能读取当前loop已生成的plane；块外所需prefix planes在block入口已保存，并须保留到query完成。在causal计算、相同已提交前缀和逐位置初始化、关闭随机层的条件下，两种schedule可在精确算术下复现**同一近似策略**，不是复现原fullcache；浮点kernel shape改变仍可改变轨迹。完整的草稿接受算法归第48章，这里只检查它要求的缓存读取边界。

[受限plane共享研究](https://arxiv.org/html/2610.34436v1#S4)的近期窗口曾减少teacher-forced replay的误差尾部，但这不等自由生成质量；其[后续直接纠错](https://arxiv.org/html/2610.34436v2#S5.SS3)未建立对应端到端收益，另一个模型真正敏感的prompt又大多在小窗口之外。窗口按recency保留，不会自动挑中必须保真的位置；“同策略调度一致”也不能替代原模型fidelity。应绑定plane读映射、prefix/新token人口、数值reference和commit边界，分验原质量、实际物理容量与完整草稿/验证费用；模拟缓存的行为或计算容量不当作真实HBM/serving吞吐。敏感位置、浮点参考或净收益未过时，保逐loop显式KV、已训练共享布局与普通逐token解码，不由较小重放KL或结构证明批准无损与通用窗口修复。<!-- source-family:SF-2026-ARXIV-2610-34436 -->

KV共享还会改变训练中的梯度路径，而不只是推理时存多少：深层读取较浅层的K/V，会把这条读取的loss直接回传给source投影；少数全局anchor承受许多读取，和分散的远距source配对，是不同的训练耦合。[DepthGraft的受限copy/detach对照](https://arxiv.org/html/2611.03142v1#S4)支持保留这条反向通路的局部价值，不能把K/V有效rank的相关变化当普遍质量定理。其分支以浅层和中层的可学习逐通道组合重建深层KV，Key系数还须与RoPE旋转pair相容；这是改结构并训练的模型，不是原checkpoint的无损替换。全部source完成后可省深层对整段prompt的计算，但首个输出所需的最后prompt token仍须经过深层，Decode也仍付重建费。更多source或stage并非单调更好，cache少不等全VRAM或Serving净速；source驻留、系数、训练和并行placement要共同验收，特定VPP共置不授任意拓扑零通信。数据/拓扑、位置规则或质量预算失配时保各层显式KV、已验共享/latent分支与原模型，不由前向复用、rank图或较低prefill时间批准训练稳定和全场景无损。
<!-- source-family:SF-2026-ARXIV-2611-03142 -->

### KV 的逻辑最小状态可以由训练结构重新定义

GQA/MQA 仍缓存显式 K 与 V，只是改变 head sharing；更激进的结构让 content key 可由 grouped value 重构，从而缓存 V 与独立 positional key，而不再固定保存原始 `K+V`。这不是 runtime 对任意 checkpoint 的无损压缩，而是训练、Attention 参数化与 decode kernel 共同定义的新 state contract：重构函数、group layout、position representation 和模型 revision 必须同时匹配。<!-- source-family:SF-2026-ARXIV-2609-13285 -->

收益是缩小理论缓存对象，代价是专用训练、额外重构计算和 kernel 复杂度。当前证据来自 350M 模型与 30B training tokens，且缺少端到端 decode kernel；无法证明质量和延迟同时成立时，GQA/MQA 的显式 KV 仍是可靠基线。

保留完整token流也不要求保留原来每head的完整K/V：转换已有GQA时，可以分别聚合positional keys，把content K/V写成低秩latent并在读取时重建；text与vision统计不同，还可给latent配置不同映射与层位预算。但head-wise QK-Norm的scale随输入变化，通常不能直接吸收入固定线性合并；只有在受测norm集中、经校准验证近似后，才有采用共享线性替身的依据，而非由高维本身证明无损。

[受限M2LA转换](https://arxiv.org/html/2606.12195v1)还需恢复训练和长context训练，保留token数不等保留原函数或细节质量。单卡长prefill/固定长decode的容量与速度证据不签任意输出、batch或serving SLO，单项质量亦有反侧。校准、重训、模态映射/rank、重建与新旧能力回归均计费；norm分布、位置/模态或净预算失配时，保留原GQA显式KV/较宽latent和受验token选择路径，不让较小cache取得无损读取或Agent可靠性授权。
<!-- source-family:SF-2026-ARXIV-2606-12195 -->

压缩基还可以同时约束Query计算与缓存，而不只分别拟合K/V：联合分解Q/K/V的输入映射，共用一次downprojection，再从同一低维状态产生查询与重建缓存；旋转和量化继续定义这份产物的数值接口。[一条受限联合分解分支](https://arxiv.org/html/2510.16292v1)由此改变计算、写入和读取合同，不是对任意checkpoint的无损代数简化。经验梯度的低秩或单head推导的rank阈值，不证明整个网络最优，也不能直接搬到任意GQA、RoPE或多模态位置规则。Rank、共享basis、layer/position、重建及PTQ校准必须共同版本化，并分别验原质量和真实运行。分解、经验梯度估计与校准、旋转量化、每步投影/重建及回归均付费，避免offload不等完整请求净速；容量、数值或质量不合时，保原显式KV、独立投影或较宽latent，不由较小cache签无损与服务可靠性。
<!-- source-family:SF-2025-ARXIV-2510-16292 -->

重复同一层栈的 looped 模型还要区分参数共享与状态共享：各 loop 的 hidden state 不同，朴素缓存仍保存每轮 K/V。一个可重训的分支让旧 token 各轮状态共同写出低维 latent，第一轮另留较小 latent；当前 query 在 latent 空间读出加权表示，再映回输出，不为全历史重构逐轮 K/V。近期窗口仍保留 exact K/V，两部分共同归一化，窗口外的 token 并非直接丢弃。

这同时改变缓存容量与读取计算，却增加 writer/reader、uptraining、位置对齐和固定窗口成本。[HLA 的受限实验](https://arxiv.org/html/2610.07940v1)中，Ouro T=4、A100 80GB、16bit 的短上下文单序列反而更慢；扩大可容纳 batch 的吞吐收益不等于同 batch latency 或生产 SLO。低秩拟合也不是无损 attention，16K 之外尚未测。无法重训、布局不兼容或质量回归失败时，逐轮显式 KV 与已验收的共享布局仍成立。<!-- source-family:SF-2026-ARXIV-2610-07940 -->

Loop深度不扩cache还有一条不同于汇集历史loop的路径：每个layer维护一份latent memory，当前token在各loop以gate覆写，再投影为K/V；新token只有一行位置，但下一token必须消费前token完成最终loop后的状态。这把保存逐loop历史换成学习到的压缩更新，对loop常数不等对context常数，也不继承原模型函数。[MELT的受限迁移](https://arxiv.org/html/2605.07721v1)因而需要chunk-wise训练在并行与部署次序间折中，再用插值和teacher alignment适配；较低KV加weights估计不等完整VRAM或同质量SLO。所有loop、teacher与重训/回归都计费，部分质量仍低于原逐loop缓存，被比较的Ouro在作者所查默认配置下，early-exit只影响所选logit，并不省掉后续loop；MELT的adaptive depth仍未验；更新次序、训练或质量不成立时，保留逐loop显式KV、HLA式已验共享布局与普通decoder，不让固定memory名义批准任意adaptive depth。<!-- source-family:SF-2026-ARXIV-2605-07721 -->

### 跨模型的学习变换不是原样复用

KV 还可以被另一模型作为条件输入，但这不表示两个 checkpoint 的 cache 天然兼容。可先让两模型对同一输入各自 prefill，再用专门训练的投影、残差融合和分层门把源 KV 写入接收方的表示空间，后续生成继续读取这份融合前缀。[有限跨模型构造](https://arxiv.org/html/2510.03215v1)在冻结两模型后训练中间 fuser，改变的是接收方实际消费的条件函数，不是把源缓存当作接收方本来会算出的 exact state。

token 与层仍需显式对齐；最长字符串覆盖、模板 padding 或末层配对都不证明语义等价，形状相同、散点图靠近或有效秩增大也不是无损证书。接口应绑定两端 checkpoint/tokenizer、对齐策略与 fuser revision，并重新验目标质量；这是兼容性要求，不是论文已实现的完整生命周期协议。双路 prefill、学习/回归、融合、搬运与驻留均计费，省掉中间文字生成也不保证网络总费、并发或 SLO 更优。对齐、净质量或预算不满足时，保留原单模型 KV、文字交接或分别重算，不让学习到的 cache 取得事实、隐私或行动授权。<!-- source-family:SF-2025-ARXIV-2510-03215 -->

跨 checkpoint 互换 KV 也可以先作为诊断，而非部署复用：保持同一 base、输入和 token 位置，分别使用原权重或微调权重，并只交换去掉末 prompt token 的缓存、完整 prompt 缓存或后续每步状态，观察哪些输出变化跟随 cache，哪些仍跟随 weights。前两个条件只差最后一个 prompt token，却可能明显改变行为归属；这提示一次 prompt 计算形成的状态也会承载适配后的响应倾向，不能把所有微调效果都解释成生成时持续读取的新参数知识。[KVpatch 的受限实验](https://arxiv.org/html/2610.41480v1)中，一些 disposition 更易随 cache 迁移，能力任务则常更依赖权重，但更强微调会改变这种分工，不构成通用能力定位定律。

诊断的 teacher-forced 分布接近还须与自由生成分开验：持续替换状态的分支每步运行 source 和 target，部分任务仍出现不连贯或循环，hybrid 模型还要处理 recurrent state，而不只是形状相同的 K/V。应保存两端权重/adapter、输入、替换位置与层位、状态类型及生成协议，分别测目标行为、原能力和安全回归；cache 也可能带走本来要保留的安全倾向。全部微调、双路求值、替换与回归都付费，不由一次行为迁移批准免 adapter、任意 cache 兼容或 Serving 加速；状态或质量失配时，保留各 checkpoint 自产的完整缓存与原生成路径。<!-- source-family:SF-2026-ARXIV-2610-41480 -->

### 流式追加需要共同定义位置与可见性

流式输入与输出交替追加时，保持已生成 token 的 position 不变还需要显式分配位置，而不能每来一段输入就把旧输出向后挤。一个可重训的分支预留固定长度的输入 slots，输出从这些 slots 之后开始；slots 用满时，在当前序列末尾分配下一块，训练 Attention mask 同时对齐部署时的 read/write policy，避免旧输出读取当时尚未到达的输入。这样位置与可见性一起构成 cache reuse contract，而不是只改 position id 就让任意已有 hidden state 可复用。[受限流式翻译对照](https://arxiv.org/html/2603.14903v1)支持这种分支，slot 长度与训练/推理 policy 失配会损失质量；算法延迟与 FLOPs 不等端到端吞吐或 SLO。预留空间、专门微调和 mask 管理都付费；不能重训、输入模式不匹配或质量回归时，保留普通因果追加、必要重计算或已验收的 encoder–decoder 分工，不静默改变通用模型的 cache 语义。<!-- source-family:SF-2026-ARXIV-2603-14903 -->

## 本章在知识树中的位置

```text
Decoder-only autoregressive loop
-> historical K/V are invariant
-> per-layer KV Cache [B,H_kv,T,d_h]
-> Prefill writes / Decode appends
-> GPU memory manager and scheduler
```

本章解决了生成循环中哪些历史计算可以复用，但保存状态还不能决定下一步输出什么。第20章因此接手 logits 到 token 的选择，再将选出的 token 送回本章的追加过程。本章也连接 Part V：第45章从 runtime 生命周期重新审视 cache，第47章改变其物理 placement，第54～56章再把它纳入 HBM、PD 与调度约束。

从 State 横线看，本章定义 KV state 的模型来源；第 35 章转向训练状态的一致提交，第 42、45 章再把在线生成表示成 request-owned state machine。这里连接的是“状态语义怎样出现”，不是把 KV Cache 与 training checkpoint 视为同一种状态。

## 自检问题

1. 保持 causal mask，但更换 adapter 或让某条状态路径读取未来位置，旧 K/V 还可复用吗？分别指出哪一项前缀不变量不再成立。
2. 为什么缓存 K/V 而不缓存历史 Query？
3. 每层 K/V 的逻辑 shape 是什么？
4. `KV bytes` 公式中的各变量分别表示什么？
5. 小例子中 `T` 翻倍为什么 cache 也翻倍？
6. Prefill 与 Decode 怎样写入 cache？
7. 为什么 KV Cache 没有让完整生成变成线性或常数成本？
8. GQA/MQA 通过哪个变量降低 cache？
9. Position id 错误为什么会污染 cached K？
10. 第19、45、47、56章分别负责 KV Cache 的哪一层问题？
11. 为什么 `2 * H_kv * d_h` 是元素数量而不是信息熵？
12. RoPE 为什么不妨碍同一请求复用历史 K，却会约束跨请求 Prefix reuse？

## 小结

KV Cache 利用 causal model 的不变量：未来 token 不会改变历史位置已计算的 K/V。保存这些逐层状态后，Decode 只处理新 token，并让新 Query 读取历史 cache。

它显著减少重复计算，却让每个请求拥有随长度增长的显存状态。`L`、`T`、`H_kv`、`d_h`、dtype 和并发共同决定容量，这正是模型架构开始约束推理 runtime 的位置。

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
