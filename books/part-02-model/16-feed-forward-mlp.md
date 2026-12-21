# 第16章 Feed Forward / MLP

**Knowledge Tree:** Part II 模型：一个 Token 如何变成答案
**Stable Knowledge Node ID:** `MODEL-FFN`
**Legacy Chapter:** Ch16
**Status:** 本版定稿

**Roadmap Intent:** Attention 负责信息混合，MLP 负责非线性变换与知识存储。

## 本章要回答的问题

第15章已经让多个 Attention head 读取上下文并合回同一个 hidden state。为什么每个 Transformer block 还要加入参数量和计算量都很大的 Feed Forward Network？MLP 在 token 维度上不交换信息，它究竟提供了什么？

本章的核心判断是：**Attention 负责跨 token 路由，MLP 负责对每个位置的上下文状态独立执行高容量非线性变换。**它可以形成任务相关特征和事实关联，但不能被简单描述成可逐条读取的人类知识数据库。

本章使用 `B` 表示 batch size，`T` 表示 sequence length，`d_model` 表示 hidden dimension，`d_ff` 表示 MLP 中间维度。

## 只有 Attention 会缺少什么

Attention 的核心输出是 Value 的加权组合。给定 attention weights 时，它对 Value 是线性读取；但 Q/K 随输入变化，经过第14章的 softmax 后，整个 Self-Attention 已经是输入的非线性函数。这里的分工不是“Attention 线性、MLP 才非线性”，而是前者围绕 token 间的内容路由组织计算，后者另设逐位置的特征变换容量。

模型还需要在每个位置上产生新的非线性特征：放大某些组合、抑制另一些组合，并把上下文证据映射到下一层更有用的表示。

朴素方案是继续堆叠更多 Attention。这样能反复交换信息，却不一定提供足够的逐位置非线性容量。Transformer 因而交替使用两类操作：

```text
Attention  across tokens
MLP        within each token position
```

## 标准两层 FFN

输入 hidden states 为：

```text
X shape = [B,T,d_model]
```

`d_ff` 通常大于 `d_model`。两层 FFN 可写为：

```text
U = X W_up + b_up
A = activation(U)
Y = A W_down + b_down
```

其中：

```text
W_up   [d_model,d_ff]
b_up   [d_ff]
W_down [d_ff,d_model]
b_down [d_model]

U [B,T,d_ff]
A [B,T,d_ff]
Y [B,T,d_model]
```

同一组权重应用于 batch 中每个 token position。MLP 不沿 `T` 维混合，所以每个位置可并行执行。

“逐位置”不等于“忽略上下文”。当前位置的 `X[b,t,:]` 已经包含上一子层读回的信息；FFN 只是不再直接访问另一位置的状态。因而同一个 token ID 出现在不同上下文中，会得到不同输入、激活不同特征，这与后面按 ID 查静态表的替代分支不同。

## 为什么先扩维再压回

如果只做一个 `d_model x d_model` 线性变换，并且没有 activation，它可以与其他线性 projection 合并，不能形成新的非线性函数类别。

扩展到更大的 `d_ff`，让模型在高维中构造更多中间 features；activation 引入条件选择；`W_down` 再把这些 features 组合回 residual stream。

可以把它理解为：

```text
d_model state
-> many candidate features in d_ff
-> nonlinear gating / activation
-> recombine into d_model
```

这只是计算直觉。某个中间 neuron 是否稳定对应一个人类概念，需要因果实验，不能从结构本身推出。

以单行输入说明扩维的作用：令 `u_j=x·W_up[:,j]+b_up[j]`，忽略最后的 `b_down`，输出便是各项 `activation(u_j)·W_down[j,:]` 的和。Up 为第 `j` 项定义输入条件，activation 决定响应，down 决定它向 residual stream 写回的方向；若移除 activation，两次仿射变换又折叠成一次仿射变换，扩维本身并没有增加函数类别。中间很宽允许更多条件项共存，却不保证它们独立、有用或容易训练。

## 一个逐位置小例子

第15章把多路读回结果投影成同一个位置的向量。这里另取一个宽度为 `2` 的单位置例子，方便手算 FFN 怎样处理这类状态：

```text
x = [1,-1]          d_model=2
```

令：

```text
W_up = [
  [1,0,1],
  [0,1,1]
]                    shape [2,3]
```

忽略 bias，得到：

```text
u = x W_up = [1,-1,0]
```

使用 ReLU：

```text
a = ReLU(u) = [1,0,0]
```

再令：

```text
W_down = [
  [1,0],
  [0,1],
  [1,1]
]                    shape [3,2]
```

输出：

```text
y = a W_down = [1,0]
```

如果 batch 中另一个 token 有不同 `x`，它使用同一组矩阵独立计算。例子展示 activation 如何选择中间 features，没有发生 token 间读取。

仍用这些权重，只把 Attention 送来的第二个坐标从 `-1` 改成 `1`：扩维结果变为 `[1,1,2]`，三个中间响应都通过 ReLU，写回方向相加得到 `[3,3]`。改变这个位置的上下文就能改变走过的特征，即使它的原始 token ID 没变；另一个位置却无需随它重新读取上下文。若去掉 ReLU，`[1,-1]` 会写回 `[1,-1]`，而且无论中间有多少列，两次矩阵乘都仍是一项线性变换。

## Activation 改变条件计算

早期 Transformer 使用 ReLU，后续模型常使用 GELU、SiLU 或 gated variants。Activation 决定中间特征怎样被平滑或硬性抑制。

ReLU：

```text
ReLU(x) = max(0,x)
```

SiLU：

```text
SiLU(x) = x * sigmoid(x)
```

不同 activation 的数值范围、平滑性和 kernel 支持会影响训练与执行，但不能脱离具体模型声称某一种始终更好。

## GLU 与 SwiGLU 为什么多一条分支

Gated Linear Unit 类结构让一条分支产生候选内容，另一条分支产生 gate。常见抽象形式：

```text
U = X W_up
G = X W_gate
A = activation(G) elementwise_mul U
Y = A W_down
```

Shape 为：

```text
U,G,A [B,T,d_ff]
Y       [B,T,d_model]
```

SwiGLU 使用 SiLU 作为 gate activation，其中间响应为：

```text
A = SiLU(X W_gate) elementwise_mul (X W_up)
```

这里的 gate 是乘法调制，不是一个必须位于 `[0,1]` 的开关概率：`SiLU(g)=g·sigmoid(g)` 可以为负，也可大于1。某个通道最终贡献为 `SiLU(g_j)·u_j·W_down[j,:]`，因此小 gate、小乘积和小输出影响是三种不同判断；还要看另一分支、writer 的尺度及其他项的相消。后面的稀疏执行正是在这些边界下讨论能删什么、真正省掉哪一步。

Gate 允许模型根据当前 token state 动态调节哪些 candidate features 通过。代价是多一个 `d_model x d_ff` projection，因此实际模型常调整 `d_ff`，在参数预算下比较，而不是保持所有维度不变。

## 参数量与 FLOPs

忽略 bias，标准两层 MLP 参数量约为：

```text
P_FFN ~= 2 * d_model * d_ff
```

Gated MLP 约为：

```text
P_gated ~= 3 * d_model * d_ff
```

每个 token 都执行这些 dense projections，因此计算随 `B*T` 近似线性增长：

```text
FLOPs_FFN per layer ~ O(B*T*d_model*d_ff)
```

按一次乘和一次加各记1 FLOP，忽略bias和逐元素算子，两层FFN主项约为 `4*B*T*d_model*d_ff`，三投影gated FFN约为 `6*B*T*d_model*d_ff`。若只匹配这部分参数与算量，gated宽度应取普通FFN宽度的约 `2/3`，不是在同宽下免费多一条分支；真实模型还要满足对齐、激活驻留和kernel条件。

Attention 对 `T` 有成对项，MLP 对 `T` 近似线性，但 `d_ff` 往往较大。实际哪个模块更耗时取决于 sequence length、模型 shape、precision、kernel 和硬件，不能只比较复杂度阶数。

## Linear 为什么最终成为 GEMM

模型公式按 `[B,T,d]` 表达语义，GPU library 通常先把 batch 与 token positions 合并成矩阵的行：

```text
M = B * T
K = d_model
N = d_ff

X_2d = reshape(X, [M,K])
U    = X_2d W_up          [M,K] x [K,N] -> [M,N]
```

Down projection 则交换中间维度与输出维度：

```text
Y = A W_down              [M,d_ff] x [d_ff,d_model]
```

因此一个 Linear layer 的主要计算可以交给 General Matrix Multiplication（GEMM）。若把一次 multiply 和一次 add 各计为一个浮点操作，单次 dense GEMM 的主项约为：

```text
FLOPs_GEMM ~= 2 * M * N * K
```

这个映射解释了为什么模型 shape 会直接进入硬件效率：

- Training 或长 Prefill 的 `M=B*T` 较大，通常有更多独立 tiles 可占满 GPU。
- Decode 中每次只有少量新 token，`M` 可能很小；权重相同，GEMM 却可能无法形成足够并行工作。
- `K/N` 的对齐、dtype、layout 和 epilogue 会约束可用 Tensor Core kernel。
- SwiGLU 有两次 up/gate GEMM、elementwise gate 和一次 down GEMM；它不是一条不可分割的数学指令。

这里必须保持层次边界：`reshape([B,T,d] -> [B*T,d])` 不改变每个 token 独立通过 MLP 的模型语义；cuBLAS、DeepGEMM 或 fused kernel 只是实现这份矩阵契约的不同 execution paths。第49章再解释它们怎样做 tiling、数据搬运、指令调度和硬件适配。

