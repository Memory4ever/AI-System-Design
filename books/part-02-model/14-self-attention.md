# 第14章 Self Attention

**Knowledge Tree:** Part II 模型：一个 Token 如何变成答案
**Stable Knowledge Node ID:** `MODEL-SELF-ATTENTION`
**Legacy Chapter:** Ch14
**Status:** 本版定稿

**Roadmap Intent:** 每个 token 如何根据上下文重新理解自己。

## 本章要回答的问题

前两章已经给出内容表示与位置接口；本章将它们放进实际交互，位置可能作用在输入、Q/K或score，而不是一律预先写入Embedding。怎样让每个token根据当前内容决定读取谁、读取多少？Query、Key、Value、`sqrt(d_h)`与causal mask分别解决什么问题？

本章的核心判断是：**Self Attention 是 content-dependent routing。**每个位置用 Query 描述自己在寻找什么，用 Key 描述自己可怎样被匹配，用 Value 提供真正被聚合的内容。

本章先完整推导单个 head。多个 head 如何拆分、组合以及 MHA/GQA/MQA 的区别属于第15章。

本章使用 `B` 表示 batch size，`T` 表示 sequence length，`d_model` 表示 hidden dimension，`H` 表示 head 数。基础例让单个 head 的 Q、K、V 都有 `d_h` 个通道；若 Value 另有宽度，点积的缩放仍取 Q/K 的共同宽度，读回向量则与 Value 同宽。

## 固定信息流为什么不够

如果每个 token 只经过同一个 MLP，计算可以变换单个位置，却不能让位置之间交换信息。若使用固定窗口，远距离信息必须经过很多层；若像 RNN 一样递归，信息路径和训练依赖随序列增长。

当依赖确实局限在近邻，固定窗口不用让每个位置与全段竞争，仍是合理选择。若要让同一个当前位置在不同输入里直接找到不同的远处线索，固定连线就不能同时解决路径长度和按内容选读的问题。我们希望同时满足：

```text
任意位置可以直接读取其他位置
读取关系由输入内容决定
整段序列可以组织成规则矩阵计算
```

一个简单思路是让每个位置与所有位置做相似度，再按相似度加权求和。但“按什么特征匹配”和“匹配后传递什么”未必相同，因此需要分开 Q、K、V。

## Q、K、V 的角色与 shape

设当前层输入 hidden states 为（第一层来自 embedding）：

```text
X shape = [B,T,d_model]
```

单个 attention head 使用三组可学习矩阵：

```text
W_Q [d_model,d_h]
W_K [d_model,d_h]
W_V [d_model,d_h]
```

投影得到：

```text
Q = X W_Q    [B,T,d_h]
K = X W_K    [B,T,d_h]
V = X W_V    [B,T,d_h]
```

第13章的位置机制可以接在不同位置：绝对位置向量可在形成 `X` 时相加，RoPE 则作用于投影后的 Q/K，ALiBi 修改后面的匹配分数。下面先写基础 Attention；使用具体位置机制时，应在其对应位置加入变换，而不是默认所有位置信息都已写入 `X`。

- Query：当前位置正在寻找什么。
- Key：每个位置可按什么特征被匹配。
- Value：位置被读取时实际提供什么信息。

例如查一张“编号 → 价格”的表，查询只给编号。若两条记录交换价格，我们希望它仍找到原来那行，读回的数却随之改变。让 Query 和 Key 提取用于核对的编号特征、Value 提取价格，就能做到这一点；若匹配和传值强制使用同一表示，就少了独立调节两者的自由度。这里借查表区分角色，模型的连续匹配并不保证精确命中。

## 从匹配分数到缩放

对每个 batch，Query 与转置后的 Key 相乘：

```text
S = Q K^T / sqrt(d_h)

[B,T,d_h] x [B,d_h,T]
-> S [B,T,T]
```

`S[b,i,j]` 表示第 `i` 个位置读取第 `j` 个位置的匹配分数。每一行对应一个 Query，列对应所有 Keys。

为什么除以 `sqrt(d_h)`？若 Q/K 各维近似独立且方差稳定，点积方差会随 `d_h` 增长。未经缩放的分数容易让 softmax 饱和，权重过早接近 one-hot，梯度变小。缩放控制 score 量级，不是为了改变 tensor shape。

把这个直觉写成最简单的计算：若各维`q_r、k_r`近似零均值、单位方差，二者及不同维度的乘积相互独立，则每项`q_r k_r`方差为1，`sum_r q_r k_r`的方差为`d_h`；除以`sqrt(d_h)`后才回到约1。真实训练不必精确满足这些假设，所以它是尺度设计的起点，不是每个head始终稳定的证明；后面的temperature与Q/K约束还要检查实际分数分布。

## Mask 定义哪些边可以存在

Decoder-only causal attention 不允许位置 `i` 读取未来 `j>i`。可构造 additive mask `M`：

```text
M[i,j] = 0       if j <= i
M[i,j] = -inf    if j > i
```

Padding mask 则阻止读取无效 PAD positions。二者可以组合，但含义不同：causal mask 维护自回归因果顺序，padding mask 排除 batch 对齐产生的空位。

这也解释了训练并行为何不等于偷看答案：给定完整序列，位置 `i` 使用 `x_1...x_i` 的表示来预测 `x_(i+1)`，所有位置的预测可以同时计算。mask 阻断直接读取未来位置；若算子准备 Query、Key、Value 或权重时也只使用合法信息，前向才只依赖合法前缀。下一 token 的真值进入 loss，不进入该位置的可见 Key/Value。

