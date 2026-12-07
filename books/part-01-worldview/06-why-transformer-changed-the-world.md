# 第6章 Transformer 为什么改变世界

**Knowledge Tree:** Part I 世界观：AI 为什么会发展成今天这样
**Stable Knowledge Node ID:** `WORLDVIEW-TRANSFORMER`
**Legacy Chapter:** Ch6
**Status:** 本版定稿

**Roadmap Intent:** 理解注意力机制如何统一建模序列依赖、上下文关系和可扩展训练。

## 本章要回答的问题

第5章说明，表示会随上下文改变，但可读出的信息不等于模型必然用好了它。本章接手结构问题：怎样让不同位置的表示按当前内容交换信息，同时不把整段序列的训练锁在逐位置等待中？

Transformer 的历史影响为什么不只是“模型效果更好”？它究竟改变了序列中的信息怎样流动，又为什么能与大规模并行硬件形成协同？

本章的中心命题是：**Transformer 把序列建模的核心操作改造成 content-dependent routing，使可见位置之间的信息可以沿短路径传递，同时让 token 维度上的训练计算更规则、更易并行；这种架构与 GPU 上的大规模矩阵计算相匹配，从而打开了规模化预训练路径。**这里的可见范围受 mask 限制，内容相关路由不等于允许生成模型读取未来。

它没有消除代价。标准全局 Attention 的成对计算随序列长度二次增长；如果显式保存全部打分，中间状态也有二次成本。自回归生成仍然逐 token 串行，KV Cache 又把模型内部状态变成推理系统的核心资源。Transformer 改变世界，也改变了 AI Infra 的瓶颈形态。

## 序列为什么比固定特征困难

在固定维度表格上，MLP 可以把全部输入同时送入网络。但文本、代码、语音和时间序列包含数量可变且顺序相关的元素。同一个 token 在不同上下文中可能表达不同含义，远距离位置也可能互相约束。

最朴素的方案是固定窗口：每个位置只查看附近若干元素。它容易并行，计算成本也可控，但远距离信息必须经过多层才能传递。若窗口宽度为 `k`，相隔 `m` 个位置的信息至少需要大约 `m / k` 层路径，深度和优化难度随依赖距离增加。

沿用上一章的杯子例子：杯子先在左箱，随后被移到右箱，最后问它在哪里。动作紧邻问题时，局部窗口就可能读到需要的信息。若在这次移动和问题之间插入许多不改变位置的句子，答案没变，单层窗口却够不到那次移动。问题不在能否读到附近，而在相关信息的位置会随输入改变。

另一种方案是维护递归状态：

```text
h_t = F(h_(t-1), x_t)
```

其中 `x_t` 是第 `t` 个输入，`h_t` 是读到该位置后的状态。RNN 的优点是天然表达顺序，并可用固定大小状态处理变长序列。对一般的非线性递归，`h_t` 依赖 `h_(t-1)`，后者又依赖更早状态，训练计算因此带有时间步依赖；具有特殊代数结构的递推能否改写为并行扫描，需要另外分析，不能从这条一般递归式直接决定。远距离信息还要经过长链路才能影响当前位置。

LSTM、GRU 改善了梯度和记忆控制，不能消除 token 级递归依赖。卷积序列模型允许更高并行度，也能通过堆叠或 dilation 扩大感受野，但信息路由主要由位置和固定 kernel 决定；不同内容通常仍走相同连接模式。

真正需要的新能力是：**连接关系应由当前内容决定，而计算结构又要足够规则，能在并行硬件上批量执行。**

## 从固定连接到内容相关路由

假设序列中每个位置都可以做三件事：描述自己正在寻找什么，描述自己能提供什么，再根据匹配程度聚合其他位置的信息。对位置 `i`，可以抽象为：

```text
h'_i = sum_j a(i, j, X) * v_j
```

其中：

- `X` 是整段输入表示；
- `v_j` 是位置 `j` 提供的信息；
- `a(i, j, X)` 是由当前内容决定的归一化权重；
- `h'_i` 是位置 `i` 聚合上下文后的新表示。

关键不在“加权平均”本身，而在权重 `a(i, j, X)` 会随输入改变。同一个 token 出现在不同上下文中，可以连接到不同位置。信息图不再由固定窗口或单一递归链预先决定，而是在每次前向计算中动态形成。

对杯子问题，如果那次把杯子移到右箱的动作在允许读取的过去，问题位置就有机会在同一层给它更高权重。若改成移动另一个杯子，最后的箱名没变，应该查的记录却变了。可见范围规定哪些位置能读，在这个范围内，权重可以随内容变化；能这样路由，并不表示模型一定能学对指代和更新顺序。

