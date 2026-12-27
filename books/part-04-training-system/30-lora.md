# 第30章 LoRA

**Knowledge Tree:** Part IV Training System：模型能力如何产生
**Stable Knowledge Node ID:** `TRAIN-LORA`
**Legacy Chapter:** Ch26
**Status:** 本版定稿

**Roadmap Intent:** 为什么低秩适配可以高效改变模型行为，而不必全量更新参数。

## 本章要回答的问题

第 29 章已经定义 SFT objective，一个预训练模型适配新任务时是否必须更新全部参数？LoRA 为什么把权重更新限制为低秩矩阵，能够减少可训练参数、gradient、optimizer state 和模型变体存储？这种节省为什么不会让基座模型的前向与 activation 成本消失？

本章的核心判断是：**LoRA 冻结基座权重，只学习一个低秩增量；它改变的是参数更新的表示方式，而不是 SFT、preference optimization 或模型 forward 的基本目标。**低成本来自更小的 trainable state 与 adapter artifact，而不是模型容量被免费删除。

本章使用 `W_0` 表示冻结的基座权重，`Delta W` 表示任务更新，`d_in`、`d_out` 表示线性层输入输出维度，`r` 表示 LoRA rank，`alpha` 表示缩放系数。

把第 29 章那批“规则完整就说明依据、缺规则就追问”的订单示范保持不变，只换一件事：全量微调让目标矩阵各个坐标都可更新，LoRA 只优化组成增量的两个小矩阵。这减少每套任务需维护的状态，却可能把对任务有用的更新排除在外。先跟一个[线性层](#低秩增量怎样进入线性层)算参数，再从[同一份 SFT loss](#lora-没有改变-sft-objective)反传，看冻结的基座为什么还要传递梯度。随后再按实际约束分流：更新空间不足看 [rank 与落点](#rank-与-target-modules-决定更新空间)，峰值仍过高看[完整 step 的内存账](#从可训练状态预算走到完整-step-预算)，要交付多个变体则把这一步沿[合并与动态加载](#merge-与动态-adapter-是两种资产策略)、[量化顺序](#为什么先量化再合并会得到另一个结果)和[重载核对](#checkpoint-与可复现性)算到底。

## 从 Full fine-tuning 的重复状态开始

设一个线性层为：

```text
y = W_0 x
W_0 in R^(d_out x d_in)
```

Full fine-tuning 学习同样 shape 的更新：

```text
y = (W_0 + Delta W) x
Delta W in R^(d_out x d_in)
```

当模型有数十亿参数时，每个任务都可能需要：

- 全量 trainable gradients。
- Adam 一阶、二阶 optimizer states。
- 完整更新后的模型权重。
- 分布式训练中的对应通信与 checkpoint。

全量更新在数据充足、需要大幅能力变化且训练预算允许时仍然合理：它不预先限制更新空间。下游适配通常不是从零学习整个世界；当任务数量增长、每份全量状态都昂贵时，LoRA 才提出一个可训练假设：有用的任务更新可以由较低秩的矩阵充分近似。这个假设要由实际任务验证，不由参数节省本身证明。

## 低秩增量怎样进入线性层

LoRA 参数化：

```text
Delta W = (alpha / r) B A

A in R^(r x d_in)
B in R^(d_out x r)
r << min(d_in, d_out)
```

前向计算变成：

```text
y = W_0 x + (alpha / r) B A x
```

`W_0` 保持冻结，只训练 `A` 和 `B`。Trainable parameter count 从：

```text
d_out * d_in
```

变成：

```text
r * (d_in + d_out)
```

LoRA 借用低秩分解思想，但通常不是先训练完整 `Delta W`，再对它做 SVD 截断。`A`、`B` 从训练开始就作为参数被直接优化。

这里限制的是 `rank(Delta W) <= r`，不是预先选定一份固定线性子空间。两侧都可训练时，输入与输出方向也会随训练改变；所有 rank 不超过 `r` 的矩阵通常不构成线性子空间，因为两个 rank-one 更新相加就可能得到 rank two。若固定一侧因子、只学另一侧，更新便受该固定因子指定的行空间或列空间约束。后面讨论固定 basis 与共享方向时，会再次用到这个区别。

把第 29 章短单的 `A0` 放大。用户问能否从 3 件库存中发出 2 件，并已给出至少留 1 件的规则。模型用这个位置预测 `A1` 的放行结论。为便于手算，假设 `A0` 在某层的输入是列向量 `x=(3,2,1)ᵀ`；这是隐藏状态，不是直接把三个数量填入模型。取无偏置的三维投影，关掉 dropout，`r=alpha=1`：

```text
W_0 = diag(1.375, 1, 1)     A = [1, -1, 0]     B = [0, 0, 0]^T
W_0 x = (4.125, 2, 1)^T     z = Ax = 3 - 2 = 1
y = W_0 x + B z = (4.125, 2, 1)^T
```

这个支路先读出一个差值，再把它沿 `B` 指定的方向写回三个输出。现在它**读到了差值，却还没有写回**。换成任何输入，读到的差值可能变，但写回量都为零，因为此时 `B` 为零。两个因子共有 `3+3=6` 个可训数，取代原来的 9 个；基座的 9 个数仍在。若把 rank 改成 2，两个因子就有 12 个数，反而超过全量更新。只有 `r < d_in·d_out/(d_in+d_out)` 时，这个矩阵才有参数量优势。

## 一个参数量小例子

假设线性层：

```text
d_in = d_out = 4096
r = 8
```

Full update 参数量：

```text
4096 * 4096 = 16,777,216
```

LoRA 参数量：

```text
8 * (4096 + 4096) = 65,536
```

该层 trainable parameters 约为 full update 的 `0.39%`。这个比例只描述该目标矩阵；整模型比例还取决于哪些 modules 插入 LoRA、是否训练 bias、embedding 或其他参数。

### 起点继承与训练后的保持不是一回事

常见初始化让一个 factor 随机、另一个为零，使训练开始时：

```text
Delta W = 0
y = W_0 x
```

模型先精确继承基座行为，再逐步学习 adapter update。具体初始化和 scaling 必须以实现与 checkpoint metadata 为准。

训练后的保持要在相近的目标任务成绩下比较。若只按相同训练步数检查，低秩更新在旧任务上退步较少，也可能在目标域学得较少。[固定 Llama-2 基座的代码和数学对照](https://arxiv.org/html/2405.09673v1#S4.SS3)为两类更新分别选择学习率，继续预训练按所见 token 记录，指令微调按训练轮数记录。代码继续预训练的目标成绩仍有明显差距。代码指令微调的一些工作点达到相近的 HumanEval 分数，低秩更新在三项旧域评测上的均值更高。实际选型要同时验目标分数、单列的旧任务门槛和训练及搜索成本。旧任务分数的保持只适用于已独立检查的评测范围。 <!-- source-family:SF-2024-ARXIV-2405-09673 -->

## LoRA 没有改变 SFT objective

第 29 章的 masked token loss 保持不变。下面的 `L_SFT` 先记未归一化的有效项之和：

```text
L_SFT(theta_adapter)
= - sum_t m_t log p_(theta_base, theta_adapter)(y_t | prefix_t)
```

若采用第29章的有效目标平均，还要除以该次归约域的 `sum_t m_t`（为零时没有这项监督）。冻结 `theta_base` 不改变这个分母，也不能让较短回答获得更大的 token 权重。

沿用两张订单的十个输入位置。短单有两个回答目标；长单在 `B0` 没给规则，先用 `B1、B2` 追问，用户补充规则后再用 `B4、B5、B6` 答复。监督所有回答的分母是 `2+5=7`；只学最终答复的分母是 `2+3=5`。后者仍把旧追问放在上下文里，却不再直接监督它。若用前者跑全量微调、后者跑 LoRA，短单每项的系数已由 `1/7` 变成 `1/5`，长单也失去了追问的直接信号。此时缺规则就猜答案，先查监督位置，不能先归咎于 rank。

变化的是可更新参数集合：

```text
grad(theta_base)    disabled
grad(A), grad(B)    enabled
```

同样，LoRA 也可以承载 DPO 或其他 objective。把 “LoRA model” 当作一种独立训练目标，会混淆 supervision、optimization algorithm 与 parameterization。

把目标与参数化分开后，就可以沿同一次反传看清节省来自哪里。对一个样本，令 `s=alpha/r`、`z=Ax`，并令 `g=∂L/∂y` 为上游梯度；忽略独立的正则项，链式法则给出：

```text
∂L/∂B = s g z^T
∂L/∂A = s B^T g x^T
∂L/∂x = W_0^T g + s A^T B^T g
```

因此，冻结 `W_0` 只是不为它形成并提交权重梯度，不会消掉输入梯度中的 `W_0^T g`。若 `B=0`、`A` 非零，起始 loss gradient 对 A 为零、对 B 一般可非零；若两侧同时为零，这两份 loss gradient 都为零。这解释了为什么常见初始化只把一侧置零，也解释了参数少与反向计算少不是同一件事。Batch 实现把这些外积汇总为矩阵乘法，仍须保存或重算相应输入与中间态。

回到短单。为看清一步，只取刚才这个位置对参数梯度的贡献，假设传到这里的 `g=(-1,1,0)ᵀ` 已包含损失归约的系数。因为 `z=1, B=0`，所以 `∂L/∂B=g`、`∂L/∂A=0`，传给前层的却是 `(-1.375,1,0)ᵀ`。只用这一份贡献做一次无动量、无衰减的 SGD，学习率取 0.25：

```text
B_new = B - 0.25 g = (0.25, -0.25, 0)^T       A_new = A
y_new = W_0 x + B_new (Ax) = (4.375, 1.75, 1)^T
```

真实一步要累加两张订单中所有使用这份权重的位置的贡献，再让优化器更新一次。即使某个位置本身不计 loss，只要后面的答案依赖它，它也可能收到非零的 `g`。手算的是固定输入下这一层的变化，不是整个模型更新后的答案。

## 为什么会节省训练显存

冻结的 base parameters 不需要保存 trainable gradients 和对应 optimizer states。主要节省来自：

- Trainable parameter 数量下降。
- 对应 gradients 和 optimizer states 下降。
- 每个任务只保存 adapter，而不是完整模型副本。

但 `W_0` 仍参与 forward。为了把梯度传给更早的 trainable adapters，backward 仍可能经过基座算子并计算 activation gradients。Activation、temporary buffers 和大部分基座矩阵执行不会按 trainable parameter 比例同时下降。

以刚才的 4096 维层为例，若梯度每个数占 2 字节，Adam 一阶、二阶矩各占 4 字节，单卡不分片，只数这三项：全量是 `16,777,216 × 10 = 160 MiB`，LoRA 是 `65,536 × 10 = 640 KiB`。若基座以每数 2 字节驻留，两边还各有 32 MiB 的原矩阵。这里没算因子权重、可能的高精度主副本、激活与临时空间。把序列加长，前面三项不动，峰值却可能继续升。

同一个反传公式还指出了另一种节省：固定输入投影 `A`、只更新 `B` 后，不再为 `∂L/∂A` 保存宽输入 `x`；对低秩支路的参数梯度而言，从前向保留 `z=Ax` 即可。这不删掉 `∂L/∂x`：更早的可训练层仍可能需要它，其它算子也可能为各自的反传保存 `x`。[LoRA-FA](https://arxiv.org/html/2308.03303v1#S3) 以固定 `A` 的行空间读取输入，改变了可学习的更新；完整 LoRA 的重算则保留原训练函数，用额外计算换驻留。如果输入原本已重算，就不能把同一笔驻留收益再计一次。固定子空间限制任务质量，或峰值不在这份激活上时，仍可保留双因子 LoRA 或重算；比较时在相同模型、序列长度、batch 和精度下分验任务质量与整步显存。<!-- source-family:SF-2023-ARXIV-2308-03303 -->

要减少跨层反传，关键不是单层权重是否冻结，而是它之前还有没有需要这个梯度的可训练路径。若只更新上部层，且被冻结的前缀不含可训练 embedding、prompt 或支路，就可以在前缀输出处停止反传；前缀仍要做前向。相反，在各层插 adapter 时，中间冻结层也要通过输入梯度把信号送到更早的 adapter。测量时应分别看可训练状态的显存、需要保留的 activation、每步时间和最终任务质量。[一项受限 A100 对照](https://arxiv.org/html/2507.08833v1)中，GPT2-xl 在 batch 4、长度 512 时的 LoRA 前向和反向都比 Full-FT 慢；这反驳少参数必然更快，不等整轮训练较慢或所有后端都无法融合低秩支路。减少可训练层可能损失表达力，需在同质量目标下再比较。<!-- source-family:SF-2025-ARXIV-2507-08833 -->

如果上部层的训练会反复消费同一份冻结前缀输出，还可把这段前向移到准备阶段。[Skip Tuning 的视觉语言对照](https://arxiv.org/html/2412.11509v1#S2.SS3)缓存固定浅层的图像与类别文本特征，只更新后面的层；它另用样本相关的类别采样收窄训练损失所走的文本分支，这会改变训练目标，不是在推理时删掉类别。前缀权重、预处理、增强样本或类别 prompt 变化时，缓存必须重算，不能复用旧表征；还要计入缓存准备、存放与读取，检查新类和低频类质量。固定视图的少样本分类对照不保证任意在线增强或生成任务的收益。若适配参数需进入前缀，则保留在线前向与必要反传，不把特征缓存用成有损冻结。<!-- source-family:SF-2024-ARXIV-2412-11509 -->

从 token 轴看，少算一些 Attention 连接，也不意味着少保留一些 token 的激活：每个位置仍参加该子层的前向和反传时，整段序列的中间态仍要保存或重算。长上下文微调还有另一条路：[LeMo 的受限实现](https://arxiv.org/html/2501.09767v1#S4)在进入每层的 Attention 或 MLP 分支前，按输入预测并选择参与计算的 token 块。算子只加载选中块，把更新写回原位置；未选位置在该分支得到零更新，仍沿残差路径带着原位置信息向后传递。省的是该分支实际参与计算与反传的中间态，不是删除原文本或服务端 KV，也不同于先算出完整结果再遮挡输出。

把结果写回原序列能保留逐位置监督的接口，但部分注意力连接已改变，所以不保原来每个位置的输出或梯度。各层选中的位置不同，还要支付预测、选择与非连续访问的成本；作者在受测长文本任务中观察到显存收益和部分质量退步，不能由跳过的比例推训练时间或服务加速。长距离证据被误删、短序列不回本或 kernel 不支持紧凑执行时，保留完整分支、原 LoRA 或已有的重算策略，再在同一质量目标下比较。（源：[v1 §4.2–4.4、§6](https://arxiv.org/html/2501.09767v1#S4.SS2)）<!-- source-family:SF-2025-ARXIV-2501-09767 -->

因此：

```text
trainable parameters = 0.39% of a target matrix
!= training FLOPs = 0.39%
!= GPU memory = 0.39%
```

精确收益必须拆分 weights、gradients、optimizer states、activations 和 workspace。

## QLoRA 进一步减少冻结权重存储

LoRA 仍需加载 base weights。QLoRA 将冻结基座以 4-bit quantized representation 存储，并让梯度通过反量化计算路径流向 LoRA adapters。

两者解决连续但不同的问题：

```text
LoRA   reduce trainable model states
QLoRA  additionally reduce frozen base storage
```

QLoRA 论文还讨论 NF4、double quantization 和 paged optimizers 等设计。它们分别处理 quantization representation、量化常数开销与显存峰值，不应全部简化成“4-bit training”。

Quantized base 不代表所有计算都以 4-bit 执行，也不代表 adapter、optimizer 或 activation 使用相同精度。Compute dtype 与量化误差需要单独记录和评估。

冻结基座也可以不让任务梯度穿过主干。[QST v1](https://arxiv.org/html/2401.07159v1#S3.SS2)让量化主干只做前向并提供逐层读出，独立的窄旁路消费读出，再与主干表征合成任务输出。相比仍需沿主干计算输入梯度的 QLoRA，这省去主干反传及为其保留的激活，但基座前向、层间读出、旁路训练和推理时的额外前向仍要计费。同一 OPT-2.7B 的 BF16 对照中，QST 比 QLoRA 占用更少训练显存，GLUE 均分也从 84.4 降到 83.0（表 1）。旁路的表达能力或净成本不合时，保留 QLoRA；冻结权重和减少反传都不保证任务质量不变。<!-- source-family:SF-2024-ARXIV-2401-07159 -->

压缩冻结底座后，任务 adapter 不一定要从随机参数开始。[CPET v1](https://arxiv.org/pdf/2307.07705v1#page=4)先在未压缩的冻结底座上训练同任务 adapter；只有目标层形状和更新坐标兼容，才用这份 adapter 初始化压缩底座上的继续适配。恢复模块与教师蒸馏要分开消融：T5-3B 混合压缩对照中 SQuAD 的 EM 上升而 F1 略降，非结构剪枝的 BoolQ 对照中加入蒸馏也不是单调改善。分别计入在未压缩底座上训练 adapter 的成本、压缩后的继续训练与额外可训练参数，以及部署时恢复模块的执行费；压缩体积不能替代时延或吞吐实测。目标坐标、质量或总成本不合时，保留在目标底座直接训练 adapter 的路径。<!-- source-family:SF-2023-ARXIV-2307-07705 -->

## Rank 与 target modules 决定更新空间

更高 rank 扩大允许的低秩更新族，也增加 trainable state、compute 和 overfitting 风险。更低 rank 更便宜，却可能限制复杂适配。

为什么只加训练步数未必有用？设同一层对短单和长单的两个线性无关输入，需要分别把输出修正为“只增加第一维”和“只增加第二维”。rank-one 支路对两个输入只能写出 `B z₁` 和 `B z₂`，它们都在同一条直线上。即使 `A`、`B` 一起学，也找不到**同一份**满足两项要求的参数。rank two 可以分别读出这两个输入、沿两条轴写回。但若能改变前层表示或改由后层修正，整网未必需要这里有两个方向。于是要分开问：这个落点能不能读到差别？读到后有几个独立的写回方向？

还必须选择 target modules，例如：

- Attention 的 Q/K/V/O projections。
- MLP 的 up/gate/down projections。
- 其他模型特有 linear layers。

只适配 Q/V 与覆盖全部 Attention/MLP 会得到不同容量和 artifact shape。最优 rank 与位置依赖任务、数据、基座和预算，不能从 LoRA 名称推出。

Rank 也不等于任务“本质维度”的直接测量。训练成功只说明该配置足以形成某个有用 update，不证明所有任务更新都严格低秩。

少量标签也不能单独决定 adapter 必须更窄：冻结基座与下游任务之间仍可能需要较宽的更新空间。可先分开固定 target modules 的 rank 对照，以及固定 rank 的 module 对照，而不是把两者一起增加后的收益全部归给 rank。[有限 DINOv3 分类对照](https://arxiv.org/html/2603.17782v1)中，QLoRA 在相同 all-linear 集合内提高 rank 后测试质量改善，但 DoRA 的 q_proj 小档并不随 rank 单调改善；较宽容量只能保留为待验候选，不能由标签数或这一局部排序签发通用欠拟合诊断。<!-- source-family:SF-2026-ARXIV-2603-17782 -->

容量验收还要绑定评价人口：人工筛清的 validation 与未筛的原始 test，即使后者数量远大于训练集，也不能由两者差距诊断训练过拟合或证明独立泛化。此处测试含不由单图决定的标签和类别不均衡，rank 小档另有 dropout 差异；target modules、标注与数据来源、独立动物/视频/时间切分、训练/搜索预算须分开核对。更宽 adapter、量化基座与更多可训练方向也不保证实际推理更快，整批时间除样本数不替请求延迟。质量切片、独立划分或完整成本未通过时，保留原固定配置、frozen features 与匹配预算的容量搜索，不用 aggregate accuracy 或参数比例批准新 adapter。<!-- source-family:SF-2026-ARXIV-2603-17782 -->

选择rank还须将新任务取得、跨任务迁移与旧能力保留分开验收，不能用单任务最优或矩阵谱解释三者。一个[受限rank sweep](https://arxiv.org/html/2512.15634v1)中，更大rank并非单调更好，同一rank偏好还可随base与任务反转，部分base的所有受测适配均低于原能力；这提供反证，不是通用最优rank区间或新的知识位置定理。应共同保存rank、alpha/缩放、targetmodules、数据/步数与评估消费者；单head置零、谱与参数距离只作代理，不认证完整因果或所有rank都比FullFT少忘。完整sweep、选点、适配/合并和新旧任务回归均付费；预算、迁移或保留质量不合时保原checkpoint、较窄adapter/普通固定rank与可信replay，不由参数更少或某个均分批准普遍更好记忆和净Serving收益。 <!-- source-family:SF-2025-ARXIV-2512-15634 -->

参数容量与一次更新消费多少样本要分开验收。固定数据与底座比较 LoRA 和全参微调时，应分别检查有效 batch、学习率和 rank。[OpenThoughts3 的有限对照](https://thinkingmachines.ai/blog/lora/#batch-size-effects)使用 10,000 个示例的子集，并在各配置搜索学习率。大 batch 的评估 loss 差距在所测更高 rank 下仍存在，batch 为 32 时的差距则随训练缩小。遇到这种现象，可以先回到已验证的小 batch，再比较 rank 或目标模块。作者提出 BA 因子的优化动态可能解释差异，曲线尚未隔离这一因果或确定其他数据与底座的阈值。比较两条训练路径时，应分别保留实际 token 数、更新次数、选参开销与总成本。<!-- source-family:SF-2025-TML-LORA-WITHOUT-REGRET -->

当 supervision 本身存在分歧时，rank 验收还要区分“能否拟合一个多数标签”与“怎样对待一个有多种合理判断的样本”。保留每个 item 的标注分布、歧义切片与训练 loss 轨迹，才能观察更新容量是否选择性地降低明确样本的 loss，却提高争议样本对既定标签的 loss。这里 annotation entropy 是外部诊断，rank 是参数化配置，逐样本 loss 是对当前 objective 的测量：三者不能合并成“高 entropy 就是错误数据”或“提高 rank 必然恢复不确定性”。在四个 encoder、两个 decoder 和 NLI 的受限证据中，争议样本确有这种轨迹，但 FullFT 对照只覆盖 encoder；最多 100 个标注者给出的分布也不是所有部署任务的真值。

因此，增大 rank、改用 soft labels 或换 PEFT 只能成为待验的 proposal，不能由该相关性直接升级为修复。原实验中 soft-label 条件仍可出现 loss 上升，跨数据集关系变弱，noise injection 也未给出 rank 唯一因果。验收应同时保留逐 item 的目标、歧义与 held-out 行为；多数标签 loss 上升不单独证明模型功能退化。标签清楚、固定 shape 或现有行为已达标时，静态 rank 与原 SFT objective 仍然合理，监督分布的解释责任继续交给第 29 章与 Evaluation，而不是让 adapter 替标注者决定真值。

<!-- source-family:SF-2026-ARXIV-2604-16332 -->

### Rank Threshold 必须绑定 Loss 与可证明假设

把某个实验中的最小可用 rank 写成通用 recipe，隐含假设不同 objective 共享同一优化几何。平方损失下可以在明确的
随机特征、NTK 与谱条件中给出充分 rank 阈值；换成 cross-entropy 后，同样的有限阈值一般不自动成立，只有再加入
PL 等条件才能恢复受限结论。经验最优 rank 还受样本量、类别数、层位置和 bias–variance 影响。

所以 rank 选择应沿 `loss + base revision + target modules + feature assumptions + evaluation slices` 出账，而不是
只记一个整数。理论阈值可缩小搜索范围，却不能取代行为验收；假设无法验证或 loss 改变时，应回到 rank sweep、
higher-rank LoRA 或 full fine-tuning。现有证据限于 Gaussian-iid/NTK 条件及少量 BERT/RoBERTa 分类实验，不支持
“任意任务 rank one 足够”之类的普遍结论。

<!-- source-family:SF-2026-ARXIV-2605-03724 -->

### 参数个数之外，还要区分统计上可见的更新方向

名义rank适合核算因子参数与训练状态，却不等于适配问题的统计复杂度。即使同样的低秩更新放在不同层，进入该层的activation与后续网络的敏感度也可能只让一部分方向影响输出。在单层冻结基座、标量输出、线性化视作精确、可实现的Gaussian回归模型中，令前向输入与反向敏感度的外积为特征，其总体二阶矩为C；模型KL只取决于更新差在C可见子空间内的投影。C本身不是A/B因子参数的Fisher：因子还存在保持BA不变的gauge自由度，统计不可见方向则可以进一步扩大同分布参数集合。不能把经验C的小特征值或少量校准样本的rank直接当成真实网络没有这些能力。

[这一受限几何分析](https://arxiv.org/html/2610.32854v1)把局部复杂度分成“可观测一阶方向数的一半”与剩余非线性奇异项，而不是只数参数或Jacobian的rank；同为满因子rank，残余项也可能不为零。反过来，C在环境空间奇异也不必使经典低秩回归结论失效：若其kernel不包含可由候选更新差产生的非零低rank方向，投影仍保留有关信息。还须区分拟合点的局部系数与整个允许参数域的学习系数；在相应解析/正prior与区域内部条件下，要比较同分布零集上不同rank strata，不能用当前点的局部曲率代替全域结论。这里的系数描述特定统计模型的渐近学习复杂度，不是有限步优化速度、任务正确率或最佳部署rank。

原文的合成冻结特征实验与RoBERTa句对回归都保留了线性化/Gaussian设定，后者逐次只适配一个projection；它们不证明真实多层语言模型的cross-entropy也满足同样公式。总体特征估计、二阶统计与多温度采样本身付费，Monte Carlo误差与温度模型误差也须分开，较低系数并未给出有效的层选择器或更好泛化保证。因而应把该分析用于说明“同rank为什么仍可能是不同学习问题”，保留loss、数据、层位置和可观测方向条件；若线性化、可实现性或统计估计不可靠，仍用独立rank/placement sweep与真实行为回归，不由理论系数签发更省训练或更强能力。<!-- source-family:SF-2026-ARXIV-2610-32854 -->

### Procedural knowledge 可能超出低秩更新的容量边界

当局部风格、格式或低维行为偏移所需的更新可由低秩矩阵充分近似时，LoRA 才能以较少状态达到目标；多步条件程序同时包含分支、状态转移和终态约束时，提高 rank 也未必恢复整条过程。此时“对话看似完成”与 terminal success 必须分开验收，否则局部步骤拟合会掩盖程序失败。

有限模型、任务和 rank 的实验只反证“继续加 rank 必然解决”，SVD 能量也不等于因果必需维度。若程序可外置，workflow/tool 加 verifier 往往比把控制逻辑全部压进 adapter 更可审计；若能力必须进入参数且低秩 gate 失败，可比较更宽参数化与 full fine-tuning，而非据此保证全量更新必能解决。LoRA 仍适合所需更新可由低秩表示、验证充分的任务，而不是被后发方案静默替代。

<!-- source-family:SF-2026-ARXIV-2607-21612 -->

## 训练 Rank、部署 Rank 与分配预算

容量是否足够与怎样花同一份预算，是两个不同问题。先以固定 rank 建立质量基线，再考虑更细的预算网格、跨模块分配或先宽后压；每条路径都要把最终产物成本与搜索、训练阶段成本分开。

Rank还决定可选择预算的步长，而不只是总容量：一个m×n矩阵的LoRA每增一rank便多存m+n个标量。把更新tensorize后，以多条受限Kronecker方向的CP分量求和，可把每步增量变细；[受限OPT对照](https://arxiv.org/html/2606.00428v1#S4)中2048²投影的一步由4096变为193个存储标量，但细网格来自方向结构受限，不保证同预算表达力或质量更强。应同时看原始质量曲线、相近预算点及声明cap内的tested可行集；更多容量点上的事后最大值不是独立选型证据。局部实验有早饱和、逐步改善和持续弱于LoRA三种情形，adapter optimizer-state少也不等总训练内存或时间少；全部tensor重构、搜索与留出确认都付费。任务、结构或净预算不合时，保留普通LoRA较粗rank网格、更宽方向或full update，不由预算步更细批准替换。<!-- source-family:SF-2026-ARXIV-2606-00428 -->

Kronecker结构也可从共享块的两阶段分解出发，保持block-diagonal乘法与固定shuffle，却让每个块独立学习，再把结果作为基座的加性更新。[一条受限Morpho分支](https://arxiv.org/pdf/2611.04462v1)让块数共同控制更新rank，在较少参数下也能形成full-rank矩阵；但full rank不等任意dense更新，每个方向仍受结构耦合。Generic、非退化条件下减少可保持结构的gauge变换，也不证明所有初始化消除了平坦方向或Adam必然更优。块大小、shuffle、scale、初始化与optimizer-state须随artifact绑定，全部块乘、布局、训练/merge及原任务回归仍付费；结构偏置、数值或净质量不合时，保普通LoRA、较宽更新或full fine-tuning，不由更高矩阵rank与较少参数批准普遍表达力、优化或部署收益。<!-- source-family:SF-2026-ARXIV-2611-04462 -->

训练容量也可以与部署容量分开决定，而不从第一步就固定最终 rank。一个替代分支先以较高 rank 学习 task delta，再截断并重建标准低秩因子；为避免物化完整权重更新，可分别对两个因子作 QR，在 `r_src × r_src` 的 interaction core 上做 SVD，再借两侧正交基恢复 target-rank 因子。按本章记号，设源 rank 不超过输入输出宽度，作薄 QR 得到 `B=Q_B R_B, Aᵀ=Q_A R_A`。于是 `sBA=Q_B (s R_B R_Aᵀ) Q_Aᵀ`，中间小矩阵左右只乘了列正交的基。若小矩阵的截断 SVD 是 `U_k Σ_k V_kᵀ`，就用 `Q_B U_k` 与 `Σ_k V_kᵀ Q_Aᵀ` 作新因子。这里已含旧缩放 `s`；加载器若再乘 `alpha_new/k`，就须预先在因子里抵消这个非零倍数。精确分解保留源 delta 的非零奇异谱，截断只针对这一矩阵近似；Randomized SVD 还有近似和随机误差，最小 Frobenius 误差也不保证任务质量无损。压缩可离线进行，或在训练中逐阶段降 rank，必要时继续 target-rank refinement。<!-- source-family:SF-2026-ARXIV-2602-10993 -->

这条路径以更大训练空间和分解成本换取固定部署 shape，并不免费提高小 adapter 容量。[LoRA-Squeeze 的受限对照](https://arxiv.org/html/2602.10993v1)中，极端 source→target 差会使任务表现崩塌，额外 refinement 或逐阶段退火可局部恢复；同更新步数并不等同同训练 FLOPs，学习率搜索、分解与后续训练都应计入预算。转换后的 rank、因子尺度、`alpha`、target modules 与训练状态处理须保持明确 identity，不能把旧缩放或 optimizer history 默默接到新 shape。spectral retention 失准、转换或总成本不合算时，直接训练 target rank、原 adapter 与逐任务回归仍是合理对照，不据平均提升选定普遍 rank schedule。

训练中降低rank也不一定按delta的奇异值截断：另一条分支同步删除B的一列与A的对应行，在非驻点保留一阶gradient项，再以gradient Gram近似局部二阶metric，按该代理选择rank坐标并补偿留下的参数，之后继续训练。[PrunedLoRA的受限机制](https://arxiv.org/html/2510.00192v1#S3)因此改变的是“删哪一对坐标、删后怎样接着更新”，而非恢复更多部署rank。给定正定可逆metric和mask的局部二次解，不等原LLM损失或mask搜索全局最优；Gram只保证半正定，两因子分别近似也没有恢复交叉Hessian。统计人口、逆的处理、成对mask、当前rank/alpha缩放和optimizer交接未闭时，不把打印公式当完整执行配方。高rank阶段、gradient/Gram、求逆与选择补偿、继续训练和超参/任务回归都计费，相同末rank不等相同峰值内存或总训练量；局部低rank与GLUE仍有反退，近Full FT平均也不保证全部能力。代理、数值或总预算不合时，保留固定rank LoRA、已验谱截断/分配或可负担的full update，不由最终小adapter签发全程省费与Serving加速。<!-- source-family:SF-2025-ARXIV-2510-00192 -->

选择rank坐标还可以直接询问下游质量，而不只比较谱能量或局部训练梯度：在同一已训练adapter中逐个移除rank-one分量，保持其它部分不变，测删后任务指标，再把损失较大的分量列为保留候选。[一条受限多风格适配分支](https://arxiv.org/html/2511.11236v1#S5.SS1.SSS2)用配对参考图的PSNR作这种测量，并以单个噪声时刻的clean-endpoint估计代替完整去噪来降低每次评估费用。它测得的是给定因子坐标、样本和这份近似消费者下的删除敏感性，不是分量的唯一语义、联删可加性或所有质量轴的最优rank。

因子基、层/分量mask、噪声时刻与解码评价域、选参人口和最终裁后artifact须共同保存，再用未参与选择的样本核完整采样质量；从测试集中取一图作validation，不能继续默认所有原测试样本仍是独立末验。风格指定路由与共享路由交替训练也会改变支持，不能由style独占一份adapter推断共享函数互不干扰。原有限比较同时改变placement、rank和训练目标，并有感知或风格分项反退；单步PSNR较好不授全部风格、指标或终点更好。高rank训练、逐分量/位置校准、路由/全部expert与生成回归均付费，最终LoRA参数少不等全程或部署净省；代理、划分或净质量预算失配时，保原固定rank/独立style adapter、较宽支集与独立完整质量sweep，不由一图删除分数批准最优容量或无损共享。

<!-- source-family:SF-2025-ARXIV-2511-11236 -->

重分容量也可消费最近一段训练实际走过的位移，而不先假设删去哪个坐标：固定此前active support，用因子snapshot差配合梯度均值和对角二阶proxy，估计各层局部loss扰动的绝对大小，再按每个有效rank归一、投影成有界的整数rank调整。[一条受限位移分配分支](https://arxiv.org/html/2611.04239v1)让分配依据可逐项追踪，却不让unsigned magnitude变成增加rank的边际收益，更不让梯度平方替代完整Hessian。轨迹EMA便宜但统计点在移动，冻结点Fisher-window更接近该点却多付前反传；还需支付snapshot、投影、mask/新激活坐标及optimizer交接和任务回归。有效rank上限也不等实际驻留参数、bytes或同训练费；代理、数值或净质量失配时，保固定rank、已验谱/局部剪枝与原adapter，不由一个loss单位分数批准全局最优或Serving加速。<!-- source-family:SF-2026-ARXIV-2611-04239 -->

多个模块共享压缩预算时，还可以把各完整delta的奇异值放入同一候选池，以统一谱阈值决定不同模块保留多少rank；这不同于每层都截成相同rank，也不改变小core分解的数学身份。预算首先应声明单位：一个rank在不同shape模块中占用的因子参数为`d_in+d_out`，因此总rank名额不等总参数、bytes或执行时间，未加权的谱排序也不是这些预算下的通用最优分配。[PARA的受限对照](https://arxiv.org/html/2604.27796v1)支持跨层分配这一替代分支，不把谱能量等同任务重要性；缩放、重根与阈值ties还须保确定的重建及名额规则。高rank训练、分解、预算搜索和加载后的逐任务回归都计费，真实runtime若不支持异质rank，或内容保留/总费不通过，应保留原adapter、已验证的uniform target-rank与较宽预算，不从较少rank签发多租户吞吐或无损能力。<!-- source-family:SF-2026-ARXIV-2604-27796 -->

若不想先训练完整高rank delta再分解，也可将早期训练仅作rank search：为各adapter学习重要性系数，与LoRA因子共同warm-up；把系数投影到总和为adapter数量n的simplex，再按`r_i=floor(r_0*omega_i)`调整shape并重置因子，有限次交替后固定rank profile。最终把omega全部置1、再次重置所有A/B和训练schedule，再从头训练普通异质rank LoRA；留下的是结构选择，不是前期warm-up权重或一个继续工作的soft gate。<!-- source-family:SF-2026-ARXIV-2610-37206 -->

[SimplexLoRA的受限分支](https://arxiv.org/html/2610.37206v1#S3.SS1)以短search替代部署期动态结构，simplex只限制总rank名额；异形矩阵仍须按各自`d_in+d_out`重算真实参数/bytes，不由总rank签同param预算。简化凸目标/Jensen给出的结构启发也不证明离散rank与非凸神经训练全局最优，局部NLP/微调收益不代表全部任务或runtime获益。全部search、反复初始化/shape调整、最终重训、超参和持出回归都付费；系数坍缩、shape支持或净质量失配时保固定uniformrank、谱分配与原adapter，不由warm-up很短免去训练费。

部署存储预算还可以与低秩因子的直接表示解耦，而不再把更新本身截成更低 rank。一条训练后分支先以基座权重的奇异方向构造带可重复随机扰动的候选 basis，再对已训练的因子求近似系数，按预算保留部分 basis，用系数、索引和 seed 重构更新。它改变的是传输产物，不是原训练 objective；base revision、basis 构造和重构规则须共同绑定。[受限 post-hoc 对照](https://arxiv.org/html/2604.08368v1)中的 least-squares 后 top-k 是近似选择，并非最优稀疏重建保证，部分模型的 MMLU 与更低系数精度仍退步；理论又依赖特定初始化、数据与谱衰减条件。SVD、basis 求值、压缩与加载重构都需付费，少参数或少 bytes 不证明推理更快。基座不匹配、重构误差或实际任务回归时，保留原 A/B、较宽传输预算和逐任务验收，不用权重空间近似替代行为检查。<!-- source-family:SF-2026-ARXIV-2604-08368 -->

还没有任务更新或校准输入时，也可从基座权重的谱提出容量先验，而不是先训练高rank再压缩delta：一条[受限适配分支](https://arxiv.org/html/2507.00327v1)用各目标矩阵的stable-rank分配不同LoRA容量。这个量描述原权重谱的集中程度，不是任务所需更新的rank、目标重要性或最优预算证明；非整数proxy如何取整、不同shape的参数/bytes成本、target modules与基座版本都应明确，再由真实任务验证。参数化rank只是上限，零初始化和优化过程都可让实际更新rank更低，不能把基座rank的数学下界移给学习增量。它节省一部分逐任务搜索，却仍支付谱扫描、异质rank训练/加载、可选随机prefix更新和validation回归费用，暂时少激活因子也不等释放全部训练状态。先验与任务失配、质量或完整预算不成立时，保留均匀rank、任务校准或独立rank sweep，不由更多方向、相关谱图或平均分签发泛化、低开销或全域适配保证。
<!-- source-family:SF-2025-ARXIV-2507-00327 -->

### 固定 Rank 下，压缩距离还要回到行为影响

只最小化 adapter 的 weight-space reconstruction error，在轨迹同质、参考行为不足或部署只关心参数近似时最直接；Agent 数据同时来自不同任务和决策路径后，两个参数距离接近的更新可能对动作分布产生完全不同的影响。此时“可合并或可压缩”不能只由矩阵距离决定：应在版本化 reference histories 上比较候选更新引起的 decision-distribution change，把行为效果近似相同的方向视为冗余，再将平衡后的更新投影回固定 rank 的 tangent space，同时约束 effective-weight error 与 decision distortion。

Reference-history builder 与 evaluator 拥有被观察的行为几何，compressor 只能提出低秩投影；held-out acquisition、transfer、原能力与安全回归通过后，release gate 才能提交新 adapter。其 identity 至少绑定 base checkpoint、原 adapter/update、reference histories、behavior metric/evaluator、projection revision 与 rank；否则同一个 `r` 不能表示同一种行为容量。

这种行为感知压缩用 reference selection、Jacobian/局部几何估计和校准成本换取固定 rank 下更少的行为冲突，但局部线性近似与 reference coverage 都可能失效，稀有关键行为还可能被误判为冗余。历史不足、任务稳定或 weight approximation 已足够时，应回退标准 LoRA 投影、提高 rank 或 full fine-tuning。exact-v1 结果只覆盖作者使用的两个模型规模与两个 Agent benchmark，不证明该几何可跨任务迁移，也没有排除安全和基础能力退化。

<!-- source-family:SF-2026-ARXIV-2609-12896 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-07850:start -->
为每个预算单独训练 LoRA 最清楚，却会产生多个不可共享的 adapter revision。若部署需要动态 rank，可让同一 adapter 的 ordered factors 形成 nested sub-ranks，并把训练目标和 artifact identity 绑定到可用 rank set；验收同时报告关键 rank 的单点质量与 rank–accuracy curve/AURAC，不能让平均曲线掩盖低 rank collapse。该路径减少多 checkpoint 成本，却依赖方向 ordering、任务分布和 kernel 支持；固定预算或某一关键 rank 不合格时，回退普通固定-rank LoRA。 [受限证据：arXiv:2605.07850v1]
<!-- semantic-body-binding:SF-2026-ARXIV-2605-07850:end -->

可用 rank 不只随部署预算变化，也可能在训练中重新分配。对 base MoE 的每个 expert 都挂同样 rank 的 adapter，能冻结容量预算并保持对照简单，却未必匹配当前数据实际激活的专家。一条相反于先大后裁的分支先启用小 rank，再按 routing-weight EMA 与 gradient–weight rank importance 的乘积、除以现有容量惩罚，逐层提出 rank 增长；router 先 warmup 冻结、后与 adapter 联合更新。该统计是当前训练人口上的容量需求提案，不是 expert 能力的因果标签，也不同于把多个 LoRA 自身组织成 experts 的另一类设计。

增长 mask 必须与分配的存储、优化器状态和总预算分别核对：预先配置 `r_max` 的 A/B，再启用其中部分方向，只减少 active rank，不自动减少 allocated memory；每次向上取整的 quota 也不能在缺少剩余预算约束时自签精确终态容量。routing 同时变化、删除完整 expert 的消融，都限制“收益仅来自 rank 分配”的归因。DR-LoRA 在 OLMoE/Phi 的受限训练中有任务收益，但部分知识/选择题指标退步，4×L40S 下完整训练墙钟比普通 LoRA 更长；统计、growth schedule 和状态恢复都要计费。异构容量收益不稳或调度/存储成本无法摊销时，固定-rank LoRA、已有的先大后裁路径与 full fine-tuning 仍是独立选择，而非被增长策略淘汰。<!-- source-family:SF-2026-ARXIV-2601-04823 -->

## Adapter Placement 也在控制知识获得与泛化边界

固定在所有 target modules 使用同一 LoRA 配置，最容易复现，却假设不同层对 acquisition、transfer 和 boundedness
承担相同责任。按 early / middle / late / full-stack 进行受控干预，可以把 placement 作为实验变量，判断某类更新
更依赖表征入口、组合层还是输出附近；但这些层位偏好是 checkpoint 与 objective 的经验属性，不是跨架构固定语义。

局部放置减少 trainable state 并可能限制副作用，却也可能漏掉跨层协同、在 distribution shift 后失效，或把局部
相关性误当成因果 owner。上线前应在 acquisition、held-out transfer、原能力回归和安全边界上联合重验；收益不稳时
回退 full-stack LoRA、重新选层或 full fine-tuning。Placement 必须进入 adapter identity，不能只记录 rank 和 alpha。

<!-- source-family:SF-2026-ARXIV-2607-25663; daily-trace:papers/2026/07/29/README.md -->

层位之外，hybrid language model 还要选组件类型：同一层中的 recurrent/linear-attention 与 softmax-attention 路径，可能以串行或并行拓扑参与前向。因而 target-module identity 应同时记录层位、组件和真实挂载路径；先固定 rank 并验证 adapter 确实落在预定模块，再比较 recurrent-only、attention-only 和组合更新的任务获得、迁移与原能力回归。组件参数更多并不保证适配更有效。<!-- source-family:SF-2026-ARXIV-2604-22127 -->

这增加模块发现、候选训练、adapter 版本与部署路径成本；同 rank 不等于同可训练参数或同执行预算。受限的两种 sub-1B hybrid 模型在不同任务上给出方向不一致的结果，部分配对置信区间跨零，不能据此认定拓扑是唯一原因或宣布 attention-only 跨架构最优。下一轮应以同预算、held-out 迁移和执行成本共同验收；收益不稳或无法精确挂载时，保留已校准的普通 attention/full-stack LoRA 或 full fine-tuning。

若基座本来就是MoE，还须区分在整个模块旁加一条bypass、在各expert外加分支，以及更新expert内部gate/up/down权重；这不是仅换一个rank数。Native权重上的低秩变化会经过已有非线性feature与路由，故局部矩阵rank不限制整层响应只能沿同样少的方向。[受限MoE适配对照](https://arxiv.org/html/2610.26370v1#S4)据此比较适配位置，但更好目标拟合可伴更差旧能力，回到native weights也可用下游质量换保持，不能宣统一Pareto最优。辅助负载平衡还会约束窄域专门化，作者未找到优于零系数的共同取舍，不意味着部署可以忽略容量或热点。参数预算、router是否更新、LR选择和总训练费须分别配平，probe rank不证明唯一原因；任务、保持或负载失配时，保留原attention/共享adapter、经验证的balance与独立双侧回归。<!-- source-family:SF-2026-ARXIV-2610-26370 -->

### 初始梯度只能提出 Adapter Placement

全层部署 LoRA 是信息不足时的稳健基线，却也把预算花在不同贡献的模块上。能否用一小批样本先挑候选？令 `G_i` 是第 `i` 个样本对某个投影权重的梯度。由章首反传式，`B=0` 时只有 `B` 收到因子梯度 `s G_i Aᵀ`。大梯度若恰好落在 `A` 读不到的方向，这次初始化就用不上它。

[一种初始梯度估计](https://arxiv.org/html/2605.06183v1)对随机初始化取平均。若 `A` 的元素独立均匀分布在 `[−1/√d_in,1/√d_in]`，每项方差为 `1/(3d_in)`，交叉项期望为零，故 `E[AᵀA]=rI/(3d_in)`。代回梯度平方范数，可用

```text
PAGE = s² r/(3 d_in) × mean_i ||G_i||_F²
```

估计这个支路初始能收到多大的梯度。这里是逐样本平方再平均：若两张订单在归约时等权，且梯度等大反向，分数仍可很高，平均梯度却为零。按有效位置归约时，则要把各单的实际权重算进去。还要付出校准前反向的费用。原对照中浅层 FFN 下投影的峰值位置跨任务相对稳定，但在 Qwen3-8B 与 LLaMA-3.1-8B-Instruct 上分别是第 6 和第 1 层（按原文编号）。<!-- semantic-body-binding:SF-2026-ARXIV-2605-06183 -->

初始局部梯度不是最终能力的因果证明，也不能看到跨层协同。现有证据只覆盖两个 8B 模型家族和四类任务，不包含 MoE、VLM 或长期训练漂移。因此 placement proposal 必须经过 held-out regression 和部署成本 Gate；probe 不稳定或回归失败时，回退 full-stack LoRA、重新选层或 full fine-tuning。

容量预算也可以先决定 adapter 放在哪些层，而不改每层 rank 或轮换原参数。一个静态 proposal 用校准输入测相邻层 representation 的 CKA 差异，将变化较大的层列为有限 adapter placement；encoder CLS 与 decoder last-token 是不同测量人口，变化并不证明该层对目标任务更重要，也未识别层间组合效果。[LayerLoRA exact-v1](https://arxiv.org/html/2602.05988v1)仅在所测 encoder/decoder/VLM 设置支持这条 allocation 分支：减少 adapter 参数与把节省预算重新加到 rank 是两个实验，后者仍有任务退步，ScienceQA 半参数结果也略低于全层。Representation extraction、校准样本与任务回归都有成本，trainable count 不代表总峰值内存或时间；校准失配、组合不稳或任务收益不足时，应保留全层 LoRA、已验证静态 target modules 或独立质量 sweep，不能把 proxy 排名直接发布为容量真值。<!-- source-family:SF-2026-ARXIV-2602-05988 -->

Placement 还会决定多个 adapter 能否共享中间状态，而不只是可训练参数多少。若架构让前半层写入 shared compressed KV、后半层主要读取，把 LoRA 限在读侧可保留共享机会；但名字叫 decoder 的层仍可能是 KV producer，必须按真实依赖冻结其 K/V 与 compressor 路径，而非按层号一刀切。共享资格还要求相同 base、输入与 producer identity；每个 adapter 自己改变的 sliding-window state 仍私有，不能由共享 global KV 推成全部 cache 可共享。

[一组受限的 causal encoder–decoder 适配对照](https://www.mindlab.im/updates/adapting-causal-encoder-decoder-models-with-lora)中，block 20 同时是首个 decoder 与最后一个 KV writer；冻结其写路径后，decoder-half rank16 的 validation loss 接近全层 rank16，但全层 rank8 同样或更好。三 seed 的 Geometry3K validation 与单 seed 的 test、长训和 A2UI 只支持局部选择，不证明所有任务只适配 decoder 最优。Optimizer offload 下少一半 adapter state 主要省 host 状态，峰值 GPU 并未减半；gradient energy 也不等消融重要性。训练、状态驻留与回归都计费，质量或共享依赖不成立时，保留全层适配和独立 cache。<!-- source-family:SF-2026-MINDLAB-CED-LORA-20261029 -->

Placement也可在训练中保持连续，而不先把层集合选死：固定backbone，为各层adapter的残差贡献学习任务相关的soft gate，并以gate幅度的正则限制候选结构。[受限结构学习分支](https://arxiv.org/pdf/2509.03057v1)支持把可微搜索与离散部署分成两个决定，但有限sigmoid通常不会精确为零，gate之和不是实际被删除的模块数，更不等FLOPs、驻留状态或可执行skip；task-specific常量也不是逐输入router。若要据此部署更稀疏结构，还须另行定义裁除规则并在裁后重新验质量与真实runtime，不能由soft权重小自动省掉分支。原局部NLU对照缺充分配置/不确定性，不授普遍鲁棒或压缩收益；基座前反向、全部候选adapter、搜索/选择和独立回归均付费。裁后行为、任务支持或净预算失配时，保留原soft组合、已验固定placement/rank或普通adapter，不以参数比例签发实际加速或能力保持。
<!-- source-family:SF-2025-ARXIV-2509-03057 -->

静态 placement 在任务与预算稳定时便于固定训练接口；若同一批样本在不同层产生不同更新方向，还可以选择“哪条样本梯度写入哪层”，而不先改变 rank 或部署时的 router。一个受限分支将每层 adapter 的逐样本梯度，与小支持批次的该层梯度作内积，再在批内归一化并随机选择部分样本，只聚合被选梯度更新这一层。各层因此可以消费不同样本，基座仍冻结，forward/backward 不会因更新稀疏自动消失。[必要机制](https://arxiv.org/html/2603.09865v1#S3.SS2)的支持集合默认来自训练集，不是独立验证集；对齐只是当前训练目标的 proxy，不能把一阶方向分数当成有限步必优或泛化证明。支持集合、抽样与选择规则应随 adapter 和训练配置保留，这是由该接口推得的验收要求。<!-- source-family:SF-2026-ARXIV-2603-09865 -->

这条选择支付逐样本梯度与支持梯度的费用：缓存再聚合可少做一轮反传，却增加梯度存储；先算分数并释放，再按选择重算则增加 forward/backward。[有限对照与直接反侧](https://arxiv.org/html/2603.09865v1#A2.SS3)中，两种实现的峰值内存和训练时间都高于普通 LoRA，确定性 Top-k 选择还明显差于随机选择，部分任务也退步。少更新一些样本—层对因而不等于免费加速，平均质量提高也不替代逐任务回归；更大梯度投影没有控制二阶项，不能发布最快下降保证。支持代理失配、样本噪声或资源预算不合算时，保留普通 LoRA、已验证静态 target modules 或单独的数据选择，不把本分支覆盖成统一稀疏训练规则。<!-- source-family:SF-2026-ARXIV-2603-09865 -->

更新支集也可以在layer粒度由任务读出提出，而不只由参数或activation幅度决定：先冻结基座，从同一输入的各层last-token表示训练共享分类器，以各层任务表现提出候选更新层；再只更新选中层与共享头，平均这些层的监督loss，分类时汇总多层预测。这把“哪些原参数可写”与“从哪些中间表示读答案”连起来，但未选层仍参与模型计算，少更新层不等截短网络、独立多个模型或按比例减少完整反传费用。

[有限层级适配研究](https://arxiv.org/html/2511.11315v1#S3)只支持这项接口分责：正文的双指标非支配规则与伪码的近各自最大值交集不等价，选集为空和投票平局需另定，打印梯度也不作完整网络训练配方。共享backbone与分类头会使层级预测相关，跨层分数标准差不认证独立语义、重复试验稳定性或集成错误的指数下降。应绑定checkpoint、probe人口/顺序、classifier、真实层选集、监督与vote规则，分别测选择、完整适配和旧/新任务质量；所有probe、训练、多个读出与独立留出回归均付费。原有限分类与数十亿可训参数结果不授通用生成、无损或比LoRA净省；选择/留出或retain回归未闭时，保固定更新面、普通LoRA/完整适配与独立最终层读出，不用少层或投票数批准部署。<!-- source-family:SF-2025-ARXIV-2511-11315 -->

若层读出并不足以预测训练后的可塑性，还可以把每层当作独立受测更新支集：每次从同一base开始，只训练一个layer、冻结其余层及embedding/head，再用相同任务recipe与full-update比较；未训练层仍在前后向路径中。[受限RL层扫描](https://arxiv.org/html/2607.01232v1#S3)用`(S_layer−S_base)/(S_full−S_base)`描述该配置下的增益比例，分母接近零或为负时须另解释，不能把它叫作删层重要性、能力唯一存放位置或与任务无关的内在rank。部分模型/算法作全扫描、其余只测部分层，选最好层又使用ID benchmark而非独立选点留出；全参基线的LR搜索后沿用于各层，所选top/bottom层仅一个3倍LR复测，也未穷尽各层最优。全扫描、完整反传、full/LR对照与旧新任务回归都付费，较少可训练参数不自动按比例省训练墙钟；原文三次evaluation-v-training重复口径亦不合并成更强复现结论。支持、选点或保留质量不稳时，保固定较窄更新面、普通LoRA/全量更新与独立测试，不由局部fraction高就批准通用单层替代。<!-- source-family:SF-2026-ARXIV-2607-01232 -->

更新面还可以由受限行为probe提出，而不只按rank或层名选择。对FFN中间坐标，分别从带refusal的有害输入与良性输入，由平均activation与down-projection列共同构成重要性代理，取有害top-K与良性top-K的差集，再用row mask约束up/gate的LoRA增量。这把“在哪里更新”与低秩因子分责；所选坐标只是该probe人口的候选支持，不是已识别独立的安全语义，也不保证删除了所有通用能力干扰。<!-- source-family:SF-2026-ARXIV-2604-08881 -->

[PreciseShield的必要多语/多模态对照](https://arxiv.org/html/2604.08881v1)只支持该受限适配分支，跨语言/模态transfer仍部分且不对称；neuron数量或重叠与ASR相关不能独归语言相似性或唯一safety机制。MM-Vet/MGSM存在退步，单judge与有限human核也不授无bias；原masked-update公式与伪码forward不完全一致，不发布唯一训练recipe。probe、refusal标签、mask身份、适配、完整forward/backward与utility回归均付费，少量trainable参数不等总训练省费。人口、模型坐标或utility失配时，重新probe并回归原LoRA/完整适配与独立policy检查，不让adapter或activation放大替代第72章外部权限/安全gate。

更新支集也可以由少量有标签任务的梯度提出，再约束辅助监督对原参数的写入，而不只由activation或低秩rank决定：先在同一checkpoint上汇聚目标QA的有符号梯度，再取绝对值，在各线性矩阵row内选择若干参数，联合QA与伪caption训练时只更新这些坐标。[受限多模态适配分支](https://arxiv.org/html/2510.03232v1)因此需要区分绝对均值与均值绝对值、逐row参数与整个neuron；梯度相消和标签人口会改变选集，不证明这些坐标只拥有QA知识或已保留通用能力。Caption teacher、生成器及重新初始化后消费合成QA的最终模型是三个身份，伪caption与自产QA都不能自行取得真值；打印目标符号未闭时不补成逐式训练配方。部分切片加mask反退、缺少等稀疏随机支集对照，少标签或少更新参数不等低总费；teacher、梯度选取、两阶段训练、QA生成和独立旧/新任务回归均计入。标签、支集或retain质量不合时，保留可信真实QA、普通固定更新面或完整适配及原checkpoint，不由一项下游总分批准知识已无损转移。<!-- source-family:SF-2025-ARXIV-2510-03232 -->

若更新面已经很小，却在选参时仍需为全模型形成梯度，峰值瓶颈可能发生在适配开始之前。可先在下游样本上前向收集输入activation的绝对均值，乘对应原weight的绝对值，再按每layer或neuron的配额选原参数，随后只对该支集做常规梯度微调。[FPS的精确v1分支](https://arxiv.org/html/2510.27359v1#S3)省掉的是selection所需的全backward，不是全训练无梯度，也不是一张样本的forward等于完成对D的统计；幅度代理没有证明稀疏目标最优或因果重要性。Checkpoint、输入统计人口、范数、坐标粒度/预算与最终mask须共同保存，任意逐元素mask也不自动变成物理稀疏kernel或按比例少activation/optimizer驻留。分别验selection峰值/时间、完整微调总费与质量，不能把局部近9倍显存/约2倍选择时间移作训练或部署倍率；同tunable预算下FGVC/VTAB均值仍低于梯度选参对照。全部样本前向、统计/排序/mask、后续反传与新旧任务回归都付费，不把标签未参与选参当无监督能力证明；代表人口、支集或净质量失配时，保可信梯度选择、固定更新面/普通LoRA或完整微调，不让较小selection峰值批准无损适配、通用重要性与服务净速。
<!-- source-family:SF-2025-ARXIV-2510-27359 -->

跨语言更新面还可先分别以safe/unsafe activation差与方差提出候选，再取各语言top集合的交集，并用数量/module匹配的随机抑制及跨语言状态注入检查其行为关联；交集本身不证明共享安全机制。[Safety Kernel的有限分支](https://arxiv.org/html/2610.24614v1#S3.SS3)将LoRA增量限制在这些FFN输出坐标，基座权重冻结却不使后层行为独立不变。所测安全收益与效用仍有取舍，未参与discovery的语言改善也不等所有阶段未见、全语言或新攻击安全。候选/标签、全部干预和适配及独立policy/utility回归均付费；坐标、模型或行为支持不合时重新probe、保普通LoRA/完整适配并独立验收，不让神经元交集或adapter替外部权限与安全gate签字。
<!-- source-family:SF-2026-ARXIV-2610-24614 -->

若关联probe不足以决定更新面，还可先比较目标任务与counterfactual prompt的activation差，只替换候选子空间的分量、保留其余activation，再按任务输出受损选择attention/MLP组件。这样用干预敏感性提出更新支集，而不把activation差直接认作因果能力；SAE feature可帮助解释，实际训练的组件范围仍须单独声明。[TITAN的受限翻译对照](https://arxiv.org/html/2610.21456v1)还在未按该支集训练的模型中做knockout，减少“先选再训再证实”的循环，但多属性counterfactual、阈值与单基座仍不识别唯一完整circuit，不同语对也各自重新发现。部分TER退步，同trainable参数预算不等匹配发现、SAE、SFT/DPO及搜索总费；不能据低参数比例或跨语对结果承诺无损迁移。干预、坐标或retain回归不可信时，保留普通LoRA、完整适配与独立任务验证，不把解释mask直接当发布许可。<!-- source-family:SF-2026-ARXIV-2610-21456 -->

参数高效适配也可以先成为测量对象，而不只用于减少更新状态：冻结基座，为每个选定投影分别训练rank-one增量，记录两因子之间逐token的标量，再将跨层、跨模块这些标量交给稀疏解释器。[一条受限reasoning适配分支](https://arxiv.org/html/2511.06739v1#S2)用小的可训差额缩小观察面，不是说全网只有一个方向或基座原本只靠这些单元推理；因子反向缩放可以保持同一矩阵更新却改变中间幅度，读数身份应绑定实际参数化。相对base与full-finetune的增益恢复率，也不能改写成完整准确率或所有能力保留。高激活文字、自动monosemantic分类和跨层SAE只提出功能假设，置零后输出KL变化不认证该语义有益或唯一必要；方向steering未得到明确因果结果时，不能由解释流畅补成控制成功。应共同保存基座/适配数据、target modules与缩放、activation人口/位置、解释器和留出干预，分别验目标任务、原能力及非目标损害。全部teacher轨迹/适配训练、全层取值、解释/SAE与独立因果和能力回归均付费；坐标、解释或真实行为证据不足时，保普通LoRA/完整适配与原模型行为测试，不由少参数、增益比例或漂亮feature名称批准唯一reasoning回路、无损和净速。<!-- source-family:SF-2025-ARXIV-2511-06739 -->

解释器还可以只帮助选“在哪里更新”，而不直接过滤“应注入什么更新”。例如先用目标域相对其他域的SAE特征活跃度提出层集合，再仅在这些层加入经适配得到的raw task vector；activation字典提供的方向并不自动成为weight增量的合法投影坐标。[SAE-guided layer selection的受限对照](https://arxiv.org/html/2605.28649v1#S5.SS4)中，raw增量优于作者所测feature-filtered分支，但这不证明所有SAE干预失败或一般几何不相容；原投影符号缺少回到矩阵的明确lift，不能照录成通用recipe，norm ratio也不能直接叫平方能量。单基座、单主域、各自scale搜索与有限题集限制其归因，raw更新仍需可信适配来源及独立retain回归。SAE准备、probe、适配、层/scale搜索和验证都付费；坐标映射或质量不可靠时，保留普通LoRA/完整适配与较窄受控更新，不让可解释的feature替更新正确性签字。<!-- source-family:SF-2026-ARXIV-2605-28649 -->

先用解释器选择原模型的更新支集，仍不同于把可干预的功能单元直接放进适配器。另一分支在低维瓶颈中先做ReLU、逐token保留top-k激活，再经B写回；A的行提出输入条件，B的列给出被注入方向，以任务loss而非重构loss训练。[TopKLoRA的受限扩展](https://arxiv.org/html/2610.32866v1#S3)由此把参数高效适配连接到功能归因，但输入相关的选择不能静态合并成一份固定ΔW，各层单元也会经基座计算相互影响，不因稀疏就获得独立语义或完整因果标签。

验证可把候选单元移除与只保留候选分开：在top-k之后置零、不让别的单元补位，再从原基座路径重新计算，分别测目标行为消失和保留程度。排名只提出候选，有限prefix扫描通过也不证明唯一最小电路或总体零泄漏；指定梯度路由的planted set只给定位参照，整个集合甚至可不充分而其中子集充分。已知tag触发、小模型及有限能力judge限制外推，单层与多层的非目标损害也不同。完整训练、发现、所有干预与独立新旧能力回归均付费；无已知配对、定位或保留证据时保留普通LoRA/完整适配与更窄干预，不由少latent或局部去后门批准生产安全。
<!-- source-family:SF-2026-ARXIV-2610-32866 -->

### Adaptation Support 与 Support 内变换应分开

普通 PEFT 往往同时决定“哪些方向能更新”和“这些方向如何变化”。[LOFT 的固定支集做法](https://arxiv.org/html/2605.11872v1)先用一小批校准数据估计下游梯度，选出一组正交输入方向，排成行正交的矩阵 `P`。训练时固定它，只学这些方向之内的正交变换 `T`。将输入拆开就能看清限制：

```text
x' = (I - PᵀP)x + Pᵀ T Px = x + Pᵀ(T - I)Px
W x' = W x + W Pᵀ(T - I)P x
```

若两张订单的差异完全落在 `P` 读不到的方向，怎么学 `T` 也不能让该支路区别它们。选得好则可把有限的 rank 用在任务需要的地方，且最后仍能合并为加性低秩增量。梯度估计、选基和受约束优化都要计费；若改成反复重选支集，还要处理坐标变化与优化器状态的耦合。起始梯度有利不保证后续仍合适，正交也不保证不遗忘。原版本只支持预算相近的受测任务。用任务损失和独立留出行为核对，信号弱、任务多变或选择不稳时，比较固定主方向、原坐标支集、普通 LoRA 和全量微调。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11872 -->

也可以只开放一小部分原权重训练，冻结其余坐标，不必加一对低秩因子。S²FT 的[受限设计](https://openreview.net/pdf/763f00c00a16031639982f402b7a01b159cb473e.pdf#page=4)先选耦合的头或 FFN 通道，再把生成该中间量的列与消费它的行配对重排。这里临时把输入写成行向量。以 `xW₁` 后接 `W₂` 为例，写成 `x(W₁P)(PᵀW₂)` 时置换相消；有门控时两条分支也要走同一排列，有其他消费者时不能只重排一侧。这样将分散的选中坐标排成连续的稠密子矩阵，保留计算这些梯度所需的部分激活，只写这些权重，而不是令未选位置参与更新后再掩码。完整前向及传播到上游的梯度不因此全部消失。

这以布局和索引约束换少量可训练状态，可以直接物化新权重，也可保存带原坐标的稀疏增量；切换适配器时须核对同一 base、排列及目标索引。受测 Llama 3/Mistral 主配置在共享头约束下只调下投影，不能推广为任意 MHA、并行切分或多租户 Serving 都能减时。参数、激活与实际 kernel 要分别计账；消费者不能同排列、选中支集覆盖不住目标或部署需要通用低秩接口时，保原布局与 LoRA，而不把训练子矩阵更小当兼容和质量保证。<!-- source-family:SF-2024-ARXIV-2412-06289 -->

固定支集不必承担全部适配，也不必用它取代低秩分支。对同一冻结基座，可令 `ΔW=BA+S`：低秩项学习跨坐标的耦合变化，稀疏项只在用训练样本梯度统计选出的固定支集上学习残差；制备完支集后两项共同训练。这不是按 token 改变支集，也不保证两项正交或唯一分解。[受限 Llama 2 7B 对照](https://arxiv.org/html/2401.04679v1#S5.T1)中，两种适配约同为 41M 可训参数，带稀疏支路的配置在一轮 GSM8K 上表现更好，但实测训练显存反而从 20.8 GB 增到 22.2 GB，且成绩仍低于全量微调。支集估计、稀疏索引和 kernel、共同训练与任务回归都要计费；同时比较新旧任务、实际峰值与总时间，而不是只配平参数数目。支集不稳、后端不擅长非结构化稀疏或净收益不合时，仍可保普通 LoRA 或已验的固定坐标适配。<!-- source-family:SF-2024-ARXIV-2401-04679 -->

当低秩更新进入 self-gated FFN，还可按当前非线性状态分配更新压力：用 |phi′(z)| 的 batch/token 统计、soft quantile 及 EMA 形成 gate 相关 B 行梯度 mask，并仅在 activation 有非退化 coarse regime 时调 FFN LoRA 梯度 scale。[有限门控适配](https://arxiv.org/html/2606.31717v1)在 ReLU/GELU 禁用该 scale，SwiGLU 阈值非通用；A 仍可变，B 行 mask 不保净 BA 硬支集，梯度 scale 也不等 Adam 有效 LR 或 forward 乘数。导数 proxy 不含全部 upstream/目标 residual，movement 反而更大，不授最优 rank 或稳定证明。两 Llama 骨干 r8 及有限任务中 HumanEval 仍低 FFT，增 rank 对话非单调；全部统计/训练、超参和原能力回归均计费，gate proxy 或净质量失配时保留普通 LoRA、固定 basis 与匹配预算搜索。<!-- source-family:SF-2026-ARXIV-2606-31717 -->

共享也可沿被选中的 FFN 行组织，而不为整个投影学习自由的两组低秩因子：冻结基座，用 harmful/benign activation 的线性 probe 提出 gate/up 的候选行，将其分组，再让同组行共享一个可训练线性增量；训练后把增量加回这些行，推理不再保留额外 adapter 分支。这改变的是更新支集与 tied parameterization，probe 权重只给关联性 proposal，不认证因果“安全神经元”。[受限安全适配对照](https://arxiv.org/html/2602.16835v1)对 activation 归一化及聚类上限的描述有冲突，因此不把其写成确定 recipe；对照数据/训练预算亦非全部匹配，部分通用能力退步，未测 white-box 攻击。行选择、分组、校准与训练成本仍须计入，固定增量可 fold 不意味着总训练免费或所有攻击被阻止；选定行遗漏、分组不稳或安全/效用回归时，保留普通 LoRA、全量适配与独立行为验收，而非凭小参数量发布安全保证。<!-- source-family:SF-2026-ARXIV-2602-16835 -->

位置选择还应区分“写入目标任务”与“保留从上下文学习的机制”。在 iid Gaussian 线性回归与单层 linear attention 的受限模型中，冻结预训练的 query-key 矩阵、只更新 value，可以保留用于消费 demonstrations 的路径，却牺牲 zero-shot 的不可约最优；zero-shot loss 也没有唯一决定全部 value 自由度。用最小更新或额外 few-shot loss 选择剩余自由度是不同分支，后者更好适配目标任务时仍可损伤其他任务。[原条件分析与 Qwen2.5-3B 的 illustrative 对照](https://arxiv.org/html/2602.23197v1)不能推出所有 softmax Transformer 的 value-only 定理；不同 target modules 的参数量和学习率/辅助权重搜索预算亦不完全相同，三次 inference 重复不等训练 seed 稳定性。训练、teacher rationale 和搜索费用都应结算，并共同检查 old-task、zero-shot 与不同 shot 数的回归；冻结 Q/K 限制适配或跨任务质量退步时，保留普通 LoRA/全模块更新及独立 ICL 验收，不因单个 zero-shot 最优 checkpoint 取得能力保留保证。<!-- source-family:SF-2026-ARXIV-2602-23197 -->

Update subspace 也可以从训练前静态选择，演进为由当前 activation 动态选择。以 attention Q/K feature magnitude
生成 transient row mask，可以让 optimizer 只更新当步被选中的 rows，而不改变 inference graph：

```text
current batch activations
→ per-head feature statistic
→ transient row selection
→ masked gradient update
→ discard mask after the step
```

这不是 LoRA：base parameters 仍可能被直接更新，也不意味着整模型 backward、activation 或 optimizer state
按 mask 比例下降。Runtime 必须决定未激活 rows 的 momentum/variance 如何演进、恢复训练是否重建相同 mask，
并监控 mask churn 与 saliency drift。LongAct 的作者实验只支持其 Qwen3-4B/8B、长上下文 RL 和 8×H800
合同下的 empirical utility；magnitude 并非稳定因果 attribution。Full update 在容量和简单性优先时仍成立，
固定 LoRA/row mask 在 artifact 小、可复现和可部署变体优先时更合适。

## 低秩以外的结构约束与参数共享

选定更新位置后，还要决定该位置允许怎样的变化。普通 BA 让左右方向共同学习；固定谱方向、绑定坐标、非线性增量与共享 basis 则改变可达函数族，不能只把它们当作不同的压缩率。以下先比较参数化与共享边界，再讨论它们如何影响初始化和优化。

卷积核的低秩约束还须声明展平方式，而不把四维张量直接当成普通线性层：将空间轴并入输入channel后作BA，限制的是该矩阵的rank，空间与通道变化仍混在同一增量内。另一条[受限卷积适配分支](https://arxiv.org/html/2607.06918v1#S4)保留这份增量，另从预训练kernel的空间协方差初始化一组可训练basis，只在输入/输出channel对应的对角切片上加入其线性组合；两支相加并不保证正交、唯一分解或语义解耦，局部空间basis取满kh×kw也不等空间低rank。把BA的一侧与空间组合系数初始化为零，才保起始函数不变，适配后仍须验旧任务。层宽rank分配、插入位置、SVD制备与全部训练/合并均付费；有限对照中更高rank或不同SVD初始化也有反退，参数/FLOPs不是端到端净速。张量接口、质量或预算失配时，保原flattened LoRA、较简单adapter或full update，不从空间先验或少参数批准无损迁移。<!-- source-family:SF-2026-ARXIV-2607-06918 -->

低秩增量还可以进入权重的归一化，而不直接作为加法输出：对每一列先令`v=W0+BA`，再写成`w=m v/(||v||+tau)`，其中幅值`m`和正offset `tau`一同学习。纯方向归一化会消掉沿自身方向的缩放变化，正offset使这一径向响应不再必然为零；它改变的是参数到有效权重的映射，不是自动得到更稳定的optimizer。[这一受限参数化](https://arxiv.org/html/2510.04331v1#S3)也用固定learned embeddings和小网络生成因子，同一block的Q/V与heads可共享embedding/首层，但不是按当前token生成adapter或所有深度共用一份网络。零增量并不自动保持原函数，初始`m`、列范数与`tau`必须相容；很大offset在固定幅值下还会压小权重，不能不加标尺条件就称回到普通LoRA。应共同保存列/模块布局、幅值与offset、因子生成和共享身份，再分别验目标质量、旧能力及数值窗口；局部Gaussian回归的可识别条件不认证一般LM的收敛或样本复杂度。生成网络、权重物化/归一化、全部训练与选参和独立回归均计费，固定产物可离线物化但不因此免费；共享失配、初始化或任务回归不足时，保留普通LoRA/已验权重分解与独立adapter，不由少参数、正offset或平均收益批准普遍稳定和净速。

<!-- source-family:SF-2025-ARXIV-2510-04331 -->

幅值还可只作用于frozen base的逐output row，与additive低秩增量分别学习，而不把`W0+BA`整体归一；每隔T步，用另一batch更新这份base缩放alpha。[alpha-LoRA的受限分支](https://arxiv.org/html/2510.21345v1#S4)新增的是基座贡献与任务增量的参数分责，另一batch不天然是独立heldout。Gaussian/ridge二分类的高维分析不授非线性LLM全局最优，RoBERTa六GLUE证据也不是大生成模型验证。额外alpha优化、batch、全部训练与旧能力回归均付费，少参数不等零时间；源目标对齐、幅值或预算不合时，保原LoRA、固定base缩放与独立任务验收，不由局部alpha扰动或理论极值签普遍最优。

<!-- source-family:SF-2025-ARXIV-2510-21345 -->

可训练坐标还可由固定随机分组共享，而不要求更新是低rank矩阵：用固定permutation将输入激活维度分到少量组，每组共用scale/shift，起点取scale1、shift0，按指定变换调制投影输入，再交给冻结权重。[受限随机共享分支](https://arxiv.org/html/2512.04296v1#S3)以分组约束换少量参数；原式是(x−β)/γ，不能换成乘加后仍冒同一实现，γ近零的数值风险也不由恒等初始化永久排除。Shift-only只给受限bias式作用，不表示任意weight perturbation。<!-- source-family:SF-2025-ARXIV-2512-04296 -->

Base、分组/permutation、K、有效变换及随机变体的共享σ/正则归约须共同保存；逐元素累加正则会重复共享σ，不能只按组数解释权重。少trainable参数不省全部冻结层前反向或物化，有限GLUE/生成与仿真高斯noise结果亦有弱于LoRA/其它adapter的切片。全部分组、训练/选参、激活变换和原新任务/数值回归均付费，模拟noise增强不认证真实芯片鲁棒。共享、分母或质量失配时，保普通LoRA/row缩放、较宽独立参数或full update，不由随机分组、小参数量或单任务抗噪批准普遍更优和部署免费。

### 固定方向、Tensorization 与结构求值

参数少还可以来自固定更新方向，而不一定来自低秩增量：先把原权重分解为$W=U\operatorname{diag}(s)V^\top$，冻结两侧basis，只训练完整谱幅$s$，则变化限于这些配对方向，不能像自由$BA$那样另选输入输出子空间；这也不同于截断整个模型的rank。[一个受限双encoder适配分支](https://arxiv.org/html/2509.03740v1)在两路attention/MLP采用这种参数化，不证明保持了原模型函数或语义。即使basis不动，谱幅变零、变号与QK/非线性消费仍会改变表示；应独立验旧任务、目标任务和合并后读出，不由几何方向固定签零遗忘。分解、basis存储、重构、完整前反向和搜索均计费，少trainable参数不等整训练或推理免费，有限few-shot平均优势也不消除分项反退。固定方向容量不足、旧能力或净费用不合格时，保留普通LoRA、较宽可训子空间或full update，并分别记录base/basis及更新产物身份。
<!-- source-family:SF-2025-ARXIV-2509-03740 -->

低秩增量与永久低秩模型还应分开：LoRA保留完整W₀，只限制ΔW；若直接以`U diag(s) Vᵀ`替代W，rank上限就约束模型本身的容量。通过QR让因子回到Stiefel约束后继续优化，得到的是该参数化的精确梯度，不是dense W的完整梯度，也未免反向计算。[有限compact-training证据](https://arxiv.org/html/2604.00733v1)中的“70B-class”只是无softmax/mask的简化attention shape单step，不能当作完整70B语言模型已训成；实际1.7B只替MLP，PPL明显退步且学习率与dense不同，不能将损失全归因某一设置或证明容量足够。QR还占较大step费用，低参数/optimizer存储不等整训练便宜。可学习质量、rank或执行预算不合格时，保留完整基座加LoRA、更高rank或full fine-tuning，分别验shape feasibility、完整模型quality和所有状态/重traction成本，不由能运行一个矩阵批准训练成功。<!-- source-family:SF-2026-ARXIV-2604-00733 -->

低秩因子本身仍可能占较多可训练状态，因而还可以压缩因子的参数化，而不是取消 `BA`。一个受限分支把 `d_in=d_1*d_2`，用两个带 bond dimension `χ` 的可训练 core 收缩并恢复 `A_MPS`，仍令 `Delta W=(alpha/r) B A_MPS`；`B` 保持普通矩阵。Tensorization 顺序、core shape、bond 与重建规则共同定义 adapter 身份，不能只保存 rank。[必要结构与对照](https://arxiv.org/html/2601.06788v1#S9)的 `d_in=d_out=4096、r=256、χ=32、d_1=d_2=64` 配置把总参数由2,097,152减至1,574,912，只说明 trainable state/存储账，不说明 forward、activation 或时间免费；core 收缩、重建、梯度和独立调参仍付费。对训练完成的更新做 post-hoc MPS/entropy profiling 是另一条诊断路径，不是训练已使用MPS参数化，也不证明量子能力或 entropy 导致性能。Llama3.2-1B、Tulu3子集5000/5%test、WQ/WV的 token-CE 对照中，Fig19最佳 test loss未明显低于LoRA，最优步长区域变化需按参数化重验，不能升级为质量、速度或全网节省保证。压缩损失、计算代价或新任务回归时，保留普通 `A/B`、较宽参数化与匹配预算搜索；低秩存储假设不替能力验收。<!-- source-family:SF-2026-ARXIV-2601-06788 -->

减少adapter参数也不必继续把更新写成低秩`BA`：可用交错的diagonal与circulant因子表示增量，让elementwise乘法和FFT直接作用于activation，训练时不先展开完整ΔW；合并回基座则另行构造dense更新。这里改变的是更新参数化与求值路径，不是取消原模型forward或保证固定少量因子能表达任意dense矩阵。[CDVFT的受限对照](https://arxiv.org/html/2505.00580v1)支持这条分支，但分块、padding/裁切、因子数和FFT约定仍须绑定，不能拼接原文不齐的m标记作为统一recipe；容量更大也不保证每项质量更高。参数、分支FLOPs与完整训练费用分别验收，部分任务/配置弱于LoRA或其他adapter，不由对某个基线的优势宣布普遍更省。Base/head、FFT workspace、反向、搜索及dense合并均付费；结构支持、数值或净预算不合格时，保留普通LoRA、较宽参数化与逐任务回归，不从理论求值复杂度签发端到端速度或无损质量。<!-- source-family:SF-2025-ARXIV-2505-00580 -->

低维更新不一定还要经过低秩乘积：可按固定seed把选定权重坐标分成互不重叠的组，每组用同一个可训练坐标、按组大小平方根归一化，直接写成`Δw=Pθ`。此时`PᵀP=I`，梯度按`Pᵀ`汇聚；[全局partition的受限证据](https://arxiv.org/html/2605.14841v1)只保证固定更新子空间内的Euclidean等距，不保证覆盖任意全量更新、loss更平或质量无损。它与`BA`是替代参数化，不改变训练objective；base/head、seed及PRNG/参数次序仍属恢复身份，索引、重构、dense执行和调参也不消失。部分任务仍退步，不规则访问还可比低秩对照更慢；等距或紧凑adapter不签发总显存、墙钟或能力保证，任务与总费不合时保留普通LoRA、更宽空间或全量微调。<!-- source-family:SF-2026-ARXIV-2605-14841 -->

也可以保留少量低秩因子，却对它们生成的权重增量逐元素作非线性变换，令ΔW=f(BA)；这改变的是可达权重族，不是在线对每个输入计算f(BAx)，较高矩阵rank也不等任意dense更新都可由这些坐标表示。固定因子与函数后，增量仍可物化并加回基座，但训练中的dense乘积、非线性求值与梯度工作状态不能按可训练参数量免单。一个[既有方法的受限扩展对照](https://arxiv.org/html/2509.21870v1)进一步比较不同函数和任务：专门周期形式并非每项质量最好，稳定性读数也未一致改善，因此须分验实际任务、读数定义与数值/训练稳定窗口，不能从小幅值或“结构化”名称推全域梯度有界。原公式作用对象、因子/缩放、函数及幅频配置应随产物保存；全部重构、搜索、适配、合并和独立质量/稳定性回归都计费。更新支持、数值或净预算不合时，保留普通LoRA、较宽参数化或full update，不以零增参、可合并或较高rank签发免费训练和通用能力保证。

<!-- source-family:SF-2025-ARXIV-2509-21870 -->

非线性增量还可由两个独立的低秩乘积共同产生，而不只对同一个`BA`变换：一组经ReLU提供非负幅值，另一组经sign提供逐元素符号，再将两者相乘形成固定的`Delta W`。[DualLoRA的受限分支](https://arxiv.org/html/2512.03402v1#S3.SS3)把幅值与符号的参数责任拆开，不等于恢复任意dense更新，也不证明两组学到了独立语义。Sign几乎处处零的导数需要另声明STE等训练近似，ReLU的零区与初始化也会影响是否有可学习信号；不能照抄未闭梯度式作为已验实现。固定后的增量可以物化合入基座，但两组因子、dense中间量、近似梯度、初始化与选参仍付费，减半rank只匹配参数数目，不自动匹配计算和激活内存。原语言/理解任务有局部反退、部分任务还从已适配checkpoint起步；质量、数值或总费不合时，保普通LoRA、已校准的权重分解或full update，不由幅值—方向命名批准普遍优越或免费训练。<!-- source-family:SF-2025-ARXIV-2512-03402 -->

低成本适配也可以改变非线性函数，而不是继续压缩线性权重更新：把若干channel的activation写成共享的有理函数，只训练其分子/分母系数，冻结原权重；它与LoRA是适配面的替代或互补，不是可直接并入基座矩阵的同一种`Delta W`。[受限系数适配对照](https://arxiv.org/html/2509.13240v1#S3)中，零新增系数只保持有理近似初值，不保证全域等于原GELU/SiLU；系数因子产出一个向量，也不证明更大的内部因子宽度就是更高矩阵rank。近似误差、分母数值、channel分组与新算子成本都进入artifact身份及独立回归；少可训参数仍可伴更多FLOPs与更长延迟。原activation已够用、数值条件不明或质量/总费退步时，保留原函数、普通LoRA或完整微调，不由局部均分签发全输入稳定或普遍更快。
<!-- source-family:SF-2025-ARXIV-2509-13240 -->

因子绑定还可以直接消去两份独立尺度，而不只调整它们的学习率：方阵层以一个低秩矩阵构造随训练步数放大的 `AA^T` 增量，矩形层则需要明确的截行与转置绑定规则。这减少可训练状态，却把单层可达更新限制在更窄的集合；方阵的对称半正定约束不能因为多层 attention 乘积可非对称，就被解释为任意 LoRA 更新均可表达。[单矩阵适配的受限研究](https://arxiv.org/html/2507.05566v1#S4)提供这条替代分支，其稳定性分析依赖 toy/infinite-width 与学习率尺度条件，非任意 Adam 训练的保证。非零 A 还须让初始增量系数为零，才能精确继承基座。有限语言任务与图像适配结果要按 rank 和实际参数预算分别看：半参数设置也有图像相似度退步，同参数加 rank 的收益不能冒称同时减半状态。绑定规则、scale/ramp-up、优化与质量回归仍付费；表达不足、质量或总预算失配时，保留独立双因子及匹配步长搜索，不由少一份矩阵批准无损适配、免调参或部署加速。

结构性参数绑定还会改变梯度如何汇聚，而不只是减少参数数：若一个block以circulant向量定义多个矩阵位置，共享坐标的链式梯度是这些位置贡献之和，不是每个dense位置各自更新。贡献同向时可放大，异号时也可抵消，因此不能只由block宽度p推出梯度必然p倍、更不能据此承诺把learning rate除以p就稳定收敛。[BCA的受限对照](https://arxiv.org/html/2505.00582v1)只支持相应配置的缩步长heuristic，原一般证明不足，不写成任意optimizer的迁移规则。Block划分、绑定/FFT约定、初始化、有效scale、optimizer与搜索预算须共同保存；训练可在结构向量上求值，合并仍另付dense构造费用。更强绑定节省状态却限制容量，部分GLUE/GSM8K配置仍退步或比LoRA付更多分支计算；base/head、workspace、调参和独立回归不可删除。梯度、质量或总费失配时，保留较弱绑定、普通LoRA/独立更新与匹配预算搜索，不由少参数或单条loss曲线批准全模型稳定与速度。<!-- source-family:SF-2025-ARXIV-2505-00582 -->

可训练坐标少，也不必使最终更新矩阵保持低rank：先将同一权重更新fold成多轴tensor，以固定共享的随机core和factor为scaffold，只训练各轴上的小对角向量，再unfold回原矩阵。[TeRA的受限分支](https://arxiv.org/html/2509.03234v1)把矩阵rank与可达更新族的自由度分开；较高rank不等任意dense更新都能由这些坐标表达，rank上界也不保证每个初始化或任务达到满秩。本次不采用未闭合的最优近似界或完整mode-product配方。Fold轴顺序、core/factor与seed、对角初始化、scaling和基座版本须共同保存，不能只交付小向量；只令一轴为零以继承基座，与所有轴同时为零是不同梯度条件。冻结大scaffold、临时重建/合并、完整前向反传与超参搜索仍付费，更多tensor轴或更高rank也可能损质量。更新支持、质量或总预算失配时，保留普通LoRA、较弱参数绑定或fullupdate与匹配搜索，不由少trainable参数和高rank读数签发表达充分、免费推理或通用最优。
<!-- source-family:SF-2025-ARXIV-2509-03234 -->

### 共享哪些方向，哪些系数保持独立

跨task与morphology共享参数时，还可把整份权重而非仅残差增量拆成一池可学习factor units：共享genes与任务/形态tailors分责，由两个条件encoder提出TopK gates，再重构本配置的weights。[DivMorph的有限分支](https://arxiv.org/html/2512.09796v1#S4)从随机矩阵SVD初始化，不是发现预训知识；正交方因子/共享scale也不保证完整映射良条件或语义独立。应保存条件/形态身份、所有factor/gates、非选项置零与实体化版本，固定配置可缓存，变化配置仍付编码与重建；若重构为dense权重，参数少并不使原dense乘免费。模拟新形态/新task的曲线部分还有RL适配，不能统一称zero-shot，适配共享参数也不冻结其新旧行为。全部teacher/多task预训、SVD/因子训练、gating/materialize和适配/独立旧新回归计费；支持、串扰或净预算不合时，保独立任务模型、静态adapter/原共享policy，不由gate聚类或参数倍率批准真实语义解耦、无遗忘、端到端净速和物理安全。<!-- source-family:SF-2025-ARXIV-2512-09796 -->

不同模态的encoder宽度不同时，共享也不必要求两份增量逐元素同形：可让各自的低秩因子先在共同的rank坐标形成Gram矩阵，再由另一模态的因子投回本侧权重空间，同时保留本侧专属增量。[MoRA的受限分支](https://arxiv.org/html/2511.06225v1#S3)由此耦合两路参数与梯度，而不是在部署时用另一幅缺失图像恢复当前样本信息。可训因子的二阶矩不是观测语义的真实cross-covariance，较小参数方向漂移也不保证表示对齐、旧函数或所有缺模态质量保持；分别归一再相加还须核基座是否重复计入，冻结常数对梯度无影响不使它在前向代数中消失。缺图占位、空文本和两者在不同样本中分别缺失，是不同于同一请求所有输入都无的支持条件。应共同保存两encoder/宽度、因子/Gram方向、缩放与归一规则、占位和训练缺失人口，再分验完整、各单缺模态与旧任务；固定产物可离线合入，不代表训练的Gram/物化、完整encoder前后向或全部费用免费。对齐、数值或支持失配时，保独立adapter、可信融合和原双encoder，不由shared/specific命名、可merge或有限排名批准真实语义解耦、任意缺模态恢复和净加速。

<!-- source-family:SF-2025-ARXIV-2511-06225 -->

同一LVLM内的模态也可以共用一池低秩支路，只让modality identity决定组合系数，而不按每token内容路由或给两encoder做Gram互投：把总rank分给若干expert，再由modality embedding的gate对这些独立增量软加权。[SDA的受限接口](https://arxiv.org/html/2512.06883v1#S2)保留共享更新，因而不认证梯度已独立；某层首expert的正cosine也不能代表所有层/任务。固定模型与modality条件时，代数上可先合成各模态自己的增量，这是参数式的推论，不是论文已测merge加速；不能丢掉模态身份只导出一份通用权重。其结构teacher来自当前embedding，反向列分布/stop-gradient未闭的CMSA式不在此当完整loss recipe或真实语义保证；全适配收益也不能独归该gate。冻结后离线预计算特征只移走serving中的LVLM调用，全部expert/结构代理训练、全池特征刷新/存储与消费者回归仍付费，部分tail读数仍弱于CLIP。模态支持、共享串扰或净质量费用不合时，保普通LoRA/独立模态adapter、已验特征与原consumer，不由同总rank、离线缓存或disentangled名称批准真解耦、通用遗忘保护和免费部署。<!-- source-family:SF-2025-ARXIV-2512-06883 -->

多个 target modules 的容量还可以分成“共享更新方向”和“模块自己的组合系数”。普通 LoRA 为每个投影学习独立的左右因子，模块数增加时 trainable state 近似随模块数线性增长；若这些投影确实需要部分共同方向，一个替代分支让 m 个同形模块共享 p 对 d×r、r×d 的基，模块 j 只学习各自 r×r 的系数 Q_h^j，更新为 ΔW_j=Σ_h D_h Q_h^j U_h。忽略共同的其他参数，独立因子约需 2drm 个参数，共享分支约需 p(2dr+mr²)；只有 r 相对 d 足够小、共享基数量受控时才有节省，表达 rank 上界也受 pr 约束，不能把共享解释为免费保留所有独立模块容量。

先固定四个同形投影，取 `d=128, r=4`。独立训练要存 `2×128×4×4=4096` 个数。共享一对基时，两侧共 1024 个数，四份系数再加 64 个；共享两对要 2176 个，共享四对却要 4352 个，已经比独立方案贵。能省的是重复的基，不是每个模块都要保留的系数。再看表达能力：只共享一对时，每个模块都从同一个输入子空间取信号，写到同一个输出子空间。即使模块各自只需要秩一的更新，它们需要的方向若不在这两个空间里，只调系数也补不回来。

这一选择仍改变 parameterization，而不改变 objective 或引入按输入选择专家的 router；训练完成后的固定线性增量可以 merge。共享全部因子与保留模块系数是不同约束，前者过强时会损害适配；用权重的 Frobenius 项代理不同基输出的 decorrelation，也不等于在真实输入分布上已正交，且正则计算有额外成本。受限 ViT/VTAB 对照支持这种共享与容量的取舍，但部分 baseline 来自不同配置或原报告，正则项计算下降不等端到端加速。模块需求异质、基共享不稳或原独立 LoRA 已满足发布预算时，保留独立因子与逐任务回归，不从较少 trainable parameters 推出统一质量或训练速度保证。<!-- source-family:SF-2026-ARXIV-2512-24603 -->

多任务共享也可以发生在基座的训练更新，而不只发生在adapter的basis：让同一encoder同时接收两个任务族的loss，各任务的低秩分支只接收本任务loss，再共同交付这份新基座与对应分支。这不是普通LoRA冻结原基座的同一种省训练状态方案；任务分支还可以在下游作为可继续适配的初始化，或保持固定只训练读出，两种消费者必须分别验收。[一项受限encoder研究](https://arxiv.org/html/2510.07566v1#S6)中，给更多层加入任务分支虽降低预适配loss，却未使NER下游持续变好，因而不能用预适配loss认证交付资格；部分分类切片仍退步。应共同保存基座版本、任务到loss的更新归属、分支位置与下游冻结/继续训练规则，不能将这些adapter任意挂回旧基座。教师伪标签、共享基座的完整反向与状态、两任务预适配和选层/选参及独立回归均计费；任务冲突、消费者质量或总预算不合时，保留独立任务模型、冻结基座的普通LoRA或更窄任务组合，不由单基座与少量分支批准全任务无损、免费训练或移动端净加速。

<!-- source-family:SF-2025-ARXIV-2510-07566 -->

在比较路由器之前，还应先确认专家之间究竟共享什么。多个低秩分支的输入因子看起来相似，可能只是沿用了相同初始化，而不是学到了同一份知识；应分别比较同任务不同seed、不同任务相同seed，以及实际更新和逐任务行为，再决定是否绑定参数。共同训练时，共享输入因子可复用输入投影，却限制各专家选择输入方向；反过来共享输出因子、保留各自输入投影，是另一种受约束的参数化，并不是把任意现有adapter无损变成共同矩阵。[受限多任务对照](https://arxiv.org/html/2509.25414v1#S3)支持认真比较这两条分支，不证明某一因子普遍拥有“知识”或所有任务都更好；因子的子空间相似也不认证完整增量相等。独立初始化控制、相同参数预算、router与多投影执行、全部训练及新旧任务回归都应计费；输入相关混合不能直接静态merge，任务支持或净收益不足时保留独立因子、明确任务选择与普通LoRA，再分别评估共享前提下的路由优化。
<!-- source-family:SF-2025-ARXIV-2509-25414 -->

此处的等参数基线至少应包含一个通过调 rank 匹配实际可训练参数量的普通单 adapter；等名义 rank 不会抵消额外的 heads 或 router 参数。[受限多任务比较](https://arxiv.org/html/2508.05078v1#S4)中，Flanv2→BBH 的 Qwen2.5-7B 单 adapter 在匹配训练参数后与一种多头路由变体持平，另一种较小预算分支仍略好。先固定训练数据、目标投影和尽可能相同的训练配置，再分别比较逐任务、总算力和运行时驻留与派发。不同训练 dropout 或表间设置不能给对齐损失独立归因，也不能由一个总分判断单 adapter 永远足够。<!-- source-family:SF-2025-ARXIV-2508-05078 -->



已有领域adapter也可先各自独立训练，再把输入因子纵向、输出因子横向拼接，在两者间插入小bridge，由下游监督决定怎样消费这些方向，而不先合成一份固定平均权重。[受限领域适配分支](https://arxiv.org/html/2507.02302v1#S4)冻结拼接A、更新B和P；P初始对角不证明训练后永远对角或是非负概率gate，固定输入空间也不使改变后的完整函数保持旧任务。因子方向不是纯domain知识，初始化相似与rank-one分解不认证语义专化。应绑定base、全部domain模块、拼接/缩放与可训集合，并独立核新旧任务；顺序可交换的独立预训不等下游无遗忘或无需保存旧模块。全部domain预训、模块存储/组合、下游搜索和质量回归付费；容量随domain增长、支持或净费用不合时，保显式单adapter、可信固定组合或普通下游适配，不由少trainable参数与较好均分批准免费知识融合和任意checkpoint兼容。<!-- source-family:SF-2025-ARXIV-2507-02302 -->

共享因子的成本还须分开训练参数化与最终有效算子：若同组各层共享多份A、每层保留自己的B，而各A只线性求和，则令A_eff=ΣA_i便有ΔW_l=B_lA_eff，单层rank仍不超过r；更多A可以改变优化状态与跨层耦合，却没有仅凭相加扩大固定rank函数族。[MASA的受限分支](https://arxiv.org/html/2510.06005v1)因此提供共享人口/质量取舍及容量解释的反侧，不是“更多专家突破信息上限”的保证。确定性连续投影也不能直接套用带噪channel的有限logdet互信息式，同输入各A的协方差含交叉项；特征分群/CKA不证明独立知识或因果专化。应保A/B共享组、初始化、scaling与optimizer身份，另做相同有效更新/预算的质量回归；离线可折叠是代数性质，不等部署已测零费。全部因子/state、训练和配置搜索、合并与独立新旧任务验收均费；共享支持、质量或容量解释失配时，保普通共享A、独立LoRA及匹配预算对照，不以训练参数量或局部均分批准更高有效rank与净加速。

<!-- source-family:SF-2025-ARXIV-2510-06005 -->

多任务共享低秩因子时，还可让task身份选择一个冻结的正交瓶颈坐标，再由共同A/B消费它，而不是为每个任务另占一块互斥子空间。[受限重参数化分支](https://arxiv.org/html/2606.27880v1#S3)中的满秩r×r旋转仍覆盖同一个r维空间，不能称任务支持彼此正交；在固定A/B与独立随机Haar旋转下的零期望内积，也不能直接搬给已经依这些旋转训练的A/B。Gradient norm降低只是诊断，不证明任务冲突已消除或普遍1/r界。坐标样本、层/task身份、共享因子与训练人口应共同保存，部分画质指标仍弱于专用分支；推理按Fisher代理选负condition又是另一份guidance选择，不取得语义耦合真值或零额外调用资格。全部旋转/统计、共享训练、各task与交叉回归均付费；共享干扰、质量或部署条件不合时，保独立adapter、显式保护子空间和原guidance，不由‘orthogonal’标签签发无冲突或净加速。<!-- source-family:SF-2026-ARXIV-2606-27880 -->

## 初始化、缩放与因子优化的几何

前面的零增量只保证训练起点继承基座。非零初始化要有对应残余补偿；训练开始后，因子尺度、学习率与 optimizer 又共同决定真实更新。下面把起点、轨迹与最终行为分开，避免用其中一项代替另外两项。

零增量继承还可把非零输入因子 A 初始化为行正交，再将奇异方向与奇异值尺度分开比较，而不把随机 A 当唯一零增量起点。[受限 RLVR 对照](https://arxiv.org/html/2606.31813v1)保持 B 为零；初始化处的局部几何界不证明全参数微调差距最小、唯一最优初始化或训练全程 KL 稳定。其 DAPO、R1 蒸馏 1.5B、rank16/500 步与小 AIME 重复采样只支持该人口的稳定观察，不认证大测试泛化。正交化/SVD、完整 rollout 及同预算初始化搜索均付费；新旧任务、数值或净收益失配时，保留普通随机 A/零 B 与独立回归。<!-- source-family:SF-2026-ARXIV-2606-31813 -->

也可以用校准 activation 的二阶矩差额提出非零低秩初始化，把目标方向放入 `B₀A₀`；但若要求初始整体仍等于原 `W₀`，就必须同时冻结扣除这项的残余基座。以实际缩放 `s` 记，保存 `W_res=W₀−sB₀A₀` 后运行 `W_res+sBA`，才在初始点恢复 `W₀`；训练后的真实增量则是 `s(BA−B₀A₀)`，不是单独的 `sBA`。校准人口、因子初始化、残余权重和缩放共同定义新 artifact，不能只替换两个 adapter 文件。<!-- source-family:SF-2026-ARXIV-2604-17396 -->

对最终 `B` 加正交 soft penalty，只约束这个分支的某种坐标读数，不保证整个净更新在保留输入上为零；`B→cB、A→A/c` 保持 `BA` 却可改变单因子 penalty，也须单独检查。[必要初始化与遗忘对照](https://arxiv.org/html/2604.17396v1)只支持有限 forget/retain 取舍，其谱最优推导限定于相应投影类，不能扩成任意低秩更新的全局最优或真实删除证明。二阶矩估计、分解、forget/retain forward 与超参搜索都计费；缩放未闭、校准不足或保留能力退化时，保留原 checkpoint、普通零增量初始化和独立遗忘/能力评价，不以 aggregate utility 或 MCQ 跌分批准知识已不可提取。<!-- source-family:SF-2026-ARXIV-2604-17396 -->

选哪一端谱方向，也可以按目标矩阵的角色提出不同先验，而不要求所有adapter共用同一种初始化：一条[受限非对称分支](https://arxiv.org/html/2510.08034v1)以Q的主奇异方向和V的小奇异方向分别初始化可训低秩因子，同时保留相应冻结残余资产。这只改变起点，不把训练后的更新硬限制在原奇异子空间，更不让主谱、小谱分别取得任务语义、通用知识或安全的真值身份。应在相同placement、rank、缩放与调参预算下分别验选谱和目标矩阵，再按新任务、原能力及具体consumer回归；更像full-update的子空间、较小更新范数或单一输出分布proxy都不能代行为保留，换模块同时换initializer的消融也不能唯一归因矩阵角色。完整SVD、残余驻留、全部前反向和搜索回归均付费，局部任务仍有退步；角色假说、初始继承或净质量不合时，保留普通零增量LoRA、统一选谱与独立初始化搜索，不由较快epoch收敛批准普遍遗忘控制或端到端净速。

<!-- source-family:SF-2025-ARXIV-2510-08034 -->

若非零初始化同时带输入相关 expert routing，扣除一份平均增量就不再保证每个样本都继承原函数。一条受限分支用主奇异方向初始化 always-on shared expert、其余不重叠方向初始化 routed experts，再从基座扣除 shared 与专家平均贡献；只有初始化 routing 对称等条件下才保持平均 weight，输入相关的 weight 与输入相乘后也不能直接推出输出期待相等。[VLA-GSE 的有限适配对照](https://arxiv.org/html/2605.06175v1)还按奇异值规模调整专家 scale，但相同 routing 二阶矩不足以将 routing 与 gradient 的乘积期待拆开，不能据此移植精确等梯度定理。参数预算包含全训 action head，LoRA式保留与机器人控制收益须分别验收；expert路由比同骨干 FFT 更慢，SVD、scale搜索、训练与部署均付费。初始/旧能力或净质量不成立时，保留普通零增量 LoRA、静态专家或经独立回归的 FFT，不把少 trainable 参数与期待补偿当无损控制保证。 <!-- source-family:SF-2026-ARXIV-2605-06175 -->

初始化的低秩方向也可以按真实输入激活衡量，而不只截断权重本身：对校准矩阵X，求低rank W′使`||(W−W′)X||F`较小。先对`Xᵀ=QR`求R，再取`WRᵀ`的前r个左奇异向量U，令`W′=UUᵀW`，便避免显式形成/求逆可能病态的Gram矩阵；校准样本过大可分块TSQR。若把非零低秩项用于adapter初始化，还须从冻结基座扣除同一缩放后的项，或采用保持零增量的参数化，以免起点就改变原函数；这里的W′不是可直接替换基座的通用ΔW。加上`μ||W−W′||F²`时，可用增广输入`[X, sqrt(μ)I]`复用同一路径。[COALA的受限求解与初始化实验](https://arxiv.org/html/2507.07580v1#S4)支持这份数值选择，但欠定时解未必唯一，正则趋零的结论依赖rank/谱gap，最小激活误差也不保证最终任务无损。校准/QR/SVD、正则选择与完整适配回归都付费，分解时间不是Serving加速；激活代表性、数值或任务质量不足时保普通LoRA/PiSSA、较宽rank与原权重，不把数值稳定提升为通用压缩收益。
<!-- source-family:SF-2025-ARXIV-2507-07580 -->

校准输入还决定低秩分解要优先保护哪类行为。[CorDA](https://arxiv.org/html/2406.05223v1#S3.SS2)用指定输入的二阶矩 $C=XX^\top$ 分解 $WC$，再用 $C^{-1}$ 将各分量映回权重坐标，病态时对 $C$ 加对角正则。以需要保留的问答人口校准时，较大奇异分量固定在基座，只让尾部初始化适配器；以目标指令和回答校准时，改用头部初始化适配器。两种模式都从冻结权重扣除初始化的同一 $BA$，因此训练前的有效权重仍为 $W$。这一分工只指定更新的起点，不能保证训练后仍保持原行为。比较时绑定校准人口、统计与求解成本、秩和训练预算，并分别检验原任务保留与新任务收益。 <!-- source-family:SF-2024-ARXIV-2406-05223 -->

局部适配还可以先固定一份hidden目标，再闭式拟合层更新，而不迭代训练低秩因子：带instruction读取逐token激活作目标，再在teacher-forced同答案、无instruction条件下取得输入，为指定层求最小范数参数差。[QF的受限分支](https://arxiv.org/pdf/2507.04300v1)把instruction的行为条件压到一次局部映射，但这不是从零学习，也不让自产答案成为事实真值。Gram可逆和输入范数决定数值支持，小范数可放大更新；最小参数改动仅约束拟合问题，不约束所有未见输入或后续free-generation路径。应保存输入/目标配对、层/参数版本、解的rank与范数，并独立验新事实、paraphrase和旧任务。两个新fact的小例未给完整retention/等预算编辑对照，全部激活采集、teacher forcing、求解与新旧回归均付费。支持、数值或保留质量不合时，保普通LoRA/SFT、已验编辑器或原权重，不由闭式与无optimizer批准无训练成本、无遗忘和通用知识更新。
<!-- source-family:SF-2025-ARXIV-2507-04300 -->

### 学习率、Alpha 与初始化必须联合比较

把短单里的 `A` 初值翻倍，`B` 仍为零，起始输出不变。现在 `Ax=2`，所以相同上游梯度、相同 SGD 步长下，更新一次得到的 `B` 也翻倍。写回量从 `(0.25,−0.25,0)ᵀ` 变成 `(1,−1,0)ᵀ`，放大了四倍。原因是 `A` 在算梯度和写回时各出现一次；在这个零起点的单步例子中，`s=alpha/r` 也出现两次。换成自适应优化器或已非零的 `B`，不能照搬这个倍数。

比较不同低秩参数化时，相同 learning rate 并不自动构成公平对照：初始化与因子尺度可以改变合适的步长和稳定窗口，同一数值可能让一种方法接近峰值，却让另一种方法处于尚未有效更新或已经不稳定的区域。应在匹配的搜索预算下，为各方法分别选择 learning rate，同时报告最佳质量与可用窗口，而不是只凭某个固定步长的排名归因于结构；搜索本身的训练与评价成本也要计入。Rank、batch、target modules、scaling、schedule、adapter/base 精度与数据切片仍须绑定，不能把“统一设置”默认为各方法已经充分调优。受限的≤7B数学/代码对照在充分搜索后出现相近峰值，却仍保留部分方法的高步长稳定性和低rank收益；初始化Hessian只支持局部解释，不证明全部训练轨迹或遗忘差异都由它决定。原LoRA、不同初始化和更复杂的变体因此仍可按质量、稳定性与搜索成本共存，换任务或配置后需重新验收，不能由局部峰值接近宣布其他设计没有价值。<!-- source-family:SF-2026-ARXIV-2602-04998 -->

零增量初始化与后续更新稳定性是两件事。令B₀=0可以使初始sB₀A₀为零，但B开始学习后仍会乘上随机A₀；在非对称学习率下，这部分初始化投影可能随更新放大。一个[受限signal/noise分析](https://arxiv.org/html/2610.32142v1#S3)因而在保留零B的同时，进一步缩小随机A的方差；它改变的是后续信号与初始化噪声的相对尺度，不是改变初始模型输出，也不等于只调一个总learning rate。宽度n下从Θ(1/n)到Θ(1/n²)的方差选择，只在相应对齐、rank与时间条件下多压低一阶noise平方规模，不能外推为总更新缩小同一倍数或任意训练自动稳定。

验证时要连同rank、有效multiplier s、两个factor的学习率和训练horizon一起比较，既看输出增量也看内部低秩activation；随机交叉项、minibatch对齐与长期累计可能改变预测。有限Llama8B对照支持较小初始化扩大部分非对称LR的可用窗口，但仍有大步长失稳、rank相关最优与未联合搜索的边界，零B理论也不直接覆盖非零B初始化。所有初始化/学习率搜索、适配和旧能力回归仍付费；局部近似、稳定窗口或质量不合时，保留普通零增量LoRA与匹配预算搜索，而不把宽度渐近式作为全模型固定ratio或免调参处方。
<!-- source-family:SF-2026-ARXIV-2610-32142 -->

搜索还可以由参数化条件约束，而不是对所有 rank 复用一个步长。写增量为 `αBA` 时，`α` 是有效 multiplier；普通 PEFT 的 `lora_alpha/r` 才对应它，不能把两者同名混用。受限单层、固定有限步数、forward/backward 信号有界及无 momentum 的 SignSGD 代理下，随机初始化 A、令 B 为零时，固定 `α=1` 的稳定更新尺度给出 `η∝n^(-1/2)r^(-1/2)`；改用 `α=1/r` 后 rank 依赖消失。随机初始化 B、令 A 为零且 `α=1` 时，则为 `η∝n^(-1)`。这里 `n` 是宽度；初始化分布和 scale 一起改变训练分支，不是单独将 rank 调大后的无条件规律。[原始证据](https://arxiv.org/html/2602.06204v1)的 Gaussian/独立性简化也不涵盖任意已训练 factor 或完整 AdamW 轨迹。

后一种配置与全量微调的步长**同阶**，只满足迁移所需的必要条件，不保证有限模型的最优常数相等或直接免调参。作者 AdamW、单 seed42 与 log2 粗网格的受测趋势可帮助提出候选搜索区间；RoBERTa 全量微调偏好稍小步长，额外分类 head 即使固定步长仍可能耦合，有限 rank 和任务变化也会偏离渐近预测。实际配置应保存零 factor、初始化方差、有效 scale 与框架实现身份，再用匹配预算的独立 sweep 验收；趋势失配时回到原搜索，而不凭同阶关系迁移一个未经验证的数值或承诺训练降本。<!-- source-family:SF-2026-ARXIV-2602-06204 -->

缩放与步长还要分清各自作用在哪里。令有效增量为 `ΔW=sBA`，普通 LoRA 中 `s=alpha/r`。一次因子更新导致的精确变化为 `s(BδA+δBA+δBδA)`；改变 alpha 会改变 forward 映射及因子梯度的尺度，改变学习率则通过 optimizer 改变 δA、δB。特定初始化或局部一阶近似可以匹配某一步，却不能据此认定一个学习率倍率复现全部双线性项、历史状态与训练轨迹。

这也解释了为什么提高 rank 不只是在增加容量：固定 `alpha` 时，`alpha/r` 同时压低有效缩放。[rsLoRA](https://arxiv.org/html/2312.03732v1#S3)改用 `alpha/sqrt(r)`；零 B、A 的初始方差不随 rank 变化以及输入和上游梯度满足矩条件时，其渐近分析给出保持量级的理由，不保证任意 optimizer 或高 rank 的泛化。比较时让同一个 rank 的两种缩放面对相同初始化、数据和搜索预算，再分别看稳定窗口、质量与训练成本。预算有限或无稳定收益时，仍保留普通缩放和较低 rank。<!-- source-family:SF-2023-ARXIV-2312-03732 -->

[受限 LoRA 缩放对照](https://arxiv.org/html/2606.12883v1#S4)支持把 alpha 与 rank、零因子、初始化方差、学习率及 optimizer 状态联合识别，而非采用通用的固定大 alpha。默认分支仍有任务反退，充分调学习率也可更好；初始化 Hessian 的期望 trace 不控制最大特征值，Adam 的局部尺度近似不扩成 vanilla SGD 或完整训练保证。全部网格、训练与旧新任务回归都计费，免部署额外参数不等免调参；质量、稳定性或搜索净费不合时，保留原 LoRA、匹配预算的 alpha/LR 搜索与 full fine-tuning，不由单一拟合律批准普遍替换。
<!-- source-family:SF-2026-ARXIV-2606-12883 -->

步长之外，factor 的 optimizer 几何也会改变 product 的谱，不能把分别变换两因子的 update 视为直接变换 `BA`。一个受限连续模型对单矩阵平方误差做两因子分解，用平滑 spectral operator 分别正交化梯度；在小 Gaussian 初始化、平滑参数足够小且模式仍远离目标的活跃区间，product 的近对角谱代理之**平方根**以近似相同步速增长，较小目标模式因而先到。这里使用 identity-Hessian 简化、单矩阵和有限区间条件，不是原奇异值恒定增速，也不是实际 LLM 中离散 Newton–Schulz、momentum Muon 的收敛证明。<!-- source-family:SF-2026-ARXIV-2602-06385 -->

同步生长也可能让超过有效任务 rank 的不需要方向一起增长，因而需要把谱形状与 held-out 泛化分开验收。[必要连续分析](https://arxiv.org/html/2602.06385v1)的未正则化结论仍允许 factor norms 发散；有界性是额外条件，局部收敛率还要求目标谱互异和已经趋向全局解，加入 L2 又改变了目标。有限 LoRA 微调中的谱观察只能帮助提出 optimizer/rank 对照，不能证明 quality、遗忘或总成本更优；这些条件失配时保留原 optimizer、匹配搜索与独立能力回归，而不按“更均匀”自动增大 rank。

在实际 LoRA 对齐中，optimizer 也可能使相近的训练 loss 对应不同的增量谱和行为，而不能由因子优化几何直接推出安全保持。[受限不安全微调对照](https://arxiv.org/html/2606.31591v1)比较 rsLoRA/r32、不同 optimizer 配置，并以谱正则作干预；配置含 weight decay、momentum 等耦合，固定 epoch 又不固定 batch 改变后的 step，因而不能把 judge 差额唯一归因 optimizer 算法或谱形。谱正则只在 Qwen3-8B 四 optimizer 检验，SGD 反向、Lion 仅部分恢复，不授通用 alignment 保护；coherence 过滤后的 judge 人口与 32 个训练样本的 loss 读数也非全部能力。全部配置搜索、正则、判分及独立能力/安全回归均计费；谱与真实行为冲突时，保留原安全 checkpoint、更窄更新和配平预算对照，不以标题倍率或更平谱批准安全。<!-- source-family:SF-2026-ARXIV-2606-31591 -->

### 任务相关 Basis 的获得与漂移

低维训练方向也可以从任务相关的初始化几何提出，而不是一律随机选择。一个受限分析在 whitened 输入、小输出维度 `K<d/2`、平滑激活、小 semi-orthogonal 初始化的两层网络中，固定第二层并以平方误差 GD 训练；还须假设梯度衰减、谱间隙和残差有界。由初始化权重与初始梯度构造的坐标块之外，每步更新受梯度子空间偏转和尾部谱共同约束。结论不是权重本身恒为 rank `2K`，也不是任何激活、optimizer 或 Transformer 都能由一次 SVD 获得完整训练子空间。<!-- source-family:SF-2026-ARXIV-2602-06208 -->

在这类条件提供可检验候选时，可从一次初始 forward/backward 估计任务相关子空间，构造更窄 MLP 的首尾 basis；这些 basis 随后仍训练，不是冻结预训练基座上的 LoRA。[受限 MLP/分类 head 对照](https://arxiv.org/html/2602.06208v1)中，随机或偏离任务方向较大的初始化失败，只有 head 可训练时还保留质量缺口，增加宽度也未消除全部差额。初始梯度、分解、更多训练步和独立超参搜索均有成本；同超参下轨迹接近只支持该局部构造，不证明充分调优后普遍等效。任务输出较大、特征随训练漂移或窄空间质量回归时，保留 full-parameter training、原 LoRA 或更宽参数化，并重新验收目标质量与能力回归，不按分类数直接宣布通用最小 rank。

任务相关 basis 也可以在校准后冻结，只让另一侧 factor 学习：从少量带标签任务样本估计输入二阶矩与权重梯度敏感度，用权重乘该二阶矩的右奇异向量初始化输入侧 A，保持 B 为零；再用同一敏感度共同分配各 module 的 rank 和有效 scaling。[TLoRA 的有限对照](https://arxiv.org/html/2604.18124v1)支持这条初始化、预算与更新支集联合选择，而不是证明由原权重便能恢复未知最优任务更新。固定 A 将净更新限制在所选 rowspace，节省其梯度与 optimizer 状态，却仍保存 A 并执行投影；总 rank 相等也不保证宽度不同的 modules 有相同可训参数数。二阶矩、SVD、标签梯度、CPU offload 和独立调参均有费用，预计算加训练未必更快，冻结与 rank/scale 分配也不在所有切片单调有益。任务方向漂移、窄空间质量或总预算回退时，保留可训练双 factor、随机/其他初始化、更宽 rank 或 full update，不将局部质量接近当作动态子空间普遍冗余。<!-- source-family:SF-2026-ARXIV-2604-18124 -->

固定输入basis之后，还可把每个输入方向可选的输出空间拆成一组冻结atoms，只训练其组合系数：[SCALAR的受限分支](https://arxiv.org/html/2611.17784v1#S4)让R个输入方向各带H个输出atoms，但先按当前系数组合成R个有效输出向量，再把它们应用到所有tokens。于是K=RH个可训系数不意味着rank-K执行，组装仍付O(mK)，token相关投影才沿R而非K展开；同形模块共享dictionary也不能丢掉各层自己的输入basis与系数。这里要核三份不同产物：训练时固定basis/dictionary仍占驻留，compact checkpoint可用seed与采样配置重建随机部分却必须保存任务校准basis，物化后的同rank低秩adapter仍具有普通LoRA的因子存储。少optimizer状态、少persistent bytes和少token计算不能互相代签，seed亦不免重建/物化费。校准前向、Gram/分解、全部字典组装/训练与独立任务回归都计费；初始activation覆盖不保证后续任务方向充分，较少trainable参数也不批准任意端侧净速。支持漂移、共享串扰或完整质量预算不足时，保更宽/可训basis、独立LoRA或full update，不由受限均值接近和局部训练吞吐批准无损全生命周期省费。<!-- source-family:SF-2026-ARXIV-2611-17784 -->

当部署能取得loss却无法回传基座梯度时，固定basis还可把扰动放到较小系数空间：一次校准前向从各线性层输入activation求右奇异方向V，冻结W与V，只令输出为XW+(XV)B，对同一batch比较原loss与B的若干Gaussian单侧扰动，再把估计梯度交给Adam。[受限forward-only分支](https://arxiv.org/html/2607.01125v1#S3)因此省的是全weight扰动维数和反向保存，不是所有activation、V/B或optimizer状态；每次更新仍付原loss加多个扰动前向，量化base也需匹配consumer。正交固定支集下的方差界与相应梯度下降的投影收敛界只控制该支集的梯度，不能消除未覆盖方向；初始activation谱集中也不保证所有后续task residual都在同一空间。单RTE的方向稳定与rank1较好是局部证据，扩大rank可增加噪声，FO仍可能更快更准，跨paper baseline更不能当同场质量因果。校准/SVD、全部query、adapter与独立新旧任务回归均计费；loss权限、方向覆盖或净预算不合时保可训练双factor/较宽basis、普通反传或原冻结模型，不由更低扰动维数批准全模型最优或通用无损适配。<!-- source-family:SF-2026-ARXIV-2607-01125 -->

两侧basis也可以直接从基座权重的截断SVD取得并同时冻结，只让中间r×r系数M适配，形成ΔW=A_r M B_r，而不继续训练并传输两份大factor。[一条受限压缩适配分支](https://arxiv.org/html/2511.06953v1#S2.SS3)把每内容的M量化、熵约束并编码，交给同版生成consumer恢复；此时优化预算还包括实际side information码率，不只trainable参数数。固定两侧同时限制更新的row/column支集，表达范围不等普通双factor LoRA或完整rank-r更新；原权重主奇异方向也不自动覆盖新任务最优方向。两端须共享精确base、SVD/factor坐标、rank、量化/概率模型和所有prompt/step等更新身份，SVD符号或退化子空间的自由度不能由相同rank消除。训练的uniform-noise码率估计与STE路径不等真实round/entropy bitstream，须与原主码流、headers和decoder驻留费用一起验收；局部图像感知改善仍可能牺牲PSNR，也不证明伪影与真实Gaussian噪声等价。全部分解/每内容拟合、熵模型/量化编码、生成consumer前向与独立原任务/保真回归均付费；固定支集、传输身份或净质量费用不合时，保可训练双factor、更完整side information、原decoder/成熟codec，不由更小M、低proxy或一次去噪批准无损适配、原内容真实和端到端净速。<!-- source-family:SF-2025-ARXIV-2511-06953 -->

即使固定相同的左右基，也不一定开放全部中间系数。如果只允许修改对角谱系数，更新只能沿原来的成对方向改变强度，而不能在这些方向之间自由重组。[一种适配分支](https://arxiv.org/html/2503.19530v1#S3.SS2)把每个模块的整条奇异值向量和可训练 bias 当作分配单位：按它们相对初值的 L1 位移除以各自向量长度，再作指数滑动平均，定期冻结位移居前的整条向量，之后再重新评估；不是按单个奇异方向剪枝。更多方向同时变化可以让更新的秩变高，但表达范围仍受固定对角坐标约束。初始 SVD、轮换掩码、训练与导出都要计费；固定坐标覆盖不足，或轮换不能改善目标任务时，保固定训练预算、可学习中间系数或普通 LoRA，再做同任务回归。<!-- source-family:SF-2025-ARXIV-2503-19530 -->

一次checkpoint上的低秩梯度，也不等整段适配都落在同一张“任务平面”：冻结一次估计的basis时，应同时检查它是否仍覆盖后续恢复所需方向，而不只检查当时的谱能量。[受限synthetic Transformer对照](https://arxiv.org/html/2606.10929v1#S5)中，每步都投回同一旧plane明显弱于自由恢复，同固定rank的plane方向也随步漂移；GPT-2 LoRA的短轨迹span较好覆盖最终位移，但其受约束恢复中local plane也可接近自由更新，不能把最终位移投影率直接当约束训练上限。这不否定低秩更新，而是区分局部rank、固定更新支集与跨步轨迹。轨迹span必须先支付真实恢复与梯度观测，不是免费知道最终方向的算法；固定Hessian的Krylov解释也不覆盖任意非线性训练。大模型有限batch得到的低rank还可能与随机采样control无法区分，不能据小模型比例直接选部署rank。Basis准备、恢复、统计和独立新旧任务回归都计费；方向稳定且质量已验时，冻结basis仍更省状态，漂移或恢复不足时则重估、更宽/可训练basis、普通LoRA或full update，而不以单点低rank保证不遗忘。<!-- source-family:SF-2026-ARXIV-2606-10929 -->

### 冻结随机基座是另一种训练假设

继承预训练行为是下游适配的重要前提，却不是低秩参数化的数学要求。可以把基座改为由固定随机 seed 生成的 scaffold，并同时训练低秩因子、每层 scaffold 幅度及必要的 embedding/head；此时 adapter 不是微调已有知识，而是在固定投影中从零形成任务函数。部署身份也不再只是 base checkpoint：seed、PRNG/框架版本、架构、初始化分布、幅度与 adapter 必须一起恢复，否则相同低秩因子会连接到不同函数。

这一分支不能用很少的可训练参数证明无需预训练或计算更少。固定基座仍执行 forward 和输入梯度，activation 成本不会消失；[随机 scaffold 的受限比较](https://arxiv.org/html/2604.08749v1)在 WikiText-103 的同架构、同样本预算下均未追平全量训练，H200 上较大模型的实测训练吞吐也未提高。稳定 scaffold 与反复重采样的差异支持固定坐标有作用，但不证明 rank 就是任务本质维度。已有通用能力、语言质量或延迟更重要时，预训练 LoRA 与全量训练仍是必要对照，而不是被这个替代分支淘汰。<!-- source-family:SF-2026-ARXIV-2604-08749 -->

### 从因子梯度回到有效权重更新

谱测量还应先声明对象是原权重 `W` 还是训练增量 `ΔW`，并固定rank定义、阈值、精度与base ancestry；按奇异值归一化的effective rank与平方谱能量并非同量。[受限post-training诊断](https://arxiv.org/html/2610.22438v1)中，增量比同shape Gaussian集中，也可由匹配的非alignment训练产生；同Frobenius随机更新又能几乎不改变 `W` 的effective rank，却严重改变行为。因此低秩不能认证alignment特异性，`W` 秩少变也不能判定行为只发生“浅层”变化，反向结论同样不成立。舍入噪声与不同基座相减还会污染 `ΔW` 身份。谱形只能提出压缩候选，须另验真实任务/安全及完整分解、搜索、回归成本；条件或收益不成立时，保留原adapter与直接rank sweep，不让一张谱图替容量或行为签证。<!-- source-family:SF-2026-ARXIV-2610-22438 -->

把因子各自走了多远加起来，算不出权重走了多远。固定缩放 `s`，在同一步把 `A,B` 改动 `δA,δB`，则

```text
ΔW_new - ΔW_old = s (B δA + δB A) + s δB δA
```

若 `δB=εB, δA=−εA`，两个一阶项正好相消，实际只剩 `−s ε² BA`。所以增加名义 rank 未必能纠正长期退化的更新方向；也不能把一阶近似当有限步的实际改变量。

[一种耦合的谱更新](https://arxiv.org/html/2609.12123v1)先把权重梯度投到当前两因子能产生的一阶变化空间，在那里求谱下降方向，变换后再投回可实现的空间，最后求因子步。它试图让合成方向更接近权重空间中的下降目标，代价是引入局部各向同性等近似、阻尼与数值稳定性问题。要一起记录 rank、初始化、优化器变换与实际增量的谱，并比较同预算的任务表现；若近似失准或不稳定，保留已验证的普通因子优化。

<!-- source-family:SF-2026-ARXIV-2609-12123 -->

还可以把低秩约束限定在每一段训练，而不永久限定累计更新：阶段结束将增量并入当前基座，再重新初始化因子、继续下一段。多段增量之和的rank可以超过单段r，却也可能重叠或抵消；能合并不等于已经恢复全量训练的更新轨迹。每次fold都会改变基座身份，因子重置后的optimizer状态、restart周期、重新升温及是否先做full-rank训练须一同保存和验收，不能把它当作普通checkpoint续跑。[低算力从头训练的受限反侧](https://arxiv.org/html/2509.12960v1)省略full-rank起步，并共同改变学习率与状态处理；其局部质量退步不证明所有重启方案失败，谱熵或高条件数也不能替质量/实际数值误差判决。保留dense权重、完整前反向、fold/reset、调参与回归的全部费用，GPU-hours减少与更长墙钟分开验收；起步协议、质量或总预算不成立时，保留充分调优的全量训练、原有适配或含明确warm-start的独立对照，不由累计rank可能增大签发表达充分或免费预训练。

<!-- source-family:SF-2025-ARXIV-2509-12960 -->

阶段重启若丢掉moment历史，还可以改为每次先保持当前权重不变，再切换下一步的低秩更新坐标：将当前ABᵀ并入base，同时减去重新缩放后的ÃB̃ᵀ，接着只更新新因子。这样累计增量不再望远镜相消成末尾一份固定rank乘积，却也不保证每步都增加有效rank。[ScaLoRA的受限机制](https://arxiv.org/html/2510.23818v1#S3)把变换限制为因子列缩放，使一阶moment随对侧列尺度、二阶moment随其平方迁移；这不是任意换基都可无损搬运Adam历史，也不等于沿用了full-finetuning轨迹。修改后的base已是产物的一部分，交付或恢复须保存完整merged权重及因子/状态身份，不能仍只传一份adapter挂回旧base。

这里的解析最优只针对L-smooth二次上界、忽略高阶项后的受限缩放问题，不是原非凸LLM loss全局最优；列缩放还需线性系统存在非负解，否则回到scalar分支，不能截负值后继续声称同一最优资格。L仍需调参，merge与小系统求解增加费用，间隔执行仅摊薄它们并改变质量取舍；原对照承认逐步版时间增加50%以上，训练参数少不等总训练更快。完整dense产物存储、前反向、状态迁移、缩放搜索和逐任务回归都需计费，当前后版新实验不倒填首版；条件、数值或净质量不合时，保留普通LoRA、显式fold/reset或可负担的full update，不由累计rank和局部surrogate批准免费扩容或普遍收敛。

<!-- source-family:SF-2025-ARXIV-2510-23818 -->

更接近 weight-space direction 还可以改变梯度接口，而不先生成完整更新矩阵。对同一 linear batch，缓存输入 X 与输出梯度 S 后，完整梯度可按 SᵀX 的乘积接口求值；把当前低秩增量的完整一步近似投影回 rank-r 时，warm-start 的 proximal alternating update 可在变化后的因子上重新计算所需乘积，避免物化 dense G 和每步全矩阵 SVD。它不同于普通 autograd 只给旧因子的梯度，因而需要保存 X/S 并执行内循环；结构化对角预条件还只是完整 curvature 的近似。[必要机制与反侧](https://arxiv.org/html/2602.16456v1)的投影收敛定理只针对无 proximal 项、初子空间非零重叠及谱间隙条件，不认证实际阻尼或 stochastic 更新；更多内迭代也可能更差，额外缓存与乘积不能按参数量宣称免费。内存、噪声或任务收益不合算时，普通因子优化、原有受控谱更新和离线 rank 压缩继续成立，不把局部近似升级成全部 LoRA 训练的稳定性或速度保证。<!-- source-family:SF-2026-ARXIV-2602-16456 -->

同一低秩增量 BA 可以由 BR 与 R⁻¹A 表示；因此有效rank之外，optimizer还会面对不改变权重却把一个因子放大、另一个缩小的自由度。一个替代分支约束A的行正交，让B承载幅度：A的adaptive方向投影到切空间后retract，B仍用普通更新。这样把固定权重的非紧尺度自由度收束为紧的正交旋转，针对的是因子失衡而非删除低秩表达空间。

紧fiber不等整个训练轨迹稳定，也不让entrywiseAdam对剩余旋转不变；真实任务的weight变化、学习率、目标和retraction仍需验收。受限理论另要求凸性、有界量及特定moment规则，不能认证一般LoRA/AdamW收敛。约束更新支付projection/retraction，某些retraction及任务切片仍退步；原LoRA已稳定或几何预算不足时保留普通因子训练、受控缩放和实际质量回归，不从局部可用学习率推出全模型安全。 [必要机制与反证](https://arxiv.org/html/2609.21039v1)。<!-- source-family:SF-2026-ARXIV-2609-21039 -->

正交约束也不必每一步都把因子retract回流形：[受限的product-space分支](https://arxiv.org/html/2611.00236v1#S3)先把历史动量和谱方向投到当前`BA`可达的一阶空间，再协调两因子的更新，使basis方向满足`BᵀD_B=0`，另用Landing项恢复正交。这个分责取消的是Gram变化中任务步的一阶项及其与恢复项的交叉，二阶可行性误差仍在，恢复也会改变实际weight；只有初态邻域、步长与因子conditioning等条件成立，才可把暂不可行轨迹留在声明区域，不能从几何更小或exact低rank推有限精度、last-iterate或任务最优。Product、两个factor/动量、恢复步长与数值近似须共同保存，计投影/小矩阵分解、完整训练及旧新任务回归；可行性或质量不稳时保每步retraction、普通LoRA/已验谱更新，不把免retraction当免费提速或无条件收敛。

<!-- source-family:SF-2026-ARXIV-2611-00236 -->

在当前低秩空间内优化，还不同于判断这个空间是否已经足够。对于当前rank-r、A/B均满秩的`ΔW=BA`，记对增量矩阵的完整损失梯度为G，一次普通反传只给出`GAᵀ`与`BᵀG`；若两份完整梯度只差一个同时正交于当前左右子空间的法向分量，这两份factor gradient完全相同。因此当前较小的factor梯度不能单独区分「当前方向已经优化充分」与「任务还需要当前一阶空间之外的方向」，不表示固定rank的多步训练永远不能旋转子空间。可以另用matrix-free probe估计法向谱，再按新增参数成本提出扩rank；领先法向奇异方向的最优性只属于给定局部二次模型，不是完整损失的全局最优，probe、候选loss验证与扩大后的训练状态都付费。任务变化、估计不稳或总质量/费用不合时，固定rank与匹配预算搜索仍是有效基线，而不是见到小梯度就自动加rank。[受限机制与边界](https://arxiv.org/html/2611.07349v1#S3)。<!-- source-family:SF-2026-ARXIV-2611-07349 -->

### 点估计之外的局部不确定性

正交约束也改变怎样表达 adapter 的不确定性，而不只怎样稳定一个点估计。若直接在因子的欧氏坐标中加入 Gaussian 扰动，再投影回正交集合，投影会改变原有扰动分布；一条受限替代分支在已训练的 MAP 点附近建立切空间的局部后验，用近似 curvature 决定扰动，再经 QR retraction 回到约束集合，并对多个 posterior sample 的预测取平均。[原版本的机制与对照](https://arxiv.org/html/2602.17809v1#S3.SS2)支持区别于点式正交 LoRA、欧氏 Laplace 与先扰动后投影的局部校准选择，但二阶近似要求后验集中在 MAP 附近，不认证全域 Bayesian posterior 或所有分布外任务。Curvature 估计、状态存储和采样都额外计费；训练开销与推理多次 forward 必须分账，蒸馏后的单模型也不能被默认为保留原不确定性分解。局部曲率失配、任务校准退步或推理预算不足时，保留点式 LoRA、普通正交适配与独立 held-out 校准，不把几何合法性当成预测可靠性的证明。<!-- source-family:SF-2026-ARXIV-2602-17809 -->

不确定性也可放在低秩分量是否参与，而不必扰动全部factor坐标：令更新为B diag(z) A，为各rank分量学习Bernoulli参与概率，训练以连续relaxation近似采样并加入分布正则，预测再对多份mask的输出平均。[受限rank-mask分支](https://arxiv.org/html/2607.02182v1#S4)把容量参与与单点权重分开，却不让soft概率成为永久剪枝、真实epistemic分解或开放答案正确率。采样分布、relaxation/温度、prior、rank、base/目标模块和预测聚合须共同保存，训练近似与部署mask规则各自验；固定choice上的ECE/NLL改善不授所有生成任务校准，更小rank也可能容量不足。全部MC训练、正则、mask状态及每次预测的多份前向、独立质量/校准回归都计费，dense kernels不会因mask值小自动少算；人口、校准或净预算失配时，保点式LoRA、已验局部posterior/外部校准和较保守容量，不由较少有效分量批准推理免费、全部知识不确定性或通用可靠性。
<!-- source-family:SF-2026-ARXIV-2607-02182 -->

不确定性也可只放在线性读出，而让 LoRA 仍是确定性的特征适配。一条[受限 surrogate 分支](https://arxiv.org/html/2510.01471v1#S3)联合调整特征与 variational head，再在特征固定期间用新标签递归更新 Gaussian head，并以预测 likelihood 更新多份适配器的 ensemble 权重。较慢特征重训与较快条件更新因此是两个时钟：LoRA、rank、tokenizer/template 或读出 context 改变后，历史 feature cache 和旧 head posterior 不能原样沿用，须重算重拟或给出可核坐标迁移。Gaussian 参数化不使 ELBO 自动等于 model evidence，latent variance 也不含 observation noise；likelihood density 的绝对触发阈值还依赖目标单位。原噪声归一与配置映射未闭，不补成 exact Bayes 或已校准 recipe，也不从少 trainable 参数推净省费。各成员的特征编码、缓存重建、协方差/分解、候选选择、初始化重训与独立校准都计费；表示漂移、校准或总预算不合时，保留固定特征 head、可信重拟或普通点式 LoRA，不由一个递归公式批准跨版本后验有效或全局最优。

<!-- source-family:SF-2025-ARXIV-2510-01471 -->

## 从静态 Adapter 到输入相关容量与专家

同一份固定增量便于合并和复现；输入相关选择则把 adapter 变成运行期函数。要依次声明选择的是 rank、既有专家还是更新位置，并区分全部驻留容量、实际激活容量与可执行的计算节省。

静态 rank 在任务同质、kernel 依赖固定 shape 时最容易复现；输入难度差异很大时，它要么为简单样本持续支付最大容量，要么让复杂样本受限。条件容量分支可以让 router 从版本化 input feature 提出允许 rank，并在所有目标层一致截取 adapter 的前 `r` 个方向；但训练和推理必须复用同一 router、difficulty-label rule、rank set、alpha 与 target modules，不能训练时动态、部署时再凭经验固定。

rank policy 因而成为 adapter artifact identity 的一部分，也新增 router 误判、标签循环、dynamic-shape batching 碎片和更大发布矩阵。任务分布漂移、router 不稳定、延迟收益未证或静态 kernel 更重要时，固定 rank 仍是首选回退。`arXiv:2605.01959v1` 只在作者 Llama 3.2/Whisper 与 QA、数学、语音任务中验证质量和参数量；它没有披露生产 batch、硬件、端到端 latency 或 SLO，trainable parameters 减少不等于 serving cost 已下降。

<!-- source-family:SF-2026-ARXIV-2605-01959 -->

条件容量还有不复制 expert、也不训练新 router 的分支：将同一 block 已有不同 projection 的 LoRA 增量作为 implicit experts，冻结基座路径仍全部执行，只对 adapter contribution 施加输入相关 gate。由冻结表示的 k-means 初始化中心，再用非梯度 EMA 更新中心 buffer；每个 token 与全部中心的 cosine/temperature logits 先做 softmax，再把非 Top-k 权重置零，选中的权重不重新归一。这里选择的是“哪个既有 projection 的增量起作用”，不是生成新权重或为所有层截取同一个 rank；没有 assignment 的中心保持原值。<!-- source-family:SF-2026-ARXIV-2601-06356 -->

省去 trainable router 并未省去路由状态与计算：中心的 O(Ed) buffer、初始化 forward、逐 token 的相似度/选择均须结算，输入相关 gate 也不能静态 merge 为一个固定权重增量。由这一接口推得，发布身份应绑定中心 snapshot、初始化/更新规则、temperature、k、共享 projection 和 base/adapter，而不是只发布 LoRA 因子。[受限原证](https://arxiv.org/html/2601.06356v1)的 7/8B 质量五次运行与 0.5B、rank2、H100、batch8/accumulation2 的效率测量属于不同人口，不能拼成统一 serving SLO；固定 expert 数、聚类适配及超参敏感性仍在。此处不采用最后 token 的互信息最优或 sequencewise 执行保证，也不把不同 shape projection 当作同一空间的无条件和。聚类漂移、质量回归或动态成本不合算时，静态 LoRA、固定 rank 与独立行为验收继续成立。<!-- source-family:SF-2026-ARXIV-2601-06356 -->

### 从已有库检索分量与模块

从已有adapter库复用能力时，还可以先按整段输入选候选adapter及其容量，再在每个token内选择成对的rank-one分量，而不训练一套新router或总是启用完整模块。[一条受限两级检索分支](https://arxiv.org/html/2510.12266v1)以序列表示的Gaussian匹配提出库内候选，随后按token响应细选分量；选库、分配rank和实际激活是不同决策，某一候选相关性界不证明token输出正确，也不允许分别打乱配对因子的列/行身份。应共同保存base/adapter库、序列encoder与统计人口、成对分量索引、缩放及两级选择规则；未闭合的Top-k取整不补成执行配方。离线统计、全投影/打分与动态batch组织均付费，原吞吐也有反退，training-free不等净加速。库支持、路由或完整质量/费用不合时，保留显式任务选择、完整adapter或静态rank，不由少激活分量批准无损适配。

<!-- source-family:SF-2025-ARXIV-2510-12266 -->

两级选择也可发生在同一 token 的 adapter 库内，而不先按整段输入选库：从已有更新的 SVD 表示离线取得廉价 rank-one 方向，逐层用当前 token 先筛候选，再按候选完整低秩基中的投影长度细排，每个库最终应用一份 adapter。[受限的粗筛—谱重排分支](https://arxiv.org/html/2507.05346v1)因此把筛选召回、重排代价与实际模块执行分开；筛掉正确专家后细排无法恢复，输入相关选择也不能静态 merge 成一份权重。Routing 不需原训练数据或再训 selector，不等于库本身、SVD、投影、驻留与动态 batch 免费；每 token 在每库只选一项也不保证整段只需驻留一项。应绑定共同基座、库与 basis/scale、候选数和逐任务回归，FLOPs best case 不代端到端 SLO；QA/对话的局部弱收益与可取原文时的 RAG 替代仍保留。支持、召回或净成本失配时，保明确任务选择、较宽候选或原文检索，不由谱相似批准知识正确或无损省费。

如果输入级先验和层内特征都能独立提名专家，就不必让输入级路由先淘汰层内需要的分支。[HDMoLE §III–V](https://arxiv.org/html/2507.09116v1#S3)分别筛两路权重，再相加混合冻结的 LoRA 输出；在两路归一化都有定义时，两侧都未过阈值的专家权重为零。它比较的是两套阈值与共享阈值、单路和 Top-All 的口音纠错结果；较弱输入先验也可能干扰仅用局部路由。初始均匀阈值不是训练后非空保证；任一路空选都可能使该路归一化分母为零，部署应定义回退行为，例如保留基座或已验固定 adapter，而不补写成论文已经实现。两路 gate、驻留及实际分支执行分别计费，局部准确率与活跃专家数都不能代替并发下的端到端收益。<!-- source-family:SF-2025-ARXIV-2507-09116 -->

库内相关性还可以测响应方向，而不只测投影长度：为每个adapter及target module保存少量支持样本的平均hidden，经该adapter的低秩更新映射成prototype；query也经同一更新映射后，在adapter自己的输出空间比较cosine。这样比较的是“当前输入诱发的更新是否沿该adapter支持集的典型方向”，不是不同adapter原始坐标中的范数大小或已认证task identity。[LoRAWeaver的受限对照](https://arxiv.org/html/2611.17340v1#S3)先做一次query probe、逐module独立Top-k，再将选择固定于后续生成；即使称layer-wise，也不能把q/v等多个target module与Transformer block混为一数，更不能在token变化后沿用逐token重选的假设。

不训练router只移走了拟合成本，仍需支持集/prototype制备、全库低秩评分和驻留，以及额外probe；短输出可能更慢，方向统计也不保证隐私或新任务正确。作者48adapter的跨任务控制支持这一选择信号，却有单任务反退，第二backbone只核四adapter与不同shot协议，不是全规模无损扩池证据。应共同保存base/adapter、支持人口、module/prototype、归一化与Top-k/混合规则，另验质量和全请求费用；统计失配、probe不合预算或原型不可共享时，保显式任务选择、已验范数检索或较小固定库，不由training-free批准免费路由和安全共享。

不训练新router还可依赖adapter本身的响应范数，而不是另存聚类中心。若候选在训练时已经共享同一冻结输入因子A，可离线将各输出因子分解为Bᵢ=QᵢRᵢ，在Qᵢ列正交、输入与缩放相同的实数条件下，用小矩阵响应||RᵢAx||精确保留该adapter的||BᵢAx||，选中后再执行对应Qᵢ路径。[受限QR路由分支](https://arxiv.org/pdf/2509.18093v1#page=4)由此改变筛选所读的状态与计算量，不改变被选adapter的数学增量；旧库若各用不同A，不能只做QR就免费满足共享前提。每个adapter再以自身均值/标准差校准，会改变跨adapter的排序目标，保范数的恒等式不再证明总选原始范数最大，更不证明选中了任务最优或正确身份。发布时应绑定共享A、逐层Q/R、缩放、校准人口/统计与聚合规则，分别验收代数保持、路由质量及完整费用；QR制备、全库驻留/筛选、Ax、被选Q执行与基座计算均不能省账。小秩routing FLOPs下降不等端到端同倍提速，私有权重不可读也只是访问控制前提，不由QR获得隐私保证；前提、校准或净收益不合时，保留原adapter、显式任务路由或已验完整范数路径。

<!-- source-family:SF-2025-ARXIV-2509-18093 -->

### 共享映射下的轻量专家与尺度

条件专家还可以共享同一个PEFT输出映射，只让每个expert学习逐维modulator，而不复制整份adapter：先计算冻结输出与一次共享增量，再由两者的已有feature切片提出归一化routing weights，把被选modulator加权后逐维乘到增量上。这样从每expert一份PEFT参数，改成一份共享映射加每expert一个输出维向量；选择的是如何重标同一增量，表达空间因此受共享约束，不等于任意独立adapter的免费等价。一个[受限轻量专家分支](https://arxiv.org/html/2604.02338v1#S3)也按相对routing分数自适应选expert；没有新增learnedrouter参数仍要计算feature归一化、选择和混合，不能把input-dependent gate静态merge。<!-- source-family:SF-2026-ARXIV-2604-02338 -->

这增加modulator、routing切片与阈值的发布身份。原有限多任务对照中，expert太多、过强负载平衡或过严选择都可损害质量；低trainable count也未显著减少冻结backbone占主导的内存。约894M模型上的单H100效率测量不与7B多模态五seed质量比较拼成统一服务保证，信息量定理与最佳窗口位置也不授任意任务成立。共享方向不能支持任务、gate漂移或完整成本回归时，保留独立LoRA experts、固定adapter与逐任务验收。

若不同深度的 adapter 各自控制局部残差，还可另设跨 block 的共享控制专家，由统一 gate 选择 Top-k，再与本 block 局部控制合用，而不是只让同一输出映射共享 modulator。[受限控制分支](https://arxiv.org/html/2606.31397v1)在训练按 batch 路由、推理按样本 prefix 路由，两者消费者与分组不是同一接口。有限 NLG 骨干/GLUE 中含借用 baseline，不能由中位分数认证全部稳定性理论或普遍收益；额外控制状态和路径比可静态 merge 的 adapter 更贵。gate、专家/局部支路、训练与逐任务回归均计费；分组变化、质量或总预算失配时，保留局部控制、固定 LoRA 与原模型，不由 MoE 命名批准全 merge 等速或优化稳定。<!-- source-family:SF-2026-ARXIV-2606-31397 -->

混合独立训练的 adapter 时，routing 概率还会改变原专家所受的部署尺度：可冻结各专家、用 unit-top1 选择保持被选分支的单位系数，再以 straight-through 训练共享 router 及 attention LoRA，而不直接软加权原专家。[受限域混合对照](https://arxiv.org/html/2606.31413v1)只保持选中 adapter 尺度，不保完整网络函数；clean-domain 的 prompt router 已很强，mixed Math 下降而 BoolQ 改善，1B RL 变体也非处处胜 SFT。新增 expert 仍需 stage2 数据/再训，router 输出随专家数增长且无 base abstention，不授 trainable 数恒定。专家制备/驻留、router/共享适配、stage2 与新旧域回归均计费；域识别、干扰或净质量不合时，保留显式任务 key、独立 adapter 与已验静态混合。<!-- source-family:SF-2026-ARXIV-2606-31413 -->

### 多 Expert LoRA 的 Zero-init 可能冻结 Router 分化

普通 LoRA 让一个因子以零初始化，能在开始时保持基座 forward 不变；把它扩成多个 experts 后，还需检查 router 何时能收到区分分支的信号。对 softmax logits `z_e`、gate `g_e`、分支输出 `f_e(x)`，令 `f_bar=Σ_j g_j f_j`，输出为 `y=y_base+f_bar`，上游梯度为 `u=∂L/∂y`，则任务 loss 给 router 的信号是 `∂L/∂z_e=g_e〈u,f_e−f_bar〉`。所有分支输出为零或彼此相同时，这份信号为零；负载平衡等辅助目标仍可能另有梯度。

零输出只说明起始任务梯度退化，不单独证明永久 deadlock。若多个 heads 还共享输入因子、初值相同，并在均匀 gate 下接受相同更新，置换对称才可能持续，使多份参数沿同一路径学习；独立随机因子、不同路由或 warmup 更新可以打破这些条件。不能由所有 `B_e=0`，就断言任意 MoE-LoRA 都没有可训练的条件容量。

一条[受限构造](https://arxiv.org/html/2605.03252v1#S3)把不同 expert 限在互不重叠的基座奇异子空间，并用共享幅值控制残差。幅值初始化为零时，forward 精确继承基座，router 的任务梯度此刻仍为零；幅值离开零后，不同写出方向才可能提供分化信号，而非在零残差的同一步已经产生非零 router 梯度。这个结构针对 shared-basis cold start，不保证任意输入或梯度都能区分 experts，也不证明最终风格质量改善。

代价是预计算分解、expert subspace identity 与可能错过最优更新方向；平衡损失和 routing warmup 也仍需单独验收。原证据只比较有限 DiT 的路由动态，rank 和运行时长也不完全相同，不宜把熵下降当成通用质量保证。单 adapter、不需要条件路由或子空间约束损害质量时，普通初始化、随机扰动或更简单的 LoRA 仍更合适。

<!-- source-family:SF-2026-ARXIV-2605-03252 -->

多expert适配也可以共享两侧basis和混合系数，只为各组保存小core，再由输入选择一组并混合组内成员；它减少独立大factor，却把全部更新限制在共同span，更多expert不自动新增任意方向。一条[受限Tucker分支](https://arxiv.org/html/2511.06859v1#S3)先对batch及sequence求均值，只在首层选择group/权重并跨层复用；归一后的core可在低维空间混合，再作down/core/up和基座运算，不必先物化完整方阵。共享的还有路由消费条件：同一请求与其他输入合批、padding或有效长度改变时，均值可改变，不能默认为逐请求固定函数；梯度累积的effective batch也不自动是router读取的人口。只有route已冻结且坐标/归一一致时才谈对应增量合并，不能以可merge授所有batch共用静态权重或零延迟。数据mean加扰动只是一种初始化，未归一、单active等简化证明不自动覆盖实际归一组内权重，更不保证平衡/语义分化。应共同保存base、共享basis/系数与全部cores、centroids、group预算、归一和batch/token mask/路由生命期；全部数据准备、选择/缓存、低维计算、训练/选参与独立批组成和原任务回归都付费。任务切片仍有反退、峰存也未必低于普通LoRA；支持、batch隔离或净预算不合时，保逐请求独立选择、已验固定expert/普通LoRA或full update，不由少trainable参数或较好均分批准正交、全流量不变和普遍净速。<!-- source-family:SF-2025-ARXIV-2511-06859 -->

共享的对象还可以从一组固定basis变成跨层可复用的完整低秩expert，而让各层分别决定怎样消费。若冻结的基座本来就是MoE，只从hidden state另训adapter router，并不能直接复用基座已学得的路由信号；完全照抄基座路由又可能限制新任务的适配。一个[受限替代分支](https://arxiv.org/html/2607.21978v1#S3)把冻结base router的logits与低维hidden补充拼接，经每层自己的projection选择同一global LoRA pool的top-K成员，再将归一加权的adapter输出加到基座MoE输出。它不同于先对整个batch求均值、在首层选组后跨层复用：这里共享expert参数，但同一token在不同层仍可选不同成员，route生命周期与复用单元必须随基座/池和各层projection一起保存。

共享池不再为每层复制全部expert，却仍需随层数与池宽增长的projection；输入依赖的选择也不能像固定LoRA一样一次静态merge进基座。作者在三个MoE backbone及数学/代码任务的近似参数预算对照和组件消融支持路由先验与跨层共享的局部互补，不证明额外router-free、全费用相同或任意层语义可互换；CKA与路由相关性也不认证因果专化。每个训练配置只运行一次，部分任务与通用能力仍反退，训练、池/route驻留、逐token选择以及新旧任务回归都要付费。任务同质、共享支持不足或实际执行费用不合时，保留独立adapter、已验固定专家或普通LoRA，不从更少trainable参数和较好均分批准无损保留与净加速。<!-- source-family:SF-2026-ARXIV-2607-21978 -->

### 固定子空间约束与训练期动态分组是两种分支

用互不重叠的奇异子空间区分多个 LoRA experts，针对的是上述 cold start 条件，不保证后续任务梯度互不干扰；但在各 expert 只能在固定子空间内旋转的构造中，输出子空间正交性会随训练保持，不是一次性初始化效果。若 $P_e=U_eR_e$ 且 $U_i^\top U_j=0$，则 $P_i^\top P_j=R_i^\top U_i^\top U_jR_j=0$；共享输入因子或 router 的任务耦合不能据此改称这些输出子空间重新重叠。

另一类 LoRA-expert 设置允许 rank-1 component 的方向随训练自由变化，只在初始化时确定分组。多任务训练继续推进后，不同 component 的梯度方向可能重新靠拢，使原先按方向确定的 expert identity 逐渐失去意义。这一条件下可按当前
梯度方向动态重组 components：expert 间尽量保持近似正交，expert 内则聚合相近方向，并把 grouping revision、
所用梯度窗口和 clustering 配置纳入 adapter artifact，而不是把分组当作不可见的训练临时量。

对这类可变方向设置，动态分组把一次性 initialization heuristic 扩展为训练期 controller，而不是修补上方持续正交构造的结构失效；代价是额外梯度统计、CPU clustering 或整数优化、
约 22% 的作者设置训练开销，以及 group identity 抖动和 checkpoint 恢复复杂度。梯度夹角也只是 interference 的
代理，不是能力因果定义；现有结果限于作者的 SuperNI、六个 LLM 与 LoRA-expert 配置。任务同质、静态子空间已经
稳定或 regrouping 成本超过收益时，普通 LoRA、固定 experts 或 full fine-tuning 仍是更可预测的回退。

<!-- source-family:SF-2026-ARXIV-2605-05676 -->

多模态持续适配还可以按任务的输入与输出责任分组，而不只按任务标签划分 experts：只按 image/text 输入拆两路，可能把“读图后生成文本”和“读文后生成图像”的更新混在一起；一条受限分支分别维护 image/text understanding 与 image/text generation 四类 LoRA，只更新当前输入/输出对应的两路，其余冻结。[同 total rank 的原版本对照](https://arxiv.org/html/2602.18055v1#S4.SS1)支持这种更新 mask 的局部抗遗忘取舍，不证明四路已经具有独立语义或适应未见模态。冻结仅限制训练更新，不表示 adapter 不参与 forward：原求和式仍包含四路，原文另称 frozen 不影响输出与此冲突，不能据此授推理免费或旧行为精确保留；额外 adapter 状态、任务顺序校准与随模态增长的容量/计算仍须计费。证据限 SEED-X 的已见图像/文本与有限六任务，生成质量或新任务学习仍需单独验收；责任划分无收益、成本过高或新增模态接口未证时，普通 LoRA、独立 adapter/replay 与 full fine-tuning 继续保留。<!-- source-family:SF-2026-ARXIV-2602-18055 -->

持续适配也可把任务级选择与token级选择叠在同一份稀疏增量上，而不为每任务复制完整adapter：训练时用已知task identity学习并保存key、prompt和router/expert二值mask；部署先由query表示匹配task key，再在该mask支持下执行token gate。[一条受限子专家分支](https://arxiv.org/html/2511.06237v1#S4)因此区分测试直接给task ID与需要推断task的权限，不是自动发现未见任务边界。Mask选择的是共享参数的视图，不保证不同任务支集不相交，也不阻止后任务重写旧活跃权重；冻结base不等整函数或旧行为固定。实际需共同保存taskkeys/prompts、各mask及其score/共享权重版本、query读出与token gate，错误任务选择和旧任务回放分别验收；原相似度聚合/argmin及重置状态未闭时不补唯一recipe。默认两expert取top2也没有跳过任一expert，参数稀疏率不自动是dense执行省费；每任务key/prompt/mask仍随历史增长，不由固定pool宣无限任务总存储sublinear。全部共享适配、mask学习/保存、key扫描、token路由与布局及新旧任务回归均付费，有限平均BWT不认证逐任务零忘。任务支持、状态或净质量费用失配时，保可信task-specific adapter、独立分支/replay与原checkpoint，不由参数隔离或近零平均遗忘批准无task监督、免费增容及长期保持。<!-- source-family:SF-2025-ARXIV-2511-06237 -->

Polarized routing 也不等于 task 参数隔离：多个任务仍会更新同一 expert 内相冲突的方向，冻结 router 权重后，若前层改变，送进来的表示还可能变。即使没观察到选路翻转，也可能遗忘：[Qwen2.5-VL-7B 的一组对照](https://arxiv.org/html/2605.01061v1)在第一项任务后冻结路由权重，测得路由翻转率为零，第六项任务后的后向迁移仍为 −6.8%。

一个持续联邦分支按 expert 累积 routing-weighted gradient covariance，在 server 汇总旧 basis 与 client 低秩统计，再把同一保护 basis 发回各 client；只有它们针对共同 projector 处理更新，线性 FedAvg 才保留相应正交条件，独立 local projector 不能继承这一结论。双边 LoRA 投影还须区分对受保护输入/输出分量的残差约束与整个算子不变，不能据此宣布零遗忘。[PRISM 的有限对照](https://arxiv.org/html/2605.01061v1)支持共同 basis 与 per-expert 粒度，未证明任意任务隔离；截断丢方向、warmup、统计/SVD/通信及空域耗尽均付费。共同 basis 不可信、新任务容量不足或完整质量回退时，保留独立 adapters/replay、较宽预算或普通更新。
<!-- source-family:SF-2026-ARXIV-2605-01061 -->

部署时的条件容量还可以细到同一 adapter 内的向量，而不必在完整 LoRA experts 间选路：保留共享的宽因子 bank，让逐层 router 从当前输入为每个 rank-one 分量提出权重，再按累计 score²选出 active set。选择器、因子 bank 与截断规则共同定义这个不可静态 merge 的接口；更少 active vectors 不自动减少已分配参数或训练状态。只有因子确为相应正交奇异向量、score为真实奇异值时，谱尾才提供标准矩阵截断误差界；自由训练的因子和 router 权重不因“SVD-style”命名继承它。[LoRA-SP 的受限机器人对照](https://arxiv.org/html/2603.07404v1)支持继续比较逐输入容量，仍有任务弱于 full fine-tuning，扩大阈值也非质量单调。Router、排序/选集、宽 bank训练与实际执行成本均须计价，并分别验收任务、稀有输入与总费用；选择或质量不稳时，恢复完整bank、固定-rank LoRA、独立adapter或full fine-tuning，不由score能量签发任务保留保证。<!-- source-family:SF-2026-ARXIV-2603-07404 -->

固定一组已训练 LoRA 因子后，还可将 B 的每列与 A 的配对行视为 rank-one pool，由 token router 选择其中部分；跨矩阵的总激活配额再按更新前后的方向变化等代理重新分配。某矩阵得到更多配额、另一矩阵更少，不等于每层都缩到相同 rank，也不改变整份 pool 仍需驻留的事实。Top-k 后是否重新归一是前向数值的一部分，pool 的坐标和缩放也不拥有天然可分的知识语义；base、配对因子、router、quota 与聚合版本须共同保存。<!-- source-family:SF-2025-ARXIV-2512-00902 -->

[SmartFed 的受限联邦对照](https://arxiv.org/html/2512.00902v1#S3)展示这种分配接口，不把方向余弦当因果重要性或完整误差界，也不从总 active quota 推常量 resident memory。原方案先准备 task LoRA，比较者又有从头学习/不同训练终点，因而局部轮数或估算能耗倍率不是全生命周期等预算净收益；零向量、配额边界及原伪码未闭处不补成已验 recipe。全部原 adapter 训练、router/完整 pool 驻留、importance 收集、通信与聚合及独立任务回归均计费。坐标、支持或总预算不合时，保完整静态 adapter、固定 rank/quota 与原聚合，不由少激活分量或更快若干轮批准通用知识拆分、隐私和端侧净省。

<a id="adapter-内的条件容量不能使用全局统一裁剪规则"></a>

### Adapter 内的条件容量：什么时候需要分层裁剪

当 LoRA adapter 自身引入多个 experts 时，固定保留全部 experts 最容易复现，也避免错误删除稀有能力；各层用量相近且稀有任务回归通过时，统一的裁剪规则也简单。若一层几乎只用一个 expert，另一层把请求均匀分给多个 experts，每层一律裁一半就可能在后一层删掉大量常用路径。此时还要看流量集中度和训练中的漂移。受限的演进路径是先完成 exploratory training，再按 module 分别读取 Gini、routing entropy 与 drift asymmetry，提出各自的 expert pruning mask：

```text
exploratory adapter training
-> per-module routing and drift evidence
-> module-specific pruning proposal
-> quality / coverage replay
-> commit reversible mask or restore experts
```

这条可回滚路径改变的是 adapter 内条件容量的部署状态，不是 base MoE routing，也不证明高 rank 或更多 experts 必然有用。探索阶段本身有成本，统计噪声或长尾样本不足会错误删除必要 expert。每个 module 因此要保留最小 expert floor、mask provenance 与 rollback artifact；drift 或 quality Gate 失败时恢复原 adapter experts。作者结果只覆盖其模型与任务，不能外推到任意 base MoE、adapter 或 Serving workload。

<!-- semantic-body-binding:SF-2026-ARXIV-2604-26340:start -->
若可回滚 mask 已经验证专家冗余，却仍保留被遮住的参数、Adam 一二阶矩和 gate 输出维度，训练实际成本不会按 mask 比例下降。更激进的分支是在固定探索期后，按各 module 的 Top-k 硬路由计数提出 survivor set，并至少留下可执行 Top-k 所需的 expert 数；随后一次性切除其余 expert 权重及对应 optimizer state，重排 gate 输出坐标，继续在异构结构上训练。后阶段再关闭辅助 load-balancing loss，让 task loss 决定剩余 experts 的专化。这里改变了训练 artifact 与 optimizer 身份，不只是推理时跳过某条分支；一次性物理裁除也不能冒充前述 mask 的无损回滚。

这条路径把探索和结构重建成本换成后续训练的较小状态与计算量，适合多阶段训练能摊销切换成本、且逐 module 利用率证据稳定的场景。原算法印刷为固定一个 warm-up epoch 后裁一次，不是漂移达到阈值即自动在线裁剪；Table I 的吞吐比较只覆盖后阶段，ScienceQA 上也有低于对称 MoE 的切片。若任务/长尾能力、optimizer 续训或恢复要求尚未通过独立回归验收，应保留完整探索 checkpoint 和旧可回滚 mask，必要时不裁；保留 checkpoint 是平台的恢复要求，并非作者已验证任意切除可逆。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-26340:end -->

### Token 门与条件混合不等于物理省算

位置选择还可以直接决定某个token是否接收整份适配增量，而不只在瓶颈中保留top-k坐标，或在训练时选择可写atoms。一个[受限TS-PEFT分支](https://arxiv.org/html/2511.16147v1#S3)先计算冻结层输出W0x与适配输出M(x)，按两者范数比与目标层可学阈值比较，逐位置决定是否把delta加回；PEFT参数走常规反传，阈值则由上游梯度/delta构成的近似门梯度、稀疏目标及独立Adam-style moments更新。Gate为0只保该模块该位置的base输出，不冻结整token、其它位置或共享参数的后续影响。阈值、norm/零分母规则、近似梯度、moments、适配器和实际输入人口须共同保存，proximal名称不等精确最小解/无偏梯度保证。

该门仍须先算M(x)才知道是否加回，原文明确当前逻辑mask不提供墙钟加速，少加delta不等删训练tokens、少同等矩阵乘或显存。输入相关硬门也不能无条件合成普通固定LoRA权重；实际稀疏kernel若另行实现，还须另验数值与总费用。有限LLM/VLM/encoder任务的均值改善伴部分benchmark退步，至少三seed均值无完整方差，dev选阈值超参和先发现模块再重训均有额外搜索费；相同最终rank不等总预算相同。冻结主干前向、两路norm/gate、PEFT反向、阈值/moments、全部搜索/重训与独立新旧任务回归都计费，未披hardware/precision/总wall不授生产省量。门、优化或质量预算不合时，保普通LoRA/DoRA、固定更新面与独立任务验证，不由token稀疏图批准因果重要性、无损或净速。
<!-- source-family:SF-2025-ARXIV-2511-16147 -->

层选择还可服务输入相关的adapter混合，而不把task常量soft gate当逐token判别器：[相对原MoGU的受限扩展](https://arxiv.org/html/2509.06807v1#S4)先以有标签末位置表示的可分类性提出后半层router，再在router训练时为上游Q/K加入低秩适配，使路由器与其hidden-state生产路径共同变化；这不是全量更新，也不由probe分数证明安全信息只存在于所选层。应共同保存探层人口/阶段、两路adapter、Q/K增量、router和部署token窗口，联合训练后重新验实际路由与行为，不能把适配前的probe排序当永久保证。只在前五个生成token干预、随后交回base，还须另核缓存/状态和参数启停的交接；较少router不等整段函数不变，首句拒答也不等完整输出安全。原局部对照仍有安全与合法任务反退，参数减少不签端到端加速；数据构造、探层、全部分支/联合训练、前向交接及独立完整输出回归均付费。探层、组合或净质量失配时，保留已验固定placement、普通adapter/原checkpoint与独立输出policy，不由低rank或短干预窗口批准能力保持和真实effect。
<!-- source-family:SF-2025-ARXIV-2509-06807 -->

输入相关的adapter混合还可以先显式选择路由器读取哪些邻接证据，而不只在已给token表示上打分：将patch作为节点，按声明的坐标邻域聚合特征，再把聚合结果交给专家权重读出；相邻patch变化因而可能改变本patch的混合。[受限图路由分支](https://arxiv.org/html/2511.04008v1#S3)在冻结视觉基座上使用这种接口，但坐标边不是已确认的对象关系，基座token也可能早已有self-attention上下文，不能把增益解释为首次获得关系推理。邻接范围与聚合规则共同限定可用证据，更多边/层不必更好；全部专家的soft加权也不等稀疏执行或负载已均衡。Adapter发布应共同保存patch布局/图规则、聚合网络、router、专家因子与基座，分别验新旧domain质量及完整训练/执行费用；有限分类对照存在反退，未给同容量路由归因或净墙钟证。图构造/消息传递、全部专家和物化、搜索/训练与独立回归都计费；邻接支持、质量或预算不合时，保直接表示路由、固定adapter或已验静态LoRA，不由小参数量批准通用域不变性或部署加速。

<!-- source-family:SF-2025-ARXIV-2511-04008 -->

条件执行也可以不生成新权重，而在两个已训练 adapter 间选择：若 subject/style 的权重幅度不能代表当前输入下的作用，可在每个 layer 与 denoising step 比较两分支相对基座的 feature 扰动，再硬择其中一个，而不是始终按静态幅度 merge。[受限生成对照](https://arxiv.org/html/2602.15539v1#S4)支持这一输入相关分支，但所谓 KL 的概率归一化未定义，不能把它解释为严格信息损失；双 adapter 的准备、参考 feature 计算以及另外的 CLIP/DINO 采样 guidance 都有费用，training-free fusion 不等于无需训练 adapter 或免费推理。Subject 与 style 的指标有冲突，单模块可优于联合配置，不能由综合偏好承诺普遍质量；需绑定基座、两 adapter、feature 比较规则与采样配置并分别验收两目标和总成本。输入扰动不稳定、质量回归或动态执行成本不合算时，保留固定 merge、静态 adapter 或有预算的直接比较。<!-- source-family:SF-2026-ARXIV-2602-15539 -->

语言adapter的输入相关融合还可先比较预测分布，而不是权重幅度或未归一feature距离：对同一query分别运行base与各adapter，将各中间层经相同LM head投影到共同词表，取最后query token的KL(base∥adapter)，再按同层各adapter的偏离归一为融合权重。[qa-FLoRA的受限分支](https://arxiv.org/html/2512.11366v1#S3)只在query阶段决定这些权重，不是每个生成token重新路由；KL大也可能是错误或域失配，不能称为已校准相关性、真实信息增益或正确专家证书。相同base、词表、层/LMhead、KL方向与归一规则须一起版本化，零散度分母未定义时不补配方。<!-- source-family:SF-2025-ARXIV-2512-11366 -->

融合阶段无需组合监督，不等专家无需训练或推理免费：所有adapter先前数据/训练、驻留，每query的多次forward与全词表投影，以及融合后的生成与旧任务回归都须计费；理论可并行不能抹掉前置时延。原有限多语任务有编码切片与粒度反退，监督融合仍可更好，不能由平均成绩或近似生成时延签净加速。词表/层身份、偏离代理或总质量预算不合时，保显式任务选择、固定融合/独立adapter与直接验证，不由更大KL批准合并可靠和跨域无损。

扩散消费者还可按当前噪声时刻选择更新支集，而不让整条采样轨迹始终读取同一rank：保一对共享因子，在训练与采样时都使用 `W+B M_t A`，由对角mask决定本时刻哪些rank坐标参与。[受限单图适配分支](https://arxiv.org/html/2507.05964v1#S3)在高噪声时保较少坐标、低噪声时逐渐增加；这与按optimizer迭代压缩最终adapter、或每个时刻另生成一对factor是不同选择。时刻约定、rank上下限、mask与基座/初始化补偿共同定义这份动态资产，不能合并成一份静态W后假定所有时刻等价。正交初始化只约束起点，训练后的坐标不保证始终独立；有限SDXL单图对照还同时改变训练步数，较低最小rank可换来更灵活但较差的概念保真，不能把该schedule当普遍最优。SVD/补偿、完整factor驻留、mask求值、适配与采样/质量回归都计费，少active坐标也须真实kernel支持才可能省算。概念、时刻或净质量失配时，保固定rank LoRA、较宽支集和完整采样验收，不由局部相似度批准任意内容无过拟合。<!-- source-family:SF-2025-ARXIV-2507-05964 -->

<a id="从学习适配器到生成适配器只有低维且可复用时才成立"></a>

## 从学习适配器到生成适配器：生成一次，能用几次

LoRA 通常把适配器当作逐任务优化的模型状态。也可以先训练一个生成器，让它读任务条件，一次给出一份适配器。新任务不必再跑梯度循环，却可能因为要一次预测许多参数而失准。任务变化能用少数自由度表示、产物能复用时，值得先试生成；维度高或序列长时，仍要与常规训练、直接保留上下文比较。

先要求质量过线，再算复用是否回本。把生成器训练的分摊、一次生成、校验和加载合为固定成本 `F`，同一份适配器用 `N` 次，每次成本 `c`；直接带上下文的每次成本为 `p`。在这组假设下，只有 `p>c` 且 `N>F/(p−c)` 才省。若基线也能缓存，必须按缓存后的费用重算。若改和逐任务梯度训练比，两者都只准备一次且上线成本相同，增加复用次数不会改变哪条准备路径更便宜。

[一组 enwik8 反例](https://arxiv.org/html/2608.21386v1)用冻结的 5M 字节级模型，从 512 字节生成 rank-4 适配器，预测后续连续文本。表 5 的每字符位数越低越好：生成适配器为 1.789，优于逐文档 Adam 调整的 2.557，却不及直接把这 512 字节放进窗口的 1.645。后两种比较回答了不同的问题：节省窗口可以有价值，但不能替代预测质量验收；高维也不意味着逐任务训练一定胜出。
<!-- source-family: arxiv:2608.21386v1; semantic-body-binding: emitted-specialist-operating-regime -->

因子生成器可以读取当前条件，而不只把固定 learned embedding 映成一份静态 adapter：共享hypernetwork以condition、层身份与扩散时刻产生低秩因子，使冻结base的有效权重随这三者改变。[TC-LoRA的受限深度条件分支](https://arxiv.org/html/2510.09561v1)因此把额外activation支路换成条件化权重生产；同一静态合并产物不能自动覆盖不同条件或时刻，零初始化也只保持训练起点，不保证适配后旧能力无损。生成网络、condition encoder、层/时刻编码、rank与基座须共同交付，少trainable参数不等完整峰值HBM或延迟更低。其局部depth-proxy对照未控制全部对方训练预算，亦不证明动态权重普遍比activation控制更有表达力，视频/其它条件未获同证。全部condition编码、因子生成/物化、适配训练、采样及独立质量回归均计费；条件、更新语义或净收益失配时，保留静态LoRA、已验ControlNet/原base与独立内容核验，不由较小adapter批准统一低成本或任意输入控制。

<!-- source-family:SF-2025-ARXIV-2510-09561 -->

条件身份还可以是一份供许多输入复用的函数规格，而不随每个输入或扩散时刻重新生成adapter：先把模糊spec重写为带示例的离散pseudo载荷，再由已训练compiler将spec与pseudo映成共享低秩基的组合系数，物化一份function-specific LoRA；后续各个输入读取同一冻结interpreter和该adapter。[受限program-as-weights分支](https://arxiv.org/html/2607.02512v1#S3)把编译单元从单请求条件提升到可缓存的函数资产，但部署仍给每个输入附加pseudo，既不是所有提示都消失，也不是新函数取得确定程序语义。应把spec/pseudo、compiler/mapper与低秩基、interpreter/tokenizer、rank及量化物化版本共同绑定，改规格或基座后不能静默沿用旧adapter；分别验每个函数的新输入、邻函数与原任务。小interpreter的驻留或单点token速度不免前置compiler训练/数据制备、规格重写、因子生成、序列化加载和每次pseudo上下文费用，需按实际复用次数核算摊销，图像条件也不能自动算一次编译。语义、切换或净预算不合时，保显式prompt、静态已验adapter或原base，不由一次成功编译批准精确函数、免费扩容和通用推理加速。
<!-- source-family:SF-2026-ARXIV-2607-02512 -->

条件化也可以只生成低秩增量的一侧，而不为每个条件各存或各生成完整的一对因子：让共享生成器读取条件身份与层身份，产出A，逐层B仍由所有条件共同训练，再以BA作用于冻结基座。这样把条件容量放在输入侧的低秩投影，把输出映射部分共享；[HyCoRA的受限分支](https://arxiv.org/html/2511.08017v1#Sx3)以角色为条件、辅以角色与响应表征的对比监督，比较了共享哪一侧及全部生成的配置。因子分责是参数化选择，不证明A只存独有语义、B只存共性，也不能由可视化聚类签发真实行为解耦；共享B仍会耦合各条件的更新与回归。

比较这一分支，应共同保存base、条件与层ID、生成器/共享因子、rank、缩放及辅助目标，并分别验已见条件、新条件与原有任务。原有限角色对照有单项反退，提示条件与ID条件也并非相同输入，较少trainable参数不等总训练、驻留或服务费用更低。所有生成器与主干前后向、辅助head、因子物化/加载、条件数据与独立行为回归都计费；条件身份、共享串扰或净质量—预算不合时，保留普通共享LoRA、独立条件adapter与显式提示，不由半数因子生成或更紧的cluster批准免费扩容、普遍泛化和可靠人格分离。

<!-- source-family:SF-2025-ARXIV-2511-08017 -->

条件适配还可以改变权重本身，而不只截取固定 adapter 的 rank。静态 adapter 便于 merge、缓存和固定 shape 执行；若不同输入需要不同模型与不同增量，一个分支先由 router 选择基座，再用共享该 router 特征的 hypernetwork，按同一输入生成所选基座的 LoRA 权重。此时输入相同的 routing prompt 同时决定 architecture 和参数 proposal，不能把它解释为只选 rank 的容量策略；router、基座、hypernetwork 和生成 adapter 应共同定义执行身份，这是由接口推得的验收要求。按基座分 bucket 后的批量矩阵乘可以组织这些不同增量，却仍支付路由、权重生成、packing 和 batch 碎片成本。[受限两组件实验](https://arxiv.org/html/2601.05903v1)支持这种联合选择，但价格模型是模拟而非生产账单，也不证明全局最优；新输入、生成权重或成本回归未通过时，保留固定 adapter、已有模型路由或静态 rank。
<!-- source-family:SF-2026-ARXIV-2601-05903 -->

条件生成器还可以直接读取指令的 token 结构，而不先将整句压成一个全局向量：为每个 layer/module 放置查询，与原指令共同经过双向 Transformer，再由各模块读出头生成低秩因子。[一组受限音频任务对照](https://arxiv.org/html/2610.34413v1#S3)用冻结骨干与输入 embedding、只训生成器，比较新组合任务中的 token 级条件、句向量生成与固定 adapter；扩大静态 rank 未自动恢复组合能力，部分原子任务或域内分数仍可反退。这里按指令生成的是整份 adapter，不是逐输出 token 的在线更新；生成器的条件也不替代模型实际读取音频。训练覆盖由特定语料的自动审计限定，单 seed 与候选集归一分数不证明任意未见任务泛化。完整生成器、权重物化、训练和双侧回归仍计费；指令与消费端不一致、支持或净收益不足时，保留静态 adapter、全局条件与原任务路径，不由较小目标 rank 或谱形变化批准更低总成本与可靠组合推理。<!-- source-family:SF-2026-ARXIV-2610-34413 -->

条件增量也可以只生成低秩空间里的中间映射，而不重建全部 adapter 因子。一条[受限双 encoder 分支](https://arxiv.org/html/2604.03314v1#S3.SS2)保留本模态的静态 LoRA，另让配对模态的 pooled/CLS features 经 hypernetwork 生成 r×r 矩阵 Φ，形成独立的 BΦA 增量；两流在 attention、output 与 FFN 的对应 stage 更新并交换当前特征。这样分别约束本模态适配和跨模态消费，但 pooled cue、层数配对与 feature revision 成为新接口，不保证两条路径免干扰。静态增量仍可 merge，依赖另一输入的 Φ 则须运行时计算，不能因低秩而热合入固定基座。有限 rank/参数匹配对照支持此分支，未证明所有模态、层或任务更好；hypernetwork、双流激活和同步增加内存、训练与推理费用。另一模态缺失、配对或质量失配时，保留独立 LoRA、固定融合与完整回归，不由少 trainable parameters 批准低延迟。<!-- source-family:SF-2026-ARXIV-2604-03314 -->

共享参数还可以先形成生成adapter的seed，而不只把同一组basis交给不同模块组合。一个受限分支由两组低秩因子形成共同矩阵，按目标配置取前缀，再用不同kernel与stride的转置卷积重建同shape的expert增量，最后由input-dependent gate选择和加权。此时可调对象包括seed、重建算子与router，seed的rank不自动成为物化权重的rank证明；kernel尺度也不拥有任务难度或语言语义真值。两因子随机而重建kernel零初始化能保持初始增量为零，却不自行保证router已经分化。<!-- source-family:SF-2026-ARXIV-2603-12577 -->

[EPT的有限对照](https://arxiv.org/html/2603.12577v1)支持这个参数共享/生成接口分支，不证明每项任务都更好、尺度独立因果或逐维更新频率已被精确补偿；本文不采用其未闭合的任务embedding注入与完整优化recipe。共享seed和轻kernel的trainable count应与重建/物化、路由、任务监督及模型选择总成本分账，input gate仍不能静态merge为一个固定增量。shape、共享方向或训练/部署质量不合算时，应保留静态共basis、独立LoRA experts、固定adapter及逐任务回归，而不是用少参数量批准普遍稳定或免费推理。<!-- source-family:SF-2026-ARXIV-2603-12577 -->

### Repository-conditioned Adapter 是派生索引，不是代码真值

稳定 repository 可以直接检索相关文件或为每个 repo 训练 adapter；前者保留可引用证据但增加每请求 Context，
后者降低在线 token 却会随 commit 变旧。当 repository 数量和 revision stream 同时增长，还可以从 snapshot/diff
生成 adapter：

```text
immutable repository snapshot + ordered diffs
→ versioned repository representation / recurrent update state
→ generated adapter bound to base revision
→ task evaluation and promotion
→ invalidate or regenerate after source revision
```

Repository 与 diff 始终拥有事实 authority；representation、recurrent state 和 adapter 都是可重建的派生状态。
它把 per-repo training 移到 hypernetwork/adapter compiler，却新增 source deletion、diff reorder、压缩遗失、
generator/base compatibility 和大规模 artifact refresh。RAG 在 source 频繁变化、需要引用或高风险审计时仍更合理；
固定人工训练 adapter 在少量稳定 repositories 上更易验证。Code2LoRA 的作者实验只覆盖其 1.5B Python
assertion-completion 合同，不能证明生成 adapter 能替代 source review 或跨语言迁移。

### 从 Specification 编译 Neural Program：把每次推理前移为版本化资产

Repository-conditioned adapter 仍以变化中的 source snapshot 为事实 authority；另一条分支面对的是相对稳定、
但很难用精确代码写出的自然语言 specification。每次请求都把 specification 和 input 交给大模型，能保留通用
解释能力，却把相同规则的解析成本、provider drift、privacy 与在线延迟重复支付。若规则的变化频率远低于调用
频率，可以把解析从 request path 前移到受治理的 compilation path：

```text
versioned natural-language specification
→ compiler produces pseudo-program / adapter or prefix artifact
→ behavioral evaluation under a pinned interpreter and base revision
→ sign, publish, cache and serve
→ revoke, recompile or roll back after specification / base change
```

这不是把 neural artifact 宣称为 deterministic code。它可能在模糊输入上比 regex 更有容错性，也可能静默偏离
原 specification；离线编译降低 per-call 成本，却新增 compiler drift、behavioral inspection、supply-chain identity
和不可解释 failure。可部署身份至少要绑定 specification、compiler、pseudo-program、base/interpreter、adapter、
quantization 和 runtime revision，并保存代表性输入、边界条件与拒绝行为形成的 behavioral signature。高风险规则、
频繁变化的 policy 或必须逐条解释的约束仍应保留显式程序与在线 evidence gate；远端模型调用在任务长尾且无法
预先冻结规则时也仍然合理。Program-as-Weights 的作者实验只证明其 FuzzyBench、指定 interpreter 与生成 artifact
合同中的可行性，不证明 neural program 具有代码等价性或跨任务普遍优于显式实现。

### Context 与 Query 生成的参数仍是派生状态

当适配对象是临时给定的 context 而非固定任务时，参数生成还需要说明如何把跨层表征变成 adapter。一条分支先用冻结基座和独立的 memory adapter 提取各层 memory tokens，再让参数生成器交替沿 token 与 layer 轴混合，把输出 reshape 成各目标层的低秩因子；生成 adapter 随后用于问题作答。这里省掉的是每份 context 的 test-time optimizer 循环，不是省掉 context 提取和参数生成两阶段，也不是与反向传播等价。context 仍是有来源与权限边界的输入，生成的 adapter 必须绑定 exact base、生成器版本与 context identity，不能自动升格为可信长期模型状态。<!-- source-family:SF-2026-ARXIV-2602-06358 -->

两阶段把 online 成本转到 memory 提取、参数生成、adapter 装载与后续复用，并依赖先前的生成器训练和合成 QA 数据；参数量或 FLOPs 估算不能替代实际 latency/SLO。受限 Qwen3-8B 实验中，ICL 的 QA F1 仍高于生成 adapter，多轮历史增长与长文也会退步，因此“无 test-time training”不是无成本或无质量损失。只有 context 与生成状态可校验、复用次数足够且 held-out 质量达标时才选择这条分支；否则保留 ICL/RAG、普通 SFT 或逐任务 LoRA，不将压缩 memory 视为 context 的无损替代。

Context adapter还可把一次document编码与每query写入分开：先冻结全长document KV，再让当前query和少量memory后缀读取它，由训练过的encoding LoRA及generator产生本题的answering LoRA；decoder不再读原文，却不等全文cache已经消失。[受限query-conditioned分支](https://arxiv.org/html/2610.24107v1#S4)将fact区分、target保留和回答形式分别校验，同文错query的update仍可比不用它更差，故adapter还须绑定query。多style监督、retention与writer共同付费，较紧凑参数state既不保证旧行为完全保留，也不普遍优于同bytes learnedKV；后者在普通独立作答反更准，长干扰下的优劣又受位置处理影响。全部teacher/训练、全cache、后缀attention、参数生成/加载及回归均计费，batchdecode吞吐优不替单请求prefill/latency或部署总peak。文档/问题变动、干扰或复用摊销不合时，保原文/ICL、可信KV与原adapter，不把移出decoder context签成无损或持续记忆治理。<!-- source-family:SF-2026-ARXIV-2610-24107 -->

生成的 context adapter 也可能先调使用强度，而不立即重训参数生成器。一条受限分支按各层低秩因子的范数乘积选择少量层并放大其中一因子；另一分支先用原模型短回答的词面不确定性决定本题是否增强。[必要 top/random/bottom 与强度对照](https://arxiv.org/html/2604.23750v1)只支持有限 parametric recall 的选择分支：范数大不认证知识正确，放大线性 LoRA 输出也不使整个网络 logit 随系数线性，原文 margin 恒等式不能证明只有幅度而无表示缺陷。层数/强度在本 benchmark 调节，组合事实、反直觉问题、多文档和改写仍可退步；query probe 增加约束外调用，不能当每文档一次摊销。Context 提取、参数生成、载入、probe 与回归全计费；内容来源、任务或强度失配时，保留未增强 adapter、ICL/RAG 或普通训练，不由 recall 提升批准事实或通用推理。<!-- source-family:SF-2026-ARXIV-2604-23750 -->

逐材料训练adapter时，写入位置也可由该材料的受限干预选择，而不固定覆盖全部层：冻结base，比较video与question-only条件下对齐问题token的hidden差，将这份差额逐层注入question-only计算，以已知校准答案的增益提出top-K写入层；再让text-only LoRA的表示变化对齐video-induced变化，并与合成QA/描述目标共同训练。这是视频特定的写入proposal，不是定位唯一知识层；cosine监督只保方向，teacher错误、层间作用和未覆盖细节仍可丢失。[有限对照](https://arxiv.org/html/2610.26910v1)支持位置/监督选择，但整体video-free问答仍有direct-video反退，不能称无损内化。视频读取、合成监督、干预扫描、teacher缓存、每video优化与adapter装载均计费，query无visual KV不等零长期状态或完整费用下降；材料变化、held-out质量或复用摊销不成立时，保原视频/可信摘要、ICL/RAG、固定位置LoRA与base回退，而不让参数记忆自行成为原始证据。<!-- source-family:SF-2026-ARXIV-2610-26910 -->

### 时间预测与适配程序选择

共享方向还可以跨时间，而不只跨同一checkpoint中的模块：让共同左右basis保持固定，把小core写成时间的函数，再用它提出尚未观测时段的低秩增量。这里时间是预测器的输入，未来域的质量仍是待验收对象；每个时刻的独立更新都低秩，不代表它们联合的行列支持仍落在同一个小basis内。采用这条分支须分别验证共享支持、时间预测horizon与突变切片，不能从已见时间的拟合推出任意未来漂移可外推。Matrix-exponential、RNN或MLP core各自增加模型与历史状态计算，固定basis参数较少也不等于完整训练/运行内存恒定或更快；[受限时序分类对照](https://arxiv.org/html/2602.11965v1)中训练与测试时间仍可高于普通适配。支持失配、突变或外推质量退步时，停止发布预测增量，保留最近已验收adapter、逐域独立LoRA或增量微调。<!-- source-family:SF-2026-ARXIV-2602-11965 -->

跨训练时间的低秩预测也可以读取实际优化轨迹，而不只以时间索引生成未来域的 adapter。一条受限 RLVR 分支先把各 checkpoint 的 LoRA 更新 merge 到同一基座坐标，分别形成相对基座的 global delta、相对前一 checkpoint 的 local delta，以及已观测的未来 checkpoint target；对每个矩阵 delta 保留 rank-one SVD，再训练非线性 predictor 预测未来增量并放大后加回当前权重。较大 rank-one 能量仅说明所测轨迹的一种近似，不证明完整更新只有一个方向；各时刻 SVD 坐标/符号、预测 horizon、零输出及外推幅度仍须定义，不能把因子的拟合当作唯一参数轨迹。<!-- source-family:SF-2026-ARXIV-2604-11446 -->

预测权重只是一份新参数 proposal，不重建跳过阶段的 optimizer state、采样人口或训练历史；外推后继续 RLVR 是再次真实训练，不能由“预测未来”获得同一训练过程的资格。[NExt v1 的有限数学对照](https://arxiv.org/html/2604.11446v1)在较少真实 steps 后仍有任务/模型反退，支持的是带后续训练的候选路径而非无损跳步；SVD、历史 checkpoint、predictor 训练及独立评价均付费，步骤数和ICER不是总服务费用。低秩近似、坐标对齐、外推后的行为或完整预算不成立时，保留最近已验收 adapter、原真实更新与较短预测 horizon，不用局部 rank-one 趋势签发普遍加速或自动发布。<!-- source-family:SF-2026-ARXIV-2604-11446 -->

### Episode Geometry 可以选择适配程序，但必须保留 Default

条件容量router选择的是部署时激活多少adapter方向；若新episode的监督目标、难度和probe特征各不相同，需要选择的可能是整个**适配程序**。固定LoRA设置省去了搜索，在任务同质时合理；逐episode穷举rank、目标层和更新配方则昂贵。一个离线amortization分支先在候选程序上执行完整适配，学习从冻结的episode特征预测多维adaptation geometry，再依声明utility选择允许程序。受测候选是早/中/晚深度层段的rank-16 LoRA，或全层rank-4 LoRA；深度区域不是训练时间阶段，full-stack也不是full-rank更新。它不生成任意优化器代码，也不是自然语言specification生成serving adapter。

这只是将未来选择成本前移，训练compiler时的穷举适配没有消失。Feature extractor、程序集合、目标utility、base revision与预测器必须共同版本化；域外family或换backbone后预测误差可能使其不如静态default。Adaptation compiler的[§3–11](https://arxiv.org/html/2609.37371v1)中Llama测试mean收益虽有正paired区间，leave-one-family-out低于global default，重新训练Gemma版也未优于global/objective defaults；episode-only模型已接近完整probe，不证明梯度特征普遍必要。Confidence-aware abstention是后续设计建议，而非已实现能力。新family、utility漂移或校准未过时，应回退经验证的静态程序或有预算的直接搜索，不把选择器升级为无条件跨模型compiler。<!-- source-family:SF-2026-ARXIV-2609-37371 -->

## 不写入静态权重时，适配面转移到哪里

生成低秩权重仍是在改变有效权重。另一类分支把可训练状态放到 side features、prompt、虚拟 K/V 或递推状态；它们与 LoRA 可以共存，但不能沿用静态权重增量的 merge 与零额外支路假设。

若适配对象是可重复消费的内容表示，还可让 base 完全不读取任务 adapter：先缓存冻结骨干所选深度的 hidden states，再让独立 side branch 沿这些深度递推，最后把旁路输出加到原 embedding，交给下游消费者。[一条受限深度适配分支](https://arxiv.org/html/2607.10909v1#S3)将旧旁路状态在小 stream 空间重排、与显式 identity carry 混合，再同当前 frozen hidden 融合；后续可学习 residual/MLP 继续细化。这份 stream 是特征坐标与 adapter depth，不是时间记忆；保留 carry 也不使整个分支成为恒等、信息无损或优化稳定。它与在 base 内写入低秩增量不同：固定 backbone 允许离线缓存，却额外保存多层特征、训练旁路与输出 consumer；只在内容、encoder/tokenizer、所选层与融合版本相容时复用。参数较少仍可能有更多 FLOPs 和更长 epoch，表示 cosine 较平滑也不证明原能力保真。全部预编码/缓存、routing 与旁路训练、物化和独立旧新任务回归均计费；支持、缓存身份或净质量费用失配时，保原 frozen embedding、较浅普通 side adapter 或已验 LoRA/full update，不由冻结骨干和局部排序收益批准免费在线适配、全信息保持与持续学习无忘。

<!-- source-family:SF-2026-ARXIV-2607-10909 -->

适配路径还可以与输入重建共用一个down bottleneck，却分别用两份up映回：一份产生任务增量，另一份在所选层重建原输入，再用冻结独立encoder的末层feature另作锚。[RMAdapter的受限分支](https://arxiv.org/html/2512.06811v1)把局部坐标与最终表示保持分开约束，不是用重建误差选择哪个旧adapter，也不由较小重建误差证明所有旧知识保留。共享瓶颈使两目标仍会相互影响，局部L2与末端L1应绑定实际层/归一、target更新权限及reference版本；未齐的bias/目标式不补唯一运行recipe。有限base/novel与域迁移平均改善仍有具体类/目标反退，独立支路也可接近共享结果、加层反而下降，不能把全部增益唯一归“共享即防忘”。全部冻结基座/参照前向、双up与重建/末层约束、训练选点和新旧类/域回归均费，小参数不免activation或推理工作。重建支持、任务质量或净预算失配时，保普通独立adapter/较浅约束、原CLIP表示及新旧任务校验，不由局部重建或少trainable参数批准通用无损、无遗忘和净速。

<!-- source-family:SF-2025-ARXIV-2512-06811 -->

### Prompt、像素输入与虚拟 K/V

低秩约束也可以作用于深层输入 prompt，而不是权重差额：视觉与文本 prompt 各分解为 `P=UV`，匹配 prompt 位置时共享 `U`，但分别保留适配不同 embedding 维度的 `V`。共享的是 token 位置系数，不是两模态已经处于同一坐标系；输入侧 prompt 仍占序列与 activation，不能像可合并的权重 LoRA 一样消去运行期开销。以 frozen zero-shot feature/logit 锚定，再减去类别 residual 的共同均值，可约束少样本 prompt 的漂移，但类别人口和锚定费用也是部署契约。有限消融中低秩单独反而略降，叠加 anchor/共享后的 harmonic mean 改善仍伴随部分 base accuracy 回落，rank 1 也不普遍最优；因此把低秩、锚定与 drift correction 分开核费，保留原 CLIP、完整 prompt 与权重适配的选择。<!-- source-family:SF-2026-ARXIV-2602-21397 -->

深层prompt还可以读取当次样本早层缓存，而不只在每层放一组独立可训练tokens：分别更新模态内private buffer，再将这些表示交给shared支路，后层继续消费两类state。[REP的受限分支](https://arxiv.org/html/2511.23070v1)因此保留跨depth的信息通道，不是跨episode重放真实sensor，也不能把placeholder或可见端初始化当作已恢复缺失输入。Private/shared只是参数与读口分责；所印signed inner product不保证正交或统计独立，concat与加法及初始化shape未唯一闭合，不补可执行配方。随机缺失率之和又不等每路完全outage或真实MNAR，应分别记录available-mask、初始可见输入、各层buffer与最终消费者，并验完整、各缺失模式和旧语义。更多buffer也会损质量；全部预训、缺失制备、MLP与逐层prompt/梯度、初始化搜索和独立回归均付费，少可训参数不等更少完整前向。可见性、状态支持或净质量失配时，保显式单模态/固定prompt、较短buffer与普通adapter，不由replay或shared名称批准真实补全和无损解耦。
<!-- source-family:SF-2025-ARXIV-2511-23070 -->

输入侧适配还可以为每个冻结expert保留一份prompt，而不只让同一主干共享一组tokens：先联合训练专家与各自的广播输入prompt，下游再只更新prompt和任务head。[一条受限图模型分支](https://arxiv.org/html/2511.03251v1)用当前batch的expert损失选择训练分支，推理却另以各expert预测entropy聚合，二者不是同一选择器；选topK之前仍可需要全部expert求值，冻结也不免梯度经主干回到prompt。Prompt方向不同不保证expert函数不同，尤其主干忽略prompt坐标时，输入正交也不能解除行为重合或负载偏斜；应分别核prompt几何、实际选择人口与独立任务质量，而不是由soft-orthogonal名称批准防collapse。基座/各expert与特征投影、prompt广播和head、训练评分/选择规则及部署聚合须共同保存；低entropy不是校准能力，分母为零等端点也需明确处理。原有限对照有单项质量反退、正则过强与专家过多的代价，少量trainable参数不代表相同总预算。联合预训、特征分解、全部前向/必要回传、prompt与head搜索及独立回归均付费；异质支持、分化或净预算失配时，保留共享prompt、普通adapter/full update与固定已验专家，不从更多分支签发严格表达力优势或通用迁移。

<!-- source-family:SF-2025-ARXIV-2511-03251 -->

显式输入侧适配也不必新增soft tokens：还可以冻结视觉与语言主干，只学习一份共享的像素padding、局部patch或整图overlay，在视觉编码之前与每张输入图组合，再让既定任务读出提供监督。[受限视觉prompt对照](https://arxiv.org/html/2509.03494v1)展示这一分支；不更新基座权重仍须让梯度通过冻结路径回到像素，较少可训练参数也不免主干、activation和反向费用。它改变了输入而不是产生可并入权重的LoRA增量，resize/crop、prompt区域/分辨率、clip与normalization顺序、文本模板和最终读出须随资产共同保存；局部logit比或人类分数拟合不认证像素细节无损、全任务偏好或校准概率。原图与加prompt输入、不同失真/数据来源及旧能力应分别验收，prompt制备、完整前反向、标签/调参和回归都计费；输入接口、细节质量或净费用失配时，保留原图/原读出、显式特征prompt、普通adapter或full update，不由一个小像素资产批准通用免费适配。
<!-- source-family:SF-2025-ARXIV-2509-03494 -->

固定soft tokens之外，还可以保持每层图像token shape不变，选择prompt怎样进入冻结block。令k为图像token数、m为prompt数、d为hidden width：在LN后/MSA前，add广播prompt摘要，affine提channel尺度/偏置，concat先并m+k再压回k，cross让image query读prompt memory；输出仍k×d，不是VPT保留加长序列。[一个受限搜索分支](https://arxiv.org/html/2606.26379v1)在内层训练prompt/operator、外层用heldout选择各层soft mixture，再argmax留单branch重新微调并回归。Soft阶段的质量/名义costprior不认证hard产物或真实runtime，concat/FiLM/crossprojection和head仍训练，四operator也不是completebasis或严格包含定理。应绑定LN/插位、mixer/shape、搜索与持出人口、soft/hard转换及选后artifact，分别验搜索费与部署费；MAE/部分任务反退保留，不由固定latency/param对照推出等搜索预算。Allbranch前反向/HVP、architecture/超参查询、hard再训与独立任务回归均计，持出支持/质量或预算不合时保固定fusion/普通prompt、原adapter或fullupdate，不用冻结base签免费适配。
<!-- source-family:SF-2026-ARXIV-2606-26379 -->

不改权重的适配还可以把每层 attention 的虚拟 K/V 作为可训练资产：训练后固定虚拟 keys/value 参数，由当前 query 读取它们，替代每次请求都带入真实示例的部分上下文作用。给定这一层的 Q/K/V，原 query self-attention 与示例读取可按各自 softmax 归一化质量拆开，但不能据此认定所有层或任务都等价；学习的低秩虚拟 K/V 仍增加 attention 读取和归一化开销，不能像权重 LoRA 一样直接 merge 消失。尤其把新增 value 初始化为零，只消除了新增 value 项；虚拟 keys 已改变分母，原 attention 项仍可能被缩放，因此零 value 不保证整个层不变。比如一个 query 原本只读到值为 6 的单个位置，新增一个同分数、值为 0 的可见位置，两者权重就各为一半，输出变成 3。这与本章开头把独立加法支路的 `B` 置零不同。基座、head/layout、虚拟 K/V、初始化与归一化规则须共同绑定适配版本，并分别验收初始输出及训练后的任务质量。有限对照中幻觉子指标也会反退，较少可训练参数不等于总训练或在线成本更低；质量、布局或请求预算不适配时，真实示例、显式 prompt 与可 merge 的权重 delta 仍是不同的合理分支。<!-- source-family:SF-2026-ARXIV-2603-12760 -->

虚拟K/V还可从一条已知source轨迹构造，而不只梯度训练：先白盒运行能产生目标输出的source，按head收集attention目标，再允许key/value prefix解耦，将value系数写成共享设计矩阵的线性系统，并以重复prefix增加其归一化质量。[受限attention-matching分支](https://arxiv.org/html/2610.24123v1#S3)要求目标可达、逐head矩阵可解及residual/位置兼容，不是自然文本prompt对任意输出或整份数据集的无条件控制。理论构造与数值key选择不同，attention任意近也不能省略greedy margin/tie验收；GQA共KV的堆叠系统和QKnorm又未自动继承原headwise定理。有限控制成功不代表新知识、跨query泛化或权限成立，较长目标/病态系统仍可失败。source生成/内态读取、逐head求解、重复KV/attention及质量回归都计费；rank、数值、context或目标保持失配时，保原prefix、可靠示例与已验LoRA/fullupdate，不从存在性或一次强制输出签发通用任务适配。<!-- source-family:SF-2026-ARXIV-2610-24123 -->

虚拟 prefix 的权重还可以不被 softmax 强制填满：保留原 self-attention 路径，另从当前输入为 prefix 生成 sigmoid 分数，仅在总分超过预算时归一，并用受校准统计条件的门丢掉不适用项；另一低秩 adapter 消费未归一原分数之和超过基准的正部，以分开记忆检索与任务适配两种消费者。[DPW 的有限持续分类对照](https://arxiv.org/html/2604.18075v1)支持这种受限双路接口，但 prefix 总权重不超过一，不等于另一 consumer 或整层/整网增量都有同样硬界。冻结共享 adapter basis 可限制跨任务被改写的资产，SVD 初始化和 Gaussian 路由仍只是候选，不证明新子空间、校准 task posterior 或无遗忘；有 task ID 与无 task ID 协议也须分验。统计、prefix 池、额外 attention、basis/SVD、adapter 与选择费用都在，零权重不自动使 dense FLOPs 消失；任务路由、共享 basis 或旧能力回归时，保留原 CLIP/固定 prefix、普通 adapter 和逐任务独立验收，不由局部 drift bound 批准任意持续适配。<!-- source-family:SF-2026-ARXIV-2604-18075 -->

适配也可以不写入基座线性层的低秩delta，而从输入特征另外构造小型记忆，再只在若干层开放cross-attention消费它。原始token与learned prompt可以共同参与feature-space邻域图，边差/中心特征经小网络汇聚成memory；主encoder作为query，memory提供key/value。这里的prompt邻接不是新物理位置，embedding邻近也不等原坐标邻近；tokenizer、prompt、记忆生产器、注入层与任务head分别属于更新身份，冻结主encoder并不意味着所有基座入口都冻结。

[GFT的受限点云适配](https://arxiv.org/html/2511.10799v1#S3.SS2)采用这种结构化输入支路，稀疏注入可以减少适配参数，却不能像已合并的权重delta那样自动消去部署支路。更大邻域会在参数数不变时增加KNN/临时特征与执行费，更多prompt、图深度或注入层也不保证更好质量；分类均值与分割best-of-seeds又需分开。应绑定tokenizer/特征坐标、邻域与prompt、memory/注入和head，并独立回归任务与原能力。全部特征构造、主encoder/反向状态、支路与搜索/择优都付费；支持、质量或实际费用不足时，保普通冻结特征读出、已验LoRA/固定prompt或可负担的full fine-tuning，不由少trainable参数或局部accuracy批准零推理代价与普遍泛化。<!-- source-family:SF-2025-ARXIV-2511-10799 -->

### Recurrent Launch State：权重与 Prompt 之外的第三个适配面

LoRA 改变 weight delta，prefix/prompt 改变显式输入；带 recurrent state 的模型还可能允许冻结权重，仅学习每层
初始 state `S0`，在每次 request/sequence 启动时注入。它避免逐 token adapter matmul，却把适配资产变成与
recurrent layout 强绑定的 launch state：

```text
base model revision + recurrent-state schema
→ task-specific S0 + scaling/config
→ initialize recurrent layers
→ ordinary token recurrence
```

Trainer 拥有 S0 tensor、base identity、layer mapping 与训练数据；serving runtime 拥有加载、tenant routing、
batch compatibility、reset 和 eviction。Model revision 或 state layout 变化会让旧 S0 静默失效；跨 tenant 混用
则是状态污染。LoRA 在通用 Transformer、需要更大 function update 或需 merge 成独立 checkpoint 时仍然合理；
需要人可读、无需训练又能快速切换时，可以保留自然语言 prompt。可学习的 soft prompt 或 prefix 切换也方便，但其训练和推理时的读入成本不能免去。

S0 Tuning 为这一 adaptation surface 提供 Experimental 证据，但 paper/model-card 的层数、hardware 与 base identity
存在冲突，因此只沉淀接口和 lifecycle，不保留性能外推。

固定的 request 初始 `S0` 不是所有状态化适配的上限：另一条 attached 路径让 shadow state 沿基座层深演进。进入第 `l` 层时，先以该层输入的 base hidden `h^(l-1)` 与已有 shadow state `s^(l-1)` 构造差分，经该层瓶颈注入 base layer 得到 `h^l`；随后再利用新的 base hidden 更新 `s^l`，供下一层使用。训练学到的不仅是一个可加载的初态，还包括 shadow 权重、逐层耦合接口和更新规则；这些资产须绑定 base revision、层映射与 state schema，并由 Serving 定义 request reset 和隔离。它不是可直接并入固定 `ΔW` 的普通 LoRA，也不意味着 shadow 的所有投影、门控和更新权重在各层共享。

这条路径以逐层 shadow 执行、状态驻留和耦合版本管理换取另一种适配容量；把 shadow detach 成独立预测器是另一份模型资产，不会自动复现读取 base hidden 的 attached 函数。受测 detach 质量明显退步，attached 也并非所有任务胜过 LoRA/DoRA；较少的可训练参数不能推出较低总训练或在线成本。状态 layout、base hidden 接口或质量回归不成立时，固定 `S0`、显式 LoRA/adapter 与可 merge 的权重 delta 仍各有合理位置，不能因为名字都叫“轻量适配”而混同发布与回滚合同。

<!-- source-family:SF-2026-ARXIV-2604-19254 -->

适配器的模块类型还可以改变沿token序列保存的状态，而不只决定在哪层更新：冻结attention基座，在MLP残差旁另加输入投影、时间不变对角递推和读出，再由层级scalar gate注入。这里的LoRA仍可读取已有上下文的hidden，差别只是静态权重增量自身不另持token递推状态；新支路既不同于调基座SSM参数，也不同于只调request初态或沿深度演进的shadow state。[HRM的受限证据](https://arxiv.org/html/2606.26290v1#S4)允许比较这两种适配面：固定线性支路可用因果卷积/FFT处理完整序列，却不能因此把整模称LTI或把跨token函数merge成同一静态权重。训练后经验Hankel约化只提出支路压缩，校准、阈值与对角执行的衔接未闭，不授全模型质量或经典误差证书。有限DFA/语言任务结果不覆盖近chance的parity；NarrativeQA正文/表值与截断口径冲突、gate接近关闭，且机制和注入位同时变化，不证明位置单独因果或全面优于LoRA。M2/MPS三长度epoch计时也不等GPU、decode或端到端等价。完整基座前反向、校准/约化、FFT临时量、递推状态及选参回归均付费，部署还需定义状态reset/隔离；质量、状态接口或总费不合时，保普通LoRA、独立adapter或full update，不由少参数和状态名称批准通用记忆收益。
<!-- source-family:SF-2026-ARXIV-2606-26290 -->

若backbone的能力还依赖递推状态，适配目标不必只选输出投影。一条[受限3D点云Mamba分支](https://arxiv.org/html/2605.03438v1)由当前token、上一hidden与序列化order生成经稀疏门控的`u_t`，用`U diag(u_t) V`调制A/B/C/Δ，再进入离散递推；它改变的是状态转移和读写算子，不是冻结Transformer外再加一个Mamba adapter。输入/状态条件使增量不能静态merge，低rank也不控制算子范数；其hidden偏差界另要求冻结转移收缩、扰动及输入/hidden已满足有界条件，不能反过来证明自动稳定。双序列化一致性只是软正则，不授任意排列不变。分类约5%可训参数不推广到分割，S3DIS泛化仍有退步，Zigzag的GFLOPs也由3.1增至4.5；门控、双视图训练和原递推前向均计费。状态/顺序、稳定性或总预算不合适时，保留普通projection适配、固定adapter或充分回归的全量更新，不由少参数量批准预训练动力学已保真。<!-- source-family:SF-2026-ARXIV-2605-03438 -->

若把低秩分支接到新的attention组合，比较对象就不再只是同一算子的更新rank：两路attention相减、再归一会改变冻结基座原有的计算函数。[DiffLoRA的受限迁移对照](https://arxiv.org/html/2507.23588v1)在可训练参数匹配时仍出现局部coding改善与其他任务、RAG生成退步；multiple-choice准确率保住，也不代表开放生成仍可用。原生新架构的收益不能自动授给事后插入预训练模型的近似适配，GroupNorm或数据是可能解释而非已隔离原因。应分别验原任务、长上下文和实际生成，计入额外attention/归一、适配训练与回归；计算函数或质量不兼容时，保普通加法LoRA、原attention与匹配参数预算的基线，不由“去噪”名称批准普遍增益。<!-- source-family:SF-2025-ARXIV-2507-23588 -->

## 从可训练状态预算走到完整 Step 预算

基础显存账已经说明冻结不免前反向。进一步优化时，先定位当前峰值是 optimizer、activation、logits、临时量还是基座驻留，再决定采用投影、重算、offload 或改变计算路径；这些办法并不都保持同一个训练函数。

可训练权重的shape与optimizer保存的坐标也可分开：保留部分full-rank权重可写，却把其梯度压入周期更新的低维basis，在小坐标维护Adam状态后再lift回原权重；另一路LoRA更新再受历史task子空间限制。[受限持续适配研究](https://arxiv.org/html/2507.02503v1#S3)以一阶moment/SVD提出历史方向并裁剪容量，不让参数正交、梯度正交与真实旧任务保持互相替代。打印空间映射与moment运输未闭时，只采用这份接口分责，不补完整执行recipe或exact梯度保证；历史moment也不是真实任务总体最优方向。应共同保存可训层、basis/刷新时钟、moment及任务身份，分验plasticity、遗忘和实际step费用；裁剪旧方向可能放弃保护，负BWT仍是遗忘。全部dense前反向、SVD/投影、状态切换与新旧任务回归均计费，FLOPs口径不齐或局部墙钟近同不能签巨量净省。空间、数值或预算不合时，保普通LoRA、已验full update与可信replay/旧任务回归，不由低rankstate批准无遗忘和普遍提速。<!-- source-family:SF-2025-ARXIV-2507-02503 -->

内存能放下还不等于执行高效。固定形状、分层内存的设备上，可将 forward、backward 与 optimizer update 表达成完整静态图，联合考虑 tensor 生存期、kernel tile 和搬运，而不只压缩可训练权重。低秩因子仍是实际矩阵运算；这条编译分支增加图构造、调度和平台适配成本，动态形状或更新策略改变后需重新验证。<!-- source-family:SF-2026-ARXIV-2603-09511 -->

[端侧模拟对照](https://arxiv.org/html/2603.09511v1#S6)显示：小矩阵利用率和额外搬运可使加速后的 LoRA 略慢于同层全量微调。该结果限于小型视觉 Transformer，不证明 LLM 或真实硅片的收益；质量实验与单步性能实验的 batch 也不同。因而容量、端到端 step 时间与质量分别验收；调度不适配或费用不能摊销时，保留普通运行时及经验证的全量/低秩训练选择，不用参数比例代替实测。<!-- source-family:SF-2026-ARXIV-2603-09511 -->

真实手机还会把单步可行性变成持续热与电量预算：冻结低位基座仍要计算 input gradient，forward格式可用不保证反向 tile、bounds 与实际 dispatch 正确；[单台 iPhone 的持续训练测量](https://arxiv.org/html/2610.06325v1)将冷启动、完整训练与热状态分账，冷步166 token/s不代表长run的83–89，所试 pause/burst反而减少每小时更新。能耗来自电量档位减idle估算，满电987 records仍未完成，不授任意history一电池训练。七任务多在server评价，手机仅复核movie-tagging，近平均分与7.8%逐题不同并存，非输出等价。Runtime正确性、持续训练、充电/前台资源与手机质量均计费；热、完整预算或任务未过时保留检索、较浅adapter或普通runtime，不由能运行与单步峰值批准端侧训练收益或隐私保证。<!-- source-family:SF-2026-ARXIV-2610-06325 -->

持续预算之外，还要问推理用的 resident 权重能否被反向正确复用。[手机 NPU 的一阶 LoRA 分支](https://arxiv.org/html/2610.24816v1#S4)由 CPU 持有 autograd、adapter 与 optimizer，NPU 只接冻结 projection 的 forward 和 input-gradient 乘法；量化路径用同一 forward dequantizer 恢复 resident tiles，再通过交换矩阵乘操作数的端口和结果转置实现反向，不另量化一份转置权重。因此它与本节稍后双布局再量化的近似反向是不同选择；同一 effective weight 仍不等于高精度梯度或质量无损。作者按梯度敏感度将受测 hybrid 的整类 recurrent 投影保 FP16，较小不支持路径回浮点 CPU；row-range 缩放与有界重试只覆盖所测数值范围，不能用 finite 输出代替正确性。CPU 的 adapter 梯度与 NPU 结果合流，全部 microbatch 结束且无请求在途后才提交 update，未提交工作才可重做。Kernel/planner、shape 和 precision 验证、共享内存/同步、重试与 CPU 融合均计费，trainer 内存与 resident service 分账；无 cooler 的 paced 实测只有 46 steps，不是完整 nightly 保证，9B 只验证驻留也不等完成训练。热、电量、梯度或完整质量未过时，回浮点 CPU、原 GPU/BF16 或检索/较短适配，不由推理 backend 能运行批准端侧训练、安全或隐私收益。<!-- source-family:SF-2026-ARXIV-2610-24816 -->

低秩分支的小矩阵与反复量化也会成为step瓶颈，可以尝试改变权重和更新接口，而不只换低bit GEMM：固定输入侧A，将它与主矩阵一起打包，使一次较大乘法同时得到主输出与低秩激活；反向只形成输出侧方向的梯度，以proxy维护更新，再选择部分行把对应低秩增量写入FP8主权重。[受限融合分支](https://arxiv.org/html/2510.24061v1#S5)不再是冻结原base、永久外挂一份普通LoRA的精确重排；写入会改变每任务基座，输入梯度和激活驻留也没有消失。应共同保存固定A/初始化、实际主权重、量化scale/舍入、proxy与optimizer、行选择和写回代次，不能仍将产物解释成可随意挂回旧base的小adapter。

只写选定行会延后其他方向，quantization与proxy累计又改变数值轨迹；原SVD正负方向、scale位置、学习率及buffer累计/reset/重标规则未闭时，不补完整执行recipe、无偏误差反馈或普通LoRA等价。3.02倍使用QLoRA分母，对FP16约1.60、TorchAO约1.22，不能错绑更慢参照；MMLU/commonsense及固定A仍有局部退步，少step时间不授等质量普遍省费。全部初始化/量化、大乘法/输入反传、proxy/toprows/写回、每任务完整资产和质量/导出回归均计费，6040用户的云时长/美元只是外推而非实训并发账单。方向、scale、行支持或净质量不合时，保普通FP16/fixedA LoRA、已验QLoRA、更多行或高精度master/独立adapter，不由FP8或少参数批准无损更新与生产就绪。

<!-- source-family:SF-2025-ARXIV-2510-24061 -->

本段和下一段改用行向量，`W0、A、B` 分别表示章首对应矩阵的转置。在保持原 LoRA 函数 `y=xW0+s·xAB` 时，也可用重算换驻留：反向从同一 checkpoint 输入重新形成 `h=xA`，再计算因子和输入梯度，不必跨层保存全部低秩中间态。冻结 W0 仍须向上游传 `gW0ᵀ`；必须先用该 forward 的旧 A/B 完成 dA、dB 和 dx，再提交参数更新，否则逐层立即 step 会改变上游所见梯度。[MeSP 的受限机制](https://arxiv.org/html/2602.13069v1)还要求重放的 RNG、dropout、量化与参数版本匹配，手工公式不能认证任意框架/optimizer 等价。MLX/Apple Silicon 的进程 footprint 与 GPU allocator 峰值分开，store-vs-recompute 对照同时增加时间，完整 cache clear、同步与反向重放照计；重放身份无法保持或墙钟预算更紧时，保留普通 autograd checkpoint、存 h 或已验收 LoRA，不把少驻留写成免费反向。 <!-- source-family:SF-2026-ARXIV-2602-13069 -->

同一个低秩更新还可以按训练张量的形状选择计算图。沿用上段的行向量记法，令 `X` 以每行存一个 token 的输入表示。`XW0+s(XA)B` 可以先算低秩激活，也可以先形成 `W0+sAB` 再与 `X` 相乘；后一条会物化与基座同形状的临时矩阵，并不改变冻结基座或独立保存适配器的语义。反向的矩阵链也可换结合顺序，并选择不把 `XA` 从前向保留到反向。要一起看批内 token 数、输入输出宽度、rank、精度与实际算子；较少乘加不保证更短墙钟。[RunLoRA v1 的有限对照](https://arxiv.org/pdf/2312.03415v1#page=4)只计受测配置的前反向，在单张 A100 80 GB、bf16 上的最大时间和内存改善来自不同配置，不是完整训练步或收敛对照。比较时应计入宽临时量、保存与重算，并用相同参数版本核对输出、输入梯度和因子梯度，允许舍入差异。若形状、数值或整步测量不合，保留原分支和普通 autograd，不把换图当成推理合并或普遍加速。 <!-- source-family:SF-2023-ARXIV-2312-03415 -->

若冻结基座已经剪枝，常规低秩增量可能在原先为零的位置写入非零值。将增量限制在原非零支集，可以保住前向和导出权重的稀疏约束，却会在训练中物化掩码和合成权重。沿用上面的重算思路，可以只为本层保留输入激活，在反向重建同版本的合成权重计算输入梯度；掩码与宽矩阵缩短了驻留时间，并没有从计算中消失。[另一项稀疏适配对照](https://arxiv.org/html/2501.08582v1#S2.SS3)还在计算两个低秩因子的梯度时省略掩码，再调换乘法结合顺序以避开宽的权重梯度。这第二步不再只是精确重算，而是用近似梯度换训练成本。

因此要分开验证前向是否保住稀疏模式、适配后的任务质量，以及峰值内存与完整训练步时间。论文的 Llama 受限对照并非各任务都更好，且改变了因子初始化；不能把所有质量差异归给省略掩码，也不能由导出的 2:4 模式保证运行时使用更快的稀疏 kernel。若要求精确梯度，保留因子反向的掩码，仍可单独采用重算；若并无交付稀疏权重的约束，普通 LoRA 无需承担这个支集限制。<!-- source-family:SF-2025-ARXIV-2501-08582 -->

若单靠重算仍放不下冻结基座和反向checkpoint，还可把两者的驻留分别移到存储层：[一种容量优先分支](https://arxiv.org/html/2510.03425v1#S3)将压缩的冻结base按块映射、计算前懒加载/解压，前向checkpoint也文件映射，反向再按块消费compiled VJP，LoRA因子与梯度仍驻留。这保留input-gradient路径，既不是零阶估计，也不自动等于未量化原模型的梯度；前向输入、checkpoint和参数版本须与反向绑定，原算法输入/输出索引说明未合处不能补成已验配方。Mmap不使页缓存、文件量、临时解压或反向工作消失，一般放置/同步仍见第39章。量化/编译、取页/读写、重算、optimizer及质量验证都付费；手机单步可运行、每步时间和到目标质量的总费须分验，不能把服务器收敛步数乘手机计时，或把局部进程footprint当全设备上界。存储带宽、数值/质量或持续资源不合时，保留resident基座、普通checkpoint/已验重算或较短适配，不由更小working set批准净加速与后台训练。<!-- source-family:SF-2025-ARXIV-2510-03425 -->

基座与反向checkpoint下沉后，峰值还可能转移到输出head的序列×词表logits，继续压adapter未必解决它。这里有两种不同的缩减：保持相同目标mask与归约，只为有loss的位置形成logits，可跳过无监督位置的head计算而不删除backbone context；按训练target的embedding近邻构造词表子集、再在子集上归一softmax，则已改变SFT目标，不是原全词表梯度的无偏替代。[受限峰值对照](https://arxiv.org/html/2606.19528v1#S4)将二者和offload/rematerialization组合，显示瓶颈随位置比例和有效词表变化；sequence内近邻union会随长度/标签变大，不能把每token的K当整步词表上界。预制邻居表、union/读取、decoder重算和独立全词表评价均付费，更紧子集会损害XSum/SQuAD质量；较低训练loss不验收输出。A100的FP32单步峰值与一台未具名手机相对短输入baseline的测量，只支持受限可行性，不授同长度净速、全设备RAM或持续训练保证。目标支持、质量或总预算不合时，保全词表/经验证的分块CE、精确位置跳算与普通checkpoint，不由小LoRA或更小peak批准无损训练。<!-- source-family:SF-2026-ARXIV-2606-19528 -->

若设备首先撞上随序列长度增长的 adapter 激活，而非 trainable weights，降低 rank 仍可能保留每层 `[B,S,R]` 的 token-parallel 中间态。一个条件分支先把 `[B,S,H]` 输入沿序列汇聚为 `[B,H]`，再在低秩空间做可训练调制，最后把残差接回原路径；梯度密集的 adapter 中间态因而从 `O(BSRL)` 指向 `O(BRL)`。这改变的是 adapter 的更新接口与激活形状，不是让冻结基座的 `O(BSHL)` 激活、前向计算或整次训练峰值摆脱长度 `S`。<!-- source-family:SF-2026-ARXIV-2604-22783 -->

汇聚本身也成为选择：固定的均值加末 token 路径较省状态，按内容加权的路径支付额外参数和计算；两者都可能失去需逐 token 更新的词面细节。作者受测最高 8B 模型、GPU/CPU/树莓派的内存结果只支持其配置下的 adapter 活化预算，并有更大可训练参数与部分质量退步，不能把摘要平均节省率写成任意长度的总训练显存上界。若任务依赖精确位置/词面适配，或 pooling 与 base activation 共同使峰值不降，普通 LoRA、checkpointing 或缩短但语义完整的样本仍更合理；此分支与前面建立的显存分项计量共存，而不替代它。

若目标是减少大批量继续预训练的执行量，仅冻结参数还不够；另一条受限分支把原模型首尾层连同 embedding/head 摘出，组成独立浅训练函数，训后替换回原深模型，再以全模型微调完成兼容性 alignment。摘除中间层改变了上下文计算函数，因此装回不等于恢复可用行为，也不说明首尾层天然拥有某种语言知识；[必要方法与反侧](https://arxiv.org/html/2601.03648v1)中不做 alignment 会退步。bulk-stage 的较少 forward、额外 alignment、chat-vector/SFT、整条流程峰值显存与最终质量必须分别计量，按9+1GB分阶段也不保证跨 tokenizer 的 token/compute 严格相同。重接或质量不稳定、完整 alignment 吞掉预算时，继续使用原模型 LoRA 或全量微调，不把阶段速度宣称为无损的全流程收益。<!-- source-family:SF-2026-ARXIV-2601-03648 -->

可训练状态的预算还可以限制每一步的活动坐标，而不限制整段适配最终累积的更新：直接更新原权重的一小组row/column，每隔若干steps移动mask，过去离开活动面的增量仍留在模型中继续前向。[SliceFine的受限分支](https://arxiv.org/html/2510.08513v1#S3)因此不同于固定低秩adapter或将其余权重剪成零；单步切片的秩/参数数也不约束全部已访问坐标之和的rank。应共同保存基座、已累积dense权重、活动mask/顺序/切换时钟与optimizer状态迁移规则，不能只交付最后一片；重访坐标的momentum和weight decay是否更新未闭时，不补可执行recipe。权重谱能量相近不保证各片有非零任务梯度，表示PCA也不等全部可训参数的NTK，不能由此授任何slice必胜或匹配full fine-tuning。较频繁切换、过大rank和部分任务可反退，选择更多位置仍增加覆盖/调参压力。全部dense前向/输入反向、mask操作、状态切换、训练与独立新旧任务回归均费，少活动optimizer状态不等整层O(dr)执行。支集、状态恢复或质量/净费不合时，保固定更新面、普通LoRA或完整微调，不由零新增参数和局部低秩批准无损、全局最优或净加速。

<!-- source-family:SF-2025-ARXIV-2510-08513 -->

### 低秩更新与轮流更新原参数层是不同的预算分支

低秩参数化让每一步都在小增量空间更新，adapter 也容易独立存储；如果任务需要更自由的原参数更新，另一条路线是每个周期只选择少数原模型层、暂时冻结其余层。选择还可以随训练变化：先用不提交参数更新的 probing 收集每层 gradient RMS，再按其温度化概率抽样，周期性用已激活层的新统计刷新概率。它改变的是每段训练的可更新层集合，而不是给所有层设置动态 learning rate，也不保证有限训练访问到完整全量更新轨迹。冻结层的统计会陈旧，gradient norm 又只是局部优化代理；探索概率、采样周期和层间梯度耦合因此仍须与目标质量共同验收。<!-- source-family:SF-2026-ARXIV-2604-07808 -->

轮换不让全模型可能用到的 optimizer 历史消失：一种实现把这些状态留在 CPU，仅让当前正在提交更新的层状态驻留 GPU，逐层预取和搬回。它减少 GPU working set，却支付 host memory、传输、probing 与控制状态成本；第 39 章继续负责实际 offload 生命周期。[GRASS 的受限比较](https://arxiv.org/html/2604.07808v1)支持这一组合在 1B～7B、算术及常识微调中的可行性，不能推出普遍优于全量微调。其 overlap 的 1.08 倍只相对自身未重叠版本、LLaMA2-7B/batch4/长度1024；不是对全量训练的统一加速。任务增量可由低秩空间表达、独立 adapter 发布重要或抽样统计不稳时，LoRA 仍更清晰；容量与质量允许时，全量更新也仍是必要对照。

周期性轮换与单向冻结是两种更新生命周期：另一条[受限梯度早停分支](https://arxiv.org/html/2509.01842v1)先保留warmup，再按每个projection，或其对应LoRA因子对的联合梯度L1量与阈值决定是否停止该块更新，冻结的路径仍须把输入梯度传回上游。小梯度只是当前batch/尺度下的proxy，其他块继续变化后它可以重新变大，不能把冻结时刻的低值签成永久收敛；减小learning rate也不使真实梯度必然消失。没有patience或解冻的静态退出会放大早冻风险，LoRA因子换基与矩阵尺寸还会改变绝对阈值，须独立验最终任务与能力回归。少更新不等省掉全部反传或验证，有限配置还有比原LoRA更慢的结果；梯度监控、阈值搜索、optimizer状态与所有训练/评价均计费。proxy、预算或质量不稳时，保留周期重评/重新激活、常规validation early stopping或固定更新集合，不让冻结统计替真实停止与发布许可。

<!-- source-family:SF-2025-ARXIV-2509-01842 -->

### High-rank Adapter 的瓶颈可能来自 Intermediate，而不是参数本身

回到章首的列向量记法。普通 LoRA 可先算 `Ax` 再算 `B(Ax)`，不必物化 `B @ A`。即使 rank 很低，
直接物化的结果也始终有 `d_out × d_in` 个数。这种写法简单，兼容成熟 autograd；但 rank 提高、目标层增多，
再叠加 checkpoint 重算时，反复读写宽临时量可能比因子本身更早撞上流量或显存上限。

为什么有时还要知道整个合成权重的性质？例如 DoRA 要把每一行的方向和幅度分开处理，需要合成后的行范数。设 `w,b` 是 `W_0,B` 的对应行。展开内积：

```text
||w + s b A||² = ||w||² + 2s b (A wᵀ) + s² b (A Aᵀ) bᵀ
```

这样只用分块读基座，累计行平方和、`W_0 Aᵀ` 与 Gram 矩阵 `A Aᵀ`。后两项共 `d_out × r + r²` 个数，便于融合合成、范数计算与反向算子，却不能当作实际峰值。[受测实现](https://arxiv.org/html/2603.22276v1)的分块仍有 FP32 工作区，而且按停止梯度的范数做归一化；若原训练对范数也求导，前向恒等式不足以证明两条反传一致。普通 LoRA 没有这笔行归一化成本。

Runtime 需要按 training mode、shape crossover、precision、backend capability 与 compatibility guard 选择
fused backward、fused forward 或 eager fallback。这个 dispatch 是 checkpoint/runtime contract 的一部分，
不能隐藏成“同一个 kernel 在所有形状都更快”。Fused path 会带来数值非 bitwise identical、backend
portability、FSDP/DTensor full-weight assumption 与 embedding compatibility 等新边界；小 tensor 或非 CUDA
环境仍应保留 eager 实现。高 rank 的可执行性改善，也不证明高 rank 对所有任务更优。

### 量化误差、反向精度与动态噪声分别出账

基座量化还可以提前考虑后续adapter能修哪些误差，而不只最小化总重构量：在校准activation空间把误差分成低rank可补部分与其正交残差，交替选择子空间和量化权重，再以covariance-aware低rank补偿初始化adapter。[ProjQ的受限机制](https://arxiv.org/html/2606.00494v1#S5)只在taskshift低rank、容量充足及误差谱假设下给出分离策略的上界比较，不证明实际LoRA塑性严格更大或任意训练单调；部分数学任务和额外迭代仍反退。投影rank、adapterrank、校准X与量化布局须共同保存，SVD/量化迭代、全部适配与驻留均计费；容量/分布或质量失配时，保普通PTQ/QLoRA、更高精度或较宽adapter，不由较小残差批准能力保持。<!-- source-family:SF-2026-ARXIV-2606-00494 -->

如果不同权重矩阵在同一量化档位上的误差代价不同，统一位宽虽然易于部署，却未必最善用同一存储预算。[LQ-LoRA](https://arxiv.org/html/2311.12023v1#S3.SS2)在训练前用「量化分量＋固定 rank 的低秩分量」重构权重，离线为每个矩阵选择位宽、分组大小和 scale 编码，训练时冻结量化分量。搜索约束管的是量化分量及其 scale 元数据，不包含 adapter，也不是峰值显存或最终文件大小的上限。交付时应按照实际编码另计低秩因子和未量化部分，再验证任务质量、显存与 runtime 是否能高效消费不同配置。重构误差也只是代理：论文的同档 RoBERTa-Large 对照中，Fisher 加权没有改善该点的 GLUE 结果。分解、搜索和校准都要计费；格式支持或质量不满足时，保留已验证的统一格式、较高精度基座或原 adapter。<!-- source-family:SF-2023-ARXIV-2311-12023 -->

量化基座还可能同时改变rollout探索，而不只是压低存储：冻结低位base并训练LoRA时，静态量化误差是一份固定扰动；另在RMSNorm scale注入随阶段变化的噪声，才形成动态行为分布。[QeRL的受限方法](https://arxiv.org/html/2510.11696v1#S3)中的噪声通过共享输入产生相关的乘性权重扰动，不是各矩阵独立加Gaussian，也不由entropy升高证明唯一探索因果或无偏策略更新。Base量化布局、adapter、noise law/时钟和真实rollout概率应共同绑定；这是消费资格要求，原文层名与附录映射未闭处不补成全层recipe。部分任务加噪会反退，单H100短程小batch计时不能拼成长回答或全部8卡训练的净加速，NVFP4名称也不认证H100原生FP4算术。校准、全部rollout/噪声求值、LoRA更新与独立质量回归均费；数值、探索或净预算失配时，保留无动态噪声的QLoRA、较高精度与原已验采样，不由低位存储批准免费探索和全尺度稳定。

<!-- source-family:SF-2025-ARXIV-2510-11696 -->

若希望进一步压低激活驻留，就要区分“计算时用什么精度”“跨反向保存什么”“如何重建”。[一条受限的低位 LoRA 训练分支](https://arxiv.org/html/2610.25048v1#S3)让冻结 projection 的 forward/input-gradient 使用 NVFP4 操作数，adapter 仍用 BF16；RMSNorm 保存量化输出及高精度 inverse-RMS，在 norm scale 逐元素非零时，反向近似重建所需输入，gate/up 非线性则先以较高精度计算、只为反向保存低位副本。省下的不是所有激活，更不是无损地把整个 step 变成 4-bit。forward 与 backward 沿不同 reduction 维分组，需从反量化权重转置、再量化并缓存另一布局；两次重建可不同，因而反向还有独立的近似误差，不能只登记一个 storage dtype。校准人口、双布局/scales、kernel 融合、adapter 及高精度残留均计费；有限任务中有质量反退，文本校准也不能默认代表图像条件。所测 BF16 加 checkpointing 甚至可比不用 checkpointing 的本分支更省峰值而较慢，两者还可组合；原文 step 时间未含离线校准/评价。硬件、数值或目标人口不合时，保留原 QLoRA/BF16、checkpointing 或其已验组合，以完整质量—峰值—时间比较，而非由低位名字批准净收益。<!-- source-family:SF-2026-ARXIV-2610-25048 -->

低位反向还可先把“修量化数值”与“学新任务”分成两条低秩支路：冻结高精度outlier分量作为数值稳态，另训task adapter，让大部分冻结residual承担低位forward与input-gradient。[受限diffusion后训练分支](https://arxiv.org/html/2607.05711v1#S3)因此不是只将基座存成四位，也不是所有参数和optimizer都以四位更新；冻结base仍须把误差信号传回前层。权重转置还要求量化尺度随局部block和packed布局共同被kernel消费，不能直接继承原output-channel的scale；三支共用输入及输出累加的融合则用更复杂kernel换较少activation搬运。稳态分支、任务支和block粒度须分别验数值/质量与完整step费用，有限稳定曲线不授收敛保证，较粗block与局部质量指标亦有反退。SVD/量化制备、残留高精度计算、adapter训练、布局与融合和独立生成回归都计费；硬件、尺度或净质量不合时，保原QLoRA/BF16、较细粒度或已验重建分支，不由W4A4G4名称批准全流程四位、无损和通用加速。<!-- source-family:SF-2026-ARXIV-2607-05711 -->

### 多租户 Fine-tuning：从共享权重转向复用 Backbone 执行

每个租户独立运行 LoRA job，隔离清楚、失败域小，且在租户数量少或数据到达稳定时仍最容易复算；但当大量小任务
同时微调同一 base model 时，系统会反复加载相同冻结权重、执行相似 backbone 路径，并让短 job 的空隙碎片化 GPU。
只共享模型副本可以减少 weight memory，却没有自动消除不同 step、shape 与 adapter state 带来的执行空洞。

更进一步的 multiplexing 同时利用空间与时间两个维度：空间上让兼容任务共享一次 backbone execution、只在
tenant-specific adapter/update path 分叉；时间上根据各任务 ready state 和资源空隙交错推进。Runtime 因而需要显式
拥有以下身份与状态：

```text
base revision + optimizer / precision contract
tenant adapter and optimizer state
batch / step compatibility
spatial sharing group + temporal schedule epoch
failure and cancellation boundary
```

空间 batching 也有饱和转折：小任务连接成较大 BaseOp 能提高利用率，但越过饱和点后只会拉长 stage，重新放大 pipeline bubble。冻结 backbone 没有 weight-gradient 路径，不能直接套用 full training 拆 backward 来填空的调度。[MuxTune 的受限分支](https://arxiv.org/html/2603.02885v1#S3)以 hTask 内空间 batching、hTask 间时间 interleave 分开这两个选择，再按延迟和显存模型组织 bucket、依赖 subgraph 与通信 overlap。异长数据另须结算 inter-task padding：先按任务 packing，再切成等长 chunk，并保留跨 chunk 的 causal KV 依赖；chunk 太小会增加 KV 访问和降低利用率，太大又增加无效 token 与 stage latency。因而目标是兼容任务的有效吞吐，不是共享任务数越多越好；用户定义的 task loss、adapter update 与 optimizer step 仍保持独立。

这条路线获得更高 backbone 复用和更少显存重复，却把简单 job isolation 换成跨租户耦合：一个 straggler、OOM 或
numerical mismatch 可能拖累 sharing group，调度也不能静默改变每个任务的 effective batch、sample order 或 optimizer
step。数据、gradient 和 adapter state 必须保持租户隔离，不能因为共享 forward 就共享 authority。负载低、任务异构、
需要强故障隔离或 sharing overhead 超过重复计算时，独立 job 仍更合理。MuxTune 的结果只属于作者模型、GPU、任务组合
与实现，不构成多租户训练的通用吞吐结论。

<!-- source-family:SF-2026-ARXIV-2603-02885 -->

执行复用还应区分大base GEMM与低秩adapter路径。兼容任务的输入可以连接成较大base GEMM，adapter forward/backward则只计算各自任务的grouped GEMM，而不是把所有adapter拼成有大量无效非对角块的统一乘法。多GPU时，冻结base仍可用FSDP all-gather，adapter及optimizer/loss tracker留在各自rank；省掉adapter梯度跨rank同步，并不等于零通信，也不改变各任务的effective batch或优化器step。

这样的executor可配合job结束后的backfill，但warmup早停是独立选择策略，可能误杀late bloomer；并发兼容性、缓存中间量和共享base同步也新增耦合。[ALTO的受限实验](https://arxiv.org/html/2604.05426v1)覆盖1/2/4 H100、7–70B模型、rank16–128及1024–2048序列，不证明任意任务组合都比独立job快。输入不兼容、隔离优先或共享开销超过节省时，独立LoRA训练仍成立；平台负责admission，不能靠grouped kernel决定任务优先级。<!-- source-family:SF-2026-ARXIV-2604-05426 -->

混合adapter执行还要决定在哪个中间态切开kernel图，而不是把整条LoRA分支尽量融合。对`S=dropout(X)A`，rank维度较小使显式写回/重读S仍可能比重复计算或block间同步更便宜；围绕共享的大activation融合读写，同时让冻结base GEMM保留合适tile与寄存器预算。[LoRAFusion的受限分支](https://arxiv.org/html/2510.00206v1#S5)把adapter ID、rank、scale和dropout随tile映射到前向与反向，不能让混合输入的梯度流向另一job，也不表示不同adapter的hidden可直接复用。

这种图切分可与长度分组/packing共同使用，但同一adapter下一globalbatch仍要等前批所需backward和step边界；填空来自其他独立job，不是静默改样本更新次序。原实验重点是有限模型、摘要任务和H100/L40S的吞吐，作者按等价设计省略质量试验，不能据此自签完整收敛、bitwise或RNG等价。小job数、stage不均衡和CPU求解都可能抵消收益；统计采集、MILP/greedyfallback、临时S、映射与全部同步计费，净费或隔离未过时保原kernel、独立job或已验multiplexing，而非把全图融合和共享任务数当优化目标。<!-- source-family:SF-2025-ARXIV-2510-00206 -->

## Merge 与动态 Adapter 是两种资产策略

训练后可以把 adapter merge 进基座：

```text
W_merged = W_0 + (alpha / r) B A
```

把短单一步后的两个因子乘开。第一行增量是 `(0.25,−0.25,0)`，第二行取反，第三行为零。现在只执行一次投影：

```text
             [ 1.625  -0.25  0 ]
W_merged =   [-0.25    1.25  0 ]       W_merged x = (4.375, 1.75, 1)^T
             [ 0       0     1 ]
```

这不只是一个位置的巧合。只要使用同一基座、固定因子和缩放，关掉 dropout，在实数运算中就有 `(W_0+sBA)x=W_0 x+sB(Ax)`，对长单的输入也成立。**相等的是训练后的两条执行路径，不是训练前后的函数**。若门值依赖输入或按 token 选择不同支路，通常不能再用一份固定矩阵替代所有选择。

Merge 的优势是 runtime 执行路径接近普通权重；代价是每个变体重新形成完整 weight artifact，且必须保留 base/adapter lineage 才能追踪来源。

另一种方式是在 runtime 动态加载 adapter：

```text
shared base model
+ selected adapter per request
```

它提高基座复用，却引入：

- Adapter cache、加载与 eviction。
- Batch 内 adapter compatibility。
- Base/adapter version matching。
- Tenant isolation 与访问控制。
- 不同 rank/target module 的 kernel layout。

例如两张订单属于同一商户、长期用一套规则，合并后仍是 9 个数的一次普通投影，少了两次因子乘法。若长单来自另一商户，各交付一份完整权重需要 `2×9=18` 个数，动态共用则是 `9+2×6=21`，在这个小例子里并不省。换回 4096 维、rank 8 的层，同精度时两份合并权重共 33,554,432 个数，共享基座加两份适配器只需 16,908,288 个数。这是两套变体同时保留的存储账，不是时延预测。把真实请求按商户交错回放，分别测冷加载、缓存命中和混合批的首字与逐字时延，才能决定是否值得动态切换。

所以 LoRA 从训练技巧自然延伸为 Model Registry 和 Serving 的模型组合协议。

已有全量微调的变体也能共享基座，但压缩在训练之后进行。以原基座 `W₀` 为参照计算 `ΔW = W_ft − W₀`，然后存截断分解和量化过的因子，可在加载时恢复近似残差。LoRA 在训练时已经限定可更新方向，这条路径先支付完整微调成本，再用秩和位宽交换分发容量与恢复后的任务质量。同一份 `ΔW` 依赖精确的基座版本，还要保留因子格式与恢复精度。[早期 RoBERTa 对照](https://arxiv.org/html/2305.18425v1#S5)显示，较高秩时混合任务平均值仅有小幅变化，但压小秩后部分任务明显退步。验收应逐任务看恢复质量，并单独测加载、运行驻留和时延。压缩收益不足或基座不再可取时，完整权重文件依然是可复现的交付路径。

<!-- source-family:SF-2023-ARXIV-2305-18425 -->

部署的shared adapter也可以由多次局部适配来训练，而不在运行时路由多个任务adapter：每轮从shared状态复制task adapter，在support上更新，再用不重叠query估计梯度，以first-order跨任务平均更新shared状态，最终只部署后者。[MeTA-LoRA的受限分支](https://arxiv.org/html/2510.11598v1#S3)因此分开临时任务参数、query评价与最终合并资产；detach内循环不等完整二阶元梯度，任务内适配过也不保证shared参数消除负迁移。独特样本少可能伴随千轮重复前反向，更多样本或更大模型也非逐任务单调更好；复制/局部更新、query求值、跨任务训练与最终回归全计费。Support/query泄漏、任务分布或净质量失配时，保留普通joint LoRA、目标任务adapter与独立held-out验证，不由few-shot或一个shared发布物批准零额外训练和通用迁移。

<!-- source-family:SF-2025-ARXIV-2510-11598 -->

若 adapter 先在 base 上训练、最终却并入同 lineage 的 instruct 模型，训练目标还可提前读最终 target 的偏好：离线用冻结 target 对 reference tokens 评分，以其概率直接加权 base 上的 CE，再将得到的 LoRA delta 加到 target，而不是只在末端做无引导合并。这里保存的是 target-conditioned 权重 artifact，不是完整分布蒸馏或 token 正确性标签；低概率也可能是值得学习的新知识。[GIFT 的有限数学/指令对照](https://arxiv.org/html/2605.01256v1)支持此分支，却不保证任意 base/instruct 配对或所有指令保留。Base/target revision、tokenizer、prefix、confidence 与 merge scale 须共同绑定，一次离线标注和后续回归照计；lineage 失配、低置信新知识被压制或保留能力退步时，保留普通 LoRA、直接目标适配与独立 adapter。
<!-- source-family:SF-2026-ARXIV-2605-01256 -->

合并也不必是适配链的终点：一条顺序分支先训练并合并低秩权重增量，再冻结这份新基座，在指定层和token位置学习hidden-state干预。前一步改变后一步读取的表示分布，因而发布单位应绑定原base、已合并delta、干预位置/参数与读出配置；不能把针对新base学得的干预无验收装回原checkpoint，也不能由LoRA可merge推断后续干预的运行期开销消失。[有限BoolQ对照](https://arxiv.org/html/2509.09801v1)支持检验这种weight-space与representation-space串接，但只测一个顺序/单任务，3+3阶段训练与单路线20轮不是匹配预算或协同因果证明，较大模型zero-shot成绩也不是相同适配条件。两阶段完整前反向、合并、干预执行与新旧任务回归都计费；位置/基座不兼容、质量反退或净费用不合时，保留独立LoRA、单一干预或原已验checkpoint，不把粗到细叙述当普遍最优课程。

<!-- source-family:SF-2025-ARXIV-2509-09801 -->

量化存储中的原位学习会产生第三种资产边界：对外仍是整数 cell/served artifact，内部却通过累积 delta、scale 或校正状态改变实际函数。同一编码字节或同一基础 checkpoint 因此不再保证同行为；registry 必须绑定更新状态、写入规则、校准和回滚点。它减少独立 adapter 的数据移动，却增加硬件特化、可复现与耐久性风险；更新频繁或审计优先时，显式 LoRA/adapter 仍更清晰。<!-- semantic-body-binding:SF-2026-ARXIV-2608-20873 -->

### 训练产物压缩与训练参数化不能互相追认

但训练时采用低秩更新，与训练完成后压缩一个 dense delta，是两种不同资产策略。如果 FullFT 已经产生 `ΔW = W_finetuned - W_base`，可以先以均值绝对值作 scale 保存其 one-bit sign，再对量化残差作截断 SVD，把重建写成 `W_base + Δ_quant + R_lowrank`。低秩项此时校正的是量化残差，不是训练期间的可更新子空间；它不能退还 FullFT 已支付的梯度、optimizer 与 activation 成本，也不能据最后文件小就称这次训练等价于 LoRA。

这一分支以离线分解、sign/scale 与残差因子的存储、加载及重建代价换取多个变体共享基座；截断 rank、因子 dtype、scale 与 sign packing 要共同结算，名义 compression ratio 不自动给出统一 byte cap 或端到端时延。作者的五类 LLM 与有限任务表中，压缩后仍有质量退步，增大残差 rank 也不是所有 slice 单调改善。需要精确恢复、构建预算不足或实现没有目标算术路径时，应保留完整变体、显式训练 LoRA 或已核的简单 delta 格式。Registry 负责 base revision 与压缩 schema 身份，Serving 再负责其实际执行，不能让资产压缩越权承诺训练效率。

<!-- source-family:SF-2026-ARXIV-2604-16940 -->

已经训练好的 adapter 也可以做第二次压缩。若将更新坐标近似为 `{-s, 0, +s}`，这里的 `s` 是该压缩产物的缩放量；同一组三值可以用紧凑的非零间距编码来发布，也可以用正、负两组位图供消费端读取。这两种布局的字节数、解包成本和能直接执行的合并操作不同。[ComPEFT v1 的有限对照](https://arxiv.org/html/2311.13171v1#S3)说明已训练的低秩增量还可以压缩，但并非无损，个别任务与合并结果有退步。制品需绑定基座、更新坐标、缩放量与格式，并分别验收存储、解包或合并成本及合并后的任务质量。编码或精度不适合消费端时保留原 adapter；较小的发布文件不等于更小的训练峰值或更快的 Serving。<!-- source-family:SF-2023-ARXIV-2311-13171 -->

Dense delta不必只压成每次都加载的固定变体，还可以保留base与较慢推理checkpoint之间的低秩差额，让独立difficulty classifier按请求硬切换是否应用该分支。这里选择的是权重变体与消费路径，不是删除基座参数，也不由差额的奇异方向识别出可独立摘除的“过度思考语义”；谱近似误差与任务推理质量要分别验收。

[Gold-Switch的受限对照](https://arxiv.org/html/2510.06750v1#S3)显示always-on低秩分支可能显著损害难题，soft插值也可能加长输出，因此rank、缩放与分类阈值须在独立人口校准，分类不确定时保原slow路径。原rank选择式的范数/尾项口径未闭，不拼成可执行recipe；SVD、heldout搜索、classifier、分支存储/切换及全部质量回归都计费。router占TTFT的局部比例和分支相对存储不等总延迟/显存或并发SLO；质量、分类或净预算失配时保完整checkpoint或已验静态adapter，不由training-free批准免费切换与普遍兼容。<!-- source-family:SF-2025-ARXIV-2510-06750 -->

另一种训练后消费不是选择应用差额与否，而是编辑最终累计delta的谱：保留所选奇异子空间，等化其中奇异值，再按独立scale加回同一base。它改变的是已经训练出的更新，不等逐step施加Muon式投影，也不能退还原optimizer历史或由矩阵约束推出新loss更低。

[POME的受限后编辑](https://arxiv.org/html/2510.06627v1#S3)须连同层/rank、scale及heldout选择保存，原归一化标量与附录矩阵口径未闭时不补唯一实现。部分模型/任务仍退步，“无额外训练”也不等无数据或零制备：checkpoint差额、分解/选参、完整新旧能力回归与产物重建均付费。谱编辑或尺度验收不合时，保原fine-tuned checkpoint/base及未编辑delta，不由局部平均改善批准普遍兼容、Muon轨迹等价或无损压缩。<!-- source-family:SF-2025-ARXIV-2510-06627 -->

### 为什么先量化再合并会得到另一个结果

仍用短单。为隔离舍入顺序，令 `Q` 表示逐元素舍入到最近整数再按同一网格还原，无裁剪。这是教学网格，不是 NF4。第一项基座权重是 `w=1.375`，增量是 `δ=0.25`。第一行第二项的增量是 `−0.25`，它也会被舍入；只看第一项还算不出整个输出。

| 执行路径 | 第一项权重 | 对短单的第一维输出 |
| --- | ---: | ---: |
| 高精度直接合并 | `w+δ=1.625` | `1.625×3−0.25×2=4.375` |
| 量化基座，保留高精度支路 | `Q(w)+δ=1.25` | `1.25×3−0.25×2=3.25` |
| 从量化基座合并，再次量化 | `Q(Q(w)+δ)=1` | `1×3=3` |
| 从高精度原件合并，最后量化 | `Q(w+δ)=2` | `2×3=6` |

第一轮舍入已把 1.375 拉回 1，后加的 0.25 不够跨过 1.5；若在原件上先加，就跨过了。因而“合并一个 QLoRA”首先要问想保持哪个函数。若训练时前向用的是量化基座加显式支路，复现它要对照第二行，不能默认换回高精度原件更接近训练函数。

排查时固定同一版基座、输入、因子、缩放与计算精度，先关掉量化，把同一层的动态和合并输出各自与手算基准比较，筛查转置、重复缩放或重复加载。仅凭两条路径相等，排除不了它们共犯的错误。上例的增量矩阵对称，转置后完全相同；缩放为 1，乘两遍也看不出来。

单独换一组能区分这几种错误的值。保留 `x=(3,2,1)ᵀ`、`A=[1,−1,0]`，取 `B=(0.25,0,0)ᵀ`、缩放 `s=3`。扣掉基座输出，正确增量 `sB(Ax)` 是 `(0.75,0,0)ᵀ`。若只把增量矩阵转置，所得是 `sAᵀ(Bᵀx)=(2.25,−2.25,0)ᵀ`；若只多乘一次缩放，得到 `(2.25,0,0)ᵀ`；若只把同一支路加了两遍，得到 `(1.5,0,0)ᵀ`。只看第一维仍会混淆前两种错误，要对照整行输出和实际装载记录。

高精度路径核对后，再固定分组、尺度、零点和裁剪，分别还原基座、加增量、重新编码，每一步对照反量化后的行与该层输出。若差异只在重新估计分组尺度后扩大，单独检查同组其他权重受牵连的变化。最后在实际后端检查容差、整网 logits 和两类订单的行为；质量不合时保留显式支路或已验的更高精度版本。

先在高精度中相加再重新量化，可能改变甚至抹去小更新；[一种受限分支](https://arxiv.org/html/2609.04526v1)是固定量化 codes，只学习 scale，并在训练 forward 就使用目标格式的 scale grid。只有导出沿用相同 grid、clamp 和 layout，才能保持训练与部署所表示的权重一致。这里保持的是表示身份，不是高精度 LoRA 的表达空间或质量：scale-only 更新受固定 codes 约束；需要更自由的权重更新时，显式 runtime adapter 或不同精度仍可更合适。

固定 codes 不只允许调整 scale，也可以改一组权重共享的反量化偏移。关键是把 adapter 的自由度限制在导出格式能够表达的范围内。[QA-LoRA v1](https://arxiv.org/html/2309.14717v1#S3.SS3)先按量化输入组对激活求和，再做低秩映射。因此对同一输出通道、同一输入组，展开后的权重增量是同一个标量。设该组原权重表示为 `α(q − β)`，其中 `q` 是每个权重的量化 code，组共享非零尺度 `α` 和偏移 `β`；若组内增量均为 `Δ`，只需用 `β − Δ/α` 替换原偏移，就能在实数代数上保持 codes 与 scale 不变。这个等价要求组边界和排列一致、部署端能表达并正确计算新偏移；整数或打包 zero-point 未必能无舍入地接收它。导出时要验实际反量化结果、模型质量与部署代价；不满足时保留显式 adapter 或走已验的重新量化路径，不能按这条等式批准任意 LoRA 无损合并。<!-- source-family:SF-2023-ARXIV-2309-14717 -->

### Route 晚于 Prefill 时，兼容性必须由训练定义

按请求选择 reasoning adapter 可以避免简单请求承担完整推理成本。若 switcher 只有读完 prompt 才能判断，
最直接的方法是 route 后重跑 prefill；它语义清楚，却抵消端侧或长 prompt 的收益。复用 base-only prefill
并在 decode 才启用 adapter，则产生新的 checkpoint contract：adapter 必须在训练时就学会消费没有经过
adapter 的 prompt KV，例如显式对 prompt positions 关闭 adapter、只在 response positions 开启。

```text
base-only prefill
→ route decision
→ adapter-on decode consumes base KV
```

这里要分开两种掩码。订单中的提示位置不计 SFT 损失，不代表这些位置没有执行 adapter。若已在提示上执行，它们传给下层的表示和缓存的 K/V 就可能不同。反过来，[按位置控制适配器的训练](https://arxiv.org/html/2603.16867v1)要明确哪些位置实际走支路。还要检查首个答案 token：按通常的自回归移位，它来自提示末位的 logits，例如长单的 `B0` 预测 `B1`。如果这些 logits 已由纯基座算出并直接采样，下一步才开的支路改不了这个选择。若第一步就须决定“追问还是直接答”，必须另验首步路径，必要时先选路再重算。

这不是任意 LoRA 都具备的运行时技巧。需要 prompt-side specialization 的 adapter 与这份 KV 不兼容；
false-negative routing 会丢失质量，false-positive 会增加 token、KV 和功耗。Checkpoint 因而要绑定 base、
adapter、switcher、mask policy、quantization 与 KV compatibility；runtime 还要记录 route decision 和回退。
always-on adapter 或 route 后重算在分布漂移、高风险决策或 cache 复用很小时仍更可靠。

## 多个 Adapter 能否直接相加

两个 adapters 的增量可以在权重空间相加或按系数组合，但数学上可相加不代表行为无冲突：

```text
W = W_0 + lambda_1 Delta W_1 + lambda_2 Delta W_2
```

而且要加的是带缩放的完整增量。把短单的 `(B,A)` 复制一份，两侧同时改号成为 `(−B,−A)`。两份乘积完全相同，等权平均后短单仍输出 `(4.375,1.75,1)ᵀ`。若分别平均左右因子，再把结果相乘，两因子都成了零，模型反而退回起点。这是坐标选错，尚未涉及任务冲突。

不同 adapters 可能修改同一表示方向，组合后分布也可能超出各自训练范围。Adapter composition、merge 和 routing 都需要重新 Evaluation，不能把独立任务得分当作组合行为证明。

同基座坐标只让更新可以相加，不保证每份更新的尺度与输出置信相容。若一份task vector范数远大于其它分支，普通加权和可能主要沿它的方向；直接缩小范数又可能损坏原任务。可先把每份源更新缩放到声明的anchor，再用该任务的无标签输入、原源模型的soft targets蒸馏恢复功能，并用到anchor的距离罚项限制回漂。这把源模型制备与最终merge分开，仍需保存原base、源checkpoint、缩放、任务输入和蒸馏身份。

[DisTaC的有限CLIP对照](https://arxiv.org/html/2508.01148v1)还以不同teacher/student温度调整源预测的尖锐程度；学生在较高训练温度下匹配teacher，回到普通温度后可更尖锐，却不因此更准确或校准。无标签并非无数据，teacher也不提供独立真值；八个视觉任务和两类ViT的局部合并恢复不证明LLM普效或每项无损。全部源训练、同域数据、teacher/student前向与蒸馏、尺度/温度选择及合并后各任务回归均付费；源支持或校准质量不稳时，保原独立模型、较保守合并或目标数据验证，不让高confidence自行批准兼容性。

权重算术还可以用配对功能需求来减少“安全差异”与“任务差异”的混合：从同一base分别学习secure与vulnerable实现的LoRA差额，再以`W_base+τ_secure−θτ_vulnerable`形成候选，而不是把一个被称为安全的向量直接当硬约束。[受限代码生成对照](https://arxiv.org/html/2607.07881v1)还加入局部偏好训练；同功能配对不证明两个更新只编码安全属性，强减法仍会损功能，安全与功能须在同一个completion上联合验收。六模型、17主类及12未见类场景中的功能测试/CodeQL只限定所测漏洞和可执行性，不等真实无漏洞，训练语料/类别与scale搜索也未全配平。两份适配、数据配对、强度选择、完整生成及功能/安全回归都付费，A6000短输出均值不签服务SLO；新旧任务或安全回归失配时，保原base/独立adapter、可信模板和确定性CI，不以可加减的权重批准合并或执行，第72章继续拥有安全发布权限。<!-- source-family:SF-2026-ARXIV-2607-07881 -->

多个行为方向也可以分别制备再缩放组合，而不为每个目标persona重训一个完整模型：用放大/抑制trait的teacher偏好对训练DPO LoRA，再加一份由该模型自交互/反思轨迹得到并缩小的SFT差额。要把后来的行为变化归给trait，应另训只有seed不同、无trait目标的中性蒸馏control，并把目标trait、非目标trait、一般能力和安全行为分开测。[受限persona控制对照](https://arxiv.org/html/2607.07916v1#S2)观察到适度scale的近似连续/可组合效应，不证明trait正交、负scale必然反向或全域函数线性，neutral pipeline本身也会改变sycophancy/拒绝。问卷分和有限human-calibrated judge不是模型真实人格或跨情境构念保证；双阶段teacher/适配、neutral控制、scale/组合搜索及独立行为回归均计费。坐标、群体或能力/安全回归失配时，保独立adapter、可信显式偏好与原base，不以可调trait分批准合并或更大执行权限。<!-- source-family:SF-2026-ARXIV-2607-07916 -->

对带activation的adapter，合并对象还可以是各支函数的平均，而不是参数平均：将各输入投影纵向拼接，保留各自非线性通道，再把输出投影按平均系数横向拼接，可在这一结构下精确复现各支输出的均值。[受限few-shot分支](https://arxiv.org/html/2507.05807v1)由此减少独立分支的调度，不把非线性移过加法，也不压回原来的hidden width；宽度相加仍增加驻留和GEMM，原各支训练与超参变化都要计费。等价的是固定分支的函数组合，不是新数据上的准确性、校准或参数插值最优；有限图像对照也有ID收益弱和scale过强反退。应绑定activation、shape、平均系数与原分支，并核重参数化数值和完整任务费用；质量或宽度预算不合时，保较少adapter、独立选择或经验证的线性增量组合，不由一次拼接批准无损压缩与免费ensemble。<!-- source-family:SF-2025-ARXIV-2507-05807 -->

同基座adapter直接相加若仍相互干扰，可把各down-projection纵向stack、up-projection横向concat，在这份Kr维空间内按各任务校准特征累积Gram与taskblockguide，再求固定线性router并吸收进up-projection。[受限二阶路由分支](https://arxiv.org/html/2606.10617v1#S3)在Gram可逆时可匹配该校准人口的线性output最小二乘，却不由层内MSE最小推出全生成任务无冲突。相关token很多不保证Gram良态、独立有效样本或单prompt/单timestep全域充分，原文逐block伪逆选择等式亦不能一般沿用；需保存任务/层、校准prompt与时间、统计精度、条件数和真实合并资产。流式统计省rawfeature驻留，不免每层平方统计、求解、原LoRA训练和多任务回归，Kr资产未fold时也不同于单r部署。校准支持、数值或质量不合时，保留分离adapter、原相加/可信选择与更多校准，不由training-free或router可fold批准无损、零全费或普遍最优。<!-- source-family:SF-2026-ARXIV-2606-10617 -->

合并后的能力调节也可以不再改参数，而另改最终表示：在同一校准输入上读取merged backbone与各任务expert的末层特征，为前者拟合到后者的线性校正，并保留原任务头。以每任务最小二乘加朝向固定正交参考的正则为目标，用户偏好可直接加权这些目标；正则为正时，合并后的正定统计矩阵给出唯一闭式解。各任务的校正不能一般先求解再按偏好普通平均，因为不同任务的特征二阶统计也参与权重。[受限表示校正分支](https://arxiv.org/html/2511.10943v1#Sx4)因此把偏好资产放在backbone之后，而不是重新搜索整份模型参数；部署仍须知道要使用哪个task head，不自动获得开放任务路由。

这个最优只针对固定校准数据与正则平方损失，不是实际accuracy的全局Pareto或任意模型失真都线性的保证；朝正交矩阵的soft penalty也不使最终校正严格保距。用目标test输入拟合即使无标签，仍是target曝光，须与独立新数据验收分开。全部expert/backbone制备与特征提取、矩阵统计和分解、每次偏好求解、每样本额外表示变换及各任务头/回归都付费，维度固定下随任务数线性不等完整服务免费；少量校准或强非线性失真时也可能不如非线性校正。数据支持、数值或任务质量不合时，保原合并产物、独立expert或经验证的参数空间适配，不由闭式和一条均值曲线批准所有旧能力无损。
<!-- source-family:SF-2025-ARXIV-2511-10943 -->

逐个消费 source 模型时，也可以用目标数据上的梯度比较提出局部参数复制，再在 target 上短暂适配，而不让全部 source 同时驻留。[受限串行合并分支](https://arxiv.org/html/2606.14900v1#S3)的关键边界是：在两个参数点算出的梯度同向，不等于从当前参数移到 source 参数会下降。取 L(θ)=θ²/2，target θ=1、source θ=2，两梯度同正，直接复制却把 loss 从 1/2 提至 2；alignment gate 因而只是候选规则，不拥有无害合并的证明。若按逐 scalar 理解 cosine，非零值仅为±1；原版本未明确 tensor 分组与零范数处理，不能自行补成 layer-wise 配方。Source 顺序、阈值和后续适配须在独立目标及旧任务上验收，局部平均改善也不批准无负迁移。当前 target 与单个 source 的有界驻留，不免全部 source 训练/加载、两路梯度、逐轮适配与回归费用；支持、粒度或质量不合时，保留已验 target、独立模型或可信静态组合，不由同向梯度和常数驻留签发全局能力保持、隐私或净加速。

<!-- source-family:SF-2026-ARXIV-2606-14900 -->

共享adapter池也可以先提供用户适配的起点，而不直接承担最终个性化：按已有用户history构建少量anchor并训练bank，再按新用户的历史相似度选择/组合源增量、冻结合并底座，最后只训练这个用户的小残差。[MTA的受限分支](https://arxiv.org/html/2511.20072v1#S3)将共享制备、目标组合与个人更新分开，不使最活跃anchor成为聚类中心，也不让文本相似度认证功能兼容。Base、bank/anchor人口、两个history encoder、选择系数与完整增量合并、用户残差及其训练起点须共同绑定；因子分别相加与完整BA相加不能互换，负cosine/零分母亦不自动得到凸组合。Bank可共享不等全部资产只随bank规模增长，每用户训练/残差和可能物化的完整底座仍计费，低history持出用户也不代纯coldstart。有限LaMP任务有F1/更大K或rank反退，ROUGE不提供真实用户偏好/同意；全部history收集、聚类/anchor训练、检索/merge、逐用户适配与新旧任务回归都付费。历史漂移、合并或净质量费用不合时，保单用户LoRA、RAG/显式偏好和可信固定adapter，不由少量共享模块批准免费无限用户与个性化授权。<!-- source-family:SF-2025-ARXIV-2511-20072 -->

### 组合需要共同读出与完整增量坐标

合并encoder增量时，还要保留它将被哪个任务head读取，而不只检查权重坐标。开放词汇模型可借冻结的文本端形成读出，closed-vocabulary模型则可先在共同预训encoder上分别拟合任务head，再冻结这些head、独立适配各任务encoder，最后合并encoder的task deltas并继续使用对应head。[受限分类对照](https://arxiv.org/html/2511.14569v1)支持这条先对齐读出再适配的分工，不代表把不同类别head一起相加，也不自动知道当前任务应选哪个head。冻结head/选择任务与标签人口都是部署前提，原先只做linear probing仍是必须比较的替代：部分预训设置合并收益很小，DINO最优系数甚至为零；随机head与encoder联合训练更差，也不能推成所有模型必须按同一顺序训练。不同预训数据/预算与head权限未配平，初始化附近的prediction agreement不证明通用的预训因果或天然权重解耦。每任务probe和encoder训练、checkpoint驻留、学习率/合并系数搜索及各任务独立回归全部计费；head坐标、任务可见性或净质量不合时，保冻结encoder的probe、原专家和独立adapter，不由有限固定分类任务的可加性批准开放词汇、生成或任意任务组合。<!-- source-family:SF-2025-ARXIV-2511-14569 -->

读出对齐后，还要分别验收合并后的绝对分数，以及相对各自单任务模型保留了多少能力。分母随适配方案变化时，保留比例更高可能只是因为该方案的单任务基线更低。[一项闭词表 ViT 对照](https://arxiv.org/html/2305.12827v3#A4.T5)中，从非线性微调换为线性化微调后，合并模型的归一分由 52.2 升到 66.1，绝对准确率却从 54.9 降到 41.8；另一 ConvNeXt 对照两项同升，不能将反向变化推广为线性化的普遍代价。发布前在同一评价人口保存两种口径和逐任务回归；绝对质量没过线就保留原合并或独立适配器，不让较高的保留比例替它通过。<!-- source-family:SF-2023-ARXIV-2305-12827 -->

同一基座上的adapter还可以主动学习跨来源的因子耦合，而不是只对完整增量加权。按两个原更新写作A_cB_c、A_sB_s的记号，冻结这四个因子，只在拼接坐标中学习两个r×r的交叉矩阵M_12/M_21，可得到Δ(a)=(1-a)(A_cB_c+A_sM_21B_c)+a(A_sB_s+A_cM_12B_s)。这保留了原有两个参数块，却新增跨来源作用路径；a=0/1仍分别含交叉项，不能把“未修改原块”叫作原函数或端点能力无损。初始交叉矩阵为零时恢复原加权和，训练后须另验；联合更新的rank至多2r也不保证仍为r。原因子换基时交叉矩阵须共同变换，因此base、模块、因子坐标、mixer与混合系数应作为同一产物保存，而非脱离坐标交付几个小矩阵。

[一条受限content/style组合分支](https://arxiv.org/html/2511.01355v1#S3)再让两分支权重随去噪进度变化，并以停止对较好分支反传的损失差惩罚重点修正较差分支；这不等同普通平方差同时改变两边，也不证明所有混合状态至少保留一种语义。动态系数不能自动压成一份静态合并权重，有限衰减终点也未必完全移除另一分支。作者SDXL少量对象/风格配对中的DINO/CLIP经验front只是所选候选与扫点下的代理，结构消融仍有覆盖距离更差、近似距离更好的取舍，不能把GD为零解释为真实Pareto最优或无损内容保留。原adapter制备、mixer训练/参考预测、系数搜索、逐步组合与完整新旧能力回归都付费；坐标、端点行为或净预算失配时，保留原独立adapter、已验静态加权和与较窄控制范围，不由冻结资产和少量新增参数批准免费融合。<!-- source-family:SF-2025-ARXIV-2511-01355 -->

即使完整增量已处于同一基座坐标，谱能量也不能直接决定哪些方向值得合并：RL更新的leading head可能携带行为却更易冲突，低能残差也可能保留可聚合信号。一条分支先把完整task matrix拆成head与residual，以归一化残差的球面共识构造backbone，再按head间正agreement、以残差范数限定回补预算；非矩阵参数仍走原task arithmetic。[受限消融](https://arxiv.org/html/2606.02252v1#S5.SS3)中，直接平均residual并不优于head，取消回补gate还会退步，故不能把“低谱更好”升级为功能真值或普遍合并律。SVD、完整增量驻留、rank/预算选择与逐域新旧能力回归均付费；共识失配、任务损失或净成本不合时，保留目标数据校准、普通完整增量组合或独立专家。<!-- source-family:SF-2026-ARXIV-2606-02252 -->

区分共同方向与任务集中的尾部，也可以先给所有task vectors建立同一正交右basis，再比较各任务沿每个方向的幅值离散度，而不只截取单个增量的leading spectrum。一条[受限共同—独有分解](https://arxiv.org/html/2611.04108v1#S3)用regularized、symmetrized Gram-quotient构造basis，按方向幅值的跨任务dispersion与层内KDE阈值分区；这不是经典HO-GSVD的精确同时分解。共同部分交原有逐参数merge规则，剩余部分另以β缩放求和；正交互补只保证原增量可精确拆回，不保证合并后行为无损，也不让幅值相近自动成为同符号、同功能的共享知识。

Absolute与relative dispersion关注不同尺度，未发现KDE谷时还会退回全common；残余该保留多少必须连同原merge系数与目标任务验收，不能规定所有encoder删尾、所有LLM保固定比例。所测同基座模型仍有operator/任务反退，β选择也可读取validation，故data-free只约束固定配置后的分解，不意味着免验证或跨架构兼容。完整增量驻留、Gram求解/特征分解、阈值与系数搜索及各域独立回归都付费；basis、分区或质量/预算失配时，保普通merge、已有谱分支或独立adapter，不由几何lossless与一次平均提升批准所有旧能力保持。<!-- source-family:SF-2026-ARXIV-2611-04108 -->

不兼容的任务也不必被迫压成同一份更新；可在同基座、同模块坐标中，按低秩输出子空间的几何先分成K组，再在每组的rank预算内合并，形成介于一个全局artifact与全部独立adapter之间的部署分支。[GRAM的受限对照](https://arxiv.org/html/2610.29110v1#S4)用子空间距离提出分组、奇异能量提出组内rank分配；它们只近似局部重构，不保证整网任务保留，理想最优basis的理论也不等实际合并algorithm最优。请求仍须有可信task身份或另行验收的router，少样本路由结果不能外推开放任务；分解、聚类、重建、K份资产驻留及组合后回归全部付费，更多组也未必单调改善。坐标、请求归属或任务回归不合格时，保留独立adapter、单组静态合并与代表性数据校准，不把data-free merge解释为无需验证或免费部署。<!-- source-family:SF-2026-ARXIV-2610-29110 -->

分解身份也会进入融合路径，而不只进入adapter的索引表示：分别对低rank的B/A做SVD，再在两端U、Σ、V之间插值后重构，与直接插值完整Δ不是同一操作。[AgeBooth的受限反侧](https://arxiv.org/html/2510.05715v1#S3)只在固定所选端点factor下得到对系数的连续性；同一标量矩阵1既可取U=V=1，也可取U=V=−1，两种合法端点半插值却使U/V归零，说明连续不等gauge或符号选择不变。LoRA换基、SVD符号/重根旋转和跨端点对齐须与基座/模块/缩放一起保存，不能由多项式连续推语义线性、信息无损或最优融合。联动文本embedding又改变另一条件，不把全部控制收益归给权重路径。两端adapter/标注资产制备训练、分解对齐、条件搜索与完整采样/独立内容回归均计费；basis、控制或质量不合时，保固定已验adapter、完整Δ的受控线性组合或普通prompt，不由局部平滑样例批准身份恒定、真实物理变化或精确控制。

<!-- source-family:SF-2025-ARXIV-2510-05715 -->

若希望多个域的adapter能组合，训练时也可显式约束更新的输入支集，而不只在合并后观察冲突：目标域拟合所需的局部表示变化，非目标域则重构base的原表示，使该adapter在这些输入上的增量接近零。[一条受限安全适配分支](https://arxiv.org/html/2605.24154v1)由此提出组合条件；但固定线性层、相同输入下的局部近似neutral，不证明前层改变输入后整网仍无干扰，更不证明缺失的相关负域也保持不变。参数组合只是模型行为提案，不执行真实用户授权；负域采样、困难例挖掘、每域训练和组合后的完整安全与效用回归仍付费。域边界重叠、覆盖不足或旧行为退化时，保留独立adapter、较窄作用域或不组合，再由外部权限与发布gate验收。<!-- source-family:SF-2026-ARXIV-2605-24154 -->

组合的更新面也可以是输入侧 soft prompt，而不是权重 delta。若主任务与已知混杂变量共享训练输入，直接相加两个非线性 prompt 更新，不满足不相交任务支持的解耦前提。一条受限分支先冻结 backbone/head，以非线性 prompt tuning 得到任务锚点 `P_t`，再仅在 `P_t` 的一阶模型中学习混杂方向 `τ_c^lin`，最终把 `P_t+λτ_c^lin` 作为 prompt 送回原非线性模型。这样分开任务表达力与局部编辑方向，不是正交投影，也不由加法自动证明混杂信息已被删除。

[HyPA的有限二元任务/混杂对照](https://arxiv.org/html/2605.03096v1)需要训练时已知两类标签，λ仍由同分布验证集的worst-group表现选择；GPT-2/MIMIC的一项OOD结果反低于全线性分支，probe也不能唯一识别信息减少还是readout影响降低。因此锚点、线性化范围与λ须共同保存，分别验收任务拟合和相关性变化下的行为；两阶段训练、验证搜索和虚拟prompt的序列/activation成本并不随基座冻结消失。局部近似失配、ID/shift取舍或总费不合适时，保留普通prompt、全线性编辑、独立adapter与不组合，不把这条分支授为因果去混杂或普遍公平保证。<!-- source-family:SF-2026-ARXIV-2605-03096 -->

组合还可以作用于每层activation，而不先合成一个权重增量。[一条受限跨域分支](https://arxiv.org/html/2504.20859v1)冻结已有source adapters，用各分支的已适配输出共同生成输入相关的有符号系数，再把其它分支与差分项加入本分支状态，逐层传给后续计算，最后才汇成任务读出。这样改变的是本次运行的hidden与消费者条件，不是source权重被更新或几个独立模型末层投票；负权重/残差也不保证消除了域冲突或保留全部旧能力。基座/坐标、source训练、交互层、系数/目标监督与读出须共同绑定，分别验目标任务和原域回归。较少目标新增参数不免多个source的准备、activation驻留、并行前向/反向、路由与评估费用，有限候选评分也不等全catalog/生成能力；域支持、状态兼容或净预算失配时，保留单adapter、独立已验模型与静态组合，不由冻结资产或少量目标数据签发全能力保持与总成本下降。
<!-- source-family:SF-2025-ARXIV-2504-20859 -->

同基座、同架构与 tokenizer 的任务模型还可提出更局部的组合：在共同答案 tokens 上比较 donor 与 target 的平均绝对 activation，由差异排名提出各 donor 的输出 channel/参数 row mask；多个能力命中同一 donor row 时先取 union，再只在这些 rows 上加入缩放后的 donor-target task vector。这里的差分是受校准样本、尺度与坐标影响的选择 proxy，不是该 row 独占某种能力的证明；模型、模块映射、答案 token、校准集、mask、混合系数与融合版本必须一起保存。其后可选的全参数 SFT 会继续改变未选 rows，不能把最终结果全部归因于局部 transfer。<!-- source-family:SF-2026-ARXIV-2601-09398 -->

这种 activation-conditioned merge 用更细的 proposal 换来多模型前向 capture、mask/系数搜索、融合验证及可选 SFT 成本。[受限同坐标多语/能力对照](https://arxiv.org/html/2601.09398v1)中，任务保留仍有退步；某个模型需要选择约九成 channels，也不能概括为总能找到很小的能力子集。仅 transfer 与追加 SFT 的实验还采用不同 mask 比例和系数，无法隔离后者收益；相关性、合并后的分数与因果能力归属继续分账。坐标或校准分布不可信、目标能力收益不足或原有任务回归时，应保留已验证的单模型、独立 adapter 或原静态组合，而不是让 channel 排名直接拥有发布权。

若全体答案tokens的activation排名仍掩盖多轮Agent的局部格式责任，可在同基座、同架构与tokenizer的候选合并模型中，按parser标定的tool-call、action或final-output片段分别取MLP绝对activation均值，比较每层TopK集合与对应expert的重合度来选择backbone；再用held-out开发集定位弱benchmark，只从其donor的TopK中移植不在其他benchmark保护集合union内的神经元。移植单位是输入投影的row/bias及输出投影的column，gated MLP须保持gate/up/down同索引；保护集合来自初始选中backbone的固定校准统计，不随每次移植自动刷新。这里的role是输出片段类型而非对话身份，集合不相交也不证明能力因果disjoint或整网无干扰。[受限role-conditioned移植](https://arxiv.org/html/2601.07309v1#S3)仍有个别benchmark退步，需支付多模型校准前向、backbone/dev/TopK搜索和完整任务回归；校准分布、parser或坐标失配时保留独立adapter、单模型或已验证静态merge，不把训练免梯度当作免费组合或能力保持证明。<!-- source-family:SF-2026-ARXIV-2601-07309 -->

### 从权重距离转向校准输出保持

若多个任务模型确实来自同一初始化、架构和参数坐标，合并还可以从“平均权重”转向“尽量保持各任务输入上的层输出”。对线性层，最小化各任务的 `E[||Wz - W_t z||²]`，会得到由输入二阶矩 `C_t = E[zzᵀ]` 加权的合并规则；这里是未中心化二阶矩，不是仅比较更新方向或对 LoRA 的 `A/B` 因子求平均。

对各任务损失等权求和，关于 `W` 求导得 `2 Σ_t (W−W_t) C_t`。令其为零，得到 `W (Σ_t C_t) = Σ_t W_t C_t`。在一维例子里，两位老师的权重分别是 1、3，输入二阶矩是 3、1，最优合并权重便是 `(1×3+3×1)/(3+1)=1.5`，而非 2。第一位老师那里同样的权重误差会造成更大的输出误差。若某个方向从未被任何任务激活，总矩阵就不可逆；伪逆能选一个解，却不能从这些数据推断那个方向应当做什么。

通常需要任务数据来估计 `C_t`；一个受限的无数据分支则用完整权重增量的 `ΔW_tᵀΔW_t` 近似它的形状，把任务曾经激活哪些输入方向的信息作为合并依据。[受限证据：ACT-Mat §3](https://arxiv.org/html/2604.01329v1#S3)

这个代理成立有条件：简化的固定步长、全批量梯度下降分析依赖跨步项、输入与梯度关联、训练中表示漂移足够小，任务间比例尺度也不能任意忽略；减少层输出干扰仍不保证整网多任务行为无冲突。作者的 ViT、T5 与同基座 OLMo RL checkpoint 实验不证明任意 Adam 训练、异构基座或低秩因子都满足这些条件。无数据合并省去校准前向，却增加矩阵估计与求逆成本，也失去直接观察目标分布的机会；有代表性数据时优先核实实际输入统计，合并后仍须独立评测，条件不明则回退单模型或已验证的静态组合。“Data-free”不等于“validation-free”。
<!-- source-family:SF-2026-ARXIV-2604-01329; daily-trace:papers/2026/04/03/README.md -->

没有原训练数据时，还可从task vector反向构造功能探针：先优化synthetic hidden anchors，使其梯度匹配参数差，再在这些anchors上匹配各checkpoint输出，用于重建或细化合并。[FDA的受限分支](https://arxiv.org/html/2510.21223v1#S2)提供的是两阶段代理，不是恢复真实训练人口；共享base、模块坐标和兼容结构仍是前提，线性full-rank分析不授非线性整网最优。Anchor更多或更长也可退步，Llama对照仅FFN不能倒授全部层。二阶/layerwise优化、模型驻留、全部anchor求值与合并后独立回归均付费；代理、坐标或行为失配时，保真实校准数据、独立specialist或普通蒸馏，不由data-free批准privacy、validation-free或无损合并。

<!-- source-family:SF-2025-ARXIV-2510-21223 -->

实际输入二阶矩的校准人口还可以由各specialist自己的长rollout提供，而不只用固定语料；这是teacher-generated统计，不是严格student on-policy。每层收集未中心化Gram后求解输出保持的闭式合并，仍只对固定teacher输入上的线性目标成立，合并模型的上游表示漂移与非线性模块不因此精确保真。[Training-Free OPD的有限对照](https://arxiv.org/html/2610.22236v1)显示，少量重复loop可因token数主导Gram，去loop比一味只留correct答案更重要；再筛correct并未普遍改善，部分较易任务反退。过滤规则、domain/token权重、off-diagonal regularization、FP64求解、存储与运行精度都属于artifact身份，不能把BF16 specialist与FP16融合的差异全归合并机制，或把高token agreement当长推理保持。Rollout、统计forward、矩阵求解和独立评测仍付费；同基座/坐标不成立、统计失真或任务回归时，保留代表性数据重校准、独立specialist或普通蒸馏，不以“training-free”宣布通用整网免训练合并。<!-- source-family:SF-2026-ARXIV-2610-22236 -->

为减少上游合并引入的输入漂移，还可沿部分已合并模型的真实执行路径，逐个用当前中间 activation 对齐原任务模型的局部算子，再按预算 rank 分解回合法参数；对适配后的模型先形成完整有效权重，不独立平均任意 LoRA 因子。这让校准状态随合并路径改变，但闭式局部回归和 greedy 顺序不保证整网联合最优。[SLOA 的受限算子对照](https://arxiv.org/html/2610.06415v1#S3)允许在适用的 attention 结构中合成 QK/VO，含 RoPE 的 LLaMA 实验却只合成 VO、Q/K 分别合并，不能跨结构搬用完整 QK 公式。原 rank 已有局部收益，可选扩 rank 仍增加参数、推理内存/计算且 HumanEval 有退步；仅合成一类算子也可退步。统计前向、局部求解、factorization 和回归均计费，初始化/坐标、校准路径或任务支持不符时保留独立模型、data-free 静态合并或原 adapter，而不由 training-free 标签授予通用能力保持。<!-- source-family:SF-2026-ARXIV-2610-06415 -->

若只需保留一种生成结构，也可把输出保持目标缩到声明的 token 接口：在共同基座的 reasoning/instruction task vector 合并前，捕获校准输入在 `<think></think>` 特殊 token 处的 features，把各线性模块更新投影到这些 features 的 nullspace，再用 attention alignment/leakage 代理选择模块缩放。[这条局部合并分支](https://arxiv.org/html/2602.22538v1)保护的是有限校准位置的线性响应，不是所有 thought 内容或整网非线性 function；上游表示变化、更新平方余项与未见模板仍会破坏解释。第二阶段的 gradient/diagonal-curvature proxy 也不是真实 task-loss Hessian，格式标签闭合不认证语义、安全或 reasoning 完整。捕获、投影、FP64 合并后存储、系数搜索和回归均有费用；增加校准可更保 reasoning 却抑制 instruction transfer，较大缩放与个别代码指标还有退步。模型坐标、特殊 token/template、校准人口与缩放版本须共同验收；局部保持不迁移或净收益不足时，保留独立 adapter、原模型或已验证静态 merge，不凭 nullspace 名称授无损组合。<!-- source-family:SF-2026-ARXIV-2602-22538 -->

输出保持还可以在后续任务训练时充当 regularizer，而不只决定一次 merge。若各任务共享初始化，线性化为 `f(θ₀+τ)≈f(θ₀)+J₀τ`，其他任务输出的平方变化对应 `τᵀJ₀ᵀJ₀τ`；先消费任务数据估计初始化 Jacobian Gram 的逐层 Kronecker factors，之后可只保留这些统计量来约束新 task vector。它把原数据访问移到预计算阶段，并不等于数据从未被访问，更不是 DP 或隐私证明。[TAK v1 Eq3/7/8 与 §4](https://arxiv.org/html/2602.17385v1)再把逐任务 Kronecker 项之和近似为两个聚合 factor 的乘积；其中含交叉项，是 heuristic，不是精确的和。聚合后存储对任务数 O(1)，不代表对 layer width 或全生命周期费用 O(1)：两个 factor 的边长平方存储、Jacobian 估计与正则计算仍需付费，非线性训练偏离初始化也会破坏线性化解释。T5-base 六个 NLI 任务中，直接保留原数据的输出 regularizer 为81.3，聚合近似为78.7，不能声称摆脱数据总是更优；训练 recipe 的差异也不构成等预算胜利。原数据可用时优先验收真实输出变化，统计不可靠或任务回归失败时回退数据校准、独立 adapter 或已验证静态组合。<!-- source-family:SF-2026-ARXIV-2602-17385 -->

无法访问其他任务数据时，训练期的输出保持也可以转向一份共同proxy，而不假装已恢复那些任务的真实人口。约束当前增量在proxy上的base-Jacobian响应，或直接约束当前模型相对base的表示漂移，是两种不同执行口。[受限谱分析与对照](https://arxiv.org/html/2611.17728v1#S4)指出，proxy须覆盖目标任务会激活的参数方向，未覆盖方向还需增量范数约束；输入看起来广泛或语义相似，都不自动满足这份条件。固定Jacobian的二次惩罚、精确曲率与actual-output漂移只在线性化等条件下等价，曲率估计、非线性task loss与漂移本身各有误差，不能把相对参考定义的零gap理解为整网没有非线性。直接漂移可预缓存base表示以少驻留一份模型，但仍增加proxy前后向、缓存和新旧任务回归；谱诊断若读取目标样本，也必须另记访问权限，不能当无目标数据的选择oracle。所有proxy制备、原专家训练、统计/梯度计算与合并调参都计费。覆盖、表示读口或任务质量不合时，保真实校准数据、较保守正则与独立specialist，不由较小能量上界、task-agnostic名称或merged均分提高批准逐任务无损和免验证合并。<!-- source-family:SF-2026-ARXIV-2611-17728 -->

还有一条更窄的 pre-merge 分支，不估计任务输入分布，而在同基座、同模块与固定因子表示下，把各任务的输出因子 `B` 拼接后作 SVD；由归一化奇异能量提出哪些集中方向应缩小，再将校准后的 `B A` 交给原 merge rule，最后恢复合并 delta 的总体范数。它试图减少少数方向主导组合，而不是取代上面的输出保持目标；一次 SVD 仍有构建成本，范数恢复也不保证被抑制方向对应的任务能力得以保持。

尤其不能把 `B` 的谱能量当成真实共享能力或参数化不变的证据：`B R` 与 `R⁻¹ A` 可保持同一 `ΔW`，却改变因子侧统计。这个 heuristic 因而依赖已保存的因子坐标与训练配置，不能自动取得 gauge-invariant 聚合的身份。作者 Llama-3.1-8B、四域及有限 rank 设置中，部分 finance slice 退步，范数恢复也并非所有 slice 更优；最终仍需核组合行为、任务保留和规模代价。参数化不同或现有静态组合已可靠时，应回退完整 delta 上的比较、目标数据校准或独立 adapter，而不是先把“共享方向”当作待删除冲突。

<!-- source-family:SF-2026-ARXIV-2604-16826 -->

与压低某些方向不同，公共坐标还可先承担无损表示，再承接具体合并规则：对同基座、同模块的各个低秩更新，取所有输出因子列空间和输入因子行空间的联合正交基U、V，把每份更新写成小矩阵M_t=UᵀB_tA_tV，最后以UM_tVᵀ恢复。只要基完整包含两侧支持、未截掉非零分量，这个投影重建可以保持原增量；它没有证明合并后的任务行为不变。[受限core-space分支](https://arxiv.org/html/2509.17786v1#S4)把合并计算移入这些共同坐标，标量加权和可与重建交换，逐元素裁剪、符号选择等非线性操作却一般依赖所选basis，不能由表示可逆推出与原空间操作同义。截断联合支持又是另一项近似，按因子能量选方向也不自动成为任务保持最优。多份rank-r更新的联合维度可随任务数增长，重建产物并不仍是rank-r；应共同保存base、支持basis、阈值及merge规则，分别验数值重建和各任务行为。SVD、全部投影、搜索、小矩阵合并与dense重建/驻留都付费，局部合并更快不替部署净收益。支持、任务回归或总预算不合时，保留完整增量比较、已验静态合并或独立adapter，不把公共坐标当成无干扰保证。

<!-- source-family:SF-2025-ARXIV-2509-17786 -->

公共初始化与可对齐坐标也不保证公开微调产物适合相同稀疏合并规则：各checkpoint的训练目标、更新尺度与稀疏阈值仍会改变被保留的task vector。应在相同子集、merge规模与质量切片上比较普通加权和、符号选择和不同保留密度，而不让一个固定稀疏点代表整类算法。[一组异质公开checkpoint对照](https://arxiv.org/html/2511.21437v1#S3)中，未预对齐条件下的稀疏/子空间处理可以弱于普通合并，密度趋满又可因接近普通合并而回升；这说明操作与运行点要一起验，不证明所有模型只该采用task arithmetic。随机选子集的重复不是独立训练seed，完整合并、密度/系数搜索及原任务回归仍付费；更新尺度、训练谱系或质量不合时，保独立specialist、可信校准与较保守的已验静态组合，不由同base名称批准任务能力、安全或通用最优合并。<!-- source-family:SF-2025-ARXIV-2511-21437 -->

静态合并压成一组权重后，若不同任务的更新仍需分别恢复，可另设[条件消费接口](https://arxiv.org/html/2606.26902v1)：以原任务参考输入在merged模型中的中心化特征SVD子空间作signature，按本次输入的残差选择任务，再由其embedding生成各层factorized offsets。这里selector决定消费哪份恢复更新，参数监督又依赖原专家checkpoint；“router-free”只免训练router，不免初次forward、参考数据或输入依赖选择，代数分解及截断SVD最优矩阵能量也不证明共享generator恢复独立专家行为。应绑定base/专家/参考signature、hard选择人口和恢复offset，并逐任务验收；unseen-task软组合及额外Dirichlet微调是变更接口，不能沿用hard-ID保证。局部平均归一分掩盖WSC大退，static merge更快且group64摊销时间非request时延；专家制备/SVD、5000步恢复、selector/generator、参数materialization与独立行为回归均计。选择不稳、任务保持或总费用失配时，回到已验静态merge/独立adapter，不把“95%恢复”授逐任务无损或免费OOD。
<!-- source-family:SF-2026-ARXIV-2606-26902 -->

因子坐标不可靠时，合并不一定要退到直接平均完整增量，也可先明确“哪些表示属于同一个更新”。在同基座、同模块、固定满列秩的条件下，把低秩增量写成正交左右因子与正定中间因子的乘积；共同正交旋转不改变这份增量，因此先按这一等价关系对齐，再在所选度量下迭代求使各更新距离平方和较小的Fréchet平均。对齐、距离和平均操作必须一起尊重该等价关系；仅换一个看似几何化的距离，再照旧平均任意因子，仍可能得到依赖坐标的结果。<!-- source-family:SF-2026-ARXIV-2604-27155 -->

这条分支保留指定rank，却新增极分解、对齐、Exp/Log数值求解与迭代停止成本；固定rank还限制了能保留的任务方向，退化因子和远离局部可解区域时不能照搬局部几何结论。[受限LoRA合并对照](https://arxiv.org/html/2604.27155v1#S6)只有同一Llama3-8B的六个NLI专家，基线未附加其常用TIES/DARE-TIES，归一化任务分数也并非逐项都提升；较低有效rank不等同比例的端到端服务节省。参数化不变只排除一种坐标歧义，不保证组合能力无冲突或找到全局最优。条件或回归不满足时，保留完整delta组合、目标数据校准与独立adapter；联邦聚合还需另外处理参与者与异构 rank，不与一次固定 rank 合并混同。

### 开放 Adapter 池需要 Composition Admission

预先批准的少量 adapter 可以由人工验证组合；开放仓库检索后，相关性不再等于可合并性。一个更强的控制面先检索候选，再以层级稀疏残差组合，并用多视图一致性检查决定 accept、reject 或 fallback。Registry 保存 backbone、layer coverage、训练来源与评测身份，composer 只提出组合，admission gate 才能发布合并 artifact。

这种路径增加检索误召回、视图相关错误和组合时延，且一致性不能证明安全或正确。租户固定、adapter 数量少或离线验证充分时，静态配置仍更稳健；证据不足时应回退单 adapter 或基座模型。现有 exact-v1 只支持作者的池、任务与审计器。<!-- semantic-body-binding:SF-2026-ARXIV-2605-01429 -->

组合规则也可以先在source tasks上训练，再让目标接口manual决定一份静态部署产物，而不是逐token路由或在目标域求梯度。[WebMix的受限分工](https://arxiv.org/html/2610.22539v1)先训练source adapter bank与manual→simplex router，部署时组合完整`ΔW`；分别平均A/B会引入cross terms，精确拼接又改变rank/scale。版本迁移的manual可来自task-free crawl，domain迁移却读attempt intent和去final answer的reference procedure并附动作，不能合称无target示范。manual、encoder、base、bank与router须共同版本化，新bank成员还要重训router；source训练、scout、重组/加载与新旧任务回归全部计费。示范token上的anchor不等full KL，更多scouting也非单调受益；接口失配或组合反退时，保留固定adapter、可引用manual或RAG，不由target无梯度推系统免训练或普遍迁移。
<!-- source-family:SF-2026-ARXIV-2610-22539 -->

若源adapter在目标域上几乎不可用，组合前还可以先改变各分支的训练人口，而不只换合并系数：另保target-only分支，让每个source各自与同一份target数据混训成hybrid，再将这些候选交给组合与独立验收。它把一部分兼容性准备前移到训练，区别于source-only后合并、全部域一次混训或部署逐token路由；共同target曝光仍不是功能坐标对齐或组合后无负迁移的证书。

[WeaveRec的受限适配研究](https://arxiv.org/html/2510.26546v1#S4)支持这种训练桥的局部选择，不证明分支target分数相近就必可安全合并；更多source也并非单调获益。原文分别平均A/B因子的资产与平均完整ΔW不是同一运算，其domain-adaptation上界亦不足推出真实目标误差排序，因此只保训练人口接口，不照抄完整merge配方。重复target曝光、每支训练、系数搜索、物化/加载和各域回归全部付费，有限候选ranking不授全模型旧能力保持。坐标、数据支持、目标/原域质量或总预算不合时，保target-only、独立adapter、可信完整增量组合或不合并，不由单份部署资产批准免费迁移。<!-- source-family:SF-2025-ARXIV-2510-26546 -->

目标域样本已经可读而gold标签不足时，还可以先选专家、再生成少量静态合并产物，而不在每个token上运行router。一条[受限NER分支](https://arxiv.org/html/2506.22813v1)分别按目标文本的平均embedding相似度，以及expert池对少量目标文本的自投票伪标签表现，选择两个子集并各自合并；默认让两份模型分别预测后取结果union，经济分支则先把两份选择压成一个子集/产物。两者是不同的消费与费用合同，不能由后者一次forward倒填前者成本；自投票标签也不提供独立正确性，域相似和单expert表现都不能替代合并后验收。应绑定base/adapter坐标、目标采样、encoder与伪标签池、选择和merge规则及最终输出组合，并用独立gold检查precision/recall、格式与原任务；源域更多、目标划分更细或union更大并非单调收益。expert训练、采样预测、embedding、物化与一或两次完整生成均付费，支持不足、组合反退或净费用不合算时，保留原静态配置、已验单expert与独立adapter，不由无目标gold或免重训签发免费/可靠迁移。
<!-- source-family:SF-2025-ARXIV-2506-22813 -->

候选模型的索引还可以来自同一组probe上的内部读出，而不只比较训练域文本：固定base与读出位置，对每个已适配模型减去base的activation，再把这些配对差聚合为模型侧向量；目标少样本适配也可映到同一接口，供后续候选排序。[受限同基座对照](https://arxiv.org/html/2509.04442v1)支持这种候选表示，不证明向量是完整能力、训练来源或唯一领域语义。相同shape不自动使不同base共享功能坐标，近似activation加性也不推出合并后功能加性；相似成员可能冗余或相互干扰，原局部LoraHub切片中按相似度取前20项组成的集合还弱于随机选择。Probe、base、层/位置、聚合与候选适配身份须共同冻结，额外目标训练、全部模型前向、提取/驻留、搜索和合并后的独立新旧任务回归全计费；读出、人口或净质量失配时，保留随机/较多候选、已验单expert及不合并的独立adapter，不从聚类分离或一次batch forward签发正确且免费的组合。
<!-- source-family:SF-2025-ARXIV-2509-04442 -->

同一权重的多种因子表示，还会影响训练后怎样比较adapter，而不只影响优化。一个[受限weight-to-token分支](https://arxiv.org/html/2603.15990v1)先从低秩因子恢复更新的奇异方向与幅度，再将每个位置的方向和幅度编码成token，经rank与layer/module两层聚合，用checkpoint级监督学习属性、质量或检索表示。小core分解保留的是更新矩阵的谱；非零奇异值互异且符号固定时，可避开raw因子的坐标自由度，但重根的子空间旋转、零方向与数值约定不能只靠排序和符号消除，未锁定这些条件时不批准唯一canonical token。表示相同也不等于换基座后行为相同，实际base、缩放、target modules与特征版本仍须绑定。有限质量预测只覆盖所测checkpoint人口，按task identity检索也不证明选中了能力最佳或安全的adapter；离线adapter/标签构建、encoder训练、分解、索引与独立行为回归均计费。谱条件、域外校准或检索质量不稳时，应保留普通LoRA、来源明确的固定adapter及加载后的直接评价，而不是让weight embedding替代发布验收。<!-- source-family:SF-2026-ARXIV-2603-15990 -->

Adapter也可按条件行为而不按参数谱建立索引：固定base、prompt、seed和生成设置，比较启用LoRA前后的图像embedding差，汇总方向、强度与跨样本一致性，再用文字suffix造成的embedding差查询。[CARLoS的受限分支](https://arxiv.org/html/2512.08826v1#S3)给出了这份功能读口，但它依赖所用生成器、encoder与采样人口，不是adapter固有语义、训练来源或换基座后的行为证书。功能方向与权重表示是替代证据，不互相授予安全加载或组合资格。

预建索引需为每个adapter支付大量配对生成，原约7 A6000 GPU小时是每adapter费用，约0.09秒ranking还不含query向量制备；一致性过滤也未改善全部指标。须绑定base/LoRA缩放、全部条件与seed、embedding/聚合和筛选规则，计索引刷新、查询及加载后独立任务评价。功能支持、过滤或净预算失配时，保来源明确的固定adapter、参数索引和直接行为测试，不由较近功能向量批准能力最佳、版权/来源推断和安全组合。<!-- source-family:SF-2025-ARXIV-2512-08826 -->

### 跨 Backbone 合并前先检查谱兼容性

权重增量在同一 backbone 和坐标系中才有直接相加的语义；跨蒸馏版本或 video-diffusion 变体时，低秩方向可能代表不同功能。无目标数据的受限分支可以用更新的谱结构与刚性度聚类，先判断哪些 LoRA 可能共享子空间，再限制 routing 或 merge 范围。谱 gate 只拥有兼容性筛选权，不拥有下游质量证明。

它避免盲目合并，却可能把功能相近但谱不同的 adapter 拒绝，也无法观察真实数据上的交互。若有代表性目标数据，应优先做组合后评测；若坐标身份不明，回退独立加载。现有 exact-v1 仅覆盖作者的模型变体，不能给出通用兼容阈值。<!-- semantic-body-binding:SF-2026-ARXIV-2605-01929 -->

同一基座上的完整模型，也可以逐层决定是否支付额外对齐：先计算两份相对基座增量的 cosine，把截到非负的读数作为插值系数；对 attention 投影再按 head 间的 cosine 代价做一对一指派，其余层直接插值。[一条受限层级合并分支](https://arxiv.org/html/2511.13373v1#S3)提供这个 proposal，不把权重相似当任务可靠度：系数接近1时可以偏向一侧，零范数亦须显式处理。Head 指派必须另外核 Q/K 的共同变换、V/O 的对应轴和共享 KV 分组；分别给每份投影求最优排列，不自动保持 attention 函数。该共同坐标核验是我们的采用条件，不能补称原实现已经完成。

新增对齐还应与数学上同权的简单平均比较，而不只挑复杂基线。原式在平衡权重下的 task arithmetic 与线性平均相同，原表两行的细小差异须先解释产物或评价口径，不能作为独立机制互证；有限同基座对照也有合并后低于基座或原专家的任务。默认剪枝较差不证明所有小增量都必要，更不证明对齐本身净省费。全部父模型/基座制备与驻留、head 相似矩阵/指派、排序、加载、系数选择及独立新旧任务回归均计费，操作量估计不是端侧实测。坐标、资产身份或质价不合时，保原专家、经验证的简单平均或不合并，不由同架构、OT 名称和一个平均榜分批准功能保持与部署收益。
<!-- source-family:SF-2025-ARXIV-2511-13373 -->

如果两侧宽度或层数本来不同，仅检查更新谱还没有建立可相加的坐标。可以先在同一 stimulus 上抽取两模型的 activation，以 channel 相关性形成代价并求 balanced transport，再由各层之间的代价求 layer transport，最后把源线性权重的输入/输出轴映到目标坐标后提出融合。这是用观察到的激活对应构建迁移 proposal，不是从相关性推出函数保持；线性坐标变换成立也不保证整网功能、bias、tokenizer 或目标分布兼容。校准前向、跨层对 Sinkhorn 和融合后验证有成本，作者有限实验中更大源模型或更大混合系数也可能退步；replacement 与 residual 叙述不相容处不转成精确配方。无法建立代表性对应或任务保留失败时，独立 adapter、蒸馏或不合并继续是合理分支，而不是强行把异构权重对齐为同一功能。<!-- source-family:SF-2026-ARXIV-2602-05495 -->

建立对应后，也不必继续搬运源参数。可在同一校准输入上分别读取source base、source fine-tuned与target base的状态，用base之间的Procrustes对应，把source适配造成的activation差额表达在target坐标，再回归目标组件自己的weight/bias增量。[Ariadne的受限分支](https://arxiv.org/html/2610.32581v1#S3)由此保留target原有基底，只编译所需的局部功能变化；它不要求两个base函数等价，也不因用了activation就取得跨任意架构或任务的语义同一性。相对深度配对、token-grid插值、bridge和calibration人口仍是迁移假设。

固定target-base输入时，线性组件的增量输出可以精确写出，但各层独立拟合后一起装回网络，上游改变的输入不会自动保持原回归等式。Ridge、带bias/无bias的中心化约定与组装后行为须分别验收；activation对齐可不读标签，最终增量或merge系数的validation选择仍可能需要监督。有限相关模型家族中有迁移与组合收益，也有单任务退步，先合并再拟合不等多次拟合后合并，拒答移除能被传递更不代表安全改善。三个checkpoint、校准/可选梯度、分解求解、系数搜索与新旧任务回归都付费；对应、表示支持或组合质量不合时，保独立adapter、显式蒸馏或不迁移，不把closed form与training-free标签当无成本、精确整网保持或发布许可。
<!-- source-family:SF-2026-ARXIV-2610-32581 -->

## 与 Distillation 的边界

Distillation 让 student model 学习 teacher 的输出或中间行为，通常改变模型本体或架构。LoRA 则在同一基座上参数化增量。

二者可以组合：例如先用 teacher 生成 demonstrations，再通过 LoRA 训练 student/base adapter。但它们解决的问题不同：

```text
LoRA          cheaper parameter update and model variants
Distillation  capability transfer into a student
```

适配也可以在压缩的中间骨干上训练、再把更新交回原完整模型，而不把小模型直接作为部署student：冻结首末可适配层之间的中层，先按注意力rank/MLP channel构造emulator，异地只训练首末adapter，随后由原full中层消费这些adapter。[GradOT的受限分支](https://arxiv.org/html/2507.04455v1)把训练骨干与部署骨干分成两份资产；emulator任务有用不等梯度对原骨干精确不变，也不由其性能较低取得保密。局部Hessian近似会漏跨层项，例如ℓ=w1w2时只改w2也改变w1梯度；原目标符号与余项未闭不补等价收敛recipe。应保存原base/emulator、压缩支持与adapter位置，回插后另验任务、旧能力及真实泄漏。局部任务可退，制备与训练时间口径不同不能拼净倍率；支持样本/梯度、压缩与超参搜索、异地训练、回传和full骨干回归全付费。接口或质量失配时保原骨干LoRA、较少压缩或可信本地适配；敏感数据仍需目标威胁下已核保护，不能用plugin与emulator的分数差替代隐私验收。

<!-- source-family:SF-2025-ARXIV-2507-04455 -->

跨基座时，还可以不寻找可相加的权重坐标，而把源adapter相对源base增加的输出倾向转成监督选择：让源模型生成问答，在同一前缀下比较两条路径的`log p_adapted-log p_base`，先按响应均值选样本，再选各响应内的部分token，在目标基座新训LoRA。[这一受限行为迁移](https://arxiv.org/html/2510.04682v1#S3)传递的是筛过的示范，不是源A/B参数或完整功能。高概率比也可能来自base极低概率，不能替答案正确、知识新颖或因果贡献签字；源自己制题、标答和筛选仍可能共错。跨tokenizer需按文本span映射监督位置；对binary mask作复制/均值再重取topk，不等词表logits或语义概率质量对齐，短答案的零mask、ties和归一也须明定义。少loss位置不免整段forward/backward，移除额外discriminator亦不免源双路打分、候选池生成、分词映射及目标完整训练。应保存两源路径与目标的revision、前缀、样本/token选择和监督mask，分别验原能力与迁移任务；比例更小或局部均值更高不保证每任务更好。支持、映射或净质量不足时，保原adapter/base、可靠原数据适配或普通全token蒸馏，不把名字中的知识移植当作无损跨基座兼容。

<!-- source-family:SF-2025-ARXIV-2510-04682 -->

### 训练便宜不等于部署便宜

LoRA 减少可训状态，不保证整步更便宜。把小支路合并回完整的稠密矩阵，上线的乘加量、内存访问和 kernel 形态也未必变。若目标是部署更小的 student，还得让训练选择真的改变部署图。

[一个蒸馏分支](https://arxiv.org/html/2605.04341v1)用两种门分别控制保留的低秩分量和稠密支路的贡献。训练时把稠密结果乘以 0.4，仍可能先算完整矩阵。导出时才固定活跃 rank，按保留量决定丢掉稠密项、用截断 SVD 近似剩余项，或保留稠密权重并合并。表 2 中收紧稠密预算后，受压模块的推理加速提高，困惑度也升高；训练量是学生侧模块分配的估计，不含教师分摊成本。应把教师执行、结构搜索、转换后的能力损失和学生整机时延、显存一起比较。需要频繁切换租户时，保留 LoRA runtime 仍可能比部署多个 student 更合适。[受限证据：arXiv:2605.04341v1]

<!-- source-family:SF-2026-ARXIV-2605-04341 -->

## 联邦与个性化：先定义聚合对象，再核通信

单次合并的坐标问题，在多轮参与和异构 rank 下还会叠加历史与参与者状态。完整 delta、任意 A/B 坐标、子空间 projector 和本地保留项不是同一种上传对象；通信节省必须与服务端重建、广播和逐端质量一起核算。

联邦训练还引入了坐标身份问题：同一个低秩权重增量可以由多组 `A/B` 因子表示，直接平均客户端因子会把任意坐标选择误当成更新语义。回想前面两侧因子同时改号的例子。若只需知道单位向量 `u` 张成哪条直线，可以传投影矩阵 `uuᵀ`，改成 `−u` 后矩阵不变。可沿着同一条直线，把输出放大一倍和缩小一半也会得到同一投影。**投影消除了选基的歧义，却没有编码完整更新。** 所以还要在共同坐标里比较各方具体想改多少。

一个受限分支让客户端用 projector 描述更新子空间，服务端只在共识子空间与共享参考坐标中聚合，再从同一 server state 读出各客户端所需 rank；聚合 owner 持有的是 gauge-invariant update identity，而不是任一客户端的因子坐标。<!-- semantic-body-binding:SF-2026-ARXIV-2605-06733 -->

它避免恢复 dense delta，却增加子空间估计、参考坐标漂移、稀疏参与和异构 rank 的误差。共识不足、非 IID 行为回归失败或参与者可信边界不成立时，应回退 dense-delta aggregation、同构 rank 或不聚合的独立 adapter。exact-v1 的 GLUE、SuperNI、稀疏参与和异构 rank 实验只支持作者设置，不证明恶意参与、隐私约束或任意任务下都优于 FedAvg。

通信紧张时，因子交换还可以与服务端的聚合空间分开：客户端只上传部分因子增量，server先分别重建各客户端的`BA`再求平均，随后截成低秩表示，交替只广播一个因子的稀疏变化。[这一受限联邦分支](https://arxiv.org/html/2510.04601v1#S3)避免直接平均A/B引入的交叉项，却把dense物化、SVD与本地基线同步留给聚合端；它不保证非IID目标无冲突。元素幅值乘另一因子的相关范数只是局部importance，剪掉多项后的相消、任务loss与留存能力仍须另验。固定一个因子后用伪逆求另一因子只得到其列/行空间内的投影，两个目标各低秩也不使这一步能精确恢复任意新目标；不能把交替单因子更新当作无损全rank广播。因而需共同保存聚合前后基线、参与者/稀疏mask、截rank与发送相位，分别核重建误差、各端任务和真实wire。FP32值加bitmap的载荷不按BF16计算精度折价，少字节也不保证更快：本地训练、dense重构、SVD/伪逆、同步与网络全计费。带宽收益不足、子空间失配或质量退步时，保完整delta/全因子交换、较低稀疏度与独立adapter，不由原数据留本地批准隐私或全部client无遗忘。

<!-- source-family:SF-2025-ARXIV-2510-04601 -->

若服务器需要精确聚合异构 rank 的 LoRA 更新，又不愿先物化每个稠密 `B_i A_i`，可以纵向拼接各 `A_i`、横向拼接各 `B_i`，只在一侧乘客户端权重。拼接后的乘积等于各端完整增量的加权和，不会引入分别平均因子产生的跨客户交叉项。前提是各端从同一轮、同一基座和对应层坐标出发，LoRA 缩放须共同固定或并入一侧。[原对照](https://arxiv.org/html/2409.05976v1#S3)每轮广播拼接因子，由客户端应用 `BA` 后重新初始化自己的训练因子。精确性属于本轮聚合计算，广播和临时形状按参与 rank 之和增长，实际更新秩可以更低。还要分别核上行、广播、客户端应用增量及后续任务质量。需要压缩时，截断后重新验证误差。作者的少轮次实验不能当作任意客户端数的通信上界或隐私承诺。

<!-- source-family:SF-2024-ARXIV-2409-05976 -->

如果下一轮还要在相同 rank 上继续训练因子，可以将完整平均与低秩状态的差额存到基座里。[FedEx-LoRA v1](https://arxiv.org/html/2410.09432v1#S4)同轮客户端以同一基座、层坐标和 LoRA 缩放出发，先取各端 `B_i A_i` 的算术平均，再减去 `mean(B_i) mean(A_i)`。把按同一缩放处理的差额写入下一轮共同冻结的基座，均值因子接着本地训练，即可在实数计算中恢复本轮所需的完整平均。与拼接后重置训练因子的路径相比，这里要共同版本化修改后的基座和继续训练的因子；残差分解与广播规模可随参与者增大，客户端仍承担更新基座的费用。三客户端的小模型结果不授任意参与方式、质量或隐私。基座或因子不同步、残差预算或实际误差超限时，保留完整增量聚合与独立适配。<!-- source-family:SF-2024-ARXIV-2410-09432 -->

端侧资源不同时，还可保持低秩方向数而缩小因子的输入列和输出行，将训练/交换支集限制在各client的坐标mask内；这与删掉若干rank-one项是两种预算。[受限联邦dropout分支](https://arxiv.org/html/2510.12078v1)让server按已知位置补零再聚合因子，补齐shape却不恢复未训练信息，也不使平均A、平均B的乘积等于各端BA的平均。Mask、因子坐标、参与人口、优化状态和资源选择须共同绑定，分别验端侧训练、聚合后的实际更新与各client质量，而不是把代理资源最优当任务最优或隐私证明。较大dropout和部分任务仍会退步，资源分配的光滑/局部相似条件也不授任意non-IID泛化。全部基座前反向、mask/补零、资源求解、因子驻留与真实通信和独立回归均付费；mask支持、聚合误差或净预算失配时，保留同构adapter、更低dropout、独立适配或逐端完整delta聚合，不由少上传元素批准无损联邦训练。
<!-- source-family:SF-2025-ARXIV-2510-12078 -->

异构 rank 还可用另一种分支分开“继承完整函数”与“本轮能训练多少参数”：把全局 `BA` 展开为 `R` 个秩一项，客户端只选择 `r_i` 项训练，其余项临时 fold 到冻结的本地基座。因此在本轮更新前，冻结项与可训练项相加仍恢复完整全局增量；减少的是可训练支集，不是把初始有效函数截断到 `r_i`。这个代数分解没有增加普通 LoRA 的函数类，也不等于因子坐标不变或训练后函数保持。[Fed-PLoRA v1 §3.2–3.5](https://arxiv.org/html/2602.16936v1)的服务端按每个秩实际参与的客户端分别平均 `A/B`，仍留下乘积协方差和参与人口差异，不能继承上面的 gauge-invariant 聚合或零聚合误差。原文把协方差范数界为两个偏差范数之和的式子也不能作保证：单秩标量两客户端取 `A=B=±3`，协方差为9而所写上界为6。只保留初始化完整函数／子集训练接口，不采用该错误界；质量仍需按任务、参与集与 rank 验收，原文配置表和描述的 rank/模型身份冲突不转成确定 recipe 或全场景优势。它保留较小 uplink，却要广播完整 `R`、维护临时 buffer 并付出 dense fold 计算；不分享原始数据也不提供隐私证书。带宽或临时内存不允许、坐标不可靠或回归失败时，截断/同构 rank、完整 delta 聚合和独立 adapter 仍是合理选择。<!-- source-family:SF-2026-ARXIV-2602-16936 -->

个性化也可保留两份同时学习的增量，而不让每份本地适配都进入全局平均：冻结base，分别维护global与personal LoRA，本端前向共同消费两者，通信只聚合global路径、personal状态留本端。[受限双adapter分支](https://arxiv.org/html/2510.12741v1#S3)还在单因子坐标与输出表示上分别加软分离约束；因子接近正交不等完整BA更新正交，feature相似度低也不证明功能、信息或隐私独立，不能由本地驻留取得保密保证。应绑定base、两份adapter/optimizer、参与者与轮次及各软罚定义，分别验共享收益、个人回归和组合consumer，而不只看跨client平均。有限静态参与实验里仍没有所有client共同最佳，未闭的归约与零范数规则也不补成hard projection。双增量的前反向、personal常驻、全局交换、选参和独立各端验收均付费；共享/本地分工、数值或质量失配时，保留单global adapter、独立personal适配或完整本地基线，不由少通信参数和软正交批准普遍解耦与任意新client迁移。
<!-- source-family:SF-2025-ARXIV-2510-12741 -->

参与者也不一定每轮回到同一份全局模型：可以让各client保留自己的上轮聚合base，本地训练后只取相对该base的本轮增量，再按与peer增量的相似性为每个接收者分别组合。[受限个性化对照](https://arxiv.org/html/2509.12697v1)支持这种历史保留与本轮共享的分工，不证明各自变化后的base仍有相同功能坐标，也不使LoRA因子差天然gauge-invariant；直接cosine除以行和还可能遇到负权重、零和或零向量，未明确guard时不能作为可靠聚合recipe。它增加逐client状态、两两比较和server聚合成本，有限全员同步实验也不认证异步、掉线或隐私；应分别验收每个域的收益/退步、更新坐标、参与人口和完整通信/驻留费用。权重定义、任务回归或净预算不合时，保留已验全局聚合、完整delta或独立adapter，不以数据未出端和平均分较高批准全部client。
<!-- source-family:SF-2025-ARXIV-2509-12697 -->

个性化联邦适配还要分开“本端允许训练哪个expert”与“前向可以读取哪些expert”：若每端只更新被分配的一份LoRA，却从全池自由Top-k选择，指定expert可能根本没有进入支持集；允许更新不等于本次前向实际使用，更不保证非零梯度。一条受限分支保留全M份expert的读取，将router扩为2M−1个槽，其中M槽映射到本端指定expert、其余M−1槽各映射另一expert，再取Top-M；只要映射正确且槽互异，选择不可能全避开指定expert，合并重复贡献后实际使用的独立expert数仍可在1…M之间变化。这是支持集约束，不是复制出M份参数、必有有效梯度或执行量自动下降；executor仍需明确重复expert是否只计算一次。原文的[有限机制与对照](https://arxiv.org/html/2509.15087v1#S4)只支持静态客户端和固定分配，router上传/聚合的正文与伪码交接未完全一致，任务分数也有持平和反退，不能把平均收益唯一归于可变expert数。全部expert广播/驻留、router与选择、实际kernel、初始适配/聚类、本地训练与通信均付费，少量trainable参数不代总成本或隐私。映射、路由state、任务回归或预算不合时，保留显式固定支持、普通Top-k、独立router或单expert，不由本地更新权限批准任意异步参与与全局收敛。

<!-- source-family:SF-2025-ARXIV-2509-15087 -->

联邦异构 rank 还应分完整 Δ 平均与 low-rank prefix 再分发：完整 Δ 原本同坐标，可以合法平均；成对旋转 factor 不改 Δ，不能单凭换基改变 matrix aggregate。[受限 prefix 对齐分支](https://arxiv.org/html/2611.07598v1#S3)用共同 reference prefix 替换 local basis 再重建，改变的是实际 update 并丢 residual；coefficient-space SVD 可 exact 重构这份已改变的 aggregate，却只旋转 warm-start global span，不会扩大可达支持。prefix 稳定与保 local update 是不同目标，须保存 reference/span、rank/gauge 与 residual，计 server QR/SVD、warmup 和完整质量回归；支持或费用不合时保 raw-Δ 聚合/原协议，不由 consistency score 签行为保持或任意 non-IID 收敛。
<!-- source-family:SF-2026-ARXIV-2611-07598 -->

跨client个性化还可把不同projection的增量交给不同所有者，而不把一份完整LoRA平均后发给所有人：Q/K适配参与全局聚合，V/O适配留本地，并对共享与私有更新施加软正交约束。[受限联邦多模态分支](https://arxiv.org/html/2607.12111v1#S4)用这种分工限制通信和相互干扰，但正交不认证语义独立、信息私密或旧能力保留；它与冻结Q/K的ICL分析也不是同一机制。更新所有者、target modules、rank及base revision须共同保存，payload减半仅限所比较等维/等rank配置，不能从公式推所有模型总通信减半。有限client/任务、训练与量化口径尚有限制，全部本地训练、聚合、传输和新旧/个性化回归都计费；相容性或净质量不合时，保完整共享LoRA、独立本地adapter与原checkpoint，不由小payload批准全局最优或隐私保证。<!-- source-family:SF-2026-ARXIV-2607-12111 -->

### 参与者退出时，投掉一个方向够不够

单独给商户训练、从未合并也从未用于其他训练的适配器，可以按版本找到并撤下，连同副本和缓存一起失效。若两台设备反复交换低秩因子，撤下某台的本地文件就晚了一步：另一台可能已带着它的影响继续更新。

[一项去中心化方案](https://arxiv.org/html/2606.22878v1)让每台设备固定自己的输入基 `U_i`，只训练和交换 `B_i`。沿用本章列向量约定，写成 `ΔW_i=B_i U_iᵀ`。新设备加入时本地初始化，这一步不改其他设备的因子。若设备 `u` 退出，先尝试从留存设备的增量中去掉与它的输入基对齐的部分：

```text
ΔW_i' = ΔW_i (I − U_u U_uᵀ)
```

这里按附录 A 对高斯矩阵先做列正交归一；只按正文的独立高斯采样，`U_u U_uᵀ` 一般不是正交投影。即使列正交归一后也只能直接推出 `ΔW_i' U_u=0`。若两组基斜交，投影后的行还可能离开原输入支集；只改 `B_i`、固定 `U_i` 未必能精确表示这一步。例如留存设备只能写 `[a,0]`，从 `[1,0]` 中投掉沿 `(1,1)ᵀ/√2` 的分量，剩下 `[0.5,−0.5]`，已不在允许的集合里。

即使两组基完全正交，也要分清**删掉哪个方向**与**谁曾影响这个参数**。做一个两设备、单输出的手算：`U_i=e₁, U_u=e₂`，取两个不同的坐标轴。原来 `B_i=0, B_u=2`，一次等权混合后 `B_i=1`。留存设备现在写出 `[1,0]`，投掉第二个方向后仍是 `[1,0]`。若从未收到退出者的更新，本次混合前后的本地系数原可都是零。这个反例只用到了邻居混合规则，说明方向去除不等于消除了历史影响。

因此投影至多提供校正起点。原方案将保留、加入与待遗忘样本上期望的响应分开；退出设备的数据已不可用，后续分布式梯度步骤不能直接最小化其中的遗忘项。它按**层组**分配校正资源，以经验 Fisher 最大特征值乘投影后各设备梯度平方范数的平均值作优先级代理，用来安排本地步数、近端约束与通信。这个分数既不是贡献者的重要性，也不测量删除是否完成。

作者在六设备稀疏网格上把早、中、晚三组 rank 设为 4、8、16。仅退出、校正 60 轮的表 III 中，完整策略、统一策略、只调拓扑的最终事件校正差距 `E_FU`（越小越好）分别为 0.39、0.42、0.43，归一化总成本分别为 0.83、1、1.14。只按优先级调整通信边的密度，反而比统一策略更贵、差距更大；完整策略的轨迹也有振荡。实验设置列出 Qwen-7B 问答与 ResNet-18/CIFAR-100，表 III 未单列对应骨干，不能把这些数字指定给其中之一，或读成真实墙钟加速。理论上比较的是事件损失距最优值还有多远，但分布式设备并不能直接算出该最优值；表中读数也不是精确删除证明。<!-- source-family:SF-2026-ARXIV-2606-22878 -->

实际要保存事件前后成员、基、混合记录和所有派生版本，分别验留存任务、新任务、退出后的目标行为，并与未纳入该贡献的可信重训路径比较。投影、校正、通信、验证与必要的重训都要付费。若不能定位受影响的变体或验证撤销要求，先停用并隔离相关版本，只能切到确认未受影响的版本或从干净起点重训。行为抽查不能替代正式的删除或隐私保证。

## Continual LoRA 需要把 Program Memory 与共享权重分开

连续把新任务写入同一 LoRA 会产生干扰，而为每个任务永久保存完整 adapter 又让检索和存储线性增长。Program memory 可以把可复用的参数更新单元作为有身份的程序保存，在新任务到来时检索、组合并再适配；共享 backbone 保持稳定，memory owner 管理程序来源、兼容性与淘汰。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13162 -->

检索错误、组合冲突和 memory 膨胀会把遗忘转化为路由故障。现有 continual-learning 结果只支持所测任务序列；兼容性或 held-out performance 下降时，应回退独立 adapter、rehearsal 或重新训练，不把未知程序自动写入长期资产。

持续适配也可在每个阶段同时保留两条写入职责，而不只把旧 adapter 当待检索的 bank：冻结基座与已学分支，新专用 LoRA 学当前任务，并以旧合作分支的输入因子子空间作为软正交参照；新合作 LoRA 则读取当前真样本与旧模型生成的旧问题伪标签。[受限双路回放分支](https://arxiv.org/html/2511.13351v1#S3)先对同一可用图像多次生成旧问题答案，再按重复项投票或句向量平均相似度选较自洽的伪样本，只把这些额外监督送入合作路。图示由基座和各旧/新分支共同回答，不依赖已知 task ID；这不同于 query 检索整份 adapter，也不同于联邦共享/私有两路的通信分工。

旧合作子空间只是历史梯度的代理，因子软正交不保证整个更新无干扰；共同错的伪答案也可最自洽。应绑定可用图像人口、旧模型版本、生成/筛选规则、两新分支的训练与共同读出，再分别验旧能力和新任务；没有旧标签不等没有视觉支持需求。原式的因子乘法维度、目标方向与历史求和未闭，不据文字补成唯一可运行配方；有限固定任务序列也有去掉一组件后单项更高的反侧。所有多次生成、语义编码/两两比较、双路训练和累积驻留、真实旧新支持回归均付费，作者局部时间估计不授净省费。支持、保留或预算失配时，保独立 adapter、可信 rehearsal 和原 checkpoint，不由低秩、冻结或筛后伪标签批准无遗忘与领域事实正确。
<!-- source-family:SF-2025-ARXIV-2511-13351 -->

按记忆保存 adapter 时，还可让 query 决定整份参数混合，而不先把原文检索进 context。一条[受限参数记忆分支](https://arxiv.org/html/2504.21239v1#S3.SS3)为每条材料分别训练 LoRA 并保存 base 表示 key，以 base 近末层的 query 表示匹配这些 keys，得到全层共用的 softmax gate，再对各完整低秩增量作加权和。这个 gate 不是逐 token 任务真值，参数隔离也不阻止 query 检索干扰；尤其 gate 依赖 base 前向的后部表示，而消费者使用修改后的各层权重，原文没有闭合 gate 取得后对原 prefill states/KV 的复用时序，不能据“复用已有表示”推定没有额外开销的单次前向，也不替作者补双 pass 实现。应把 base/key/adapter、query 特征取得、gate→adapted forward 及 KV 状态身份分别保存并实测费用；每记忆一 adapter 的容量、训练、混合以及先生成记忆再答题的 iRAG 都付费。单模型小数据与有限 MMLU 切片不授全部旧能力保持、组合必成或真实脑机制；匹配/时序或质量成本不合适时，保留固定 adapter、可核原文的 RAG、独立参数 bank 与 base 回退，不把生成出的记忆当独立事实证据。
<!-- source-family:SF-2025-ARXIV-2504-21239 -->

另一条不保存任务 bank 的分支，把保护对象放回完整权重增量，而不是分别惩罚 LoRA 因子：当前任务训练 `ΔW=AB` 时，以此前累积的 empirical diagonal Fisher 约束 `vec(ΔW)`；任务结束后在当前模型上用 full-weight gradient 的平方估计本任务统计，按声明 decay 累积，再将 `AB` merge 到基座，下轮重新初始化低秩因子。[受限实现接口](https://arxiv.org/html/2602.17559v1#A2.SS1)因此只保留更新后的 dense 权重与同坐标 Fisher，不是前面的初始化 `J₀` Gram，也不保留可独立撤回的旧 adapter。状态数量对任务数恒定，不等总内存或计算恒定：full-space gradient、dense diagonal、正则与 merge 都有费；CIFAR-100 同侧估计对照中该分支额外6GB、最终87.91%，分别估计因子 Fisher 为4GB/86.41%，无 Fisher 的塑性98.86高于该分支97.99，不能称零遗忘或免费保护。ViT-B/16、B128/r10/20epochs之外的完整硬件、precision与生命周期费用未披露，有限分类序列不授开放式生成保证；长序列 Fisher 退化、数据复杂度与低秩容量不足仍会损害塑性。应共同版本化基座、增量坐标、估计人口、decay和任务序列，分别验收保留与新任务学习；统计漂移或预算/行为回归时，独立 adapter、rehearsal校准或原共享更新仍是合理回退。<!-- source-family:SF-2026-ARXIV-2602-17559 -->

增量坐标固定后，还要决定旧能力的代价近似到哪一层：各向同性给每个坐标相同代价，对角近似能区分各坐标的敏感性但不考虑联动，Kronecker 近似用层内输入和反传梯度两侧的统计表示联动，并不等于精确 Hessian。估计要绑定旧样本人口和初始权重版本；这些额外因子增加估计、驻留和训练成本，也不保证更好地保留旧能力。[Bayesian PEFT v1](https://arxiv.org/pdf/2402.12220v1)的 OPT-350M 对照只用 20 个样本估计曲率时，Kronecker 分支比对角分支的 MNLI 分数更高，旧切片困惑度却更差。新任务与旧能力应分别验收；旧数据不足、预算不合或保留退化时，仍可用较简单的正则、独立 adapter 或原 checkpoint。<!-- source-family:SF-2024-ARXIV-2402-12220 -->

历史Fisher也可以不进入当前任务的训练正则，而在训练后决定新增量该合入多少：先得到当前任务的低秩Δ，再同时近似旧任务在原权重点附近的损失增加、以及新任务在自身端点附近的损失增加。一条[受限视觉持续学习分支](https://arxiv.org/html/2611.04931v1#S4)以历史与当前的empirical diagonal Fisher，逐元素用`λF_new/(ΣF_old+λF_new+ε)`缩放Δ后merge；它区别于一个全局merge系数，也区别于前述训练中保护。逐元素调制却可能提高完整增量的rank，能写回dense基座不等仍保留原rank、可单独撤回的LoRA资产。

这份局部解依赖两端一阶项可忽略、对角曲率代理和历史统计可复用；factor训练收敛不自行保证dense权重驻点，empirical Fisher也不自动等于Hessian。当前minibatch分组扰动不能冒充旧任务replay，有限ViT分类序列仍有遗忘；另加普通SAM还可反退。逐任务统计、dense对角状态、额外前后向与完整新旧任务回归全部付费，较低显存或单份部署权重不证明总训练更快。端点/统计失配、保留或新任务质量不合时，保普通merge、训练中正则、独立adapter或可信rehearsal，不把该局部代理升级为全局最优、零遗忘或LLM通用保证。<!-- source-family:SF-2026-ARXIV-2611-04931 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-07494:start -->
Continual VLM 不应把固定 MoE adapter pool 当作永久能力目录。训练面要独立拥有 expert evolution：何时复用、扩展、冻结或淘汰 expert；推理面只根据版本化 task prototype 提出 sparse selection，并保留 frozen base 的 zero-shot fallback。分权能限制遗忘和无关 adapter 干扰，却会造成 pool growth、prototype drift、错误 task identification 与额外路由成本；识别或预算不可靠时回退固定 adapter、共享 LoRA、rehearsal 或 frozen base。 [受限证据：arXiv:2605.07494v1]
<!-- semantic-body-binding:SF-2026-ARXIV-2605-07494:end -->

有当前任务数据时，expert扩张还可先问新更新在已有pool之外需要多少方向，而不为每个任务固定同一rank。一条[受限MCIT分支](https://arxiv.org/html/2606.02502v1#S4)先在临时LoRA上warm-up，对更新作SVD，再同时按谱值和对历史LoRA输入子空间的残余筛选新增rank；文本语义先提出group，组内视觉centroid另决定expert混合。几何残余只是容量proposal，不等未掌握能力；冻结旧expert/centroid也不冻结加入新expert后的归一竞争，soft正交罚项不提供无遗忘保证。不同插入模块/预算、格式转换的信息差异与部分任务反退限制其比较，全部warm-up、SVD/QR、编码/路由、pool驻留和新旧任务回归均计费。方向筛选、路由或总预算失配时，保留固定rank、独立adapter、可信rehearsal与base回退，而不让参数更少替协议或能力保持签字。<!-- source-family:SF-2026-ARXIV-2606-02502 -->

持续任务不必为每个阶段永久留下新adapter，也可以把‘学会这次任务’与‘是否值得保存新容量’分成两个阶段：先用当前数据训练新增adapter与head，再冻结这些参数，只学习跨其所用层共享的保留标量，以任务loss和稀疏费用决定整份新adapter保留还是丢弃，旧adapter与旧gate不动。[受限保留门分支](https://arxiv.org/html/2606.28117v1#S3)因此先支付新增学习，再判断存储资格，不是提前识别了语义新颖性或只为新任务按需付费；该门也不是逐query路由。冻结旧参数不阻止新容量改变后续读出竞争，较少adapter仍可能增加遗忘；不同正则点的保留集合也未形成严格嵌套，不能从一次门值读出真实低秩冗余。全部新adapter/head训练、冻结后的门学习、超参和任务序搜索、驻留与新旧任务回归均计费；选择不稳、旧能力或净预算不合时，保独立adapter、固定容量/可信replay与原base，不让删掉一份新参数批准未来不再需要它或无限持续学习。<!-- source-family:SF-2026-ARXIV-2606-28117 -->

语义prototype还可能把需要不同响应协议的任务放进同一组，因而格式信号的取得方式也属于路由合同。[ProtoAda的受限分支](https://arxiv.org/html/2606.02576v1#S4.SS1)用训练target的长度、token分布和模板统计构造格式码，部署时不读target，而由输入侧描述预测此码，再与图文表示共同提出group。必须分开验oracle格式码、预测码误差与实际group/协议结果：code cosine高不保证正确路由，task均值训练也不自动覆盖单query或新格式；token-id统计更要绑定tokenizer。按group投影保shared增量、另存低秩residual只是参数组织，Frobenius最近点不等语义兼容或无遗忘，周期合并/删残余仍须行为回归。有限任务/预算与表内人口不一致不授普遍优越，全部target统计、编码器、预测器、检索/组合、存储维护和新旧任务验收均付费；格式不可预测、prototype漂移或维护不合时，保留显式协议分组、独立adapter与可信rehearsal，不由语义相近自动批准共享。<!-- source-family:SF-2026-ARXIV-2606-02576 -->

task prototype 适合仍有任务样本可校准路由的条件；若持续接入的是同一基座的任务模型而非可重训 router 的数据，扩张每任务 expert 会浪费容量，直接合并又可能抹掉差异。一个更窄的选择是先把各模块的任务权重增量截断为低秩子空间：输入/输出子空间的投影重叠只负责提出“合并已有 expert 还是新建”的候选；推理时再以当前中间特征对 expert 输入子空间的投影匹配提出路由，并用跨模块的共同任务来源约束可连通路径。这样把 expert 演化、输入时选择和跨层一致性拆成三个状态，而不是让参数化 gate 在缺少任务数据时继续假装已经校准。<!-- source-family:SF-2026-ARXIV-2604-22464 -->

子空间相近只是参数几何代理，不保证功能、标签或安全语义相同；输入投影匹配也不是任务真值。截断 rank、合并阈值和每层候选扫描会改变容量与推理代价，任务来源约束还能错误剪去跨任务有用路径。受限证据只来自连续到达的 CLIP-ViT 图像分类任务模型与 accuracy/backward-transfer 比较，没有生成式 MoE、真实流量路由延迟或长期漂移验收。若有可信任务样本，原 task-prototype/learned gate 可以直接用 held-out 行为校准；若没有，则这种无额外路由训练的分支仍须以功能回归、容量和延迟作为提交门槛，失败时回退独立 adapter 或 frozen base。

task prototype 之外，路由资产还可以按输入重建误差组织，而不要求每个新任务都对应一份新 adapter。一个受限分支在每层保存 reconstruction discriminator 与 adapter 的映射：先训练本阶段需要扩张的残差 adapter，再冻结这些 adapter、用稳定后的中间特征训练本阶段 discriminator；即使某层复用旧 adapter，也新增 discriminator，以记录上游变化后的特征分布。于是多个 discriminator 可以指向同一 adapter，路由银行的增长与参数容量增长是两件事；这里的 ReLU down/up 残差 adapter 也不能直接当作可合并的 LoRA 乘积。<!-- source-family:SF-2026-ARXIV-2601-09512 -->

这种分工只把重建误差当作输入分布的代理。训练时用误差的均值、标准差归一化后判断是否扩张，推理时却以各 discriminator 的原始重建误差选最小者；校准人口、上游特征版本与 discriminator→adapter 映射必须一起管理，不能把两种比较当成相同 gate。冻结旧权重不会阻止新 discriminator 抢走旧任务的路由，银行仍随阶段线性增长，每层和每个迭代步的扫描、训练与存储都要计费。有限模拟 VLA 的容量/质量切片并不支持所有任务零遗忘、encoder-only 普遍最优或实际 20 Hz 控制 deadline；路由回归、预算或校准不通过时，原 task-prototype/固定 adapter、rehearsal 或 frozen base 仍是退路，动作执行与物理安全由 Ch26 的控制闭环另行验证。

独立任务adapter也可能各自在本任务分类良好，却在跨任务共同读出时给旧类错误高分；仅保存adapter并不使它们的特征可直接比较。一个替代分支先保存各任务各类feature的均值/协方差，再采Gaussian伪feature训练共享的projector mixture，将各任务表示映到共同读出空间；部署仍遍历已保存任务adapter，选择分类entropy较低的校准feature。[这份有限分类对照](https://arxiv.org/html/2512.09441v1#S3)分开了任务学习、跨任务校准和输入时选择，不是合并权重、保存真实旧样本或获得任务真值。Gaussian近似会失配，低entropy也可自信错；统计与adapter随任务增长，遍历费用没有因小projector消失。须绑定基座、任务/类映射、feature坐标与统计版本、采样/校准目标和全部候选读出，支付旧统计、伪样本、共享校准、各adapter前向与新旧任务回归。统计、任务选择或预算不合时，保原任务adapter、可信rehearsal/显式任务ID与frozen-base回退，不由exemplar-free或共同空间批准无记忆、无遗忘或隐私保证。<!-- source-family:SF-2025-ARXIV-2512-09441 -->

### 冻结与隔离参数之后，仍须验收旧消费者

初始化继承也不能解释持续适配后的全部保留收益。比较 LoRA 与 full fine-tuning 时，同时改变了低秩参数化、更新支集与基座冻结；若要把较少遗忘归给低秩本身，还需 classifier-only、浅层 adapter 和逐步解冻的控制，而不只看两者总分。在有限序列 encoder 实验中，强冻结的非标准 LoRA 分支也接近标准 LoRA 的保留效果，这削弱了低秩结构是唯一原因的解释，却不证明冻结比例拥有跨模型的安全阈值。

`arXiv:2603.27707v1` §3–6 的主五 seed、全验证四任务结果与冻结/表征探索分开：较少遗忘伴随最终新旧任务平均精度下降，扩到六任务后低平均仍掩盖一个旧任务的大幅退步。Centroid similarity 和冻结参数比例不是行为保留证书；任务顺序、训练/调参预算、target modules 与各任务质量都须保存。更多冻结减少可塑性，也可能无法学好新任务；新旧能力/费用不合适时，保留 fuller update、独立 adapter/replay 或较短适配序列并重新回归，不让低 rank、冻结基座或较高表征相似度代替验收。<!-- source-family:SF-2026-ARXIV-2603-27707 -->

保留预算也可先放在旧任务的输出函数，而不把参数更新的rank当遗忘rank：固定旧checkpoint的Jacobian，在局部线性、MSE与从旧参数偏移的ridge、且新任务优化达到相应解时，旧输出漂移由跨任务kernel、新任务kernel的正则逆与新任务residual共同决定。[受限谱分析](https://arxiv.org/html/2606.18024v1#S3)中的residual需要新任务标签；漂移虽落在旧Jacobian的像里，集中于少数主方向还需谱衰减及residual对齐，不能从像空间或标题推出普遍低秩遗忘。可保存旧probe/logits与有限输出eigenmodes，惩罚其投影变化，但正交补未受罚不等共享参数下免费可塑或全部旧行为受保。固定线性`f=Wx`的`JJᵀ=I⊗G`不由MSE改CE而消失；CE改变loss/闭式训练动力学，若另把f定义成softmax概率才改变Jacobian，二者不能混作kernel失效解释。probe覆盖、局部线性和kernel drift均需另验，较少遗忘也可伴最终accuracy反退。Jacobian/SVD、旧probe/参考存储、训练/选k与旧新逐任务回归全部付费；谱/对齐不稳、漂移过大或质量失配时，保独立adapter、可信replay、较宽约束与原checkpoint，不由少量谱方向批准未知新任务风险预言或LLM零遗忘。<!-- source-family:SF-2026-ARXIV-2606-18024 -->

### 保护输入方向、输出函数与参数步是不同约束

保持预算也可以先写在旧输入的二阶统计上，而不保留全部旧样本或只惩罚单个因子的正交性：对冻结特征的线性读出累计散布矩阵，取其最小特征值对应的少量正交方向作为固定输入侧basis，只训练另一侧系数；当前任务先得到一份短暂全读出更新，再把它投影到该basis作初始化。[一条受限桥层适配分支](https://arxiv.org/html/2511.11421v1)将“哪些旧输入方向少动”与“沿这些方向怎样学习新任务”分开，任务结束后合并增量并更新累计统计。它选的是旧特征投影最小的近零空间，不是给未来旧类或所有网络行为找到精确安全子空间。

把旧特征写成列向量 `x_i`，累计散布为 `S=Σ_i x_i x_iᵀ`。若只沿一个单位输入方向 `u` 更新，读出增量为 `b uᵀ`，旧样本的输出变化平方和就是 `Σ_i ‖b(uᵀx_i)‖² = ‖b‖² uᵀ S u`。把 `u` 展开到特征向量上，`uᵀ S u` 是特征值按坐标平方加权的平均，最小值正是最小特征值。因而选尾部方向保护的是**同等写出幅度下、这批旧特征上的累计输出变化**。若新任务也恰好依赖旧样本最常用的方向，保护越严，适配就可能越难。

对同一旧特征矩阵，实际漂移还乘上可训练系数的尺度：基上的尾能量小，不保证任意幅度更新都小，更不消除新类竞争或classifier读出变化。应共同绑定冻结encoder、累计特征人口/散布、basis与rank、试训增量/初始化、最终projection及原型/候选分类器；无图像replay也仍保存历史统计和类状态。原有限分类器还用视觉/文本混合原型与辅助候选筛选，合并低秩增量不等整条推理无额外状态或算量。特征生成、统计/分解、oracle短训、系数学习、原型重算/筛选和新旧逐类回归均付费；旧输入支持不足、更新过大或净质量预算失配时，保较小步长/较窄更新、独立adapter、可信replay与原checkpoint，不让低尾谱或“safe”命名代签零遗忘。

<!-- source-family:SF-2025-ARXIV-2511-11421 -->

输入侧保护也可按新校准 activation 的主子空间 Q 划分更新支路：限制 dense 更新不读取 span(Q)，另以谱参数支路学习该区域，而不只按原权重右奇异方向划界。[FORA 的有限对照](https://arxiv.org/html/2606.31092v1)使保护对象从 weight-space 转为 activation-space，但只约束 dense 支路，谱支路仍会改变这些输入响应，不能称 capability 冻结。起点是用 5000 条样本做 LoRA 专化后 merge 的 checkpoint 而非 raw base，有限骨干/单能力与 500–1000 校准样本不验证 domain shift；也不采用未正交化 union basis 的未来公式。activation 采集/分解、双支路学习与旧新 consumer 回归均计费；支持漂移或质量失配时，保留独立 adapter、可信 replay 和原 checkpoint。<!-- source-family:SF-2026-ARXIV-2606-31092 -->

持续适配还可在原模型的SAE坐标中分开“哪些读数应少动”与“哪些读数至少移动”，而不只惩罚参数或输出函数漂移。按当前任务的冻结基座激活幅值与decoder邻近性提出mask，再对当前/基座坐标施加保护drift和最低movement的hinge，[受限continual对照](https://arxiv.org/html/2606.26629v1)提供这条替代约束面。最低移动不等有效学习，decoder相似也不是语义同一；当前输入上的保护不认证未见旧任务，字典盲残差仍可能漂移。将二次drift再平方并非原EWC等价特例，不从不同选择/层人口的probe宣polysemantic唯一因果。旧新任务/格式回归必须分开，单seed样本bootstrap不替训练不确定性；字典/参考/每五步SAE计算、mask与选参回归全付费，共享dictionary不漏算。支持、适配或旧行为不合时保独立adapter、可信replay/较简单正则与原checkpoint，不由mask小或replay-free批准零遗忘。<!-- source-family:SF-2026-ARXIV-2606-26629 -->

持续适配还可以把更新面的选择细化到同一子层的“特征激活端”和“写回端”，而不只比较整层LoRA与全量微调：固定词表读出、embedding及Norm，分别试验仅训attention projections，或仅训MLP的gate/up而冻结down，再以同一任务序列验新任务和旧消费者。[受限多模态对照](https://arxiv.org/html/2510.08564v1#S3)支持这种可塑性/保留的替代分支，不把冻结down解释为冻结输出函数；attention改变后续MLP输入，gate/up变化也会经原down写回。数字token代理只是在指定人口与生成prefix上的输出偏好读数，后任务恢复亦不证明概念从未改变；层增量投到logit后的范数不能独自认证知识位置或唯一遗忘因果。应保存实际trainable mask、固定读出、任务顺序/数据和每阶段新旧逐任务结果，区分单任务收益、后续遗忘和最终平均；有限骨干仍有明显held-out回退，更保守冻结也会学得更少。全部子层前反向、选择/诊断、可选蒸馏及原消费者回归均费，少trainable参数和无需replay不等净省费或通用保持。更新面、旧行为或净质量不合时，保原checkpoint、独立adapter、可信replay/正则或较宽更新，不由固定写回矩阵、局部bias曲线和平均恢复批准零遗忘、完整因果分解与部署安全。

<!-- source-family:SF-2025-ARXIV-2510-08564 -->

低秩适配双塔表示时，还要把“保留了什么”绑定到具体读出：原文本编码器与提示下的 zero-shot、新任务训练的分类 head，以及在冻结适配后特征上重新训练的 linear probe，是三个不同消费者。图像编码器改变而文本编码器冻结，既可能改变视觉特征的可分性，也可能使原图文坐标失配；重训 probe 能利用新坐标，却不证明旧图文关系已恢复，zero-shot 下降也不独证视觉知识被擦除。[有限 CLIP 特化对照](https://arxiv.org/html/2509.14921v1#S5)中，同一 CIFAR-10 的原提示与新 probe 均相对各自 base 回退，但幅度不同；域内更高分、较低 rank 或冻结基座都不能替代这三路验收。任务 head、类别/标签人口、损失、数据与模型 patch/容量同时变化时，不把回退唯一归因于类别数或低秩参数化，部分大模型连本域任务也退步。适配、head/probe 重训、提示选择与 target/retain 回归全部计费；原读出或新任务不合格时，保留原 encoder/独立 adapter、可信 replay 或更窄更新，不以一次重训分类器的高分签发通用能力、隐私或部署安全。

<!-- source-family:SF-2025-ARXIV-2509-14921 -->

行为保留还可以在监督位置上约束输出形状，而不只限制更新方向：对冻结基座与适配模型，都移除真实target token并按剩余概率质量重归一，再把基座到适配模型的条件KL加入原CE。它避免直接惩罚target概率上升，但共享参数仍会耦合其它位置；普通全KL分解还含`1−p_base(target)`权重，去掉该权重已经改变目标，不能把收益唯一归因于mask本身。[受限单阶段适配对照](https://arxiv.org/html/2605.29498v1#S3)支持这种可塑性/保留分账，目标任务也有反退，保留语料PPL不证明全部旧能力无损或连续学习不遗忘。基座把target质量推近1时，剩余归一不稳，须保存排除阈值与实际人口；参考模型、监督mask、KL方向、lambda及基座/adapter精度共同定义训练身份。完整基座前向、双模型驻留和搜索都付费，少adapter参数不消除这些费用。数值、目标质量或保留回归不合时，保留原CE、经校准的全KL/独立adapter与原checkpoint，不以更低retain-PPL批准部署。<!-- source-family:SF-2026-ARXIV-2605-29498 -->

继承也会保留不希望保留的行为：如果基座已被投毒，干净下游数据上的高准确率与低秩更新，都不能证明触发器已经被遗忘。此时应把更新的强度和方向，与 rank 分开审计，并分别验收 clean utility 与触发条件下的 attack success。[受限的 RoRA 分类实验](https://arxiv.org/html/2601.06305v1)尝试用基座 dropout、谱方向的 soft penalty 与层级缩放增强干净任务更新；它不是已知 trigger subspace 的 oracle，也不能由预训练谱或一个缩放阈值保证去除后门。谱分解、参数搜索和额外训练有成本，过大缩放还会破坏 clean utility；只有在两类人口及实际配置上重新验证后才能采用。未可信的基座不能靠换一个 adapter 自动变可信，可信基座适配或全量微调仍应作为需要独立重测的对照，而不是被宣布安全的回退路径；这些有限分类结果也不授予通用聊天模型的遗忘或安全保证。<!-- source-family:SF-2026-ARXIV-2601-06305 -->

持续写入新概念时，更新支集还应与保持支集分开：先从概念样本的caption特征和cross-attention参数幅度提出候选mask，排除有限校准prompt共同选中的参数，再只更新当前概念mask与对应special token；对当前mask和历史概念mask并集的交集，分别向上一阶段权重与原基座施加软范数惩罚。[受限概念适配分支](https://arxiv.org/html/2510.02296v1#S4.SS3)把历史碰撞位置显式留下，而不是将少量更新或不保存独立LoRA当作自动零遗忘。有限校准交集不识别独立通用/概念功能，冻结其余参数也不冻结新token和共享计算后的行为；重叠处两个reference可能互相牵制，较低正则值不能替所有旧概念和zero-shot任务验收。有限组合对照有收益，但CLIP平均与挑选代表样本不证明逐对象身份/绑定或全部顺序保持，单概念图像对齐亦有反退。历史mask、token、旧/原reference、校准caption、prior图像与全部适配/采样回归都计费；融合前额外memory/time为零不等训练和驻留零费，单concept更新比例也不承诺无限历史常数存储。mask、校准人口或retain质量失配时，保留独立adapter/原checkpoint、较窄更新或可信replay并重测，不由参数少、fusion-free或旧参数未动批准功能无损和净加速。

<!-- source-family:SF-2025-ARXIV-2510-02296 -->

Top-k 也可以只限制写入，而不截断 forward 的读取：在一份固定容量 adapter 中，前向累加全部 r 个 rank-one atoms，训练时才由当前特征、方向相似性与历史使用统计提出少数未锁 atoms 的写集；session 内固定输入侧 V，另以 active/inactive Gram 软罚减少方向碰撞，跨 session 只在经验特征补空间重置未锁 V，已 consolidate 的 U/V 必须成对锁住。[这条有限持续学习分支](https://arxiv.org/html/2611.03513v1#S3)保留了旧 atom 的读取，却不由固定输入下的 pair 不变推出上游变化后整网无遗忘，也不使经验重要性分数成为真实知识标签。永久锁定仍会耗尽可写容量，固定 adapter 参数量不等没有历史统计或全系统恒定内存。真正的 inactive 冻结还须落实到参数写事务与 optimizer state：raw-gradient mask 或衰减并不自动消除旧 Adam moment 的更新，也不保证实际步长同比缩小；论文以原始梯度位移写出的界不能直接授给 Adam，未核代码又不能反过来断言实现已违反。证据限 ViT class-incremental 序列与有限 ordering seeds，单独 scene/Gram 也有反退，不授 LLM、无限流或全任务支配；路由、统计、Gram/nullspace、训练及新旧消费者回归均计费。容量、写集或旧行为不合时，保原 adapter、可信 replay、独立分支或可验扩容，不由 read-all 或少写参数签发免费保持。<!-- source-family:SF-2026-ARXIV-2611-03513 -->

更新哪些层、哪些旧输入仍有用，以及应保持谁的输出，也可成为三个独立选择。对同一用户的旧序列与追加新交互的完整序列，一条[受限增量适配分支](https://arxiv.org/html/2511.16414v1#S4)按hidden-cosine变化提出每样本最敏感层，再按票数只更新部分层的LoRA；独立轻量序列模型在新数据上适配，删掉旧交互中的低相关项，把保留旧项与新项共同交给更新，同时在未活跃用户旧输入上向原模型输出施加KL。层选择、训练人口与保持参考因此共同定义本轮适配，不是只减小rank，也不是从模型删除旧知识。

Cosine差异不是知识位置真值，变长hidden的对齐、原loss记号与精确配方未闭处不能自行补齐；局部随机选层消融支持该选择，却不证明唯一因果或所有旧用户不遗忘。过滤过多、过强KL或太窄更新都可能损害新旧质量，应分开报告活跃与保留人口、时间切分、候选负样本及完整更新预算。原有限推荐对照的参数节省不等墙钟总费下降，过滤器训练、两份序列forward、旧模型KL与全部回归仍计费，parallel也不免费；该方法不提供隐私删除或通用用户记忆保持保证。选择、对齐或质量失配时，保较少过滤、普通LoRA/独立adapter、可信replay与原checkpoint，不由低cosine、少更新或平均指标批准安全持续写入。<!-- source-family:SF-2025-ARXIV-2511-16414 -->

共享方向还可以沿训练阶段累积，而不预设同一组 basis 永久覆盖任务。一个受限的视觉—语言 prompt 适配分支，将各层低秩 projector 增量分成归一化矩阵方向和 scalar 幅度；每个阶段冻结此前方向，只重新学习旧幅度并加入新方向，晚期新项还可使用更低 rank。这固定了旧方向的坐标，却没有固定其作用：旧幅度变小甚至为零仍可改变预测，累计方向存储也不会因晚期 rank 下降自动恒定。[有限 CLIP 对照](https://arxiv.org/html/2603.09493v1)还联合原模型输出正则，部分任务反退，不证明无遗忘或把收益唯一归因这条更新规则。历史保存与累加、prompt 投影、参考前向和调参都付费；旧任务回归、方向失配或累计预算不合算时，应保留普通静态 LoRA、独立 prompt 适配与逐任务保留验收，而不是用冻结基座替代行为检查。<!-- source-family:SF-2026-ARXIV-2603-09493 -->

持续阶段的低秩更新还可把“保留旧方向”改成“禁止新更新进入旧方向”：从既有参数增量提取声明的列空间，构造固定的正交补投影，并把它放进新低秩分支的 forward，使训练梯度也受同一可行子空间约束；先自由训练、最后才投影是另一个优化问题。这里限制的是参数方向，不是原输入或旧行为的无损保留，累计方向须保持有效秩与正交条件，不能把相减的矩阵一律当成投影。[有限冻结分类头对照](https://arxiv.org/html/2604.12526v1)支持比较这两条路径与保留／遗忘取舍，却不由可行梯度推出真实局部极小、零干扰或法律删除；反向融合后的忘记类仍可被识别。随着阶段增加，可用补空间会耗尽，SVD、投影状态与全部适配／回归都付费；空间饱和、原行为退步或投影资格未过时，保留独立 adapter、增加可验容量、replay 或普通更新，不让静态 merge 代替旧任务和新任务的共同验收。<!-- source-family:SF-2026-ARXIV-2604-12526 -->

保护对象也可以是基座矩阵指定的奇异三元组，而不是历史增量的列空间。设原矩阵W选定左右正交向量U_k、V_k，将可训练增量参数化为`DeltaW=(I-U_k U_k^T)BA(I-V_k V_k^T)`，就同时有`DeltaW V_k=0`与`DeltaW^T U_k=0`；因此这些原向量及对应奇异值仍满足新矩阵的两侧关系。只限制一侧不能取得这份双侧资格，forward参数化也不同于任意optimizer更新后再投影。[OPLoRA的受限代数与任务对照](https://arxiv.org/html/2510.13003v1)支持这条矩阵层接口，却不保证它们更新后仍排在top-k，更不保证非线性整模型的旧知识、任务或安全行为无损。近似SVD还会使理想零泄漏变成残差，须保存被保护的原W、k、分解精度/误差和两侧约束；有限任务中亦有保留指标不如对照。分解、投影因子、训练与新旧任务回归均计费，固定增量可merge不等适配免费；子空间近似、容量或旧行为失配时，保留原checkpoint、独立adapter、replay或较弱约束，不由保几个矩阵方向签发全网无遗忘。

<!-- source-family:SF-2025-ARXIV-2510-13003 -->

把约束放在梯度上时，还须验最终参数步，而不是只验送入 optimizer 的方向。若先把 task gradient 投到某个 calibration 子空间的正交补，再由 AdamW 作逐坐标预条件、momentum 和 decay，实际 step 一般不再留在该补空间；例如方向 (1,−1) 原与 (1,1) 正交，不同坐标缩放后即可失去正交。因而若设计依赖硬约束，须另核最终 step/optimizer state 或参数化可行域，而不能把 raw-gradient projection 当成已实施的零干扰证明。[SafeAnchor v1 的有限安全适配](https://arxiv.org/html/2604.17691v1)还用样本 empirical Fisher、软回注、参考 KL 与重复 probe/repair，它们只定义该人口上的保护代理，不认证完整安全语义或独立 holdout 泛化。方向估计、投影/SVD、参考前向、probe与repair都付费；新旧任务或攻击回归不足时，保留原 checkpoint、独立 adapter/replay及行为门禁，不由保留比率或原probe恢复签生产安全。<!-- source-family:SF-2026-ARXIV-2604-17691 -->

### 低秩更新还可以避开 Skill-critical Subspace，但 Probe 不是能力真值

<!-- semantic-body-binding:SF-2026-ARXIV-2605-24549:start -->
普通 LoRA 让任务梯度在选定低秩空间内自由更新，目标兼容且回归充分时最简单；当知识注入开始损害既有 reasoning
skill，约束才从“rank 是否足够”变成“更新是否穿过能力关键方向”。一种条件分支先冻结模型，用 singular-vector
feature probe 标记 skill-critical subspace，再约束 LoRA 增量在其外部或低干扰方向中学习。probe 只提出保护区域，
最终能力保留仍由独立回归集拥有验收权。

两阶段投影增加 probe 数据、谱分解和训练成本；分布失配或表征旋转会保护错误子空间，也可能压掉新任务真正需要的
方向。exact-v1 只支持作者模型、任务和消融中的 PALoRA 分支，不证明 reasoning 能被固定线性子空间完整表示。probe
稳定性、知识获得或 held-out retention 不通过时，应回退普通 LoRA 加全量回归，必要时停止注入或选择更可隔离的
adapter/全量训练方案。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-24549:end -->
<!-- source-family:SF-2026-ARXIV-2605-24549 -->

持续适配后再合并模型，还可以保留少量旧任务代表的逐层hidden，按其与当前表示的kernel相似分配层级合并权重，而不重新读取全部旧raw样本。[RECALL的受限分支](https://arxiv.org/html/2510.20479v1#S3)由此把旧任务支持从raw replay变成另一份持久表示资产；“data-free”只限合并时不再访问旧raw，不等于不曾选样、编码或保存旧信息。代表选取、hidden所属checkpoint/层/样本顺序、kernel与归一和合并目标须共同绑定；表示相似也不会自动对齐不同模型的参数坐标、tokenizer或函数，原同架构实验不能批准任意expert互换。保存和刷新表示、全部新任务训练、层级评分/物化及新旧任务回归均计费，单一任务顺序与局部退步不授零遗忘或通用memory预算。旧支持缺失、坐标不兼容或保留质量不合时，保独立adapter、可信replay与原checkpoint，不让高kernel分或免raw重读自行签发语义保持。

<!-- source-family:SF-2025-ARXIV-2510-20479 -->

任务依次加入同一基座时，坐标对齐还可以服务于方向受限的组合，而不只服务于平均更新。先对 `B` 和 `Aᵀ` 作薄 QR，再对小型中间矩阵作 SVD，能在保持 `BA` 的前提下取得 balanced factor 表示；重根子空间仍可能留下旋转自由度，不能称为唯一的能力坐标。把这些因子堆叠后，耦合矩阵的旧 block 保持冻结，新技能只训练自己的 read row 与 diagonal，旧输出对新输入的 write column 保持零。这样明确了谁可以读取已有输入方向、谁不可以改写已有参数贡献项；它与独立 adapter 是不同的组合分支，也可以在验收后折叠为单个增量。[受限机制：READ Eq1–3／Algorithm 1](https://arxiv.org/html/2609.31600v1)

权限限制不等于旧任务函数严格不变：新输出因子仍能把读到的旧输入方向贡献到总输出。即使旧 block 完全冻结，取同方向的秩一旧／新因子，并令新 diagonal 为零、新 read coefficient 非零，总 projection 也会增加一个非零项。因此必须分别验收“旧参数项没有被写入”和“组合后的旧任务行为保持”，不能继承原文的广泛精确保留保证。该训练仍消费阶段任务的联合数据；作者有限分类配置存在旧任务退步，开放式生成和更大技能 bank 未验证。Canonicalization、耦合矩阵的平方存储增长、未折叠执行和组合评测都有成本，fold 的数值接近也不是 bitwise 等价；旧任务回归失败时，独立 adapter、已验证静态组合或目标数据重新校准仍应保留。
<!-- source-family:SF-2026-ARXIV-2609-31600 -->

顺序学新类时，还可分别控制task间与task内平均：前者只平均feature extractor、保旧classifier行并添新类，后者沿本阶段checkpoint平均，再定期将相对公共base的位移投回预算球。[受限Merge-and-Bound分支](https://arxiv.org/html/2511.21490v1#S3)中的epoch级投影不等逐step clipping或限制整条训练路径，参数近也不认证同loss basin；BN需保旧running stats并付额外数据pass，不能只交权重均值。Task顺序、共同初始化/classifier映射、checkpoint与投影时钟、BN和replay支持须共同保存，分验旧类保持、新类适应与最终阶段，而非仅跨阶段均值。全部旧样本/训练、checkpoint驻留、平均/投影和BN回读都计费，毫秒合并不代全训练；稳定指标与新类质量已有反向取舍。坐标、状态或净质量失配时保独立模型、可信replay/正则和较保守平均，不由有界位移、共同base或局部低费批准无遗忘和LLM普遍迁移。<!-- source-family:SF-2025-ARXIV-2511-21490 -->

## 从参数 Recall 到请求内临时更新

### Parametric Recall 可能由少量顽固 Token 决定

LoRA 的 rank 和 target modules 描述可更新的空间，总 loss 汇总拟合误差。它们都不能说明一条序列为什么仍无法被精确复现。
在 exact-token recall 任务中，平均 token probability 可能持续改善，而整条序列成功率在少量 stubborn tokens
越过决策边界后才突然变化。由此可把 uniform token update 精化为：

```text
measure token-level recall margin
→ freeze or down-weight already-stable tokens
→ preserve gradient on stubborn tokens
→ re-evaluate sequence-level exactness and forgetting
```

它解决的是 easy tokens 反复占用梯度、甚至被过度强化的问题，却新增 threshold、mask churn 与局部记忆过拟合。
普通 instruction tuning、语义等价输出或开放式生成不应追求 exact-token recall；uniform objective 在没有可靠
token attribution 时仍更稳。How LoRA Remembers? 的作者实验只覆盖单一 8B 模型与 greedy decoding，所观察到的
约 `0.5` probability boundary 不能外推为跨 scale、sampling 和任务的普适定律，parametric recall 也不等于
reasoning 或 generalization。

看同一正确前缀下的三个候选，目标是第一个。概率为 `(0.40,0.35,0.25)` 时贪心解码选对；换成 `(0.40,0.45,0.15)`，目标概率和该位置的损失都没变，却会选错。应看目标与最强竞争者的差距。目标概率超过 0.5 足以独占第一，但不是必要条件。还要从真实起点解码：若前一步选错，后面在正确前缀下测得的差距不再描述当前请求。

### 从持续改写共享权重到可检索的临时参数更新

持续 post-training 最直接的做法，是让每批新文档继续更新同一份模型权重。它在知识规模有限、更新经过统一验收且允许周期性发布新 checkpoint 时最简单；当文档持续到达、不同请求需要不同知识或必须撤销单份材料时，所有更新累积在共享参数里，会把遗忘、冲突与回滚边界混在一起。RAG 把知识留在模型外，避免累计 weight drift，却不能获得参数适配对下游行为的全部影响。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-15734:start -->
一种中间分支把每份文档产生的低秩 gradient/update 预先计算为带 `base model、document、objective、optimizer 与 revision` 身份的 artifact，存入索引；请求到来时只检索相关更新，在隔离的模型视图中临时应用，响应结束后丢弃或回滚。这样把共享 checkpoint 的发布权留给训练控制面，把 query-specific adaptation 降为可撤销的运行时派生状态。若原始 language-modeling gradient 只擅长重构文档，还需要用独立 query/task contract 训练检索与更新映射；命中相关文档并不自动证明更新方向对当前任务有用。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-15734:end -->

该路径用 gradient bank 容量、检索误配、临时权重物化、并发隔离和供应链审计换取可撤销适配。错误 update 可能污染一个请求；同一坐标下的固定加性 delta 可以交换相加，但组合行为仍可能冲突，若逐步重算梯度或改变 optimizer 状态，应用顺序还可能改变结果。因此 runtime 必须限制 rank、norm、作用层和生命周期，并在质量或安全 gate 失败时回退 base model、RAG 或经完整训练验收的持久 adapter。知识稳定、请求共享度高或每次临时更新成本过大时，定期训练并发布普通 LoRA 仍然更合理。

<!-- source-family:SF-2026-ARXIV-2602-09719 -->
预先存储更新适合可复用的文档知识；若适配信号来自当前请求自身，则可以另走临时在线分支：每个 query 初始化独立的 Q/V LoRA，用 prompt 的 next-token NLL 做少量梯度步，响应后丢弃，基座权重保持冻结。更新幅度也不必是统一常数：用冻结基座首、末层的 pooled hidden 与当前步号，预测每层 Q/V 的非负 learning-rate scale，再控制本请求的低秩更新。这个控制器离线通过“适配后答案损失”学习，因此训练需要 gold answer；部署只读取 prompt，不能把训练监督误写为请求时已知正确答案。具体实现用一阶元梯度忽略 Hessian 项，学到的是受测任务中的更新策略，不是 prompt NLL 下降必然改善条件答案的证明。

<!-- source-family:SF-2026-ARXIV-2602-09719 -->
这条分支把检索预计算更新的成本换成请求内 forward/backward、optimizer 状态与控制器求值，还增加控制器训练、版本匹配和输入信任边界。非负 scale 只限制步长符号，不认证梯度方向正确；受测 Natural Questions 条件已有生成质量反退，且固定步长与动态方案的基准 learning rate 不同，不能宣布所有层控制普遍优于充分调参的统一更新。因而临时 adapter 必须有明确的初始化、并发隔离、步数与 norm 预算以及 discard/rollback 边界；若请求成本、质量或安全 gate 不满足，应退回冻结基座、RAG 或已验收的持久 LoRA，而不把在线适配发布为共享能力。

若更新不在响应结束后丢弃，而跨episode保留事件buffer和adapter，就须把“什么值得写”与“写多少”视为有反馈的两个控制量。一条[受限持续适配分支](https://arxiv.org/html/2606.26806v1)用当前surprise和已声明goal的embedding相关性选择事件，再经buffer/replay、LoRA内循环与L2 consolidation写入；这些更新又改变下一次surprise和后续gate，选择器与actuation并非独立。写入次数相同不等总梯度步或暴露量相同，较小参数漂移亦不认证用户隔离或行为保持。匹配continuation只支持held-in的卸载后行为，不能升级独立新用户/开放任务；matched gate跨模型可反转，缩步还会改变未来写入数，目标恢复可与sibling contamination同时饱和。应记录base/adapter、用户与episode、事件选择、每次inner步数/幅度和buffer生命周期，另验旧新用户、无关目标与失效撤销；surprise/embedding、buffer/replay、全部更新/检索和独立回归均付费。支持、漂移或隔离不合时，保外部版本化memory、显式preferences、原adapter与经独立验收的发布边界，不把本地写入收益当作RAG普遍失能或生物记忆证书。
<!-- source-family:SF-2026-ARXIV-2606-26806 -->

持续更新也可以把快速学习参数与部署参数分开：冻结base，用fast LoRA在当前数据及replay上更新，再将其轨迹写入slow EMA LoRA，推断读取base加slow，而不直接发布最新fast。[SuRe的受限分支](https://arxiv.org/html/2511.22367v1)另用当前序列的平均NLL选择buffer内容；这份surprise只决定存什么，不是Bayesian信息增益或真实新知识，评分在更新/插入前后也构成不同variant。已知task边界、配额和score版本应与两份adapter、EMA初值/时钟及部署consumer共同保存，高loss噪声同样可能被过采样，无逆概率修正也不等无偏replay。固定EMA会降低部分瞬时波动却增加滞后，不继承原文未成立的随样本数误差必归零、任意有限buffer必有正遗忘界或更强EMA一律更好保证。全部打分/历史数据维护、replay forward/backward、双adapter驻留与旧新任务回归均付费，较小buffer或平均分改善仍有分项反退；数据支持、慢分支滞后或净质量失配时，保随机reservoir、较弱平均/当前已验adapter与独立旧能力回归，不由低NLL或slow名称批准无遗忘和可共享安全更新。

<!-- source-family:SF-2025-ARXIV-2511-22367 -->

## Private PEFT 的选择器要绑定隐私账与更新生命周期

在每一步 private training 中重新按带噪梯度选择样本或模块，会让 selection 与隐私状态反复耦合；完全随机选择更容易核算，却可能把有限预算花在低价值样本上。一个条件分支先由 private data 通过差分隐私机制产生 synthetic artifact，这一步已经消耗 `(ε_syn, δ_syn)`；selector 只读取该 DP synthetic artifact，并在最终 private LoRA/PEFT update 前冻结。对已发布 DP artifact 的 selection 是 post-processing，本身不额外消耗隐私预算，但后续私有微调仍消耗 `(ε_ft, δ_ft)`，总账必须组合两阶段的 `ε/δ`，不能把 selection 的零增量误写成整个流程免费。

这条路径用 synthetic-to-private transfer 假设换更定向的预算分配。selector 可能编码合成数据偏差，在最坏噪声下失稳，或过滤掉稀有私有行为；两阶段 `ε/δ`、邻接定义、合成机制与 selector revision 任何一项缺失都使 privacy claim 不可复算。transfer 或 robustness Gate 失败时，应回退随机/公开 selector、更保守的 DP-SGD，或不进行私有适配。现有证据只支持作者设置，不能证明任何冻结 selector 都保持效用或隐私实现正确。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-17432:start -->
以[先选层、后私有微调的方案](https://arxiv.org/html/2605.17432v1)为例。先用不含私有信息的任务提示生成公开候选；在本地依赖私有数据筛选、标注候选，这才花掉 `(ε_syn, δ_syn)`。只把这份受保护的合成数据分成训练集和验证集，对不同层组合分别试训临时模型，在匹配后续噪声尺度的最坏方向扰动下比较表现，再冻结选择。反复试训要付计算费，但只用这份发布物选层仍是后处理。若又回到私有验证样本挑赢家，原后处理论证就断了；最终私有更新仍需和前段合并核算 `ε/δ`。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-17432:end -->

一次冻结并非唯一合法的生命周期；只要每次选择所读的信息都有合适的隐私保证，也可采用持续选择。在 DP federated LoRA 中，若不同层和轮次适合的更新因子不同，可以不再固定全层同一模式或预设交替表，而让 A/B component 的激活选择成为逐层、逐轮演化的训练控制状态。这是自适应分支，不表示固定 schedule 本身无效。

[一个逐层选择方案](https://arxiv.org/html/2605.05769v1)问：本轮只许更新一侧时，哪一侧更可能降低损失？将候选因子沿其梯度 `g` 走 `−ηg`，用局部二阶展开估计下降量，除以正学习率得到分数 `‖g‖²−(η/2)gᵀHg`，其中 `H` 是对应曲率。相同梯度范数下，沿步向的正曲率越大，预计下降越少。原方案跨客户端平均分数、跨轮平滑，预热时交替，之后按温度调节选择概率，并非每轮必选最高分。

隐私审查要沿分数的输入倒查。附录的后处理论证要求分数能由已保护的输出算出。只说 Hessian 和带噪梯度来自同一批数据，并不能推出前者是后者的函数；若另读私有样本求曲率，须另外证明它被保护并纳入核算。Selector 只能消费已经纳入 DP accounting 的 curvature/statistics，server 保存 selection revision、privacy accountant 与 aggregation identity；选择漂移或预算不足时回退固定 component schedule、同构 adapter 或 dense-delta aggregation。

结果覆盖 GLUE、SQuAD、CIFAR-100、Tiny-ImageNet、严格 DP/non-IID 设置与作者比较组；不证明恶意客户端、任意 privacy definition 或所有 backbone 下无额外隐私成本。 PLATFORM-SECURITY 拥有 privacy threat/accounting；TRAIN-LORA 拥有 component-selection mechanism。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05769 -->

### 把隐私保证与记忆变化的对照分开

前面的 DP 分支回答隐私预算怎样组合；下面的对照要求则提醒，观察到较少记忆本身并不能替代 DP guarantee，也不能把所有差额归给参数化。两类判断仍须各自保留证据边界。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-28479:start -->
记忆减少的经验结果与隐私保证需要不同的对照。相同样本数和 epoch 下，增大有效 batch 会减少 optimizer 更新次数；若 DP 配方同时改变 batch、量化与更新次数，就不能把全部记忆差额归给噪声机制。一份[受限对照研究](https://arxiv.org/html/2606.28479v1#S4)另将非私有基线提前截到相近更新次数，观察到这一步已能复现相当一部分 canary exposure 的下降；再分别比较量化、batch 与 DP 配方，而不是用 raw→完整保护栈的单一差额解释机制。Matched-update 也不是完整因果隔离：提前停止会同时改变训练时长与样本暴露，不能由此证明每一步的独立作用，更不能推出 DP 没有价值。

Pseudonymization 则先改变模型见到的标识符，须分别攻击原标识符与替代值，避免把攻击目标被移走误当成模型已不记忆。上述研究限于小模型、结构化安全记录及所测 canary/攻击；经验曝光、任务效用与按声明邻接关系核算的 DP 保证仍须分账。额外训练控制、双目标攻击与独立效用验收都有成本；需要正式隐私保证时，不能用少量样本上较低的记忆读数替代已核的私有机制，隐私定义与发布权限仍由安全章节负责。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-28479:end -->

## Checkpoint 与可复现性

Adapter artifact 至少需要绑定：

- Base model identity 和 exact revision。
- Target module names 与 tensor shapes。
- Rank `r`、`alpha`、dropout 和 initialization。
- Tokenizer、chat template 与 training objective。
- Adapter weights 和可选 optimizer state。
- Merge state、quantization config 与 compute dtype。

只保存 `A`、`B` tensor 而不保存 base identity，可能得到 shape 可加载但语义错误的模型组合。

拿保存前的短单逐层比一次。先关掉支路，核基座输出 `(4.125,2,1)ᵀ`。若误装同形状的单位矩阵，第一维先变成 3，再装正确的适配器也只有 3.25。基座正确时，加载一次应得 4.375；若已经合并又开了一次支路，就成了 4.625。量化例里也出现过 3.25。这个例子的量化基座恰好就是单位矩阵，连关闭支路后的输出都一样；要看量化前原件的版本与内容摘要、导出记录和实际加载的格式，才能区分两条来源。还要选一条 `Ax` 非零的输入检查加载次数，否则开两次支路也看不出差别。保留一份校验过的原件，回退时重新装载；不要指望从已舍入的合并权重减掉增量就能无损还原。能重复前向也只解决了推理重载，继续训练还要恢复优化器、步数、随机状态和两张订单所处的数据进度，见[第 35 章](./35-checkpoint.md)。

随着 adapter 从单一 low-rank delta 演进到 block-granular、跨层共享、data-routed 或 orthogonal update space，
artifact contract 还要保存 method/schema revision、router/projection state、weight-tying、TP layout、conversion
history 与 backend compatibility。一个库“支持某方法”只证明 implementation 已进入对应 release，不证明各方法
在同一 model/data/hardware/precision/SLO 下可互换。PEFT 0.19.0 的 release family 说明生态正在扩大这种选择面，
同时也暴露 lossy conversion、schema proliferation 与 patch-level identity；成熟 LoRA 在 portability、审计和
mixed deployment 上仍是合理默认。

显式 adapter 同样需要区分“冻结更新”和“身份一致”。把 teacher adapter 冻结，只限制训练更新；各 rank 从本地副本读取时，即使全部加载成功，也可能读到不同 tensor 内容，使共享训练目标混入不同 teacher。只捕获加载异常的 fail-fast controller 看不到这种无异常差异。一个构造期检查先按稳定的 key、dtype、shape 与 bytes 计算内容摘要，再交换 adapter name→hash；不一致就拒绝继续构造，而不是等待 loss 暴露漂移。

[UniRL 的受限修复](https://github.com/Tencent-Hunyuan/UniRL/pull/575)检查的是已读 CPU tensor，实际 materialize 后的载入仍稍后执行且不由 rank0 广播；摘要不包含 adapter 配置，因此相同 hash 不认证完整 teacher 函数、缩放规则或最终 GPU 状态。这增加读取、hash 与小 collective 的成本，CPU/Gloo 双进程 synthetic 负例也不是完整 GPU 训练验收。共享不可变副本仍可使用简单加载基线；下载或挂载停滞没有抛错时，还须另有超时与失败传播，不能用内容一致性检查承诺无 hang。<!-- source-family:SF-2026-GITHUB-UNIRL-PR575 -->

## 本章在知识树中的位置

```text
pretrained base
-> SFT or preference objective
-> low-rank parameter update
-> LoRA / QLoRA adapter checkpoint
-> merge or dynamic adapter serving
-> Model Registry / runtime policy
```

本章承接[第 29 章的 SFT objective](./29-sft.md)，改变更新空间、训练状态与模型资产成本，而不是重新定义监督。接下来的[第 31 章 RLHF](./31-rlhf.md)转向“示范之外如何表达相对偏好”；它可以选择 LoRA 或全量更新，两者不是前后替代关系。[第 35 章](./35-checkpoint.md)继续处理 adapter checkpoint 的恢复和 lineage；Part V 处理动态 adapter 的执行，Part VI 处理其资产治理。

## 从机制演进到系统设计

LoRA 从一次小规模参数更新演进到多租户、持续变化的 adapter lifecycle 后，低秩矩阵不再只是训练参数，而是带 base revision、objective、贡献者和撤销语义的独立 artifact。事件发生后，校正优先级还要和层组、当时的成员及预算一起记录。去中心化或边缘场景还要求系统明确谁拥有 contribution、怎样合并、参与者退出时如何 unlearn，以及何时需要重训。

细粒度 adapter 提高复用和个性化，却增加组合冲突、base 漂移、merge 顺序和 provenance 成本。校正或 unlearning 只有在目标 contribution 可定位、效果可验证时才可提交；普通质量回归可以回退仍获授权的旧 adapter。若是贡献撤销未核清，隔离租户本身不能撤销混合过的更新，旧 adapter 也不能继续照常服务；应停用受影响的资产，切到无关版本或从未受影响的基座和获准数据重新适配，必要时再做全量微调。参数更少不等于 runtime、registry 和安全状态更简单。

## 自检问题

1. LoRA 为什么不等于对原权重直接做 SVD？
2. `A`、`B` 的 shape 怎样保证 `BA` 与 `W_0` 对齐？
3. 参数量小例子为什么不能直接推出整模型显存比例？
4. 冻结 base weights 后，哪些计算和 activation 仍然存在？
5. LoRA 与 SFT objective 分别位于哪个层次？
6. Rank 与 target modules 分别控制什么？
7. QLoRA 比 LoRA 额外减少了哪类状态？
8. Merge 与动态 adapter Serving 各有什么系统代价？
9. 多个 adapters 数学可组合为什么不保证行为兼容？
10. Adapter checkpoint 为什么必须绑定 exact base revision？
11. 若把短单输入改为 `(2,2,1)ᵀ`，为何一步后的支路也没有改变输出？只用这条输入能检验是否重复加载吗？
12. 保持短单的原始输入，若输出第一维从 4.375 变成 3.25，怎样区分换错基座和先量化基座？
13. 若退出设备的输入基与留存设备完全正交，为什么仍要查历史混合和派生版本？

## 小结

LoRA 用 `BA` 低秩因子表示任务更新，显著减少 trainable parameters、gradients、optimizer states 和每任务 artifact。它保留基座模型的大部分计算，并以受限更新空间换取成本与资产复用。

QLoRA 继续压缩冻结基座存储，merge 与动态加载则把训练选择传播到 Serving。LoRA 的完整系统价值不只在“参数少”，而在 base、adapter、objective、checkpoint 和 runtime 之间形成可管理契约。

在订单任务里，只有独立判断质量与旧能力达到要求、全步成本也合算时，小 adapter 才比完整更新更合适。如果真正欠缺的是在两个都能放行的答案里选出更有用的一条，改 rank 不会补出比较信号；这由[下一章 RLHF](31-rlhf.md)处理，更新仍可用本章的 LoRA 或全量方式。

## Review notes

- `SF-2023-ARXIV-2312-03415` — [Daily 2023-12-08](../../papers/2023/12/08/README.md)，来源窗 12-07 BJT，[v1 原 PDF](https://arxiv.org/pdf/2312.03415v1) §2/Eq.1–4/Table 1、§3/Table 2，2+2+3=7。采用相同 LoRA 函数的前反向计算图选择与中间量取舍；不把前反向表当作完整训练步、质量或推理对照。未复现代码。写前已独立核验，实际写后见当日报告。

- `SF-2025-ARXIV-2501-09767` — [Daily 2025-01-21](../../papers/2025/01/21/README.md)，[精确 v1](https://arxiv.org/html/2501.09767v1#S4) §§4.2–4.4、§6。只采用 token 块参与与残差保留的内存分工，不采用保持梯度、通用端到端提速或服务 KV 删除；未复现。

- `SF-2025-ARXIV-2507-04455` — Tesla，Daily2025-07-09窗July8；R54 exact-v1§3/Alg1/4/T1～4/A3/B1～2复用，2+2+2=6，仅emulator训练→原full消费adapter交接深入。保1500支持梯度/KFAC、Eq1/7符号与跨Hessian反例、任务反退/97+8与96min不可拼/全费；不采一般gradient-preserving或保密，未核实现复现。PRE/SAVE/完整自读/同solePOST后到。

- `SF-2025-ARXIV-2507-04300` — Tesla，Daily2025-07-09窗July8；R45 exact-v1PDF§2.2～2.3/3/T1/4复用，2+1+2=5，仅instructionhidden target/无instruction输入→指定层最小范数更新差额深入。保Gram可逆/小范数放大、Qwen2.5-1.5BI/4090/两fact与有限旧题/无完整retention和全费；不采brain类比/无遗忘/普适学习，未核实现复现。PRE/SAVE/完整自读/同solePOST后到。

- `SF-2025-ARXIV-2507-07580` — Daily2025-07-12；exact-v1 §3–7必要，2+1+2=5，仅activation-weighted inverse-free初始化求解gap深入。保rank/gap、欠定/正则和基座补偿身份、分项反退，不采T5 Avg印式或Serving提速；未核实现复现，PRE/SAVE/自读/POST依本日实际层。

- `SF-2025-ARXIV-2507-05964` — Daily2025-07-10/Jul09BJT；exact-v1 §3.1–3.4/§4/A-B-C必要，2+1+2=5，消费sole R27；仅去噪时刻选择同因子rank支集gap。保train/infer同mask、高噪声小rank、SVD起点补偿非全程正交、SDXL25concept/H100/b1/LoRA500对800step与rmin-fidelity反侧/全费；不授静态merge、普遍最优或无遗忘，未核代码/复现。

- `SF-2025-ARXIV-2507-05807` — Daily2025-07-10/Jul09BJT；exact-v1 §3.3/E4–5/§4设置结果消融，2+1+2=5，消费sole R24；仅非线性函数均值的通道拼接恒等/宽度相加差额。保CLIP/DINO/11集/2–16shot/3090/K8、训练超参支路全费、ID弱收益/scale反退，不授原rank压缩或免费ensemble；未核代码/复现。

- `SF-2025-ARXIV-2507-05346` — Daily2025-07-10/Jul09BJT，exact-v1 Adapter Retrieval/Experiments/T2–6/A1，2+2+2=6；仅token内Arrow筛库/SpectR选module消费者差额深入。保1000已训库/SVD与共同坐标、k=1/k=n退路、sequence union可能全库、QA/Chat反侧及FLOPs非SLO；未核代码/复现。PRE/SAVE/selfread/actualPOST依本日实际后到记录。

- `SF-2025-ARXIV-2507-05566` — Daily2025-07-10/Jul09BJT；exact-v1 §4.1–4.4/§5/§6/T1–3必要，2+1+2=5；仅单factor绑定与PSD/矩形shape差额深入。保toy/infinite-width/尺度假设、非零A的ramp-up继承、half-param DINO反退与matched-param r16分责、400 iterations/epochs未闭及训练/回归全费；不采全任务稳定、任意DeltaW表达或净加速。未核代码/复现；PRE/SAVE/完整自读/actualPOST仅依本日实际后到记录。

- SF-2025-ARXIV-2508-01148 — Maxwell，Daily2025-08-06补Aug05；exact-v1 §3–5/必要§6.2与Alg1，2+1+2=5，仅pre-merge范数anchor/KD恢复-v预测confidence控制gap深入。保CLIP八任务/两ViT、同域无标签/500step费、confidence非calibration及反退；不授LLM或无数据无损，未核代码/复现。PRE/SAVE/POST按本日实际记录。

- `SF-2025-ARXIV-2507-02302` — Lovelace，Daily2025-07-05；exact-v1§4/5.1/5.3/7/B1已显示必要，2+1+2=5，仅独立domainLoRA→拼接A/B+bridge与可训空间资格；不采用医学应用或未读LLM扩展指标，保P初始diag非概率、6orders/10seeds、DAP与下游预算/线性存储和全费，未核实现复现。same sole完整PRE通过后真实SAVE，actualPOST依本日REVIEW后到事实。
- `SF-2025-ARXIV-2507-02503` — Lovelace，Daily2025-07-05；exact-v1§3/4.1–2/4.4–5/Limitations/D必要，2+1+2=5，仅选定full可训权重-v低rankoptimizerstate/历史保护gap；保T5/Llama2/8L20/gap10或20/负BWT、投影recipe未闭与FLOPs-vwalltime反侧，全费，不授exact梯度/无遗忘或巨量节省，未核实现复现。same sole完整PRE通过后真实SAVE，actualPOST依本日REVIEW后到事实。

- `SF-2025-ARXIV-2512-15634`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1§3–5/T1–3/Limitations/A.2，R35；仅rank sweep三消费者反证gap深入。保Llama3.1-8B/Qwen2.5-7B/r8–128/alpha2r/QKVO/4H100/BF16或FP16/8bitoptimizer、GSM81.65→全部更低/QwenMed16 32.09对32 21.40、跨taskrank未齐/CIwallTCOND/全费，不采医学法律建议/代码复现；PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2512-09796` — Daily2025-12-12补Dec11；2+1+2=5/R22，R102 exact-v1 §4.1–4.3/5/6.1–6.3/7标准必要。唯一Ch30共享factor gene/task-morph tailor与TopK实体化-v适配gap局部深化；保UNIMAL100/100形态/5+5task、novel task需RL/预训预算、参数倍率非FLOPs/墙钟与全费，精确HTML无所引附录未冒读。未核代码/物理复现，PRE/SAVE/完整自读/sole POST据本日。

- `SF-2025-ARXIV-2512-09441` — Daily2025-12-12补Dec11；exact-v1 III-A/B/IV-A–E/TI–III，2+1+2=5，R5准入/R17独立六要素。唯一Ch30任务adapter→Gaussian伪feature共享MoP→min-entropy选择差额；保ViTB16/4数据/5–20任务、30+5epoch/3projectors/256每类伪样本/3seed、统计增长与全候选前向费，不授OOD/任务真值、隐私或无遗忘，未核源码/复现。完整PRE/SAVE/自读/sole实际POST仅本日真实层。

- SF-2025-ARXIV-2511-22367 — Daily2025-12-02补Dec1；2+1+2=5，soleR71 exact-v1 §3/4/A/G/H/T1–5必要及H.2/H.3真实反侧，仅selector写入-v-fast训练轨迹/slowEMA部署双时钟gap深入。保固定EMAstationarynoise/initialterm/PL不等强凸、finiteIPM反例及NLL非IG/无偏、variant时钟和小buffer反退/全部费用，不采普遍无忘或1/N理论；未核图像素代码复现。PRE/SAVE/POST据实际。

- `SF-2025-ARXIV-2512-04296` — Daily2025-12-06补Dec05；R113 exact-v1 III–V/E1–6/TI–V标准充分层复用，2+1+2=5；仅固定随机group共享scale/shift-v-lowrank差额深入。保除gamma式/近零、共享σ归约、K与GLUE/NLG反退、三seed窄人口/仿真noise非chip与全费；未核实物/代码复现，不授低参数=低全费。完整PRE/实际SAVE/selfread/solePOST以后到层。


- `SF-2026-ARXIV-2607-07916` — Daily2026-07-11补Jul10，6分、exact-v1 §2–3/5.1，R22/R42实际Source/owner/完整PRE通过。trait方向与neutral蒸馏、能力/安全分账，非正交/普遍线性或真实人格；未核全部trait曲线/代码/复现。按R42窄位实际保存，actualPOST以后到本日REVIEW为准。
- `SF-2026-ARXIV-2607-07881` — Daily2026-07-11补Jul10，2+1+2=5；exact-v1 III/IV/V及直接功能/安全反侧必要，root R13/R26 Source/owner/完整PRE通过后实际保存同功能secure/vulnerable双向task-vector单段。保混合功能、强减法、scale/基线预算与CodeQL构念，不授通用无漏洞或生产SLO；未核实现/样本或复现。实际POST以后到本日REVIEW为准。

- `SF-2026-ARXIV-2611-07598` — Daily2026-11-07/Nov06；exact-v1，消费 TRAINING 必要及 nov07_arxiv_system 独立核准的完整最小 PRE，仅此差额深入。正文保假设、反侧、完整费用与回退，未核代码或复现、不授通用保证。作者真实 SAVE/完整两肩及本人注自读后交该非 Source 作者 actual POST。

- `SF-2026-ARXIV-2611-07349` — nov07_daily_author，Daily2026-11-07仅Nov06窗；消费TRAINING首次必要与root实际§3.1–3.3/Theorem1/局部quadratic2/normalprobe3，不冒作者第二Methods。仅当前满秩factor梯度不可见法向分量与独立probe的差额；保一阶/当前点、固定rank多步仍可旋转、局部quadratic非完整loss全局最优及probe/扩rank/验证全费。root实际owner与完整PRE-G窄授后真实SAVE，作者完整改段/直接前后肩及本人注自读，actualPOST待root；未核代码或复现，不授日级完成。

- `SF-2025-ARXIV-2511-16147` — Daily2025-11-22补Nov21；exact-v1标题LearnableThresholdGating，2+1+2=5；sole R84首正式§3–5/Eq2–21/Alg1/T1–4/A4/T6完整采用，writer另核§3.1/3.4门与更新。仅relative delta范数→可学threshold/token add门gap深入，保M(x)先算/当前无wallclock、近似prox/梯度非保证、不可静态merge、任务反退及全费。未核全部图/代码或复现，不回填current标题/比例。

- `SF-2025-ARXIV-2511-16414` — Avicenna，Daily2025-11-22补Nov21BJT；事前2+1+2=5，exact-v1 §3/4/Alg1/§5/§6.1–2/6.5–7/T3–11，标准后仅旧新层投票/旧交互过滤/inactive参考KL的具体gap深入。保变长hidden/式14与符号未齐不补recipe、K/t/KL反退、候选集/时间切分、参数与墙钟分责及过滤/参考全费；不采知识定位真值、隐私删除/全用户零遗忘或净速。未核图像素/代码/运行，完整PRE/真实SAVE/fullselfread/sole实际POST以后到层，不预签。

- `SF-2026-ARXIV-2606-31717` — Daily2026-07-02补Jul01；exact-v1 §3.1–3.3/4/5setup主表消融/6，2+1+2=5；只非线性状态统计的B行mask/条件gradient scale。保A变化/净BA非硬支持、gradient非Adam LR/forward、ReLU/GELU退化关scale、gate movement更大/FFT差及全费，不采最优rank/稳定/未核seed CI。writer必要/root R21与完整PRE已核；真实SAVE/selfread/POST按本日actual层，未跑hook/训练。

- `SF-2026-ARXIV-2606-31397` — Daily2026-07-02补Jul01；exact-v1 §4.2/5.1/6，2+1+2=5；仅local/cross-block shared控制与train batch/infer prefix路由差额，不采全稳定理论或全部吞吐；保借用baseline/额外成本及回退。R9必要/完整PRE由root核；SAVE/selfread/POST依本日实际层，未核全部证明/代码。
- `SF-2026-ARXIV-2606-31413` — Daily2026-07-02补Jul01；exact-v1 §4/5/7，2+1+2=5；仅冻结专家的unit-top1尺度与STE/shared router接口。保clean prompt强、mixed分项退、1B RL反侧、stage2再训/路由随专家数增、无base abstention与全费，不授函数继承/常数trainable数。R9必要/完整PRE由root核，实际POST以后到canonical，未跑训练。

- `SF-2026-ARXIV-2606-31813` — Daily2026-07-02补Jul01；exact-v1 §5–6，2+1+2=5。采用零B/行正交A及局部初始化几何，保1.5B/r16/500步、小AIME重复采样与全费用；不采唯一最优、FFT等价或全轨迹稳定。必要Source/R9、完整PRE及授权已由root核；真实SAVE/selfread/POST以本日canonical实际层为准，未运行训练。
- `SF-2026-ARXIV-2606-31092` — Daily2026-07-02补Jul01；exact-v1 §3.3–3.4/4.1/6，2+1+2=5。采用activation主空间双支路保护的权限差，5000条样本专化merge起点，不冒5000步/raw base；保谱支路仍改变响应/校准漂移及全费用，不采未闭union公式。必要Source/R9与完整PRE已由root核；SAVE/selfread/POST按本日实际层，未跑代码/复现。
- `SF-2026-ARXIV-2606-31591` — Daily2026-07-02补Jul01；exact-v1 §3–5，2+2+3=7。采用LoRA optimizer配置/谱与judge行为的有限反证，保默认配置、epoch/batch/step混杂、Qwen3-8B谱正则SGD反向、过滤人口/32样本loss与全部费用；不采标题倍率、唯一算法因果或通用alignment保护。必要Source/R9与完整PRE已由root核；SAVE/selfread/POST以本日实际层，未核全部攻击实现或训练复现。

- `SF-2026-ARXIV-2606-26806` — Daily2026-06-27补Jun26；[exact-v1](https://arxiv.org/html/2606.26806v1)。原2+2+3=7；readerA batch12 sole必要§2–7/9，writer亲读临时NLL适配三段/条件化后肩，只持续buffer的selection-v-actuation反馈差额。保matchedgate模型反转、写数非总步、heldin-v-newuser、contamination/独立audit人口、Memora不显著与全费；reader范围通过，实际POST以后到为准；未核代码/复现，不移至外部Memory owner。


- `SF-2025-ARXIV-2511-11421` — Maxwell，Daily2025-11-18补Nov17；BOFA exact-v1 Prelim/Sx4/式1–4/Prop1/Sx5/T1–2必要，2+1+2=5，原P/联合日/current层复用，仅累计旧scatter低尾basis→投影oracle/系数更新-v完整classifier状态gap深入。保近null非零/系数尺度直接例、column-vrow名、无replay仍有S/mean/aux状态、原型/筛选非无额外推理费、单classorder/表间差异与全费；不采零遗忘/完整recipe或净省。未量全图像素/未载Appendix、后版/源码或复现；完整PRE/原稿SAVE/fullselfread/sole实际POST以后到真实canonical计，不预签。

- `SF-2026-ARXIV-2606-26379` — Daily2026-06-27补Jun26；sole readerB B32精确v1必要§2–3/F/H，原6；标准后仅fixed-shape prompt-fusion operator选择/soft→hard实际差额深化，不重Methods。保concat缩回k/冻结base仍训练、heldout/搜索与部署非同费、MAE反退/costprior非runtime/非completebasis与全费，不授MI因果/通用最优或SLO；未核代码/复现。B66/68实际owner/完整稿一次通过后保存，实际POST按本日后到，不预DAY。

- `SF-2026-ARXIV-2606-26902` — Daily2026-06-27补Jun26；readerA batch6精确v1首次标准必要，原2+2+2=6不变，作者只实际signature→conditional offset consumer差额深入，非重Methods。保专家/参考输入依赖、hard-v-soft接口、WSC反退、group64非请求时延及全费；不采字面无routing、逐任务95%或免费OOD。实际owner/完整单段范围由readerA一次通过后保存；未核代码/复现，实际POST按本日后到记录，不预DAY。

- `SF-2025-ARXIV-2511-11236` — Maxwell，Daily2025-11-18补Nov17；原题Parameter-Efficient MoE LoRA exact-v1 §3/5–7/式4–15/T1–7必要，2+1+2=5，原准入/联合日/current身份复用，仅删rank后质量-v单步clean代理/校准artifact消费者gap深入。保test取一图validation/剩余独立人口未闭、因子shape/联删/时间与decoder/裁除配置、双routing与GAN/loss未齐、跨style/metric反退和高rank/全部校准训练费用；不采完整recipe/普遍最优rank/互不干扰或3.7%整模型净费。未核后版新效果/全像素/代码或复现；完整PRE/原稿窄SAVE/fullselfread/sole实际POST只据本日canonical后到层，不预签。

- SF-2026-ARXIV-2606-26629 — Daily2026-06-27补Jun26；readerA batch5 exact-v1§3–6/T1–6，原2+2+2=6。首次标准后仅current-task SAE保护/最低移动consumer差额及采用资格深入；保EWC非严格特例、mask/decoder非概念真值、旧task/格式/单seed反侧及字典/参考/全费，未核代码/复现。actualowner/完整段独核通过，实际POST以后到层为准。

- `SF-2026-ARXIV-2606-26290` — Daily2026-06-27补Jun26；[exact-v1](https://arxiv.org/html/2606.26290v1) sole `jun27_checkpoint_reader` 首次必要§3–8/相关A–G及PDF定点表文核，writer消费SOURCE_CHECKPOINT_20261106；2+2+2=6。仅新增token-axis recurrent residual与静态可merge更新的适配面差额；保LoRA已有context、BT条件未闭、parity/小数据反侧、NarrativeQA/截断冲突、site混杂/gate近关、M2计时界与全费；不授全模LTI/压缩证书/净速，未核代码或复现。作者实际SAVE/完整自读、sole实际磁盘POST通过；仅本家族采用，不授DAY。

- `SF-2025-ARXIV-2511-14569` — Cicero，Daily2025-11-20补Nov19BJT；[exact-v1](https://arxiv.org/html/2511.14569v1) sole R60首次必要§2–4/C/E/G/H由writer消费，2+1+2=5，仅closed-vocab先probe/frozen-head/encoder-delta与task-head消费者gap深入。保八固定分类任务、不同预训/head权限非同预算因果、DINO零系数与probe反侧、近初始化agreement非通用解耦、2000steps/batch128及21系数/LR搜索全费；hardware/precision/repeats/uncertainty与系数选模split未披，不自补。未核图像素/代码/复现或其它附录，不授开放任务/生成通用组合与净SLO；完整PRE/真实SAVE/fullselfread/same sole POST只本日后到事实，不预签。

- `SF-2025-ARXIV-2511-10943` — Maxwell，Daily2025-11-18补Nov17；[ReACT exact-v1](https://arxiv.org/html/2511.10943v1)Sx3–5/式1–11/Alg1–2/T1–3、A2–3/B1–2/C1–2/E必要，2+1+2=5，仅保merged backbone的偏好末层校正/已知head消费者gap深入。保β>0固定统计闭式非accuracy Pareto、soft非保距、target-test无标签曝光、1%反侧/priority折中及全提取求解/逐样本费用，不采普遍线性失真/架构无关/LLM泛化或净SLO。未核全D/图像素/实现或复现，完整PRE/真实SAVE/fullselfread/同soleactualPOST以后到真实层计，不预I/DAY。

- `SF-2025-ARXIV-2511-10799` — Daily2025-11-18补Nov17；GFT exact-v1 §3–10采用相关全部方法/设置/主消融/训练与seghead，2+1+2=5，仅feature-neighbor memory/稀疏CA消费与参数角色gap深入。保tokenizer首层非全冻结/prompt非物理邻接、.73M非.73%/seg3.84-v-3.45、质量反退/best10非分类均值及KNN同param异费用；不采完整未披recipe/零latency或全泛化，未核图像素/代码/4090复现。全文PRE/现场位核/SAVE/fullselfread/同sole实际POST以后到canonical为准。

- `SF-2025-ARXIV-2511-11315` — Daily2025-11-18补Nov17；exact-v1 §III/IV必要文字/Eq1–15/Alg1/TI/V/VI，2+1+2=5，逐层任务probe→完整层写集/共享头多读出gap深入。保正文/伪码选集冲突与空集/平局、打印梯度非完整反传、共享相关性非指数保证、有限分类/大可训预算/全费；不采无损/通用生成/金融医疗或SLO，未核实现/复现。全文PRE/现场位核/SAVE/fullselfread/同sole实际POST以后到canonical为准。

- `SF-2025-ARXIV-2511-08017` — Daily2025-11-13补Nov12，exact-v1 §3式1–8/§4Tables1–5及直接消融/限制，2+1+2=5，具体单侧生成gap深入。仅character/layer条件A生成与逐层共享B/辅助contrastive接口；保role5/英文RK反退、5zh对95en与独立adapter仅中文、persona prompt对ID条件混杂、tSNE非语义因果、式2残差/式8上限不补recipe及全费/硬件precision等ND。未核代码/复现；完整PRE/精确位/SAVE/fullselfread/sole实际POST仅据本日后到事实，不预签。

- `SF-2025-ARXIV-2510-27359` — Laplace，Daily2025-11-04补Nov03；[FPS exact-v1](https://arxiv.org/html/2510.27359v1) §3–5/A1–3必要实际读、R73 A4反侧复用，2+1+3=6，forward选原坐标-v-后续gradient训练差额深入。保逐样本统计/代理非最优、mask非物理稀疏、局部selection-v-总峰值费用/质量退步，不借后版GD-FPS或授全流程gradientfree。未核像素/代码/复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2026-ARXIV-2611-03513` — Daily2026-11-04窗Nov03，2+1+2=5，optimizer兼容差额深入。[exact-v1](https://arxiv.org/html/2611.03513v1)必要由root首次实际读并存本日REVIEW R32，作者消费不冒称同附件亲读；另亲读Ch30 actualowner/完整邻接，root精确窄授后真实SAVE。仅read-all/write-set与session-fixedV/pairlock接口；保Adam/rawgrad界不直接兼容、写事务/optimizerstate需核、饱和/历史统计/非LLM无限流及全费，不授零遗忘或指认未核代码错误。未核代码/复现，实际POST以本日REVIEW为准，不预DAY。

- `SF-2025-ARXIV-2510-24061`，Daily2025-10-30补Oct29，2+2+2=6；exact-v1 §4–7/AppB/D–I关键必要R159；限固定A附加GEMM/输出侧proxy与FP8行写回-v-每任务主资产分责，保SVD/scale/lr及buffer执行未闭、不同倍率分母/质量反退与全费，不采精确LoRA重排/无偏errorfeedback或外推用户实训。单4090/24GB主配置不倒用L40S/H100速度作复现，未核全图像素/源码/复现；完整PRE/SAVE/自读/唯一POST据实际后到层。

- `SF-2025-ARXIV-2510-26546` — Daily2025-11-01补Oct31；WeaveRec exact-v1 §3–4/5.1/5.3/T3–4/A1/A4，2+1+2=5，共同target训练hybrid候选具体gap深入。只采一般adapter训练人口桥，不采未规范化mixture/风险界排序、分别平均因子=完整Δ平均或无负迁移；保各支/多source反侧、Qwen2-7B/有限candidate/不同test可见性与全部重复训练费用。未核全排名表/图像素/代码或复现，必要/PRE/SAVE/POST只本日唯一reader实际层。

- `SF-2026-ARXIV-2610-37206` — Daily2026-10-29，2+1+2=5；复用R53首次必要，作者核§3.1与PARA/Squeeze/PrunedLoRA actualowner和完整肩部。主LG Oct28new1432+唯一v1/Findings接受Comments无纠错/具名早稿；早期simplex ranksearch最后全部reset、omega1与普通异质rank训练，rank总额非异形精确param预算，凸启发非离散全局最优/全费。root授PARA后两段+本注，SAVE/全自读待actualPOST；未核实现/复现。 后到行政同步：root R59 实际POST现已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2025-ARXIV-2510-23818` — Russell，Daily2025-10-30补Oct29；[exact-v1](https://arxiv.org/html/2510.23818v1) §3/4、AppA3/A4/B/C必要，2+1+2=5，仅merge/refactor与受限列缩放moment迁移。保非负/scalar退路、surrogate非原loss、fullW存储、时间反侧和全费，当前v2窄机制未变；未核实现/复现。Hypatia R20必要/R25完整PRE通过，root仅本两段/本人注ownership已协调；作者真实SAVE/完整自读后，Hypatia R29实际读取全部新增、完整直接两侧与本人注POST通过，本指定窄位生效并释放，不授DAY。

- `SF-2026-ARXIV-2606-19528` — Jun20补Jun19；writer首次exact-v1§3–6/AppD/E必要，2+2+2=6，actualCh30 memory全部直接链/QLoRA和Ch29/39交接已读，仅head峰值转移、position精确跳算×vocab有偏目标分责深入。保FP32/A100batch1rank16qv、union增大/近邻表费、fullCE与XSum/SQuAD反退、手机未具名12GB/32token归一及更慢反侧。不采通用25x/同长度净速/全RAM/持续预算，未核实现/复现；完整PRE已过，SAVE后selfread/actualPOST只本日真实层，不以本注预签。

- `SF-2025-ARXIV-2510-13003` — Daily2025-10-17补Oct16；exact-v1 Sx3/Proposition2完整代数及Sx4表2–7/Sx5由R14唯一必要，2+1+2=5，仅指定基座singular triples双侧保持/forward参数化差额深入。保不一定仍top-k、非全网行为、svd_lowrank残差、k16/128与任务保留反退及全费；未核artifact/复现，不授无遗忘，PRE/SAVE/完整自读/solePOST只据后到canonical。

- `SF-2026-ARXIV-2606-14900` — Daily2026-06-17补Jun16；exact-v1 §3.1/3.2/3.4完整Alg1与§5.4窄独核由root完成，作者首次有限必要见本日NEC58，原2+1+2=5。仅gradientalignment候选copy≠source位移下降的一维反例与serialresident/fullfee分责；保逐scalar±1/分组零范数版本缺口、顺序/τ/目标适配及反退，不补layer实现、不采用FIM全局proof/无负迁移或constant全费。未核实现/全部表/像素/复现；root§95 actualowner/最小三件PRE通过，作者已真实SAVE并完整自读，root§98唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2610-34413` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.34413v1) Method/Data/Results/coverage audits、training/capacity/mismatched/spectra/judge必要，2+1+2=5，仅instruction-token→layer/module query→whole-adapter条件生成。保generator30M与r4adapter1.3M、one seed42/4A800、SIFT自动coverage非basepretrain审计、RPS依候选/原子反退、judgeagreement非truth、p^k非界与谱形非因果；不授逐decode更新、参数净省、全链净速、任意audio组合或实现复现。root仅授此候选Ch30窄位，sole必要/actualowner/完整稿PRE通过，实际SAVE/POST见本日ARXIV_MULTI/REVIEW。

- `SF-2026-ARXIV-2610-32854`，Daily2026-10-27；exact-v1 §3.1–3.3/4.1–4.2及2.2 splitting全部声明/证明、5.1/5.2全域条件/证明与7限制首次必要；6.1估计定义、prior/sampler/误差口径、6.3/6.5关键线性化实验，未读全部4.2 slice/残余显式构造、6.4任务/完整估计器比较或图像素/代码。R163 2+1+3=6，仅本篇LoRA可观测投影/regular+residual与local/global条件作为认知基础深入，不把经典RLCT/低rank原则再计新。保单层标量精确线性化/realizableGaussian、C非因子Fisher、残余非Jacobianrank、全域interior条件、NLP仍线性化/未验证多层CE/selector、MCMC/模型误差及费用；未复现或授部署收益。PRE/SAVE/fullselfread/solePOST仅后到真实层。

- `SF-2025-ARXIV-2510-04601` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，直接采用root R486唯一exact-v1 S3–5/Eq1–13/T1–7/A1/Alg1/D/F/G必要，不第二Methods。仅稀疏因子交换→每端BA重建后dense平均/SVD→单因子广播的责任与费用；保伪逆受限投影非任意rank-r精确解、B0表达支持、importance/kurtosis/ties与时标/同步未闭。Wire为FP32值+bitmap、每client每round非全部客户端总量，full版T7 7.92/13.50min弱FedAvg1.92/3.06，全部本地训练/dense/SVD/网络/回归费保。不采完整recipe、DP隐私或无遗忘/全Pareto；未核B/C/E/H全说明/图像素/代码或复现，PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-04682` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，直接采用root R491唯一exact-v1 S3/Alg1/Eq1–7/S4/T1–3/S5/A1/A3/A5–7/T6–7必要，不第二Methods。仅source adapted/base logp excess选样本/token、跨tokenizer监督mask再训target LoRA；保非A/B参数搬移/真知识，低base概率/自制自判共错、floor短答案0/ties、span平均binary非logits对齐和选择比例不守恒。2M生成池/源双路评分/全部目标训练及新旧能力回归计费，MMLU .475低KD .479等反退保，不采零overhead或完整知识保持；未核全部数据说明/prompts/图像素/代码或复现，PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-04331` — Arendt，Daily2025-10-08补Oct07；原7，直接采用root R463唯一exact-v1 S2–5/T1–3/B1/B2/B4/C1及C2已读假设/C3必要，精确v1 PDF与HTML身份已核，不第二Methods。仅列归一化正offset的径向响应/初始化和静态生成式参数共享差额；tau为learnable offset非随机noise，v1本有同block Q/V与heads共享首层，不推广全depth或逐token动态。保m/tau尺度、BA0非原函数、因子gauge/LeakyReLU反例与条件回归非LM/SGD普遍样本率、同曝光非同unique支持、参数.49%/.40%及任务反退和全费，不采完整稳定/最优recipe。未核全部C2展开/VTAB表/曲线像素、代码或训练复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-06750` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06750v1)，2+1+2=5，Jason R20唯一必要§3–4/Eq2–7/T4/8/9/限制/B，actualowner由初拟28校30。只checkpoint-delta条件分支；保rank式范数/尾index/阈值张力、AIME与hardGPQA反退、soft长度与router资格，0.04TTFT/11%分支非总费；全SVD/选参/路由/存储/回归费，不采完整recipe/语义删除/净SLO，未核实现复现；PRE/SAVE/自读/solePOST仅实际后到。 Jason R33整体PRE、A26真实SAVE/完整自读/QA、R35唯一actualPOST已通过，本精确窄位释放；仅同步既成态。

- `SF-2025-ARXIV-2510-06627` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06627v1)，2+1+2=5，Jason R20首次必要§3–4/Eq10–11/T6–7/A1–4及核心谱范数证明直接复用，owner校TRAIN-LORA。只最终delta谱编辑与scale/heldout资格，非逐stepMuon；保scalar/matrix未闭、heldout alpha/训练beta/层rank费用与72B/7B/T7反退，不授loss/泛化/全兼容/零费。未核实现或复现；PRE/SAVE/自读/solePOST据实际后到，不预签。 Jason R33整体PRE、A26真实SAVE/完整自读/QA、R35唯一actualPOST已通过，本精确窄位释放；仅同步既成态。

- `SF-2025-ARXIV-2510-06005` — Cicero，Daily2025-10-09补Oct08BJT；[MASA exact-v1](https://arxiv.org/html/2510.06005v1)A178首次必要完整方法/定理/Eq2–4/T1直接反侧/T3–6/AppA证明与B聚合/C配置/T9/D专化文字，2+2+2=6，仅共享人口/线性可折叠算子与容量解释反侧深入。保deterministic MI反例/同x交叉项、CKA非因果、rank/budget/优化混杂、Law反退和全费，不采原ceiling/专化保证或净速。未核全主榜/附表/图像素/代码或训练复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05715` — Cicero，Daily2025-10-09补Oct08BJT；[AgeBooth exact-v1](https://arxiv.org/html/2510.05715v1)R282唯一首次必要§3/Eq1–12/§4决定域/T1–3/限制/A–C含连续性证明/I设置一次采用，2+1+2=5，仅factorSVD插值/文本条件路径与gauge反侧深入。保固定分解连续非唯一/语义线性、同1符号半插值0条件反例、估计器共享/ID取舍与全费，不采生物年龄/身份保真、无损或精确recipe。未核人脸样例/像素/全表/代码或生成复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-03425` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，A73/root R74 exact-v1 S3真实Alg1/S4全部setup/results/T1–3/S5/Limit必要足，存储/VJP生命周期具体差额深入。只冻结压缩base/activation checkpoint按块映射与一阶反向消费者；保Alg1 input/output索引未合、quantized非FP梯度、容量/step/time-to-quality人口分责、1029.49MB与每步反退、页缓存/I/O及全部制备适配费。未核Swift/kernel/图像素或复现，不授完整recipe、统一1GB、生产净速/热电SLO；root R77实际owner/整体PRE已成并直接窄授，作者A79真实SAVE/fullselfread后root R78唯一actualPOST通过，指定窄位即时释放；仅同步既成末态，不预DAY。

- `SF-2025-ARXIV-2510-03232` — Meitner，Daily2025-10-07补Oct06；[LEAML exact-v1](https://arxiv.org/html/2510.03232v1)R60互斥首次必要Method/Experiments/Conclusion/式1–6/T1–4与直接消融实际采用，2+1+2=5，有标签梯度支集约束辅助监督的更新接口差额深入。保abs(mean signed grads)/逐row参数、NLL符号张力、teacher/生成器/重初始化consumer、QA-pair划分与MC支持、mask局部反退/无等稀疏random及全费；不采临床结论、纯QA坐标/原能力保持或精确recipe。未核全部定性图/附件/代码或复现；PRE/SAVE/POST只按本日canonical真实层。

- `SF-2025-ARXIV-2510-00192`：Daily2025-10-03补Oct02；[PrunedLoRA exact-v1](https://arxiv.org/html/2510.00192v1#S3)，2+1+3=6/梯度剪切补偿具体gap深入。直接采用root R56唯一首次必要，仅高→低rank成对坐标删除/非驻点gradient与Gram代理/保留参数补偿；保给定metric-mask局部权限、PSD逆/交叉Hessian/shape与alpha未闭、r128/GLUE反侧和全部高rank/统计/逆/搜索/训练回归费，不授完整recipe/全局最优/实机Serving。未核全B1/D/像素/代码或复现，作者不第二Methods。R35原分/日门复用；root R59 actualowner/整体PRE与窄授通过，R56必要直接采用，真实SAVE/fullselfread后root R62唯一实际POST通过，指定窄位生效释放；仅行政同步既成，不预DAY。

- `SF-2026-ARXIV-2606-12883` — Daily2026-06-13补Jun12；2+2+2=6；[exact-v1](https://arxiv.org/html/2606.12883v1) §2–5/A/D1/H3/G4由root§15唯一必要首备，作者直接采用；只α映射与η参数步非一般全程等价，保局部匹配/Adam近似/trace非λmax、default反退/单run与搜索费，不采256√r通用最优/免调参或严格indefinite，未核实现/复现。root§17 actualowner/逐字两段PRE通过后按所授精确窄位实际保存，§20唯一实际POST通过、窄位释放；仅行政同步既成，不预日级。

- `SF-2025-ARXIV-2510-00206`：Daily2025-10-03补Oct02；[LoRAFusion exact-v1](https://arxiv.org/html/2510.00206v1#S5)，2+2+3=7。只采rank-sized S显式物化/图切分、adapter tile映射与逐job globalbatch依赖；保sharedbase非hidden复用、无质量实测/bitwise/RNG认证、重实现baseline/未测TP/扩globalbatch、少job和CPU MILP/fallback全费。不授普遍吞吐或完整收敛，未核代码/kernel或复现。Kuhn R8日期/R14必要、actualowner及整体PRE通过，真实SAVE/fullselfread，Kuhn R16唯一actualPOST通过，窄位释放，不预DAY。

- `SF-2026-ARXIV-2606-10617` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10617v1)§3–4/G/H必要，2+1+3=6。只taskcalibrationGram/guide固定层路由/可fold，保Eq6非一般成立而直接BQ关系可核、Gram/统计支持/相关token/单步限制、rank与全费，不授全生成无冲突/单步全域充分。未核实现/复现；reader§85必要/actualowner/唯一PRE通过并依root委托窄授后已真实保存，reader§88唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-10929` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10929v1)§3/4.3/5.1–5.3/6，2+1+3=6。只局部task plane≠跨步恢复支集，保synthetic固定r漂移、GPT2 local受约束恢复接近Full、真实trajectory准备费用与Qwen7B sampling-control反侧，不采全局线性、免标签/免代价恢复或泛化遗忘比例。未核代码/复现；jun11_review实际必要/actualowner/修后唯一PRE通过、root窄授后作者真实保存，reader§21唯一实际POST通过、窄位释放；不预签日级。

- `SF-2025-ARXIV-2509-21870` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1](https://arxiv.org/html/2509.21870v1)III/IV-A–E/T1–9/V及2024官方ACL旧稿p1–5/p8–10直接对照，作者38→Einstein38一次实际采用。2025重要扩展事件不重复评分，原拟2+1+2=5历史保留；ΔW=f(BA)/Sinter与旧主要实验/费用已2024公开，非本窗机制first。只权重乘积非线性与activation适配/静态materialize分责、新增函数/任务/稳定性控制；保T4/T2配置人口差、Tanh分类反优、T7performance/loss读数不闭及方差反退、MRPC表文冲突/非通用bound、dense工作状态/全部费，不授全rank能力/全域稳定/净速，未核实现/复现。作者42原三项经Einstein41整体PRE通过，root本轮明确新窄授后已按原技术稿真实保存；已完整自读新增、完整直接两侧及本人注；Einstein53唯一actualPOST已通过，整合生效且本次指定窄位释放。本尾仅同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-25414` — Daily2025-10-02补Oct01；[ALoRA exact-v1](https://arxiv.org/html/2509.25414v1)§3–5/B.1/C.3，2+1+2=5。root首次必要→Helmholtz R5实际采用；仅共同初始化的相似混杂与共享A/B训练选择，不授B.1错误维度/同子空间即等函数、异rank跨轮累加recipe或任意旧adapter无损共享。保逐任务反退/Δm非离散度、动态gate与训练/通信全费，未核代码/复现；R8当前owner与原稿通过，root按指定窄位真实保存并完整自读；Helmholtz R11唯一非writer实际写后复核通过，整合生效、指定位释放。本尾仅同步既成事实，不授日级完成。

- `SF-2026-ARXIV-2606-02576` — Daily2026-06-03补Jun02；supp_jun03_close。6分；训练target格式teacher与部署输入预测码分开验oracle/真实routing，token-id统计绑定tokenizer。投影非语义保证；保T1均值46.928不采印47.23、预算/顺序反侧及global/group/residual全费用。必要原证见本日SUP_CLOSE_BATCH7_20261025.md；同研究线非独立复制，R189必要/actualowner/原literal经root授权后真实保存，作者已完整自读实际新增/完整直接两侧与本人注，非writer唯一实际POST R190通过，整合生效/本窄位释放；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2606-02502` — Daily2026-06-03补Jun02；supp_jun03_close。6分；warm-up增量SVD×历史LoRA输入子空间筛新rank，另校准centroid混合竞争；保几何非能力、冻结旧centroid不冻结归一路由、soft penalty非硬正交及格式/预算混杂反侧。必要原证见本日SUP_CLOSE_BATCH7_20261025.md；同研究线非独立复制，R189必要/actualowner/原literal经root授权后真实保存，作者已完整自读实际新增/完整直接两侧与本人注，非writer唯一实际POST R190通过，整合生效/本窄位释放；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2606-00428` — Daily2026-06-03补Jun02；supp_jun03_close。5分；CP tensorization改变预算grid步长而限制方向，193为stored scalars非intrinsic DOF；tested cap事后max非独立选型。保OPT任务反侧、搜索/重构/总训练费与普通LoRA退路。必要原证见本日SUP_CLOSE_BATCH2_20261025.md；root授权采用，R180必要/actualowner/原literal通过后已真实保存，作者已完整自读实际新增/完整直接两侧与本人注，非writer唯一实际POST R184通过，整合生效/本窄位释放；未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2509-17786` — Socrates，Daily2025-09-24补Sep23；exact-v1 S3–6/A1/A2及仅必要C1–2/D1–4，R135首次准备→作者122唯一另一角色actual采用，原2+1+2=5。只完整联合支持内公共core表示/具体合并分责；保Alg1印式与正文维度冲突、A1证明缺口、非线性换基反例非完整TIES复现、输出Tr/并集容量、SNLI/TSV反退及制备/搜索/dense重建全费。不采任意merge无损、原r/无遗忘或607.5×端到端；未核图像素/源码/权重或复现。作者123原三项/Helmholtz R141整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R182唯一actualPOST已实际通过，I21生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-18093` — Socrates，Daily2025-09-24补Sep23；精确v1 PDF pp2–9/14–15必要及公式视觉，原2+1+2=5，作者100→Helmholtz115一次必要采用。只共享冻结A下thinQR保持每adapter同一rawnorm/增量、校准目标与制备/筛选分责；保独立zscore反序构造、ARROW有限反例、relative分数非绝对准确率、HellaSwag反退、QR/统计/全库驻留/base/选中Q与安全访问全费。未核权重/代码或复现，不采总rawnormmax/任务正确或QR隐私证书、任意旧A无损转换或FLOPs同倍wall。作者112经115唯一URL修正/Helmholtz R129及R131整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R179唯一actualPOST已实际通过，I18生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-00494`：2+2+2=6；exact-v1 §3–6/Eq8–16必要，activation误差子空间与有限adapter容量；Th5.2仅abundant-rank separable上界，保局部/迭代反退及完整量化适配费。 未核代码或复现。独立必要Source/逐字PRE通过，root已真实保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2026-ARXIV-2606-02252`：2+1+2=5，exact-v1 §4–5/Eq6–16必要；head/residual与agreement门控分责，保naive残差/ungated反退、逐域回归与SVD全费，不授几何功能真值。 未核实现或复现。独立必要Source/逐字PRE通过，root实际保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2025-ARXIV-2509-15087` — Aristotle，Daily2025-09-20补Sep19；[exact-v1](https://arxiv.org/html/2509.15087v1)§4/Eq2–5/Alg1、§5整T1–3/A/C2整T4–8/D/E1声明必要由作者175首备、Einstein175一次实际采用通过，原2+2+2=6。只拟采用本端训练权限与全池读取分开、重复槽Top-M指定支持的有限构造，不承诺非零梯度/去重kernel、动态参与或隐私/真实非凸收敛。B距离gauge与因子平均反侧、router正文/Alg交接、分项退步/非同预算控制及广播/驻留/初始化/聚类/路由/训练/通信全费留报告近文；未核图全部坐标/代码或复现。Einstein176原三项纯PRE通过；root本轮actualfresh独立新窄授12697完整marker后/READ首段前及真正H2notes首14921前。本次按177原技术稿真实保存，完整新增/直接两侧及本人注和notes两侧已实际selfread、限定diffcheck通过；Einstein183唯一actualPOST已通过，本指定正文/本人注位即时生效释放，I27；本尾仅同步既成行政状态，不第三Source/PRE/POST、不授DAY。

- `SF-2025-ARXIV-2509-14921` — Aristotle，Daily2025-09-20补Sep19；[exact-v1](https://arxiv.org/html/2509.14921v1)§3–6/整T1–5必要由作者103首备、Einstein107一次实际采用，原2+1+2=5，三读出消费者具体gap局部深入。只原图文zero-shot/新head/重训probe分验；保十四/十三任务不同人口、GELO非遗忘率、FoundPAD-L本域反退、B16/L14与head/loss/data混杂及全费用，不授类别数/容量唯一因果、原知识擦除或全部能力恢复。未核全图/代码/复现；Einstein114原三项纯PRE通过，root本轮actualfresh仅授27707完整第二段后/29498前与真正H2notes首12960前的原段/独立marker/本人注；本次按原稿真实保存并完整selfread新增/两侧/本人注，Einstein121唯一actualPOST通过，指定窄位立即生效释放；本注仅同步既成行政状态，不第三Source/PRE/POST、不授DAY。

- `SF-2025-ARXIV-2509-12960` — Socrates，Daily2025-09-18补Sep17；exact-v1 §2–6/Limitations/E1–6/T1–6及A–C必要配置由Helmholtz110一次采用，原2+1+2=5。仅每段低秩/累计fold与base/factor/optimizer重启身份分责，保两tiny规模单run、无full-rank起步与LR/状态混杂、PER非质量、CN非实测数值误差、4/16卡及墙钟/GPUh反侧和全部费用；不授全rank轨迹、普遍失败或免费预训练。未核图全像素/实现或复现；原三项按root独立fresh窄授真实保存并完整自读，Helmholtz127唯一actual完整新增/完整两侧及binding/本人注POST已通过，I18生效且指定位已释放；本尾仅同步既成行政事实，不第三正文/Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-12697` — Socrates，Daily2025-09-18补Sep17；[exact-v1](https://arxiv.org/html/2509.12697v1)Motivation/Method/Experiment/Conclusion、式2–6/Alg1/T1–5必要，2+1+2=5，聚合定义反侧深入；reader50必要Source通过。仅每client历史base与本轮peer-delta的分工；保signed-cosine/零分母、LoRA因子gauge、分任务退步/全员同步和server/通信/驻留全费，不授通用精确recipe、坐标自动兼容或隐私。未核代码/复现；原三项按root独立fresh窄授真实保存并完整自读，Helmholtz69唯一actual完整新增/完整两侧及binding/本人注POST已通过，I9生效且指定位已释放；本尾仅同步既成行政事实，不第三正文/Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-13240` — author18，Daily2025-09-18补Sep17；[NoRA exact-v1](https://arxiv.org/html/2509.13240v1)§3–5/T1–8/C/D.1/A.2/B必要，2+1+2=5，非线性系数适配面/数值与执行反侧深入。保d×r乘r×1向量、近似初值非原函数、compact/polefree条件、NoRA++混改weight、head外参数账与FLOPs/latency反向及分项反退；不采rank维度强定理/普遍稳定更快，硬件/dtype/seedCI未闭，未核图全部点/代码或复现。

- `SF-2026-ARXIV-2610-29110` — Daily2026-10-23，Oct22公开；SOURCE_AGENT3.md G8必要exact-v1/actual owner及逐字PRE经独立oct23_live_arxiv通过，沿原5分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_arxiv已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-24614` — Daily2026-10-21窗Oct20；exact-v1 §3–5必要，2+1+2=5；只跨语言候选交集/抑制与状态transfer验证及FFN输出增量mask，保关联非唯一安全机制、效用损失、discovery-unseen非全部未见与全费。未核代码/复现。root ROOT-C17-PRE必要Source/actualowner/完整PRE原样通过，root既授PreciseShield完整第二段后/TITAN前原单段+本人注；作者已保存批准稿，待完整邻接自读与唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer ROOT-C17-POST 已实际核完整新增/完整直接两侧/本人注并通过actualPOST，本指定窄位已生效释放；前述待POST为历史过程，本句仅行政同步既成事实，不第三核或授DAY。

- `SF-2026-ARXIV-2610-26370` — Daily2026-10-21；exact-v1 §3–6/B/C/H必要域，保持C2 3+1+2=6。只native expert非线性内/外granularity、适配/保持及balance取舍，保LR选择、非等compute、probe非因果及全部费用；不授统一Pareto或生产SLO，未核artifact/复现。root R-A28与独立R156必要Source/actualowner/完整PRE通过，root已原样保存并完整自读直接两侧/本人注，待一次非writer actualPOST，不预日级。

- `SF-2026-ARXIV-2610-26910` — Daily2026-10-22，[MIT3 exact-v1](https://arxiv.org/html/2610.26910v1)必要干预选层/delta监督、对照和构建/质量反侧，2+1+2=5。只采用逐材料LoRA写入接口；保方向不等无损、容量混杂、direct-video反退与训练/驻留全费，不授参数记忆事实权威。作者K3/reader R138必要Source/唯一owner/PRE通过；真实写后核验见当日REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-25048` — Daily2026-10-21；exact-v1 §3.1–3.3/§4/T2–5、Limitations及B–E相关反侧；2+2+2=6，compute/save/reconstruct与双布局近似差额深入。保非零norm scale条件、近似反向、校准人口/全部费用和checkpointing反侧。未核实现或复现，不采用普遍速度/内存倍率。reader必要Source/当前owner与收窄逐字稿通过；R33实际新增、完整两侧与本人注写后通过，不授日级。
- `SF-2026-ARXIV-2610-24816` — Daily2026-10-21；exact-v1 §2/§4–7/T1–9与A/C/D/F必要域；2+2+2=6，resident-tile反向数值身份及CPU-NPU合流差额深入。保同dequantizer不等FP32、全GDN高精度、row guard/有限重试及热/驻留反侧；不采用异协议GPU倍率，未核实现或复现。reader必要Source/当前owner与完整稿通过；R33实际新增、完整两侧与本人注写后通过，不授日级。

- `SF-2026-ARXIV-2605-29498` — Daily2026-05-30补May29，2+1+3=6；精确v1 §3–4/T1–2/Limit/AppB.10–13与§3.2/E.4必要Source，具体conditional-KL objective差额深入。保丢权重/有效lambda混杂、近1数值人口、目标反退和完整base前向；T1为seed1 representative非三seed均值，不授零遗忘/连续学习/部署速度。未核代码/复现；reader R12日期/R19必要Source/owner/逐字PRE通过，root授本单段及本人注，作者保存后唯一非writer reader R20已实际读完整新增/完整直接两侧/本人注，真实POST通过，窄位释放；仅行政同步，不预DAY。

- `SF-2026-ARXIV-2605-24154` — Daily2026-05-27补May26，exact-v1 §3–5/AppC，2+2+2=6，安全必要域及具体neutral构造差额深入。只采用目标变化/非目标base重构的输入支集与局部线性组合界，非整网无干扰或真实授权保证；相关负域遗漏、近似neutral及组合全费保留。root R13必要Source与A15逐字PRE/当前组合链/相邻章已实际通过并授唯一一段＋本人注窄位；作者按稿保存，root R18已实际完整新增/直接两侧/本人注非writer POST通过，指定窄位生效释放；本句仅同步既成事实。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2610-22539` — Daily2026-10-20窗Oct19；[exact-v1](https://arxiv.org/html/2610.22539v1) §2–4/A1–5必要bank/router/anchor/scout协议，2+2+2=6。systems实际非笔记作者原域/当前owner B6独核通过，root授单段/本人note；只采source-bank组合规则训练与manual决定静态部署的成本前移。保version/domain示范可见性差、完整Δ混合非平均因子、rank/scale、bank扩员router重训、anchor非fullKL和全费/固定adapter退路，不授无demo或免全部训练。作者实际保存并完整顺读新增/直接两侧/本人注；root随后实际完整读新增/直接两侧/本人注，非writer POST通过，本人注行政同步并释放。未核代码或复现，不授DAY。

- `SF-2026-ARXIV-2610-22438` — Daily2026-10-20窗Oct19；[exact-v1](https://arxiv.org/html/2610.22438v1) §2–5.2定义/匹配控制/precision与限制；非作者校准3+1+2=6。systems实际必要原域与Ch30具体owner独核通过，root授单段/本人注。只采W/Δ身份、谱定义与matched random/non-alignment控制；不授post-training必深、uniform scaling普优或跨harness性能反驳。作者实际保存并完整顺读新增/直接两侧/本人注，root已实际非writer完整新增/直接两侧/本人注POST通过，末注同步，本窄位释放，未核代码或复现，不授DAY。

- `SF-2026-ARXIV-2605-14841` — Daily2026-05-16补May15；[exactv1](https://arxiv.org/html/2605.14841v1)§3–6/Eq5–12/Prop1/T1–3/§5.4/E/T6–8，2+1+2=5。仅固定正交partition替代BA；保等距限image(P)、非loss/质量保证、分项退步/基线预算来源差异、H100不规则访存慢约10%、base/head/PRNG/索引与全费。必要Source、日期、具体owner及本文段经独立复核；未核实现/复现。

- Daily2026-05-09补May08：2605.06175v1§3–5/B必要Eq19→21/25/D.4，5分Source R19通过；只采SVD共享/路由专家及期待补偿边界，保乘积期待可分缺假设、actionhead预算/retention与部署反侧；未核代码/图像素/复现。唯一TRAIN-LORA。

- `SF-2026-ARXIV-2610-21456` — Daily2026-10-17窗10-16；[TITAN exact-v1](https://arxiv.org/html/2610.21456v1) §3–9/必要knockout与配置，2+1+2=5。仅干预敏感性提出更新组件；保counterfactual混杂、各语对重发现、TER反退与发现/训练全费，不采完整唯一circuit或English-pivot排除。root必要Source/actual owner最小PRE独核后授单段及本注窄写；作者已保存并读回，live1017_org_a已实际新正文、完整直接两侧及本注非writer POST通过（ORG_A十二项POST），作者仅行政同步既成事实，不授DAY。未核实现/复现。

- `SF-2026-ARXIV-2610-22236` — Daily2026-10-17窗10-16；[Training-Free OPD exact-v1](https://arxiv.org/html/2610.22236v1) §3–5/AppA/B/C必要层，2+1+2=5。仅teacher-rollout Gram的人口/loop tokenmass与融合精度接口；保fixed-input layer目标非整网保真、correctfilter反侧、matched precision及全部费用。root必要Source/actual owner最小PRE独核后授单段及本注窄写；作者已保存并读回，live1017_org_a已实际新正文、完整直接两侧及本注非writer POST通过（ORG_A十二项POST），作者仅行政同步既成事实，不授DAY。未核代码/复现。

- `SF-2026-ARXIV-2605-01256` — Daily2026-05-06补May05；[exact-v1](https://arxiv.org/html/2605.01256v1)，2+1+2=5。必要方法/条件、直接对照与反侧见本日SUP A6；只采A7指定受限命题，不授普遍能力/稳定/性能保证，全部测量与准备费用保留。root实际必要Source/具体owner及逐字PRE通过，授本单段及本人注窄位；作者已保存并实际self-read；root非writer实际完整正文/两侧/本人注POST通过，指定窄lease释放；仅同步既成事实，不授DAY；未核代码、全部附件或复现。

- `SF-2026-ARXIV-2605-01061` — Daily2026-05-06补May05；[exact-v1](https://arxiv.org/html/2605.01061v1)，3+2+2=7。必要方法/条件、直接对照与反侧见本日SUP A6；只采A7指定受限命题，不授普遍能力/稳定/性能保证，全部测量与准备费用保留。root实际必要Source/具体owner及逐字PRE通过，授本单段及本人注窄位；作者已保存并实际self-read；root非writer实际完整正文/两侧/本人注POST通过，指定窄lease释放；仅同步既成事实，不授DAY；未核代码、全部附件或复现。

- `SF-2026-ARXIV-2604-27796` — Daily2026-05-02补May1；v1Methodology/Experiments/T1–5必要层，2+1+2=5，global谱池分配与rank/parameter/bytes分责差额深入；QR-smallcore旧机制具体复用。保ties/shape/scale、有限对照/全费，不授EYM唯一性、任务无损/实际serving速度或Fisher等价；未核artifact/复现。R54非writer必要Source/actual owner/逐字PRE及root窄lease后真实保存；R55非writer actualPOST已核正文、完整邻接与本人注通过，仅行政同步既成事实，不授DAY。

- `SF-2026-ARXIV-2604-27155` — Daily2026-05-02补May1；v1§2/3、T1、§6/7及R22，2+1+3=6，具体quotient mean缺口深入。只采固定rank/polar gauge与平均共同不变的接口；保task反退、rank r/6r与非完整KnOTS pipeline、数值费用/退化边界。未核实现/复现，不授DAY。非writer `may02_resume_reader` 的R26必要Source/owner/PRE及R28保存后正文、完整邻接与本人注POST通过；root接纳，仅同步本注。

- `SF-2026-ARXIV-2604-23750` — Daily2026-04-29补Apr28自然日；[exact-v1](https://arxiv.org/html/2604.23750v1)§4.1/5/7.1/8.1/9.9/10.3；2+1+2=5。只固定contextadapter幅度/层选择与queryprobe替代，margin定义重排不证纯幅度瓶颈或全网logit线性；反退/调参/全部费用近文。root必要Source/actual owner/逐字PRE通过并授本单段+本人注窄lease；root非writer实际新增正文、完整上下邻接与本人注POST通过，窄lease释放，作者仅同步已发生行政状态，未核实现/复现，不授DAY。

- `SF-2026-GITHUB-UNIRL-PR575` — Daily2026-10-14；[精确 merge 的 lora.py](https://github.com/Tencent-Hunyuan/UniRL/blob/6c828f5ed81649153315d996f0f597e8808ff144/unirl/train/lora.py)，必要 frozen adapter load/inject/hash 路径及作者 CPU/Gloo 负例。仅 tensor 内容一致性，不含配置/最终 GPU checksum；未本地运行或复现。

- `SF-2026-ARXIV-2604-08368` — [SOLAR exact-v1](https://arxiv.org/html/2604.08368v1) §2.1–2.2、§3/Table3–5、A1–A4；仅post-hoc base谱basis/系数/索引/seed传输表示分支。Eq3/4矩阵朝向与basis切片、正文模型名含糊，不认证可执行逐字recipe、稀疏最优或普遍误差界；保MMLU/低precision退步、重构/校验全费及原A/B退路，未核artifact/复现。

- 2026-04-08补充 / `SF-2026-ARXIV-2604-03314` / [exact-v1](https://arxiv.org/html/2604.03314v1)：5分，具体配对模态增量差额深入采用；另一模态生成r²中间映射、两path与stage消费，dynamic分支不可staticmerge，不授无干扰或普遍低latency。 Source/日门/逐字PRE/实际正文及完整局部邻接已由非writer `supp_apr08_reader` 读核；本条仅同步采用边界，不宣布整日报完成或实验复现。

- `SF-2026-ARXIV-2603-12577` — Daily `2026-03-17`补03/16自然日；[exact-v1](https://arxiv.org/html/2603.12577v1) §3.1–3.3/Eq1–8、§4.1–4.6/Tables2–5/Limitations/Appendix B–D。2+1+2=5，shared seed经空间重建算子生成expert增量具体接口差额深入。resume_mar17必要Source/实际Ch30差额与两段逐字PRE经resume_review17_18独核通过，root授本两段/本人注窄锁后落实；seed rank非物化rank保证、zero kernel非router分化、task embedding/ALP完整recipe不采用，任务反退/总费用与静态共basis/独立expert回退近文。D明确best evaluation checkpoint，全部搜索总费用ND；非writer resume_review17_18实际207–248完整sharedbasis→EPT→阶段方向邻接及815–830本人824/邻注回对已核PRE/Source，局部POST通过；更新本人注后最终定点回读待核，不授DAY、普遍稳定/无代价、artifact核验或复现。

- `SF-2026-ARXIV-2603-09493` — Daily `2026-03-12`补查；[EvoPrompt exact-v1](https://arxiv.org/html/2603.09493v1) §3–5/Eq5–14/Tables1–4。2+1+2=5，历史方向与可学习幅度分责gap深入；不采forgetting-free、covariance去相关/独立保证或最少参数/最快。有限CLIP人口、原输出正则混杂、任务退步与历史/参考费用保留。未核图像点位、实现或复现；Source/PRE经mar12_independent_continue独立复核通过，root非作者已实际顺读正文/完整邻接及逐字PRE，actualPOST通过，窄锁释放；未授DAY。

- `SF-2026-ARXIV-2603-07404` — Daily `2026-03-11` 补遗漏；[LoRA-SP exact-v1](https://arxiv.org/html/2603.07404v1) §III–V、TableI/III/IV必要反侧；TableII仅局部rank对照。2+1+2=5，逐输入vector selection/allocated-vs-active差额深入；自由因子/router score不是相应SVD谱，不继承矩阵硬界或任务保证，任务反退/η非单调/全费用与full-bank或fixed-rank回退近文。review_mar11_continue actual necessary Source、Ch30逐字PRE和root窄锁通过；supplement_20260311 窄写一段，review_mar11_continue 非写入者实际正文280–329/342–379、新312段及本人814注回对必要v1；末注证据范围修正后定点实读通过，最终POST通过，窄锁释放，不授DAY；未核artifact或复现。

- `SF-2026-ARXIV-2603-09511` — Daily `2026-03-12`补查；[exact-v1](https://arxiv.org/html/2603.09511v1) §II-B/IV–VI。2+2+2=6，完整训练图调度与低秩执行差额深入。采用静态生命周期/tiling接口和小矩阵反侧；GVSoC模拟、CCT-2、FP32、性能batch1与质量batch8分账，未核真实硅片或artifact。非报告作者root已实际必要原证、Ch30完整相关论点与Ch29/31交接PRE后窄写；非写入者supplement_20260312实际顺读新正文、128–185完整局部邻接及本注，并回对已读原证，POST通过，窄锁释放；不授日级完成。

- `SF-2026-ARXIV-2601-06356` — Daily `2026-01-14` 增量；[Monkey Jump exact-v1](https://arxiv.org/html/2601.06356v1) §3.1–3.4、§5.1–5.3、§8，2+1+2=5，跨既有 projection 的非梯度中心/adapter-only gate 差额深入。全部 E softmax 后 mask，不重归一；base 全执行、EMA 空 assignment 不更新。理论/sequencewise 配方不采用，质量与效率人口/成本/回退近文。peer 必要原证/actual owner PRE 通过，root 授本段及自身末注窄锁；作者已完整局部顺读，root 非写者已实际独读新正文、完整局部邻接及自身末注，actual POST 通过，窄锁释放。未核实现/复现，非 DAY。

- `SF-2026-ARXIV-2601-04823`（Experimental）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.04823v1) §3.2–3.3/Eq5–12/Alg1、§4.1、§5.1–5.3及必要A.1–A.3。采用base-MoE专家按saliency增长active rank与allocated/active预算分责；router共同更新与whole-expert消融归因限制、ceil quota/event数及expert/module计数口径不明，不授精确等终态预算或省显存。4 L40S48GB/ZeRO2/bf16/1epoch/3runs、OLMoE MMLU与Phi ARC反侧、43.2/32.7h长于LoRA39.7/30.2h保留，不采用medical训练split泛化保证。日作者必要源/actual owner PRE，root实际方法、关键对照与完整nested-rank邻接核后写两段；非写入者实际顺读278–346的两段、完整邻接与末注，POST通过，未核实现/复现，非日级完成。

- `SF-2026-ARXIV-2602-21397`：[v1 §3 / Table IV 与 rank 对照](https://arxiv.org/html/2602.21397v1)。只采用深层低秩 prompt、共享位置系数与 frozen-feature drift 约束；不称权重 LoRA merge。低秩单独 77.51→77.06 及 base/novel 取舍保留。非原 packet 作者必要原证/actual owner PRE 与窄写完成；root已实际顺读正文、完整邻接与自身末注，POST通过，未复现。

- `SF-2026-ARXIV-2602-22538` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22538v1)，special-token校准nullspace/模块scale proxy与整网非线性边界。2+1+2=5，具体owner差额深入；限制、反侧、完整费用与原分支回退近正文。root实际必要原源/owner PRE通过并授单段窄lease；作者正文/完整邻接/自身末注已顺读，root非作者实际正文/完整邻接/自身末注POST通过。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-18055` — Daily `2026-02-24`；[MAGE exact-v1](https://arxiv.org/html/2602.18055v1) §4.1/Eq1/Fig3–4、§5.1/5.6/5.7/§7。2+1+2=5，input/output四update责任的具体gap深入；同totalrank与onlyseenimage/text边界，freeze不等关闭forward的原文冲突近正文，不采用未清晰定义的PEMA公式或通用遗忘/新模态保证。8H100六任务约一周仅作者设置，专家成本随模态增长。root 必要原源/actual owner PRE通过授一段窄锁；作者实际正文与完整邻接写后顺读，root 非作者实际正文/完整邻接/自身末注 POST 通过，窄锁释放。未核实现或复现，非日级 Gate。

- `SF-2026-ARXIV-2602-10993` — Daily `2026-02-13`；[LoRA-Squeeze exact-v1](https://arxiv.org/html/2602.10993v1) §3/Alg2、§4–5/Table1及D小核推导。2+1+2=5，训练/部署rank差额深入；小核精确谱重参数化不授RSVD完全最优或任务无损，极端压缩退步、refinement/annealing与真实搜索/训练成本就近保留。alpha/shape与训练状态identity为接口验收推导，不冒称原文已实现迁移。root实际必要原源/current owner PRE通过授Ch30窄锁；实际两段正文、前后邻接与末注已由root非作者POST通过，窄锁释放，日级未授；未核代码或复现。

- `SF-2026-ARXIV-2602-06208` — Daily `2026-02-10`；[Emergent Low-Rank Training Dynamics exact-v1](https://arxiv.org/html/2602.06208v1) Ass3.2–3.4/Theorem3.5、§4–5及AppF1–2。2+1+2=5，task-conditioned初始化具体缺口定点深入，不重读无关全proof；保留固定W2/smooth/whitened/gradient decay与gap，小block更新不授权重恒rank/任意LLM。A100、FashionMNIST full-batch1500epoch五trial与VGG16缩pool/CE/SGD250epoch，head-only/角度/宽度反侧保留，precision及总成本未披露，未核实现/复现。root必要源与owner写前通过并授窄锁，实际POST待非作者核；日级Gate未授。

- `SF-2026-ARXIV-2602-06385` — Daily 2026-02-10；[Muon/LoRA exact-v1](https://arxiv.org/html/2602.06385v1) §3–6/Thm5.7/6.2/Prop6.7、§7与§8限制。2+2+2=6，factor正交化到product谱的具体gap深入；仅采用smallinit/active sqrt(di)同步与boundedfactor条件，不授离散Muon或全LLM收敛，L2另目标与多余mode泛化压力保留。RoBERTa/SST2与LLaMA3.2-1B/Alpaca rank8仅谱观察、toy60×70/r5，不采性能数字；硬件/precision/seed/SLO未披露，无复现。root必要原源/owner写前通过，实际POST待核。

- `SF-2026-ARXIV-2602-06358` — Daily 2026-02-10；[SHINE exact-v1](https://arxiv.org/html/2602.06358v1) §3.1–3.4、§4、§5.1–5.4、AppA/B2/B5–6。2+2+2=6，跨layer/token memory到generated-adapter接口gap深入；区分MetaLoRA与生成LoRA及两阶段前向，不采用反传等价、zero-cost或lossless压缩。Qwen3-8B/Meta128/generated8/M148、8A100与作者合成QA设置，ICL69.4高于55.6及长文/多轮反侧保留；precision/batch/concurrency/seed未披露，未复现。root必要源与owner写前通过，root非作者实际正文/邻接与末注POST通过。

- `SF-2026-ARXIV-2602-06204` — Daily `2026-02-10`；[exact-v1](https://arxiv.org/html/2602.06204v1) §3–4、§5.1–5.4关键评价、§6、A.2–3/A.6、B.1–3/B.6–8必要配置。5=2+1+2，具体 owner gap 定点深入，root 必要原源/owner 写前通过。只采用 effective multiplier/初始化的受限 scaling 与 FFT 必要非充分迁移；finite-T/single-sample/SignSGD、Gaussian简化、RoBERTa/head、单seed42/grid反侧保留，不授完整AdamW理论或A6000实测。4H200/BF16有限作者实验，未核代码/复现；root实际正文/邻接及末注非作者POST通过，日级Gate未授。

- `SF-2026-ARXIV-2602-05495` — Daily `2026-02-07`；[Transport and Merge exact-v1](https://arxiv.org/html/2602.05495v1) §4.1–4.3、有限结果与A3/A5/A6/B1/D。2+2+2=6，具体异构channel/layer coordinate transport缺口深入；不采相关性=功能保持或Eq14/15残差recipe，2Kstimulus/k128及校准/求解成本、更大source反侧保留。root实际必要源/owner写前通过，正文/邻接及末注root实际非作者POST通过；未复现。

- Daily 2026-09-30，Experimental：[adaptation compiler exact-v1](https://arxiv.org/html/2609.37371v1) §3–11支持有限四程序的offline geometry预测与utility择程序；保留LOFO、Gemma低于default和offline穷举成本，不采用任意program synthesis、零样本跨base迁移或已实现confidence fallback。sep30_evidence_check必要来源审阅与写入，未复现实验；实际正文/邻接待root非作者写后复核。

- `SF-2026-ARXIV-2604-22783`（Status: Experimental）：[Activation-rank PEFT exact-v1](https://arxiv.org/html/2604.22783v1) §2.1/§3.1–3.2、§4/Table 2、§7；Daily 2026-04-28。只采用 adapter-specific `[B,S,R]`→汇聚后 `[B,R]` 的可训练中间态分支，base activation、workspace 和整体峰值仍分别计量；固定/可学习汇聚、额外参数、词面质量与最高 8B 受测边界保留。root 已独立完成 source→owner，并实际顺读新增正文、邻接与本 note，写后通过；未复现实验，不代表当日日级 Gate。

- `SF-2026-ARXIV-2604-22464`（Status: Experimental）：[MADE-IT exact-v1](https://arxiv.org/html/2604.22464v1) §3.1–3.2、§4/Table 1–2 与 Appendix B；Daily 2026-04-27。只采用同基座任务模型流的低秩 expert 子空间相似度、无额外路由训练的输入投影匹配与跨模块 task-origin 一致性作为 task-prototype 之外的条件分支。训练免费仅指不训练额外 router，完整模型适配、SVD、合并和推理扫描仍有成本；CLIP-ViT 图像分类结果不证明生成式 MoE、端到端时延或生产持续学习。root 已完成必要源→owner 并写入实际正文，待 apr01 对实际正文及前后衔接做非作者写后核；未复现实验，非整日报 Gate。

- `SF-2026-ARXIV-2604-22127`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.22127v1) §3.1–3.3/Table 1、§4.2–4.6/Table 3、§7；Daily 2026-04-27。只吸收 hybrid 组件类型与串/并行拓扑成为 LoRA placement identity 的受限条件。两模型均为 sub-1B、单训练 seed、固定 rank 但 trainable 参数量不同；同预算和多 seed 仍是待验证条件，不把作者的 attention-only 排名外推。未复现实验，待独立写后与整日 Gate。

- `SF-2026-ARXIV-2604-19254`（Experimental）：[ShadowPEFT exact-v1](https://arxiv.org/html/2604.19254v1) §3.1–3.4/Eqs1–9、§4.1–4.7/Tables1–2；采用随层深和 base hidden 演进的 attached shadow state 与固定 launch state、mergeable delta 的资产责任分支。Table1 detached 36.09/62.11 对应 attached 76.92/77.11 只说明受测配置不等价，SQuAD/20News 退步、额外 shadow 执行、预训练预算不匹配及尾延迟/SLO 未证均保留。root 必要 source→Ch30 写前与[修正后实际正文写后非作者复核](../../papers/2026/04/_sources/daily-20260422/V3_ROOT_19254_WRITE_AFTER.md)均通过，未复现实验。

- `SF-2026-ARXIV-2604-16332`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.16332v1) §3–5/Limitations 与必要 soft-label/encoder–decoder 对照。采用 annotation-disagreement×逐 item loss 的 rank 验收分账，不推 rank 唯一因果、争议数据应删或 soft labels 已修复；四 encoder/two decoder/NLI/最多100标注者范围。root source→owner 已实际独立通过；实际正文及相邻衔接写后非作者复核通过（root）。实验未复现。
- `SF-2026-ARXIV-2604-16826`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.16826v1) §4.1–4.2/§5.1–5.4/Table1–3。采用 B-concat SVD/energy shrink 与有效 delta norm 恢复的 pre-merge proposal，明确 gauge-sensitive proxy、finance 退步与无数据不等无验证；不推普遍最优。root source→owner 已实际独立通过；实际正文及相邻衔接写后非作者复核通过（root）。实验未复现。
- `SF-2026-ARXIV-2604-16940`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.16940v1) §3.3/§5–6。采用 FullFT 后 sign/mean-scale 与 quantization-residual SVD 的资产压缩分支，不称训练 LoRA、统一 byte cap、原质量无损或通用时延节省；预算与质量反例保留。root source→owner 已实际独立通过；实际正文及相邻衔接写后非作者复核通过（root）。实验未复现。

- GRASS（Status: Experimental，SF-2026-ARXIV-2604-07808）：[exact-v1](https://arxiv.org/html/2604.07808v1) §3.1–3.3、§4.3–4.4/Table2–8、Appendix A。采用原参数层抽样与全层 CPU optimizer 历史/当前 GPU working set 的差别；冻结层保留陈旧 MGN，norm 不等于无偏重要性或质量保证。作者 2×H10080GB、TinyLlama/Gemma2B/LLaMA2-7B、三次 accuracy runs；memory 表 batch1/长度1024，throughput batch4/长度1024，precision、部署concurrency/SLO未披露。作者侧必要证据和真实正文已核，待 root 非作者写后复核；未运行实现或复现实验。

- `SF-2026-ARXIV-2604-08749`，Experimental：[exact-v1](https://arxiv.org/html/2604.08749v1) §3/§5.1–5.3/§5.6/§6/§8。固定随机 scaffold、可训练幅度与低秩因子是从零训练分支；3M～900M WikiText-103 同架构单 epoch 的 loss 均高于全量训练，900M 3.950 vs 3.156。Table 9 H200/bf16/batch32/128-token blocks 的大模型吞吐比为1.00，不能由内部可训练参数占比推出 wall-clock 加速；部署 seed/PRNG 身份不保证跨框架任意实现一致，ASIC效率只是展望。root 已完成必要原文与实际正文/相邻链路的写后独立复核，通过，本地实验未复现。

- [2604.05426v1](https://arxiv.org/html/2604.05426v1)，Experimental；§5–8。采用base/adapter执行解耦、grouped forward/backward及rank-local adapter；base FSDP all-gather仍存在。Loss-based exit、runtime backfill与最终模型质量分别验收，最大吞吐倍数不外推。

- `SF-2026-ARXIV-2605-06733`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2605.06733v1) 支持以共识子空间与共享参考坐标聚合异构 rank LoRA；证据限作者 GLUE、SuperNI、稀疏参与和客户端设置，不覆盖恶意参与者、通用隐私保证或任意非 IID 任务。

- [Scale-QLoRA v1](https://arxiv.org/html/2609.04526v1)，2026-09-07 Daily：§3目标 scale grid 下的训练/导出权重身份、§4–6有限任务与表达边界。正文不采用通用质量/速度优势；exact merge 以 codes、grid、clamp、layout 一致为条件，不等于高精度 LoRA。未独立复现 artifact。

- `SF-2026-ARXIV-2604-26340`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.26340v1) §III-C–F/Algorithm 1、Table I–II 支持固定探索期后的逐 module 硬路由计数、一次性 expert/optimizer-state 物理裁除、gate 重排及后阶段关闭平衡损失；不是在线漂移阈值自动触发，后阶段吞吐不含探索/重建，ScienceQA 有低于对称 MoE 的切片。可回滚 mask、完整 checkpoint 与质量回归是本文工程边界，不冒称原文验证任意裁除可逆；本轮实际正文与相邻衔接已经非作者写后复核通过（root），未复现实验。

- Code2LoRA（repository-conditioned generated adapter；Status: Experimental）:
  https://arxiv.org/abs/2606.06492

- Program-as-Weights（specification-to-neural-program compilation；Status: Experimental）:
  https://arxiv.org/abs/2607.02512

- How LoRA Remembers?（stubborn-token exact recall；Status: Experimental）:
  https://arxiv.org/abs/2605.30260

- S0 Tuning（recurrent launch-state adaptation；Status: Experimental / Artifact Identity Inconsistent）:
  https://arxiv.org/abs/2604.01168

本轮 Review 保留低秩增量、QLoRA 和动态 Serving 主线，补齐参数 shape、数值例子、initial state、SFT objective 接口、activation 边界、adapter composition 与 checkpoint metadata。Preference optimization 仍属于第 31～34 章。

Primary-source 校验入口：

- Edward J. Hu et al., "LoRA: Low-Rank Adaptation of Large Language Models", 2021: https://arxiv.org/abs/2106.09685
- Tim Dettmers et al., "QLoRA: Efficient Finetuning of Quantized LLMs", 2023: https://arxiv.org/abs/2305.14314
- Efficient Reasoning on the Edge（post-prefill routing 与 training-defined KV compatibility；
  Status: Experimental）: https://arxiv.org/abs/2603.16867
- Scaling DoRA（Status: Experimental；factored norm、fused kernel 与 compatibility dispatch）:
  https://arxiv.org/abs/2603.22276

### Daily integration evidence trace

- `SF-2026-ARXIV-2603-02885`：[exact-v1](https://arxiv.org/html/2603.02885v1) §2.2–2.4、§3.2–3.5/Algorithm1、§4、§5.1–5.4/§6。采用 hTask 的空间饱和/时间 overlap 取舍、冻结 base 无 weight-gradient 的调度边界及 chunk alignment 的 padding/KV 代价。作者测 2.7B/7B/13B/30B、A40/H100、64/128/256 序列及三类 PEFT；与 HF-PEFT、NeMo、SL-PEFT 分别搜索支持的 parallelism。低负载禁用 task fusion/operator orchestration/data alignment 分别降低吞吐 36.1%/30.3%/22.5%，重负载 task fusion 仅 6.25%；宣传中的 2.33× throughput 与 5.29× memory 不是同一指标，H100 的 5.29× throughput 另有评价条件。128-GPU Philly trace 是模拟，不是实际多租户生产部署；精确 dtype、重复运行不确定性及生产 SLO 未完整披露。作者必要正文审阅完成；root 已核必要原文与实际段落及邻接，非作者 POST 通过，未本地复现。

#### Source-specific exact-v1 Review notes

- SF-2026-ARXIV-2606-28479 — primary arXiv:2606.28479v1; exact-v1 URL=https://arxiv.org/html/2606.28479v1; Method=https://arxiv.org/html/2606.28479v1 — §III Threat Model and Methodology; Evaluation=https://arxiv.org/html/2606.28479v1 — §VI Utility Evaluation; Non-proof=https://arxiv.org/html/2606.28479v1 — §III Threat Model and Methodology; III-A Threat Model; VII Discussion。

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22878` — [Priority-Aware Learning-Unlearning Correction for Dynamic Decentralized LoRA Fine-Tuning](https://arxiv.org/html/2606.22878v1)，`arXiv:2606.22878v1`。方法：`arXiv:2606.22878v1` §III-A–C 式 (1)、(4)、(9)–(11)，§IV-A 式 (14)–(15)、附录 A，§IV-B 的有限轮差距分析与 §IV-C 式 (32)：固定设备输入基，邻居混合输出因子，成员变动后先初始化再按层组安排有限轮校正。投影采用附录的列正交归一条件；固定基重表示的限制和两设备混合反例是本章推导。实验：`arXiv:2606.22878v1` §V-A、§V-C 表 II–III。压力测试晚层组给两步本地更新和 10⁻³ 近端系数，早、中组各一步、系数为零，表 II 三组 γ 都为 0.40，不能据此补出唯一的同步与拓扑配方。表 III 仅退出、60 轮，完整、统一、只调拓扑三项归一化通信为 0.58、1、1.17；不与混合事件曲线拼接。边界：`arXiv:2606.22878v1` §III-C、§VI 未给出生产尾延迟、未测分布、形式隐私或精确删除保证；表中差距不当成可直接求得的 oracle 差。条件、版本或预算不符时停止校正路径，保留失败记录；只有仍满足撤销要求的旧版本才可回退。未复现实验。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-15734:start -->
- `SF-2026-ARXIV-2606-15734` — Daily `2026-06-15`；primary `arXiv:2606.15734v1`；Books review `books-review:SF-2026-ARXIV-2606-15734`。

  **已吸收的语义增量：** continual post-training可把document-specific gradient变成indexed retrievable artifact，在query时临时apply并在请求后rollback，避免shared-weight cumulative drift
<!-- daily-books-trace:SF-2026-ARXIV-2606-15734:end -->

- `SF-2026-ARXIV-2601-03648` — Daily `2026-01-09`；[ELO exact-v1](https://arxiv.org/html/2601.03648v1) §3.1–3.3、§5/7、Appendix B。原2+2+2=6，detach浅函数→重接→全模型alignment是执行graph而非仅更新集合的具体缺口；bulk/重接/后训练预算与质量、peak分账，zero-alignment反侧与非matched token/compute保留，不授首尾天然owner/无损或全流程headline。未复现；jan01_v3实际必要原源/owner写前核通过并授窄锁，jan01_v3已实际正文/前后邻接/源注POST通过，日级Gate未验。

- `SF-2026-ARXIV-2512-24603` — Daily `2026-01-02`；[CLoRA exact-v1](https://arxiv.org/html/2512.24603v1) §IV-A–D、§V-A/B/D。5分针对共享 basis/module coefficient 的具体知识缺口深入受影响机制，只采用参数与容量分账、固定 merge 和 SADE 代理边界。ViT-B/16 ImageNet21k、VTAB19/rank8，部分 baseline 引用原配置，hardware/precision/seed 未披露；93.9%只涉及正则项 GFLOPs，未核端到端加速。未复现实验；root必要原源与owner写前核通过，root实际正文/前后邻接及末注写后非作者复核通过。

- `SF-2026-ARXIV-2602-04998` — Daily `2026-02-07`；[Learning Rate Matters exact-v1](https://arxiv.org/html/2602.04998v1) §4.2–4.3/§5、Appendix B/H。原3+1+2=6，设计反证深入，仅采用方法特定LR搜索/peak与稳定窗口的比较契约；三个decoder、数学/代码、rank/batch只部分组合，Qwen/Gemma三runs与Llama例外不合并，FP32adapter/bf16base配置保留。PiSSA稳定范围/DoRA低rank反侧仍有效，不采用全部初始化Hessian因果、所有变体无价值或遗忘优势已否定。未运行实现或复现；root实际必要源/owner写前通过，root实际107正文/98–119邻接及810末注非作者POST通过；日级Gate未验。

- `SF-2026-ARXIV-2601-06305` — Daily `2026-01-14`；[Why LoRA Fails to Forget exact-v1](https://arxiv.org/html/2601.06305v1) §3/4.2/5、Appendix A.1/A.2。2+2+2=6，仅采用基座继承风险、强度/方向分账及有限 dropout/谱正则/缩放尝试，不采用 trigger subspace oracle 或 Prop4.2 阈值保证：A1 的负 margin 上界在证明 Eq16 被换成下界，有限反例满足原假设但缩放后 margin 仍负。Eq10 未明确 U/V 截断维度，Fig2 top32 是分析对象，不能补造 top-k 实现；完整正交基会使该 penalty 退为 factor norm。RTX5060Ti16GB/309024GB、BERT/RoBERTa/Llama、BadNet/InSent、SST2/CR/CoLA、rank8/16，部分 baseline 引旧结果，其他取 best-of-runs，非等预算均值；精度、完整运行与成本未披露。未运行代码/复现；root 必要原源与实际 owner 写前通过，root 已实际顺读正文/前后邻接/末注，非作者 POST 通过，日级 Gate 待验。

- `SF-2026-ARXIV-2601-05903` — Daily `2026-01-13`；[HAPS exact-v1](https://arxiv.org/html/2601.05903v1) §3.2–3.4/§4.7。原评分保持，具体owner差额深入；仅采用输入生成LoRA、joint architecture/parameter identity与bucket/BMM成本；pricing模拟非生产账单，不授通用性能/安全保证。未运行代码或复现实验；root实际必要原源/现owner写前核通过并授窄锁；root实际正文/前后邻接及末注非作者POST通过。

- `SF-2026-ARXIV-2601-09398` — Daily `2026-01-16`；[ACT exact-v1](https://arxiv.org/html/2601.09398v1) §4.1–4.3/Table3/Appendix A/B。2+2+2=6，同坐标 answer activation 差→per-donor union row-mask→taskvector 的具体 gap 深入；optional 全参SFT分账，不授exclusive ability/无损能力保留、90%选择亦非全域稀疏。capture/search与训练成本、不同SFT配置/partial retention反侧相邻。未核实现或复现；root必要原源/owner写前核通过并授仅两段窄锁，实际正文L589/591、L581–599邻接及末注非作者POST通过，锁释放；日级未授。

- `SF-2026-ARXIV-2601-09512` — Daily `2026-01-16`；[CLARE exact-v1](https://arxiv.org/html/2601.09512v1) IV-C/D、Algorithm2与TablesI–III。2+2+2=6，按阶段增长的 discriminator 银行与 adapter 容量分离、两阶段冻结和 many-to-one 映射是具体差额；z-score 扩张与 raw-error 推理不合并成同一已校准 gate。LIBERO 模拟、冻结 DINOv2/CLIP、10 continual tasks/每任务50 demos、20K adapter+2K discriminator steps、三 seeds，γ/容量与 encoder-only 反侧保留；不授旧路由不被抢、零遗忘、sublinear 总存储或真实 20 Hz deadline，hardware/precision/端到端延迟未披露，未核实现或复现。root实际必要源/owner写前通过并授窄锁，root已实际顺读L733–750及本末注，非作者POST通过，窄锁释放；日级未授。

- `SF-2026-ARXIV-2602-09719` — Daily `2026-02-12`；[ScaleNet TTA exact-v1](https://arxiv.org/html/2602.09719v1) §3.1–3.3/Eq3–19、§4.1–4.4/Table2。2+2+2=6，具体在线更新/控制器与 reset 差额深入；采用 per-query Q/V rank4 LoRA、prompt NLL、gold 监督元训练的 layer/step learning-rate scale 与一阶近似，不采用 Eq2 Bayes 桥接、单调生成质量或无成本。BF16、每任务30K训练/300测试，动态 base LR .01 与固定 .05 分账，NQ 反退和 prompt 信任/rollback 保留；hardware、seed、端到端 adaptation latency 未披露，未核实现或复现。root 必要原源/owner 写前通过；root 已实际核两段、前后邻接与末注，非作者 POST 通过，本项窄锁释放；日级 Gate 未授。

- `SF-2026-ARXIV-2602-15539` — Daily `2026-02-19`；[exact-v1](https://arxiv.org/html/2602.15539v1) §4–5/Eq13/Tables3–5；2+1+2=5，输入×layer×step已训adapter硬择具体差额深入，feature KL归一不明、双分支/guidance成本及subject/style反侧保留，不授免费或普遍质量。 root必要源/actual owner PRE通过授一段窄锁，作者正文/完整邻接已顺读、root非作者实际正文/完整邻接/末注POST通过，窄锁释放；未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-13069` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.13069v1) 必要方法、关键对照/直接限制；2+1+2=5，具体 owner 差额深入。原函数factor重算与old-state梯度/更新顺序；Apple/MLX进程预算非任意device免费等价。root PRE通过授窄锁，作者完整邻接已顺读，root非作者实际正文/完整邻接/末注POST通过，窄锁释放；未运行artifact或复现，非日级Gate。

- `SF-2026-ARXIV-2602-16835` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.16835v1) §3.3–4.3/6–8/defense说明。2+1+2=5，selected-row tiedΔW具体差额深入；probe仅association、recipe冲突与utility/预算/whitebox边界保留。root必要原源/actual owner PRE通过并授窄锁，作者实际正文/完整邻接/末注已顺读，root非作者实际正文/完整邻接/末注POST通过，窄锁释放；未核实现或复现，非日级验收。

- `SF-2026-ARXIV-2602-16936` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.16936v1) §3.2–3.5/4/C.2；2+2+2=6，Select-N-Fold 初始化函数与训练支集差额深入。错误 covariance 界、因子平均/人口差异、rank/模型配置冲突及 broadcast/buffer/fold 成本近正文，不授零聚合或隐私保证。root 必要原源/actual owner PRE通过并授窄锁；作者正文/完整邻接及末注已写后顺读，root非作者实际正文/完整邻接及末注POST通过，窄锁释放；未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-16456` — Daily `2026-02-20`；[LoRSum exact-v1](https://arxiv.org/html/2602.16456v1) §3.1–3.3/Theorem3.1/4.1/5–6。2+1+2=5，固定batch X/S与变factor隐式full-step投影差额深入；ρ0理论/实用prox、diagonal近似、stochastic更多K反侧与缓存/内循环费用近正文。root必要原源/actual owner PRE通过并授一段窄锁；作者正文/完整邻接已顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放；未核代码/复现，非日级验收。

- `SF-2026-ARXIV-2602-17809` — Daily `2026-02-24`；[SBA exact-v1](https://arxiv.org/html/2602.17809v1) §3.2–3.3/Theorem1、§5.1、Limitations、Appendix F。2+1+2=5，正交 adapter 的局部切空间 posterior/QR 回流具体差额深入；集中 MAP 与二阶近似、curvature 成本、多次 forward 和蒸馏不保留完整不确定性边界近正文。root 必要原源/actual owner PRE通过并授窄锁；作者写后正文/完整邻接与末注已实际顺读，root 非作者实际正文/完整邻接与自身末注 POST通过，窄锁释放。未核实现或复现，非日级验收。

- `SF-2026-ARXIV-2602-17385` — Daily `2026-02-21`；[TAK exact-v1](https://arxiv.org/html/2602.17385v1) Eq3/7/8、§4、Appendix B/E。2+1+2=5，具体owner差额深入；初始化JGram预计算→后续regularizer；聚合heuristic非精确sum、O(1)仅任务数、二次factor费用/原数据更准/linearization近正文。root必要原源/actual owner PRE通过并授窄锁；作者实际正文/完整邻接已顺读，root非作者实际正文/完整邻接/自身末注POST通过，锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-17559` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17559v1) §3.2–3.3/Table1、§4.2/5、A.2.1–2。2+1+2=5，full-ΔW empiricaldiagF与task-end merge/reinit具体差额深入；O(1)仅taskcount、6GB估计/塑性反侧/长序列漂移及回退近正文，不授零忘或普遍低成本。root必要原源/actual owner PRE通过并授窄锁；作者正文/完整邻接/自身末注实际顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-23197` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23197v1)，必要原段/对照与局部反侧见当日core/owner packet。fresh非旧packet作者独核具体原证与actual owner差额，获root该owner窄ownership后写一段；作者正文及完整邻接实际顺读，root非写入者实际正文、完整邻接与自身末注POST通过，窄锁释放。采用正文窄命题，局部错误不授理论/全系统保证，未核实现或复现，不授日级Gate。

- `SF-2026-ARXIV-2601-06788` — Daily `2026-01-14`增量；[Artificial Entanglement exact-v1](https://arxiv.org/html/2601.06788v1) §III/IV、II Default Experimental Setups/Fig19与IX Eq84，2+1+2=5，A内部tensorized参数化差额必要深入。只采用DeltaW仍BA_MPS、core/bond/tensorization/重建与状态成本；posthoc entropy非训练结构/能力因果，不采no-hair普遍定律、VIII全证明、整体速度或参数节省⇒质量。Fig19最优loss无明显降低、打印2×10²不修、独立LR与完整contraction/forward费用保留；硬件/precision/完整seed搜索预算未披露。root必要source/actualCh30 PRE通过并授最小一段及自身note窄锁；作者实际40–111完整写后邻接与本注顺读、限定diff-check通过，root非writer实际40–111完整邻接/新正文75及自身note925–932 POST PASS，Ch30锁释放。未核artifact/复现，非DAY。

- `SF-2026-ARXIV-2601-07309` — Daily `2026-01-14`增量；[ARM exact-v1](https://arxiv.org/html/2601.07309v1) §3.1–3.3/Eq1–8/Algorithm1、§4.1–4.3/Tables1–3和AppendixC。2+1+2=5，role-span校准→backbone选择→固定其他benchmark保护集相减→donor神经元局部移植差额必要深入；不授saliency因果/无损能力保持、跨架构/tokenizer或完整最优recipe。Qwen3-8B/Qwen2.5-7B、699tasks/1240校准轨迹与suite平均绑定；个别任务退步、多模型前向/候选与dev搜索/校准状态及回归全费近正文。root必要源/actual owner PRE PASS并授本段/自身note窄锁；作者已顺读实际完整邻接与本注，root非writer实际完整608–634邻接/正文619及自身933注POST PASS，窄锁释放；root未额外重读作者Table3/AppC范围，不冒授该额外范围独核。current官方abs v1无已有明确withdraw/correction，Jan13公告与真实注册上界落BJTJan13；未核artifact或复现，非DAY。

- `SF-2026-ARXIV-2602-11965` — Daily `2026-02-14`补查；[MaT-LoRA exact-v1](https://arxiv.org/html/2602.11965v1) §3–7/Eq4–7/13/F2/T1–2，2+2+2=6。仅采用共同basis与未观测时间core的预测proposal/共享支持验收；不采diffeomorphism/任意同rank联合支持/稳定保证，实测训练与测试更慢反侧及状态费用/回退近正文。非作者必要Source与actual逐字PRE通过；作者写后顺读，reviewer非writer实际190–230完整邻接/新209与自身937末注POST通过，root释放Ch30窄锁，不授DAY。未核artifact/复现。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2603-09865` — Daily `2026-03-12`补查；[exact-v1](https://arxiv.org/html/2603.09865v1) §3、§4.1–4.4及Appendix A.3/B.2–B.4，2+1+2=5，联合data×layer梯度聚合与静态placement的具体差额深入。train-support proxy不是独立泛化；不采用逐步必优，stochastic选择不等于所有正内积集合，Top-k反退、单任务回归及两种实现的额外资源近正文。Table4/Appendix Table7的random结果及Table6/文字的LoRA时长冲突，不采精确ratio或全matched保证；precision/seed/CI Not Disclosed，未核实现或复现。root必要Source与逐字PRE通过并写入；非writer supplement_20260312 实际顺读新正文、完整邻接及自身末注并回对必要原证，POST通过，锁释放；不授日级验收。

- `SF-2026-ARXIV-2603-12760` — Daily `2026-03-17`补查；[HiFICL exact-v1](https://arxiv.org/html/2603.12760v1) §3.1–3.4/Eq1–4、§4/5/Tables1–3与直接消融，2+1+2=5。虚拟K/V的归一化质量与零value非整体no-op差额采用；给定单head的分解不是全模型ICL等价，固定LoRA资产也有输入相关activation。CHAIR子指标反退及低参数不等低总费近正文；具体设备、precision、完整搜索与服务SLO未完整绑定。必要原证与唯一owner/PRE经独立复核，未核代码或复现，不采用全任务等价或普遍幻觉减少。

- `SF-2026-ARXIV-2603-15990` — [exact-v1](https://arxiv.org/html/2603.15990v1)§3–5/Eq1–7/Tables1–5、A.1–2/B.1–3/Tables6/8/Alg1与C.2/Table9；官方main只定点canonical helper，不冒实验commit或完整实现。仅训练后checkpoint-token consumer及简单谱/监督人口边界，不采重根唯一方向、普遍能力/安全或端到端速度保证；未核artifact执行或复现。

- `SF-2026-ARXIV-2603-17782` — [exact-v1](https://arxiv.org/html/2603.17782v1)必要§2–4/T2–8及S1配置反侧。仅少标签容量选择与curated-validation/uncurated-test人口的受限分账；保DoRA非单调、dropout/module混杂、标签歧义/类别切片及计时/全费用边界，不采underfit唯一因果、rank64通用最优、无重叠/跨farm保证或部署加速。未核代码、数据实例或复现。

- `SF-2026-ARXIV-2603-27707` — [LoRA/freezing attribution exact-v1](https://arxiv.org/html/2603.27707v1) §3.1–3.5、§4.1/§5.3/T5/§6/T6/§7/8；仅冻结控制削弱低rank独占归因。主5seed BERT四任务与secondary/exploratory架构probe分开，保finalaccuracy/六任务MRPC反退、95%非通用阈值与训练评价全费；不授唯一因果、无遗忘或decoder/长期CL保证，未核repo/复现。

- `SF-2026-ARXIV-2604-00733` — Daily2026-04-03；[exact-v1](https://arxiv.org/html/2604.00733v1)§3/Alg1/4.1–4.4/5，2+1+2=5，纠错深入仅permanent rank参数化/真实模型学习/shape单step分账；保简化attention、1.7B质量/LR未匹配、QR/全部费用，不授8GB完整70B训练或dense capacity，未核实现/复现。

- `SF-2026-ARXIV-2604-02338` — 04-07补04-06自然日；LiME exact-v1 S3/Eq1–5、S4/T2/F4–5、J/K。2+1+2=5，具体owner差额必要深入，仅共享PEFT输出/逐维expert调制与既有表示routing成本身份；不采信息量/风险等价/最佳窗口定理、任意PEFT保证或894M效率拼7B服务收益。root非作者必要Source、实际owner和逐字PRE通过后授两body＋本人note窄锁；root实际新body、完整邻接/marker及本人note非writer POST通过；作者同步本注并实际读回后释放窄锁。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-08881` — Daily2026-04-14补Apr13，supp_apr14_author；[exact-v1](https://arxiv.org/html/2604.08881v1)§3.1–3.3/Eq5–12/Alg1/4.1–4.4与必要C/D，2+2+2=6安全深入；只采probe→FFN row-masked LoRA接口，不采true safety子空间、全部utility保持、<.03%等总费或唯一实现。保Llama MMVet55.2→54/53.9、MGSM67.7→66.1、1280human>92%无双评/CI披露、Qwen TR争议数值不采、partial transfer与全部费。reader必要Source/逐字PRE及实际正文/完整邻接/本人注POST通过，作者仅同步此注并实读回；未核实现/复现。

- `SF-2026-ARXIV-2604-11446` — Apr15补Apr14；[NExt exact-v1](https://arxiv.org/html/2604.11446v1) §3.1–3.3/4.1–4.3 Eq4–11/Alg1、§5T2–6/F5与MMLU直接反側。2+1+2=5具体merged global/local delta→rank1 predictor缺口深入；仅parameterproposal，非optimizer/采样历史恢复，保SVD gauge/zero未披露、FP/LoRA LR/steps/test-repeat差异与任务回退，4A800局部server时间不外推全费用/通用加速。 root必要Source/date/currentowner/逐字PRE通过授两段+本人注窄锁，root实际正文/完整上下邻/本人注非writer POST通过，作者仅同步本注并实读回，窄锁释放，不授DAY。未核实现/复现。

- `SF-2026-ARXIV-2604-12526` — Daily2026-04-16补Apr15，supp_apr16_author；[exact-v1](https://arxiv.org/html/2604.12526v1)III-A～B/Eqs1～3/Lemma1/IV-A～D/T1/F2～3，2+1+2=5，forward参数正交补/后投影及有限容量差额受影响深入。R79必要Source/R64date通过；不授retain输入无损、true minima、zero interference或删除/完整recipe；SVD/投影与全费、有限head/饱和反側保留，未核实现/复现。reader R109逐字PRE/R110实际单段、完整邻接及本人注POST通过；作者仅同步此注并实际读回，不授DAY。

- `SF-2026-ARXIV-2604-17396` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17396v1) §2–4/Eq1–2/T1–6、AppA/B必要/C Alg1/D1–5，2+1+2=5安全受影响深入。只非零init/residual/netupdate与soft单因子约束边界，不补PEFT scaling未披露实现，不采unrestrictedrankopt/零干扰/删除认证。TOFU/WMDP slice反侧/选择门槛/初始化小时非总费保报告。fresh actualSource完成；root逐字PRE通过并授本局部与本人note窄lease，作者已保存并顺读完整邻接；root实际非writer正文/完整两侧/本人注POST通过，lease释放，作者仅行政同步并实读回；不授代码/复现或DAY。

- `SF-2026-ARXIV-2604-17691` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17691v1) §3–4/Eq1–8/Alg1/T1–4与A/C/D/F必要，2+1+2=5，安全受影响投影/AdamW step差额深入。Fisher/probe只样本代理、软回注与KL/重复repair非硬安全，retention比率非风险概率，真实step/optimizerstate分责及全费近文。fresh实际必要Source与root actual owner/A52逐字PRE通过并授窄lease，作者保存并顺读邻接；root实际非writer正文/完整邻接/本人注POST通过，窄lease释放，作者仅行政同步并实际读回，未核artifact/复现或DAY。

- `SF-2026-ARXIV-2604-18124` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.18124v1)必要Source/fresh实际层与本日SUP有效，原分5不改，具体差额必要深入。仅采用上述受限接口，保直接反侧与完整费用，不授整体质量、真实bytes相等、训练加速或一般最优；未核实现/复现。root实际owner/逐字PRE通过授本窄lease，作者已实际写入并顺读完整邻接；root实际非writer新段/完整前后/本人注POST通过，窄lease释放；作者仅行政同步并实际读回，不授DAY。

- `SF-2026-ARXIV-2604-18075` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.18075v1)必要Source与本日SUP有效，2+1+2=5，具体接口差额必要深入。采用上述受限机制，不授完整概率路径等价、语义真值、全任务质量或服务SLO；支持、反侧与全费近正文。root实际owner/逐字PRE、保存正文完整两侧及本人注POST均通过，窄lease释放；作者仅行政同步并实际读回。未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2504-21239` — Daily2025-05-02补May1；[exact-v1](https://arxiv.org/html/2504.21239v1)§3.2–3.5/4.3–4.5/5/T1–2，2+1+2=5，具体owner接口差额必要深入。Boyle仅采逐记忆LoRA/query全局gate及base→adapted forward/KV时序分责；不照录免费推理，不补已实现单/双pass，不授全能力保持或脑机制。root REPAIR_REVIEW§7已实际通过受限Source/评分，随后实际owner/PRE通过并授本单段/marker/本人注窄锁；作者已按许可自然措辞及中英空格整理后实际保存并顺读完整邻接/本人注，root §9实际完整新段/两侧/本人注非writer POST通过、接纳本项整合并释放窄锁；仅同步既成行政事实，不授DAY、实现或复现。

- `SF-2025-ARXIV-2504-20859` — Daily2025-05-01补Apr30；[exact-v1](https://arxiv.org/html/2504.20859v1)§3–5/Eqs1–8/Tables1–4与current必要域，2+1+2=5，逐层activation交互差额深入。保目标label/encoder候选人口、signed非无冲突/原域保持、额外参数非全费、有限反退/网格阈值与全费用，不授推荐福利/LLM普效或精确执行recipe；未核代码/图像/复现。Newton§72必要Source/实际owner/逐字PRE通过，root已核当前完整两侧/本人注并授本单段窄位；Godel已保存并顺读完整新增/两侧/本人注，Newton§77一次非writer实际完整新增/两侧/本人注POST通过，root已消费接纳并释放指定窄位；仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2505-00580` — Noether，Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00580v1)§3/4/Tables1–3/A/B必要，2+1+2=5。Ohm71/86日证/窗后发表角色、92受限Source与105具体owner/原稿有效；作者采用activation结构求值与另dense merge具体差额，保m冲突/固定因子非全表达、逐任务反退/全费。不采全模型速度/普遍quality保证，未看像素、核FFT/数值梯度或复现；root已实际读Ohm105稿/当前完整邻接与本人注并授指定单段/本人注；作者已实际保存并完整self-read，Ohm114实际完整新增/两侧/本人注非writerPOST通过，root已实际消费接纳并释放该指定窄位；非日级DAY。

- `SF-2025-ARXIV-2505-00582` — Noether，Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00582v1)§3–5/三命题/Corollary/Table1–2/A必要，2+1+2=5。Ohm71/86日证/窗后角色、93 Source/反例与105具体owner/原稿有效；作者仅采绑定梯度求和及结构求值/容量接口，保相消、非无条件p倍/1除p稳定、反退/全费。不采未闭定理/配置拼接或wallclock保证，未读B全部输出、看像素/核实现或复现；root已实际读Ohm105稿/当前完整邻接与本人注并授指定单段/本人注；作者已实际保存并完整self-read，Ohm114实际完整新增/两侧/本人注非writerPOST通过，root已实际消费接纳并释放该指定窄位；非日级DAY。

- `SF-2026-ARXIV-2605-03096` — Daily2026-05-07补May06；[HyPA exact-v1](https://arxiv.org/html/2605.03096v1) §2–7/9/Table1、A/B.1/B.3/D/E必要层。2+1+2=5，仅任务锚点后的prompt切空间编辑；保已知二元confounder、ID worst-group选λ、MIMIC/扩展反侧及两阶段/序列全费。不采正交投影、因果删除/公平保证；未核代码/复现。

- `SF-2026-ARXIV-2605-03438` — Daily2026-05-07补May06；[Mantis exact-v1](https://arxiv.org/html/2605.03438v1) §3/Eq6–11、§4/Table1–4、A2、B1–3/Table5–8必要层。2+2+2=6，仅状态/输入/order条件低秩算子调制；保rank非范数/稳定性保证、双序列化非全排列不变、分割及S3DIS反退与全部费用，不授静态merge、全面超FT或5%通用比例。复用B组与root实际必要Source，未核实现/复现。

- `SF-2025-ARXIV-2506-22813` — Godel，Daily2025-07-02补Jul1；[exact-v1](https://arxiv.org/html/2506.22813v1)§3/4/Limitations/A–C必要域，2+1+2=5。Newton49实际Source/评分/当前Ch30差额通过，作者复用其补到Tables9–15反侧；仅采两种target-conditioned预选择/静态合并与输出consumer分责，不把池自投票当gold。保单切片/更多域/过细划分反退、正文/附表口径冲突、双模型与经济单artifact不同费用；不采普效/无损或全部训练同费。未看像素/核代码/复现；版本绑定/独立验收与退路为项目推断。Newton§80已实际完成本新增全文、完整两侧及本人注的非writer POST，通过即生效并释放指定单段；未作整日DAY。

- `SF-2025-ARXIV-2507-00327` — Boyle，Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.00327v1)§3–5/T1–5必要实际读，2+1+2=5，Ch30基座谱容量proxy小gap深入。只采prior/任务更新分责，保非整数/actualrank、SPUprefix/容量混杂、分项反退和全费；不采最优、完整SPUrecipe或医学效能。未核图像素/代码/原权重或复现；root92已实际必要Source/当前owner/91.1逐字PRE通过并授指定单段/marker/本人注，作者按批准稿真实保存；作者已实际完整顺读新增/完整直接两侧和本人注，root95已实际完整新增/两侧/本人注POST及限定两层diff检查通过，接纳第27实际整合并释放指定窄位；本注只同步既成事实，不授DAY。

- `SF-2025-ARXIV-2509-01842` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.01842v1) §3–7/Table2/B必要证明，2+1+2=5。仅单向matrix/联合LoRA因子对L1退出且保dx，与GRASS重采样分开；不采B非增/有限stationarity，保绝对阈值/alpha口径/quantizedFP、.6B LoRA907>892反侧及全费/重评退路，未核实现/复现。Ohm§3/12/14实际日期/Source/评分/具体owner/PRE通过，root仅协调GRASS完整第二段后/SFT objective标题前本单段/独立marker/本人注；已实际保存并完整自读；Ohm§27一次真实非writer完整新增/完整直接两侧/本人注POST通过，依root精确协调本指定窄位已生效释放；仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2509-03740` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.03740v1)完整§3–6/AppendixI位于本日部分HTTP200前缀，curl28尾截AppendixJ，不冒全稿下载成功。2+1+2=5，固定双边basis/全谱幅与普通BA差额深入；保非函数/语义保持、任务反退、医学解释未验证及全费用，不采SOTA/全费倍率/无overhead。未核完整J尾表、图像素/代码或复现；Newton必要Source/具体owner/逐字PRE已通过，root已协调本指定一段/独立marker/本人注窄位；已按批准稿实际保存，Newton17一次实际完整新增/完整直接两侧/本人注非writer POST通过，按已协调规则本指定窄位生效释放；不代整日DAY。

- `SF-2025-ARXIV-2509-03494` — Boyle，Daily2025-09-05补Sep4；[exact-v1](https://arxiv.org/html/2509.03494v1)§3–5/Eq1–7/T1–3必要，2+1+2=5。仅视觉tokenization前共享像素适配/冻结梯度与资产消费分责；保读出/logit非全概率、normalization顺序、表间差/质量反退、预算与源图拆分权限和全费，不授普遍IQA、无损/免费或完整recipe。未核图像/实现/profile或复现；root26实际必要Source/当前owner/50.1逐字PRE通过并授本精确位，作者按批准稿实际写入本一段/独立marker/本人注，root29已一次真实非writer完整新增/完整两侧/本人注及限定两层QA通过，本精确位生效释放；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2509-04442` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.04442v1)Newton73实际§2.1–2.4/3.1–3.3/5/Limitations/A.1–A.5/B.2–B.3必要域直接复用，2+1+2=5，作者未第三Source。仅同base/同probe配对activation差→候选表示，保位置/lr反侧、fewshot需训练、LoraHub30.3vs34.3反退、不同坐标/加性非功能保证与全费；A.5 inverse-perplexity符号冲突不采用/不补recipe。未核代码/像素/真实模型池或复现；作者当前完整owner两侧已读，Newton78逐字PRE通过，root已协调本指定精确位；本批准一自然段/独立marker/本人注已真实保存，Newton81一次真实非writer完整新增/直接完整两侧/本人注POST通过，本指定窄位已生效释放，不预整日DAY。

- `SF-2025-ARXIV-2509-03057` — Boyle，Daily2025-09-05补Sep4；root分担[exact-v1 PDF](https://arxiv.org/pdf/2509.03057v1)pp1–5必要式/表/图caption已实际非请求者核，2+1+2=5。只连续placement搜索与真实裁除/skip分责；保Eq4 identity歧义、任务常量非内容路由、有限配置/质量反退及全费，不授完整多task配方/普遍压缩。未核像素/code/复现；root52实际原PRE/当前完整两侧通过并授本位，Boyle依稿真实保存并完整self-read；root54已一次真实非writer完整新增/两侧/本人注及限定两层检查POST通过，本精确位即时生效释放。仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2509-03234` — Boyle，Daily2025-09-05补Sep4；root分担exact-v1必要Prelim/Method/Experiments/Eq1–10/三定理陈述/T1–4已实际非请求者核，2+1+2=5。只tensorfold固定scaffold/对角向量→高rank与自由度分责；保初始化/轴/seed身份、未闭Theorem3、双轴/任务反退和全部重建/搜索费用，不签任意最优或零成本。未读缺失technicalappendix证明/核code/复现；root71必要Source/具体owner/原PRE与本精确位通过，本一段/独立marker/本人注已真实保存并自读完整两侧；root73实际非writer完整新增/两侧/本人注POST通过，生效释放。Bernoulli继任仅同步既成POST事实，不重读机制正文，不授DAY。

- `SF-2026-ARXIV-2610-06415` — Daily2026-10-07 Oct6；exact-v1 §2–4/6/E2.3/F4–8必要；partial-merged真实activation顺序算子对齐再factorize，保RoPE/VO-only、greedy局部目标、扩rank质量反退及求解/运行全费，2+2+2=6。未核artifact/复现；oct11_missing必要Source/date/owner及修订后逐字PRE通过，root总窄授权，作者已保存并自读；实际非作者POST另记，不预整日验收。

- `SF-2026-ARXIV-2610-06325` — [exact-v1](https://arxiv.org/html/2610.06325v1)，Daily2026-10-07/Oct6窗，2+2+2=6；§2–7/9持续热/电量/phone质量，MLX PR4051八月已公开不重计kernel；reader1 §17必要Source/date/owner通过，literal PRE/实际POST另记，未核代码/复现。
- `SF-2026-ARXIV-2605-28649` — Daily2026-05-29补May28；必要精确v1与实际owner差额见SUP_SOURCES A13，root实际独核通过并授本指定一段＋本人注。作者真实保存并顺读完整新增/直接两侧，root已实际完整新增/直接两侧/本人注唯一POST通过，窄位释放，不预DAY；仅采正文限定接口/对照，未核无关附录、代码或复现。
- `SF-2026-ARXIV-2610-24123` — Daily2026-10-21/Oct20；C03必要原源/actual owner/完整最小PRE已由独立复核者R205通过，依root精确窄授保存原批准单段。采用边界与反侧/全部费用保正文，不授通用保证或实现/复现。作者已自读实际完整新增/完整直接两侧/本注；独立复核者R213一次actualPOST通过，窄位生效释放，仅行政同步不第三读，不授DAY。
- `SF-2026-ARXIV-2610-24107` — Daily2026-10-21/Oct20；C05必要原源/actual owner/完整最小PRE已由独立复核者R208通过，依root精确窄授保存原批准单段。采用边界与反侧/全部费用保正文，不授通用保证或实现/复现。作者已自读实际完整新增/完整直接两侧/本注；独立复核者R213一次actualPOST通过，窄位生效释放，仅行政同步不第三读，不授DAY。
- `SF-2025-ARXIV-2509-06807` — Darwin，Daily2025-09-10补Sep9；exact-v1 III–VIII/TI–VIII、IX/XV与其后静态必要表，拟2+2+2=6/唯一Ch30。仅相对旧MoGU的后半层router/QK联合适配与prefix交接；保probe非因果、数据措辞/运行交接未闭、ASR/US/math反退与全费，不采普遍Pareto/安全/精确recipe或净加速；未核像素/实现/模型运行复现，Source/PRE/root fresh位/actualPOST仅按后到事实。

- `SF-2025-ARXIV-2509-09801` — Carson，Daily2025-09-16补Sep15BJT；[HEFT exact-v1](https://arxiv.org/html/2509.09801v1) §3–6/Table1–2与AppendixA必要文字，2+1+2=5。仅merge后新base接hidden-state干预的顺序/资产分责；保3+3不等3总轮、未配对预算/反序、单BoolQ/无CI、示例loss/读出/Hub复用条件及全费，不采协同因果/普遍净省费/大模型能力等价。未执行代码、核外部repo或复现；Zeno27必要采用/逐字PRE已通过，root本轮fresh授本精确三项，Carson已实际保存；Zeno34唯一完整nonwriter actualPOST已通过，I2生效/窄位释放，仅同步既成事实，不授日级完成。

- `SF-2025-ARXIV-2510-01471` — Hilbert，Daily2025-10-04补Oct03；原2+1+2=5，Lagrange R190互斥首次exact-v1模型/通用接口必要由作者另一角色采用，不第二Methods/科学应用。只确定性LoRA/条件Gaussian head/ensemble与featurecache生命周期gap；保feature-revision数值反侧、ELBO非自动evidence、noise归一/绝对density单位、配置rank混淆及全部成员/重训/缓存/校准费，不采完整recipe、净78%/runtime、全局最优或开放域校准。未核图像素/代码/复现或采用分子应用，PRE/POST只据唯一reader真实层。

- `SF-2026-ARXIV-2610-32866` — Daily2026-10-27，current-v1 §3–7必要，2+1+2=5；2025 coretopk旧事实不重算，本次ReLU/条件功能单元/CLCD差额。保postTopK不补位、验证选prefix/有限2SE与零count非总体、planted非唯一、已知trigger/≤7B/placement和clean反侧及全费；不采全部语义独立/全对称定理/无损后门清除，未核实现或复现。实际独核/POST见本日REVIEW。

- `SF-2026-ARXIV-2610-32142` — Daily2026-10-27，exact-v1 §3/4.2/4.3/5必要，2+1+2=5，仅零输出后随机A噪声与非对称LR窗口差额。保单token/minibatch、rank/时间/带符号交叉项、内部activation、受限seed与固定ηA sweep、非零B不继承理论及全费；不授总能量同比或普适LRratio/稳定，未核全附件/代码或复现。实际独核/POST见本日REVIEW。

- `SF-2026-ARXIV-2610-32581` — Daily2026-10-27，exact-v1 §3–5必要叙述/直接反侧，2+1+2=5；仅source activation变化经bridge→targetnative固定H回归，非parametertransport。保blockmap/grid/bias、独立baseinput与组装非等价、validation系数/梯度标签、拒答移除非安全、均分反退及全费；未核全部表/实现/复现，不授任意架构或E2E速度。

- `SF-2025-ARXIV-2510-02296` — Hilbert，Daily2025-10-04补Oct03BJT；CNS原2+2+2=6，A474唯一首必要/R498指定key闭合。仅concept参数mask排除有限general交集、current与历史mask重叠的Wprev/W0软保持支集；保E6 AND/OR笔误、E3broadcast与20/100校准不闭、非因果功能/零遗忘、T1单概念图像反退/T2组合与50best评价、fusion-only0费/单concept.13%及完整历史/reference/训练费用，不补recipe或免存储。未核全regioncontrol/图像素/代码或复现，整体PRE/真实SAVE/fullselfread/solePOST只本日canonical真实后到层，本注不预签。

- `SF-2025-ARXIV-2510-07566` — Aquinas，Daily2025-10-11补Oct10；exact-v1 §3–6/T1–3、AppA/B与必要分项T7–10/Limits，2+1+2=5，shared-base双loss与task-primary分支/consumer交付边界深入。保NER继续训练与TC固定probe不同人口、loss与downstream反转、分项退步/舍入及下游选参和全部费用；不采任意adapter/base兼容、全任务无损、生成LLM普适或移动端净速，硬件/precision/服务SLO等ND。未核artifact/代码或复现。独立PRE与真实保存/POST仅据本日canonical实际结果，不预签。

- `SF-2025-ARXIV-2510-08034` — Aquinas，Daily2025-10-11补Oct10；首次必要由Godel R26实际精确v1 Sx3–5/Eq2–6/T1–6/checklist供本人整体消费，不第二Methods。2+1+2=5，仅Q/V角色选不同谱端初始化gap深入；保残余/scaling资产、right-factor索引式未闭不照配方、训练不锁原谱方向、placement×initializer混杂、局部反退与全部费用，不采语义角色因果/通用知识保留或净速。本人实际owner/完整两侧已读，未核图像素/仓库/运行复现；PRE/SAVE/完整自读/唯一POST只本日canonical真实层。

- `SF-2025-ARXIV-2510-08513` — Aquinas，Daily2025-10-11补Oct10；exact-v1 HTML HTTP200/exit28/814905 of1179953B partial，必要§2–4/T1–4/A/B/D决定域/E1–2/E4/H/I已读闭合，不冒全部J或K/L。2+1+3=6，仅移动活动原权重切片/过去增量保留与单步状态对最终artifact分责差额深入；保谱非方向、梯度相消/小步常数界、featureGram非全NTK、state迁移未闭与质量/配置反侧/全费，不采universal winning theorem或整训练O(dr)/普速。未核全部曲线/实现/复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2025-ARXIV-2510-08564` — Aquinas，Daily2025-10-11补Oct10；exact-v1 HTML HTTP200/exit0/638779B；§3–6/式1–7/T1–2、A任务/序列、B完整配置/probe/tokenlist、C发现顺序、E1完整T5、F全部组合/残差诊断、G比较方法必要。2+2+2=6，仅冻结读出/按子层激活端与写回端选择更新面及逐阶段新旧消费者分责；保NTB非数词总质量/同prefix因果、norm非唯一贡献、NeXT held-out−7.7及GateUp反退/任务顺序/全费，不采概念未变、零遗忘、MoE精确初始化或通用净速。未核E2/H全部逐任务表/图像素、外部代码或复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical真实层。

- `SF-2025-ARXIV-2510-12266` — Herschel，Daily2025-10-16补Oct15；[exact-v1](https://arxiv.org/html/2510.12266v1) §2–3.4/§4.1–4.3/§5，由Cicero R5首必要交付，2+1+2=5，具体接口差额深入。仅序列选库/容量与token成对ROC激活分责；保Gaussian前提、Top-k取整未闭与吞吐反退/全费，不采普遍质量和净速。local HTML partial与web实际必要层分账，未核代码/复现；整体PRE、真实SAVE/自读与sole actualPOST以本日canonical实际后到层为准。

- `SF-2025-ARXIV-2510-11598`：Popper，Daily2025-10-15补Oct14；整体消费Epicurus R10首次必要§3/Alg1/Eq2–6/§4/T1–6/A2T7，2+1+2=5。只临时task/query/shared部署三状态；保first-order近似、任务/样本反退及重复训练全费，未第二Methods/代码/复现。PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-11696`：Popper，Daily2025-10-15补Oct14；整体消费Epicurus R12首次必要§3/Eq3–10/§4/T1–3/AppG/K，2+2+2=6。仅quantbase/adapter/关联动态noise的训练身份；保层名张力、AQN反退/短程计时与全费，不授独立加噪/精确PG/普遍速度。未第二Methods/代码/复现；PRE/SAVE/自读/solePOST只本日canonical真实层。

- `SF-2025-ARXIV-2510-09561` — Daily2025-10-14补Oct13；writer exact-v1§3–4/AppA–D必要，Planck R51关键核，2+2+2=6，condition/layer/time→动态低秩因子producer gap深入。保251M-v-900M非全费、depth-only/Marigoldproxy、AppD nonconstant反例/D1shape不闭及全部编码训练采样费；不采普遍expressivity/无损或video。未核代码/复现，整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-12078` — Herschel，Daily2025-10-16补Oct15；整体消费Cicero R19 exact-v1 II-B/C/III-B/V-B/C/VI-A表I首次必要，2+2+2=6，A输入列/B输出行mask与零填因子聚合差额深入。保非rank剪枝/乘积交叉项、PHS条件、指数求解/任务反退及全费，不采non-IID普遍保证/隐私或精确recipe。未第二Methods/代码/复现；整体PRE/SAVE/完整自读/solePOST只本日canonical实际层。

- `SF-2025-ARXIV-2510-12741` — Herschel，Daily2025-10-16补Oct15；整体消费Cicero R49 exact-v1 §2–4/B首次必要，2+1+2=5，global/personal双增量的上传权限与因子/feature软罚分责差额深入。保staticclient/患者人口、未闭归约/零范数、逐端反退及全费，不采BA硬正交/信息隐私独立或任意新client。未第二Methods/代码/复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2026-ARXIV-2606-18024` — Daily2026-06-18补Jun17；exact18024v1，消费sole§116必要3–6/B/L/M。只fixed-J/MSE/ridge+converged解下crosskernel资格与输出probe谱约束，rB需标签、topk需谱/对齐，冻结linearhead可精确非所有LoRA。固定f=Wx时CE不破I⊗G，受影响解释明确不采；MNIST77.9低LwF80.3/200probe88.3低92.4/CIFAR弱比及全费保留，不扩LLM定理或CE完整recipe。hardware/precision/全墙时/SLO未披，原5不变，未核code/复现，sole§118完整PRE通过，实际SAVE/selfread，待sole实际POST。

- `SF-2025-ARXIV-2510-20479` — Copernicus，Daily2025-10-25补Oct24BJT；exact-v1 PDF pp2–9/12/14–15必要域R34，原2+2+2=6，persistentDN与parametermerge坐标资格具体gap深入。只少量代表逐层hidden/kernel层级权重；保20代表、samearchitecture/tokenizer/coord、Llama2/Qwen2-7B LoRA/8V100/五task单顺序与局部反退/全部准备储存费，不授datafree等无旧信息、语义/参数已对齐或零遗忘。未核artifact/复现；完整PRE/真实SAVE/全新增本注与完整邻接自读/sole磁盘POST仅本日canonical真实后到层，不预签。

- `SF-2025-ARXIV-2510-21223`：Daily2025-10-28补Oct27；R18必要/R25实际gap，2+2+2=6。仅gradient-match anchor→output-match merge，保共享base/线性rank/FFN-only/更多anchor反退与全费；未核实现/复现，完整PRE/SAVE/自读/solePOST据本日实际层。

- `SF-2025-ARXIV-2510-21345`：Daily2025-10-28补Oct27；R19必要/R25实际gap，2+1+2=5。仅base逐row alpha/BA与batch cadence分责，保Gaussian/ridge理论边界/非heldout与全费；未核实现/复现，完整PRE/SAVE/自读/solePOST据本日实际层。

- `SF-2026-MINDLAB-CED-LORA-20261029` — W44，官方Oct29正文Setup/T1–2/placement与直接反侧必要层，2+2+3=7。仅采用writer-qualified共享compressed KV；不采用全cache共享、普遍decoder优越、6PR已合并/实现实测或client生产宣传。作者实际写入与自读、唯一非writer实际POST以后到REVIEW为准。

- `SF-2025-ARXIV-2511-01355` — Daily2025-11-05补Nov04BJT；[Content-Style LoRA Fusion exact-v1](https://arxiv.org/html/2511.01355v1)§3.1–3.5/Eq1–15、§4.1–4.3/Eq16–21/T1与结构/推理/损失消融、§5必要，2+1+2=5，主动跨源factor耦合与原块/端点函数差额深入。保rank≤2r、坐标/动态消费身份、stopgrad梯度与有限训练a范围、经验front/代理及结构IGD反退/全费；不采无损端点/全语义或普遍Pareto保证，未核图像素/代码/实际采样复现。PRE/SAVE/fullselfread/sole实际POST仅本日canonical真实记录，本注不预签。

- SF-2025-ARXIV-2511-03251 — Faraday，Daily2025-11-07补Nov06；exact-v1 Methodology Eq6–17/complexity、Experiments/T1–3全部必要、AppA全证与B/T4–6设置，2+1+2=5，TRAIN-LORA具体gap加深。仅per-expert输入prompt与冻结适配、训练loss选择/推理entropy聚合分责；保广播维度/score正号不私补、prompt几何非行为/负载保证、严格包含未证、零分母/SVD语义与单项反退及全费。未核图像素/代码/复现，不采领域事实、universal迁移/防collapse或净速；sole完整PRE/root精确位/实际SAVE/fullselfread/同sole实际POST仅后到canonical事实，不预签。

- `SF-2026-ARXIV-2611-00236` — `nov04_source_slice`，Daily2026-11-04补Nov03BJT；[ProLand exact-v1](https://arxiv.org/html/2611.00236v1)首次必要实际读§2–3全部、§4假设/Gram及定理陈述、§5.1/5.4匹配设置与直接反侧、L.1–2/L.4数值与费用相关域（本日`slice44-2611.00236-v1.raw`），2+1+2=5，product-space协调与Landing恢复窄gap深入。仅采用动量/谱方向投影、`BᵀD_B=0`和可行性恢复分责；保二阶残差、恢复改变weight、初始化邻域/步长/因子uniform conditioning前提，几何更小不等任务更优，BF16/regularized polar不继承exact低rank恒等。未全核C/D/E收敛证明、artifact或代码复现，不授全rate、last-iterate、有限精度identity、免费净速或无条件收敛；投影/小矩阵分解、完整训练与逐任务回归均计费。root完整三句PRE通过后实际SAVE/完整新增与直接两肩及本注自读；实际POST待root，不预授I或DAY。

- `SF-2025-ARXIV-2511-04008` — Turing，Daily2025-11-08补Nov07；exact-v1 §3全/4.1–4.4/T1同基座相关行与T2–5/§5必要，2+1+2=5，仅显式patch邻接聚合→adapter路由输入支持差额深入。保coordinate非对象truth/原token已有context、全部soft专家非top-k、图/容量依赖反侧与全图/专家/物化/搜索/回归费用，不采统一radius/更多层必优、PHM完整执行recipe或通用域不变/净速。未核全baseline/像素/代码、路由trace或复现；完整PRE/root精确位/实际SAVE/fullselfread/same solePOST只本日后到真实层。

- `SF-2026-ARXIV-2611-04931` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04931v1#S4)，2+1+2=5；helper S82必要/S83实际gap完整PRE。仅训练后双端loss代理逐元素Fisher merge、历史曲率/驻点与rank资产资格，保有限ViT序列/遗忘非零、SAM反侧、统计/额外前后向/训练全费，不授全局最优或LLM通用保证。作者亲读完整双肩后接受窄SAVE/fullselfread，sole实际POST按本日后到，不预I/DAY；未核代码或复现。

- `SF-2026-ARXIV-2611-04108` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04108v1#S3)，2+1+2=5；helper S94必要/S95实际gap完整PRE，仅共同右basis幅值dispersion分common/tail与残余独立β，保非经典精确HO-GSVD、同幅非同功能/正交拆分非merge无损、βvalidation/部分反退/同base及全费，currentv2仅notice。作者实际完整双肩接受窄SAVE/fullselfread，sole实际POST只据后到本日记录，不预I/DAY；未核代码/复现。

- `SF-2026-ARXIV-2611-04462` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/pdf/2611.04462v1)，2+1+2=5；R70 exactv1 PDF pp1–10/p24必要/完整PRE；仅放开Kronecker共享块的稀疏两factor与shuffle/fullrank仍结构受限，保generic/gauge/zeroinit条件、非任意dense/Adam或全rank表达保证/部分反退及全费；作者实际完整双肩接受窄SAVE/fullselfread，sole实际POST只据本日后到，不预I/DAY；未核代码/复现。

- `SF-2026-ARXIV-2611-04239` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04239v1)，2+1+2=5；R72 exactv1机制/投影/主实验必要及完整PRE；仅实际位移局部unsignedloss/rank再分配，保Fisher平方非Hessian/无交叉项、轨迹EMA/固定点窗口差、active非真实存储/bytes、borrowedbaseline/未披HW精度与全费；作者实际完整双肩接受窄SAVE/fullselfread，sole实际POST只据本日后到，不预I/DAY；未核代码/复现。

- `SF-2025-ARXIV-2511-06237` — Daily2025-11-12补Nov11；MoSEs exact-v1 §3–6/Eq4–8/Alg1/T1–5/A1–2/T6–7/Alg2由same sole R131首次必要、writer消费，2+1+2=5。仅taskkey/prompt/二值mask与token gate多层消费、共享稀疏权重-v-旧行为gap深入；保TaIL/TIL权限、keyloss/argmin与重置未闭、两expert top2非跳算、mask/历史增长、BWT平均/任务反退与全部费。不采无task监督/零忘/总存储sublinear/稀疏率等于净省，未核代码/图矩阵像素/训练复现。完整PRE/真实SAVE/fullselfread/同sole磁盘POST以后到canonical实际层为准。

- `SF-2025-ARXIV-2511-06953` — Daily2025-11-12补Nov11；GFix exact-v1 II-A–E/Eq1–4、III-A–C/TI与IV由writer首次必要，2+2+2=6，仅固定两侧SVD的r²更新-v-熵码side information/consumer身份gap深入，唯一TRAIN-LORA，Ch23仅codec/感知交接。保MMD非分布等价、PSNR退、Table.093/.171MB与文字<.01MB冲突、short96/32frame不同人口/全费，不采无损/任意codec噪声对齐/净速。未核图像素/源码/实际码流/模型复现；必要独核/完整PRE/授权SAVE/selfread/同solePOST按canonical实际后到层，不预签。

- `SF-2025-ARXIV-2511-06739` — Daily2025-11-12补Nov11；Rank1LoRA exact-v1 §2–4/T1/A文字/B全prompt/C T2必要由writer准备，2+1+2=5，仅受约束adapter差额作448标量/跨层SAE测量gap深入。保每投影rank1非全网rank1、因子尺度/增益恢复分母、训练集top64/gpt5mini自解释与前60MLP非随机、62%mono非真值、KL干预/全MLP反退及>50x steering inconclusive/全费；不采唯一机制/全部能力保全。未核图像素/dashboard/weights/code/实训，PRE/授权SAVE/fullselfread/solePOST仅后到canonical实际层。

- `SF-2025-ARXIV-2511-06859` — Daily2025-11-12补Nov11；TuckA exact-v1 §2–5/A1–4/B1–2/B4–7/C1–2必要writer首次准备，2+2+2=6，仅共享Tucker低维执行与batch/group跨层route身份gap深入。保Alg2真实down/core/up等价不必dense、共享span/centroids费、batch/sequence均值与microbatch非effective32；主附归一/epoch不齐、简化t1去score-normalization-v-实际g=1、cube非sphere/CLT与未闭概率桥不采。DAI非平衡保证，ALB整t组偏置净零不误判；GLUE/vision分项反退/LoRA峰存更低与BF16非W4/全部训练搜索费保。未核A5全lemma/图像素/源码或训练复现；独立必要/完整PRE/授权SAVE/fullselfread/sole实际POST只以后到canonical真实层，不预签。

- `SF-2025-ARXIV-2511-06225` — Daily2025-11-12补Nov11；MoRA exact-v1 §3–5/T1–7/A3/B–E/G必要same sole R412首次，writer消费，2+1+2=5，仅不同宽encoder经rank-Gram互馈/专属参数与缺模态consumer gap深入。保式3/4明确形状条件，式2双delta0/双alpha原norm产生2W0非W0，不能以frozen抹基座或补identity；Gram非真实跨模态covariance，bothmissing指各样本分别单缺/占位。CLIP-v-unpaired混预训、漂移与角度不等保真、w/oShared消融表缺/3run非pairedCI、relativepercent非pp与全费用保；可合并非生命周期免费。不采完整recipe/任意缺模态/语义域不变或净速；未核像素/code/实训，全文PRE/原稿SAVE/fullselfread/sole实际POST只本日后到层。

- `SF-2026-ARXIV-2606-28117` — Daily2026-06-30补Jun29；exact-v1 §2–4/A1–4，2+1+2=5；same sole R48首次必要/作者采用，仅先学adapter后冻结单scalar保/丢差额深入。保ViTB16/r10/20epoch+1epoch、3order非seedCI、λ选择、CIFAR/IN-A遗忘反退及非strictnested/无噪声更好，HWprecision/总搜索费用ND。未核代码复现，不授语义novelty/逐query路由。 PRE/actualPOST依本日REVIEW。

- `SF-2026-ARXIV-2606-27880` — Daily2026-06-30补Jun29；exact-v1完整§3–4，2+2+2=6，same sole R64首次/作者消费，仅task frozen full-rank Qi在shared A/B中forward坐标差额深入。保r4/64/128有限ablation不证训练后Haar独立/普遍界、4A6000/r128主设、非全任务最优/FNG在distilledFLUX省略，precision/seedCI/全费ND。不全supp proof/代码，不在Ch30复制guidance机制；PRE/actualPOST依本日REVIEW。
- `SF-2026-ARXIV-2607-02182` — Daily2026-07-04补Jul03；2+1+2=5，消费root首次必要，仅rank参与的Bernoulli分布/relaxed训练与多mask预测消费差额深入。保choice人口/容量反侧、非永久prune/真实epistemic与M10在线全费；未核prior未闭细节/全proof/代码或复现，不授开放生成truth/自动稀疏净速。root完整PRE/精确位已授；本次真实SAVE/selfread，actualPOST仅据本日canonical后到事实，不预签。

- `SF-2026-ARXIV-2607-01125` — Daily2026-07-03补Jul02；2+1+2=5，exact-v1§3/4statement/5/7/B任务，same sole R73标准必要。仅one-shot activation basis+coefficient-space ZO差额深入，保restricted-gradient偏差、q+1全前向/FO反侧、旧paper baselines与4500query局部runtime。未核全A/源码/复现，不授fullgradient收敛/净省；PRE/SAVE/POST依后到事实。

- `SF-2026-ARXIV-2607-01232` — Jul03补Jul02，2+1+2=5；exact-v1 §2.2–5/7/A1–2/A7，soleR85源核有效。仅同base独立layer-update试验-v-frozen probe选层；保fraction分母/选点ID/全扫描范围、单个3×LR/重复口径冲突/全费，未核代码/复现。PRE/SAVE/POST依后到事实。

- `SF-2026-ARXIV-2607-02512` — Daily2026-07-04补Jul03，2+2+2=6；A138/root R83必要/日期有效层复用，作者仅function spec→shared-basis adapter物化/缓存与per-x pseudo仍存在的生命周期差额深入。保合成spec split/teacher非独立truth、prefix与rank预算/反侧、量化disk非runtime与全部compiler/data/切换/回归费用；图像条件不继承摊销，未核SDK/code/复现，不授程序语义/普适内存速度。root R92完整PRE/actualowner授权通过；作者真实保存/自读，actualPOST待唯一root。

- `SF-2026-ARXIV-2607-05711` — Daily2026-07-09补Jul08；2+3+2=7，exact-v1 S3–5/Eq1–3/T1–5/必要A1/A3深入，仅frozen数值支-vtrainable任务支与transpose scale/局部fusion差额。保高精度残留、kernel资格、无CI/局部质量反退和DiT-vwhole/倍率不同分母及全部费，不采全四位/等价质量/生产净速；未核artifact/复现。PRE/root窄位/SAVE/actualPOST以后到真实层为准。

- `SF-2025-ARXIV-2511-13351` — Daily2025-11-19补Nov18BJT；[Dual-LoRA exact-v1](https://arxiv.org/html/2511.13351v1)S3/式1–7/S4设置与T1–4/S5、原Fig2实际像素，2+1+2=5，双写入/伪监督消费者gap深入。保A乘法维度与目标符号/历史Σ、图像来源/精确训练合并未披、proxy正交/共识非truth、noDual单项反退和生成/累计状态全费；不采食品营养/临床或终生无忘。未核全部定性像素/代码或训练，完整PRE/SAVE/实际POST按本日canonical后到事实，不预签。

- `SF-2025-ARXIV-2511-13373` — Daily2025-11-19补Nov18BJT；[Hierarchical-Merge exact-v1](https://arxiv.org/html/2511.13373v1)S3/E1–3/Alg1–2/TIV、S4/S5.1/S6，2+1+2=5，共同head坐标/同权平均反侧gap深入。采层delta-cos插值与attention一对一指派proposal，保共同QK/VO/GQA非原已验、零norm/精确checkpoint未绑、α.5两式同权而表口径异、单任务反退及全费；不采医疗/隐私/同basin因果、已证无干扰或edge净速。未核全图像素/源码或merge复现，完整PRE/SAVE/实际POST按本日canonical后到事实，不预签。

- `SF-2026-ARXIV-2607-06918` — Daily2026-07-10补Jul09；exact-v1 §3–6/式1–8/T A–F必要，2+1+2=5；root R14必要/R18 actualowner与完整PRE通过。只采conv flatten-rank与额外diag spatialbasis及zeroinit分责，保仍flatBA/两支重叠、非永久正交/全khkw/placement预算与关键反退、全部SVD训练合并费，不授唯一解耦/旧能力或净速，未核代码/复现。按窄授实际SAVE/fullselfread，actualPOST以后到事实为准。
- `SF-2025-ARXIV-2511-20072` — Daily2025-11-27补Nov26，首次必要sole R49 exact-v1§2–4/B/C/D/F由writer消费，2+2+2=6，仅共享bank→目标冻结合并底座→个人残差gap深入。保两encoder/anchor人口、因子-vdelta与负系数/零分母未闭、每user资产费/低history非coldstart、F1/K/rank反退与全费；不采整体O(V)/免训练或授权真值，未核实现/复现；完整PRE/实际POST按本日后到。

- `SF-2025-ARXIV-2511-21437` — Daily2025-11-28补Nov27，2+1+2=5/反证受影响深入；R25 exact-v1 §3.2–3.3/4/5/C与旧有效必要复用，只异质checkpoint/密度-v-method资格gap。保两family四base、每base12fine-tunes/15随机subset、TIES10%及近满回升、SB beta.2、未prealign与硬件/精度/CI ND及全费；未核实现/复现，不授TA通用最优。

- `SF-2025-ARXIV-2511-21490` — Daily2025-11-28补Nov27，2+1+2=5；R87 exact-v1 §3–4/T1–7必要，仅task内外平均/分类行与epoch投影/BN状态gap深入。保20/class默认replay、ImageNet单classorder、forgetting/new取舍、额外BN pass及全费；未核源码/复现，不授全路径界/无旧数据。

- `SF-2025-ARXIV-2512-00902` — Daily2025-12-03补Dec02；exact-v1§2.3/3–4/A/B，2+1+2=5/sole R18；仅rankonepool/跨矩阵activequota-vresident与prepare gap深入。保softmax后mask不renorm、cos启发式/零向量/Alg未初始化、20clients/10%/10local/20round/H800/CodeCarbon估算与前训全费；不采全生命周期倍率/唯一知识，未核实现复现，PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-03402` — Daily2025-12-05补Dec04；exact-v1 §3.3/§4/T1–2/STE与初始化消融必要，2+1+2=5；仅双低秩乘积的幅值/符号合成差额深入，保STE/zero区、半rank参数不等全费、GLUE起点/分项反退及打印Eq12未闭，不采全梯度recipe或普遍胜FFT。未核实现/复现；完整PRE/真实SAVE/fullselfread/same sole实际POST仅本日canonical后到事实。

- `SF-2026-ARXIV-2607-12111` — Daily2026-07-16补Jul15；exact-v1 IV–V，2+1+2=5/root R23必要、R30具体owner/PRE通过。仅共享QK-v私有VO的联邦更新责任采用域深入；保软正交非语义/隐私保证、gradW非确定BA recipe、量化命名口径冲突、十client/三seed与全费。未核代码/复现，actualPOST以后到本日独核为准。

- SF-2025-ARXIV-2511-23070 — Daily2025-12-02补Dec1；2+1+2=5，R136/§93 exactv1必要标准，§133仅当次样本跨depth private/shared buffer读口gap深入。保初始化可见性/placeholder非原缺端、signedinnerproduct非解耦、原shape未闭/随机缺失人口与全部费；不采精确recipe、真实恢复或跨episode事实重放，未核像素代码复现。PRE/SAVE/POST据实际。

- `SF-2026-ARXIV-2607-10909` — Daily2026-07-15补Jul14；2+1+2=5，exact-v1 §3–7必要与frozen多层cache/side-depth carry-v-base权重适配差额深入。保learned residual非全identity、有限Sinkhorn/几何非保真、五seed局部rec-v在线future、参数少而epoch/FLOPs增加及全部预编码费；不授无忘/免费或时序记忆，未核代码/复现。PRE/窄位SAVE/fullselfread/sole实际POST仅以后到canonical层。

- `SF-2025-ARXIV-2512-06883` — Daily2025-12-10补Dec09；原2+2+2=6，writer§89/soleR168 exact-v1 §2.1–2.3/式1–7/§3.1–3.3/T1–2/§4标准充分复用。仅固定modality软组合低秩expert/特征consumer gap深入；静态按模态合成是显式系统代数推断非作者实现实测。保CMSA row-vcolumn KL/τ/detach未闭不采、局部梯度非全解耦、IDBase/ablation-tail倒置、实际反退/全费。不采完整loss/纯模块因果/所有推荐净益，未核全repo/额外数据/图像素或复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-08826` — Daily2025-12-11补Dec10，2+2+2=6，exact-v1 §3/4/6必要与soleR27/R51有效复用；仅固定配对生成差→功能索引/文字差query差额深入。保SDXL条件依赖、7GPUh EACH/5秒query/0.09秒ranking及HPS反侧，不采§5法律/训练来源结论；未核实现/复现。PRE/SAVE/POST据实际。

- `SF-2025-ARXIV-2512-11366` — Daily2025-12-16补Dec15；sole R30 exact-v1§3/Eq1–3/§4/T2–3/latency/§6标准必要实际核复用，2+2+2=6，仅同LMhead词表KL/base-adapter query级层融合consumer gap深入。保零分母未闭、偏离非信息增益、expert训练与前置多forward/驻留、code粒度及监督反侧和全部费用；不采training-free=全程免训/净加速/无遗忘，未核实现或复现。PRE/SAVE/actualPOST依本日实际后到记录。

- `SF-2025-ARXIV-2512-06811` — Daily2025-12-10补Dec09，2+2+2=6，sole R119 exact-v1 Method AE/RMAdapter式4–18、三split/T1–7/ablation与Conclusion标准必要层复用，仅shared down/双up-v局部/独立CLIP末锚差额深入。保式14左侧/bias/targetdetach未齐不补recipe、HM/五target/草图反侧与独立支路接近/三层退，320K/+3%memory/+5%time不授全部预算/净速；未核related/外置supp/代码或复现，PRE/SAVE/POST依实际。

- `SF-2026-ARXIV-2607-21978` — Daily2026-07-28补Jul27；2+2+2=6/R2准入标准必要，exact-v1§3 Eq1/2、§4 T1/3、§5.1 T4、Limitations/AppA1–4。仅root确认的base-router logits＋hidden补充、逐层projection→跨层globalpool接口差额有限深入；保input-dependent不可静态merge、projection随层/池增长、近似参数非全费匹配、单训seed/retention反退和全费。不采医疗应用/CKA因果专化/通用净速；未核代码或复现。完整PRE/真实SAVE与POST依本日REVIEW后到实际记录，不预签。

- `SF-2025-ARXIV-2507-23588` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §2–5/T1、soleR12必要/R23 PRE，2+1+2=5，仅结构迁移/MCQA掩盖generation反证gap深入。保Llama3.2-1B/Tulu2/参数匹配、MK2与MV分责、RAG反侧/原因未隔离与全费；不采普遍denoising/净速度，未核全部定性像素/附件/实现复现。PRE/SAVE/自读/POST依实际。

- `SF-2026-ARXIV-2611-17340` — Daily2026-11-17；exact-v1 §3–6/8，2+1+2=5，标准充分/仅输出空间方向proxy与query锁定module接口差额局部深入；保cross-task/IID、macro权重与任务反退、四adapter八shot不等48库同协议、短输出probe/全库驻留及prototype隐私边界。未核全附录/代码或复现；sole实际Source/PRE已通过，SAVE/selfread/actualPOST以本日后到真实记录为准。

- `SF-2026-ARXIV-2611-17728` — Daily2026-11-17窗Nov16，exactv1III–VIII/XIA,C必要，2+2+2=6/same soleR70；仅无peerdata共同proxy覆盖/盲方向与frozenquadratic-vactualdrift执行接口差额深入。不采全定理/accuracy单调，保target样本访问、EJ reference定义、非线性/曲率/γ1及specialist反侧和全费；未核代码复现/生产SLO，PRE/SAVE/fullselfread/actualPOST仅后到实际层。
- `SF-2026-ARXIV-2611-17784` — Daily2026-11-17窗Nov16，exactv1§3–6/B1–2/C6.1/D必要，2+2+2=6；仅groupedoutputatoms/有效rank与train-compact-deploy资源三身份差额深入。保初gradientalignment非后续最优、calibration/Gram全费、sharing控制与2H20局部口径，不授端侧实测/全质量等价；未核图像素/代码/复现。PRE/SAVE/fullselfread/same soleactualPOST仅后到实际层。
