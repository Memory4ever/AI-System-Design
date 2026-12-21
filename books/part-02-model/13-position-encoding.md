# 第13章 Position Encoding

**Knowledge Tree:** Part II 模型：一个 Token 如何变成答案
**Stable Knowledge Node ID:** `MODEL-POSITION-ENCODING`
**Legacy Chapter:** Ch13
**Status:** 本版定稿

**Roadmap Intent:** 为什么 Transformer 需要位置信息，以及绝对位置、相对位置、RoPE 的差异。

## 本章要回答的问题

[Ch12 Embedding](./12-embedding.md) 产生 `[B,T,d_model]` 表示。沿用 `[2,0,2]`，位置 `0` 和 `2` 的 token 都查到表的第 `2` 行；相同的内容向量不记录这是第一次还是第二次出现。若后续计算只看内容，怎样知道谁先谁后？绝对位置、相对位置和 RoPE 分别把顺序放进计算的哪个位置？

本章的核心判断是：**Position Encoding 不是附加序号，而是打破 Attention 对排列的对称性，使模型能区分顺序并表达位置关系。**不同方案的根本差异在于：把位置加入 token representation，加入 attention score，还是作用于 Query/Key 的几何变换。

为了先理解位置如何进入模型，本章暂把 Query/Key 视为用于匹配内容的两组向量；第14章再完整推导它们与 Value 的关系及 Attention 计算。

本章使用 `B` 表示 batch size，`T` 表示 sequence length，`d_model` 表示 hidden dimension，`d_h` 表示单个 Attention head dimension。

## 为什么纯 Self Attention 看不见顺序

先在精确算术中忽略 mask 和位置。若输入矩阵 `X` 的 token 行被同一个 permutation matrix `P` 重排，Self Attention 的输出也会按相同方式重排。这个理想算子可以根据内容建立关系，却不知道某行原本是第几个位置。

这里说的是**排列等变**，不是所有输出向量完全不变：

```text
Attention(PX) = P Attention(X)
```

重排输入后，内容之间的匹配关系也只是同步重排行与列，聚合结果跟着对应token移动；算子本身没有读取某一行的绝对地址。若下游另按固定索引取值或引入特殊连接，那已经增加了额外的结构信息，不能再把整个系统当成纯内容集合运算。

直觉上，下面两段 token 集合相同，语义却不同：

```text
dog bites man
man bites dog
```

在这个理想算子中，如果模型只有三个 token embeddings，而没有顺序信号，它能看到“dog、bites、man”存在，却无法区分主客体顺序。

更严格地说，可在两句末尾都放同一个查询token，让它在无mask条件下读取前文。它看到相同的内容集合，自己的输入也相同，因此得到相同聚合结果；交换前文不能告诉它谁是施事、谁是受事。要回答这个顺序问题，必须有超出内容集合的结构进入计算。

RNN 的递归计算天然携带时间步，CNN 的 kernel 连接隐含局部位置；纯粹的、无 mask 的 Self Attention 没有这些连接结构，因此需要另一个顺序来源。传统 Transformer 选择显式位置编码；局部或递归混合也可能把顺序写入 hidden state。需要的是可被模型使用的位置关系，而不是每一层都必须附加一份位置向量。

## 最直接方案：绝对位置向量

设 token embedding 为：

```text
X in R^(B x T x d_model)
```

为每个 position `p` 构造向量 `P_p in R^(d_model)`，再相加：

```text
H_0[b,p,:] = X[b,p,:] + P_p
H_0 shape   = [B,T,d_model]
```

相加保持 shape 不变，让后续投影同时读取 token 内容和位置。最简单的 `P` 可以是 learned embedding table：

```text
P in R^(T_max x d_model)
```

优点是模型自由学习每个位置；代价是需要预设 `T_max`，未训练位置没有自然定义，而且参数把位置当成彼此独立类别。

回到重复 ID，普通 lookup 给出 `X[0,0,:] = X[0,2,:]`；绝对编码在这两个向量上分别加 `P_0` 和 `P_2`。只要这两行不同，差别在进入 Q/K 投影**之前**就已出现。若希望相同位差在不同起点共享同一种规则，独立查位置表并未显式提供这层关系。

## Sinusoidal encoding 为什么出现

原始 Transformer 使用不同频率的正弦和余弦：

```text
PE(pos, 2i)     = sin(pos / 10000^(2i / d_model))
PE(pos, 2i + 1) = cos(pos / 10000^(2i / d_model))
```

其中：

- `pos` 是位置；
- `i` 是二维频率对索引；
- `d_model` 是向量维度。

低维对变化较快，高维对变化较慢，多个频率共同为位置提供编码。由于三角函数的平移关系，`PE(pos+k)` 可以由 `PE(pos)` 的线性组合表示，这为模型利用相对偏移提供结构。

Sinusoidal encoding 不需要为每个位置学习独立参数，也可以计算训练长度之外的位置。但“公式可计算”不等于模型能有效使用任意更长位置。模型仍只在有限长度分布上优化，第22章会处理这种外推边界。

## 一个绝对位置小例子

假设 `d_model=2`，同一 token embedding 为：

```text
x = [1.0, 0.0]
```

位置向量为：

```text
P_0 = [ 0.0, 1.0]
P_1 = [ 0.84, 0.54]
```

相加后：

```text
h_0 = x + P_0 = [1.0, 1.0]
h_1 = x + P_1 = [1.84, 0.54]
```

同一个 token 因位置不同得到不同输入状态。这个例子只说明位置被注入，不说明后续模型必然学会距离或顺序规则。

## 为什么还需要相对位置

很多任务更关心“相距多远”和“谁在谁之前”，而不是绝对索引。例如局部依赖在位置 10 与 11、位置 100 与 101 可能具有相似意义。

Relative Position Representation 可以直接让 attention score 或 value 聚合依赖 `i-j`：

```text
score(i,j) = content_score(i,j) + relative_bias(i-j)
```

具体方法可能使用可学习向量、bucketed distance 或额外 score term。共同原则是：位置关系进入 token pair 的交互，而不是只在输入端相加一次。

优势是相同相对距离可以跨绝对位置共享；代价是 score 计算、索引和实现更复杂，超出训练距离时仍需要定义 clipping、bucket 或 extrapolation 行为。

## ALiBi：把距离偏好直接写进匹配分数

ALiBi（Attention with Linear Biases）不向 hidden state 加位置向量，而是按 head 为较远的
key 加线性负 bias。对 causal Attention，可把距离项简写为：

```text
score_h(i,j)
= content_score_h(i,j) - m_h * (i-j),  j <= i
```

不同 slope `m_h` 让不同 heads 具有不同的距离偏好；它用一个简单的线性项表达局部性，而不是给每个位置学习独立向量。这个实数公式的有限精度边界，在比较几种位置机制后再讨论。

## RoPE：把位置变成旋转

Rotary Position Embedding 不把位置向量直接加到 hidden state，而是对 Query 和 Key 的二维子空间执行与位置相关的旋转。

对二维向量 `x = [x_1,x_2]`，位置 `m` 的旋转可写为：

```text
R(m,theta) = [ cos(m*theta)  -sin(m*theta)
               sin(m*theta)   cos(m*theta) ]

x_m = R(m,theta) x
```

实际 `d_h` 维 Query/Key 会被分成多个二维 pair，每对使用不同频率 `theta_i`：

```text
q_m = R_m q
k_n = R_n k
```

关键性质来自旋转矩阵：

```text
q_m^T k_n
= q^T R_m^T R_n k
= q^T R_(n-m) k
```

固定旋转前的`q`与`k`时，显式旋转带入的项只与相对偏移`n-m`有关：`R_m^T`先撤去Query的旋转，再与Key的旋转合成，留下二者的角度差。RoPE因而在各自表示中使用绝对相位，却在匹配中形成相对结构。这不证明整模型对任意平移都不变；旋转前的向量还可能已包含前层、mask与上下文引入的位置依赖。

## 一个 RoPE 小例子

假设二维 Query 与 Key 都是：

```text
q = k = [1,0]
```

每个位置旋转 90 度：

```text
position 0: R_0 q = [1,0]
position 1: R_1 k = [0,1]
```

二者点积为 0。若 Query 和 Key 都位于 position 1，它们都旋转为 `[0,1]`，点积仍为 1。这个极简例子展示：共同平移不会改变相对关系，不同位置差会改变匹配。

真实 RoPE 使用多组频率，不会每个位置都旋转 90 度；例子只用于验证相对几何。

## Position 方案的设计取舍

| 方案 | 位置进入哪里 | 主要优势 | 主要边界 |
| --- | --- | --- | --- |
| Learned absolute | 与 token embedding 相加 | 灵活、实现直接 | 固定表长度，外推弱 |
| Sinusoidal absolute | 与 token embedding 相加 | 无额外位置参数，可计算新位置 | 训练外长度仍不保证有效 |
| Relative position | Attention pair score/value | 直接共享相对距离 | 计算与索引更复杂 |
| ALiBi | Attention score 的 head-specific 线性 bias | 机制简单，直接表达距离偏好 | slope、长度与有限精度共同形成有效窗口 |
| RoPE | 旋转 Query/Key | 点积自然依赖相对偏移 | 频率与长度外推仍有边界 |

表格描述机制层差异，不代表所有现代模型只会选择其中一种。具体实现可能叠加 bias、局部窗口或 scaling 方法。

## Causal mask 不是 Position Encoding

Decoder-only 模型使用 causal mask 阻止位置 `i` 读取未来位置 `j>i`。Mask 定义“哪些连接允许存在”，Position Encoding 定义“允许连接的位置之间有什么顺序关系”。

Mask 首先约束可见性，它不直接提供一张可控的距离编码表。不过，不对称的可见集合会影响聚合后的 hidden state，因此“没有显式位置编码”并不等于“没有任何顺序信号”。双向模型也需要某种位置来源，不能仅靠 token 内容恢复次序。

在 `[2,0,2]` 里，位置 `0` 读不到位置 `2`，而位置 `2` 可以读位置 `0` 和自身；这是 mask 的决定，不随绝对位置、ALiBi 或 RoPE 的选择而改变。在允许的连接里，ALiBi 可以给位置 `2` 读取位置 `0` 加上 `-2m_h`，而给它读取自身加上 `0`；RoPE 则会让这两次 Q/K 点积分别带上位差 `-2` 和 `0` 的旋转。这样，相同的 token ID 既不意味着可见性相同，也不意味着在可见集合里的匹配分数相同。

