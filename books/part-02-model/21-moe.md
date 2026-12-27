# 第21章 MoE

**Knowledge Tree:** Part II 模型：一个 Token 如何变成答案
**Stable Knowledge Node ID:** `MODEL-MOE`
**Legacy Chapter:** Ch21
**Status:** 本版定稿

**Roadmap Intent:** 稀疏专家模型如何扩大容量，同时控制计算成本。

## 本章要回答的问题

Dense MLP 扩大参数量时，每个 token 都要经过更多参数。能否让模型拥有更大总容量，却只让每个 token 激活其中少数部分？Mixture of Experts 为什么会把一个 MLP 设计变成动态路由、负载均衡和 All-to-All 问题？

本章的核心判断是：**MoE 将总参数容量与单 token active parameters 部分解耦，代价是让模型每次前向都动态决定计算与通信路径。**稀疏的是激活路径，不代表 expert weights 使用稀疏矩阵存储。

第 20 章已经闭合从 logits 到 next token 的生成主干。本章不是 Sampling 后新增一个执行阶段，而是回到第 16 章的 MLP 子层：保持 Transformer Layer 的外部 shape contract 不变，只替换其中的容量组织方式。

本章使用 `B` 表示 batch size，`T` 表示 sequence length，`d_model` 表示 hidden dimension，`E` 表示 expert 数，`k` 表示每个 token 选择的 expert 数。

## 从 Dense MLP 的绑定关系开始

第16章的 Dense MLP 对所有 token 使用同一组参数：

```text
x -> W_up -> activation/gate -> W_down -> y
```

若把 `d_ff` 扩大，总参数与每 token FLOPs 同时上升。模型容量和执行成本被绑定。

这个绑定并非纯粹缺点：所有 token 使用同一大矩阵，训练信号直接汇合，执行形状稳定，也不需要按内容搬运 token。模型能放入目标设备、Dense GEMM 足够高效，或延迟与可移植性比总容量更重要时，继续使用 Dense MLP 很合理。MoE 要解决的是另一种压力：希望增加可学习的函数容量，却不能让每个 token 都支付新增容量的全部计算。

一种朴素方案是准备多个不同 MLP，但让每个 token 仍执行全部 experts 后再平均。这增加了容量，却没有减少 active compute。

为什么还要分成多个网络？如果一组样本上学到的调整总在破坏另一组的预测，就有理由让不同网络各自擅长一部分输入。[早期的局部专家研究](https://www.cs.toronto.edu/~hinton/absps/jjnh91.pdf#page=1)关心的正是这种训练干扰。把等权平均换成随输入变化的加权和，已经允许不同专家在不同样本上承担不同的预测责任。但只要每项权重都非零，哪怕有的只有万分之一，为了算出原来的和，仍得求出那一项。

要省掉一次专家前向，就得在**执行专家之前**知道可以跳过它。[稀疏门控的一种做法](https://arxiv.org/pdf/1701.06538#page=3)是让未选中的权重直接为零。下面的稀疏 MoE 增加一个 Router，每个 token 只进入 top-`k` experts：

```text
token state
-> router
-> selected expert MLPs
-> weighted combination
```

## Router 的 tensor shape

输入 hidden states：

```text
X [B,T,d_model]
```

Router projection 为：

```text
W_r [d_model,E]
R = X W_r              [B,T,E]
P = softmax(R,-1)      [B,T,E]
```

对每个 token，选择概率最高的 `k` 个 expert ids，形成集合 `S(x)`。抽象输出：

```text
y = sum_(e in S(x)) g_e(x) * Expert_e(x)
```

`g_e(x)` 是选中 expert 的路由权重，可能在 top-k 集合内重新归一化。不同架构可使用 top-1、top-2 或其他 routing，稳定问题都是“谁被选中、权重多少、负载怎样”。

每个常规 expert 仍把 `d_model` 维输入映射回 `d_model` 维，因而不同路径可以求和并接回 residual stream。这里的 `P` 是 expert 选择分布，不是第20章的词表输出分布；选择两个 experts 也不是生成两个候选 token。前者决定如何计算当前 hidden state，后者才决定由最终 logits 提交哪个 token。

## 一个 top-2 小例子

假设 `E=4`，某 token 的 router probabilities 为：

```text
P = [0.10,0.60,0.20,0.10]
```

Top-2 选择 expert 1 和 2。若在选中集合内归一化：

```text
g_1 = 0.60 / (0.60+0.20) = 0.75
g_2 = 0.20 / (0.60+0.20) = 0.25
```

若两个 expert outputs 为：

```text
E_1(x) = [1,0]
E_2(x) = [0,2]
```

组合输出：

```text
y = 0.75*[1,0] + 0.25*[0,2]
  = [0.75,0.50]
```

此 token 没有执行 expert 0 和 3。实际系统还要把 token dispatch 到持有这些 experts 的设备。

若只选 expert 1，仍在选中集合内归一化，权重就是 `0.60/0.60=1`，在排名不变时怎样微调打分都不会改变它。若直接保留全体 softmax 中的 `0.60`，输出则是 `[0.60,0]`，权重对该专家自身打分的导数为 `0.60×(1−0.60)=0.24`。两种方案只执行同一个专家，后一种却还给任务损失留了一条[经组合权重训练 Router 的路径](#任务信用与负载代理沿不同梯度路径进入)。

## Total parameters 与 Active parameters

设单个 expert MLP 参数量为 `P_expert`。忽略 router 和共享层：

```text
total expert parameters  ~= E * P_expert
active expert parameters ~= k * P_expert per token
```

当 `E` 增大、`k` 固定时，总容量可扩展，而单 token expert compute 主要由 `k` 决定。

但整模型算术还包含 Attention、shared layers、router 与 combine；真实执行另有 communication 和权重读取。不能用 `k/E` 直接声称端到端 FLOPs 或 latency 同比例下降。

例如，四个同宽 experts、每 token 选两个，expert 权重总量是 `4*P_expert`，该 token 使用 `2*P_expert`。这只说明相对“执行全部四个 experts”省去一半 expert 路径；若比较对象是一个同宽 Dense MLP，它反而执行了两份 MLP，并非天然更便宜。公平比较要说明是在固定总容量、固定 active compute，还是固定任务质量下比较。

让 8 个 token 经过这一层，假设每个专家的权重只驻留一份，所有指派都执行。四个专家全算要处理 `8×4=32` 行，先选两个只需派发 16 行。把专家总数增到八个、每次仍选两个，驻留的专家权重翻倍，派发仍是 16 行；再把每次选中数降到一个，驻留量不变，派发降到 8 行。如果恰好均匀分配，现在每个专家只分到一行，[第 16 章](./16-feed-forward-mlp.md#linear-为什么最终成为-gemm)里原本能合成 8 行的输入，现在要分别乘不同的矩阵。还要看这些行实际落在哪些专家、是否跨卡，才能判断少算的部分能不能换来更低延迟。

上面的估算还假定每个 expert 由独立矩阵实现。[MoBE 的受限压缩路径](https://arxiv.org/html/2508.05257v1#S3.SS2)让同层的上投影与 gate 投影各有一组基矩阵，各组只在同类投影的多个 expert 间共享，仍保留各自变换和原下投影。因此，整层常驻权重变少时，一个 token 仍可能要读或计算共享基与多份私有变换，激活参数不一定变少。缩小 top-k 是另一个会改变输出支持的选择，要与同 top-k 的压缩对照分开。运行时是否值得做，仍要实测共享基复用、算子布局与通信，再验跨任务质量；不能从权重容量下降推每 token 净加速。<!-- source-family:SF-2025-ARXIV-2508-05257 -->

## 为什么负载均衡是模型正确性的一部分

如果 router 总把 tokens 送到少数 experts：

- 热门 expert 超载或产生排队。
- 其他 experts 缺少训练信号。
- 矩阵 batch 不均匀，硬件利用率下降。
- 超出容量的指派可能被丢弃或改派，原 token 仍可沿残差路径传递。

理想路由同时追求 specialization 与 balanced load，但二者可能冲突。训练通常加入 auxiliary load-balancing objective，让平均 router probability 与实际 token assignment 不要过度集中。

先以 [Top-1 的均衡项](https://arxiv.org/pdf/2101.03961#page=7)解释这个代理。令一轮有 `N` 个有效 token，`f_e` 为容量截断前选中 expert `e` 的 token 比例，`q_e` 为全部 `N` 个 token 对 `e` 的平均 soft probability，可构造下面的均衡项，并以系数 `alpha` 加到任务 loss：

```text
f_e = count(argmax P_n == e) / N
q_e = sum_n P_(n,e) / N
L_balance = E * sum_e f_e * q_e
L_train = L_task + alpha * L_balance
```

若一轮已过多选择某个 expert，较大的 `f_e` 会使继续增加其平均概率受到更强惩罚；训练因而有机会将后续选择移向其他 experts。硬 count 本身没有普通排名内梯度，常规反传依赖 soft probability 这条路径，不能由公式推断已直接优化离散指派。Top-k 要另行声明按 token 还是按 assignment 归一，不能把上述 Top-1 的尺度原样搬过去。概率平均接近均匀也不保证本轮 argmax count 均匀，这正是下一层仍需 capacity 的原因。

例如，两个专家面对的每一行概率都是 `(.51, .49)`。平均概率只差两个百分点，Top-1 却把所有指派都送往第一个专家。若各行一起变为 `(.501, .499)`，均衡项从 `2×.51=1.02` 降到 `1.002`，排队的行数一行也没少。反过来，若只看容量截断后接收的行数，热点处超出上限的需求又会消失在统计里。辅助损失是代理约束，不证明所有专家语义均匀，也不保证每个 batch 完全平衡；权重过强还可能牺牲内容路由质量。

固定的均衡系数也会遇到各层压力不同的问题。[Skywork-MoE 的初版](https://raw.githubusercontent.com/SkyworkAI/Skywork-MoE/23fbe5a8366719deeea5ee80bb69d007da5b5aaa/skywork-moe-tech-report.pdf)给出两种独立控制。第一种对每个 token 的各专家 logit 做标准化，在标准差非零且缩放为正时保持本次 Top-K 的排名，改变混合强度和训练梯度。第二种观测各层实际被容量丢弃的 token 比例，用有上界的映射和移动平均设置下一轮该层的均衡损失系数。它改变的是损失的压力，直接给专家加路由偏置则会改变选择。丢弃来自容量和派发条件，比较时要固定这两项，并分别观察负载、任务损失和训练稳定性；较尖的门控并不能识别专家是否形成语义分工。 <!-- source-family:SF-2024-SKYWORK-MOE -->

这项代理的数值降低甚至不意味着更靠近均匀：令均匀向量为u，同一归一人口下有`E f·q = 1 + E(f−u)·(q−u)`，右侧是有符号交叉项，不是距离。两expert六token中，两份概率为(1,0)、四份为(.4,.6)，便有f=(1/3,2/3)、q=(.6,.4)，loss为14/15，小于均匀时的1。[Olmo-core中的受限反证](https://arxiv.org/html/2611.18956v1#S10.SS7)因此要求把hard requested、实际kept/drop、rank压力与soft mass另列，而不是只看辅助标量。这个构造不证明任意共享linear router都能达到该状态，也不否认stop-gradient count下soft路径仍能提供均衡梯度；单checkpoint改变系数的反向结果更不能授通用最优系数。统计与controller校准都有费用，任务质量或局部负载不合时，保留辅助约束/较简单控制并独立测真实dispatch，不以更低loss批准均衡或吞吐。<!-- source-family:SF-2026-ARXIV-2611-18956 -->

还要问公式中的“一轮”覆盖哪些 token。设两个同样大小的 micro-batch 分别以代码和普通文本为主，选择频率 `f` 是 `(1,0)`、`(0,1)`，软概率的平均 `q` 是 `(.9,.1)`、`(.1,.9)`。先算各 micro-batch 的 `2 f·q` 再平均，结果是 `1.8`；先在整个 batch 里统计共同的 `f=(.5,.5)`，再用它给各处的 `q` 加权，结果是 `1.0`。前一种做法在各处惩罚当地最常选的专家，后一种只约束统一核算人口里的分布。这改变了软概率梯度所用的权重，不是对同一个 loss 省一次通信；它给同域 token 集中路由留了余地，却没有消除每个 micro-batch 上的拥挤。

[一种全批均衡实现](https://qwenlm.github.io/blog/global-load-balance/#from-micro-batch-balance-to-global-batch-balance)只汇总同层各专家的计数，软概率和梯度仍留在本地；分片有效 token 数不同，须用同一归一人口与权重，不能一律按 rank 等权。若各 micro-batch 随梯度累积陆续计算，用目前累计的计数为当前片求梯度只能[近似完整批次目标](https://arxiv.org/html/2501.11873v1#S3)，因为早先反传时没有后续片的数据；计数应在 optimizer step 边界重置。作者在特定训练中观察到专家的域分工及任务收益，也报告局部负载仍会拖慢执行、加回较弱的局部项可部分缓解。这不是普适增益：同域分块少、同步或局部拥挤代价过高时，原局部均衡仍合理；采用新目标也须分别验各域质量和各 rank 的实际 dispatch 及慢步。<!-- source-family:SF-2025-ARXIV-2501-11873 -->

路由权重解释了单个 token 如何使用容量，负载均衡则约束一批 token 如何共享容量。即使训练目标鼓励均衡，某一轮仍可能拥挤，因此执行前还需要明确每个 expert 能接收多少 token。

## Capacity 怎样约束 Expert

一个常见抽象是为每个 expert 设置 token capacity。令 `N` 为本轮参与路由的有效 token states 数；没有 padding 或被屏蔽位置时可取 `N=B*T`。Top-`k` 会产生约 `N*k` 次 expert assignments，平均每 expert 负载为：

```text
average load = N * k / E
```

Capacity 可以写成：

```text
capacity ~= capacity_factor * N * k / E
```

`capacity_factor > 1` 提供不均衡余量。具体论文与实现对 batch、group、rounding 和 top-k 的定义可能不同，这个公式只用于理解方向。

接着前面的 `E=4, k=2`，让 8 个有效 token 各选两个专家。16 次指派平均每个专家 4 次，容量设为 5，总共能放 20 行。看上去还宽裕，为什么仍可能算不完？

假设四个专家分别收到 `[8, 4, 3, 1]` 次指派。每个专家只接前 5 行时，真正接下的是 `[5, 4, 3, 1]`，合计 13 行。后三个专家还空着 `1 + 2 + 4 = 7` 行，第一个却有 3 次指派没有着落。空行不能直接借用：把同一份输入交给另一个专家，乘的就不是原来那组权重。溢出的是三次**指派**，不表示三个 token 的两条路径都失效了。

现在有两个不同的决定。第一个是**还要不要算原来选中的函数**。丢弃（drop）会从加权和中去掉相应贡献，改派（reroute）会换一个函数，都需要重新检查质量。若必须保留全部指派（dropless），既可以把统一容量提高到 8，也可以让各专家按实际负载执行。前者若按等长批次计算，要为 16 次有效指派准备 32 行；后者仍要付出热点专家处理 8 行的时间和存储。

第二个决定才是**如何把接下来的工作排成矩阵**。仍按每组 5 行执行，若丢弃那 3 次指派，padding 就要填上 7 个空位；若 3 次都成功改派，只需补 4 行。两者都算 20 行，却都没有补回第一个专家缺的那 3 次计算。[等长批处理与稀疏执行的对照](https://arxiv.org/pdf/2211.15841#page=3)说明了为何会有这笔代价。判断一次优化时，应分别数路由请求了几行、保留了几行、内核实际处理几行。要解释通信和吞吐，还得问这些行需要送到哪里。

<a id="expert-parallelism-为什么需要-all-to-all"></a>

## Expert Parallelism 如何派发并恢复 Token

Experts 分布在不同 GPU 上时，本地 token 未必选择本地 expert。系统必须把每条路由交给拥有目标 expert 的设备，但 All-to-All 不是唯一的通信方式；按 destination 排列并发送是其中一条路径：

```text
local token states
-> dispatch by expert id
-> All-to-All
-> local expert GEMMs
-> All-to-All return
-> restore original token order
```

另一条路径先把 token 与路由信息汇集到并行组内，各 rank 只筛选落到本地 expert 的分配；专家计算后，按原 token 索引累加局部贡献，再 reduce-scatter 回 token 原分片。对 Top-K 的多路分配，应先用对应权重加权再合并。Megatron Core 0.5.0 的确版 wheel 在启用 sequence parallel 或 EP>1 的分支给出这个例子。相较按目标做 All-to-All，这条路径要容纳组范围的 token 副本和合并缓冲，仍须支付排序、通信与热点专家的成本。两条路径按组规模、活跃分配与物理拓扑比较数据量、缓冲和长尾，不能从 collective 名字推断吞吐。

逻辑上，dispatch 输入可看作 `[N,d_model]` token states 和 `[N,k]` routes。物理上需要 grouped GEMM、padding 或动态 shape 来处理每个 expert 的不同 token count。

从 token 视角，一个输入可以有 `k` 个目的地；从 expert 视角，它收到的是 `M_e` 个输入行。Packing 正是在这两种索引之间转换，必须保留原 token、expert id、route slot 与权重的对应关系。

若实际派发 `A` 次有效指派，每次发送一个完整向量、每个元素占 `b` 字节，有效载荷就是 `A*d_model*b`，返回同量级。若每个 token 都实际派发了 k 次（包括成功改派），就得到 `N*k*d_model*b`。上例若在派发前丢弃 3 次，`A=13`；若到达目的地之后才丢弃，发出时仍是 16 次。补齐行是否也随包发送、本地命中、设备内复用、协议与拓扑都会影响跨设备字节，不能把逻辑载荷当实测网络流量。

扁平 buffer 的元素个数没变，也不能保证切分还是沿正确的逻辑轴。[DeepSpeed 的 Tutel × TP 修正](https://github.com/deepspeedai/DeepSpeed/pull/8195)中，`[E·C,M]` 分别合并了 expert 数 `E` 和每 expert 容量 `C`，留下 hidden width `M`；直接沿第二轴切，切到的是 hidden 而不是 token slot，结果甚至仍能 reshape 成期待的形状。先恢复 `[E,C,M]` 再沿容量轴切，才能保住每条 route 的位置。验收要对照参考路径上逐 token 的 slot 与合并结果，不能只验 shape 或 bytes；未闭合时保留已验的执行路径。

<!-- source-family:SF-2026-DEEPSPEED-TUTEL-TP-DISPATCH-AXIS -->

Grouped GEMM 不是把 MoE 改成一个数学上的稀疏矩阵乘法。它把多个共享 dtype 和部分 layout 约束、但拥有不同 `M_e` 的 expert GEMMs 交给一次 library/kernel 调度：减少逐 expert launch 和 padding 机会，却仍要处理空 expert、长尾 `M_e`、metadata、对齐与负载不均。Dense GEMM、grouped GEMM 与通信融合属于第49章的 execution mapping；本章只拥有 router 如何产生这些不规则 expert batches。

Expert Parallel 与其他并行维度不同：

```text
Tensor Parallel    split one operator
Pipeline Parallel  split layer depth
Data Parallel      split samples
Expert Parallel    split expert set and dynamic token routes
```

组合后 process groups、checkpoint 和容错都会更复杂。

## Combine 把动态路径还原成同一个 Layer 输出

沿上面的 All-to-All 路径，若 return 只把未加权的结果送回来源设备，系统还要按原 token 与 expert assignment 恢复对应关系，再用这个 token 的路由权重加权求和。Top-2 例子中，假如专家 2 的 `[0,2]` 先返回，按到达次序配上第一个权重 `0.75`，就会得到 `[0.25,1.50]`；按指派记录把它配回 `0.25`，才得到原来的 `[0.75,0.50]`。另一条 reduce-scatter 路径已在各设备按 token 索引累加加权贡献，归约回来源设备的就是和，不能再乘一次权重。忽略容量溢出的特殊处理，并将有效位置回填原 batch/sequence 布局，逻辑形状可以写为：

```text
expert outputs associated with routes [N,k,d_model]
+ route weights                       [N,k]
-> weighted sum over selected experts [N,d_model]
-> restore batch / sequence layout    [B,T,d_model]
```

如果专家 2 的指派被丢弃，缺的就不是一个排列索引了。保留原权重得到 `[0.75,0]`，把幸存者重新归一化得到 `[1,0]`，都恢复不了第二个分量。若一条都没留下，分母为零，必须事先规定兜底，例如将这条稀疏分支置零，保留残差和独立的共享路径。

至此，router 选择、负载约束、capacity、dispatch、expert compute 与 combine 构成一个闭环。它替换的是 MLP 内部路径，输出仍可接回原 Layer 的 residual stream；后面各条分支改变的是这个闭环的不同约束，不能绕过输出对应关系和质量验收。

## 通信为何可能吃掉稀疏收益

MoE 减少的是未选 expert GEMMs，但新增：

- Router projection 与 top-k。
- Token permutation、packing 与 metadata。
- 跨设备派发与合并，例如两次 All-to-All。
- 不均衡造成的小 GEMM 或 idle time。
- Expert weights 的总存储与加载。

互联较慢、batch 较小或路由高度不均衡时，MoE 可能无法把 active FLOPs 优势转成 latency/throughput 优势。

所以性能结论必须绑定 `E`、`k`、expert batch、topology、precision、sequence 和并行策略。

把 top-2 案例从一个位置扩到两个位置，若两者都命中 experts 1 和 2，四份任务集中在两处；若后一位置改选 0 和 3，任务总数仍是四份，但四个 expert 各一份。容量上限、设备等待和合并时机可能不同，第二种分布也不一定更快：如果四个 expert 分布在更多设备上，或小 GEMM 难以摊薄读权重开销，得把新增搬运一起算。比较 Dense 与 MoE 时，要在同质量约束下同时观察实际 expert 分布、跨设备字节和尾时延，不能拿 `k/E` 代替测量。

## 推理时为什么仍然不免费

推理中 Router 仍逐 token 决定 expert。Batch 内 tokens 可能分散到多个 experts，Decode 每步 token 数又可能较少，导致 expert GEMM 难以形成高效率大矩阵。

总 expert weights 也必须放在 GPU 集群、CPU 或其他层级。Active parameters 少不等于 total capacity 不占存储。

在线系统还需要考虑：

- 请求之间路由分布是否稳定。
- Expert placement 与热点。
- Tensor/Expert Parallel 的拓扑。
- 每步 All-to-All 对 TPOT 的影响。
- 容量不足时是否允许 drop。

这些问题由模型的路由需求引出，却没有唯一的运行时答案。以下只解释它们如何约束模型语义与部署身份，具体调度、通信实现和性能调优仍交给训练与推理系统章节。

### 稀疏收益取决于 Expert Branch 在整网中的 Compute Leverage

一个纯算术时间例子能说明上限：假设原执行总时间100单位，其中80单位来自可缩减的 expert branch；将该部分减半、其他部分不变且不计新增开销，最多降到60单位，而不是50。若 expert branch 原来只占20单位，同样减半只能降到90。真实路由、搬运和小 GEMM 开销还会进一步缩小收益；这里是成本分解，不是任何模型的 benchmark。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-15484:start -->
只报告 active parameters 或固定 top-k，在 expert branch 占整网计算的大部分时能近似说明节省；若 backbone 的 dense 部分主导 FLOPs，同样的稀疏率几乎不改变总成本。matched-compute 评估因此要显式记录 expert-compute ratio、top-k、dispatch axis 与整网 FLOPs，而不是把 router 局部稀疏直接升级为系统收益。模型 owner 决定可访问容量，executor 才测量实现后的真实 leverage。

提高 expert branch 占比可以放大条件计算收益，也会放大 routing error、capacity overflow 和通信；只调整 top-k 甚至可能在固定架构下反转 sparse-vs-dense 排序。batch-axis Soft-MoE 在 per-sample CNN 中还可能跨样本混合不该共享的状态。exact-v1 只支持 §3 的 hard/soft routing、§4–5 的视觉模型与受控 sweep，不证明该阈值跨 Transformer、硬件和 workload 普适。leverage 低、batch 语义不允许混合或通信成为主导时，应回退 Dense/较小 expert pool 或重新设计 backbone，而不是继续增加 experts。<!-- source-family:SF-2026-ARXIV-2605-15484 -->
<!-- semantic-body-binding:SF-2026-ARXIV-2605-15484:end -->

## 扩大容量时，先决定稀疏单位与共享边界

基础闭环已经成立，但“更多参数、较少激活”还没有决定参数应放在哪里。以下分支分别改变架构预算、共享方式、路由单位和序列单位：它们可以在条件允许时组合，也可能相互冲突，不能排列成所有模型都应依次升级的路线。

只读主线可以到[机制演进的对照](#从机制演进到系统设计)与[小结](#小结)；若开始诊断一个具体 MoE，要先区分[路由学错了或分布不稳](#路由训练与状态均衡选择和贡献不能混成一个目标)、[容量预算装不下](#把固定-capacity-扩展为有边界的计算预算)和[已选路径无法高效执行](#执行约束把已选路径变成可部署的工作集)。

### Total / Active Parameters 只是约束坐标，不是架构答案

`total parameters` 近似描述权重容量与存储压力，`active parameters` 近似描述单 token 经过的 expert
compute；它们是比较 MoE 的必要坐标，却不能唯一确定 architecture。相同两个预算仍可能由不同的
depth `l`、width `d`、expert count `E`、Top-K `k` 与 expert granularity `g` 组成：

```text
memory / parameter budget
-> choose depth, width, expert count and granularity
compute budget
-> choose active experts and dense-core size
-> derive executable dispatch and communication shape
```

增加 experts 会扩大可路由容量，但为了守住固定 total budget，可能迫使 dense core 变窄或变浅；增加
Top-K 可能让更多容量参与单 token 计算，却同步增加 GEMM、dispatch 与 All-to-All。相同 sparsity ratio
`E/k` 也不表示相同质量或系统成本，因为 `E` 和 `k` 分别改变 weight residency、expert batch、routing
choice 与 communication fan-out。

固定两笔参数预算再试一次。忽略偏置，保持输入和输出宽度不变，把 4 个专家的中间宽度都减半，同时把专家数从 4 增到 8、每次从选 2 个改为选 4 个。每份 FFN 的投影矩阵参数减半，因而总量仍为原来单份的 4 倍，每个 token 仍用 2 份的量。但 8 个 token 的指派从 16 次增到 32 次，普通线性路由器也要给两倍的候选打分。若希望缩小的是每次派发的向量，切窄 FFN 中间层没有用：它发生在 `d_model` 维输入到达专家**之后**。

固定参数上限仍不等于固定服务显存。相同总参数下，如果把部分容量放进不同时激活的 experts，就可改选更窄或更浅的共享主干；这不只改变每 token 计算量，也改变逐层保留的 KV 形状。[联合缩放的受限对照](https://arxiv.org/html/2502.05172v1#S4)在约 1.1B 总参数、同估算训练 FLOPs 下比较 Dense 与 2／4 专家配置，受测 MoE 的验证 loss 较低；再把 MHA 的 KV 和整个服役期间要处理的 token 分别计入内存与计算约束，拟合得出的最优配置还会移动。后两项是模型账，不是生产内存或尾延迟实测。GQA、并行切分、精度和并发改变缓存占用，路由通信与 kernel 利用率还会改变实际成本；应以目标请求和质量约束重测。若共享主干缩小后质量不合格，或稀疏执行没有兑现节省，原 Dense 或已验证的稀疏配置仍是合理对照。<!-- source-family:SF-2025-ARXIV-2502-05172 -->

总专家数还有一个统计约束，不能只从单 token 激活量判断：当训练样本被分给更多专家，每个专家实际获得的支持也会改变。在固定输入分区、每区只返回一个学习常数的[受限回归分析](https://arxiv.org/html/2510.03151v1)中，扣除共同的不可约噪声项后，平方风险可分为该分区最优常数的近似误差与用有限样本估计这些常数的误差；细分区域可能减小前者，却使后者承受更少的样本。更多可路由容量因此不自动带来更低测试误差。

这个例子依赖固定分区、平方损失和噪声条件；高率小区域近似、每区正概率与足够样本的上界不能直接变成深层语言 MoE 的专家数定律，共同学习 router 的费用也未被计入。空区域用全局均值兜底不等该专家已经学会本地函数。模型选择应同时检查每专家的训练支持、未覆盖区域与独立质量回归，并计入路由、存储和训练成本；数据不足或路由分布改变时，较少专家、共享或 dense 路径仍可能更合适，不由“激活很便宜”批准无限扩容。<!-- source-family:SF-2025-ARXIV-2510-03151 -->

专家数还可以按统计可识别性选择，而不只按算力或固定分区风险扫描：在给定混合模型里先拟合较多组件，再沿合并路径结合高度与likelihood提出数量，避免对每个候选数从头拟合。[受限Gaussian线性expert分析](https://arxiv.org/html/2510.12744v1#S3)依赖IID、紧参数域、有界连续输入及相应分离/Condition K和渐近权重窗口，K₀至少为二；它不是Transformer深层token路由的通用专家数定律。统计MLE与有限EM返回的局部解也须分开，不能把一致性保证自动交给一次训练。模型族、初始过拟合数、合并/阈值、样本支持与独立预测质量共同验收，初始拟合、整条path及选数均计费；族、识别条件或优化失配时，保较少专家/dense与有界独立配置比较，不由一条dendrogram批准真实组件数、全局最优或免费容量搜索。

<!-- source-family:SF-2025-ARXIV-2510-12744 -->

总容量相同也不能只按深度单调增加 experts：冻结同一 backbone、固定 router、replay 与 load-balancing 目标后，改变各层专家分配仍会影响不同任务的收益与遗忘。[HuBERT 上的有限分配对照](https://arxiv.org/html/2602.12746v1)把24层分四组，各组六层分别配2/4/6/8个 LoRA experts，实际120个专家实例而非全模型20个；更偏深层的同预算方案并未更好。它支持按层分配作为独立配置轴，不授 speech 或其他 LLM 的通用 depth 规律；ASR/LID readout 不同、英语保留及部分指标反退都须分别验收。专家驻留、Top-K 路由、replay 与任务 readout 有实际费用，trainable 比例不等总内存或时延；人口、readout 或执行预算改变后重新校准，收益不稳时保留固定分配、普通 LoRA 与已验证 replay，不以深层路由频率代替功能证据。 <!-- source-family:SF-2026-ARXIV-2602-12746 -->

小中规模搜索中拟合出的 exponent 可以帮助生成候选，不能成为跨规模定律。真实设计还必须把 HBM、
parallel divisibility、load imbalance、topology、kernel efficiency、training tokens 与 Serving SLO 加入
约束；当这些条件变化时，论文搜索空间内的“最优”也会变化。因此 total/active parameters 继续作为
model-card 粗 contract，architecture search 则必须用 loss evidence 与 system cost model 联合裁决。

调整expert组织还要分开固定active与固定total两种比较。[一次有限配置扫描](https://arxiv.org/html/2605.11689v1#S3)中，增加inactive容量可以获益，但将原dense FFN拆细、在相同active预算中加入always-active generalist，或改成所测两种宽度池，并不自动改善质量；最佳granularity也随总预算与有效规模变化。Active FFN参数匹配不是完整FLOPs或墙钟匹配，较小模型的反侧还随训练token预算改变。高expertcount下固定bias增量可能过粗，dropless收益也可饱和，不能据此宣布balance无关或sharedexpert普遍有害。全部sweep、常驻权重、路由和通信仍付费；预算、数据或执行形状改变时，保留dense、同宽固定pool与邻近规模校准，不将局部最佳配置当跨规模配方。<!-- source-family:SF-2026-ARXIV-2605-11689 -->

同宽 expert 让 GEMM、placement 与容量估算简单；若不同 token 确实需要不同 FFN 宽度，可以先路由到宽度组、再选组内 expert。结构预算随之多出两层责任：模型 owner 选择宽度与组间/组内路由，执行 owner 则决定每设备是否放置跨所有宽度组的一套 expert。后者能使**静态参数组合**对称，却不能保证动态 token 工作量或 GPU 时间对称；组内路由、padding、通信和真实利用率仍需分别验收。宽度选择错误、窄组欠训练或大 expert 热点会破坏收益；布局成本高或质量差异不足时，同宽 expert 与固定 placement 仍是可靠路径。[异宽分组的 exact-v1](https://arxiv.org/html/2604.23108v1)只给受测模型的质量、路由比例与布局证据，不把 activated parameters 或难度 proxy 升格为真实时延保证。

<!-- source-family:SF-2026-ARXIV-2604-23108 -->

另一条宽度分支不增加不同宽度的 expert 组，而在同一个 expert 内共享嵌套 prefix：上投影取前若干列，下投影取对应行，使较窄路径复用较宽路径的参数。要让这些切片可用，训练同时计算全宽和随机宽度的 loss；它增加双 forward 成本，也要求不同 prefix 获得足够训练，不是对任意既有 checkpoint 做无代价的 post-training 弹性化。router 仍先选择 experts，随后才把已选 expert 的概率映射为宽度，不能把“切同一 expert”与“去另一个 expert”当作相同容量决策。

宽度映射可以用概率的幂变换调节集中程度，再按目标额度分配、裁剪和离散化；但裁剪后的实际总量未必严格等于输入额度。受测配方为各额度冻结 backbone/router、用有限校准数据选择一个映射参数，不能把校准最优推广到任意输入或精确预算控制。[受限原始证据](https://arxiv.org/html/2602.06154v1)只支持从初训中学习多宽 prefix 的质量—MFLOPs 取舍，未验证任意后训练弹性、真实 latency 或 Agent/self-speculation 应用；离散切片的梯度实现也未在必要原文中充分披露。prefix 欠训练、校准失配或真实执行成本不合算时，固定宽度或已验收的异宽分组仍是合理回退。<!-- source-family:SF-2026-ARXIV-2602-06154 -->

已有MoE checkpoint要支持多档宽度时，也可以先在每个expert内对gate/up/down三份矩阵作同一中间维置换，使完整函数不变，再按一次saliency排序将候选宽度放在共同prefix坐标中；随后学习不依赖当前token的expert宽度，跨预算共享恢复后的低秩适配。[受限后训练分支](https://arxiv.org/html/2606.27866v1#S3)与从初训共同学习多宽prefix不同：置换只保完整函数，剪切与恢复仍需训练和逐档验收，来自同一排序也不保证所有预算的expert选择全序嵌套。按实际token负载估算的计算成本与按参数计的裁剪率不是同一分母，更少宽度不能自动交给原GEMM获得净速。Standalone可另存切小的checkpoint，online切换却仍驻留完整base，并支付padding、重排、gather和专用grouped kernel费用；局部吞吐仍慢于独立离线切片且不是尾SLO。排序、宽度学习、teacher/共享恢复、逐档质量与目标runtime回归均计费；共享恢复干扰、质量或布局不合时，保独立逐档恢复、固定宽度和原MoE，不由一份父权重批准所有执行点等价或无中断控制。<!-- source-family:SF-2026-ARXIV-2606-27866 -->

共享prefix只保证参数重用，不保证不同宽度产生相近的预测分布。另一条初训分支每步从有限宽度集合中有放回抽取两个宽度，在同一batch做两次forward，保留各自任务loss，并以双向KL把一侧stop-gradient预测作为另一侧的目标；两次抽到相同宽度时，约束的是随机forward的一致性，不再是大宽度单向教小宽度。这把子网间的耦合从共享权重推进到输出分布，但不强迫所有宽度函数相同，也不证明窄路径无质量损失。[受限NMT配方](https://arxiv.org/html/2610.32115v1)还让token与翻译方向生成sigmoid激活门槛，以straight-through代理训练离散选择；被选输出继续乘独立sigmoid权重，平均expert-count惩罚不是逐token硬额度，always-on共享expert也不能从成本中省略。

这一分支支付双forward、预测分布一致性和共享路径的训练费，不能把一份训练得到多宽度族说成训练免费；其每步成本约为所比标准MoE的2.2倍。训练时先算完整上投影再mask的式子，也不直接证明执行kernel已按宽度缩小，部署仍须实际切矩阵并验收。作者小规模encoder–decoder翻译对照中，完整组合并非各宽度最优，低于受训最窄宽度会严重退化，窄版在单样本M4 CPU上仍慢于所比dense Base；H100较大batch的吞吐不能迁作边缘单请求或服务SLO。主文的同checkpoint表述与附录按各宽度独立选最佳checkpoint尚有选择口径张力，因此这里采用训练耦合机制，不认证所有报告点来自一个固定选定checkpoint。训练宽度集合、路由/共享成本、子网选择与完整质量—时延测量必须绑定；一致性损害大子网、窄路径欠训练或dispatch费用占优时，保留原全宽/随机宽度训练、固定router与单一已验证宽度。<!-- source-family:SF-2026-ARXIV-2610-32115 -->

固定 `depth / width / top-k` 的 MoE 最容易分别优化训练与 Serving；当同一权重族要覆盖多档 latency、memory 与 cost budget 时，可以把这些选择变成训练期采样的 subnetwork path。这样一次训练产生多个执行点，却把“模型版本”扩成：

```text
shared checkpoint
+ active depth / expert subset / top-k profile
+ profile calibration and quality envelope
+ kernel / collective / placement plan
```

共享参数会让不同路径的梯度互相干扰，低频子网可能欠训练；每个 profile 还需要独立的 quality、capacity 与 SLO 验证。固定模型在 workload 稳定、极致性能或认证边界严格时仍更容易优化。Elastic super-network 因而是 deployment portfolio 的条件分支，不是 MoE 的默认终点。

也可以只在训练时保留多个专家，而不把路由带到 Serving。[Experts Weights Averaging 的 ViT 分支](https://arxiv.org/html/2308.06093v1#S3.SS2)在 token 数可整除时随机均分，每个 token 只经过一个同形 FFN。每步权重更新后，专家以混合比例 `β` 向其余专家的参数均值靠拢；导出时才对全部专家取参数均值，替换成一个稠密 FFN。训练仍要支付多份权重、优化器状态和混合成本。平均参数不等于平均非线性 FFN 的输出，也不保证保留原有路由函数；部署应单独回归导出模型。保留 top-1 路由、只在训练前半程混合的 Early EWA 是另一分支，不能用其结果替稠密导出签字。<!-- source-family:SF-2023-ARXIV-2308-06093 -->

### Shared-first 与 Routed-residual 是另一种容量分工

若两个专家都要算同一组中间通道，分别派发可能重复计算；把这些通道交给共享路径，又未必还该让原来的两个专家承担其余工作。[一组受限对照](https://arxiv.org/html/2608.10392v1)冻结专家、抽出写入方向相近的通道后，为余下的通道重新训练 Top-2 路由器，发现专家排序常常改变。方向相近只是提出可共享部分的线索，不保证两份输出相同。

该设计把各专家的中间通道对齐分块。每个 token 先给出共享需求 `α`，用它决定共享块数和共享输出的系数，再用输入与块原型的匹配分数选择具体的块。其余专家只算互补的块，按各自分数从高到低选到累计概率至少为 `1−α`。例如 `α=0.3`、排序概率为 `(.6,.2,.1,.1)` 时，选前两个，原样保留的系数与共享系数合计 `0.3+0.6+0.2=1.1`。这里的「剩余」是未交给共享路径的**通道**，不是先算出一个真实预测误差，也不是强制总权重为一。

在作者的 DomainBed 与 GLUE 对照里，固定共享比例、改用固定前缀或固定两个剩余专家都弱于联合方案。这还不能证明共享一定能抵御路由抖动：共享块本身也由输入选择，且共享容量可能形成瓶颈。仍要对照普通 Top-k，测共享工作量、路由熵、通信和尾部质量，不能由共享路径的存在排除专家坍塌。
<!-- source-family: arxiv:2608.10392v1; semantic-body-binding: shared-first-routed-residual-capacity-boundary -->

路由还可读取同一样本前层已经执行的residual，而不只看当前token：保留always-active共享分量，把新增容量放进routed residual experts，再以对齐后的层间表示差更新sample-private fast-weight状态，供后层读取。[受限DeMoE分支](https://arxiv.org/html/2610.25742v1#S3)用实际support与amplitude产生的detached response监督辅助预测器，不把未执行专家当作已有标签；这份临时depth状态也不是持久更新模型。拆路收益须抵过损失的正transfer与状态迁移误差，active宽度下降仍可伴完整推理反慢。Fast-weight/readout、辅助训练、常驻全部expert与dispatch都计费；共享冲突、state失配或净质量/预算不合时，保原dense/shared路径、固定TopK与无此临时状态的router，不从较稀疏结构签发端到端提速。
<!-- source-family:SF-2026-ARXIV-2610-25742 -->

如果只想让同一 token 的后层 router 继承前层的选择依据，不必先把已执行 expert 的响应写入状态。[RMoE 的层间路由对照](https://arxiv.org/html/2408.06793v1#S3.SS2)用每层投影后的当前输入与上一层 router hidden 更新 GRU，只让该状态参与本层 top-k；各层 expert 仍处理原层输入。这条额外的路由信息路径沿深度传递，不跨 token 时间步，也不是共享 expert 参数或重放上一层的 expert ID。移除层间传递但保留相同参数量和 FLOPs 后，Enwiki8 的表现下降（表 4），说明该局部收益不只来自给 router 增容；没有由此验证生产负载均衡、all-to-all 或推理时延。选择质量不足以抵消状态传递与逐层计算时，独立 router 仍是基线。<!-- source-family:SF-2024-ARXIV-2408-06793 -->

共享路径始终执行，也不要求它以固定系数加在混合之外：可让router为共享成员计算logit，与已选稀疏成员在同一分母中归一化，使公共路径的相对贡献随输入/任务变化，而选择集合仍保留所有共享成员。[受限LoRA-MoE多任务对照](https://arxiv.org/html/2510.00570v1#S2.SS2)支持比较这条aggregation分支，不证明共享系数较大就支配输出，或系数和为1便使范数、梯度冲突与训练全程稳定。实际贡献还取决于expert输出尺度；task-specific router/head与分开前向也不等模型自动发现了独立知识部门。应明确总active数是否包含shared、归一人口、LoRA缩放及任务身份，再比较质量与完整执行。局部细粒度和任务指标仍有反退，固定expert因子参数也不固定router或驻留/通信费用；全部专家训练、多任务前向、gate计算、粒度/权重搜索与回归均付费。尺度、任务或净预算不合时，保留原固定共享路径、已验稀疏LoRA组合或独立任务适配，不用更小gate批准跳过共享计算或把有限视觉MTL收益迁成通用LLM保证。<!-- source-family:SF-2025-ARXIV-2510-00570 -->

路由依据还可以有两个层级，而不把所有token只交给同一种内容router：先按本次输入是否带生成条件区分conditional与null路径，再在conditional路径中以token与可学习prototype的相似度选择少量专家，同时保留始终执行的共享FFN。[受限diffusion-MoE分支](https://arxiv.org/html/2510.24711v1#S3)因此先划分sample的条件身份，再分配token容量，不是把patch分成前景/背景，也不表示null分支不消耗计算。应绑定条件来源/null编码、两级选择、共享与稀疏成员及宽度；identity gate可为负、未按概率归一时，不能借softmax直觉解释贡献或补成凸组合。

Prototype还可用token自指派的聚合中心作为对比参照，帮助路由形成差异，却不使这些自生产中心成为真实语义标签或独立专业化证据；ImageNet类别条件仍是外部监督，不能把全部训练叫无监督。共享与被选专家各用较窄FFN时，常见激活是两条路径之和，不是只执行一个专家，名义参数预算也不代真实kernel与dispatch。负载/对比目标、中心更新和所有条件/null前向、训练与独立画质回归均计费；混合auxiliary边界未闭前不照抄完整recipe，有限ImageNet/无CFG主配置也不签通用生成收益。分工、质量或净费用失配时，保原dense FFN、普通Top-k及固定共享路径，不由prototype可视化或较少active参数批准真实语义隔离、无损或硬件净速。

<!-- source-family:SF-2025-ARXIV-2510-24711 -->

扩散token的router也可读取上一轮生成器对clean endpoint的估计，而不只读取当前noisy hidden。先以clean训练图的Laplacian saliency softmax作KL target，再在部署用此前模型的x0估计提出expert组合，首步仍从noise代理开始；[SharpMoE的受限分支](https://arxiv.org/html/2606.26938v1)改变router的条件producer，不等部署取得GT或soft affinity就是硬FLOPs预算。上一轮估计的错会进入路由和下一轮生成，训练递推xt的式子与算法fresh interpolation人口未闭，不能补为精确全轨迹recipe。预训500k后额外100k迭代、T10多次求值且所有参数更新，并非同费继续训，部分质量与效率对照有限；基座重训、saliency制备、全前向/dispatch与质量回归均付费。条件、schedule或质量失配时保当前hidden router、普通Top-k/dense及原sampler，不由clean名词、soft loss或少active参数批准无误路由、无损与硬件净速。<!-- source-family:SF-2026-ARXIV-2606-26938 -->

共享 forward 并不阻止 routed experts 在训练时继续追逐同一更新方向。若公共容量用固定左右谱基的投影 $P_U,P_V$ 表示，令两侧谱基的秩均为 $r$（不是路由的 top-k），可以把一次梯度 $G$ 拆成 common 更新 $P_UG+(I-P_U)GP_V$ 与 unique 更新 $(I-P_U)G(I-P_V)$，分别交给公共权重和双侧互补的 expert 权重；后一项在固定基下避开两侧 common 坐标，前一项却可有两个交叉分量、rank 达到 $2r$，不是天然 rank-$r$ 更新。这是 update authority 的分责，不等于专家语义互斥。[SD-MoE 的受限证据](https://arxiv.org/html/2602.12556v1#S3)每16步刷新 SVD 基，但参数、optimizer 与基更新后是否重新对齐仍需独立检验，不能把固定基投影性质延伸为整个训练持续严格正交；刷新和不同学习率也有成本，所测吞吐约下降5%，且存在任务反退。应同时验收实际参数子空间、质量和训练预算；刷新漂移、尾部任务掉分或成本不合算时，普通共享路径、原 routed MoE 与 dense 仍是合理回退。<!-- source-family:SF-2026-ARXIV-2602-12556 -->

不新增共享参数时，也可直接改变co-routed experts的更新耦合：每token按routing权重采一个leader，保留其taskgradient，按门控与强度削去follower outputgradient沿leader近期梯度基的分量；基只累计其作为leader时的原始梯度，投影先于本步历史更新。它保留原taskloss却改变实际更新，不等普通optimizer或专家功能必然分离；有限alpha、陈旧/退化基、非线性与Adam状态都使局部正交不等全训练保证。小模型对照支持有条件的质量取舍，也保任务反退；历史驻留、正交化、投影与质量回归均计费。更新一致性、数值或净质量不合时，保原router/auxloss和普通专家更新，不由更大的output角度宣布真实语义专化。 [受限机制与对照](https://arxiv.org/html/2610.29355v1)。<!-- source-family:SF-2026-ARXIV-2610-29355 -->

已有 dense checkpoint 转成 shared/routed 分工时，也不能只按权重大小拆专家。一个条件初始化分支先在校准样本上统计 SwiGLU gate 的输入激活 profile，以跨样本变动决定各层共享比例，把稳定高激活 neuron 留在共享路径，其余聚类成专家；切片须保持同一 neuron 的 gate、up、down 对应，router 可由 gate 向量初始化。但初始化方便不表示函数保持：剪枝时的无权重求和与继续预训练时的 softmax 加权已是不同计算。[ExpertWeaver 的有限对照](https://arxiv.org/html/2602.15521v1#S3)中，25% active sparsity 仍明显掉分，全部权重仍存，校准及 200B token 继续预训练、SFT 也有成本；固定单 GPU 并发的吞吐收益不能推广成总训练更省或所有负载 SLO 改善。于是共享比例与 expert 切片应绑定校准人口、计算函数和训练 artifact，验收质量、权重驻留及实际 dispatch 成本；分布失配或预算不合算时，原 dense、原生 MoE 和更充分训练仍是共存选择。<!-- source-family:SF-2026-ARXIV-2602-15521 -->

### 专家函数也可改变，但输入输出与预算仍须闭合

前面的 shared/routed 设计决定哪些容量总被执行，下一步才是决定每个被选函数表达什么。改变 expert 的内部归纳偏置，与改变它被调用的机会，是两条可以独立验收的轴。

Router选择“执行哪个expert”，还不等于规定expert内部只能是同形MLP；当输入存在值得建模的周期性结构，可以保持原Top-K与加权输出接口，另让被选函数并列计算learned phase的sin/cos特征与time-linear分支，再拼接送给后层。[一个受限表示分支](https://arxiv.org/html/2507.06502v1#S3)把这种函数偏置放在attention之后，而不是从真实物理频谱读取已知周期；router加权不证明周期专家被唯一识别，频率更多也不保证更好。小型时序对照同时依赖预训、归一化与迁移人口，个别目标仍反退，不能把平均预测分数归因于harmonic单一部件或外推语言模型。新增谐波计算、拼接投影、训练与全部dispatch均付费，完整任务质量与净费用不合时，普通MLP expert、原dense分支及原已验证router仍合理，不因函数形式新颖就改变容量和执行合同。
<!-- source-family:SF-2025-ARXIV-2507-06502 -->

当专家的训练支持本来带有可核的频率坐标时，还可以把这种先验放在专家制备与路由输入两侧，而不只让被选函数学习周期特征：先按人工分析的频率标签重采样语料，分别预训练线性预测器，再冻结这些预测器，训练读取当前输入归一化功率谱的稀疏 router 与补充专家。[一条受限时序分支](https://arxiv.org/html/2509.15105v1#S3)因此把专家的已训支持、当前序列的谱证据和实际加权输出分开；较常激活某个专家不证明它是唯一频带滤波器，谱能量与低路由 entropy 也不认证预测正确。改变 lookback 的插值或降采样会移动真实时间与频率坐标、丢失高频，不能把较长原序列称为模型直接消费了同样长的上下文；所印尺度搜索与归一化接口未闭合时，不照搬为完整最优搜索。有限预测对照中更多补充专家、不同 Top-k 与部分任务仍会退步，人工频率支持也可能遗漏瞬变和非线性交互；这不是语言 MoE 的通用配方。应共同保存采样率、频率标签、重采样规则、专家与 router 的训练版本和下游窗口，分验预测质量、坐标保持与全部费用：独立专家预训、第二阶段适配、频谱与候选尺度计算、长 horizon 递归和回归检查均付费，较少参数不等墙钟同比减少。支持漂移、谱归一不可靠或净质量费用不合时，保留原时间坐标、普通线性或 naive 预测、原 dense/shared expert 路径，不由冻结专家或解释性激活批准无损迁移。
<!-- source-family:SF-2025-ARXIV-2509-15105 -->

Router信号也可以在选定expert之后继续参与计算，而非只决定Top-k和combine weight。一条受限分支使用未归一的token–expert logit，学习有界κ来调节SiLU的尖锐度，使同一expert对不同token采用更平滑或更选择性的gate；κ从1开始并正则约束，避免把router的任意尺度变成失控激活。logit是当前参数化的affinity，不是已校准的正确率或难度真值；有限三seedMoE对照只有均值改善趋势且含反退，新增逐元素算子也降低训练/推理吞吐。是否值得采用须同时验质量、routing尺度与真实执行费；跨模型或预算不合时保留固定SwiGLU与原Top-k，不由很少新增参数签发免费收益。 [必要机制与反侧](https://arxiv.org/html/2606.00761v1#S3) <!-- source-family:SF-2026-ARXIV-2606-00761 -->

### 先改变通信坐标，再扩大稀疏容量

标准 MoE 在 `d_model` 维 token state 上 routing、dispatch 和 expert compute。增加 experts 可以扩大总容量，但每个 assignment 搬运的 payload 仍与 hidden width 绑定；当 All-to-All bytes 或低延迟下的 expert weight load 成为瓶颈时，仅继续增加 experts/top-k 会放大系统压力。

要省单次派发的字节，可以在派发前把表示投影到较窄的 latent coordinate，专家在窄表示上计算，合并后再投回主干。这里要分清**用什么打分**与**实际发送什么**。下图按载荷的路径画；负责产生路由名单的 gate 仍可读取全宽输入：

```text
full-width token state
-> down projection to latent coordinate
-> route and dispatch latent state
-> latent expert compute
-> up projection to full-width residual path
```

沿用 8 个 token 的算例，若每次派发的宽度减半、指派从 16 次增到 32 次，逻辑载荷变成 `32×(d_model/2)×b`，恰好与原来相同。这笔节省可以用来多选专家，也可以在调用数不变时减少载荷，不能同时算足两份收益。[Nemotron 3 Super 报告 §2.1.1](https://arxiv.org/html/2604.12374v1)讲的是前一种取舍，并明确保留全宽 gate 和共享专家。窄表示还可能减少每个被路由专家的权重读取，但会增加上下投影、信息瓶颈、布局选择和初始化难度；需要高保真表示的层不一定适合压缩。

Dense MLP 在模型较小和 portability 优先时仍合理；标准 full-width MoE 在互联充足、机制简单和质量可预测性更重要时继续成立。Latent-coordinate MoE 只有在 projection cost、信息损失与 placement 复杂度能被 communication/weight-read 收益覆盖时才有意义。模型报告中的整体能力与 Serving headline 不能证明这一个组件的独立贡献。

### 从完整独立 Experts 到组内与跨层参数共享

另一条降低 small-batch weight traffic 的分支不缩小 token coordinate，而是改变 experts 的参数独立性。标准 MoE 为每个 expert 保留完整 MLP，提供最大的专门化自由，却会在一次请求命中多个 experts 时搬运大量相似权重；department-style 组织让一组 experts 共享 trunk，仅保留较小 private delta，并用两级 router 先选组再选私有分支：

```text
token state
→ route to shared department trunk
→ route to small private expert delta
→ combine into residual path
```

共享提高 weight reuse、缩小工作集，却用表示耦合、两级 routing 与潜在 expert interference 换取内存收益。需要强独立专业化、共享部分形成负迁移或大 batch 已能摊薄独立 weight load 时，标准 experts 仍更合理。`arXiv:2608.14385v1` 只在作者的 7B pretraining 与 DeepSeek-V3 microbenchmark、A40/H100 配置上支持这一 operating point，不证明跨节点吞吐、训练稳定性或语义专业化普遍改善。

<!-- source-family:SF-2026-ARXIV-2608-14385 -->

跨层也可以共享 expert parameters，同时保留每层独立的 attention 与 router。这样减少的是 resident expert weights 和对应 optimizer state，不是逐 token active compute；每层 router 仍拥有自己的 token dispatch，不能因为底层参数相同就合并路由统计。共享版本必须作为单一 expert artifact 更新，而 layer-local routing receipt 继续分别保存。

这种 tying 用近似成倍的 expert-memory 缩减换取层特化能力和更新独立性，多个层对同一权重的梯度还会形成新的耦合。目标模型确有跨层冗余、memory 是主瓶颈且 kernel 能复用布局时，这是一条可选分支；质量回归、并行布局不利或层间功能差异明显时，应回退独立 experts。作者模型与训练规模只证明该 operating point 可行，不支持所有 MoE 都存在相同冗余。

<!-- semantic-body-binding:SF-2026-ARXIV-2606.16825 -->

共享是否值得，还不能只看单次expert调用的平均预测误差。池化多种调用环境能降低估计方差，却增加它们目标不同的偏差；后续计算又会按方向放大、抵消并重复使用这些相关误差。[一条固定线性传播的严格反例](https://arxiv.org/html/2611.17879v1#S5.SS1)中，完全共享把局部平均误差从1降到5/6，最终误差却从6升到9；它说明局部风险的标量排序不足以批准组合，并不说共享必然有害，部分共享在同例中仍可更好。实际比较应同时保留逐调用环境、共享参数身份、自由运行终态与独立评价人口；teacher-forced单步更好但终态差异未被统计分辨，也不能叫终态等效或已经反转。更细的误差/路由记录、多seed及完整任务验证都有成本；方向、调用分布或最终质量不支持时，保独立experts、较窄共享或重新校准，而不由低局部loss、准确expert标签和更少参数签发全任务收益或语义操作归属。<!-- source-family:SF-2026-ARXIV-2611-17879 -->

另一种跨层绑定可以反过来只共享router权重，让各层expert继续独立；每层仍用当前hidden重新计算选择，而不是把前层expert-ID当后层执行计划。[受限语音对照](https://arxiv.org/html/2507.05724v1)把路由函数的训练耦合与expert容量分开，Pre-LN或表示相似只是动机，不证明各层拥有相同功能坐标。共享W也不取消逐层dispatch、负载统计或通信，多个层对它的梯度会共同改变所有读口；须保存共享参数与各层输入/选择身份，分验层特化、稳定性和任务质量。伪标语音、小模型和局部超参对照不授LLM通用合作收益，完整训练与回归仍付费；层间负迁移、分布或执行预算不合时，保独立router与原expert组织，不由少一组路由参数批准无损、自动均衡或端到端省算。<!-- source-family:SF-2025-ARXIV-2507-05724 -->

若共享还包括同组递归执行的Attention与FFN，可只在group末给共享FFN的两份投影各加expert低秩增量，再按当前token的Top-k权重混合各完整FFN输出，以少量差异参数补共享函数的条件容量。[ModernALBERT的受限分支](https://arxiv.org/html/2512.12880v1#S3)由此区分独立参数数、实际循环次数与每token执行的expert数；它不是只平均几份线性delta后过一次activation，非线性前后的混合通常不交换。若部署更重视固定路径，可将expert deltas按均匀或routing统计合成静态adapter，但这会丢掉token条件，并形成须重新验收的制品，不是原函数的代数恒等；若分别平均低秩因子，还须另验交叉项，不能由delta平均公式批准。应绑定共享group/执行深度、两投影/缩放、router与截断归一、合并权重及统计人口；先按sample平均再按batch平均，也不等每token同权。有限encoder对照同时依赖初始化、teacher蒸馏和任务router训练，不能唯一归因于MoL；静态合并在所列四项均有回退，merged对另一backbone的延迟表又不能给同模型merge净收益。共享仍支付全部递归与选中FFN、router/dispatch、teacher/训练、统计/合并及新旧任务质量和执行回归费用；条件支持、非线性保持或净预算不合时，保原动态专家、较少受训expert/共享层或独立stack，不以较小checkpoint、单静态adapter和平均分批准无损容量、免费循环或LLM服务加速。<!-- source-family:SF-2025-ARXIV-2512-12880 -->

合并执行算子时，也未必应把它曾服务的输入条件平均成一个条件：可先用历史activation摘要提出功能相近的低秩expert合并，将结果压回既定rank，却给合并槽保留各来源的检索key，再把这些匹配分数聚成该槽的路由权重。[一条持续适配分支](https://arxiv.org/html/2611.18417v1#S4)由此把固定generic算子池、增长的条件集合与未合并的private分量分开；private共享投影可先混小core再执行，但不使所有metadata、core数量或历史误差保持常数。Activation对角二阶摘要只近似功能损失，低秩截断与下一次对既有近似再压缩仍可能累积失真；冻结旧key也不保归一化后的旧行为不变，多key比均值key的有限retention对照须与独立新旧任务质量一起验收。应共同绑定来源key集合、摘要人口、合并/投影版本和router；保存摘要、全部新专家训练、搜索/分解与服务回归都付费。匹配、历史质量或总预算失配时，保未合并专家、较窄共享及显式任务选择，不由小parameter总数、tSNE分群或近零平均BWT批准通用无遗忘和净加速。<!-- source-family:SF-2026-ARXIV-2611-18417 -->

稀疏执行也不必意味着只有被选 expert 的参数参与构造。一个替代分支把每层多个基底的参数以 token-independent 有符号系数组成有限 block codebook，再让 token 只选少数合成 blocks 执行；参数参与、实际 nonlinear block 执行与派生权重 materialization 是三项不同预算。预合成只对固定权重和合成配置有效，不能把 `f(sum W)` 当作 `sum f(W)`，也不保证每个基底在每次请求都有非零或可解释贡献；full participation 因而不是 dense 全执行的同义词。

合成移出请求路径不等于合成成本消失：缓存 blocks 增加 memory，训练更新或量化/布局改变后须重新合成并验收，较小 expert pool 下甚至可能缓存更多派生权重。受限 parameter-matched 训练同时改变模块与 routing，不能将全部质量收益归于参与方式；图像任务的 cache 实测也不替 LLM 的 runtime、通信或 SLO。权重 identity、量化数值或 memory 预算不成立时，保留普通 Top-k expert、按需 materialization 或原 dense 路径，不由一个 active-parameter 数字授权整图提速。 [必要机制与反证](https://arxiv.org/html/2609.21346v1)。<!-- source-family:SF-2026-ARXIV-2609-21346 -->

参数复用还需要区分**共享什么**与**什么时候重新路由**。把同一层一次并行选八个 experts 改为分两轮各选四个时，可以继续使用同一个 expert 池，但让第二轮 router 读取第一轮聚合后写回的 residual。第一轮选择只能看层输入；第二轮现在可以根据第一轮产生的状态重新决定该找哪个 expert。它不是在并行 top-k 的结果上重新排个序，也不同于跨层共享权重。<!-- source-family:SF-2025-ARXIV-2506-18945 -->

[Chain-of-Experts 的受限对照](https://arxiv.org/html/2506.18945v1#S5.SS1)固定每 token 的 routed-expert 调用次数，稀疏设置的验证 loss 有改善，较密的设置收益减弱，部分下游指标并未改善。相同调用次数不代表相同执行成本：下一轮须等待上一轮合并，增加 router/dispatch 次数，专家批也可能更碎；论文没有验证生产 expert parallel 的通信收益。需要延迟可控、并行宽度充分或兼容已有 checkpoint 时，一次并行 top-k 仍是合理基线。

### 稀疏单位也可以从 FFN 提升为状态更新 Block

<!-- semantic-body-binding:SF-2026-ARXIV-2605-09516:start -->
条件计算也可以把稀疏单位从 FFN expert 提升为 thin layer block。传统 token-to-expert MoE 保留完整层深，router 只决定每个 token 进入哪些 FFN；这在需要稳定全局读、kernel 主要围绕 expert GEMM 优化时仍最容易执行。若约束变成“层级状态更新本身也应按输入选择”，block router 可以提出少量 thin blocks，同时保留 shared softmax attention 负责全局读取，让 routed recurrent/Delta-style block 承担稀疏状态更新。Router 只拥有 block proposal，residual path 和训练目标仍决定这些更新如何组合。

这条分支扩大了条件容量的粒度，却引入低秩宽度上限、dispatch 碎片、专用 kernel 缺口和训练不稳定；纯 routed attention 还可能丢失全局覆盖。现有证据限作者的模型、数据、实现和 evaluator，不能外推到任意规模、硬件或 SLO。全局访问不可牺牲、路由难以校准或执行栈只能高效支持完整 block 时，dense block 或传统 expert FFN 仍是正确回退。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-09516:end -->

### 一次模块路由也可以同时选择参数与可见上下文

稀疏单位从FFN扩展到Attention时，必须区分“选哪些参数”和“读哪些历史”。另一条嵌套分支把若干层组成block，token在block入口选择少量columns并保持这些选择；每个column有独立Attention参数，只在也选中该column的因果token子序列中互读，再在column内部选择自己的FFN experts。第一层路由因而同时改变参数支持和attention map，第二层才决定局部expert容量；它不同于只选head却仍读全context，也不是在全局Attention之外简单并列一个MoE。固定block内归属减少反复路由，但跨column未共享的历史在该分支不可见，executor仍须保留原位置/因果顺序和重组身份。

[受限预训练实例](https://arxiv.org/pdf/2610.31818v1)把活跃column数随深度逐步增加，最后block激活全部columns，并用共享expert与跨block/residual混合保留交接。这是对全局覆盖压力的设计选择，不证明被早期省去的读可以无损恢复，更不意味着越深越密是唯一最优；受测另一种中部较密schedule也接近。只增加Attention参数路由或只细化FFN，在关键消融中没有稳定解释完整收益，因此应把column上下文与其内部experts的耦合、head/width/depth调整和残差配方一起作为架构artifact，而不把一个稀疏开关当独立加速因子。

作者100M–1B active规模的结果支持局部held-out loss与含Attention算术的预算取舍；等loss计算倍率来自拟合曲线，不是实测墙钟，若只计linear FLOPs，计算排序还会改变。域适应冻结router参数也不固定assignments，因为输入表示仍更新；更少遗忘只是有限单seed对照，不能由嵌套结构授持续学习保证。更多column权重、索引/打包、负载不均、跨列交接和原kernel费用均计费，省Attention FLOPs不批准Serving吞吐或SLO。全局访问、长尾质量或执行效率不合时，保留full Attention+普通MoE、已验固定稀疏图或较少嵌套层，不把层次结构当语义分工已被发现。<!-- source-family:SF-2026-ARXIV-2610-31818 -->

参数路由也可以保留全token可见性，却扩展每个token提供的表征：共享query与output投影，让源token的router选择成对K/V experts，保原位置，把所有token的多份K/V放入同一个softmax，并以log routing weight作为各份key的偏置。这条[受限视频编辑分支](https://arxiv.org/html/2611.03043v1)选择的是哪种参数化表征，不是跳过哪些历史；每token选k份时，每个query仍读取kT份，active参数相近不意味着Attention算术、常驻权重或时延相同。只有所选copies实际相同、归一权重和为一且数值clamp不活动时才回到相应dense公式，不能由公式等价假定预训练初始化已经无损。它与前述按column隔离可见token是替代设计，不是后者的普遍升级；所报质量只来自偏向该方法的结果依赖选例，不能批准一般编辑收益，router活跃也不证明语义分工。额外KV、dispatch、归一与训练均计费；全局覆盖必要但质量或执行费用不合时，保留dense Attention+MLP-MoE、较少表征副本及独立同预算回归，不由稀疏名称签发净加速。<!-- source-family:SF-2026-ARXIV-2611-03043 -->

路由频率以外，输入表示的多个因素还可能落到同一个共享路由组合上；均衡 token 数并不隔离这种 composition collision。一条受限替代分支把 post-attention 表示切成若干 head slices，各用 private router/bank 将切片映射到完整维输出，再求和，使路由组合与总/激活容量成为可分别比较的对象。切片和线性 probe 不认证真实语义因素，也不保证仍对应原 attention head 的功能；不采用原文遗漏被更新 composition 负贡献的一般遗忘下界。[必要机制与匹配预算对照](https://arxiv.org/html/2602.12587v1)支持有限持续学习中的这一容量组织，但任务与 head 数有反退，不能称消除遗忘。它增加 router、训练、聚合与 dispatch/通信成本；组合诊断不稳、质量或执行预算回归时，仍保留共享 router、原 expert pool 与独立 retention 验收，不由更丰富组合自签 specialization。<!-- source-family:SF-2026-ARXIV-2602-12587 -->

切片路由也可共享同一个router与expert pool，而不为每个head配置private bank；此时不同位置的相同切片会获得相同选择，增加slice数并不提供独立样本或自然负载均衡。[一条受限候选分支](https://arxiv.org/pdf/2510.04286v1)还把gate先乘到expert输入，对非线性FFN这不等普通的输出加权，切片宽度、聚合回原表示的shape必须另行闭合。硬Top-k指派count的CV²可作为负载统计，但对router参数几乎处处常数；若要作为可训练均衡目标，需明确soft surrogate或其它梯度路径，不能由较平的计数图反推已有有效梯度。本文不采用未闭的聚合、全drop保护或解释性坐标配方，也不由路由次数推算唯一active比例/净加速。共享router、更多小GEMM、打包/通信、专家训练及独立质量回归均付费；shape、梯度资格、质量或真实费用不合时，保whole-token路由、已验private切片或dense/shared路径，不让subvector粒度自行取得语义专门化与性能许可。<!-- source-family:SF-2025-ARXIV-2510-04286 -->

### Expert 粒度缩到向量后，Router 与执行顺序都必须重写

传统 MoE 把一个完整 MLP 作为 expert，router 的候选数有限，选中后的 token batch 也容易交给 grouped GEMM；
它在显存和通信可接受时保持了清晰的模块边界。把 expert 继续细化到 vector-level atomic unit 可以扩大组合容量，
却让平坦路由的候选空间、随机 weight lookup 和小算子数量同时失控。此时不能只减小 expert 而沿用旧执行路径：
router 可以把大索引分解为 Cartesian-product coordinates，executor 则从 token-centric gather 改为
expert-centric scheduling，把共享同一 atomic expert 的 token 聚集后执行规则矩阵运算。

```text
token state
→ factorized atomic-expert coordinates
→ selected atomic expert set
→ expert-centric regrouping
→ dense batched execution
→ combine into shared residual path
```

[一种坐标分解](https://arxiv.org/html/2602.05711v1#S2.SS2)把专家编号排成网格，用行、列两项对数概率之和给格子打分。以 16 个候选为例，`4×4` 网格只需投影出 8 个分数，却不再能独立设定 16 个格子的偏好：若第一列优于第二列，每一行都如此。分块搜索可以不存整张表，仍要比较格子并合并局部候选。省掉的是平坦投影的部分开销，不是所有搜索，也不是访问被选权重的成本。

模型层拥有 factorization、shared dense branch 与 combine semantics；runtime 只拥有 permutation、batch formation 和
kernel plan，不能为了 GEMM 方便改写已选择的 atomic experts。更细粒度换来更大组合空间，也新增 coordinate
collision、router calibration、irregular regroup、metadata 与 shared-branch 归因问题。候选规模小、batch 太小、
通信昂贵或 kernel 不支持稳定 regroup 时，粗粒度 expert 仍更合理。exact-v1 只在作者的模型、七个 benchmark 与
实现上支持机制可行性，不证明 atomic granularity 普遍优于 coarse/fine-grained MoE。

<!-- source-family:SF-2026-ARXIV-2602-05711 -->

细化专家也不一定保留expert内部的elementwise非线性：一条[受限linear-neuron分支](https://arxiv.org/html/2606.07414v1)用factorized product-top-k选择少量rank-one线性映射，每个channel在固定gate下形成rank至多为`k`的线性组合，多个channel再相加；这是条件线性，input-dependent gate仍使整层非线性，不是将全部Transformer化为固定线性模型。共享query projection与更小router可降低候选管理的算术复杂度，但全部专家权重仍需存储，dense attention也未改变。所测语言模型isoflop对照及加入expert非线性的反退支持该替代设计，不保证现有GPU墙钟更快；TinyStories上的小模型解释性干预也不认证大模型整网透明。Router、稀疏访存、训练和质量回归仍计费，成熟kernel、负载或质量不适配时，原dense、粗粒度MLP专家和既有atomic执行路径继续合理。<!-- source-family:SF-2026-ARXIV-2606-07414 -->

不扩大全局router时，也可保留原expert选择，再在每个被选expert内部计算完整GLU gate，按gate绝对值取部分neurons，只读取对应up行与down列，并在训练中另做局部负载均衡。[MoNE的受限分支](https://arxiv.org/html/2510.05781v1#S3)把选择层次留在hostexpert内，没有免除完整gate、原expert dispatch或全部权重驻留；gate小也不证明乘上up响应/down列后的贡献小，更不等神经元永久无用。原伪码的输出累加与正文公式、选择比例分母未统一时，不补完整执行recipe或准确半费。扩大expert数、均衡loss与局部稀疏共同改变配置，等名义activatedparams不等同FLOPs/通信/质量预算，实测吞吐近持平也非加速。全部gate/topK/gather、kernel与更多dispatch、预训练/均衡及独立质量回归均付费；选择、负载或实际净费失配时，保粗粒度expert、dense计算与已验执行路径，不由高activation或更细单位批准无损和通用硬件提速。

<!-- source-family:SF-2025-ARXIV-2510-05781 -->

### 不经过平坦 Expert Router 的树形条件计算

平坦 Top-K 易于把 token 分组成 expert batch，但候选集合扩大后，routing 和聚集本身也会成为成本。一条替代分支把 FFN 的计算单元组织成多棵二叉树：每个 token 只走一条 root-to-leaf 路径，节点的线性响应同时决定下一分支并贡献输出，而非先由独立 router 选出完整 MLP experts。硬选择使用停止梯度，只有被访问节点参与该路径的计算。这保留输入相关的条件容量，却把平行 expert 选择换成顺序 traversal；更少激活不意味着现有 GPU 上必然更快。

树形组织也没有自动消除负载偏斜。若节点响应先经 GELU 再累加，正负响应的梯度不对称可能使部分路径逐渐失去利用率；把非线性移到稀疏累加之后可以改变这种偏置，却未必改善最终任务质量。另一种选择是利用稳定低访问路径做结构剪枝，让一部分动态稀疏固化为静态稀疏。这里要分别验证路径利用、剪枝后的质量和实际执行成本，不能把“更均匀”或“更稀疏”直接等同于更好模型。

这种机制需要重新训练或有受控条件的适配，并引入深度串行依赖、硬路由梯度限制及专用执行支持。作者的受测 GPT/OPT 模型说明它可形成条件计算分支，但同 token 预算的部分从零训练结果仍弱于 dense baseline，利用预训练 Attention 的微调结果不能冒充完全相同的从零训练对照。其效率讨论明确保留理论/模拟与非即用部署边界，因此不据 layer-level headline 推出端到端 Serving 收益。Dense MLP 或常规 MoE 在成熟 kernel、质量可预测性和简单部署更重要时仍成立。

<!-- source-family:SF-2026-ARXIV-2604-08565 -->

### Conditional Compute 之前也可以先压缩 Sequence

标准 MoE 在 token sequence 上逐 token routing，保留最直接的语义与位置边界；长上下文下，attention state
和 expert dispatch 都随 token 数增长。一条实验性分支先由 encoder 把相邻 tokens 聚成可变 concept/chunk，
在压缩序列上执行 MoE，再由 decoder 展开：

```text
tokens → learned boundaries → concepts → MoE compute → dechunk / decode
```

这不是“MoE 自动获得更长上下文”。Compression ratio 同时改变可见状态长度、每个 concept 的 active
compute 和重建难度；边界漂移会把不同语义错误合并，过强压缩尤其损伤需要细粒度步骤的 reasoning。
Token-level MoE 在精确 alignment、短序列或边界不稳定时仍合理；concept route 只有在压缩收益能覆盖
encoder/decoder、重建误差与专用 kernel 成本时成立。论文的 matched-compute 与 Hopper 结果只证明所列
模型和长度上的分支可行性，不构成通用最优比例。

### Expert Pool 可以扩展，但 Expansion 也属于 Checkpoint Identity

一次性训练最终规模的 expert pool 要在开始前冻结容量，并为尚未证明有用的专家支付训练和通信成本。渐进扩展让模型从较小 pool 开始，在后续阶段复制或初始化新 expert、继续训练并调整 token budget；它把“模型容量”从静态超参数变为训练过程中的可迁移状态。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13247 -->

扩容越早，新增专家得到的训练机会越多，按大池子付费的步数也越多。[一组从 16 增至 32 个专家的对照](https://arxiv.org/html/2605.13247v1)中，推迟扩容节约了墙钟时间，却提高了最终损失。主实验给新专家和新路由权重做高斯初始化，把路由偏置清零，并在扩容点重置优化器状态、短暂预热学习率。因此 checkpoint 不能只记录权重，还要记录扩容阶段、专家映射、路由版本及优化器和学习率如何接续。**恢复扩容后的某一步**不应再次执行扩容点的重置。扩展也可能复制对称性、扰动路由或让新专家长期欠训练；受限实验规模小于前沿大模型，拟合也未覆盖所有优化器超参数。路由不能重新平衡或阶段迁移不稳定时，可以回退固定池，或延长当前阶段再扩容。

扩展时还要回答“复制谁”，而不是只决定增加多少专家。保留已有 expert 的 warm start，可以减少从零形成能力的阶段；按梯度或 saliency 的有限 utility 代理选择复制对象，试图把新增容量放在当前训练分布较有用的位置。但代理大不等于新 expert 必然学到互补能力：复制同时带来对称性和 router 重新分配，后续 CPT 不足时收益仍可能消失。固定 top-k 只约束单 token 选择数量，不使新增 weight、optimizer state、驻留和通信成本自动为零。

因此扩容收益要按完整训练路线记账：先前训练是否为沉没成本、复制/扩展操作、继续训练预算、最终质量与下游回归分别报告，不能将“只算扩展后的省时”和“从头训练的总预算”放在同一个比例里。[受限 MoE 对照](https://arxiv.org/html/2604.19835v1)支持 utility-copy 这一选择分支，凸 OCO 里的共享最优解/提升假设却不是非凸网络的收敛保证；目标分布改变、复制偏置或 CPT 预算不足时，延长当前阶段、均匀扩展或固定最终 pool 仍是合理替代。<!-- source-family:SF-2026-ARXIV-2604-19835 -->

固定 expert 总数也不要求每次领域适配都沿用同一组初始化。可先按目标域校准选出较有用的成员，将释放的 slot 用幸存者的 FFN 与 router row 复制补齐，再对 parent 与新成员独立加扰动，最后在目标域重新 SFT；[受限 prune–regrow 分支](https://arxiv.org/html/2607.11444v1#S3)保的是 expert 数、形状与 active top-k，不是原函数或全部旧域知识。低 saliency 只表示在该校准人口上的贡献代理，未激活更不等所有情境无用；复制后改变竞争集合、对两侧与 router 加噪，也会立即改变路由和输出，不能当作严格等价的扩容。校准支持、选中 slot、父子谱系、扰动尺度/存储分组与新 checkpoint 应共同版本化，旧域和稀有功能仍需独立回归。有限同预算 SFT 对照显示这种重分配可改善部分领域，却未证明统一剪切比例、噪声规则或全部任务不退；校准、重组、全部训练/搜索及实际 dispatch/负载回归均计费，相同参数与理论 active MAC 不认证相同墙钟。校准、旧能力或净预算不合时，保原 pool、直接 SFT、较窄重组或独立领域版本，不由恢复原 slot 数批准函数保持、通用容量利用率提高和无损部署。

<!-- source-family:SF-2026-ARXIV-2607-11444 -->

增长的对象也可以是既有expert内部的适配起点，而不是再加一个expert网络。单一meta-initialization适合多个domain共享适配方向时；异质segment相互牵动时，一条受限分支让各expert分别维护多份初始化，按当前segment的训练loss选择一份做内层适配，再由validation更新，并在训练期以带正则的可学习步长信号提出扩张、从已分配segment中选择参数距离较远的适配结果加入集合。这里的meta-domain划分可因expert不同，不是全局真实领域标签；步长大与参数距离远也只是有条件的增长heuristic，不保证无负迁移。[CICADA的有限证据](https://arxiv.org/html/2505.00415v1)还把适配选择与输出组合分开：其他初始化仍可提供features供attention融合，故选一份更新不等Top1执行或免费稀疏；测试只对固定集合/步长适配新segment，在线streaming增长仍是future。应保存初始化池、segment划分、选择loss、validation、增长时刻及测试适配状态，并另验时间可见性与异常污染；整段适配、test最大F1阈值和PA结果不认证因果在线早报，工业任务亦有基线更优。全部候选评分、内外层更新、增长state、全features融合和校准均付费，增长容量消融不是等总参数因果；支持或费用不合适时保留固定初始化池、独立expert与受控重训，不从该非Transformer组合推token级MoE的吞吐或安全保证。<!-- source-family:SF-2025-ARXIV-2505-00415 -->

### Expert 数量改变后，超参数也需要架构身份

Dense FFN 或固定 expert 配置中，直接复用一组已经调好的 learning rate、初始化尺度和 width scaling，在架构不变时成本最低，也容易比较实验。当 Dense FFN 被拆成更多、更窄或更宽的 experts 后，总参数、单 token active parameters、router 分配和每个 expert 实际接收的样本量不再同步变化；此时把旧超参数原样搬过去，会把“条件计算机制是否有效”与“参数化是否失配”混在同一次训练里。

可以先把迁移拆成两步。设每个专家的中间宽度为 `h`。先拿一个宽度为 `k×h` 的 Dense FFN，与拆成 `k` 份但每份都执行的模型比较。原来各通道贡献相加，现在若给每份乘 `1/k` 再相加，输出就缩小为原来的 `1/k`。这解释了为什么等激活宽度还要校准初始化和路由尺度。再把池子扩大到 `E` 份、仍只激活 `k` 份，理想均衡下每个专家每步只看到 `N×k/E` 个 token，训练步数相同也不等于接受了同样多的样本。

[一种 AdamW 迁移方法](https://arxiv.org/html/2605.23893v1)就从激活宽度、归一化路由的尺度和每专家的样本量分步建立迁移规则。上面的均权切片只说明尺度问题，不是其一般更新公式。把这些变换和架构一起记录，可以减少逐配置搜索；仍须按规模、数据和优化器校准，否则容易把训练不稳、专家饥饿误判为架构差异。路由依然决定 token 去哪，执行器依然只执行已发布的路径。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23893:start -->
当架构变化很小、训练预算足以独立调参，或目标 optimizer/数据分布离校准域很远时，逐配置 tuning 仍是可信 fallback；统一 scaling rule 是可迁移的起点，不是免调参保证。`arXiv:2605.23893v1` 的 §3 与 §5 支持在作者披露的 Dense FFN/MoE 配置间构造并评估这类超参数迁移，§6 不证明任意 expert topology、模型规模、数据或 optimizer 都保持最优。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23893:end -->

迁移学习率要先问放大的是哪一轴。当只增模型宽度、保持路由输出维数和 top-k 不变时，[一组 MoE 的最大更新参数化](https://arxiv.org/html/2508.09752v1#S3.SS3)在所用梯度尺度假设下，让专家矩阵沿 hidden weights 的缩放规则走，router 则沿 output weights 的规则走。该区分不意味着简单参数化一定失败：只按 FFN 缩放专家的 simple P 对照也能近似跨宽度迁移，两类参数化的最优学习率均略漂；μP MoE 在宽度 128 有两次发散，不足以签出普适稳定性排序。改变专家数或把专家做得更细同时改变 router 形状，越过推导的固定条件；所测增专家数仍可沿用近似学习率，改粒度则不行。把两条实证分开，保留邻近规模的小范围调参、目标架构和固定数据预算的回归，不从局部尺度分析继承任意稀疏配置的最优率、收敛或执行收益。
<!-- source-family:SF-2025-ARXIV-2508-09752 -->

这里还需要把 `activation ratio` 与 expert count 分开。总参数相同、active parameters 相近，并不保证每个 expert
接收相同频率或拥有相同梯度噪声；稀疏度变化会同时移动最优 learning rate 与 batch size，不能只用 total/activated
parameter count 解释。训练 recipe 因而应把 activation ratio、routing rule、data/token budget、optimizer 与 schedule
共同绑定到 architecture identity，在固定 active compute 的对照中重新校准，而不是把 dense 或较密 MoE 的超参数直接外推。

「算力相同」也要区分训练读了多少 token、其中多少来自不同的训练数据。当对照锁定总非词表参数与总训练 FLOPs 时，更稀疏的路径每 token 计算量较低，若用不同数据填满相同算力，就会额外得到更多新样本。若还要控制数据资源，可以让两边使用同一大小的语料，按需重复遍历以匹配计算；[一组受限 MoE 对照](https://arxiv.org/html/2506.12119v1#S6)就在约 3B/7B 的模型上分别试了新增样本与严格重复同一语料两种方案。在测得的稀疏区间，后者仍可改善部分预训练指标，但更密或更稀的配置、重复数据后的知识任务或 SFT 分项都可能反退。实验的计算分母基于作者的 FLOPs 口径，不包含部署代价；等非词表参数、估算算力和原始语料也不等于等墙钟、等通信或等下游质量。要选择 Dense 还是 MoE，须同时说明新数据与重复曝光、总参数与每 token 激活、路由调参及真实硬件费用；只匹配其中一个轴，不能将收益归给稀疏架构。<!-- source-family:SF-2025-ARXIV-2506-12119 -->

更细的 scaling law 可以减少全网格搜索，却仍是 empirical prior。`arXiv:2609.08690v1` 用 1,800 次 pretraining runs、
最高 6B non-embedding parameters 和 held-out 12B、1/64 active MoE 支持“activation ratio 是额外坐标”；其证据只来自
单一 hybrid linear-attention/MLA backbone、Muon、特定数据和 sigmoid auxiliary-loss-free routing，validation loss 也不等于
下游能力。架构、optimizer 或 routing 超出该校准域时，应回退邻近规模 sweep，而不是沿拟合幂律盲推。

<!-- source-family:SF-2026-ARXIV-2609-08690 -->

## 路由训练与状态：均衡、选择和贡献不能混成一个目标

改变容量组织后，下一问是 router 如何学会使用它。基础 auxiliary loss 只限制负载集中；计算是否值得、expert 是否获得有效训练以及输出贡献多少，需要不同证据。先分清训练信号，再讨论从 batch 内统计、历史状态或外部记忆产生路由的分支。

<a id="路由条件与打分几何"></a>

### 路由条件与打分几何：改变匹配依据

Linear projection 加 Top-k 是最短的基线：输入条件、匹配分数和执行集合都容易辨认。下面的分支分别引入监督条件、中间聚类或不同打分几何；它们改变 router 表达什么匹配关系，却都不能单独证明被选 expert 的任务贡献，也不免除后面的离散选择与负载验收。

路由输入还可以与被处理的内容显式分开，而不从当前token hidden中推断全部匹配：用冻结编码器给出的列/表名称、类型和记录年龄构造signature，让router只消费这份metadata，expert仍处理已经混入上下文的cell或row表示。[一条受限关系模型分支](https://arxiv.org/html/2611.18315v1#S3)因此可在新schema上重建输入buffer而沿用同一组参数，用相近名称提出共享expert选择；这不是专家已拥有真实语义部门，也不表示整个模型不读值。名称、年龄和任务标签可相关，router参数又受训练目标更新，所以不直接读取当前值不等于label独立、隐私或无捷径；取样时点与metadata构造仍须有合法的时间支持。相同预训协议下的hidden-router对照只给有限跨库证据，部分关系bias去除还更好，匿名列名也削弱迁移。编码器/名称版本、schema与年龄、router/expert、取样和目标适配应共同绑定，全部编码、预训、调参及真实任务/负载回归计费。名称失真、时间或质量支持未过时，保contentrouter、较窄固定schema与原dense/shared路径，不由相同路由、较少目标库预训或总均分批准通用迁移和净提速。<!-- source-family:SF-2026-ARXIV-2611-18315 -->

路由也可先得到明确的任务监督，而不只从最终loss与负载目标自行分化：用带skill标签的样本预训读取mean-token表示的组router，再在组选定的支持内按模态规则分配experts。[MoSE的受限VLM对照](https://arxiv.org/html/2507.07818v1#S3)给出了监督与容量分工，却不使手写skill成为天然语义部门，也不让group路由证明所有token独立最优。规则造标、router/expert训练、全部常驻参数和dispatch仍付费，更多skill数据也会退；局部驾驶问答采用不同数据拆分、GPT评价，不能当实车闭环或免费扩规模。标签、模态支持或净质量失配时，保普通TopK、较简单共享模型与分项回归，不由可命名router或多样权重批准控制安全和通用expert解耦。 <!-- source-family:SF-2025-ARXIV-2507-07818 -->

路由还可引入一个可训练的中间条件：先以原型相似度选择潜在cluster，再在所选cluster条件下生成expert权重，最终对两层概率加权的expert输出求和。[ClusIR的局部图像恢复分支](https://arxiv.org/html/2512.10948v1#S3)把退化条件与专家激活分责，并用该条件调制频域特征；这改变参数化和训练支持，不证明flat softmax天然只能单峰，也不证明层级本身必然稳定。所测增量还含频域模块，原型数量失配和单任务缺少可分退化会限制收益；两层选择、专家与调制都付费，不能迁成语言MoE通用配方。应分别验cluster支持、最终expert质量与dispatch成本；支持不合时保平坦Top-k、固定共享分支和原模型。

<!-- source-family:SF-2025-ARXIV-2512-10948 -->

平坦 Top-k 先打分再剪枝，执行集合清楚。另一条分支用可输出精确 0 或 1 的可微 gate 学各树的左右分支，在叶端按一次共同的置换映射专家。[COMET §§3、4.3](https://arxiv.org/pdf/2306.02824v1)要求各树各到一个硬叶，且共同的叶到专家置换也必须硬化，才能从 `k` 棵树推出至多 `k` 个不同专家。多树仍可选到同一个专家，因此不是恰好 `k`；软树可访问多叶，软置换即使接到稀疏输入也可能重新混稠，两个软阶段均不授激活基数保证。应分开记录两类硬化、置换探索预算、负载与实际跳过的运算；任务收益或名义叶数不能代替 dispatch 的测量。<!-- source-family:SF-2023-ARXIV-2306-02824 -->

Router行还可以显式依赖它要选择的expert权重，而不总作为独立参数学习：用关联expert矩阵的Gram作用更新路由方向，再把每行收回规定norm，继续执行原Top-k与加权输出。它加入的是router—expert参数耦合；固定矩阵的主奇异方向只是线性权重代理，不是非线性expert的完整语义、最佳token分配或训练中必然精确收敛的证明。norm/scale、expert版本与router artifact应共同验收，固定权重时可预折叠，权重变化后不能继续沿用旧结果。

[受限power-then-retract对照](https://arxiv.org/html/2606.12397v1)中，仅归一化不足同等质量收益，却能改变负载指标；更充分迭代反而降质并增费，个别任务也退步。每步expert矩阵向量、norm约束、校准与训练/负载回归都计费，局部预折叠不使动态制备免费，更不代capacity和dispatch验收。方向代理、数值稳定或净质量费用不合时，保留独立linear router、原均衡约束与dense/shared路径，不由主方向对齐或较低balance loss批准通用正确和SLO。
<!-- source-family:SF-2026-ARXIV-2606-12397 -->

固定 linear router 还允许一项更窄的输入诊断：把当前 hidden state 分成 router 权重列空间中的分量和其正交补，后一分量乘当前 router 矩阵为零，因此只沿该补空间改变输入，不改变这一层、这一接口的 raw logits。这个代数不认证“content”与“control”的唯一语义分区：两部分可统计相关，expert 输出仍读完整输入，后续层的 hidden state 与 router 又会改变。[有限路由表示分析](https://arxiv.org/html/2604.17837v1)中的线性 probe、路径聚类和自动语义解释应保留其 layer/token/Top-1 人口，不把可预测或少数高幅值坐标称作已干预证明的因果充分性，更不能由几何正交推出行为互不干扰。SVD、activation采集、probe和跨层回归付费；需要改变模型或执行选择时，仍回到原 Top-k/输出和独立任务、负载验收，而非用一层 nullspace 批准全路径语义。<!-- source-family:SF-2026-ARXIV-2604-17837 -->

产生 expert logits 也不一定需要新增 `W_r`：当 expert 数为 E 时，可以将当前 hidden state 最后 E 个坐标直接作为路由分数，继续执行原 Top-k 和权重聚合。省掉的是独立 projection 的参数，backbone 仍端到端更新这些坐标，因此无参数 router 不等于 routing 没有学习；content representation 同时承担选择信号，也使两种用途更紧地耦合。<!-- source-family:SF-2026-ARXIV-2604-00421 -->

这条有限替代在小型 GPT-2、8 experts/Top-2 和无 auxiliary loss 的训练对照中可以工作，但固定随机 projection 也有竞争力，WikiText perplexity 27.4 仍高于 learned router 的26.7。省下的约0.07M参数只占约520.81M模型很小一部分；较高的跨token路由entropy不是每batch负载、capacity admission 或通信均衡的保证，早期仍可能集中于少数 experts。训练预算、选择统计和完整 dispatch 成本需分别验收；hidden 坐标耦合、负载或质量回归时，保留独立 linear router、均衡约束与原容量限制，不由移除一层参数签发部署收益。<!-- source-family:SF-2026-ARXIV-2604-00421 -->

Linear router 保留输入在方向上的符号；另一条受限分支为每个 expert 学正交低秩基 `U_e`，用 `κ_e ||U_e^T x||²` 作为 softmax logit，让相反方向但相同投影能量得到同一 affinity。[子空间路由的原版本机制](https://arxiv.org/html/2602.17798v1#S3)改变的是如何度量 token 与 expert 的匹配，不证明这些子空间就是独立语义专家。基与 concentration 仍需训练；固定 logits 时增大共同尺度使熵下降，是所有 softmax 的性质，不是此路由独有的无 collapse 保证，论文的 balance 界也依赖 uniform mixture 与 affinity separation。原 Algorithm 1 求和全部 experts，软概率变尖不自动跳过计算；若要稀疏执行，Top-k/threshold、capacity 与 dispatch 仍须另验。令 `k_r` 为每个 expert 子空间的秩，按本章 `E` 个 experts、hidden width `d_model` 的记号，每 token 的投影路由为 `O(E * d_model * k_r)` 而非 linear 的 `O(E * d_model)`，还增加基约束与校准成本；已披露主要实验配置限350M/1.3B，不能把未对应的摘要规模或局部负载收益外推为所有 corpus 保证。符号信息有用、负载或质量回归、计算不合算时，linear router、auxiliary loss 与原 dense/shared 路径继续合理。<!-- source-family:SF-2026-ARXIV-2602-17798 -->

### 路由不确定性不等于任务置信度

确定性 router 适合需要固定执行语义与低额外成本的场景，但一次 logit 打分不能描述同一输入下路由决策的变化。一个受限替代分支保留原 linear logits，在其上学习输入条件化的残差均值与 Gaussian 协方差：mean-field 只预测逐 expert 方差，full-covariance 以 Cholesky 因子表示相关性，再用以原 logits 为中心的 Gaussian prior 约束这条新增路径。训练时采一组 logits，推理时采多组、分别 softmax 后平均，最后只做一次 Top-k 与 expert 执行；这不等于多次运行所有 experts，也不等于 softmax 平均 logits。另一种较窄的分支只学正温度并随机抽取 experts；温度自身不改变 fixed logits 的 Top-k 排序，随机选择、实际 gate 权重与代理梯度必须另说明，不能把概率更平直接叫稳定执行。两者都只建模局部路由变量，不是全模型权重后验，也不由 router mass、协方差或温度自签任务正确与通用 epistemic uncertainty。

这条分支用额外训练、协方差构造和采样换路由校准，但校准误差下降与答案准确率不下降是不同验收：有限 MCQA 对照中，两者可以一升一退，近域 shift 的检测也不必优于原 gate entropy。Gaussian-logit 推理可把 expert 执行保留为一次，却仍增加 inference network、逐样本 softmax/聚合与 full-covariance 的平方级 expert-count 成本；并行采样时的参数计数和单 forward FLOPs 不等峰值显存、全生成延迟或通信费用。[必要机制、评价与反侧](https://arxiv.org/html/2603.09453v1)只支持已披露模型、任务、敏感层选择和微调协议的受限分支；temperature 的熵正则代理及省略的离散 gating 不能当作已核一致实现。发布时应共同验收任务质量、校准、路由负载与完整费用；不改善、分布漂移或预算不允许时，原 linear/固定 Top-k、子空间匹配与独立质量检查仍保留，而不是由一个 uncertainty 分数覆盖容量和 dispatch 约束。<!-- source-family:SF-2026-ARXIV-2603-09453 -->

不确定性也可以放在既有 expert 的局部权重，而不只随机化 router logits：在已训练第二线性层附近用低秩、分块曲率近似构造 Laplace 后验，再近似传播到预测协方差。[一条受限事后分支](https://arxiv.org/html/2511.08968v1#S3)不新增 adapter，却增加曲率制备、低秩状态和预测求值；router、其他层及共激活 experts 的相关仍可能被省略，因此这不是完整 Bayesian 模型或真实知识置信度。局部校准/NLL改善可以伴准确率反退，选择题评价不能替开放生成安全签字；先验、线性化、选层与全部费用须共同验收，披露不齐处不补统一可复现配方。近似、校准或预算失配时，保普通专家权重、原router与独立质量/校准检查，不由较低ECE批准所有不确定性已被建模。
<!-- source-family:SF-2025-ARXIV-2511-08968 -->

### 任务信用与负载代理沿不同梯度路径进入

固定 Top-k 集合内部，任务 loss 可以经 expert 输出和非恒定的组合权重反传；它不能直接对离散排名变化求普通导数。负载项、选择估计器与训练期 exposure 各自补充不同反馈，所以“router 参数在变化”“每个 expert 有训练机会”和“选择更有助于任务”必须分别检查。

沿用前面的 Top-2。把专家 1、2 的输出暂时固定为 `u₁=[1,0]` 和 `u₂=[0,2]`，在入选集合内做 softmax。只增加第一个入选者的 logit，`g₁` 的导数是 `g₁(1−g₁)`，`g₂` 的导数恰好相反。因此输出对这个 logit 的导数是 `0.75×0.25×(u₁−u₂)=[0.1875,−0.375]`。把它与从后层传回的损失梯度做内积，才知道应该把权重往哪边推。若两个专家输出相同，这条信号就是零；但两位专家仍各自收到按 `0.75` 和 `0.25` 缩放的上游梯度。反之，未被执行的专家可以在均衡项中占有概率，却没有从该 token 获得这次任务的参数梯度。

给 router 增加任务信号，不一定要多执行几个 expert。[一种受限分支](https://arxiv.org/html/2504.12463v1#S3.SS2)只执行已选专家，用它们实际处理的 token 更新各自的输出滑动均值，再让未选专家的默认向量也以其路由权重进入前向合成。因此损失能经这些权重给 router 反馈，却没有为该 token 执行其余专家或产生它们的真实参数梯度；这不是纯反传替换，也不是离散排名变得可微。均值来自被选样本且会随训练滞后，不能把代理当本次真实输出或无偏的稠密梯度。作者在有限语言预训练中比较过只改反传，完整前向分支较好；更稀疏的设置受益更晚，单卡吞吐也不是零成本。扩大训练曝光、使用负载代理和直接用稀疏任务反馈仍是不同备选；默认状态、稀疏度、真实 dispatch 及总训练费要一起验，不能由 router 获得更多信号授予专家学得更好或部署更快。<!-- source-family:SF-2025-ARXIV-2504-12463 -->

均衡目标还可能在概率层面看似改善，却没有修复离散选择：极稀Top-1中，低层各expert的平均概率趋近均匀，不代表argmax得到的实际token count也均匀。[Sigma-MoE-Tiny的受限对照](https://arxiv.org/html/2512.16248v1#S2)先让部分浅层在训练前段激活更多experts，末段再回到目标Top-1，把稀疏度变成训练时钟，而不是仅加大balance系数。临时较密路径会改变每expert接收的样本、梯度和计算，不能按最终active参数回算整个训练费，也不证明所有层/架构都适用；末段回稀后部分任务仍弱于保持较密路径。应共同版本化层级k、转段位置、真实count与概率统计、数据/optimizer和checkpoint，并另验回稀后的质量及负载。全部较密预训、转段/恢复与dispatch通信计费；负载或保留质量不合时保原较密路由、较保守schedule与实际capacity检查，不由较小balance loss或最终Top-1批准无collapse、净serving加速与SLO。<!-- source-family:SF-2025-ARXIV-2512-16248 -->

任务loss是否能训练router，还取决于combine怎样归一，而不只取决于用了softmax。若先选唯一expert，再只在选中集合内把权重归一，固定选择区域内就有p_j/p_j=1，任务loss不能经这条权重路径给router logits梯度；Top-1排名切换也不是普通可微路径。[受限语音MoE的打印接口](https://arxiv.org/html/2606.14639v1#S3.SS2)因此须与其“梯度仍能回传”说明分开，不能由辅助balance项会更新router，补认其已获得任务选择信用。保留未归一选中概率、引入明确选择估计器或使用多expert组合，分别是不同训练合同，须重新验质量、负载与费用，不能擅自当作原实现。按utterance聚合的gate还与逐token路由有不同支持；局部更多experts/更大k反退及缺少清楚来源专化，只限定受测配置。Pool/归一、选择梯度、aux权重和实际激活人口需一同保存，全部专家驻留、训练与dispatch计费；反馈或质量不稳时保原已验router/dense路径和独立回归，不从低EER、均衡激活或更多参数签发语义专家与普遍加速。
<!-- source-family:SF-2026-ARXIV-2606-14639 -->

路由权重都归一到和为一，也不表示它们具有同一参数对称。Softmax对所有logits加相同常数不变；先逐项sigmoid再除以总和则一般会变：两门在logits为`(ln3,0)`时权重为`(.6,.4)`，共同平移对第一权重的导数为`−.06`，expert输出不同时，混合输出就随之变化。因此不能把softmax的共同平移对称和Euclidean梯度流中的相应router和守恒，原封不动交给normalized-sigmoid门。[一项架构守恒分析](https://arxiv.org/html/2606.17816v1#S4.SS3)在该推广处存在这个具体反例，其他FFN/attention子结论不因此自动被否定。训练不变量还须绑定确切门定义、参数化、loss与优化器；连续梯度流结论不直接批准有限步SGD、Adam或weight decay。代数/梯度检查与独立训练回归均付费；定义或证明未闭时保原已验门和逐配置行为/负载检查，不从unit-sum、规范自由度或有限曲线批准完整训练守恒。<!-- source-family:SF-2026-ARXIV-2606-17816 -->

均衡也可以直接约束一批 token 到 experts 的运输分配，而不只在任务 loss 上再加代理：在给定行列边际的稠密 transport map 上求路由分数，再按每个 token 的 Top-k 截断并重新归一化，让同一 map 同时决定支持集与混合权重。一条[受限选择式分支](https://arxiv.org/html/2511.08972v1#S4)只在部分训练步使用这种分配，其余训练步和部署回到普通 softmax 路由，以降低每步求解成本；这份实现还断开 Sinkhorn 分支的 gate 梯度，不等于最优传输天然不可微。稠密 map 满足列和约束，不保证截断后的真实派发仍严格均衡；训练与部署的路由切换也必须重新验收，而非由均衡分数批准 capacity 或任务保持。

该分支的有限小语言/视觉模型对照支持质量与训练费用的局部取舍，不能外推大规模 LLM 通信或端到端推理加速。概率、正则和噪声有敏感性，低正则还会出现数值失败；路由求解、完整专家执行、训练和回归均计费。独立 expert 噪声也不让“某 expert 胜过所有对手”的比较事件独立，因为它们共享该 expert 的噪声：三位同分时每位胜率应为三分之一，不能用两项二分之一相乘得到四分之一；不采用这类乘积公式给出的均衡保证。质量、数值或净预算失配时，保留普通 softmax/Top-k、原辅助约束与实际负载验收，不由非零选择机会签发均衡或部署收益。
<!-- source-family:SF-2025-ARXIV-2511-08972 -->

相同平均负载仍能来自完全不同的逐token概率形状，因此还可在训练中约束每个expert收到的概率分布，而不改变Top-k执行规则：收集一批token的router概率，逐expert排序，将经验CDF与指定Beta边际CDF比较，以浓度参数控制概率更集中还是更分散。[DPSL的受限upcycling对照](https://arxiv.org/html/2510.01185v1#S2.SS2)提供这条正则分支；按模态或任务指定不同先验只是软训练偏好，不是已识别独立知识部门。逐边际匹配不认证完整joint分布、专家语义或每批实际均衡，相关token也不等独立样本；统计人口、排序/tie规则、先验、loss权重及启停阶段须共同绑定。其VLM对照仅在upcycle warmup施加，分项质量、失配先验和部分层负载仍会反退，不能由平均分或概率更分散签发collapse已消失。排序/CDF与梯度、先验搜索、全部warmup/后续训练和任务回归都付费，原Top-k的capacity/dispatch约束照旧；先验、质量或净费用不合时，保留原均衡目标、已验upcycling/固定路由或dense模型，不让分布形状代替真实贡献与执行验收。<!-- source-family:SF-2025-ARXIV-2510-01185 -->

路由本身也可以由输入分布模型提出，而不只在任务router上增加均衡正则：先把token hidden压到低维表示，再以mixture density的component membership选择expert，让专家继续消费任务目标。[一条受限视觉语言分支](https://arxiv.org/html/2510.16448v1#S4)对密度建模路径使用stop-gradient，并按低权重component触发随机再激活；这把“当前输入如何分群”与“被选expert如何降低任务loss”拆成两个控制目标。Component不是预先认证的语义部门，分布拟合也不能自动拥有质量或dispatch权威；实际实现仍须明确task loss是否经过combine权重回到gate，不能由一个detach名称认定所有梯度都隔离。

这种分责减少任务梯度与分布覆盖目标的直接耦合，却增加encoder、mixture状态、刷新及再激活的版本责任。每rank各自估计的component不自动一致，domain shift、近空component和重新激活会改变路由人口，capacity与真实通信成本仍需单独验收。更多component可以更均衡而损任务质量，再激活也并非所有任务都更好；低维小模型/有限VLM结果不授分布式LLM的自然均衡或吞吐保证。密度估计、全部expert训练、状态维护、dispatch及质量回归都付费，分群、梯度接口或净收益不稳定时，保留原learned router、明确balance目标与固定Top-k，不从密度更好或负载更平均签发专家语义和模型正确性。

<!-- source-family:SF-2025-ARXIV-2510-16448 -->

固定k也不必在训练时总选同一组最高logits：可以把独立Bernoulli选择条件化为恰含k个expert的subset分布，前向采样k-hot集合，反向以该条件分布的精确边际作为STE代理，同时保留combine权重的梯度。精确边际不等非线性任务loss的真实无偏梯度，基数相同也不使训练采样与部署MAP成为同分布。[ProbMoE的受限对照](https://arxiv.org/html/2606.01509v1#S4)支持将选择与估计器联合比较，仍有任务弱于普通路由；扩为range-k后，较少activeexperts也可损数学质量。DP、采样、router/expert更新与实际dispatch均计费，range另须满足runtime容量与负载合同；代理、质量或净费用不合时，保固定Top-k/原训练信号，不从路由更多样或expert数更少批准语义与吞吐。<!-- source-family:SF-2026-ARXIV-2606-01509 -->

Router与expert也不是两份独立学习的几何：在固定当前选择、未跨Top-k边界的反传中，两者的输入侧梯度都包含当前hidden方向，但系数不同，实际optimizer并不保证它们同向或语义一致。一条[受限constructive分支](https://arxiv.org/html/2605.12476v1#S6)不训练router权重，改为对已分配token的hidden均值维护centroid EMA，以cosine加负载bias选expert；去掉trainable参数没有去掉路由状态。它在单配置中降低MaxVio，却损失perplexity，辅助loss对照还同时改变z-loss，不能归为全部均衡梯度必然破坏specialization。Centroid、bias、归一/空集合保护、刷新和全部训练均需独立验收计费；输入几何、质量或负载失配时，保留原learnedrouter、已核balance与固定Top-k，不由较低负载proxy批准吞吐或专家语义。<!-- source-family:SF-2026-ARXIV-2605-12476 -->

联合训练还可以在明确teacher的受限模型中分析谁先学会什么：单层权重方向归一的sigmoid router配同样作方向归一的Hermite非线性experts，在Gaussian输入、正交teacher方向、特定随机初始化与足够高维/过参下，用population MSE的gradient flow跟踪成对alignment。近初始化时，expert的alignment增长先放大，router再受对应expert特征牵引；这给出一种顺序恢复解释，而不是router先分好固定语义部门、所有expert再独立拟合。

[受限理论的恢复与剪枝分工](https://arxiv.org/html/2510.07205v1#S5)还要求已学对方向接近teacher、未用方向干扰小，才逐次比较删某expert后的populationloss；它不是凭低调用频率就证明冗余。剪后微调的局部线性收敛另依邻域和sigmoid条件，不能替有限样本SGD、深层Top-k/softmax MoE或任意训练全程担保，原文具体时间窗口径也未闭合采用。初始化/假设检查、试删loss估计、全部训练与独立任务/负载回归均付费；条件或质量不合时保留原experts、成熟balance/固定路由与经验证剪枝，不把toy的顺序恢复解释成通用specialization、精确可部署删选或净加速保证。<!-- source-family:SF-2025-ARXIV-2510-07205 -->

Expert 数量均衡也不保证低频类别有足够的可学容量。可给每个已知类别指定 preferred expert subset，在训练时仅向该subset的 Top-K selection scores 加偏置，选中后仍用未加偏置的 router scores 计算贡献；类别的 preferred expert share 因而可以高于其 data token share，而每token激活的 K 不变。这是允许跨类别共享的软先验，不是硬分区、固定资源配额或新增专家。[COAX 的有限对照](https://arxiv.org/html/2610.13370v1#S3)支持这条容量分配分支，却显示强偏置训练后直接拔除会产生严重 train–inference mismatch，退火仍可损伤主类别，保留偏置推理又有负载与吞吐代价；细分每个少数类别也未必比 dominant-vs-rest 更好。类别标签、subset、bias/退火、数据配比和原load balancing共同版本化，制备、训练与全部质量/执行费用计价；无偏置推理或主/尾类回归未通过时，保留原router、global均衡、数据重采样或经核的类别条件路径，不由preferred share认证专家语义独立或生产收益。<!-- source-family:SF-2026-ARXIV-2610-13370 -->

均衡约束还应声明它作用于哪一份输入人口，而不默认所有模态共享同一正则目标。一条受限视觉语言分支在同一MoE路由中保留language token的balance项，对vision token撤去该项，再用每个视觉token的专家概率方差相对批内均值提出额外调用资格：受选成员从普通Top-2扩到全部四个experts，其余成员仍走原预算。这是正则支持与执行fanout两份控制，不是增加训练样本；概率方差高也不证明真实罕见语义、前景或专属expert。[有限模态路由对照](https://arxiv.org/html/2507.01351v1)仍有任务、幻觉评价与单项推理时间反退，额外计算和正则尺度变化也未被完全隔离。模态mask、统计人口、阈值及expert数须共同保存，批内动态调用、负载倾斜、容量/overflow与通信均计费，不能让去掉balance loss取消实际dispatch约束。代理失配、尾部质量或净预算不合时，保留原均衡与固定Top-k、较窄模态适配和独立分项回归，不从路由更尖锐批准专家语义或普遍加速。
<!-- source-family:SF-2025-ARXIV-2507-01351 -->

固定 Top-k 在训练与部署使用同一预算，执行人口容易预测；但 cutoff 附近的专家只在跨过排名边界时获得任务梯度。训练时可以随机采样以部署 k 为中心的局部 Top-k 预算，使边界 rank 的 exposure 由硬阶跃变成采样分布的 survival probability；推理仍回到固定 k。这不是 Top-k 的可微放松，也不是部署随机增加计算，而是让 router 与 experts 在邻域预算下共同适应。<!-- source-family:SF-2026-ARXIV-2610-11575 -->

[受限 MoE 对照](https://arxiv.org/html/2610.11575v1)保持 expected active-expert count，却不保证 dispatcher、padding、通信或实际壁时相同；受测 SFT 每步仍增加约1%–5%。Router-swap 也未恢复全部收益，说明不能唯一归因新 router；中层选择只是诊断，不是已搜到全局最佳层集。预算过宽或负载更敏感时，固定 k 联合训练仍更简单。Exposure 与后面的负载/价值信号分别验收，不让“更常被选”成为 expert 有用性的证明。

如果部署要改变同时激活的expert数，训练只见过固定Top-k组合，新增容量就可能来自很少共同优化的路径；参数更多不等这些输出已经学会协作。一条[受限弹性训练分支](https://arxiv.org/html/2509.21892v1)先由router提出较大的top候选池，再随机抽固定小子集实际执行，训练期池宽也可变化；它扩展的是固定执行预算下的组合支持，不同于随机改变每步Top-k数，也不是推理时多路线答案平均。子集内部重新归一的输出并非理想大集合输出的无偏估计，pair有正抽中概率也不保证有限训练充分覆盖所有高阶组合。另加router分布控制可比较小预算下的排序取舍，但更尖锐不认证语义或稳定，未闭的raw-logit KL打印配方不直接执行。训练后须按每个获准k分别测任务质量、负载及完整生成费用，不能以共现矩阵更近或总体均值随k提高签每题单调；原对照在低预算及若干任务仍退步。全部expert资产、组合采样、router训练/调参、dispatch、驻留与回归都计费，单个LoRA配置未见额外训练时间不免全部生命周期成本；组合、质量或净费用不合时，保留固定k联合训练、较窄候选池和已验证预算，不在部署侧凭空调用更多容量。

<!-- source-family:SF-2025-ARXIV-2509-21892 -->

### 局部一致性约束必须声明参照来自哪里

若希望训练出的路由在邻近任务条件下少抖动，还可只扰动送给gate的task-level embedding，而不改原实例特征或监督标签：让原条件与受扰条件产生的expert混合表示接近，再另按各训练域loss调整域权重。[RoME的受限分支](https://arxiv.org/html/2511.02331v1#S3)用两套softmax gate分别混合全部encoder experts与decoder heads；这里是dense mixture，不能从MoE名称推算Top-k跳算。随机局部扰动只约束被采到的路由条件，训练域simplex内的最坏权重也只覆盖已有域的凸组合；两者都不证明真实新域落在支持内、专家获得唯一语义，或随机扰动等同inner-max对抗者。其MILP消费者仍须按原约束调用solver，预测边际与缩小搜索域不自动保证联合可行或保留全局最优。Task embedding、扰动/半径和训练域人口须与gate、expert/head及消费者共同绑定，未闭的半径/权重更新不补成完整配方；标签求解、全部dense分支、额外扰动与域重权训练、选参和真实solver回归均计费。新域支持、可行性、质量或净费用失配时，保普通gate/原训练混合与不缩域的已验solver，不由表示更平滑或较好有限gap批准普遍OOD鲁棒与净加速。

<!-- semantic-body-binding:SF-2025-ARXIV-2511-07419:start -->
邻近条件的路由参照还可来自训练中已答对的样本，而不只来自同一embedding的随机扰动：先按标签筛成功集合，在固定task表示中找近邻，再以相似权重约束跨层routing向量接近，同时保留任务CE。一条[受限路由适配分支](https://arxiv.org/html/2511.07419v1#S4)只更新选定router、冻结experts，部署不必逐请求重查邻域；成功样本仍可能沿错误过程答对，相似任务也不保证应使用相同experts。参照若共同更新或刷新，其梯度与时钟须显式声明，不能把双侧训练当固定teacher；低平方差可由常数路由满足，须独立验任务、原能力与实际负载。Embedding、成功标签/集合、邻域/空集、层与token聚合及detach状态应共同绑定，未闭处不补完整recipe。筛样本、全量embedding/搜索、超参/层搜索与router训练和完整forward/回归均付费，冻结expert与相近FLOPs不保证延迟、通信或旧函数不变。邻域支持、质量或净费用失配时，保普通适配、原router/Top-k与独立任务验收，不由流形图、oracle诊断或平均分批准真几何、全局最优和普遍OOD保证。<!-- source-family:SF-2025-ARXIV-2511-07419 -->
<!-- semantic-body-binding:SF-2025-ARXIV-2511-07419:end -->

### 负载代理与计算价值 Teacher 分开验收

计算价值 teacher 与负载稳定 auxiliary 还要分开验有效性。在 conditional-depth 的 full/cheap 当层分叉上，用未来层全部执行 full 的 loss 差作稳定标签，衡量的是该未来策略下的局部价值；部署 gate 若只允许部分未来层 full，标签并不自动代表其真实预算下的价值。quality teacher 应绑定分叉状态、未来执行策略与实际 gate，而 load/util/rank proxy 仍只管理稳定性，不因它可优化便取得任务收益真值。<!-- source-family:SF-2026-ARXIV-2604-17228 -->

生成标签需要额外分支执行，按部署策略重估也可能增加噪声和训练成本。原文小 frozen backbone 的消融中删除某些辅助项能改善部分配置，但没有 on-policy oracle 或充分权重扫描，不能把 future-policy mismatch 定为唯一原因，低预算两 seed 还有反向结果；披露的 V100 窄壁时也不是完整服务收益。固定预算 proxy 在负载稳定优先时仍合理，价值标签失准则应降低其权重、重做匹配策略的校准或回退无 teacher 的已验收路由，而不是称所有 auxiliary 均有害。<!-- source-family:SF-2026-ARXIV-2604-17228 -->

训练期的 assignment 信号还可以来自外部 dense 模型的 feature 空间，而不只由当前被选 expert 的任务梯度产生。一条受限分支冻结 dense feature backbone，在其中间特征上另训练受负载与熵约束的辅助 router，再把辅助 router 的分布作为 stop-gradient 目标，以 KL 约束 student router。冻结的是 feature 提供者，不是辅助 router；这为稀疏任务反馈提供较平滑的选择目标，却不使均衡 proxy 成为每个 token 应由哪个 expert 处理的语义真值，也不同于从已有激活路径虚拟移除 expert 所得的任务贡献先验。<!-- source-family:SF-2026-ARXIV-2604-21330 -->

指导时长、teacher 所读层位和额外资产必须一起验收。所测视觉模型中，早期指导、末层特征与只模仿路由出现不同甚至反向结果；外部 router 在线参与的 upper bound 不是 student 的部署收益。dense teacher、特征计算和辅助 loss 增加训练成本，原文的 epoch 时间与不含 teacher 的参数计数也不能证明零开销或任意 LLM 路由稳定。任务反馈充分或指导失配时，应保留原 Top-k 联合训练、缩短指导时程或回退已验收的负载约束，并分别测任务质量与真实执行负载。<!-- source-family:SF-2026-ARXIV-2604-21330 -->

路由信号也可以来自当前token刚形成的attention history，而不只来自hidden-state投影或外部teacher。一个受限分支把最近attention权重的时间窗口和频域视图变为辅助expert logits，以学习gate与原router logits混合；gate表示可训练权重，不是可靠性已经校准的概率。即使attention与expert参数被冻结，只更新router也会改变expert输出，进而改变后层hidden state与attention行为；“参数未更新”因此不等于“该计算路径的行为没有被干预”。

这条耦合既可能帮助局部推理，也可能损伤检索：在受测模型中，全部层接入与仅深层接入出现不同任务取舍，不能把layer depth当成普遍功能分界，attention sink与收益相关也未证明其必要因果作用。额外视图、gate和权重materialization增加成本，所测实现的active层不能直接沿用FlashAttention；较短错误回答不证明端到端SLO改善。任务回归、窗口失配或内核成本超界时，应保留原hidden-state router、减少接入层位，并以matched任务切片与实际执行开销决定是否启用。 [原文必要机制与反证](https://arxiv.org/html/2609.20974v1)。<!-- source-family:SF-2026-ARXIV-2609-20974 -->

路由还可以保留原始输入与当前层表示两种条件，而不要求早期线索只能经逐层hidden state传递：让两份router在相同expert身份上分别归一化，再由当前层表示产生两路非负、和为一的权重，混合两份expert概率。[一条受限声学分支](https://arxiv.org/html/2509.13093v1#S2)采用这种逐帧接口；它不同于先混logits再softmax，也不因称作global就取得整句历史或真实speaker身份。概率混合保留归一质量，却不自动执行Top-k；该对照的三个低秩分支全部参与加权，不能套用稀疏dispatch的省算承诺。额外router、融合gate、所有expert分支和训练都付费，直接相加两份分布又会改变总幅度，不能把这种对照的差额唯一归自适应权重。低重叠语音和单人切片仍有反退，attention图也不证明已隔离说话者因果。输入线索冗余、质量或净费用不合适时，保留当前hidden-state router、较简单固定混合与原单路模型，分别验任务切片和真实执行成本，不由近似参数量或混合概率签发身份解耦、净加速或服务SLO。

<!-- source-family:SF-2025-ARXIV-2509-13093 -->

除了复用attention history，也可显式维护每sequence的衰减router state：先积累当前表示，再让预测头读取当前表示与这份历史，为原gate添加下一状态的修正；另一份batch级expert误差EMA只管理可靠度，不等于负载频率。这是用持久状态、额外预测和误差追踪换取时间线索的受限分支，不证明原Transformer的contextual hidden state没有历史。[受控transition对照](https://arxiv.org/html/2605.00604v1)支持历史积累与预测的协作，但固定切换位置给了饱和/位置cue；小型字符模型加入预测只使路由更稳定，并未进一步降低预测loss，统一可靠度时误差加权也没有额外收益。

因此显式router state需要定义初始化、sequence隔离和更新时序，并另验任务质量与真实执行代价，不能把toy里正确expert的软概率当作大型MoE设计的普遍反证。重复独立抽样的覆盖公式不等于确定性Top-k实际会选几个expert，未经实测不能推出激活数、预取或端到端加速；衰减过慢可能滞留旧域，过快又会丢历史。缺少可预测时间结构、真实context已足够或状态/质量费用不合算时，原hidden-state router与固定Top-k继续合理；候选集驻留和权重placement仍留给后面的runtime边界。<!-- source-family:SF-2026-ARXIV-2605-00604 -->

历史也可以记录专家之间的共选，而不只累积token表示或各expert误差：从当前Top-k计数构造row-normalized邻接，经EMA保存后与原gate混合，再次Top-k决定执行。[一条受限专家关系分支](https://arxiv.org/html/2510.16411v1)让过去选择影响未来支持集，但共同被选不证明语义合作或因果互补，反馈还可能固化原router偏差。按行归一不自动得到对称或doubly-stochastic矩阵，也不能据此继承一般谱收缩与扰动鲁棒结论。图和expert身份、计数人口、刷新/初始化、EMA与混合权重应跟checkpoint绑定，另验任务质量、负载与实际dispatch；图更新、第二次Top-k及全部回归均计费。统计漂移、质量或费用不合时，重置/冻结该反馈，回原gate、固定Top-k与显式capacity，不由更平滑的关系图签发专家真值、均衡或无开销部署。
<!-- source-family:SF-2025-ARXIV-2510-16411 -->

### Global Balance、局部负载与训练动态分别观测

负载均衡还必须区分两个时间尺度：optimizer step 的 global batch 均衡可避免 expert 长期闲置，但同一步里不同 rank 的 microbatch 即使互相抵消，仍可能在 All-to-All 和 grouped GEMM 上形成局部 straggler。用每个分片的 quantile 再取平均并不等于全局 quantile；若边际值以 BF16 表示，可按高、低字节两次汇总直方图，求得与数据分片无关的全局 order statistic，同时用有界的 local load-error gradient 修正 microbatch 路由。前者由全局路由偏置 controller 按 step 更新，后者只改变训练时 router score 的梯度；executor 不得把较低的负载 proxy 当作已测的通信吞吐。

精确 global 统计需要额外 collective，局部修正过强还会扰乱 attention logits；直接 shard-average、近似 histogram 或较简单的辅助损失在路由倾斜小、互联紧张及训练稳定性优先时仍是合理分支。作者只在一种 7.5B、256 experts、top-6 的模型和单 seed 训练上报告 global/local MaxVio 与下游结果，Local MaxVio 只是 dispatch 代理，未测真实 EP throughput，也未证明跨模型、精度或规模的普遍收益。<!-- source-family:SF-2026-ARXIV-2609-28053 -->

即使统计人口不变，负载反馈的更新律仍会改变controller动态。只按负载误差的正负给expert bias固定步长，接近平衡点时也不区分轻微和严重偏差；一个条件分支先以平均负载归一各expert误差，再用tanh软限幅，把更新去均值并经momentum EMA平滑后加到bias。bias只改变Top-k支持集，输出贡献仍使用未加bias的router scores，不能把均衡控制量当成语义权重。[SMEBU原版本机制](https://arxiv.org/html/2602.17004v1#S2.SS3)因此增加bias和momentum状态、限幅尺度与恢复时的身份管理；这是工程要求，不代表作者已经验证所有checkpoint/reset边界。归一只处理此统计口径下的量纲，不保证不同batch组成、optimizer或通信形状的动态相同。该技术报告把此更新与精度改为BF16、z-loss修复、额外auxiliary loss、dense层数及attention mask等六项共同改变，且明确未做消融，不能把loss稳定唯一归给更新律，也不能称aux-free消除了所有辅助项。更新过慢、反馈振荡或质量回归时，原sign controller、较简单的auxiliary约束与显式capacity继续合理；实际通信吞吐仍需另验，不由更平滑bias签发无振荡或省算保证。<!-- source-family:SF-2026-ARXIV-2602-17004 -->

均衡状态还可以作用在原型到 expert 的关联分布，而不只给最终 Top-k 加偏置：先由输入得到原型权重，再以共享的原型—expert 条件概率混合成 expert 分布；[PMR 的受限分支](https://arxiv.org/html/2611.19413v1#S3.SS4)用上一成功 optimizer step 的 dispatch share 更新去中心的拥塞价，影响后续关联与路由。这里价格不是语义权重，低负载变异也不证明专家分工正确或真实通信更快；原型、关联与训练共同变化，更不能从固定其中一项的收缩界推出学习全程或 Top-k 支持不变。历史原型状态须隔离序列、按原训练规则截断梯度并处理 padding，评价时冻结价格；分块并行的双遍计算只是近似消费状态，不因比 eager 快就与其精确同轨。全部原型/价格同步、状态驻留、双遍计算与训练、真实质量和 dispatch 回归均计费；统计、状态或净质量不合时，保原平坦 router、较简单辅助约束与显式 capacity，不由小参数增量或固定 probe 的低 CV 批准生产均衡和省算。<!-- source-family:SF-2026-ARXIV-2611-19413 -->

<!-- body-source:SF-2026-ARXIV-2606-22325 -->
还要分辨「坍塌」的是哪一个量。若训练早期少数专家持续包揽指派，先对照各阶段的请求数、接收数和实际拿到任务梯度的样本数；若各家接单一样多，却开始给出相近输出，单看负载曲线就看不出来。固定一批探测输入，跨训练阶段跟踪选择、共选专家的输出差异，再干预其中一条路径测任务损失，才能区分分流失衡与功能趋同。两者都没有证据时，继续用原均衡项和容量控制即可。

[关于路由集中的另一组研究](https://arxiv.org/html/2606.22325v1#S5)比较的是 token、图节点、时间和深度等轴上的聚合，改变 RWKV 的衰减会改变集中现象出现的深度。这里能借用的是把权重集中与表示降秩分开测的思路。它没有比较 MoE 的多种均衡正则，不能据此断定这些正则最终会进入同一退化状态。

反过来也不能由 dispatch 正常推出专家已学到有用功能。若浅层一组专家持续收到 token，先固定 checkpoint、输入和测量协议，只把这些层的 routed 输出置零，保留 shared expert、Attention 和残差：如果目标任务几乎不变，再去找功能贡献与学习信号的断点，不能单凭路由次数继续加强均衡。[一组早层 MoE 的受限对照](https://arxiv.org/html/2612.17604v1#S2)在受测的 60B、180B 预训练配方中，以前缀层消融在 MMLU／MMLU-Pro 上检出这种情况；60B 的更深层仍有贡献，因此不能由浅层结果批准全模型删专家。

这也给出了比直接改路由更有分辨率的干预。作者在训练初期用同一个语言模型头对首个 MoE block 的中间表示预测下一 token，之后撤去这条局部监督；仅从 Attention 分支接入的对照也能改善，辅助梯度并未直接流入 expert。这说明至少在受测配方里应同时检查上游表征与反传路径，而不是把所有弱专家都判为容量分派故障。辅助训练要付额外的 head 前反向成本，也不能从少数任务或拟合训练算力比推断线上加速。功能消融已有贡献或系统瓶颈确为 dispatch 时，原损失与负载控制仍可保留；缺少匹配对照时不把辅助损失设成默认。<!-- source-family:SF-2026-ARXIV-2612-17604 -->

### Routing Information 是选择性代理，不是生产阈值

两个专家各接一半 token，能看出路由器用了多少输入信息吗？设输入 `X` 只有两种、等概率出现，选中的专家编号为 `J`。若一类固定去一个专家，看到 `X` 就能确定 `J`；若独立抛硬币分配，看到 `X` 后仍有两种等可能结果。两种方式的长期负载相同，编号的熵都是 1 bit，互信息 `I(X;J)=H(J)−H(J|X)` 却分别是 1 和 0。把互信息降到零并不意味着少发一位编号，更不会自动少发一个激活向量。

[固定专家库的分析](https://arxiv.org/html/2605.05278v1)问的是：允许 `I(X;J)` 不超过指定预算时，所有合格分配规则中，期望任务损失最低能到哪里？收紧预算会缩小可选规则的集合，这个下界只能维持或上升，不说明某个训练出来的路由器已达到下界。还得把它与「用哪批训练样本选出了哪一个候选模型」的互信息分开，后者用于分析泛化差距。控制信息能压缩多少，要看编码和接收端已有的条件；真正的通信仍须按 token、容量、放置与集合通信测量。

该分解用可分析代理换取额外分布估计，并会在 expert bank 非有限、连续路由或分布漂移时失真。估计不稳定或系统不满足假设时，应回退现有 load、quality、capacity 和通信合同。`arXiv:2605.05278v1` 只在有限预训练 CNN expert bank、MNIST 与离散选择规则中验证，理论界也较松；它不证明分布式 LLM MoE 存在通用信息阈值。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05278 -->

### 从 Batch-relative Balance 到 Population Routing State

固定 top-`k` 的优点是每个 token 的 active compute 可预测，batch 内辅助损失也容易估计平均负载；但它把
“选择哪些 expert”和“必须选择几个 expert”绑定在一起。Expert Choice 反过来让每个 expert 从当前 batch
挑选 tokens，可以精确控制 batch load，却使同一个 token 的 route 依赖同批其他 tokens，因而不适合 causal
Decode、跨请求 batching 或 batch composition 持续变化的场景。

一种中间分支把 batch 内排序压缩成每个 expert 的历史 cutoff。训练 controller 估计各 expert score 的
population quantile，并用 EMA 等状态持续更新；单 token 到达时只需比较自己的 score 与 cutoff，route 不再
依赖未来或同批 token：

```text
token-choice + fixed top-k
-> batch-level expert choice
-> population-estimated per-expert cutoff
-> causal variable-fanout dispatch
```

它获得 causal routing 与长期期望负载，却把严格 batch balance 换成瞬时负载波动。Cutoff、warmup phase、
capacity/drop policy 和估计分布都成为 checkpoint-adjacent state；冷启动、domain shift 或 workers 使用不同
cutoff revision 时，可能出现 expert starvation、零路由 token、burst imbalance 或 OOM。训练期 capacity drop
与推理期 uncapped fanout 也仍是 training-serving gap。因而 fixed top-`k` 在 strict latency/capacity 优先时
继续成立，batch-level Expert Choice 在 offline 或完整 batch 可见时仍合理；population threshold 只有在
state versioning、drift detection、admission guard 与 rollback 同时存在时才是可执行方案。

### 从中心 Top-K 到 Expert 自激活，控制面并未消失

上面的 population cutoff 仍由一个外部 Router 为所有 experts 生成分数，只是把 batch 内排序改成可因果执行的阈值比较。若 Router 的小投影难以表达各 expert 自己的适用条件，还可以让每个 expert 从输入的低秩内部 gate 计算激活强度，加可学习的 expert-local bias，再与全局阈值比较；这使选择不必经过中心 Softmax/Top-K，且每个 token 的激活数可随内容变化。它改变的是**选择信号的所有权**，不是取消了路由、预算或执行计划：训练仍要用可微代理和辅助损失控制 token/expert 负载，全局阈值仍指定密度，executor 仍需处理动态 fanout、空路由、热 expert 与容量峰值。<!-- source-family:SF-2026-ARXIV-2604-00801 -->

自激活减少中心排序的同步路径，却增加各 expert gate 的计算、密度反馈和训练稳定性约束；阈值在推理期移动还可能让质量与计算量在不同任务上异向变化。固定 Top-K 保证每 token 工作量，在严格 HBM/尾延迟预算或旧 Router 已充分校准时仍更可预测；按总体分布维护的 cutoff 也比逐 expert 内生 gate 更容易审计。现有受限证据来自从头训练、OpenWebText、最大约 0.8B 参数和九项英语 benchmark；作者的 Expert Parallel 性能模型/小尺度测试不能证明 frontier MoE 或生产 serving 的端到端收益。<!-- source-family:SF-2026-ARXIV-2604-00801 -->

专家自己给分，也可以保留集中式 Top-K。[AoE](https://arxiv.org/html/2501.13074v1#S3.SS2) 让每个 token 先经过所有专家的低维投影，按投影范数选出 `k` 个专家，只有入选者复用已有投影并完成后段。固定的是后段的工作量：选前的薄投影仍是稠密计算，中间激活也占空间。论文所报最高约为传统 MoE 训练吞吐的 97%，且占用更多内存；这是作者在同层顺序执行专家的实现中所得，不能代替跨设备专家并行或线上推理对照。若选前工作及驻留成本超预算，原独立 Router 先选后算仍合理。<!-- source-family:SF-2025-ARXIV-2501-13074 -->

### 选择支持集与输出贡献权重分别控制

路由还要分开两个经常被 softmax 混在一起的控制量：**选择哪些分支**，以及**被选分支各自贡献多少**。归一化权重容易
微分，也适合真正需要竞争性 specialization 的 top-1/soft mixture；但在声明激活 `k` 个 adapter 或 expert 时，权重高度集中
可能造成“计算了 `k` 个、有效容量却接近 1”的假象。可用 effective support 之类的量检查这一差异，而不能只看 top-k 数量。

另一条分支让 router 只产生离散 subset，被选分支使用固定贡献系数；它把支持度固定为 `k`，却放弃 input-dependent
contribution magnitude，并把训练变成 policy-gradient 或其他离散优化问题。训练时 stochastic subset 与推理时 deterministic
top-k 还会产生 distribution gap。Router policy、adapter/expert 参数、selection rule 和 contribution rule 因而必须共同版本化。
ReMix 在单一模型家族和若干任务上的结果只证明这种分责可以避免其定义下的 routing collapse；它没有覆盖大规模 MoE、
adapter paging、batch locality 或多租户 serving。Softmax mixture 在 top-1、规模较小或需要平滑端到端优化时仍合理；离散选择
只有在额外训练方差与推理状态成本小于有效容量收益时才成立。

选中后的贡献还可由独立scale再调节，而不只沿router的softmax概率加权：将dense模块扩成shared与routed experts，再为被选输出学习额外的缩放。[AdaMoE的受限动作expert分支](https://arxiv.org/html/2510.14300v1#S2)以此减轻单一路由权重承担的容量压力，却不使router只负责离散选择；它仍参与最终权重与任务梯度，scale也可能令组合不再是凸平均。Router、Top-k、scale及shared路径应共同保存，平衡正则过强或过弱均可退步；额外容量、训练调参与实际执行均付费。有效支持、旧任务或完整预算失配时，保留普通softmax mixture、固定贡献或原dense expert，不由局部机器人成功率批准不坍塌、任意任务泛化与实时推理。

<!-- source-family:SF-2025-ARXIV-2510-14300 -->

不必改变选中名单，也能改变哪些分支共享一份权重预算。若共享 expert 是独立的常开路径，routed experts 可以在自己的集合内归一化，再另加共享输出；这样的两路分工清楚，也容易作对照。[Inkling 的 shared-expert sink](https://thinkingmachines.ai/news/introducing-inkling/#architecture)则让 top-k 仍只从 routed pool 选，但把入选分数与必执行的 shared experts 分数一同归一化。在其余分数不变的条件下，共享分数升高会压低 routed 路径的总权重，即使入选名单不变。这是组合语义在变，不是跳过了专家计算；训练与推理需对齐选择和归一化两个集合，不能只核 top-k IDs。是否值得用共同预算，仍要看共享能力、路由专门化和实际端到端代价，不能从权重变化得出吞吐或质量结论。

<!-- source-family:SF-2026-TML-INKLING-SHARED-EXPERT-SINK -->

训练时的探索也可利用这种分责。共享路径很强时，更换 routed expert 对最终表示的影响可能很小；增加可选组合，并不保证 router 获得可辨别的探索信号。一条[受限训练分支](https://arxiv.org/html/2610.22353v1)用原 logits 与反向 logits 所诱导概率的混合来确定性地选择 Top-K 支持集，再按原概率聚合被选输出，随训练调整混合程度及平衡项。低原概率 expert 仍实际执行，只是贡献可能较小，因此 effective support 下降不能登记为 dispatch、通信或 FLOPs 减少。这增加路由概率计算、退火与配方耦合；其共享/非共享实验的部分硬件和 batch 条件不同，归一化理论对象也不与实验设置完全相同，不能把质量差全归于共享路径或宣称探索保证。固定 Top-K 和原平衡配方仍是稳定基线，只有在匹配训练预算、真实执行和质量回归后才比较这一替代分支。<!-- source-family:SF-2026-ARXIV-2610-22353 -->

### Dispatch 与 Aggregation 是两种不同责任

前述固定贡献系数分支约束有效支持度；另一方向是保留已选 expert IDs，却为其输出另学组合权重。两者都分开选择与贡献，但并不采用相同的训练目标或容量约束。

先做一个不换专家的干预。Top-2 例子中，保持专家 1、2 及其输出不变，只把权重从 `(.75,.25)` 换成 `(.5,.5)`，结果便从 `[.75,.5]` 变为 `[.5,1]`。两次派发完全相同。若任务质量有差别，至少在这次干预里，不能把差别归给挑到了新专家。

[固定派发的对照](https://arxiv.org/html/2608.08853v1)进一步保留目标层原有的入选权重总和，冻结主干、专家和路由器，只用语言模型目标训练一个读取当前 token 与已算出专家输出的小头，调整集合内的相对权重。在 OLMoE 第 15 层，作者还与固定校准、把学到的权重跨位置打乱作比较，后两种都不及按当前 token 调节。但只用 WikiText 训练时，换到 C4 反而比原组合差；混合两域训练才改变这个结果。因而改进聚合既不能说明原派发最优，也不能保证跨域有效。

拆分增加一个 head 和校准状态，也可能在小模型上得不偿失；传统 router 在路由稳定、实现简单优先时仍合理。该结论来自有限模型，不应外推成所有 MoE 必须解耦，但系统监控和负载均衡不能把 aggregation weight 误当 dispatch identity。

<!-- source-family: arxiv:2608.08853v1; daily-trace: papers/2026/08/11/README.md; semantic-body-binding: expert-dispatch-vs-aggregation-ownership -->

专家选择与已选输出的混合还可以消费两份不同统计：先用当前输入特征查询各专家的历史prototype，决定执行哪些分支，再以已执行专家的中间表示相对输入的距离另算输出权重。[MoE-RAM的有限分支](https://arxiv.org/html/2512.06664v1#S3)使route与aggregate分责，但特征更接近不等任务更正确，历史prototype也不是真实场景知识或校准置信。距离需绑定共同维度/归一与统计人口；未选专家的状态来源/更新mask未齐，不补完整memory更新recipe。非负归一权的L1和可能恒定，不能仅凭稀疏正则名称声称它改变了选择；K和prototype数也须按质量/费用选，有限数据并非越多越好。全部预训与专家驻留、完整库检索、Top-k执行后的第二次打分、历史更新/调参与独立新域回归均付费。载荷、更新身份或净预算不合时，保普通单份gate、冻结可信prototype或原dense/shared路径，不由相似度、稀疏名称和语义分割均分批准正确选专家、实路安全与净加速。
<!-- source-family:SF-2025-ARXIV-2512-06664 -->

组合还可以改变被选输出之间的计算结构，而不继续增加 expert 数量或改 Top-K 规则：把各带权 expert 输出与按 K 均分的输入残差作为初始节点，在降维空间中以成对特征学习向量门与消息，逐深度聚合并残差更新，最后求和。这不是重新顺序执行 experts；新增的是输出间的非线性组合和顺序深度，实际模块固定每深度 K 节点且只连前一深度，也没有由小门值自动跳过计算。[有限参数匹配对照](https://arxiv.org/html/2606.01062v1#S4.SS3)区分了它与新增 shared expert、简单拼接 MLP，但理论 DP 构造要求给定图与足够深度，不认证语言训练学到了推理算法；expert/router 配置相同也不表示训练权重被冻结。成对消息、投影、训练与原 dispatch 都计费，近似相同 FLOPs 下增加迭代仍降低训练吞吐，部分下游任务也反退。组合深度、质量或净执行费不合时，原加权求和、较浅组合与原 dense/shared 路径继续合理，不把更多组合空间称为免费推理或规模外保证。<!-- source-family:SF-2026-ARXIV-2606-01062 -->

还有一种选择是不先为每个 token 挑专家，而是改变专家收到的输入单位。[Soft MoE 的视觉实验](https://arxiv.org/html/2308.00951v1#S2.SS1)给每个专家固定数量的槽位。同一张「token × 槽位」分数表先沿 token 维归一化，让每个槽读入该序列中多个 token 的加权表示；专家处理槽位后，再沿槽位维归一化，为每个原位置组合输出。如果三个视觉 token 共用两个槽，专家合计处理的是两个混合向量，并不是把两个原 token 留下、第三个丢掉。固定的是专家输入数，不是每个 token 只激活少数专家。

这个设计减少了离散接纳和满槽丢弃的问题，却要付 token 与槽位之间的两次混合，以及全部参与专家的参数驻留。槽位数若随序列长度成比例增长，分数表也会随长度平方增长。更重要的是，全序列槽位可能把未来 token 的信息带回较早位置，不能直接替换 causal decoder 里的逐 token Top-K。[原论文 §2.5](https://arxiv.org/html/2308.00951v1#S2.SS5)指出了因果性限制，[图 6](https://arxiv.org/html/2308.00951v1#S3.F6)只比较了固定槽数等条件下的视觉模型，不能说明在线 Decode 更快。当任务依赖逐 token 因果可见性或需要跳过未选专家时，原来的离散路由仍有明确用途。<!-- source-family:SF-2023-ARXIV-2308-00951 -->

### 从参数化 Router 到带检索记忆的 Router

这里冻结的是参数化决策函数，不是每个 token 的具体 expert IDs：输入 hidden state 改变，固定 router 仍可选择不同路径。外部记忆进一步改变这个决策函数的有效条件，因此其版本也必须成为模型执行身份的一部分。

训练得到的 parametric router 是最稳妥的起点：它没有外部索引，前向路径短，模型版本一旦冻结，
路由语义也随之冻结。在训练分布稳定、在线延迟严格或缺少可信参考样本时，这种设计仍然最合理。
它的边界是，遇到 distribution shift 时只能依靠参数中已经学到的决策面，不能直接复用“相似 token
曾经怎样路由更好”的局部经验。

一种受限的演进路径，是把 expert assignment 拆成参数化先验与检索修正。[kNN-MoE 的 exact-v1](https://arxiv.org/html/2601.02144v1)离线在有标签 reference 序列上优化 token-specific routing logits，但保存的 value 是经过 Top-K softmax 的稀疏 assignment，而不是 logits；hidden representation 作为 per-layer key。在线以近邻相似度加权这些 assignment，再与原 router 的 assignment 线性混合，直接用于 expert 输出加权。有限梯度步所得值不是全局最优，平均相似度也不是 assignment 正确的校准概率；原 router 仍是检索低可信、索引失效或查询失败时的 fallback。

```text
hidden state
-> parametric Top-K assignment
+ neighbor assignments from versioned per-layer memory
-> similarity-weighted assignment mixture
-> potentially larger support union and weighted expert outputs
```

混合 assignment 的非零支持集可能是原路由与多个近邻支持集的并集，不能继续假定每个 token 固定只执行 `k` 个 expert；若另行 re-Top-K，应将其视为需要独立验收的截断规则。先混合 logits、再 Top-K 也是可设计的另一实现，不是上述原文的在线机制。这项变化把 router 扩展成需要治理的运行时状态：收益是将逐 token 优化移出 critical path，代价包括 reference 标签和索引构建、检索延迟、额外显存以及支持集扩张后的 dispatch 成本。reference provenance、freshness、tenant isolation、delete/supersession 和 rollback 必须随模型版本保存；错误标签、reference drift 或 OOD query 仍可能注入错误路由。受限实验依赖可访问且与 test 相近的 reference set，不证明开放域或 expert-parallel 生产系统普遍更优。<!-- source-family:SF-2026-ARXIV-2601-02144 -->

因此这里的技术演进不是 `learned router -> retrieval router` 的替代关系，而是：

```text
frozen parametric router
-> optional retrieval correction with confidence
-> versioned memory and observable fallback
```

当检索修正真正进入生产时，模型层还必须把 memory revision 和 routing decision 交给第56章的调度与
观测契约；expert placement、All-to-All 和 fault recovery 仍不能由相似度检索单独解决。

### 外部记忆也可以承载容量，而不只修正路由

前一分支的检索结果只修正 expert 选择；如果读取对象本身是冻结表征，改变的就是容量载体而不只是 routing logits。这两种外部状态因此需要分开讨论。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20948:start -->
条件计算不一定要求在线激活可训练 expert。一条替代分支把另一个冻结模型的 hidden states 预先组织成
conditional n-gram memory，再由当前 token state 路由读取；它把一部分容量从参数与在线 expert compute 转成
离线 memory artifact 与检索。收益是复用冻结表征，代价是 memory 规模、构建版本、路由 miss、分布漂移和
读取带宽；它也不具备 MoE expert 的在线可训练性。memory freshness、覆盖或延迟不达标时，应回退本模型 dense
MLP / 常规 MoE，并把 grafting model、tokenizer、corpus 和索引版本纳入同一身份。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20948:end -->

参数专家也可以先按token id静态查表，再由当前上下文补一次选择：每个id关联少量可训练key/value专家，将当前序列近期出现的专家保存在候选cache，用hidden query与这些keys匹配、top-k加权读取values，同时保留当前id的lookup分支。这里cache的是参数专家，不是Attention生成的activation KV；候选支持来自当前序列，也不是对全词表做已实现的ANN检索。[MoLKV的受限小规模对照](https://arxiv.org/html/2512.09723v1#S3)以额外状态/查询换取相对静态lookup的验证loss改善，但前馈矩阵MAC不含全模型、top-k、搬运或并发，原文仍把latency/throughput列为后续工作。专家bank、tokenizer、近期窗口/候选身份、query/RoPE与混合规则须共同绑定，bank存储、窗口驻留/更新、匹配/排序、训练及完整质量回归均付费。上下文支持、内存或实测预算不合时，保静态lookup、dense MLP或常规MoE，不从少active参数或免重复装载批准端侧净速、低能耗和生产容量。<!-- source-family:SF-2025-ARXIV-2512-09723 -->

### Execution Phase 可以成为 Router State，但不能成为隐藏标签

token-level router 在每个位置独立选择 expert，适合语义局部且执行阶段不可观测的生成；跨多个环境步骤的 Agent 则可能需要让历史状态参与选择。[一条受限行为路由分支](https://arxiv.org/html/2602.17038v1)将观测、目标的 pooled 表示与近五步历史 LSTM 交给 router，每步硬选一个 LoRA expert，并以相邻 routing probabilities 的相似性代理惩罚切换。这里的 phase 是事后定义的连续同 expert 区间，不是 workflow/runtime 提供的 planning、tool-use 等显式标签；可命名的行为模式也不证明 expert 拥有真实语义能力。原式只有单个 pooled K/V，普通 cross-attention 的单项 softmax 不会建立多位置的目标选择；正温度也不改变 hard argmax 的选择，主要改变软概率与梯度代理。因此不能把名称中的 phase-aware、cross-attention 或退火直接当作因果解释，训练出来的分段更不能改写 runtime 的真实执行状态。

这条路线用历史编码、多个 adapter、straight-through 路由及 occupancy/切换正则换跨步的选择约束，却增加代理梯度偏差、切换滞后、router collapse 与专家闲置；过强一致性会阻止真正需要的变化。作者 ALFWorld/WebShop 的有限对照支持局部配置，四 expert 不证明普遍最优，增至六个反而退步；额外 adapter 容量与完整训练费用也未被独立隔离。45 次 intra-action token 变化与平均 8.4 次相邻环境步切换不共享统计单位，不能直接相减证明阶段稳定性。验收须同时保存 phase 定义、时间尺度、expert utilization、task return 与完整成本；没有可信历史状态、任务无需跨步保持或质量—费用不改善时，单 adapter、原 token-level router 或 trajectory-level 固定选择仍合理，而不是由可解释的命名取代实际测量。

<!-- SF-2026-ARXIV-2602-17038 -->

## 把固定 Capacity 扩展为有边界的计算预算

固定 top-k 与 capacity factor 为基础闭环提供可预测形状。只有当不同 token、层或执行步骤的计算价值不同，才需要重新分配预算；平均 active count、瞬时 capacity 和任务质量仍是三份不能互相替代的验收条件。

### 去噪步骤改变时，Expert Capacity 也可能需要改变

上述 token-choice 路由让每个 token 自选 experts，适合因果解码：未来 token 尚不可见，系统只能在已出现的状态上分配计算。Masked diffusion 则在每轮同时处理整段序列，允许反过来由每个 expert 在当前 batch 中选择固定数量的 token。Expert-choice 可把每个 expert 的负载变成显式容量，减少不均衡；但**负载固定不等于每个 token 都命中 routed expert**。低容量步骤可能留下未被 routed expert 选中的 token，需要 shared expert 或其他兜底路径，并把覆盖率与质量一起验收。

更深一层，去噪各轮的 mask ratio 不同，固定容量虽易规划，却假设每轮额外计算的边际收益相同。若低 mask-ratio 阶段已有较丰富上下文，增加该阶段 expert 容量可能比早期高遮蔽阶段更有用；可在平均 FLOPs 预算相同的前提下按步骤重分配容量，再共同测训练损失、输出质量、逐步覆盖率与实际吞吐。这是一条 workload-specific 的计算策略，不是“越晚越多”普适定律：低容量阶段的 token 覆盖和退化风险、schedule 调参与 dispatch 形状变化都可能抵消收益。原 token-choice 在严格因果流式解码、缺乏全序列视图或需要简单逐 token 语义时仍合理。现有 exact-v1 证据只比较作者的 masked-diffusion MoE、OpenWebText/Nemotron-CC 与披露的 Megatron 配置；附录实际观察到 routed expert 未选中部分 token，不能沿用正文中绝对化的“零 token dropped”说法。[原始研究](https://arxiv.org/html/2604.01622v1)支持上述受限分支。<!-- source-family:SF-2026-ARXIV-2604-01622 -->

### 从固定 Top-k 到受总预算约束的 Variable-k

固定 top-k 给每个 token 相同的专家数，方便规划执行形状、容量和通信缓冲。但如果多算一个专家的价值因位置而异，能否在平均调用数相近时，把一次调用从收益小的位置挪给收益大的位置？难点在于，选之前只有路由分数，选之后才有专家输出。

[一条 MoE-LoRA 分支](https://arxiv.org/html/2607.26052v1)先按概率从高到低选到累计质量过线。若排序概率为 `[0.60,0.20,0.10,0.10]`，阈值 0.70 会提出两个专家，0.95 则提出四个。再用已入选专家输出的加权方差相对于输出尺度衡量分歧，超过门槛时追加有限个专家，最后限制在允许的调用范围内。如果起初只选一个，单个输出的方差必为零，这个信号就无法发现另一个未执行专家会持不同意见。若按需执行，追加的判断必须等第一批输出；提前全算再筛也不能报作只算了入选部分。

```text
calibration set → budget thermostat → fixed cumulative-mass threshold
router distribution + threshold → initial experts → their outputs
→ bounded disagreement-based expansion → weighted aggregation
```

这里的预算调节发生在上线前。作者在小份无标签留出集上用二分搜索校准累计阈值，让平均调用数接近目标，之后复用阈值。提高阈值不会缩短初选前缀，但追加数还依赖这批输出的分歧；不能单凭初选的单调性担保最终计数恰好命中任意预算。即使在校准集上命中，线上概率普遍变平也会推高初选数，瞬时容量、热点和尾延迟仍须单独约束。

该比较没有增加总模型容量。表 4 固定平均调用数为 4 时，只用累计概率与再加分歧的准确率相同，后者改善的是受测分布外检测指标。由此既不能把路由概率当成通用置信度，也不能把任务收益都归给追加计算。若动态派发使负载波动、缓冲预留、通信碎片或校准漂移成为主要代价，平均调用数相同也不足以兑现时延收益。

只有在 matched-compute evaluation 同时覆盖质量、专家负载和尾延迟时，variable-k 才能作为发布分支；分布漂移、kernel 只支持固定 shape、capacity 溢出或置信信号未校准时，应回退已验证的 fixed top-k。现有结果只覆盖作者披露的两个 backbone 与任务，不能外推为普遍路由最优。

<!-- source-family:SF-2026-ARXIV-2607-26052 -->

一次前向的激活数量也可由路由分布决定，而不预先固定 k：一条[受限动态容量分支](https://arxiv.org/html/2511.12609v1#S2.SS3.SSS2)保留每个 token 都执行的 shared experts，对可选 experts 按概率排序，取累计质量达到阈值的最短前缀；可选集合中还可放输出恒为零的 null expert。阈值、概率分布和零分支因而共同决定实际贡献的函数，不是给困难程度贴真值标签；选中 null 只跳过该份输出，不删除参数、历史知识或持久状态。Variable-k 会改变每个 token 的 dispatch、负载与计算形状，概率质量也不是固定质量下的算费代理。原有限多模态模型中的激活统计没有隔离 null/variable-k 的独立收益，不足以保证 wall-clock、SLO 或包含视觉/音频生成模块的端到端加速。训练与路由校准、全部 expert 资产、dispatch 和独立质量回归均付费；负载、任务质量或完整预算不合时，保留固定 Top-k、普通 shared 路径与原容量限制，而不由更少激活参数批准无损省算或可验证遗忘。
<!-- source-family:SF-2025-ARXIV-2511-12609 -->

动态数量也可由全部gate概率的熵直接提出，而不按累计质量截取：在给定专家总数下，把熵线性映射后向上取整得到每token的激活预算，再按原概率取Top-k。[一条受限跨域表示分支](https://arxiv.org/html/2511.11232v1#S3)在router前加入局部空间卷积及由dataset身份选出的domain embedding，输出另加一条冻结的共享表示路径；域标签是已给条件，不是router已经识别未知sensor或真实拓扑。熵高只说明当前gate分散，不能认证任务更难；原选中概率不重归一时，改变k还会改变该分支相对共享路径的输出幅度，而不只是多算几个同权函数。

整数化与负载指标须同预算一起验：有限softmax各项为正时，熵通常严格正，向上取整的名义下界不一定在实际执行中可达；接近均匀时又可激活全部专家。若每token选数可变，按选中比例统计的各专家负载总和也随平均k变化，全专家都执行可以很均匀，却没有省算。应分别保留域条件/新域fallback、gate与截断归一、每token预算及共享/路由branch身份，分验任务质量、总激活与真实dispatch费用。原有限对照有更慢FPS及部分指标反退，不能以较低负载离散度批准净效率或稳定性；自监督预训、固定共享路径、空间router、全部专家与动态打包/下游适配均付费。域支持、质量或预算失配时，保原固定Top-k、普通shared路径与已验域条件，不由熵或更均匀计数授未知域可靠性。

<!-- source-family:SF-2025-ARXIV-2511-11232 -->

训练中的预算控制还要有跨步状态，而不只是为每个token选择一次门槛。固定累计概率阈值会随router分布变尖或变平而漂移；一条受限分支用当前batch平均active-count相对目标的误差及其累计量，调节下一步全局阈值，同时学习各层归一logit的尺度，分开全局额度与层间选择。阈值到调用数是阶梯关系，局部负反馈直觉不构成闭环收敛证明；平均目标也不限制某个token、rank或瞬时buffer的峰值。[DTop-p的必要对照](https://arxiv.org/html/2512.13996v1#S3)包含移除PI/归一与增益过大时不稳的反侧，部分下游任务仍退步，不能把均值改善写成严格同费普胜。阈值、积分量、归一尺度、训练人口和恢复点应共同版本化，并显式定义数值退化、饱和与容量溢出的处理；原件未闭的边界不能自行补成已核recipe。训练与增益搜索、路由排序、ragged dispatch/通信和完整质量/尾部回归都付费，漂移、峰值或净预算不合时保fixed-k/已验reduced-k，不由平均稀疏率批准服务SLO。<!-- source-family:SF-2025-ARXIV-2512-13996 -->

选择动态门槛前，还需要一个更便宜的反证：先在同一模型和任务上测 uniform reduced-k 的质量—计算曲线，再判断逐 token 动态分配 是否真有额外价值。保留 shared experts、对 routed weights 重归一化的静态分支，可能已减少大量调用；动态规则可依据相对权重、累积概率质量、expert 相似性或校准的 layer/token 特征调整调用数，并在不同预算区间分别验收。单步 QA 与完整自回归生成必须分开，前者可接受的局部裁剪不保证后者累积误差可接受，平均 active experts 也不等实际 dispatch 延迟。

[细粒度 MoE 受限对照](https://arxiv.org/html/2609.25809v1)的动态比较允许约 10% compute overspend，并从四种动态规则 中取较好结果；固定-k 重复结果选择较低值也会偏利动态，不能当严格等预算或稳健的精确优势。静态 speedup 测量不属于动态算法，硬件细节不足时更不外推生产 SLO。额外门槛搜索、生成回归与不规则 buffer 成本须进入验收；未显示稳定额外收益或预算严格时，原 fixed top-k/已验收 reduced-k 更简单，只有可比完整生成质量和执行成本均支持时才启用动态分支。<!-- source-family:SF-2026-ARXIV-2609-25809 -->

预算也可以在同一sequence内的token–expert对之间竞争，而不先为每个token单独决定k：将各token的router score展平成矩阵，按总TK提出support，再另检查逐token上下界。[一条受限sequence分支](https://arxiv.org/html/2511.06494v1#S3)改变的是分配域，原token hidden本来仍含causal上下文；全sequence比较也会让未来score改变较早token的forward mask，离散TopK不可导并不能消除这份依赖。部署时仅缓存历史score、每prefix重排Top-mK，是另一份在线consumer：若过去执行不撤销，最终mask大小不等累计已付调用，不能直接继承严格mK上限或与global训练相同分布。逐token保底/封顶、总额度修复、空support、padding与sequence/tenant边界须共同定义并实际计账，不能用平均专家数替capacity/通信或隐私验收。有限微调支持局部稀疏质量取舍，免训练热换却有全项退步，cap也是需选参数；score与entropy相关不证明真实难度或最优分配。全部适配/搜索、逐层scorecache与排序/修复、ragged dispatch/通信和独立causal生成/原能力回归都付费；因果、预算或质量—费用不合时，保fixed/reduced-k、已验门槛与完整逐步账，不由相同TK、缓存或几行修改批准无未来信息、严格累计界及净速。<!-- source-family:SF-2025-ARXIV-2511-06494 -->

把后者单独算一次。沿用[原文逐行归一化的路由分数](https://arxiv.org/html/2511.06494v1#S3.SS2)，设四个专家，每个位置平均预算 `K=2`。下面是教学假设：三个位置 A、B、C 的概率依次为 `(.46,.20,.18,.16)`、`(.40,.25,.18,.17)`、`(.36,.31,.27,.06)`。记 `A2` 为第一个位置对第二位专家的调用。

只见 A 时取 `A1、A2`；读到 B，前四名是 `A1、B1、B2、A2`，又执行两次。读到 C，前六名是 `A1、B1、C1、C2、C3、B2`，三个位置分别占 1、2、3 项，都满足至少一次、至多 `K+2` 次。可是 `A2` 早已执行，挤出名单不会退费。若只对新位置按名单执行，累计就要 `2+2+3=7` 次。**缓存的是旧分数，不是未花额度。** 若累计预算只能是 6，第三步只剩两次可用，就得在执行前限制这次指派，接受它和整段重排的差异。即使逐位置上下限都满足，最终名单也不能代替这本账。

调用数量也可以由读取 token hidden 的独立 count head 提议，而不是直接用原 router 的累计质量截断：训练时让 router entropy 提供高低排序约束，经离散代理学习每个 token 的 k，expert 身份仍由原路由分数选择。这把“选谁”与“选多少”拆成两份可训控制；entropy 只提供当前 gate 分布的训练代理，同样的 entropy 可对应不同 expert 输出和边际收益，不能当成真实难度、事实置信度或最优计算量。

[GeMoE 的受限对照](https://arxiv.org/html/2606.26287v1)支持这条 count-controller 分支，不证明其 MDL 解释或打印 margin 配方已成为可执行最优解。移除或反转 entropy 约束也改变平均 k，部分任务仍退步，表中聚合均值还有算术口径差，不能据此授等费用普胜。冻结 experts 不冻结 router/controller，较少调用也不删除常驻权重；head、排序/负载目标、训练、ragged dispatch 与完整质量/时延回归均付费。平均调用、尾部负载或净质量费用不合时，保 fixed-k、原累计门槛与已验层级预算，不让 learned k 替 capacity 或服务 SLO 签字。<!-- source-family:SF-2026-ARXIV-2606-26287 -->

推理期缩小expert预算还须独立验收拒答行为，而不能只看普通任务均分：[一项受限serving对照](https://arxiv.org/html/2611.06147v1#S4)中，减少active experts可在常规能力变化较小时增加有害响应，但部分模型/归一化设置方向相反，因此预算不是跨模型通用的安全刻度。让prefill与生成前段保留原预算、后段才缩减，是按位置改变执行函数的替代分支；它增加前段计算和预算状态，多轮prefix cache也须绑定对应预算，不能把另一执行配置的历史当同一状态复用。这是状态复用的工程约束，原单轮对照并未验证多轮cache隔离。所测固定保护窗仍有held-out模型未过预设非劣界，强制开头或延后请求还会移出保护范围，故不能固化为通用token数配方。模型/路由与位置策略、cache身份、拒答和良性效用及完整吞吐须共同回归；不满足时保留已验证原预算和外部动作门禁，不由较少激活或普通准确率签发部署安全。
<!-- source-family:SF-2026-ARXIV-2611-06147 -->

推理时还可以只降低 prefill 的 routed top-k，保留 generated tokens 与 shared experts 的原路径；统一减配最容易执行和回退，却假定各输入位置对答案同样重要。长 prompt 下，可以把专家预算按位置分配，但先要把“回答格式变了”与“检索到的内容丢了”分开测量：短答 F1 会受答案长度与措辞影响，F1 上升也可能同时伴随 gold containment 下降。质量 Gate 因而应并列格式、内容命中和完整任务结果，不能只凭一个 F1 或 attention-sink 均值批准减配。<!-- source-family:SF-2026-ARXIV-2610-22454 -->

[有限位置干预证据](https://arxiv.org/html/2610.22454v1)表明保护少量位置可能缓解损失，但模板边界与物理末端仍混杂，保护预算也并非所有布局均获益；它没有给出可直接移植的通用重要性 selector。校准、位置标记、dispatch shape 与实际 serving 计时都需付费，少专家调用不等端到端必然提速，短输入还可能更慢。位置规则迁移失效、内容回归或净延迟不合算时，恢复原 top-k；不能用局部位置统计替完整任务和执行验收。

降低expert预算还应先比较一个更简单的分支：保持原router排序，只把固定top-k减小；多模态时，静态对照也应允许分别设置文字与视觉预算，而不是让动态方法独占模态信息。[有限受控比较](https://arxiv.org/html/2610.28369v1#S3)中，部分方法为作者尽力重实现；在匹配测试期每token/每层平均实际激活数`Keff`后，多种动态skipping并未稳定胜过这种静态控制。这不否定局部任务、极低预算或其他模型上的动态收益。校准时的平均激活数也不是部署预算：输入模态比例与routing-score分布变化，都能让实际调用数偏离目标。因而应比较质量—实际调用前沿，再测完整执行费用；router计算、ragged dispatch、通信与校准成本不能藏在激活数之外。固定减配不需校准且形状稳定，但可能损伤生成任务或少数模态；低预算质量崩溃、分布变化或净费用不合算时，保留原top-k或较小dense模型，不把这组受限反证升级为静态策略普遍最优。<!-- source-family:SF-2026-ARXIV-2610-28369 -->

保持 router 次序并减少激活数，也会改变混合输出本身：对保留权重重新归一后，权重可能更集中，混合输出的方差和尺度随之增大，损失不只来自少用几个专家。[受限的逐层校准分支](https://arxiv.org/html/2609.09241v1#S4)在冻结模型、前序层仍走默认 top-k 的条件下，对同层原预算与较低预算分别采集各维均值和标准差；执行时只对较低预算的混合输出作逐维仿射对齐。不补回未调用专家，也不恢复各维相关性或整条下游轨迹；专家强相关、路由归一方式不同或在线分布漂移时，不可移用同一份统计。其受限对照分开比较原减配、标量缩放与逐维校准；校准、仿射、真实 dispatch 与完整质量/费用回归均计费，验不过就回原 top-k 或更保守减配。<!-- source-family:SF-2026-ARXIV-2609-09241 -->

### 层级计划分配额度，Token Admission 决定额度给谁

层间分配还可以与逐 token 分配分开。固定 top-k 易规划，却假设每层少调用一个 expert 的质量代价相同；一个有界分支先在冻结模型和校准集上逐层试不同预算，记录相对 perplexity 变化，再以动态规划选择满足总预算的层级配置。这里优化的是可加的校准 surrogate，不是已经证明的端到端任务最优，更不是重新解释 expert 的语义。运行时再以该层预算给每个 token 保留最低调用数，并在原 router 候选内对剩余 token–expert 对统一排序分配：层级计划决定平均额度，逐 token admission 决定额度实际给谁，capacity/placement 仍负责执行。

这一分支增加校准、全层候选比较和动态 dispatch 成本，perplexity 排序也可能在任务或流量变化时失效；最低调用数防止部分 token 被完全饿死，却不保证语义质量或尾部 SLO。作者在 DeepSeek-V2-Lite、Qwen1.5-MoE-A2.7B、OLMoE 和单 H100 的有限对照中观察到预算收紧时的质量收益，但组合分配并非每个模型都优于仅 token 分配。Expert load 的相关性只描述负载排序，不证明 specialization 保留或多机通信收益；论文尚未联合建模 placement 与通信，候选大小和预算公式的张力也不足以支持通用最优保证。发布时应分别验收校准集外质量、实际分配、负载和测得延迟；校准失配或执行形状不支持时，固定 top-k 与已有 thermostat 仍是合理旧路径。[原始研究](https://arxiv.org/html/2604.08133v1)支持这一受限的两级分配分支。<!-- source-family:SF-2026-ARXIV-2604-08133 -->

### 用反事实路径审计 Router，而不把分数当贡献

<!-- semantic-body-binding:SF-2026-ARXIV-2605-07260:start -->
Top-k score 高只说明 router 偏好某条路径，不能证明该 expert 对最终序列有因果贡献。对准备进入发布决策的路由，可以在保持 active-expert budget 不变时采样或替换少量备选 routes，比较 realized-token probability、序列结果与负载变化，从而估计 counterfactual route utility。该审计只提出诊断和更新建议；原 router 仍给出默认选择，训练/发布 owner 才能提交参数或策略变更。

反事实路由增加额外 forward、方差与归因歧义，并可能因替换 expert 造成分布外状态；它也不能从 token probability 自动推出任务正确性。作者证据只支持所测 MoE、任务和采样合同，不证明一个通用的最优 router。只有 matched-compute 对照同时覆盖 end-to-end quality、load 与运行成本时才能采用；预算不足、替换不稳定或 evaluator 不可靠时，回退标准 top-k，并继续以 load、capacity overflow 和 held-out quality 做保守监控。<!-- source-family:SF-2026-ARXIV-2605-07260 -->
<!-- semantic-body-binding:SF-2026-ARXIV-2605-07260:end -->

换错专家后，扰动在后层缩小，也不能据此说模型认出了错误并把它修好。先在同一层、同一 token 位置注入一个初始幅度相同、方向随机的扰动，再比较两者对最终分布的影响；如果两者同样衰减，观测首先支持一般的扰动抑制。[三种 MoE 的配对诊断](https://arxiv.org/html/2612.12529v1#S4)中，后续 router 改选可能放大误差；共享专家在部分模型中更能缓解输出分布的变化，却不总能恢复残差流。单次误选与多层连续介入也可能不同。因此验收路由量化或裁剪时，除了翻转率，还应测未翻转时的混合权重、下游级联和最终质量；别用后层范数变小替它们签字。<!-- source-family:SF-2026-ARXIV-2612-12529 -->

### 离线 Expert 贡献先验与当前 Router Signal 不同

逐层预算和运行时 counterfactual 审计分别回答“计算放在哪层”与“替换当前路线是否有益”；校准阶段还可以在已经激活的 expert 集合中虚拟移除一个 expert、对其余权重再归一化，观察 hard-token 预测损失变化，冻结为 offline contribution prior，再与当前 router signal 融合。层级 hard/easy loss ratio 可另调 expert 预算。校准语料、checkpoint、已激活集合、归一化与融合系数共同定义该 artifact；它不是在线穷举所有路线，也没有覆盖未选 experts，更不是当前问题的知识 oracle。

这个分支减少在线试探，却支付离线 forward、归一化归因歧义与先验漂移。`arXiv:2604.14246v1` 的 CoR 在单 H100 80GB、DeepSeek-V2-Lite/Qwen3-30B-A3B/GPT-OSS20B 上提供受限对照；DeepSeek Trivia 42.25→41.89、GSM 20.02→17.52 说明不能只据校准 loss 宣布任务全面改善。近似保持平均 active expert 数，也不等同 FLOPs、通信、latency 或 SLO 等预算。发布仍须分别核校准集外质量、实际负载和测得成本；校准失配、移除效应不稳或 dispatch 形状固定时，原 Top-k 与既有预算 controller 继续成立，不能让静态 prior 覆盖新的运行证据。

<!-- source-family:SF-2026-ARXIV-2604-14246 -->

先验的粒度也可从单expert改为整层：在冻结多模态模型和校准人口上，分别跳过某层expert计算，比较最终输出分布与原模型的KL，再把各层敏感度归一化，与当前原Top-k的routing概率相乘；这给出层级先验与局部signal的另一种组合，不证明每个expert的独立贡献。对文字与视觉token分别校准跳过阈值，可以避免让同一局部概率界独占两种模态的预算，但阈值仍是当前模型/人口下的proposal，不是模态语义真值，也不能假设浅层或视觉路径永远更可省。[受限多模态对照](https://arxiv.org/html/2511.15690v1#S5)支持这个消费接口，实际任务仍有退步，原fixed/reduced-k与允许模态分别减配的静态对照继续保留。

两阈值的frontier搜索还依赖质量代理与跳过比例沿坐标单调；局部固定score的嵌套不能自动证明后层路由也保持该性质，一次与穷举相近的均分也不是全局最优证书。校准集、层干预、归一先验、阈值网格与模型revision应共同发布，另验空support、数值退化和真实分布下的质量—实际调用前沿。全部校准forward、搜索、kernel调参、ragged dispatch与质量回归均付费；少调用不释放全部权重驻留，prefill和text-only decode的收益也不同。同跳过率下已有方法速度可接近，因此不能把质量分配收益再重复计为独占kernel加速。分布、单调前提或净费用不稳时，扩大搜索/验收范围，或回退原Top-k与已验静态预算，不由高跳过率批准无损、严格最优和服务SLO。

<!-- source-family:SF-2025-ARXIV-2511-15690 -->

如果目标不只是让当前 token 少调用，而是发布一个常驻 expert 更少的 checkpoint，排序提案也可以完全来自权重：把每个 expert 的 gate、up、down 三份投影拼成同一向量，以绝对均值与 RMS 的比值在同层排序，按固定比例删除较高比值的 experts 及相应 router rows，并在剩余集合中继续原 top-k。这个比例刻画权重分布形状，不是功能冗余或知识重要度；尺度不变与数值范围有限，也不证明剪除后的损失受控。它把校准输入和 activation 采集成本换成静态 proxy 偏差及完整产物验收，[受限 MoE 对照](https://arxiv.org/html/2603.18492v1)中更强平均表现仍伴编码、数学或其他任务反退。少存 experts 不等每 token 调用数同比减少，排序秒数也不含加载、改写、质量检查和 serving 的全部费用。裁后 expert 列表、router 坐标与 checkpoint 必须共同发布；任务专化、proxy 失配或质量失败时，保留输入相关校准、较保守裁剪与完整原 experts，不能由无需校准数据推出无需回归证据。<!-- source-family:SF-2026-ARXIV-2603-18492 -->

若希望少存 Expert 权重而不删除原 Router 的坐标，还可以把低变化路径的输出替成校准常量：在同一 checkpoint 的已路由样本上收集该 Expert 输出，以其参考均值作替代，推断仍由原 Top-k 选它并乘原 Gate 权重，只省去这次输入相关 MLP。它不同于删 Expert 后重归一化，也不同于新增零输出路径；常量只能保留参考人口的平均分量，不能认证知识冗余或任意输入无损。选择应分别记录输出变化、入选条件下的 Gate 权重和实际访问人口，样本不足、未被选中或分布改变时不能套用一个未定义均值。[受限校准与剪裁对照](https://arxiv.org/html/2507.00390v1)仍有任务反退与继续预训练费用，论文的求和误差目标也不等于逐样本重建最优，不能照抄成无偏保证。校准 forward、常量与 Router 版本、Checkpoint 发布及真实 dispatch/质量回归都要计费；某些 token 少执行 MLP 不等端到端时延同比下降。参考失配、质量或净成本未通过时，保留完整 Experts、较保守裁剪与原 Top-k 路径。<!-- source-family:SF-2025-ARXIV-2507-00390 -->

### Post-training 后再增加可跳过路径，不等于删除旧 Experts

已经完成 post-training 的 static top-k MoE 若直接减少 top-k，会改变原 router 的概率质量和行为。一个更保守的
实验性分支是在保留原 experts 的同时注入 parameter-free、zero-output routes，再用 frozen original model 做
distillation，使 router 学会在可省略的 token 上把部分质量交给 zero path：

```text
post-trained static top-k MoE
→ inject zero-output candidate routes
→ SFT / on-policy distillation against frozen original behavior
→ balance normal-group versus zero-group usage
→ dynamic per-token compute with fallback to original experts
```

Zero route 不创造能力，只表达“此处某些 expert update 可省略”。Normal experts 之间不应被新的 balance objective
强行均匀化，否则会破坏原有 specialization。它获得按 token 调节 compute 的可能，却新增 teacher dependence、
route collapse、quality drift、kernel shape 和 rollback state。ZEDA 的作者结果仅支持其 checkpoint、单 H200
phase-throughput 与训练样本合同，不证明生产 latency/SLO 或“跳过一半 experts”可跨模型复用。原 static top-k
在低风险、分布漂移或 distillation evidence 不足时仍是正确旧方案。

### 多路线搜索增加的是候选计算，不只是每步 Expert 数

前面的预算控制为一条执行轨迹决定调用多少容量；若同时尝试多条内部路径，账本还要加上候选数、状态分叉与选择费用。[第20章](./20-sampling.md#parallel-sampling先分开-coverage-与-selection)拥有候选覆盖与最终选择的通用机制，这里只解释内部 expert 路由怎样改变候选身份。

一次平均放在哪里，会改变结果。设两条路线对甲、乙的 logit 差分别为 ln 9 和 0，故预测甲的概率分别为 0.9 和 0.5。先平均概率，甲占 0.7；先平均差值再做 softmax，差值变成 ln 3，甲占 0.75。若在专家选择前就平均路由分数再取第一名，甚至可能只执行其中一条路线。

路由采样还可以移到完整模型的候选计算层，而不是先平均若干router概率、再只执行一次Top-k。保持同一已提交token前缀，为当前步抽取多组expert选择，分别运行后续网络并平均各自的next-token概率，再由这个聚合分布选择一个token，是一条不改权重的额外计算分支。[受限RoE对照](https://arxiv.org/html/2509.17238v1#S3)支持比较这类路由集合，不证明平均logits等价、样本覆盖独立知识或更多路线必然提高正确率。路由温度、Top-k、选中后的权重与聚合规则须共同记录；重复权重可共享，不代表各路线hidden/KV天然相同。若另用确定性路线生成共享历史、只对本步扰动路由，得到的是这份共同历史条件下的集合，不能称为多条完整独立路由轨迹或原模型无损复用；历史身份不合时应重算或保留各自状态。校准与任务选择、所有路线前向/dispatch、状态驻留、聚合及完整生成回归均计费，局部PPL和峰值功率不代任务质量、总能耗或服务SLO。质量、状态或净预算不合时，保留原固定Top-k/单路线与已验输出采样，不让集合一致替答案正确签字。

<!-- source-family:SF-2025-ARXIV-2509-17238 -->

Expert数量也可以成为整条候选推理路径的搜索配置，而不只由当前token的预算控制器决定：在同一问题上先用不同k生成多组下一步，把k与各自前缀一同交给verifier筛选，后续扩展沿保留分支继承该配置。这不同于每步平均多套路由的next-token概率，也不代表verifier已识别真实最优专家数；候选的hidden/KV与专家配置应共同标识，不能因文本前缀相同就跨配置复用状态。[受限MoE推理对照](https://arxiv.org/html/2509.22572v1)支持把结构选择与输出搜索联合比较，却有任务和预算工作点反退，强verifier还可能稳定筛选自身偏差。同rollout数、未按长度加权的平均k或生成token数均不足以保证同算费，应累计各路径的长度与expert调用，并另计shared主干、全部verifier、状态驻留、dispatch及最终验证；配置继承、质量或完整预算不可靠时，保留固定k、单路由与已验Best-of-N，而不由结构多样性批准无额外成本或普遍正确率提升。

<!-- source-family:SF-2025-ARXIV-2509-22572 -->

## 专家化、模块化与更新边界

可变预算回答调用多少容量，并不回答某个 expert 拥有什么知识。要决定能否独立部署、微调或撤销专家，必须从联合训练形成的条件样本分布出发，再用行为与干预证据验证模块边界。

均衡负载也不保证同一token选中的expert方向足够不同。可以在原router行向量之间计算cosine，对相似pair中当前得分较弱者施加小幅logit惩罚，再沿原Top-k与加权输出执行；这把跨token的数量均衡与同token的候选竞争分开。[GatePro的受限训练对照](https://arxiv.org/html/2510.13079v1)用这一软干预改变选择，却不是互斥规则：减去有限惩罚后两者仍可能同时留在Top-k，router-row几何也不等非线性expert功能重复或真实语义独立。惩罚强度、相似定义、启停阶段及原balance目标须共同版本化，不同benchmark的最佳开关点不能合成无需调参的普遍配方。成对相似计算随expert数平方增长，逐token修分、训练和全部dispatch仍付费；没有新参数不等没有算术、驻留或通信成本。几何代理、质量或净费用不合时，保原router/均衡约束、固定Top-k与独立expert贡献审计，不由负载更平或cosine更低签发专化、零冗余和服务加速。

<!-- source-family:SF-2025-ARXIV-2510-13079 -->

参数几何是便宜的诊断代理，却不能直接定义功能分离。设两个线性 expert 的映射为 $W_i,W_j$，向量化权重正交只给出 $\operatorname{tr}(W_i^T W_j)=0$，并不要求整个 $W_i^T W_j$ 为零；对固定输入 $x$，输出内积仍是 $x^T W_i^T W_j x$，可以非零。非线性、router 形成的条件输入分布和后续读出还会进一步改变行为。因此 weight-space penalty 可以表达一种参数偏好，但不能替代实际路由样本上的 activation、任务行为与干预验收。<!-- source-family:SF-2026-ARXIV-2601-00457 -->

一个受限 NanoGPT-MoE 实验中，baseline 的 weight overlap 已很低，co-activated expert 的输出 overlap 却仍高；对 up-projection 加入所测正交 penalty 后，参数 overlap 反而升高，任务收益随数据和 seed 改变。这不证明所有 MoE 正则化无效，也不能从相关性检验的高 p 值推出统计独立。新目标应分别检查它是否改变参数代理、真实路由输出和任务质量，并保留负载约束；行为证据不足时，原联合训练与 load balancing 仍是合理基线，而不是用更漂亮的几何指标宣布专家已成为独立模块。

若需要的不是事后寻找独立专家，而是让同层专家的写入边界可直接检查，还可在架构上限制输出支持：每个被选expert仍读取完整hidden state，却只向预先分配、互不重叠的坐标片段写入，未被选片段置零，再按gate权重拼回原宽度。[一条受限私有写出分支](https://arxiv.org/html/2611.03655v1#S3)因此让同层不同expert的输出内积按构造为零，而不依赖权重正交惩罚。改变的是写出接口，不是router已经发现了唯一概念；后续Attention与residual仍可再次混合这些坐标。

这种限制用共享输出的自由度换更容易定位的原生坐标，不能由局部正交推出语义独立、无损编辑或完整安全。有限小模型中，所用解释器的坐标specificity更高，但普通共享输出MoE仍有更低语言损失；同active计算也不等同总参数。应分别检验任务质量、坐标解释与实际干预，并计入训练、解释器/字典、地址选择和完整回归费用；单next-token控制不代完整生成。定位需求不强、质量或净费用不合时，保留普通共享输出、原router和必要的事后分析，不把私有坐标升级为通用专家语义合同。 <!-- source-family:SF-2026-ARXIV-2611-03655 -->

### 统计偏好不是固定知识部门

Expert 可能对某些 token 类型、语言或模式表现出统计偏好，但 router/expert specialization 是训练结果，不保证每个 expert 对应一个可命名领域。

标准 MoE 也不是先把数据按“数学、代码、语言”拆开，再逐个训练独立专家。通常共享层、路由器与专家在同一目标下联合优化。就本层的一次稀疏调用而言，专家的任务梯度来自实际参与合并的路径，容量截断会改变这些路径；共享层则接收跨路径的信号。路由器能否获得任务梯度，取决于组合权重和选择估计器，不能由均衡项能反传推出来。于是每个专家看到的是路由器动态形成的条件样本分布，而不是人工声明且永久不变的领域数据集。

稀疏更新可能形成分工，也可能让常被选中的专家获得更多训练、进一步挤掉冷门专家，还可能伴随共享表示漂移。这正是负载均衡属于训练正确性而不只是设备利用率的原因。按领域预训练独立模块后再组合属于另一条路线，需要额外解决路由校准、坐标对齐、冲突和联合评测，不能被当作 MoE 的默认训练方式。

把专家命名为“数学专家”或“代码专家”需要行为、路由和干预证据。均衡项会抑制统计范围内的过度集中，却不禁止一类输入集中走同一条路。前面代码和普通文本恰好各占一半时，即使两类各自只走一个专家，全批选择频率仍可完全均匀。

MoE 的稳定定义是 conditional computation，不是人工预先划分知识部门。

若问题是“适配后哪些专家参与了新增偏好”，还可配对 base/adapted activations，用共同字典提出适配特有方向，再按这些方向触发时的路由频率差提议 expert 集合。方向的语义名仍是解释假说；latent patch、随机/共享方向控制与 gate 小幅干预，只检验指定输入、层和模型的局部输出作用，不由 next-token KL 更近宣布唯一 persona owner。[受限个性化研究](https://arxiv.org/html/2610.22127v1)使用群体级合成偏好，跨任务迁移较弱，且存在用 test 表现挑最佳层/专家的选择偏差；应另保独立选择/评价人口和字典重构误差。双模型前向、字典训练、解释/评分、网格搜索及任务/负载回归均付费；方向或选择不稳时，保留原 gate、普通适配与直接偏好验收，而不按可解码标签裁成独立知识模块。<!-- source-family:SF-2026-ARXIV-2610-22127 -->

从对立行为提出的候选集合，还可以直接变成部署时的路由干预：先在配对输入上统计各 expert 被选中的频率差，再对拟选集合的 gate 分数强制提高或降低，让 Top-k 重新选择。它调控的是所有 token 可走的路径，不是只在某个行为真正相关的位置施加局部修正，也不由频率差确定独立的功能 owner。[SteerMoE 的有限对照](https://arxiv.org/html/2509.09660v1#S4)显示行为可随开停集合改变，但禁用后仍能选择其它 expert 不保证任意模型自动补偿；集合大小与激活强度须分别校准，任务、拒绝/安全、一般效用和负载各自验收。参数不变不等行为或防护保持，局部 judge 的安全比例也不认证全部防线或训练时伪装；配对制备、统计、集合搜索、线上 gate 和完整回归均付费。选择不稳、效用或安全退步时，保留原 router、可信上下文及独立安全门，不由白盒路径可控批准通用对齐、黑盒突破或免费服务收益。

<!-- source-family:SF-2025-ARXIV-2509-09660 -->

路由权重还可成为推理节奏的受限控制点：固定图像与问题、只改快慢提示找候选expert，再用独立样本的mask干预验证长度方向；正式执行只在原Top-k集合内重分权，保留总routing mass与sharedexpert。[有限多模态对照](https://arxiv.org/html/2610.25999v1#S5)中，usage-matched随机干预、统一fast/slow方向和改selection的hardmask都不足以替代这种选择；prefill entropy的校准百分位也只是effort代理，不是正确率。Profile、校准、gate计算与完整dispatch仍付费，token减少不等墙钟或通信同比下降。Prompt/分布/专家身份改变时重验或保原router，不把可干预的长度影响称作唯一语义专家或普遍加速。
<!-- source-family:SF-2026-ARXIV-2610-25999 -->

路由状态还可作为完整候选之间的选择特征，而不只控制当前token执行哪些experts：记录每条rollout在指定anchor窗口的稀疏routing向量，用加权集合相似与近邻密度选择一条完成轨迹。[受限routing-consensus对照](https://arxiv.org/html/2606.22798v1#S3)不需要答案字符串规范化，但需先生成整个pool并取得内部路由；若窗口已延伸到答案开头，它也不是严格无答案内容。路由相近不是答案正确，同错多数时可弱于随机，部分数学对照与文本多数票的差异区间含零；不能把decoder细粒度sensor当verifier。全候选生成、路由采集/驻留、近邻选择与独立任务验证均付费，闭源接口、错误共识或净质量预算不合时，保固定Top-k、可用的答案投票/外部verifier和原模型，不由内部轨迹一致批准真实推理路径或省掉验证。<!-- source-family:SF-2026-ARXIV-2606-22798 -->

固定 checkpoint 也可诊断“表示里有可用信息，但原 router 未把它送到合适 experts”，而不先重训 gate。一条受限分支比较少量 domain-reference 与一般文本的 expert 激活频率，提出候选集合，再按当前层 logit 标准差施加小幅 soft bias；reference、layer、干预强度与任务人口必须共同绑定，频率差和 JSD 相关不是专家语义身份或因果证明。[视觉 MoE 的必要反侧](https://arxiv.org/html/2604.08541v1)中，强制 hard routing 与失配领域参照都会退步，Top-1 模型尤其敏感；干预不能修复本来就缺失的感知证据。参考 forward、层选择与强度搜索、logit 修改及独立任务/负载回归均计费；质量或路由负载失配时退回原 gate、较弱偏置或专门训练，不由局部 expert 提案绕过 capacity、dispatch 和 modality 合同。<!-- source-family:SF-2026-ARXIV-2604-08541 -->

被router选中也不同于真正驱动某个输出特征。固定MoE层输出与一份已训练SAE时，对已经激活的latent，其encoder preactivation是router-weighted expert outputs的affine函数，因而可以分成各expert的线性项与共同bias，再按语料统计贡献；这比只数激活频率更接近所选特征的来源，却仍不是因果职责。只观察activated latent会漏掉把它压成不激活的负贡献，positive-only归一与dominance阈值也改变统计读法。Qwen3三个layer上的集中分工只在该SAE、语料与自动解释流程下成立，不能授天然专家标签或路由干预无损。特征字典、数据人口、阈值及解释模型须固定；SAE制备、activation采集与贡献统计、自动解释和独立行为回归仍付费。若要据此改路由还须独立验证实际输出、负载与任务质量；没有这些证据时保原gate与较弱诊断。[08089 PDF §3–5](https://arxiv.org/pdf/2611.08089v1)
<!-- source-family:SF-2026-ARXIV-2611-08089 -->

负载是否均衡、单个expert在受扰输入下是否可靠，以及带router的完整模型是否可靠，也不是同一判断。一个[受限CNN-MoE对照](https://arxiv.org/html/2509.05086v1)在对抗训练后观察到路由集中，同时某些固定expert的受扰准确率高于原gate组合；这提示router可能未选择最耐受的路径，不证明集中本身有益、均衡必然有害，或该结论可迁到语言MoE。应在同一明确攻击与输入人口下分别验clean质量、固定子路径、原gate系统、负载和实际执行费，并核清攻击是否适配被测forward；子路径的较好读数不能替整模型取得安全资格。专家曝光、auxiliary权重、位置、激活数量与对抗训练全部计费，有限FLOPs也不等完整latency；受扰质量、负载或原任务回归失败时，保留原router/均衡约束、已验证dense路径与独立质量门，不从少数专家被频繁选中推导其语义身份或防护保证。
<!-- source-family:SF-2025-ARXIV-2509-05086 -->

同样，某 expert 在一个领域中经常被选中，并不等于它对该领域输出最重要。可以在固定输入与冻结模型下分账测量：先记录原 router 的选择频率，再对某个 expert 的 pre-softmax gate logit 作规定幅度扰动，观察输出分布 KL 的变化。[受限 MoE 探测](https://arxiv.org/html/2601.10159v1)因此把 domain activation 与 routing sensitivity 配对，而不是用热门 expert 直接命名“数学专家”。后者仍是局部扰动敏感性：logit 改变可能同时改变 Top-k membership 和其他 expert 的相对权重，不能视为隔离单 expert 功能的因果干预。<!-- source-family:SF-2026-ARXIV-2601-10159 -->

这条诊断分支增加重复 forward、扰动和评价成本；不同输入、层与扰动幅度须保留身份。三个 checkpoint 与三个任务的局部结果不支持通用专家本体或句首 driver 定律，词面、长度与位置也未被完整配对控制；原文 specialization 指标定义与高低口径不一致，不能照搬阈值选 expert。单纯调 gate 与额外 router LoRA 训练应分别计费，未披露的精度、seed 和端到端预算不能补猜。频率与敏感性不一致时保留原 router 和质量验收，再决定是否调整；负载与 capacity 仍由下面的执行约束负责。

因此，诊断 expert 的“工作”不能只数它被 route 了多少次。被选中只是获得处理机会，输出可能接近零；可先用 `g_i(x) × ||E_i(x)||₂` 衡量写入 residual stream 的幅度，再从高贡献片段、promoted tokens 和 held-out 对照提出功能假设。受限 MoE 分析中，标签常对应括号闭合、形态或语义操作，而非完整的“代码领域”；k-sparse probe 则检查概念是否能由少量坐标读出。二者分别刻画可读性与候选功能，不能把大输出范数、route 频率或自然语言标签直接等同于因果必要性。<!-- source-family:SF-2026-ARXIV-2604-02178 -->

这条诊断路线用更细的功能解释换取样本、探针及解释器成本，也引入 best-layer 选择与自动标签偏差：同系列 LLM 解释和评分不是独立真值，局部 logit attribution 不替代删除/替换后完整行为验收。所测模型未覆盖最大的 MoE，expert 也未被证明完全 monosemantic；不能按这些标签直接裁成可部署的领域子网。Placement 与 capacity 仍以真实负载和质量为准；标签不稳定时回退路由统计与具体行为干预，而不是预先给专家划知识部门。

Expert的参数更新也不必只按均值合并，且这与逐token选择哪个expert是不同问题：在共享坐标和base expert已定义时，可把各expert相对base的参数差当作候选方向，以这些方向上的内积作为代理utility，求一个兼顾正utility的加权传播方向，再让后续层消费。[受限Nash合并分支](https://arxiv.org/html/2510.16138v1#S3)给出这一训练选择，但代理Pareto效率不是实际任务性能、负载或服务SLO的保证，也不使任意独立模型天然可合并。求解频率、方向兼容性、momentum及全部训练/回归共同限定成本：每层重求可显著增加wall-clock，少量迭代或低频求解又是不同工作点，不能把一次低开销配置称作免费合并。坐标、正utility可行性、质量或预算不合时，保留普通均值/原expert更新与已验router，不由参数方向的一致性批准语义专家、全局收敛或无损能力保持。

<!-- source-family:SF-2025-ARXIV-2510-16138 -->

### 组合兼容 Dense Experts 与同一 Checkpoint 破对称是不同起点

前面的标准联合训练与独立模块组合需要不同的初始化条件；以下先沿独立模块组合展开，再比较从同一 dense 模型拆分专家的分支。

把兼容专家组合成一份checkpoint，还需要生产与参数结构一致的执行描述，而不只把若干权重文件放在一起：配置应声明目标层/子模块、expert身份、路由粒度及共享参数规则，转换器据此重命名参数namespace，并生成相应configuration/modeling class。[MixtureKit的受限构建分支](https://arxiv.org/html/2512.12121v1#S3)以复制和修改模型代码、regex/helper替换模块来实现这条链；它统一的是artifact构建接口，不是证明任意架构、形状或推理engine均可直接消费。逐FFN、逐projection与完整stream拼接会产生不同的计算图，不能只因expert名字相同就交换其配置和权重；原HF类版本、转换规则与目标runtime应共同冻结，并独立检查加载、输出、路由和全部旧任务。原专家训练、共享参数处理、转换/适配、全部expert驻留和dispatch均计费，局部语言均分还会随专家数反退；缺少目标engine优化kernel时，少active参数也不授净吞吐。类结构变化、坐标或质量失配时，保原dense/独立专家服务、已验证转换器与显式联合校准，不由统一文件格式批准能力无损、跨架构合并或部署SLO。<!-- source-family:SF-2025-ARXIV-2512-12121 -->

这条组合路线也不只有“随机初始化 Router 后做联合微调”一种收尾。如果各 Dense Expert 来自兼容的架构、词表与初始化，且保留带领域标签的校准样本，可以平均非 MLP 参数、保留各自 MLP 为 Expert，再从合并模型的中间表示累积特征统计，以闭式 ridge regression 初始化逐层 Router。这样将 Router 校准从反向传播优化改为一次带标签的前向统计与线性求解，适用于无法集中进行多任务再训练、但能提供相容专家和校准数据的情形。它并非“训练免费”：独立专家训练、校准样本前向、统计矩阵与求解仍有成本；深层 Router 所用特征还来自按领域指定 Expert 的路径，而非最终 Router 的真实路径，形成分布偏差。若专家坐标不兼容、领域标签不足或输入跨域混合，联合训练或微调仍可能更稳健。作者在 115M/3B Llama 系列和披露任务上的结果只说明这条受限分支可行，不证明任意模型组合后都无需校准或保持原专家能力。<!-- source-family:SF-2026-ARXIV-2603-29765 -->

若数据owner不能汇集原语料，独立模块的兼容性也可以在各自训练时建立，而不只在合并后校准：从同一public模型出发，冻结共享层、public expert与公共router参照，仅训练本地expert和对应routerrow，再将这些row与expert拼装。[受限模块训练分支](https://arxiv.org/html/2507.07024v1#S3)用共同anchor约束坐标，但成对训练不自动给所有expert之间的最优选择；domain初始化、bias与可选publicproxy调优仍须按新组合验收。移去expert和对应route停止的是该模块参与，不自动擦除其他模块已见的同源知识、训练衍生产物或先前输出，也不提供差分隐私。应保public/本地数据及参数依赖、共享anchor和允许的expert集合，分别核opt-out后质量、路由负载与数据暴露；局部低extraction率不是全攻击上界。全部专家训练、域表示/proxy校准、模型驻留和各允许组合的回归都计费；坐标、质量或来源责任失配时，保原public模型、独立服务与有权限的联合训练，不用可拔插模块自签遗忘、合规或无损成本保证。
<!-- source-family:SF-2025-ARXIV-2507-07024 -->

这里还要区分模型内部的expert MLP与多个独立预测器的输出混合。若各encoder已固定、客户端只能调整自己的线性residual readout，server只更新混合权重，那么独立拟合每个readout并不等于优化共同输出；可在历史窗口上周期协调readout与混合贡献，间隔内退回便宜的本地ridge更新。[受限在线混合证据](https://arxiv.org/html/2505.00216v1)允许权重有符号且只约束总和，不是抽样概率，也不因此减少encoder执行。该接口需要可改readout并交换features、预测与反馈，分布式求解还会暴露激活/增加逐步通信，实验实际集中在server计算；只有文本输出的商业API不自动适用，隐藏架构也不提供formal privacy。矩阵可解/可逆与look-back、同步频率共同限定该分支，低频同步可失稳，更多history不单调更好；计算、通信、预训练与调参全费。没有这些权限或净预算失配时，保留固定encoder、独立readout和简单混合，不从条件均衡推任意模型全局收敛、稳定或通用净加速。<!-- source-family:SF-2025-ARXIV-2505-00216 -->

专家训练的数据分区还可以由给定模型/目标下的梯度提出，而不先把input语义相近当作更新互助：预付warmup与带标签梯度、投影/聚类和缓存校准，按所得分区继续训练独立adapter，再以这些分区标签训练只读input的轻量router。[GradientSpace的有限分支](https://arxiv.org/html/2512.06678v1#S5)将离线监督权限与部署路由分开，输入router不需在线真label，不等簇本身就是稳定语义或最终任务正确。模型、loss和LoRA坐标变后，旧梯度邻域未必保持；投影centroid与后续梯度坐标未齐处不补精确recipe。总体方差分解只约束加权组内均值，不保证每个cluster都降方差，SVD/聚类也不自动满足额外minimax或递归条件，因而不继承uniform收敛保证。全部warmup、全样本backward/投影重分配、多专家训练与驻留、router监督和独立新任务/旧能力回归均付费，router毫秒不是整个LLM时延。分群、坐标或净质量失配时，保原语义/有标签分区、较少专家或普通共享adapter，不由梯度相似、较高cluster-label准确率批准全局stationarity与同费最优。
<!-- source-family:SF-2025-ARXIV-2512-06678 -->

若可以先决定训练数据归属，还能让每个专家保留一个完整的独立语言模型。先用各个较小的路由语言模型给前缀算似然，并在一批训练序列中按专家容量协调分配。分区固定后，各大专家分别训练。服务时只读可见前缀来选择一个完整专家，训练时的容量约束并不提供在线负载均衡。该做法减少专家之间的逐步同步，但仍要为似然评估、分区协同、阶段交接、各专家训练和权重驻留付费。[SmallTalk LM 的初版](https://arxiv.org/html/2410.03529v1#S2.SS2)仅在受测语料及 335M／1.3B 对照的成本口径下给出证据；短前缀、跨域请求或总预算不合时，保留单个 Dense 模型或经过对应负载验证的路由。<!-- source-family:SF-2024-ARXIV-2410-03529 -->

另一条初始化分支不是组合独立训练的领域模型，而是从同一 dense checkpoint 中打破 expert 对称性。简单复制 FFN 可以在初始化时保留原函数，却让各专家起点相同；若保有代表性 activation 校准样本，可以先按输入方向聚类，利用各簇的协方差对第一层线性映射作 whitening / truncated-SVD 近似，再按簇 centroid 初始化 router，并以 dense EMA teacher 的 expert ensemble 输出约束 Top-k 路径。这里输入分区形成不同初始化先验，不是已发现固定的知识领域；第一层矩阵的加权近似也不等于优化了完整非线性 FFN 的输出目标，不能宣称整块函数被精确保留。

它把初始化选择与校准分布、rank 和 teacher 目标绑定，增加聚类/矩阵分解、校准前向与后续蒸馏成本；破对称也可能先损伤 dense 基线。作者的 CLIP ViT、八 expert / Top-2 实验中，ensemble 蒸馏单独使用并非各指标都改善，组合消融不能证明低 router entropy 就代表正确语义或真实吞吐。输入远离校准域、近似造成退步或 teacher 成本不合算时，复制初始化后联合训练、普通 upcycling 或现有独立专家组合仍应保留；训练 owner 再验质量和负载，而不是由初始化几何替运行时作性能承诺。<!-- source-family:SF-2026-ARXIV-2604-13508 -->

如果把同一个 Dense FFN 沿中间维切开再复制，初始化要同时保分片覆盖和输出幅度。[细粒度 upcycling 初版](https://arxiv.org/html/2410.07524v1#S2.SS3)让每组收齐同一分片的副本，各组用相同的 Router 权重配置。在文中的对应分组选择规则下，令 Top-k 的 k 等于分片数，初始选择能取每个分片的一份。普通 Top-k 可能漏掉分片或重复取同一片。若先对全部专家做 Softmax 再截取，未选专家仍占归一化分母。原文对平方 ReLU 在近似均匀概率且 k 匹配时推导两份投影的缩放，SwiGLU 则是受测变体。转换时应分别验初始输出幅度、续训分化、硬件利用和真实专家负载。坐标、能力或预算不合时，保留原样复制或 Dense。<!-- source-family:SF-2024-ARXIV-2410-07524 -->

没有足够的校准数据时，也可只对复制得到的专家做部分重置，不预先给它们划分输入域。[Drop-Upcycling](https://arxiv.org/html/2502.19261v1#S3.SS2)在每个 expert 的 FFN 中抽取一部分中间维度索引，同一索引对应的 gate、up 和 down 切片一起重抽，按各自矩阵被选权重的统计量初始化，保留其余切片。整组重抽改变的是初始专家函数，不是改变 token 路由规则；未重置部分保留 dense warm start，但不再保整块初始函数。在论文的有限对照中，较多重置会牺牲部分早期迁移收益，继续预训练足够长时部分重置可优于原样复制；这不是通用重置比例，也没有把下游变化和专化完全归因于扰动。原样复制适合优先守住早期能力，结构化校准适合有代表性样本的情况；选择重置比例须按实际续训 token 预算、任务退步和真实专家负载验证。<!-- source-family:SF-2025-ARXIV-2502-19261 -->

从已有expert复制出多个近重复成员时，还要把初始化函数近似保持与新增容量真正获得训练分开：hard top-k可在同源clone尚未分化时反复只选同族winner，其余成员因拿不到token梯度持续饥饿。早期按概率选择为clone保留分化机会，是路由学习分支，不由复制权重或初始logits相近自动获得；它也增加选择噪声、均衡和恢复检查。某未发布clone配置的dead-expert曲线只属transcript级证据，不能借released drop-upcycling的日志把两者合成同控制消融，更不证明所有增长都无collapse。应共同保存source/clone族、初始化扰动、实际选择与梯度人口，检查原函数回归、各族容量使用和真实任务质量；转换、全部训练/路由、统计与回退费用均计入。分化、负载或质量失配时保静态较小模型、原router与已验upcycling，不用参数变大或早期活跃数批准能力增长。<!-- source-family:SF-2026-ARXIV-2606-07404 -->

同一dense FFN也可以不先冻结神经元分组：用带均衡边际的运输松弛学习neuron→expert affinity，greedy抽出等大小hard groups，再让另一token→expert router与分组共同接受输出重构/蒸馏目标。这里的capacity只限制每expert的神经元数，不保证token负载；hard forward借soft backward的STE也不是无偏梯度。[DOT-MoE的受限转换](https://arxiv.org/html/2606.01666v1#S3)先在完整dense激活上mask训练，再按gate/up行与down列物化expert，训练mask省active数不等已省dense计算。运输/rounding、校准和继续FT均计费，原dense质量仍有缺口；部署是否受益另由fusedkernel、实际activefraction与请求预算验收。分组、surrogate或关键任务不合时，保固定分组、普通upcycling与原dense，不由严格结构容量批准运行负载均衡或无损提速。<!-- source-family:SF-2026-ARXIV-2606-01666 -->

### 从统计 Expert 偏好到可部署模块，需要改变 Objective

标准 token-level routing 优先优化 next-token loss 与负载均衡。它允许同一 document 的 tokens 分散到很多
experts，因此“某些 expert 对某领域有偏好”并不意味着系统能只加载一个较小、语义完整的 expert 子集。
若部署目标真的需要 domain-selectable modules，训练目标就必须显式增加更长作用域的约束，例如让同一
document 先选择共享 expert pool，再让各 token 在 pool 内 routing：

```text
document identity
→ shared candidate expert pool
→ token-level top-k inside the pool
→ global load-balance signal
→ domain validation selects a versioned deployment subset
```

这样得到的 modularity 是 objective、data boundary 与 deployment selector 共同塑造的结果，不是对 router
可视化后的命名。它可以减少已知窄域的 resident experts，却新增 selector dataset bias、subset staleness、
global-balance collective、未知 domain fallback 和逐层 expert-list versioning。通用混合流量、domain 不稳定或
selector evidence 不足时，完整 standard MoE 仍是更稳妥的旧方案。EMO 的作者实验只在其 architecture-matched
checkpoint、corpus、task 与 validation contract 下支持“小 expert subset 可以保留更多任务表现”，不证明
experts 已成为 faithful capability modules，也不证明 latency 会随参数子集同比下降。

模态相关的路由也可以面向设备组形成，而不先把 token 硬分成真 text 或真 image。一条受限多模态分支用 attention 与 residual norm 传播模态比例代理，或以 Gaussian EMA 估计代理，再按 expert 的近期 text 偏好排序分组，以跨组 mutual information 与组内负载约束共同训练。[必要软/硬代理及分组对照](https://arxiv.org/html/2604.23996v1)中，更高的硬模态 specialization 指标仍可伴质量下降，不能把代理分离当语义真值；分组后的部署去重也不改变 expert 的数学贡献。统计、排序、训练与设备通信都付费，作者同步 baseline 对异步新路径的时延差同时包含 placement、去重和 overlap，不可全归 MI。模态代理、设备映射或质量失配时，保留原 router、固定 placement 与普通 balance，分别验质量和真实执行负载，不由 specialization 自签吞吐或无损。<!-- source-family:SF-2026-ARXIV-2604-23996 -->

### Routing Overlap 也限定 Post-training 的参数更新域

可部署子集与可安全更新子集不是同一个问题。即使没有改变原 objective，也可以先按目标语言、层级和任务记录 expert 的经验激活频次，再依据语言specificity ratio、共享频次的变异系数与绝对频次选择更新域：浅深层较独有的 routes 与中层共享 routes，应承担不同的更新预算，再冻结未选 experts 与 router。此时 selector 只提出待更新域；“偏向某语言”并不赋予 expert 独占该语言能力的语义身份。<!-- source-family:SF-2026-ARXIV-2604-03592 -->

只有 router 固定、非目标语言实际走到的支持集与更新域不相交等条件成立时，才可推导对应路径未被改写；现实 overlap 和输入漂移会破坏这个前提。减少待更新参数可以节省 gradient/optimizer state，却不消除全模型常驻和 activation 成本，也增加 profile 偏差与他语回归测试。作者 multilingual MoE 的个别目标语言劣于 Top-K，剪除其余 experts 更会损伤其他语言；overlap 不稳、共享能力重要或新域未被校准时，应扩大更新域、回退普通 SFT/adapter，而不是把低 routing 频次视作无影响证明。

更新域的层级位置也不是固定语言属性。一个英语为主的MoE经多语持续预训练后，可在早中层变得更共享、语言差异主要留在末层；此时可按高资源anchor语言的激活差提出末层specific experts，再加入跨语高频shared experts，并共同更新相应router。[受限低资源适配](https://arxiv.org/html/2605.29714v1#S4)说明这不同于上面的冻结router分支：路径支持会随router学习改变，不能继承不相交支持下的行为保持条件，也不由vocabulary overlap识别唯一语言机制。阈值过严可能无专家可选，shared数量增加也有分项反退，全量更新仍可有更高目标质量；训练参数少不等完整前向、驻留与profile免费，异设备规模的walltime更不能直接换算成统一FLOPs收益。应共同冻结base/CPT人口、层、anchor、选择阈值及router更新范围，另验目标语与保留语；profile或质量失配时重新发现更新域，或回到固定router、普通adapter/全量SFT，不把末层语言差异写成所有MoE的永久模块边界。<!-- source-family:SF-2026-ARXIV-2605-29714 -->

记录 routing profile 还可以服务于另一条不改参数的分支：当约束是不做 post-training、只调整当前目标语言的推理路径时，先按语言与层统计 expert 选择频次，再对中层候选 experts 的 router logits 施加由该 profile、原 logit 幅度与 steering strength 调节的 bias，保留浅层与深层原 routing。这与前面的更新域选择不同：一个改变哪些参数学习，另一个改变当前 token 访问哪些既有容量。Profile 只是经验关联；高频不证明 expert 拥有该语言语义，中层共享也不授予唯一内部因果解释。<!-- source-family:SF-2026-ARXIV-2601-14050 -->

这条路径新增离线语言 profile、层与 steering-source 选择、强度校准和他语回归检查。[单模型的受限干预](https://arxiv.org/html/2601.14050v1)在 Qwen3-30B-A3B、选定语言及 PolyMath 子集上呈现 source/目标语言相关的收益，逐语言并非全为正值；把 steering 移到浅深层反而退步。语言近邻、输入分布或层级改变后不能继承原校准，也不能把离线任务分数换算成 latency/SLO 保证；缺对应验证时，保留原 router，或在确有训练预算时回到前述受控更新域，而不是让 routing 频率直接决定能力身份。

### 适配、编辑与扩容都可能改变后续 Router 的输入

路由画像可以提出参数更新域，却不自动隔离更新的传播：一层 expert 改写 residual 后，后层即使参数冻结，也会消费新输入。下面依次区分路由与专家共同适配、近似保留旧输入响应，以及新增候选专家；三者都必须把旧任务回归与当前质量一起验收。

若要扩大可承担安全行为的路径，训练还可把专家更新域与路由目标分开后配对：从安全/一般输入的经验使用排序提出适配代价，以原 activation prior 约束的重分配选择待更新专家；安全流让 router 接近重分配后的软目标，一般流则约束它接近冻结 reference 的原分布。[MESA 的有限对照](https://arxiv.org/html/2606.00651v1#S4)支持这条选择与路由共同适配的分支，却不把高频、shoulder 排名或代价曲线变成专家语义真值、普遍曲率定律或最优更新集合。只改 router 不自动产生安全能力，保留一般流目标也不保证旧函数不变；部分安全和效用切片仍会反退，mask 韧性与零观测攻击成功都不授全面防护。统计、参考前向、求解、专家/路由训练和独立回归全计费，Top-k 数未变也须另验负载与实际执行费。数据、分配或安全/效用验收失配时，保留原 router、已验证的局部或普通对齐与输出/动作门禁，不由路由更分散批准发布。<!-- source-family:SF-2026-ARXIV-2606-00651 -->

跨语言迁移还可把原模型在高资源语言上的路由作为训练参照，而不只对齐输出或 hidden 表示：先筛选回答正确的 anchor，把问题与完整推理回答翻译到目标语言，离线保存各选定中层在非 padding token 上平均的 dense gate 概率，再以 JS 约束目标语言的同类序列 profile，同时保留任务与负载目标。[受限多语对照](https://arxiv.org/html/2606.25821v1#S3)提出的是内容配对下的路由先验；答案筛选不认证整条推理或翻译等价，序列平均接近也不保证逐 token、Top-k 集合或专家功能相同。浅深层、anchor 与翻译支持会改变适用域，强行全层对齐还可伤害语言特征；有限任务有相对普通微调的分项及整组反退，不能由均值或较低 JS 授无损迁移。应另验每语任务、原语言、负载与完整费用，anchor 生成/筛选、翻译、离线前向与 profile 驻留、训练及回归均计费；内容等价、质量或净预算不合时，保留普通多语微调、原 router 与独立语种验收，不由高资源参照批准唯一语义路径或文化无偏。
<!-- source-family:SF-2026-ARXIV-2606-25821 -->

从探测转向编辑时，冻结 router 参数仍不等于保留原路由：某层 expert 的 down-projection 输出改变后，后续层 router 消费的 hidden input 也会改变。一条有限 preservation 分支先收集应保留的 expert 输入，将更新投影到这些 keys 协方差的低特征值子空间，再按固定 gate 权重联合拟合多个 active experts 的输出；block coordinate 更新处理它们在同一 token 输出上的耦合，而非让每个 expert 独立取得全部目标变化。只有固定 features/gates 下的**精确 nullspace**满足更新乘 preservation keys 为零；阈值选择的 near-null 子空间只是近似约束，未采到的输入与 Top-k membership 变化仍需另验。<!-- source-family:SF-2026-ARXIV-2602-10965 -->

协方差采集、投影、缓存与局部线性求解把一部分成本前移，但不让路由稳定成为免费或全局保证。[MoEEdit 的受限对照](https://arxiv.org/html/2602.10965v1)有同方法去 projection 的局部支持，也有编辑层范围不一致的跨方法混杂、泛化指标退步及非零 routing KL；小扰动 softmax 分析略去 Top-k，不能替代离散边界验收。保留人口、regularization、编辑层与 preprocessing 成本应进入同一 artifact identity；路由或保留任务回归失败时，恢复未编辑 reference、原 router 与独立质量检查，而不是凭参数冻结自授输入不变。

保留旧 experts 和旧 router 参数，也不能让扩容后的旧函数自动保持。新增专家带来新的 logits，改变 Top-K 候选集合和归一化人口；旧 expert 的输入还可能随先前层的路由变化而变化。持续适配可以先区分旧/新 expert 组的相对倾向，只让明确偏新组的 token 学习新路由，把含糊或偏旧的 token 留给旧组，再辅助约束两组分离与新组利用。这里的“旧”“新”是当期 router score 的训练分类，不是 token 知识年龄或独立语义真值。

`arXiv:2603.27481v1` §3–4 的有限动态 LoRA-expert 对照支持这种训练分工，但部署不保留训练 mask，宽含糊阈值又会牺牲新任务学习。Absolute-logit 相对差不等概率置信度，masked 与未masked population 的辅助目标也不能混拼成统一配方；冻结或高总体 BWT 更不认证每个旧任务精确保留。新增 expert/logit 状态、mask与正则、训练/阈值回归及部署选择费用都要记录；任务分组、路由身份或新旧质量失配时，保留固定 pool、task-specific router、replay 或冻结独立 adapter，不由参数隔离批准长期无遗忘。<!-- source-family:SF-2026-ARXIV-2603-27481 -->

### 长尾 Expert 低频不等于无知识

在 MoE SFT 中，先问低频专家究竟缺哪种反馈。如果它一整批都没入选，给全局均衡项加权可以推动路由概率变化，不能倒过来给它补上这一批的任务梯度。若让所有专家都参加前向混合，才给每个专家留下反传通路，但极小的门权仍可能让梯度很弱。两种做法都容易实现，也都可能干扰任务路由；反过来，按频率直接剪掉长尾专家，又会把“少被调用”误当成“没有贡献”。

训练与推理也可以采用不同的执行约束。[DS-MoE](https://arxiv.org/html/2404.05567v1#S3.SS2)训练时为每个 token 计算并软加权所有专家，保留各专家输出到反向；辅助目标同时鼓励单个 token 的权重集中、整批 token 的平均权重分散。推理时才保留 Top-k 或过阈值的专家。后者的实际 k 可变，须另验打包和负载；软权重集中也不保证硬截断后输出不变。密集训练仍有计算和中间态成本，有限作者对照不证明任意旧 checkpoint 可直接剪枝。训练预算或部署回归不合时，训练与推理统一用已验证的稀疏路由仍合理。<!-- source-family:SF-2024-ARXIV-2404-05567 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2604-23036:start -->
一个实验性分支以 bias-driven routing 让任务相关 expert 保持活跃、让部分长尾 expert 稀疏化，同时增加 always-active gated condenser path，为否则可能 gradient-starved 的信息提供持续可训练通道。Router bias、sparse experts 与 condenser 分别拥有 route proposal、条件容量和共享巩固路径；它避免强制所有 expert 均匀，却新增 condenser bottleneck、route bias drift 与额外常驻计算。完整 load balancing 在 workload 多样、expert utilization 是主要瓶颈时仍合理；没有证据证明长尾信息可迁移或 condenser 稳定时，应保留原 experts 并回退现有 SFT。作者实验限于 GPT-OSS/DeepSeek MoE、选定数据与 8×H100，不给出通用 router optimum。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-23036:end -->

### 知识 Expert 必须与 Backbone State 分开版本化

RAG 把知识留在外部，易于更新和引用；普通微调把知识写入共享参数，运行路径短，却会让更新、撤销和冲突处理牵动整个模型。[一种折中方案](https://arxiv.org/html/2606.14243v1)按知识单元训练独立的轻量参数增量。当前步的不确定性超过阈值时，用任务输入和触发位置之前的前缀做 BM25 检索，选出关联文本匹配的专家，把它们的**参数增量**临时加到冻结主干的末层 FFN，直到下一次触发。这与加权平均多个非线性专家的输出不同。触发信号不是真假判定，更新知识还要维护文本索引、专家版本与撤销记录。

为什么改在末层？同一已提交前缀下，每层的 K/V 都在该层 Attention 中产生，而最后一个 FFN 位于最后一次 Attention 之后。只换这里的参数，不会改写形成已有 K/V 的输入，所以可以复用这段历史的主干缓存，却要用新参数重算受影响的输出。如果把注入点前移一层，最后一层的 K/V 就可能不同；即使只改末层，下一步选出的 token 一旦分叉，也不能拿原轨迹的后缀续算。

这种解耦降低高频知识更新对 backbone 的干扰，却限制了知识参与深层推理的机会，并增加 expert/router 生命周期与冲突仲裁。需要可引用出处、细粒度权限或频繁更正时，RAG 仍是主路径；需要广泛重塑表征时，专门 fine-tuning 更合适。小模型和有限 corpus 上的实验不能证明末层注入普遍优于这些旧方案。

<!-- semantic-body-binding:SF-2026-ARXIV-2606.14243 -->

## 执行约束：把已选路径变成可部署的工作集

到这里，模型已定义谁可被调用、如何训练和如何组合；runtime 还要回答这些路径能否在当前设备、显存与拓扑下执行。以下按执行形状、通信图、权重驻留和批次复用展开。保持已选路径的优化与改变模型函数的分支必须分别验收，不能把局部负载代理当作端到端收益。

### 极稀疏路由也要产生可执行形状

当 `E` 很大而 `k` 仍很小时，平衡问题还会从平均 loss 扩展到 executable shape。
若每个 expert 的 token count 在 critical path 上持续变化，runtime 可能需要动态
allocation、host synchronization 或大量 padding；这些成本会抵消稀疏计算收益。
因此有些模型会在训练时把 router balancing 与静态 dispatch shape 联合设计。

Kimi K3 报告中的极稀疏 MoE 是这一原则的版本化案例：作者把 quantile-based balancing、
固定 expert-parallel shape 与无 host synchronization 的关键路径放在同一设计中。
该案例不能外推为通用最优 router，也不能用厂商 benchmark 证明其他实现失败；它提供的
长期认识是，**routing objective 不只塑造模型质量，也塑造 communication shape、kernel
batch 与可预测性。**这是模型机制与训练 runtime 的 `Layering / Dependency`，不是
用系统技巧替代 load-balancing objective。

### 前向准入与反向保留改变的是不同贡献

基础 capacity 给定一轮可处理的工作量，但“少执行”可以发生在两个不同位置：前向之前删 assignment 会改变该 token 的混合输出，前向之后只保留部分 backward pairs 则改变训练更新。两者都不能仅凭固定的名义 Top-k 认作原计算不变。

Capacity admission 也可以放在 token-side Top-K 之后：先保留 router 的候选选择，再由每个 expert 按 token affinity、阈值和 microbatch 容量筛选 assignments；strict 分支清零被拒贡献，reroute 分支则尝试仍有容量且满足阈值的其他 expert，shared experts 与 token 本身的序列/loss 位置不随之删除。因而“Top-K 不变”不能解释为实际 expert 贡献集合或梯度不变。[CIPHER-MoE 的受限训练对照](https://arxiv.org/html/2610.05744v1#S3)支持这一执行分支，但其条件保留定理及固定 expert-output 的局部界不保证整个训练无损；strict 有任务与平均质量反退，V4-Pro 原 baseline OOM 也不能生成有限加速倍数。Affinity 排序、过滤/重路由、辅助 loss 和通信都需计费，capacity、训练人口及 quality regression 随模型绑定；失败时保留原路由、更宽容量或经核的固定分支，不由负载变平签发质量保持。<!-- source-family:SF-2026-ARXIV-2610-05744 -->

训练中还有一条不同于前向丢弃的容量分支：保留完整 routed forward，先按 replica、saved state 和 buffer 预算固定各 expert 的反向保留额度，再等 incoming gradient 到达后选择填入额度的 token–expert pairs。[LRMoE 的受限设计](https://arxiv.org/html/2610.37720v1#S3)以路由权重、输入激活与上游梯度的平方范数乘积估计指定线性投影的孤立梯度贡献；它不改变已完成的前向选择，却确实省略部分反向贡献。固定额度和等 row 成本下的局部排序，不等于最小化含交叉项的完整共享梯度误差，更不保证未来 loss 或质量不变。

省略必须变成较小的物理工作集：按同一 pair identity 压紧梯度和 saved state，缩小 All-to-All payload 与 grouped GEMM，而不是只在原形状填零；scatter 回稠密布局也没有恢复被删梯度。保留 pair 只能去同 logical expert、相同 parameter version 且能取得匹配 forward state 的实例，副本梯度合回 owner 后单一更新，无可行完整前向计划就拒绝准入。评分、压紧、复制与重路由都有成本，较强省略还可能需要更多训练 steps；作者 target-loss 比较只累计 MoE 层时间，不能签为全模型端到端加速。质量、状态或资源约束失配时，保留完整 backward、原 placement 或更宽容量，而不是用“前向未变”批准同一训练语义。<!-- source-family:SF-2026-ARXIV-2610-37720 -->

### 保持依赖的 Kernel 融合与改变依赖的架构分支

训练路径还会把 activation、transpose、quantization 与 backward derivative 暴露在每个 expert GEMM 周围。
逐算子实现最易调试和移植，却会让中间 BF16 tensor 反复往返 HBM，并让动态 token count 触发 host
synchronization。一个更深的 execution branch 把 activation/scale/clamp、quantize/transpose 或 dActivation
放进 grouped GEMM epilogue，并用 device-side dynamic scheduling 避免 host 读取每个 `M_e`；同时故意限制
kernel occupancy，为 Expert Parallel collective 留出 SM headroom：

```text
router-owned token/expert assignment
→ grouped dynamic expert shapes
→ fused epilogue and graphable device schedule
→ explicit SM margin for communication overlap
```

Fusion 获得较少 HBM traffic 与 graph capture 机会，却绑定 weight layout、dtype/support matrix、compile cache、
expert-shape heuristic 和 correctness matrix。占满 SM 也未必最佳，headroom 又可能在通信很少时浪费算力。
NVIDIA 2026 的 SM100 fused-kernel 材料只支持这一机制边界，不证明其厂商端到端百分比由单一 fusion 导致。
Unfused/composable path 在非目标硬件、稀有 shape、数值诊断或 portability 优先时仍合理。

同一route内还可先决定backward究竟需要保留什么，而不是缓存每份gather后的expert输入与down-projection输出：保原输入、up-projection中间态和routing metadata，把gather并入HBM读取，并在梯度epilogue重写所需中间计算，避免随调用数增长的重复缓存；临时输出仍可能materialize，“最小缓存”只在给定计算图与不额外GEMM重算的条件下成立。[SonicMoE的受限分支](https://arxiv.org/html/2512.14080v1#S3)另把每expert token数向邻近GEMM tile倍数取整以减少padding，但这会添/删原route，不保持每token原K，必须与保持route的缓存/fusion优化分开验收。TR训练后换TC评价是另一consumer，小microbatch/少于数个tile的专家负载仍可退；不能把单层shape或不含router/stream-bubble的kernel吞吐当完整训练净速。原预训、所有路由/metadata、临时驻留、通信与独立质量/峰值回归均付费，硬件、shape或路由支持不合时保普通TC、padding及未融合路径，不由tile对齐批准checkpoint等价或服务SLO。<!-- source-family:SF-2025-ARXIV-2512-14080 -->

另一条分支不是在同一函数内重排执行，而是主动改变模型依赖：让 dispatch 使用前层完整 state、后续 attention 先消费尚未包含部分 expert 输出的 activation，再把迟到项接回 residual。最终补齐所有加项不等于恢复原来的非线性函数，因此这种重叠必须作为新架构训练，分别验收质量与系统收益，不能直接对原 checkpoint 宣称免费等价重排；无法承担重训与质量复验时，仍应选择上述保持原依赖的执行优化。

[ScMoE 的具体做法](https://arxiv.org/html/2404.05019v1#S3)是让本层 attention 的输出仍由本地 dense MLP 消费，而 top-1 router **与被选 expert** 都读前一层的 attention 表示。若只提前 route id，expert 仍等本层输入，发不出 token；把 expert 输入也接到前一层，异步 All-to-All 才能提前，与本层计算重叠，并在相加时等待返回。这里可交叠的是通信与计算，不是两路计算必定同时占用同一设备；本地 dense MLP、交叠不足及汇合等待都要计入。作者对照支持特定模型和互联上的可行性，不证明仅换互联就能复现收益，更不是在线服务的尾时延保证。<!-- source-family:SF-2024-ARXIV-2404-05019 -->

### 改写通信图需要显式模型身份

标准 Expert Parallelism 让全局 router 把 token 发往任意 expert，表达自由但会形成跨全部设备的 all-to-all。若模型结构
允许把 expert 与 KV heads 重组为若干相对独立的 group，通信图可以改写为组内 all-to-all，再用组间 all-reduce 合并
必要的共享结果。这里的收益来自**重新参数化模型**，不是 runtime 在不改变语义的情况下少发消息；group membership、
head/expert layout 与 checkpoint 都成为模型身份。

局部化 dispatch 可降低全局交换压力，却新增组间 reduction、容量碎片和训练/迁移成本；单设备没有通信收益，错误分组
还会限制 token 能访问的容量。现有 exact-v1 只支持作者拓扑和模型下的通信与质量结果，不证明它可直接替换任意既有
MoE checkpoint。已有模型不可重训、规模较小或全局带宽充足时，标准全局 all-to-all 仍成立；第 49 章只接手冻结通信图
的 kernel/collective lowering。<!-- source-family:SF-2026-ARXIV-2605-06206 -->

### Topology-conditioned Multicast 是 Dispatch 的替代分支

在 direct-connect fabric 上，MoE dispatch 不一定要让 source 分别向每个 selected expert 发送完整 activation。若 selected experts 可作为受控 relay，可以建立 source-rooted multicast tree，并在反向 combine tree 上做 partial reduction；这样用多跳与 relay state 换取 source-link congestion。

Router 仍只拥有 token→expert 语义，tree/weight catalog 属于 topology-aware runtime。该分支新增 relay ordering、fault recovery、deadlock 与 topology epoch；强交换网络、小 fanout、故障频繁或 ordering 难验证时，普通 unicast/All-to-All 仍更合理。训练侧 transport/runtime 细节回到第 36 章。

### Router 选择 Expert，Placement 决定这次选择能否低成本执行

标准 Expert Parallel 先固定每个 expert 的设备位置，再让 router 产生 token assignments。它简单、稳定，
但热点 expert 或跨慢链路 dispatch 会把模型层的 balance objective 变成 runtime straggler。只复制热门
experts 可以缓解排队，却会产生 replica capacity、参数同步、optimizer migration 与 placement 决策。

一种更明确的分层是：router 继续拥有 token→expert choice，placement controller 根据 expert demand、
device capacity 与 topology cost 决定 replica→device mapping，并用 repair step 把连续优化结果变成离散可执行布局：

```text
router-owned token / expert demand
→ capacity and topology-aware replica plan
→ discrete placement repair
→ executable dispatch
→ observed load feeds the next placement epoch
```

回到负载 `[8,4,3,1]`，假设全部保留、两张卡各放两位同宽专家、不做副本，8 个输入都来自甲卡。把前两位放在甲卡，设备分别处理 `12/4` 行；换成第一、四位在甲卡，就变成 `9/7` 行。最忙的卡少算了 3 行，可是逐指派发完整向量时，送往乙卡的行数反从 4 增到 7，返回也一样。若等待主要来自慢链路，第二个布局未必赢。应在同一份路由记录上比较最慢设备用时、链路字节和实际重叠；改放置也不能解决每个逻辑专家只许接 5 行的准入限制。

这不是用 placement 修复错误 router。Replica plan 必须绑定 checkpoint、expert revision、parallel group、
fabric topology 与生效 epoch；迁移期间还要处理 optimizer/checkpoint 一致性、双写或 quiescence。TAOT 的
4×8 A800、Qwen3-30B-A3B 实验只支持 topology-aware replica placement 在该 contract 下可行，未覆盖故障恢复、
多租户或 optimizer migration。固定 placement 在 workload 稳定、迁移昂贵或规模较小时仍是正确旧分支。

训练分布上的均衡和常见流量的 demand trace，还不能保证用户可选择的输入都均衡。重复片段可让许多 token 选择少数 experts；若这些专家同卡，热点就会叠加。将它们分散到不同设备有时能恢复平衡，但单个专家的负载就可能超过每台设备的平均值。因此 worst-case 输入检查应同时冻结 router、top-k、expert-to-device mapping 与 placement epoch，分开记录 expert concentration、device load 和实际执行延迟；不能用一个静态负载上界代替端到端测量。<!-- source-family:SF-2026-ARXIV-2512-23995 -->

这增加输入分布扫描与 placement 重验成本，也不能穷尽恶意输入。受测 router 模拟、本地 MoE kernel 和远程 API 的 TTFT 是三种不同证据：远程延迟还受网络、缓存及 provider 路径影响，不足识别隐藏模型是否为 MoE 或采用多少 EP 设备。更分散的 placement、在线负载重平衡或异常输入筛查都需另验质量、误拒与响应窗口，不从模拟覆盖率签发防御保证；低风险稳定流量仍可采用原均衡与固定布局，出现分布漂移再重开受影响 epoch。

多任务流量还会让全局平均的共激活图隐藏条件结构：可先按已知 task family 分别统计 expert 使用与同 token 共激活，用相对其他 family 的优势得到软偏好，再按两端偏好的一致程度重权原有共激活边，离线分组并修复 primary 容量。这不是给专家授语义身份、硬分任务，也不改变 router 选择；没有共激活证据的边不能仅因标签相近就新造。共享热点的少量副本与近期负载 guard 是另一项运行取舍：[有限对照](https://arxiv.org/html/2606.01007v1#S4.SS4)中去掉 guard 虽使通信代理更低，却加重最热设备的派发负载。校准人口、task 划分、图与 placement epoch 应绑定，统计/规划、搬迁、副本驻留和选择都付费；primary 专家数容量不自动覆盖额外副本内存，guard 无可行候选时回全候选也不保证无超载。Hop 代理与派发 Jain 不等实测带宽、排队或端到端时延；新任务、漂移或完整费用不合时，保留原布局、全局共激活规划与经核的负载均衡，不由已测任务比例变化批准普遍鲁棒部署。<!-- source-family:SF-2026-ARXIV-2606-01007 -->

即使相邻层的 expert 已放在同一设备，如果 Attention 所需的上下文只在原 rank，本层处理后的 token 仍须返回。[ExFlow v1](https://arxiv.org/html/2401.08383v1#S4.SS1)在数据并行组内先共享已有上下文，再在每轮边界用 AllGather 同步新生成的 token；各 rank 仍负责自己持有的请求，但正在处理该 token 的 rank 可以就地执行 Attention。这样以组内上下文复制和每轮同步换取每个 MoE 层少一次返原 rank 的 All-to-All，派发仍需通信。若上下文驻留或同步成本抵消收益，保留原来的派发与返回路径。<!-- source-family:SF-2024-ARXIV-2401-08383 -->

跨层转移和同 token 共激活之外，还可把同一请求的 prefill 路由画像作为 decode 初期的缓存先验：此时新生成 token 很少，不能只依赖已经积累的 decode 热度。相邻层与相邻 token 的条件选择也有不同复用跨度，前者更近、后者要跨越整轮网络；可分别检验快层缓存与较大本地内存是否值得消费这些画像，而不是把所有相关性压成一个全局热度。[有限三模型画像](https://arxiv.org/html/2510.05497v1#S3)支持这种分工，不保证下一 token 必选某个 expert，更不允许 predictor 改写已验 router。热图采集、状态传递、预测、额外副本与搬迁都付费，profile 必须绑定模型、层、请求阶段及实际 workload；共激活 experts 拆开放置也会增加跨设备通信，收益仍取决 topology 和 batch。原模拟只评 decode 的 MoE 层，减 hop 后负载均衡仍会成为瓶颈，不能推出现有 GPU 的端到端倍速或 SLO。画像漂移、内存不足或净费用不合时，保留固定 placement、按实际访问缓存与原 dispatch，不从相关性批准必命中预取。
<!-- source-family:SF-2025-ARXIV-2510-05497 -->

缓存价值还可能由同一次Top-K调用的expert组合决定，而不是各expert热度的独立加总。[一个受限分布式缓存模型](https://arxiv.org/html/2507.06567v1#S3)让router先固定同层调用集合，再由本地、邻近edge与cloud的placement决定activation如何转发和返回；多个expert若共享一次节点访问或固定通信开销，新增其中一个的边际收益就会随其他成员所在位置改变。于是Top1缓存下成立的递减收益/greedy依据不能自动推广到任意TopK组合，也不意味着所有TopK实例都必然失败。这一分支假设低负载、不计多用户计算争用，并用固定链路/计算代价与历史共激活概率评价，不能从模拟平均时延收益推出真实端到端latency或隐私。规划、统计、权重迁移/版本同步、activation往返和排队均须另计，topology或group分布漂移后重估；组合画像不可靠、规划费用过高或全驻留更合算时，保留固定placement、独立热度策略或原dispatch，不让cache controller改变已验router语义。
<!-- source-family:SF-2025-ARXIV-2507-06567 -->

若缓存状态反过来影响expert选择，系统就跨过了“保持router、只优化执行”的边界：对驻留候选加偏好、再按原rank或驻留资格保留部分集合，会改变原模型计算；继续使用原logit给权重也不恢复原Top-K函数。[CECAR的受限分支](https://arxiv.org/html/2611.20119v1#S4)因此须将选择、裁剪、缓存与搬运一起作为新路径验收，而不能作为精确cache优化。保留条件仍可能留下uncached expert，不能推免SSD读取；频率/recency的学习器也引入训练人口与缓存大小依赖。全VRAM中模拟cache身份测质量，与受host页缓存约束的桌面SSD实测decode速度，是两份证据，不可拼成手机或同人口端到端收益。全部scorer训练/查询、selection/pruning、expert搬运和原模型质量/实际I/O回归均计费；语义漂移、batch或净质量不合时，保原router、按实际访问缓存与原dispatch，不由命中率或局部token速率批准无损和生产SLO。<!-- source-family:SF-2026-ARXIV-2611-20119 -->

### 固定显存下，副本数量与精度预算必须联合选择

固定显存预算还会限制“复制热点 expert”这条路径：若所有原件保持同一精度，新增副本可能根本放不下。一个受限的
replicate-and-quantize 分支先在 calibration set 上分开 load 与 importance，再复制 heavy-hitter experts，并量化副本
及低重要度原件以守住原 memory envelope。这里 frequency 只决定容量压力，不能独自代表语义重要度：

```text
router trace + per-expert load
+ quality sensitivity under a frozen calibration identity
→ choose replicas and precision per expert
→ validate memory, load and quality together
→ publish one placement / precision epoch
```

Router 不变，placement owner 持有 replica mapping，quantization artifact 持有每个 expert 的 format/scale，runtime 按同一
epoch dispatch。它用 calibration、量化误差和更复杂的 artifact 组合换并行容量；traffic/importance drift、错误 scale、
副本版本不一致或热点迁移都可能同时破坏质量与平衡。显存充足、热点不稳定、质量回归不可接受时，应只重排、不量化
或回退单副本。exact-v1 的作者结果只支持所测 sparse MoE 与 calibration contract，不证明 ±0.6% 一类结果跨模型成立。

<!-- source-family:SF-2026-ARXIV-2602-19938 -->

若压缩对象不是副本的位宽，而是 expert 权重的低秩表示，预算还要决定每组保留多少 rank。一条受限分支把 experts 按校准 routing frequency 分组，共享低秩 basis，再用归一化频率与奇异值谱的 effective rank 共同提出组内 rank 分配：频率反映这组被读取的机会，谱反映其权重的可压缩结构，二者都不是质量重要度真值。较小组保留最低 rank，稀疏 one-hot 投影则把未被低秩近似解释的残差映入较小 latent 空间，再以可训练残差修正权重。这与前面的 replica/precision 选择共存，改变的是参数表示，而不改变 router 的 token 选择语义。

分组、校准人口、rank 与残差预算须一同绑定 artifact；残差本身占用参数预算，最低 rank 的取整规则也不能直接证明总预算精确守恒。投影列归一后在 latent 空间满足正交条件，不代表任意全维残差或任务语义无损。[受限原始证据](https://arxiv.org/html/2602.09316v1)只压 expert up/gate，校准集、压缩率及权重融合系数会改变质量，部分任务与更激进工作点仍退步；未给端到端部署吞吐。因此 rank/frequency 是 compression proposal，仍需与统一 rank、单信号分配及原权重在同一任务切片比较；预算宽裕、组内结构不共享或长尾回归时，保留独立权重、统一 rank 或原精度路径。<!-- source-family:SF-2026-ARXIV-2602-09316 -->

压缩还可以同时沿组间共享rank与expert内部neuron宽度分配预算，而不永久合并router的expert坐标。先用原模型校准输入与输出的二阶统计，把重构误差较相容的experts分入等大小组：每组共享输入/输出投影，各expert保留自己的中间映射和GLU对应neuron切片。这样，组rank决定共享子空间容量，保留neuron数决定expert内部容量；同样的参数压缩率可能来自不同组合。[受限双轴分支](https://arxiv.org/html/2610.32009v1)按hidden leverage选择neuron，再拟合投影；up侧因各expert输入统计不同只用组级surrogate估共享基，down侧的特征分解最优也只针对裁宽度前的局部重构目标，后续Nyström补全与非线性组合仍是近似，不认证完整expert函数无损。

预算必须同时向共享投影与expert-specific矩阵收费，固定宽度后才分rank，离散取整后的实际参数量也应随artifact发布；按频率给宽度或把秩误差当任务价值，都不能替这份重构与质量证据。校准长尾不足时用组统计/随机补样是fallback，不是原expert行为已覆盖。作者受测Qwen/DeepSeek的强压缩点有质量收益，但Mixtral较激进点仍落后其他压缩分支，分组更多也增加执行成本；吞吐表未闭完整长度/batch/并发等服务条件，不能从少参数或比较压缩实现的倍率批准同质量Serving提速。统计采集、分组重启、谱分解、双轴搜索、重建与全部任务回归均计费；组内结构不相容、宽度或rank受限、稀有任务退化或执行费不合时，保留独立权重、单轴压缩、较温和预算与原router。<!-- source-family:SF-2026-ARXIV-2610-32009 -->

压缩 artifact 还可以合并 expert 参数，而不只是减少其rank或裁 runtime routes。一条[受限 merge 分支](https://arxiv.org/html/2604.04356v1#S4)以routing加权的activation与weights共同匹配神经元permutation，保护clustercentroids后吸收较低saliency的experts；前层改变后，再重算后层calibration，避免把旧统计当当前输入。被合并expert的参数信息不等原function无损保留，routerfrequency也不认证稀有任务重要度；calibration mix会改变MC/生成前沿，许多singleton保留了不能安全合并的分支。匹配、逐层重校准、重建artifact与完整任务回归均付费，不代表runtime自动少算或最优全模型压缩。长尾、对齐或质量失配时，保留独立experts、较温和rank/precision压缩与原router，不让平均activation批准删除能力。<!-- source-family:SF-2026-ARXIV-2604-04356 -->

静态合并时也要区分 router 的逻辑 ID 和物理权重：若 ID 7、11 都指向同一组新权重，驻留的独立权重少了一份，原路由头仍可以输出这两个位置，派发不因此自动变少。[M-SMoE 的受限实例](https://arxiv.org/html/2310.01334v1#A1.SS2)在离线对齐专家并按校准路由合并，再让原 router 的组内 ID 共用代表专家；作者在 Switch / SQuAD 的 BF16 对照中，合并前后延迟接近。要进一步减少路由或派发工作，必须另改相应控制路径并重新验收质量和执行成本；在合并后加低秩与结构稀疏残差压缩，是可独立比较的第二步。<!-- source-family:SF-2023-ARXIV-2310-01334 -->

若合并权重还要随在线任务混合变化，静态校准就延伸为“提出候选—物化合并模型—取得反馈—更新下一次选择”的循环，而不是给每个token多加一条router。[一条受限在线分支](https://arxiv.org/html/2509.19781v1)用任务比例加权各任务reward，在连续权重空间的树区域内取候选，再用Top-B保留与归一化限制参与的experts；不知道当前task标签仍需要可用的分布估计和可信反馈，accuracy也不会自动免除真值成本。这里必须绑定实际执行的权重与反馈所属区域：例如区域[0.4,0.6]²内的(0.5,0.5)，Top-1归一后成为区域外的(1,0)，投影前可行不等执行后仍属同一leaf，不能直接沿用该leaf的计数和置信解释。原文打印的归一假设与regret推导也未闭合，因此这里只采用这项执行点/反馈身份边界，不把bandit标签当最优或长期稳定证明。任务分布估计、候选搜索与预测器更新、权重物化/驻留、必要正规化微调和新旧任务回归均计费；反馈不足、分布漂移或净质量/费用不合时，保留静态合并、原router与独立experts，不用平均收益批准未经验收的动态合并。

<!-- source-family:SF-2025-ARXIV-2509-19781 -->

若整个expert并不相容，复用单位还可以缩到内部神经元片段：把GLU中对应的gate/up行与down列作为一组，在校准路由统计选出保留者后，只将被删expert中局部结构相近的片段交给合适的接收者，再聚类成受预算限制的新expert。[一条受限重组分支](https://arxiv.org/html/2509.10377v1#S3)允许不同片段走不同接收者、拒绝不相合部分，而不是强迫整expert平均；但参数cosine只提出结构匹配，不认证同功能、独立语义或原路由响应。片段权重归一化与非线性组合也不保原函数，局部对照中全复用并非最好、激进删除仍明显损质量，不能由免再训练授无损压缩。路由校准、匹配/阈值、聚类重建与新旧任务回归均付费，权重驻留减少和少量并发计时也不批准同质量服务SLO；长尾能力、相容性或总费用不合格时，保留独立experts、更温和的压缩与原router，不用参数相近替代消费者验收。

<!-- source-family:SF-2025-ARXIV-2509-10377 -->

### 裁剪 Expert 后，剩余贡献的尺度与覆盖仍须验收

精度与低秩压缩保留了一份近似参数；删除完整 expert 则进一步改变可访问的函数集合。该选择需要同时回答删谁、谁来补以及原 gate 如何解释补后的输出，而不能只把存储减少当作无损执行优化。

稀疏checkpoint继续剪整expert时，必须把“删哪些slot”与“被删slot由谁替代”拆开。固定pruning mask后，可在原位置放零、常量、经输入校准的低秩预测或幸存expert代理；这些选择即使保留相同Top-k，也未必保留原混合函数。尤其原router未对被选gate重新归一时，删除后再softmax会放大幸存贡献；原router本来归一时，直接丢弃又会改变总尺度。应绑定原gate law、被删质量、replacement及是否renormalize，先用相同mask/Top-k的交叉控制检查贡献尺度，再比较mask选择，不能把所有变化记为“专家减少”的收益。[受限替换对照](https://arxiv.org/html/2610.41366v1#S3)支持这一分责，而不证明常量或低秩恢复一般功能。<!-- source-family:SF-2026-ARXIV-2610-41366 -->

如果一次只删极少数 expert，按独立贡献打分简单；多个 expert 一起删时，分开看都弱，也可能在同一批 token 上叠成不可忽略的损失。可在冻结的原路由下记录每个激活 expert 的门权乘输出范数，将同 token 共激活的两项乘积累计到层内表，再用固定删选额度联合选 mask。该表估的是范数和平方的代理，不是有符号内积、真实 Hessian 或删后完整网络误差。[受限整 expert 剪枝](https://arxiv.org/html/2609.18916v1#S3)中，只有全 token 分母对应经验代理的二元目标；实际按共激活样本归一、连续松弛后取整，不能套用精确目标或最优性。且对照的一阶分数是均值的平方，不等于二阶表的对角均方；效果不能全部自动归于交叉项。两份校准语料得到的 mask 仍会换选，校准、成对统计、求解以及真实替换/归一后的行为与成本都要验。少量删选或共激活支持不足时，保单项基线、较温和 mask 或已验低位全 expert；不由局部重构/任务排名批准无损或净提速。<!-- source-family:SF-2026-ARXIV-2609-18916 -->

选择可删expert还不能只看平均路由频次或重构误差：少数expert可能在罕见位置经down-projection产生极大输出，随后形成跨层massive activation并影响attention sink。[受测MoE中的干预](https://arxiv.org/html/2507.23279v1#S3)显示，删除极少数这类producer可令生成退化为重复，而等数随机剪除影响很小；末层某些同样有极值的expert却没有相同作用，因此“大输出”本身不是通用重要性判据。压缩前应分别检查极值位置、跨层传播和真实生成回归，不把router热度或低平均误差当完整功能证明。Profiling、特殊expert保留及新旧任务检查都有费用；这一机制不证明所有MoE共有同一组专家或sink已被完全因果解释，证据/质量不合时仍保留原experts或更保守的压缩路径。<!-- source-family:SF-2025-ARXIV-2507-23279 -->

恢复局部logits或降低perplexity，也不保证生成任务和实际速度同时恢复；校准slice、router类型与剪枝比例会反转排序。同存储预算下保留全部expert但降低bitwidth仍可能更好，低秩替换还可令decode变慢。校准、拟合、残留权重/替换参数、router与实际dispatch、生成质量回归均付费；scale控制、质量或净成本不合时，保原MoE、经验收的低比特全expert或较保守mask，不由相同active数、较低PPL或模拟量化签发无损和Serving净速。

选择保留哪些expert时，单一校准集的平均重构误差还可能偏向同一批generalists；只按激活集中程度取全局高分，又可能留下功能相近的多个specialists。一条[Mosaic受限分支](https://arxiv.org/html/2511.19822v1)先保重构所需的核心，再用多域输入形成expert性能profile、把相近profile分组后选代表，以覆盖约束补充单个expert的重要性。这里的“域”“相似”和activation集中都是校准代理，不是真实语义互斥；聚类度量、代表数和router/replacement规则须共同验收，不能由一个specialization热图批准功能全保。

这种覆盖选择增加多域校准、逐expert求值、聚类和搜索费用，也没有取消剪枝后的独立质量与执行检查。有限Mixtral/Qwen对照在平均分改善时仍有单任务反退，校准数据变化与选择算法收益须用同数据对照分开；原文与当前代码的距离/Ward映射也不作为已验精确配方。全部weights/metadata、mask与dispatch、校准和新旧域生成回归都计费；覆盖、度量或净费用不合时，保原experts、较保守删选或经验收的低位全expert路径，不由较少expert数或局部平均分批准普遍能力保持与Serving净速。<!-- source-family:SF-2025-ARXIV-2511-19822 -->

生成质量还要拆开任务utility、事实支持与回答完整性，而不能只看一组压缩后的平均分。领域校准保住本域常见任务，不表示被删专家对一般输入或细微事实同样冗余；剪枝过重时，摘要变短、遗漏更多，也可能让相对错误评价看似改善，却没有保住绝对支持关系。[四种MoE的受限剪枝对照](https://arxiv.org/html/2607.01444v1#S5)支持把原输出/压缩输出、claim与遗漏、长度和域切片分别验收，不给出通用安全剪枝比例；小规模人工对照还显示近baseline的人机judge一致性较弱，不能以多个judge共识批准事实可靠。校准、全新旧域生成、独立支持核验和量化组合回归都付费；质量或证据不足时保原expert、更保守mask或已验低bit全expert分支，不由PPL、ROUGE或相对幻觉分下降签发无损压缩。
<!-- source-family:SF-2026-ARXIV-2607-01444 -->

压缩也可以保留原expert身份，却让一对expert在参数元素上共享存储：幅值相近处保存均值，差异处按校准salience只保一方，再用各自mask与sign恢复被选expert的近似权重。[受限pairwise分支](https://arxiv.org/html/2511.04805v1#S3)把这种表示与位打包、即时解码的GEMV共同设计，避免另行完整物化矩阵；共享参数容器并不表示两个函数或原router轨迹无损。腾出指数位需要限制/调整数值范围，更多expert合组也会增加mask/sign编码负担，不能把稀疏率直接当压缩比或把信息量下界当实际aligned格式。局部PPL不变不免通用任务和数学切片的质量下降，单请求/变卡数的收益也不授大batch或完整服务SLO。校准、配对/merge、全部metadata、解码与新旧能力回归均计费，数值范围、kernel或质量预算失配时，保原expert、较保守压缩或经验收的全expert低bit路径，不由相同expert名字批准函数等价与净加速。<!-- source-family:SF-2025-ARXIV-2511-04805 -->

### 低频 Expert 的精度需求不能由热度替代

精度预算与调用频率之间甚至可能呈相反关系：在一个具预训练路由对齐假设的二元 MoE 模型中，低频相关特征对应的 expert activation 更弱，量化噪声更容易吃掉分类 margin，因此可能需要更多 bits，而非因为“冷”就被压得更低。一条实验性分支以训练前后 router row 的范数差排序，并用 expert 内神经元权重的最大方差修正；它把较小范数变化或异常高方差作为高精度候选，但这些量只是 precision proposal，不是语义重要度真值，更不是一般 MoE 中“低频必需高精度”的定律。

这个分支还把初始化身份带进了量化合同。只有收敛 checkpoint、没有初始 router 时，直接用 final norm 代替 norm change 的经验支持来自重新初始化并微调的 Switch 实验；未知初始化、不同优化历史或分布迁移下不能默认排序等价。量化 artifact 应保存所用 router revision、初始化可得性、方差统计及位宽规则，并在冻结的任务切片上与统一位宽、frequency-based 和误差校准方案比较，而不把一个廉价 proxy 的通过当作所有专家都保持功能。

[受限原始证据](https://arxiv.org/html/2604.06515v1)的 Switch/Mixtral 结果也不是无损或全面胜出：低平均位宽存在其他校准方案更好的工作点，不同任务排名不一致；尤其更激进的压缩会改变质量边界。收益是减少昂贵逐 expert 校准的候选搜索，代价是初始化假设、proxy 失配及长尾能力回归。初始化无法核实、质量切片不稳或预算充足时，保留统一精度或更直接的误差校准仍合理。这里拥有的是 expert precision 分配机制，具体 scale、kernel 和运行效率仍由量化 artifact 与推理执行章节验收。<!-- source-family:SF-2026-ARXIV-2604-06515 -->

### 副本预算还要为 KV Cache 留出可用并发

即使不改变精度，副本预算也不该平均分给每层：不同层的热点倾斜和新增一个副本带来的负载改善可能相差很大。
在固定显存下，可以先用代表性路由轨迹估计各层的边际收益，再选择副本数与设备位置；否则给低收益层增加副本，
可能只挤掉 KV Cache，却没有解除真正的 straggler。规划时还须限制每台设备的 expert 容量差：同一 Data Parallel
rank 的可用并发会受 KV 空间最小的设备约束，不能用全组平均剩余显存推算容量。这把前面的 placement 决策与
推理系统的 sequence capacity 接在一起，而不是另起一个只优化专家均衡度的目标。

这种离线估计用更高的画像、重规划和迁移成本换显存与负载的联合效率；流量分布漂移、设备容量不齐或副本版本
不一致时必须重新验收或回退。负载稳定、显存宽裕、平均分配已满足并发目标时，简单副本方案仍然成立。
现有证据只支持作者在 BF16 DeepSeek-R1/Kimi-K2、A100 集群与所测输入输出长度、数据集及 SGLang 配置下的
比较，不证明任何 MoE 部署都能得到相同的 goodput。<!-- source-family:SF-2026-ARXIV-2603-28768 -->

### Batch-aware Expert Sharing 只能改执行集合，不能改 Router 语义

这里的“不改 Router”只表示保留原打分规则，不表示最终 forward 等价：只要集合裁剪或 batch 并集改变了参与求和的 experts，模型函数就已受到近似干预。保持精确选择、仅合并打包是另一类纯执行优化，应与下面需要质量预算的共享策略分开。

逐 token Top-K 在请求独立、batch 小时最直接；continuous batching 和 speculative candidates 会扩大同一轮被激活的
expert union，使每个 expert 只得到很小工作量，weight traffic 与 expert-parallel 峰值重新成为瓶颈。一个中间分支是
保留每个 token 的 gating scores，却在 batch boundary 上选择可共享的有限 expert set：optimizer 以总 gating mass 为
proposal objective，hierarchical selector 先处理请求/候选相关性，runtime 只让通过 admission 的 token 使用共享集合。

共享集合不是新的模型真值。Router 仍拥有 token→expert scores，sharing policy 只能在显式质量预算内压缩本 batch 的
可执行 expert union，并把被裁剪 mass、batch composition、speculative-tree identity 与 fallback 写入回执。收益是更大
expert batch、更低 peak load 和更少 weight activation；代价是 token-specific specialization 损失、不同请求相互影响、
batch churn、selector cost 与 fairness。高风险请求、低相关 batch、质量预算不足或 expert 全驻留时，应回退原始 Top-K。
作者结果只覆盖其模型、batch、expert-parallel 与 speculative 设置，不能成为通用吞吐或质量承诺。

<!-- source-family:SF-2026-ARXIV-2602-07265 -->

共享集合还要与“这一轮究竟提交了哪些输出”一起测量。块扩散每轮处理许多位置，却可能只接受少数 token；每个位置各取少量 expert，整轮并集与每个已提交 token 摊销的 weight activation 仍可能很大。[一条受限分支](https://arxiv.org/html/2602.08404v1#S3)先让新接受位置及可能近期提交的 hot 位置选择完整 experts，再把剩余 cold 位置的路由限制到该并集；accepted 位置延后一次前向才缓存，hot 候选探索则用额外计算尝试提高每轮提交数。此时 expert 并集、accepted token 数与真实质量、时延必须分账：cold 路由已被近似改变，缓存稳定和 hot 判定不是正确性概率，额外候选也不等于分布精确的 speculation。有限单 GPU 块扩散模型对照存在数学任务退步，无刷新并非所有任务质量保持；分类、分支验证、缓存状态与路由预算应随版本验收，质量或净成本退化时回退完整路由、受控刷新或原生成路径，不由摊销 expert 指标授端到端 SLO 保证。<!-- source-family:SF-2026-ARXIV-2602-08404 -->

降低每token的基础预算后，还可以只从同一decode batch已经激活的expert并集中补充路由，而不再按token各自恢复完整top-k：先保留各token的top-k0，合并这些基础集合，再按本token原router排序从并集中补选，最后按实际选中集合重新归一权重。[OEA的受限分支](https://arxiv.org/html/2511.02237v1#S2)因此让batch membership进入模型执行语义：其他成员改变并集时，同一token的选中贡献和归一权重也可能改变；保留基础集合不是质量下界，更不保证原top-k轨迹。Graph padding也不能自动当成真实成员，dummy若参与并集便可能额外激活expert；应明确有效成员、选中支持与权重，并独立核实现的去重、上限和完整覆盖，不照搬退出条件未闭的打印循环。激活expert并集不扩大只约束权重读取的一部分，新增token-expert计算、排序、dispatch、combine和通信仍付费；batch1无额外搭载，路由分布相似或质量退步时也未必有益。有限H100/非EP对照中的MoE层时延与teacher-forced交叉熵不等自由生成轨迹、完整request净速或跨任务质量等效；membership、padding资格、任务质量或总费用不合时，保固定减配、原top-k与已验dispatch，不以“已激活”批准免费专家或任意batch不变。

### Prefill 与 Decode 可以使用不同 Expert Set，但必须共享误差合同

两个 token 分别选 `{1,2}` 和 `{1,3}`，共四次调用、三套权重。若每个 token 只保留首选的 1，就只剩两次调用；若只限制整批最多读两套权重，则第二个 token 也可以改算 `{1,2}`，仍有四次调用。前一种预算适合专家算术占主要成本的 Prefill，后一种适合小批 Decode 中权重读取占主要成本的情况。阶段名称本身不能判定瓶颈。

两种做法都遗漏了原本的贡献。[一种折叠方法](https://arxiv.org/html/2608.24938v1)先用校准输入为同层专家两两拟合标量：若专家 3 的输出可近似为专家 2 输出的 `s` 倍，就把原权重 `g₃` 换成给专家 2 的 `s×g₃`。用哪个保留者来替，按校准重构损失选。Prefill 可以把落向同一目标的权重相加再执行；Decode 则原位改派、保留 Top-k 槽位形状。若两份输出方向正交，任何标量都补不回被删方向，较高的驻留命中率也无济于事。

作者在 Qwen3-30B-A3B 上的对照中，部分任务仍会退步。要在相同误差要求、容量、丢弃策略和批次条件下比较完整生成质量与时延，并记录两阶段各自的保留集合、校准表和映射。校准分布改变或切换、映射的成本抵消收益时，回到原逐 token 路由。
<!-- source-family: arxiv:2608.24938v1; semantic-body-binding: phase-specific-expert-retention-contract -->

### Router 连续性必须与 Expert Residency 共同设计

即使一整批选中的专家数相同，跨步换入的权重也会不同。若快存只能放两份权重，第一步用了 `{1,2}`，下一步仍选它们就能全命中，换成 `{1,3}` 则至少要换入一份。四份都能常驻时，这次改选不再需要换入，却仍可能多一次跨卡派发。把改选率直接换算成时延，会把这两种机器混为一谈。

[一种训练约束](https://arxiv.org/html/2607.08780v1)在任务和均衡损失之外，惩罚同序列相邻位置门控概率向量的平方距离。它压低的是软分布变化，不是硬切换次数：从 `(.51,.49)` 到 `(.49,.51)` 的平方距离只有 `0.0008`，Top-1 已经换人。另一个独立问题是如何安放已选权重。[一项 3.5D 芯粒模拟](https://arxiv.org/html/2607.11586v1)在较慢的周期上据热度、搬迁成本和访问压力调整不同存储层的副本，派发时再按队列、存储体与链路拥挤情况选可用副本。离得最近的副本也可能排队最久。这是两种可以分别验证的选择，不是同一套训练与硬件的联合实测。

减少权重换入和通信的代价，可能是路由自由度下降、需要估计热点持续多久，以及预取错误。连续性约束过强可能压低专家多样性，流量漂移后按旧热度放置还会固化过时的热点。模型小、专家可全驻留或网络不是瓶颈时，原始逐 token 路由仍更合理。两项研究各自只覆盖受测模型、拓扑或访问分布，不能推出通用的连续性系数。

<!-- source-family:SF-2026-ARXIV-2607-08780 -->
<!-- source-family:SF-2026-ARXIV-2607-11586 -->

如果执行器一次验证一块位置，训练时还可以同时约束相邻 token 的路由重叠与整块激活。这样做不需要 runtime 把原分支裁掉：训练先改变每个位置愿意选哪些分支，runtime 再按实际并集组织读取。两种稀疏度甚至会反向移动：[BlockFFN 的受限消融](https://arxiv.org/html/2507.08771v1#S4)中，加相邻约束后，单 token 稀疏度从 81.67% 降到 80.54%，8-token 块却从 67.56% 升到 71.38%。因此只报告 active parameters 不足以预测验证器的工作集；还应对实际候选形状测并集、每个已接受 token 的平均成本以及质量。

当接受长度较短时，省下的权重读取可能不足以抵销批量验证开销。该文 2.8B 模型在 Jetson Orin NX 16GB 上，多 token 路径的六项平均更快，但翻译项比单 token 稀疏路径更慢；不能把端侧结果外推到云端 Expert Parallel、任意草稿树或在线 SLO。工作集小且稳定时可用块执行；否则保已有逐 token 路径。验证开销与接受数的账由[投机解码](../part-05-inference-system/48-speculative-decoding.md)核算。<!-- source-family:SF-2025-ARXIV-2507-08771 -->

如果负载能接受一整段 token 共用同一个 FFN，可以把路由更新和参数融合一起移到段边界。[Lory 首版](https://arxiv.org/html/2405.03133v1#S3.SS1)从第二段起，用每层上一完整段的平均隐状态计算权重，再把各 Expert 的参数加权合成一个 FFN 供当前段使用。融合发生在非线性 FFN 之前，因此变更了模型函数，参数访问与融合本身也有成本。算法 1 的首段用本段均值并截断路由梯度，截断梯度仍会保留前向对整段的依赖，训练时须单独检查首段的信息可见性。作者在推理时以完整给定 prompt 每层路由一次，表 9 只在所测任务上与逐段更新接近。提示后主题漂移、不同请求的融合权重和部署中的实际参数读写都可能改变取舍；需要 token 级分支选择时仍可保留原 Top-k。<!-- source-family:SF-2024-ARXIV-2405-03133 -->

仅靠 runtime 预测下一次 Top-k，仍要接受模型每个 token 改选的事实；若换入成本是主约束，可以让模型在一段 token 内先保留较大的可用 Expert 集合，再由原 Router 在集合内选择本 token 实际计算的少数分支。另一个控制头决定何时终止当前集合并选新集合，训练目标为这种切换加入代价。这样，Router 仍拥有 token 级激活，控制头拥有跨 token 的候选集合，runtime 才拥有权重驻留与真实搬运；三者不能混成一个“更稳定的路由”指标。<!-- source-family:SF-2026-ARXIV-2604-20156 -->

时间驻留减少可观察的集合切换，却以选择自由度、额外控制头和训练耦合换取潜在加载收益。集合过窄或切换惩罚过强会损害质量；各层独立切换也未必能合成一次高效换入。一个受限后训练实验在单一 MoE 模型上同时看到较低切换率和任务正确率退步，但没有实现专家卸载或测量真实传输、端到端延迟。因而只有把控制头、Expert 容量、具体硬件加载时间和质量预算共同校准，才能判断它是否比逐 token Top-k 加 runtime 预取更合算；全驻留和稳定小模型继续保留原路径。

对既有Top-k再做推理期剪枝，还可以按目标设备上的expert组整体保留或删除，而不是逐expert独立删。将该组router weights相加、按通信代价选择达到保留mass门槛的设备，能够一次去掉一个目的地，却也改变了实际参与weighted sum的expert集合和模型函数。[受限device-group分支](https://arxiv.org/html/2607.05116v1#S6)保住的是routing-score mass，不是相同准确率；小权重也可能承载必要输出，给设备较高代价更不证明删它语义安全。校准应同时绑定checkpoint、router、placement与剪枝门槛，比较真实质量反退；全部保留集合的执行与profile仍付费，不能只按通信少或同p宣称同质量。完整放置、剪后trace、硬件谱选择和迁移由runtime owner处理，不把placement权交给router；质量或流量支持不足时保完整Top-k、更宽保留集与已验布局，不以score阈值替函数误差和部署验收。
<!-- source-family:SF-2026-ARXIV-2607-05116 -->

## 本章在知识树中的位置

下面回到基础 FFN-MoE 的主干接口，图中以跨设备、按目的地做 All-to-All 为例，并非所有路由都要跨卡。前文涉及 Attention、状态更新 block 或序列压缩的分支会改变更多结构，不能一并套用“Attention branch unchanged”。

```text
Transformer Layer
-> Attention branch unchanged
-> Dense MLP [B,T,d_model]
   replaced by router probabilities [B,T,E]
   -> top-k expert paths
   -> Expert Parallel / All-to-All
   -> combined output [B,T,d_model]
-> residual stream shape unchanged
```

本章沿参数容量轴扩展第 16 章的 MLP；第 22 章则沿序列容量轴重新汇总 Position、Attention 与 KV Cache。两者都改变主干的可扩展边界，但不是前后依赖的两个算子。第 36、40 章接住 Expert Parallel、All-to-All 与 checkpoint mapping，第 44 章接住 MoE Decode 的小 expert batches 和通信，第 49～52 章再由 runtime 执行与扩展这些机制。本章保持模型语义为主。

## 从机制演进到系统设计

从本章的基础形式出发，MoE 把 Dense MLP 的全部激活改成 top-k 条件激活；在 expert 数量和并行规模继续增长后，真正的新约束不再只是平均负载，而是 router state 是否稳定、specialization 是否形成，以及 token flow 能否被当前 topology 高效执行。相同 token id 也不意味着相同内部路径，因此 routing pattern 可以作为诊断信号，却不能直接拥有正确性结论。

这条演进把 router 从一个局部分类器变成模型与 runtime 共享的受观测状态：训练侧同时检查 load、specialization 与 collapse dynamics，执行侧再决定 placement、dispatch 和 grouped GEMM。收益是扩大总容量并保留条件计算；代价是路由漂移、热点 expert、All-to-All 与诊断成本。Dense MLP 在规模较小或通信主导时仍是更稳健的分支，静态 load-balance 指标也仍是必要但不充分的 baseline。

## 自检问题

1. MoE 中“稀疏”指 weights 还是 active paths？
2. Router 为什么输出 `[B,T,E]`？
3. Top-2 小例子如何重新归一化路由权重？
4. Total parameters 与 active parameters 为什么可以分离？
5. Load-balancing loss 在约束什么？
6. Capacity factor 用什么代价缓解负载不均？
7. 按目的地派发时，为什么有两次 All-to-All？若改用先汇集、再 reduce-scatter 的路径，哪一步必须先加权？
8. Active FLOPs 下降为什么不保证推理 latency 同比例下降？
9. MoE expert 为什么不能直接命名为固定人类领域？
10. MoE 与 Dense MLP、Tensor Parallel 的边界分别是什么？
11. Grouped GEMM 减少了什么执行开销，又没有消除哪些路由不均衡成本？
12. 为什么标准 MoE 是 router、shared layers 与 experts 的 joint optimization，而不是按人类领域逐 expert 独立训练？

## 小结

MoE 把 Dense MLP 改造成条件计算：Router 为每个 token 选择少数 experts，使总容量可随 expert 数增加，而单 token expert compute 主要随 top-k 增长。

代价是路由成为模型与系统共同状态。负载均衡、capacity、token dispatch、All-to-All、expert placement 和小 GEMM 效率决定稀疏参数能否转化为真实收益。

参数容量的扩展到此回到同一个判断：被选中的容量是否在质量与执行约束内真正有用。第 22 章转向另一条正交轴——序列容量，把 Position、Attention 与 KV Cache 的约束放在一起，而不是在 MoE 后再增加一个算子。

## Review notes

- Megatron Core 0.5.0，[2024-W09](../../papers/2024/weekly/2024-W09/_sources/EVIDENCE.md#megatron-core)：核 02-26 的 CP310 Linux x86-64 wheel SHA-256、`moe_layer.py` L55–80、`token_dispatcher.py` L100–160/196–235；仅采 gather、本地筛选、加权 scatter-add 与 reduce-scatter 的分支。不以 03-23 Release 回填，未运行或比较性能。

- `SF-2025-ARXIV-2501-13074`： [精确 v1](https://arxiv.org/html/2501.13074v1#S3.SS2) §3.2 算法 2、§4.1 表 5；只采选前薄投影、选后复用及顺序专家训练对照，不外推 EP 或推理吞吐，未复现。

- `SF-2025-ARXIV-2501-11873` — [Daily 2025-01-22](../../papers/2025/01/22/README.md)：1 月 21 日作者公告的全批硬选择计数与本地软概率；[原论文 v1 §3、§4.4](https://arxiv.org/html/2501.11873v1#S3)支撑梯度累积近似和局部延迟反侧。不把厂商配置下的时间差当通用吞吐；未复现实验。

- `SF-2025-ARXIV-2508-09752` — [Daily 2025-08-15](../../papers/2025/08/15/README.md)（08-14 BJT），[精确 v1](https://arxiv.org/html/2508.09752v1#S3.SS3) §§3.2–3.4、4.1–4.3，图 1–2／表 1；2+1+3=6。仅固定 router 输出与 top-k 的宽度参数化及粒度反侧；两次 width 128 发散属于 μP MoE，不作稳定性排序。 [独立 PRE 与实际 POST 均通过](../../papers/2025/08/_sources/daily-20250815/INDEPENDENT_BOOKS_PRE_20261123.md#实际三处-books-post通过)；未复现。

- `SF-2026-ARXIV-2611-20119`，Daily11-18窗Nov17；exact-v1 §4.2/4.3、§5.1–5.2、A2/F/L必要，2+2+2=6，仅cache进入model selection的具名差额深入。保rank-or-resident仍可能miss、权重文字未闭不补配方、virtual质量与5070Ti/SSD/host mlock吞吐两证、decode-only及全部预算，不采mobile或exact等价/普遍quality不退；未核代码/运行复现。PRE/SAVE/POST以后到实际记录为准。

- `SF-2026-ARXIV-2611-18956` — Daily2026-11-18补Nov17；[exact-v1](https://arxiv.org/html/2611.18956v1) §10.7–10.8；仅具名LBL signed-cross-term与14/15反例深入，同归一人口、非全router可达或均衡梯度不存在，单checkpoint系数非通用阈值。标准必要经独立核验；R14源→owner精确PRE后按稿窄写。未核artifact/运行复现，实际SAVE/selfread与sole POST依后到记录，不预支日级完成。

- 2025-07-12 research / 2507.07818v1：本人消费独立首必要层R22、完整拟文经same sole PRE（R32/R34）；仅整合本段具体局部机制与反侧，原分见本日SCREENING。正文保评价支持、全部费用及回退边界，未核实现或复现实验；实际写后复核另见本日REVIEW_20261115.md。

- `SF-2025-ARXIV-2507-05724` — Daily2025-07-10/Jul09BJT；exact-v1 IV–V/VI-A/F，2+1+2=5，消费sole R20；仅shared router W与layer-local selection/expert分责差额。保PreLN非坐标证明、1Mhr伪标/16层84–200M/16H100与Switch超参混杂、逐层dispatch/负载与全费；不外推LLM或通信净省，未核代码/复现。

- `SF-2025-ARXIV-2507-23279` — Fermat，Daily2025-08-02窗Aug1；[exact-v1](https://arxiv.org/html/2507.23279v1) §3–5/T3–6/F5–7与A末层反例必要层，2+1+3=6；只少数down_proj极值producer→跨层sink/剪枝生成退化差额局部深入。保随机同数对照、末层反例/未证普遍因果及profiling全费，不写压缩净速度；未核代码或复现。PRE/SAVE/完整自读/sole actualPOST以本日实际记录为准。

- `SF-2025-ARXIV-2512-09723` — Daily2025-12-12补Dec11；exact-v1 §3.1–3.3/4/T1–3/B必要字段，2+1+2=5，R12准入/R30独立Evidence/R31实际owner差额。唯一Ch21参数lookup KV experts与sequence候选cache分责；保197Mactive/1.65Btotal、FineWeb10B/20k/seq2048局部loss、无多seed/实测延迟/下游与全存储/排序费用，不授AttentionKV可替、端侧净速或生产保证，未核代码/复现。完整PRE/SAVE/selfread/sole POST只本日实际后到。

- `SF-2026-ARXIV-2611-08089` — Daily2026-11-07/Nov06；精确 v1，采用 TRAINING 对应必要证据与独立 reviewer nov07_arxiv_system 亲核的完整 PRE-E，仅本 MODEL-MOE 最小差额深入。正文保原有限条件、关键反侧、完整成本与回退；未核实现/复现，不授普遍保证。作者真实 SAVE/完整两肩与本人注自读后交该非 Source 作者实际 POST。

- `SF-2026-ARXIV-2607-01444` — Daily2026-07-04补Jul03；v1 §4–6/主结果/30人标反侧，2+1+2=5，仅MoE剪枝utility-v事实/完整性及summarycollapse下相对评价变化的具体差额深入。保域/ratio/模型差异、人机judge近baseline弱一致与全费，不采医疗结论/安全比例、未核实现/复现。完整PRE由root核准，实际SAVE/自读后唯一POST以后到本日记录为准。

- `SF-2025-ARXIV-2511-15690` — Daily2025-11-21补Nov20，exact-v1 §3–7/T1–5/AppA/B/E/F必要，2+1+2=5，仅整层最终KL归一prior×原router/dual-modality阈值consumer gap深入。保f/g单调前提、Eq7参数换序/Prop2存在-v-any与Fig8叙述冲突不补recipe、空support/alpha退化、baseline重实现/局部质量反退、same-skip近速度与全费；少调用非少驻留，不授全模态/阶段无损、严格最优或SLO。未看曲线像素/全案例/核源码或复现；完整PRE/SAVE/fullselfread/sole实际POST以后到真实层，不预DAY。

- SF-2026-ARXIV-2606-26938 — Daily2026-06-27补Jun26；readerB B19 exact-v1§3–5/Eq1–12/Alg1/T1–2，原2+2+2=6。先标准，仅prev-model x0估计作为router条件producer的实际差额深入；保首noise/误差回流、GT-Laplacian训练target非部署GT、soft proxy非hard预算、Eq8–Alg1人口冲突、500k+100k/T10全参费用，不授完整recipe/净速。未核代码/复现；actualowner/完整段独核通过，实际POST以后到层为准。

- `SF-2025-ARXIV-2511-11232` — Maxwell，Daily2025-11-18补Nov17；DoReMi exact-v1 §3–5/式1–14/T1–10必要，2+1+2=5，原准入/联合日/current身份复用，仅entropy整数预算/域条件-v截断质量/共享branch和负载消费者gap深入。v1原题名/数字不借v2；保正softmax下ceil最小k、全激活可均匀、域身份非自动识别、原概率未renorm、FT-vzero-shot、nuScenes mAcc反退和147.5M/4.9FPS慢于Sonata及全部SSL/router/expert/适配费。不采普遍稳定/校准uncertainty或净省算，未核全部像素/supplement、代码或复现；完整PRE/窄SAVE/fullselfread/唯一实际POST只据本日canonical后到事实，不预签。

- `SF-2025-ARXIV-2511-08968` — Daily2025-11-14补Nov13；exact-v1§3–4/T1–5/AppD/F必要，2+1+2=5，expert第二线性层posthoc block-KFAC/Laplace与路由不确定性分责差额深入。保相关/线性化/先验、batch4-v32披露/采样式Jacobian角色、accuracy反退/全费，不采全后验/生成安全或普遍早层优先，未核代码/复现。reader R10首次必要；PRE/SAVE/fullselfread/sole实际POST仅后到canonical。

- `SF-2025-ARXIV-2511-08972` — Daily2025-11-14补Nov13；exact-v1§4/Alg1–2、§5/T1–6及理论相关证明/设置，2+1+2=5，具体路由机制gap及概率反例深入。仅训练选择式transport支持/权重→部署softmax的受限分支，保截断不守列边际、detach实现/OT可微分责、小模型/正则NaN/全部费用；不采共享噪声比较事件的独立乘积或均衡、普遍加速保证，未核代码/复现。reader首次必要R4，完整PRE/真实SAVE/fullselfread/同reader实际磁盘POST仅依本日canonical既成记录，本注不预签。

- `SF-2025-ARXIV-2511-04805` — Daily2025-11-11补Nov10；[PuzzleMoE exact-v1](https://arxiv.org/html/2511.04805v1)§3–5/B3必要，2+2+2=6，pair内幅值/独立masksign与执行编码具体差额深入。保BF16范围调整非lossless、AIME24打印保留率反侧、metadata/大batch/变卡预算及全部费用；未核kernel实现/图像素或复现。完整PRE与真实SAVE/fullselfread/same solePOST只本日canonical后到事实，不预日级。

- `SF-2026-ARXIV-2606-25821` — Daily2026-06-26补Jun25；SARA [exact-v1](https://arxiv.org/html/2606.25821v1) §3–5/Tables1–3/Limitations实际必要，2+1+2=5。仅sequence-average dense-gate anchor对齐，保翻译支持、逐token与平均分责、Chinese MGSM及分项反退、三次evaluation非训练seeds与全部费用；不授唯一语义路径、无损或文化无偏。未核artifact或复现；root实际owner与完整稿PRE通过后，jun26_source_b仅按窄授权保存并自读，实际POST待root，不预整日完成。

- `SF-2025-ARXIV-2511-02331` — Curie，Daily2025-11-06补Nov05；sole R86首次必要实际采用，exact-v1 §3–5/A/B/C/D1/D5/E必要域，2+1+2=5。只取task-level gate条件扰动与训练域loss重权的分工，保dense全部专家/heads、随机非innermax/新域支持与可行solver分责、半径更新未闭、预算/反退及全部费用；不采普遍DRO/全局最优或净速。未核图像素、代码或复现；PRE/实际SAVE/fullselfread/sole POST以后到本日canonical真实层为准。

- `SF-2025-ARXIV-2511-02237` — Curie，Daily2025-11-06补Nov05；exact-v1 §1/Alg1、§2–4/Alg2/Eq1–2/T1–5、§5–7与AppA/T6–10首次必要sole R34，2+2+2=6，作者消费后仅batch基础并集→补路由/重归一与membership语义差额深入。保打印循环越k不采用、padding支持独核、batch1/同分布退化、235B LCB反侧、CE proxy与自由生成不同及全部费用；不授硬k完整recipe、质量下界、EP或完整服务净速。未核代码/图像素/复现；完整PRE/实际SAVE/完整自读/solePOST依本日canonical后到真实层。

- SF-2026-ARXIV-2610-41366 — Nov03 author，Daily2026-11-03/BJTNov2；精确v1必要核心/评价/直接反侧已由sole-reader R18–20 Source通过，R41 actualowner确认具体gap，root六窄lease授权后仅本批正文与本注SAVE；保本日canonical限定与负面证据，不采全量安全/无损/净速。SAVE后完整自读新增与两侧，待sole-reader唯一actualPOST，不预签完成/不重PRE。

- `SF-2026-ARXIV-2610-37720` — Daily2026-10-31，exact-v1 §2.3/3.1–3.4/4.1–4.7/7.3–7.4，2+2+2=6，forward/backward容量具体gap深入。保local-projection additive surrogate、梯度省略、quota/state/version与owner分责及C30额外steps/仅MoE累时，Fig6容量模型非实测tokens/s；未核实现/复现。root首次必要通过并授CIPHER后两段/本注窄位，真实SAVE/完整直接两侧自读后实际POST以本日REVIEW后到记录为准，不预签。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-24711`，Daily2025-10-30补Oct29，2+1+2=5；exact-v1必要R68，仅sample条件身份/token原型与shared执行分责，保selfassignment非gold、gate非概率/激活宽度与aux边界、局部归因及全费用，不采完整recipe/语义专门化或硬件性能保证；未核代码/复现，标准无CFG配置不任意外推。完整PRE/实际SAVE/自读/唯一POST只本日后到层。

- `SF-2026-ARXIV-2606-22798`：Daily2026-06-24补Jun23；作者§21直接复用同日唯一必要Source与root R47实际owner/逐字PRE，2+1+2=5。仅本段具体接口，关键反侧、评价人口与完整费用均近文；未核代码或复现。实际SAVE和完整邻接自读后交sole reader actualPOST，不预签DAY。

- `SF-2025-ARXIV-2510-12744` — Herschel，Daily2025-10-16补Oct15；消费Cicero R14 exact-v1 §2/3.5–3.6/4首次必要，2+1+2=5，仅受限混合模型合并path/likelihood与MLE资格差额。保IID/compact/有界连续x/Gaussian线性expert、K0>=2/ConditionK/渐近窗、有限EM非全局MLE及全费，不授Transformer通用最优expert数。未第二Methods/代码/复现；PRE/SAVE/selfread/solePOST只canonical实际层。

- `SF-2025-ARXIV-2510-13079` — Daily2025-10-17补Oct16；R17唯一首必要全机制/设置/§9开关反侧及MathML，2+1+2=5。仅router-row相似竞争与loadbalance分责；lambda1e-4非hard排除，O(N²d)/逐token额外费、不同启停人口/benchmark最佳点不同，不授功能独立、无调参或净速。未核实现/复现，完整PRE/真实SAVE/自读/solePOST据本日canonical后到层。

本人注：`SF-2025-ARXIV-2510-14300` — Schrodinger，Daily2025-10-18补Oct17；exact-v1 §2.2–2.3/Eq3–7、3.1/3.3–3.4必要，2+2+2=6，仅softmax+scale的选择/贡献/梯度分责深入。保π0 action expert非全VLA MoE、λ反侧/四实机task与21.5pp非相对%、全费，不采优化完全解耦/普遍防collapse。未核代码/复现；实际层见canonical。

- `SF-2026-ARXIV-2610-31818`，Daily2026-10-27；exact-v1官方PDF实际p3–7/19–20/22/24所需机制/预算/消融/域适应，p3–7/19–20/24整页视觉核，2+2+2=6，仅block固定column的Attention参数+map与内部FFN嵌套路由深入。保finalblock全columns/其它schedule相近、headwidth/depth/residual配方耦合、FLOP含Attention vslinear差额/拟合非墙钟、200M两seed及500M/适应单seed、router冻结非assignment冻结。未采用§5/F风格化理论全证明/未核全附录图表或代码，不授无损历史/持续学习或硬件SLO；PRE/SAVE/selfread/solePOST仅后到真实层。

- `SF-2026-ARXIV-2610-32009`，Daily2026-10-27；exact-v1 §3.1–3.5/§4.1–4.2、B低routed样本/分配细节及C.2直接反侧首次必要，2+1+2=5，仅组共享input/output与expert-local neuron双轴预算深入。保up异统计surrogate/down仅width前局部最优、Nyström近似/离散预算、长尾统计fallback与Mixtral60%反退，H200/B200吞吐缺完整shape/batch/concurrency/CI且无原dense同质量基线。不采无损/全局最优或生产提速；未核全附录推导/图像素/代码或复现，PRE/SAVE/selfread/solePOST仅后到真实层。

- `SF-2026-ARXIV-2610-32115`，Daily2026-10-27；exact-v1 §3.1–3.6双width/τ-routing/共享与loss、§4关键组件消融、A.3/A.4/A.6及B.1必要配置/选择/训练与计算反侧，2+1+2=5，仅随机宽度间stop-gradient双向预测一致性与离散路由预算接口深入。保有放回非必异宽、soft STE非无偏梯度/硬budget、shared额外成本、训练完整up/mask与部署slice分责、2.2倍step费、XL消融反退/低于训练min崩溃/M4反退、A4各宽度独立选模与主文同checkpoint张力。不采用范数不变定理/单一checkpoint全Pareto、任意宽度/LLM或SLO保证；未核全部附录图像素/外部代码或复现，PRE/SAVE/selfread/sole POST仅后到真实层。

- `SF-2025-ARXIV-2510-04286` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R194 exact-v1 PDF S3–6/T1–4/A–C及原pp2–3公式实看必要，不第二Methods。只shared subvector routing/inputgate与硬count训练梯度资格差额；保相关slice反例、countCV²非smooth loss、全drop/聚合shape/宽度预算与ESS坐标未闭、原2*8/16算术错误及全费，不采自然均衡/语义坐标/完整recipe或1.7x净速。未核代码/训练性能复现；PRE/SAVE/POST仅本日canonical真实后到层。 R208唯一actualPOST/I50已通过，指定窄位生效释放；本尾仅正常同步本人既成态，不改正文/他态或授DAY。

- `SF-2025-ARXIV-2510-05781` — Cicero，Daily2025-10-09补Oct08BJT；[MoNE exact-v1](https://arxiv.org/html/2510.05781v1)A83首必要§3/Alg1/T1–2/4–5/T5/A1与A2直接域，2+2+2=6，expert选择后localgate与up/down消费差额深入。保完整gate/分母张力、Alg1累加漏G/down、NG330M反退、1338.49低1340.63且reserved同7.8GB、原EP/全训练费，不采精确半费/完整recipe、无损或普遍加速。未核T3–4/T6–7全部行/图像素/外部实现或复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-07205` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.07205v1)，2+1+3=6，作者A18唯一必要完整§3–6/Theorem1–3/Assumption1–2/Eq1–8及A1框架。HTML partial保传输边界但这些节点完整，非全proof；只joint expert先router后、恢复/剪枝/局部微调条件分责。保Gaussian/正交teacher/归一sigmoid/Hermite3/特殊init/highdim/populationGF、population逐试删非低频与无SGD样本界，§5.1时间窗冲突不采，AppE数值check未读仅显式假设。全训练/试删/验证费，不授全程LLM收敛、精确常数/recipe或净速，无实现复现；PRE/SAVE/完整自读/solePOST仅实际后到，不预签。 Jason R25整体PRE、实际SAVE/完整自读/限定QA及R27唯一actualPOST已通过；窄位释放，仅同步既成状态。

- `SF-2025-ARXIV-2510-05497` — Cicero，Daily2025-10-09补Oct08BJT；[exact-v1](https://arxiv.org/html/2510.05497v1) §3–5/§6必要反侧，2+2+3=7。仅 prefill→decode 冷启动画像、layer/token复用跨度与 placement/cache 分责；保三模型相关人口、topology/batch和全费，Table2/§5.1容量及摘要/§5.2倍率口径冲突不采用硬件recipe/倍速，模拟纯MoE层不授现GPU/E2E/SLO。未核代码/图像素或复现；实际PRE/SAVE/selfread/唯一POST分别见本日REPAIR/REPAIR_REVIEW，不以本注预签。

- `SF-2026-ARXIV-2606-14639` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14639v1)§3–7必要，2+1+2=5，Top1selected归一/任务梯度影响层深入。保aux仍可更新非全router冻结、utterance支持、容量/全参对LoRA混杂、pooling表差与无语义专化证据/全费，不授所有Top1无效或固定部署FAR/SLO；未核图像素/code/复现。作者唯一首备，reader§162必要/actualowner/整体PRE通过并直接窄授，作者已真实SAVE，reader§163唯一actualPOST通过/窄位释放，不预DAY。

- `SF-2025-ARXIV-2510-03151` — Meitner，Daily2025-10-07补Oct06；[exact-v1](https://arxiv.org/html/2510.03151v1)§3/4.1/6.1–6.3/7与G.1–5必要由Boole R14首备，作者只接actualowner；2+1+2=5，固定partition常数回归的approximation/estimation差额。保high-rate/有界噪声/每cell支持、失败概率随m变、空cell及未含learned-router费用，不授LLM精确scaling law/最优E或零成本。未核图像点值/源码/复现；PRE/SAVE/POST只按本日canonical真实状态。

- `SF-2025-ARXIV-2510-00570`：Daily2025-10-03补Oct02；[ASE exact-v1](https://arxiv.org/html/2510.00570v1#S2.SS2)，2+1+2=5/shared相对贡献具体gap深入。仅always-executed shared与selected sparse联合归一；保系数非输出范数/gradient-conflict保证、k/S与small/base身份未闭、Norm/Edge反侧/Delta_m协议分开及全部专家/多任务forward/训练/路由搜索回归费。不授可skip共享、全MTL/LLM生成或Serving净速，未核图像素/代码或复现。R21原分/日门复用；root R64必要/actualowner/整体PRE与窄授通过，真实SAVE/fullselfread后root R66唯一实际POST通过，指定窄位生效释放；仅行政同步既成，不预DAY。

- `SF-2025-ARXIV-2510-01185`：Daily2025-10-03补Oct02；[DPSL exact-v1](https://arxiv.org/html/2510.01185v1#S2.SS2)，2+1+3=6/边际CDF训练正则具体gap深入。仅每expert概率形状与平均负载/执行/语义分责；保joint未闭、CvM经验式/ties/相关样本、warmup-only、Avg量纲/表格身份、多任务/先验/layer16反侧及10–15%局部overhead和完整训练/搜索/dispatch回归费。不授语义部门/普遍无collapse/Serving，未核全A/C5像素/代码或复现。R21原分/日门复用；root R61必要/actualowner/整体PRE与窄授通过，真实SAVE/fullselfread后root R63唯一实际POST通过，指定窄位生效释放；仅行政同步既成，不预DAY。

- `SF-2025-ARXIV-2509-21892` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1](https://arxiv.org/html/2509.21892v1)§3–6/E1–8/T1–3/A1–4/T4/Alg1必要作者86→Einstein83实际采用，原2+2+2=6。只top候选池内随机固定小子集的组合训练支持/推理k独验；保dynamicpool与固定1/28不同、renormalized单选均值.5/.75非ideal.9、rawlogits KL未闭、低熵非排名稳定、低budget/分项反退、k′active与全部资产/调度费不同，8H100 LoRA10.92h/43.4GB只报告精度下该row无额外差，不授全生命周期免费/单调或无偏。未核全图像素/实现/复现。原三项已Einstein87整体PRE通过；依root本轮明确委托，Einstein89已actualfresh完整两侧/保护注及跨日同gap无冲突后独立新窄授。现按原技术稿真实保存并完整自读，Einstein90本项soleactualPOST已实际通过，指定正文/本人注窄位即时I生效释放；仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-12397` — Daily2026-06-12补Jun11；2+2+2=6，作者实际必要exact-v1 §3–6/消融；仅Gram+norm的router–expert耦合，固定矩阵和小更新近似不授moving expert精确收敛/功能语义。Fig1 shape与transpose及拼接式不闭，不默补literal实现；normalize-only/10iter与11B MBPP反退、全expert矩阵向量/制备与回归费用保留，不以balance loss授capacity/dispatch或SLO。root唯一§13实际必要/actualCh21/两段逐字PRE通过，窄授原g_e通用段后肩部及本注；作者真实SAVE并读完整直接两侧、正文和trueH2本人注；root唯一§14实际POST通过，实际I生效且窄位释放。未核代码/复现，不预签DAY。

- `SF-2026-ARXIV-2606-07404` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.07404v1) §5.4–5.5/7.2–7.4由root首备，作者实际另一角色采用SUP_REVIEW §31，不重复Methods；2+2+2=6，同源clone早期hardtopk梯度饥饿/分化窗口。保clone transcript与released drop-upcycling分证、选择/训练与回退成本，不授普遍无collapse。 root §35必要/actualowner/唯一稿实际通过授窄位；作者真实SAVE待唯一非writer POST，未核实现或复现，不授DAY。

- `SF-2025-ARXIV-2509-22572` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1](https://arxiv.org/html/2509.22572v1)§3/E1–4/Alg1、4.1–4.3/T1/3–5、5/A.3/C.1–2必要，2+2+2=6。仅候选路径k/前缀共同继承与PRM选择分责；保EOS/最终N与M桥、caption角色/route归一未披露、表格反退、expert数×长度相关与全部verifier/cache/dispatch费，不授完整recipe/免费matchedFLOPs/真实最优/净速或实现复现。Einstein13整体纯PRE/root本轮fresh独立新窄授已通过；已按原技术稿真实保存，完整新增/直接完整两侧及binding/本人注与六条保护注已实际自读，限定检查通过；Einstein18本项soleactualPOST已实际通过，原三项生效、指定窄位释放；仅行政同步既成，不第三Source/PRE/POST，不授DAY。

- `SF-2026-ARXIV-2606-07414` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.07414v1) §2–3/§4范围与Discussion/Limitations，2+1+3=6。只factorized gate+linear rank-one专家替代，保每channel固定gate rank与整层非线性、isoflop非墙钟、全部权重/dense attention和TinyStories解释范围及全费。root必要源/actual owner/完整两侧已核并授本单段+注；作者已真实保存并完整自读新增、直接完整两侧及自身H2注；root SUP_REVIEW §6唯一非writer实际POST已通过，指定窄位已释放，不预DAY。未核代码/复现，不授DAY。

- `SF-2025-ARXIV-2509-19781` — Aristotle，Daily2025-09-26补Sep25；root五日期→作者15实际采用/Einstein13角色复用，Einstein14首次2+1+2=5通过。[Tanbr exact-v1](https://arxiv.org/html/2509.19781v1) III–V/Alg1/式1–6/假设1–2及Appendix VI-B式9–10必要；仅在线参数merge后执行点/反馈区域身份差额，不混独立输出mixture。保Top-B归一移出leaf的具体反例、simplex与L2/维度及多输出梯度接口未闭、打印界+T+1不推出所宣率、delta/B设置差异、accuracy真值依赖、任务质量/内存反退与全部候选/合并/反馈/微调费用；不采完整regret配方、普适免标签、净速或SLO。未核其余证明/图像素、实现或复现；必要Source/当前owner/完整原三项经Einstein18整体纯PRE通过，root本轮actualfresh完整保护组后独立新窄授；现已按原技术稿真实保存，完整新增/直接两侧/本人注与保护组已自读，限定检查见本日作者24。Einstein20本项唯一actualPOST已实际通过，指定正文/本人注位生效释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-17238` — Socrates，Daily2025-09-24补Sep23；exact-v1 S2–3/A1–3/S5–6必要，原2+2+2=6，作者65→R76一次必要采用。仅多路由完整forward后输出概率聚合/共享确定性历史的受限条件，不采局部gate平均同物、独立轨迹、单调或相当10.5B实测模型；保模型/任务反侧、TPE人口与PPL估算/全费用。未核实现/像素或复现；作者90原三项/Helmholtz R104整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R177唯一actualPOST已实际通过，I16生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-00651` — root，Daily2026-06-03补Jun02，exact-v1 §2.2–5/T1–4及必要B/E/T5，2+2+2=6/唯一Ch21。仅expert更新域与双流router目标配对；保rank/overlap代理、未核理论不作担保、跨方法预算/标签差异、full/selected与mask实现不闭、切片反退和Top-k不授执行无损/全部费用。不采普遍安全去中心化、曲率或完整OT recipe；未核证明附件/像素/代码或复现。jun03_next_reader R134首次必要/actual owner/原单段PRE通过，root fresh完整邻接后原稿真存并局部自读；jun03_next_reader R136唯一非writer实际新增/直接完整两侧/本人注POST通过，I生效且窄位释放，仅行政同步不授DAY。

- `SF-2026-ARXIV-2606-01007` — Daily2026-06-03补Jun02，exact-v1 §3–5/A/D/H必要，2+2+2=6。模型作者首备、jun03_next_reader R92必要/actualowner/原单段PRE通过；仅task条件共激活重权与primary placement/负载取舍，保软偏好非语义、原边不新增、副本内存/guard边界、指标分母及全费，不采完整调度实现、硬memory、净速或未知task鲁棒性。未核图像素、代码或复现。root原单段实际保存并完整局部自读，R94唯一非writer实际新增/完整直接两侧/本人注POST通过生效；仅同步既成，不预DAY。

- `SF-2026-ARXIV-2606-01062` — Daily2026-06-03补Jun02，exact-v1 §3–4/6及B.1必要配置，2+1+2=5。模型作者首备、jun03_next_reader R84首次必要/actualowner/原单段PRE通过；仅选后成对结构组合及深度/费用，保受限图、向量gate非稀疏执行、DP非实训保证、共享配方歧义与任务/吞吐反退，不采严格表达力/最优图/规模外或生产收益。未核图像素、代码或复现。root按原单段实际保存并完整局部自读，R87唯一非writer实际新增/完整直接两侧/本人注POST通过生效；仅同步既成，不预DAY。

- `SF-2026-ARXIV-2606-01509` — root，Daily2026-06-03补Jun02；[exact-v1](https://arxiv.org/html/2606.01509v1)，2+1+2=5。§3–7必要；精确条件边际不等真实无偏gradient，不采Eq8完整sparse实施recipe，所有直接反侧/准备与运行费用保留。必要原域/actual-owner/单段PRE经独立reader R37通过，现按原稿真实保存；未核实现或复现，独立reader R41唯一实际完整新增/直接完整两侧/本人注POST通过生效释放；仅行政同步既成，不第三研究或预DAY。

- `SF-2025-ARXIV-2509-15105` — Aristotle，Daily2025-09-20补Sep19；[Super-Linear exact-v1](https://arxiv.org/html/2509.15105v1)§3–5/T1–3、C.3/F/G/A.4/A.6/T8/A.7/Alg1，原2+1+2=5。root唯一首备→作者287唯一另一角色回原域actual采用→Einstein283仅角色复用；只采人工频率支持的专家预训/冻结与谱路由、重采样坐标分责。保Alg1未更新score_best非argmin、归一/网格接口未闭、周期/范数条件界、任务/模块/Top-k反退、人工先验与两阶段及全部候选/递归费用，不授通用频率本体/最优预测或实机净加速。未读B全证明/所有full-shot/TTM/图像素/权重/代码或复现。作者289原三项经Einstein285整体纯PRE通过；root本轮fresh独立窄授06502完整独立marker后/17837整段前及真正H2后/01666整注前，现按原技术稿真实保存，完整新增/直接完整两侧与本人注及notes完整保护组已实际selfread，限定diffcheck通过；Einstein288本项唯一actualPOST已通过，I38及指定正文/本人注窄位即时生效释放。本尾仅同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-01666` — root，Daily2026-06-03补Jun02；[exact-v1](https://arxiv.org/html/2606.01666v1)，6分。必要域：§3–4/D/E/H/J；结构容量不等token负载，dense mask不等训练提速；证据与反侧见本日SUP_MODEL_B5_SOURCE_20261024，独立reader R30–32对应Source/actual-owner/PRE通过。仅按原单段及唯一marker真实保存，未核实现或复现；独立reader R33已唯一实际核完整新增、完整直接两侧及本注，POST通过生效释放；本尾仅同步既成，不第三研究或预DAY。

- `SF-2025-ARXIV-2509-13093` — Socrates，Daily2025-09-18补Sep17；[GLAD exact-v1](https://arxiv.org/html/2509.13093v1) §2.1–4/式1–5、3.1–3/T1–2、4.1–3/F2caption有限必要，2+1+2=5/原输入与当前hidden两归一路由分布的逐帧凸混合差额深入。398→Helmholtz312必要实际采用通过，保global非全时域/身份监督、三expert全求和非稀疏、固定和幅度混杂、参数/位置变化及single/low-overlap反退、合成三人条件与全部费；未核音频/attention像素、代码或v4/复现，不授speaker因果解耦/完整训练recipe或SLO。原三项经Helmholtz322纯PRE通过，root本轮fresh独立新窄授后按原技术稿真实保存；Helmholtz330唯一actual完整新增/直接完整两侧及本人注POST已通过，I43生效且指定窄位释放；本尾仅同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2610-29355` — Daily2026-10-23，Oct22公开；SOURCE_MODEL4 U1必要exact-v1/actual owner与PRE经独立reader核准，按其唯一修正将始终完全投影收窄为按门控与强度削分量，沿2+1+2=5。root在完整SD-MoE后/ExpertWeaver前保存，保alpha/陈旧基/Adam与全费边界；未核完整artifact或复现，独立reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-25742` — Daily2026-10-21；exact-v1 §2.2/3.1–3.4/4.1–4.5/A必要更新预算，2+1+2=5。R130纠正临时fastweight以对齐hidden层间差更新、独立aux predictor才受executed support/amplitude之detachedresponse监督；保局部一阶条件/临时状态非模型更新、实测反慢与全部训练/dispatch费用，无code/复现。reader必要Source/actualowner/修后完整PRE通过，root精确条件授本位，已真实保存待一次actualPOST，不自签DAY。

- `SF-2026-ARXIV-2610-25999` — Daily2026-10-21；exact-v1 §3–5/T1–3/limits必要域，2+1+2=5。Topk前识别/独立600验证与后steering、effortproxy非正确率，保全部profile/校准/dispatch费与tokens非时延；无code/复现。reader R91必要Source/actual owner/完整PRE通过，root具名条件授本窄位，实际保存待一次actual POST，不自签DAY。 reader R96 已一次实际完整新段/直接完整两侧/本人注 POST 通过，本指定窄位已生效释放；上文待 POST 为过程态，本句仅行政同步既成事实，不第三核或预授 DAY。

- `SF-2026-ARXIV-2605-29714` — Daily2026-05-30补May29，2+1+2=5，具体可训router/更新域与费用反侧深入。exact-v1 §2–4/AppA/F/G必要Source及限定协议见本日SUP A11；保末层profile非通则、shared/阈值反退、全模型前向/驻留和异机费用，不采用完整FLOPs100×或零遗忘。未核代码/复现；reader R12日期/R21 Source/owner/原逐字PRE通过，root授本单段及本人注，作者保存后唯一非writer reader R25已实际读完整新增/完整直接两侧/本人注，真实POST通过，窄位释放；仅行政同步，不预DAY。

- `SF-2025-ARXIV-2509-05086` — Carson，Daily2025-09-09补Sep8；exact-v1 §3–5/Fig1–6/8/10必要文本/图注，2+1+2=5，设计反侧深入。只gate/固定expert/负载三门，保CNN/PGD人口与attackbudget未披露、集中因果未隔离、KL/entropy配方未闭/位置与专家数反退和全费，不授语言MoE/通用鲁棒或SLO。未读全部像素/核实现/复现；作者30/Zeno42必要Source/正式评分/具体owner/原逐字PRE通过，root本次授Auxiliary loss代理段后/探测段前唯一单段/独立marker/本人注，已按原稿实际保存；Zeno67一次实际完整新增/完整直接两侧/本人注非writer POST通过，指定窄位即时生效释放，不等root第三核。本注仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2610-22454` — Daily2026-10-20，Oct19窗；[exact-v1](https://arxiv.org/html/2610.22454v1) §2–6/§8/T1–3，3+2+2=7。只采prefill位置预算及form/content分账；保模板/物理末端混杂、有限保护反侧及短输入成本，不采通用selector、唯一sink因果或吞吐保证。root实际必要Source/owner PRE通过并授两段/本人注窄写；作者已真实保存，root已实际完整新增/直接两侧/本人note非作者POST通过（ROOT_REVIEW §4），本窄位释放。未核代码或复现，不授日级完成。

- `SF-2026-ARXIV-2610-22353` — [Daily 2026-10-17](../../papers/2026/10/17/README.md)，精确v1 §2–4及必要B.1/3/5–7；只采用选择/聚合分责的探索分支，保真实dispatch与effective support区别及比较混杂，不采普遍收敛或加速。必要独立Source见REVIEW R2；实际非作者写后复核已通过（本日REVIEW及root接纳）。

- `SF-2026-ARXIV-2605-00604` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00604v1)必要Source由独立reader R4实际完成，显式时间state与受控识别边界差额深入。只采受限协作/状态隔离验收，保固定切换cue、charLM预测loss反退、统一可靠度无额外收益和独立抽样不等Top-k；不采大型MoE无context/MTP错误/激活或延迟收益。root实际owner/逐字PRE通过；作者实际保存/读回，root C3非writer实际完整正文/两侧/本人注POST通过并释放窄位；作者仅行政同步既成事实并读回，不授DAY；未核实现/复现。

- `SF-2026-ARXIV-2604-23996` — Daily2026-04-29补Apr28自然日；[exact-v1](https://arxiv.org/html/2604.23996v1)§3.2–3.5/4.1/4.3/4.5/T2–6必要层，2+2+2=6，具体owner接口深入。softmodality代理→devicebins/MI与withinbin balance，不授modality真值或把异步时延全归MI；root必要Source/actual owner/逐字PRE通过；root非writer实际新增正文、完整前后邻接与本人注POST通过，指定窄lease释放，作者仅同步已发生行政状态。全费/反退/退路近文，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-04356` — Daily2026-04-08补Apr07；[REAM exact-v1](https://arxiv.org/html/2604.04356v1) §4–5，2+2+2=6，permutation-aligned artifact合并与逐层校准差额深入。非runtime裁route/无损/稀有任务importance；singleton、calibration人口/MC生成前沿、匹配重校准和回归费用保留。supp_apr08_reader必要Source/日门与真实正文、完整局部POST通过；本注待其实际读回，未核实现/复现。

- `SF-2026-ARXIV-2602-17004` — Daily `2026-02-21`；[Trinity exact-v1](https://arxiv.org/html/2602.17004v1) §2.3 Eq15–28、§3.3、§6；2+2+2=6，仅SMEBU幅度/软限幅/center/EMA反馈律的实际差额深入。六项联合/no-ablation与bias不进输出gate边界近正文，不采稳定因果、全部训练/推理速度或checkpoint已实现隔离。root必要原源/actual owner PRE通过并授窄锁；作者正文/完整邻接及末注已顺读，root非作者实际正文/完整邻接及自身末注POST通过，窄锁释放，未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-17798` — Daily `2026-02-24`；[GrMoE exact-v1](https://arxiv.org/html/2602.17798v1) §3.1–3.4/Algorithm1、Theorem2条件与§6.1。2+1+2=5，平方投影affinity的实际gap与独占温度/无collapse误读纠正深入；fixed-logit熵单调是通用softmax事实，uniformmixture/separation不自动成立，dense mixture不等稀疏执行。v1摘要2.7B与主要实验配置未充分对应，不补造版本归因；成本、负侧与linear共存近正文。root 必要原源/actual owner PRE通过并授单段+自身末注窄锁；作者正文/完整邻接已读，root 实际正文、完整邻接与自身末注非作者POST通过，窄锁释放。未核代码/复现，非日级Gate。

- `SF-2026-ARXIV-2602-12587` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12587v1) §2/Eqs12–17、§3/5及A.2。2+1+2=5，private head-slice routing/composition budget差额深入；Theorem2.2遗漏S内负项的中心反例隔离，不进入Books正面证据，probe非语义真值与TRACE反侧/执行费用近正文。root必要源/反例/actual owner PRE通过并授窄锁；作者已顺读实际单段/完整邻接，root实际正文/完整邻接/末注非作者POST通过，窄锁释放；未核实现或复现，不授日级Gate。

- `SF-2026-ARXIV-2602-12556` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12556v1) §3/common-unique投影、periodicSVD、Table1/3与必要配置。2+1+2=5，固定谱基的梯度分责深入；common tangent rank≤2k，刷新/optimizer后持续正交及semantic specialization未认证，任务反退/约5%训练吞吐代价保留。root必要源/actual owner PRE通过并授一段窄锁；作者已顺读正文/完整邻接；root非作者实际正文/完整邻接及末注POST通过，窄锁已释放。未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-10965` — Daily `2026-02-13`；[MoEEdit exact-v1](https://arxiv.org/html/2602.10965v1) §3、Tables1–3与必要配置。2+1+2=5，routing preservation设计反侧深入；只采用冻结router≠冻结输入、coupled output fit与exact-null/near-null分工，不采Top-k/全域严格不变、所有BCD收敛或跨方法公平性能。root实际必要原源与current owner/邻接PRE通过授Ch21窄锁；实际两段正文、前后邻接与末注已由root非作者POST通过，窄锁释放，日级未授；未核代码或复现。

- `SF-2026-ARXIV-2602-06154` — Daily `2026-02-10`；[exact-v1](https://arxiv.org/html/2602.06154v1) §2.2–2.4、§3必要对照/transfer、§5及A1。5=2+1+2标准审阅，root 必要原源与具体 owner 写前核通过；采用 nested expert prefix 与 full/random width 训练的分工，保留 clip 后非严格预算、校准和欠训练边界。GPT2/OWT、4×A100 DDP，MFLOPs不作实测 latency，未核离散梯度实现、未复现实验；root 实际正文/邻接及源注非作者POST通过，日级Gate未授。

- `SF-2026-ARXIV-2601-02144` — Daily `2026-01-07`；[exact-v1](https://arxiv.org/html/2601.02144v1) §4.1–4.2、Implementation Details、§6.6/Limitations，原2+1+2=5，现正文实现归属冲突触发受影响内容深入，不因此提高评分。纠正 memory value 为 Top-K softmax assignment、在线 assignment mixture/支持并集；logit mixing 保留为另一实现，未授全局最优或相似度即正确概率。root 必要原源和窄纠错写前及实际正文/图/末注 POST 通过，未复现。

- `SF-2026-ARXIV-2601-00457`（Experimental）：[exact-v1](https://arxiv.org/html/2601.00457v1)，§2、§3.1–3.4、§4、Limitations。采用 flattened-weight trace 与固定输入 quadratic form 的对象区别，以及参数代理不替代功能验收的受限反证；正文修正原文将 trace 称为“所有元素之和”的措辞。约130M、8 experts/top-2、6 layers、10K iterations；TinyStories 5 seeds、WikiText/PTB 3 seeds，未用辅助 load-balancing loss。WikiText 局部改善、PTB 高方差与 λ/架构限制保留，不外推所有正则化或统计独立；hardware/precision=`Not Disclosed`。root 必要原源、具体 owner 及实际新增正文/邻接的非作者写后复核通过；未复现实验。

- `SF-2026-ARXIV-2604-19835`（Experimental）：[exact-v1](https://arxiv.org/html/2604.19835v1)，§3.1–3.2、§4.2、§5.3。采用 utility-copy 与全训练路线成本分账，不采用凸 OCO 到非凸训练的收敛外推；固定 top-k 不能免除扩展状态/通信。source→owner经apr24_close独立核，实际新增正文已由apr24_close非作者写后核；未复现实验。

- `SF-2026-ARXIV-2604-20156`（Experimental）：[exact-v1](https://arxiv.org/html/2604.20156v1) §3–5/Table2–3/§10，Daily 2026-04-23。吸收 per-layer option mask、termination/deliberation cost 与原 token Router 分责，不采用真实卸载/节时收益。作者单一 gpt-oss-20b、4×H200 BF16+LoRA 训练、每 benchmark 200题，mask16 与8存在能力退步；只单训练 run，switch proxy 不等设备 residency 证据。apr20_resume 已非作者 source→实际 owner及实际正文/相邻段写后复核通过（`daily-20260423/V3_APR20_LAST_TWO_INDEPENDENT.md`），未复现实验。

- `SF-2026-ARXIV-2604-21330`（Experimental）：[exact-v1](https://arxiv.org/html/2604.21330v1) §3/Eq6–9/Algorithm1、§4.2 Table3、§5.2–5.4 Tables5–7、J.4。采用冻结 dense features、可训练辅助 router 到 student 的 stop-gradient KL 指导分支；末层、仅模仿及指导时长反例、teacher 资产和受限视觉实验保留。apr02 必要 source→实际 owner 采用复核通过；root 实际顺读新正文及其与负载代理、global/local balance 的衔接后，非作者写后复核通过，未复现实验。

- `SF-2026-ARXIV-2604-17228`：[exact-v1](https://arxiv.org/html/2604.17228v1)，Daily 2026-04-21；§3.3/§4/§5.4/§5.6/§6。采用 stability aux 与计算价值 teacher 的未来策略/部署 gate 分账，不把 mismatch 假说定为唯一成因。frozen backbone、低预算 seed 反例与 V100 窄壁时保留。apr02 必要 source→当前 owner 独立通过；实际正文及相邻衔接写后非作者复核通过（root），未复现实验。

- `SF-2026-ARXIV-2604-13508`，Experimental：[exact-v1](https://arxiv.org/html/2604.13508v1) §3.1–3.4 Eq7–13、§4.4/Table3。采用同 base 的 activation 分区初始化、第一层线性近似与 dense EMA / Top-k 条件分支；不采用 Eq7 已被最优求解、完整 FFN 保持或 router 熵即语义/吞吐保证。CLIP 校准域、rank 和 EESD 单独退步保留。root 必要来源→实际 owner 采用与真实正文/相邻衔接写后独立通过，未复现实验。

- `SF-2026-ARXIV-2604-14246` — [CoR v1](https://arxiv.org/html/2604.14246v1)，Daily `2026-04-17`。采用 §3.2.1–3.3/Eq3–9 的已激活hard-token virtual ablation→offline prior→runtime router融合，保留 Tables1–3 任务退步与active-count非等成本。复用 apr01 有效必要原文/当前owner PASS（daily-20260417/v3-reopen-notes.md「三项source→owner」收据）；root已对读采用定位/当前gap认可复用，root已实际顺读正文与两侧/复用有效必要证据后写后独立PASS；真实整合，本批章锁释放。

- `SF-2026-ARXIV-2604-08133`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.08133v1) §3.2–3.3、§4–6、Tables4/7、Appendix A.1–A.2。Alloc-L以逐层PPL sensitivity的加性surrogate做DP；Alloc-T在原候选内先每token保留floor、再分配剩余预算。Eq7候选大小与Eq9预算张力不采用最优保证；负载ρ=.93–.99不证明expert语义或EP通信收益。三模型、WikiText2及20任务受限，Qwen部分joint低于token-only；单H10080GB、随机prompt batch8/input32/decode128、五warmup/十次测量，不是生产SLO，精度/并发合同未完整披露。未复现实验；待root必要原文/实际正文写后独立复核，不代表整日报验收。

- `SF-2026-ARXIV-2604-06515`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.06515v1) §3.3、§4.1–4.3、§5.1–5.4/Tables1–4。norm change 是 final norm 减 initial norm，不是参数差向量范数；rare-feature 理论限二元单相关 token、初始 alignment 与定量位宽前提。final-norm proxy 只以重新初始化 Switch 检验；Mixtral各任务/低平均位宽有反例，不采用lossless或生产latency/SLO。未复现实验；必要原文、实际正文及相邻衔接的非作者复核通过（root），不代表整日报验收。

- 树形条件 FFN（Status: Experimental；`SF-2026-ARXIV-2604-08565`）：https://arxiv.org/html/2604.08565v1 ，§3、§5.1–5.2、§6 Tables 1–3、§7–8。硬二叉路径与节点输出共用响应，GELU 位置影响梯度偏斜；均衡不保证质量更优，统计剪枝需验收。125M 三 seed 对照与 OPT-1.3B/26B tokens 受限证据不能外推更大模型；FT 复用已有 Attention，不能视为从零训练同预算。§7 表格称单 A100 layer-level runtime，§8 又明确理论/模拟潜力及非 deployment-ready，因此正文不采用加速数字。训练实验精度、端到端输入输出长度/并发/Serving SLO 未由此证据完整建立；未复现实验。本次写后非作者原文、实际正文及相邻交接复核通过（root），尚不代表整日报验收。

- `SF-2026-ARXIV-2604-03592`（Experimental）：[exact-v1](https://arxiv.org/html/2604.03592v1) §3–5、Appendix C。exact preservation限fixed router与不交支持集；Qwen3-30B-A3B/Phi-3.5-MoE、single H200/BF16、batch2×acc8、lr2e-5；Phi Bengali46.89低于TopK49.51，pruning损伤他语。参数更新比例不能当总显存/服务收益，未复现实验；本次写后独立复核通过（root）。

- Instella-MoE，https://arxiv.org/html/2609.00791v1 ，§2.1.3、§3.3.1/Table13、§3.4 与 Appendix A：FarSkip 的 partial/outdated activation 属于架构变化，而不是同函数调度等价。200B tokens / 48K steps、固定设置与 seed 的单次对照只支持受限平均质量比较，各任务有升降；不采用未绑定完整 workload/SLO 的速度 headline，也不据此否定标准 MoE 内可行的通信重叠。

- `SF-2026-ARXIV-2604-00801`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.00801v1) §3.1–3.2、§4、§5、Appendix B 与 Limitations 支持 expert-local gate、bias、global density threshold 及受限训练/EP 结果；不支持“无需任何控制面”、已验证大模型迁移或生产 SLO。
- `SF-2026-ARXIV-2602-05711`（Status: Experimental）：primary=`arXiv:2602.05711v1`；Method=`§2 Methodology`；Evaluation=`§3.2 Main Results`；Non-proof=`§3.3 Ablation Studies`。只支持 Cartesian Product Router 与 expert-centric execution 在作者 atomic-expert 模型/实现中的机制和结果，不证明通用粒度最优或生产 SLO。
- `SF-2026-ARXIV-2602-07265`（Status: Experimental）：primary=`arXiv:2602.07265v1`；Method=`§3.4 Practical Algorithm`；Evaluation=`§6 Experiments`；Non-proof=`§7 Conclusion`。只支持所测 batch、speculative candidates 与 expert-parallel 环境中的共享 expert-set admission，不证明所有 batch composition 下保持质量或吞吐。
- `SF-2026-ARXIV-2602-19938`（Status: Experimental）：primary=`arXiv:2602.19938v1`；Method=`§2 Method: Replicate-and-Quantize for Efficient SMoE Inference`；Evaluation=`§3.2 Results`；Non-proof=`§5 Conclusion`。只支持所测模型中按 calibration 分离 load/importance、复制热点并量化以守住内存预算；不外推其他模型、精度、硬件或长期 traffic drift。

- `SF-2026-ARXIV-2602-17038` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17038v1) Phase-Aware Router/Temporal Consistency、实验 Tables2–4、Appendix B/C。2+2+2=6，实际原文纠正 learned contiguous expert-run 与显式 workflow phase 的混淆；single pooled K/V、hard argmax 温度、STE 及两个切换分母边界近正文。root 必要原源/actual owner PRE通过并授原两段/自身末注窄锁；作者正文/完整邻接已顺读，root非作者实际正文/完整邻接及自身末注POST通过，窄锁释放。未核实现/复现，不授阶段语义、宣传因果或生产收益，非日级验收。

- `SF-2026-ARXIV-2604-23036`（Status: Experimental）：exact-v1 支持 bias routing 与 always-active gated condenser 在作者 GPT-OSS/DeepSeek MoE SFT 合同中保留长尾 expert 信息；不证明低频 expert 的通用语义、跨模型最优 routing 或生产收益。https://arxiv.org/abs/2604.23036v1

- `SF-2026-ARXIV-2606-22325` — primary `arXiv:2606.22325v1`，All Routes Lead to Collapse。更正旧注的段名、实验对象与制品披露：Method=`arXiv:2606.22325v1 §2 Background and related work; §3 Attention as distance-based routing`；Evaluation=`arXiv:2606.22325v1 §4 The compensation signature in transformers; §5 The signature is not specific to attention`；Non-proof=`arXiv:2606.22325v1 §6 The hypothesis: what is invariant and what is not`。仅作集中与降秩的诊断类比，不采 MoE 正则收敛至相同吸引域的旧归因。原文脚注 1 列出[代码和数据](https://github.com/parzi-val/all-routes-lead-to-collapse)，未核代码、未复现。

- MoX: Efficient MoE Routing on Direct-Connect Topologies（arXiv:2607.20220v1；Status: Experimental）：https://arxiv.org/html/2607.20220v1
  - 证据边界：支持披露 topology/workload 假设下的 routing/tree algorithm 与 simulation/proxy 改善；不证明 deadlock-free 实现、故障行为、真实硬件时序，或相对 switch fabric 的普遍收益。

本轮联章 Review 明确 MoE 是第 16 章 Dense MLP 的条件化替换，不是 Sampling 的后继阶段，并区分有效 token states、padding positions 与 top-k expert assignments。既有 active/total parameters、load balance、All-to-All、`[B,T,E]` router shape、top-2 演算和 capacity 近似保持不变。Grouped GEMM 只作为 router 产生不规则 expert batches 后的执行接口，kernel 与通信融合仍由第49章及后续 Runtime 章节拥有。

Nemotron 3 Super 的公开报告为 latent-coordinate routing/expert compute 提供了一个受限实现案例；正文只吸收“state coordinate 决定 dispatch bytes”的长期机制，不保留模型规模、top-k、量化或跨 runtime benchmark headline。

Primary-source 校验入口：

- ConceptMoE（learned sequence compression before conditional compute；作者实验边界）:
  https://arxiv.org/abs/2601.21420
- Nemotron 3 Super Technical Report（Status: Experimental）: https://arxiv.org/abs/2604.12374
- EMO（document-scoped expert pool 与 versioned subset；Status: Experimental）:
  https://arxiv.org/abs/2605.06663
- ZEDA / Post-Trained MoE（zero-output dynamic-compute route；Status: Experimental）:
  https://arxiv.org/abs/2605.18643
- NVIDIA sync-free MoE fused kernels（SM100-bounded implementation evidence）:
  https://developer.nvidia.com/blog/boosting-moe-training-throughput-with-advanced-fusion-kernels/

- Noam Shazeer et al., "Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer", 2017: https://arxiv.org/abs/1701.06538
- Dmitry Lepikhin et al., "GShard: Scaling Giant Models with Conditional Computation and Automatic Sharding", 2020: https://arxiv.org/abs/2006.16668
- William Fedus, Barret Zoph, Noam Shazeer, "Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity", 2021: https://arxiv.org/abs/2101.03961
- Kimi Team, "Kimi K3: Open Frontier Intelligence", arXiv v1, 2026（受限系统案例）: https://arxiv.org/abs/2607.24653
- "Routing by Analogy: kNN-Augmented Expert Assignment for Mixture-of-Experts", arXiv:2601.02144（受限实验案例）: https://arxiv.org/abs/2601.02144
- "Towards Principled Design of Mixture-of-Experts Language Models under Memory and Inference Constraints"
  （受限 scaling-law 案例）: https://arxiv.org/abs/2601.08215
- ERNIE 5.0 Technical Report（elastic depth/width/sparsity；作者模型边界）: https://arxiv.org/abs/2602.04705
- TAOT（topology-aware expert replica placement；Status: Experimental）: https://arxiv.org/abs/2608.03676

### Daily integration evidence trace

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22798`：旧泛Source定位仅保provenance；本次Jun23补查已在router诊断段后实际采用rollout-pool routing-density选择的具体机制及失败边界，R47 PRE后保存。必要证据与写后状态以本日canonical后到记录为准，不由本注预签。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2607-20220:start -->
- `SF-2026-ARXIV-2607-20220` — Daily `2026-07-23`；primary `arXiv:2607.20220v1`；Books review `books-review:SF-2026-ARXIV-2607-20220`。

  **已吸收的语义增量：** 新增证据边界：Direct Evolution: source-to-destination unicast dispatch -> selected-expert multicast tree -> reverse-tree partial reduction under direct-connect congestion 该 delta 已进入 `books/part-02-model/21-moe.md#L242`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-20220:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-26052:start -->
- `SF-2026-ARXIV-2607-26052` — Daily `2026-07-29`；primary `arXiv:2607.26052v1`；正文锚点“从固定 Top-k 到受总预算约束的 Variable-k”。
  证据限作者披露的 matched-compute、两个 backbone 与任务，不证明 router mass 是通用不确定度或满足生产尾部 SLO。
<!-- daily-books-trace:SF-2026-ARXIV-2607-26052:end -->

- `SF-2026-ARXIV-2512-23995`：[exact v1](https://arxiv.org/html/2512.23995v1) §3.3/Eqs3–4、§3.4、§4.1–4.3/§5.3。采用输入分布、expert集中与placement条件共同决定device负载的反证边界；router覆盖模拟不等kernel延迟，remote平均TTFT不证明隐藏MoE身份、tail SLO或生产DoS。必要原源、限定命题及实际正文/邻接已由root非作者复核通过，未运行攻击或复现实验。

- `SF-2026-ARXIV-2601-10159` — Daily `2026-01-17`；[exact-v1](https://arxiv.org/html/2601.10159v1) §2.2/3.2/Table1、C1。6分 activation frequency 与 gate-perturbation/output-KL 分账的具体 gap 深入；不授 expert ontology、阈值或隔离语义因果，Top-k/renormalization/LoRA与预算限制近正文。未核实现或复现；root必要原源/owner写前通过，root实际两段/前后邻接及末注非作者POST通过，窄锁释放；日级Gate未授。

- `SF-2026-ARXIV-2602-09316` — Daily `2026-02-12`；[exact-v1](https://arxiv.org/html/2602.09316v1) §3.1–3.4/Alg1、Table2–5。具体 owner 差额受影响深入：rank/frequency shared-basis 与 sparse latent residual；不授全维无损、语义重要度或端到端吞吐。root 必要原源/具体 owner 写前通过并授窄锁；root 已实际顺读两段、完整邻接与本末注，非作者 POST 通过，窄锁释放。未核代码/复现，非日级 Gate。

- `SF-2026-ARXIV-2602-15521` — Daily `2026-02-19`；[exact-v1](https://arxiv.org/html/2602.15521v1) §3–4/Tables2–3、A2/F/L；2+1+2=5，激活 profile/shared 比例及 dense 切片转 softmax routing 的函数变化深入。全部权重、25% sparsity 掉分、校准/CPT/SFT 与单 GPU 固定并发限制保留，不授函数保持或总成本/SLO 保证。root 必要原源及 actual owner PRE 通过并授窄锁；作者已顺读正文/完整邻接，root 实际正文/完整邻接/末注非作者 POST 通过，窄锁释放，未核实现或复现，非日级 Gate。

- `SF-2026-ARXIV-2602-12746` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12746v1) 必要方法/关键控制/直接限制；2+1+2=5，具体owner差额定点深入。仅采用正文条件机制；相关理论/效果强保证隔离，成本与回退近正文。root必要原源/actualowner PRE通过并授窄锁；作者正文/完整邻接已顺读，root非作者实际正文/完整邻接/末注POST通过，窄锁释放，未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2601-14050` — Daily `2026-01-22`补查；[exact-v1](https://arxiv.org/html/2601.14050v1) §3/7.1–7.2/Table4/Limitations，2+2+2=6，具体owner差额深入。inference routing bias 与 post-training 更新域；不授语义owner或唯一因果，单模型/语言/profile/层级校准、浅深层反退与逐语言非全正近正文。root实际必要原源/owner PRE通过并授两段窄锁；作者实际正文/完整邻接顺读，root非写入者实际正文/完整邻接/自身末注POST通过，窄锁释放。未核artifact/复现，非日级验收。

- `SF-2026-ARXIV-2602-08404` — Daily `2026-02-11`补查；[TEAM exact-v1](https://arxiv.org/html/2602.08404v1) 完整§3/4。2+2+2=6，accepted 人口摊销与 new/hot→cold 双轮 expert 集合具体差额深入；Eq4 forall 近邻歧义、EA 空集合与 branch verifier 完整 recipe 未披露，不采用 exact 路由/分布/无 drift。SDAR30B-A3B/单 A10080GB、块32/accept.95/hot.7/距离3/四branches，数学任务退步、refresh4反侧与默认非全质量最优保留；precision/I/O/batch/concurrency/SLO/repeat CI未披露。root实际必要Source、actual owner与最小拟文PRE通过并授窄锁，作者已写与顺读完整邻接，root 非写入者实际853–885/新869完整邻接与1046自身末注POST通过，Ch21窄锁释放；未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2603-09453` — Daily `2026-03-12`增量；[exact-v1](https://arxiv.org/html/2603.09453v1)。2+1+2=5，具体Gaussian-logit残差/协方差→softmax均值→一次Top-k差额深入。作者实际§2–5/7、A.2/C.1–2/D.1–3/E；root实际§2–5/C.1–2/D.2/T7–8/E、日期及逐字PRE通过并授窄锁。MCQA accuracy/calibration反退、rawtemperature/OOD、VTSR proxy/index未闭合和全费用边界保留；作者实际写67/69两段并顺读，root非writer实际顺读55–97完整邻接、新两段和本人1052注并回对必要原证，actualPOST通过，锁释放。未核全部附件、实现/复现或完整SLO，不授DAY。

- `SF-2026-ARXIV-2603-18492` — [AIMER exact-v1](https://arxiv.org/html/2603.18492v1) §3–5/7、Alg1/Eqs3–7/Tables1–4；只采用三投影绝对均值/RMS的weight-only同层排序→删expert/router rows→保原top-k的条件分支。高ratio先删、代数界非质量界、random/任务/高裁比反侧、points与percent、scoring/loading/服务费用分账保留；不授功能冗余真值、全taskagnostic无损或端到端加速，未核代码/复现。

- `SF-2026-ARXIV-2603-27481` — [DyMoE exact-v1](https://arxiv.org/html/2603.27481v1) §3.2–3.5/Eq1–8、§4.1–4.3/Tables1–5及A1/B10，只采用扩expert池仍改变Top-K/归一人口与训练期old/new组分工的限定接口。Masked/raw辅助目标与detach未闭合，不混拼配方或授无遗忘；LLaVA7B/4H100/BF16/ZeRO2局部任务退步、阈值/容量增长及全费保留，未核代码或复现。

- `SF-2026-ARXIV-2604-00421` — Daily2026-04-03；[exact-v1](https://arxiv.org/html/2604.00421v1)§2–4/Tables1–2，2+1+2=5，仅采用last-E hidden routing与骨干学习分责；保fixedrandom/质量反侧、小参数份额、非batch均衡与完整费用，未核代码/复现。

- `SF-2026-ARXIV-2610-13370` — Daily2026-10-13，窗10-12；[exact-v1](https://arxiv.org/html/2610.13370v1)必要位置、采用边界与actual-owner差额见[本日模型证据](../../papers/2026/10/_sources/daily-20261013/model-evidence.md)。today_models必要Source与逐字PRE经root独立定点通过后授本局部/本人末注窄锁，today_models已最小写入；root已实际顺读新增正文、完整邻接、diff及本人末注，nonwriter POST通过，窄锁释放，不授DAY。保正文category preferred share非配额、强bias拔除失配与推理负载代价，必要位置与采用命题仅按本日对应family记录，未核代码、复现或生产SLO。
- `SF-2026-ARXIV-2604-08541` — [exact-v1](https://arxiv.org/html/2604.08541v1) §3–5/Limit；domain-reference expert-frequency提案与small softbias，保hard/mismatch/Top1反退、layer强度搜索和费用；JSD非因果，不授固定语义expert/感知纠错，未核实现/复现。

- `SF-2026-ARXIV-2604-17837` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17837v1) §2–5与A/B/C/Dsetup/E/F/H必要，2+1+2=5。只采用当前linearrouter input正交补对rawlogits的代数性质；Top-1 probe/路径聚类非因果充分或全路径语义唯一，shape/precision/population与SVD/probe费用近文。fresh实际必要Source与root actual owner/A50单段逐字PRE通过，作者按窄lease保存并顺读邻接；root实际非writer正文/完整邻接/本人注POST通过，lease释放，作者仅行政同步并实际读回，未核代码/复现或DAY。

- `SF-2025-ARXIV-2505-00216` — Noether，Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00216v1)，2+2+2=6。Ohm§36日期/current、§41受限Source/owner通过；本地HTML超时部分原件，§2–3/4.1–4.3/4.6/5已完整，A证明/C详细配置和B算法尾未采用。只采readout/mixture协调与同步权限/费用，保signed非概率、activation暴露、条件可解及不稳定/筛选反侧；主文/B可见式口径冲突不拼recipe。未看像素、核代码或复现；root实际逐字PRE通过并授指定单段/marker/本人注窄位，作者已真实保存并self-read，Ohm§44非writer完整新增/两侧/本人注POST通过，root实际完整消费并接纳整合、释放指定窄位；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2505-00415` — Daily2025-05-03补May2自然日；[exact-v1](https://arxiv.org/html/2505.00415v1)§3–6/AppendixA两算法/D.1–2及D.4必要层，2+1+2=5，expert内部meta-init选择/训练期增长和测试适配分责的具体差额深入。保步长heuristic条件、全features消费、容量/费用混杂、工业反退、test阈值/PA与时间支持，不授防负迁移、在线扩张或生产SLO。未核B全部专家推导/C全部合成式/D.3全图/E类比、像素/实现或复现；Ohm§51必要Source/5分及§52逐字PRE通过，root实际读完整稿/当前邻接并授指定单段/marker/本人注窄位；作者已实际保存/self-read，Ohm§54非writer完整新增/完整两侧/本人注POST通过，root已实际完整消费并接纳整合、释放该窄位；本注仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2610-22127` — Daily2026-10-17窗10-16；[exact-v1](https://arxiv.org/html/2610.22127v1) §3–6.5/Limitations必要，2+1+2=5。仅采用配对适配方向→expert提名→局部干预分责，保synthetic group偏好、test选择/重构误差、较弱迁移与双模型/字典/搜索全费，不授专家语义独立或persona满足。root实际必要Source/具体owner及最小PRE通过并授单段/本人注；作者已保存并自读，root实际正文/完整直接两侧/本人注POST通过。未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2507-00390` — Boyle，Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.00390v1) §3–5/Eqs3–8/T1–2及AppD必要域，2+1+2=5，小gap深入。仅采用保TopK/gate、校准常量替代expert输出的接口，不授frequency概率、Eq8重建最优/零样本均值、无偏/无损或通用加速；校准人口、额外恢复训练与真实反退近文。未核全部附图表/代码或复现；root§16必要Source/owner/12.1逐字PRE通过并授本位，Boyle实际保存并顺读完整两侧/本人注，root§22已实际新增全文/完整两侧/本人注非writer POST通过，整合生效、窄位释放。

- `SF-2025-ARXIV-2507-06567` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.06567v1)III/IV构造、V-C/VI必要，2+1+2=5。仅同层group固定通信费/缓存边际收益条件，不采全部非次模/greedy失败、近似率或仿真SLO/隐私；lowtraffic/历史概率、版本同步和全部费用保留。V-A/B完整算法证明/图像/实现未核、未复现，绑定/重估/退路是项目推导。Newton15/24实际必要Source/owner/逐字PRE通过，root仅授本单段/独立marker/本人注，已按批准稿真实保存并自读完整两侧/本人注，Newton28已实际完整新增/完整两侧/本人注非writer POST通过，指定单段生效释放；不授整日DAY。

- `SF-2025-ARXIV-2507-01351` — Noether，Daily2025-07-04补Jul3；[LTDR exact-v1](https://arxiv.org/html/2507.01351v1)必要§3–5/AppA/B/C原域沿Ohm40实际层复用，2+1+2=5，模态正则支持/额外expert预算接口深入。RPV非foreground/罕见语义真值，保Eq8/10尺度未闭、非等计算对照、单项质量/POPE/时延反退及全费，不授唯一recipe/普效/SLO。未看图像/热图/核实现/复现；Ohm43正式Source/5分/具体owner及逐字PRE通过，root已协调本指定单段与本人注；作者已实际保存，Ohm61已实际完整新增/完整两侧/本人注非writer POST通过，依root授权本项生效并释放指定窄位；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2507-06502` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.06502v1)§3.1–3.3作者实际，4.1–2/4.4–4.6/5必要Source复用Newton20实际非writer层，2+1+2=5。仅expert函数偏置/router分责；保符号/方差/复数歧义、非等参数/预训混杂与实际反退，不采真实谱、普效或速度。未看图像/核代码/复现，执行合同/回退为项目推导；Newton20/26必要Source/5分/具体owner/逐字PRE通过；root已协调本精确单段/独立marker/本人注，已按批准稿实际保存，Newton39已真实完整新增/直接两侧/本人注非writer POST通过，生效并释放本精确位；不代表整日DAY。

- `SF-2025-ARXIV-2507-07024` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.07024v1)§3–6/Tables1–3/A.2/D实际必要，2+2+2=6。只采共同anchor下localFFN/routerrow独训与参与撤销分责，保pairwise路由/可选proxy调优/分布和费用，模型移除非全知识删除、extraction非DP/安全/法律证明；同FLOP/data对照与任务反退保持。未读全制备/评测附件/像素、核代码或复现，依赖绑定/独立验收与回退为项目推导；Newton82必要Source/6分与逐字PRE通过；root已协调本指定单段/独立marker/本人注，已按稿真实保存，Newton86一次实际完整新增/完整直接两侧/本人注非writer POST通过，已生效并释放指定窄位；不代整日DAY。

- `SF-2026-ARXIV-2605-11689` — Daily05-14补May13，exactv1§3/5/A1–A2.2/C1必要，2+1+2=5；actual预算/activationratio/balance局部有具体有限反证gap。保activeFFN非完整等费、shared/hetero/densegranularity反例、smalltokenbudget/highn bias与dropless边界、5seed仅两配置/CE反侧；未核实现/复现，root实际必要域§2/3/A4/C1与完整owner/逐字PRE通过授唯一单段/本人注；其他作者域分开，root非writer实际完整新增/直接完整两侧/本人注POST通过并释放本窄位；仅行政同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-12476` — Daily05-14补May13；exactv1§2–6/8/A–B必要，2+1+2=5，assignedhidden centroid分支gap深入。保cross-Jacobian原系数不采、AdamW非scalarx/β非永非零、aux+z混杂、T1质量损、fi单位/emptyguard未闭不照recipe；全state/全费近文，未核实现/复现，root实际必要域§2/3/5/6/8/B与完整owner/逐字PRE通过授唯一单段/本人注；其他作者域分开，root非writer实际完整新增/直接完整两侧/本人注POST通过并释放本窄位；仅行政同步既成事实，不授DAY。

- `SF-2026-ARXIV-2610-05744` — Daily2026-10-07 Oct6；exact-v1 §3–4/T1–3/A4.4/A5T8必要，2+2+2=6。仅affinity-aware expert侧admission及Top-K/实际贡献集合分责；保定理假设、strict质量反退、Pro baseline OOM不可算有限倍率、硬件/precision Not Disclosed与全部训练/过滤费用，不采通用无损、代码或复现。oct11_missing必要Source/逐字PRE、root授权通过，作者已实际保存并自读；实际非作者POST另记，不预整日验收。

- `SF-2025-ARXIV-2509-09660` — Carson，Daily2025-09-13补Sep12；[exact-v1](https://arxiv.org/html/2509.09660v1)原9方法/主评价与安全反侧有效复用，Zeno31余A1必要Source及Carson R18一次非请求者采用，2+2+2=6，唯一MODEL-MOE Ch21。仅对立行为配对route频率差→全token开停集合接口；保关联非因果owner、snapshot冲突、不同开停预算、有限judge/效用分母与全部费用/原router退路，不采all-guardrails、alignment-faking或净速。未核全部prompt/图像素/实现或复现；Zeno43逐字PRE通过，root本次新授本原一段/独立marker/本人注，现已实际保存；Zeno45已一次实际nonwriter完整新增/完整两侧/本人注/限定diff POST通过，第6实际整合生效并释放该窄位；仅同步既成事实，不第三读或预DAY。
- `SF-2026-ARXIV-2610-28369` — Daily2026-10-22，[exact-v1](https://arxiv.org/html/2610.28369v1)§3–5/Table1–2、直接相关A3/5/6/7/8反侧，2+2+2=6，具体matched-compute/校准差额深入。保作者尽力重实现、局部动态胜例与Keff非E2E时间，未采用速度/质量百分比或通用静态最优。root必要Source与reader R12 Source/owner/PRE通过；实际写后见当日REVIEW，未核部署或复现。

- `SF-2026-ARXIV-2606-00761` — Daily2026-06-03补Jun02；精确v1必要方法/主要评价及直接反侧见MODEL首批，原5，具体差额深入。jun03_org_supp独立R4核必要原证/实际owner及原单段PRE通过，root完整目标/邻接实读后原样保存；采用正文所限近似/费用/反退，不授普遍无损、免费收益、实现核验或复现。独立reader R7已实际完整新增/直接两侧/本人注POST通过，窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2509-10377` — Carson，Daily2025-09-16补Sep15BJT；Zeno112首必要准备，本人REPAIR68一次实际采用exact-v1 §3–4/式1–13/Alg1/表1–8、AppA/B必要协议/C.2/C.3，2+1+2=5/唯一Ch21。只整expert不相容时的片段选择性迁移/重组粒度，保三矩阵对应单位、实际up/down匹配与阈值/精度/伪码冲突；不采参数cosine等功能、梯度局部独立、无界激活上界、无损或净Serving收益。全部制备与回归付费，未核像素/源码或复现；Zeno118原三项/完整邻接逐字PRE通过，root本轮fresh仅授68原三项后本人真实保存，Zeno121唯一完整nonwriter POST通过，I12即时生效/该窄位释放，不第三Source/书段或授DAY。

- `SF-2025-ARXIV-2510-16138` — Socrates，Daily2025-10-22补Oct21；exact-v1 §3/4.1/4.4/5/7/F.1必要，2+1+2=5，仅domain-vector proxy utility与非均值parameter propagation。保真实task非utility、求解/CPU transfer与频率全费；不采任意MoE收敛/无成本或全任务优势，未核proof/实现/复现，整体PRE/SAVE/自读/solePOST只本日canonical实际层。

- `SF-2026-ARXIV-2606-17816` — Daily2026-06-18补Jun17；精确17816v1，sole§93首次必要2–6/C4及其两SwiGLU解析反例复用。只采用normalized-sigmoid不继承softmax共同平移的负面设计修正，不采原Theorem4.7该子命题或完整invariant分类。root已算x1/w=(ln3,0)/E1=SiLU1/E2=.3SiLU2，平方loss下h导数约.00790095非0；不再第二Methods。其他独立命题未声称全核、争议重开只修正定义/证明/勘误，未核代码实训，原5不变；sole§99完整PRE通过，实际保存/自读/POST仅按canonical真实层。

- SF-2025-ARXIV-2510-16448 — Socrates，Daily2025-10-22补Oct21；exact-v1 §4/5必要，2+1+2=5，具体density/task分责gap深入；只AE/GMM路由与component状态消费者，保stop-gradient与CE/combine路径未核分界、rank独立/刷新、more-centers质量和reactivation反退、全费回退，不采严格无task梯度/语义均衡/通信收益，未核代码/复现。整体PRE/真实SAVE/完整自读/唯一actualPOST见同日canonical。

- SF-2025-ARXIV-2510-16411 — Socrates，Daily2025-10-22补Oct21；Tesla R25 exact-v1必要/R52差额复用；TopK共选→row-normalized EMA adjacency→gate混合/再TopK深入。保共选非语义因果、对称/双随机与谱理论桥未闭、图状态和双TopK全费，不采一般鲁棒/任意LLM无开销；未核实现/复现，整体PRE/SAVE/全自读/solePOST按本日实际层。

- `SF-2026-ARXIV-2611-03043` — Daily2026-11-04（Nov03BJT）；[exact-v1](https://arxiv.org/html/2611.03043v1)，2+2+2=6。首次必要/日期/actualowner及完整稿采用本日独立REVIEW R177具名实际读域，作者不冒称重复附件；仅采全token k份KV/loggate接口，偏向56B的结果依赖选例非普遍质量、非同active参数净加速。未核代码、复现或生产SLO。root已授本段+本人注窄位；作者实际SAVE后完整自读新增与直接两肩，实际POST以后到root记录为准，不预整日完成。

- `SF-2026-ARXIV-2606-26287` — Daily2026-06-27补Jun26；[GeMoE exact-v1](https://arxiv.org/html/2606.26287v1)首次必要§3–4/T1–5/A/B1/B3由SOURCE_ROOT完成，2+2+2=6。只独立counthead/entropy训练排序与身份-数量分责，保proxy非真值/MDL最优、平均k消融混杂、分项退步/T9均值差、margin口径未闭、权重驻留与全费；未核实现/复现。独立Source/PRE与真实POST以后到层为准。

- `SF-2026-ARXIV-2611-03655` — Daily2026-11-05窗Nov04，2+1+2=5；消费root R55唯一必要/actualowner/完整两段PRE，[exact-v1](https://arxiv.org/html/2611.03655v1)。作者实际读当前完整双肩及相关交接接受；仅输出支持而非权重正交/语义独立，两个LM run和单解释checkpoint/judge specificity、standardMoE较低loss/backbone-only计时与全费。未核实现或本人复现；窄SAVE/fullselfread后sole actualPOST按后到真实记录，不预I/DAY。

- `SF-2025-ARXIV-2511-07419` — Daily2025-11-12补Nov11；RoMA exact-v1 §3–5/Eq1–10/A3–4/A6必要由same sole R96首次实际备、writer消费，2+1+2=5，仅成功邻域路由结构正则-v-任务与runtime gap深入。保r_j detach/刷新/长度/空集未闭、oracle见gold非部署、常数路由反侧/冻结非函数固定、三MoE分项退步/层数标识冲突及全部费用；不混07396 cascade，不采天然task-expert真流形/全局最优/无损或净速。未核图像素/代码或复现；全文PRE/真实SAVE/fullselfread/同solePOST只本日后到层，不预签。

- `SF-2025-ARXIV-2511-06494` — Daily2025-11-12补Nov11；SeqTopK exact-v1 §2–5/Eq1–10/T1–5/B–D T6–9由writer首次必要、same sole R133实际独核/另算两反例，2+1+2=5。仅sequence support分配-v-causal已执行prefix预算gap深入；N3/K1累计1/2/4>3与future改早mask反侧保留，min/max与总额修复未闭不补recipe。不采不可导即无future、严格累计mK/同训练分布或热换无损；保T6五项退、decode−1.29%非严格<1%、完整cache/dispatch/训练回归费，未核图3代码/图像素/实现或复现。全文PRE/真实SAVE/fullselfread/同sole磁盘POST仅以后到canonical实际层为准。

- `SF-2025-ARXIV-2511-12609` — Popper，Daily2025-11-19补Nov18；exact-v1 §2.3.2/Algorithm1/4.5必要，原2+2+2=6，仅shared/zero-null与累计mass variable-k执行接口gap深入。保null非删知识、未闭Top1循环不照录、激活统计非隔离消融/全链SLO与全部训练/路由/dispatch费；未核artifact或复现。完整PRE/真实SAVE/fullselfread/同sole磁盘POST只据本日后到事实，不预签。

- `SF-2026-ARXIV-2611-06147` — Daily2026-11-06窗Nov05；exact-v1§3–6/A由nov06_org_china首次必要/非作者独证，原3+2+2=7，仅预算改变拒答行为与按位置切换/cache身份差额。保效应非全模型同向、heldoutDeepSeek未过非劣、固定N不普适及速度质量口径；未核代码/复现，不授生产防护。实际写后复核以本日canonical后到记录为准。

- `SF-2026-ARXIV-2606-27866` — Daily2026-06-30补Jun29；exact-v1 §3–5/B1–3/C1–3，2+1+2=5；same sole R45首次必要/作者采用，仅同perm后saliency/shared postrecovery与runtime条件差额深入；保非全budget全序、不同target独训更强、Mixtral局部反退、H200/SGLang吞吐非SLO及online全驻留/全费。不授精确budgetcontroller/代码复现。 PRE/actualPOST依本日REVIEW。

- `SF-2026-ARXIV-2607-05116`，[exact-v1](https://arxiv.org/html/2607.05116v1#S6)III–VIII-G必要，2+2+2=6；本段仅device组剪枝改被执行函数/scoremass非质量，完整placement实现留Ch40/runtime，不重复系统算法。保任务反退、阈值/布局身份、手选batch/SLO/通信反侧及全profile费；未核kernel/部署复现，root实际核完整PRE/两肩后授局部位，作者实际SAVE/fullselfread，root actualPOST待核。

- `SF-2025-ARXIV-2511-19822` — Daily2025-11-27补Nov26，exact-v1 Methodology/Experiments T1–5及current MoP/utils/mixedcalibration精确blob必要；2+1+2=5，仅domainprofile覆盖选择与单expert重要性分责差额深入。保数据混杂同mixed控制、任务反退、距离/Ward映射/脚本未闭与全费用，不授完整recipe/语义独立/普适speed。未运行artifact或复现；PRE/POST以本日后到实际记录为准。
- `SF-2026-ARXIV-2607-11444` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §3/4.1/math/data-scale/5/A标准必要与fixed-slot reinit-v同expert宽度差额深入。保conditional REAP/rare-support、parent-child独立非±扰动、routerrow改变/initialloss升、同shape非函数/时延保持、one-sided与inhouse反退及全部校准训练费；不采用science领域事实/应用结论、不授通用50%/.05或旧域无损。未核代码/复现；实际PRE/SAVE/selfread/sole POST以后到本日canonical计。

- `SF-2025-ARXIV-2512-06664` — Daily2025-12-10补Dec09；原2+2+2=6，soleR182 exact-v1 III-A–E/式1–20/Alg1/IV-A–D/TII–VII/V标准充分复用。仅prototype执行前route-v执行后β混合载荷gap深入；保Norm/坐标/未选h更新未齐、α L1恒定与熵常数不改梯度、双4090/各分割人口、K/原型数非单调与全费。未核全references/像素/源码/机器人复现，不采完整正则memory recipe/最优K/实车安全，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-06678` — Daily2025-12-10补Dec09；原2+2+2=6，soleR185 exact-v1 §4/Lemma1/Thm2–3短sketch/§5.1–5.4.2/式8–9/§6.1–6.6/T1–4/caption及实际Thm2短proof受影响域复用。仅离线gradientcluster/独立LoRA-vinput router consumer gap深入；保逐cluster方差反例/不同目标与upperbound不排序实轨、投影坐标未齐、SP3.9ms非全LLM/99.4非任务正确、多expert预算和全费。未冒Lemma1全证明/丢失math系数修正/所有附录/源码复现，不采uniform定理/无标签训练/普遍净速，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-12121` — Daily2025-12-17补Dec16，事前2+1+2=5；exact-v1§3–6/T1标准，soleR23 Source通过，仅config/namespace/custom-class→engine消费gap深入。BTX/BTS成熟算法不记新增；保Gemma3专家持续训练/LoRA与英语混比、2/3expert反侧、HF/regex版本依赖、vLLM优化缺项/crossarch仅future及全费用；不采任意shape兼容/原函数保持/已核代码或复现。完整PRE/真实SAVE/自读/sole actualPOST以后到事实为准。

- `SF-2025-ARXIV-2512-13996` — Daily2025-12-18补Dec17BJT；exact-v1 §3/4必要与PI/DRN消融由same sole R24标准实核，writer另读§3.1–3.2，2+2+2=6。只跨训练步平均反馈/层尺度与状态身份gap深入；阶梯/非收敛证明、峰值/任务反退、未闭数值边界和全部费用近文保。未核源码/复现，完整PRE→实际SAVE/自读→actualPOST仅按本日canonical后到事实。

- `SF-2025-ARXIV-2512-14080` — Daily2025-12-18补Dec17BJT；same sole R23实核exact-v1 §3–6/Alg4/G/H标准必要，writer另读§3.2/5.1–5.2/Alg4，2+2+2=6，只backward缓存粒度与TR/TC权限gap深入。H100BF16、FSDP2非EP、不同卡数非同费、temporary Y/小batch反侧与全部费用保，不采685B整模单卡/免费等价/TR普遍质量。未核源码/复现；完整PRE/实际SAVE/自读/actualPOST据本日后到事实，不预签。

- `SF-2025-ARXIV-2512-12880` — Daily2025-12-17补Dec16，2+2+2=6；§41/R58/R273必要标准与§170 exact-v1§3–6/E1–17/T1–8必要域复用，仅共享递归group末两投影LoRA完整FFN条件混合-v有损静态部署gap深入。保teacher/init/下游router预算混杂、30B非全费/1024域、分项反退、样本等权EMA人口未齐、非线性不交换/因子交叉项、T8四项退步/T7缺同模型unmerged对照及全费；不采merge恒等/普遍capacity因果/生成LLM提速，未核全实现/全图/运行复现，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-16248` — Daily2025-12-20补Dec19；exact-v1 §2/T1/Eq1/2.2及3.2–3.5/T2–3，2+1+2=5；R12/R21实际层复用，仅概率/count分离与阶段性稀疏训练时钟gap深入。保首8层较密/前90%后回1的有限配置、200B延续MMLU63.53<63.69、跨模型预算不齐及全部较密费用；未核全预训数据/代码复现，不授净推理速度。same sole R24完整PRE后writer窄SAVE，完整磁盘selfread/actualPOST据本日后到事实。

- `SF-2026-ARXIV-2611-17879` — Daily2026-11-17窗Nov16，exactv1§3–8/G1/G6–7narrative/N1Prop47必要，2+2+2=6；仅localpooling-v固定传播终态反转差额深入，Prop47完整定点证明，不扩全A–P。保orthogonal/isotropic/固定G理论域、neuralTF-vfree输入差与CIcross0非等效/非strictreversal、partialsharing可更好/route-label非因果及全费。未核代码/训练或图像素；PRE/SAVE/fullselfread/same soleactualPOST以后到实际层。

- `SF-2026-ARXIV-2611-19413` — Daily2026-11-18窗Nov17；exact-v1 §III/IV必要与双遍计算/价格主反侧，2+2+2=6，仅 prototype→expert 关联概率/成功step dispatch price 口具名差额深入。保 q/B 学习耦合、冻结 q 条件界非 TopK、近似双遍/eager 同一路比较、固定 probe 非生产负载、tiny/dense LoRA 不同人口及 Wino 反退与全费，未核代码/复现。主锚 S3.SS4 已实际核HTML存在；PRE/SAVE/POST依本日实际记录。

- `SF-2026-ARXIV-2611-18315` — Daily2026-11-17；exact-v1§3–5/A与B首段cost必要，2+2+2=6，只一般跨schema relationfoundation metadata-age路由/内容处理双输入差额深入，不纳具体科学/临床应用。保poolquery含value、label相关/训练梯度、LODO与外部encoder/targetFT、profile统计时窗未闭、T3微差/noFK反侧与batch口径/全费；不采全B timing或实现复现。PRE/SAVE/fullselfread/同solePOST仅后到真实层，不预I。

- `SF-2026-ARXIV-2611-18417` — Daily2026-11-17；exact-v1§4–5/T1–5必要，2+2+2=6，仅多来源检索条件与压缩genericoperator分责差额深入。保diagonalmoment非全最优、重复近似/keys与privatecore增长、orth非行为保持、同硬件长度/总费未闭及组件/逐task反侧，不采代码/像素/复现。PRE/SAVE/POST依真实后到层，不预I。

- `SF-2026-ARXIV-2609-09241` — Daily 2026-09-11 补 09-10；[exact v1](https://arxiv.org/html/2609.09241v1) §3.2–3.3、§4.2–4.3、§5.2–5.5/T2–4/T10。2+1+2=5；仅减配后的混合输出矩校准差额深入，未核实现、跨模型部署或复现。

- `SF-2026-ARXIV-2609-18916` — Daily 2026-09-18 补 09-17；[exact v1](https://arxiv.org/html/2609.18916v1) §3.2–3.6、§4.1–4.4、附录 A.2–A.3 与 Fig. S4–S5。2+2+2=6，仅共激活项改变整 expert mask 的差额加深：全 token 分母与实用共激活分母分开，范数代理不是有符号输出互补或真实 loss；离线校准、替换及归一化的行为和费用仍须独立核验。未核实现、复现或部署。
