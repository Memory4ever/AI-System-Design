# 第37章 Tensor Parallel

**Knowledge Tree:** Part IV Training System：模型能力如何产生
**Stable Knowledge Node ID:** `TRAIN-TENSOR-PARALLEL`
**Legacy Chapter:** Ch33
**Status:** 本版定稿

**Roadmap Intent:** 把矩阵计算切到多张卡上。

## 本章要回答的问题

第 36 章已经说明 Data Parallel 无法缩小单个 layer。当一个 Transformer layer 的大矩阵无法在单张 GPU 上容纳或高效执行时，怎样把同一次矩阵乘法分给多张 GPU，并让局部结果组合后仍等价于原算子？为什么 column/row partition 的通信位置不同？

本章的核心判断是：**Tensor Parallel 选择代数上可分解的 operator 维度，用局部 GEMM 与必要 collective 共同实现原算子。**它降低每卡 layer 参数与计算，代价是把通信放进每层 forward/backward 的关键路径。第 36 章定义 collective semantics、algorithm 与 topology 的公共语言；本章只回答 TP 怎样消费 AllReduce、AllGather 与 ReduceScatter 来恢复 operator 语义。

本章使用 `M` 表示展平后的 token rows 数，`d_in`、`d_out` 表示线性层输入输出维度，`p` 表示 TP degree。为便于矩阵推导，本章采用 `X [M,d_in]`、`W [d_in,d_out]`、`Y=XW [M,d_out]` 的行向量 convention。

## 为什么“把权重文件切开”不够

线性层：

```text
Y = X W

X [M,d_in]
W [d_in,d_out]
Y [M,d_out]
```

随机把 `W` bytes 平均分给两张 GPU，不会自动得到可组合计算。切分必须对应矩阵维度，并明确：

- 每个 rank 需要哪部分输入。
- Local GEMM 输出是完整值还是 partial sum。
- 下一 operator 能否直接消费分片。
- Forward 与 backward 在哪里 collective。

Tensor Parallel 是 operator graph transformation，不是 storage sharding 的别名。

## Column Parallel：切输出维度

按输出 columns 切：

```text
W = [W_1, W_2, ..., W_p]

W_i [d_in, d_out/p]
```

每个 rank 读取完整 `X`：

```text
Y_i = X W_i
Y_i [M,d_out/p]
```

全局输出：

```text
Y = concat(Y_1,...,Y_p)
```

如果下一操作支持 output-sharded layout，例如 elementwise activation，每个 rank 可以在本地继续计算，无需立刻 AllGather。只有 consumer 需要完整 `Y` 时才恢复。

Backward 时，weight gradient 可本地计算；input gradient 是各输出分片贡献之和，需要在 TP group 聚合。

## Row Parallel：切输入维度

按输入 rows 切 `W`，输入也按相同 feature 维分片：

```text
X = [X_1, X_2, ..., X_p]

W = [W_1;
     W_2;
     ...;
     W_p]

X_i [M,d_in/p]
W_i [d_in/p,d_out]
```

每个 rank 产生 partial output：

```text
Y_i_partial = X_i W_i
```

因为原矩阵乘法沿 `d_in` 求和：

```text
Y = sum_(i=1)^p Y_i_partial
```

因此需要 AllReduce 得到 replicated `Y`，或 ReduceScatter 得到后续需要的另一个 sharded layout。

Column parallel 的局部输出是不同 feature slices；row parallel 的局部输出是同一 `Y` 的 partial sums。这是两种 collective 不同的根源。

Row切分若还带bias，应该在partial sums归并后加一次`b`，或明确把bias分摊到各rank；每个rank都先加同一份bias再求和，会得到`Y+p*b`。也不能把任意非线性塞进求和前：`ReLU(-2+3)=1`，而`ReLU(-2)+ReLU(3)=3`。切分布局必须同时满足算子代数和下一个consumer的输入含义，不只是shape相同。

## 一个 TP=2 的 Shape 小例子

设：

```text
M = 4
d_in = 8
d_out = 12
p = 2
```

Column parallel：

```text
X   [4,8] replicated
W_1 [8,6]
W_2 [8,6]
Y_1 [4,6]
Y_2 [4,6]
concat -> Y [4,12]
```

Row parallel：

```text
X_1 [4,4]
X_2 [4,4]
W_1 [4,12]
W_2 [4,12]
partial_1 [4,12]
partial_2 [4,12]
sum -> Y [4,12]
```

每个 rank 只保存一半权重，但通信 tensor shape 取决于切法和相邻 layout，不等于权重分片大小。

再用一个真实数值看两种分工：`X=[1,2]`、`W=[[1,3],[2,4]]`时，完整输出是`[5,11]`。Column切分分别算出`[5]`与`[11]`，拼接即可；row切分分别得到`[1,3]`与`[4,8]`，必须相加。后者如果误用concat，虽然也得到了一个张量，却已不是同一层的结果。

选择通信还要问输出给谁：若下一算子能直接消费对应的列分片，`[5]`、`[11]` 可以留在两张卡上，不必先复制完整输出；若下一算子需要某一行的完整特征，散着的两份就是不完整的接口。Row 的 `[1,3]` 和 `[4,8]` 则还没得到任何完整输出元素，必须完成所需归约才可继续。这正是下文 MLP 能把 column-up、逐元素激活、row-down 连起来，却不能把原来的归约随意消掉的原因。

## Transformer 为什么组合 Column 与 Row Parallel

标准 MLP：

```text
X
-> W_up [d_model,d_ff]
-> activation
-> W_down [d_ff,d_model]
-> Y
```

可以让 `W_up` column-parallel，产生分片 intermediate features：

```text
U_i = X W_up_i
U_i [M,d_ff/p]
```

Activation 在本地执行，然后让 `W_down` row-parallel：

```text
Y_i_partial = activation(U_i) W_down_i
Y = AllReduce(Y_i_partial, op=sum)
```

把刚才的 `W` 当作上投影，取 ReLU，令下投影的两行分别是 `[2,−1]`、`[−1,1]`。第一张卡只知道自己的中间值 5，就能算出 `[10,−5]`；第二张只知道 11，就能算出 `[−11,11]`。两者相加得到 `[−1,6]`，与先拼成 `[5,11]` 再做下投影相同。关键在于第一张卡从来不需要把 11 乘到自己那行权重上。