顺读到这里已经能判断位置机制接在哪一步；可以先到[小结](#小结)，用 [Ch14 Self Attention](./14-self-attention.md) 继续算匹配分数怎样变成读回的向量。若要改变位置接口，再按压力深入：模型是否已通过[局部混合携带顺序](#局部混合可以产生隐式位置但读取它仍有条件)；改频率或换坐标后[相对关系是否保留](#rope的频段与坐标也可以成为设计变量)；或位置虽可计算，实际还会不会因[数值与任务边界](#位置有定义之后还要验证它是否可用)而失效。

双向读入也可以有意保留方向不对称，而不把整个模型改为causal。一个受限attention分支把每个head的Q/K/V通道拆成两组：一组只读past与self，另一组只读future与self，各自softmax后拼回输出。Self进入两边、两份归一化也不等于原full-attention的无损拆分；顺序信号来自两个可见集合，模型仍可同时使用RoPE，不能把mask名称解释为已拥有精确距离编码。

[Dual Triangle Attention的自然语言MLM对照](https://arxiv.org/html/2604.18603v1#Sx4.SSx2)只支持受测结构的顺序偏置；RoPE组合更强而NoPE外推仍可退步，不批准取消所有位置编码。两组子head宽度、训练目标和kernel实现须共同核算，单kernel可实现也不自动等同更快的完整训练或推理。方向分组限制跨通道匹配的自由度；顺序/长距质量或净费用失配时，保留普通双向attention、显式RoPE与原head布局，不从局部结果推出任意长度泛化。<!-- source-family:SF-2026-ARXIV-2604-18603 -->

### 局部混合可以产生隐式位置，但读取它仍有条件

显式编码的优点是位置关系由设计者指定，容易检查和控制；代价是频率、窗口与数值实现必须和训练一致。另一条条件分支不在 global Attention 中额外加入编码，而是在此前的 sliding-window Attention 或递归混合中形成与距离相关的状态。相邻位置读取重叠的局部历史，hidden state 因而可能比远端更相关；固定局部窗口也使这一相关结构不必随总序列长度增长而被平均稀释。

但“附近 hidden states 更相似”还不是“global Attention 更偏好附近”。设距离为 `d` 的跨位置二阶矩为 `G(d)=E[x_i x_(i-d)^T]`；Q/K 投影将它读成 logit，近远差异取决于该矩阵差与投影方向的对齐。独立、零均值的随机 Q/K 初始化，其期望读取未必有 recency bias；学习后的投影也可选择、弱化甚至反转这条信号。Residual addition、normalization 和 MLP 是否保留它，还受输入相关性及相应近似假设约束。

因此这不是 RoPE 或 ALiBi 的无条件替代，而是“局部混合形成信号 → 中间变换保留 → 全局投影有效读取”的架构分支。它减少显式位置设计，却增加对训练形成的通道和混合配置的依赖，距离信号也不等同于精确坐标。受限的 120M/350M 模型实验与 mean-profile 理论支持这一解释，尚未证明无限长度外推或任意 MLP 都保序；需要固定窗口、目标长度和任务上的行为测试。信号读取不稳定、精确相对关系重要时，显式编码仍是合理选择。
<!-- source-family:SF-2026-ARXIV-2609-38109 -->

## 位置与内容可以怎样组合

五种基础方案已经说明位置可以进入输入、匹配分数或Q/K变换。接下来不是再挑一个“更新的名字”，而是拆开三个设计变量：位置与内容怎样合并、旋转坐标是否固定、输入是否真的拥有一维顺序。每条分支都要保持自己改变的对象清楚。

位置向量如何与内容结合，也属于表示设计，而不只是选用哪种编码。相加保持接口简单；concat再投影让模型学习两路组合，逐token scalar gate则在共享维度上调节内容与位置的比例，局部卷积gate还能读取位置邻域。这些分支支付额外参数、计算与训练校准，不保证gate更适合所有长度。[固定encoder的受限配对对照](https://arxiv.org/html/2601.05807v1)支持同时比较编码与fusion operator，但只覆盖小模型文本classification；不同corpus的长度和任务混杂，不能外推为decoder生成或长Context通用优势。原加法已稳定、预算紧或长度迁移未验收时，应保留add基线，不把更复杂融合当作位置编码的必然下一代。<!-- source-family:SF-2026-ARXIV-2601-05807 -->

内容与位置还可以先在输入端相乘，而不是分别送入网络再学习融合：保留原始signal，把每个绝对坐标乘以该位置各通道的平均强度，再将乘积作为额外通道。[一个受限的一维/二维定位对照](https://arxiv.org/html/2511.03645v1#S2.SS2)用这份确定性先验替代纯坐标通道，让后续卷积不必完全从数据中发现乘性交互；它不是可学习gate，也不证明模型只凭乘积就能定位任意对象。坐标此时已依赖内容尺度：零强度处不再提供独立坐标，带符号通道的均值可能抵消，归一化或幅度变化也会改变位置通道；原signal仍保留，不等于乘积本身保有纯坐标的支持。应绑定坐标单位/范围、通道汇聚、归一化与padding，再分别检验定位、幅度/符号扰动和跨样本泛化；这条绝对位置分支不附赠平移不变性或长context能力。局部CNN对照中有架构的test收益或波动差异不显著，重采少量相关fold也不认证普遍收敛稳定。输入变换、增强、完整训练/配置选择与独立定位回归都付费，pooling参数减少不等整网或墙钟净省。耦合先验不合任务、支持或预算时，保留纯坐标、add/concat与已验证融合，不把“提前写入交互”当作必然优于网络学习。

<!-- source-family:SF-2025-ARXIV-2511-03645 -->

维持固定宽度还有更直接、但不是无损融合的分支：在每层Q/K投影前，把输入的若干坐标覆写为随绝对位置递增的常数，其余坐标仍读内容，Value是否同改则另作配置。[受限的坐标覆写对照](https://arxiv.org/html/2509.19569v1)让位置占据显式通道，而非与每个内容坐标相加；原输入经residual旁路保留，不等于被覆写的内容仍能参与这一轮Q/K匹配，也没有证明训练自然把不需上下文的信息安排到这些坐标。实数中的不同位置还可能在目标dtype上碰撞，固定缩放改善远端loss也会损伤训练长度附近的质量；短预训模型的perplexity不认证长依赖、指令模型或任意长度外推。位置维数、注入层、Q/K/V与缩放配置须随训练身份保存，另验短长任务与有限精度；数据制备、完整预训、配置搜索、每层注入和数值/任务回归全计费，打印的量化分支索引未闭时不照录执行配方。内容容量、精度或目标长度质量不合时，保留原加法、RoPE与已验证的长度范围，不由较少位置运算批准端到端加速。

<!-- source-family:SF-2025-ARXIV-2509-19569 -->

若问题是内容与位置在同一residual反复混合，也可保留不同宽度的持久绝对位置（AP，absolute position）与semantic坐标：分别norm和投影，再把两路QK分数与relative bias相加，得到共用attention矩阵；两份value输出回各自residual，FFN则读拼接输入。[受限encoder对照](https://arxiv.org/html/2605.30022v1#S3)因此是坐标与接口分责，不是统计独立、完全解耦或“attention中互不影响”。MLM head只读semantic，只切断最终AP output的直接loss路径，早层AP仍可经共同attention/FFN受语义梯度影响；probe读不出也不证明信息不存在。位置结构与任务能力须分测，额外参数、双路读写/投影、完整预训与超参搜索都付费；短512-token encoder的局部收益及反退不授decoder长context或缓存等价。容量、迁移或净预算不合时保add、concat/gate及原RP/RoPE，不把坐标更整齐签成普遍更强或position-free serving。<!-- source-family:SF-2026-ARXIV-2605-30022 -->

位置与内容相遇的地方也可以是**两位置之间的路径**。RoPE 的固定相对旋转已足以表达距离，并且历史 Key 在写入后可原样复用；但若中间出现的内容改变了当前 Query 应怎样匹配旧 Key，仅改变距离不会表达这条依赖。[PaTH 的受限分支](https://arxiv.org/html/2505.16381v1#S2)让每个位置用自身内容产生一个变换 `I−βwwᵀ`，其中 `w` 为更新方向、`β` 为更新强度；从 `j` 到 `i` 按序组合这些变换。同样相距两个 token，更换中间内容就可能得到不同变换。递增解码可用本步变换更新每个历史 Key，再交给普通 softmax attention 读取；这一版不以此更新 Value，也没有让历史读取消失。对 runtime 而言，同一前缀的不同续写可能需要独立的 Key 状态；兼容旧读算子不等于可以原地改写跨请求共享页。紧凑块计算减少训练时的变换物化，仍不消除成对匹配；原论文的单 H100 内核慢于 RoPE，合成追踪和 760M 模型的结果也不证明任意长度有效。若固定距离已足够，或不能负担历史 Key 的额外更新、版本隔离与回归验收，保留固定 RoPE 和已验证的缓存路径。<!-- source-family:SF-2025-ARXIV-2505-16381 -->

## RoPE的频段与坐标也可以成为设计变量

基础恒等式依赖两端使用相容的旋转族。改变频率、旋转平面、位置坐标或内容条件后，应先重新检查相对关系与历史Key身份，再比较任务收益；“仍然叫旋转”并不足以继承全部性质。

### 固定旋转族、配对读出与部分旋转

相对位置律也可以先由同一个固定生成元定义，再学习旋转平面，而不只调整预设频率。生成元是决定整族旋转的固定矩阵：令反对称矩阵L（Lᵀ=−L）产生G(n)=exp(nωL)，其中exp是矩阵指数、ω为频率；同一L的one-parameter结构与正交性给出G(i)ᵀG(j)=G(j−i)。由两个方向a、b构造的L=abᵀ−baᵀ秩至多为2，二者非共线时为2；L把平面外的正交方向映为零，而它的指数G(n)才是在该平面内旋转、在正交补上保持不变的变换。因此可用两个方向的内积与低rank应用，避免每步构造完整矩阵。[GRAPE的受限设计空间](https://arxiv.org/html/2512.07805v1#S2)须把plane、频率、范数与数值guard一同绑定。这里s=√(‖a‖²‖b‖²−(aᵀb)²)决定该平面的旋转尺度；a、b近共线时s趋零，含sin(nωs)/s等系数的实现须用稳定极限分支。

多个factor相乘时，必须另满足交换条件：只让a_i互正交、再取b_i=Ja_i，不保证整个planes互正交；J表示在预定二维坐标对内旋转90度的固定算子，a_i与Ja_i成对正交，并不意味着不同pair张成的平面彼此正交。应使用真正不重叠的正交planes，或先固定总L再取其指数，不能把任意product当同一个exp。若改用非正交的homogeneous变换统一additive offset，则query乘G(i)、key配G(j)的inverse-transpose才保相对结构，普通transpose不能替代inverse。内容依赖且随queryendpoint变化的phase是另一种rowwise接口，不继承全局平移群或固定历史cache。

全部生成元/正交准备、低rank应用/历史probe、适配训练与位置/旧能力回归均费；有限训练与任务平均不证明长窗稳定或与RoPE同净费。条件、phase或质量失配时，保固定RoPE、明确paired变换与已验位置/cache身份，不由统一group名称批准任意learnedplane、恒定历史memory或无限外推。

<!-- source-family:SF-2025-ARXIV-2512-07805 -->

相同旋转坐标也可提供成对读出，而不只改变频率或旋转维数。对已经旋转的二维pair q=(a,b)、k=(c,d)，原点积为ac+bd；按[官方实现](https://github.com/OpenMOSS/rope_pp/blob/main/rope_pp/modeling_llama_rope_pp.py)所用方向，再将query顺时针旋转90度得到(b,−a)，点积便为bc−ad。若把pair记成复数，二者分别是(a+𝑖b)(c−𝑖d)的实部与虚部；这里明确写出旋转和点积，避免不同共轭约定下“正/负虚部”的名称混淆。保留这两路相位匹配后，分别softmax，再连接并投影。[RoPE++的受限分支](https://arxiv.org/html/2512.07525v1#S3)依赖两路共享原Query参数，才形成相位配对；若另学独立Wq，固定旋转可被参数吸收，不能称凭空恢复丢失信息。频率平均的特征曲线也不保证任意学得Q/K的远距排序或softmax读取，打印式的尺度常数不能当普遍注意力定理。

保QKV/cache而增加输出heads与Wo，和保输出head数却减少QKV/cache，是不同计算/容量合同，不能只按相同cache称全部预算相同。该分支须从头训练，继续长窗训练的token口径也有5B/10B差异；原件仍承认稳定上界外PPL上升，局部退化较慢不等长度外推已解决。新增heads/softmax/Wo、全部预训/续训与质量回归均费，部分RULER/BABILong与YaRN组合反退；共享约束、目标长窗或完整费用失配时，保原RoPE/已验scaling，不把小模型单H200的TPOT/cache点推广成即插即用和服务净收益。
<!-- source-family:SF-2025-ARXIV-2512-07525 -->

上面的旋转恒等式并不要求每个 head 的全部坐标都带位置相位。若把 Query/Key 分成旋转子空间 `q_rot/k_rot` 与其余 `q_plain/k_plain`，只对前者使用 RoPE，匹配就分成 `q_rot^T R_(n-m) k_rot + q_plain^T k_plain`；后一项仍可做内容匹配，而不是被删除的容量。选择旋转比例因而是在同一个 head 内分配位置调制与无旋转匹配的坐标，需要按二维 pair 选择合法偶数维度，并绑定训练时使用的频率/维度配置。[partial RoPE 的受限从头预训练对照](https://arxiv.org/html/2603.11611v1)在所测 1B/8B、顺序/平行 block 与有限训练长度中发现，名义约一成的旋转维度常接近全旋转的最终 loss；这不是证明固定一成普遍最优，更不是允许对既有 checkpoint 直接删去旋转而保持行为。<!-- source-family:SF-2026-ARXIV-2603-11611 -->

完全 NoPE、只旋转极少 pair 与适度 partial RoPE 也不是同一个稳定性承诺：受测 NoPE 在平行 block 及长窗顺序训练中可出现 loss spike，QK-Norm 能缓解，但稳定后仍可处于更高 loss 分支；部分任务和较长长度也保留 partial 与 full 的差异。因此选择应同时验收训练轨迹、目标质量与实际旋转维数，而不是只看是否收敛或平均任务分数。这里线性减少的只是按最大长度预计算的 sine/cosine 表存储，不是 Key/Value cache、整机显存或端到端服务时延；长窗外推仍未验证，既有 full RoPE、已校准的 partial 配置和其他位置方案应按原训练/负载条件共存，质量或稳定性失配时不以表缓存节省覆盖回退条件。

位置偏置还可以是训练阶段的支架，而不必与部署接口终身相同：先让RoPE帮助早期优化，再移除每层旋转，以原训练长度继续校准，使后续网络适应没有显式位置相位的读取。[DroPE的受限分支](https://arxiv.org/html/2512.12167v1#S5)因而既不同于从头训练NoPE，也不是对旧checkpoint直接关开关且保持函数；它产生了新模型身份，旧位置化KV不能未经验证交给新consumer。小模型把末段训练预算改作校准，与已预训模型额外支付继续训练，是不同成本合同；后者还加入QK-Norm稳定，不能将全部变化唯一归因于删RoPE。原长度上的部分loss/任务恢复，不认证所有旧能力或任意长context，有限长文任务亦有低于scaling对照的结果；近对称初始化的理论只解释受限优化压力，不证明训练后的网络永久需要显式位置。应共同保存保留偏置的训练阶段、撤除点、后续数据/预算及稳定化改动，分别验短窗、长窗与旧能力。全部预训、校准和长短窗回归均计费；恢复、位置支持或完整费用不合时，保原RoPE、已验partial/scaling与原checkpoint，不由无显式PE批准无位置依赖、无限长度或免费扩窗。<!-- source-family:SF-2025-ARXIV-2512-12167 -->

不撤除RoPE，固定旋转中也可能形成近乎内容无关的位置偏好；关键在于激活的方向和尺度，而不是上面的撤除训练。若某个 head 的 pre-RoPE Query/Key **activation** 在不同 token 上集中于近似相同方向，且范数与 token-pair 系数变化很小，其二维 pair 的点积可近似为相对位移上的 Fourier 项；幅度与相位近乎不变时，位置曲线便可能主导该 head 的注意力。这里低秩的是受测激活，不是投影权重；仅看到 rank-one、却未控制方向符号和尺度变化，也不足以得到内容近不变的曲线。[受限研究](https://arxiv.org/html/2601.08297v1)的频段干预进一步改变局部位置偏好，但不证明所有模型都依赖同一频段。

该分支不能把 RoPE 变成通用的“语义无关定位器”：自然文本与随机 token 实验采用不同强度阈值，不能据此声称相同阈值下的 OOD 保持；特定 head 的近不变性也不等于整层或最终输出不依赖内容。训练理论只覆盖有共同方向、正交语义坐标与指定频率条件的受限两层模型、目标及优化设定，不认证真实 LLM 都会沿这条路径学会位置规则。频段诊断还增加采样与干预成本，未证明权重压缩或长上下文收益；这些条件未满足时，仍保留一般的内容相关 Query/Key 与原 RoPE 机制，而不据低秩观察删减权重。<!-- source-family:SF-2026-ARXIV-2601-08297 -->

### 从共同频谱到内容条件坐标

把新窗口统一映回训练窗口，是直接的位置插值办法。设扩窗倍率为 `s>1`，将位置 `m` 换成 `m/s`，任意两位置的相位差也会在每个频段缩为原来的 `1/s`，近处词元也不例外。若希望保留短距离上的相位变化，可以按各频段在原训练窗口内转了多少圈分别处理：[YaRN 首版 §3.2](https://arxiv.org/html/2309.00071v1#S3.SS2)让低频充分插值、高频保持原转速，中间频段再逐步混合。这样保留的是高频相位对距离的变化率，不保证模型一定保住短距离任务质量。

相位映射和打分幅度要分别选。[YaRN 首版 §3.4](https://arxiv.org/html/2309.00071v1#S3.SS4)还给注意力打分加一个独立因子：若完整的 Q 和 K 都乘 `sqrt(t)`，点积分数就乘 `t`；只缩放部分旋转维度时，不等价于整行同时乘 `t`。对固定位置集合和固定非恒定打分，`t>1` 会让 softmax 更集中，不能用它解释换窗及换相位后的实际熵。部署须将 checkpoint、频率映射和幅度因子绑定；已有 Key 若按旧规则写入，先核相位及幅度是否相容，再决定能否复用。分别测长文困惑度和原短窗任务；当位置支持、质量或预算不合时，保留已验的统一插值或原窗口。<!-- source-family:SF-2023-ARXIV-2309-00071 -->

对已经训练好的 RoPE 模型，扩大位置范围不必把目标长度上的搜索全变成权重训练。[LongRoPE 首版 §§3.2–3.4、Tables 9–11](https://arxiv.org/html/2402.13753v1#S3)将按旋转频率维缩放和保留一段开头位置不插值分成两项选择：先用校准过的映射适配长序列，再冻结所得 checkpoint，另搜更长窗口的映射；若长窗表使原短窗退步，短窗再单独搜索。初始位置保护的额外收益在作者最长消融设置中未显现，不能写成固定配方。把 checkpoint、目标窗口、频率缩放表和运行时选表规则绑定，切换时检查历史 Key 的位置相位是否仍相容，短窗和长窗任务分别回归。搜索与长训仍有成本；更远的坐标可计算，不保证任务可靠或服务能承载，长窗利用与系统容量按 [Ch22](22-long-context.md#先拆开四种能力) 独立判断。<!-- source-family:SF-2024-ARXIV-2402-13753 -->

即使保持与内容无关的相对旋转，也可以把预设频谱变成共同训练的参数，而不为每个token生成新相位。[LeRoPE的受限分支](https://arxiv.org/html/2607.10134v1#S3)给各频段加入共享的log-scale，令新频率为`exp(alpha_m) * theta_m`；所有层和head共用它，零初始化恢复原RoPE，频率参数独立裁剪且不作weight decay。这样改变的是训练中的位置坐标，最终频率、模型checkpoint、位置解释与已有KV必须绑定，不是部署时任意换一组旋转便保持旧行为。把另一run学得的频率冻结后从头训练，只恢复部分受测收益，说明最终频谱与联合训练路径应分验；低训练内PPL也不认证长度外推，未缩放时该分支的长距表现反而更差，YaRN/插值及温度选择是另外的适配和验收。全部训练/超参搜索、频率与旋转计算、cache重建和短长任务回归均计费，稀疏scale上的loss–compute插值不等真实wall或服务省费；数据、频率身份或外推质量不合时，保原固定频谱、已验证的窗口/scaling与分段检索，不由少量参数、主导频段观察或局部loss改善批准普遍最优频率和无限上下文。

<!-- source-family:SF-2026-ARXIV-2607-10134 -->

距离调制也可以不只使用预设频率：把Query/Key拆成amplitude与phase两路，以前者内积控制匹配幅度，再用后者的token-pair内积决定距离余弦的相位。[受限token-aware phase分支](https://arxiv.org/html/2509.12635v1#S3)改变的是内容怎样参与位置score，不是把RoPE普遍判为失效，也不由logit统计推出softmax后仍能读取有用远端信息。相关期望/方差结论依赖额外分布条件，未闭的普遍方差下界不能作长窗保证；有限PPL改善还须绑定长窗续训与学习率。两路QK、余弦计算、训练和kernel适配都计费，不采“无新FLOPs”或直接兼容高效Attention的承诺。数值、长短窗质量或总预算失配时，保留原RoPE、经校准scaling与分段检索，不因相位可学习便放弃原位置/缓存身份及长度验收。
<!-- source-family:SF-2025-ARXIV-2509-12635 -->

内容相关旋转还可以由每步输入产生角度增量，再累计成prefix相位，使两位置的相对旋转消费这段历史上的增量，而不是只用整数距离或当前token-pair函数。[Selective RoPE的有限分支](https://arxiv.org/html/2511.17388v1#S4.SS1)将短卷积、累计相位与原有线性attention的forget gate组合；旋转保持向量范数，不等保存全部语义，也不替代衰减/遗忘。角度producer、卷积历史、累计时钟、坐标平面及checkpoint须共同绑定，不能只改新query的相位便继承任意旧Key或recurrent state。高学习率可不稳定，phase gate与归一化会改变取舍，所测短窗收益未证明长度外推。全部角度/前缀计算、适配训练、kernel融合及短长窗回归都付费；状态、稳定或净质量不合时，保固定RoPE、原forget gate和已验递推，不由局部prefill倍率或复数解释批准exact softmax与服务SLO。

<!-- source-family:SF-2025-ARXIV-2511-17388 -->

另一条内容位置分支不累计正步长，而让每层的hidden先经小SwiGLU，再由各head映成实数坐标z，以zj−zi代替整数距离送入原RoPE。[RePo的受限继续训练](https://arxiv.org/html/2512.14391v1#S3)因此可产生非单调或重合坐标，却没有重排token、改变causal mask或删减KV；坐标相近也不是语义相关或内部“认知负担”已被测得。层/head的坐标producer、base与继续训练版本须共同绑定，历史Key只能由相容坐标生成，不能把旧整数相位cache直接交给新consumer。有限1B/50B续训、4K到16K的结果不授无限外推，NoPE仍可在个别任务胜出，单token计时也有开销。全部producer/旋转、续训、KV驻留与长短窗和原任务回归均计费；坐标/质量或净预算不合时，保原RoPE、已验scaling和显式检索，不由可学习坐标或局部检索收益批准真实结构、零成本扩窗和服务SLO。<!-- source-family:SF-2025-ARXIV-2512-14391 -->

内容也可以不直接进入相位函数，而先决定位置轴上每一步走多远。对给定query，先用原位置做一次到选定层的Prefill，按query到各句的Attention提出相关性；第二次Prefill保留所有token，只让低相关句在较快旋转的RoPE平面上缩短步长，较慢平面仍近原步。浅深层可消费不同宽窄的相关性图，首个相关句之前保原unit stride，以免开头布局一并改变。这是query条件的位置重映射，不是删除低相关token或压缩KV容量；某个token恢复unit stride也不代表其累计坐标回到原位置。<!-- source-family:SF-2026-ARXIV-2611-09554 -->

这条分支把输入相关性、频段与层的坐标身份连在一起：每层K须由该层实际使用的映射生成，Decode再从对应prompt末坐标连续延伸，不能把第一次探测得到的原坐标KV直接当成第二次结果。[有限两阶段对照](https://arxiv.org/html/2611.09554v1#S5)支持长距检索上的局部收益，却没有让所有QA配置都改善，也未隔开不同reranker的全部差异；选head所用的有标校准、额外Prefill与TTFT都要付费，不把长窗得分提升说成Decode省算或API-only无适配。Query/映射或质量预算失配时，保原RoPE、已验scaling和显式检索；新query使旧token坐标改变时须重算相应位置状态，不能只凭文字相同复用旧相位。

相对 reading-order 距离仍没有唯一指定文本结构：相同 token 序列可以被不同 paragraph 边界分段。将 paragraph、sentence、token 坐标分配给不同 RoPE channel 后，可以只改 paragraph 坐标、保持其余坐标和 token 序列不变，检验结构信号是否影响表示。但“出现压缩”本身不证明模型用了真实层级；[受控研究](https://arxiv.org/html/2609.23551v1)的随机 paragraph 轴也产生 compression。其更强的检查是在每个精确 token distance 内比较 paragraph 位移，再按 pair count 加权，同时对照架构、频段、密度和训练预算匹配、每个训练 step 重采样的随机轴；仅线性距离残差或粗 distance bins 不足以消除混杂，旧 bins 甚至能翻转 WikiText 的符号。

真实与随机层级的 compression depth 差在 Code/WikiText 的区间排零，却在 OpenWebText 的 CI [-.059,.093] 不排零；depth 也不等于可稳定识别的 minimum 位置，更不是已识别内容机制或 Riemannian 度量。实验仅为八层/八头、d=512、context 1024、5,000 steps、三 seed，hardware/dtype 未披露；document-cluster bootstrap 刻画固定 corpus 内的抽样，三 seed 方向不构成正式显著性证明。相对 flat RoPE，WikiText/OpenWebText 还付出小 validation-loss 代价，未测大模型、下游或 serving 收益。故层级坐标改变的是需验收的结构假设；真实结构未胜过 matched-random null 或质量 Gate 失败时，flat RoPE 仍应保留，而非因出现几何压缩就推荐新编码。<!-- source-family:SF-2026-ARXIV-2609-23551 -->

## 多轴与结构坐标需要显式身份

一维reading order只是坐标的一个特例。图像网格、点云和图节点有不同的轴、邻接与类型；将它们都编成一串编号并没有自动保留原几何。下面先检查坐标函数与输入统计，再区分结构图、训练采样和三维类型边界。

结构坐标也能描述序列中的角色。例如十进制加法可以把操作数与答案的同位权数字用任务规则映射到共享的位置编号。模型仍按原 token 顺序施加因果 mask，预测下一位时按位置偏移从已见位置读取对应数字，位置编号只给出可学的匹配关系。同期 Abacus 已使用按数位对齐的学习嵌入。[Position Coupling 的构造](https://arxiv.org/html/2405.20671v1#S5)进一步说明，在单数字 token、操作数补零、答案倒序和可用位置表的约定下，单层模型可以按位匹配并恢复进位条件；其带格式假设的存在性证明与单层无显式位置的反例，不能替代真实训练后的逐长度准确率。验收要分别覆盖位权映射与预测位置偏移、使用到的位置向量、进位链与不同输入长度。任务不能提供稳定对应或位置表超出支持时，仍需保留普通序列坐标和独立任务验证。 <!-- source-family:SF-2024-ARXIV-2405-20671 -->

结构坐标也可保留局部顺序，同时让几段独立证据的摆放顺序不决定读出。[Set-Based Prompting 的受限构造](https://arxiv.org/html/2406.06581v1#S3.SS3)把各并行块的起始位置对齐，保留块内相对位置，再以 mask 隔开不同块之间的读取。共享前缀按原顺序处理，块后读者在固定的后缀顺序下读取这些块。交换整块时，块内输出随之换位，后缀注意力在所声明的数学条件下保持其读出。应只对确实无相互依赖的块使用这个接口，并检验位置、mask、浮点归约和执行内核。若块依赖先后、模型准确度回归或实际耗费不合，保留有序拼接或明确的读取步骤。<!-- source-family:SF-2024-ARXIV-2406-06581 -->

### 连续二维位置编码需要显式坐标身份

在规则图像网格上，先决定每对旋转通道怎样读取横、纵坐标。设两块 patch 的坐标差为 `(Δx, Δy)`，轴向 RoPE 将通道分给两条轴，每一对只用 `ωx·Δx` 或 `ωy·Δy` 作为相对旋转角；它实现简单，两轴的贡献能分别检查，却不会在同一旋转对里表示斜向频率。[混合二维 RoPE](https://arxiv.org/html/2403.13298v1#S3.SS2)让每对通道的角度由 `ωx·Δx + ωy·Δy` 共同决定，多一组可学习方向，不改变由 Q/K 配对形成相对位置的机制。作者在固定训练分辨率下比较了推理网格变化，混合方向在用 DeiT-III 配方训练的 ViT 上优于纯轴向；加绝对位置表有助于部分较小网格，较大网格上的收益却缩小。换 patch 尺寸、采样规则或坐标尺度时应重验，不从可计算的角度推出无限外推；目标网格固定、没有方向混合收益时，轴向编码或已验证的位置表仍足够。<!-- source-family:SF-2024-ARXIV-2403-13298 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23719:start -->
固定二维表或二维 RoPE 在规则 lattice 和有限分辨率下容易实现；连续二维分支把坐标映射为可计算函数，并从代数结构派生 relative relation，使不规则采样或分辨率变化不必重新查表。Position identity 因而要包含坐标系、lattice、函数 revision 与数值精度，而不能只记录最大长度。

例如[WePE的连续坐标分支](https://arxiv.org/html/2605.23719v1#S2.SS1)先把H×W网格的patch中心归一化为u=(j+0.5)/W、v=(i+0.5)/H，再用非零轴尺度映成复数z=c_u u+𝑖 c_v v，这里的𝑖是虚数单位。选定周期lattice后，计算双周期椭圆函数℘(z)及其导数℘′(z)，取两者的实部、虚部形成四维位置特征；经过幅度压缩与投影，才接入模型的embedding宽度。分辨率变化于是改变同一函数的采样点，而不必为每个新网格重新学习一张独立位置表。

函数的加法公式能在非奇异条件下，把两端的℘、℘′组合为相对位移z_j−z_i处的函数值；这是原始函数的代数关系，不保证加入内容、压缩与可学习Q/K之后，普通点积就恰好等于该相对函数。℘在周期格点有极点，近极点处须处理截断、幅度和精度，双周期性也不提供整个平面上的唯一坐标。因此连续可计算为几何外推提供了接口，却不等于已验证的尺度泛化；它同时增加数值敏感性、坐标规范和任务失配风险。exact-v1只支持作者理论假设与实验设置，不保证任意视觉网格或尺度都优于既有方案；稳定性、aliasing或下游质量Gate失败时，应回退二维RoPE、learned table或目标分辨率内的离散位置。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23719:end -->

坐标连续之后，还要重新判断哪些旋转频率真的能区分位置。规则 patch 网格的横向位移只有 `Δx = nP`（`P` 为网格间距）；此时将角频率提高 `2π/P`，新增相位总是整数圈，两种频率在网格上等价。跨视角重投影却可以落在 patch 之间：若 `P = 8` 像素，额外频率在偏移 8 像素时整转一圈，在偏移 12 像素时转一圈半。网格里的冗余频率，到了连续坐标里就能区分块内位移。

[多视角旋转频率的受限实验](https://arxiv.org/html/2612.00223v1#S4)保留粗尺度频带，再分配部分通道给在规则网格上归零的高频。这里还须区分两条路径：Q/K 的相对旋转改变**从哪里读**，V 旋入对应坐标系、加权后由 query 的逆旋转读回，则改变**读出的特征如何对齐**。在作者的 WorldRoPE 视图合成实验中，移除细频带对 V/O 路径的影响更大；把投影吸附回网格或随机置换块内偏移，也削弱了该收益。高频同时放大投影误差；对较宽的投影位置分布求平均会抵消细相位，且并非所有数据和架构同样受益。保留原网格频带作为基线，同时检查投影精度与任务质量；连续坐标能表示细位移，不保证下游读到了可靠细节。<!-- source-family:SF-2026-ARXIV-2612-00223 -->

多模态位置也可以先分配坐标，再按输入统计选择某些轴的尺度，而不把视觉patch数量直接当文字距离。让文字和图像placeholder沿序列轴编号、同一图像的patch共享其placeholder位置并保留行列坐标，便可只伸缩视觉空间轴。[一条受限的模态分轴分支](https://arxiv.org/html/2511.00821v1#S3)再用当前文字/视觉embedding的边缘直方图统计提出有界视觉步长；改变的是position-index geometry，不是增添真实视觉信息或将视觉token从Attention计算中删去。Placeholder到image/grid的映射、轴与通道/频段分配、浮点坐标支持和原checkpoint训练口径都须绑定，不能由文字坐标连续就批准语言能力保持或任意PE接口无损替换。

这类统计只是控制代理：逐维histogram平均熵会受embedding基底、token数量、截断与分箱影响，并非已校准的语义bits或真实空间密度；常数维、空模态与零分母未闭时，不照录唯一缩放配方。部分VQA项或单组件仍会退步，位置可计算不替真实任务验收。作为系统采用条件，统计所读输入、提取层、分箱/尺度和完整坐标映射须进入状态身份；若新输入令旧token坐标变化，就应固定原请求尺度或重算相关位置状态，不静默沿用旧相位KV，这不是原论文已测缓存保证。双模态编码、统计/相位计算、适配训练与短长输入/原语言回归全部计费；统计、坐标兼容或净质量预算不合时，保原固定多轴/二维RoPE和受测尺度，不让较高熵或一个均值分数批准全域对齐与净加速。

<!-- source-family:SF-2025-ARXIV-2511-00821 -->

图像生成还可以让空间频率随去噪时刻变化，而不在整条采样轨迹使用同一外推编码。一条[受限的动态位置分支](https://arxiv.org/html/2510.20766v1#S3)在高噪声与较干净状态间改变PI/NTK或YaRN式缩放的强度，试图让早期全局布局和后期细节消费不同位置条件；它改的是每次denoise的模型输入，不是增加真实图像证据，也不保证原checkpoint在任意分辨率有效。应共同保存二维网格、编码revision、noise-time约定、完整scheduler与缩放轨迹；“动态”不等严格单调，原端点/零频率式未闭时不补成通用可执行日程，更不能靠位置公式可计算签发质量保证。参数搜索、各分辨率全部采样与独立布局/细节评价都付费，作者L40S/28steps/DrawBench的有限对照不证明任意尺度、无artifact或服务SLO。网格、日程或质量失配时，保原受测分辨率、固定已验PE或较保守外推，不以更大输出尺寸覆盖原低分辨率的合理路径。

<!-- source-family:SF-2025-ARXIV-2510-20766 -->

位置表示若由token-feature之间的相似关系生成，也要把输入扰动、encoding连续性与任务不变分开：先由pairwise kernel得到`S(X)`，再由确定映射`Φ`消费它；在feature有界、两映射于实际支持域Lipschitz且归一分母远离零时，才能把feature扰动传播为encoding的范数界。[受限simPE分析](https://arxiv.org/html/2606.17961v1#S3)的token坐标旋转不自动等于原图旋转后的encoder响应，小角连续界也不授classification不变、margin或整网正确。若kernel本身已使`S(RX)=S(X)`，仅消费同一S的确定Φ不能凭空打破该相等；非不变性须来自实际kernel/上游或额外输入，不能照搬相反解释。常数未估或归一近零时，曲线好看也不证明可用稳定界；局部大角反退仍须保。全部相似矩阵/Φ、归一与数值/任务回归均付费；坐标、非退化条件或质量失配时，保既有二维RoPE、离散位置与受测增强，不由连续、相似或更平滑批准通用旋转鲁棒和无损迁移。<!-- source-family:SF-2026-ARXIV-2606-17961 -->

没有天然序号的特征也可以从训练数据估计结构，而不人为规定列的先后：把特征作为节点，以关联或受假设约束的因果估计提出边，再对称化成图，取低/高频谱向量，与各特征的内容 embedding 拼接。[Tab-PET 的受限分支](https://arxiv.org/html/2511.13338v1#S5)以验证集选择位置分量的强度；类别 one-hot 的编码还要聚合回原特征。这里增加的是数据依赖的归纳偏置，不是发现真实时间、唯一因果关系或普遍更优的列顺序。图拟合人口、预处理、节点映射、带符号边与 Laplacian 规范、退化谱的基选择均应绑定，不能把测试人口用于估图后仍声称完全归纳验证。

这条路径需要把谱偏置与内容容量一同比较：原有限对照在固定总 token 维度内，以零填充的位置通道作基线，再换为固定谱信号；它不等额外增加参数，也不是保留全部原 content 维度的比较。更强位置分量可能压过任务信息，部分数据/架构仍退步；样本 CLS 矩阵的奇异值熵不等单个 attention 分布熵，原证明未闭，不能由更低有效秩批准泛化改善。估图、谱分解、验证集调强度、全部训练与独立任务回归都付费，图准备均时不是净端到端收益。结构估计、谱规范或质量失配时，保原无 PE 特征模型、可学习编码或受测树模型，不由关联密集、rank 下降或平均名次批准结构真值和全任务替代。
<!-- source-family:SF-2025-ARXIV-2511-13338 -->

位置关系也可以先定义为图上的扩散kernel，而不只给每个节点一个序号：对同一节点身份下的无向图、对称Laplacian L与有限扩散时间t≥0，取H=exp(−tL/2)，则第i行与第j行的内积恰为exp(−tL)的ij项，把多路径相关性写入原始位置向量的Gram。这个[受限operator分支](https://arxiv.org/html/2606.25293v1#S3)分开了‘编码拥有何种几何’和‘受训attention实际如何读它’：拼到node features后仍有content与可学习Q/K变换，不能把raw内积恒等式授给最终attention权重。跨图统一维数可把保留指定Gram作为压缩目标，但低rank仍丢信息，归一后也须重新声明目标；所印归一与对齐接口未闭，不发布完整exact recipe或继承无条件可辨识/稳定保证。较小维数和不同扩散时间在有限对照中可低于无PE基线，近似薄投影亦不自带任意图保真。精确热核/Gram的分解可达立方费用，近似还支付稀疏多项式步骤、误差核验、全训练与调参；节点对应、几何或质量失配时，保原图、已验谱/随机游走编码与原模型，不由结构内积漂亮批准任务正确、通用图理解或净加速。
<!-- source-family:SF-2026-ARXIV-2606-25293 -->

若同一场景或关系图是从一个底层对象重新抽样得到，增加节点还可能改变旧两点之间的相对编码；例如最短路径能因一条新边发生跳变。归一化读多个离散 token 时，需要分别检查观测是否覆盖原分布、相同坐标对的位置核是否在更密样本上稳定，以及训练样本多少是否足以选择模型。[受限变规模分析](https://arxiv.org/html/2512.12805v1#S3)以独立采样、局部质量下界和平滑读出把离散 softmax 与条件积分联系起来；对支持集敏感的位置编码还须另有跨样本的稳定假设。按节点数缩放的有限步转移概率在特定图采样与度条件下可以稳定，不等任意图的最短路、稀有高权观测或序列因果缓存都可移植。应冻结底源、坐标配对、训练与测试密度、位置核和池化口径，分验同一对读数及实际模型输出；重采样、成对关系、重新训练和留出均付费。密度、图义或质量不合时，保当前样本/尺度下已验的编码与任务对照，不从输入可变长就批准已学习不变量或任意长度泛化。<!-- source-family:SF-2025-ARXIV-2512-12805 -->

训练位置的采样分布也是设计变量，而不只是选择 RoPE 或 ALiBi。一条受限分支在训练时排序采样 `[0,1)` 内的随机浮点坐标，使相同序列长度见到不同间距；推理则用确定性坐标 `(2i−1)/(2 max(n_train,n_infer))`，将训练与测试长度放入同一有界支持。这让训练人口不再只覆盖固定整数步长，却不能从坐标永远有定义推出无限长度质量。[作者小模型实验](https://arxiv.org/html/2602.14050v1)有三 seed 合成任务与 GPT-2-base 对照，也有随机分布失配及下游不改善的反侧，未测生产时延/SLO。作为我们的系统推断：若增量生成真的改变该 `max` 分母，旧 token 坐标随之改变，依赖位置的既有 KV 不能直接沿用，须冻结既定长度口径或重算；当分母不变时没有这一额外失效。该 cache 推论不是作者已测结果，质量、预算或身份无法保持时仍用固定坐标与原编码。<!-- source-family:SF-2026-ARXIV-2602-14050 -->

从二维扩到点云时，坐标参数化与频段分配也须联合验收，而非增加一个空间轴便获得几何等变。[SoPE 的有限对照](https://arxiv.org/html/2602.22716v1#S4)保留序列 index `t`，把三维坐标变为 `r/θ/φ`，再分配 RoPE pairs 并混合多个坐标尺度；`t` 不是观测时钟，相位中的球坐标差也不等欧氏距离或旋转/平移等变。作者室内三维检测中，四轴均分会低于原方案，偏重序列的分配改善；Cartesian 分支加入多尺度也有收益，不能把总增量唯一归球坐标。原点、轴向、角度 wrap/奇点与尺度变换的数值责任仍须由实现显式处理，这是我们的采用条件，不是论文已证明的通用协议；原稿也未完整指定每个变换。频段搜索、坐标规范与训练计费，规划展示不授实机安全或长程泛化；数据支持、数值或质量失配时保留 Cartesian、多轴原 RoPE 或固定离散位置。<!-- source-family:SF-2026-ARXIV-2602-22716 -->

空间坐标还必须说明哪些 token 真正属于这个坐标系。物体特征与指令混在同一序列时，把文字 token 的空间旋转设为零角度，会把它当作位于原点，而不是没有空间位置。一条受限分支将语言与物体空间打分放在不同分量中：物体附加按坐标旋转的向量，非物体附加零向量，因而只有物体之间出现这项额外点积。这改变的是空间关系进入 Attention 的类型边界，不是由位置编码签发对象身份、语言能力或物理行动权限。

[隔离空间分量的有限对照](https://arxiv.org/html/2603.24721v1)支持在所测三维任务中减少两路旋转的干扰，却不能把普通 RoPE 的相对位移恒等式直接赋给非交换多轴旋转，或证明整个模型保持原语言能力。每对象附加表示也不使成对 Attention 变成线性计算；分量、坐标规范、训练和质量校准都计费，去目标属性的诊断仍只检验对应人口。类型/坐标不可靠、质量或成本失配时，保留原语言位置、显式关系或已有多轴编码，而不以局部空间指标批准一般几何等变和部署安全。<!-- source-family:SF-2026-ARXIV-2603-24721 -->

跨模态匹配与视觉内部的相对位置还可能需要不同的旋转合同。在共享坐标RoPE且要求对任意Query/Key都消除视觉空间坐标对文字—视觉打分的影响时，相关rotation operator必须相同；由共享相对旋转恒等式，同一视觉空间轴也就不能再提供非平凡的视觉—视觉位置关系。[这一受限分析](https://arxiv.org/html/2611.13334v1#S3)说明冲突来自两类Attention共用空间映射，不说明所有位置法都应删空间信息，也不把operator neutrality等同几何等距。一个替代分支按Attention配对类型分开视觉坐标，保留视觉内部关系、避免把文字伪装成图像原点；内容匹配和时间位置仍要独立处理。原checkpoint上删旋转与重新训练后的适配是不同实验，局部grounding改善也有OCR等反退。额外位置接口、训练及原任务回归需计费，数据或兼容条件不合时保原多轴RoPE/受验隔离分量，不由条件代数证明签全域质量。

<!-- source-family:SF-2026-ARXIV-2611-13334 -->

## 选择位置接口还要固定任务与训练史

结构可行以后，最后才进入模型选择。相同位置公式可以配上不同训练史、可见长度和内容分布；这些条件若不同，任务差异就不能全部记到位置编码的名下。

因果 mask 本身就给了 decoder 一条学习位置的路径。设一个注意力头对前缀内的 key 打相同的分，只让序列起始符的 value 在指定通道取 `1`，其余取 `0`。第 `t` 个位置能读到前 `t` 个 token，均匀加权后的输出就是 `1/t`。在给定长度范围内，足够宽的 FFN 可以把这个信号映射成位置。如果后续层保留该通道，Q/K 投影还能写出位置差。显式位置表仍然便于控制坐标，隐式构造则依赖起始标记、因果可见范围和网络学到的权重。[NoPE 的构造与假设](https://arxiv.org/html/2305.19466v1#A3)。

评估时应把训练长度内的准确率和超出训练长度的准确率分开。约 107M 参数的同架构对照中，五种位置方案在多数任务的训练长度内表现接近。把合成任务实例的长度分桶上限从训练的 20 扩到测试的 40 后，NoPE 和 T5 relative bias 的外推总体较强。注意力图相似只说明读入分布接近，实际学到的计算仍需干预验证。长自然文本、预训练模型和不同 scratchpad 格式各有自己的测试条件，外推不稳定时应保留已验的显式位置接口。[长度切片](https://arxiv.org/html/2305.19466v1#S4)、[scratchpad 对照](https://arxiv.org/html/2305.19466v1#S6)。

语言的形态复杂度或词序灵活度，也不能单独替模型选择位置接口。从头训练一个没有显式位置编码的encoder，与从已训练模型中移除编码，是不同的干预；前者允许其他计算路径在训练中适应，后者改变了原有训练接口，不能视为从头学习NoPE的同一条件。[七语言RoBERTa的受限对照](https://arxiv.org/html/2511.08139v1#S3)将absolute、relative与NoPE分别预训，relative的语言模型loss较好，却不在每个下游任务都占优；未观察到typology代理与收益的稳定对应，也不证明语言结构不需要顺序或相互作用为零。

比较因而要共同保存语言/语料、分词与真实token曝光、预训目标、位置参数化和训练史，再分报任务与训练稳定性；相同行数不等相同token或信息量，词级形态代理也不自动代表subword输入。NoPE不收敛或probe读不出，不能分别偷换成顺序完全无用或信息绝对不存在。全部分语言预训、位置计算、下游适配、代理构造与独立回归都计费；有限双向encoder和不等训练时间不授causal decoder、RoPE或多语言部署的普遍排序。代理、训练或目标质量失配时，保留已有显式位置接口与任务实测，不由一种语言属性或更低平均PPL批准取消位置机制。

<!-- source-family:SF-2025-ARXIV-2511-08139 -->

位置bias的外推还要检查归一化后保留了多少局部读取质量，而不只看远处坐标是否有定义。在内容score一致有界的受限模型中，相对bias对应的权重尾部可和，才可能让固定窗口在任意长度保有统一的正质量；例如`-c log(1+d)`须有`c>1`。[有限长度分析](https://arxiv.org/html/2611.01472v1#S4.SS3)还表明，`c=1+delta`虽最终可和，在`delta log t`仍小时却近似临界的对数归一，目标长度上的窗口、content尺度与容忍度仍须共同校准，不能仅约束参数大于一。前缀列质量产生的隐式位置修正也不自动避免这份稀释，其固定点和有限迭代要分别验收；更强近窗偏好则可能压掉任务真正需要的远端内容。应分测局部质量、整体loss与远程检索/复制，计全部迭代、训练、校准和长短窗回归；界太松、支持或净质量不足时保原RoPE/ALiBi、已验scaling与显式回读，不由可和、低远距mass或稳定loss批准任意长有效context。
<!-- source-family:SF-2026-ARXIV-2611-01472 -->

可学习的位置接口也不必只为每个相对偏移存一条向量：还可以让函数读取位置对`(i,j)`，输出若干共享关系向量的simplex混合系数；若任务角色随有效序列长度变化，再将可靠可得的`n`作为额外条件。[这条受限关系学习分支](https://arxiv.org/html/2510.04130v1#S5)改变的是关系怎样分配和跨位置共享，不是凭长度提示创造未学会的内容算法；简化线性模型中的关系基数也不是标准Transformer算力或自然任务泛化的证书。软混合若用于旋转矩阵，一般不再是旋转，例如`(I+R_pi)/2=0`可抹去向量，不能继承普通RoPE的保范数性质；非分解的成对函数也不自动支持原query/key独立预旋转与KV路径。关系函数、长度口径、实际operator、训练人口与实现费用须一起验收：预padding让短内容见到长物理位置，按所有评价尺度选择最佳checkpoint又让长尺度参与选择，均不等完全未触碰的长度外推。全部关系制备/学习、padding/成对计算和checkpoint搜索均付费；任务结构、有效长度或长短质量失配时，保普通相对位置/APE/RoPE、较短已验窗口与重新训练，不由存在性构造、conjecture或合成任务曲线批准任意长自然语言泛化。<!-- source-family:SF-2025-ARXIV-2510-04130 -->

位置外推还可不改权重或频率，而按当前输入长度选择压缩到多大的有效位置区间：先以有限语料的PPL曲线校准长度映射，再让初始/近期关系保较细粒度，中段远距关系分组映入较小范围。[LaMPE的受限分支](https://arxiv.org/html/2508.02308v1)用sigmoid拟合映射长度与三段粒度，不让拟合最优PPL成为所有任务的最优坐标；分组会合并距离，近邻/初始预算又挤占中段可辨范围。本文floor与端点印式不齐，不抄唯一recipe，部分长短任务亦退。Input length、三段边界、映射/舍入、模型与calibration语料须共同保存；若新增token改变旧Key所用相位或读取关系，应固定原尺度或重新计算，不静默沿用旧KV。无需权重训练不免校准搜索、相位/分段计算、cache维护和独立长短任务回归；长度、数值或净质量不合时，保原RoPE/已验scaling、较短窗口和显式检索，不由位置映射有界批准任意长有效context或零部署费用。

<!-- source-family:SF-2025-ARXIV-2508-02308 -->

<a id="fire-query-relative-bias"></a>

也可以不为整段输入选择一个共享尺度，而让每个因果 query 按自己的可见范围归一化相对距离。[FIRE v1 §§3.1–3.3](https://arxiv.org/html/2310.04418v1#S3)把 `ψ(i-j)/ψ(max{L,i})` 交给生成 attention bias 的 MLP：`i` 是 query 位置、`j` 是可见 key 的位置，`ψ` 是单调距离变换；短行沿用阈值 `L` 作共同分母，不把少量位差拉满，同一真实位差则可以在两个长 query 上得到不同的 bias 输入。这与上文整段长度共享位置映射不同，也不是 RoPE 预旋转。作者的 NarrativeQA 模型在 8,192 长度上微调后测到 32,768，FIRE 与 Kerple 的重叠 F1 分别为 9.417 和 9.010；GovReport 的另一对照中 FIRE 也落后于 RoPE-PI。应分别验短窗近距区分、远距证据利用及成对 bias 的实现费用；输入有界不保证有效上下文或低复杂度，质量不合时保留已验的位置接口和窗口。<!-- source-family:SF-2023-ARXIV-2310-04418 -->

## 位置有定义之后，还要验证它是否可用

几种机制已经给出了位置进入模型的方式，接下来有两种不同的失败：数学上可区分的远距离关系可能在有限精度执行中消失，坐标看起来不同也不保证模型能在任务中利用这种差别。

### 数学对称与数值位置泄漏

从理想算子进入有限精度实现时，这项对称结论需要重新限定：浮点加法不结合，固定 left-associative 的归约顺序可以破坏一般排列等变性。[受限理论构造](https://arxiv.org/html/2601.16450v1)的无 mask、无位置编码网络仍保留首两个位置交换的对称，也存在长序列表示碰撞；舍入带来的顺序依赖并不等于完整、可靠的位置坐标。这个构造既不证明现实 GPU kernel 都具有同一行为，也不授真实 LLM 的长度阈值或训练可学性，不能用它把显式位置编码当作多余。

因此位置 owner 必须区分三件事：理想算子的排列对称、具体 precision/reduction order 的数值行为，以及模型可稳定使用的位置输入。仅观察到舍入使输出不同，不能证明模型已学会主客体或距离；尚未建立可验证的顺序机制时，仍应保留训练与推理一致的显式位置编码。前面的位置方案也要在实际精度下接受这份检查。<!-- source-family:SF-2026-ARXIV-2601-16450 -->

位置误差可先出现在相位生成，而不只发生在旋转后的 Q/K。混合精度下，只把频率和位置张量转成 FP32，不保证随后矩阵乘法仍在 FP32 执行。Transformers v4.38.2 的 Llama/Gemma 路径在关闭 autocast 的局部计算中生成相位及 sin/cos，最后才把二者转回模型输入 dtype。验收时分开查相位计算和返回后的低精度旋转；前者修复不能消除后者的舍入，也不证明长上下文任务质量。

RoPE 有一个直接的数值检验：把同一段 Q/K 的位置编号共同平移，保持相对距离与 mask 不变，再比较 attention logits。精确运算的结果应一致；旋转和存储为有限精度后，即便先用较高精度算旋转，再把 Q/K 转回 BF16，舍入仍可能使相同位差出现不同分数。[受限长上下文对照](https://arxiv.org/html/2411.13476v1#S2.SS2)中差异在首 token 作为 key 时更突出，随受测长度增长。Packed training 若按文档重置编号，首位更一致，但短文档更少覆盖较大的旋转角度；固定一个共享起点、让其它编号连续是一种折中，它同时改变连接的可见性，不是让误差消失。诊断时先固定 mask 检查数值，再分别比较编号与可见性；不满足模型、数据或短任务验收时，保留原有位置和隔离规则。<!-- source-family:SF-2024-ARXIV-2411-13476 -->

### ALiBi 的有限精度窗口

不同 slope `m_h` 让部分 heads 更偏向局部位置。在线性 bias 的数学定义中，任意有限距离
都有一个实数 score；但 softmax 实际在有限精度上计算。当距离增大到使
`exp(score_h(i,j) - max_score_h)` 下溢为零时，对应连接的 attention weight 会精确变成零。
于是系统形成一个没有在模型配置中声明的**隐式有效窗口**：位置仍可编号、pair 仍被计算，
该 head 却已经无法从远端 token 取回信息。

这个边界不能只由 advertised context length 判断。它同时依赖 slope、dtype、content logits、
softmax/kernel 实现以及是否 clamp。其系统含义是：

- “位置函数在该距离有定义”不等于“有限精度执行仍保留可观测连接”；
- 只看平均 perplexity 可能掩盖少数 heads、特定距离与 retrieval slice 的失效；
- 若设计本意就是局部 Attention，显式 window/sparse mask 通常比先计算再依赖 underflow
  更容易定义语义、节省工作并测试边界；
- clamp bias、调整 slope、对距离取对数或 soft-cap logits 都是在改变归纳偏置，不能被当作
  数值上等价的通用修复。

2026 年一项小规模实验在若干 ALiBi pretrained models 与 148M decoder 训练中观察到这一
failure mode，也发现默认 ALiBi 在部分 retrieval 设置中仍是强 baseline，多个缓解方案并不
稳定叠加。因此这里沉淀的是 `Status: Experimental` 的数值契约与验证方法，而不是“ALiBi
已失效”或某个替代方案已经胜出。旧方案在训练窗口、目标 dtype 与实测 retrieval 范围内仍然
成立；超出这些条件时才需要重新校准。

## 从坐标可辨识到行为可验证

### “可计算”还不等于“可唯一辨识”

RoPE 在任意整数位置都能计算旋转，因此比固定 learned table 更容易延伸；但表示是否唯一还取决于频率、有限维度、token projection 和判定协议。需要分别检查 position inversion/aliasing 与 token inversion/aliasing：同一表示可能无法唯一恢复位置，也可能让不同 token-position 组合在所用 protocol 下不可区分。

这个边界不是说 RoPE 必然失效，而是说多 head、多 layer 或更长公式定义本身不能自动消除表示碰撞。实际系统仍需在目标长度、dtype、频率配置和任务上验证；碰撞或行为退化时，回退训练窗口、缩放/重训、分段 Context 或显式检索。理论协议与作者 indexing 实验只限定其假设下的表示能力，不证明所有真实模型都达到最坏情形。

<!-- source-family:SF-2026-ARXIV-2605-15514 -->

位置表示从固定或旋转编码走向更长窗口时，必须区分静态相关、训练过程中通道如何形成，以及删除或扰动该通道后的因果效果。最终 probe 相似不等于模型真实依赖该位置通道，外推长度也不等于可用信息距离同步增加。

调整 RoPE 的频率坐标，与对 attention signal 的谱幅度乘一个平滑窗，也是不同对象：前者改变旋转相位，后者改变对应分量的幅度，不能把连续高通滤波的 sinc/ringing 论证直接赋给 frequency initialization。[CoPE exact-v1](https://arxiv.org/html/2602.05258v1)提出低频软变换并给出有限长窗对照，但其幅度窗证明不认证频率替换的普遍等价；精确默认比例叙述不一致时，不应拼成可执行配置。初始化替换、64K continued pretraining 与推理期 YaRN 扩窗需分别记录身份和成本，所谓 drop-in 不等于无再训练验证；GPQA 等切片仍可低于 hard clipping。变换失配、短窗质量退步或成本不值得时，保留原 RoPE 频率、已训练窗口、经独立校准的 scaling 或分段检索，不由长窗平均收益覆盖这些共存边界。<!-- source-family:SF-2026-ARXIV-2602-05258 -->

检验频率是否合适，还可先声明任务要保留怎样的依赖距离分布，而不只看最大context。一个[受限RoPE分析](https://arxiv.org/html/2607.07678v1#S2)以单频contrast utility及field admissibility提出位置通道的选择条件：依赖宽度为W时，π/W是该理想代理的最优频率，不是训练必到的解或多频LLM的全局最优。Position Interpolation也只有在目标依赖measure确实随长度同比自相似时才保持所定义utility；只是把序列拉长、保持固定offset或改变检索目标，不能继承同一结论。受控block/retrieval对照区分了这些目标，BPE互信息只提供自然文本的近似线索，teacher-forced算术和整体PPL仍不替自由生成。数据/依赖估计、频段与插值配置、训练和独立逐任务回归全计费；依赖形状、数值或真实长距质量失配时，保原RoPE/受验scaling、训练窗口与分段检索，不从单频代理峰值或更长公式定义批准普遍长度外推。<!-- source-family:SF-2026-ARXIV-2607-07678 -->

RoPE 也可以不改频率，而限制每个二维通道参与匹配的距离：超过该通道波长后，将它对 QK logit 的贡献置零，再对汇总 logit 做 softmax。这不是屏蔽整个远处 token，Value 与历史仍可由低频通道读取；scaling 改频率时阈值也须重算。一个实现按16个 head 维度共用组内最大阈值，跳过全被裁掉组的 QK/key 读取，临界组再 mask；它是分组近似，不是 dense 算子等价，也不减少 KV 容量。

周期重复不证明真实 head 只在第一周期内使用通道。[WavePrune v1](https://arxiv.org/html/2610.06963v1)中，Llama3.1-8B 的检索 head 借高频通道读取远超波长的内容，裁剪后退步，多种缓解未恢复；其他模型平均改善亦掩盖任务回退。应按模型/head/频率/检索距离验依赖，分别测 kernel 时间和任务质量，付出阈值、专用 kernel 与可能重训成本。原件 A100/BF16 kernel 测量不授全服务 SLO；远距信号删除未验时，原 RoPE/dense、已校准 scaling 与分段检索仍成立。<!-- source-family:SF-2026-ARXIV-2610-06963 -->

更复杂的位置机制可以改善长度泛化，却增加数值精度、频率别名和训练—推理不一致。消融或长序列行为不稳定时，应回到已训练窗口、分段 Context 或显式检索；绝对、相对、RoPE 与 ALiBi 仍是不同 workload 下的条件分支。

### 隐藏坐标的相似不能替代输出分布的几何

前面的 aliasing 检查问编码是否保留了可区分关系；这里再问：换一种内部坐标后，观察到的距离变化是否真的对应行为变化。这是评价位置干预的边界，不是另一种位置编码方案。

<!-- semantic-body-binding:SF-2026-ARXIV-2609-11063:start -->
在固定模型、固定基底内，用 cosine 或 Euclidean distance 比较带位置信息的 hidden state，是便宜而有用的实现诊断；但它隐含了“隐藏坐标本身可比较”的旧约束。只要对隐藏空间做一个由下游权重抵消的可逆重参数化，hidden-state 距离就可能显著改变，而 next-token 分布完全不变。因此，跨层、跨 checkpoint 或跨实现比较位置表征时，隐藏空间对齐只能回答“坐标是否相似”，不能独立回答“行为是否等价”。

行为层的比较应转向模型实际提交的 categorical next-token law：在词表、tokenization、上下文和输出粗粒化方式一致时，可用 Hellinger distance 或其局部 Fisher–Rao metric 衡量小扰动造成的输出变化。这个接口把位置条件化后的内部状态投影到可观察行为，但并不反向证明某个唯一位置坐标，也不取代 hidden probe 对具体实现的诊断；两类测量回答的是不同问题。

Fisher geometry 还可以把“以最小输出扰动完成一次局部编辑”写成自然梯度式控制问题，但代价是估计度量、阻尼与矩阵自由求解，有限幅度编辑还必须重新线性化。理论下界可能在真实模型上很松，输出一致也可能掩盖任务层面的长程失败。因此 fallback 仍是：在固定基底内保留 hidden probe，同时执行直接的输出分布、长度外推与下游任务测试；没有这些交叉证据时，不把几何对齐提升为位置机制已被因果使用的结论。该边界来自一组受控路由编辑和数学构造，不能外推为任意模型、任意尺度的全局保证。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-11063:end -->

## 工程约束

位置机制会影响多个系统边界：

- `T_max` 或 RoPE 配置必须与 checkpoint 一致。
- KV Cache 必须与生成缓存时所用的位置变换和 position ids 保持一致；position index 错误会污染后续 Decode。
- Prefix reuse、sequence packing 和 sliding window 必须正确维护 position ids。
- Padding、left padding 与 right padding 可能改变 position id 构造。
- 扩展 context length 不能只修改配置，还要验证模型有效利用和系统容量。
- 对 score-bias 方案按 head、distance、dtype 观察 logits、非零 attention fraction 与 retrieval，
  不能用“kernel 没报错”证明远距离仍可访问。

这些问题说明 position id 是模型运行时状态的一部分，而不是 UI 层的 token 序号。

## 本章在知识树中的位置

```text
Embedding X [B,T,d_model]
-> add / apply position information
-> positioned states [B,T,d_model]
-> Q/K projection and Self Attention
-> Long Context constraints
```

这张图表示概念依赖，不要求所有位置机制都先改写 `X`：绝对位置向量在输入端相加，RoPE 在 Q/K 投影后旋转，ALiBi 则在 score 上加入距离偏置。本章负责这些接入方式；第14章会展开它们所连接的完整 Attention 计算；第22章再讨论长度外推、计算、KV Cache 和有效利用的联合约束。

## 自检问题

1. 为什么没有位置机制的 Self Attention 对输入排列具有对称性？
2. Learned absolute position 的 table shape 是什么？
3. Sinusoidal encoding 为什么使用多组频率？
4. 公式可以计算更远位置，为什么不保证模型能有效外推？
5. Relative position 与 absolute position 把关系放在不同的什么位置？
6. RoPE 对哪些张量执行旋转？
7. `R_m^T R_n = R_(n-m)` 表达了什么相对关系？
8. Causal mask 和 Position Encoding 分别约束什么？
9. KV Cache 为什么必须维护正确 position index？
10. 为什么 context extension 不属于本章的单点结论？
11. 为什么一个数学上有定义的 ALiBi score 仍可能在有限精度 softmax 中形成隐式窗口？

## 小结

Transformer的并行内容匹配不天然提供一份可控的距离坐标；mask和局部结构虽可引入顺序信号，也不能代替对其可用性的检查。Position Encoding通过绝对向量、相对score或Query/Key旋转，显式提供可追踪的顺序结构。

Learned 与 sinusoidal absolute encoding 在输入端加入位置，relative representation 直接改变 pair 交互，RoPE 则用旋转让点积依赖相对位移。它们解决“模型如何看到位置”，不单独解决“模型能否有效使用任意长上下文”。

位置与 mask 决定一项分数如何受位置影响、这条边能不能参加竞争；它们没有决定读回的内容。[Ch14 Self Attention](./14-self-attention.md) 将把可见的分数按行归一化，再用所得权重读取 Value，得到新的上下文表示。

## Review notes

- Transformers v4.38.2，[2024-W09](../../papers/2024/weekly/2024-W09/README.md)：[确版 Llama](https://github.com/huggingface/transformers/blob/v4.38.2/src/transformers/models/llama/modeling_llama.py#L134-L146)、[Gemma](https://github.com/huggingface/transformers/blob/v4.38.2/src/transformers/models/gemma/modeling_gemma.py#L110-L122) 和 [#29285](https://github.com/huggingface/transformers/pull/29285/files)；旧版已有 FP32 操作数。只采 autocast 区域与返回 dtype 的边界，未跑数值或质量回归。

- SF-2025-ARXIV-2511-17388 — Daily2025-11-25补Nov24；2+2+2=6，exact-v1 §2–4.1/4.3/6必要，仅输入增量累计相位/状态身份差额深入，不采用未闭RFF等价/variance或普遍rotate+gate必要性。保370M/35B/context4096/五lr-holdout选择、部分反退/高lr尖峰/gate-norm联动、B200B1局部吞吐与未测length-extrapolation/全费；未核代码/复现。完整PRE/POST仅本日实际层。

- `SF-2025-ARXIV-2511-08139` — Daily2025-11-13补Nov12，exact-v1 §2.1/3–6/Limitations/AppA2及B对应表，2+1+2=5；仅训练史与语言typology代理不能单独裁PE的具体差额深入。保七语言21个RoBERTa、每语100Mlines非等token、五次下游非五预训、morph/order不同proxy与词/subword口径、NoPE不收敛/超参偏PE、relative非全task胜及H100约16/45h全费；不授decoder/RoPE无用、零相互作用或probe阴性即无信息。未核代码/图像素/复现；完整PRE/精确位/SAVE/fullselfread/sole实际POST仅本日后到真实层，不预签。

- `SF-2026-ARXIV-2606-25293` — jun26-a，Daily2026-06-26补Jun25；exact-v1 III-A1–G/IV-A–D/TI–III/V必要，2+1+2=5；只无向对称L的raw half-time kernel factor与Gram-v-attention分责。III-D半时归一误认全时cosine，二节点t1 off .4621≠.7616；III-E ABᵀ SVD的n×n因子与n×d右乘维度未闭，不私补实现。保d/t反退、prior-work非matched、谱分解/近似误差及全费，不授compressed a.e./gap-stability或AI4S域结论，未核补充证明/代码/运行；root R75实际owner/逐字PRE并授本窄位，实际SAVE、完整新增/两肩/本注自读后交唯一非writer actualPOST，不预I。

- `SF-2025-ARXIV-2510-04130` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R148 exact-v1 S3–7/AppC/D1–4/E及原式/表III–VI必要，不第二Methods。只关系分配函数/共享向量、有效长度条件与已学operator分责；保POLA去content-QK/softmax/V、disjoint LRC非代数rank/SRC iff仍conjecture、D1/2漏交叉块与D4Infinity/finitecodomain未闭、soft mixture非正交/独立KV不可照搬、padding长物理位/全scale选checkpoint及全部费用。不采完整强proof/自然语言LG保证或净速；未核图像点值/代码/训练复现，PRE/SAVE/POST仅本日canonical真实后到层。 root R155唯一actualPOST已通过，指定正文/本人注窄位释放；本尾仅同步既成末态，不重研究/正文或预DAY。

- `SF-2025-ARXIV-2509-19569` — Aristotle，Daily2025-09-26补Sep25；46→Einstein39精确日门/首次2+1+2=5通过。[ExPe exact-v1](https://arxiv.org/html/2509.19569v1)§2–5/T1–4/B:T5–7/C:T8–9与F1/F2直接caption必要。仅固定宽度下每层Q/K输入坐标覆写、Value与residual分责；保ExQPE Eq5维数/索引未闭、Q/K笔误、fp16可表示数反例、目标dtype碰撞、T2/T7同ev4不合、短长缩放/任务反退与完整数据/预训/搜索/注入/回归费。不授原embedding无损、精确量化配方、任意长context/指令模型/全系统加速；未核A背景综述/D额外图像素、代码或复现。Einstein43当前owner/完整原三项purePRE通过，root本轮actualfresh独立新窄授；作者52已原稿真实SAVE并完整新增/两侧与binding/本人注及保护组自读、限定diffcheck通过，Einstein46本项soleactualPOST已通过，指定正文/本人注窄位生效释放。本注仅同步既成态，不授DAY。

- `SF-2025-ARXIV-2509-12635` — author18，Daily2025-09-18补Sep17；[TAPA exact-v1](https://arxiv.org/html/2509.12635v1)§2–4/Limitations/A/G/H必要，2+1+3=6，token-aware phase位置接口/理论执行反侧深入。保A1与Schwartz density差异/常量iid反例，不采Thm3.3普遍variance floor/softmax或远端语义保证；Llama3-7B/Pile训练LR不同、PG19续训与zero-shot反侧、two-QK/nonflash/额外运算全费，未回填current retrieval或已实现高效kernel，未核图全部点/代码或复现。

- `SF-2026-ARXIV-2605-30022` — Daily2026-05-30补May29，2+1+3=6；exact-May-v1必要Source R63、当前owner/A42原PRE R70通过，只分路persistentresidual/共同attention与MLM消费范围。保早层间接梯度/参数共变/probe非无信息/局部反退与全费，不授长decoder/cache。未核实现/复现。root明确授本单段+本人note，作者实际保存，reader R73 一次完整新增/直接两侧/本人note真实POST通过，窄位释放；仅行政同步既成事实，不重复Source/POST。

- SF-2026-ARXIV-2604-18603 — Daily2026-04-23补Apr22；[exact-v1](https://arxiv.org/html/2604.18603v1#Sx4.SSx2) Methods attention/position/architecture/training/eval、Results argmax/自然语言MLM与Discussion/limitations，2+1+2=5，为方向可见集合/双softmax长期差额深入。保128→64子head/普通64head差异、RoPE拆前施加、NoPE外推反退/长对照p=.15，不授无损full attention或单kernel端到端加速。root必要Source/11日期与18603官方OAI组合/实际owner/修正锚PRE通过，按窄lease保存本人两段及本注；root非作者实际正文/完整邻接/本人注POST通过，指定窄lease释放；作者仅行政同步并读回，未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2603-11611` — Daily补查 `2026-03-14`；[exact-v1](https://arxiv.org/html/2603.11611v1) §3–6、A/B/C与Table4；2+1+2=5。root 非准备者实际必要原证、Ch13完整局部/Ch12–14交接及逐字PRE通过；root窄写后，非写入者 mar14_supplement 实际顺读新增/完整邻接及本人末注并回对原证，POST通过，窄锁释放，不授DAY。只采旋转子空间容量分配与从头训练 stability/quality 分账；不采通用一成最优、已有checkpoint删维等价、KV/整机显存或服务时延收益。受限训练/任务反侧近文，未核代码或复现实验。

- `SF-2026-ARXIV-2601-16450` — Daily `2026-01-27`；[exact-v1](https://arxiv.org/html/2601.16450v1) §2.2–4.2 与 §5.1 构造开头。3+1+3=7，深入只修正精确算术对称性移植有限float时的条件；fixed left-associative、ties-even、正确舍入exp/ReLU属于该网络定义，首二交换与长序列碰撞反侧保留。不采用一般GPU归约、实际LLM长度阈值或舍入替代位置编码。root必要原源/具体owner写前核通过并授窄锁；root实际22/31/33/35与32–42前后交接非作者POST通过，日级Gate待验。未运行代码或复现实验。

- `SF-2026-ARXIV-2601-05807` — Daily `2026-01-13`；exact-v1 §3–9。采用编码与fusion共同验收的条件分支，scalar gate不是普遍featurewise融合；paired小encoder classification与跨corpus长度混杂保留，不授generative长Context收益。未复现；root必要源/owner写前通过，实际写后待复核。

- [Local mixing without explicit PE v1](https://arxiv.org/html/2609.38109v1) §III–VI、Appendix A；Daily 2026-09-30。只采用局部相关、Q/K对齐与expected recency的条件解释；无显式PE不等无顺序，有限实验不证明任意长度，未复现。

本章完整推导 absolute、relative 与 RoPE 的机制差异，并将 causal mask、context extension 与位置机制分开。后续 Review 任何 RoPE scaling 或最大长度结论都应移到第22章，并针对具体模型与训练分布核验。

Primary-source 校验入口：

- Ashish Vaswani et al., "Attention Is All You Need", 2017: https://arxiv.org/abs/1706.03762
- Peter Shaw, Jakob Uszkoreit, Ashish Vaswani, "Self-Attention with Relative Position Representations", 2018: https://arxiv.org/abs/1803.02155
- Jianlin Su et al., "RoFormer: Enhanced Transformer with Rotary Position Embedding", 2021: https://arxiv.org/abs/2104.09864
- Christopher Schröder et al., "When Attention Goes Blind: Numerical Failure in ALiBi Positional Encodings"（Status: Experimental）, 2026: https://arxiv.org/abs/2608.03994

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-21249:start -->
- `SF-2026-ARXIV-2606-21249` — Daily `2026-06-20`；primary `arXiv:2606.21249v1`；Books review `books-review:SF-2026-ARXIV-2606-21249`。

  **已吸收的语义增量：** 位置表示的训练动力学需要区分静态相关、训练演化与因果消融，最终 probe 相似度不能证明模型真的使用该位置通道
<!-- daily-books-trace:SF-2026-ARXIV-2606-21249:end -->

- `SF-2026-ARXIV-2602-14050` — Daily `2026-02-18`；[exact-v1](https://arxiv.org/html/2602.14050v1) §3/Algorithm1、§4必要对照/反侧。2+1+2=5，训练随机间距与推理max-length坐标具体差额深入；只采用有界支持/有限实验，不授无限长度质量，cache分母改变的重算责任明确为系统推断。root必要源/actualowner PRE通过，实际正文/邻接与末注经root非作者POST通过，窄锁释放；未核实现或复现，非日级验收。

- `SF-2026-ARXIV-2601-08297` — Daily `2026-01-15`；[exact-v1](https://arxiv.org/html/2601.08297v1) §4.1–4.2/Eq9–10、4.4 与 §5.1–5.3/讨论。2+1+3=6，特定 head 激活方向/范数近不变→Fourier 位置曲线的具体缺口深入；不把 activation 低秩当权重低秩、不同阈值 OOD 当同强度保证或受限训练定理当 LLM 普遍规律。频段反侧、成本及旧内容相关分支保留，不采未来压缩/长上下文收益。未运行代码/复现实验；root 实际必要原源及 owner 写前核通过并授窄锁，root已实际核正文、前后交接及末注，非作者 POST 通过；日级 Gate 未授。

- `SF-2026-ARXIV-2602-22716` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22716v1) §4–5必要方法/消融，2+1+3=6；fresh非旧作者独核prepared原证与actual owner，3D坐标×序列/空间频段预算差额。均分反退/Cartesian控制、序列index非clock、非几何等变、数值条件与搜索训练费用近文；root授Ch13窄写ownership，作者实际正文/完整邻接顺读，root非作者实际正文、完整邻接及自身末注POST通过，窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2603-24721` — [exact-v1](https://arxiv.org/html/2603.24721v1) §3–4/T1–5、A Eq11–30及B.2；仅IGRE附加空间分量/非对象零向量接口。非交换多轴的精确相对/几何保证隔离，线性输入不是线性Attention，ASR及Δx/Δy条件人口/训练费用保留。未核artifact/复现或生产SLO。

- `SF-2026-ARXIV-2606-17961` — Daily2026-06-18补Jun17；exact17961v1，消费sole§108必要3–8/10–12/T1–5。仅有条件feature-to-encoding Lipschitz与invariance/stability/task分责，Prop1 Φ可破同S相等的理由不采，不扩医学应用。ViT4encoder/4head/d256/no rotationaug、Fashion30°23.84<learned32.84/Shapes大角反侧、未估L/归一δ与hardware/precision/seeds/SLO未披保留；原5不变，未核code/复现，sole§115完整PRE通过，实际SAVE/selfread，待sole实际POST。

- `SF-2025-ARXIV-2510-20766` — Copernicus，Daily2025-10-25补Oct24BJT；exact-v1 §3/4.1–4.3/5必要，原2+2+2=6，noise-time内空间PE条件身份具体gap深入。只动态缩放分支/受测边界，不采Eq11必单调、Eq12两端log1分母0/13k0未闭日程或任意尺寸质量；保L40S/28steps/FLUX3072/250DrawBench及全部search/sampling费，未核像素/实现/复现。整体PRE/真实SAVE/完整新增邻接本注自读/sole actualPOST仅同日canonical后到层，不预签。

- `SF-2026-ARXIV-2611-01472` — nov04_daily_author，Daily2026-11-04窗Nov03，原2+1+3=6，理论采用域深入。首次必要exact-v1/currentnotice与arxiv.content/findable/v1 registered联合日界有效，实际读域/原件详本日RESEARCH E67：§2–5核心/7限制、B1完整与B2 dilution短证明、C2–3 far/power有限界完整证明、E1/E5–7协议与直接反侧，未全B3–7/iid/finiteiteration形状证明、全部附表/注册原日志/代码或复现。仅尾可和-v-有限目标长度的窗口质量，保boundedcontent/fixedrho、临界delta log t慢过渡、极松界/内容相关、fixedpoint-v-finiteiteration及loss-v-retrieval分验；c>1组far增长未达预设、margin非最小且ALiBi更优、低mass不保远检索与全部训练/校准/采样费用。公开freshhistory总结不冒独立prereg验证，原shape声明不冒全证明通过。root实际Ch13设计表/关系学习两肩与完整小稿PRE授位，本人仅指定一段+唯一marker/本人注真实SAVE；完整新增、前引导/表格及后关系学习/causemask交接已自读，待root actualPOST，不预I/DAY。

- SF-2025-ARXIV-2511-03645 — Faraday，Daily2025-11-07补Nov06；Intensity-coordinate exact-v1 §1–5/全部预处理、架构、统计与T1–3必要，2+1+2=5，MODEL-POSITION-ENCODING具体输入先验gap加深。仅保rawsignal并预乘均值强度×绝对坐标，保零/带符号抵消、单位/归一与padding、fold相关/非显著反侧及全费；不采普遍稳定、医学真值/临床使用、净速或长context。Oct31 repo/README commit非历史public日，未核像素/实现/训练复现；sole完整PRE/root精确位/真实SAVE/selfread/同solePOST以后到canonical真实层，不预签。

- `SF-2025-ARXIV-2511-00821` — Sagan，Daily2025-11-05补Nov04BJT；[OMEGA exact-v1](https://arxiv.org/html/2511.00821v1)§3–5/Eq1–12/T1–3、A1–6/Eq13/T4–5及B说明必要，2+1+2=5。仅模态分轴/统计提出有界visualstep与统计输入身份，保边缘熵非语义密度、映射/零分母/基底敏感、单组件及fine-tuned反退和全费；KV重算仅本人条件推断非作者实验，不采完整ratio recipe/任意PE兼容或净速。图只caption/文字、未核示例像素/代码/训练复现；完整PRE/root精确位/实际SAVE/fullselfread/sole磁盘POST只本日canonical真实层，不预签。

- `SF-2026-ARXIV-2611-13334`：Daily2026-11-12，2+2+2=6；R45标准必要，仅shared-coordinate RoPE的crossmodal operator neutrality与nontrivial intravisual冲突/配对类型分责差额深入；保任意q/k假设、neutrality非几何等距、pretrained干预与clean-start训练分开、有限2/4B/seed及反侧，不授任意位置法/视频结论。未核代码/复现。

- `SF-2025-ARXIV-2511-13338` — Daily2025-11-19补Nov18BJT；[Tab-PET exact-v1](https://arxiv.org/html/2511.13338v1)S3–7/T1–3/A9及A2.2/A4/A6.3，2+1+2=5，图谱偏置/rank解释差额深入；sole R572另核A1.1/A5有效层复用。只数据估计图→谱PE拼接/固定容量→验证选择/分任务验收，保signed谱与train-only人口未明、CLS奇异值熵-v-attention熵证明缺口、归一/展开与CV表口径、强α/个别任务反退及全费；不采rank泛化定理/真实因果/普遍优于树。未核全部图像素/代码或训练，PRE/SAVE/实际POST按本日canonical后到事实，不预签。

- `SF-2026-ARXIV-2607-07678` — Daily2026-07-10补Jul09；exact-v1 §2–5/两定理陈述与retrieval/arithmetic反侧R48必要，2+1+2=5，仅dependency measure-v频率/PI资格差额。保单频proxy非多频最优/训练必得、fixedoffset-vrelativegold、BPE近似/teacherforced与全费，不授任意长度正确。未核全proof/代码/训练复现；R59完整PRE/窄位后实际SAVE/selfread，sole actualPOST只以后到本日REVIEW真实层生效。
- 2026-11-14：2607.10134v1（LeRoPE）原6标准必要核§3–7/9及A1配置/重复范围，仅采用shared log-frequency训练与最终频谱/训练路径/推理扩窗分责；保固定频率只部分收益、naive长外推反退、6ND插值非wall，不核全部梯度proof/代码或授过训大模型普遍性。Owner MODEL-POSITION-ENCODING，原相对几何与token-aware phase完整肩部不改。

- `SF-2025-ARXIV-2512-07525` — Daily2025-12-10补Dec09；R28 exact-v1 §3–5/Eq1–5/T1–3及D1–2/Limitations直接外推反侧有效复用，2+1+3=6；仅共享Wq相位配对/EC-v-EH预算差额深入。保376M/776M/4k-32k、5B/10B矛盾、from-scratch/外推与分项反退和全费，未核其它附录/像素/源码复现；完整PRE/真实SAVE/fullselfread/solePOST以后到事实。

- `SF-2025-ARXIV-2512-12167` — Daily2025-12-17补Dec16，事前2+1+2=5；exact-v1§3–5/7与定义/Thm3.4条件、T1–3标准，仅训练scaffold撤除/校准及位置consumer身份gap深入。保0.5B16B中14+2与SmolLM600B后额外30/60/120B＋QKNorm、1.7B/7B20B、GovReport反侧/全费；不采近对称理论泛化、零额外训练/无限长度或原函数全保，未核全proof/附录/代码复现。完整PRE/真实SAVE/自读/sole actualPOST后到为准。

- `SF-2025-ARXIV-2512-07805` — Daily2025-12-10补Dec09，2+2+2=6，writer§234/soleR367 exact-v1§2–6/C短定义标准充分复用，仅固定skew低rankplane/GL配对与真实交换条件gap深入。保d4 a1=e1/a2=(e2+e3)/sqrt2使a1·Ja2非零/commutator.5的弱Prop反例；不授AP的ψ端点/phase差一/g符号未齐或AP全局group，亦不把有意rowwise当假反证。保T1/T2局部退/variant标签未唯一、50BFineWeb/context4096及全准备/训练/历史扫行费；未读全部proof/附录/后版/像素/源码或复现，不授kernel必错/稳定/净速；PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-14391` — Daily2025-12-18补Dec17；same sole R40 exact-v1必要标准、writer另读§3.1–3.2式4–7，仅自由实数坐标producer-v-累计/探测映射gap深入，2+2+2=6。保非单调/重合不是语义真值、mask/KV不删、1B50B/4H100/4K→16K与NoPE反退/单token开销及全费；未核代码/复现，不采认知测量、无限长或服务净速。完整PRE/SAVE/selfread/actualPOST按本日后到事实。

- SF-2025-ARXIV-2508-02308 — Maxwell，Daily2025-08-06补Aug05；exact-v1§3–4/AppC必要，2+1+2=5，仅inputlength→mappinglength/三段index粒度消费者gap深入。保PG19校准、Llama2/3、0<s1+s2<m≤l、Eq7/9floor差1与AppC QKpass未闭/完整decodecachefee；不授PPL最优即任务最优，未核代码复现，PRE/SAVE/POST依实际。
- SF-2025-ARXIV-2512-12805（Experimental theory）：[exact-v1](https://arxiv.org/html/2512.12805v1) §2–6/A.9/B.5/E.1，R446。只支持集、两点RPE与模型泛化分责；保小半径/尺度、指数重权罕点、图条件及图Eq2/有限worst-case估计差，未核生成器、实现或复现。不授通用长度外推或最短路径禁用。
