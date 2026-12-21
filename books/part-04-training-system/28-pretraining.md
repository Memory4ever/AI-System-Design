# 第28章 Pretraining

**Knowledge Tree:** Part IV Training System：模型能力如何产生
**Stable Knowledge Node ID:** `TRAIN-PRETRAINING`
**Legacy Chapter:** Ch24
**Status:** 本版定稿

**Roadmap Intent:** 大规模预训练如何形成通用语言和世界知识。

## 本章要回答的问题

第 27 章已经把数据构造成 token sequences，Part II 也已经给出 Decoder-only 模型。模型怎样仅通过预测下一个 token 改变数十亿参数？Loss 下降、perplexity、训练 token 数、optimizer step 与能力增长分别是什么关系？梯度异常时，warmup、clipping、adaptive optimizer 与逐层 learning rate 分别能解决什么？为什么一次成功的 Pretraining run 不只是反复调用 `backward()`？

本章的核心判断是：**Pretraining 是在大规模数据分布上反复最小化 next-token negative log-likelihood，使参数逐步形成可复用表示与条件生成能力。**它提供通用能力底座，但 loss 下降不自动保证事实可靠、指令遵循或部署分布上的任务成功。

本章使用 `B` 表示 batch size，`T` 表示 sequence length，`V` 表示 vocabulary size，`theta` 表示模型参数，`z_(b,t)` 表示位置 `(b,t)` 的 logits，`y_(b,t)` 表示对应 target token id，`N` 表示累计参与 loss 的有效 tokens。

沿用第 27 章的订单例。预训练读到“已给库存和留存规则、计算扣减、给出结论”的记录时，并没有直接执行一条放行业务规则。它在每个有效位置根据真实前缀预测后继 token；当许多不同记录反复提供数值、条件和结论之间的关系，误差信号才有机会把这些关系写入共享参数。训练数据里常见哪类记录，决定这类信号多常出现；它不规定训练好的模型在缺规则输入上一定会追问。

先看 [next-token 目标](#next-token-objective)和[单位置小例](#一个-token-loss-小例子)：目标概率上升会使该位置的 loss 下降，但共享参数还受到同批其他位置的梯度影响。[一次训练步](#一次-training-step-的状态流)再说明同一梯度怎样和历史状态一起决定更新；[batch 计量](#batchtokens-与-optimizer-steps-不是同一计量)说明相同 token 预算为何不一定经过相同步数。最后用 [perplexity](#perplexity-能回答什么)和[能力边界](#pretraining-没有解决什么)分辨预测进步与任务进步。若要替换基础目标、改变优化器几何，或处理数值与显存瓶颈，再进入对应推导；它们不是基础 NTP 必须叠加的工序。

## 从随机参数开始会发生什么

训练开始时，Embedding、Attention 和 MLP 参数通常无法产生有意义的条件分布。给定 prefix：

```text
The capital of France is
```

随机模型可能给所有 vocabulary tokens 近似无结构的 logits。数据提供真实后继 token，loss 衡量模型分布与 target 的差距，backpropagation 再把误差信号传回所有相关参数。

随机初始化也未必给每类相同的初始概率，训练目标若把低概率样本直接置零或强烈降权，就可能把本来尚未学会的类别挡在梯度之外：偏向类别继续得到更新，未偏向类别却更难越过学习门。[一个受限噪声鲁棒loss反侧](https://arxiv.org/html/2511.20826v1#S3)说明低置信过滤必须与初始化和早期类别覆盖共同验收，不能把低概率一律解释成错标签。应保存初始化seed、类别/预处理、loss阈值与每类概率/有效梯度，另看早期覆盖和后期真实质量；单架构短轨迹不识别全部初始化因果，也不证明所有robust loss失效。全部对照训练、seed/阈值搜索及噪声/干净人口回归都付费；覆盖受阻时保普通CE、较保守warm-up或可信标签复核，不由噪声鲁棒名称或平均loss下降批准每类已获得学习机会。<!-- source-family:SF-2025-ARXIV-2511-20826 -->

单个样本只提供一个局部更新。Pretraining 的能力来自大量不同 contexts 反复约束同一组参数：语法、事实、代码模式、推理模板和文档结构必须在有限参数中形成可复用计算，而不是为每条文本创建独立规则。

这也解释了为什么“训练看过某句话”与“模型可靠掌握其中知识”不是同一命题。出现频率、上下文多样性、参数容量、优化竞争和 Evaluation 方式都会影响结果。

## Next-token objective

第 18 章已经得到 causal factorization：

```text
p_theta(x_1,...,x_T)
= product_(t=1)^T p_theta(x_t | x_<t)
```

训练张量中，位置 `t` 的 logits 用前缀 `x_<=t` 预测 label `x_(t+1)`。对一个有效位置：

```text
p_theta(y | x_<=t) = softmax(z_t)[y]
loss_t = -log p_theta(y | x_<=t)
```

Batch masked loss 可以写成：

```text
L(theta)
= - (1 / sum_(b,t) m_(b,t))
  * sum_(b,t) m_(b,t)
  * log p_theta(y_(b,t) | x_(b,<=t))
```

其中 `m_(b,t)` 为 loss mask。Padding、跨文档边界或不参与监督的位置应为 0。Logits shape 是 `[B,T,V]`，labels 与 mask shape 是 `[B,T]`。

Attention mask 与 loss mask 管的不是同一件事：前者决定当前位置能读哪些信息，后者决定哪些预测进入目标。把某个 label 排除出 loss，不会自动阻断后续位置读取它；反过来，禁止跨文档 Attention 也不会自动修正拼接处的 shifted label。Packing 时必须同时验证可见范围、label shift 和有效 token 分母。

若一张卡没有有效 label，而同一步的其他卡有，它对该目标贡献零损失和零计数，仍须参与约定的梯度同步，不能自行跳步。只有本次更新中该目标的**全局**有效计数为零，才没有可求的 token 均值；按共同策略处理该目标，不据此跳过其他有监督信号的目标。[第36章](36-distributed-training.md)解释为什么要跨 rank 和累积步对齐分母。

对单个有效位置，把负对数概率展开，梯度的来源就清楚了：

```text
loss = -z_y + log(sum_j exp(z_j))
d loss / d z_j = p_j - 1[j=y]
d L / d theta
= sum_(b,t) [m_(b,t) / sum m] * J_(z_(b,t),theta)^T
  * (p_(b,t) - one_hot(y_(b,t)))
```

`J` 是 logits 对参数的 Jacobian，实践中由反向传播计算它与向量的乘积，不显式物化完整矩阵。Target 的 logit 梯度为负，其余为正；共享参数却同时影响许多 logits 和 contexts，所以一个位置希望提高的概率，可能与另一个位置的要求冲突。训练形成的是在这些约束之间反复折中的计算，而不是给事实分配一个独立可写槽位。

## 一个 token loss 小例子

假设某个位置有三个候选 token：

```text
z = [2,1,0]
softmax(z) ~= [0.665,0.245,0.090]
```

若正确 target 是 token 1：

```text
loss = -log(0.245) ~= 1.407
```

若参数更新后概率变成：

```text
p = [0.25,0.65,0.10]
loss = -log(0.65) ~= 0.431
```

Loss 下降表示模型对这个 target 分配了更高条件概率。它没有说明生成时一定选中该 token，因为 Sampling 仍可能选择其他候选，也没有说明整段回答事实正确。

在第一个分布中，零起始编号的 target 1 给出 logit 梯度 `[0.665,-0.755,0.090]`。若只把这三个 logits 当独立变量做一次小步梯度下降，第二个会升、其余会降；真正训练时，这个向量还要穿过输出头、各层和共享参数。上面第二个分布只是说明 loss 怎样变化，并不是声称某个 optimizer 一步必然得到它。

不物化整张 logit 表可以降前向显存，但不能顺手把数值很小的非目标项从所有反向路径删掉。对输出分类器而言，单步很小的非目标梯度仍积在许多步骤里；稀有词正例少，直接过滤会让相应行长期缺少更新。在[一份受限预训练对照](https://arxiv.org/html/2411.09009v2#S5.SS3)里，初始实现还受低精度累加影响；保完整分类器梯度并用补偿求和后，所测验证 PPL 回到编译基线附近，不能由微调曲线相近签预训练无差。两侧梯度过滤和累加精度须分别核，结果按频率切片并以同等训练/验证人口比对；更少峰值可以伴更慢的 loss/backward。稀有词、数值或总步时预算不合时，保全梯度与已验精度的融合或原交叉熵路径，不由减少显存批准所有训练任务。<!-- source-family:SF-2024-ARXIV-2411-09009 -->

## Perplexity 能回答什么

若平均 token negative log-likelihood 为 `L`，perplexity 定义为：

```text
PPL = exp(L)
```

它可理解为模型在该数据分布上的平均不确定性尺度。PPL 较低通常表示更好的 token prediction，但比较必须满足：

- 使用相同 tokenizer 与 tokenization。
- 使用相同 Evaluation corpus 和 loss masking。
- 明确是否包含 special tokens、padding 或不同 domains。
- 不把小幅平均差异直接解释成特定能力提升。

不同 tokenizer 会改变 token 粒度，因此跨模型直接比较 PPL 可能没有可比性。PPL 也不能替代事实、代码执行、安全或指令遵循评估。

### Mean Cross-entropy 也会被重尾 Token 支配

平均交叉熵保留了概率模型的标准训练语义，但少量极高损失 token 会主导曲线，使它在某些阶段与下游质量不同步。评估应同时报告 mean、median 或分位数损失，并检验它们与目标任务在当前数据、模型规模和训练阶段的 concordance；median 不是替代目标，而是定位重尾贡献的诊断传感器。收益是减少对单一平均值的误读，代价是指标选择与早停规则更复杂；分布稳定、异常尾部本就重要时，mean CE 仍是正确聚合。当前证据只展示特定训练轨迹中的失配，不能把 median CE 升格为通用质量指标。

<!-- source-family:SF-2026-ARXIV-2605-24667 -->

平均CE还可以按观测gold的排序人口分账：以完整词表中概率严格高于gold的token数分组，记录非空组的样本频率`p`与组内gold概率的几何均值`Q`，令`C=sum(Q)`、`q=Q/C`，同一经验样本就有`CE=H(p)+KL(p||q)-log(C)`。[这条受限分解](https://arxiv.org/html/2510.04067v1#S3)把排序人口与组内概率读出拆开，但不是训练算法或质量证书：所有gold都排首与都排第二，rank人口的熵都可为零，准确率却可分别为一与零；`C`也可大于一，三个分量不是非负质量份额。顺序不变的邻域中，rank直方图是分段常数，不能直接把其熵当可微loss替换CE。比较checkpoint时应共同冻结语料、tokenizer/词表、空组与ties规则、概率来源及截尾处理；正温度可保严格顺序，却改变概率，top-k/top-p还可能改变gold支持。全部logits/rank统计、拟合选择和独立持出验证均付费，小范围无offset拟合更好不证明唯一缩放原因或更大规模必失效。分解、外推或任务质量未闭时，保原CE/分位诊断、带适用域的scaling fit与直接能力回归，不由更低rank熵签发准确率、校准或新的compute-optimal配置。<!-- source-family:SF-2025-ARXIV-2510-04067 -->

即使固定任务族，也不应把所有行为当成同一条学习曲线。可在多个checkpoint上，对相同结构的前缀读取下一token分布，分别比较词项之间的类内差异和预定义类别之间的差异，检查类别共性与个体细节是同时形成、先后形成，还是仅由表面提示区分。[受限GPT-2轨迹](https://arxiv.org/html/2603.17475v1)中，部分词类共性先于词项细节出现，另一些同时出现，关系结构又分词类起步；替换固定embedding verb还消除了一个早期假信号。因此分布开始不同不等于正确抽象已经形成，观察顺序也不证明某层机制因果或人类学习过程。更多checkpoint、分布读出、构题与统计增加存储和评价费用；频率、前缀或词形支持不稳时，保留aggregate loss与独立任务基线，重做有界配对，而不从局部英语小模型宣布普遍能力阶段或据此设统一训练课程。<!-- source-family:SF-2026-ARXIV-2603-17475 -->

同一固定训练流中的规则表现也不必单调保留：可在每个 checkpoint 同时测线索与表面默认一致、以及两者冲突的成对题，避免把整种构造失效和特定规则不再主导混为一谈。[受限小模型对照](https://arxiv.org/html/2606.26050v1#S4)中，把部分支持 token 翻成反例，在总 token 数不变时可逐步压低冲突题表现；这同时减少正支持并增加反证，不是纯粹少看数据，也须剔除损伤无关 control 的干预格。反向在另一语料补入 disjoint cue/frame 的支持，即使增加剂量或提前注入，也未在所测窗口恢复持久表现；它要求跨线索迁移，不是对原干预或已训练权重执行严格逆操作，更不证明规则不可恢复。输出 margin 的符号或少数可读 head 只定位受测读出，不能单独裁定内部知识已擦除。语料/反证计数、probe阈值、一致与冲突题、完整中间checkpoint及注入时序都须冻结，所有改数、训练seed、保存和独立能力回归计费；局部合成规则/小尺度不授普遍频率生存定律。保留原数据、旧checkpoint与更宽能力回归，不以总体loss、最终一次得分或补证数量签发稳定持有和必然修复。

<!-- source-family:SF-2026-ARXIV-2606-26050 -->

观测到阶段之外，还可以在受限构造中分解它怎样形成：固定action-only value、单头fixed-lag检索与显式state-update矩阵，令A表示对正确固定lag动作的Attention质量、R/S分别量正确/其它更新规则的对齐；在mean-field closure下，早期近均匀读取使R/S混合生长，R−S增大再推动A专化，而A又让正确R更快生长。[这一受限共学模型](https://arxiv.org/html/2606.18164v1#S4)把检索与logic互促连起来，不只是给两个模块贴阶段标签；但closure、position交换性/平均overlap与特殊state接口不是标准Transformer默认拥有的精确动力学。最终rollout还要区分teacher-forced局部正确率ρ与错误状态后的恢复率b：固定这些近似时有p(t+1)=p(t)ρ+[1−p(t)]b，令b≈(1−ρ)/(N−1)才得到跨L步的指数项，平滑局部变化也可形成最终准确率陡升，而不是突然新增一个module。实际logit相关、非Gaussian和variance增长会移位预测，不能把独立近似或恒定variance签成精确emergence时刻/全链无错。构题/中间态标签、所有训练/seed、orderparameter/ODE与自由rollout均计费；接口或近似不合时，保逐checkpoint的局部与整链测试、原模型及独立干预，不由局部拟合批准LLM统一课程或提前停止训练。<!-- source-family:SF-2026-ARXIV-2606-18164 -->

能力何时“出现”还取决于测量阈值，而不只是checkpoint顺序。应在固定任务人口与模型版本下，同时保存准确率阈值、未出现项及组合/组成任务的反序，不能由固定80%的跨模型相关推出因果先修课程。一条[受限轨迹预测分支](https://arxiv.org/html/2604.08510v1)用正确样本的function-vector相似度预测持出任务的smoothed曲线；持出的是已测曲线，不是完全不知道目标任务，其表示仍依赖目标正确样本与所选head/hidden-state读出。相对任务最佳准确率的阈值会改变一致性，组合也有倒序，因此这个sensor只能补充aggregate loss与独立任务观测，不能直接决定数据课程。Checkpoint、标注/正确样本、表示抽取与模型内选择都付费；目标缺少可靠样本、阈值或任务人口漂移、预测失准时，保留直接小规模评价、原mixture及既有loss/行为基线，不把representation邻近签发尚未测能力。<!-- source-family:SF-2026-ARXIV-2604-08510 -->

训练曲线的停滞还要与初始化和辅助数据的作用分开：在有明确生成规则的序列族里，较小尺度的checkpoint可为更大尺度提供起点，少量小尺度样本也可在联合训练中改变优化路径；后者不要求模型已经在辅助任务上达到高准确率。因此“先易后难”不能一概解释为必须先完整掌握易题，更不能把某份随机初始化在固定步数内失败当作表达力不足或永远不可学。预训练迁移哪些参数、扩词表怎样初始化、混比和衰减、目标步数与全链预算应分别保存。

[PCG序列的受限实验](https://arxiv.org/html/2510.26792v1#S5)提供这种优化反侧；测试保留未见生成参数，却仍给真实前缀，不等自由运行和实用大状态随机数预测。达到90%所需context与更低相对阈值可呈不同缩放，表示聚类和单头消融也不证明唯一算法或初始化收益的完整因果。数据生成、预训链/全部目标训练、混比搜索、长context与词表费用均计入；尺度、任务质量或净预算失配时，保普通随机初始化/固定mixture与独立行为测试，不由有限曲线宣布普遍课程必需、精确复杂度或安全攻击能力。<!-- source-family:SF-2025-ARXIV-2510-26792 -->

即使任务准确率已经平台化，内部完成任务的路径仍可能继续变化。可在选定checkpoint的同一层上训练共享稀疏crosscoder，用各停点独立的编码/重建映射对齐待比较features，再把decoder权重强度与特定正确/错误续写上的干预敏感性分开记录；[受限语法轨迹对照](https://arxiv.org/html/2509.05291v1#S4)由此观察到部分任务相关features继续迁移，不证明知识沿唯一坐标出现/消失或所有模型遵循同一阶段。相对归因是所选任务、停点、字典和归因近似下的份额，取绝对值会丢方向，份额提高不等绝对作用变强；应同时保原作用量、零信号和重建误差，并用独立实际消融/行为检查，而不让近似积分梯度自行签因果。多checkpoint的activation、字典训练、归因反传与人工解释均付费，中层小模型/单token任务及字典seed不代完整预训练重复。重建失配、任务人口或净预算不支持时，保直接任务评价、原loss与有限停点比较，不由准确率平台或一个可读feature批准收敛、统一课程或停止训练。

<!-- source-family:SF-2025-ARXIV-2509-05291 -->

同一离散音频模型内，也应把 token 人口与任务族拆开。固定总 token/FLOP 后加入更多 acoustic codebooks，会改变相同预算能覆盖的音频时长；再交错 transcript，又改变可学的跨模态读写接口，不能把它们当作语义容量免费扩展。[必要对照与缩放反侧](https://arxiv.org/html/2602.16687v1)在固定 Mimi rate、English mixture 与受测规模下观察到 acoustic 任务获益而部分 semantic 任务退步；all-token NLL 与 ASR/TTS 相关，不表示所有语义任务同步改善，较大规模还出现任务分化或饱和。由这类 NLL 拟合出的 data/model loss-optimum，只约束该 codec、token composition、数据与预算区间，不是通用音频指数，更不等于部署最优；推理成本可让较小模型的 overtraining 更合理。训练 owner 应保存 codebook/rate、各类 token 的暴露与重复、NLL mask，并联合检查语义、声学、跨模态质量和完整成本；tokenizer、数据或 warm-start 条件变化时重新验收，保留 semantic-only、独立任务路径或已验证的 text-first backbone，而不凭一个总 loss 选择统一模型。<!-- source-family:SF-2026-ARXIV-2602-16687 -->

相同事实集合的顺序也可能改变模型以后更新知识的代价，而不只改变本轮loss。对带版本或时间的同一entity记录，随机混合使模型需要区分多期值；按entity内顺序连续呈现则可形成偏向最近值的specialist，学新值较快却会损伤旧期知识。一条[有限数据组织分支](https://arxiv.org/html/2610.13835v1#S3)把旧历史shuffle、近窗口按entity排序，再分别检查dated/undatedquery、overwrite/inject更新和其他事实retention；它不要求全语料按全局年月排序，也不把更快适配当无遗忘。作者的step-law把初始log-probability gap、gradient和拟合常数联系起来，只是所测optimizer/adapter轨迹的近似，成功阈值更不等全部自由生成正确。重排、额外continued pretraining、梯度测量与后续更新共同计价，少update steps不能直接称生命周期省算力。时序不可靠、历史与当前质量或总预算回归时，保留全shuffle、可信replay和原更新器，不因较新数据而静默抹去旧知识。<!-- source-family:SF-2026-ARXIV-2610-13835 -->

## 目标扩展与训练计算路径

基础目标已经给出明确的概率语义。增加目标时先问改变了哪项约束：可见的条件、被预测的位置与事件，还是这些位置的权重和梯度路径。前两项改变“要求模型学会什么”，后一项改变“哪些信号更容易推动更新”；单纯增加 labels、teacher 或训练时计算，不能直接推出更强能力或更低总成本。

如果压力来自词表投影，先区分**重新组织同一个损失的计算**与**更换训练目标**。设一张卡有 `K` 个监督位置（不是 `K` 个不同词），隐藏宽度为 `d`，词表有 `V` 个词。全词表交叉熵要为每个位置打 `V` 个分，投影工作量约为 `O(KVd)`；[一种批内对比目标](https://arxiv.org/html/2309.08351v1#S3)让输出与正确 token 的输入 embedding 匹配，并在这张卡的 `K` 个目标位置内比较，点积工作量变为 `O(K²d)`。只有当 `K<V`，这个工作量比较才有下降空间；它不保证整步提速，也不再优化原来的全词表概率。训练时不做词表投影，不等于部署不需要 token 读出：论文的因果模型直接用输入 embedding 的转置读出表现较差，另对模型及词表预测头做了微调。应把批内负例、读出适配和下游生成质量都纳入成本和验收，不能用预训练显存差直接批准端到端变更。 <!-- source-family:SF-2023-ARXIV-2309-08351 -->

当同一因果主干还要监督若干未来位置时，新增预测头首先改变的是词表级中间量的驻留。若各预测头只依赖共享主干的隐状态，可在主干前向后依次执行一个头的前向和反向，释放该头的词表 logits 及临时梯度，累加共享输出投影的参数梯度与主干接口梯度，最后再用合计梯度反传主干。[独立预测头的执行对照](https://arxiv.org/html/2404.19737v1#S2)中，按单位置计，这部分驻留从约 `O(nV+d)` 降为 `O(V+d)`，其中 `n` 是预测头数、`V` 是词表大小、`d` 是隐状态宽度。参数、主干激活和分片通信仍另计。附录 C 表 S5 的 0.3B 四头配置耗时为单头的 1.22 倍，原实现损失了部分 FSDP 层权重通信与计算重叠。应以相同训练预算分别核对峰值显存、通信重叠和目标任务质量，质量或总成本回归时可保留普通 next-token 目标或经验证的融合执行。

<!-- source-family:SF-2024-ARXIV-2404-19737 -->

同一参数还可在训练时轮换两份条件分布：完整输入配causal mask作NTP，部分遮蔽输入配双向attention作masked next-token prediction，两者都让位置i预测i+1，但loss只落在各自允许的target上。[Dual language modeling的受限分支](https://arxiv.org/html/2512.14549v1#S3)按GPU分配目标以保持每卡静态计算图，目标比例仍与遮蔽采样、有效token及loss归一一起决定真实更新预算，不是共享架构就两种生成语义相同。原文以Uniform(0,1)的裸倒数期望等于2解释AR加倍，该等式发散，不能作为严格平衡或NELBO证明；当前离散实现的至少一个mask、有限weight与有效label归约只支持其自身协议，不回证旧等式。应分别冻结mode/attention、输入与shifted target mask、采样/权重和rank配比，验两模式真实任务与原质量；bidirectional semi-AR PLL也不是精确likelihood或实际sampler生成质量。全部双目标训练、比例/重复率搜索、PLL多前向与独立生成回归均计费；支持、目标尺度或净质量失配时，保单一NTP/已验masked目标与明确归一，不由同权重、经验最优比例或较好选择题分数批准任意模式互换、规模无关最优和免费能力。<!-- source-family:SF-2025-ARXIV-2512-14549 -->

文档metadata还可以作为条件或预测目标进入同一序列，但位置变化必须连同loss权限一起比较：前置metadata只给后文提供条件、自己不受监督，后置metadata若仍被预测，就新增了“从正文恢复metadata”的目标，不是同一loss只换排版。[受限预训练对照](https://arxiv.org/html/2511.21613v1#S3)中这两种读口对粗细标签的收益不同，组合标签也不必叠加；文档对前置固定token的attention可携带文档信息，不表示那些token预先读到未来。应保存metadata来源/teacher、前后位置、训练mask与报告mask、packing/截断及测试模板，分别验正文质量、标签预测和独立下游任务。外部打标、重复metadata占用的context、完整训练与选配置均计费，较少训练token达到局部成绩不等总墙钟或FLOP同比下降；标签、目标或原任务回归失配时保普通正文NTP、可信较少metadata与独立验收，不由attention sink或前后位置差额批准唯一内在机制和普遍数据效率。<!-- source-family:SF-2025-ARXIV-2511-21613 -->

标签不完整时，改变监督还可以是放宽允许的对齐路径，而非把每个观测token都当正确target：在声学时间与转写位置的训练图中，为跳过错误词和吸收缺失转写的声学片段加入带惩罚的旁路，再对允许路径累计训练目标。[一条弱监督transducer分支](https://arxiv.org/html/2511.04035v1#S3)以nonblank平均概率表示未知词，但多个路径会带来不同decoder历史；采用只看最近词并合并未知/原词状态的近似，不能继承任意AR decoder的精确边际化。旁路与penalty决定放弃哪份标签约束，也可能吸收本该学的信号，须同时验干净转写、各类合成噪声与真实噪声人口。作者的高噪声比是LibriSpeech合成条件，工业数据约10%估计噪声且有accent反退；部分评价还使用预训声学feature，不等全流程从零或通用无噪声依赖。图构建/路径求和、feature提取、penalty搜索及完整质量回归都付费；历史近似、噪声支持或净质量失配时，保可信标签、原transducer/CTC与较窄弱标签路径，不由更多可走路径批准正确转写或部署SLO。

<!-- source-family:SF-2025-ARXIV-2511-04035 -->

普通NTP让每个有效位置都学习原GT，却不区分难拟合的事实续写与可接受的措辞变化。一条受限委派分支以事实标注proxy和当前高loss提出候选位置，把这些位置的训练target改成CALL；其余位置仍学原GT，但在排除CALL后重归一化的分布上计算loss。它改变的是模型学习“自己续写还是请求续填”的目标，不是从高loss直接认证事实错误，也不是证明参数删除了事实知识。训练中的CALL配额与部署时的调用预算是两个验收对象，[pilot对照](https://arxiv.org/html/2602.12005v1)的15%训练target与22%部署budget不能合并为固定线上调用率；cascade返回也可能错误或跨越不同tokenizer的多token边界。Proxy标注、cascade生成、真实结果核验及所有forward都须计费，匹配GT-gradient token数不等于匹配总训练计算；Ignore/Ignorefacts屏蔽目标的对照在匹配forward步数时可失去原训练收益，因此不能把等GT-gradient预算的差额全归因于事实委派。Proxy失配、漏CALL、委派质量或净成本退步时，降低/关闭委派目标，保留普通NTP与独立质量验收，不以局部FactScore或loss代替事实真值。<!-- source-family:SF-2026-ARXIV-2602-12005 -->

### 预测方向与知识可访问方向并不相同

标准NTP沿文本顺序预测，目标明确且可以直接学习语言分布；但训练过“来源实体A对应目标B”，不等于参数在“已知B，查询A”时受到同等约束。问题不是Attention看过哪些token，而是**哪些未知量曾成为需要从其余信息预测的target**。一个有条件的替代分支让来源实体也进入重建目标：MLM直接预测被遮蔽位置，Decoder-only则可把遮蔽文本放入prefix，再对完整续文做NTP。这样改变监督可访问的信息与loss支持，不是仅把causal mask删除。

在[方向检索的受控消融](https://arxiv.org/html/2604.04943v1)中，始终不把来源实体设为预测目标时，反向检索失败；允许来源预测后改善，但MLM还需要相应的其他遮蔽条件。这只证明该来源预测消融可定义的所测关系任务中的目标依赖，不是所有语言知识的必要充分条件。BERT与Gemma、base与instruct的比较也不完全控制模型身份。改善反向答案并不证明形成了方向无关的统一概念：距离和线性probe支持两方向分别索引的解释，却不能排除系统性非线性关系。

重建分支增加样本格式、遮蔽策略和额外训练，可能改变自然语言统计；原NTP在顺序建模和所需查询方向已充分覆盖时仍合理。训练验收应分开“行为能否访问”和“表示是否共享”，不由反向准确率直接宣布知识无损内化。第29章会进一步说明：指令demonstration也通过样本结构与loss mask改变哪些行为得到监督。<!-- source-family:SF-2026-ARXIV-2604-04943 -->

需要双向文本表示时，预训练目标也不必从头到尾不变：一条[受限条件分支](https://arxiv.org/html/2507.00994v1)先用因果next-token学习，再切换成双向掩码重建，最后以任务监督适配encoder。它同时改变可见性和受到预测的target集合，不能只删除causal mask就继承原表示资格，也不由下游encoder分数认证原生成能力保持。应分别绑定目标顺序、mask比例、样本/token支持、切换checkpoint与学习率状态：尚未衰减的预训练中途切换，和从已收敛/衰减资产继续训练，不是相同起点。相同步数或输入token预算不等监督位置、训练费用和下游搜索成本；局部收益仍伴随任务、比例与checkpoint条件下的反退。目标或消费者失配、原任务回归或总费用不合算时，保留原MLM-only、因果训练与较简单任务适配，在同人口下分别验表示、生成及完整训练预算，不把一种局部最优比例推广成通用课程。
<!-- source-family:SF-2025-ARXIV-2507-00994 -->

形成多步推理时，还可以把预算分给不同学习阶段，而不只在同一预训练目标上延长步数：先在合成依赖图上学习有限操作长度，再用显式过程trace作中间训练、用能力边缘任务进行RL，分别测更长依赖的成功支持和有限采样收益。[一项受限阶段训练对照](https://arxiv.org/html/2512.07783v1)把已存在的低概率解与后续放大分开，pass128增加不证明原来完全没有正确解，也不证明学会全新通用算法。Goldtrace解析允许额外节点，不自动验内部推理faithfulness；trace格式/词表、DAG与难度人口、阶段checkpoint、RL采样和所有输入输出tokens须共同保存。只对齐RLstep数或主表较小预算会改变比较，更多预算的完整RL也可更强，不能把局部“中间阶段更省”写成总是必要/最优。全部合成与trace、预训练/中间训练、成功失败rollout与独立更长图/旧能力回归均费；任务支持、trace或净预算不合时，保普通预训练、可信SFT/较窄课程与同费完整RL基线，不由阶段名称、更多思考tokens或合成外推批准自然任务通用推理和全链低费。

<!-- source-family:SF-2025-ARXIV-2512-07783 -->

遮蔽率相同也不意味着每个token得到相同监督：可以先按语料频率为token排序，再在当前序列内调整各位置的mask概率，并把平均概率拉回同一目标。一条[受限频率遮蔽分支](https://arxiv.org/html/2509.05056v1)用这种方式改变稀有词的预测曝光，而不是增加输入token；但按token身份改变前向破坏过程后，原diffusion目标的hazard与loss权重仍须重新核验，仅保持平均mask比例不能认证同一NELBO。频率也不是真实语义重要性，普通MLM伪似然的局部收益不代表完整去噪生成质量，部分任务仍会反退。应共同保存频率语料、tokenizer、位置概率、time schedule、loss权重与评价backend，统计、训练和下游适配全部计费，相同epoch或平均mask率不等相同有效监督与总计算。低频支持、目标推导或独立生成/任务回归失配时，保留uniform MLM、原已验证MDLM目标与普通训练，不由较低局部伪似然或单项语法收益推成普遍数据效率。
<!-- source-family:SF-2025-ARXIV-2509-05056 -->

中段补全（Fill-in-the-Middle，FIM）不一定要把因果注意力改成双向。以 `return s.[空缺]()` 为例，设前缀 `P = return s.`、后缀 `S = ()`、缺失中段 `M = strip`。一种[基础做法](https://arxiv.org/html/2207.14255v1#S3)是在一部分训练样本中用边界标记把原顺序 `[P][M][S]` 改成 `[P][S][M]`。省略标记，普通顺序分解为 `p(P) p(M | P) p(S | P,M)`，重排后是 `p(P) p(S | P) p(M | P,S)`。模型仍按实际输入顺序作 next-token prediction，只是生成中段时前后缀都已在历史里。推理只生成缺段不意味着训练时只算缺段损失。若 packing 把前后缀与中段拆到不同训练窗口，名义 FIM 比例不等于有效条件覆盖；应分开验证中段补全和普通续写，不能用一个 perplexity 或榜分覆盖两者。[2023 年 Code Llama 首发](https://about.fb.com/news/2023/08/code-llama-ai-for-coding/)是采用实例，不是该重排方法的首发。<!-- source-family:SF-2022-ARXIV-2207-14255 -->

掩码的选择还可以以可推断的程序单元为条件，而不只按token频率或随机span抽样。[一条受限function-aware FIM分支](https://arxiv.org/html/2607.12463v1#S2)先从AST提call与同class的sibling关系，以代码复杂度和周围caller/callee、signature/doc等线索共同打分，偏向既非机械复制、又能从剩余上下文恢复的目标；这些是手工proxy，不是实际互信息或可学性证书。联合遮蔽相连函数时须按joint mask重新计算可见支持，否则被一同隐藏的函数会为彼此虚增inferability。Rationale与候选body可以由只见maskedfile的teacher生成，原body仅供另一次过滤，不进入该target；同family过滤仍非独立功能验证。固定target数的局部对照区分目标选择、CoT来源与mask粒度，但不自动匹配token或完整mid/posttraining费用，额外训练后再做同一agentic适配的收益也不是FIM-only已获Agent能力。静态解析、teacher/filter、全部训练与更长交互回归都付费；Python模块化、上下文支持或原指令能力不合时，保随机/单函数FIM、普通NTP与原posttraining，并以外部tests验最终能力，不由结构评分或更长推理批准正确、普遍迁移和免费训练。<!-- source-family:SF-2026-ARXIV-2607-12463 -->

### Future-token 辅助目标改变的是学习路径，不只是标签数量

NTP在每一步都提供明确的局部监督，适合顺序语言建模；但模型能表达某条计算路径，不等于当前loss的梯度能把它学出来。若一个中间答案必须结合后续路径的信息，而teacher-forced前缀又提供容易拟合的局部线索，模型可能优先学习局部续写。一个替代分支从同一真实prefix并行预测多个未来token，让辅助loss约束共享表示；推理仍可只用下一token头。它与顺序串联的MTP模块、以及推理期的speculative验证是不同设计，不能把训练辅助目标的收益直接记为推理加速。

Future head的监督还可在表示梯度与输出head更新之间分路，而不总为每个位置显式物化一份soft target logits。[SoftMTP的受限构造](https://arxiv.org/html/2610.38331v1#S4)把future-token预测与对应后续NTP teacher配对，在共享线性head等条件下，用stop-gradient路由在表示处恢复相应显式KL的梯度，输出head仍按hard CE更新；这不是整个模型与显式KL优化完全等价。各head有效target数量与lossweight归一化必须一致，sequence分片边界仍需交换信息，不因序列并行就零通信。167M–1.2B/同31.5B tokens的有限Muon训练中，小scale可输NTP，个别任务显式KL更好，平均优势不能替每项质量。Shared head、额外模块、梯度路由、边界通信及全训练/回归均付费；H200大microbatch吞吐与matched-memory条件不同，不由一行修改批准生命周期免费。共享/归一化条件、任务或净费用不合时保原NTP、hard MTP或显式KL，并分别验representation、head与最终行为。<!-- source-family:SF-2026-ARXIV-2610-38331 -->

未来监督也可以先压成一个目标，而不为每个未来位置增加头：从当前prefix预测未来窗口的multi-hot词袋，或拟合独立反向语言模型对真实后缀的表示，再与原NTP共同训练。部署仍只读取prefix，不获得真实未来；词袋丢掉次序，反向teacher则引入额外训练与前向成本，单辅助头不能代表总预算更低。[FSP的受限对照](https://arxiv.org/html/2510.14751v1#S4)按相同语料比较，却不把teacher成本计入等算力条件，而且模型规模、任务与pass@k改变排序。因而应分别验收摘要目标、主头质量和完整训练成本；需要精确局部依赖、teacher不可靠或辅助目标竞争时，普通NTP与短程future-token头仍合理，不能由摘要预测收益批准长程规划或推理加速。

<!-- source-family:SF-2025-ARXIV-2510-14751 -->

辅助目标也可以预测同一模型未来的hidden state，而不把后缀压成词袋或另训反向teacher：在当前状态与真实下一token的embedding上运行小predictor，拟合停止梯度的后续真实hidden，并通过冻结的输出head约束预测后的token分布。[Next-Lat的受限分支](https://arxiv.org/html/2511.05963v1#S3)同时保留普通CE；target停止梯度不是整个encoder冻结，head参数冻结也不自动截断对输入状态的梯度。部署丢掉辅助predictor、仍用原AR主路，所以不能把训练中状态更一致写成RNN化、KV压缩或少做forward。若所有未来条件分布与状态转移都被精确保存，才能作相应充分状态解释；有限SmoothL1/KL、低rank或邻近状态一致不保证这组条件，也不认证最小记忆和优化可达。有限路径任务的合法转移、独立任务正确率与状态诊断应分验，常量错误状态也可很一致。全部teacher-forced主路、各预测跨度/辅助head、驻留和训练/选择费均计入；不同跨度实测训练速率并非单调更快，辅助参数移除不等原decoder缓存费用减少。目标、数值接口或独立质量失配时，保普通NTP、较短跨度与已验future-token目标，不由内部一致或充分性名称批准世界状态真值、全局最小表示和净加速。

<!-- source-family:SF-2025-ARXIV-2511-05963 -->

关键不是“多预测几步必然学会规划”，而是辅助目标是否打开了原先难以形成的梯度路径。[一个两层受控模型](https://arxiv.org/html/2604.11912v1)把content与position分块，并固定不同读头读取浅层或深层的content块：浅层future-token loss可以绕过尚未训练好的第二层，先让第一层形成指向前驱位置的模式；随后固定第一层，再由第二层做content matching。这解释了一种表达能力与优化可达性分离的情形。但相应gradient-flow结论依赖零初始化、Toeplitz结构、固定读头和分阶段冻结，并非标准Transformer联合训练必然收敛到该回路的证明；attention图像相似也不能替代开放任务上的因果验证。

因此，是否增加future-token监督，应比较原NTP在哪类依赖上受限、辅助目标改变了哪些梯度和标签支持，以及额外head与loss权重消耗多少训练工作。受限图任务中NTP也能随数据或模型规模改善，有限图实例还可能被记忆；Countdown的best-checkpoint选择与SAT的final-checkpoint评价不能混成统一能力保证，额外头的训练也不等于匹配FLOPs。目标依赖已充分学习、未来标签不可靠或辅助任务与部署目标竞争时，保留NTP仍合理。这里得到的是可检验的优化分支，不是用MTP替代全部next-token训练的结论。<!-- source-family:SF-2026-ARXIV-2604-11912 -->

更粗的训练目标也可以暂时替换主头，而不增加future-token辅助头：把连续不重叠s个token的embedding平均成一个输入位置，用同一输出logits对下一bag各出现位置的token取CE平均，随后恢复普通NTP，并保留两阶段的embedding与输出头。它丢掉bag内次序，粗阶段模型不能直接当标准AR生成器；重复词仍按出现计数，也不把训练loss的常数平移当一般零误差证明。[Token Superposition的有限对照](https://arxiv.org/pdf/2605.06546v1)在相同latent序列长度下扩大原始输入，以更多data消费换作者等FLOPs预算内的质量，恢复阶段与数据获取不能省账。同data基线仍可达到更低loss，部分任务反退，重置两端表示的消融只支持接口连续性而非唯一因果解释；较大模型未全量调参或多相同run。应共同选择bag大小、粗阶段比例和完整恢复质量，计入全部数据与搜索费用；data-bound、次序信息重要或恢复失败时，保留原NTP、较短粗阶段或已验辅助目标，不从吞入更多原始token推成免费训练或部署加速。<!-- source-family:SF-2026-ARXIV-2605-06546 -->

固定语料反复训练时，也可只改变每次看到的输入—目标对，而不增加推理 head：输入加随机替换但保留原标签，或重排预测方向，再以一个控制 token 指定所预测的未来偏移；部署关闭增强，恢复普通左到右下一词预测。[受限重复语料对照](https://arxiv.org/html/2606.16246v1#S2)区分了降低最低 held-out loss 与延迟过拟合：较强噪声可能破坏 offset 所依赖的上下文，单项有效不保证组合有效，FIM 的中段补全格式也不自动成为普通文本的更好正则。噪声率、方向、偏移分布、有效标签和部署格式因而应联合验收，而不是把‘更多不同视图’当更多独立数据。有限单规模结果还随 checkpoint 与学习率衰减改变，下游排序不完全跟随 NLL，不能推成通用最优配方或持续训练保证。全部重复训练、增强与组合搜索、checkpoint 续跑及独立能力回归均计费；标签依赖、held-out 支持或净质量失配时，保留普通 NTP、较弱增强与独立停止检查，不因过拟合更晚就批准更久训练。

<!-- source-family:SF-2026-ARXIV-2606-16246 -->

即使next-token目标不变，训练时反复提供同内容的另一语言，也会改变部署所需的条件。可先把文档与译文放在同窗、轮换前后语言，再续以独立抽样文档，让模型适应没有对应译文的普通输入。[1.3B双语受限对照](https://arxiv.org/html/2610.28838v1)中，始终配对并无持续理解优势，先配对后独立训练则兼顾单语预测与跨语上下文使用；逆序在部分理解任务仍更好，两语对不能成为普遍课程。配对、有效tokens、切换checkpoint、optimizer重启与rewarm须共同保存，同token预算不隔离所有schedule效应；翻译/配对、完整续训与两语回归均付费。译文不可靠、单语恢复或净收益不足时，保留原独立mixture及较短配对阶段，不把同窗或局部BLEU改善等同无损语义迁移。<!-- source-family:SF-2026-ARXIV-2610-28838 -->

另一条早期梯度引导分支不增加 future-token 标签，而把已训练小 teacher 的最后层表示作为较大模型早期层的临时辅助目标：按 token 对齐并在需要时投影维度，在 NLL 之外加入负 cosine loss，让其权重随 training steps 衰减至零，再由普通 NTP 继续训练。这里 teacher depth、learner layer 与关闭监督的时间是三个轴，不是“大 teacher 蒸馏小 student”或推理期捷径。[LET exact-v1](https://arxiv.org/html/2602.05393v1)仅支持所测 1.4B/3B/7B、Pile 与 A100 设置；过强辅助权重会退步，teacher 预训练、额外前向与 projector 也要计费，较少收敛 steps 不证明更高 throughput 或总 wall-time 更低。表示相似不是目标能力真值，也不能自动解决 tokenizer/语义错配；引导失配、held-out 退步或成本超过收益时，保留普通 NTP、较低权重或更早关闭监督，旧统一训练路径仍成立。<!-- source-family:SF-2026-ARXIV-2602-05393 -->

辅助目标还可以约束梯度的可读出信息，而不只约束前向表示：在普通语言预测之外，取损失对输入embedding的梯度，经归一化与共享词表头预测输入token，再把重建误差反传回模型。沿这份导数继续训练会涉及梯度的导数，因此它不是免费增加一个前向分类头，也不是把输出字符串倒序。读出输入究竟是纯梯度，还是含原embedding的更新方向，必须分别保存；后一种接口即使梯度为零也仍可能直接携带token线索。

[逆向语言建模的受限构造](https://arxiv.org/html/2510.01929v1#S3)展示这条辅助监督分支，不证明重构出的前缀就是唯一原输入、真实事实来源或危险行为的因果触发器。小型语言模型中的部分逆向指标改善伴随前向困惑度退步，低攻击token匹配率也不是完整生成的安全保证。辅助权重、输入/遮蔽位置、共享头和逆向搜索起点需与普通前向质量分开验收；二阶反传状态、重复梯度、候选搜索与外部评价均计费。原输入可读性、生成质量或总预算失配时，保留普通NTP、较弱或关闭辅助目标及独立行为核验，不把更容易解释命名成无损、忠实或通用鲁棒。

<!-- source-family:SF-2025-ARXIV-2510-01929 -->

表示参照还可以明确区分clean与corrupted输入，而不只在同一输入上对齐teacher：让冻结anchor看完整序列，更新encoder看masked序列，在普通MLM之外，把每个masked位置拉近clean参照的对应位置，并与同序列其它位置的参照竞争。[一条受限token对比训练分支](https://arxiv.org/html/2509.03939v1)因此规定了正例配对与分母人口，不证明所分开的方向就是独特语义，也不保证无collapse；重复属性或同义token可能被当作竞争项，clean参照见过target更是训练权限，而非部署新观察。局部移除该目标的对照不隔离全部图/融合与训练预算，随机node切分和重构后的component切分又不是跨时间真实泛化；部分precision/recall仍退步。须共同保存anchor、mask/位置、tokenization、temperature和负例集合，完整clean/student前向、MLM/对比训练、下游消费者与独立任务回归全部计费；重复负例、参照或净质量失配时，保留普通MLM、较弱辅助与独立下游监督，不由更分散的表示或领域平均分批准真实语义、金融安全或免费迁移。
<!-- source-family:SF-2025-ARXIV-2509-03939 -->

辅助正例也可由当前batch的表示几何临时构造，而不总取另一时刻或外部teacher：把本批文本表示中心化，按累计方差选择PCA子空间并重建另一份文本view，再让原view与重建view分别参加image–text对比目标。[HiMo-CLIP的受限分支](https://arxiv.org/html/2511.06653v1#S3)把训练参照与batch组成绑定，部署则丢掉这份分解和辅助loss，仍由原双encoder读出；不能把训练的batch依赖写成线上持续语义过滤。较高方差方向不必是更高级语义，重建view也不是人写的部分描述，两份InfoNCE相加不直接施加“完整描述比部分描述更匹配”的次序约束。应共同保存batch/均值、rank政策、重复奇值/零方差规则、原/辅助view与实际保留的组件，再以独立真实图文、长短描述和严格次序测量验收；趋势相关高也不等每一级都单调。全部PCA/SVD、batch驻留/通信、两份loss、长caption监督和独立短长/词序回归均付费；投影支持、排序或净质量失配时，保普通contrastive、较弱辅助与原双encoder，不由高variance、较低loss或部署无新模块批准真实语义层、严格单调与免费泛化。

<!-- source-family:SF-2025-ARXIV-2511-06653 -->

没有严格的同一时刻clean-corrupted配对时，训练参照也可按来源身份、时间邻近和质量代理选择，但这已经改变正例的含义。一条[受限信号预训练分支](https://arxiv.org/html/2509.06516v1)把同一subject近时且不同质量档的两段配对，较高SQI片段交给EMA teacher、较低片段交给student，以feature维软分布蒸馏；另从student表示预测高质量那一段的DFT幅度与相位。近时同人不等同一真实状态，质量排序也不是无噪或异常真值；把另一片段设为target可能同时压掉真实时间变化，EMA平滑参数不等于对原波形作可靠滤波。两段即使只相差时移，DFT相位也会改变，普通相位差又有周期边界与低幅度不稳定，不能补成已验证的精确相位恢复或无损denoising。应分别绑定原波形/时间戳、质量政策与pair选择、teacher更新和student/频谱head、各target的对齐权限，并把representation蒸馏和跨段谱预测分别验收；原幅度/功率称谓、数值与更新口径未闭，不照录完整recipe。有限对照中相位或幅度单独加入仍有任务退步，规模增大也非所有指标同向，不能把整套训练收益唯一归给质量配对或频谱保真；重叠窗口与同源数据也不自动提供独立subject支持。质量计算/配对、插值重采样、teacher-student双前向与EMA、双谱预测、预训练和下游全量适配及新旧任务回归全部计费；局部分类或回归不授在线抑警、医学用途或完整SLO。质量代理、状态稳定/时间对齐或净任务质量失配时，保同一时刻可信配对、普通自监督/真实任务监督，降低或关闭谱辅助并回读原信号，不让邻时更高SQI替当前真实事件签字。

<!-- source-family:SF-2025-ARXIV-2509-06516 -->

训练读出也可以由输入本身的结构构造，而不调用外部teacher：让局部消息传递基座的全部节点表示进入全图训练头，预测低频谱子空间，并以正交化、谱残差与能量目标共同约束，再换下游头微调。[一个受限图预训练分支](https://arxiv.org/html/2509.02803v1)说明目标不必追逐某次分解任意选出的符号或重根基，但这份损失不变性不使按序拼接的MLP自动具有节点置换不变性；节点顺序、padding、最大尺寸与Laplacian定义仍是输入合同，训练头的结构可读性也不认证换头后的任务能力。局部对照仍有反退、跨域迁移未验，不能把小图结果推广为任意网络的全局结构保证；结构特征、谱标签、正交化、全图读出、预训练与下游搜索都付费。尺寸、顺序或目标支持失配、独立下游回归或总费用不合时，保留逐节点读出、已有结构编码与原预训练，不由较低谱损失批准部署复用或省略真实任务验收。
<!-- source-family:SF-2025-ARXIV-2509-02803 -->

一个序列的逐位置预测目标，不一定会优先保存下游需要的整体频率。对词汇很小、时间窗口明确的事件流，可以给共享编码器另接整段经验分布目标，同时保留逐步或带时标的局部预测。[受限预训练对照](https://arxiv.org/html/2512.16581v1#S3.SS2)估计归一比例而非绝对计数，同一比例也可对应完全不同的顺序；混合目标的组成须按数据、架构和消费任务重新验。单独统计目标在某些组近乎不改下游分数，不能从混合较好认定任一损失必不可少。保存窗口、类别、实际损失与独立未来标签，并计多视预测、预训练和回归全费。需要精确次序、稀有事件或绝对量时保原序列目标和直接统计，不由局部排序指标批准通用序列能力。<!-- source-family:SF-2025-ARXIV-2512-16581 -->

未来序列也可以成为 rollout 的辅助目标，而不只增加并行预测头：先对真实序列做 teacher-forced 前向，在分块后的候选位置按平滑 entropy 抽取 prefix，再让当前 policy 续写短序列，将续文 hidden states 与同一 policy 在真实后缀上的 states 做 cosine 比较。这里的参照是模型自身的表示代理，不是外部 teacher 或独立语义真值；同一真实序列里不同 prefix 的 rewards 归一化成一组，也不等于同 prompt 的多次独立 completion。该分支保留完整序列 NTP，再以 GRPO 更新短 rollout，比较的是目标和采样人口的选择，而非 CE 不会定义序列概率。[有限原始对照](https://arxiv.org/html/2602.16704v1)中更长 continuation 并不单调更好；真实后缀前向、prefix 重算和额外生成都需计费，同步数/文本 token 数不等于等 FLOPs，fast-weight 跨截断 prefix 的高效复用也仍有实现压力。表示代理失配、长 rollout 不稳定或预算不合适时，保留普通 NTP、并行 future-token 头或前述外部 teacher 引导，不能由局部收益宣布获得语义规划保证。<!-- source-family:SF-2026-ARXIV-2602-16704 -->

还有一条不生成 future labels、也不调用 teacher 的表示正则分支：在同一次真实序列 forward 的最后层随机取 `s<r<t`，将两段 hidden displacement 的 `1−cos(h_t−h_r,h_r−h_s)` 加入 NTP。它施加局部方向一致 prior，而不是访问未知的“最优语义轨迹”；BOS/EOS 名称相同也不保证真实 hidden state 满足理论端点条件。[Semantic Tube Prediction v1](https://arxiv.org/html/2602.22617v1)的有限五seed对照支持这种辅助目标，不能继承一般 geodesic、no-collapse 或开放语义正确保证。较少 unique samples 配合更多 epochs 仍可消耗相近 token/steps，表示读取、采样与任务相关 λ 搜索同样付费；不新增推理路径不等总训练免费。语言轨迹不满足局部直线 prior、NTP竞争或 held-out 退步时，降低/关闭正则，保留普通 NTP、future-token 或经验证的 teacher 引导。<!-- source-family:SF-2026-ARXIV-2602-22617 -->

表示归纳偏置还可以同时作用于读取边界与几何：在少数层让已完成segment只经末位carrier向以后传信息，保留当前segment的causal读取；或对相邻token hidden差分加平方惩罚，联合控制尺度与粗糙度。前者只限制选定层，不使全模型只依赖carrier；后者降低谱残差也不代表学得唯一概念。[BBC/CC的有限对照](https://arxiv.org/html/2611.23197v1#S6)中早层边界/晚层正则的偏好是小模型经验，带multiplicity correction、固定query和有界敏感度的近似界也不直接认证原BBC mask或任意RoPE网络。

比较辅助目标之前，还须先核原NTP的loss支持：若PAD与EOS共享id，按PAD token值整体mask会顺带删去终止监督，使目标间收益混入基线实现差异。该研究对STP/LLM-JEPA的具名复查报告修正后差距显著缩小；所链[官方commit](https://github.com/galilai-group/llm-jepa/commit/1c07b44fa2b0408a064be0ffc7816b5281384d7f)实际仅增加opt-in collator，不证明所有默认运行已修复，论文复跑亦非本地复现。BBC/CC另有调层/强度搜索，20B仅single seed且中途会退，adaptive dropout是额外配套；训练、正则/边界与质量回归均计费，监督支持或净收益不合时保留正确mask的普通NTP，不由编码界或较低同分布NLL批准普遍能力与加速。<!-- source-family:SF-2026-ARXIV-2611-23197 -->

表示正则还可沿模型深度定义，而不是只沿 token 序列约束方向：若监督主要从最后 hidden layer 读出，较大转向可能集中在末层；仅惩罚末层角度又可能把转向移到倒二层。一个条件分支把相邻 layers 的 angular change 加权纳入全部层目标，显式选择控制对象与深度权重，而不把角度小等同于语义冗余或训练稳定。[受限 JREG 对照](https://arxiv.org/html/2601.18302v1)支持此控制分支，单任务仍有退步，early-exit实验也不授任意删除层；读取/保存中间状态、额外正则与深度重新调参增加内存和训练费用。权重、层集合、原NTP目标与held-out任务共同验收，几何prior不适配或净成本不值时，降低/关闭正则、保留原训练与真实任务检验，不由layer角度曲线自签表达能力保持。<!-- source-family:SF-2026-ARXIV-2601-18302 -->

几何正则还可约束 activation 的径向尺度，而不只惩罚角度：对 MLP preactivation 或 Pre-LN 子层写回前的 increment 加 (||h||−sqrt(d))²/d，避免直接把累计 residual 当同一对象。[算法任务对照](https://arxiv.org/html/2606.32000v1)在高 norm/local-linear 条件下联系输入二阶矩加权的 weight penalty；半径低于 target 会向外，径向下降分量也不必抵消真实 task 梯度，empirical Fisher 不能当精确 Hessian。P97/50%训练集、MLP/Transformer 五 seed 及 10M 加法三 seed 只支持局部 grokking 观察，不把不同 baseline 的6.3/1.5/2.3倍拼成普遍速度或独特因果。activation/正则、lambda/原 baseline 搜索与独立任务回归均计费；目标或泛化不合时降低/关闭正则，保留原 NTP/weight decay 与真实任务，不以更平曲率批准所有学习更快。<!-- source-family:SF-2026-ARXIV-2606-32000 -->

不等式约束也可以先放到一份辅助函数的输出范围，再让主模型的constraint profile向它回归，而不只惩罚已经违约的位置。[有限容量的神经slack分支](https://arxiv.org/html/2606.13803v1#S3)把辅助输出限制在可行集合，却不对每个输入独立做精确投影：共享函数类使已可行位置仍可能有匹配残差，持续提供锚定梯度，同时给主模型选择了额外的形状与频谱prior。若辅助量逐点精确最优，这条分支便退回普通平方hinge；容量太小会过度限制拟合，太大或不合适的频谱又可令联合训练失稳。辅助函数可行不证明主函数可行，网格上未测得违约更不构成离网格certificate；高维时固定网格变稀，普通penalty在没有竞争data loss时也仍合理。辅助网络、约束导数/网格、联合选参与独立验证全部付费，不能把额外匹配当零成本或普遍安全保证。拟合、容量或约束验收不合时，保留已可用的架构硬约束、普通penalty与独立形式/数值验证，不由一个slack loss批准主模型守约。
<!-- source-family:SF-2026-ARXIV-2606-13803 -->

### 训练目标可以改变记忆压力，但不是纯记忆开关

同样的语料、架构和更新预算也未必产生同样的记忆—泛化关系，objective本身是一项干预。除普通交叉熵外，可用较低训练温度`tau`定义另一项`CE(softmax(z/tau), y)`，再以`alpha`作两项loss的凸组合。这改变训练梯度，不是生成时的Sampling temperature；两种softmax的梯度相加，也通常不等于某个单一温度的交叉熵。

要判断这项干预是否只是提高训练样本回忆，应在同一模型族内固定数据、优化器和步数，分别测已暴露样本、未暴露样本及生成多样性，再用单温度训练对照。[Memory Dial](https://arxiv.org/html/2604.05074v1)的短继续训练给出这种匹配比较：所测已注入样本的准确率增加，部分held-out指标保持稳定，同时输出更相似。它支持“额外记忆压力可成为实验轴”，不支持`alpha=0`没有记忆、提高`alpha`必然不损泛化或已经把记忆从所有能力中完全分离。

该证据限英语为主的模型、449步、三seed及至多两H100的设置，主要协议主动注入少量评估样本；自然序列与其他语言对照也不等于真实大规模预训练。高置信且正确的logit在小`tau`下梯度可能更快趋零，因此不能把作者的梯度直觉概括为所有高置信样本都被放大。新增双目标与参数扫描消耗训练预算，并可能增加逐字泄漏、降低多样性或改变其他任务；泛化/隐私证据不足时保留普通CE。前面的局部loss数值说明概率怎样被奖励，不能替代这里的记忆、泛化与隐私验收。<!-- source-family:SF-2026-ARXIV-2604-05074 -->

### 曝光、目标权重与少样本适配目标

多域训练还须区分“看了多少数据”与“这些标签写入梯度的权重”。改变采样比例会同时改变domain曝光和估计样本数；固定样本流与loss mask、只乘domain loss权重，则改变贡献而不增加该域观测。二者在同一点的shared SGD均值可能匹配，梯度方差与后续轨迹仍可不同，经过非线性optimizer也不再是逐域learning rate的精确替换。[受限曝光—权重对照](https://arxiv.org/pdf/2610.32141v1)据此扩展了已测的知识/数学取舍，但不证明重加权在任意任务和预算上支配重新混合。

一条在线分支在warmup后，以每域未加权CE的EMA给出inverse-square-root系数，再按实际loss-bearing target份额归一，让平均系数保持声明尺度；输入token曝光、mask后份额与加权loss因此分别保存。低loss对应较小梯度噪声的动机只在受限近最优分类模型下成立，用当前平滑loss代替不可知最优loss仍是heuristic；低loss也可能来自对噪声过拟合、重复或任务过易，不能自动认证域价值。未见域、统计更新次序、warmup、optimizer和checkpoint状态共同决定续训语义。有限1.5B对照不提供所有cell的多seed或全模型保证，统计、调参、完整训练和独立新旧能力回归都计费；质量或统计支持不合时保固定loss权重、原数据mixture与持出验收，不让一个自适应系数替代数据覆盖或能力判断。
<!-- source-family:SF-2026-ARXIV-2610-32141 -->

损失系数还可以由受训控制器提出，而不只由预定日程或当前EMA代入固定公式：从student logits与已知训练target提取状态，用有限历史经验训练另一模型预测候选系数下的loss，再让控制器据反馈调节原CE与logit正则。[一份小规模语言模型对照](https://arxiv.org/pdf/2511.05926v1)支持比较这条训练接口，但预测的是已见状态下的loss surrogate，不是真实未来泛化或最优教师；优先保留高loss经验还可能偏向噪声和过期状态。应共同保存训练标签权限、状态/历史窗口、surrogate与controller版本、正则单位及更新时钟，独立保留验证集和原任务读数。原稿未完整给出反馈梯度、交替和归一规则，不据组件名补成通用可执行meta-learning配方；有限PTB的最佳验证PPL下降也未拆开固定L2、memory和控制器的贡献，且训练时间多约31%。状态提取、历史驻留、三套优化与全部训练/选择回归都付费，不能由更快降loss批准净加速。预测、目标尺度或持出质量失配时，保固定CE、显式正则与独立验证，不让闭环自身预测给更新签发泛化保证。<!-- source-family:SF-2025-ARXIV-2511-05926 -->

预训练目标也可以要求“少量support适配后更容易答新query”，而不只让当前next token更可预测。可从无标签语料抽候选词，把含该词的句子遮住目标，构成每类少量support与不重叠query的分类episode；内环只适配小head，外层再用query目标与普通next-token训练交替塑造表示。这样元目标的监督单位是一次有限适配过程，不是额外获得真实人工标签，也不等部署无需新任务适配。

[小模型meta-pretraining对照](https://arxiv.org/html/2508.02189v1)仅在11M至570M decoder和一个NER任务系支持这条替代目标，head-only与全参finetune的收益不能混同；更多容量、较高effective rank与query accuracy也不证明普遍发生能力相变。部分规模的语言PPL与NER仍退，相同6000外步又不等相同FLOPs，内环/episode构造和选点都要计费；附录默认配置不替实际训练配方。候选词/分词、support-query分离、head重置/内外优化与checkpoint须共同保存。原语言能力、episode迁移或净预算失配时，保普通NTP、较弱辅助目标与独立下游适配，不由少步内环或一份相关性批准LLM普遍更快学习与同费增益。

### 更多 Context 可能降低知识写入参数的压力

下一 token 目标只要求利用当前可见信息；当答案能直接从长上下文读取时，模型未必需要把规律内化进 weights。训练系统要区分 context-use 与 parametric internalization，并把数据切分、遮蔽、顺序和目标函数作为共同设计。缩短或打散上下文可能增加内化压力，却会牺牲长程建模与吞吐，不能把“信息更多”直接等同于“参数知识更强”。
<!-- source-family: arxiv:2608.12218v1; semantic-body-binding: context-abundance-parametric-internalization -->

训练目标还可主动把一部分事实交给外部可读存储，而不只要求它们进入参数：[Co-LMLM的受限分支](https://arxiv.org/abs/2607.07707v1)在预训练原文标出事实span，取消这些span及闭标记的直接next-token loss，同时用合成问题与对应prefix的对比监督训练检索表示。生成到开标记时读取该位置hidden作为向量query，取top-1原文span回填后继续解码；这是生成器与检索器联合学习的接口，不等部署外加普通RAG，也不让原文拷贝自动取得真值。模型/标注、向量空间、span与索引必须绑定，后训练后如何维护旧索引仍未闭。135M/360M有限对照保检索时机强制后改善、部分RAG基线更强及库覆盖差异；oracle回填PPL不等实际lookup，TOFU删除后的不显著亦不认证完全遗忘。造数、全部预训/建库与驻留、查询/回填及质量回归均付费，少生成query tokens不是整次检索净速；索引、覆盖或任务失配时，保参数式训练、可核原文RAG与独立事实检验，不从小模型榜单或可删除条目批准全部知识可控。<!-- source-family:SF-2026-ARXIV-2607-07707 -->

也可以让普通 token 序列学会读取外部证据，并保留原文 token 作为预测目标。[QueryLM 的受限做法](https://arxiv.org/html/2611.26809v1#S3)在预训练片段里插入搜索请求和返回证据，只对原文及请求计 next-token loss，返回内容仍进入上下文及算力预算。查询由左文生成，构造语料的离线筛选还能借后续正文；部署时没有这种未来信息。检索器因此可以更换，但检索接口、来源与错误证据会改变效果。作者有同规模同架构、近似预训练 FLOPs 的对照和两侧继续相同 SFT 的配对，但评估会给出触发标记，不能据此证明模型自主决定何时查；闭卷还有反退，外部语料/查询选错仍会传播。工具调用需求低或证据预算不足时，普通预训练或只在后训练学检索依然成立，不能用个别问答增益替代整次训练与推理费用。<!-- source-family:SF-2026-ARXIV-2611-26809 -->

训练时读取外部证据的模块，不一定要随 decoder 一起部署。[InstructRetro 首版](https://arxiv.org/pdf/2310.07713v1#page=9)在继续预训练时用专用 encoder 处理检索到的邻居，实际 SFT 则未启用它。含证据文段的评估也可以关闭这条读入路径，decoder 仍能读 prompt；例如 NQ 和 TriviaQA 的 prompt 仍含 DPR 检索片段，所以这不是闭卷。对同一 InstructRetro 关闭 encoder，Table 3 的 NQ EM 从 38.6 到 38.9，Table 4 的 doc2dial F1 从 35.95 到 35.74，变化小且方向相反。这组开关只回答当前评估是否还要专用 encoder，不单独解释整套训练相对普通 GPT 的差异；继续预训练与 SFT、离线建库、在线检索与 prompt 消费、启用 encoder 的额外推断开销都要分别计费。<!-- source-family:SF-2023-ARXIV-2310-07713 -->

限制参数承担的事实回忆，还可以从输入分布而非新增检索loss开始：在每篇文档内用typed占位符替换named entities，保留局部共现与重复身份；下游训练和推理继续使用同一匿名接口，读出后再恢复原名。[受限KLLM对照](https://arxiv.org/html/2607.12831v1#S2)尝试削弱entity-linked参数回忆，使有上下文的任务更依赖当前证据，但它不是普通推理接口的无损替换，也不证明只有预训一项造成收益。NER漏项、数字/时间、描述性指代与无coreference仍保留事实和偏差，较低闭卷成绩不能签全部知识已删除或隐私安全。参数recall、给定可靠context的读用、缺失/错误context下的表现须分别验；同架构/名义tokens也不能补齐未披露词表与全训练预算。NER、占位身份映射、预训/下游SFT、检索与反匿名化均付费。没有高质量外证、稳定身份或任务质量退步时，保普通参数式模型、原文证据和明确Unknown，不因名为knowledgeless就取消事实核验。<!-- source-family:SF-2026-ARXIV-2607-12831 -->

跨任务继续预训练还可以让参数学习怎样利用一组示例，而不只内化某个任务的固定答案：从不同合成预测任务构造有标签demonstrations与带ID的queries，将完整答案JSON作为普通自回归NLL目标；部署新任务时，权重不再逐表更新，当前示例仍通过context参与预测。[一项受限context-learner训练](https://arxiv.org/html/2509.06806v1)改变的是训练语料的任务条件结构，不是新增分类head、无需训练或把每张表永久写入参数。合成SCM不认证真实因果，RF暖启的一致性门只筛选与GT相合的样本而不替换标签，且任务级门持续存在，故仍须核teacher/easy-example偏差。整个JSON的key、ID、label均受监督，teacher forcing能看见此前正确输出，线上则消费自己的生成；把多个query放一条序列只摊薄共享输入，不证明独立分类、一次forward得全答案或净加速。数值离散化可能碰撞、截尾并丢失关键常数，单数值单token又依tokenizer，不能拿格式压缩代替质量；类别/时间关系超出合成支持、更多demonstrations或MMLU局部回退时，也不授普遍scaling或无遗忘。任务生成与teacher筛选、编码统计、CPT/adapter、长context prefill/自回归输出、所有投票/解析失败和原能力回归均计费；任务结构、类别/数值支持、质量或净预算不合格时，保留原通用checkpoint、可信普通语料/任务监督、较短已验context或专用learner，不让同shot数和输入摊销率替代等总预算验收。

<!-- source-family:SF-2025-ARXIV-2509-06806 -->

继续预训练也可针对输入feature宽度扩展合成任务支持，而不改变每张新表的在线学习接口：从较窄的带标签任务生成相关投影与噪声列，以全参数CPT让同一context learner消费更宽输入，再独立回归原宽度和新宽度任务。[TabPFN-Wide的通用分支](https://arxiv.org/html/2510.06162v1#S3)改变的是先验与训练覆盖，不因列数增加就创造新label信息；投影丢signal或先验失配时仍可退化。关闭feature分组等预处理也是artifact变化，不能只称架构未改就继承旧输入契约；合成梯度与真实validation选checkpoint还应分别记录，不授完全无目标参与或隐私保证。原较宽模型在旧任务亦有反退，attention读数非因果标签。全部任务生成、扩列、CPT、宽context/attention存取、选择与新旧范围回归均付费；支持、接口或净质量不合时，保原checkpoint/feature协议、适当降维或窄域可信训练，不由合成宽先验批准无限维泛化、无遗忘或领域实质效用。

<!-- source-family:SF-2025-ARXIV-2510-06162 -->

反过来，已经擅长context预测的底座，也不自动是一份可独立复用的row embedding producer。可以在TabICL的prediction block之前取row表示，或让TabPFN逐列预测被遮蔽feature、汇聚所得表示，再交给另一个异常检测器或监督读出；此时消费者和原ICL预测不同，原任务的标签/支持权限不能随中间向量一起继承。[受限比较](https://arxiv.org/html/2511.14276v1)中，简单TableVectorizer在异常检测均值较好，TabICL却在部分监督任务较强，不支持“foundation表示总好”或“传统方法总赢”。还要绑定表示可见的表：已核固定实现中，TabPFN/TabICL的train表示只读Xtrain，test表示却以train+test特征作context，outer任务y另交evaluator；TableVectorizer则在Xtrain拟合后分别transform两边。无下游标签不等无test曝光，固定宽度也不证明跨表坐标相同或新增row无需重嵌。Feature预处理、逐列model调用、下游拟合/搜索、表示驻留与重建全部计费；原计时排除部分preprocess/fit而另一方法在计时内逐列fit，不能把Time栏倍率当完整pipeline公平加速。原人口/表文和后版配置亦不拼成唯一总排名。支持人口、读出质量或完整预算失配时，保原ICL预测器、简单编码或可信任务专用表示，以独立目标split验收，不因模型预训过或叫task-agnostic就批准任意迁移、零泄漏与服务SLO。<!-- source-family:SF-2025-ARXIV-2511-14276 -->

输入feature固定，也不要求重建target的粒度始终固定。对连续表格feature，一条[受限预训练分支](https://arxiv.org/html/2606.19827v1#S2)先用较粗的bins作监督，分别监测各feature的重建平台；只有候选中位切分同时减少原值离散程度与当前encoder表示的离散程度时，才将该bin分细，并让有序概率target随之更新。这里encoder既拟合目标，又参与提议下一阶段的目标，不能把embedding可分当独立真实语义或让训练前后的bin编号冒充同一标签。连续feature的有序target与categorical CE仍不同，等feature权重也不等梯度贡献相同；细化须绑定bin边界、target/head revision、平台状态与容量上限，独立验LP及后续微调。受测某dataset根本未触发细化，收益来自有序loss，更多细化或完整配方也非各任务最优；不能从局部均值把自适应split定为必要原因。完整输入表征、候选split/统计、decoder目标维护、监督validation选参及下游训练均付费；粒度、数值尺度或真实质量失配时，保固定bins、原重构或直接监督目标，不由目标越来越细批准通用语义、跨dataset迁移或领域效用。
<!-- source-family:SF-2026-ARXIV-2606-19827 -->

连续信号的重构目标还要区分“未来信息不可见”与“邻近重叠片段仍可插值”。Masked patch reconstruction在局部平滑性本身重要时是合理基线，却可能让模型靠相邻片段完成任务，而不必学习较远的时间变化。一条[受限自监督分支](https://arxiv.org/html/2504.21214v1#S3.SS3)先重构被遮蔽的信号，再把完整未来窗口移出输入，联合预测未来wave、Fourier amplitude与phase；变化的是conditioning支持与训练target，不是证明所有泄漏或shortcut已经消失。时域与频域目标的权重、patch重叠和context/预测长度须共同保存，多目标与第二阶段训练也增加计算和调参费用。有限EEG条件只支持比较这条目标分支，不授分类收益的独立因果或医疗效能；频谱目标、未来标签或预算不合适时，保留masked重构、单目标预测和原有独立下游评价，不从更复杂loss推定更通用表征。
<!-- source-family:SF-2025-ARXIV-2504-21214 -->

互补输入还须与当前梯度支持分开：让两个分支分别读取互斥的可见patch，再从各自未见区域拼成完整重构，可以让一次读出覆盖全图；若一支冻结、仅从上一step复制参数，它的误差项却不因此监督当前可训分支。[CoMA的受限设计](https://arxiv.org/html/2511.05929v1#Sx3)把滞后shadow与adaptive分支并列，完整MSE在互斥输出区可分解，在没有其它可微连接时，shadow部分对当前adaptive参数的梯度为零。跨step换mask可改变累计覆盖，不等每step所有patch均产生同一参数更新，也不能由完整loss或DoubleDQN类比推出稳定性。Mask的二值/互补、实际保留位置、两份checkpoint和copy时钟、stop-gradient及各loss分母须共同保存；插值后的软mask、共享storage或其它连线都需另验，而不是仅按分支名称解释。原有限同backbone对照支持局部迁移收益，但同时换层级模型/patch尺寸后的速度与质量不能全归互补采样，重构更好亦曾伴分类更弱。全部双路前向/驻留、adaptive反向、copy、mask与下游适配均付费；梯度支持、细部或净预算失配时，保普通单分支MAE、已验mask比例与独立下游回归，不由全图可视重构批准dense监督、语义无损和普遍省算。

<!-- source-family:SF-2025-ARXIV-2511-05929 -->

遮蔽位置也可以由先前停点的重建误差决定，而不只在当前step随机或互补抽样：用上一partition训练的模型，对同图五份随机50%mask做重建，按SSIM与L1组合误差聚合patch分数，再遮掉最高的一半供下一阶段学习。[受限选择分支](https://arxiv.org/html/2512.06981v1#S2.SS1)改变了训练target的曝光人口，分数却不是标签难度或真实语义；五次随机并不保证每个patch曾被遮住，聚合也受可见位置和重建噪声影响。Mask因此须绑定提议它的checkpoint、partition顺序、误差窗口/聚合与比例，不能将更高重建loss直接当更好下游。有限小视觉任务存在类别反退，无标签预训还看过下游test图，不能把它称纯inductive迁移；同epoch也没有抵消五次额外前向和逐阶段训练。全部mask制备、排序、重建/下游训练和独立split回归均计费；选择偏向纹理噪声、任务质量或净预算失配时，保随机mask、原checkpoint与独立验证，不由“更难”批准通用稀有类增益或净省算。
<!-- source-family:SF-2025-ARXIV-2512-06981 -->

### 双视图预测还须分别验收可读性与防坍塌

构造两个视图时，先决定希望表示忽略什么。同一句话用两次独立 Dropout，正例约束表示对网络内部扰动保持相近；从同一文档抽取两个片段，正例改为让不完全相同的内容接近。即使片段长度相近，这两种监督也不等价：同文档可能换主题，内容差异也可能恰是下游想保留的信号。[一项对比式文本嵌入实验](https://arxiv.org/html/2508.03453v1#S3.SS1)在作者的多句文档与 MPNet 配方中观察到裁剪的一些优势，不证明任意文档或检索任务都适用。选择时应核正例关系、域内外质量和训练预算；同文档正例不可靠时，同文本扰动仍更保守。<!-- source-family:SF-2025-ARXIV-2508-03453 -->

双视图共享某个因素，使它可以成为自监督预测的依据，却不保证有限训练后的encoder能被既定读出器可靠利用；训练配方还包含predictor容量，而不只是encoder和loss名称。[已知弱共享因子的受控小模型实验](https://arxiv.org/pdf/2610.32562)固定I-JEPA的encoder、mask/target与训练步数，把predictor由width48增到96后改善了该因子的probe可读性；与SimCLR/BYOL的比较还改变mask、pooling和heads，不能把全部排序归于objective。六paired seeds的主probe均支持宽度收益，但另一normalized probe并非六次全胜，且trained表示仍低于untrained/raw-input基线，不能据此断言共享信息已被删除或所有JEPA都应扩大predictor。

因此，选择predictor时应联合保存view共享/独立因素、predictor宽深、目标构造、probe的fit/select/test边界和完整预算；更宽predictor与多probe都增加训练或诊断成本，相同步数不等FLOPs。这里修正的是训练组件选择，[表示可读性与实际使用](../part-01-worldview/05-what-neural-networks-learn.md#工程上怎样验证模型学到了什么)仍须分验。真实consumer没有改善、probe结论不稳或净成本不合时，保留较小predictor、原自监督/对比训练和独立下游评价，不让“两view共有”替目标信息保留签字。<!-- source-family:SF-2026-ARXIV-2610-32562 -->

读出能力还取决于预测器被要求拟合的目标。末端逐 token LayerNorm 会重新定标各个 token；若把它替换成逐元素的有界变换，就不再强制各位置按自己的均值和方差归一，但饱和同样会损失幅值差异。[一项受限 I-JEPA 对照](https://arxiv.org/html/2508.02829v1#S3)只在 encoder 末端将 LN 换为 DynTanh，teacher 目标和 student 给 predictor 的表示接口一起变，中间 LN 保留。某些线性读出和深度指标改善，RankMe 与 LiDAR 两种内在维度读数则更低。应在固定目标可见性和训练预算下回归独立下游；打包或编译测得的图像吞吐不能代同 token、同质量的比较。这里选择的是目标表示，不是取消所有归一化、保持幅值无损或证明不会坍塌。<!-- source-family:SF-2025-ARXIV-2508-02829 -->

防坍塌正则也应按梯度尺度选择，而不能把一种hinge的失败写成目标固有不可行。设batch feature variance为`v`，在各自hinge激活的区域，std项相对variance项的梯度尺度为`1/(2*sqrt(v+epsilon))`；feature spread缩小时，std提供更强的相对推力，但epsilon最终限制它，并不消除collapse。[CIFAR/ResNet18三seed对照](https://arxiv.org/html/2610.32630v1)在固定invariance/covariance权重及300epoch预算下，两hinge经适当调权都能训练，std则有更宽的低权重安全裕度；过高权重时两者又都出现NaN。监测gradient norm ratio只说明大小竞争，不证明梯度方向、实际参数位移或唯一因果机制。

安全裕度必须连同loss单位、epsilon、batch、normalization与训练horizon解释。原VICReg权重换算到另一套loss单位，不等于复现原ImageNet模型/批量配置；单seed epsilon反侧也不建立通用threshold。网格搜索、完整训练、监测和任务评价仍需付费，短暂低probe表现不宜直接当最终collapse。目标或单位变化后重新校准；若variance项已有稳定质量与合适成本，继续使用它是有效选择，std项也不能代替独立任务与数值稳定性验收。<!-- source-family:SF-2026-ARXIV-2610-32630 -->

对比表示的训练噪声还可以依当前batch的谱分配，而不在所有坐标使用同一强度：对embedding做SVD，在奇异方向缩放Gaussian后变回原空间，再只在训练中消费扰动。[受限频谱条件分支](https://arxiv.org/html/2511.20997v1#S3)把方向选择与噪声总量变成两个需分别验收的对象；以缩放系数的均值归一不等平方和归一，不能由`alpha/sqrt(n)`自动声称每row能量恒为alpha平方。小噪声Taylor解释和谱稳定也不证明弱方向必有任务价值，batch人口/rank改变会改变这份代理。原embedding/谱与截断、噪声law/幅度、投影和训练artifact须共同保存，分报域内外任务、质量反退与实际扰动；SVD、采样/投影、额外训练和独立回归全计费。谱、质量或净预算失配时，保普通各向同性/较小噪声与原对比目标，不由更平谱、单项平均涨分或训练期才使用批准无损、普遍鲁棒和免费改进。<!-- source-family:SF-2025-ARXIV-2511-20997 -->

### 从固定 Objective 到 Feedback-guided Self-supervised Update

标准 next-token prediction（NTP）把观测到的一个 token 当作唯一监督目标，适合学习可采样的词面分布，也让 loss 与 PPL 有清晰语义。但同一前缀可能有多个语义近似的合法续写；若任务真正关心某个概念而非固定词形，单一标签会把其余候选压成竞争项。一条受限的目标分支先为当前位置构造上下文相关的等价 token 集，再把 `-log p(observed token | prefix)` 与 `-log sum_{t in set} p(t | prefix)` 插值：前者保留词面概率校准，后者把部分梯度指向共享语义质量。这改变的是训练目标和标签所有权，不是推理时自动拥有概念真值。

等价集本身可能由另一个模型生成，因而会引入教师偏差、歧义和额外数据处理；扩大概念权重也可能改善局部词汇语义指标却损伤全局 token PPL。原 NTP 在缺少可信等价集、需要精确代码/API token 或词面分布本身重要时仍是基线。现有实验只覆盖英语单 token 的完整名词、动词、形容词、Llama 1B/3B/8B 的短继续训练及有限词汇相似度任务，不证明开放推理、指令遵循或全规模预训练受益。<!-- source-family:SF-2026-ARXIV-2603-29123 -->

无偏训练target也未必在有限优化时间内最好学：冻结较早训练的弱denoiser，以它的残差对clean target作小幅外推，再训练主模型，可让有偏target补偿特定优化欠拟合。[受限RKHS结果](https://arxiv.org/html/2610.25844v1#S4)要求同核、零初态、population gradient flow与固定noise level，只证明小正系数下有限时间posterior MSE可能改善，不是任意神经模型或生成质量保证。Guide太弱或外推过强均可退，主模型相同训练horizon也未计guide制备。弱模型训练/forward、系数选择与完整质量回归都付费；假设、teacher偏差或净预算不合时保原clean target、普通去噪训练与独立下游评价，不让目标外推取得真值资格。
<!-- source-family:SF-2026-ARXIV-2610-25844 -->

目标粒度还可从单个词形扩到后续 token 块，而不取消词面监督。[一个有界分支](https://arxiv.org/html/2602.08984v1#S3)把相邻 hidden states 池化成训练 target，用分段 codebook 约束下一块预测的可表达向量，再以各 codebook 的软加权组合辅助逐 token 读出；学习的是内生 latent target，不是外部给定的语义概念，线上仍按 token 自回归。未来块状态只可作训练监督，辅助预测加入 token 前缀的 shift 与边界必须独立验收，不能把 teacher target 当作线上已知。连续 target、codebook 拟合与 token CE 相互耦合，单独加一种 loss 仍可能退步；码本坍塌、插入位置与 gradient detach 规则也改变质量与费用。有限预训练与继续训练支持这种组合目标的局部取舍，不授语义真值、普遍缩放或完整 serving 加速；码本、因果边界或净质量与预算未核时，保留原 NTP、可信等价集与无此旁路的 baseline。<!-- source-family:SF-2026-ARXIV-2602-08984 -->

标准 next-token loss 让模型学习利用前缀，却不直接教它区分“远处有决定性证据”和“远处只是干扰”。在长文档拼接或 distractor-heavy 训练中，一种条件性补充是先用短上下文预测充分性作 gate：只有目标 token 已被局部片段较好解释，且完整前缀带来的增益很小，才把远前缀扰动前后的预测分布拉近；真正依赖远处证据的位置仍保留原始 causal loss。这样改变的是**何时应忽略远处信息的训练信号**，不是缩短可用窗口或强制所有 token 不看远处。

该目标需要额外 clean/corrupt forward、短窗参考预测和 gate 校准。gate 误判会压制真实长程依赖，构造的扰动若改变了语义也不再是无害对照；普通 next-token 训练在上下文干扰少、额外算力不值得或缺少可验证扰动时仍是清晰基线。作者的 0.3B～1B 预训练与五个基础模型的 continued-training、RULER/NoLiMa/HELMET 实验支持受测条件下的选择性抗干扰，不证明开放长文档问答、所有长度或生产推理都受益；长上下文能力的评价边界仍由第 22 章承接。<!-- source-family:SF-2026-ARXIV-2609-27925 -->

扰动一致性还可以不带语义 gate：[一种受限目标](https://arxiv.org/html/2602.08287v1#S6)按给定相关率保留输入 token 或随机替换，训练时对两次前向的输出类别概率内积加奖励。它鼓励输出 agreement，也可能同时推高置信，不能把 random replacement 预设为保义干预；应分别验目标质量、扰动响应与置信分布，而不以更平滑直接签正确性。有限 parity、modular 与极小 WikiText 模型只支持受测正则学习分支，少训练 iterations 不等于少 wall time，额外 corrupt forward 仍需付费。替换会改变目标依赖、置信塌缩或完整质量与净成本退步时，保留原 NTP、上面的条件 gate 与可靠监督，不推广任意 Transformer 稳定保证。<!-- source-family:SF-2026-ARXIV-2602-08287 -->

一致性约束还可以作用于单独生成的无标签输入，而不只扰动真实带标签样本：先在训练输入上拟合并冻结generator，在线产生virtual example，再约束同一classifier对它及声明变换后的输出关系，同时用真实label继续训练原任务。[一条受限的generative-hint分支](https://arxiv.org/html/2511.02933v1#S4)让generator只承担输入载体，不替它生成class真值；这把数据生产与关系监督分开，却没有把有限生成支持扩成整个真实空间。变换必须确实保持所需类别关系，一致输出也可能共同错误，constant输出更不能代替原监督；若任务要求位置随变换改变，还须另验等变关系。应共同保存generator的训练/选择人口、变换、输出量尺及真实/virtual更新顺序，未闭合的温度归一式不补成训练recipe；同epoch额外插入更新也不算等compute。有限视觉分类的局部平均增益、FID与hint-loss相关均不授全域不变性或唯一因果，部分目标仍反退。Generator/增强与FID选择、全部virtual采样/双路前向、额外更新和原任务回归都付费。生成支持、变换资格或净质量预算失配时，保真实样本增强、可信标签与原训练目标，不由更低一致性loss批准覆盖、事实正确或净加速。

<!-- source-family:SF-2025-ARXIV-2511-02933 -->

生成增强还可以保留原有hardlabel，只在输入中混合与该标签配对的真实/合成外观：先用同mask等条件生成counterpart，再以一个gate控制输入插值，另一个gate控制真实与mixed两路loss的权重。[受限paired-mixing分支](https://arxiv.org/html/2511.03219v1#S3)因此把像素来源比例与训练梯度人口分开；给generator相同mask并不保证生成物每处都忠实，混合后仍须独立核label支持，hard不自动比合法softtarget更真。冻结feature的分布距离罚项与时间prior可以影响两gate，却只是有限软约束，可求导、保真实路或后期proxy接近都不保证最终回到真实分布、最佳增强或无collapse；未闭时钟/参数也不能由书补成recipe。组件同加时有限收益仍有Recall/DSC等反退，部署去掉generator不抹训练成本；全部原标签/depth、generator适配与逐epoch采样、双路训练/分布罚、gate选参与独立真实consumer回归均付费。生成几何、gate或总质量预算失配时，保原真实样本/可信增强、较弱固定mix与独立labels，不由同mask、冻结或更低proxy批准保义、通用迁移和安全。

<!-- source-family:SF-2025-ARXIV-2511-03219 -->

稠密输出的自训练还要选择“在哪个上下文比较伪标签”，而不只决定teacher怎样更新。对同图已对齐的弱/强增强，先由EMA teacher产生relative-depth参照；对每个像素所属的全局与实例context，teacher和student各用各自depth在该context的median/MAD归一，再比较同context两份结果的MAE并在context间平均，teacher目标stop-grad。另用可靠的成对ordinal标签约束相对次序，并在encoder的LoRA增量乘积上加范数锚。[受限双context适配分支](https://arxiv.org/html/2511.14238v1#Sx3)把伪结构一致、额外关系监督和参数漂移分责，部署仍交原depth读出。实例mask不是几何真值，局部归一单独会丢对象间offset/scale；全局分支仍参与，不能误说整目标完全忽略跨实例关系，ordinal两条关系也不证明全部预测满足传递性。

这条链只在监督来源、坐标对齐与输出数值方向可靠绑定时使用，不把relative-v-inverse、原打印loss/AbsRel或earlystop人口中未披部分补成统一执行/评价recipe。有限对照中，ordinal单独会令部分误差变差，global归一或全量更新在个别指标更好，不能以小参数/范数约束签发知识保留或唯一归因；跨方法可用source统计和标签权限也不完全相同。底座/EMA前向驻留、SAM2与逐实例统计、弱标注/抽pair、完整适配反传/选参及新旧域回归全部计费，on-the-fly分割不需再训也不是免费执行；少量标签不等真实人工工时已省。伪标签确认偏差、mask/ordinal支持、原域质量或净费用失配时，保原底座、可信监督、简单global归一与较弱或关闭辅助目标，另核真实depth消费者，不由训练更平滑、较低平均误差批准通用几何、零遗忘和安全。
<!-- source-family:SF-2025-ARXIV-2511-14238 -->

扰动分布本身也可以学习，并同时进入训练与生成，而不是只把固定随机替换当正则：由低维随机变量与当前 context 生成 prefix embedding 的连续扰动，每次预测重新抽样。[Learned perturbation 的受限分支](https://arxiv.org/html/2605.13284v1)以观测 token 的 score 减去模型自产 token 的 score 来构造估计函数；在声明的匹配真模型条件下，有限 Monte Carlo 版本的期望可为零，但这不使求出的参数估计量无偏，也不等于任意参数处的 marginal-likelihood 梯度。自产样本随参数变化和固定样本求导的执行身份仍须闭合，不把条件渐近结果搬成通用 SGD、OOD 或全局最优保证。真实任务对照同时改变 LoRA/full tuning 与 learning rate，且 PPL 改善不伴随所有分布相似指标改善，不能唯一归因连续扰动。每 token 重扰整个 prefix、额外模型采样与多路训练均计费，旧 KV 的精确复用也不再默认成立；扰动支持、原任务质量或总预算不合算时，保留无扰动 NTP、固定增强与原缓存路径，不由一个零均值估计函数批准外推质量或净加速。<!-- source-family:SF-2026-ARXIV-2605-13284 -->

辅助表征目标的权重也不必在全程固定：可以用冻结音频 encoder 的表征差异及其变化诊断训练进展，再分别调整 guidance、timestep 采样或参数相似性约束。但诊断信号与控制规则必须逐项声明；线性衰减仍是预定 schedule，带阶段门限的正则也不是自动发现了全部训练阶段，不能因使用 progress 术语就把它们统称反馈控制。<!-- source-family:SF-2026-ARXIV-2605-04547 -->

这些分支增加 encoder 前向、进度统计与调参成本。同 backbone/训练步数的受限音频对照分别加入各策略，不证明组合协同，也不等总 wall time 相同；语义或频谱代理改善时，波形保真仍可能退步。辅助信号不稳定、目标相冲或净费用不合算时，保留原固定日程与独立波形/语义评价，不以某项代理的学习曲线替代最终质量或生产训练加速证据。

固定 next-token objective 的优点是反馈来源稳定、覆盖广；SFT/RL 直接使用 labels/verifier，更贴近任务但改变
训练阶段。一条中间分支让少量 downstream examples 只产生 detached gradient direction，用它选择或构造
当前 batch 的 self-supervised target，再由 learner 继续优化 pretraining loss：

```text
feedback batch → detached downstream gradient
candidate self-supervised targets → candidate pretraining gradients
choose target by local gradient alignment
learner updates only on unlabeled batch
```

它把 checkpoint-level data retuning 推进到 step-level objective selection，却不再是无条件 unsupervised：
feedback distribution、designer version 与 alignment approximation 都属于训练 identity。局部 gradient alignment
不保证长期 trajectory，更可能牺牲 general capability；无可信 verifier 或多域冲突强时固定 objective 仍更稳。

另一条实验性反馈分支不选择替代 target，而比较同一 prefix 下 frozen RL reference 与当前 learner 对 observed token 的 log-probability 差，经序列内中心化、sigmoid 与有界 clipping 得到权重，继续优化 weighted NTP。它不是对冻结 base 计算静态分数、全词表蒸馏或在线执行 RL；reference 质量、序列划分、权重变换及 learner checkpoint 都属于目标身份，并支付额外 reference forward。尤其权重含当前参数 θ，而原文未披露 detach：不能因此把它视为 θ 独立的固定目标，或借用 KL 梯度方向等价来保证更新。[受限 mid-training 对照](https://arxiv.org/html/2602.03075v1)仅支持该反馈接口在所测条件中的作者结果，不授通用算力优势或无限自我改进；reference 失配、权重/梯度条件不明或下游能力回退时，固定 NTP 仍是清晰基线。<!-- source-family:SF-2026-ARXIV-2602-03075 -->

观测到的下一 token 也可以用来评价模型自行采样的推理前缀。[RLP 的受限分支](https://arxiv.org/html/2510.01265v1#S2)对同一个原始前缀采样多条 thought，以含 thought 的真实 token 对数概率 `Sᵢ` 减去无 thought 的 EMA 评分 `S_EMA`，得到原始预测增益 `rᵢ`。同组的原始前缀与目标 token 相同，故 `rᵢ−mean(r)=Sᵢ−mean(S)`。EMA 定义原始增益的比较对象，组内更新仍由不同 thought 的条件预测分数决定。两份评分均停梯度，这一阶段只更新 thought token 的策略损失。作者的等计算量继续预训练对照支持受测底座和评价集上的取舍，预测证据不单独验证推理过程。多条 thought 的采样、条件打分、EMA 驻留及任务迁移都要计费和复核，额外训练预算或反馈质量不足时仍可沿用标准 next-token 目标。<!-- source-family:SF-2025-ARXIV-2510-01265 -->

### Adaptive Depth：计算量也可以成为训练出的状态

固定层数让每个 token 走相同计算图，最适合 dense batching、kernel fusion 与可预测 latency。若模型将同一
block 重复应用，并学习 token-level exit/continue policy，就能把“多深”从架构常数变成条件计算决策；
再用 latent-step reward 同时约束 accuracy 与 compute，可把 recurrent depth 纳入训练目标。

这条分支用潜在的 token-level compute 节省换来 exit calibration、不同 token 进度、batch divergence、
KV/activation identity 与恢复复杂度。它在作者受限实验中是 `Status: Experimental`，不能据此断言实际
wall-clock 或 energy 一定下降。硬件偏好规则 shape、SLO 要求稳定、exit policy 漂移或缺少专用 kernel 时，
固定深度仍是更好的系统设计。

训练形成的计算轨迹与部署是否共享参数，还应分开选择。一个成长训练分支从浅层起步、复制中间层逐步加深，最终仍保留各层独立权重；它与从头把中层绑为循环 block 并非同一架构合同。受限对照中，成长后的模型也可能在部署时额外复用中层 block，而无需预先以循环方式训练；共同的后层使用与周期性 residual signature 只是这个解释的证据，不证明唯一内部算法。[必要机制与反侧](https://arxiv.org/html/2602.16490v1)同时显示，全共享循环更怕换序，多次额外循环常会退化，math cooldown 的数据来源与所选 block 又改变收益。成长减少早期训练层数，不会免费减少最终参数或串行推理费用；参数量、训练 FLOPs、有效深度及推理预算必须分账。未校准的复用、质量回退或系统时延不合算时，保留原 untied 固定深度；需要明确监督与停止证据时仍用已验证的循环目标或可见 CoT，不凭成长历史任意延长执行。<!-- source-family:SF-2026-ARXIV-2602-16490 -->

成长训练的起点和扩容时刻也应一起选择，而不只问怎样复制层：可以先训练只有零或一层residual hidden block的模型，再一次加入更多层，让新增容量在学习率尚未进入最终衰减、且剩余数据足够时继续适配。[受限progressive对照](https://arxiv.org/html/2511.04981v1#S5)中，random、copy与某种zero-output初始化的表现依架构和剩余训练而变，不能把保持初始函数或避免loss spike当作必然更好；零hidden层仍有embedding/readout，也不是零成本起步。Mixing位置应按实际训练tokens与日程绑定，短模型、扩容后训练和校准搜索共同计费，跨batch不能只搬iteration比例。局部validation-loss取舍不证明全局最优时点，分别得到的两条loss上界也不能相减成真实优势保证；新增参数/optimizer和下游质量仍须回归。剩余数据、初始化或净质量费用不合时，保较浅checkpoint、受控rewarm或从头固定深度训练，不由较少早期FLOPs批准任意旧模型无损扩容。<!-- source-family:SF-2025-ARXIV-2511-04981 -->

逐步增加训练责任也可以不增加执行层数：保留完整forward，以entropy proxy给组件排优先，再按短期loss下降/墙钟选择下一阶段开放多少梯度。[受限progressive分支](https://arxiv.org/html/2511.21136v1#S3)改变可训练支持，不是删层或整段无反传；若更早层仍可训，梯度通常还须穿过冻结中间层。跨样本Gaussian标准差不是给定完整输入后的真实conditional MI，shared supernet同forward也须明确如何为不同gradmask分别取得可归因的短试损失，不能由代理名补出最优schedule。组件/冻结映射、估计人口、候选试训/验证、阶段checkpoint和预算应共同保存，另验真实生成与旧任务；逐组件测量、候选eval、全部训练和采样都付费。选择不清、阶段反退或净费用失配时保全量训练、固定已验unfreeze与独立持出验收，不由少可训参数、短期更快或熵比批准真实信息最优和整生命周期同比提速。<!-- source-family:SF-2025-ARXIV-2511-21136 -->

内部latent推理还可以学习何时停止，而不把静态短/长分支当逐例预算：用recurrent filter与binary stophead，先按标注步骤数安排latent长度，再以同题组正确率决定对正确样本鼓励较短还是较长。[受限Adaptive Latent分支](https://arxiv.org/html/2511.21581v1#S3)的组内长度项中心化不保证更新后准确率不变，难度/错误相关也不识别多想的因果收益。START/END、stop动作、长度上限、正确性/组人口和梯度mask须共同保存；连续hidden的policy density未齐，不据GRPO名称补可执行PPO资格。Teacher/样本过滤、SFT与全部组rollout、MLP/stophead和独立答案/长度回归都付费，少reasoning token不等墙钟提速，原variable路径已有accuracy反退。停止、正确性或净预算失配时保固定已验latent步数、可见CoT/原模型与独立verifier，不由零和长度项、较短均值批准无hacking、无限推理和无损预算控制。<!-- source-family:SF-2025-ARXIV-2511-21581 -->

多个固定深度模型还可以共用一个 prefix，而不学习逐 token 的 exit：在同一 backbone 的若干深度接入分支 head，用多分支 CE 与随时间变化的权重共同训练，让短分支和长分支对共享层的梯度一起参与。[一个受限 family 分支](https://arxiv.org/html/2602.22543v1)另在冻结旧 backbone 后新增 blocks，把 attention/FFN 的输出投影置零作 identity initialization，只训练新增部分和 head；初始化时函数不变，不等于后续更新仍保留所有旧能力，内部初始化与 replay 也有各自成本。这是静态 shared-prefix family，不是已实现的 adaptive routing 或 learned stop policy。分支冲突、continued pretraining、head、新层训练、共享驻留和部署配置都须分账；小分支总体平均及大分支的部分数学/代码指标低于各自基线，不能由某个 MMLU 改善宣称所有能力密度更高。固定分支质量、共享收益或实际服务预算不成立时，保留独立固定深度模型、原 untied backbone 与已校准 exit policy，不把家族共享当免费训练或推理加速。<!-- source-family:SF-2026-ARXIV-2602-22543 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20613:start -->
层级递归模型还可把长程 credit assignment 拆成多时间尺度 hidden-state update，并用特定 normalization 控制
递归梯度。这类 HRM-style objective 改变了 recurrence depth、state identity 与 optimizer dynamics；论文规模、
数据和 MagicNorm 设置上的收益不证明它是 Transformer 预训练的通用替代。递归状态不稳定、墙钟成本或 matched
baseline 不占优时，应回退固定深度 objective 与常规 normalization。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20613:end -->

### Latent Reasoning 要分开路径优化与表示空间约束

中间计算不一定要有人工标注，也不一定是连续向量。普通语言建模从已见前缀直接预测后文；当模型可以先做一段额外计算时，[Quiet-STaR](https://arxiv.org/html/2403.09629v1#S4)从前缀采样离散文本作为中间步骤，将有、无这些步骤时的预测 logits 用学习到的权重混合，再按后续真实文本的预测表现训练采样策略。与只在带答案的题上奖励推理相比，这里的反馈来自普通文本的后续 token；与下文的连续状态不同，中间步骤仍经离散采样，因此需要单独的策略梯度，而不是直接穿过采样反传。提高后文似然可以说明某种中间计算有用，却不能证明文字准确解释了模型的决策，也不能保证相同计算预算下优于直接预测。采样、额外 forward 和部署时是否使用中间步骤都要分别计费；短续写或预算紧时，原本直接预测的路径仍成立。<!-- source-family:SF-2024-ARXIV-2403-09629 -->

把显式 chain-of-thought 压入连续 latent state，可以缩短可见序列并让中间计算更自由；但“最终答案 loss 能反向传播”不代表每一段 latent trajectory 都获得了有效监督。深路径上的 gradient attenuation 属于 optimization-path failure，而不同 latent step 漂移、坍塌或失去可区分性属于 representation-space failure，两者需要不同传感器和 actuator：前者检查梯度到达与中间目标，后者检查表示几何、可预测性和跨步一致性。

一条受限的latent-CoT训练分支先逐阶段把显式推理前缀换成latent blocks，仍用后续显式步提供近端监督，再比较两种表示约束：直接逼近每步的平均token embedding，或用可训练decoder从latent重建该步。[这些有限对照](https://arxiv.org/html/2606.20075v1#S4)中，重建约束比固定几何目标更好，而优化器状态是否随阶段重置也改变结果；因此比较监督方式须绑定curriculum、optimizer state、压缩粒度和辅助模型，不把全部收益归给“更多信息”。重建probe测到的是指定decoder可提取的信息，失败不证明latent无信息，能重建参考步骤也不证明真实内部因果过程；训练期重建更不是部署时自动校准每步。标签、辅助解码和probe都付费，表示或质量失配时可保显式CoT、较短latent或原outcome目标，不将小模型的所测排序推广为所有隐式推理的必要条件。

联合监督可能改善可训练性，却增加辅助目标、权重调节与错误 inductive bias；强行让 latent 可解释也可能限制有效内部表示。显式 reasoning、较短 latent path 或只监督终态在任务简单、路径稳定时仍成立。现有证据只覆盖特定 latent-CoT 设置，不是所有隐藏推理架构的收敛定理，也不提供可解释性保证。
<!-- source-family:SF-2026-ARXIV-2606-20075 -->

### Distillation 要分开 Prefix Provenance 与 KL Direction

Teacher-forced SFT、student-prefix DAgger、offline RL 和 on-policy distillation 常被统称为“向 teacher 学习”，但它们分别改变生成 trajectory 的 owner 与 KL 的方向。相同 teacher 在不同 prefix distribution 上给出的 target 不等价，forward/reverse KL 又对 mode coverage 与 mode seeking 有不同压力。

先固定同一个 prefix `c` 与可比较的输出事件集合，令 `P` 为 teacher 分布、`Q_theta` 为 student 分布。在所需支持与有限性条件成立时，两个方向分别为 `KL(P||Q_theta)=sum_y P(y|c) log[P(y|c)/Q_theta(y|c)]` 与 `KL(Q_theta||P)=sum_y Q_theta(y|c) log[Q_theta(y|c)/P(y|c)]`。前者按 teacher 的概率质量给误差加权，后者按 student 当前的概率质量加权；因而它们对漏掉 teacher 模式与进入 teacher 低概率区域的惩罚不同，但这种压力不是有限模型必然覆盖全部模式或只选单一模式的保证。

再对 prefix 求平均，才得到实际训练目标。Teacher 参考轨迹与 student 自产轨迹通常给 `c` 不同的出现权重；即使每处采用同一 KL 方向，也不能只凭同一 teacher 就把两个目标视为相同，仍须核实际 prefix 分布及其重加权。反过来，在同一批 prefix 上换 KL 方向，又是另一项独立干预。这正是下面要把 prefix 来源、概率方向与采样预算分别记录的原因。

训练合同因此要冻结 prefix provenance、teacher/student revision、KL direction、sampling 与长度 curriculum；KL mixing 或 entropy-gated curriculum只是条件分支。它们用更多控制状态换 accuracy/diversity/compute 的折中，也可能造成 off-policy mismatch 和 coverage collapse；证据不足时回到单一、可重放的 SFT objective。

<!-- source-family:SF-2026-ARXIV-2605-16826 -->

固定 prefix 和词表后，离线 teacher 缓存还决定了 forward KL 用什么估计目标：只存 Top-K 再归一化会把尾部概率置零并抬高保留项的概率质量，即使 student 仍对完整词表归一，训练的也已不是原目标。[Sparse Logit Sampling v1 的受限分支](https://arxiv.org/html/2503.16870v1#S3.SS4)从冻结的 teacher 分布抽取少量 token，以出现频率构造稀疏目标；在固定 student logits 处，跨缓存抽样的期望梯度与完整 teacher 目标一致，但一份有限缓存反复读不会消掉抽样误差。若改用不同的提议分布 `R`，即使它覆盖 teacher 支持，也不能把有限样本中按 (P/R) 重加权再自归一化称为一般无偏：只抽一次时权重归一为 1，期望随 proposal (R)，不随 teacher (P)。因此要固定 teacher、prefix、词表、采样律、样本预算及缓存身份，分验目标偏差、方差与下游质量。teacher 前向、抽样、落盘、读取及 student 的全词表归一都计入总成本；局部训练吞吐不等全链净收益。方差、目标支持或摊销不合时，保更大的缓存预算、全分布蒸馏或已验普通 CE，而不把梯度期望相同当成有限训练等价。
<!-- source-family:SF-2025-ARXIV-2503-16870 -->

表示蒸馏还可匹配token之间的自关系分布，而不要求teacher与student逐元素复制hidden：在指定层分别计算Q-Q、K-K、V-V的scaled dot-products，经softmax后以teacher到student的KL对齐。[TiME复用MiniLMv2的受限路径](https://arxiv.org/html/2512.14645v1#S3)因而能比较不同宽深或位置编码的encoder，但较近relation不保全部语义、原能力或任意结构兼容，head重组/层配对仍须声明。固定teacher tokenizer只解决文本支持的一部分，单语数据、teacher层与checkpoint选点还会改变下游取舍。应保存teacher/选层、relation归一和权重、student结构/位置与训练人口，分别验关系目标和实际语言任务；有限均分不能抹Irish/Hungarian等小模型退步。全部teacher前向、relation矩阵/训练、选checkpoint与每任务适配均计费，固定A100窗口内的GPU能耗不等整机或全生命周期减碳。支持、容量或净收益不合时，保原teacher、普通输出/feature蒸馏或独立student，不由少参数与局部延迟倍率批准免费迁移、全语言无损和服务SLO。<!-- source-family:SF-2025-ARXIV-2512-14645 -->

跨架构的表示匹配还要决定中间训练路径，而不只选择最终teacher/student。一次替换全部组件可以直接训练目标结构；逐组件独立拟合后再组合则可能遇到新上游分布，原先低匹配loss不保证组合后仍成立。一条[受限渐进迁移分支](https://arxiv.org/html/2512.04198v1#S3)每阶段加入一个替换组件，并共同更新已经替换的prefix，使早期组件随新组合再适配；直接插拔路径须接口可接，blockwise构造却可只重建目标、匹配guide中间表示，不要求所有混合网络都能串行执行。它改变训练课程与共同更新范围，不是证明任意结构函数等价。<!-- source-family:SF-2025-ARXIV-2512-04198 -->

Guide可以来自已训网络，也可以随机，但两者都要支付特征取得、逐阶段匹配/调参与后续任务训练；冻结/重校准normalization状态也是路径的一部分。局部CKA或较低匹配loss不能代最终任务质量，作者所测转换仍弱于原guide且部分表间数值不一致，不据此批准无损迁移、通用净加速或最佳训练预算。应共同记录guide/target组件及接口、阶段顺序、可更新prefix、normalization与optimizer状态，并分别验匹配、最终任务和交付计算图；组合失配、质量或总预算不合时，保独立目标训练、普通输出/feature蒸馏或较保守替换，不让目标结构更简单替真实部署验收签字。

蒸馏的监督对象还要与能收到它的参数范围一起定义，不能把增加featureloss等同于原分类目标下无害的补充。一条受限图像分类分支撤掉teacher-logit KL，并在最深被选student层截断标签CE的反传：backbone只拟合teacher中间feature，后续分类head仍用真实标签训练。[这一有限对照](https://arxiv.org/html/2511.14981v1#S3)还以带类别标签的训练表示计算分离度、类内谱/变化与norm效率代理，选择teacher层，再用pooling/单层projector与student层配对；它不是无标签蒸馏或去掉分类器，也不保证teacher最深层总是最适合迁移。Teacher/checkpoint、类别与样本、激活后层索引、projector及梯度截断边界共同定义训练产物，部署只移除训练辅助路径，不从某个loss消失推断整个模型少算多少。

层选择与去logit须联合验收：标准选层去掉logit后有多格不收敛，某些VGG配置却优于几何选层；保留logit目标也可能保护质量较差的teacher层。几何组合是经验启发，PCA/谱熵不是真实内在维数或语义真值，ReLU球面packing近似与原维数印式不当最优性保证，未闭的featureloss细节也不补成完整recipe。三小图像数据集、三次随机初始化及额外优化器/增广对照不授大规模语言模型的普遍训练结论，ARI分母接近零的放大亦不能当绝对准确率增益。Teacher训练/逐层特征、标签成对统计与谱分解、选层/学习率搜索、projector和student/head训练及独立回归均付费；监督、层配对、稳定性或净预算失配时，保留普通CE/KL、较保守feature辅助或独立student训练，不由更低featureloss批准信息无损、普遍去logit与端到端加速。
<!-- source-family:SF-2025-ARXIV-2511-14981 -->

窄student对齐宽teacher时，还应决定对齐后的表示是否继续进入部署消费者，而不只在训练结束后丢弃projector。[一条受限视觉蒸馏分支](https://arxiv.org/html/2511.15572v1#S3)把student末层逐token线性lift到teacher宽度，用两端归一后的特征MSE训练，同时让同一lifted feature经GAP或CLS交分类head，推理保留这条路径。它改变训练参数化与监督/分类的共同接口，不增加线性表示的intrinsic rank；若到linear head之间没有非线性，GAP或位置选择与线性映射可合并，是否实际fold仍须验真实计算图，不能仅凭保留projector就断言新增不可消除的部署容量或费用。

诊断也不能越权：逐图SVD的低rank分位不保证存在跨输入共同子空间，任意channel顺序上的DFT能量散布又会随正交换基而变；rank1方向也可有宽频谱，故它不证明窄student不论loss都缺编码能力。原同head对照支持该训练接口的局部feature-KD增益，但无teacher版本本身也提高，teacher匹配宽度不总最佳，更宽末block是另一个容量/预算变化，未闭的窄宽残差交接不补成配方。Teacher制备/逐层特征、SVD/DFT、projector/head训练与驻留、部署路径、宽度/loss选参和独立任务回归全付费，局部Top1不授唯一因果、完整recipe或净速。对齐、计算图或质量费用不合时，保原student/head、已验固定子空间或普通输出蒸馏，不由较低featureloss批准信息完整搬移。
<!-- source-family:SF-2025-ARXIV-2511-15572 -->

视觉语言蒸馏还要声明究竟匹配哪种中间接口，而不只选KL方向：可将teacher若干attention层按窗口分组，把视觉key列的群组读数与student对齐；另复用冻结teacher projector，用可训练的维度映射接入student，分阶段训练这两条路径。[受限组合蒸馏分支](https://arxiv.org/html/2510.12184v1#S4)把“语言查询怎样读取视觉位置”和“视觉feature怎样进入消费者”分开，较近attention或feature仍不是相同语义、完整理解或兼容证书。层/头聚合、视觉位置、维度映射、冻结参数与每阶段数据须共同绑定，不能用一个相似度loss掩盖对齐对象不同；原印式损失方向未闭时不补精确优化配方。两个组件单用在不同任务有反退，联合均分也不识别唯一瓶颈或全能力无损。教师前向/中间状态、projector与adapter、全部阶段训练及新旧任务回归均付费；空间/词表、监督对象或净质量失配时，保同接口普通输出蒸馏、独立student训练或已验单路径，不由更小student和较高综合分批准任意异构替换与净降费。

<!-- source-family:SF-2025-ARXIV-2510-12184 -->

即使prefix来自同一段原文，不同tokenizer也可能让位置和词表事件失去一一对应，直接比较logits便不再是同一个概率问题。一条[跨tokenizer蒸馏分支](https://arxiv.org/html/2610.28895v1)先用字符跨度和解码校验对齐chunk，再把双方概率投影到共同文本事件：一对一用共同token；一对多或多对一固定已观察的chunk内前缀、变化末token，以chain rule计序列概率；多对多则仅保观察到的一对序列。未选质量进入单独residual，而不是把保留概率重新归一化。这保留部分替代续写信息，却不转移residual内部的teacher偏好，也不等于完整跨词表分布无损对齐。扩大多对多支持在作者有限对照中更慢且平均质量反降；offset/Unicode等价规则、teacher前向、支持构造与全部训练均付费，主要英语与有限模型证据不授普遍收益。对齐或独立质量回归失败时，保留同tokenizer蒸馏、普通CE或已验证的简单chunk目标，不以统一目标名称代替输入与事件的一致性。<!-- source-family:SF-2026-ARXIV-2610-28895 -->

对齐同一prefix和文本事件，只解决“比较的是否为同一个输出”，不决定teacher在哪些位置值得跟随。一个[受限监督路由分支](https://arxiv.org/html/2610.34689v1#S3)先从参考答案抽取关键短语，再在参考前缀下逐位取得teacher的最高概率token，将组成的短语与参考比较；一致时提高关键位置的分布蒸馏权重，不一致时更多依赖原标签，非关键位置继续普通混合。短语抽取、句向量相似与预定义冲突规则都可能错，不是新真值门；JSD与标签CE各自按权重归一，局部降低teacher权重也不等于全局禁用teacher。单teacher/student对照只支持这一替代监督接口，随机短语和局部消融的均值不足证明所有差额来自关键语义，仍有任务略低于普通SFT。Teacher前向、短语制备/匹配、阈值重标与全部适配和回归都付费；参考、词表或域规则失配时，保留普通输出蒸馏、可信CE与独立任务验收，不由高一致性批准驾驶安全或跨模型保持。<!-- source-family:SF-2026-ARXIV-2610-34689 -->

缺少逐位置参考标签时，监督选择还可让通用teacher与适应本地分布的student共同参与，而不总是服从较大模型：先以公开有标签数据适配teacher并初始化global model，本地student接受监督训练，再对同一无标签输入逐像素比较双方argmax；同意时取共同标签、CE权重为1，不同意时取softmax置信度较高一方的标签并以该置信度加权CE。[一条受限分割蒸馏分支](https://arxiv.org/html/2511.14302v1#S2)由此把标签来源与loss强度分开，不是两份分布平均或已识别真实像素；模型可共同错，双方softmax也未天然跨模型校准。适配teacher、当前student、输入增广/坐标、标签与权重的producer须一起绑定，“teacher预测一次”与逐iteration双方预测的描述未完全统一，不把冻结teacher自行解释成所有增广都可免费复用缓存。

这种局部监督路由可以放入联邦训练，但不因此发明新聚合或取得隐私保证：异构分支借用public集client预测提取知识并以KL反馈client，同构分支另用FedAvg，两个消费者不能合成同一更新recipe。四client模拟的总体Avg改善仍有client Dice/HD95反退，且未独立去除agreement、teacher LoRA与聚合反馈，不能把完整pipeline的收益唯一归选标、推成所有非IID站点更好或临床效用。公开标签与teacher适配、teacher权重广播/本地完整前向、client监督和无标签更新、public预测/KL或参数聚合、通信、增广对齐及独立分割回归全部付费；少量LoRA trainable参数不等于小teacher驻留或低端到端成本。原teacher variant/prompt、rounds/local epochs、precision/硬件与完整时间/内存和独立CI未披保未核，表Avg人口及HD95原单位不擅改。选标、置信比较或净质量不合时，保可信监督、已验固定teacher伪标/普通蒸馏与各站独立验收，不由模型一致、置信高或联邦名称批准真实标签、公平与安全。<!-- source-family:SF-2025-ARXIV-2511-14302 -->

Prefix 和 KL 合同也不能代替训练样本的恢复测量。Student 的总体逐字恢复率比同架构、同数据的 CE baseline 低，仍可能在少数 teacher 可恢复的样本上保留特殊关联；应在同一探针下分别测 teacher、student 与 baseline，并区分总体恢复集合和 teacher∩student 中排除 baseline 后的交集。这个差额提示总体下降不能排除 teacher-specific 的样本传递，却不是样本知识必然来自 teacher 的因果证明：有限前缀、greedy continuation 与 exact-match 门槛会改变可观测集合，也不能涵盖其他抽取路径、总体隐私率或 DP。训练目标拥有这项三路对照；自适应抽取与隐私保障的判断仍交给[安全边界](../part-06-ai-infrastructure/72-security.md)。
<!-- source-family:SF-2026-ARXIV-2601-15394 -->

## 一次 training step 的状态流

目标定义完毕，还须说明信号怎样变成可提交的状态变化。标准可微模型先保留完整反传作为基线；下面的复用初始化、局部 credit、稀疏反向与零阶分支，分别改变起点、梯度支持或估计方式，不能仅由少存 activation 就宣布与基线等价。

最小训练循环是：

```text
data batch [B,T]
-> forward
-> logits [B,T,V]
-> masked cross-entropy
-> backward gradients
-> gradient aggregation / clipping
-> optimizer update
-> scheduler step
-> metrics and checkpoint policy
```

参数更新抽象为：

```text
theta_(s+1) = theta_s - eta_s * update(g_s, optimizer_state_s)
```

`eta_s` 是第 `s` 步 learning rate，`g_s` 是当前或累积梯度。Adam 类 optimizer 还保存梯度的一阶、二阶矩估计，因此训练状态远大于单份权重。

以零初始化 moments、从 `k=1` 开始计数的 AdamW 为例，先忽略分片与低精度写回，可把一次更新写成：

```text
m_k = beta_1 * m_(k-1) + (1-beta_1) * g_k
v_k = beta_2 * v_(k-1) + (1-beta_2) * (g_k * g_k)
m_hat_k = m_k / (1-beta_1^k)
v_hat_k = v_k / (1-beta_2^k)
theta_k = (1-eta_k*lambda) * theta_(k-1)
          - eta_k * m_hat_k / (sqrt(v_hat_k) + epsilon)
```

这里乘方、除法与平方根均逐坐标进行，`lambda` 为该参数组的解耦 weight decay。`m` 平滑近期方向，`v` 平滑梯度平方而非中心化方差；它不是精确 Hessian，也不会把已在反向链中消失的信号恢复出来。相同当前梯度在不同历史 `m/v` 下可产生不同更新，零当前梯度也可能因旧 momentum 或 decay 移动权重。这正是恢复训练必须保存完整状态、而不能只保存参数的原因。

标量学习率何时吃亏，也不只由全局 Hessian 的谱决定。不同参数块即使各自条件良好，曲率尺度仍可能相差很大；全局步长要顾及最陡方向，其他块就可能推进很慢。[受限的正定块对角二次问题](https://arxiv.org/html/2402.16788v1#S3.SS3)中，若各块可分别使用已知的合适步长，界取决于各块自身最坏的条件数，而非所有块混在一起的条件数。无 attention 的受控 MLP 也出现了随块异质性加剧而扩大的 Adam 与 SGD 差距，但这不是对真实 Transformer 的唯一归因。AdamW 的梯度平方统计不是精确曲率，论文对特殊 Adam 变体的界也不替代实际调参。是否增加分组或自适应状态，应按同数据与预算比较收敛和全程成本；块尺度接近或简单优化器已经达标时，继续保留它。

若逐参数保存两份统计已成为内存约束，可改用另一种归一化，而不是把 `v` 搬到别处。[AdamS](https://arxiv.org/html/2505.16363v1#S2.SS2)仍用更新后的一阶动量 `m_t` 定方向，逐坐标以 `sqrt(β₂ m_(t−1)² + (1−β₂) g_t²) + ε` 作本步分母。旧动量允许正负梯度相互抵消；AdamW 保存的却是先平方再平滑的历史。因此这里少了一份持久状态，也改变了更新尺度：动量相对噪声大时两种尺度有可能接近，小动量并不表示历史平方小。论文的局部统计比较依赖简化分布，GPT‑2、Llama 2 和有限的 GRPO 配方也不保证任意规模等价。少一个累积器不等于少同样多的训练峰值内存或通信；恢复时须用原 optimizer 规则及匹配的步数、动量和学习率状态。要求按原 AdamW 轨迹恢复，或质量和总成本未通过对照时，继续用原优化器与已验分片方案。<!-- source-family:SF-2025-ARXIV-2505-16363 -->

第 35 章会说明：若 checkpoint 只保存 `theta` 而不保存 optimizer、scheduler、random state 和 data cursor，通常只能继续做新的 fine-tuning，不能精确恢复原 Pretraining trajectory。

### 逻辑输出、物化边界与梯度支持

这里的 logits 是逻辑中间量，不要求所有目标函数都把完整 `[B,T,V]` 写入 HBM。若目标是各类独立的多标签 Bernoulli BCE，而非归一化 next-token softmax，一条分支把每类 loss 分为稠密 `softplus(x)` 与稀疏正标签修正 `−y·x`，按词表 tile 累加后丢弃 logits；custom VJP 只保输入表示、输出权重和稀疏标签，反向重算 tile，在片上累加梯度，再按已声明的分片轴归约。这改变的是loss执行与保存/重算边界，不是更换BCE数学定义，也不能直接拿来替换CE目标。Tile、片上容量、padding/重复标签、数值格式和collective必须联合核验；训练count指标可以同路累加，ranking评价仍可能重建全logits。受限TPU算子对照支持这条物化替代，端到端样例存在质量差额、评价另占设备，不能由局部HBM/step改善签发等质量或全pipeline降本。重算、输出权重/梯度、通信及完整训练回归都付费；目标耦合、数值或资源回归不通过时，保留标准loss/autodiff与原物化路径。<!-- source-family:SF-2026-ARXIV-2610-05559 -->

各类独立的多标签BCE中，还可以改变目标本身，而不只改变logits的保存方式：依据训练类频率与当前样本标签，分别为正、负loss项设随机门，抑制头类正项，并只抑制来自头类样本的尾类负项，而不是把所有尾类负例一概删掉。[一条受限联合识别分支](https://arxiv.org/html/2509.12893v1#S3.SS2)用这种方式调整长尾更新压力；若一个选中项以概率γ被置零，其期望权重只是1−γ，并没有直接放大尾类正logit梯度。各类sigmoid也不是共享softmax分母，头类学习减慢不能单凭“竞争”文字证明尾类必改善，实际影响仍经共享参数与完整联合更新传递。类频率人口、多标签样本归属、门的随机性与归一分母应共同绑定；原文随机门与固定超参记号未闭，不据此给出完整执行配方。有限视频fold的AP与梯度曲线不认证各任务无冲突或在线安全，部分组件仍有质量反退。标签/属性制备、全部特征编码与适配训练、选参及独立新旧类回归均付费；类支持、门定义或净质量失配时，保留原BCE、已验重权与普通共享/专用读出，不由较平衡的梯度代理批准真实类别或部署权限。
<!-- source-family:SF-2025-ARXIV-2509-12893 -->

减少反传也可以先约束被删样本的合计梯度，而不只按loss或单个梯度范数排序。最后affine层中，每个样本的梯度是输出误差与输入特征的外积；保留原batch分母，删一组样本带来的raw-gradient变化正好是这些外积之和。[一条受限选择分支](https://arxiv.org/html/2611.04611v1#S2)在已判对样本的范数排序上扫描全部前缀，以合计向量相对全batch梯度的大小定预算；因向量会抵消，前缀第一次超预算后仍可能重新可行，不能遇到一次违反就停止，也不能未经复查把已选前缀缩成kernel整块。

这个界只保护精确算术下的raw最后层梯度，不保护深层、clipping后的update或整条训练轨迹；有限精度与epsilon还会放宽实际条件。要省执行时间，必须复用已付费forward的activation并只对保留行反传，loss置零本身不减少dense backward。排序/Gram、host计数、activation驻留与带宽受限gather都付费，小型分类对照既有质量收益也有未解决的同质量时间差；加权外层采样还须同步修改本层预算。预算不可信、显存或净质量费用不合时，保原dense训练或已验采样，不由较少反传行或末层近似宣布全模型无损加速。<!-- source-family:SF-2026-ARXIV-2611-04611 -->

比较训练阶段时，参数移动的范数也不足以说明分布改变了多少。可固定 anchor checkpoint 和评价 token，在该点用 JVP 求更新方向的 Fisher 二次型，再除以同 anchor 随机方向的参照，得到[一种局部 leverage 度量](https://arxiv.org/html/2610.37719v1#S2)。它回答“这个方向相对随机方向有多敏感”，不是 loss 收益、能力或泛化效率；高值不自动更好，预训练窗口在某份 prose 上接近随机水平也不表示预训练无效。Null、语料、token weighting、tokenizer 与 anchor 必须一起保留，不能跨人口直接排名。

数值路径还会改变这份几何观察：直接在 BF16 参数上累加的小更新可能被舍入，FP32 master weights 则先保留累计量；这与发布时把 checkpoint 舍入到 BF16 是两个事件。更精确的局部二次型可避开“小 KL 除以小位移”的有限差分 floor，却看不到负曲率或任意大位移后的真实行为。作者阶段比较与单一 1B DPO 配方复跑支持这种测量纪律，不认证所有阶段的普遍效率次序；7B 受控路径也只有单 seed。JVP、随机参照、较高精度状态及配对重训均付费；人口或数值不稳时保留直接 loss/行为回归与匹配配方对照，不由参数距离或一个归一化敏感度批准训练效果。<!-- source-family:SF-2026-ARXIV-2610-37719 -->

优化器给出的任务更新与把权重拉向零的decay，也不必在全部坐标上始终相加。可按本步更新统计与当前weight的方向关系，只让指定坐标接受decay，保留原任务更新路径；[一条受限条件衰减分支](https://arxiv.org/html/2510.12402v1#S3)由此把“在哪里正则”与“怎样根据梯度学习”分开，不是将不利坐标的任务梯度一并删掉。Mask读取raw gradient还是含历史的momentum会改变规则，参数、optimizer状态、mask时点与衰减系数须共同保存；相同稀疏率的随机mask也不等同这份方向条件。连续时间的驻点解释不能直接保证有限步、带噪Adam训练达到原loss的精确驻点，学习率、batch噪声和光滑/有界条件仍需核；沿用一份系数的有限实验也不是任意任务免调参。Mask计算、状态维护、完整训练和新旧任务/匹配预算回归均付费；方向统计、数值条件或质量失配时，保留普通AdamW/固定decay与独立调参，不由少量被衰减坐标或更低训练loss批准全局收敛、能力保持和净加速。
<!-- source-family:SF-2025-ARXIV-2510-12402 -->

同一训练步还可以按数据标签改变参数的学习责任，而不只是把某些 token 从 loss 中去掉。若标签有误漏，直接过滤整篇数据会在漏拦目标内容与误删相关知识之间取舍；一条受限分支先在各 Transformer block 指定可移除的 Attention heads 和 MLP 单元。对已标记的目标数据保留正常前向计算，求导后只把保留参数的样本梯度置零；对已确认的保留数据，则在前向暂时屏蔽可移除参数，让剩余模型学习独立完成任务；未知标签仍走完整前向与后向，训练结束后再消融可移除部分。前向屏蔽、参数梯度屏蔽与中途截断 activation gradient 因而是三种不同接口，不能只用一个“mask”合并；normalization、embedding 等共同参数也须明确，不从标签或零样本梯度推出所有权重逐步不变。<!-- source-family:SF-2025-ARXIV-2512-05648 -->

这条分支把标签、参数分区、mask 时点、optimizer state 与消融后的 artifact 绑定起来，却新增标签校准、训练计算、容量损失和独立能力回归成本。[SGTM 的受限原证](https://arxiv.org/html/2512.05648v1)只在小型 dense 模型、英西语言与 Wikipedia biology 的 loss 代理上支持保留/移除取舍；漏标数据仍可更新共享参数，所谓吸收并不是零泄漏定理。再微调的恢复轨迹与数据过滤在不同阶段可接近，较高 forget loss也不证明危险能力已消失；推理上下文仍可能重新提供目标知识。标签或共同参数边界不可信、保留任务退步、总成本不值时，应保留经过核验的数据过滤与原训练基线，而不能由可移除参数取消输出 policy、工具授权或独立安全验收。<!-- source-family:SF-2025-ARXIV-2512-05648 -->

当一次训练还要交付不同的能力组合时，“某一部分能删除”与“多部分能共同启用”是两项验收。可以让每层MLP保留共享core、另加按数据域分责的小模块：目标域batch同时经过core和对应模块，却只以受控概率允许其梯度更新core；普通batch则偶尔启用一个随机模块，使core学习适应模块在场与缺席。前者放开越多，能力越可能泄漏到共享参数；后者过强也会干扰core和保留域，不能把训练随机启用当作任意组合稳定的证明。[一条受限模块化预训练分支](https://alignment.anthropic.com/2026/modular-pretraining/)在所测profile下近似多份数据过滤模型，却仍需把每个部署profile的保留、移除及有限再学习结果分别验收；其单模块与全部模块组合对照不覆盖所有子集，优于相加LoRA的原因也尚未确立。额外模块容量、域标签、分区optimizer、组合校准和完整训练/回归均付费。较大的compute-normalized忘却差距不表示绝对能力更低，loss代理更不能替下游滥用或安全保证；标签、纠缠能力、后训练或组合质量失配时，保留已核过滤模型/独立adapter与显式输出、工具授权，不因可删除模块取消部署门禁。

预训练文本也可在片段之后插入安全判断，让语言建模同时学习内容与定期自评，而不是只删除带风险的文档；有害判断后追加EOS，提供停止续写的训练目标。随后SFT与后续适配还须保留相同分段/判断格式，否则模型可能不再产生这条自评通道。这里训练guard提供proxy标签，模型输出的自评仍是自产文字，不是独立reference monitor；在片段之后停止，也不能撤回已经输出或被工具消费的内容。

[该受限训练分支](https://arxiv.org/html/2606.19168v1#S6)显示格式继承是另一项生命周期条件，不能由预训练过reflection推成任意后续微调仍安全。尤其其prefill/GCG及finetuning攻击评估把拒答/unsafe自标签启发式与内容judge作AND，产生标签即可影响判分，低reported ASR不认证实际有害内容已经减少；能力与安全prompt判别也有反退。原数据/guard标注、插入token、预训与每次适配、全部攻防/内容独立核验均付费；格式、内容评价或质量不合时，保原训练、受控适配与外部输出/工具授权，不让模型自己的Safe/Unsafe声明拥有发布或执行许可。

<!-- source-family:SF-2026-ARXIV-2606-19168 -->

一阶与二阶统计还要声明归一化和时间平滑的先后次序。一条替代分支先估 raw gradient 的 mean 与 residual variance，用它们归一化当前 gradient，再对已归一方向做 momentum；raw-mean buffer 与 normalized-history buffer 是两个状态，不能因共享衰减系数就混为 Adam 的一阶矩。先平滑后归一与先归一后平滑一般不交换，因此改变次序也改变旧统计如何影响当前 update。<!-- source-family:SF-2026-ARXIV-2602-10204 -->

[必要算法与反侧](https://arxiv.org/html/2602.10204v1)只在对称 centered noise、理想条件 mean 等假设下支持其条件 variance 分析，工程 epsilon floor 又与理想零 floor 不同；单步 spike 有界也不授全轨迹稳定，Adam 在相应条件下同样可有界。新增 buffers、归一化和参数搜索要计成本，局部语言模型 loss 区间重叠不证明普遍优越。噪声/统计失准、近零 variance 或质量回归时，保留完整 AdamW 与原 clipping/schedule，不以一个较小 proxy variance 代替训练验收。

降低小batch梯度噪声也可以不只对已有梯度做固定EMA：保留一个随模型参数变化的可训练预测器，用当前随机梯度监督它，再让预测值决定模型步。一个简单形式是g_hat=A w+b，以当前梯度与预测值的平方差更新A、b，然后用更新后的预测器在同一w上读出方向。零初始化且冻结A的学习时，可退成对梯度的momentum平滑；允许A变化则把参数位置与更新方向耦合起来，不是取得了真实Hessian或免去原反传。

[Trainable Optimizer的受限分析](https://arxiv.org/html/2508.01764v1)要求投影有界域、强凸/smooth与噪声界及指定衰减步长；有限非凸网络实验不继承这份收敛保证。完整A需平方级状态，对角/rank-one变体减少状态却限制可表示的方向关系，预测器步长和模型步长也须分别保存。较低最小训练loss或方差不等held-out能力和同预算净速，多组gamma/alpha/beta/schedule搜索、原梯度、预测器更新/状态与完整回归都计费；原任务和部分rank-one有反退，文中显著性标签不作为统计证明。噪声、局部拟合或预算失配时，保SGD/AdamW、较小预测器或关闭该支路，不由学得optimizer批准普遍更快收敛与LLM训练收益。

持久统计也可以先在坐标块内压缩，而把当步细节留在临时状态：将相邻梯度取块均值，只对折叠后的梯度积累一阶/二阶EMA，更新时再展开并以当前残差及其平方修正。[FOAM的受限分支](https://arxiv.org/html/2512.07112v1#S3)因此不是压缩已经存在的逐参数Adam历史；均值的平方与平方的均值不同，当前残差也无法恢复所有过去的块内差异。Block布局、fold level、reshape/padding、修正系数和按模块学习率须与统计状态一起绑定，embedding等未折叠模块仍需原Adam状态。这减少的是一部分持久buffer，不消除当前gradient/residual/unfold、activation、checkpoint或通信峰值；估算“total”也不等真实runtime最高驻留。有限语言模型对照混合LR/系数搜索，任务与吞吐有反退，不能由状态压缩率授同Adam轨迹或普遍训练加速；全部选参、完整训练、展开/修正及独立质量和峰值回归均费。坐标分组、数值或质量预算失配时，保较低fold level、完整AdamW及原训练状态恢复，不让较小buffer替能力与总成本验收签字。
<!-- source-family:SF-2025-ARXIV-2512-07112 -->

持久二阶状态还可压成两个向量的外积，而不先把梯度坐标折叠：每步固定一侧因子、向当前平方矩阵投影更新另一侧，再作时间平滑；一条[Alada受限分支](https://arxiv.org/html/2512.13034v1#S4)进一步用平滑一阶历史的平方代替raw-gradient平方，并把完整一阶历史保在AD原本的grad槽中。两件事要分开：前者改变统计估计，M的平方不等G平方的期望；后者只是重用存储位置，完整矩阵历史仍存在，不能每步照常清空grad，也不能让clipping、累积、AMP或collective继续无条件把它解释为本步rawgradient。应共同保存p/q及交替相位、bias/floor/reshape坐标、grad槽历史和实际更新时点，并验证首次分配、overflow skip及checkpoint恢复；局部rank1投影对固定当前矩阵的误差下降不证明跨step轨迹等同Adam或loss单调。少掉的额外持久buffer不消除完整一阶、重构临时量与activation峰值，连续layout的view也不授权任意tensor免复制。有限A800对照中较低显存伴较慢步时，质量分项仍会反退；beta/步长印式未闭，不从条件收敛分析补成默认可执行recipe。全部因子投影/重构、历史维护、选参/失败/完整训练与独立质量、峰值及恢复回归均费；状态消费者、数值或净预算不合时，保完整AdamW、独立rawgrad/optimizer状态与较弱压缩，不由O(m+n)额外向量或一份重用slot批准零状态、即插即用分布式训练和普遍提速。<!-- source-family:SF-2025-ARXIV-2512-13034 -->

统计还可以按loss来自哪类样本分组，而不只按参数tensor或坐标分块：类频率严重失衡时，为每类立即归一会同时放大稀有类的噪声，可先按当前重采样后的类份额分成少量组，各自累积momentum，再除以范数加正稳定项，最后把组方向求和。[受限class-group分支](https://arxiv.org/html/2607.01474v1#S3.SS1)把来源频率、时间平滑和幅度平衡分开；组是标签人口的统计划分，不证明语义独立或各方向无冲突，正稳定项也使其不是每组严格unitnorm。归一后的和不是原全数据loss的无偏gradient，更多组或更大momentum还会放大过拟合/陈旧方向；不存在的类别不会由重采样补成新证据。应共同保存类份额/重采样率、分组版本、各组buffer的重置/更新时间、归一与loss归约，再由原任务及长尾切片验真实收益；改变采样率还改变了被优化人口，条件stationarity分析不等泛化保证。分组梯度、多份momentum、重采样与全部选参/验证均计费，普通loss重权在轻失衡时仍合理；组支持、方向噪声或净预算失配时，保标准optimizer、较粗固定组/明确重权和独立任务回归，不能由更均衡的更新幅度批准所有类别保持、LLM通用收益或隐私。
<!-- source-family:SF-2026-ARXIV-2607-01474 -->

自适应缩放还可能改变最终估计对象，而不只改变到达它的速度。在固定policy的线性TD中，原目标满足平均残差为零；若缩放矩阵与被乘的momentum共享当前或历史样本，平均更新在该点却可留下二者的协方差。[一项受限相关数据分析](https://arxiv.org/html/2611.01216v1#S4.SS2)把同样本偏差与跨时滞记忆分开：无momentum时延迟分母可去掉前者，相关轨迹仍可保留后者，加入momentum后也不能把一阶延迟当作独立性。其首阶解释只在有限混合链、有界且非退化线性feature、sqrt内正阻尼与小固定二阶增益等条件下成立，迭代收敛还以留在局部basin为条件，不授普通library Adam或变化policy的全局保证。固定momentum与delay，另在同数据/初始化上将有效增益s=(1−β1)(1−β2)/(1−β1β2)减半，再作两倍新估计减旧估计，可在该首阶展开内抵消leading位移；它不是简单把learning rate减半，也不使剩余误差或置信区间自动针对原LSTD目标。更长数据可缩小波动而暴露残差，近似特征误差、optimizer位移与真实value/排序须分别检查；标准阻尼与稀有状态下原实验仍有大残余。额外fit、状态、联合误差估计、参考解与完整验证均付费，模型条件、增益区间或排序证据不合时，保留已核LSTD/普通TD、独立rollout校准与不作确定选择，而不是靠多跑数据批准同一估计目标。
<!-- source-family:SF-2026-ARXIV-2611-01216 -->

模型结构在训练中扩容时，state contract 还要包含 parameter mapping。简单复制旧单元可以近似保持 forward function，却会把相同 optimizer moments 与 learning-rate schedule 一并复制，导致新单元沿相同梯度轨道形成 symmetry lock。受控扩容需要联合迁移：

```text
old weights + optimizer moments
→ shape-aware parameter mapping
→ activation-scale preservation
→ reset or differentiate new optimizer state
→ asymmetric rewarm for new capacity
→ loss-shock canary and rollback point
```

它用已有训练计算换取延后容量决策，却新增短期 loss shock、parallel-layout migration 与可复现性风险。从头训练在目标形状已知、稳定性优先时仍是清晰基线；“函数近似不变”也不证明 optimizer trajectory 连续。

补零不一定能保住原模型的输出，因为分母也可能随宽度变化。[Transformer 扩容的条件性构造](https://arxiv.org/html/2308.06103v1#S3.SS4)中，若 mask、旧投影和位置处理保持不变，每头 Q/K 从宽度 `k` 扩为 `k'` 时，将新增 K 坐标置零、旧 K 乘 `√(k'/k)`，可抵消点积分母从 `√k` 到 `√k'` 的变化。残差宽度从 `h` 改为 `h'` 时，若新坐标都为零、旧 RMS 非零，在该文不加 epsilon 的 RMSNorm 定义下，旧 gain 乘 `√(h/h')` 才保持旧坐标读出。这只证明相应步骤在初始化一刻的数学等价；固定非零 epsilon、改用 LayerNorm 或改变原位置坐标时不能照搬，也不承诺逐位一致、后续梯度轨道或总训练费用。实际模型应在迁移完其他状态后做同输入前向回归，失败就保留原 checkpoint 或改用受控过渡。<!-- source-family:SF-2023-ARXIV-2308-06103 -->

如果目标是保持已有轨道，而非立即使用新增容量，扩容还存在条件性的等价 continuation 分支。对无 bias 的 MLP 作整数倍宽度复制、按输入复制倍数缩放权重，并联动 SGD learning rate 的输入/输出倍数，可以在相同数据与随机条件下保持函数更新；换成带状态 optimizer 时，迁移还必须匹配 update 的齐次条件。一阶 momentum/exp_avg 随梯度尺度变化，exp_avg_sq 按其平方变化，learning rate、decay 与 epsilon 也要相容。只复制权重或部分 buffers 不构成这份等价合同；条件不满足时，原有 reset、rewarm 与回归 canary 仍合理。

保持对称也意味着重复单元沿同一轨道前进，并未自动使用新容量；按宽度尺度加 noise 是另一个打破对称、允许探索的分支，会重新引入 loss shock。[受限扩容对照](https://arxiv.org/html/2602.10545v1)不能把两种目标合成“无损解锁容量”：窄 MLP/SGD 结论不直接覆盖任意架构，ResNet 的 validation 还存在退步；GPT2 对照的固定扩容后 steps 未计齐 base 训练与 sweep 总成本。mapping、moments、随机/noise revision 和旧训练预算应共同进入恢复与比较合同；轨道失配或质量回归时，回退原 checkpoint、受控 rewarm 或从头训练，而非以较低 training loss 代替最终能力验收。<!-- source-family:SF-2026-ARXIV-2602-10545 -->

扩容候选的选择还要绑定后续训练regime和selector horizon。一个[受限dense-LM warm-start反例](https://arxiv.org/html/2604.04281v1#S3)把weights、AdamW moments及scheduler共同作为候选状态：clone与asymmetric reference-slice都可保持初始function，却在较长deterministic与stochastic continuation中改变胜者；短16step打分还会漏掉较晚翻转。Stochastic设置同时改shuffled order/dropout，不能识别唯一噪声原因，也不据小规模单池证明所有扩宽都应reset、rewarm或escape。候选构造、两种续训、选择预算与迁移回归都付费；horizon/regime不可信或收益不足时，保留旧checkpoint、已验clone/controlledrewarm及较长matched continuation，不由零步KL或初期loss批准新容量长期更好。<!-- source-family:SF-2026-ARXIV-2604-04281 -->

### 可复用初始化可以作为预训练约束主动学习

已训 checkpoint 的受控扩容适合已有模型要延后决定容量的场景；若目标 shape 尚不确定且会反复派生，可在预训练时主动学习 transfer interface。一个分支以 `W=ΣT⊗S` 的 Kronecker shared templates 与 size-specific scalers 间接表示权重，用结构化 prefix masks 暴露 depth/width 变化。派生目标先冻结 templates，按 width 截断或重复拼接并初始化 scalers，用少量目标数据适配 scalers，再解除表达约束进入普通训练。此时复用 artifact 是模板及目标重建规则，不是对任意 checkpoint 免费事后分解，也不是零数据迁移或取消目标训练。

主动约束换来多形状复用，却引入表达瓶颈、异构 operator 不兼容与目标重建/校准成本；需要合计预训练、target adaptation 和后续训练，不能用分钟级 scaler 适配代替统一总预算比较。受测 ImageNet、ViT/DiT 与 CNN 初始化不保证任意 LLM 或 operator 的迁移。单一目标已知、模板损害能力或重建不可靠时，从头训练及原 checkpoint mapping/rewarm 路径仍是合理共存与回退方案。

<!-- semantic-body-binding:SF-2026-ARXIV-2604-14769 -->

小模型的起点还可以从较大checkpoint中选择，而不只从随机参数或预先学习的模板派生：按目标规模选择连续层、head与FFN channel，用低预算进化搜索比较候选，再将选中的结构和权重导出为独立dense模型继续预训及蒸馏。[受限子网分支](https://arxiv.org/html/2510.07227v1#S4)把架构选择与权重继承分成两份资产；同架构随机初始化对照有助于区分两者，却不消除teacher原预训、fitness查询和被弃候选的费用。搜索反复消费的WikiText分数不能兼任独立最终验收，低保真选点也不保证长训练仍保持排序。原文9.2倍是选定目标下的token比较，不是同硬件全生命周期FLOPs或墙钟；更大teacher并非总更好，较低PPL和蒸馏也可能伴随下游平均分下降。基座/候选空间、继承映射、训练与teacher分布、KL支持及导出shape须共同保存，未闭印式不补成完整recipe；全部搜索、teacher/student前向、继续训练与独立质量回归均计费。目标结构、继承或净预算失配时，保随机小模型、已验checkpoint映射和普通CE/蒸馏，不由子网名称或少token批准无损压缩、runtime稀疏与服务提速。<!-- source-family:SF-2025-ARXIV-2510-07227 -->

### 初始化也可以只迁移非视觉任务训练过的内部参数

没有视觉checkpoint时，一个替代分支先让程序生成的符号序列经过随机且冻结的token lookup与位置表示，以masked-token目标更新Transformer的attention/MLP；随后丢弃符号lookup与输出head，再接真实图像输入和任务读出，完成图像训练。[受限视觉初始化对照](https://arxiv.org/html/2511.13945v1)复用的是内部参数起点，不是符号embedding已经成为pixel encoder，也不是免除下游图像训练。需共同保存有限序列生成分布、mask目标、可训练参数、移交/重置规则和图像训练recipe，分别比较随机初始化与其它预训资产。

这种预热有局部下游收益，也有结构打乱、WW序列或过长预热反退，以及Mimetic/FractalDB局部更好的对照；晚层权重可迁移不证明模型学到某个stack算法。原文WW的grammar分类与opening/closing mask说明存在冲突，因此不采用语法层级导致收益、唯一精确mask配方或“语义无关”的单因果。15k×256约3.84M程序序列训练曝光与约385M图像训练曝光不是独立图像数、等FLOPs或墙钟；不能将其换成普遍1%计算或28%图像可替代率。ImageNet ViT-B与小集ViT-T主训练各300epoch，另由ImageNet ViT-B checkpoint向小集fine-tune50epoch，三种模型/预算身份分开，GPU/precision/重复不确定性未披部分不补。数据生成/mask、预热及选参、全部图像训练和独立回归都计费；接口、结构分布或净质量费用不合时，保随机初始化、已验视觉checkpoint与普通图像训练，而非把额外预热默认当免费通用改进。<!-- source-family:SF-2025-ARXIV-2511-13945 -->

### Warmstart 是否节省训练，取决于迁移后的 Optimization Gap

从较小 checkpoint 扩容可以复用已有表示，却会改变宽度、深度、参数映射和 optimizer state。只有 warmstart 后到目标 loss 的剩余计算显著小于从头训练，并且扩容没有形成 symmetry lock 或能力回归，才构成真实节省；迁移方法、旧训练预算和新模型最终质量必须一起核算。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13405 -->

受限 scaling 实验不能保证所有架构和规模都受益。目标结构差异过大、迁移后长期停滞或最终质量低于 scratch baseline 时，应回退从头训练，或只复用数据与训练 recipe，而不是继承权重。

预训练还可复用一份**层间接口的训练环境**，而不只复用目标模型的旧权重。把深度切成连续层块，让每个训练任务只更新自己的块，其余位置由形状、嵌入和读出相容的冻结 aligner 填充，仍通过完整语言模型读出做 next-token 监督；并行任务之间不交换梯度，最后才按层序重组。各块可以独立排程，但相同 tensor 形状不能保证相邻块组合时仍处于熟悉的表示分布。[受限的 1.3B/C4 对照](https://arxiv.org/html/2608.13277v1#S3)中，冻结 aligner 改善冷拼接，但达到相同 PPL 还需全模型适配和更多 token，单次全计 FLOPs 反高。只有真实独立且接口相容的后续训练复用同一 aligner，才可摊销其准备费用；假定各块同时运行后缩短的理想关键路径不是同卡墙钟，也不等下游能力等价。重组接口、净预算或目标任务质量不合时，保留整网训练或原 warmstart。
<!-- source-family:SF-2026-ARXIV-2608-13277 -->

降低早期训练分辨率，还可以与保留高分辨率消费者分开：在每个stage分别训练较低分辨率coarse模型与较高分辨率dense模型，取前者的底部卷积和后者的顶部读出组成新候选，在后续stage逐步提高分辨率，最终回原分辨率继续训练。被复用的是带层/shape身份的两份权重，不是把两模型平均，也不是假定低分辨率已经保留全部目标信息；拼接后的中间表示与读出未必兼容，仍要支付适配和真实质量验收。

[Multi-Resolution Model Fusion的受限CNN对照](https://arxiv.org/html/2510.25170v1#S3)只支持这条训练分支，不以科学负载中的指标宣称科学发现或通用大模型加速。阈值/plateau决定stage，validation达标不等独立test同质；全部降采样/缓存、coarse与dense训练、并发分配、拼接和原分辨率finetune均计费，I/O排除项与整除删样本不混入算法净收益。降采样轴、接口或净质量费用不合时，保原分辨率训练、单分辨率warmstart与较简单schedule，不由更早达标批准无损继承或普遍扩展。<!-- source-family:SF-2025-ARXIV-2510-25170 -->

降分辨率也可以只改变同一模型的训练阶段，而不融合两份网络：前段在裁剪后缩小global/local views，转入末段时恢复原分辨率、重置optimizer dynamics，并加入Gaussian patch noise。[FastDINOv2的受限分支](https://arxiv.org/html/2507.03779v1#S3)使权重延续、优化器状态重置与输入支持变化成为三份交接，位置插值和固定batch也须配套，不能只继承checkpoint便视作同一训练状态。低res、reset与noise共变不识别唯一频率因果；作者ImageNet总epoch的200/250口径不齐，clean与部分corruption/检索亦退。前段显存下降不消除最终33.5GB峰值，全部两阶段、views制备/缓存、reset、noise及独立高分辨率回归都付费。输入、优化器或净质量预算不合时，保原分辨率课程、普通状态连续训练与可信初始化，不由早期低FLOPs批准无损预训、普遍鲁棒和全生命周期倍率。
<!-- source-family:SF-2025-ARXIV-2507-03779 -->

### 梯度不存在时，训练必须改写更新接口

反向传播适合几乎处处可微的网络；含离散跳变、硬事件或黑盒算子的模型中，真实梯度可能根本不存在，
继续套用 straight-through estimator 只是引入带偏 proxy。一个条件分支把目标分布与当前输出的差异
写成 optimal-transport 问题，用 forward-only 样本构造参数迁移，并把收敛声明收紧为固定离散分辨率
下的 stationarity。它获得对不可微组件的训练入口，却增加采样、transport 求解和分辨率依赖；可微
近似足够准确或规模化吞吐优先时，标准梯度仍更合适。现有理论与实验只覆盖论文定义的网络和有限
分辨率，不能外推为大模型预训练的通用替代优化器。
<!-- source-family:SF-2026-ARXIV-2605-01928 -->

不可微也可能只集中在复合目标的一块，而非整个模型都没有可用梯度：若目标为f(x)+g(Ay)+H(x,y)，f是凸函数且prox容易算、g是弱凸且Lipschitz的非光滑项、H有块Lipschitz梯度，难点可能是直接求g∘A的prox。一条[受限部分平滑分支](https://arxiv.org/html/2510.27156v1#S4)只用Moreau envelope替换g，先按A的伴随与平滑梯度更新y，再保留f的prox更新x；mu缩小减少平滑偏差，却增大梯度Lipschitz尺度、约束步长。平滑目标的小驻点残差不自动是原目标的小残差，原稿回转还依赖满行秩A及其最小奇异值；打印定理漏列该条件且常数不一致，这里不采用任意A的精确速率。应保存块分解、A、prox求解、mu/步长与原目标残差，支付内层求解、调参与独立任务质量回归；有限CPU信号/图像实验的penalty残差与更少迭代，不证明原约束精确满足或大模型净速。结构、条件或总成本不合时，保原可微目标、已验prox/分裂求解或普通训练路径，不将部分平滑当通用Adam替换。
<!-- source-family:SF-2025-ARXIV-2510-27156 -->

稀疏训练还须区分硬预算与连续penalty的求解对象：在全网box加最多s个非零的约束内，给定梯度提案可按各entry“保留相对置零”的误差收益排序，取全网top-s再clip；将l0换为连续近似则是另一份目标。[受限LAD/近端分支](https://arxiv.org/html/2511.21115v1#S4)中，前者单步欧氏投影不保证全训练全局最优，后者sigma趋零也只回到penalized relaxation，不自动等原硬s预算。统计最优估计还依赖iid/函数正则性、条件中位数识别与global argmin，不能把局部stationarity接成rootN推断。应保存全网参数/box、s与tie、penalty/sigma时钟、随机oracle和统计目标，未闭stepsize/导数口径不补完整recipe。全部反传/Jacobian、全参数排序/投影、调参与独立持出都付费，无benchmark不补净速；约束、识别或预算失配时保普通正则/已验prox、固定稀疏mask和真实质量回归，不由单步最优与渐近定理批准任意DNN可靠估计和高效可达。<!-- source-family:SF-2025-ARXIV-2511-21115 -->

找可训练子网时，还可以先冻结一份经过warmstart的权重、优化覆盖全网的连续随机mask，再将其硬化为top-k并继续训练，而不只按单权重saliency或每步硬投影选连接。[CTS的受限分支](https://arxiv.org/html/2512.07142v1)用Concrete relaxation获得软目标的重参数梯度，并按任务目标与sparsity梯度范数的移动比例调整penalty；它不是原离散组合目标的无偏梯度，也不保证全局最优或精确密度。若只在过密时调罚、过稀时不反拉，就须单验软硬gap、tie和最终实际密度，不能用期望mask直接验收硬子网。Dense teacher的reverse-KL又增加另一前向，只保初始输出不证明后续训练轨迹相同。Warmstart/rewind、原权重、mask/temperature、梯度平衡时钟与硬化/续训checkpoint须一并恢复；高稀疏下的局部质量-搜索费取舍不认证所有架构/指标胜，未用实际稀疏kernel也不能从少参数推出部署加速。全部warmup、dense/student前向与梯度、mask搜索/驻留、硬化续训和独立质量回归均费；密度、可训练性或净预算不合时，保固定mask、较窄已验saliency/LTR或dense训练，不由“近初始化ticket”批准零搜索费、普遍最优与任意LLM迁移。

<!-- source-family:SF-2025-ARXIV-2512-07142 -->

优化对象也可以是一份概率分布，而不只是一个参数向量：用历次分布位移和分布梯度能量更新采样步长，再由当前分布流或离散粒子消费者推进。这个接口允许将自动步长与具体采样器组合，却不让分布空间的凸性直接变成神经参数目标的凸性；理想Wasserstein位移、粒子按身份配对的距离上界与有限样本实际误差也必须分开。

[Fuse的受限构造](https://arxiv.org/html/2510.25315v1#S5)在forward-flow与forward-Euler使用不同离散化，后者还要核估未知score，不是单链零超参。其理论依赖声明的测地凸/光滑条件，mean-field网络或KSD的局部实验不自动满足；长参考链也只是数值参照。所有粒子、核/score、完整梯度、历史状态与选初值费均计，有限Gaussian/回归不认证大模型训练或普遍净速。几何、估计或总预算不合时，保已验固定采样器/步长、真实参考诊断与普通参数优化，不由“免调参”标签批准无条件收敛与生产质量。<!-- source-family:SF-2025-ARXIV-2510-25315 -->

无梯度搜索还可把整份网络视为一个optimizer粒子：按各网络的loss加权求consensus，再以位移和乘性噪声更新；若每网络又有许多neuron，就同时存在网络宽度M和候选数N两个总体。[受限双mean-field分支](https://arxiv.org/html/2511.21466v1#S3)先将每网络改写为neuron measure，再研究measure-over-measures，但去Brownian的OT构造不是原随机CBO的完整极限，无risk权的方差barycenter也不自动等同loss加权consensus。绝对连续、测地线和全局barycenter条件不能直接签有限原子网络的风险下降。粒子/任务分配、loss人口、权重与noise、OT解及离散步长须共同保存，分验最坏任务和真实泛化；共享候选不取消N×task评估。全部网络驻留/forward、consensus/OT、搜索与hybrid反传都付费，代码早公开不等论文正文早公开。条件、风险或净预算失配时保普通梯度、已验独立搜索与较小候选池，不由中位risk、存在性或无梯度名称批准全局最优、实测内存节约和LLM净速。<!-- source-family:SF-2025-ARXIV-2511-21466 -->

离散 categorical 变量也可以保留一个可微的采样代理，而不把 hard sample 的导数当真实梯度。对 factorized one-hot 分布加 Gaussian 噪声后，条件 posterior mean 有解析形式；用它驱动有限步 DDIM，得到近似且可微的 transport，再对目标函数求导。这里有三个不同验收对象：posterior denoiser 的闭式计算、有限求解器生成的分布，以及目标梯度估计的偏差；前者精确，不会自动让后两者精确。连续 extension 的选择也会改变梯度代理，即使它们在所有离散顶点上取值相同。<!-- source-family:SF-2026-ARXIV-2601-00781 -->

这个分支把 step grid 与松弛程度加入 estimator identity，每次梯度估计仍只需一次目标函数求值，额外步骤产生的是与该函数无关的 sampler 成本，而非免费更新。在特定 schedule 极限、固定其余 grid 与轨迹极限避开 decision boundary 的前提下，最后时刻趋近零反而使参数 Jacobian 几乎处处趋零；更接近 hard sample 不保证更可用的训练信号。因而应联合比较 bias、variance、目标质量与总成本，保留 straight-through、score-function 或其他已验证松弛；条件不成立或 sampler 成本不值得时回退原估计器，而不是据解析 posterior 宣称通用无偏梯度。

不可微组件还可以只承担真实前向，而把输入方向的反传交给另一份可更新代理：对输入线性的黑盒层，保留其真实输出进入后续网络，用低秩因子近似当前映射，再将下游误差信号经该因子的转置送回上游；设备自身的可调参数则另依赖有预算的扰动查询，而不是把输入 VJP 当作参数梯度。[一条受限混合训练分支](https://arxiv.org/html/2509.15113v1#S2)在设备参数变化后，以前后配置的差分作用和随机探针更新代理，使真实 forward、代理 backward 与设备参数更新成为三条必须共同版本化的接口。这不同于冻结基座上的 LoRA，也不让一个只能返回预测、不能调整参数的服务自动获得训练权限。只有真实映射对输入线性且代理准确时，该输入 VJP 才可能准确；低秩误差、设备漂移与包含非线性的整块替换都需另验，原印参数方向与随机 transpose 归一化未闭合的更新式不能直接作为完整训练 recipe。其有限软件模拟中，增加 rank 并非总能提高任务质量，替换更多语言模型层仍会增加 perplexity，数字更新参数减少也不等设备参数或常驻状态消失。应绑定设备配置与校准、代理因子/秩、下游误差身份及参数提案的真实验收，付清前后配置查询、全部随机探针、QR 与因子驻留、数字层反传和独立质量回归；模拟的可训练性不认证光学实机加速或净能耗。参数访问、代理质量或总查询费不合时，保留可微数字替代、冻结的已标定设备和原反传路径，不由局部梯度桥可用批准整条更新已正确完成。
<!-- source-family:SF-2025-ARXIV-2509-15113 -->

不连续的真实前向还可以保留，只在反传时选择有宽度的代理，而不假装hard spike有普通可训练导数。对脉冲单元，归一化fast-sigmoid代理改变阈值附近参与更新的输入范围；较宽代理可缓解深层信号消失，却也改变更新方向。[受限连续控制训练](https://arxiv.org/html/2510.24461v1#S3)另以近期reward及其变化调整宽度，并限制参数范围，这是一份随训练状态变化的估计器，不是相同loss的精确梯度或已校准探索噪声。与较尖代理的cosine接近零不能证明更新独立随机，较尖代理也不是Heaviside真梯度；归一化和参数链、前向状态、代理日程与实际任务目标须共同版本化。

代理有更新信号还不够，有状态模型若总在warm-up前失败，便收不到可学习长序列；另一条训练接口先让具备额外历史的guide支撑轨迹，再逐步交学生控制，并衰减模仿项，只在burn-in后的区间计算actor目标。它改变数据/状态分布而不授部署特权；零初始化也不等学生没有时序记忆。代理斜率、guide、BC与课程共同变化，有限threshold提速不能全归斜率，附录的普遍正bias推导亦不足以认证这份控制器。Guide制备/失败轨迹、replay与BPTT、全部调参和独立原任务/闭环回归都计费；部分真实轨迹误差/可靠性退步、无实芯能耗测量须保留。代理、长序列支持或净质量不合时，保固定已验代理、可信history模型/guide和独立controller，不由更大梯度、更高reward或原语能耗估计批准真梯度、稳定收敛与物理安全。

<!-- source-family:SF-2025-ARXIV-2510-24461 -->

### Gradient Horizon 可以从全局 BP 收缩为受控的 Block-local Objective

全局 backpropagation 让最终 loss 协调所有层，是端到端训练的标准基线；代价是必须保存跨整图 activation，并让深层信用通过完整反向链传播。显存成为首要约束时，可以在 block boundary 增加局部 readout，用局部 objective 与相邻统计训练当前 block，并把 gradient horizon 作为显式配置，而不是把“forward-only”误写成与 BP 等价的优化。

局部目标减少 activation memory，却牺牲跨层协同并引入 label/readout 依赖；不同 block 的 goodness 也未必对应全局任务质量。只在局部 objective、边界 state 和最终 evaluation 都通过时才扩大使用；失配时应增加可反传范围、混合全局 loss 或回退完整 BP。exact-v1 证据限 CNN/VGG、监督分类与作者硬件，不证明该分支可扩展到 Transformer/LLM 预训练、跨设备通信或获得 BP 等价轨迹。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-04346 -->

局部goodness持续增大，还须分开学到类别结构与只把activation整体放大。受限零均值Gaussian且正负只差各向同性尺度时，平方范数才与log-likelihood ratio呈仿射关系；各向异性需另一二次型，重尾下单个观测排序相同，也不使多个独立位置先累加energy等于逐位置LLR求和。[受限Forward–Forward分析](https://arxiv.org/html/2607.12501v1#S3)指出，成对softplus只看goodness差可奖励尺度膨胀，因而以负样本covariance定义whitened度量约束该自由度。只有负协方差度量随共同scale达到理想平衡才抵消尺度自由度；EMA/ridge不保证逐步严格不变。更好局部排序也不等全局表示已改善。协方差状态、分解/正则、额外负样本与最终任务probe都计费，有限CNN五seed的probe差额未决，不外推LLM。假设、数值条件或任务质量不合时，保原范数、较长反传/混合全局loss与独立评价，不由goodness上涨批准学到更强能力。<!-- source-family:SF-2026-ARXIV-2607-12501 -->

局部目标还可按树形边界组织，而不只沿原层链逐块截断：把输入与训练标签作为两端，逐层级采样区间中点的条件状态，同一层级的区间并行更新。[受限层级局部学习](https://arxiv.org/html/2606.21497v1#S3)在一阶Markov链及所需条件分布可得时有对数层级的后验分解；这不让任意深网的条件分布免费可算，也不是完整BP轨迹等价。实现以已知方差Gaussian和局部Taylor逆近似得到学习信号，新增边界模型/采样与误差；WikiText的完整路径PPL仍弱于BP，MNIST的未融合cell计时不能搬成LLM或最优fused训练加速。全部边界估计、局部反向、并行资源与最终任务回归均付费，近似、跨层协调或净预算失配时，保更长gradient horizon、混合全局目标与完整BP，不从log层级数批准总工作量或墙钟同步下降。<!-- source-family:SF-2026-ARXIV-2606-21497 -->

局部学习也可先优化activation，再更新weights，两次“收敛”并非同一条件。对固定权重、clamp输入与标签的线性edge-wise predictive coding，把自由activation写成z，能量为`||Dz+b||²/2`；最优推断只消掉b在`im(D)`内的分量，残差仍可落在`ker(Dᵀ)`。随后每条边的权重梯度还要乘其source activation：有残差却无活跃source，该边同样得不到更新。[受限线性分析](https://arxiv.org/html/2511.11092v1#S4)因此把“activation已到驻点”“局部weight可更新”与“监督任务已学会”分开；多样本梯度仍可相消，不由这两项非零批准全局进步。

Feedback的全局接线与初始化会同时改变残差位置和source能否被激活，相同单层weight norm不足以预测这份学习支持；反馈接近一致也可能带来慢推断，不能只按局部scale或loop数量选网络。D、边界与残差子空间随权重改变，有限toy中每步直接求最优activation的结果，不等实际多步推断已收敛，更不是全部PC或非线性网络的保证。Activation状态、迭代/最小二乘求解、每batch重置及权重更新与原任务回归均付费；目标聚合、边界、conditioning或净质量失配时，保更简单接线/受控初始化、显式迭代验收、混合全局loss与原BP，不由局部误差形式或更漂亮残差分解批准等价训练和普遍加速。
<!-- source-family:SF-2025-ARXIV-2511-11092 -->

输入与标签持续移动时，仅等待静态activation平衡还会让教学误差落后于它应约束的活动。一条受限连续时间分支给输入current增加近似前瞻项：先用较快低通状态a跟随当前输入f，再以f−a形成导数近似，驱动活动与误差的leaky动态，最后让误差和源活动共同更新权重。[Prospective-neuron的有限构造](https://arxiv.org/html/2511.14917v1#S2)不是提前获得真实未来输入，也不是取消反传；它改变教学信号的响应路径。需要记忆时，储存活动可保留慢积分，而教学/读出通路使用较快响应，不能把全部状态一并瞬时化便声称仍保留过去。Current/filter、膜与前瞻时间常数、误差反馈、数值积分及参数更新须共同定义这一训练接口。

残差变小不自动等于跟踪指定状态：对f(s)=s+s/(1+s²)，可以让s−f(s)指数趋零而s离唯一fixedpoint 0越来越远，故原一般perfect-tracking解读不能采用，还需真实稳定、branch与误差界。原低通修正项/复杂memory敏感度更新的打印不齐也不补成精确recipe；有限小型teacher-student与记忆任务只支持这个近似教学提案，持续塑性不等冻结参数时的exact BPTT梯度。错配可爆炸，微积分步数、test择学习率及可能见过的测试序列还限制质量与泛化判断；全部teacher、积分/额外current与反馈、synapse敏感度、搜索和独立任务回归均付费，不授GPU训练净速或生物实现。信号不同步、稳定/记忆或净预算失配时，保留较慢输入/显式收敛、普通BP/BPTT或已验截断更新，不让快教学响应替正确梯度、长期记忆与任务成功签字。
<!-- source-family:SF-2025-ARXIV-2511-14917 -->

按层顺序训练的局部目标，还要把梯度边界与可复用前缀分开定义：在当前层的输入处停止梯度，只更新该层及局部分类读出；此前各层在这一stage内冻结，才使同一输入的前缀activation有缓存资格。这仍包含局部backward，不是整网没有梯度；缓存还须绑定样本/增强、前缀参数与数值路径，换stage、输入变换或共同更新后不能沿用。若每个stage重新执行全部前缀，累计工作随深度增加，局部activation寿命变短也不等总前向更少。[Mono-Forward当前受限修订](https://arxiv.org/html/2511.01061v2#S3)的小MLP对照中，冻结前缀cache虽保持所测轨迹，却更占显存且没有更快；因而应分别验缓存正确性、容量与真实执行成本，而不由可缓存推净收益。

分阶段训练的停止单位也进入效率定义：给完整BP网络与每个局部stage相同的patience和epoch上限，并不保持总data passes、各层更新数或最终质量；把总pass均分给各stage，又会减少每层更新，不能继承各自收敛时的准确率。该修订在相近pass预算下测得部分A100/MLP能耗与allocated-memory优势，但有任务准确率退步；允许各自停止后，另一组更高质量又耗费更多总能量，不能将两组优点拼成一个更优工作点。应把辅助目标/读出、detach范围、optimizer与搜索、每stage预算和独立质量目标一同固定，分别验局部算子、整段训练及新任务回归；相同trial数不等相同搜索成本，较低平均板卡功率也不取消更长时长。质量、缓存或净预算不合时，保完整BP、较长gradient horizon或已验混合目标，不由较短反向链批准普遍低能耗、LLM扩展或同质量加速。
<!-- source-family:SF-2025-ARXIV-2511-01061 -->

冻结前缀的精确cache之外，还可用有损时效换取不断更新encoder时的复用：每批只为部分样本重新计算并反传，把新feature按item ID存入bank，其余当前项和历史序列读取旧feature，下游目标照常训练。这样可以让encoder与任务共同适配，却没有让所有历史项都获得当前参数处的完整梯度；新旧表示相似也不保证下游分数、credit或长尾质量不变。刷新比例、采样人口和当前梯度支持因此属于训练目标的实际身份，而不是纯透明加速开关。

[一项受限联合训练实现](https://arxiv.org/html/2511.10962v1#S3.SS4)还把本步新算的表示跨worker共享，再按ID替换当前批历史中的同item旧值；这只协调已命中的当步副本，不认证整个bank已同步、跨步feature无staleness或反向通信自动正确。应共同保存encoder/feature版本、ID与内容/预处理、刷新和缺项策略、前反向/跨rank复用及实际服务读出，分别验覆盖、时效、真实任务和总费；0.95平均cos或高覆盖不能代替这些验收，降低刷新率仍有质量退步。源特征制备、完整bank驻留/通信、join/序列读取、抽样训练和新旧/长尾回归都计费，少做encoder不保证整个模型更便宜。内容/版本支持或净质量预算不合时，保冻结encoder的匹配cache、较密刷新/真实重算与原任务路径，不把“端到端”或同批一致批准全历史精确训练和无损服务。
<!-- source-family:SF-2025-ARXIV-2511-10962 -->

局部更新也可以只改变每层输入的坐标，而保留原任务的反向传播：在权重前加入独立矩阵，按当前activation的去相关目标局部更新，再由原BP更新任务权重；推理发布时将两个线性映射相乘融合。[DBP-MAE的受限分支](https://arxiv.org/html/2510.14657v1#S2)因此不是用局部loss替代全局目标，也不因能融合就免去训练时矩阵、统计和学习率状态。Encoder与decoder的可用位置不同，固定局部学习率与衰减主学习率还可能在末期失配；较少epoch到达阈值，也不等每epoch更快或最终质量总更好。应共同保存局部矩阵、更新顺序、主/局部schedule与融合权重，计入调参、统计和完整训练验证；数值、坐标或净费用失配时，保留普通BP、较小局部更新或关闭该支路，不从小数据视觉实验批准通用预训加速。

<!-- source-family:SF-2025-ARXIV-2510-14657 -->

对共享权重的looped模型，还应把“截断丢掉多少原始梯度”与“训练最终损失多少质量”分开。可以在冻结checkpoint上对同一held-out序列比较full与最后k轮反传，但per-sequence normratio、batch平均/clip后比例和loop-only比例不是同一量；训练继续后这些读数也会移动。有限预注册fine-tuning对照没有让冻结丢梯度比例稳定优于只看k的简单预测，Adam对缩放与方向的处理又不同，因此它只诊断当前credit损失，不能独自选择窗口或保证固定算力更优。应绑定probe、文本、checkpoint、clip/optimizer与反传窗口，再按匹配预算验真实质量；探测或预测失配时保留更长窗口、原完整BP与直接小规模对照，付清全部探测和训练费用。 [受限原文](https://arxiv.org/html/2610.28871v1)。<!-- source-family:SF-2026-ARXIV-2610-28871 -->

循环模型的训练还可能需要近似前向状态，而不只是截短反向链。若每生成一个离散token前，都把当前位置的末层hidden再作为输入计算一次，直接按部署顺序训练长序列会产生串行依赖；可先从原token序列得到一份hidden估计，再把原token与上一轮hidden交错，在同一次因果forward中并行更新各位置，经过有限轮后，只在相应hidden输入位置计算next-token交叉熵。训练中的旧hidden是更新提案所依赖的状态，不能当作已经完成顺序推理的精确值；复用原token的位置编码也不消除序列变长与额外forward。[有限预训练对照](https://arxiv.org/html/2509.23184v1#S3)支持这种Jacobi式训练分支，但小模型上相邻迭代差变小，不证明任意输入收敛或更多latent计算始终改善质量。它改变参数容量、每token计算与训练并行度的取舍，不把连续hidden认证为可读推理过程；全部初始化、交错序列、跨轮状态与前反向、部署额外步骤和质量回归均付费。训练近似、状态支持或总成本不合算时，保留固定计算预算、普通next-token预训与直接匹配的较大模型对照，不由少参数或较少原始训练token签发净降费。

<!-- source-family:SF-2025-ARXIV-2509-23184 -->

缩短gradient horizon并不自动减少每层算子的费用；还可把hidden activation改为随机二值，让后续乘加在合适硬件上变成按bit选择权重再累加。[受限forward-forward分支](https://arxiv.org/html/2507.06461v1#S4)同时保局部监督与固定读出，另用共享权重、不同bias的多个binary单位扩展表示；这是改变训练模型和采样路径，不是把原BP网络无损量化。首层实数、normalization、局部导数、额外tiles和最终classifier仍须计入，移除或移动BN还会改变目标/质量；更多采样也非免费。应分别验credit路径、表示容量、真实算子/访存和最终任务，软件分类与硬件能耗估算不能混作设备实测。质量、近似或硬件支持失配时，保原实数局部学习、混合全局loss与完整BP，不由二值或p-bit名义批准通用低能耗训练。
<!-- source-family:SF-2025-ARXIV-2507-06461 -->

### 前向精确不要求每次反向都稠密

局部目标或截短反传会改变credit范围；另一条分支保留完整dense attention的forward，只在backward开始后读取已经得到的输出梯度dO。先按query块的Frobenius norm评分，用最小能量尾的预算决定目标保留数量，再以 `q_m=min(1,λ c_m)` 抽取块；保留贡献乘 `1/q_m`，为零的tile在加载Q/K/V前跳过。固定forward和非零贡献的正保留概率下，每块条件期望恢复原梯度，但δ只决定期望保留量，不保证每次实际丢弃能量都低于δ；dO norm也只是贡献重要性的代理，不是参数梯度误差界。无偏估计不意味着同一Adam轨迹、低方差或相同训练质量；该训练分支仍交付普通dense模型，不把训练稀疏继承为部署稀疏。

[受限长窗微调对照](https://arxiv.org/html/2610.31911v1)在相同backbone、数据顺序和步数下支持这条分支，但主要利用final-assistant/text-only监督下的梯度集中，不证明全token预训练同样稀疏。固定反向时间的规则消融同时改变自适应保留量和随机重加权，不能把全部收益单独归给其中一项；更激进的δ使文本退步，语音还可发散。所有评分/排序、概率求解、fp32块权重网格、packed序列padding、完整训练与质量回归均计费；H200受测8K到32K的完整step收益小于attention backward收益，不授其他硬件或服务SLO。梯度不集中、方差/质量失稳或selector开销不值时，保留dense backward与原训练，不由dense forward或估计无偏批准等质量和净降费。<!-- source-family:SF-2026-ARXIV-2610-31911 -->

另一条受限微调分支不是为每个 attention tile 构造无偏估计，而是保持前向结果不变、随机让整个 Attention 或 FFN 残差子支路的输出停止反传，恒等旁路仍传梯度。其参数更新不同于普通 BP；按各子层保留概率调整学习率，也不恢复上游被略去的 Jacobian。[DropBP v1 的方法和训练对照](https://arxiv.org/html/2402.17812v1#S3.SS1)用梯度扰动敏感度分配各子层丢弃率；LoRA、QLoRA 和全量微调要各算自己的激活驻留和训练成本，较高学习率下均匀丢弃还有不稳反例。敏感度探测、全部前向和最终质量回归均付费；若优化器、梯度方差或质量不合，保留完整反传，不把少算反向当作无损。<!-- source-family:SF-2024-ARXIV-2402-17812 -->

即使保留原前向，减少反传开销也可以分别选择输入梯度和权重梯度的计算路径。[HLQ v1](https://arxiv.org/html/2406.15102v1#S6)为线性层的 `dX` 在输出通道收缩维对两个操作数成对作完整 Hadamard 变换，再做低位乘法；为 `dW` 则沿样本或位置收缩维只保留一部分 Hadamard 基底，再用较高位宽求积并反量化。前一条保全该收缩维但改变乘法数值，后一条投影会舍弃部分更新信号；论文分别对照两路的误差和训练表现。为反传保存的输入还可另行压缩，显存收益按该驻留策略核算。变换、量化及相应 GEMM 的形状约束同样计费；测得的算子时延与完整训练步、早期稳定和最终质量须分别检验，失配时保留原反传。<!-- source-family:SF-2024-ARXIV-2406-15102 -->

压缩训练的状态还可以改变bit的参数化，而不只删掉连接：若为每个weight的每一bit都建立可训练变量，量化目标本身可能放大gradient与optimizer驻留。一个替代分支保留原连续weight，通过相邻精度的量化残差提出低位稀疏正则，再按层敏感度周期性决定每次减少一位或两位，达到目标后转普通QAT。[MSQ的受限视觉训练](https://arxiv.org/html/2507.22349v1#S3)说明训练表示也是资源选择；Hessian-trace乘量化误差与跨层均值阈值只是剪位启发，不是联合最优精度证明。

这份选择不让最终mixed-bit权重自动成为可执行kernel，也不等于全部模型内存按trainable变量同比缩小。原整数bit、归一量化与连续残差公式的记号未完全闭合，本章不据此提供可运行量化配方；较少训练状态的独立比较仍可保留。相近峰值显存下调整到不同最大batch的训练倍率，不是固定batch、等质量或完整项目净速，某些质量分项仍退步。原checkpoint、Hessian估计、全部QAT/搜索、导出layout与独立质量回归均付费；数值接口、质量或预算不合时，保普通QAT/固定精度与原参数表示，部署收益再交执行层实核。<!-- source-family:SF-2025-ARXIV-2507-22349 -->

已有浮点 checkpoint 若一开始就改用硬符号前向，即使在反传放宽近似，前向看到的数值也已突变。[一条渐进分支](https://arxiv.org/html/2508.06974v1#S3.SS2)保留连续的主权重，在前向施加由近似线性逐渐趋硬的软符号变换，后向使用该变换自身的导数，而不是为硬符号另外套直通估计；完成适配后才把权重以硬符号和相应尺度交给执行端。初始化与尺度补偿仍有单独作用，不能把整套训练收益全归匹配导数。受限 SmolLM 对照中，二值适配平均得分优于直接二值，但仍低于原浮点模型。整个适配、尺度和留存权重都要计费；若精度退化或导出不满足条件，保留混合精度或原 checkpoint，训练期平滑与名义一位均不批准等质量或推理净速。<!-- source-family:SF-2025-ARXIV-2508-06974 -->

### Dynamic Sparsity 的 Topology Update 也是 Training State Transition

Dense training 或静态 mask 让一组参数持续积累 Adam moments，状态身份简单且恢复路径成熟；dynamic sparse training 周期性 prune / regrow 后，新激活连接没有历史一阶、二阶矩，却若沿用全局 late-training step，首次更新可能远大于成熟参数。此时 loss spike 的 owner 不是 collective，而是 `mask/topology revision + regrowth initialization + local optimizer timestep/moments + learning-rate phase` 这一组训练状态。

一个受限稳定分支是在 regrowth 时重置新参数的 local timestep，并让它们经历独立 linear warm-up；随后再按 density 调整目标 learning rate，以补偿稀疏层有效 fan-in 和 warm-up 带来的保守更新。若目标还包括训练内存，gradient、Adam moments 和 timestep/index metadata 只为 active parameters 保存，并用 block-wise metadata 摊薄索引开销。mask 与 active-index owner 必须和 optimizer-state owner 原子迁移，否则 resume、regrowth 或 checkpoint restore 会把旧 moment 绑到错误连接。

它以 topology/update metadata、稀疏 kernel 适配和局部 schedule 复杂度换取较小的 cold-start spike 与 active-only state；random regrowth、density rule 与 optimizer warm-up 都是需要单独消融的分支，而不是 dynamic sparsity 的通用定理。论文只在 Adam、披露的 LLaMA/C4/OpenWebText、unstructured 与简单 block sparsity 范围内支持该机制，局部 smoothness 分析也不等于全局收敛或实际硬件加速。结构化稀疏未被 kernel 支持、非 Adam optimizer、拓扑变化不值得其控制成本或恢复一致性优先时，应保留 dense training 或静态 sparsity 作为 correctness fallback。

<!-- source-family:SF-2026-ARXIV-2606-00888 -->

稀疏状态还需落实到算子实际物化什么：若从初始化起只保存支持集中的权重/索引，forward 与 backward 直接在该 COO 支持上执行，就不必为缺边生成 dense 权重或完整梯度；缺边没有梯度，也不能把这份梯度当自动 regrow 的全梯度依据。[SNACK 的受限对照](https://arxiv.org/html/2610.04093v1)支持 small-batch、高稀疏条件的内存分支，不证明全模型更快；较大 batch 有另一稀疏库适用域，所测 output/gradient 误差约 1e-4 也非 bit-exact。GPT-2 仅部分 projections 稀疏，完整训练仍更慢/耗能，极稀疏全推理也未胜 dense；初始化器差异还限制逐seed对齐。索引、初始化、全部算子与质量回归均计费；内存并非瓶颈、支持需动态增长或净费用不合时保留 dense、成熟稀疏库及原 topology-state 协议，不以省物化批准端到端加速。<!-- source-family:SF-2026-ARXIV-2610-04093 -->

稀疏训练还面对另一种约束：optimizer 的连接身份正确，不代表矩阵已经满足硬件支持的物理 pattern。对 FFN 的 forward/backward 六个 GEMM，可以分别选择稀疏 weight 或 activation，而不要求所有算子使用同一稀疏对象。一个受限分支利用 SquaredReLU 的 activation sparsity，将上投影的列离线聚类，再用 token router 和 batch 行重排，让相邻 token 共享可由稀疏 kernel 消费的 pattern；weight 则采用结构化 2:4。这里的列分组、路由和重排拥有执行布局，前述 prune/regrow 与 Adam state 拥有优化轨迹，两者不能用一个 mask revision 混为同一保证。[原始证据](https://arxiv.org/html/2602.06183v1)支持这种 operand 与布局协同，不证明任意自然稀疏 activation 都能直接加速。

训练阶段也不必全程采用同一执行点：dense warmup 后先用 sparse operand 节省候选计算，再留下 dense phase 恢复质量。作者的 LLaMA3-1B/7B、DCLM 与 H200 实验显示恢复预算依模型而变，更激进的 sparse phase 会退步；这不是全任务无损的保证。列聚类、router、packing、行重排以及恢复训练都必须进入总成本，微核测量加 FLOPs/roofline 估算不能替代完整训练墙钟，假定的通信重叠也需另验。pattern 不匹配、布局成本抵消节省或质量恢复不足时，保留 dense training 或已验收的静态稀疏路径，不以预测倍数作发布条件。<!-- source-family:SF-2026-ARXIV-2602-06183 -->

目标若是压缩已有 checkpoint 而非持续 prune/regrow，也可冻结原 θ，只训练组件的确定性非负幅度 mask：forward 用 ReLU(z) 缩放 head/channel 输出，另用退火 retention score s∈[0,1] 估计保留数量，并在后者上施加预算与二值化代价。Forward 幅度可以大于1，不能把它与是否保留的计数混成同一变量；训练后删除零幅度组件、将非零 scale fold进权重，再交 compiler验实际shape/layout。[DDP 的有限对照](https://arxiv.org/html/2603.08065v1)提供这条 mask-only 分支，但有限退火与近似 sparsity不认证每次精确 hard budget，margin separation、阶段求解与STE条件也不授实际全局最优。Dense head/channel 与 MoE expertchannel 的作用域、预算分组、退火/乘子、distillation teacher和最终artifact均须绑定；冻结大权重不使teacher/student双forward免费，也不把规整pattern自动变成kernel收益。Deterministic对照同时改变regularizer/binarization，局部增加mask幅度和KD的收益不授唯一因果或质量无损；更细的layer/expert预算仍可能牺牲质量。全部mask训练、teacher/KD、超参搜索、physical removal/folding、目标backend与独立任务回归均计费；数据、预算或硬layout失配时回dense、较低剪枝或原stochastic mask/恢复训练，由质量与完整runtime验收，不由soft保留数或平均吞吐签发发布。<!-- source-family:SF-2026-ARXIV-2603-08065 -->

压缩已有 checkpoint 还可以同时更新全部权重，而不只训练冻结权重上的 mask 或逐层重构原激活。[一条受限全模型分支](https://arxiv.org/html/2510.01650v1#S3)直接用 next-token loss 约束训练 dense 参数 x，另由稀疏变量 z 承担投影、dual u 传递两者不一致的压力；中间 x 不必已满足硬稀疏预算，导出时须确认真正被消费的状态。用 Adam 二阶统计提出加权投影，会改变欧氏投影的几何，统计量也不自动等于损失 Hessian；辅助 z/u 的低精度驻留与重物化，又不同于把最终权重量化成推理 kernel 格式。印出的 limit-point 驻点论证不能直接覆盖这整套有限实现：加权投影、量化残差、求解精度与更新时钟均须另核，连续稀疏集合也不能当作有限集合补齐证明。更多数据上的 NTP 优化可改善局部高稀疏质量，但低数据预算的逐层重构仍可能更合理，半结构化模式亦有反退，不授所有 pattern 优胜。全部数据、全模型前反向、x/z/u 与 optimizer 驻留、评分投影、量化重物化、通信及质量回归都计费；目标、数值或总预算不合时，保留逐层方案、较低稀疏率或原 dense 资产，目标 kernel 和完整生成质量仍由执行层分别验收。
<!-- source-family:SF-2025-ARXIV-2510-01650 -->

投影的“精确”还须说明目标集合和距离：先按column norm分配满足l1预算的radius vector，再逐列clip，得到的是这份固定半径product balls上的精确Euclidean投影，却未必是原global mixed-norm约束的最近点。[Two-Stage Clipping的受限分析](https://arxiv.org/html/2610.38598v1#S3)将l1∞的可行近似与这种条件精确性分开；l1,2径向缩放则是已有精确情形，不把它再算新增机制。误差界含真正精确投影或threshold差，不是无需求解便可用的小误差证书；一般复杂度O(nm+m logm)，只有相应维度条件下主要随nm个矩阵entries线性，非sequence attention线性。A100/PyTorch Gaussian operator计时不测LLM训练质量、稀疏kernel吞吐或能耗，列预算/几何与优化器的实际交接还须验证。求norm/排序、全部投影/训练与真实目标回归均付费；约束语义、近似误差或净收益不足时，保原精确求解、更简单clip或已验较松预算，不从可行或局部算子更快批准整体训练等价。<!-- source-family:SF-2026-ARXIV-2610-38598 -->

### Residual Path 也可以成为随 Depth 与 Time 演化的训练状态

普通 Pre-Norm/Post-Norm 与静态 residual scaling 在第 0 步就决定所有 branch 的参与方式；Learning-rate warmup 则统一控制参数更新幅度。模型更深、更窄或拓扑更敏感时，这两个旋钮未必足以表达“不同深度何时应承担完整变换”。一个实验性分支让 residual branch scale 同时依赖 layer 和 global step：训练早期网络接近 identity，再按明确顺序逐层激活。

```text
layer index + global optimizer step + schedule revision
-> residual scale alpha(layer, step)
-> forward contribution and backward path
-> full branch activation
```

它以延迟深层学习换取早期稳定性，也把 schedule、layer mapping 与 resume step 提升为 checkpoint 语义。恢复到错误 step、改变 layer 编号或没有同步 optimizer state，都会改变实际 training trajectory。过短 schedule 没有隔离效果，过长则可能欠训练深层；浅层优先、等序或反序也不是无关实现细节。

这个分支不会否定 Pre-Norm、受控 Post-Norm、DeepNorm、静态 residual parameterization 或 LR warmup。成熟 recipe、较宽模型和恢复简单性优先时，旧方案仍更合理。长期原则是：**Residual topology 定义可学习路径，schedule 定义路径何时活跃；normalization、initialization、optimizer warmup 与 branch activation 不能互相冒充。**

输入依赖的采样变换还须分别验前向坐标与反向尺度：offset由当前feature产生时，梯度既走插值kernel，也走offset生成器，不能沿独立随机warp的分析默认二者解耦；skip未同步warp还会把不同坐标相加。[受限SelfWarp对照](https://arxiv.org/html/2511.20800v1#S3)用变换前normalization、较小初始化或detach作不同取舍，detach也删除一条可学习路径。连续bijective warp的Jacobian体积因子不是一般正交/伪逆保证，离散插值、越界padding和多对一更须另核。输入/坐标、offset producer、边界规则及实际gradient路径须同训练版本保存，分验尺度、表达与真实任务；全部插值/skip、双路径反传与独立回归都付费。坐标、稳定性或净质量不合时保固定grid、可信norm/warmup或较小offset，不由连续式、少参数或单架构精度批准任意warp无损和训练普遍稳定。<!-- source-family:SF-2025-ARXIV-2511-20800 -->

### 不保留反向图时，更新仍须可复算

前面的完整或局部反传都还保留某种可求导路径；若不展开时间反向图，或只能查询 forward score，就必须选择另一份梯度估计与状态合同。下面依次区分在线敏感度递推、零阶查询与混合更新；有效条件、额外费用和失败回退留在对应机制旁，章末 Review notes 只保存来源与审阅记录。

跨时间 credit 也不一定靠保存展开后的 backward graph。另一条在线分支保留状态对参数的历史影响矩阵，再用本步局部 Jacobian 递推并与即时误差信号相乘；若采用 predictive coding，Jacobian 与误差还在经迭代推断的 hidden state 上求值，而非直接复用 feed-forward 状态。[tPC-RTRL 的受限构造](https://arxiv.org/html/2602.18131v1#S3)把历史影响与当前状态推断分开，不是黑盒零阶估计的直接升级：理想 inference 收敛、预测编码目标与普通 BP 目标的差异，都限定了所谓 exact 的对象；实际近似和推断迭代另需验收。它省去完整时间反向图，却增加 influence state、局部导数与迭代成本，多层扩展也有状态规模压力，不能由在线更新推出低能耗或更快训练。4.3M 参数 LRU、冻结 FastText 的 WikiText-2 和有限翻译对照只支持该条件，预训练词向量曝光、目标与预算差异不被 PPL 吞掉。推断不收敛、影响矩阵过大或质量失败时，BPTT、截断反传与可验证的一阶更新仍合理；确实只能查询 forward score 时，才转向下述零阶分支。<!-- source-family:SF-2026-ARXIV-2602-18131 -->

保留在线 influence state 时，降低导数传播成本不一定要同时剪掉模型的前向连接。一条受限分支保持 dense 权重和前向状态演化，只在历史敏感度递推中保留部分 recurrent Jacobian 路径；本步参数对状态的直接贡献仍计算，再以稀疏 transport 近似过去影响。这改变的是 credit-assignment estimator，不是模型容量或前向可见范围；mask、路径数与恢复身份须和训练状态一起保存，也不能由少算导数直接推出梯度无偏。<!-- source-family:SF-2026-ARXIV-2603-15195 -->

这种分责在持续获得误差信号的小型循环任务中可用更少传播路径保留部分适应能力，却可能在延迟反馈、更大 hidden state 或失配选择时失效；原文的 log-gap recovery 不是 MSE 改善百分比，固定路径数也没有跨规模保证。其 ViT 实验改用每次前向重采样的 head stop-gradient，不等同循环网络的固定 mask。路径选择、近似偏差、influence state 和真实实现成本继续验收；masked dense 运算不自动获得按路径比例的实机加速，质量或完整运行费用无收益时，完整 RTRL、BPTT 与明确截断的反传仍是合理退路。<!-- source-family:SF-2026-ARXIV-2603-15195 -->

<!-- source-family:SF-2026-ARXIV-2605-28760 -->

无法或不愿保留 backward graph 时，zeroth-order fine-tuning 可用成对参数扰动的 forward score 估计更新方向；它把训练的主要成本从反向传播转成多次推理。Optimizer owner 仍必须拥有 perturbation seed、objective、direction estimate 与 update commit，推理 runtime 只能作为批量 forward executor，不能因执行请求而取得参数更新权。

这条分支减少 autograd/activation state，却增加估计方差、forward 次数、参数同步和对噪声尺度的敏感性；维度很高或 objective noisy 时可能比反向传播更贵、更不稳定。梯度可得且显存允许时，一阶优化仍是默认；黑盒、低内存或少量可训练参数场景才值得尝试。exact-v1 的系统结果只属于披露模型、任务与硬件，不证明 serving engine 普遍能高效替代训练 runtime。

零阶查询的方向还可以由当前目标相关的activation提出，而不总在全部参数轴上均匀扰动。[一条受限偏好优化分支](https://arxiv.org/html/2611.20635v1#S2)以chosen与rejected响应的层输入差构建低秩basis，只在线性层这份支集中采样；momentum保存为低秩系数，basis刷新时先将旧系数投到新坐标。它把目标几何与持久optimizer状态接起来，不证明差分basis含完整DPO梯度，丢弃方向也不能靠旧momentum补回。提basis的activation须先读再释放，每步一轮提取加两轮扰动forward，BF16损失差还受扰动尺度影响；省反传内存不等更快或更少总费。单1.5B/一偏好集与模型judge近均衡不是和一阶等效；全部basis/poweriteration、坐标投影、参数恢复与独立质量回归均费。子空间、数值或净质量失配时，保各向同性零阶、较简单adapter或可用的一阶DPO，不由低rank和少activation批准无偏更新与普遍训练加速。<!-- source-family:SF-2026-ARXIV-2611-20635 -->

缩窄可更新的子空间，与只改变探测方向的概率是两个选择。后一种仍可在全部参数方向上采样，但给不同方向分配不同的扰动尺度。一条[零阶优化的有限对照](https://arxiv.org/html/2511.07971v1)给每个曲率近似块的正阻尼底座加上秩一项；扰动协方差取这个曲率块的逆，因此是在各向同性协方差底座上减去一项秩一修正，仍为正定。低秩描述的是修正，不限制模型只能在低秩子空间更新。同一批多次前向的损失及留一基线共同更新参数和方向分布。这不等于 LoRA。因而要把新增协方差状态和整次运行的显存峰值分开，也要分别衡量达到目标所需的前向次数与墙钟。两项报告的达标对照中，累计前向次数都最少，但平均用时都不是最快；当方向估计或前向成本不合算时，仍可保留各向同性探测或使用可用的一阶路径。

<!-- source-family:SF-2025-ARXIV-2511-07971 -->

Forward-only资源也可以只帮助估二阶scale，而不替代训练梯度或取得更新权：训练端仍以真实标签计算一阶方向、保存optimizerstate；辅助pool在同parameter snapshot、curvaturebatch与固定自产pseudo-label上做成对扰动，将方向量汇聚后再平方回传。[受限ZO-Curv分支](https://arxiv.org/html/2611.02688v1#S3)所得是带q相关阻尼/trace偏项的Gauss–Newton–Bartlett对角近似，扰动趋零也不是无偏真实Hessian；实际momentum/EMA与陈旧scale不能直接继承无momentum确定梯度的条件下降结论。批次/label共同性与伪码逐worker抽样的协调尚未闭，不据此补可部署分布式recipe。主walltime只计trainingcriticalpath、排并发curvature资源，真实4+4H100也不是同四卡预算；一stepoffset近似和同step小batch不分别证明任意陈旧免费或同token等价。每轮2q forward、snapshot/回传、EMA及闲池占用、服务抢占/隔离和下游回归都要结算；q、snapshot或负载失配时保普通FO、低频真实curvature刷新或已验专用workers，不以idle名义、正scale或训练端较快签发全cluster净速与servingSLO。<!-- source-family:SF-2026-ARXIV-2611-02688 -->

零阶与一阶也不必按整模型二选一：对冻结主干上的低秩adapter用有限差分，把易保留梯度的分类head交给一阶更新，分别承担低内存适配与分类边界可塑性。[ZO-FC的受限分支](https://arxiv.org/html/2510.21019v1#S3)因此改变的是参数角色和梯度路径，而非证明零阶普遍找到更平坦或更能泛化的解；分类实验也不自动覆盖生成式LLM全参数训练或端侧部署。应绑定两组参数、更新顺序、扰动尺度、forward次数与head激活/梯度状态，不能把无主干backward当整条训练零梯度内存。有限差分噪声、head过拟合或总费用不合时，保原一阶adapter、固定head或纯零阶基线，并在相同数据/预算下验收，而不由两种优化器混用签发普遍优势。

<!-- source-family:SF-2025-ARXIV-2510-21019 -->

一阶与零阶还可以按数据访问资格分工，而不只按参数角色拆分：在公开数据上计算普通梯度，再让私有数据只通过逐样本裁剪、加噪的标量查询影响更新。公开梯度可以与私有方向估计混合、构成有限探测子空间，或提出几份更新供私有损失择优；它提供方向先验，不取得私有标签真值，也不让这些查询免于组合会计。子空间遗漏会丢方向，非正交basis产生的GGᵀ又不同于正交投影；匹配扰动估计的范数也不等保持无偏均值。

[PAZO的受限分支](https://arxiv.org/html/2511.10859v1#S3)展示这三种消费方式，效用依赖公开/私有梯度关系，而不是仅有一份叫public的数据便成立。应分别保存公开集资格及预处理、private邻接/抽样、每次clip/noise与全部查询/选择，另核数据依赖词表、调参和发布的隐私范围；更新机制的DP说明不自动保护此前或额外私有访问。无private backward仍支付public AD、方向/QR、全部候选求值、会计与训练/验证费，单迭代最大倍率不代表同质量总费。先验、支持、会计或净质量不足时，保普通可信DP-SGD、已验private ZO或不发布，不从低维、少反向或局部小epsilon优势批准完整隐私证书与普遍净速。<!-- source-family:SF-2025-ARXIV-2511-10859 -->

隐私优化的几何还可以先从公开辅助数据取得，而把私有样本的影响限制在另一份坐标合同中：用公开集估计的正定曲率形成逆平方根，将每样本梯度变换后裁剪、加球形噪声，再经同一逆平方根映回参数空间。[DP-NGD的受限分支](https://arxiv.org/html/2607.05866v1#S3)因此把公开先验、私有敏感度与最终更新分开；给定这份映射，噪声均值下得到逐样本自适应裁剪的预条件方向，参数噪声协方差也随逆曲率改变，不是未裁剪自然梯度或完整收敛证明。公开集须确实在private邻接之外；刷新若读取当前DP参数，应按既有已发布状态条件化组合，而不是声称整个映射与训练数据绝对独立，额外私有选参/验证亦不能借post-processing免会计。小特征值可放大噪声和位移，谱下限只给明确条件下的上界，不能用两个上界的比较证明实际步长优于SGD，更不让动态降低下限继承全程硬保证。应绑定公开资格、曲率/factor与刷新、clipping坐标、抽样/噪声、会计和最终参数；公开OOD曲率的效用须另验，少steps会同时改变noise预算，某CIFAR条件总墙钟反而较长。全部公开制备/曲率分解、逐样本投影、私有训练/会计与独立效用核验都付费；先验、数值或净质量失配时，保普通DP-SGD、已验固定预条件器或不发布，不由曲率对齐、低参数位移或有限图像分类胜出批准完整隐私证书、LLM净速和通用稳定。<!-- source-family:SF-2026-ARXIV-2607-05866 -->

成对有限差分之外，还可以在同一基准参数周围独立采样一群全参数扰动，以各候选的完整生成reward标准化后加权扰动方向，最后一次提交群体更新；这不是逐token的policy-gradient，也不要求每个正扰动都有负扰动配对。为了不保存整群噪声张量，可把随机seed与参数遍历顺序作为扰动地址，逐层原地加扰后做forward，再用相同地址重建噪声恢复基准，汇聚时再次重建各方向；模型副本、RNG、基准revision与更新提交必须保持一致。它省掉backward图，却仍支付全部候选生成/评分、逐层噪声、P份模型与最终参数广播，群体score归一也不保证原目标梯度无偏。[受限v1可行性](https://arxiv.org/html/2509.24372v1#S3)没有闭合零reward方差、伪码累加与浮点加减还原的全部情况，长度reward口径及微型评估也不足证明普遍优于RL或免疫reward hacking。恢复、质量或总费用不合时，保留可信基准、成对零阶方案或可用的一阶更新，不把无backward当作无状态训练。

<!-- source-family:SF-2025-ARXIV-2509-24372 -->

群体更新不要求先找到一个比基准更好的完整候选：所有扰动模型都低于parent，也仍可能从它们的相对reward中得到有用方向，再以不同于扰动半径的步长提交聚合结果。[ES Paradox的受限对照](https://arxiv.org/html/2611.04113v1#S3)观察到这种情形，缩小到相近提交幅度的best-of-N仍弱于所测加权聚合，因而候选单体最高分、扰动尺度和新parent质量应分别记录。局部下降二次曲率可使一群扰动的平均reward下移，而群内差异仍带方向信号；这不是每个更差候选都值得保留，也不保证每次提交、所有任务或heldout质量改善。

扰动太小可能让有限reward分辨率与噪声掩盖差异，太大又会跨越可用的局部方向与曲率范围；增加population可降低部分聚合噪声，却支付更多完整生成/评分，不把某次plateau当通用最优N。原理论用population moments近似sample标准化，实际群内归一会耦合候选；独立噪声、局部曲率、非零reward方差及步长条件未核时，不能直接继承精确集中或全局最优扰动公式。需连同parent监测、全部试探/重建与旧新任务回归结算预算，质量或净收益不合时回较保守σ/步长、已验零阶或可用的一阶更新，不由“全部候选更差仍能学”批准任意高维模型低成本训练、无遗忘或安全。<!-- source-family:SF-2026-ARXIV-2611-04113 -->

提出零阶候选的扰动强度，也可以由正在被选择的网络本身产生，而不只由训练循环指定全局尺度。[自指图超网络的受限分支](https://arxiv.org/html/2512.16406v1#Sx3)保持计算图和随机基固定，一条读口输出目标网络的参数，另一条由网络给出产生后代时的局部扰动尺度；新后代仍凭外置的任务回报与选择规则进入下一代。这样被适配的是提案分布，不能说网络自己发现架构、定义目标、删除随机探索或拿到正确梯度。需固定图、初始随机性、后代数、任务时钟与全部评估，另与相同预算的固定尺度候选比较；不同难度、种子和目标切片的结果不可拼成单一趋势。全部图特征/候选生成、任务试验、外置选择与独立回归付费；结构或回报变动、净预算不合时保固定随机提案与可用的一阶优化，不由小任务较高适应度批准任意规模训练或自主优化。<!-- source-family:SF-2025-ARXIV-2512-16406 -->

零阶更新的保持能力还须沿训练过程检查，而不只比较最终参数范数：有限population的随机扰动可在目标任务弱约束方向累积漂移，旧任务有时先退后恢复，也可能仍遗忘，不能把ES固定叫作不可逆遗忘或让GRPO天然免疫。增加population减少噪声却增加完整forward；另一条[受限ES适配分支](https://arxiv.org/html/2605.30148v1#S5)在每次reward-weighted proposal后，将参数向固定初始checkpoint收缩。L2 anchor复用既有正则原则，限制偏移不等精确trust region、原任务保持或安全；所测目标与保留任务仍有反退，参数范数和行为KL也非同一度量。anchor可驻host逐层搬运，但仍有全副本、传输与每代所有population评价成本；须绑定anchor、噪声尺度、population、衰减/步长和真实旧新任务轨迹。目标学习受抑、保留回归或净预算不合时，保留原ES/较大受控population、可用的一阶更新或独立适配与replay，不由少backward或接近起点签发终身无遗忘。<!-- source-family:SF-2026-ARXIV-2605-30148 -->

黑盒反馈也不必总向optimizer返回完整标量score：另一条受限分支只返回候选之间有限的比较选择，再由预先固定的算法与随机seed生成下一次参数修改。只要所有数据依赖都经过这些choice，固定起始模型、modifier和预算后，可达输出的复杂度就受比较轨迹限制，而不直接由可调参数个数决定；任何数据驱动的选层、选seed、早停或额外score都须进入同一选择账本。在每个固定候选已经满足相应集中条件时，这给出限制适配查询预算的一个视角，不保证模型必然学好，更不是隐私或投毒防护证书；少量比较bit仍可暴露敏感属性。[有限比较适配对照](https://arxiv.org/html/2507.01752v1)中部分任务反退，所印安全界亦有反例，不能由未共享梯度批准零泄漏。反复整集forward、候选修改、搜索和独立质量回归均付费；反馈通道、数据条件或净收益不成立时，保留明确score的零阶更新、可信评价与可用的一阶训练，不让短轨迹替代真实效用和安全验收。
<!-- source-family:SF-2025-ARXIV-2507-01752 -->

确定方向后，试探步长也会反复消耗真实目标查询，不能只预算方向估计。若另有成本较低、在当前路径上尚可校准的目标近似，可以用少量高保真评价校正低保真的一维代理，让部分回溯候选先在代理上比较，再对更新后的点支付高保真评价；这把选步查询分层，不把代理授为真实目标或参数更新权。[受限双保真线搜索证据](https://arxiv.org/html/2505.00162v1)只支持这种预算分支：实用随机子空间方法不能直接继承准确全梯度、已知光滑常数及充分采样下的收敛结论，原稿方向符号和分段插值记号也未闭合，这里不采用其精确执行配方。冻结DistilBERT的小样本soft-prompt训练损失与样本数折算不证明heldout质量、实机加速或商业字符串API可用；部分配置仍劣于直接高保真选步。低保真制备、校正、试步、更新后评价和调参都应计费；代理失配、总成本或独立质量不合格时，保留高保真线搜索、固定步长或可用的一阶更新，而不以更少等效查询批准替换。<!-- source-family:SF-2025-ARXIV-2505-00162 -->

矩阵参数的零阶估计还可以先选择更新子空间，再决定方向的几何：把扰动限制到低秩投影后的坐标，在那里汇聚有限差分估计、做正交化，然后 lift 回原参数；这不等于先取得全空间 noisy gradient 再套 Muon。[ZO-Muon 的必要方法与对照](https://arxiv.org/html/2602.17155v1)中，单 query 的正交化会丢掉估计的标量幅度，多 query 既改变方向也增加前向数；投影重采样频率同样属于 optimizer state，频繁重采样的反侧不能被固定投影的收益掩盖。所谓 lossless 子空间结论要求真实梯度的 SVD 列空间，并非随机投影的保证。投影、QR/正交近似、rank/query/LR 搜索及前向费用仍在，非矩阵参数另走 MeZO 路径；有限 OPT/Gemma/ViT 任务与不同步数预算不授全面优于一阶方法或实机加速，部分 Gemma 指标仍退步。子空间遗漏、估计方差或搜索成本不合适时，保留普通 MeZO、增加 query 或回到可用的一阶更新。<!-- source-family:SF-2026-ARXIV-2602-17155 -->

低秩更新还可以把“是否保持平均梯度”与“投影带来的方差”分开设计。对固定的 `m×n` 参数块 `Θ`，先采 `n×r` 的矩阵 `V`，在 `Θ+B Vᵀ` 的小变量 `B` 上取梯度，再 lift 回原权重；它不是永久冻结基座的 adapter。若基础梯度估计成立，且本步 `V` 独立于数据随机性，`E[V Vᵀ]=cI`（`c>0`）只保持平均方向为真实梯度的正倍数，`c=1` 才没有缩放偏差。降低 `c` 能以信号偏差换方差，不能把 weakly unbiased 写成严格无偏。<!-- source-family:SF-2026-ARXIV-2603-20632 -->

在固定 `c` 和 rank 的[条件设计](https://arxiv.org/html/2603.20632v1)中，等长正交子空间可最小化未知梯度噪声下的投影二阶矩 surrogate，却不认证实际任务 MSE、总训练成本或全程收敛最优。把同一子空间复用若干 inner steps 可以摊销采样，但后续参数已依赖它，one-step 的独立性条件不能默默延长；QR、重采样、low-dimensional optimizer 和 merge 都付费。受测 RoBERTa/small-LLaMA 结果仍有质量与内存取舍，少量显存或单步时间不等于同质量总费用。估计或预算失配时，保留普通一阶更新、现有有限差分/子空间配置或独立 LoRA，不以投影的几何合法性替代行为验收。<!-- source-family:SF-2026-ARXIV-2603-20632 -->

零阶搜索还可固定每个权重列块的完整SVD两侧basis，只扰动块内谱幅，而不搜索自由低秩因子或全矩阵的全局谱。各块重新拼接后，全矩阵的奇异方向仍可转动；单块或各坐标同倍缩放则不具这份旋转。[一条受限端侧适配分支](https://arxiv.org/html/2611.04797v1#S3)用成对群体forward fitness更新这些坐标，但小扰动下的谱分析不证明整段训练严格等谱、搜索无偏或任意任务优于一阶优化；同一前两矩的扰动分布也可产生明显不同质量。它改变可达更新族与候选分布，不让少量可训坐标等于少量forward。

对发布的INT4权重，还可将适配写成输入先经`x+R diag(δ)Rᵀx`、再乘原Wq，保留其codes/zero-points/scales和kernel；base、分块、由该dequantized base取得的R、R的精度与δ须共同版本化。δ为零可精确恢复原Wq，非零时量化R却不能继承理想正交重写的全部等价性；原文候选训练还使用BF16重构，有限部署对照不授全程INT4质量相同。全部server分解、shared R、群体生成/环境评分、flash streaming和选点回归都计费，省backward仍可需数小时，原kernel保留也仍有额外preprocessing与decode开销。反馈不可核、目标/旧能力或净费用不合时，保原INT4模型、可信reward与较窄已验适配、可用的一阶训练，不由小文件或可在手机运行批准免费个性化、全部GUI可靠或生产SLO。<!-- source-family:SF-2026-ARXIV-2611-04797 -->

扰动还可以围绕历史方向集中，而不只改变子空间的大小：先由过去的有限差分估计维护momentum，再把新随机方向与其归一方向混合，继续用成对score构造更新。[ConMeZO的受限分支](https://arxiv.org/html/2511.02757v1#S3)改变的是proposal分布，不等于把momentum直接当作最终更新；在新随机部分各向同性、扰动尺度趋零的条件下，平均方向由扰动二阶矩作用于真实梯度，偏向历史轴后一般不再只是原梯度的标量倍数。与真实梯度平行也不代表幅度无偏，窄到只剩历史轴又可能遗漏正交方向；高维近似不能替有限尺度与实际Gaussian采样签发相同收敛保证。应把momentum身份、角度/尺度、采样分布与更新次序共同保存，暂存扰动不得覆盖下一步要读的历史状态。额外全参数buffer可摊薄逐参数循环和随机数再生，却增加驻留，局部step提速须与几何选择的收敛收益分账；部分任务退步与OOM仍需独立验。全部forward、状态/临时buffer、参数搜索和完整质量回归均计费，历史方向、显存或净质量预算不合时，增大探索、保普通各向同性ZO或可用的一阶更新，不由较少迭代或更集中采样批准真实梯度无偏、任意配置不差和训练净加速。

即使每步只允许成对 forward score，选择哪些参数参与扰动仍可拥有独立状态。一条受限分支按参数块采 Bernoulli mask，将标量有限差分响应与块扰动能量组成代理分数、归一化并平滑，再据分数分配下一步选择概率；有效支持与熵另调期望参与块数。非均匀选择会衰减平均更新，逆概率重加权可在本步概率预先固定且为正时消除这部分一阶采样衰减，但仍保留有限差分偏差。selector、探索预算与更新估计应分账；代理分数不是精确 Hessian，期望块数也不是固定 mask 大小或 forward query 数。<!-- source-family:SF-2026-ARXIV-2603-21725 -->

稀疏坐标的噪声还来自其它被扰动坐标，不能只以本坐标梯度平方决定方差上界；即使该坐标真实梯度为零，共享标量响应仍可给它非零估计方差。因此平方根分数采样只按经验代理使用，不写成真实方差最优或全程收敛保证。[CurvZO 的必要方法与直接反侧](https://arxiv.org/html/2603.21725v1)支持有限模型/任务中的自适应选择，仍有任务退步；零分数、空 mask、极小概率及 clipping 后的预算一致性需要单独验收。EMA、采样、重加权与调参都付费，少扰动块不自动少算 dense forward；代理失配、噪声或总质量费用无益时，保留均匀扰动、现有子空间配置或可用的一阶更新。<!-- source-family:SF-2026-ARXIV-2603-21725 -->

若目标本来就可分为独立 expert losses，共享一次 summed loss 会让一个 expert 的 SPSA 估计混入其它 expert 的扰动。改为各自的成对 forward loss，可移除这部分 cross-expert noise；固定平滑可分目标、等大 blocks 和小扰动等假设下，relative variance 可约降至共享估计的 `1/N`。这不是仅把通信状态分片：router、共享表示与参数耦合若仍共同训练，可分性就可能失效。

按数据簇独立训练、冻结共享 head/router 后再 top-k 合并，能获得这种分离，却放弃跨域 jointly learned representation；专家变小还可能降低硬件利用率，大 ensemble 的推理收益也可能耗费更多总训练预算。[SOMA 的 byte-LSTM 对照](https://arxiv.org/html/2609.37899v1)支持独立 loss 的局部降噪，不证明大型耦合 Transformer、稀疏 probes 或所有零阶估计器都满足同一理论比率；seed head 亦有 exact delta-rule，并非全模型纯 ZO。需要联合表征或一阶梯度可得时，保留共享目标/反向传播，不能把分离目标包装成无代价的通用分布式优化。

<!-- source-family:SF-2026-ARXIV-2609-37899; semantic-body-binding:separable-zo-cross-expert-noise-boundary -->

### 二阶 Step 还要拥有更新后的控制信号

普通梯度变换返回一个方向，随后由训练 loop 更新参数，职责清楚、容易替换；曲率求解加上 trust-region damping 后，控制信号却必须对应实际应用的更新，而不能只对应求解器的原始方向。Momentum、clipping 或 weight decay 都可能改变最终位移。一条受限系统分支因此把一次 linearization、阻尼求解、stateful update、更新后 loss/gain-ratio 以及 damping state 转移纳入同一个 step；在组装时固定 diagonal、parameter-space 或 row-space 执行路径，并把探测信号的 schema 与 cadence 显式加入计划。<!-- source-family:SF-2026-ARXIV-2603-25976 -->

这并不让诊断免费：保留曲率状态、额外 loss-after、求解与预条件器均有成本；跳过的 probe 应明确返回未测，而不能复用旧值批准当前更新。[Somax 的单设备 JAX/JIT 对照](https://arxiv.org/html/2603.25976v1)只支持固定配置的 step 合同与 cadence 成本分账，probe 微基准不是完整 planner 优于所有未计划实现的证明，也没有建立多设备或 LLM 加速。Parameter 与 row space 实现还须匹配 loss reduction 和阻尼尺度；不同 solver、damping、preconditioner 会有负交互，所测二阶方法也不普遍优于 tuned SGD/Adam。需要新曲率结构或控制方式时联合验收实际位移、控制信号、质量和完整费用；接口、数值条件或预算失配时保留成熟一阶 step 或更简单的固定二阶配置，不因可组合 API 批准默认替换。<!-- source-family:SF-2026-ARXIV-2603-25976 -->

分块结构还允许另一种选择：若固定其余参数x后，一组参数y的原目标子问题可以可靠求到最优，就可每步取y*(x)，直接优化消元后的值函数phi(x)=F(x,y*(x))，而不只在较小子空间中求一个更新方向。C²目标、唯一平滑内层最优及正定内层Hessian D下，若原Hessian写作[[A,B^T],[B,D]]，剩余曲率是A-B^T D^-1 B；它包含内层最优随x移动的响应，不等简单冻结y只读A。[受限VarPro分析](https://arxiv.org/html/2511.01234v1#S3)据此比较两份曲率惯性：原空间只多出dim(y)个正方向，负方向数保留。非退化的剩余极大可对应原鞍点，却不意味着所有鞍点被删除、退化零曲率已经判型或优化器必然逃离。

因而消元收益必须连同内层求解资格验收：输出层在平方误差/满秩设计下的least-squares解，不是普通next-token交叉熵头也有同样闭式更新；多解、秩变化、近似解或随机批次会破坏原平滑/曲率前提。应保存分块与目标、内层解的精度/regularization和实际更新点，分别比较最终质量及包括每步数据扫描、矩阵分解、求解和调参的总费用。小MLP与函数拟合ResNet的loss/step收益不能替LLM泛化或同墙钟训练签字，较低loss也未识别停滞原因。内层不可靠、全费抵消收益或原任务退步时，保联合Adam/成熟一阶更新、受控交替或有明确误差验收的近似分支，不由降维或Schur公式批准通用训练替换。<!-- source-family:SF-2025-ARXIV-2511-01234 -->

二阶求解也可以把粗子空间作为试探分支，而不始终在全参数空间求解：先在给定restriction/prolongation下形成coarse Newton候选，再到这个新点检查投影梯度与完整梯度的范数比例是否满足门槛；资格不足就试更大子空间，最终保留full Newton退路。它比只在旧点看投影梯度多付一次候选检查，却能把“在子空间中进步”与“在完整空间仍具所需进展”分开；投影维数小本身不证明全局收敛或更低总费用。

[Adaptive Multilevel Newton的受限构造](https://arxiv.org/html/2510.24967v1#S3)把局部二次速率绑定到强凸、Hessian光滑、投影秩/奇异值界和新点资格，不传给普通非凸深网。实际GLM又用旧点预筛、line search与层序选择，少fine步不等同质量墙钟更短；可能先付多个失败coarse求解再付full求解，所有Hessian/梯度、候选/搜索与质量回归均计费。假设、数值或净预算失配时，保成熟一阶更新、较简单固定二阶与full求解，不由较少投影维数或一段二次曲线批准默认替换。<!-- source-family:SF-2025-ARXIV-2510-24967 -->

局部分块更新还可以与全局验收使用不同的时效：先做一次完整前后传，缓存各块的输入activation与下游梯度，让各块独立走若干受限inner steps后再合并。离开原参数点后，缓存梯度只定义局部surrogate，不是新参数处的全网真导数；参数块不重叠也不消除前向依赖。一条[受限非单调分支](https://arxiv.org/html/2605.14860v1#S2)因此用真实候选loss与当前/近期成功迭代的预测下降比分别检查合并proposal，允许暂时高于当前loss的候选，再另做全局trust-region修正。采用这类分支时，缓存的线性化版本、成功历史的索引窗口、参考loss和累计预测下降都须与实际位移一起保存；历史参考不是旧probe替当前候选签字，也不由暂时接受上升推出收敛或泛化保证。原文局部步长累计界与窗口文字存在未闭口径，不照搬为完整recipe。所测小CNN中较原分块基线省时，仍比Adam/SGD每epoch昂贵，未给大模型等质量净加速；缓存、全部局部步、全局重算、候选检查与修正搜索均付费。代理失准、历史语义或总费不合时，保留全网新梯度、单调验收或成熟一阶更新，不让较少拒绝本身批准新checkpoint。<!-- source-family:SF-2026-ARXIV-2605-14860 -->

对矩阵层，Shampoo 的左右二阶统计可以从 Kronecker 近似的一次更新推导出来。设单个样本的矩阵梯度是 G，以左右单位阵初始化并各更新一次，得到 E[GGᵀ] 与 E[GᵀG]。两因子的 Kronecker 积对应这一分析中曲率近似的平方。[原推导](https://arxiv.org/html/2406.17748v1#S3.SS1)限于这种初始化和一步更新，精确的最优分解还取决于曲率结构。按模型分布独立抽样标签、给定输入的样本梯度为零均值时，合批梯度经批大小换算仍可在期望中对应同一二阶矩。换成真实标签后，批平均的外积还会包含均值项。应随结果保存梯度人口、聚合尺度与阻尼，并分开验证因子近似、逆根稳定性和训练质量。 <!-- source-family:SF-2024-ARXIV-2406-17748 -->

内层预条件器也可先追踪曲率的因子，再选择怎样消费这些因子：对矩阵层历史batch梯度外积形成经验统计，将其重排后用rank1近似表示一对Kronecker factors；一条[受限动态分支](https://arxiv.org/html/2511.06477v1)以当前梯度与旧左右因子的交替乘积更新它们，再定期刷新谱基，把momentum转入新坐标作二阶矩缩放后映回。重排后rank1不等原曲率rank1，batch外积也不自动是真Fisher/Hessian；factor近似误差小不保证逆根稳定或训练轨迹无损。追踪界依相邻因子不近乎正交等局部条件，旧因子若与新梯度方向正交可漏新优势方向，不能无条件宣传动态捕获。曲率factor压缩与转基后二阶矩压缩是两个开关，受限预训恰保full second moment，不能把适配阶段的存储取舍普及所有阶段。原轴/重排、因子/基与刷新、momentum和二阶矩transport、阻尼/归一guard及恢复须同版验收；原印式维度/符号与状态递推未闭，不照补精确recipe。全部factor乘积、QR/转基、完整状态、搜索训练与独立数值/原能力回归均付费，局部任务退步和较SOAP更慢的实测仍保留。谱、状态或净质量费用不合时，保成熟AdamW/SOAP、full二阶矩与已验刷新，不由Kronecker名称批准精确自然梯度、任意谱稳定或净加速。<!-- source-family:SF-2025-ARXIV-2511-06477 -->

曲率还有不同于inner optimizer的一位消费者：外层数据权重或超参数更新需要inverse-Hessian-vector product来形成hypergradient，可用逐layer的Kronecker factors近似这一求解，而不改名为新的内层优化器。Hessian到GGN/Fisher、再到block与factor期望分别丢信息，empirical Fisher不是一般Hessian，factor damping也不等完整曲率加同一λI。[受限KFAC双层对照](https://arxiv.org/html/2603.29108v1)支持一种outer近似接口，不授普通深网exact hypergradient或一般收敛；线性平方实验恰在其精确regime，固定CG次数也不是等墙钟预算。曲率制备、factor状态/刷新、外内循环和调参全付费，cadence最优记述与表中反侧、BERT可训层人口变化及直接EM更强更便宜仍须保留。近似、阻尼或质量费用失配时保留CG/较简单unrolling或原外层配置，内层继续使用已验收step，不把少一份IHVP成本当全部训练更便宜。<!-- source-family:SF-2026-ARXIV-2603-29108 -->

外层超参数或数据权重的更新也可不用显式inverse-Hessian求解，而以两个内层解的差构造一阶penalty代理：对固定外变量，分别追踪原内层目标和加入外层loss后的penalized目标，再将内层目标在这两个解处对外变量的梯度差，与外层loss对外变量的梯度组合。面对无偏oracle只有p∈(1,2]阶中心矩界、方差可能无界的条件，一条[受限双层分支](https://arxiv.org/html/2509.14952v1#S4)在两个内循环中clipping并warm-start，在外循环中归一化不精确方向；前者限制异常梯度幅度，后者限制每步长度，却不恢复无偏hypergradient或正确下降方向。采用它仍须检验内层全局强凸、梯度/Hessian平滑、外目标正则及内层误差/penalty偏差；普通非凸深网、实际重尾尖峰或一次GPT2实验都不自动满足前提。原文双层高概率式印成没有范数的向量梯度均值，不能以相消代替平均梯度范数或随机点驻点保证，相关参数域也未闭合，故这里只保机制与条件，不照录完整recipe；非凸—强凹minimax的单内层clipped ascent是另一种对象，不借其速率批准一般双层。全部两内层状态/迭代、外层批量oracle、penalty和步长搜索及独立质量回归均付费，一阶oracle次数不是HVP等价GPU秒；假设、误差或净质量费用不合时，保留原CG/unrolling、普通clipping与较简单固定外层配置，不由归一化批准任意LLM收敛或净加速。

<!-- source-family:SF-2025-ARXIV-2509-14952 -->

当内层不再是有限参数的全局强凸问题时，双内解penalty还可以连同网络参数化一起改变：把两层网络提升为概率测度，以L2和entropy正则定义ordinary内层，再求加入outer-loss的tilde内层，用两份一阶梯度之差更新外层测度。[受限F2BMLD分支](https://arxiv.org/html/2511.14710v1)将这条计算接口用于两阶段神经估计，不是让任意非凸网络自动继承前述强凸条件。较大λ提高inner-value约束忠实度，却放大内解误差并使优化/混合条件更苛刻；entropy与有限粒子、离散步长又引入偏差。所给统计控制只在KL-Barron/算子closure等条件下度量projected norm，不等真实结构函数误差、无偏因果识别或有限网络全局最优；参数化、两内状态、正则和实际返回对象须共同绑定。

理论对象与实际consumer还要分开：原算法内层tuple返回和外层接收顺序相反，PDF也如此，不能私修成已核逐字Langevin recipe；当前固定实现按预期tilde−ordinary角色计算，但用Adam且噪声调用注释，不能由打印entropy/σ参数宣称已执行理论扩散。原“平方affine因减号不jointconvex”的例子也不能支撑非凸结论，受限reduced分析仍依另外的内解/正则条件，本次不认证全部证明或精确常数。Cartpole只估既定policy value，不是policy回报改善；轨迹非自动i.i.d，batch、内步与baseline预算也不同。全部两内网络/外层、粒子或Adam状态、λ/熵选择、target-policy与轨迹制备、独立估值/质量回归都付费。一阶接口、理论条件、角色或净费用不匹配时，保固定feature2SLS、原已验DFIV/普通双层方案与独立OPE，不由first-order或平滑估值曲线批准策略安全、任意Adam全局收敛和生产净速。<!-- source-family:SF-2025-ARXIV-2511-14710 -->

## Optimizer 不是与参数化无关的旋钮

上一节的 AdamW 以每个坐标的历史平方梯度分配尺度；它用两份 moment 换取对异方差梯度的适应。若二维权重的行列耦合很重要，另一条分支会把同一矩阵当一个几何块：对矩阵 momentum 写 `M=U diag(sigma) V^T`，在非零奇异子空间上用 `U V^T` 作为归一方向，再独立选择整体步幅。它压平非零奇异值的幅度，并不保留原矩阵的全部方向强弱；缺秩时还须明确零子空间规则。Muon 类实际更新用有限矩阵迭代近似这一步，所以分组、归一化、迭代误差和非矩阵参数的更新都属于算法，而不是可随意替换的 kernel 细节。

正交化确定了方向，却不保证不同形状的层以同样的元素尺度更新。对满秩的 `m×n` 矩阵，精确 polar 方向有 `min(m,n)` 个非零奇异值，平方和也是 `min(m,n)`；再除以元素数取平方根，得到更新方向的 RMS 为 `1/√max(m,n)`。同一学习率下，放宽 FFN 通常会缩小这一路径的每元素步幅。[Moonlight 原报告 §2.2、§3.1 与附录 A](https://github.com/MoonshotAI/Moonlight/blob/067d1694649bc667f5a882001b1eed51be9c65ee/Moonlight.pdf)因此只把数据更新乘以 `c√max(m,n)`，不放大单独的 decoupled weight decay；embedding、输出头与归一化参数仍用 AdamW，不能仅凭是否二维划组。作者的扩宽对照支持这种校准，`c=0.2` 只是所测配方。有限迭代、秩亏、实际分组与权重尺度都可能让真实步幅偏离理想值；换模型时应分别看实际更新 RMS、相对权重的步幅与验证损失，不能照搬系数或把验证曲线换算成端到端训练加速。<!-- source-family:SF-2025-ARXIV-2502-16982 -->

数据次序还会改变矩阵归一化更新所需的时间平滑，而不只是让同一批样本换个位置：每epoch不放回地遍历有限组components时，momentum保留的是跨component、跨epoch的方向历史。[一项exact-polar分析](https://arxiv.org/html/2611.18124v1#S3)在component光滑和梯度增长条件下给出problem-dependent momentum与步长的平均stationarity界；其复杂度中的ε阶不是与SGD同计算费用，更不是有限Newton–Schulz实现自动继承的保证。更重要的是，任给固定β小于一，存在足够多components的光滑凸构造，使所有遍历次序在规定的epoch内恒定小步长下仍离驻点有正距离，连一类逐epoch递减步长也不能补救；这不表示该β对每个训练问题都失败。应将component划分/采样顺序、跨epoch buffer、β与步长共同保存，诊断平台期时区分噪声、方向历史和数值近似，不只反复降低学习率；改变batch又会改变梯度组成与处理样本数。全部调参、矩阵归一化和独立任务回归均计费；理论前提或验证未闭时保留已调Muon/AdamW与原采样流程，不由较大β、较低训练loss或渐近阶批准普遍收敛和净提速。<!-- source-family:SF-2026-ARXIV-2611-18124 -->

逐坐标与矩阵更新处理的是不同粒度的尺度问题，都不能仅凭名称批准收敛更快。先看一个更基本的限制：即使当前 forward 完全相同，参数的坐标表示也可能改变后续优化轨迹。

同一个函数可以有多组等价参数。例如对低秩分解

```text
W = U V^T
```

任取正交矩阵 `Q`，都有：

```text
(U Q) (V Q)^T = U V^T
```

两组参数表达相同的 `W`，因而在当前 batch 上具有相同 forward、loss 和对 `W` 的函数级梯度；
但这并不保证 optimizer 会走出相同的 `W` trajectory。只有当更新规则对这种 basis change
保持 equivariance，参数更新才会随 `Q` 一起变换，而不会把某个任意的 factor basis 当作额外信号。

这解释了为什么 coordinate-wise preconditioner 不能被视为与模型参数化无关的数值加速器。
Adam 或 RMSProp 分别维护每个坐标的历史尺度；旋转 basis 会重新混合这些坐标，进而改变
preconditioner 和后续路径。相反，普通 Gradient Descent、shared-scalar scaling，或根据
Gram structure 构造的某些更新，可以在相应假设下保留这种对称性。

长期设计结论不是“Adam 错、GD 对”，而是：

```text
training trajectory
= objective + parameterization + initialization
+ optimizer state/update rule + schedule + data order
```

Per-coordinate adaptation 在大规模 Transformer 训练中仍可能因稀疏、异方差梯度与工程成熟度而
合理；保留 parameterization symmetry 也只是某些 implicit-bias 结论可迁移的必要条件，不是更好
generalization 或 low-rank recovery 的充分条件。2026 年一项 matrix-sensing 与小规模 Transformer
研究提供了 basis dependence 的构造性证据，但不能证明 Adam 在一般 LLM Pretraining 中劣于
其他 optimizer。

还要先声明最终交付的是 live weights，还是训练轨迹的平均参数；给 live optimizer 加一个评测用 EMA，并不等于优化了这份返回对象。一条[受限的平均估计器分支](https://arxiv.org/html/2606.25086v1#S3)在普通 AdamW 步之外，以逐坐标、带上限的强度把 live 参数拉向已有平均值，让平均对象反过来参与训练轨迹。其最优控制推导依赖简化二次/噪声与平均规则，实际 momentum、预条件和 EMA 配方只是近似，不能由凸分析授真实 LLM 全局收敛。有限小模型预训/SFT提供局部质量证据，额外完整参数副本、调参与平均更新都有费用；返回规则、显存或新旧任务质量失配时，保留原 AdamW、普通评测 EMA 与既有 schedule，不把平均后的较低 loss 当无成本或普遍更优。<!-- source-family:SF-2026-ARXIV-2606-25086 -->

已有EMA teacher也可以提供时间方向，而不只决定返回哪份权重。Constant learning rate、zero weight decay及匹配EMA规则下，teacher与student的位移保存的是历史applied updates，不是raw-gradient momentum；可先去径向分量、作谱归一，再与当前gradient的矩阵方向混合。[Muon-RT的受限接口](https://arxiv.org/html/2610.41104v1)因此消费训练轨迹信号，不会改善当前gradient上已最优的instantaneous polar解；潜在收益属于时间对齐。

只在原流程已维护同shape、同分片且足精度的teacher时，才有替掉momentum buffer的节省；专为optimizer增加teacher不省，BF16 teacher冻结大量小更新的反侧也不能忽略。FP32副本、FSDP gather/allreduce、NS与临时workspace仍付费，step间persistent显存不是peak。有限tool-use改进伴旧能力反退，generation-heavy训练中小optimizer占比不授全训练净速；teacher身份、drift/alignment条件或质量不合时，保独立momentum、已调Muon/AdamW与双侧回归，不把条件分析变成真实LLM无条件收敛。
<!-- source-family:SF-2026-ARXIV-2610-41104 -->

### 更新方向、谱正则与局部下降不是同一目标

矩阵方向的正交化还要与谱正则分开：optimizer可用polar方向预处理任务梯度，另一条训练分支却将weight的nuclear norm或归一化Hoyer型谱惩罚加到loss，使训练本身偏向较易低秩近似的产物；其正则梯度中的polar乘积可用有限矩阵迭代近似，不必每步完整SVD。[SLORR的受限对照](https://arxiv.org/html/2607.08754v1#S3)将这一代价留在预训练，后续仍须真正截断/恢复和执行，正则化后更可压不等未压模型更好。regularizer-only的小步结论不自动迁移联合Adam，近零奇值/强惩罚和长训练仍可能失稳或损PPL。近似polar、λ搜索、全预训、后续压缩/恢复及实际质量—runtime回归均付费；压缩目标、数值或完整收益不合时，保原任务loss/optimizer与较保守后处理，不由较低rank或局部训练overhead批准无损训练和服务净速。<!-- source-family:SF-2026-ARXIV-2607-08754 -->

收敛率的步长写法也必须保留双侧尺度或不可求和条件，而不能只要求衰减上界。[一份SGD/SHB分析](https://arxiv.org/html/2507.07281v1#S3)中只写α_t=O(t的负p次方)的强表述不足：确定目标F(w)=1+w²/2、无momentum，取α_t=0.1乘2的负t次方，总步长有限，w可收敛到非零值，连best gradient也不趋零。其明确使用Theta与适用凸性/正则条件的局部分析须与这项失效分开，不能默改作者定理后宣称已证。假设/数值检查和独立轨迹回归均付费；条件不合时保已验schedule与真实loss/gradient监测，不用更小步长或best/last混称批准收敛。 <!-- source-family:SF-2025-ARXIV-2507-07281 -->

选择优化器前，还要明确拿到的“梯度”允许哪类误差。零均值随机噪声与每次方向都可能有偏、但范数误差不超过ε的oracle不是同一合同；增加batch或查询数不会自动消除后一种偏差。在凸、L-smooth且最优解范数上界R已知、R≥1、L≥1、0<ε≤1的受限定理设定中，两个不同目标可以始终返回同一合法梯度reply，却没有共同的足够精确解，由此得到εR/2的最坏误差下界。它说明精度预算还依赖可行尺度，不能把它当非凸LLM的收敛阈值、隐私保证或Byzantine容错算法。验证误差模型和额外查询均付费；优先恢复更准的梯度或显式限定误差/目标尺度，不能仅延长训练批准更小误差。已有无偏估计和精确一阶路径仍按自己的条件成立。[受限不可区分构造](https://arxiv.org/html/2605.03313v1#S3.SS2)。<!-- source-family:SF-2026-ARXIV-2605-03313 -->

小更新能否支持停止，还取决于更新算子是否把residual绑定到真实解集：若F是alpha-averaged、fixedset非空，并在已知邻域内满足dist(x,FixF)≤K‖F(x)−x‖，Fejér下降才把一步residual转成到该集合的线性距离收缩。[受限fixed-point分析](https://arxiv.org/html/2510.27540v1#S2)给出的因子依alpha与真实K，平均算子本身只保较弱渐近资格；反向也需要同邻域所有点的一步收缩，单条轨迹拟合直线不能代签局部误差界。R/K、实际进入域、projection/prox精度与fixedpoint到原primal的解码须共同核验，小residual不自行证明这些条件。有限polyhedral分片可用相对Hoffman几何分析，不能由ReLU或piecewise名称直接授任意网络训练；PSD二次问题中只看Q的正谱条件数仍会漏掉约束与零空间近重合的压力，原统一强界及未闭dual更新recipe不在此采用。全部完整projection/solve、activeface/常数资格、迭代与独立原约束/任务回归都付费，渐近rate不等无数据依赖的总时间；解集、局部域或残差资格不明时，保可信solver的原停止条件、原目标/约束核验与已调一阶更新，不由小相邻位移批准全局最优、LLM收敛或净加速。
<!-- source-family:SF-2025-ARXIV-2510-27540 -->

有偏观测还须区分“原始噪声均值不为零”与“最终梯度估计仍有不可消除的偏差”。一条[受限零阶构造](https://arxiv.org/html/2511.02183v1#S2.SS3)对每个坐标取对称有限差分，再乘随机扰动的kernel；在给定当前历史后噪声仍与新扰动独立、kernel零阶矩为零且一阶矩正确归一时，噪声均值可从这份加权估计中消去，高阶矩条件另控制Taylor余项。这不适用于噪声能跟随扰动选择的攻击者；若二者相关，有限二阶矩也不能让偏差自动消失。噪声在估计器中的位置同样重要：原构造把它加在已形成的有限差分上，不能直接认证两个函数值各带固定噪声再除以越来越小扰动尺度的路径。Clipping可限制异常幅度，却另引偏差，不能替代独立性、矩与目标正则条件；受限凸在线regret与六节点轨迹也不批准非凸LLM收敛、任意目标漂移或真实训练净快。应共同记录观测位置、扰动/kernel矩、尺度和clip规则，计入逐坐标成对查询、采样、通信与完整质量回归；相关噪声、查询预算或误差资格不合时，保留更可靠的成对评价、显式有偏oracle界或可用的一阶路径，不靠增加查询数宣称恢复真实梯度。

多任务SAM还可分别构造联合与逐任务的邻域压力，再混合更新：逐任务方向用Gaussian双前向差分近似，并按层归一，以少做逐任务反向。[SAMO的受限视觉对照](https://arxiv.org/html/2507.07883v1#S4)仍支付随任务数K增长的两次前向，不是O(1)费用或无偏梯度替换；较平与较少冲突也不自动解释质量。A6000多任务实验存在劣于单任务或local-SAM的切片，零范数保护未核。所有扰动求值、归一化、训练和任务回归均计费；估计或净预算不合时，保普通SAM、固定加权loss及SGD/AdamW，不由少backward批准全训练净速与普遍泛化。 <!-- source-family:SF-2025-ARXIV-2507-07883 -->

在同一batch上只构造一次邻域扰动，成本和状态最简单；若希望保留各microbatch的局部训练压力，就不能把“先平均梯度、再归一化扰动”与“各自扰动、再汇总更新”当作同一操作。平均梯度相同，各份梯度的范数与方向分布仍可不同，归一化和平均也不交换。一条[受限重加权分支](https://arxiv.org/html/2509.18001v1#S4)先估计样本梯度范数，再重权构造一份共享扰动，试图少做逐微批扰动的额外计算；这改变了更新规则，不是原microbatch方案的精确等价实现。其权重来自松弛目标，有限随机方向的平方投影估计也不能在开根后继续当无偏范数，较大估计值更不认证真实噪声或困难样本。数据划分、扰动半径、范数估计、归一化与随机增强须共同绑定，额外forward、重权、搜索和独立任务回归都计费；局部视觉实验不能授LLM普遍泛化或固定开销。估计、质量或净预算不合时，保留原SAM、已验microbatch配置或普通SGD/AdamW，不由更细batch或低方差代理签发更好模型。

<!-- source-family:SF-2025-ARXIV-2509-18001 -->

少做一次邻域梯度，也可以通过时间复用而不是汇总microbatch实现：保存上一步在受扰动参数上的梯度，从中减去现有momentum对应的EMA，再将残差作spectral正交化，提出本步参数扰动；当前batch只在这个受扰动点求梯度，再更新Muon。[SOMA的受限分支](https://arxiv.org/html/2610.32465v1#S4)因此在启动后省去构造扰动所需的fresh gradient，却同时引入一拍滞后；旧扰动点的梯度不是当前未扰动参数的无偏替身。历史梯度、momentum尺度、半径、NS近似与更新次序共同定义optimizer，复用EMA也不免历史state和内外两种正交化的费用。

滞后是否可接受要与当前移动速度、平滑性和扰动半径一起判断，而非只看gradient调用数。在额外Hessian平滑等条件下可界定lag bias，非零半径仍留下受限驻点误差floor；这些条件不认证真实Transformer全局收敛。有限小模型继续预训与AWQ对照中，baseoptimizer往往主导质量，较小相对量化损失也可能只是未量化起点更差，应同时比较量化前后绝对任务质量。全部历史状态、半径/NS搜索、训练、量化校准及新旧能力回归均计费；lag失配或质量—总费不合时，保fresh-gradient SAM、已验Muon/AdamW与原精度路径，不把少一次反传当相同更新或普遍低成本稳健性。
<!-- source-family:SF-2026-ARXIV-2610-32465 -->

另一个时间复用分支不取旧梯度减EMA的残差，而直接用更新前已有momentum的Frobenius归一方向构造扰动，再只在受扰动参数上求本batch梯度、推进momentum与正交更新；零momentum首步不扰动。[MoMuSAM的受限分析](https://arxiv.org/html/2610.37225v1#S3.SS2)因此相对fresh-clean-gradient MuSAM少一次backward，但历史平均不是真实inner maximizer。理论的条件无偏/有限方差、sample-wise smooth、exact polar与依训练horizon衰减的步长、半径、momentum参数，才支持平均stationarity及局部线性化gap上界；更锐的上界阶不证明每点gap更小、全局robust最优或泛化，有限NS/完整多block recipe也不自动继承。图像十seed不移给124M GPT2，匹配backward数不等全墙钟；历史状态访问、内外正交化、半径/EMA调参与完整质量回归仍计费。滞后、质量或费用失配时，保fresh-gradient MuSAM/SAM、SOMA或已调Muon/AdamW，不把一次梯度当无代价更稳健。<!-- source-family:SF-2026-ARXIV-2610-37225 -->

名义 learning rate 也不等于每个样本上的实际移动。一个有条件的诊断把当前 loss 与 proximal surrogate 的最小值之差定义为 stability index `δ = f_current − min(prox-surrogate)`，再在同一参数状态与样本下比较 SGD、Polyak 型步长、归一化更新和 stochastic proximal step。它把 loss model、有效 step 与名义 scale 分开：同点的 index 较小，不表示不同训练轨迹上的最终质量必然更好。非凸时仍可记录这个局部量，但把它转为收敛或 suboptimality 界还需要凸 surrogate 与真实 loss 的全局下模型条件。<!-- source-family:SF-2026-ARXIV-2602-09842 -->

[必要理论与诊断](https://arxiv.org/html/2602.09842v1)中，SPS 还需分账插值常数与 loss lower-bound 的低估误差；NGN 的非负 loss 或凸性本身不保证其平方根 surrogate 是全局下模型。较大的名义步长可在特定归一化/近端结构下产生较小有效移动，却不能据此批准 Adam、momentum 或通用 LLM 配方。ResNet20/CIFAR10 的短训练只提供局部定性反侧，SGD warm-up 也可恢复稳定区；近端子问题求解、index 计算和调参都付费。假设、下界或结构失配时，应保留 tuned SGD/AdamW、warm-up 与现有曲率/质量回归，而不让较低 index 取代 held-out 和完整训练成本验收。

大步full-batch GD在稳定边缘还可能出现快的两端振荡与慢的中心移动，普通gradient flow会抹掉前者。一条[受限Edge Flow近似](https://arxiv.org/html/2606.18080v1#S3)分别保存center、近主曲率方向和amplitude：以两端gradient均值推进中心，以Hessian相关流更新方向，再由sharpness相对`2/η`调振幅。这是对声明光滑/慢变、方向对齐等条件下GD的解释模型，不是GD精确插值、Adam/SGD优化器或普遍自稳定证明。原GD的`η`与模拟积分的`ρ=η/K`不同；减ρ、振幅floor或注入数值控制改变的是模拟器，不能据此宣称原训练已稳定。只有对齐合适正特征方向时，`||Hu||`才可作相应sharpness估计，也不能无条件代λmax。每子步两gradient与HVP、每GD区间多个子步、初始特征向量/诊断和K/floor校准全部付费，单轨迹loss/几个logits不代heldout质量。模型、曲率或预算不符时，保真实离散更新、较保守步长/warm-up与实际质量回归，不由更平滑flow批准LLM通用学习率、loss spike皆伪影或训练净加速。<!-- source-family:SF-2026-ARXIV-2606-18080 -->

即使 loss 与 validation 接近，表示的几何也未必相同。受限分类训练中，在固定 total weight decay 与 momentum 下改变 coupled/decoupled decay 的分配，会改变类内收拢、类均值结构及 classifier–feature alignment；momentum 对这些量的作用也不只表现为拟合更快。[必要对照与权限](https://arxiv.org/html/2602.16642v1)仅支持 ResNet/VGG、三种图像数据和有限训练网格；训练样本最近类均值判别接近一致，仍可与其他 collapse 指标分离，所以某个几何 proxy 低不能替 held-out quality 签字。固定特征的 SignGD 理论、初始化和步长条件不升级为所有 AdamW 或 LLM 的定律，也不授 NC0 无条件必要性。选择 recipe 时应把 fit、具体几何量和任务质量分账，计入网格调参与诊断成本；不需要该几何目标、条件失配或质量无益时，保留 tuned SGD/AdamW，不能只为更对称的表示改优化器。<!-- source-family:SF-2026-ARXIV-2602-16642 -->

参数化还会改变名义步长的解释：对阶数 `H>2` 的 homogeneous network 与非负 homogeneous loss，单位方向 `v=w/‖w‖` 的有效步长为 `η̃=η‖w‖^(H−2)`。因此保持球面方向步长衰减，可要求名义 η 随训练中的随机范数自适应，而不是独立选择一个固定幂率。[原 SGD stability 分析](https://arxiv.org/html/2602.22936v1)依赖 replacement sampling、球面有界/Lipschitz/近似光滑、沿轨迹高于非零 Bayes loss 下界及训练时长条件；存在一族期望步长的下界，不证明任意 `t^−1/2` 配方或 Transformer CE/AdamW 泛化。另需 PL/strong-growth 的优化结论与未满足其门槛的例子也不借来支持本段。范数观测与调参均有成本，loss/噪声条件失配或质量不稳时，保留 tuned SGD/AdamW、warm-up 与 held-out 回归，球面风险界不替代真实任务验收。<!-- source-family:SF-2026-ARXIV-2602-22936 -->

小batch带来的梯度波动，还应与重新采集训练集后的解变化分开：固定初始化与算法，替换一个训练样本，比较所得参数差的外积，才定义另一种algorithmic variability。[一份受限bootstrap分析](https://arxiv.org/html/2512.07676v1)在有界/光滑、较小训练梯度和样本替换解差等条件下，用Hessian加权变异与余项联系泛化gap，再以batch梯度协方差近似其中一部分；降低trace不自动控制全部解分布、Hessian项和余项，有限N/K亦不继承渐近关系。采样是否replacement、每epoch访问规则、步长/训练时长、初始化与估计梯度人口须共同保存，不能由“SGD有噪声”推广所有Adam/神经网络。显式正则还需区分原推导与可付费近似：作者CNN为预算删去fullbatch均值项，只剩相应batch梯度范数惩罚，不是完整bootstrap界已实装。特意构造的谷与小分类实验支持“更宽深不必更泛化”的有限反侧，较大正则/学习率也退，不能用调参最佳推出普遍最优。全部重复训练/采样、额外梯度与二阶反传、正则搜索和独立test回归均费，CNN时间由2.5到5.5小时非加速。假设、估计或净收益失配时，保已调SGD/AdamW、原batch与直接持出评价，不由小covariance或漂亮谷形批准通用泛化保证。

<!-- source-family:SF-2025-ARXIV-2512-07676 -->

名义步长与权重norm耦合时，还可显式分开方向与幅度：把矩阵写成固定球面方向及左右行列gain的乘积，在optimizer step恢复两份变量，按chain rule分别求梯度、更新并投回声明的球面，再合成下一次forward/backward消费的fused weight。[受限magnitude–direction对照](https://arxiv.org/html/2606.25971v1#S3)因此分开球面归一轴、gain作用轴与两组学习率；gain仍可改变有效矩阵幅度，sphere不等所有参数norm已恒定，归一update、目标radius与有限步角度也不能合成任意optimizer的精确角速度保证。初始化/投影半径、gain近零保护、parameter groups与optimizer状态须共同保存，原印算法与默认radius口径未闭时不补统一recipe。有限宽深LR迁移只针对特定matrix组与配套缩放，token/batch改变仍需另验，免warmup或无decay不授所有恢复/大模型配置；v1只测pretraining loss，不能由约2倍active-parameter compute外推下游能力或wallclock。解融/重融、gain与baseoptimizer状态、投影/正交化、全部LR/schedule搜索和质量回归均计费，fused架构无新增重构不等optimizer免费。归一几何、数值或净质量预算失配时，保已调AdamW/Muon、原warmup/decay与checkpoint，不由可控方向批准通用稳定与净加速。

<!-- source-family:SF-2026-ARXIV-2606-25971 -->

统一提高更新幅度在各方向压力相近时简单；曲率强烈各向异性时，一条分支从已有 preconditioner/gradient-covariance 提出 sharp 子空间，再在其正交补上提高 drive 与 gradient-damping 系数，而保留 sharp 方向较保守的参数。[LITE v1 §5–6](https://arxiv.org/html/2602.22681v1)的 Muon proxy 与 SOAP eigenspace/soft mask 不是精确 Hessian oracle，有限对照中 uniform 增大系数反而比原 Muon 更差；仅增强 drive 或 damping 也不等联合分支。连续 River/common-eigenbasis 假设不能直接认证 noisy 离散 LLM 更新，较少达到同 loss 的 steps 也不是同 FLOPs/总墙钟。投影近似、阈值、搜索和额外算术付费；方向失配、head敏感或质量反退时，回到原 Muon/SOAP 或已调 AdamW，不把局部谱分配写成所有层都可加速的保证。<!-- source-family:SF-2026-ARXIV-2602-22681 -->

要判断较快下降来自“走得更远”还是“方向更合适”，还可以对实际非零更新`Z`分解局部预测：二阶loss下降近似为`<G,Z>−||Z||F²·NDS/2`，其中`NDS=<Z,H[Z]>/||Z||F²`把更新幅度与沿该方向的曲率分开。[一项受限预训练诊断](https://arxiv.org/html/2606.04662v1)在各自轨迹的相近validation loss处比较Muon与Adam，发现一阶收益和更新范数相近、Muon的方向曲率较小；按相同步数比较又会放大差额。对齐loss并不使参数点/Hessian相同，也不是等墙钟或同点因果干预；二阶预测与真实下降仍有余项，不能把全部收益唯一归因于NDS，更不能用较低曲率读数替代任务质量。

这项诊断同时依赖数据、参数组和测量预算：主对照的124M模型把embedding与输出头留给Adam，合成9M语料的不平衡试验也不证明真实长尾语料的普遍定律。层内与跨层曲率都参与完整更新，不能因某项占比增加就忽略另一项；固定二次模型的无动量/精确line-search及梯度—曲率对齐条件，更不能借作真实Adam或大模型的优越保证。应记录checkpoint、实际位移、HVP批次/时点、loss对齐与插值、数据分布及完整optimizer recipe，计入HVP、搜索和质量回归成本；近似失准、质量或净费用不合时保留已调AdamW/Muon及原schedule，不按单个sharpness proxy替换训练方案。<!-- source-family:SF-2026-ARXIV-2606-04662 -->

旧动量跨到了新的参数点时，可以先估计它由于位移而失真了多少，再决定更新方向，而不求逆 Hessian。固定同一个随机样本时，新旧两点的梯度差是沿实际位移线段的 Hessian 作用的积分；若沿该线段独立均匀采一个位置，取该样本的 Hessian-vector product，条件期望对齐该样本的梯度差。若只在末端求值，省去额外选择位置，却只留下受端到端曲率变化约束的近似。[LMO-HCM 的受限分支](https://arxiv.org/html/2512.13227v1#S4)把这种修正交给当前范数球上的方向求解，范数限制的是一步的方向和幅度，不把学习参数固定在那个可行域内。论文的驻点率涉及特定步长、光滑、估计方差与预先长度，并非最后点或同墙钟保证。应与普通动量、同样本两梯度差分按样本、额外反向图和真实费用一起比较；小任务损失下降更快不能据此替换已验配方。曲率随路径变化太快、估计或费用不合时，保原动量或已验近似，另读实际训练与留出结果。<!-- source-family:SF-2025-ARXIV-2512-13227 -->

曲率也可以从连续参数点与梯度的联合历史拟合，而不直接对当前梯度再求导：以带遗忘的中心化协方差回归梯度对参数的局部线性关系，在多变量分支中对估计作对称化，再选择怎样消费特征值和方向。[一份受限OGR对照](https://arxiv.org/html/2512.06969v1)扩展的是早已有的一维/低维路线，不是本稿重新发明梯度回归。历史点须提供足够方向支持，局部性、遗忘率、初始化、covariance正则/求解与实际更新共同决定可用性；不直接AD Hessian仍需矩阵状态、求解和特征分解，也不让负曲率读数自动成为已避开saddle的证明。有限解析函数上同scalar步长、固定步数和多起点最终loss不等匹配调参/函数调用或更短墙钟；回溯次数用尽后返最佳候选也不保证每步下降。全部历史统计、谱/求解、失败试探、重启和独立loss/任务回归均费，神经模型净加速仍未验证。支持、数值或总收益失配时，保已调一阶更新、较简单二阶近似与直接持出评价，不由曲率估计或一组BFGS比较批准通用训练替换。

<!-- source-family:SF-2025-ARXIV-2512-06969 -->

### 曲率参照与矩阵方向的实际消费

沿实际更新测曲率之外，还可以先把model在当前参数处线性化、把loss作二阶近似，再近似求解这一个局部Gauss–Newton子问题，作为优化器的昂贵参照。JVP与内层优化避免显式保存整个曲率矩阵，却没有免掉多次模型运算；半正定也不保证逆存在或每次得到精确最小点。[受限FullGN对照](https://arxiv.org/html/2510.09378v1)以内层Muon和line search求步，内层初态及求解精度仍影响结果，因而不是精确GN oracle。先用AdamW warmup、再以不同token batch比较到达目标loss的步数，只回答所选轨迹的迭代效率；把跨层子问题拆开还改变了曲率近似和可用batch，不能从较少steps推出同token、墙钟或总费用更低。45M/150M的C4实验中，GN实际可能由普通训练的小时级变成天级并占更多H100；内层、搜索、warmup和全部质量回归均须付费。参照应绑定checkpoint、数据批次、局部目标、求解容差与完整预算；数值、质量或预算不合时保留已调AdamW/Muon，不把经验参照称为所有模型的复杂度上界或可部署加速配方。
<!-- source-family:SF-2025-ARXIV-2510-09378 -->

用二阶方法作参照时，也不能把Adam的逐坐标二阶统计直接命名为Gauss–Newton逆：前者依赖所选参数basis以及gradient的均值、方差，换坐标后取diagonal通常不是把原diagonal简单旋转过去。[一项受限Adam/GN分析](https://arxiv.org/html/2510.13680v1)在指定线性平方与logistic条件中比较曲率幂、basis和batch噪声，说明某种近似关系可能由这些条件共同形成，而非Adam无条件就是某个固定GN幂。理论所用期望二阶矩不是实际EMA加momentum，empirical Fisher与GN的联系也有模型/loss假设；fullbatch与噪声主导regime不能合成同一解释。估basis、曲率近似、不同batch/步长与重复训练都付费，受限小模型的局部优势不授权LLM默认改成二阶方案。条件、数值或总费失配时，保留实际AdamW状态/更新、已调一阶配方与更窄同点对照，分别验真实loss下降和held-out质量，不从一个diagonal或近似曲率名批准精确Newton语义与普遍收敛。

<!-- source-family:SF-2025-ARXIV-2510-13680 -->

矩阵方向经过近似正交化后，仍可有逐行幅度差异：一个[受限更新分支](https://arxiv.org/html/2510.05491v1#S3)先对近似Newton–Schulz输出累计每行平方均值的EMA，用它缩放各行，再校准整矩阵RMS。新增的是row状态与后处理几何，不是逐坐标Adam，也不保证缩放后的矩阵仍正交或保持原condition number；精确满秩正交且行数不大于列数时，等row范数还会使这种差额消失。完整row分片可让统计局部，整矩阵正交计算却仍涉及owner、gather/scatter和峰值驻留，分片RMS不能未经核验替代全矩阵RMS。更多状态、矩阵通信、NS计算、布局/超参搜索与全部训练回归都付费；到同loss的steps减少不等总时间下降，optimizerstate较少也不等整次训练显存减半。形状、数值、分片或净质量—成本不合时，保留已调Muon/AdamW与原layout，不由“正交加自适应”批准通用收敛或跨配置净速。
<!-- source-family:SF-2025-ARXIV-2510-05491 -->

不增加row历史状态，也可在有限步Newton–Schulz之后调整每个routed expert的整体试探幅度：对每个logical matrix的方向D计算`rho=||D||F²/d`（d为该矩阵的短边维度），再用`q=clip((rho/rho_ref)^p,q_min,1)`单侧衰减其名义步长。它不改NS、momentum或router，不按token流量分配；即使gate/up物理存储融合，统计仍按各logical matrix。这个energy同时受方向集中与幅度影响，不是scale-invariant stable rank或可靠度。正q只保原NS方向，后续投影、weight decay与低精度写回仍会改变实际位移，q为零也不自动表示权重不变。<!-- source-family:SF-2026-ARXIV-2610-37062 -->

[EnergyCal的受限短预训](https://arxiv.org/html/2610.37062v1#S3.SS2)支持比较这一后处理分支，不证明energy特定分配是稳定性的唯一原因：两MuonH recipe的LR不同，与plain Muon相比还改变optimizer和weight decay；plain Muon内部虽同名义LR/decay，却缺routed-only uniform shrink或同movement-budget控制。两次saved spike的单步干预均未救回，更不能把试探几何当loss因果定理。三个初始化seed、有限4B/top2 MoE与thresholded burden不认证长程divergence概率；plain Muon中程/耗时也有反侧。全部norm reduction、投影/写回、预筛调参与长程质量回归计费；不合时保留已调Muon/AdamW、较保守LR或原decay，不以无新增持久state签发免费稳定和普遍净速。

矩阵方向正交化也不固定它与当前权重的夹角：更新仍可能沿权重径向推动norm增长，使名义LR与相对方向步长逐渐分离。可在原Muon方向形成后减去沿当前非零权重的分量，只留下Frobenius内积下的切向部分；这样平方norm每步只增加步长的二阶项，而非把权重重新缩回固定radius。它与AdamP有投影原理复用，不是首次发明切向更新；新的关注点是放宽半径约束后，整条训练轨迹还能累积多少相对步长。<!-- source-family:SF-2026-ARXIV-2610-37647 -->

[受限范数分析](https://arxiv.org/html/2610.37647v1#S4)在方向有界、权重非零与常LR条件下给平方根级norm上界及累积相对步长下界；累积大只是位移所需条件，不保证真实探索、降loss或泛化。Stationarity结果还要求smooth scale-invariant目标与精确当前gradient、无momentum，不能移给实际Nesterov/近似NS配方。小dense/MoE预训的token-equivalent估计来自loss拟合，不是walltime；投影/NS、状态、LR搜索与全部训练回归均计费。假设、数值或净收益不合时，保已调Muon/AdamW、固定radius或原decay方案，不由较慢norm增长签发通用收敛和训练加速。

### Optimizer Recipe 也包含数据变换

同名优化器在不同 augmentation、sample mixing、label smoothing 与 gradient spectrum 下并不是同一训练机制。尤其对矩阵型更新，收益可能来自优化器与数据管线共同改变的梯度几何，而非单独的 update rule。可复现 artifact 因此必须绑定 optimizer state、数据变换、loss smoothing 与谱诊断；收益是能解释 recipe portability，代价是实验矩阵扩大。数据分布简单且梯度谱稳定时，较小的 optimizer-only contract 仍可接受。现有比较只约束作者披露的 Muon 配方，不证明某一优化器在所有视觉或语言任务上更优。

<!-- source-family:SF-2026-ARXIV-2605-24770 -->

数据“何时出现”与步长“何时衰减”也不是独立旋钮。把高价值mid-training数据全部留到最后，在保持较大学习率时可充分利用它；若学习率已随整个续训过程衰减，同样的末段数据可能更新不足，较早引入并混合原预训练数据反而更好。[固定compute和MT token预算的受限对照](https://arxiv.org/html/2610.29348v1)中，仅改变LR schedule就能反转这些数据时序的排名。因此训练artifact应同时保存每步mixture和LR轨迹，并在同起点与预算下联合比较，而不把replay是否有益写成脱离步长的常识。延迟衰减是待校准分支，不是普适最优比例；dense与MoE对同一衰减规则仍有不同反侧，MT loss改善也不保证旧域保留或下游能力。联合pilot和完整训练增加费用，目标质量、旧能力或预算不成立时，保留已验证的阶段式数据与原LR配方，不从少数局部最优曲线直接推广大模型训练。<!-- source-family:SF-2026-ARXIV-2610-29348 -->

选择数据投放位置，还可先诊断最终模型对各个训练阶段保留了多少，而不只观察样本刚出现时的loss。训练结束后，用最终参数重新评价历史各批，得到随原呈现位置变化的训练重评价曲线；一条[受限AdamW研究](https://arxiv.org/html/2509.25380v1#S3)借步长与衰减形成的历史系数预测其归一化形状，再在同一schedule、固定数据量下比较高价值数据放置。这里的曲线不是在线训练loss，系数也不是每批样本的独立因果贡献；相关性高不保证绝对下游质量，较强保留还可能增加记忆或过拟合。测曲线与拟合需要额外模型、历史batch重评和验证，schedule改变也须重验位置排序；目标质量、旧能力或预测失配时，仍以直接同预算pilot和原数据配方为准，不由代理曲线签发最优课程。

<!-- source-family:SF-2025-ARXIV-2509-25380 -->

同样的非独立性也出现在**归一化层与优化器**之间。只在固定优化器下比较 normalizer，或只在固定 normalizer 下比较 optimizer，可能错过二者相乘后的激活饱和：更新规则改变权重增长速度，归一化的非线性若较早进入平坦区，即使 loss 没有崩溃，梯度可用范围和最终质量也会缓慢退化。替换其中任一组件时，训练 owner 应做至少覆盖旧/新两种组合的 matched run，并联合看逐层 activation 分布、饱和比例、weight/update scale、loss 与 held-out quality；不能从一条训练曲线推出每个组件单独的因果收益。联合实验增加预算，调整激活尺度也可能改变原机制；稳定配方可继续用已验证组合，发现饱和时优先回退原 optimizer/normalizer 或做有边界的尺度校准。[一项 1B 参数、1000 步的 3×2 因子实验](https://arxiv.org/pdf/2604.01563v1)支持 Derf 与 Muon 的特定负交互及尺度修复，不证明所有 bounded normalizer、长训或大规模多机模型存在同一失效。<!-- source-family:SF-2026-ARXIV-2604-01563 -->

动态 gate 自身的分母也会改变权重尺度怎样进入更新，而不只是给同一计算加一个稳定正则。例如以 `|w·x|^(B−1)` 调制线性变换时，只除输入范数与同时除输入、权重范数并不等价：前者比 cosine gate 多出 `||w||^(B−1)`，权重增大可额外放大输出与梯度。即使两条路径仍允许输入依赖的线性解释分解，也不能由“解释精确”推出训练稳定。[一项具名实现修订](https://arxiv.org/html/2611.03438v1#A2)把 legacy scale 改为归一化 cosine factor，新 checkpoint 不再使用旧稿的临时 weight-norm stabilization term；非零向量下的代数差额可核，但实现中的 epsilon/零范数处理仍须另验，不能据此宣称普遍免正则。旧 ablation、视觉语言 token grounding 与人评仍用 dagger-marked checkpoint，部分 legacy baseline 又没有 dagger，必须按具体版本分账，不把全部旧证据移给修后权重，也不将相对 baseline 收益唯一归因于 scale 修复。修订没有提供完整 scale×stabilizer 因子控制，旧路径兼容、全部重训与独立质量/数值回归均计费；身份或更新尺度未闭时保留已验旧 checkpoint/稳定项与匹配配方，不让名称相同的 gate 静默替代计算。<!-- source-family:SF-2026-ARXIV-2611-03438 -->

相同的矩阵优化规则也不必给 Attention 与 MLP 施加同一权重几何。固定整张 Gram 为单位阵的 Stiefel 约束同时固定尺度；只令 Gram 非对角项为零的 DGram 约束仍放开列范数。后者增加可适配自由度，却可能使 Q/K 投影的谱增长放大分数，而 MLP 不直接经过同一种跨位置 softmax 竞争；这只是值得分别检验的模块条件，不是 MLP 永远稳定或 Attention 只能使用一种流形的证明。

[受限 GPT-2 预训练对照](https://arxiv.org/html/2606.13276v1#S3)中，Stiefel-Attention/DGram-MLP 稳定，反向及全 DGram 不稳定；但只用了一个 seed 和共享超参，DGram 管理权重又没有显式 decay，不能排除调步长或加尺度控制后的反例。谱上界与权重增长不替代实际 logit/gradient 因果测量，小幅 validation 差也不签普遍最优。参数分组、宽矩阵转置、约束/回缩、decay 与独立 AdamW 参数组须共同冻结，内层求解、分解及质量回归均付费；尺度、质量或净费用失配时，保留已调 Muon/AdamW、原归一化与显式尺度控制，不由“正交”名称批准全模型替换。
<!-- source-family:SF-2026-ARXIV-2606-13276 -->

在已经满足 `WᵀW=I` 的参数块上，还需分别验收更新方向和更新后的矩阵。普通 Muon 将梯度的奇异值归一后可以直接给出矩阵方向。若每步都要遵守 Stiefel 约束，则候选增量 `A` 还须满足 `WᵀA+AᵀW=0`，才能消去 Gram 变化的一阶项。直接做 polar 归一通常仍有切向误差。[Modular Manifolds 的受限分支](https://thinkingmachines.ai/blog/modular-manifolds/)先在切空间内按谱范数预算求下降方向，再把 `W+A` 通过 polar 回缩到合法状态。只在适当满列秩与数值条件下，这一步才恢复列正交，内层切向残差和回缩后的 Gram 残差须各自检查。谱预算决定这里允许怎样走，无需将其解释成标准黎曼梯度。求可行方向和回缩都增加矩阵计算。原证据是三随机种子、三 epoch 的 CIFAR-10 小 MLP 对照，每步耗时增加。幅度、数值误差或质量收益失配时，保留已验普通 Muon 或 AdamW 与原尺度控制，在实际语言训练规模重新比较。<!-- source-family:SF-2025-TML-MODULAR-MANIFOLDS -->

隐层学习信号也要区分随输入变化的部分与 batch 共享部分。在固定随机反馈把输出误差广播到各层的受限学习规则中，局部外积更新精确包含 covariance 项和 mean teaching×mean activity 项；后者至多 rank one，却可把有界激活推向饱和，削弱输入间变化；若进一步把激活 gate 与输出误差分开，精确式还必须保留 gate–error residual。Readout 拟合先验所需时间又决定这股共享驱动持续多久。忽略 gate–error 相关和上游运动的近似只解释初始阶段，不应成为整个训练或 BP/Transformer 的普遍 collapse 模型。

诊断不能只按 hidden cosine 或参与单元数择 optimizer：特征仍可被独立 reader 解码，幅度缩小却使同一 SGD 读出缓慢；更深 saturation 也可能伴随更快 Adam 学习。减去共享误差、校准 prior 或调整读出时标都须在当前激活、输入均值与 objective 下核验，某些激活中 error centering 反而推高 loss。保留 covariance/方向、信号幅度、任务质量与成本的联合比较，条件失配时回退已验证的普通梯度配方，而不把消除单一 collapse proxy 当训练收益。[必要机制与反例](https://arxiv.org/html/2609.31589v1) <!-- source-family:SF-2026-ARXIV-2609-31589 -->

深度扩展还要求把 **hyperparameter transfer** 与 **feature learning regime** 分开。一个 parameterization 可以让不同 depth 的 activation、gradient 和推荐 learning rate 处于可比较尺度，却仍可能让无限宽极限长期停留在初始化附近；此时 schedule 只是在同一线性化邻域内改变步长，不能凭空恢复跨层 feature learning。

<!-- semantic-body-binding:SF-2025-ARXIV-250501618-COMPLETEP:start -->
更完整的 parameterization contract 同时检查：depth/width 改变后 forward 与 update scale 是否稳定，以及有限训练中 hidden representation 是否实际离开初始化并形成非懒惰特征。前者解决超参数转移，后者决定函数族能否沿训练扩展；二者失败时应先修 initialization、residual scaling 或 parameterization，再讨论 global/layer-wise LR。作者在特定模型形状、recipe 与 Cerebras CS-3 上报告的 12%–34% 只属于该 matched contract，不支持逐层动态 learning rate 的普适方向。成熟参数化在相同深度范围已验证、迁移成本高或 probe 不充分时仍应保留。
<!-- semantic-body-binding:SF-2025-ARXIV-250501618-COMPLETEP:end -->

若训练步用 SAM 这类邻域目标，还要区分**提交给优化器的参数更新**和**求第二次梯度前临时试探的参数扰动**。宽度增大时，原有参数化即使让每层更新仍然有效，按全网梯度范数统一分配扰动，在固定训练时标的宽度极限下也可能只有效扰动最后一层：缩放后的总量看似稳定，前面各层的激活却几乎不动。在 [μP² 的分析](https://arxiv.org/html/2411.00075v1#S4.SS2)里，固定深度、稳定初始化及适用的输出层尺度下，逐层缩放临时扰动可保持各层有效试探；学习率和初始化仍负责持久更新，两者不是同一个旋钮。普通全局半径在宽度固定或只需试探读出层时仍是可校准的简单基线。

因此迁移 recipe 要各测两种位移：标称扰动与每层实际激活变化，以及最终提交更新造成的特征变化。作者在小型 MLP 上联合扫描学习率和半径，并在视觉模型上另测半径迁移；两组有限证据都不证明大模型能转移最优超参数。逐层规则与第二次梯度仍有训练及调参成本；若激活位移、验证质量或总预算不符合目标，应保留原有已验参数化与普通优化器。<!-- source-family:SF-2024-ARXIV-2411-00075 -->

更换矩阵preconditioner后，原width规则也须按实际更新重新检查，不能把未配scaling时的性能消失直接解释为优化器本质失效。[受限optimizer-transfer研究](https://arxiv.org/html/2512.05620v1#S3)在μP、固定训练时标与alignment/low-stable-rank等条件下区分层型，并用谱归一/分块作有限width修正；两次matvec只是online power estimate，不是精确范数或免费控制。Embedding/readout的Adam混用、SOAP初始化/后期rank、weight decay及fixed-token与IsoFLOP规则都影响可比性，不授任意架构/scaling直接迁移。有限语言训练的1.4/1.3 compute multiplier只计Transformer forward/backward且使用基线插值/外推，排optimizer transform，不是净GPU时。应保存层型/初始化、谱估计/零保护、optimizer block、全部调参和真实质量预算；谱/迁移或净费用失配时保已验Adam/参数化、较窄矩阵更新与重新校准，不由漂亮scaling曲线批准全scale加速和生产SLO。
<!-- source-family:SF-2025-ARXIV-2512-05620 -->

参数化还要区分“矩阵自身的范数”与 forward 真正使用的尺度。在噪声与 weight decay 主导的受限配置中，前者可能接近平衡，而数据需要的有效尺度并不相同。一条替代分支写成 `W_eff = sW`，或为行列分别引入可学习 multiplier，让矩阵方向与有效尺度分开适应；这不是另一个 learning rate，也不证明所有矩阵都被同一平衡锁死。已有 RMSNorm、attention 或 SSM 内部缩放可能承担部分自由度，应先辨认 placement 与冗余，再决定是否添加参数。

释放尺度又引入新耦合：乘积保持不变的 reciprocal gauge 可让两个因子一大一小，在低精度下失稳；multiplier gradients 若主导 global clip norm，还会连带压小其他矩阵的更新。来源以轻微 decay 和从 norm 统计中排除 multiplier contribution 缓解这些局部问题，不授权所有尺度参数无 decay、永不 clip 或每层统一添加。Falcon-H1-0.5B 的有限预训练及逐配置调参有局部收益，但 LM-head multiplier 和部分任务也退步；额外参数、状态与搜索费用仍在，fold into inference weights 不等总训练免费。保留已验证参数化作为基线，联合检查 forward/update scale、clip group、held-out 质量和完整成本，失配时撤销局部 multiplier，而不是用“可学习”替代稳定性验收。<!-- source-family:SF-2026-ARXIV-2601-04890 -->

参数化也可以把可训练变量与执行矩阵彻底分开：以 layer、component、坐标、shape 及有限 task ID 描述一个 weight，由共享的小型 generator 生成其数值，再将物化后的矩阵送入目标模型；task loss 经这些值反传更新 generator 的 root parameters。descriptor 定义支持集与参数共享方式，不凭自身提供该任务知识；固定 generator 参数数也不等于固定物化权重、activation、生成计算或执行内存。模型 revision 必须同时绑定 descriptor、generator 和目标结构，不能只保存一个参数计数。<!-- source-family:SF-2026-ARXIV-2604-02215 -->

[UHN 的受限对照](https://arxiv.org/html/2604.02215v1)区分单模型各自训练与六个已见任务的 joint training；持出的 architecture 仍属于预定义 family，极深 CNN 可失败，递归深度增加或多任务干扰也有反退，直接训练和其他生成分支常更好。BatchNorm running statistics 不由同一生成器提供，初始化、clipping、weight materialization 与训练仍付费。这里不批准任意新任务、无限递归或大语言模型净压缩收益；支持身份或质量失配时，保留显式参数、直接训练及已验证的结构化参数化，而非由固定 root 大小签发跨任务泛化。

可训练变量也可以是固定变换基中的部分系数，而不是 generator 的 root parameters 或低秩因子。一条[受限频域训练分支](https://arxiv.org/html/2604.04440v1#S2)只更新二维 DCT 的固定 zigzag 低频支持，每次 forward 用 inverse DCT 物化 dense weight，backward 再把矩阵梯度投影回同一系数集。固定支持定义模型能沿哪些方向学习，不证明任意行列索引都有平滑语义，也不等于低 rank、数值无损或更小的执行矩阵。Tiny character-model 的局部 perplexity 接近，仅支持该质量切片；与低秩基线的系数比例和 learning rate 不同，不能据此授同预算优越。少 trainable state 仍支付 dense weight/activation、变换与优化费用，所测每 epoch 反而约慢20%。支持太窄、索引结构或质量/总成本失配时，保留显式 dense、较宽系数支持或已验低秩参数化，不用参数计数代替 held-out 能力与真实训练预算。<!-- source-family:SF-2026-ARXIV-2604-04440 -->

即使固定参数化，implicit bias 也要说明优化轨迹偏向哪个几何问题，而不是只比较 loss 下降速度。在 smooth homogeneous 的二分类模型、exponential-tail loss 与趋于零但累计时间无穷的 full-batch flow 中，动量更新可在进一步的方向收敛和正 margin 假设下近似相应 norm 的 steepest descent：Muon 对应层矩阵 spectral norm 的最大值，无稳定常数的 Adam 对应参数 l∞ norm，混合更新则由 parameter-group 与学习率配比定义混合 norm。[这一条件分析](https://arxiv.org/html/2602.16340v1)只把极限方向联系到 margin 问题的 KKT 局部驻点，不证明全局最优、泛化优越或方向必然收敛；Adam 另需 ε=0、moment 条件和避免除零的起始梯度假设，Muon 使用精确正交化，非光滑网络还有未验证的 subgradient 条件。生产中的有限步长、随机 mini-batch、AdamW decay、非零 ε 与近似正交化不能直接继承该权限，验证几何还增加对照与长轨迹诊断成本。只有相关假设和实际更新确实匹配，才用 norm 解释轨迹；否则保留成熟 optimizer、实际 held-out 回归和前述状态/schedule 身份，不因一种理想 flow 的 margin 声明替换生产训练方案。<!-- source-family:SF-2026-ARXIV-2602-16340 -->

在next-token预测中，同样的几何解释还须带上训练阶段，而不能直接把“Muon偏好谱margin”移给整条模型。一份[受限softmax理论](https://arxiv.org/html/2611.04465v1#S3)先在正交token、均匀单token映射与零初始化下，用精确polar更新学习合成OV矩阵，再冻结它训练合成KQ；还要求正确token在context中不稀于各错误token，并存在共同可分的路由矩阵。满足充分预处理和小步长等条件后，KQ的归一谱margin趋向最优，但固定OV仍决定预测概率的上限；对新context的结论也只覆盖同query下训练排序可连通的组合。阶段、表示和可分性是证明的一部分，不是LLM训练已经自动满足的事实。精确分解、全batch与两阶段制备都付费，有限Newton–Schulz、随机梯度及深层联合训练不继承该定理；条件或实际质量不合时，保成熟Muon/AdamW配方和独立held-out回归，不由一种理想margin解释批准生产替换。<!-- source-family:SF-2026-ARXIV-2611-04465 -->

目标在某种矩阵范数下光滑，也不要求优化器永远选择同一种几何。有限 p>2 的 Schatten-p 更新保留奇值幅度的分数幂，接近谱范数端点才趋向统一奇值方向；改变 p 同时改变可用加速、初始到最优点的半径以及噪声须满足的对偶范数矩条件。[受限凸优化分析](https://arxiv.org/html/2606.15268v1#S4)据此把几何选择与矩阵有效维数、oracle预算和batch共同比较，而不从“匹配光滑性”直接宣布谱几何最优。跨范数转换采用最坏界，半径与噪声常数也会移动比较边界，不能只比收敛指数或把上界排序当实际训练赢家；非凸LLM更不能直接继承这份凸保证。Oracle次数不等token独立性或墙钟，SVD/近似映射、状态、全部batch训练与质量回归均付费；噪声矩、几何或净费用不合时，保已调Muon/AdamW/SGD及原schedule，用匹配训练验证有限p候选，不由宽深缩放类比或理论切换建议批准大模型无损更换优化器。

<!-- source-family:SF-2026-ARXIV-2606-15268 -->

谱形状还可以由单步曲率模型提出，而不是先指定一种矩阵范数。把矩阵更新写为W−Q，G为当前梯度；若层输入在单位球上均匀、高阶余项只依赖扰动长度，且相关旋转与扰动解耦，可用`−<Q,G>+E H(||Qζ||)`近似一次更新的目标，其中ζ是球面方向。[受限各向同性曲率分析](https://arxiv.org/html/2511.00674v1#S2)先以旋转不变的penalty和trace不等式得到与G共左右奇空间的最优解；进一步在光滑、严格递增且凸的`q(x)=H(sqrt(x))`子类下，更新奇值保持原次序、两两比值不增。这个弱均匀化结论不规定学习率，也不要求奇值完全相等：二次H给出与G成比例的更新，四次H通常仍保留不同奇值。它解释的是模型内谱变换的条件，不证明真实训练后激活球对称、Hessian各向同性或所有层应完全正交化。

完全拉平奇值需要更强的曲率形状。在行数不少于列数、G满列秩的同一模型中，若凸H在某半径的左右导数形成足宽区间，可使该半径乘polar方向满足最优性条件；对奇值不全相等的G，若H在该半径光滑，完全polar反不能满足相应条件。宽矩阵和秩亏情形不能无条件照搬这份结论，有限Newton–Schulz近似也未必保谱次序。单一小GPT2的平均余项增长观察不认证真实曲率有这种kink，更未证明含momentum、随机batch与跨层耦合的多步训练最优。拟合H、求期望/谱变换、数值近似、调参与完整质量回归全部计费；几何假设、近似误差或净预算不合时，保留已调Muon/AdamW和实际loss及下游回归，不由更均匀奇值批准默认更换优化器。

<!-- source-family:SF-2025-ARXIV-2511-00674 -->

多个参数块采用矩阵几何时，还需单独规定块之间如何共享更新预算。对同一梯度估计，在单位范数球上最小化线性项，与加入范数平方正则后求最小值，可给出相同方向，却保留不同的幅度；进一步用weighted mixednorm组合各块，外层范数便决定逐块半径是独立限制，还是随全组相对梯度尺度共同分配。[受限Schatten-family分析](https://arxiv.org/html/2606.15702v1#S3)把块内奇值形状、块间权重和全局step拆成三份选择，而不是让每层各自正交化后就默认等价。光滑常数、无偏与噪声covariance、独立batch仍是对应驻点分析的条件，“dimension-free”不使这些常数或矩阵运算免费，也不保证任意LLM收敛或更好泛化。全组norm/scale、矩阵近似、momentum状态、全部训练和质量回归须共同绑定；几何假设、跨块尺度或净费用失配时，保已验证的parameter groups、Muon/AdamW/SGD及原schedule，不由相同局部方向批准无损更换完整优化器。

<!-- source-family:SF-2026-ARXIV-2606-15702 -->

工程上，使用 factorized weights、structured adapters 或带内部 gauge freedom 的模块时，应把
optimizer、parameter groups、state dtype、initialization 和 schedule 纳入同一实验身份。除训练
loss 外，可以构造保持函数不变的 symmetry twins，检查不同 basis 下的 function-space trajectory、
held-out quality 与 optimizer-state divergence；若差异显著，就不能把参数 basis 当成无关实现细节。同一检查也适用于把梯度当重要性的测量：例如成对Q/K作互逆缩放可保attention函数，却让两侧参数梯度相反缩放，因而raw norm的head排名、剪枝或裁剪决定并非仅由函数确定。[GRR的受限审计](https://arxiv.org/html/2611.02052v1#S2)要求先验证forward在声明容差内保持，再比较同一决策；应与function-space干预或相应对称性下的归一分数作对照，不把所有input/mask梯度也判为失效。消除坐标歧义不保证剪枝有用，有限精度、完整重评分与质量回归仍须付费；无法确认等价或收益时保原参数化与未剪模型。
<!-- source-family:SF-2026-ARXIV-2611-02052 -->

原生低秩预训练还要控制两个 factor **同时更新后的复合移动**，这与上述 basis 对称性是不同的条件。令 `W = A B^T`，`ΔA`、`ΔB` 表示实际参数增量，则 `ΔW = ΔA B^T + A ΔB^T + ΔA ΔB^T`；分别限制 factor 的梯度或名义步长，不会自动限制 `W` 的移动。一个可选分支把两项实际 update 的 spectral norm 都界在 `ρ` 内：`||ΔW||₂ ≤ ρ(||A||₂ + ||B||₂) + ρ²`。只有在 `ρ < 1`、使用真实 factor norms 且两项 update 确实满足该界时，选择 `ρ = η / (||A||₂ + ||B||₂ + 1)` 才足以推出 `||ΔW||₂ ≤ η`。这将局部步幅与当前 factor scale 耦合；它限制的是单次复合参数移动，不是训练收敛、泛化或任意输入的 activation 变化，后者还乘输入范数。<!-- source-family:SF-2026-ARXIV-2602-12429 -->

[必要原生低秩证据](https://arxiv.org/html/2602.12429v1)的实际算法用一次 power iteration 估计 factor norms、五次 Newton–Schulz 近似正交化，因而不能把条件界当成已实现的硬保证：低估 factor norm 或近似 update norm 超出一都会使预算失配。Norm estimation、额外矩阵运算及其 state 要进入 optimizer/checkpoint 身份，同时监测实际 `ΔW`、activation、loss、held-out quality 和完整训练费用；稳定移动也不能补回过小 rank 丢失的容量。近似不可靠时可增加保守校准、显式检查/裁剪复合移动、减小步长，或回退成熟 dense/辅助 full-rank 配方；这些回退仍须各自验证。受测 factor 模型在同 FLOPs 下可有更多 token 暴露，不能由其质量曲线推出同数据收益、所有 dense 训练都稳定，或把算术 FLOPs 节省写成硬件推理 SLO。

若压力是固定低秩支集限制从零训练，也可以保留dense基座，用左右对角变换与低秩增量共同参数化有效矩阵，再周期性把增量merge入基座。[Bi-Phase的受限分支](https://arxiv.org/html/2610.37934v1#S3)只merge并reset低秩UV，对角参数继续保留；这改变跨阶段可达的更新方向，不是永久冻结在同一低秩空间。但rank上界不证明实际达到该rank，也不保证能表达任意dense矩阵，不能把更丰富的累计更新直接换成更好泛化。100M–1.5B比较虽然同steps/tokens，learning rate仍不同；主体BF16而diagonals另用FP32，100B-token设置的Full训练下游均分更好。因子/对角state、merge/reset、dense执行矩阵、全部训练与质量回归均付费，GH200受测节省optimizer内存却约增7%墙钟，custom kernel仍是未来优化。容量、稳定性或净成本不合时保留成熟dense、原生低秩或原schedule，不从少trainable state批准免费加速或任意rank恢复。<!-- source-family:SF-2026-ARXIV-2610-37934 -->

另一条实验性分支不是要求 optimizer 对任意 basis 完全不变，而是在每次更新前主动选择更有利的
orthogonal coordinate system：先根据梯度或参数结构估计 rotation，再在旋转空间执行 adaptive update，
最后映射回原参数空间。它试图缓解坐标尺度失衡，但 rotation 本身成为训练状态和计算图的一部分：

```text
gradient / parameter statistics
→ estimate or update orthogonal transform
→ rotate update coordinates
→ apply preconditioned optimizer step
→ inverse map and checkpoint transform state
```

收益与代价必须一起看。更均衡的坐标可能改善特定模型的训练稳定性；额外矩阵运算、通信、transform
初始化、数值误差和跨 world-size checkpoint migration 也会增加。固定 Adam 在其成熟 kernel、状态恢复和
调参经验更重要时仍然合理。作者在有限模型和训练配置上的 loss/benchmark 改善只证明这种 actuator 可行，
不证明某个旋转规则是通用最优 optimizer。

Optimizer state 与 parameter application 也不必总是同一稠密度。Dense Adam 让每个 gradient 同时更新 moments 与
parameters，语义最清楚；实验性 masked-update 路线仍让 dense gradient 进入全部 optimizer state，只随机选择部分
parameter blocks 应用候选 update：

```text
dense gradient
→ dense first/second-moment transition
→ candidate adaptive update
→ block mask and optional alignment damping
→ sparse parameter application
```

若只用 Bernoulli mask 并按保留概率缩放，candidate update 在条件期望上可保持一致；一旦再用 gradient–momentum
alignment 做 damping，就引入了有意 bias。被 mask 的 block 也不是“冻结”：其 moments 已改变，下一步的候选 update
依赖这次 gradient。它可能在特定 heavy-tail/heterogeneous curvature 设置中改变 implicit bias，却没有减少 backward，
也不自动减少 optimizer memory 或通信；mask RNG、block identity、score EMA 与 dense-state/sparse-application 都必须
checkpoint。论文的小模型结果不能证明大规模分布式训练存在 wall-clock 收益，dense update 在实现成熟、景观较均匀或
可复现性优先时仍是基线。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-18999:start -->
归一化 optimizer 还必须把“选择方向”与“选择 step scale”拆开。固定 scale 在几何、训练预算与轨迹半径稳定时仍是
最易复现的基线；这些条件变化后，同一 normalized direction 可能因半径失配而过冲或停滞。一个受限分支保留 Muon
方向作为 proposal，再从已经探索的 trajectory radius、局部下降 certificate，或重新居中的 scalar search 推导
step radius。于是 optimizer owner 不只保存 momentum，还必须把 scale certificate、参数块身份与 checkpoint
transition 一起版本化。

这种自适应半径降低手工 scale sensitivity，却新增 trajectory/certificate state、标量搜索成本和理论假设依赖。
certificate 错误、轨迹爆炸、star-convex 等假设不成立，或搜索成本超过收益时，应回退 tuned fixed-scale Muon、
clipped trust radius 或 AdamW，而不能沿用失效 certificate。现有理论分别受 bounded trajectory、smooth
star-convex、bounded initial sublevel set 与 majorized search 条件约束；实验只覆盖 GPT-124M/WikiText-103、
ViT-Tiny/CIFAR-100 及附录小型配置，不证明大规模或分布式预训练的 wall-clock 优势。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-18999:end -->

选择谱方向之前，还可先问当前参数块面对什么输入几何。令A为该矩阵实际消费的activation，G为同一block的gradient，分别记录`st(A)=||A||F²/||A||op²`与`nr(G)=||G||*²/||G||F²`；这里星号表示核范数，不是weight rank。一条[受限局部分析](https://arxiv.org/html/2512.04299v1#S4.SS4)在明确光滑/曲率与各自步长的二次模型中，用`nr(G)≥st(A)`比较谱更新和Euclidean更新的下降下界：输入能量集中而gradient奇值较分散时，谱几何值得列入候选，不是低rank本身就批准更换optimizer。<!-- source-family:SF-2025-ARXIV-2512-04299 -->

两个下降下界的大小不决定实际下降量排序，两种step的高阶余项也不能当相同常数抵消；Gaussian初始化、非中心ReLU形成的spike更不能推广为所有训练状态，gated/SwiGLU就有谱方向失去优势的反例。应将block/activation位置、batch/checkpoint、实际map与步幅同测，并由独立训练质量和总费用验收，而不从一个rank阈值推MuON完整收敛或普遍更快。取得A/G、谱统计、近似polar与额外pilot都付费，有限小模型或借引消融不授大规模因果；判据、数值或预算不合时，保调优Euclidean/AdamW、已验Muon与较小试训，不把局部surrogate变成线上自动切换保证。

归一化方向还要区分理想 sign 与有限数值 map。将每个非零奇值直接变成单位幅度，固定 step 下的小 momentum 不必产生小更新；一个受限分析分支改用 `s/sqrt(s²+ε²)`，让近零奇值的更新逐渐消失。它可写成带正定 preconditioner 的 heavy-ball；ε提供谱下界，却不自动提供轨迹上的上界，更不能由单步有界直接推出全轨迹有界。

相应渐近保证依赖光滑、proper、全局PL、唯一minimum与受限步长/momentum等条件，不能替代普通训练的经验验收；finite Newton–Schulz polynomial与该soft-sign代理也未被证明全局相等。调整数值regularizer会同时改变有效增益和计算路径，有限固定batch诊断中能抑制振荡，不代表正常采样训练、泛化或wall-clock改善。应绑定实际map、regularizer、momentum和schedule做匹配比较，条件失配时保留已验证的Muon/AdamW配方，而不从代理定理签发实现收敛保证。[必要理论与诊断](https://arxiv.org/html/2609.30546v1) <!-- source-family:SF-2026-ARXIV-2609-30546 -->

有限 NS 本身也须连同输入归一和步幅一起判断。在无 momentum、无噪声的 SPD 左乘矩阵二次问题上，[常步长反证](https://arxiv.org/html/2610.27747v1#S2)把每奇值的 gain 与总 update length 分开：可达范围内 gain 有正下界、有限上界时，小步长可线性收敛；同一 NS polynomial 若仅除当前 gradient norm，非零更新不随误差消失，几乎所有初始化反不收敛。加 ε 可形式上回到 bounded gain，但默认 tiny ε 给的充分步长界极小，不能把形式分类当实际稳定 recipe。核范数缩放是 unbounded gain 仍可收敛的特定构造，单说 length 趋零却不够，分数幂 map 仍能成 cycle。归一常数、map、gain 与 schedule 须共同保存并计全部求值/回归费用；动量、随机 gradient 或非凸网络不在这份证明内，保留已验证的 Muon/AdamW、warmup/衰减和实际质量检查，不由更精确 polar 或一条 toy 收敛曲线批准更换训练。<!-- source-family:SF-2026-ARXIV-2610-27747 -->

有限正交化还可以联合选择多项式的计算图与数值路径，而不固定重复同一阶数：复用少量Gram-polynomial buffers，用对称矩阵核计算高阶circuit，再按shape相关FLOP、buffer和rounding约束搜索系数/迭代安排。[Polar Switch的受限构造](https://arxiv.org/html/2610.26742v1#S3)利用精确算术下这些buffer同谱、可交换的性质；但实际逐轮低精度存储会产生不在同一谱基的加性误差，满足标量乘性模型也可能实测越界。更低polar误差不自动更低训练loss，等乘法次数不等GPU费用，基线的中心化与epilogue实现也会改变比较。搜索、临时buffer、cast/store及独立训练回归均计费，kernel省时不是全step收益；shape、精度或稳定性失配时，保留已验Newton–Schulz、成熟Muon/AdamW与原幅度控制，不由更高degree批准训练替换。<!-- source-family:SF-2026-ARXIV-2610-26742 -->

如果把梯度投影到低秩坐标，再在其中维护优化器状态，降低的是状态容量，不等于模型权重本身低秩。周期性 SVD 用某一步的梯度换一组基，易于实现，但两次刷新之间基可能过时；[Online Subspace Descent v1 §3.2、§4](https://arxiv.org/html/2408.12857v1#S3.SS2)改为随梯度在线更新基。如果一条轨迹始终把非零的完整梯度投影成零，投影梯度消失便不是收敛证据；连续模型中的下降函数也不能排除这种盲区，更不能替有限步长、随机 minibatch 或任意 rank 保证稳定。应同时观察投影保留的梯度能量、basis 更新与临时显存费用，以及在等预算与匹配质量下的训练墙钟；基更新失稳或净收益不足时，保留周期 SVD 或已验证的全状态优化器。<!-- source-family:SF-2024-ARXIV-2408-12857 -->

低秩也可以只改变正交化的输入支持，而保留完整梯度与momentum：先对当前momentum作随机sketch和QR，得到列正交基Q，再计算并映回小矩阵的polar方向。[一个受限低秩Muon分支](https://arxiv.org/html/2509.11983v1#S3.SS1)在精确算术下得到的是投影矩阵QQ^T M的matrix-sign，不是原M的matrix-sign；小的矩阵重构误差不能自动保证更新方向接近。原驻点分析把逐步缩小的核范数残差、指定步长/动量和光滑及噪声条件一起作为前提，必要时rank可增至full；固定rank、有限Newton–Schulz和实际weight decay不能仅由名称继承这份保证。Rank、sketch/QR及随机状态、近似map和schedule因此属于optimizer身份，完整M仍须保存。投影/分解、lift、搜索与完整训练都计费，局部正交化更快也不保证训练净收益，所测小模型和部分rank仍有质量或时间反退；残差、质量或总费失配时，提高rank或保留已验完整Muon/AdamW与独立回归，而不把低秩投影当作无损数值替换或state压缩。

<!-- source-family:SF-2025-ARXIV-2509-11983 -->

低秩也可以真正改变历史状态的存储，而不只压小完整 momentum 的正交化输入。一个受限分支用同一份新样本在相邻两个参数位置求梯度，作 STORM 式方差缩减修正，再选择保存 dense momentum，或将修正后的历史压成随机 SVD 因子并用于矩阵方向更新；后者减少的是常驻历史因子，不取消当前 dense gradient、分解工作区和近似正交化费用。这与保留完整 momentum 的投影分支不是同一状态合同，两次梯度求值也不能记成一次。低秩版本的收敛还依赖原文特定尾谱条件及随 momentum 系数、rank 和训练长度变化的误差界，不能教成任意固定 rank 的无条件保证。小模型对照中，较少内存可以伴随更差 perplexity 或准确率，未报告的完整墙钟不由状态字节补证。梯度修正、QR/SVD、临时矩阵、搜索及完整训练都计费；尾谱、数值或质量不合格时，提高 rank、保留 dense 修正状态或回退已验 Muon/AdamW，不把 state 压缩当作无损更新或净加速。

<!-- source-family:SF-2025-ARXIV-2509-14562 -->

方差修正与momentum还应按实际消费次序分开：同一新样本在相邻参数点的梯度差，可以直接修正历史momentum，也可以先维护递归梯度估计、再用另一层momentum平滑后交给矩阵方向map；一般不能交换或把两层状态并成一个buffer。[MuonMVR的受限分支](https://arxiv.org/html/2512.16598v1#S3)比较这两条更新链，第二种选择增加状态/时钟而不是免费旧batch复用，两点仍需两次梯度。其逐block梯度差若只由该block参数差约束，就对其它block的耦合施加强条件：两点在此block相同而其它block不同，右侧为零便要求此block梯度也相同，不能仅凭普通网络光滑就继承该理论率。应保存同样本随机性、两参数版本、修正/平滑系数及实际polar近似，区分条件证明与耦合网络经验。小模型单次调参后的loss、部分batch近持平与不同参数预算不认证普遍更快；全部两点反向、双历史、矩阵map和搜索/完整训练回归均付费。假设、噪声或净质量预算不合时，保较简单修正状态、已验Muon/AdamW与独立试训，不由较好oracle率或一步更低loss批准全网络保证和墙钟加速。<!-- source-family:SF-2025-ARXIV-2512-16598 -->

方差缩减的历史也可以按数据组保存，而不为每个sample保一份控制变量，或周期性重算全数据梯度。对等大小的嵌套有限和，每组保一份梯度估计；用一枚全局coin决定是否刷新某一组的完整局部梯度，其余估计以同一样本在相邻参数点的差更新，可限制同时发生的local reset。[受限分组分支](https://arxiv.org/html/2606.15832v1#S3)在组数多于组内样本数时，另由少量active组的差分提供共享drift，交换的是计算与跨组误差，而非证明未采组已被真实观测。组内/组间相似性需分别检验，任意分片不自动有利；每组状态仍是一份完整参数维向量，不是常数内存，也不是分布式零通信。局部完整梯度、两点差分、全部组状态与drift维护、分组/调参和独立质量回归均付费，合成logistic的oracle轨迹不授LLM显存或墙钟加速。分组支持、相似条件或净费用失配时，保普通minibatch、较简单方差缩减和已验optimizer，不由免周期globalrefresh批准全流程从未全量诊断或新训练配方无损。

<!-- source-family:SF-2026-ARXIV-2606-15832 -->

也可在同一参数位置把minibatch分成控制与预测两部分：控制部分同时求真梯度和便宜预测，其余只作预测，再以控制上的平均残差修正预测均值。[受限梯度预测分支](https://arxiv.org/html/2511.05187v1#S3)在固定预测器与独立同分布采样条件下保期望，却用更大方差和预测器状态换少量backward；方向cosine、尺度比与实际费用须共同验，不能只监一个相似度。低NTK总rank不单独保证head梯度足以重构trunk，同control拟合预测器也须另核数据依赖，不能借无偏式批准完整训练recipe。全部预测/真梯度、拟合与刷新、线代/驻留及独立任务回归都计费，便宜forward的代理价格不代端到端GPU账。预测漂移、校正噪声或质量费用不合时，提高真实梯度比例、冻结/重估预测器或回原minibatch与已验optimizer，不由少backward批准无损训练和普遍净速。<!-- source-family:SF-2025-ARXIV-2511-05187 -->

### 多 Optimizer 组合的次序也是训练状态

<!-- semantic-body-binding:SF-2026-ARXIV-2605-21104:start -->
若一个 step 组合多个 optimizer，更新顺序也会成为训练身份：非交换算子使 `A→B` 与 `B→A` 到达不同参数状态。
HORST 一类 learned composition 可以按局部信号选择顺序，却新增 controller state、额外 probe 与过拟合特定训练段
的风险。作者实验只能支持披露模型与 horizon；顺序收益不能在 matched run 重现时，应回退单一 optimizer 或固定、
可复算的 composition，并把每个子更新与 checkpoint 顺序完整记录。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-21104:end -->

### Optimizer State 也必须服从数据与硬件契约

私有梯度进入optimizer之前，融合执行也必须保留原算子的依赖，而不能只看少了多少HBM往返。对每层线性权重，每个sample的梯度先沿该sample全部token求和，再在该层完整参数坐标上归约范数；只有这份范数就绪，同sample各tile才能使用一致裁剪因子，随后按声明的logical batch聚合并加噪。把token局部平方直接相加、先混合不同sample再clip，或让部分tile提前消费未完成的norm，都会改变这个对象。受限[FlashDP执行分支](https://arxiv.org/html/2507.01154v1)以小型norm统计跨GPU blocks协调裁剪，但实际说明仍用多kernel完成边界同步，不是理想图中的全部单kernel或已证零spill/重算；per-layer裁剪也不等全参数flat裁剪。原文sum/mean噪声缩放、microbatch累积和多层/多卡会计尚未闭合，局部吞吐与四位validation loss一致不能替隐私等价签字。逐样本身份、裁剪坐标、unscale/clip/noise次序、随机数及累积/归约版本须联合核验，norm暂存、atomic/同步、多launch、完整训练与独立质量/隐私校验全付费；边界或会计不明时保留显式逐样本基线与已验证的私有训练，不用kernel提速取消原保护单位和发布条件。
<!-- source-family:SF-2025-ARXIV-2507-01154 -->

在差分隐私训练中，梯度先经过裁剪与加噪得到 privatized gradient，再进入 temporal filter；过滤后的 DP noise 随后参与 AdamW 的一阶、二阶矩估计。若二阶矩仍直接扣除未经过滤的 DP noise variance，优化器就会错误校正 filter 已经改写的噪声贡献。Filter-aware innovation bias correction 针对这一 filtered-noise contribution 做校准，但依赖过滤器与噪声模型被准确记录；模型失配时，保守的 DP-SGD 或重新校准仍是必要 fallback，而不能因为 loss 下降就假定隐私与收敛同时成立。

<!-- source-family:SF-2026-ARXIV-2605-03425 -->

私有梯度进入非线性矩阵 optimizer 后，还要区分输入噪声的零均值与更新输出的均值：momentum 经有限 Newton–Schulz map 近似正交化，可能产生有偏的输出扰动。一条[受限 DP-Muon 分支](https://arxiv.org/html/2605.12994v1)在冻结 clipped-gradient 路径与光滑性条件下，用额外对称 Gaussian probes 估计平滑差额，再校正领先偏差项；这不恢复无噪声梯度，也不是实际 adaptive history 上的无偏定理。[后到修订](https://arxiv.org/html/2605.12994v2)改用 global clipping、fresh-noise 条件分析与平滑 map，提示旧累积噪声方差不能直接冒充当前条件方差，但这些新结果不倒填首发。原 v1 同 lot 的多矩阵发布须联合会计，shuffled fixed-size 采样与 subsampling 近似也仍需独验；post-processing 只保已经有效的私有 release，不替原裁剪/采样/会计补证。J=1校正共三次矩阵 map，probe 方差、逐样本计算、参数分支及完整训练/调参都计费，较小输出偏差不保证更好 loss，所测任务仍有反退。光滑条件、隐私会计或效用不通过时，保留已验证 DP-SGD/DP-Adam与原显式路径，不由正交化或 bias correction 自签隐私与收敛。<!-- source-family:SF-2026-ARXIV-2605-12994 -->

私有裁剪的影响还可按更新几何拆开：若norm-LMO对输入正scale不变，clipped mean沿真实gradient的正比例部分不改变方向，剩下的projective residual才进入下降误差。[DP-Muon的条件分析](https://arxiv.org/html/2610.24736v1#S3.SS1)以centered variance控制这份残差，并不使裁剪无偏或消除fixed-threshold误差floor；exact LMO、光滑性及filtered-noise条件也不能直接交给有限Newton–Schulz实现，谱几何条件没有覆盖该文实测配置。私有训练中的batch还改变step数/会计和optimizer排序，不能照搬非私有最优recipe。逐样本计算、正交化、全部调参及独立privacy/效用会计均付费；保护单位、noise或效用失配时保已验证DP-SGD/DP-Adam，不由后处理性质或更低局部loss批准更强隐私、实测收敛或大模型迁移。
<!-- source-family:SF-2026-ARXIV-2610-24736 -->

裁剪几何也可以进入私有化之前，而不只在已经加噪的梯度上校正二阶矩。一个[受限自适应分支](https://arxiv.org/html/2507.01129v1)用前一步私有矩状态提出逐坐标scale，对每个sample的梯度缩放后再clip、聚合与加噪，随后映回原坐标交给Adam；它改变裁剪坐标与噪声形状，不是将当步未私有的预条件器免费交给更新。无偏的二阶矩估计可能为负，截零与数值epsilon又改变有效步长，因此矩无偏、噪声RMSE、privacy accountant与真实训练utility须分别验收；前后scale近似不变也需要额外条件，不能只由beta接近1推出。小型语言模型对照支持该操作点，却不能覆盖全部任务或用户级隐私；应绑定前置状态来源、sample邻接/参与、裁剪坐标、scale/逆映射和跨步噪声机制，计入逐样本计算、矩状态、调参及完整会计费用。几何失配、原矩角色未闭或效用回归时，保留普通DP-SGD/已验证的DP-Adam与显式裁剪路径，不从局部loss改善签发更强隐私或无条件收敛。
<!-- source-family:SF-2025-ARXIV-2507-01129 -->

逐样本裁剪的径向形状本身也会改变训练，而不只由一个阈值决定。[一条平滑分支](https://arxiv.org/html/2510.01447v1#S3)将梯度乘以 tanh(C/(||g||+ε)) 后聚合加噪；对固定同一非零 g、C>0 与 ε≥0，其输出范数严格小于 min(||g||,C)，可以保留大范数样本间的区别，却不是比 hard clip 保留更大范数或原比例。跨样本重权和相消会改变聚合方向，降低 C 也同时改变信号与噪声；不同训练轨迹的聚合 norm 不能当同 g/C 的因果对照。阈值再由 noisy count 自适应时，固定 C 的敏感度界不能替完整更新与隐私会计，未闭参数或符号不补成可执行配方。有限实验的组间 loss gap 有改善也有反退，gap 更小还可能伴全部 loss 变差；须同时绑定组人口、sum/mean reduction、绝对差的聚合次序与各组质量，不由平滑名称授公平或临床效用。逐样本求导、阈值噪声、选参/早停、重复训练与群组审计均付费；会计、人口或效用无法验收时，保留已验 DP-SGD/DP-Adam、显式裁剪与独立组评估，不由一个目标 ε 或较小 gap 签发隐私与公平保证。

<!-- source-family:SF-2025-ARXIV-2510-01447 -->

DP 裁剪之前也有另一层可控压力：conditioning 的少数极端 gain 触发全体 per-example gradient 同比缩小时，未产生尖峰的坐标也会损失更新。一条前向分支先将 condition 投影到 L2 球，再以 tanh 限定 AdaLN shift/scale/gate，后续仍执行原 DP-SGD 裁剪与加噪。[DP-aware AdaLN-Zero v1 §3–4](https://arxiv.org/html/2602.22610v1)的匹配 C/σ 对照中 clipping 频率近似未变，改善主要是尾部严重度而非普遍减少裁剪；两个敏感度上界之比也不是实际敏感度比。它不能代替邻接定义与 privacy accountant，rolling windows 更不自动拥有用户级 DP。前向限幅会丢 conditioning 信息，bound 搜索、训练和独立隐私/质量检查均有费用；条件失配或效用退步时，保留普通 DP-SGD 或重校限幅，不因相同 noise multiplier 签发更强 privacy 保证。<!-- source-family:SF-2026-ARXIV-2602-22610 -->

硬件误差还可能进入更新方向，而不只是梯度的随机噪声：analog in-memory training 的正负 pulse 响应不对称时，器件 symmetry point 不等于 loss 的驻点。先估计并静态零移位在器件稳定、校准预算足够时合理；在线分支则用 analog 辅助状态 `P` 和 digital EMA `Q` 跟踪偏移，让梯度在 `W+γc(P−Q)` 的混合坐标求值，其中 `c` 是翻转符号的 chopper，而不是只在主阵列 `W` 上求梯度。EMA、符号、参考点和周期同步因而属于同一 optimizer state；额外 analog 副本可减少频繁 programming，却增加阵列、读写与同步成本。[受限动态校准对照](https://arxiv.org/html/2602.21321v1)只支持 AIHWKit 模拟中披露的响应/噪声、MNIST 及部分 analog ResNet 设置，各方法调参并不完全相同；pulse 数也不含完整 IO/能耗。强凸、响应与梯度条件下的理论不能迁作任意神经网络收敛证书。器件模型、追踪或质量验收失配时，保留静态校准、原更新或数字训练，不能由更少校准 pulse 直接承诺端到端节能。<!-- source-family:SF-2026-ARXIV-2602-21321 -->

低秩分解也只有映射到硬件支持的执行结构时才会产生真实吞吐。将低秩参数化与 2:4 structured activation sparsity 联合设计，可能同时降低算术与内存成本；代价是稀疏模式、kernel 可用性和精度恢复一起成为训练 artifact 的一部分。没有对应 kernel 或 workload 不能维持结构稀疏时，普通 dense/low-rank 训练仍可能更快。

<!-- source-family:SF-2026-ARXIV-2605-03667 -->

削减训练的持久状态，可以直接改变从零训练的参数化。[SLTrain](https://arxiv.org/html/2406.02214v1#S3)令有效权重 `W=BA+S`，训练低秩因子和预选稀疏坐标的值，Adam 状态随这两类参数保存。调用现有稠密算子前构造 `BA` 并将 `S` 累加到指定坐标，反向根据保存的因子、索引和值重构所需权重，再把稀疏梯度取回原坐标。参数和优化器状态省下的空间要扣除索引，并和临时稠密张量、重构时间及训练质量分别核算。指定模型的低秩与稀疏对照支持在该工作点折中容量；从稠密等价形状和更少持久参数无法推出稀疏内核吞吐。 <!-- source-family:SF-2024-ARXIV-2406-02214 -->

硬件友好的稀疏还可以成为权重学习的约束，而不只约束activation：训练时保留dense模型权重X，同时用低秩L与按非重叠block成组的S解释它，以任务loss和X−L−S的耦合罚项共同更新。Block整体soft-threshold而非逐元素删除，使模型在初训中适应后续消费的结构；但group-LASSO、ADMM与低秩分解本身不是新原理，dense任务权重也不因存在稀疏副本就免算。低秩更新可warm-start缓存的右基，只做一步正交迭代与QR来近似SVD，减少分解费用；这不是每步都取得精确奇异向量，也不证明非凸训练全局收敛。按有效rank和零block比例调正则的controller，需要连同目标、尺度与历史状态一起保存。

训练后的预算交接还须明确压缩器如何消费这些成分。[受限结构化分支](https://arxiv.org/html/2610.31897v1)先按每stored parameter的权重谱/块平方范数分配rank和block容量，再交替拟合dense X−S的低秩项与X−L的block项；这里的energy指权重二阶幅度，不是物理能耗。固定容量下的精确局部投影可使重构误差不增，却不认证全局最优、任务loss单调或任意小预算质量不变。部署时以两次dense低秩乘法后累加block-sparse贡献，压缩产物、索引布局和kernel必须共同发布；不需额外校准数据或再训练，不等准备成本为零，也不意味着任意旧checkpoint已学会目标结构。

原文同一unstructured checkpoint在压缩时强加较粗blocks会明显损坏质量，说明后置结构约束不能假定免费；但训练配方与kernel一起改变的吞吐差，也不能全归给某一个正则项。作者Llama-350M/1B和Qwen-1.7B蒸馏对照只支持有限质量—容量—执行前沿：细block可能保留更多质量，却慢于仅低秩路径，粗block又牺牲压缩自由度；下游准确率随预算收紧仍有反退。约4%额外训练step费仅来自所测8H100配置，推理吞吐则是固定shape的prefill前向、排除加载/编译且不含decode，peak memory另用eager且不含persistent KV，均非完整Serving或训练TCO。分解/controller、预算搜索、索引与专用kernel、训练及独立质量回归都付费；硬件结构、逼近或净质量—成本不合时，保留dense、仅低秩或已验证的较温和稀疏产物，不从参数少批准端到端提速。<!-- source-family:SF-2026-ARXIV-2610-31897 -->

最后，非平稳目标会暴露 optimizer memory 的差异：Adam 的自适应矩帮助快速跟踪，却也会把旧阶段统计带入新阶段；SGD 忘得更快，但在噪声和尺度不均衡时适应较慢。因此 optimizer 选择不是“谁普遍更好”，而是 drift rate、投影约束、阶段边界与状态重置策略的联合决定。[受限证据：arXiv:2605.04269v1]

<!-- source-family:SF-2026-ARXIV-2605-04269 -->

非平稳梯度也可以显式保留一个有限窗口，而非只维护 EMA：保存最近 W 个梯度组成 G，以未中心化的 GGᵀ/W 提议方向尺度，再用带正阻尼的逆算子重加权当前梯度。它不是已识别的 Hessian；低特征值方向只是相对少被压低，当前梯度若已位于窗口 span 中，变换不会凭空产生新方向。Woodbury 将求解移到 W 维系统，仍需 O(dW) 的完整梯度存储、Gram 构造与同步，不能把小系统维度当全部 optimizer memory。[ARROW 的有限 ViT 对照](https://arxiv.org/html/2603.07787v1)只支持已知 task identity 的任务流；诊断流与 disjoint evaluation 分开，AAT 和表示 rank 不替代独立旧任务保持，更新块和阻尼共同变化也不授唯一因果。Window、warm-up、阻尼、作用块与 reset 都进入 optimizer/checkpoint identity，调参、窗口维护和额外求解计费；方向陈旧、噪声放大或保持—质量回归时，保留已验证的 SGD/AdamW、较小更新或 replay，不由低秩名称授无费用或普遍恢复可塑性。<!-- source-family:SF-2026-ARXIV-2603-07787 -->

非平稳学习还要区分 optimizer 的旧矩与训练人口中的旧经验。旧 replay objective 已近驻点时，新policy数据在不断增长的历史均匀人口中只占很小权重；但下一状态target同时变化，又产生另一份更新信号，不能把全部梯度都写成随历史长度必然消失。Replay采样可按收集timestamp给新样本较高权重、旧样本线性衰减并保minimum floor，这改变实际目标与旧经验覆盖，不是仅替换optimizer。<!-- source-family:SF-2026-ARXIV-2604-01913 -->

[Sample Weight Decay的有限RL对照](https://arxiv.org/html/2604.01913v1)支持这个age-weighted分支，却不证明任意模型恢复rank/梯度或自动消除历史稀释：增长buffer中正floor的旧样本总质量仍会增长，有限FIFO、衰减horizon与target更新规则须分别声明。原文完整gradient公式与部分诊断指标的口径尚有争议，故不拿它们授普遍保证；五次有限task重复也不隔离全部适应因果。权重/采样状态、timestamp维护、replay覆盖和更新预算都付费。旧经验重要、age不等有效性、target快速漂移或质量回归时，保留uniform/mixed replay、较保守更新与已验optimizer，以真实旧任务保持和新任务适应而非rank proxy验收。

继续预训练固定一批新token时，回放比例还决定为保旧能力多付多少更新，而不只改变loader里的随机种子。若每批的alpha份额来自旧语料，为消费相同的新token数，总token工作约变成原来的1/(1−alpha)；25%与50%回放分别约为1.33和2倍，因此应在固定总FLOPs及固定新token两种口径下，比较扩大模型、增加回放和旧新任务质量。Disk-backed buffer可用offset索引、异步prefetch与有限host cache减轻RAM压力，但旧语料、I/O、缓存和恢复cursor仍是真实状态。

[MER的受限多语继续预训](https://arxiv.org/html/2508.01908v1)还定期把当前参数与较早snapshot插值，以间接鼓励跨batch兼容；这不是逐对检查梯度一致，也不保证非IID任务不冲突。固定三语顺序与一个更长序列、99M至5.7B的局部比较显示回放与scale的边际收益会变，不能授某比例普遍最优；旧任务保持和新语言学习须分报，遗忘指标的符号口径也不能自行反转补齐。全部buffer读写/预取、旧token更新、snapshot/插值和多语回归均计费；数据权限、任务顺序或净预算不合时，保可信小replay/普通CPT与原checkpoint，不由低回放局部划算批准无遗忘或生产吞吐。

### Conditional Parameters 需要不同的优化状态

条件参数带来两个不同的问题：生成目标改变后，原来的 compute-optimal 配方是否仍适用；同一训练目标下，稀疏命中的 expert 又需要保留哪些跨 step 统计。下面先讨论前者，再解释后者，最后把 router、dense backbone 与 expert 的状态预算接到下一节。它们都是有条件的配方选择，不构成普遍优于完整 AdamW 的结论；稳定性不合时仍保留高保真状态和原训练基线。

#### 生成因子分解改变最优训练配方

把 AR 的 learning rate、batch、model-data ratio 和 expert-pool 配方直接搬给 diffusion MoE，隐含假设两者的梯度噪声、token credit assignment 与 routed capacity 相同；生成因子分解变化后，这个假设不再成立。训练设计应在固定 activated compute 下联合 sweep optimizer、数据预算、batch 与 expert capacity，并报告 Pareto frontier，而不是用单一模型点宣称某范式更优。重新搜索增加训练成本，且结果依赖 tokenizer、数据和目标；缺少足够预算时，沿用已稳定的 AR 或 dense 配方仍是合理基线。
<!-- source-family: arxiv:2608.03457v1; daily: 2026-08-05; semantic-body-binding: objective-specific-compute-optimal-training-recipe -->

#### 条件专家梯度需要保留跨 Step 的时间信号

Dense 参数几乎每步接收更新，routed expert 却只在被选中时产生条件化梯度，参与 token 和 gate 权重还随路由改变。无状态矩阵归一化只看到当步矩阵，可能把偶发路由尖峰误当稳定方向；一条受限分支改为先积累 `H_t=βH_{t-1}+G_t`，再归一化 `H_t`。关键不是把同一条最终 update 多存几步，而是非线性归一化与时间平均通常不交换：先平滑梯度，再生成方向，与先归一化每份带噪梯度不同。

这里保留一阶 temporal smoothing 是该分支及其有限 MoE 对照所支持的选择，不是所有条件参数优化器的必要定理。它可以省去完整逐坐标 AdamW 统计，却仍需保存跨步信息；把 momentum 放进 gradient buffer 也不使这份状态消失。平滑窗口会引入冷专家滞后，router 与 expert 稳定性须分别观察；规模、路由分布或稳定性未覆盖时，应回退 AdamW/dense-style 参考，而非宣称普遍替代。
<!-- source-family: arxiv:2608.04407v1; daily: 2026-08-06; semantic-body-binding: routed-expert-gradient-temporal-state -->

### Optimizer State Allocation 也应服从参数角色

Uniform Adam 为每个参数维护同构的一阶、二阶状态，语义清楚、kernel 成熟，在参数统计相近且 memory 可接受时仍是基线。MoE 改变的是参数角色与 activation frequency：dense backbone 持续更新，experts 稀疏且按 routing 命中，router 参数少却直接控制流量。

因而一个实验性分支是按角色分配 optimizer state：backbone 保留 momentum 与 factored variance，experts 只保留 factored variance，router 保留更精确统计；共同的 write-back/rounding contract 仍需一致。它把 optimizer memory 从总参数数目的固定倍数改成结构感知预算，却新增 parameter-group policy、factorization bias、checkpoint migration 和对 gradient sparsity 的依赖。

它与 ZeRO/offload 是正交关系：本章决定保存哪些统计，Ch39 决定这些统计物理放在哪里。现有证据来自单个浅层 MoE、短训练与大多单 seed，不能写成 universal optimizer；结构均匀、factored covariance 假设不成立或恢复简单性优先时，完整 Adam 仍更合理。

参数角色之外，同一 tensor 内部也可选择保留哪些统计。[局部分组的受限分支](https://arxiv.org/html/2610.24598v1#S3)保留逐坐标一阶 momentum，只把相邻坐标的梯度先逐元素平方、再组内平均、再作 EMA，临时广播同一二阶尺度用于各坐标更新；先平均梯度再平方会发生符号抵消，不是同一估计器。组尾按实际元素求均值，分组方向、大小和 state 形状也进入恢复身份。组大小 s 时，二阶状态约为原来的 1/s，但一阶仍完整，总 moment 开销约为原来的 (1+1/s)/2，不能当作整个训练峰值的同等下降。有限短上下文、零 weight-decay 预训练中，较小组接近而非处处等于 Adam；压缩一阶 momentum 明显失败、过大二阶组也退步，说明两类统计不能凭相似性一并共享。额外 reduce/broadcast 与临时张量照计，实测训练时间近似相同；大模型静态预算估算不是完整训练或质量证明。坐标统计不相近、参数重排/恢复身份不清或质量回归时，缩小组或保留完整 Adam；这改变估计器分辨率，仍不同于 ZeRO 的物理分片，也不同于下文改写 momentum 阻尼方程。<!-- source-family:SF-2026-ARXIV-2610-24598 -->

单状态也可来自改变统计顺序，而不是把 Adam 的两份 moment 压成一份：先由当前完整 batch 的逐例梯度求均值及均值的标准误，把两者之比经非线性 link 变成方向证据，再对这份证据作 EMA，得到一份跨 step 状态。先平滑均值、平方再取比，与先变换再平滑并不交换，因此这不是删掉二阶矩而保持 Adam 更新。标准误也不是逐例梯度标准差；额外数值 floor、clip、重尾或小样本会改变信心含义，Gaussian/大 batch 分析不自动给所有训练阶段校准或收敛资格。

[ZEMA 的受限实现与评价](https://arxiv.org/html/2611.04987v1#S2)让均值仍用完整 batch，只为离散度选择逐例子样本或 rank-local 估计；后者的无偏条件需要 rank 间可交换分配，固定异质 shard 可能漏掉 rank 间差异而过度自信。逐例先沿 token 汇总再平方、累积/归约边界与数值精度均属于统计身份，不能由聚合梯度的平方补回。所测预训练只在部分 body linear 参数使用单状态，其余仍用 AdamW，故局部 moment 减半不是全部 optimizer 或训练峰存减半；LoRA 任务也有小幅质量反退，早期与末端的 optimizer 次序可不同。最终较快配置的 step 计时不替代旧配置完整训练轨迹的证据，逐例统计、额外通信/buffer、融合与重叠、调参及完整 horizon 回归均付费。分配假设、数值或质量—总成本不合时，保完整 AdamW/已验分组路径，不把单状态、较低末端 loss 或一个开销百分比授成无条件等质替换。<!-- source-family:SF-2026-ARXIV-2611-04987 -->

分组和低bit码本也可在训练开始时从同一批梯度制备，而不只由参数角色或固定block size给出：一条[受限状态压缩分支](https://arxiv.org/html/2606.13894v1#S4)按首步平方梯度的组内异质性提议连续共享块，随后固定二阶组；同一分组又为一阶momentum的absmax量化提供scale，码本仅对初始归一梯度直方图求离散平方误差最小，并保留两端点避免反复重缩放收缩。初始异质性小不保证未来统计仍同质，直方图最优也不保证未来momentum、adaptive update或训练loss最优；group、flatten次序、校准样本、码本、索引及scale须共同进入checkpoint。制备、CPU动态规划、量化/反量化和融合workspace都付费，省下moment state可能靠更大microbatch减少accum才转化为吞吐，不能写成同倍全训练显存或独立step加速。统计漂移、重排或恢复身份不可信、质量退步时，缩小共享块、保更高保真moment或回完整AdamW，不从“自动/最优码本”批准任意模型的无损热换。
<!-- source-family:SF-2026-ARXIV-2606-13894 -->

降低optimizer辅助state不只是在同一二阶统计上换存储布局，还可改变统计控制的方程。梯度平方的行/列因子通常缩放parameter更新；另一条受限路线用完整momentum的平方行/列统计形成rank-one friction，先阻尼momentum再推进参数，而非把它当作梯度preconditioner。它只压缩friction tensor，完整momentum仍驻留，非矩阵参数也需独立state；因子、数值guard与子更新次序一并属于checkpoint身份。

[低秩friction的受限结果](https://arxiv.org/html/2609.30342v1)在小型语言/视觉任务中支持接近full-friction的质量及更小辅助state，不代表全部训练显存减半或普遍胜Adam。strong-convex连续时间保证与离散随机训练分开，γ=0的经验选择不能继承positive damping的指数率；防零regularizer甚至改变理论渐近幂次。Factor近似、额外elementwise操作和更宽超参数搜索需计入费用，单seed大端点、视觉退步与无端到端计时均保留；先按实际momentum/因子结构和heldout质量做匹配验收，规模或动态假设失配时保留完整AdamW、原factoredvariance与成熟恢复路径。 <!-- source-family:SF-2026-ARXIV-2609-30342 -->

Embedding 的大词表还提供另一种状态压缩边界：全矩阵 Adam 二阶统计保存每个 token、每个维度的尺度；若改用 sign momentum，可以保留完整 `V×d` momentum，仅把额外的幅度控制压成按 column 共享的 `d` 维状态。具体分支先对词表行求每个维度的 mean absolute gradient，再比较瞬时和 EMA 统计与各自 RMS，将两种相对缩放及 1 取最小值，用它阻尼同一维度的 sign step。于是省下的是逐 token 二阶状态，不是所有 optimizer state；一个高幅度维度影响全列，也不等于获得逐 token 自适应。<!-- source-family:SF-2026-ARXIV-2604-07663 -->

这种共享统计以更小状态换取跨 token 混合偏差和稀有 token 被共同阻尼的风险，仍须保存 momentum、统计、parameter-group identity 与 schedule。将每个缩放限制在 `[0,1]` 只保证不放大该 sign step，不证明方向与真实梯度对齐或必然收敛；dense 参数所用更新范数也会改变组合结果。作者有限预训练中，纯 stateless 与纯 sign-adaptive 两条路线都明显退步，embedding/dense 混合才有效，而且一项中等规模结果仍由全参数 Lion 略胜。这支持按角色联合验收尺度与状态预算，不支持普遍替换 AdamW；梯度异质性不能由共享 column 统计刻画、质量回归或恢复复杂性优先时，保留完整逐坐标统计更稳妥。

低 bit moment 还有独立于参数角色的误差边界：state-space rounding 无偏，不保证递推后的 adaptive preconditioner 稳定。二阶状态落在 zero 邻格时，小梯度与分母的非线性可放大下一步更新误差，因此 rounding 可以改在当前 preconditioner space 进行，或以非零 floor 避免零状态。前者可能引入 state bias，后者也改变数值方程；应以真实 update 递推而非 moment 的低失真单独判断。<!-- source-family:SF-2026-ARXIV-2610-12444 -->

[受限 4-bit AdamW 分析](https://arxiv.org/html/2610.12444v1)的 scalar 理论有特定梯度与光滑性前提，不授任意 LLM 收敛；实验又同时涉及 format、rounding、block size 与 LM-head recipe，改善不能唯一归因一项设计。BF16/FP32 master、小至2.7B语言模型的 paired-seed loss-gap 改善不等 loss 下降同百分比，更不等全部训练显存或速度改善。Checkpoint 须保存格式、floor、rounding 和参数组；质量、递推稳定性或恢复失配时，成熟 FP32 moments 仍是基线，物理 offload 则交由 Ch39。

### Whitening 的收益取决于 Gradient Spectrum 所在 Regime

对所有方向做统一 spectral whitening，在 pretraining gradient 较高信噪、需要扩大探索时可能比逐元素更新更有效；跨模态 action module 的低秩梯度或 RLVR 的低 SNR 会改变约束：放大 tail directions 可能同时放大噪声，并破坏先前 head specialization。Optimizer 因而不能只拥有一个“更均匀”的变换，而要让 spectrum estimator、module identity 与 training phase 共同决定是否 whitening、保留高频方向或回退通用 update。

这种 regime-aware policy 用额外 eigenspectrum 估计、阈值和 module-specific state 换稳定性；估计陈旧或 rank/SNR 判错会抑制有用探索。纯 pretraining、gradient spectrum 稳定或缺少可靠 module telemetry 时，统一 baseline 仍更容易复现。`arXiv:2605.19282v1` 的 §3–§5 只支持其 spectral failure analysis、high-pass remedy 及 VLA/RLVR experiments，Appendix M 不证明该策略跨模型、规模与训练阶段普遍成立。

单次polar更新的非零奇异值相等，也不保证平均更新获得方向性的预条件收益：固定维度、无momentum的各向同性Gaussian噪声在低SNR下，一阶conditional mean可以只相当于给原梯度乘一个scalar；这不使更新covariance或随机训练轨迹相同。[受限结构化采样分析](https://arxiv.org/html/2610.31728v1#S3.SS2)进一步把task的出现频率与梯度可靠性分开：稀有task缺席时无当步方向可平衡，出现得多也可能仍受label noise支配。正交线性memory中的有限batch结果和噪声最优点附近的辅助closure不是一般Transformer定理，不能把局部平方根频率响应当作所有数据自动均衡。

增大momentum能平均更多历史，却也延长追踪变化梯度的时滞。在冻结状态下，B(1+β)/(1−β)只给EMA频率方差对应的effective batch，不重建真实batch的缺席概率，也不保证长期扩散减少；转移到polar方向还须控制局部非零谱。因而较长memory是否值得，应同时验稀有方向的覆盖、噪声与tracking，而不是只看buffer更平滑。有限0.12B单run的fast–slow示例不能识别每个组件或验证跨规模收益；额外momentum、子空间估计、训练和回归全部计费，条件或质量—费用失配时保留已验Muon/AdamW与原batch/momentum，不据局部平均理论签发自动最优schedule。
<!-- source-family:SF-2026-ARXIV-2610-31728 -->

若不想把所有奇异方向压成同一幅度，还可把归一化矩阵的更新目标从polar方向改为`U S^p Vᵀ`，`0<p<1`保留部分奇异值相对尺度，而不把所有非零方向拉成同一幅度。[受限fractional-power构造](https://arxiv.org/html/2606.13867v1#S2)指出，固定单变量多项式只反复作用于当前迭代，不能对连续初始谱都收敛到各自分数幂；数值接口须保留原输入矩阵，与当前迭代共同产生下一步。Matmul友好的双变量递推因此不是把原Newton–Schulz多跑几轮，原矩阵、归一化、指数、系数和截断次数应进入同一optimizer身份。局部吸引或无限精确迭代的存在性不认证有限bf16误差、缺秩guard或外层收敛；局部预训/适配的反向排序也不设普遍phase规则。保存输入、额外矩阵乘、系数搜索与完整训练回归都有费，optimizer.step计时不是同质量总训练速度；谱或数值支持不成立时，保留已验Muon/AdamW与原动量状态，不由fractional名称批准checkpoint热换或全程稳定。
<!-- source-family:SF-2026-ARXIV-2606-13867 -->

若约束是抑制坐标组的幅度失衡，而不要求得到polar方向，也可按矩阵shape选择行或列的范数组来缩放momentum，再把所得更新的整体RMS调到声明目标；embedding等参数可另走AdamW。[受限行列缩放分支](https://arxiv.org/html/2510.03691v1#S3)保留的不是统一奇异幅度，diagonal scaling保持rank，行列norm接近也不证明spectral条件数改善或表示更好。轴/转置、参数分组、raw momentum与归一后update、RMS及decay须分别绑定；把归一结果写回下一轮memory会改变算法，单轴与先行后列也不是同一map，原说明冲突处不能补成唯一已验配方。应分别验AdamW底座后适配、从头训练及hybrid分组，局部任务/平均分有取舍，不由理想归一GD或一个liminf邻域界批准实际随机训练全程收敛。完整momentum仍驻留，所有归一统计、参数组状态、训练/搜索和旧能力回归均付费；零行/数值、阶段质量或净预算不合时，保原AdamW/Muon或已验尺度控制，不由少一个二阶buffer授全部显存/速度收益。<!-- source-family:SF-2025-ARXIV-2510-03691 -->

同样的正交化算子，前后接入逐元素 variance modulation 也不是同一更新：先按动量偏差的 EMA variance 调制矩阵，再作 Newton–Schulz 正交化，会改变算子看到的方向；先正交化再逐元素缩放，则改变已输出的几何，二者不能当作可交换的全局 learning-rate 调节。[受限预训练对照](https://arxiv.org/html/2601.14603v1)支持把 modulation order 与 variance state 纳入 optimizer identity，但新增完整 variance buffer、噪声统计与超参数校准；小 batch 的一组配置仍退步，达到目标 loss 所需步数也不等于墙钟或总资源改善。因而应在相同数据、batch、目标质量及预算下验收这一分支；噪声估计失准、额外状态不值得或质量回归时，保留已验证的 Muon/AdamW，而不由局部收敛曲线升级为通用替代。<!-- source-family:SF-2026-ARXIV-2601-14603 -->

正交化的作用域也属于optimizer定义，不是实现可以任意改的reshape：将相关矩阵梯度按layer、QKV或head组织成tensor后，可先沿组轴作指定正交变换，再对各frontal slice求polar方向，逆变换回原参数坐标。[受限tensor化对照](https://arxiv.org/html/2610.24938v1#S3)把分组与混合分开：identity变换在一些分组下就是full或blockwise Muon，非平凡混合并不自动更好，最佳分组也随模型和token预算改变。精确polar的局部最速方向/理想驻点界不等有限迭代、decay及实际训练收敛。Checkpoint应保原矩阵轴、分组/变换、近似迭代与缩放身份，重排、变换、同步和搜索均计费；有限PPL差额不证明墙钟或全任务优势，组相关性或质量—成本不合时保留原Muon/AdamW与已核分组，不让新tensor名称覆盖旧矩阵方案。<!-- source-family:SF-2026-ARXIV-2610-24938 -->

组轴变换也可以随动量而刷新，而不是预先固定DCT或Haar：把同形矩阵动量展成按layer排列的行，取其Gram的正交特征基，再在混合后的各slice上作近似polar，最后映回原参数。[受限自适应basis分支](https://arxiv.org/html/2610.35130v1#S2)对角化的是刷新时的动量Gram，不是loss Hessian，也不证明各层统计独立或后续互不干扰；逐slice非线性更新使这次混合不只是无代价的坐标改名。兼容分组、basis/刷新时点、whole-stack缩放、有限NS和decay都属于同一optimizer身份，但原文缩放与部分训练配置表述冲突，不能发布成唯一可复现recipe或把表中差额唯一归因于basis。短程单seed点估计也不授自适应必优或更多层必好；陈旧basis、K增大后的混合/分解与跨设备重建仍有费，不能由相同主阶算术或局部loss推总训练更快。只有实际质量与总预算均支持时才替换固定basis；失配时保已验tensor分组、原Muon/AdamW和原恢复路径，不由Gram对角化批准独立学习、精确最速方向或通用收敛。<!-- source-family:SF-2026-ARXIV-2610-35130 -->

选择 matrix-normalized 方向还不能把 batch 仅当吞吐旋钮。在 loss 有下界、Hölder-smooth、无偏且有界有限 p 阶噪声矩（p∈(1,2]）的无动量（β=0）理想 polar-update 分析中，步长须既不总和耗尽，又使高阶步长项与 batch 控制的噪声项可求和：除 ∑ηₜ=∞、∑ηₜ^(1+ν)<∞ 外，还要求 ∑ηₜ/bₜ^((p−1)/p)<∞。固定 batch 且噪声非零时，后者与不耗尽步长条件不能同时满足；扩大 batch 因而是这项理论的成立条件和付费预算，不是免费的 runtime 优化。该受限结论只给 liminf 梯度范数为零，不推出参数收敛、实际噪声必为 heavy-tail 或 LLM 墙钟更快；近似正交化、动量与缺秩实现仍须另验。条件或总成本不成立时，保留已验证的 AdamW/SGD/Muon recipe，而不以理论 headline 替换它们。<!-- source-family:SF-2026-ARXIV-2603-15059 -->

预条件化还可以保留矩阵两侧的相关结构，而不只逐元素调制：从历史梯度积累 row/column Gram 统计，周期更新带阻尼的谱基，在变换后的坐标中对动量作双边缩放与近似 polar 更新，再映回原参数空间。若两侧因子固定且正定，可以明确声明加权 operator-norm 的局部线性约束；它不同于二次型的 Frobenius 球，也不表示历史统计等于真实 Hessian。近似正交化、动量、较温和的谱指数和映回后的范数 graft 又改变实际一步，不能将理想线性子问题的最优性转成完整训练下降或稳定保证。

两侧几何增加状态和刷新责任：小谱值的负幂会放大噪声，trace 归一与 damping 控制的是数值尺度，陈旧 basis 和过强校正仍可能失配。逻辑矩阵轴、EMA、阻尼/指数、basis 更新期与 graft 半径应随 optimizer/checkpoint 保存，单侧近似减少的是一份预条件统计与分解，而非整个训练成本减半。[必要方法与直接反侧](https://arxiv.org/html/2603.09697v1)只支持有限小型 GPT-2 预训练中的这条分支；更强谱校正与不控制原空间幅度均有退步，作者 step-to-loss 与局部 timing 也不授通用 Pareto 或免费二阶更新。统计、eigensystem、坐标变换、正交化、搜索和恢复均计费；谱噪声、陈旧几何或质量—成本失配时，保留已验证的 Muon/AdamW、单侧近似或下文更简单的幅度控制，不把新几何静默覆盖成熟基线。<!-- source-family:SF-2026-ARXIV-2603-09697 -->

“每隔多少步刷新”还不完全指定预条件器的使用历史。即使refresh次数和终点cache age相同，中间时刻不同也会改变累计staleness、当时参数/动量与后续缓存内容；因此应保存完整step集合，并在同一LR、数据、horizon与seed下比较placement，再跨LR检查排序。[Mousse的受控短训练](https://arxiv.org/html/2610.18695v1#S4)在FineWeb观察到低LR偏晚、高LR偏早，但它刻意处于undertraining区间，其他corpus、高密度refresh和更长horizon并未一致保留反转；uniform同预算仍常更好。谱宽度staleness proxy漏掉这次反转，不证明所有curvature sensor无效，更不证明非均匀schedule最优。eigendecomposition、完整schedule搜索、重复seed与恢复均付费，局部反转不能外推compute-optimal长期pretrain；没有匹配证据时保留已验证uniform cadence与原recipe，不用frequency或单proxy替代真实held-out比较。<!-- source-family:SF-2026-ARXIV-2610-18695 -->

正交化之后的幅度控制也可以不保存完整逐元素 variance。一条受限分支对 momentum 的全矩阵 Frobenius 范数维护标量一、二阶统计，再缩放正交化方向；scalar 缩放保留该方向的相对几何。另一分支按 column 范数维护向量统计，把截断后的对角尺度右乘在正交化结果上，因而不再保持严格的统一正交几何；这与前一分支的逐元素 modulation order、完整方差 buffer 均不同。[受限 GPT-2 预训练结果](https://arxiv.org/html/2602.17080v1)还同时缩放 weight decay，并为不同方法搜索不同 learning-rate 范围，不能将所有差额唯一归因于尺度统计。Exact-orthogonal 理论所需的 smoothness/无偏噪声条件与有限 Newton–Schulz 实验应分开，有限 val-loss 改善也不是种子不确定性或墙钟收益的证明。Optimizer/checkpoint 须共同标识统计维度、EMA、clamp、矩阵方向、decay 与非矩阵参数的 AdamW；额外统计、正交化、搜索和恢复费用仍存在。Column 异质性或数值 guard 不可靠、几何目标失配或质量—成本不改善时，保留已验证的 Muon/AdamW 或先前 full-variance 分支，而不是把更少状态写成免费且普适的自适应。<!-- source-family:SF-2026-ARXIV-2602-17080 -->

多轮 Newton–Schulz 并非取得矩阵去相关的唯一路径。当正交化开销占训练 step 的明显比例时，一条受限分支先沿较小矩阵维度逐行归一化 momentum，形成 Gram，取其含对角的下三角部分，用前向三角求解变换方向，再逐行归一化；它省去多轮 Gram 应用，但不是实际 Cholesky 分解，也不继承 symmetric polar 的最近方向或旋转不变性。Row 次序、转置约定、pass 数和数值 guard 因而属于 optimizer/checkpoint 身份，非矩阵参数仍可保留 AdamW。<!-- source-family:SF-2026-ARXIV-2603-17970 -->

[必要方法与直接反侧](https://arxiv.org/html/2603.17970v1)只支持披露的单 GPU、小型 GPT-2 训练中的质量—成本分支：局部 Gram 收敛要求接近单位阵，不保证外层训练或任意缺秩输入；行归一的 epsilon 也不等于三角求解的可逆性保护。这里采用一 pass 接口，原内嵌实现虽给出多 pass 递推，也不因此获得全部输入的数值稳定保证。Triangular solve 的硬件吞吐、额外求解和调参仍计费，训练计时排除了评价时间；较低 perplexity 区间与小矩阵视觉对照均有退步，缓存算子也未改善到目标质量的净时间。应按相同数据、实际数值 map、目标质量与完整预算验收，而不是用算术比替代墙钟；求解 guard、次序或质量—费用失配时，保留已验证的 Muon/AdamW 与成熟恢复路径。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-08933:start -->
Full-matrix Muon 把一个参数矩阵作为统一几何块，在梯度结构相近时最简单；attention heads 的梯度若近似满秩且相互独立，按稳定 head group 分块 whitening 可以提高单位 norm cost 的下降收益。相反，当不同 heads 的更新落在对齐的低秩子空间，过度切分会重复支付范数和正交化成本。分组因此不是无条件加速：optimizer artifact 必须绑定逻辑参数块、grouping revision 和恢复语义，训练 Gate 同时验收 loss trajectory 与稳定性。

分块路径用更多正交化、重排和静态分组漂移换潜在收敛收益；融合张量的物理 layout 也不能反过来偷换数学分组。当前证据只覆盖作者的小模型、数据和 grouping 实验，不证明大规模预训练或其他硬件上的普遍优势。梯度子空间高度对齐、分组诊断不可靠或正交化成为瓶颈时，应回退 full-matrix Muon 或 AdamW。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-08933:end -->

分组还可以不是沿语义 head，而是把同一 momentum 矩阵切成固定大小的数值 tiles，各自执行有限 Newton–Schulz 后重装。若矩阵为 H×W、r=min(H,W)，每块边长 T，则 K 轮映射的主要工作从 O(HWrK) 降到 O(HWTK)；但跨 tile 的谱交互也被删除，有限 T 得到的是另一种局部更新，不是全矩阵正交化的无损加速实现。对应幅度应随实际 map 重标：方形局部块用 c√T，不能继续沿用全矩阵的 c√max(H,W)。可先用全矩阵再切换局部块，同时保原 momentum 身份；tile schedule、padding、kernel/graph 重建与尺度共同决定恢复后的轨迹。

[HiMuon 的受限对照](https://arxiv.org/html/2606.27216v1)中，较小 tile 省算却损伤一阶记忆诊断里的弱关联恢复，最快 kernel shape 也未必保持最好训练质量。兼容 tiles 跨层 batching 与内存受限 chunking 可摊薄 launch，但 buffer/graph 驻留和搬运仍付费；4×A40、BF16 的单 seed 短 DDP 只支持局部墙钟改善，FSDP 的不同基线不授直接 timed 优胜，低精度 toy 的接近也不证明长训等价。完整 NS、重排/workspace、切换、通信与独立质量回归都计费；弱方向、长训质量或净费用失配时，增大 tile 或保留全矩阵 Muon/成熟 AdamW，不因更少 FLOPs 静默抹去原全局耦合。<!-- source-family:SF-2026-ARXIV-2606-27216 -->

原参数本来是高阶 tensor 时，把哪些轴并成矩阵还会决定更新几何，而不只是改变物理 layout。一个[受限 tensor 分支](https://arxiv.org/html/2606.25975v1#S4)先给出有限 unfolding 家族，以各展开矩阵 nuclear norm 的最大值定义 dual norm，再取其对偶作为可计算的 tensor-spectral relaxation；对应精确局部 LMO 可选择当前 momentum 中 nuclear norm 最大的展开，做矩阵 polar 后 fold 回原轴。它不等原 tensor spectral oracle，也不是直接把若干 spectral norm 的最小值当作 norm。实际便宜版本只按 shape 平衡程度预先选一次 unfolding，再用有限 Newton–Schulz 近似；随机条目的上界动机不能证明真实训练 momentum 的最佳展开，更不继承精确 LMO 或全训练收敛保证。CV 对照中，避免坏展开有局部支持，但固定启发式未稳定胜过原 Muon，精确在线搜索的差额也未统计分清；其余参数的 optimizer、schedule 与衰减变化不能归入 tensor 几何的独占收益。应保存原轴、展开集合/选择规则、近似与尺度和恢复身份，计入 unfold/fold、搜索/正交化及全部训练回归；结构、质量或完整成本不合时，保留原 matrix Muon、已调 AdamW/SGD 与固定逻辑分组，不由有限视觉训练批准语言模型收益或普遍最优 tensor 更新。
<!-- source-family:SF-2026-ARXIV-2606-25975 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11181:start -->
Matrix-aware update 的价值不能由“精确求解全局几何”这一句话解释。反例显示，随机或反转 singular spectrum 仍可能保留相近收益，因此更可检验的分解应分别观测：更新是否抑制极端 spectrum、与梯度方向的 alignment、给定 norm 下的 descent potential，以及 step size 是否与该几何匹配。Optimizer 名称只标识一套 proposal；training Gate 必须在 matched budget 下比较 update norm、loss trajectory 与 noise regime，不能从 LMO 形式直接推出性能原因。

这项纠错收窄的是因果解释，不是否定所有 matrix-aware optimizer。现有理论和诊断主要依赖 random-feature model，实验只覆盖单一 GPT-2 architecture，不能外推为 Kaon 或其他部署的推荐。若分解指标无法复现、模型结构改变或额外谱诊断成本过高，应回退 matched-budget AdamW/Muon 基线，并把未解释收益保留为经验事实而非全局几何定理。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-11181:end -->

<!-- source-family:SF-2026-ARXIV-2605-19282 -->

### Matrix-aware Step 可以与 Sign Step 按成本交替

Muon-style matrix update 保留二维参数块的几何结构，却要支付正交化/矩阵运算成本；sign-based update 便宜、稳定，但丢失部分方向结构。若 workload 同时受迭代成本和几何质量约束，optimizer controller 可以在两类 step 间按固定、可重放 schedule 交替：parameter-block owner 保持同一权重语义，optimizer artifact 记录 step type、state transition 与 checkpoint compatibility。

这里的参数块首先是数学上的 operator 边界，而不一定是 kernel 为吞吐拼成的 fused tensor：把多个 head、Q/K/V 或 gate/up 矩阵合在一起正交化，会改变奇异方向与依形状确定的更新尺度，不能视为单纯等价的布局优化。按声明的逻辑块拆分更新再合回物理布局，需支付重排、分布式重建与块元数据成本；不适合矩阵更新的标量、向量或特定模块仍可使用通用优化器，而不是把所有二维张量交给同一路径。

一维参数若要进入矩阵更新，嵌入方式本身也决定算法，而不只是为复用kernel增加一个维度。[一条受限统一分支](https://arxiv.org/html/2511.06086v1)将一维对象嵌成对角矩阵，再经momentum与有限Newton–Schulz后取回；在理想非零polar下，对角嵌入只留下各坐标sign，row向量嵌入却给整体L2归一方向，不能把两者当同一map。这个条件对比不认证原有限迭代：印式全正系数甚至不以标量1为fixed point，参数、梯度与状态怎样同映射及零秩、decay、精度guard亦未闭，不能据此补可运行recipe或判未读代码必错。嵌入/取回、原轴、动量与缩放和恢复身份应共同保存；密集对角物化可能昂贵，利用结构的真实实现仍须核验。三小模型的局部SFT有分项退步、LR与搜索人口不完全匹配，且同token墙钟更高，不证明全参数统一必优。所有映射/正交化、状态与通信、搜索训练及原能力回归都付费；几何、数值或质量—费用不合时，保二维Muon配非矩阵AdamW或原已验更新，不由统一名称批准无损转换、普遍收敛或净加速。<!-- source-family:SF-2025-ARXIV-2511-06086 -->

交替减少平均高成本 step，却引入 schedule、两套 state interaction 与恢复复杂度；比例选择错误可能同时失去 Muon 收益与 sign simplicity。小模型、矩阵开销不显著或结构假设不成立时，单一 AdamW/sign path 仍更合适。`arXiv:2605.19811v1` 的 §3–§5 只支持其 optimizer geometry、alternating spectral/sign descent 与所测 language-model runs，§6 不证明更低平均 iteration cost 等价于跨 workload 更优收敛。

<!-- source-family:SF-2026-ARXIV-2605-19811 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-19619:start -->
另一条分支不是按固定 schedule 交替，而是把 gradient spectrum 当作 proposal sensor：minimum singular-value gap
足够时采用 orthogonalized direction；gap 接近或穿越阈值、其 stability bound 恶化时，切换到 momentum-SGD
direction。这样做以部分 matrix-aware progress 换取条件性的 stability/generalization 保证；optimizer owner 必须
保存 threshold、每步 branch decision、momentum 与 checkpoint identity，不能把混合轨迹伪装成同一 Muon recipe。

条件正交化新增 SVD/Newton-Schulz 成本、threshold calibration、分支抖动和双轨迹恢复复杂度。gap estimate 噪声大、
理论假设无法验证、阈值频繁抖动或 matrix path 没有 wall-clock 收益时，应回退明确版本化的 pure Muon、SGDM 或
AdamW，并保留 matched-budget 比较。exact-v1 的结论只在论文假设下成立，实验也仅覆盖 Qwen3-0.6B/WikiText-103
与 YOLO26m；其 Introduction 有一处与 abstract、Table 1 和定理方向相反的文字错误，不能据此扩大结论。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-19619:end -->

若相邻 step 的矩阵几何变化较慢，还可复用生成方向的变换，而不是换成 sign step 或重放上一条最终 update：缓存 fresh solver 累积的左 transform，下一步仍把它作用于当前归一化 momentum，再用残差 probe 决定命中或重算。[受限跨步缓存分支](https://arxiv.org/html/2606.16371v1#S3)因此保留新的梯度信息，却新增 transform、年龄、分组、solver/restart 与阈值的恢复身份。正交残差只是可操作的 proxy，不自动满足 Gram staleness、光滑性和 fresh-solver 误差等理论前提；更激进地命中也可能伤质量。净成本须把每步 probe、miss 后的 refresh 及同步串行化一起计入，以实际 hit rate 检验 break-even，省矩阵 FLOPs 不等于省 wall-clock。所测语言模型与视觉任务不授任意规模或 backend 的净收益；几何漂移、proxy 失准、质量或同步费用不合时，保留每步 fresh 的原矩阵更新、已验交替方案或 AdamW，不让缓存残差替训练轨迹签字。

<!-- source-family:SF-2026-ARXIV-2606-16371 -->

#### Sign Step 的优势取决于范数几何与噪声结构

保留梯度幅度的 SGD/AdamW 是通用基线：当梯度的相对尺度包含有效曲率或置信信息、噪声相关且稠密时，直接丢掉幅度
没有理由更好。SignSGD 则把每个坐标压成方向，只在另一套问题几何下得到不同优势：以 `ell_1` stationarity 衡量进展、
loss 满足 `ell_infinity` smoothness，且噪声近似逐坐标可分并稀疏时，幅度可能主要携带噪声，而 sign 仍能稳定提供方向。
矩阵版本可把相同问题扩到 Muon 一类结构化方向，但这不是“sign optimizer 普遍优于 SGD”的排名。

这条分支把 optimizer selection 从名称选择改成可验证的 contract：训练 artifact 需要记录目标 stationarity norm、
smoothness/noise 假设、参数块身份、实际 update spectrum 与失效诊断。收益是能在特定高维稀疏噪声 regime 中避免让
不可靠幅度支配更新；代价是丢失 magnitude information，并对相关噪声、稠密噪声和错误范数假设非常敏感。假设未被
观测支持、模型结构不匹配或稳定恢复优先时，应继续使用 magnitude-aware optimizer。现有理论结论受其假设约束，
实验也仅覆盖 GPT-2-small 124M、10K steps 的设置，不能外推到生产规模预训练。

<!-- source-family:SF-2026-ARXIV-2605-06615 -->

确定性 sign 便宜，却把不同幅度映成同一方向。一种受限随机分支在逐坐标正包络 `G_i` 覆盖更新幅度 `|v_i|` 时，先加 `G_i·U[-1,1]` 再取 sign，使更新的期望等于 `v_i/G_i`，而不是原梯度无偏。实践中 `v` 可以是 momentum，包络可以由历史 absolute max 构成；这会同时改变预条件几何、状态与方差，zero handling、尺度状态和随机状态也必须进入恢复契约。加噪本身不是收敛保证，理论无 momentum 的投影过程不能与实践 EMA 算法直接等同。<!-- source-family:SF-2026-ARXIV-2604-15416 -->

代价是采样与包络状态、有限步方差及尺度估计依赖。它在粗粒度 FP8 state 实验中可以避开平方梯度先 underflow 的路径，但对照仍保留 BF16 master/nonlinear，AdamW 失败绑定 E5M2 梯度、E4M3 state 和特定 GPT-2 运行，不意味着所有 FP8 AdamW 必然失败。条件不满足、历史包络过于保守或质量/总成本验收无收益时，高精度 state 与 AdamW/SGD 仍是合理回退。[StoSignSGD](https://arxiv.org/html/2604.15416v1)的范数、矩及有界条件和局部实验不构成大模型通用加速或普遍排名。

### 预条件更新还要满足参数可行域

更新方向与范数几何确定后，若参数还须留在半径受限的集合中，先做 adaptive step、再按当前加权度量投影会增加求解成本。另一分支把可行性放入 FTRL 正则化：累积梯度 `m_k` 与由 `δ²I` 初始化的正定统计 `S_k`（`δ>0`），在指定结构空间 `H` 及其诱导范数 `ρ` 下，用 `x_{k+1} = -R [proj_H(out(m_k)) + S_k]^(-1/2) m_k` 直接产生位于 `ρ` 半径 R 球内的迭代点。这里 `out` 是向量外积对应的算子；矩阵参数先按所选算子空间解释，不是对参数矩阵随意做逐元素平方。“免投影”省掉的是昂贵的加权参数可行域投影，结构投影和逆平方根计算仍在。

这种分支以累计状态、矩阵计算和特定范数/正则条件换取可行性及理论 regret 边界；不能仅因初始正则量 δ 在证明中可取很小，就认为有限精度求解仍稳定。加速凸优化还可累计相邻位置的随机梯度差而非单点梯度平方，但每步需要额外梯度查询，依赖凸性、光滑性及噪声条件；非凸分析得到的是 `(γ,ε)` 分布意义的近似驻点：存在均值为输出点的分布，其平均 `ρ` 距离不超过 γ、平均梯度的 `ρ*` 范数不超过 ε。这不保证输出点自身梯度小，更不是全局最优或大模型 loss 的必然下降。`arXiv:2604.02505v1` §2–4 未提供大模型训练吞吐或质量实验。可行域并非真实训练要求、假设不成立或矩阵代价过高时，AdamW/SGD、裁剪或较简单的投影基线仍更合适。<!-- source-family:SF-2026-ARXIV-2604-02505 -->

### Optimizer Update 要尊重参数块的对称性

统一逐元素 optimizer 简单、通用，在参数重参数化不改变功能时却可能给等价模型状态不同更新。embedding、LM head、SwiGLU block 与 MoE router 拥有不同 symmetry group；symmetry-compatible update 要求梯度变换与参数块对称性 equivariant，使 optimizer action 不依赖任意坐标表示。

收益是把架构不变量纳入更新规则；代价是块类型识别、额外矩阵/统计计算和错误 symmetry assumption。没有可靠结构元数据或收益不足时，AdamW 等通用基线仍更稳妥。exact-v1 只在其披露参数块、模型、训练 recipe 与实验中支持结论，不证明一个更新规则跨规模、数据和所有架构普遍更优。

<!-- source-family:SF-2026-ARXIV-2605-18106 -->

### Optimizer 也在选择参数空间中的方向尺度

把所有参数共享一个标量 learning rate，隐含假设是不同更新方向对 loss 的敏感度相近。深层 Transformer
并不满足这个假设：少数主导奇异方向可能对过大步长非常敏感，大量 bulk directions 却仍可承受更积极的
更新。逐参数自适应方法、矩阵正交化更新和统一标量步长因此不是简单的“谁更先进”，而是在估计不同粒度的
可行 update geometry。

loss 与 gradient norm 只能说明“训练正在怎样变化”，不一定能区分表示退化、batch 几何变化与可学习信号不足。把分层 activation covariance 和 per-sample gradient matrix 的奇异谱作为诊断，可观察同一 loss 下 batch size 或深度如何重排有效方向，并在较早阶段提出 token-efficiency 风险；但 spectrum 只是 sensor，不拥有学习率或停止权。它需要额外的 per-sample 统计、SVD 成本与尺度校准，谱形也可能随数据、optimizer、normalization 和 checkpoint 漂移；估计噪声大或训练规模超出校准范围时，应回退 loss、update ratio、held-out quality 与小规模 matched run 的联合基线。exact-v1 只覆盖作者 12/36/48 层受控 NanoGPT 家族及其 early-prediction 实验，不证明谱能跨架构预测最终质量。

<!-- source-family:SF-2026-ARXIV-2605-05683 -->

谱诊断还必须区分随输入与训练阶段变化的 activation transient 和跨 checkpoint 保留的 weight persistent structure。相似的谱形不意味着主导方向相同，更不能把某次 activation 中的方向直接迁移为以后权重剪枝或更新的固定坐标；传感器读数、方向估计与实际干预应分别留存，并用 matched run 检查方向是否仍有效。<!-- source-family:SF-2026-ARXIV-2604-22778 -->

这条分支增加 activation/weight 配对采样、谱分解和方向漂移验证成本。作者设置中的 random-pruning 反例及谱形 warmup 比标准初始化差 42.7% 的结果说明“谱显著”本身不足以授权干预；42.7% 是该设置的表现差额，不是失败率或跨架构常数。方向不稳、统计不足或早期 warmup 尚未形成可靠表示时，继续普通训练并依赖 loss、质量和更新尺度基线更稳妥。

一个实验性分支先用小规模 probe 估计各层更新谱，再把主导方向与 bulk directions 分开分配 step scale：

```text
layer-local gradient/update matrix
→ event-time spectral probe
→ head / bulk sensitivity estimate
→ bounded directional step allocation
→ loss-spike, update-ratio and downstream checks
```

它解决的是统一步长在不同谱方向上的过保守或过激，不是证明每层都应有独立、持续变化的 learning rate。
收益需要用相同 token budget、batch、precision、warmup、clipping 与 optimizer state 做 matched comparison；新增代价是
probe 成本、谱估计噪声、层间尺度漂移与更多控制状态。模型规模、数据分布或训练阶段改变后，旧谱先验必须重估；
当训练稳定、可观测性不足或控制复杂度超过收益时，统一 schedule 仍是更可靠的 baseline。

### Optimizer 的不变量必须匹配参数块角色

Adam 或 Muon 的 additive update 同时改变矩阵方向与 singular spectrum；若某些参数块的谱应保持，左右 orthogonal transformation 可以只优化几何方向而固定谱。optimizer 只拥有坐标变换 proposal，training objective 和 held-out evidence 决定这个 invariant 是否仍合理。固定谱可提高受限训练稳定性，却增加矩阵变换成本，并可能禁止任务真正需要的 spectrum adaptation；数值近似也会破坏严格正交。出现瓶颈时应回退 AdamW、Muon 或混合 optimizer，按参数角色、梯度谱和 loss trajectory 决策。exact-v1 不证明固定谱普遍最优、超大模型效率或更好泛化。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12492 -->

谱约束也可以只在早期塑形，而不作为整个训练的不变量：对矩阵参数暂时加入软正交项，再到 release point 清零这项，恢复原 optimizer，让后期谱自由适配任务；embedding、head 与一维参数仍可采用不同更新规则。[ORCA 的受限阶段对照](https://arxiv.org/html/2610.06116v1#S3)支持这种 early-shaping/later-release 分工，不能由 effective rank 单指标推导整网收敛；持续或晚加约束有终点反退，早期塑形也可暂时提高 loss。Dense 的统一解除比例不能搬到 router-sensitive MoE，后者在原实验按层分阶段解除。Regularizer、解除日程、optimizer state 与额外矩阵运算都须随训练配方保存；token预算、末期LR decay或尺度变化后重验质量和总墙钟，约束限制适配或无净收益时保留原 Muon/AdamW，不把较少token或局部四seed证据外推成通用加速。<!-- source-family:SF-2026-ARXIV-2610-06116 -->

固定全部 singular spectrum 比只约束最大增益更强。若目标是让 weight 和每步 update 的谱尺度都满足宽度参数化要求，初始化时的缩放并不能自动保证整个训练时间轴。一个更窄的约束分支保留权重唯一最大奇异值 `S` 及方向 `u₁,v₁`，把更新限制到两侧正交补：`u₁ᵀΔ=0, Δv₁=0, ||Δ||₂≤1`。对 `W_new=W−ηSΔ`，只有在非负步长满足 `ηS≤S−σ₂(W)` 时，原最大方向保持且其余方向不能超过 S；这允许其他奇异值变化，不是前述固定全谱变换，也不单凭谱尺度证明 feature learning 或超参数转移。<!-- source-family:SF-2026-ARXIV-2601-01306 -->

该分支增加主奇异方向估计、投影和矩阵更新成本；方向估计及有限数值运算也须核验是否真满足约束。超宽或近简并矩阵的谱隙可能很小，使允许步长过于保守；再把更新后权重直接 rescale 回半径 S 虽可控制 weight norm，却同时改变实际净更新，不能继承“weight 与 update 双约束始终满足”的保证。应分别记录 width、谱隙、步长、估计精度和是否进入 rescale 分支，以实际 loss、更新尺度与 held-out transfer 验收。条件失配或约束阻碍所需表示变化时，保留较简单的 Muon/AdamW、显式归一化与邻近规模调参，而非从参数化公式签发免调参保证。

另一条约束分支只要求瞬时更新沿谱范数球面切向：最大奇异值唯一、该处可微时，用主方向形成法向 `Θ=u₁v₁ᵀ`，再对 `msign(M+λΘ)` 求标量根，使其与 Θ 的 Frobenius 内积为零。这是[一阶切向约束](https://arxiv.org/html/2601.08393v1)，不是上面双侧正交补加谱隙条件的有限步 exact invariant；有限 additive step 后仍需径向校正。作者实现把校正安排在下一步更新之前，不能由这种安排授予每一中间时刻或更新后权重都严格在球面上。<!-- source-family:SF-2026-ARXIV-2601-08393 -->

主方向估计、matrix-sign 近似和求根容差又把解析切向变成数值近似；近简并谱、根求解或校正误差需要随矩阵形状与 precision 检查。该分支用额外计算换取方向选择：在作者 B200 的有限 dense 模型配置中，优化实现仍比 Muon 单步更慢，较少训练步数不直接等于较少墙钟时间；只径向校正的 MuonSphere 是更便宜的对照，局部部分质量指标也不逊于完整求根。应把更新、校正、总成本与 held-out 质量分账；约束无净收益或数值不可靠时，保留 MuonSphere、Muon/AdamW 和匹配预算调参，而不宣称谱约束普遍稳定或免 weight decay。

固定谱半径还可以换成更便宜的矩阵 Frobenius 半径约束，但“权重范数固定”不能直接推出 learning rate 可跨所有规模复用。小步更新重新投影时，径向 weight decay 只在一阶被切向投影消除，有限步高阶项仍存在；宽度上的 RMS 保持还依赖近各向同性与受控矩阵形状。深度尤其要区分只归一化 weight 和同时归一化 update：若后者消除了每层原更新中的 residual 尺度，L 层的一阶扰动上界变成 Lαη，而不是 Lα²η；α随 L^-1/2 缩小时，学习率仍须配套缩放，不能把范数稳定误认作函数更新稳定。

这条分支把 decay 搜索换成投影、update 归一与尺度配置，仍需 pilot 和 held-out 回归。`arXiv:2603.28743v1` §3/§4.2 的受限曲线支持重新标定 depth transfer，token-budget 的 LR 幂律只是指定配方中的经验拟合；它不认证通用指数、免调参或更少实机时间。小步、Jacobian、谱分布或数据/schedule 条件失配时，继续采用匹配预算的邻近规模 sweep、原 Muon/AdamW 或已有 μP 配方，而不是由固定 Frobenius 半径签发全训练稳定保证。<!-- source-family:SF-2026-ARXIV-2603-28743 -->

比较衰减规则时，同一名义learning rate与weight decay也未必是公平基线：当衰减系数又随LR schedule缩放，整程实际收缩已改变，应在目标规模分别搜索两法的LR与LR×WD，再比较各自可达质量，而不只共用一份law setting。[Muon-SW的受限复核](https://arxiv.org/html/2611.02529v1#S3)在最小规模二维调参后消去了大部分表观优势，却仍保留小的配对残差；这既不批准未调基线的加速倍率，也不证明新规则无效。较大规模仅固定LR的一维拟合、单seed与扫描外最优点，尚不能签发残差必随规模增长；累计衰减匹配在另一schedule上也未解释最优点。把小规模最优乘积外推的误差可与待比较收益同量级，因此迁移law要回到目标规模实测，不以较低拟合loss免除重新校准。全部搜索、确认重训与数据/数值回归计费，compute-equivalent saving不替实测总墙钟；预算或支持不足时保已调constant-decay/原Muon与有限范围结论，不让共享超参冒充机制因果。<!-- source-family:SF-2026-ARXIV-2611-02529 -->

### Architecture 变化后，Maximal-update Scaling 也必须重推

<!-- semantic-body-binding:SF-2026-ARXIV-2605-15290:start -->
把 MHA 改成 GQA 后继续沿用满秩矩阵假设与旧学习率，最容易维持工程连续性，却可能把 head repetition、非满秩投影和深度变化产生的尺度偏移误判为架构收益。一个更严格的参数化先用适配非满秩权重的 modified spectral norm 描述有效 operator scale，再据此导出 GQA repetition、depth 与 weight-decay 的 maximal-update scaling。参数化 owner 只给出可迁移的初始化/学习率 proposal，真实训练曲线仍拥有验收权。

这提高小规模到目标规模 transfer 的可解释性，却依赖模型形状、coordinate checks 与推导假设；公式错误会表现为 activation/update scale 漂移，而不是立即报错。exact-v1 只支持 §3 推导、§4 与 Appendix B 的所测形状，且 Appendix B.2 已给出某类 coordinate check 的失败边界。架构超出校准域、rank 假设不成立或训练信号冲突时，应回退邻近规模 sweep，而不是把 μP 公式当作免调参保证。<!-- source-family:SF-2026-ARXIV-2605-15290 -->
<!-- semantic-body-binding:SF-2026-ARXIV-2605-15290:end -->

即使注意力拓扑不变，词表扩张也会改变学习率迁移的起点。固定词表、只增加宽度 `d` 时，常用 μP 配方的 embedding 与 hidden 学习率之比随 `d` 线性增长；词表也随宽度变大时，输入 embedding 的行只从包含对应 token 的样本收到梯度，词频会改变这些更新与后续投影的对齐。[有限的宽度—词表分析](https://arxiv.org/html/2506.15025v1#S3)在大 batch、初始化附近的单步 SignSGD、头部词频满足所设幂律的条件下，给出另一种尺度。采用作者所测的初始化，且 hidden LR 按 `1/d` 缩放时，小模型实验支持把 `1/√d` 作为 embedding LR 的校准起点，即先在 `√d` 附近搜索两者的 LR 比例。它不是跨词表免调参的定律：稀有 token 不在同一个结论内，词频、初始化或 tokenizer 变化后要用匹配预算重扫；作者的 1B 长程对照只比较这一配方与统一 LR，不证明跨宽度迁移。<!-- source-family:SF-2025-ARXIV-2506-15025 -->

### Without-replacement 数据顺序有两种不同的误差对象

随机epoch重排在不引入额外控制时仍是清楚的baseline，但同一批样本不保证同一更新轨迹。等大小block的平均gradient满足individual variance=within-block variance+block variance；block prefix的方差常数下降，不能直接当成等样本预算下任意分块都更优。另一条条件分支从同一起点分别运行一个排列及其反序，平均两个epoch终点：在二阶可微、gradient有界、gradient/Hessian Lipschitz及固定n小步长下，order-dependent二阶项被消去，剩余顺序敏感度为O(gamma³n³)。这一平均需要两条更新路径，不等于下一epoch仅改为倒序。

[Shuffle精确v1](https://arxiv.org/html/2604.00260v1)的APR实验实际每epoch只产生一个排列，按loss ratio分块、周期翻转或交错；有限凸/MLP和小Adam100epochs best-so-far训练loss对照不能当作两map平均定理已被部署，也不证明大模型Adam、非平稳数据或任意大步长获益。记录block/prefix单位、排列、步长、optimizer与两路径成本；收益或条件失配时保留普通random reshuffling与原recipe，以匹配预算的质量验证顺序选择。<!-- source-family:SF-2026-ARXIV-2604-00260 -->

普通random reshuffling本身也应与旧分析要求分开：每个epoch重新独立抽一个uniform排列，和只抽一次后重复、固定循环或每步有放回采样都不是同一law。在每个分量均凸且Li-smooth、有限和有全局最小点的条件下，一条[有限epoch分析](https://proceedings.mlr.press/v336/liu26d.html)允许epoch内固定步长不超过1/(6Lhat)，其中Lhat是最大分量smoothness，不必沿旧充分条件额外除以样本数n；它评价所有inner iterates按步长加权的平均，而不是最后一个checkpoint。这里‘优于SGD’指收敛界在order上不更差、部分非零最优点梯度方差和足够epoch区间更好，不是每个实例、每轮轨迹或常数都胜；零方差及小epoch仍可能只有同阶。优化界用初始距离、最优点分量梯度方差和smoothness选择步长，不能直接当未知大模型的自动tuner。每epoch同为n次梯度也未计shuffle与数据访问开销；组件凸性、输出平均、优化器或数据law改变时，保匹配预算的实测sweep，不从这条理论批准非凸Adam、任意步长、分布式或LLM净加速。<!-- source-family:SF-2026-ARXIV-2606-32005 -->

## Batch、tokens 与 optimizer steps 不是同一计量

设每个 optimizer step 的 global batch 为 `B_global`，有效平均 sequence tokens 为 `T_eff`：

```text
tokens_per_step ~= B_global * T_eff
N ~= steps * tokens_per_step
```

若存在 padding、packing、loss mask 或变长 sequences，`T_eff` 应按实际参与 loss 的 token 数计算，而不是配置中的 `T_max`。

即使两个配方的有效 token 数相同，也要分清是多取独立序列，还是把每条序列拉长。设每步取 `B` 条独立序列，每条 `S` 个有效 token。若单 token 梯度协方差的迹可用 `a` 表示，同序列不同 token 间的平均协方差迹可用正值 `c` 近似，则均值梯度的噪声迹是 `[(a−c)/S+c]/B`：加长序列主要减少第一项，`c/B` 不会跟着消失。反过来，若要保持每步 token 数不变，拉长序列还会减少 `B`，相关项的影响反而增大。这个量描述估计波动，不等于任务质量或达到目标 loss 的时间。

[文档结构的受限对照](https://arxiv.org/html/2612.03183v1#S3)用冻结 checkpoint 测不同序列长度，并在匹配模型与预算的设置中改变文档边界；同文档配对的机会与相关强度都会影响噪声平台。判断 AdamW 配方时，作者还按保存的二阶矩加权，区分原始梯度噪声和预条件后更新方向的噪声代理；这不是所有 optimizer 或完整更新轨迹的等价定律。应在当前数据、packing/mask 和训练长度内校准，再分账验证目标 loss、长程能力与硬件利用率。确实需要长文档依赖时，不能仅为降低测得噪声而切断文档；相关估计不稳时，保留原训练长度和实测 batch 比较。<!-- source-family:SF-2026-ARXIV-2612-03183 -->

增大 batch 可以提高矩阵规模和并行效率，也会减少固定 token budget 下的 optimizer steps，并改变梯度噪声与 learning-rate 选择。Gradient accumulation 可以在不一次放入全部 samples 的情况下形成更大 effective batch，但不能消除多次 forward/backward 的计算。

从本章开始，Part IV 统一使用 `B_micro` 表示每个 data-parallel rank
一次 forward/backward 接收的 micro-batch，使用
`gradient_accumulation_steps` 和 `data_parallel_degree` 表示另外两个乘数。
张量 shape 中的 `B` 仍表示当前实际输入张量的 batch 维度。完整关系在第
36 章展开：

```text
B_global = B_micro * gradient_accumulation_steps * data_parallel_degree
```

这个乘法只给样本数量；要复现前述 token-mean 目标，还须正确累积各 micro-batch 的分子和分母。若两份 micro-batch 分别有 2 与 6 个有效 tokens，简单平均两份 mean loss，会让前者每 token 获得 `1/4` 权重、后者每 token 只获 `1/12`；真正的八 token 均值应各为 `1/8`。在参数保持不变的一次累积周期内，可先累加 loss sums 再除以总有效数，或给两份 means 分别乘 `2/8`、`6/8`；多 rank 时还要配合实际 sum/mean collective 约定。梯度相同的累积也不等同于在中间执行多次带状态 optimizer step。

如果梯度缓冲也成为峰值瓶颈，可以在反传时让优化器提前消费该层梯度。设一次更新由 `M` 份等权 micro-batch 构成，`g_i` 是第 `i` 份梯度乘以 `1/M` 后的贡献。普通 Adam 在步末以 `Σg_i` 更新一阶矩，以 `(Σg_i)²` 更新逐元素二阶矩。AdamA 仍以 `Σg_i` 更新一阶矩，二阶矩改用 `Σ(g_i²)`，因此每层的临时梯度在贡献计入后即可释放，参数更新依然在整批结束时进行。同号梯度的交叉项原会增大平方，异号梯度的交叉项则会减小平方。去掉这些项后，重新切分 micro-batch 可以改变步长，即使有效 batch 和一阶矩不变。

这一取舍须联合实测显存、吞吐与训练质量。AdamA 的首版只在自己的 BERT 和视觉负载上比较这些量，附录的界无法确认任意训练轨迹。分布式变体在步末同步两份矩统计，归约次数和总字节应分别核算。常规 token 加权、裁剪和溢出检查也要按实际消费顺序验证。需要保留已有二阶统计或完整梯度时，继续使用普通梯度累积。[AdamA v1 算法 1～2、§3.3 与 §4](https://arxiv.org/html/2305.19982v1#S3)。
<!-- source-family:SF-2023-ARXIV-2305-19982 -->

这个 batch mean 还有跨 step 的权重含义。每一步按自己的有效 token 数归一，在 counts 相近时简单稳定；length grouping 让不同 step 的有效 count 明显变化后，均匀累积 batch means 会让不同 token 获得不同的总体优化权重。比较长度课程时，因而要同时固定或记录 token exposure、batch composition、loss normalization 与预算，不能把最早一个 epoch 的改善只归因于短到长的顺序。固定归一量可以作为隔离 weighting 的诊断，但不是默认更优的训练目标。

[受控 speech-token 实验](https://arxiv.org/html/2609.25890v1)在匹配 exposure 后发现部分顺序收益减弱，支持这四种因素分账；AdamW 的历史状态与非线性归一又使梯度尺度不能直接换算成同比例参数更新。证据限受测 speech tokenizer、小模型、八个训练 seeds 与具体预算，不证明文本大模型通用课程。改变 weighting 会引入目标分布和超参数重校准成本；有效 counts 稳定、原 token-weighted 目标已经验证时，既有 masked mean 和普通 shuffled batches 继续成立。
<!-- source-family:SF-2026-ARXIV-2609-25890 -->

固定训练 token 预算时，改大每步的 token 数会减少更新次数，因此同一个 AdamW `weight decay` 不再代表相同的累计衰减。只看参数的乘法衰减项，峰值学习率 `η_peak` 下，单步保留系数为 `1 − η_peak × λ`；小衰减时，对应的步数尺度约为 `1/(η_peak × λ)`。设 `D` 是全程 token 数，`B_tok` 是每次更新消费的 token 数，以 `D/B_tok` 个更新步为单位，尺度可写成 `B_tok/(η_peak × λ × D)`。这不是 Adam 两个 moment 的记忆长度；比较时还要固定学习率曲线的形状，且保持这个尺度并不保持含梯度的完整训练轨迹。[Power Lines v1 的受限对照](https://arxiv.org/html/2505.13738v1#S2)在 GPT-2 式模型、SlimPajama、AdamW 与同类线性 warmup/decay 下观察到：固定模型大小和数据量、未超过临界 batch 时，可调 `λ` 补偿 batch 变化；当每参数 token 数增加时，拟合的最优时标占全程训练的比例反而缩短。

因此要区分两个问题：固定模型和数据量时，哪种 batch 的验证 loss 最低；固定目标 loss 时，加大 batch 到哪里开始显著多花 token、而更新步数节省趋弱。后者是拟合得到的临界 batch，不等于前者，也不等于硬件墙钟最优。候选配方要把对比单位统一到有效 token、保留配套学习率曲线，并实测新拓扑上的通信、吞吐和同质量耗时。超出已校准的模型、数据或 batch 区间时，继续用已验证的配方，或用小规模试跑重校，而不是照搬拟合系数。<!-- source-family:SF-2025-ARXIV-2505-13738 -->

硬件实际执行的 batch 与优化过程对应的时间尺度，还可以在受控范围内分开选择；这不是把 micro-batch 改名为 effective batch。一条 SDE 近似分支同时重参数化 AdamW 的 learning rate、两个 beta 与 epsilon，让不同 physical global batch 对应某个 virtual batch/steps 过程；固定 token horizon 下，两者仍服从 tokens=sequence length×virtual batch×virtual steps。[受限 masked-diffusion sweep](https://arxiv.org/html/2602.21472v1)只在经 loss 校准的 critical batch 以内支持这种近似，超过临界仍会因离散化步数不足退化。模型、token horizon、schedule 或 optimizer 变化必须重验，不能把一个 fitted drift–horizon 系数升级成通用规律，也不能用 exp(ELBO) 等同生成质量。提高每设备 batch 可以减少小 batch 的闲置、改善利用率；增加节点以缩短墙钟则可能付出通信和较低 FLOP 效率，超过 critical batch 才是前述离散化退化边界；pilot 搜索、配套 optimizer state 和 tokenizer 费用亦不消失。近似/质量或集群预算失配时，保留普通固定 recipe 与 accumulation，并以相同数据/质量目标比较更新及总成本，不由相同 token 数宣称 trajectory 等价。<!-- source-family:SF-2026-ARXIV-2602-21472 -->

增卡与 global batch 同步提高时，选哪种 optimizer 也可能移动同损失的算力—墙钟前沿：更大的 batch 改变每步吞吐，也会改变到目标 loss 所需的 token 数；矩阵正交化又改变每步成本，不能拿固定 batch 的 loss/token 排序替代目标集群比较。[Muon v1 §2.3–2.5](https://arxiv.org/html/2505.02222v1#S2)的 Gemma 类模型、特定数据与模拟扩卡配置只支持这种耦合的有限对照，不是任意目标集群的实测前沿，也不保证固定设备下加速或下游质量。应匹配目标 loss、token 口径，并计通信、实际吞吐和调参成本；若大 batch 的代价或实测速度不合预算，保留已调 AdamW/Muon 及原设备配置。<!-- source-family:SF-2025-ARXIV-2505-02222 -->

比较batch之前，optimizer的记忆还须先用同一计量单位表达；每步相同的二阶EMA系数，在batch变化后并不记住相同数量的token。固定每条序列有效长度T、global batch B且每步确实更新时，对0<beta<1，系数beta的token半衰期h满足beta^(h/(B*T))=1/2；若只想保留这一衰减时钟，改为B*可取beta*=beta^(B*/B)。这是状态计量转换，不是梯度噪声、更新轨迹或最优recipe等价，变长、loss mask、跳步与不同optimizer还须重定有效时钟。[受限小batch对照](https://arxiv.org/html/2507.07101v1#S4)说明默认超参、搜索范围和固定token下的更新次数会改变比较，却未证明SGD普遍替代Adam或越小越好；小batch也可能显著降低利用率。应共同验收数据/质量、更新次数、optimizer状态、设备吞吐及全部搜索成本；记忆尺度或净预算不合时，保留原recipe与gradient accumulation，不用较低显存或相同token数为训练结果签字。

<!-- source-family:SF-2025-ARXIV-2507-07101 -->

即使把记忆时钟与搜索预算说清，optimizer优势也不应归给一个架构标签：在相同语言训练预算下，把softmax attention换成门控卷积仍可保留Adam优势；在同一视觉数据上，归一化、激活和通道混合的累计改变又可让优势从SGD移向Adam，单个改动未必足够。[受限跨架构对照](https://arxiv.org/html/2606.14259v1#S4)因而把数据、具体组件、batch、更新数及调参域当作联合条件，而非从“Transformer”或某个谱指标直接选算法。固定token扫batch会同时改变更新次数，小batch的排序还受Adam两个beta是否独立调优影响；某些语言或视觉设置有交叉，另一些视觉设置在很大batch仍偏向SGD，不能由这些有限扫点指定统一交叉点。训练loss差不是同质量墙钟差，两个理想proxy的收敛上界差也不能认证真实算法排序。完整grid、失败run、状态与数据费用都须计入，质量或预算失配时，保留已调AdamW/SGD与原batch配置，通过同任务pilot及独立validation决定，不由局部反例宣布任何优化器普遍过时。
<!-- source-family:SF-2026-ARXIV-2606-14259 -->

在训练前排定 global batch，也不必从头到尾固定。固定 batch 易于实现，但把学习率衰减换成增大 batch，即使匹配逐步学习率与 batch 的比值 `η/B`、总 token 数和更新次数，也可能得到不同的最终损失。[受控预训练实验](https://arxiv.org/html/2607.27731v1#A3.SS5)在 Qwen3-0.6B/AdamW 中观察到这一差异。另一种设计是先固定学习率日程 `ηₜ`、训练期限 `T` 和总样本预算，再安排何时多取样本。对凸 SGD，若梯度二阶矩上界中的随机方差项按 `1/Bₜ` 衰减，且取样成本随 batch 线性增长，连续近似中使末步损失界的这一项最小的分配是 `Bₜ ∝ ηₜ/√(∫ₜᵀ ηₛ ds)`，比例系数由总预算确定。分母是剩余学习率累计量的平方根；整体放大学习率会在预算归一时抵消，改变衰减形状不会。比如学习率从开始线性衰减到零时，这个连续模型恰好给出固定 batch。

这条推导提供训练日程的候选，而非非凸网络的最优配方；实测中只用 BF16 时优势也可消失。部署前还须把连续日程落到合法的整数累积和设备吞吐范围，按相同质量核算总墙钟与通信开销。若预算与质量收益不能同时满足，保留已验固定 batch；如果连训练前也无法选定日程，则把选择交给受约束的训练时反馈。<!-- source-family:SF-2026-ARXIV-2607-27731 -->

Batch也可以由近期优化状态提出调整，而不只在训练前选定：保存loss变化、gradient norm变化和明确定义的方差proxy，在有限窗口内比较，再以cooldown限制连续增减，避免控制器因每次调整后的短暂变化来回振荡。[DEBA的受限对照](https://arxiv.org/html/2511.03809v1#S3)显示threshold、窗口和恢复期应按所测模型/optimizer校准；其单份梯度的坐标方差不是跨minibatch随机梯度噪声，不能据这个读数认证噪声减少或更平坦的解。固定epoch增batch也减少更新数，并不保持原优化轨迹；六架构CIFAR/H100对照仍有ResNet50与ViT切片反退，不能把五epoch或某组threshold写成架构无关硬规则。基线profiling本身需要完整训练，统计、调参、状态保存和新旧质量回归全部计费；proxy、变化时钟或质量/总预算失配时，冻结控制、恢复已验batch与相容optimizer/schedule，保固定recipe和独立validation，不由较低局部训练时间批准同质量LLM或分布式净加速。

<!-- source-family:SF-2025-ARXIV-2511-03809 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-21573:start -->
训练效率也不能只用单步 FLOPs 或模型大小表示。每一步消费多少计算、batch 中有多少可用监督信息，以及达到同一质量目标需要多少步，三者共同决定 quality-per-update。对 text-to-image 训练，稠密 caption、混合分辨率与宽高比 packing、文本/图像表示选择可以同时改变这一分母；更小的单步成本若需要更多低信息 update，并不一定更高效。

这种联合设计以 caption 生成、异构样本 packing、预处理和更强 encoder/VAE 成本换取收敛效率，也很难从组件 bundle 中识别单项因果贡献。现有 exact-v1 只支持作者披露的模型、数据和比较基线；其计算比例不能外推为通用配方。若 matched-budget 收敛未改善，应回退较简单的数据与架构 recipe，并用受控 ablation 分别测量每个组件。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-21573:end -->

多模态训练的取舍还可以先写在目标优先级中，而不从梯度夹角推定哪一模态需要更多更新：为各模态encoder增加专用单模态head，先以各自可达最小loss为基准缩小最差optimality gap，再优化真实fusion目标。[一条受限late-fusion分支](https://arxiv.org/html/2511.06686v1#S3)用log-sum-exp平滑最差差额，并以有限权重把辅助目标加到fusion loss；encoder消费两类梯度，各单模态head只消费自身目标，fusion head仍由融合任务监督。不可约误差不同就不能把最大raw loss直接叫最落后，未知最优值的估计也是配方的一部分；辅助head进步不保证融合互补性或各模态部署质量均不退。固定平滑/罚权及光滑条件可支持该目标的GD驻点结论，另在固定heads、各单模态PL、有限权重下界与相应尺度条件下可得受限近可行性，却不等实际更新heads的SGD达到全局词典序最优。为避免exp溢出而翻倍平滑尺度还会改变目标和权重，不能只当等价数值稳定化。所有辅助前反向、最优值先验/尺度搜索、状态与独立单模态/融合回归均付费，单次平衡subroutine较快不替完整训练费。目标标定、理论条件或真实质量失配时，保固定weighted joint loss、成熟梯度累积与独立双轴验收，不由较少方向冲突、更大平均accuracy或有限penalty批准全部能力保全和净加速。<!-- source-family:SF-2025-ARXIV-2511-06686 -->

### 多模态大 Batch 的方差冲突需要进入 Optimizer State

<!-- semantic-body-binding:SF-2026-ARXIV-2605-16165:start -->
统一 next-token objective 在模态梯度方向相近、batch 较小时可以共用一个优化器统计；大 batch 下，文本与视觉梯度的方差和曲率可能竞争，简单累积会让一方的噪声尺度主导更新。ML-FOP-SOAP 先用 Fisher/曲率近似投影冲突分量，再通过 hierarchical folding 聚合 gradient-accumulation micro-steps，使模态方差校正成为显式 optimizer state，而不是藏在全局 learning rate 中。

projection 只拥有更新方向 proposal，训练 loss、held-out capability 与稳定性 gate 才能提交新 checkpoint。该分支付出 Fisher 与 tensor-preconditioner 近似、额外状态和 folding 误差；模态分布变化时，旧统计也会过期。exact-v1 只支持 §3.1–3.5、Janus/Emu3 与作者 batch/实验，不证明所有多模态模型都受同一冲突支配。小 batch、单模态主导、曲率估计不稳或额外成本超过收益时，应回退标准累积、per-block clipping 或已验证的 first-order optimizer。<!-- source-family:SF-2026-ARXIV-2605-16165 -->
<!-- semantic-body-binding:SF-2026-ARXIV-2605-16165:end -->

不采用曲率估计时，也可先把每项loss在同一参数状态上的梯度分别累积，再处理方向冲突，而不是对每个噪声较大的micro-batch先投影后平均；非线性仲裁与平均不可任意换序。一条[受限的一阶分支](https://arxiv.org/html/2509.07252v1)用累积后的cosine、历史方向及相对范数提出校正，再把结果交给平滑和optimizer；还可将不同loss分给不重叠的micro-batch窗口，以较少重复前反向换取较少的逐目标样本支持。这要求共同绑定参数版本、每loss人口/实际均值归一、buffer精度、历史与momentum次序，不由均值估计无偏推出完整更新无偏，也不能把rank-local仲裁后的归约当成全局梯度先归约再仲裁。独立buffer、额外求导、投影/EMA与全部调参都付费；小模型ImageNet重构的观察不授大语言模型收敛，释放共同反向图也不保证所有配置显存更低。数据相关、持久反向冲突或质量/成本失配时，保留固定weighted loss、普通gradient accumulation与已验optimizer，以真实held-out质量和完整更新预算而非较低冲突自签收益。
<!-- source-family:SF-2025-ARXIV-2509-07252 -->

任务冲突也可在token表示中分配容量，而不只仲裁参数梯度：从早期未中心化二阶统计作SVD，将高低能子空间分别调制，再依据任务冲突预分配额外task tokens。[DTME的受限Transformer对照](https://arxiv.org/html/2507.07485v1#S4)中的低能不等严格null或未学能力，六个token是统计后固定分配而非逐样本扩容。ViT-B推理约增13.4%，部分多任务结果仍劣单任务；SVD、全部任务训练、额外tokens及新旧任务回归均付费。统计漂移或收益不合时保原共享模型、固定容量与梯度仲裁，不由较低冲突或少增参批准消除负迁移。 <!-- source-family:SF-2025-ARXIV-2507-07485 -->

投影能减少梯度方向冲突，仍不等于冲突量已被校准为任务取舍的诊断器。应先固定 probe、任务人口与训练 identity，把训练早期量预测最终双任务能力和同一 checkpoint 的相关分开；同 run 多个 checkpoint 不能当独立重复。再核操作是否确实改变所声明 proxy，并单独观察 held-out 双轴，而不是把 proxy 下降当 checkpoint 质量通过。生成失败可能主导 norm ratio 的相关，限制到已掌握生成的配置后，这个量的含义会改变；自洽输出也可能只是坍缩后的简单世界。

GridUMM 的受限共享 decoder 审计中，干预后方向冲突下降、任务均值仍在 seed 噪声内变化，说明该 proxy 并不自动承载所测任务的改善方向；projection 还改变 norm，raw 梯度会重新适应，不能据此宣布所有功能冲突或优化器机制无效。合成 grammar、生成较早饱和、有限三 seed 与 method 简化都限制外推，生产模型须重做 proxy–outcome 校准。固定 probe、额外 backward、干预 sweep 和独立任务评价付费；无法证明有效性时保留成熟 joint training 或已验收 optimizer，以 held-out 能力/成本与稳定性验收，不由低冲突自签收益。[必要机制与反证](https://arxiv.org/html/2609.38465v1)。<!-- source-family:SF-2026-ARXIV-2609-38465 -->

在线串流没有可重排 batch 时，连续样本的强相关会让短时更新重复同一方向；辅助预测又可能与 RL 目标竞争。一个受限分支用时间平滑的梯度方向提出正交补更新，再把辅助目标经过其 optimizer 得到的实际 update 投影到 RL 实际 update 的正交空间；两个投影分别约束历史重复与跨目标作用，不能只投影 raw 辅助 gradient 后就假定带状态 optimizer 仍相容。小的连续轨迹 window 与 momentum 仍是保存状态，不是零 memory 或全 IID。[所测 streaming RL 对照](https://arxiv.org/html/2602.09396v1)有 Atari 任务退步，raw-EMA 文字与 projected-history 算法不一致，不继承精确配方或 IID 保证；额外 gradient、历史与 projection 费用也未让 CPU 普遍更快。相关性、辅助目标支持或 optimizer 身份失配，下游质量退步时，保留普通 joint optimizer、原 online learner 与独立能力回归，不把低冲突 proxy 授成收益。<!-- source-family:SF-2026-ARXIV-2602-09396 -->

### 聚合梯度与逐样本残差是不同的更新坐标

SGD 从 batch 的总 loss 得到一个更新方向，最容易并行；若要在同一步分别改善各样本残差，同一个聚合梯度却不足以恢复全部逐样本条件。局部线性化提供另一分支：记残差向量为 `r`，其对 `P` 个参数的 Jacobian 为 `M ∈ R^(B×P)`，在近似 `r_new ≈ r + M Δθ` 内，用 `Δθ = -η M⁺r` 求最小二乘、最小范数更新。过参数化时，直接处理 `B×P` 矩阵可以避开参数平方的完整度量矩阵；截断 SVD 的 rank 与相对奇异值阈值则同时控制保留方向、放大误差和求解成本。这不是 Muon 对参数梯度矩阵做极分解的同义写法。<!-- source-family:SF-2026-ARXIV-2604-01279 -->

代价从大度量矩阵转向逐样本 Jacobian 的内存与谱求解，局部近似也要求 step 不能越过有效区域；截掉方向可能丢掉必要条件，保留很小的奇异值又会放大噪声。一般非负 loss 转为有效残差时，幂指数 κ 会改变更新语义，不能把平方残差的推导直接当作任意 cross-entropy 的精确自然梯度保证。小型回归/分类实验尚未证明大模型预训练收益；把多个样本聚成粗条件可省内存，却逐渐回到聚合梯度，参数分批的理想节省也未在通用 autograd 中验证。大规模稳定训练仍可采用 AdamW/SGD，只有残差结构与质量、时间、显存联合对照支持时才启用此分支。

这种局部坐标还会随参数更新而变化，所以加入动量时必须说明保留的是参数位移还是函数变化。普通 parameter momentum 直接沿用旧参数方向，在局部几何变化缓慢时简单合理；函数空间分支先用旧 tangent 表示上一步函数 momentum，再以当前与旧 tangent 的 cross-Gram 将其投影到当前 tangent，用当前 Gram 的逆或伪逆求回参数坐标，最后合并当前自然梯度更新。这是对历史方向的重新表示，不是直接给参数动量换名称，也不是精确无误差的全局几何保证。<!-- source-family:SF-2026-ARXIV-2604-15554 -->

显式 cross-Gram 增加旧导数状态、矩阵估计与谱求解成本；有限差分可以用两次 forward 的函数差近似旧函数方向、避免保存完整旧 Jacobian，而直接复用参数动量仅在两步 tangent 映射近似恒等时合理。小型回归/分类对照中的迭代减少不等 wall-clock 同比改善，近似版本有更慢和发散反例；截断、regularization、步长与动量系数都影响稳定。若估计噪声、显存或额外计算抵消收益，应回退无动量 NGD 或稳定的 AdamW/SGD；现有证据不证明大模型随机 minibatch 训练加速。

局部 Jacobian 不一定要解完整的逐样本逆问题。在线更新若已选定 SGD 或 RMSProp 方向，可以先规定某个输出——例如当前采样动作的 log-prob——希望改变多少，再用该方向上的局部导数估计一个标量步长；普通 learning rate 管参数位移，这个分支试图管输出变化的单位。带 eligibility trace 时，目标还涉及衰减历史的输出变化，不能把它当作当前单样本残差。它只给既定方向定局部尺度，不修正方向本身，也不是前述 batch 伪逆的廉价等价物。<!-- source-family:SF-2026-ARXIV-2604-19033 -->

这项选择适用于受测 streaming RL 的条件讨论，而不是大模型预训练的默认 optimizer：方向导数接近零会使步长不稳，action-dependent 缩放可能改变期望更新方向，局部线性式也会在较大步长或漂移的 trace 上失准。典型 log-prob 变化不构成 hard KL cap、无偏 policy gradient 或安全保证；额外导数与 trace 状态也要计入成本。无法稳定校准输出单位时，回退常规 AdamW/SGD 与独立行为评估。

### Preconditioner 与 Gradient 共享 Batch 时会改变估计语义

用同一 minibatch 同时估计 gradient 与 curvature/preconditioner，状态简单、吞吐高，在 batch 足够大且预条件变化平缓时仍合理；但二者的统计耦合会产生 coupling bias，而 inverse/root 等非线性即使输入估计无偏也会产生 inversion bias。Cross-fit 把两类估计分到独立 microbatch，variance correction 再校正非线性偏差，因此 data cursor、microbatch identity、preconditioner revision 与 correction state 都要进入 optimizer/checkpoint 账本。

收益是更清楚的估计边界，代价是额外样本、内存、同步与估计方差；小模型或一阶优化已经稳定时，普通同批估计仍更简单。`arXiv:2605.20756v1` 的 §5、§7.1、Appendix A 与 §6–§7 实验只支持其估计器；§8–§9、Appendix C 不证明校正对所有矩阵预条件器或大模型都带来净收益。

<!-- source-family:SF-2026-ARXIV-2605-20756 -->

### Effective Learning Rate 是第一层坐标，不是完整控制器

Nominal learning rate 相同但参数范数不同，实际相对更新尺度仍可能不同；许多 schedule/norm-control 组合可先用 `ELR = LR / ||theta||` 描述 loss dynamics。它提供一个比裸 LR 更可比较的全局坐标，却不能取代 layer/group-specific gradient geometry、optimizer state 与时间尺度：ELR 相同仍可能在不同方向、精度或条件参数上产生不同更新。实践上先监控全局与分组 ELR，再在梯度 SNR、trust ratio 或稳定性证据支持时细化。`arXiv:2608.24814v1` 的 optimizer、architecture、dataset、scale 与 norm-control ablation 支持部分 trajectory collapse，不证明单一标量是所有层的充分状态。

<!-- source-family:SF-2026-ARXIV-2608-24814 -->

## Learning-rate schedule 为什么决定训练轨迹

固定过大的 learning rate 可能让 loss 发散，过小则浪费计算。大模型训练常使用 warmup 后 decay 的 schedule：

```text
warmup -> peak learning rate -> decay
```

Warmup 让 optimizer states 和 activation scale 在早期逐步建立；decay 则在后期降低更新幅度。具体 schedule 不是普适定律，必须与 optimizer、batch、模型规模和 token budget 一起解释。

判断是否需要末段冷却，还须分别看梯度噪声是否随接近最优点消失，以及optimizer是否保留这种幅度收缩。同一可分离二次目标上，[一个受限噪声模型](https://arxiv.org/html/2607.12360v1)将噪声拆成加性底与梯度比例部分：有限二阶矩、纯比例噪声的scalar SGD可在稳定常数步长下自行收缩；sign归一却把非零梯度变成固定幅度动作，在对称噪声且无sign tie（如Gaussian）、连续非格点初值下其相邻两步损失仍有步长相关的下界，因此同一loss与noise可以偏好相反的冷却日程。前者的scalar最优不等所有各向异性共享步长最优，后者也不是每个last iterate的点态下界；非格点初值不排除噪声tie造成hold，加性噪声底会重新引入SGD稳态误差。Adam不能仅按名称归入sign一侧：ε与历史二阶矩使实际更新可随梯度缩小，小digits对照中的Adam仍偏好零冷却，作者的静态分析也没有解释真实预训常见的中间冷却比例。因而联合记录局部噪声随梯度的尺度关系、实际更新范数、optimizer状态与返回权重，再在固定token/搜索预算下比较原cosine/WSD与候选；噪声拟合、schedule搜索、全部训练和held-out质量回归都付费。局部模型或更新统计不稳时保成熟schedule，不由“噪声会消失”或“用了Adam”单独批准取消/加强冷却，更不以训练loss代理泛化或大模型净提速。
<!-- source-family:SF-2026-ARXIV-2607-12360 -->

终点学习率相同，也不代表此前的优化进度和噪声历史相同。在固定特征、在线平方损失SGD的受限SDE近似中，可用累计学习率重新计时，使drift的进度与学习率、batch共同控制的噪声强度分账，再用随时间间隔衰减的核表示早期噪声对当前风险的影响；这不是知识遗忘或删除数据的证明。[有限schedule研究](https://arxiv.org/html/2509.19189v1#S3)提供这一观察坐标，但原打印假设与后续Gaussian噪声证明不一致，不能继承其全部理论保证，也不把近似直接移作离散AdamW的恒等式。工程上可另从已执行schedule的loss轨迹拟合经验surrogate，搜索候选路径后，在同模型/数据预算下重新训练比较；较低预测loss不自行批准部署或任意规模最优。先验训练、拟合、schedule搜索、全部重训与下游回归均付费，不能把最后一次同token预算当全部制备费用相同。特征/噪声条件、拟合支持或净收益失配时，保留已验cosine/WSD、目标规模小网格和独立停止检查，不由一个末端loss或拟合指数签发通用scaling规律。

<!-- source-family:SF-2025-ARXIV-2509-19189 -->

样本难度与正则日程还可在受限动力学中联合求解，而不各自固定一个经验曲线：用高维Gaussian原型网络的order parameters建立在线fresh-sample ODE，再数值求最优控制。[受限分析](https://arxiv.org/html/2507.07907v1#S3)中，固定学习率可偏好easy-hard-easy，允许学习率一起变化又可回到easy-hard，说明日程结论依控制集合。Pontryagin必要条件与shooting不是全局最优证，toy及MNIST二类不授LLM配方。数据参数估计、求解/搜索及全部训练都付费；模型或支持不合时保成熟schedule、固定预算网格和真实持出，不从一个最优轨迹批准普遍课程。 <!-- source-family:SF-2025-ARXIV-2507-07907 -->

Schedule 还没有独自定义训练最终交付的权重：直接返回最后一步，或在训练结束将该点与近期 checkpoint 均值插值，是不同的 estimator。终态 shrinkage averaging 只改变返回 artifact，不反向改变已经执行的 optimizer 轨迹；局部 PSD 二次模型中的 lag 与噪声协方差说明为什么 cooldown 与插值系数可能交互，不能推出任意非凸训练的通用最优系数。因此同一数据顺序和预算下应同时比较 schedule × returned estimator，而非把终态平均的收益都算给学习率。

这个选择增加 checkpoint 保存、间隔/窗口/系数搜索与组合权重的验收成本，部署组合也不等于可原样恢复 optimizer state。[TSA 的受限预训练对照](https://arxiv.org/html/2609.25482v1)含小规模配对 seed 与 AdamW 检查，较深模型的 combined recipe、少量 CORE 合格结果并未隔离所有配方或运行吞吐差异；不支持普适训练加速和统一最优系数。预算不足、checkpoint 不兼容或组合验证失败时，raw endpoint 与常规 decay 仍合理；恢复状态完整性继续由第 35 章负责。<!-- source-family:SF-2026-ARXIV-2609-25482 -->

数据质量顺序也应进入这份联合比较：按固定proxy分数将高质样本放在较后阶段时，末段学习率和返回的checkpoint平均会改变这些样本对交付权重的影响，不能只比较一个ascending curriculum与一个shuffled终点。[受限预训练对照](https://arxiv.org/html/2511.18903v1#S3)把ordering、LR尾段与平均窗口三份时钟连起来，却未证明高分永远后放或恒定末LR普遍最优；质量proxy和偏向高分文档的validation仍限定任务人口。对已发生update作重加权的代数，也不等以新LR重训后沿同轨迹，Adam历史与数据依赖不可删除。平均权重/遍历顺序的正文与算法未唯一时不照补recipe，分别保存数据/score、真实schedule、参与平均的checkpoint和系数，并验raw endpoint及新旧任务。全部评分/排序、末LR/窗口搜索、完整训练和checkpoint存取/组合与独立回归都计费；数据支持、平均身份或净质量不稳时，保shuffled mixture、已验decay和raw终点，不由一个高质phase、toy模拟或少量均分批准普遍课程和无损最优权重。<!-- source-family:SF-2025-ARXIV-2511-18903 -->

预训练的收敛目标与后续适配性还可能对同一 schedule 提出不同要求。选择 base checkpoint 时，不能只比较预训练 loss，再假设相同 SFT loss 表示保留了相同能力：在受控的 1B 级微调实验中，较大 SFT learning rate 可以在达到近似相同任务 loss 时产生更大的参数漂移和更差的分布外表现；另一些预训练 checkpoint 的 cooldown 与参数扰动后的输出 KL 敏感性同时上升。前者是适配更新尺度的对照，后者只是 checkpoint 轨迹上的相关证据，输出 KL 也是 sharpness proxy，不是完整 Hessian。不能将二者连成“预训练 decay 必然造成遗忘”的因果链。<!-- source-family:SF-2026-ARXIV-2604-13627 -->

因此可把 **base checkpoint × SFT update scale** 作为联合验收坐标：在可比任务预算下记录参数漂移、任务拟合与 held-out retention，再决定用哪一阶段的 checkpoint 及多小的适配更新；第 29 章承接监督轨迹和遗忘验证。这个试验矩阵增加微调与评估成本，扰动指标也随模型和任务变化；作者主要 1B–3B 实验尚未重训不同 annealing 来建立预训练因果，也不足以普遍取消 decay。[一组受限的终点对照](https://arxiv.org/html/2503.19206v1#S3.SS4)还显示：用不同 token 预算训练同为 30M 参数的模型，各自在终点把学习率衰减到零，再逐个按域内验证调微调学习率，某些任务仍出现适配后表现或旧分布困惑度反退。相同的最终预训练学习率只消去一个混杂项，不能解释全部原因，也不能据此设通用停止阈值。<!-- source-family:SF-2025-ARXIV-2503-19206 -->预训练收敛优先、后训练不敏感或缺少可靠迁移对照时，原有 warmup–decay 与保守 SFT learning rate 仍是合理基线。

同一联合验收还可以把 pretraining weight decay 作为独立控制轴，而不是只挑 base perplexity 最低的模型。在架构、数据、token-per-parameter 预算与其余训练配置固定时扫描 decay，再用固定的 SFT 配方比较后续任务，能够检验“拟合当前分布”与“容易适配新任务”是否偏好同一配置。[受限语言模型对照](https://arxiv.org/html/2602.11137v1)中，两种目标的最优点确实可以不同；这支持分开选择目标，不支持统一增大 decay，或把不同模型、预算与数据源的曲线合成一个塑性定律。

这个控制轴增加预训练候选、微调与评估成本，也可能先损害 base quality。部分基线复用旧训练，少量配置的相关系数对移除一个点敏感，表示 rank 或可分性诊断不提供唯一因果解释；固定 SFT epoch 更不等于所有任务 token/FLOPs 相同。因而要绑定 decay、训练预算、checkpoint 与 SFT 评价协议，并保留完整质量与搜索费用；base 收敛优先、下游目标不稳定或预算不足时，成熟固定 decay 与保守适配仍合理。第 29 章继续负责监督人口、遗忘与迁移验收。<!-- source-family:SF-2026-ARXIV-2602-11137 -->

联合验收还需加入预训optimizer与数据预算，而不把较低base loss直接变成更可适配的artifact。[一组受限比较](https://arxiv.org/html/2611.03633v1)在30–600M语言模型中分别调预训LR、汇集后训配置，比较新任务loss与旧分布保持的有限frontier：小数据时Muon可更好，继续预训后AdamW可反超，交叉点又随任务/规模/网格变化。Muon只作用hidden矩阵、其余参数仍用AdamW，后训两侧采用的optimizer集合也不完全相同，故不是统一微调optimizer下的一条独立因果或大模型工程阈值。解释上的margin-to-spread ratio把正确logit相对错误均值的距离与错误logit离散度分开；但一步理论是Gaussian独立key/value、零初始化、固定N/d>1高维极限中的exact-polar Muon对fullbatch GD，不是AdamW或实际Newton–Schulz训练定理。正margin/扰动协方差条件下的随机competitor AUC也不等全部argmax保持或所有事实不忘，语言模型correct位置的median只给有限关联，不能把两条交叉曲线当唯一机制。Replay/EWC能推迟反转，且一项EWC最大预算又回到Muon领先，原小预算分支及保留正则继续成立。完整预训/适配搜索、旧新heldout与全生命周期费用均计，硬件/precision未披露不补省算力；适配目标或预算支持不足时保已调AdamW/Muon与保守更新，不能由预训排名替未来交付签字。
<!-- source-family:SF-2026-ARXIV-2611-03633 -->

<!-- june29-owner:TRAIN-PRETRAINING:start -->
### 换规模时，学习率外推也需要适用域

在相近架构和预算内复用学习率配方，可以减少昂贵的 sweep；但 width、depth、token budget 与 schedule 同时变化后，裸 learning rate 不再代表相同的更新行为。将这些变化压成一条幂律，可能把局部拟合误当成跨尺度规律。一个补充诊断是比较相邻 step 的归一化权重位移 `||ŵ(t+1) - ŵ(t)||`：它描述实际方向变化，不等同于前面作为控制坐标的 `LR / ||theta||`，也不能忽略 optimizer state。

因此外推配方应连同模型形状、训练数据量、optimizer 与 schedule 一起保存，并在目标尺度附近留出校准预算。受限实验中，最优裸 LR 的 log-linear 关系出现曲率，effective-update 与 data-axis 外推在部分设置更稳定；这没有证明一个通用迁移公式。证据限 GPT-2-style 22M–707M、FineWeb 5B–100B tokens、WSD 与 AdamW/AdamH。更复杂的测量和局部 sweep 增加成本，超出已测域时应重新校准，而不是沿拟合曲线盲推；配方与尺度基本不变时，既有 warmup–decay 仍是简单基线。<!-- source-family:SF-2026-ARXIV-2606-29158 -->
<!-- june29-owner:TRAIN-PRETRAINING:end -->

数据依赖还可能进入缩放公式本身，而不只是需要更多token重新拟合。对平方损失、正且相等的层初始化及稳定gradient-flow近似，标量线性链`f(x)=x∏wₗ`的目标总权重为`r=μ_yx/μ_xx>0`，其中`μ_xx=mean(x²)>0`、`μ_yx=mean(yx)`；最小值曲率给出的稳定步长尺度含`(μ_xx L)⁻¹r^(−2+2/L)`。因此从深度`L₀`沿裸`1/L`迁移，仍漏掉`r^(2/L−2/L₀)`；只在源尺度调一个常数不消除该有限深度修正。[这条受限解析反侧](https://arxiv.org/html/2607.07884v1#S2)不是Transformer/Adam的实用通用配方，局部稳定上界也不等有限步或任意离散轨迹的最优值。矩估计、初始化/目标支持及目标尺度校准都要付费；数据矩、符号或动力学不合该模型时，保已有warmup–decay与局部sweep，不由depth-only拟合签跨尺度稳定。<!-- source-family:SF-2026-ARXIV-2607-07884 -->

固定 learning rate 的跨规模 RL 对照，也不能把某个小模型收益较少直接解释成固有学习能力边界。[受限卖方训练对照](https://arxiv.org/html/2610.06204v1)中，三倍学习率改变早期收益和尺度差，而训练 run、架构与 FLOPs 尚未全部匹配；64个 scenario seed clusters 的重采样不等多个训练 seed。进一步提高至十倍学习率时，改善集中在部分对手，并伴格式退化；两个 buyer 与训练/评价 scaffold、accept处理的变化不足以识别普遍 family 效应。固定 recipe 仍可作受控基准，但能力归因应另付局部 sweep、训练重复和对手/协议回归成本，保留无可检测差异不等价的边界；质量或费用不合时保留原配方与模型，不由单48GB能装下推断 Serving 更便宜或通用规模定律。<!-- source-family:SF-2026-ARXIV-2610-06204 -->

### 不知道训练终点时，Schedule 不能依赖准确 Horizon

Cosine decay 在总 token budget 预先冻结时简单有效；持续训练、资源波动或数据增量让终点变化后，schedule 会因错误 horizon 过早衰减或在续训时产生不连续。horizon-free 分支让当前 step size 由已观察训练状态和预定义无终点规律决定，使停止点变化不必重写完整轨迹。

反馈日程还可以读取训练loss的改善或恶化，以同一倍率上调或下调学习率，而不只随step执行衰减。[GreedyLR的受限分支](https://arxiv.org/html/2512.14527v1#S3)在实际详细算法中另有平滑窗、相对阈值、连续好坏计数、warmup/cooldown和LR上下界；“本次loss下降”与“可触发一次上调”不是同一事件，也不能用短期训练loss认证泛化或稳定区间。Metric来源/单位、观察与更新频率、best/counters、平滑历史及倍率/边界须随optimizer一起恢复，不能只保存当前LR。受限SGD分析不移作AdamW/非凸LLM收敛定理，1000步预训练或少量seed也不证明全程更快；阈值与模拟noise不认证真实硬件故障鲁棒。全部配置搜索、失败轨迹、feedback与持出质量回归都计费；非平稳数据、噪声或净收益不合时，保已调cosine/WSD、保守LR与独立停止检查，不由训练loss持续改善批准无限增大步长或通用默认最优。<!-- source-family:SF-2025-ARXIV-2512-14527 -->

代价是少了“临近确定终点主动收敛”的先验，噪声、warmup 与 weight decay 仍需联合调节；它也不保证在任意 budget 上优于 tuned cosine。固定预算、可重复大训练继续适合 horizon-aware schedule，开放式 continual pretraining 才更需要该分支。

<!-- source-family:SF-2026-ARXIV-2607-10959 -->

这里的horizon-free还须区分“可复用的base轨迹”与“最终交付前的cooldown”：以带平移的反平方根c₀/√(t+T₀)替代WSD的恒定base，待确定终点时再接固定比例的线性冷却，可以复用末段冷却之前的checkpoint；续训应从该点分叉，而不是假定已冷却的完整轨迹无代价接长。[受限WSqD分析与对照](https://arxiv.org/html/2607.10959v1#S2)的凸目标、有界无偏subgradient、强凸mirror几何及有限Bregman直径下，固定冷却比例且T足够大时支持期望last-iterate率；它不证明实际AdamW/Muon或非凸LLM同样收敛，也不是整条日程完全不依赖终点。小模型续训验证了部分尺度/语料的base复用，较小shift仍会退步，已调power schedule也略强；短pilot、shift和冷却比例并非无需选择。全部pilot/失败配置、重复seed、保留pre-decay状态、重走或丢弃的cooldown及目标质量回归均计费，等loss的局部步数节省不是全生命周期墙钟。新数据、规模或optimizer下转移失效时，保已调WSD/power/cosine与重新校准，不由一个horizon-independent参数或受限凸界批准任意终点最优。

<!-- source-family:SF-2026-ARXIV-2607-10959:continuation-boundary -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-19095:start -->
horizon-free 也不能只删除 decay schedule。当训练可随时停止且 batch 规模改变 gradient norm 时，schedule-free 分支需要把 interpolation、averaged iterate、weight decay 与 adaptive step 一起纳入 optimizer identity；checkpoint 必须保存这些不可由当前权重重算的状态。它获得的是较平滑的 anytime trajectory，而不是“无需调度器”的普适最优性。

代价是平均轨迹、norm weighting 与 checkpoint selection 更复杂，并可能在短 run 或验证域外规模上劣于明确退火。总预算稳定、最终 tail 已知时，WSD、cosine 或显式 tail averaging 仍更容易复现。论文的相对收益只绑定其模型、token/parameter ratio 和披露配置，不能外推到任意架构、数据、硬件或训练预算。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-19095:end -->

临时正则的关闭时点，也不一定是其影响的终点。矩阵更新的方向步幅相对于当前权重范数而定：一次早期衰减即使随后归零，留下的较小范数仍可能让后续相对更新更大，当前loss更差却在继续训练后反超。[受限Muon预训练对照](https://arxiv.org/html/2611.17876v1#S5)以固定范数回放相对步轨迹、在关闭处交换矩阵范数，支持这份残留状态参与后续收益；它不证明范数是唯一状态，也不解释哪条步幅轨迹最好。相同总缩小量不固定更新历史，早晚窗口还可效果反向；所以既要比较完整训练预算，也要另报关闭后相同继续长度，不能只按关闭处loss为临时干预排序。范数/更新日志、长程配对训练、重置/回放与目标尺度和下游回归都付费；更大的相对步不总更好，部分optimizer或下游也不受益。证据或预算不支持时，保已调常量衰减、普通warmup–decay与完整持出评价，不从局部范数关联或一次跨规模成功批准通用衰减系数和提前停止。<!-- source-family:SF-2026-ARXIV-2611-17876 -->

### Dropout Schedule 也是 Training State

<!-- semantic-body-binding:SF-2026-ARXIV-2605-21648:start -->
固定 dropout 在所有阶段施加相同扰动，简单且易复现；但早期表示形成与后期收敛面对的 noise budget 不同。把 dropout rate 纳入 training state，允许前期较强正则、后期降低优化噪声，不过 schedule revision、当前 step 与恢复位置也必须进入 checkpoint identity，不能只保存一个最终 rate。

时变 schedule 增加调参和恢复状态，已有收益又受 mean-field edge-of-chaos 假设及作者 MLP/ViT 实验约束，并未证明同一 optimum 能迁移到 LLM 预训练。激活类别、架构或 matched-budget 验证不成立时，常量 dropout 或 no-dropout 仍是更稳妥的基线。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-21648:end -->

正则强度还可以随样本而不只随训练step变化：从当前feature预测一个scalar，让较高值降低dropout、同时放宽feature的连续门控，借同一控制量协调保留信息与训练扰动。[受限decoder适配](https://arxiv.org/html/2511.04766v1#S3)采用这类耦合，但scalar只是随任务loss学习的代理，不是真实复杂度或信息量；非零gain也不会自动跳过channel计算。Dropout的可微近似、门控和辅助目标须共同验收，原正variance罚项与“鼓励多样性”的文字不齐处不能补成已证配方。冻结backbone与全量适配、短run消融与主实验须分开比较，局部OOD/噪声收益也有分项反退。控制器、全部适配/选参与独立回归均计费，代理坍缩、数值或质量费用不合时，保固定rate、独立featuregate或原decoder，不从较少可训参数和连续缩放签发省算、普遍鲁棒或最优正则。<!-- source-family:SF-2025-ARXIV-2511-04766 -->

扰动状态还可按训练episode固定，而不在每步重采：只更新当前mask选中的参数若干步，随后将本episode改动合入anchor，再重置稀疏残差与mask，下一段在新的锚点上继续。[GMixout的受限分支](https://arxiv.org/html/2510.06982v1#S3)因此把mask寿命、merge/reset、anchor身份和optimizer状态变成恢复合同，不能仅由active参数比例推断训练内存或时延。稀疏更新是否得到实际收益，取决于索引、kernel、完整anchor及动量等状态如何驻留；episode平均也不自动等于独立模型ensemble。论文把residual代入全权重EMA的印式与通常权重平均不同，局部强凸也不足推出所写省略一次项的anchor-loss下界，不能据此补完整可执行recipe或通用OOD保证。应记录mask/seed、episode边界、合并及推理权重、optimizer保留/清除策略，另验同预算的ID/OOD与恢复行为；FLOPs较少却单步更慢、显存高于LoRA的对照必须保留。全部mask/index、训练、merge/重采与独立回归均计费，少量可训练参数不等更少全系统状态。稀疏执行、数值身份或质量失配时，保普通全量训练、已验PEFT/固定mask与明确checkpoint，不用mixout名称或理论平均替真实训练和部署签字。<!-- source-family:SF-2025-ARXIV-2510-06982 -->

训练时抽取随机权重、部署时改用一份确定权重，还须把实际扰动law与所写正则分开：噪声先归一、再经子空间旋转或逐坐标替换，已经不等于原独立Gaussian采样。[QiVC的受限分支](https://arxiv.org/html/2511.05730v1#S4)提供了这种参数噪声接口，但正交性只保范数，独立正交变换作用于球面均匀噪声也不自动产生新的方向分布或所称相关性。随机将坐标换成正定值还会引入非零均值，因此部署只取参数μ不是这份扰动分布的真实均值；单次确定预测亦不提供posterior predictive uncertainty。将球面噪声按可训尺度变换得到的law，与满维Gaussian先验之间不能直接套有限diagonal-Gaussian KL，印出的参数罚项只能按启发式正则另验，不能由ELBO名称自证Bayesian推断。应共同绑定完整采样变换、mean/scale、训练正则及部署单点或采样消费者，以只归一、只替换和匹配预算的普通noise对照检验实际增量；原有限分类结果未隔离旋转因果，分组划分与校准人口也需独立确认。全部噪声/QR、额外scale状态、训练/选参与真实质量和校准回归均付费；扰动law、划分或净收益不合时，保原deterministic模型、已验Gaussian/dropout与可信holdout，不由norm保持、一个高AUC或量子类比批准精确posterior、全域鲁棒与部署可靠性。

<!-- source-family:SF-2025-ARXIV-2511-05730 -->

### 每层是否需要不同或动态的 Learning Rate

先把“这一层实际更新了多少”写清楚。对第 `l` 个 parameter group，可抽象为：

```text
Delta_theta_l(s)
= - eta_global(s)
  * m_l(s)
  * P_l(optimizer_state_s, g_l)
```

- `eta_global(s)` 是全局 warmup / peak / decay schedule。
- `m_l(s)` 是可选的 layer/group multiplier；可以固定，也可以随 step 变化。
- `P_l(...)` 是 optimizer 根据 gradient 与 moments 产生的 preconditioned update。Adam 的 coordinate-wise adaptation
  已经让不同参数获得不同 effective step，但它不等于显式的 layer-wise learning rate。

所以“每层用同一个 learning rate”通常只是指共享 `eta_global`；真实 `Delta_theta` 早已因 gradient、Adam moments、
parameter norm、weight decay 和 clipping 而不同。是否再增加 `m_l(s)`，应由 update evidence 决定，而不是看到深度
增加就默认启用。

#### 四种经常被混淆的策略

**Global schedule。** 所有 groups 共享 warmup 与 decay，最易复现，也让 update 的时间边界一致。它在标准
Pretraining recipe、架构/初始化已稳定时通常是首选。

**Optimizer adaptation。** Adam 用一阶、二阶 moments 按坐标缩放 update，主要应对 noisy、sparse 或异方差
gradient；它不会恢复在 backward path 中已经消失的信号，也不保证各层 update-to-weight ratio 合理。

**Layer-wise / parameter-group multiplier。** Fine-tuning 中可以让靠近输入的 pretrained layers 使用较小 multiplier，
让新 task head 或上层更快适应；ULMFiT 的 discriminative fine-tuning 是这类思想的早期实例。它的理由是保留可迁移
表示并减轻 catastrophic forgetting，不是“低层梯度天然更容易爆炸”。在从零 Pretraining 中，不存在脱离架构和
数据的通用“越深 learning rate 越大/越小”规律。

**Layer-wise trust ratio。** LARS/LAMB 根据 parameter norm 与候选 update norm 形成 group/tensor-level ratio，最初用于
large-batch training 的尺度失衡。LARS 在其 CNN workload 有效，但 LAMB 论文也明确指出 LARS 在 BERT 等 Attention
模型上并不一致；这正说明 layer-wise adaptation 是 optimizer/workload branch，不是普适深度修复。

另外，第 17 章的 residual scale、gate、DeepNorm，以及本章前述 `alpha(layer, step)` progressive residual warmup，
改变的是 forward contribution 与 backward path。它们即使也依赖 layer 和 step，也不能被称为 per-layer learning rate。

层级适配还可以改变哪些参数参与更新，而不只乘learning rate。一次[有限continued-pretraining对照](https://arxiv.org/html/2605.11416v1#S5)在特定中文语料与小模型上发现，训练浅半、冻结深半可优于反向分配或全参；它是固定分割的经验反例，不是“深层普遍稳定”的规律。逐层LM-head读出与把context hidden置零后的相对JS变化，只测该读取和扰动，不能直接认证参数塑性、执行功能或最优split；重复确定性评价的零方差也非训练稳健性。冻结深层仍需把梯度传回浅层，完整forward、诊断、优化和保留能力回归都付费。数据、架构或独立质量失配时，保留full训练、原分组适配与任务相关校准，不由一张层热图批准通用冻结方案。<!-- source-family:SF-2026-ARXIV-2605-11416 -->

#### 哪些情况下值得引入 `m_l(s)`

至少出现以下一种可重复证据时，才值得进入实验：

- Fine-tuning 中底层出现 collateral drift，而上层/新 head 明显欠适配。
- 新增或扩容参数的 optimizer state 从零开始，需要独立 rewarm；旧参数仍应保持小 update。
- Large-batch 下不同 parameter groups 的 update-to-weight ratio 跨多个数量级，并与收敛问题相关。
- 特定层的 gradient/update 长期被 clipping 或 precision floor 主导，且已排除数据、mask、loss reduction 和
  architecture 问题。
- Ablation 表明固定 multiplier 或 trust ratio 在 held-out quality、稳定性和 wall-clock 上优于只调 global schedule。

不应只根据 gradient norm 大小设 learning rate。若 `||g_l||` 小是因为 layer 已接近局部最优，强行放大会增加噪声；
若是因为 upstream Jacobian 已让 signal 消失，放大 optimizer step 只会放大残余噪声；若 parameter scale 本身较小，
绝对 update 小也可能已有很大的相对变化。更有意义的观测是：

```text
gradient_rms_l
update_rms_l
parameter_rms_l
update_to_weight_l = update_rms_l / (parameter_rms_l + epsilon)
clipping_fraction_l
overflow_or_underflow_l
held_out_delta by layer/group ablation
```

如果使用 AdamW 的某层长期更新偏小，先检查去耦 weight decay 之外的梯度更新项 `m_hat / (sqrt(v_hat) + eps)`。按层看 `eps / (sqrt(v_hat) + eps)` 的逐坐标分布，并与同一步实测的参数更新幅度对照，单独记录 weight decay 项的幅度，以免把衰减误认成梯度驱动的更新；梯度 RMS 偏小只是线索，不等于 epsilon 已主导分母。[一组高学习率压力试验](https://arxiv.org/html/2309.14322v1#S3.SS4)里，减小 epsilon 的分支改善了 loss，增大的分支则发散停训。要验证是不是这个原因，从同一 checkpoint（含 optimizer state）出发，固定数据顺序、学习率、精度和 weight decay，保留原 epsilon 作对照，只改 epsilon，分别验实际更新和 held-out loss；证据不足就保留原设置，不把试验值当默认值。<!-- source-family:SF-2023-ARXIV-2309-14322 -->

#### 动态逐层控制带来的新状态

让 `m_l(s)` 根据在线 gradient 或 validation signal 自动变化，会把 controller 变成训练状态：

```text
layer identity + global step
+ controller statistics / EMA / thresholds
+ multiplier history and bounds
+ optimizer moments and scheduler phase
```

这些状态必须进入 checkpoint，并在 DP/TP/PP ranks 上一致。否则 resume、reshard 或 layer renumbering 会静默改变
trajectory。Controller 还可能追逐 noisy batch、在 layers 间振荡、补偿错误 objective，或因 validation feedback delay
形成过时决策。固定 parameter groups 在证据不足、恢复/复算优先时更安全；动态策略应有 multiplier bounds、更新
cadence、holdout gate、rollback 与“退回 global schedule”的 fallback。

结论可以浓缩为：

```text
先修 gradient path / initialization / normalization
→ 再修 data, loss reduction and precision
→ 选择 global LR + warmup/decay + clipping guard
→ 检查 optimizer 与 per-layer update evidence
→ 最后才实验 fixed 或 dynamic layer multipliers
```

逐层 learning rate 是 update actuator，不是深层网络稳定性的第一性原理答案。

### Module-wise Gradient SNR 是诊断信号，不是默认学习率配方

<!-- semantic-body-binding:SF-REVEALING-MODULAR-GRADIENT-NOISE-IMBALANCE-IN-LLMS-CALIBRATING-ADAM-VIA-:start -->
全局 learning rate 与 Adam 的逐参数自适应在大多数稳定训练中足够清楚；当不同 module 的 gradient signal-to-noise ratio 长期失衡，统一 schedule 可能让高噪声模块反复消耗更新预算。此时可以把 module-wise SNR 作为是否启用 group LR multiplier 的诊断输入：先证明失衡稳定存在，再对受影响模块有界调整，并把 estimator、window、module grouping 与 optimizer state 写入 checkpoint identity。

这个 actuator 可能减少无效更新，却增加估计噪声、跨阶段漂移和更多控制状态；低 SNR 也可能是数据稀缺或目标冲突的症状，不能只靠降低 LR 掩盖。估计未校准、训练阶段快速变化或收益不显著时，回退全局 schedule 与 Adam 基线。[受限证据：arXiv:2605.05794v1]
<!-- semantic-body-binding:SF-REVEALING-MODULAR-GRADIENT-NOISE-IMBALANCE-IN-LLMS-CALIBRATING-ADAM-VIA-:end -->

### Gradient Clipping 的正确边界与顺序

Gradient clipping 通过限制 gradient norm 缓解极端 update：

```text
g <- g * min(1, max_norm / ||g||)
```

它可以避免单次异常梯度破坏训练，却也可能隐藏数据异常、数值 overflow 或不合适的 learning rate。平台应同时观测 unclipped norm、clipping frequency 和 loss behavior。

Global-norm clipping 将所有参与参数视为一个拼接向量并按同一比例缩放；per-group clipping 会改变不同 groups 的
相对方向。两者都应记录 aggregation scope、norm type、threshold 与 clipping frequency。Distributed training 中，
必须先明确 gradient 是 local、ReduceScatter shard 还是已经完成 DP reduction 的 global semantic gradient，否则
“相同 max norm”并不代表相同 update。

Mixed precision 下若 loss 被 scale，clipping 必须作用于 unscaled gradients；PyTorch AMP 官方示例也要求先
`unscale_` 再 `clip_grad_norm_`，随后才执行 optimizer step。否则 threshold 实际约束的是人为放大的 gradient。

```text
backward on scaled loss
→ aggregate / accumulate under declared semantics
→ unscale gradients
→ measure unclipped norm and non-finite state
→ clip if needed
→ optimizer step
→ scheduler step
```

Clipping 适合阻止少数异常 step 破坏 checkpoint；若长期高频触发，应降低到根因诊断，而不是继续把 threshold 调小。

固定范数阈值简单且易回退；若正常范数随训练阶段漂移，也可先用截至上一步的统计判断本步原始范数是否异常，触发时再等比例缩放当前梯度，最后用修正后的范数更新下一步的均值与方差。[ZClip v1 的算法伪码](https://arxiv.org/html/2504.02507v1#S2.SS3)将检测和写回分开：尖峰不会原样抬高后续阈值，异常步也不必完全跳过统计更新。这依赖可比的归约域、暖启和能跟踪正常漂移的统计；范数异常不必然有害，缩放梯度也不等于同幅限制 Adam 的参数步长。作者的 1B 对照中 AutoClip 也达到零观测 loss spike；最高学习率档，ZClip 与固定阈值裁剪均发散。范数归约、统计维护、阈值校准和训练回归都要计费。持续触发或恢复状态不可信时，保留已验证的固定裁剪、保守学习率和可验 checkpoint，再查根因。<!-- source-family:SF-2025-ARXIV-2504-02507 -->

根因也可能从一个很小的输入开始。未出现过的untied input embedding row可在weight decay下变得近零；若当前token只能经zero-at-origin gate/query读取历史state，这个小输入又压住历史读出，使后续多个Pre-RMSNorm在残差RMS远低于sqrt(epsilon)的floor区间反复放大反向量。有限但巨大的gradient entry平方后，就可能让FP32 global norm成为inf，clip系数归零，连正常backbone的当批梯度也被抹去。Loss正常、参数仍因旧momentum或decay移动，都不能证明本batch产生了有效fresh update。

[受限gated-model实验](https://arxiv.org/html/2611.04449v1)用embedding/backbone分组clip，并提高或重缩放范数计算精度，分别保护正常更新和触发行的恢复；只把全局范数改FP64仍可能把backbone压得极小。其成立取决于readout-at-origin、历史路径和位置，attention/BOS/conv bias等会改变链条，不是所有gated模型必失效；from-scratch gate floor也不等released checkpoint无损修复。分组改变更新几何，FP64 copy或rescaled路径均需容量/数值验收，主训练与短测实现不能互换。应分查reachable row、读出、norm和真实参数增量，保旧裁剪/更高精度与已验模型路径，不由weights在动或finite flag批准训练健康。<!-- source-family:SF-2026-ARXIV-2611-04449 -->

阈值还会改变长期平均方向，而不只限制异常单步。即使原 stochastic gradient 无偏，不对称尾部被固定 norm 阈值截断后也可能有偏；[一项局部凸优化反证](https://arxiv.org/html/2610.28107v1#S5.SS2)给出固定阈值的偏差邻域，并用有限 moment 的两点噪声构造说明，延长训练或只换确定性步长不普遍消掉它。其正面理论允许 weak-Lα 尾概率控制而同阶 moment 无限，α=2 还须保留截断 second moment 的 log 代价，不能套有限 variance 常数；所选步长/阈值又依赖局部光滑凸性、噪声与 horizon。按不同终点重开 run、每 run 用更大固定阈值，不是已经证明一个在线增长 schedule；对称噪声的特定反侧也可保正确 stationary 点。Norm/尾部诊断、参数选择及独立质量回归均付费，未知噪声、非凸或 momentum 训练不直接继承这些界；保留已验证 clipping 与保守 schedule，同时查长期触发、方向偏差与真实能力，而不把更小阈值当无代价保护。<!-- source-family:SF-2026-ARXIV-2610-28107 -->

裁剪前还可以先改变坐标间的相对幅值，而不是只将整个向量乘同一因子。一条[逐层幂形分支](https://arxiv.org/html/2510.01578v1#S3)用当前 raw norm 更新阈值 EMA，再以该 norm 与阈值的比例选择指数，对各坐标作保符号的幂变换，最后另做 hard norm projection。指数小于 1 时，小坐标可能被放大、方向也会改变；最后的径向投影只限制这份 shaped gradient，不使前面的变换成为统一 learning rate，也不使全管线处处光滑。阈值本身会随尖峰增大，逐层界还需聚合，进入 Adam 后更不能用 η 乘梯度范数代替真实参数差分。原下降推导与表中幅值的测量身份未闭，不把有限小模型质量观察当更新稳定或通用收敛证据；应同 run 保存 raw/shaped/投影后范数、阈值状态、单位及实际 Δθ。EMA、逐坐标变换、范数归约、完整训练和独立回归均付费；量纲、控制边界或质量不合时，保留原全局裁剪与已验 optimizer/schedule，不由一个较小代理幅值批准稳定更新。

<!-- source-family:SF-2025-ARXIV-2510-01578 -->

#### 从 Vector Norm 进入 Matrix Spectrum

<!-- semantic-body-binding:SF-GRADIENT-CLIPPING-BEYOND-VECTOR-NORMS-A-SPECTRAL-APPROACH-FOR-MATRIX-VAL:start -->
Global-norm clipping 假设异常主要表现为整体 update magnitude；当少数数据 outlier 只放大 weight-gradient matrix 的
几个主奇异方向时，统一缩放会同时压低大量稳定方向。Spectral clipping 保留 singular directions，只钳制超过阈值
的 leading singular values，因此把 actuator 从“整个向量”细化为“矩阵的主放大模式”。阈值与 randomized truncated
SVD 近似都成为 optimizer-side state，必须记录 cadence、rank、误差和额外 kernel cost。

它获得的是更有选择性的异常抑制，不是自动更好的收敛；低秩假设失效、谱估计滞后或矩阵很小时，分解成本和近似
误差可能超过收益。频繁触发仍要求回查数据、loss、precision 与 optimizer 根因。Global norm 在通用、低开销和
分布式聚合语义清晰时继续作为默认 guard，spectral 分支只在可观测的低秩谱异常与端到端训练证据同时成立时启用。
<!-- semantic-body-binding:SF-GRADIENT-CLIPPING-BEYOND-VECTOR-NORMS-A-SPECTRAL-APPROACH-FOR-MATRIX-VAL:end -->

## Mixed precision 为什么不是简单改 dtype

前面把梯度和状态写成实数方程，实际硬件却必须把它们编码、累加并写回。精度选择因此要沿同一条链检查：本次乘法误差是否可接受、弱梯度是否还存在、optimizer 的小更新能否跨 step 累积。省算与省存只有在到达相同目标质量的总成本下降时才兑现。

FP16、BF16 或更低精度可以减少 memory、communication bytes 并利用专用硬件，但训练需要维持数值范围和累积精度。

系统可能使用：

- 低精度参数或计算。
- 更高精度 master weights 或 optimizer states。
- FP32 accumulation。
- Dynamic loss scaling，尤其用于 FP16 underflow 风险。

所以“模型以 BF16 训练”并不能唯一确定每份状态的 dtype。Checkpoint、optimizer memory 估算和 collective bytes 都必须基于实际 precision policy。

同样，GEMM 输出是 FP32，不代表乘积一路以 FP32 累加。长内积会把反复对齐和截断的误差带到最后；单看 operand 和输出 dtype 会漏掉这个中间边界。[DeepSeek-V3 技术报告 v2 §3.3.2、§3.5.2](https://arxiv.org/html/2412.19437v2#S3.SS5.SSS2.Px1)在作者所测的 Hopper FP8 路径中，描述每组 32 个尾数乘积按最大指数对齐，组内加法和写入累加寄存器只保留 14 位有效精度。工程折中是缩短窄累加持续的长度：每 128 个内积元素将部分和转到 CUDA Core 的 FP32 寄存器，应用本组的尺度并做外层累加。它减少继续在窄路径累加的误差，却不能恢复组内已截掉的位；搬运、寄存器和 CUDA Core 指令也可能抵消部分吞吐收益。遇到新的 GPU、长内积或误差预算变化，应重新验整条数值路径和训练质量，而不是照搬两组粒度或把报告当所有 Hopper 指令的规范。<!-- source-family:SF-2024-ARXIV-2412-19437 -->

累加精度决定算式内部保留多少信息；算子之间以什么格式读写，则决定有多少数据必须穿过显存。只把矩阵乘输入改成低比特，成本较低，但激活和梯度一旦在每个算子边界恢复为高精度，受显存带宽限制的算子就仍付出原来的读写成本。[Jetfire 的 INT8 数据流](https://arxiv.org/html/2403.12422v1#S6)对所覆盖的算子，把低精度张量和按块尺度传到下一处；以 GELU 为例，在同一 kernel 内反量化为 FP32、计算，再以 INT8 写回。这里减少的是写回显存的字节，不是把非线性公式也改成低精度。量化误差、尺度搬运和转换仍有成本；若布局或算子不支持融合，高精度中间结果重新落到显存时，预期节省可能消失。判断是否值得走这条路，要同时核实际读写、训练质量和端到端 step time；只优化 GEMM、保留其他高精度路径，在 kernel 覆盖不足或质量预算紧时仍然合理。<!-- source-family:SF-2024-ARXIV-2403-12422 -->

### 原生低比特训练可以来自参数几何，而不只是额外缩放补丁

传统低精度训练常以 per-tensor scale、Hadamard rotation 或更高精度 master state 修补动态范围，这在既有架构不可改时
最合理。另一条路线先约束网络参数与激活的几何，使关键向量落在受控 hypersphere 上，再让 NVFP4 等窄格式直接承载
forward/backward 的主要数值路径。变化的不是一个 dtype 开关，而是 architecture、normalization、optimizer transform、
block scale 与硬件 kernel 的联合身份。

这种共设计减少额外变换，却锁定参数化和目标格式，并把长程误差累积、异常 layer 与 optimizer state 精度变成新的
failure mode。验收必须绑定模型规模、训练 horizon、格式、scale 粒度、optimizer、硬件和最终质量；现有 exact-v1
证据只覆盖作者公开配置，不能推出任意 Transformer 都能“原生 4-bit”。已有 BF16/FP8 recipe 在架构冻结、稳定性优先
或 kernel 未覆盖时仍是可靠 fallback。<!-- source-family:SF-2026-ARXIV-2605-06067 -->

还要把低精度 compute 暂时看不见更新，与 optimizer 写回时真正丢弃更新分开。若 trainable weight 本身是 BF16，且没有高精度 master 或误差残差，round-to-nearest 可让小于该权重半个 ULP 的 AdamW 更新写回原值；较低学习率因此未必只是更温和，也可能进一步降低有效更新率。[一项 VLA 精度审计与受限配对实验](https://arxiv.org/html/2610.31859v1)发现，配置名称、autocast 与保存的 BF16 artifact 都不足以确定 optimizer 构建时实际参数、moment 和写回路径，loss 仍下降也不排除大量权重原地不动。应同时检查实际可训练参数 dtype、是否保存可累积的 master/residual，并在受控 step 前后 probe 存储值；仅从权重分布估出的不可动比例还依赖更新幅度界、当前权重和 rounding 条件，不能直接作每步实测。保留 FP32 master/参数并低精度计算能避免这条直接写回路径，却增加状态内存并改变有效步长，原学习率须重新验，不能宣称任意任务都更好。受测成功差额随执行 horizon 缩小，低率大差额来自未充分训练的模型，moment 精度也未完全独立消融；同一 BF16 计算路径下的配对结果不授全部 framework 故障或通用倍率。更新支持、恢复或质量失配时，保已验高精度状态和匹配预算的训练/真实消费者回归；残差或随机写回是另需验收的替代，不由不报错、低 loss 或较小显存批准训练正确性。
<!-- source-family:SF-2026-ARXIV-2610-31859 -->

保留弱更新的另一条分支是改变更新几何，而不只保存舍入残差：同时维护 weight-space 的加性修正和与当前权重幅度有关的相对缩放。[受限的 additive–multiplicative 对照](https://arxiv.org/html/2607.10611v1#S4)让加性路径处理零附近与符号变化，正比例的乘性路径尝试跨过大幅权重的粗 ULP；后者单独使用仍不能离开精确零或改变符号，组合后也须再经目标格式写回，不能把理论实数步当作实际无舍入。每个分支的 moments、阈值/clip、存储与计算 dtype、scale 粒度和最终写回应共同保存；去掉 FP32 master 还新增一份乘性二阶状态，不等零状态开销。局部 scale-then-add 下降结论另需方向对齐、平滑与步长条件，并不自动覆盖随机 Adam、clipping 或分布式实现。有限 LLaMA-style 预训练中的低精质量改善付出额外更新时间，部分 FP8/FP4 存储仍通过显式 Q/DQ 模拟；相同 token budget 与更低 perplexity 都不证明原生低比特净速。全部调参、双分支状态、转换及长程/下游回归均计费；弱更新、数值范围或质量—费用资格不合时，保 FP32 master、经核 residual/随机舍入和原 optimizer，不由更少 master bits 批准稳定、无损或任意模型的默认替换。

<!-- source-family:SF-2026-ARXIV-2607-10611 -->

进一步压缩 master 与 moments 时，两类误差应分开：BF16 权重外另存按该权重 ULP 半区间归一化的 signed residual，帮助累积弱更新；momentum 则先 absmax-normalize 后做 softsign companding，variance 先 sqrt 再分组整数化，以把 bin 分辨率分配到实际状态分布。每步局部重建、普通更新、重新编码，并非改变 AdamW objective 或无损保存 FP32。[FlashOptim v1 §3–5](https://arxiv.org/html/2602.23349v1)的有限 matched-control 支持状态分布影响稳定性，但梯度精度亦不同，optimizer-step 变快不等全训吞吐，部分配置直接更慢。Residual、两个 group scales、padding 与 checkpoint 都须进账，FSDP 只通信 BF16 不使 local residual 消失；零组处理、signed 编码与极弱更新仍需验证，伪码没有给全输入保证。Activation 主导或敏感任务下节省可变小，量化/解码/融合与回归费均在；恢复身份、状态精度或质量不稳时，关闭压缩或保留 FP32 master/较高精度 moments，而非从整数位数自签训练恢复等价。<!-- source-family:SF-2026-ARXIV-2602-23349 -->

改变量化器之前，还可以在预训练目标中直接压低待量化激活的高阶幅值：对每个block最终residual输出A计算mean((|A|/(τ+ε))⁴)，再跨block平均并以λ叠加原任务loss。[TWEO的受限分支](https://arxiv.org/html/2511.23225v1)因此改变模型形成的分布，不是把现有checkpoint免费转成低比特，也不同于约束写回increment的目标半径。该soft moment对所有非零A都有梯度，固定四次幂时λ与τ通过整体比例共同缩放；它既不是超过阈值才动作的clamp，也不给所有输入统一max上界，可能同时抑制有用signal。原有限结果显示某些低精度训练/后续量化改善，但训练后BF16起点也已改变，局部PTQ仍可明显掉质，不能把收益全归无损量化。共线展开仍含输入投影，随机输入实验也不排已学权重的数据依赖，故不采用唯一根因或data-independent证明。须共同绑定目标位置/归一、λ/τ、训练数据与checkpoint、后续量化/scale和完整任务回归；全部from-scratch训练、激活驻留/reduction/反向、校准与转换费用均计入。所报autocast不等全算子/optimizer原生FP8，缺测量配置的吞吐主张不作净收益；质量或预算不合时，减弱/关闭正则，保原训练资产、逐路径高精度、旋转及BF16，不由较低激活峰值批准普遍低bit无损与生产提速。
<!-- source-family:SF-2025-ARXIV-2511-23225 -->

也可以保持原训练目标，改由网络结构控制异常值。在[受限的 FOG 对照](https://arxiv.org/html/2505.20524v1#S3)中，先冻结 Q/K RMSNorm 的增益，约束送入 FP8 点积注意力的 Q、K；再在子层变换后、加回残差前加入归一化，避免随深度叠加的残差全靠前一道约束兜底。只冻结增益时，受测配方能过初期，却在学习率衰减阶段仍然发散；加入后归一化的 FOG-opt 在该对照中收敛。这不是对所有架构判定唯一根因，而是说明早期 loss 正常并不足以批准更低精度。复核时应同时看各层 Q/K/V 的离群程度和损失，尤其是后层及衰减阶段；短程预警不能替长程收敛。证据限受测模型、训练长度和硬件，覆盖 Transformer block 的前、反向 GEMM，不代表归一化、累加或 optimizer 都用 FP8。已有 checkpoint 不宜改结构、监测异常或净训练成本不合时，仍可让敏感路径保留 BF16。
<!-- source-family:SF-2025-ARXIV-2505-20524 -->

低精度的异常值也可能在两路 FFN 相乘时放大。SwiGLU 的线性支路和门支路逐通道相乘，[一项长程 FP8 训练对照](https://arxiv.org/html/2409.12517v1#S4)观察到部分尖峰通道的两支权重相关性及范数在训练中增长，随后下投影输入变得难以量化。给线性支路乘逐通道尺度，再给下投影的对应输入轴乘逆尺度，未量化函数保持，量化误差仍要实测。尺度留在线性支路，越过 SiLU 就会改变门函数。作者单独让下投影输入保持高精度时，受测配方的发散被抑制，同时少了部分低精度收益。配对缩放、Adam 状态格式和延迟缩放要分别验证，逐通道峰值统计和重缩放也要计入成本。训练后期若出现新的尖峰或验证失配，保留已验的高精度支路。<!-- source-family:SF-2024-ARXIV-2409-12517 -->

统一旋转仍隐含一个额外假设：每次 GEMM 的异常值都沿同一方向分布。Forward、weight gradient 与 input gradient 的左右操作数不同，row-wise/column-wise outlier 也不同；沿内积维做 Hadamard 混合可能平滑一种组合，却对另一种无效。一个更细的条件分支先校准每条计算路径的异常方向，再选择旋转、将少量异常行/列抽到高精度支路、或对敏感组合保留完整 BF16，最后把低精度 residual 与高精度 correction 合并。数值 owner 拥有校准与精度选择，kernel 只执行该策略，不能为吞吐静默改变它。

选择性高精度换取更小量化误差，却增加索引、搬运、融合与校准状态；早期 pattern 稳定不保证训练全程或新架构不变。MXFP4 的受限证据来自 C4、1B～8B Llama/Instella 与 AMD CDNA4 实现，固定提取预算未做充分 sweep，不能推出任意精度、硬件或训练 horizon 都保持 BF16 质量。异常方向变化或 fused kernel 未覆盖时，回退重新校准、统一保守策略或 BF16 比坚持最低 bit-width 更合理。[操作数方向、混合支路与实现限制](https://arxiv.org/html/2604.02525v1#S5)

按GEMM方向选择旋转之后，还要重验旋转后的数值分布适合哪种量化grid。非均匀网格在spacing变大的内部bin里，若局部密度近似uniform，round-to-nearest的幅值误差会偏负；RHT把异常值能量分散后，可能让更多值进入这些bin，而不是自动消除偏差。[UFP4的受限训练分支](https://arxiv.org/html/2606.20381v1#S3)因而比较uniform E1M2/INT4-style grid与E2M1，并联合选择三条GEMM的RHT与dY随机舍入；uniform只移除这一局部几何来源，不证明所有真实分布全局无偏。输入的正交residual也不自动与GEMM输出无关，只有相应incoherence与小衰减近似成立时，才能沿路径讨论coherent信号累乘。受测长训loss更近BF16却仍有差额，format与RHTscope联合变化不能只归一项，未旋转outlier-heavy tensor仍可能偏好E2M1。参考recipe搜索、scale/packing、全部变换/三GEMM与完整能力回归均付费，SM90/100的fused量化微核不是native uniform FP4全训吞吐。格式、路径支持或净质量费用不合时，保原E2M1/逐路径高精度与BF16，不由一项SQNR或未来硬件建议批准现货支持、无损训练或净加速。

精度路径分开以后，还应逐条开启低比特 GEMM，用到达同一质量目标的总成本验收，而不是只看一步更快。固定其余训练设置，先量化 forward，再加入 activation gradient，最后加入 weight gradient，可以定位哪条路径改变 token-to-target；旋转或随机舍入也必须在同一开启矩阵中比较。[一次原生 MXFP4 预训练对照](https://arxiv.org/html/2605.09825v1)在 MI355X、Llama3.1-8B/C4 上发现 weight-gradient 路径更敏感，确定性 Hadamard 有效而受测随机策略未恢复全路径收敛，但这不证明所有模型或微调都如此。变换 kernel、额外训练 token、质量检查与更高精度保留路径都计入费用，step 吞吐收益只有超过 token 开销才可能兑现；配置未披露完整、质量未达标或异常方向变化时，保留逐路径 FP8/BF16 与重新校准，不从“原生 4-bit”推断训练更省或旋转 recipe 普适。<!-- source-family:SF-2026-ARXIV-2605-09825 -->

这里的“同一质量目标”也不能只取 token 平均 validation loss。高频、已学会的内容占据大部分评价权重时，较少曝光的事实仍可能学习得更慢；可以在不改变事实集合和数据顺序的配对训练中，另保每项事实的曝光数与独立 recall 曲线，再比较到达相同 recall 所需的曝光，而不把较低 loss 直接解释成知识获得等效。[受限 FP4 预训练对照](https://arxiv.org/html/2611.12832v1)在合成事实及其混合 web text 中观察到这个差额；用较高精度读取已训权重后仍有部分缺口，支持把训练获得与评估时量化分别定位，却不证明所有真实长尾知识都会损失。

因此 precision recipe 要同时验收目标分布上的 loss、曝光受控的稀有支持切片和实际消费者质量；按 loss 寻找参考 checkpoint 会改变训练阶段，不能冒充只改变精度的同预算对照。零均值后向噪声足以产生局部曝光成本，但完整 FP4 的有偏误差、训练历史和非线性 optimizer 不能由这一简化机制包办，增大学习率或末段升精度也不自动修复全部事实。该证据使用小模型、已见模板和软件仿真，不提供原生低比特吞吐；切片构建、全部补训与回归都计费。目标支持或净成本不合时，保留较高精度、原已验 recipe 或独立数据方案，不从 loss parity 批准等知识、固定重采样倍率或生产降本。<!-- source-family:SF-2026-ARXIV-2611-12832 -->

逐路径校准还不能把一次operator SNR提升当作完整训练的收益排序。高斯加少量outlier的合成输入，只检查指定矩阵乘相对参考的误差；它没有包含真实数据的梯度相关性、optimizer状态和长程量化切换。一份[模拟FP4对照](https://arxiv.org/html/2610.32229v1)中，局部缩放或低秩分解可改善部分算子读数，却没有按同样次序改善C4收敛，stochastic rounding甚至降低某些input-gradient SNR而仍被保留。因此应把算子误差、master-weight在量化格点间的移动和到达同一loss的步数分开测量，而不是用一个静态SNR决定全部recipe。

当主要症状是master weight反复跨量化bin，可以在optimizer step之后按量化后移动量相对高精度master移动量的比值，有界地将高比值权重吸附到当前格点；这改变的是更新后的状态，不是新增前向模型模块。该受限20B/短训练对照中，修正只在后期接近BF16所需步数，没有消除全部质量差额；量化/反量化后仍用BF16/FP32 GEMM的仿真也不提供原生FP4速度、显存或带宽证据。Hook、统计状态、额外变换与补训均计费；症状、任务或长程收敛不匹配时，保留逐路径高精度与原optimizer，不从较好的局部误差或较少补训步数批准完整训练降本。<!-- source-family:SF-2026-ARXIV-2610-32229 -->


随机舍入的零均值还须与输出规则共同解释：last iterate 与 averaged iterates 对未来误差响应不同，forward/backward 两处 rounding 的同 step、跨 step covariance 也会进入总 risk，不能将单路径结论任意相加。[受限 random-feature 分析](https://arxiv.org/html/2610.41074v1)在固定 Gaussian features、fresh Gaussian 数据、两处独立无偏舍入、无界 exponent 及稳定性/admissibility条件下说明，早晚 precision 排序可随 output rule 反转；固定宽度/时间时SR不降低期望risk，只有低精度换更宽/更久才出现总成本取舍。该线性 mantissa 计费不是硬件测量，亦非 Adam/FP8 LLM 定理；全部舍入、长程训练、averaging状态与质量/成本回归计费。相关性、范围或稳定条件失配时，保逐路径高精度、原output rule与真实token-to-target验证，不由局部无偏或SNR批准最低bit通用配方和净加速。<!-- source-family:SF-2026-ARXIV-2610-41074 -->

选择随机舍入后，还要区分哪些误差真的随effective batch平均。对共享同一份量化权重的mini-batch，若给定该权重与前向值后，各样本的后向activation/gradient舍入独立且条件零均值，则weight-gradient中逐样本乘积误差的平均方差可按1/b缩小；单个样本的input-gradient没有这次求和，不能直接继承同一界。[受限低比特SGD分析](https://arxiv.org/html/2511.00874v1#S4)使用前向activation高精度、前后向共用量化权重的路径，局部无偏目标仍是该权重下的QAT梯度，不是原完整精度网络。共享权重偏差、共同随机状态或相关样本留下不能这样平均掉的项，因此RNG/相关性、前后向格式、累加精度与权重重用范围都要进入precision policy。

这给出了以更大有效batch换较低后向精度的条件分支，却不是降一bit便固定增加两倍或四倍batch的通用配方：两个操作数同时量化还含误差乘积项，weight偏差地板也不会由增batch消失。原有限微调表有单任务反退，固定optimizer步数增batch又同时增加训练曝光，不能据此证明等token、等墙钟或edge设备净收益。梯度累积、随机数/转换、高精度master与累加、额外样本/通信和完整质量回归均付费；只有独立性、动态范围及目标质量在匹配预算下成立才采用该取舍。相关噪声、clipping、敏感任务或硬件路径不合时，保原effective batch、逐路径较高精度与已验训练recipe，不由局部无偏、较低gradient norm或名义低bit批准整网等价和训练加速。
<!-- source-family:SF-2025-ARXIV-2511-00874 -->

### Precision Policy 应沿误差传播路径分区

训练中的 operator 即使都表现为 GEMM，也不具有相同的误差容忍度。Forward activation 的误差先改变当前表示，
仍会沿后续层传播，不能只按当前张量的相对误差验收；backward 中的弱信号还要经过后续乘法、跨层传播与
optimizer accumulation，并可能在漫长训练 horizon 中累积。因而更可靠的问题不是“这个模型用几 bit”，而是：

```text
tensor / sub-expression identity
+ numerical scale and sensitivity
+ upstream quantization error
+ downstream amplification path
+ accumulation and optimizer horizon
+ batch-noise floor
-> precision / scaling / accumulation policy
```

Attention backward 提供了一个受限但有解释力的例子。若 softmax 输出为 `P`，上游梯度为 `dP`，其
score gradient 具有如下结构：

```text
dS = P * (dP - row_sum(P * dP))
```

这里的减法会抵消共同分量，`dS` 可能远小于 `P` 或 `dP`。若在产生这个微小差值之前就粗粒度量化
`dP`，量化噪声可能超过真实信号，再经 `dQ`、`dK` 路径放大。一个 sensitivity-aware policy 可以让前向
`Q/K/V/P` 使用更低精度，同时对关键的 `dP` 或 accumulation 保留较高精度，并只量化已经完成敏感
变换后的子路径。这里的长期原则是 **precision boundary 要跟随误差形成的位置**，不是任何一组固定
dtype 或 kernel 配方。

数值变换也必须与数学不变量一起验证。例如 softmax score gradient 的 row sum 为零，可以支撑某些只
改变公共分量的平滑变换；对另一 operand 做表面相似的 smoothing，若需要额外 correction，就可能重新
注入量化噪声。不能因两个输入都进入同一次矩阵乘就假设它们有对称的处理空间。

不变量还会被跨 forward/backward 的保存值破坏，而不只是当前 operand 的精度太低。高精度实现可用 forward output 与上游梯度求得 softmax backward 的公共抵消项；量化 forward output 后，这个 saved delta 未必等于 backward 当前使用的 `row_sum(P*dP_hat)`。若仍沿用旧值，即使梯度 matmul 本身可执行，也会留下非零公共残差。用当前 contraction 重算 matched delta，把抵消项与实际 `dP_hat` 绑定，恢复的是再量化之前的 zero-row-sum，而不是消除全部 FP8 误差。

该修复增加 reduction/recompute 与 kernel 融合负担，证明仍要求归一化 `P`、前后同一 `V` 及明确 rounding 条件；`dS` 后续量化可以再次留下 residual。[Delta-Matching 的原生 FP8 attention-core 实验](https://arxiv.org/html/2609.37852v1)说明小模型、短训练或较低 learning rate 可掩盖 stale-delta 累积，不证明所有 optimizer/架构都收敛。其 kernel-only 计时排除了输入量化和 autograd wrapper，须与端到端训练成本分账；不能稳定复现 contraction identity 时，成熟 BF16/FP32 backward 仍是正确回退。

<!-- source-family:SF-2026-ARXIV-2609-37852; semantic-body-binding:forward-backward-matched-softmax-delta -->

匹配前后表示之外，还要检查 scale 读取了哪些位置：若早 token 的量化 scale 来自包含未来 token 的最大值，未来可以先改变早位置的重构值，再进入原本正确的 causal attention mask；packed documents 之间也可能沿统计量串扰。[一个 microscaling 训练分支](https://arxiv.org/html/2611.03344v1#S3)以 tokenblock 共享 power-of-two exponent，让 payload 跨 contraction 方向复用，并用 document-local operand scales 缩小依赖范围，但默认仍有至多 31 个位置内的 subnormal residue，FP16 dQ accumulator 的 sequence-wide maxima 还引入跨整段依赖。Per-token/row dS 与 causal dQ 严格选项只覆盖所支持的 batched causal calls，不能把默认 packed、window 或 all-4bit backward 一并授为 exact-causal，也不能把严格选项与另一配置的 headline 速度拼成同一合同。量化 kernel 自评 loss 较低却在相同权重换严格 causal 评价后退步，说明 evaluator 的数值路径也必须冻结；单步 gradient cosine 高仍不保证长训稳定，局部 flush 与 loss 相关也不构成唯一因果。精确选项、量化、双方向状态与完整训练回归均计费，combined forward/backward/quantization call 变快不等整 step 降本，有限 1B/100B-token 对照仍有 ARC-C 反退。信息支持、kernel 覆盖或质量不闭时，保留 BF16/严格路径与独立评价，不让低 loss、较窄格式或 mask 正确自行签发训练因果性。<!-- source-family:SF-2026-ARXIV-2611-03344 -->

Kernel 吞吐只有在数值语义和目标质量得到核验后才有意义，不要求低精度轨迹与实数或全精度轨迹逐点相同。至少应同时比较 full-precision reference、
loss/gradient divergence、长 horizon 收敛、不同 sequence length、batch 与 optimizer 设置，以及端到端
step time。改变 batch 会同时改变梯度噪声和部分量化误差的平均方式，不能预设增大 batch 必然掩盖或消除误差；
较短 run 也可能来不及暴露累计偏差。单个 batch 配置或短 run 都不能证明低比特路径在更大模型或更长训练中稳定。全精度 backward 在敏感信号尚未定位、复现成本可
接受或训练失败代价很高时仍是合理旧方案；常规 mixed precision 适合已有成熟 scaling/accumulation 的
算子；sensitivity-aware 分区则用更复杂的 kernel、scale metadata 和验证矩阵换取进一步压缩。

精度继续降到 FP4 时，可先区分两种失败：权重已经用硬舍入参加前向，反传却把舍入当成恒等映射；激活则可能因少数离群值撑大 scale，让许多正常值舍成零。[一项早期 FP4 预训练对照](https://arxiv.org/html/2501.17116v1#S3)保留前向的硬舍入，只在估计权重梯度时，用带限幅的平滑代理斜率取代恒等导数。对激活则把矩阵拆成裁剪主体 `A_c` 和异常值残差 `ΔA = A − A_c`：前者走低位矩阵乘，少数残差走较高精度的稀疏补偿。精确算术下 `AW = A_cW + ΔAW`，这只解释拆分为何可行，不会消除主体、权重的量化误差，也不让代理梯度变成硬舍入的精确导数。异常值越多，收集、保存和计算残差越可能抵消费用收益。<!-- source-family:SF-2025-ARXIV-2501-17116 -->

作者用 H 系列的 FP8 Tensor Core 模拟 FP4 数值路径，观察到直接转换激活在小模型消融中不稳定；整套方案的有限预训练能够运行，但部分 loss 或下游项目仍弱于 BF16。这支持先分开测权重估计与激活表示，再判断是否能用更低精度，不是原生 FP4 吞吐证明。代理斜率过陡、残差不再稀疏或完整训练回归不能通过时，保留更稳的 FP8/BF16 数据路径。即便数值对照通过，如何组织 scale 及让硬件有效消费它们仍需单独设计。

Block-scaled low-bit training 还要求把 **scale format、scale lifecycle 与 tensor role** 一起设计。Block scale
只表示非负幅度时，可以把 signed format 中不会使用的 sign bit 改作 exponent range；这扩大可表示范围，却不会
提高重叠区间内的相对精度。局部 block scale 仍要与 tensor-level reference、amax refresh horizon、headroom、
二维 weight scaling 和 block granularity 配合，否则更宽 codebook 仍可能被过期 reference 或不一致的两个 GEMM
视图抵消。对 `dY` 采用 stochastic rounding 可以在理想随机实现中保留小梯度的期望值，但不等于 weights、
activations、scale codes 或任意 tensor 都应使用同一 rounding policy。

分组方向也决定同一份训练状态能否被前后向共用。权重可以按方块共享 scale，使两种 contraction 方向的转置不改变重构值；当异常值把整块的 scale 抬高，许多小值也会一起舍为零。[Inkling 2 Small 的受限实现](https://thinkingmachines.ai/blog/end-to-end-4-bit-training/#block-scaled-backward-passes)改用更细的 NVFP4 前向分组，后向从保存的量化权重和激活反量化，在高精度重排后随机舍入到 MXFP8。要保的是前向**已经消费的数值**在后向重编码无饱和等舍入条件下的期望值，不是找回原 BF16 数值，也不是承诺梯度逐步等价；换来的是重新分组、转换和随机状态的成本。

当这一选择使专家 GEMM 变快，瓶颈可能转到专家通信。发送给专家的激活和专家返回待合并的输出不是同一数值对象：作者对前者复用 NVFP4，而后者直接转 MXFP8 损害质量。后者可保留 BF16，也可先在发送端做分块正交变换、用 S2F6 编码，再在接收端解码聚合并做逆变换；正交变换可逆不代表中间量化无损。这一分支须把转换、缩放元数据、通信尾部和质量一起计入。同损失的训练 FLOPs 与整步墙钟仍需分开核对；当网络不是瓶颈或接收端数值校验不成立时，保留原高精度合并路径。<!-- source-family:SF-2026-TML-END-TO-END-4-BIT-TRAINING -->

Delayed scale 是跨 step 的执行状态，不是学得的模型参数；训练恢复和推理初始化必须显式记录或重建其 cache、
refresh cadence 与输入顺序。更宽的 unsigned scale 可以减少 rotation、全局重标定或高精度尾层的需求，但是否删去
这些旧保护要由 matched long-horizon trajectory 与实际硬件路径分别证明。现有
[UE5M3 FP4 预训练证据](https://arxiv.org/html/2609.02846v1)来自单一 8B、188.7B-token 轨迹且 UE5M3 GEMM
由软件 emulator 实现；原生 Blackwell 对照仍执行 E4M3，报告的吞吐变化又同时移除了 RHT、扩大 FP4 layer
coverage，并排除了 data、optimizer 与 distributed cost。因此 BF16 或成熟 native E4M3 recipe 在硬件不支持、
scale state 难以复现或稳定性证据不足时仍是正确 fallback，不能把 emulator 稳定性写成端到端加速。

<!-- semantic-body-binding:SF-2025-ARXIV-2511-05811:start -->
Scale 的数值格式还决定缩放运算应留在内积的哪一层。普通 per-group FP8 保留细粒度范围，却可能在 contraction 的每轮 partial sum 上执行浮点反量化；一种替代分支把 activation scale 分成较粗的 FP32 reference 与每组32值的 power-of-two 局部因子，把昂贵的全精度缩放尽量移到 epilogue，细粒度因子则按 kernel 所需布局保存和消费。它没有消除局部编码、读写与内环处理，也不证明这种表示对所有张量的误差更小；Hopper 上的自定义实现不能冒充原生 MX 支持。应把 scale 分解、metadata 布局、三个 GEMM 方向和完整质量—费用一起验收，不能只从较快的矩阵核批准整轮训练降本。

若再用 optimizer 的预计更新量推进 weight scale、隔一段时间重测 amax，还必须独立证明两次 refresh 之间的包络覆盖真实更新。Adam 的一阶与二阶 EMA 权重不同，不能直接借同一分布的 Jensen 不等式认定归一化更新不超过 learning rate；bias correction、weight decay、变动步长与恢复时的 moment/scale 身份都必须进入界。一个[受限 FP8 训练分支](https://arxiv.org/html/2511.05811v1#S3)的局部实验支持减少逐步 reduction 的设计方向，却不足以成立其一般预测包络保证，周期 refresh 也不会自动修复间隔内越界。分组编码、预测/重测、状态保存与完整长程质量回归均计费；边界、硬件支持或收敛不闭时，保留逐步测量、较宽 headroom 与成熟 BF16/FP8 路径，不用单条稳定曲线或局部吞吐代替安全包络。<!-- source-family:SF-2025-ARXIV-2511-05811 -->
<!-- semantic-body-binding:SF-2025-ARXIV-2511-05811:end -->

低比特误差也可能不是少数孤立 outlier，而是沿 token 方向共享的 coherent mean。直接用 block extreme 定标
简单、容易映射硬件；SVD/whitening 能分离 dominant direction，却很难进入每步训练热路径。一条较窄的结构
分解是先把 activation 或 output gradient 写成 shared mean 与 residual，再分别量化和累积：

```text
X = broadcast(mean(X)) + residual(X)
-> quantize mean and residual under separate scales
-> reconstruct GEMM from residual and cross terms
```

它通过改变 quantizer 所见 distribution 保存 long-tail variation，却新增 mean reduction、subtraction、额外
cross terms 与融合要求；microbatch/sequence composition 改变时，mean 本身也是漂移状态。Averis 的受限实验
支持这种 source-aware split 在其 FP4 training graph 中缩小数值差距，不证明 column mean 是所有层、模型与训练
阶段的 dominant error，也没有公开硬件吞吐合同。Vanilla FP4 在偏置弱时更简单，FP8/BF16 在同步成本、
实现成熟度或失败代价优先时继续成立；是否采用分解必须同时看 convergence 与 end-to-end step time。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-25966:start -->
Precision policy 还与 learning-rate schedule 和模型规模耦合，不能把“低比特训练需要更长 warmdown”写成普遍规则。一个 factorial study 在匹配训练预算下未观察到 FP16、INT8、INT6 需要不同 schedule，却在 INT4、约五千万参数以上看到从 noise-dominated 到明确 warmdown preference 的边界。长期结论不是某个阈值本身，而是 bit-width、model size、optimizer/data 和 schedule 必须共同组成训练 identity。

定位这种交互需要 matched seeds 和大规模 sweep；数据、optimizer、训练长度或更大模型变化都可能移动边界。只有在已验证 cells 才能复用高精度 schedule，越界时应回退 precision-specific local sweep 和保守高精度 recipe。作者的小模型范围不能证明 frontier-scale QAT 的最优日程。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-25966:end -->

### 低精度 block scale 必须在 forward/backward 视图间保持身份

同一矩阵在 forward 与 backward 中常以转置视图参与 GEMM。若 FP4 block partition 随存储视图重新切分，同一数值会得到不同 scale state，训练图便不再拥有一致的量化语义。二维 block scale、稳定的 scale identity 与明确 rounding rule 可以减少这种 transposition mismatch。

这类机制增加 metadata、layout 约束和 kernel 复杂度；有限训练轨迹也不能证明任意模型、optimizer 或原生硬件都稳定。正确性 gate 应成对检查两个 GEMM 视图、gradient/optimizer 误差与 loss stability，超界时回退 FP8/BF16，而不是仅凭低比特 forward 成功批准全链路训练。

<!-- source-family:SF-2026-ARXIV-2607-24953 -->

### 低比特 Training Graph：无偏不等于免费

保留高精度 master weights 最容易维持 optimizer trajectory，却让静态状态继续主导显存；直接删除 master
copy 可以降内存，但持续 rounding bias 会进入 momentum 并累积。两条实验性分支分别处理这种误差：

```text
quantized weight update
→ feed quantization residual into optimizer momentum

FP4 forward/backward
→ stochastic rounding
→ rotate and rescale backward operands
→ keep gradient estimator approximately unbiased
```

前者复用 optimizer state 承载 error feedback，新增 state semantics 与 checkpoint compatibility；后者把
rotation、microscale、re-quantization 和 hardware tile constraint 纳入 computation graph，小矩阵可能被
overhead 吞没。无偏 estimator 只约束期望误差，不自动证明有限训练 horizon、任意 optimizer 或终局质量；
BF16/FP8 在 debug、旧硬件、小矩阵或 accuracy-first 场景仍成立。低比特证据必须同时绑定 forward、
backward、optimizer state、rounding、硬件和端到端收敛，不能只报 tensor-core peak。

#### 低精度 Optimizer State 需要保持完整基底

直接把二阶 preconditioner 压到低精度，在小状态或条件数温和时能节省显存；大模型训练中，量化后的 basis 缺失会让更新方向失真。Optimizer owner 可以重参数化 preconditioner：用被更新的 basis vector 与未改变的向量共同维持完整基底，再以 BF16 存储。收益是降低状态开销并保留方向结构，代价是 basis 维护、正交误差和实现复杂度；数值漂移或 tested regime 外的谱结构会使收益失效，应回退到更高精度状态或更简单 optimizer。exact-v1 只支持论文五组实验和 Appendix C 的限制，不证明所有模型、硬件与长训练 horizon 的稳定性。<!-- source-family:SF-2026-ARXIV-2605-26327 -->

#### Optimizer State 的量化误差会沿时间累积

低比特 optimizer state 不是一次静态压缩。Adam 的一阶、二阶状态是跨 step 的 EMA；量化器每次读写都会改变下一次 update 的输入，因此同样的 tensor reconstruction error 可能产生两类不同的动态失败。

<!-- semantic-body-binding:SF-2025-SOLO:start -->
当 magnitude-like EMA 采用只表达非负值的粗粒度编码时，历史大值可能让新产生的小信号长期落在量化格以下；当 signed momentum 过粗时，误差又可能翻转或放大方向，逐步累积为 update variance。因而 state format、momentum coefficient、scale update、zero handling 与 checkpoint restore 必须共同成为 optimizer identity，而不能只报告“2-bit state”。Log quantization 与 precision-specific momentum 是一种受限修复：它用更复杂的编码、kernel 和迁移语义换取较低 state memory；作者实验不覆盖所有 optimizer、长周期训练、分布式恢复或任意数值格式。训练规模较小、稳定性优先或无法验证长 horizon 时，高精度 optimizer state 仍是 canonical baseline。
<!-- semantic-body-binding:SF-2025-SOLO:end -->

低精度充分条件还会随训练horizon改变，而且不同state不能共用一份误差预算：一个[受限Adam/Muon分析](https://arxiv.org/html/2510.21314v1#S3)分别约束weight、gradient、一阶和二阶moment，Adam的充分日程对gradient/m1相对误差为O(1/T)，对weight/m2为O(1/T²)，并有对应beta/步长条件。它假定无underflow/overflow、FP master权重、量化后其余精确算术，以及smooth、无偏/有界梯度和受控初始化；不是固定FP8可无限训练。Muon证明用exact SVD，不是近似NS kernel的全部误差，有限MLP/CIFAR也不证明LLM通信或matmul路径。精度/状态维护、几何求解与完整训练质量回归均付费；数值或horizon条件失配时，保更高精度/原optimizer与实测校准，不由充分界或mantissa随logT增长批准实用净加速。

<!-- source-family:SF-2025-ARXIV-2510-21314 -->

Momentum随后还要经过近似polar map时，量化误差应同时按重构与更新方向验收，而不只保护大数值。一个受限分支先归一当前gradient与历史momentum，再用warm-start power iteration分离主奇异分量，对U列、缩放后的右分量行及residual分别编码，并以μ-law在密集近零区分配更多精度。[MuonQ必要对照](https://arxiv.org/html/2605.11396v1#S4.SS2)支持有限模型中的state质量—内存取舍，却不保证逐元素量化只改奇异值；归一也改变跨步相对权重，loss接近不是原动力学等价。主表仍有质量损失，state压缩比不是全训练HBM或加速。分解、正交近似、scales、格式和全部校准需保存并付费；谱结构、质量或恢复失配时，保留高精度momentum、较细分组或既有AdamW，不由方向相似批准普适无损训练。<!-- source-family:SF-2026-ARXIV-2605-11396 -->

若部署权重本身只有正负两态，训练还可不保留完整浮点latent weight，而用低比特残差积累尚未实现的更新，越过阈值时翻转符号，再扣除已经实现的位移。此时量化器不只表达数值，还决定更新能否发火：网格没有阈值对应点，微小更新可能永远到不了阈值；确定性舍入也可能抹去积累，随机舍入则把剩余更新转为有限发火概率。[受限二值训练对照](https://arxiv.org/html/2610.34566v1#S5)中，对齐阈值能修复部分“低bit容量不足”的表象，但等预算饱和整数latent也可同效，不能把坐标重写当成独占优势。单步更新限幅缓解突发大量翻转，却没有消除粗网格长期方差和未诊断发散；尺度、随机流、阈值与残差均进入恢复身份。节省的是指定二值层的状态，FP embedding/head及其Adam、activation和运行时基础内存仍要计费。小模型结果不授权任意大模型持续训练或提速；长期质量、随机开销或完整内存不合时，保留较细残差网格或原浮点latent路径。<!-- source-family:SF-2026-ARXIV-2610-34566 -->

#### 量化前可以训练 Gauge，而不改写原 Objective

量化困难不仅取决于数值大小，也取决于在等价表示中选择了哪个 basis。某些成对正交变换在 full precision 下保持 Transformer 输出不变，却会因 element-wise quantization 不与 rotation 对易而产生不同误差。

训练期可以用 stop-gradient 的 outlier proxy 只更新 gauge/basis，让 LM weights 仍由原 objective 更新。这样把“改变模型学什么”与“选择更适合量化的等价表示”分开，却新增 optimizer/export state、MLP runtime transform 与 kernel compatibility。短 continued-training 的 fake-quantization 结果只支持机制可行，不证明 full pretraining、真实 low-bit kernel 或 serving 加速。

若可以从头预训练，另一个阀门不是给既有函数寻找等价坐标，而是改变高幅值激活在训练中形成的条件。让归一化只学一个全通道共享的增益，可避免它主动放大某一坐标，但不能约束其他层产生离群值；只换矩阵更新法也不能解决 embedding 路径的幅值分布。[OSP 的受限对照](https://arxiv.org/html/2506.19697v1#S3)为主体矩阵使用 Muon，保留大词表 embedding 的 Adam 更新，在 embedding 与读出侧引入可学习投影。这样既改变可学习函数和训练轨迹，也将训练时的幅值控制与导出后的 W/A/KV 量化分开。

作者的短程消融显示，单换优化器或只加一个结构改动仍可出现高峰度；长程对照支持联合配方在所测模型内降低离群和量化退化，不证明任意训练都可消除离群。峰度不是任务精度或后端支持，投影折叠、标定、各分量的位宽和实际 kernel 都要分别验收。已有 checkpoint 不能重训时，仍先考虑 PTQ 或可验证的等价坐标变换；从头训练分支也必须按未量化基线及量化后质量、运行预算独立验收。<!-- source-family:SF-2025-ARXIV-2506-19697 -->

## Activation checkpointing 移动了什么瓶颈

Backpropagation 需要 forward activations。全部保留会占据大量显存；activation checkpointing 只保存部分边界，backward 时重新计算中间 activations：

```text
less saved activation memory
<-> more recomputation FLOPs
```

它减少的不是 parameters、gradients 或 optimizer states。第 39 章 ZeRO 主要处理 model-state redundancy，两者解决不同 memory categories，可以组合。

Checkpoint 这个词在这里容易混淆：activation checkpointing 是计算图重算策略；第 35 章的 training checkpoint 是持久化恢复状态。

重算还要求重放的是同一个计算及其状态，而不是只让输出 shape 相同。若 forward 算子带有 ordered effect，把它放入重算区会在 backward 再执行一次副作用；偏好省内存不能自动批准这种重放。可以对该算子的输出强制保存，让纯计算部分继续重算，代价是更多 activation 驻留。[PyTorch 2.15 的选择性 checkpoint 修正](https://github.com/pytorch/pytorch/releases/tag/v2.15.0)给出具体边界：eager 下 PREFER_RECOMPUTE 不再覆盖这类保存要求，显式 MUST_RECOMPUTE 仍是调用者选择；compile 不支持把 forward effect 接进 backward effect-token chain 时会拒绝后者，c10d 不适用这条 eager override。这不是全部 stateful 算子都不能重算，效应身份、状态恢复与真实 backward 回归未闭时，应保守保存或保留已验执行路径。<!-- source-family:SF-2026-PYTORCH-215-W44 -->

纯计算区域内也不必为恢复一个activation重跑整个block。可以在dispatcher记录forward的operator/value tape，由autograd的实际saved-value需求确定backward要消费什么，再从已保存值或leaf沿producer closure只重放必要节点；保存一个值还可能同时消除只为它服务的一串祖先。因此“每tensor独立的bytes/重算时间收益”不是固定可加分数，应连同model state、通信buffer与temporaries的step-peak预算共同选择save set，而不是只限制activation总字节。

[TapeSAC的受限路径](https://arxiv.org/html/2611.04897v1#S3)仍要求alias、inplace value版本与replay写入隔离，collective或dispatcher不可见output需强制保存；opaque kernel须注册可见算子，否则不能靠空buffer恢复。其测试拒绝random operators与leaf mutation，不提供任意副作用的安全重放合同。Beam候选上的knapsack不等全空间Pareto最优，profile/搜索、额外copy与跨rank等待都付费；更多显存换来的step时间改善也不是同内存收益。可见性、peak模型或状态身份不成立时，保mandatory/full保存与原checkpoint路径，不能用少重算量替真实step和梯度/训练回归验收。
<!-- source-family:SF-2026-ARXIV-2611-04897 -->

保存与重算之间还可以改变**所保存张量的编码**。若 ReLU 输出含大量精确零值，可保存支持集 mask、非零值与分块位置，backward 再恢复所需操作数；ReLU² 则需保存其更新规则真正需要的未平方值，而不是任意丢弃中间状态。[结构零压缩的受限实现](https://arxiv.org/html/2610.22256v1)将变长存储放入预分配 device buffer，避免每个张量都由主机决定分配，但要求容量足够并在正确生命周期重置。这里的无损只相对于选定 storage dtype；改用 FP8 不等于相对原 BF16 无损，dense forward 也没有因此变成稀疏 GEMM。压缩、解压、mask 与 buffer 都付费，作者完整小模型训练仍有时间代价，局部 forward/backward 的显存斜率不能充当完整大模型训练降幅。零值少或容量不稳时，普通保存与 checkpoint 重算仍可能更合适。<!-- source-family:SF-2026-ARXIV-2610-22256 -->

没有结构零也可能存在编码冗余：保留 BF16 的 sign–fraction 原字节，只对较集中的 exponent 使用有界前缀码，罕见值与超出 stream 预算的尾部走原字节路径。[另一受限实现](https://arxiv.org/html/2610.22179v1)面对的是训练期反复 encode/decode，而非只压一次静态权重：weight、optimizer state 与跨 forward/backward 存活的 activation 各有重编码和 live-buffer 责任，GEMM 仍需可消费的 dense 操作数。采样 center 可以适应部分量级变化，不能消除分布漂移、padding、overflow 或 arena 碎片；局部显存 headroom 以额外单步时间换取，不是训练普遍更快。低冗余、短张量或无法验证 arena 容量时，保留 dense 保存、重算及已验证的低精度分支，不把编码无损等同无运行代价。<!-- source-family:SF-2026-ARXIV-2610-22179 -->

编码还可以有损，并与保留和重算共同选择：先将少数大幅值channel及其索引保较高精度，其余activation用低bit编码，再由实测大小与时间为各对象选择原样保存、压缩保存或backward重算。[Adacc的受限分支](https://arxiv.org/html/2508.00806v1#S3)把数值误差也带进内存取舍，却不使局部loss接近成为全训练等价；profile近似、临时buffer和跨层同时存活仍可能使预算计划OOM，backoff重规划也有代价。应保模型/算子、张量与outlier坐标、量化recipe、容量和全部profile身份，分别验梯度/最终质量、同配置step与实际峰值。编码/解码、索引/临时存储、求解重试及训练回归均付费；分布漂移、误差或容量不稳时保较高精度、mandatory保存与原checkpoint重算，不由更大可行batch或MILP标签批准数值无损、全局最优和普遍训练净速。

静态 activation checkpointing 预先决定保存边界，在线 rematerialization 则在容量压力下按 tensor 的重算成本、大小和最近使用选择 victim；一次逐出会改变后来重算与再次逐出的历史。因此“给更多 memory 应该单调更快、更可行”不能直接作为在线策略的验收假设。受控 trace 中，相邻预算可以让几乎同一批 tensor 被反复逐出的次数骤增；另一些预算改变执行历史，使当前 pinned storages 加 pending allocation 超过容量，而所有合法 victim 已为空。

这些反例来自固定 simrd runtime 的 deterministic trace，不是完整 GPU／LLM 训练实测，也不证明所有 rematerialization 都有同一病因。局部删去 score 因子消除某段切换，不等于通用 repair；重算开销、live/pinned frontier 与 eviction history 应随预算一起记录，在压力区间作有限细粒度检查，而不以两点 benchmark 或全域二分假定单调可行边界。实际 runtime 无法验证成本和容量时，保留静态保存／重算计划或更保守预算；第35章的持久恢复状态仍不由这条策略替代。[DTR 的必要机制与限制](https://arxiv.org/pdf/2609.31250) <!-- source-family:SF-2026-ARXIV-2609-31250 -->

## Scaling 不是只增加参数

到这里，训练目标、更新、精度和 activation 生命周期都已明确，才有资格问“更多预算应该给谁”。一个配置单步更便宜，可能同时需要更多 tokens 才达到目标；一个较小状态，也可能让可达质量下降。下面按容量、数据重复、压缩与部署复用共同核算，而不把某个局部省费直接换成整体收益。

第 7 章已经说明 Scaling Laws 是经验规律。Pretraining 需要同时分配：

```text
model parameters
training tokens
compute budget
data quality and mixture
```

只增大参数而训练 tokens 不足，模型可能 undertrained；只增加重复低质量 tokens，也不会获得与独立高质量数据相同的收益。Compute-optimal 分配是特定模型家族、数据和预算下的经验决策，不是永恒常数。

选择预训练底座时，还要把原数据/目标和下游适配权限放在同一张比较面上：通用基座更大、看过更多自然数据，不保证在新域直接优于较小的领域继续预训资产；冻结encoder只训练线性头，与开放encoder全量更新，也是在不同表示可塑性和预算下消费同一底座。[一项受限视觉对照](https://arxiv.org/pdf/2509.03421v1)展示了这些选择会同时改变任务质量、标注量需求、适配显存与时间，而非给出专用模型始终更好或某种预训单因果的结论。应共同保存基础checkpoint、领域继续训练的来源/目标、读出与可训练范围、标签比例、分辨率、搜索和验证选点；相同下游epoch不等预训与适配总费用相同，低label场景的相对次序也可能与全量数据不同。原预训、域适配、特征编码、head/全量训练及独立目标回归都计费，局部task或feature几何分数不替真实consumer资格。领域数据不足、更新权限或净预算不合适时，保留原通用基座、较轻读出与目标域独立验收；确需特化时再支付有界继续训练或更新，不让参数量、一个平均排名或冻结名称替生命周期选择签字。
<!-- source-family:SF-2025-ARXIV-2509-03421 -->

共享预训练再分成多个领域模型，还增加了一个预算维度：共享表示让每个分支复用已学能力，但继续训练共享模型与分别训练领域模型会争用同一份总预算。若固定模型尺寸、分成K个等预算领域，先共享训练D个tokens、每个分支再训练D′个tokens，训练账应计为D+K D′，而不是只登记一份续训。数据相近或预算较小时，保持共享更合理；领域差异足够大、剩余预算允许专门学习时，才比较分支方案。数据分区与领域归属由第27章负责，本章负责共享阶段和全部分支之间的资源分配。<!-- source-family:SF-2026-ARXIV-2603-19149 -->

不能只在“领域训练的边际收益刚高于共享训练”时立刻分支：这给出最早有利的切换点，未必给出固定预算结束时质量最好的切换点。应在声明的模型家族、领域划分和训练配方下，用有限对照估计共享与领域训练的联合质量前沿，并同时保留单模型从头训练、持续共享和较少分支的baseline。[受限训练对照](https://arxiv.org/html/2603.19149v1#S6)支持这种比较，不证明所有规模与预算都应分支；路由错误、完整专家权重驻留、重复训练与索引开销仍要计入，训练FLOPs相近也不等于端到端耗时、服务SLO或隐私保证更好。领域划分不稳定、任务跨域或小预算下分支回退时，保留共享模型而非强行专家化。

循环复用权重进一步把**独立参数容量**与**实际执行深度**拆开：相同有效 block 数下，重复一组参数可以减少权重驻留，却仍要执行多轮 block 与反向传播。固定训练 FLOPs 时，宽度和可消费 tokens 也会随之改变；因此不能只把共享后的参数量代入 dense 的参数—数据分配公式，而应在声明的循环结构、输入注入和执行预算下重新拟合质量前沿。模型 checkpoint 拥有共享关系，训练系统拥有每轮 activation、梯度和 token/FLOP 总账；服务内存下降不等于训练或推理时间下降。<!-- source-family:SF-2026-ARXIV-2604-21106 -->

[受限 iso-depth 对照](https://arxiv.org/pdf/2604.21106v1)固定二十个有效 block、使用 full BPTT，并在六档预算中比较宽度与数据分配。116 次运行得到的共享容量指数只是该实验范围的拟合，所测 dense 前沿仍占优；原文没有证明 truncated BPTT 或另一种循环连接会消除差距，也未给出匹配 wall-clock 的普遍结论。权重内存确为约束时可继续比较复用分支；知识容量或训练效率优先、循环带来较长关键路径时应保留 dense baseline。第 17/18 章解释循环执行的模型状态，本章只负责训练预算与质量前沿的判断。

### 模型压缩的 Baseline 必须绑定训练预算与可执行粒度

从大模型剪枝可以复用已有表示，直接训练较小 dense 模型则拥有更简单的 artifact 和执行路径；若二者消费的追加训练 tokens、初始化来源和数据顺序不同，只比较最终精度会把压缩机制与额外训练预算混在一起。公平比较至少要冻结 parent lineage、目标尺寸、训练 token budget、mask/granularity 与 optimizer recipe，再把质量 Gate 和硬件执行 Gate 分开。

细粒度稀疏可能在相同 token budget 下保留更多质量，却未必被目标 kernel 消费；结构化剪枝更容易产生速度收益，也可能删除更有用的容量。Training run 只证明压缩后的模型质量，runtime owner 仍需在目标硬件上证明 latency、memory 和 SLO 改善。缺少稳定 sparse kernel、训练预算无法匹配或质量回归超界时，直接训练 dense small model 仍是可验证 fallback；单一模型族和剪枝比例不能推出通用最优路径。

<!-- semantic-body-binding:SF-2026-ARXIV-2606.14150 -->

剪通道时，幅值之外也可从权重的相似关系提出一组代表，但“在相似群中居中”不等于对任务重要。可把归一化的输入权重比较成阈值图，用主特征向量的中心度选择保留者；这会优先照顾连接紧密的群。若图分成互不相连的分量，最大谱半径的分量可主导全图中心度，一条孤立却对长尾输入关键的通道会没有相应保护。[有限 VGG 剪枝比较](https://arxiv.org/html/2512.12543v1#S3)有优于幅值剪枝的切片，但换任务差距缩小，权重相似也不独证响应替代。要固定实际掩码、相邻层维度以及同预算补训，分计全对比较、存图、求谱、重建与实际 kernel 验收。相似群不稳或任务回归不合时，保有关支持的原通道、普通幅值/已验留组或小 dense，不由高中心度或结构化名称证明重要性和部署净速。<!-- source-family:SF-2025-ARXIV-2512-12543 -->

为后续剪枝做准备，也可以在尚未删除参数时改变训练目标，而不等mask产生后才恢复：逐矩阵计算权重幅值的population variance，将其加epsilon后的倒数求和、乘λ加到原任务loss；幅值更分散只降低这项惩罚，one-shot magnitude pruner仍是另一位消费者。[一条受限训练感知分支](https://arxiv.org/html/2511.14282v1#S3)用平滑`sqrt(w²+r)`定义近绝对值，原示例图却直接`abs()`且只处理可训练的ndim>1参数，两者不能继承同一原点梯度/全部平滑理论，也不证明所有实跑都用图中默认λ。全零/等幅点可有零正则梯度，整体放大权重也能增variance，因此幅值方差不是scale-invariant重要性、真实稀疏度或必然脱离退化点的保证；固定权重上的正则又是确定函数，不应凭名称另加一份独立SGD噪声。

任务loss、λ、平滑/方差/epsilon与参数组、原optimizer/weight decay和后剪mask须一起验收：更大λ/variance仍可使剪后质量下降，部分SVHN/SGD和dense切片反退，不能从总目标驻点分析推出原任务最佳或无损稀疏。所测CNN/ViT非结构化one-shot mask与无重训只是该控制轴，零权重可能仍在dense kernel里执行；主性能与Hessian另用不同epoch/batch，配方中固定-v动态步长及seg学习率冲突不拼成统一recipe。全矩阵扫描/归约和正则反传、完整训练/调λ、mask布局/真实稀疏kernel与质量回归都付费，precision/独立seedCI/调参时长和峰值内存未披保未核。幅值尺度、dense或剪后质量/净费用不合时，保原任务loss/较弱正则、已验pruner/恢复或直接小dense模型，不由倒数方差/零数批准通用防退化、理论常数和部署净速。<!-- source-family:SF-2025-ARXIV-2511-14282 -->

压缩过程也不必先永久丢弃原坐标，再只训练剩余权重。一个受限分支保留完整冻结矩阵，学习左右投影、在每次前向前物化较小的复合权重，最终仅交付这个标准小矩阵；训练中保留的原容量、投影与可选小残差，因而不同于上线执行的参数集合。[Projected Compression 的局部对照](https://arxiv.org/html/2506.22255v1)支持这种参数化选择，不证明较小空间保住全部信息，也不是在原尺寸基座上叠加 LoRA。投影重算和反传可在大 token batch 中摊薄，却仍支付完整冻结权重驻留、投影/残差状态及物化、offload 或重算成本；同训练步数不能自行签成相同总费用。早期训练与部分压缩比例会弱于硬剪恢复，训练末段 loss 更低也不代独立能力回归。预算、内存或质量失配时，保留硬剪后恢复、较保守尺寸或直接训练小 dense 模型；最终产物仍须由目标 kernel 和实际请求分别验收，而不从投影可合并推理出免费训练或普遍部署加速。<!-- source-family:SF-2025-ARXIV-2506-22255 -->

多个目标尺寸也可以共同训练同一份nested权重，而不为每个child分别完成恢复。[一条受限elastic分支](https://arxiv.org/html/2511.16664v1#S2)先以activation和逐层移除后的logit变化排序组件，再由预算条件router选择宽度/深度mask；hybrid中的Mamba组与通道约束仍须保留。每个训练样本分配到一个预算，经原始full-model teacher蒸馏更新共享权重；短context阶段平均分配，长context阶段增加大预算的采样份额，以缓解不同子网争用同一参数的压力。预算分布因而是训练人口与梯度分配，不是每个尺寸都免费获得全部tokens。

部署只对训练见过的预算按已学选择切出子网，不保证任意新预算、无损压缩或在线切换状态兼容。调整采样仍会让部分小网指标退步，追加长context阶段也同时增加训练tokens，不能把收益唯一归因某一长度；前训/顺序压缩token对照含估算，不能相除成真实墙钟节省。共享checkpoint主要省权重副本，teacher、router、optimizer、activation、各请求KV/SSM状态、切片物化和独立质量/硬件验收仍计费；不同预算不默认共用同一运行状态。质量、mask结构或净费用不合时，保独立恢复、较保守尺寸或原full模型，不由一份权重和平均成绩批准全预算恒定总内存、通用Pareto最优或服务SLO。<!-- source-family:SF-2025-ARXIV-2511-16664 -->

若目标是在一份共享权重里寻找多个可交付的子网，预算分配还可以先只给最小搜索空间，再逐步开放包含原空间的更大空间。这使小网先学共同参数，晚开的宽层或通道则继承已经训练的部分，并获得自己较少的更新机会。[GrowTAS 的受限对照](https://arxiv.org/html/2512.12296v1#S3)还可最后冻结最小空间实际消费的权重，只补较大子网的其余部分；这并非先淘汰小网、也不是各子网都得到相同的训练预算。晚开放可改善小配置却损大配置，额外补训也不是同固定总步数的对照。应分别记录候选空间、实际共享权重与统计、各阶段曝光和独立选择/最终回归；固定轮数不意味着总算量或硬件延迟一致。共同训练、规模切换、进化搜索与额外训费都计。小网、较大配置或交付预算不合时，保原均匀抽样、独立训练及按实机需求选择，不能由同一个 checkpoint 宣称全尺寸最佳。<!-- source-family:SF-2025-ARXIV-2512-12296 -->

如果新增训练数据分批到达，架构选择的时点也会改变。[GrowCLIP 的受限对照](https://arxiv.org/pdf/2308.11331v1)不是在固定语料上逐步开放同一搜索空间，而是在下一批数据到来后，基于上一阶段权重初始化超网，再重选图文双塔及共享层容量；继承部分权重不等于继承优化器状态。验收应保留固定架构续训、相同最终架构从头训练两条基线，并累计各阶段的超网训练、结构搜索和子网训练费用。论文的同分比较和追求更高分的比较给出不同成本取舍，不能把某个工作点的节省推广到任意数据到达节奏。若数据增加后原架构仍能守住质量和训练预算，固定架构续训依然合理。<!-- source-family:SF-2023-ARXIV-2308-11331 -->

多尺寸压缩还要分开 child initialization 与 teacher identity。一个 cascade 分支从 parent 剪枝后做 short-context continual distillation，再以这份 short checkpoint 初始化更小 child；当前尺寸的 long-context continuation 是独立交付分支，不成为下一尺寸的默认 parent。各尺寸仍可使用同一原始大 teacher，不能把链式初始化误写成逐代换 teacher。这样数据顺序、短/长上下文预算与 parent checkpoint 都进入 lineage，而不只登记最终模型尺寸。<!-- source-family:SF-2026-ARXIV-2601-08584 -->

受限配方证明这条交付路径可用，不证明 cascade 总 compute 优于 one-shot pruning 或从头训练；完整 parent、追加 tokens 与 FLOPs 未作匹配。Teacher 越强也不必在每个阶段越好：预训练蒸馏与后训练中观察到不同的 teacher 选择反例，不能把单项能力排名当成通用教师效用。需要按训练阶段、目标数据与预算验证 teacher/student 配对；长上下文恢复失效、父模型成本无法承担或质量回归时，保留固定 teacher、直接训练较小 dense 或更保守的压缩路径。

### Low-rank Pretraining 不能只用 Perplexity 验收

低秩参数、梯度或 optimizer state 可显著降低预训练内存，但相同 perplexity 可能对应不同的表示几何和频谱容量。验收应同时观察有效 rank、谱能量、梯度子空间、训练稳定性与 downstream transfer，判断约束是在去除冗余还是切掉后续能力所需方向。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13652 -->

几何指标仍是代理，所测低秩方法与规模也不代表 frontier pretraining。谱容量不足、迁移任务回归或优化不稳定时，应提高 rank、只压缩部分状态，或回退 full-rank training。

节省 optimizer state 还可以压缩统计的粒度，而不把整个更新限制在主子空间：用两侧低秩正交 basis 将梯度分成主块、两个单侧块与双侧余块，主块保留细粒度 moments，单侧块汇聚统计，余块保留标量统计后共同重构更新。双侧余块并未丢弃，因而这不同于只训练低秩参数；固定 rank 下状态随矩阵边长增长，也不等于全部训练内存线性增长。[Clean 的受限对照](https://arxiv.org/html/2610.04204v1)还暴露刷新成本：旧主块二阶矩不保留全部跨坐标协方差，basis 更新后的统计搬运只是近似，不能称完整 SOAP 的等价状态。Rank 太低或刷新过频均可退步，所测 C4 loss 也有略弱于 SOAP 的规模。Basis/分块统计、刷新、矩阵运算与学习率搜索全部计费；质量、数值或净墙钟不合适时保留更高 rank、部分状态压缩或原 full-rank optimizer，不用状态字节比例批准全训练加速。<!-- source-family:SF-2026-ARXIV-2610-04204 -->

QAT还可能让被低秩投影丢弃的分散修正信号变得重要，因而另一个内存折中是保留一份完整BF16 momentum，只把自适应一、二阶统计放进两侧主基的r×r坐标。在主块做Adam后，将完整动量在该主空间之外的余量取逐元素sign，以主更新的范数定尺度，再按两部分动量能量混合。这不同于为所有余块保统计，也不同于不存余动量、只回加当前gradient残差；节省的是dense二阶矩，仍要生成完整gradient、存完整momentum并刷新/搬运投影坐标。<!-- source-family:SF-2026-ARXIV-2611-08924 -->

这里的正交分解属于原momentum，逐元素sign一般不保正交，能量系数不能再解释成最终update的精确平方范数分解。[有限QAT对照](https://arxiv.org/html/2611.08924v1#S5)支持保留余方向比只用主空间更稳，却不使其等价Adam或保证任意低位质量；W2切片仍可退步。单H200的W4A4G128测量中，非embedding/head的optimizer state少约七成，完整peak只少约15%–20%，吞吐略降，不能互换成全训练显存/速度收益。完整动量、SVD/refresh、workspace与独立质量回归都计费；rank、量化误差或总预算失配时，保较高rank、部分状态压缩与原full-state optimizer，不由状态字节下降批准无损训练。

压缩optimizer state并不要求参数只能沿同一低秩子空间更新。把momentum存到正交basis的投影坐标后，可以把本步梯度在该basis之外的残差直接加回更新，而不再为残差单独积累momentum state；完整梯度仍需生成，省掉的是持久优化器状态，不是前反向计算。刷新basis也会改变压缩动量与参数轨迹的关系：一个momentum-SGD构造在阶段末修正terminal parameter以对齐virtual iterate，matrix-sign的Muon构造则刷新时将momentum归零，不能把两种刷新规则互套。

[Residual-correction的条件分析](https://arxiv.org/html/2610.19844v1)依赖smooth、有下界、无偏有界方差梯度与由既往history确定的正交basis；其stationarity结论不是Adam等价、全局最优或普遍质量保证。实际语言模型实验另加residual cap、shape相关学习率、weight decay及近似SVD，未cap可能早期不稳，不能无条件继承理想算法定理。Basis存储/刷新、正交残差、分解与调参均计费，benchmark选超参也不等untouched test或相同搜索预算；rank遗漏、刷新震荡或总费不合适时，保留更高rank、部分state压缩或成熟full-rank optimizer。<!-- source-family:SF-2026-ARXIV-2610-19844 -->

### 结构化剪枝后的恢复不能只依赖短程 Fine-tuning

对 VLA 等长链模型做 width/depth pruning，可以降低部署成本，却会同时切断中间表示和动作生成所依赖的层间契约。一个受限恢复分支在剪枝前缓存 teacher hidden states，剪枝后以离线 representation matching 修复 student，再进入任务 fine-tuning；这样减少在线 rollout/data 依赖，但 recovery objective、移除轴与目标 kernel 必须共同版本化。<!-- source-family:SF-2026-ARXIV-2609-19579 -->

离线 hidden-state 对齐不证明行为等价，也可能把 teacher 的偏差和过度拟合一起蒸馏。width 与 depth removal 会产生不同失效形态，最终 promotion 仍需任务回归、目标硬件执行和真机 release gate。现有证据限 CogACT/LIBERO 与一套 6DoF 真机；对齐失效、任务回归或执行路径不兼容时，应回退更保守剪枝、保留关键层或未剪枝 checkpoint。

### 数据受限的 Scaling 必须把 Unique Data 与 Repetition 分账

<!-- semantic-body-binding:SF-SPARSE-REPEATED-TRAINING:start -->
经典 compute-optimal 分配隐含一个近似前提：新增训练 tokens 仍带来足够的新信息。语料受限后，同一批 unique tokens 会被重复消费；此时把训练 token 总量继续当作独立数据，会把记忆化收益、数据饱和与模型容量混成一个轴。更完整的实验身份应同时冻结 unique-token volume、repetition count、effective parameters、sparsity、数据质量和 optimizer/schedule，再比较同一预算下增加模型、增加重复轮次或改变稀疏度的边际收益。

这条分支把“稀疏模型能容纳更多参数”与“重复数据还能提供多少新信号”放进同一 data-saturation boundary。它能避免直接套用 dense Chinchilla 分配或把理论 FLOPs 节省解释成真实硬件收益，却增加 scaling-law 拟合、语料多样性估计和跨配置 sweep 成本。拟合范围之外、token 质量改变、optimizer 或稀疏 kernel 改变时，原最优点必须重新校准；unique data 充足、重复率低或稀疏执行没有硬件支持时，普通 dense scaling 与单次语料遍历仍是更清楚的基线。现有 exact-v1 证据只覆盖论文披露的模型尺度、语料、稀疏过程和 compute regime，不证明 frontier-scale mixture 或生产硬件效率。
<!-- semantic-body-binding:SF-SPARSE-REPEATED-TRAINING:end -->

跨规模比较重复率，还要先问 **固定的是总训练 token 数，还是每参数的训练 token 数**。固定总量 `D` 时，增加参数不会带来更多训练 token，较早出现重复收益饱和是合理分支；按固定 `D/P` 扩大参数量 `P` 时，训练流也随之增大，两种约束不能共用一条重复率曲线。[一组受限预训练对照](https://arxiv.org/pdf/2608.14071v1)在固定 `D` 的切片观察到较大模型偏好较少重复，在固定 `D/P` 的切片则观察到较弱的相反趋势。主实验在每一规模内让重复域 token 替换非重复 web token；若问题改为「在相同域占比下，重复能否替代独特域材料」，则应固定 web 量，把域内重复和独特 token 对换，分别检查域内与域外留出 loss。数学域和 Wiki 的敏感度不同，不能从同一阈值推得任意域可安全重复。小模型按相同 `D/P` 的 sweep 可以提供候选起点，但该论文只比较有限规模、单目标域加 web 与离散重复网格；模型或混合改变后仍要复验目标尺度与域外代价，不能把拟合最小点写成前沿训练配额。<!-- source-family:SF-2026-ARXIV-2608-14071 -->

数据受限后，还要把超参数迁移与 ensemble 成员数放入同一次预算选择。保持原 learning rate、weight decay 只放大参数或 epochs，可能让较多计算落在未调好的 regime；把多个模型当作同样总参数的一个大模型，也会混淆过拟合与概率平均的作用。[一项受限 scaling 对照](https://arxiv.org/html/2610.37842v1#S4)先以小规模网格定位各 unique-data、模型大小和 epoch 配置的超参数，再拟合迁移规则，并将独立成员数作为另一资源坐标；它补充已有 repetition/sparsity 分账，不把任何经验幂律升格为通用定理。

成员在这里是输出概率的 ensemble，不是权重合并；独立 seed 的 deep ensemble 与同一路径的 snapshot 也不同，校准集还要选择子集及权重。其 `6UNRM` 只是训练计算估价，不含校准搜索、保存和多成员 serving；论文的 `N` 也排除了 input/value embeddings，不能当完整参数量。有限 FineWeb、单架构与 Muon/AdamW 配方的外推中，只迁移超参数仍会在更高预算出现 loss 反涨，因而不能由一项调参宣称单调 scaling。额外训练、校准、存储及部署都需进入生命周期预算；数据充足、只容许单模型推理或外推失配时，保留已调的单成员、较小重复量与局部 sweep，而不是只按训练 FLOPs 决定 ensemble 规模。<!-- source-family:SF-2026-ARXIV-2610-37842 -->

Pretraining loss 曲线还不能直接解释具体能力。某些能力只在合适 prompting、post-training 或 Evaluation 中显现；另一些平均 loss 改进可能集中在高频简单 tokens。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-06888:start -->
数据受限的预训练会反复消费同一 token，普通 scaling law 因而不再只由总 token 数决定。Masked-input regularization 把重复样本的一部分输入随机遮蔽，以降低记忆化并改变 compute/data 最优点；证据只覆盖作者固定 architecture、optimizer、至多 1.4B 参数和 400M unique tokens，不能外推为任意重复率下的通用最优策略。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-06888:end -->

### Scaling-law Pilot 也是有预算的实验调度

预先跑固定网格再拟合 scaling law，在候选规模少、单次实验便宜且目标区间接近观测区间时最透明。实验成本随规模快速增长后，pilot 本身已经是一项预算分配：不同 run 成本不同，对高成本 target region 的外推信息量也不同。

<!-- semantic-body-binding:SF-2026-ARXIV-2604-22753:start -->
一种条件分支把待跑配置、成本、当前拟合后验与目标区域写成 versioned experiment state，在剩余预算内比较候选对目标区的预期信息增益，并按实验成本折减后选择下一项，再用新结果更新选择策略；不能只选绝对不确定性降幅最大的 run。Scheduler 只拥有实验 proposal；训练结果、拟合模型和独立 holdout 共同决定 scaling-law artifact 是否可用。它能把预算集中到单位成本信息量较高的 runs，却依赖不确定性校准、候选池与成本 proxy，且一次或近视选择可能错过更好的组合。后验不可信、目标区改变或需要审计可比性时应回退预定义 grid。作者只在其 scaling-law tasks 与 mixture approximation 下展示效果，不证明可安全规划任意大模型训练。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-22753:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-21486:start -->
超参数从小规模向大规模迁移，不能只看一次最优值是否接近。更完整的 transfer contract 同时检查 scaling-law fit、
对 extrapolation error 的鲁棒性，以及所选 parameterization 在极限尺度留下的 loss penalty；weight decay、训练长度
和 compute-optimal allocation 也要作为联合变量。它增加多尺度 probe 与拟合成本，且仍依赖作者的模型族和实验
范围。拟合不稳或目标规模越出观测区间时，应回退目标尺度小网格、保守 schedule 和在线 canary，而不是把一条
经验缩放规则永久固化。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-21486:end -->

#### Probe 饱和后，Fragility 只能补充诊断

线性 probe accuracy 在训练早期饱和，不代表表示停止演进；它可能只是分类边界已经可分，却没有反映 margin 与冗余继续变化。可以逐层注入 activation noise，测量 probe accuracy 崩溃的临界点，把 fragility 作为补充 sensor。跨层比较必须按各层 activation RMS 归一化，否则幅值差会伪装成鲁棒性；同层随训练比较则可保留 raw threshold。

噪声诊断增加 forward 成本，也依赖 probe、noise family 和阈值选择；更稳不等于下游能力更强。它只拥有训练过程的诊断权，不能单独提交 checkpoint 质量，必须与原 probe、迁移任务和最终 Evaluation 共存。现有证据限作者模型和训练轨迹，不提供跨架构的统一阈值。
<!-- source-family:SF-2026-ARXIV-2606-11375 -->

### Training Budget 与 Test-time Compute 必须放进同一生命周期目标

传统 early stopping 只观察 validation curve，并隐含假设部署时每个请求只产生一个答案。这个旧方案在
single-pass latency 严格、部署量大或没有可靠 verifier 时最清楚。若部署允许对同一问题采样多个候选并搜索或
验证，模型 checkpoint 与 test-time budget 就共同决定任务质量：较早停止训练可能以更高的每请求推理成本
补回部分差距。

```text
choose checkpoint c and test-time budget K
to satisfy quality and latency constraints
while minimizing
training_compute(c) + deployment_volume * inference_compute(c, K)
```

这不是“少训练一定更省”。Learning-curve 与 `K`-quality curve 都是估计；Pass@K 只说明候选集合覆盖，
不等于 selector 能稳定产出一个正确答案。Verifier、并行 sampling capacity、output length、tail latency、
refresh frequency 和 deployment volume 变化后，原先的 break-even 会移动。高流量长期服务通常会把节省的
一次性训练 FLOPs 重新付给推理；低频专用模型、训练极贵且可并行验证的任务则可能采用另一 operating point。

TTC-aware early-stopping 的预印本在有限模型、checkpoint 和代码/数学 benchmark 上展示了联合选择的可行性；
它没有证明其 curve family 能外推到更大模型或开放任务。长期结论是：**early-stop decision 必须携带预期部署
workload，而不是只携带 validation loss；上线后也要用实际 query volume、K、quality 与 SLO 重算生命周期账本。**

预算账之外，还要检查扩大训练是否改变了实际学习动态，以及交付模型要适应哪一种分布。下面两个分支分别把 optimizer–activation 耦合和部署偏移接回质量验收，再进入下一大节的稳定性诊断；它们不是从某条 scaling law 自动导出的新配方。

### Activation Sparsity 可能来自 Optimizer–Activation Coupling

把激活稀疏视作架构或数据的静态性质，会忽略初始化阶段的方向性更新。正偏激活配合标准 loss 时，权重可能出现系统性 negative drift，逐步把更多 unit 推入非激活区，并在少数剩余路径形成 spike。

这条解释要求联合观察 activation distribution、weight drift、gradient 与 optimizer state；它不是“负漂移总是有害”或默认正则收益。初始化、activation、normalization 或 objective 改变后机制可能消失；证据不匹配时回到常规稳定性诊断，而不是机械修正权重符号。

它相对只看 loss/gradient norm 的收益，是把异常进一步定位为可检查的 optimizer–activation coupling，从而决定应调整初始化、激活、归一化还是更新规则；代价是额外采集分层 activation/weight/optimizer 统计，并引入可能干扰训练的诊断或 actuator。现有 exact-v1 只覆盖其形式化例子与披露的 architecture、initialization、activation 和 optimizer 实验，不证明其他组合存在同方向漂移，也不提供通用在线控制器。

<!-- source-family:SF-2026-ARXIV-2605-17659 -->

### Regularization 必须匹配 Deployment Shift 的方向

不知道部署偏移方向时，均匀分散的正则化是合理 baseline，因为它不押注某一脆弱轴；如果 shift direction 已被可靠观测，matched penalty 才能把容量集中到真正变化的子空间。Training run identity 因而要绑定 shift hypothesis、penalty axis、estimator revision 与 held-out shift set，不能只记录一个正则系数。

定向约束可能降低 residual error，却会在轴选错时制造新的 residual floor，并增加估计与调参成本；未知或快速变化的分布应回退 even-spread baseline。arXiv:2605.22800v1 的理论和深网实验只支持论文假设与受测设置，不构成所有架构和真实部署偏移下的普遍定理。

<!-- source-family:SF-2026-ARXIV-2605-22800 -->

## 训练稳定性是多层系统问题

Loss spike 或 NaN 可能来自：

- 异常或极长 data batch。
- Learning rate、initialization 或 optimizer 配置。
- Low-precision overflow/underflow。
- Collective、硬件或 silent data corruption。

- 恢复 checkpoint 后状态不一致。
- 不同 ranks 读取到不同 batch 或参数。

因此监控不能只有平均 loss。至少应关联：

- Per-domain loss、token throughput 和 data source。
- Learning rate、gradient norm、clipping 与 overflow。
- GPU memory、step time、straggler 与 collective time。
- Skipped steps、retries、hardware errors。
- Checkpoint save/restore validation。

训练平台的价值，是把模型信号、数据身份与系统信号放在同一条 timeline 上。

诊断阈值也依赖实际更新规则。普通梯度下降在同一局部二次模型里的曲率检查不能直接套给先做扰动、再求梯度的 SAM。[一项单步分析](https://arxiv.org/pdf/2309.12488v1#page=3)假设当前梯度非零、局部 Hessian 半正定，且同一二次模型覆盖相关点：在梯度的每个曲率方向，扰动会额外放大用于更新的分量，放大量随该方向的曲率和扰动半径增大、随当前梯度范数增大而减小。因此即使学习率和最大曲率相同，两步的下降余量也可能不同；梯度恰好对齐主方向时，才可把相应界读成精确的局部符号分界。记录这些量时应绑定批次、学习率与额外梯度求值；局部非降不等于整次训练发散，也不能据此规定随机 SAM、AdamW 或生产作业的停训阈值。<!-- source-family:SF-2023-ARXIV-2309-12488 -->

这条时间线也要区分**压力下的稳定性**与**正常日程下的收敛**。[OLMo 2 v1 §3.2、Fig. 4](https://arxiv.org/html/2501.00656v1#S3.SS2)主要通过缩短 warmup 让异常较早出现；更换初始化后，受测的梯度范数尖峰分数从 0.40 降到 0.03，但作者同时报告收敛略慢。峰值减少不等于在相同预算下更快达到目标损失，后者应按计划使用的训练日程另验。若同时改动多个环节，还应保留基线、单项和联合对照：[§3.3.2、Fig. 7](https://arxiv.org/html/2501.00656v1#S3.SS3)在 Attention 和 MLP 分支写回 residual stream 前做归一化，并对 Q/K 做 RMSNorm；两个改动单用都没有取得理想效果，联合时尖峰分数才在该对照中从 0.108 降到 0.069。两组数来自不同实验，不能合算收益，也不能把尖峰分数当通用停训阈值。<!-- source-family:SF-2025-ARXIV-2501-00656 -->

即使已经压小残差支路写回，浅层梯度仍可能出现尖峰：在 [Spike No More 的受限 Pre-LN 对照](https://arxiv.org/html/2312.16903v1#S3)里，固定深度相关的残差初始化之后，浅层 LayerNorm 的输入尺度过小仍会放大反向梯度。保持前向不变、只衰减传回 embedding 参数的梯度，和先改变 embedding 输出、再交给浅层 LayerNorm，是两种不同的干预。排查时应同时对齐各层的残差写回幅度、归一化输入尺度与梯度，再固定训练日程分别改一项。原实验中，低学习率下有未改 embedding 的小模型困惑度反而更低；因此尖峰变少只说明稳定性的一面，不能替代同预算下的收敛与任务回归。<!-- source-family:SF-2023-ARXIV-2312-16903 -->

### 激活方向可以帮助定位异常，但不能单独控制 Optimizer

loss 和 gradient norm 能提示异常，却不能单独定位是哪一层的输入出了问题。要进一步定位，不妨加一个只观察、不控制的传感器：比较异常前后同一层的激活幅值与方向，再结合未受影响的层和正常训练作对照。只有独立验证了预警的提前量、误报率和干预效果，才有依据考虑让读数参与控制；否则它只帮助排查。

激活的幅值之外，还可记录它相对权重主方向的分布：对固定投影的每个row输入`h`，计算它与该权重主左奇异向量`u1`的cosine，并保留同一batch的signed分布，而不是只报一个norm。[这条受限方向诊断](https://arxiv.org/html/2510.04202v1#S3)的测量身份还包括层/token人口、权重布局、snapshot和方向估计：`u1`可整体翻号，跨step须固定朝向或比较对全局翻号不变的单侧质量；谱gap小或重根会使主方向旋转，近零输入也须有明确规则。多数同号只说明落在同一半空间，不等表示已近共线；即使完全对齐，有限ReLU反例仍可在下一步降低谱norm，不能把读数当必炸定理。原两个诱发故障中先按异常norm选层再回看方向，尚非预注册的跨层误报率、统一提前量或干预恢复试验；应与loss/gradient、幅值和正常run同看，另验报警及控制动作。保存activation、power iteration/SVD、跨分片通信、谱误差与阈值校准均付费，离线估计不等零负担。方向身份、正常人口或阈值未校准时保原监控、稳定checkpoint与独立数值对照，不让单侧分布自行取得停训或改learning rate权限。<!-- source-family:SF-2025-ARXIV-2510-04202 -->

### 瞬态放大不能只由渐近谱稳定判断

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23476:start -->
只看 update operator 的 eigenvalues 会漏掉 non-normal matrix 在有限步内的 transient amplification：即使渐近
谱稳定，非正交 eigenvectors 仍可能先放大扰动。Eigenvector conditioning 或 pseudospectrum 因而可作为训练
sensor，帮助区分“最终会收敛”和“中途已越出数值/质量边界”；它们不拥有学习率或 checkpoint commit。诊断需要
昂贵矩阵估计且 basis 可能不稳，论文也只给理论构造与小型 two-layer 数值实验，不证明大型 Transformer 收敛或
墙钟收益。成本或稳定性不满足时，应回退 matched update norm、SVD、loss trajectory 与 optimizer baseline。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23476:end -->

相邻 residual-layer states 也可提供局部 operator proposal：对同输入的 X/Y snapshots 采用同一 X-based whitening、拟合 DMD 并过滤高 residual modes，再以 near-unit spectral mass 与 eigenvector conditioning 提出训练风险。该 mass 是所选 rank/阈值下的比例，不是 spectral radius 或校准后的发散概率；同一个局部 operator 还可进入训练 loss，以 unstable penalty 和 near-unit soft target 共同 shaping，而非直接改 optimizer 的矩阵 sign。[RKSP/KSS v1](https://arxiv.org/html/2602.22988v1)在有限 No-Norm、高 LR 和约等额外开销的干预对照中支持这个条件分支，norm sweep 的高 AUC 不保证每种 normalizer 内或新 recipe 都同样可识别，7B forward 统计也不是7B训练获益。Whitening/低秩谱分解、抽层、额外forward/梯度与阈值校准有费用，正常 Pre-LN/RMS 可在高谱量下仍稳定；局部拟合不可靠、non-normal瞬态遗漏或现有配方已稳时，保留 normalization、clipping 与 held-out 回归，不由风险排名自动取得停训/调参权。<!-- source-family:SF-2026-ARXIV-2602-22988 -->

### Regularizer 的作用要沿 Backward Transport 判断

相同 forward penalty 经 output head、tied embedding、MoE router、reduction 与 optimizer 传播后，可能形成完全不同的真实参数更新。选择 z-loss 或其他 regularizer 时，应记录 loss coefficient 只是起点，再检查各 owner 的 gradient transport、scale、clip 与 update ratio；forward loss 变小不能单独证明训练稳定。<!-- source-family:SF-2026-ARXIV-2609-16179 -->

逐路径诊断增加 instrumentation 和调参成本，小模型/低 coefficient 的结果也不构成通用保证。梯度路径无法可靠解释时，应回退已验证的 normalization、clipping 与 conservative coefficient，并由 MoE 章节单独负责 router-specific 更新。

### 稳定训练从经验 Trick 走向显式几何与预算控制

当激活尺度和更新方向只靠 clipping、normalization 等经验规则约束时，训练稳定性往往表现为“换一组超参数就失效”。更可解释的分支是把 activation scale 与 update geometry 写成显式 manifold constraint，使允许的参数移动、数值范围和恢复条件都能被测量。它以额外投影、约束计算和可能受限的可达解空间，换取更清楚的稳定边界；约束与真实 loss geometry 不匹配时必须回退到未约束优化并重新校准，而不是把低 loss 当作约束正确的证明。

同一 optimizer 与同一精度覆盖所有参数块，配置简单、状态迁移清楚，在显存充足或各层梯度统计相近时仍是合理配方。约束变化来自大模型 optimizer state 的显存成本，以及不同 block 在方向稳定性、尺度各向异性、动量需求和量化敏感度上的差异：昂贵状态并不一定要平均分配。一个可选分支是先在 warmup 中稀疏采样各 block 的 gradient stream，把统计量转换为候选配置的 mismatch risk，再在 memory 与 per-step time budget 下求解 block-wise 配置，例如决定哪些 block 保留 momentum、较高精度或更昂贵的 optimizer state。

这里改变的是 **optimizer state 的逐块资源分配**，不是把 optimizer、learning rate 与 regularization 做一般性的 trial-budget 搜索。它能在给定预算下把昂贵状态留给风险更高的 block，却引入 warmup 代表性、risk model 失配、求解开销、phase drift 与在线重分配时的 state inheritance 问题。`arXiv:2605.04711v1` 只在其 vision、language 与 diffusion workloads 中支持这种 memory–quality trade-off，不证明任意长程 LLM 训练都能保持质量；梯度统计不稳定、预算宽松或重配置证据不足时，全局一致且已验证的 optimizer recipe 仍是更稳妥的回退。

### Weight Decay 通过全局参数交互改变 Sharpening

把 weight decay 理解成每个参数独立的局部摩擦，便于解释正则化，却不足以说明深网接近 edge-of-stability 时的曲率演化。更新所有参数的收缩会改变层间尺度与组合函数，进而通过全局交互影响 progressive sharpening；因此“加入 decay 后更稳定”不能只归因于单点 gradient 变小。

这条机制要求把 decay、learning rate、normalization、architecture、loss curvature 与参数范数一起做 matched run。它能解释特定设置中的稳定性变化，却不证明 weight decay 对所有模型都提高稳定性；强 decay 还可能损害拟合或改变最终 function。架构、数据或 optimizer 不匹配时，应回退经验证的原 schedule，并用 loss spike、谱/曲率、update ratio 与下游质量共同判断。

<a id="weight-decay-bf16-stability"></a>

数值精度还会改变同一 decay 配方的可用区间，这与仅看曲率或把它当成验证正则不同。[一组固定学习率的受限对照](https://arxiv.org/html/2310.04415v1#S4.SS2)在 GPT-2 124M、OpenWebText、上下文 1,024 的设置下，以 `0.001` 学习率去掉 decay，三次 BF16 混合精度训练均在后期发散，FP32 对照稳定。把 BF16 学习率降到 `0.0006` 可避开发散，但训练 loss 较差；在原学习率加 decay 是该设置的另一条稳定路径。这没有隔离出尾数精度就是发散原因，也不表明加 decay 改善验证质量。排查时应固定数据顺序、上下文与更新路径，分别比较精度、学习率和 decay，单列训练发散、训练与验证 loss，并计入重跑或提高精度的成本；目标配方没有复验前沿用已验证设置。<!-- source-family:SF-2023-ARXIV-2310-04415 -->

收缩规则本身也可按坐标幅值改变，而不裁剪loss gradient。以Huber正则替代解耦L2时，导数为`clip(theta,−δ,δ)`；一条分支在旧参数上显式减去`αλ clip(theta,−δ,δ)`，另一条则先做Adam步得到`y`，再作Huber prox：`|y|≤(1+αλ)δ`时返回`y/(1+αλ)`，否则返回`y−αλδ sign(y)`。[受限Huber-decay设计](https://arxiv.org/html/2511.14721v1#S3)必须保留这两种次序，不能选其一倒签原实验实际配置。它让大权重的decay位移有界，较同λ的L2反而收得更弱；固定正δ在近原点仍平滑，不自然产生exact zero，δ=0也不是L1而是无这项正则。原moment/gradient、decay与参数组由不同消费者负责，有界正则不能替代gradient clipping。

固定非负阈值与合适prox步长时，单独这一步可保非扩张且decay位移不超过`αλδ`，不等含Adam、自适应δ整算法非扩张或loss spike免疫；每tensor meanabs/EMA更新阈值后也不能继承固定δ的整体map结论。应共同保存Euler-vprox、阈值统计/刷新、λ/α、moment、参数组与原训练预算。有限GPT774M下游/step-loss只作者条件关联：均分差为约2.50pp，100K-v200K steps非墙钟2倍，部分baseline印均分又与算术均值不齐；实际分支/阈值与各baseline预算未绑时不采用因果净收益。全tensor归约、EMA标量/分片统计、optimizer states、全部训练/调参与独立质量回归都付费，直方图不授稀疏layout/kernel或20–30% HBM节省。正则目标、数值或总费失配时，保已调AdamW/原decay、独立clipping和可核训练配置，不由Huber名称批准梯度outlier鲁棒、通用norm界、免费稀疏与端到端净速。<!-- source-family:SF-2025-ARXIV-2511-14721 -->

训练后的 decay 还可能改变表示的可读性，而不同时抹去已经学会的计算。固定配方在质量和恢复稳定时仍合理；若需要用线性 reader 做诊断或下游接入，却发现 probe 退化，应先区分信息被丢弃、非线性重编码和任务行为改变。一个受限分支从同一已泛化 checkpoint 继续训练，仅改变 decay，再联合比较任务行为、线性与非线性 reader、参数范数和更新方向。这把 schedule 的目标从“继续提高任务分数”扩展为有条件的表示可读性取舍，而不是看到 probe 降低就补数据或宣布遗忘。<!-- source-family:SF-2026-ARXIV-2604-07380 -->

这种比较增加 reader 与多配方训练成本，也可能牺牲任务质量。[受控的小模型实验](https://arxiv.org/html/2604.07380v1)观察到，降低后期 decay 可以恢复部分线性读出而任务准确率变化较小，但并非严格等价；它不支持大模型通用的“先高后低”配方，也没有证明梯度与 decay 的对齐导致泛化。局部低曲率扰动与移除整个参数投影不是同幅操作，同维数随机对照也不自动匹配移除范数，不能据此把平坦方向判为无功能或唯一因果轴。只有目标任务与独立 reader 的实际收益均可复现时才考虑调整，其他情况保留经过验证的 decay schedule。

Adam 的两个动量时间尺度同样不能被当作彼此独立的经验旋钮。跨模型与任务的扫描观察到，spiky/non-spiky 区域近似由 `1-β₂ = C(1-β₁)` 分隔；简单二次 loss 给出的斜率关系并不匹配，而 superquadratic effective loss 能复现接近线性的 phase boundary。这提供的是诊断坐标：训练 owner 应联合记录 `β₁/β₂`、effective curvature、学习率、normalization、precision 与 spike onset，并用小规模 sweep 找可复现的稳定区域。边界系数随架构和任务改变，作者实验也不证明该直线是通用定律；发现几何失配时仍应回退成熟 recipe、降低 step size、加强 clipping 或重新检查数据/数值异常。

<!-- source-family:arxiv:2609.18314v1 -->

<!-- source-family:SF-2026-ARXIV-2605.16622 -->

<!-- source-family:SF-DEMYSTIFYING-MANIFOLD-CONSTRAINTS-IN-LLM-PRE-TRAINING -->
<!-- source-family:SF-BUDGET-AWARE-AUTO-OPTIMIZER-CONFIGURATOR -->

在 optimizer 更新外再套 kinetic map 时，也要分开连续类比与真正的离散速度：较大 momentum 对应较小 step multiplier，并不自动保证稳定。在一维 quadratic 方向、固定 preconditioner 与指定平滑径向 map 的受限分析中，超过原 edge 后可出现二周期轨道；它是否局部稳定取决于速度相对 momentum 的 elasticity，而不只看乘子小。速度随 momentum 反向下降的分支可使该轨道失稳，对应凸动能、单调速度的 map 则有另一局部稳定区；这些结论既不保证全局落到轨道，也不保证任务 loss 更低。全局 map 还会连带减慢低曲率方向，per-tensor 分配改变耦合与额外归约费用，不能当无语义影响的 kernel 选择。

跨过 edge 后暂未出现 loss spike，也不证明新配方已安全：早期收缩可留下延迟失稳的记忆，噪声又可能抹去它，真实网络快速变化的 curvature 未必服从固定方向近似。[必要的理论与受控反侧](https://arxiv.org/html/2610.27321v1#S7)还显示，部分 kinetic 收益在匹配 effective learning rate 后减弱，小 GPT 的最佳质量与稳定范围未超出 tuned AdamW/clipping；剩余差异未被有限 seeds 分辨，不等证明完全等价。因此 map source、block、scale、moment 状态、warmup 和实际 step multiplier 应共同记录，并支付额外归约、调参与曲率诊断成本。理论条件、质量或净费不稳时，回成熟 AdamW/Muon、普通 clipping 与较保守 schedule，不由物理名称、更高名义步长或短时无 spike 批准通用加速与收敛。<!-- source-family:SF-2026-ARXIV-2610-27321 -->

### Architecture Warm-up 只能作为受测曲率压力的 Actuator

固定深度配合 learning-rate warm-up，状态简单且容易恢复，在曲率随训练平稳变化时仍是默认路径；但深度本身也会使预条件后的最大曲率突然上升，此时统一降低 learning rate 会让所有方向一起变慢。一个条件分支用 warm-started power iteration 估计最大 preconditioned Hessian eigenvalue，再逐步启用更深的网络，使 active depth 成为 trainer 持有的版本化状态。

这不是让 curvature sensor 自动掌控训练。Trainer 仍拥有 active-depth 与 optimizer transition，sensor 只提供有边界的风险信号；Hessian-vector product、深度切换和状态迁移会增加计算与恢复复杂度，估计失真还可能掩盖真正发散。小模型、曲率稳定或拓扑切换成本过高时，固定架构加普通 LR warm-up 更合适；现有理论和实验也不能成为所有架构与 optimizer 的通用 recipe。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-16768 -->

### Operator-normalized Risk 把异常信号变成有预算的 Recovery Proposal

全局 gradient norm 在训练 recipe 稳定、算子尺度近似可比时，是发现整体爆炸的便宜 sensor；把不同 operator 的 raw norm 直接排序，则会把长期尺度差异误当作风险。更细的 runtime controller 可以让每个 monitored unit 维护自己的历史 baseline：长窗口 ratio 感知相对自身历史的偏离，短窗口 delta ratio 感知突发变化。两者只提交 risk signal；backend 预先声明哪些 operator、branch、block 或 layer 是 recoverable unit，以及各自有哪些低成本与 recovery execution path。

控制器再在 hard recovery budget、阈值与 lock interval 下选择少量高风险单元切换路径，其余单元继续低成本执行。这样改变的是每个 training step 的 execution routing，而不是 loss、numerical format 或 optimizer authority；controller statistics、threshold revision、recovery budget 与实际 route receipt 都必须进入 checkpoint / trace。收益是在少数局部异常出现时避免整步永久升级高精度，代价是额外 norm reduction、history state、route fragmentation，以及异常在不可恢复单元传播时的漏检。

该机制依赖 backend observability、可恢复执行单元和兼容的 recovery implementation；历史均值受污染、风险阈值漂移、budget 过小或频繁 lock 都可能让控制器错过故障或过度回退。论文的结果绑定 activation-quantization、DeepSeek-style mixed-precision 与 LLaMA-2 13B stress settings，不证明跨 backend 的通用低精度稳定性。缺少 operator identity、recovery path 或 matched high-precision canary 时，应继续使用全局 clipping、loss scaling、skip/retry 或整步高精度 fallback。

<!-- source-family:SF-2026-ARXIV-2606-00539 -->

### “训练仍在运行”与“会得到好模型”之间隔着多层证据

超长训练最危险的误判，是把一条平滑下降的 training loss 当成最终质量证明。训练信号更适合作为分层证据：每一层能排除一部分故障，却没有任何单一信号可以提前担保 checkpoint 的产品价值。

| 信号层 | 主要观测 | 能支持的结论 | 不能单独证明 |
| --- | --- | --- | --- |
| Objective | training/validation loss、per-domain loss、PPL | 当前 objective 在声明的数据与 mask 上是否改善，是否出现过拟合或 domain divergence | 事实性、指令遵循、安全与产品任务质量 |
| Update | gradient norm、update-to-weight ratio、clipping frequency、optimizer moments | 是否存在爆炸、消失、异常 step 或 group-wise update 失衡 | 梯度方向是否代表正确数据与目标 |
| Numerical | non-finite count、loss scale、overflow/underflow、skipped step、activation/logit range | mixed-precision path 是否还能产生有限、可执行的 update | 有限数值是否与高精度 reference 足够等价 |
| Data | source/domain mix、effective tokens、duplication、length、mask、batch identity | 实际消费分布是否符合 data contract，异常 loss 能否定位到样本 | 数据本身是否无偏、真实、合法或覆盖部署长尾 |
| System | step time、tokens/s、memory、collective、straggler、ECC/Xid、retry | 计算是否持续推进，故障或降速来自哪个 runtime/resource path | 高 utilization 是否产生正确的参数轨迹 |
| Evaluation | held-out loss、capability/safety suites、sample review、scaling probe | 中间 checkpoint 的可观察能力、回退与趋势 | 未测分布上的最终泛化，或未来规模必然延续当前趋势 |

在这些信号之外，训练时已有的矩阵与activation范数还可提供便宜的表示sensor：对宽度n>1的非零矩阵W及输入X，比较输出RMS与W、X两者RMS的比值再取log_n；其LAR可写成`1+0.5 log_n(sum_i p_i q_i)`，联合读取权重平方奇异值分布p与输入沿右奇异方向的能量分布q，而不只看weight rank。下降既可能是谱更分散，也可能是二者错位，输出为零时log还会失去有限性。[受限grokking/预训练诊断](https://arxiv.org/html/2605.28975v1#S5)中的谱集中与泛化相关，不证明某个阈值必然预报过拟合；把读数反解成有效维数另需均匀谱与支集条件。测量batch、weight tying及训练recipe会移动基线，同样LAR轨迹也可伴不同最终loss；依赖已知nonoverfit参考的差分不等整套gate免validation。范数统计、参考run与独立holdout均付费；坐标、人口或报警校准失配时，保留原loss/heldout/能力回归，不由一个无标签sensor批准停止训练或最终泛化。<!-- source-family:SF-2026-ARXIV-2605-28975 -->

输出层的operator norm也可作为联合择参的轨迹读数，而不是函数最优性的证书：[受测Scion缩放诊断](https://arxiv.org/html/2510.03871v1#S3)在固定架构/初始化和训练口径下，比较learning rate、batch与数据horizon，观察较优run接近某个norm范围，但同norm仍可有不同loss，衰减和参数化也会改变基线。对固定hidden的softmax读出，给输出矩阵每个词表row加同一向量，会给所有logit增加同一数、保持预测分布，却可任意增大该norm；因此应保存输出共模/参数坐标、optimizer、数据与测量step，再在目标规模附近做联合校准，不能由norm命中签发最优质量、停止或免搜索。Norm画像、局部sweep、拟合与全部训练/独立回归都付费，误差条的平滑或fit变体不等训练seed不确定性；适用域或预算不合时，保留已验schedule、局部lr/batch网格和held-out质量，不把一个经验不变量变成通用训练配方。<!-- source-family:SF-2025-ARXIV-2510-03871 -->

输出共模在精确算术中无害，也不保证有限精度训练始终无害：无weight decay时给全部logits加同一数不改softmax/梯度，但Adam逐坐标preconditioner可破坏零和更新，让head均值漂移；低精度下较大共同量又使真正决定概率的差分失真。[受限head-spike诊断](https://arxiv.org/html/2610.38277v1#S3)因此把共模轨迹、固定hidden的FP32重算与precision对照一起看，不把均值本身当exact损失原因或全网络恢复证明。BF16 mixed仍有FP32 master、运行时cast，true低精度还包含state，FP32只head而其余mixed是另一配置；高LR/过训练404M与28M多seed、QKNorm控制不授自然大模型所有spike。Head SGD-M另调LR/β，Adam更高momentum也可恢复部分gap，优化器对比不能忽略择参。FP32 head GEMM/大logits、centering reductions、moment buffers及全部训练回归都付费，FP8尚未来；共模/差分或预算资格不符时保原稳定配方与逐层数值诊断，不由单个sensor或head升精度批准全训练安全。<!-- source-family:SF-2026-ARXIV-2610-38277 -->

这些信号必须按 `run / checkpoint / step / data batch / rank` 对齐。一次 loss spike 与同一步的 gradient spike、异常 batch、loss-scale backoff、collective retry 或 device error 相关联，才可能把“现象同时发生”推进到可检验的根因假设。只看全局平均会把单个 domain、layer、rank 或 expert 的退化稀释掉；只看最细粒度指标又会产生噪声和监控成本，因此应保留 global trend、分层 slice 与按事件下钻三档视图。

判断是否值得继续投入剩余训练预算，还需要预先定义 gates，而不是在曲线出现后解释：相对小规模或先前 run 的 loss/token 轨迹是否落在容差带内，held-out quality 是否随 compute 改善，关键能力是否回退，数据与系统异常是否已被解释，最近 checkpoint 是否通过 restore/continuation canary。通过这些 gates 只能说明“当前 trajectory 仍值得继续”，不能证明最终模型一定优秀；最终结论仍属于独立 Evaluation。

### Elastic Recovery 的目标不是“重新跑起来”

超大规模训练把故障恢复从 process restart 提升为 trajectory correctness。若坏掉的 accelerator
被替换、slice 重新划分或 collective group 重建，平台还要回答：重新开始的 step 是否消费了
同一批 tokens，optimizer/scheduler/RNG 是否来自同一提交点，以及疑似 silent corruption 之后
哪些 step 必须回滚。

```text
detect fault or corruption
→ choose last validated commit point
→ restore model / optimizer / scheduler / RNG / data cursor
→ rebuild topology and shards
→ deterministically replay or explicitly start a new trajectory
```

传统的固定 topology checkpoint 仍然合理：它的状态映射简单、恢复路径更容易验证。Elastic
slice replacement 用更高的 resharding、replay 与一致性复杂度，换取长时间训练对频繁硬件故障
的容忍。公开技术报告可以证明这种 resilience contract 已进入 frontier training system，但不能
在没有 checkpoint continuity、data cursor 与 RNG 细节时断言 bitwise exact recovery。第 35 章
拥有持久状态，第 36～41 章拥有 topology/runtime；本章只规定恢复后不能静默改变训练语义。

### 自主训练控制必须被 Safety Envelope 包围

固定 learning-rate schedule、gradient clipping 和人工停机容易复现，也是默认基线；在长时间训练和运行时 stress 下，它们对突发 spike、degraded run 或资源浪费反应较慢。optimizer 之上的 control layer 可以读取 versioned telemetry，提出调低步长、暂停、回滚等 bounded actions，但 action budget、cooldown、approval 与 human override 必须由训练控制面持有。

收益是更快限制损失扩散和无效 compute；代价是 controller 误判、观测延迟、控制振荡以及对 telemetry 的新依赖。证据不足、动作越界或 controller 自身异常时，应恢复静态 recipe/停止训练，而不是自主扩大权限。exact-v1 只支持其披露 simulator/recipe 与 stress runs，不证明真实超大规模训练的稳定性、效率或最优控制策略。

<!-- source-family:SF-2026-ARXIV-2605-19008 -->

### 超多 Epoch 训练会把单一 Checkpoint 演进为模型群体状态

数据充足时，沿一条 optimizer trajectory 持续更新单个 checkpoint，拥有最简单的 lineage、恢复和部署语义；当 unique data 已固定、训练仍要跨越大量 epoch 时，后期 checkpoint 可能只是在同一数据上继续偏移，而不是稳定增加可迁移能力。此时一种实验性分支不急于把历史状态压成最后一个模型，而是在训练过程中冻结多个 snapshot，并把它们视为带 lineage 的 population：后续 snapshot 可从前序成员蒸馏，held-out evidence 决定成员权重，部署侧再按推理预算选择单成员、少量成员组合或蒸馏后的单模型。

```text
unique-data revision + optimizer trajectory
-> immutable population snapshots
-> chain-distillation lineage
-> held-out prior / member admission
-> inference-budget-specific member set
```

这条分支用更多 teacher forward、snapshot 存储、held-out 选择状态和多成员推理成本，换取不把重复 epoch 的全部知识压在一个终点上；它也新增成员相关性、selection overfit、lineage 漂移和 serving 成本失控。population controller 只拥有成员选择，不能把训练集重用或成员一致性当成泛化证明。held-out prior 不稳定、部署预算只允许一次 forward，或成员组合没有超过 matched 单模型时，应回退单 checkpoint，或把群体重新蒸馏成一个可独立验证的模型。

`arXiv:2606.03938v1` 只在 1.8B 模型、100M FineWeb tokens 与披露的高 epoch 设置中支持 snapshot population、chain distillation 和 held-out weighting 的组合；它没有证明 frontier-scale data/model、真实 serving cost 或蒸馏后仍保留全部增益。

<!-- semantic-body-binding:SF-Q0-HYPER-EPOCH-PRETRAINING -->

群体成员也可能不是不可变的历史快照，而是共享输入、输出层并各自拥有一组内部blocks的浅子网；每次只训练其中一路，再让成员参考当前较好成员调整参数，减少的是当步实际执行的深度，不是无损保留完整深网络的顺序计算。[一个受限轮训提案](https://arxiv.org/html/2509.24436v1#S2)暴露了这种共享的状态代价：即使其它private blocks冻结，共享embedding或head一变，其它成员的函数也已改变，历史best loss不能只按成员编号沿用。选择时须绑定完整共享/私有参数版本，区分成员身份与已冻结的比较快照，并明确参数交换后optimizer moments和恢复所对应的对象；没有这些信息，不补成可执行、单调改进的混合优化配方。参数池、加载、Adam状态、交换/扰动与随机数、best评价和导出回归全部付费；只交付较浅best模型，也不能从较深baseline超显存时的低吞吐推出等容量净加速。质量、状态或预算不合时，保留独立快照、无参数交换的轮训、匹配深度的普通小模型或原单模型训练，重新比较完整能力而不只训练loss。

<!-- source-family:SF-2025-ARXIV-2509-24436 -->

## Mid-training：能力生产链中的独立阶段

即使基础训练已经稳定且总预算合理，交付给下一阶段的能力分布仍可能不合适。这里不再主要修改 optimizer 算法，而是选择入口 checkpoint、专门数据和有限训练窗口，并检查目标能力与原能力的交接。

把 pretraining 直接接到 SFT/RL，边界清晰且便于归因；但长上下文、特定领域或推理能力若在基础表示中
尚不可达，post-training 往往只能改变行为而难以重建底层能力。Mid-training 在通用预训练之后继续使用
大规模 language-model objective，却有目的地调整数据 mixture、长度或难度，再交给 SFT/RL：

```text
general pretraining
→ targeted mid-training
→ retention / context restoration
→ SFT and outcome-driven specialization
```

它不是一个可随意命名的“中间 checkpoint”。阶段 identity 至少包含入口 checkpoint、数据与长度分布、
objective、token/compute budget、merge/retention policy 及出口 evaluation。定向数据能提高目标能力，也会
造成通用能力回退、污染或难度过滤器过拟合；因此需要与继续通用 pretraining、直接 SFT/RL 做 compute-
matched 对照，并保留 restoration 分支。目标分布小、demonstration 可信时直接 SFT 仍更便宜。

接入新模态时，出口还要分开验三件事：单个视觉输入能否答对、能否利用上下文里的视觉示例、原来的纯文本能力有没有回退。冻结语言主干、只训练投影适合先验证接入；若单图通过但示例用不起来，再对比视觉预训练阶段更新主干，而不是一开始就假定必须全量更新。[VILA 的受限对照](https://arxiv.org/html/2312.07533v1#S3)固定 Transformer 投影且两侧 SFT 均更新语言模型，零样本综合分同为 66.8，四样本综合分为 57.6 和 68.8；个别零样本任务反退，综合分也混合了准确率与 CIDEr。视觉数据配比和文本恢复需另设对照：交织和拆成图文对同时改变了配对与文字保留，不能把差额全归顺序。分别记录语料、可训练部分、后续 SFT 与三路回归；若收益不抵训练或原能力回退，保留已验证的冻结接入或原文本路径。<!-- source-family:SF-2023-ARXIV-2312-07533 -->

混合比例还必须与引入时机一起记录：总训练长度固定时，更早混入专用数据也增加了它的累计曝光量，不能把收益全部归于某个“可塑性窗口”。[一组小模型midtraining对照](https://arxiv.org/html/2510.14865v1#S6)在代码任务中显示时机与比例交互、错配领域收益有限；其纯专用继续预训练还为避免重复数据采用不同起点，因此不提供比例本身的独立因果结论。设计阶段应共同冻结入口checkpoint、混合起点/权重、各来源累计tokens与后续SFT预算，再分别测目标质量及原分布保持；更低C4 loss只是所测遗忘代理，不认证全部能力。混合搜索、继续训练与多路回归均付费，目标或保留能力退步时可缩短/减弱专用阶段，保留直接SFT与原通用续训，而不是靠晚期加量承诺恢复。

<!-- source-family:SF-2025-ARXIV-2510-14865 -->

阶段变化还要分开“哪一域多采些”与“模型看到怎样的监督结构”。当继续提高某类 raw text 的比例仅带来有限收益时，可从同一 checkpoint 比较保留原格式与引入 structured QA 的分支；随后按阶段重新测试 QA 浓度，而不是把早期最优比例永久当作配方。一个受限预训练观察中，早期高 QA 比例损害 code，后期较高比例却继续改善；但 QA 来源、绝对多样性和入口能力也共同变化，因此不是“训练够久即可安全提高 QA”的独立因果证明。

`arXiv:2603.27164v1` §4.1–4.4 支持这个阶段—来源—评价条件分界，不授 processing depth 越深越好、固定浓度阈值或无遗忘。应同时保留入口 checkpoint、原文/合成来源、比例与绝对量、LR/训练预算及各任务回归；候选答案 likelihood 与自由生成/CoT测不同交付对象，protocol不能互换或据一条排名推 QA 因果。Filtering/refinement、teacher生成/验证、mixture搜索、全部训练与多次评价均付费；数据真实性、非目标能力或净预算无法通过时，保留原 mixture、较低 QA、restoration 或直接 SFT分支，不让总体平均和数据层级替代阶段出口验收。<!-- source-family:SF-2026-ARXIV-2603-27164 -->

定向继续预训练也可把程序的符号执行路径和状态报告作为语言模型语料，而非只增加 raw code 或最终正确答案。此时结构、bug 人口与推理时是否展开 thinking 可能共同改变能力，须固定评测分母，把找到 violation、正确保留 holds、无法解析与超时分开；模型给出二值判断不等于产生可检查的证明。[一组受限 C 程序对照](https://arxiv.org/html/2605.06184v1)中，bug-focused HTML traces 配合 thinking 改善违例发现，却使 holds 从90.7降到78.0；相同文件数的 code-only 也不等 token 或算力控制，较大语料又改变组成，不能归因于“越多越差”或纯语义监督。轨迹生成、格式化、CPT 与额外推理预算均计费，去重未披露就不授无污染；格式、非违例保持或净质量退步时，保留原 code/trace mixture、入口 checkpoint 与独立 formal verifier，不由局部检测收益批准安全审计替代。 <!-- source-family:SF-2026-ARXIV-2605-06184 -->

长上下文继续预训练的停点也不能只看一次 Needle-in-a-Haystack（NIAH）命中：定位显眼证据可能很早饱和，而对长距离条件分布的拟合与后续任务仍在变化。训练控制器应在同一 checkpoint 轨迹上同时看长度分层的 held-out perplexity、固定配方的轻量 SFT probe 与检索头等内部诊断，再用目标任务决定是否值得继续；检索头只提供 sensor，不拥有停训 authority。多路监测增加 probe 训练和评测成本，也可能把单一模型的数据配比、长度和指标偏差误当普遍规律。作者的 Hunyuan-A13B、32K→64K、200B-token CPT 支持“NIAH 饱和≠训练收敛”这一受限反例，不提供所有模型共用的 token 停点；短上下文或目标只需简单定位时，NIAH 仍是便宜的 smoke test。<!-- source-family:SF-2026-ARXIV-2604-02650 -->

这里的数据 mixture 通常在训练前固定：方案易复算，但一旦目标权重选错，就要重跑昂贵的 CPT。若几个目标分布
可以从同一基础 checkpoint 分别训练，一条条件分支是先保存各分布的参数更新，再在冻结的开发集上搜索更新
向量的组合权重，最后用独立 holdout 决定采用哪个合成 artifact。它把 mixture 的部分决策权移到训练之后，
让同一批更新可面向不同目标重选，却没有消除各分布模型本身的训练成本，也把参数干扰、额外权重存储和
开发集过拟合带进发布 Gate。分布更新不相容、目标频繁变化或独立验证失败时，预先混合训练仍是更直接的基线。
现有证据只支持作者在 Gemma 3 27B、多语言/数学/代码 CPT 与所测搜索协议下的比较；所谓搜索提速不等于
端到端预训练提速。<!-- source-family:SF-2026-ARXIV-2603-28858 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-02087:start -->
行为规范也可以在这里成为显式训练资产。只在后续 SFT 中提供少量“应该怎样回答”的 demonstration，数据便宜但规则往往欠指定，模型可能把表面动作泛化到错误场景；在 mid-training 先同时学习 spec 的内容、适用条件与 rationale，可以让后续 alignment example 被解释为某个版本化 policy 的实例，而不是孤立答案。

```text
versioned behavior spec corpus
→ mid-training on rule, rationale and boundary cases
→ demonstration / preference alignment
→ held-out conflict and underspecification evaluation
```

spec corpus 由 policy owner 管理，training run 只产生候选 weights；模型理解 rationale 不等于始终遵从，更不等于规则正确。该分支用额外 token、policy version coupling 和 mis-specification/poisoning surface 换更一致的归纳偏置。synthetic specs、有限模型和窄 alignment setting 不能证明普遍价值对齐；规则频繁变化、需要立即撤销或高风险授权时，运行时 policy 与 deterministic enforcement 仍不可替代。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-02087:end -->

### Skill Artifact 是结构化能力数据，不是行为证明

普通语料提供描述，trajectory 提供一次执行过程；带接口、步骤、前后置条件和 reference 的 skill artifact 位于两者之间。
把它加入 targeted pretraining 可以让模型更早接触可组合的能力结构，但 artifact 被读入 weight 不等于能力已在真实环境中
成立。训练 identity 至少还要保存 skill source、license、版本、适用环境、依赖、coverage 与去重关系，并把执行验证留给
后续 SFT/RL/Evaluation：

```text
versioned skill artifact corpus
→ capability-structured pretraining signal
→ trajectory / environment post-training
→ executable evaluation and adoption
```

收益是减少纯自然语言描述与执行轨迹之间的结构缺口；代价是 skill 质量不均、过时接口、数据污染与虚假可执行性。
当 skill corpus 小、provenance 不清或真实 demonstration 充足时，直接用经过验证的轨迹仍更可靠。

### 相同阶段终点不代表相同后续可训练性

Checkpoint 是否适合下一阶段训练，不能只由最终 loss 或 post-SFT benchmark 判定。两个分支即使在 SFT 后几乎同分，只要进入 SFT 前的最后 pretraining window 不同，面对同一 DPO 或 RL update 仍可能沿不同轨迹移动。因此 artifact identity 还要保存 ordered data window、入口 checkpoint、token budget 与后续 update reference，并比较 stage-wise erosion / retention，而不只看终点。

这项结论来自小模型、500M-token 受控 intervention 与特定 refusal 指标，不支持“把某类数据最后训练”的通用 recipe。它增加 lineage、matched downstream update 和能力 retention 的评估成本；在 saturated scale、其他能力或更大模型上必须重新验证。若后续阶段弱、窗口差异可忽略或 lineage 成本过高，按阶段终点评估仍是合理基线。

对于事实少、表述重复的 continued pretraining，另一条分支只扰动 conditioning input，而保持原始 next-token label：以 `s_t` 为目标时，用随机 mask 或 vocabulary replacement 得到的 `s̃_<t` 替代原 prefix，仍优化 `-log p(s_t | s̃_<t)`。这增加同一材料的输入变化，不是把脏文本同时当作新标签，也不是双向 masked-token reconstruction；随机重采样更不保证输入永不重复。它以噪声强度、语义信息损失和额外验证成本换取减少表面依赖的机会，必须检查 held-out 知识、通用能力与任务表现。简单 mask/random 分支不需要生成 paraphrase 的 teacher，但不能推广为所有增强变体都无外部模型；paraphrase 仍可互补。[KItCAT v1 §3–5](https://arxiv.org/html/2609.00082v1)只提供特定语料和模型的 QA-judge 证据，不证明 API 执行正确，也不把估算 FLOPs 当作实际时间收益。

这种输入扰动的收益还取决于拿哪个checkpoint比较。[有限重复数据实验](https://arxiv.org/html/2610.27590v1#S3)中，随机替换主要减轻最低验证loss之后的回升；在各自最佳checkpoint处，收益可能很小或为负，逐字复现训练片段却仍可增加。因此“正则化改善后期验证loss”不等于减少所有记忆或取得隐私保护。已知熵的受控源可用充分数据、最低点和最终点的参照损失分账，但真实语料的可预测性、重复剂量和噪声可识别性混杂，不能按压缩率给通用启用阈值。曲线事后最低点也不自动等于在线早停能找到的点；较慢下降还会被过短patience误停。扰动、更多验证和试参都付费，较大模型、接近最佳点或语义敏感输入上仍要重验；普通clean-input训练、经验证的早停与较低噪声继续是合理分支。<!-- source-family:SF-2026-ARXIV-2610-27590 -->

另一个不同目标的分支是让 mid-training objective 从随机 token/span corruption 进一步利用程序结构：先抽取 function、dependency 或
call boundary，再要求模型重建被遮蔽的实现与接口。随机遮蔽在通用语料、解析器不可靠时覆盖更稳；结构感知
reconstruction 在代码依赖可恢复时能把训练压力集中到跨段语义关系：

```text
random token / span corruption
→ syntax-bounded masking
→ dependency-aware function reconstruction
→ behavior post-training and executable evaluation
```

收益是更直接地训练跨函数依赖，代价是 parser、language、teacher、repository sampling 与 corruption policy 都
进入数据/objective identity。重建成功也不等于生成的程序正确，更不证明该 objective 跨语言或跨 domain 优于
next-token baseline；必须保留未见 repository、可执行测试和通用能力 retention。解析失败、自然语言主导或目标
能力可由可信 SFT 提供时，随机 objective 仍是更便宜的旧方案。

### 稀疏长上下文预训练可以在末期恢复为稠密部署 Artifact

全程 dense attention 最接近部署语义，却让长上下文训练承担完整二次成本；永久稀疏又要求推理 runtime 接受不同模型
结构。Training-only 的中间分支可以在大部分训练阶段用多分辨率 Q/K/V 金字塔选择少量位置，经 gather→FlashAttention
→scatter 完成更新，随后在同一 optimizer 与 dataloader identity 下切回 dense SDPA 做 recovery。最终 artifact 恢复
稠密结构，训练期 selection state 和恢复步数则必须进入 run lineage。

它用训练吞吐换来 selection bias、稀疏 kernel/gather 开销和 recovery 不充分风险；末期 dense loss 恢复也不自动证明
所有长上下文能力被恢复。应比较等 token/compute 的 dense baseline，报告选择率、恢复曲线、长上下文切片和目标硬件；
现有证据绑定作者的长上下文模型与 B200 环境，也不覆盖 autoregressive decode。上下文较短、选择开销不可摊销或部署
前无法完成 dense recovery 时，全程 dense 仍更可靠。<!-- source-family:SF-2026-ARXIV-2605-06554 -->

### Tool Affordance 可以在 Mid-training 建立，但不授予 Authority

通用 pretraining 只从文本统计间接学习工具概念，SFT/RL 才看到少量完整调用轨迹。中间分支可以从 API、MCP schema、代码和文档构造 workflow supervision，提前学习 tool selection、argument grounding 与 recovery prior，再交给后训练校正行为。

它减少后训练冷启动，却会固化 synthetic schema、工具分布和文档偏差。learned affordance 只说明模型会提出调用，真实执行仍由 runtime schema、authorization 与 postcondition 决定；数据 provenance 不可靠或目标工具快速变化时，保持到 SFT/RAG 阶段注入更容易更新。

Tool-use mid-training 可以从 API 文档学习 schema 与调用先验，但不能只凭这些文本宣称已经获得执行证据。若数据单元承担已执行 workflow 的监督，就要分别保留 tool schema、调用 proposal、可执行环境 transition、result/receipt 与失败修复，并让模拟或生成轨迹通过对应的 schema、执行和 outcome verifier；未经执行的材料仍可作为待验提案，不能混记成真实结果。该阶段能在大规模训练中建立 affordance 表示，却不授予运行时权限，真实 effect 仍由 Agent runtime 控制。<!-- semantic-body-binding:SF-2026-ARXIV-2608-20314 -->

在工具轨迹上继续预训练，还可以改变模型看到的决策结构，而不只增加完整调用示范：在每个真实执行的step旁补若干未执行候选，打乱候选顺序后仍保留原动作及其实际response，再把整轨迹的Correct/Incorrect判断放在尾部，作为普通causal语言模型语料。[一条受限Agentic CPT分支](https://arxiv.org/html/2509.13310v1)由此让模型在上下文里看见“还有哪些选择”，但候选不是已经走过的路径，整轨迹标签也不提供每步真值或各替代动作的反事实收益。原动作、真实observation、候选来源、judge及阶段checkpoint须分别保留，不能让弱过滤和候选数量冒充独立执行验证。它与先从知识、旧工具数据构造问题和首步选择的合成分支可共同准备训练人口，却仍依赖teacher、筛选与后续SFT；局部pass@1退步、更多尝试才提高成功率及训练阶段/长度混杂，不支持选择结构的唯一因果或普遍更便宜。候选制备、弱判分、长序列CPT、SFT与部署时全部搜索/工具调用都计费。轨迹或标签不可信、目标质量或总预算退步时，保留真实示教、普通CPT或直接SFT及独立任务验收，不把读过未执行候选当作探索已经发生，更不由learned affordance授予动作执行权。
<!-- source-family:SF-2025-ARXIV-2509-13310 -->

### Continual Pretraining 可以减少 Replay，但不能宣称消除遗忘

持续适应还可改变重置的粒度，而不只调整replay或重新初始化整个unit：按声明的utility读数挑少量低效权重，将其重新采样，同时保留其余连接继续学习。[受限weight-v-unit对照](https://arxiv.org/html/2508.00212v1#S3)在小网络或normalization条件下提示这种较细分支更稳，但utility不是真知识重要性，恢复新任务可学性也不等旧任务无遗忘。重置位置/初始化、optimizer状态与时钟、normalization及replay人口须共同保存；原实验不同可重置范围与重参数化共同变化，不把收益唯一归粒度或推广任意LLM。Utility维护、全部重置/再学习和新旧能力回归均付费；原能力、稳定性或净预算不合时保原checkpoint、较少重置、unit方案或可信replay，不由更持续学习或更容易实现批准稀疏加速、无损和通用塑性恢复。

Replay buffer 通过重看旧样本维持能力，直观且可验收，却增加数据存储、权限和重复计算。混入的比例只说明这一步有多少旧 token，不说明它们覆盖了多少不同数据。同一比例若始终从很小的旧样本池重复抽取，也会过拟合这份 replay；[不同样本池的受限对照](https://arxiv.org/html/2502.06042v1#S4.SS4)在固定注入比例与小模型设置下显示，增大样本池可降低未参与训练的原域验证损失，不能由此定出通用注入比例。选择 replay 时要一起保存混入比例、旧样本池及复用方式，用独立的原域和目标域验证集分别验保留与适应，不能用重复次数替代实际覆盖。<!-- source-family:SF-2025-ARXIV-2502-06042 -->

决定replay保留多少之前，先要声明评价的是“过去任务最终还会多少”，还是随时间到达任务上的在线错误：旧任务会再出现时，joint retention合理；旧分布不再预测未来时，把所有历史都当同等目标可能让当前适应承担持续偏差。一条[受限continual-learning分析](https://arxiv.org/html/2607.05609v1#S3)把joint与reset独立学习的在线风险差，分为stationary解的代价和cold-start transient的差额；只有任务内可收敛、stationary gap及horizon条件满足时，才可能出现初期迁移有益、长期适应转负。这里的replay窗口是训练人口，不是optimizer的梯度窗口；按环境已知参数选择窗口的二次/模拟结果，也不认证未知边界LLM流上的最优策略。相同步数与batch仅配平优化预算，旧数据存储、访问和全部训练/回归仍计费。应分别保在线质量、旧任务保持与高风险约束，不能为降低平均在线loss擅自抹去仍需保留的能力；未来模型或目标不可信时，保混合replay、独立adapter/原checkpoint及更保守更新，而不把少遗忘或多遗忘单独定为成功。<!-- source-family:SF-2026-ARXIV-2607-05609 -->

Replay 的预算确定后，还要分开“旧类现在答对多少”与“用哪个变化信号安排下次重看”。Argmax 准确率已经饱和时，正确类的概率、与竞争者的间隔或排序仍可能变化，可作另一组诊断；但更细读数不证明知识已保留，也不自动成为更好的采样权重。[受限持续分类对照](https://arxiv.org/html/2606.25165v1#S4)中，过短窗口的准确率趋势会使 replay 失稳，拉长窗口能部分恢复；不同排序、概率和 loss 信号又在准确率、遗忘量与方差上各有反侧，不能统一改成“越软越好”。应分别固定标签/类支持、测量与选窗数据、信号方向及控制映射，再独立验新任务与旧类质量，不能由最终测试集反向调在线采样。旧集前向、全类别读出、趋势状态与额外训练都计费；窗口、控制口径或净质量未闭时，保 uniform replay、已验证 loss 诊断与原 checkpoint，不用漂亮趋势批准自动恢复或无遗忘。<!-- source-family:SF-2026-ARXIV-2606-25165 -->

旧样本不能保留时，还可让本地生成器回放派生表示，而不声称恢复原始观测：按任务保留低秩适配与Fisher重要性统计，以合成embedding参与旧任务训练，再由server按更新相似度选择聚合对象。[受限多模态持续适配](https://arxiv.org/html/2607.12112v1#S4)的replay绕过原encoder，所以生成器、表示坐标、task与adapter revision必须共同绑定；基座权重冻结不等于可训练视觉adapter后的特征不变。归一化cosine只提议本轮哪些更新可合并，空选择回退全client也不是全client已相容；分别累加Fisher还不能单独证明强于相同对角惩罚。无raw数据交换不授隐私保证。生成器训练/采样、重要性估计、通信与新旧任务回归都计费，较长本地训练和较大replay/正则权重仍可反退；表示漂移或保留质量不足时，保可合法使用的真实replay、独立adapter与原checkpoint，不由合成特征或较少轮数批准无遗忘与净省费。<!-- source-family:SF-2026-ARXIV-2607-12112 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-15053:start -->
TFGN 提供的是无 replay、无 task ID/phase boundary 的 internal overlay：forward read 保持 dense，task-driven update signal
被结构性地导向不同 trainable subspaces。它试图在网络内部减少新任务更新对旧能力的干扰，但 overlay 只拥有 update
proposal；最终 checkpoint 仍需分别验收 acquisition、retention 与 transfer。代价是额外 capacity/compute、内部状态身份
和无法独立检查的实现边界，论文还明确说明关键 lever/specification 受 NDA 限制，因此不能把它改写成已公开的“新旧任务
梯度分量分解器”。旧数据可合法保存、内部机制不可审计或 retention 回归时，replay、regularization 与独立 adapter 仍是
更稳妥的 fallback。现有证据只覆盖作者任务与实验设置。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-15053:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-09608:start -->
顺序 fine-tune 或 replay 默认把新更新视为可以直接累积，在任务相容时清楚且可复现；但同一个 update 相对于当前 model state 的 covariance geometry 可能与既有能力方向冲突。Training owner 因而要把 task update、起始 checkpoint、geometry probe 和校正策略一起版本化，merge Gate 只提交已证明相容或经过约束修正的更新；artifact/rollback 仍由第 35 章接手。

Geometry proxy 提供的是干扰诊断，不是遗忘的普适因果证明；barycenter 或投影校正还会增加计算、探测误差和可塑性损失。现有证据限作者披露的模型、task sequence、optimizer 与 evaluator。冲突估计不稳定、任务确需改变旧子空间或审计成本过高时，应回退 replay、独立 adapter，或保留原 checkpoint 作为可恢复分支。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-09608:end -->

多client持续适配还要区分“共享相同tile坐标”和“学到相容内容”。可将同坐标更新的输入方向表示为subspace，先以projector共识谱筛共同方向，再检查沿这些方向的更新是否同向；server只在获准方向将各client拉向共识，其他分量留本地。[受限联邦LLM分支](https://arxiv.org/html/2610.33496v1#S4.SS4)由此把坐标对齐、方向支持与signedagreement分开，server bin少于两holder或没有合格方向时不强合并；谱高不自动证明任务语义相同，也不保证全部client旧能力不退。

旧expert冻结仍不足以冻结行为：gate可变、上游layerinput可移，sharedtile也可覆盖旧分量。真冻结旧gate且不施加weightdecay，只在同一输入下保该gate；排除选定prior-overlap方向的merge correction，也只在本轮一次acceptance中保那些tile分量，不保完整旧subspace、后续localtraining或跨轮基更新后的模型输出。近似principal方向与阈值须随merge身份保存，不能把server方向规则当作所有localreuse都已通过的资格。Warmup/旧snapshot、subspace估计/谱与sign检查、通信、router校准及全部新旧任务回归都付费，无原始数据交换不等没有信息泄露或总成本减少。兼容性、保留质量或净预算不合时，保本地expert、独立adapter、可用replay与原checkpoint，不以局部分量不变批准无遗忘、全局共识或隐私安全。<!-- source-family:SF-2026-ARXIV-2610-33496 -->

保护旧任务方向的梯度投影或 replay 混合，还会与 Adam 的状态更新相互作用。若衰减后的梯度同时进入一阶矩和二阶矩，旧方向的二阶幅度估计也被压低，分母变小可能反而放大该方向的有效步长；“投影更强”因而不等于“旧能力受保护得更好”。训练验收应把原始梯度、实际用于更新方向的梯度、两路 moment 输入和旧任务 retention 分开记录，并用固定一阶矩、只改变二阶分母的对照定位失效，而不是仅看最终平均 perplexity。一个条件性修复让修改后梯度进入一阶矩、原始梯度提供二阶幅度统计，再按新旧梯度子空间重叠调保护强度。<!-- source-family:SF-2026-ARXIV-2604-22407 -->

双路由本身不是通用配方：重叠较高时固定强度保护在作者的受限设置中甚至劣于未保护基线，需要连同 overlap-aware schedule 验收；任务确需改写旧方向、旧梯度不可合法保留或额外低秩基估计/缓存成本不值得时，replay、独立 adapter 或原 Adam 路径仍可作为回退。原文的有效学习率比例来自单方向标量 surrogate 和特定 epsilon 区间，不是逐坐标 Adam 定理；实验只覆盖披露的 256M HOPE 域序列与 7B LoRA 等任务边界，不能保证无边界长期训练、超大模型或其它 optimizer 都受益。<!-- source-family:SF-2026-ARXIV-2604-22407 -->

更新支持也可以在权重梯度形成之前收窄，而不只对已形成的梯度或moment做投影。对MLP矩阵，分别收集输入activation与模块输出gradient，按选定语料估计各自的均值和主方向，先削去这些统计分量，再由两个处理后的因子相乘形成替代更新；随训练刷新统计和cache，使支持集成为有版本的训练状态。[CIR的受限分支](https://arxiv.org/html/2509.11816v1#S4)以此减少指定知识更新对共享方向的干扰，但“在该语料常见”只是无关性启发，不证明该方向没有目标知识，也不适用于所有有害倾向。部署时没有永久清零这些activation，有限recall或重学攻击也不证明参数知识已删除；不同WikiText停止阈值和有限恢复协议不能合成严格相同操作点的鲁棒收益。统计采集、PCA/cache刷新、参考及保留训练与独立恢复/旧能力回归都付费，局部更新更快不等全程免费。支持漂移、罕见保留能力受损或不能合法反复消费语料时，保留原梯度、普通retain/replay、独立adapter或重训，分别验更新形成、保留行为与观察者下的目标恢复，不让低秩统计自行批准不可逆遗忘或安全发布。

<!-- source-family:SF-2025-ARXIV-2509-11816 -->

持续学习还可能改变输出的标签语言，而不只是扩充expert容量：把类别写成由共享词表逐词解码的序列，新任务到来时同时新增projection expert、router出口和必要的词/输出参数。已知taskID时，可另限制允许输出的词，未知任务时则保全部类别竞争；两种信息权限不是同一份无任务标识能力。旧expert冻结仍不保共享generalist、router与decoder的旧函数，标签空间增长也可能增加混淆，必须与新任务学习分报。

[COSFormer的有限持续任务对照](https://arxiv.org/html/2508.02220v1)又用类文字与patch相似、再按聚类覆盖选择有限旧样本，配合旧logits重放；它省掉完整历史数据，不是不用旧数据。Class-IL中单加expert或AR读出反而退步，buffer加入后才恢复，不能把总均分全归扩容或语言标签；超预算随机删样本也不保证保住稀有旧类。词表/输出mask、taskID、expert/共享参数和buffer/teacher身份须一起保存，未闭的router归一不抄成recipe。全部视觉/文本特征、扩容、旧样本/logit驻留、AR步数和新旧任务回归均付费；标签、任务权限或净质量失配时，保固定分类头、更窄任务集合与可信replay，不由冻结命名批准无遗忘、无历史存储或临床泛化。

## Pretraining 没有解决什么

Next-token training 可以形成广泛能力，却不直接规定模型应如何响应用户。以订单为例，同一个基座可能正确续写“扣减后剩下 1 件”，也可能在收到一条缺规则的用户指令时，照着熟悉的订单模板补出一个规则。前者可由相应位置的条件概率检验，后者要在独立任务上看模型究竟计算、拒绝还是追问。互联网文本包含描述、争论、错误和危险行为；“预测文本分布”与“遵循意图”不是同一目标。

能力生产可以选用不同的监督目标；参数如何更新是另一项选择：

```text
Pretraining  learn broad conditional structure
SFT          imitate desired demonstrations
RLHF/DPO     optimize relative preferences
```

[LoRA](./30-lora.md)用低秩形式表示任务更新，可用于 SFT 或偏好优化；它不另行定义监督目标，也不是必经阶段。改变训练目标或限制更新空间都可以增加、改变或损伤已有行为。Post-training 不是给模型添加一个无风险 UI 层，而是在继续修改参数分布。

## 本章在知识树中的位置

```text
versioned data q(x)
-> causal next-token loss
-> gradients and optimizer state
-> repeated parameter updates
-> pretrained checkpoint
-> choose SFT and/or preference optimization based on supervision
```

第 27 章决定训练分布，本章决定基础 objective 与训练循环；第 29 章将目标收窄到指令 demonstrations。第 35～41 章再解释这段循环怎样被持久化并扩展到多 GPU。

在 Compute 横线上，第 14、17 章定义的 operator graph 到这里第一次成为反复执行的 training workload；第 37 章继续把单个 operator step 分布到多个 devices。这个连接属于执行映射的逐层展开，不表示训练 objective 与 Tensor Parallel 是同一层设计。

## 从机制演进到系统设计

预训练优化最初用统一 optimizer 与全局 learning-rate schedule 管理所有参数；规模扩大后，width、depth、token budget、batch、warmup 和参数方向的敏感度发生非线性交互。因而 learning rate 不应按层数机械动态调整，而应先以 matched probe 判断哪些方向或尺度真正触及 stability boundary。

局部 spectral probe 或邻近规模 sweep 可以减少统一步长的过保守与过激，却增加测量噪声、控制状态和额外训练成本。任何外推都必须冻结 data、optimizer、schedule、precision 与 token budget；超出验证尺度时重新校准，而不是把局部幂律当成普遍规律。统一 schedule 在观测不足或收益不覆盖复杂度时仍是 canonical baseline。

## 自检问题

1. Next-token loss 怎样从 `[B,T,V]` logits 与 `[B,T]` labels 得到？
2. 小例子中 target probability 提高为什么会降低 loss？
3. Perplexity 跨 tokenizer 比较为什么可能无效？
4. `B_global`、effective tokens 和 optimizer steps 有何区别？
5. Gradient accumulation 节省了什么，没有节省什么？
6. Warmup、decay 与 gradient clipping 分别约束什么？
7. Mixed precision 为什么不能由一个 dtype 名称完整描述？
8. Activation checkpointing 与 training checkpoint 有什么不同？
9. Loss 下降为什么不直接证明事实可靠或指令遵循？
10. Pretraining 状态为什么不仅包含模型权重？
11. 两组参数表达同一个函数时，为什么 Adam 仍可能产生不同的 function-space trajectory？
12. 为什么 forward output 的量化误差可接受，不代表同一精度也适用于 backward 的弱梯度？
13. 如何区分真正的低比特收敛证据与被 batch noise 或较短 training horizon 掩盖的偏差？
14. 为什么允许 test-time sampling 后，early stopping 必须绑定 deployment volume、verifier 与 SLO？
15. Adam 的 per-coordinate adaptation 为什么不等于显式的逐层 learning rate？
16. 哪些 evidence 才足以支持 fixed 或 dynamic layer multiplier？
17. Mixed precision 与 distributed accumulation 下，gradient clipping 应在什么语义边界执行？
18. Training loss、gradient、数值、数据、系统与 Evaluation 信号分别能排除什么，又不能证明什么？
19. 为什么超长训练的 continue/stop gate 只能判断 trajectory 是否仍值得投入，不能担保最终模型质量？

## 小结

Pretraining 用大规模 next-token prediction 把数据分布转化为参数更新。Cross-entropy 定义局部误差，optimizer 与 schedule 决定更新轨迹，参数块对称性限定哪些更新在重参数化后仍应等价；batch、precision、activation memory 和分布式执行决定这条轨迹能否在可接受成本内完成。

固定 recipe 是可复现基线；长程 stress 下可以增加受 safety envelope 约束的控制层，但它只能提出有界动作，不能替代训练目标与人工 override。预训练 checkpoint 是通用能力底座，不是最终产品行为；它是否可靠还需要独立 Evaluation。若差的是“已有能力应该以什么响应表现出来”，[下一章 SFT](29-sft.md)说明怎样用可信示范选定要学习的输出位置，而不必更换 next-token 计算形式。

## Review notes

- `SF-2025-ARXIV-2501-17116` — [Daily 2025-01-30](../../papers/2025/01/30/README.md)，[精确 v1](https://arxiv.org/html/2501.17116v1)，§3.1–3.2／式 6–9、§4.1–4.3／图 5–6 与表 1–2。采用权重代理梯度与稀疏激活补偿的分责；H 系列 FP8 上的 FP4 数值模拟不代表原生速度，未复现。

- `SF-2025-ARXIV-2511-07971` — Daily 2025-11-13 补查，v1 §4、表1/3–5；采用曲率正阻尼加秩一、取逆后全支集探测与低秩受限更新的区别，保留五次重复的达标对照及整次运行峰值显存高于基础 MeZO 的边界；未复现。 独立证据与写入复核见日报 §6。

- `SF-2026-TML-END-TO-END-4-BIT-TRAINING` — 2026-W46；[作者发布](https://thinkingmachines.ai/blog/end-to-end-4-bit-training/)（2026-11-13）Block-scaled backward passes、Fig.4、Quantized communications、Fig.5 与 Recipe details。采用共享 scale 与重编码的取舍，以及 dispatch/combine 的不同数值约束。仅限 Inkling 2 Small、GB300 NVL72 和其原配方；作者同损失对照是对 MXFP8 的训练 FLOPs 差额，不是同配方独立墙钟消融。未复测硬件或泛化至其他模型。写后复核见本周报告。

- `SF-2026-ARXIV-2608-14071` — Daily 2026-08-18 补窗 08-17；[exact v1 PDF](https://arxiv.org/pdf/2608.14071v1) Fig. 1/3/5、§3–4.1、§5.1–5.2 与附录 A。采用范围仅为固定总 tokens 与固定 tokens/参数的重复率趋势差、及同域占比的独特性对照；不把二次拟合或理想化学习模型外推为实训最优，不核定生产配额。未核实现或复现。

- `SF-2026-ARXIV-2608-13277` — Daily 2026-08-15 补窗 08-14；[exact v1](https://arxiv.org/html/2608.13277v1) §2–4、Tables 1–2、App. B/D。窄采用冻结、同接口 aligner 支持独立深度块训练及重组；保冷拼质量、全局适配、算力与 token 分账、跨独立 run 复用条件，及理想并发关键路径不等墙钟。未核代码或复现；见[日报证据](../../papers/2026/08/15/README.md#4-证据与知识整合)。

- `SF-2026-ARXIV-2611-20635` — Daily2026-11-18补Nov17；[exact-v1](https://arxiv.org/html/2611.20635v1) §2.2/2.3/3/4/A1–A2，2+1+2=5；R30必要，仅目标activation低rank基底与momentum坐标刷新采用域深入。保不含完整gradient、三forward/BF16diff/调参费、单小模型/LLMjudge非等效/无walltime。R32精确PRE与顺序锚核后窄写；未核代码/运行复现，selfread/sole POST以后到事实为准。

- `SF-2026-ARXIV-2611-23197` — Daily2026-11-19；exact-v1 §3–6/Appendix D及官方commit两collator文件diff，2+1+2=5，仅boundary/CC具体gap与具名loss-mask纠错采用域深入。保单层非全网boundary、条件近似界、20B单seed/adaptive-dropout配套与opt-in非默认；不抹旧STP五seed历史，不宣称独立复跑。root R11证据/R15 PRE通过，实际POST以后到独核为准。

- Daily2025-07-12 / 07485，2+1+2=5；writer消费same sole R24实际必要原证，具体gradient仲裁外，feature高低能subspace分别modulate并静态增tasktoken差额深入；§13完整稿/R42 PRE通过。正文保局部条件、关键反侧和全部费用，未核实现/复现；actualPOST只以后到本日REVIEW为准。
- Daily2025-07-12 / 07883，2+1+2=5；writer消费same sole R24实际必要原证，具体microbatch共享扰动外，任务local/global SAM混合且SPSA估local方向差额深入；§13完整稿/R42 PRE通过。正文保局部条件、关键反侧和全部费用，未核实现/复现；actualPOST只以后到本日REVIEW为准。
- Daily2025-07-12 / 07907，2+1+2=5；writer消费same sole R37实际必要原证，具体schedule经验surrogate外，orderODE+最优控制联合样本难度/dropout/noise差额深入；§13完整稿/R42 PRE通过。正文保局部条件、关键反侧和全部费用，未核实现/复现；actualPOST只以后到本日REVIEW为准。
- Daily2025-07-12 / 07281，2+1+2=5；writer消费same sole R37实际必要原证，具体返回对象之外，以有限和步长反证只O界不能授last/best梯度趋零差额深入；§13完整稿/R42 PRE通过。正文保局部条件、关键反侧和全部费用，未核实现/复现；actualPOST只以后到本日REVIEW为准。

- `SF-2025-ARXIV-2507-03779` — Tesla，Daily2025-07-09窗July8；R31 exact-v1§3/4.1～4.5/4.8/T1～4/7/5复用，2+1+2=5，R104实际owner仅低res→reset→全res+noise阶段交接深入。保75/25%、global224→112/local96→48、200-v250ep、clean77.8→76.2/corr56.5→56.7、最终33.5GB与全费，不授频率唯一因果/净无损；未核实现复现，PRE/SAVE/全自读/同sole实际POST后到。

- `SF-2025-ARXIV-2507-22349` — Daily2025-08-01，2+2+2=6；exact-v1 §3–5/sole R27标准充分，仅implicit bit-residual-v逐bit训练变量状态差额深入。保Hessian启发、Eq3–5记号不闭、4080Super相近peakmemory但异batch、R50/DeiT质量反侧与全费，不授可运行recipe/LLM或部署净速，未核实现复现；PRE/SAVE/fullselfread/solePOST依本日。

- `SF-2025-ARXIV-2512-07112` — Daily2025-12-10补Dec09；原2+2+2=6，same sole R112 exact-v1 §3/Alg1/式1–6、§4假设/定理陈述、§5–6/T2–8及B.1–B.3/T9–13标准必要直接复用，不另抓全文；writer仅Ch28持久folded-moment/当步residual缺口比较。保C4/LLaMA60M–7B/BF16、模块/学习率搜索与质量/墙钟反退、total估算非峰值和全费，不采与Adam同轨迹/所有状态90%免费缩减/普遍50%峰值或通用收敛，未核全A/C/D/E proof/代码复现。完整PRE/真实SAVE/全新增自读/same sole actualPOST以后到事实。

- `SF-2025-ARXIV-2512-06981` — Daily2025-12-10补Dec09；原2+1+2=5，sole R96 exact-v1 §2–3/4.1/4.3–4.4/T1–8和相关caption标准必要复用，writer仅§2.1核previous-partition/五随机mask/SSIM+L1聚合的Ch28 gap。保ResNet34 U-Net、十partition/各1000epoch、下游500epoch/b8/三seed、test图曝光/类别反退/全部选择训练费；不采重建越难越好/大模型通用迁移/净墙钟收益，硬件/precision ND止，未核代码复现。完整PRE/真实SAVE/全新增磁盘自读/same sole actualPOST以后到事实，不预签。

- `SF-2026-ARXIV-2607-10611` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §4/5/A1/G标准必要与写回更新geometry差额深入。保正scale零/符号边界、ideal theorem非Adam保证、60M–1B/C4预算/格式粒度、FP8/NVFP4存储模拟、额外secondmoment及6–35%有限实现overhead/全搜索费；不采原生低位kernel、净速或全域收敛。OpenReview旧challenge会话不重试，arxiv v1原件可用不冒content禁读；未核代码/复现，PRE/SAVE/selfread/sole POST以后到canonical计。

- `SF-2026-ARXIV-2607-07884` — Daily2026-07-11补Jul10，2+1+2=5；exact-v1 §2–3必要，root R10/R17 Source/完整PRE通过后实际保存外推段后单段。正平衡初始化/平方损失/scalar linear与r>0支持限定，局部稳定v有限步最优分开；未核全特殊函数证明/代码/复现，实际POST以后到本日REVIEW为准。

- `SF-2025-ARXIV-2511-15572` — Socrates，Daily2025-11-21补Nov20；§266/R253事前2+1+2=5，§271/R255 exact-v1 S2–5/式1–9/T1–7标准必要，仅strategy1同末端lifted feature监督/部署双consumer gap深入。保逐图rank非共同subspace、SEP换基反例、线性rank/folding条件、standalone/宽度/teacher对照反侧、strategy2 transition未闭与全部费用，不采唯一encoding因果/完整recipe/净速。未核全A/B曲线/图像素/代码或复现，真实PRE/SAVE/fullselfread/same sole actualPOST以后到为准。

- `SF-2025-ARXIV-2511-14917` — Daily2025-11-21补Nov20；exact-v1 S1–4/Methods/A.2/A.3/B.1/B.2与PDF p7/8/17/23/35原像素，2+1+2=5，仅inputcurrent低通差补偿→实际教学更新与教学/储存角色分责gap深入。保原tracking定理直接反例、低通二阶符号/complexmemory更新未齐、局部错配爆炸、test选择/微步预算与全部积分/反馈/sensitivity费用，不采全域perfecttracking、exactmemorygradient、LLM净速或生物实证。未核其它全部附录/曲线像素/源码或复现，完整PRE/SAVE/fullselfread/same sole actualPOST仅以后到本日真实层。

- `SF-2025-ARXIV-2511-16664` — Avicenna，Daily2025-11-22补Nov21BJT；事前2+2+2=6，exact-v1 §2.1–5/§3/T1–5及结论，标准后仅预算router/nested共同训练→训练见budget切出的具体gap深入。保Mamba结构约束、hard/soft mask实施未认证、采样反退、追加tokens混杂、估算baseline与权重/运行状态分账；不采360x/7x墙钟、任意budget/Pareto/恒定总内存或SLO。未核代码/硬件复现，完整PRE/真实SAVE/fullselfread/sole实际POST只以后到事实，不预签。

- `SF-2025-ARXIV-2511-14981` — Daily2025-11-21补Nov20；exact-v1 S3–6/AppA/B与C.3，2+1+2=5，仅featureonly backbone/CE head梯度分责与label-dependent teacher层配对gap深入。保标准选层更好/不收敛反侧、经验Q/packing维数与PCA非语义真值、ARI分母/优化器预算及全部几何搜索训练费，不采无标签、全featureloss实现recipe或大LM普遍结论。未核全图像素/其余全部C/源码或复现；完整PRE/SAVE/fullselfread/same sole actualPOST仅本日canonical后到真实层。

- `SF-2026-ARXIV-2606-32000` — Daily2026-07-02补Jul01；exact-v1 §3–5必要，2+1+3=6；只centered activation norm-v-局部优化几何，保preactivation/increment身份、低target向外/下降非总抵消、local-linear高norm与Fisher非Hessian，P97/10M/不同baseline/全费。未采完整附录证明或普遍grok因果；writer必要/root R21与完整PRE核，SAVE/selfread/POST以本日actual层。

- `SF-2025-ARXIV-2511-11092` — Maxwell，Daily2025-11-18补Nov17；[LinearPC exact-v1](https://arxiv.org/html/2511.11092v1)§2–6/式1–20/必要caption，2+1+2=5，仅固定W/clamp下residual-vsource与边更新消费者gap深入。保edgewise-vnodewise目标、rank/适当步长、weightdependent子空间、batch相消/部分edge零非整网永停、最优LS toy非实际inference及全部求解费；不采普适θ阈值/非线性或所有PC/BP等价/LLM加速。未核全A/B/C/像素/代码/数值复现，全文PRE/原稿SAVE/fullselfread/sole实际POST只以后到真实层计，不预I/DAY。

- `SF-2025-ARXIV-2511-14282` — Cicero，Daily2025-11-20补Nov19BJT；[VAR exact-v1](https://arxiv.org/html/2511.14282v1) sole R353复用有效AB后事前2+1+2=5、R354 S3/4与分调用S5–7/A2.SS1/A2.SS4、R355原Fig6像素及current v2仅S3澄清由writer完整消费，仅训练reciprocal magnitude-dispersion→one-shot mask consumer gap深入。保sqrt(w²+1e−8)-v图abs/ndim>1与population variance+eps1e−8、全零等幅驻点/scale增幅非相对重要性、固定权重deterministic非额外独立noise；v2 May15UTC纠正旧May14且不回填后版LLM。SVHN-SGD/ dense退、λ增var却ViT80%/CNN96%更差、Eq7–9factor2常数未采/光滑驻点非剪后保证及全部费保。主200ep/B128(seg64)/CNNλ1e−5/ViT1e−2、4A40每model单GPU(原40GB字段未擅修)/momentum.9；Hessian300ep/B1024不同，segLR/ViTstep冲突、precision/seedCI/全调参墙时peak/剪后layout-kernel ND。不采通用稀疏鲁棒/无损/净速，未读全部Appendixproof/v2LLM/图3像素/源码或复现；完整PRE/SAVE/fullselfread/solePOST只后到真实层，不预签。

- `SF-2025-ARXIV-2511-14302` — Cicero，Daily2025-11-20补Nov19BJT；SAM-Fed exact-v1本日既验AB/Server/Client/Alg1/Eq1–4复用，sole R358追加前2+2+2=6、R359仅S3–5/另调用S2.T1/T2/p10.1由writer完整消费，仅adapted teacher-vlocal student共识/异议选hardtarget→weightedCE gap深入。保公开标签、共同错/置信非跨模型校准、teacher一次-viteration未齐、异构HSSF RC/RF借用-v同构FedAvg与全部费。四client ISIC2694/public100/private200/400/800/1194、polyp public380/private300/612/396/1000、.8/.1/.1、384²，hetero18/34/global101、homo34，AdamW1e−4/SAM冻结vision-prompt encoder/LoRA r16-alpha32-drop.1/6.65M；variant/prompt/HWprecision/B/rounds/localep/实际标签比例/seedCI/fullteacher与comm-wall-peak ND。ISIC C2Dice76.52<77.91/C4HD9531.55>30.35、polyp C1Dice64.85<66.35/C472.17<72.82/C3HD9544.62>25.30，homo C333.26>27.36；Avg人口/HD95原%未擅修，无独立三组件消融。不采唯一因果、零标签/小驻留、临床公平/隐私安全，未看Fig2像素/可选源码或复现。完整PRE/SAVE/fullselfread/sole实际POST仅后到真实层，不预签。

- `SF-2025-ARXIV-2511-14721` — Cicero，Daily2025-11-20补Nov19BJT；[AdamHD exact-v1](https://arxiv.org/html/2511.14721v1) sole R325事前2+1+2=5、R326 §3/另调用4–5、R327仅774M Fig2c/3c实际像素及T1算术由writer完整消费，仅Huber bounded-decay双更新/阈值消费者gap深入。保Euler旧theta-vpostAdam prox/固定δ局部非扩张非全算法、delta0无正则/大权重较L2弱/非exact0，per-tensor归约/EMA/分片全费；不补实际c/beta0/分支/预算。8A10080GSXM4/NVLink、bf16/FP32master、FineWeb15T非训练tokens、GPT2 seq1024/GPT3 seq2048/globalclip1/LR6e−4→2.5e−4/700warmup与参数组原配置保；globalB/actualsteps-tokens/并行度/独立CI/fulltime ND。六项均值AdamW34.4667/Lion34.5167(印34.90)/Sophia34.3417(印34.52)/AdamHD36.9733不改原表，100K-v200K非wall2倍，GSM8K<1%。不采norm/outlier鲁棒、全算法稳定/更强大权重稀疏/20–30%HBM或同费因果，未核其它6面板/代码/实训。完整PRE/SAVE/fullselfread/sole实际POST只据后到真实层，不预签。

- `SF-2025-ARXIV-2511-13945` — Cicero，Daily2025-11-20补Nov19BJT；[exact-v1](https://arxiv.org/html/2511.13945v1) sole R94首次§3–5/T1–8/A–B必要设置及R95 current-v2具名grammar/mask域由writer消费，2+1+2=5，仅符号预热内部参数→discard符号接口→付费图像训练gap深入。保冻结lookup/position与移交身份、训练曝光非unique图像/FLOP替代、WW分类及mask冲突、structure/时长/迁移反退和完整生成/预热/选参/图像训练费；不采Chomsky因果/唯一recipe/stack算法或通用视觉训练替代率。ImageNet ViT-B/小集ViT-T主训练各300epoch，另ImageNet ViT-B向小集fine-tune50epoch，GPU/precision/seedCI等ND；未核像素/代码/复现，完整PRE/实际SAVE/fullselfread/same sole POST以后到真实层，不预签。

- `SF-2025-ARXIV-2511-14238` — Cicero，Daily2025-11-20补Nov19BJT；[WeSTAR exact-v1](https://arxiv.org/html/2511.14238v1) writer§114事前2+1+2=5、§115–117首次§3/式1–8/§4.1–4.4/T1–6/结尾与PDFp5对应pair小段，sole R166必要独核；仅global+instance归一伪depth→ordinal关系→LoRA参数锚/原读出gap深入。保全局分支仍在/局部不保跨object尺度、EMA/mask非真值、ND sign/对齐/标签与评价协议不补recipe，原AbsRel分母/错误56.6%不默修。Sunny/WS/全量-vLoRA/归一反侧、source统计及预训人口权限分开。单RTX3090/b4/r8-alpha16/EMA.996/AdamW1e-4 decay/LR.1×BS/256/100epoch-30earlystop，precision/分辨率/各划分规模/seedCI/全墙时未披ND，全部底座EMA/SAM2/弱标/适配选参回归费保。不授通用几何/无遗忘/净速或安全，未核全图像素/未提供Appendix/源码或复现；完整PRE/真实SAVE/fullselfread/same sole实际POST以后到层，不预签。

- `SF-2025-ARXIV-2511-14710` — Cicero，Daily2025-11-20补Nov19BJT；[F2BMLD exact-v1](https://arxiv.org/html/2511.14710v1) sole R234事前2+2+2=6，R235/238首次§2/4–8与R241PDFp15–17/固定SHAe6f13c808e55e777334bdd7946292e7e87612ebd learner必要inner/outer/noise函数、R242–243仅Lemma5.8具名反侧由writer完整消费。仅测度/entropy双层→ordinary/tilde差值→λ优化-vprojected统计链gap深入，不重授已有双内penalty。保tuple反序原印/当前correctsign但Adam且noise注释、σ口径/平方affine例错/未核全proof、boundedfeature/LSI与finiteN/离散/slack条件、KL-Barron/closure投影范数非真因果或普通Adamglobal。Cartpole仅OPE/轨迹非i.i.d/b32-v1024/inner10×outer50000与全费，HWprecision/data量/episode/seedCI/完整墙时ND；未核Fig1像素/DQN全仓/复现，完整PRE/SAVE/fullselfread/solePOST只真实后到，不预签。

- `SF-2025-ARXIV-2511-14276` — Cicero，Daily2025-11-20补Nov19BJT；[exact-v1](https://arxiv.org/html/2511.14276v1) sole R76/77首次标准必要§2–5/T1–4/A及B人口说明、v2具名人口/计时与固定commit必要函数由writer消费，2+1+2=5，只context-predictor→row表示/独立consumer与support权限gap深入。固定代码`c047bb878a9298626a1aec8ff228aec708e2679c`不是public时间/历史实跑证明；保train-v-train+test X、outer y分责、TabPFN列自监督、TV/outlier与TabICL监督双向反侧、outer split/择参及全预处理/抽取拟合/重嵌费。人口27/19/6/7及后版改动、非同计时边界不授精确倍率/全排名，未核其它路径/像素/运行复现。完整PRE/真实SAVE/fullselfread/same sole POST只本日后到事实，不预签。

- `SF-2025-ARXIV-2511-10962` — Maxwell，Daily2025-11-18补Nov17；[LEMUR exact-v1](https://arxiv.org/html/2511.10962v1)§3/4/5/AppA全部必要，2+2+2=6；仅更新encoder的部分刷新featurebank-v当前梯度/跨worker同ID与服务消费gap深入。保派生OCR/ASR文字非原生全模态、旧feature无全历史当前反向、allgather/join非全bank/反向证书、.95cos/覆盖非质量、20%抽样退步和QAUC/短长贡献/online.843口径冲突及全费；不授无损端到端/全局新鲜或全部服务免encoder。未核实现/像素/工业复现；完整PRE/窄SAVE/fullselfread/same sole实际POST只后到真实层，不预I/DAY。

- `SF-2025-ARXIV-2511-10859` — Daily2025-11-18补Nov17；PAZO exact-v1 §2–6/AppA1与C1–3/表2–13采用相关全部方法/设置/反侧，2+2+2=6，仅FOpublic-v-ZOprivate的混合/子空间/择优消费者gap深入。保norm匹配非均值无偏/GGᵀ非任意正交投影、私有词表/公开资格与额外访问不由update DP覆盖、Tiny初始化冲突/高epsilon反退、16×挑对照/单iter非全费；不采全收敛rate或端到端隐私证书/普遍净速，未核全AppB proof/代码/accountant或复现。全文PRE/现场位核/SAVE/fullselfread/同sole实际POST以后到canonical为准。

- `SF-2025-ARXIV-2511-05187` — Daily2025-11-11补Nov10；[exact-v1](https://arxiv.org/html/2511.05187v1)§2–5/7–8/A必要，2+2+2=6，仅同θ control残差校正/cheapgradient接口。保独立固定预测器、ρ/κ/全费、rank存在性独立反例、f边界及实测ViT非LLM；原MathML f*根号已核，未核代码/图像素或训练复现。完整PRE/SAVE/fullselfread/同solePOST只本日canonical，不预日级。

- `SF-2025-ARXIV-2511-04981` — Daily2025-11-11补Nov10；[DeepProgressive exact-v1](https://arxiv.org/html/2511.04981v1)sole R27首次必要由writer完整消费，2+2+2=6。R40拒泛NC后仅浅起点/一次扩容、初始化与WSD剩余tokens具体差额；保copying_zeroL非全FPI差、4.5差上界未证、有限配置/完整校准与全路径费用，不授无损/Pareto普胜。未核代码/复现；完整PRE/真实SAVE/fullselfread/same solePOST只本日canonical后到事实，不预日级。

- `SF-2025-ARXIV-2511-04766` — Daily2025-11-11补Nov10；[DARN exact-v1](https://arxiv.org/html/2511.04766v1)§3–4/A–D必要，2+1+2=5，样本scalar联合dropout/featuregain具体差额。保relaxation未齐、正Var方向/非跳算、surrogate非global、frozen/fullFT与短run/单seed/反退及全费；未核实现/复现。完整PRE与真实SAVE/fullselfread/same solePOST只本日canonical后到事实，不预日级。

- `SF-2026-ARXIV-2611-04449` — Daily2026-11-05窗Nov04，[exact-v1](https://arxiv.org/html/2611.04449v1)，3+2+3=8；首次必要复用SOURCE_SLICE §04449，helper nov05_source_slice S9唯一采用/actualowner/完整PRE通过，按RMS floor收窄窄SAVE。只采near-zero readout→PreRMS→globalnorm/fresh-update链，保位置/BOS/convbias、stale momentum/decay、FP64临时copy与rescaled短测/主训不同、GateFloor非无损修复与有限模型反侧；未核实现/复现。本人自读及sole actualPOST按后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-04897` — Daily2026-11-05补Nov04；nov05_source_slice首次必要exact-v1 §2.1/3–5，2+2+2=6，正确性受影响域深入；仅backward-consumed producer closure/非加性save收益及step-peak联合预算。保alias/inplace/replay隔离、random/leafmutation拒绝、opaque可见性/mandatory、approxfrontier、重算时间不等step及更多memory代价，不授全局最优/任意effect安全或全训练bitexact。未核代码/复现；nov05_independent_slice REVIEW_SLICE S2–S3必要/actualowner/完整PRE通过，本人窄SAVE/局部自读后待同sole actualPOST，不预DAY。

- `SF-2026-ARXIV-2606-25971` — jun26-a，Daily2026-06-26补Jun25；原2+1+2=5，既成日门/准入/current notice复用；exact-v1 §2–4.2/6、AppA Alg1–2/F T3必要。仅球面方向/行列gain与fused weight分责；保归一update/radius及近零gain原实现bug、matrix组LR与其余组/CompleteP未闭、baseline warmup、v1仅loss及GH200 sharding/timing口径，全部状态/变换/调参费近文。不补统一recipe、精确角速度/任意token-batch LR或2倍净速；未全读B–I、未核code/运行。root R84原单段PRE及精确窄位后真实SAVE，完整新增/两肩/本注自读后交source_b唯一非writer actualPOST，不预I/DAY。

- `SF-2026-ARXIV-2606-26050` — jun26-a，Daily2026-06-26补Jun25；2+1+2=5；exact-v1 §3–5/T1/Eq1、AppC–F/T4–5/H必要；仅stationary规则retention/control与翻转、跨cue补证分责，保corpus/tokenizer/LR联变、p645-invalid/threshold/CM-gate、救援窗口/单规则及全部费用；不采AppI电路因果、critical-frequency定律、不可逆或所有模型外推。未核代码或复现，quarantine未读不作已成复现。root R62实际owner/PRE并授本窄位；实际SAVE、完整新增/两肩/本注自读后交root唯一POST，不预授I。

- `SF-2026-ARXIV-2606-25975` — Daily2026-06-26补Jun25；Tensorion [exact-v1](https://arxiv.org/html/2606.25975v1) §3–5/Alg1/Tables1–2/Limitations、AppA采用相关完整证明/E.1/F/G实际必要，2+1+2=5。仅unfolding-family dual relaxation与fixed-shape NS分责；保随机upper bound非真实最优、Table1 offline反侧/online差额未统计分清、Table2损失/精度及schedule/WD混杂、CV非LM与全部GPU-hours。不采用§4.5 gradient-convolution等价、科学应用附件或任意收敛；未核代码或复现。root R57完整PRE通过，jun26_source_b仅按窄授权保存并完整自读；实际POST待root，不预整日完成。

- `SF-2026-ARXIV-2611-01216` — nov04_admission_calibration，Daily2026-11-04窗Nov03，2+1+3=6，估计目标反证域深入。本人首次必要实读[AdamTDRanking exact-v1](https://arxiv.org/html/2611.01216v1)§2–4.3/4.5、§5.1/5.2.3/§6、8.2首阶证明、10.1最小Markov/iid对照及10.3–4标准阻尼反侧，slice30-01216原件；仅自适应scale与方向共享样本移动线性TD root、同样本/跨lag分责与半effective-gain首阶抵消代数。保有限混合链/有界非退化feature、sqrt内epsilon、衰减参数步长和未知局部basin条件；不采library Adam/变化policy全局收敛、全部高阶余项或CLT/实用CI保证。保更久暴露残差、标准阻尼indicator两run仍−9.3%、close-pair不等best选择改变、三run可退与全部额外fit/状态/联合误差/LSTD参考费用；硬件precision墙钟于所读域未披。未全8.3高阶或CLT证明、应用附件、代码或复现。root实际owner/完整原稿窄PRE通过，本人仅指定单段+唯一marker/本人注真实SAVE；完整新增、直接两肩与本人注已自读，实际POST待root，不预I或DAY。

- `SF-2026-ARXIV-2611-02052` — Daily2026-11-04窗Nov03，3+1+2=6纠错深入。消费root唯一首次必要[root29 exact-v1](https://arxiv.org/html/2611.02052v1#S2)：§2–3 scalar gauge/链式梯度与§4反侧、B1坐标、D1裁剪和G必要域，不重复Methods；仅函数保持的Q/K互逆scalar与raw参数梯度仪器决策分验，不采未全文核证明的完整quotient公式。保head/GQAgroup/RoPE条件、有限精度forward容差、input/mask/Taylor非同rawgradient、GPT2large翻转反侧及全部制备/重评分/训练费用，不授productionDP或utility优越。root实际owner与精确refine PRE后nov04_admission_calibration仅授位真实SAVE，完整修改工程段/直接两肩/本人注自读、限定diffcheck；实际POST待root，不预I。

- `SF-2026-ARXIV-2611-02688` — Daily2026-11-04窗Nov03，2+2+2=6。root R103首次必要exact-v1§3–4/Conclusion/B/F指定域由作者消费，不重复Methods/未读收敛证明；R107 actualowner/拟段窄授。只FO方向由训练端持有、forwardpool读dampedGNB scale，保非真实Hessian/sharedbatch-label协调gap、deterministic无momentum理论与staleEMA分离、criticalpath排pool/真实4+4非同四卡预算、小batchstep≠tokens及2q/全部费。不授部署recipe/servingSLO，未核code/复现。已SAVE，完整新增/两侧/本人note自读后交唯一root actualPOST，不预DAY。


- `SF-2026-ARXIV-2610-41074` — Daily2026-11-03，2+2+3=7；exact-v1必要Source/R107 actualgap已独核，仅outputrule×fw/bw rounding位置×future-response/covariance资格，严格1段+本人note；保Gaussian/admissibility/计费非硬件与反侧。root精确窄位SAVE，完整自读后送唯一actualPOST，未核代码/复现。

- `SF-2025-ARXIV-2510-27540` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27540v1) §1/2核心实际读、R86 §2–5必要/直接反侧复用，2+1+3=6，仅averaged+非空fixedset+localerrorbound的残差资格差额深入。保PSD统一界合法反例/约束零空间、Prop5与Alg2/完整projection条件未闭、局部域不可自证及全费；不授实际神经优化收敛/精确recipe。未核代码/运行或训练复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2026-ARXIV-2611-03633` — Daily2026-11-04窗Nov03，3+2+2=7；[exact-v1](https://arxiv.org/html/2611.03633v1) §2–4/C1–3/D4/B2.1必要由root R59首次实际读，作者消费后另作actualowner，R65授11137后/clipping前窄位后真实SAVE。只预训optimizer×数据预算的有限新旧lossfrontier反转及MSR读口条件，保mixedoptimizer/后训集合/小规模与网格、一步exactpolar-vGD非AdamW、AUC非全argmax/median关联、replay/EWC推迟且反回及全费。未核F全lemmas/code或复现，不授大模型阈值/永久AdamW优胜/安全保持；实际POST见本日REVIEW，不预DAY。

- `SF-2025-ARXIV-2511-02757` — Curie，Daily2025-11-06补Nov05；exact-v1 §2–5/Alg1/Eq2–8/T1–4、AppA3/A4/B/C2–4必要，2+1+2=5，仅history-conditioned扰动二阶矩/平均更新与buffer成本分责深入。保aligned非幅度无偏、θpi2存在setting非任意angle保证、Gaussian/finiteλ与理想sphere分开、任务退步/显存/OOM及全费；不采完整收敛/实现recipe，未核代码/全像素/复现。完整PRE/SAVE/完整自读/solePOST依本日canonical后到真实层。

- `SF-2025-ARXIV-2511-02183` — Curie，Daily2025-11-06补Nov05；exact-v1 II/Alg1/Eq7–10、III Thm1/Cor1与Lemma2–4直接采用域、IV，2+1+2=5，仅观测位置/条件独立及kernel矩的oracle差额深入。采用域主动收窄为给定历史新噪声独立，不把原无条件独立扩成adaptive保证；保xi=r反侧、clip偏差、仿真beta域不符与2m查询全费。不采完整高概率regret证明/recipe、NN收敛或净速，未核全证明/图像素/代码/复现。完整PRE/实际SAVE/完整自读/solePOST依本日canonical后到真实层。

- `SF-2026-ARXIV-2611-03438` — Daily2026-11-04窗Nov03；旧CVPR2026家族的重要实现修订，不重复评分。[当前exact-v1 AppB](https://arxiv.org/html/2611.03438v1#A2)与旧作者PDF p5 Eq5及当前§4/5版本人口必要，root R25/R29准入/受影响必要/actualowner通过后窄授真实SAVE。仅legacy gate多权重范数幂与新旧checkpoint资格，不重计旧alignment贡献；保非零/epsilon未核、†旧/无†新及无†legacybaseline差别、非完整factorial与全费，不采修复唯一因果/普适免正则。未核代码/复现；实际POST以本日REVIEW为准，不预DAY。

- `SF-2026-ARXIV-2611-03344` — Daily2026-11-04窗Nov03，2+2+2=6，正确性反侧深入。[exact-v1](https://arxiv.org/html/2611.03344v1)必要域由root首次实际读并存本日REVIEW R16，作者消费该层、不冒称同附件亲读；作者已实际比较Ch28 owner与完整邻接，R19窄授后真实保存。仅scale信息支持与默认/严格选项差额；保≤31位置residue/sequencewide dQ、exact仅batchedcausal、selfeval leak/call≠step/ARC-C退及全费，不采默认packed exact、全4bit通用无损或headline净速。未核代码/复现；实际POST以本日REVIEW为准，不预DAY。

- `SF-2026-ARXIV-2610-41104` — Daily2026-11-03窗Nov2；[exact-v1](https://arxiv.org/html/2610.41104v1)必要核心/评价/直接反侧详本日canonical E2D。sole reader R15/R16 Source与R35 actualowner通过，root按B2D双锚仅授本两段及本人note。只采已核最小接口/边界，保直接反侧与完整费用，不授理论/性能/生产保证；未核代码或复现。actualPOST待本日REVIEW，不预DAY。

- `SF-2025-ARXIV-2510-27156` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27156v1) §2–5/Alg1/Def3.1/Lemma3.2/Th4.1必要，2+1+2=5，独立机制gap深入。仅部分Moreau/保f prox的块更新与平滑/步长误差分账；保弱凸/Lipschitz、满行秩回转与sigma_min、原定理漏条件/常数争议和CPU小例/不同停止量/penalty全费，不采任意A精确rate、全局最优或LLM净速。未核全证明/代码/复现；PRE/SAVE/全自读/sole actualPOST只据本日canonical真实后到，不预签。

- `SF-2026-ARXIV-2610-38277` — Daily2026-10-31/Oct30，2+2+2=6；root R32实际读exact-v1采用核心/评价/直接反侧，currentnotice/Fri30及当窗v1核；作者复用有效必要，仅actualowner具体差额深入。正文保权限/数值/人口与全费，不授通用安全、完整实现或生产SLO；未核代码/复现。root窄授后真实SAVE，作者完整新增/直接双侧/本人note自读后一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-38598` — Daily2026-10-31/Oct30，2+1+2=5；root R37实际读exact-v1采用核心/关键评价与直接反侧、uniquev1/currentnotice/Fri30核，作者复用必要，actualowner具体gap深入。采用域/反侧/全费近正文，未核可选源码/复现，不授完整安全/质量定理或生产SLO。root精确双锚窄授后真实SAVE，作者完整新增/直接双侧/本人note自读后一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-38331` — Daily2026-10-31/Oct30，原2+2+2=6；root实际读exact-v1 §4–5.2/6setup/6.2–6.3/7及uniquev1/notice/Fri30组，作者复用其必要域，不冒称同附件亲读。仅表示侧KL梯度/共享head与head hardCE分责，target数/权重/通信、scale反侧及全费近正文，不授全模型优化等价或免费速度。依root窄授真实保存、完整新增/直接双侧/本人注自读，待一次实际POST，未核实现/复现。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-24461`，Daily2025-10-30补Oct29，2+1+2=5具体gap深入；exact-v1 §3–5/App8.1–8.4必要R227。仅真实spikeforward/宽度代理backward/reward调节与burnin数据支持分责，保normalizedsigmoid k>=1不授surrogate>=true/signedbias>0、cos0非iid/探索因果；主500-N与伪码twarmup未闭不补recipe。T4无BC仍334/412与15x仅threshold，真机trajectory.24劣ANN.21/oscillation、9.7e-5mJ仅原语估/漏编码外围，全部guide/replay/BPTT/调参回归费保。未核视频/源码/实芯能耗/复现，不授无历史/全胜/安全或通用梯度定理，完整PRE/SAVE/自读/唯一POST据实际后到层。

- `SF-2026-ARXIV-2610-37934` — Daily2026-10-31/Oct30，原2+1+2=5；root实际读exact-v1 §3/5/E/F及current唯一v1/notice/Fri30日组，本作者复用必要层，不冒称同附件亲读。仅diagonal与UV分责/周期merge-reset支集差额，rank上界、异LR/精度、Full下游反侧与实际wall开销近正文；未核实现/复现。作者依root双锚窄授真实保存并自读完整直接双侧与本人注，待一次实际POST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-37842` — Daily2026-10-31，exact-v1 §3–7/B.1–B.6，2+2+2=6，数据受限U/N/R/M及hyperparametertransfer具体gap深入。保N排embeddings、概率ensemble/seed-v-snapshot、calibration/validation、固定M超参假设、调参alone反涨与训练估价之外全费；不授通用scaling律或生产净费效，未核code/复现。root首次必要通过并授repetition段后两段/本注，实际SAVE/完整直接双侧自读后POST据本日后到记录，不预签。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-37719` — Daily2026-10-31，exact-v1 §2–5/9及B测量边界，2+2+3=7。仅同anchor/corpus的Fisher-JVP相对null工具与训练/master/storage分责；不采未读DARE结论或能力效率、预训无效/全局loss保证。保重尾/有限模型种子/单1Bstage复跑与完整费用，未核代码/复现。root首次必要/date/currentnotice通过并授Adam状态后两段/本注，实际SAVE/完整直接两侧自读后POST按本日后到记录，不预签。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-26792` — Daily2025-11-01补Oct31；exact-v1 §2–6/B/C/F/G/H必要，2+1+2=5，辅助任务未掌握/初始化与混比/阈值反侧具体gap深入。保heldout a,c非自由rollout、有限modulus/52M、PCA与V-slice非唯一因果、整数op估价/预训链与全费；不采实践PRNG攻破、课程普遍必需或复杂度下界。未核图像素/代码/复现，必要/PRE/SAVE/POST只本日实际层。

- `SF-2026-ARXIV-2610-37225` — Daily2026-10-29，2+1+2=5；复用R51首次必要，作者核§3.2与现SOMA/邻段actualowner。主LG Oct28new1431+唯一v1/无notice；单段保旧momentum扰动/一次perturbedgrad，exactpolar/条件无偏/光滑与horizon-dependent步长理论不移实践NS，平均stationarity非泛化，image10seed非LM。root授SOMA后单段+本注，SAVE/全自读待actualPOST；未核实现/复现。 后到行政同步：root R59 实际POST现已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2026-ARXIV-2610-37647` — Daily2026-10-29，2+1+2=5理论采用深入；首必要root R28 [exact-v1](https://arxiv.org/html/2610.37647v1) §3–5实际独核复用，作者仅核拟采§4.1与actualowner。保nonzero/bounded/常LR、exactcurrentgradient无momentum定理与实践分责/AdamP关系，tokenloss拟合非walltime及全费；root已授本窄位，R31实际完整新增/双侧/本人注POST通过。未核代码/复现。
- `SF-2026-ARXIV-2610-37062` — Daily2026-10-29，2+1+2=5稳定性深入；复用R42首次必要，作者仅核§3.1/3.2采用式与rowEMA/MuonGS实际owner/完整邻接。主LG Oct28new1442+唯一v1/9pages Comments无notice；postNSenergy衰减不等stablerank/reliability，保逻辑矩阵/实际投影写回、LRrecipe混因/无uniformshrink控制、两spike未救与全费。root授05491marker后两段+本注，已SAVE/全自读待actualPOST；未核实现/复现。 root R52实际完整新增/双侧/本人注POST通过，原待核仅历史过程；窄位已释放。

- `SF-2026-ARXIV-2606-25086`：Daily 2026-06-26 补 Jun25；v1 §2.1/2.3/3/4/5，2+1+2=5。返回对象/训练回拉分责，简化理论非 Adam 保证，保权重副本与 single-seed 边界；未核代码或复现。root R8 首次必要 Source/owner/PRE 通过，实际 POST 待核。

- `SF-2026-ARXIV-2606-21497`：Daily2026-06-24补Jun23；作者§18必要Source与root R39独立必要/owner/逐字PRE通过，2+1+2=5。仅层级条件状态与局部信用分责，保Markov/条件分布可得、Gaussian/Taylor近似、PPL反退及非fused计时界。未核代码或复现；实际SAVE/完整邻接自读后交sole actualPOST，不授DAY。

- `SF-2026-ARXIV-2606-20381` — Jun20补Jun19；v1 §3–5/Eq1–7/T1–3/§7/B/C必要见A122，原3+2+3=8。只RHT后grid相容与recipe联合控制，保localuniform/no-clipping/interiorbin、incoherentresidual/小δ、调好E2M1基线、BF16残差和fusedquant非全训/native支持；未核代码/硬件/复现，PRE/SAVE/POST以后到。

- `SF-2026-ARXIV-2606-20075` — Jun20补Jun19，原5分，exact-v1 §3–5/7/A.1/D.4必要及原同ID监督差额深入；只采用progressive trajectory与MSE/reconstruction的权限差别，保reset/peak口径、probe下界与因果/scale限制及全部费用；不采MI严格accuracy定理、MSE普遍无方向约束或推理期自动reset。未核代码/复现，实际SAVE/POST待后到。

- `SF-2026-ARXIV-2606-19827` — Jun20补Jun19，exact-v1 §2–4/完整T2–4必要见A94，2+1+2=5；只encoder参与featurebin target共同演化与ordinal/categorical分责，不授均衡全局树、完整动态head实现或医疗/LLM迁移。保HFC未split、PT/EOL反侧、监督validation选架构/参数与10seeds/single4090/1000ep及全费；未核代码或复现，整体PRE/真实SAVE/自读/POST以后到为准。

- `SF-2025-ARXIV-2510-13680` — Daily2025-10-17补Oct16；exact-v1§2–6/A2采用文字/C1必要，2+1+2=5，只采basis/gradientnoise/曲率幂解释的条件边界。理论期望二阶矩非真实EMA+momentum，Gaussian平方/B1与chosenbasis/logistic特定init等假设不省；10seed小合成/A100、basis4096与gradientbatch另费，不认证未展开全proof/任意LLM或fullcurvature；未核代码/复现。PRE/真实SAVE/自读/actualPOST据本日canonical后到层。

本人注：`SF-2025-ARXIV-2510-14657` — Schrodinger，Daily2025-10-18补Oct17；exact-v1 §2/Eq1–5、§3.1–3.3与Discussion必要，2+2+2=6，局部去相关与BP/融合发布差额深入。保10%ImageNet/ADE/五初始化、decoder不稳、validation差异/每epoch慢与阈值时间分账，不授去BP/工业全域或通用能耗。未核代码/复现；PRE/SAVE/完整自读/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-14865` — Schrodinger，Daily2025-10-18补Oct17；exact-v1 §2–6/§7必要，2+2+2=6，具体时机×比例×累计曝光的归因gap深入。70–410M Pythia/C4/128B及五seed SFT局部；保纯domain不同起点、CKA关联/C4 proxy与全费，不反投v2强plasticity结论、不授任意规模配方。未核实现或复现；实际PRE/SAVE/自读/solePOST见本日canonical。

- `SF-2025-ARXIV-2510-14751` — Schrodinger，Daily2025-10-18补Oct17；exact-v1 §2/Eq1–13、§4/Table1–3，2+2+2=6，具体摘要目标接口gap必要深入。仅prefix→未来词袋/反向teacher target与部署分责，保非iso-compute/3B与8B排序及GSM8K反侧，不授免费/规划/推理提速。未核实现或复现；实际PRE/SAVE/自读/solePOST见本日canonical。

- `SF-2026-ARXIV-2606-15832` — Daily2026-06-17补Jun16；exact-v1官方HTML由urllib恢复，S2/Ass1–4、S3完整Alg1–2与regime理由、S4/T4有限必要，原2+1+2=5，仅group估计/耦合localrefresh/active共享drift差额深入。保平均光滑/二层差分相似、O(n)份d维state、Alg2字面触碰全组、合成logistic/缺全refresh实测与全量诊断费用，不授精确率/PL/LLM显存或墙钟；未完整核3.1–3.2定理/C/D含D1等价证明、图像素/实现或复现。root§126有限必要/actualowner/完整三件PRE通过，按窄授真实保存，完整自读后root§127 sole实际POST通过，窄位释放；仅行政同步不重POST，未DAY。

- `SF-2026-ARXIV-2606-15702` — Daily2026-06-17补Jun16；exact-v1 §2/3/Lemma1–2/4–5采用域/Ass1–2/Alg1–4有限必要，原2+1+2=5，仅ball/regularized幅度与outermixednorm跨block预算差额深入。保伪逆/零方向、globalmixed光滑与无偏covariance/独立batch、未知理论常数、stationarity非泛化与全费，不授精确率/任意LLM或实测胜出；未核全§6证明/外引/实现或复现。root§123有限必要/actualowner/完整三件PRE通过，按窄授真实保存，完整自读后root§124 sole实际POST通过，窄位释放；仅行政同步不重POST，未DAY。

- `SF-2026-ARXIV-2606-15268` — Daily2026-06-17补Jun16；exact-v1 §2/3条件与Cor3.1–3.3/3.1/4.1–4.2及直接Limitations有限必要，原2+1+2=5，仅范数光滑性≠必须同几何、dualnoise/radius/budget分责差额深入。保凸/无偏矩条件、∞为logd近似/常数非一致、上界非实际排序、anytime/restart未验与Chinchilla额外深宽假设、全费，不采用精确新率/batch幂次recipe/非凸LLM保证；未完整核A.3证明/外引/实现或复现。root§113有限必要/actualowner/完整三件PRE通过，作者已真实SAVE并完整自读，root§116唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2510-06982` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06982v1)，2+2+2=6，Jason R103唯一必要S3–6/Eq1–7/Alg1/T1–5/A1/A3–5及R108 owner复用。仅episode固定mask/anchor merge/reset与稀疏optimizer状态；保Eq6 residual作fullweight使Delta0仍缩anchor，Eq5独立反例L=(phi−1)^2/Phi0=0/Delta.1/p.5/mu2，左.82<右1.01，非运行作者代码；uniformensemble非相关EMA。T3 RTX309024GB/PyTorch2.7.1/batch64 GM123.1ms>Full70.4/LoRA77.6且2.6GB>LoRA2.3，训练batch128/512另计，ID/OOD多反退与全部状态/训练/回归费保。precision/seedCI/SLO ND，不采强凸桥/完整EMA recipe/LLM泛化，未核代码/复现；实际落实见本日canonical后到层。

- `SF-2025-ARXIV-2510-07227` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.07227v1)，2+2+2=6，作者A66唯一必要S2/4/5/B配置/C实际Alg1/Dteacher/T10/G，Jason R83限定采用/直接反侧通过。仅结构子网搜索/权重初始化→denseSLM与总预算分责；保WikiTextfitness/12×2B筛3×10B、9.2x tokens非FLOPs、50B对10B设置、CE.2/FKL.8/T.9/top1024印式未闭、1.04B均40.88<1B41.06与389M KD平均/MMLU退步。L40搜索/预训L40或H200/KD四H200非统一硬件点，全部teacher预训/候选/训练与回归计费；不采完整recipe、biggerteacher总好/无损或SLO，未核代码/图像素/复现；实际落实仅本日canonical后到层。

- `SF-2026-ARXIV-2610-34566` — Daily2026-10-28，精确v1 §3–6及5.3–5.5，3+2+2=7，thresholded accumulator几何纠错差额；保saturating-intlatent等预算同效、4bit长期variance/未诊断divergence、restart/bestval选择与小模型/seed限制、FP remnant/activation未消除、CPU cap仅postsetup增量。未核代码/复现，不采全部训练3bit或wall-clock优势；必要独核见本日REVIEW。

- `SF-2026-ARXIV-2610-31859` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.31859v1)§II–IV/VI及相关VI写回/替代界首次必要，R154评分3+2+2=7。仅BF16实际trainable-writeback弱更新丢失vsmaster累积/step probe与LR/horizon消费条件；保E界当前权重/Adamβ与幅度搜索条件、Hubartifact非训练证、authors pinned审计非本人runtime、Smolscorer未过/shortschedule/低率undertrained/多硬件/两三seed、moments未独消融/高LR补偿未测。替代residual/stochastic未在该VLA实验验证，不授全域收益/安全训练或修复recipe；未索取私有logs/核源码/运行复现。原三件PRE/SAVE/selfread/solePOST按实际后到，不预签。

- `SF-2026-ARXIV-2610-31897`，Daily2026-10-27；exact-v1 §3/4.1–4.2/5.1–5.2，A.1–A.2/C.1/C.3/D.3/D.5必要方法/关键对照/直接反侧，2+2+2=6，仅weight L+blockS训练/近似I-SVD与EGAR预算交接深入；2:4/groupcontroller细节非硬N:M保证不采完整recipe。保局部重构非loss最优、trainingdense及缓存分解费、细block慢/粗块质量损、下游反退、8H1004%仅该step、FP16GPUprefill/FP32CPU/eagerpeak分测无KV与完整request。不采全局ADMM收敛/通用最佳block或E2ESLO；未核全部附录图像素/代码/kernel执行或复现，PRE/SAVE/selfread/solePOST仅后到真实层。

- `SF-2026-ARXIV-2610-31911`，Daily2026-10-27；exact-v1 §3.1–3.4/4.1–4.6/T1–5/A/B首次必要，2+2+2=6。仅dense-forward/importance-sampled backward与真跳tile/部署分责深入。保δ设期望数量非实际能量硬界、q>0条件/零贡献不作0除法、无偏非optimizer等轨迹或方差界、消融多旋钮/textδ退步和ASR发散、质量65K与timing8–32K非同点。未核图像素/代码/复现，seeds/CI未披露；整体PRE/实际SAVE/自读/sole POST仅据后到真实记录。

- `SF-2026-ARXIV-2610-32229`，Daily2026-10-27；exact-v1 §3–5/T2–5与配置首次必要复用，2+2+2=6，仅operator SNR/量化振荡/收敛排序及模拟非原生的有限差额深入。保14592/16128不同checkpoint、合成非真实梯度、DGE/clipping表文张力而不采用笼统SNR增益、单20B/小batch/短horizon及seed/CI未披露；不采原生FP4加速或净成本。未核代码或复现；PRE、SAVE、自读与sole POST仅据后到真实记录，不由本注预签。

- `SF-2026-ARXIV-2610-32562`，Daily2026-10-27；v1身份PDF §2/3/5/B1–4必要复用，3+1+2=6。只采固定encoder/目标构造下predictor容量影响已知共享因子的probe；保mask/pooling跨objective混杂、normalizedprobe5/6、untrained/raw反侧与非同FLOPs。R22必要独核通过；actualowner/PRE/真实POST只据后到唯一reader记录，不由本注预签。未核代码/复现。 R27整体PRE、作者实际SAVE/完整自读与R29唯一actual POST通过，本指定窄位已释放；仅同步既成状态，不重必要/POST或预DAY。

- `SF-2026-ARXIV-2610-32630`，Daily2026-10-27；exact-v1 §2–5/7/A–B必要复用，3+1+2=6。只采activehinge的std/var梯度裕度与epsilonfloor；保高权重NaN、monitornorm非方向、单seed epsilon、loss单位换算非原ImageNet复现和全费。R22必要独核通过；actualowner/PRE/真实POST只据后到唯一reader记录，不由本注预签。未核代码/复现。 R27整体PRE、作者实际SAVE/完整自读与R29唯一actual POST通过，本指定窄位已释放；仅同步既成状态，不重必要/POST或预DAY。

- `SF-2025-ARXIV-2510-06162` — Cicero，Daily2025-10-09补Oct08BJT；[TabPFN-Wide exact-v1](https://arxiv.org/html/2510.06162v1)R176唯一首次必要§3–4/Alg1/§5通用决定域/§6限制/AppA2–3/A6–7一次采用，2+1+2=5，仅synthetic-widening/CPT/旧域回归深入。保投影不增label信息、N形状/p0噪声印式未闭、输入接口/真实validation与旧域反退和全费，不引生物实质结果、不采attention因果/无遗忘或隐私。未核全图像素/实现或CPT复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-04202` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R152 exact-v1 S3–5/AppA全部必要，不第二Methods。仅row输入/weight主left方向signed batch诊断与测量身份；保u1翻号/重根/零范数、半空间非共线、SA1而谱norm下降解析反例、自由最终logit非全程、ReLU/meanfield限制、事后选层/误报阈值/控制未闭、FA与高lr FFN配置分开及全部离线采集/估计/通信费。不采必炸/通用提前量、自动调参或零费，强理论按R152具体新条件重开；未核图像素/代码/日志/训练复现，PRE/SAVE/POST仅本日canonical真实后到层。 root R159唯一actualPOST通过，指定正文/本人注窄位释放；本尾仅同步既成末态，不重正文/研究/POST或预DAY。

- `SF-2025-ARXIV-2510-04067` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R137 exact-v1 S3–6/T1–4/AppA必要，不第二Methods/不借current改版。只非空gold-rank人口与组内概率的经验CE分解/诊断资格；保H0可全错、C>1/负分量、固定V/空组/ties/topk截尾、分段常数非可微loss、T1反退/T2Δ误作R²、training split/跨tokenizer/offset/持出及全部统计拟合费用。不采只有EE真scale、零熵即准确、替CE或普遍停滞因果，强主张按R137具体条件重开；未核图像素/代码/重拟合或训练复现，R143整体PRE原稿后A138真实SAVE/fullselfread，root R145唯一actualPOST通过，指定窄位释放；仅同步既成状态，不预DAY。

- `SF-2025-ARXIV-2510-05491` — Cicero，Daily2025-10-09补Oct08BJT；[exact-v1](https://arxiv.org/html/2510.05491v1)§2.2/3–5/Alg1–2/T1–2/AppB必要由Galileo R29首备、作者一次采用，2+2+2=6。仅近似NS后row二阶/RMS与layout分责；保精确正交反侧、global/local RMS未闭、通信/峰值、总步反增与全费，不授condition保持、通用收敛、半全显存或生产净速。未核完整证明/代码或复现；PRE/SAVE/selfread/solePOST见本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-03871` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R85首次exact-v1 S2/3/5/A2–5/A8–12必要，不第二Methods。只受测Scion output norm/joint lr-B-horizon诊断与参数坐标/softmax共模边界；保必要非充分的经验角色、main无momentum/decay及fit非seed CI、不同norm/衰减展宽、层比率/拟合印式冲突与所有扫描训练/通信费。不授理论最优/固定128/免搜索/全并行净速，未核代码/图像素/复现；root R90整体PRE、作者A91真实SAVE/fullselfread、R91唯一actualPOST通过，具体窄位释放，非DAY。

- `SF-2025-ARXIV-2510-03691` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R61互斥首次exact-v1 §3–6/Limit/A–D必要，不第二Methods。只shape-axis momentum缩放/RMS/参数分组与阶段兼容；保Th3标量循环、Th4 normalized-memory liminf、raw/normalized M与单/双轴冲突、零行/epsilon、主表及hybrid反退/完整配置和全费，不授谱白化、通用收敛/净速或完整recipe。未核图像素/外部实现或复现；root R65 actualowner/原稿整体PRE直接窄授，作者真实SAVE/fullselfread后root R69唯一actualPOST通过，指定窄位释放；仅同步既成状态，不预DAY。

- `SF-2026-ARXIV-2606-14259` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14259v1)§2–6/T1–2/A目标grid/B2–3/6–7/C完整理论必要，3+2+3=8。只language/vision单因素必要性反例与联合budget/crossover条件，保tiedbeta/搜索域/累计改动/更新数与branch口径矛盾，不授proxy上界差为真实排序或普遍winner；未核像素/code/复现。作者唯一首备，reader§107必要/actualowner/整体PRE通过且直接窄授，已真实SAVE且reader§108唯一实际POST通过，指定窄位释放，不预DAY。

- `SF-2026-ARXIV-2606-13803` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.13803v1)§3/式5–7、4.1–4.2/T1、5与A1/Alg1必要，2+1+2=5，有限辅助可行profile/持续残差与容量边界深入。保d4/5违约、penalty无data反例、双网与导数全费；A1权重平方不一致不采完整recipe，不授离网格certificate/LLM普遍缩放。作者唯一首备，jun16_review§60必要/actualowner/原完整段PRE通过并窄授，作者已真实SAVE，jun16_review§63已实际读回完整新增/两肩/本人trueH2注并soleactualPOST通过，窄位释放；本注仅行政同步既成结果，未核像素/实现/复现，不预DAY。

- `SF-2026-ARXIV-2606-13894` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.13894v1)§3–7/Alg1–3/A/B必要，3+2+3=8，仅首步group/hist码本制备、冻结/恢复与microbatch预算差额深入。空Th3.1不采Hessian保证，保首步不证全程/DP仅hist误差、selector文字口径与不授完整recipe/8x全显存、异配置/未披露重复及全费。作者唯一首备，jun16_review§51必要/actualowner/原完整段PRE通过并窄授，作者已真实SAVE，jun16_review§55已实际读回完整新增/两肩/本人trueH2注并soleactualPOST通过，窄位释放；仅行政同步既成结果，未核图像素/CUDA/实现或复现，不预DAY。

- `SF-2025-ARXIV-2509-24436` — Singer，Daily2025-10-01补Sep30；[EOE exact-v1](https://arxiv.org/html/2509.24436v1)§2–4/Alg1/模型与训练两表必要，R153原2+1+2=5/R155必要通过，旧R4先AdamW纠正复用。只共享in/out联动、private冻结/完整member版本与best快照/导出深度分责；保θ正文与grads伪码/PSO/best更新未齐、mutation方差/moments未闭、无同浅AdamW或算子独立控制、Large/XL loss反退、37h/30h差/4090full超存及不同执行路径和全参数池/加载/训练/选择费。未核曲线像素/代码/logs/复现，不授完整recipe、全容量无损或净50×/SLO。R157整体PRE通过并独立fresh窄授，现按原稿真实SAVE/完整新增/直接两侧/本人注自读，Sartre R159本项唯一actualPOST已通过，I26生效、指定窄位释放；本尾仅行政同步，不重Source/正文/POST或预DAY。

- `SF-2025-ARXIV-2509-23184` — Singer，Daily2025-10-01补Sep30；[Ponder exact-v1](https://arxiv.org/html/2509.23184v1)§3/4.1–4.5/T1–4/AppendixB必要，R117原2+2+2=6/R124必要通过。仅旧hidden并行Jacobi训练近似/顺序额外latentforward分责，不授精确fixedpoint/全域收敛或内部CoT真值；保K随机2/3/4与70M消融局部、stopgradient/驻留实现未核、T2/T4反退、T3同FLOPs非全wall及111.55非全部最快，全部2T/Jacobi/CPT/SFT/部署额外步费计入。图仅caption/正文，未曲线像素/代码或复现，GPU/precision/CI等ND不补；2026后版不回填。A144原三项经Sartre R126整体PRE通过并依root明确委托actualfresh独立窄授，Singer按原技术稿真实SAVE并完整新增/直接两侧/binding/本人注自读，Sartre R130本项唯一actualPOST通过，I19生效、指定窄位释放；本尾仅行政同步既成，不重Source/正文/POST或授DAY。

- `SF-2026-ARXIV-2606-13276` — Daily2026-06-13补Jun12；2+2+2=6；[exact-v1](https://arxiv.org/html/2606.13276v1) §2–5/A必要已实际读；只module-specific参数几何/尺度自由度与训练身份，保单seed/shared超参/no-DGram-decay混杂、谱非因果/小loss差及求解费用；不采用完整失稳证明/普遍最优或加速，未核实现/复现。root§19必要/actualowner/原两段PRE已通过，按所授窄位实际保存；root§21唯一实际POST通过，指定窄位释放；仅行政同步既成，不预日级。

- `SF-2025-ARXIV-2509-25380` — Daily2025-10-02补Oct01；[TREC exact-v1](https://arxiv.org/html/2509.25380v1)必要域B21/R47，2+1+2=5，稳定诊断接口差额深入。只最终batch重评/同schedule位置比较，不采用完整J理论、绝对记忆/课程最优或hash-MoE到真实router的普适外推；保筛后拟合、较高LR反退及全部制备/重评费。未核代码/图像素/复现；A30原稿/R64通过后root保存，Helmholtz R73唯一实际写后通过；仅同步既成，不预整日完成。

- `SF-2025-ARXIV-2509-24372` — Singer，Daily2025-10-01补Sep30；[ES at Scale exact-v1](https://arxiv.org/html/2509.24372v1)§3–5/Alg1–2/T1–2、A.1/T3–5与A.3必要。R3原2+1+2=5日期/准入、R21有限必要有效；只unpaired population reward-weighted更新与seed/layer重建的基准/提交分责差额深化，不授零std/浮点bitwise/完整累加recipe或高维全普适。保非正reward式vs正表值未桥、两题训练/八题test、条件No标签、选择性run人口、prompt数非token/墙钟配平及全种群/副本/广播费；未核曲线像素/代码/复现。A27原三项R23整体PRE通过，root本轮独立fresh新窄授后已按原技术稿真实保存，A32已完整自读全部新增/直接完整两侧/binding及本人注并作限定检查；Sartre R28本项唯一actualPOST通过，I3与指定正文/本人注窄位即时生效释放，仅同步既成行政态，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-19189` — Singer，Daily2025-09-25补Sep24；[FSL exact-v1](https://arxiv.org/html/2509.19189v1) §2–7/B2–3/E1及C2噪声证明必要域，root首备→A87另一角色原域实际采用→R65角色闭合，原2+1+3=6。仅累计进度/历史噪声分账与经验schedule提案，保Ass2.1 A/H反例、解释ODE维数/teacher与a-b笔误、受限kernel假设/LLM经验surrogate不同资格、拟合/PGD/重训全费。未独核C/D全proof/图像素/代码或复现，不授全部定理、任意AdamW或巨型LLM最优。A91原三项/R69整体PRE通过，root本轮fresh独立新窄授后按原技术稿真实保存；完整新增/直接两侧/binding及本人注自读和限定检查见本日A94。Sartre R71本项soleactualPOST已通过，新I12及本指定窄位即时生效释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-18001` — Socrates，Daily2025-09-24补Sep23；exact-v1 S3–6/A7/A9/A10必要域，原2+1+2=5，作者85→Helmholtz100一次必要采用。只采用聚合/逐微批扰动次序与估计范数重权共享扰动的更新接口；保USAM/SAM不同目标、弱SDE条件、E19松弛非E17exact、Q1开根偏差及独立反序反例、m8质量反侧与RTX4090局部全费。未审全部SDE证明/像素/代码或复现，不采通用SGN-Hessian/泛化等价、固定开销或已精确恢复m-SAM。作者111原三项/Helmholtz R128整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R178唯一actualPOST已实际通过，I17生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-04662` — supp_20260605_author，Daily2026-06-05补Jun04；[exact-v1](https://arxiv.org/html/2606.04662v1) §3–4/Eq4.1–4.2/F1–4文字/A1–2/B必要，正式2+1+2=5。仅实际非零update的norm/NDS二阶分账与各自轨迹loss-vs-step诊断；保非同点Hessian/非等墙钟、Taylor余项、124M混合Muon/Adam、9M合成不平衡及within-cross分责，全部HVP/搜索/回归费与原AdamW/Muon/schedule退路近正文。§5仅界定强假设/固定quadratic/无momentum/exact line-search且比GD，未核完整E/不采用Thm5.5严格优越或Adam大模型保证；未核图像像素/代码或复现。reader R96首次必要/5分/actual Ch28具体gap与原两段逐字PRE通过，无修句；root新窄授后真实SAVE于LITE完整段后/Optimizer Recipe真实H3前，reader R99唯一非writer actualPOST已通过，真实整合生效/指定窄位释放；新增I20＋旧Kimi1合21，本注仅行政同步，不授DAY。

- `SF-2025-ARXIV-2509-15113` — Aristotle，Daily2025-09-20补Sep19；[Low-rank surrogate/astralora exact-v1](https://arxiv.org/html/2509.15113v1)§2/Eq1–4/Alg1–2与查询脚注、§4五软件模拟层、§5.1–5.3/T1–3/直接caption、§6，原2+1+2=5。root唯一首备→作者288唯一另一角色回原域actual采用→Einstein284仅角色复用；只采真实forward/低秩输入VJP/另立设备参数反馈及代理版本更新分责。保参数gradient缺方向成为scalar、transpose sum缺1/M和U/U1绑定未闭，线性输入资格/wholeMLP非线性、MBB+1与2r+2Msm、向量oracle口径、rank反退/PPL代价及全部校准/查询/数字训练费用；不照原印recipe、授精确全梯度/实机净加速或实现正确。未核图像素/代码/真实光学/训练复现。作者290技术原三项经Einstein286纯PRE通过，已实际采用其notes首12893定位纠正；root本轮fresh独立窄授00781完整第二段后/GradientHorizon完整H3前及真正H2后/12893完整首注前，现按原技术稿真实保存，完整新增/完整直接两侧与本人注及notes完整保护组已实际selfread，限定diffcheck通过；Einstein289本项唯一actualPOST已通过，I39及指定正文/本人注窄位即时生效释放。本尾仅同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-12893` — Socrates，Daily2025-09-18补Sep17；reader398首备exact-v1 §3/式1–9/T1、4.1–4.3/T2–3/必要F4–6caption/5→作者496唯一另一角色原域actual采用，原2+1+2=5。仅多标签BCE的样本/类条件正负loss随机门与期望权重消费者差额深入；保tail正梯度未直接放大/非softmax竞争、共享参数、λ随机/固定及多标签规则未闭、局部任务反退与全部标签/特征/训练/搜索/回归费。知识producer与GMM prompt/任务读出沿现文具体覆盖不另写，Σ/维度/完整video可见性与跨fold非seed边界保日报；不授完整recipe/无冲突/实时手术安全。未核图像素/敏感性附件/代码或复现；原三项经Helmholtz405整体纯PRE/root本轮独立fresh新窄授，作者502已真实保存/完整自读、限定检查通过；Helmholtz406唯一actualPOST通过，I53生效/最后指定窄位释放。本尾仅行政同步既成事实，不第三Source/owner/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-14952` — Aristotle，Daily2025-09-20补Sep19；[exact-v1](https://arxiv.org/html/2509.14952v1)§1/Eq1–6/T1–2、§3–5两算法/假设及主定理声明、§6三实验/F1–3caption/§7，原2+1+3=6。root唯一首备→作者183唯一非准备者回原域实际采用闭合，reader仅角色复用，不第三Methods；只双内层clipped/warmstart与外normalized一阶penalty机制/条件。保Th4.2向量平均无norm/调参未闭、强凸强凹与无偏p矩前提、GPT2不验证前提、F1基线持平/维数文字冲突和全部oracle/内层状态/搜索费用；未审全部附录证明/图坐标/代码或复现，不认全部速率已独证或普通LLM保证。仅按reader184将外变量偏导消费者澄清为作者189修正稿，Einstein186当前owner/整体纯PRE通过；root本轮fresh独立新窄授29108完整inline后/Optimizer H2前及trueH2notes首14562前。本次按189原技术稿真实保存，完整新增/完整直接两侧及本人注/notes完整保护组已实际selfread，限定diffcheck通过；Einstein192本项唯一actualPOST已通过，本指定正文/本人注窄位即时生效释放，I29；仅行政同步既成事实，不第三Source/PRE/POST、不授DAY。

- `SF-2025-ARXIV-2509-14562` — Aristotle，Daily2025-09-20补Sep19；[LiMuon exact-v1](https://arxiv.org/html/2509.14562v1) §2–4/Alg1–2及§5.1–5.2/T2–3必要，2+1+2=5。只STORM同样本双位置梯度修正与dense/历史低rank状态分责；保原tail假设及rho/beta/rank条件、小模型质量反退和dense临时状态/分解/搜索全费，不采任意固定rank收敛、无损或净加速。未核全部附录证明/代码/复现；Einstein§14必要Source已实际采用，§17原三项纯PRE通过；root本轮完整fresh窄授后原技术稿真实保存，Einstein§19唯一非writer实际完整新增/直接两侧/外侧binding及本人注POST通过，本指定窄位生效释放；仅同步既成事实，不预日级。

- `SF-2025-ARXIV-2509-11816` — Bernoulli，Daily2025-09-17补Sep16；[exact-v1](https://arxiv.org/html/2509.11816v1) S3.4/S4/E1–2/Alg1/S5/S6/A3必要域，作者167/L218一次采用，2+1+2=5/唯一TRAIN-PRETRAINING Ch28。只activation/模块输出gradient各处理统计支持再einsum形成更新及cache刷新；保common非无关、recall/recognition与有限relearning/observer、100.1对103停止不同操作点、选最优方向歧义与48GBhost/全部费用。不采80倍强鲁棒、joint-nullspace精确recipe/知识不可逆删除；未图像素/代码/危险造数或攻击执行。171原三项L221纯PRE/root fresh指定窄位后已实际保存，完整新增/直接两侧及本人注两侧已自读，限定两层check0；L226唯一actual完整POST通过，I36生效/窄位释放；仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2610-28871` — Daily2026-10-23，Oct22公开；ARXIV_STANDARD S8必要exact-v1原域及直接反侧、actual owner/逐字PRE经独立reader通过，2+1+2=5。root只按准许窄位实际保存，保原机制、受限结论和完整费用；未核全部artifact或复现。独立reader已完整核新增、直接两侧与本人源注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-28838` — Daily2026-10-23，公开日Oct22；MODEL_SOURCE M3必要exact-v1原域与actual owner/逐字PRE经独立reader R26通过，2+1+2=5。root按既准许单段实际保存，保留原机制、反侧和完整费用；未核全部artifact或复现实验。本人Source/采用边界见同日本项MODEL_SOURCE；独立reader已完整核新增、直接两侧与本人源注，实际写后通过，不授全日验收。

- `SF-2025-ARXIV-2509-07252` — root保存，Daily2025-09-11补Sep10；root唯一首准备/Darwin112一次非准备者实际采用exact-v1 Methods、Results必要ImageNet/效率/optimizer反侧、Discussion/AppendixA及Zenodo1.0.0具名归一/顺序callsite，正式2+1+2=5/唯一TRAIN-PRETRAINING Ch28窄gap。只同θ每loss平均后仲裁与optimizer-state交接；保非线性/分布式非等价、batch/optimizer混杂、buffers/全费与weighted-loss退路。只静态核具名archive函数，未训练/核全代码/复现或采用CT医学结果；Sep2软件与Sep10新论文分开，后v2不倒填。Bacon165原段/marker/完整邻接纯PRE通过；Darwin因模型容量失败后由root保持原正文/marker接写，源注仅如实修改writer与状态。Bacon170唯一非writer完整新增/直接两侧/本注写后复核通过，本轮第3新增整合生效、窄位释放；本次仅同步既成事实，不重做研究或正文复核，不授整日验收。

- `SF-2026-ARXIV-2610-28895` — Daily2026-10-23；[CSD v1](https://arxiv.org/html/2610.28895v1)§3/B/C、4.1–4.5/T1–5必要域，2+2+2=6，跨tokenizer比较对象缺口深入。共同文本事件非任意语义等价，固定prefix/残余质量非全分布，保M:N反侧与非全指标优胜；未核PR4680或复现。独立reader必要Source/实际owner/精确PRE通过，root已存本单段；独立reader实际POST已通过。
- `SF-2026-ARXIV-2610-29348` — Daily2026-10-23；[v1](https://arxiv.org/html/2610.29348v1)§2/B/E/F与§3模型范围、§5，2+2+2=6，只采固定compute/MT预算、改LR即可反转数据时序排序的受限反证。保同PT起点、reset optimizer、少量stream重复/跨初始化未验、MoE对MDR反侧与MT loss非下游；不采闭式定理、通用比例或普遍加速，未核实现/复现。独立reader必要Source/实际owner/精确PRE通过，旧marker保原绑定，root已存本单段；独立reader实际POST已通过。

- `SF-2026-ARXIV-2610-24736` — Daily2026-10-21/Oct20；C12必要exact-v1 Source/actual owner/完整PRE由reader R222具名通过，按root既授精确窄位保存原单段/唯一marker。保原稿受限人口、直接反侧及全部费用，未核实现/复现；作者完整新增/直接完整两侧及本注自读后待唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer R226 actualPOST已实际通过并生效；上述待POST只保历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-25844` — Daily2026-10-21；exact-v1 §2.2/3/4/5.3–5.4必要域，2+1+2=5。仅有限优化时的biased-target/弱guide分责，保同核/零初态/populationflow/固定noise及小系数、过强/太弱反退与全部guide/回归费，无code/复现。reader R129必要Source/actualowner/完整PRE原样通过，root具名条件授本窄位，已真实保存待一次actualPOST，不自签DAY。

- `SF-2026-ARXIV-2610-26742` — Daily2026-10-21、Oct20窗；[exact-v1](https://arxiv.org/html/2610.26742v1) §3–5必要，2+1+2=5。仅circuit/hardware/rounding联合设计；保scalarcert不含additive/noncommuting误差、centeredbaseline、seed人口及全费。不授更低polar误差为更低loss或kernel为全step收益。root R-A20/独立R121必要Source/actualowner/完整PRE通过，已原样真实保存并自读完整直接两侧/本人注，非writer实际写后复核R124已通过并生效释放，仅行政同步；未核代码/复现，不预日级。

- `SF-2026-ARXIV-2610-24938` — Daily2026-10-21，exact-v1 §2.2–3.1/3.4/4.1–4.4，5分；group/transform作用域、identity退化及理想/有限polar边界；R75必要Source/owner/PRE通过，无code/复现，实际POST另见本日REVIEW。

- `SF-2026-ARXIV-2610-28107` — Daily2026-10-22，[Weak-Lα Clipping exact-v1](https://arxiv.org/html/2610.28107v1)必要固定阈值/尾概率理论及非对称、对称反侧，2+1+2=5。只采用 raw 无偏不等 clipping 后无偏与 horizon-run 条件；保局部凸/噪声/步长范围、存在性非所有训练必失败及全费。作者 E31/reader R102 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-27747` — Daily2026-10-22，[Muon Constant-Step Regimes exact-v1](https://arxiv.org/html/2610.27747v1)必要定理与 AppD/E/F 反侧，2+1+2=5，设计反证域深入。只采 deterministic/no-momentum SPD quadratic 的 gain/length/normalization 分责；保 tiny ε 界与 vanishing length 不充分，不移植普通随机 Muon 稳定性。作者 E26/reader R94 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-27321` — Daily2026-10-22，[exact-v1](https://arxiv.org/html/2610.27321v1)§2–7及直接理论/公平对照必要域，2+1+2=5，设计反证深入。只采离散elasticity局部cycle条件与entry memory/delay，保固定preconditioner/二次近似、凸动能不等速度map凸、噪声/真实网络边界；matched-effective-LR和小GPT未超clipping反侧近文。不授全局收敛/普遍加速或稳定。作者E13/reader R52条件Source/具体owner/PRE通过，实际POST另见本日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2610-27590` — Daily2026-10-22，[exact-v1](https://arxiv.org/html/2610.27590v1)§3–8/Table1/5/C4–6必要域，2+1+2=5，停止点/记忆反侧的具体差额深入。保134M/336M与固定recipe、部分两seed/重复dose混杂、事后min非在线早停；best-budget schedule仍可局部有利，不授augmentation无效、少记忆/隐私或通用压缩率阈值。root必要Source与reader R26 Source/owner/PRE通过，实际写后另见当日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2610-24598` — Daily2026-10-21；exact-v1 §3–4/Algorithm1/T1–4/Limitations与A.1、C必要域；2+1+2=5，保M、共享mean-square V的具体差额深入。保先平方/实际尾组、一阶pooling反例、有限质量、静态与峰值分母及近时间；不授强收敛或大规模全训练，未核实现或复现。reader必要Source/当前owner与“临时广播”收窄稿通过；R33实际新增、完整两侧与本人注写后通过，不授日级。

- `SF-2026-ARXIV-2605-30148` — Daily2026-05-30补May29，2+1+3=6；exact-v1 §3–7/D1/I必要域见A31/R55，仅ES逐过程漂移/固定初始anchor的L2收缩，不采L1/exactprox或行为保持。AppI 8H200已披露，保不同训练预算、旧新任务反退/全部population、hostreference与搜索全费；未核实现/复现。reader R55 Source/当前owner/原PRE通过，root授本单段+本人note，作者实际保存，reader R58 一次完整新增/直接两侧/本人note真实POST通过，窄位释放；仅行政同步既成事实，不重复Source/POST。

- `SF-2026-ARXIV-2605-28975` — Daily2026-05-30补May29，2+1+3=6；exact-v1 §3–6/Eq1–6/T1–2/Limit/A2/B5/D2–5必要域，具体谱sensor资格深入，见本日SUP A14。保零输出/支集均匀、batch/tying/baseline与同LAR不同loss反侧，不授前瞻报警、维数普适反解或免validation；不采未闭unembed optimizer唯一因果，未核实现/复现。reader R28日期/R29 Source/owner/原逐字PRE通过，root授本单段+本人注，作者实际保存后，指定非writer reader R32已真实完整新增/直接两侧/本人注POST通过，窄位生效释放；本次仅行政同步既成事实，不重复Source/POST。

- `SF-2025-ARXIV-2509-05056` — Carson，Daily2025-09-09补Sep8；Zeno41实际exact-v1 §3–5/Limitations/Eq1–2/T1–6必要原域直接复用，2+1+2=5，目标等价性反侧深入，未第三Source。只非均匀mask曝光/原目标权重/evaluator分责，保mean mask非NELBO证明、alpha方向与power未闭、seed/context/MLM backend及任务反退/全费，不授通用ELBO/人类习得/生成保证。未核代码/复现；作者36/Zeno45正式采用/具体owner/原逐字PRE通过，root本次授完整切换段/00994独立marker后/Future-token标题前唯一单段/独立marker/本人注，已按原稿实际保存；Zeno68一次实际完整新增/完整直接两侧/本人注非writer POST通过，指定窄位即时生效释放，不等root第三核。本注仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-09825` — Daily2026-05-13补May12；exact-v1 §§2–4/A1/A2/D必要Source，2+2+3=7。只stage-wiseFprop/Dgrad/Wgrad与同ppl3.3token-to-target，保MI355X/8B/C4及NotDisclosed配置边界；不采全模型Wgrad定律/精确旋转取消证明或复现。额外token/变换/高精度fallback近文；Source rootR10通过，逐字PRE/窄写许可已通过，正文/marker/本人注真实保存并作者完整局部顺读；root R13非作者实际POST通过，窄位释放。 本次仅同步已成事实，不重写机制或认证实现/复现、全覆盖或整日Gate。

- `SF-2026-ARXIV-2605-06546` — Daily2026-05-09补May08，exact-v1 PDF§3–7/A/C/D/E，实际视觉页4–6/9/10/20；2+1+2=5，next-bag主目标/恢复NTP与等FLOPs多data分责。保重复词/常数条件、Figure3表配置冲突、单任务/同data反侧与全费；未核仓库/复现，Source R31、逐字PRE R34有效；root R36已实际完整正文/两侧/本人注POST通过，窄位释放。

- `SF-2026-ARXIV-2605-03313` — [exact-v1](https://arxiv.org/html/2605.03313v1) §3.2/Thm2；2+1+2=5。仅原R≥1/L≥1/0<ε≤1的凸L-smooth bounded-oracle误差下界；不采用§5平方sigmoid凸性/关闭early-stop实验作完整保证，不外推LLM/隐私或Byzantine；未复现。

- `SF-2026-ARXIV-2610-22256`、`SF-2026-ARXIV-2610-22179` — [Daily 2026-10-17](../../papers/2026/10/17/README.md)；精确v1必要Source与测量反侧见本日REVIEW R2/R4.1。正文只采用结构零/指数编码的保存分支，不采局部F/B斜率为完整训练降幅、不授普遍时间收益或实现复现；实际写后另由非writer核验。

- `SF-2026-ARXIV-2604-04281` — Daily2026-04-08补Apr07；[exact-v1](https://arxiv.org/html/2604.04281v1) §3–6/9，2+1+2=5，width selector horizon/regime反证差额深入。Weights/AdamW moments/scheduler共同状态；16step错过128step胜者、shuffle/dropout混杂、小规模限制与matched continuation成本保留，非普遍reset/escape准则。supp_apr08_reader必要Source/日门与真实正文、完整局部POST通过；本注待其实际读回，未核实现/复现。

- `SF-2026-ARXIV-2604-04440` — Daily2026-04-08补Apr07自然日；[exact-v1](https://arxiv.org/html/2604.04440v1) §2–5/Table1。2+1+2=5，固定DCT支持的训练坐标/forward dense物化差额深化；非低rank/bitlossless，tinychar局部PPL、LR/参数非matched与epoch慢20%及总预算/原dense回退近文。supp_apr08_reader实际Source/date/唯一owner/完整局部/逐字PRE通过，root授窄锁，reader已实际新正文与完整旧邻接POST通过；本注同步已非writer实际读回通过、作者同步后再实际读回，不授整日或实现/复现。

- `SF-2026-ARXIV-2604-02215` — Daily2026-04-04补Apr3；[UHN exact-v1](https://arxiv.org/html/2604.02215v1)必要§3/4.1–4.5/5/H1，2+1+2=5。reader actualSource/Ch28逐字PRE通过，root授两body/本人注窄锁；仅descriptor→root生成/物化与训练分责，保预定义architecture family/任务干扰/反退和全部费用，不授任意新task/大LM净压缩或无限递归。作者实写完整邻接顺读，supp_apr04_reader实际正文/完整局部邻接/本人注nonwriterPOST通过；本人注同步后作者定点实际读回。未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2604-01913` — Daily `2026-04-04`补Apr3自然日，2+1+3=6；supp_apr04_reader实际v1 §3–7/B3必要Source、作者另actual4.2/5及Ch28 ARROW/optimizer/27–29交接，reader逐字PRE通过，root两body/本人注窄锁。只age-replay与optimizer旧矩分账/targetdrift与distribution稀释/正floor反侧，有限5runs非通用恢复；不采完整矛盾公式、GraMa指标方向或必消1/k。作者实际写后完整局部及本人注读回，supp_apr04_reader实际非writer完整局部及本人注POST通过，作者同步状态实读，窄锁释放；未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2603-09697` — Daily `2026-03-12`补查；[exact-v1](https://arxiv.org/html/2603.09697v1) exact-v1必要§3–6/Algorithm1/A.1–2/C.1；2+1+2=5，双边谱预条件接口差额深入。root实际S3/Alg1/S4/S5/S6/C1、原日期及Ch28 548–577/27、29交接与逐字PRE通过；固定metric LMO不混Frobenius、finite NS/tempering/graft，small-spectrum噪声/初始化与完整费用保留。作者按窄锁写后回对必要原证，root非writer实际顺读新正文、完整局部邻接与本注并回对必要原证，actualPOST通过，窄锁释放，不授全图/代码/复现或DAY。

- `SF-2026-ARXIV-2601-04890`（Experimental）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.04890v1) §2–4/§5/Table2及必要B/C。采用矩阵noise–WD norm与learned effective scale分责、gauge/低精度/共享clip耦合；不授μP普遍失效、所有层scale锁死或所有任务改善。Falcon-H1-0.5B、30/240GT与LR search限定，Muon MMLU/LMhead反侧保留，hardware/总wallclock未充分披露。日作者必要证据/实际owner差额PRE，root实际源与参数化完整邻接核后写两段；非写入者 `audit_jan02_root_evidence` 已实际顺读正文、完整邻接和本注，POST通过，未核artifact/复现，非日级完成。

- `SF-2026-ARXIV-2602-22543` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22543v1)，sharedprefix固定depth family/branchCE与zero-output identityinit。2+2+2=6，具体owner差额深入；限制、反侧、完整费用与原分支回退近正文。root实际必要原源/owner PRE通过并授单段窄lease；作者正文/完整邻接/自身末注已顺读，root非作者实际正文/完整邻接/自身末注POST通过。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-18131` — Daily `2026-02-24`；[exact-v1](https://arxiv.org/html/2602.18131v1) §3/Eq12–13、§4.3必要setup/results及多层限制。2+1+2=5，历史influence matrix与inferred-state local Jacobian的时间credit分支差额深入；理想收敛/PC与BP目标、4.3M LRU/frozenFastText曝光与成本条件近正文，不授节能或ZO演进。root必要源/actualowner PRE通过并授窄锁；作者实际正文/完整邻接及自身末注顺读、限定diff-check通过，root非作者实际正文/完整邻接及自身末注POST通过，锁释放。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-06183` — Daily `2026-02-10`；[exact-v1](https://arxiv.org/html/2602.06183v1) §3/Algorithms1–3、§3.2、§4、§5.1–5.2及关键表。6=2+2+2标准审阅，root 必要原源与具体 owner 写前核通过；采用 FFN sparse operand/物理 pattern 与 sparse→dense recovery 分工，不采 headline 倍数。微核/roofline 是估算而非完整 training E2E，cluster 距离表述与伪代码差异不作实现核验，Blackwell 搬运优化未实测；root 实际正文/邻接及源注非作者POST通过，日级Gate未授，未复现实验。

- `SF-2026-ARXIV-2601-08393` — Daily 2026-01-15；[SSO exact-v1](https://arxiv.org/html/2601.08393v1) §3/Eqs8–14、§4–7/Table1–3。2+2+2=6，一阶Frobenius切向求根与有限步exact双侧分支gap深入；不授每一时刻严格谱不变量或普遍稳定。下一步前radial校正、数值tol、B200单步成本、MuonSphere反侧保留；未复现。root必要源/owner写前通过，root已实际核正文、前后邻接与末注，非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2601-01306`：[Muon++ exact-v1](https://arxiv.org/html/2601.01306v1) §3.1.1、4.2–4.3、5.1–5.2。采用 unique-top、双侧正交补和步长≤谱隙条件下的最大谱范数保持，以及超宽 rescale 改变净更新的边界；未采用 §4.4 的额外统计 recipe，不授普遍 μP transfer、收敛或实测效率。3+1+2=6、具体设计边界深入；root 非作者必要源与 owner 提案复核通过，root 非作者实际正文、邻接与末注写后复核通过；未运行实现。

- `SF-2026-ARXIV-2601-00781`：[ReDGE exact-v1](https://arxiv.org/html/2601.00781v1) §3.2–3.4、§4.1/Runtime、Appendix A.1 的 A1–A2 假设，Daily 2026-01-06，2+1+2=5，因确认离散训练梯度接口知识缺口深入必要命题。只采用解析后验/有限 transport/梯度 proxy 分账及有条件的小时刻退化；每次估计 single f evaluation，增加 f-independent sampler overhead。§4 与 §3/Fig1 schedule 方向冲突不采复现配方，局部运行时间不是通用收益；root 必要源→owner 与实际正文/邻接写后复核通过；未复现实验。

- `SF-2026-ARXIV-2609-37852` — [Delta-Matching v1](https://arxiv.org/html/2609.37852v1) §3/Eq.2/4、§4、Appendix A.4；Daily `2026-09-30`。只整合 stale saved-delta 与当前 backward contraction 的不变量失配；pre-quantization zero-row-sum 不等全部梯度无误差、任意收敛或端到端提速。未复现实验，root非作者实际写后及相邻衔接复核通过。
- `SF-2026-ARXIV-2609-37899` — [SOMA v1](https://arxiv.org/html/2609.37899v1) §3–9/Eq.3–4；Daily `2026-09-30`。独立 objective 消除 cross-expert SPSA noise，以冻结共享部分和表征分离为前提；理论仅 stated separability/smoothness/probe 假设，byte-LSTM 局部实验不外推大 Transformer。未复现实验，root非作者实际写后及相邻衔接复核通过。

- `SF-2026-ARXIV-2604-22407`：[exact-v1](https://arxiv.org/html/2604.22407v1) §3–5、Table 3/6、Limitations；Daily 2026-04-27。保护性梯度修改与 Adam 二阶矩同路造成有效步长反增；固定一阶矩 denominator 控制和高重叠 fixed-OGP 反例均保留，不能把单方向 surrogate 当逐坐标保证。raw-to-second / modified-to-first 需与 overlap-aware schedule、低秩基/缓存成本一同验收；受限 HOPE 域序列与 7B LoRA，不作超大模型和无任务边界保证。root 已通过必要源→当前 owner 采用核，实际正文与相邻交接写后非作者复核亦通过；未复现实验，不代表日级验收。

- `SF-2026-ARXIV-2604-21106`：[official PDF v1](https://arxiv.org/pdf/2604.21106v1) §2–6/App A；Daily 2026-04-24。仅吸收独立参数量与执行深度、训练 FLOPs/tokens 分账及条件性 scaling 前沿。二十个有效 block、full BPTT、六预算/116 runs 和所测 dense 前沿仍优的反例保留；不把局部拟合指数、权重内存降低外推为 wall-clock/SLO 收益。root 已完成必要源→当前 owner 写前及实际正文/相邻衔接的非作者写后复核，通过；未复现实验。

- `SF-2026-ARXIV-2604-19033`：[exact-v1](https://arxiv.org/html/2604.19033v1) §3–6/Eqs. 3–16/Algorithms 1–3、§7.3/7.5–7.7/Tables 1–3；Daily 2026-04-22。仅吸收 streaming RL 中既定更新方向的局部输出步长计量及 trace 单位，与完整 batch-Jacobian 反解分开。分母不稳、action-dependent 方向偏差、大步非线性和受测任务反例保留；不外推 LLM 预训练、hard KL cap 或无偏 policy gradient。未复现实验；root 已对 exact-v1 与本次正文及邻接完成非作者写后复核，通过。

- `SF-2026-ARXIV-2604-15416`：[StoSignSGD v1](https://arxiv.org/html/2604.15416v1)，Daily 2026-04-20；§2/§3.1–3.2、B.2/Table10–12。采用正包络内随机 sign 保留预条件期望；保历史尺度漂移、方差、zero handling 和特定 FP8 state underflow 条件，不采用摘要精确 speedup 或普适理论排名。apr02 必要 source→实际 owner 独立采用通过；root 实际正文与相邻衔接非作者写后核验通过，未复现实验。

- `SF-2026-ARXIV-2604-15554`：[Natural gradient descent with momentum v1](https://arxiv.org/html/2604.15554v1)，Daily 2026-04-20；§3.3–3.4/§4.2.1 Eq24–28、§4.2.2 Eq29–30、§4.2.3 Eq31–33、§5.1–5.3/§6。采用变化tangent中的历史函数动量重新投影，不称精确parallel transport；QNHB局部近似、FD/line-search成本及发散反例保留，不恢复PDE领域应用或LLM普遍加速。apr02必要source→当前owner独立采用通过；已实际写入正文，root实际正文与相邻衔接非作者写后核验通过，未复现实验。

- `SF-2026-ARXIV-2604-14769`：采用 exact-v1 §III/Eq6–13/IV；复用 NINE_FINAL §4 的有效必要源审和 root 当前 owner 反向采用核。仅增主动模板预训练/目标适配分支，与 checkpoint 扩容共存；未复现，root已实际顺读正文及两侧交接，写后PASS。

- `SF-2026-ARXIV-2604-13627`（Status: Experimental）：官方 exact-v1 §3–5/Limitations；同 SFT loss 的 LR/参数漂移对照与预训练 cooldown/sharpness 相关性分账。后者作者明确未建立因果，未采用普遍避免预训练 decay 建议；实际新增 schedule→SFT 交接两段，待非作者写后核。https://arxiv.org/html/2604.13627v1

- `SF-2026-ARXIV-2604-11912`，Experimental：[exact-v1](https://arxiv.org/html/2604.11912v1) §3–5.3、Limitations、E.1–E.3。采用parallel future-token辅助loss的梯度路径解释，理论限两层disentangled、固定block读头、content零初始化/Toeplitz与两阶段gradient flow；不作sequential MTP、任意联合训练或推理速度保证。有限stargraph/binarytree/Countdown/SAT结果与budget、checkpoint selection边界保留；根任务必要源/owner准入和实际正文/相邻衔接的写后独立复核通过，未复现实验。

- `SF-2026-ARXIV-2604-07663`：[SAGE exact-v1](https://arxiv.org/pdf/2604.07663v1)，核 Algorithm1/§3.1–3.4、§4.1–4.4/Table2/AppA.2。meanabs列共享统计、instant/EMA RMS阻尼、完整momentum仍为O(Vd)，新scale为O(d)；dense Unit-Norm SinkGD另有尺度配对变化，1D使用SAGE/AdamW在设置叙述中并不完全统一，不采用单因素归因。H200、LLaMA270M/.6B/1.3B、6.6B ThePile子集、seq512/global130Ktokens/bfloat16/三seed均值；.6B全参数Lion26.58略优SAGE26.71，Lion-Hybrid为28.73，纯SAGE与纯SinkGD失败。≤1步长不推出方向或stationarity，Theorem3.3只给proof sketch且无此关键桥，不采用通用收敛/安全保证。root已核其余必要原文与正文，本次按其发现修正Lion基线身份，未复现实验。

- `SF-2026-ARXIV-2604-07380`，Experimental：[exact-v1](https://arxiv.org/html/2604.07380v1) §2–6、§9、§10.4。采用同checkpoint后期decay干预与线性/非线性读出、任务行为的分账；150K Dyck/1.5M SCAN、三seed、W=5 attention更新SVD。Table1的WD0与WD1为accuracy .973/.982、linear R² .987/.851，不写行为严格等价。§3.2与Table2的阶段梯度比例不合并；2D移除与小扰动非同幅、随机对照仅同维数，不采普遍grokking因果机制或frontier schedule建议。root非作者对必要原文、实际正文与相邻decay论证核对通过；未复现实验。

- 2026-09-01 optimizer 逻辑块与物理 fusion：<https://arxiv.org/html/2608.30320v1> §3.1。仅采用 fused QKV/GDN head、gate/up 拆合与分模块 optimizer 的受限机制；较高LR stress、小模型消融及大模型生产不是同一对照，不采跨架构稳定性或kernel速度保证。

- `SF-2026-ARXIV-2604-22753`（Status: Experimental）：exact-v1 支持把 scaling-law fitting 写成 heterogeneous-cost、target-region-aware 的 sequential experiment selection；mixture approximation、one-step policy 与 cost proxy 限制其外推。https://arxiv.org/abs/2604.22753v1

- Skill Pretraining（structured capability artifact as mid-training data；Status: Experimental）：
  https://arxiv.org/abs/2608.26563v1
  - 证据边界：作者构造与模型实验支持 skill artifact 作为训练信号；不证明数据中的接口可执行、跨环境迁移或
    可取代真实 trajectory / verifier。

- Spectral Allocation / SAMuon（direction-aware optimizer step allocation；Status: Experimental）：
  https://arxiv.org/abs/2608.25990v1
  - 证据边界：当前证据来自论文披露的 124M、300M、1B 规模和有限 batch/任务；不证明 frontier-scale
    训练、不同架构或任意数据分布都应采用相同 head/bulk profile。

- Final-window pretraining lineage and downstream-update response（matched post-SFT endpoint 不等于同一可训练性；Status: Experimental）：https://arxiv.org/html/2607.25063v1

- GaugeQuant: Online Learning of Quantization-Optimal Bases from LLM Symmetries（arXiv:2607.20757v1；Status: Experimental）：https://arxiv.org/html/2607.20757v1
  - 证据边界：支持两个模型、短 continued-training 设置中的 learned symmetry basis 与 fake-quantization perplexity；不证明端到端速度、硬件支持、完整预训练稳定性、通用低比特鲁棒性，或 proxy 会最小化真实 quantized loss。

- Structure-aware function reconstruction mid-training（Status: Experimental）:
  https://arxiv.org/abs/2607.12463v1

本章只负责 next-token objective、训练 step、token/batch 计量、optimizer state 与训练稳定性。数据治理留在第 27 章；SFT 和 preference optimization 留在第 29、31～34 章；collective、state sharding 和 framework runtime 留在第 36～41 章。

2026-W10 的 SageBwd 案例用于补全 backward sensitivity、precision boundary 与 convergence contract。
其公开实验仍限于作者的小模型与固定训练设置，相关 repository 也未定位到可核验的独立实现；因此
正文不保留吞吐数字，也不把该 precision partition 写成通用 recipe。

Progressive Residual Warmup 用于补足 residual branch activation 的 `layer × time` 状态与恢复边界；其固定 schedule、训练规模和稳定性结果只作为 Experimental evidence。

本轮训练健康审计把 objective、update、numerical、data、system 与 Evaluation 信号分层，并明确 continue/stop gate 的证明边界；指标集合参考 Megatron Core 当前官方 observability contract，但正文不把某一框架的 metric 名称写成通用标准。

Primary-source 校验入口：

- Diederik P. Kingma, Jimmy Ba, "Adam: A Method for Stochastic Optimization", 2014: https://arxiv.org/abs/1412.6980
- Yang You, Igor Gitman, Boris Ginsburg, "Large Batch Training of Convolutional Networks", 2017（LARS）:
  https://arxiv.org/abs/1708.03888
- Yang You et al., "Large Batch Optimization for Deep Learning: Training BERT in 76 minutes", 2019（LAMB）:
  https://arxiv.org/abs/1904.00962
- Jeremy Howard, Sebastian Ruder, "Universal Language Model Fine-tuning for Text Classification", 2018:
  https://arxiv.org/abs/1801.06146
- PyTorch AMP gradient clipping example:
  https://docs.pytorch.org/docs/stable/notes/amp_examples.html#gradient-clipping
- NVIDIA Megatron Core training metrics（版本化 instrumentation evidence）:
  https://docs.nvidia.com/megatron-core/developer-guide/nightly/user-guide/observability/metrics.html
- Alec Radford et al., "Improving Language Understanding by Generative Pre-Training", 2018: https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf
- Tom B. Brown et al., "Language Models are Few-Shot Learners", 2020: https://arxiv.org/abs/2005.14165
- Jared Kaplan et al., "Scaling Laws for Neural Language Models", 2020: https://arxiv.org/abs/2001.08361
- Jordan Hoffmann et al., "Training Compute-Optimal Large Language Models", 2022: https://arxiv.org/abs/2203.15556
- Gemini 2.5 Technical Report（training-resilience bounded case）:
  https://arxiv.org/abs/2507.06261
- Devender Singh, "The Loss Does Not See the Basis, but Adam Does"（Status: Experimental）:
  https://arxiv.org/abs/2608.05136
- Jintao Zhang et al., "SageBwd: A Trainable Low-bit Attention", 2026（Status: Experimental；公开实现尚未定位）:
  https://arxiv.org/abs/2603.02170
- Progressive Residual Warmup（Status: Experimental）: https://arxiv.org/abs/2603.05369
- CompleteP（depth-wise HP transfer 与 non-lazy feature learning 的联合 parameterization contract；Status: Experimental）：https://arxiv.org/html/2505.01618v1
  - 证据边界：12%–34% 只属于作者模型形状、training recipe 与 Cerebras CS-3；不推出逐层动态 learning rate 的普适方向。
- SkewAdam / Tiered Optimizer State（exact v1 + event-time commit；Status: Experimental）：https://arxiv.org/html/2607.19058v1
  - 证据边界：6.78B total / 440M active、128 experts、约 81.9M tokens，H200 为主且有 H100/MI300X follow-up；不证明大规模 distributed wall-clock 或普遍收敛。
- FLOP-Efficient Training / TTC-aware Early Stopping（Status: Experimental）:
  https://arxiv.org/abs/2601.01332
- ECO Quantized Training（optimizer-state error feedback；Status: Experimental）:
  https://arxiv.org/abs/2601.22101
- SOLO（低比特 optimizer EMA 的动态误差与 precision-specific momentum；Status: Experimental）：
  https://arxiv.org/html/2505.00347v1
  - 证据边界：受限模型与训练设置中的 2-bit Adam-state 结果不覆盖所有 optimizer、长 horizon、分布式 checkpoint 或故障恢复；高精度 state 仍是稳定性基线。
- Quartet II（FP4 rotation/debiasing computation graph；Status: Experimental）:
  https://arxiv.org/abs/2601.22813
- ARO（optimizer update 的 adaptive rotation；Status: Experimental）:
  https://arxiv.org/abs/2602.09006
- Magma（dense optimizer state + masked parameter application；Status: Experimental）:
  https://arxiv.org/abs/2602.15322
- Learning What to Predict（feedback-guided self-supervised task construction；Status: Experimental）:
  https://arxiv.org/abs/2601.22108
- SPARKLING（state-aware width expansion；Status: Experimental）: https://arxiv.org/abs/2602.02472
- PRISM（targeted mid-training stage contract；Status: Experimental）: https://arxiv.org/abs/2603.17074
- LoopRPT（learned recurrent depth；Status: Experimental）: https://arxiv.org/abs/2603.19714

### Daily integration evidence trace

- `2026-05-04 / SF-2026-ARXIV-2605-02087` — exact-v1 `arXiv:2605.02087v1`；正文吸收 versioned behavior-spec midtraining 与 mis-specification boundary，不替代 runtime policy/enforcement。

#### 2026-06-29 source-specific Review notes

Review note：`SF-2026-ARXIV-2606-29158`；Method `https://arxiv.org/html/2606.29158v1 — §3 Power Laws for Optimal Learning Rates; 6 Explaining Nonlinear Scaling via Implicit Effective Learning Rate Schedule`；Evaluation `https://arxiv.org/html/2606.29158v1 — §4 Experiment Design; 5 Main Results`；未证明边界 `https://arxiv.org/html/2606.29158v1 — §7 Conclusions and Limitations`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-SPARSE-REPEATED-TRAINING:start -->
- `SF-SPARSE-REPEATED-TRAINING` — Daily `2026-06-02`；primary `arXiv:2606.01155v1`；正文锚点“数据受限的 Scaling 必须把 Unique Data 与 Repetition 分账”。

  **已吸收的语义增量：** The sparse data-constrained scaling law jointly models unique-token volume, repetition, effective parameters, and sparsity, so repeated-epoch pretraining must choose model size and sparsity against a data-saturation boundary instead of applying dense Chinchilla allocation or sparsity gains independently. 证据边界：The fitted law is empirical over the disclosed scale, corpus diversity, sparsity process, and compute regime; it does not prove the same optimum for frontier-scale mixtures, changing token quality, optimizer changes, or real hardware efficiency, which the paper explicitly separates from theoretical FLOPs.
<!-- daily-books-trace:SF-SPARSE-REPEATED-TRAINING:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-06888:start -->
- `SF-2026-ARXIV-2606-06888` — Daily `2026-06-08`；primary `arXiv:2606.06888v1`；Books review `books-review:SF-2026-ARXIV-2606-06888`。

  **已吸收的语义增量：** Exact-v1 adds a source-specific mechanism and evaluation boundary not fully represented by the current owner proposition. The delta remains bounded by exact-v1 and does not transfer commit authority to an adjacent owner.
<!-- daily-books-trace:SF-2026-ARXIV-2606-06888:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-11387:start -->
- `SF-2026-ARXIV-2606-11387` — Daily `2026-06-11`；primary `arXiv:2606.11387v1`；Books review `books-review:SF-2026-ARXIV-2606-11387`。

  **已吸收的语义增量：** 在 Pretraining 章节补一段 staged promotion：小实验是扩容决策 receipt，不是大规模结果的缩小版证明；保留 scale inversion 与 distributed-effects failure。
<!-- daily-books-trace:SF-2026-ARXIV-2606-11387:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16768:start -->
- `SF-2026-ARXIV-2606-16768` — Daily `2026-06-16`；primary `arXiv:2606.16768v1`；Books review `books-review:SF-2026-ARXIV-2606-16768`。

  **已吸收的语义增量：** 深 Transformer 稳定训练可把 architecture warm-up 与 optimizer warm-up 分离，使曲率/残差路径逐步启用而非只缩小 learning rate
<!-- daily-books-trace:SF-2026-ARXIV-2606-16768:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21514:start -->
- `SF-2026-ARXIV-2606-21514` — Daily `2026-06-20`；primary `arXiv:2606.21514v1`；Books review `books-review:SF-2026-ARXIV-2606-21514`。

  **已吸收的语义增量：** 深网训练的 river-valley dynamics 要把表示阶段与低曲率收敛阶段区分；统一 learning-rate heuristic 会掩盖 late-stage failure
<!-- daily-books-trace:SF-2026-ARXIV-2606-21514:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-12463:start -->
- `SF-2026-ARXIV-2607-12463` — Daily `2026-07-15`；primary `arXiv:2607.12463v1`；Books review `books-review:SF-2026-ARXIV-2607-12463`。

  **已吸收的语义增量：** 新增证据边界：Program-dependency analysis selects function targets under complexity/inferability criteria; the model reconstructs the missing function with generated rationale before existing agentic post-training. 该 delta 已进入 `books/part-04-training-system/28-pretraining.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-12463:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-19058:start -->
- `SF-2026-ARXIV-2607-19058` — Daily `2026-07-22`；primary `arXiv:2607.19058v1`；Books review `books-review:SF-2026-ARXIV-2607-19058`。

  **已吸收的语义增量：** 新增证据边界：SkewAdam keeps momentum plus factored variance for the dense backbone, factored variance without momentum for experts, and exact variance for the router. Parameter role becomes the state-allocation key; this is orthogonal to ZeRO sharding and state quantization. 该 delta 已进入 `books/part-04-training-system/28-pretraining.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-19058:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-20757:start -->
- `SF-2026-ARXIV-2607-20757` — Daily `2026-07-23`；primary `arXiv:2607.20757v1`；Books review `books-review:SF-2026-ARXIV-2607-20757`。

  **已吸收的语义增量：** 新增证据边界：Direct Evolution: post-training/random rotation -> symmetry-preserving learned basis during training -> quantized artifact with explicit runtime transform cost 该 delta 已进入 `books/part-04-training-system/28-pretraining.md#L486`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-20757:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-25063:start -->
- `SF-2026-ARXIV-2607-25063` — Daily `2026-07-29`；primary `arXiv:2607.25063v1`；Books review `books-review:SF-2026-ARXIV-2607-25063`。

  **已吸收的语义增量：** 新增证据边界：Direct Evolution: checkpoint identity by weights/loss -> stage endpoint evaluation -> ordered data-window lineage -> matched downstream update and erosion response as part of artifact suitability. 该 delta 已进入 `books/part-04-training-system/28-pretraining.md#L527`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25063:end -->

<!-- daily-books-trace:SF-2026-SPECTRAL-ALLOCATION:start -->
- `SF-2026-SPECTRAL-ALLOCATION` — Daily `2026-08-27`；primary `arXiv:2608.25990v1`；Books review `books-review:SF-2026-SPECTRAL-ALLOCATION`。

  **已吸收的语义增量：** 当前书稿 diff 已把以下长期机制写入该 owner：在 held-out data 上按 momentum singular directions 探测 loss-optimal step，区分 volatile head 与 tolerant bulk；SAMuon/SAMuon-lite 对 bulk 放大；并保留边界：仅小到中型模型；静态 spectral prior 在 frontier scale、不同 architecture 与长期稳定性上未证明。 相邻章节对读：books/part-04-training-system/27-data.md#L103;books/part-04-training-system/29-sft.md#L55。Data 拥有 sampling weights，SFT 拥有 conditional demonstration objective；optimizer 的 spectral update geometry 属于 Pretraining。
<!-- daily-books-trace:SF-2026-SPECTRAL-ALLOCATION:end -->

<!-- daily-books-trace:SF-2026-SKILL-PRETRAINING:start -->
- `SF-2026-SKILL-PRETRAINING` — Daily `2026-08-28`；primary `arXiv:2608.26563v1`；Books review `books-review:SF-2026-SKILL-PRETRAINING`。

  **已吸收的语义增量：** 补足 skill artifact 作为结构化 capability data 的边界。
<!-- daily-books-trace:SF-2026-SKILL-PRETRAINING:end -->

- `SF-2026-ARXIV-2602-03075` — Daily `2026-02-05`；[ReMiT exact-v1](https://arxiv.org/html/2602.03075v1) §3/Eq3–6、§5及B.1/Eq15–20、F.2。6分具体gap深入仅采用current/ref observed-token logprob gap、序列中心化与有界weighted-NTP反馈接口。B.1称Zw/H(qw)独立θ而主权重包含current pθ，detach未披露；不采用KL梯度方向等价、冻结base、双teacher或一般降本保证。三backbone/等50B mid-training与有限OLMo迭代只属作者局部条件；未运行代码/复现。root已实际核必要原源/owner及167行正文、150–174邻接与末注，写后POST通过；日级Gate待验。

- `SF-2026-ARXIV-2601-08584` — Daily `2026-01-15`；[Ministral3 exact-v1](https://arxiv.org/html/2601.08584v1) §3.1/Algo1与§5.1。2+2+2=6，cascade short-parent/final-long交付及固定teacher身份gap深入；不授总体compute优于one-shot/从头训练。完整data/FLOP未匹配、预训练与后训练teacher反例保留；未运行代码或复现。root必要原源/现owner写前通过并授窄锁，root已实际核两段正文、前后交接与末注，非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2601-14603` — Daily `2026-01-23`；[Variance-Adaptive Muon exact-v1](https://arxiv.org/html/2601.14603v1) §3～5/Appendix A 必要对照；2+1+2=5，pre/post variance modulation 与 NS 非交换具体 gap 深入。只采用更新几何与额外 buffer/校准、小 batch 反侧，不授全规模优势或步数等于墙钟；未核 artifact/复现。root 必要原源/owner 写前通过，实际一段与前后邻接、末注经 root 非作者 POST 通过，窄锁释放；root日级语义验收通过（完成态机器检查见Daily）。

- `SF-2026-ARXIV-2601-15394` — Daily `2026-01-24`；[Memorization Dynamics exact-v1](https://arxiv.org/pdf/2601.15394v1) §2/§3/§6。三路同探针区分总体与 teacher-specific 恢复，主证据是Pythia teacher/student/CE baseline、50-token prefix后50-token greedy exact recovery；不采用teacher-origin因果、任意攻击下的隐私率或DP。原实验未复现、artifact未核；root必要原源及具体差额写前通过，实际正文、前后交接与末注已由root非作者POST通过，窄锁释放；本日日级Gate尚未完成。

- `SF-2026-ARXIV-2602-09842` — Daily `2026-02-12`；[Step-Size Stability exact-v1](https://arxiv.org/html/2602.09842v1) §3–5/Theorems3–4/Lemmas5–7。2+1+3=6，具体δ surrogate index差额深入，仅同state/sample条件比较名义与effective step；NGN global lower-model、SPS插值/下界误差、凸界与非凸定性分清。SGD warm-up及SPP成本保留，不授Adam/LLM通用优势，未复现。root必要source/owner写前通过；实际正文、邻接与末注经root非作者POST通过，窄锁释放；非日级Gate。

- `SF-2026-ARXIV-2602-10545` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.10545v1) §2.1/Appendix D及§4/F.3必要对照。2+2+2=6，joint lr/state-moment尺度的等价continuation与noise探索分责具体gap深入；仅biasfree MLP/SGD窄条件，不授任意架构或同总token/FLOPs优势，ResNet反侧保留。未运行代码/复现；root必要原源、日期包络与owner PRE通过，实际两段/邻接/末注已由root非作者实际POST通过，窄锁释放，不授日级完成。

- `SF-2026-ARXIV-2602-11137` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.11137v1) §3–4、Appendix A.1–A.2必要配置与反侧。2+2+2=6，decay×base/SFT评价目标的具体选择轴深入；仅同模型/预算与固定SFT配方，旧基线复用、相关不稳、强decay反退及搜索费用保留，不授普遍塑性因果或统一最优λ。root必要原源/owner PRE通过；实际正文/邻接与末注已经root非作者实际POST通过，窄锁释放，不授日级，未复现实验。

- `SF-2026-ARXIV-2602-10204` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.10204v1) Alg1/§3–4必要ordering与条件反侧；rawmean/residualvariance与normalized-history分开，idealmean/epsilon/spike界限制保留，不授普遍收敛/零额外state。root必要源与实际owner PRE通过，具体差额受影响深入；实际正文/完整邻接与末注已经root非作者实际POST通过，窄锁释放，不授日级。未核代码或复现。

- `SF-2026-ARXIV-2602-12429` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12429v1) §3/Eq2、§4/Eqs12–16/Alg1与必要B/E；2+2+3=7。仅条件性复合factor update界与coupled radius；真实norm、rho<1、实际update约束和inputnorm缺一不授硬保证，1power/5NS只approx，rank/数据暴露/成本与dense回退保留。 未核artifact或复现；root必要原源/owner PRE通过，实际正文、完整邻接及末注经root非作者POST通过，窄锁释放；不是日级Gate。

- `SF-2026-ARXIV-2602-16340` — Daily `2026-02-20`；[exact-v1](https://arxiv.org/html/2602.16340v1) §2.1–2.4/3.1–3.3/4/5.1–5.2/6–7。2+1+2=5，norm-specific条件KKT权限差额深入；fullbatch flow/decay/smooth homogeneous、T2/A1/ε0/精确Muon与非smooth T3限制保留，KKT非global、不授生产AdamW/LLM优越。root必要source/actual owner PRE通过，作者与root实际正文/完整邻接/自身末注顺读，非作者POST通过，窄锁释放；未复现，非日级验收。

- `SF-2026-ARXIV-2602-16490` — Daily `2026-02-20`；[exact-v1](https://arxiv.org/html/2602.16490v1) §3.1–3.2/4.1–4.2/5.2–5.3及必要intervention协议。2+1+2=5，成长训练轨迹/最终untied与部署循环分账差额深入；signature非唯一因果、重复次数退化、mathsource/选block/费用与固定旧支路保留。root必要原源/actual owner PRE通过并授一段窄锁；作者正文/完整邻接已顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放；未复现，非日级验收。

- `SF-2026-ARXIV-2602-16642` — Daily `2026-02-20`；[exact-v1](https://arxiv.org/html/2602.16642v1) §3.1–3.4/4及必要D1–2。2+1+2=5，finite fit/几何分账差额深入；fixed-decay/momentum插值与NC4分离仅受测classifier，不采NC0无条件必要性、SignGD/UFM→actual AdamW/LLM或普遍generalization保证，网格/诊断成本与旧recipe保留。root必要source/actual owner PRE通过；作者及root非作者实际正文/完整邻接/自身末注已顺读，POST通过，锁释放，未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-16687` — Daily `2026-02-20`；[exact-v1](https://arxiv.org/html/2602.16687v1) §3/4.2/4.3 Table1/5.1–5.2/6.1–6.3与Limitations/A3。2+2+2=6，typed-token人口与NLL loss-optimum差额深入；fixed token/FLOP非同音频时长、semantic/acoustic/crossmodal分账、exponent范围/scale饱和与旧路径近正文，不采普遍audio定律或cold-start必优。root必要source/actual owner PRE通过；作者实际顺读及root正文/完整邻接/自身末注POST通过，未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-16704` — Daily `2026-02-20`；[exact-v1](https://arxiv.org/html/2602.16704v1) §3.1–3.3、Table6/7、k/c反侧与A1/A4。2+2+2=6，真实prefix rollout与同policy state proxy、跨prefix grouping及保NTP分工差额深入；不授语义真值、等FLOPs或fast-weight免费复用，费用/失配与旧目标就近。root必要source/actual owner PRE通过；作者实际正文/完整邻接顺读，root非作者实际正文/完整邻接/自身末注POST通过，未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-17080` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17080v1) §2/标量与column公式、§4/Tables1–2及§5。2+2+2=6，Orth后scalar vs column统计的状态/几何差额深入；column非严格统一正交、decay联合变化、exact理论与NS实验分开，搜索费用/非矩阵state近正文。root必要原源/actual owner PRE通过并授一段/自身末注窄锁；作者正文/完整邻接已顺读，root非作者实际正文/完整邻接及自身末注POST通过，窄锁释放。未核实现/复现，不授普遍收敛或墙钟加速，非日级验收。

- `SF-2026-ARXIV-2602-17155` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17155v1) §3–4/Eq5/10–13、§5/必要F–G。2+2+2=6，projection-before-orth / query scale / resample state 差额深入；true-gradient SVD 条件、非矩阵路径、预算差异与质量反侧近正文，不采用未经核实的 A100100GB 字段。root 必要源/actual owner PRE 通过并授窄锁；作者实际正文及完整邻接已读，root 非作者实际正文/完整邻接及末注 POST 通过，窄锁释放。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-21321` — Daily `2026-02-27`；[RIDER/E-RIDER exact-v1](https://arxiv.org/html/2602.21321v1) §2–5/B.2/F.1–4。2+2+2=6，SP与loss驻点、mixed-gradient坐标及analog/digital EMA责任差额深入；调参/有限模拟、额外阵列/读写成本及静态/数字回退近文，不授普遍收敛/总能耗。root必要源/actual owner PRE通过授单段窄锁；root非作者已实际独读正文/完整邻接/自身末注，POST通过，窄锁释放，未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-21472` — Daily `2026-02-27`；[The Design Space of Tri-Modal Masked Diffusion Models exact-v1](https://arxiv.org/html/2602.21472v1)。2+2+2=6，physical/virtual batch与AdamW联合重参数及critical区间差额深入；token horizon/临界方向纠正、schedule变化/通信和FLOP反侧/原recipe回退近文，不授γ普遍law或loss=生成quality。root必要源/actual owner PRE通过并授单段窄锁；作者实际正文/完整邻接/自身末注已顺读，root非作者已实际独读正文/完整邻接/自身末注，POST通过，窄锁释放，未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-22610` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22610v1) §3–4/blocks44–60、94–109。2+1+3=6，DP前向限幅与tail severity差额；上界比非真实sensitivity比、clipping频率近似不变、rolling-user邻接与accountant责任、condition损失/费用及DP-SGD回退近正文。fresh非旧packet作者独核必要原证及actual owner PRE，身份/精确版/拟采用命题未变结果复用；获Ch28窄锁，作者已实际顺读正文及完整邻接；root非写入者已实际读正文、完整邻接与自身末注POST通过，窄锁释放，未核artifact/复现，不授整日。

- `SF-2026-ARXIV-2602-22617` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22617v1) §3–4/blocks36–47、64–83。2+1+3=6，同forward随机triplet方向prior差额；BOS/EOS非真实端点、五seed/unique samples与total tokens分账、λ/额外状态费用及NTP回退近正文。fresh非旧packet作者独核必要原证及actual owner PRE，身份/精确版/拟采用命题未变结果复用；获Ch28窄锁，作者已实际顺读正文及完整邻接；root非写入者已实际读正文、完整邻接与自身末注POST通过，窄锁释放，未核artifact/复现，不授整日。

- `SF-2026-ARXIV-2602-22681` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22681v1) §5–6/blocks76–113、173–182。2+1+3=6，sharp/flat drive与damping分配差额；preconditioner非Hessian、uniform/单系数反侧、continuous/commonbasis条件及搜索/投影费用与原optimizer回退近正文。fresh非旧packet作者独核必要原证及actual owner PRE，身份/精确版/拟采用命题未变结果复用；获Ch28窄锁，作者已实际顺读正文及完整邻接；root非写入者已实际读正文、完整邻接与自身末注POST通过，窄锁释放，未核artifact/复现，不授整日。

- `SF-2026-ARXIV-2602-22936` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22936v1) §2–3/blocks41–79、171–177。2+1+3=6，homogeneous norm与名义/有效η耦合差额；replacement、球面条件、非零Bayes floor与horizon必要，PL示例隔离、非任意schedule/CE/AdamW及tuned recipe回退近正文。fresh非旧packet作者独核必要原证及actual owner PRE，身份/精确版/拟采用命题未变结果复用；获Ch28窄锁，作者已实际顺读正文及完整邻接；root非写入者已实际读正文、完整邻接与自身末注POST通过，窄锁释放，未核artifact/复现，不授整日。

- `SF-2026-ARXIV-2602-22988` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22988v1) §3–5/blocks56–83、123。2+1+3=6，X-whitening DMD/near-unit shaping差额；conditional风险mass非radius/probability、同费NoNorm有限干预、normalizer内不外推、7B forward非训练、诊断费用与normalization回退近正文。fresh非旧packet作者独核必要原证及actual owner PRE，身份/精确版/拟采用命题未变结果复用；获Ch28窄锁，作者已实际顺读正文及完整邻接；root非写入者已实际读正文、完整邻接与自身末注POST通过，窄锁释放，未核artifact/复现，不授整日。

- `SF-2026-ARXIV-2602-23349` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23349v1) §3–5/blocks37–51、80–92。2+2+3=7，BF16 signed residual与moments companding差额；梯度dtype混杂/step非全训、省费反侧、scales/padding/checkpoint与FSDPlocal identity、极弱更新未证及高精回退近正文。fresh非旧packet作者独核必要原证及actual owner PRE，身份/精确版/拟采用命题未变结果复用；获Ch28窄锁，作者已实际顺读正文及完整邻接；root非写入者已实际读正文、完整邻接与自身末注POST通过，窄锁释放，未核artifact/复现，不授整日。

- 2026-01-28 来源遗漏补查，arXiv:2601.18302v1：本日具名必要 Source 复用；root 实际逐字拟文、对应正文完整局部邻接 PRE 通过后授本段与自身末注窄锁。已写入，resume_20260128_audit 非作者实际正文、完整局部邻接与自身末注 POST 通过，窄锁释放；原直接反侧与费用/失败回退近正文保留，未核 artifact 或复现。<!-- source-family:SF-2026-ARXIV-2601-18302 -->

- `SF-2026-ARXIV-2602-08287` — Daily `2026-02-11`补查；[exact-v1](https://arxiv.org/html/2602.08287v1) §2/4/6/7、Appendix D/J/I.2。2+1+2=5，随机 token 扰动的输出 agreement 与语义 gate 分责；未中心化 moment 不当 covariance，主文 T 符号与 Appendix D 正确式隔离，简化 OU 与有限训练不授任意 Transformer 稳定保证。root实际必要 Source、owner 邻接与逐字 PRE 通过；root非写入者实际154–170完整局部与162措辞短核及自身末注POST通过，Ch28窄锁释放。未核 artifact/复现，不授 DAY。

- `SF-2026-ARXIV-2602-09396` — Daily `2026-02-12` 补遗漏；[exact-v1](https://arxiv.org/html/2602.09396v1) §4.1–4.3、T1与Appendix A Eq8–10/Algorithm1–2和cost。2+1+2=5，串流梯度历史与实际optimizer后aux/RL投影分责gap定点深入。K5小轨迹window/EMA并非零memory或IID；raw-EMA文字与Alg32/33 projected history矛盾隔离，不采用精确更新recipe，Atari退步/strq与orth²配置费用区别近正文。root必要Source与actual owner PRE通过并授一段窄锁；作者已顺读实际新段与完整邻接，root非写入者实际714–731完整局部/新720及自身末注POST通过，Ch28窄锁释放，不授DAY。未核实现/复现，不授大模型预训练默认优化器、端侧免费或部署world model。

- `SF-2026-ARXIV-2602-08984` — Daily `2026-02-11`补查；[exact-v1](https://arxiv.org/html/2602.08984v1) §2–5、必要 Appendix B/E.2–3。2+2+2=6，内生后续块 target、软 codebook 读出与 token CE 并行的接口深入；VQ beta 项对 representation 的非零梯度与 broadcast 周期 k / floor(t/(k−1)) 冲突隔离，不采用实现无 leak 或严格不影响 representation 保证。单 loss 反退、插入位置与训练/推理费用留在采用边界；root 必要 Source 与实际 owner PRE 通过，作者已写与顺读完整邻接，root 非写入者实际145–178完整局部/新158及自身1837末注POST通过，Ch28窄锁释放，不授 DAY。未核 artifact 或复现实验。

- `SF-2026-ARXIV-2602-12005` — Daily `2026-02-14`补查；[LaCy exact-v1](https://arxiv.org/html/2602.12005v1) §3–6、T1–2/F2–7及Fig10直接反侧，2+2+2=6。只采用GT/CALL target与non-CALL重归一化分工；proxy非真值、15%训练≠22%部署、屏蔽对照forward预算与全调用费用/旧NTP回退近正文。非作者必要Source与root逐字actual PRE通过；作者写后顺读，root非writer实际36–85完整邻接/新64与自身1841末注POST通过，Ch28窄锁释放，不授DAY。未核artifact/复现，不授知识删除或cascade事实真值。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2603-07787` — Daily `2026-03-11`补查；[ARROW exact-v1](https://arxiv.org/html/2603.07787v1) 必要原证96–204/264–361/600–655，2+1+2=5；有限gradient窗口、未中心化Gram逆算子和checkpoint接口的owner具体差额深入，不改评分。review_mar11_continue实际必要Source与Ch28 owner/PRE通过，root授516源注后/518标题前单段和本人注窄锁；作者实际480–575完整邻接（输出末段缺口已补）与Ch30/32交接有效复用。Span、非Hessian、O(dW)状态、任务人口和全费用边界近文；作者实际写入，review_mar11_continue非writer实际完整正文/邻接与本人注POST通过，root已释放窄锁，不授DAY、实现核验或复现。

- `SF-2026-ARXIV-2603-08065` — Daily `2026-03-11`补查；[DDP exact-v1](https://arxiv.org/html/2603.08065v1) §2.1–3.3/§5.1–5.5/Table4–8/Alg1/C必要100–224/424–568/807–842/1075–1078；B843–879仅budget/margin入口，T2/3仅必要正文/头，不称全证明/全表。2+2+2=6，forward非负幅度与retention计数双接口的owner差额深入；不采exactbudget/global最优、纯去随机单因果或质量无损。训练预算/实际runtime未全绑定、细预算质量反侧保报告；mask/teacher/KD/search/removal/backend与独立回归全费用及旧路径近文。review_mar11_continue必要Source与actual Ch28 owner/逐字PRE通过，root授完整结构稀疏恢复段后单段+本人注窄锁；作者actual308–346完整邻接、Ch27/29入口及Ch49 507–538交接回对，已落实窄写；review_mar11_continue非writer实际完整正文/邻接及本人注POST通过，root已释放窄锁，不授DAY、artifact核验或复现。

- `SF-2026-ARXIV-2603-15195` — Daily `2026-03-18`补03/17；[exact-v1](https://arxiv.org/html/2603.15195v1) §2–3/4.2–4.4/4.6–4.8/5.1/5.6，2+2+2=6；dense forward与近似历史Jacobian transport分责，loggap非MSE降幅、延迟反馈/规模与ViT接口反侧、masked dense非吞吐、费用/旧一阶退路近正文。review_mar17_18必要Source与actual owner/逐字PRE正式通过，root授本两段及本人注窄锁；作者实际写入，review_mar17_18非writer实际完整Ch28 337–361正文邻接及1859–1873本人注回对原证/PRE，POST局部通过，不授DAY。未核artifact或复现实验。

- `SF-2026-ARXIV-2603-15059` — Daily `2026-03-18`补03/17；[exact-v1](https://arxiv.org/html/2603.15059v1) §2 A1/A2、§4 Lemma4.1/Theorem4.1及§3.3/4.3/5必要反侧，2+1+3=6；仅整合理想无动量 polar 更新的联合 step/batch 可求和条件与 liminf 结论，严格更快/缺秩桥另行争议隔离，不采用 headline 或实机保证。root必要Source、review_mar17_18 actual owner/逐字一段PRE已通过；恢复后 root 重新授此段及本人注窄锁，resume_mar18实际写入，resume_review17_18非writer实际完整Ch28 561–585正文邻接及1861–1875本人/邻注回对有效Source/PRE，POST局部通过，不授DAY。未核artifact或复现实验。

- `SF-2026-ARXIV-2603-17970` — Daily2026-03-20补03-19；[MUD exact-v1](https://arxiv.org/html/2603.17970v1)§2–3.4/Eq6–22/Alg1–2、§4.1/T2–5及§4.2/T6，必要Appendix A mud_whiten递推。仅一pass rownorm→tril Gram solve→rownorm接口/有限quality-cost；localGram非外层训练证书，不忽略A已有多pass递推，也不授零行数值guard或精确成本比。保小perplexity/CIFAR反退、单GPU/BF16/质量目标与全fee界；未核repo或复现。
- `SF-2026-ARXIV-2603-19149`：[Optimal Splitting exact-v1](https://arxiv.org/html/2603.19149v1)，§3–7/A/B/D/E.3/G，仅共享PT与K分支CPT联合预算、最早边际点与总预算最优分责。保留单模型优势区、1.3B对6.7B反侧、领域聚合而非逐文router评价、optimizer/partition混杂、拟合可识别性/计数矛盾与完整成本；不授普遍最佳分支、privacy/异步hardware实测、recipe或复现。

- `SF-2026-ARXIV-2603-17475` — Daily `2026-03-20`补查；[exact-v1](https://arxiv.org/html/2603.17475v1)必要§3–5/Limitations、B.1/C。原2+1+2=5，采用class/item训练轨迹的测量粒度；保同时出现例外、surfacecue反侧、frequency/heuristic与count对照预算失配、450checkpoint/3seed单架构及全部费用。不采普适阶段、人类认知/内部因果或训练课程，未核artifact/图像/复现。

- `SF-2026-ARXIV-2603-20632` — Daily2026-03-25补03-24；[exact-v1](https://arxiv.org/html/2603.20632v1) §3～6/Alg1～4、Proof8.2～8.4；3+1+3=7，固定block/one-step独立V、weak vs strictunbiased与投影二阶矩surrogate限定；不采Eq14谱范数界/普遍降variance、lazyinner/Adam全程无偏或收敛最优，未核实现/复现。

- `SF-2026-ARXIV-2603-21725` — [CurvZO exact-v1](https://arxiv.org/html/2603.21725v1) §3–4/6/C–E/H必要接口/I–J；2+1+2=5，scalar-response block selector、期望预算与inverse-prob correction差额及variance反侧深入。非负二坐标quadratic反例拒Eq14纯local bound及衍生最优/收敛认证，保局部recipe与任务反退；无Hessian/零guard/稀疏forward成本或最大headline保证，未核artifact/复现。

- `SF-2026-ARXIV-2603-25976` — Daily2026-03-31补03-30；[Somax exact-v1](https://arxiv.org/html/2603.25976v1) §2–4/Fig1–2/Tables3–4，2+2+2=6，curvature snapshot/applied update/cadence 合同差额深入。保留 single-device/static-lane、probe 非 full-planner 归因、row damping normalization 及 SGN 负交互，不授通用二阶收益；未核实现或复现。

- `SF-2026-ARXIV-2604-00260` — Daily2026-04-03补窗；[exact-v1](https://arxiv.org/html/2604.00260v1) §2/3.1–3.4/§4及D.2，2+2+3=7。block prefix单位、smooth bounded条件及同起点两map平均与APR单排列分责；小Adam100epochs best-so-far训练loss不授现代LLM/所有步长普适。未核artifact或复现。

- [HyperP exact-v1](https://arxiv.org/html/2603.28743v1)：§2–3.7、§4架构/设置/4.1–4.5、§5.1–5.2及A/B必要式；只采用Frobenius投影一阶径向消除与weight/update归一改变depth累计尺度。Width依赖typical输入/isotropy/受控shape，depth依赖小步/localJacobians，0.32经验不授普适；固定token/TPP和CEL基线记法不一致，不采宣传倍率、wallclock或任意模型稳定。SqrtGate弱相关条件仅来源保留，不据此新增MoE公式；未核代码/复现。

- `SF-2026-ARXIV-2603-27164` — [daVinci exact-v1](https://arxiv.org/html/2603.27164v1) §3.1–3.2/§4.1–4.4及Tables2/4–5/7–9，只采用阶段、QA来源与浓度协变的有限观察；不归因单一phase foundation、不采固定比例或更深处理普遍更好。Fig12 caption与正文胜负不一致，只保留评价对象敏感性；teacher准备、mixture搜索与全部训练/评价费用未全披露，未核实现或复现。

- `SF-2026-ARXIV-2610-13835` — Daily2026-10-13，窗10-12；[exact-v1](https://arxiv.org/html/2610.13835v1)必要位置、采用边界与actual-owner差额见[本日模型证据](../../papers/2026/10/_sources/daily-20261013/model-evidence.md)。today_models必要Source与逐字PRE经root独立定点通过后授本局部/本人末注窄锁，today_models已最小写入；root已实际顺读新增正文、完整邻接、diff及本人末注，nonwriter POST通过，窄锁释放，不授DAY。保正文entity内顺序、history/current取舍、拟合step-law与完整生命周期成本，必要位置与采用命题仅按本日对应family记录，未核代码、复现或生产SLO。

- `SF-2026-ARXIV-2603-29108` — Daily2026-04-02补04-01；[exact-v1](https://arxiv.org/html/2603.29108v1)S2–7必要，2+2+2=6，仅outer IHVP/hypergradient逐层Kronecker surrogate与bias/damping/cadence接口。保linear-square exact regime/N100、τ1loss1.24优于τ5 1.33记述冲突、Res18/CIFAR10/1000iterations/grid费、BERT100M可训1/7/12层与L2/判分人口变化，EM更强便宜；不采非奇异即强凸/PSD即CG保证，不采有害配方；未核代码/复现。
- `SF-2026-ARXIV-2604-08510` — [exact-v1](https://arxiv.org/html/2604.08510v1) §3–5及必要F/G；固定阈值/未出现人口/组合反序与正确样本FV、表示选择和LOO曲线身份分责。相对最佳阈值、target表示依赖与小规模/配置差异反侧保留；只采用观测sensor，不授因果先修、未知任务预测或最佳数据课程，未核实现/复现。

- `SF-2025-ARXIV-2512-05648` — Daily2025-12-09补Dec08原Anthropic研究披露；[exact-v1](https://arxiv.org/html/2512.05648v1)必要三路forward/backward/ablation与A/B/E/F反侧，2+1+2=5。限样本gradient责任、共同参数例外、代理loss与完整成本，不授安全/零泄漏/所有optimizer权重不变或实现复现。Feynman§6–7 Source/唯一owner及§8修后PRE通过，root授Ch28两段/本人单末注窄锁后Carson实际保存；Feynman§11真实非writer完整正文/邻接/本人note POST通过，root实际回读接纳单项整合并释放窄锁，不代日级DAY。

- `SF-2025-ARXIV-2504-21214` — Daily2025-05-02补May1自然日；[exact-v1](https://arxiv.org/html/2504.21214v1)必要§3.1/3.3/4.2，2+1+2=5。仅objective/可见性与连续信号重构的受限替代分支，不授shortcut全消除、分类收益因果或医疗效能；未来窗口/联合目标与费用及回退近文。Boyle作者；root在本日REPAIR_REVIEW§1实际通过人工公告日、窄准入和受限Source；root另已实际核准本逐字PRE并授唯一窄锁；作者已实际保存正文及本注，root已实际顺读新正文/完整前后/marker、本人注及前注并核diff5增0删，非writer POST通过，已接纳实际整合并释放窄锁，实存REPAIR_REVIEW§2末，不授DAY、实现或复现。

- `SF-2025-ARXIV-2505-00162` — Noether，Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00162v1)，2+1+2=5，标准Source通过后因当前选步预算具体缺口深入受影响§2.1–2.2/2.4/§3、§4必要设置/LM与直接反侧，未读全证明、代码或量图、未复现。仅采HF校正LF一维代理的预算分支；完整实用随机BF收敛、符号/插值recipe、heldout/实机加速不采用。Ohm§26受限Source/5分及§27具体gap/逐字稿通过，root授普通ZO费用段后/ZO-Muon段前唯一窄位，作者已实际保存单段及本人注；Ohm§30非writer实际完整新增/两侧/本人注POST通过，root已实际读回接纳本项整合并释放指定窄位，不授DAY。

- `SF-2026-ARXIV-2610-19844` — Daily2026-10-16窗10-15；[exact-v1](https://arxiv.org/html/2610.19844v1)必要Source及采用/反侧见本日LIVE A7–8与R10/root具名层，2+2+3=7，具体owner差额深入。仅本轮两段的受限接口与理论边界，全部费用及旧路径近正文，不授通用加速/质量、代码核验或复现。reader A8/R15逐字PRE通过，root授指定两段/heading与本人注窄lease；作者已保存并实际读回，独立reader R17实际正文、完整邻接与本人注POST通过，root已释放指定窄lease；作者仅行政同步并实际读回，不授DAY。

- `SF-2025-ARXIV-2506-22255` — Boyle，Daily2025-07-01补Jun30；[exact-v1](https://arxiv.org/html/2506.22255v1)§3–4/T1/A.1/T2–3必要，2+1+2=5，仅训练保全冻结W、投影与物化小产物的接口差额深入。root本日§78实际必要Source/唯一TRAIN-PRETRAINING/作者78.1逐字PRE通过并授指定单段与本人注；保residual shape未闭、早期反退、训练loss非heldout与全费用，未核全部附表/曲线/代码或复现。Boyle已按许可实际保存，已完整self-read，root本日§83已实际完整新增、全部直接两侧与本人注非writer POST通过，接纳实际整合并释放指定窄位；本注仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-04547` — Daily2026-05-08补May07；[exact-v1](https://arxiv.org/html/2605.04547v1) §2.2–2.4/§3 Tables1–2；γ预定linear/β阶段门限、策略分别加baseline，SISNR反侧及walltime/CI未披露。5分，具体owner差额深入，仅采正文受限接口；未核实现或复现。

- Daily2026-05-09补May08：2605.06184v1§3–6/Table1，5分Source R10通过；为Ch28 trace-CPT/推理接口差额深入必要原域，采holds/violated与unparsed/timeout固定分母分账，保同文件非等token、组成混杂/单训练与无显式去重，binary非proof。未核实现/weights或复现；唯一TRAIN-PRETRAINING。

- `SF-2025-ARXIV-2507-01752` — Noether，Daily2025-07-04补Jul3；[BBoxER exact-v1](https://arxiv.org/html/2507.01752v1)§3–5/E.1–2/F/G/H必要，2+2+2=6，有限choice消费者/泛化条件与安全反证深入。Ohm32/33必要原域复用，仅采固定身份与有界比较轨迹的预算分责，不采所印反馈DP/poisoning/一般抽取保证；峰值/DP量词反例、任务反退、少seed和全部forward费保报告。日期/转换字段分责，未核全proof/J/图像/代码或复现；Ohm36正式Source/评分/具体owner及逐字PRE通过，root已协调本指定单段与本人注；作者已实际保存，Ohm60已实际完整新增/完整两侧/本人注非writer POST通过，依root授权本项生效并释放指定窄位；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2507-01154` — Noether，Daily2025-07-04补Jul3；[FlashDP exact-v1](https://arxiv.org/html/2507.01154v1)§3–5/Alg1、A.1/B/C/D必要，2+2+2=6，逐sample/per-layer完整norm消费与GPU同步依赖差额深入，必要原域沿Ohm46实际层复用。只采受限执行接口，不授single-kernel/零重算、flat clipping等价、端到端同epsilon、用户级DP或无质量损失；噪声缩放/累积/会计未闭、配置冲突与全部费用近文。未看图像、核CUDA/accountant/代码或复现；Ohm48正式Source/评分/具体owner及逐字PRE通过，root已协调本指定单段与本人注；作者已实际保存，Ohm60已实际完整新增/完整两侧/本人注非writer POST通过，依root授权本项生效并释放指定窄位；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2507-07101` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.07101v1)§2/4.1–4.5/5.1–5.2/6/A.1–A.2/Tables1–2，2+2+2=6。仅token半衰期/更新与资源条件联合比较；保基线未调、decay/预算变化、MFU反退与搜索全费，不采SGD普优、B1必选或消费卡训练质量。未核实现/复现，变长计数/回退为项目推导；Newton47实际必要Source/6分/具体owner及含0<beta<1修域的逐字PRE通过，root已协调本单段/独立marker/本人注；已按批准稿保存，Newton50已实际完整新增/完整直接两侧/本人注非writer POST通过，生效并释放本精确位；不授DAY。

- `SF-2025-ARXIV-2507-06461` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.06461v1)III–VI/Eq4–14/TablesI–II必要Source，2+2+2=6。只采localcredit/随机binary算子两轴、tile/BN/首层与质量费用，不采用Eq9/13未闭完整梯度或能耗/硬件倍数；软件实验非p-bit实测。未读全推导/算法、图像/代码或复现，接口/退路为项目推导。Newton69/71必要Source/6分与最新逐字PRE通过；root已协调本指定单段/独立marker/本人注，已按稿真实保存，Newton77一次实际完整新增/完整直接两侧/本人注非writer POST通过，已生效释放本精确位；不代整日DAY。

- `SF-2025-ARXIV-2507-01129` — Noether，Daily2025-07-04补Jul3；[exact-v1](https://arxiv.org/html/2507.01129v1)§2–5必要，2+1+2=5，Ohm126真实理论/表/反侧层复用，裁剪前私有预条件几何与映回消费者小gap深入；不采原交叉项/强负矩阈值/任意scale慢变或完整DP-MF抵消、隐私/收敛recipe。保1D反侧/小LM比较条件、全部状态/训练/会计费，未核全一般化附件/实现/复现。Ohm126必要Source/132修后正式采用与逐字PRE通过；保护sample单位不变，root已协调本精确单段/独立marker/本人注，已实际保存，Ohm155一次真实非writer完整新增/完整直接两侧/本人注POST通过，依root协调授权本精确位已生效释放，不授DAY。

- `SF-2025-ARXIV-2507-00994` — Boyle，Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.00994v1)§2–5/7/AppA–C必要/T1–17实际读，2+1+2=5，Ch28目标顺序/切换checkpoint状态小gap深入。只采有限CLM→MLM/消费者分责，保mask与target支持、PFS/CPT不同起点/QA反退/计数与全费限制，不采所有比例最优、原生成保持或普遍省费。未核全图/权重/代码或复现；root89实际必要Source/具体owner/逐字PRE通过并授本单段/独立marker/本人注；作者按批准稿真实保存并实际完整顺读新增、完整直接两侧及本人注，限定两层检查通过；root91已实际完整新增/直接两侧/本人注非writer POST及限定两层检查通过，接纳实际整合并释放本窄位；仅同步既成行政事实，不代表日级DAY。

- `SF-2026-ARXIV-2605-11396` — Daily05-14补May13；作者exactv1§3–4/6/A1/A3/A6必要，2+1+2=5，polar前state分量编码gap深入；root实际§3/4/A3必要层有效，其他作者域分开。保elementwise仍旋向/归一改跨步权重/非独立各向同性、T2/T3质量损、state非总HBM与分解全费；未核实现/复现，root实际必要Source/完整owner/逐字PRE通过并授本唯一单段/本人注；作者实际保存，root非writer实际完整新增/直接完整两侧/本人注POST通过并释放本窄位；仅行政同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-12994` — Daily2026-05-15补May14；[exact-v1](https://arxiv.org/html/2605.12994v1)§2–5/Alg1/Th2.1/D与v2必要受影响域由readerR50一次实际Source、作者有限复用，2+2+2=6/非线性output mean具体差额深入。保冻结路径/光滑性、v2只纠过推不计本日新理论、same-lot联合会计/采样近似、J1三次NS、生成指标反侧与全部费用，不授adaptive无偏/端到端privacy或普遍utility，未核实现/复现。
- `SF-2026-ARXIV-2605-11416` — Daily05-14补May13，作者exactv1§3–5/Limit/A1/C2必要，2+1+2=5，固定shallowtrain/deepfreeze有限反例gap深入；保TP/LS非参数塑性、split非最优、T1/T2及generation口径、重复eval非trainingCI、forward/backward与全费；不授通用层功能，未核实现/复现，root必要Source、actual owner与逐字PRE通过；独核实际域见本日SUP_REVIEW，不冒称作者全部域，root R20实际保存正文、完整直接两侧与本人注POST通过，窄位释放；非整日DAY。

- `SF-2026-ARXIV-2605-13284` — Daily2026-05-15补May14；[exact-v1](https://arxiv.org/html/2605.13284v1)§2–4/Alg1–2/T1、B1–2/C2期望差/D1–2必要，2+1+2=5/learned prefix分布与估计函数具体差额深入，readerR83独核。保匹配真模型处有限MC函数均值零≠参数估计无偏/边际MLE梯度，stopgradient/全局rate不授，LoRA-vs-full混杂/PPL-vsMauve与全prefix/样本全费；current仅v1，未核实现/复现。

- `SF-2025-ARXIV-2509-02803` — Boyle，Daily2025-09-05补Sep4；[exact-v1](https://arxiv.org/html/2509.02803v1)§2–5/Alg1–2/T1–4/AppA1–7必要域，2+1+2=5，谱结构目标/全图训练头与换头consumer小gap。root38已实际必要Source/当前owner/原逐字PRE通过并授本精确窄位，作者按许可真实保存并self-read完整新增/两侧/本注；root40已实际完整新增/两完整侧/本注非writer POST及限定两层检查通过，本精确位立即生效释放。保符号/重根非任意rotation、顺序/padding/小图支持、A4一般谱断言反例、配置/局部反退/跨域未验与全费；不采科学应用/全部理论保证，未核曲线像素/代码或复现，不授DAY。

- `SF-2026-ARXIV-2605-14860` — [NAPTS exact-v1](https://arxiv.org/html/2605.14860v1) §2–3/Eq2–10/Al1必要域；5分，只缓存局部proposal与历史/当前fresh loss验收接口。保累计界/窗口口径未闭、小CNN费用反侧及全局重算/修正搜索；不采完整recipe、普遍收敛/大模型净加速，未核实现或复现。

- `SF-2025-ARXIV-2509-03939` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.03939v1)作者55必要域与Newton87实际III-A/式1–6、V/VI setup/VI-A/B/D/E相关表图注/VII直接复用，2+1+2=5。仅masked学生→clean固定参照/同序列竞争且保MLM；温度候选与.1有披露，保重复负例/权限、nodevscomponent分母、局部反退/联变和全费，不授collapse消除/欺诈语义或普遍泛化。Newton未第三独读全部图/融合域，作者未核像素/实现/原graph或复现；作者当前完整owner两侧已读，Newton93逐字PRE通过，root已协调本指定精确位；本批准一自然段/独立marker/本人注已真实保存，Newton97已实际完整新增/直接完整两侧/本人注非writer POST通过，指定窄位已生效释放；不代表本日DAY。

- `SF-2026-ARXIV-2610-06116` — Daily2026-10-07 Oct6；exact-v1 §2–5/B1–3/C1–2必要；早期软正交塑形/解除与MoE分层日程，保持续/晚加反退、局部谱诊断非整网因果、token/LR预算差异及全部训练费，2+2+2=6。未核artifact/复现；oct11_missing必要Source/date/具体owner及逐字PRE通过，root窄写授权，作者已实际保存并自读；实际非作者POST另记，不预整日验收。

- `SF-2026-ARXIV-2610-05559` — CutBCE，Daily2026-10-07 Oct6；[exact-v1](https://arxiv.org/html/2610.05559v1) §III/IV/T2–3必要证据，2+2+2=6。仅Bernoulli-BCE loss物化/重算与分片执行，不纳推荐效果；保数值/目标适用、ranking另设备和质量非等价，不授全pipeline预算或代码复现。root实际Source/date/owner及唯一段literal PRE通过，作者按窄授权保存；实际非作者POST另记。

- `SF-2026-ARXIV-2610-04204` — Daily2026-10-07，Oct6自然日；[exact-v1](https://arxiv.org/html/2610.04204v1)两侧basis/four-block moments/transport及rank、refresh反侧，2+2+2=6。余块scalar非丢弃，统计搬运近似，memory/steps非全墙钟；root R7必要Source/date/owner通过，本稿literal PRE与实际POST另记，未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2610-04093` — [exact-v1](https://arxiv.org/html/2610.04093v1)，Daily2026-10-07/Oct6，2+2+2=6；§3–6初始化/COO/支持梯度与端到端反退，非bitexact/全梯度，省memory非全速率。root R10必要Source/date通过，literal PRE/实际POST另记，未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2610-06204` — [exact-v1](https://arxiv.org/html/2610.06204v1)，Daily2026-10-07/Oct6窗，2+2+2=6；§3–6/A协议，LR与size归因/单seed/cluster和buyer反侧；reader1 §17必要Source/date/owner通过，literal PRE/实际POST另记，未核实现/复现。

- `SF-2025-ARXIV-2509-03421` — Bernoulli继任Boyle，Daily2025-09-05补Sep4；exact-v1物理pp5–6/8–21与实际Figure5–7必要已读，2+1+2=5。仅预训来源×适配更新权/label/费用，保不同recipe/10%排序反侧、bootstrapSE人口/未读附表与全部生命周期费；不采临床/特化普遍胜/统计或cosine因果，未核code/data/训练或复现。root78实际必要PDF/原Fig5–7/Ch28gap/96.1原PRE与本精确位通过，原一段/独立marker/本人注已保存，root80已实际完整新增/完整两侧/本人注nonwriter POST通过、生效释放。仅同步既成事实，不第三读机制/原证，不授DAY。

- `SF-2025-ARXIV-2509-06806` — Darwin继任Godel，Daily2025-09-10补Sep9；Bacon141首读/作者104一次非准备者实际[MachineLearningLM exact-v1](https://arxiv.org/html/2509.06806v1)§2.1–2.5/3.1–3.3/5/T2–4及B/T6关键反退域，原2+2+2=6/日期/P复用，唯一Ch28跨合成任务条件CPT/context learner差额通过。保JSON全AR目标/teacher forcing边界、RF筛人口非改label/持续task门、有损数值与Qwen非单token、输入摊销非实测速度、逐task/MMLU反退及全部生成/训练/长context/投票/回归费；未核全部B/C/像素/code/原split或模型复现，不回填current改名/后版。原一段/独立marker/本人注PRE/root新位/真实POST仅后到事实，不预DAY。

- `SF-2025-ARXIV-2509-06516` — Daily `2025-09-10`；Darwin继任Godel，Bacon170首必要稿/作者126一次非准备者核。exact-v1 Methodology/Results/Discussion/Conclusion/Eq1–10/T1–7、A末/B–D必要域，原2+1+2=5；仅same-subject近时质量排序的非同时target、feature蒸馏与跨段幅度/相位辅助分责。保SQI非异常真值/相位对齐未闭、任务反退/重叠同源和全费/可信同刻配对退路；不采无损denoise、临床/抑警或SLO/完整recipe。未核像素/原record/split/code/encoder运行复现，不预POST/DAY。

- `SF-2025-ARXIV-2509-05291` — Bernoulli，Daily2025-09-09补Sep8；root99首Source后作者77一次实际非准备者核exact-v1 §3–8/Limitations/B–E/F1–2/T1–7必要域，正式2+1+2=5，唯一TRAIN-PRETRAINING Ch28共享crosscoder跨checkpoint的decoder范数/任务归因份额gap。保IG近似/原<.1阈值方向未闭、绝对份额非绝对效应/零信号、T4重建误差与T7反退、单token筛后人口/mc4代理/字典seed及全费；未核全手注/像素/artifact或复现。root100已实际逐字PRE/当前完整两侧通过并fresh授此精确窄位，作者核锚点后按77.1原一段/独立marker/本人注真实保存；root102唯一实际nonwriter完整新增/完整两侧/本人注与两层检查POST通过，I22生效释放。仅同步既成事实，不第三Source/书段或预DAY。

- `SF-2025-ARXIV-2509-11983` — Sep16补窗/Bernoulli；L116首必要包、作者86一次非准备者实际采用exact-v1 §2–6/Alg1–4/Th1–4主证明/T1–4必要域，2+1+2=5/唯一Ch28条件差额。仅完整momentum投影后的polar与核残差/rank、精确和finite实现分责，保强理论前提、质量/计时反退与全部费用；未全替代附录/图像素/代码或复现，不授原polar无损、固定rank普遍保证或加速SLO。L120纯PRE/root本次fresh精确窄位通过，已按原三项真实保存；Lovelace127唯一actual完整新增/完整直接两侧/本人注POST已通过，I22生效、指定窄位释放；本注只同步既成结果，不第三正文/Source，不预DAY。

- `SF-2025-ARXIV-2509-13310` — root，Daily2025-09-18补Sep17；Helmholtz95必要exact-v1/原2+2+2=6复用，仅当前Ch27/28首owner比较，未第三Methods/GET。唯一TRAIN-PRETRAINING Ch28候选动作与真实执行/整轨迹弱标签共同序列化差额；保未执行候选非反事实、终尾标签非每步真值、FAS/HAS制备/筛选人口、局部pass@1退步与阶段/长度混杂及全部训练/部署费用，不授全域SOTA、无credit噪声或自动执行。未核全案例/图像/代码或复现。Helmholtz143纯PRE通过后root fresh完整Tool Affordance双段→Continual/replay/TFGN完整组，仅保存原三项并完整自读；Helmholtz148唯一actualPOST通过，I22整合生效且本窄位释放。本注只同步既成结果，不第三Source或书段，不授DAY。

- `SF-2026-ARXIV-2606-13867` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.13867v1)§2–5/A2证明必要，3+2+2=7，fractional目标/原矩阵与当前迭代双状态接口深入。保正归一谱/原定理范围、局部吸引与存在极限非有限bf16保证、phase反侧/同seed与局部step计时及全费，不采完整guard/最优schedule或全程收敛。作者唯一首备，jun16_review§47必要/actualowner/原单段PRE一处尺度修句通过并窄授，作者已真实SAVE，jun16_review§49已实际读回完整新增/两肩/本人trueH2注并soleactualPOST通过，窄位释放；仅行政同步既成结果；未核全附件/实现/复现，不预DAY。

- `SF-2026-ARXIV-2606-16371` — Daily2026-06-17补Jun16；root§44唯一首次必要§3–7/B2/B5复用，原2+1+2=5，仅lefttransform缓存×当前momentum与probe/refresh完整费用差额。保proxy非Gram条件、理论前提/固定solver身份、质量反退与hostdevice同步反侧，不授精确新率/未测融合或SLO；未核kernel/复现。root§48实际必要/actualowner/逐字PRE通过并窄授；作者已真实SAVE，root§49已唯一实际完整POST通过，本指定窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-16246` — Daily2026-06-17补Jun16；exact-v1 §2–4.7/T1–4/A/C/D/E必要，原2+1+2=5，固定语料增强/普通AR恢复及noise×offset交互具体差额深入。保FIM非全无益、正文排名/组合概括与表数冲突、WSD选点/不同总步、未额外near-dedup、有限规模/未披露重复与全费，不授所有增强协同/全局最优/省费或部署SLO；未核代码/像素/复现。root§64整体必要/actualowner/逐字PRE通过并窄授；作者已真实SAVE，root§67已唯一实际完整POST通过，本指定窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2510-01578` — Hilbert，Daily2025-10-04补Oct03；SPAMP原2+1+2=5，Lagrange R182互斥首次exact-v1 §2–5/Alg1/T1–5/直接公式与caption必要由作者另一角色采用。只coordinate power→hard norm projection与raw/shaped/actualupdate测量分责gap；保小坐标放大/方向变化、当前尖峰EMA与Adamstate反侧和全费，不采错误下降推导、T3/T4未闭幅值为稳定证据、通用δ/收敛或净速。有限validation原数保于日报，不冒shape因果；未核图像素/代码/复现，PRE/POST只据唯一reader真实层。

- `SF-2025-ARXIV-2510-01447` — Hilbert，Daily2025-10-04补Oct03；SoftAdaClip exact-v1 §3–7/Alg2/A1–3/B1–3/T1–4/Alg3及直接caption必要，原2+1+2=5/R183通过。只同g/C平滑径向形状与自适应/组loss评价接口gap；保严格norm界、aggregate反事实/小C噪声、自适应会计与组人口/reduction/统计反侧、有限正反及全费，不授完整recipe、DP/公平/临床保证或净速。B3具名差值cell不采用，激活/loss文字不冒实现；未核图像素/外部Opacus/代码或复现，PRE/POST只据唯一reader真实层。

- `SF-2025-ARXIV-2510-01650` — Hilbert，Daily2025-10-04补Oct03；Elsa原2+2+2=6，A220/R236 exact-v1 §2–6/T1–3/A全Alg1proof/B1–5/T4–5必要与反侧。只global NTP的dense-x/sparse-z/dual-u及weighted projection/auxstate精度consumer差额；保S非有限/limitpoint非全局、weighted非Euclidean下降、Adam moment非精确Fisher、main/B3 dtype与clock未闭、低数据/半结构反退和全费，不采完整proof/recipe、v2速度内存或部署净速。原420311B partial止C/T6非完整HTML，不强全C队列；未核图像素/code/权重或复现，PRE/POST只据唯一reader真实层。

- `SF-2025-ARXIV-2510-01929` — Hilbert，Daily2025-10-04补Oct03BJT；[ILM exact-v1](https://arxiv.org/html/2510.01929v1)旧3.2/4.1/4.3必要及独核复用，Lagrange R305只新3.3/4.2/4.4/T3–9缺层由作者一次采用，2+1+2=5。仅loss-inputgradient→共享词表读出重构的higherorder辅助目标；保纯梯度/含embedding方向分责、grad0直通反侧、bigram/pad人口、逆向非唯一来源、全部forwardPPL退步/攻击tokenmatch非安全与全费。不采完整inverse配方、因果grounding或无损鲁棒，未核payload/代码/训练复现；整体PRE/真实SAVE/selfread/唯一POST只据本日canonical实际层，不由本注预签。

- `SF-2026-ARXIV-2610-31728` — Daily2026-10-27，exact-v1 §3.2/4.1–4.4/5–7必要，2+1+3=6；仅conditionalmean的isotropic反侧、采样/可靠性与averaging/tracking分账。保sqrt仅辅助closure、criticalcase/局部条件、B_eff非分布/长期等价、fastslow沿既有设计/单run及全费；不授完整Transformer收敛/通用平衡或净速，未核全证明/代码/复现。实际独核/POST见本日REVIEW。

- `SF-2026-ARXIV-2610-32141` — Daily2026-10-27，exact-v1 PDF §2–4/Algorithm1–2/B.1 scope必要，2+1+2=5；仅固定曝光与loss贡献双轴/LARE统计接口。保SGD同点均值非trajectory/nonlinearoptimizer等价、mask两分母、未见域/时序、受限noise动机与单run/外部比较混杂及全费。ActGD只作实际控制配置，不另采用全部推导；未核全proof/代码或复现，不授普适Pareto/净训练加速。实际独核/POST见本日REVIEW。

- `SF-2026-ARXIV-2610-32465` — Daily2026-10-27，exact-v1 §3–5/6.2/7必要，2+1+2=5；仅stale perturbedgradient/EMA→spectral perturbation与fresh/lag分责。保启动/历史state与NS成本、理论平滑/噪声/固定ρfloor、三seed小模型/量化绝对与相对反侧及全费；不采用全部OP逐式、未核硬件timing或通用rate，未核全proof/代码/复现。

- `SF-2025-ARXIV-2510-09378` — Fermat，Daily2025-10-14补Oct13；exact-v1§4–7/AppA/E/G必要，2+1+2=5，线性化GN内层近似参照/迭代与总费gap深入，Planck R34关键反侧通过。保PSD非可逆、innerMuon非oracle、240M对40M批次与H100小时/天反侧及全费；未核实现或复现，不采复杂度上界。整体PRE/SAVE/fullselfread/实际POST按本日canonical真实层。

- `SF-2025-ARXIV-2510-12402` — Herschel，Daily2025-10-16补Oct15；整体消费Cicero R18/19 exact-v1 Alg1–2/§3.1–4/§5表2、4/Remark2首次必要，2+1+3=6，decay支集与任务update/历史统计分责差额深入。保随机mask反侧、eta/batch噪声条件及全费，不采固定batch精确驻点/完整连续理论或免调参。未第二Methods/代码/复现；整体PRE/真实SAVE/完整自读/solePOST仅本日canonical后到真实层。

- `SF-2025-ARXIV-2510-12184` — Herschel，Daily2025-10-16补Oct15；消费Cicero R17 exact-v1 §4.1–4.3/T2–3首次必要，2+1+2=5，仅视觉key列attention群组/冻结teacher projector与维度映射的监督对象差额深入。保三stage全费、VAT单用GQA与TAF单用Winoground反退、Eq4负KL方向未闭，不授唯一瓶颈/任意异构或免费。未第二Methods/代码/复现；整体PRE/SAVE/fullselfread/solePOST只本日canonical实际层。

- `SF-2026-ARXIV-2606-19168` — exact-v1 §3–7/T1–7/B/C，2+2+2=6深入；仅segment后自评格式及跨阶段继承/非撤销分责，保mixedjudge自标签混杂、rawfinetune失效/质量反侧与全费，不采用安全倍率/深度alignment/开源抗任意更新；未核实现或复现。 sole必要/完整PRE及实际SAVE/fullselfread/独立POST均已通过（本日SUP_REVIEW R42–R64实际层）；仅同步既成状态，不另授DAY。

- `SF-2026-ARXIV-2606-18080` — Daily2026-06-18补Jun17；exact18080v1，消费sole§122必要2–5/B。只fullbatch三状态EoS模型/η-v-ρK与floor身份；C3/慢变/近top等条件不削，quadratic与精确误差/selfstability未证。RTXPro6000/FP32/seed0/CIFAR小子集/无增强wd、EF K8-v-CF K4和HVP全部费，非LLM/Adam或所有spike因果；未核code/复现，原5不变，sole§126完整PRE通过，实际SAVE/selfread，待sole实际POST。

- Daily2026-06-18补Jun17；exact18164v1，本作者§78必要3–6/A/F/I/J、sole§130 key；按sole具体纠正§82遗漏，改有限共同学习稿非重Methods/改分。仅A/R/S反馈与带恢复的local-v-rollout近似，特殊fixedembedding/value/teacherforcedstate不泛化标准MLP；logit相关/variance增长使跃升偏早，J头数/频率共同变化/100seed/fullbatch和全费保留。hardware/precision/总wall未披，未核全A3/E/code/复现，原5不变，待sole一次PRE/actualPOST。

- `SF-2025-ARXIV-2510-21019`：Daily2025-10-28补Oct27；exact-v1必要层、2+1+2=5，R14通过。仅adapter/head梯度分工，不采用平坦极小值普遍保证、全LLM/端侧结论；未核实现/复现，完整PRE/SAVE/自读/solePOST据本日实际层。

- `SF-2025-ARXIV-2510-21314`：Daily2025-10-28补Oct27；R19必要/R25实际gap，2+2+3=7/理论深入。仅optimizer-state相对误差/horizon充分条件，保masterFP/其余精确/无over-underflow/exactSVD及有限实验；不采默认FP8或Muon普胜，未核kernel/实现/复现，完整PRE/SAVE/自读/solePOST据本日实际层。

- `SF-2026-ARXIV-2610-34689` — Daily2026-10-28；exact-v1 §3–5/T1–2，2+1+2=5，只GT phrase/GT-prefix teacher逐token输出、一致性与两独立归一loss支路。保extractor/MiniLM/.6-.8及domain rules可错、single pair/冻结视觉/LoRA r8、96×NVIDIA H20、平均每run52h20m/2epoch/3seed means、MapLMv2略低SFT及50% LingoQA消融无独立显著性；唯一reader另定点核§4.1原句确认96为GPU数，不代表完整成本已配平；全部制备/teacher/训练费。不授truthgate/驾驶安全或复现。 root授精确窄位，原必要/日期及本轮actualowner/完整稿PRE已通过；SAVE/actualPOST以后到本日ARXIV_MULTI/REVIEW为准。

- `SF-2026-ARXIV-2610-35130` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.35130v1) §2/4.2–3/I1–4/I6–7首次独立必要/date通过，2+1+2=5；author只核拟采机制与actualowner完整两肩，不重授已24938 mix/polar/inverse。只layer-Gram eigenbasis周期候选及恢复身份，Gram对角非Hessian/统计独立；DecorQ/static比较单seed短20k点估计，DCT Kfull与124M ModuleAll有退，不授必优。§2 gamma=1/RMS(stack)与I3 s=1/sqrt(max)、GPT1024/全体2048、Qwen4B PP2/PP1及LR叙述/表冲突均未闭，不采唯一可复现recipe/因果归因或全理论。保whole-stack缩放绑定/finiteNS/decay/全费与旧路径；未核全证明、代码或复现。Root只授24938后单段/本人注，真实POST以后到记录为准。

- SF-2025-ARXIV-2510-24967，Daily2025-10-31补Oct30，6分；exactv1§3/T3及§5主表必要域本日记录，R62必要已通过。仅trial新点资格/coarse-full分支；保局部强条件/额外试探、T2零fine与正文always冲突、logistic标签/Poisson资格及式37不采、未核随机/全部selfconcordant证明/像素/实现/复现。不授任意NN保证，R63全文PRE/root窄位后实际SAVE，自读/POST据本日实际层，Draft。

- SF-2025-ARXIV-2510-25170，6分，Daily2025-10-31补Oct30；exactv1§3–4/R60必要复用，仅coarse底层+dense顶部的stage初始化/原分辨率回归接口。保GbGt/降轴不齐不照recipe、validation/test、全部双训练/I/O/并发删样本、时间矛盾/大batch反退；不授AI4Science采用/通用加速，未核像素/实现/复现。R67全文PRE/root窄位后实际SAVE，自读/POST据本日实际层，Draft。

- SF-2025-ARXIV-2510-25315，6分，Daily2025-10-31补Oct30，exactv1§4假设/§5两离散/§6实例/7.2、R21必要复用。只分布步长/实际粒子consumer差额，保配对距离上界、核score/全粒子费、非测地凸反侧与500/1000迭代不齐，不授任意NN理论/无超参/LLM速度；未核全部证明/像素/代码/复现。R67全文PRE/root窄位后实际SAVE，自读/POST据本日实际层，Draft。

- `SF-2026-ARXIV-2610-33496` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.33496v1) 首次必要3/4.2–6/5、7/Limitations、9与11局部证明、12/13/14.1/14.3/14.6由sole独核，2+2+2=6。作者只fresh4.4–6拟采域与geometry09608→Adam22407完整两肩/continual交接，不第三Methods。Server同坐标bins的subspace/sign qualification与个性化accepted方向pull不同于localreuse；§9无scoretile可直接share，不说所有reuse过同server门。旧gate fixedinput且不受weightdecay才不变，prior-selected component仅本轮一次acceptance精确保留，非全T/后续localtraining/跨轮基更新的行为不变；pi单client占优也可过threshold，不授private方向绝对保护。Qwen main OP51.52vs49.27/BWT−4.68vs−6.99是clientmeans，不据此推clientspread/独立seedCI；低样本LA/OP反退、mergeprotection改善learning但未减forgetting。五client近IID/fixedseed，serverassembled先前chance3–7%未评，非可交付全局共识模型。每task存储增长、Gram/SVD/eig、warmup与50stepcalibration全付费，hardware/dtype/fullwall未给，不授隐私。精确abs唯一v1Sat24 06:55:24UTC，无Comments早正文信号；DOIregistered27 04:05:05Z/findable/title/arxiv.content联BJT27。未核代码/全部trace或复现；root仅授09608:end后/22407前两段及本人注，actualPOST以后到REVIEW为准。

- `SF-2026-PYTORCH-215-W44` — W44；2+2+2=6，BC SAC effects/NCCL/FSDP2/DCP及Security受影响域深入；仅ordered-effect重放状态资格新增，版本/后端不泛化。未本地运行/复现；本作者实际SAVE与完整自读后，唯一非writer实际POST以后到本周REVIEW为准。

- `SF-2025-ARXIV-2511-01234` — Daily2025-11-05补Nov04BJT；[VarPro exact-v1](https://arxiv.org/html/2511.01234v1) §2–3/4.1–4.2/5–6/AppA–C必要，2+1+3=6，仅精确value消元/Schur曲率与内层求解资格差额深入。PDF33p首面/13–15窄核，保元数据四作者与正文五作者冲突/占位非发表、Th5非严格max反例、strictconvex≠D正定/IFT非必要、负方向守恒与gauge、近似解及全部费；小平方loss实验不授LLM CE/泛化或墙钟加速。未核图像素/原引用全证明/代码或复现；完整PRE/实际SAVE/fullselfread/sole磁盘POST仅本日canonical后到事实，本注不预签。

- `SF-2026-ARXIV-2611-02529` — Daily2026-11-04（Nov03BJT）；[Muon-SW复核 exact-v1](https://arxiv.org/html/2611.02529v1)，原件`papers/2026/11/_sources/daily-20261104/slice22-2611.02529-v1.raw`。`nov04_source_slice`首次必要读§3方法/§4预定设计/§5主要结果及直接反侧/§6讨论/§7限制，3+1+2=6，纠错只深入LR–WD比较域。保同名义超参非同有效收缩、L3二维调优/四pairedseed仍有非零小残差、L4/L6仅一维/单seed/外网格拟合、WSD异常不授累计decay唯一解释、小档law迁移误差与compute-equivalent非实测总墙钟；全部搜索/确认重训/数据与数值回归费近正文。不推生产规模必增益、不将调优缩小差额改称无效；未读全旧SW论文/81日志、代码或复现。root实际owner/完整稿PRE并授28743完整段后/Architecture标题前一段及本人注；本人实际SAVE并完整新增/直接两肩/本人注自读，实际POST待root，不预I/DAY。

- `SF-2025-ARXIV-2511-04035` — Turing，Daily2025-11-08补Nov07；exact-v1 §II/III-A–E/IV/V表I–III/VI，2+1+2=5，R7准入/date/R10必要。只弱标签alignment图与decoder历史近似，保独立并发2504.06963角色、wav2vec特征/合成70%非工业与两反退/费用；不授任意AR精确、完全从零或实时保证，未核代码/复现。PRE/SAVE/自读/sole实际POST仅本日canonical真实层。

- `SF-2025-ARXIV-2511-03809` — Turing，Daily2025-11-08补Nov07；exact-v1 §3–8/T1–4，2+2+2=6，R7准入/date/R10必要。只近期proxy→window/cooldown→batch控制的受限分责，保coordinatevariance非SGDnoise、Eq7/§4.4冲突、3/5seed分开及ViT/ResNet反退与完整profiling费；不授普适五epoch、架构唯一因果或LLM净加速，未核代码/复现。PRE/SAVE/完整自读/sole实际POST只据本日canonical。

- SF-2025-ARXIV-2511-02933 — Faraday，Daily2025-11-07补Nov06；GenerativeHints exact-v1 §1–7/Defs1–8/Alg1/T1–3及AppA.1–A.3/T4–7必要，2+1+2=5，TRAIN-PRETRAINING具体gap加深。仅G提供无标签关系监督载体与真实/virtual交替接口，保有限支持/h保义/共同错误、温度印式非完整recipe、额外update/FID与任务反退/全费；不采用医学真值、全输入空间/通用不变性或净速。未核图像素/代码训练复现；sole原完整PRE/root精确位/实际SAVE/selfread/同solePOST以后到canonical真实层，不预签。

- `SF-2026-ARXIV-2606-25165` — Daily2026-06-26补Jun25；[exact-v1](https://arxiv.org/html/2606.25165v1)§3–4/T1–2/window必要，原2+1+2=5/诊断-v-replay接口深入。只饱和argmax-v-gold分项/时间窗-v控制效用分责，保CM=1非perfectconfidence、rank离散/ties、NKL饱和与KL叙述/正slope方向/zero/控制集未闭，不补recipe；保小CNN双集/3interventionseed与真实反退及完整测量训练费，不授LLM通则/自动恢复。未核实现或复现；root R78完整PRE后窄SAVE，source_a唯一actualPOST以后到记录为准。

- `SF-2026-ARXIV-2606-27216` — Daily2026-06-27补Jun26；[HiMuon exact-v1](https://arxiv.org/html/2606.27216v1) §4–6/Algorithm1及§7必要，2+2+2=6。仅finite-tile异map/跨tile谱损失、√T幅度与batch/chunk执行分责；保弱关联capacity反侧、single-seed短DDP/FSDP非directtimed、graph/workspace混因与全费，不采等价全Muon或长训无损，未核artifact/复现。

- SF-2025-ARXIV-2511-03219 — Faraday，Daily2025-11-07补Nov06；MCPMix exact-v1 I/III全部Eq1–8/Alg1/梯度、IV设置/T III-IV-VI-VII及V/VI必要，2+1+2=5，TRAIN-PRETRAINING输入mix与loss双gate gap加深。只一般learner目标，非LLM预训或医学采用；保条件mask非保真、hard非总真/soft非固错、软reanchor/时钟recipe未闭、局部反退/总生成训练费，不采完整配方/最佳或净速安全。未全其他表/图像素数据代码复现，PRE/root精确位/SAVE/fullselfread/solePOST只本日canonical实际层，不预签。

- `SF-2025-ARXIV-2511-00674` — Sagan，Daily2025-11-05补Nov04BJT；[exact-v1](https://arxiv.org/html/2511.00674v1)§2–5全部核心推导/Th1–2/Prop3.1/3.4与完整proof必要，2+1+3=6。只采用球对称单步surrogate的光滑q弱谱均匀化和满列秩/高矩阵kink边界，保二次等号、宽/秩亏限制、非constructive阈值与全费，不采真实Hessian各向同性/严格改善/LLM多步收敛或净速。Fig1只caption/文字，未核像素/原引用全实证、代码或复现；完整PRE/root精确位/实际SAVE/fullselfread/sole磁盘POST只本日canonical后到事实，不预签。

- `SF-2025-ARXIV-2511-00874` — Sagan，Daily2025-11-05补Nov04BJT；[FewerBits exact-v1](https://arxiv.org/html/2511.00874v1)§2.2/3–6/Limitations/T1–3、A–D全部proof/E设置必要，2+1+2=5，仅条件逐样本batch噪声/共享权重误差差额深入。保Eq15-v-25/28对象、双侧乘积项与本人有限5倍方差反例、QAT非原fullprecision无偏、SGD非Adam、固定step曝光/任务反退与全费，不采通用4倍或edge净收益；图仅caption，未核代码/FPGA/训练复现。全文PRE/root精确位/实际SAVE/fullselfread/同sole磁盘POST只本日canonical后到真实层，不预签。

- `SF-2025-ARXIV-2511-01061` — Sagan，Daily2025-11-05补Nov04BJT；[v1](https://arxiv.org/html/2511.01061v1)§2–6/B1必要与[当前重要修订v2](https://arxiv.org/html/2511.01061v2)§2–7/T1–4必要，6=2+2+2，唯一家族不重复评分/不反投2026数字。仅冻结前缀缓存资格与stage停止/每层更新预算差额，保局部backward、cache反退、A/B非同工作点、独调/optimizer混杂、板卡积分/allocator口径与全费；不采功率不受停止影响、通用省能/因果或LLM资格。图仅caption，未核代码/归档/preregistration commit或复现；全文PRE/root精确位/真实SAVE/fullselfread/同sole实际POST仅本日后到真实层，不预签。

- `SF-2025-ARXIV-2511-05811` — Daily2025-11-12 补Nov11；MOSS exact-v1 §3.1–3.2/Eq2–10、§4/T2–4、A–D必要，2+2+3=7。只采用粗FP32/细power-of-two scale分解与内积/epilogue/metadata费用，以及预测包络须绑定真实optimizer更新界的反侧；不采用普遍SNR、原Eq8–10安全保证或lossless/34%净收益。8 Hopper/7B/短程与长程baseline缺失、质量反退、steps/batch口径限制留本日必要包；未核kernel代码/图像像素/复现。PRE、实际SAVE/全段顺读及same sole实际POST按本日真实记录，不预签。

- `SF-2026-ARXIV-2611-04611` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04611v1)，2+1+2=5；R66 exactv1 2–4/6必要及完整PRE；只逐样本向量抵消预算/实际selected backward，保原B分母/非单调prefix/weighted与V0零/epsilon数值、raw末层非optimizer轨迹、matched时间反侧与全费；作者实际完整双肩接受/窄SAVE/fullselfread，sole实际POST只据后到本日记录，不预I/DAY；未核代码/复现。

- `SF-2026-ARXIV-2611-04465` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04465v1)，2+1+3=6；R68 exactv1 2–4/6主文定理1–3/Alg1必要及完整PRE；只OV预处理冻结→KQ阶段/谱margin与概率floor/有界排序泛化，保正交均匀zero/exactpolar/fullbatch/步长强前提，不授全附录证明/随机深层LLM收敛，分解与全费；作者实际完整双肩接受/窄SAVE/fullselfread，sole实际POST只据后到本日记录，不预I/DAY；未核代码/复现。

- `SF-2026-ARXIV-2611-04797` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04797v1#S3)，2+2+2=6；helper S88必要/S89实际gap完整PRE，仅块谱ZO搜索及输入变换/原INT4部署身份，保小扰动/退化谱条件、BF16候选训练/量化R非理想等价、first200非全集、GUI温度混杂/手机单user与全部费用ND。作者实际亲读完整双肩后接受窄SAVE/fullselfread，sole实际POST只按后到本日记录，不预I/DAY；未核代码或复现。

- `SF-2026-ARXIV-2611-04987` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04987v1)，2+1+2=5；sole S74原证/S79具体gap深入及完整PRE；仅当前batch逐例SE→link方向证据→EMA，保rank交换性/精度/hybrid绑定非全部state峰存减半、FT反退/早末horizon和finalfastpath非全程证书/4.6%正文恢复与全费；作者亲读完整双肩接受窄SAVE/fullselfread，sole实际POST只据本日后到记录，不预I/DAY；未核实现/复现。

- `SF-2026-ARXIV-2611-04113` — Daily2026-11-05窗Nov04；2+1+3=6；helper S146 exactv1 §2–7/A.1–5/B必要与理论/actualgap深入、S147完整两段PRE。作者实际读ES-at-scale完整前肩/逐过程anchor完整后肩及Ch27/29交接接受。仅relativepopulation-v-parent与扰动σ/提交α、noise/curvature/N预算；保sample-v-population群内耦合/非At条件定理、indefiniteQ/overshoot/非全局optimalσ与完整norm集中界未授、fixed800训练/诊断群体非训练seed和全费。未核代码/本人复现，窄SAVE/fullselfread后sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2025-ARXIV-2511-06086` — Daily2025-11-12补Nov11；MuonAll exact-v1 II/III/Alg1/IV TablesI–IV/V由same sole R119首次必要、writer消费，2+1+2=5。仅一维对角嵌入-v-row几何及hybrid退路gap深入；保印式NS正号反例/映射与guard未闭、不同LR/局部反退、作者更高墙钟和全费。不采通用全参数收敛/无损/净速，未核代码/图像素或复现。完整PRE/实际SAVE/fullselfread/同sole磁盘POST以后到canonical真实层为准，不预签。

- `SF-2025-ARXIV-2511-06477` — Daily2025-11-12补Nov11；DyKAF exact-v1 §2–6/Prop1–5/Alg1–4/T1–4及B–G必要由same sole R123首次必要、writer消费，2+1+2=5。仅动态重排Kronecker factors-v-basis/second-moment消费者gap深入；保非真实Fisher、c=0反例不反驳条件定理、印式维度/符号及状态guard未闭、预训full二阶矩、局部反退/全费。Qwen SOAP85min-v-DyKAF107min为约25.9%更慢，不采精确自然梯度/普遍净速；未核代码/全图/高阶推广或复现。PRE/SAVE/fullselfread/同sole磁盘POST以canonical真实后到层为准。

- `SF-2025-ARXIV-2511-06686` — Daily2025-11-12补Nov11；MIMO exact-v1 §2–5/主Eq3–15/Alg1/T1–3/B/C/D/F必要由writer、sole R248独核，2+2+2=6，仅unihead optimality-gap优先/有限penalty与真实fusion consumer gap深入。认可固定heads/分离encoder/PL/有限Cμ/μ条件下Prop2合法桥接及近可行性，不把印式省步当已反驳；保GD驻点非global、f*估计/变μ、单模态反退/三seed std-v-单seed subroutine与全部训练费，不采20x总净速或普遍无损。图像素/代码/实训未核，PRE/授权SAVE/fullselfread/sole实际POST仅以后到canonical。

- `SF-2025-ARXIV-2511-05926` — Daily2025-11-12补Nov11；exact-v1六页PDF必要same sole R303首次准备，writer消费，2+1+2=5，仅训练状态/有限surrogate-memory/controller gap深入。保五feature/feedback梯度与时钟未齐、500历史优先高loss非泛化oracle、PTB64context/各自bestval110.4→102.6非heldouttest、多31%训练时间与全部三模型费用；trainloss3.1→1.91和36.1%及目标口径不混，不授完整recipe/通用避免过拟合/净速。未核像素/源码或实训；原完整PRE/窄位SAVE/fullselfread/sole实际POST仅本日canonical实际层。

- `SF-2025-ARXIV-2511-05730` — Daily2025-11-12补Nov11；QiVC exact-v1 §3/4.1–4.5/Eq1–15/Alg1/全T5–6/§6必要same sole R367首次，writer消费，2+1+2=5，仅实际noise law/参数正则/确定consumer gap深入，不开展biosignal临床或量子硬件。保Eq4投影非全norm与Eq5全正交的区别、独立球面旋转law不变、p替换均值非0/部署μ非真均值、球面/固定坐标对满维Gaussian的奇异KL，拒完整GaussianELBO/纠缠优势；softplus已在Alg1不虚称无正值护栏。原RFR/下采样/LSTM共同变化、subject/record/window划分未披、T5/T6 CirCor印95.55与fold均值94.55及首段另口径不强并；分箱含义/selectedfold/AUC不证校准。QR/noise/scale/全fold和独立回归费用保，未核图像素/code/实训或临床复现；原完整PRE→真实SAVE/fullselfread→same sole实际POST只后到层。

- `SF-2025-ARXIV-2511-05929` — Daily2025-11-12补Nov11；CoMA exact-v1完整Methods/Eq1–10/DyViT/DM-MSA/Experimental全T1–4与ablation必要writer首次，2+1+2=5，仅互补观察-v-当前gradient覆盖与一步滞后shadow版本gap深入。保frozen互斥输出MSE常数项不新增adaptive梯度、非EMA/不是双branch均训、mask插值/保留ratio及Eq6跨stage shape未闭不补recipe；窗口由p确定非内容routing。DyViT-v-ViT/300-v800预算分开、ConvNeXt重构好而分类弱、T3 APmask对Hiera+.2非1.2/对MAE+1.6非2.6和全双前向/训练/下游费保。4H200141GB/9.5h每100epoch仅作者scope，precision/seedCI/fullwall未披不补；未核像素/code/实训，不采dense每step监督、完整印式/MAE普遍误收敛或净速，原完整PRE→真实SAVE/fullselfread→same sole实际POST只后到层。

- `SF-2025-ARXIV-2511-05963` — Daily2025-11-12补Nov11；Next-Lat exact-v1必要same sole R382首次，writer消费，2+1+2=5，仅future hidden目标/梯度路径与部署consumer具体gap深入。保stopgrad非EMA/全encoder冻结、冻结head仍可对输入传梯度；充分状态定理需全部真实条件与转移精确，不授有限loss的收敛/最小bits。Alg B1,1接BT−1,D shape/undefined belief_interval与SmoothL1累计los_kl而loss_next_h0未闭不补代码recipe；Manhattan合法turn非唯一gold、detour95tie/一致.71可常错、有限rank非全局minimal。H100NVL训练3.72 vs d1 3.26/d8 1.89/JTPd8 2.61iter/s、57→66M train/部署57M及全部主辅路费用保，不授RNN替代/KV节省/真实world或净速。未核code/像素/复现；完整PRE/窄SAVE/fullselfread/sole实际POST只本日实际后到层。

- `SF-2025-ARXIV-2511-06653` — Daily2025-11-12补Nov11；HiMoCLIP exact-v1 §3–5/Eq1–6/T1–6/A1–2证明/C1–5/T8–9必要same sole R424首次，writer消费，2+1+2=5，仅batchPCA auxiliaryview/正例目标与部署移除gap深入。保层variance和排序非PC次序(.6+.6-v-1反例)、cos分母反例1→.196→.148、两InfoNCE无strict约束；K>3 Pearson.8的1,3,2,4仍非单调。C4承认strict未保，SSI/同池选点与8H100/b1024/10ep/248tokens、τ/短caption反退和全部SVD/训练/回归费保；不采语义层定理/严格次序/普适净速。未核像素/code/实训；全文PRE/原稿SAVE/fullselfread/sole实际POST只本日真实后到层。

- `SF-2026-ARXIV-2606-32005` — Daily2026-06-30补Jun29；唯一PMLR liu26d/date-issued Jun29正式事件，2+1+3=6；same sole R66官方PDF p1–6定义/Algorithm1/Assumptions1–3/Th1/Cor1与p7直接背景首次必要，作者消费，仅RR law/合理步长/weighted-average consumer-v旧分析条件差额深入，不全24页proof。保component convex、x*存在、σ*为最优点component梯度方差、有限K阈值/order非逐轨支配与未知D/σ*步长选择，未计shuffle/I/O；纯理论无HWprecision/benchmark/LLM/Adam推论，未核代码复现。PRE/actualPOST依本日REVIEW。
- `SF-2026-ARXIV-2607-01474` — Daily2026-07-04补Jul03；2+1+2=5，作者首次标准必要，仅loss-source频率组各自momentum→norm求和的统计接口差额深入。保δ非unitnorm/有噪声与组数反侧、重采样人口变化/条件理论非泛化、小分类模型与全部HPO/验证费用；FedHOO只Report保2^K验证/partialparticipation限制，不采通用速率/全部recipe。未遍A proof/D/E/代码或复现，不授LLM普适/隐私。root必要Source/完整PRE及指定窄位已授；作者真实SAVE/selfread，actualPOST仅据本日canonical后到事实，不预签。

- `SF-2026-ARXIV-2611-12832` — Daily2026-11-11；2+2+2=6，exact-v1 §2–7/9–10。只采precision验收平均loss与曝光受控rare-fact recall目标分账；保matched-loss不同stage/readout、fullFP4偏差不等零均值机制、小模型合成事实/软件仿真与全费。不授固定倍率或native吞吐，未核artifact/复现；root必要/完整PRE R18已过，本次窄写后actualPOST以本日REVIEW后到真实记录为准，不预签日级。

- `SF-2026-ANTHROPIC-GRAM` — Daily2026-07-09补Jul08；July8官方技术博客与 [arXiv exact-v1](https://arxiv.org/html/2607.08077v1) §2–6/8–9（July9提交，仅补证不移事件归属），2+3+2=7。只多profile训练—部署组合条件差额；保p_as共享泄漏/p_cr过强、图5有限single/all非全子集、CR非绝对能力/吞吐、512条有限恢复预算、2B/5B单run与5B异常、loss非下游/production/posttraining及全费。未读代码/全附录、未复现。实际PRE/窄写/POST以后到事实为准。

- `SF-2026-ARXIV-2607-05609` — Daily2026-07-09补Jul08；2+2+2=6，exact-v1 S2–5/7/T1–2标准，仅ALE在线目标-v终局retention、stationary-vtransient差额加深；具名L11-vA7.3/L37目标口径定点恢复。保task/convergence与reset-vwarmstart、optimization-only成本、CLEAR未crosszero、oracle模拟/非LLM；不采普遍最优window/闭式部署horizon，未全proof/code/复现。PRE/root窄位/SAVE/actualPOST以后到事实为准。

- `SF-2026-ARXIV-2607-07707` — Daily2026-07-10补Jul09；原2+2+2=6，R35标准必要/actual owner及完整PRE通过；仅采用正文受限接口与直接反侧，不采通用能力/完整遗忘/生产SLO，未核实现或复现。窄位SAVE/完整受影响段自读后交root actualPOST，不预I/DAY。
- `SF-2025-ARXIV-2511-18903` — Daily2025-11-26补Nov25；消费R142 exact-v1§3–6/T1–2/A1.1–1.3/Alg1/T3–7/B1/T8–9必要、2+2+2=6，仅quality-order/LR-tail/returned-average三时钟gap深入。保DCLM/PreSelect及validation选择、1.5B/30B-vmid29+5B人口、AscendWSD/EMA/PreSelect反退、递归.2新权-v算法.2旧衰减不一及全费；不采唯一EMA/CMA recipe/普遍1/3LR或toy精确收敛率，未核全proof/像素/实现/复现。PRE/SAVE/POST依实际后到。

- `SF-2025-ARXIV-2511-20826` — Daily2025-11-28补Nov27，2+1+2=5/反证受影响深入；R34 exact-v1 loss定义/§3–4必要，仅p_y门与初始class覆盖差额。保singlechannel ResNet50/CIFAR10/20epoch/b32、PZ c.1/BL gamma.7、无多seed/init干预/LR/硬件精度未充分及全费；未核实现复现，不授全部robustloss或普遍训练因果。
- `SF-2025-ARXIV-2511-20997` — Daily2025-11-28补Nov27，2+1+2=5；R38 exact-v1方法/MMEB/噪声分布与原MathML根号必要，仅谱方向-v-energy归一gap深入。保mean(S)非sum(S²)、rank截断/局部Taylor、2B LoRAr8/2000step/MMEB20IND+16OOD与多backbone反退及SVD全费；未核代码复现，不授constantenergy/全任务鲁棒。

- `SF-2025-ARXIV-2511-21613` — Daily2025-11-28补Nov27，2+2+2=6；R46 exact-v1 §3–4/T1–2/B2必要，仅metadata位置/梯度mask-v报告mask差额深入。保prepend不训metadata/append仍预测、QS/DI教师与筛选权限、60B-v100B非同总费、细粗标签和SIQA反退/只胜者多seed及全费；未核实现复现，不采统一因果/普遍节费。

- `SF-2025-ARXIV-2511-20800` — Daily2025-11-28补Nov27，2+1+2=5；R49 exact-v1 §2–5/4.2必要，仅self-conditioned warp前后向/skip坐标gap深入。保IID/连续field假设、KKt=I/absdetJ非正交、detach损路径、ResNet56/CIFAR10/单配方/约2x训练与全费；未核实现复现，不采无条件伪逆/所有采样稳定。

- `SF-2025-ARXIV-2511-21136` — Daily2025-11-28补Nov27，2+2+2=6；R69 exact-v1 §3–4/A必要，仅fullforward-vgradmask与短期选择proxy gap深入。保CEI条件熵未识别/shared候选trace未齐、4A800/10testclips伪pose、53/72非45.1%/FVD文字反号、Tiktok去Ada更快却质量差和全费；未核实现复现，不授完整recipe/2.2x普胜。

- `SF-2025-ARXIV-2511-21466` — Daily2025-11-28补Nov27，2+1+2=5；R80/82 exact-v1 §3.3–5.2必要及具名代码有限日期核，仅M/N两个总体与consensus/OT条件gap深入。保Adam更好/初始化不匹配、100task非最坏保证、旧README非论文/新artifact及全费；未核运行，不采用风险全收敛。

- `SF-2025-ARXIV-2511-21581` — Daily2025-11-28补Nov27，2+2+2=6；R94 exact-v1 §3–4/AppA必要，仅stop与group length目标gap深入。保85/15不证明Aug无污染、fixed6小差无CI/variable51.4→48.14、KD失败不同数据和全费；未核代码/复现，不授完整continuous-density recipe。

- `SF-2025-ARXIV-2511-21115` — Daily2025-11-28补Nov27，2+1+2=5；R112 exact-v1 §1/3关键A1–A8/Thm1–3/4必要，仅hard box+l0投影-vcontinuous penalty与统计consumer gap深入。保收益G²/2|G|−1、条件median桥接、sigma零kink/stepsize印错和全费；非全统计证明认证/无实测，不授rootN recipe或全局收敛。

- `SF-2026-ARXIV-2607-05866` — Daily2026-07-09补Jul08，原2+2+2=6；exact-v1 §2–3.5/Alg1–2/Theorem3.1与§4关键比较/4.6/4.7必要，仅公开曲率-v私有clip/noise坐标及最终更新consumer差额深入。保conditional-DP刷新/额外选参访问、clipped非原NG、Eq16两个上界不足比较实际步长与动态lowerfloor子保证隔离、matched隐私不同noise/更多perstep及CIFAR总费反侧。未核Appendix全部证明/代码/复现，不授全流程DP、LLM或稳定证书；PRE/POST仅本日后到实际记录，不预I。

- `SF-2026-ARXIV-2607-08754` — 2026-07-11 omission supplement / 2607.08754v1：R69标准必要；polar正则梯度非Muon任务梯度方向，保finite PolarExpress/stopgrad、小步仅regularizer、近零/长训反侧与压缩恢复全费。

- `SF-2026-ARXIV-2607-12112` — Daily2026-07-16补Jul15；exact-v1 IV–V，2+1+2=5/root R23必要、R29具体owner/PRE通过。仅派生embedding replay的encoder坐标/生成器身份消费域深入；保Fisher分模态累加非独立因果、cosine/空选择退路、无DP及全部费/反退。未核代码/复现，actualPOST以后到本日独核为准。

- `SF-2026-ARXIV-2607-12501` — Daily2026-07-16补Jul15；exact-v1 §3–7，2+1+2=5/root R25必要、R29具体owner/PRE通过。仅local goodness的scale gauge采用域深入；保Gaussian条件、独立位置LLR-v先聚合energy、EMA/ridge非逐步严格不变、五seed probe差额未决及全费。未全proof/代码或复现，actualPOST以后到本日独核为准。

- SF-2025-ARXIV-2511-23225 — Daily2025-12-02补Dec1；3+2+2=7，§106/108及R156 exactv1必要深入；同版src注释排Appendix所致配置ND。仅allblock最终residual四阶softmoment训练目标→后续量化质量/总费gap，保非clamp/非max界/正常值梯度、BF16起点改变/PTQ反退、根因不唯一和全部费用，不采36%净吞吐/全图FP8或完整recipe；未核代码像素复现。PRE/SAVE/POST依真实本日层。

- `SF-2026-ARXIV-2607-12463` — Daily2026-07-16补Jul15；exact-v1 §2.2–2.4/3.1/3.4/4.1/6、C配置必要，2+2+2=6；只joint-mask可见支持与复杂度/可推断性FIM目标差额采用域深入。保proxy非MI、target数非token费、同family过滤、FIM-only退指令、三evaluationseed非重训及全8H100项目费；未核artifact/复现。R64标准必要及R67实际owner/逐文PRE通过，作者按授权窄位SAVE并自读，actualPOST待同root。

- `SF-2025-ARXIV-2512-04198` — Daily2025-12-06补Dec05；[exact-v1](https://arxiv.org/html/2512.04198v1) §3–5/Eq1–2/T1–3本人标准必要，消费R20补§6/B.3/C.1–2限定；2+2+2=6，具体渐进共同prefix更新gap必要深入，仅训练路径/交付结构分责。保blockwise-v-direct接口、guide/BN/全阶段费用、guide质量反退和DINO表间冲突，不采无损/any-to-any普适/净速，未核图像素/代码/复现；PRE/SAVE/fullselfread/sole实际POST按本日后到记录，不预签。

- `SF-2025-ARXIV-2512-04299` — Daily2025-12-06补Dec05；exact-v1§1.2.2/4.1/4.3–4.4必要＋R12独核，2+1+3=6，配对A/G的局部下降界诊断gap必要深入；保remainder/下界-v-真实排序、Gaussian/ReLU和SwiGLU反侧、借引消融及全费，不采全步支配/完整Muon收敛/净速。未核全证明/图像素/代码/复现；实际PRE/SAVE/selfread/POST按本日后到层。

- `SF-2026-ARXIV-2607-12831` — Daily2026-07-16补Jul15；exact-v1§2/3/T1/T7/AppendixA及Compute定点，2+2+2=6/R85标准必要，仅匿名corpus→FT/infer/restore接口-v事实外置路径差额深入。保NER漏/无coref/代词描述残留、tokenizer身份未齐、≤20B/8A100-v单A100与全费，不采知识全删/预训唯一因果或通用grounding，未核artifact复现。PRE/SAVE/selfread/POST依同root。

- `SF-2026-ARXIV-2607-12360` — Jul16补Jul15；exact-v1 §2–3成立域、§10关键数值/AdamW与digits反侧及§11限制标准必要，2+2+2=6，仅噪声消失-v-normalized更新幅度的schedule差额深入。保有限矩/scalar/对称无sign-tie与非格点、非平稳Adam边界，不外推真实LLM最优冷却或净速；未核全proof/实现/复现，PRE/SAVE/selfread/POST据本日canonical实际层。

- `SF-2025-ARXIV-2512-05620` — Daily2025-12-09补Dec08；2+2+2=6，消费soleR75 exact-v1 §3–5及D/F/H/I必要标准/具名scaling纠错域；仅preconditioner层型/谱尺度转移差额深入。保渐近条件/finitewidth、hybrid与FLOPs排optimizer/基线外推及全费，不授净墙钟或任意scale；未全代码/wandb复现，PRE/SAVE/POST依实际。

- 2026-11-14：2607.10959v1原6，§1.2/2的假设-定理陈述/3与C.1–3标准必要充分；仅base horizon-free-v终态cooldown及pre-decay续训分责差额，未核全AppendixA证明或Adam/Muon informal类比。保power略强、shift退步、213/124M局部结果/三seed与全费。Owner TRAIN-PRETRAINING，原10959两完整段/marker与19095完整semantic块保护。

- `SF-2025-ARXIV-2512-07676` — Daily2025-12-10补Dec09，2+1+3=6，sole R317 exact-v1§2.1–2.4/T1/§3.1–3.5/假设1–2/Lemma1–2/Thm1/式1–12/§4.1–4.3及A1–3必要设置充分复用，仅sample-resampling解变异-vgradientcov/显式近似正则consumer差额深入。保N/K渐近/PSD/Hessian与训练时长、replacement因子、CNN Reg2删均值非全式12、高λ/lr反退与2.5→5.5h全费；未核B全proof/像素/代码复现，不授LLM/Adam普遍界或净速，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-06969` — Daily2025-12-10补Dec09，2+1+3=6，sole R98 exact-v1 II-A/B核心/II-C–E/III-B/C/IV–VII/Alg1/Fig1–3文字与原引[2]/[3]身份标准层复用，仅fullmultivariate/symmetrized param-gradient回归-v曲率消费者gap深入。保2019早1D机制、cov逆/eigen全费、200starts/2000steps/float64/β.2试选/clip非等搜索、2D十重启best/线搜反退与50backtrack非每步Armijo；未核全proof/代码复现或实际NN，不授近一阶净费/普遍BFGS支配与NN加速，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-07142` — Daily2025-12-10补Dec09，2+2+2=6，soleR114 exact-v1IV/式2–12/Alg1–3/V–VI/TII/Fig2–8文字标准充分复用，仅globalConcrete/GRADBALANCE→topk硬化续训gap深入。保κeff1.1κ/仅超密调罚、warmstart后非纯init、CIFAR160epoch/ImageNet90epoch/三run/Ada6000-L40S-A30、R20在98.2%质量反退与R50高稀疏换top3/top5不可拼、真实search+train时但无稀疏kernel/all费；未核全部附件/源码或复现，不授离散无偏/零超参/推理速率，ND止；PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-14527` — Daily2025-12-18补Dec17；2+1+2=5，same sole R43 exact-v1标准必要，writer另读§3/A.4受影响counter与反馈时钟，只loss双向倍率/恢复身份gap深入。保受限SGD非AdamW定理、132小/8大口径/1000步单seed与模拟noise非实故障、搜索/完整训练全费；未核代码/实训，不采普遍最佳或净加速。PRE/SAVE/fullselfread/actualPOST以后到本日事实。

- `SF-2025-ARXIV-2512-07783` — Daily2025-12-10补Dec09，2+2+2=6，soleR355 exact-v1必要机制/评价及A10预算标准充分复用，仅100MDAG数据/10Bpretrain op2–10/edge11–14/hard15–20的trace中间阶段与RL预算 consumer gap深入。保pass128≠零support、A10约2.097Btoken-equivalent与100RLsteps不等预算、Eq9重复长度单位、A10 20%ID/80%edge-vmainpureedge/更大8.4BfullRL可最优/all费；未核全A1/A5–9proof/源码复现，不授mid始终必要或内部trace真因果，ND止；PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-14645` — Daily2025-12-18补Dec17；2+1+2=5，same sole R45标准充分，writer另读§3.1–3.2，仅QQ/KK/VV relation-v-hidden matching消费者gap深入。明确复用MiniLMv2非新算法，保选层/tokenizer/绝对相对位置与200k/BS256/bf16/A100-H100-H200、七主语言/16总语言反退和GPU窗口非全生命周期/全费；未核实现/复现，不授无损任意迁移或净减碳。完整PRE/SAVE/selfread/actualPOST依本日事实。

- `SF-2025-ARXIV-2512-14549` — Daily2025-12-18补Dec17；2+2+2=6，same sole R44标准/R59/61固定SHA当前CE/label消费必要；writer另读§3，只MNTP位置/两mask/GPU-wise目标与预算gap。保原裸E[1/t]=2错误/当前离散不回签、470M32B/256devices/24layer2048/8192step、PLL非exact和搜索/全部训练费；不采严格理论平衡/大LLM通用最优，未复现。完整PRE/SAVE/selfread/actualPOST依本日事实。

- `SF-2025-ARXIV-2512-13034` — Daily2025-12-17补Dec16，2+1+2=5；§43/R63/R299标准与§187 exact-v1 III/E5–8/Prop1/IV-A–D/E9–12必要实际层复用，仅交替rank1二阶因子×M²估计与AD grad槽一阶历史生命周期gap深入。保M²非Adam二阶/局部误差非训练单调、完整M/临时峰未消、zero-grad/AMP/累积/collective恢复集成未验、beta/eta印式/理论epsilon条件、质量反退/省显存但步时慢及全费；不补精确recipe/收敛/分布式即用或净速，未核全证明/全部图/实现运行，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-16598` — Daily2025-12-20补Dec19；2+1+3=6，§26/R51 exact-v1§3/5/7及仅A4.1 Thm2必要证明复用，仅MVR1-vMVR2消费次序/逐block耦合资格gap深入。保同ξ两点求值、Ass5/8非一般耦合网络、不同q/schedule、FineWeb10B/nanoGPT124M/单A100/5000steps/b128或512/单rungrid与3.829≈3.832反侧；全费/precision和总wallND，不采大NN率/净速，未复现，PRE/SAVE/selfread/solePOST按实际。

- `SF-2025-ARXIV-2508-00806` — Daily2025-08-05，Adacc exact-v1 §3.2–3.4/4/T3–4；6分标准必要，仅lossy activation编码-v保存-v重算联合计划gap深入。保outlier/索引、profile近似/OOM回退、.51pp反侧及不同batch口径/全费，不采数值无损或全局净速；未核实现复现。实际PRE/SAVE/POST见本日REVIEW。

- `SF-2025-ARXIV-2508-00212` — Daily2025-08-05，exact-v1 §3–6/Alg1与必要实验；5分标准必要，仅低utility weight重置-v-unit/保留能力差额深入。保normalization/范围混杂、rehearsal/选点与ViT残余损失、全费，不采唯一Bernoulli recipe/无遗忘；未核实现复现。实际PRE/SAVE/POST见本日REVIEW。

- SF-2025-ARXIV-2508-01764 — Maxwell，Daily2025-08-06补Aug05；exact-v1 §3–4/B1/B2与Alg1，2+1+3=6，仅online gradient predictor-v固定统计consumer gap深入。保强凸/投影/decay条件、A平方状态与结构变体、五seed/mintrainloss非holdout/非wall、Wald显著性误读与搜索/反退/全费；未核全proof/代码复现，不授非凸LLM保证。PRE/SAVE/POST以后到实际层。

- SF-2025-ARXIV-2508-01908 — Maxwell，Daily2025-08-06补Aug05；exact-v1 §3–6/A1，2+2+2=6，仅固定新token-v回放FLOPs/scale/插值consumer gap深入。保Spectra99M/560M/1.1B/5.7B、每语100B/固定顺序、k500/epsilon.1、forgetting符号未齐/任务反退、snapshot/disk/回放全费；不采普遍最优alpha/无忘/实时吞吐，未核代码复现。PRE/SAVE/POST依实际。

- SF-2025-ARXIV-2508-02220 — Maxwell，Daily2025-08-06补Aug05；exact-v1§3.2–4.5/T1–4，2+1+2=5，仅增长标签词表/taskmask-vexpert与textconditioned有限replay消费者gap深入。保两方向七任务/三split、UNI/PubMedBERT/d512/2+2层/A6000/buffer26、classIL80.950→75.825→69.230→81.090反侧、router印式/全部费；no full历史不等no旧样本，未核代码复现，不授无忘，PRE/SAVE/POST依实际。

- SF-2025-ARXIV-2508-02189 — Maxwell，Daily2025-08-06补Aug05；exact-v1§3–5/A–D必要，2+1+2=5，仅NTP-vSMLMT support/headinner/queryepisode消费者gap深入。保11/65/181/570M、32way4shot/headinner-v下游full、4A100/Dolma30%/6000outer/singleseed、65M/PPL及NER反退、rank关联非phase、chance1/32非10%与default200k不冒actual；全部episode/内外更新/回归fee，未核代码复现，PRE/SAVE/POST依实际。

- `SF-2026-ARXIV-2611-17876` — Daily2026-11-17窗Nov16，exactv1§3–8/A/H/K必要，2+2+2=6；仅临时衰减撤除后norm/relative-step残留与评价horizon差额深入。保replay改optimizer/averagedfamily、normswap非唯一机制、late反退/AdamW405反侧、单seed多数/无1.4B对应α日志及下游边界/全费；未核源码/训练复现，不授通用recipe。PRE/SAVE/fullselfread/same soleactualPOST以后到实际层。

- `SF-2026-ARXIV-2611-18124` — Daily2026-11-17；exact-v1§2–5/C/D3及B完整失败证明，2+1+3=6。仅finite-sum次序/跨epoch动量与固定β构造边界差额深入，正面定理只假设/statement不冒全A证明；保∀β∃问题、epoch内恒步长/降步类、rescalegap1/N²、NS/BF16另域与N/batch预算混因，不授真实LLM通用调参/收敛或净速。未核代码/复现；PRE/SAVE/selfread/同soleactualPOST仅后到真实层，不预I。

- `SF-2026-ARXIV-2607-27731` — Daily 2026-08-01 补 07-31 北京时间；[v1](https://arxiv.org/html/2607.27731v1) §2–4、Theorem 3、附录 C.3/C.5。2+2+2=6。采用匹配 η/B 的受控反例与给定学习率形状的连续预算分配；不外推为普遍缩放律。作者拟合的算量收益非实际加速，全 BF16 与部分任务有反侧；未核实现、训练日志或复现。
- SF-2025-ARXIV-2512-13227（Experimental）：[exact-v1](https://arxiv.org/html/2512.13227v1) §4–7，R437必要。仅同样本路径HVP/末点近似、任意范数LMO消费，保理论固定horizon与实验衰减之差、V2额外条件、小MLP/LSTM与完整HVP/图驻留成本。非最后点、二阶驻点、真实墙钟或普适LLM；未核代码或复现。
- `SF-2025-ARXIV-2512-16406` — Daily2025-12-20补Dec19；2+1+3=6，R101 exact-v1 §3–6，仅双读口固定图与随机基的学得扰动尺度。保 CartPole 10种子、Lunar仅3种子且更大群体、Ant未达目标、缺同算量只关尺度分支及全费，不采自主架构/目标或净速。
- SF-2025-ARXIV-2512-12296（Experimental）：[exact-v1](https://arxiv.org/html/2512.12296v1) §312、§3/E1–6、§4/T1–4及§5。只小网独占→嵌套扩大及补其余权重，保T2/T4反退/口径、500与额外阶段、不同训练GPU、同探索/训练费和实际延迟未验证。
- SF-2025-ARXIV-2512-12543（Experimental）：[exact-v1](https://arxiv.org/html/2512.12543v1)，§3.1–3.4、§4 T1–4、§5；2+1+2=5，R456。有限OxfordFlower102与TF Flowers，保阈值升不增边、断连谱反例、两次验证非独立多seed及全费。
- `SF-2025-ARXIV-2512-16581` — Daily2025-12-20补Dec19；2+1+2=5，R128 v1 §3.2–3/4.1–4 T1–3，计数为比例；保三种子、GRU/NEP反侧、hybrid各组不同和全部训练预算，不采隐私或广告结论。