这样中间 `d_ff` activation 不需要 AllGather，只在 MLP 末端聚合一次。Megatron-LM 的经典 TP 价值来自成对安排 operator layout，而不是独立切每个 linear 后立即恢复完整 tensor。

这里的AllReduce是伪代码：每个rank提交自己的partial，collective完成跨rank求和。它能放在activation之后，是因为前一层column输出保留了完整feature值、只是feature集合分开；不是因为activation可以穿过任意求和。Gated MLP也需要让up/gate在相同feature索引上分片，先本地逐元素相乘，再交row-parallel down投影。

当下游的 GPTQ act-order 要求不同的输入顺序时，若先按常规方式切 TP，再在运行时恢复这份顺序，就可能多做一次 AllGather。[TP-Aware v1](https://arxiv.org/html/2402.04925v1)对这对 MLP 投影可离线先按下游所需顺序排列中间 feature，再分片：上游 column-parallel 直接产出本 rank 所需的顺序，下游 row-parallel 的量化权重与分组元数据按同一映射交给消费者。若有逐元素 gate，两个生产分支须保持同一 feature 对齐；这不允许把重排穿过任意算子。省掉的是布局错配产生的 AllGather，末端仍要 SUM all-reduce。原文计时是指定 MLP shape 的简化 FP16 对照，不是 gated 量化服务或 Attention 的结果；重排不能合法折叠、消费者不接受布局或净收益不足时，保留原布局与显式转换。 <!-- source-family:SF-2024-ARXIV-2402-04925 -->

## Attention 怎样切 Heads 与 Projections

Q/K/V projection 的输出维度可以按 heads 切分。若 `H` query heads 能被 `p` 整除，每 rank 处理约 `H/p` 个 heads，并局部计算 Attention。

但 GQA/MQA 增加约束：

```text
H query heads
H_kv KV heads
```

当 `H_kv < p` 或不能整除时，KV heads 可能需要 replication、不同 group mapping 或受限 TP degree。不能假设任何 checkpoint 都能“一卡一个 head”。

Output projection 再把 local head outputs 通过 row-parallel reduction 合回 residual stream。

## Forward 与 Backward 的 Collective

TP communication 不只发生在 forward：

- Column-parallel forward 可保持 output shards，backward input gradients 需要聚合。
- Row-parallel forward 需要聚合 partial outputs，backward 可产生 input-gradient shards。
- Residual、dropout、LayerNorm 与 RNG 需要匹配 replicated/sharded layout。

Autograd library 可能把 collective 隐藏在 custom operator 中。分析 performance 时仍应恢复：collective type、tensor shape、process group 和 critical-path position。

从链式法则可以直接检查：column层的输出梯度分片为`G_i`时，`dW_i=X^T G_i`本地可得，`dX=sum_i G_i W_i^T`需要聚合；row层收到同一逻辑输出梯度`G`后，`dW_i=X_i^T G`、`dX_i=G W_i^T`本地得到对应分片。Forward中“拼接完整feature”和“相加partial”不同，反向传播也不能交换这两种含义；replicated的同一份逻辑梯度不应被额外重复累加一次。

沿上例反传，若损失就是第一个输出，则两张卡都从 `G=[1,0]` 出发。乘各自的下投影行，得到 2 和 −1；两个 ReLU 的输入都为正，梯度原样通过。再乘各自的上投影列，得到对同一输入的贡献 `[2,4]` 和 `[−3,−4]`，相加才是 `[−1,0]`。第二个坐标恰好抵消：只拿一张卡的结果会误判它影响损失，把两份 `G` 先相加又会把第一个坐标的梯度翻倍。

## 参数、Activation 与 Communication

理想情况下，目标 TP linear 的每卡 parameters 和 GEMM work 约缩小到 `1/p`。但：

- Replicated embedding、Norm 或部分 buffers 不缩小。
- Residual stream 可能 replicated。
- Collective bytes 不随 local parameter 同比例下降。
- `p` 增大后 local GEMM 变小，Tensor Core efficiency 可能下降。

所以 TP 首先解决单层容量，其次才可能提高吞吐。若 layer 本来适合单卡，过高 TP degree 常导致 communication 占比上升。

用 activation checkpointing 节省显存时，重跑前向可能也会重跑 collective，不能只预算 GEMM。[AxoNN 的 4D 并行分支](https://arxiv.org/html/2305.13525v2#S4.SS5)在 depth 并行中本要两次 all-gather 同版本的权重分片；它选择为部分层保留首次聚合结果，供同一步的重算前向读，省去第二次聚合而不省去重算本身。这里延长的是计算用权重视图的寿命，不是把被丢弃的激活又保存回来，也不是把视图变成下一步的参数真值。是否保留取决于聚合是否在关键路径、该视图会和哪些激活/临时缓冲同时驻留，以及下次消费是否仍是同一参数版本与布局。显存紧张、通信已充分被计算遮蔽或参数视图已失效时，释放后重新聚合仍合理；不能从减少一次通信推出任意 TP 配置都会提速。<!-- source-family:SF-2024-ARXIV-2305-13525 -->

也可以改变重算的边界，而不是延长权重视图的寿命。[Oases](https://arxiv.org/pdf/2305.16121v1#page=4)在同一 TP group 上将段尾的求和 `y = Σ_i x_i` 留在原前向执行，并保存与原步和布局一致的输出 `y`，供下一段重算使用。若本段反向只需要重建的局部状态，以及已经正确汇聚、各 rank 共享的同一逻辑上游梯度 `g = ∂L/∂y`，则各局部输入的梯度为 `∂L/∂x_i = g`，不必为本段反向再求一次段尾的 `y`。这不适用于缺了求和结果便无法重建的非线性或残差消费者，也不能省略原前向、必要的反向 collective 或不同下游梯度的汇聚。另一项调度是穿插独立子批来遮蔽仍要做的通信；它不减少通信次数，也要验证各 rank 的 collective 次序、依赖和执行资源。边界保存、驻留、重算与流调度要一起计费；依赖不闭合或预算不合时，保留原重算和正常通信。<!-- source-family:SF-2023-ARXIV-2305-16121 -->

## 为什么 TP 偏好高速互联

TP collective 位于每个 Transformer layer 的 forward/backward 中，消息频率高且同步。若每次 collective 延迟增加，影响会乘以 layer 数和 training steps。

一个粗略的关键路径模型是`T_layer≈T_local_GEMM+N_collective*latency+bytes/effective_bandwidth`，这里尚未扣除可重叠部分。增加p可能缩短GEMM，却未必降低消息次数或固定latency，较小矩阵还可能降低本地效率。因此“每卡计算减半”与“层时延减半”之间，隔着通信、重叠和kernel形状三项条件；这只是分账模型，不是具体collective算法的性能公式。

因此常见拓扑策略是把 TP group 放在 NVLink/NVSwitch 等节点内高速域，再用 PP/DP 跨节点扩展。这不是绝对规则；跨节点高速 fabric、模型 shape 和其他并行维度可能改变最佳映射。

如果先理解设计，不必从这里继续读完通信优化：转到[TP degree 的约束](#tp-degree-的约束)确认形状和实际收益，再看[小结](#小结)。若原本的单层已能高效放入一张卡，先不要为了缩短权重分片增加层内通信；深度本身装不下时，[第38章](./38-pipeline-parallel.md)会把开销改到阶段边界，这是另一种划分。

假如单层确实要用两台机器、每台两张卡，哪一次求和应该留在机内？沿用前面的 `X=[1,2]`、`W=[[1,3],[2,4]]`，把四张卡排成 `2 × 2` 的逻辑网格。第 `i` 行读相同的输入片 `Xᵢ`，第 `j` 列负责同一输出片 `Yⱼ`，每卡只乘自己的权重块 `Wᵢⱼ`。第一行算出 `1×1=1` 和 `1×3=3`，第二行算出 `2×2=4` 和 `2×4=8`。每列都要把部分和相加：`Yⱼ = X₁W₁ⱼ + X₂W₂ⱼ`。同列做一次 SUM AllReduce，第一列的两卡就都得到 5，第二列的两卡都得到 11。下一层若能直接读列分片，就不必再在同行做 AllGather；若每卡都要完整的 `[5,11]`，才需要这一步。

把这次乘法看作 MLP 的下投影，往前追一步：同行两卡需要的那份输入从哪来？[ATP 的二维切法](https://arxiv.org/html/2301.08658v1#S3)让上投影交换行列角色：输入按列分，同行两卡对同一组中间通道各算一部分，**同行求和后再做逐元素激活**，结果正好是下投影需要的那一片。若中间通道数能被 4 整除，改用 `4 × 1` 网格，上投影不切输入通道，这次求和就消失了，退回前面的一维组合。这里按图 5 的分片和式 (2) 判断归约方向；原文图 6 图注和 §3.2.1 对前向第一、第二维的说法与之相反。

现在把通道放大到 `h → 4h → h`。下面只估一次 MLP 前向的通信，数字是教学假设。设各次通信精度相同，`[M,h]` 占 8 MB，输入和输出布局都能与相邻算子衔接。两行各负责一半中间通道，所以上投影每卡提交 `[M,2h]`，即 16 MB；两列各负责一半最终通道，下投影每卡提交 `[M,h/2]`，即 4 MB。

两组同时归约若共用一个出口，就不能各按出口的峰值算。设两组并发时，每组的 AllReduce 有效带宽（每卡提交字节数除以耗时）在机内为 100 GB/s，跨机为 20 GB/s。两组等速，同一轮只计一次；两轮有激活和下投影相隔，先按串行相加。

| 四卡布局 | 上投影归约 | 下投影归约 | 估计通信时间 |
| --- | --- | --- | ---: |
| 同行同机 | 机内，16/100 ms | 跨机，4/20 ms | 0.36 ms |
| 同列同机 | 跨机，16/20 ms | 机内，4/100 ms | 0.84 ms |
| 一维，四卡只切中间通道 | 无 | 四卡整组，假设有效带宽 16 GB/s，8/16 ms | 0.50 ms |

只看这三项，先试同行同机。若机内和跨机的有效带宽对调，前两行的名次也对调；四卡整组的带宽要另测。若只把 token 行数减至原来的十分之一，按原带宽估算，第一行相对一维的优势也只剩 14 微秒。小消息更容易受启动延迟影响，带宽未必还能保持；局部 GEMM 换了形状，也可能吃掉这点差距。

ATP 用分层通信矩阵估计各组能分到的带宽，按预计通信时间选网格。原文 §5.3 的 PCIe 配置仍需实测校准；在[图 11(d) 的 16 卡跨机对照](https://arxiv.org/html/2301.08658v1/t4-mesh.svg)中，未开启通信优化时，`8 × 2` 网格的每卡吞吐（TFLOP/s）相较 `16 × 1` 只在最大模型 M4 上略高，在较小的 M2、M3 上反而较低。实际选型要在目标消息大小和并发度下量带宽，计入边界布局转换，对照局部 GEMM、未被计算遮住的通信和含反传的整步耗时。若共享链路仍拥挤或小矩阵效率下降，保留一维划分。<!-- source-family:SF-2023-ARXIV-2301-08658 -->

当 GEMM 与 collective 必须交换数据时，可按 tile 的实际生产和消费边界重叠，而无需等整个 GEMM 结束。[FLUX 的受限实现](https://arxiv.org/html/2406.06858v1#S3)在 GEMM 尾部写出 ReduceScatter 的局部贡献，发送完成后接收端仍须完成所需归约。AllGather 则由异步搬运填入接收缓冲，并在数据到齐后发信号。GEMM 只在相应输入可读时启动该 tile，通信分块大小可以独立于计算分块。调度要对齐各 rank 的发送顺序与消费者，并在读取结束后才重用信号和缓冲。远程访问、轮询、归约和完整层耗时都应计入，受测 H800 的小矩阵已有反收益。互联、布局、同步或净收益不合时，保留整块 collective 与独立 GEMM。<!-- source-family:SF-2024-ARXIV-2406-06858 -->

高速互联并不会消除 AllReduce 与下一个算子之间的依赖，不过可以改变归一化发生的位置。常规做法先让每张卡得到相同的完整输出，再各自做 RMSNorm。如果 ReduceScatter 沿 token 行切分，每个归约后的本地行已经拥有完整的 hidden 向量，便能先计算该行的 RMSNorm，再把归一化后的行 AllGather 给其他 rank；若切的是 hidden 维，就不能只用本地平方和代替完整行的统计量。[TokenWeave](https://arxiv.org/html/2505.11329v1#S3.SS2)把这三步融合，在 H100/NVSwitch 的受测实现中减少归一化的冗余和中间读写，并用少量 SM 处理一组 token 的通信与归一化、让另一组继续计算。

这个交叠仍需尊重前缀先于后缀的依赖，也要检查拆分后的两个 GEMM 是否因不满的执行波次反而变慢。单独把 AllReduce 拆成两个调用也可能抵消省下的归一化；没有合适的互联、行布局或可重叠计算时，保留原 AllReduce 后本地 Norm 仍合理。论文的 BF16 融合归约和受测推理结果不证明跨硬件、训练反传、任意小批量或不同归约次序逐位等价。

<!-- source-family:SF-2025-ARXIV-2505-11329 -->

若要减少传输字节，先看压缩后的消息还能不能按原规则相加。把 row parallel 的局部贡献记作 $Y_i$。各 rank 共享同一个无偏置线性投影 $P$ 时，$\sum_i(Y_iP)=(\sum_iY_i)P$，所以可以先投影，在较窄的空间做 SUM AllReduce，再解码。等式只保证得到了和的投影，不保证解码能找回丢掉的方向。若各卡独立取 Top-K，第一张卡的最大值可能在第 3 列，第二张卡的却在第 7 列，按发送顺序相加就错了。[一项 Megatron-LM 实验](https://arxiv.org/html/2301.02654v1#S3.SS2)改用 AllGather 交换值和索引；接收端仍要按原坐标合并各卡保留的贡献。

即使保住原 collective，编解码也可能比省下的通信更慢。该实验在两台不同配置的四卡 V100 机器上做 BERT Large 微调，TP 为 4 时，同一降维方案在 PCIe 机器上缩短了迭代时间，在 NVLink 机器上反而延长。这里不能把差异全归因于互联，也不能拿另一组 TP、PP 各为 2 的质量结果来担保前者无损。若表示不能正确合并，或整步耗时与质量不能同时达标，就保留原精度的归约。<!-- source-family:SF-2023-ARXIV-2301-02654 -->

高速互联之外，还可压缩每次传输的activation，但缩成四位并不等于整个collective少花四倍时间。[一条受限FP4通信分支](https://arxiv.org/html/2611.04323v1#S3)将张量切成微组，保存局部尺度，在变换域量化后把相邻四位码装成字节；接收端必须恢复同一group、scale与逆变换。旋转的组内阶段可用warp shuffle，跨warp阶段则要共享内存和同步，因此组大小同时决定误差、metadata与执行成本，不能只按压缩率选择；这也不意味着计算GEMM使用同一四位格式。

验收应在同一训练配置下联合报告吞吐、loss及下游能力，分别检TP与PP的可隐藏通信量。受测单节点H100/Qwen7B中，较粗组的最高TP速度伴随明显质量损失，PP则几乎不加速；不能把不同组的速度与质量拼成一个无损点，也不能由两级尺度公式认定每个组件都独立有效。双向量化/旋转、packing、scale传输和完整训练回归均付费；尺度、精度或摊销不合时，保BF16、较细组或已验高精度压缩，不以更少通信bytes批准收敛不变、多节点扩展或生产收益。<!-- source-family:SF-2026-ARXIV-2611-04323 -->

## 网络从搬运字节到受限计算

<!-- semantic-body-binding:SF-ACCELERATING-MOE-WITH-DYNAMIC-IN-SWITCH-COMPUTING-ON-MULTI-GPUS:start -->
<!-- semantic-body-binding:SF-TOWARDS-COMPUTE-AWARE-IN-SWITCH-COMPUTING-FOR-LLMS-TENSOR-PARALLELISM-ON:start -->
普通 collective 把 switch 当作透明传输设备，语义简单、fallback 清楚；MoE 热点与多内存寻址使部分 reduction/aggregation 可以下沉到网络，但此时 switch 不再只是 byte transport，而是受 ISA、片上容量、拓扑与 runtime schedule 约束的 compute owner。可执行计划必须同时描述模型 kernel 的 memory semantics、允许下沉的算子、switch state/capacity、通信顺序与普通 collective fallback。

In-switch 计算可以减少端点流量和热点等待，却引入硬件专用性、状态溢出、可观测性与故障恢复问题；communication-centric reduction 若与 LLM kernel 的读写语义不匹配，局部带宽收益会被额外搬运或同步抵消。硬件不支持、容量不足、算子不等价或故障时，应恢复标准 NCCL/RCCL collective。它是 TP/EP 通信计划的条件分支，不是网络对模型语义的接管。[受限证据：arXiv:2605.05607v1、2605.05628v1]
<!-- semantic-body-binding:SF-ACCELERATING-MOE-WITH-DYNAMIC-IN-SWITCH-COMPUTING-ON-MULTI-GPUS:end -->
<!-- semantic-body-binding:SF-TOWARDS-COMPUTE-AWARE-IN-SWITCH-COMPUTING-FOR-LLMS-TENSOR-PARALLELISM-ON:end -->

### 扩大 Scale-up Domain 会放大同步尾部

更大的高速互联域降低单次 collective 的平均传输成本，却不会消除不同 rank 的到达时间差；barrier 等待会把最慢路径扩散到整个 step。并行度选择因此必须把计算时间、collective service time 和 synchronization tail 分开核算。旧方案在负载均匀且通信占主导时仍合理；当专家路由、输入长度或硬件噪声扩大尾部时，继续扩域可能反而降低有效吞吐。
<!-- source-family: arxiv:2608.22503v1; semantic-body-binding: scale-up-synchronization-tail-tax -->

故障还可能让同一个 DP job 的副本使用不同 TP degree。整组摘除简化了梯度对齐，却会丢掉故障组内仍健康的 GPU；让部分副本继续用较低 TP 时，相同 rank 号已不保证持有相同的逻辑梯度切片。[Nonuniform Tensor Parallelism v1](https://arxiv.org/html/2504.06095v1#S3.SS1)把计算布局与同步布局分开：健康副本先在本组高速域内把梯度临时重分到与低 TP 副本匹配的逻辑切片，再做跨副本归约，之后恢复原计算布局。普通 checkpoint 重分只说明能换布局，不解决每轮归约前后的搬运或同步尾部。两台 DGX-A100 的原型显示末次反传可遮蔽部分重分成本，不保证完全隐藏；32K B200 近零吞吐损失是带故障分布、batch 或机架功耗条件的仿真。部署仍须核切片身份、样本量与归约权重、临时显存和较慢副本的整步耗时；无法保 batch 或布局/功耗预算时，保留摘除并重配健康副本或恢复均匀 TP，不以健康 GPU 数量替代整步训练进度。<!-- source-family:SF-2025-ARXIV-2504-06095 -->

### Optical Interconnect 也有物理控制回路成本

光互联的名义带宽不能直接替代训练 step time：MoE 的突发通信会触发调谐与热稳定过程，使链路在完成逻辑路由之外还承担物理控制延迟。规划并行度时要把 tuning、thermal stall、故障恢复和流量形态纳入 collective contract。跨层模拟可以揭示风险，但在真实 wafer-scale 训练验证前，只能作为 placement 的约束，不是确定的性能收益。
<!-- source-family: arxiv:2608.24637v1; semantic-body-binding: optical-interconnect-control-loop-cost -->

## TP Degree 的约束

提高 `p` 前要检查：

- `d_model`、`d_ff`、`H`、`H_kv` divisibility。
- Local GEMM dimensions 与 kernel alignment。
- KV head replication。
- Vocabulary/embedding partition policy。
- Sequence Parallel 是否配套。
- TP group 是否落在预期 topology。
- Checkpoint 是否支持目标 layout。

合法配置不等于高效配置。可以从满足单层容量的较小TP degree开始搜索，再用profile比较吞吐、时延和显存；这不是最优度定理，也不应默认用满节点内全部GPUs。

模型结构尚未冻结时，可反过来用交付布局约束设计：分别为训练和目标部署拓扑枚举各自可行的布局，再筛选宽度、头数与 FFN 维度，使每个目标都至少有一套合格布局。两端不必用同一个 `p`；若不同，要验证权重重分片与数值回归。[模型与硬件协同设计的受限对照](https://arxiv.org/html/2401.14489v1)说明全局 FLOPs 相近也会落到不同的单卡 GEMM 形状和执行波次。实际选择还要验本地 kernel、KV 复制、通信、显存及端到端质量与性能；整除和单卡微测都不能代替这些检查。模型已定时，仍按上面的办法从较小的合法 TP degree 开始比较。<!-- source-family:SF-2024-ARXIV-2401-14489 -->

## Sequence Parallel 与 Context Parallel 的边界

**Tensor Parallel** 主要切 hidden/features 与 layer operators。

**Sequence Parallel** 常在 TP region 内切 LayerNorm、Dropout 等部分 sequence activations，减少 replicated activation memory，并在 operator boundary 执行 gather/scatter。

**Context Parallel** 将完整 sequence blocks 分到 ranks，并为 Attention 组织跨 rank KV/context communication，目标是更长 `T` 的 activation 和 Attention workload。

三者都可能涉及 `[B,T,d_model]`，但 ownership、collective 和适用 operator 不同。

序列分片也不一定意味着所有参数仍有同样的复制范围。[LSS 的位置表例子](https://arxiv.org/pdf/2311.02382v1#page=7)里，同一序列的两个 rank 使用相同的普通权重，却持有可学习绝对位置表的不同全局行：普通权重要汇总两段 token 的梯度，两个位置分片不能按相同的本地下标相加。另一数据副本若持有相同的全局位置行，这些行的梯度仍须彼此汇总。归约前应按全局参数身份确定分组，并使局部 loss 的有效 token 分母与归约的 sum/mean 约定一致；如果位置表实际在各 rank 复制，就按复制参数处理，不能把这个例子套到没有这张表的 RoPE 上。<!-- source-family:SF-2023-ARXIV-2311-02382 -->

切好 token 后，还要决定外层 activation checkpoint 留在哪。若只留 Transformer 层输入，为反传重建后续激活时，就可能重跑整次 attention 前向，再付一次跨 rank 通信。[LightSeq 首版 §3.3](https://arxiv.org/html/2310.03294v1#S3.SS3)在前向保存分布式 attention 输出和逐 query 的 softmax 归一化统计量（log-sum-exp），省掉这次外层完整前向回放及其通信；它不保存整个注意力矩阵，attention backward 仍要重算各块贡献，并取所需的远端 K/V。Table 3 在单节点 8 张 A100、batch size 1 下比较 Hugging Face 的层级保存与作者方案：每卡 2K token 时端到端耗时从 1.29 增至 1.36 秒，每卡 32K 时从 76.38 降到 58.46 秒。应在相同 attention、mask、拓扑与序长下比较额外激活驻留、仍暴露的通信和完整训练步耗时；显存不够或实测不划算时，保留原 checkpoint 边界。<!-- source-family:SF-2023-ARXIV-2310-03294 -->

即使所有输入都是文本，等分 token 也不等于等分有效计算。单条长度为 8 的因果序列中，位置 `i` 从 0 开始，第 `i` 个 query 有 `i+1` 个可见 key。两个 rank 各持连续的四个 query，合法 query-key 对分别为 10 和 26；若按奇偶分配位置，则变为 16 和 20，总数仍是 36。在按轮传 KV 的实现里，提前算完的 rank 仍须等同轮较慢的 rank；能跳过整块已屏蔽的 tile，才有机会把位置重排变成少算，而不是只把工作换一张卡。

[Striped Attention 的受限对照](https://arxiv.org/pdf/2311.09431v1#page=4)沿用环传，但每个 rank 拿原位置对 rank 数取模得到的一组 token；重排时对齐位置 ID 与训练目标，mask 仍以原全局顺序决定可见性。原文 Figure 6 的 1B 模型和 262,144-token 训练在 8 张 A100 80GB、`(2,4)` mesh 上从 1,118 到 1,581 tokens/s；大部分算术采用 BF16，GPU 核心 attention 的矩阵乘为 TF32。§3.2 的最小 GPU block 因 tile 粒度没有节省计算。这不减少合法注意力对数，也不自动减少 KV 传输量。实际选择还应核重排、输出/目标对齐、tile 与拓扑；短序列或不能跳过足够 tile 时，保留连续切分。<!-- source-family:SF-2023-ARXIV-2311-09431 -->

切分 Context 时，还要先确认「等量」指什么：一个视频占位符可展开成多枚视觉 token，按占位符等分，不能保证视觉编码或语言 Attention 的负载均衡。[LongVILA 的受限 CP 分支](https://arxiv.org/html/2408.10188v1#S3.SS2)先按帧平衡视觉编码，展开后再按 token 重分片；节点内通过 All-to-All 切 head，节点间用 ring 交换 KV。两次切分服务的算子不同，dummy padding 要从 loss 排除。8B 模型在 32 张 H100 上的纯文本主对照不能证明多模态端到端收益；视频 caption 消融只比较两阶段切分和按图像一次切分。输入较短、拓扑不匹配或重排开销盖过负载收益时，规则 CP 或单阶段切分仍合理；执行时装得下的长度，也不等于模型能可靠回读的长度。<!-- source-family:SF-2024-ARXIV-2408-10188 -->

## 算子和状态变化后，重新确定切分边界

### Consumer 不需要完整 Tensor 时，只同步充分统计量

常见实现会在 operator boundary 先 AllGather 完整 feature，再执行 normalization；这在 consumer 确实需要每个
element 时语义清楚，也容易复用成熟 collective。但某些算子只依赖跨 shard 可加的统计量。以 hidden dimension
分片的 RMS QK-Norm 为例，每个 rank 可以先计算本地平方和，只归约全局 scalar，再在本地 shard 上应用同一
normalization factor：

```text
sharded Q / K
→ local sum of squares
→ scalar reduction across TP ranks
→ local scale / weight application
→ keep Q / K sharded for the next consumer
```

这里的演进不是“用小消息替代所有 AllGather”，而是先从 consumer semantics 推导最小 payload。若下一算子需要
完整 tensor、统计量不可分解、通信 latency 由固定开销支配，或专用 persistent kernel 的 occupancy / peer-ordering
风险超过收益，恢复完整视图仍更合理。Scalar reduction 还会把 synchronization 放进每层关键路径；为重叠本地
elementwise work 而限制 resident blocks，又新增 topology、launch configuration 与 deadlock-safety contract。

SwiftQK 在 RTX 3090 与 4/8×A100 NVLink、指定 OLMo/OLMoE 与 ShareGPT contract 上为这条 algebra-first
communication 路线提供 `Status: Experimental` 的实现证据；它不证明跨 PCIe、跨厂商 GPU、任意 Norm axis 或
任意 precision 都有相同收益。长期原则是：**TP collective 应恢复下游算子真正需要的数学信息，而不是习惯性
恢复完整 tensor。**

以一个被分成p份的D维向量为例，RMS因子来自`sum_i sum_j x_(i,j)^2 / D`：每份只交本地平方和，归约后各自乘同一个全局因子，再应用对应的可学习scale。这是每个待归一向量各有一份统计量，不是整批Q/K只共享一个scalar；若只算各shard自己的RMS，会把同一向量的不同部分用不同尺度归一，改变原算子。若把中间向量 `[5,11]` 先做这样的归一化，暂取权重为 1、忽略 ε，共用的除数是 `√((25+121)/2)=√73`，两个分量仍是 5∶11；各自归一却会得到 `[1,1]`。这时虽然不能像 ReLU 那样完全本地算，仍不用交换两个分量本身。

这也划出了延后规约的边界。若各 rank 先把本地 partial 加到各自的 residual、隔若干模块才收到其他 rank 的 partial，下游非线性先消费了不完整的状态；这是改变模型函数的近似分支，连续分片不再只是可互换的权重布局。可以先保留 KV 分组，重排相邻 FFN 神经元，把更依赖本地 head 的神经元与它放在同一 rank，再做蒸馏适配。[有限 DTP 对照](https://arxiv.org/html/2609.13846v1)中，两种亚十亿参数模型只在单 GPU 上模拟四 rank、延后一模块；配平训练设置后，追平指定 KL 所需步数的改善主要来自 FFN 重排，单独换 KV 布局没有可测的稳定增益。布局搜索、再训练和真实跨卡传输都要计费。要求原函数等价或不能接受质量回归时，保留普通 TP 规约；少训练步不证明真实网络或服务更快。<!-- source-family:SF-2026-ARXIV-2609-13846 -->

### SSM Tensor Parallelism 必须按 Recurrent State 与 Convolution History 切分

Transformer TP 按 projection/head 维切分，在算子主要是 GEMM 与 Attention 时拥有清楚的 column/row 代数；SSM 层把 recurrent state 与短 convolution history 带入 token-by-token execution，若仍只切 parameter matrix，跨 rank 重建 state 会把通信重新放回每步关键路径。更合适的 layout 先沿独立 channel 共同切分参数、recurrent state 和 convolution cache，使每个 rank 本地推进自己的 state shard；packed parameter stream 保持相同 channel identity，只有真正需要的边界才 collective，必要时再对残余 AllReduce 使用经验证的量化分支。

state/cache shard owner 必须记录 sequence、layer、channel range 与 generation，TP runtime 只能按相同 layout 更新；serving state 恢复还要同时重建参数布局和两类运行状态。它减少同步，却受 channel divisibility、load balance、模型变体和 cache layout 限制；state coupling 不可分、短序列或通信不是瓶颈时，replicated state/普通 TP 更简单，量化 collective 失败质量 Gate 时必须回退全精度。`arXiv:2602.21144v1` 的 exact-v1 只支持作者对 Mamba、Falcon-Mamba、Zamba inference 的 channel-wise split、cache locality 与所披露 A6000/A100 实验；本章只吸收“切分必须服从 operator state”这一代数边界，不把部署结果外推为训练正确性、收敛或 checkpoint 证据。

<!-- source-family:SF-2026-ARXIV-2602-21144 -->

### 低秩边界与不规则Tile的组合

若模型已经将大线性层因子化为低秩的`d→r→d`，成对布局的边界还可以跨过原来的低秩层对，而不继续沿很小的`r`切分：先对`r→d`做column-parallel，再对后继`d→r`做row-parallel，让中间大hidden保持分片、末端只聚合低秩载荷。[BOOST的受限BTP分支](https://arxiv.org/html/2512.12131v1#S4.SS1)改变的是已有低秩网络的通信边界，不是把dense模型无损变成低秩模型；收益取决于`r/d`、GEMM形状和中间算子能否正确消费分片。跨shard的RMSNorm仍须先归约平方和、取得同一个全局尺度，再进入后继GEMM，原文明确的Sync分支可以承担这份同步开销；各rank先用不同局部尺度算GEMM、求和后再乘某个rank的修正因子并不一般等价，不能从单个局部项的恒等式批准Online恢复或整包同函数加速。

用前文的 `[5,11]` 看为什么求和后难以补救。仍忽略 ε、令归一化权重为 1，取后继投影的一列为 `[1,−1]ᵀ`。先按全局 RMS 归一，投影结果是 `(5−11)/√73`。若两卡先各自归一，两个局部乘积变成 1 和 −1，加起来是 0；再乘任何有限的共同因子，也恢复不出原结果。出错点在于各卡用了不同除数，抵消后已经分不出两项各自来自哪里。若先取得共同尺度，线性投影才允许把这个共同因子挪到求和后。

Checkpoint 对齐低秩边界可让一段re-forward留在chunk内，却不免训练的其它collective，也不证明原模型质量保持。全部因子化/训练质量验收、统计同步、GEMM/通信、驻留与重算共同计费；秩、Norm语义、吞吐或质量不合时，保原常规TP、显式全局统计和较简单checkpoint，不由少通信字节批准训练净速、收敛或无损。<!-- source-family:SF-2025-ARXIV-2512-12131 -->

成对的row/column布局已能省去许多恢复完整张量的通信；若前后算子已有的分区与复制不相齐，另一条分支是不先强迫全局改成同一布局，而是求各tile在归约维和输出区域的重叠，把一次乘法展开为若干local GEMM。每个局部项仍须先取得正确输入，再执行GEMM并把结果累加到对应输出；异步get的future、GEMM和remote accumulate的事件依赖，以及输出副本最终归并，共同保证这不是任意交换执行顺序。[受限切片执行](https://arxiv.org/html/2510.08874v1)用预取、并发上限和内存池换取重叠，也增加临时驻留与调度状态；跨节点锁与get/put不能按节点内原子累加的成本理解。其FP32单节点PVC/H100对照中，通信最少的outer-product仍可能因累加kernel干扰GEMM而更慢，部分MLP也落后DTensor，故字节最少不等总时间最短。布局、shape、依赖与backend应共同验收，切片准备、复制归并、临时buffer和全部搜索均计费；伪码歧义、数值或净收益未闭时，保留已验的规则TP/DTensor与显式重分布，不从直接执行的局部测量批准全局最优IR或多节点训练加速。
<!-- source-family:SF-2025-ARXIV-2510-08874 -->

## Checkpoint 与 Layout Conversion

TP checkpoint shard 必须记录 global tensor shape、partition dimension 和 rank coordinate。把 `TP=8` checkpoint 加载到 `TP=4`，需要合并旧 shards 再重新切分，或通过 distributed resharding 完成。

仅按文件名拼接风险很高：QKV fused layout、GQA head grouping、row/column convention 和 framework tensor names 都可能不同。

Conversion 后应使用固定 inputs 比较 logits/loss，而不只验证 tensor shape 能加载。

最终每张卡只持有一片，不代表启动时装得下。[Transformers v4.50.0 的装载路径](https://github.com/huggingface/transformers/blob/v4.50.0/src/transformers/modeling_utils.py#L747-L815)对未量化的 safetensors 先取参数切片句柄；有 TP 设备网格时，把句柄交给分片和分发逻辑，无网格时则在普通分支取完整参数。把分片提前可以避免先装完整模型再切，但仍要计未切参数、转换与临时缓冲，不能由此推出零拷贝或稳态 HBM 收益。验收分别看 rank 的装载峰值，核对参数 key、shape、dtype 和分片位置，再用固定输入比数值。<!-- source-family:SF-2025-TRANSFORMERS-35996 -->

## 工程验证

一个 TP 配置至少验证：

- 单 layer 与未切分 reference 在数值容差内一致。
- Forward、backward 与 optimizer step 的短程 loss 对齐。
- Collective type/bytes/time 和 overlap。
- Local GEMM shape 与 achieved throughput。
- Peak memory 是否符合分片模型。
- TP checkpoint save、same-layout resume 和 conversion。

### MLA Sequence Parallelism 不能为省通信破坏 Activation Lifetime

某些 sequence-parallel lowering 会尝试把 MLA 中间状态吸收到相邻算子，以减少一次通信；若 backward 仍需要未被保存的 activation，这种“吸收”会把训练显存或重算成本反向放大，甚至破坏梯度语义。更稳健的路径先写出 forward/backward 的 tensor ownership 与 lifetime，再选择不会消除必要恢复点的通信重排。

不依赖某个 MLA 实现也能检查这笔账。把连续两个线性变换简化成 `H=XA, Y=HB`，前向可改写为 `X(AB)`，于是表面上不必传送 `H`。若两矩阵都要训练，记上游梯度为 `G`，则 `dB=HᵀG=Aᵀ(XᵀG)`。这给出三种路线：留下 H；保留 X 和同一版 A，反向重算 H；或者直接形成后一个乘积。第三条也要查 X 和 G 的分片能否配对、临时量 `XᵀG` 有多大。这里只用相邻线性算子说明依赖，不能把这个结合律越过非线性，也不能拿少传一次 H 断言整体省显存。

通信高效修复用额外分组、局部聚合或新的 collective 时点换取较低峰值显存和正确 backward；代价是实现复杂、拓扑敏感且可能增加小消息。模型、序列短或原实现未触发峰值时，保守的不吸收路径仍成立。作者 Megatron-Core/MLA 设置只证明这一具体 regression 与修复，不是所有 tensor parallel 的统一规则。

<!-- source-family:SF-2026-ARXIV-2607-17644 -->

### 实数等价之后，还有浮点归约次序

前面的row-parallel求和分解在实数中成立，浮点执行却还取决于加法括号：先在本卡沿 K 归约，再跨 rank 归约，改变 TP degree 会同时改变两层树。若任务需要更严格的可重复性，可先固定叶 tile 的内容、计算 kernel/精度和底层分组，再让每卡处理同一完整二叉树的等大连续子树，跨卡只组合相应子树根；在二幂分片、完整树可定义及同一叶操作等条件下，切分改变执行位置而不改变全局 pairwise 次序。[一条受限 TP 不变分支](https://arxiv.org/html/2511.17826v1#S4)因而不是只把 NCCL 换成某种 tree collective：本地 GEMM 的归约、非二幂 K 分组与全局树必须共同验收，按 TP 另选 BK 也可能破坏资格。<!-- source-family:SF-2025-ARXIV-2511-17826 -->

归约次序一致不等实数精确或跨硬件自动相同，整条推理仍须固定 Attention、Norm、prefill/decode、调度和训练/rollout 的算术路径。原打印定理的 singleton/非二幂域与伪代码 accumulator 存在未闭处，不能直接当可执行 kernel 配方；有限输出唯一或 top-5 概率差为零，也不独证全词表每 bit 一致，更未验证 RL 更新收益。Scratch、收集全部 rank partials 后配对的通信/副本、禁用部分优化和全 engine 回归均付费，所测四张无 NVLink L40S 下整体 overhead 可显著高于普通 BF16。完整路径、叶次序或净预算不合时，保普通高效 collective、明确数值容差与独立训练质量回归，不由固定 seed、同 shape 或一个树名字批准消除所有训练—推理偏差。<!-- source-family:SF-2025-ARXIV-2511-17826 -->

## 本章在知识树中的位置

```text
single-layer capacity bottleneck
-> column / row operator partition
-> local GEMM + TP collectives
-> Tensor Parallel group
-> Megatron multi-dimensional runtime
```

第 36 章回答为什么切单层，本章给出代数机制；第 38 章沿 layer depth 切分，第 40 章再把 TP 放进 DP/PP/CP/EP process-group grid。

## 自检问题

1. Column-parallel local output 与 row-parallel partial output 有何不同？
2. TP=2 shape 例子中每种切法分别通信什么？
3. 为什么 MLP 可以组合 column-up 与 row-down 减少 AllGather？
4. GQA 的 `H_kv` 为什么会限制 TP layout？
5. TP communication 为什么同时出现在 forward 和 backward？
6. 参数按 `1/p` 分片为什么不保证 latency 同比例下降？
7. TP 为什么通常优先映射到节点内互联？
8. Sequence Parallel 与 Context Parallel 分别切什么？
9. TP degree 合法但低效可能有哪些原因？
10. TP checkpoint conversion 为什么需要 global layout metadata？

## 小结

Tensor Parallel 通过 column/row decomposition 把一个 operator 分配给多个 ranks。局部 GEMM 只有与正确 collective 和相邻 operator layout 组合，才保持原模型语义。

TP 直接降低单层参数与计算压力，也把 collective 放进每层关键路径。Head divisibility、GQA、local GEMM、topology 和 checkpoint layout 共同决定它能否从 capacity 方案变成高效训练方案。若单层已经放得下、继续拆小只会增加同步，而所有层加在一起仍装不下，下一章就把切口移到两层之间，看一批数据要等多久才能穿过所有阶段。

## Review notes

- `SF-2025-TRANSFORMERS-35996`：[W12 两版对照](../../papers/2025/weekly/2025-W12/_sources/EVIDENCE.md#transformers-v4500装载算出的-tp-布局何时落地)与 [#35996](https://github.com/huggingface/transformers/pull/35996.diff)。只采 exact tag 的装载顺序与临时峰值边界，未运行加载或 GPU 回归。

- `SF-2026-ARXIV-2609-13846` — Daily 2026-09-16 补 09-15；[exact-v1](https://arxiv.org/html/2609.13846v1) §2–5/Table 1、3/§7。仅用延后 residual 改变模型函数、FFN/KV 同置影响适配，以及 neurons-only 反侧。四 rank 单卡模拟、WikiText-2 的有限 KL/PPL 和训练步数不能签发真实网络性能，未复现。

- `SF-2026-ARXIV-2602-21144`（Status: Experimental）：exact-v1 §IV 支持 SSM inference 中 parameter、recurrent state 与 short-convolution history 的 channel-wise sharding、packed stream 和 optional AllReduce quantization；作者 evaluation 仅覆盖所列 SSM family 与 A6000 PCIe/A100 NVLink，不证明训练正确性、收敛或跨模型/拓扑/精度的普遍收益。https://arxiv.org/html/2602.21144v1

本轮 Review 在既有 column/row 主线上补齐统一 shape、TP=2 数值维度例子、MLP/Attention pairing、backward collective、GQA、Sequence/Context Parallel 与 checkpoint conversion。多维 process-group 组合仍留给第 40 章。

Primary-source / official documentation 校验入口：

- Mohammad Shoeybi et al., "Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism", 2019: https://arxiv.org/abs/1909.08053
- Deepak Narayanan et al., "Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM", 2021: https://arxiv.org/abs/2104.04473
- Megatron Core Parallelism Strategies Guide: https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/parallelism-guide.html
- SwiftQK（QK-Norm sufficient-statistic communication；Status: Experimental）:
  https://arxiv.org/abs/2608.09160

- `SF-2025-ARXIV-2510-08874` — Fermat，Daily2025-10-14补Oct13；exact-v1§3–6/Alg1–2/关键评价必要，2+2+2=6，任意layout重叠切片/依赖与累加干扰gap深入，Planck R34关键支持反侧复核。保FP32单节点PVC/H100、best-of10非CI、DTensor反退、伪码歧义与全费；未核代码/复现，不采全局最优IR/端到端训练保证。整体PRE/真实SAVE/fullselfread/实际POST仅按本日canonical真实层。

- `SF-2026-ARXIV-2611-04323` — Daily2026-11-05窗Nov04；2+2+2=6；root R83 exactv1 §3–5/式1–4/T1–2低bit通信gap深入，microgroup/scale/旋转/packing与TP-PP联合验收；保H100Qwen7B/双scale理想抵消不授独立收益、G质量反退/配置ND和全费。作者实际读当前完整双肩/相邻交接接受唯一完整PRE；未核实现/视频像素或本人复现，窄SAVE/fullselfread后原nonwriter sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2025-ARXIV-2511-17826` — Daily2025-11-26补Nov25；exact-v1§3–5/4.3完整定义与证明/A1–2/B1–2/D1–2/E必要、3+2+2=7。只条件化本地tile-v跨rank归约树联动差额；保二幂/连续子树/固定BK与leafkernel、A1原印1+2→4反例非真实kernel已错、整engine/BIO分责、L40S-vRTX分别测/56–135%overhead与全费；不授原伪码执行、跨硬件bitwise或RL收敛收益，未核源码运行/复现。完整PRE/SAVE/actualPOST依本日后到事实。

- `SF-2025-ARXIV-2512-12131` — Daily2025-12-17补Dec16，事前2+2+2=6；soleR44 exact-v1§4–5/Alg1/式2–5/T2–3必要层复用，writer实际§4.1–4.5与当前Ch37中心对读，仅低秩TP边界跨层/Sync统计consumer gap深入。保r/d、短10iter计时/Perlmutter A10080/NVLink3/BF16/TP4、低秩非dense同质量、re-forward局部免费与全部费用；Online恢复代数及整包同函数性能争议保留，不自修算法/授实现正确，重开须有权统计/恢复修正或精确变体forward/backward配对一致性。未核代码/复现，PRE/SAVE/自读/soleactualPOST仅本日实际层。
