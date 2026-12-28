# 从一个训练目标到一次可交付的生成：Ch01–22

审阅基于当前工作树。逐章看主论证、算例、章节交接和相关 Review notes，再用整章同义检索排查“已有但不在主路”的内容；不逐行重审扩展分支。L 指本次定位行，后续以小节名为准。判定只指该章最值得做的一件事；“保留”和“跨章串读”均不要求扩写正文。[ROADMAP](../../../ROADMAP.md) 中的章节归属不变。

22 章里建议补 8 章（推导 2、演进 4、出处 2），串读 5 章，原样保留 9 章。下面 16 篇是定向导读。“已引”指该章已有原作入口，“新增”指建议补给本章的入口，不代表全书首引。注明节号或公式的只核相应正文，其余核原作者或出版方论文页、摘要；年份按所列会议、期刊或首版预印本，非首创权考证。算例和换条件题是阅读练习，非论文实测。

## 第一遍怎样读

1. 用 Ch01–03 定义交付对象。带着 Ch08 的正负评论和甲乙标签，先到 Ch04–05 问“学到了什么”，再去 Ch07 问“预算买到什么”。验收：写出一个训练目标已达到、但换域后任务失败的构造。回 Ch09–10 决定要监控、回滚哪些对象。
2. 顺读 Ch06、Ch11–18，只跟踪同一条输入 `[2,0,2]`。在 Ch12 算查表，在 Ch13–15 追末位能读什么，在 Ch16–17 检查它如何写回。到 Ch18 选一个监督位置，再反读 [Ch28 的 Next-token objective](../../../books/part-04-training-system/28-pretraining.md) 和 Ch12 L256。验收：画出同一张共享词表的两条梯度路径，并指出哪些位置有输入却无直接监督。
3. 用 Ch18–19 的 `blue` 例转到 Ch20 的在线生成。先判断哪些位置已写 KV，再改成两条候选，最后按 Ch21 或 Ch22 分别改变专家负载与历史长度。验收：分列逻辑字节、实际分配、算术量和质量风险；解释其中哪几项**不能**从架构式子得到。

## Part I：先分清训练成功、知识迁移和可交付性

### Ch01 [为什么学习 AI System](../../../books/part-01-worldview/01-why-learn-ai-system.md)

**保留**。L44「可运行端点与可交付能力之间的缺口」已把权重、模板、推理配置与评价证据拆开；L128 的多目标表达明确是启发式。用这里的清单验收后文，不再添技术史。若权重没变，只把停止词改了，哪项会改输出？若只改评分标尺，又是哪项结论须重验？

### Ch02 [AI 的发展历史](../../../books/part-01-worldview/02-ai-history.md)

**补出处**。L89「从特征工程到表示学习」已讲清数据、算力、优化三项成本，但 L424 起的入口从宏观综述很快转向 Transformer。紧接 L109 补一个早期 GPU 训练案例，回答“为什么只说网络更深不够”，卷积归纳偏置留在 Ch05。若样本少且已有稳定的手工特征，怎样用相同切分比较浅层方法与学表示的净收益？

