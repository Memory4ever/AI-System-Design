# 第7章 Scaling Law 为什么成立

**Knowledge Tree:** Part I 世界观：AI 为什么会发展成今天这样
**Stable Knowledge Node ID:** `WORLDVIEW-SCALING-LAW`
**Legacy Chapter:** Ch7
**Status:** 本版定稿

**Roadmap Intent:** 理解参数、数据、算力之间的经验规律，以及为什么规模会带来能力跃迁。

## 本章要回答的问题

为什么扩大模型、数据和训练算力时，language modeling loss 往往呈现相对平滑、可拟合的下降规律？这种规律能指导什么决策，又为什么不能保证某项能力必然出现？

本章的中心命题是：**Scaling Law 是在特定模型族、数据分布、训练方法和观测范围内得到的经验性 power-law regularity。它能描述资源增加时 loss 的统计趋势，并帮助分配有限 compute，但不是能力增长的自然定律，更不是无限扩大的保证书。**

如果你正为下一轮预训练分预算，可以先读[参数、数据和 Compute 不能独立解释](#参数数据和-compute-不能独立解释)中的固定算力推导，再到[工程容量规划](#从论文曲线到工程容量规划)检查预算能否兑现为可部署的模型。中间的联合拟合、模式谱和局部对照用来判断何时需要改写简式：换语料先分清曝光量与有效数据，换架构先重算每 token 成本，换目标任务则另做能力实测。

## 为什么先做实验，而不是先问“大模型多大才够”

第6章说明了Transformer为什么便于组织大规模训练，但“能扩展”还没有回答“预算应花在哪里”。本章把问题从可行性推进到资源分配：先固定可比较的实验，再研究增加哪种资源更值得。

训练大模型之前，团队必须决定参数量、训练 token 数、训练步数和硬件预算。朴素方案是把预算尽量用于更大参数量，因为更大模型具有更高表示容量。但如果数据太少，模型会在有限 token 上重复训练；如果模型太小，大量数据又可能无法被充分利用。

另一种方案是固定参数量，只增加数据。它能改善覆盖和统计估计，但当模型容量、优化或架构成为瓶颈时，额外 token 的边际收益会降低。

最昂贵的做法，是对每个预算直接训练多个完整大模型再比较。Scaling 研究尝试从一组较小实验中拟合规律，回答：在当前技术条件下，增加参数、数据或 compute 的边际收益如何变化？给定预算，资源应怎样分配？

因此 Scaling Law 首先是一种实验建模和工程决策工具，不是关于智能本质的哲学结论。

## Power law 的直觉

设：

- `N` 是非 embedding 参数量或研究中定义的模型规模；
- `D` 是累计处理的训练 token 数，重复曝光也消耗预算，不等于 unique token 数；引用特定论文时另核其数据规模口径；
- `C` 是训练浮点运算总量，单位为 FLOP，不是每秒运算率、GPU-hours 或墙钟时间；
- `L` 是固定 tokenizer 与验证分布上的平均 cross-entropy，采用自然对数时单位为 nats/token；
- `L_inf` 是给定数据分布与任务下不可约损失的近似项。

一种简化的单变量经验关系是：

```text
L(N) = L_inf + A * N^(-alpha)
```

其中 `A > 0`，`alpha > 0` 是拟合常数。数据 scaling 可以类似写成：

```text
L(D) = L_inf + B * D^(-beta)
```

其中 `B > 0`，`beta > 0`。这意味着规模增加通常继续改善 loss，但边际收益递减：把资源扩大相同比例，获得的是相对稳定而非固定绝对值的改善。

这里的单轴曲线还要求其他资源没有成为主要瓶颈；不能拿固定少量数据下不断增大的模型，直接检验一条假定数据充足的容量曲线。`A`、`B`随参数和token的计数单位调整，指数无量纲；比较曲线时必须保留这些口径。

去掉不可约项并取对数，可得到近似线性关系：

```text
log(L - L_inf) = log(A) - alpha * log(N)
```

所以研究者常在 log-log 图上观察近似直线。直线不是理论必然，它只是 power law 在这种坐标中的表现。斜率来自实验拟合，换模型族、数据、tokenizer、目标或训练 recipe 后可能改变。

例如参数量翻倍时，这个简式中的可约损失只乘以`2^(-alpha)`，不是总loss减少固定点数。`L_inf`附近剩余空间越来越小，继续扩大同样倍数的资源，换来的绝对改善也会变小。这正是预算规划需要看边际收益，而不能只问“还能不能更低”的原因。

## 参数、数据和 Compute 不能独立解释

真实训练同时受到参数与数据限制。一个用于建立直觉的联合形式是：

```text
L(N, D) = L_inf + A / N^alpha + B / D^beta
```

它表达两类可约误差：模型容量不足和数据不足。实际论文可能使用不同参数化、修正项和拟合方法，不能把这个简式当作通用精确方程。

对 dense Transformer 训练，compute 常可粗略表示为：

```text
C ~= k * N * D
```

`k` 汇总该运算计数口径下前向、反向等计算的系数。这个近似用于思考资源分配，不包含所有 attention、embedding、稀疏激活等计算项；通信、硬件利用率和故障还要另行映射到完工时间，不能混入同一个 FLOP 预算。

给定 `C`，增大 `N` 会迫使 `D` 下降，反之亦然。compute-optimal scaling 的问题就是：怎样选择 `N` 与 `D`，让预算约束下的预测 loss 最低。

这与“训练尽可能大的模型”不同。最大的可加载模型可能只看过很少数据；更小但训练 token 更多的模型，可能在同等 compute 下获得更低 loss，也可能在推理阶段更便宜。

这份取舍可以直接从简式看出来。把预算约束改写为`D=C/(kN)`，剩余损失就成为：

```text
R(N) = A * N^(-alpha) + B * (kN/C)^beta
```

固定`C`后，第一项随`N`增大而下降，第二项却随`N`增大而上升，因为模型能看到的token变少。对内部最优点求导，得到：

```text
alpha * A * N^(-alpha) = beta * B * (kN/C)^beta
N_opt ∝ C^[beta / (alpha + beta)]
D_opt ∝ C^[alpha / (alpha + beta)]
```

两项的边际作用在这里平衡；这不要求两项误差数值相等。只有再假设`alpha=beta`，这个模型才给出参数和token都按算力平方根扩展。推导解释的是为什么最优配比依赖拟合指数和成本模型，不是替任何具体论文宣布永久有效的配置比例；实际训练还要检查可达范围、离散模型形状和留出实验。

例如，在这个对称指数的简化模型里，若已有的最优配置为 `(N₀, D₀)`，预算增至四倍且 `k` 不变，先验证的候选是 `(2N₀, 2D₀)`，而不是照旧给 `(4N₀, D₀)`。这两组配置消耗相同的近似 FLOPs，却以不同方式削减两项可约损失。数据不够、成本系数改变，或相邻的留出预算不支持预测时，应重新扫配比，而不是固定倍数往上乘。

## Kaplan 与 Chinchilla 的结论为什么不同

Kaplan 等人在 2020 年对语言模型进行了系统 scaling 实验，观察到模型规模、数据规模和 compute 与 cross-entropy loss 之间存在 power-law 关系，并据其拟合提出 compute-efficient training allocation。该研究的重要贡献，是把“规模通常有效”转成可以用小规模实验外推的定量问题。

Hoffmann 等人的 Chinchilla 工作在 2022 年重新研究 compute-optimal allocation，使用不同实验设计与更广的数据配置，得出更重视训练 token 的结论：在其研究范围内，许多大模型训练得不够充分；给定 compute，参数量与训练 token 应更均衡地扩大。

差异具体落在怎样测量“这个预算下能达到的loss”。Kaplan的早停观察说明，大模型未必需要训练到收敛才划算；但长训练计划的中间checkpoint，并不等价于专为较短预算安排学习率衰减的训练终点。Chinchilla把训练token数与学习率周期配对，分别用训练曲线的最低包络、固定FLOP预算下不同模型的终点，以及联合`L(N,D)`拟合交叉估计前沿。短预算终点若因schedule不匹配而偏高，容量与数据的相对收益也会被误估；实验覆盖扩大又可能暴露前沿曲率。这是修正配比判断的机制，不是仅把一个经验比例换成另一个。[Chinchilla原论文§2–3](https://arxiv.org/html/2203.15556v1#S2)

要解释两条估计曲线为何不同，还可以逐项替换实验的成本核算与优化配置。[一项受限复现](https://arxiv.org/html/2406.19146v1#S3)把参数量统计和实际 FLOPs 分开，即使输入与输出共用权重，计算词表 logits 的输出投影也要计费。固定且很长的 warmup 会让小规模的部分短预算最优点仍落在升温期。作者缩短 warmup 后，再随模型规模调 batch size、学习率和 AdamW 的 β₂。在所测 OpenWebText2 与 RefinedWeb 网格中，改完这些条件后，固定学习率的配置也能接近 Chinchilla 的参数—数据分配趋势，单独改变衰减仍可改善某些预算的 loss。比较外推结论时应保存词表成本、升温占比和超参搜索费用，并检查不同配方的前沿；这组条件不提供跨模型的固定指数或通用训练日程。<!-- source-family:SF-2024-ARXIV-2406-19146 -->

两者并不是一个正确、另一个毫无价值。差异说明 scaling exponent 和最优配置依赖实验覆盖、训练方法、数据与拟合假设。Chinchilla 修正了当时重要的工程判断，但它同样不是对所有架构、数据质量和后训练过程的永久常数。

对平台工程师，更重要的不是背诵某个固定 token-per-parameter 比例，而是理解方法：

```text
define target metric and budget
-> run controlled experiments
-> fit within observed regime
-> validate extrapolation
-> choose allocation
-> re-fit when recipe or constraints change
```

这里还要区分“观察到一条近似抛物线”与“估计到了真实 compute-optimal frontier”。沿每个 compute budget 只取
少量点、再分别拟合局部二次曲线，计算简单，也适合近似对称且采样覆盖充分的局部诊断；当 loss surface 非对称、
最优点靠近采样边界或 grid 偏心时，这个两阶段过程会把实验设计偏差写进 exponent。更稳健的分支是直接对联合
surface 拟合，并用 variable projection 等方法同时估计共享参数与每条 curve 的 nuisance terms：

```text
controlled IsoFLOP grid
├─ local interpolation: per-budget parabola minima
└─ coupled estimation: joint surface fit
both → recovery test on synthetic truth
     → held-out frontier validation
```

联合拟合减少结构性偏差，却提高初始化、数值条件和实验设计要求；若观测区域太窄，它也只会更精确地拟合一段
缺少外推信息的数据。因而 scaling study 不只要报告最终 exponent，还要保存 grid geometry、objective、optimizer、
数据 recipe、拟合器与 uncertainty。局部抛物线在只做邻域插值时仍有价值；跨数量级容量决策则必须检验参数恢复与
外推稳定性。事件时证据证明的是特定拟合方法在 synthetic 与公开 IsoFLOP 数据上的偏差，不直接证明任何新的
通用 token/parameter 常数。<!-- source-family:SF-2026-ARXIV-2603-22339 -->

解释斜率前，还应先核对同等训练算力下曲线处在什么绝对位置：若小模型端点尚未被合理优化，随后模型只是追上较强配方，也可能画出很陡的改善线，而不是获得更好的规模规律。一个[受限开放参考分支](https://arxiv.org/html/2509.09009v1)先用共同预算轴、匹配的任务/分词与数据口径比较参考点，再讨论随模型和 tokens 改变的趋势；参考线用于发现配方或小端点不足，不自动成为任意数据、架构或更大规模的最优前沿。绝对 loss、斜率、留出任务质量与搜索预算应分别保存，局部更低 loss 不识别语言混合或某个组件的唯一因果。参考制备、配方搜索、所有训练与外推回归都付费，近似 FLOPs 不等完整设备/数据成本。口径或参考支持不匹配时，保留当前配方的局部拟合与独立留出检验，不由较陡 exponent、更多同线点或一份公开 reference 直接配置大规模预算。

<!-- source-family:SF-2025-ARXIV-2509-09009 -->

联合拟合还要求实验能区分被解释的轴。固定 tokens-per-parameter、令 `D=rN`（`r`是token/parameter配比，不是前面的计算系数`k`）沿一条射线扩大模型，适合比较这个配比下的局部趋势；但在 `L=L_inf+A N^(-α)+B D^(-β)` 中，若 `α≈β`，两项在该射线上近乎成比例，数据主要约束组合系数，而非分别识别容量与数据的贡献。[受限理论与小模型对照](https://arxiv.org/html/2605.08541v1)因此把 TPP 跨度、Jacobian 条件与离开训练射线的留出点纳入实验设计；多次拟合或更多同射线点不能自动补回缺失的方向。其全矩阵渐近结论另需主导参数对、噪声与局部线性化假设，实验中的多射线配比也不等于单一 TPP；小模型、专门语料上的弱效和高 TPP 的宽区间不支持通用充分阈值或等算力收益。新增配比训练、拟合重启与外推验证都有成本；覆盖不足时保留组合系数或局部曲线，暂不依据不稳定的分项系数配置大规模预算。<!-- source-family:SF-2026-ARXIV-2605-08541 -->

### 从单轴经验律到联合可检验外推

前面的历史差异不是要求放弃拟合，而是要求实验真正覆盖待分配的方向。沿一条预算线找到低点、估计整个损失面、把它外推到更大预算，是三种不同难度的任务。

只固定参数量、数据量或训练 compute 之一时，用单轴 power law 近似损失趋势是合理的；但训练步数、推理 compute 与关键超参数共同变化后，原曲线不再拥有唯一解释。更稳健的做法，是把这些轴连同拟合区间与外推目标一起交给 scaling experiment owner，联合拟合后再用留出的规模点验证。这样可以减少把某一轴的收益错记到另一轴，却付出更多实验单元、交互项和模型选择风险；若联合模型在留出尺度上失配，应退回局部单轴曲线或重新分区，而不是继续扩大外推。exact-v1 证据只覆盖论文披露的视觉、语言、数学与 RL 实验及其参数域，不能证明统一函数在新架构、数据分布或生产 SLO 下仍成立。<!-- source-family:SF-2026-ARXIV-2605-26248 -->

如果要换的是训练数据分布，重新做完整预算网格最直接，却可能丢掉已有参考曲线能提供的信息。[受限的 loss-to-loss 对照](https://arxiv.org/html/2411.12925v1#S4.SS1)将参数量 `N` 与训练 token 数 `D` 均匹配的两组训练点一对一比较，用参考域的超额 loss 预测目标域的超额 loss：`L₁ ≈ E₁ + K(L₀−E₀)^κ`。这里的 `E` 是拟合/校准项，不是先验已知的域熵。已有大量参考训练时，少量相配的目标域试跑可减少新 sweep；仍需固定模型与预算配对口径、留出较大规模验证。用这种映射延伸参考曲线依赖原先算力最优配比等假设，不能替代目标域重新选配，也不能由预训练 loss 推下游准确率。参考或少量试跑不能预测留出点时，退回目标域独立拟合，不用节省的拟合成本换未经核验的大规模预算。<!-- source-family:SF-2024-ARXIV-2411-12925 -->

若决策关心特定下游任务，就不要让通用验证 loss 直接替该任务作答。[受限的模型阶梯](https://arxiv.org/html/2412.04403v1#S3)先在同训练数据配比与架构族内，用 `(N,D)` 预测固定题目格式中正确选项的每字节条件损失，再用小模型的多个 checkpoint 拟合这项损失与同一任务的选项排序准确率，最后用更大的留出规模分别验两段与串联结果。正确选项变得更可预测，不保证其排序超过错误选项；当第二段曲线很陡，第一段小误差也会放大。原实验仅覆盖指定模板的多选和两个留出目标，且有任务在阶梯上不单调；这些任务或新的生成协议仍需直接评测。小规模试训、跨 checkpoint 评分和留出验证都须计入预算，不能用良好拟合代替实际模型验收。<!-- source-family:SF-2024-ARXIV-2412-04403 -->

### 比较算法进步之前，先固定参考曲线

比较算法进步时，还须声明谁是参考算法、在何种compute和loss上匹配：若新算法用C/f(C)达到参考算法在C的同loss，f就是该参考与预算下的等效倍率，两个loss曲线指数不同时它通常随C变化。[受限CEG框架](https://arxiv.org/html/2511.21622v1#S2)由此把参考选择、scale与实际算法增量分开，不让固定模型上一点的倍率成为全域常数；多项改动须在前项变换后的compute上复合，不能机械相乘同点数字。相同数据/tokenizer、loss支持与可逆单调曲线是前提，平台期或无同loss点时可未定义。应保存原始曲线、参考、不可约项/拟合区间及搜索预算，区分实测前沿、条件解析计算和未来情景；对数收益分解不是算术份额或投资归因。全部sweep/失败训练、拟合与文献归并都计费，小模型FLOPs又不包含全部墙钟/通信，不能据此否定kernel、能耗或可行性进步。参考、支持或大scale留出失配时保局部同预算实验、多轴成本与原经验拟合，不由一组估算占比批准全球技术贡献、未来倍率和不变exponent。<!-- source-family:SF-2025-ARXIV-2511-21622 -->

## 为什么会出现相对平滑的规律

目前没有一个简单理论完整解释所有神经网络 scaling 现象，但可以建立几个不越界的直觉。

第一，真实数据包含不同频率和复杂度的模式。小模型或小数据先捕捉高频、容易压缩的结构；资源增加后，系统可以继续拟合更稀有、更复杂的模式。大量模式的边际贡献叠加后，aggregate loss 可能表现得平滑。

第二，cross-entropy 是大量 token 预测误差的平均。即使单个样本行为离散，平均指标也会平滑掉很多局部波动。

第三，同一架构族和训练 recipe 引入稳定 inductive bias，使一组实验具有可比较性。若架构、数据处理和优化方式频繁改变，统一曲线更难成立。

这些都是解释性直觉，不是从第一性原理推出固定 exponent 的证明。观察到 power law 与知道其普适原因，是不同层次的结论。

### 模式谱与训练事件：解释平滑曲线的条件分支

上述直觉还可以拆成两个可检查的问题：新增样本覆盖了哪些预测结构，以及这些结构在训练的什么时候变得可预测。下面的受控模型分别解释这两个维度，它们不是同一条已经证明的普适理论。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20196:start -->
数据量也不只是公式中的一个标量。对具有可恢复离散状态的受控序列，可以把每个状态相对全局 next-token
baseline 的 KL 偏离乘以该状态出现质量，得到 predictive-contribution spectrum；随着样本增多，有效截断秩
`K(n_s)` 逐步覆盖尾部贡献；这里`n_s`表示样本数，避免与本章参数量`N`混淆。剩余谱质量可与 excess loss 联系起来。这提供了“更多数据究竟解锁了哪些预测结构”
的解释坐标，却不取代参数量、训练 compute 与模型族本身。

这条分支依赖 suffix-automaton state、经验分布和论文给定的尾部对齐假设；真实语料的 latent state 未必可唯一
恢复，谱估计也会受 tokenizer、长尾采样和有限样本影响。因此它只能作为受控诊断：假设或拟合失效时，仍应
回退联合 scaling experiment、held-out loss 与能力 slice，而不能把 spectrum 外推成通用 scaling law。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20196:end -->

谱尾覆盖的速度还取决于训练能否改变表示。在一个基于初始核特征的两层线性模型中，目标在初始核的弱方向上保留较多质量时，投影更新特征可以更快覆盖这些模式，改变长时间训练的 loss 指数。目标已落在初始核的函数空间内时，更新特征可能降低误差常数，该模型的时间幂次保持不变。模型宽度限制所能表示的谱尾仍然存在。[局部对照](https://arxiv.org/html/2409.17858v1#S4)依赖在线平方损失、初始谱的幂律与特征可在初始基下线性重组。受测 CNN 在训练后段仍可能偏离预测，真实任务要按时间、参数和验证人口分别拟合。<!-- source-family:SF-2024-ARXIV-2409-17858 -->

长尾出现频率本身还不足以给出预测误差的尺度：同一个重尾边际，可以来自每次独立抽样，也可以来自先抽一个符号、整条序列一直重复；继续观察得到的新增类型完全不同。进一步，在一种共享知识模型中，同一类型重复出现时携带同一潜在值；若新类型仍带有独立未知信息，首次遇到它就会贡献额外的预测不确定性。[一项受限学习下界分析](https://arxiv.org/html/2512.13491v1#S3)把类型占用的过程条件与共享知识条件分别处理，再限制训练后可传给预测器的描述状态。即使给定一个有限离散状态，知道它最多只能按其信息量降低整块测试序列的条件熵；它不规定怎么计算该状态，也不直接限制GPU算时、实际参数量或可达的最优loss。确定性却计算很慢的学习器也可能在同一训练集下没有条件随机性。本例只支持这些条件支撑的小模型与界，原证明部分阈值和测试尾假设不完整时，不移植精确指数或任何算力最优结论。应用到真实语料时分别验tokenizer、尾部、依赖结构和真实训练账，条件不成立便保局部对照与独立留出拟合，不从Zipf或单一资源轴决定规模。<!-- source-family:SF-2025-ARXIV-2512-13491 -->

若目标是学习两个视图的相互关系，新增自由度还可能来自方向的两两组合，而不是单份表示的谱尾。一个可解析分支把匹配的 Gaussian views 经同一固定 sketch 映到 M 维，再学习 M×M 的 bilinear score；其二次 surrogate 对扰动 B 的曲率为 ΣBΣ，故第 i、j 个谱方向的交互具有曲率 μiμj。训练更久既消去已激活方向的优化 bias，也让更多带噪 interaction 进入更新；有效维数应计这些方向对，最高可到 M²，不能直接沿用单视图回归的一个秩计数。

[这一受限 scaling 分析](https://arxiv.org/html/2606.26617v1)依赖 full-batch GD、稳定步长、特定谱衰减与额外的 sketch 后 target 对齐；有效 horizon R 还须满足约束 R≲n_pair/M 与 R≲M^(2b)，这里用 n_pair 表示成对样本数（原文记 N，不是本章的参数量）、b 是噪声谱衰减指数。Bias–variance 的 cross term 只在 excess-risk 上界中可吸收，不等于消失；synthetic 面板主动控制 covariance，并未验证任意原始数据都会满足该条件。若用 T_step 表示全批次更新次数，其计算 proxy 是 T_step·n_pair·M²（原文记 LNM²，L不是本章的loss），不是 CLIP、InfoNCE 或 Transformer 的通用预算式。数据/谱估计、完整训练和留出回归均付费；真实双塔、mini-batch 或负样本条件失配时，保留原目标的局部联合 sweep，不把更多迭代当免费数据或从 toy exponent 签发部署质量。<!-- source-family:SF-2026-ARXIV-2606-26617 -->

前面的平均直觉还可做成一份可检验的条件分解：对同一验证人口的 contextualized token 追踪 loss，用 sigmoid 近似其主要下降事件，把中心记为学习位置 τ、负导数记为局部 learning pulse。若这些 pulse 移到共同中心后形状近似共享，整体 loss 的下降率才可近似为学习位置分布与平均 pulse 的卷积；因此平滑的总曲线可以来自许多异步局部事件，而不要求每个 token 自身按 power law 改善。[受限 token-level 研究](https://arxiv.org/html/2606.29858v1#S3)在所测训练步数、数据与模型算力轴上支持这份近似，但它是对轨迹的拟合与重建，不证明所有自然数据同一微观因果或固定 exponent。

这份解释也新增测量成本：需要参考训练、多个 checkpoint 的逐 token 读数、拟合与数据重排；按学习位置重新加权样本后的局部 loss 改善，不能直接扣除这些前置费用而宣称端到端训练净加速。共同 pulse 假设、验证人口或新配方失配时，保留原局部 scaling sweep 与独立留出回归，不把某次重建成功当作能力或预算的普遍保证。<!-- source-family:SF-2026-ARXIV-2606-29858 -->

比较scaling recipe还可以看整条训练轨迹，而不只比拟合终点：扣除估计的不可约loss，以各模型训练horizon缩放时间，再除以该次run的实际终点剩余loss，检查不同规模的相对进度是否重合。[受限scaling-collapse研究](https://arxiv.org/html/2507.02119v1#S2)中，不合适的参数化或数据增长指数会打破这种重合；但终点本来就被归一到一，利用同轨迹相关噪声得到更低方差也不等未来loss已可预测。Sum-of-power-laws与给定horizon的解释是条件模型，不把小规模像素/chess实验升级为所有LLM的普适scaling或全超参最优证明。应保L0拟合、scale ladder、LR时钟、真实终点与种子，计多规模参考训练和全部诊断/回归费；拟合、recipe或任务支持不稳时，保原局部sweep、独立留出与真实成本曲线，不从漂亮collapse批准能力、预算或大规模外推。<!-- source-family:SF-2025-ARXIV-2507-02119 -->

## Loss 曲线不能直接推出具体能力

Language modeling loss 是对 token 分布预测的平均度量。它对整体建模质量敏感，却不直接等价于代码执行、数学推理、工具使用、安全拒答或某项 benchmark accuracy。

一个能力指标可能带阈值。例如任务按“最终答案完全正确”计分，底层概率即使平滑改善，只有越过决策边界时 accuracy 才变化。prompt、sampling 和评分函数也可能把连续变化映射成离散结果。

因此，不能从平滑 loss 曲线直接推导“某参数规模必然涌现某能力”，也不能因为某 benchmark 出现跳变就断言底层机制发生相变。第 8 章会专门讨论 emergence 的度量争议。

更稳健的做法是分层报告：

```text
training/validation loss trend
task-specific capability metrics
robustness and reliability metrics
production quality, latency, and cost
```

这些指标可以相关，但不能互相替代。

即使暂时只研究loss到某一任务分数的关系，也要先固定“loss在哪份分布上测量”。同一批checkpoint换用另一份验证语料，其perplexity坐标和不同预训练语料所形成曲线的相对位置都可能变化；这不是模型在固定任务上的真实表现被重新训练或自动改善。[受限的下游scaling复核](https://arxiv.org/html/2507.00885v1)还显示，共用验证集并不足以消除架构、任务格式、示例数、答案选项和观测范围造成的差异。因此横坐标语料及版本、checkpoint人口、下游scorer和支持尺度应共同冻结，再检验残差、非单调区间与留出尺度，不能仅由同loss或一段近直线认证跨配方的能力等价。这增加重新评价、数据版本审校和外推实验费用；支持不足或比较失配时，保留原配方的局部loss规划与独立任务实测，不把一组曲线的分类比例推广为所有任务的成功率，也不因局部反例丢弃仍在已验范围有效的scaling方法。
<!-- source-family:SF-2025-ARXIV-2507-00885 -->

预算规划还可绕开“先拟合loss、再把loss映到任务分数”的两次估计，直接对固定任务的log-accuracy与参数/token预算建模。[受限direct scaling分支](https://arxiv.org/html/2512.08894v1#S3)减少中间坐标传误，却把任务scorer、recipe及above-chance筛选变成曲线本身的条件；在有限持出尺度拟合较好，不是跨任务或无限规模定律。应共同保存训练混合、优化器、参数/token人口、chance floor、过滤规则和外推split，不能把不同optimizer的BNSL或部分获胜任务当同协议全面胜出。

没有预测区间的有限外推不认证预算风险，pass-at-k还依赖候选采样及选择oracle，不能由训练曲线代签实际推理收益。全部训练sweep、任务评价、选参/拟合及多候选生成选择均计费。Recipe、floor或支持尺度失配时，保已验的局部loss规划、独立任务实测与较窄区间，不由更直接的函数批准普遍能力预测或最优训练/推理资源分配。<!-- source-family:SF-2025-ARXIV-2512-08894 -->

比较能力差距时，还可以在同一compute轴上同时测目标任务与参照任务的误差，而不只拟合一条aggregate loss：令参照误差非零，取`G(C)=E_target(C)/E_reference(C)`观察相对读数。[受限relative-scaling研究](https://arxiv.org/html/2510.24626v1#S2)用这条比较诊断任务或语言之间随规模变化的差异，但比值下降不等于任何差距都缩小；它是否更接近1取决于起点与是否越过1，也不等绝对误差差额或两端各自质量都改善。两份任务人口、误差定义、compute单位、训练/选参规则与拟合区间须共同保存，比例的局部幂律不成为跨单位固定常数或无限规模定律。

规模对照中的不同IsoFLOP点不是同配置的独立重复，预算相关的超参选择或稳定性补救也会改变曲线；语言使用人口、教育或语料proxy的相关，不能独自识别训练占比的因果。风险任务若只定义为对预设回答的概率，它也不是实际行动、恶意动机或安全率，相对下降更不等绝对风险消失。训练sweep、全部目标/参照评价、数据/人口审计与独立能力或风险回归都计费；原文图注与正文token预算不一致时保不同口径，不补成统一实验。支持区间、分母或任务资格不合时，保两条原始误差、逐slice结果与较窄局部拟合，不由一条下降ratio批准规模自然平权、跨语泛化或无风险部署。

<!-- source-family:SF-2025-ARXIV-2510-24626 -->

若预算问题转为“这份预训练 compute 下，经过不同后训练的模型目前能达到什么任务水平”，受控 loss scaling 不再直接给答案。一个条件分支对已测模型生态拟合高分位能力曲线，把同一 compute 附近不同 family、recipe 与评价时间的模型视为观察人口，而不是取单个最高分当作物理上限。[必要分位边界与校准](https://arxiv.org/html/2602.15327v1)采用 q=.98；其曲线的单调形状是拟合约束，不是已证明的普遍规律。应同时检查带符号 compute-bin 残差与覆盖率，以及时间滚动时共同 compute 区间的校准：只有这些已测人口和重叠区间可支持预算线索，不支持跨 compute 外推，也不把数学或 instruction-following 的 recipe 漂移当作单纯参数不足。<!-- source-family:SF-2026-ARXIV-2602-15327 -->

测量成本高时，还可按 metadata 上局部模型 Jacobian 的近似信息收益选择一批待评模型，以正则化和 bin balance 防止采样集中在少数区域；这增加拟合、选择与人口维护成本，参数量只是评价成本 proxy，并非实际 GPU-hours。有限任务上较小子集接近完整评价，不授所有任务低预算保真或真正最优；样本支持改变、held-out coverage 失配或新 recipe 出现时，应重新评价而不是延伸旧曲线。受控预训练 loss-scaling、后训练条件分位测量和完整任务评价解决不同预算问题，后者不是前者的直接演进；它们共存，亦都不能证明未测模型的能力、无污染或生产质量。

## 数据质量改变“D”的含义

公式里的 `D` 常被写成 token 数，但 token 并不等质。重复、低质量、过时、污染、错误或与目标分布无关的数据，边际价值不同。高质量筛选可能用更少 token 获得更高有效信息密度，但筛选也可能缩窄覆盖、引入偏见或丢失长尾。

数据混合还会改变能力分布。增加代码、数学、多语言或领域数据，可能改善对应任务，却影响其他分布上的 loss 和行为。一个聚合 scaling curve 无法替代 mixture design 和 slice evaluation。

数据配比也不一定只把能力曲线平移。固定配比时，扩大模型可能让某类事实的提取率从近零快速上升；固定模型时，提高这类数据的采样比例也可能跨过一个拐点。[受控混合实验](https://arxiv.org/html/2505.18091v1#S3)在 Pythia 风格的 410M 模型上混合 FineWeb-Edu 与 SynBio-1.28M，用贪心解码的精确匹配率衡量传记事实提取：在所测配比下，合成传记比例不超过 0.3 时准确率接近零，升到 0.4 时约为 80%；保持比例 0.2、把训练长度增至原来的 4 倍，仍接近零。这是特定事实切片和有限预算下的观测；精确匹配本身也可能放大表观跳变，不能据此断言底层能力数学上不连续。

一种解释是有限容量竞争：当配比改变各类预测误差在总损失中的权重时，把容量用在哪些模式上的边际收益也会变。论文的理论分支假定不同来源的信息不重叠等条件，不能据此认定真实训练中的唯一机制或搬用上述比例。工程上先分别扫模型大小、混合比例，同时看目标切片和背景 loss，并保留同配比延长训练的对照；当语料、指标或预算改变时，重新验证拐点，不先假定重复曝光能替代容量或配比。<!-- source-family:SF-2025-ARXIV-2505-18091 -->

所以工程上应区分 raw token、unique token、effective token 与目标分布覆盖。把所有数据按数量相加，会让 compute-optimal 结论失真。

复用预训练模型时，token预算还要按阶段拆开：首阶段曝光D1决定base的起点，第二阶段D2才是当前继续训练或扩容后消费的数据。固定base的局部D2曲线仍可拟合，但不同D1不一定只平移同一指数；[受限两阶段实验](https://arxiv.org/html/2510.06548v1#S4)用交互项使第二阶段有效指数随log(D1)改变，展示更好初始loss与更小追加收益可以同时出现。这是有限小模型/语料下的经验分支，不是过度训练的普遍饱和定律；width初始化保函数也不能替不保函数的depth stacking签字。应保存base checkpoint、两阶段语料/曝光、扩容规则与评价分布，分别比较固定既成资产的增量费用和另起base的全阶段费用，不能把sunk cost既隐藏又重复收取。拟合中的低loss留出选择、最终系数再用验证点及规模外推仍须独立核验，论文给出的巨大token阈值、compute最优关系与GPU小时估算不冒实测。全部base制备/扩容、再训练、拟合搜索与任务回归都计费；目标、初始化或外推失配时，保留当前base局部扫点、中间checkpoint与从零训练的同目标对照，不由一个较好base或统一token总量批准普适复用优势。<!-- source-family:SF-2025-ARXIV-2510-06548 -->

数据量还可拆成“多少篇独立上下文”与“每篇内观察多长”，二者不必由总 token 数互换。一个受限 next-token 统计模型先为每篇抽取局部 context function，再用共享语言规律与该局部函数生成序列；在同分布、平滑性和指定 Transformer 类下，其风险界把跨文档学习共享规律与从当前文档估计局部 context 分开。因而比较数据预算时，可以同时记录独立文档人口、长度分布与上下文覆盖，而不只保存二者的乘积；这是模型提示的诊断轴，不是同 token 预算下长文或短文必然更好的结论。

[这项受限风险分析](https://arxiv.org/html/2606.13280v1#S4)研究每篇仅末位置的经验风险最小化与期望 KL，并依赖有界 logits、平滑 latent functions、规则 context embeddings 及充分大架构；它不证明实践 SGD、全位置训练、真实长尾语料或能力指标具有同一 rate。词表增大同时改变估计与离散近似项，也不能推出越大越好。独立上下文制备、长度分组、训练与留出评价均增加费用；这些假设或留出曲线不合时，仍以固定 tokenizer/recipe 的局部 scaling sweep 和原数据配置为准，不用渐近上界替代 compute-optimal 实验。
<!-- source-family:SF-2026-ARXIV-2606-13280 -->

### 固定语料后，计算怎样转化为有效数据

前面区分了token数量与信息量。真实数据不能继续增加时，下一步不是把重复曝光自动算成新证据，而是决定更多训练步数、正则、多个模型或合成改写，究竟改变哪一项误差，以及总成本由谁承担。

增加unique样本也要与足够优化步数配对，而不把data轴理解为固定训练预算下的单调质量开关。[受控noisy k-parity反例](https://arxiv.org/html/2610.37976v1#S4)分别控制feature的predictivity与availability：在fixed steps下，更多样本可让Transformer欠优化，按样本量增加steps又能移动可学习frontier；小数据同时可能过拟合，不能反写成“少数据总更好”。这里的GPT与MLP在参数、optimizer和正则上未匹配，不能把架构差异唯一归于某种inductive bias，gradient-SNR也只是解释假说而非测成定律。应分别保存unique样本、重复曝光/steps、任务结构与optimizer，按目标预算联合验收；全部数据生成、训练/搜索和独立验证均计费。Toy-parity的局部欠优化不构成LLM scaling反证或更多真实数据最终有害；优化、支持或外推失配时保原data-compute sweep、较小受控实验与独立held-out回归，不用一次fixed-budget下降否定数据价值。<!-- source-family:SF-2026-ARXIV-2610-37976 -->

当独特真实语料已固定，增加训练 compute 仍有多种不同去向：扩大单模型、联合重调 weight decay/learning rate/重复 epochs，或训练多个成员后平均 logits，再把成员生成的样本混入真实语料训练学生。它们不是同一条只增 token 的曲线：平均 logits 每次预测要调用全部成员，逐成员生成的合成池也不是从平均分布采样；独特 seed 数、重复训练 tokens、teacher 生成和 student 训练必须分别记账。受限小模型实验表明，重调正则可改变原先的过拟合趋势，但有限规模的 asymptote 拟合、局部超参数搜索及更高层外推都不构成无限 compute 或全局最优证书；混入真实数据的 token-matched 对照也不担保任意 self-training 都免于退化。全部成员训练/推理、搜索、生成池与学生训练均付费，有限 held-out loss 不替下游能力验收。外推、合成质量或总预算不稳时，保留单模型的局部 scaling sweep、真实数据混合与独立留出检验，不把固定数据写成固定总费用或免费扩容。

<!-- source-family:SF-2025-ARXIV-2509-14786 -->

生成更多样本之前，先问生成分布能否覆盖测试要看的那段尾部。[截断长尾的查表模型](https://arxiv.org/html/2402.07043v1#S2.SS2)用确定性标签和 Zipf 原分布说明这个区别：若合成分布只保留排名前 `k` 的项，测试仍从原分布抽样，则继续从同一合成分布取样只能减少前 `k` 项的漏见，不会消除排名 `k` 之后的误差。若按固定正比例混入按原分布抽取的独立真实样本，[同一模型](https://arxiv.org/html/2402.07043v1#S3.SS2)等真实样本量达到尾截断规模所需的量级后才恢复下降；少量真实数据不保证在当前预算里越过平台。实践中应分开记录生成轮次、真实数据来源和目标长尾的覆盖，并在独立留出分布上看误差；不把这个确定标签的查表结果外推为任意文本反馈循环或通用混合比例。<!-- source-family:SF-2024-ARXIV-2402-07043 -->

重复 epoch 还会保留同一 minibatch、标签噪声与特征矩阵造成的误差相关，不能把下一轮曝光当新抽样。在共享数据、独立随机特征成员的受限模型中，ensemble 风险可拆成 `C_cross + (C_self − C_cross)/E`：增加成员数 E 只压低成员差异，不清除共同数据 floor；跨 epoch 的相关性又使最优停止时间随 E 改变。[多 epoch 动力学的必要推导](https://arxiv.org/html/2611.03590v1#S3)在无噪声、零初始化、成员宽度等于样本数 N=P 的随机特征 gradient flow 的特定谱/target 条件下，得到随 E 线性、E 的 2/3 次幂增长或保持有界的不同分支；其中 2/3 law 要求 constant squared target coefficients，不只是尾指数相等。有限维定理的期望晚期增长来自 near-singular realization，不能反写成每次固定满秩训练都无限发散；随 E 扩大的停止窗也不能直接借用固定 horizon 的 DMFT 误差界。由此分配停止训练预算仍依赖固定成员宽度等假设，FineWeb 小模型实验只给有限定性支持：参数/token compute proxy 排除部分参数，以完整 epoch 预算匹配却报告其中最佳 checkpoint，ensemble 可用 checkpoint 窗也不同，不是实测 FLOPs 或墙钟等价。全部成员训练、停止搜索与推理均付费，Adam、正则重调、reshuffle、特征学习和新数据分布仍需重验；相关结构或留出曲线失配时，保留单模型局部 sweep，不把一个停止指数变成通用 LLM 处方。<!-- source-family:SF-2026-ARXIV-2611-03590 -->

有限语料还改变了曲线的优化对象：当唯一数据量`U`固定、compute不再是binding约束时，应考察在epochs、learning rate和regularization等已搜索范围内取得的损失包络`L*(N,U)`，而不是沿用固定`6ND`预算下的最优点。[受限数据约束实验](https://arxiv.org/html/2606.06888v1)发现，单纯相加的参数项与数据项不能拟合所测容量—数据交互，耦合的软瓶颈模型在留出数据规模上更合适；同文的masked-input辅助NTP也只是在保留AR目标下增加正则，需两次forward，不是省计算。有限模型尺度、超参数搜索和拟合渐近线仍不足以给frontier模型签发普适数据效率常数，新增重复训练、搜索与回归均须计费；留出点或新recipe失配时，回到局部曲线与原单模型基线，而不把“compute-rich”解释为无限免费计算。<!-- source-family:SF-2026-ARXIV-2606-06888 -->

当扩增方式是改写同一seed语料时，还可把rewrite fraction R和唯一natural token数T显式加入拟合面：除参数/训练token项外，分别估计随R变化的分布失配项，以及natural token反复出现的惩罚，而不把每个rewrite等价成fresh data。在source与rewrite近等长、生成足够FLOP-bound且不跨run摊销的近似下，一次student预算可写为6ND+4NᵣDR，后项包含source prefill和rewrite decode；teacher预训练/指令适配、judge与拟合实验仍须另计。[受限改写scaling对照](https://arxiv.org/html/2610.31867v1#S2)支持从小预算拟合、在留出budget选择有限R，但并非任意语料的连续全局最优；按部分域的gold-answer BPB胜teacher也不等完整能力超越，外部teacher的知识和少量强teacher指令数据不能消失。R、重复、自然语料质量和teacher改变后，分布floor与最优点都要重验；没有可验证外推或生成成本主导时，保自然数据/较小改写比例与局部sweep，不把合成数量或一个拟合asymptote当无限扩容保证。
<!-- source-family:SF-2026-ARXIV-2610-31867 -->

多语训练还应把目标语言、具名迁移语言和其余语料的曝光分账，而不是把所有token压成同一种有效数据量。可分别记录各来源的unique tokens与重复epochs，对重复曝光施加饱和函数，再拟合各来源对目标loss的权重；权重属于当前词表、模型族和混合协议，不是语言的固定属性。[受限多语scaling对照](https://arxiv.org/html/2510.22037v1#S3)用留出的模型规模、tokens、compute和mixture分别检验，显示只拟目标token会漏掉迁移，但部分语言对的transfer由估计器补齐，script/family相关也不等因果。迁移方向不必互惠，较大模型减轻干扰不意味着无限语言免费加入。训练全部拟合点、选来源与微调搜索均付费；公共checkpoint的预训练成本须另列，微调胜从头训练的局部交点不授普遍预算阈值。新语言、重复强度或外推失配时，回到局部配比sweep和原单语/多语基线。
<!-- source-family:SF-2025-ARXIV-2510-22037 -->

### Token 的价值不是固定常数：compute-optimal 与 data-optimal 之间还有有效性函数

经典 compute-optimal 推导常把每个训练 token 视为同质新增证据；当数据开始重复、改写或合成扩增时，这个假设失效。可用 token effectiveness 表示 derived token 相对 fresh token 的边际训练价值，并让它随模型规模、tokens-per-parameter、扩增策略与扩增量变化。于是最优点不再只由参数和名义 token 数决定，而由 compute、可获得 fresh data 与边际有效性共同决定。

小规模模型和有限语料实验不能给出 frontier model 的普适 effectiveness 常数，扩增价值也会饱和。这个扩展的意义是要求规划者估计 marginal learning value 并保留不确定性，而不是把 synthetic/repeated tokens 按固定比例换算成新数据；无可靠估计时，经典 scaling law 仍是基线，但必须显式声明同质 token 假设。

<!-- source-family:SF-2026-ARXIV-2607-25271 -->

## 架构、稀疏性与后训练改变边界

参数量 `N` 也不是统一的能力或 compute 单位。Dense 模型每个 token 激活大部分参数；MoE 可以增加总参数容量而只激活部分专家；parameter sharing、低精度和不同 Attention 结构会改变每 token compute 与 memory。

在静态稀疏模型中，还要分开名义矩阵宽度、最终非零权重数和真实执行成本：两份模型可以留下同样多的非零权重，却从不同宽度的稠密模型剪来。固定最终非零权重数和同口径训练预算，可以比较不同稀疏度下的验证损失；按稠密执行计费的估算、理想稀疏 FLOPs 与实测墙钟应分开。[ViT/JFT-4B 和 T5/C4 的有限对照](https://arxiv.org/html/2309.08520v1#S3.SS3)显示，增加静态稀疏度不总有同样回报，T5 的结构化 `1:4` 相比 `2:4` 几乎没有额外收益。反过来，在相同验证损失下比预算，若稠密 checkpoint 已存在，应比较当前稀疏化增量；若要重新制备，则须计入稠密预训练。[原文 Table 4](https://arxiv.org/html/2309.08520v1#S4.SS2)的 ViT 等验证损失数据量比较会随这笔账反转，其中从零训练的用量来自拟合。结论不替代另一个模型族、硬件或动态 MoE 路由的实测。 <!-- source-family:SF-2023-ARXIV-2309-08520 -->

后训练更不能简单并入 pretraining scaling。SFT、preference optimization、RL、tool feedback 和 inference-time compute 可能用较少额外 token 显著改变行为，但它们优化的目标和成本结构不同。基础模型 loss 低，为能力提供更好底座，不保证后训练后的可用性排序完全相同。

同样，训练 compute-optimal 不等于生命周期成本最优。更大的模型即使训练 loss 更低，可能在长期 Serving 中产生更高 GPU、latency 和 energy 成本。若模型要被调用数十亿次，推理成本可能反过来支持“训练更多、部署更小”的选择。

### 架构和序列长度如何改变预算曲面

`C≈kND`把大量执行细节压进了`k`。当历史混合方式、序列长度或参数共享规则改变时，这个常数甚至原曲面的形式都可能改变；此时需要比较新的预算函数，而不是把新架构塞进旧指数。

当比较的架构采用不同sequence-mixer时，训练context长度也应进入预算约束，而不只作为模型部署后的窗口参数。固定总训练tokens并不会固定混合历史的代价：dense Attention在更长序列内支付更多成对计算，chunkwise recurrent路径则在固定chunk与状态维度下有另一份成本函数。因此可先固定架构与长度T，以C_arch(N,D,T)=H重新扫参数量和训练tokens，再比较各自的loss最优配置。[受限xLSTM/Transformer对照](https://arxiv.org/html/2510.02228v1#S3.SS5)中，同预算下长context使拟合最优Transformer规模明显下降、xLSTM仅轻降，说明长度改变的不只是推理内存，也改变训练预算的分配点；这不把固定状态提升为无限精确记忆，相关读写机制仍由第22章解释。

这一配置差额只在同一分词、语料、训练recipe与长度条件内解释：不同context下的loss目标不可直接并成质量下降幅度，同参数的单卡推理也不等于同任务质量或现代最佳serving对照。局部二次IsoFLOP最优点、对Huber权重敏感的loss面和每模型重新拟合的有效吞吐，均不能签发全局最优、普适exponent或线上deadline；单query访问历史也不能照搬整块causal矩阵的省半系数。长context的任务收益、全部训练/选参、chunk/state或KV、真实prefill/decode和完整服务费用须分别验收，不能由较低FLOPs或拟合lower-bound批准部署必胜。长度、架构或执行实现变化而留出质量/预算失配时，保留原长度的局部scaling sweep、显式Attention/混合状态与独立任务实测，再重选配置，不把一条线性复杂度分支当作通用替代。

<!-- source-family:SF-2025-ARXIV-2510-02228 -->

架构也可能改变 exponent，而不只是移动同一条曲线的常数项。Looped/recursive transformer 提供了一个受控分支：训练时增加 core 的重复次数，或随 compute 增长模型深度/参数，并比较 shared-weight 与 untied growth，可以让 compute-optimal loss exponent 在受测尺度上发生变化。这个结果否定的是“exponent 与架构无关”的默认假设，不证明递归结构在生产规模永远取得指数级优势；作者的 FineWeb/FineWeb-Edu、有限模型梯度和 CORE 外推仍可能受 recipe、数据重复与拟合区间影响。平台做 scaling 决策时因此要把 architecture-growth rule 纳入 experiment identity，并保留 vanilla family 作为同预算对照，不能把旧 exponent 直接带入新架构。

<!-- source-family:arxiv:2609.19107v1 -->

### 把训练配置与部署期计算一起选择

预算曲面确定后，还剩一个生命周期问题：训练时节省的计算，会不会在部署时以更多调用或验证重新支付？下面的联合选择把这一笔成本接回来。

即使每次只生成一份答案，参数量相同的模型也不一定等价：增加层数会多走串行的 block，增加宽度则改变每层矩阵的形状。可以在固定配方内把宽深比与参数、数据量一起纳入 loss 拟合，同时在目标 serving 路径量候选形状的延迟。先按预测 loss 与延迟选择少量配置训练，再在留出任务上看真实质量；若部署有硬延迟上限，可在选训前按目标请求条件筛掉超限形状。[一项百 M 规模拟合、向 1B 检验的实验](https://arxiv.org/html/2501.18107v1#S2.SS3)表明相近 loss 仍可对应不同任务分数。它的单 A100、batch 1 和固定输入/输出长度不是高并发服务；换设备、精度、序列长度或 kernel 后应重测前沿，不能只按宽深比或 FLOPs 批准上线。<!-- source-family:SF-2025-ARXIV-2501-18107 -->

部署期计算对训练规划的反馈不只来自请求总量，还来自每个请求怎样使用模型。如果部署允许重复采样并可靠识别正确候选，训练规划就需要联合选择参数量 `N`、训练 token `D` 与尝试次数 `k`，而不是先按单次生成确定模型，再事后增加采样。较小但训练更充分的模型可能用更便宜的多次尝试补偿单次能力；代价是更多生成、验证和候选选择。若样本高度相关、验证器不可靠或必须单次低延迟回答，这条补偿路径就不成立，原来的单次能力与训练预算规划仍有意义。

[受限的联合拟合实验](https://arxiv.org/html/2604.01411v1#S3)以不到 1B 参数的 checkpoint 和八个任务检验这个分支，但 `pass@k` 衡量“至少一个候选正确”，不等于系统能选中它；其 `2Nk` 也只是每 token 推理 FLOPs 近似，不能省去输出长度、验证、内存和并发成本。工程上应把采样与选择合同一起固定，再测真实质量—成本前沿；大规模模型、不同任务与生产 SLO 必须重新验证，不能将拟合外推当作已完成的训练实验。
<!-- source-family:SF-2026-ARXIV-2604-01411 -->

这条补偿路径还有一个条件：增加计算要能改善当前请求的真实答案，而不只是让搜索更善于迎合验证器。[PaLM 2 在 MATH 上的受限对照](https://arxiv.org/html/2408.03314v1#S5.SS3)中，容易题增加 beam search 预算反而可能掉分，中等难度题更可能从逐步搜索获益，最难题则两种搜索都少有进展。若固定训练 token 数，用 `6ND_train` 和 `2ND_infer` 近似训练与部署 FLOPs，参数扩大 `M` 倍的贪心模型所用总预算可给小模型 `M + 3(M−1)/R` 倍推理计算，其中 `R = D_infer / D_train` 是预计部署期生成 token 数与训练 token 数之比；[同预算对照](https://arxiv.org/html/2408.03314v1#S7)中，低 `R` 或可解性较高时多次搜索或修订可能胜出，难题或高 `R` 时扩大参数往往仍合理。这里的难度依赖基座，实验没有把逐题采样估难的成本算入曲线，FLOPs 也不是延迟；线上做选择还要计入实际估难、验证、上下文及并发成本，在留出负载上与固定策略和更大模型重测。<!-- source-family:SF-2024-ARXIV-2408-03314 -->

联合选择还可以包含同一训练轨迹上的 checkpoint 与预计服务到下一次 refresh 的 horizon，而不只比较最终模型大小。[有限 checkpoint×test-time-compute 对照](https://arxiv.org/html/2601.01332v1)将较早停止的训练节省与部署期新增生成、验证和选择成本一起考虑：请求量很小时额外推理或许能补偿较早 checkpoint，请求量扩大后同一分支可能失去成本优势。这里的质量投影可能失准，按 validation 最优曲线筛选还会引入选择偏差；pass@k 或 oracle 潜力也不等于真实部署选择器的成功率。工程上应固定 refresh horizon、checkpoint 候选人口与可执行的选择协议，保留训练成本差和完整部署成本，再用留出任务检验质量—成本前沿；不要用一个成本不等式证明准确率，也不要把某一 FLOPs 常数或投影节省率外推到所有服务配置。原来的单次质量与完整训练规划在投影不可靠、验证成本高或严格低延迟场景仍然合理。<!-- source-family:SF-2026-ARXIV-2601-01332 -->

如果额外计算是为了补足事实，另一条路不是多采样，而是把部分知识留在推理时可查的语料里。[MassiveDS 的受限对照](https://arxiv.org/html/2407.12854v1#S4.SS3)把预训练 FLOPs 与平坦索引的一次性语料编码成本相加，再比较小模型加外部语料与纯模型的工作点。事实问答中前者可以更划算；但较弱的 Pythia 在受测推理题上随库扩大收益很小，检索到文本不等于模型能用它解题。这条曲线未计每次搜索、加长上下文的推理成本、索引驻留或刷新，也不是线上延迟—质量曲线。训练预算应把学习如何使用证据与记住事实分开；若检索召回、读证据能力或全生命周期成本不合，纯模型或较小的域内语料仍合理。检索接口与评价由[第 76 章](../part-07-agent/76-rag.md)承接。<!-- source-family:SF-2024-ARXIV-2407-12854 -->

如果瓶颈是模型权重占用，而设备还有算力，也可以在生成每个 token 之前增加计算，而不是等到生成多份完整答案后再选。[ParScale](https://arxiv.org/html/2505.10475v1#S2)在训练和推理中给同一输入接上不同的可学习前缀，让多个分支复用同一套主干权重、维护各自的上下文与 KV 状态，再按动态权重合并当前预测。这样，增加分支不必复制整套权重，但前向计算和分支状态仍要付费；并行调度也不保证墙钟时间不变。

在等权平均的分析里，增加分支的收益取决于各流相对预测残差的相关性。论文 §3.1 假设各分支服从同一单流 loss 曲线，且两两残差的相关系数相同；残差完全相关时，平均后退回单流的 loss 关系。这个分析不同于实验中的动态加权。§3.2 在固定语料与 token 预算下拟合出的 loss 等高线，只用来说明参数和并行计算在所测范围内可以部分互换；它不证明相同 loss 就有相同任务能力，§3.3 的成本估算也不是线上实测。如果分支贡献趋同、KV 已挤占并发或设备已受算力限制，原来的单流和扩大参数仍是有意义的对照；容量决策应检验目标任务、真实并发和生命周期成本，而不是按拟合曲线选一个通用分支数。

<!-- source-family:SF-2025-ARXIV-2505-10475 -->

### 扩宽只有在学习方向跨样本对齐时才可能转化为泛化收益

把网络扩宽并以 function-preserving 方式初始化，能够保留旧模型的函数，因此是低风险增加容量的起点；但“训练开始时函数不变”只说明没有立即破坏旧行为，不说明新增自由度会沿着测试分布需要的方向学习。有限训练样本下，训练梯度与独立测试梯度可能失配：参数更多时，模型既拥有更多有用更新方向，也拥有更多只适合当前样本的方向。

因此宽度扩展的 scaling experiment 还应测量新增参数方向在独立样本之间的梯度对齐，而不能只比较训练 loss 或 nominal width。一个受限的统计分支用 train/test gradient inner product 的均值与方差刻画这种有效对齐维度，并在保持函数的 residual expansion 中检验它能否预测 held-out loss 的初始变化。它把“容量增加”推进为“新增更新方向是否可由现有样本可靠估计”的问题，但只覆盖非零 population gradient、有限二阶矩和局部干预；不能推出更宽必然泛化更好，也不能替代完整训练后的 evaluation。

这条检查会增加独立数据切片、梯度采样与统计噪声成本，且局部对齐可能随训练阶段、数据 mixture 和 optimizer 改变。样本不足或置信区间跨过无收益区域时，应保留原宽度或先扩大数据与复验，而不是把 function-preserving expansion 当作自动获益。原有 loss scaling curve 在架构固定、数据充足且对齐假设已验证的范围内仍是更便宜的规划基线。

<!-- source-family:SF-2026-ARXIV-2607-24887 -->

### 深度价值取决于能否复用同一种更新方向

深度的边际价值也要绑定跨上下文的数据几何。若线性回归上下文共用固定、可逆的输入协方差，受限Attention模型可把其逆矩阵学成共享预条件；在无噪声和无限长支持集的极限，单次更新就可能足够。若各上下文的协方差方向随机旋转，同一白化方向不能复用，重复更新才有机会消除更多残差。[受限ICL scaling分析](https://arxiv.org/html/2510.01098v1#S3)据此给出检验深度价值的条件分支，而非“更长context总能替代深度”或所有模型都应加深。其signed mask、线性回归与对称gradient-flow条件不是普通causal LLM；冻结投影rank、预训练时间、重复深度和context长度也不是可任意互换的参数/token预算。单轴渐近及作者计算proxy不授权真实LLM的联合有限资源最优形状，原文局部loss常数亦未闭。协方差人口构造、完整预训练/形状搜索、状态与留出及迁移回归都付费；分布、质量或净预算失配时，保留原架构族的局部scaling sweep和独立任务评价，不用toy极限替代容量规划。<!-- source-family:SF-2025-ARXIV-2510-01098 -->

## 从论文曲线到工程容量规划

Scaling Law 对 AI System 的直接价值，可以落在四类决策上。

第一，实验预算。用小规模 sweep 估计边际收益，提前淘汰明显不合理的 `N`、`D` 和 recipe 组合。

第二，集群规划。先由目标训练token与模型规模估算模型计算量`C`；若有`G`张同型卡、每卡在选定精度下峰值为`P_peak` FLOP/s，且训练step的model FLOPs utilization为`u`，则运行时间近似为`C/(G·P_peak·u)`。利用率降低会拉长时间，不是把时间乘以一个小于一的利用率。通信等待等若已计入实测`u`，不再重复加收；故障恢复、checkpoint和数据停顿等未计入该测量窗口的时间另列。理论FLOPs不是实际完工时间，也不能由这个线性简式假定加卡后`u`不变。

第三，数据管道。若 compute 增长要求更多高质量 token，去重、过滤、配比、许可和吞吐会成为与 GPU 同等重要的瓶颈。

当存储才是硬约束时，连「能装多少训练样本」都不是常数。设数据能存 `S` 字节、平均每张图占 `b` 字节，独立样本数 `n` 要满足 `n·b ≤ S`。保留原始保真度可避免丢失纹理或像素级线索，但可能只能收很少的样本；有损压缩腾出的空间能多收样本，却降低每张图的信息量。与其固定压缩等级，可以先对同一训练任务拟合样本数和失真两个方向，再在等字节预算下实测最优附近的配置。[JPEG XL 对照](https://arxiv.org/html/2407.17954v1#S2)中，部分分类、分割和检测工作点上，更多有损图片优于更少、压缩损失更小的图片。这一结果依赖 codec、任务与尚可扩大样本池，不能外推给文本 token 或所有视觉任务。等字节并非等 FLOPs、等解码吞吐或等墙钟；需要保留像素细节、数据已经收齐或解码成为瓶颈时，原保真度、固定压缩等级和匹配计算预算的独立对照仍有用。<!-- source-family:SF-2024-ARXIV-2407-17954 -->

第四，训练与 Serving 联合优化。模型选择应同时考虑验证 loss、目标任务、推理吞吐、显存、量化可行性和调用总量，而不是只选择训练曲线上最低点。

一个更接近生产的决策目标可以写成：

```text
minimize lifecycle cost(N, D, runtime, traffic)
subject to capability >= target
           reliability >= threshold
           latency <= SLO
           data and compute budget are satisfied
```

这里的 capability 与 reliability 必须由独立 Evaluation 定义，不能直接用 pretraining loss 替代。

## Scaling 的适用边界

第一，外推距离越远，风险越大。拟合区间内近似直线，不保证跨多个数量级仍保持同一斜率。

第二，技术变化会造成 regime change。新的数据 mixture、optimizer、架构、tokenizer、precision 或训练目标可能使旧曲线失效。

跨表示或跨 domain 外推时，还要判断 transformation 保留了多少信息。双射变换可在同一统计问题上保留 scaling 关系；非双射变换会因信息分辨率下降而改变可达误差与曲线。experiment owner 因而必须把 transformation、目标域和有效 resolution 纳入外推身份，而不能只比较名义参数量、token 数或 compute。<!-- semantic-body-binding:SF-2026-ARXIV-2605-07546 -->

transformation-aware 判断能减少把表面同尺度误写成同规律，却依赖 resolution 的估计与任务语义是否可比。变换不可辨、留出尺度不支持或任务定义已经改变时，应回退目标域小规模 sweep，而不是搬用原曲线。exact-v1 的理论、语言、视觉、语音和两个跨域案例不构成通用 scaling law。

第三，数据不是无限可扩展的 IID 样本。高价值数据稀缺、重复和许可约束会改变边际收益。

第四，能源、芯片供给、网络、存储和组织执行能力都是 compute 之外的硬约束。

第五，平均 loss 不包含全部风险。安全、偏差、事实性、隐私和恶意使用必须单独评估。

Scaling Law 最有价值的使用方式，是在明确范围内提供可证伪预测，再用新实验持续更新，而不是把历史曲线当作信仰。

## 本章在知识树中的位置

[第 6 章](06-why-transformer-changed-the-world.md)解释 Transformer 为什么提供可扩展训练结构，本章解释在这种结构及特定训练 regime 下，参数、数据和 compute 与 loss 呈现怎样的经验关系。预算曲线可以挑出值得训练的候选，却没解释同一个预测目标为什么能支持翻译、代码与少样本适应，也没告诉我们这些能力是否稳健；这是[第 8 章](08-why-llms-show-intelligence.md)要接手的问题。

在全书后续部分，本章连接 Part IV 的数据与分布式训练、Part V 的推理成本、Part VI 的 GPU capacity 和 Cost。Scaling 从来不只是模型科学问题，它决定数据生产、集群投资和 Serving 经济性如何联合设计。

## 自检问题

1. 为什么 Scaling Law 是经验规律，而不是普适数学定律？
2. power law 在 log-log 图上为什么近似为直线？
3. `N`、`D`、`C`、`L` 分别表示什么？
4. 给定 compute 时，为什么参数量和 token 数之间存在分配问题？
5. Kaplan 与 Chinchilla 的差异说明了什么？
6. 为什么不应背诵一个永久有效的 token-per-parameter 比例？
7. 平滑的 validation loss 为什么不能直接证明某项能力连续或突然出现？
8. 为什么 token 数和参数量都不是跨数据、架构的统一质量单位？
9. 训练 compute-optimal 为什么可能不是生命周期成本最优？
10. 将一个 scaling 结论用于新模型族前，应重新验证哪些假设？

## 小结

Scaling Law 把“更多资源通常更好”变成了可实验、可拟合、可用于预算分配的工程问题。power-law 关系描述了边际收益递减，并揭示参数、数据与 compute 必须联合配置。

它的力量来自规律性，边界也来自规律性的条件性。数据质量、架构、训练方法、后训练、推理成本和 Evaluation 都可能改变最优决策。把 Scaling 当作实验模型而非自然法则，才能既利用它，又不把 loss 趋势误写成智能保证。

## Review notes

- `SF-2025-ARXIV-2507-02119` — Lovelace，Daily2025-07-05；exact-v1 §2必要已显示/3.1/3.3一阶方差解释/4/A1已读setup，2+2+2=6，仅跨scale轨迹归一/终点control-variate诊断；保10–80M/5seed/条件powerlaw、终点Delta=0按定义与horizon非全超参最优/全费，不授futureoracle或普适大模型律，未核实现复现。same sole必要源与完整稿PRE通过后实际保存，写后核验以本日REVIEW实际记录为准。

- `SF-2026-ARXIV-2606-29858` — Daily2026-07-01补Jun30 BJT，jul01_supp_author_nov06；exact-v1 §3–6及受控解释必要，2+2+3=7。只采共同pulse近似下的token事件条件分解，保逐轴recipe/frontier、拟合非普遍因果与参考训练/trace/重排全费；不采11%为端到端净加速。root R3必要Source与R4完整稿PRE实际通过后按授窄位保存；未核代码/复现，实际写后独核以本日REVIEW后到记录为准，不预签。

- `SF-2026-ARXIV-2611-03590` — Daily2026-11-04窗Nov03；[exact-v1](https://arxiv.org/html/2611.03590v1) §1–4/A1–2/C7/G2–3/H1–4/J1/J3必要，2+2+3=7。仅同数据跨 epoch/成员误差相关与受限停止分支；保 constant-square 条件、expected near-singular 与逐 realization 差别、fixed-horizon非joint-limit、40epoch proxy/best窗/单run和全费，不采普适 LLM law。未核全部 DMFT 引理、代码或复现；root R13必要与实际 owner 窄授后真实保存，写后独核以本日 REVIEW 为准，不预日级完成。

- `SF-2026-ARXIV-2610-37976` — Daily2026-10-31/Oct30，原1+2+2=5；root实际读exact-v1 §4.1–4.2/5–6及uniquev1/notice/Fri30组，作者复用必要域，不冒称同附件亲读。仅controlled data×steps欠优化反例，非LLM更多数据有害/architecture唯一因果，SNR假说与小N过拟合/全费近正文，未核实现/复现。依root双锚窄授真实保存、完整新增/直接双侧/本人注自读，待一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-24626`，Daily2025-10-30补Oct29，2+1+2=5；exact-v1 §2–4/6/AppA–E必要，R58已到层；仅相对误差比较/ratio与绝对差距和行为风险分责，保IsoFLOP人口/预算选参、图注口径/语言proxy因果与全费，不采无限scaling自然平权或无scheming保证，未核图像素/代码/复现。SAVE/完整自读/唯一POST按本日实际记录。

- `SF-2025-ARXIV-2510-01098`：Daily2025-10-03补Oct02；[ICL Scaling exact-v1](https://arxiv.org/html/2510.01098v1#S3)，2+1+3=6/协方差人口与深度选择gap深入。仅固定共享预条件与逐context旋转下迭代价值的受限分支；保signed mask/线性与GF、无噪声长context、Eq8局部常数反侧、单轴非联合有限资源、projection-rank非模型参数及全部训练/搜索/回归费。不采全DMFT/真实LLM最优shape或净速度，未核全附件/图像素/代码或复现。R21日门复用；root R48必要/actualowner/整体PRE与本次窄授通过，已真实SAVE/fullselfread；root R52唯一实际POST通过，指定窄位释放。仅行政同步既成，不预DAY。

- `SF-2025-ARXIV-2510-06548` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06548v1)，2+1+3=6，作者A35唯一首次必要§2–6/B3–4/C1–5/D1–3。仅D1/D2 joint经验交互、初始loss与追加边际收益及资产费用资格差额；保0.1B grid/最大约1B、width FPI与stack不保函数、最低loss10%留出/最终fit含验证点，13T/300B阈值与Eq9未实证、3000GPUh理论估算及全费，不采普遍saturation/精确外推阈值或净速。未核全图像素/代码或训练复现；整体PRE/真实SAVE/完整自读/solePOST仅本日实际后到，不预签。

- `SF-2026-ARXIV-2606-13280` — Daily2026-06-13补Jun12；2+1+3=6；[exact-v1](https://arxiv.org/html/2606.13280v1) §2.2/3/4及B必要实际读；仅n文档与T内context统计轴，保末位置ERM/expectedKL、bounded/smooth/embedding/architecture假设、fixedW旧方法与真实长尾反侧，不采全部定理正确性/SGD/实践exponent或同token预算排序，未核实现/复现。root§27必要/actualowner/原两段PRE通过，按窄授真实保存；root§29唯一实际POST通过，指定窄位释放；仅行政同步既成，不预日级。

- `SF-2026-ARXIV-2606-06888` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.06888v1) §2–4及Discussion必要域，2+2+3=7。仅调参后固定unique-data损失包络与容量—数据耦合，MIR作两forward额外正则例，不另复制Ch28；保72M–1.4B/有限留出、ELBO与NLL异义、拟合asymptote及全部搜索训练费。root必要源/actual owner/完整两侧已核并授本单段+注；作者已真实保存并完整自读新增、直接完整两侧及自身H2注；root SUP_REVIEW §6唯一非writer实际POST已通过，指定窄位已释放，不预DAY。未核代码/复现，不授DAY。

- `SF-2025-ARXIV-2509-14786` — Aristotle，Daily2025-09-20补Sep19；[exact-v1](https://arxiv.org/html/2509.14786v1) §2–3/4.1/4.3/5.4/6/A/B1/E1–3/H1–2必要，2+2+2=6。仅固定独特seed下正则/epochs、全成员logit消费者及逐成员teacher生成/学生token分账；保有限拟合/局部搜索/二三层未验、real混合条件及全部成员/搜索/生成/student费，不采无限实测/全局最优/免费扩容或免collapse。未核代码/复现；Einstein§15必要Source已实际采用，§17原三项纯PRE通过；root本轮完整fresh窄授后原技术稿真实保存，Einstein§19唯一非writer实际完整新增/直接两侧/外侧binding及本人注POST通过，本指定窄位生效释放；仅同步既成事实，不预日级。

- `SF-2026-ARXIV-2605-08541` — Daily2026-05-13补May12；exact-v1 partial raw中完整主文§3–5实际已读；3+2+3=8。只取固定ray近指数导致系数难辨及离ray验证，不授全矩阵无条件定理/通用必要充分TPP阈值；保CO12fan、不同预算、fitseed非trainingrepeat、专域弱效、高TPP跨50%CI与全费。未读全附录/核代码/复现，root R2必要Source、R6逐字PRE通过，指定正文/marker/本人注已按窄写权保存；root R7非作者完整正文/直接两侧/本人注actualPOST通过，窄位释放。 本次仅同步已成事实，不重写机制或认证实现/复现、全覆盖或整日Gate。

- `SF-2026-ARXIV-2601-01332` — Daily `2026-01-07`；[exact-v1](https://arxiv.org/html/2601.01332v1) §2–4/Limitations及 Appendix A成本口径。2+2+2=6，具体成本知识缺口必要深入；采用 checkpoint/refresh horizon 与实际 TTC 选择预算联合规划，不采用主文/Appendix A 不同 Ninfer 分母、常数6、92%投影或由成本约束推出 accuracy。留出选择偏差、pass@k/oracle 与部署选择器不同；root必要原源/owner写前通过，root实际一段、前后衔接与末注非作者POST通过，未复现。

- `SF-2026-ARXIV-2605-07546`（Status: Theoretical / Experimental）：[exact-v1](https://arxiv.org/html/2605.07546v1) 支持在论文条件下区分信息保持变换与分辨率下降对 scaling 的影响；有限模型、任务与 resolution 估计不能外推为跨 domain 通用规律。

本章保留了简化公式用于建立直觉，但不把它们冒充 Kaplan 或 Chinchilla 的完整拟合方程。后续 Review 应在引用具体 exponent、比例或 compute 数字前回到原论文与适用区间，并继续把经验拟合、解释性直觉和工程启发分开。

优先核验入口：

- Jared Kaplan et al., "Scaling Laws for Neural Language Models", 2020: https://arxiv.org/abs/2001.08361
- Jordan Hoffmann et al., "Training Compute-Optimal Large Language Models", 2022: https://arxiv.org/abs/2203.15556
- Joel Hestness et al., "Deep Learning Scaling is Predictable, Empirically", 2017: https://arxiv.org/abs/1712.00409
- Mitchell Wortsman et al., "Small-scale proxies for large-scale Transformer training instabilities", 2023: https://arxiv.org/abs/2309.14322

<!-- daily-books-trace:SF-2026-ARXIV-2607-24887:start -->
- `SF-2026-ARXIV-2607-24887` — Daily `2026-07-29`；primary `arXiv:2607.24887v1`；正文锚点“扩宽只有在学习方向跨样本对齐时才可能转化为泛化收益”。
  证据只支持论文假设与受控 residual intervention 下的局部梯度对齐条件，不支持宽度增加必然改善长期训练或泛化。
<!-- daily-books-trace:SF-2026-ARXIV-2607-24887:end -->

- `SF-2026-ARXIV-2602-15327` — Daily `2026-02-19`；[exact-v1](https://arxiv.org/html/2602.15327v1) §2–4/AppendixB/F。2+2+2=6，具体测量分配差额受影响深入；只采已测后训练人口q.98、signed compute-bin/rolling overlap校准及metadata局部Jacobian的成本近似测量分配，不授physical ceiling、compute外推、真正最优或全任务低预算。人口/recipe漂移、parameter-count成本proxy和旧受控loss路线近正文；root必要源/actualowner PRE及实际两段/完整邻接与末注非作者POST通过，窄锁释放，未核实现/复现。

- `SF-2025-ARXIV-2507-00885` — Boyle，Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.00885v1)§2–7/Limitations/AppB–E必要，2+1+2=5，Ch7验证分布坐标小gap深入。仅采固定corpus/checkpoint/harness/支持范围的外推分责，不采39%普遍率、单一内部因果或buggySIQA正面结果；未逐点核图、原checkpoint/code或复现。root79已实际必要Source/当前owner/逐字PRE通过并授本单段/独立marker/本人注窄位；作者已按批准稿真实保存并实际完整顺读新增、完整直接两侧及本人注，限定检查通过；root81已一次真实非writer完整新增、完整两侧及本人注POST通过，实际整合生效并释放本指定窄位；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2509-09009` — Carson，Daily2025-09-13补Sep12；[exact-v1](https://arxiv.org/html/2509.09009v1)§2–4/A–C/T1–5/7必要域，R26首Source/Zeno72一次独核正式2+1+2=5，唯一Ch7。只同compute绝对参考位置校准→再解斜率，保小端点suboptimal/局部任务反退、v1 .01/8dataset、配方/全搜索费用，不采compute-optimal/混语言因果/全scale最优。不倒填current .02/9，未核全图/实现/训练复现；Zeno77逐字PRE与root当前精确新授已过，作者按R54原一段/独立marker/本人注实际保存；Zeno81唯一实际nonwriter完整新增/完整直接两侧/本人注/限定diff POST通过，第13实际整合生效并释放指定窄位；本注仅同步既成事实，不第三核或预DAY。

- `SF-2025-ARXIV-2510-02228` — Hilbert，Daily2025-10-04补Oct03BJT；[xLSTM Scaling exact-v1](https://arxiv.org/html/2510.02228v1)A395唯一首次必要S2–4/E1–4/S6、A1.1–3/T1–3/C2/C3.1–4/E8–16/D1–3/E22–27决定域，原2+2+2=6，仅context/sequence-mixer成本进入预算与有限最优配置差额深入。保同T与跨Tloss资格、batch/recipe与拟合敏感、fixedstate非精确历史、singlequery系数/roofline非完整配方、matchedN非等质和全部训练/拟合/执行费，不采通用Pareto/最优shape/下游或生产SLO。未核全图像素/全部config表/源码/后v2或复现，关键独核/整体PRE/真实SAVE/fullselfread/solePOST仅本日canonical实际后到层，本注不预签。

- `SF-2026-ARXIV-2610-31867` — Daily2026-10-27，exact-v1 §2/3.1–3.3/5必要，2+2+2=6；仅R-dependent分布/重复项与rewrite生成—student预算接口。保同长/FLOP-bound/无摊销近似与不含teacher预训、GLM少量指令/LMjudge、有限R留出/3B反例、BPB非accuracy/整能力及全费；未核全附录/实现/复现，不授连续全局optimum或通用teacher上限。

- `SF-2025-ARXIV-2510-22037`：Daily 2025-10-29补窗；精确v1必要支持/直接反侧已读，未运行代码或复现。明确target/transfer/other及各自unique/repetition，非重复现有同质token有效性泛论；不录冲突常数或全局最优预算公式。

- `SF-2026-ARXIV-2606-26617` — Daily2026-06-27补Jun26；[exact-v1](https://arxiv.org/html/2606.26617v1) Setup/Assumptions1–3/MainResults/Compute/Experiments/Limitations与AppendixC/G必要，2+2+3=7。仅双视product曲率/有效interaction与covariance约束预算；保fullbatch/Gaussian/另施sourcealignment、cross仅excess上界可吸收、主动控制covariance非验证concentration、CPU synthetic和全费，不采普适CLIP/LLM exponent或硬件加速，未核artifact/复现。

- `SF-2025-ARXIV-2511-21622` — Daily2025-11-28补Nov27，2+2+3=7；R95 exact-v1 §2–7.1/AppA–E必要深入，仅reference/scale/measure与非乘法组合gap。保1.33/2.7/3.43不同口径、1.6–29M/seq128、E拟合/无bootstrap、21400/91%对数情景非因果及全费；未核代码/大模型复现，不授大scale实测。

- `SF-2025-ARXIV-2512-08894` — Daily2025-12-11补Dec10，3+1+2=6，exact-v1必要/soleR59复用；仅direct downstream budget fit-vtwo-stage gap深入。保recipe/floor/筛选/BNSL协议/有限外推与oracle全费，不授普遍scaling或预测区间；未核实现/复现。
- SF-2025-ARXIV-2512-13491（Experimental theory）：[exact-v1](https://arxiv.org/html/2512.13491v1) §2.1/2.3–2.4/3.1–3.3/4，R418及具名2302.09049v1旧公开范围；仅边际→有条件的新类型→可重复未知值→描述状态损失边界分责。保式70阈值、78–79非等熵值应加权、88–96根式域与103非平稳尾未闭，后版不填当日。无新实测，描述熵不代实际算费，不采打印精确指数/过参数化推断、未核代码或复现。