把刚才两个位置打包，只是把 up projection 的 `M` 从 `1` 变成 `2`，`K=2`、`N=3` 和逐行结果都不变。再提高 `N` 是改变模型容量和成本；在同样的 `N` 下选不同的 kernel，是改变执行。这一区分让下文的几条深入路线有各自的问题：[改变非线性的位置](#非线性放在哪里与采用什么参数化)、[扩大宽度后的容量](#从宽度走向可用容量)、[把激活形态兑现为执行稀疏](#从条件-gate-到可执行稀疏)，或[用受控干预检验知识解释](#mlp-是不是知识库)。先走主线可直接读[小结](#小结)，再进入 Layer。

## 非线性放在哪里，与采用什么参数化

基本FFN已经给出了“先产生条件，再写回状态”的接口。下面先比较条件形成的位置和函数族；这些是改变模型的替代分支，不是把任意已有checkpoint直接换算成另一种实现。之后再回到宽度、优化与执行预算。

非线性变换出现的位置也需要随输入粒度检验，而不只是统计一共多少个 FFN。当一个符号被展开成多个空间 token，首轮 Attention 接收到的可能仍是尚未形成局部特征的线性输入；在聚合前先做逐位置非线性变换，是不同于只在聚合后处理的设计假设。[有限视觉算术 diffusion 对照](https://arxiv.org/html/2604.17673v1)中，单层 Attention→FFN 在较细 tokenization 下失败，前置 FFN 或加深到两层可以恢复；它不证明所有 Transformer 都必须采用 FFN sandwich，也不由 Fourier 表征吻合推出唯一因果电路。输入拆分、深度、参数/训练和采样预算、独立任务结果应一起比较；更细 token 与额外变换都付费，原 tokenization 或更多层已够用时仍可保留标准交替，不按这一合成任务的成功直接替换生产 block。<!-- source-family:SF-2026-ARXIV-2604-17673 -->

### 用有限函数族表达非线性

也可以先选一族便于随机sign特征逼近的activation，再训练其网络，而不事后把任意ReLU/Transformer逐权量化：归一输入与row weights，用独立随机投影将两者扩维取sign，再组合这些bit响应。[受限G-Net构造](https://arxiv.org/html/2511.21063v1#S3)只在所选activation、非零范数/必要margin及足够投影维数下给条件近似；Rademacher还需分散与非退化角度，不能直接继承Gaussian公式。单层error与多层累积、最终argmax margin和实际任务应分别验，有限重训不会自动满足near-isometry。N随宽度/误差/失败概率及深度增长，`(m+n)N`bit未必小于原矩阵，float输入投影/归一/accumulator也不是全链XOR。专门原网络训练、全部随机映射/编码、存储和独立转换后评价都计费；条件、误差或净资源失配时保原dense/gated网络、较高精度或更窄转换，不由binary名称、随机翻转测试和有限小任务批准任意LLM无损、硬件能耗或安全保证。<!-- source-family:SF-2025-ARXIV-2511-21063 -->

非线性容量还可以先由显式多项式basis定义，再以少量tanh读出，而不只扩大dense hidden：以Chebyshev及多维tensor lower-set构造交互，分别选择阶数、系数与读出。[受限单层分支](https://arxiv.org/html/2511.21414v1#S3)的compact连续函数存在性不保证有限阶可训练，更不消除高维indexset增长；将多项式缩小后用大系数放大tanh逼近，会把部分容量代价转成参数幅值、位宽与条件数。应绑定坐标/测度、basis归一、阶数与tensor支持，分验表示误差、有限采样和真实优化；一维光滑速率不搬成高维或非光滑目标保证。投影求积、degree搜索、所有初始化、Adam及HVP/CG/Newton和完整任务回归都计费，少参数/少epoch不等少墙钟。正则性、坐标或总质量费用失配时保成熟dense/gated网络与普通训练，不由已知函数求积或局部逼近优势批准LLM替代和无维数灾难。<!-- source-family:SF-2025-ARXIV-2511-21414 -->

若没有外部多项式运算，也可借平滑激活在某个工作点附近的曲率构造小型乘法电路。将同一缩小输入的正、负偏移送入 SiLU，两路相加并减去常量，奇数阶抵消；在二阶导数非零的工作点，重新放大后，该差在固定紧区间近似平方，再以和与差的平方近似值之差除以四来逼近乘积。[受限 SiLU 构造](https://arxiv.org/html/2512.12132v1#S3)在这一固定操作上不必随误差要求增加层数，但乘积的组合深度、工作范围和放大系数另收费；小数被大系数放大前可能已被舍入，实数存在性不等固定 dtype 中可靠。它和外部多项式基的读出预算不同，也不能推出连续网络可在整个实轴上一致逼近含跳跃的闭区间指示。应比较明确输入域、目标阶数、准确度、权重动态范围与真实执行；精度或条件失配时保成熟的 dense/gated FFN、可控分段或实际数值乘法，不按理论宽度一项批准训练或服务净收益。<!-- source-family:SF-2025-ARXIV-2512-12132 -->

非线性函数也可以放到每条输入—输出边上学习，再把这些标量读出相加，而不是先用dense矩阵混合全部坐标、再施加固定activation。这样的参数化让每条边有真实可重建的单变量函数；对普通MLP只改变一个输入、把其余贡献置零得到的曲线则只是probe，不是原forward中可独立替换的电路。[一项受限小语言模型审计](https://arxiv.org/html/2607.15525v1#S3.SS3)显示，小B-spline basis便于逐边检查，却也限制曲线复杂度；低维拟合不能直接认证学出了简单概念或可泛化符号。扩大basis后，低维与闭式可拟合性会改变，剪枝收益还需与MLP saliency对照。可解释接口、任务质量与实际训练/执行成本因而应分别验收：所测多seed语言任务中更低validation loss未稳定改善能力排序，短程大模型对照也未建立替代优势。Basis/坐标审计、额外参数求值、训练与独立质量回归都付费；任务、容量或净成本不合时，保留成熟dense/gated FFN，不以逐边可读批准更高能力或更快执行。<!-- source-family:SF-2026-ARXIV-2607-15525 -->

每条边独有的函数也可以收窄成分组共享的输入非线性，从而让同一输入坐标的响应被所有输出复用。[Group-Rational KAN](https://arxiv.org/html/2409.10594v1#S4.SS3)按输入通道分组，每组学习一条 Safe Padé 函数。各坐标先求一次组内函数，再由保留每条边独立标量的稠密矩阵读出。分组因而限制了可以单独学习的曲线，仍要支付稠密读出和函数求值。该构造先拟合初始函数，再用声明输入分布下的函数输出二阶矩调整权重初始化。组数、输入统计和高低精度下的实际实现需要分别验证。作者在图像 Transformer 上比较了独立边函数与分组分支。A5000 固定输入的激活测量中，专用 CUDA 优于该有理函数的两个 PyTorch 实现，但仍慢于所比的常规固定激活。跨模型或输入形状应另验精度和整条 FFN 成本，净代价越界时保留成熟的 dense/gated FFN。<!-- source-family:SF-2024-ARXIV-2409-10594 -->

标量边函数的参数化还可以把连通结构作为训练对象，而不先固定层数和每条路径：先给后层开放来自各前层的forward connections，再用随机门与边函数联合优化，让较短路径和较少active functions参与选择。[受限KAN结构分支](https://arxiv.org/html/2512.12448v1#S3)采用hard-concrete软训练与部署硬阈值，因而要分开候选网络、随机训练网络和硬化产物；node分组门虽有定义，所测四条件对照实际只用edge门，不能宣称双门联合收益已验证。其MDL/BIC近似中的门计数是结构cost proxy，不是精确参数bits、全局最优架构或执行时延；打印公式还把开门概率与门均值混记，采用该思想不等批准唯一均值计算配方。有限函数近似中部分强稀疏设置严重退步，保留一条一元函数也不证明找回唯一真实符号。应共同保存basis/grid、前向候选边、门分布/阈值、cost与正则强度，并分别验硬化前后及域外质量、实际结构和运行费用；全部候选路径、随机门与正则搜索、训练/grid更新、硬化编译及独立回归都付费。门不稳、质量或净预算失配时，保留较小固定KAN、已验剪枝或成熟dense/gated FFN，不由active functions减少批准无损、可解释性或净加速。<!-- source-family:SF-2025-ARXIV-2512-12448 -->

### 激活的数值形式与内部预算

若非线性本身选为正弦，初始化还要同时管住pre-activation分布和局部Jacobian，而不只令前者方差接近一。对独立、无限宽深的条件分析，[SIREN的受限初始化](https://arxiv.org/html/2512.06427v1#S3)将hidden权重尺度与bias方差联合选择；`cw=sqrt(3), cb=0`使临界fixedpoint趋向零，深层更接近线性，从而减轻初始化时额外高频展开。该临界点只缓慢收敛，有限层未必已在同一分布，全链梯度推导还需额外独立近似；局部variance临界不等所有Jacobian奇异值为一或训练后永不消失。首层驱动频率、坐标/采样grid与Nyquist单位须共同绑定，有限初始化谱也不保证严格bandlimit或训练后alias-free。有限重构/去噪的较好clean误差可伴更高trainloss，不能推所有任务更好。完整训练、频率选择、Jacobian/NTK探测及独立高分辨率回归都有费；统计、频率或任务预算不合时，保原已验初始化/较浅网络与dense/gated分支，不由周期activation的局部理论批准任意深网放大学习率、能力无损或净提速。<!-- source-family:SF-2025-ARXIV-2512-06427 -->

若把FFN的中间响应限制在[0,1]，再以交、差等组合形成可读的detector，训练还需区分“接近0/1”与“随输入有用地变化”。对有界通道v，恒等式 `E[v(1-v)]=mu*(1-mu)-Var(v)` 说明crispness零罚既允许跨输入在两端取值，也允许恒为0或1；它不保证输入依赖，固定mu时更不能把最小化该项叫作最小化方差。[受限125M模型对照](https://arxiv.org/html/2607.08946v1#S4)在crispness之外，从训练开始给每通道增加低于阈值才付费的variance hinge，排除死常量的共同零罚解，而不强迫所有通道具有同一平均触发率。这个修补不保证可命名的真实概念或安全编辑：选择性比例受阈值与checkpoint影响，过强floor与过高Boolean比例已有质量/晚训稳定性反侧，单seed结果也不授大模型普适性。采样统计、正则与完整训练/质量回归都付费；输入人口、梯度或质量失配时，保留成熟GELU/SiLU/gated分支，不把“crisp”或更高可读比例当作能力证书。<!-- source-family:SF-2026-ARXIV-2607-08946 -->

非线性也可以由投影后的Gaussian响应构成：先对输入作可学习affine投影，再用`exp(-y²/2)`形成平滑响应，多个分量线性组合；不约束混合系数为概率时，它就是一类函数参数化，不是已归一化的density。[GMNM的受限提案](https://arxiv.org/html/2510.06660v1#S3)印式中的连续线性投影可合为一次affine，随后外平方的quadratic rank至多1，不能直接替代任意高维正定Mahalanobis；若中间另有非线性，必须明确实际算子，不能借未取得的证明补齐。有限CNN head/AE channel重权和LSTM对照不认证LLM全FFN的表达、训练或效率，缩卷积匹配参数也改变了另一条件。全部投影/指数、宽度与kernel、选参/训练和独立任务回归均付费；算子或净质量不合时保ReLU/SiLU、普通MLP或GLU，不由Gaussian名称、逼近定理借用或局部最小loss批准通用收敛与净速。<!-- source-family:SF-2025-ARXIV-2510-06660 -->

非线性函数已经用有限基底参数化后，压缩对象也可以是activation内部的系数，而不先删整颗neuron：在已训练的余弦和中，按系数平方阈值移除小项，保留其余系数与连接。[DCT-ENN的新剪枝验证](https://arxiv.org/html/2511.03531v1#S5)沿这条路径处理既有adaptive activation；基底在声明网格上正交，不等任意实际输入人口正交，更不保证后续网络不放大误差。固定输入下，余弦有界只给局部删项误差不超过被删系数绝对值之和，完整输出与原任务仍须独立回归。按函数形状和输入方向找重复neuron是另一规则，浅层可近似成对、深高维方向近正交时便难奏效，不说明所有函数冗余已经消失。作者40%是activation系数比例、并非全部模型参数或推理工作；其图拟合MSE也从8.0e−4升到8.5e−4，不可称严格无损。余下cos计算、阈值扫描、可能的恢复训练与完整质量回归都付费，系数置零未配实际稀疏kernel也不自动省墙钟。输入支持、误差或净费用失配时，保较弱阈值、原activation/成熟dense或gated FFN，不由低能量或正交名称批准LLM能力保全与生产加速。

<!-- source-family:SF-2025-ARXIV-2511-03531 -->

<!-- source-family:SF-2025-ARXIV-2511-06273:start -->
非线性还可以先在每个标量输入内部展开一段有限动力学，再把整段响应池化回一个标量，而不把内部时间轴交给后续网络。一条[受限振荡激活分支](https://arxiv.org/html/2511.06273v1#S3.SS3)对同一输入展开100步并取最大值，按validation选一种固定参数族，再以固定比例与GELU混合；这仍是一份输入到输出的静态函数，不是跨token记忆、真实物理时间模型或输入自适应门。初态、演化步数、参数族、数值精度和池化规则应共同冻结，最大数值也不保留全部负向响应或原轨迹。有限类型/任务中有明显反退，混入平滑分支与较少收敛epoch不证明混沌带来普遍稳定或净加速；内部展开、族/比例选择、warm-start和完整质量/执行回归都付费。初态、梯度、输入支持或净收益未闭时，保留原GELU/SiLU与成熟gated FFN，不由振荡、峰值或更好的局部预测误差签发通用表示能力和LLM部署保证。<!-- source-family:SF-2025-ARXIV-2511-06273 -->
<!-- source-family:SF-2025-ARXIV-2511-06273:end -->

### 改变连接结构或替换已训函数

逐位置非线性也可以改成channel分块的级联：每个chunk有自己的FFN，前一chunk的输出加到下一chunk输入，末端再concat恢复总宽。这样缩小了各FFN矩阵，却让后块依赖前块，改变信息通路与函数集合，不是把同一个dense FFN无损切成并行任务。[受限视觉分支](https://arxiv.org/html/2511.14111v1)还复用已有group attention，不能把该attention首创或全部主表差额计给channel级联；相同总宽/扩张比下的理想乘加缩减，也要与串行深度、小kernel和内存访问一起验。

直接cascade-v-parallel的局部收益不证明级联处处必需，更多chunks、投影或更大KD teacher均有质量反侧，部分backbone准确率/COCO AP与实际吞吐也退。训练augmentation/teacher和schedule改变、V100/M4Pro/RyzenINT8等硬件及batch不同，不合成同质量同工作点Pareto胜利；峰值功耗/采样口径未闭的省能比例和自定义APF也不替真实每样本能耗与服务预算。全部结构选择、重训/KD、转换量化/融合、完整推断和独立质量/费用回归都付费。接口、细粒度执行或净质量不合时，保原整宽FFN、较少chunks及成熟dense/gated路径，不从少参数/FLOPs批准无损替换、通用LLM迁移、全设备净速或电池续航。<!-- source-family:SF-2025-ARXIV-2511-14111 -->

Dense projection 让每个输出直接组合全部输入，表达和成熟 GEMM 路径都清楚；参数预算紧时，也可将方阵投影改成输入/输出对角缩放之间的多级成对块乘积。每级 pairing `P_l` 决定哪些坐标交换信息，stage depth `L` 决定可组合的交互路径，rotation 块与一般可训练 `2×2` 块又有不同自由度；这改变的是可达函数集合，不是把任意 dense 权重无损压缩。每级约 `O(n)`，全投影约 `O(nL)`，中间 activation、反向和多级 kernel 仍付费；teacher 与学生采用相容结构的有限对照不能授未知任务容量等价。CPU 受测窄宽配置出现快慢反转，也说明结构参数少不等于真实执行快：布局、stage 开销与硬件 kernel 必须一起测，未获质量与总成本验收时仍保留 dense/gated FFN，而非用渐近阶取代成熟 GEMM。<!-- source-family:SF-2026-ARXIV-2512-23905 -->

如果真正紧缺的是可训练参数或优化器状态，而不是稠密矩阵乘本身，可以保留固定的稠密混合矩阵，只训练输入和输出各坐标的缩放以及输出偏置。以输入宽 `d_in`、输出宽 `d_out` 计，可训量为 `d_in+2d_out`；但固定矩阵仍要驻留，正向乘和传回输入方向的反向乘仍需稠密工作。这与上面的逐级小块不同，后者连混合算术也改变了；左右乘对角矩阵即便可保满秩，也只能在固定矩阵确定的一族映射内改变相对权重，不能实现所有同形状矩阵。[PRP 的受限实验](https://arxiv.org/html/2512.13480v1)中，少量可训练权重既有正向实例也有明显准确率差距。应分别统计优化器状态、固定权重、两向乘法和完整质量，别把参数计数当实际压缩；固定混合所给容量不够或净费用不降时，保普通 dense、可训练分块或独立验过的低秩参数化。<!-- source-family:SF-2025-ARXIV-2512-13480 -->

当目标是替换已训好的逐位置函数，而不是改变训练参数化时，也可先把输入和输出投影到较低维坐标，在该坐标中为每个输出拟合有界的符号函数，再重建回 residual stream。这减少了函数搜索的维度，却不保证保留 dense FFN 的表达能力；必须分别对照原层、投影后仍保留原函数、投影后的代理以及删层/恒等路径，才知道质量损失来自压缩还是代理近似。低维表达式可读，也不证明它是模型原先唯一使用的内部算法。<!-- source-family:SF-2026-ARXIV-2602-21307 -->

符号搜索、缓存中间激活和逐输出拟合增加离线成本，变量或算子集合扩大时可能迅速变贵。[受限 MLP 替换](https://arxiv.org/html/2602.21307v1)的投影控制几乎解释了全部 perplexity 增量；三层、同域 WikiText-2、关闭 KV cache 的 full-forward 吞吐不授长序列 decode 或生产 SLO。投影丢失信息、跨域质量退步或端到端成本不合算时，保留原 dense/gated 层；这是一条可验证的近似分支，不是让所有 MLP 变成公式。

## 从宽度走向可用容量

函数族允许多少变化、训练是否找到有用变化、运行时能否低成本执行，是三个层次。先用测量与受限构造检查宽度，再比较共享、分配与训练路径，才能避免把参数多、有效rank高或同FLOPs直接等同于能力。

扩维是否带来可用的新方向，可以先在固定输入人口与采样位置上测中间activation的中心化协方差，再比较参与率、谱熵及主谱与尾部随宽度怎样变化。[受限FFN谱对照](https://arxiv.org/html/2510.00537v1#S3)提供了这条诊断轴，而不是把参数数或一个effective-rank直接改名任务容量。样本数/相关性、中心化、gate前后位置和down projection都会影响解释；低方差方向仍可能被后层放大或承载罕见任务，局部谱与perplexity相关不授删尾、剪宽或改Norm的因果权限。均匀谱本就能使文中合成rank指标取高值，不能由此认证“既不坍塌也不过度分散”的最佳分配。采集、协方差/特征分解、完整训练与width/recipe搜索及任务回归都付费；测量、质量或净预算不合时，保留成熟dense/gated宽度与实际同预算对照，不以一份低rank或好看的谱替代函数和最终行为验收。<!-- source-family:SF-2025-ARXIV-2510-00537 -->

从宽度诊断走到压缩时，改变后的模型与误差人口也要一同声明，而不能从“中间很宽”直接删权重。[一条受限MLP构造](https://arxiv.org/html/2512.06288v1#S3.SS2)逐次重算指定输入分布上的敏感度，选择一项权重或一组neuron，以均值保持的随机重权/舍入使一阶期望变化抵消，并在被压层或扩张—收缩块之后加入范数投影。每次实现仍可损质量，projection也改变函数，未压参数和异常高精度项不应消失在报价里。其条件宽度界还绑定输入有界、activation光滑性及权重norm/scale，深度会放大误差，不能将作者条件存在性推成任意Transformer的无损低bit保证。有限数值实验反而省去理论projection，须与原条件分开；所有dense训练、逐候选score重算、投影/索引和独立最终任务回归都有费，稀疏率不等可执行kernel净速。条件或总质量费用不合时，保成熟dense/gated宽度、较弱压缩与实际同预算评价，不由更宽、均值保持或局部谱签发能力保持和生产提速。

<!-- source-family:SF-2025-ARXIV-2512-06288 -->

### 共享调用与深度分配

参数复用与减少执行宽度是两个不同预算旋钮：相邻 block 共用一份 MLP，可以少保存独立权重，却仍在不同 hidden 上调用两次；将每层中间维减半，才同时改变各次 dense 投影的算量。[受限 ViT 对照](https://arxiv.org/html/2512.01059v1#S3)的近似同减参分支因此不等 FLOPs、激活或吞吐相同，共享梯度也不等独立层训练。初始化还同时改变切片与缩放，局部均值提高不证明少参数本身导致更好；两 seed 的某项 paired 显著性与所列均值/标准差不相容，不能由最优 checkpoint 或更小 peak–final gap 认证稳定机制。应共同保存共享映射/调用次数、宽度和初始化、优化/选点及实际 kernel 条件，全部训练、共享更新、驻留/激活与独立质量吞吐回归都计费；共享或质量失配时，保独立同宽 FFN、较窄但明确算量的替代和原初始化，不由参数少或 accuracy/parameter 比批准普遍更好、同比省显存与净加速。<!-- source-family:SF-2025-ARXIV-2512-01059 -->

同一份FFN还可提供两类计算视图：按中间维的索引同时切取up列与down行，形成路由选择的窄子网络；或在逐次更新的hidden上重复调用完整FFN，换取更多顺序变换。[VersatileFFN的受限分支](https://arxiv.org/html/2512.14531v1#S3)将二者融合，但虚拟expert不是新增独立参数，切片索引重叠时也不能认证功能正交；原stride公式允许重叠，训练soft聚合、离散STE描述与全循环伪码的差异未闭，不把它们补成唯一可执行算法。预测loop count只是控制信号，不是客观语义难度或正确性证据，少参数仍须支付router、loop head、两路求值与融合及每次递归的activation/调度费。应分别保存切片/共享映射、实际调用次数、训练与部署选择语义和质量—预算对照；ARC-c上单输入输出token的FFN FLOPs不能替代全请求墙钟。全部训练、路径搜索、共享梯度与独立任务/真实kernel回归均计费；重叠干扰、训练部署失配或净收益不合时，保普通dense/gated FFN、明确宽度或固定次数共享调用，不由额外计算形成的容量批准免费深度、全任务提升和Serving加速。<!-- source-family:SF-2025-ARXIV-2512-14531 -->

若要从同一份 checkpoint 导出几档独立运行的模型，能切片还不够，训练时要让窄档也收到任务监督。[MatFormer 首版](https://arxiv.org/html/2310.07707v1#S3.SS2)让各档 FFN 宽度共享嵌套的通道前缀；每个受训档分别前向、计算自己的 loss，再按权重合并优化。同一份权重可复用部分反向计算，却不等于一次单档前反。附录 B 的 2.6B 对照中，四档联合训练为 2.326 秒/步，单训 XL 为 0.728 秒/步，四档独训的逐步时间相加则是另一笔账。部署时能逐层选择不同宽度，导出未单独监督的静态组合；同一算量预算下各组合的质量并不相同。选档时应另验目标任务质量、目标硬件墙钟和导出制品能否独立加载运行，失配时保留经过验证的固定档或独立训练模型。<!-- source-family:SF-2023-ARXIV-2310-07707 -->

固定总 MLP 预算也不要求每层同宽：当 residual dimension 与 block 其余结构不变时，可使早层的 `d_ff(l)` 较大、后层较小，并保持 `sum_l d_ff(l)=L*d_ff_baseline`；两层或 gated MLP 的参数与理论 FLOPs 对宽度线性，因此改变的是深度容量的分配，而非总量。[受限深度分配对照](https://arxiv.org/html/2606.23670v1#S2.SS3)在 440M 上选平滑递减，再迁往 760M/1.3B 和四种主干，支持把它与均匀宽度作为替代设计比较，不证明所有规模、任务或其他训练 recipe 都适用。后层输出与 residual 更对齐只是机制诊断，不是冗余因果证明；宽度对齐、schedule 搜索、完整训练与真实 kernel/墙钟都付费，不能把同 FLOPs 改称免费加速。质量、训练稳定性或执行形状不合时，保留均匀 dense/gated FFN 与原预算。<!-- source-family:SF-2026-ARXIV-2606-23670 -->

### 相同预算也不等于相同训练行为

参数和 FLOPs 让比较有了共同尺度，但它们仍不能回答两条分支怎样共同学习。因此还要把结构的表达差异与特定训练条件下的证据分开。

SwiGLU的乘法不能只解释成“多一个 gate”。非 gated FFN 依靠 activation 后的加性组合，GLU 则让两条可学习分支共同决定局部 kernel 与 conditioning，因而改变训练可达的函数区域。旧 FFN 在参数、kernel 与稳定性预算更紧时仍是合理基线；gated 分支获得更强的条件交互，却增加 projection、初始化耦合和执行成本，conditioning 变差时应回退非 gated FFN 或缩小 gate branch。

`arXiv:2605.20749v1` 的 §4 分析与 §3.3、§5、Appendix C 实验只支持 NTK/two-layer 及作者规模下的可达性差异；§6 不证明 SwiGLU 在所有深度、优化器或硬件上都更优。

<!-- source-family:SF-2026-ARXIV-2605-20749 -->

乘法也改变了后续 Attention 可以读取的特征。假设上下文里的输入只有 $x_1,x_2$，要拟合的关系含 $x_1x_2$。只在原二维输入上拟合线性关系，增加示例也不会得到这个交互项；双线性 FFN 的两条分支可以分别取 $x_1$ 和 $x_2$，把乘积放进表示供下一层读取。[二次回归的受限构造](https://arxiv.org/html/2501.18187v1#S3.SS2)中，FFN 构造多项式坐标，线性 Attention 再利用上下文中的输入和标签，在该空间实现一步预条件梯度更新。更新的是上下文中的估计量，不是推理时改写模型权重。显式容纳所有二次项会增加宽度；用深度分块处理则增加顺序计算。这个结论依赖论文的线性 Attention、双线性层与回归设置，不是实际 SwiGLU 或语言提示普遍采用该算法的证据。<!-- source-family:SF-2025-ARXIV-2501-18187 -->

这个计算直觉还要区分输入空间与参数空间：对ReLU这类分段线性activation，固定同一输入区域的binary gate，会让该FFN对输入表现为affine map，却不让同时更新的多层权重变成一个线性参数：在正区域固定gate的标量两层例中，两组权重`(1,1)`与`(3,3)`的输出平均为`5x`，平均权重`(2,2)`的输出却是`4x`。这是由本章两层乘积直接得到的数学边界，不是某篇论文的平均模型保证；只有其余变换与gate固定、仅一个线性参数块变化时，才有相应的函数平均条件。[一个有限DualCopy提案](https://arxiv.org/html/2604.02990v1#S3)将冻结结构副本产生的binarymask与可训练定量副本分开，后者才参与跨客户端平均；它用双份权重储存与额外结构前向换固定选择路径，trainable数并不因此减半。所测CNN的warm-start/central calibration和部分反退只支持这项条件设计，不授Transformer/MoE迁移、joint参数平均等函数平均或全域收敛。gate或目标分布需要变化时，保留原activation/完整微调与独立质量验收，不能仅因“区域内线性”签发合并正确性。<!-- source-family:SF-2026-ARXIV-2604-02990 -->

更强的等价条件也要谨慎：两种参数化可以在 change-of-basis 后计算完全相同的函数，却不在各自默认的 Euclidean gradient 下走同一训练路径。若 `w=A^T u`，梯度满足 `grad_u=A grad_w`；在一个基底做普通下降，换到另一个基底就带入由 `A` 决定的 preconditioning。因此 forward-equivalence 不能替代 optimizer、参数度量和 learning-rate 的联合比较，原有 dense MLP 也不因存在等价 spline 表示而自动过时。<!-- source-family:arxiv:2603.04827v1 -->

多分辨率训练还需要两项不同条件：coarse-to-fine transfer 应精确保留已学函数及相同输出 loss，而 fine-level 更新应纠正 coarse level 尚不能表达的模式。只有前一项，新增参数也可能继续优化已学的平滑方向，浪费 refinement。[spline 基底的受限回归对照](https://arxiv.org/html/2603.04827v1)以等 FLOPs、L-BFGS 和五次初始化支持这一区分，不证明所有深网或优化器都有相同收益。构造嵌套基底、transfer 与稳定 preconditioning 增加成本；无法保持函数、fine modes 学不动或成本不合算时，仍应使用固定分辨率与已验证的 dense/gated MLP，而不是只凭表达容量批准扩层或加宽。

## 从条件 gate 到可执行稀疏

Gate决定数值，不自动决定执行。若仍把所有投影算完再置零，函数虽已稀疏，前面的dense工作并没有省掉。下面沿“何时知道支持集→跳过什么工作→丢失什么贡献→怎样补偿”比较几条路径；它们的选择与校准成本也属于完整预算。

Gate还应与可执行的activation sparsity分开：非ReLU的值不必精确为零，仍可在指定质量容差内删去一部分小幅分量；一个[受限FFN比较](https://arxiv.org/html/2509.00454v1)按保留L1质量改变mask，再分别测input、gate和相乘后intermediate的任务退化。最稀疏的位置未必最省计算：等intermediate生成后再删，up/gate投影已经付费；从input提前选列影响更多后续工作，若靠predictor预知intermediate支持，还要支付预测与误选成本。99%的平均任务工作点不是每个token或任务的保证，阈值也随模型、训练recipe、位置与数据变化；outlier和有限精度还会改变可见小值。应把mask地址/规则、剩余质量与真正跳过的矩阵工作分别保存，完整选择、预测、索引与回归均计费；任务或净收益失配时，提高保留下限并回dense/已验稀疏路径，不由较高零比例宣布更强语义能力或实际加速，物理layout与kernel由第49章承接。
<!-- source-family:SF-2025-ARXIV-2509-00454 -->

小幅intermediate也可以被重写而不直接置零：在SwiGLU down输入中按系数大小选局部集合，将其替为按均值缩放的值，再由原down权重消费。[InfoSteer的受限forward分支](https://arxiv.org/html/2507.05158v1)改变的是activation，不是测到了真实信息量或找回某条知识；小系数仍可能乘大Value、与其他项抵消，不能只按系数排序贡献。更不能把带符号k除以sum(k)就当概率：k=(−1,2)会有负项，sum为零又未定义，故原entropy解释/完整正则recipe继续隔离，不私补softmax或abs。应保存层、筛选比例/阈值、均值/强度、原值与干预后值，独立验新旧任务；部分问答和语言能力反退，替值也不保证entropy单调。选层/筛系数、全部forward与可选后训练/offload、数值及效用回归均费；符号、质量或净预算不合时保原activation、较弱/零干预与已验稀疏路径，不由更均匀的代理或较少小值批准通用知识激活和无损FFN。

<!-- source-family:SF-2025-ARXIV-2507-05158 -->

若直接算出intermediate再筛选会失去提前跳算的收益，还可以让便宜proxy只决定支持集，而不让其近似数值成为FFN输出：先用input稀疏和低精度up/gate权重估计乘积幅值，经离线逐层校准的阈值产生共享mask，再用原输入与原weights精算被选中的两条投影和down读出。[Prox的受限对照](https://arxiv.org/html/2607.27591v1#S4)把“选错通道”与“选中值算不准”拆开；这里不是每token精确TopK，精算也不恢复被丢弃的贡献。取消后级精算会明显损伤质量，但提高proxy精度也可能在同预算下挤占保留通道，因此应联合验selector误选、保留质量与完整两阶段费用，而不单独最小化proxy误差。校准/阈值、proxy驻留与选择、稀疏访存和质量回归都付费；作者单batch decode收益不认证大batch或完整请求SLO，量化叠加的PPL结果也不代替联合kernel验收。分布、支持集或净收益失配时，降低稀疏度并保原dense/已验稀疏路径，不由代理低bit和局部精算宣布整层无损。<!-- source-family:SF-2026-ARXIV-2607-27591 -->

支持集也可直接取自原生SwiGLU gate，而不另训预测器：按pre-SiLU分数的有符号最大值选TopK，训练仍先算完整gate/up再mask，只为反向保存稀疏activation和indices；推理则可先gate、再取相应up列与down行。[受限原生通道分支](https://arxiv.org/html/2511.09323v1#S3)把训练驻留、forward函数与实际跳算分开，负SiLU近零不是恒零，gate/TopK/索引仍有费用。以绝对SiLU选择证明的扩宽构造不能自动授给有符号pre-SiLU实现，也不证明原尺寸无损。所谓2:8不能未经mapping便称原生Ampere/Hopper格式；训练同batch吞吐可更慢，能装更大batch与同batch加速又不同。全部预训、选择/打包、稀疏访存和质量回归均计费；支持、格式或净收益不合时，保原dense FFN、较弱mask与已核kernel，不由少activation或局部FFN倍速批准完整训练/服务收益。
<!-- source-family:SF-2025-ARXIV-2511-09323 -->

稀疏门控的验收还需按层、phase与任务拆开：一个受限bank-wise分支为每层增加低秩predictor，在固定channel bank内只保部分通道，hardforward配softsurrogate继续训练。[局部fallback对照](https://arxiv.org/html/2606.10722v1#S6.SS2)中，短任务和整体长窗均值接近dense，仍可在特定长CWE读出出现cliff；只将一层的prompt末问答后缀换成校准denseactivation，可救回部分CWE，却不修NIAH且伤MMLU，不能把它叫恢复全部记忆或通用长窗补丁。应共同记录predictor、bank/mask、layer、prefill/decode与校准人口，分别验远程检索、局部读出和短任务；GPU若仍先算denseup/gate，activechannel少也不省这两项投影。预测/选择、稀疏布局、额外参数/训练、fallback与双侧回归都计费；读出、质量或真实省算不合时，保留原dense/较轻稀疏和不启局部修补，不由较低loss、平均稀疏率或一个召回恢复点批准能力保持。<!-- source-family:SF-2026-ARXIV-2606-10722 -->

稀疏后丢失的均值偏移还可先用输入无关的补偿校准，而不为每份输入再预测一组denseactivation：对固定线性读出W和mask S，训练α使稀疏整网输出接近dense teacher，再把Wα预计算为bias，加到WS(X)上。[SPON的受限分支](https://arxiv.org/html/2512.12744v1#S2.SS4)增加的是静态补偿参数，不是生物神经活动真值，也不多一次在线矩乘。单层固定分布/MSE下最优bias等于残差均值，只能消系统偏移；输入相关残差仍在，整网KL训练、非线性和跨层累积不继承逐点精确或高维分布相等。应保存dense teacher、mask/层位、校准人口、α与折叠bias和实际kernel，分验稀疏损失、原任务及完整时间；tSNE接近不认证分布恢复。高稀疏度可改善部分perplexity，低稀疏度和若干QA反退仍保，较好均分不等所有知识保留；单batch两模型TPS近似不替所有batch/精度零开销，稀疏加量化专用kernel仍另需验。全部teacher/校准训练、mask选择/稀疏访存、bias驻留/相加和独立旧新任务回归均费；分布、层位或净收益不合时，保原dense/较弱mask与不启补偿的已验路径，不由小bias、最优常数MSE或生物类比批准无损压缩、普遍泛化和生产净速。<!-- source-family:SF-2025-ARXIV-2512-12744 -->

### 外部条件也可以控制 gate

当同一基础模型要随任务、风格或 persona 切换时，还可固定主权重，把条件控制放到 activation 的斜率：以条件文本作为 query、当前层状态作为 key/value 做低维 cross-attention，加层身份后生成相对 1 的偏移 beta，再以 `x*sigmoid((1+beta)*x)` 控制 SwiGLU gate，beta=0 回到原 SiLU。给定控制量后的 FFN 仍逐位置执行，但控制器读取条件与序列状态，整条适配路径不能再被描述成只有当前 token 的局部非线性。这以新增控制器、条件版本耦合和每层执行开销换少量可训练参数；冻结 base 不保证不遗忘或遵从任意 persona，条件错配、held-out 任务退步或额外费用不合时，保留原 SiLU/普通 prompt 或独立适配。有限 Llama/Mistral 对照仅证明这条控制接口可行，不授普遍优势或推理加速。[受限证据](https://arxiv.org/html/2605.01973v1) <!-- source-family:SF-2026-ARXIV-2605-01973 -->

### 分支重排与改变函数不是一回事

同一FFN还可以只改变分支边界而不改变函数：沿intermediate维同时切分up/gate投影与down读出，再把各分支输出求和；分支系数全为一且未剪枝时，这是原矩阵运算的重排，不会凭空获得按token选择expert的条件计算。随后按分支置零小权重或删除整支才引入近似；用`sqrt(B/K)`（原分支数B、保留数K）补偿输出尺度只是方差启发式，不认证原语义或质量。一个[受限零训练对照](https://arxiv.org/pdf/2511.21089v1)中，nonzero参数减少仍伴随全部分支执行、proxy perplexity变差和生成更慢；synthetic健康检查不替代标准语料、下游任务和目标硬件回归。切分、求和/索引、存储格式与实际kernel、全部质量复核都付费；没有可消费的稀疏执行或质量不合时，保原dense/SwiGLU，不由static expert名称批准MoE路由、驻留压缩或净加速。<!-- source-family:SF-2025-ARXIV-2511-21089 -->

分支还可以改变函数本身，而不只是等价切分：先把每个token投影成多个head，每个head拥有若干私有SwiGLU子网，用该head状态产生sigmoid gate，再按各支总和加epsilon缩放并加权全部输出，最后拼接投影回residual stream。[受限多头FFN分支](https://arxiv.org/html/2512.06989v1#S3)仍是dense执行，不是TopK MoE；head数、每支扩张宽度、输入/输出投影和gate须共同计入容量与费用，不能由Attention类比推出隐式搜索或普遍最优比例。沿intermediate维分块完成SwiGLU并累加读出，可以避免完整中间activation写回HBM，却仍支付权重读取、gate、累加和数值误差；这也不证明普通FFN必须物化该张量。有限预训存在head配置与下游任务反退，近似同参数比较还改变深度；H100上不同层数FFN堆栈的延迟、单层内存和短序列反慢不能合成完整Transformer服务净收益。全部结构选择、训练、融合kernel与独立质量/费用回归均费；形状、质量或总成本不合时，保原dense/SwiGLU与成熟GEMM，而不是由较低中间驻留批准通用训练或decode加速。
<!-- source-family:SF-2025-ARXIV-2512-06989 -->

选择支持集也不必每个 token 重做。如果同一请求的后续 token 大致沿用 prompt 体现的 FFN 需求，[GRIFFIN](https://arxiv.org/html/2404.01365v1#S4.SS2)先让 prefill 完整计算，从整段 prompt 的中间激活为每层选一组通道，之后该请求的 decode 复用这组较窄的权重视图。它介于固定全局剪枝和逐 token 选择之间：请求之间仍可选不同通道，同一请求不支付每步重新选通道的成本，但输出主题转移时也不能及时选回被删通道。选通道、取权重、不同请求是否还能合批，都应和真实解码一起计费。作者在有限分布和单请求工作点看到的生成段收益不代表多请求服务省同样的显存或时延；请求短、质量漂移或合批损失太大时，保留原 dense FFN。<!-- source-family:SF-2024-ARXIV-2404-01365 -->

### 静态内容与动态上下文分责

两条 gated 分支也不必都由当前 hidden state 做 dense projection。一个替代分支将 candidate 内容改成按原始 token ID 和 layer 寻址的表 `U_layer[token]`，仍用 `SiLU(X W_gate)` 根据当前上下文筛选它，再经 `W_down` 返回 residual stream。这里减少的是 up projection 的计算，不是删除上下文：静态 candidate 与动态 gate 分责；用同样的表替换 gate，或保留 up 只另加表，并不具有相同的函数与训练行为。[STEM 的受限消融](https://arxiv.org/html/2601.10639v1)支持这一接口区别，不证明任意模型均可无损替换。<!-- source-family:SF-2026-ARXIV-2601-10639 -->

代价从每 token 的投影转向约 `V*d_ff*L` 的表存储，其中 `V` 为词表大小、`L` 为采用该表的层数；训练 optimizer state 与表项搬运也要计入，tokenizer 和 layer identity 因而成为地址的一部分。已知输入 ID 可以预取、去重或缓存表项；Decode 的下一个 token 要等当前完整 forward 后才确定，不能把它当作事先已知。CPU offload 还支付通信、cache miss 与更新回写成本，条件命中率和理论 FLOPs 都不能认证端到端延迟。350M/1B、受控 tokens/FLOPs 的局部结果不授生产 SLO 或通用长上下文无损；存储与通信不合算、context gate 失配或质量退步时，成熟 dense/gated FFN 仍是合理选择，而不是所有 FFN 必须转成查表。

## MLP 是不是“知识库”

研究发现某些 FFN activations、weights 或中间 features 与事实、模式和可解释概念相关，修改它们也可能影响特定输出。这为“MLP 承载部分知识关联”提供了实验入口。

但必须限制结论：

- 知识可能分布在 Attention、MLP、embedding 与多层组合中。
- 单个 neuron 可对多个模式响应。
- 可从 activation 读出信息，不等于模型因果使用它。
- 同一事实可能依赖 context 和多个计算路径。

因此更准确的表述是：MLP 提供高容量逐位置非线性特征变换，并参与存储和调用训练中形成的关联；它不是可按 key 直接检索的数据库表。

### MLP 不必独自保存每条事实

把 MLP 权重解释成逐条事实的 key-value memory，容易导出事实数量与参数近似线性增长的图景；如果 embedding space 已把实体、属性和关系组织为可叠加几何结构，小 MLP 可以复用同一 relation-conditioned selection rule，而非为每条事实分配独立槽位。参数效率来自表示与选择规则分工，也带来 embedding interference、margin/维度要求和多跳深度成本。几何结构不成立或需要可更新 provenance 时，显式 retrieval、更多参数或层仍更可靠。exact-v1 的证明和实验限于受控结构，不能定位真实 LLM 的全部知识、保证编辑安全，或把 MLP 宣称为唯一知识 owner。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12426 -->

另一条构造性视角可以把既有MLP写成核记忆，但要保留代数条件与调用条件：给定feature map φ、输出矩阵B及样本输出yᵢ=Bφ(xᵢ)，若经验feature协方差Σ̂可逆，以φ(x)ᵀΣ̂⁻¹φ(z)为核、按样本数归一的Hebbian求和恰好重建Bφ(z)。[受限构造与单层对照](https://arxiv.org/html/2607.10034v1#S3)由此分析事实存储，不说明预训练网络真的通过Hebbian学习形成知识，也不允许在奇异协方差下直接套逆。存储key上的正确argmax仍不足以保证Attention送来的扰动query可用：应另验最差竞争margin、实际query偏差与局部变化幅度，较小正margin可能被前层误差吃掉。Bilinear构造的容量率还依赖embedding几何、概率/维度和精度条件，不是开放世界事实数的通用参数配额；真实LM抽出的向量用于新构造，也不等替换原LM后功能保持。合成book–author交换试验专门训练事实expert与外围单层Attention、添加atomic实体token，改后仍损部分非事实PPL，不认证任意深层checkpoint免训练热换。特征/协方差制备、矩阵求解或expert训练、完整Attention及新旧事实/语言回归都付费；query、几何或局部性不合时，保原模型、更宽margin的已验模块与可追溯外部检索，不由核等价、容量最优名义或单事实准确率批准全网络知识隔离与安全编辑。

<!-- source-family:SF-2026-ARXIV-2607-10034 -->

另一条分工可以先保留显式检索，再把检索结果的分布离线写入独立MLP，而不要求主decoder同时学好生成与记忆。用冻结decoder把训练context编码成key、后继token作value，建kNN store并排除查询自己的目标项，再以剩余近邻的token分布和真实next token共同训练MLP；推理时，它读取同类context表示，输出分布与decoder概率插值。这里省去的是每token在线近邻搜索，所学模块仍是参数记忆，不因被称为external memory就取得逐文档即刻更新或来源追溯。

[MLP Memory的有限对照](https://arxiv.org/html/2508.01832v1)中，CE单独训练更易过拟合，近邻分布KL提供另一份监督，但teacher、store和表示变化都要求重新制备或验证。模块自身无token mixing，不消除decoder的attention/KV；纯MLP FLOPs与kNN检索倍率也不是完整混合模型的端到端收益。额外参数/驻留、制库/全体kNN目标、MLP训练、插值与新旧任务回归均付费，局部质量亦有退步；知识需快速更新、可核provenance或分布不合时，保显式检索、原decoder或重新训练该模块，不由局部速度数签通用RAG替代和服务SLO。

### Reader 与 writer 共同定义局部贡献

对前面的逐位置展开式，reader是输入列 `W_up[:,j]`（gated时还含gate列），writer是输出行 `W_down[j,:]`。把二者用同一置换重排只是给通道改名；只换writer则会把原条件的响应写到别的方向。若后续固定线性读出为向量 `r`，该通道局部贡献是 `a_j·(W_down[j,:]·r)`，不是仅由activation大小决定。完整网络再经过Norm、Attention和非线性后，需要重新检验这份局部解释。

MLP的reader和writer还应按同一个channel配对阅读：只看两组权重各自的norm或spectrum，会漏掉谁把何种检测结果写回哪条方向。共同重排两侧只是重命名，单侧重配则可保留这些集合统计却改变函数；pre-norm层的有效reader还包含activation导数和normalization Jacobian。[受限耦合测量与干预](https://arxiv.org/html/2610.29340v1)发现多数强pair的writer反向作用于自己的reader，但这是所测输入panel上的局部符号，不证明完整residual更新全局收缩，也不等每个neuron都向logits写入同一概念。重配同时改变谱形，损失关联和删除代价不能只归某一对称性；Jacobian、重配、干预与续训均付费。需要解释或编辑时，保留原模型、真实行为/非目标回归与多路径证据，不由负cosine或几何core自行批准剪枝、事实修改或安全保证。<!-- source-family:SF-2026-ARXIV-2610-29340 -->

### 从候选提名到实际干预

行为上都与重复相关的部件，也不一定适合一起删除。先按正常/重复生成的activation差提名FFN neurons，另以独立prefix-matching序列提名induction heads，再分层及联合置零，可比较循环抑制和few-shot模式识别的损伤。[受限消融](https://arxiv.org/html/2507.07810v1#S3)发现晚层neuron或少量head干预能少循环，却明显伤ICL；中层干预的损伤较小，也仍有翻译指标退步。联合删除更伤，不唯一证明head先激活neuron的级联，候选提名、三次任务试验及非目标生成回归都付费。层位、剂量、输入支持或净效用不合时，保原checkpoint、较窄干预和普通采样/长度控制，不由“重复神经元”命名批准无损去循环或通用功能定位。
<!-- source-family:SF-2025-ARXIV-2507-07810 -->

定位候选neuron也可以先把“对输入扰动有反应”与“朝指定输出方向写入”结合：由两组首token的unembedding均差定义读出方向，将它与每个neuron的down-projection输出向量（按本章矩阵约定为行 `W_down[j,:]`）的耦合乘上原/扰动输入的activation差，只把高分项交给后续消融、patch和恢复测试。这个两次forward的提名不是完整因果验证；跨层传播、normalization和prompt聚合会破坏简单可加解释，取绝对值或RMS后还须另保符号。[Perturbation probing的受限对照](https://arxiv.org/html/2604.27401v1#S3)主要改变首token gap与拒绝模板，不能由模板翻转推出安全知识删除或完整生成已顺从。Token集合、扰动、层/地址、剂量和读出对象需共同绑定，完整validation sweep、生成判分与非目标回归都计费。模板proxy失准、分布式路径或normalization使提名失效时，保留原checkpoint、其他归因方法和直接行为验证，不让高importance自行授权权重或激活编辑。<!-- source-family:SF-2026-ARXIV-2604-27401 -->

候选neuron还可以先相对两个不同控制人口提名：对指定答案概率取activation×gradient并聚合，减去只保选项/格式而去掉问题的人口得分，再排除国家名阅读理解中同样突出的地址。[受限双控制分支](https://arxiv.org/html/2510.08284v1#S3)把格式依赖与名称读取分别列为替代解释，却不使剩余地址成为纯文化或唯一知识槽位；去问题也改变信息和输入分布，按原答案概率加权更偏向模型原本已会的样本。Token聚合、控制标签、层/地址和跨国家标准化须共同保存，局部梯度近似不认证大幅置零或联合移除的精确因果。Mask诊断与挑整组模块训练是不同干预，后者还改变层、模块类型和可训练几何，不能由候选少就授免遗忘；原有限对照已有常识/语言推断大幅退步，也有文化代理反升。全部控制数据、概率/反向、筛阈、随机mask、模块训练与目标/非目标回归均付费。控制失配、损伤或迁移不稳时，保原checkpoint、较窄直接干预与外部知识证据，不由归因热图或局部top项签发知识隔离、文化真值和安全编辑。

<!-- source-family:SF-2025-ARXIV-2510-08284 -->

语义关系的干预还要注明被改变的是哪一个读出对象。一个稀疏特征子集可以提高线性probe对某关系的margin，移除同一子集也可以使probe改判；这只是在固定probe空间定义的sufficiency/necessity，不等于后续网络会因果使用它、更不认证next-token或完整生成的关系正确。[有限WordNet对照](https://arxiv.org/html/2603.17624v1#S3.SS4)同时比较Attention、MLP和完整post-residual，并显示关系种类、模型及提示改变时的读出与干预效果不同；不能由近邻cosine、某个peaklayer或“高sufficiency”把关系当作单一可编辑槽位。采用时应分别冻结有向关系标签、template、probe/SAE revision与干预位置，另验原模型输出、无关关系和上下文回归；这是工程验收要求，不冒称原论文已验证生成编辑。特征选择、字典训练与重复干预都付费，probe shift不稳、标签方向或selection口径未闭合时，保留原checkpoint与外部关系证据，不从probe成功提交权重变更。<!-- source-family:SF-2026-ARXIV-2603-17624 -->

读出关联之后，还可在冻结权重下直接测试生成时的gate介入，但必须明确地址：对gated MLP的非线性后gate选定维度，在与另一内容分支相乘及输出投影之前缩放、加偏移或置零，而不是修改整个residual或权重。一个受限语音生成分支先按目标情绪匹配与内容误差筛选成功样本，再从其激活概率差别选稀疏地址，以同情绪、跨情绪及等稀疏随机掩码比较输出。筛选人口、模型/layer、hook位置、掩码与强度共同定义该干预；相关地址和局部效果不证明单一情绪槽位，也不证明它与内容能力正交。<!-- source-family:SF-2026-ARXIV-2603-17231 -->

[生成gate干预的有限对照](https://arxiv.org/html/2603.17231v1)同时暴露情绪、内容与自然度的不同边界：情绪匹配可升而内容误差恶化，自然度仍近似不变；其中内容WER取模型伴随输出的text而非独立转录生成audio，不能把它当作音频逐词保持证书。自动与人选地址只部分重合，跨speaker/情绪迁移也有反退，语言decoder和下游synthesis的局部对照不授唯一因果位置。识别、judge、人工筛选、强度搜索、额外生成与回归均付费；失配或内容退步时，保留原forward、保守强度及独立音频/文本检查，不从冻结weights或听感自然推出无损控制。<!-- source-family:SF-2026-ARXIV-2603-17231 -->

### 激活干预、权重编辑与长期维护

同一神经元的多个输出方向也允许比整颗置零更窄的修改。保持activation不变，把writer向量v改为v+c·u_s，可将某个unembedding方向u_s上的投影推向目标；但其他token j的投影同时改变c·u_jᵀu_s，readout方向不正交时不保其他输出。被编辑neuron未激活的输入在该局部贡献上不变，也不等于所有其他上下文或完整模型行为不变。一次定向重写与删除潜在表示因此是不同命题。

[OVE精确v1](https://arxiv.org/html/2606.18767v1#S3)以同位置神经元置零作对照，支持writer方向而非单纯地址定位会改变已知前缀续写；四种编辑mode又有不同抑制与局部性代价。贪婪短续写变化不认证无法恢复，逐edit重置的median结果也不能替累计安全：原文仍有未覆盖记忆、灾难性尾部及连续编辑崩溃，且未测改写提示迁移。语料预挖、定位、权重修改与完整非目标/累计回归均付费；支持或局部性不过关时保留原checkpoint、较窄干预或外部可追溯记忆，不把单方向、低中位损伤或高覆盖宣称隐私擦除。<!-- source-family:SF-2026-ARXIV-2606-18767 -->

有了可寻址表，也不能把行局部更新当成行为局部写入：地址复用、动态 gate 与 shared readout 仍会把变化传到未写实体；允许同时更新 shared projection 又是另一份写权限。[受限后挂记忆对照](https://arxiv.org/html/2610.21553v1)中，训练 completion 全命中仍伴随新问法严格匹配失败和未写实体 intrusion，词面或首 token 命中不能认证完整事实已经接入。对 mounted pre-write 模块的 residual anchoring 只保护指定 reference 切片，不等于原基座全行为保持；应分别检查训练表达、新问法、未写实体、其他关系与完整 continuation。地址表及 dense optimizer state、额外 anchor 前向与回归都计费，行梯度 mask 不自动带来稀疏状态内存；语义转移或保留不通过时，保留原 checkpoint、限制写权限或使用可追溯外部记忆。<!-- source-family:SF-2026-ARXIV-2610-21553 -->

权重编辑也须分开“直接问新事实能够回答”与“把它接入后续关系仍能够回答”。rank-one update 改变一个事实的直接 recall，并不保证组合问题会沿同样路径访问该关联；把同一编辑复制到更多层可以在受限两跳任务中提高可用性，却同时扩大对无关事实和流畅性的干扰。[rank-one editing 的局部反证](https://arxiv.org/html/2601.04600v1)在 GPT-J 的有限 MQuAKE/CounterFact 人口中展示这种取舍，不能由直接回答失败定位唯一 hop-layer，也不证明所有编辑方法失效。因此编辑验收应冻结目标事实、问题/context 与 decoding，分别检查直接 recall、多跳组合、locality 和 fluency，并计入定位、重复更新与回归成本；这是由反证导出的工程要求，不是作者已验证的普遍编辑证书。组合或局部性回归不过关时，保留可信 checkpoint、限制编辑范围或用可追溯外部检索承载可变事实，不能用单问答成功把权重当数据库事务提交。<!-- source-family:SF-2026-ARXIV-2601-04600 -->

编辑覆盖的 key 还取决于模型先怎样构造输入状态，而不只取决于写了哪一层。在两个受测 masked DLM 中，双向 Attention 先把关系措辞写入可见实体位置，早层 MLP 再消费这份关系与方向相关的表示；同一事实的不同问法因而可能落在一个区域，而非共用实体的单一点。Mask-native patch 与关系消息移除/替换支持这条局部访问路径，但 window tracing 的晚峰不等第二个独立存储处，单层 MLP 也未成为唯一因果事实槽；causal AR 相同位置不能看右侧关系，更不意味着所有 AR 问法都无法反向回答。

[Factual Access State 的有限构造](https://arxiv.org/html/2610.27580v1#S3)据此为各查询方向构造多份 mask/context views，共同拟合一个 value 并沿平均 whitened key 更新；它不是为每种问法各存一条事实。反向方向仍须另覆盖，结构化 spans、value 求解、mask 分布 covariance 和多 view 回归都付费。同一表示也可逐 entity 读作 retrieval query，却依赖给定 spans 和有限候选预算，不能从可读性推通用 RAG 最优。匹配 view 数量后仍有局部收益，但 forced-choice 成功不等自由问答可靠，编辑后的自然问题仍常答错，局部 top-rank 保持也不保全分布；访问区域、span 或质量回归不稳时，保留原 checkpoint、较窄单次编辑与可追溯外部证据，不把新 key 接口签成事实真值或数据库事务。<!-- source-family:SF-2026-ARXIV-2610-27580 -->

编辑应在哪些层发生，与当前输入是否该消费这份编辑，是两项控制。一个受限多模态分支先用单次forward中每层FFN前后的目标answer log-prob差，提议后半网络的待改层，再由MEND-style editor生成更新；推理在最早待改层前取原模型表示，经学习的对比空间与edit anchor比较，仅过阈值才启用这些更新，否则保原权重。[LDKE的有限接口](https://arxiv.org/html/2605.29826v1#S3)因此分开层提名和输入路由，不由logit-lens差得到因果定位或事实真值。相关查询迁移、同图无关实体保持和路由误触发应分测，cosine分离也不证明无泄漏；顺序编辑后原模型分布漂移会让editor失效，所测十次编辑已严重退化，不能当持久可组合数据库。全部定位前向/目标投影、梯度editor、router训练与每次门控及回归都付费；anchor、阈值或连续更新失配时，保原checkpoint、受限单次编辑和可追溯外部检索，不由单样本纠正授权后续权重变更。<!-- source-family:SF-2026-ARXIV-2605-29826 -->

输入级路由只回答当前查询是否消费一份编辑，不能决定持续累积的编辑池何时需要重建。可单独维护编辑记忆时，一条替代分支把观测到的编辑错误率作为维护触发信号：先剪除失效部分，再对失败样本重聚、重训并重新整合，而不是永久追加每次更新或无条件融合。由此，维护触发、当前记忆池和实际消费它的模型/路由版本必须分开管理；新事实能否回答、换问法能否迁移、非目标行为能否保持也要分开验收。

[编辑池维护的有限对照](https://arxiv.org/html/2510.01879v1#S2)支持研究这条生命周期，不提供已闭合的无损合并配方：方差目标与多样性说明、高低损失样本的处理和融合公式仍有不一致，不能据此直接复刻保证。较高综合分数也可伴随局部性退步；与编辑前输出一致不等事实正确，文本困惑度更低也不等幻觉更少。剪除、聚类、重训、融合及独立回归均付费，所报维护吞吐还低于主要比较方法。触发阈值、编辑顺序或保留测试失配时，应保留可回退的池/模型版本、较窄编辑或可追溯外部检索，不以持续修复命名批准无遗忘、免费维护或数据库事务。

<!-- source-family:SF-2025-ARXIV-2510-01879 -->

## 从 Dense MLP 到 MoE

Dense MLP 对每个 token 激活同一组参数。扩大 `d_ff` 会同时增加总参数和每 token compute。

第21章 MoE 会把一组 dense MLP 替换成多个 experts，并让每个 token 只选择少数 experts：

```text
Dense MLP: every token -> same full MLP
MoE:       each token -> selected expert MLPs
```

这使总参数容量与 active parameters 部分解耦，却引入 router、load balance 和 All-to-All。MoE 是本章机制的条件化扩展，不是 Attention 的替代。

## 参数也可以成为运行时生成的有界状态

MoE 在预先训练的参数池中选择计算路径，并不为每次请求重新生成参数。若变化来自用户或会话中的新数据，则需要区分另一种条件化方式：改变少量实际参与计算的权重。

固定 FFN 最容易版本化、缓存和部署；当 live data 持续变化时，另一条实验性分支让一个生成器为当前样本或会话产生低秩 weight modulation，再用受限在线更新调整该状态。它改变的不是“无限增加模型参数”，而是把少量条件权重从静态 artifact 移到带输入、版本和生命周期的 runtime state。

这种适配以额外生成计算、状态隔离和回滚复杂度换取快速个性化。在线生成的权重必须绑定 base checkpoint、数据 provenance、rank/shape、会话和有效期，并由独立评价决定是否接纳；否则污染会跨请求扩散。现有小规模实验不能证明无限容量、持续学习稳定性或生产收益，条件不满足时固定 FFN、adapter 或外部 retrieval 仍是更可控的路径。<!-- source-family:SF-2026-ARXIV-2609-18842 -->

## 工程实现边界

MLP 主要由大 GEMM、activation 和 elementwise multiply 组成。高性能实现会考虑：

- 将 `[B,T,d]` 映射为 `M=B*T` 的 GEMM，并针对 Training、Prefill 与 Decode 的不同 `M` 选择 kernel。
- GEMM shape 与 Tensor Core 对齐。
- Bias/activation/gate fusion。
- Activation memory 与 recomputation。
- Tensor Parallel 的 column/row partition。
- Quantization 对不同 projections 的误差。

这些优化可以改变吞吐与显存，不能改变 checkpoint 定义的 activation 和 matrix shapes。

## 本章在知识树中的位置

```text
Attention output [B,T,d_model]
-> MLP up projection [B,T,d_ff]
-> nonlinear / gated features
-> down projection [B,T,d_model]
-> residual stream
-> Dense MLP may extend to MoE
```

第15章完成多头信息混合，本章完成逐位置非线性变换；第17章将二者与 Residual、Normalization 组合成一个可堆叠 Layer。

## 自检问题

1. Attention 和 MLP 分别沿哪个维度组织信息？
2. `W_up` 与 `W_down` 的 shape 分别是什么？
3. 为什么没有 activation 的多层线性变换仍等价于线性变换？
4. 小例子中 ReLU 选择了哪些中间 features？
5. `d_ff` 增大带来什么容量和计算代价？
6. SwiGLU 的两条 up branches 分别做什么？
7. 标准 MLP 与 gated MLP 参数量为何不同？
8. 为什么不能把 MLP 简化为人类可读知识库？
9. MoE 怎样扩展 Dense MLP？
10. 为什么序列较短时 MLP 仍可能是主要计算来源？
11. `X [B,T,d_model]` 进入 up projection 后，GEMM 的 `M/N/K` 分别是什么？
12. 为什么相同权重在长 Prefill 与单 token Decode 中可能获得完全不同的 GPU 效率？

## 小结

MLP 与 Attention 分工明确：Attention 在 token 之间路由信息，MLP 在每个 token 内构造和组合非线性 features。扩维提供容量，activation 或 gate 提供条件选择，down projection 恢复 residual stream shape。

在执行层，`[B,T,d]` 会被映射成 `M=B*T` 的 GEMM；这解释了为什么相同模型语义会因 Training、Prefill、Decode 的 `M/N/K` 不同而产生不同硬件效率。MLP 参与形成模型知识与计算特征，但知识是分布式、上下文化的。这个边界既避免低估 MLP，也避免把权重矩阵误解成可直接读取的事实表。

例子中不同的中间响应最终都写回同一宽度。接下来[第17章](./17-transformer-layer.md)要回答的是：为什么有了同形状的两个子层，还需要恒等路径和尺度管理，才能把它们接成能训练的深层网络？

## Review notes

- `SF-2025-ARXIV-2507-05158` — Tesla，Daily2025-07-09窗July8；R95 exact-v1§3～5/T1～4/A复用，2+1+2=5，仅低coeff替值forward/数值反证深入。保Eq5signed归一非概率/零分母未闭，entropy正则中心不采、OBQA81→78.9/78.1及语言反退、A6000bf16/训练全费；不采信息真值，未核实现复现。PRE/SAVE/全自读/同solePOST后到。

- `SF-2025-ARXIV-2507-07810` — Daily2025-07-12；exact-v1 §3–9/Limit与sole R20必要层，2+1+2=5。仅canonical§9所列具体gap深入；保正文关键反侧、原评价口径和全部费用，不授强因果/普遍保证，未核代码/复现。R26完整PRE通过；SAVE/全差额自读/实际POST以后到事实。

- `SF-2026-ARXIV-2607-27591` — Daily2026-08-01补Jul31；Prox exact-v1 §3–5/Table1–3，2+2+2=6标准必要，具体selector/数值路径分责差额加深。仅采低精度proxy选共享mask→原weights精算选中通道及联合成本；保静态校准阈值非exactTopK、丢通道仍近似、A3反侧/同预算A1、约12%proxy驻留与单batch decode/低bit联合kernel未来边界。未核代码或复现；PRE/SAVE/selfread/唯一非作者actualPOST以后到本日记录为准，不预签。

- SF-2026-ARXIV-2607-15525（Experimental）：[exact-v1](https://arxiv.org/html/2607.15525v1) §3.1/3.3–3.4/4.1–4.3/5。只采用真实scalar-edge参数化与posthoc MLP probe的对象区别，以及audit/quality/cost分验；grid2容量限制、grid20未收敛、MLP saliency竞争、CE与能力排序分离、非compute-matched和短单run反侧保留，不授KAN一般优越/无损/性能或符号识别保证。未核代码/复现。

- `SF-2025-ARXIV-2512-06989` — Daily2025-12-10补Dec09；原2+2+2=6，sole R99 exact-v1 §3–4/T1–2/Fig3–8caption/§6–7/C–E标准必要直接复用，writer仅补§3.1–3.2核head私有子网/式12–15的Ch16具体gap。保Pile60/100B、128M–1.3B/4k/b64/bf16、depth差异/下游与短L反侧/H100效率域和全费；不采全服务倍速/beamsearch/普通FFN不可融合，未核全A/B kernel、代码或复现。完整PRE/真实SAVE/全新增磁盘自读/same sole actualPOST以后到事实，不预签。

- `SF-2026-ARXIV-2607-08946` — Daily2026-07-14补Jul13BJT，2+1+2=5，原文§4.2方向错误与拟采缺口触发受影响域深入。exact-v1 §3.1–3.5/§4/Eq7–8/§7：只crisp-vinput-dependent区分及variance hinge，不采“variance-minimizer”误述、唯一零loss状态或通用语义/净速；保125M单seed、阈值脆弱/强floor/Boolean晚训反侧与全费。未核源码/复现；实际PRE/SAVE/唯一POST仅依本日canonical后到层，不预签。

- `SF-2025-ARXIV-2511-21089`：Daily2025-11-28补Nov27，exact-v1 PDF §3–7/Table1–2，5分；仅分片等价/剪枝近似与实际执行分责，保synthetic proxy/硬件长度等ND、全算分支更慢与2.28%反侧，未核代码/复现。Same sole R10完整PRE通过；实际写后复核另记本日独立记录，不以本注代POST。

- `SF-2025-ARXIV-2511-14111` — Cicero，Daily2025-11-20补Nov19BJT；[exact-v1](https://arxiv.org/html/2511.14111v1) sole R107首次§3–5/式1–6/T1–7由writer消费，2+1+2=5，仅channel chunks的FFN级联/concat与顺序执行gap深入。保CGA既有、非同dense函数/非通用无损，chunks/projection/teacher和accuracy/AP/吞吐反侧，augmentation/KD预算混杂与全搜索/训练/转换/推断费；不采APF统一质量面、未闭峰值功耗采样省能百分比或电池续航。GH200训练与V100/M4Pro/RyzenINT8等推断、2048/16/能耗1024工作点分开，precision/编译热身/重复CI未披部分ND；未核像素/实现/复现。完整PRE/真实SAVE/fullselfread/same sole POST以后到层，不预签。

- `SF-2025-ARXIV-2511-09323` — Daily2025-11-14补Nov13；exact-v1§3–7/AppB末/C，2+2+2=6，R21首次必要消费，native signedgate TopK/训练保存-v-推理加载差额深入。保abs-SiLU证明不同/扩宽非原尺寸、官方cuSPARSELt2:4非自动2:8、samebatch训练更慢、A800/BF16/C4及PPL/任务反侧、1.3B B1局部decode和全费；不采零误差/全MoE验证或通用SLO。未核kernel/代码/复现；完整PRE/root窄位/SAVE/fullselfread/sole实际POST只后到事实。

- `SF-2026-ARXIV-2606-23670` — Jun24补Jun23；exact-v1 §2.3/3.1–3.3/6必要、实际MODEL-FFN邻接与最小PRE经root R2独立通过，2+1+2=5。仅同总宽度预算的深度分配；保440M选参迁移、有限规模/任务、非墙钟与全搜索训练费，未核代码/复现。具体窄位已保存，actual POST另记，不预签DAY。

- `SF-2025-ARXIV-2510-00537`：Daily2025-10-03补Oct02；[Spectral FFN exact-v1](https://arxiv.org/html/2510.00537v1#S3)，2+1+2=5/activation谱诊断具体gap深入。仅固定采样人口/位置的covariance与主尾谱比较，不采完整hook、统一指数或剪枝配方；保SUI均匀谱反侧/分母与非整数rank、gate印式未闭、finite correlated样本/下游放大、窄宽Norm反退和全部重训/采集/分解/搜索回归费。未核全表/图像素/代码或复现，不授谱因果或LLM净速度。R21原分/日门复用；root R58必要/actualowner/整体PRE与窄授通过，真实SAVE/fullselfread后root R60唯一实际POST通过，指定窄位生效释放；仅行政同步既成，不预DAY。

- `SF-2025-ARXIV-2510-06660` — Daily2025-10-10补Oct09BJT；[GMNM exact-v1](https://arxiv.org/html/2510.06660v1)，2+1+2=5，作者A28唯一必要§3/5/T2–6/6，Jason R38纠错反侧通过。只投影Gaussian非线性/概率与算子资格；Eq3 affine合并/rank1反侧不否定全部多component逼近，亦不采任意SPD等价/GMMdensity UAT到本结构，supp未取得。保µ固定/缩conv预算混杂、最小testloss选后及硬件batch未披、全宽投影/训练费，不采LLM全FFN/脑专化或净速度，未核实现复现；PRE/SAVE/完整自读/solePOST只实际后到。 Jason R44整体PRE窄授、A34真实SAVE/完整自读与限定QA、R45唯一actualPOST已通过，指定窄位释放；仅同步既成事实，不预DAY。

- `SF-2026-ARXIV-2606-10722` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10722v1)§3–6/B必要，2+1+2=5。只bankpredictor语义/局部phase后缀fallback及CWE-NIAH-MMLU取舍，保密集upgate仍付费/额外参数WD与全费，不授全记忆恢复/4x墙钟或expertbalance无用。未核实现/复现；reader§84必要/actualowner/唯一PRE通过并依root委托窄授后已真实保存，reader§87唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2610-29340` — Daily2026-10-23，Oct22公开；MODEL_SOURCE M14必要精确v1原域/反侧及actual owner和原单段PRE由独立reader具名通过，2+1+3=6。root只按此位实际保存，保原论点、全部费用与适用边界；未核完整artifact或复现。独立reader已完整核新增、直接两侧与本人源注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-27580` — Daily2026-10-22，[Factual Access State exact-v1](https://arxiv.org/html/2610.27580v1)§2–4/C/D/F/G必要域，2+2+2=6。只masked双向relation-key接口与多view共value/平均key、读写消费条件，保early联合非唯一MLP槽、reverse另覆盖、matched-view/QAEdit自然回答反侧、自然context非open corpus及全费；不授事实真值/数据库事务或RAG普优。作者E17/reader R64必要Source/具体owner/PRE通过，actualPOST另见本日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2604-27401` — Daily2026-05-02补May1；v1§2–6及L必要层，2+1+2=5，coupling×扰动提名/实际因果分工差额深入。保RMS/abs符号、norm/下游传播、logit/模板/完整行为与CAA分类器待rerun；不授RLHF唯一因果、安全删除或普遍优势。未核artifact/复现；reader R42必要Source/owner/逐字PRE通过，root授本单段+本人注窄lease；作者已保存并顺读，reader非writer actual正文/完整两侧/本人注POST R44通过，root接纳并释放窄lease；作者仅行政同步既成状态并实际读回，不授DAY。

- `SF-2026-ARXIV-2602-21307` — Daily `2026-02-27`；[SymTorch exact-v1](https://arxiv.org/html/2602.21307v1) §4.1/5.1，PCA/原MLP/符号代理/identity对照及KV-off完整forward。2+1+3=6，具体函数近似缺口深入，仅采用投影与代理误差分账、离线搜索与dense/gated回退；不采用后版吞吐、跨域无损、内部算法唯一解释或生产SLO。root必要原源/实际owner PRE及实际正文/完整邻接/自身末注非作者POST通过，窄锁释放。未核代码或复现实验，不授整日完成。

- `SF-2026-ARXIV-2601-04600` — Daily `2026-01-10`；[exact-v1](https://arxiv.org/html/2601.04600v1) §4/5.1/5.2 Table2–3与§7 key-drift/跨层copy代价。原3+1+2=6，设计反证对应具体缺口深入，只采用edit recall与多跳access分账及复制干预的locality/fluency成本，不采Eq1形状、唯一hop-layer因果或普遍编辑失败。工程验收与回退为受限推断；未核代码或复现实验。root必要原源/实际owner写前通过；jan02_v3实际正文244–267及本注非作者写后复核通过，未重复原源审阅，日级Gate待验。

- Daily 2026-03-07：[KAN multilevel exact-v1](https://arxiv.org/html/2603.04827v1) §3/Eqs16–17、§4/Definition1/§4.3、§5.1/Table2。只吸收forward-equivalence≠默认gradient geometry及exact-preserving transfer与complementary relaxation分离；等FLOPs/L-BFGS/N5的函数回归和高方差保留，不采用PINN应用或通用训练加速。root准入与窄锁通过，作者实际写入，root实际原文/正文及邻接独立POST通过；未复现。

本章覆盖标准 FFN、SwiGLU、参数/FLOPs 与逐位置小例子，并将“知识存储”限制为可验证的机制命题。MoE 只建立接口，完整 router 与系统 trade-off 保留给第21章。

Primary-source 校验入口：

- Ashish Vaswani et al., "Attention Is All You Need", 2017: https://arxiv.org/abs/1706.03762
- Noam Shazeer, "GLU Variants Improve Transformer", 2020: https://arxiv.org/abs/2002.05202
- Mor Geva et al., "Transformer Feed-Forward Layers Are Key-Value Memories", 2020: https://arxiv.org/abs/2012.14913
- NVIDIA cuBLAS documentation（GEMM / cuBLASLt execution contract）: https://docs.nvidia.com/cuda/cublas/

- `SF-2026-ARXIV-2512-23905` — Daily `2026-01-02`；[Rethinking Dense Linear Transformations: Stagewise Pairwise Mixing (SPM) for Near-Linear Training in Neural Networks exact-v1](https://arxiv.org/html/2512.23905v1) §3–4、§9.1/9.3–9.5。5分具体operator gap深入，仅采用pairing/stage-depth容量与`O(nL)`执行预算、结构teacher及CPU kernel crossover；不授GPU/Large-LM普遍速度。B32/B256、NLL2.58nats/BPC3.03与1000/800steps不统一，因此隔离联合质量/速度headline，不否有效局部接口与全部实验。未运行代码；root必要原源/具体owner写前通过，实际正文/邻接及末注写后经root非作者复核通过。

- `SF-2026-ARXIV-2601-10639` — Daily `2026-01-17`；[STEM exact-v1](https://arxiv.org/html/2601.10639v1) §3.1 Eq4、§3.4、§4受控预算与§4.4直接消融。2+2+2=6，标准必要补读后长期采用深入核：只采用静态 up 地址保留 context gate 的计算/存储替代分支；不采知识因果、cache-hit性能保证或生产SLO。表/optimizer/CPU通信、decode未知 next token、有限350M/1B预算及dense共存相邻。root必要原源/具体owner写前通过，root实际正文/邻接及末注非作者POST通过，窄锁释放；未核实现或复现，日级未授。

- `SF-2026-ARXIV-2603-17624` — Daily `2026-03-20`；[SemanticRelations exact-v1](https://arxiv.org/html/2603.17624v1) §3.1–3.4/EqLD、FR、DR、§4.1–4.3/T2–6与§5/7。只采probe干预对象及relation/template联合验收边界，不采方向表口径、冗余唯一解释或next-token编辑保证；base dense/WordNet/SAE选择与成本限制保留。未核代码或复现实验。

- `SF-2026-ARXIV-2603-17231` — [EmotionNeurons exact-v1](https://arxiv.org/html/2603.17231v1)必要§3/Eq1–8、§4/T1、§5/T2–6与直接迁移/内容反侧、§6。仅成功人口→postactivation gate稀疏地址→生成控制的接口与分验；保伴随text WER非audio转录、judge/人选差别、强度/迁移反退和全费，不授语义纯净、唯一因果、内容正交/无损或完整部署保证，未核代码/复现。

- `SF-2026-ARXIV-2604-02990` — 04-07补04-06自然日；FedSQ exact-v1 III-A/B/Alg1、IV/T1。仅采用固定input gate下输入affine与joint参数平均分离，5x/4x为本章公式的数学推断，不是论文保证；DualCopy存储与trainable分账、binary surrogate、central schedule及CNN反退保留，不授Transformer迁移或联邦收敛。root非作者已实际核必要Source、具体owner/逐字PRE与写后正文/完整邻接/本人note，POST通过；作者同步本记录后释放窄锁。未核artifact/复现，不授日级完成。

- `SF-2026-ARXIV-2604-17673` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17673v1) §3–4及AppA/C/E/G/H必要，2+1+2=5。仅采用输入粒度×首轮聚合前非线性/深度的有限替代检验；toy无序operandpair划分、Fourier吻合非唯一因果、classifier与训练/heldout分母边界保报告，额外token/训练/采样全费。fresh实际必要Source及root actual owner/A49单段逐字PRE通过并授窄lease，作者写入并顺读局部；root实际非writer正文/完整邻接/本人注POST通过，lease释放，作者仅行政同步并实际读回，不授实现复现或DAY。

- `SF-2026-ARXIV-2605-01973` — Daily2026-05-06补May05；[MeGan exact-v1](https://arxiv.org/html/2605.01973v1) §5.1–5.3/6/Tables4–7、A2/A7/B2必要；2+1+2=5。只采条件query/层状态key-value、相对1的activation slope偏移接口，保混合对照/失败persona与全部控制器费用，不授冻结base即不遗忘、全局稳定或推理加速。root实际必要Source/具体owner及修后A4 PRE通过，授SwiGLU末尾指定单段及本注窄位；作者已保存并实际self-read；root非writer实际完整正文/两侧/本人注POST通过，指定窄lease释放；仅同步既成事实，不授DAY；未核代码或复现。

- `SF-2026-ARXIV-2610-21553` — Daily2026-10-17窗10-16；[exact-v1](https://arxiv.org/html/2610.21553v1) §3–6/8必要，2+2+2=6。只采addressed memory的row/shared-readout写权限与mounted-reference约束，保50事实toy、训练命中/新问法/未写实体分验、首token词面非完整事实与dense optimizer/anchor全费，不授生产模型完整知识写入。root实际必要Source/具体owner与最小PRE通过并授单段/本人注；作者已保存并自读，root实际正文/完整直接两侧/本人注POST通过。未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2509-00454` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.00454v1) exact-v1 §2–4/AppB.1–2必要，2+1+2=5。仅functional sparsity与gated FFN删点/已付工作分责，保critical平均非逐任务、outlier/阈值迁移/虚拟稀疏非净加速与全费，不采max-p冲突公式/未来模型普遍性，未看全表/像素/代码或复现。Ohm§53实际必要Source/评分/具体owner/逐字PRE通过，root协调完整Gate projection预算段后/persona条件斜率首段前单段位；已按批准稿真实保存，作者已完整self-read；Ohm§68一次真实非writer完整新增/完整直接两侧/本人注POST通过，依root已协调本指定窄位即时生效释放。仅同步既成事实，不授整日DAY。

- `SF-2026-ARXIV-2605-29826` — Daily2026-05-30补May29；exact-v1必要Source/当前owner/A57原PRE由唯一reader R103实际通过，首次2+1+3=6；只层提名与输入级delta消费，保非因果、同图局部性/顺序十次漂移、时间文表冲突与全费。root协调授2601-04600后本原单段+本人注，作者实际保存；唯一reader R106已实际读完整新增/直接两侧/本人注POST通过并释放，未核实现/复现，不预DAY。

- `SF-2025-ARXIV-2510-01879` — Hilbert，Daily2025-10-04补Oct03BJT；[REPAIR exact-v1](https://arxiv.org/html/2510.01879v1)§2.2–2.5/3.3旧有效必要复用，§3.1–3.2/T3–4/C T5–6/T8及F7正文新缺层经R286；2+2+2=6。仅错误率触发编辑池剪除/失败样本重聚重训/再整合与维护频率取舍；保variance/样本选择/merge配方未闭、Rel/Gen/Loc分责、PPL非事实真值、局部性退步与更慢维护/全费。不授零遗忘、精确融合算法或生产能力，未核像素/代码/权重或复现；整体PRE/真实SAVE/selfread/唯一POST只按本日canonical实际层，不由本注预签。

- `SF-2025-ARXIV-2510-08284` — Aquinas，Daily2025-10-11补Oct10；Godel R102 exact-v1 §3–5/式1–11/T2/A/B/G/H/J首次必要完整消费，449806B原件。2+1+2=5，仅缺问题格式控制与国家名读取控制双人口提名/后续mask诊断和模块训练分责差额深入；保概率加权/局部Taylor、控制mask数量与层型混杂、ComQA/QNLI大幅反退和全部费，不采纯文化/唯一槽位或免遗忘。未核全国家表/图像素/代码/复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2025-ARXIV-2511-03531` — Faraday，Daily2025-11-07补Nov06；exact-v1 II–VI/T I–III必要域，2+1+2=5。既有2024 ENN架构不重算新贡献，仅本稿系数阈值/浅深bump规则失效分责；保局部L1删项界非网络无损、40%系数非总参数、MSE/印factor不齐、近匹配条件/恢复预算及全部费用，不采完整prune recipe/语义解释/通用净速。未核图像素、代码/权重或运行复现；完整PRE/真实SAVE/fullselfread/sole实际POST仅本日canonical真实后到层，本注不预签。

- `SF-2025-ARXIV-2511-06273` — Daily2025-11-12补Nov11；COTN exact-v1 III-B–E/Alg1/Eq5–12/IV-A–D/T2–3必要，2+1+2=5，仅有限内部演化池回静态scalar与跨token状态分责gap深入。保lambda固定/type验证选择、max非absmax/非全轨迹、初态/梯度/runtime未闭、fixedstep与type反退和全展开/搜索/warmstart费，不采普遍稳定/可运行recipe/净速或金融电网应用保证。未核图像素/外部代码或复现；完整PRE/实际SAVE/fullselfread/同sole磁盘POST仅后到事实，不预签。

- `SF-2025-ARXIV-2511-21063` — Daily2025-11-28补Nov27，2+2+3=7；R62 exact-v1 §3–6/E/G/O/P必要，仅专训ASU/RASU/TASU→扩维sign的条件近似gap。保Gaussian/Rademacher区别、margin/collinear/zero端点、多层仅条件/记号与方向局限、N依误差/宽深/(m+n)N和全费；未核全部proof/实现复现，不授普通LLM量化/物理功耗。

- `SF-2025-ARXIV-2511-21414` — Daily2025-11-28补Nov27，2+1+2=5；R79 exact-v1 §3–5必要，仅basis/目标正则性与幅值/优化接口gap深入。保N1缩放、仅1DCk速率、orthogonal-vorthonormal条件、10M投影样本及反退/全费；未核代码/复现，不授通用冗余或PDE应用。

- `SF-2025-ARXIV-2512-01059` — Daily2025-12-03补Dec02；exact-v1 §3–5，2+1+2=5/sole R148/149；仅共享权重-v重复执行/减宽-v初始化差额深入。保12调用/16.9G-v11.3G、seed42/123与p≥.1961219不相容.031、1017<1020/硬件precision未披及全费；不采少参普遍优，未核实现复现，实际POST以后到记录。

- 2026-11-14：2607.10034v1原7，仅§2–6/B2.1代数identity/B10的query条件/A4.5与A5.3直接反侧采用域；不采全容量proof/所有随机界或pretrained热换。保可逆协方差、querymargin-v存储、构造/训练与完整新旧行为费用。Owner MODEL-FFN，12426原完整段/semantic marker与Dense→MoE交接保留。
- `SF-2025-ARXIV-2512-06288` — Daily2025-12-10补Dec09；原2+1+3=6，writer§64 exact-v1 §2/3.1–3.3 Alg1/Assumption1/Prop1–2/Cor1、§4/Prop3与§6标准必要；仅随机重权/指定人口与projection后的模型身份gap深入，不采用精确界全证明或所有深网压缩保证。保W/B选择、smooth/norm/depth条件、约1%exception/未压量、实验α.9/p.3和去projection与全费；未读全5/7–9/代码或复现，PRE/SAVE/selfread/same sole actualPOST依实际。

- `SF-2025-ARXIV-2512-06427` — Daily2025-12-10补Dec09；原2+1+3=6，§77真实读史及sole R146 §2–5/B3/B5与A4标准必要有效，writer额外已实际B1不抹历史。仅preactivation-v局部Jacobian联合条件/频率consumer gap深入。保critical O(1/l)/independence、σ记号切换/NTK负梯度符号、非full isometry、有限audio/denoise与全费；不采全NTK/全深度稳定/PDE效能，未核全proof/像素/复现，PRE/SAVE/selfread/same sole POST据实际。

- `SF-2025-ARXIV-2512-14531` — Daily2025-12-18补Dec17；2+2+2=6，same sole R44标准必要，writer另读§3.1–3.4/Alg1，仅共享切片与递归consumer/成本接口gap深入。保stride重叠反例、soft/STE/全循环未闭、354M40B/720M70B/FineWebEdu4096与ARC-c单token FLOPs非墙钟；不采完整算法、功能正交/客观难度或免费加速。未核代码/复现；完整PRE/SAVE/selfread/actualPOST依本日事实。

- `SF-2025-ARXIV-2512-12744` — Daily2025-12-17补Dec16，2+1+2=5；R141/§125 exact-v1§2.1–5/E1–7/3.1–7/T1–2/B1-E8–16/C/D-T3必要标准与单层-v整网/分布反侧复用，仅WS(X)+Wα经denseKL校准→静态bias折叠gap深入。保四A6000/lr1e-5/10epoch/b8/chunk128/大模型1.14–2.25h、25%PPL/部分QA退步、50%单batchTPS Llama64.279→64.131与量化kernel未来/全费；不采整网误差单调/tSNE等分布/旧知识全保/免费加速，未核代码复现，Source/PRE/SAVE/selfread/solePOST各按实际。

- SF-2025-ARXIV-2512-12448（Experimental）：[exact-v1](https://arxiv.org/html/2512.12448v1) §2.2/E4–9、§3/E11–15、§4开头/4.1/T1、§5及A必要配置。仅采跨前层forward connections与随机edge门联合路径选择、软训/硬阈值产物分验；全部2×2实验edge-only/node门future、E8开门概率非一般均值、gate计数非精确bits/FLOPs、F5强门R² .0033/Full .9921低baseline1及有限函数域反侧保留。不采科学/控制应用、唯一符号恢复、全局最优或净加速；全部候选/门/正则搜索、训练/grid/硬化编译和独立质量费用保，未核代码或复现。

- SF-2025-ARXIV-2508-01832 — Maxwell，Daily2025-08-06补Aug05；exact-v1 §3–4/6/AppC，2+2+2=6，仅kNN target→MLP参数化/概率消费gap深入。保remove-self/CE+KL、decoder仍KV、alpha目标口径未闭、GPT2–1.5B/7–8B局部与8A800五seed/反退/完整制备费；不回投后摘要2.5倍RAG，不采纯MLP FLOPs=全pipeline。未核代码复现；PRE/SAVE/POST依实际。
- SF-2025-ARXIV-2512-12132（Experimental theory）：[exact-v1](https://arxiv.org/html/2512.12132v1) §3.1–3.3、§4/5、A.5–6与R442。仅固定紧域的非零二阶、偶项抵消和乘法积木；保幅值／消差／精度地板、奇数阶导条件及全域指示/公共端点反例，不采Sobolev速率全结论、全LLM替代或代码/复现。
- SF-2025-ARXIV-2512-13480（Experimental）：[exact-v1](https://arxiv.org/html/2512.13480v1)，§2.1/§3/§4 T4/T7–8/§5.2，2+1+2=5；独立R451。MNIST小投影准确率91.66 vs97.79，另一VGG CIFAR有限反向；不将仅可训练量、秩或等距先验外推全部向量、驻留/执行及无损质量。