新增：[ImageNet Classification with Deep Convolutional Neural Networks](https://papers.nips.cc/paper_files/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html)（2012）。摘要把图像数据、深卷积、GPU 实现与正则放在同一实验里；不能用整体结果给其中一项单独归因，更不能外推语言模型收益。

### Ch03 [AI System 全局知识树](../../../books/part-01-worldview/03-global-knowledge-tree.md)

**保留**。L177「第二个坐标轴」用同一 KV block 区分字节放在哪里与状态是否仍有效，L215 已分清依赖、替代和原理复用。沿 Ch19 → Ch45 → Ch47 走一次即可。把同一块内容搬到另一张卡与把 adapter 换掉，哪种变化只要求重新定位，哪种需要重新判断能否复用？假设搬移无损且其余身份一致。

### Ch04 [模型为什么能够学习](../../../books/part-01-worldview/04-why-models-learn.md)

**补推导**。L61「Loss 把任务目标变成局部信号」有经验风险，L123 已用链式法则算反传，L482 还有 `1-p_y` 只鼓励众数的反例。在 L91 后补上为什么负对数似然能约束整个分布：固定上下文，真实分布 `q`，模型分布 `p`，在 `q>0` 处要求 `p>0`。在 `−Σ q log p` 中加减 `Σ q log q` 得 `H(q)+KL(q‖p)`。在 `q>0` 的各项取 `u=p/q`，用 `−log u ≥ 1−u` 求和得 KL 非负；在全概率单纯形上取等要求 `p=q`。有限样本和受限模型不自动达到这个最优点。梯度留在 Ch28 L69。

新增：[Strictly Proper Scoring Rules, Prediction, and Estimation](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf)（2007，Example 3）。原文按得分最大化，这里取负号作损失。令 `q=(0.8,0.2)`，报 `(0.99,0.01)` 与如实报告的 Top-1 相同；哪一个期望损失更小？把损失换成 L482 的规则，结论为何反转？

### Ch05 [神经网络到底学到了什么](../../../books/part-01-worldview/05-what-neural-networks-learn.md)

**补推导**。L318「Inductive bias」的形状/背景共变反例、L515 的选表示风险、L1315 的配对干预已经够用。L322 后插入一条能手算的有限样本界：预先固定 `M` 条分类规则，从同一分布独立抽 `n` 例。任一真实错误率至少 `ε` 的规则碰巧零错概率至多 `(1−ε)^n`；对所有规则取并集，至多 `min(1,M(1−ε)^n)`。这是零训练错的坏规则存在概率上界，不是神经网络部署错误率。

已引：[Understanding deep learning requires rethinking generalization](https://arxiv.org/abs/1611.03530)（2016 预印本，L1714）。随机标签可被拟合是经验反例，上面的界是独立练习。若训练中背景永远等于形状，读背景在训练分布上的真实错误率也是零；为何即使 `n` 极大，该界也无法排除部署换背景时出错？

### Ch06 [Transformer 为什么改变世界](../../../books/part-01-worldview/06-why-transformer-changed-the-world.md)

**补演进**。Ch02 L133 已点出固定向量瓶颈，本章 L20「序列为什么比固定特征困难」与 L93「与 GPU 的协同」已经区分递归依赖、短路径和训练并行。缺的是 L36 到 L40 之间的中间形态：对同一翻译任务，分别画“源端只交付一个摘要 `c`”“每步用旧解码状态查询源端，得到 `c_i=Σ_j α_ij h_j`”“已知目标前缀下可并行做掩码自注意力”。第二种保留源端各位置，解除单摘要限制，但 `s_i=f(s_{i−1},y_{i−1},c_i)` 仍要等旧状态；第三种在生成时仍须等前一步输出。若训练时已给定全部目标词，哪一条依赖消失，哪一条没有？

依次对照：

- 已引：[Sequence to Sequence Learning with Neural Networks](https://arxiv.org/abs/1409.3215)（2014，L213）。把整句映为固定维向量再解码，论文摘要还报告了其长句表现，不能写成“长句必败”。
- 新增：[Neural Machine Translation by Jointly Learning to Align and Translate](https://arxiv.org/pdf/1409.0473#page=3)（2014 预印本，式 4–6）。目标步有自己的对齐权重和上下文，但解码器仍递归。两篇同年工作用于比较机制，不声称后者沿用前者的实现。
- 已引：[Attention Is All You Need](https://arxiv.org/pdf/1706.03762#page=5)（2017，L212，§3.2.3）。区分源端自注意力、目标端掩码自注意力与跨源目标的读取。这里是 encoder-decoder，不能直接当成 Ch18 的 decoder-only。

### Ch07 [Scaling Law 为什么成立](../../../books/part-01-worldview/07-scaling-law.md)

**保留**。L66「参数、数据和 Compute」已经从 `C≈kND` 消元求最优分配，L106 讨论估计方法，L355 区分训练预算与全生命周期目标。先盖住 L97–104 自推：若 `α=2β>0`，内点解下算力变为原来的 8 倍，参数变为 2 倍、数据变为 4 倍。若可用数据只够翻倍，哪个假设失效，如何在边界上重选？

已引：[Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361)（2020，L456）给定实验下的损失与预算分配；[Training Compute-Optimal Large Language Models](https://arxiv.org/pdf/2203.15556#page=3)（2022，L457，PDF 第 3 页）重估分配，特别对照学习率周期与实际训练长度是否匹配。不要把前者视为无用，也不要把后者写成部署最优的固定比例。

### Ch08 [大模型为什么会产生智能](../../../books/part-01-worldview/08-why-llms-show-intelligence.md)

**跨章串读**。L139「In-context learning」以甲乙标签互换区分当前映射和参数知识，L290 已检验度量变化。将 L16 的条件概率接回 Ch04，再把 L155 的映射交换接到 Ch20，无需另写能力起源史。若正确标签概率从 `0.49` 升至 `0.51`，固定二选一、比较两个端点，贪心命中、负对数似然和原分布采样命中率各怎样变？这三项能否证明学到新算法？

### Ch09 [AI System 的演化路线](../../../books/part-01-worldview/09-ai-system-evolution.md)

**保留**。L20「系统考古」已拆出通信对象和参与者，L84–137 说明集群训练、在线交付与 token 状态各自增加的代价。继续让本章回答“为何引入该层”，把一次实际聚合交给 Ch36，把迭代调度交给 Ch46。若从实时对话改为次日交付的离线作业，哪些排队约束会放宽，哪些请求状态的正确性条件仍在？

### Ch10 [AI 的未来](../../../books/part-01-worldview/10-future-of-ai.md)

**跨章串读**。L140「端侧智能」已用输入输出共享举例，L214 把弱网、权限和未完成率变成试验条件。只接 Ch11–12 算一笔账：同宽度 `d`、词表 `V`、每参数 `b` 字节，原来两表独立，现在共用，理想权重少 `Vdb` 字节。若节省的容量全部改投更多层，为什么每步延迟和能耗仍可能上升？实测应固定任务、芯片、运行时与温度条件。

## Part II：从 token 身份追到状态、计算和选择

### Ch11 [Tokenizer](../../../books/part-02-model/11-tokenizer.md)

**保留**。L58 与 L101 已对照 BPE 合并和 Unigram 路径，区分 SentencePiece 的工具角色；L208「Vocabulary 与序列长度」及 L283 再区分模型成本和字符串概率。若同一语料切分后 `V` 翻倍、`T` 减半，在批量、层宽、头数固定且全部位置读出时，词表参数、`BTV`、稠密注意力矩阵和逻辑 KV 各变成几倍？只投影最后一个位置时哪项要改口径？跨词表不要直接比较 token PPL，回 Ch28 L109。

### Ch12 [Embedding](../../../books/part-02-model/12-embedding.md)

**补演进**。L91「向量关系从训练目标中形成」已有重复行梯度，L162 有共享选择，L256–271 已写出输出头梯度。只在 L91 前补“为什么不只统计 n-gram”：稀疏上下文的频数难迁移，共享词向量与概率预测器联合学习，使相近输入可能共享统计强度；代价是参数化和训练计算。此问题与是否将输出矩阵绑定为 `Eᵀ` 可独立选择。

新增：[A Neural Probabilistic Language Model](https://www.jmlr.org/papers/v3/bengio03a.html)（2003），看联合学习分布式表示与语言模型的动机。已引：[Using the Output Embedding to Improve Language Models](https://aclanthology.org/E17-2025/)（EACL 2017，L676），看绑定如何改变更新。若某行既未输入，也不是任何标签，在完整 softmax、非零隐状态下，单位置输出梯度怎样回到它？解绑后哪个参数仍会收到这份梯度？

### Ch13 [Position Encoding](../../../books/part-02-model/13-position-encoding.md)

**保留**。L20「纯 Self Attention」限定无 mask、无位置时的排列等变；L139「RoPE」推到 `R_mᵀR_n=R_{n−m}`，且限定旋转前向量固定。把 L169 的二维例接 Ch19 L149：同移 Q/K 的坐标和仅把新 Q 的坐标平移，哪一种保持点积？若历史 K 已旋转，为什么不应据此断言缓存可以任意搬到另一逻辑偏移？

### Ch14 [Self Attention](../../../books/part-02-model/14-self-attention.md)

**保留**。L66「从匹配分数到缩放」已列独立性和方差条件，L127 有三 token 手算，L808 已给出在线归一化的最大值、分母、加权分子。让第一块只有 `(分数,值)=(0,1)`，第二块只有 `(ln 3,5)`，验证重标后得 4，块均值再平均却得 3。若先删除第一条边，哪项语义已改变？实现路线接 Ch43，不另开 FlashAttention 史。

### Ch15 [Multi-Head Attention](../../../books/part-02-model/15-multi-head-attention.md)

**跨章串读**。L179「一个 GQA 分组例子」和 L213 已算出 `H=8,H_kv=2` 时的两笔账：逻辑 KV 是 MHA 的 1/4，四投影参数是 5/8；各 Query 的打分仍在。L346 再交给 [Ch37](../../../books/part-04-training-system/37-tensor-parallel.md)。若 TP=4、各卡持两条 Q 头且只读本地完整 KV 头，每个 KV 头至少要放几张卡？按连续分组排布，共四份 KV 头实例，不能把全逻辑量直接除以四得到每卡量。

已引：[Fast Transformer Decoding: One Write-Head is All You Need](https://arxiv.org/pdf/1911.02150#page=5)（2019，L565，§3）。原作支持共享单组 K/V 的 MQA 及其增量读取动机；上面的 GQA 与 TP 练习不是该文的实测。

### Ch16 [Feed Forward / MLP](../../../books/part-02-model/16-feed-forward-mlp.md)

**保留**。L150「GLU 与 SwiGLU」说明 gate 不必是概率，L178 已算等参数预算下门控宽度约为普通 FFN 的 2/3，L202 把矩阵行数还原为 `B×T`。匹配参数后，从整段训练的前向换到单请求单步 Decode，每 token 的主乘加数关系怎样变化、哪个 GEMM 维度骤降？若再拆成专家，转 Ch21 检查每个专家实际接到多少行。

### Ch17 [Transformer Layer](../../../books/part-02-model/17-transformer-layer.md)

**跨章串读**。L98–122 的 Post/Pre-Norm 和 L215「梯度为什么会随深度消失或爆炸」已接上 Ch04 的 Jacobian，L286 还限定了初始化与 warmup 的解释范围。第二次读直接转 L1127「Causal 不是 Mask 属性」：固定前缀 2，后缀由 4 改 8，错误的跨位置去均值让前缀从 −1 变 −3。若搬到 Ch19 复用旧 KV，为什么即使三角 mask 全对也可能与重算不一致？应在哪层开始做前缀对照？

### Ch18 [Decoder Only 架构](../../../books/part-02-model/18-decoder-only.md)

**跨章串读**。L29「三种主要组织方式」已给 encoder、encoder-decoder、decoder-only 的分工，L106–146 分开 label 错位、loss mask 和可见性，L233 提醒有效监督量。接 Ch28 L63–79 算一次：若 prompt 的损失全屏蔽，回答 token 仍能看见 prompt，能否推出 prompt 的输入向量梯度为零？画出从回答损失经上下文回去的路径，并指出把输入双向化后应重新验证哪些位置可以缓存。

### Ch19 [KV Cache](../../../books/part-02-model/19-kv-cache.md)

**保留**。L35「为什么缓存 Key 和 Value」解释旧 Q 的角色，L127 的 192 字节逻辑载荷与 768 字节预留、L155 的采样和落 KV 时差、L185 的累计读取已连在一起。若四个 prompt 位置之后生成两个 token，第二个为 EOS 且立即停，普通单步生成共多写几份 KV？只回灌第一个，逻辑量为 240 字节；请求终止后的回收另归 [Ch47](../../../books/part-05-inference-system/47-pagedattention.md)。

### Ch20 [Sampling](../../../books/part-02-model/20-sampling.md)

**补演进**。L68「Greedy decoding」已有 `0.3` 对 `0.396` 的反例，L497 分开覆盖和筛选，L527 已谈动态 beam。建议在 L78 后把固定宽度 beam 先手算一轮：同样固定两步，按累计对数概率跨所有在途前缀排序，宽度 1 先丢 `b`，宽度 2 能留下它并选出 `0.4×0.99` 的路径。宽度有限仍会剪错，且要保存分叉后的独立状态。它与单前缀 Top-k 抽样解决的问题不同，不是前后替代。

新增：[Google’s Neural Machine Translation System: Bridging the Gap between Human and Machine Translation](https://arxiv.org/pdf/1609.08144#page=12)（2016，§7）。用其长度归一与覆盖惩罚说明“换目标”不同于“搜得更宽”，不声称它首创 beam。若允许提前 EOS，再加长度惩罚，序列排序和早停条件能否沿用？分叉带来的真实工作量转 Ch46–47。

### Ch21 [MoE](../../../books/part-02-model/21-moe.md)

**补演进**。L69「一个 top-2 小例子」、L117 的负载代理、L151 的溢出和 L598 的 Top-1 梯度特例都已具备。在 L20 的 dense 基线后加一个问题：专家已能分工，为何还要在算专家之前选路径？让同一组专家各自产生输出再混合，和只运行选中的子集，所需前向与通信不同。若把 Top-2 改成 Top-1 后只在选集内归一，固定选中区域内组合权重恒为 1，任务损失还能经这条权重路径训练 router 吗？若保留全集 softmax 的选中概率又怎样？

新增：[Adaptive Mixtures of Local Experts](https://www.cs.toronto.edu/~hinton/absps/jjnh91.pdf#page=1)（1991，§1），问题是分工与任务干扰，不把现代 GPU 派发写进早期设计。已引：[Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer](https://arxiv.org/pdf/1701.06538#page=3)（2017，L1599，§1.3、§2.1），原文追溯早期混合专家，并将稠密 softmax 与带噪 Top-k 对照。不能倒推任一实现都用同一归一或溢出策略。

### Ch22 [Long Context](../../../books/part-02-model/22-long-context.md)

**补出处**。L85 已区分长度翻倍后的成对计算和 KV；L709「线性 Attention」用状态合并解释同址冲突，L726「SSM」已有递推、卷积和有序 scan，L1345 保留 hybrid。L2061 已引线性核原作，SSM 桥接主要借后来的选择性模型回看。只给固定系数的推导补早期出处，明确这是两条并列的受限状态路线。若 `A_t` 依赖当前输入，为什么通常不能预制只依赖距离的卷积核？若每步仿射项都能预先求出，为什么有序 scan 仍可能成立？

已引：[Transformers are RNNs: Fast Autoregressive Transformers with Linear Attention](https://proceedings.mlr.press/v119/katharopoulos20a.html)（ICML 2020，L2061），看核特征与结合律，不等于无损重排任意 softmax。新增：[Efficiently Modeling Long Sequences with Structured State Spaces](https://arxiv.org/pdf/2111.00396#page=4)（2021 预印本，§2.3–2.4，式 3–5），看零初态线性时不变系统的递推与卷积等价，不据此承诺精确召回。再到 Ch23 问：若信息在编码时已丢失，留更多历史还能恢复吗？

## 补全顺序与停点

1. 先改 Ch04、Ch05 的两个短推导。闭卷写出期望风险为何偏好正确分布，再构造零训练错但不能迁移的规则。能说明“优化目标合理”与“学得可迁移”之间仍缺什么，才进入下一组。
2. Ch02 加案例，Ch06、Ch12 各补一段旧方案到新约束的过渡。只要能画出条件信息怎样进入预测、训练依赖如何变化、梯度如何回到词表，就不扩写架构史。
3. 用 Ch20、Ch21、Ch22 收尾。分别只改一个变量：搜索宽度、每 token 激活的专家数、可保留的历史。每项同时交付一份两步手算或依赖图、一条条件反例、一项需要实测的成本。复读相邻段和章末来源，避免把推导结果登记为实测。

这些是将来改书时的验收条件。其余章节先按串读路线复验，只有题目无法靠现有论证解答时才重开，不据此增加并行主线或改变学习进度。