检查 attention 对输入变化是否稳定之前，先声明什么算「同一个位置」。在固定形状下只改若干向量、把输入看成没有顺序的 token 分布、在因果顺序下比较带位置的 token 分布，是三种不同试验。[一个概率测度上的受限分析](https://arxiv.org/html/2312.14820v1#S3.SS4)给因果输入增加位置坐标，只有两边的位置权重分布相同时，才逐位置比较内容并得到有限的条件距离；位置边际不同时，该文按定义给无穷。这并不是说插入 token 一定会造成无限输出误差，而是这一定义下的稳定性界不能替任意插删、重排或扩窗实验。下一个例子因此固定形状与位置，只改不可见后缀来检查是否真的引入未来依赖。<!-- source-family:SF-2023-ARXIV-2312-14820 -->

量化可以从掩码外重新引入一条依赖。[MXFP8 的 Value 分组反例](https://arxiv.org/html/2611.36044v1#S2)中，一组连续位置先共享一个由组内幅度决定的量化尺度。如果一组横跨当前 query 的可见边界，改动未来 Value 即使其权重仍是零，也会改变组内可见 Value 的舍入。完全可见的块仍可共享尺度；边界块则可让 Value 尺度只依赖各自 token，再把相应倍率并入该 token 的权重。这为原硬件计算保留一条快路径，但要维护边界的专用计算与缩放。验收因果性时，固定 tensor 形状、只改不可见后缀；另验整段与增量的数值一致性，不能把切换形状引入的舍入差一律叫未来依赖。此例说明依赖从哪条路径进入，不保证其它量化轴、反向或 kernel 也成立。<!-- source-family:SF-2026-ARXIV-2611-36044 -->

## Softmax 分配权重，Value 完成读取

将 mask 加到 scores，再按最后一维做 softmax：

```text
A = softmax(S + M)    [B,T,T]
```

至少存在一个合法Key时，每一行权重和为1。若一行全部被mask，普通softmax没有可归一的质量，必须由接口明确拒绝、跳过或采用经过定义的空行处理，不能把NaN或任意均匀输出当作正常读取。最终读取Value：

```text
Y = A V

[B,T,T] x [B,T,d_h]
-> Y [B,T,d_h]
```

完整单头公式为：

```text
Attention(Q,K,V) = softmax(QK^T / sqrt(d_h) + M) V
```

对至少包含一个合法 Key 的行，记其合法集合为 `J_i`，softmax 的具体含义是 `a_ij=exp(s_ij)/sum_(r in J_i) exp(s_ir)`，禁边权重为零；全 mask 行仍须按前述接口单独处理。这既使非空行输出成为 Value 的凸组合，也让各来源竞争同一份总质量；加到所有合法分数上的同一常数不会改变结果。

路由怎样从任务 loss 学到？记单行输出为 `y_i=sum_j a_ij v_j`，下游传来的梯度为 `g_i=∂L/∂y_i`。在固定 Value、沿分数这条支路求导时，`∂L/∂s_ij=a_ij·g_iᵀ(v_j−y_i)`：改变某条边是否有用，取决于它提供的内容与当前混合结果的差，而不只取决于相似度。若所有 Value 相同，改路由便不改变本行输出；若权重已饱和，小权重项与占主导项的这份局部梯度都可能很小。这把前面的缩放理由连回训练信号；Q/K 再通过点积接收该梯度，V 则沿加权聚合支路接收梯度，三者共享输入时还会共同影响上游表示。

## 三 token 小例子

取 `B=1`、`T=3`、`d_h=2`，为简化令：

```text
Q = K = [
  [1,0],
  [0,1],
  [1,1]
]

V = [
  [1,0],
  [0,1],
  [1,1]
]
```

未 mask 的 score 为：

```text
QK^T / sqrt(2)
= [
  [0.707, 0.000, 0.707],
  [0.000, 0.707, 0.707],
  [0.707, 0.707, 1.414]
]
```

加入 causal mask 后：

```text
[
  [0.707,  -inf,  -inf],
  [0.000, 0.707,  -inf],
  [0.707, 0.707, 1.414]
]
```

先只算第二行。Query `[0,1]` 与三个 Key 的点积为 `[0,1,1]`。后两个同分，但第三个来自未来；在两个合法位置上，缩放后的分差为 `1/√2`，故第二项与第一项的权重比是 `r=exp(1/√2)≈2.0281`。把总量分成 `1:r` 两份，得到 `[1/(1+r), r/(1+r), 0]`。若误把禁边分数乘零，第三项也会分到一份 `exp(0)=1`，连前两项的分母都会变。

逐行 softmax，近似得到：

```text
A ~= [
  [1.000, 0.000, 0.000],
  [0.330, 0.670, 0.000],
  [0.248, 0.248, 0.503]
]
```

第二行取回 `(1·[1,0]+r·[0,1])/(1+r)`。第三行减去共同的 `1/√2` 后，三项之比为 `1:1:r`；输出两个坐标均为 `(1+r)/(2+r)≈0.751745`。用未舍入的权重聚合 `V`，最后才保留三位小数：

```text
Y ~= [
  [1.000, 0.000],
  [0.330, 0.670],
  [0.752, 0.752]
]
```

第一个 token 只能读取自己；第二个 token 可以混合前两个 Value；第三个 token 可以读取全部历史，并更偏向自己的 Value。模型训练会学习 Q/K/V，而不是使用这里手工构造的向量。

再接回 [Ch13 的重复 ID](./13-position-encoding.md#causal-mask-不是-position-encoding)：对 `[2,0,2]`，若输入直接来自查表、投影相同且暂不加显式位置编码，可把上例第三行的 Q、K、V 都换成与第一行相同的 `[1,0]`，其余不变。位置 `0` 仍只能读自己，输出 `[1,0]`。位置 `2` 的三个合法分数变成 `[1/√2, 0, 1/√2]`，权重约为 `[0.401, 0.198, 0.401]`，读回 `[0.802, 0.198]`。同一符号、同一个 Query，仅因可见集合不同就已经产生不一样的上下文表示；如果再加 ALiBi 或 RoPE，改变的是合法边上的分数，不是 mask 本身。

再看同一次替换对第二行的影响：**第三个原始点积从 1 变成了 0，第二行读回的仍须是 `[0.330,0.670]`。** 只要前两项的 Q/K/V、位置、合法集合、分数偏置与缩放不变，公式的分子和分母就都没有变。由输入 token 做测试时，前缀相同只有在上游计算也不依赖未来时才保证这些条件。

实际排查时，固定形状、位置编号、权重、精度和执行路径，关闭 dropout，先重复同一输入确认数值波动，再只换后缀。若前缀输出变化，逐层找首次分歧：前缀表示已经不同就往上游追；表示相同先核投影、旋转和量化后的 Q/K/V。若只有可见 V 改了，查跨边界的共享尺度；Q/K 不变而合法分数差变了，查偏置或[共享温标](#attention-temperature-必须随-score-gap-结构校准)。分差相同却读出不同，再比较实际允许的列、归一化权重和参与乘加的 V。单次输出相同也不是无泄漏证明：例如两个可见 Value 完全相同时，权重变了也读不出差别。

## Self Attention 获得了什么

第一，信息路径短。全局 Attention 中任意两个允许连接的位置可以在一层交互。

第二，路由依赖内容。同一个 token 在不同上下文中会形成不同 weights 与输出。

第三，训练可并行。给定完整训练序列时，所有 positions 的 Q/K/V 和 score matrix 可以用批量矩阵运算计算。

这些优势都不是正确理解的保证。模型可能学到脆弱关联，长距离位置也可能获得很小权重。Attention 提供表达与执行结构，不保证优化一定使用它。

## 它付出了什么

对单个 head，score matrix 有 `T*T` 个元素。忽略 projection 后，dense Attention 的核心计算近似为：

```text
score / aggregation compute ~ O(T^2 * d_h)
score state                 ~ O(T^2)
```

例中九个分数只有 `1+2+3=6` 个合法。因果序列即使完全跳过上三角，整段仍有 `T(T+1)/2` 个合法配对，每对既要做点积，又要把一份 Value 加进结果。若历史 K/V 已就绪，只求最后一行则有 `T` 对，接着生成还会反复读取历史。这是 Prefill、训练与自回归 Decode 面对的不同压力，第19章会解释为什么缓存这些状态。

`O(T^2)` 是算法结构描述，不等于所有实现都会在 HBM 中完整保存 score matrix。执行优化可以改变中间状态与 IO，却不自动改变全局成对交互的 FLOPs。

因而先问瓶颈出在哪一层：如果允许的配对不变、只是写回中间分数太贵，[FlashAttention](#flashattention-优化的是执行不是模型语义)用分块归一化减少中间状态和搬运，不删除配对；如果准备减少或增加连接，则要重验[可见边与读取偏好](#路由改变前先区分可见边与读取偏好)，不能当作同一个算子的搬运优化。即使连线够用，[短路径不保证一层能完成所有组合](#短信息路径的表达与学习边界)，[归一化也可能迫使无需读取的行分出质量](#归一化决定质量去向也限制-no-op)。这些是不同约束下的深入分支。

顺读到这里，已得到当前位置的一次加权读取 `[d_h]`；可以先去[小结](#小结)。当不同特征需要从不同来源取回时，这一份权重会施加在 Value 的所有通道上。下一章会在**同一个可见集合**中增加独立的权重行，解决这个瓶颈，而不是扩大可见范围。

## 短信息路径的表达与学习边界

### 全局可见不等于单层能够表达全局函数

一层 Self-Attention 让任意 token 直接交换信息，却不自动拥有任意全局计算能力。对 parity 一类需要组合多个输入的函数，attention heads 只提供交互通道，后处理非线性负责选择和组合；固定 heads 与低度 post-process 同时受限时，“看见全部 token”仍不足以表达目标。增加 heads、非线性度数或层数可以绕开下界，却增加参数、计算和优化难度；需要算法式状态时，显式 recurrence 或多层 composition 仍是更自然的旧路径。exact-v1 的理论只给出单层构造的必要增长率，不是 Transformer 的普遍能力上限，也不证明理论可表达结构一定可训练。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12171 -->

可见的边也不等于能在一层内组合两段关系。以 `A B A C A` 为例，最后一个 `A` 要输出它左边**最近**那个 `A` 的后继 `C`。一种两层构造先让每个位置带上它的前驱，再由查询按前驱匹配并读出后继；这样把“找匹配”和“取右邻”拆成了两个可组合的步骤。[单跳 induction 任务的首版定理 1](https://arxiv.org/html/2408.14332v1#Thmtheorem1)表明，在三符号表、长度为 `n` 的任务上，若关键嵌入映射和各 Attention 头的输出可舍入到 `p` 位而不改变任务输出，则一层精确求解需要头数 `h`、表示维度 `m` 和精度的乘积 `h·m·p = Ω(n)`；已有两层构造则在常数量级的头数和维度、对数精度下足够。这是指定任务上的表达成本，不是普通语言建模的层数下界，也不保证构造可以训练得到。只需直接匹配读取时，一层依然合理；若输出依赖另一个位置上的关系，就不能仅凭全局可见性删层。<!-- source-family:SF-2024-ARXIV-2408-14332 -->

能构造读取后继的路径，下一步是检验训练是否真的用上它：让不同转移规律共享同一个单 token 边际，再看预测是否随当前状态及其历史后继改变。[合成 Markov 链的受限对照](https://arxiv.org/html/2402.11004v1#S3)为每条序列采样转移矩阵并从其平稳分布起步，分别计算模型预测与两种基线之间的 KL：一元基线只数状态频率，二元基线按当前状态数后继并平滑。将数据限制在具有均匀平稳边际的对称二状态链时，不同链仍有不同转移强度，原来靠边际获益的捷径便失去优势，作者观察到中间平台缩短。应记录转移先验、基线和跨 checkpoint 的观测点；另付合成数据、训练与基线读出成本。梯度结论只对应指定最小模型和初始化附近的一步，不能由平台推断自然语料的训练阶段或唯一电路；不能控制边际时，就把结论留在能复查的局部对照。<!-- source-family:SF-2024-ARXIV-2402-11004 -->

“一个attention层足够”还必须说明其余计算藏在哪里：对有界Hölder函数，一种存在性构造先用深ReLU残差前馈量化输入，再用单softmax attention生成可区分的context identity，最后靠深value map赋予目标值；attention负责可分，不是独自完成任意全局函数。[受限逼近界](https://arxiv.org/html/2605.07463v1)要求固定width、特定smoothness/维度与位置结构，深度仍随目标误差及输入维度增长，上下界也未闭合。它不是训练算法、通用删attention配方，省略Norm的构造更不批准删除真实模型的Norm或替换激活。表示误差、有限样本误差与优化残差须分账，构造与完整训练/验证均付费；任务、可训练性或预算条件不符时，保留多层attention/MLP与已验Norm宽深配方，不由存在性或上界形状认证工程最优与实际risk曲线。<!-- source-family:SF-2026-ARXIV-2605-07463 -->

<a id="context-measure-approximation"></a>

前面的构造先限定输入规模；如果想表达一条随上下文大小不变的读取规则，可以把问题改写为对 token 分布的查询。标准全可见 Attention 的分子、分母同时除以 token 数，算出的仍是同一个加权读取，但此时可把有限 token 看作经验分布。对有界闭合的 token 域，如果目标随该分布（弱收敛意义）及查询 token 连续变化，[首版的受限逼近结果](https://arxiv.org/html/2408.01367v1#S2.SS4)表明，不带归一化层的 Attention 与逐 token MLP 构造在给定目标和精度后，可用同一近似器覆盖所有有限 token 数；改变精度仍可能需要不同深度或 MLP。把同一批未编码位置的 token 等比例复制，并不改变这个归一化分布，所以该表述不能恢复原顺序或绝对次数，首版也没有证明带因果 Mask 的语言解码。需要这些信息时，仍要显式保留相应的位置、计数或可见性约束；存在性不替代长序列实测、训练可达性或 KV 预算。<!-- source-family:SF-2024-ARXIV-2408-01367 -->

### 关系阶数也有表达与执行代价

若任务需要直接组合两个来源位置，也可将每个查询与单个键的匹配扩为查询与两个键的三线性匹配，并读取两个值向量逐元素相乘的结果。这与先各读一次、再把两次结果相乘有什么不同？后者展开后，位置对 (i,j) 的系数只能是两套权重的乘积 aᵢbⱼ。若只想配对 (1,1) 与 (2,2)，两项乘积都为正就会把两个交叉项也带进来。直接给位置对打分，便有机会把交叉项压低。这改变了能直接表示的交互，并非给普通注意力换一个更快的内核。这里比较的是一次读出的分解限制，不是断言多层普通注意力不能组合信息。

[受限2-simplicial实现分支](https://arxiv.org/html/2507.02754v1#S4)继承早期高阶算子，再用不对称滑窗、较多query共享key/value与分块online-softmax限制执行成本；全序列关系数从二次变三次，窗口下约为T×w1×w2，额外投影和前反向重算仍付费。固定训练tokens的NLL改善不等固定FLOPs获胜，较小模型可反退，三规模拟合也不认证新普适scaling律。须共同绑定关系阶数、窗口/causal边、共享率、active/total参数与训练预算，另验目标质量和真实后端；全投影、kernel、重算、重训与独立回归计费。质量、长度或净费用不合时，保普通成对Attention、较窄窗口或已验混合层，不由高阶表达、局部TFLOPs或token效率批准无损替换及生产提速。<!-- source-family:SF-2025-ARXIV-2507-02754 -->

三元读取也不必依赖一个不可分解的三元分数。对 query `i` 与来源对 `(j,k)`，可以把分数写成三条成对边的分数之和。取指数后得到三张二维边权矩阵的乘积因子，再用矩阵乘法收缩 `j,k`，分别算出加权 Value 与归一化分母，不直接构造三维权重张量。[Strassen Attention 首版 §2–4](https://arxiv.org/html/2501.19215v1#S4) 改的是分数的结构，不是把任意三线性 Attention 无损改成二维 kernel。论文在指定组合任务中给出单层标准 softmax 模型的受限下界，并构造该高阶分支的常数规模解；不排除增加宽度、头数或层数后用普通 Attention 完成任务。成对中间矩阵、跨 Value 通道收缩与归一化仍占空间和计算；代数上的次三次运算界与合成任务对照不保证因果长上下文、GPU kernel 或服务的端到端收益。只有成对因子确能表达目标且执行收益验过时才采用；否则保留普通多层交互或按窗口限制的高阶读取。<!-- source-family:SF-2025-ARXIV-2501-19215 -->

### Attention 也可以先构造特征，再由后层完成在线求解

三个示例点 `(−1,1)、(0,0)、(1,1)` 不在同一直线上。若中间表示能给每点多算一列 `x²`，后层只须求 `a+b·x+c·x²` 的系数，就能以 `(0,0,1)` 拟合三点。这里有两个可分开失败的步骤：若特征里只有常数和 `x`，精确解线性回归也拟合不了；若给出 `x²` 却只有 `x=±1` 两类示例，常数列与平方列重合，在 `x=0` 的预测就没有唯一依据。这个算例解释特征与求解的分工，不是预训练模型的实测算法。

把 Attention 只理解为“从已有 token 中复制信息”，会漏掉一种构造性能力：若 heads 按特定方式聚合上下文，它们可以先生成 polynomial 或 spline feature，后续层再在这些 feature 上近似执行 least-squares。此时 Attention 拥有的是输入相关的 featurizer 角色，求解器由后续组合层承担；这解释了 nonlinear regression 的 in-context learning 如何可能出现，而不是声称真实预训练 LLM 必然执行了该算法。<!-- source-family:SF-2026-ARXIV-2605-05176 -->

这条存在性路径依赖 polynomial/spline approximability、特定 sum-based heads 与合成 regression，数值实验也只有三组 seeds。它没有观测到通用模型内部的唯一机制，更不能把拟合成功等同于因果识别。任务近线性、context 很短或显式 solver 更可靠时，普通线性读取或外部求解仍更合适；第 17 章将继续解释非线性与多层组合怎样把这些 feature 变成更丰富的函数。

Kernel视角也不必固定为raw-space的各向同性相似度：若任务族共享低维方向，可先投影再做covariance校正的线性读取或anisotropic核平滑，让同一metric对不同方向赋不同权。[受限ICL构造](https://arxiv.org/html/2610.24441v1#S7.SS1)说明特定Transformer能承载这种oracle，但已知投影写进构造、全局ERM界和普通梯度训练学到它是三件事；toy attention相关也不证明唯一内部算法。共享子空间、输入支持/噪声与正则条件失配时不能继承该解释。跨任务训练、容量/metric估计与独立risk回归都付费；支持或可训练性不足时保普通attention、固定kernel或显式solver，不用存在性与相关图认证真实LM已执行该核或取得通用ICL泛化。
<!-- source-family:SF-2026-ARXIV-2610-24441 -->

Attention也可以被导出成外部求解器的输入，而不要求语言模型直接生成标签：先按声明的输入数据点聚合token间权重，去掉指令/输出轴，再经行尺度修正和对称化形成affinity，交给谱聚类。[ICC的受限读出](https://arxiv.org/html/2510.08466v1#S3.SS2)表明这份读出与自回归标签可有不同表现，但外部算法读到可分结构，不证明模型内部实际执行了谱聚类，也不使causal路由成为顺序无关的语义距离。应冻结数值序列化/图像pooling、点到token映射、层/head、归一/对称化、给定簇数和标签匹配协议，另验重排稳定性；选最佳层是额外选择，后处理不会恢复原mask中不可见的边。任务监督可以改善标签生成而让固定层affinity读出反退，更多视觉tokens也非各域单调更好，已知簇数的标签对齐准确率不等发现真实类别。全部预训/LoRA、视觉编码、完整attention物化与层搜索、外部聚类和独立标注回归均费。支持、顺序或读出不稳时，保显式特征/经典聚类、原语言任务与独立gold，不由漂亮块图、较高最优层分数或重尾对照批准通用无假设聚类和内部机制真值。

<!-- source-family:SF-2025-ARXIV-2510-08466 -->

将attention训练轨迹与transport比较时，还须把“由label预设目标几何”与“层内匹配如何学到”分开：可先为每类造Gaussian dummy，用真实标签求到这些目标的OT耦合，再训练MLP拟合映射、按目标中心距离分类。[受限tabular替代](https://arxiv.org/html/2512.09530v1#S4)改变的是监督载荷和部署模型，不让普通row-softmax自然成为doubly-stochastic耦合；投影接近某OT解或轨迹曲折也不证明attention训练在同目标下浪费。应保存dummy尺度/布局、label可见性、OT与选epoch、输入标准化及模型容量/预算，分别验训练映射与独立任务。低维2/3类与有限tabular局部精度/时间不普遍淘汰Transformer，多类初始化敏感和逐点反退须保留。全部dummy/OT求解、分batch、映射训练/选择与独立分布回归均计费；目标几何、样本或质量—预算不合时，保普通attention、经典分类器与可信监督，不由仅MLP部署批准免训练、普遍最优泛化或大模型净速。<!-- source-family:SF-2025-ARXIV-2512-09530 -->

知道任务共享低维方向，还没有决定模型会学到哪种读取：预训练时反复见过的任务、新任务但仍在原子空间，以及离开该子空间的任务，应使用不同测试人口。[一项受限线性ICL分析](https://arxiv.org/html/2510.04548v1#S3)在无softmax的单层Attention、Gaussian线性任务与特定初始化下，把学习化为对prompt统计的回归；有限示例带来的波动与先用总体矩替换再学习，不必给出相同选择，因此不能把无限context极限直接当作有限prompt的训练配方。共享结构上的适配也可能牺牲所定义的各向同性新任务，更多同类训练不自动改善所有分布。相关分解是条件分布层面的解释，不是逐次可读出的独立算法/记忆神经线路；replica假设、印文矩识别表述、尺度因子和训练/推理长度归一仍有未闭处，不照为精确risk或端到端recipe。应分别记录任务数/重复、每组示例数、子空间支持、初始化与显式正则，计入任务生成、训练、示例读取和独立分布移位评价；人口、归一或质量失配时，保原读取、可信支持与显式solver，不从渐近分解批准真实LLM已学最优算法或普遍少数据更好。<!-- source-family:SF-2025-ARXIV-2510-04548 -->

在线求解还要区分增加计算和重新学习算子：在一个Gaussian线性回归、单层线性Attention与特定embedding的受限构造中，可将当前权重估计作为新向量token追加，让固定网络反复修正prompt内估计，而不更新模型参数。[训练分布与迭代计算的有限分析](https://arxiv.org/html/2510.03605v1#S3)使误差由所学算子和当前示例的经验协方差共同传播，归一分母仍取原示例数，不是不断增长的总token数；算子与目标方向失配时，更多步骤也可能放大误差。可对称化且相关特征值落在适当区间才支持相应收敛解释，不能由平均训练表现继承所有新任务的有限样本界。原训练步长、非对称谱界与任务混合人口仍有未闭说明，不据此推出通用CoT算法、难题配额或完整训练配方。应共同绑定训练任务分布、估计token格式、算子、原样本支持和迭代预算，独立验目标误差；构造经验矩阵、训练/统计选配、向量制备与完整反复forward都计费。支持、数值或质量失配时，保留原步数、可信任务数据与显式solver，不把更多推理计算当成补回缺失训练方向的保证。<!-- source-family:SF-2025-ARXIV-2510-03605 -->

持续适应还可以把更新对象放在query与有标签support的成对scorer上：保留历史`(x,y)`，以当前query和每个support输入（必要时连同其label）产生权重，再加权读取这些旧label。所谓[Query-only的有限分支](https://arxiv.org/html/2510.00365v1#S5)没有独立K/V投影，却没有消除寻址依据、value或replay存储，也不等普通softmax。能借旧task支持重新回答，与参数本身未遗忘是两项验收；须记录label可得性、支持的任务选择、query/支持排重及更新前后可见性，不能让当前答案先进入支持再宣称独立预测。单query的普通Attention本来也按支持数线性，局部MNIST/回归的support与模型/训练费不全匹配，不能由去K/V推出通用加速、MAML等价或无遗忘。scorer更新、支持存储/评分和新旧任务回归全部计费；支持不足、分布或预算不合时，保留普通Attention、已验固定kernel/显式solver及原模型，不把有提示的回读成绩当作权重内知识保持。<!-- source-family:SF-2025-ARXIV-2510-00365 -->

有标签support还可以通过训练过的固定角色接口交给Attention，而不为每个新分类任务重建head：先把图的数值特征和邻域结构编码成固定宽度向量，support项拼接所属类的原型，query项拼接零标签槽；support内部做self-attention，query读取support，再以更新后的类原型完成分类。[这一受限图ICL分支](https://arxiv.org/html/2510.04567v1#S3)让类别数改变不必改变token宽度，但新任务无梯度更新不等整个系统没有预训练。query不回写support只是该Attention模块的可见性边界，不能推成前置全图encoder未读query节点；支持label、PCA/scale、邻域与query划分必须一起定义。统一shape也不对齐不同图的语义，更多shot仍增加support计算与存储。逐层LayerNorm的可训affine与输入相关归一不因聚合器无权重而消失，低维投影配方和跨图暴露未闭时不照为零训练通用算法。所有预训练、图聚合、支持选择/原型更新、Attention和独立跨图回归均计费；支持、语义或净质量不足时，保任务专用GNN、普通原型读取与可靠适配，不由局部均值或固定head批准任意图任务的无损迁移。

<!-- source-family:SF-2025-ARXIV-2510-04567 -->

Attention前向也可承载value更新而不修改权重：在prompt保留reward与两行可写value memory，用固定kernel聚合同一context的TD误差，再把一份聚合量时移到predecessor位置，让层深充当递推次数。这是特定softmax参数与初始化的构造，双head换singlehead+temporal shift的等价只限该构造，不能据此删去任意训练模型的head。[有限MRP分析](https://arxiv.org/html/2605.07333v1)还要求固定policy、遍历每state的context及每state足够的kernel对角占优；平均对角升高、toy训练出现相似权重或global minimum存在，都不证明通用LLM已学会TD或有限context已收敛。Context、memory、层计算与预训练费用仍在，深度/样本极限次序也不能互换；条件或任务行为不符时保留显式TD/外部solver与普通context读取，以真实value误差验收，不把可构造性当训练可达或策略改进保证。<!-- source-family:SF-2026-ARXIV-2605-07333 -->

### 单层职责与跨层合作不是同一问题

解释Q/K/V的职责，还不意味着每一层都必须以相同方式执行全部职责：可先在受控训练中固定部分Q/K读取、改为uniform聚合或移除某些属性，再比较全层替换与标准层交错的混合网络。[受限拆分实验](https://arxiv.org/html/2510.11602v1#S3)中，全层失效而交错分支仍可用，支持层间合作的共存边界，不证明任意层都能删去content-dependent routing；固定Q/K时value仍携带输入内容，也不能称整个模型不依赖内容。归一化或残差解释仍需独立控制，原SKIP分支的预训/移除时机表述冲突不能修成确定因果。参数匹配的小模型、有限英文token/2048长度与单MI300X配置不认证长上下文或生产省算；重训、混合状态与全部质量回归计费。跨层功能、长度或质量失配时，保留标准QKV、原Norm与已验混合层，不由局部可替代批准整网无损删除及通用加速。

<!-- source-family:SF-2025-ARXIV-2510-11602 -->

相邻层的读取规则也可能部分重合。若各层仍需要自己的 Value，省算的对象就不必是 KV：可以把前一层 **softmax 之前的匹配分数**交给下一层，先校准 head 的对应关系，再以当前层的低秩 Q/K 补上新分数，最后由当前层完成归一化和 Value 聚合。[LiSA 首稿 §3–5](https://arxiv.org/html/2408.01890v1#S5)中，直接照搬分数在浅层及部分任务上明显退化；学习 head 混合与低秩修正只能在重新适配后近似原模型，不能把相似的图当成可交换的权重、已归一化的分布或可跨层共享的 KV。

这一路径也把中间分数变成需要交给下一层的状态。整个长度 `L` 的 prefill 若物化每个 head 的 `L × L` 分数，新增读写和驻留可能超过窄 K 节省的空间；逐 token decode 则每个 head 只需传当前查询的一行。论文的替代路径保留原 prefill 并另准备窄 K，后续 decode 仍是近似。验收应分开看分数状态的布局与生命周期、prefill 峰值、decode 读取成本、重新训练和任务质量；作者同一 A800 显存上改变 batch 的吞吐对照，不等于固定批的延迟或服务 SLO。若跨层分数不稳定、长 prefill 物化过重或质量回退，原来逐层独立的 QKV 仍是合理选择。<!-- source-family:SF-2024-ARXIV-2408-01890 -->

### 可解码不等于单点拥有因果控制权

线性 probe 能从某个 token position 的 hidden state 解码出 task identity，只能说明该位置含有与任务相关的可读信息，不能证明这个位置独自存储了 in-context learning 的 task template，更不能证明替换这一处 state 就足以改变输出。Attention 本来就会让信息跨位置流动，后续 residual 路径又会跨层组合这些结果；因此 task state 可能是跨 demo-output positions、跨层共同承载的分布式对象。<!-- source-family:SF-2026-ARXIV-2605-04061 --><!-- semantic-body-binding:SF-2026-ARXIV-2605-04061 -->

诊断应从相关性逐级升级为因果检验：先用 probe 定位可解码 state，再比较单位置 activation transplant、多位置 transplant 与受控 causal tracing，分别检查局部可读性、必要性和充分性。多位置干预提高了因果辨识力，却扩大实验矩阵，也可能因整段 activation transplant 把 state 推离模型原有分布；证据不足时，probe 只应充当发现工具，最终判断仍回到端到端行为和多点 ablation，不能据此选择 runtime shortcut。

现有证据只覆盖 5-shot greedy、四个 1–3B 模型及确定分类或简单转换任务；主实验样本为 50，部分支持性分析只有 10。它支持“单位置可读不等于单位置控制，task template 可能分布式承载”，不证明开放生成、复杂 Chain-of-Thought 或更大模型共享同一层位，也没有定位承载模板的最小子空间。第 17 章继续拥有多层 residual/MLP 组合，第 66 章则负责把 probe、干预与行为结果组织成通用 evaluation contract。

<!-- semantic-body-binding:SF-2026-ARXIV-2609-35663:start -->
某位置没有在原生输出中直接提供答案，不等于它未参与完成任务。复制entity时，周边context先读取entity，可以改变后续decode如何访问该entity；这与答案内容是否可从context本身读出是两个问题。诊断应分别切断context→entity和decode→entity，再恢复后一路验证行为，而不是把所有attention边一起删掉后宣布信息已丢失。若干late heads在受限干预中足以完成复制，也不授early layer可删除。

这类边级干预增加forward与恢复对照成本，post-softmax置零虽不重归一也会改变后续hidden state；必须保留模板、位置、checkpoint和干预时点。[Entity Copy v1 §2–5](https://arxiv.org/html/2609.35663v1)仅支持单Qwen模型与有限entity复制，不能证明context完全不存信息、所有任务相同层位或一般必要充分性。Probe、原生读出与因果路由应分别验收；复杂生成或干预解释不稳时，保留完整Attention与多点行为对照。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-35663:end -->

电路诊断还可以先改变预训练奖励，再检查不同任务是否仍需要同一种复制行为：对同一context中重复bigram的第二token关闭直接NLL，但保留全部输入与其它位置监督，用受控训练比较重复序列复制、head干预和不同ICL任务。[一项受限反证](https://arxiv.org/html/2511.05743v1#S3)发现复制明显减弱时，部分不直接抽取示例答案的任务仍可相近或改善；这不说明所有抽象ICL都不依赖induction，也不把一个attention pattern当成唯一算法。被mask位置仍参与前向并可接收后续loss的间接梯度，loss归一也改变其它位置权重，因此取消直接奖励不是删除全部复制信息或电路。应把训练目标、实际可见token、功能干预和任务人口共同保存；按query答案筛掉包含target的示例又改变条件支持，不能与自然few-shot结果直接混合。小型早训模型有分类和转换任务明显退步，更强相似度mask也非普遍更好；mean ablation/整层patch的离分布变化不识别唯一head因果。全部原始token前向、mask/embedding先验、训练、跨checkpoint干预及分项回归均计费，较少loss-bearing tokens不等同比省算。任务质量、干预解释或预算不合时，保普通NLL、较弱mask与完整attention，不由copy下降或局部ICL保留批准删电路和通用能力不变。<!-- source-family:SF-2025-ARXIV-2511-05743 -->

除改变监督位置，还可直接在softmax之后乘可训练的二值边gate，以原next-token CE为约束、减少期望活跃边，再在新checkpoint上做patching。[受限稀疏后训练](https://arxiv.org/html/2512.05865v1#S3)让计算重新组织，不能把原权重可加载误作初始函数恒等，也不能把新模型更紧凑的任务子图称原dense模型的真实电路。短context上的CE恢复不认证全能力保留，GECO拉格朗日更新也不是非凸全局可行性保证；dense置mean与sparse置零、单题与全局head排序须各保干预合同。应绑定原/新checkpoint、gate/归一方式、任务与patch基线，独立验最终行为和分项反退；训练、校准与全部干预都计费，先算dense QK/softmax再置零并不自动加速。质量、解释对象或干预支持不合时，保原dense与多点受控对照，不由少边、较小累积attribution子图批准原模型必要充分机制、无损或服务净速。
<!-- source-family:SF-2025-ARXIV-2512-05865 -->

### 有表达路径，还需要训练目标能辨别它

沿用开头的路由梯度。若两个位置某一通道的读出原本是 `(1,2)`，一个小的路由变化使它们变成 `(1+δ,2−δ)`，只看两者均值的分类器仍收到 `1.5`，沿此方向没有一阶训练信号。若分别预测这两个位置的目标，误差就可能不再抵消。因而要先问监督读到了哪一项变化，再问模型有没有足够的头或层。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-21070:start -->
Attention 的可学习性也取决于 supervision 是否能看见 score 的变化。对 mean-pooled label objective，某些
attention-score 方向在局部可能不改变聚合输出，因而下游梯度无法区分；先用 masked self-pretraining 学到带
邻近偏置的 attention state，再进行分类，可能绕过这一 blind direction。这里的增益属于特定初始化和目标的
耦合，不证明 self-supervision 普遍优于直接监督；小型受控模型、有限 seed 与简化理论也不能外推到大模型训练。
若目标或架构不满足该盲区条件，应回退 matched initialization、直接监督与多 seed 消融。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-21070:end -->

训练目标能提供梯度以后，还要区分“参数容得下这些关联”与“有限样本能把检索路径学出来”。把不同词放进非正交表示，可以在有限维度里承载更多关联，却也让干扰token的相关性进入寻址梯度；在[受控单层召回分析](https://arxiv.org/pdf/2603.15923v1)中，即使参数满足存储条件，作者给出的受限充分条件仍要求检索信号压过样本波动、均值偏差和读出噪声，所需样本、表示维度与干扰上下文长度因而耦合。它预先给目标token加了trigger标记，固定随机embedding，并分析特殊三步更新，不是大模型通用容量律或“加宽必能解决长上下文”。加数据、增宽或缩短干扰context各付出采样、参数与训练成本，增加MLP宽度也未必减少总参数；多步Adam和归一化对照又会改变早期拟合尺度。实际模型不满足这些条件时，应回到预算匹配的检索测试和训练支持度检查，保留短context、显式检索及原模型路径，不由表示容量或全局可见性认证可学习性和答案真值。<!-- source-family:SF-2026-ARXIV-2603-15923 -->

学会一个方向与把全部读取质量放到相关token上，也需要分开验收。一条[受限signal/nuisance构造](https://arxiv.org/html/2606.22406v1#S3)在独立Gaussian背景、共享信号方向和球面query下，以池化输出的平方能量训练query；这是fresh-sample随机逼近目标，不是普通语言模型训练已满足的条件。即使方向对齐，有限温度下大量nuisance仍可分到softmax mass；几何收敛的条件与完全partition filtering所需的相对informative密度并不相同，不能以alignment曲线替代实际读取和下游质量。全部样本/更新与独立mass、噪声和任务回归均计费，分布、目标或有限预算不合时，保原QKV训练、显式检索和短context，不由合成渐近方向恢复批准全noise过滤或真实答案可靠。<!-- source-family:SF-2026-ARXIV-2606-22406 -->

读取份额还可以在更窄的固定背景下直接算清，而不把名义context长度当成能力界。设单head只有一个相关token、score为$s_N$，其余$N-1$个score $X_k$独立同分布且$M=\mathbb{E}[e^{X_k}]<\infty$；相关权重为$e^{s_N}/(e^{s_N}+\sum_k e^{X_k})$。[受限crowding命题](https://arxiv.org/html/2511.12869v1#S3.SS4)由大数定律得到：固定$s_N$时该份额几乎必然趋零；要让它趋指定$p\in(0,1)$，确定score须满足$s_N=\log N+\log M+\log(p/(1-p))+o(1)$，并非任意$\Theta(\log N)$都给同一$p$，$\log M$也不能换成平均score。它只说明声明背景人口下归一化的竞争，不证明训练能学到该margin、attention质量就是答案正确率或所有模型扩context必败；相关keys、随长度变化的训练/温度、多个相关token都要重新核条件。采样/score观测、margin调节与独立任务回归各付费，不能由渐近式签有限预算净收益；条件或真实读取/质量不合时，保原QKV与已验温度、缩短干扰context或显式检索，不将相邻位置理论或这条单行概率界升级成普遍scale天花板。
<!-- source-family:SF-2025-ARXIV-2511-12869 -->

给Attention增加训练目标时，还要先解决比较对象的支集。跨语言生成的target序列长度不同，可在同一source句子的token轴上，把每层target对source的读取沿target位置平均并归一化，再比较这些共同支集上的分布；另一语言的reference读取可以预计算缓存，当前target读取则随训练更新，用运输型辅助loss与原翻译交叉熵共存。这个接口约束的是给定模型、输入和聚合协议下的路由统计，不是真实词对齐、语言亲缘或答案正确性。消去输出轴不等于消除target分词影响，head平均也不保全部读取功能。<!-- source-family:SF-2026-ARXIV-2603-17912 -->

[ATD的有限迁移演示](https://arxiv.org/html/2603.17912v1)只覆盖三组低资源翻译及所测reference和loss比例；较远reference也能改善，过强辅助约束又可干扰原任务，不能把收益唯一归因语言距离。训练中的熵正则化运输与离线距离协议须分账，原文CDF快捷式不直接授精确W2计算或分词不变保证。Reference生成、attention抽取/cache、运输loss、训练与多seed评价均付费，应共同绑定句子身份、tokenizer、层/head聚合和cache版本，再验最终翻译质量。参考失配、数据偏差或质量回归时，保留原CE、较窄辅助目标和独立对齐/行为评价，不由路由距离签发模型能力或生产SLO。

跨域训练还可以把“查询来自谁”与“被读取的表示来自谁”作为不同干预对象。在一个受限视觉分支中，共享Attention同时处理源域和目标域：保留当前分支的Q，对跨域K/V加入随机扰动，源域自身及跨域读出的分类仍消费源标签，目标域则另消费模型蒸馏与可选伪标签。这改变训练中的读取条件和监督权限，不把跨域读出变成真实目标标签；保留Q也不保证输出内容不变。它与按共同支集比较路由统计是不同分支，不替代原自读取、交叉熵或独立目标域评价。<!-- source-family:SF-2026-ARXIV-2603-17474 -->

这条[有限训练干预](https://arxiv.org/html/2603.17474v1)必须把噪声、源尺度、辅助目标和目标域质量分验。原文“不同域Q必改变分布”与输出差的KL下界有具体反例，不能据此把Q固定认证为语义保留或把K/V认证为纯风格；评价配置及推理分支的冲突也未支持独立噪声收益、精确部署配方或零延迟。多尺度与教师读出、噪声/辅助loss、分类状态及复核全部付费，局部任务仍可退步。支持不足或质量回归时，保留原self读取、标签权限与更窄辅助目标，不由路由相似度或域对齐距离签发事实正确性和运行保证。

## 归一化决定质量去向，也限制 no-op

把第二行的两个可见 Value 暂换成标量 `1` 和 `3`。无论怎样改 Q/K，输出都是 `1+2a`，其中 `a` 是第二项的权重，结果始终不小于 1。若这一行需要向残差分支提供零更新，仅让分布变尖没有用；换成 `−1` 和 `1` 后，等权就能相消。问题在于零是否落在可读内容的凸包里，而不只是最大权重有多大。

归一化还隐含一个常被忽略的约束：每个非空合法行必须把全部概率质量分给某些可见positions。若某个head在当前位置本应执行no-op，softmax不能直接令所有权重为零。零输出可以来自Value相消、近零Value或下游抑制；若网络通过某个可忽略位置承接质量，BOS、register或显式null token便可能兼任信息聚合与“泄压口”。因此高attention weight本身既不证明语义存储，也不能独自说明该位置承担哪一种功能。

理论上的 trigger-conditional synthetic task 已证明，在其精确构造下，softmax simplex constraint 会迫使
至少一个位置形成 sink；移除归一化后可以直接输出全零。这个结论解释了一条机制可能性，不证明真实
pretrained Transformer 的每个 sink 都只有 no-op 功能，更不证明非归一化 Attention 在语言模型上更好。
Softmax 保留稳定竞争、成熟 kernel 与清楚尺度；null/register、显式 gate 或非归一化权重则用额外状态、
缩放和训练稳定性换取 no-op 能力。设计与解释实验都应区分“结构允许的 escape hatch”和“模型实际使用
该位置承担的因果功能”。

让读取量降到零还有一种做法：对每个可见且有限的 score \(s_i\)，只把正的 \(e^{s_i}-1\) 放进分子，分母仍累加所有 \(|e^{s_j}-1|\) 并加稳定项。[Softpick 的定义](https://arxiv.org/html/2504.20966v1#S3.SS1)因此允许一行严格负分全部输出零。负分不会直接读取对应 Value，却仍会压低正分位置的权重。整体平移 logits 可以改变哪些位置能被读取，整行严格为负时该算子的输出与局部梯度均为零。Fully masked 行仍由 mask 与 kernel 合同单独定义。

这条分支用绝对分数阈值和额外训练约束换取显式零读取。作者在同一训练设置下配对比较了两套约 340M 参数模型，观察到 sink 与激活分布变化，但 passkey 实验没有稳定的长窗改善。大量负分仍可稀释有效读出的解释适用于该归一化结构，端到端结果还取决于模型实际学到的 scores。读出能力、训练和执行预算不合时，保留成熟 softmax 与已验证的 null 或 gate。<!-- source-family:SF-2025-ARXIV-2504-20966 -->

用逐项函数替掉跨位置归一化，不只是在换一个便宜kernel，也可能改变对可变读取支集的统计适配。在[受限单位置回归模型](https://arxiv.org/html/2509.21936v1)中，标签只依赖一个未知位置；若给定输入后该位置的后验比值正好是分数差的指数，归一化权重便能匹配此后验，已知teacher方向的加权读出达到该人口的Bayes风险。这个条件解释不证明真实LLM在执行Bayes推断，也不把softmax宣布为唯一归一方式。与未跨位置归一的特定线性权重相比，样本间长度变化还可使一份全局缩放无法同时校准各长度的读取；但固定长度、其它归一核或不同teacher会改变结论。这里的高维单层/指定函数类、理想方向与population最优，须和有限数据学到方向、优化能否到达解分开验收；有限样本的非严格分析与test选参不能充当通用泛化证书。归一化、候选核、训练搜索和独立长度/任务回归都计费；支持、可训练性或净预算不合时，保留成熟softmax、已验归一核或显式读取，不由局部风险差签所有线性替代失败、任意长上下文正确或运行更快。

<!-- source-family:SF-2025-ARXIV-2509-21936 -->

读取偏好还可在归一化之前显式定义，而不只让内容分数自行学出默认去向。对同一合法可见支集，令每个 query 的正且归一化参照分布为 `π_i`，以 `KL(p_i || π_i)` 正则化匹配收益，行独立最优解为 `p_ij ∝ π_ij·exp(s_ij/τ)`，即 `softmax(s_i/τ + log π_i)`；均匀参照退化为普通 softmax。这个解释保留原 mask、归一化与成熟内容路由，并允许位置偏好和 key 的默认吸引力与内容匹配分账。它不是双边 marginal 的 Sinkhorn，也不证明所有既有位置方案不完整，或真实 sink 都来自同一个 prior；null/gate 与显式 prior 解决的是不同约束。

如果这份 log-prior 由有限 Fourier 相对位移项与 key-only 偏置组成，可把位置特征和一个常数 query 坐标放进 Q/K 的保留子空间，再按 content/position 维度校准缩放，使同一次标准 SDPA 点积得到 content score 加该 bias；不必物化另一张 `T×T` bias，也不必改写 FlashAttention kernel。[受限原方法与对照](https://arxiv.org/html/2601.15380v1#S4)支持这条参数化分支，而不是任意 prior 都能有限因式分解或任意长度质量保证。固定 `d_h` 时位置坐标会让出 content 匹配容量，Fourier/键偏置预处理、学习与校准仍付费；低信号下的默认偏好还可能错误吸引。任务不需这份先验、内容容量或长窗质量回归时，保留普通 scaled-dot-product、已验证的 RoPE/ALiBi 与 sink/null/gate 分支，而不由一次标准 kernel 调用签发零开销。<!-- source-family:SF-2026-ARXIV-2601-15380 -->

允许 no-op 之外，Attention 还须区分没有支持证据与存在低质量证据。一个条件分支给 query 增加显式零输出 option，让它可以不把全部质量分给输入；另一条分支按 value 的特征选择性抑制噪声。前者的零 option 可形成精确 abstention，但把 value gate 当作 routing 再归一化会丢失原来的总质量 Z，不能直接视为同一个聚合算子。Query 选择与 value 过滤拥有不同职责，也不由两者名称推出完整输入已经被忽略。

更强过滤会损失有用证据：受限 FineWeb-Edu 模型中的 norm gate 在较多 junk 时反而退步，投影对齐的攻击又可绕过特征过滤。模型规模、训练切片与有限 seed 不认证任意 pretrained Transformer，未测吞吐也不支持更高生产效率。零 option、特征门与旧 null/sink 都应按相同任务、预算及可观察输出验收，并计新增参数、校准和 kernel 成本；判断失准时保留成熟 softmax、显式 null 与外部输入检查，不能用一个 gate 自签鲁棒性。 [必要机制与反证](https://arxiv.org/html/2609.22005v1)。<!-- source-family:SF-2026-ARXIV-2609-22005 -->

另一种分支不是添加零 option，而是把 softmax 权重的**均匀分量与偏离均匀分量**分开门控。[Affine-Scaled Attention 的所写公式](https://arxiv.org/html/2602.23057v1#S3)令 `a_i=α(P_i−1/N)+α_ma/N`，其中 `α` 随 query/head 变化、`α_ma` 为训练 batch 的 EMA；在声明的同一可见支集上，总量为 `α_ma`，不是任意 query-adaptive probability mass。`α>α_ma` 时可出现负权重，`α=0` 仍保留均匀 EMA 读取，故不能直接解释为凸组合、Shannon entropy 或精确 no-op。它与成熟 softmax/sink/output gate 共存的是不同聚合假设，有限中型 KD 对照支持局部质量/稳定性结果，却有逐任务退步，也未测 CE 预训练或生产时延。实际采用还须声明 `N` 的因果可见支集、bias 不重新启用未来 key、EMA 统计轴及冻结/恢复身份；原公式与 per-query mass/entropy 宣传的冲突只隔离该子命题，不据此指控未读的实现。新增门、EMA状态/同步、训练搜索都计费，条件或质量失配时保留原 softmax、sink/null 和外部输入检查。<!-- source-family:SF-2026-ARXIV-2602-23057 -->

还可以让同一 head 的两组 Q/K 在相同的因果可见位置上分别归一化，再用 `P₁ − λP₂` 读取同一份 V。[Differential Transformer 首版 §2.1](https://arxiv.org/html/2410.05258v1#S2.SS1)的行系数和为 `1 − λ`，单个系数可以为负。只有两路共同分到当前位置的质量按 λ 接近时，该位置的贡献才会相消。模型在合并后做逐头归一化和缩放，仍需训练两路投影并承担两组匹配与归约的代价。作者的 H100 对照在受测尺寸与上下文上吞吐略有下降。是否值得采用要同时核对密集计算预算和任务质量，保留单路 softmax 作为对照。<!-- source-family:SF-2024-ARXIV-2410-05258 -->

### 从路由矩阵到表示动力学的诊断边界

先只保留路由，暂把本层更新写成“原位置与读取结果各占一半”。要量化两个位置还能分得多开，可取任意两行权重的绝对差之和的一半，再对所有行对取最大，记作 `κ`。若两个位置恰好交换读取，单位矩阵与交换矩阵的 `κ` 都是 1；分别估计再平均仍给上界 1。实际平均后的两行却都是 `[1/2,1/2]`，`κ=0`。上界允许差异保留，不代表真实更新保留了差异。

用 attention rollout 诊断 token 混合时，还须区分单层 residual factor 的收缩系数、跨层系数乘积与完整网络表示。对 row-stochastic A 与 0<α<1，Dobrushin residual-factor 上界取等，需要存在某个达到 κ(A) 的 token pair 满足对应对角支配条件，不要求所有 pairs 同时满足；两token交换即可使常用上界很松。[受限定理及测试](https://arxiv.org/html/2610.05558v1)不把单层取等升级为乘积取等，更不含 Value/output projections、MLP、Norm 与真实 residual weights，所以不能直接认证整网 rank collapse。Head 平均、逐输入与数据集平均的结论也不可交换，删特殊token再归一是另一条链。保存head、输入、token集合与数值阈值，另付rollout及独立表示/任务诊断费用；条件不符时保留原完整attention和行为对照，不让一个收缩 proxy 代签信息消失。<!-- source-family:SF-2026-ARXIV-2610-05558 -->

即使路由不变，Value 与输出投影也能改变跨层保留的方向。在[固定单头的离散近似](https://arxiv.org/html/2401.04301v1#S3)中，令 `X∈R^{T×d}` 的每行对应一个 token，`A∈R^{T×T}` 是固定路由，`H∈R^{d×d}` 合并 Value 与输出投影。不含 Norm、MLP 的残差更新 `X'=X+AXH` 按列向量化得到 `I+H^T⊗A`。在正可逆的行随机 `A` 及相应可对角化条件下，只有一个联合特征值的模严格主导、初态在该方向上有非零分量时，才以它解释长时间反复更新。举例，用同一张对角为 0.75、非对角为 0.25 的两 token 路由，常数和反差方向的特征值分别为 1、0.5；当标量 `H` 从 1 改成 −1，联合更新的两个特征值从 2、1.5 变为 0、0.5，主导方向即反转。反差相对占优不等其绝对值增长，也不保证较高表示秩。实际诊断须绑定输入、head、投影和谱条件，另计逐层表示与任务回归；路由随输入或层变化、或分支假设不合时，仍用真实有限层和行为对照，不让这个近似替整网下结论。<!-- source-family:SF-2024-ARXIV-2401-04301 -->

均场模型的collapse结论还要注明是否保留位置等辅助变量。对tied-weight、球面归一、对称且固定归一的吸引型self-attention surrogate，可固定辅助label的边际，只让content演化；在RoPE型核下，`x*(s)=R_(−ωs)u`可逐pair达到能量上界，所以每个位置条件上仍是单点，跨位置边际却可沿旋转轨道展开。这是[特殊核的显式最大化构造](https://arxiv.org/html/2605.30229v1#S3)，不是训练后Transformer必达该状态：ω为零或u处于不旋转子空间时仍可退化，非负distance-bias也不自动防collapse。任意phase/gauge按目标选核的表示结果，不等固定实模型拥有任意sequence-map能力；保留auxiliary可能揭示被边际化掉的几何，却未证明保留任务信息。核、辅助人口、坐标系及条件/边际诊断应一起保存，额外状态、交互与积分也付费；动态资格或真实任务效果未过时，仍以原Attention/Norm/residual及有限行为对照验收，不用一个非Dirac极大值替checkpoint签证。<!-- source-family:SF-2026-ARXIV-2605-30229 -->

即使不增加位置辅助变量，固定参数的内容动力学也不必只有一个吸引态。把单头Attention限制为单位球面上的连续层深模型 `dx_i/dt=(I-x_i*x_i^T)V sum_j A_ij(x)x_j`，均匀权重下的Oja式平均与随状态变化的softmax是不同动力系统。在对称V、简单且为正的最大特征值等受限条件下，前者的主特征方向共识不能直接外推到后者；两个token、二维、Q=K=I及V=diag(1,0.5)时，共识与正负分居在各自切向线性化中都可局部稳定，初态因此影响最终状态。这里的时间是层深，不是训练步，也不是已学Transformer的token时间。

[这一受限ODE研究](https://arxiv.org/html/2511.11553v1#S5)的完整二分稳定判据存在行列式方向/打印不等式冲突，此处只保直接可核的局部例，不照用通用iff或全局吸引域结论；聚类稳定性在原文也未解析解决。球面投影、固定QKV、单头、无FFN与无限层极限不能被真实有限网络静默继承，更多局部稳定态更不等保留任务信息。数值积分与表示/任务验证都付费；离散步长、Norm、残差、参数共享或行为不合时，保留实际网络和有限层对照，不由ODE多稳态批准训练收敛、避免collapse或通用能力保证。<!-- source-family:SF-2025-ARXIV-2511-11553 -->

### Sink 与 Outlier 需要跨 Token、跨深度共同诊断

把一个高权重 token 直接称为 attention sink，容易把观察到的突出位置误当成单一原因。更完整的诊断同时跟踪 token axis 上 normalization 如何集中质量，以及 depth axis 上 residual stream 如何累积并放大 outlier；显著 token 可能是二者耦合后的结果，而不是独自拥有模型行为。因果检查因此需要逐层 attention、residual 与受控干预共同对齐。

这类分解提高解释精度，却依赖模型结构和实验假设，也增加跨层测量成本。假设不成立、干预把 activation 推离分布或不同层结论不一致时，应回退逐层 raw attention/residual 报告，不把可视化升级为唯一机制。现有证据只支持作者模型与设置，不证明每个 sink 都由同一种耦合形成。

清零异常激活会损伤结果，但这还没分清模型需要的是随输入变化的内容，还是一个稳定的偏置。可在同一位置加一组对照：保留异常幅值的大致水平，只把它换成从参照样本估出的均值。[LLaMA2-7B/13B 的受限干预](https://arxiv.org/html/2402.17762v1#S3)在异常首次出现的层各替换一次；清零显著损伤五项零样本任务的平均准确率，换成 100 条 RedPajama 序列估出的均值却接近原结果，清零等量的中位幅值激活也未见相同退化。这支持该设置中的近常量偏置作用，不证明这些激活不携带信息，也不能解释每一个 sink。迁移前须核对层、位置、参照样本和原有任务，另付干预与回归成本；证据不足时保留原逐层读数，不按幅值决定可以删除哪个 token 或通道。<!-- source-family:SF-2024-ARXIV-2402-17762 -->

同一种竖条Attention图样还可对应不同计算：若sink的value范数和本头residual update都接近零，它可能帮助执行no-op；若value仍有内容尺度、跨query的output却近似低rank，它可能把共享信息广播到多处。两项诊断须一起读，不能把高权重或单个rank统计直接命名为功能。受限ViT对照中，register既可承载no-op也可承载broadcast，gating与register组合改善dense probe却几乎不改变全局分类，说明迁走sink位置不等消除其计算。[精确v1](https://arxiv.org/html/2606.08105v1#S3)仅支持这套条件诊断，不把理想single-sink推导推广全部LLM，也不由公共向量相加推出方差严格下降。逐层读出、干预与训练/探针费用仍在；诊断混合、任务或模型失配时，保原softmax/null/gate与更窄行为对照。<!-- source-family:SF-2026-ARXIV-2606-08105 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-17887:start -->
Attention sink 不是一个 token 的固有标签，而是 token-axis normalization 与 residual depth accumulation 的待验证耦合。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-17887:end -->

多模态解码中，sink 诊断也可以区分 token 当前权重与跨层增量：相邻层 Attention 的正向变化提出待增强的视觉位置，再用与目标 head 尺度相校准的 logit 增量干预；system token 的 logit 减项则尝试补偿视觉增强带来的挤占。这是条件启发式，不是原有指令质量的守恒。[PADE 的有限 VLM 对照](https://arxiv.org/html/2602.15556v1#S3)并未证明 subtract logit 就保持其他位置的 softmax mass：即使视觉加 a、system 减 a，归一化分母也可能增大而压低 user/history 权重。跨层增量不等证据真值，过强系数会退化，部分表值/设置也不能直接合并。新增测量、调参与运行成本需与视觉质量、指令保留及原模型一起验收；失配时保留成熟 Attention 或更窄输入检查，不把局部幻觉指标改善当所有层/所有任务的 sink 修复。<!-- source-family:SF-2026-ARXIV-2602-15556 -->

### Attention Temperature 必须随 Score Gap 结构校准

设最高分比每个竞争者都高 `Δ>0`，有 `m` 个这样的竞争者；用逆温度 `β>0` 乘所有分数。分子分母同除最高项的指数，第一名的份额就是 `1/(1+m·exp(−βΔ))`。例如 `βΔ=ln 9` 时，一个对手只分走 10%，九个对手合起来却分走一半。真实分差不齐时，把 `m·exp(−βΔ)` 换成按各自分差求和，就能看出为什么同样长度、同样第一名分数的两行也可能需要不同温标。

梯度是否敏感还取决于softmax行分布，而不只取决于logit量级。将一行概率从大到小记为p₁、p₂等，softmax Jacobian的谱范数可由`p₁(1−p₁+p₂)≤1/2`控制；接近one-hot与概率分散的长均匀行都可能让这一局部因子变小。因此“更尖”并不是单调改善稳定性的通则，Attention整体的敏感性还同时消费输入范数与Q/K/V投影。[JaSMin的受限分析与ViT对照](https://arxiv.org/html/2507.07814v1#S3)据此正则化分布相关因子，但CIFAR上的clean准确率或部分攻击指标可退步。计算/微分正则、超参搜索与任务回归都付费；局部界不合实际模型、clean/robust取舍不合时，保留原scaled-dot-product与已有训练正则，不从一个小Jacobian因子批准全模型收敛或所有攻击鲁棒。
<!-- source-family:SF-2025-ARXIV-2507-07814 -->

长上下文中简单固定 logit scale 容易在不同长度 regime 下过于平坦或过度集中，但“随长度取平方根对数、对数或对数平方”也不是普适定律。更一般的分析把每个 attention row 中距最大 score 不同 gap 内的竞争者数量写成 gap-counting function；临界 inverse temperature 由上尾累积尺度决定，低于它时顶层竞争者仍混合，高于它时 entropy 可能坍缩。<!-- semantic-body-binding:SF-2026-ARXIV-2605-12697 -->

这给出的是对 score-family 的诊断框架，不是所有模型的自动调参公式。实际模型的 score distribution、head 角色和位置策略会改变临界尺度；假设或校准不成立时，保留已有 scale，并用长度分桶的 entropy、质量与数值稳定性共同验收。

归一化本身也会改变有效 scale，而不必改变向量方向。对非零 Q/K，把 L2 归一化换成 Lp 归一化（p≥1），点积可写成 `α cosθ × (‖q‖₂/‖q‖p) × (‖k‖₂/‖k‖p)`；两个比值依赖各向量的形状，因此这是 pair-specific logit scale，不只是迁移一个固定 temperature。统一缩放没有选择或删去某些坐标，固定维度的范数关系也不认证任意维度的数值稳定性。[受限原实验](https://arxiv.org/html/2602.05006v1)仅在 TinyShakespeare 字符级六层模型上比较 p 与验证 loss，尚不足以排除有效 scale 混杂或证明大模型泛化；其相近训练时间不授普遍加速。换范数需要重新训练或至少核验质量、entropy、零范数处理与数值边界，并计校准成本；证据不足时保留 L2/QKNorm 或成熟 scaled-dot-product，不把局部替代机制当通用稳定保证。<!-- source-family:SF-2026-ARXIV-2602-05006 -->

限制logit变化也可作用于训练update，而不在每次forward归一Q/K：按另一投影矩阵的norm缩放本矩阵的head-wise学习率，使两边互相放大更新的程度有可核预算；分解MLA时还须联动各矩阵及共享参数的最保守预算。[受限更新分支](https://arxiv.org/html/2511.21377v1#S3)保留原forward，可与推断矩阵吸收讨论，但其界要求固定归一输入、weight norm非零下界及受界update；真实上游输入/LayerNorm也在学习时，额外变化不能被省略。每step有界不等永久不饱和或全模型收敛，near-zero分母、weight decay和optimizer状态须另验。应保存head/共享映射、norm与初始scale、实际更新和logit/任务轨迹；归约、跨head max、全超参搜索与训练回归都付费。假设、质量或净预算失配时保原QKNorm/clip、成熟LR/warmup与原forward，不由小模型高LR稳定或省两个norm批准普遍10%净速和Serving保证。<!-- source-family:SF-2025-ARXIV-2511-21377 -->

另一条稳定分支是在optimizer更新后检查本步最大attention logit，再按阈值比例缩放Q/K投影，而不在每次forward固定归一向量。[Kimi K2的MuonClip说明](https://moonshotai.github.io/Kimi-K2/)采用这种qk-clip接口；监测人口、阈值、Q/K及optimizer状态须共同保存，已观测批次受限不保证未来输入或全网稳定。当前说明的重复缩放记号不作为执行配方，作者零spike陈述也缺同规模等预算单组件对照。全logit监测、训练/调参与原质量回归均付费；失配时保成熟QKNorm、clip与LR/warmup，而不是由一次无spike批准普遍稳定。 <!-- source-family:SF-2025-MOONSHOT-KIMI-K2 -->

长度校准还可以改变 query 的坐标，而不只乘一个 head temperature。一条受限分支在聚合样本时，把每个 query 坐标乘上由 `log n` 生成的 learned base scale，再乘由该 query 生成的 `1+tanh(gate)`；这里 `n` 是聚合的训练样本数。不同坐标的乘子会改变匹配方向，因而它是 length 与 content 联合条件化的读取接口，不等于前述保方向的范数比值。gate 在 `(0,2)` 不代表 base scale 必定为正或随长度单调，更不能仅据输入含 `log n` 签发长窗稳定保证。<!-- source-family:SF-2026-ARXIV-2602-11139 -->

[Tabular 模型的必要对照](https://arxiv.org/html/2602.11139v1)支持这个具体接口与局部 toy 检查，但最终多阶段 checkpoint 和单组件消融有不同训练步数、head 配置与 prior；总排行榜收益不能全部归给门控，旧 prior 下新架构甚至退步。新增两个 MLP、重新训练与长度分桶校准都需计成本，15K negatives 的分类 toy 不证明 LLM 长上下文或生产延迟。聚合人口、训练 support 或质量失配时，保留成熟 scaled-dot-product、已验证的固定/逐 head scale 与原有归一化，而不让 learned length multiplier 代替独立验收。

在因果序列中，温标的输入也须遵守可见性。固定温标只调整合法 score 的相对差距；[一个自适应温标的反例](https://github.com/JDCurry/Diffusion-Based-Attention/blob/35a29501d2b55f0c2e056d0c4b7f9418638d696b/diffusion_attention_torch.py#L209-L233)先汇总整张未遮罩的 query–key 分数矩阵，为每个 head 计算一个共享温标，再遮掉禁止边。未来后缀即使没有 Value 读取边，也可能经温标改变前缀行的合法权重；即使先逐行遮罩，若共享统计仍取决于未来 query，也不能保证前缀不变。可以只用当前 query 的合法 keys 或可增量维护的前缀统计，再按[第17章的 prefix invariance](./17-transformer-layer.md#causal-不是-mask-属性而是-block-不变量)分查整段训练与增量解码。额外打分、统计和校准需要单独计费；不满足可见性、指标目标不一致或收益未证实时，保留已验的固定温标。该反例只界定温标的依赖，不证明源码另算了扩散，也不以其日志证明校准收益。
<!-- source-family:SF-2025-GITHUB-JDCURRY-DIFFUSION-BASED-ATTENTION -->

## 从概率读取到差异与连续读取

归一化不仅可以调节分数，还能与不同的读取定义组合。下面先保留合法支集，比较凸平均、偏差读出和连续插值；每一步改变的是算子本身，而不是原softmax的同义执行方式。

同一份QK匹配也可以先做竞争性重排，再保持非负读取，而不必另学一对Q/K或让Value带负系数。[ISA的受限视觉分支](https://arxiv.org/html/2607.12881v1#S3)同时计算softmax(z)与softmax(−z)，相减一份可学强度后截到正ε，再逐行归一并读取V。它仍是凸组合，不是保留了某种被softmax丢弃的负信息：两份归一都对logit共同平移不变，低score也不等真实有害来源。截底会让部分位置失去局部梯度，全clip时还可退回均匀读取；强度初值不保证训练后始终非负。该论文只验视觉双向读取；若将此算子迁入含causal/padding mask的上式，双归一必须共用允许边集，禁止边不参与softmin或ε截底并保持零，不能把已加−∞ mask的整份score取负后计算softmin；这是本项目迁移约束，不冒作者已实现因果版本。局部ViT分类与OOD对照支持这一算子分支，却不由更集中的热图签因果解释；softmin、减法/截底、归一、训练及目标任务回归仍计费，不能从少一套投影推零FLOPs或服务加速。细节质量、数值或预算失配时，保普通softmax、已验混合层与独立consumer检查，不把更尖的权重当新增证据或无损替换。<!-- source-family:SF-2026-ARXIV-2607-12881 -->

加权读取给当前 token 一个 contextual mean，却没有直接表达它偏离这个均值的方向。一个可混用的 head 分支保持同一 attention 权重 P，把输出从 PV 改为 V−PV，再经原有 output projection 与 residual 加回 hidden state。普通 head 继续负责读取，偏差 head 提供局部差异接口，不需新增可训练参数；它仍计算 attention，不能由参数不增推出算力免费。<!-- source-family:SF-2026-ARXIV-2602-09297 -->

输出投影可改变方向和符号，所以 V−PV 不自动使 token 方差单调下降，也不是所有层都应替换的 smoothing 定律。[Laplacian head 的受限对照](https://arxiv.org/html/2602.09297v1)中，图像分类几何与成绩的关联支持这一设计分支，但最佳 head 比例依任务而变；语言模型部分任务退步，分类中的 Neural Token Collapse 不能直接移交给 self-supervised next-token 目标。比例校准、额外读取路径与训练仍付成本；几何或质量不合适时保留普通 PV heads 与已验证的归一化/residual，不让局部均值或理想几何替代任务验收。<!-- source-family:SF-2026-ARXIV-2602-09297 -->

Softmax 对离散位置加权并不是唯一可归一的读取方式。若把相邻的 key 与 value 沿原顺序线性插值，当前 query 就能在可见前缀的一条连续 memory curve 上定义指数相关性密度；输出是 value 对该密度的积分，再除以总 mass。段内score为线性函数时，mass与value的一阶矩可解析计算，query既决定某段有多重，也决定在段内更靠近哪个端点读取。两端补常数half-token区间，可以让所有score相等时仍还原uniform因果读取，而不额外偏向中间位置。

这改变的是模型的Attention算子，并非对原离散softmax的精确加速。每个query仍读取历史各段，序列复杂度仍是二次；接近相同端点score时还要用连续极限/稳定级数，避免解析式的数值消减。[Continuum Attention的受限实验](https://arxiv.org/html/2610.20586v1)只覆盖约5M参数TinyStories byte-level、五seed与192/512长度；额外disjoint slice此前被看过，属于探索性验证，Metal前向亦有变慢反侧。插值、指数矩、梯度与专用实现都付成本；更大规模或运行效率未过验收时，保留成熟离散softmax，不把小规模NLL改善或解析可积当作通用能力/吞吐保证。<!-- source-family:SF-2026-ARXIV-2610-20586 -->

## 路由权重不等于独立的知识贡献

归一化权重描述的是本次路由，而不是每个位置独立贡献了多少“知识”。即使某个位置权重很小，它的 Value norm 或方向仍可能影响结果；一批位置的作用还可能互相抵消。因此研究“读取需要多少位置”时，必须先说清干预：删除尾部位置但保留原权重，与留下少数位置后重新归一化，不是同一个实验。

例如一维Value取`[0,100]`、权重取`[0.99,0.01]`，输出仍是`1`，而且全部来自第二项。这个算例不在评价哪个位置“更有知识”，只说明路由系数必须和实际载荷一起读；按低权重删位置之前，还需检查Value与后续计算。

设保留集合的原权重和为`m`，保留/删除部分的加权平均Value分别为`mu_S`、`mu_T`，则原输出是`m*mu_S+(1-m)*mu_T`。以“原输出减去干预后输出”定义误差，只删除时为`(1-m)*mu_T`；重新归一化后为`(1-m)*(mu_T-mu_S)`。小的尾部mass只控制系数，Value尺度和方向仍决定实际误差；下一层非线性和最终任务loss还会继续改变影响。用原模型NLL的变化定义“retrieval capacity”，测到的是特定干预下保留原行为所需的路由支持，不是模型存储事实的数量。[受限Attention retrieval实验](https://arxiv.org/html/2609.37879v1)先计算完整Attention再选择位置，因而也不构成稀疏实现的加速证明。真实稀疏执行的质量、选择开销与缓存问题交由第45、49章处理。
<!-- source-family:SF-2026-ARXIV-2609-37879 -->

凸读取还可能在一个更窄的读出合同下限制可改变的结果：固定每个样本的 final embeddings，并用同一 scalar linear head 比较 attention pooling 与 mean pooling，令每个样本凸包相对均值的最大半径为 `R_s=max_i||h_si−mean_s||`，`Rtilde=RMS_s R_s`，mean prediction 的非零标准差为 `sigma0`。若 `||w||>0` 且 `Rtilde<sigma0/||w||`，则 PCC 的绝对变化不超过 `2Rtilde/(sigma0/||w||−Rtilde)`。[该局部定理](https://arxiv.org/html/2602.17898v1#S2.SS4)说明高度同质的固定特征未必能只靠换凸权重获得明显相关性增量；接近条件边界时界会变松，并非全 Transformer 或 LLM 的能力上限。改变 encoder、head 或加入非凸残差会改变比较对象，训练与校准也有成本；任务只需稳定聚合或假设不满足时，mean/softmax 仍合理，需要新信息时应先检查表示与非线性组合，不把更尖的权重当成新增证据。<!-- source-family:SF-2026-ARXIV-2602-17898 -->

权重矩阵的谱也不能直接替某个输入上的匹配分数谱签字。忽略位置变换时，bilinear weight 是 W_QW_Kᵀ，而实际 logits 还消费 X；加入 RoPE 后，又要按真实 Q/K 对象诊断。一项[受限输入谱研究](https://arxiv.org/html/2604.04384v1#S3)比较 weight 与 row-centered logits 的能量分布，说明固定参数容量和当前数据上被使用的方向是两个对象；该比较并未控制所有位置变换差异，不能将全部低维性唯一归给 data manifold。较低 effective rank 不批准无损 attention 压缩：softmax 行误差的界另需左右 singular vectors 都不局部集中及 nuclear-tail 条件，正文只测右向量/variance 不能替代它们；rank截断的实际行L1误差、value加权输出、跨层与最终任务仍分别验收。谱分析/SVD与可能的压缩路径均有成本，条件或质量未闭时保留 dense 与已验稀疏/互补读取，不由低能量尾部批准生成正确。<!-- source-family:SF-2026-ARXIV-2604-04384 -->

即使 head dimension 和数据分布不变，训练规则也会改变上述**权重乘积**的谱。把匹配或线性读出中的一对因子记为 $A,B$，只让任务损失通过 $W=AB^\top$ 读取它们。若对两个因子施加同等 L2 惩罚，在固定 $W$ 的所有可行分解中，$\tfrac12(\|A\|_F^2+\|B\|_F^2)$ 的最小值是 $W$ 的核范数，也就是奇异值之和；均衡分解让两边共同承担这部分尺度。于是评估的不是「weight decay 改小了每个参数」这么简单：在因子宽度允许的秩域内，[受限分析](https://arxiv.org/html/2410.23819v1#S3)给出均衡因子的局部最小与乘积核范数目标局部最小的对应，解释为何相同的 head 宽度可学到不同的有效维数。

连续 L2 梯度流中的因子均衡结果不等于实际 AdamW 的严格等价。作者在有限 Transformer 训练中观测到谱收缩，但过强的 Attention decay 也可能恶化困惑度。选配置时，应分别记录各投影的 decay、乘积谱、真实输入上的 logits/输出和任务质量；若尝试物理压缩，再独立测量存储、内核和质量。低有效秩并不会自动改变执行张量形状，也不是建议把原本有效的稠密 Attention 或已验证的优化器配方换掉。<!-- source-family:SF-2024-ARXIV-2410-23819 -->

路由还可以在训练时接受独立的人类标注，而不只在训练后被拿来解释：对有rationale的分类样本，在任务loss之外，约束选定层与head的CLS到输入token权重接近标注mask。[受限双语分类分支](https://arxiv.org/html/2511.07065v1)把“希望模型看哪里”变成一条可审查的监督接口，却不保证其它head、Value或后续层只用这些证据；归一化权重和含多个1的二值mask也不是同一分布，目标尺度与有效token人口必须明确，不能把未闭的印式补成完整匹配配方。Attention更像人类rationale、删去或只留片段后的confidence变化，以及真实分类/群体质量应分验：改输入会改变语义与分布，解释重合提高仍可伴classification、comprehensiveness或群体AUC反退。多数标注与事后专家复核各有选择人口，不能由对齐分数、复核后删题的成绩或一个读出头批准完整因果解释和普遍公平。标注/分歧处理、token映射、层/head及权重搜索、重训与独立任务/群体回归均付费；标注支持、实际效用或群体质量失配时，保原分类目标、外部人审与较弱监督，不让人可读热图替最终决策和部署资格签字。

<!-- source-family:SF-2025-ARXIV-2511-07065 -->

也可以保留softmax概率，却按当前query的原始score给Value乘`1+γ·softplus(score)`，改变的是信号幅度而非可见边或归一化路由；gain随query变化，不能无条件折进静态KV。这种干预更服从context，并不认证context真实；所谓SNR改善还依赖相关项对齐、gain近似一致及噪声近常量，不能升为普遍单调定理。[RCA的有限Llama对照](https://arxiv.org/html/2606.01923v1#S4)有coverage指标反退，较大gain还弱于原模型，少数closed-book近似分数也不证明always-on无害。校准/搜索、额外score/gain执行及独立质量回归均计费；输入可信度、数值或预算不合时关闭gain，保原attention与外部证据核验，不把routing/gain分离授为消除幻觉。<!-- source-family:SF-2026-ARXIV-2606-01923 -->

选择多少位置，还可先约束分数的形状，而不直接规定一个Top-k。对非零非负向量y，以H(y)=||y||1²/||y||2²度量有效support；它对正比例缩放不变，但H≤l不等于恰好只保l个非零。一条[受限锥边界投影分支](https://arxiv.org/html/2611.04479v1#S3)先迭代移除低于当前阈值的坐标，再在共同active support上选择边界点：保持该子向量L1的仿射外推，与到对应边界generator的Euclidean投影可落在同一方向，却相差一个正径向系数。相同support与相同形状，因而不认证相同幅度或加权输出；只有下游确实对同一非零向量作齐次归一化时，该共同系数才会抵消，这一代数条件不能代替实际算子验收。

这条几何关系须限定在方向和分母均有定义的非退化分支；零向量、全相等正分数、support维数恰等目标值及阈值ties都要另设可验证处理，不能把未排零方差的计数界当全输入保证。有效support、实际非零数、最终读取误差与任务质量应分别回归，原有限分类对照仍有任务退步；单调删除可保证有定义路径有限终止，却不自动使多轮扫描最坏线性。分组/阈值、训练适配、稀疏索引和真实kernel全部付费，mask存在及主导项复杂度不证明已跳过dense计算或改善服务SLO；几何、质量或净预算失配时保原归一化、已验Top-k/结构化支集或dense读取，不由投影名称批准无损替换。<!-- source-family:SF-2026-ARXIV-2611-04479 -->

扰动下的读取边界，也必须保留‘往哪里看’与‘在那里读到什么’由同一输入共同决定的关系：把attention权重上界与Value上界独立配对，可能得到任何真实token都无法同时实现的最坏输出。[受限的conic认证分支](https://arxiv.org/html/2611.00585v1#S4)对固定单head、连续token支持域与一个线性输出方向共同提升这些乘积，结合指数下界、secant上界及权重方差约束，使小半径下证书与真实最坏值的差可降到二阶；这不是模型输出自身只变二阶，也不认证多层网络或自然语言任务。固定query且各key独立变化时可另用可分离的标量求根得到最坏参照；query与key共同在box变化则可带来组合困难，不能把该界搬成任意ball或任意扰动都难。求解器返回的近似目标值不自动是上界，仍须核对dual残差、输入区间和数值舍入；该研究的浮点余量未实现interval-arithmetic证明，不能当已验证的软件证书。投影/区间制备、全部LP/SDP与分支及实际任务回归均付费，长context的矩阵规模与宽区间会使费用和松弛变大；支持、数值或预算不足时保原attention、较窄可核域与Unknown，不由较松证书判模型脆弱，也不由局部更紧的界批准全系统安全。
<!-- source-family:SF-2026-ARXIV-2611-00585 -->

集中与分散的路由还可用不同估计器共同处理：先精算一份确定的候选并集，再从其补集均匀采样，估计剩余的softmax分子与分母后共同归一，而不只丢掉尾部或独立混合两份输出。[vAttention的受限分支](https://arxiv.org/html/2510.05688v1#S4)据此按query/head提出预算；补集大小必须按去重并集计算，分子/分母各自的估计也不自动令它们的比值无偏。中心极限定理的大样本近似、未知人口统计的plug-in与严格有限样本证书有不同前提；实际实验又只用分母relaxation，分母很准不保证相消后的Value分子或完整输出相对误差很小，更不继承全层/任务质量保证。候选索引、采样/统计、host KV搬运和真实kernel全部付费，稀疏率不是端到端倍率；预算、Value几何或实际质量失配时，扩大读取、回dense与原缓存路径，分别验局部算子误差、完整模型和服务费用，不让“verified”名称替代实际证书条件。

<!-- source-family:SF-2025-ARXIV-2510-05688 -->

可以用三条边看清比值里的偏差。设未归一权重为 `[1,1,9]`，标量 Value 为 `[0,0,1]`，全量输出是 `9/11`。固定保留第一项，在后两项中等概率抽一项，把抽中项的分子、分母贡献都乘 2。两个可能的结果是 `0/3` 和 `18/19`，分子与分母的期望分别是 9 和 11，输出期望却只有 `9/19`。若直接在留下的两项内做普通 softmax，不作抽样修正，输出期望又变为 `(0+9/10)/2=0.45`。这两种近似都可能错，误差来源并不相同。

随机性也可直接决定每个位置本轮能与谁交互，而不为每个query先运行内容选择器：把token均匀打散成小组，只在同组内计算交互，并在后续步重新分组。[随机批Attention的受限分支](https://arxiv.org/html/2511.06044v1#S4)把单轮工作换成较小局部计算，但同组成员是采样支持，不是模型已判相关的信息。给定固定状态，对未归一的成对交互，已知纳入概率可以支持均值无偏；若改成各小组内softmax，随机分子再除随机分母通常不保原完整读出，不能把两者混成同一无偏算子。其连续动力学误差还依赖固定权重、平滑有界交互、有限时间和重新分组间隔，不是任意离散Transformer、重训网络或任务质量的收敛证书。Shuffle后的原位置、padding与允许的边必须恢复，随机共享一组也不准许跨样本/tenant或未来位置泄漏；更少局部矩阵未必免去置换、同步与通信。全部重训、分组/恢复、各卡驻留和独立质量回归均付费，有限多卡可运行不等总显存更少，通信未摊销时亦无已证净速。支持、归一、身份或真实预算失配时，保dense读取、较大组与已验固定稀疏路径，不由随机批名或连续误差界批准无损Attention、普遍表达增强和服务加速。

<!-- source-family:SF-2025-ARXIV-2511-06044 -->

要在读取之前少算，还需要比主 Attention 更便宜的选择器，而不是事后从完整分数中挑位置。一条可训练分支用低维、多头的 query/key 内积经 ReLU 聚合为 index score，以 Top-k 决定核心 Attention 的可见支集。选择器先在主模型冻结、仍采用 dense Attention 时，以跨 head 聚合并归一化的 Attention 分布作为 KL 目标；切换到稀疏读取后，再联合继续训练主模型，并在选中集合上对齐 indexer。Indexer 输入与主模型计算图分离、分别接受 KL 与语言建模损失，避免把选支集误解成无需训练的通用剪枝。<!-- source-family:SF-2025-DEEPSEEK-V32-EXP -->

这条路径把核心读取从 `O(L²)` 收窄到 `O(Lk)`，却没有把整个算子变成线性：indexer 仍作二次打分，Top-k、gather、低精度实现和继续训练都付成本。[固定版本 DSA 报告](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-V3.2-Exp/840f3c924a6b1604b1998baebf0c5f167e10375a/DeepSeek_V3_2.pdf)支持这个机制，但新增训练预算和推理长度变化没有隔离全部质量归因，部分任务仍退步，不能称普遍无损。短序列或选择误差抵消收益时，dense 路径仍合理；长上下文也需分别验收选择质量、完整执行成本与缓存读取，第49章负责具体执行计划。支集确定后如何补偿被省略的信息，则是下一条互补读取分支的问题。

选择器也可以先把相邻keys压成块均值，再按query与均值的相似选少数块，精算块内原tokens；这时需要检查相关信号是否被无关成员稀释。[受限MoBA分析](https://arxiv.org/html/2511.11571v1#S3)在独立、归一化内积与固定有效signal等假设下，得到块分数差的SNR随 `Delta_eff*sqrt(d/(2B))` 变化，说明减小块长B可能帮助单个相关项出头。它是一对块错序的近似模型，不是全部top-k可靠性证明；真实协方差、块内相关项数量与边界变化都可能改变结论，不能由更小B自动推出更好任务质量。

可训练的短因果卷积还可把邻近信息加入key，并将变换后的key同时用于均值路由和实际Attention；它没有新增真实证据，质量变化也不能全归选择更准。未来块应被排除，当前块保留原causal读取；块长、选中数、卷积/权重、位置与mask共同定义被读支集。小块增加候选与Top-k费用，主读取稀疏也不消除全centroid扫描；第49章的间接索引、连续片上tile与重算只能改善执行，不能替选择质量签字。所有路由/卷积、索引重排、前后向及重新训练和独立任务回归均计费；相关信息跨块、长度外推或实际预算失配时，保留较宽支集、已验固定稀疏或dense读取，不由条件SNR、名义稀疏率或单算子倍率批准无损与全模型净速。

<!-- source-family:SF-2025-ARXIV-2511-11571 -->

在进入这条互补读取分支之前，还可以先改变选择器自身的搜索结构，而保持选中原始 KV 后的 Attention 读取。将 learned index keys 聚成有限大小的 bucket，已关闭 bucket 保持不变，再按 latent hierarchy 搜索候选，能避免每个 query 都扫描全部 index keys；flat 扫描与 tree beam 搜索却是不同成本和误选路径，不能因为主 Attention 稀疏就宣布整个算子次二次。训练还须区分冻结主干只蒸馏 indexer，与连同模型学习这种读取接口；一条路径训练有效，不自动授权另一种层级或长度部署。<!-- source-family:SF-2026-ARXIV-2610-42147 -->

[LSA 的受限对照](https://arxiv.org/html/2610.42147v1#S3)中，超长 tree 检索有显著质量退步，native 训练仅验证 flat 128K，单请求 decode 亦可回到 flat；树搜索省 index scoring 不等 KV 容量固定。聚类、层级维护、选择、继续训练和完整 cache/通信都计费，单层 kernel 倍率、单请求整模时延与并发 SLO 分开。层级误选、长度外推或净收益未验时，保留 flat/dense、较短窗口与独立任务回归；随后互补读取仍解决另一问题：未选信息怎样近似参与输出，而不是怎样搜索候选。

层级候选搜索与最终跨层读取还可以共用粗细表示，但两项仍要分别验算。[LLSA 的受限视觉算子](https://arxiv.org/html/2512.16615v1#S4)在最粗层作完整比较，再展开入选父块，细层不必扫描整池。若分块比例和层数固定，最粗池仍会随输入扩大，完整比较的项不能从复杂度中删去。若输出又同时读多层代表，须分别确认这些代表是否重叠、如何计入同一次归一；即使同块原 key 相同，乘大其 key 会改变 logit，乘大 value 会改变输出幅度，都不是给 softmax 多一个相同候选。应绑定层配置、选中范围、实际执行索引与完整读口，分测核、训练和实际输出保真。索引构造、保存、前后向与质量回归全费；层数、读口或净质量失配时保直接全算或已验稀疏规则，不由理论项、局部内核倍率批准所有长度的服务净速、密集等价或无质量代价。<!-- source-family:SF-2025-ARXIV-2512-16615 -->

若需要真正少算部分路由，可以把保留支集内的归一化 sparse Attention 与另一条互补低秩读取分开计算，再用 learned gate 混合两条已各自归一的输出。Gate 是训练得到的混合系数，不是原 dense Attention 的真实保留 mass，也不保证精确恢复删除部分。[SLA2 的受限分支](https://arxiv.org/html/2602.12675v1)改变了读取与训练接口；实施时须只在允许支集上求 softmax，字面把分数乘二值 mask 会让被删位置仍有非零概率。少量更新和 QAT、支集选择、低秩路径及 kernel 都有成本；作者 kernel 加速与排除 offload 的模型延迟不是包含传输的端到端收益，质量也并非全任务支配。Gate 或低比特路径回归、选择成本抵消收益时，保留原 dense Attention、成熟 sparse 路由或更高精度，不把路由系数解释为每个位置的知识量。 <!-- source-family:SF-2026-ARXIV-2602-12675 -->

省略的块还可以用 centroid 保留近似贡献，而不先删除再独立补一条输出。一个受限分支聚类 Q/K，为未精算的块让原 query 读取 key 与 value 的 cluster mean，并把 cluster 大小计入与精确块共同的归一化；再用 query centroid 探测各块的近似误差，按误差与块面积之比分配 exact 预算。这与按 attention mass 选块、或两条归一输出经 learned gate 混合不同，未归一误差只是排序 proxy，归一化耦合和 value 差仍可使它失准。[有限视频对照](https://arxiv.org/html/2603.08982v1)支持质量—计算取舍，不授最优路由或 dense 输出等价，部分质量退步且更快配置会降低保真。聚类、排列、探测、centroid 聚合与专用核均付费；分群、归一化或真实净收益不稳时，应扩大 exact 预算、保留成熟 sparse 分支或回退 dense Attention，具体 IO 与缓存执行仍由 runtime owner 验收。<!-- source-family:SF-2026-ARXIV-2603-08982 -->

选择粒度与执行粒度还可分开：每个 query 先挑选 key clusters，再让一组相似 queries 精算其选择的并集，未精算部分仍以每个 query 自己的权重读取代表点。[受限视频算子](https://arxiv.org/html/2611.17930v1#S3)在较低维的 Q/K 交互空间中完成这些决策，但 residual 必须取实际执行并集的补集，不能仍按各 query 原选择补偿，否则会重复计入其他成员带来的 keys。整 cluster 与并集会扩大真实读取，因而要分开名义 per-query budget、实际 pair density 与完整时间；较紧的尾误差界也依赖被省略 logits 的近似误差，不保证逐输入更准。残差、重排、投影与结构刷新均付费，逐 query 选择也并非在全部视频对照胜过共享选择；密度、质量或净预算失配时，扩大读取、减少结构复用或回 dense，不能由很小的名义预算批准等比例省算与生成质量保持。<!-- source-family:SF-2026-ARXIV-2611-17930 -->

Key压成代表点后，还可按当前query tile的attention mass细分代表，而不将一次全局聚类永久当作读取精度。先为每个parent及其children计算count与Value总和，再让tile只对重要parent展开children；只有对量化后keys，分组求和才与逐key读取等价，不是原dense Attention的exact执行。若迁移causal或padding读取，count与Value聚合也必须对应当前query的允许支集，视觉全局全树统计不能直接充当前缀cache；这是本项目可见性约束，量化分组等价不豁免mask。[AVQ的受限分支](https://arxiv.org/html/2607.12789v1#S4)约束parent等于children均值，从child logits恢复parent logit，并同时修正分子/分母以替换被细分的贡献，避免父子重复计数；logit均值关系不等指数均值关系，top-P也未省去全树预聚合。空code的count虽为零，其极端logit仍可破坏runningmax，所以稳定最大值只读非空code，并将空权重/修正显式归零，不能依赖∞乘零自然消失。层级训练、全树统计/scatter、tile选择、重排与专用kernel都付费；受限视觉质量前沿与synthetic长序列kernel倍率不构成同质量LLM或整模服务加速。量化、数值或真实净收益失配时，增大精度/读取支持、减少替层或保原FlashAttention，由原任务与runtime另验收。<!-- source-family:SF-2026-ARXIV-2607-12789 -->

把组大小计入归一化以近似原读取，与刻意消除重复组的权重，是两种不同目标。已知分组时，给每个token的logit减去log组大小，只把该组总mass改为组内exp(score)的平均；先平均score再取exp则会平滑组内高分尾，不能把两者都叫去重。若含目标在内的所有组都同大小，统一减常数甚至不改变softmax。[受限相关干扰对照](https://arxiv.org/html/2610.34682v1#S8)把计数与score变化分开，在冻结embedding检索中也观察到组平均可帮助singleton目标，却可抹掉目标组内多条有效证据；固定score/同温度/目标singleton的mass比较不能扩大到任意相关目标与真实网络。供给分组不等模型已学会可靠聚类，score相关也不认证语义冗余。计数修正仍须打分所有tokens，centroid可预制却支付全组制备/更新与Value聚合，不能从token数推服务净速；真实Q/K、group或任务质量不合时保原softmax、精确候选与分项group核验，不由局部mass/检索结果签fullTransformer无损或更强相关必更难检索。<!-- source-family:SF-2026-ARXIV-2610-34682 -->

## 路由改变前，先区分可见边与读取偏好

标准 mask 先限定哪些位置合法可见，softmax 再决定在合法位置间如何分配权重。减少候选连接、增加跨分支连接和修改已有连接的 score，是不同操作；每一种都需要保留自己的可见性与质量边界。

多个方向/类型的流组合时，合法性还须检查跨block可达路径，而不只看每个query的当前mask：目标与历史流可以向前编码，预先确实可知的未来协变量还可双向编码；若协变量query读取target key，下一block便可能沿反向状态把较晚target带回较早预测。因此可只允许target query读covariate key，禁止反向边，权重共享不抹这份不对称信息合同。[TiRex2的受限分支](https://arxiv.org/html/2607.01204v1#S3)用类型mask隔断该两block路径，仍要核future-known的真实可用时点，字段名“known”不取得未来观测权限。正向recurrent state可逐patch持续更新，不表示future-known变化后反向状态无需重算；32M累计输入context实验不是32M开环horizon，变量间读取亦仍随变量数付费。模型预训/长context后训、typed mask/双向状态、重算及独立泄漏与质量回归都计费，有限合成/逐benchmark checkpoint对照不授所有分布无泄漏和常量全成本。可用时点、状态或条件不稳时，保纯前向/单变量路径、去掉未知未来条件并重新验证，不以单层mask或较低预测误差批准因果信息流。<!-- source-family:SF-2026-ARXIV-2607-01204 -->

<!-- semantic-body-binding:SF-2025-ARXIV-2511-05832:start -->
对二维输入，局部邻域也可以由一条空间填充路径提出，而不固定为原坐标中的方窗：先按 Hilbert 次序排列 token，再在一维序列上定义 window、slide 或 neighborhood，让部分局部关系更容易落进连续 block。[受限局部 Attention 分支](https://arxiv.org/html/2511.05832v1#S3)因此同时改变可见 support 与执行几何，不是保留原二维方窗每条边的无损置换；路径近邻也不保证全部二维近邻在一维都很近。Shift 端点、mask 和相对位置偏置必须随新 support 一起定义，并经训练适配与任务质量检验，不能只把相同 HWA pattern 的 dense/sparse 一致性当原方窗等价。Empty block 越多仍不代表等比例端到端收益，partial block、重排/QKV、mask/RPB、block size 与成熟优化 kernel 都会改变费用；受测ImageNet仍有小幅质量下降，加入前后处理后部分时间差会消失。路径/shape制备、全部训练与重排和真实 kernel/质量回归均计费；关系漏失、硬件供给或净预算不合时，保留原方窗、成熟 neighborhood/SDPA 或 dense Attention，不由局部4x/18x对照批准全模型无损与生产加速。<!-- source-family:SF-2025-ARXIV-2511-05832 -->
<!-- semantic-body-binding:SF-2025-ARXIV-2511-05832:end -->

结构输入也可以直接决定逐层读取的支集，而不先把整张关系表串成文字：以cell为token，将value/datatype与table/column语义分别编码，再交替读取同列、同行及有方向的主外键邻域，必要时另接full attention。[Relational Transformer的受限分支](https://arxiv.org/html/2510.06377v1#S3)把关系图交给mask消费者，不让相同目标表的不同外键角色自动变成可区分语义，也不证明每类全局层都必需。采样的有限子图、时间cutoff、当前tasktable与历史标签须同输入一起保存；zero-shot不等没有目标实体历史或目标validation选点。打印的binary mask乘logit只会把禁边置零，softmax仍分配正质量，不能照此签不可见；采样算法未闭的parent时间guard/整row超窗也不由文字承诺补齐。全部cell/text编码、子图采样、基础预训、逐目标选点与适配回归都付费，局部吞吐不代数据库服务SLO；schema角色、时序或预算失配时，保显式join/时间过滤、已验表格或图模型与原始数据，不由统一cell接口批准无泄漏、任意schema迁移和完整recipe。<!-- source-family:SF-2025-ARXIV-2510-06377 -->

外部关系也可以只改读取偏好，而不定义合法边：在QK内容分数上加每head缩放的样本关系R，再另施label可见性的mask。[TabRel的受限分支](https://arxiv.org/html/2512.07310v1#S4)中，R为零仍允许非零softmax质量，不能把“无关系”当不可读；把整行R拼成feature再比较行距离，又不是直接使用当前pair的关系。带label的background与待预测trial须分责，原协议训练前已知test features及其到train的关系，是transductive支持，不自动服务任意后来样本。应共同保存关系来源/强度、背景标签、trial/validation mask与split、feature/取层和head系数，不能由关系表名称取得causal真值；原learnable-distance未闭处不补metric/收敛配方。小型回归中attention模型可明显弱于关系kernel/树，更多参数并不保证更会用关系，治疗指标也不成为临床因果效益。全部外部关系制备、N²读口/背景label驻留、选参训练和独立缺边/噪声及新样本回归都付费；支持或质量不合时，保原content attention、已验关系kernel/普通模型与真实标签，不由稀疏R、零未知label或更高局部分数批准无泄漏、inductive泛化和免费结构先验。
<!-- source-family:SF-2025-ARXIV-2512-07310 -->

### Sparse Support 与 Value Normalization 是两步决策

回到 `[2,0,2]` 的末行。若选择器只保留两端，哪怕精算其全部分数，读回的也只能是 `[1,0]`，因为两个 Value 相同。中间那项原来只分到约 0.198，却独自提供了第二个坐标。要定位误差，可先固定候选，用原始分数在其中重新归一，与全量读出比较；再保持同一候选，换成拟部署的打分与归一化。前一步已经丢失的坐标，后一步单靠调整权重补不回来。

Dense mask 预先规定全部合法边；固定 chunk sparsity 用较低成本换取静态邻域，不同位置的邻域可以不同，但不会随当前查询内容而重选。[一种可微的两阶段设计](https://arxiv.org/html/2605.18753v1#S3.SS2)先让 `α-entmax` 将低于门槛的块权重精确置零，留下的块数随分数分布变化。再把块权重分到 token，给尚无完整摘要的近对角区域另留份额，得到每条合法边的先验 `g_j`。只在 `g_j>0` 的支集上做 `softmax(s_j+log g_j)`，相当于把 `g_j·exp(s_j)` 一起归一。于是选择器既能排除整块，也能让保留下来的同分 token 按不同份额参与读取。

动态 support 可以减少无效关系，却新增 chunk controller、索引与稀疏 kernel 复杂度，也会因 support 抖动漏掉必要 token。选择不稳定、backend 无法兑现稀疏收益或质量回归失败时，应回退 dense attention 或固定窗口。现有证据只支持作者结构和 benchmark，不能证明 variable support 普遍优于成熟 dense kernel。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-18753:start -->
层次稀疏 Attention 应先冻结可见 support，再在该 support 内归一化 Value 读取，分别验收两层错误。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-18753:end -->

若更在意选择器成本，还可放弃逐query选支集，先由当前token表示为每个head算一个列偏置，再按它选固定数量的K/V位置，保留全部Q。[一条受限视觉分支](https://arxiv.org/html/2611.04657v1#S3)把同一偏置加到各query的logits；它表达本输入内共享的读取倾向，不是跨输入的绝对重要性，小偏置也不严格上界内容匹配后的贡献。只有在K/V投影前gather，才避免弃列计算，事后mask不获同样节省；代价是query特有信息可能被提前丢弃，训练也须适应缺列。Bias、Top-k、gather、额外训练与完整质量回归仍付费，所测分类/检测有精度反退，不授语言生成或SLO保证；重要性代理、质量或净费用不合时，保dense或已验query-dependent selector，而不把共享列预算当无损简化。<!-- source-family:SF-2026-ARXIV-2611-04657 -->

候选支集也可由来源token本身的Value表示提出，而不每次用当前query重新比较全部候选。先学习各head的内容显著性，再在每个合法因果前缀内保留有限Top-w位置，随后只对这些位置做真正的query–key匹配和归一化读取；不同head可读不同位置。同一来源分数可以复用，却不等任意query的相关性，也不是SSM已把历史压成固定状态：完整历史K/V仍可保留，省掉的是部分匹配/读取计算，而非自动省掉全部缓存。

[DMA的受限训练与kernel对照](https://arxiv.org/html/2508.02124v1)支持这条内容选择分支，不授dense等价或端到端服务SLO。原文乘性mask与加性样例不一致，离散TopK索引也不能由“可微”命名补成完整梯度配方；只有相对给定mask，跳过完全禁用的block才是同一稀疏算子的执行优化。超训练长度和部分任务仍会退步，w、head布局、位置编码、selector/索引与完整KV都进入执行费用；局部kernel倍率须绑定实际shape/测量口径，不能从O(nw)项推全部pipeline复杂度。来源显著性漏掉当前query所需信息、训练或净费用失配时，放宽支集，保query-conditioned选择、固定窗口或dense attention，不以较少匹配批准通用长上下文保持。

内容路由还可以受跨更新的连续性目标约束，而不只在每次更新独立挑选连接。[一条受限自组织分支](https://arxiv.org/html/2510.01585v1#S3.SS3)先由当前 token 的 Q/K 内容生成 edge score，再惩罚相邻表示更新之间同一 token pair 的 edge 平方差；这个训练消费者偏好缓慢演化的读取图，与第22章保存并传递稀疏地址状态不是同一机制。图变化小不证明关系真实、迭代收敛或任务所需连接不变；突变关系反而可能被连续性 prior 抑制。若输入、建图与读出仍保持排列对称，内容图也不能恢复任意原序列顺序，必要的显式位置、causal mask 或结构输入仍须另行保留。有限小模型对照不授完整训练预算相同或所有基线更快；全部候选评分、edge 比较、top-k、各轮 memory 读写及训练回归都付费，选中边的 O(nk) 不覆盖整条路径。拓扑变化与质量失配、顺序信息不足或实际成本不合时，保留独立逐轮路由、受控固定 support 或 dense Attention，不把稳定图当作正确图或无损加速的证书。
<!-- source-family:SF-2025-ARXIV-2510-01585 -->

视频的稀疏support还要声明真实时间与空间布局，以及预算在哪些query之间共享。[一条受限视频分支](https://arxiv.org/html/2506.23858v1)逐层循环一维、二维与三维block划分，用block均值粗筛，再在同一head的全部query–block交互中分配预算，而不要求每个query各拿相同top-k；被选中的仍是原K/V，不由均值替掉全部内容。累计相似阈值只是一种选择规则，归一化、负分及空support未闭时，不能推最低保留量、概率mass保真或dense等价。这样的全局竞争改变了模型实际读取的条件，原生适配训练与免训练开关应分别验收：受限原件在免训练时保留视频分块却退回local/top-k，因为完整选择会引起画面振动。布局转换、粗筛/排序、索引workspace和适配均计费，较少FLOPs不保证更快，短序列训练也可能反退；重要关系漏选、时间一致性或净预算失配时，应放宽support，保留已验局部选择或dense attention，不由视频均值质量批准通用即插即用。
<!-- source-family:SF-2025-ARXIV-2506-23858 -->

粗粒度support选择还要防止block平均值掩盖少量重要key。质心可用低成本表示平均相关性，块内最大半径则提示它可能漏掉的局部偏差；完整L2半径能给单个key logit上界，但按分位数衰减半径后只剩风险分数，不能继承这个界或dense输出保证。救援分数逐block增加并不意味着原候选都会保留：若按全branch最大值设相对阈值，某block的提升也会抬高别block的入选门槛。

因此可以分别阈值化base relevance与rescue risk，再合并两mask和明确的保留窗口，让救援只增加选择、不会静默覆盖base集合。RBS的受限同backend/实际density对照支持这一选择，但小诊断集差区间包含零，未证明唯一组件因果或普遍质量保持；相同threshold也不承诺相同cardinality。半径统计、两路score/union与workspace都有成本，块大半径不等当前query真相关，prefill结果不授权decode收益。保留不足或selector成本、质量回归失配时，放宽预算并重新校准，或回dense/fixed support；KV驻留与实际kernel收益仍交缓存/runtime独立验收。 [必要机制与反证](https://arxiv.org/html/2609.20971v1)。<!-- source-family:SF-2026-ARXIV-2609-20971 -->

可训练 gate 还不一定等价于部署时的 support 删除。一种阈值分支从 post-RoPE query 预测 threshold，训练时把低分 logit 乘以 sigmoid，使其趋向零；softmax 中零 logit 仍贡献 exp(0)，并没有被删除。推理 hard pruning 则改变归一化 support。高分侧的指数近似以 gate≈1 为条件，仅 score 超过 threshold 不足；这一近似本身也不给最终输出误差保证。all-pruned 的 top-1 rescue 只是数值兜底，不能恢复全部被删语义。模型验收应分别检查训练算子、部署算子和最终行为，不能由保留率宣称 exactness。<!-- source-family:SF-2026-ARXIV-2609-20888 -->

Block skip 的理论界也须与实际统计量区分：full-covariance 的条件上界不等于用 diagonal variance surrogate 得到的 quantile estimator，后者仍会 false negative。GQA 下一个 KV block 是否搬运取决于共享它的 query-head union，不能按单 head 稀疏度直接兑现 HBM 节省。作者 H100/FP16 kernel 表中，约38% head-density 的质量点固定 block width 64，在不同 batch/length 下仅约0.72–1.12倍 dense；2.5倍来自 block width 128、10% head-density 的另一点。局部 soft/hard alignment亦不证明任意query质量。因此阈值预测、metadata/chunk reduction和训练成本都要计入，质量或实际收益不成立时回 dense/fixed support；真实缓存与kernel执行继续交第45/49章。[必要算子、统计与运行条件](https://arxiv.org/html/2609.20888v1)。

稀疏选择也可以与实际QK计算共用一份进行中的结果，而不另做一轮无法复用的预测：按有符号量化规则从高bit-plane起积累部分score，为未读贡献保上下界；明显低于当前竞争门槛的pair停止，survivor在原部分和上继续读下一plane，最后才在保留集合归一读取V。[BitStopper的受限硬件分支](https://arxiv.org/html/2512.06457v1)因此把“判定是否继续”和“完成同一score”相连，scoreboard、位序、界与margin共同定义可恢复的执行状态，不是按head语义或attention概率直接删旧KV。

单pair分差界并不控制全部被删mass、V范数和最终输出误差，margin变小仍可使PPL崩坏；INT12 Q/K/V、位序布局与异步partial回填也不自动迁移普通GPU kernel。原28nm/1GHz的RTL合成、cycle simulator及CACTI/Ramulator只支持该面积/功耗模型，不是实硅或完整LLM净加速；量化/布局制备、无效partial、scoreboard/pruner、访存和完整质量回归均费。界、数值或净预算不合时，放宽margin、读完剩余planes，保原dense或已验固定support，不由早停/局部倍率批准无损Attention与生产SLO。
<!-- source-family:SF-2025-ARXIV-2512-06457 -->

### 稀疏连接可以跨层补全可达性，但不能免费替代内容路由

单层固定稀疏图只让 token 读取少数邻居，易实现且成本稳定。以四个可双向交流的位置 `00、01、10、11` 为例，每层保留自己并读取一个邻居。第一层翻转低位，`00` 能收到 `01`，`10` 能收到 `11`。若以后每层仍翻低位，两组永不相通；第二层改翻高位，`00` 就能经 `10` 收到 `11` 的信息。对 `n=2^b` 个位置，[在 b 层内依次覆盖全部 b 个比特](https://arxiv.org/html/2609.18145v1#S3)就能构造 `O(log n)` 深度的全局可达路径。在这个构造中，[比特的遍历次序不限](https://arxiv.org/html/2609.18145v1#S4)，关键是每一位都能翻转；若有一位始终不变，该位不同的两组位置就始终无法通信。任意重排位置并不自动提供这种保证。换成因果图还得逐条检查路径方向。它把单层的全连接搜索换成跨层组合路径，适合连接预算严格、通信图可预编译的分支。

这种“最终可达”不等于每层能按内容选择任意 token，也不保证有限深度、训练优化或下游质量与 softmax Attention 等价。连接调度成为 architecture identity；窗口很小、深度不足或重要关系需要即时内容路由时，应保留局部/全局 Attention 或混合层。现有证据来自小型字符模型和受限窗口，只支持连接性与局部效果，不支持通用 Transformer 替换。<!-- source-family:SF-2026-ARXIV-2609-18145 -->

如果先验不足以规定所有层的连接，训练还可以先保留稠密阶段，用它观察各层的注意力分布，再为后段生成逐层的块级连接集合，交给能真正跳过未选块的算子。[SPION 的受限编码器对照](https://arxiv.org/html/2309.12578v1#S4.SS1)说明布局的选择和执行可以分开；它既不是事先硬编码同一个图，也不是线上按每个 query 重选连接。两次注意力矩阵的范数接近并不能证明它们的稀疏布局相同。验收要把稠密阶段、选块、索引访问及后段一起计费，并对照持出质量与总训练时间；布局失配或省下的计算不足以抵消这些费用时，保留稠密或已经验证的固定布局。<!-- source-family:SF-2023-ARXIV-2309-12578 -->

### 跨推理分支增加连接，必须重新说明可见性

多条独立采样能覆盖不同路径，却要等答案完成后才由选择器整合；若同一请求的推理分支需要在生成中交换中间表示，可以在原有序列 Attention 旁增设低维 cross-thread Q/K/V 路径，再以 gate 与原输出融合。thread identity、token position 与可见前缀共同定义连接域：共享请求内的分支才是候选，batch 或 tenant identity 不能因为 flatten 成一个矩阵就消失。原 causal backbone 保留，也不自动证明新增横向边没有读取未来位置，必须单独明确其时间 mask 与缓存生命周期。

这条分支增加联合训练、分支相关性、共享错误与同步/访存成本，更多 thread 不再等于独立样本。[LACE](https://arxiv.org/html/2604.15529v1)用低维支路、gate 及 thread-group 训练提供受限机制证据，但本文 flattened SDPA 公式未明示横向时间 mask，不能据其宣称已验证无泄漏实现；在单 RTX PRO6000 Blackwell、BF16、context 50 / generation 100 的短微基准中，虽增加不足 1.3% FLOPs，四 thread step latency 仍增加约 31～38%，TPS 反而下降，这不是服务并发或 p99 结论。横向信息没有提升独立质量/选择验收、mask 语义不清或同步成本不能摊销时，保留独立采样及完成后的 voting/selection 更透明。
<!-- source-family:SF-2026-ARXIV-2604-15529 -->

### 计算预算可以进入 Attention 路由，但必须有可执行的硬边界

固定 head 集合在预算稳定、所有输入使用同一服务档位时最容易训练和部署；约束改变发生在同一模型需要覆盖多个
compute budget 时。此时可以让预算条件进入 layer/head gate：训练阶段以连续门控和显式 cost penalty 学习“预算减少时
先关闭哪些计算”，部署阶段再把它编译成 hard top-k 子图。预算控制器只提出本次可用计算集合，已编译执行计划决定
哪些 head 真正运行；soft gate 的期望成本不能直接当作 wall-clock latency。

这条路径用一套参数覆盖多个预算点，却新增 gate collapse、预算外泛化、离散化误差和不同 shape 下 kernel 效率不一致。
验收必须逐预算报告质量、实际 FLOPs、延迟和激活 head 分布，并比较独立稠密模型；若 hard gate 没有在目标 runtime
兑现成本，或任务不能容忍按预算变化的能力，固定稠密 Attention 仍是更可预测的旧方案。现有证据仅支持作者模型、
预算范围与部署转换，不证明任意 head 都可无损裁剪。<!-- source-family:SF-2026-ARXIV-2605-05697 -->

### Query-space Steering 改变的是 QK 路由

固定两条合法边的 Key 和位置偏置，只给实际参与点积的 Query 加 `δq`。两边的分差就改变 `δq·(k₁−k₂)/√d_h`；若改动正交于 Key 之差，这两边的权重比就不变，即使它们各自的绝对权重还会受第三条边影响。反过来，若两个 Key 完全相同，仅改 Query 就不能让其中一个相对另一个胜出。这是局部改动的能力边界，不能由它推出最终生成方向。

固定 activation vector steering 直接移动表示，却不说明注意力从哪里读、向哪里写。一个更局部的 actuator 是在 query space 中修改相对 QK logits，使注意力从 focus tokens 转向 tail；只投影高风险 head 上的 focus-tail key-difference component，可以在受限设置中保留部分 steering efficacy，同时减轻 utility 损失。<!-- semantic-body-binding:SF-2026-ARXIV-2605-06342 -->

这种方法依赖白盒 Attention、focus threshold、风险 head 识别和独立的 utility calibration set，不能构成通用 safety 保证。head 或 token 角色随任务漂移、utility regression 超界时，应回退不 steering、减小强度、使用输入 Gate，或把约束移到权重级后训练。

### Pre-RoPE Pair Gate 可以局部改写视觉路由

统一给所有 heads 加 visual bias，控制简单却会扰动不需要视觉增强的文本关系。更局部的分支在 RoPE 之前读取 query/key pair，生成 gate 后只对选定 GQA heads 的 visual positions 加 pre-softmax bias；位置编码和原 logits 仍保留，gate 只拥有一次受限路由修正。

这种分权减少全局扰动，却新增 gate calibration、head selection 与跨 backbone 漂移风险。当前证据只有两个 backbone 与有限 benchmark；gate 不稳定、文本能力回归或冲突检测不可信时，应回退原始 logits，而不是继续放大视觉权重。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-18359:start -->
视觉路由修正应绑定 pre-RoPE pair gate 与明确 head 集合，避免把局部需要升级为全局 Attention 偏置。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-18359:end -->

也可在干预前比较完整、仅图、仅文和PAD/零图四个输入coalition的raw logits，以交互项的跨token方差决定是否在中层为最新query的visual keys加bias。[ConsciousGaze](https://arxiv.org/html/2512.05546v1#S3)把感测与消费分开，旧query行不随之改写，但coalition/基线和方差阈值只定义一个可测试信号，不证明视觉不可或缺、真实因果交互或consciousness。A100/四backbone的局部幻觉评价包含开发集调参、不同decode设置与重复/冲突数值，部分对照不胜，不将表中镜像行作独立重复。四路感测、视觉编码/缓存与干预均有成本，须固定baseline、门阈、层与解码人口，并列原始质量/反退；支持或费用失配时保未干预模型及受控视觉对照，不由公理、head KL或更少幻觉批准普遍必要性与净时延收益。
<!-- source-family:SF-2025-ARXIV-2512-05546 -->

### 视觉候选集合的选择与复用

前面的 steering 和 pair gate 修改既有边的读取偏好；下面两种分支则缩小参与 Attention 的视觉候选集合。候选选择能节省多少计算，以及保留什么状态用于恢复，需要分开说明。

#### Visual Token Selection 可以复用，但 Full KV 仍是恢复边界

文档解析若每层、每个 decode step 都重新让全部视觉 token 参与路由，最稳健却反复支付相同选择成本。一个受限执行分支先在 focal layer 用 full visual attention warm up，再按当前 query 跨后续层选择视觉 token，并在 decode 中复用该选择；完整 KV 仍被保留，以便选择失准时恢复。selector 只拥有 active visual set，不拥有删除原状态或改变文本路径的权力。

它降低后续 attention 工作量，却不降低 full KV 的峰值占用，prefill 也可能因 warm-up 与选择开销退化。版面改变、query 漂移或关键 token 被漏选时，应立即回退 full visual attention。作者结果只覆盖其文档解析模型、benchmark 与硬件条件，不能外推为通用多模态加速。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-17447:start -->
视觉 token 的复用选择是可撤销的路由缓存，不是对完整视觉 KV 的永久驱逐。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-17447:end -->

#### 视觉 Token 预算应分开处理帧间与帧内冗余

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23892:start -->
统一保留比例把所有 frame 和 frame 内 token 视为同质，在短视频中易于实现；长视频中，inter-frame diversity 与 intra-frame entropy 应由不同阶段估计，再提出 layer-aware token selection。Selector 只控制计算候选，几何一致性和任务精度仍拥有最终提交权。

两阶段剪枝能减少 Attention 成本，也会放大运动估计错误、丢失稀有事件，并让阈值随 layer 和视频域漂移。作者结果只覆盖披露模型与数据；几何证据不足、精度回归或场景快速变化时，应提高预算或回退 dense attention。arXiv:2605.23892v1
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23892:end -->

浅层attention排名还可能混入位置背景；可先以黑帧估计背景并只校正ranking，再按相邻frame-mean相似度分段，在保留causal三角的交互下选token，随后合并重复register并补足差异候选。[ShaRP](https://arxiv.org/html/2512.05385v1#S4)不改原token值，也未证明黑帧背景唯一来自位置编码；相似平均与少token不保证语义无损。两个7B VLM/32帧/A40的受限结果支持质量-预算交换，但有低于dense和baseline的切片，组合消融非全因子；retention也不等全系统FLOPs。额外黑帧、分段、去重和补足均费，prefill分解不能当完整生成或并发SLO。应固定ranking校准、mask、顺序与阈值并独立测质量和全费；预算/质量失配时保dense或保守选择，不由校准attention批准真实因果重要性和普遍净加速。
<!-- source-family:SF-2025-ARXIV-2512-05385 -->

生成视频前还没有真实运动可供测量，固定稀疏比例因此仍是便宜的起点；若不同 prompt 对长距离关系的需求差异明显，可以先以参考视频的运动强度代理离线标定多组稀疏配置，再由 prompt embedding 预测代理类别、选择配置。在线选择器继续在几何候选窗口内用少量 Q/K 探测提议动态 mask；这把“需要多少候选”和“本步保留哪些候选”分成两个控制层，预测的运动类别不是生成结果的物理事实。

[有限视频 Attention 对照](https://arxiv.org/html/2604.20470v1)支持这条条件化预算路径，但固定稀疏和动态 mask 单独使用仍有质量反退，动态探测还可能慢于原路径；预测器与可选 LoRA 的结果不能混成同一个免训练收益。参考生成、光流标签、离线配置搜索、router/adapter 训练及在线探测都需计费，soft mask 加 epsilon 也不自动形成严格删除支集。类别漂移、漏掉重要关系或净收益不成立时，应扩大预算、回到已验证固定 mask 或 dense Attention，并由 runtime 独立验实际 mask 执行与端到端费用，不从局部 feature/光流 proxy 宣称物理一致或生产 SLO。

稀疏support还需要自己的刷新状态，而不应与K/V或attention输出缓存混为一谈：逐head保存上次真正重建mask时的Q/K均值和mask，当前均值漂移小时只复用support，仍用本步Q/K/V重算数值；只有刷新才移动anchor。均值差可能因token间相消而很小，不能继承完整token漂移的稳定性界。另一个离线接口可分别测每个head、每个top-p门槛的实际稀疏度与dense输出误差，在平均稀疏约束下选一份head配置表；单head扰动的可加误差代理并不等于多head联合质量或在线latency上界。[受限视频对照](https://arxiv.org/pdf/2605.14513v1)中，过久复用旧mask会保留更多实际连接，复用率更高反而更慢；更接近dense轨迹也不保证各项感知指标更好。均值归约、mask驻留、dense校准/逐head测量、配置求解与全部采样都计费，不能由免训练或离线处理删掉总成本。漂移代理、配置支持域或质量—墙钟回归时，刷新mask、放宽support或回退原top-p/dense，而不把更少mask预测当作更少attention乘法。<!-- source-family:SF-2026-ARXIV-2605-14513 -->

## 改变匹配表示：从独立 Q/K/V 到条件化替代

保持 Q/K/V 的独立坐标最容易分清路由与传值。如果要合并表示、通过 latent slot 中转，或移除可学习寻址投影，就必须重新检查参数化和表达边界，不能只把变化记作缓存或 kernel 优化。

<!-- semantic-body-binding:SF-2025-ARXIV-2511-06161:start -->
投影矩阵本身还可以成为迁移产物，而不把某批source输入已算出的K/V当作外部记忆。先在source监督任务中适配一份模型，只取选定层的key/value权重，冻结装入target模型，再让target的query投影、其余层与读出适配自己的输入；一条[受限跨schema分支](https://arxiv.org/pdf/2511.06161v1#page=4)采用这份分工。复用的是参数化寻址/传值变换，不是source样本状态、事实检索或全部知识；矩阵shape相同也不保证target embedding与source坐标语义对齐，冻结两份权重更不使整个consumer函数不变。Source层/训练、输入encoder与尺度、目标可训集合和读出应共同绑定，全部source微调、文本/表格编码、target搜索训练与独立跨任务回归都付费。有限pair/随机split和不等监督预算不能把名次唯一归于移植，局部任务还可大幅退步；坐标、支持或净质量不合时，保原target初始化、直接受控适配或普通QKV，不由同维、冻结和小source模型批准通用迁移、无遗忘或净加速。<!-- source-family:SF-2025-ARXIV-2511-06161 -->
<!-- semantic-body-binding:SF-2025-ARXIV-2511-06161:end -->

对连续观测序列，还可先改变Attention交互的对象，而不只改变Q/K投影：卷积得到路径特征并加入时间，再对前半与完整两条lifted子路径计算截断signature（路径增量的有限阶有序迭代积分特征），让不同阶特征分别进入head，最后由MLP读出。[小规模受限比较](https://arxiv.org/html/2512.15088v1#S3)把交互轴从原始采样点换成路径特征；它不是更长序列的无损编码，也不是既有LLM可直接打开的推理开关。截断阶数增大会迅速扩大特征/参数，更多子路径也增加制备成本，局部精度并不单调提高；时间增强、lift/stride、截断阶与head映射须共同绑定。卷积、signature构造、新训练与完整任务回归均计费，模拟过程的参数估计不能证明语言建模优势。特征丢失、任务支持或净成本不合时，保原采样点Attention/常规序列模型，不由较少参数批准普遍表示充分性和端到端加速。
<!-- source-family:SF-2025-ARXIV-2512-15088 -->

匹配分数之外，同一来源提供的内容也可随读取方改变。设i为读取方、j为来源，普通单头为每个j共享key和value，只用当前query改变读取权重；一个[受限成对调制分支](https://arxiv.org/html/2509.12196v1#S5)另给有序对(i,j)一条可学习向量，对源key和value逐坐标调制，再计算匹配与聚合。它改变了寻址和实际被读内容，而非只让softmax更尖；门全设为1可回到原算子，不保证训练会找到该解或有限资源下质量更好。门可从随机或有限窗口相关统计起步，统计不是因果关系真值，固定channel/pair身份也不自动迁移到任意token和长度。成对状态、门生成、重训与校准均付费；只关闭部分调制而保留普通读取，与按图删去attention边是两种不同稀疏。局部较短历史下的预测优势不能替实际端到端吞吐或内存验收；关系身份、容量或质量/预算不合时，保留共享K/V与成熟softmax、较窄调制集合或已验混合层，不把算子包含和普适逼近的存在性当训练成功、因果发现或旧checkpoint的无损执行优化。

<!-- source-family:SF-2025-ARXIV-2509-12196 -->

独立投影也可以保留，再在评分前让同一 token 的 Q 与 K 通过共享非线性函数更新：K 参与 Q 的更新，Q 参与 K 的更新，之后仍以普通 query–key 点积读取 Value。耦合发生在匹配表示，而不是把历史 token 的状态混进当前 token；它需要训练新的评分接口，不能当作既有 checkpoint 的无损推理开关，也不由更新形式的名字批准 Hamiltonian 守恒或通用数值稳定。<!-- source-family:SF-2026-ARXIV-2604-01683 -->

[Coupled QK v1 的受限对照](https://arxiv.org/html/2604.01683v1)中，一步共享耦合已经取得局部收益，两种更新次序及更多步数没有提供同样明确的额外解释；matched-capacity 非耦合分支是必要对照，却仍不足以排除全部优化混杂。同墙钟训练更久的普通 Attention 可达到相近 perplexity，所以少训练 tokens 不等净训练省时；较大规模出现更优的其他分支，混合 web 文本与较难关联召回也有反退。额外映射、更新、activation 和 batch/accumulation 配方均计价，具体语料机制仍是待验证解释；数据或预算不适配、质量下降时，独立 Q/K、已验证的其他 Attention 分支和较长普通训练继续合理。

匹配也可以读取旧位置之后、已经到达的前缀。预测第 `t+1` 个 token 时，对每个旧位置 `s`，[CASTLE 的受限分支](https://arxiv.org/html/2509.07301v1#S2.SS2)持续累积 `s < j ≤ t` 的更新投影形成 `U_s`。当前 `q_t^C` 分别与原有 `K^C` 和 `U` 匹配，输出以 `softmax(S^C − SiLU(S^U))` 读取原有 `V^C`。这条附加路径改变下一次寻址，已产生的输出按原提交保留，输入只到当前位置 `t`。Decode 除 `K^C,V^C` 外还要保存逐位置的 `U,Q^U`，后者在新 token 到达时参与更新，容量和每步访问量随历史增长。并行训练可利用三角结构避免逐步物化所有旧键状态，但相同渐近阶并不消除实际缓存和 kernel 代价。论文近匹配 key 数的预训练对照只支持所测语料和规模。在原模型、缓存预算或可用算子受限时，标准 Q/K/V 和只追加的缓存仍是直接路径。

独立 Q/K/V 也可保留，但在投影前先改变它们共同读取的 token feature：归一化后增加 residual MLP，再由该 feature 生成 Q/K/V，同时将它经 learned linear map 加到 attention 输出旁路。新增旁路承载的是这份变换后的 feature，原 hidden-state residual 本来就已绕过 attention；因此不能说旧层的全部信息必须经过位置过滤。“position-agnostic”仅指本分支没有新增 positional encoding，并不消除前层已混入的位置。<!-- source-family:SF-2026-ARXIV-2604-10791 -->

这一替代接口需要训练新 MLP 与每层 d² 旁路映射；K/V tensor 宽度不变，不代表旧 cache 数值可复用、checkpoint 无损转换或零计算。[精确 v1 的冻结 Pythia 160M/410M 探针](https://arxiv.org/html/2604.10791v1)只覆盖 500-step 训练与 500-sample 评价，参数未完全匹配，部分 ARC-E/HellaSwag 和 LoRA 对照不支持全面优越，较深层权重范数也不证明语义路由因果。额外参数、activation、逐 token 运算及适配训练计费，近零初始化不等精确原模型；质量或完整预算未通过时，保留原 Q/K/V、耦合 QK 或已验证适配路径，不从该探针签发大模型、多模态或端到端加速保证。<!-- source-family:SF-2026-ARXIV-2604-10791 -->

### 已算出的分数也可以经训练改写

已经算出的匹配分数也可以进入一条受训的重构旁路，而不只调缩放因子或改变Q/K投影：将有限的scaled-dot-product scores编码，选取离散codebook中的近邻，再解码为同类score，与原score残差相加后才作归一化读取。[受限图像与小型文本模型对照](https://arxiv.org/html/2509.16058v1)同时用任务、重构与量化/commitment监督训练这条路径，task标识还可进入输入或decoder；code只是模型学习的匹配原型，不是人类注意、语义真值或自动识别的新任务。原QK和dense读取已经付费，码更少不等token支集变稀、KV变小或runtime省算；若重构恰好等于原score，相加得到两倍score，softmax温度也已改变，不能当作原算子的identity或唯一量化收益。额外encoder、近邻搜索/codebook更新、decoder、辅助反传与选参均计费，近参数量但不同宽度、初始化和训练配置的对照不能隔离全部因果；有限任务/路径仍有反退。可见边、padding/causal mask与变长shape必须另行核验，未闭的EMA/梯度和返回接口不据此补为任意既有checkpoint的执行配方。重构、原任务或完整预算回归时，保留普通scaled-dot-product与已验归一化，不由代码使用频率、较早达标epoch或认知名称签发无损、攻击安全或净加速。
<!-- source-family:SF-2025-ARXIV-2509-16058 -->

改写分数也可以让一条匹配边读取邻边，而不重新投影 Q/K。[Multi-Token Attention 的受限分支](https://arxiv.org/html/2504.00927v1#S3.SS1)在 QK 分数矩阵的 query/key 位置轴上做卷积，也可在小组 heads 内混合；因果版本沿 query 轴只取当前行和过去行。对归一化前的式 (5)，先把不合法的源分数置零，再卷积，最后把不合法的目标边置为负无穷后做 softmax；只在末尾遮罩，无法清掉已经混入合法边的未来分数。式 (4) 按输出 query 的时刻判断可用的源 key；它与式 (5) 先按源行做遮罩的实现并不等同。式 (6) 则先做有遮罩的 softmax，再混合权重、将非法目标边置零；未再归一化，不能把结果当作原行分布。额外的邻行分数、保存历史 query 或重算及 kernel 都计费；所测小模型的困惑度改善伴随显存增加和训练吞吐下降，不能据此承诺推理加速。当状态或执行预算不合时，保留普通因果 Attention。<!-- source-family:SF-2025-ARXIV-2504-00927 -->

<!-- daily-20260621:model-self-attention:start -->
### Routing representation 与 cache representation 的条件合并

设两条历史记录的 Value 恰好相同，但 Key 不同。只保存 Value 还能做原来的匹配吗？即便查询不在乎这两条记录各自分到了多少，它们合计的权重仍会挤占第三条记录。若两个原始输入的差被 Value 投影抹去，原 Key 投影却能读到它，并且某个 Query 对这个差敏感，那么仅凭那一份 Value 就无法恢复原分数。

反过来，忽略位置变换且保持缩放相同，令 `Ω=W_Q W_Kᵀ`，新 Query 投影为 `U`。原始点积为 `x_i Ω x_jᵀ`，让 Query 直接匹配 Value 则为 `x_i U W_Vᵀ x_jᵀ`。要对所有输入保住原双线性分数，只需解 `U W_Vᵀ=Ω`。若 `W_V` 方形可逆，取 `U=Ω(W_Vᵀ)⁻¹` 即可；若很窄，`Ω` 的每一行都必须能由 `W_Vᵀ` 的行组合而成。这里要求分数本身相同，比某一条样本读回相同向量更强。

标准Attention分别保存Key与Value，因为前者用于寻址、后者用于传值。独立坐标是可用自由度，不是每个受训架构都必须保留三份投影：也可令V同时参加匹配与加权读取，用`softmax(QVᵀ)V`形成另一条分支；QVV(3)保持投影矩阵数，推理时预乘可合并的纯线性query因子，只保存Value representation。[受限keyless对照](https://arxiv.org/html/2606.21848v1#S2)改变了routing与内容的耦合，并不使任意已有QKV checkpoint自动等价。无位置变换且Value投影方形满秩时，单head可吸收原QK双线性映射；多head还要求原score矩阵的子空间可由V承载，RoPE等位置对象另验。<!-- source-family:SF-2026-ARXIV-2606-21848 -->

按K/V同shape、同精度的张量账本，去掉K可将这部分cache减半；这不是端到端显存减少50%，也不说明完整服务无损。小语料从头训练结果不证明大规模预训或所有任务都保持质量，较少过拟合也不识别共享梯度的唯一因果。参数化、训练目标和runtime identity已经改变，重训/选参、query合成、位置处理、kernel支持与分布外回归均需付费。秩/子空间、位置或质量和执行路径不合时，保留独立Q/K/V与标准cache；FlashAttention仍只优化既定算子的IO，不因缓存对象减少而接管模型语义。

<!-- daily-20260621:model-self-attention:end -->

### Latent Routing 是 Attention 的替代分支，不是免费等价

显式逐对匹配能表达细粒度关系，但若物化整张表，`N` 个位置会留下 $O(N^2)$ 个数。若想连逐对打分也省去，可以让每个 Query 和 Key 先各自对 $K$ 个共享成分分配归属权重（responsibility），再用两份权重的内积表示亲和度。对每一个 Query 或 Key，这些权重都非负，且在它自己的 $K$ 个成分上加起来等于 1。把乘法换一个顺序，就能看清这些成分为什么既是软路由，又能当记忆槽。

在[这条混合模型分支](https://arxiv.org/html/2606.18283v1#S3.SS3)中，若第 `j` 个 Key 给槽 `k` 的权重是 `b_jk`，就往槽里分别累加 `b_jk·v_j` 和 `b_jk`。当前 Query 按自己的权重 `a_ik` 取各槽两份累加量的加权和，以前者为分子、后者加稳定项为分母。展开分子，第 `j` 个 Value 的系数正是 `sum_k a_ik·b_jk`。无需先写出 `N×N` 系数矩阵；两张归属表各有 $O(NK)$ 项，固定投影宽度后，按槽累加与读回的计算量也是 $O(NK)$。槽数固定时才随序列长度线性增长。

代价也能从展开式读出：在同一可见集合中，若两个 Key 的归属完全相同，任何 Query 都会给它们相同的权重。双向全可见的非负亲和矩阵秩至多为槽数，长程细节可能合并。[因果版](https://arxiv.org/html/2606.18283v1#S3.SS5)则让第 `i` 行的两份累加量都只包含 `j≤i` 的项；不能把全序列摘要交给每一行，也不能照搬整张矩阵的低秩结论。只设一个槽时，每行仍可读到不同的前缀平均（忽略稳定项），得到的下三角矩阵对角非零，反而满秩。模型定义归属与槽的语义，运行时负责物化和保存相应状态；发布还须检查槽数、训练稳定性、质量和目标硬件。[WikiText-103 固定训练预算下的表 3](https://arxiv.org/html/2606.18283v1#S5.SS3)中，受测因果实现的验证困惑度高于、训练吞吐低于使用优化 SDPA 的多头注意力和 Mamba。这不是生成延迟的比较；表达或执行不合时可保留 softmax Attention 或混合层。

<!-- semantic-body-binding:SF-2026-ARXIV-2606.18283 -->

槽内汇聚与槽间交换也可以分责：先让每个key在learned anchors间竞争，再按每槽收到的总权重归一，分别聚合K/V；只在聚合V上做小规模self-attention，而让query继续用原聚合K寻址。[受限视觉分支](https://arxiv.org/html/2605.14913v1)因而不等于迭代EM或无损softmax近似，归一化也不认证小对象或语义身份。固定槽数才有随token数线性增长的交互成本，投影、槽间计算、局部卷积与重训仍计费；部分配置FLOPs更高，相似纹理仍会跨对象误路由。槽瓶颈或质量/总费不合时，保留更多槽、普通Q/K/V或已验混合层，不从视觉FLOPs与attention图外推语言causal cache或端到端加速。<!-- source-family:SF-2026-ARXIV-2605-14913 -->

中介槽也可以先承载差分读出的全局状态，而不只作非负mixture。对有明确二维grid的视觉query，先池化成固定小网格，再加入两份不同的可学习embedding，让两路分别读全量K/V；将结果差分并归一，得到一份小规模全局状态。原patch query随后对两组中介分别匹配、差分读回这份状态，保持完整输出位置。[受限视觉差分分支](https://arxiv.org/html/2511.00833v1#S3)因此同时改变汇聚与读出，而非原softmax的精确执行优化；正负stream并非有用与噪声的真实标签，signed系数也不继承概率/凸组合解释。Pooling仍可能合并小对象或边缘，归一与二次读取不能恢复已丢细节；网格、特殊token、中介数/embedding、差分与归一规则须共同成为模型身份。

只有中介数n固定且远小于原token数N时，主要交互才按Nn增长；双路两阶段仍有七个主要Nnd乘项，并保留投影、softmax、pooling与normalization，不能把Big-O比写成实测倍率。原局部分类/生成质量改善伴部分配置FLOPs增加，from-scratch训练也不证明可无损替换已有checkpoint；全图汇聚更没有自动获得causal语言缓存。中介制备、双路状态、全部训练/搜索与目标后端和细节回归均计费；瓶颈容量、差分数值或净质量预算不合时，增大中介支持，或保原Q/K/V、非负latent/已验混合层，不由全局可见、相消或渐近线性批准通用去噪、零额外成本和部署加速。

<!-- source-family:SF-2025-ARXIV-2511-00833 -->

同一历史被许多候选反复寻址时，还可把部分条件计算移到共享原型，而不为每个候选完整重跑attention。先将候选表示编码为多级残差量化ID；每次请求让各码本条目作为query读取本请求的历史，形成一份条件化条目表，候选再按原ID取回并融合这些条目，供自己的匹配读出使用。[受限target-attention近似](https://arxiv.org/html/2509.16931v1#S2)改变的是“共享条目先读历史、候选后消费”的分工，不是静态码本直接等于当前候选的attention，也不保证量化前后的路由或输出相同。离线ID可跨请求保留，条件化条目却依赖本次历史、encoder和码本版本，不能把旧请求的表当通用KV缓存。Teacher交互表示只提供训练目标，不是用户偏好真值；码本使用更均匀亦不认证匹配质量，量化、蒸馏和最终读出须分别回归。

例如两级码本各有 64 项，若每项都读一次历史，就有 128 次查询。面对 1,000 个候选，这比逐个查询少；面对 20 个候选，反而更多。这里数的是查询向量，不是 GPU 调用次数。共享读取的查询数可不随候选数增加，但历史编码、条目attention、每候选lookup/fusion和评分都仍付费，连同码本/ID制备、刷新和训练一起结算；局部业务指标也不识别交易因果或真实延迟。近似、历史/码本身份或质量预算不合时，保留原逐候选attention、独立双塔或已验混合读取，不由离散ID签发无损和免费推理。

<!-- source-family:SF-2025-ARXIV-2509-16931 -->

如果后来只需读取有限摘要，可先固定一小组可学习的 bottleneck queries，再把同一历史的追加变成增量更新。[CMAB](https://arxiv.org/html/2306.12599v1#S3.SS1)对每个固定 query 保存归一化后的旧读出和旧分母的对数。若旧、新分母分别为 `C`、`C'`，就将旧读出乘 `C/C'`，再按 `exp(s_i)/C'` 合入新增 Value（`s_i` 是该 query 对新增项的分数，实际在对数尺度求比例）。只有输入仅追加、query 与投影不变、旧 K/V 不随新项重新编码，才等价于对同一固定 query 读全量历史。初始仍须扫描全部数据；槽数、宽度和读出形状固定时，更新成本随新增项数增长。更新后的槽先做槽间 self-attention，再供下一次 cross-attention 读取，下游看到的不是原始 K/V。原文只在图像补全和时序点过程任务验证取舍，不支持替换因果 LM 的任意逐 token 寻址。需要回看具体记录或换 query 重读时，仍须保留明细、检索接口或普通 Q/K/V。<!-- source-family:SF-2023-ARXIV-2306-12599 -->

### 固定共享汇总与动态参数的容量边界

不保留 token-to-token affinity，还可以让每个 token 先通过 learned polynomial features，再沿允许历史汇总成一个固定宽度的共享向量；当前 token 的 sigmoid gate 按元素读取这个向量，最后投影回模型维度。全局版本沿序列求和，因果版本只累积前缀；这与通过 responsibility 分配 latent slots 不同，也不是对既有 softmax 的 exact kernel 优化。固定 polynomial degree 与内部宽度时，计算可随长度线性增长，decode 只更新该状态；任意可见性矩阵若仍被显式物化，就没有自动取得同样的线性执行路径。<!-- source-family:SF-2026-ARXIV-2604-06129 -->

[多项式共享状态的受限对照](https://arxiv.org/html/2604.06129v1#S3)支持这一训练分支，不证明固定小 degree、有限宽度能够保留任意长历史的精确信息。固定长度、compact domain 与 learned position 下的 universal approximation 是存在性，不是实际优化成功；125M 语言模型纯替换的 validation loss 较差，固定128-token local Attention 的 hybrid 更接近原模型。Polynomial expansion、共享状态、训练及专用实现均付费，固定总 token 量且改变 batch/长度的 forward timing 不是生产逐token decode SLO。细粒度寻址、容量或真实质量/成本不满足时，保留 Q/K/V、latent-slot 或已验 local/global hybrid，而不从渐近成本签发无损替换。<!-- source-family:SF-2026-ARXIV-2604-06129 -->

固定共享汇总还可以把门放在每个token的写入，而不是当前query的读出。以K/V同宽为`d_h`的一个head为例，令`k_i`、`v_i`为token i的列向量，`a_i`、`b_i`为由它预测的同宽门，汇总矩阵为`S=sum_i[(a_i⊙k_i)(b_i⊙v_i)^T]`，其中`⊙`逐元素相乘；这等于用`a_i b_i^T`重加权该token的外积，再用修改后的K/V矩阵乘法完成汇总。[受限视觉写入分支](https://arxiv.org/html/2509.12817v1)选择的是可分离门，不是对任意完整门矩阵的无损分解。全图版本让所有query读同一份S，并非历史遗忘、为每个query重建状态或已经验证的causal语言模型。非线性重加权可以改变实际谱，却仍受`S[d_h,d_h]`和`rank(S)<=min(T,d_h)`限制，T为参与汇总的token数；退化输入也不保证满秩，更不让秩替任务质量作证。避免物化每token的完整矩阵门仍需门激活/投影、训练与实际kernel费用，局部质量与吞吐也未普遍同时改善，不能把完整block的收益全归写门。细粒度寻址、质量或总预算不合时，保留普通共享汇总、窗口/softmax及已验hybrid，另验写入、读出和最终任务，不由更多gate签发无损容量或免费加速。
<!-- source-family:SF-2025-ARXIV-2509-12817 -->

固定宽度的全局接口还可用于生成参数，而非直接保存被读取的 Value：先由 pooling 或相关统计形成 descriptor，再预测少量动态线性/卷积权重，让各 token 消费同一组条件参数。把 attention 写成动态 MLP 时，其隐藏宽仍是序列长度；改为固定 descriptor 才减少长度增长，也同时限制可传递的关系，不是既有 softmax 的无损重排。[WeightFormer 的视觉对照](https://arxiv.org/html/2605.01711v1)只在稀疏插入动态块时取得有限质量/成本平衡，更多动态块可 underfit，224 分辨率吞吐也非总优；不能外推 causal LM 寻址或通用加速。descriptor、权重生成、训练与目标后端都付费；需精确逐 query 寻址、动态训练不稳或净费退步时，保留 Q/K/V、latent 或已验混合层。<!-- source-family:SF-2026-ARXIV-2605-01711 -->

保留Q/K也可让同一层先沿token关系传播多步，而不只一次聚合Value：将非负匹配行归一成低秩transition，计算含identity项的有限矩阵幂加权和，再与真正只读小空间邻域的content匹配混合。[LiSA的受限视觉分支](https://arxiv.org/html/2611.04216v1#S3)把中介token的多跳路径整理成小宽度矩阵乘法，不物化全pair；这改变的是模型聚合算子，不是对softmax逐元素指数的精确展开，也不自动得到causal语言缓存。截断深度、feature宽度与邻域固定、候选确实稀疏执行时，才保随token数线性增长的路径，额外幂乘、局部读取和权重gate仍在。

随机游走解释还要求非负、合法行归一与continuation小于一；分母epsilon、零feature行和数值误差不能靠名称略过。固定几何步权的未归一尾界不等实际重归一后有限算子或完整输出误差，换成按token学习步权也不能继承原几何尾界；更多hop未必更好，一般transition亦不自动收敛到同一stationary分布。原从头视觉训练的局部控制支持高阶/局部分工，却仍有指标反退，短输入明显慢于softmax、长输入也慢于普通linearbaseline。全部训练、汇总/幂乘、local/gate和目标后端回归均计费；归一、细节保留或净预算失配时，保一次线性聚合、较浅传播、普通softmax与已验混合，不由概率解释或渐近线性批准无损替换、语言能力或服务加速。<!-- source-family:SF-2026-ARXIV-2611-04216 -->

### Projection-free Kernel Attention 是另一种归纳偏置

Q/K 投影让模型学习“用什么坐标寻址”，表达力强但也引入参数和尺度耦合。一个替代分支直接在 hidden state 间计算 Gaussian kernel，再行归一化为 row-stochastic diffusion；bandwidth 控制局部性，Value 或原状态承载被传播的信息。它不是对标准 Attention 的执行优化，而是移除可学习寻址投影、改用距离核的不同模型族。

这样获得更明确的平滑与局部性先验，却限制了可自由学习的有向匹配，并对距离尺度和高维集中敏感。同一组 hidden states 上的对称 Gaussian affinity 经行归一后，因各行分母不同，得到的路由矩阵仍可非对称；受限的是底层对称距离匹配，不能把它等同于独立 Q/K 所允许的非对称双线性打分。结构先验合适、数据较少或需要稳定扩散时可作为分支；复杂语义寻址仍应保留 Q/K/V Attention。现有 exact-v1 只支持作者架构与实验，不证明核扩散普遍优于 learned projection。<!-- semantic-body-binding:SF-2026-ARXIV-2605-02144 -->

同一Attention接口还可以消费一组无序样本与独立query，学习密度或score，而不只传播原hidden state。[一条受限构造](https://arxiv.org/html/2511.05924v1#S3)在单位范数与特定Q/K、Value选择下，把Gaussian核变成按样本归一的权重；这保留相对邻近关系，却不自动保KDE的未归一mass、密度尺度或score。换坐标时，标量密度需带Jacobian，score需按相应逆转置变换；先whiten再交给普通可训线性/非线性core，不足以保证剩余旋转下等变。样本置换不变也不是任意affine等变，两个独立输出头更不保证score恰为该密度的log梯度。应分别验输出合法性、坐标变换和真实估计误差，不能把特定核可表达性当成所有训练权重的保证；矩阵平方根、退化协方差与逆变换未闭时，不照录为通用可执行recipe。离线跨分布训练、全部样本编码/交互、归一化与独立估计回归均付费，有限低维拟合和某个输入规模下的时延不证明高维统计最优、线性复杂度或语言模型收益。支持、数值或质量预算失配时，保普通KDE/已验score估计器与原Attention，不由distribution-agnostic名称批准全分布泛化或免费密度估计。

<!-- source-family:SF-2025-ARXIV-2511-05924 -->

### 固定频域混合替代内容寻址

全局交互也不一定先形成按内容选择的pair权重。一条更强结构先验的分支把完整历史窗口缩放成单位复phase，在两组可学习对角phase旋转之间施归一Fourier混合；每个输出都依赖窗口各坐标，却没有当前query对各key的自适应寻址。这是需要训练与任务验收的不同模型算子，不是对已有softmax的无损kernel优化。酉混合保持全局能量，不保证每个坐标仍单位模；当前窗口缩放、零幅输入、读出位置和terminal/层间非线性都应成为模型接口，不由有界角度推定信息或梯度处处保持。<!-- source-family:SF-2026-ARXIV-2603-17433 -->

[固定phase/Fourier分支的受限证据](https://arxiv.org/html/2603.17433v2)只覆盖短合成历史预测下一标量，不是所有位置causal语言建模或增量KV路径。更少phase参数和mixer渐近复杂度不认证端到端更快，线性AR、MLP或attention在关键对照中仍有更低误差；旧梯度被scalar extraction切断的深度结论不能沿用，当前terminal与层间fold说明未统一也不采用稳定/无限context保证。FFT、复数状态、窗口归一化、训练/搜索与读出均计费，phase参数仍随窗口增长。强周期先验不适配、关键内容寻址或真实预算/质量退步时，保留原Q/K/V、固定局部或已验hybrid路径，不让固定全局混合自行取得证据充分性。<!-- source-family:SF-2026-ARXIV-2603-17433 -->

若仍选择频域全局混合，还可以限制不同频率怎样共享channel方向：对每个空间轴分别做FFT，让该轴各频率都用同一可学习正交基，只保留各自的正gain，再逆变换回空间表示。[这一受限参数化](https://arxiv.org/html/2605.14727v1)介于逐channel独立滤波与每频率任意channel矩阵之间；两轴不必共享同一个基，它也没有恢复按当前内容寻址的Q/K权重。对称正谱只属于这份spectralcore，加入局部非线性和融合后不能把全block称为正定或真实物理逆算子。所测重建中，破坏采样频率关系会明显削弱收益，不能把共享坐标自动推广成语言、视频或所有token网格的更好先验；FFT、基变换、gain插值及训练仍付费，整体FLOPs也未普遍更低。频率几何不适配、局部细节或净预算退步时，保留独立频率响应、原Q/K/V或已验hybrid，而不由更少参数签发等价表达和端到端加速。<!-- source-family:SF-2026-ARXIV-2605-14727 -->

频域混合还可以保留传播过程的两份状态，而不只对输入作一次谱变换：在序列坐标上维护位移与速度，用可学习的正传播系数和阻尼推进二阶更新，再以FFT计算周期Laplacian。[这一wave-mixing提案](https://arxiv.org/pdf/2510.04304v1)将全局交换写成多个数值步，仍没有按query寻址各key；输入怎样成为初态、边界、步长与读出一起决定真实算子。正系数不保证离散稳定，有阻尼也不继承严格保能，每步的`O(n log n)`还要乘solver步数/通道及前反向、FFT与状态驻留费。周期全局传播并非天然causal，缺少mask/边界协议时不能由语言perplexity认证decoder无未来信息；固定初态可达性、L2近似与sup范数函数类也不能混为已证通用逼近。有限语言表的较低局部时间/显存不替同训练预算、质量与因果性验收，初始化、求解、选参和完整任务回归都需计费。步长、边界或内容寻址需求失配时，保原Q/K/V、局部混合或已验hybrid，不由物理方程名称批准无漂移、普遍表达力和净速。

<!-- source-family:SF-2025-ARXIV-2510-04304 -->

固定结构混合也可保留空间上的多尺度频带，而不先把全部位置变成一组内容寻址权重：对token网格逐层分解低频，每层将各频带拼接、投影并上采样回共同布局，再融合为残差输出。[受限Haar混合分支](https://arxiv.org/html/2506.23202v1)另在训练期从低频量化后的辅助输入挑选特征，用有标签表与未知样本队列施加对比压力；部署仍消费原主路，不是每次推理都增强输入。固定频带、norm排序和rank对应不等真实语义/高频证据，量化也不保证逐系数变小；它改变归纳偏置，不保持原softmax或提供任意causal历史接口。多层分解、MLP、上采样、辅助训练与回归均付费，局部视觉时延不批准语言模型或全链加速。频带/标签支持不适配、细节或费用反退时，保留原Q/K/V、局部混合或已验hybrid，不由更高频能量签发鲁棒性与真实任务正确。
<!-- source-family:SF-2025-ARXIV-2506-23202 -->

### 局部距离与近赢家支集

距离核也可以保留可学习 Q/K，而不移除寻址投影：先声明 spatial 或 causal 邻域，再在其中按 query–key 距离的 RBF affinity 选 top-k，仅在保留支集内归一化后读取 Value。Bandwidth、邻域与 k 分别控制软相似度、允许的边及实际混合人口；它们改变模型的局部交互先验，不是把一个已训练 dense softmax 无损变快，也不由局部聚类倾向推出所有 Transformer 必然 collapse 或多簇收敛。<!-- source-family:SF-2026-ARXIV-2602-11534 -->

这类局部路由只有在真正只构造 W 个候选、完成选择并由稀疏 kernel 消费时，才具有所声明的 O(NWd) 计算路径；先算全 pair 距离再 mask 并未取得该执行收益，W 与选择开销也不能省略。[Krause 的 LLM 对照](https://arxiv.org/html/2602.11534v1)保留全局 attention、另加 local shortcut，语言质量有持平及 Macro-F1 反退，因此图像替换/单 H100 生成结果不认证 LLM 加速或全任务稳定性。邻域过窄、选择或增设旁路费用不合算、质量回归时，保留全局 Q/K/V、固定窗口或已验 selector，不以 Attention sink 曲线代替任务和端到端执行验收。<!-- source-family:SF-2026-ARXIV-2602-11534 -->

局部混合也可以按“离当前最优匹配还有多远”定义，而不按固定距离半径或只保一个winner：在有限token、固定正定对称匹配矩阵的抽象中，取与最大innerproduct相差不超过阈值乘query范数的全部位置，对其状态均匀平均，再与自身作正权残差混合。[受限动力学分析](https://arxiv.org/html/2509.15958v1)中的支集因query方向而异，不是对称欧氏邻域；零query还会纳入所有位置，不能把它当任意causal模型的完整mask配方。沿明确行归一的凸平均版本，状态凸包可逐步嵌套并有极限，但凸包稳定不代表每个token都收敛，更不等于softmax的精确替换。固定宽度与随迭代趋零的宽度是不同算子族，不能从hardmax候选终点或有限toy轨迹互借全部渐近保证；消失阈值一般收敛的印刷证明还有局部步骤反例，本处不采用该保证。完整匹配/max搜索、支集筛选、平均和全部重复更新仍付费，稀支集不免除已经发生的全pair计算；该纯attention/常数缩放模型也没有核验多head、MLP、真实归一化或训练后语言质量。阈值、合法可见边、数值或实际任务支持不合时，保留原softmax、固定窗口或已验局部读取，不由聚类形状与几何极限批准无损、训练收敛或净加速。
<!-- source-family:SF-2025-ARXIV-2509-15958 -->

### 脉冲与物理介质改变读取约束

改变归一化算子还可以与 spike 表示共同设计，而不只从 softmax 中删去低分边。一条语言模型分支先把 Q/K/V 变成 spiking states，再以 hard winner 的 one-hot 读取替代 softmax 加权平均；因果版本必须在 winner 选择之前排除未来 token，双向版本没有这份允许域。它不保持原 softmax 输出，唯一 winner 的低温解释也不能补出 tie、axis 或全零行的 runtime 定义；神经时间中的 spike 累积与序列 token 位置是两条不同轴。<!-- source-family:SF-2026-ARXIV-2604-11321 -->

这个算子需要新的训练分支，hard forward 在训练时仍借用 softmax surrogate derivative，不代表整个训练消除了浮点计算。NI-LIF 的整数训练再展开为多个 spike 时间步，节省乘法的机会仍支付比较、脉冲状态、时间步和训练成本。[受限 WTA/CWSSA 对照](https://arxiv.org/html/2604.11321v1)中，hard WTA 可略逊 softmax、BERT 在GLUE更高，更多时间步改善质量也继续付费；能耗来自工艺系数与运算/firing计数的算术估算，不是 GPU、实芯片或端到端服务能耗。质量、causal support 或目标实现费用未通过时，保留 softmax、既有稀疏分支与已验证硬件路径，不把少算术量升级为无损 cache 转换或普遍部署优势。<!-- source-family:SF-2026-ARXIV-2604-11321 -->

脉冲表示也可以改变匹配核，而不只把最终读出改为hard winner。[S2TDPT的受限分类分支](https://arxiv.org/html/2511.14691v1#S2.SS3)先对每个query/key的二元features求spike count，映成count越大越早的人工latency，再按两者时差生成有正负支的指数STDP增量，加offset后读取binary Value，经scale/spiking层与残差继续消费。它提出的是count核：例如(1,0)与(1,0)、(1,0)与(0,1)有相同count/latency却内积分别1与0，因此不等价保留原feature对应，人工时差也不是真实事件因果。逐项正有界不等row-normalized概率；全V为1时总量仍随来源数增长，offset又给所有V公共求和。offset大于核全幅且两者之和小于1可作保守充分范围，不是有限离散时差的唯一必要条件；实际参数、scale/阈值与序列长度仍须独立验收。

数学核、训练执行与物理突触是三层证据。原attention式以Δw加offset构造权重，没有旧w累计项，不能由plasticity名称补出持久突触的初始化、刷新/reset或跨请求隔离；GPU量化反传也不等neuromorphic-native训练。将逻辑成对关系映到synapse仍需容量、编程与外围读出，不能把传统必须显式存整张N²矩阵当所有fused/tiled数字实现的事实。原CIFAR四simulationstep有更强ANN/spiking质量基线，0.49mJ是45nm系数/运算量估算，且印式SSA项与文字的能量系数绑定未闭，不私补公式或授实测净省能；GradCAM相关也不认证因果解释。完整编码/QKV、spike膜状态、count-latency/指数-offset和AV、全部训练/时间汇聚与真实memory-能耗-质量回归均付费，物理方案另计写入/校准/reset。内容对应、长度范围、质量或目标执行路径不合时，保原数字softmax、已验spiking或更完整feature核与保守精度，不由addition-only或生物类比批准无损、零额外存量和真实器件部署。<!-- source-family:SF-2025-ARXIV-2511-14691 -->

物理介质若擅长等衡而不擅长指数运算，还可以改变Attention算子本身：把训练所得query anchors固定在球面，由输入相关的正couplings驱动free oscillators，再将它们与anchors的shifted cosine归一成读取权重。训练可直接使用非零加权anchor sum的单位方向，部署蓝图则让理想动力学趋近它；这是另一种受约束的归纳偏置，不是softmax的精确加速。数字匹配、coupling制备与读出归一仍存在，不能把局部无指数改称全链无数字计算。

[有限固定anchor对照](https://arxiv.org/html/2606.12059v1)保留非零驱动力、非反极初值与有限等衡窗口：正coupling也可相消，接近退化位置会变慢。软件验证的语言任务仍逊softmax，高维物理实现、实机能耗和时延尚未成立；小模型与少量seed的取舍不构成通用缩放律。前后端、全部训练、等衡/读出和独立质量回归均计费；数值、物理条件或净预算不合时，保留成熟softmax/数字算子，不由渐近稳定点批准有限时间部署。
<!-- source-family:SF-2026-ARXIV-2606-12059 -->

联想读取的耦合也可由逐行局部条件训练，而不先假定存在对称全局energy：用logistic pseudo-likelihood分别拟合每个单元，再以零温sign递归恢复pattern；在低load可分条件下，归一方向可趋向大margin。[受限pseudo-likelihood分支](https://arxiv.org/html/2507.05147v1)分开了训练每行的条件拟合与整体动力学，非对称J不自动兼容同一个joint分布，平行更新也不等Gibbs采样，fixed point更不保证任意初始化无cycle或正确召回。应绑定pattern/相关性、load、对称性/更新次序、norm与停止规则，有限norm分析不补成所有训练步等价。随机二值任务的容量与真实basin质量不同，高load盆急缩，MNIST重叠指标也不授LLM语义或普遍Attention机制。Dense耦合存储、逐行训练/调参、全部递归读出及新旧pattern回归均费；兼容性、basin或净预算不合时保已验对称能量/异步读出、成熟数字内容寻址与原模型，不由局部条件loss或较多fixedpoints批准全局能量、最优恢复和无限记忆。

<!-- source-family:SF-2025-ARXIV-2507-05147 -->

连续动力学还可让同一物理权重元件承担双向读写，而不复制两份数字矩阵：在非负conductance约束下，用共享的`ξ/ξ^T`耦合两组状态，经自路径抵消和RC积分实现联想读取；Attention分支把当前context embedding写成可编程行，而Hopfield训练权重保持固定。[Analog Dense Associative Memory的受限构造](https://arxiv.org/html/2512.15002v1)只类比tied key/value的递归读出，不等一般独立Q/K/V Transformer或现有KV格式可直接转换。能量下降需要理想算子、边界及相应非线性条件，多个fixed point不授全局最优或每次都取到正确内容；物理共享也不消除训练、编程和外围控制。原SPICE/JAX小任务不是制成芯片或LLM测量，纳秒读数来自器件系数与若干time constant的估算；线容、收敛与面积仍随规模受压，不能把固定预算下的settling直觉推成无限context常数总时延。全部权重制备/写入、等衡、转换/读出及独立数值与任务回归都应计费；器件条件、内容寻址或净质量不合时保成熟数字softmax/原模型与已验硬件路径，不由生物类比或无显式数字iteration批准部署能效和能力。<!-- source-family:SF-2025-ARXIV-2512-15002 -->

### 允许相消的读取

非负归一化也可以被换成允许相消的聚合分支。普通 softmax 把 value 的贡献限制在凸组合内，在需要表示差分或对比时，一种做法先从 softmax 中减去均匀基线和一阶项，再由当前 token 的 gate 分别重加一阶与高阶残差，使径向系数可正可负；角向则使用归一化 Q/K 的内积，保留方向与位置关系。让历史 logit 只依赖写入时的 token、当前 gate 只依赖读取时的 token 后，可以把相关历史量整理为 prefix reduction。这改变了 Attention 算子与训练归纳偏置，不是对既有 softmax 的 exact 执行优化；径向系数零和也不保证再乘不同角向系数后仍零和。有界 logit/value 等假设下的分析不授任意长序列或混合精度稳定性，有限小模型实验与线性时间表达不认证生产 kernel 速度。额外 gate、归一化和 scan 状态仍须计费，质量或数值条件不成立时，非负 softmax、局部精确层或混合路径继续合理。<!-- source-family:SF-2026-ARXIV-2602-05230 -->

### 相位与位姿改变表示空间

另一种算子选择保留softmax，却把hidden坐标变成相位：用门控cosine选择过去tokens，再直接聚合其原始phasors，将圆周均值的切向分量作为相位更新。只有这种identity-value接口，方向才等于所选邻居相位差的正弦耦合；signed gate还可排斥而不总吸引。Dense gates决定每坐标的乘法强度，跨坐标的加法混合交给FFN，不能把去掉Wv/Wo解释为没有跨坐标计算或所有普通Attention已等同同步器。

[有限torus语言模型对照](https://arxiv.org/html/2606.11585v1)仅支持受测小规模字符任务；固定Attention权重时的局部coherence解释不授整个自适应层能量下降，全block的raw-angle FFN也不严格保持相位代表元不变。参数近似匹配不等同算力，较小模型及均值/方差仍逊参考，且无速度优势。三角函数、softmax、dense gates/FFN、训练和回归全计费；周期表示、质量或净预算不合时，保留普通Q/K/V与已验softmax，不由同步几何签发全局收敛、能力或部署优势。
<!-- source-family:SF-2026-ARXIV-2606-11585 -->

表示若本身是位姿群元素，token混合还可不先把它们压成普通Q/K/V向量：以当前token为局部原点，读取相对变换gᵢ⁻¹gⱼ，在有效log chart内按其不同分量的范数形成softmax权重，再聚合相对更新、右乘回gᵢ。所有token共同左乘a时，相对量不变，因而score不变而输出随a协变；这个消去恒等式不要求非紧致群存在正定Ad-invariant度量。[受限group-token构造](https://arxiv.org/html/2606.20547v1#S2)改变的是输入/输出空间与训练归纳偏置，不是普通RoPE多加几个轴，也不是原Attention的无损执行优化。主值log的chart、分支及近奇点必须显式拒绝或处理，局部exp更新不授任意全局变换；由同一组pose派生的cycle相容更不证明物理位姿真实。短constant-step补全和少seed仅支持这类输入上的局部表达，分数尺度还与temperature混淆，不能推LLM、任意有向交互或所有affine运动质量。全pair相对变换、log/exp、训练与数值/任务回归都付费；chart、群假设或质量不合时，保普通Q/K/V、显式几何后端或已验空间编码，不由代数等变批准全域稳定、真实物理及净加速。
<!-- source-family:SF-2026-ARXIV-2606-20547 -->

### 带符号聚合与结构化求解

先用一个共同的检验分开“归一”和“凸平均”。读两个标量 `1、3`，若系数是 `[1.5,−0.5]`，和虽为 1，结果却是 0，已经越出两个原值之间的范围。这也正是用直线穿过 `(1,1)、(3,3)` 后外推到 `x=0` 的截距。若需要局部外推，负系数可以有用；代价是读出误差可能超过任何一项的误差，例如两项分别偏高、偏低 0.1，结果就会偏高 0.2。下面几种设计的区别，在于这些系数从哪里来。

是否归一为概率，也会改变 query 的幅值能否参与读取：对非负 kernel 匹配按同一行总量相除时，正比例缩放映射后的 query 会同时缩放分子与分母，因而只保留方向；这不等于任何原始 query 经非线性映射后都失去幅值。另一条[受限补偿分支](https://arxiv.org/html/2507.00698v1)在归一匹配之外加入相对行均值的零和差分，使幅值重新调节读取，并将结果整理为共享的 key–value 汇总和 value 汇总。行权重和仍可为一，却可能含负值，不能继承 softmax 的凸组合、概率或 Shannon entropy 解释；仅在相关分数保持正、分母不穿零的区间，相对集中度比较才成立，也不是 softmax 的精确替身。应绑定特征映射、可见支集、归一和补偿、精度及训练版本，分别验质量、负权/小分母稳定性与实际执行费用；额外汇总、投影、重训和校准都计成本，不能从长度线性推定服务更快。数值条件、原任务或预算回归时，保留非负归一读取、成熟 softmax 或已验收的局部混合，不由作者未观察到负权或较高平均分批准任意幅值与因果长度。
<!-- source-family:SF-2025-ARXIV-2507-00698 -->

相消还可以发生在 softmax 读取的内容上，而不只改动径向路由系数。一条因果序列分支先按 key-key 依赖构造下三角预条件系统，对 Value 做 triangular solve，再交给 query-key softmax 读取；被读取的已是校正后的 Value，不能把它解释为对原 value 的普通凸组合。逆算子产生的有效系数可为 signed，改写的是模型算子与训练归纳偏置，不是 FlashAttention 式的 exact softmax 执行优化，也不同于后面在线递归状态的逐维 diagonal step。<!-- source-family:SF-2026-ARXIV-2602-10410 -->

这个分支仍需要二次 key-key 状态与求解工作；双向 mask 不自动保留下三角结构。某些非零 query-gradient 结论还要求 key 与 softmax Jacobian 满足明确的非 null 条件，非零不等于良好 conditioning 或足够大的学习信号。[LUCID 的必要机制与局部反侧](https://arxiv.org/html/2602.10410v1)只支持受测训练与读出协议，原文矩阵记号及 head dimension 的披露差异不作为可执行全公式依据，也未建立生产延迟保证。求解病态、质量回归或额外矩阵成本不合算时，标准 softmax、已有 signed 分支或有限递归 state 仍各有合理位置，不能按一个梯度命题静默替换它们。

还可以把整个token混合定义为一个结构化线性系统的解，而非先校正Value再交softmax读取：让系统矩阵只沿声明的树连接保持稀疏，其逆却可把所有节点耦合起来；先向上消去子树、汇总局部Schur信息，再向下恢复各节点输出，便以局部消息实现全局逆混合。[受限树求解分支](https://arxiv.org/html/2509.20503v1#S3)的线性工作量要求block尺寸受控、局部pivot及Schur补可逆，完美平衡树的对数并行深度也依赖同时执行的资源；长链、宽block、病态系统或实际消息/内存开销会改变收益。它不是原softmax的精确执行优化，也不自动提供causal增量缓存；token到树节点的布局、虚拟节点、可逆约束、精度和训练版本都成为模型身份。分类与排列任务的局部表达收益不证明语言、所有序列任务或GPU端到端更快，原矩阵记号不一致也不宜补成可运行全公式。建树/布局、双向消息与求解、训练和独立质量/数值回归全部计费；关系拓扑不适配、可逆性或净预算不合时，保留普通softmax、受控稀疏读取、三角求解或已验递归分支，以任务质量而非稀疏矩阵名称决定采用。

<!-- source-family:SF-2025-ARXIV-2509-20503 -->

每个query也可单独拟合一份局部线性读取，而不是让整个历史共用一个全局线性映射，或仅作局部常数加权：以当前query为中心，用相似度权重拟合带ridge的key到value关系，再读取该query处的intercept。[LLA首版的受限机制](https://arxiv.org/html/2510.01450v1#S2.SS3)因此需要query相关的统计与求解；有效系数可为负，仍须保留随历史增长的KV，不能沿用softmax凸平均或固定递归state的含义。代数分离与matrix-free CG可避免巨型中间量物化，却仍要多次扫描K/V，有限迭代、病态性和低精度也改变误差。尤其重标定kernel权重时，必须同时核ridge的尺度语义：只缩放数据权重而保持正则不变，并不保持同一个局部解，不能直接继承原稿未加条件的齐次性说明。其合成回归/召回与单H200工作集结果不证明大模型质量或服务加速，state-tracking也只与Softmax接近；统计、求解、训练与全部读写均计费，数值条件或净预算不合时保留成熟Softmax、原有限state分支或独立验收的近似读取。

<!-- source-family:SF-2025-ARXIV-2510-01450 -->

局部线性读取还可以把每query数值求解，换成训练得到的协方差probe。精确局部回归需解带正则的矩阵系统，低精度、反复读写与病态性会增加成本；另一条分支保留原softmax均值，减去该权重下的KV协方差乘额外投影得到的probe，并取消不再满足精确解条件的边界放大分母。[Parallax的受限对照](https://arxiv.org/html/2605.29157v1#S3)据此避免每query CG，却不继承精确LLA的最优性：合成系数和为1仍可含负值，probe尺度或方向失配时修正也会退化或失稳。两组累积可共享同一次K/V扫描，但增加投影/归一、累积器与训练费用，仍非固定状态linearattention；单H200 decode-kernel结果不等完整Serving收益。所测Muon/AdamW与schedule呈明显交互、部分质量反退，不能把谱rank相关当唯一因果或某optimizer普遍必要。应联合冻结模型、probe/位置配置、optimizer及精度，再验独立质量与净成本；修正或预算不合时保留softmax、显式受控solver或已有状态分支，不由多一项表达能力自动替换成熟算子。<!-- source-family:SF-2026-ARXIV-2605-29157 -->

### 从序列估计推导读取的条件

Attention-like 加权也可以从有模型的序列推断问题推导，而不是先选神经层再赋予解释：在声明的离散预测或线性 Gaussian 支持条件下，将估计写成适应历史的权重，并由最优控制的前向与后向过程共同刻画解。[受限非 Markov 推导](https://arxiv.org/html/2605.15608v1)给出的是最优性结构，不是一般训练过的 Transformer 已学会同一滤波器，也不把联立条件当作直接反复应用层就会收敛的算法；合法标量实例的未经松弛更新可在两点间振荡，仍有唯一凸最优点。路径正支持、模型矩阵、目标与求解方法应单列，零支持处的扩展不继承全域唯一性，Markov（τ=1）的非线性显式控制律也不升级为任意非 Markov solver。合成 HMM 对照中控制权重图与 learned attention 可以不同而预测近优，说明图形相似并非机制等价证据。模型识别、迭代至收敛、重训/扰动和独立预测验证均计费；模型或收敛条件不可靠时，保留普通 learned attention、可信模型滤波及各自误差验收，不由条件表达存在性签发通用解释、低复杂度或生产速度。<!-- source-family:SF-2026-ARXIV-2605-15608 -->

## 将历史压入递归状态后，写入规则成为核心约束

前面的分支改变匹配表示；递归 Linear Attention 进一步用有限状态承接历史。这里聚焦状态怎样更新、怎样控制写入尺度；显式历史、线性 Attention、SSM 与 hybrid 的整体状态取舍由[第22章](22-long-context.md)展开，标准 K/V 的缓存复用由[第19章](19-kv-cache.md)接手。

### 从固定写入规则到目标导出的递归更新

先看不带 softmax 的最简线性读取：令 key/query 为 `d_k` 维列向量、Value 为 `d_v` 维列向量，把历史存成 `S_t=sum_(j<=t) v_j k_jᵀ`，便可用 `S_t q_t` 读取，而不逐项保存历史。`S_t` 的 shape 是 `[d_v,d_k]`，新 token 只增加一个外积；代价是许多关联叠在同一个矩阵里，彼此可能干扰，它不等于前面的归一化 softmax。

把注意力历史压进固定大小的递归状态时，旧路径常让模型直接学习一个未归一化的写入系数。这在 key 范数稳定时简单有效；但当范数变化很大，同一个系数会对应完全不同的实际更新幅度，state 可能过写或几乎不写。更稳健的演进是先把 state update 解释成逐步求解 online-regression objective，再由投影几何推导按 key 范数归一化的动态步长。模型仍可学习基础速率，更新规则却不再把输入尺度变化误当作记忆重要性。

若希望当前 key 读出当前 Value，可对 `L_t(S)=1/2 ||S k_t−v_t||²` 做一步更新。写入误差 `e_t=v_t−S_(t−1)k_t` 给出 delta rule：`S_t=S_(t−1)+η_t e_t k_tᵀ`。取 `η_t=β_t/(||k_t||²+ε)`、`ε>0`，则当前样本的残差变为 `[1−β_t||k_t||²/(||k_t||²+ε)]e_t`；在 `0<β_t<=1` 时，这一步控制的是当前关联的修正量，而不是保证所有旧关联同时改善。零 key 无法写入；新旧 key 相关时，新写入也可能覆盖旧读取。这是理解范数归一化的最小示例，不代替下面研究分支各自的目标、遗忘门和状态定义。

把同一次更新代入旧查询 `q`，其读出会改变 `η_t e_t (k_tᵀq)`。若新 key 为 `[1,0]`，这次写入不影响 `[0,1]` 的读取；若旧查询也是 `[1,0]`，两次读取用的就是同一列。此时新旧目标若不同，调小步长只能减轻覆盖，不能让这一列同时等于两个值。

这条分支获得更可解释的写入尺度与数值稳定性，代价是额外范数计算、epsilon 与更新规则都成为模型身份的一部分；它也没有恢复被有限状态容量压缩掉的信息。Softmax Attention 在需要精确 token 访问时仍成立，Gated Delta 一类 learned update 在数据分布稳定、kernel 更成熟时也继续共存。本节只说明 update rule 的约束来源，不把单一实验外推为线性注意力的通用优势。[受限证据：arXiv:2605.08587v1]

<!-- source-family:SF-2026-ARXIV-2605-08587 -->

### Linear Attention 的写入步长可以成为向量状态

Delta-rule linear attention 用单一 scalar gate 控制 memory update，状态小且容易 chunk 化；当不同 feature 方向曲率差异明显时，同一 gate 无法同时提供快速写入和稳定收敛。对角 preconditioner 可以通过在线 hypergradient 更新，为各维度维护不同的写入尺度，同时保留受限的 affine recurrence。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13473 -->

新增的 meta-optimizer state 会放大稳定性、初始化和数值误差风险。理论保证依赖精确二次 inner loss、单调迭代或特定 comparator 等条件，不能直接外推一般 sequence learning；这些条件不成立或额外状态成本超过收益时，应回退 scalar gate 或普通 softmax Attention。

### Linear Attention 可以维护多时间尺度的有界状态

用标量递推 `s_t=ρs_(t−1)+u_t` 看清两种不同的“有界”。它只占一个数，不代表这个数不会增长。若每次输入幅度不超过 1、初值为零且 `0≤ρ<1` 固定，累计幅度不超过几何和 `1/(1−ρ)`；`ρ=1` 且每次都加 1 时就会随步数增长。一次写入经过十步还剩 `ρ¹⁰`：`ρ=0.5` 时不足千分之一，`ρ=0.99` 时约剩九成。实际门随输入变化时要看沿途乘积，不能直接套这个常数界。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23889:start -->
单一衰减率的 recurrent linear attention 在序列统计近似均匀时状态最小；不同通道的有效记忆尺度不同后，可以用 per-channel decay 维护多时间尺度状态，并让 local attention 负责短程精确关系。长期 state 与局部窗口分责，避免一个门同时承担所有 horizon。

更细的 decay 提高适配性，却增加参数、数值漂移和 state geometry 失稳风险。exact-v1 只支持作者模型和 trajectory/reconstruction 设置；state norm、长程质量或实现稳定性 Gate 失败时，应回退统一 decay、窗口 attention 或标准 softmax attention。arXiv:2605.23889v1
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23889:end -->

## FlashAttention 优化的是执行，不是模型语义

朴素 Attention 可能把 score 和 softmax 中间结果写入 HBM，再读回做后续计算。FlashAttention 使用 tiling 与 online softmax，在片上 SRAM 可容纳的小块上组织 exact attention，减少 HBM 往返和中间存储。这是决定 Attention 能否高效执行的重要优化，但它回答的是“相同语义怎样少做 IO”，而不是“token 应该怎样建立关系”。

为什么不保存完整一行概率也能得到相同读取？对一个query，只需维护已见合法分数的最大值`m`、缩放后的分母`l`和未归一Value累加器`o`。从首个非空合法tile初始化后，读到下一tile时可更新：

```text
m_new = max(m, max_(j in tile) s_j)
l_new = exp(m-m_new) * l + sum_(j in tile) exp(s_j-m_new)
o_new = exp(m-m_new) * o + sum_(j in tile) exp(s_j-m_new) * v_j
final output = o / l
```

再用三 token 例的第二行检查归并。若前两个合法位置各占一块，两块单独归一会分别读回 `[1,0]` 和 `[0,1]`，直接平均得到错误的 `[0.5,0.5]`。按上式，第二块把最大值从 0 抬到 `1/√2`，第一块的分子和分母都要乘 `exp(−1/√2)≈0.4931`。最终得到 `[0.4931,1]/1.4931≈[0.330,0.670]`。第三块只有非法边，应跳过，不能让它参与最大值或分母。

旧累计量随新最大值同步重标，因此所有块仍在同一归一化尺度上。实数算术下这是整行softmax的重组，不是各块独立softmax后平均；浮点归约次序与实现仍需数值验收。关键收益来自不把完整`T×T`中间矩阵写入HBM，反向再按需要重算；分块本身没有删除允许的成对关系。[FlashAttention原始§3.1/Algorithm 1](https://arxiv.org/pdf/2205.14135)

不物化完整分数矩阵也不是对所有容量都最省 I/O。[两级存储模型的界](https://arxiv.org/html/2402.07443v1#S3)把序列长度记为 `N`、头维记为 `d`、快层能容纳的元素数记为 `M`；`M` 不是全部 GPU 显存，输入和输出本身就要付 `Nd` 量级的搬运。对使用标准乘加的 exact dense attention，`M` 达到约 `d²` 或更大时，FlashAttention 的分块访存匹配该模型的渐近下界；在 `M=o(d²)` 的小缓存 regime，且快层仍能容纳基本工作块时，允许把 `N²` 中间量写到慢层再做分块矩乘，反而可降低渐近 I/O，代价是中间空间，算术仍为 `O(N²d)`。论文对非标准乘法的[另一下界](https://arxiv.org/html/2402.07443v1#S4)仍约束要计算 `QKᵀ` 项的算法，并依赖有限域元素的信息容量，不能把标准乘加的精确公式直接搬过去。这个分界用来辨认执行取舍，不是固定硬件上的尖锐开关、实际 kernel 墙钟或近似 attention 的保证。<!-- source-family:SF-2024-ARXIV-2402-07443 -->

若各块先自行归一并把 `output + LSE` 交给另一个 kernel，空子块也属于这份接口：没有合法 Key 时它应给总分母贡献零质量，不应由某个浮点符号取得非零权重。[vLLM v0.8.3 的 MLA 归并](https://github.com/vllm-project/vllm/blob/v0.8.3/vllm/attention/ops/triton_merge_attn_states.py#L55)在普通与分块 Prefill 混批的受影响路径里，先把 FA2 对零长度返回的 `+inf` 转成与 FA3 一致的 `-inf`，再重标归并；另一部分的 LSE 有限时，空段的归一化权重为零。但归并仍加载两边的输出做乘加，空段向量须有限（可由生产端置零），或由归并端在乘加前屏蔽，否则 `0 × NaN` 仍会传播。两边都空仍须由上游排除，或为全 mask 输出单立语义，这段修复不定义它，也不能把所有真实溢出都改成空。应把有效长度、producer/consumer 后端与精度绑定，对一边空/全空及普通非空分别回归，计入状态检查和归并代价；不确定时回退已核的单路径或先显式分离空段。<!-- source-family:SF-2025-VLLM-V083 -->

FlashAttention 没有改变：

```text
Query 根据所有允许的 Keys 计算权重
再用权重聚合 Values
```

因此需要区分：

```text
Self Attention  定义模型语义与成对关系
FlashAttention  优化 exact attention 的 IO 执行
KV Cache        避免 Decode 重算历史 K/V
PagedAttention  管理运行时 KV Cache 物理存储
```

这些技术共享 Attention 背景，却属于不同知识树节点。

### 结合律重排与执行对象的生命周期

只有少量目标需要读取同一长history时，执行顺序也可以重排，而不先为每个历史位置物化K/V：对单个query，先算(qW_Q)W_K^T再与原history匹配，得到同一归一权重α后，先聚合αX再投影W_V。[STCA的受限分支](https://arxiv.org/html/2511.06077v1#S3.SS1.SSS4)在相同线性投影、mask与缩放下使用这份结合律；插入位置相关变换、非线性或不同随机路径后，不能不加检验地搬动矩阵。若进一步让target作为唯一query、逐层读取独立编码的history，线性于history长度来自删除history–history交互的容量选择，不是把原self-attention无损变快。多个target可共享同一request下与target无关的history路径，却不能共享各自的query/summary；history、特征时钟、参数版本与随机条件变化时应重算。共享前向还须保采样权重：先均匀取user再均匀取其targets，不自动等于均匀取全部instances，按user求均值可能改变原目标。训练长度的均值短于部署长度，也不证明从未见过该最大长度，更不保证任意长度质量。全部history编码、各target评分/聚合、共享驻留与边界管理、训练和独立回归均付费；某段投影FLOPs或payload下降不等完整服务倍率。交互容量、共享身份、目标权重或实际预算不合时，保独立计算、较短history/已验检索与完整self-attention，不由可共享和线性名称批准无损长上下文与普遍净速。

<!-- source-family:SF-2025-ARXIV-2511-06077 -->

若完整序列仍放不进设备，还可把允许的 query–key pairs 分配给若干相互覆盖的子序列任务，而不是让每段各做 softmax 后直接平均。组合设计必须保证每个有效 pair 被处理、重复对角只计一次，并继承原 mask；各任务累加未归一的 numerator 与 denominator，再汇总后统一相除，反向也沿同一归约重算和累加。[有限 pair-cover 分解](https://arxiv.org/html/2604.20819v1)依赖所选 Steiner 结构确实存在，实数算术恒等不等低精度 bitwise exact；从局部 out/lse 还原质量时，共同数值缩放仍须实现验收。Host accumulator、gather/transfer、mask、二次总计算与 OOM 后的部分写回恢复都计费，缩尺任务外推不是完整十亿 token 执行。覆盖、内存或数值恢复未闭时，保留普通分块/streaming Attention 与已验证序列上限，不由可重排任务推出整模型不会 OOM。<!-- source-family:SF-2026-ARXIV-2604-20819 -->

相同online归约也可以服务于两个attention分布的比较，而不只输出加权Value。[受限KL原语](https://arxiv.org/html/2606.20005v1#S3)在同一query行共同维护两套softmax的最大值/归一和，并累计第一分布未归一权重乘两组logit差；将该累计量除以第一行和，再加两侧log-sum-exp之差，就不必写出两张二次概率矩阵。改变第一套最大值时必须同步重标累计量，不能独立求两份attention输出后代成KL；共同有效support与非空softmax行仍是成立条件。前向保存逐行KL/LSE，反向按QK tile重算概率，固定teacher与固定reference的梯度方向分开；因此省的是quadratic activation，不是QK、行统计、梯度或split-K临时量全部常数。重算、compile/调优、split归约与atomic争用都付费，部分noncausal backward反而更慢，局部43倍不能换成全训练加速或质量保证。精度、mask退化、梯度和真实shape必须另验；支持/数值或端到端预算不合时，保留标准KL、已验分块与较保守序列长度，不由实数恒等批准FP bitwise、全mask支持或生产确定性。
<!-- source-family:SF-2026-ARXIV-2606-20005 -->

### 数值与实现边界

工程实现还要处理：

- 禁止边必须在归一化后保持零质量；使用`-inf`、显式谓词或有限sentinel时，都要核目标dtype/kernel的实际行为。有限负数不天然等于严格不可见，全mask行须单独定义。
- Softmax 通常先减去 row maximum 避免 overflow。

  这一步只稳定指数归一化，不能修复已经在 `QK^T` 累加或低精度写回中溢出的分数。[PASA 的受限 v1](https://arxiv.org/html/2503.01873v1#S2)展示了另一层选择：先在 key block 内移位以缩小局部分数范围，再在合并时恢复各块之间的相对行偏移。整行减同一常数不改变 softmax；各块减不同常数却会改变它们在总分母里的质量，不能直接合并。若把移位写成 `I - lambda*J`，其中 `J` 是边长为 `s` 的全一矩阵，全一方向的缩放是 `1 - lambda*s`；缩放为零时不可逆，接近零也会放大恢复误差。实数等价不担保低精度稳定；变换、恢复和额外归约需要计费，块长、mask 或舍入误差未经验证时，保留更高精度的累加与必要中间状态。<!-- source-family:SF-2025-ARXIV-2503-01873 -->

  若偏置早在低精度乘加前就占满动态范围，可以先处理操作数。[SageAttention 的 v1](https://arxiv.org/html/2410.02367v1#S4.SS2)对同一组被读取的 Key 使用一个公共的特征向量作平移。对固定 Query，所有有效分数少掉同一个内积常数，因此原 mask 的非空行在实数中保持归一化概率；不同块各减自己的均值会改变块之间的相对质量，合并时须恢复偏移。居中须发生在量化前，能否缩小动态范围及其代价仍取决于实际张量、量化尺度和布局；它也不规定 `P·V` 的累加精度。读取集合改变、数值超预算或性能回退时，沿用经验证的高精度路径。<!-- source-family:SF-2024-ARXIV-2410-02367 -->

- Q/K/V layout 可能为 `[B,T,H,d_h]` 或 `[B,H,T,d_h]`。
- Fused kernel 可以隐藏 reshape、transpose 与 mask，但不能改变模型含义。
- Dropout、bias 和 precision 属于具体训练配置。

阅读 kernel 或 runtime 时，应先恢复逻辑 tensor shape，再分析物理 layout。

## 改变算子之后，转换与执行必须分别验收

FlashAttention 保持已定义的 Attention 语义。下面的路径则涉及替换算子、近似冻结 teacher，或利用专门的稀疏与分块结构；先明确目标算子，再谈训练转换和执行收益，才能避免把近似质量当成 exact IO 优化的一部分。

### 执行介质改变后，静态与动态对象仍须分开

执行介质还要区分静态权重与每次输入新生的操作数。普通 weight-stationary compute-in-memory 适合反复复用同一 projection weight，但将动态 K/V 写入非易失阵列，会引入写入延迟、能量与耐久压力；一条受限替代用双栅器件保留静态 conductance，通过 volatile back-gate 调制第三操作数，再以循环、reference read subtraction、ADC/DAC 和数字 softmax/累加完成 attention。它改变 operand lifetime 与数据路径，不取消成对交互或全部中间状态。[TrilinearCIM 的模拟对照](https://arxiv.org/html/2604.07628v1)依赖选定 conductance band 的近线性近似，增加 driver 面积，ViT准确率又低于 bilinear，未验证 fabricated array/read-disturb 或 decoder KV 管理。校准、转换、缓冲与全部执行费用仍需分账；精度、介质或净收益不成立时，数字 attention、静态projection/动态attention的混合路径及原内存层级继续合理，不由免 runtime NVM write 签发通用性能或无限耐久。<!-- source-family:SF-2026-ARXIV-2604-07628 -->

固定线性投影还提供另一条分支：同一输入X形成Q=XW_Q、K=XW_K时，可先在参数侧合并B=W_QW_Kᵀ，再以XBXᵀ计算匹配分数，而不先物化两份动态Q/K。[受限数字CIM设计](https://arxiv.org/pdf/2511.12152v1#page=2)把B作为静态权重，让两侧有符号输入按bit-plane组合驱动阵列，近存逻辑完成位移与加减；任一输入位为零时可跳过对应贡献。这与改变器件以消费动态第三操作数是替代分支，不是将动态输入冻结，也不把四类符号组合误作仅四次乘加。零bit不等零数值或参数稀疏，实际位分布与判断/调度代价决定可跳多少工作。

这份结合律先要求相同X与固定线性投影；输入依赖变换、非线性和RoPE等位置作用不能无检验地跨过合并，浮点重排和合并权重的8bit量化也需独立质量回归。原每head两份D×d投影变成D×D权重，容量、多head分块与制备/装载可能反增；softmax、Value读取和片外搬运并未消失。原64×64宏块的65nm结果以behavioral操作计数乘单operation的post-layout能量估计，排片外，非完整芯片或同质量Transformer实测；工艺缩放是估算，宣称倍率还存在对照下界反例，GPU正文与图注卡型也不一致，不采为净能效排名。全部预计算/重量化、buffer/bit-plane/近存逻辑、搬运和完整模型回归均计费；位置/数值、容量或净预算不合时，保普通Q/K执行、静态projection与动态attention混合路径，不由静态权重和条件跳零批准无损通用加速。<!-- source-family:SF-2025-ARXIV-2511-12152 -->

近似完整softmax也可按数值范围和support分配精算预算，而不直接删掉低分边：先把score重分成互不重叠、和为原矩阵的低幅近似成分与潜在高幅精算support，才能利用逐元素`exp(A_s+A_L)=exp(A_s)+exp(A_L)-1`，以多项式近似低幅成分、对稀疏精算部分计算`exp(A_L)-1`修正。[Support Basis的受限构造](https://arxiv.org/html/2510.01643v1#S3.SS2)让两支路共同累加Value分子与行和后只归一一次；任意按Q/K元素拆分一般不保持score支持互斥，两个独立softmax输出也不能直接相加。零score仍贡献基准1，支持发现、exact部分大小、polynomial degree/rank和近似分母正性/误差都属于执行条件。类Gaussian直方图不证明entry独立或稀疏尾条件，原稿一般signed输入的归一界亦有反例，不能借给任意矩阵次二次保证；M3合成时长与另一模型质量不组成同一净收益点。扫描/索引、精算与近似、归一和完整模型回归均付费；tail变密、数值或实际预算不合时，扩大精算、采用已验近似或回dense FlashAttention，不由混合算子名称批准无损或生产加速。

<!-- source-family:SF-2025-ARXIV-2510-01643 -->

面向整段输入得到的近似summary，也不能直接交给causal decoder读取每个prefix：它可能含未来记录，或只保证全段的误差。一个[受限coreset分支](https://arxiv.org/html/2606.10944v1#S3)因此按几何block维护带weight的多级summary与当前块，当前query先读旧summary和自身KV，再更新缓存；因果资格、权重与压缩阶段必须一起保存。这样可把满足条件的noncausal近似转成有界prefix接口，却没有变成exact attention：误差仍依query/key范数、value尺度与随机成功条件，改变当前输出后也会改变后续KV。固定目标大小的cache界不等每题事后选配置都满足同一hardcap，attention核时间更不是全模型速度；合并、重压缩、weighted读取、metadata/RNG和质量回归均计费。高范数、长程证据或误差累积失配时，扩大summary、提高精度或保留dense/原有稀疏路径，不由单层coreset保证签发整段生成分布与服务SLO。<!-- source-family:SF-2026-ARXIV-2606-10944 -->

少算关系还可以不直接删除attention edges，而用稀疏的结构化因子近似一张仍然dense的attention map。视频中若位置交互近似沿时间、宽、高分离，block轴须消费真实视频布局，不能把flattened index邻接当时空邻接；不规则语义交互又可能破坏block低rank，因此可进一步细分block，再以适配训练减少在线因子refinement。这与FlashAttention的exact IO优化、以及直接top-k删边是三种不同选择。[受限视频对照](https://arxiv.org/html/2602.12271v1)只支持相应布局、训练与核配置：可分位置的exact表示不认证混合语义attention等价，表示族扩大也不证明有限训练/迭代下质量单调。训练、refinement、layout转换和跨frame中间量都计费；query分块能控峰值内存，却不会取消KV存储，局部kernel倍数也不是端到端或实时SLO，部分GPU/密度反而慢于dense核。布局/质量/摊销不成立时，保留更多refinement、经验证的其他近似或dense FlashAttention，不因因子稀疏宣称删除了所有关系或无损全局加速。<!-- source-family:SF-2026-ARXIV-2602-12271 -->

保留Q/K/V与输出投影的参数shape，也可以改变它们读取的支集：在close与跨全域采样的remote等不同尺度各自构造窗口partition，各窗口独立softmax读取，恢复原位置后再平均不同分支；部分层或轴另保全局读取。[T3-Video的受限分支](https://arxiv.org/html/2512.13492v1#S3)以规则partition/重排换少量关系计算，不保证每个query直接读全序列，也不是dense权重乘binary mask的等价执行。即使所有logits为零，dense所选位置各重1/N，窗口内却各重1/m，删边后的重归一已改变函数；attention非零元素数又不是模型训练参数数，不能据此推出其打印的泛化界。共享参数shape只允许继承checkpoint，实际仍需先低清全参适配再高分训练/LoRA，直接替换或直接LoRA可失败，转回full也非完全无损恢复。应共同保存窗口/scale/axis划分、恢复/平均、层配置及适配stage与权重，分别验support、数值、模型质量和执行。原43倍属于attention算量而非整个DiT/CFG/decoder，少步无CFG和轻VAE另是组合点，codec细节亦有损；全部训练、重排/布局、所有denoise/CFG、蒸馏/codec与独立高分时序回归均费。支集、checkpoint或净质量失配时，保原dense/已验窗口、较低分辨率和成熟exact kernel，不由同shape、全域采样或局部算量批准零训练等价、普遍泛化和全链加速。<!-- source-family:SF-2025-ARXIV-2512-13492 -->

近似读取支集还要先看整层在做什么，而不由某个head很尖锐就推整层可删key。在多视图模型的一条[受限免训练对照](https://arxiv.org/html/2611.17629v1#S3)里，部分层汇聚广泛背景，部分层跨多帧寻找对应，另一些层把较多质量交给定义输出坐标的首帧；最后一种是整帧参照，不等同单个sink token。因而帧内读取、非参照帧的key/value合并与保留dense匹配是不同选择：邻近keys近似等权时可用带数量权重的汇聚，匹配证据分散时删帧会破坏对应，参照帧则需另验是否保完整。角色统计只提出候选，不认证阈值或组合误差；单层质量损失不能简单相加来预测组合质量，须按完整schedule在独立序列、不同长度与最差切片验收。校准样本、模型或长度变化仍会反退，较低精度的数值误差也须与改变support分开。统计/搜索、kernel与布局制备、全部forward和独立质量回归计费，exactengine优化带来的速度与内存收益不归给近似机制；角色、精度或净质量失配时，保全dense/成熟exact kernel与更窄近似，不由免训练、平均entropy或少量通过样本批准无损迁移和整系统加速。<!-- source-family:SF-2026-ARXIV-2611-17629 -->

### 替换已训练算子，先解决局部冷启动，再恢复整网行为

前面的替代聚合改变了信息路由，却不能直接继承旧 checkpoint 的行为。源与目标结构足够接近时，权重分解或映射是合理起点；差异较大、替换层随机初始化时，直接匹配最终 logits 会让浅层误差沿 residual 路径累积，深层收到的训练输入也随之失真。一条有条件的转换路径先固定 teacher：每个替换层都接收 teacher 的 hidden state，独立匹配 residual addition 前、post-o_proj 的输出，以目标能量归一化 MSE；局部初始化稳定后，恢复 student 自身整网数据流，再以 token-level KL、可选低权重 feature loss 对齐。

这增加 teacher 前向、训练语料和转换预算；同一输入下逐层回归接近，并不证明自由生成等价，仍须测完整模型与目标执行路径。[Attention Editing](https://arxiv.org/html/2604.05688v1)仅给出 Qwen3 到 MLA/GateSWA、Ascend 训练的受限证据，并要求保留的 o_proj shape 兼容，不是任意权重零训练转换。结构映射足够好、转换成本无法摊销或质量回归未通过时，旧 Attention 仍应保留；下一分支处理的是冻结算子的部署编译，而不是同一种架构重训。<!-- source-family:SF-2026-ARXIV-2604-05688 -->

### 训练时求解、部署时编译的 Attention 分支

仍以三 token 的因果三角为例。若在每行和为 1 之外，还强制每列和为 1，会发生什么？第一行只能给第一列 1，第一列的配额于是耗尽；第二行只好给第二列 1，第三行也只剩自己。即使允许所有合法边获得非负权重，满足这两份配额的矩阵也只有单位矩阵，第二行再也读不到第一项。这个例子是在检查目标是否合适，不是说有限轮缩放一定能算出这个极限。

普通 row-softmax 只约束每个 query 的读取总量，并不约束某个 key 被所有 queries 共读多少。若任务还要求列侧总量，可从非负匹配矩阵出发，交替缩放行和列，在支集允许所设配额且迭代收敛的条件下逼近给定的两侧 marginal（行/列目标总量必须相等）；这就是这里所说的 Sinkhorn matrix scaling。列约束将各 query 耦合起来，每多一次交替缩放都需额外计算；有限迭代的输出与理想收敛 plan 也要分开。两侧配额适合平衡匹配，却不是普通自回归读取的必需条件。

Sinkhorn attention 在训练和推理中反复执行 matrix scaling。训练时利用双边 marginal 归纳偏置是合理的，
但部署时继续支付每次 forward 的迭代成本；简单减少迭代次数虽然更快，却会把训练好的层替换成另一个
finite operator。一个有条件的演进，是在训练结束后冻结 teacher，用未标注 calibration activation 学习
从输入到 dual potential 的映射，再以预测 dual 和固定的 two-sided entropic c-transform 构造 attention
plan。训练阶段仍保留 Sinkhorn semantics，部署阶段则把在线迭代转成可版本化的离线 compile artifact。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12879:start -->
这条分支没有让 Attention 稀疏，也没有改变其二次复杂度：dense QK score 与 value mixing 仍然存在；
calibration dataset、teacher 的 finite-update convention、coefficient 和 activation distribution 反而成为
layer identity 的一部分。分布漂移会要求重校准，线性 dual map 也可能损失 teacher fidelity；严格 causal
mask 下的 marginal 还需要单独定义。无法摊销 compile、分布不稳或因果约束尚未闭合时，原始 Sinkhorn
仍是 fidelity baseline；不需要双边 marginal 时，row-softmax/dense attention 仍更简单。现有证据只支持
冻结层及受测 vision/text encoder replacement，不能外推为任意 decoder 的通用加速结论。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-12879:end -->

### 稀疏匹配特征需要能消费该布局的 kernel

Dense attention 的另一条演进不是减少参与交互的 token，而是减少 Q/K 用于匹配的 feature。Token sparsity
假设只有少数位置值得读取；feature sparsity 则假设内容路由可以由稀疏 feature code 近似，同时让 Value
aggregation 继续保留被选关系的语义。若只是把 Q/K 置零、仍交给 dense GEMM，算法稀疏不会自动产生 IO
收益；它需要与 sparse-code layout、索引生成和能直接消费该布局的 kernel 联合设计：

```text
dense token × dense feature matching
→ sparse token selection, or sparse Q/K feature coding
→ layout-aware score kernel
→ exact / dense fallback for unsupported shapes
```

这条分支把控制权从 token admission 移到 feature code 与 kernel contract。它可能在长序列、稀疏结构稳定且
专用 kernel 可摊销时降低计算与内存流量，却增加编码、索引、负载不均和碰撞/漏配风险；稀疏关系也不等于
语义上不重要。中短序列、feature 稀疏度不足或 backend 不支持时，dense FlashAttention 仍是更成熟的基线。
现有证据只支持作者模型和实现中的 accuracy/throughput operating point，不能证明 feature sparsity 普遍优于
sequence sparsity。<!-- source-family:SF-2026-ARXIV-2603-22300 -->

### 块内精确、块间近似只对特定算子成立

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22476:start -->
固定窗口或稀疏 support 通过删除跨块边降低复杂度，在路由本来局部且被删关系无关紧要时简单有效；它却无法表达“块内关系必须保持精确，但块间仍需少量全局传播”的算子。对具有稳定 block-local 结构的 resolvent-style attention，一条更窄的路径让每个 local tile 继续执行原始 triangular solve，只把 off-block residue 汇聚到保持顺序的 reduced system，求解后再 lift 回完整位置。Operator owner 冻结 block partition、causal mask、pool/lift 和 reduced-system semantics，runtime 只能执行该冻结分解，不能把它泛化成任意 softmax sparsity。

这种 exact-local / approximate-residual 拆分只有在 block locality 足以摊销 tiling、pool/lift 和 reduced solve 时才减少工作；它增加两个执行分支、block-size 选择、预训练适配和 head-capacity failure。多属性 tracking 超过 heads、routing 变得 diffuse、残差误差或实测 latency 失败时，应回退 dense resolvent、普通 dense Attention 或已验证的 fixed-window/sparse kernel。现有证据只支持论文披露的 resolvent operator、受控 entity tracking、因果任务和 kernel 实验，不证明该分解等价于任意 softmax Attention 或适用于任意预训练 checkpoint。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22476:end -->
<!-- source-family:SF-2026-ARXIV-2605-22476 -->

对几何定义的3D attention，local/remote分工还必须独立于token在memory中的排列：坐标应随token一起置换，由坐标定义邻域与block partition，不能让打包邻接冒充几何邻接。[受限packed-3D算子](https://arxiv.org/html/2610.38694v1#S3)先施coordinate RoPE，再用query-independent归一化权重pool远块，所保是相应logit的线性恒等，不是压缩softmax等于原dense attention；local邻域精确也不使全局精确。N×(N/v)的摘要项在固定v下仍非线性复杂度，summary-center更便宜、短gate亦可相当，不授token-before-pool独占性能优势。原geometry-blind比较仍有VERIFY缺口、memory/latency叙述数字冲突且depth8容量不匹配，因此这里只采用坐标/packing与算子近似边界，不采用通用提速或内存排名，也不借领域应用扩范围。坐标/分块、pool/lift、训练适配与真实layout/kernel及质量回归全费；几何或误差支持不足时，保dense/固定window与已验稀疏算子，不以可重排或局部精确批准无损全局Attention。<!-- source-family:SF-2026-ARXIV-2610-38694 -->

## 本章在知识树中的位置

下面沿概念依赖串起本章，位置机制的实际接入点仍分别是输入、Q/K 或 score，不是一律先修改 embedding。

```text
Embedding + Position
-> X [B,T,d_model]
-> Q/K/V [B,T,d_h]
-> scores [B,T,T]
-> contextual output [B,T,d_h]
-> Multi-Head Attention
-> Transformer Layer
```

本章以单 head 的内容路由为基础，比较了改变连接、归一化、匹配表示与状态更新的条件分支；不在这里展开多 head 组合、完整 Layer 或缓存管理。下一章接手仍未解决的问题：一套 score 几何如何同时承载多种关系？[第15章](15-multi-head-attention.md)会让多个投影子空间并行工作；[第17章](17-transformer-layer.md)再把 Attention 与 MLP、Residual、Normalization 组成完整 Layer。

## 自检问题

1. 逐位置 MLP 为什么不能让 token 读取上下文？
2. Q、K、V 为什么承担不同角色？
3. `[B,T,d_h]` 的 Q/K 为什么生成 `[B,T,T]` scores？
4. `sqrt(d_h)` 缩放解决什么数值问题？
5. Causal mask 与 padding mask 有何区别？
6. 三 token 例子中，为什么第一行权重只能是 `[1,0,0]`？
7. Dense Attention 的二次项来自哪里？
8. FlashAttention 改变了算法语义还是 IO 执行？
9. 为什么逻辑 shape 与物理 layout 必须区分？
10. Self Attention、KV Cache 与 PagedAttention 分别位于哪一层？
11. 只换第三个 token，第二行两个合法分数的差也跟着变了。若 Q/K 没变，应查什么？若分数和权重都没变，输出却变了呢？
12. 精确分块归并、只保留两端、按共享槽汇总，哪一种应重现原来的 `[0.802,0.198]`？另外两种各在哪一步可能丢掉信息？

## 小结

Self Attention 把上下文建模转化为可微分路由：Q/K 决定连接权重，V 承载被读取内容，mask 约束允许的信息流，softmax 将分数变成归一化权重。

它用短依赖路径和规则矩阵计算换来了二次成对计算与运行时状态。理解公式、shape 和小例子后，后续 MHA、KV Cache 与推理系统才有稳定起点。

单头为位置 `2` 得到的是一份混合结果。[Ch15 Multi-Head Attention](./15-multi-head-attention.md)会让同一个位置上的不同投影独立分配权重，再将结果合回 `d_model`，供后续逐位置计算使用。

## Review notes

**Source evidence boundary**

- `SF-2026-ARXIV-2606-21848` — primary `arXiv:2606.21848v1`；exact-v1 URL=`https://arxiv.org/html/2606.21848v1`；Method=`https://arxiv.org/html/2606.21848v1 — §2 Method; §3 Value-only Cache in Autoregressive Inference`；Evaluation=`https://arxiv.org/html/2606.21848v1 — §5 Experiments`；Non-proof=`https://arxiv.org/html/2606.21848v1 — §2.2 equivalence conditions; §6 Limitations`。

- `SF-2025-ARXIV-2507-05147` — Tesla，Daily2025-07-09窗July8；R94 exact-v1II～IV.1～3通用random/MNIST范围复用，2+1+3=6，仅逐行logistic→非对称零温sign联想读出深入，不采科学例。保joint/energy不兼容与parallel周期边界、α2随机条件/高load盆退、有限norm近似/全费；不采通用Attention或LLM保证，未核实现复现。PRE/SAVE/完整自读/同solePOST后到。

- Daily2025-07-12 / K2-A，2+2+2=6；writer消费same sole R33实际必要原证，具体forward归一与互norm LR之外，更新后按当前max-logit重新缩放Q/K投影差额深入；§13完整稿/R42 PRE通过。正文保局部条件、关键反侧和全部费用，未核实现/复现；actualPOST只以后到本日REVIEW为准。

- `SF-2025-ARXIV-2507-07814` — Daily2025-07-12；exact-v1 §2.2–5/Thm3/Cor1/T1–2，2+1+2=5，仅分布Jacobian界gap局部深入。保输入/投影依赖、ViT/CIFAR/V100与clean/攻击反退；未核实现/复现，PRE/SAVE/自读/POST只以后到实际层为准。

- `SF-2025-ARXIV-2507-02754` — Lovelace，Daily2025-07-05；exact-v1§4/6–9必要，2+1+2=5，仅pair读取→高阶关系与执行成本差额；2019算子非本次首创，保512×32/GQA64/每四层、active/total异同、1B反退/固定tokens非FLOPs与三点拟合，全费；不采生产520TFLOPs、普适scaling或exact替换，未核实现复现。same sole完整PRE通过后实际SAVE，实际POST以本日REVIEW后到事实为准。

- `SF-2025-ARXIV-2512-15002`；Daily2025-12-19补Dec18；2+2+2=6，exact-v1§2/4/5.1/6/7及E3/F/H1/I2必要理论/器件边界§27；仅共享conductance/context编程和消费者分责gap深入，保convexLagrangian/局部fixedpoint、SPICE/XOR与362param8bitparity52heldout/JAX模拟、opamp10tau估算/线容与O(NvNh)面积及编程ADC全费；不授真实芯片/LLMbench/所有数字实现N²materialize。未核代码或复现，完整PRE/SAVE/自读/actualPOST据本日。

- `SF-2025-ARXIV-2512-15088` — Daily2025-12-19补Dec18；exact-v1§3/4.1–4.2/T1–3，旧§5边界复用，2+1+2=5，仅路径signature交互轴具体gap深入；保3000/1000模拟、100–1500长/三run、stride与N增长及全费用，不采金融/电池成果/LLM优势。未核代码/复现；PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-09530` — Daily2025-12-12补Dec11；2+1+2=5/R22，R94 exact-v1 §3.1定义/实验设置/4.1–4.3/T4.1–4.4/limits标准必要。唯一Ch14label预设transport几何-vlearned attention训练/消费的有限替代gap局部深化；保2feature/100重复/不同容量epoch、MacBookProIntel/R4.2.2、dummy敏感/pointwise反侧及全费，不采科学/临床或通用Transformer替代结论。未核实现复现，PRE/SAVE/完整自读/sole POST据本日。

- `SF-2025-ARXIV-2511-11571` — Maxwell，Daily2025-11-18补Nov17；FlashMoBA exact-v1 §2–5/7/T1–6/A SNR/B keyconv/C Alg1–5必要，2+2+2=6，仅块均值路由signal/粒度与所读K、物理tile分责gap深入，原P/联合日/current复用。保独立/CLT/pairwise非topk保证、keyconv同改attention与路由、causal/shape/softmaxstats recipe未闭、真实表格/正文差额与任务反退、全选择仍二次/全费；不采普遍最优/无损、14.7x全model或生产SLO。未核全图像素/后版/源码或GPU复现；全文PRE/SAVE/fullselfread/soleactualPOST只以后到canonical真实层计。

- `SF-2025-ARXIV-2511-14691` — Cicero，Daily2025-11-20补Nov19BJT；Attention via Synaptic Plasticity/S2TDPT exact-v1/旧FIRST窄P/R6日界，current200/2作者唯一v1Nov18 17:28:29UTC/21pages5figures3tables。§367正式必要前2+2+2=6→§368 S2.1–3排figure→§369另S2.4/S3.1/S4/5/A1.2，sole R535标准与count/offset/能量-hardware反侧通过。仅count→latency→有符号指数/offset→binaryV完整核消费者gap深入，非任意dotproduct等价/真实因果；同count不同activefeature反例、Δt0负支/因果标签倒用保，逐项有界非rowsum/AV有界。按核全幅offset>A且offset+A<1仅保守充分非唯一必要，§368/369已依R535窄修，不追造先验。Eq22无wold累计项、不补physical reset；GPUquantbackprop/真实器件未来，N²逻辑连接和fusedtiled现路线保。45nm MAC46pJ/AC.9原值不改，Eq29 SSA项缺系数不私补，0.49mJ/88.47等仅作者算术估计非测功；CIFAR10/10050ktrain10ktest32²/B64/64patch/4-384/9.32M/4steps，94.35/78.08弱ANN96.73/81.02与Spikingformer95.61/79.09/2025Spiking96.32/79.69，非受控核消融。HWprecision/epoch-optimizer/surrogate/bits/seedCI/全wall与A-tau-offset-s-Vth绑定ND，GradCAM/SFR未像素核/不因果。全编码QKV/膜-state/count-exp/AV/训练与实际memory-power质量回归及physical编程校准reset外围费，原softmax/已验spike/保feature核退路保；未器件/源码或复现，不授生物同一性/LLM普效/实测省能。PRE/SAVE/fullselfread/sole实际POST仅真实后到。

- `SF-2025-ARXIV-2511-11553` — Daily2025-11-18补Nov17；exact-v1 §2/Assumption1/§4–8必要，2+1+3=6，内容动力学多稳态gap与稳定判据反侧加深。仅球面固定单头ODE的共识/二分局部例及条件分责；独立复算n=2,d=2,Q=K=I,V=diag(1,.5)切向Jacobian，不采原Eq9通用iff/全局吸引域、聚类解析稳定或训练结论。未核实现/图像素或复现；实际PRE/SAVE/fullselfread/同sole磁盘POST以后到本日canonical为准。

- `SF-2026-ARXIV-2610-42147` — Daily2026-11-03，2+2+3=7；仅 immutable bucket/flat-tree index 搜索与训练、读取分工；保 Tree 长窗退化/native-only-flat/线性KV及全部费用。 Source已独核、R53 actualowner通过，root原双锚lease后SAVE；作者完整新增/直接双侧/本人note自读，待sole reader唯一actualPOST，不预DAY；未核代码或复现。

- `SF-2026-ARXIV-2610-38694` — Daily2026-10-31/Oct30，1+2+2=5；root R41实际读exact-v1采用核心/评价/直接反侧与本窗版本/notice，作者复用有效必要。仅actualowner所述差额深入，原分/旧分支与条件费用保留，未核实现/复现，不授全局质量/性能/SLO。root窄授后真实SAVE，作者完整新增/直接双侧/本人note自读后交一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2606-22406` — Daily2026-06-24补Jun23；exact-v1 §3–6必要；只query方向与实际mass分责，保fresh Gaussian/球面目标、不同密度条件、Cor1索引冲突不抄、有限预算与全费，不签完整SGA定理。2+1+2=5，小gap必要采用深入。未核代码/复现；root R25独立必要Source/实际owner/PRE通过，actualPOST只据本日canonical后到层，不授DAY。

- `SF-2026-ARXIV-2606-20547` — Daily2026-06-20补Jun19；[exact-v1](https://arxiv.org/html/2606.20547v1) §2/2.7–2.8、§5/7必要，原2+1+3=6，非交换群token输入/输出gap深入。仅共同leftaction相对量不变/输出协变，非Ad度量要求；保chart/cocycle非物理truth、constantstep指标不可辨识和全pair/训练费用，不授LLM/任意directed或全域数值保证。唯一reader§168完整稿/note PRE通过，root授本单段/注窄位；已保存待实际自读/独立POST，未核代码或复现，不授DAY。

- `SF-2026-ARXIV-2606-20005` — Jun20补Jun19；v1 §3–6/Eq5–12/Alg1–3/F6–13/T1必要见独核§144，原2+1+2=5，coupled-softmax归约具体gap深入。只省quadratic概率activation，保逐行/QK/gradient/split状态、方向/mask/occupancy与noncausal反慢，不授通用activation、gradient已复现或全训练43倍；未核代码/复现，PRE/SAVE/POST以后到为准。

- `SF-2025-ARXIV-2510-04567` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，直接采用root R477唯一exact-v1 S3/S4.1–4.3/T2–6/A1.1/T7/B1/B3/D必要，不第二Methods。仅训练过的support/query角色与更新类原型的固定宽度接口；保全图query可见性不等严格inductive、LN affine/非线性、低维投影矛盾、Computer/Photo预训练暴露与Pubmed/Citeseer/Cora等反退。LLM-free/tuning-free不免预训练、PCA/图聚合/支持选择与完整在线费用，不授语义对齐、全任务SOTA或净速；未核全部baseline/超参/图像素/代码或复现，PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-06377` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06377v1)，2+2+2=6，作者A49唯一必要S2–5/S7/B/C完整Alg1/H完整Alg2，Jason R64限定采用/直接印式反侧通过。仅typedcell/有向关系支集与采样/监督资格；保S3.2 binarymultiply不排除、C parenttimeguard/整row超L未闭非指控真实实现、selflabel去除70.1→53.8/R²−5.5、targetval选点/buyer-seller不分与T4去full更优，全8A100/BF16/每target制备训练费。不采完整maskrecipe/严格无泄漏/通用schema能力，未核全表图/代码/复现；整体PRE/SAVE/selfread/solePOST仅实际后到，不预签。

- `SF-2025-ARXIV-2510-04304` — Arendt，Daily2025-10-08补Oct07；原7，直接采用root R459唯一exact-v1 PDF p1–8/附录与p3/p8公式像素核，不第二Methods。只位移/速度二阶传播、周期FFT和有限solver成本的替代mixer；保零初态恒零、可达性/L2到sup/乘法封闭证明缺口、初速度/readout/causalization未披与damping非保能，不采通用逼近/任意步长稳定或WikiText因果LM资格。唯一表seq1024/A4500 PPL18.52→18.49/time480→335ms/mem12.1→9.1GB缺batch/precision/完整matched训练，不授普遍更优；全部solver/FFT/训练选参与回归费保。HTML错误页仅访问失败角色，未核其余图像素/代码或复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-04548` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R197 exact-v1 S2–6/B/E1/E2/E4/F/G必要，不第二Methods。仅低秩Gaussian任务/有限prompt统计与训练人口/极限顺序差额；保linear无softmax、特定初始化/全局W与因子优化有别、TM/ID/isotropic OD、replica非rigorous、E5常g反例、D/L与zero-pad归一/未明tau及全费，不授通用精确ICL/最佳课程/已验recipe。未核全部replica推导/代码/训练或性能复现；PRE/SAVE/POST仅本日canonical真实后到层。 R211唯一actualPOST/I51已通过，指定窄位生效释放；本尾仅正常同步本人既成态，不改正文/他态或授DAY。

- `SF-2025-ARXIV-2510-05688` — Cicero，Daily2025-10-09补Oct08BJT；[vAttention exact-v1](https://arxiv.org/html/2510.05688v1)R90唯一首必要§3–6/Alg1–2/T1–2/A2/A5A6/C/D1–4/E1一次复用，2+2+2=6，精算并集/补集采样与证书消费差额深入。保CLT/plugin/固定向量方向、实际denominatorrelaxation非fullSDPA、dense反退/hostKV与全费，不采逐headstep严格证书/整网无损或E2E倍率。未核图像素/代码/CUDA或复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-03605` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R55互斥首次exact-v1 §3–6/A1–8/B必要，不第二Methods。仅有限线性ICL的prompt内估计递推/训练算子与经验协方差/迭代预算联合验收；保步长发散、非对称Frob/谱、有限m零上界与混合矩反例、初始化/训练CoT和全费，不授自然语言CoT律、最优难题配比或完整recipe。未核图像素/代码或复现；root R58 actualowner/原稿整体PRE直接窄授，作者真实SAVE/fullselfread后root R60唯一actualPOST通过，指定窄位释放；仅同步既成状态，不预DAY。

- `SF-2025-ARXIV-2510-00365`：Daily2025-10-03补Oct02；[Query-only exact-v1](https://arxiv.org/html/2510.00365v1#S5)，2+1+3=6/具体读取接口gap深入。只learned pair scorer/有标签support适应与权重保持分责；保Eq6未归一、当前label入buffer/排重未闭、backward task支持、单query非天然二次、三seed局部/不同support与末层rank相关、全训练/存储/评分费。不采global optimum/MAML等价/无遗忘或通用净速；未核像素/代码或复现。R8日门/原分复用；root R42必要/actualowner/整体PRE与本次窄授通过，已真实SAVE/fullselfread；root R44唯一实际POST通过，指定窄位释放。仅行政同步既成，不预DAY。

- `SF-2025-ARXIV-2510-01643` — Hilbert，Daily2025-10-04补Oct03；Support Basis exact-v1 §1/3/Alg1/B2/C3/D2–4/I1/I5/K及M说明必要，2+1+2=5，只disjoint-score support/exp基准1修正/共同归一的具体gap深入。保signed Eq44反例、独立性/阈值与精算密度、degree/rank/正分母、M3合成/另模型质量分账与全费用；不采完整subquadratic theorem/无假设误差率、全模型无损/净速。未核其余全proof/代码/全部图像素/复现；PRE/POST只同步唯一reader实际记录。

- `SF-2025-ARXIV-2510-01450` — Hilbert，Daily2025-10-04补Oct03；LLA exact-v1 §2.2/2.3/3–5/Alg1/AppC/Alg2/E.2必要，2+2+2=6，query局部intercept/signed/KV与ridge重标定差额深入。保matrix-free仍多pass/有限CG、印式与项目有理数反例、受控数据/选择后超参和全部求解/训练费；不授minimax rate、fixed-ridge齐次、完整kernel recipe、LLM/生产SLO。未核A/B全部证明、code/图像素或复现；实际PRE/POST只按唯一reader发生记录同步。

- `SF-2026-ARXIV-2606-11585` — supp_jun12，Daily2026-06-12补Jun11；exact-v1§2/3/4与局部Limit/AppA必要，2+1+2=5，phase hidden/identity phasor value-path差额深入，非12059等衡蓝图。保fixed-A局部解释、raw-angle FFN非严格torus、width/phase算力不匹配、mean/variance/小模型反退、无速度优势和全费；不授全局同步/能量下降或部署收益。root§29必要/actualowner/原两段PRE通过授signed归一后窄位，作者真实保存并完整自读后，root唯一§30实际POST通过/窄位释放；本注仅同步既成事实，不授DAY。未核实现/复现。

- `SF-2026-ARXIV-2606-12059` — supp_jun12，Daily2026-06-12补Jun11；exact-v1§2/3 Theorem2与证明/4.1–4.4/5必要，2+1+2=5，fixed-anchor球面等衡算子缺口深入。仅非零驱力/非反极点的理想flow，正coupling仍可相消，有限窗口与LM反退、高维硬件/能耗未成立及数字前后端全费近文；不采训练后概率界或softmax exact保证。root§22必要/actualowner/原两段PRE通过授唯一窄位；作者真实保存并完整自读后，root唯一§25实际POST通过/窄位释放；本注仅同步事实，不授DAY。未核实现/复现。

- `SF-2025-ARXIV-2509-21936` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1](https://arxiv.org/html/2509.21936v1)§3–5/Prop4.1–4.4/Cor4.1–4.3、A.1/A.2.1/A.2.7/D.1–2有限必要作者62→Einstein57一次实际采用，原2+1+2=5。只posterior匹配/长度归一的统计边界与population/有限N/优化分验；保高维Gaussian/单位置/无learnablequery/M与特定1+χ对照、ν0归一核非唯一、Eq12 o(1)余项权限及不采leadingconstant、replica非严格/test选reg/teacher-informed初态/全部MC搜索训练费，不授全LLM最优或净速。未核全C推导/全部图像素/实现或复现。作者65原三项已获Einstein59整体PRE通过，root本轮明确新窄授后已按原技术稿真实保存；Einstein66本项soleactualPOST已实际通过，指定正文/本人注位生效释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-10944` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10944v1)§2–5/B/D–F/I1–I3由jun11_review§34首备，作者实际采用/读actualCh14，2+2+3=7。只weighted geometric summary的prefix query-before-update接口，保norm/value/prob、后续KV、固定s/每题选点、核非全模型/一次计时与压缩全费，不授exact/普遍服务保证。未核代码/复现；reader§38唯一PRE通过、root窄授后作者真实保存，reader§41唯一实际POST通过，窄位释放；不预签日级。

- `SF-2026-ARXIV-2606-08105` — Daily2026-06-10补Jun09；5分；exact-v1 §2–6，只value/update norm与output-rank联合诊断和register分工，保ViT/三seed probe、非全部LLM/唯一因果，不采公共平移必降variance或后版global pathway。jun10_review必要/actual owner与原稿一次采用核通过，root仅授指定完整相邻窄位；作者已按稿真实保存，待唯一非作者实际POST。未核代码/像素/设备复现，不代表日级验收。

- `SF-2025-ARXIV-2509-20503` — Socrates，Daily2025-09-27补Sep26；[Myosotis exact-v1](https://arxiv.org/html/2509.20503v1) S3–5与必要求解/复杂度/直接配置控制，2+1+2=5。作者21→Helmholtz R20一次有限必要采用通过；仅tree-sparse系统/dense inverse的结构先验与上下消元接口，保fixedblock/平衡树/资源与可逆pivot、sign/rhs记号未闭不拼recipe、任务/布局混杂与LRA反退及全费用。非exactsoftmax、causal LM或实测GPU加速，未核实现/全部像素或复现。作者34原三项经R33整体纯PRE，root本轮fresh独立新窄授；作者44原稿真实保存并完整自读新增/直接两侧binding及本人注，Helmholtz R39唯一actualPOST通过，I7生效/指定窄位即时释放；本尾仅行政同步既成，不第三Source/PRE/POST。

- `SF-2025-ARXIV-2509-16931` — Socrates，Daily2025-09-24补Sep23；exact-v1 S2.1–2.6/E1–23、S3.1–3.4/T1及S4有限必要作者86→Helmholtz101一次采用，原2+1+2=5。只请求条件化codebook→离线RQ-ID lookup/fusion的近似读取接口；保teacher非truth、E18负KL与E20/22缺log不补可执行recipe、完整bundle而非teacher单独收益、线上无分流n/CI/latency与曝光选择混杂及全部制备/刷新/训练/运行费。不采无损attention/CTR-CVR-GMV因果或全服务O(1)，未核图像素/源码/线上复现。作者131原三项/Helmholtz R151整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R187唯一actualPOST已实际通过，I26生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-01923` — Daily2026-06-03补Jun02自然日；exact-v1必要Source、完整actual-owner/PRE及日期准入见本日SUP_MODEL_B4_20261024与SUP_NEXT_REVIEW_20261024。只落实已独核通过的受限机制及主要反侧，未核代码或复现；root实际读取完整直接两侧后按批准稿保存，非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2025-ARXIV-2509-15958` — Singer，Daily2025-09-23补Sep22；[Localmax exact-v1](https://arxiv.org/html/2509.15958v1)§2/3必要几何、§5拟采证明、§6矩阵/APS基础与§7限制，2+1+2=5/近maxstrip与状态极限差额局部深入。A145/R98必要通过，仅行归一均匀邻域/正残差、hull-only与固定/消失阈值分责；保SPD/fixedA/有限n-d、Eq4索引冲突、不对称HK、Sublemma5.1静止±1反例/ambientball范数印误及全部score/选择/迭代费，不采一般个体收敛、真实Transformer/语言质量、完整maskrecipe或净SLO。未核§4全proof/§6细分/图像素/代码或复现；A152原三项经R102纯PRE及root本轮fresh独立新窄授后按原技术稿真实保存，完整新增/直接两侧/binding及本人注自读、限定检查后，Sartre R105本项唯一actualPOST通过，I18生效且指定窄位释放；本尾仅同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-16058` — Singer，Daily2025-09-23补Sep22；[ASAC exact-v1](https://arxiv.org/html/2509.16058v1)§3–7/Eq1–5/T1–2、A/C/D必要域，2+1+2=5/完整QK后score量化重构残差差额深入。A132/R91必要通过，A136收窄KS为未披输入下条件反例；仅训练score接口，保温度/架构与pretrained起点混杂、伪码EMA/返回/梯度未闭、TaskID/FGSM/单seed与GLUE反侧及全费，不采大LLM/人类认知、KV压缩或资源省量。未核B全背景/曲线像素、代码或复现；A138原三项经R94纯PRE及root本轮fresh独立新窄授后按原技术稿真实保存，完整新增/直接两侧/binding及本人注自读、限定检查后，Sartre R96本项唯一actualPOST通过，I17生效且指定窄位释放；本尾仅同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2610-24441` — Daily2026-10-21窗Oct20；exact-v1 §3–5/7–8必要构造/评价，2+1+2=5；只共享低维投影下条件kernel/存在性与训练可达分责，保支持噪声假设、toy相关非唯一机制与全费。未核代码/复现。root ROOT-C20-PRE必要Source/actualowner/完整PRE原样通过，root既授05176完整第二段后/TD07333前原单段+本人注；作者已保存批准稿，待完整邻接自读与唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer ROOT-C20-POST 已实际核完整新增/完整直接两侧/本人注并通过actualPOST，本指定窄位已生效释放；前述待POST为历史过程，本句仅行政同步既成事实，不第三核或授DAY。

- `SF-2026-ARXIV-2605-29157` — Daily2026-05-30补May29，2+2+3=7；exact-v1 §2/3/Eq3–18/Alg1/§4/T1–4/§5/App8/11/12必要Source及反侧见本日SUP A18。仅softmax KVcov×learnedprobe替query solve，signed非概率、CG旧保证不继承；保optimizer/分项反退和单kernel/全模型费用分层，不采rho*正交无贡献或普遍Muon必要，未核实现/复现。reader R28日期/R34 Source/owner/逐字PRE通过，root授本单段+本人注，作者实际保存后，指定非writer reader R37已真实完整新增/直接两侧/本人注POST通过，窄位生效释放；本次仅行政同步既成事实，不重复Source/POST。

- `SF-2026-ARXIV-2605-30229` — Daily2026-05-30补May29，2+1+3=6，特殊核maximizer与条件/边际的具体资格深入。exact-v1 §2–7/例4–6/B1–3/F2与F3必要构造，保不旋转子空间/非负distancebias退化、非flow必达/非实模型通则；不采一般Dirac化/全部metastability定理，未核代码/复现。reader R12日期/R23 Source/owner/逐字PRE通过，root授本单段及本人注，作者保存后唯一非writer reader R25已实际读完整新增/完整直接两侧/本人注，真实POST通过，窄位释放；仅行政同步，不预DAY。

- `SF-2026-ARXIV-2605-14913` — Daily2026-05-16补May15；[exactv1](https://arxiv.org/html/2605.14913v1)§3/Eq2–11/§4/T1–3/§5，2+1+2=5。仅归一gather/原聚合K寻址与V槽间交互差额；保单pass非EM/对象认证、固定M条件、baseline来源和无seedCI/墙钟、FLOPs反侧、跨对象纹理误路由及全费。必要Source、日期、具体owner及本文段经独立复核；未核实现/复现。

- `SF-2026-ARXIV-2605-07463` — Daily2026-05-12补May11，Hölder exact-v1必要§3/4定理构造/5/6/B5，2+1+3=6。只采quantize/contextID/deepvalue map分责；保有界Hölder/固定width/α∈(0,1]及d0>2α、界未紧/维度指数、非训练可达与Norm/激活不迁移，费用/旧配方保留。未核全proof/代码/复现，reader Source/actual owner/逐字PRE通过，root窄授后保存，actual非writer POST待执行。 截至本轮后续有效结论：本项独立reader已实际完整新增/直接两侧/本人注非writer POST通过，root已接纳并释放指定窄位；此前“待”仅过程时态，本次纯行政同步、不重Source/正文、不预授DAY。

- `SF-2026-ARXIV-2605-07333` — Daily2026-05-12补May11，ICTD exact-v1必要§2.2/3–6/8/F5/F6，2+2+3=7。只采构造value memory/时移TD；保固定MRP/遍历/逐state对角条件、特定参数初始化等价、极限次序与toy/sparsemask反侧，全部context/层/预训费用。未核全proof/代码/复现，reader Source/actual owner/逐字PRE通过，root窄授后保存，actual非writer POST待执行。 截至本轮后续有效结论：本项独立reader已实际完整新增/直接两侧/本人注非writer POST通过，root已接纳并释放指定窄位；此前“待”仅过程时态，本次纯行政同步、不重Source/正文、不预授DAY。

- `SF-2026-ARXIV-2605-01711` — Daily2026-05-06补May05；[exact-v1](https://arxiv.org/html/2605.01711v1)，2+2+2=6。必要方法/条件、直接对照与反侧见本日SUP A6；只采A7指定受限命题，不授普遍能力/稳定/性能保证，全部测量与准备费用保留。root实际必要Source/具体owner及逐字PRE通过，授本单段及本人注窄位；作者已保存并实际self-read；root非writer实际完整正文/两侧/本人注POST通过，指定窄lease释放；仅同步既成事实，不授DAY；未核代码、全部附件或复现。

- `SF-2026-ARXIV-2604-04384` — Daily2026-04-08补Apr07自然日；[exact-v1](https://arxiv.org/html/2604.04384v1) §2–5/T1–2/Prop4.1+A必要条件，2+1+2=5，weight bilinear与input/RoPE rowcenterlogits谱对象差额深化。Bothu/v delocalization/nuclear-tail、v-only与variance不足、rowL1/未测value、多层和PPL及全谱分析费近文；非无损压缩recipe，保dense/已验互补路径。supp_apr08_reader实际Source/date/owner/完整局部与逐字PRE通过/root授窄锁，actual新body/完整旧邻接POST通过，本注同步后待非writer实际读回；非DAY、实现或复现。

- `SF-2026-ARXIV-2604-01683` — Daily2026-04-04补Apr3；[Coupled QK exact-v1](https://arxiv.org/html/2604.01683v1)必要§2–3.5/5及A/B/C，2+1+2=5，具体评分前同token coupling缺口深入。只v1联合更新/局部token vswallclock与反侧，不用v2 invertible、Hamiltonian/symplectic守恒或通用收益。supp_apr04_reader actual必要Source/Ch14逐字PRE通过，root授两body/本人注窄锁，作者实写/邻接顺读；supp_apr04_reader已实际新增两body/完整局部邻接/本人note nonwriterPOST通过，作者状态同步实读，窄锁释放；未核实现/复现。

- `SF-2026-ARXIV-2601-15380` — Daily `2026-01-24`补查；[GOAT exact-v1](https://arxiv.org/html/2601.15380v1) §3–4/Eq11–24/Algorithm1、§6 C4/Passkey 与 Appendix G必要配置。2+2+3=7，只采用正prior/同支集的行独立KL解释及有限log-prior→QK保留子空间→一次标准SDPA；content容量让渡、预处理成本、有限训练/长度与sink因果权限近文。root实际必要原源/owner PRE通过授两段窄锁；作者已顺读正文/完整邻接与自身末注，root非作者实际正文272/274、完整253–294邻接与自身末注584 POST通过，窄锁释放，非日级Gate。未运行代码/复现实验，不采用所有Attention不完整、通用长度保证或零开销。

- `SF-2025-DEEPSEEK-V32-EXP` — Daily `2025-09-30`；上述固定六页报告§1～3、Eq1～4及Appendix A。采用cheap selector的训练/梯度分责与核心读取复杂度，保留indexer二次开销、训练预算与质量反侧；官贴确认发布时间，commit仅固定正文身份。未核代码、未复现，不采用成本曲线为生产SLO。

- `SF-2026-ARXIV-2602-17898` — Daily `2026-02-24`；[exact-v1](https://arxiv.org/html/2602.17898v1) §2.1/§2.4 Theorem2.2/Appendix D。2+1+2=5，固定final h/同w/convex scalar readout相对mean PCC的实际边界差额深入；R_s最大半径/Rtilde RMS与非零sigma0条件明示，不授整网或LLM能力上限，改encoder/head即改比较对象。root 必要源/actual owner PRE 通过授一段窄锁；作者实际正文与完整邻接写后顺读，root 非作者实际正文/完整邻接/自身末注 POST 通过，窄锁释放。未运行artifact或复现，非日级 Gate。

- `SF-2026-ARXIV-2602-10410` — Daily `2026-02-13`；[SF-2026-ARXIV-2602-10410 exact-v1](https://arxiv.org/html/2602.10410v1) §2/§4/§5及必要setup；key-key三角solve先于softmax读取、signed有效系数、非零≠conditioning、维度/记号披露限制。2+1+2=5，具体owner差额深入；root必要原源与actual owner PRE通过授窄锁；实际正文/邻接已由root非作者POST通过，未授日级。未运行代码/复现。

- `SF-2026-ARXIV-2602-05006` — Daily `2026-02-07`；[QKNorm Lp exact-v1](https://arxiv.org/html/2602.05006v1) §2.2/Eqs12–16、§3–5。2+1+2=5，因具体尺度知识缺口深入受影响方法/小模型对照与关键反侧；现 temperature/score-family 缺输入形状诱导的 pair-specific scale，针对这一差额补一段。方向不变而有效尺度变化，不采 feature selection、通用稳定/泛化或生产速度；root实际必要源→owner写前与正文/相邻衔接POST通过，未运行或复现。

- `SF-2026-ARXIV-2602-05230` — Daily `2026-02-07`；[ZeroS exact-v1](https://arxiv.org/html/2602.05230v1) §3径向残差/角向及prefix reduction、§4 MAD/MQAR与限制。2+2+2=6，具体signed operator缺口深入；不采乘后零和、所有affine组合可达、通用稳定或生产速度保证。必要源及owner由root实际写前核通过；本段/邻接及末注root实际非作者POST通过，未运行代码或复现。

- [Attention retrieval capacity v1](https://arxiv.org/html/2609.37879v1) §2–4；Daily 2026-09-30。只采用 mass/Value/direction 与不同删除干预的边界；有限模型和长上下文诊断不证明事实容量或端到端加速，未复现实验。

- `SF-2026-ARXIV-2604-15529` — [LACE v1](https://arxiv.org/html/2604.15529v1)：§3–4、必要 E.1/F.1 支持同请求 cross-thread routing 分支、相关性与 microbenchmark 成本边界；横向时间 mask 未明示，不采用无泄漏保证。root 已完成必要 source→owner 窄采用核，root已顺读实际正文及相邻衔接，非作者写后通过。

本轮 Review 在已有 content-dependent routing 与 FlashAttention 边界上补齐统一 shape 和三 token 演算。Multi-Head Attention、完整 Layer 与 KV Cache 分别保留给第15、17、19章，不在本章混写。

Primary-source 校验入口：

- Ashish Vaswani et al., "Attention Is All You Need", 2017: https://arxiv.org/abs/1706.03762
- Tri Dao et al., "FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness", 2022: https://arxiv.org/abs/2205.14135

### Daily Books delta trace（2026-05—08）

<!-- daily-books-trace:SF-2026-ARXIV-2605-04061:start -->
- `SF-2026-ARXIV-2605-04061` — Daily `2026-05-07`；primary `arXiv:2605.04061v1`；Books review `books-review:SF-2026-ARXIV-2605-04061`。

  **已吸收的语义增量：** 区分 hidden state 的线性可解码性与对输出的必要/充分因果控制，并以单点、多点干预和行为验证构成诊断阶梯；结论仅限论文测试的小模型、受控 ICL 任务和样本规模。
<!-- daily-books-trace:SF-2026-ARXIV-2605-04061:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21848:start -->
- `SF-2026-ARXIV-2606-21848` — 原Daily2026-06-21 trace仅保provenance，不作公开日期或已采用正文的证据；本轮Daily2026-06-24补Jun23实际采用于Q/K/V坐标段后。exact-v1 §2–5/Limitations/B必要，2+2+2=6；仅value-routing架构替代，保多head子空间、位置接口未闭、从头小语料/任务反退与全费，不采通用冗余或无损50%。未核代码/复现；root R13必要Source/PRE通过，actualPOST以后到canonical为准，不授日级完成。

  **已吸收的语义增量：** 把 query-key 路由改为 query-value 路由，并在 inference 预乘 query factor，只保存 value representation；QVV(3) 保持投影矩阵数同时移除 key cache。
<!-- daily-books-trace:SF-2026-ARXIV-2606-21848:end -->

- `SF-2026-ARXIV-2602-09297` — Daily `2026-02-12`；[Laplacian Mechanism exact-v1](https://arxiv.org/html/2602.09297v1) §2.1–2.3、§3、§4.7/5–6/8。2+1+3=6，具体读取接口缺口深入，仅采用 PV/V−PV 混合与 signed output projection；不授方差单调、NTC 普适/语言因果或无算力成本，局部任务反退邻近。root 必要 source→owner 写前核通过授窄锁；root 已实际核两段、邻接及本末注，非作者 POST 通过，窄锁释放。未运行代码/复现，非日级 Gate。

- `SF-2026-ARXIV-2602-11139` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.11139v1) §3/7/8必要接口、配对消融与直接反侧。2+1+2=5，per-coordinate length×query scale具体差额深入；base无符号/单调保证、prior与最终训练预算混杂、tabular toy及额外MLP/校准成本保留，不授LLM长窗或数值稳定。current v2仅定点核同采用接口不变，不授其他修订全核；root必要原源/owner PRE通过，实际正文/邻接与末注已经root非作者实际POST通过，窄锁释放，未运行代码/复现，不授日级。

- `SF-2026-ARXIV-2602-15556` — Daily `2026-02-19`；[exact-v1](https://arxiv.org/html/2602.15556v1) §3–4与必要指令mass反例；2+1+2=5，interlayer delta视觉增强/sys logit补偿深入，subtract logit非mass守恒保证；有限VLM/系数退化/表值差异/费用保留。root 必要源/actual owner PRE 通过并授窄锁；作者正文/完整邻接已顺读，root 非作者正文/完整邻接及末注 POST 通过，窄锁已释放。未核实现/复现，非日级 Gate。

- `SF-2026-ARXIV-2602-12675` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12675v1) 必要机制、关键对照与直接限制；2+1+2=5，实际 owner 差额定点深入。仅采用正文条件分支，不授普遍性能/正确性或终端证明；root 必要原源/owner PRE通过并授窄锁，作者正文/完整邻接已顺读，root非作者实际正文/完整邻接/末注POST通过，窄锁释放；未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-23057` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23057v1) §3–5/Limitations必要接口，2+1+2=5；fresh非旧作者独核prepared原证/actual owner，centered query gate与EMA均匀分量差额。总量/负权重/no-op与mask/EMA身份限制近文，不采用per-query probability/entropy宣传，不推未核实现错误。root授Ch14窄ownership；作者实际正文/完整邻接顺读，root非作者实际正文、完整邻接及自身末注POST通过，窄锁释放，未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-11534` — Daily `2026-02-14`补查；[Krause exact-v1](https://arxiv.org/html/2602.11534v1) §4–6，2+1+2=5，learned Q/K 的 W 候选→RBF/top-k/局部归一化及真实建邻费用差额深入。只采用有条件 interaction support，mask 不授稀疏 kernel/线性端到端；LLM 全局 attention+shortcut、MNLI Macro-F1 反退/MMLU 持平，不迁移 vision/H100 收益或授全 collapse 定理。root/reviewer必要Source及actual owner/完整邻接PRE通过，root授两段+本末注窄锁；作者已写并顺读完整邻接，review_20260214已实际独核新正文、完整邻接与本末注，非作者actual POST通过，root释放窄锁，不授DAY。未核artifact/复现。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2602-12271` — Daily `2026-02-14`补查；[MonarchRT exact-v1](https://arxiv.org/html/2602.12271v1) §2–5/7、T1–8，2+2+2=6。仅采用structured sparse因子→dense近似、video布局与tiling/训练验收；S=0 exact、tile数/finite优化单调、trained与trainingfree人口隔离，B200慢/RTX720pKV OOM/compile16FPS与全费用回退近采用包/正文。非作者必要Source与actual逐字PRE通过、root授单段/本人note窄锁；作者写后完整邻接/自身note已顺读，reviewer非writer actualPOST通过，root释放窄锁，不授DAY。未核artifact/复现，不授实时全SLO。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2603-08982` — Daily `2026-03-12`补查；[SVG-EAR exact-v1](https://arxiv.org/html/2603.08982v1) §4–6/Eq1–8/Table1，必要§7/8/10。2+1+2=5，exact/centroid共同normalizer+count与errorproxy gap深入；不采完整定理常数/伪码、最优路由或dense等价，EAR/Turbo质量预算与聚类/probe/核费用近文。Source/date/actual owner/逐字PRE经mar12_independent_continue独核通过，root授本单段/本人注窄锁；未核实现/复现，root非writer实际正文、完整邻接及本人末注actualPOST通过，锁释放，不授DAY。

- `SF-2026-ARXIV-2603-15923` — [v1 PDF](https://arxiv.org/pdf/2603.15923v1)§2–5、Assumptions1–3/Theorems1–2及Appendix E观测接口。仅有限样本/非正交表示/干扰context的受限学习边界；trigger外给、三步更新、固定随机embedding与多步尺度变化保留。不采任意LLM容量律、所有算法下界、精确参数最优或生产成本；未核代码/复现，HTML封面与PDF不同，本次只采PDF必要证据。

- `SF-2026-ARXIV-2603-17433` — [Phasor v1](https://arxiv.org/html/2603.17433v1)必要混合/读出与有限评价；[v2](https://arxiv.org/html/2603.17433v2)仅受影响gradient path/fold scope与Tables1–3直接反侧。只采单位phase/固定DFT夹层的替代混合接口，保global能量与坐标模区别、有限预测/质量和全费；不采完整recipe、深度唯一归因、处处稳定/无限context、语言因果或生产速度保证，未核代码/复现。

- [ATD2603.17912 exact-v1](https://arxiv.org/html/2603.17912v1)：必要A.1–A.2/Eq2–6、B.1–B.3质量筛选、§2.5–2.7/§3和E.1–E.2。只采共同source支集路由比较与缓存reference辅助训练分责，保CDF/W2、tokenization/zero-distance强桥隔离、质量筛选/语料偏差、reference/λ混杂及全部费用；不授语言因果、精确recipe或生产SLO。未核artifact/复现。<!-- source-family:SF-2026-ARXIV-2603-17912 -->

- [DACSM2603.17474 exact-v1](https://arxiv.org/html/2603.17474v1)：必要III/Eq1–16/Alg1、IV/TablesI–VII与AppendixB决定性反侧。仅跨域Q来源/KV扰动与监督权限接口；保Q内容/严格KL下界反例、loss/部署分支/配置冲突、任务反退与全部费用，不采精确recipe、独立noise收益、语义不变或零latency。未核artifact/图像或复现。<!-- source-family:SF-2026-ARXIV-2603-17474 -->

- `SF-2026-ARXIV-2604-06129` — Daily2026-04-09补Apr08自然日；[PoM exact-v1](https://arxiv.org/html/2604.06129v1)必要§3.1–3.4/Eq1–6/11、§4.1/Table1，2+2+2=6。只采polynomial共享状态/token gate与固定容量下因果prefix分支；不采any-q强定理、固定degree无限context或零specialization/生产decode保证，纯替换反退、timing人口与全费用近正文。root独立Source/日期/actual owner及逐字PRE通过后授两段与本人末注窄锁；作者实际写入并顺读完整局部邻接与本人注，root非writer实际完整局部邻接及本人注POST通过；作者同步注后最终实际读回，窄锁释放。未核代码/复现，不授DAY。
- `SF-2026-ARXIV-2604-07628` — [exact-v1](https://arxiv.org/html/2604.07628v1) §2–6.5/T2–7；静态weight/动态operand与volatile BG替代写入路径，保近线性band/reference subtraction/数字操作/面积及ViT反退；模拟非fab、decoderKV与read-disturb待验证，不授无限耐久/通用加速，未核实现/复现。

- `SF-2026-ARXIV-2604-10791` — Apr15补Apr14；[Pre-Projection exact-v1](https://arxiv.org/html/2604.10791v1) §2 Eq1–5/T1、§3/T2/§5.3。2+1+2=5，投影前feature与其额外旁路缺口深入；保原x residual、position仅本层无新注入、near-zero非exact与K/Vshape非值复用/免费、参数不matched/ARC/HSwag/410M LoRA反側，不采weightnorm语义因果/+40.6%普遍收益；硬件/长度/总runtime未披露。 root必要Source/date/actual owner/逐字PRE通过授唯一两段＋本人注窄锁，root实际正文/完整邻接/本人注非writer POST通过；作者仅同步本注并实读回，窄锁释放，不授DAY。未核实现/复现。

- `SF-2026-ARXIV-2604-11321` — Apr15补Apr14；[exact-v1](https://arxiv.org/html/2604.11321v1) §3.2–3.4/4 T1–5与AppC/E，2+1+2=5，spike×hard onehot的实际算子缺口深入。保causal support/神经时间分轴、surrogate backward仍浮点、tie/axis/zero未披露、softmax/BERT反側、容量不同和能耗算术估算非芯片/服务总费，不授无损转换/生产优势。root必要Source/date与actual owner/逐字PRE通过授两段+本人注窄锁；作者已写并顺读完整邻接/本人注，root非writer实际完整邻接/本人注POST通过；作者仅同步本注并最终实读回，窄锁释放，不授DAY。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-20470` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20470v1)必要机制/评价与直接反侧，2+2+2=6，具体owner缺口受影响深入。采用边界、失败退路与全部费用近正文；不授通用质量/安全或生产SLO。fresh实际必要Source与owner/邻接，root逐字PRE通过并授两段与本注窄lease，作者已保存并顺读完整邻接；root非writer实际新正文/完整前后/本人注POST通过，窄lease释放，仅行政同步；未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2604-20819` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20819v1)A5必要机制/评价及直接反侧，2+2+2=6，A7具体owner差额深入。有限采用命题、失败退路与全费近正文，不授全主张/生产保证；非作者必要Source按A5 root/fresh具名结果有效复用，root实际现局部/逐字PRE通过并授单段与本注窄lease，作者已保存并顺读完整邻接；root非writer实际新正文/完整前后/本人注POST通过，窄lease释放，仅行政同步；未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2610-20586` — Daily2026-10-16窗10-15；[Continuum Attention exact-v1](https://arxiv.org/html/2610.20586v1)必要Source见本日唯一LIVE记录R6，2+1+3=6。只采分段线性KV的归一化积分与端点/近零差值数值边界；仍为二次算子，保小规模、已见探索slice与Metal反退，不授LLM加速。独立reader A6逐字PRE/R9通过，root授指定两段与本人末注窄lease，作者已保存并读回；独立reader R11实际正文、完整邻接与本人注POST通过，root已释放指定窄lease；作者仅行政同步本注并实际读回。未核代码或复现，不授DAY。

- `SF-2025-ARXIV-2506-23858` — Daily2025-07-02补Jul1；[exact-v1](https://arxiv.org/html/2506.23858v1)§3–5/A–D/Tables1–6由Newton§6实际必要Source核，2+1+2=5，真实布局/head内global预算与训练适配边界深入。保Eq4归一/负score/空支持未闭，免训练local/topk振动退路、短序列0.86×反退、加速点/全费不混，未核代码/像素/复现，不授无损/通用kernel或SLO。root已核逐字PRE与当前完整邻接并授本单段及本人注窄位；Godel按许可保存并顺读新增/完整两侧/本人注，Newton§11一次非writer实际完整新增/前后/本人注及限定diff POST通过，root已实际完整消费接纳并释放指定窄位；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2506-23202` — Godel，Daily2025-07-02补Jul1；[exact-v1](https://arxiv.org/html/2506.23202v1)§2–4/Tables1–4/AppendixB–C/Table5必要，2+1+2=5。仅多尺度Haar混合与训练期辅助/部署主路分责；保norm/rank/量化语义、q/k反退、异构预算和全部MLP/上采样/双支费用，不采exactsoftmax/人物应用安全/普遍SOTA或LLM加速；未看图像素/核实现/复现。root已协调指定单段/本人注；Newton§94真实非writer新增/完整两侧/本人注POST通过，已生效并释放指定窄位。

- `SF-2025-ARXIV-2507-00698` — Boyle，Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.00698v1)§3–5/T1–11/AppA必要，2+1+2=5，Ch14归一kernel幅值/补偿读取小gap深入。仅采映射query正比例不变性/差分读取与概率分责，保非齐次map、负权/零分母及有限正区间、语言/小物体反退与全费，不授softmax等价/全域稳定或实际SLO。未看全部图、核实现/复现；root64已实际必要v1/全表/AppA、独算负权例及当前Ch14/22具体邻接核，Source/5分/gap/68.1逐字PRE通过并授本指定单段/本人注；作者已按稿真实保存并self-read完整直接两侧/本人注，root66已实际完整新增/完整直接两侧/本人注非writer POST及两层限定diff-check通过，本指定窄位生效释放；不代整日DAY。

- `SF-2026-ARXIV-2605-14727` — Daily2026-05-16补May15；[exact-v1](https://arxiv.org/html/2605.14727v1)§3.1–3.5/Prop1、4protocol/4.3/T3、5/A4–5必要，2+1+2=5。仅跨frequency共享channel方向/独立正gain的模型算子选择；保单axiscore非全blockPSD、direct-table generic维数与插值分责、采样geometry反侧和FLOPs/全费，不授softmax等价/通用提速或MRI应用结论。未核全seed附件、实现或复现。

- `SF-2026-ARXIV-2605-14513` — Daily2026-05-16补May15；[HASTE exact-v1 PDF](https://arxiv.org/pdf/2605.14513v1)pp6–16/§3.2–5/Eq2–11/Alg1–2/T1–6必要，2+1+2=5。仅head-mask anchor寿命与离线operatingpoint预算接口；保均值相消不继承full-token界、reuse更高反慢、局部质量反退与校准全费，未核实现/复现，不回填v2 HEART/Hunyuan。

- `SF-2026-ARXIV-2605-15608` — exact-v1§1–5/Eq1–9/Prop1/4/Th2/7/T2–4/A/B1–3/C1–3必要域由readerR95唯一原证、作者完整消费，2+2+2=6。只非Markov加权/双最优性结构；保η+=1−η反例非Th2反例、正支持唯一性、HMM旧律不重计与图形非机制、识别/迭代全费，不授trainedTransformer等价或无条件收敛；未核实现/像素/复现。

- `SF-2026-ARXIV-2610-05558` — [exact-v1](https://arxiv.org/html/2610.05558v1)，Daily2026-10-07/Oct6，2+2+2=6；§2–4/Prop2证明与两token反例，存在maximalpair非allpair，factor/product/fullnetwork及人口分责。reader1必要Source/date/owner通过，literal PRE/实际POST另记，未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2509-12196` — Bernoulli，Daily2025-09-17补Sep16；exact-v1§3–8/T1–2/A2/A4/C2/D/E/F1–2必要，2+1+2=5/唯一MODEL-SELF-ATTENTION Ch14。只pair-conditioned key/value内容与标量路由、全1前向包含/存在性、两种稀疏及N²d状态分责；保static单层定义、优化/生成门身份未闭、dropout/容量混杂/任务反退与全部统计/门/训练/验证费，不授因果关系、普遍可训练/语言迁移或净SLO。未看全G/图像素、核实现或复现；Lovelace65必要Source/原5/owner及逐字PRE已通过，root本轮fresh仅授原三项；Lovelace67唯一实际完整新增/直接两侧/本人注POST已通过，第14整合生效、原三项窄位释放；不第三原证或书段，未DAY。

- `SF-2025-ARXIV-2509-12817` — root，Daily2025-09-18补Sep17；Helmholtz102必要exact-v1/原2+1+2=5有效复用，本轮仅首次当前owner比较，未第三Methods/GET或复现。唯一Ch14全图共享矩阵的可分离K/V写入门差额，保rank-one门非任意门无损、state维度/谱与质量分责、非历史遗忘/未验causalLM、DWC与门局部归因/吞吐反侧及全部费用。主文同宽列向量例仅解释原恒等接口，不补缺转置执行recipe；未核实现或图全像素。Helmholtz132实际owner/原三项纯PRE已通过，root fresh完整06129双段及绑定→01711整段及绑定后仅保存原三项并完整自读；Helmholtz138唯一actualPOST通过，I20整合生效且本窄位释放。本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2510-01585` — Hilbert，Daily2025-10-04补Oct03；ReSSFormer原2+1+2=5，旧SUP_SECOND/SUP_INDEPENDENT完整§3/4.6有效必要与独核复用，R222首次新§4.1–4.5/T1–2/F1–3直接caption/§5由本人另一角色采用，只为owner局部定位§3.3。仅content edge的相邻更新连续性训练consumer差额；保排列条件/不授任意order、RelativeChange与120B/162G单位未闭、局部速度反退与全部评分/正则/K轮费，不采完整recipe、拓扑真值或通用净速。未核图像素/code/权重或复现；PRE/POST只据唯一reader真实层。

- `SF-2025-ARXIV-2510-08466` — Aquinas，Daily2025-10-11补Oct10；exact-v1 §3–6/式1–3/T1–3、A/T4–5、B2/T6和C必要，HTML HTTP200/348865B完整。2+1+2=5，仅token→point attention经显式后处理交外部谱聚类、与生成标签分责差额深入；保causal顺序/最优层选择、fixedlayer反退、kmeans非必须Gaussian、pool/条件监督人口与全费，不采内部谱算法/无假设或普遍获益。未核全部热图/代码/复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2025-ARXIV-2510-11602`：Popper，Daily2025-10-15补Oct14；完整消费Epicurus R4与旧有效必要反侧，exact-v1 §3–6/Table1/SKIP身份，2+1+3=6。只全层/交错替换和固定读取/内容value分责；保SKIP训练时机冲突、局部规模/长度及全费，不采删除attention/归一化唯一因果或生产净速。未第二Methods、全图/代码/复现；PRE/SAVE/完整自读/solePOST只本日canonical实际层。

- `SF-2026-ARXIV-2610-34682` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.34682v1) §2/4–6/8+A首次独立必要/date通过，2+1+2=5，只finite算子/受控singleton与relevantgroup边界，author仅读§2/6/actualowner全肩。Jensen mass序限fixedscore/sametemp/targetsingleton；allgroups含target等size时countshift同常数softmax不变。4relevant正确labels average .465<count .626 CI[-.181,-.142]反侧，mixedgroup .005有value1/4稀释/top1零结构必然，不算独立新机制；8distractor .440/.342 CI[.088,.108]，targetaware pertestquery oraclecount .511/40.7%∞不借作真实部署或全温度理论。CPUfp32ONNX/384dim/308val924eval/3seed、77intentblockboot非2772独立q；未采sharpthreshold/correlation方向/所有proof/A2内层诊断，不授learnedQK law/质量或净速，未核代码/复现。v2改title同family无具名本窄命题纠错，root只授centroid后单段/note，真实POST以后到记录为准。

- `SF-2026-ARXIV-2611-00585` — Daily2026-11-04窗Nov03；[ConicAttention exact-v1](https://arxiv.org/html/2611.00585v1)，原2+1+3=6保，不改分量。本人首次必要§2–5完整parts177–1902（1241–1443截断后另完整读）、§6 1920–2163范围、§7采用域2164–2264/2325–2395/2440–2740及2970–2997，proof3440–3515 Th5/3596–3777 Th7/4117–4246 Th12/4610–4634 Prop16与5008–5059数值合同；未全56页/Th6近似证明/全composedproof、代码或solver复现。仅单head连续postnorm支持域、线性c读出，同输入score–Value coupling的gap-v-敏感度分账，不授全模型安全。固定query独立key exactroot与variablequery box困难分域；二阶需要interval diagonal/PSD/score与Value支持，不是维度/温度免费。App10实际64u余量与端点膨胀非interval arithmetic proof，不能将数学safe-dual界冒软件已核证。FP64/Xeonw5-2465X/256GB无GPU，144heads×5短prompt非独立训练，varyquery bracket未必truth、fixedquery reference artifact未核；SDP22/115/382秒及18GB/建模186GB反侧与全部projection/interval/solver/branch/回归费保。root实际37879完整前肩与vAttention后肩逐字PRE后，实际SAVE/fullselfread交rootPOST，未预I/DAY。

- `SF-2025-ARXIV-2511-00833` — Sagan，Daily2025-11-05补Nov04BJT；[VCA exact-v1](https://arxiv.org/html/2511.00833v1)§3–5/Eq1–24/T1–4/Limitations必要，2+1+2=5。仅池化query中介/两阶段signed状态读写算子差额，保七乘项/投影、固定n条件、特殊token/网格资格、表中FLOPs增加与消融文字错位/全费，不采语义噪声分离、256×或旧checkpoint无损。图仅caption/文字，未核源码/训练或实机性能复现；完整PRE/root精确位/实际SAVE/fullselfread/sole磁盘POST只本日canonical真实层，不预签。

- `SF-2026-ARXIV-2611-04657` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04657v1)，2+1+2=5；R65 exactv1 3.2–3.4/4/5必要及完整PRE；只query共享input-dependent列bias与K/V投影前gather，保非content贡献上界/非无损、视觉配方与质量反退/未披HW精度及全费；作者实际完整双肩接受/窄SAVE/fullselfread，sole实际POST只据后到本日记录，不预I/DAY；未核代码/复现。

- `SF-2026-ARXIV-2611-04479` — Daily2026-11-05窗Nov04；2+1+3=6；helper S129 exactv1 §2–4/5/A.3/A.5/A.7/A.10理论条件及actualgap深入、S130完整两段PRE；作者亲读当前完整双肩/相邻交接接受。仅尺度不变effective-support与共同support径向差、实际齐次归一条件；保零/等值/维数与ties退化、A.7零方差计数反例/非全域最优、非普遍线性/分类反退和全费；不授mask加速。未核实现/复现，SAVE/fullselfread后sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2025-ARXIV-2511-05832` — Daily2025-11-12补Nov11；Hilbert exact-v1 §3–4/T1–4/A4必要由same sole R30首备、writer消费，2+2+2=6，二维support-v-一维block几何替代gap深入。保HWA非原WSA无损置换、端点/RPB/重训、RTX3080局部计时/更强NATTEN与优化SDPA反侧、QKV/重排总费及ImageNet0.1–0.2pp退步，不采4x/18x普遍LLM净速。未核代码/图像素/复现；完整PRE/实际SAVE/fullselfread/同soleactualPOST只后到真实层，不预签。

- `SF-2025-ARXIV-2511-06161` — Daily2025-11-12补Nov11；LATTLE exact-v1官方PDF pp4–11方法/表/限制由same sole R78首次必要、writer消费，2+1+2=5，仅选层Wk/Wv参数移植-v-runtimeKV与targetqueryconsumer gap深入。HTML异常2026印期不采用，PDF SHA867bb2f6dcd4c96a115632749632614018050aa6a758296ba8b7c5288a85d5c7。保坐标/输入尺度未闭、source+target监督/100search预算不同、复用target人口与分项反退/全费，不采全部source知识迁移/无遗忘/净速；未核图像素/外部代码或复现。完整PRE/真实SAVE/fullselfread/同soleactualPOST只以后到canonical实际层为准，不预签。

- `SF-2026-ARXIV-2611-04216` — Daily2026-11-05窗Nov04；2+1+3=6；helper S167 exactv1 §3–4/6–12理论与复杂度条件/实际gap深入、S168完整PRE；保epsilon合法行归一/未归一几何尾≠重归一算子误差/learnedweights非原尾界，非遍历不全称收敛；fixedshape真实稀疏执行/短输入反慢/局部反退与全费，未核像素。作者实际读完整当前双肩/相邻交接接受后窄SAVE/fullselfread，原nonwriter sole actualPOST按后到真实记录；未核实现/复现，不预I/DAY。

- `SF-2025-ARXIV-2511-05743` — Daily2025-11-12补Nov11；Hapax exact-v1必要same sole R301首次读§3–5/Eq1–4/T1/Fig2–8caption、A2–4/B/C/D1，writer消费实际owner，2+1+2=5，直接copy监督-v-functional电路-v-任务支持gap深入。保40B/28B/19B为loss-bearing非输入/算力、target-absent选择依querygold、AGNews/Sentiment/upper转换实退、弱pattern/离分布均值或层patch非唯一算法、judge小人口与全部token/训练/干预费；不采所有abstractive ICL独立/电路全灭或无损省算。未核全部附表/图像素/代码或实训；完整PRE/窄位SAVE/fullselfread/sole实际POST只本日canonical真实层。

- `SF-2025-ARXIV-2511-07065` — Daily2025-11-12补Nov11；SRA exact-v1方法全部式/ExperimentalSetup/Results T1–2/Discussion及B全T3–8/C专家复核/D必要限制由same sole R355首次必要，writer实际消费，2+1+2=5，仅human-rationale→选定CLS-row监督-v-完整决策贡献gap深入。保binary mask非归一分布/k尺度、其它计算路径、删除/只留片段非自然输入、English F1/Comp/GMB反退；Portuguese正文误复EnglishT7而T8群体AUC有反退、T4非主run/peak与示例仍判offensive不抹。专家真实复核335争议但选后删题非正式新gold head-to-head，五seedSD非pairedCI/全部代价保。未核热图像素/code/原token或实训，不采因果self-explanation/全语言公平或合规；全文PRE/窄SAVE/fullselfread/sole实际POST只后到本日真实层。

- `SF-2025-ARXIV-2511-05924` — Daily2025-11-12补Nov11；Kernel→Attention exact-v1必要same sole R381首次，writer消费，2+1+2=5，仅set-to-query密度/score消费者与归一mass/坐标变换gap深入。保Prop3.2单位norm Q=K=X/h,V=I条件、row-normalized非KDE mass，独立heads无S=gradlogT保障；Prop3.1需core/pushforward条件，whitening不自动O(d)等变，Fig逐元素sqrt非SPD矩阵平方根，density Jacobian方向反例和score row@A.T可能正确分责，Eq10负号/1–5d-v-10d人口配置未齐不默补。800k四层/128/8head、L40S48G/b32/n2048与全部训练/交互费，smalln KDE更快；不采完整recipe/全域equivariance或语言净速，未核code/像素/复现，不开展Science。完整PRE/窄SAVE/fullselfread/sole实际POST只本日后到真实层。

- `SF-2025-ARXIV-2511-06077` — Daily2025-11-12补Nov11；STCA exact-v1 §2–4/Eq1–17/T1–6/A1–4必要writer首次，2+1+2=5，仅单query线性投影结合律/共享history与采样目标gap深入。保移除history自交互非dense等价、W投影可移条件/原mask、target路径仍各算、usermean .5-v-instancemean .9有限反例与版本时钟；Beta端点/round8/全局固定token与边界、SS保留率及max10k已训练曝光分责。RLB2.2x/加kernel5.1x、77–84%payload、PS50%与线上一月业务lift各scope，未给全GPU/precision/SLO/CI，TWIN/宽深共同变/SS20%非全局最优与全费保；不采全目标无偏、通用外推/无损/生产净速。未核像素/内部数据/code/实训；sole必要/全文PRE通过后仅原稿窄SAVE/fullselfread/同sole实际POST，不预采用。

- `SF-2025-ARXIV-2511-06044` — Daily2025-11-12补Nov11；RandomBatchAttention exact-v1 §3–7/Alg1–2/式11–41/Thm2/Lemma3–7证明/T1–4/A–B必要same sole R402首次，writer消费，2+1+2=5，仅随机partition交互支持/未归一均值与实际归一consumer gap深入。保固定W/球面surrogate、N=np/p≥2/平滑bounded有限T与J均方误差C(T)(τ/(p−1)+τ²)，不移植任意LayerNorm/softmax训练；3keys scores0,0,log9与V0,0,1完整9/11、p2随机均.45反例保。Alg2 batch计数/inverseperm/padmask未核不签已恢复/实现必错；局部两graph与多卡结果非samefunction/全机peak，§6.2/future明确通信下未验speed优势。多数8RTX4090/少数6A100与全部分组/训练/通信费，未核像素/code/多卡实跑；不采完整印式proofrecipe、LLM全域收敛/普遍净速，不开展futureScience。完整PRE/窄SAVE/fullselfread/soleactualPOST只后到本日真实层。

- `SF-2025-ARXIV-2511-12869` — Popper，Daily2025-11-19补Nov18BJT；exact-v1 §3.4 Lemma4/Corollary1与相邻§3.1–3.3完整proof实际必要，事前2+1+2=5/R71、R74必要/局部gap通过。仅iid有限指数矩背景中单相关token的精确logN+logM+logitp读取条件；保指定p/确定score/收敛口径、非学习或答案界、全部费用。相邻Lemma2共享梯度/期望Lipschitz与Lemma3有限维极限反例独立隔离，不采用全球五大ceilings或必须二次驻留；不以这些推翻独立Lemma4。未核全论文/代码/实验或复现，current-v2不回填；完整PRE/SAVE/fullselfread/sole实际POST仅后到本日真实层，不预签。

- `SF-2025-ARXIV-2511-12152` — Popper，Daily2025-11-19补Nov18；exact-v1 PDF II–V/Eq1–7/T1/Fig6，事前2+1+2=5/R339，Mill R344完整受限标准。仅固定双线性weight与有符号双输入bit-plane/条件零跳的替代算子差额深入；保D²容量、位置/数值和全费，65nm64²模拟macro非实硅/完整任务，scaled倍率下界错误与RTX4070-v-SUPER身份冲突。未Verilog/仿真/代码或复现，不授完整Transformer净能效、同质量或生产能力；完整PRE/真实SAVE/fullselfread/同sole实际POST以后到事实，不预签。

- `SF-2026-ARXIV-2607-01204` — Jul03补Jul02，2+2+2=6；exact-v1 §3–5/仅B3两block泄漏，soleR87源核有效。仅typed双向流不对称mask与跨block可达性；保known权限/反向重算、32M输入非horizon、BF16-mixed2H100/B64约50h+100Kpost/全费；不采科学应用或全部质量因果，未核实现/复现。PRE/SAVE/POST依后到事实。

- `SF-2025-ARXIV-2511-21377` — Daily2025-11-28补Nov27，2+2+2=6；R75 exact-v1 §3–5/A/B必要，仅QK相互norm约束update-vactivationnorm/MLA吸收gap深入。保固定input/nonzero/D及二阶项、MHA64-vMLA128不同容量、约1B/.983Btoken/4GH200bf16/删失与QKnorm反侧、未优化QKclip不公平及全费；未核实现复现，不授全训练稳定/通用净速。

- `SF-2026-ARXIV-2607-12881` — Daily2026-07-16补Jul15；exact-v1§3/4.1/4.3关键Table1/4.5，2+1+2=5/R81标准必要，仅同QK双归一截正再归一-vsigned Value的owner差额深入。保平移不变/clip梯度/α未约束、有限ViT/非因果热图/全费，不采零参数/FLOPs/净速，未核实现复现。PRE/SAVE/selfread/actualPOST依同root记录。

- `SF-2026-ARXIV-2607-12789` — Daily2026-07-16补Jul15；exact-v1§3.2/4.1–4.3/T2/6/0.D/E，2+2+2=6/R85标准必要，仅parent-child量化读取-vtile refinement/空count稳定域差额深入。保quantized-key等价非dense、全树预聚合、非空max/显式零、N785/901质量-v64k synthetic时延和3090/B4/H12/D64计时，全费/未核代码复现，不采127×LLM净速或通用causalcache。PRE/SAVE/selfread/POST依同root。

- `SF-2025-ARXIV-2512-05865` — Daily2025-12-09补Dec08；writer exact-v1§3–6/A必要，R24原独核B局部既读保留不重复，2+1+2=5；仅CE约束重训-v-解释对象身份gap深入。保post-softmax gate/非初始恒等、短窗/任务及干预基线差、无原dense电路/全能力/执行加速保证与全费；未核全图像素/代码复现，完整PRE已通过，真实SAVE/自读/POST据后到事实。

- `SF-2025-ARXIV-2512-05546` — Daily2025-12-09补Dec08；2+1+2=5，writerIII/IV/eq1–4/TI–II及soleR31标准充分；仅coalition sensing→latest-query visual bias差额深入。保开发人口/基线与数值限制/四路全费，不授真实因果/意识/1.3倍净速；无全附件或代码复现，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-05385` — Daily2025-12-09补Dec08；2+1+2=5，writer/soleR30 exact-v1§4–5/T1–5标准充分；仅ranking背景校准/causal segment与去重补预算差额深入。保非全因子/分项反退/完整开销，prefill非全生成SLO，未核全supp/代码复现；PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-06457` — Daily2025-12-10补Dec09；R16 exact-v1 II–VI/Eq1–4/TI/质量与硬件必要标准层复用，2+2+2=6；仅部分执行复用selector及scoreboard/数值界差额深入，唯一Ch14。保INT12/32lane64dim、328KB/HBM2/28nm模拟身份、PPL/α取舍与全费，不采无损输出/GPU净速或芯片实测；未核RTL/像素/复现。完整PRE/真实SAVE/selfread/solePOST以后到层。

- `SF-2025-ARXIV-2512-07310` — Daily2025-12-10补Dec09；原2+1+2=5，soleR203 exact-v1 §4.1.1–6/4.2.1/式5–10/§5.1–3/T1–6/§6–7与B短RMHA/图5caption标准充分复用。仅外部pairwiseR-vfeature proximity、softbias-vlabel mask/transductive consumer gap深入；保PSD非任意crossbilinear非负、test关系预知、TabRel负R²/LightGBM与kernel反侧、IHDP半合成/选参人口与全费。不采普遍metric/收敛/治疗或净优，未核全A/图像素/代码复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-13492` — Daily2025-12-17补Dec16，2+2+2=6；R139日证/R190同v1摘要2160-v正文2176纠正/R192 exact-v1§3.2–3.6/Alg1/§4/T1–8标准与理论成本实际反侧复用，仅close/remote per-window归一→恢复平均及权重shape继承-v适配gap深入。保zero-logit1/N-v1/m反例/Param_attn非参数界、42,184划分/120test/720P全参→高分LoRA、43×attention-vDiT/CFG/codec与低清恢复/codec退步及全费，不采原泛化界/dense等价/全链43×；未核PDF/全部图像素/代码复现，PRE/SAVE/fullselfread/solePOST依实际。

- SF-2025-ARXIV-2508-02124 — Maxwell，Daily2025-08-06补Aug05；exact-v1 §4–6.3/AppA/B，2+2+2=6，same sole标准必要复用，仅Value-derived per-head来源分数→causal support→QK消费者gap深入。保全历史KV、乘/加mask冲突、topk梯度/SSM非等价、80M–1.7B/RoPE/长ctx反退、v1已有RTX4090两warmup五run kernel但非全SLO与全部费；未核实现复现，PRE/SAVE/POST依实际。

- `SF-2026-ARXIV-2611-17629` — Daily2026-11-17窗Nov16，exactv1§3–6/T1–5必要，2+2+2=6/same soleR50；仅layerrole-vsupport近似、wholeframeanchor与全schedule验收差额深入。保校准fit/2of3-v0of3、长frame/模型迁移/96GB反侧、exactengine与数值收益分账及全费，未全supp/像素/实现或复现；PRE/授位/SAVE/fullselfread/actualPOST只后到实际层。
- `SF-2026-ARXIV-2611-17930` — Daily2026-11-17；exact-v1§2–4.5/B/A2标准6与queryselection→groupexecutionunion→实际补集residual差额深入。保b-vρ、joint消融反侧、denseprefix10vs12/FP32reference-vrealkernel/host排费、8step净速缩小及human单cell不显著；不授逐输入误差保证、低rank精度最优或名义budget等比例省算。未核代码/复现；PRE/SAVE/fullselfread/same sole POST依本日实际记录。
- `SF-2025-ARXIV-2512-16615` — Daily2025-12-20补Dec19；2+2+2=6，R117 exact-v1 §4–5/T1–3。仅最粗完整比较、父子支集与代表重数不等乘KV；保固定B/K/L的预算、H200 FFHQ256训练6.09×而FID39.29>38.77、28.27×核非整模型及全费，不采任意长度严格近线性或等质。