这就是 Attention 的高层含义：一种 differentiable、content-dependent 的信息路由机制。第 14 章会进一步解释 Query、Key、Value、scaled dot-product 和 mask；本章只保留架构层结论。

保留哪一种路由，对理论解释很重要。设两个位置提供数值 `0` 和 `2`，soft 权重各为一半，聚合结果就是 `1`；若简化接口只允许一次 hard 读取，且没有其他汇总通道，它只能取得某一个位置的值。这不是说 hard 路由普遍不能完成平均，而是说换掉读取接口后，必须说明还允许多少次读取、多少局部计算，才能比较两类模型。反过来，若只保留无条件平均，又会丢掉按当前问题选择信息的能力。

解释这项能力时，还要核对理论抽象保留了哪种路由：只允许读取少数位置的hard-attention模型可能丢掉soft权重的全局聚合，只允许均匀计数的模型又可能丢掉按query寻找内容的能力。[有限共同任务对照](https://arxiv.org/html/2610.32104v1#S5)暴露了这些差别，但不能把某类电路或通信模型包含一个算法，直接反推特定Transformer能在给定数据、优化和长度上学到它；允许无限本地计算的抽象尤其可能高估实际计算预算。可表达的构造、有限训练可学得、同分布成功与更长输入泛化须分验，有限失败也不证明绝对不可能。比较时固定任务/输入表示、模型与位置编码、训练/搜索预算并保留seed差异；已有公式条件或学习机制未被推翻，短路径与soft动态路由仍是合理设计，额外结构或监督则按任务与总费用另验。
<!-- source-family:SF-2026-ARXIV-2610-32104 -->

## 为什么短依赖路径重要

在全局 Self Attention 中，只要 mask 允许位置 `i` 读取位置 `j`，`j` 的信息就可以在同一层直接到达 `i`。无论二者相隔几个 token，这条最短信号路径都不再随距离线性增长。对 causal Attention，传递方向仍受先后顺序约束，不是任意两点都能双向交换。

短路径不等于模型一定学会长程依赖。模型仍可能受数据、位置表示、优化、注意力稀释和有限容量影响。但与必须沿时间步传播相比，它减少了结构上的障碍，使远距离关系更容易被表示和优化。

Attention 也不是“所有 token 永远同等相关”。权重由内容学习，模型可以在不同层和不同头中形成不同连接模式。Multi-Head Attention 的意义将在第 15 章展开；这里需要把握的是，多个路由子空间使模型能并行组织不同类型的信息关系。

## Transformer block 为什么可以堆叠

单次 Attention 主要完成 token 之间的信息混合。完整 Transformer block 还需要对每个位置进行非线性变换，并保持深层网络可训练。高层结构可以写成：

```text
X -> contextual mixing -> residual / normalization
  -> position-wise transformation -> residual / normalization
  -> next block
```

其中：

- Attention 负责跨 token 读取和混合信息；
- MLP/FFN 对每个位置的表示做非线性变换；
- Residual connection 提供信息与梯度的短路径；
- Normalization 稳定深层计算的尺度。

这些模块使用规则的张量形状，可以重复堆叠。模型深度扩大时，每一层都在已有表示上重新路由和变换信息。第 17 章会详细分析 layer 组织、Pre-Norm/Post-Norm 等设计；Part I 只需要理解这种规则、可复用结构为何适合规模化。

## 与 GPU 的协同不是一句“可以并行”

Transformer 的训练优势来自计算依赖和硬件执行共同变化。

一般的非线性 RNN 在同一条序列上要等前一时间步的状态。用 Self Attention 训练时，整段输入已经给定，许多 token 的投影、打分、聚合和 MLP 计算可以组织成大规模矩阵运算。GPU 擅长高吞吐的规则张量计算，因而能在 token、batch 和 hidden dimension 上提供大量并行工作。

对自回归训练，“已知整段”是指训练样本可一次提供，不是每个位置能读完整答案。输入相对预测目标右移一位，再用 causal mask 屏蔽后续位置，预测某个 token 时就只依赖它之前的样本 token；这些已给定的前缀让所有位置的预测可在同一层批量计算，不必等模型先采样出前一个 token。[原始 Transformer 的 decoder 说明](https://arxiv.org/html/1706.03762v7#S3.SS1)正是这两个约束的配合。生成时前缀尚未全部产生，这个并行条件便不成立。

假设杯子问题的续写里有两个相邻 token `x_t`、`x_(t+1)`。训练时两份预测可以同时算：预测 `x_t` 的位置看不到 `x_t`；预测 `x_(t+1)` 的位置可以读样本已经给定的 `x_t`，不必等模型的上一份预测。生成时虽然两步都能访问同一段问题前缀，第二步仍得等第一步选出实际的 `x_t`。前缀里的位置能批量处理，与未知续写怎样逐步产生，是两种不同的并行问题。

这不表示每个算子都自动高效。性能仍受矩阵形状、kernel fusion、memory bandwidth、communication、padding、序列长度和设备利用率影响。但架构提供了可被现代加速器利用的并行结构，编译器、kernel 和分布式系统才有空间继续优化。

当单卡放不下模型或 batch 时，规则层结构还可以配合多种并行方式：数据在 worker 间切分，矩阵维度在设备间切分，层在 pipeline stage 间切分。通信代价不会消失，但计算图比 token 级递归更容易映射到大规模集群。

因此，更准确的因果链是：

```text
content-dependent sequence modeling
  + short dependency paths
  + regular tensor computation
  -> scalable optimization on parallel hardware
  -> larger models and datasets become experimentally feasible
```

Transformer 不是只因 GPU 而成功，也不是单靠算法就自然扩展。架构、硬件、数据、优化和系统软件共同跨过了可行性门槛。

## 新设计立刻产生了新瓶颈

设序列长度为 `n`，hidden dimension 为 `d`。标准全局 Attention 需要考虑大量位置对，核心打分与聚合的计算量可粗略写为：

```text
Attention compute ~ O(n^2 * d)
Attention score state ~ O(n^2)
```

具体实现可以通过 fused kernel、tiling 和 recomputation 减少显存读写或不物化完整矩阵，但全局成对交互的计算结构仍随 `n^2` 增长。长上下文因此会迅速增加训练 FLOPs、activation memory 和执行时间。

相比之下，MLP 的主要计算常随 token 数近似线性增长，但会受较大 hidden expansion 影响。序列较短时，参数和 MLP 可能占据主要成本；序列变长时，Attention 的二次项越来越重要。不能脱离模型形状和 workload 简单断言某一模块永远是瓶颈。

训练并行也没有解决生成串行。自回归模型要生成第 `t` 个 token，必须先得到前面 token：

```text
p(x_1, ..., x_T) = product_t p(x_t | x_<t)
```

同一请求的 decode 不能把未来 token 全部并行算出。系统可以并行处理多个请求、多个候选或 speculative path，但基础依赖仍存在。

如果每次生成都重新计算全部历史，成本会随输出不断重复。KV Cache 通过保存历史 token 的中间 Key/Value 状态避免重复投影与上下文计算，却把显存容量、生命周期、碎片和迁移变成 runtime 问题。

复用的关键在于 causal 依赖：在参数、前缀与位置规则未变的标准前向计算中，新增 token 不会反过来改变过去位置的表示，因此历史 Key/Value 可以留待下一步使用。新位置仍要计算自己的状态，并读取所需历史；cache 省掉的是可复用部分，不是把整段上下文的后续计算降为零。第19章会沿一个具体 decode 步骤说明这一状态复用，第45章再接显存容量与运行时管理。

于是瓶颈从“序列训练难并行”迁移为：

- 长上下文中的 Attention 计算与显存；
- 大模型参数、activation 和 optimizer state；
- 多设备训练中的 collective communication；
- 自回归 Decode 的串行延迟；
- KV Cache 容量与请求级调度；
- 质量、上下文长度、吞吐和成本的联合权衡。

Part V 的很多设计，正是对这些新瓶颈的系统回答。

## 替代路线没有消失

Transformer 成为主流，不意味着递归、卷积或稀疏结构在逻辑上无效。

RNN 类设计具有流式状态和潜在线性序列处理优势；卷积具有局部性和稳定 receptive field；稀疏或局部 Attention 可以控制长序列成本；状态空间模型尝试在长序列效率与内容建模之间寻找不同平衡；混合架构可以把局部、递归和全局交互组合起来。

选择取决于约束。如果任务需要严格流式、设备内存很小或序列极长，标准全局 Attention 未必是最佳方案。如果训练生态、硬件 kernel 和模型兼容性更重要，规则 Transformer 结构又可能具有系统优势。

仍用杯子例子：若输入总是明确标识这一个杯子，而任务只问它当前在哪，流式维护一个当前位置就足够；没必要为每次查询重新读所有历史。若需求改成事先不知道会问哪个杯子，还要能引用任意一次旧移动的原句，单个当前位置状态就不够。这时可以保留可寻址的历史，按需读取；也可以在保留历史的同时维护流式状态，让只问当前位置的查询继续走较短路径。取舍先看要保留什么、怎样读取，再比较内存和时延。

因此，“Transformer 改变世界”是历史与工程判断，不是宣称它是所有未来约束下的最终架构。真正可迁移的原则是：信息路由、依赖路径、并行度、内存复杂度和硬件映射必须共同设计。

## 对 AI System 工程的直接含义

第一，模型结构决定 runtime 状态。Self Attention 与自回归生成共同产生 KV Cache，后者又决定显存容量、batching 和调度。

第二，训练吞吐不能只看峰值 FLOPs。序列长度分布、padding、activation、通信和数据输入都会决定 hardware utilization。

第三，长上下文不是只改一个配置。它同时影响位置表示、Attention 计算、KV Cache、TTFT、容量和成本，还可能改变模型实际使用远距离信息的能力。

第四，优化必须说明层次。FlashAttention 类工作主要重组单设备上的 Attention IO；tensor parallel 处理矩阵跨设备切分；PagedAttention 管理推理 KV Cache；Serving scheduler 决定请求如何共享 runtime。它们都与 Attention 有关，但不在同一知识树节点。

第五，benchmark 必须绑定 workload。训练序列长度、推理 prompt/output 比例、并发、模型形状、precision 和硬件不同，结论可能反转。

## 本章在知识树中的位置

第 4～5 章解释模型怎样优化以及形成什么表示，本章给出一种能把上下文化表示扩展到大数据和大算力的架构形态。训练可扩展以后，仍不知道新增预算该花在参数还是数据上；[第 7 章](./07-scaling-law.md)会讨论扩大参数、数据和 compute 时 loss 呈现什么经验规律，第 8 章再讨论这些条件如何表现为广泛任务能力。

本章与第 14 章的边界明确：这里回答 Transformer 为什么成为可扩展序列架构，只使用 Attention 的抽象路由；第 14 章才推导 Q/K/V、scaled dot-product、mask 和具体张量形状。Part II 的第 17～19 章还会分别展开完整 Layer、Decoder Only 与 KV Cache。

沿 Compute 横线阅读时，本章是架构起点：第 14、17 章把路由原则落实为 Attention 与规则 Layer，第 28 章把它放入训练 step，第 37 章切分单层算子，第 49 章再把模型语义映射为推理 execution plan。第 54、63 章不是新的计算算法，而是检查 execution plan 能否满足 HBM 与物理 placement 约束。

## 自检问题

1. 固定窗口、递归状态和内容相关路由分别怎样传递信息？
2. RNN 的 token 级依赖为什么限制训练并行度？
3. 短依赖路径为什么只是长程建模的有利条件，而不是成功保证？
4. Attention 与 MLP 在高层上分别承担什么职责？
5. 为什么规则张量计算使 Transformer 更容易利用 GPU？
6. 标准全局 Attention 的二次项来自哪里？
7. 为什么训练阶段 token 可并行，不代表自回归 Decode 也可并行？
8. KV Cache 缓解了什么重复计算，又引入了什么系统状态？
9. 为什么 FlashAttention、PagedAttention 和 Serving scheduler 不能视为同一层优化？
10. 在什么约束下，递归、卷积、稀疏 Attention 或混合架构可能更合适？

## 小结

Transformer 的突破不是孤立公式，而是信息流与执行形态的共同重构。content-dependent routing 让 token 根据上下文动态交换信息，短路径缓解远距离依赖，规则矩阵计算又让大规模并行训练成为现实。

这种成功把旧瓶颈转移成新的 AI System 问题：二次 Attention、参数与 activation 容量、分布式通信、自回归延迟和 KV Cache 管理。理解这条迁移链，才能把 Transformer 从模型名词连接到后续的 Scaling、Training System 与 Inference System。

## Review notes

本章有意不展开 Q/K/V 数学，也不把“并行”写成无条件性能结论。后续 Review 应继续检查训练与推理是否被明确区分，并在引入新架构时沿用“信息路径、并行结构、内存复杂度、硬件映射、运行时状态”五个维度比较。

优先核验入口：

- Ashish Vaswani et al., "Attention Is All You Need", 2017: https://arxiv.org/abs/1706.03762
- Ilya Sutskever, Oriol Vinyals, Quoc V. Le, "Sequence to Sequence Learning with Neural Networks", 2014: https://arxiv.org/abs/1409.3215
- Jonas Gehring et al., "Convolutional Sequence to Sequence Learning", 2017: https://arxiv.org/abs/1705.03122
- Tri Dao et al., "FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness", 2022: https://arxiv.org/abs/2205.14135
- Reiner Pope et al., "Efficiently Scaling Transformer Inference", 2022: https://arxiv.org/abs/2211.05102

- `SF-2026-ARXIV-2610-32104` — Daily2026-10-27，exact-v1 S3.2–3/S4.2/S5必要，R102正式2+1+2=5（原B6的U3不属本文增量）。仅soft/global与dynamic/query抽象缺口、expressivity/learnability/length分责；保abstract Easy非原theorem反证、bestseed/config选择与Index对象变化/有限失败，未读全F证明/任务附件或核代码/复现，不采普遍impossibility或模型排名。实际独核/POST见本日REVIEW。
