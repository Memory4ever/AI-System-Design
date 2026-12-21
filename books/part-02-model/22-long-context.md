# 第22章 Long Context

**Knowledge Tree:** Part II 模型：一个 Token 如何变成答案
**Stable Knowledge Node ID:** `MODEL-LONG-CONTEXT`
**Legacy Chapter:** Ch22
**Status:** 本版定稿

**Roadmap Intent:** 长上下文为什么困难，位置编码、显存、注意力复杂度和检索增强如何互相影响。

## 本章要回答的问题

为什么把 context window 从 8K 扩到 128K 或更长，不只是修改一个长度参数？模型能够接收长输入、能够在远处保持位置关系、能够找到相关信息，以及系统能够承载它们，为什么是四个不同问题？

本章的核心判断是：**Long Context 是位置有效性、Attention 计算、KV Cache 容量、信息利用与系统 SLO 的联合能力。**任何只移动一个瓶颈的方案，都不能自动得到可用的长上下文系统。

第 21 章通过条件计算扩展参数容量，本章处理另一条正交轴：同一个模型怎样承载更长的输入与状态。它不是 MoE 的下一层，而是回到第 13、14、15、19 章，把此前分散出现的 `T` 重新放进一个联合约束模型。

第19章已经定义 KV 的逻辑对象与复用条件；本章进一步决定哪些历史必须继续可寻址、哪些可以压入状态。物理驻留、分页和失败恢复仍交给 Part V，不把状态表示变化误写成 runtime 的免费优化。

本章使用 `B` 表示 batch size，`T` 表示 sequence length，`H` 表示 Query head 数，`H_kv` 表示 Key/Value head 数，`d_h` 表示单个 head dimension，`L` 表示 layer 数，`b` 表示每个 cache 元素的 bytes。

## 先拆开四种能力

讨论“支持长上下文”时，至少要区分：

1. **Accepted length**：接口、模型配置和 kernel 能否接收 `T` 个 token。
2. **Positional generalization**：位置机制是否在更远位置保持稳定关系。
3. **Effective utilization**：相关信息进入窗口后，模型能否检索、组合并抵抗干扰。
4. **System capacity**：能否在可接受 TTFT、TPOT、吞吐、显存与成本下承载。

一个系统可以接受 128K tokens，却在远距离依赖上明显退化；也可以离线答对长文档，却因单请求 cache 太大而无法在线并发。最大长度只是上限声明，不是质量或容量证明。

## Position Encoding 的外推边界

第13章说明位置机制如何让 Attention 看到顺序。将 `T` 扩大时，第一个问题是新 positions 是否位于训练分布内。

Learned absolute table 可能根本没有对应 rows；sinusoidal 与 RoPE 可以计算更远位置，却不保证模型在训练中学会使用这些频率区间。RoPE scaling、插值或长序列继续训练，会改变位置分布与频率映射。

因此：

```text
position function is defined at T
!= model behavior is reliable at T
```

长度扩展必须通过 distance slices、不同位置放置和组合任务评估，而不只验证 forward 不报错。

## Prefill 的 Attention 成对成本

长度为 `T` 的 dense Self Attention，每个 Query 与 `T` 个 Keys 建立关系。每层 score/aggregation 核心计算近似为：

```text
O(B * H * T^2 * d_h)
```

逻辑 score shape：

```text
[B,H,T,T]
```

FlashAttention 通过 IO-aware tiling 避免在 HBM 中完整物化全部中间 scores，并降低 memory traffic；它仍计算 exact dense pair interactions，不能消除 `T^2` FLOPs。

长 prompt 因而放大 Prefill compute、workspace、排队和 TTFT，并可能干扰同 GPU 上正在 Decode 的短请求。

## Decode 的 KV Cache 线性增长

第19章得到：

```text
KV bytes = 2 * L * B * T * H_kv * d_h * b
```

它对 `T` 线性增长，却乘上 layers、KV heads、head dimension、dtype 和并发。这里沿用等长 batch 抽象；变长请求应使用第 19 章的 `sum T_r`。单请求长上下文会占据更多 cache，直接降低可同时服务的请求数。

Decode 每步还要读取更长历史 K/V。即使容量足够，memory bandwidth 与 TPOT 也可能随上下文增长而恶化。

所以 Long Context 同时影响：

```text
Prefill: pairwise compute and TTFT
Decode : KV capacity, bandwidth and concurrency
```

## 一个长度翻倍小例子

忽略其他维度，将 `T` 从 8K 翻倍到 16K：

```text
Dense Attention pairs:
(16K)^2 / (8K)^2 = 4x

KV Cache elements:
16K / 8K = 2x
```

位置外推质量则没有固定倍数，必须实测。这个例子说明，同一次长度翻倍会对不同层产生不同增长规律。

## Effective utilization 为什么不能由长度推出

模型可能在短距离 retrieval 上表现良好，却忽略窗口中部、被无关上下文干扰，或无法组合分散证据。原因可能来自训练长度分布、Attention pattern、position mechanism、任务难度和 evaluation prompt。

“Needle in a haystack”可以测试精确检索，却不能完整代表跨段推理、代码依赖、时间顺序或多文档冲突。反过来，平均 QA 分数也可能掩盖特定位置退化。

先把「同一段历史里能查对一次」与「能连续查对多个不同键」分开测。固定序列长度后，把多组键值和查询交错放在不同位置，同一模型也可能只在末端单查询上通过。[Zoology 的有限对照](https://arxiv.org/html/2312.04927v1#S3)再把自然文本中由重复关联规则标出的 token 与其余 token 分开观察：整体困惑度接近时，相关子集仍可能明显更难。合成查询验证的是可控回读；自然子集是标注规则产生的代理，不是内部状态或跨段推理的真值。比较混合结构时，应分别验多查询、真实任务和有效费用，不把近似相同 FLOPs 写成等参数或等时延。<!-- source-family:SF-2023-ARXIV-2312-04927 -->

增加长训练样本也不必改变语料的主题权重：如果直接从全池多抽长文，长文较多的来源也会被放大；可以改为先固定各来源的配比，再在来源内上采样长样本。[128K 继续训练首版表 4/5、图 3/4](https://arxiv.org/html/2402.10171v1)在 7B 的 80K 训练设置下发现，近似的验证 loss 可以对应明显不同的远位检索结果；该训练轨迹的单针检索在约 500M–1B token 时已在 80K 有效，继续训练达约 5B token 的配置才展示该协议下 128K 外推；10B 配置的外推还有局部退步。这不意味着其他配置只有到 5B 才可能外推，也不证明 4K 基座已学成任意长程能力，不能将单点检索认证成多证据推理。应绑定域份额、域内长度、位置配置与训练预算，独立验各距离和任务；长程收益不足或短窗能力回退时，保留原模型、保守长度或分段检索，不用标称窗口覆盖实际反退。
<!-- source-family:SF-2024-ARXIV-2402-10171 -->

评估至少应切分：

- 信息所在绝对位置与相对距离。
- 单点 retrieval 与多证据 composition。
- 干扰信息数量与冲突。
- 输入长度、输出长度和任务类型。
- 正确率、拒答、引用与延迟成本。

## 决策地图：先判断要移动哪个瓶颈

| 方案 | 主要改变对象 | 没有自动解决 |
| --- | --- | --- |
| RoPE scaling / long training | 位置与训练分布 | Attention/KV 成本 |
| FlashAttention | Dense Attention IO | `T^2` pair FLOPs |
| Sparse/local Attention | 连接数量 | 全局信息质量 |
| Hybrid linear/softmax | 长历史状态 + 周期性精确寻址 | 双重状态与执行复杂度 |
| Native learned sparsity | 训练时连接与实际 KV traffic | selector 错误与专用 kernel |
| Ring Attention | 设备容量与分布执行 | 总资源与通信 |
| GQA/MQA/quantization | KV elements/bytes | 位置外推与信息利用 |
| Offload/ShadowKV | Memory hierarchy | 传输延迟与选择误差 |
| RAG/compression | 进入窗口的信息量 | Retrieval/压缩损失 |
| Test-time neural memory | 在线压缩、写入与遗忘 | 精确回读、污染与状态治理 |
| Context-turnover recurrent state | Working context 之外的计算连续性 | 精确归档、无界位置与跨会话治理 |

这张表是 Long Context 的工程决策核心：先识别当前约束，再选择直接作用于该约束的设计。

例如要在一份长维修日志中找回早期写下的确切备件编号。输入被截断，先查允许长度；编号移到更远处就读错，先保持信息不变，比较目标距离上的行为，而不是先换显存策略。若编号可以准确读回，但并发升高时超过延迟或 KV 预算，就保留质量基线，从读写字节和完整请求尾延迟定位执行瓶颈。若用途改为只跟踪当前库存总量，可以比较受控累计状态；但那份状态不能同时承诺逐项找回所有不同的原编号。两个任务看起来用了同样长的输入，容许牺牲的历史细节却不同。

首次顺读可直接去[生产评估](#生产评估不能只看最大长度)与[本章小结](#小结)，用这个例子判断测量结果会改变哪项设计。排查时，再从[位置有效性](#共同前提先验证目标距离上的位置有效性)、[保留历史时怎样少读](#保留可寻址历史从访问图约束到稀疏选择)、[压进状态时怎样读写](#将历史压入状态先定义读写再讨论容量)，或[用外部工作集选材料](#外部工作集先选择材料再决定怎样与-context-交互)进入相关深入分支。

从 dense softmax 的完整历史出发，状态预算与读取成本会推动不同分支，而不是形成一条必然替代的时间线：

- 线性 Attention / 递归状态压缩历史，降低随长度增长的状态成本，但限制未来查询可恢复的细节。
- Hybrid 将固定状态与显式 Attention 组合，保留两种访问方式，也同时承担它们的执行与管理成本。
- Query-aware sparse Attention 继续保留可寻址历史，只选择部分位置参与当前计算；索引器可以原生训练，也可通过 continued training 迁入既有模型。这是另一条设计分支，不是从固定状态演化出的必经后继。

下面先处理位置与训练这一共同前提，再沿历史保存方式分开讨论：保留可寻址历史时，问题是怎样少读、由谁选择；将历史压成状态时，问题转为容量、写入与遗忘；需要两者时，再决定 hybrid 分工和 checkpoint 迁移。外部工作集改变模型看到什么，分布执行与 KV 分层则负责把选定语义落实到资源上。它们可以组合，不构成必然替代的阶段。

## 历史容量、读取竞争与任务利用

前面的四种能力已经拆开，接下来解释为何“材料在窗口里”仍不足以保证作答：既要问能保存多少，还要问当前query怎样区分竞争信息，以及读出的状态是否被后续路径真正使用。以下理论与诊断分别约束这些环节，不能互相替代。

还须区分“这个真实next token仍能被猜对”与“整个下一token分布已基本不变”。先只保留完整context下预测正确且高置信的样本，再寻找仍能复现该token的最短后缀，会得到受模型、筛选人口和置信阈值共同限定的局部性测量；它不是全部语言依赖的长度分布。改以短/完整context的输出分布距离作为条件，便不再需要已知真实next token，却仍依赖解码策略与距离阈值，较严格的分布一致性可以要求更多历史。[一项受限比较](https://arxiv.org/html/2512.08082v1#S3)正好展示这两种测量不能互换，不能从多数token可由近期上下文预测，推出长程证据可安全丢弃。

这也限定了分布差检测器的成本与权限：它要同时取得完整context和短后缀的预测，额外短forward不会因多数样本局部可解而消失；依这份差异重新加权候选token又改变了解码分布，须另验答案质量，而不是一种无损KV删除。短输入上额外调用可能主导成本，较长输入上也只在实际cache复用、模型和采样设置下讨论摊销。筛选/阈值失准、分布改变或任务回归时，保完整context、原解码与显式证据回读，不让oracle的局部性统计替部署中的未来查询签字。<!-- source-family:SF-2025-ARXIV-2512-08082 -->

诊断还须区分“换一个指令能复述证据”与“当前回答轮确已正确使用它”。[独立复述与任务作答的受限对照](https://arxiv.org/html/2510.05381v1#S3)中，部分模型可以逐字回读，却在另次长输入作答中退化；空白背景、遮蔽背景与将证据移到问题前分别改变内容竞争和位置关系，不能拼成所有位置机制都被排除的纯长度因果。闭源模型的检索未同样测得，也有任务持平或改善，不存在由窗口长度直接决定的普遍失败率。先复述、再让新短输入求解是一条可验分支，但复述会漏证，分步与prompt也改变了任务；必须分别验原证据覆盖、短输入支持和无条件任务结果，并结算额外回读/生成费用。漏失互补证据、质量或净预算不合时，保留完整上下文与显式原文核验，不由复述EM、较短prompt或局部提高签发已理解、无损压缩与推理净速。

<!-- source-family:SF-2025-ARXIV-2510-05381 -->

当任务从若干可见文档取证时，可以用同一份占位文档估计各位置的注意力基线，再从真实文档的平均注意力分数中扣除相应基线，作为重排候选的证据代理。若要校准生成中的注意力，先对文档间的差值做带温度的 Softmax，得到非负权重，再据此缩放各文档组，保留组内 token 的原相对比例，并把文档区的总注意力质量归一到原值。前者只改证据排序，后者改模型本步的注意力输出。加性分解与占位内容只给出估计，原末 16 层的多文档对照须分开看检索命中和最终答案，也须计额外前向。位置本来携带信息或预算不足时，保留原读取或显式重排。

<!-- source-family:SF-2024-ARXIV-2406-16008 -->

### 长上下文容量必须同时声明计算、状态与读取合同

Attention 保存完整历史并随长度增加计算，固定递归或压缩状态用有限容量换长度无关的单步更新，外部检索则把历史放到可查询存储。三者不是一场只有一个赢家的架构比赛：在有限精度下，系统无法同时获得与历史长度无关的计算、固定大小状态，以及随事实数量增长的 worst-case exact recall。设计必须至少放松一项——允许 compute 或 state 随长度增长，或把 correctness 改为近似、分布化和可拒绝的 retrieval contract。<!-- source-family:SF-2026-ARXIV-2605-05066 -->

给定数据分布时，还可以问比最坏情况精确回读更窄的问题：若模型只靠历史状态和边界 token 预测余下序列，它能传递多少关于过去的信息？[L²M 的有限精度论证](https://arxiv.org/html/2503.04725v1#S5.SS1)把前半段记为 `X`、后半段记为 `Y`、边界前的状态记为 `Z`，边界 token 记为 `x_last`。在模型分布 `q` 中，后半段只经 `(Z, x_last)` 接收过去，因而两段共享的信息量 `I_q(X;Y)` 不超过这份状态和当前 token 的熵 `H_q(Z,x_last)`。若要求模型在越来越长的序列上匹配数据的整段互信息，在固定词表且每维精度固定时，状态容量就不能比它长得更慢；隔很远的两个 token 相关程度不能替代两段共享的信息。它不直接给出通用增长指数、可用显存或任务正确率，也不证明增加状态就会学会使用历史。稠密 attention、固定递推及带检索的混合系统应按未来实际能读到的历史重新核算容量，同时验具体任务和状态的存取成本；不满足目标时可扩大可读历史，或明确收窄所承诺的任务，而非把能接收更长输入当成无损。<!-- source-family:SF-2025-ARXIV-2503-04725 -->

表示一个语言需要多少模型描述，与读一条长度为n的输入需要多少计算，也不能互换。对masked unique hard-attention、模型规模决定但不随输入长度增长的有理数精度，一组有限构造用短模型检查二进制counter与相邻tiling约束，使最短可接受输入非常长；在该形式语言模型内，Transformer可比等价RNN的编码指数级简洁，non-emptiness检查又是EXPSPACE-complete。这里比较的是最坏情况的表示长度和验证复杂性，不是相同参数数/训练预算下真实softmax模型的质量或kernel速度；精度也必须计入RNN表示大小。简洁描述可能把困难移到寻找witness或验证，而非消除成本。构造与可学习性、有限实现和任务表现须分别验收；不满足hard-attention/精度/语言条件时，保留原Attention、递归状态和hybrid的实测取舍，不用这条存在性分离宣布SSM普遍劣势或所有LLM验证不可行。[精确模型下的构造与边界](https://arxiv.org/html/2510.19315v1#S3)。
<!-- source-family:SF-2025-ARXIV-2510-19315 -->

即使参数量相同，“可存多少”也不能脱离“怎样读出”。Top-1 winner-take-all 必须让正确项压过所有干扰项，极值竞争会带来随候选数增长的额外压力；listwise 或 Tail-Average Margin 只要求正确项进入可交给 reranker/verifier 的候选集合，因此可以获得不同容量阈值。后者降低门槛，是因为 correctness 定义改变了，不是免费得到更多精确记忆。现有理论只覆盖 linear memory、isotropic Gaussian associations 与其准则，TAM 的部分渐近结论还依赖假设；小 tail 退回 top-1 的行为仍未完全解决。<!-- source-family:SF-2026-ARXIV-2605-05189 -->

softmax 读取还存在另一种受限极值压力，不能与线性记忆的容量定理混为一谈。设只有一个 decisive evidence，其 logit 上界为 γ，N 个干扰 logit 独立同分布为零均值 Gaussian、方差 σ²，温度 τ 固定；再假定正确证据的 attention mass 低于 ρ 时，decoder 正确率至多 a₀。此时 accuracy 至多为 `a₀+(1−a₀)Φ((γ+τ log((1−ρ)/ρ))/σ)^N`，其中 Φ 是标准正态累积分布函数。在这些前提内，为容许固定的高 accuracy，证据 margin 必须随有效干扰数承担约 `σ√(2 log N)` 的增长压力。N 指能竞争 softmax 尾部的干扰项，不等于窗口 token 数；真实 logit 的相关性、非 Gaussian 分布、多条互补证据或其他读出路径，都可能越出该抽象，不能据此断言长窗口必然失败。

把候选压到 K 项可以减少竞争，却同时产生漏掉必要证据的 recall penalty；只在 retrieval-hit 子集改善，不代表总体答案更好。相应 gate 命题仍是条件上界，不是改善的下界保证。[受限验证](https://arxiv.org/html/2609.22101v1)在固定 100 QA 的 GPT-4.1 配对实验中，512K 固定 K=16 的总体增益区间跨零；扩大 K 以恢复 support recall 后，增益区间下界仍为零、McNemar p≈0.09。另有有限 filler 测试未观察到退化，也不满足该定理的分布假设。因此这条分支要求同时验收有效竞争、gate recall 和无条件 outcome，并支付检索、预算选择与证据检查成本；证据互补、检索漏失或假设不成立时，完整上下文与既有 verifier 继续合理，不能单向缩 K。<!-- source-family:SF-2026-ARXIV-2609-22101 -->

因此容量测试必须绑定读取规则、候选集大小、后续 verifier、数据结构和失败代价。结构化数据、近似召回或允许外部存储时，固定状态仍可能是好方案；需要最坏情况精确回读时，完整历史或可验证检索仍不可替代。模型层只定义可表示和可读取的状态，Part V 再承担 Prefill、Decode 与 KV 的实际成本。

读取已训练的静态参数表，还可以改变地址来自哪里：原始 token ID 便于直接预取，但不能随前层上下文改变同一词的地址。一条条件分支把 hidden state 经独立 projection 离散成多路 binary symbols，再以连续短 n-gram 的符号组合精确寻址，取出的 value 经当前上下文 gate 与短因果卷积送回 residual。这里的“精确”只指离散地址到表项的映射，不证明地址具有唯一语义或保留了全部历史；它不是在线写入历史的 KV，也不是 Agent 的持久记忆。Hard threshold 的真实寻址梯度几乎处处为零，因此训练另用局部 counterfactual surrogate 更新寻址 projection，而 table/value readout 仍走普通梯度；one-bit 近似不能叫原 hard-forward 的无偏真梯度。[Lngram v1 §2 的受限机制](https://arxiv.org/html/2605.24869v1#S2)因而把地址学习、表项学习与消费者读取分成三个合同。

这种分支用参数表与额外读出交换部分 dense expert 容量：地址容量随 route 数和码本大小的 n 次方增长，加宽 value 不等于增加可区分地址。比较时还须分别结算表驻留、projection、lookup、gate/卷积与训练替代梯度费用；总参数接近不代表 active 参数或执行成本相同。[同稿 §3.1、§4.2–4.3](https://arxiv.org/html/2605.24869v1#S4.SS3)的有限 MoE 对照在单 H200 上 prefill 较快、decode 反而较慢，不能据此宣称长上下文无损或统一推理加速。码本、上下文或质量迁移不合时，保留原 MoE、token-ID 直接查表或完整历史读取；实际历史回读与 Part V 的端到端费用仍须独立验收。<!-- source-family:SF-2026-ARXIV-2605-24869 -->

参数表可以局部写入，也仍须分开“指定形式能读出”与“多条写入能被组合”。冻结backbone后只优化若干addressed rows，使目标首token升到top1，证明的是该probe下的局部可写性，不是完整答案、改写鲁棒性或多事实共同可用。[受限写入审计](https://arxiv.org/html/2610.25317v1#S8)在小型受控bed把两跳成功与两次单跳的独立乘积、错配实体的lexicalfloor并列，要求组合结论不能只报coverage；这些基线不是理论上界，有限dose/load也不认证所有模型均无组合。生产规模写入与小模型组合试验必须分账；直接给中间实体同时改变了输入信息，gate已打开也不证明唯一瓶颈是检索。局部优化、重置、全部读出与改写/retention回归均计费；事实组合或generative质量不可靠时，保留显式证据链、外部查询与原backbone，不由table容量、首token排名或可逆写入批准完整知识编辑。<!-- source-family:SF-2026-ARXIV-2610-25317 -->

直接 lookup 的记忆残差可以成为明确的读取 reference，而不必无条件混合所有生成表示。一个条件分支分别从检索 cue 和关闭记忆的 backbone 额外前向生成 latent 候选：先训练记忆及读取接口，再冻结这些路径，以训练时 future-token likelihood 相对 reference 的增量监督 router。推理只用当前状态预测增量与 confidence，超过门槛才以有界插值修正直接残差；未通过则在该注入位置精确返回 reference。这样把候选生成、路由监督与实际采用分开，但全路径端点标签不能因果分摊到某层，likelihood 增量也不是真值或正确性概率。

生成路径增加 reader/generator 参数、额外前向和阈值校准成本，局部 reference fallback 更不等于整个模型安全。[受限 MemoryAthena 实验](https://arxiv.org/html/2609.25853v1)中各生成路径并非一致优于直接读取，普通 soft fusion 有退步，个别任务须调整阈值；独立 GPT-2 microbenchmark 仍以直接路径更快、更省驻留内存，不能与 Mistral 的下游任务质量拼成同一系统收益。门槛漂移、训练监督不适配或额外成本过高时，保留直接 lookup/既有表示路径；需要事实验证时仍交给独立证据机制，而非扩大模型内 router 的权限。<!-- source-family:SF-2026-ARXIV-2609-25853 -->

保留完整历史还没有回答一个更小的问题：正确 token 明明可访问，当前 answer state 是否能从竞争内容中选择并读出它？专门训练的浅层 Transformer 可以学会精确相对位置读取，预训练 chat 模型却未必沿同一路径计算。在受限 N-back 回读实验中，近期非目标项、重复字母和序列转移统计会改变表现；跨层表示测量支持一种解释——部分内容在共享表示中竞争，中层先降低它们的重叠，晚层才把目标对齐输出读头。这里的瓶颈是学到的选择与读出，不等于 KV 丢失，也不能由模型拥有更长窗口直接解决。

这种解释可以用定点干预检验，但不能直接变成部署配方：在首层的答案位置，把字母身份方向上的变化移向其平均投影，可以在部分模型与负载上改善回读；这只支持该方向对所测任务的局部干扰，既不是删除所有 token identity，也不证明其他信息应一并压制。方向和强度搜索增加校准成本，选择每个模型/负载上的最大收益还会高估固定策略的迁移性；自然语言、thinking、外部记忆或不同 chat 格式下需要重新验证。任务明确且专训的位置读取已可靠时，直接索引式路径仍是合理基线；共享表示的抑制过强反而可能损害内容使用。<!-- source-family:SF-2026-ARXIV-2604-09670 -->

读取失败还应把位置效应与背景竞争拆开：固定证据位置和内容，只改变近端无关背景的数量或 logit，就可能改变归一化后的证据质量。在 M 个同分背景的简化模型中，证据权重为 `1 / (1 + M exp(s_background - s_evidence))`；距离没有改变，数量与 score gap 仍能共同稀释读取。RoPE 旋转保持范数，并不保证任意内容对都随距离单调衰减。因此位置扩展解决可访问范围时仍合理，但不能单独修复已经可访问、却被竞争内容淹没的证据。

一条条件分支对旋转后的 Q/K 归一化，再以 t-distributed 映射整形相似度；这保留位置变换与 mask，却改变原 dot-product 对范数的依赖。相对同温 cosine 基线，收益还要求证据/背景的相似度差与映射压缩程度满足相应条件，不能由排序不变推出归一化证据概率必然增加。[Sirens/LYRA 的受限对照](https://arxiv.org/html/2609.26718v1)微调整个末 block，其他方法未全部使用匹配训练，部分任务及较大整形参数会退步，不把收益唯一归因于 QK 变换。它也没有减少 dense Attention 的复杂度或 KV 容量，额外 FLOPs 分析不是实机延迟。校准或任务质量不通过时，保留原 QK、位置扩展与显式检索；诊断继续分别改变位置、背景数量和内容，而不是把所有失败统称距离不足。<!-- source-family:SF-2026-ARXIV-2609-26718 -->

以后不再读某份历史，也不等于它从当前回答状态中消失。早层已经让问题与候选读取历史时，后层即使屏蔽原source，竞争值仍可经这些中间状态影响选择。[受限Speech-LLM](https://arxiv.org/html/2611.05124v1)的同late-mask正反state transfer支持这条传播路径，source-role投影也可跨不同答案内容改变选择；但可用的role信号并不让其他值自动失活。这里的value是答案内容，不是attention的V张量，彼此正交的干预方向也不证明下游计算独立。

这项边界还取决于回答格式：同实验的open生成大多随direct-source访问阻断而恢复，MC仍有state-carried错误，不能把后者外推到所有自然对话。Oracle反事实替换只诊断参与路径，不是可直接部署的清理器；某个模块替换改善当前题，也可能同时抹掉之后真正需要的旧事实。应共同验当前答案、history-needed回读、已形成state与后续source可见性，所有匹配/干预和真实任务回归均付费；没有自动控制依据时，保完整原模型、可信显式原文与分项不确定性，不由cache删项、role可读或当前题恢复批准证据已隔离和记忆无损。<!-- source-family:SF-2026-ARXIV-2611-05124 -->

固定输入长度后，还可分别测支持证据占比、首末证据之间的非证据比例，以及推导依赖图的最长链；增加并行查找的数量，不自动增加顺序推理深度。这把证据量、分散程度与依赖压力从窗口长度中拆开，却依赖证据边界和图的标注资格。[受限长上下文研究](https://arxiv.org/html/2610.22067v1)用自动扩展证据和答案辅助图构造诊断，局部关联会随任务人口变化，图也不是模型内部推理或最小必要证据的真值；应保留来源、人工误差与长度/位置配对控制。标注、图构造、重复作答和分层评价均付费，不能仅凭这些 proxy 决定压缩、检索或更换模型；资格不可靠时，保留人工支持跨度和原任务结果，不从三个轴签发普适难度定律。<!-- source-family:SF-2026-ARXIV-2610-22067 -->

也可以反过来固定读取接口，问不同任务需要传多少信息。[BAPO 的受限形式模型](https://arxiv.org/html/2505.08140v1#S3)要求任意前后缀切分都能正确回答。后缀收到有限位数的前缀摘要以及至多 `b` 个前缀 token：选择器根据后缀、切分及各 token 自身的值和位置独立标记；若标记超过 `b` 个，任取 `b` 个都必须能解，不是假设可以联合挑出最优的一组。在这个抽象里，索引允许直接点取目标，而图可达性即使输入中包含所有边，也不能仅凭常数大小的单步消息解决。追加中间状态能以更多生成步换取较小的单步通信，却不保证总 token 更少。这个界不是模型头数或硬件带宽的测量；比较长窗方案时应在近似输入长度下分测单点定位、全局组合，并随实际生成预算复测。
<!-- source-family:SF-2025-ARXIV-2505-08140 -->

比较容量曲线时，还应分开“相对自身最佳表现还能保留多少”和“是否达到同一任务要求”。设负载K、干扰D下回读率为p_D(K)，单绑定ceiling为C_D，chance为b，且C_D>b；自身归一化r_D=(p_D−b)/(C_D−b)适合比较退化形状，却会把ceiling损失移出曲线。绝对要求π>b对应r_D≥(π−b)/(C_D−b)，不同模型或干扰条件的相对门槛因此不同。在回读率不增的前提下，ceiling已低于π便没有合格负载；等于π仍可能在首点或plateau合格，高于π也不能把域外交叉当实测容量。

[受限binding测量](https://arxiv.org/html/2609.30634v1)中，自身midpoint几乎不变仍可伴随固定reference明显下降；专训与预训练size-law外推的差距也不是直接测得的可释放容量。报告应保留(K,D)实测可行集合、absolute requirement、chance/ceiling和两处不确定性，拟合外推与censor另列。更细的长度、位置、干扰及模型校准增加测量费用；单query回读不认证全部属性联合正确、动态更新或action遵守。绝对要求不满足时，完整历史、显式重申或外部可验证索引仍是合理选择，不能靠归一化、窗口规格或一次probe为运行负载签发能力保证。<!-- source-family:SF-2026-ARXIV-2609-30634 -->

绑定失败还可来自不同读取路径的混合，而不只来自token距离：在实体唯一、角色集合不交的受控任务中，按槽位置寻找、按query词面寻找，以及让当前位置携带指向所需实体的reflexive线索，可能共同决定答案。将三条路径导向不同实体后再局部替换hidden，可分别检查这些候选机制；[受限绑定干预](https://arxiv.org/html/2510.06182v1#S3)支持多机制假设，不由wholevector patch独自识别排他电路或真实内部因果全集。位置项加词面/指针项拟合的是实体候选上的分布，较高JSS不是答案accuracy、完整词表保真或开放重复实体/coreference能力。固定总长度再改变实体负荷，有助区分binding压力与纯长度，却不让无实体padding代表任意自然长文；层选择、原/反事实词表、query/target次序及候选归一须共同保存。层定位、全部原始/patch前向、拟合消融与独立任务/长文回归均费；机制、实体身份或分布失配时，保直接行为检验、完整context与显式实体索引，不由受控混合拟合批准全窗口可靠性、安全或RAG修复。

<!-- source-family:SF-2025-ARXIV-2510-06182 -->

### 信息仍在 Residual 中，不等于当前路径还能使用它

多轮交互中“丢失系统目标”不能只用窗口截断解释。受限层级测量显示，指向 goal tokens 的 attention accessibility 会随轮次下降，即使与目标相关的信息仍可从 residual representation 解码；这把状态分成“信息是否存在”和“当前生成路径是否能读取并使用”两层。<!-- semantic-body-binding:SF-2026-ARXIV-2605-12922 -->

Probe 可解码不证明信息拥有因果控制，滑动窗口和特定模型结果也不能代表所有架构。系统应同时监测目标 token 可达性、行为遵循和干预效果；诊断不能复现时，回退显式重申、context compaction 或外部 workflow state，而不是只增大窗口。

### Token 数不等于 Effective Context

标称窗口以 token 计数，但同一源序列经 fragmentation 或不同 tokenizer 后，每个 token 覆盖的源信息跨度不同。即使编码无损，更细碎的表示也会让固定 token window 看到更短的原始依赖，因此 long-context identity 必须包含 tokenizer revision、fragment boundary 与 source-span distribution。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13485 -->

理论构造说明 achievable loss 会受有效源跨度影响，却没有证明具体 Transformer 一定实现该 predictor 或训练能找到它；tokenizer 还要平衡 vocabulary、输出层成本和长尾 token。无法证明新 tokenizer 改善真实 source-span coverage 时，应保留原 tokenizer，并按源文档跨度而非 token 数比较能力。

## 共同前提：先验证目标距离上的位置有效性

位置插值、RoPE scaling、relative bias 或长序列 continued training，主要解决模型是否能在新距离上形成有效位置关系。

它们不自动降低 Attention FLOPs，也不减少 KV Cache。继续训练还需要长样本、更多 activation memory 和分布设计。

因此这条路线的主要输出是模型有效性，不是系统容量。

保留同一历史读取范围时，近邻和远端也可以用不同的位置精度。一个[受限推理分支](https://arxiv.org/html/2401.01325v1#S3.SS2)在邻窗内保留原相对距离，在远端把位置分组、平移以接上邻窗边界；先合并两段打分，再对同一因果可见集合做一次 softmax。它不是把两个各自归一的输出拼接，也没删远端 token。分组会合并一些远端距离，改变远端打分，也会通过共同分母重分配近邻的权重。[Ch13 的 LaMPE 分支](13-position-encoding.md#选择位置接口还要固定任务与训练史)回答如何按输入长度校准分段坐标；这里关心坐标变了以后，同一读取范围内的近远权重如何竞争。验收需绑定模型及其相位规则、组大小和邻窗边界，并分测近邻与远距任务；有限长窗对照已有分项反退。若目标距离不可可靠读取，保留已验位置配置或窗口；原有成对读取和完整 KV 都没有因位置分组而消失。<!-- source-family:SF-2024-ARXIV-2401-01325 -->

相对距离的单位也可以随查询变化。[CoPE v1](https://arxiv.org/html/2405.18719v1#S4)给同一 query 的每个可见 key 一个 sigmoid gate，从当前端回扫累计 gate 作为距离。所有 gate 都接近 1 时，累计距离接近普通 token 计数。某类 token 权重高的 head 则更多地用这些 token 的位置比较先后。实现把距离截在所学位置表的上界，并按附录 B 的分数位置插值获得位置 logit，再叠加到原内容分数进入 softmax。这个分支保留原因果可见范围，也增加累计、查表和插值；表上界饱和的距离仍可能混在一起。合成计数和受测语言建模只能校验特定位置结构，距离没有学准或开销不合时保留普通相对位置编码。<!-- source-family:SF-2024-ARXIV-2405-18719 -->

比较哪种结构把有效距离推得更远之前，要先确认两条基线都能按预期使用注意力。[受限长度外推对照](https://arxiv.org/html/2611.31113v1#S4)发现，直接以 BF16 累积时，小于当前舍入步长的更新可能持续落到原值；即使 Adam 的内部状态在变，储存的 Q/K 归一化增益也可能一直未动。继续用固定温度比较拓展长度，就容易把缩放失配归成结构收益。

可同时报告两份结果：原默认设定说明用户实际能得到什么；在独立校准样本上按各模型和目标长度选定注意力温度、再用留出样本对比，才用来排查结构归因。温度作用在 QK 归一化之后，不是输出采样温度。还要记录是否存在 FP32 主权重，并直接查看增益是否更新；校准不能替代精度诊断，结构正对照也不应随调温全部消失。论文中部分表观优势消失、已知位置扩展对照仍有收益，但小模型和种子数有限，不因此改变未经同条件验证的生产参数。<!-- source-family:SF-2026-ARXIV-2611-31113 -->

位置缩放也可以按层分配，而不要求每层以同一比例读取距离：给各层RoPE位置index使用各自的缩放系数，再用少量Bezier控制点表示整条层间曲线，离线搜索并以不同答案位置的任务分数选择固定配置。[受限层校准分支](https://arxiv.org/html/2606.27705v1#S3)保持主干权重，却仍用标注校准与许多候选forward；曲线平滑或last-token相似度较稳不证明全部语义保持，也不授完整长窗。有限对照有general能力与摘要任务反退，500条MDQA上的计时等同原FA2基线，相对额外forward方法的倍率不能写成相对原模型普遍加速。每层尺度、位置/长度支持和校准人口须共同绑定；若更换它们，依赖旧相位的状态也须重新验收，这是采用边界而非已测缓存保证。全部搜索、短长输入回归和实际请求计费；位置支持、质量或净费用不合时，保统一受测缩放、原窗口或更长训练，不由weight-frozen和少控制点批准零准备、无损能力与无限context。<!-- source-family:SF-2026-ARXIV-2606-27705 -->

训练长度能否约束更长输入的行为，还取决于短输入是否保留模型计算所需的统计，而不只是位置函数有定义。[受限limit-transformer分析](https://arxiv.org/html/2510.27015v1#S4)为两个模型共同构造短串simulation：只有它们在所有不超过N的输入上一致，且该短串同时近似保留两者计算，才得到长串误差界。单层有限精度结果依赖周期位置、局部相对项、特定log-length放大与截零规则，平均误差结果还限定长短人口关系；双层无限精度分支另有限定的位置接口，复杂度可随权重范数指数增长。因此这不是有限trainset拟合或普通BF16训练后自动外推的保证，也不提供通用最小训练N。应共同保存模型/位置与数值规则、短长输入支持、误差范数和所需统计，再验实际长任务；理论构造、训练/选点和独立长度切片回归都付费，合成小模型的定性曲线不代自然长文质量或服务容量。条件无法对应、长短支持改变或实际任务退步时，保已验长度、较长训练/显式分段及原任务评价，不以较短拟合或一个存在界批准无限context。
<!-- source-family:SF-2025-ARXIV-2510-27015 -->

决定长窗继续训练何时停止，还应把先前短窗tokens与新增长窗tokens分账，并区分训练轨迹和评价读出。可保持constant学习率继续训练，保存最新raw checkpoint用于续跑，只对近期数份权重平均后测量；平均观察更平滑，不等训练已回滚或免费恢复optimizer。[受限LCCP scaling对照](https://arxiv.org/html/2610.29352v1)用reference模型选出的长依赖tokens拟合有限区间曲线，负offset已排除其渐近解释，不能由短文loss饱和宣布长窗无收益，也不能由此批准无限续训。长样本、activation、checkpoint存储/平均和后续适配都付费；proxy、长短任务或边际收益失配时，保留预算终点、raw与merged分开验收及原较短窗口，不把更低LongPPL换成部署容量、真实检索或SLO保证。<!-- source-family:SF-2026-ARXIV-2610-29352 -->

位置扩展还可能先损伤原短窗口内的关系。一个受限恢复分支让 teacher 使用 native RoPE、student 使用 scaled RoPE，在原窗口上匹配每行归一化的 Q–Q、K–K 与 V–V 关系，再以较轻的长序列 continued training 适配新距离。前一阶段约束内部关系保持，后一阶段才接触长窗训练分布；关系 loss 下降不等于原 teacher 能力完整恢复，更不保证新的距离已有效。[受限对照](https://arxiv.org/html/2604.00004v1)同时存在短任务恢复不足与长检索低于普通 CPT 的切片，因而普通长训、较小 scaling 或原 checkpoint 仍各有合理位置。

关系蒸馏不必把整张平方大小的概率图留在显存中：先逐行累计 teacher/student 的 log-sum-exp，再按 tile 重算概率及梯度，可以保留同一个 dense 关系目标而只保存线性规模的行统计。这里节省的是驻留中间状态，pairwise 计算及反向重算仍随长度二次增长；数学梯度一致也不意味着浮点 reduction 的 bitwise 一致。双模型前向、重算、适配参数与后续 CPT 均进入预算，不能把较少蒸馏 tokens 或线性 workspace 当成 linear Attention、总训练免费或部署 TTFT 保证。数值、短长任务或总成本验收失败时，回到原 dense 目标/常规 CPT，并分别记录位置、训练目标与实现版本。<!-- source-family:SF-2026-ARXIV-2604-00004 -->

### 位置索引一致性需要保持内容与可见性不变

延长位置范围之外，还可在相同token内容和causal mask上，只让suffix的RoPE index出现跳跃；用标准位置view的stop-gradient分布作teacher，对扰动view做suffix reverse-KL，并保留CLM。这把“可见材料没有变”与“位置坐标改变后模型是否稳定”分开，不是真实文档重排，也不取消语义顺序或任务对位置的依赖。Teacher只提出一致性目标，不因stop-gradient就获得事实真值或零成本身份。

额外teacher forward和一致性约束换位置稳健性，也可能固化teacher错误、压制有效的位置敏感行为。`arXiv:2604.14339v1` 受测Llama8B64K/16A100、Qwen4B256K/32A100中，额外forward约增加到1.6× step时间；CLM多1.6×steps是wall-clock对照，不是同训练token。NoPE 29.5、chunk permutation 46.2均低于baseline47.9，不支持任意扰动都有效。长短context切片或teacher一致性回归失败时，应回退普通CLM与已验证scaling；这一训练分支不是直接降低runtime Attention/KV成本或扩大可用容量的保证。

<!-- source-family:SF-2026-ARXIV-2604-14339 -->

如果训练输入装不下完整长文，可以改变训练样本，而不是只改同一组 token 的位置。[分段上下文续训](https://arxiv.org/pdf/2310.14633v1)从同一长文抽取不重叠的连续短片，省略其余 token，但不把保留片段的坐标压紧。例如只保留 `t1,t2,t5,t6`，位置仍为 `1,2,5,6`：段内连续，后段可按因果顺序看到保留的前段，不能读到 `t3,t4`。这样用固定长度的训练输入接触更大的位置跨度，代价是丢失部分历史，并改变跨段的 next-token 监督。它不是上面的同内容一致性实验，也不等于模型已读过完整长文。

在这项对照里，已经做过原长域适配的 Pythia 在四倍长度上的 PPL 从 69.288 降到 5.891，Bloom/ALiBi 则从 7.773 降到 7.295；两模型的差异不能单归因于位置编码。开发集的 APE 对照中，两倍长度的完整长训在四倍长度测试上为 7.819，抽段版为 7.989，RoPE 没有对应完整长训结果。需另计原长域适配、重复读取训练数据和真实长序列推理的成本，并验证连续文档中不能跳过的证据是否仍被利用。若短任务或连续长文任务退步，保留原长域适配、已验证的位置方案或预算可承受的完整长训。<!-- source-family:SF-2023-ARXIV-2310-14633 -->

当历史由许多可以独立编码的文档组成时，文档内的位置不必随整个语料库一起增长。[MSA 的一条方案](https://zenodo.org/records/19103670)保留每份文档自己的位置编号，并缓存路由用的键和供 Attention 读取的压缩 K/V。请求先用路由键选少量文档，再把选中的 K/V 接到本次请求自己的生成状态；文档 ID、文档内位置和请求在此次读取中的位置是三件事，不能用一个全局 token 偏移量替代。这避免了加入新文档就把旧文档的位置推到更远，但请求仍要付路由、缓存驻留及选中内容加载的费用，文档内独立编码也不会自动恢复跨文档顺序。需要同一时间线上的事件关系、相关文档召回或原文细节时，须用真实任务检验相应路径，并保留显式检索与可负担的联合读取作为对照；能索引的语料总量不能写成每次请求都已读到的有效上下文。<!-- source-family:SF-2026-ARXIV-2603-23516 -->

### Multimodal Long Context 需要联合迁移数据与位置策略

把文本长上下文配方直接搬到 VLM，会混淆视觉 token 密度、文档布局和长度外推。更完整的 continued-pretraining 合同要共同版本化 document pool、视觉页面编码、长文问答与转录任务比例、位置策略，以及短上下文到超训练窗口的分层评价；否则“支持 128K”无法说明模型实际使用了哪些模态证据。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13831 -->

受限实验把一个 7B 模型从 32K 扩到 128K，并报告更长窗口表现，但不能证明任意 VLM、数据域或 256K/512K 生产质量。若长文训练损害短上下文、OCR 或跨页检索，应回退较短窗口、分段检索或分层摘要，而不是用标称长度覆盖行为退化。

跨页任务还需要把页面 identity 当成训练和推理共同使用的接口，而不是测试时临时加一个标号。Page index 可以让问答引用具体页面，但模型只有在训练中见过同样的标识与文档编码，才可能可靠地消费它；仅在评价时添加 index 的反侧说明，更多 metadata 不必然更有帮助。训练窗口、实际页数、视觉分辨率与输入长度分布应分别记录，344K 的位置窗口不是336页，也不说明每篇都达到最大长度。<!-- source-family:SF-2026-ARXIV-2602-15257 -->

[Long-context visual documents v1](https://arxiv.org/html/2602.15257v1)的 page-index train+eval 对照支持这一受限接口条件，但同时变化的动态分辨率、CPT/SFT/LongPO预算和 merged-weight artifact 不能归为单独长度效应。递归 teacher 数据在一项视觉平均分改善却使修正版 MMLongBenchDoc 54.5 低于普通57.0；LongPO增加计算也不是各任务均胜。评价纠错更换了问题/答案并移除无法作答条目，须固定其版本后比较，不能合并旧分数。页编码、训练接口或短任务回归失败时，保留较短窗口、分段检索与分层摘要；本条件不授文档事实正确性或生产吞吐。

## 保留可寻址历史：从访问图约束到稀疏选择

位置关系可用以后，下一问是每个 Query 是否必须读取全部历史。这里先保留历史的显式身份，只改变可见范围与选择规则；如果连历史本身都无法承担，后文再依次讨论用压缩表示替换原文，以及将历史写入固定状态。

先区分两种改变：稀疏 Attention 保留可寻址历史而减少读取边，固定状态模型则把历史写入受限状态，不再逐项保存。前者主要改变访问图，后者同时改变记忆容量与更新规则；两者可以组合，但不能共用“少算一些 Attention”的解释。

Sliding-window、local、block-sparse 或 global/local hybrid Attention 减少每个 Query 直接连接的 Keys 数量，使算法不再执行全部 `T*T` pairs。

代价是信息图发生变化。远距离 token 可能需要多层传播，或必须通过少数 global tokens。计算下降不保证任务质量不变。

“长上下文任务”还必须按**语料关系的需求**分层，而不能只按 token 长度或单事实检索得分分层。找一条事实通常可逐文档检查；找出所有互相矛盾的声明、跨两组材料配对或动态发现稀有类别，则可能需要随文档数增长的多文档关系比较。此时独立处理各文档、只让少数 query token 作全局读取的 block-sparse 路径，省掉的恰可能是任务所需的交叉关系；较短语料上的“近似无损”不能替更复杂关系的长语料签字。

因此比较 dense、sparse 和 recurrent/hybrid 时，应在相同语料构造和评价预算下分别测单事实检索、跨文档配对/矛盾、聚合与长度外推，并把训练所见长度、mask/状态路径和所省计算一起记录。[受控语料复杂度研究](https://arxiv.org/html/2609.29245v1)在其 2K～32K、22 项任务和有限模型上观察到：低关系复杂度任务中 block-sparse 与 full attention 接近，高复杂度任务的差距随长度增长；短上下文训练向 64K/128K 外推亦显示条件差异。这是**评测任务与访问图匹配**的证据，不是任意任务都需要全连接，也不是对百万 token 规模的证明。对稀疏路径必要的跨文档边无法稳定定位、或高复杂度质量门禁失败时，应增加全局交互、分阶段显式配对/检索，或在可负担范围内回退 dense；以局部证据查找为主、语料关系稀疏且延迟敏感时，原有稀疏/递归分支仍成立。论文用候选 oracle 算法给任务分级，并未证明每类任务的严格复杂度下界；其部分合成任务和不同模型训练预算也限制了普遍化。
<!-- source-family:SF-2026-ARXIV-2609-29245 -->

验证访问图后，模型规模和可保留的注意力边也不是两个独立旋钮。在同一推理阶段比较总 FLOPs，要计入不随留边比例下降的投影、MLP 等计算，也要计入选边和实际注意力计算。较大模型即使能用更少的边达到任务质量门槛，也可能因这笔计算底价超出紧预算；如果省下的注意力计算足以抵消较大模型新增的计算与选边开销，较大模型配更稀访问图才可能在同算量下胜过较小的稠密模型。[有限等算量对照](https://arxiv.org/html/2504.17768v1#S4.SS1)中，输入长度和推理阶段会改变这两种选择的可比范围；[不同任务的反侧](https://arxiv.org/html/2504.17768v1#S4.SS3.SSS2)仍要另验，不能用平均分的交叉批准删掉跨文档关系边。少读不等于少驻留，等 FLOPs 不等于等时延或费用；实际选型还要对齐阶段、批形状、真实负载和任务质量门槛，失配时保留较密读取或原模型。<!-- source-family:SF-2025-ARXIV-2504-17768 -->

若确实选择块内独立、查询再作全局读取，切块与模型适配还应共同训练，而不只在原 checkpoint 换 mask：可让下一候选边界的 hidden state 预测前一处语义 cut，并递归调整粒度；再用 full-attention teacher 指导 block 学生，给各块加入可学习 sinks、随机改变跨块可见 mask，在未扰动人口做 KL，并按 full/block teacher 的词位 CE 差重权训练。[受限分块蒸馏](https://arxiv.org/html/2605.15913v1)把分段、可见支集与适配误差分责；mask 扰动不是删除源文档，teacher 差值也不是 token 的真实因果重要性。内部块独立不使任意重排、改 offset 后的 KV 恒等，位置、mask、segmenter 与学生版本仍定义复用身份。部分code/任务在适配或去重权对照下反退，平均接近不证明全连接能力无损；teacher 多次求值、分段标注、student 训练和完整服务费用均计费，较短训练 step 或局部 TTFT 不代净吞吐/SLO。关系边、训练支持或质量预算失配时，保留更大块、全局交互与完整 prefill，不把应用设想当作 thinking、RL、MoE 或 Agent 已验证。<!-- source-family:SF-2026-ARXIV-2605-15913 -->

FlashAttention 与 sparse Attention 必须区分：

```text
FlashAttention  same dense semantics, better IO execution
Sparse Attention fewer pair connections, changed model semantics
```

若各 head 都只读相同的短窗口，省算规则很简单，但远处的位置可能对所有 head 同时不可见。另一种设计保留共同的近邻窗口，远区用同一块步长、不同 head 偏移分配历史，让各 head 看不同的片段。[S²-Attention 的受限设计](https://arxiv.org/html/2407.17678v1#S4.SS2)在受测配置保留两层 dense，再在后续层用这些 shard。所有 head 的位置集合能做成完整覆盖，但任何单头仍只读自己的份额，注意力分母也改变；能找回一个分散的远处证据，不等于能无损计算不同 shard 间的关系。

少读取也不等于少驻留。同一历史块即便本步未被某个 head 访问，只要该 head 在以后可能重新读取，就不能从其 KV 状态中淘汰；绝对位置和访问规则允许确认退出后不再回读时，才有逐 head 减少驻留的空间。物理页或 KV 组仍由运行时判断何时没有在途或未来读者。比较时应把训练适配、稀疏 kernel 与实际 KV 布局都算进去：等 FLOPs 的 sliding window 和有限 needle 结果支持此设计作为替代分支，不承诺一般长文质量或尾延迟。任务需要跨 shard 的直接关系，或运行时无法兑现少驻留时，保留已验的 dense 或 local/global hybrid，而不是用 head 的 union 代替任务回归。<!-- source-family:SF-2024-ARXIV-2407-17678 -->

如果压力来自**适配训练**而不是在线推理，训练和部署不必沿用同一张访问图。[LongLoRA v1](https://arxiv.org/html/2309.12307v1#S3)在完整长度的训练输入上做组内 Attention，让一半 head 的分组边界偏移半组，使原先分隔的相邻位置有一条交换路径；推理仍可使用原来的全因果 Attention。这里减少的是微调时计算的注意力边，不是部署时的 KV 或 Prefill 成本，也不用把整条输入截到一组的长度。该论文的 LLaMA2 消融还需检验可训练参数：只开低秩投影与同时开放 embedding、normalization 的效果不同。训练后切回稠密路径仍须验长距离关系和目标服务预算；分组质量不过关时保留更宽或稠密训练，部署预算过不了则另选已验的推理路径，而非把训练省算直接算给服务。<!-- source-family:SF-2023-ARXIV-2309-12307 -->

若多个 Q head 共享一个 KV 组，组内给不同 Q 分配远区 mask 就要保留它们将来读集的并集；近邻窗口相同、组内共用远区的跨步子集，可以避免这个并集扩大，组与组之间仍可分配不同偏移。[S²-Attention v2 的图 7](https://arxiv.org/html/2407.17678v2#S5.SS1)在所测设置中发现，固定短窗时加远区读取降低了验证损失；用组内同 mask 的稀疏读取达到与进一步缩减 KV heads 相近的缓存预算时，困惑度更低。这两项是局部对照，不证明任意 mask 都能与 GQA 独立叠加，也不替代实际驻留、长距离任务质量和服务延迟的验收。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-00768:start -->
### Local 与 Global Attention 是互补算子，不只是精度—成本折中

把 global attention 截成局部窗口首先是计算优化，但它也改变了单层可表达的时间关系：global operator 可直接读取任意历史位置，local operator 则天然保留相邻顺序和有限邻域组合。因而 local 不是 global 的纯低成本近似；在固定精度、固定深度和受限位置谓词下，local-only 与 global-only 可识别不同的 temporal relation，组合两者才覆盖更丰富的函数类别。

系统设计因此不能只比较 FLOPs。window、global token 与 hybrid layer placement 同时决定信息传播路径；扩大深度可以让很小的 local window 逐层传播远距信息，却增加 latency、训练难度和中间状态，增强位置编码也可能缩小理论差异。长距离精确 retrieval 或浅层直接依赖仍适合 global/dense 分支，强局部结构、规则 kernel 与成本敏感 workload 才更适合 local；hybrid 获得表达互补性，同时付出不规则执行和路由校准成本。

exact-v1 的结论建立在 fixed-precision、fixed-depth formal-language recognizer 和有限 positional predicates 上，并以所选自然语言实验作一致性证据；它不证明任意 LLM、任意深度或生产 workload 的质量排序。该理论只解释为何 global/local hybrid 可能改变函数类别，具体窗口和 kernel 仍需由训练分布、硬件与 SLO 验收。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-00768:end -->

不再训练router时，也可以先在校准数据上选择哪些层保留全局读取，而不按固定间隔交错：从prompt全SWA路径出发，每次只恢复一层FA，以teacher-forced回答NLL的变化给层排行，再冻结一份固定数量的prefill层菜单。[受限层选择](https://arxiv.org/html/2606.27791v1#S3)在校准时让answer位置仍以FA读取，部署decode也全层FA，因此少用prefill FA层不等减少全部KV、decode计算或生成总成本；这是离线配置而非每query在线门。有限64例校准与跨数据评价支持任务化选择，但9层的64.6仍低于full FA的73，接近18层的点估计也不授统计等效；prompt长度很短时SWA本来覆盖全历史，层排名不能沿用相同解释。全部逐层校准、选择/缓存及完整prefill/decode回归均付费，局部GPU时长与估算break-even不签Serving SLO。模型、窗口或任务漂移时，重校准并保固定hybrid或full FA，不由NLL代理与少层数批准无损或信息流因果。<!-- source-family:SF-2026-ARXIV-2606-27791 -->


有限窗口是否足够，还取决于数据源而不只取决于 Attention 可表达的函数：先分 full-history 到有限 history 的截断误差，再分 observation 量化、有限网络表示与实际优化误差。[受限 non-Markov 预测分析](https://arxiv.org/html/2610.41038v1)中，stationary ergodic 只给渐近 entropy gap，一般 filter stability/continuity 也可仅渐近，N阶Markov另在Dobrushin复合α<1时给几何界；某个收缩条件不成立也不证明必须无限窗。Gather/枚举式构造的规模、范数与样本复杂度可随窗口指数增长，近全局 DP 求解不是普通 SGD 保证。量化/表示制备、训练与独立持出预测均计费；源条件、预算或实际质量不合时，保较长显式历史、压缩/检索与直接任务验证，不由存在性定理批准自然LLM的实用有限窗或生产SLO。<!-- source-family:SF-2026-ARXIV-2610-41038 -->

local/global互补还可以把选择粒度从“读哪些历史位置”移到“当前query是否调用全局读取”。一条需继续训练的分支先为所有token计算local表示，再由各层token门决定是否对这些表示的完整causal历史执行global attention，并把结果加回local路径。关闭的是当前query的global计算，不是整层MLP，也不是该token对未来的可见性：global K/V仍须写入，不能据query稀疏率声称缓存等比例缩小。执行时可先compact活跃queries，但causal mask与输出scatter必须保留原位置身份；训练后另删某些global模块则是改变信息路径的第二项设计，需要独立质量回归。<!-- source-family:SF-2026-ARXIV-2603-17484 -->

门的学习也不能只奖励少算。若关闭路径根本不计算global输出，next-token loss对这道门的代理credit会消失，成本正则可能把它继续推向关闭；有限训练分支偶尔为全部queries计算global输出、仍保留硬门的forward乘法，以给关闭门提供STE训练信号。这不授无偏梯度、全关不会发生或精确kernel recipe。[L2A的有限对照](https://arxiv.org/html/2603.17484v1)仍有检索、引用及多轮指代退步，阈值/局部窗口、继续训练、补算、query搬移与完整KV都计费，单kernel速度或平均TTFT不能认证服务SLO。短上下文不偿额外local/router成本、关键远程依赖漏读或无法再训练时，保留原dense/固定hybrid与任务回读；只有独立校准并回归后才采用整层pruning，不把它与跳过当前读取混为一项收益。<!-- source-family:SF-2026-ARXIV-2603-17484 -->

另一条分支不是先计算 local 再选择是否叠加 global，而在同一层共享 Q/K/V 的 full 与 sliding-window 输出之间逐 token 互斥选择。训练时两路都算，以 hard gate 的 straight-through 梯度学习路由；再用 next-token loss 与两路输出差异调低困难位置的局部计算惩罚。监督表示在当前训练目标下的资源偏好，不是 global 必然正确或推理时可取得的真值；完整继续训练也不能保证原 checkpoint 的能力不变。Decode 可以先路由再只执行选中分支，但未来 query 仍可能需要完整历史，所以共享 KV 不等按局部路由比例淘汰 cache。<!-- source-family:SF-2026-ARXIV-2603-26380 -->

[Switch Attention 的受限 1.5B 对照](https://arxiv.org/html/2603.26380v1)支持这种访问分支及训练正则的局部作用，而非任意模型或全任务质量保持；部分检索切片仍弱于 full attention。其 prefill 当前仍计算两路，硬件高效实现未完成，报告的 FLOPs 和读取 token 数不能直接换算端到端加速或服务 SLO。额外继续训练、双路计算、router、完整 KV 驻留与回归均计费，位置依赖、路由校准或总成本不合格时保留原 dense、固定 hybrid 或上述 local-plus-global 路径，不让平均分或稀疏率批准默认替换。<!-- source-family:SF-2026-ARXIV-2603-26380 -->

稀疏路径训练后要切回full读取，还可在训练中共同暴露两种执行域，而不只给每个query学一扇门：随机选择稀或全attention为main，将另一条只用于本层输出对齐，分别停止参照侧梯度，再由main继续下一层。[SSA的受限分支](https://arxiv.org/html/2511.20102v1#S3)试图减少未选路径的训练失配，却不是训练两份完整网络，也不使输出相似等同attention分布、信息支集或任务行为相同；共同坍缩或不同V抵消仍可给出相近读数。应绑定训练/部署mask与RF、两支QKV、stopgradient/逐层聚合、loss权重和checkpoint；后稿修正的累加规则不能倒授首稿完整recipe。同QKV/logits下删集合重归一的局部误差界，也不自动覆盖不同网络及多层生成。训练仍付本层full+稀两attention，扩大RF与不同训练预算须分别验，检索/长度外推和分项质量仍有反退。全部预训/继续训练、对齐与路由、KV/packing和新旧长度回归均计费，单attention倍率不代decode或服务SLO；访问支持、数值或净质量不足时，保原dense、已验训练RF/固定hybrid与证据回读，不由可切模式、小output差或更多可见token批准全域无损和免费扩窗。<!-- source-family:SF-2025-ARXIV-2511-20102 -->

重输入、轻输出还提供相位分治的访问图：用local base流生成并保存全部历史KV，为需要输出的token另建global查询流，读取这些KV后形成logits；prefill主要批量生产local历史，decode每步同时推进base状态和输出查询。这不是推理时把旧checkpoint的mask切换一下，而是需要共同训练的双流接口，也不因local窗口而释放完整KV。[Orthros v1](https://arxiv.org/html/2610.13735v1)支持受限模型转换及长prefill成本下降，但双流增加训练token/FFN与状态，部分检索切片仍退步，128Kneedle另需长数据继续训练；decode并不普遍胜过hybrid，输出变长会缩小优势。无法再训练、远程关系回归失败、KV容量主导或输出很长时，原dense、固定hybrid与既有query路由仍合理。<!-- source-family:SF-2026-ARXIV-2610-13735 -->

### Immutable Task Prefix 与 Recent Reasoning State 可以分治

Sliding window 丢弃最旧 token，在局部依赖主导时简单有效；Agent reasoning 却常同时依赖开头的 system/task
contract 与最新工作状态。一个更有条件的分支固定保留不可变 task prefix，只让中间推理历史滑出，并保持
RoPE position 与 KV identity 连续：

```text
immutable task / system prefix
+ recent reasoning window
→ bounded attention state
→ continued absolute positions
→ next reasoning step
```

训练也必须模拟同一可见性：长序列只对末端窗口计算 loss，并让 prefix 与 recent window 共同提供条件。它用
bounded KV 和 tile skipping 换取中间证据丢失、tool output 淹没窗口与更复杂 kernel/mask；短生成、需要精确
回看完整轨迹或 task prefix 会变化时，完整 Context 或 retrieval/compression 仍更合理。Prefix Sliding 的结果
绑定 Qwen3 1.7B/7B、单 H100 与特定 window，不能外推任意模型或生产 serving。

限制attention窗口后，训练轨迹本身也成为适配对象：固定的full-attention示教可能反复依赖窗口外信息，直接模仿后性能下降，并不单独证明局部架构不能完成该任务。可在相同局部可见性下采样并强化成功轨迹，再用跨架构来源、正确性与长度分布对照检查数据是否更适合当前读写限制；这与保留task prefix是可组合但不同的选择，不恢复已丢失的精确历史。

[受限数学长生成对照](https://arxiv.org/html/2606.11634v1)中，较大窗口经RL可缩小与SA的差额，过小窗口仍受限，长输入检索又明显退步。来源轨迹也改善SA，参考模型的locality proxy和筛出的正确长轨迹不证明唯一因果或任意任务无须长记忆。同step、相近额外RL时间与总SFT加RL预算须分开结算，最大batch吞吐不签同延迟SLO。转换、造数、全部训练/回归与真实sliding-cache执行都付费；数据、窗口或任务失配时，保更大/full历史、显式重申或检索，不由一套成功recipe宣布长程状态已无用。

<!-- source-family:SF-2026-ARXIV-2606-11634 -->

滑动窗口也可以只作用于密集的观测表示，而不同时删除模型已经生成的工作文本。一条流式视频分支在每个chunk到达后生成短推理及回答或silent标记，保留近期视觉K/V，同时把全部已生成的推理、回答K/V留作较稀疏的历史条件。它与“固定task prefix＋近期推理窗口”的取舍相反：早期细粒度视觉退出直接读取，生成文本继续可寻址；文本只是当时模型的解释、事件概括或假说，不是原图、事实真值或未来query必需信息的无损替身。训练attention可见性和部署保留/淘汰规则必须一致，物理搬移也不能静默改写旧状态的位置身份。<!-- source-family:SF-2026-ARXIV-2603-12938 -->

这个分支只给视觉状态一个窗口上界，并未给总缓存常数上界：只要每chunk继续产生文本，累计文本K/V仍增长；生成较慢不等固定大小。[ThinkStream的有限消融](https://arxiv.org/html/2603.12938v1)中，推理预算和视觉窗口都有质量/延迟取舍，普通caption memory还会退步，不能据有限平均收益授全部历史充分性、事实保持或无限流实时保证。视频caption与合成审校、可见性训练、每chunk视觉编码/推理、cache搬移和长期文本读取均计费；时间/格式/答案reward分别验收，不替内部推理真实性签字。精确回看、派生错误累积或长期容量不适配时，保留原视觉回读/检索、更大直接窗口或独立校验，并为文本历史另定截断/压缩策略再做任务回归，不让观测压缩自行获得安全或发言授权。<!-- source-family:SF-2026-ARXIV-2603-12938 -->

若任务允许更早的生成文本也退出直接读取，可以同时给视觉与文本历史设窗口，而不是只淘汰视觉、让文本K/V无限累积：保留少量sink、较长近期文本和较短近期视觉，把仍可见的信息作为流式条件。这样总保留状态在固定token化/分辨率下有界，却丢掉了早期原图与旧叙述，并不保证未来任意问题都有充分证据。[StreamingVLM的受限v1](https://arxiv.org/html/2510.09608v1)用overlap视频块内的全attention监督近似适配该读写规则，部署另移位RoPE坐标保持范围；近似训练可见性和位置重映射都不是原全历史模型的无损KV复用。其体育视频caption、reference-aware模型judge和单H100的8FPS只给受测人口的质量/延迟取舍，VideoMME持平、部分窗口或去sink反而更好，不能宣布永久记忆或所有任务无损。视频/ASR与合成审校、SFT、视觉编码、RoPE/cache更新、全部在线生成和独立任务回归均计费；精确旧事件回看或输入支持失配时，保原视频检索/回读、更大窗口或重新prefill，不让有限caption胜率替事实或ServingSLO签字。

<!-- source-family:SF-2025-ARXIV-2510-09608 -->

流式观测的写入窗口还可与事后查询窗口分开：新visual tokens只读取近期chunks，以持续处理新帧；query到来后再从保留的旧chunk archive选择稀疏历史，读取其K/V。[受限双可见性分支](https://arxiv.org/html/2606.19849v1#S3)因此不让近窗口自动拥有删除全部旧视觉的权限，训练可见性、query检索规则与部署淘汰身份须匹配。选后attention有界，并不使archive、全历史相似度搜索或总缓存变常数；pool/drop也可能先丢掉检索所需细节，旧chunk被召回不证明包含完整事件。应分别验新帧ingestion、远期证据覆盖、query响应和时间定位，不能用可重叠stage模型的最高FPS签回答吞吐；从完整query提交后开始的TTFT也不含收帧、排队与积欠追赶。采集/等待、视觉编码、drop/archive/检索、适配训练与完整问答/回归均付费；chunk增大会迁移瓶颈，较强压缩仍有反退。旧事件、细节或端到端预算失配时，保原视频/较大直接窗口、更宽检索与重新prefill，不由小近期窗口或高稳态FPS批准无限历史充分和实时SLO。 <!-- source-family:SF-2026-ARXIV-2606-19849 -->

事后到达的 query 查旧 K/V，与已经到达的 query 等待后续输入，是两种不同的读时序。若任务允许延后提交，并允许早到的位置读取后文，[Attendre 首版](https://arxiv.org/html/2401.04881v1#S3.SS2)把尚未计算的查询放入 Q 池，把新输入的 K/V 写入另一池；早到的 Q 出队时只读已到达、仍保留且任务允许的 K/V。因果生成仍不能读未到的输入，也不能用后文改写已提交的输出。双池都有界，仍要支付检索、逐层累积的等待和输入结束时结清剩余查询（flush）的成本。不能等但允许局部回答时，立即用当前可见窗口；必须拿到完整证据而窗口留不住时，等完整输入后再编码。 <!-- source-family:SF-2024-ARXIV-2401-04881 -->

### Context Anchor 从 Passive Sink 演进为独立状态轨道

只保最近 K/V 的滑动窗口在局部依赖占主导时，能用固定容量持续解码；但对原本以全注意力训练的模型，逐出起始位置可能让困惑度突然上升，即使最近窗口的槽数没有缩小。[StreamingLLM 首版的同容量对照](https://arxiv.org/html/2309.17453v1#S3.SS1)把 1024 个缓存位置中的 4 个留给输入开头，其余留给近期 token，不改基座权重。把输入开头改成四个换行符再计算，受测文本的困惑度也能恢复到相近水平；这说明保留的是模型用惯的注意力落点，不一定是携带任务规则的语义前缀，也不意味着可以直接替换已经算好的 K/V。淘汰中段后，[相对位置按当前缓存槽重建](https://arxiv.org/html/2309.17453v1#S3.SS2)：RoPE 路径保留各层旋转前的 K，在读取时付出按紧凑位置重新旋转的代价；ALiBi 则按这些位置重算距离偏置。这改变了原序列的距离，也没有重算保留位置的历史隐状态，因此不是全量注意力的精确实现。[长流语言建模与近邻问答](https://arxiv.org/html/2309.17453v1#S4)只支持模型持续处理新输入，不证明能回读已淘汰的证据；需要精确远程访问时，仍要保有较长的直接窗口或可检索的原文。 <!-- source-family:SF-2023-ARXIV-2309-17453 -->

相同的缓存可见范围不要求相同的位置计算。[LM-Infinite v1](https://arxiv.org/html/2308.16137v1#S4)也只保留开头与近期窗口，却对不与近窗重叠的保留首段，把超出训练范围的查询—键距离封顶，近窗保持原距离；分数合并后只做一次 softmax。这与按紧凑槽位重编号不同，也不让被淘汰的中段重新参与计算。合成远距回忆随距离仍可能退化；需要精确原文时，保留直接可读的历史或另走可信检索。<!-- source-family:SF-2023-ARXIV-2308-16137 -->

BOS/attention sink 可自然聚合全局信息，却不保证它保存的是当前 query 所需 evidence。硬替换 BOS 会破坏原
计算，静态融合又固定强度；另一分支保留 causal self-attention，同时在少数层用 cross-attention 更新独立
anchor state。它新增 source/context identity、anchor freshness、injection-layer contract、malicious-context
amplification 与 KV/cache compatibility。短 Context、原生 long-context training 或 RAG 已能提供精确证据时，
不需要额外 anchor。SinkTrack 仅提供 Experimental evidence，不证明 dual-track anchor 普遍优于原生 Attention。

attention sink 还可能不是某个特殊 token 的语义需求，而是多层算子共同制造的结构性不平衡：value aggregation 的方差差异、FFN 中少数 super-neuron 与维度尺度分化，会让部分位置成为低成本的剩余注意力落点。受控干预能制造或移动 sink，head-wise RMS normalization 也能削弱作者设置中的现象，但这仍是条件性机制假说，不是“所有 sink 都由同一原因产生”的证明。把它当作诊断，可要求同时观察 head/position 方差、异常维度与长程任务质量；把 normalization 当作 actuator，则要重新验收训练稳定性、KV 兼容和真实 retrieval。证据不匹配或收益不覆盖结构变化时，保留 BOS/anchor、训练分布调整与普通 attention baseline。

<!-- source-family:SF-2026-ARXIV-2605-06611 -->

窗口内的归一化还有一条不同于保存内容anchor的分支：加入可学习的sink分数，只进入softmax分母而不提供Value，使本次读取不必把全部注意力质量分给当前可见内容。它不是新增一个保存历史的KV token，也无法找回已经滑出窗口的信息；与global attention交错时，局部层的窗口上界更不能当成整个模型的常数KV上界。[固定发布版的必要对照](https://raw.githubusercontent.com/XiaomiMiMo/MiMo-V2-Flash/65f0e73804b030611b74235ddad9dc4ad1a6a586/paper.pdf)在32B dense模型中显示小窗口去掉sink后退步、加入后恢复，但更大窗口并非全指标更好，不能转授最终MoE或任意长上下文；regularization仍是解释假说，不是统一因果定律。额外参数、训练适配与kernel归一化路径都须计费，并独立验收长程检索和生成质量；历史信息不足、数值实现不兼容或质量回归时，保留原attention、更大窗口、BOS/anchor或显式回读，不由分母的一份质量替缺失证据背书。<!-- source-family:SF-2025-XIAOMI-MIMO-V2-FLASH-SINK -->

### Conditional Attention 的路由粒度必须匹配执行粒度

固定 full/local/sparse layer 配置可预测、易编译，也让所有请求共享同一 KV contract；它的边界是不同 prompt
需要的远程依赖并不相同。Prompt-conditioned router 可以在 Prefill 读取边界表示，为每层选择 Full 或 Sparse
Attention，并让 Decode 固定复用该 route：

```text
prompt + model revision
→ layer-route vector
→ KV retention / sparse-kernel plan
→ Decode reuses immutable route
```

Head-level route 更细，却容易造成同一 kernel 内不规则 memory access；layer-level route 损失表达粒度，但更容易
整体跳过远端 KV traffic。Route vector 必须进入 prefix/KV/cache identity；tool result 追加或 Context mutation 后
要定义延续、重算或 fallback。固定配置在 batch 规整、graph capture、cache sharing 或 calibration 不可靠时仍然
合理。Flux Attention 的作者结果只覆盖特定模型、A800、batch 1、BF16 和 sparse kernel，不是 production goodput。

不做在线selector时，也可把稀疏连接的变化预先固定在层序中，而不是每层都保同一窗口。将局部neighborhood中相同索引的tokens组成非连续Scatter组，再用另一份Gather分组重连这些通道，可在少数层之间提供中继路径；它分配的是通信机会，不证明模型一定传递或正确组合所需证据。[受限静态relay设计](https://arxiv.org/html/2610.34056v1#S4)的两层全可达依赖抽象partition与重叠条件，不能转授任意长度、因果mask或实际网络；固定局部neighborhood大小R（即Scatter组数）时，Scatter为N²/R，不能把所有分支都称线性。

执行端可让一组query共用可规则计算的local-to-global索引函数，将所需非连续K/V加载后密排计算；函数仍可依当前query的局部索引，不意味着所有query读同一集合。原position、mask、分组/层序与packing必须共同保存，结构化加载也付费。图像使用Scatter/Gather交错，语言实例则是少数隔块层与window/sink交错、只Prefill稀疏而Decode仍dense，不能拿语言检索替图像relay或自回归生成质量背书。适配/蒸馏、索引/搬运与完整生成回归都计费，纯attention倍率不等请求SLO，受测teacher-forced检索和多数SCROLLS任务仍低于原dense；可达、质量或净预算失配时，保较宽窗口/原dense、已验静态布局或动态selector，不由静态或global reach名称批准无训练热替换和无损长期证据。<!-- source-family:SF-2026-ARXIV-2610-34056 -->

#### Sparse Attention 的 Block Size 也是 Per-head 路由状态

固定 block size 让 layout、kernel 和 KV contract 可提前编译，在 head 行为近似时效率稳定；不同 head 的远程依赖与局部密度不同时，同一粒度会让部分 head 过算、部分 head 丢失上下文。adaptive branch 为每个 head 选择 block size，并让 route、mask、kernel/layout 与 KV retention 共同进入 execution identity，而不是把算法稀疏率与可实现速度分开报告。

细粒度选择减少无效 attention，却增加 route metadata、kernel fragmentation、负载不均和编译缓存；错误路由还会造成不可恢复的信息遗漏。上下文短、head 差异小或硬件只优化固定 tile 时，统一 block 仍更合适。`arXiv:2605.12110v1` 的 §2–§4 与结论只支持作者模型、kernel 与硬件，不能把 headline 稀疏率直接外推为端到端 serving 加速。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12110 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20813:start -->
固定 selector 可以省去在线路由开销，却会在上下文结构变化后持续使用过期列。周期刷新 column-sparse
Attention 的 selector state，是在静态稀疏与逐 token 重路由之间增加 cadence：刷新间隔较长时摊薄选择成本，
较短时更快跟随依赖漂移。代价是 selector revision、刷新 kernel、编译 layout 与 KV retention 必须共同版本化，
刷新瞬间还会造成负载波动。作者模型与 kernel 的结果不证明通用长上下文收益；selector 不稳定、刷新成本过高
或质量 Gate 失败时，应回退固定 sparse pattern 或 full attention。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20813:end -->

### 从固定访问图到可训练选择器：同时约束语义与硬件

选块分辨率与矩阵执行的复用粒度可以分开。若粗块只是为了让一组 query head 复用同一份 KV，缩小块会同时伤到这种复用；但若主 attention 本身已由更多 query head 共享 KV，资源不足的那一侧就变成如何稳定地给细块打分。[MiniMax MSA2 的组件论文](https://arxiv.org/abs/2612.07395v1)另设稀疏索引头，按跨索引头可比较的分数给 16-token 块排序，主 attention 再读取所选 KV；索引器的表示与主 attention 的 KV 不互作真值。论文与较早模型报告中的两层前瞻也不是细粒度本身的收益：前瞻减少等待，错误选块却会漏读，索引计算和训练端的代价仍需单算。组件 attention kernel 的 TFLOP/s 不能换算成服务吞吐或通用正确性。<!-- source-family:SF-2026-ARXIV-2612-07395 -->

固定块连接容易排布 kernel，却不能根据当前 query 改写可达集合。动态选择也不一定要另训一个 router：[MoBA 原报告 §2.2–2.3](https://github.com/MoonshotAI/MoBA/blob/28458cc7909e1f15f4a66e7112b9123a63002e7d/MoBA_Tech_Report.pdf)先用每个已结束块的 key 均值和当前 query 打分，再读取排名靠前块的原始 KV；当前块单独做 causal attention，避免块均值让 query 间接看到未来。远处各块与当前块共享同一个 softmax 分母，精确的是**选中支集内**的 attention，不是完整历史上的 dense 结果。由于没有独立的门控参数，full 与 sparse 路径可以共享模型参数，并在训练阶段或层之间混用；参数兼容不等于训练外直接替换后仍有相同质量。

块越大，打分和搬运越容易批量化，但稀有相关 key 更容易被块均值稀释；细块改善选择分辨率，也增加候选评分和调度。作者在匹配训练的长度外推中观察到长尾仍可退化，单 attention kernel 的收益也不能用来批准压缩 KV 驻留或推断服务 SLO。这里选择的是**本次读取**，不是永久删除历史；当关键证据的覆盖或小批量净成本不达标，仍保留更宽的读取预算或 dense 路径。<!-- source-family:SF-2025-ARXIV-2502-13189 -->

固定 mask 与 prompt-conditioned routing 决定读取范围；若希望选择器随模型一同学习，就还要约束训练和访存。Native Sparse Attention（NSA）给出这一分支的具体机制。它不是在已训练 dense model 上临时剪掉
KV，而是在训练中并行学习三条路径：压缩 block 提供 coarse global summary，query-aware
selection 保留细粒度远程信息，sliding window 负责局部模式；选择粒度又刻意对齐连续
memory block、GQA/MQA 的 KV sharing 和 Tensor Core 执行。它解决了两类旧边界：post-hoc
sparsity 可能偏离训练分布，随机 token 选择即使减少 FLOPs 也可能因不连续访存没有实际
加速。新增成本则是 selector/gate 的训练、专用 backward/kernel、稀疏模式校准，以及选错
远程 block 时不可恢复的信息损失。

有三路 attention 并不等于选块算法已经定义完整。压缩窗口可以彼此重叠，选择块则是随后实际读取的区间；必须先定义哪些压缩窗口产生分数，再定义一个选择块从哪些窗口聚合。漏掉第一个完整窗口或把相邻窗口的方向写反，都可能改变 Top-k，而不是同一模型的无害内存重排。[NSA v1 到 v2 的公式纠错](https://arxiv.org/html/2502.11089v2#S3.SS3)说明为什么要把坐标映射、边界 mask 和 GQA 组内的聚合次序列入 selector 的一致性检查。仅凭修正文档不能确定越界实现；移植时以与目标模型匹配的参考路径核对起始区间、部分块及候选排序，未闭合前保留已验证实现。

在保存全部可寻址KV的分支中，还可问每块summary丢掉了哪一阶query响应，而不只把selector当黑盒。令q已吸收attention scale，块的精确未归一mass是 `sum exp(q·k)`，读取全部keys才能算准；等长L块的log-mass二阶展开包含共同的logL、均值项 `q·mean(k)` 与协方差项 `qᵀCov(k)q/2`。[COBS的受限机制研究](https://arxiv.org/html/2607.09052v1#S5)把每块key协方差压成低秩/子空间descriptor后缓存，Decode用它估计mass；GQA先按各query head自己的总mass归一再聚合打分，随后读所选原KV，因而summary独立于未来query但评分仍能反映块内分布。该选块准则放松了value差异、忽略部分head权重与GQA非线性惩罚，不是任意输出误差的精确最优。协方差二次项恒非负，不能表达偏斜方向，高rank会误抬distractor块，作者multi-key实验反而退步；约1.2B、RULER式SFT与NoPE差异也限制对照。descriptor构建/量化、读流量、选块及真实kernel/完整任务回归都付费，较少KV读取不等端到端加速；质量、rank或净预算失配时保较低rank、更宽远程预算或dense读取，不将精确mass oracle的能力转签给近似selector。<!-- source-family:SF-2026-ARXIV-2607-09052 -->

原生三支路也不必在每一层同时执行：可以把局部window与远程compressed/selective读取分给交替的层，把少数远程层的选择预算加宽；局部层保存近期状态，远程层仍保留可寻址历史及压缩代表。这是需要共同训练的路径分配，不是对旧checkpoint临时删去某条支路。[ASA的受限分支](https://arxiv.org/html/2511.00819v1)还区分两类表示：局部使用latent读写，远程选择则让多个query heads共享K/V投影，以适配分组压缩和选块。Layer placement、window、latent维/共享映射、位置与选择支持因而共同定义模型身份，不能由“交替一半层”直接推全模型cache减半，更不能由局部窗口批准删除远程历史。<!-- source-family:SF-2025-ARXIV-2511-00819 -->

相邻query复用首query的选块结果，可以让kernel沿sequence维切分、摊薄选择和访存，但它也改变了各query实际可读的集合，不是同一稀疏算子的免费重排；原位置与causal mask仍须保留。拆层、latent表示与这种共享选择应分别验质量及净费用，直接删支路的退步不能替代重新训练的对照，平均检索/长文分数更高也仍可伴个别任务反退。全部历史与代表驻留、投影、选块/gather、专用前后向、训练适配及完整生成回归都计费，单kernel前后向倍率不签同质量请求SLO。远程证据、因果支持或净预算不合时，保原三支NSA、较宽远程预算或dense/fixed-hybrid，不因共用latent、较少KV或层序规则就批准无损转换与普适最优布局。

可训练selector也可以只附着于冻结dense模型，而不与backbone从头共同训练；此时“选得对”还不等于输出概率可直接决定读取预算。[受限selector对照](https://arxiv.org/html/2606.22874v1#S2)在全key上匹配KL时出现过尖分布，自选top-K支集内重归一训练则给出不同shape；这只是所测分布的经验边界，不是支集外校准证明。若再把每block最大score经softmax后按top-p取集，所累积的是selector的block分布，不是原Attention token质量之和，sink/recency与最低预算也须显式保留。该分支减少Decode读取，却仍保存完整backbone KV并新增selector cache，Prefill仍dense；量化selector可省memory却因dequant损延迟。额外训练、打分/排序、双cache与全部生成回归均计费；shape、关键证据覆盖或净预算失配时，保留固定top-K、保守稀疏或dense，不由低KL或高p批准无损读取和生产SLO。<!-- source-family:SF-2026-ARXIV-2606-22874 -->

若 indexer 本身仍读取全部 keys，最终 sparse Attention 的少边数不保证整体 subquadratic。另一条分支递归压缩 key chunks，以少量 learned reference queries 近似每块的注意力质量，再从树顶逐层 top-p 展开，最后对到达的原始 KV 做 Attention；它保存可寻址历史，不是把原文全部替换成不可回读的 summary。[ZHA v1 III–V/VII](https://arxiv.org/html/2610.42112v1#S3)只训练冻结 backbone 之外的参考 queries，却把新的质量预算移到了树层之间：固定每层 p 会使累计保留质量随 p^L 衰减，直接提高到每层 p^(1/L) 又可能让高层接近全选，失去渐近稀疏优势。如何随深度分配预算依赖实际数据的相关结构，不由树形本身保证。

这一分支还增加建树、逐层打分/排序、串行 launch、低并行度和完整 KV 驻留费用。作者检索质量只在有限模型及至 256K 的范围验证，NoPE 模型存在明显反退；百万至十亿长度的速度是 batch=1 单层 Attention 子系统的 roofline 外推，没有优化 kernel 或同长度质量实测，不能视为有效窗口或端到端服务收益。层级误差、关键证据覆盖或净成本不合格时，保留单级选择、更保守预算及 dense 回读，而不以预测指数替代真实质量与延迟验收。<!-- source-family:SF-2026-ARXIV-2610-42112 -->

每层共享 pooler 的 KV 树可采用另一读取方式：[RecSA](https://arxiv.org/html/2611.07232v1#S3)让未选子树 summary 与选中 exact tokens 在同一 softmax 中竞争，并按本层候选列表编码相对 RoPE。固定每层 k 时 O(log L) 只界逐 query 选择/读取，不消除全 KV、建树或 Prefill 总费；summary 失真和真实长距任务须另验，极长 host-transfer 倍率不是纯 HBM 收益。训练、树维护与全部 kernel 仍计费；支持或净收益失配时增大展开量或回 dense，不由树结构批准无损历史。
<!-- source-family:SF-2026-ARXIV-2611-07232 -->

淘汰决定也不必在token刚生成时完成：近期K/V先留在sliding window，等局部右侧tokens已经生成、仍同在窗口时，再由按head的轻量CNN读取其pre-RoPE K/V并评分；移出窗口前才将选中项转交远期稀疏cache。这是在已有信息上延迟决定，不是因果解码偷看尚未生成的未来。[laLTE的受限分支](https://arxiv.org/html/2510.20787v1#S3.SS1)还把训练中的soft密度惩罚与推理的hard容量上限分开：前者鼓励保留少量项，却不保证任意输入下的界；后者仍需top-b替换和明确的最差情况退路。Cache若存post-RoPE keys，评分前须恢复对应坐标，环形窗口、稀疏compaction与两次读取的重叠mask也要共同维护。与线性状态按层混合只提供另一条历史通路，不让被淘汰细节自动可恢复；部分检索任务仍低于完整Attention或纯线性基线。额外CNN、训练、逆旋转、搬移/替换和双状态回归全部付费，单H100固定batch的hybrid-layer计时不是整模型端到端或服务SLO。局部上下文、容量或质量失配时，保完整KV、更大窗口或已验固定hybrid，不由渐近线性或少量保留项批准无损历史。

<!-- source-family:SF-2025-ARXIV-2510-20787 -->

DeepSeek Sparse Attention（DSA）展示另一种迁移起点：在已有 MLA 模型上
先以 dense Attention distribution warm up 一个轻量 indexer，再进入 sparse continued
training，让每个 query 只读取 top-k latent KV entries。它说明“原生稀疏”不只可以从头
预训练，也可以通过受控迁移进入既有 checkpoint；但迁移依赖 teacher distribution、长序列
continued-training 数据和专用 kernel，不能从单一作者模型外推成所有 dense model 都可低成本
转换。

稀疏选择器本身还需要明确 gradient ownership。若 auxiliary objective 能反向修改作为 teacher 的
主干分布，模型可能通过移动目标而不是提高 selection recall 来降低 loss。一条更可审计的分支让
dense/Main Branch 拥有语义分布，让 Index Branch 只接收 stop-gradient teacher signal；先以 full
Attention warm up selector，再让它接管主数据流。到执行层，GQA-group shared、block-level selection
用较粗粒度换连续访存，KV-outer loop 则反向收集选择同一 KV block 的 queries，并对热门 block 做
CTA 拆分与 two-phase softmax combine。于是完整契约是：

```text
teacher distribution ownership
→ selector warm-up and migration boundary
→ GQA-group / block selection granularity
→ KV-outer reuse and hot-block load balancing
→ end-to-end Prefill / Decode evidence
```

这条路线降低 selector 与 gather 的不规则性，却新增 block 内无关 token、不同 query-head 需求被合并、
selector miss 静默传播、workspace 与专用 kernel portability。MiniMax Sparse Attention 的作者实验只在
其 109B/6B-active、matched-token training 与所披露 H800 microbenchmark contract 下支持这种联合设计；
当前 artifact 的 SM100 contract 不能倒写成历史实验条件。短 Context、严格 exactness、无法 continued
training 或缺少匹配 kernel 时，Dense FlashAttention 仍是合理分支。

块级选择之外，还可先改变稀疏模式落在哪些物理块：在位置编码完成后的Q/K上估计重要key，保持K/V成对，在短段内将分散的重要key聚到较少block，再执行稀疏attention；输出若重排query，还须逆置换。[PBS-Attn的受限分支](https://arxiv.org/html/2510.21270v1#S3)中，未裁剪attention的置换恒等不等近似selector无损，原位置与因果mask必须随索引保留，段内不能直接套置换后的普通三角mask。段越大可能聚得更好，却增加不能跳过的对角范围；last-query-block的重要性估计也可能漏掉其他query需要的证据。有限H100长context实验只替prefill，decode未改，256K TTFT的作者峰值还使用TP2，不是所有长度/并发下的服务加速。排序、重排、mask/selector、原始与重排布局驻留和完整质量回归均付费；因果资格、selector recall或净成本失配时，保原布局、较细段或dense，不把逻辑稀疏度等同可执行tile节省。

<!-- source-family:SF-2025-ARXIV-2510-21270 -->

无法继续训练模型时，还可只更换 query-aware selector，而不假装它学会了 dense teacher。一条 post-hoc hash 分支把 key 在每张表硬分配到一个 bucket，query 则经连续投影对多个 bucket 给出 soft probability；对每个历史 key，聚合其 buckets 的 query probability 并乘 value norm，再以 graded score 选 Top-K。它用软 query 消除单个 hard-hash 边界的一部分不连续性，让相邻 bucket 也能参与排序；但 value norm 加权与有限 hash tables 只是候选读取规则，不是原 QK softmax mass，也不证明任意 trained KV 上 soft selector 更好。

这个接口仍为全部 $N$ 个 keys 计算聚合分数，省下的是后续读取而非免除历史扫描，hash metadata、建表、prefill 与 gather 也要计费。其角核理论使用随机采样聚合及分布假设，不等于实际 deterministic Top-K；原文最终 attention 权重的伪码与文字不一致，因此这里只采用 selector 接口，不补造最终 weighting 或授 dense exactness。作者 A100/H200 上单层 batch-1 decode 测量不证明 LLM 端到端加速。选择质量或总成本不合格时，保留原 selector 或 dense；若需要降低扫描本身，再考虑下面的层次索引，而非把 hash 排序称为 sublinear retrieval。<!-- source-family:SF-2026-ARXIV-2602-06283 -->

选择器本身的扫描仍随历史增长时，可将 pooled keys 建成由粗到细的 pyramid，每层只展开上一层保留的 bounded Top-K 候选，再在 leaf 对原始 keys 计算 LSE 并读取所选 KV。固定预算、branching、block size 与模型维度时，训练／Prefill 对全部 N 个 queries 的 routing 成本为 O(N log N)，单步 Decode 的缓存更新和 routing 则按 O(log N) 摊销结算。首块、前块和当前块的强制保留及祖先路径要独立处理 causal eligibility，不能让包含未来 keys 的 summary 参与 ranking；最终 attention 仍执行自己的 causal mask。

Leaf 分数精确不修复 ancestor pooling 漏选，所选原 KV 上的精确 attention 也不等于 dense；离散候选的梯度保持固定，不应称直接训练选择决策。层次 metadata 与不同 query 的 tile 复用增加成本，作者短 context 的单层 BSA 反而更快，长 context selection 计时排除了所选 attention 且硬件未披露；forced-block overlap、Top-K reference mass 与真实任务质量又是不同分母。质量或成本失配时，增加预算、退回单层 selector 或 dense；不能由条件复杂度和 selector 倍率推生产 SLO。[PISA §3–4／Appendix B–D](https://arxiv.org/pdf/2609.31093v1) <!-- source-family:SF-2026-ARXIV-2609-31093 -->

Pool 的漏选还可能来自位置编码而不只是摘要容量：block 内内容近稳定时，RoPE 的相位旋转使跨 token 均值按频率衰减，局部位置信号与较慢变化的内容分量不能默认保有相同比例。[一条无需重训的选择分支](https://arxiv.org/html/2602.08426v1#S3)分别对高、低频 band 的 pooled Query/Key 评分，用各 band 相对全向量的 RMS 比例调整温度，再取两张 Top-P mask 的并集；band 可以重叠，温度也只是选择校准，不恢复已经消失的信息或证明 dense 等价。只放大近零高频还会放大噪声，因此 block size、频段、阈值、真实 density 与任务质量要共同验收。有限 long-context 对照仍有检索质量退步，attention prefill 的加速不包含完整 serving；额外评分、mask union、tile overfetch 与校准漂移均付费。内容不满足近稳定条件、关键证据漏选或净延迟不合算时，保留更细粒度、原 selector 或 dense 回退。<!-- source-family:SF-2026-ARXIV-2602-08426 -->

从实现角度看，这条分支用低频的平滑block估计与高频的局部变化共同提名候选，尝试降低逐token选择开销；代价是frequency split、energy calibration、实际union density与RoPE variant都进入兼容状态。位置规则稳定、选择开销不值得支付时，固定block/window仍更简单；作者单卡Prefill结果不能外推到Decode、其他RoPE scaling或任意GPU。

层次 key 索引不是减少全历史评分的唯一方式。若 hybrid 模型已维护顺序递归状态，可以让它的累计表示提供 span-search key：query 先只评分固定 stride anchors，再对选中的连续 span 读取原 KV，最后用 selected-span search scores 的 softmax 合并输出。在 stride 间距与 span extents 满足覆盖条件、候选 span 家族共同覆盖全部 eligible keys 时，没有 token 被固定 pattern 永久排除；top-k 实际读取仍可能漏掉证据。令 \(T\) 为序列长度，两级方案若每 query 的 search 为 \(O(T^p)\)、span 读取为 \(O(T^{1-p})\)，总成本为 \(\max\{O(T^{1+p}),O(T^{2-p})\}\)，理论平衡 \(p=1/2\) 得到 \(O(T^{3/2})\)，不是免费 dense 等价，也不是任意层数搜索都已实现。<!-- source-family:SF-2026-ARXIV-2601-18401 -->

这种分支减少评分与读取计算，却不删除完整 KV；离散 top-k 不求导，只有本轮选中的 span 经过 soft gate 获得梯度，未选证据可能长期缺乏 credit。Routing 冗余和长度课程增加预算、减轻失败但不消除。[受限 feasibility 实验](https://arxiv.org/html/2601.18401v1)在 Nemotron-30B-A3B、单 B200、batch 1、32K chunk 下展示 10M 执行可行，质量只用训练 4K–64K 后的 NIAH 至 256K 检查，仍有失败，不能把最大运行长度当 effective context。短 Context 不偿 kernel 开销、router 漏检或无法再训练时，保留 dense、更宽 selector 或明确原文回读；效率与质量各自验收，不用结构可达签发正确率。20 步 Decode 吞吐与未披露精度也不能认证生产 SLO。

### Selector 可以进入 Forward，但必须显式承担语义责任

Teacher-distilled index branch 把 dense Attention 留作语义 owner，便于校准和迁移；另一条并存分支让
selector 直接进入 Attention forward。对每个远程 chunk，不再只用 mean/max pooled key 给出一个被 hard
top-k 丢弃的分数，而是学习近似 chunk LogSumExp mass 的 summary，并先在 chunks 间分配 mass、再在 chunk
内对 tokens 归一化。由于 chunk score 参与最终 attention output，next-token LM loss 可以直接训练 selector。

这不会把近似 selector 变成 exact full attention。Landmark/query calibration、HoPE/position rule、chunk
size、top-k、local window 与 sparse kernel 必须随 checkpoint 版本化；漏选 chunk 仍是不可恢复的信息损失。
将相邻 queries 的候选 chunks 合并加载可以提高 Tensor Core 利用率，却会引入 union overfetch。短 Context、
严格回读、无法 continued training 或缺少匹配 kernel 时，dense attention 或 teacher-owned selector 仍更合理。
这条分支当前只在作者披露的 345M、1.4B、OLMo3-7B、指定训练 recipe 与单 H800 batch-1 inference contract
下得到验证，不构成通用长度或性能保证。

Selector 的监督还会决定它究竟模仿“Attention 看过哪里”，还是学习“有限预算下什么对任务有用”。用 dense-attention ranking 作 teacher 容易迁移且便于校准；把连续 gate 注入 attention logits，则可让最终 LM loss 直接训练选择器，避免相似度与 task utility 错位。后者获得端到端 credit，却把 selector miss 直接带入模型语义，并新增 pooled summary、稀疏 kernel 和 continued-training 依赖。预算宽松或 exactness 优先时，teacher-owned selector 与 dense fallback 仍应保留。

<!-- source-family:SF-2026-ARXIV-2609-13141 -->

分层selector还可与跨层producer共享：在中间层把chunk编码成summary与KV，上层复用这份memory，各chunk内部先归一，再按检索score混合输出，而非把所有选中tokens拼成一次softmax。[HSA的受限分支](https://arxiv.org/html/2511.23319v1)让local窗口与共享全局支路共同训练；先短窗口/较广HSA，再改变窗口与检索预算，所述梯度竞争仍是解释假说，不是已隔离的唯一因果。TopK索引离散，选中score有梯度不使漏选项连续可导；共享与窄KV也限制各层独立表示。双向chunk producer的完成时钟必须另核：原floor边界未排未完成块，最终读取mask不能消除已混入的未来信息，此处不认证原实现泄漏或提供可直接执行的causal recipe。应绑定producer层/块范围、真实可见性、归一与共享KV、训练阶段和局部/检索预算，分别验自然长文、回取与原能力；合成copy改善仍可伴语言建模退步。全部encoder/summary、TopK检索和驻留、长训/SFT及独立causal与质量回归均付费，operator较快不等整模型净速。可见性、召回或预算未闭时，保合法完整历史、已验selector或dense/固定hybrid，不由大可接长度与共享memory批准有效context和生产SLO。
<!-- source-family:SF-2025-ARXIV-2511-23319 -->

可训练选择器还可以先学习连接的距离几何，而不是先得到每对完整相似度。分别让位置编码后的 query 与 key 选择局部、中程或全局 regime，再用双方分布组合出 pair-dependent decay，作为 attention 的额外 bias；只有双方都选 global 的连接保持不衰减，单侧 global 并不自动否决局部选择。这样可在计算 dot product 前提出访问候选，但soft训练仍需全pairs，有限decay floor也只是衰减而非删除。

将分布投成 top1、将有限tail硬截断、再让kernel只执行选中tile，是三次不同的变化。作者top1质量对照仍使用dense计算及非零floor，不能证明硬稀疏输出或速度；小nominal reach也不直接认证discarded attention mass。双路由、metadata、tile overfetch与kernel成本要另计，有限LM对照保留top1退步及更强cost压力反退。无法维持任务质量、分布漂移或缺匹配kernel时，保留soft/dense或更宽访问图，不从learned geometry推Serving加速。[方法与条件反例](https://arxiv.org/html/2609.31261v1) <!-- source-family:SF-2026-ARXIV-2609-31261 -->

### 无法重训 Target 时，Draft 只能提供稀疏候选

直接由 target model 计算 dense attention 最容易保持原模型语义；当长上下文 pair compute 成为主瓶颈，可以复用较便宜 draft model 的 attention 作为 target 稀疏 admission mask，再只计算被选中的 target attention。这里 draft 只拥有候选连接，target projection、target KV 与最终输出仍是 authoritative state：

```text
draft attention pattern
→ bounded sparse candidate mask
→ target Q/K/V computation on admitted pairs
→ target-owned output
```

这种路径避免重新训练 target，却引入 selector false negative、draft/target 分布漂移和稀疏 kernel 成本。mask 未覆盖关键 token、draft revision 不匹配或稀疏度不足以摊销控制开销时，应扩大候选集或回退 dense attention；作者速度与精度结果只属于其披露模型、长度、稀疏度和 evaluator，不能外推为通用长上下文收益。

<!-- source-family:SF-2026-ARXIV-2605-15508 -->

如果不愿把候选之外的权重直接归零，可以把归一化和乘 V 分两步近似。[HyperAttention](https://arxiv.org/html/2310.05869v1#S3)先精算大项对 softmax 分母的贡献，再采样估计余下行和；随后以 V 各行的平方 L2 范数为权重另行采样，近似整个归一化注意力矩阵与 V 的乘积，不是只近似尾项。给定掩码，概率谱误差界要求行归一化后的最大列平方 L2 范数、去掉大项后未归一化行和的最大/最小比和误差参数满足定理条件。掩码有多少非零项、找掩码要花多久，另决定能否实现近线性总时间；“只算少数项”不自动满足这些条件。谱误差也不保证答案不变：所测 ChatGLM2 的 LongBench single-QA 随末端替换 0、14、28 层从 80.63 到 71.32、27.07。应同时验候选发现、两段估计、端到端成本和证据敏感任务；近似退步时减少替换层或回退精确 Attention，不由单层计时推出完整服务收益。<!-- source-family:SF-2023-ARXIV-2310-05869 -->

检索信号也可以只改变dense attention相对权重，而不删除历史。一个受限分支先以少数中层heads的partial forward估计token relevance，再用EMA平滑、累计质量和容量上限选集合；完整forward对被选token的所有heads logits加log β，等于把未归一权重乘β，而非把logits整体乘β。[必要机制与同模型反侧](https://arxiv.org/html/2602.22175v1)只支持这种软提升，全部历史KV和dense矩阵仍保留；query/head profile不是真实检索证书，额外partial forward增加decode计算，长prefill稀释的FLOP估计不是延迟/SLO。随机head已有部分收益、非CoT任务也退步；校准漂移、费用或质量不合算时回退原dense或显式retrieval，不能借用稀疏kernel的省内存结论。<!-- source-family:SF-2026-ARXIV-2602-22175 -->

长文读取也可以先按段落组织权重，再单独控制跨段交互，而不把全部token放进一个平面相关性排序：在段内结合relevance与位置提出权重，段间另设结构化调节，仍保留原causal mask。[受限双层attention分支](https://arxiv.org/html/2510.12251v1#S3)改变的是当前dense读取函数，不自动缩小KV或产生稀疏执行；模型attention与段落位置也不是真实证据重要性的标签。权重施加于logits还是归一概率必须明确，缩小负logit的绝对值反可提高其相对概率，不能把所有乘法缩放直接叫抑制。段落切分、提取/排序、相关性模型、归一化与交互矩阵须随checkpoint/context保存，原CDF/退化边界未闭时不补通用recipe。短greedy回答与验证人口的改善不授任意长生成、完备检索或全任务保持；全部提取、排序、额外矩阵与原dense前向仍计费。段落、数值或净质量失配时，保原dense读取、已验单层软权重或显式retrieval，不由更整齐的段结构批准真实相关性、无损与省内存。

<!-- source-family:SF-2025-ARXIV-2510-12251 -->

视频历史还可以在未来问题未知时先压缩，再在问题到达后检索，而不始终保留全部KV供selector重选：按相邻帧特征变化分segment，额外编码按空间位置作时间均值的summary，以通用guidance的query挑选可保留frame-level KV；实际问题只从这份较小bank再选读取。[一条受限流式分支](https://arxiv.org/html/2511.07278v1#Sx3)分开了写入保留与读取相关性，但后来的question不能从已删除KV恢复细节，均值summary也不保事件先后；它是一整帧patch组，不是免费单token，未压缩summary、局部window和代表key都须计容量，bank随segment追加仍增长。跨层各自softmax后用共享累计阈值分预算，还须验离散prefix能否恰达总数；阈值二分会跳过某些整数，不能照印式承诺精确容量或信息最优。应共同保存帧/segment边界与关闭时点、原时间/空间支持、guidance和实际question、每层保留索引、KV/summary版本及位置规则；局部窗口编码与把检出tokens视作连续序列的RoPE重新定位不是原全历史attention的等价，未闭的query获取、merge/尾段和重定位接口不补通用recipe。全部视觉/summary编码、guidance前向、评分排序/索引、bank驻留、读取重定位与最终生成和独立稀有细节/时序回归均付费；未来问题覆盖、原时间支持或净质量预算失配时，保可信原视频/完整KV或显式检索、较保守压缩与同步读取，不由training-free、90%候选帧压缩或较高均分批准完整语义、常数内存、零等待和端到端净速。<!-- source-family:SF-2025-ARXIV-2511-07278 -->

### 选择器的成本如何摊薄：刷新、复用与地址状态

Sparse Attention 还包含两个独立 ownership 轴。第一，谁周期性读取 full history 并刷新 selector；第二，哪些层或 heads 复用该 selector 与 KV。让少数 full layers 同时产出 block scores 与 global KV，再由后续 sparse layers 复用，可以摊薄全局检索；保留 layer-local sliding-window KV 则维持局部 representation。另一分支只让少数 retrieval heads 刷新 token indices，其余 heads 继承选择集合。

在更长历史上，也可以共享一份编码后状态，而不是共享一份已生成的 KV。[MemOnce 的受限分支](https://arxiv.org/html/2611.27973v1#S3)把每个 chunk 压成末段的一小组 hidden states 持久保存；对新查询在近窗上下文中形成 query，只在跨层共用的历史索引上筛一次，再把近期及选中块按时间排序。各全 Attention 层从同一批取回的 hidden states 投影出自己的临时 K/V。于是物理上并没有保留全部原始层 KV，局部层消费合同也没有被共享索引接管。索引和长期 bank 仍随历史增长，检索、装载、投影和召回误差都要算；作者百万 token 配置中的活跃历史状态小，不等总内存不增长，短窗 prefill 还有反退。只在可接受有损检索、确实摊销长窗成本时使用，近窗可全部驻留或任务要求可回读任意证据时保留 FullKV 或原文检索。<!-- source-family:SF-2026-ARXIV-2611-27973 -->

历史表示本身也可以有明确的淘汰边界。[Neurocache](https://aclanthology.org/2024.naacl-long.50.pdf)把每个旧 token 的中层状态投影进定容缓存。一次近邻搜索后，可沿命中位置补入相邻状态，并把前面若干 token 已取回的候选交给本步的缓存注意层。这里扩大的是已有候选的邻域，缓存中已经淘汰的状态仍取不回来。比较定容缓存与随历史累积的块索引时，需要同时核对淘汰漏读、逐次扫描缓存的费用和邻域扩展后的实际读集。作者的多文档问答对照有低于文本检索的结果，跨文档取证应保留独立的文本证据路径。 <!-- source-family:SF-2024-NAACL-LONG-50 -->

不重新训练 dense checkpoint 时，也可以先校准每个 KV group 的索引接口：把该组已有 Q 投影及其均值作为候选，以 dense 平均 head attention 为目标选 KL 最小者，再用主 K 的 chunk 均值作代表；在线只共享选中的 chunk，实际 attention 仍用各 head 原 Q 与原 KV。[免梯度 retrofit 的必要机制与反侧](https://arxiv.org/html/2611.03200v1#S2)进一步把选中 physical page IDs 直接交给 kernel，避免 gather 新缓冲，却仍保留全部历史 KV，并新增代表 cache，省读取不等于省容量。Prefill 相邻位置共享 query 均值还改变了选择信息集：即使 eligible 交集与 position mask 排除未来 K/V，选择本身仍可能依赖较晚 Q；这是由其公式推得的依赖边界，不能据此认证 strict-prefix invariance、旧前缀 KV 跨 prompt 复用或训练因果性，也不等于完整已知 prompt 的 serving 方法无效。严格前缀合同需另验 causal selector 或不跨位置共享的 G1。其质量与固定输出吞吐实验不是同一完整 Pareto 点：G1 的 budget/cache 设置不同、部分 RULER 未 valid 且 MRCR 有 server-health 失败，build、硬件拓扑和生成变长也影响端到端成本，任务 bootstrap 不替重复运行或 SLO；校准、索引、额外状态与更长输出均须计费。质量、信息集或摊销失配时，扩大 budget、缩小共享范围或回退 dense，不把局部读带宽收益当任意模型无损加速。<!-- source-family:SF-2026-ARXIV-2611-03200 -->

冻结权重中的 `W_K^T W_Q` 几何还可作为不读取运行时 attention score 的候选 admission signal，用于提出哪些 head 更可能承担 retrieval、哪些更适合 streaming。它减少校准 prompt 和在线 profiling 成本，却不把 head role 变成输入无关真值；最终 sparse selection 仍需长上下文任务、输入分布与 dense fallback 验收，multimodal 或 cross-attention 也不能直接继承该分类。

<!-- source-family: arxiv:2608.06849v1; daily-trace: papers/2026/08/10/README.md; semantic-body-binding: frozen-qk-geometry-as-sparse-head-admission-signal -->

```text
global refresh owner: layer interval / retrieval heads
local state owner: current layer or head
reuse scope: block, head group, adjacent layers
invalidation: model/profile/context revision
```

更粗的复用减少 selector 与 memory traffic，却会放大 stale selection、head imbalance 和 index error；更细粒度选择质量更灵活，却增加 irregular gather、专用 kernel 与 metadata。Dense/full+window 在短上下文、实现成熟度或低迁移风险优先时继续成立。

分层筛选是否值得，还取决于每个 rank 实际要打分的历史长度，而不只是请求的全局 Context。粗筛可以省掉大量逐 token 打分，但多一段汇总、筛选和精排，也多一份调度与 kernel 启动开销。[LongCat Sparse Attention 的受限对照](https://arxiv.org/html/2608.01662v1#S4.SS3)在长 Prefill 启用了两阶段索引，而分片后的 Decode 每个 rank 比较的历史更短，保留单级索引反而更合算。上线应按阶段、分片与真实长度分别测这笔账，并检查粗筛漏选；这不是通用的长度阈值，也不表示索引结构缩小了全局 KV 容量。
<!-- source-family:SF-2026-ARXIV-2608-01662 -->

跨阶段共享还要区分“投影源相同”和“KV 数值相同”。一种训练结构让 self-decoder 的 full-attention 层输出成为后续 cross-attention 的投影源：每个 cross-full 层仍用自己的参数重新生成 K/V，Q 来自当前层；再在第二个域中让 sparse 层复用这些 full 层的 KV 与选择结果。这样 prefill 可以在 self-decoder 末退出，后续消费已形成的源表示，而不是为普通 checkpoint 任意删除后层。强制把最近 token 纳入候选，又可用同一选择集合承担局部覆盖，不必另维护 sliding-window 分支。

这用训练时的源/消费结构与 recent-budget 耦合换取更少重复状态，源表示错误也会传播到多个读取层。[HySparse2 的必要方法与对照](https://arxiv.org/html/2609.26368v1)支持这个受限分支，但 GQA/MQA 和 head 维度也有变化，不能把所有质量或容量收益只归因于桥接；部分任务的 forced-window 与 sparse 选择各有退步，FLOPs/KV 计算也不是部署延迟。没有相应训练结构、迁移风险过高或关键 token 未被选中时，应扩大选择、保留独立窗口或回退 full/dense 路径，不能把早退出当作所有模型无损的推理开关。
<!-- source-family:SF-2026-ARXIV-2609-26368 -->

反复执行同一组层还会产生另一种状态重复：权重虽然共享，每个 recurrence 的表示不同，默认仍各存一份 K/V。若训练让残差更新逐步趋近共同状态，可以把最终轮 KV 作为跨轮共享候选，但首轮的输入分布往往最不兼容，需要在后训练中显式暴露末轮 KV 并修复其 residual，而不能只给 cache 指针取别名。[受限 looped-model 研究](https://arxiv.org/html/2610.31633v1)用 stochastic depth 与此类兼容训练支持质量对照；它不证明普通 checkpoint 自动可共享，workload 加速又来自另构造的循环代理模型。适配训练、质量回归、缓存布局和完整运行状态均计费；首轮或任务质量失配时应保留独立 KV 或减少循环，不从固定参数量推固定推理内存或生产吞吐。<!-- source-family:SF-2026-ARXIV-2610-31633 -->

共享selector还可以扩展访问的依赖深度，而不只增加当前query的一跳预算：先保存full layer选出的前驱索引，再沿这些位置的原前驱继续遍历，让后层从同一源KV中读取整条候选链。[受限multi-hop分支](https://arxiv.org/html/2610.25250v1#S3)因此保原KV和图，接收层只另生query，不在每hop重写全局记忆；访问宽度相近也不等依赖深度相同。特殊编码/有限精度下的函数组合构造及短synthetic学习支持这条机制，不能外推自然LM、任意checkpoint或本文存在口径冲突的通用容量下界。固定hop/width才保额外集合对序列长度有界，hop数增大仍会扩遍历与候选；原full attention、全长KV、索引/gather、训练和任务回归都付费，未测kernel不授实际加速。图选择、长链质量或执行预算不合时，保较浅访问、扩大可信支撑、原共享/window或full路径，不从理论可构造批准已学会精确多跳。<!-- source-family:SF-2026-ARXIV-2610-25250 -->

复用还可以跨相邻 Decode 时间步，而不只跨层或 head。先按当前 query 选 blocks、再在其中选 tokens 的同步流程，选择结果更新及时，却可能把 CPU→GPU KV 传输留在关键路径。一条受限替代路线让当前步的粗选集合为下一步预取，当前步细选则读取上一轮粗选集合：`M_t = BlockSelect(q_t)`，`S_t = TokenSelect(q_t, M_{t-1})`。GPU resident cache 只补入 `M_t` 中尚未驻留的 blocks；细选可用校准后的低维、量化 key index，最终 attention 仍读取被选 tokens 的完整 KV。[AsyncTLS](https://arxiv.org/pdf/2604.07815v1)用这种时间错位重叠选择、传输与计算，改变的是候选状态的生成和消费时点，不是把 full history 永久删除。

收益依赖相邻 query 的 block locality；旧候选漏掉当前需求时，细选无法从未进入候选的 blocks 恢复它，因此这不是 dense attention 的精确等价。校准集、索引量化、block/token 预算与驻留集合都成为兼容状态；我们的实现取舍还应包括分布变化检测以及同步重选或 dense fallback，不能把它们冒充论文已经验证的控制器。作者的 Qwen3/GLM、RULER/LongBench 和特定稀疏预算支持有限质量对照，不支持任意输入无损；offloading 的吞吐还同时受 batch 容量变化影响，不能仅归因于流水化。短 Context、弱 locality 或精确回读优先时，同步选择和 dense 路径仍成立，具体 copy/compute overlap 由运行时兑现。

<!-- source-family:SF-2026-ARXIV-2604-07815 -->

上述路线通常把 token indices 当作由当前 query 或周期性 full layer 重新生成的选择结果。另一条并存分支把
**地址本身**提升为跨层状态：每个 token 除 hidden features 外，还携带稀疏 edge indices 与可微 weights；referral
把两跳候选路径组合后 coalesce，并以 hard top-s 保持固定访问预算，sparse attention 再把 `log(edge weight)` 与
query-key score 一起归一化。这样后续层既传递内容，也能继续演化“下一层应到哪里读取”的地址；它改变的是
Attention 的连接状态，不是替换 MLP。

这种分支用可在 `O(n)` 历史中动态变化的常数级访问，换来 hard selection 后只有保留权重接收梯度、duplicate
coalescing、irregular gather、额外参数和专用 kernel。Dense refresh 或周期性 dense layer 仍要承担全局纠偏与
fallback；短文档、成熟 dense kernel 或必须精确回读时，现有 dense/full+window 方案更可靠。现有
[稀疏 edge referral 与 attention](https://arxiv.org/html/2609.02881v1)只证明 596M 规模、单 seed、15.7B-token
预训练中的可训练性；其文档平均长度远小于 4,096，generic PyTorch 原型反而慢数倍，因此不能据此声称已获得
长上下文能力或端到端加速。

### Attention Coreset 给出容量下界，不直接给出 KV 淘汰算法

完整 KV 保留逐 token 寻址，在稀有事实回读、provenance 和误差不可接受时最稳妥；它的代价是容量随序列增长。
若 key/value 具有 unit norm、query norm 有显式上界，并且应用允许 additive approximation error，理论上可以只保留
与序列长度无关的 attention subset，近似原 softmax attention。这个分支说明“所有历史 token 永久驻留”并非每个
受限 workload 的必要条件，但 matching lower bound 也说明 query radius 增大或误差容忍收紧时，所需容量压力无法
被算法技巧消除。

这里改变的是可证明的表示容量边界，不是 runtime 已获得一个 production-ready eviction controller。存在性构造没有
定义 causal stream 中何时选入或淘汰 token，也没有覆盖逐 token provenance、真实 kernel、并发、迁移和延迟 SLO。
因此假设可验证且允许近似时，coreset 可作为后续 selector 的理论目标；需要精确回读、假设失效或尚无可执行构造时，
完整 KV、外部 RAG 与 recurrent/compressed state 仍分别承担精确证据、可治理历史和连续计算状态。

<!-- source-family:SF-2026-ARXIV-2605-05602 -->

从静态subset存在性再走一步，可让流式算法维护低阶特征矩与高阶tail的加权coreset，再以分区、重心变换和merge-reduce更新摘要，而非始终保存全部K/V。[受限streaming attention界](https://arxiv.org/html/2606.07205v1)在Q/K范数、精度、维度和每固定query成功概率的明确条件下，收紧误差容忍与空间需求的关系；误差按softmax向量范数和value矩阵范数缩放，不是最终文本正确率或任意相对输出误差。摘要更新与查询仍付费，理论空间也不等物理HBM节省；尤其生成token反过来决定后续stream的adaptive AR场景仍是原文open question。因此streaming构造不自动补齐真实KV淘汰、provenance、GPU kernel或服务SLO，超出假设或需要精确回读时，完整KV和原受控selector继续成立。<!-- source-family:SF-2026-ARXIV-2606-07205 -->

小的query–key cosine也不能单独认证缓存易压缩：softmax看到的是内积除以sqrt(d)，角度范围还要乘上key/query的范数预算。一条[受限有界相似度分析](https://arxiv.org/html/2610.35020v1#S2)令每pair cosine在[a,b]、V范数至多1；在a<0<b与指定区间条件下，保留量按exp((b−a)rkrq/sqrt(d))/eps²增长的均匀有放回采样，可对独立固定query以至少2/3概率控制加性L2误差，容量过大时仍保完整历史。固定a,b、d=ω(log n)与常误差等条件下，非负重权原token子集的最坏下界近匹配上界，说明近0角度本身不消除这类容量压力，不表示uniform在所有模型或任意压缩表示中最优。经验quantile范围与排除attention sink并不满足所有pair的定理前提，也未认证同一随机摘要对连续自适应生成全程成功。摘要制备、范数/支持核验、query计算与任务回归均付费；需要稀有事实、provenance或条件不合时，保full KV、受控selector及原streaming分支，不把几何相关图或理论token数当物理HBM、质量与SLO保证。<!-- source-family:SF-2026-ARXIV-2610-35020 -->

## 将原文改为压缩表示：先完成信息交接

上一节的selector仍可返回原始历史位置；下面则开始用gist、register或编码后的表示替换原文。省掉原文访问后，后来的query只能读取压缩结果，因此必须先说明写入完成的边界和仍可回读的细节，再谈短输入或小cache的收益。

若需要保留全部合法历史的近似贡献，而不是只读取被选中的原KV，还可以分别聚类Q与K：先由query簇中心为每个key簇形成加权K/V与log-mass摘要，再让原query的残差读取其簇专属摘要，以value-key协方差补一阶变化。这改变的是远端信息的表示，不是dense softmax的精确重写；在key与value同为单位向量、query有界且温度与双线性算子范数固定的受限模型中，[中心化压缩界](https://arxiv.org/html/2611.02237v1#S8)说明保留每组总mass与未归一质量加权重心可消去组内一阶偏差，使attention输出误差随最大组半径二次下降。把重心重新归一到球面还需另付显式误差，不能将此界外推到独立K/V、高温度下仍小误差或组内身份与近邻顺序的精确恢复。[受限预训练分支](https://arxiv.org/html/2509.10406v1#S3)为减矩计算又省去部分query条件，较多簇/迭代虽降局部误差却可能比Flash更慢，不能从渐近复杂度推所有长度更快。因果版本让对角合法块走精确attention、远端下三角块走近似，并按各块logsumexp合并；聚类和摘要本身也须遵守对应可见性，不能用最终mask消除已混入摘要的未来信息。簇/容量/迭代、矩修正、重排/合并与全部训练和回归均计费，单层误差和小模型局部替换不授大LLM免重训、原梯度或Serving净加速；细节/质量或费用失配时保留更细簇、精确局部与原dense/已验selector，不由可计算全历史贡献批准有效Context。

<!-- source-family:SF-2025-ARXIV-2509-10406 -->
<!-- source-family:SF-2026-ARXIV-2611-02237 -->

远期历史还可以逐token降低表示宽度，而不先删token或把多个位置聚成摘要：近窗读取原hidden，远处读取down-projection后的窄表示，再升回共同维度以复用key/value投影，最后仍在所有合法历史上做attention。升维只适配消费者shape，不会恢复已丢信息；同一历史token随query距离跨过窗口边界，也须切换到相应表示。它保留位置身份，却把远处细节容量换成较窄的训练接口，不等局部窗口已经充分。

[受限DAR对照](https://arxiv.org/html/2606.18587v1#S3)中，距离分配比把全部token统一降维更能保住语言建模，极窄远表示和部分任务仍退步；70M–410M预训与1B适配不证明所有大模型或长证据可如此压缩。其实际实验仍存双套K/V，缓存反而加倍，按需重建/absorbed projection只是后续方向，不能把概念低维当成已实现HBM或延迟收益。额外投影、两表示训练/驻留、窗口选择和完整任务回归均付费；细节、边界或预算失配时，保完整表示、较宽远端或原selector，不由较低远维和近似PPL签发无损上下文。

<!-- source-family:SF-2026-ARXIV-2606-18587 -->

另一种压缩路径把 chunk 内的直接 token 访问与跨 chunk 的 summary handoff 分开：处理当前 chunk 时保留细粒度原文，完成后通过 summary 接续后文；cache 显式维护各自的三个状态段，summary 只能读取其所属 chunk，不能偷看后续文本。Chunk 边界必须完成 direct→summary 的交接，不能让 partial chunk 既退出直接窗口、又尚未进入完整 summary，形成两端都不可见的盲区。训练、attention mask 与 cache identity 必须一致，不能用一次 prompt 摘要替代完整 handoff 协议。<!-- source-family:SF-2026-ARXIV-2604-24432 -->

它用受限跨 chunk 信息通道换长上下文预算，同时增加 summary 训练、三段 cache 生命周期和边界更新成本；压缩会丢失尚未知道未来 query 是否需要的证据，不保证摘要语义无损。精确引用、细粒度远程依赖或 chunk 分布迁移时，应保留原文检索/回读或更大 direct window，并分别检查吞吐与任务质量。

还可以只适配摘要的写入位置。[Compressed Context Memory v1](https://arxiv.org/html/2312.03414v1#S3.SS1)让每个新块末尾的 `COMP` 读取本块与前次摘要，并将该位置各层的 KV 写入记忆。LoRA 只在 `COMP` 位置激活；普通读取位置不直接加同一权重更新，但读到的状态变了，行为仍须重验。逐块追加摘要保留多个读入口，代价是槽位随时间增长；将摘要向量做累计平均可固定槽位，却不再保有每块单独的读取身份。论文的吞吐对照使用各自最大 batch，只支持所测负载的容量与吞吐取舍，不是等批延迟或原文可恢复的保证。需计入压缩适配、写状态与持出任务验证；涉及精确引用或历史细节时仍保留可回读原文。<!-- source-family:SF-2023-ARXIV-2312-03414 -->

原文在请求前是否已知，决定谁能生产这个交接状态。对已知文档，离线 embedder 可以提前制备表示，兼容的冻结 reader 再按请求的上下文预算选采样密度；留全量候选向量要付更多驻留成本，换来事后选密度，只缓存事先选定的采样点则更省空间，但换密度可能重算。复用要绑定原文版本、分块、embedder 与 reader checkpoint、采样密度和位置规则；制备、驻留和读取都付费，先算只有在同一表示被重复访问时才有摊销。对尚未到达的会话历史，在线 embedder 只能在块完成后生产压缩表示；未完块仍走直接访问，不能用未来内容填交接状态。[Extensible Embedding v1](https://arxiv.org/html/2402.11577v1#S2)的多文档均分上升时，MultiFieldQA 仍从 36.80 降至 33.90；细节切片不通过时回读原文、扩大直接窗口或降低压缩率。<!-- source-family:SF-2024-ARXIV-2402-11577 -->

有时摘要不是交给下一段的唯一输入。[Smooth Reading v1](https://arxiv.org/html/2507.19353v1#S3)训练模型一边逐块生成相关线索，一边在继续读时延续同一过程的隐藏状态，并让控制标记选择继续还是回答；另起推理并把此前摘要重喂的对照会经过不同的信息交接。要分别检查延续状态、文本摘要与提前结束：少读后文可能减少开销，也可能错过关键证据或反例。线索生成、训练、状态与回读都计费；证据位置不清或提前结束的质量代价过大时，保留完整读取、回读或较保守的停止规则，不以省 token 认证答案。
<!-- source-family:SF-2025-ARXIV-2507-19353 -->

交接没有丢块，也不保证压缩窗内各个位置同样可读。固定 stride S 的压缩在未来 query 出现前打包历史，源 token 除了绝对坐标，还有相对于窗口原点的偏移 mod S。只平移几个 token，同一条证据就可能被分到另一组邻文，或者在同窗里获得不同的保留权重。[受限相位审计](https://arxiv.org/pdf/2609.36322v1)固定检索键值、输入长度与查询位置，配平各组的源位置统计并扫源相位；DeepSeek-V4 和受控小模型对照发现均值会掩盖周期弱点，全注意力对照没有出现同等周期。未跨窗的相位也有差异，不能只责怪跨窗切断；有限的 head/gate 干预与理想化模型也不是所有压缩器的定律。验收应记录窗口宽度、stride、位置原点与长度，同时报告总体和最差相位，另计原文回读、额外缓存或再训练的成本。细粒度证据不能通过验收时，保留较轻压缩或在可取得原始状态时走未压缩回读，不用均值批准无损。<!-- source-family:SF-2026-ARXIV-2609-36322 -->

训练用的 chunk 边界却不必成为推理中释放原文的唯一边界。若每隔固定数量 raw token 插入 gist，并让后续位置只读历史 gist、sink 与有限局部原文，就可以用全序列的统一因果访问图训练，避免当前 chunk 的未压缩邻文长期掩盖跨块压缩路径；推理仍可分块 prefill，并在原 token 不再属于未来可见集合后释放它。[UniGist 的受限分支](https://arxiv.org/html/2509.15763v1#S4)还将分散 gist 列打包成 GPU 可跳过空 tile 的物理布局，但必须携带原索引恢复因果 mask，并保持 raw token 的位置距离，不能把物理重排当作逻辑时序改变。局部窗口太大可能绕过 gist 学习、太小又伤语言建模；这条路径需要继续训练、额外 gist/sink 状态和专用 kernel，gist 历史仍随长度增长。其有限 3B/8B 对照仍有低于完整 attention 的质量，单层计时也不证明端到端生成加速。精确细节、任务质量或实现成本不合时，保留原文回读、完整 KV 或原 chunk-summary 路径，不把“未来不再可见”偷换成“未来不再有用”。<!-- source-family:SF-2025-ARXIV-2509-15763 -->

历史压缩的交接也可以发生在同一次前向的层间，而不等待一个 chunk 结束：在输入首尾加入可学习的 register，浅层仍让完整 prompt 参与计算，再从后续层移除原 prompt 位置，只让 register 和新生成位置继续读取；浅层保留细节 KV，深层保存较短的派生状态。[受限短输出对照](https://arxiv.org/html/2507.00715v1)支持这种需共同训练的分层分支，不是对任意 checkpoint 的无损 eviction，也不是跳过剩余层。因果前缀不能预先读取后面的历史，后缀才有汇总全部前文的可见性；attention sink 或稀疏统计本身不证明任意细节可以安全删除。Register、交接层、位置解释、逐层可见 mask、cache layout 和生成读出应与训练版本一起冻结，分别验细粒度任务与短输出质量，并计入浅层完整 prefill、全部后层、beam、适配和校准费用；最大可容纳批量的吞吐提高，不等同批量请求时延、通用长历史保真或服务 SLO。任务、长度、位置兼容或预算回归时，保留完整 prompt/原 KV、较晚交接或既有 chunk summary 与外部原文回读，不从少量 register 的平均成绩批准不可恢复的证据删除。
<!-- source-family:SF-2025-ARXIV-2507-00715 -->

这份交接也可以发生在两个模型之间：让较小的预训练causal encoder读完整原文，在其尾部追加固定数量的可学习query，只取这些位置的末层hidden，再将固定连续latent与任务prompt交给较大的decoder。[C3的受限重建分支](https://arxiv.org/html/2511.15244v1#S3)不需要把原文先画成图，也不是在原模型里随意删掉KV；尾query能读前文，latent与reader的宽度/坐标、位置和训练版本仍须相容。它将长输入的读取工作移给encoder，未将这份工作取消；两个模型、query与适配接口共同定义压缩产物，不能把N个高维浮点向量当N个离散文本token或同样bit数。

重建原文与让未来任务正确使用它是不同目标。原Fox英文600–1300token的重建precision不是全文exact match、任意QA或百万token的容量证明；更大latent预算也非逐点更好，尾部错误和定性选例不支持人类遗忘机制或无损。与光学输入的tokenizer、encoder/decoder容量和数据通道不同，不能用相同latent数量签理论压缩上界。全部长文编码、两模型训练/驻留、query/适配与生成原长输出，以及真实任务和重复调用回归都付费；固定slots不自动给端到端净速。输入支持、reader兼容或任务质量不合时，保原文回读、较低压缩与经验证的summary/检索，不由较短decoder前缀批准不可逆删除证据或任意checkpoint直接接入。
<!-- source-family:SF-2025-ARXIV-2511-15244 -->

summary的边界也可来自模型生成的成分结构，而不是固定chunk；当一个成分闭合时，内部attention或独立组合器把子成分汇成表示，再决定后续生成是否仍能直接读取原子成分。这把“摘要怎样形成”与“细节还可否回读”拆成两个选择，不能因为已有summary就认定细节可安全隐藏。[受限句法LM对照](https://arxiv.org/html/2506.22978v1)中，隐藏子成分可能改善局部句法测验却损语言生成，且外部组合/非二叉结构并非所有任务兼容。结构动作还改变执行：按词同步的beam会因各路径组合次数不同产生等待，更短动作序列不保证更少前向或更低时延。应共同绑定结构producer、组合器、可见mask与搜索/停止约束，分别验细节任务、生成质量和完整搜索费用；原文的有限GPT2/银树输入与近似PPL不授普遍压缩增益。边界错误、细节回归或净成本失配时，保留子成分直读、固定chunk/原文检索及普通token模型，而非用结构更紧凑批准无损历史。
<!-- source-family:SF-2025-ARXIV-2506-22978 -->

如果不仅缩减读取范围，还改变历史的表示，编码器与解码器就要共同承担新的契约。一种受限分支把基础词表扩展为私有离散码，学习用变长码序列表示原文：可由解码器直接回答，也可先让另一个模型在码空间生成，再解码回文本。它不是原 tokenizer 的可逆切分；码的身份、编解码权重与生成分支必须匹配，压缩率也不等于事实保留率。固定 summary、完整原文或外部检索，在不愿增加这套训练和版本耦合时仍合理。

重构目标还要与自由解码、未来任务和总成本分别验收。[变长离散码的受限对照](https://arxiv.org/html/2603.25340v1)并未证明任意原文精确恢复：自由解码随长度退化，码空间推理不是所有任务更好，压缩前向计入后短输入还会更慢。重叠窗口的一致性也不保证跨窗事实或未知查询可恢复。需要支付编解码训练、压缩和输出还原费用，并保留原文回读/更低压缩预算作为失败回退；不能把较高BLEU、不同符号粒度的PPL或短码长度当无损、真实推理能力或服务SLO保证。<!-- source-family:SF-2026-ARXIV-2603-25340 -->

历史表示还可以不先编码成新离散词表，而把每个固定 K 原始 token 的 embeddings 聚合成一个连续输入：先求均值，再加上近零初始化的残差 MLP，由适配过的 reader 直接消费。训练同时更新压缩器与 reader 的 adapter，只在未压缩的目标输出上计算语言 loss；回答仍逐个生成原词表 token，不把新输出继续按 K 压缩。这改变输入表示与 reader 接口，不是 tokenizer 的可逆合并，也没有教会压缩器逐字重构原文。K 的分组、encoder、reader 与位置解释需要一起验收。<!-- source-family:SF-2026-ARXIV-2604-15153 -->

[K-Token Merging 的有限对照](https://arxiv.org/html/2604.15153v1)只覆盖0.5B模型与三类任务；K=4 虽使输入位置减为四分之一，树推理、分类和代码 PPL 仍有退步，最佳三次结果也不能代替均值与不确定性。大规模辅助 curriculum、压缩器、适配训练和可选 K-gram cache 都增加费用，自定义压缩—性能综合分不认证普遍优越，更没有实测完整 serving 速度或 HBM 优势。精确引用、未知查询、质量或总成本不合格时，保留原始文本、较小 K、普通 summary 或检索回读，不能从短连续序列推断事实无损、输出也被压缩或任意大模型兼容。

压缩历史还可以保留一组随chunk数增长的代表token，而不强制所有远历史进入固定slots：近处继续读取原K/V，每个较远分组用随机特征形成代表key与value，再把两组交给同一个softmax读口。[FlashEVA的受限重写](https://arxiv.org/html/2511.00576v1)是在分组normalizer等近似之后组织这份新输入，使非因果路径可借成熟attention内核；它不把分组代表还原成原token，也不把原full-softmax变成无损计算。因果路径还须约束原token与组摘要的可见范围，避免未闭group或未来位置进入当前读取；按固定group大小保留代表时，缓存仍随历史增长，不能套固定状态的定内存解释。<!-- source-family:SF-2025-ARXIV-2511-00576 -->

这里同时有表示、执行和迁移三笔账：局部窗口与压缩粒度改变可回读细节，内核决定同一新算子的物化费用，已有checkpoint另需训练适应该算子。通用短任务均分接近仍可伴检索任务大幅反退，数值裁剪、warmup与位置/输出门变化也不能被算作纯kernel收益；一份平均显存曲线由prefill主导，不证明长decode的压缩cache不再增长。全部特征/代表生成与驻留、自定义mask、适配训练、kernel校验及原长度/召回回归都计费；短序列可能由特征开销变慢，不同batch下的最高吞吐也不签同质量服务SLO。精确访问、因果支持或净收益不足时，保原full/local attention、较细分组或已验hybrid，不因能调用softmax内核或名为control variate就批准无偏、无损与免训练替换。

有损时间分辨率也可以在进入第一层前分配，而不要求每层维护递推记忆：按embedding通道用一组因果、对数间隔的时间滤波器汇聚远历史，再与近期未压token拼接，交给原Transformer消费。[SITH的有限输入分支](https://arxiv.org/html/2510.22109v1)保留近细远粗的时间结构，但滤波槽不是原文token，无法承诺任意旧事实精确回读，也不是固定状态的免费在线更新。槽数、时间尺度、近期窗口、位置解释及仅近期计算loss的训练人口应共同绑定；小模型per-word PPL不能与不同分词的token PPL直接排序。滤波、历史输入访问与适配训练都计费，远程细节、未知查询或总成本不合时保完整/更大窗口与原文检索，不由对数槽数推出无限记忆。
<!-- source-family:SF-2025-ARXIV-2510-22109 -->

## 将历史压入状态：先定义读写，再讨论容量

完整 Attention 把各位置的 K/V 保留下来，当前 query 再决定读取哪些历史；这让精确回读合理，却让状态随长度增长。另一种选择是在 token 到达时就合并信息。固定维状态省去逐条历史，代价是未来 query 只能消费已压缩的结果，不能要求恢复任意被覆盖的细节。

### 线性Attention的最小读写桥梁

先看最简单的可核对桥梁。令 q、k、v 为列向量，选择有限维非负特征映射 phi，使相似度采用 `phi(q)^T phi(k)`，则因果线性 Attention 可写为：

```text
S_0 = 0, z_0 = 0
S_t = S_(t-1) + v_t phi(k_t)^T       S_t: [d_v, r]
z_t = z_(t-1) + phi(k_t)              z_t: [r]
o_t = S_t phi(q_t) / (z_t^T phi(q_t))
```

展开 S、z 后，仍是对过去 value 的归一化加权和，但无需逐项重读 K/V。分母须非零，数值实现还要处理小分母；有限维特征核一般不是 softmax 指数核的精确替身。固定 r、d_v 时单步状态与更新成本不随历史长度增长，长序列的总计算和训练 activation 却没有消失。这里的线性指长度复杂度；投影、归一化和整层网络并不因此都成为线性函数。

用两个非负、正交地址 `e1=[1,0]`、`e2=[0,1]` 作手算例：写入值1与3后，标量value对应的 `S=[1,3]`、`z=[1,1]`，以e1或e2查询分别读出1与3。若两次写入都使用e1，状态变成 `S=[4,0]`、`z=[2,0]`，同一地址只能读出平均值2，不能再说明要找的是第一次还是第二次记录。省掉逐项历史的同时，地址几何与聚合规则已经决定了可恢复什么；实际特征不正交时还会出现串扰。

量化后的 softmax 也有一条精确的聚合边界：对同一 query，仅将因果可见、key 同码而且位置偏置相同的远历史合并。[Transformer-VQ v1 Theorem 3.7](https://arxiv.org/html/2309.16354v1#S3.SS3) 把这部分偏置置零；当前块与前一块仍显式计算并做因果遮罩。对码 c，保存 `u_c = sum(v_i)` 和 `n_c = count(i)`。远端同码的分数为 `s_c`，所以输出为 `(sum_c exp(s_c)*u_c + 近端分子) / (sum_c exp(s_c)*n_c + 近端分母)`。分母保留计数，才与逐项计算该固定量化模型的 softmax 代数等价；相对原连续 key 的量化仍有损，也不支持重新挑出某一远端位置。码本大小与两块显式窗口决定驻留和读取预算。<!-- source-family:SF-2023-ARXIV-2309-16354 -->

### SSM：把累加器推广为有动态的状态

纯累加不区分新旧信息。结构化 State Space Model 为旧状态增加演化规则；以一个输入通道 u_t、N 维状态 h_t、零初态说明：

```text
h_t = A_bar h_(t-1) + B_bar u_t
y_t = C h_t
y_t = sum_(i=1..t) C A_bar^(t-i) B_bar u_i
```

当 A_bar、B_bar、C 跨位置不变时，展开式是只依赖距离的卷积：训练可并行计算整段，逐 token Decode 可用递推。这两种执行方式承载同一算子；实际模型通常约束 A 的结构，避免每步密集 N×N 状态转移。连续时间参数的离散化是构造 A_bar、B_bar 的一种方式，不是所有递推都必须采用的定义。

标量 `h_t=0.9h_(t−1)+u_t` 中，一份输入经过10次后续更新的系数为 `0.9^10≈0.349`。更慢衰减能延长影响，却会让更多写入共同占用同一状态；“仍有非零系数”也不等于原值可被独立读出。固定卷积表达的是这种已声明的距离响应，而不是任意未来query都能重新选择原记录。

训练侧能并行，还可由仿射更新的组合直接理解：先后执行 `(A1,b1)` 与 `(A2,b2)`，合成结果为 `(A2*A1,A2*b1+b2)`。这个有序组合满足结合律，因而可构成并行scan；它通常不交换，不能随意调换token顺序。如果A/b还依赖尚未得到的旧state，就不能直接套用“已知全部仿射项”的同一scan条件。矩阵结构决定每次合并多贵，结合律本身不保证真实加速。

在前缀长度已知、转移与输入无关时，还可以从有限卷积的频域表示开始。[RTF 的有限长分支](https://arxiv.org/html/2405.06147v1#S3.SS2)用有理传递函数参数化冲激响应，直接训练对应截断尾部修正的分子。在所需长度的单位根上，分子与分母各由零填充系数的 FFT 给出，在分母有足够数值裕量时逐频相除，逆变换还原有限卷积核。再用足够填充做输入与核的线性卷积，以保留因果顺序。这避免为整段物化每时刻的状态。后续逐 token 更新仍需状态，切回伴随递推前要把截断分子转换成相应的原读出并核对数值。FFT 临时量、靠近极点时的条件数及转换费用仍要计入；长度或精度不合时保留已验的递推或 scan。<!-- source-family:SF-2024-ARXIV-2405-06147 -->

若手里只有训练好的长卷积核，而不是由状态空间参数精确展开的核，就要先问：能否用更少的状态近似它？[Laughing Hyena 的一条路径](https://arxiv.org/html/2310.18780v1#S3)保留模型其它部分，只逐滤波器拟合低阶递推；由冲激响应构成的 Hankel 矩阵，其奇异值衰减可提示从多大的状态维数开始试。这里替换了原算子，与前面把同一个 SSM 写成卷积或递推不同。有限长度的拟合误差小，不能推出任意输入或模型输出都不变；同一作者对照中，16 阶在所测任务上接近原模型，8 阶的 LAMBADA 准确率却降到零。要把离线拟合、Prefill 初始化和 workspace 都计入，并用实际任务回归选阶；不满足质量或费用预算时，保留更高阶状态或原卷积执行路径。<!-- source-family:SF-2023-ARXIV-2310-18780 -->

### 固定预算、查询时点与训练信用

一次因果扫描适合边到达边处理的输入：读到文档 `D` 时，系统只更新一份固定状态，不必保存原文。但如果问题 `Q` 最后才出现，在扫描文档时就不知道该保留哪条事实。原文仍可读取、且问题已知时，可以把 `[D,Q]` 重放为 `[D,Q,D,Q]`：第二遍扫文档时，问题已进入条件，状态可以有针对性地保留证据；代价是再付一遍输入处理，外部也必须能重取原文。[JRT v1 §3](https://arxiv.org/html/2407.05483v1#S3)把集合不交问题归约到一般关联回读（GAR），用随机通信复杂度证明：在文中的有限状态流式模型下，`p` 遍重放仍需要 `Ω(min(|A|,|B|)/p)` bits。固定遍数不能消除随较小集合增长的最坏情况存储下界；这不是任意自然语言任务或所有模型的召回界。

若能重新训练，也可以让已给定 prompt 的预设前缀使用非因果 prefix linear attention，以其聚合状态初始化后续因果计算。[JRT v1 §4](https://arxiv.org/html/2407.05483v1#S4)以掩码预测监督前缀、以 next-token prediction 监督因果后缀；额外的前缀投影和聚合留在 Prefill，不等于生成时可看见未来 token。在模型维度固定时，线性 attention 的 Decode 状态和每步计算仍不随历史长度增长。流式输入不可重读、问题在生成后才到，或需要精确读取任意旧事实时，一遍递推、有显式历史的 Attention 与外部检索仍各有适用条件；不能从有限问答和 kernel 对照推断端到端净加速或无损记忆。<!-- source-family:SF-2024-ARXIV-2407-05483 -->

固定总状态之外，还可为每段历史各保留一份 recurrent state，让 query 分别读取后再聚合。它保留比单状态更多的可寻址容量，却把问题转成“该信任哪个 segment”：只用位置或 segment 内 key 的平均对齐，无法分辨平均值相同、但少数 key 与 query 强烈匹配的两段。一条分布感知分支为每段另存低维 projected keys 的均值 `mu` 与完整二阶外积均值 `M`，用 `mu^T q'` 和 `q'^T M q'-(mu^T q')²` 计算对齐的均值与方差，再将两份分别归一化的路由权重门控混合。这里的二阶矩描述段内 key 分布，不是更新方向的 momentum，也不等于精确恢复 full softmax。<!-- source-family:SF-2026-ARXIV-2610-37645 -->

[有限多状态对照](https://arxiv.org/html/2610.37645v1#S3)支持这项读出分工，但 `L` 个状态的容量为 `O(L(d²+d_r²))`，Prefill为 `O(TL(d²+d_r²))`；当段长固定、`L`随历史增长时，它不再是固定内存或总体线性时间。独立 routing projection、完整二阶统计、额外参数与两阶段 mid-training 都需付费，复用原 key/query 的消融还会退化。Gated DeltaNet1.3B与Mamba2-780M的16K结果没有证明任意规模、无训练迁移或服务吞吐；状态数量、统计维度或任务质量不合适时，固定状态、mean-only路由、显式 Attention 与 hybrid继续共存，不以更好的局部检索授无限精确记忆。

回到固定总容量的分支，固定容量是否可学，还可先给student一个明确的历史压缩teacher，而不只从下游loss同时学会记住与读取：让可重看当前完整observed-prefix的非因果teacher先学query-independent bottleneck，再在多个prefix终点用同shape目标监督recurrent student，另保任务loss。[受限观测记忆蒸馏](https://arxiv.org/html/2606.21562v1#S3)的teacher不看未来帧，但拥有student部署时不再保留的全部旧历史；这份权限与教师训练/反复prefix前向都须计费。同shape/L1匹配不证明任意query的信息充分或架构容量从不受限，有限sim pose的较长测试也不授自然语言精确回读与真机安全。Bottleneck、prefix人口、segment/梯度窗口与下游质量须共同验收；压缩、teacher支持或总预算失配时，保显式history/keyframes、较大state或较短已验窗口，不由teacher可压缩推出student已递归保存全部历史。<!-- source-family:SF-2026-ARXIV-2606-21562 -->

固定状态下比较深度，必须先说固定的是哪项预算。每层 width 不变时，增加层数同时增加总 hidden state 与参数，不能把更多记忆全归为组合深度；总 hidden units 固定时，较浅的状态可能保留更自由的连接；参数量固定时，分层组织则可能以较少连接维护特定延迟信息。三种比较回答不同问题，memory-task 表达性也不等自然语言中的精确回读、有限精度容量或可学习性。<!-- source-family:SF-2026-ARXIV-2604-02201 -->

[RNN 深度的受限理论与实验](https://arxiv.org/html/2604.02201v1)支持在所列架构与任务上分账这些预算，而非所有 recurrence 越深越好；depth-only 非线性与普通 recurrent 非线性有不同前提，不能把前者的 state-tracking 边界搬给所有 RNN/LSTM。语言模型层数可饱和、优化更慢，固定参数的 S4 与检索切片也不一致改善。逐层状态、参数、训练与串行更新都计费；任务依赖、优化或预算不适配时，较浅/更宽递推、显式 Attention 或混合路径仍成立，按目标任务和真实执行验收，不由理论容量批准服务收益。

即使状态维度、深度与训练预算固定，初始化也会决定递归先学会保留最近输入，还是较早开始按内容寻址。[Mimetic Init 的受限构造](https://arxiv.org/html/2410.11135v1#S3)在初始离散转移接近单位、输入更新尺度接近 1 时，将核心读出近似为由因果掩码约束的内容双线性匹配；再使读写投影的乘积接近单位映射，有利于相似输入彼此匹配。这个近似给训练一个可用起点，不增加状态维度，也不恢复显式 KV 或归一化 softmax。原复制消融中 Mamba 1 的清楚收益主要来自近单位转移，Mamba 2 还受投影与近恒等卷积组合影响；训练长度及有限外推、关联召回和真实语言训练应分别验收。应保留转移、投影、卷积和训练配置，计入重新训练及逐任务回归；较长或易干扰输入不合时，可用更保守的状态更新或显式历史检索。 <!-- source-family:SF-2024-ARXIV-2410-11135 -->

固定状态还可以沿组轴分配，而不只增加递归深度：把同一输入复制到N组，每组Mamba维护自己的序列state，组间以N轴attention交换，再循环若干层并mean readout。[INN的受限分支](https://arxiv.org/html/2511.22813v1)区分序列记忆与组间通信，不把attention权重当独立认知模块或硬稀疏图；对序列线性也未消除N²通信、每组状态与循环的完整计算。组间参数共享/初始化及L符号未唯一时，不补精确recipe。比较须共同保存组数/宽度、状态与通信层、循环/读出和训练量；2.6M Mamba对4.2M INN不是固定参数容量对照，调参失败不证明普通stack固有不稳。100M-v20M同表数不能作独立重复，50x-v1.5x张力不拼服务倍率，小词表/任务仍有反退。全部多组state、attention/循环、训练搜索与长短任务回归均费；容量、通信或净质量不合时，保较少组/较浅宽递推、原Mamba/显式attention与外部可检状态，不由生物名称或较好toy记忆批准通用智能、无限记忆和净实时。
<!-- source-family:SF-2025-ARXIV-2511-22813 -->

固定预算之后，还要说明状态上允许什么更新：只写一次、按常值覆盖、依自身旧值增量更新，与在变量间复制或交换，并非同一种记忆压力。把同一条有限状态轨迹按这些操作改写，再共同控制变量数、更新位置与长度，才能区分“记住一个值”和“持续组合更新”；[受限分层状态研究](https://arxiv.org/html/2611.03094v1#S2)还表明，表达性必须绑定精度、舍入和attention算子，不能把exact arithmetic下的非负谱边界直接移给逐乘舍入的递推，也不能把logprecision的averaging hard attention当实际softmax。每个有限任务可构造一套深宽不随输入长度增长的网络，并不等于同参数、有限训练后能学会或长度外推；同源任务的操作层级、格式、训练所见长度与数值规则都应进入验收，不能从一个S5 hardcase或最佳格式总分宣布架构已能维护任意状态。造数、训练、不同格式/长度回归和逐层状态计算均付费；任务/数值条件不合或长测试失败时，保显式历史、可检验外部状态和原hybrid分工。<!-- source-family:SF-2026-ARXIV-2611-03094 -->

在给定该层按输入生成的写入 $B$、读出 $C$ 和每头标量转移 $a$ 时，把状态转移限制为 $A_t=a_t I$ 可以把同一递推展开为因果线性读出。过去位置 $s$ 对当前 $t$ 的系数是 $C_t^\mathsf{T}B_s$ 乘以从 $s+1$ 到 $t$ 的转移连乘（$s=t$ 时为空积）。这个系数可用遮罩后的矩阵乘累加，不做 softmax 归一。[SSD 的分块执行](https://arxiv.org/html/2405.21060v1#S6)先以零初态并行计算各块内部输出和状态增量，再以块总衰减和增量作跨块 scan，得到各块真实左边界状态并加回它对块内位置的贡献。这样 Prefill 把大量工作交给矩阵乘，逐 token Decode 则继续更新同一个有限状态。在相同因果边界与精确算术下两条路径计算同一读出，落到有限精度仍须验收分块大小、衰减累积、工作区与输出偏差。标量系数共享改变了可表达转移，普通对角 scan 和显式 Attention 仍适用于其约束。 <!-- source-family:SF-2024-ARXIV-2405-21060 -->

状态压缩与训练并行性还应分开：线性递归可直接用结合律scan，非线性递归也可将整条序列联立成方程，再以Newton线性化和block bi-diagonal reduction并行求解。[ParaRNN的受限路径](https://arxiv.org/html/2510.21450v1#S2)把限制从“状态更新必须线性”换成“Jacobian结构可廉价求解，且少数迭代足够收敛”，而不是取消限制：最多L步的终止保证没有实用加速意义，dense Jacobian的存储与乘法也会使方案不可行。实际GRU采用对角、LSTM采用对角block的recurrent矩阵，并以后续MLP补cell内的feature mixing；因此不是原dense cell的无损自动并行。三步收敛仅作者所测cell成立，naive sequential的峰值倍率不替匹配架构的全训练成本，有限7B质量亦非全面胜过Mamba。Jacobian制备、迭代/workspace、融合kernel和全训练回归均计费；收敛、结构或任务质量不合时，保线性scan、原顺序递归、显式Attention或混合路径，不由可并行求解批准任意长度精确记忆或Serving SLO。

<!-- source-family:SF-2025-ARXIV-2510-21450 -->

并行训练的对象也可以是显式Attention的输入校正，而不是把全部历史压成一个递归向量：将前一位置的block输出与当前token embedding交给correction网络，让当前token先带上已有context，再进入原D层Transformer。训练可在整段上反复更新这份校正，推理则按位置顺序、每token执行一次D层block和correction；但每层KV仍随history增长，不能把这个RNN式依赖称为固定memory或免读历史。[受限Context-Ready分支](https://arxiv.org/html/2606.27538v1#S3)把串行深度与历史存储分开，有限K并行训练也不自动等于任意前缀的精确顺序计算，局部收缩诊断不能替全域条件。较少层的局部语言建模/计时与pointer任务支持一条设计分支，单run、不同width或同iteration却不等相同训练总费，A100 batch1短计时更不授Serving SLO。全部K轮训练、correction参数、KV与迭代workspace及独立质量回归均付费；近似误差、长历史或净质量费用不合时，保原Transformer、较小校正或已验顺序路径，不由较浅网络批准无限记忆和普遍加速。<!-- source-family:SF-2026-ARXIV-2606-27538 -->

下面两条并行分支把可随请求内输入更新的参数当作记忆状态，这类参数称为 fast weights；用输入构造学习目标并更新它们，是 test-time training（TTT）的一种记忆写入方式。这里先考察更新轨迹能否并行，写入目标和状态生命周期在后文“将写入变成学习过程”一节展开。

非线性fast-weight写入也可以先近似整条inner-gradient轨迹，再并行求特征，而不是把每一步SGD依赖当成不可改变的串行边。[ParaTTT的受限分支](https://arxiv.org/html/2610.38255v1#S3)先估计hidden-gradient trajectory、并行forward，再在给定features下精确读取readout并反传更新；features本身在finite-N Prefill只是近似，不能由readout精确倒推完整token recurrence精确，单token Decode也无需refinement。L2/softclip、共享有界步长与decay/contraction下的几何结论未覆盖实际hard projection、hidden-delta与centering，后者还改变目标递归；undamped迭代到N≥T的有限步exact不等日常两步精确。340M/1.3B只同recipe/seed，更多迭代可使PPL或32K结果退步、最佳eval迭代数常靠近训练数，Attention在若干recall任务仍更好。轨迹估计、多pass/迭代workspace与完整训练/长短任务回归都计费，随机MLP层同error的局部倍率不授全模型SLO或任意替代Transformer；收敛、近似或总预算不合时保顺序TTT、linear scan或显式Attention。<!-- source-family:SF-2026-ARXIV-2610-38255 -->

并行训练fast weights还可以先切断一部分长依赖，再由另一份状态保留较长跨度，而不近似求解整条原始递归：local记忆在每个shard边界重置，shard内按较短chunk更新，global记忆按较大chunk跨shard继续更新，当前读取同时消费两者。[TNT的受限分支](https://arxiv.org/html/2511.07343v1#S4)用重置边界换local的context parallel，丢掉的local旧信息却不因global存在自动完整恢复，global本身仍有串行更新和有限容量。把query映到近期keys的span也不等正交投影或原训练分布保持；直接相加归一key外积时，重复keys可放大范数，zero key、累计范围和重置时钟需另验。训练后再用更小local chunk适配以改善decode，是新训练工作点，不是临时改chunk的函数等价，也不由chunk内并行证明整条推理更快。应共同绑定local/global初始化、shard/chunk边界、更新/读取次序、query变换与第二阶段checkpoint，全部多记忆状态、scan/全局更新、双阶段训练和长短依赖/原任务回归均计费；长期支持、数值或质量预算不合时，保原顺序fast weights、已验固定chunk、显式Attention或hybrid，不由短local窗口、固定state或训练倍率批准无限保真和服务净速。<!-- source-family:SF-2025-ARXIV-2511-07343 -->

固定状态宽度后，cell 内部仍有一项选择：给每个 gate 都配置稠密 recurrent 变换，还是把主要预算留给候选状态生成，让 gate 使用较便宜的对角作用，再用低秩支路补充候选。这改变了受限容量如何分配，不改变压缩历史的基本边界。[小型 recurrence 对照](https://arxiv.org/html/2610.30154v1)的收益主要来自低秩分支，状态变宽后优势消失，二阶历史与 EMA 不是已辨识的主要原因；文本任务也并非全面胜过完整门控。更少 dense FLOPs 不等更快 wall time，逐步 launch 可抵消节省。低秩选择、训练和实际执行均须验收；大容量、成熟 fused kernel 或较复杂 gate 更重要时，完整 GRU/LSTM、较宽状态和显式历史仍是合理分支，不从合成小状态结果推出长文档容量或大模型加速。<!-- source-family:SF-2026-ARXIV-2610-30154 -->

固定容量也可以把观测到达与内部更新分成两个时钟：每收到一个新 observation 才改写其编码条件，在下一观测前用共享权重对 latent state 做有限次更新，再把这个 state 携到后续观测，而非每个输入重新初始化。episode reset、观测顺序、内部迭代数与读出时点共同定义接口；更多内循环增加计算，不等获得更多原始信息，也不保证压缩状态保留任意旧事实。<!-- source-family:SF-2026-ARXIV-2604-01577 -->

[Thinking While Listening v1 的受限对照](https://arxiv.org/html/2604.01577v1)在短训练/长测试的合成、maze与MiniGrid任务支持这种carry分支，但共享/不共享同时改变参数与学习率，选定最佳seed的LLM对照也不是普遍能力排序。训练内循环收益可饱和，双循环降低GPU效率并使推理更慢；energy/PCA结构只是诊断，不授内部推理因果或无限稳定记忆。编码、重复更新、状态/训练图与调参均计费；顺序支持、reset或净质量失配时，较少迭代、普通递推、显式历史和混合路径仍合理，不由长合成成功批准真实流deadline。

压缩时已经知道什么，比最终任务名称更重要。若完整源状态 x 已可见、未来任务来自已知有限线性算子族 T_u，只在形成保留状态前收到至多 K 种 advice，具体任务 u 要稍后才揭示，那么每条 advice 必须保留其任务集合的共同充分状态。将该集合的算子堆叠为 T_C，连续编码与连续解码、单位球上的最坏情形精确恢复所需最小坐标数是 p*(K)=min_{至多 K 个任务分组} max_C rank(T_C)。决定容量的是同组任务的联合行空间，而非单个任务的秩或任务数量；只有共享核心外的私有子空间互为直和且等维时，才有对应的简洁闭式容量界。它明确展示“先得到有限任务线索”与“压完后面对任意未知 query”是不同约束，不能把前者的低维结论移给后者。

这里计算的是连续实坐标，不是有限精度 bit、learnability 或实际 KV 占用。一般近似恢复只得到以堆叠算子的截断奇异值及任务组大小限定的上下界，最优 advice 分组本身又是强 NP-hard；论文的 attention 例子固定 keys 和有限未来 query/block 家族，未证明真实语言模型的自由 continuation 可按同样比例压缩。构造分组、估计任务算子、维护 advice 身份和重新验收都增加成本；线索不可靠、未来任务越界或要求 provenance/任意精确回读时，完整 KV 或外部可治理历史仍合理。工程实现应另核精度误差、查询覆盖与更新成本，不把该理论存在性当成在线淘汰算法。 [必要机制与反证](https://arxiv.org/html/2609.21523v1)。<!-- source-family:SF-2026-ARXIV-2609-21523 -->

线索何时到达，还会与状态允许的更新代数共同决定所需深度。把任务收窄到从 n 个 bit 中读出指定位置：index 在 bit 串之前出现时，一层非线性 RNN 可以先记 index、再只写入被选 bit；在论文的实数算术模型下，规模随 n 为次多项式的一层仿射状态网络或所定义的单层 Attention 却不能解决任意长度的同一任务，两层则有相应构造。index 在 bit 串之后出现时，压缩层必须先为未知选择保留信息；[受限索引分离](https://arxiv.org/html/2607.22361v1#S3)用 prefix fingerprint 的坐标维度与当前读出所需算术操作数共同定义 causal complexity，证明每层复杂度随 n 为次多项式、层数固定的这类因果网络不能解决任意长度的右置索引。非因果 full linear Attention 的两层构造与 softmax Attention 的单层构造说明，结论区分的是更新/读出能力与 query 顺序，而非所有固定层网络都不可能检索；它也不同于前述 advice 分组的共同充分状态容量界。

这里的存在性和不可能性都绑定论文的实数算术模型：位置嵌入与权重可以随 n 变化，所计算子不包含 LayerNorm 的 sqrt，因此不能直接宣布全部现代 SSM、有限精度实现或同一训练后 checkpoint 具有相同分离。小宽度合成实验只对这些分支作有限互证，训练失败不是下界证明，构造可解也未保证可学或长度外推。比较时须同时保存 index 时序、更新代数、逐层状态/算术预算与参数是否跨长度共享，计入显式 Attention、额外层、位置编码搜索和全部训练/检索回归；若先验时序或数值条件不合，显式历史、外部可检状态与 hybrid 仍是合理分支，不由 toy indexing 的深度界批准自然语言无限记忆或服务净速。<!-- source-family:SF-2026-ARXIV-2607-22361 -->

可见状态有限，还没有说明训练时需要保留多深的依赖图。一个有损分支先在句内做 causal Attention，再从句末读出一个向量，后续句通过 cross-attention 读取滚动保留的若干句向量。这样把过去 token 的可寻址历史换成语义摘要，推理时可见窗口可以固定；但若 memory write 不 detach，后续 loss 会沿读取、写入及先前表示的祖先继续反传。窗口里只剩有限个向量，并不意味着这些向量背后的训练 graph 也有限，或任意旧事实仍能精确回读。

因此 visible memory window、training stream/reset boundary 与 gradient credit horizon 要分别选择。Detach 可切断祖先、减少反传工作，却使后续任务无法再训练产生早期摘要的路径；按 stream reset 或逐步增加训练流长则控制另一种信用分配边界，不是免费删除 activation。[Thought Gestalt 的必要机制与消融](https://arxiv.org/html/2512.25026v1)只在 WikiText-103、至多50M训练tokens及约85M非embedding参数的受限模型上支持这种质量—训练成本取舍，句边界、packing及其余设计仍参与结果。它不证明工业规模推理更快、无限记忆或解决反向关系推理。需要逐token provenance、任意精确回读或信用跨度难以验收时，完整KV、显式历史或detach/reset较短的训练路径仍合理；运行状态与训练图须各自测量。<!-- source-family:SF-2026-ARXIV-2512-25026 -->

另一种有损分支保留精确的segment-local buffer，只让固定summary跨边界：同一causalTransformer先读旧summary和当前records，最后由WRITEqueries产生下一summary，随后清旧cache；WRITE位于records之后，不能倒流影响本segment的决策。[受限recurrent-summary策略](https://arxiv.org/html/2610.25758v1#S3)让后续decisionloss穿过每次write，而不另设摘要目标；固定参数下normalizedWRITE再经固定projection覆写可限制row norm，但不保证语义保真，additive写入的较弱上界也不等必然发散。清除、阻读和跨task移植summary能改变行动，支持这份policy实际消费它，仍非一般事实记忆证明；小型部分可观测任务的长horizon收益不迁移为基础LLM结论。部署state不随task长度增长，训练却回放整task并保跨write梯度，参数/临时workspace也不含在peragentstate数中。完整训练、state重建、write与query均计费；精确证据、容量或迁移不合时，保留显式历史/更大window、受控detach/reset与外部检索，不把固定槽位或boundednorm称无限记忆。<!-- source-family:SF-2026-ARXIV-2610-25758 -->

读写也可以按完整问答轮分离，而不把WRITE位置放进同一causal序列：decoder在本轮始终读取旧STM快照与当前query/已生成答案的局部KV，完成回答后，独立encoder再编码这整轮，由旧slots作为query读取编码结果、形成下一份STM。[这一受限读写分支](https://arxiv.org/html/2510.03561v1#S3)可在本轮复用旧快照的投影，却把整轮编码、写入和下一轮可见性变成另一条依赖；后台更新没有完成时，后续请求仍须等待或明确消费旧版本，不能把异步当零等待、无积压。固定slot数也只限制运行状态容量，不保任意旧事实；当前回答的逐token解码、整轮encoder与写入都依赖实际轮长，不能从固定S推出任意请求恒时。训练若让decoder读取含完整当前轮的编码，即使detach或加小noise仍有未来信息，必须与部署只读真实过去轮的资格分开验收。STM内容、参数、快照和派生KV应分别绑定更新/重试/reset，计入全部阶段训练、读写与并发驻留费；顺序、旧事实质量或总预算不合时，保同步更新、显式历史/可信摘要检索与可回读原文，不由较短prompt latency批准无限记忆或完整服务SLO。

<!-- source-family:SF-2025-ARXIV-2510-03561 -->

固定摘要也可分散到每一层，而不只在序列末或完整回答后维护一份STM：当前segment读取该层旧memory，再由memory queries汇聚segment表示，边界后只更新一个slot；旧memory detach限制跨segment训练图。[ELMUR的受限分支](https://arxiv.org/html/2510.07151v1#S3)按最早写入anchor轮换slot，不是检索命中便更新recency的LRU；位置距离clamp还会合并远期时间身份。空槽替换后作固定blend，其给定写入序列中的指数系数不等旧信息的总因果贡献，因为新write也依赖旧memory；非零系数更不保语义召回。凸组合的状态范数界需要有界write与initial条件，不能从一个系数推出全网络稳定或无限记忆。每层read/write、slot/anchor、reset、detach和训练/部署信息条件须分别绑定，全部teacher轨迹、双crossattention、MoE/MLP、memory驻留更新与独立长程回归都付费。Offline imitation的局部POMDP成功不是在线RL或真实机器人保证，MLP对照也可能同准更快；容量、时间身份或净收益失配时，保显式历史、较大窗口/简单memory和可审计回读，不由百万合成horizon、固定slot或MoE名称批准任意长文保真与服务SLO。<!-- source-family:SF-2025-ARXIV-2510-07151 -->

### 有限核的误差、访问与执行

特征宽度r也不必各层相同：同一总预算下，可用校准Q/K样本形成核Gram矩阵G，按`tr(G(G+lambda I)^-1)`估计每层的有效自由度，再依相对大小分配宽度并训练相应feature map，lambda为正则量。为保持同层head的张量布局，可先取各head估计的最大值；但采样人口、lambda、最大值与取整共同定义分配器，平均宽度相同也不等实际kernel或状态峰值完全相同。[受限逐层分配研究](https://arxiv.org/html/2507.03340v1#S3)的最优采样误差界依赖指定分布与采样密度，实践却用有限Gram估计、省去对数项并学习features，不能继承最优性或把核近似误差直接变成下游质量保证。其部分模型/任务仍不如固定宽度或原模型，单段生成计时也不是服务SLO；全部校准、Gram/求解、feature训练、状态和长短任务回归均付费。分布、数值或真实质量预算失配时，保固定宽度、更宽state、显式Attention或原hybrid，不由较小有效自由度批准无损线性化与无限记忆。

若有限特征来自attention期望的importance sampling，质量还取决于proposal是否代表当前query群，而不只取多少随机features。把连续位置均值当landmark简单且便宜，但远处相似queries可能被拆开、邻近不同queries又被混合；可按query相似性分簇，用各簇均值形成proposal，并直接用proposal均值作确定性features，去掉该次随机采样，形成另一种确定性近似。这不是softmax精确等价，也不同于给所有query一份固定recurrent summary；分簇、landmark预算与完整恢复训练共同定义替换算子。

[LARA++的有限视觉蒸馏](https://arxiv.org/html/2611.22947v1#S7)支持该分支，但更少landmarks会明显损害细粒度分割，按固定比例增加landmarks又使clustering二次增长。少FLOPs仍可因小kernel launches与traffic更慢；同harness A100的FA2/FLA对照、视觉恢复质量和GPT2因果state节省是不同评价域，不授所有linear attention、从头训练hybrid或超长窗排序。Proposal/聚类、teacher与恢复、state/临时量和全模型质量均付费；长程支持、细粒度质量或净费用不合时，保更宽features、原dense或已验hybrid，不由相对Top1接近、局部低内存或长度外推批准无损替换和普遍加速。<!-- source-family:SF-2026-ARXIV-2611-22947 -->

为什么有限核通常只能近似原softmax，可以直接展开指数：`exp(q·k)=sum_n (q·k)^n/n!`，每阶内积可写成q与k的n阶张量特征内积，于是各阶都能维护递归的key/value统计。精确重写却需要无限阶；朴素第n阶特征宽度按`d^n`增长，固定截断购买的是有限状态与误差的交换，不是免费的精确softmax缓存。[受限递归分析与消融](https://arxiv.org/html/2507.23632v1#S3)在小规模语言建模中观察到增加阶数接近softmax、门与归一化选择影响稳定性，但不证明任意线性kernel都等于同一Taylor截断，也不使学习到的norm替代逐输入等价。高阶状态、归一与训练费用须同质量回归结算；长程细节或数值不合时，显式K/V、较低阶核与已验hybrid仍应共存，不由“可递归表示”推出实用定内存精确替换。<!-- source-family:SF-2025-ARXIV-2507-23632 -->

核的执行费用较低，也不自动说明它能从有限demonstrations学会所需任务；还要限制任务函数和上下文分布。一条[受限ICL泛化分析](https://arxiv.org/html/2607.00479v1#S3)对指定的非归一化linear-Transformer函数类，以variation-norm目标、iid任务及任务内iid样本、矩条件、相对Gaussian参考的density-ratio和各向异性特征谱衰减约束，把速率与有效方向的复杂度联系起来。这里dimension-independent只指误差界的指数，常数仍可poly(d)，相应构造还随任务数扩大模型、取每task样本量为N³；它不是固定pretrained checkpoint只用少量token即可替换softmax的结论。测到一个投影矩阵的谱衰减，也不证明自然语义分布满足这些资格，转换现成模型仍是待验证的设计视角。特征/covariance估计、样本、求解与模型/state驻留都付费；正则、分布或有限质量不成立时，保显式Attention、原核/混合路径与实际ICL任务回归，不由理论指数批准无损线性化、无限context或净服务加速。<!-- source-family:SF-2026-ARXIV-2607-00479 -->

给矩阵状态加遗忘门后，归一化量也必须与实际读出的历史权重相容，不能因为额外除以一个标量就继续称为 value 的归一化加权和。若 gate 对不同 value 通道分别衰减，先累积各通道的 key 质量、再把它们平均成一个分母，会改变各通道的相对尺度。取两步、一个 key 维度和两个 value 通道，令 query 与两个 key 都为 1、两个 value 都为 `(1,1)`，第二步 gate 为 `(0.9,0.1)`；状态成为 `(1.9,1.1)`，以平均质量 `1.5` 相除得到 `(19/15,11/15)`，已不保持相同 value。这个[受限归一构造](https://arxiv.org/html/2509.18467v1#S4.SS2)仍可作为可训练的不同算子，却不能继承前述 S/z 桥的全部解释；将 gate 限制为各 value 通道同权是额外条件，不是实现时可默补的事实。对 Q/K 增加短因果卷积可以提供局部特征，不能消除这一读出区别，也增加小缓存与计算。蒸馏后的长检索改善仍可能伴随短任务退步，teacher 前向、适配与全部状态费用也须结算；等价条件或质量不成立时，保留有明确质量状态的归一核、显式 Attention 与局部窗口混合路径，而不是用“normalized”标签承诺无损替换。

<!-- source-family:SF-2025-ARXIV-2509-18467 -->

有限状态也可先定义一组可学习 prototype 通道，让每个到达 token 对通道产生归一化写入权重，再由各通道累积过去 value 及相应 mass、用不同衰减尺度维护因果 EMA；当前 token 先读取截至上一位置的通道摘要，再将自身写入供后续读取，而非逐项历史 KV。这里 prototype 提供固定数量的读写坐标，不等于发现了独立人类概念；past-only 边界、衰减、mass normalization 和 reset 须作为同一状态接口，不能用未来 token 更新当前读取。它是重新选择历史 factorization 的模型分支，不是原 softmax 的精确缓存压缩。<!-- source-family:SF-2026-ARXIV-2602-11852 -->

通道数固定可使历史状态不随长度增长，却把细节、写入冲突和长程召回转为容量问题，训练 graph 与投影/归一化工作也未消失。[ProtoT 的受限小模型对照](https://arxiv.org/html/2602.11852v1)中，更长 context 的 perplexity 可反退，短 context 训练吞吐亦低于 Transformer；单 H100 长 context 推理的局部交叉点不能代替全训练或服务 SLO，可命名 prototype 更不认证内部推理 faithfulness。EMA 尺度、低 mass 或任务回归时，完整 KV、有限 kernel summary 与已有 SSM/hybrid 继续共存，应联验任务质量、真实状态费用和端到端执行，而非因长度复杂度或解释性标签默认替换。<!-- source-family:SF-2026-ARXIV-2602-11852 -->

固定bank的总容量与每token活跃的读写量还可以分开：先由当前输入为全部m个memory rows打分，再让同一top-k支集同时决定写入和读出；未选row保持旧值，被选row按归一化affinity与更新门保留/写入，读出再聚合这些row。这里稀疏的是状态访问，不是删除未活跃容量，也不是只让FFN选择少量experts；在本层输入已知且更新对旧state仍为仿射时，训练可保scan结构，而Decode携带完整bank逐步推进。

[Factorization Memory的有限对照](https://arxiv.org/html/2511.00315v1)支持比较这条容量/访问分工，却仍要付全m打分、bank驻留、投影和稀疏路由费用；固定很小k可随m增长而饱和，扩大bank不保证所有信息都可取回。其短窗loss需要更多compute、部分下游任务反退，长文预测loss与单H100平均生成计时也不证明精确远程召回、任意大模型替代或服务SLO。训练、形状/kernel与全长度任务回归都计费，访问支集、质量或净费用失配时，保dense bank、更宽k、显式Attention或hybrid，不由少量active rows签发无限记忆。<!-- source-family:SF-2025-ARXIV-2511-00315 -->

固定状态也可以只接管远历史，而不是替换全部精细访问。视频的 chunk 内及相邻边界对运动连续性敏感，一条受限混合分支在局部和重叠区域保留 softmax，在更早历史用可学习 kernel summary，并对两部分共同归一化；重叠 token 必须从远历史集合排除，不能计算两次。因果边界按 chunk 而非每个空间 token 定义，所以 chunk 内双向访问不等于读取未来 chunk。这里购买的是不同距离的表示精度分配，不是原 softmax 的精确压缩。

已有双向 teacher 也不能直接换上因果 summary 就保持行为。可先固定原 block，只学习 query/key feature map 去匹配 teacher activation，再以全模型目标修复局部适配留下的跨 chunk 偏差；后一步增加训练费用，并让这条路径区别于单纯 runtime cache 优化。ReHyAt 的视频受限对照支持这一适配分支，但递归公式把全部远历史重复加入累计状态，字面上不足以证明与并行形式等价；也仍保留部分 full-attention block，不能据局部状态定长宣布全模型无限时长定内存。物理控制与人偏好并非全面改善，mobile block 时间也不等端到端生成 SLO。精确回读、适配质量或递归一致性不满足时，原 full attention、局部窗口及直接训练的 recurrent 路径继续共存。<!-- source-family:SF-2026-ARXIV-2601-04342 -->

有限核状态的长度线性还须兑现到训练IO。对可分离的因果核，前向可累积prefix状态，反向则从末端累积suffix贡献，按需重算而不让通用autograd保存每个位置的完整外积；这是同一受限算子的物化选择，不是把softmax精确改成线性。[一项CUDA前后向重排](https://arxiv.org/html/2510.21956v1)使用单位化Q/K与1+qk核，支持比较状态驻留、重算和线程数据复用；仍有维度、输入/输出与投影费用，论文求和索引的表面不一致也不能代实现等价证明。相同步数收敛较慢而墙钟较快是两种结果，不能把A6000/FP32的局部倍率借给所有精度和服务。应分别验算子数值、同质量训练时间与真实内存，维度、质量或kernel支持不合时保普通显式Attention、成熟线性核或hybrid，而非只按O(L)选型。
<!-- source-family:SF-2025-ARXIV-2510-21956 -->

### 从固定动力学走向选择性与耦合

另一种记忆并不压进同一个固定状态，而是显式保留若干旧状态：在对角一阶递推外，加入延迟状态的反馈，用相邻两格历史的插值表示非整数delay。[受限delay分支](https://arxiv.org/html/2607.10244v1#S3)由此可让每步更新只读有限位置，但buffer容量随最大delay增长，不是普通SSM同样大小的state突然获得免费精确远记忆；delay的可学习小数部分也不等可微的任意索引。固定标量、零输入的系数绝对值和小于1给一条充分稳定条件，不能自动签全非线性网络、任意历史或训练梯度稳定。频域训练还须从含延迟的transfer function取kernel：有限IFFT会混入循环alias，contour damping虽可压alias，却增加反缩放的舍入压力，padding长度本身不保证无限echo精确。应共同绑定最大delay、插值/索引、初始历史、读写顺序、稳定参数化与FFT数值；全部历史驻留、workspace、训练和真实长度质量/定制kernel回归都付费，专用CUDA对未特化baseline的速度不能全归架构。有限synthetic结果不授大LM质量或任意远程检索；容量、数值或目标不合时，保原固定state、显式Attention/窗口与已验hybrid，不由常数步计算批准常数内存或无限上下文。

<!-- source-family:SF-2026-ARXIV-2607-10244 -->

状态转移还可在输入驱动上另保一个慢变量：先令v_t=beta*v_prev+alpha*u_t，再让h_t=A_bar*h_prev+v_t，堆叠[h,v]后得到可组合的block-triangular仿射递推。[受限momentum-state分支](https://arxiv.org/html/2511.21550v1#S4)增加驱动的历史支持，不是optimizer梯度或真实物理速度；alpha未含1−beta时也不等归一EMA。两个极点/读出和实际时间跨度须分别验，固定beta<1时beta^T仍衰减，近1特征值既不保所有方向梯度，也不独自保证主状态稳定。初始化、两状态/输入gate、scan组合/舍入和读出应共同保存；原梯度指数/界常数未齐不补通用recipe。全部额外state/complex支路、训练/选beta与长度/真实任务回归都付费，同O(LN)非零常数费。IMU局部取舍已有更慢/更多memory，不能搬为LM长窗净收益；状态、数值或预算失配时保原一阶SSM、较窄已验慢状态、显式Attention与hybrid，不由momentum或scan名称批准任意长无衰减、无爆炸和全模型加速。<!-- source-family:SF-2025-ARXIV-2511-21550 -->

输入相关不必一概等于失去卷积并行：另一类模型先以因果local算子生成两条序列v与g，再令`y_t=Σ_(j≤t)v_j*g_(t−j)`，以至少2L零填充的FFT乘积、逆变换及前L截取实现线性而非循环卷积。两路只消费各自prefix时，此输出不看未来，却将同一实例的mixing限制为每channel的下三角Toeplitz结构，不是任意query-key匹配，也不自动获得SSM的定长递推state。[必要因果结构与反侧](https://arxiv.org/html/2605.00292v1)中，局部attention/短conv仍有价值，精确检索低于完整attention；标准FFT也须支付投影、padding/workspace与整段计算，训练吞吐不等逐tokenDecode或服务SLO。检索精度、在线state或净成本不合适时，保留完整/窗口attention、已有SSM及匹配过的hybrid，而不把O(LlogL)当普遍替代证明。<!-- source-family:SF-2026-ARXIV-2605-00292 -->

固定 dynamics 还把“状态能否稳定运行”与“这些 dynamics 能否高效学出”分开。在线数据和更新预算很少时，预设 recurrent basis、只拟合 readout 是合理分支；开放学习 pole 则增加 BPTT、识别和曲率压力。[受限线性分析](https://arxiv.org/html/2602.21454v1)中，两非重合实 pole 即使都远离 unit circle，其无限 impulse-response 平方误差的最优 Hessian 也可在 pole 相近时变得任意病态；forward 稳定不保证 pole-learning 好优化。互异非零 pole/gain、零初态、无噪声及已知可逆输入下的有限识别条件，不能迁成 noisy 神经网络的样本/收敛保证；无线实验的 recurrent-matrix condition number 也不是 loss Hessian。固定 basis 用较简单更新换取表达限制，basis 与任务失配或数据充足时仍应比较 learned transition、输入相关 gate 与显式 Attention，而不是因局部曲率反例宣布所有 pole 都不该学习。<!-- source-family:SF-2026-ARXIV-2602-21454 -->

固定reservoir也可以由可编程的物理动力学承担，而不让训练每次都回传到完整状态转移：先用持久配置选择器件的响应regime，再以输入脉冲激发短时状态，从这些瞬态取特征，只拟合后端readout。持久配置与快状态因此是两种不同变量，前者不是为每条输入保存长期事实，后者的衰减常数也不是任务可回忆长度；输入幅度、节拍、初始化和读出时点共同决定模型接口。改变其中任一项，都应重验状态支持与目标任务，不能只凭器件仍有两种记忆行为沿用原模型。

[一项双记忆FeFET的受限对照](https://arxiv.org/html/2511.07830v1)展示非易失极化配置与volatile channel relaxation配合数字ridge读出的分支，但局部时间常数近似不等完整非线性网络定理，单一合成序列也不证明普遍echo-state性质或语言记忆。更少state不能单独抵消较差误差或更多能量，reservoir局部能耗须与编程/初始化、脉冲和测量外围、特征归一、readout训练/执行及重校准共同计费；微米器件测量与纳米仿真更不能合成已制造阵列。动力学漂移、输入时间尺度或净质量费用失配时，保留数字fixed basis、较完整可训练递推与显式历史，不让微观保持时间签发可学性、任务无损和量产就绪。

<!-- source-family:SF-2025-ARXIV-2511-07830 -->

固定递推的初始化也不必完全与任务无关：先从有标签训练样本估输入—目标cross-covariance，把其频率幅度当作任务proxy，再预拟合首层LTI的频率响应，随后交给主网络训练，是一条有监督的预校准分支。[受限S4D实验](https://arxiv.org/html/2509.20789v1#S4)支持偏好失配时比较这条路径，但不能把cross-covariance当完整非线性任务结构；原初始化已匹配时可能近无益甚至反退，多层可训练或输入相关的selective状态也不继承固定特征kernel的结论。有限causal卷积矩阵的谱不精确等于采样频响，归一谱匹配亦不约束未归一目标的增幅，因此不从更贴近一条任务频谱推导普遍泛化保证。样本/标签人口、白化或截断、序列展开与采样、首层预拟合及后续训练应共同留档；统计估计、FFT、每head预拟合/搜索、全部主训练和迁移回归都付费，少数据不自动等净省计算。任务统计、数值或预算不适配时，保留默认初始化、较少校准、固定basis或已验hybrid，以独立任务曲线选择而非把频率峰命名为真实语义。

<!-- source-family:SF-2025-ARXIV-2509-20789 -->

<a id="ptd-frequency-and-basis-conditioning"></a>

拟合哪一段频响是一项选择，能否用数值可靠的坐标表示同一套初始动力学是另一项。希望把 HiPPO 的 DPLR 初始化换成对角状态时，在给定输入上逼近旧输出，不等于在整个频率范围内保持旧系统响应；直接对原矩阵换基也可能放大舍入误差。[先扰动再对角化的受限分支](https://arxiv.org/html/2310.01698v1#S4)先对状态矩阵作小扰动，再将输入和读出变到同一特征基，分别检查相对原系统的初始频响偏差和特征向量矩阵的条件数。扰动太小，换基仍可能病态；扰动太大，条件数改善也补不回原来的动力学。初始化的分解、选择和换基需要预算；局部频段加噪和 LRA 结果只刻画作者设置，Path-X 也并非每组改善。频响或数值条件不合时保留 DPLR 或已验证的对角初始化，不由初态近似批准训练后泛化、普遍耐噪或服务加速。<!-- source-family:SF-2023-ARXIV-2310-01698 -->

同一递推公式的表达力还取决于算术语义，而非只有state维数：在排除NaN、更新为自映射、固定乘加舍入顺序并按时间完成递推时，非负diagonal浮点更新是有限有序状态上的单调映射，无法形成parity所需的非平凡周期；允许负乘子则已经改变条件。相反，明确采用p-bit unsigned wraparound的`q←q+1 mod 2^p`可形成周期，并不等于普通量化总能增强能力。[必要构造与反例](https://arxiv.org/html/2606.01765v1#A10.SS2)只支持这些算术/读出条件，非2幂模计数仍有边界，也未证明训练能找到构造。Accumulator、overflow/rounding、求值顺序和readout须进入模型身份；编译重排、scan或precision变更另验状态轨迹与任务，条件不符时保留原递推或显式历史，不由实数公式、有限状态或一个存在性构造签发任意长度精确记忆。<!-- source-family:SF-2026-ARXIV-2606-01765 -->

非负对角递推仍能维持可覆盖的离散记忆。[有限精度的 SSM 表达力研究](https://arxiv.org/html/2405.17394v1#S3.SS3)给出两层构造，第一层记录最近的指令，第二层只在写入指令后覆盖保存位，其他时刻保持旧值。在小数位数固定、整数位数不设上界且非负对角转移依赖输入的模型类中，定理 3.4 将可预测建模的正则语言精确限定为无星正则语言，这里的建模指识别每个合法前缀的可接续符号。该构造只界定给定任务可以要求怎样的更新和读出，训练能否找到它以及真实模型能否跨长度泛化仍要分别验证。<!-- source-family:SF-2024-ARXIV-2405-17394 -->

固定卷积核擅长稳定的距离规律，却难以让某次写入随内容决定“记住还是忽略”。Selective SSM 让步长 Delta、写入 B 和读出 C 依赖当前输入，离散后的转移便随 token 改变；不必把基础 A 也改成逐 token 预测。固定卷积不再适用，但在本层输入已知时，仿射状态更新可组合成 parallel scan，Decode 仍逐步递推。并行 scan、融合与反向重算解决执行问题，不证明模型能保留无限关联。

输入相关的写入与读出，也会使“哪些state mode重要”随上下文改变，而不只改变一份固定state的数值。在本层输入轨迹已固定、各mode不交互的对角实现中，可把输出写成各mode的post-gate贡献与skip之和，再记录贡献的Gram矩阵；删除一组mode的平方输出误差含该组全部交叉项，不能只加对角能量。[受限state-usage仪表](https://arxiv.org/html/2607.11796v1#S3)由此能核某个keep-set在该轨迹上的误差，但能量top-r不等全Gram最优，改变前层后也不能把原误差身份直接复合到整网；Mamba-2后接的gated normalization还会耦合mode，精确分解须止于pre-norm。有限freeze-signal对照支持写入B对重要集迁移的作用，不认证所有模型的唯一语义机制。先完整读被评分窗口再选mask的两遍oracle只给headroom，同窗可低于unpruned也不证明提前可预测的剪枝器；半窗/prefix选择仍有明显缺额。应共同保存输入/窗口与calibration人口、mode/层、gate和读写信号、交叉项与量尺，以及mask何时获知哪些tokens；捕获/重建、Gram或online计算、全部校准/双pass与真实端到端质量费用都付费。数值、可用前缀或净预算不合时，保完整state、较保守静态选择与显式Attention/hybrid，不由局部精确误差或较小有效order批准无限关联、普遍无损压缩和实际吞吐收益。

<!-- semantic-body-binding:SF-2026-ARXIV-2607-11796:gram-instrument -->

判断这些动态是否真的超出对角递推，不能只看当前坐标里的矩阵形状。在同一实数或复数域上，若整个可实现的transition family两两交换且每个成员都可对角化，经典同时对角化条件便给出一个与输入、时间无关的固定basis；连同写入、读出和初态一起换基，输出与原有输入窗口保持不变。[受限SSM分类](https://arxiv.org/html/2611.03101v1#S2)区分了这件事与仅有input–output等价：当转移可逆时，也能用依赖完整前缀的坐标把transition变成identity，但历史依赖被移进写入和读出，不能据此宣称仍是原来的token-local接口或免费并行算法。这里的条件只判定指定实现的固定基类，不排序整套网络能力；局部接口可传更多独立value，也不保证自然语言loss更低，作者有限单seed语言模型对照就未把较高局部写入—读出秩的合成召回优势转成这种收益。换基后的参数生成、前缀状态与数值/训练成本仍须分别结算；需要保留顺序效应、窗口约束或精确回读时，保留原非交换更新、显式Attention与已验hybrid，不用形式等价取消实际接口限制。<!-- source-family:SF-2026-ARXIV-2611-03101 -->

Selective参数的生产还可以有多个候选，而不为每个expert复制一份历史状态：在B、C和Delta等输入相关投影上用top-k专家汇聚参数，再由这些参数形成离散转移/写入，交给共同的SSM scan；输入、gate与输出的channel投影也可另用专家。路由改变的是本步算子怎样被提出，不能把expert数直接当独立记忆数，也不同于只在FFN增加MoE容量。固定state仍要承担写入冲突与远程细节丢失，router和全expert权重、投影/dispatch及训练预算并不因少量active分支消失。

[MossNet的受限参数混合研究](https://arxiv.org/html/2510.26182v1#S2.SS2)给出这条分支，但其印出的attention展开把历史位置路由写成当前概率，且cross-head/shared-value形式本就不是传统MHA；不以该等价标签认证表达力或任意SSM转换。大模型另含局部attention，active参数/同token预算也不等同总容量和训练费用；短窗内存、部分质量与GPU吞吐仍有反侧，mobile CPU量化不可拼成GPU全域优势。参数/状态身份、全部训练、router/局部KV和目标长度回读须共同验收；质量、容量或执行费用失配时，保普通selective SSM、FFN-MoE或显式Attention/hybrid，不由专家数批准无限记忆、全模型常数内存或生产净速。<!-- source-family:SF-2025-ARXIV-2510-26182 -->

参数混合还可以显式区分任务恒定偏好与当前输入的选择，而不把每个task都变成独立state模型：从共享视觉backbone各stage形成task feature，分别用task router选择共享参数experts，在原linear产生的B/C上加expert混合与learned D维task向量的空间broadcast，再交给同坐标的selective scan。[一条受限多任务参数分支](https://arxiv.org/html/2511.14503v1#S4)中的prior是训练参数，不是第二条SSM的输出、每图groundtruth或另一task当前hidden；共享容量/共同训练也不等运行时task之间写同一历史state。采用时须绑定task集合、feature宽度、router/原linear/固定prior的相加、B/C与Delta的序列坐标及各task读出，不从global interaction名称补未披的跨task状态协议。

空间序列可沿四个方向分别执行Hilbert展开，将输出inverse回原grid后求和，再与local skip、stage权重和taskdecoder消费；有限多方向取舍不保证全部二维邻接、旋转不变或任意动态稳定。原双softmax/TopK归一、方向state初态/shape与裁剪未唯一闭合时，不补原精确recipe；文字把输入交给全部expert后加权，也不能把TopK直接算作只执行K/N。有限dense任务有深度、法向、saliency和boundary反退，Δg依每张表baseline归一，不是统一accuracy/跨表可直接相减的pp；更多expert/扫描亦非每项都优。共享ViT、全部task卷积、可能dense的expert、四向scan/重排与驻留、stage融合、训练标签/调参与全任务回归均付费。Task支持、坐标、旧任务质量或总预算不合时，保原linear/selective SSM、普通扫描/共享adapter或专用taskdecoder，不由固定prior、专家数和序列线性批准无负迁移、真实几何/行动安全与全模型净速。<!-- source-family:SF-2025-ARXIV-2511-14503 -->

内容门控的收益还要与被抑制信息的位置一起验收。一个受限的加权读出分支，让当前样本的写入门乘上后续forget门的连乘；学会压低已见噪声模式的写入，可以减少污染贡献，却不能同时保证更远的干净样本仍被保留。[Mamba ICL的有限二分类对照](https://arxiv.org/html/2510.00399v1#S4)在噪声靠近query时出现明显退步，甚至低于所比linear Attention，说明局部门不是免费的鲁棒性。训练中的正交模式、污染标签和clean query不代表开放语义噪声，门值也不是事实或攻击真值；论文印式初态消项与强收敛桥未闭，不照成通用执行配方。噪声构造、训练、状态/门和不同距离与污染人口的完整回归均计费；远程支持、噪声迁移或净预算失败时，保留显式Attention/完整历史或已验hybrid，不由局部抑制签发任意上下文防污染保证。<!-- source-family:SF-2025-ARXIV-2510-00399 -->

输入相关门还可参与上下文中的特征学习，而不只决定噪声是否写入：对有标签demonstrations，让递推统计同时依赖输入与label的非线性，再由当前query读取任务相关方向。[受限single-index分析](https://arxiv.org/html/2510.12026v1#S3)说明在特制二阶embedding、对角可训练映射与两阶段训练下，这条路径不必退化为固定kernel的同一种读出；它不是所有selective SSM已经实现的算法。Gaussian多项式任务、相关方向位于标准基的低维子空间等条件，决定了理论可用的特征与数据支持；test样本数按内在维度计，不会取消预训练人口、宽度和参数存在性中对环境维度的依赖。构造/可学习性、有限数值网络与真实开放ICL须分别验收，实验的多层模型也不冒作单层定理逐字实现。Demonstration与label权限、embedding/门/训练阶段和全部预训练/任务回归都付费；任务支持、噪声或净预算失配时，保固定特征/普通递推、显式Attention或已验hybrid，不由有限低维任务批准定长state能免费学任意函数与无限上下文。

<!-- source-family:SF-2025-ARXIV-2510-12026 -->

遗忘位置还必须对应输入的真实几何，而不只对应展开后的序号。图像按栅格排成序列后，相邻序号未必是二维近邻，统一距离衰减也未必适合当前生成任务；一条[受限空间门控分支](https://arxiv.org/html/2507.01652v1)让栅格位置参与递推gate。在`S_t=Diag(lambda_t)S_(t-1)+k_t v_t^T`中把某边界的`lambda_t`设为1，只停止这一步旧state的衰减，并不清空历史、切断跨行信息或恢复全部二维依赖，不能把这种操作称为state reset。原有限ImageNet对照中，空间gate改善部分FID，precision仍可低于softmax；长度线性也依赖固定state维数，不能取消二维布局、训练与串行生成的质量—费用验收。应共同冻结tokenizer、网格宽度/扫描和边界约定、gate及state读写，结算重新训练、投影/kernel、完整采样与decoder费用；布局迁移、递推身份未闭或质量/预算退步时，保留原gate、显式局部或完整Attention，不由一个空间规则批准通用视觉邻接或无损替换。
<!-- source-family:SF-2025-ARXIV-2507-01652 -->

剪去一个视觉 token 可以省掉它的输入写入，同时仍让递推经过原扫描位置。[受限视觉 SSM 对照](https://arxiv.org/html/2409.18962v1#S4.SS1)用位置图在删项处跳过输入写入，已有状态继续推进。在固定转移的简化例子里，两个保留位置 `q_i`、`q_(i+1)` 之间要按原间隔施加 `A_bar^(q_(i+1)−q_i)`，压紧索引后只推进一步会改变衰减。选择性递推仍由相应的逐位置状态转移决定，原间距无法补回被删的观测。位置图、索引和状态推进都要计费。ViM-S 的有限对照中，对齐减少了剪枝后的准确率损失，也降低了部分吞吐收益；布局变化、下游结果或吞吐预算无法通过复核时保留密集路径。<!-- source-family:SF-2024-ARXIV-2409-18962 -->

即使每层都能递归更新状态，整序列 embedding 也未必已经按长度定内存执行：若先让全部 tokens 过第一层再进入第二层，中间激活仍随长度保留。另一种执行顺序让固定大小的 chunk 连续通过全部层，每层保存自己的递归 state，下一 chunk 再接着这些状态计算，最后由 EOS 读出整段摘要。[有限线性时间 embedding 实现](https://arxiv.org/html/2604.18199v1)利用块内 dual 并行与块间递归，将长度项从激活驻留移到固定 chunk；这里是固定模型、batch、state 维度与块大小下的内存口径，state 维度随长度增长就不再是同一保证。Causal state 可传递与 dual 算子是前提，不能直接套到双向 Transformer，代数等价也不等 BF16 逐 bit 一致或长序列信息无损。状态保存、块内算子、所有层投影和 embedding 训练都付费，硬件/batch 改变还须重选 chunk；质量或长程读出不达标时，保留完整或滑窗 Attention、原递归路径与独立质量验收，不从 O(1) 状态推普遍替换能力。<!-- source-family:SF-2026-ARXIV-2604-18199 -->

当任务在开始时已给出整个预测区间的位置或时间特征，逐 token 因果读取就未必是必要约束。可以仍让每层沿一个方向递推，却把该层末状态加到下一层的可学习初状态，使早位置在后续层间接读取整段已知输入。未来位置只有已知特征、没有未来真实值时，这不是偷看预测答案；但它也不是每层做反向扫描，更不能继承前一分支的 chunk 到达即完成所有层的流式执行合同。

[TempoPFN 的受限时间序列对照](https://arxiv.org/html/2510.25502v1#S3.SS1)支持这种跨层初态分支，而非线性 recurrence 本身足以替代任意 Transformer 的结论。其层内卷积、MLP、时间编码与合成训练仍参与能力形成；较短消融与主训练预算不同，部分短期误差指标及其他开关组合仍有反退。末状态传递、整段中间激活、训练数据制备与完整区间读出均计费，不能把固定状态或一次前向叫作零额外费用。输入尚未到齐、任务要求严格自回归或独立质量/预算不合时，保留原因果递推、显式双向编码或 Attention，不让已知未来位置替未来观测和无限记忆签字。<!-- source-family:SF-2025-ARXIV-2510-25502 -->

输入相关Delta规定了可调接口，却没有规定该调哪一层、哪项activation。一个[局部SSM诊断分支](https://arxiv.org/html/2602.22719v1)先以token-weighted activation的entropy/敏感性定位，再用逐项消融筛Delta-sensitive分量，最后在固定调整人口上搜索scalar gain；几何指标只提假设，不能替代消融，也不把未给完整basis的“subspace”直接实现成投影。有限Mamba-130M/Pile调整中，所选层在一项IFEval对照只维持baseline，随机或high-variance选择反退，其他增益不授所有steering都有效。训练另一种多timescale/gate/sparse-attention架构是不同bundle，不能借它给局部gain归因；其约2.8倍per-token/1.5倍净计算与每层参数成本也不支持“256参数即可忽略”的统一口径。诊断、消融和gain搜索均付费，完整hardware/dtype/SLO未披露；目标人口变化或质量下降时关闭额外gain，保留原selective recurrence或显式Attention，不以entropy降低认证无限记忆。<!-- source-family:SF-2026-ARXIV-2602-22719 -->

长度外推的校准还要明确缩放施加在哪里，而不只选择哪一层。在对角selective recurrence中，历史转移含有`exp(-A ΣDelta)`，但调Delta还可能同时改变写入项，因而不能仅由转移乘积相似就把它与直接调转移参数视为同一干预。[受限Mamba长度对照](https://arxiv.org/html/2509.19633v1)把转移参数作为另一校准入口，冻结基座后按长度/任务搜索缩放；这不等于已获得任意输入下的稳定谱配方，原文A与log(A)缩放及离散化口径仍需核清，所印稳态积分/归一推导也不能作为通用保证。固定线性系统在独立输入下的状态方差、selective网络的实际状态轨迹和长程任务质量是三个验收对象；更小状态范数不认证保留了所需信息。校准要记录实际参数变换、写入/遗忘接口、样本长度与目标，计反复前向或反传、逐层搜索、原模型和完整下游回归费；受测A校准在部分长度/任务仍弱于Delta或过滤分支，常数缩放也可恶化。未知长度/输入、数值或质量预算不成立时，保留原参数、Delta-only校准、小窗口或显式Attention/hybrid，不从少量可调参数授无限记忆、无损或净加速。

<!-- source-family:SF-2025-ARXIV-2509-19633 -->

输入响应与转移时标分开校准，还不够：若输入gate的bias改变，同一activation人口上的softplus分布也变了；为匹配目标sensitivity而调bias后，必须联动补偿transition参数，才仍对准原目标timescale。[受限DAMI分支](https://arxiv.org/html/2610.41994v1#S3)先用实际逐层activation校准gate响应，再以同人口的平均softplus调整decay，是双目标依赖接口，不是任意b/A各自独立初始化；低—高—低层profile只是所测target，不是新默认。decay envelope忽略后续写入干扰，不代表真实内容无损寿命；约100M模型/5Btokens的短外推与部分真实任务反退，也不授LLM尺度普胜。Activation采集、搜索/补偿、重训和下游全回归都计费；人口、数值或质量失配时保原参数、独立校准诊断或显式Attention/hybrid，不由预设时标批准无限记忆。
<!-- source-family:SF-2026-ARXIV-2610-41994 -->

固定状态的容量还取决于内部耦合，而不只是维度大小。对角转移便于 scan，却限制状态间混合；一种替代分支让每个通道的多阶历史组成 companion state，再在小块内使用稠密 channel mixing。前者增加时间阶数，后者增加通道耦合，两者不能混称为更大的同一种记忆。[结构化递推的受限证据](https://arxiv.org/html/2602.12021v1)还把稳定控制落实到联合的输入与状态权重：将一行全部 recurrent 系数和 input gate 的绝对值和限制在 1 以内，零初态且输入有界时，状态的无穷范数不超过输入的 supremum；非零初态则取初始状态范数与输入 supremum 的最大值。仅检查每个时刻转移矩阵的特征值，不能替代时变乘积的这个条件；该前向有界性也不证明梯度不消失或渐近收敛。

更强的状态耦合会改变执行合同：块大小为 m 的稠密 transition 在 scan 合并时引入 m³ 级矩阵运算，扩大多阶 state 也增加 hidden/state 预算。作者的较大 block 存在质量反退，训练 kernel 的收益还依赖形状与硬件调优；不能由 parallel scan 可用推出任意块大小都更快、更准确。需要更强混合但可承担状态和 scan 成本时才考虑这个分支；质量、预算或执行收益不足时，保留对角/更小块递推或显式 Attention，而不是只按状态维数宣称长程容量。<!-- source-family:SF-2026-ARXIV-2602-12021 -->

非对角耦合也不必一律支付稠密矩阵乘积的scan成本：可以把转移写成每列只有一个活跃位置的索引矩阵与复数对角幅相的乘积，允许不同列汇入同一行。用每列的目的地和非零值存储时，两个转移的复合只需索引gather与逐列乘法，结果仍属于同一结构；这让该递推的合成工作随状态维度线性增长，但不使生成这些转移的稠密字典、MLP、读出或完整训练也免费。一个[受限状态追踪分支](https://arxiv.org/html/2509.22284v1)以抽象精确矩阵和指定状态编码构造确定FSA，实际离散选择、surrogate梯度、读出与数值精度仍须分别验收，理论可表达不证明训练会找到任意长度正确解。状态有界还需要共同的收缩余量与有界写入，不能只看每步幅度小于一；它也不等信息无损。生成器可能成为主要瓶颈，部分状态任务与长序列指标仍失败；全部字典/状态、搜索、训练和任务/执行回归均计费。结构、数值或净收益不合时，保留对角/较小块递推、显式Attention或hybrid，不从线性scan和有限状态构造签发通用长程记忆或LLM吞吐保证。

<!-- source-family:SF-2025-ARXIV-2509-22284 -->

历史压缩与关联访问也可以保存为两个不同状态：temporal SSM总结近期输入，再由它提出write/query address、value与gate；另一个polynomial-basis bank表示地址上的函数，按当前预测残差沿该地址的basis向量更新，读取则计算query的basis内积。这样相近地址的干扰由显式reproducing kernel描述，而不是假设有限state记录完整token archive。[受限关联记忆实验](https://arxiv.org/html/2602.21340v1)只展示小规模recall与地址图；write gate和epsilon令更新不必严格插值成功，basis截断、碰撞、额外bank与求值/训练都有成本。需要精确访问或容量失配时，保留显式Attention/KV，不由可解释地址图推导foundation-LM吞吐或无限记忆。<!-- source-family:SF-2026-ARXIV-2602-21340 -->

### 从累加到定向编辑：写入、擦除与训练并行

状态递推确定以后，还需要决定每次写入怎样处理旧关联。普通 linear attention 可以把历史压缩进固定大小的矩阵状态 `S_t`，却会让不同 key-value association 在有限维度中碰撞；统一 decay 能快速遗忘，但会同时衰减所有记忆；纯 delta rule 可以沿当前 key 定向改写旧 association，却不擅长在 context switch 时整体清空无关状态。Gated DeltaNet 将两种控制组合为：

```text
S_t = S_(t-1) [ alpha_t (I - beta_t k_t k_t^T) ]
      + beta_t v_t k_t^T
o_t = S_t q_t
```

先令 `alpha=1` 并假设key为单位向量，则这一步等价于 `S_new=S_old+beta*(v−S_old*k)*k^T`：先读出旧预测，再只写预测残差。沿当前key，读出变为 `(1−beta)*S_old*k+beta*v`，beta=1才在这些条件下完全替换；对另一query q的变化则乘 `k^T q`，所以相近地址仍会相互影响。全局decay再增加对其余方向的遗忘，不能把定向覆盖误读成无干扰的数据库更新。

`alpha_t` 控制全局 state decay，`beta_t` 与 delta term 控制当前 key 方向的定向替换。它把显式的 `T` 个历史 KV 压缩为 recurrent state，并通过 chunkwise parallel form 让训练仍可使用大块矩阵计算；交换条件是 state capacity、association collision、顺序依赖和专用 kernel。论文自身仍把 Gated DeltaNet 与 sliding-window attention 组成 hybrid，说明 fixed-state recall 与显式局部 token access 是互补关系，而不是线性状态已经无条件替代 softmax Attention。

定向覆盖当前 key，不等于删除一段过去的输入。后面即使读到同一批 token，删掉这段记录后，深层收到的 hidden state 仍可能不同，进而生成不同的 key、value 和门控。只把写入时的差额用原轨迹的转移矩阵向后推，漏掉了这些后来产生的差额。完整重放是基线：从记录之前的可信状态开始，跳过要删的片段，再处理其后的固定输入。

[Unwrite 的受限分支](https://arxiv.org/pdf/2612.04321v1#page=6)把这份重放的成本提前：在仍能取得记录之前状态时，为可能要删的记录启动一条跳过该记录的分支；以后同样读入后缀，但独立计算各层状态与写入。到删除时才把当前差额加回。单记录、纯递推、同一后缀及无截断时，这个状态与重放相同到算术精度；低秩截断会引入并传播误差，独立跟踪两段也不能把差额相加当成联合删除。混合架构只 mask 该段的显式 KV 时，后续 KV 仍可能带有该记录影响；保留分支自己的后缀 KV 又需按长度付费。只有目标记录可在写入时标记、且每条分支的在线计算和储存可接受时，才适合用额外维护换较低的删除时延；否则保留可验证的重放。此处处理的是推理状态，不撤销过去的输出、外部动作或持久数据。<!-- source-family:SF-2026-ARXIV-2612-04321 -->

先只考虑没有额外全局衰减的 Delta 写入。若不想手设固定的残差步长，可以直接求下一状态：在 `||S−S_old||_F² + β||S k−v||²` 中，`β≥0` 权衡保留旧状态与拟合当前关联。精确解仍是 `S_new=S_old+δ(v−S_old k)kᵀ`，但 `δ=β/(1+β||k||²)`；当键非零时，沿键的实际改写比例 `δ||k||²` 小于一，正交方向不变。[Longhorn 的受限实现](https://arxiv.org/html/2407.14207v1#S3.SS2)为了用逐元素 scan，把转移中的 `kkᵀ` 替换为仅含 `k_i²` 的对角矩阵。它保留了按键范数调节的步长，却丢掉跨坐标的耦合，因此实际递推不再是上述近端问题的精确解。有限 recall 和语言建模对照应当与这种近似、固定状态容量和专用 kernel 一同解释；需要准确的跨坐标写入或逐 token 回读时，原秩一 Delta 或显式 Attention 仍是不同选择。<!-- source-family:SF-2024-ARXIV-2407-14207 -->

另一种替代分支从一个固定 token 区间内的连续过程推导定向改写系数，而不把当前学习率直接当作离散步长。令区间内的键和值不变，把预测残差沿键写成线性微分方程；由于转移只有一个非平凡的秩一方向，区间精确积分仍是一份秩一写入。若键的平方范数为 λ、连续步长为 β，有效系数是 `(1−exp(−βλ))/λ`；当键为零时状态不动，系数以 β 作极限。[EFLA 的受限方案](https://arxiv.org/html/2512.12602v1#S3)在正步长时让键方向按指数保留，正交方向不变，逐段仍可组合成仿射更新。这里的精确只相对区间固定方程与实数算术，不等于保留旧权重行为、无浮点消差或匹配 softmax 历史。小乘积、低精度、跨块初态与反向都要回对逐步递推，少训练损失也可伴下游退化。各系数及专用 kernel、累乘/重算、重训和全任务费用均计；数值、兼容或全链成本不合时，保原 Delta、显式历史与完整质量回归，不从同阶复杂度或精确一步批准任意训练和推理净速。<!-- source-family:SF-2025-ARXIV-2512-12602 -->

显式历史补偿也不必只保最近窗口：在recurrent写入时，可用gate与prediction残差范数为当前token提出保留分，另存少量历史原K/V，让后续query同时读取压缩state与所选条目。[受限surprise-cache分支](https://arxiv.org/html/2607.02303v1#S3)进一步把state更新所需的unit-key归一与cache读取的sharpening分开，避免为增强显式回读而任意改坏递推的数值合同。这里exact只指所保条目的表示，不代表selector选中了未来query所需内容，更不使输出等于fullattention；写时难预测、更新gate大与永久语义重要是三个不同命题。应保存state/cache版本、score/容量、chunk边界与sink/近期规则、两条读写归一及原位置，分验稀有回读、普通任务和真实cache执行。评分/筛选、显式KV驻留/读取、state与全部训练/质量回归均计费，fullrecompute的matchedrecency读数不替cache decode吞吐；漏选、数值或净成本不合时，保较宽近窗、完整KV/受控retrieval与原已验GDN，不由有限保留数或合成needle成绩批准无限精确记忆和Serving SLO。
<!-- source-family:SF-2026-ARXIV-2607-02303 -->

若不同key channels需要不同遗忘速度，可以把标量`alpha_t`改为逐通道向量，同时保留沿当前key的delta改写。在本节右乘的state约定下，先对旧state右乘`Diag(alpha_t)`，再右乘`I-beta_t k_t k_t^T`，最后写入`beta_t v_t k_t^T`；这两步不一般交换。它细化的是背景遗忘，而不是另把擦除或写入gate完全解耦，也不增加可独立精确寻址的历史槽位。受约束的对角加低秩结构可把chunk内更新组织成矩阵计算，代价是更多gate、累计decay数值与专用kernel；显式Attention或hybrid仍负责压缩状态难以保住的细粒度回读。

[Kimi Linear的受限方法与对照](https://arxiv.org/html/2510.26692v1#S3)支持这一设计选择，但同日官方PDF又纠正chunk传播上界、后继转移起点与初始state；修订不认证其余公式、代码或benchmark已闭合，更不能把修后索引写回v1。实现应从逐步recurrence核对跨chunk carry、输出和梯度，再验证数值与执行收益，而不直接照抄有歧义的展开式。作者同1.4T配方的hybrid对照仍有任务反退，3:1层比例与NoPE并非任意负载的最优解；5.7T发布模型和较大batch理论加速也不能冒充同预算因果或生产吞吐。全部gate/state、显式层KV、训练和kernel验收均计费，召回、数值或净收益不合时保留标量GDN、显式历史和原hybrid。<!-- source-family:SF-2025-ARXIV-2510-26692 -->

同一chunk递推的训练费用，还取决于先对哪份等价计算图求导：先显式构造逆矩阵，再分别反传其产出的中间量，虽容易复用前向代码，却可能保留最终梯度并不需要的adjoint。将delta更新写成三角residual系统后，可先合并输出与后继state送来的residual梯度，再用一次转置求解得到共享敏感度，直接回到输入、旧state与gate；[ReWY的受限恒等与控制](https://arxiv.org/html/2611.01940v1#S3)由此消去expanded WY中的多份中间反向，而不detach历史或改变写入规则。因果三角mask、跨chunk边界和共享gate仍须完整回传，局部乘法数减少也不等整个训练同比加速。融合、重算与存储选择还会改变live range和数值范围；实数等价不授浮点逐bit一致，把原FP32工作矩阵降精度的计时也不能混入同精度收益。局部算子通过不代替全模型gradient与训练验收，原研究部分完整模型只保留超阈值的性能记录。保存/重算、精度fallback、编译profile和全部数值/质量回归均付费；梯度、数值或净预算不合时，保原已验WY/scan与较保守精度，不由7到3或更快backward批准长程能力、全训练净速和Serving保证。
<!-- source-family:SF-2026-ARXIV-2611-01940 -->

旧状态与新写入的比例也可以由归一化质量决定，而不只由自由预测的 gate 决定。以 chunk 为单位，对每个 key feature channel 沿时间维累加 `exp(K)` 得到当前质量 `w_s`，再维护 `z_s=z_(s−1)+w_s`；旧矩阵状态乘逐 channel 的 `z_(s−1)/z_s`，当前 prediction-error 写入乘 `w_s/z_s`。这里 key 的局部特征以 `w_s` 归一，query 则沿 feature 维作 softmax，两者不能交换为同一种逐 token 归一化。这给 delta update 增加了历史质量的相对权重，但没有新增可独立寻址的无限槽位。与两个相邻 chunk 的显式 softmax K/V 共存时，先从该近窗之前的远状态读取，再把即将离开近窗的 chunk 写入 memory，使近窗与远 state 不把相同历史重复计入；这是读写与可见性合同，不是保留全部历史的无损证明。<!-- source-family:SF-2026-ARXIV-2601-06463 -->

质量比仍会稀释旧关联，压缩矩阵仍有碰撞；额外 `z`、query/key 特征、memory 更新和两个 chunk 的 K/V 都需计费。[Gecko 的受限方法与评价](https://arxiv.org/html/2601.06463v1#S3)以 7B、2T tokens、32K 训练与两 chunk 近窗支持这条分工，却同时改变多个组件，不能从 bundle 收益推每个 update 的唯一因果或同总算力。4M-token books 的 PPL 下降不等于 4M 精确检索，passkey 与 essay retrieval 只测试更短的受限范围；短任务 MMLU/ARC-e 对 Megalodon 也有退步。未披露完整端到端 precision、并发与 SLO 时，连续 chunk 或通信重叠不能认证 Serving 加速。质量稀释、数值或任务支持不足时，原受测 GDN/gated update、显式历史与外部 retrieval 继续成立；这里不补用原文有歧义的 EMA bias-correction 式来保证状态或能力稳定。<!-- source-family:SF-2026-ARXIV-2601-06463 -->

若再把定向更新的 `beta_t` 从标量改为逐通道向量，问题不只是让每个维度拥有不同强度，还要让训练侧保住原来的 chunk 并行代数。天真地只在左侧乘 `Diag(beta_t)`，外积仍是 rank-one，却不再是原先两侧同向的对称 `uu^T` 更新，不能直接继承该 generalized-Householder/WY lowering。一个受限折中是以 `sqrt(beta_t)` 同时缩放 key 与写入 value：用对称的 key 外积保留原 transition 的可并行结构，再让 key/value 的独立缩放分别承担擦除与写入控制。这与后文 GDN-2 的 erase/write 分权是相邻设计选择，不表示两者有必然继承关系，也不等于在模型训练中实际运行了 Adam 式二阶优化。<!-- source-family:SF-2026-ARXIV-2604-19021 -->

这种代数兼容性是以更新形状受约束、额外投影/gate 与 kernel 实现成本换来的，不会把有损矩阵状态变成精确 KV。作者的 340M/1.3B、有限训练与长文任务可以检验这个操作点，却不是所有指标胜出：1.3B 的单独向量 `beta` 在 LongBench 为 16.0，低于 KDA 的 16.4；另一变体的语言建模均值也有退步。H800/BF16 上的固定长度与 batch prefill 对照不能推出任意部署的吞吐或尾延迟。旧标量 gate、已有 KDA kernel，以及需要逐字回读的 Attention 因而继续按成本和任务共存。

Gated DeltaNet-2 继续细分这个 update contract：channel-wise decay 负责背景遗忘，erase gate `b_t` 决定沿当前 key 清除哪些旧内容，write gate `w_t` 决定提交哪些新 value channels。原 Gated DeltaNet 用同一个标量 update gate 耦合定向擦除与写入，因而“需要纠正旧关联但只少量写入”和“保留旧关联但大量写入”不能独立表达。解耦获得更细的 memory editing，自身代价是更多 gate state、反向与 kernel 复杂度；作者的 1.3B/100B-token 实验只能作为该 recipe 的受限证据，不能证明它普遍优于 softmax 或其他 recurrent architectures。

解耦gate也不能仅由特征值或gate落在零一之间推稳定。[一条受限memory分支](https://arxiv.org/html/2610.26825v1#A3)指出，按b⊙k测量却沿k修正的非对称erase，会把与k正交的输入耦合到k并增大其Euclidean norm；沿用本章列向量约定，令`u=√b⊙k`，在两侧形成`I−u u^T`，才在unit-key与所述gate范围下避免这种单步正交扩张。这与前面对称chunk代数是同一形状的另一约束，不意味着一般非对称转移必然发散，或对称erase足以保证带持续写入的总state有界；后者还需统一严格收缩和有界forcing等条件。有限更新rule消融差额较小、部分任务反退，不能将整体memory收益归给这项修正；gate计算、训练和kernel验证仍计费，数值或召回不稳时保留原已验GDN/显式历史与混合路径。

固定state也可通过多个memory banks扩容，而不是把每个历史token继续放进KV。同一实现令所有memory experts参与计算，以共享address但不同投影分别产生dense read/write权重；同一次交互后的写入与下一次query读取因此是两个消费者，不是MoE式只激活少数专家。更多banks可改善所测capacity，却同步增加state、trainable projections及全部读写计算，matched steps不等matched总成本；constant pertrajectory state只是不随该轨迹长度增长，不含共享weights，也不保证事实无损或总session storage常数。短history、精确逐字回读或撤销义务更强时，fullcontext/外部检索仍合理；应同时核单轨state、全模型、历史构建与query费用，不把logical-state压缩或较平TTFT当作无限记忆和净服务优势。<!-- source-family:SF-2026-ARXIV-2610-26825 -->

解耦擦除与写入之后，还要决定被修订的是整个 value 预测，还是某个 key–value pair 的标量关联。一条[受限矩阵记忆分支](https://arxiv.org/html/2610.26834v1#S2.SS1)沿 `v k^T` 方向修订 `v^T S k` 与目标的差，使另一 pair 的受扰量同时依赖 key 与 value 的重叠；任一方向正交可保护的是该标量关联，而不是整个 value 向量。较少侵入也可能不足以擦除旧内容，同 key 的多个 value 仍可累积，所测重复 key 检索有明显反退；标量关联数量不能与完整 value 检索容量直接比较。论文的期望有界与稳态结论依赖独立同分布关联、指定范围内的固定步长及特征覆盖等条件，不为 learned gates 和完整模型签发无条件稳定或梯度保证。写入/遗忘、归一化与并行 kernel 仍须共同训练和验收；容量、残留干扰或净费用不合时，原 vector-delta、显式 Attention 与混合路径继续合理，不从一种更细修订方向推出普遍长程召回优势。<!-- source-family:SF-2026-ARXIV-2610-26834 -->

矩阵memory还可沿value侧重组地址，而不只沿key读取后纠正value。[Dual DeltaNet的受限分支](https://arxiv.org/html/2610.38578v1#S3)接在KDA key-side残差更新之后，由value features读地址再校正；这份顺序两侧变换可因式为从旧decayed state计算的rank-two writes，不是两个独立同权重Attention，也不使固定state容量无界。Chunk并行仍需保两侧读写的时间身份，参数/state-size匹配往往同时调MLP宽度与head数，不能把质量差唯一归给新增gate。130M–1B/2K训练的有限结果中，1B retrieval可输GDN2，gated分支也非每metric胜出；更高arithmetic intensity不等更低latency，H200固定batch64与生成长度时可比KDA更慢，recomputation默认亦不同。所有投影/双侧更新、训练/选择、新kernel与完整状态/质量回归都计费；容量、稳定性或净预算不合时保原key-delta、显式Attention与混合状态，不由rank-two或局部榜分批准无限关联、通用召回与净加速。<!-- source-family:SF-2026-ARXIV-2610-38578 -->

但把 erase 与 write 分开仍不保证所有已读信息都可编辑。若 fast-weight update 只能沿当前 key 的方向修改状态，未来 query 仍可能从与该 key 正交的子空间读到旧干扰；写入规则的方向因此也定义了“可纠正子空间”。一种受限扩展是从 query 派生额外 erase direction，再与原有 key-directed delta 共同更新。它增加了可编辑性，却同时增加 gate、方向估计与训练稳定性成本；短上下文、干扰很弱或附加方向收益不足时，原有 key-gated update 更简单。`arXiv:2608.13668v1` 只在 340M 模型、15B training tokens 和作者的合成 retrieval/语言任务上支持该机制，部分消融并不显著，不能把约两倍 usable context 外推为通用结论。

<!-- source-family:SF-2026-ARXIV-2608-13668 -->

额外擦除方向也不必从当前 query 派生：可另学习一个 cleanup address，先衰减旧 state，再沿该地址压低旧内容，最后沿当前 key 计算 delta correction 并写入新 value。两个地址分开后，模型能在写别处之前编辑旧干扰，却不保证学到的方向恰好对应“过期事实”；decay、erase 与 write 一般不交换，反转最后两步还会擦到刚写的新值。一个严格的逐 token 构造把原更新拆为两次 DPLR substep：第一步只擦除、写入零 value，第二步做原 delta write，仅读取第二步输出；它复用了递推结构，也把内部序列长度翻倍，不能当作原 kernel 的免费等价替换。

[Erase-then-Delta 的受限证据](https://arxiv.org/html/2606.26560v1)支持这份独立地址和顺序分责，不认证其打印 chunk 展开式与递推已经一致。Dense/MoE hybrid 对照同时改变 safe gate 与少量参数，raw write-key recall 还不如 KDA，长 context 分项并非全胜；gate-strength 分配和局部扰动也不是已删除语义或任务收益的因果证明。独立投影/gate、双子步、完整训练及数值/质量回归均付费，未计时的“moderate overhead”不作净加速依据；召回、展开式或净预算不合时，保留原 key-delta、query-derived 扩展或显式 Attention/hybrid，不由多一个方向批准无限精确记忆。<!-- source-family:SF-2026-ARXIV-2606-26560 -->

这种思想与 LSTM 共享“有限状态需要学习保留和遗忘”的祖先，但 state contract 不同。LSTM 主要维护向量 cell state，并用 input/forget/output gates 做逐维递归更新；DeltaNet 一类机制维护矩阵 fast-weight state，用 Query 读取、用 key-value association 与 prediction error 定向改写。前者更像更新当前序列摘要，后者显式暴露内容寻址的关联结构。两者都把历史压进固定状态，都会碰撞、覆盖和遗忘；Gated DeltaNet 的 chunkwise parallel algorithm 改善的是训练执行路径，不会把有损状态变成完整 token archive。

加速现有GDN时，还要先声明改变的是模型operator，还是同一operator的执行。若只保chunk逆系统的对角与邻块，按pair-head跳过部分read correction/write，却仍传播全部gap decay，已经是近似递推；为当前输出临时补回邻chunk贡献而不写persistent state，又定义了另一条输出规则。[SparseGDN的有限分支](https://arxiv.org/html/2610.41420v1)把这两层与CSR/compact/mapped等稀疏执行分开：同mask下执行优化一致，不等于对dense模型无损。

动态selector和budget需与chunk、state/output补偿及decay身份共同冻结；tail×lifetime×gate只是选择代理，不是任务误差界。有限Qwen/RULER有分项反退，1.50–1.94倍是含selection的GDN core prefill，排投影/MLP/Attention与decode，不是整model速度；OOM不可计算不存在的speedup。Selector、物化、state维护、所有训练/任务与执行回归都计费；稀有关键transition、长程质量或净预算失配时，保dense GDN、较宽更新预算或显式Attention/hybrid，不由较少state事件签发dense等价与开放任务可靠性。
<!-- source-family:SF-2026-ARXIV-2610-41420 -->

仿射 scan 的并行条件还允许另一种写入折中。若非线性更新必须读取尚未算出的 `S_(t-1)k_t`，每个 transition 便依赖中间 state；可先用仅依赖已知 input 的短卷积生成 local proxy，再在该 proxy 上迭代形成非线性 residual 分量，将多个 outer products 注入写入项 B，同时保持 A/B 不消费中间 recurrent state。这里 state-independent 是训练侧可预先构造 transition 的接口条件，不是无 input 条件或没有历史；多分量注入的 rank 至多为 L，只有独立方向才达到上界，residual subtraction 也不自动是正交化。<!-- source-family:SF-2026-ARXIV-2602-10796 -->

这种分支用局部表示与更多 projection/refinement 换写入表达力，却让 local proxy 的偏差成为新压力。只有真实 dynamics 符合所声明 fading memory、proxy 捕获近窗贡献且尾项有界时，截窗误差界才成立；forget operator 非扩张且某些特征值等于1，并不能单独推出严格衰减或普遍对数累积误差。[受限机制实验](https://arxiv.org/html/2602.10796v1)的 toy/recommendation 与单卡小模型 kernel 结果不认证基础LLM质量、端到端训练加速或生产SLO。长距必要信息无法由 proxy 保存、额外写入成本不划算或质量退化时，保留原 delta/GDN 的有损矩阵状态，或增加显式局部 Attention、检索与完整 KV 路径，而不是把多分量写入当作无限精确记忆。

#### 非扩张的状态转移也可以包含旋转

编辑方向之外，transition还能表达怎样的跨步运动？正的channel-wise decay便于遗忘，但即使它与delta update不交换、乘积不对称，也不自动产生复特征值。以列状态写 `H_t=A_t H_(t-1)+B_t`，令 `A_t=(I−β_t k_t k_t^T)Diag(α_t)`；单位key、`β_t∈[0,2]`和各`α_t∈[-1,1]`使齐次转移的算子范数不超过1。允许不同channel取相反符号，再与`β=2`的Householder反射组合，可在实数状态中实现二维旋转，而非只改变整体衰减或符号。这给固定矩阵状态增加周期与非交换组合的表示分支，不需要把每个元素换成复数，也不等同新增momentum state。<!-- source-family:SF-2026-ARXIV-2609-24797 -->

非扩张只约束`A_t`传播已有状态的方式，不能在持续forcing `B_t`下直接保证总状态有界，更不能由“存在正确参数”推导训练一定找到它。CKDA的[§3–6/Theorem3–5](https://arxiv.org/html/2609.24797v1)分别给出有限群的构造能力，以及在non-expansive、每head有限可达状态等前提下单层不能tracking `S5`的边界；`A5`构造不等于随机初始化就能学会。通用weighted-automata扩展还需要`β>2`和精确代数/相应精度条件，已经离开上述非扩张范围，不能拿来为BF16无限长度正确性背书。

signed gate也增加符号前缀状态与kernel接口成本；实际实现用累计sign变换把读取与状态还原接回原chunk路径，必须验证scan、最终state和梯度的一致性。作者1.3B/100B-token语言建模结果与bounded KDA接近，周期任务仍有GRU更强的反例，hybrid Attention配方又改变了读取能力，不能把其收益全归因于旋转。需要明确遗忘、已有kernel更成熟或旋转分支未学稳时，正gate与标量delta继续成立；需要精确历史回读时仍保留Attention/外部检索。

表示也可以显式改成复数，而不仅让实数transition实现旋转。一条固定矩阵记忆把value与共轭key的outer product加到旧state，以input-dependent decay/protect控制保留与新写，再由当前query读取state；共轭内积允许相位与符号相消，不经softmax归一。Protect趋向保持旧状态时同时抑制新value写入，因而保留与接纳不是免费的独立自由度。这是需要重新训练的表示/读写分支，不是对原权重的无损kernel加速，也不能由phase形式推定语义真值或无限容量。<!-- source-family:SF-2026-ARXIV-2604-05030 -->

[复数矩阵记忆的有限语言对照](https://arxiv.org/html/2604.05030v1#S2)只支持约100M、WikiText-103和单RTX4090训练；其decode状态固定、每步O(Hd²)，所披露训练仍构造O(T²)的score/decay矩阵。参数近匹配不等计算匹配，PPL与training throughput均弱于原Transformer，unit-normalized Q/K还出现重复输出。Complex matmul、状态保存、归一化与训练均计费，vector叠加干扰的改善不证明长context passkey可精确恢复；质量、关联容量或实际预算不稳时，保留实数matrix/已验旋转或delta分支、softmax历史与外部检索，不让固定字节数自证可寻址信息无界。<!-- source-family:SF-2026-ARXIV-2604-05030 -->

并行记忆单元是不同于上述复数矩阵的另一条分支：把输入分别投影到多个 complex diagonal dynamics，每个单元以可学习 leak 将旧 state 与当前输入作仿射组合，再由 decoder Attention 读取这些单元的当前输出。这里 Attention 的地址是固定的 memory units，而不是此前每个 token 的 KV；增加单元数可以增加分工与读取成本，却不能恢复已在 recurrence 中丢失的历史。仿射 transition 的有序组合具有结合性，允许时间维 scan，但这只提供并行算法条件，不等于任意实现已经获得全序列对数执行深度。<!-- source-family:SF-2026-ARXIV-2610-41850 -->

[DMT 的必要方法与语言对照](https://arxiv.org/pdf/2610.41850v1)区分理想 scan 与实际 chunk 内并行、host 串行跨 chunk 的路径；固定单元/宽度下 decode state 不随历史增长，训练 activation 与单元间 Attention 仍付费。复特征值训练时未被持续限制在稳定域，不能由初始化推导长期有界。TinyStories 的 PPL 弱于所比 Transformer/Mamba，OWT 的训练量和参数也不完全匹配；单 H100 的 FP32/complex64、无 FlashAttention Transformer 成本对照不认证现代 BF16 LLM 净加速。当前 state 的可读性、语言质量或实际 kernel 预算不合适时，保留成熟实数/复数矩阵分支与显式历史，不把固定字节数批准为无损无限记忆。若再用随机低秩矩阵近似transition，单步无偏也不能继承原递推的稳定性：例如每步独立等概率取`diag(2a,0)`或`diag(0,2a)`，均值是`aI`，但平方范数期望每步乘`2a²`，所以`1/√2<a<1`时均值收缩而均方发散。[独立线性采样分析](https://arxiv.org/html/2611.00787v1#S3)因此用固定正定度量`P`下的`E[RᵀPR]≤cP`核二阶传播；`c<1`给出带条件数前因子的衰减界，不能把较好渐近率当有限horizon更稳，也不能把该固定独立采样结论移给输入依赖、相关噪声或非线性学得transition。较低rank要连同采样重标、度量条件数和轨迹误差计费，支持或数值边界不合时保确定性原transition、较高rank与已验采样，不由单步重构误差或无偏标签批准无损长程状态。
<!-- source-family:SF-2026-ARXIV-2611-00787 -->

还可以把几何约束放到状态本身，而不只限制转移矩阵。给定酉群的闭 Lie 子群 G、初始 `H_0∈G` 与切空间更新 `U_t∈Lie(G)`，精确 `H_(t+1)=H_t Exp(U_t)` 保持状态在 G 中；用群内 prototype 与 `Re tr(H* P_v)` 读出，是另一种表示/预测合同。[受限群状态分支](https://arxiv.org/html/2602.18417v1#S4)的 Attention 先聚合矩阵，再把相对更新投影到切空间并经 Exp 返回，不能说加权平均本身仍在群中，也不能把这与向量状态上的非扩张线性转移混为一谈。闭包不证明完整梯度、目标优化或任务质量稳定，有限精度与近似 Exp 的闭包偏差仍需检查；矩阵状态、指数映射、prototype 读出和切空间混合都增加成本。现有实验仅 O(d) 的小型字符 LM、单 seed 和参数近匹配，不验证全部子群、等计算预算或基础 LLM。表示限制过强、数值漂移或执行成本不合适时，保留普通向量/矩阵 recurrence、已验收的正交转移及显式历史，不从群内有界状态批准无界精确记忆。<!-- source-family:SF-2026-ARXIV-2602-18417 -->

#### 写入几何与时间惯性是不同的扩展方向

固定矩阵状态的写入还可区分“当前预测误差多大”和“这个 key 在历史中与哪些方向高度相关”。在线 ridge 分支维护 key Gram 矩阵及其逆；在声明的初始化与可逆条件下，读取侧的预条件可等价搬到 key 的写入侧，并用递推更新保留相同状态关系。它不恢复被压掉的全部历史，而是让重复或相关 key 的几何影响下一次定向写入。<!-- source-family:SF-2026-ARXIV-2604-21100 -->

精确 inverse 带来顺序依赖、额外统计和数值成本；若以对角二阶矩及前缀统计换取 chunk 执行，就不能再声称精确两端等价。decay、gain 与 log-centering 等训练配方也不是全局稳定性定理。340M/1B 受限实验有额外预条件成本及若干任务退步，NIAH 改善不能脱离 recipe 宣称普适长文收益。统计代价不合算时仍保留普通 delta/gated update，需要逐字追溯时回到显式 Attention 或检索。后面讨论的更高阶状态解决的是表示多元关系的容量问题，并不自动消除这条写入几何的执行成本。

二阶统计还可不显式维护精确inverse，而在读取时解带ridge的系统：为key Gram保非负门控状态，以其Frobenius范数设`lambda=a*||H||F`，在H半正定且非零等条件下把条件数限制到`(a+1)/a`，再作固定次数的近似迭代。[受限Gated KalmaNet分支](https://arxiv.org/html/2511.21016v1#S3)把数值范围、求解精度与记忆容量连成同一取舍，不使低精度每步或全gradient自动稳定。Chunk边界仍需预计算，块内Gram展开与近似implicit backward须另验；只对query导数的等价不能推广全部参数。更多ridge/衰减会损失历史，固定矩阵不是完整KV，有限语言与recall中也仍有Attention更强的切片。统计状态、块长、门/ridge与迭代/梯度版本应共同保存，矩阵求值、预计算、额外训练和回归全计费；数值、质量或kernel预算不合时保普通delta/gated update、较稳求解与显式历史，不由条件数界、Bayesian名称或局部kernel图批准不遗忘、exact滤波和大模型Serving净速。<!-- source-family:SF-2025-ARXIV-2511-21016 -->

写入几何还可以由一个辅助概率模型导出，而不把“uncertainty”当作答案置信度。一条[受限序列层分支](https://arxiv.org/html/2605.31163v1)在输入给定的 linear-Gaussian 设计模型中，同时传播关联均值与 key-space covariance，让历史已约束方向的增益收缩、碰撞写入转向尚未约束的残差；query 只从均值读出，不用来反写记忆。每步把预测 covariance 重置为 isotropic 才退成 delta-rule，而 additive 更新来自另一套 latent-input 假设；这不是所有高效层的统一真实生成模型。Covariance 对应辅助模型而非语义真值，有限 collision/recall 不证明任意内容都可无损保留，340M 蒸馏检索收益仍伴语言建模和局部任务退步。Grouped dense covariance、均值状态、顺序更新、训练与回归都付费；数值、质量或kernel预算不合时保留成熟 delta/gated recurrence、对角近似与显式历史，不由 Bayesian 名称批准校准正确性或大规模 Serving 收益。<!-- source-family:SF-2026-ARXIV-2605-31163 -->

一阶 delta update 只利用当前写入误差，控制简单且便于 recurrent decode；当连续更新具有可利用的方向惯性时，二阶
momentum state 可以保留前一步更新趋势，并通过 correction term 减少局部振荡。这个分支的关键不是多加一个公式，而是
训练与推理必须拥有同一 recurrence：训练侧的 chunk-parallel 重排、反向重建与 decode 侧的逐 token state transition
必须代数一致，momentum state、correction value 和稳定性条件也都进入 checkpoint identity。

二阶状态以额外 state、activation、反向计算和专用 kernel 换取更长的可用依赖；错误 momentum 会累积过期方向，且公开
证据尚未覆盖 7B 以上模型或 tensor-parallel runtime。普通 delta/gated recurrence 在短上下文、状态预算紧或 kernel 成熟度
优先时仍更合适；需要精确回读时仍应保留局部 softmax 或外部 retrieval。现有 400M/1.3B 实验只支持所测语言建模、
retrieval 与 needle workload，不能把吞吐或质量收益外推到大模型生产 Serving。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05838 -->

### Context switch 与重复表述暴露固定状态的真实边界

同一序列从问题 A 切到无关问题 B 时，recurrent state 不会自动变成两个隔离 namespace。理想情况是边界 token 触发 decay/erase，新 Query 不命中旧 association，新写入逐步接管状态；但这些都是训练得到的软行为，不保证彻底清空或未来可恢复。安全隔离必须由 runtime 在独立请求、用户和 session 之间分配或 reset state，不能依赖模型 gate 猜测边界。

相同语义的不同表述也可能生成不同 keys，造成重复写入与 state churn。Delta rule 在当前 state 已能沿该 key 预测目标 value 时只写 prediction error，可以减小重复更新；它却不保证 paraphrases 落到同一 key，也不能避免相近 associations 在固定矩阵中干扰。Gated DeltaNet-2 的独立 erase/write gates 增加编辑自由度，但 gate 仍需计算，也不是语义去重器或 hard skip scheduler。

因此它把 full Attention“保存并反复读取显式历史”的代价，转换为“持续维护有损摘要”的代价。局部 softmax Attention、recurrent state 与外部 retrieval 分别保留精确近邻、压缩工作记忆和可恢复证据；是否组成 hybrid，应由目标任务的 context switch、精确回看、延迟和 state capacity 一起决定。

“可以遗忘什么”也不能只由 state rank 或重构误差回答。若两个内部状态对声明的所有未来测试给出相同条件预测，它们才在这些测试下属于同一 predictive fiber；纠错器可压缩同一 fiber 内的冗余方向，却不能精确抹掉区分未来的方向。这为 recurrent state 的数值稳定与语义保持划出不同责任：表示 owner 可提议收缩，独立的 future-probe audit 决定哪些差异在指定测试/区域内确实可忽略。有限 probe 只给受限语义保证；连续可区分状态也不能承诺在有限维空间对任意正半径扰动都精确恢复。测试覆盖不足、环境转移变化或需要逐字追溯时，应保留显式历史或外部检索，而非把低维状态称为“无损记忆”。<!-- semantic-body-binding:SF-2026-ARXIV-2609-23366 -->

### Fixed-state Recall 要分解 Transition、Convolution 与 Interference

固定状态保住了什么，也可通过另训reader作条件诊断：冻结预训producer，将卷积buffer和SSM末state共同初始化可训练decoder，按不同输入长度分别训练重构原序列。[受限Mamba记忆研究](https://arxiv.org/html/2512.15653v1)测到的是这套状态、reader和训练分布下的可恢复性，不是只测SSM容量，更不能把全部遗漏等同物理信息消失。自然文本、随机输入和长度的差异还混有decoder能力与训练频率；较大模型不一定重构更好，词被生成也不证明次数和位置正确。应保存producer/checkpoint、全部状态、长度与decoder训练人口，分别验逐字、计数、顺序及真实消费者。每长度reader训练、状态提取、生成与独立原任务回归均付费；读出或精确回看支持不足时保显式历史、可信局部窗口和外部检索，不由有限重构失败签发SSM普遍容量上限或无限记忆保证。 <!-- source-family:SF-2025-ARXIV-2512-15653 -->

观察到模型使用 memory gate，也不等于它已学会远程检索。一种 segment memory 在写入当前段之前先读取旧状态，再以 head-wise `α` 混合压缩检索与局部 Attention；可检查 `α`、层间分布和输出是否变化，却不能仅凭 gate 非零把收益归因于可用的远期证据。训练的 padded sequence 长度同样不是有效依赖支持：如果真实文档大多较短，模型可能反复更新状态，却很少遇到必须从旧段精确取回信息的监督。

先读后写还需要说明数值稳定操作属于哪一个时间点。若 memory 是在线学习的非线性 fast weights，刚写入便把权重范数拉回初始尺度，可能在下一次读取之前改变新学到的映射。一条[受限实现分支](https://arxiv.org/html/2602.13680v1)把顺序改为：当前 chunk 先从旧的、尚未再归一化的 fast weights 读取，再沿输入维度按初始权重范数归一化 memory 权重，随后用当前 chunk 更新。归一化的对象是 memory network 的权重，不是 readout；它也不同于 Q/K 的 RMSNorm 或输出 gate。这样将“让刚写入的状态先被读取一次”和“为下一次写入控制尺度”分开，但不证明状态更新无损，也不能把非线性 memory 的读写直接搬成普通 affine scan。<!-- source-family:SF-2026-ARXIV-2602-13680 -->

这条时序分支与局部 SWA 共存，原 SWA 和 channel mixer 冻结，只训练新增 memory 的 meta-parameters；迁移收益仍依赖 distillation 数据和训练预算，不是给任意模型免费追加长期记忆。Qwen3 0.6B/1.7B 的有限长文评价存在部分召回退步，固定状态的 FLOPs/cache 分析也不是实测 request SLO。原文 momentum 式的左右同下标尚不足以核实实际递推实现，因此这里只采用正文与 Fig.2 对应的读、权重归一化、写入顺序，不补造梯度 clipping 的执行次序。质量或稳定性未通过时，继续保留显式历史、受测 SWA 窗口和外部检索，而非由一次读取或 gate 使用认证远期证据可用。<!-- source-family:SF-2026-ARXIV-2602-13680 -->

[Infini-Attention 的小规模预训练反证](https://arxiv.org/html/2512.23862v1)中，300M 模型的 FineWeb 文档中位长度为418，baseline 与 memory 分支还使用不同学习率，因此一般任务或 gate 统计不能独立证明压缩记忆的因果收益。needle 微调可以改善部分位置，但超过训练支持的长度和许多插入深度仍失败；一个位置的提升不能变成全位置召回保证。应分别验收真实依赖距离、重复压缩、插入位置及训练配方，而不把固定 state 或 padded length 当作能力。如果任务要求精确回读或长距支持不足，保留显式历史、受测窗口与外部检索；任务定向微调也要单独计预算，不能称为结构本身免费的无限上下文。<!-- source-family:SF-2026-ARXIV-2512-23862 -->

不同 recurrent/SSM 架构在 associative recall 上的差异，不能只归因“状态容量”。Matched-state 评价应分开 convolution/readout、state transition、写入干扰和 curriculum；只有这样才能判断瓶颈来自无法寻址、旧信息覆盖还是训练没有迫使模型使用 recurrence。<!-- source-family:SF-2026-ARXIV-2609-16183 -->

容量相同，写入规则也会决定事实能活多久。若把某张订单从“处理中”改为“完成”再改回，逻辑字典回到起点，共享矩阵却未必回到原状态：用写门同时擦除时，每次经过相邻键都可能削弱从未更新的关联。[受限的成对回滚实验](https://arxiv.org/html/2612.13272v1)让两条历史只在一条未被编辑的事实不同，再对别的键做相同编辑，最后问能否继续区分那条事实。旧值可查、键在同一坐标固定时，可以写入新旧值的差分外积，原样恢复旧值的编辑往返便会抵消；键漂移或旧值只能由近期状态猜测时，这条抵消不成立。论文中耦合写入的界也不覆盖任意独立擦写门。若一定要保留未改事实或可审计回滚，应另验编辑后的读取并保可寻址记录，不能只测填满容量后的一次 recall。<!-- source-family:SF-2026-ARXIV-2612-13272 -->

Gating 可以抑制短上下文 memorization shortcut，迫使模型学习跨距 retrieval，却只是受控任务中的必要条件候选，不是所有 SSM 泛化的充分保证。真实语言 workload 或长距干扰不匹配时，仍需显式 Attention/RAG 或更大状态。<!-- source-family:SF-2026-ARXIV-2609-16540 -->

### 固定矩阵状态的 Rank 是可寻址关联容量

recurrent matrix memory 用固定大小状态压缩历史，避免 KV 随序列增长；但“能独立读出多少关联”必须先说明读出算成功的条件。若要求原样重建 value，共享方向上的干扰必须被消除；若只要求辨认目标，带误差的向量仍可比所有其他候选更接近正确答案。训练可能逐步招募或复用 rank direction，而非为每条记忆分配独立槽位；固定 state 不意味着无限容量，有效 rank 也不是所有读出合同的统一计数。

[单头 Hebbian 记忆的受限构造](https://arxiv.org/html/2612.03155v1)将 key/value 各取为固定的一组单位向量，要求任意配对都可读。用外积之和作状态、在原键上做不归一的线性读取时，且 `d_k,d_v≥2` 时，`d_k` 维键允许精确重建的最大关联数为 `d_k`。但若只要求最近候选识别，或者要求一个共同误差半径同时纳入所有正确值并排除所有错误值，适选的键值几何可在同宽维度下容纳超线性多个关联；后者比最近候选识别更强。两种判据仍受相应线性读取的二次上界，能否达到上界未证。不能把这些构造当成任意自然文本、任意值或有限精度下的可用容量；面向生成的回读仍需另验余量、干扰及准确性，必要时保留显式历史。<!-- source-family:SF-2026-ARXIV-2612-03155 -->

提高 rank 会增加状态计算、数值漂移和干扰；受控关联任务中的必要性与干预结果也不能直接给出自然语言记忆容量。rank 饱和、读取冲突或长期质量退化时，应扩大 state、分层/稀疏保存 item，或回退显式 KV/retrieval。<!-- source-family:SF-2026-ARXIV-2609-17594 -->

固定 key 子空间还允许直接改变状态的执行表示：[SPARE 的受限分支](https://arxiv.org/html/2611.07552v1#S3)保存 d_v×r 系数，把 query/key 投到校准子空间，在 compact 状态上直接递推读写，而不每步分解再重建 dense 矩阵。逐 head rank 与有界 write 补偿可减少状态流量，但只有 key 完全落在所选子空间时才保持原递推；实际是有损容量取舍，受测关联质量从 70.51 降至 56.84，不能叫 lossless。projection、校准/训练、补偿与真实 kernel 均付费，固定 batch/图的局部速度不代 continuous batching；任务支持或净收益不合时升 rank 或回 dense，不以较小状态批准同质量无限记忆。

<!-- source-family:SF-2026-ARXIV-2611-07552 -->

逐 head 分配保留宽度时，校准样本还要能看见目标依赖的时间尺度。短样本内，慢衰减头承载的远期贡献大半没出现，直接比较各头 Fisher 分数会偏向在短窗内已见信号的头；这不是慢头物理状态更小。[线性注意力的受限校准实验](https://arxiv.org/html/2612.12939v1)用头的衰减时间估计短窗看到的贡献比例，只修跨头预算、不改头内通道排序，另以远程检索验效果。若校准与部署的衰减、序列或任务分布不同，补偿同样可能失准；此时用更长校准、分距检索回归，或保较宽状态，不能只凭困惑度近似不变就缩窄。<!-- source-family:SF-2026-ARXIV-2612-12939 -->

固定校准子空间之外，还可随当前序列维护低秩因子，直接从因子与近期更新buffer读出，而不每token重建dense状态。每次只将buffer并入少数active方向，余下方向暂时冻结，再按奇异值阈值截断；这降低更新成本，却会让局部基之间的冗余逐渐积累。[SinkState的受限分支](https://arxiv.org/html/2611.14246v1#S4)将冻结部分交给CPU异步合并，但结果只有在GPU尚未再次改写同一冻结部分时才能换入，迟到就丢弃重排；异步因此依赖一段明确的有效期，而不是可随时提交的旧状态。阈值控制的是因子保留规则，不是未来查询误差或语义无损证书。初始化、局部SVD、buffer、CPU合并与往返搬运均计费，分散各层compaction可降低尖峰却也提高部分中位延迟。受测模型仍有单项质量退步，idle CPU与链路条件也不能移植到所有部署；rank过高不省内存、质量或净费用失配时，保dense状态、较宽rank或已验固定子空间。

<!-- source-family:SF-2026-ARXIV-2611-14246 -->

#### 扩大特征阶数会把长度成本转成维度成本

固定状态的容量也不是只有“向量或矩阵”两个选项。更高阶 tensor state 能保存多元 interaction，并继续用 rank-one update 与 contraction read 维持随序列长度线性推进；它解决的是矩阵 fast-weight 难以区分更复杂组合关系的问题。代价则从序列长度转移到状态阶数：宽度为 `W` 时，朴素状态规模随 `W^o` 增长，训练稳定性、kernel 和 checkpoint 都更难。因而它是 `vector summary → matrix association → higher-order interaction` 的条件分支，不是无限上下文；短序列、精确回读或内存受限时，局部 Attention、普通矩阵状态和外部检索仍更合理。

<!-- source-family:SF-2026-ARXIV-2609-12814 -->

高阶状态还存在“表示了多少独立单项式”与“为硬件展开了多少坐标”的差别。对d维输入采用p次多项式核`(q^T k)^p`时，朴素张量特征有d^p项，却重复保存了只差排列的乘积；按各坐标出现次数归并，再以相应多项式系数的平方根缩放，可用`binom(d+p-1,p)`个坐标保持同一个核内积。这是该多项式的代数重写，不是指数softmax的精确替身，也不消除阶数增长。[Power Attention的受限实现](https://arxiv.org/html/2507.04239v1#S4)在MMA消费时按tile即时展开Q/K，避免把全序列展开特征物化到HBM；但完全去重的对称索引不规则，tile内保留部分冗余反而可能更适合GPU。原算子、归一化/门、展开布局和chunk状态应分别验收，当前实现的偶次约束不能转授所有p；更小代数state也不等任意shape更快。A100局部kernel与LongCrawl训练NLL/FLOP仅支持相应工作点，长context额外tokens、墙钟和下游few-shot能力仍需分开，作者亦保足够预算下完整Attention可能反超的边界。全部展开/归并、state、kernel与训练回归都付费；容量、数值或任务预算失配时，保较低阶、普通矩阵状态、显式Attention与已验hybrid，不由长度线性或更少重复坐标批准无限记忆和服务SLO。

<a id="polysketchformer-kernel-and-feature-error"></a>
若同一多项式核的精确特征仍太大，也可以放弃精确性。[PolySketchFormer v1 §§3–5、表 1–2](https://arxiv.org/pdf/2310.01655v1#page=9)先把 Attention 的指数核换成多项式核，再用 sketch 近似这个新核的特征内积；前者改变目标，后者给新目标再引入近似误差，不同于上文只归并冗余坐标、仍保持同一核。当前块直接在所构造的特征上做因果三角计算，已完成块用这些特征的统计量做前缀累加；块内直接算不等于恢复原核。110M 模型在 PG-19 的 4K 困惑度，softmax、精确多项式和 sketch 分别为 12.8、13.1、14.8；另一个 32×A100 的 4K 训练计时比较的是 sketch 3.1 对 FlashAttention 3.5 steps/s，短窗没有收益，也不是匹配质量的比较。应把目标核、数值误差、任务质量和真实训练/执行费用分开验收；质量或目标长度不合时，保留精确多项式或已验证的显式 Attention，不由训练吞吐或更小状态推断生产净加速。<!-- source-family:SF-2023-ARXIV-2310-01655 -->

高阶交互也可由几份矩阵统计组合，而不显式保存全部token关系：未衰减二阶分支累加key外积S与query-value矩C，另存后key对较早C的交叉修正G，按包含当前位置的因果mask读取`q_t^T(S_t C_t−G_t)`；少掉G就改变了允许哪些历史配对。[HLA的受限恒等式](https://arxiv.org/html/2510.27258v1#S3)可将这组状态按段合并，G除两段各自项还需后段S乘前段C，因此同一输出公式、mask与merge共同定义执行身份，不是softmax的无损替代。这里仅采用无衰减二阶：原衰减merge不满足声明结合律且与逐token式不合，不继承其scan/反传等价或完整recipe；可选ratio也因分母可负/零而不授概率或稳定性。固定head宽度的state不随长度增，不使训练所有位置/chunk、矩阵merge、投影/FFN和反传免费，实数代数相同更不等有限精度逐位或实测吞吐。真实长程任务、数值/内存与完整预算须另验；mask/merge、支持或净质量不合时，保普通线性state、局部/显式Attention或hybrid，不由更高阶名称批准无限记忆、严格更强可学能力与服务净速。
<!-- source-family:SF-2025-ARXIV-2510-27258 -->

固定状态还可以增加 recurrent feature order 提高表达容量，但这会把随序列长度增长的 KV 成本换成随 head
dimension 快速增长的 state、kernel 与数值成本。二阶 feature 的 state 对 sequence length 可保持固定，却可能近似
随 `d_h³` 增长；若恢复 exponential/softmax-like content addressing，又可能重新引入随长度增长的 KV。

因此演进不是 `softmax → linear → higher-order` 的单向替代，而是三角取舍：精确 token addressing、对长度固定的
state、以及对 feature dimension 可承受的计算/容量。First-order recurrent state 在常数小且压缩可接受时成立；
higher-order state 只在真实 kernel、并发和 checkpoint/migration contract 证明 crossover 后成立；exact Attention 在
provenance、稀有 token retrieval 或成熟 runtime 更重要时继续合理。

除了提高每份矩阵的特征阶数，还可以保留多份局部摘要，再决定怎样组合它们。单个全局累加器最节省状态，却把所有历史压到同一份关联矩阵；一个双向或视觉分块分支把序列分成 M 块，各自保存 key–value summary 和归一化量，再用 learned M×M 系数矩阵为每个 query-block 混合这些摘要，块内仍由 query 与 key 的特征内积区分 token。这里增加的是 block-address 的混合自由度，不是输入每次重新产生系数的动态 content router；普通线性 Attention 本来就有 query 内容依赖，也不能把增加 rank 的条件构造写成恢复所有 softmax 函数。

这种容量分支把单摘要的状态成本换成 O(Md²) 的摘要银行与 O(M²d²) 的跨块混合，另有 O(Nd²) 的局部计算。只有布局使 M 固定或 M² 不超过相应长度预算时，才能沿用随 N 线性的说法；固定小块长、让 M 随 N 增长不是同一成本合同。分块布局、系数与表示训练需要共同校准，增加块数也不保证质量或吞吐单调改善。[MHLA 的受限机制与对照](https://arxiv.org/html/2601.07832v1)支持这一结构选择，不支持这里直接采用其未完整说明的自回归 prefix/mask 与缓存复杂度；NLP 训练人口冲突也不用于质量背书。需要精确逐 token 回读、布局迁移后质量不稳或混合成本抵消收益时，单累加器、局部/完整 Attention 仍各有合理边界。<!-- source-family:SF-2026-ARXIV-2601-07832 -->

多份摘要还可先独立编码并缓存，再由当前query决定哪几份进入一份工作状态：query先从零状态生成路由向量，对chunk keys计算一次权重，将各chunk的逐层recurrent states加权成初始化，再消费query和生成答案。[受限state-soup分支](https://arxiv.org/html/2610.25621v1#S3)须联合训练reader；每chunk只有一个全层共享标量，生成中不再逐token读原库，所以不是精确prefix复用或完整Attention。稀疏选点可减少状态搬移与crowding，却仍支付全key打分，丢支撑chunk也会伤多跳；独立编码还失去跨chunk预组合与被边界切开的关系。固定工作状态不等整库固定容量，缓存初建/更新、每chunk存储、query编码/打分/搬移、适配和答案生成均付费；仅encode阶段的H100计时不授端到端加速，短chunk的disk读取甚至可慢于重算。资格、边界或质量—费用不匹配时，保留顺序encode、较大支撑集合或显式历史/检索，不把gold已强制入池的局部实验当线上召回保证。<!-- source-family:SF-2026-ARXIV-2610-25621 -->

### 不只增大静态 State：容量可以随序列渐进解锁

增大 rank 或 feature order 都是在改变可用状态的结构；若压力主要随序列推进才出现，还可以改写容量何时可用，而不要求每一步支付相同预算。

固定 recurrent capacity 在短序列和实现简单性优先时可预测，却迫使模型从第一步就支付完整状态，或在长序列过早饱和。渐进解锁分支让可写 memory capacity 随序列阶段增长，以早期 bottleneck 换后期 retention；controller 必须声明何时扩容、旧状态如何迁移以及不同长度下的训练覆盖。它降低早期成本，却可能损伤早期细节、制造阶段不连续和专用 kernel 需求；短上下文或要求全程无损 recall 时静态容量仍更合理。`arXiv:2608.16844v1` 的 Proteus 结果只覆盖作者模型、长度和任务，不证明任意长上下文都应动态扩容。

<!-- source-family:SF-2026-ARXIV-2608-16844 -->

### 固定维 Register 是增长历史之外的受限状态分支

前面的扩容仍在权衡保留多少历史；另一些生成路径则明确放弃已完成 chunk 的离散历史，只让紧凑连续状态跨边界传递。

显式 token history 最易追溯，却随上下文增长；recurrent/compact state 可以把过去压入固定维向量。对 chunked diffusion generation，一个更严格的版本让离散 chunk 在完成后被清空，只由连续 register 跨 chunk 传递，因此 register update、chunk boundary、auxiliary supervision 与 reset rule 必须共同版本化。<!-- source-family:SF-2026-ARXIV-2609-16372 -->

固定 memory 换来 bounded state，也引入 drift、不可解释和训练监督成本；作者 scratch task 中 full context 在 1024 setting 仍更强。任务需要逐项引用、register 未校准或分布漂移时，应回退显式 history、RAG 或更大可审计窗口。

### 以稀疏 Item 保留例外，并验证状态是否仍可使用

固定 register 接受整段历史只能间接影响未来。如果少量稀有实体不能承受这种压缩，另一种容量分配方式是为它们保留可寻址例外，而不是把整个历史都恢复为逐 token KV。

纯 recurrent state 把历史压成固定向量，容量稳定却难以保留稀有实体；完整 Attention 保留每个 token，检索精细却让计算和 KV 随长度增长。中间分支不按 token 等距保存，而由模型识别 distinct item，仅为少量 item 分配可寻址 cache，并让 recurrent state 承担其余背景。它获得了稀疏召回能力，也引入 item identity 漂移、写入冲突和 cache miss；当历史短或所有 token 都可能关键时，完整 Attention 仍更可靠。

保留可寻址item之后，还要区分“当前读出权重为零”与“影响已被删除”。一条[受限支持向量记忆分支](https://arxiv.org/html/2607.12204v1#S3)对冻结keys维护带固定box参数C的门控解：reserve的系数严格为零，条件满足时驱逐它不改变这份解与读出；active item则须沿decrement路径重解，不能仅把旧系数乘小。比较对象应是相同C、相同求解规则在保留集合上的重算，不能随剩余长度重新标定C后再宣称同算法遗忘。<!-- source-family:SF-2026-ARXIV-2607-12204 -->

这份资格只限可行、唯一且数值有效的冻结状态分支，不随“exact”名称扩到模型权重或后续派生keys。fp64维护路径与ridged batched训练不同，当前chunk的raw-cache mask也没有long-range SV证书；重复keys上decision function相同更不能替含values的读出签字。维护逆矩阵、病态去重与重算增加费用，margin集合清空的已知edge仍需生产处理；受测实现慢于普通softmax，大模型训练收益未闭。条件不合时保普通Attention或更完整历史，保守重算并另验隐私，而不以局部删除替代全模型遗忘。

#### 容量诊断不能由结构或静态权重直接推出

保留 item、扩大 rank 或改变 state 形状，描述的仍是可用资源；是否真正保存并读出了信息，还要观察状态在具体输入下的行为。

Selective SSM 的 state 诊断也不能只看训练后静态权重。输入相关 gate 会让同一 mode 在不同样本间迁移重要性；精确的 per-mode output decomposition 可以测量“本次输入实际用了哪些 state”，但它只是 instrumentation，不自动给出安全 pruning 决策。要删除 mode 仍需在目标分布上验证输出、任务质量和 failure slices。

从 depth dynamics 看，selective state update 还可能让不同 token 表示向同一 consensus equilibrium 收敛；这不是“固定状态必然遗忘”的同义改写，而是一个带条件的稳定性问题。受控连续时间分析只在 persistency-of-excitation 等假设下证明局部指数稳定，并在更强正定条件下给出吸引域；输入相关权重改变 principal direction 时，收敛可能被打断。更关键的是 output gate 会衰减这种共识在最终输出中的可见程度，因此 state transition 的收敛范围与输出读取的可观测范围必须分开测量。它提示长上下文评价要同时检查跨层 representation collapse 和输出可区分性，却不证明实际离散 Mamba-2、任意训练分布或任务质量必然发生共识；gate、权重或输入条件不满足时，原有 state-capacity 与任务级 evaluation 仍是主判断。

<!-- source-family:SF-2026-ARXIV-2609-17997 -->

无论保留哪些 mode 或 item，新的 state algebra 只有映射到可实现 scan/kernel 才成为系统机制。phase-controlled delta update 可以改善表示，但 chunk-WY 等 lowering 才决定并行度、数值误差和真实内存流量；kernel benchmark 不证明端到端 LLM 优势。Full Attention、recurrent-only 与 sparse item cache 因而是按 workload 共存的分支。

<!-- source-family:SF-2026-ARXIV-2607-09889 -->
<!-- source-family:SF-2026-ARXIV-2607-11796 -->
<!-- source-family:SF-2026-ARXIV-2607-11897 -->

## 将写入变成学习过程：Test-time Memory 的目标与生命周期

Attention 保存可直接寻址的 token history，线性 RNN/SSM 把历史压入固定大小状态。Test-time
neural memory 提出另一条分支：把 memory 本身做成可在线更新的参数化模块，用当前输入产生
的 prediction error 或 gradient 作为“surprise”信号，再通过 momentum 与 forgetting/
regularization 决定写入和保留。

Titans 是这一分支的具体架构案例；MIRAS 则把 sequence model 拆成四个选择：memory
architecture、attentional bias、retention gate 与 memory learning algorithm。这个抽象的长期
价值在于，它把“长上下文”从选择哪些历史 token 扩展为“谁拥有历史状态、用什么目标写入、
怎样遗忘、怎样更新”。

把最小在线写入目标写出来，可以看清它与前面delta规则的联系：对当前已允许观察的 `(k,v)`，取 `loss(W)=0.5*||Wk−v||²`，一次普通梯度更新得到 `W_new=W+eta*(v−Wk)*k^T`。这是指定线性memory与平方目标、单步更新下的等式；换成MLP、多个内环步骤、动量或不同正则后，就要重新定义实际读写算子。训练得到的初始化和更新规则属于模型资产，请求期间变化的W才是当前记忆状态。

### 训练期知识与请求内状态的不同更新时标

内部memory先要区分训练期学好的知识分支与请求期间可写的状态。可以在离线把前一chunk检索到的embedding当监督，训练causal predictor生成下一chunk共享的memory，再用逐token/head gate送入冻结backbone的中间层；推理时不查原datastore。[DFM的有限分支](https://arxiv.org/html/2610.25100v1#S3)改变的是知识注入与共享监督粒度，不是持久保存本次用户经历，预测向量也不带原始source的事实权限。省去online search仍支付额外参数、预测/cross-attention和语料更新训练；target构建少读items还包含top-k变化，不能全归chunk或称无损。骨干冻结仍会改变输出且局部QA可退，具体prompt-only评价不证明任意生成中的持续更新。语料变化、可引用性或质量不合格时，保留原backbone、显式历史和可追溯RAG，不让内部memory预测代替当前证据核验。<!-- source-family:SF-2026-ARXIV-2610-25100 -->

单份可写 memory 与冻结的初始化把状态分成快、慢两类，在一段输入只需要一个适应节拍时很直接。若不同信息需要在不同时间跨度上积累，还可以把多个可学习 memory 模块按各自的参数更新频率组织起来，而不是只增加网络深度或多存几份 bank。[Nested Learning 的机构披露](https://research.google/blog/introducing-nested-learning-a-new-ml-paradigm-for-continual-learning/)把各组件的 context flow 与 update rate 作为这一选择的描述方式，CMS 则以不同更新频率的模块表达连续的记忆时标。这里增加的是“哪些信息由哪个可学习状态、以多快的节拍写入”的设计轴；较慢的参数更新不等于对一个 context buffer 作 EMA，也不会自动把模型内部状态变成可追溯的外部事实记录。

多时标组织还必须支付各模块的写入、状态驻留和相互干扰成本。作为工程推论，每个模块的输入范围、更新节拍、读写次序以及保留和重置边界都应与同一状态版本绑定；不能只记录一个总 context length，也不能把较慢更新理解为默认跨用户持久化。该披露支持研究这种内部记忆组织，但没有证明无限学习、彻底避免遗忘或普遍优于 Attention 的质量与端到端成本。任务没有稳定的多时标需求、更新预算不足或长期质量回归时，单份可写 memory、冻结参数加显式历史和外部检索仍是合理分支。

多份内部 bank 的读取还可以受较慢的 context state 调节：对近期已检索的 proposal context 作有界 EMA，将其汇聚并投影成 bank query 的加性 bias，而不把这个缓冲当作新的事实记录或参数优化器。Context persistence、bank addressing 与 write-back 分属不同接口；对写入证据再作 EMA 也不是累积训练 loss 的梯度。[Miniature Brain 的小型符号实验](https://arxiv.org/html/2603.07217v1)展示受监督的 bank routing 可以明显分化，关联 recall 却仍约5%，因此路由分离必须与实际读出成功分别验收；逐项叠加消融不证明任意组合的必要协同，entropy/检索范数 gate 也不自动拥有 confidence 或 novelty 的真值。额外 bank、context/momentum buffer、监督标签、训练与读取都计费，状态更新次序和 reset 必须另行绑定；context 漂移、覆盖不足或任务回归时，保留简单单 bank、原 Attention/可回放历史与外部检索，不由内部热图宣布记忆能力提升。<!-- source-family:SF-2026-ARXIV-2603-07217 -->

### 先定义写入目标：重建关联还是保留后续行为

先看把写入目标显式化的 test-time training with KV binding：若每步用历史 key/value 定义在线回归
目标并更新 fast weights，在特定假设下其读写可重写为 history-dependent linear Attention。这个等价性解释了
为何它能携带连续计算状态，却不赋予逐事实回读、provenance 或删除语义；当 optimizer、nonlinearity、更新步数
或 binding 假设改变，等价关系也可能失效。普通 KV 在精确 token addressing 时仍合理，外部 Agent Memory 仍由
第77章治理。

写入目标也可以是已经观察到的下一token所产生的同层hidden，而非局部重建聚合：以当前MLP激活作key，经已训练投影把下一位置状态作value写入down-projection fast weight。[受限NTP条件分支](https://arxiv.org/html/2606.21803v1#S3)训练只让后续chunk读取此前chunk的写入，且舍去跨chunk末token配对，因此目标不会回流到自身预测；它不是原NTP交叉熵的直接参数梯度。推理改在已见prompt的有限后缀上解带ridge的完整回归，再只影响Decode，原prompt KV不重算，答完恢复权重；共同target不等训练outer-product与推理solver同一目标。去whitening可崩溃，部分短窗检索与通用任务仍反退；持续预训、投影、prefill中间量、Gram求解与请求reset均付费。支持、数值或净质量预算失配时，保冻结MLP/原KV、较弱写入与显式回读，不把closed-form或未来已知监督签为免费、无限记忆和无损适配。<!-- source-family:SF-2026-ARXIV-2606-21803 -->


请求内写入也可以不逐步反传主网，而由预先训练的 control network 调节局部 plasticity：主网络保留 fixed 与 plastic 两份连接，control 读取 hidden 和已经获得的 correct 反馈，给出 scalar gate，使 pre×post×gate 决定局部更新。[AutoHebb 的受限分支](https://arxiv.org/html/2610.40757v1)把每次经历的局部写入与外层训练分开；control 和 fixed weights 仍通过带标签的 BPTT 学习，不是整个体系免梯度，在线反馈的可得时点也不能省略。<!-- source-family:SF-2026-ARXIV-2610-40757 -->

关联与 outcome 可由不同 plastic 层承载，但有限比较不证明所有任务至少需要两层。理想化收敛还依赖可分、步长、近正交/对称支持与持续出现的训练事件，不能直接传给原网络或任意有限 episode；更大任务仍会退化，元训练中的测试更新也是特权。Plastic state/reset、控制反馈、BPTT 轨迹和全部任务回归均计费；反馈、支持或保留能力不合时，保原 delta/TTT、显式历史和固定网络，不把局部可塑性批准为无限知识或已接入 Transformer。

调制状态也可以组织成独立的事件集合，而不只是一张持续更新的plastic矩阵：每个对象携带payload、类型、位置、寿命和内部状态，经发射、迁移、停靠、释放与衰减，在到达位置改变activation、参数、局部更新规则或memory。[Neuro-Vesicles的设计提案](https://arxiv.org/html/2512.06966v1)把“如何传递调制”和“到达后改什么”分开，使事件状态及其生命周期成为网络状态的一部分；这不是普通Attention的精确重写、已接入Transformer或经过性能验证的新长上下文能力。实现这种离散分支须共同声明事件身份、更新次序、释放目标与reset，有限寿命也不自动限制持续发射下的总population。若改用连续density训练，还须先区分content总量与每对象均值、补齐非负性/离散化和梯度语义；原印式将mean称作contentsum后再乘density，不能直接授已核等价或唯一可执行近似。全部事件驻留/路由、发射与释放网络、轨迹控制/训练和独立任务回归都付费，稀疏事件不当然比tensor便宜。状态、训练支持或预算未验时，保固定conditioning、较简单局部plasticity/显式历史与原网络，不由生物类比、可微名称或有限寿命批准稳定训练、无限记忆和硬件净收益。

<!-- source-family:SF-2025-ARXIV-2512-06966 -->

历史写入还可以由预先训练的递归模块完成，而不在每次请求中更新基座权重：窗口内保留原K/V，只有出窗K/V进入固定容量state，当前query分别读取近端attention与压缩记忆后相加。冻结原骨干，以full-attention teacher的输出分布训练新增模块，并在训练中随机改变窗口，能够把“哪段历史被压缩”和“新增路径怎样消费它”一起适配。冻结的是模型参数，不是请求内state；它也不同于将每条历史保存到外部可审计Memory。

[受限AHN对照](https://arxiv.org/html/2510.07318v1#S3)中，平均长任务可以改善，exact recall却几乎仍是window水平、远低于full attention，故压缩不等逐字信息无损；较小梯度也不能证明相应token已被完整存储。Teacher前向、模块训练、双路径状态和长短任务回归均付费，矩阵乘FLOPs估算省略部分算子，不代表端到端速度或SLO。任务需要精确证据、模块消费失准或净费用不合时，保留原full/window attention、显式历史或外部检索，不由冻结base批准任意context的免费插件。<!-- source-family:SF-2025-ARXIV-2510-07318 -->

单个 chunk 的重建更新可能迅速覆盖较早关联，因此写入目标之外还可增加一次 consolidation：先按当前数据更新 fast weights，再按逐参数 importance 把它们拉回较慢的 anchor；streaming EMA anchor 随历史缓慢移动，而 importance 可由更新幅度或更新与漂移的乘积作代理。这不是把多个 memory 模块设成不同学习频率，也不应把这些代理直接叫真实 Fisher。它用额外 anchor/importance 状态与修正计算换取保留—可塑性的可调接口，anchor 仍是参数参考，不是可追溯事实记录。<!-- source-family:SF-2026-ARXIV-2604-07350 -->

[Fast Spatial Memory 的有限重建对照](https://arxiv.org/html/2604.07350v1#S3)支持小 chunk 下研究这一分支，未证明无限序列、不遗忘或 action-conditioned dynamics。过强修正可能压制新信息，未受硬界约束的步长也可能越过 anchor；稀疏视图和 importance 失准仍会退化。训练、每 chunk 梯度、两份状态与后续读取都计费，更多可用 frames 不是所有场景端到端更省。需共同绑定 chunk 人口、更新/修正次序、anchor cadence 与 reset；历史变化、质量或预算失败时，保留原 TTT、较大 chunk、显式历史/几何 bank 与重观测，不让记忆正则取得事实或删除语义。

若适配目标只想保留近期视频影响，还可在 frame 入窗、尚未适配时缓存其 feature，离窗时用时间条件化恢复把当前输出拉向这份旧 feature，再按预测残差与历史相似性决定是否继续更新。[FFN 的受限 TTT 分支](https://arxiv.org/html/2606.26515v1)由此改变遗忘 target 与更新时机，不是精确撤掉旧梯度或求出同一滑窗最优，更不等隐私删除；比较真实下一 frame 的 surprise 至少引入一帧 lookahead/延迟，不能与 strict-causal 路径同权计价。旧 feature 的参数版本、buffer/窗口、skip/恢复次序与实际可见帧须共同保存，未闭的阈值/聚合不补成完整 recipe。冷启动、前瞻、feature 驻留、恢复/适配梯度和任务回归全付费，单步时间须对实际采样率结算而非授高 FPS；未来帧不可用、旧目标失配或净质量费用不合时，保原 TTT、较短明确窗口、固定 encoder/显式回读，不由只触及少量 frame 批准总内存常数或无限时长可靠。<!-- source-family:SF-2026-ARXIV-2606-26515 -->

写入目标也可以来自已经执行的历史读取，而非直接重建每一对 key/value。一个受限分支保留有界 episodic buffer 处理例外，以连续状态承载背景，再把反复检索得到的输出作为停止梯度的 teacher，训练低秩 semantic adapter 近似这些读取；router 选择何时仍调用 episodic 路径。这样，“是否少检索”与“被省去的读取能否由参数近似”成为两个必须联合验收的问题。[CRAM 的必要方法与反侧](https://arxiv.org/html/2602.12204v1)中用于衡量近似质量的 q 本身仍依赖真实 retrieval output，不能据此宣称部署 gate 无需读取便能免费获知误差。检索次数减少也不保证整体状态可用：局部 dynamics 和 activity 任务发生质量退步，attention reduction 并非端到端时延。buffer/连续状态驻留、teacher 检索、adapter 更新、评分与路由均计费；重复模式不足、分布变化或误差不可校准时，保留真实 episodic 读取、固定路由和原 Attention，而不是把 learned 近似当事实证据。<!-- source-family:SF-2026-ARXIV-2602-12204 -->

历史重建之外，还有以**后续行为**定义压缩目标的分支：保留完整历史 `XY` 的冻结 teacher 先产生后续片段 `Y` 的 hidden-state 目标，移除 `X` 的学生只读 `Y`，通过 LoRA 更新去匹配这些目标，再滚动吸收下一段历史。这与用历史 KV 做在线回归不同：前者训练的是有限后续片段上的行为近似，后者定义的是状态读写关系。[受限实验](https://arxiv.org/html/2604.20915v1)支持这一目标分支，但有限 `Y` 上对齐不证明任意未来的因果效应保持，也不恢复逐 token 证据。<!-- source-family:SF-2026-ARXIV-2604-20915 -->

这种方法以 teacher 前向、学生反传、adapter 更新和状态生命周期换取更短的显式历史。更新后的权重、吸收边界、训练片段与 reset/checkpoint 规则必须一起管理；这是系统的状态隔离要求，不是论文已验证的多租户机制。Llama2-7B/RTX4080SUPER 的作者时延扣除了 Prefill，短上下文反而较慢，同步窗口也非越大越好，因此不能宣称全成本常数或无限容量。需要准确引用、删除审计、域外稳定性，或在线更新成本不划算时，显式 KV、可回放历史与外部检索仍是合理回退。

逐出的 KV 还可以通过已训练的 forward 接口写成动态权重，而不在每个 context 上反传优化：用一组 global query 读取被逐出的 key/value，将所得压缩量加入请求内状态 `S_e` 并归一化，再以 `A S_e B` 产生低秩增量供后续 token 使用。这里训练得到的 query、A/B 与 base checkpoint 是模型资产，沿历史滚动变化的 `S_e` 才是 request state；它不是普通可永久 merge 的固定 LoRA，也不是逐 token 可精确回读的 KV。[原始机制](https://arxiv.org/html/2602.16839v1)的 Qwen 配置描述与官方 config 冲突，本处只采用接口，不采用其精确模型性能或 attention-only 成本为全流程常数。压缩、动态 matmul、状态驻留与训练均有费用；eviction/order、状态版本、request reset 与可回放历史应由 runtime 绑定，这是工程防污染边界，不是作者已验证的租户隔离。压缩失真、身份不明或质量回归时，保留原 KV/full或sliding attention、显式优化及外部检索分支，不把内部动态状态提升成持久事实或授权证据。<!-- source-family:SF-2026-ARXIV-2602-16839 -->

写入控制还可以来自自然语言指令，而不是固定 surprise 或把整份文档一律吸收。先将 document 与“只学习哪些事实、格式或拒答行为”的 instruction 共同编码，把 hidden-state embeddings 写入内部 bank，再由未来 query 读取；训练时同时用当前与旧步骤的正向/排除 probes 约束 write 和 read，测试时仅更新 bank 而不更新 base parameters。这是模型内的可学习读写接口，不是 Ch77 的外部检索索引，也不是每份文档另跑 SGD。[Generalized Neural Memory 的受限实验](https://arxiv.org/html/2602.23201v1)中只训练 reader 的消融丢失 selectivity/format，支持让写入参与目标的选择；但 synthetic CounterFACT 的已知假事实与随机指令只检验行为控制，refusal 或 unchanged probe 不证明隐私删除，整层互换也不识别独立的 instruction 因果变量。<!-- source-family:SF-2026-ARXIV-2602-23201 -->

这种分支支付 probe 训练、每层 bank 驻留与额外读取费用，并需绑定写入边界、覆盖和 reset；bank 的随机 overwrite 与约20步后的 retention 退化不允许无限记忆承诺。RAG/ICL 基线 prompt 在 test-ood 上择优，不能当作完全未触碰的测试集比较；精度、硬件、端到端 SLO 未在必要材料披露。冲突文档或保留目标失效时，应回到显式历史、外部检索或独立可核的写入策略，不把内部 learned state 当事实或授权证据。

### 把可写容量扩展为稀疏 Slots

Test-time memory 也可以沿容量结构继续分叉。Dense fast-weight matrix 容量固定且每次更新触达较大状态；
Product Key Memory 先用两组子 key 的 Cartesian composition 建立大量 slots，再只读取少量 top-k entries，
但传统 PKM 在 inference 时冻结，只保存训练期形成的 slow-weight knowledge。将 key/value slots 在 forward
中按 chunk-local objective 更新，便得到一种 sparse fast-weight memory：

```text
hidden states
→ sparse product-key addressing
→ local write objective updates selected key/value slots
→ gate memory output into token path
→ carry updated fast weights across later chunks
```

这条路线用稀疏访问换取更大可写容量，却新增 slot collapse、竞争写入、顺序依赖、遗忘与实现效率问题。
边际 slot-usage regularization、对同一 slot 的写入聚合和 lookahead target 可以改善作者设置中的寻址与写入，
但不是通用 memory protocol。FwPKM 的长流实验主要支持“反复读取可逐步积累信息”，并不证明一次读取、
开放域事实、并发 session 或真实 Agent personalization 已经成立；其实现吞吐也受未优化 kernel 限制。

这里还要区分两份形状相同但生命周期不同的状态：训练得到的 `M_0` 是 checkpoint 的 parametric initialization，
进入一次 sequence/request 后演化的 `M_t` 才是 runtime mutable state。扩大 slot 数量可以在作者 iso-FLOP 设置中
增加 addressable capacity，却同步增加 HBM footprint；它不意味着每 token compute、memory traffic 或服务容量都
保持不变。Checkpoint restore 只能恢复 `M_0`，session resume 则必须绑定并恢复正确的 `M_t`。

因此 runtime 必须把 fast weights 当作 request/session-owned mutable model state：identity 至少包含 model
revision、initial state、chunk/order、update rule、precision 与 reset/checkpoint boundary。Batch 中无意共享会
造成跨租户污染，失败重试若从错误状态继续也会改变输出。Attention 在短上下文和逐 token 寻址上
仍更可靠；精确 provenance 还需原文、位置与来源绑定。外部 RAG/Agent Memory 在 ACL、delete 与引用要求下仍更可控；sparse fast weights 只补充模型内部
低 FLOPs 持续写入这一分支。

### 写入目标的有效期必须覆盖状态的使用期

Fast-state architecture 还必须与训练 objective 的 credit horizon 对齐。若 state 会跨多个 chunks 被读取，却只用
当前 token 或当前 chunk 的 loss 决定写入，optimizer 会偏好立即有用但长期污染的更新。一个更长 horizon 的分支是：

```text
state before chunk k
→ propose fast-weight update from chunk k
→ consume updated state on later chunks
→ score the next-sequence usage window
→ assign credit to the state transition, then commit or reset
```

这会让训练目标更贴近 state lifetime，却增加 delayed credit、跨 chunk replay、reset boundary 和 online update cost。
同一 sequence 不同 prefix 的 relative reward 也不等于原始 same-prompt GRPO；normalization population、state version
与使用窗口必须写入 objective identity。短状态或写入作用可立即验证时，local loss 仍是更稳定的旧方案。

不保留过去activation的反传图，还可改为在查询时重建旧输入，再训练一条局部代理，而不只截断原梯度：写key/value时另把输入向量存入关联权重，query按相同匹配权重读出输入的加权重建，由当前慢投影重新产生输出并接收监督。[受限MHN分支](https://arxiv.org/html/2511.04593v1#S3)据此训练慢query/value投影，key另用查询—重建key对齐；这不是跨过去写入步骤求导，也不证明恢复了原BPTT梯度。重建的噪声、winner碰撞和训练代理与实际读出不同，都可能让当前代理下降而真实读取退步；已知有限符号上的防碰撞投影不自动扩到开放输入。证据仅四类不重复符号/短context的模拟，快权重逐序列重置，比较容量、学习率和初始化亦不同，不能签无限记忆、生物实现或LLM净加速；原文部分更新/梯度印式未闭，不作可执行recipe。输入备份、关联写入/读回、局部重训与独立实际读出回归共同计费；重建、身份或质量不稳时，保留显式历史、较长反传窗口或原受限局部目标，不让一份可读记忆替慢表征学习与真实任务验收。

<!-- source-family:SF-2025-ARXIV-2511-04593 -->

外环训练还要区分“实际执行了多少次写入”与“保留多长的梯度路径”。[一种低秩context适应分支](https://arxiv.org/html/2507.06415v1#S3)冻结base，以context语言建模更新adapter，再按更新后的问答表现学习其初始化；为节省meta-training反传图内存，仍执行全部内环更新，却只对最后一段更新保留计算图。这截断的是初始化如何收到早期写入的credit，不是把早期context从已更新state删除，也不保证压缩后任意未来问题仍可回答。写入步数、梯度保留窗口、adapter与optimizer状态、读取目标和reset须分别绑定；少存graph不等少做forward/gradient或推理免费。受限合成任务与小模型对照也不隔离全部收益来源，先产supporting facts的训练目标不能与直答基线混为同一输出协议。meta-credit截断造成质量退步、首读预算不足或需要精确引用时，保留较长反传窗口、显式历史与外部检索，不把有损参数记忆当事实或删除凭证。
<!-- source-family:SF-2025-ARXIV-2507-06415 -->

### 多次读取能否摊薄显式优化的写入成本

另一条分支不是让固定 update rule 直接提交一次写入，而是在每个 context 上显式优化一份临时 memory state：

```text
context evidence + initialized memory state
-> inner-loop write objective
-> several bounded gradient updates
-> frozen optimized state serves one or more reads
-> reset, retain under a lease, or discard
```

这把 write 从普通 forward 的副作用提升为可观测的优化过程。它可能在同一 context 被多次读取时摊薄写入成本，
却新增 inner-step budget、初始状态、optimizer/precision、early stop、tenant isolation 和 retry semantics；第一次读取
的端到端延迟也可能更差。GradMem 的实验性结果只说明这种 WRITE/READ 分离在作者模型与任务中可行，不证明
每个 request 都值得在线训练，也不支持把临时参数直接升级成跨用户长期知识。一次读取、严格 TTFT 或状态难以
隔离时，单次 forward memory、Attention 或外部 RAG 仍更合理；只有预计重复读取、收益可测且 reset/rollback
明确时，显式优化的 context state 才可能跨过 break-even。

摊销条件可以直接写成 `C_write + N*C_read < N*C_full`：左边是一次优化写入加N次读取，右边是原路径N次完整处理。只有 `C_read < C_full` 才有有限的成本摊销点，而且必须先满足相同质量要求。准备、状态搬运、重试和失效后的重新写入都计入对应成本；较小的state并不单独证明首次读取延迟更低。

这并不是免费的无限上下文。在线参数更新增加 write compute、数值稳定性、污染与 session
reset 问题；压缩后的 memory 也不能提供显式 token history 那样的逐项回读接口。Attention 的逐 token 寻址
也不单独提供 provenance，仍需保留原文与来源绑定。作者在
特定规模和 benchmark 上的结果只证明该设计值得继续研究，不能证明它已经替代 Transformer
或外部 RAG。

### Offline Consolidation 把 Wake-time 与 Sleep-time 分开

<!-- semantic-body-binding:SF-2026-ARXIV-2605-26099:start -->
在线 fast-weight update 适合每个 chunk 都能立即验证的写入，却把额外计算放在请求关键路径上。论文验证的受限机制是在
KV eviction boundary 前，对当前 context 执行多轮 recurrent passes 来更新 SSM fast weights，随后清空 KV，并把额外计算
留在 consolidation phase。把这条机制落到可恢复 runtime 时，还需要进一步冻结 recent context 与当前 fast-state version，
再由质量与一致性 Gate 决定是否原子提交新 fast state；只有提交成功后才能清空对应 KV。后半段是系统设计推论，而不是
论文已经验证的实现：sleep trigger、pass budget、state version、clear/commit 和恢复点必须共同构成 context lifecycle。

这条分支用离线计算换取稳定的 wake-time latency，却新增暂停协调、重复提交、状态分叉和不可恢复丢失风险。受限证据只覆盖作者的 hybrid attention/SSM、合成与数学任务及披露的 sleep schedule，不证明任意上下文都可无损写入 fast weights，也没有验证多租户隔离、迁移或生产 tail SLO。sleep 超时、质量回归或恢复验证失败时，运行时必须保留旧 fast state 与 KV，不提交新状态，并回退 full/sliding attention、普通 recurrent update 或外部检索。<!-- semantic-body-binding:SF-2026-ARXIV-2605-26099:end -->

还必须与第 77 章的 Agent Memory 划清边界：这里的 owner 是模型 forward 过程中的内部自适应
state，通常没有用户授权、来源追踪、跨会话持久化和删除语义；Agent Memory 则是平台管理的
外部 durable state。二者只有 `Principle Reuse`，不能因为都叫 memory 就共享同一治理结论。

### 写入 Admission 与停止读取不能共用一个判断

Recurrent/compressed state 还需要把“是否写入”与“是否停止读取”拆成两个 gate。Unconditional update
能保证每个 chunk 都被消费，却会把无关信息和噪声不断写入；update gate 可以控制 admission，但不能说明
当前 evidence 已经充分。Exit gate 依据任务状态停止扫描，节约后续计算，却会在 exhaustive、多答案或未知
证据位置任务上产生不可恢复的 premature stop。因此 runtime contract 应包含：

```text
chunk identity
→ write / skip decision
→ memory-state version
→ continue / exit decision
→ exhaustive-task bypass or fallback
```

固定大小state除了靠gate决定写什么，还可以在训练目标中明确“为哪类未来保留什么”：用state预测所声明的未来量，同时以信息瓶颈代理限制它携带的输入细节。辅助decoder或互信息上界把压缩压力接到表示学习，不是运行时自动知道哪些旧证据以后永远无用。预测目标、未来horizon、压缩系数与辅助模型共同决定保留偏好；对均值预测足够，也不等对完整未来分布或任意后到query充分。

[MPS-SSM的受限对照](https://arxiv.org/html/2508.03158v1#S3)采用有限权重的预测—压缩联合目标；较强压缩可以抑制所测噪声，也会损害clean任务，MSE小和辅助重构不授严格最小充分性或不变性。应分别验原始质量、声明扰动和未见未来查询，计入辅助decoder、系数搜索、训练及完整状态更新费用；噪声假设或目标支持失配时，保较弱压缩、原SSM/hybrid、显式历史与必要回读，不让固定state自行取得证据充分或停止资格。<!-- source-family:SF-2025-ARXIV-2508-03158 -->

### Recurrent State 的控制信号不能取得 Truth Authority

内部低维 state 可以提出 evidence activation、继续迭代或停止的控制信号，却不能证明当前答案正确或证据已经充分。state detector、更新规则、stop threshold 与模型版本必须共同校准；误判会造成漏读、过早停止或无效循环。<!-- source-family:SF-2026-ARXIV-2609-16055 -->

即使更新方向的局部导数为正，有限 recurrent step 仍可能因 curvature 或 overshoot 变得有害，因此还要把方向与 step magnitude 分开验收。校准域外应回退固定保守步长、显式 history/完整上下文或减少循环，而不是让内部 state 自签完成。<!-- source-family:SF-2026-ARXIV-2609-16665 -->

现有证据限少量 text/VLM 与 looped-transformer family，不证明普通 decoder 或开放域 free-running 的通用停止策略。

下一阶段压力不是继续宣称更长窗口，而是定义写入、遗忘、
reset、checkpoint、migration、isolation 与 provenance 之间可验证的组合关系。

## Hybrid 与迁移：明确两类状态怎样共同承担历史

线性 Attention、SSM 与前面的 delta-rule memory 都把增长历史换成受限状态，但它们的写入、遗忘与读出规则不同，不能仅凭“recurrent”合并成同一种模型。压缩状态负责背景积累，少量完整或局部 Attention 层负责显式读取，便形成 hybrid 的基本分工；完整层保留多远、局部窗口多大，仍决定哪些历史可以直接访问。

[Megalodon](https://arxiv.org/html/2404.08801v1#S3)让 attention 直接读本块，块间传复数 EMA 的末态和时间归一化的累计统计量。前者传递衰减后的序列信息，后者让下一局部块使用一致的历史归一化，不必搬整段历史 K/V；合并仍需遵守块起止与递推顺序。训练对照里，额外状态在短上下文会有损耗，较长序列才可能由局部 attention 摊回；更长文本上较低的困惑度不是远端 token 可逐个读取。<!-- source-family:SF-2024-ARXIV-2404-08801 -->

也可以把跨块记忆写成可由普通 attention 读取的潜在槽。[TransformerFAM](https://arxiv.org/html/2404.09173v1#S2.SS2)用本层的旧槽和本块 token 算出下一块继续使用的新槽；本块 token 同时读旧槽、当前因果前缀和滑窗保留的旧块。这是注意力更新过的摘要，而不是复数滤波、被逐出 token 的原 K/V，或跨层任意共享。不需要为槽新增注意力权重矩阵，但作者仍学习初始槽并做 LoRA 适配；槽递推会增加块间依赖与运行费用，具体探针不能证明任意历史无损。<!-- source-family:SF-2024-ARXIV-2404-09173 -->

这也保留了旧方案的成立条件：逐字引用、稀有关联和未知未来查询依赖完整历史时，显式 Attention 或检索仍合理；稳定流式处理、可压缩背景与长历史预算受限时，固定状态更有吸引力。Hybrid 同时支付状态更新和 KV 管理成本，需在目标长度、干扰和检索任务上验收，不从渐近复杂度直接推断吞吐或质量胜出。

将多份文档pack进同一序列时，两类历史状态也必须在边界分别隔离：Attention的mask、SSM的递归carry与局部卷积history不是同一份状态。一个受限实现用position tensor标识文档边界，在递归指数中施加大负偏移，以极小carry近似重置；[Falcon-H1的报告域](https://arxiv.org/html/2507.22448v1#S2.SS2)提供这一工程分支，但“非常小”不应写成所有精度下严格为零。

例如exp(-80)约为1.8e-35，低于FP16的最小subnormal，却仍高于BF16的最小normal；不能用同一个1e-45阈值证明二者都已清零，实际算子和累积精度还会改变舍入。即便递归carry足够小，也须另验卷积和Attention是否跨文档读取，并保pack位置、状态初始化与精度的共同身份。边界标记、reset算子、双状态维护与独立跨文档回归均计费；隔离未证或质量回退时，保显式逐文档reset/不跨文档packing与原mask，不由近似指数衰减批准整个hybrid严格文档独立。<!-- source-family:SF-2025-ARXIV-2507-22448 -->

两种状态的组合还需说明本层的信息流：级联block先让一路更新表示，再将结果交给另一路；parallel block则让两路消费同一输入，保留独立输出后再融合。融合可以是平均、可训练投影或以一路输出作key/value的attention读出，因此“各有一半层”不定义同一个hybrid。[受限的Mamba/SWA对照](https://arxiv.org/html/2510.26912v1#S4)中，级联顺序、融合方式与FFN放置会改变短窗/长窗回忆表现；表示相似度或平均attention较高只提供诊断，不能证明两路已经学会互补或某种排列普遍最优。

这也使架构和数据适配成为需分开的预算轴：在保持原预训练分布附近追加paraphrase回忆训练，可改善所测回忆/常识取舍，却不等所有阶段都适用，早期混入与某些专门recall数据仍可能退化。双路状态、额外聚合/FFN、teacher合成和持续训练都付费；相同参数或tokens不代表同FLOPs、wall-clock及服务延迟。受测430M/1.3B与有限2.8B适配不能规定更大模型的固定顺序；目标长度、召回或净预算不合时，保留原级联/较简单融合、显式Attention与外部检索，按完整模型的长短任务联合回验。
<!-- source-family:SF-2025-ARXIV-2510-26912 -->

Hybrid 的显式读出也可拆成方向与幅度，而不让归一化权重同时承担两种职责。[受限的三路 mixer](https://arxiv.org/html/2606.25156v1#S3)把非零的 attention value-sum 单位化，用有效匹配数量代理与 null sink 另给有界幅度，再加 gated-delta matrix memory；显式历史、匹配强度和有损背景状态分别消费。单位范数不证明方向或分布随长度不变，单步转移不扩张也不证明持续写入的总状态有界；零范数与数值规则仍需实现核验。有限小模型组合对照中，单独读出或只加 memory 不足，window/distractor 也可反退；每位数字命中率不是整条稀有关联精确恢复，多个配置更不等重复 seed。全局读取仍保留增长 K/V，并支付额外状态、训练、归一化与 kernel 费用；原文部分诊断口径未闭，不照录绝对稳定 recipe。目标长度、召回或净费用不合时，保留原 softmax/已验 GDN、较短窗口与外部检索，不把 PPL 改善批准无限精确历史或生产吞吐。<!-- source-family:SF-2026-ARXIV-2606-25156 -->

同一层也可以让两类记忆在读取时直接竞争，而不先各自归一化、再用外部gate混合输出：只将滑出窗口的K/V递归写入固定slots，近期原K/V留在精确窗口，当前query对拼接后的两组keys作一次softmax。长期分支得到的总权重于是由两组logits的指数和共同决定，每个head与query都能改变分配；这与只看当前输入预测scalar gate不同。Token何时从窗口移入压缩state、slot容量及两路的位置规则，都是模型语义，不是只改缓存布局；有限slots仍不能无损保留任意远端细节。

[受限的共同归一化对照](https://arxiv.org/html/2510.07019v1#S3.SS2)支持这条融合分支，但learned-gate对照在一项常识均分上略高，已有checkpoint转换后也有检索与MMLU退步，不能把共同分母当普遍质量优势。迁移要额外适配，slot/window搜索、双状态维护、kernel与完整长短任务回归都付费；单H100算子或生成测试不等生产SLO。精确回读、质量或净费用未过关时，保留原full attention、独立gate或已验证的按层hybrid，不由结构统一批准免训练替换。<!-- source-family:SF-2025-ARXIV-2510-07019 -->

混合分工也可按信息职责而非层号划分：固定且需反复回读的短条件留在独立memory，持续增长的输出历史才写入递归state，让当前输出状态通过cross-attention读取条件，而不把条件只当一次递归前缀。[MAVE的受限语音分支](https://arxiv.org/html/2510.04738v1#S3.SS2)保留phoneme Transformer memory、用Mamba压缩audio历史；speaker reference audio仍进入递归前缀，因此不能由文本条件显式保存推断所有说话人细节无损。它增加text encoder、各消费层K/V与逐步读取费用，并不让完整模型只剩长度无关的state。约830M配置中各分支宽度/层数不同，不是hybrid唯一因果已隔离；所测A100/FP16/B1编辑约6倍省mem却慢于cached Transformer，长音频净加速仍未实测。Codec/对齐、双路径训练、全部递归与条件读取、解码和独立内容/声纹回归均计费；条件错配、历史细节或净质量费用不合时，保显式history、较短片段和已验原音/人工对齐，不由zero-shot或自然度批准声纹权利、任意长精确回读或普遍最速。<!-- source-family:SF-2025-ARXIV-2510-04738 -->

混合也可以发生在同一层的历史表示内部：先以全长 K/V recurrence 将远期信息写入逐位置状态，再只读取稀疏间隔的状态。它缩短的是 Attention 的直接访问集合，不是 recurrence 已经不消费被跳位置；只有先前状态能保留必要信息时，稀疏读才有意义。[RAT+ 的受限分支](https://arxiv.org/html/2602.18196v1#S4)在训练 batch 中同时暴露 dense 与较大 dilation 的读取模式，以免模型在 dense 访问下学会绕过 recurrence；这与按层交错两个算子、或 runtime 直接将 dense checkpoint 稀疏化不同。输出分布变化、recurrence 的初始化/学习及模式训练需共同验收，不能由 recurrence 存在推出所有 dilation 都无损。更稀疏访问有质量退步，sink tokens 也改变可见接口，pattern adaptation 与预训练预算须分开计账；GH200 算子对照或未训练质量的较大模型吞吐不签发服务 SLO。直接历史依赖、训练模式失配或稀疏质量失败时，保留 dense 读取、更小 dilation 与原有显式/递归 hybrid，而不是继续放大跳读间隔。<!-- source-family:SF-2026-ARXIV-2602-18196 -->

MiniMax-01 展示了固定状态与显式寻址的这一折中。Lightning Attention 通过调整乘法顺序和分块执行维护递归
`K^T V` 状态，计算可随序列长度近似线性增长；但论文实验发现 pure linear attention 的
retrieval 较弱，于是每七层 linear block 后保留一层 softmax Attention。这里旧方案仍然
合理：linear path 负责便宜地传播长历史，softmax path 周期性提供内容寻址能力。代价是
两类 layer、两种状态和并行实现同时存在，模型不再拥有单一 Attention contract。

这种分工由结构提供机会，却未必会在联合训练中自动形成。若一路先降低了检索预测误差，另一路获得的检索学习信号就可能变弱；一项[受限 hybrid 训练研究](https://arxiv.org/html/2610.26830v1#S3)用 mixer-output 替换及冻结/解冻对照观察到这种竞争，并在早段暂时冻结整个 recurrent block，再恢复共同训练，以给 attention 建立检索能力的机会。这里冻结包括 MLP 与 normalization，不是仅停止记忆写入；胜负还随数据距离分布、初始化和冻结时机改变，不能据此规定所有 hybrid 都先冻 recurrence。180M～1B 语言模型的相同架构、数据/token 与优化 schedule 对照支持有限质量收益，但有常识任务切片反退，单 seed 和同 tokens 也不证明同 FLOPs 或 wall-clock 优势。阶段 checkpoint、optimizer reset 与两类运行状态必须一起管理，所有训练与回归都计费；分工、检索或净费用不合时保留原联合训练、已验固定 hybrid 或完整 Attention，不由组件各自擅长什么推断组合已经学会配合。<!-- source-family:SF-2026-ARXIV-2610-26830 -->

从已有softmax模型转换为局部与线性两路时，也须检查恢复的总分究竟依赖哪一路：分别移除sliding-window与linear分支，再以linear-only transfer、短适配或训练中暂丢局部分支，改变模型能绕过的路径。[受限hybrid转换研究](https://arxiv.org/html/2510.05901v1#S3)提供这种诊断/训练分工，但移除会改变幅度、协同与可读上下文；原linear路只读窗口外，关掉局部路还会失去最近tokens，不能单由其低分认证linear没有学习。相等gate系数不等相等功能贡献，局部常识分数恢复也不等长程回读已恢复。Transfer目标、branchdrop与window schedule改变预算，更多epoch或推理时补重叠窗口仍可反退，未闭的drop重缩放不补成通用配方。全部teacher/transfer、两路状态、适配/搜索与按长度和距离分层的独立回归均付费；远程消费、容量或净费不合时，保原full softmax、局部模型或已验固定hybrid，不由合并总分批准无损转换、可靠远程记忆或通用净速。

<!-- source-family:SF-2025-ARXIV-2510-05901 -->

冻结方向还取决于要先学会哪种能力。若任务同时要求顺序组合状态与按key回读，可以先关闭Attention对forward的贡献，让递归路径单独学习，再恢复Attention及共同训练；[延迟Attention的受限合成对照](https://arxiv.org/html/2510.00258v1#S2)给出与先冻recurrence相反的分支，而不是规定所有hybrid采用同一课程。训练至长度25的模10求和加关联回读有局部外推收益，但不同组合到75/100仍会退，且额外1500轮递归训练未与完整baseline计算量匹配，不能唯一归因shortcut已消除。阶段的forward可见路径、可训练参数、优化器与学习率及训练预算须共同保存，预训练、联合训练、双状态和两类任务回归都计费；任务、长度或净预算不合时保留原联合训练、另一冻结方向或已验显式/递归分工，不从小型LSTM任务推广全部SSM或自然语言模型。<!-- source-family:SF-2025-ARXIV-2510-00258 -->

辅助Attention还可以读取尚未累积的写入提案，而不读取已形成的memory state：短窗先提出增量，让较长窗只在原始增量间计算有界纠正，再将纠正后的增量写入递归carry。一条[受限相位记忆研究](https://arxiv.org/html/2611.04902v1#S3)保留raw proposals作为Attention源，不把纠正值反复反馈；单坐标单步角度界却不限制累计状态或整网效应。它与加长state读窗改变了不同的信息流，参数和直接可见范围也不完全匹配，不能只凭较好外推归因某一个接口。

验收时须分开训练梯度路径与运行时依赖：保持forward不变、只截断helper对原始提案的Q/K/V输入梯度，和在同checkpoint推理时关闭纠正，是两种干预。三层modulo-5逐位置监督中，上层纠正移除后仍大体保留较小seed差异，梯度截断只部分逆转；下层纠正却在推理时仍不可少，上层state读窗也能减差异。更长测试仍明显退化，故不证明通用credit-assignment因果、内部算法已吸收helper或自然语言记忆成立。全部训练/搜索、额外Attention与写状态、按长度/seed及checkpoint规则的回归都计费；外推或净预算不合时，保原局部递归、显式state读取或已验混合课程，不由单步有界或上层可移除批准全层删路。<!-- source-family:SF-2026-ARXIV-2611-04902 -->

这条混合路线也可以从**训练预算**而非仅从推理 KV 出发。显式 Attention 擅长按内容回读，递归状态擅长顺序累积；“先更新状态，再根据该状态选择历史”需要两种能力组合，而不是简单把更多层换成较便宜算子。在限定深度、精度与复杂度假设下的形式任务及合成 state-based recall 中，混合可表达单一路线难以完成的组合；这不证明自然语言里的每项收益都由该表达性差异造成。

因此架构验收应同时比较固定训练预算的质量与达到同一目标所需的 token/计算，再分解 recurrent 比例、放置、gate 和数值状态。受限 Olmo Hybrid 实验把大部分 sliding-window 层改为 GDN、保留周期性全局 Attention，在约 7B/6T-token 路线上取得数据效率证据，却调整了形状/recipe，部分代码、QA 与 held-out 指标仍退步；合成任务的负特征值收益也不能解释所有语言建模 scaling 差异。较少 token 不直接等于更短 wall-clock：新增状态、反向和 kernel 成本仍须测量。检索精度或已有执行栈更重要时，原 Attention 主线仍成立；只有质量—训练成本—服务状态三者共同受益，才值得替换。[混合架构、受控比较与消融边界](https://arxiv.org/html/2604.03444v1#S5.SS1)

混合架构的候选筛选也应以完整组合为单位，而不能先按纯线性模型排名选出“最佳便宜层”，再默认插入少量Full Attention仍保持排名。[受限的小模型比较](https://arxiv.org/html/2507.06457v1#S4)中，纯模型的领先者与加入精确层后的优势配置并不一致；六项下游零样本分数的均值变化较小，也没有消除各类检索任务对组合的不同敏感性。因此候选组件、混合比例与放置、训练预算和目标任务必须联合回验，不能用一个standalone分数或平均分替代组合资格。这些比较仍同时改变组件和最佳比例，观察到的gating或forgetting关联不证明它们分别是必要因果，Full层更多也不保证所有任务单调改善。额外训练/搜索、固定state与精确KV、异构kernel及真实memorytraffic均计费；组合回归、检索或净费用未过关时，保留已验固定hybrid或Full Attention，不把局部FLOP图当部署SLO。
<!-- source-family:SF-2025-ARXIV-2507-06457 -->

与前面稀疏选择器部分的 NSA、DSA 对照，这三条路线解决的问题并不相同：hybrid linear/softmax 保留两种记忆偏好，NSA 联合设计训练
稀疏与硬件访问，DSA 强调既有模型的 staged migration。最终应比较的是 effective utilization、
Prefill/Decode 两阶段收益、KV traffic 与迁移成本，而不是只比较渐进复杂度。

### Hybrid Attention 还需要按层分配精确访问预算

把 Full Attention 与线性、局部或递归层交错，最初通常被理解为“以少量精确层补回近似层损失的召回能力”。但训练诊断进一步暴露了两种不同职责：高效层不只节省计算，也会改变表示形成与优化路径；真正需要跨越长距离、精确回取历史内容的工作，仍可能主要落在少数 Full Attention 层。于是层比例不能只按 FLOPs 均匀切分，而应同时测量各层对优化稳定性、长程 retrieval 与运行时状态的贡献：

```text
hybrid layer layout
→ representation / optimization path
→ long-range retrieval responsibility
→ per-layer exact-access budget
```

精确回取由softmax完成，也不说明前面的递归层只负责便宜背景：[受限hybrid干预](https://arxiv.org/html/2611.01909v1#S5)在相同字典、不同查询的配对输入上，交换递归state或其末位置读出，可改变后续reader的query与目标。移除该块后最终答案仍正确，可能只是更晚的reader补偿，因此应分开核query构造、当前reader选择与终局答案，而不由零总分损失批准删块。跨模型转移还需要拟合表示对齐，并在多reader链上保持接口；反向替换仅部分恢复，单token合成检索也不代表自然语言模块可任意互换。所有双路运行、state/读口干预、alignment与独立任务回归均计费，路径、对齐或质量失配时保原组合与显式读取，不由可重定向或少量拟合批准无损裁层和服务净速。
<!-- source-family:SF-2026-ARXIV-2611-01909 -->

还要区分**何时计算证据**与**查询时从哪里读回**。Prefill 的递归层可以先改变传给后续 Attention 层的表示，后者再把变化写入 KV；到了查询时，只恢复最后的递归状态并不会回滚已经写入的 KV。[配对前缀干预](https://arxiv.org/html/2612.23920v1#S3)先改变 Prefill 中递归块的贡献，重算两种状态，再分别恢复 KV 或递归状态。四个主要受测模型的合成精确检索中，保留改写后的 KV 仍保留了大部分答案分差的变化，只保留改写后的递归状态则没翻转答案。这条证据补的是写入路径，不否定前面的查询构造路径；另一个受测 checkpoint 和反向顺序的长距两跳任务则显示读出时的递归状态也可能有贡献。诊断哪一层可省时，分开干预 Prefill 写入和查询读出，不能凭末状态互换的阴性结果就删计算、裁缓存或互换两种状态。<!-- source-family:SF-2026-ARXIV-2612-23920 -->

增加 Full Attention 比例能提高精确访问容量，却会恢复成对计算和 KV 流量；一味扩大高效层窗口也可能让这些层重复承担自己并不擅长的 retrieval。作者在若干 hybrid backbones 上的 scaling 与 probing 只支持这种职责分化在其训练合同内出现，不给出跨架构通用比例。短上下文、硬件无法高效执行异构层或任务要求任意位置精确回看时，纯 Full Attention 仍是更清楚的基线。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-15378 -->

上述固定布局之外，还可以为每个 block 配对 Attention 与 SSM，让同一模型按 request 的上下文选择完整布局。为避免 Decode 中改路后发现所需历史状态根本没有构建，一条分支只在 Prefill 汇聚输入、逐 block 选择一个 branch，并把选择固定到本次生成结束；训练用两路 soft mixture、推理改为 hard routing，因此需要共同训练与回归，不能当任意旧 checkpoint 的免费开关。它改变的是每个请求的精确访问预算，不是逐 token 随时切换的无损动态结构。<!-- source-family:SF-2026-ARXIV-2610-37432 -->

[受限 request-adaptive hybrid 对照](https://arxiv.org/html/2610.37432v1#S4)还揭示执行条件：shared FFN/norm 可保留整批处理，仅分开两路计算再合并，但 compaction、merge、profile 与异构 state 都有费用；GreenContext 的 SM 分区也不等普通 CUDA streams 自动隔离。相同文本 prefix 且此前各 block 的 branch history 一致，只保证当前 block 的输入 hidden 可复用；要复用本 block 产出的 KV/SSM state，还须本 block 的选择也一致。首次分歧时，应从该 block 的输入重算本 block 及后继，具体缓存责任仍由[第45章](../part-05-inference-system/45-why-kv-cache-speeds-up.md)承接。单H100、强共享article-prefix及指定batch的收益不批准未知arrival或tail-SLO，也不证明后续任务变化时原Prefill决定仍最佳。路由质量、复用支持或净费用不合时，保留已验固定hybrid与Full Attention；下面的逐层校准仍是另一种合理布局选择。

把所有层统一替换成 recurrent 或 linear state，执行规则最整齐，却隐含“各层对精确 token 访问同样不敏感”的
假设。逐层替换实验可以先测量该假设：若早层在移除 softmax 后质量下降更大、深层更能容忍压缩状态，则运行时
可以让早层保留更大的显式窗口，深层更多使用 recurrent aggregation：

```text
checkpoint + target workload
→ layerwise replacement sensitivity
→ per-layer softmax-window / recurrent-state budget
→ hybrid KV layout and kernel plan
```

这不是“深层一定不需要 Attention”的结构定律，而是一次与 checkpoint、任务、长度和实现绑定的校准结果。
它以更少的 KV 读取换取异构 layer plan、更多 cache identity、校准漂移和 fallback 复杂度；换模型、换 workload
或质量 slice 越界时应重新测量，并回退到更大的 softmax window 或 dense Attention。规则化执行、短 Context、
共享 cache 或校准样本不足时，统一 layer contract 仍更可靠。

<!-- source-family:SF-2026-ARXIV-2607-24788; daily-trace:papers/2026/07/29/README.md -->

层敏感性校准还可以用于选择随后重新训练的布局，而不是直接认证当前权重的转换结果。一个分支先冻结 midtraining 结束时的模型，只学习各层 full/sparse 混合系数，按系数选择稀疏层，再回到 midtraining 开始时的 checkpoint 重新训练所选布局。因此必须分别保存 selection checkpoint、训练起点、placement 与后续训练身份：旧权重即时替换的退步和重训后的结果不是同一个实验，也不能把结束时的层排序当作早期权重已经具备的能力。稀疏层的 sink/local window 不等于其余 full-Attention 层也只有固定窗口；校准与再次训练预算、异构 KV 和 kernel 成本仍要共同承担。任务或长度切片退步时，可扩大精确访问预算或回到已验收的 dense/fixed-hybrid 布局；重训路径与直接部署校准并存，不构成免费转换或普遍无损保证。<!-- source-family:SF-2026-ARXIV-2512-23966 -->

布局探索也可细到每层的KVhead：训练时以hard-concrete gate混合full与sliding-window Attention，在逐层或全局约束下共同更新模型与分配，再硬化成固定布局继续训练。[受限ConSA分支](https://arxiv.org/html/2606.18056v1#S3)中soft mixture、gate非零的概率与最终FA/SWA基数是三份对象：`P(z>0)`可用于expected L0，却不是内部仍有连续质量时的`E[z]`；按参数符号硬化也不自动继承期望预算或无损性。应分别核训练目标/配置、实际硬head数、完整质量与KV/kernel执行，不能把fullhead比例直接当相同资源比例或任意长窗保证。匹配checkpoint/token训练预算的局部收益仍伴任务反退，改gate参数化/正则/硬化的对照也不独占为一个约束器的因果。搜索阶段混合求值、两阶段训练、异构缓存/编译与长短窗回归均付费，理论FLOPs不等端到端净速。硬预算、长度支持或质量不合时，扩大full访问预算、重校准或保已验dense/固定hybrid，不从可学习分配批准精确预算、所有头均可替或部署SLO。<!-- source-family:SF-2026-ARXIV-2606-18056 -->

精确访问预算还可在同层的query-head之间分给显式历史与递归state，而不只在full和局部窗口之间选择。一条[受限head-wise迁移分支](https://arxiv.org/html/2606.20097v1#S4)用同长clean/corrupt答案的activation/path patch估计受测检索效用，留部分head为full Attention、其余转GDN；输出仍按原head索引拼接，先各自归一尺度再学习scalar，随后用局部hidden匹配、全局logit蒸馏与长窗训练修复组合。Patch效应绑定干预和读出，不认证低分head在任意任务都可安全替换，权重搬迁也不保持原函数；norm/scale、位置处理与KV扩展同时改变，不能只归因“发现关键头”。减少full头在高压缩比下损失复杂检索/推理，部分无norm或其他布局在个别任务更好，最终general均分也仍低于原base；显式KV与固定state共同驻留，head比例不等真实cache或吞吐比例。Patch校准、teacher/三阶段迁移、异构kernel及长短任务回归均付费，未披完整速度不由渐近计算自签加速。任务、head布局或净质量费用失配时，保每层较保守full预算、原固定hybrid或dense Attention，换checkpoint后重校准，不把retrieval小样本稳定当普遍能力证书。

迁移目标也可以只是full、固定局部窗口与identity三种Attention路径，而不转换成recurrent state。先逐层暂时移除Attention，测当前checkpoint在指定任务上的损失，再在保留full层数的预算下搜索组合；单层敏感度只是初始化，层间交互仍要靠完整candidate回验。随后冻结MLP等基座，只以Q/K/V/O适配参数联合学习token目标及保留full层的teacher Attention分布，可以修复部分能力，但不把被移除层恢复成精确读取。仍保留full层就不能称整个模型渐进线性，也不能把SWA层固定窗口当全模型KV上界。[受限Qwen3-4B对照](https://arxiv.org/html/2604.22050v1)主预算40M tokens、10M只是消融工作点，部分质量仍下降；单A10、固定1024输入/输出的平均TTFT与并发吞吐不授长程任务或尾延迟保证。搜索、healing、异构状态与kernel都计费，任务/长度漂移或净收益不足时，应重做校准或回到原dense与已验固定hybrid，而不是沿用旧层排名直接替换。<!-- source-family:SF-2026-ARXIV-2604-22050 -->

固定 hybrid 布局把校准结果写进单一 checkpoint，便于编译、缓存共享与容量规划；当工作负载在长程精确检索与低成本延续之间变化时，另一条分支是在训练时让**同一模型资产**覆盖多个已指定的 layer mixer 布局，并分别验收它们。这样选择的不再只是部署参数，而是某个已训练、已验证的 placement：共享参数可以复用，各布局的 Attention KV、局部窗口与递归状态却不能混作同一份历史。模型 revision、placement、状态形状、训练覆盖和质量切片必须共同定义可发布的工作点；第49章只接收相应的执行计划，不替模型层证明某布局可靠。<!-- source-family:SF-2026-ARXIV-2604-19877 -->

多布局训练节省为每个工作点重新训练完整模型的代价，却扩大训练搜索、权重驻留、图捕获和验收矩阵。它不意味着请求可以无成本地逐条换布局：已公开实现按单个 preset 服务，切换需要迁移 mixer 权重并重捕执行图；同实例逐请求路由仍是未完成的方向，异构请求还会破坏同布局 batching。质量退步、长距回取失败或运行时容量不足时，应退回已验收的固定 hybrid/full-Attention 布局。作者的质量测试与吞吐测试使用不同执行模式，不能拼成同一生产 SLO 的 Pareto 保证。

混合还可以沿同一序列切换mixer，而不先换一整套layer placement。同一block共享K/V投影、保留mixer-specific Q，用当前选择的Attention或recurrent mixer产生输出；要让下一位置仍可任选，两份历史都必须持续更新：Attention保存完整KV，linear path推进自己的state，未被选中不等于没有计算。[Oryx的受限设计](https://arxiv.org/html/2605.28769v1#S3)用chunk-level mixed-mode训练建立这份切换资格；只在整序列选单一mixer的训练虽有相近PPL，切换方向仍可能严重退化。共享参数因而不是双state可互换，更不能从线性prefill直接宣称已摆脱完整KV。

这种sequence-axis选择与前面的固定hybrid、多preset模型并存：当前chunk assignment是静态配置，不是已学到逐token动态router；未来用作speculative draft只是提议。参数及token数匹配的125M–1.4B、100B-token/2K对照仍用了不同学习率，检索兼容随切换方向和任务变化，不能授任意长度或完整系统SLO。双state驻留、linear全程推进、chunk训练和切换验收都计费，长历史仍由KV占主要容量；不能只算被选mixer的输出费用。表示、方向或预算不合适时，保留已验固定hybrid、单preset或纯Attention/linear工作点，而不把共享投影当成免费无损切换。<!-- source-family:SF-2026-ARXIV-2605-28769 -->

### Cross-layer Routing 必须先对齐 Receiver 的表示基底

决定哪些层保留精确访问之后，还可以调整层与层之间怎样交换状态。这是与层比例并存的连接选择，不意味着采用 hybrid 就必须跨层共享；首先要满足的是接收方的表示约定。

跨层复用 recurrent state 能缩短信息路径，但“发送方的 update signal”不一定是“接收方可消费的 state”。尤其
delta/write-error 绑定当前层的 key、value 与 residual basis，直接传给另一层会把不同坐标系误当成同一语义。
更稳妥的分支只路由已经对齐的 value/hidden stream，或先经过初始近似恒等、可逐步学习的 projection：

```text
source-layer state / value stream
→ explicit basis-alignment projection
→ gated cross-layer route
→ receiver-owned recurrent update
```

Projection、route topology 与 gate 都进入 checkpoint identity；额外路径可能放大梯度、形成层间 shortcut 或破坏
kernel 规整性。实验比较还必须固定 optimizer、learning rate、训练 token 与 pure/hybrid stack，不能把训练 recipe
差异归因于 routing。表示基底天然共享或额外路径收益不足时，逐层独立 state 仍是更简单的基线。

[第19章的 depth-wise KV sharing](./19-kv-cache.md#depth-wise-kv-sharing-是-model-contract不是-runtime-eviction)已定义共享映射属于模型合同；这里进一步检查接收层能否消费该表示。同样的约束延伸到跨层 KV mixing：被复用的 K/V 不是“同一 token 的通用缓存”，而是由 source layer、projection、position、precision 与 receiver contract 共同定义的派生状态。若 runtime 只按 token prefix 命中，可能把旧 mixing topology 下的 cache 交给新模型路径。cache key 应绑定跨层连接与投影 revision；配置变化时失效重算。复用能缩短状态路径，却用更复杂的身份、训练耦合和失效规则换取收益。<!-- semantic-body-binding:SF-2026-ARXIV-2608-18486 -->

跨层都需要历史，不等于每层都必须维护独立的可写memory。若已验证若干层保存的内容近似、但坐标框架不同，可以让一个指定层写共享recurrent state，其余层通过各自学习的read-map消费，再与本层滑窗读取组合。[一条受限混合分支](https://arxiv.org/html/2611.04327v1#S3)将写入责任与多个读取接口分开；表示相似或置零后暂不降分，只能支持候选共享，不能直接把一层状态交给另一层当作无损替身。Writer顺序、可见前缀、层映射与重置边界仍属于同一状态身份。

训练与部署还可需要不同工作集：中间层memory有时帮助梯度传播，却在适配完成后才可移除，部署state较少不等训练也按同预算运行。局部output-matching loss下降可能伴完整质量崩塌，应同时验证语言目标、远距召回与原任务；有限两模型在更长上下文仍有反退。全部teacher transfer、训练state、写入/多reader与gate计算及独立长窗回归均付费，短窗不需额外memory、映射不稳或质量/净费用不足时，保原SWA、独立state或显式Attention历史，不由跨层相似签发通用无损共享。<!-- source-family:SF-2026-ARXIV-2611-04327 -->

#### Output gate 不等于跨时间的 Memory gate

跨层 routing 与前面的 memory transition 都可能用 gate 控制信息流，但不能因此与 gated softmax attention 混为同一机制。后者仍先计算标准 SDPA，再用当前 query 产生的 head-specific sigmoid gate 调节该 head output，可抽象为：

```text
h_i = sigmoid(x_i W_g) elementwise SDPA(Q_i, K_<=i, V_<=i)
```

这个 gate 决定“当前 query 要把多少 attention result 写回 residual stream”，并在作者实验中表现出 input-dependent sparsity、较少 attention sink 与更稳定的训练；它没有把历史改写成固定大小 state，也没有取消 dense SDPA 的 pair computation 或 KV Cache。两者的共同点是用输入相关乘法门控制信息流；区别是 Gated DeltaNet 的 gate 属于跨时间 memory transition，gated attention 的 gate 属于当前 token 的 softmax-attention output。前者适合把 sequence-length state 成本压到固定边界并接受 recall trade-off，后者适合保留 exact softmax access、用额外参数与非线性调节输出；需要两类记忆偏好时可以组成 hybrid，而不应仅凭名字互换。

### 共享全局历史与增加计算深度可以分别设计

重用参数不等于重用同一份历史状态。若把共享层栈执行多轮，每轮仍需按其 mixer 合同维护状态：线性 Attention 保存固定形状的递推摘要，按索引从全历史选位置的稀疏 Attention（如 DSA）可以只读少量位置，却仍保留随长度增长的完整 KV。选择循环次数时应同时核算重复计算、各轮 state/cache 与精确回读能力，不能仅用参数量或稀疏读取数说明容量成本。[受限循环模型研究](https://arxiv.org/html/2605.20670v1)进一步提示，mixers 的布局与循环步数必须共同验收，而不是先认定循环免费、再独立挑选 Attention。

多轮局部传播还要区分拓扑可达与实际影响：窗口路径能够经过更多跳到达远处，不代表旧信息在多次平均、残差捷径与压缩后仍可读。不能由拓扑直接给出有效影响界，须检验实际权重、残差、训练与召回；论文附录的固定影响范围代理已有反例，不能用来证明普遍衰减。同样，多次低秩更新只有在更新方向提供新自由度时才可能增加表达能力。循环会新增稳定性、状态身份与执行开销，有限模型的数值排序又有报告不一致，不能据此批准普遍能力/吞吐收益。远程精确回读、质量或净预算失配时，保留较少循环、完整历史或已验固定 hybrid；局部传播与全局访问的分工仍需单独设计。<!-- source-family:SF-2026-ARXIV-2605-20670 -->

Local/Global 分工还能改变**加深网络时要保存多少历史**。把整个 full-attention block 循环多次可重用参数，却让每轮都重新付出全局读取与逐层 KV；只缩小窗口又可能失去长程访问。一个条件化架构先让 local-window 或其他高效算子的 Self-Decoder 循环细化表示，再只生成一次全局 KV，由后续 Cross-Decoder 各层共同读取。增加循环次数主要扩大 local compute 与窗口状态，而不使全局 KV 按循环次数再复制；这把“更多计算深度”与“更多完整历史副本”部分解耦。

它不是免费的深度：local state、循环 FLOPs、训练稳定性和一次性全局 KV 的表示瓶颈仍要计入，Cross-Decoder 共享同一历史也限制逐层重写 KV 的自由。短 Context、无需额外循环、或各层确实需要不同全局表示时，普通 Transformer、固定 YOCO 或不循环的 hybrid 仍合理。[受限 YOCO-U 实验](https://arxiv.org/html/2604.01220v1)只支持作者架构、模型与披露的训练/服务配置，不能把较低 KV 直接外推为生产吞吐或 SLO 胜出。模型层在此决定状态形状；第 45 章再管理其物理驻留和身份。<!-- source-family:SF-2026-ARXIV-2604-01220 -->

各层也不必共享一份已经成形的全局 KV，可以共享一份能按需重建它们的历史表示。[GoldFinch 的受限分支](https://arxiv.org/html/2407.12077v1#S3.SS2)用前段递推层为每个位置生成窄 key code；持久历史只保存该 code 与 token ID。读取时，原 token embedding 与 code 共同生成共享的 proto-key，各 Attention 层再用自己的变换从 proto-key 生成 K、从原 embedding 生成 V。它不是从普通 checkpoint 的逐层 K/V 无损压缩，也不是固定大小递推状态：每个历史位置仍有一份记录。对该模型，固定 `G` 个全局 Attention 层时，只需让最后 `2G−1` 个 prompt token 走全模型以建立相邻时间步所需状态，故 Prefill 总量随长度 `T` 线性增长；每步 Decode 仍要扫描长度约为 `T` 的历史，并支付解码表示、临时缓冲与 Attention 成本。作者的小模型 PG19 对照中，不带位置编码的版本超训练长度后损失上升；窄历史适配、长程质量或完整 Decode 费用不合时，保留共享的成形 KV 或已验逐层 KV，不把持久字节节省当成吞吐保证。<!-- source-family:SF-2024-ARXIV-2407-12077 -->

共享全局KV之外，还可以让部分接收层只读指定源层的compact memory readout，再由当前hidden产生的学习投影与门控融合；其他接收层仍保留全局历史访问。[受限decoder-hybrid-decoder分支](https://arxiv.org/html/2507.06607v1#S2)因此区分固定大小summary与精确history lookup，不把两者当同一种可互换缓存。Readout不是任意内部recurrent state，源层、normalization、projection与接收布局须随checkpoint绑定；被替换层的常数向量消费也不消除剩余attention的序列成本。有限对照中，短任务均分较好仍可伴长程回取变差，改门与norm的联合效果不证明单一最佳配方。状态读写、额外门/投影、训练搜索及全局KV仍计费；压缩来源失配、长程质量回归或实现不规整时，保普通cross-attention、已验固定hybrid和逐层状态，不把随机权重速度与另一路质量结果拼成生产SLO。
<!-- source-family:SF-2025-ARXIV-2507-06607 -->

另一种递归不重复执行整段网络，而发生在同一层的时间轴：过去位置的持久 KV 由该层输出派生；当前位置先以层输入形成临时 KV，计算完输出后才提交未来可读的持久 KV，避免当前 token 在同一步读取自己的循环结果。这给同层历史增加了有效计算路径，却仍为每个历史 token 保存状态，不能当作固定容量的 recurrent summary；训练时同层位置间的依赖和服务时的逐 token 提交也必须按同一状态契约验收。<!-- source-family:SF-2026-ARXIV-2604-21215 -->

这一路线用时间依赖、临时与持久两种 KV 的身份和额外计算换表示能力，和 YOCO-U 的跨层共享并不互相替代。公开受限实验不能证明通用质量或推理 SLO 胜出；顺序依赖与全长 KV 不划算时，普通 Attention、跨层共享或前面的固定状态/稀疏分支仍更合理。模型层定义何时写入、写的是什么，第45章再负责物理驻留与失败恢复。

### 共享结构的取舍还取决于目标任务与恢复预算

共享全局 KV 在显存受限时合理，但是否保留它，不能只由预训练 loss 决定。不同层读同一表示与每层独立生产 K/V，可能得到相近的语言建模损失，却保留不同的后续适配空间。因而架构筛选除了核缓存大小，还要在目标 midtraining、SFT 与 Agent 任务上比较；相同训练 token 预算也不等相同 FLOPs 或完整训练费用。[一组大模型架构对照](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/resolve/af26e7869af601441d5cdf75a1272469ddc3d059/assets/technical_report.pdf)在相近 PPL 下观察到不同的 agentic 表现，知识型评价却没有同样差距；这支持任务条件化的架构判断，不证明所有 sliding window 或跨层共享都不合适。

如果目标任务暴露了共享瓶颈，可以放开窗口，并让原先只消费其他层 KV 的层重新成为独立 producer。后一步需要补入 K/V 权重，例如从最近的已有 producer 初始化，再支付继续训练与目标任务回归的费用；仅改读取配置不能恢复尚未学会的表示。上述受限实验中，小规模模型经过完整恢复训练后可以移除更多共享；大规模模型没有相同的恢复预算，只做手术与 midtraining 时反而以保留 YOCO 更好，最终去掉窗口和部分跨层复用，却保留原 global 层的部分共享。因此应共同选择“要改变哪些连接”和“有多少预算修复它们”，而不是把小规模可恢复当作全规模应彻底取消共享的结论。需要回退时保留原 checkpoint 与已验共享拓扑；新增 KV、训练、初始化扰动和任务回归均须计费。下面的 dense→hybrid 转换是另一方向的分支，并非同一条必然替代路线。<!-- source-family:SF-2026-MISTRAL-LARGE4-TECHNICAL-REPORT -->

### 从 Dense Checkpoint 迁移到 Hybrid State Model

从头训练 hybrid attention/RNN 最容易保持架构一致性，却放弃已有 dense checkpoint 的能力资产。受控迁移
可以逐层测量 hidden-state reconstruction error，先替换最可转换的层、保留少量 attention，再通过
distillation 与 long-context continued training 修复：

```text
dense attention checkpoint
→ layer-wise conversion probe
→ retain hard-to-replace attention layers
→ distill converted recurrent layers
→ long-context calibration
```

这条路线获得更小的长期 state，却新增 layer-selection、teacher distribution、GQA/MHA layout、gate、
position rule 和 kernel identity；单层 MSE 也不保证端到端行为保持。原生 dense attention 在精确回读、
迁移数据不足或 runtime kernel 不成熟时继续成立。单 GPU NIAH/吞吐结果只能支持作者转换 recipe，不能证明
任意 Transformer 都可低成本变成 hybrid model。

替换整个 mixer 时，任务 logits 太晚才暴露哪一层丢失信息。可以先在相同的 teacher 层输入上，让受结构约束的 SSM mixing matrix 近似 Attention 权重，再拟合整块输出；复制兼容的 embedding、MLP、norm 和输出头后，最后用 teacher 的输出分布修正层间误差。[Phi-1.5 到 Phi-Mamba 的受限消融](https://arxiv.org/html/2408.10189v1#S4)显示，早期矩阵拟合可改善后续块对齐，即使后续训练又拉大矩阵距离。接近的是所测输入与目标，不是原函数等价。矩阵物化、teacher 中间量和 logits、阶段训练及长短任务复验均付费；只有黑盒答复而缺 teacher 内部量时，不能直接采用这条路径。若精确回读退步或净成本超出预算，保留原 Attention 或更保守的 hybrid。<!-- source-family:SF-2024-ARXIV-2408-10189 -->

选层还可以先付一份短恢复预算，再问“替换后能否恢复”，而不把未经训练的移除损失当作固定重要度。[Apriel-H1的受限转换分支](https://arxiv.org/html/2511.02651v1#S3)先以整层移除后的任务损失筛起点，随后在当前hybrid上分别替换候选mixer、短暂蒸馏，再按恢复后的loss选择下一批；这两种probe的移除对象、评价目标与训练支持不同，不能混成同一真实层排名。完成一轮结构适配后，其余层的输入与互补关系已变，应重新测候选可恢复性，并绑定当前checkpoint、候选模块、恢复数据/步数、teacher及评价人口；较低短期loss不证明完整生成与长程回读已保持。复制Q/K/V/O只给初始化，后续全模型恢复、额外SFT与权重合并也须分别验收，不能全归选层策略。每候选试训、teacher前向、逐阶段恢复和完整长短任务回归都计费；单输入长输出的decode峰值不能替Prefill、真实batch与全部转换成本。排名不稳、精确回读或净质量预算不合时，保留更多Attention、原dense checkpoint或已验固定hybrid，不由一次低移除分数或较少显式层批准任意模型低成本转换与服务净速。

同样复制 teacher 的 Q/K/V/O，也不等于新 recurrent block 已继承原来的记忆动力学：decay 决定保留时标，write gate 决定写入强度，output gate 又决定这份状态怎样进入 residual。[受限 GDN 转换分支](https://arxiv.org/html/2606.16429v1#S3)先由 teacher 的注意距离、entropy 与输出幅值给这些量提供初始化，再在相同 hidden input 上短暂对齐层输出；这些统计只是特定参数化下的启发，不是 softmax 与递推的精确等价。单做统计初始化仍可能质量很差，局部拟合之后也须全模型恢复；短任务或 PPL 接近 teacher 时，长上下文回读仍可明显落后。校准人口、保留 attention 布局、所有 gate 与恢复 schedule 应共同绑定，并支付 teacher 统计、局部训练和后续长短任务回归；少用 Stage-2 tokens 不等完整墙钟或转换成本同比下降。状态时标、校准支持或质量不合时，保留更多 attention、原 dense checkpoint 或更多恢复训练，不由较好的起点批准完整能力与固定内存保证。

<!-- source-family:SF-2026-ARXIV-2606-16429 -->

迁移也可能反向增加显式历史，而不把整个hybrid换成纯Transformer：保留SSM层，只将原局部Attention支路的窗口扩大到目标context，再以位置规则与continued pretraining适配，使该支路能够回读更远的原位置。[PLaMo2的受限检验](https://arxiv.org/html/2509.04897v1)同时改变窗口、RoPE与训练数据，并按回读和一般生成指标选checkpoint；它支持这条有代价的替代分支，不证明只改mask就恢复能力，也不把Passkey与Phonebook的差异升成所有SSM的检索不可能性。扩窗后该支路不再享有固定窗口成本，runtime仍须分别维护Mamba state与显式KV，chunked prefill和量化兼容也要各验。Parent训练、CPT、checkpoint选择、增加的KV及完整长短任务回归全部计费；精确回读、一般能力或净预算不合格时，保留原hybrid、独立检索或原dense模型，不用少量检索成功签发全部历史无损可寻址。
<!-- source-family:SF-2025-ARXIV-2509-04897 -->

迁移也可以不按整层决定留下 attention：同一 head 并行维护局部精确窗口与固定大小的矩阵 recurrent state，再用 data-dependent output gate 混合两者。局部窗口保留近期寻址，递归路径累积更长历史；受限构造复用原 Q/K/V，采用 512-token sliding window 与 4 个 sink tokens 配合 mLSTM，但不是原 full attention 的精确等价。每个 head 的 gate、窗口/sink policy 和两类 state 共同定义模型身份，不能仅以固定递归状态声称所有历史都能被精确回读。<!-- source-family:SF-2026-ARXIV-2603-15590 -->

这类迁移先冻结原 embedding/MLP、用输出 MSE 拟合新增组件，再以真实 token CE 与预计算 teacher 分布的 KL 共同适配全参数；拟合接口与能力恢复分开验收。它增加双路径计算、distillation 数据和训练费用，有限 benchmark 的 tolerance recovery 不保证所有行为保持，长检索和 STEM 仍有反侧。可选的同 seed 专家权重合并仍接受第28章的共同 base、独立 holdout 与更新兼容责任，不等同推理 ensemble。编译/static-cache 的单 H100 微测也不授生产服务 SLO；迁移质量、状态接口或净成本失配时，原 dense checkpoint、逐层保留 attention 和原生 hybrid 继续成立。<!-- source-family:SF-2026-ARXIV-2603-15590 -->

层内双路径不一定要为递归另加可训练的 gate projection。[Liger v1](https://arxiv.org/html/2503.01496v1#S3)继续用预训练 `W_K` 产生 key，并在其输出上做无参数聚合和相应门控变换，让同一权重也为递归状态的保留/衰减提供信号；不是把 K 从注意力路径移除，也不保证转换后的函数与原 softmax 等价。后续仍用 LoRA 恢复任务质量。混合块部署要同时维护固定窗口的 KV 和递归状态；若模型另保留全注意力层，不能从混合块推出全模型固定状态。门控、短窗口或长程回读的回归不合格时，保留显式 attention 或原 checkpoint，而不是把低迁移预算当作无损保证。<!-- source-family:SF-2025-ARXIV-2503-01496 -->

既有checkpoint迁移为linear/MLA混合时，还可能先修改normalisation与位置接口：按校准集统计将QK归一化近似吸收到projection，将RoPE作用维与其余维分开，再只warmup结构变更部分，最后续训全模型。[受限迁移配方](https://arxiv.org/html/2606.15079v1#S2.SS1.SSS3)在这里省的是重建已有模型的起点，不是保持每个输入的原函数；用固定平均尺度替逐输入RMS与保留动态标量的代数路径不同，转换后PPL上升本来就需恢复。新增gate、投影布局、Norm处理、位置子空间与解锁阶段应随artifact保存，原公开mask口径未闭处不能自行补成可执行步骤。校准、分阶段训练、后续长短context能力与kernel回归全部付费，少量线性层或更低KV不能保证全任务无损；质量、数值或净预算不合时，保显式Norm、原dense/较保守hybrid与已验checkpoint，不由阶段loss恢复签发等价转换。

<!-- source-family:SF-2026-ARXIV-2606-15079 -->

### 可映射的中间算子可以成为完整替换的迁移桥

若目标是完全替换attention，而不是保留难转层，可以先拟合normalized linear feature算子，再把phi(K)/phi(Q)、V、恒等初始状态转移和normalization state映射到SSM，最后受控解锁conv/gate等动力学并以真实token CE适配。函数匹配发生在中间linear operator上，不是原softmax的精确等价，也不是仍保留原attention block的hybrid。迁移artifact需分开算子匹配、初始化和后续学习；input/output embeddings保持冻结，不应把其余模型finetune写成“所有参数解锁”。

这个桥增加中间拟合、扩展state、kernel适配和能力回归成本，少distillation tokens不证明更低wall-clock。`arXiv:2604.14191v1` 的Attention to Mamba受测Pythia1B/10B OWT tokens、8A100/BF16中，state扩到2048造成scan serialization，作者约12d9h、训练时间大于8×；Lambada32.31低于42.07、BoolQ55.20低于60.82，不能保证全面保留能力或部署长检索质量。函数/能力/执行成本任一验收失败时，原dense checkpoint、保留attention的hybrid与更多迁移数据仍是合理共存路径；替换架构并不替代独立任务评价。

<!-- source-family:SF-2026-ARXIV-2604-14191 -->

### State continuity：历史可访问与计算连续性不是同一问题

RAG、摘要和外部 memory 让已经离开 working context 的历史仍可被重新访问。这条路线合理，
因为原始文档可以保留 provenance、权限与删除语义，系统也能按当前问题选择证据；但每次检索
都要重新判断“过去的什么与现在有关”，无法天然携带模型在连续交互中逐步形成的内部计算
状态。递归模型的固定状态恰好反过来：它可以低成本地延续计算，却是有损压缩，通常不能逐
token 精确回读。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-09867:start -->
不断追加显式 token history 最透明，也最容易回放；当在线适应使历史无界增长并重复重算时，可以把一部分跨 step 的算法状态压入 continuous latent context。理论构造表明，Transformer 在受控条件下可以用这种紧凑状态实现 multiplicative-weights 或 tabular Q-learning 式更新；这说明 latent state 能承担计算连续性，不等于模型会自然学到该算法，更不等于它拥有事实真值。内部 state 只拥有计算 proposal，外部 evidence 仍拥有 provenance、权限和可删除的事实 authority。

紧凑状态用固定计算边界换来 state drift、不可解释性和恢复困难；训练分布改变时，旧状态还可能把错误持续带入后续步骤。现有证据限构造性理论与小规模实验，不证明 frontier model、长时间在线学习或生产 SLO 下的稳定收益。需要逐项追溯、强审计或状态校准不足时，应回退显式 history、RAG 或平台管理的可审计 Memory。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-09867:end -->

LiveMem 是这一边界的实验性案例。它在 bounded full-Attention KV window 之外增加固定大小的
recurrent state，并在训练和推理中主动执行 context turnover：一旦旧 KV 被释放，后续预测仍
必须依赖持续更新的 side state。这里真正新增的抽象不是“无限保存历史”，而是让两种状态拥有
不同生命周期：active KV 服务当前精确寻址，latent state 在 working context 淘汰后继续承载
有损的历史影响。训练也必须真实移除旧证据，否则模型可以绕过 memory path，离线存在的状态
并不等于它成为 load-bearing state。

这会把模型机制直接带入 Serving contract。Runtime 除了管理 sink 与 active KV pages，还要为
每条 stream 分配、更新、隔离和释放 recurrent state；Prefill chunk 边界、失败重试、迁移、
model revision 与 session reset 都必须与该状态一致。若请求结束后没有释放或跨租户错误复用，
它不只是 cache miss，而会成为状态泄漏或语义污染。固定容量也没有消除 position horizon，
作者在单一模型族和受限 benchmark 上的结果不能证明 arbitrary-token recall 或真正无界推理。

侧状态的 recurrent core 也可以固定随机，只训练它接回主干的 readout 与小量适配参数；每次 forward 写入后，后续 pass 再通过 additive bias 或可寻址的 KV prefix 读取，这两条消费路径并不等价。一个[受限 reservoir 对照](https://arxiv.org/html/2606.15678v1#S4)在擦掉显式 context 后分开比较 carry 与 reset，才检查状态是否实际承载跨 pass 信息；保存了 tensor 或保持沉默，都不证明它已形成可用记忆或持续推理。固定 core 仍有训练、更新、回读和状态驻留费用，独立 session 的 reset/隔离与模型版本必须一起绑定。小模型中容量、量化与学习率会改变成败，按所有 tick 平均还会被大量 silent steps 美化，须另验真正 emit 时的正确率和误触发。读路、任务指标或状态支持失配时，清空或隔离旧状态，保留显式 KV、已验 recurrent memory 与可追溯外部证据，不从一次 wipe/reset 差额签发长期稳定、agency 或现成 serving backend 兼容。

<!-- source-family:SF-2026-ARXIV-2606-15678 -->

还存在不淘汰历史的派生状态分支：让轻量 consolidator 直接读取 backbone 已有的完整 KV，生成少量 latent embeddings，再经 backbone 把它们转换为追加的 KV，供后续生成读取。它避免为历史另建一套完整 encoder cache，但原历史仍在，追加状态也占用位置、容量与执行预算；因此不能把“复用已有 cache”解释成固定内存或压缩后释放历史。该派生状态应绑定源 KV、模型与 consolidator 版本及触发规则，不能跨会话随意复用。冻结 backbone 参数也不意味着训练时无需经过其计算图：若梯度要穿过 backbone 更新 consolidator，前向与反向执行成本仍存在。

这条分支依赖模型学会使用追加表示，而不只是保存了一个 tensor。用 attention entropy 触发整理时，sink masking、归一化与阈值都需校准；熵下降不是事实正确或“知道自己不知道”的证明。新增 latent 可能放大错误历史，整理过频又会抵消收益，必须同时检查任务质量、原历史与追加状态的总预算。短生成、精确引用、触发不稳或收益无法覆盖执行成本时，继续使用普通 KV 与外部可追溯证据；真正需要淘汰旧历史时，则仍须采用并验证前述有实际 context turnover 的路线。
<!-- source-family:SF-2026-ARXIV-2601-05505 -->

因此长期设计更接近分层而不是替代：

```text
bounded KV                     : 当前窗口内的精确 token addressing
external retrieval / archive   : 可追踪、可删除的历史证据
latent recurrent state         : 有损但持续的计算状态
```

短会话、精确引用或强审计任务仍应优先使用 KV 与外部证据；长期交互且历史影响难以预先检索时，
latent continuity 才可能补足缺口。

### 在固定状态与完整历史之间选择保存粒度

固定 recurrent state 与完整增长 KV 之间还存在可增长的 compressed checkpoint 分支：模型每隔若干步把历史
压成一个 memory slot，保留少量 slots 供后续 recurrent update 读取。更细 checkpoint 提高局部恢复能力，却让
memory size、lookup 和 write cost 随历史增长；更粗 checkpoint 接近固定状态，成本低但信息损失更集中。
这不是“既常数内存又精确回读”，而是把容量旋钮从 token 粒度移动到 checkpoint 粒度。Memory Caching 的实验
支持该中间分支，但没有 production kernel、迁移、租户隔离和端到端 SLO 证据。

保存边界也可以借句末标点形成，而不只按固定token间隔：在每个边界插入少量learned gist tokens，让它们读取本句原文与此前gists，后续序列再消费这条压缩轨道。[Sentence-Anchored Gist的受限分支](https://arxiv.org/html/2511.08128v1#S3)通过新增词表/输出头和继续训练学习这份接口，不是把普通句号自动变成无损语义摘要。每句固定gist数不等固定压缩率；极长句或无标点输入仍可能保留很大的原文工作集，短句密集时gist条数甚至可能超过原token数。边界、mask可见性、特殊token及模型版本须一起保存，标点切分并不是可靠的语义或标签oracle。

质量也须分别测原token、跨压缩边界的预测和实际生成任务：新增gist容易预测，可以降低混合序列的PPL，却没有提高原文字质量；标签落在边界哪侧也可能大幅改变ICL读数。原有限模型的短任务、召回与长QA均有反退，不支持任意上下文近无损；完整mask物化又可能使长窗内存不可承受，较少可见历史不等已有专用kernel或净时延收益。全部继续训练、gist生成/驻留、mask与长短任务回归都计费；边界、原token质量或实际执行预算失配时，保较少压缩、原显式KV/固定窗口及可追溯外部材料，不由更低混合PPL、固定每句slot数或一个平均分批准无限记忆与服务加速。

<!-- source-family:SF-2025-ARXIV-2511-08128 -->

压缩slot还可以直接由后续任务的RL目标训练，而不是先生成一份被当作事实的文本摘要：将交互历史分段，只让当前segment读取此前summary tokens与本段观测，使后续reward的梯度经过summary通路。这里保存的是当前policy可用的有损计算状态；policy参数更新后，应重算summary及其KV，不能把旧权重生成的压缩状态无条件接给新policy。截断跨段反传能减少训练成本，却改变长期credit能到达的位置；累积summary仍增长，更多summary也不必更好。有限环境中的跨episode收益不证明新语义类别、任意长度稳定或精确回读，streaming位置偏移亦须另验。分段/可见性、policy版本、重算和梯度截断应一起保存，全部RL交互、summary重建与回归计费；任务、长度或状态兼容不合时，保较短已验分段、显式KV与可追溯外部历史，不把可训练压缩称为无限记忆。[RL压缩记忆的受限机制](https://arxiv.org/html/2510.19732v1#S3)。
<!-- source-family:SF-2025-ARXIV-2510-19732 -->

状态条数若还要固定，就必须说明边界怎样形成、容量满后丢掉什么，而不能只缩短checkpoint间隔。一条[受限动态state分支](https://arxiv.org/html/2606.10650v1#S3)用信息变化proxy提出继续当前summary或新开一份，满额时只在时间相邻的states中选择低score/count对合并，并共同保存summary、token计数、累计score与顺序，再由受训query读权消费。给定K约束的是条数，不是任意细节可恢复；误merge不可逆，proxy或heterogeneity上界都不认证语义保真与真实误差最小。训练softgate与推理hardboundary需共同验收，原算法/公式未闭部分不拼成通用执行recipe；更多state或更激进阈值也有质量反退。边界评分、相邻搜索/搬移、读权、全部训练与回归均付费，单步decode效率不是完整长生成SLO；状态语义、质量或净费用不合时，保留固定边界、单state、显式历史或原hybrid，不由动态分段批准无限记忆与普遍更优。<!-- source-family:SF-2026-ARXIV-2606-10650 -->

保存粒度还可由递推访问图决定，而不只按固定间隔生成摘要。一条[受限 token-mixing 分支](https://arxiv.org/html/2605.31367v1)在给定依赖输入的系数后写成 `Y=AX+BY`：下三角 A 读取输入，严格下三角 B 传播先前输出；这是因果线性求解，不等整层对输入是固定线性函数。拉开 lag 可缩短信息路径和每步访问数，却仍可能让任意旧位置在未来重新被读，故稀疏访问本身不减少全部历史驻留；限制后续只从已保留集合更新候选，才以改变访问图换较小 cache。短路径/低 congestion 不保证模型学会正确传递，受限语言实验的 cache-efficient 分支仍有质量损失，公开 native solve 又是二次实现而非理论稀疏加速。系数、缓存资格、数值conditioning、训练与专用求解都付费；关联遗漏、质量或实际执行不合时保留完整可寻址历史、原 recurrent/hybrid 与成熟 kernel，不由复杂度阶数签发同质量净提速。<!-- source-family:SF-2026-ARXIV-2605-31367 -->

另一条分支把远期 KV 压缩为 memory bank，只让近期 working KV 保持高分辨率。它延长可访问 horizon，
却丢失逐 token provenance，并新增 compressed-state schema、gate、refresh 与 model/session identity。外部
RAG 仍适合需要 ACL、删除和精确引用的 evidence；full scan/full KV 在错误代价高、证据必须完备时继续成立。

保留的也可以是可寻址的“旧context→已观察successor token”记录，而非summary或全部KV：先用causal token hash提出有限候选，再用连续key/query与recency评分形成successor分布，同local parametric LM由受训gate混合，空bucket回原local路径。[PCAF的受限分支](https://arxiv.org/html/2606.10435v1#S3)把address与value resolution分开，却不从hash命中推出语义相似或事实正确；每个预测位置只能读successor已在其prefix出现的记录，整序列teacher forcing也须保这份可见性。每bucket最多K会丢记录，重复/碰撞可损召回，候选数有界不等全部feature、建表或full-AR运行成本恒定。更多K/semantic容量能改善局部PPL却付吞吐，best validation与next-token诊断也不替完整生成质量。路由/保留规则、key/gate、记录位置与snapshot共同保存，建表、驻留、评分和训练回归均计费；碰撞、长程关系或净质量—费用不合时，保留localLM、较大候选、显式历史/原hybrid与外部取证，不由稀疏读取批准无限记忆、无泄漏kernel或通用加速。<!-- source-family:SF-2026-ARXIV-2606-10435 -->

## 外部工作集：先选择材料，再决定怎样与 Context 交互

内部状态的每种压缩都要承担未来查询可能需要已丢细节的风险。若原始材料可以留在模型之外，就可以把问题改写为“这一次应取回什么”；这不会取消检索错误，只是让历史保存与模型计算不再共享同一容量边界。

固定状态的限制还取决于什么时候能再次读取外部材料。若一次工具调用后便只能依赖有限内部状态生成完整答案，增加思考长度并不自动恢复已丢的信息；持续的读、写和指针移动则让增长的工作状态留在模型之外。[受限SSM构造](https://arxiv.org/html/2510.14826v1#S2)以有限状态、有效输出支持随任务复杂度增长为前提，区分了这两种交互合同；正面构造还要求合适的memory oracle与覆盖任务转换规则的训练轨迹，不是任意工具接上后SGD就保证无限泛化。合成算术与代码依赖修复支持这种系统边界的选择，却不证明开放代码任务普遍优于Transformer。外存容量、读写调用、训练轨迹与失败恢复仍计入总预算；外部证据不可靠或无法持续交互时，保留显式上下文、可验证检索或更大状态，而不把固定模型内存称为固定系统成本。

<!-- source-family:SF-2025-ARXIV-2510-14826 -->

RAG、检索、摘要和 memory compression 先选择或压缩信息，再把较小 working set 放入 context。

它们减少模型内部 `T`，却引入另一组失败模式：

- Retrieval recall 不足。
- Chunk 切分破坏语义。
- Ranking 选择错误证据。
- 摘要丢失细节。
- Index freshness 与权限不一致。

Long Context 回答“窗口内能处理多少”，Retrieval 回答“有限窗口该放什么”。二者可以互补，不能简单写成高配版与低配版。

外部状态也不必只保存原文 chunk。另一条受限分支先抽取事实，再把与特定层和模型版本绑定的 residual vector 存入外部库，查询时只重建命中的表示。它把 raw-context archive 压成可选择的派生状态，可能越过单次上下文窗口，却新增 extraction、routing、anchor、模型兼容和组合推理失败；activation vector 不是事实 owner，更不能替代原文证据。需要精确引用、多事实关系或跨模型迁移时，应回退普通 RAG 与可追溯原文。

<!-- source-family:SF-2026-ARXIV-2609-12686 -->

示范压缩还可以保留“适合这个任务的内部state候选”，而不把整批demonstrations每次放回窗口：比较带/不带示范时各head的activation差，先提议敏感位置，再在每个位置把context增强状态聚成有限候选，训练选择这些候选的离散参数。[STV的受限多模态分支](https://arxiv.org/html/2511.08246v1)部署时用各位置选定的候选替换原activation，而不是加一个统一方向或自动找回被压掉的原始示范。差大不证明该位置有正因果效用，按head取边缘最优也不等于对所有head耦合后的任务目标求得joint最优。

冻结模型weights不等没有任务优化：候选选择仍可通过有标签的完整模型前向与REINFORCE训练，global selector亦不是每query的可靠动态路由。应共同绑定support示范、模型/层/head与token位置、bank/聚类和选择器、替换时机及标签切分；原main未闭的prefill/decode hook不能补成全token配方。全部成对context前向、状态提取/聚类、selector训练、bank驻留与新旧任务回归都付费，位置搜索更快不等完整流水线同幅降本。任务、hook支持或净质量失配时，保较少显式示范、已验单向量/不替换与可追溯原文，不由定长bank、无weight更新或较好短答分数批准无限ICL、无训练及通用迁移。

<!-- source-family:SF-2025-ARXIV-2511-08246 -->

Soft Context Compression 还需要把“压多少”与“怎样解码”分开。固定 ratio 最易实现、batch shape 稳定，
适合信息密度相近的输入；但稠密公式、稀疏日志和自然语言冗余度不同，同一 ratio 会让一部分样本浪费
budget、另一部分丢失关键状态。一种实验性分支先用 density predictor 提议离散 compression level，再由
compressor 生成少量 latent tokens，并绑定能消费这些 tokens 的 decoder/model revision：

```text
raw context + segment boundaries
→ density / budget proposal
→ discrete compression ratio
→ versioned latent working set
→ compatible decoder under a task EvalSpec
```

Density score 是 budget proposal，不是 evidence importance 的 ground truth。Summary-length proxy、短输入训练、
substring scorer 或相关性 ablation 都可能把“容易压缩”与“对任务不重要”混淆；latent tokens 还削弱逐字段
provenance、跨模型可移植性和精确删除。固定 ratio、typed retrieval 或 raw Context 在可审计性、未知 query、
decoder compatibility 与小 workload 中继续成立。Compression artifact 至少绑定 source digest、segment policy、
predictor/compressor/decoder revision、ratio、task slice 与回退入口。

### 从访问 Context 到搜索 Context-interaction Program

当原始 Context 可以保存在外部变量、REPL 或 sandbox 中时，模型不必把全部内容一次塞进窗口，而可以生成程序去 search、slice、aggregate，并在必要时调用子模型。它把“窗口容量”推进为“如何与 Context 交互”的 policy：结构化检索和可分解计算可能受益，但一次错误 query、过早停止或污染的中间状态也会让整条程序失败。

进一步并行生成多条 interaction programs 会提高 coverage，却把瓶颈移到 trajectory selection：

```text
external context + interaction environment
-> K candidate programs and mutable execution states
-> normalized answers / candidate groups
-> trajectory selector
-> accepted answer or abstention
```

Plurality、self-reported confidence、trace length 或其他同源 proxy 可以帮助排序，但不能成为 correctness proof。多数候选可能相关地犯同一个错误，短轨迹可能只是过早停止，自信也可能未校准。系统必须记录 candidate set、program/environment revision、execution state、selection rule、budget 与最终 acceptance evidence；并行 wall-clock 接近单轨迹也不等于总 calls、tokens 或 FLOPs 相同。

因此长期演进是 `capacity -> access/traversal policy -> candidate coverage -> selection -> acceptance`，而不是“递归比长窗口新”或“自反选择淘汰递归”。Direct prompting 在短任务和严格 SLO 下仍成立；typed retrieval 更便宜可审计；summary 适合容忍有损压缩的语义任务；recursive traversal 适合结构化 search/computation；存在确定规则时，独立 executable verifier 仍比同源 uncertainty proxy 更强。

### Mergeable Aggregation State 是 Token History 的有损替代

有些长历史任务并不需要以后逐字回读，而只要求持续维护集合、计数、分组或其他可组合统计。把每个中间值都重新
序列化进 prompt 最容易复用通用模型，却让 context 随历史增长，并把本可并行合并的操作退化成串行 token
处理。另一条路线让模型输出带显式 algebra 的 compact state，再由确定性执行层合并：

```text
history shard → model-derived aggregation state
multiple states → deterministic merge operator
merged state → query-specific finalization
```

这不是无损压缩。它用较小、可合并的状态换掉逐 token 历史记录和任意回读接口；正确性还依赖 state schema、
merge 是否满足重分组所需的结合律、是否允许重排（这才要求交换律）、数值范围和模型是否把输入正确映射到该 algebra。字符串拼接可以重新分组，却不能交换分片次序；可合并不等于可以任意重排。集合式 workload、分片并行且允许任务专用
operator 时，它可以位于完整 context 与外部数据库查询之间；需要原文引用、任意 lookup、删除或 ACL 时，保留 raw
history 与外部 authoritative store 仍然合理。模型只负责提出 aggregation state，执行器拥有 merge commit，评估则
必须同时检查局部 state、跨分片 merge 和最终答案，不能只看最终文本碰巧正确。

## 把模型状态交给执行层：长度收益仍须支付资源成本

前面的选择已经确定哪些历史可见、哪些信息被压缩、怎样写入和读取。执行层只能兑现这些语义，不能用分页、迁移或更多设备补回模型从未保留的信息；反过来，较少状态也不能替代通信、kernel 与并发验证。这里沿用[第19章的模型状态接口](./19-kv-cache.md#从模型状态到-runtime-对象)，只说明资源压力如何转移。

### 把序列计算分布到多设备

Ring Attention 将长序列 blocks 分布到多个 devices。每个 device 持有局部 Query block，K/V blocks 沿环传递，在 blockwise attention 中逐步完成全局交互，并尝试让通信与计算重叠。

它扩展单设备可承载长度，但没有让全局 Attention 免费：

- 需要更多设备。
- 引入跨设备 bandwidth 与 latency。
- 需要 block schedule、load balance 与容错。
- 训练与推理的适用方式可能不同。

它把单卡 memory 问题转化为分布式执行问题。

如果真正拖慢的是环上成批搬运 K/V，而不是长序列容量本身，可以交换哪一侧常驻。[TokenRing 的另一条分支](https://arxiv.org/html/2412.20501v1#S3)将 K/V 留在各自设备，让 Q 块经过各分片；分片计算局部归一化输出及 log-sum-exp，局部结果沿另一方向返回和合并。归并必须按同一 Q、位置与掩码规则结合局部统计，不能把已经分别归一化的输出直接相加。它没少算 Q–K 配对，只把通信转给 Q 与结果，并尝试重叠两个方向的传输与计算。

选择哪侧驻留要看 Q/KV 头比例、结果形状、链路与调度是否能重叠；把消息改成两路并不保证总字节或等待一定更低。原论文的受限 A10 测量说明了拓扑敏感性，不等任意多节点、训练反向或“无限”上下文的保证。K/V 移动可被现有环有效隐藏、Q 或结果更大，或链路难以并行时，固定本地 Q 的低缓冲 Ring 仍合理。
<!-- source-family:SF-2024-ARXIV-2412-20501 -->

设备既可以沿一个维度复用数据，也可以分到二维计算块。Ring 固定本地 Query，不断接收另一侧的 K/V，缓冲需求低；当跨设备等待成为瓶颈，可以把 Q×KV 的逻辑块分配成二维 tile，让每台设备缓存并复用多个 Q 和 K/V 块。[Mesh-Attention 的有限对照](https://arxiv.org/html/2512.20968v1#S3.SS2)仍计算同一掩码内的 Attention，需要归并跨 tile 的部分统计和输出，反向还须把梯度归回原属设备。因此 tile 节约的是数据搬运，不是减少应计算的 Q–K 配对。它用更高的单层临时峰值换通信；所测 256 GPU 配置的等待仍占大头，GQA 缩小 K/V 后，相对 Ring 的收益也减小。应按显存、实际链路和掩码负载选择 tile；峰值装不下或链路优势消失时，保留低缓冲的 Ring，而不是追逐一次 attention 微基准的倍率。 <!-- source-family:SF-2025-ARXIV-2512-20968 -->

### 减少或分层管理 KV Cache

模型架构可通过 GQA/MQA 减少 `H_kv`，KV quantization 减少 `b`，sliding window 限制保留长度。Runtime 还可以 offload 到 CPU memory 或其他层级。

Offload 用更大容量换取数据传输。若 cache 不能在使用前到达 GPU，Decode 会等待。

ShadowKV 是更具体的研究方案：利用 key cache 的低秩结构、value offload 与稀疏选择，按需重建/检索部分 KV pairs。它依赖模型、选择策略和硬件通路，不能泛化为所有 KV 分层方法的同义词。

#### 压缩表示必须与实际 Decode 路径兼容

缩小 KV 也可能依赖模型参数化本身，而不是把相同张量放到另一层存储。这里沿用[第15章的 head sharing 与 latent 表示](./15-multi-head-attention.md)，只检查它在长上下文下能否保持预期执行路径。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-16310:start -->
MLA 的 post-projection QK RMSNorm 可拆为可吸收到权重的静态部分与逐 token/group 动态标量，从而保留 latent-KV decode path。该变换减少额外状态，却要求数值等价、RoPE 与量化路径共同验证；不满足时继续显式执行 normalization。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-16310:end -->

## 生产评估不能只看最大长度

容量规划应使用真实 prompt/output 分布，并至少测量：

- `TTFT` 随 prompt length 的曲线。
- `TPOT` 随 active context 的曲线。
- 单请求 KV bytes 与可承载并发。
- Prefix reuse、offload 或分布式 Attention 的命中/通信。
- 不同位置和任务切片的 effective utilization。
- 超长请求对短请求 tail latency 的干扰。
- 每个成功任务的 token、GPU 与成本。

厂商或模型卡声明的最大长度只能作为兼容入口，不能代替这些证据。

### 相同 Token Length 仍可能承载不同 Information Load

只按 token 数量、关键信息位置与任务类型切片，在文本的信息密度近似时是合理的：序列越长，模型需要跨越的距离通常越大，Attention、KV 与端到端延迟也随之增长。但固定长度并没有固定推理难度。同样数量的 token 可以只是冗余叙述，也可以同时包含更多实体、关系与相互竞争的事实；后一种输入即使没有扩大窗口，也会让可可靠利用的 effective context 缩小。因此，`max context length` 不是单独的模型能力，`prompt length` 也不是足够的 workload identity。

生产评估需要把 lexical density 或可复现的内容结构作为 EvalSpec 的一个条件，与 token length、关键信息位置、任务、模型版本和解码策略一起冻结：先在长度与位置相同的样本上改变信息密度，再观察检索、组合推理和干扰错误如何变化。这样得到的是 density-conditioned quality/utilization curve，而不是一个脱离输入结构的“可用上下文长度”。调度器仍可用 token 数估算显存和计算，但发布判断不能把资源容量等同于认知利用率。

这条分层会增加数据构造、切片数量和统计成本，而且 lexical density 本身依赖 tokenizer、语言与度量方法；若密度变化同时改变了语义难度，相关性也不能被解释为单一因果。此时应回退到人工定义的任务/内容结构分层，并保留原有长度—位置切片作为共同基线。现有论文证据只说明其披露模型与 benchmark 中“同长度、不同密度”会改变有效上下文，不证明所有模型、语言、硬件、并发或生产 SLO 都遵循同一数值关系。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-06203 -->

长度还可能改变任务本身的证据方向：recall需找回已给事实，状态追踪需依次合成更新，而pattern学习要由多条观测估计当前instance的潜在规律。有限对象的state可由定长accumulator维护，却不能漏掉任一关键更新；在固定分布的pattern任务中，更多观测本应提供更多信息，实际长context仍可使模型退化。[受限长序列对照](https://arxiv.org/html/2610.25919v1#S3)显示recall接近饱和不代表另两类可用，但其禁用代码测的是native读取，不是完整Agent能力。比较还须冻结输入tokenizer、输出预算、chat/parser和总native窗口：长输入加thinking预算越界、缺final与API拒答剔除会改变人口，不能全归能力或后训练。数据构造、全部Prefill/Decode与增加思考预算均计费；状态组合或pattern质量不稳时，保留显式状态执行/统计工具、较短可靠窗口与原始可回放历史，不能由最大长度或单事实命中率批准长程决策。<!-- source-family:SF-2026-ARXIV-2610-25919 -->

### 长上下文能力是联合架构属性

短序列上的训练损失不能单独证明模型已经具备长上下文能力。归一化、位置规则、GQA/MQA 的共享方式、预训练实际见过的长度以及部署窗口共同决定长序列中的数值稳定性和检索路径。早期架构筛选可以用短序列指标缩小范围，但进入长上下文发布前仍需在目标长度、任务与 KV 配置上回归；失败时应保留较短窗口或更稠密注意力作为共存路径。
<!-- source-family: arxiv:2608.10296v1; semantic-body-binding: long-context-readiness-as-joint-architecture-property -->

架构对照还要说明参数是怎样初始化的。随机初始化后只用任务标签训练，能检查架构在有限监督下自带的归纳偏置；若部署会先自监督预训练，还要比较各架构在相同任务输入上能学到什么。[一组 LRA 对照](https://arxiv.org/html/2310.02980v1#S3.T2)先用各任务训练集的无标签输入做掩码预训练，再监督微调。表 2 的六任务均分中，rotary Transformer 同架构从 74.28 到 86.21，S4 原论文从零基线与自监督初始化行是 86.09 和 86.75；这改变了表中的差距，不是两架构在等算力下的排名。均分未含 PathX-256，Transformer 两行在那里均无对照结果，不能把接近的均分外推到任意窗口。架构选择应保留从零基线，并单列输入处理、预训练与调优、目标长度上的质量及实际部署预算；最长切片或费用不合格时，保留已验架构或较短窗口。<!-- source-family:SF-2023-ARXIV-2310-02980 -->

## 从机制演进到系统设计

从扩大可见窗口出发，位置外推、Prefill 二次复杂度、KV 容量和信息利用率会成为相互制约的压力；具体先触及哪一项，取决于模型、任务与执行资源。因而后续方案不是同一条速度排行榜，而是多条条件分支：稀疏 selector 减少读取，sliding/prefix policy 保留不同类型的历史，recurrent 或 parametric state 把跨段信息迁出显式 token window。

这些机制共同要求 context state 带有位置、可见性、预算、更新规则和 fallback identity。压缩状态或减少读取可能降低部分 memory/compute 成本，却会引入 selector drift、中间证据丢失、写入污染和训练—推理可见性不一致；总收益仍须扣除写入优化、额外状态与执行开销。需要完整回看、selector 未校准或状态语义变化时，应回退 dense context、检索或更大 KV；位置扩展本身不能证明模型真正利用了远距离证据。

## 本章在知识树中的位置

```text
Position Encoding
+ Self Attention [B,H,T,T]
+ KV Cache [L,B,H_kv,T,d_h]
-> Long Context constraints
-> model effectiveness + runtime capacity
-> Inference System / RAG / platform policy
```

本章是 Part II 的收束节点。它把第 13、14、15、19 章的机制放进同一个约束问题。第 27、28 章决定模型实际见过的长度和内容分布，第 36、40 章用 Context Parallel 扩展长序列训练；第 43、45、54～56 章再处理在线 Prefill、KV capacity、memory hierarchy 与 SLO。Part VII 的 RAG/Memory 则改变有效 working set，而不是自动扩大模型能力。

沿 Memory 横线，本章首先暴露 sequence length 对 activation 与 KV capacity 的联合压力；第 35、39 章分别处理训练状态的持久化与分片，第 45、47、52、54、55 章则处理在线 KV 的生命周期、placement、tiering、总预算与跨池移动。这是一组 memory-category 分支，不是一条状态格式的继承链。

至此 Part II 已回答“一个文本 token 如何变成答案”。进入训练之前，还需处理一个不能被文本主线顺带解决的边界：图像、视频、音频、environment state 与 action 如何获得带 time、modality 和 provenance 的 representation contract；不同生成范式又怎样定义 mutable state 与 commit。Part III 因而先从第23章进入多模态表示，再沿生成、World Model 到具身行动。Part IV 从第27章“数据”开始，回答这些能力怎样由数据和优化产生。

## 自检问题

1. Accepted length、positional generalization、effective utilization、system capacity 有何区别？
2. Position function 可计算更远位置为什么不等于行为可靠？
3. `T` 翻倍时 dense Attention pairs 与 KV elements 分别增长多少？
4. FlashAttention 为什么没有消除 `T^2` pair FLOPs？
5. Sparse Attention 用什么代价减少连接？
6. Ring Attention 把单设备限制转化成什么问题？
7. GQA/MQA 与 offload 分别改变 KV 公式中的什么？
8. ShadowKV 为什么不能代表所有 cache 分层？
9. RAG 与 Long Context 为什么是互补而非简单替代？
10. 生产容量为什么不能只依据最大 context window？
11. Hybrid linear/softmax、native sparse 与 test-time memory 分别改变了哪一种状态？
12. Gated DeltaNet 的 memory-transition gate 与 gated softmax attention 的 output gate 分别控制什么？
13. Gated DeltaNet-2 为什么要把 erase 与 write 解耦，它没有解决什么？
14. 为什么同一序列的 context switch 不能等同于 runtime 的请求隔离？
15. 固定状态的线性 Attention 为什么既不等于有限维 exact softmax，也不意味着训练内存为常数？
16. LTI SSM 为什么可写成卷积，而输入相关的 selective update 需要不同执行路径？

## 小结

Long Context 不是一个模型参数，而是一组联合约束。位置机制决定远距离关系能否表达，Attention 决定 Prefill 成对计算，KV Cache 决定 Decode 状态容量与带宽，训练与 Evaluation 决定模型能否真正利用信息。

不同方案只移动特定瓶颈：位置扩展、IO 优化、稀疏连接、分布执行、cache 压缩与检索各有不同失败模式。正确决策必须同时看质量、延迟、并发和成本。

维修日志至少已经带着可解释的文本位置；若下一次输入是维修视频或传感器片段，还要先问位置号来自哪个时间轴、压缩后能不能认出同一个部件。[第23章](../part-03-multimodal-world-models/23-multimodal-representation.md)接手的是这个表示问题，不是接着把文本窗口做得更大。

## Review notes

- `SF-2023-ARXIV-2312-03414` — [v1 §3.1、T3–5](https://arxiv.org/html/2312.03414v1#S3.SS1)，[Daily 2023-12-08](../../papers/2023/12/08/README.md)。仅采 `COMP` 位置的条件写入、追加摘要与固定槽平均、跨最大 batch 的比较边界；未复现。
- [NSA v1](https://arxiv.org/html/2502.11089v1#S3.SS3) → [v2](https://arxiv.org/html/2502.11089v2#S3.SS3) §3.3 式 (7)–(11)；只采用窗口支持集和选择块下标纠错，不由紧邻的 shape 说明或未声明的越界细节补全参考实现。未复现。见 [2025-03-01 Daily](../../papers/2025/03/01/README.md)。

- `SF-2026-ARXIV-2603-23516` — [作者 03-18 技术文](https://evermind.ai/blogs/breaking-the-100m-token-limit-msa-architecture-achieves-efficient-end-to-end-long-term-memory-for-llms)、[03-19 Zenodo 精确正文](https://zenodo.org/records/19103670) §3、§4.1、§7 与[之后的 arXiv v1](https://arxiv.org/html/2603.23516v1)。仅采用文档局部位置、路由访问与请求位置分工，不采用较大储存规模作为有效上下文，不复制未复测的性能或复杂度外推。外部记忆长期留存仍归 Ch77，运行时布局与迁移仍归推理系统。

- `SF-2025-ARXIV-2511-08246` — Daily2025-11-13补Nov12；sole R126 exact-v1 §2–3/Eq1–9/T1–5/§5首次必要有效复用，2+2+2=6，head敏感位置/聚类state bank→带标签离散selector与部署替换gap深入。保大差非因果、各head mode非joint最优、100-v400support/20token/H20及缺附录hook未闭、全部建bank/selector/完整前向费；88s只是位置搜索，不采98.5%全费/无任务优化或无限ICL。未核图像素/源码或复现；完整PRE/root精确碰撞/真实SAVE/fullselfread/同sole实际POST仅后到层，不预I/DAY。

- [2609.36322v1](https://arxiv.org/pdf/2609.36322v1) 的图 2、§3–5 与附录 C.1 支持特定 stride 压缩的相位审计。固定长度的单 token NIAH、有限训练和干预并不证明任意任务、机制或服务代价；原始局部数字只留 [日报证据](../../papers/2026/10/01/README.md)，未复现。

- `SF-2025-ARXIV-2512-20968` — [Daily 2025-12-26](../../papers/2025/12/26/README.md) 补 12-25，v1 §3.1–3.2/3.6–3.8、§4.1/4.4–4.7/T3/T5/Fig.9–10，3+2+2=7。只采二维通信复用与暂态显存反侧；Attention 层读数不是整模型或整训练，未核运行或复现。

- `SF-2026-ARXIV-2611-22947` — Daily2026-11-19；exact-v1 §4–7/C/D，3+2+2=7，仅query-cluster proposal与确定性近似/成本域深入；不把去随机采样当总误差保证。保A100/FA2.3.6、小GPT2与vision蒸馏/不同recipe、clustering二次与traffic proxy、超16K外推和ADE反退；不推翻from-scratch hybrid，未核代码/复现。root R27证据/R29 PRE通过，actualPOST以后到独核为准。

- `SF-2025-ARXIV-2508-03158` — Daily2025-08-07；exact-v1 §3.2～3.4/4 T1及C/D必要，2+1+2=5，仅训练期预测—压缩目标gap深入；保有限lambda/MI代理、MSE不等完整分布充分、clean反退与全部辅助训练费，未核代码/复现。

- `SF-2025-ARXIV-2507-04239` — Daily2025-07-09窗July8，exact-v1 §2～6/Lemma4.1～4.2/B2/D/E必要，2+2+3=7；仅多项式对称坐标/expand-MMA与硬件布局差额深入，采用B2式27～31非负整数重数，不照搬式26binary笔误。保偶次实现、A100B8H12局部、LongCrawl64/BF16/RWKV7与额外token混杂、64K非compute-optimal、参数+state非实测等latency/完整Attention可能反超及全费；未核代码/复现，PRE/SAVE/自读/POST以实际为准。

- `SF-2025-ARXIV-2507-03340` — Daily2025-07-09窗July8；exact-v1 §3.1～3.3/Alg1/4.2/T3～6/Limit，2+1+2=5，仅经验DoF→逐层宽度consumer gap局部深入。保最优q与iid/矩资格、实践有限Gram/max-head/省log/learned features不继承最优，T3与Pythia均值反退/计时非SLO及全费；未核代码/复现，PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2507-22448` — Daily2025-08-01；2+2+2=6，仅Jul31报告新增§2.2 reset真实数值反证域，May模型core不重计；R38标准必要。保exp(-80)与FP16/BF16不同范围、conv/attn分验/全费；21allocations proxy不授普适比例/净速。未核实现复现，PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2507-23632` — Fermat，Daily2025-08-02窗Aug1；[exact-v1](https://arxiv.org/html/2507.23632v1) §3–5必要，2+1+3=6；仅指数核无限递归展开与有限截断state差额局部深入。保d^n/无限阶资格、有限300M/2B/1024–4096实验、gate失稳/未完scale，不泛全部linear/SSM或服务净速；未核代码或复现。PRE/SAVE/完整自读/sole actualPOST以本日实际记录为准。

- `SF-2025-ARXIV-2512-15653`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1§3–7，R36；仅convbuffer+SSM共同初始化reader/分长度重构gap深入。保130M–1.4B/4–256/Pile200k282M/700heldout/EOS或300/A6000多周、重复计数可负/位置方向张力/790M可胜1.4B、precisionbatchtrainCIwallND/全费，未核代码；PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2512-08082` — Daily2025-12-11补Dec10；exact-v1 §3–6及E.4标准必要，2+2+2=6；仅MCL筛选人口-v分布等价测量及额外full/short读出成本gap深入。保oracle/阈值/采样条件、CAD反胜与短输入额外费；不采普遍历史可删、无损解码或服务倍率。未核代码/复现；完整PRE/实际SAVE/自读/solePOST以后到本日记录为准。

- `SF-2026-ARXIV-2607-12204` — Daily2026-07-16补Jul15；[exact-v1](https://arxiv.org/html/2607.12204v1) §3.1–3.5/4/10，2+1+2=5，仅固定C/可行唯一冻结keys的gate解与删除对象差额深入。保fp64-vs-ridged训练、local mask非SV证书、duplicate decision非含values读出、数值误差/空margin edge及完整费用；不采通用加速/权重或后续派生state遗忘，不核代码或复现。root R7必要/R8真实owner/PRE通过，actualPOST依本日独核后到记录。

- `SF-2026-ARXIV-2607-09052` — Daily2026-07-14补Jul13BJT，2+2+3=7；exact-v1 §3/A1–3、§4–5、§7.1–7.7/§9必要，二阶query-independent block descriptor与mass近似分责。保NSA复制非原结果、1.2B-v1.7B预算、NoPE/dense confound、RULER式SFT、rank/skew负反侧和traffic非端到端速度，未复现/核kernel。实际PRE/SAVE/唯一POST仅依本日canonical后到层，不预签。

- `SF-2026-MISTRAL-LARGE4-TECHNICAL-REPORT` — W45，报告首次公开Nov02；采用官方immutable修订`af26e7869af601441d5cdf75a1272469ddc3d059`的§3、PDF p4–8。ORG研究者与root已分别核必要原文；仅采用任务条件下共享结构取舍、producer补建与恢复预算边界，不采用未核吞吐/全规模单因子归因。8e22完整恢复与8e23手术加midtraining的条件不同，最终仍保部分YOCO；未运行作者代码或复现实验。实际正文与邻接由本周独立复核验收。

- `SF-2026-ARXIV-2611-07232` — Daily2026-11-07/Nov06，exact-v1；消费 SYSTEM 必要与独立 reviewer nov07_arxiv_training 实际通过的 owner/最小 PRE，仅本差额深入。正文保关键反侧/假设/全账及回退；未核代码或复现、不授普遍保证。作者真实 SAVE/全段双肩及本人注自读后交非 Source 作者 actual POST。

- `SF-2026-ARXIV-2611-07552` — Daily2026-11-07/Nov06；exact-v1，消费 SYSTEM 对应必要证据及 nov07_arxiv_training 独立核准的具体 owner/最小 PRE，仅此差额深入。正文保有限配置、关键反侧、完整费用与回退；未核代码/复现或普遍保证。作者真实 SAVE/全段双肩/本人注自读后交该非 Source 作者 actual POST。

- `SF-2025-ARXIV-2511-15244` — Socrates，Daily2025-11-21补Nov20；原2+2+2=6，exact-v1 S3–5/T1–2必要，仅小encoder尾query→固定latent→独立reader交接gap深入。当前官方对象6f30ac1的C3.py初始化/forward/chat只核projector/placeholder实际消费者，不回填Jan2026训练code/flags到2025实验；保重建precision非exact/QA、浮点slots非同bit/理论上界、较大N非逐点优/尾部错误与全编码训练解码费。不采百万token/无损/净速，未看Fig3 SVG路径像素/全部定性图/执行模型或复现；完整PRE/SAVE/fullselfread/same sole actualPOST仅本日真实层，不预I/DAY。

- `SF-2026-ARXIV-2606-27705` — Daily2026-06-30补Jun29；exact-v1 §3–4/limits与必要D/E/H，2+1+2=5；sole R25首次必要/作者采用，仅层scale离线Bezier校准gap深入。保MMLU/摘要反退、200校准/500heldout、scale[1,2]与全搜索费；不授零监督/130k可靠/ServingSLO或RSM语义因果。未核代码复现，PRE/actualPOST依本日REVIEW。

- `SF-2025-ARXIV-2511-14503` — Cicero，Daily2025-11-20补Nov19BJT；PAMM旧TOPIC4/Ohm有效AB与R6日界复用，sole R457正式必要前2+2+2=6、R458仅IV-A/B/C、R459分调用V-A/B1/C1–6/C8/VI与T1/2–6/8，由writer完整消费。保真实先后：旧及R457双SSM producer描述经R458原件明确纠正，PP是learned D维task向量broadcast到B/C，非另一SSM产prior；不删历史/追认原错误。仅task-router共享B/C experts+原linear+固定task prior→四向Hilbert SSM→inverse/sum-local-skip/stage-taskdecoder完整接口gap深入。TopK不授真实稀疏dispatch/仅K活跃成本，双softmax/归一/state初态/shape未补recipe，不授task间实时state交换/旋转不变/无负迁移。NYUD795/654/PASCAL4998/5105、ViT-B/L/四或五dense任务/40kiter B6/K9 of15，optimizer-loss配置引用InvPT、输入crop/HWprecision/checkpoint/seedCI/全wall-peak ND；T1与T2相同task值Δg1.86/2.76依baseline不同不拼。saliency84.51弱84.87、depth.5102弱.5096/normal18.52弱18.47/boundary78.10弱78.40，更多K/Hscan局部反退/PP非可加因果保。全部预训标签/各task适配、router/全expert-prior、scan重排驻留/skip-stage与全任务回归费保，未看Fig2/3/8像素/阶段表7/源码或新运行。完整PRE/SAVE/fullselfread/sole实际POST只后到真实层，不预签。

- `SF-2026-ARXIV-2606-27791` — Daily2026-06-30补Jun29；exact-v1 §3–4/AppA，2+1+2=5；sole R19首次必要、作者实际采用，仅offlineFA层选择/prefill-decode权限差额深入。保allSWA→singleFA校准、answer/decode仍FA、64×37成本、64.6<73/非等效及HWprecisionND；不授KV减少/1354生产break-even，未核代码复现，PRE/actualPOST依本日REVIEW。

- `SF-2026-ARXIV-2606-27538` — Daily2026-06-30补Jun29；exact-v1必要范围/反侧见本日SUPPLEMENT第三批，same sole R8首次必要、作者实际采用，原2+2+2=6，仅具体接口差额深入。正文保有限配置、全部代价和回退，不授通用精确、真值或净速。未核实现或复现；实际POST仅以后到本日REVIEW为准，不预签。

- `SF-2025-ARXIV-2511-07830` — Daily2025-11-13补Nov12；writer §59与sole R87 exact-v1 §2–7/式1–2/表1–2/compact必要层有效，2+1+2=5，持久器件配置/快状态/输入节拍与readout接口gap深入。唯一MODEL-LONG-CONTEXT，不再提缺owner结构；只配置-v-状态-v-可训readout分责，保RchCov近似/局部bias、微米probe-v-纳米仿真、单合成/16state与更优error/energy反侧、训练归一/初始化及外围总费。不采普遍echo-state/LLM无损、1000倍全链能效或可量产，未核材料recipe/全像素/代码或复现。完整PRE/root精确碰撞/真实SAVE/fullselfread/同sole实际POST只据本日后到层，不预I/DAY。

- `SF-2025-ARXIV-2511-08128` — Daily2025-11-13补Nov12，exact-v1 §3/4Tables1–2/5/AppA/C/D，2+1+2=5，句界/可见性与原token测量gap深入。保Llama3.2-3B/FineWebEdu约4B、8A100/bf16、0.1/2/2B与3/30/30h单配置、Ng1recall100→1/Ng4QA37.3→32和cite30→20.4、短任务全反退、AppC ICL500对主文100口径、AppD部分compression ratio<1与128K完整mask内存；不授近无损/固定倍数或专用kernel/净速。未核代码/图像素/复现；完整PRE/精确位/SAVE/fullselfread/唯一sole实际POST仅据本日后到事实，不预签。

- `SF-2025-ARXIV-2511-04593` — Turing，Daily2025-11-08补Nov07；exact-v1 §2/3/4、B.1/B.2全部及B.3报告口径/B.4直接域必要，2+1+2=5，仅query-time input reinstatement局部credit代理差额深入；2023CCN正式摘要同最低K-winner/retention机制先公开，不授本窗首创。保1-winner非K-winner融合、逐sequence reset/input projection已知符号、train WVx-tilde对report WVH、容量/学习率/初始化混杂及S4/S11/WQ-WK印式差异与全费，不采完整BPTT等价/无slot无限容量/生物或LLM性能。未独核B.5全推导/全部图/实现或复现；完整PRE/root精确位/实际SAVE/fullselfread/同solePOST只本日后到真实层。

- `SF-2026-ARXIV-2611-00787` — Daily2026-11-04窗Nov03，2+1+3=6；[exact-v1](https://arxiv.org/html/2611.00787v1#S3)由root R304唯一首次必要实读Intro反例180–223、§3.1–3.3控制/构造306–461、§4.1–4.3谱界/条件567–750与结尾限制1320–1330，本人仅消费完整Source与PRE，不第二Methods。仅独立固定law/有限二阶矩的随机线性recurrence均方传播与rank1 aI2反例，不授最优attainment全分类/普遍实现、相关/输入依赖或非线性transition保证。保固定P/条件数与finitehorizon、全部采样重标/度量/轨迹误差费；root未全附录/实现，本人未核源码/复现。root实际Ch22 owner/三句窄PRE后，nov04_admission_calibration仅DMT第二完整段末追加三句，保原字与SF，另唯一marker/本人注真实SAVE；完整修改段、直接两肩与本人注已自读，实际POST待root，不预I或DAY。


- `SF-2026-ARXIV-2610-41038` — Daily2026-11-03，2+1+2=5；exact-v1必要Source/R111 actualgap已独核，仅本日具名最小机制/条件，按root原精确双锚与段数SAVE+本人note；完整新增/直接双肩/本注自读后送唯一actualPOST。保直接反侧与全费，未核代码/复现。

- `SF-2025-ARXIV-2511-02651` — Curie，Daily2025-11-06补Nov05；exact-v1 §2–5/Eq1–5及Fig1–4文字/图注首次必要sole R62，2+2+2=6，仅短恢复后的候选可替换性及当前hybrid逐阶段重估差额深入。保整层LOO任务分数≠替mixer短KDloss、初始化非等价、H1-27分支/额外SFT与merge、速度质量点分离及全部候选试训费用；不采完整MIL映射/最佳recipe、图点值或普遍净速，未核代码/像素/复现。完整PRE/实际SAVE/完整自读/solePOST依本日canonical后到真实层。


- `SF-2026-ARXIV-2610-40757` — Daily2026-11-03，2+2+3=7；exact-v1必要Source及R77 actualowner独核；仅fixed/plastic/control三因子局部写与outerBPTT分责，保理想支持/任务扩展反侧与全费用。root原双锚≤2段+本人note后SAVE，完整自读/唯一actualPOST以后到事实；未核代码/复现。

- `SF-2026-ARXIV-2610-41850` — Daily2026-11-03 窗 Nov2，2+1+2=5；official exact-v1 PDF 必要机制/LM评价/直接反侧见本日 canonical E4B，sole reader Source 与 R57 actualowner 已过。仅多 diagonal memory units 当前 state 的 Attention 读取、scan 算法/host 实现分责具体差额深入；保 λ 稳定性未证、LM反退/不等预算、无Flash FP32对照与完整费用，不采认知/科学应用或无限记忆，未核代码/复现。root仅授 PAM完整第二段后/Lie前两段及本人note；真实SAVE/自读后一次actualPOST以本日REVIEW为准，不预签。

- `SF-2025-ARXIV-2510-27258` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27258v1) §3–4.2实际有限和/merge，R51 §2–6必要与反例复用，2+1+3=6，仅无衰减二阶S/C/G causal输出/merge身份差额深入。保decay结合及serial冲突局部隔离、ratio零/负、数值与完整训练费用，不采第三阶完整正确性/strictly stronger/实测GPU吞吐。未核代码/内核/复现；完整PRE/SAVE/全自读/solePOST只本日canonical真实后到，不预签。

- `SF-2026-ARXIV-2611-03200` — Daily2026-11-04窗Nov03；[exact-v1](https://arxiv.org/html/2611.03200v1) §2–4/6/A1/B1–3必要，2+2+2=6，选择信息集差额深入。仅采用校准 Q 候选→group chunk代表→原 page IDs读取接口；QShare strict-prefix 限制为本次公式推断，非作者原结论或复现。保 G1 不同工作点、RULER/MRCR未闭、build/输出变长/全费，不授省 KV 容量、完整 Pareto 或 SLO。root R12必要与实际 owner 窄授后真实保存；未核 artifact/复现，写后独核以本日 REVIEW 为准，不预日级完成。

- `SF-2025-ARXIV-2510-27015` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27015v1) §3–6/Th4.1/4.2/5.2、Lemma5.3与AppC必要，2+1+3=6，具体gap深入。仅全短输入一致/共同simulation统计与受限长串误差，保单层precision截零/周期/局部、平均Dirichlet-iid、双层position与指数norm/margin、有限合成实验及全部构造/训练费；不采§6反向epsilon措辞、有限trainset学习或任意BF16/无限context保证。未核全证明/实现/像素或复现；PRE/实际SAVE/全自读/solePOST只本日canonical真实后到，不预签。

- `SF-2026-ARXIV-2610-41420` — Daily2026-11-03窗Nov2；[exact-v1](https://arxiv.org/html/2610.41420v1)必要核心/评价/直接反侧详本日canonical E2D。sole reader R15/R16 Source与R35 actualowner通过，root按B2D双锚仅授本两段及本人note。只采已核最小接口/边界，保直接反侧与完整费用，不授理论/性能/生产保证；未核代码或复现。actualPOST待本日REVIEW，不预DAY。

- `SF-2026-ARXIV-2610-38578` — Daily2026-10-31/Oct30，2+2+2=6；root R37实际读exact-v1采用核心/评价/关键反侧与当窗公开/notice，作者复用有效必要，当前完整actualowner/双侧已亲读，只所报缺口深入。正文保人口/未证项、全部成本与旧分支，不授通用安全/质量/SLO，未核代码/复现。root精确窄授后真实SAVE，作者完整新增/直接双侧/本人note自读后交一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-41994` — Daily2026-11-03窗Nov2；[exact-v1](https://arxiv.org/html/2610.41994v1)§3–4/3.4–3.5/Limitations，2+1+2=5，具体双目标依赖缺口深入。原NC由sole reader R25 actualowner核出未承载同activation下bias→transition联动而撤回；R14 Source有效复用，root另授2509-19633后/内部耦合前一段及本注。只采接口，保envelope/外推/真实任务反侧与全费；未核代码或复现，actualPOST待本日REVIEW，不预DAY。

- `SF-2026-ARXIV-2610-38255` — Daily2026-10-31/Oct30，原2+2+2=6；root实际读exact-v1 §3.2–3.4/4及uniquev1/notice/Fri30组，作者复用其必要域，不冒称同附件亲读。仅nonlinear inner-gradient trajectory的并行近似接口，finiteN/readout/theory-recipe域与任务反退近正文，不采两步普遍精确/局部倍率E2E；未核实现/复现。依root双锚窄授真实保存、完整新增/直接双侧/本人注自读，待一次实际POST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-42112` — Daily2026-11-03；exact-v1 III–V/VII/AppB，2+2+3=7。只采用树索引整体成本与深度累计选择预算的差额；保固定 p / 近全选双病理、NoPE 反例、256K 质量范围与 roofline 非实测边界。未运行实现或复现；Source/owner 已独立复核，实际写后验收见本日 REVIEW。

- `SF-2025-ARXIV-2510-26182` — Daily2025-11-01补Oct31；MossNet exact-v1 §2–5/Eq8–13/A/T4/C2–3/T7–13/C5，2+1+2=5，参数expert→共同scan具体gap/等价反侧深入。只采输入相关投影生产接口，不采印式MHA等价、独立expert历史或无限容量；保router历史索引/矩阵积条件、总active预算/大模型SWA、短窗与吞吐反退及CPU-Q8/mobile表口径/全费。未核图像素/代码/复现，必要/PRE/SAVE/POST只本日唯一reader实际层。

- `SF-2025-ARXIV-2510-26692` — Daily2025-11-01补Oct31；Kimi Linear exact-arXiv-v1 §2–6/T1–5与必要图说明，及[GitHub 858dba5对62b6d57的精确PDF纠正](https://github.com/MoonshotAI/Kimi-Linear/commit/858dba5ee09b7bf8a4830150528fa6ab0728e441)，2+2+2=6，重要纠正/真实gap深入。只采channel-alpha背景遗忘、row/column转置顺序与受约束chunk权衡，不采未闭索引配方/性能headline或普遍替代；保Eq3残余、1.4T与5.7T/批量协议分账、任务反退/预算与未披露执行条件。早GitHub/HF提交不证明公开可见，本日官方公告/纠正不证明全球first；未核代码/复现或作者看图像素，实际必要/PRE/SAVE/POST以本日唯一reader记录为准。

- `SF-2026-ARXIV-2610-37432` — Daily2026-10-29；[exact-v1](https://arxiv.org/html/2610.37432v1) §4–6/8.1/8.3–8.4，2+2+2=6，采用接口深入。采用request固定route与当前block输入/输出兼容条件，保soft/hard训练转换、SM分区/状态费及shared-prefix局部负载边界；abs Morph/body Flex命名不一致，不造改名；root必要层/actualowner与修后完整PRE通过，R14实际完整新增/双侧/本人注POST通过。未核代码/复现。

- `SF-2026-ARXIV-2610-37645` — Daily2026-10-29；[exact-v1](https://arxiv.org/html/2610.37645v1) §3/4.1/4.3–4.4及Table1–4；2+1+2=5，拟采用路由接口另作深入。采用低维完整二阶key矩与段内分布读出；训练2B+60M、额外state/参数及L增长复杂度限定。HTML附录损坏但未采用其recipe，未核实现/复现/Serving性能；root必要层/actualowner/PRE及R5实际两段/完整双侧/本人注POST通过。

- `SF-2026-ARXIV-2606-25156`：Daily2026-06-26补Jun25；v1§3–5/T1–4/6必要，2+1+2=5。direction/magnitude proxy/matrix分责，保norm非length invariance、forcing/zero-norm、100configs非seeds、perdigit/短程反侧及全KV费用；诊断口径未闭不照recipe，未核代码或复现。root R20首次Source/actualowner/PRE通过，实际POST待核。

- `SF-2026-ARXIV-2606-21562`：Daily2026-06-24补Jun23；复用同日必要Source，root R46实际owner差额与§23逐字PRE通过，2+1+2=5。只完整observed-prefix teacher→同shape recurrent memory监督，保teacher权限/全费用、非任意容量充分。未核代码/复现，actualSAVE及完整邻接自读后sole POST，不预签DAY。

- `SF-2026-ARXIV-2606-21803`：Daily2026-06-24补Jun23；作者§18必要Source与root R39独立必要/owner/逐字PRE通过，2+1+2=5。仅已观察下一状态target、exclusive chunk与训练/推理solver分责，保有限后缀、原KV不重算、质量反退及全reset/求解费用。未核代码或复现；实际SAVE/完整邻接自读后交sole actualPOST，不授DAY。

- `SF-2026-ARXIV-2606-20097` — Jun20补Jun19；v1 §4/5.1–5.9必要见A121，原2+1+2=5同层FA/GDN与迁移尺度gap深入。保patch条件/分母guard未齐、general协议省略、3:1与7/9:1反侧、cache.35-v.25与最终base更高，未授免训练/所有能力保持/速度SLO；未核代码/复现，PRE/SAVE/POST以后到。

- `SF-2025-ARXIV-2510-21956` - Daily2025-10-29补Oct28；[exact-v1](https://arxiv.org/html/2510.21956v1)，必要方法/支持/直接反侧见本日EVIDENCE或sole reader记录。新增为线性核prefix/suffix的训练图物化接口；前面的S/z公式和后面的SSM仍各自完整，明确不是softmax无损替换。 未核实现或复现；PRE/真实SAVE/自读/actualPOST仅本日canonical后到记录，不由本注预签。

- `SF-2025-ARXIV-2510-22109` - Daily2025-10-29补Oct28；[exact-v1](https://arxiv.org/html/2510.22109v1)，必要方法/支持/直接反侧见本日EVIDENCE或sole reader记录。输入滤波与前段层内状态、后段SSM分开；不把近细远粗称逐字可逆或恒时，原窗口/检索继续成立。 未核实现或复现；PRE/真实SAVE/自读/actualPOST仅本日canonical后到记录，不由本注预签。

- `SF-2026-ARXIV-2606-19849`，Jun20补Jun19；消费sole§110唯一exact-v1必要，2+2+2=6，actualCh22 ThinkStream完整两段/StreamingVLM完整前链与Anchor后肩、Ch42/56交接已读，仅vision持续写近窗-v-query旧archive双visibility差额深入。保选后有界非全hist、trainthreshold/runtime topk资格、ingestion-v-query TTFT起点/瓶颈迁移/反退及全费ND；未核实现/复现，不授无限记忆/实时SLO，PRE/SAVE/selfread/actualPOST仅本日实际层。

- `SF-2025-ARXIV-2510-19315` — Volta，Daily2025-10-24补Oct23；exact-v1§3/4完整正文构造证明，readerR14 §2.2/2.5/5/6限制复用，2+1+3=6，表示简洁度/读取成本的具体gap深入。仅UHAT/B-RASP有限形式模型、随model poly且input固定精度/含RNN精度编码、最坏succinctness与nonemptiness；不采用current更强版本、全部附录证明认证、softmax训练或实机性能推断。未核代码/复现；PRE/SAVE/自读/sole实际POST只按本日canonical。

- `SF-2025-ARXIV-2510-19732` — Volta，Daily2025-10-24补Oct23；Memo exact-v1§3/4.2/4.5/4.8/6，readerR22 §3.2/4.6/6直接反侧复用，2+2+2=6，具体policy版本/summary重算与RL梯度差额深入。仅采有损分段summary与更新后重算，保TBTT credit截断、累计增长/64反退/streaming位置与语义外推限制及全费。未核代码/复现；PRE/SAVE/全自读/sole实际POST按本日canonical。

- `SF-2025-ARXIV-2510-14826` — Schrodinger，Daily2025-10-18补Oct17；exact-v1 §2定义/2.4、B.1–B.2必要构造及§3–4，3+2+2=7。仅有限内部状态与持续外存交互的系统边界；保oracle/任务轨迹/有限状态及合成coding、Hanoi seed边界/全部费用，不授SGD普遍无限泛化或免费系统内存。未核全proof/附件/实现或复现；PRE/真实SAVE/自读/solePOST按本日canonical实际后到记录。

- `SF-2026-ARXIV-2606-15079` — Daily2026-06-17补Jun16；exact-v1 §2.1–2.3/3.2.2–3.2.3/4.1–4.2.1/5有限必要，原2+2+2=6，仅静态校准近似/Norm位置与迁移阶段差额深入。Ch33实际partial/version与数值mismatch已有覆盖，KPop二分不授fullKL；保PPL反侧、mask未闭与全部续训/废样本费用，不授lossless或onpolicy/缓存兼容保证。未核全榜/像素/代码/复现，root§108有限必要/actualowner/完整三件PRE通过，作者已真实SAVE并完整自读，root§109唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-16429` — Daily2026-06-17补Jun16；exact-v1 §2/3.1–3.3/4.1/4.4–4.5/T4/C必要，原2+2+2=6，仅继承projection≠新recurrencedynamics、统计初始化→局部对齐→整体恢复差额深入。保half-life/entropy启发与数值边界、Phase1单独失败/长ctx缺口、选定token目标非walltime及全费，不授softmax精确等价/全局最优/完整hybridO1；未核全部A推导/code/图像素/复现。root§93必要/actualowner/完整三件PRE通过；作者已真实SAVE并完整自读，root§94唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2510-07151` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.07151v1)，2+2+2=6，Jason R81唯一必要S3–5/Eq1–9/Alg2/T1–3/A1.1–2完整证明/A1.6–7复用。仅perlayer双crossattention→边界write/last-writeanchor/blend/detach；保给定write系数非总因果/语义retention、lambda0/1/凸球有界前提与distanceclamp。MIKASA1000/Tmaze6000/POPGym3000 teacherofflineIL非onlineRL，POPGym9.2<DT9.3/MoE→MLP同准更快、3run×100seed与消融3×20不同；单A10080GB/全部teacher/读写回归费。不采全网络稳定/无限事实或SLO，未核代码/图像素/复现；实际落实仅本日canonical后到层。

- `SF-2025-ARXIV-2510-06182` — Cicero，Daily2025-10-09补Oct08BJT；[Mixing Mechanisms exact-v1](https://arxiv.org/html/2510.06182v1)R325唯一首次必要§2–6/Eq1–2/决定caption/B3–8/T2–3/Cknockout/D长度控制一次采用，2+1+3=6，仅positional/lexical/reflexive读取与绑定负荷差额深入。保uniqueentity/候选softmax、wholepatch非排他电路、九模型两任务与两模型十任务/JSS非accuracy、受控padding和全费，不采开放coreference真值、完整上下文保证或净速。未核全图像素/附表/词表/repo或模型干预复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-07019` — Daily2025-10-10补Oct09BJT；[NHA exact-v1](https://arxiv.org/html/2510.07019v1)作者首次必要§3.1–3.4/Eq1–11、§4.1/4.4–4.7/T1–5、§6/C1/C2/D；2+2+2=6，唯一Ch22的出窗slots/近期KV共同softmax差额深入。保有限状态/位置分工、learnedgate常识反胜、转换质量退步、10B适配及全部费用；不采原softmax精确等价、普遍最速/无损或生产SLO，未核代码/复现。整体PRE、真实SAVE/完整自读与Jason唯一actualPOST仅按本日canonical实际后到结果，不以本注预签。 Jason R9唯一actualPOST已实际通过，本指定窄位释放；仅同步既成态，不授DAY。

- `SF-2025-ARXIV-2510-05381` — Cicero，Daily2025-10-09补Oct08BJT；[Context Length exact-v1](https://arxiv.org/html/2510.05381v1)A141首次必要§3–7决定域/主T2–5/A4–5，2+2+2=6，仅独立复述/任务消费与短化控制身份差额深入。保closed检索未测、mask位置/移末绝对位置、部分任务改善/分步prompt混杂、once无CI及全费，不采纯长度唯一因果/普遍失败或净速。未核全prompt/附表/图像素/代码或复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-07318` — Daily2025-10-10补Oct09BJT；[AHN exact-v1](https://arxiv.org/html/2510.07318v1)2+2+2=6，直接采用Jason R6唯一首次必要§3.2–3.4/4.1–4.4/T2–4/5/7/T5。仅出窗KV递归压缩、冻结base/teacher分布与随机窗的训练消费；保T5 exactrecall近window远低full、梯度非存储证明、FLOPs非E2E和全训练状态费，不授无损/无限记忆或生产净速。v1正文已含冻结/KL不误作后版发明，未核代码/复现。PRE/SAVE/selfread/Jason唯一actualPOST按本日canonical后到，不以本注预签。 Jason R9唯一actualPOST已实际通过，本指定窄位释放；仅同步既成态，不授DAY。
- `SF-2025-ARXIV-2510-03561` — Arendt，Daily2025-10-08补Oct07；原6，采用root R262唯一exact-v1 S3–7/公式/四训练阶段/T1–4首次必要，不第二Methods。只整轮旧STM读取与独立encoder后写的消费者/训练可见性差额；保Ta解码与encoder写入费、有限slots非无损、Stage1/2完整S未来/Stage3shape未闭、八轮小模型proxy与多阶段预算/全费，不采AGI、指数省费、任意恒时或完整gate recipe。未核SQA原论文/图像素/外部框架或训练复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-04738` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，条件/历史存储具体gap深入，A182决定层与root R201 exact-v1 S3/S4.1–4/T1–7/S5–6/A全部必要复用，不第二Methods。只phoneme显式memory与audio/reference递归消费分工；保CM3 span仍AR、830M形状混杂、RealEdit200/40clip相关判断、A100FP16B1 MAVE5m17慢于cached4m33而省mem、长audio净速未测/完整trainbudgetND及全部费用。不授全speaker细节/权利、无损语义或SLO，未听原音/核代码/训练生成复现；PRE/SAVE/POST仅本日canonical真实后到层。 R217唯一actualPOST/I53已通过，指定窄位生效释放；本尾仅正常同步本人既成态，不改正文/他态或授DAY。

- `SF-2025-ARXIV-2510-05901` — Cicero，Daily2025-10-09补Oct08BJT；[Hybrid Conversion exact-v1](https://arxiv.org/html/2510.05901v1)R140唯一首次必要§2–5/T1–4/A2与A4.5指定反侧一次采用，2+2+2=6，转换后两路消费/transfer与branchdrop差额深入。保LA-only丢近窗与等gate非等贡献、Llama3反侧、transfer容量/overlap反退、schedule未闭与全费，不采全部hybrid弃linear、长程无损/95%通用恢复或净速。未核A4全部表/曲线像素/代码或复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-00399`：Daily2025-10-03补Oct02；[Mamba ICL exact-v1](https://arxiv.org/html/2510.00399v1#S4)，2+1+3=6/具体门控取舍gap深入。仅给定weighted-readout的噪声写入与后续遗忘/clean距离联合验收；保h0消项/展开未闭、m随长度、充分非必要、alpha实验超定理范围、Eq18非上界及表1CQ反退。特殊二分类非softmaxLLM/任意攻击；全训练/状态/回归计费，未核全证明/像素/代码或复现。R21日门复用；root R40必要/actualowner/整体PRE与本次窄授通过，已真实SAVE/fullselfread；root R43本项唯一实际POST通过，指定窄位释放。仅行政同步既成，不预DAY。

- `SF-2025-ARXIV-2510-00258`：Daily2025-10-03补Oct02；[Delayed Attention exact-v1](https://arxiv.org/html/2510.00258v1#S2)，2+1+3=6/相反训练方向gap深入。仅采先关闭Attention贡献、再联合训练的受限分支；保二任务联合成功/单任务反侧、75/100不同组合退步、额外1500epoch与总预算未闭及全部训练/状态/回归费。不采唯一shortcut因果、softmax单因果或SSM普遍不能tracking；未核图像素/代码或复现。R21日门复用；root R39必要/actualowner/整体PRE及本次具体窄授通过，已真实SAVE/fullselfread；root R43本项唯一实际POST通过，指定窄位释放。仅行政同步既成，不预DAY。

- `SF-2026-ARXIV-2606-11634` — Daily2026-06-12补Jun11，supp_jun12；[exact-v1](https://arxiv.org/html/2606.11634v1)，2+2+2=6。B4限定必要/直接反侧/actualowner与唯一原两段，保成本/反退/资格边界，不授普遍机制、无损、生产SLO或安全；未核代码/复现。唯一非writer jun12_review_finish §81必要/实际owner/原稿PRE通过并窄授，作者真实SAVE及完整新增/直接两侧/本人注自读已完成，唯一非writer jun12_review_finish §85已实际完整新增/两侧/本人注POST通过，精确窄位释放；仅行政同步既成结果，非DAY授权。

- `SF-2026-ARXIV-2606-10435` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10435v1)§3–6必要，2+1+3=6。只causal successor record/有限候选与localLMgate分责，保位置可见性/未核kernel、collision/保留、fullAR与NT/批量分开及全费，不授常数全内存/无限历史或普遍速度。未核实现/复现；reader§90必要/actualowner/唯一PRE通过并依root委托窄授后已真实保存，reader§92唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-10650` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10650v1)§2–4/Alg1–2/Th3.1/Cor3.2由reader§52首备，作者实际采用并读Ch22，2+1+2=5。只动态边界/相邻有损merge/计数score顺序共同恢复，保recipe未闭/bound非实际优越、K/阈值反侧与全费用，不授无损/免训/服务SLO。未核实现/复现；reader§65actualowner/唯一PRE通过并依root委托窄授后已真实保存，reader§68唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2509-22284` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1](https://arxiv.org/html/2509.22284v1)§2–5/3.1–3.3、B/C相关性质与Prop1–4、D/E1/S1–4/E3–4必要作者40→Einstein40一次实际采用，原2+2+2=6。仅column-onehot/complexdiag乘积闭合与scan/生成成本分责；保共同ε与boundedforcing、abstractFSA不等sigmoid/训练/有限精度、uniqueencoding/complex2d、Prop4零token原条件不足、surrogate非精确梯度、S5/32/LRA反退与全部字典/MLP/状态/调参费。未核实现/图像素或复现，不采全证明/LLM净速或无损记忆。作者46原三项经Einstein44整体PRE通过，root本轮明确新窄授后已按原技术稿真实保存；已完整自读新增、完整直接两侧及本人注；Einstein55唯一actualPOST已通过，整合生效且本次指定窄位释放。本尾仅同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-07205` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.07205v1) §1.1–2/Def2.1–2.2、Th2.1–2.2/7.1–7.2及§3直接adaptive边界，2+1+3=6。只streaming sketch与误差—空间条件，不复写全证明/渐近式，保norm/precision/dimension/probability及adaptive AR未闭，不授实机KV eviction、文本正确率或SLO。root必要源/actual owner/完整两侧已核并授本单段+注；作者已真实保存并完整自读新增、直接完整两侧及自身H2注；root SUP_REVIEW §6唯一非writer实际POST已通过，指定窄位已释放，不预DAY。未核代码/复现，不授DAY。

- `SF-2025-ARXIV-2509-20789` — Socrates，Daily2025-09-27补Sep26；[TDI exact-v1](https://arxiv.org/html/2509.20789v1) S2–5/C1–2/D1–5/E/F有限必要，2+1+2=5。root首备→作者31唯一另一角色实际采用通过；只固定LTI/task统计首层监督预校准，保白化/输入cov角色、有限Toeplitz反例/归一loss与J不等、非selective/整网理论、低频与ListOps反侧及全费。未核像素/代码或复现，不授通用泛化/省算力。作者46原三项经Helmholtz R41整体纯PRE，root本轮fresh独立窄授；原稿真实保存并完整自读新增/直接两侧binding及本人注，Helmholtz R46本项唯一actualPOST通过，I10生效且指定窄位释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-19633` — Aristotle，Daily2025-09-26补Sep25；作者26→Einstein22联合日/身份字段差额与首次2+1+2=5通过。[Mamba Modulation exact-v1](https://arxiv.org/html/2509.19633v1)§3–6/式1–9/Alg1/T1–3/直接caption、Limitations/A.1–A.3/B.1–B.4式10–28及C.1/C.3校准Alg2–3/C.4必要。仅转移参数/Delta长度校准入口与写入/遗忘/任务验收分责；保A/logA及Euler/ZOH口径未闭、打印积分与covariance/输入前提冲突、归一density小端/稳态率反例、SPSA/有标签passkey费用及T2/T3长度任务反退，不采完整谱配方/唯一根因/全模型稳态、无限记忆或净速SLO。ABS第五作者Wang/DataCite第五Chen原样保，不认证历史同bytes。未核其余曲线像素、实现/权重或复现；Einstein25必要Source/当前owner/完整原三项purePRE通过，root本轮actualfresh独立新窄授；作者33已按原技术稿真实SAVE/完整新增、两侧与本注自读，Einstein28本项soleactualPOST已通过，本指定正文/本人注窄位生效释放；仅行政同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-18467` — Singer，Daily2025-09-25补Sep24；exact-v1 §3–5/Eq4–8/T1–3、A1.1–1.2/T6–7/T9–10必要，2+2+2=6。Sartre R6有限Source/局部代数诊断已通过；仅采用value-channel gate与标量mean-normalizer不自动同值保持的解释边界，不私修完整recipe或否整篇可用。保卷积/归一消融非单调、短长/SWA与teacher反退、best-of3及训练token算式冲突、全部teacher/适配/状态费用，不授softmax等价、净prefill/E2E或安全保证，未核代码/像素/复现。Sartre R8完整原三项纯PRE通过，root本轮fresh独立窄授；A13已按原稿实际保存/完整自读，Sartre R10唯一非writer actualPOST通过，新I1生效且本指定窄位释放；仅行政同步既成结果，不第三POST或授日级。

- `SF-2026-ARXIV-2606-01765`：3+1+3=7，exact-v1 §4及AppendixJ必要构造；非负float/固定求值与wraparound uint条件分开，不授所有float无parity、非2幂counter或可训练性。 未核实现或复现。独立必要Source/逐字PRE通过，root实际保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2026-ARXIV-2610-30154`（Experimental）：[精确v1](https://arxiv.org/html/2610.30154v1)；必要方法、对照与反侧见[Oct24证据](../../papers/2026/10/_sources/daily-20261024/AUTHOR.md)。独立Source及精确PRE通过，root已实际保存，非writer实际完整写后复核通过（Oct24 REVIEW R11/R15）；未复现实验。
- `SF-2026-ARXIV-2610-31633`（Experimental）：[精确v1](https://arxiv.org/html/2610.31633v1)；必要方法、对照与反侧见[Oct24证据](../../papers/2026/10/_sources/daily-20261024/ARXIV.md)。独立Source及精确PRE通过，root已实际保存，非writer实际完整写后复核通过（Oct24 REVIEW R11/R15）；未复现实验。

- `SF-2025-ARXIV-2509-15763` — Singer，Daily2025-09-23补Sep22；exact-v1§3–5/A.1–3/C/D必要域，2+2+2=6。仅统一gist可见图/训练chunk与推理释放分离、物理packing仍保原mask/position；保CPT/SFT费用、窗口shortcut、Full质量反退与单层计时口径，不授无损/常数KV/净服务SLO，未核像素/代码或复现。Sartre R7必要Source/具体owner/原三项纯PRE通过，root本轮fresh授指定单段与本注，已按原稿实际保存；Sartre R14唯一非writer实际完整新增/完整直接两侧/本注POST通过，指定窄位生效释放，仅行政同步既成事实，不授DAY。

- `SF-2026-ARXIV-2610-29352` — Daily2026-10-23，Oct22公开；MODEL_SOURCE M15必要精确v1原域/反侧及actual owner和原单段PRE由独立reader具名通过，2+1+2=5。root只按此位实际保存，保原论点、全部费用与适用边界；未核完整artifact或复现。独立reader已完整核新增、直接两侧与本人源注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-25100` — Oct21/Oct20窗，exact-v1 §3–5必要域，2+2+2=6；静态parametric预测与test-time可写state分界，保QA位置/反侧及query/items成本分母。root AUTHOR R-A37、reader R190必要Source/actualowner/完整PRE通过；按原稿单段保存，reader R193已一次非writer actualPOST通过并生效释放，不授DAY。未核代码/复现。

- `SF-2026-ARXIV-2610-25758` — Daily2026-10-21窗Oct20；exact-v1必要域见RESUME_AGENT A28，2+1+2=5。只采有界运行state/训练信用与压缩支撑分责，条件、反侧及全部费用近正文保留；未核代码/复现。reader R165必要Source/actualowner/完整PRE原样通过，root既授ThoughtGestalt完整两段marker后/线性bridge前原单段/本人注；作者已真实保存并完整自读新增/完整直接两侧及本人注，reader R169唯一非writer actualPOST已通过，窄位生效释放；仅行政同步既成事实，不第三核。未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2610-26825` — Daily2026-10-21窗Oct20；[MemT exact-v1](https://arxiv.org/html/2610.26825v1) §2/§5.2–5.4/§6.4–6.7/§8/C1–2，2+1+2=5。只采用非对称erase正交扩张反例/对称单步nonexpansive及dense双router容量选择；不授持续forcing总bounded或无限记忆，保近消融/短history反慢、state与shared费用分账。首HTML部分传输，retry补齐必要C原件；未核代码/复现。oct21_resume_reader R62必要Source/日证/实际owner/完整两段PRE原样通过，root授此两段及本人注窄位；作者实际保存/完整两侧读回，oct21_resume_reader R69 actual POST已通过并生效释放，不授DAY。

- `SF-2026-ARXIV-2610-26834` — Daily2026-10-21；exact-v1 §2.1/Eq3–8/Properties/Th1–2、§2.2、§3.2与重复key反侧，2+1+3=6，单组件scalar-pair语义gap深入；Source分担见本日EVIDENCE_BATCH B1。保仅标量关联干扰乘积、同key残留与检索反退、iid/受限固定步长/覆盖前提，不采用全block/梯度无条件稳定、scalar/vector容量同义或普遍吞吐保证。未核实现/复现；reader实际必要原件/当前owner/收窄完整稿通过，reader R23已实际核验新增、完整两侧与本人注，写后通过，不授日级。

- `SF-2026-ARXIV-2610-26830` — Daily2026-10-21，exact-v1 §3.1–3.3/§4.1–4.5/T1–2/D1–2，2+2+3=7。只采用hybrid学得分工与组件学习竞争、阶段冻结全block的有限替代分支；保距离分布/初始化、含MLP/norm冻结、CSR切片反退、单seed及同tokens非同算力/耗时，未核实现或复现。root与非writer分别实际必要Source/当前owner，reader R19完整逐字PRE及后续实际新增/完整两侧/本人注写后复核通过，不授日级。

- `SF-2026-ARXIV-2605-20670` — Daily2026-05-22补查；[exact-v1](https://arxiv.org/html/2605.20670v1) §2–3、AppA.4/B/C，2+2+3=7。仅loop/mixer/state计费与拓扑可达不等可靠召回。B.2.2固定horizon在其w2/α.95代理下已有Binomial(T,.025)反例；Table2与正文/Table3/4数值不一致、learned-key独立、普遍稳定/ACT/服务SLO均不采用。root非作者必要Source/修复后逐字PRE及实际两段、完整局部两侧与本人注POST均通过（本日SUP_REVIEW R4），窄位释放；作者仅同步既成事实，未复现。

- `SF-2026-ARXIV-2605-00292` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00292v1)，2+1+2=5，具体owner差额深入。必要Source/date与直接反侧见本日唯一SUP R23，不授超该原证的普遍理论、质量/性能或安全保证；全部制备/运行/训练费用及旧分支退路近文。root C9实际owner完整邻接/逐字PRE通过并授本窄段及本人注；作者已实际保存，root C11非writer实际正文/完整局部邻接及本人注POST通过，窄lease已释放，不预签DAY；未核实现/复现。

- `SF-2026-ARXIV-2604-22050` — Daily2026-04-28补Apr27；2+1+2=5，exact-v1§3～5/Tables1～4。12full/19SWA64/5identity、QKVO LoRA、主40M与non-subquadratic边界、跨base/任务选择与评价口径、A10/1024×1024/avgTTFT、precision/version未披露均保留；root非作者必要Source/日级日期合证/逐字PRE通过，作者按单段窄lease保存正文，root非writer实际新正文、完整两侧与本人注POST通过，窄lease释放；作者仅行政同步并实际读回。未核全Appendix、代码或复现。

- `SF-2026-ARXIV-2604-01577` — Daily2026-04-04补Apr3；[Thinking While Listening exact-v1](https://arxiv.org/html/2604.01577v1)必要§3/5–6/C1–5，2+1+2=5。只episodecarry/观测与共享latent两时钟，finite合成/maze/MiniGrid与调参/参数/slow inference反側；非currentv3、无限记忆/energycause或真实deadline。supp_apr04_reader actualSource/Ch22逐字PRE通过，root授两body/本人note窄锁，作者实写顺读；supp_apr04_reader实际回读完整局部邻接与本人注、限定diffcheck，nonwriterPOST通过，本人注同步后作者实际定点回读。未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2604-02201` — Daily2026-04-04补Apr3；[RNN depth exact-v1](https://arxiv.org/html/2604.02201v1)必要§2/3.1–3.3/4–5，2+1+3=6。只width/state总量/parameter三预算与有限反側，depth-only非线性不同于普通RNN，不授完整Theorem5/A10推广、精确copy阈值或普遍S4性能。supp_apr04_reader actual必要Source/Ch22逐字PRE通过，root授两body/本人注窄锁，作者实写/邻接顺读；supp_apr04_reader已实际新增两body/完整局部邻接/本人note nonwriterPOST通过，作者状态同步实读，窄锁释放；未核实现/复现。

- `SF-2026-ARXIV-2604-00004` — [v1](https://arxiv.org/html/2604.00004v1) §3.1～3.4/Alg1/Eq4～7、Tables1～2，2+2+2=6，位置恢复与关系目标workspace差额深入；native/scaled RoPE、row-FKL、LSE-recompute只linear storage非time/bitwise，Llama2短51.87<teacher54.69、Llama3 RULER68.3<CPT81.3。双模型、重算、LoRA与CPT计费，未核代码或复现。

- `SF-2026-ARXIV-2603-07217` — Daily `2026-03-11` 补遗漏；[Miniature Brain exact-v1](https://arxiv.org/html/2603.07217v1) §4–11/必要Table1–5、§12–13。2+1+2=5，较慢context read-bias与bank addressing/write-back分责gap深入；EMA检索证据非optimizer gradient，route≠recall、叠加消融非普遍协同，novelty/confidence gate真值不授；buffer/reset次序/监督与额外费用、单bank/原Attention回退近文。review_mar11_continue actual necessary Source、Ch22逐字PRE和root窄锁通过；supplement_20260311 窄写一段，review_mar11_continue 非写入者实际新674段、665–701完整邻接/1176–1187自身注回对必要v1，POST通过，不授DAY；未核artifact或复现。

- `SF-2026-ARXIV-2601-18401` — Daily `2026-01-28` 增量；[Superlinear attention exact-v1](https://arxiv.org/html/2601.18401v1) §2.1–2.4/3.1–3.4/4.1–4.2/4.4–4.5/5。2+2+2=6，具体 long-context routing gap 深入，采用累计 key→covering candidate span family→selected soft gate、N=2 成本平衡/全 KV 与失败；structural non-exclusion 不等于每 query 读全历史，10M 效率不授质量。N>2/log 为 future，§4.5 factor 描述内部不一致故不采精确调参数字。jan28_review 实际必要原源/owner/PRE及完整局部正文/邻接/自身末注POST通过，覆盖条件窄措辞已按其复核修正，不授日级完成；未核 artifact 或复现实验。

- `SF-2026-ARXIV-2601-06463` — Daily `2026-01-14` 增量；[Gecko exact-v1](https://arxiv.org/html/2601.06463v1) §3.3/Eq17–27、S1/Table1与§4，2+1+2=5，chunk质量比与两近chunk/远state不重复的具体差额深入。时间key/feature-query归一、read-before-write、state dilution/碰撞和额外状态成本近文；不授no-forgetting/任意长度准确，4MPPL与更短retrieval分开、MMLU/ARC-e反侧保留。§3.1 Eq12以mu非m作mean bias correction与叙述不一致，未采用或自修完整执行式。7B/2T/32K/256H100有限bundle，完整precision/Serving协议未披露，未核artifact/复现。root必要原证/actual完整局部邻接PRE通过；作者新正文/完整邻接与本注写后顺读，root非写者实际507–549完整邻接、新段及本注POST通过，窄锁释放，非DAY。

- `SF-2026-ARXIV-2601-04342`（Experimental，递归等价强主张未采用）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.04342v1) §3.2–3.4/Eq5–19、§4及§5。只采用chunk-local softmax/远历史kernel共同归一化及teacher到causal混合的两阶段适配；Eq13与17/18全远历史重复累加保留，不静默修公式。Wan1.3B的15/20/25 of30转换、81×480×832及低分辨率消融、500paired/50prompt、160H100h适配预算与physics/control、人偏好反侧限定；Snapdragon8Gen4 block并非端到端，precision/concurrency/SLO未披露，不采用通用性能数字。root窄写；jan10_books_audit实际必要源、正文/完整局部邻接与末注独立POST通过，未复现。

- `SF-2026-ARXIV-2602-21340`：exact-v1显式OP关联bank与Appendix C；保gate/epsilon非严格插值、碰撞和额外state，只小规模recall，未复现。 非原 packet 作者必要原证/actual owner PRE 与窄写完成；root 已实际顺读正文、完整邻接与自身末注，POST 通过。
- `SF-2026-ARXIV-2602-22175`：exact-v1 relevance/EMA与log-beta intervention、同模型head反侧及预算；dense历史仍读，不授稀疏成本/SLO，未复现。 非原 packet 作者必要原证/actual owner PRE 与窄写完成；root 已实际顺读正文、完整邻接与自身末注，POST 通过。

- `SF-2026-ARXIV-2602-18417` — Daily `2026-02-24`；[exact-v1](https://arxiv.org/html/2602.18417v1) §3–5的群state/tangent/Exp/trace-readout与§6–7的O(d)限定实验。2+1+2=5，约束状态本体而非transition的具体差额深入；精确闭包前提/近似数值验收、weighted aggregate不在群、Exp/state/readout成本及单seed小charLM近文，不授普遍梯度或质量稳定。root必要源/actualowner PRE通过并授窄锁；作者实际正文/完整邻接及自身末注顺读、限定diff-check通过，root非作者实际正文/完整邻接及自身末注POST通过，锁释放。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-18196` — Daily `2026-02-24`；[exact-v1](https://arxiv.org/html/2602.18196v1) §4、§5及Table7的稀疏/ARL消融。2+1+2=5，同层全长K/V recurrence→稀疏直接读取与joint dense/dilated训练差额深入；lazy recurrence、sinks/训练预算混杂、稀疏反退及GH200operator≠生产SLO近正文。root必要源/actualowner PRE通过并授窄锁；作者实际正文/完整邻接及自身末注顺读、限定diff-check通过，root非作者实际正文/完整邻接及自身末注POST通过，锁释放。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-10796` — Daily `2026-02-13`；[PRISM exact-v1](https://arxiv.org/html/2602.10796v1) §4、D/E/F必要假设与Table3反侧。2+1+2=5，local input proxy→非线性多分量B且transition不依赖中间state的具体差额深入；rank≤L、fading条件与成本/完整KV共存近正文，不搬谱logT普适保证、174倍或推荐质量到LLM。root必要原源与current owner/邻接PRE通过授窄锁；root已实际顺读正文、前后邻接与末注，非作者POST通过，窄锁释放，日级未授。未核代码或复现。

- `SF-2026-ARXIV-2601-05505`：[FlashMem exact-v1](https://arxiv.org/html/2601.05505v1)，Daily 2026-01-13；原2+2+2=6，具体完整KV→派生latent→追加KV共存分支缺口深入。必要§3.1–3.4、§4.3/4.4及A.1–A.3/Algorithm1；不采用 injective hidden state→充分统计量、entropy→真值或无界固定成本。运行计时限单A100、固定8轮32text+8latent的受控任务，吞吐分母不含latent，64k仍慢于vanilla；不外推生产SLO。冻结参数不免除反向执行，未复现；jan01_v3实际必要原源→owner非作者核通过，正文写后待独立验收。

- **基础机制桥核验：** 线性 Attention 采用 [ICML 2020 会议版 §3.2–3.4、Eq.(5)、(9)–(12)、(16)–(20)](https://proceedings.mlr.press/v119/katharopoulos20a/katharopoulos20a.pdf)，正文为列向量约定，将原文状态矩阵转置；没有沿用其性能数字。SSM 的递推/卷积对应、输入相关 Delta/B/C 与 scan 执行依据 [Mamba v2 §2、§3.1–3.3](https://arxiv.org/html/2312.00752v2)，仅核这些定义和边界，不将特定架构结果推广为所有 recurrent 模型。本次补桥与段落归位不是对本章既有全部来源的重新事实验收。

- `SF-2026-ARXIV-2604-19877`（Experimental）：[exact-v1](https://arxiv.org/html/2604.19877v1) §2–3、§5–8、Appendix E/H；Daily 2026-04-23 日期归属仍待官方批次独立确认。仅采用共享 checkpoint 中多个训练过的 mixer placement 与运行时状态/执行计划分权。§6 当前单 preset，切换需权重迁移与 graph recapture；per-request routing 为 under development。§8 质量用 eager、吞吐用 CUDA graph，长距检索有回退，0.5B 消融不可外推 15B，作者加速数字不作通用 SLO。apr20_resume 已完成有限非作者 source→owner 核及实际正文、相邻衔接的写后复核；未复现实验，不代表日级验收。

- `SF-2026-ARXIV-2604-19021`（Experimental）：[exact-v1](https://arxiv.org/html/2604.19021v1) §2.2–3.5/Eqs8–14、§4/Tables1–4，Daily `2026-04-22`。仅采用逐通道更新强度与原对称 WY/chunk 降低形式之间的代数兼容桥；左乘外积仍为 rank-one，但不保原对称形式。双边缩放、key/value 分责与 GDN-2 只是相邻分支，不声称全胜或普遍服务收益；340M/1.3B、8K训练、H800 BF16 固定配置及 Table4 反向保留。root 已完成必要来源→当前 owner 写前复核；实际正文与相邻衔接经 root 非作者写后复核通过，见 papers/2026/04/_sources/daily-20260422/V3_ROOT_19021_WRITE_AFTER.md，未复现实验。

- `SF-2026-ARXIV-2604-21100`（Experimental）：[exact-v1](https://arxiv.org/html/2604.21100v1) §2.3/3.1–3.5/4.1/4.3/E.3，Daily 2026-04-24。采用在线 ridge Gram inverse→有条件两端预条件等价→对角近似改变执行与结论的分支；340M/1B任务退步和额外统计成本保留，不推广为通用稳定或服务收益。root 必要 source→现有 owner 采用核、实际正文及相邻衔接写后非作者复核均通过；未复现实验。
- `SF-2026-ARXIV-2604-21215`（Experimental）：[exact-v1](https://arxiv.org/html/2604.21215v1) §2.1–2.3/4–7/E.4，Daily 2026-04-24。同层 output-derived persistent KV 与当前 input temporary KV 分权，仍逐 token 增长且有时间依赖；不当作固定容量 state 或通用推理加速。root 必要 source→现有 owner 采用核、实际正文及相邻衔接写后非作者复核均通过；未复现实验。

- `SF-2026-ARXIV-2604-14339`（Experimental）：[exact-v1](https://arxiv.org/html/2604.14339v1)，Daily `2026-04-17`。采用§2.2–2.4/§3.1/3.6–3.7/Table10的同内容/mask、suffix index扰动与standard stop-gradient teacher一致性；非内容重排/teacher必真、额外forward/wall-clock非token匹配及NoPE/permutation退步保留。复用 `V3_ORDINARY_TEN_THREE_INDEPENDENT_AUDIT.md` §7及root当前必要采用PASS；本次root顺读真实完整正文及相邻交接写后PASS（14591歧义修后再次读句通过），未复现实验，不预支日级Gate。
- `SF-2026-ARXIV-2604-14191`（Experimental）：[Attention to Mamba v1](https://arxiv.org/html/2604.14191v1)，Daily `2026-04-17`。采用§3.1–3.2/§4/Table1–2/Implementation的normalized-linear中间算子→SSM初始化→受控解锁，input/output embeddings冻结；非softmax精确等价/保留attention、state/serialization成本与能力退步保留。复用 `V3_ORDINARY_TEN_THREE_INDEPENDENT_AUDIT.md` §4及root当前必要采用PASS；本次root顺读真实完整正文及相邻交接写后PASS（14591歧义修后再次读句通过），未复现实验，不预支日级Gate。

- `SF-2026-ARXIV-2604-09670`，Experimental：[exact-v1](https://arxiv.org/html/2604.09670v1) §2.1–2.3、§4.1–4.3、Discussion、A.3/A.5.12。采用访问、竞争表示和读出分离的受限解释；10模型non-thinking、字母N-back、多轮chat，五模型answer-position SVD方向干预，逐model/负载取best sweep是乐观存在性证据，不证明固定线上controller或自然语言通用收益。跨模型下游相关不作因果。apr02必要源/实际owner对照及实际两段写后复核通过，未复现实验。

- `SF-2026-ARXIV-2604-07815`（Status: Experimental）：[官方 PDF v1](https://arxiv.org/pdf/2604.07815v1) §4.1–4.2 支持当前 coarse/上一轮候选内 fine selection、增量 KV 预取与量化索引。§5 的 block size=64、128 blocks，fine budget=512/1024/2048；Qwen3-8B/14B、GLM-4.7-Flash 的质量结果不能替代 exactness。GLM RULER 有四任务因 harness 异常未测；offloading 对照包含 batch 6 对 full-attention batch 1，不作为纯流水化因果增益或生产 SLO 证据。本文的失效检测/fallback 是系统设计建议，不是作者已验证机制。

- The Attention Within（Status: Experimental）：[arXiv:2609.17997v1](https://arxiv.org/html/2609.17997v1) 的 §II–V 在 continuous-time Mamba-2 depth dynamics 与 PoE/positive-definiteness 假设下分析 consensus equilibrium，§VI 检查 fixed/time-varying weights 和 output gate；不证明实际离散网络、训练过程、所有输入或任务质量必然收敛，output gate 只支持可观测范围与 state convergence 分离。

- [Momentum DeltaNet](https://arxiv.org/html/2605.05838v1)（Status: Experimental）：400M/1.3B 结果支持二阶 recurrent update 与 chunk-parallel formulation；未验证 7B+、TP 或生产 Serving。

- Prefix Sliding（task prefix + recent reasoning window；Status: Experimental）：
  https://arxiv.org/abs/2608.26070v1

- Flux Attention（prompt-conditioned layer routing；Status: Experimental）: https://arxiv.org/abs/2604.07394
- SinkTrack（adaptive dual-track context anchor；Status: Experimental）: https://arxiv.org/abs/2604.10027

本轮联章 Review 明确了 MoE 的参数容量轴与 Long Context 的序列容量轴，并补齐 Part II → Part III → Part IV 的过渡。既有 FlashAttention、Ring Attention、ShadowKV 与 RAG 内容保持不变。后续新增任何长上下文方法，都应先标注它改变位置、pair compute、KV bytes、memory hierarchy 还是 working set。

SRLM 的实验性结果用于补足 programmatic Context interaction、candidate-program state 与 selection/acceptance 分层；正文不保留作者模型排名、相对增益或把 verbalized confidence 解释成 calibrated uncertainty。

Primary-source 校验入口：

- Tri Dao et al., "FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness", 2022: https://arxiv.org/abs/2205.14135
- Ofir Press, Noah Smith, Mike Lewis, "Train Short, Test Long: Attention with Linear Biases Enables Input Length Extrapolation", 2021: https://arxiv.org/abs/2108.12409
- Joshua Ainslie et al., "GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints", 2023: https://arxiv.org/abs/2305.13245
- Hao Liu et al., "Ring Attention with Blockwise Transformers for Near-Infinite Context", 2023: https://arxiv.org/abs/2310.01889
- Nelson F. Liu et al., "Lost in the Middle: How Language Models Use Long Contexts", 2023: https://arxiv.org/abs/2307.03172
- Hanshi Sun et al., "ShadowKV: KV Cache in Shadows for High-Throughput Long-Context LLM Inference", 2024: https://arxiv.org/abs/2410.21465
- MiniMax et al., "MiniMax-01: Scaling Foundation Models with Lightning Attention", 2025: https://arxiv.org/abs/2501.08313
- Songlin Yang et al., "Gated Delta Networks: Improving Mamba2 with Delta Rule", 2025: https://arxiv.org/abs/2412.06464
- Ali Hatamizadeh et al., "Gated DeltaNet-2: Decoupling Erase and Write in Linear Attention", 2026（Status: Experimental）: https://arxiv.org/abs/2605.22791
- Klaus Greff et al., "LSTM: A Search Space Odyssey", 2015: https://arxiv.org/abs/1503.04069
- Zihan Qiu et al., "Gated Attention for Large Language Models: Non-linearity, Sparsity, and Attention-Sink-Free", 2025（Status: Experimental）: https://arxiv.org/abs/2505.06708
- Jingyang Yuan et al., "Native Sparse Attention", 2025: https://arxiv.org/abs/2502.11089
- DeepSeek-AI, "DeepSeek-V3.2", 2025: https://arxiv.org/abs/2512.02556
- Ali Behrouz et al., "Titans: Learning to Memorize at Test Time", 2025: https://arxiv.org/abs/2501.00663
- Ali Behrouz et al., "It's All Connected / MIRAS", 2025: https://arxiv.org/abs/2504.13173
- Fast-weight Product Key Memory（Status: Experimental；sparse inference-time mutable state）:
  https://arxiv.org/abs/2601.00671
- Sparse Delta Memory（parametric `M_0` / request-owned `M_t` 与 iso-FLOP capacity；Status: Experimental）:
  https://arxiv.org/abs/2607.07386v1
- Linear Attention Architectures（cross-layer routing basis alignment；Status: Experimental）:
  https://arxiv.org/abs/2607.07953v1
- Zhichen Liu et al., "LiveMem: Maintaining Memory State Continuity in Long-Running LLM Inference", arXiv v1, 2026（Status: Experimental）: https://arxiv.org/abs/2608.02515
- HALO / HypeNet（dense checkpoint 到 hybrid recurrent-attention state 的受限迁移案例；Status: Experimental）: https://arxiv.org/abs/2601.22156
- Mergeable Aggregation State（模型生成可合并代数状态，替代把全部中间历史重新放回 prompt；Status: Experimental）:
  https://arxiv.org/abs/2607.26448v1
- Recursive Language Models Meet Uncertainty（Status: Experimental）: https://arxiv.org/abs/2603.15653
- Density-aware Soft Context Compression（Status: Experimental；density proposal 与 decoder contract）:
  https://arxiv.org/abs/2603.25926
- HySparse（full-layer-owned global selector/KV + layer-local SWA；Status: Experimental）: https://arxiv.org/abs/2602.03560
- LycheeDecode（retrieval-head refresh 与 sparse-head index reuse；Status: Experimental）: https://arxiv.org/abs/2602.04541
- Prism（RoPE-aware spectral block selection；Status: Experimental）: https://arxiv.org/abs/2602.08426
- Gated Recurrent Memory（write admission 与 exit gate；Status: Experimental）: https://arxiv.org/abs/2602.10560
- LycheeMemory（compressed KV memory bank；Status: Experimental）: https://arxiv.org/abs/2602.08382
- MiniCPM-SALA（sparse/linear hybrid 与 staged conversion；Status: Experimental）: https://arxiv.org/abs/2602.11761
- HiLS-Attention（forward-coupled hierarchical sparse selector；Status: Experimental；不证明字面意义的无限上下文）: https://arxiv.org/abs/2607.02980v1
- MiniMax Sparse Attention（selector gradient ownership 与 KV-outer block execution；Status: Experimental）:
  https://arxiv.org/abs/2606.13392
- REFINE（fast-state objective horizon；Status: Experimental）: https://arxiv.org/abs/2602.16704
- 2Mamba2Furious（higher-order recurrent state；Status: Experimental）: https://arxiv.org/abs/2602.17363
- Memory Caching（growing compressed checkpoints；Status: Experimental）:
  https://arxiv.org/abs/2602.24281
- TTT with KV Binding（test-time update as conditional linear-attention state；Status: Experimental）:
  https://arxiv.org/abs/2602.21204
- `SF-2026-ARXIV-2604-20915` — [Absorber LLM v1](https://arxiv.org/html/2604.20915v1)，§3.1–3.3/Eq2–6/Alg1–2、§4.1–4.2、§4.6.2–4.6.3；有限后续 hidden-state 对齐，冻结 teacher/更新学生依 Alg1 区分，不沿 §3.2 符号不一致。source→owner 非作者 apr02 通过；实际正文写后待 root 核验；未复现实验，precision/并发/SLO 未披露。

### Daily integration evidence trace

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22874` — Jun24补Jun23；exact-v1 §2/setup/4.2–4.3/5.2–5.3/Limitations必要，2+1+2=5。唯一owner MODEL-LONG-CONTEXT，本章NSA后已实际采用loss支集→selector shape→mass-budget消费边界；保block-max非token质量、完整backbone KV+附加cache、dense Prefill/only sparse Decode、量化延迟反退及全部费。root R6必要Source/actual owner/最小PRE通过，已按窄位保存；actual POST另记，不预DAY。未核代码/复现。

#### Source-specific Review notes

- SF-2026-ARXIV-2606-25156: `arXiv:2606.25156v1`; exact-v1 URL=`https://arxiv.org/html/2606.25156v1`; Method=`https://arxiv.org/html/2606.25156v1 — §3 Methodology; Polar Attention; Gated-Delta Memory`; Evaluation=`https://arxiv.org/html/2606.25156v1 — §4 Experimental Setup; §5 Results, Tables 1–4`; Non-proof=`369.72M非embedding参数、2K训练、至64K的五digit greedy per-digit命中；100configs不是重复seeds，不证明整条精确检索、任意长度不变或普遍外推，原softmax/GDN/较短context仍是共存点。`; Artifact=`https://github.com/kreasof-ai/atma`（未核代码或复现）。旧注不受支持口径及定点纠正见Daily2026-06-26补查canonical。

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-25342**：Primary `arXiv:2606.25342v1`；Method `https://arxiv.org/html/2606.25342v1 — §Parametric Attention and Lifelong In-Context Learning formulation`；Evaluation `https://arxiv.org/html/2606.25342v1 — §Experiments; Lifelong sequence results`；未证明边界 `https://arxiv.org/html/2606.25342v1 — §Discussion; finite-memory and task-family limitations`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-15378:start -->
- `SF-2026-ARXIV-2606-15378` — Daily `2026-06-14`；primary `arXiv:2606.15378v1`；Books review `books-review:SF-2026-ARXIV-2606-15378`。

  **已吸收的语义增量：** hybrid architecture 中 efficient attention 主要塑造 optimization，而长程 retrieval 仍主要由 full-attention layers 承担；ratio 与 positional treatment 应按该分工设计。
<!-- daily-books-trace:SF-2026-ARXIV-2606-15378:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16310:start -->
- `SF-2026-ARXIV-2606-16310` — Daily `2026-06-16`；primary `arXiv:2606.16310v1`；Books review `books-review:SF-2026-ARXIV-2606-16310`。

  **已吸收的语义增量：** MLA 的 post-projection QK RMSNorm 可拆成可吸收的静态权重与每 token/group 动态标量，从而保留 latent KV decode path
<!-- daily-books-trace:SF-2026-ARXIV-2606-16310:end -->


<!-- daily-books-trace:SF-2026-ARXIV-2606-21803:start -->
- `SF-2026-ARXIV-2606-21803` — Daily `2026-06-20`；primary `arXiv:2606.21803v1`；Books review `books-review:SF-2026-ARXIV-2606-21803`。

  **实际采用：** 上述Daily日期仅保原provenance；本次Jun23自然日补查在“先定义写入目标”正文写入已观察下一位置hidden target、exclusive chunk与ridge推理solver分责，R39 PRE后实际保存；未核实现或复现，写后状态只以后到canonical为准。
<!-- daily-books-trace:SF-2026-ARXIV-2606-21803:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-02980:start -->
- `SF-2026-ARXIV-2607-02980` — Daily `2026-07-07`；primary `arXiv:2607.02980v1`；Books review `books-review:SF-2026-ARXIV-2607-02980`。

  **已吸收的语义增量：** 新增证据边界：Teacher-distilled selection keeps dense attention as semantic owner; a coexisting branch can put an approximate chunk-mass selector directly into hierarchical forward attention so next-token loss trains selection. This improves ownership alignment but adds landmark/query calibration, position-rule coupling, selector misses, union overfetch, continued-training cost and specialized sparse kernels; it remains an approximation rather than exact full attention. 该 delta 已进入 `books/part-02-model/22-long-context.md#L247`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-02980:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-07386:start -->
- `SF-2026-ARXIV-2607-07386` — Daily `2026-07-09`；primary `arXiv:2607.07386v1`；Books review `books-review:SF-2026-ARXIV-2607-07386`。

  **已吸收的语义增量：** 新增证据边界：Sparse Delta Memory replaces a fixed dense recurrent matrix with an explicit N-by-d memory table. Product keys choose a small write set and read set, and a gated delta rule changes only selected slots. Increasing N expands addressable state without increasing per-token arithmetic proportionally, but the physical table grows and leaves fast on-chip memory. 该 delta 已进入 `books/part-02-model/22-long-context.md#L374`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-07386:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-07953:start -->
- `SF-2026-ARXIV-2607-07953` — Daily `2026-07-10`；primary `arXiv:2607.07953v1`；Books review `books-review:SF-2026-ARXIV-2607-07953`。

  **已吸收的语义增量：** 新增证据边界：A common recurrent form exposes where DeltaNet/GDN/Kimi-like architectures differ in decay, update and gating rather than treating names as incomparable systems. Cross-layer error routing fails when a write residual is injected into a basis that does not share its representation; CLVR first projects the write value into an aligned hidden stream, making the added route semantically compatible. 该 delta 已进入 `books/part-02-model/22-long-context.md#L180`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-07953:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607.26448:start -->
- `SF-2026-ARXIV-2607.26448` — Daily `2026-07-30`；primary `arXiv:2607.26448v1`；Books review `books-review:SF-2026-ARXIV-2607.26448`。

  **已吸收的语义增量：** 新增证据边界：The model emits compact mergeable aggregation state so set-like queries can be combined without serializing every intermediate value back through the prompt. This trades exact raw-history access for algebraic state semantics, merge correctness and task-specific operator support; it fills a gap between token context and externally executable aggregation. 该 delta 已进入 `books/part-02-model/22-long-context.md#L529`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607.26448:end -->

<!-- daily-books-trace:SF-2026-PREFIX-SLIDING:start -->
- `SF-2026-PREFIX-SLIDING` — Daily `2026-08-27`；primary `arXiv:2608.26070v1`；Books review `books-review:SF-2026-PREFIX-SLIDING`。

  **已吸收的语义增量：** 当前书稿 diff 已把以下长期机制写入该 owner：永久保留 system/task prefix 与最近 reasoning window，丢弃中间 token；继续 RoPE position 复用 KV，RL 侧用约4×window context、末端 loss mask；并保留边界：LiveCodeBench 旧代码依赖受损；短生成收益小、tool output 可淹没 window；v1 时 repo 只有 README/License，无实现代码。 相邻章节对读：books/part-02-model/21-moe.md#L317;books/part-03-multimodal-world-models/23-multimodal-representation.md#L215。MoE 拥有 conditional compute，Multimodal Representation 拥有 modality identity；token-retention policy 与 context-loss boundary 属于 Long Context。
<!-- daily-books-trace:SF-2026-PREFIX-SLIDING:end -->

- `SF-2026-ARXIV-2512-25026`：[exact v1](https://arxiv.org/html/2512.25026v1) §3.1–3.3句表示/rolling memory/不detach及训练stream curriculum，§4.1–4.4和Table1，Appendix B/C.1及§5限制。采用visible window与递归training graph/credit horizon分账，不采用规模拟合、通用速度或reversal-curse已解决的宣称。必要原源、限定命题及实际正文/邻接已由root非作者复核通过；未运行代码或复现实验。

- `SF-2026-ARXIV-2512-23862` — Daily `2026-01-02`；[Probing the Limits of Compressive Memory exact-v1](https://arxiv.org/html/2512.23862v1) §3.1–3.5、§4–5/Table1及§6–9限制。7分只采用retrieve-before-update/gate使用与有效远程retrieval分界、真实训练支持与padded length、LR对照不一及FT depth失败；不由0.4%>8192倒推全部≤1024，不采单depth提升为全位置或硬件保证。必要精度BF16/needle累积FP32，硬件/总成本未披露、未复现；必要原源、具体owner及实际正文/邻接写后已由root非作者复核通过。

- `SF-2026-ARXIV-2512-23966` — Daily `2026-01-02`；[LoZA exact-v1](https://arxiv.org/html/2512.23966v1) §1 Calibration/Training、§2–3及Table1。6分具体gap深入，采用end-of-midtraining校准选布局再rewind/retrain的身份分账；50% MLA替SSA、1sink+7×128只限稀疏层，540B token/后训练及LongEval退步保留，不授整网固定成本、免费转换或无损。未复现实验；root必要原源与具体owner写前通过，root实际正文800、780–811邻接及1257末注非作者写后复核通过，日级Gate待验。

- `SF-2026-ARXIV-2601-07832` — Daily `2026-01-14`；[MHLA exact-v1](https://arxiv.org/html/2601.07832v1) §4.1–4.3 Eq3–5、Table1及必要视觉/视频、块数对照，AppC仅定位隔离边界。原6分具体缺口深入，只采用block-summary bank与learned blockmix、O(Nd²+M²d²)/O(Md²)成本条件，不授动态router、普遍满rank/线性、AR causal/cache精确性或冲突NLP人口的质量结论。未核实现或复现实验；root必要原源和实际owner写前通过，jan01_v3实际顺读545–583正文/邻接及1263源注，非作者写后通过；不等日级Gate。

- `SF-2026-ARXIV-2602-06283` — Daily `2026-02-10`；[SOCKET exact-v1](https://arxiv.org/html/2602.06283v1) §4/Algo1–3、§5关键假设/Lemma5–6、§6及AppD。2+2+2=6，具体selector gap与理论实践冲突深入；只采用hard-key/soft-query graded rank与全部N扫描成本，不采用冲突最终weight配方、angular-kernel theory对practicalTopK softmax exactness或单层速度对E2E保证。有限质量反侧/AVG分母、模型口径与metadata成本保留；未核实现/复现。root必要源/owner写前通过并授窄锁，实际两段+末注已写，root 已实际顺读两段正文、前后交接与末注，非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2602-12021` — Daily `2026-02-14`；[exact-v1](https://arxiv.org/html/2602.12021v1) §2–3/Prop1、§6–7、AppE。只采用时间 companion/块内 mixing 与输入+状态联合 row-L1 的有界前向条件，保留非零初态、m³ scan、状态预算及质量反退；不授梯度或收敛保证。 root 必要源/具体 owner PRE 通过并授单文件两段窄锁；实际两段正文、前后邻接与本末注经 root 非作者 POST 通过，窄锁释放；已落实。未运行代码或复现实验，非日级 Gate。

- `SF-2026-ARXIV-2602-15257` — Daily `2026-02-19`；[Long-context visual documents exact-v1](https://arxiv.org/html/2602.15257v1) §3–5/Table1–7/AppendixA.1。2+2+2=6，page-identity train/infer一致性差额深入，344K窗口与336页分清；merged artifact、resolution/budget混杂、recursive54.5vs57.0反侧及评价版本改变保留。Ch66评价owner不重复推导；root必要源/owner PRE通过，root已实际核正文/完整邻接及末注，非作者POST通过，窄锁释放，未核代码或复现。

- `SF-2026-ARXIV-2602-13680` — Daily `2026-02-18`；[AllMem exact-v1](https://arxiv.org/html/2602.13680v1) §3.2/Fig.2、§3.3、§4–5。2+2+2=6，具体 norm 对象/时序差额深入；采用先读旧 unnormalized fast weights、再 memory weight normalization、最后 chunk update，不是 readout norm 或已核 clipping 实现。冻结迁移范围、局部精度反侧、momentum 下标争议及 FLOPs/cache 非 SLO 边界保留；未核代码或复现。root必要源/owner PRE通过并授Ch22窄锁，实际两段、完整邻接与末注非作者POST通过，锁释放；日级未验收。

- `SF-2026-ARXIV-2602-16839` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.16839v1) §3/Eq2–4与§4必要反侧。2+2+2=6，forward stream-state具体差额深入；Qwen3B/7B配置冲突性能隔离，不授全pipeline常数/无限容量；reset/provenance为明确工程边界。root必要原源/actual owner PRE通过并授窄锁，作者实际正文/完整邻接/末注已顺读，root非作者实际正文/完整邻接/末注POST通过，窄锁释放；未核实现或复现，非日级验收。

- `SF-2026-ARXIV-2602-21454` — Daily `2026-02-27`；[When Learning Hurts exact-v1](https://arxiv.org/html/2602.21454v1)。2+1+3=6，pole collision的Hessian病态与forward稳定分开；有限无噪识别/固定basis表达代价与learned回退近文，不将κ(Wrec)作loss曲率或宣全RNN不可学。root必要源/actual owner PRE通过并授单段窄锁；作者实际正文/完整邻接/自身末注已顺读，root非作者已实际独读正文/完整邻接/自身末注，POST通过，窄锁释放，未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-22719` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22719v1) 必要blocks23–55/57–61/71–101/263–276/300–311；2+1+3=6，entropy/消融/gain选择分责与独立bundle费用差额深入。fresh非原prepared作者必要原证/actual owner PRE完成，身份/精确v1/命题未变结果复用；获Ch22窄锁，人口、成本口径反侧及原递推回退近正文，作者已实际顺读正文/完整邻接/自身末注，root非写入者实际独读正文/完整邻接/自身末注POST通过，窄锁释放；未核实现/复现，非日级。

- `SF-2026-ARXIV-2602-23201` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23201v1) 必要blocks20–43/44–74/86–103；2+1+2=5，instruction-conditioned write/read及排除probe差额深入，synthetic/retention/test-ood择优反侧与费用近文。root窄准入通过，fresh非原packet作者必要原证/actual owner PRE完成并获Ch22锁；作者实际正文/完整邻接/自身末注已顺读，root非写入者实际独读正文/完整邻接/自身末注POST通过，窄锁释放；未核实现/复现，非日级。

- `SF-2026-ARXIV-2602-08426` — Daily `2026-02-11`补查；[Prism exact-v1](https://arxiv.org/html/2602.08426v1) §3/4/8/9；2+1+2=5，RoPE下pooling的频率衰减与重叠band/RMS校准具体差额深入。近稳定内容条件、dead-zone噪声、Top-P union与真实density近正文；不授互斥频带、信息复原或dense exact。RULER128K Llama72.75<77.77、Qwen72.65<75.09，5.1×仅H100 attention prefill、20%仅selector workspace；B64 selector约22ms>B128约9ms。root实际必要Source与owner完整邻接/PRE通过并授本一段及自身末注窄锁；作者实际正文与完整局部顺读，root非作者实际343–365完整邻接、新352及1355自身末注POST通过，窄锁释放。未核实现或复现，不授DAY。

- `SF-2026-ARXIV-2602-11852` — Daily `2026-02-14`补查；[ProtoT exact-v1](https://arxiv.org/html/2602.11852v1) §3/4/5/6，2+2+2=6，固定 prototype EMA/mass 读写差额定点深入。只采 past-only read-before-write 与容量分责，不授可命名概念即 faithful reasoning、PMR 全局稳定、无限召回或端到端加速；234.9M/L12/h512 质量、ctx1024→2048 PPL80.5→81.9、BF16短ctx训练反退与单H100/b1长ctx交叉点限定。root/reviewer必要Source及actual owner/邻接PRE通过，root授两段+本人末注窄锁；作者已写并顺读完整邻接，review_20260214已实际独核新正文、完整邻接与本末注，非作者actual POST通过，root释放窄锁，不授DAY。未核artifact/复现。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2602-12204` — Daily `2026-02-14`补查；[CRAM exact-v1](https://arxiv.org/html/2602.12204v1) §2/4/6–9，2+2+2=6，真实读取输出→semantic近似与episodic例外接口差额深入。q依当前retrieval、免费无读取gate未成立，DynMSE/Activity反退、probe非causal/attention非总费限定近正文；root actualowner拟文经review_20260214非作者逐字PRE通过，root授一段及本人note窄锁；作者新段/完整邻接/本人note已顺读，非writer实际正文、完整局部邻接及本人末注actualPOST通过，root释放窄锁。不授完整循环router执行recipe、生物因果、实现/复现或DAY。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2603-15590` — Daily `2026-03-18`补03/17；[exact-v1](https://arxiv.org/html/2603.15590v1) §3–4/Limitations/D1–2，2+2+2=6；同head局部窗口与recurrent state、staged转换差额；tolerance非全行为、STEM/NIAH反側、teacher/迁移与微测非生产SLO边界近正文，merge责任只交接Ch28。review_mar17_18必要Source与actual owner/逐字PRE正式通过，root授本两段及本人注窄锁；作者实际写入，review_mar17_18非writer实际完整Ch22 907–947正文邻接及1369–1382本人注回对原证/PRE，POST局部通过，不授DAY。未核artifact或复现实验。

- `SF-2026-ARXIV-2603-12938` — Daily `2026-03-17`补03/16；[ThinkStream exact-v1](https://arxiv.org/html/2603.12938v1) §3–6/Eq1–7/Tables1–7/A.1–A.2/B–D，PDF p23–24恢复因果数据prompt。只采用视觉窗口与全部生成文本K/V的反向保留分支，视觉有界不授总缓存常数上界；因果提示非泄漏审计，答案/格式/时间reward非CoT真值，有限预算/反退与全费用近正文，不授无限流实时或安全。未核artifact或复现实验。

- [L2A2603.17484 exact-v1](https://arxiv.org/html/2603.17484v1)：必要§3–4/T1–2、A路由credit、C索引/归一化、D T3–5、E1与F训练/评价定义；采用token调用global/全KV保留/训练credit及原位置执行接口。保任务反退、pruning选择集冲突、A推导与C伪码限制；不采无损、无偏/收敛、完整kernel recipe或生产SLO，未复现。<!-- source-family:SF-2026-ARXIV-2603-17484 -->

- `SF-2026-ARXIV-2603-25340` — [exact-v1](https://arxiv.org/html/2603.25340v1) §3–4/Table1–9；仅采用私有码编解码/生成接口与保真、成本分账。exact重构、模型0.4/0.6B口径及headline速度不采用；表6自由解码/表4–5任务反侧与表9短输入退步保留。未核artifact/复现或生产SLO。

- `SF-2026-ARXIV-2603-26380` — Daily2026-03-31补03-30；[exact-v1](https://arxiv.org/html/2603.26380v1) §3–4/Eqs1–9/Algorithms1–2/Tables2/4与limitations，2+2+2=6。仅 full/SWA 互斥 token-layer 路由/训练监督分支，保完整 KV、双算 CPT/prefill、额外预算与局部反退；不采4×/12×wallclock、质量无损或生产SLO，未核实现或复现。

- `SF-2026-ARXIV-2610-13735` — Daily2026-10-13；[Orthros exact-v1](https://arxiv.org/html/2610.13735v1)§3–5及必要AppA，2+2+2=6，phase-aware双流架构差额深入。保共同训练/fullKV/双流费用、retrieval反侧、needle额外20B CPT与重prefill轻output条件，不授旧checkpoint maskflip、普适decode胜出或KV减容。root必要Source/实际owner/邻接及PRE独核通过，today_institutions已按窄锁写入，作者顺读正文/完整局部邻接与本注；root已实际读正文/完整局部邻接和本注非writer POST通过，六owner窄锁释放；不授DAY。未核代码、复现或生产SLO。

- `SF-2025-GOOGLE-NESTED-LEARNING` — Daily2025-11-08仅补Nov07；[官方Nov07机构披露](https://research.google/blog/introducing-nested-learning-a-new-ml-paradigm-for-continual-learning/)必要L115/120/128/135–140与直接限制，2+2+2=6，具体多模块参数update-rate/context-flow组织差额深入。仅采用Blog最低设计轴；保各模块写入/驻留/相互干扰成本与简单memory、显式历史/检索退路，状态版本/保留重置与跨用户隔离明确为工程推论。未采用后日camera-ready公式/reset分支/性能，不宣paper同日first、无限学习、完全免遗忘或通用Attention替代；未核artifact/复现。Dalton§18必要Source/逐字PRE通过，root实际owner/完整局部读回后授指定两段及本人末注窄锁，Singer实际写入；Dalton§20真实非writer完整正文/邻接/末注POST通过，root实际读回接纳并释放唯一Ch22窄锁，不授整日DAY/FINAL。

- `SF-2026-ARXIV-2604-05030` — Daily2026-04-09补Apr08自然日；[PAM exact-v1](https://arxiv.org/html/2604.05030v1)II/Eq4–7、III/Tables1–5/IV，2+2+2=6。只采complex加性矩阵/共轭读写及decay/protect耦合，保O(T²)训练、单run/质量与吞吐反退/有限capacity/全部费用；不采量子或脑语义、无限记忆/无损kernel或长context恢复保证。root实际必要Source/日期/owner与逐字PRE通过授两段及本人注窄锁；作者已实际写入并顺读完整局部邻接及本人注，root非writer actual完整邻接与本人注POST通过；作者同步注后最终实际读回，窄锁释放。未核代码/复现，不授DAY。

- [exact-v1 07350](https://arxiv.org/html/2604.07350v1) §2.3/Eq4–6、§3.1/Eq7、§4.1–4.2/Fig5/Table1与§5.1；5分标准后为anchor consolidation缺口进一步深入，仅采用importance代理/慢anchor分责，不采真实Fisher、无限保留/硬稳定或action dynamics；必要证据、逐字正文及实际正文/完整邻接/本人注的非作者写后复核通过，未核代码或复现。<!-- source-family:SF-2026-ARXIV-2604-07350 -->

- `SF-2025-XIAOMI-MIMO-V2-FLASH-SINK` — Daily `2025-12-17`补Dec16；[原作者Dec16发布](https://mimo.xiaomi.com/mimo-v2-flash)与[固定release65f0e738报告](https://raw.githubusercontent.com/XiaomiMiMo/MiMo-V2-Flash/65f0e73804b030611b74235ddad9dc4ad1a6a586/paper.pdf)必要p6–8，2+1+2=5。只采无Value分母sink/窗口状态分责，保32B dense而非最终MoE、W128恢复/W512非全胜及regularization假说；不采总KV常数、通用质量/速度或全模型安全保证。MOPD Table7/AppendixB反侧保本日报必要证据，不把已有MOPD/MTP/R3原则再写入。Newton§12/15必要Source/唯一owner/逐字PRE及root当前邻接批准通过；Boyle按root窄锁实际保存一段与本注，Newton§18完整正文/两侧/本人注真实POST通过，root实际读回接纳并释放此窄锁；本次只同步已发生行政状态，未核实现或复现，不授DAY。

- SF-2026-ARXIV-2604-15153 — Daily2026-04-18补Apr17；[K-Token exact-v1](https://arxiv.org/html/2604.15153v1) §3.1–3.3/Eq1–2/Alg1、4.1–4.7/T1–3/Fig5/限制，2+1+2=5。固定K连续输入/输出原token，与私有码重构不同；适配reader/输出loss、辅助curriculum/best3与质量反退、无总SLO近文。独立reader必要Source/root接纳/date有效，作者actual owner比较，A35逐字PRE通过并获指定窄lease，正文/本人注已保存，root实际正文/完整邻接/本人注POST通过，窄lease已释放；未核artifact/复现。

- `SF-2026-ARXIV-2604-18199` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.18199v1)必要Source与本日SUP有效，原分6，具体接口差额必要深入。仅采用上述条件机制，支持/直接反侧与全费用近正文，不授一般无偏、真值、无损、安全或SLO。root实际owner/逐字PRE及保存正文、完整两侧与本人注POST均通过，窄lease释放；作者行政同步并实际读回；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2610-22067` — Daily2026-10-17窗10-16；[exact-v1](https://arxiv.org/html/2610.22067v1) §3–5.5/结论必要，2+1+2=5。只采固定长度后的scope/dispersion/dependency depth分测，保自动扩展证据/答案辅助图、population与去SciTrek反侧、非内部CoT/普适因果及标注评价全费。root实际必要Source/具体owner及最小PRE通过并授单段/本人注；作者已保存并自读，root实际正文/完整直接两侧/本人注POST通过。未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2506-22978` — Godel，Daily2025-07-02补Jul1；[exact-v1](https://arxiv.org/html/2506.22978v1)§2–3/Limitations/B/C/F–H必要，2+2+2=6。只采composition/mask/同步consumer取舍；保PPL上界/单prefix近似、银树额外输入、8/16下游筛选与全部结构/搜索费，不采一般句法压缩普胜。未看像素/核实现/复现；接口绑定和回读退路为项目推断。Newton§80已实际完成本新增全文、完整两侧及本人注的非writer POST，通过即生效并释放指定单段；未作整日DAY。

- `SF-2025-ARXIV-2507-06415` — Godel，Daily2025-07-11补Jul10；[exactv1](https://arxiv.org/html/2507.06415v1)§2–3/Eq3–5、4.1–2/5.3/B/C必要域，2+1+2=5。仅N写入/T元梯度窗口/读取与reset分责，不采全比例配方、无损长度或速度保证。supporting-facts目标不同、TGU近似/优化器/状态及完整费保留；未看图像/核代码/复现，项目回退与版本绑定是推导。Newton8/10实际必要Source/具体owner/逐字PRE通过，已按root精确窄位保存，Newton§19已实际完整新增/两侧/本人注非writer POST通过，指定单段已生效释放；不授整日DAY。

- `SF-2025-ARXIV-2507-06457` — Godel，Daily2025-07-11补Jul10；[exactv1](https://arxiv.org/html/2507.06457v1)3–5/Tables2–6，2+1+2=5。只采standalone/hybrid选择对象与六项下游零样本均值/recall分责；同family选ratio/小模型2K/observational非ablation、Table5非单调及全费限定，不采通用3–6比例/三机制因果或速度。未看图像/核代码/复现；联合回验/回退为项目推导。Newton12/13实际Source/具体owner/PRE通过，按root协调保存收紧单段，Newton§19已实际完整新增/两侧/本人注非writer POST通过，指定单段已生效释放；不授整日DAY。

- `SF-2025-ARXIV-2507-01652` — Noether，Daily2025-07-04补Jul3；[exact-v1](https://arxiv.org/html/2507.01652v1)§3–4/Eq7–12/Alg1/Tables1–4必要，2+1+2=5，二维布局/gate位置与state保留非reset小gap深入；不采完整f_t/kv_t或边界索引recipe、真实二维恢复/全胜与通用加速。保precision/FID反退、固定维复杂度和全费；未看图像/核实现/复现。Ohm118必要Source/121正式采用与逐字PRE通过，root已协调本精确单自然段/独立marker/本人注；已真实保存，Ohm128一次实际完整新增/完整直接两侧/本人注非writer POST通过，依root协调授权生效并释放本精确位，不授DAY。

- `SF-2025-ARXIV-2507-06607` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.06607v1)作者§2/3.2/3.4/4/Table5/H/Table8/J/G必要配置，Newton73追加§3.1/3.3/F/G实际层有效复用，2+2+2=6。只采compact readout/共享全局KV与receiver布局身份，不授全模型O(1)、精确recall/norm单因果或随机权重速度下的生产质量SLO。保代价/反退，未读全证明/像素/代码或复现，binding/回退为项目推导；Newton73/79必要Source/6分与逐字PRE通过；root已协调本指定单段/独立marker/本人注，已按稿真实保存，Newton86一次实际完整新增/完整直接两侧/本人注非writer POST通过，已生效并释放指定窄位；不代整日DAY。

- `SF-2025-ARXIV-2507-00715` — Boyle，Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.00715v1)§2–4/6/T1–3/AppA.1–A.6/T4–7必要，2+1+2=5，Ch22浅层完整历史→深层register交接gap深入。仅采可见性/逐层KV与训练reader合同，保prefix因果、统计非必要性、FLOPs/缓存口径、maxbatch/beam/质量反退和全费；未看全部图、核实现/复现，不授原函数无损或生产加速。更早May30软件artifact和Aug3出版各有有限原件，不把它们当论文首次或抹去早artifact；root67已实际必要v1/七表及三个artifact原件，Source/事件角色/5分/当前gap与70.1逐字PRE通过并授指定单段/本人注；作者已真实保存并self-read完整直接两侧/本人注，root70已实际完整新增/完整直接两侧/本人注非writer POST及限定两层diff-check通过，本指定窄位生效释放；不代整日DAY。

- `SF-2026-ARXIV-2605-15913` — exact-v1§2–7/Eq1–3/T1–6/A/B/T7/C/D必要域由readerR111唯一原证、作者完整消费，2+2+2=6。只nextcut→前cut语义分段/fullteacher→sink-maskdropout-KL/CEgap词位适配；保全局position与cache身份、T3/4/5反退/均值口径、至少双teacher费用，时长降26%非吞吐增26%/未核全SLO，未授实现/复现或后版。

- `SF-2025-ARXIV-2509-04897` — Carson继任Noether，Daily2025-09-09补Sep8；exact-v1 §2.1/2.3/2.4.4/T6、3.1、4.1–4.2/T13–16必要域及Ohm17校准，Source/六分/具体owner/逐字PRE复用Ohm26，2+2+2=6。只保SSM而扩大SWA支路/位置与CPT联合适配；窗前Feb25模型release与Sep8 report分责，保checkpoint选择、亲代费用、任务/量化反退，不授纯Transformer转换/全部回读/净SLO。未核代码/复现；root本次授本单段/独立marker/本人注，已真实保存，Zeno33一次实际完整新增/完整两侧/本人注非writer POST通过，本指定位生效释放；仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-24869` — Daily2026-05-27补May26，exact-v1 §2/§3.1/§4.2–4.3必要域与root R37独核复用，2+2+3=7；hidden-key寻址/训练替代梯度分责gap深入。保静态参数表非在线历史/KV/Agent memory、one-bit surrogate非真梯度、容量/active参数与prefill快decode慢反侧及全费。未核代码/复现，不授全场景质量或Serving SLO；root已授容量合同后/MemoryAthena前唯一两段＋本人注，作者实际保存并顺读完整新增和两侧，root已实际完整新增/完整直接两侧/本人注POST通过，指定窄位生效并释放；仅同步既成状态，不预日级验收。

- `SF-2026-ARXIV-2605-28769` — Daily2026-05-29补May28；精确v1必要方法/评价/反侧与实际owner差额见SUP_SOURCES A7。root必要Source与具体完整邻接通过并授本窄写＋本人注；作者已保存，root已实际完整新增、完整直接两侧与本人注唯一非writer POST通过，窄位释放；不预DAY。仅采正文限定机制，未核无关附件/代码或复现实验。

- `SF-2026-ARXIV-2605-31163` — Daily2026-06-02补Jun01；精确v1必要定义/支持和关键反侧见本日SUP，原7深入；只采用正文窄命题，不授全定理/无损或实用普遍保证。root R53实际必要Source/当前owner/原PRE通过并授本原单段/本人注，现已真实保存root R54已真实完整新增/完整直接两侧/本人注POST通过，指定窄位释放，未核可选实现或复现，只同步既成事实，不预DAY。
- `SF-2026-ARXIV-2610-25919` — Daily2026-10-21补Oct20；oct21_resume_core_author B-R11必要Source/actualowner/完整PRE原样通过，root授精确单段+本人注。作者已真实保存并完整自读新增/完整直接两侧及本人注，core B-R26唯一非writer actualPOST已通过，窄位生效释放；仅行政同步既成事实，不第三核。未核代码/复现，不授DAY。
- `SF-2026-ARXIV-2610-25621` — Daily2026-10-21补Oct20；oct21_resume_core_author B-R24必要Source/actualowner/完整PRE原样通过，root授精确单段+本人注。作者已保存批准稿并自读完整邻接/本人注；独立复核者B-R30一次actualPOST通过，窄位生效释放，仅行政同步不第三读；未核代码/复现，不授DAY。
- `SF-2026-ARXIV-2610-25250` — Daily2026-10-21/Oct20；B29必要原源/actual owner/完整最小PRE已由独立复核者B-R37通过，依root精确窄授保存原批准单段。采用边界与反侧/全部费用保正文，不授通用保证或实现/复现。作者已自读实际完整新增/完整直接两侧/本注；独立复核者B-R42一次actualPOST通过，窄位生效释放，仅行政同步不第三读，不授DAY。
- `SF-2026-ARXIV-2610-25317` — Daily2026-10-21/Oct20；C08 exact-v1必要域、与21553定点去重及实际Ch22/fullPRE已由core B-R43原样通过；依root既授Lngram完整两段后/MemoryAthena前保存原单段。保production首token与controlled组合/independent-null及floor分账、全费与原backbone退路；未核实现/复现。作者新增/完整两侧/本注已实际自读，core B-R44唯一actualPOST通过，窄位生效释放；本注仅行政同步不第三读，不授DAY。

- `SF-2026-ARXIV-2605-31367` — Daily2026-06-02补Jun01，jun02_supp_author_a；[exact-v1](https://arxiv.org/html/2605.31367v1)§3–6/B4，2+2+2=6，具体owner差额深入。原作者必要Source/完整PRE有效层已实际消费，root本轮R61必要Source/actualowner/原PRE独核通过并重新授指定单段/唯一marker/本人注；按原稿实际保存。只采条件A/B递推访问图与未来缓存资格，保input-dependent系数/conditioning、稀疏原图仍O(n)驻留、cache-efficient质量损失及native quadratic solve，不授理论复杂度为实测净加速。作者完整新增/直接两侧/本人注已自读，root R62唯一非writer POST已通过生效释放；本注仅行政同步，不第三研究/写后，未核实现/复现，不预DAY。

- `SF-2025-ARXIV-2509-10406` — Carson，Daily2025-09-16补Sep15BJT；Zeno94首必要准备，本人REPAIR57一次离线实际采用exact-v1 §3–7/Alg1–5/T1–4/AppA与notice，2+2+2=6。只Q/K分簇、query簇专属远端矩摘要/残差修正与因果分块合并；保未加权covariance的精度退让、短context反慢/多簇更贵、小模型单全局层与全费，不借后版大规模或免训练成果，不授dense等价/原梯度/净加速。未核像素/代码或复现；Zeno102原三项PRE通过，root本轮fresh授本精确位，Carson按原三项实际保存；root后到临时接写未执行、没有第二writer，Zeno108唯一实际nonwriter完整POST通过，I10生效/位释放，未DAY。

- `SF-2026-ARXIV-2606-15678` — Daily2026-06-17补Jun16；root§52唯一首次必要§4/7–10/Limits复用，原2+1+2=5，仅fixedrandomreservoir/readout、additive-v-prefix与carry/reset/emitmetric具体差额。保早晚配置叙述/GRUcontrol、容量量化/LR共因、silentbias与falsepositive、全部训练/持续tick费用，不授TC0/agency/stockHF或生产SLO；未核实现/复现。root§56整体必要/actualowner/逐字PRE通过并窄授；作者已真实SAVE，root§58已唯一实际完整POST通过，本指定窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2510-09608` — Daily2025-10-14补Oct13，exact-v1§2–3/T1–6/§5/A2，2+2+2=6，双侧boundedcache与overlap训练具体gap深入；保非全历史等价、judge/有限体育人口、VideoMME持平/窗口反侧和全部费用，未核代码/图曲线像素或复现；整体PRE由Planck R15通过，实际SAVE/完整自读/POST只按本日canonical后到真实层，不由本注预签。

- `SF-2025-ARXIV-2510-12251` — Herschel，Daily2025-10-16补Oct15；消费Cicero R9 exact-v1 §3.1–3.2/4.1–4.3首次必要，2+1+2=5，仅段内relevance/position与跨段交互双层控制差额深入。保causal mask、负logit乘法非普遍抑制、CDF/zero-range未闭、BF16/8A800/greedy32tokens/validation及反退/全费，不授稀疏KV或全任务保证。未第二Methods/代码/复现；PRE/SAVE/fullselfread/solePOST只本日canonical实际层。

- `SF-2025-ARXIV-2510-12026` — Herschel，Daily2025-10-16补Oct15；消费Cicero R19 exact-v1 §2/Alg1/Thm3.3/§4概要/§5首次必要，2+1+3=6，仅label/input非线性门的受限ICL feature统计差额深入。保Gaussian多项式single-index/标准基r子空间、degree2 embedding/diagonal映射/两阶段训练、d相关预训练宽度与人口、12层实验非单层定理；全费，不授任意Mamba固定内存学任意任务。未第二Methods/代码/复现；PRE/SAVE/fullselfread/solePOST只本日canonical实际层。

- `SF-2026-ARXIV-2606-18587` — exact-v1 §2–3/5/T1–4，2+1+2=5深入；仅近原/远逐token bottleneck与共同投影分责，保uniformreduction/规模任务反侧/实际双KV与全费，不采未实现cache节省或净速，未核代码/复现。 sole必要/完整PRE及实际SAVE/fullselfread/独立POST均已通过（本日SUP_REVIEW R42–R64实际层）；仅同步既成状态，不另授DAY。

- `SF-2026-ARXIV-2606-18056` — Daily2026-06-18补Jun17；exact18056v1，消费sole§120必要3–5/T1/B。仅head/layer受约束分配与soft/nonzero/hard三个gate；Eq9非连续E[z]，α>0后真实预算独验，不全familyH。两stage1B+100B同起点/101B基线与BF16/0.6B1.7B/8K披露，SIQA/CN-GEN反退和完整费用保留；硬件/确切window/服务length并发SLO未齐，未核artifact/kernel/复现，原5不变，sole§124完整PRE通过，实际SAVE/selfread，待sole实际POST。

- `SF-2025-ARXIV-2510-20787` — Copernicus，Daily2025-10-25补Oct24BJT；exact-v1 §3/4.1–4.3/AppA，2+2+3=7。只局部右context已生成后的延迟评分、soft训练密度/hard推理cap与pre/postRoPE坐标交接；保4K/0.4B–1.4B检索反退、topb/compaction/重复mask与全部训练状态费，不授无损eviction、任意长度质量或hybridlayer微测等于端到端SLO。未核实现/复现；整体PRE/真实SAVE/完整邻接自读/sole actualPOST仅本日canonical后到真实层，本注不预签。

- `SF-2025-ARXIV-2510-21270`：Daily2025-10-28补Oct27，exact-v1§3–4/B.1/C必要，2+1+2=5。writer支持与sole R5反侧整体消费；仅分段key置换→物理block聚集→保原index因果mask，保GQA/段大小、selector误差/TP与全费，不采dense无损、decode或通用Serving收益。未核kernel实现或复现；PRE/实际SAVE/自读/sole actualPOST仅据本日canonical后到事实。

- `SF-2025-ARXIV-2510-21450`：Daily2025-10-28补Oct27，exact-v1§2–5/B/C.1及D.2必要，2+2+3=7。writer支持与sole R6反侧整体消费；仅非线性联立/Newton/结构化Jacobian并训资格。保三步经验非普律、cell改动、min计时/naive对照、test选参与PPL反侧/全费，不采原dense GRU无损、普遍质量或净Serving收益。HTML日期宏/内部code metadata不作公开日或实现可得性证据，未访问内部code/复现；PRE/SAVE/自读/actualPOST仅据本日canonical真实层。

- `SF-2025-ARXIV-2510-25502`：Daily2025-10-31补Oct30，exact-v1§3.1–3.3/4/T2–3/AppT7–8，2+2+2=6；只整horizon输入资格与跨层末/初state非因果通道，不称层内反扫/recurrence-only/causal streaming等价。保34.69M/2048合成/2M4M5M预算、T7组合/T8shortMASE反退与全费，未核artifact/代码/复现。R29必要及R30全文PRE有效，root授本窄位后实际SAVE；自读与POST据本日canonical真实记录，不预签。

- `SF-2026-ARXIV-2610-35020` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.35020v1) §1/1.1/2/4+B/C/C1/F首次独立必要/date通过，2+2+2=6，author仅读1.1/2.1拟采域与actualowner完整邻接。仅uniformregime angularwidth×normproduct与queryoblivious additiveL2/每独立fixedquery成功≥2/3；有放回/multiplicity权与m>=n full保。Lower限非负原token subset、nearorthogonal组/opposite公共shift/独立normpadding、缺组convexhull gap≥3/4，每query分别保留概率→期望/最坏2m/3，非同时allquery或任意representation；matching须fixeda,b/d=ω(logn)/constantε≤1/2且有exp(-o(R²))松弛。F去sink/quantiles/head0几何不认证oracle everypair/质量，真实cache额外结构未排；不采importance全构造、任意head精确最优/自适应AR/工程实现，未复现。Root仅授2606.07205后单段/本人注，实际POST以后到记录为准。

- `SF-2026-ARXIV-2610-34056` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.34056v1) §3–6/D1D4/E/F/G2/G6G7首次独立必要/date过，2+2+2=6；author只§3–4拟采机制/actualowner全肩。仅staticCQS relay/索引密排与真实两workload配置分责，抽象equalpartition cyclic2layerreach须T>=R非语义/全implementedcausal证明；固定R(局部大小/Scatter组数) N²/R，固定T(Scatter组大小)可O(NT)，不混。Matchedretrievalrank16/1200steps/约8A100GPUh，SCROLLS早rank32/320GPUh另计、FLUX43GPUh；TFNIAH.923<dense1/SCROLLS5of6低且无qualityCI。G6 16Kmask一次3.4ms后cache；G7 bf16b1GQA32q8kvhd128/层50median后sum32，g2s4 timing非retrievalblock模式/非全prefill，NSA densitycap择快非统一排行；image1KFID11.74略劣CLEAR11.70、2K非denseparity。v2仅codelink科学不变，无全版本复读；全费/旧dense与selector退路保，未核代码/复现。Root仅授Flux段后两段/本人注，actualPOST以后到记录为准。

- `SF-2025-ARXIV-2510-26912` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.26912v1) §2–6及早期paraphrase反退，2+1+3=6，具体gap深入，唯一MODEL-LONG-CONTEXT。只级联/parallel信息流、可训练聚合与数据适配预算分责；保尺度/长度/FFN与teacher标识限制、额外训练/双状态全费，不采普遍最佳排列、无遗忘或生产净速。未核代码/图像像素/复现；完整PRE/实际SAVE/本人全新增与两侧/整注自读及唯一reader磁盘POST仅据本日canonical真实后到，不预签。

- `SF-2025-ARXIV-2511-00315` — Daily2025-11-05补Nov04BJT；[exact-v1](https://arxiv.org/html/2511.00315v1)§2–4/Eq3–13/T1/§6/A2/Eq14–19必要，2+2+2=6，同topk限制bank读写、capacity与active work分账差额深入。保全m评分/驻留/投影、fixedk饱和、短窗compute/下游反退、长文loss非精确召回和H100平均非SLO；不采router语义/非冗余证明。未核代码/图像素/复现。PRE/SAVE/fullselfread/sole实际磁盘POST只依本日canonical真实记录，本注不预签。

- `SF-2025-ARXIV-2511-00576` — Daily2025-11-05补Nov04BJT；[FlashEVA exact-v1](https://arxiv.org/html/2511.00576v1)§2.2.1–4.4/Eq4–14/T1–2/B1–4/D相关检索必要，2+2+2=6，仅增长的group代表KV→softmax消费/因果mask与迁移分责差额深入。保近似非原softmax、fixedC/chunk不同、clip/多变量适配、检索大反退、短seq更慢与全费；未核图像素/全部C/T5、原EVA全理论、代码/复现，不采6.7x/5x普遍SLO或无偏/无损。完整PRE/SAVE/fullselfread/sole实际POST仅本日canonical后到事实，本注不预签。

- `SF-2025-ARXIV-2511-00819` — Daily2025-11-05补Nov04BJT；[ASA exact-v1](https://arxiv.org/html/2511.00819v1)§3–6/T1–6/A/B及§8必要，2+2+2=6，仅native三路拆层/latent分组与query共享选择的差额深入。保原文stack/式索引未闭、100.5异常、逐任务反退、表示/训练多变量、cache基线与kernel/总费分层；未核图像素/源码或复现，不采全模型50%/全部质量无损/纯kernel净SLO。完整PRE/SAVE/fullselfread/sole实际POST仅本日canonical后到事实，本注不预签。

- `SF-2026-ARXIV-2611-03101` — Daily2026-11-04；[exact-v1](https://arxiv.org/html/2611.03101v1) §2.2 Def5–6/Lemma7/Thm8、moving-frame Lemma10(i)、§4.1 Thm21/Cor22及§6.2/Limitations为本段必要域，2+1+3=6；`nov04_source_slice`实际首次必要Source与actualowner，root R186完整稿PRE。仅固定basis与prefix-dependent input–output等价的窗口合同；保全realized family/数域/可逆前提、局部秩非全模型能力、单seed语言反侧与全部参数/前缀/数值训练费用，未核代码或复现。本次仅落实授权一段与本人注；实际POST待root，不预I或日级完成。

- `SF-2026-ARXIV-2611-03094` — Daily2026-11-04；[exact-v1](https://arxiv.org/html/2611.03094v1) §2–6、A.4、B.1相关GDN/组合与B.2舍入cycle、D表1及直接反侧为必要域，2+1+3=6；`nov04_source_slice`实际首次必要Source与actualowner，root完整稿PRE后仅授权本段与本人注。只采操作层级、数值合同与存在容量不等可学习/长度泛化；§3.2的GDN+ aperiodic概括与严格超集冲突、B.2字面readout阈值不合所列状态均保于本日canonical，不私修或认证完整parity证明，不定GDN+完整类别，不移作生产softmax结论。保六格式取最大、generative与五选一人口不同、样本Wilson非seed方差及造数/训练/数值与长短测试费用；未核代码或复现。实际POST待root，不预I或日级完成。

- `SF-2026-ARXIV-2611-02237` — Daily2026-11-04；[exact-v1](https://arxiv.org/html/2611.02237v1) §3定义/有限pilot、§4完整相关证明、§5、§7.4–7.6与§8完整压缩证明为实际必要域，2+1+3=6；`nov04_source_slice`首次必要Source与actualowner，root逐字PRE后仅授权现有聚类段内两句与本人注。只采固定温度/算子范数、有界query且key=value单位向量时的mass/未归一重心一阶抵消与半径二阶输出界，并保球面再归一误差；不外推独立K/V、高温度小误差、精确身份/近邻或任意LLM。检索norm项/小幅校准收益、方向性退步、BIGANN验证选identity及制备/检索/全费仍保本日canonical，不由其反证普遍attention收益。未读§6全动力学、全部附件或Rocq artifact，未核代码/复现。本次只refine既有论证，不增第二通用机制段；实际POST待root，不预I或日级完成。

- `SF-2026-ARXIV-2611-01940` — Daily2026-11-04（Nov03BJT），exact-v1，2+1+3=6；本作者E61首次必要§2–3/4全采用operator与fullmodel、B–E完整相关梯度/掩码/边界、G精度与fallback、K完整模型数值范围；root actualowner与E61完整PRE后只授该小段。保原递推/共享敏感度、7→3局部图非完整训练、†降既有FP32精度不合格、zero-beta未除表达式/原子非bitdeterminism、部分完整模型梯度超阈仅performance及全费；无完整训练convergence/净速/Serving保证。未核代码/实现或复现。作者实际SAVE并完整自读新增/完整直接两肩/本人注；actualPOST待root，不预I或整日完成。

- `SF-2026-ARXIV-2611-01909` — Daily2026-11-04（Nov03BJT），exact-v1，3+1+2=6；本作者E62首次必要§3–8完整采用的单token合成检索、removal/transplant/state/query-key controls、跨架构逆向与larger-reader反侧及A/B/C/D必要协议，不冒自然任务/全artifact。Root actualowner/原短稿PRE后仅授布局流程图后小段。保同字典100配对、later-readers补偿，zero终答损失非无当前路径、ridge校准非零训练、逆向大模型只部分恢复；alignment split/硬件dtype/seedCI未披，全部双路/干预/校准/独立任务费用保。未核代码或复现；作者真实SAVE并完整自读新增/流程图与完整前后段/本人注，actualPOST待root，不预I或DAY。

- `SF-2026-ARXIV-2606-26560` — Daily2026-06-27补Jun26；[EDA exact-v1](https://arxiv.org/html/2606.26560v1)首次必要§2–4/6/AppA由helper完成、sole reader R23独核，2+2+3=7。仅learned独立erase/decay→erase→delta与Eq17双substep；隔离Eq21–22反例/未计时开销，保safe-gate/参数混杂、raw-recall反侧、evalruns非trainseeds与全费；未核代码/复现。实际owner/逐字PRE及POST以本日后到真实记录为准。

- `SF-2026-ARXIV-2606-26515` — Daily2026-06-27补Jun26；[FFN exact-v1](https://arxiv.org/html/2606.26515v1)§2–4/6/Eq1–7/T1–8必要SOURCE_ROOT首备/soleR67独核，2+2+2=6。仅pre-adaptation feature恢复/条件更新及nextframe访问分责；保一帧lookahead、非精确撤梯度/隐私删、buffer/similarity/阈值未闭、实际采样率-v-0.7s/冷启动口径与全费，不授高FPS/所有流非实时/常数总态。未核实现或复现，actualowner/PRE/SAVE/POST以后到真实层为准。

- `SF-2026-ARXIV-2611-05124` — Daily2026-11-05窗Nov04，2+2+2=6；本人首次必要exactv1 §2–5/A/B/C/E/F/G，nov05_independent_slice S26独立必要/actualowner/完整两段PRE通过。只late source-block与同mask双向state-transfer、MC/open分责及current恢复伤history-needed；保value非attentionV、正交非下游独立、oracle反事实非部署、MiMo5未复现排除/episode分母/pointwiseCI与同人口关联非heldout detector。硬件/upstreamrevision/费用ND不补，未核实现/复现；solePRE窄SAVE，完整局部与本人注自读/actualPOST以后到真实记录为准。

- `SF-2026-ARXIV-2611-04902` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04902v1#S3)，2+1+2=5；helper S85必要/S86实际gap完整PRE，仅raw proposal有界纠正→carry及同forward input-SG/runtimeOFF分责。保synthetic modulo5非LM、upperstate也减seed差异/partialSG/下层OFF与长距失败、非同容量及全费；不授全局有界/唯一creditassignment或全层删路。作者亲读完整双肩后接受窄SAVE/fullselfread，sole实际POST只按后到真实记录，不预I/DAY；未核代码/复现。

- `SF-2026-ARXIV-2611-04327` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04327v1)，2+1+2=5；R71 exactv1 3/4必要/完整PRE；仅单writer共享recurrentstate/各层readmap资格，保CKA非同信息/置零非全层无用、训练interiorstate/部署移除分账、远距/时延有限与全费；作者实际完整双肩接受窄SAVE/fullselfread，sole实际POST只据本日后到，不预I/DAY；未核代码/复现。

- `SF-2025-ARXIV-2511-07278` — Daily2025-11-12补Nov11；StreamKV exact-v1完整Method/Eq1–13/Alg1、Implementation/全部T1–4/消融/Conclusion，2+2+2=6；仅未来query未知的write-prune→read-retrieve/summary与position消费者gap深入。保共享CDF预算N4跳过实算、summary一帧P²且预算外/bank增长、时序均值非保序、0.5fps与关闭segment、θ90实时类别68.8<ReKV69.1及全费。H20 96GB/FP16/LLaVAOV7B/local15K/retrieve8只所测；batch/并发/seedCI/完整计时ND。官方v1 PDF12013879B/SHA013686d625d8de467e60063eacb8e76ab288cbd9c0778046c5d030e43fc73bbf仅恢复AppendixA指针/无附录段，不称10页全读，未核图像素/代码/复现，不采全面保义/精确budget/固定内存或净速。必要/PRE/授权SAVE/fullselfread/solePOST只据canonical后到实际层。

- `SF-2025-ARXIV-2511-07343` — Daily2025-11-12补Nov11；TNT exact-v1§2–6/Eq1–8/T1–3/B–E/Eq9–17/T4由same sole R203首次必要、writer消费，2+2+2=6，仅local周期reset/global长span/第二阶段小chunk consumer差额深入。保key外积非正交projection、重复key幅度/零key与印式累计索引未闭，150M/TPUv5/不同batch-context配置、sameC8约7.67x非C64约17.39x全归结构、gatedTransformer更快/更低ppl及stage2分项退/非全5%费用。未核图像素/JAX实现/训练，不采精确原递归/无限无损/端到端净速；完整PRE/授权SAVE/fullselfread/solePOST只canonical后到真实层。

- `SF-2026-ARXIV-2607-00479` — Daily2026-07-03补Jul02；exact-v1 Definition1/3/5/6、§3/Theorem10/12与§4.4必要statement/conditions，2+1+2=5，sole R19 Source。仅函数/分布联合正则约束ICL学习资格的具体差额深入，不遍历全proof；保iid/Gaussian ratio/λ谱/variationnorm、N³与扩模型、poly(d)常数和转换未实现。不授softmax任意替换，未核代码/复现。same sole完整PRE/指定窄修已通过、root已授本窄位，作者真实保存并读回；same sole实际POST R28已通过、指定窄位已释放，不预日级。
- `SF-2026-ARXIV-2607-02303` — Daily2026-07-04补Jul03；2+2+2=6，消费root R47首次必要，仅write-time gate×residual选择非近窗原KV与state/cache独立归一差额深入。保surprise非永久相关/exact条目非full输出、340M single seed/recency fullrecompute与反侧/全费；未核代码/复现，不授无限needle/缓存真实吞吐或SLO。root完整PRE/精确位及必要窄修已授；作者真实SAVE/selfread，actualPOST仅本日canonical后到事实，不预签。

- `SF-2026-ARXIV-2611-14246`：Daily2026-11-12，2+2+2=6；R33标准及root实际§3–4，仅固定校准与在线局部SVD/冻结域合并的差额深入。保frozen有效期、迟到丢弃、阈值非语义保证、rank/CPU/搬运/尾延迟与quality反侧；不授全state exact SVD、通用零等待或生产SLO，未核实现/复现。

- `SF-2025-ARXIV-2511-21016` — Daily2025-11-28补Nov27，2+2+3=7；R27 exact-v1 §3–6/C/D与F/G必要，只Gram条件数/CH近似求解及query梯度限域gap。保a.02界51/nonzeroPSD、30迭代非exact、固定d²有损state、2.8B100B+25B续训/短长context反侧与完整费；未核customkernel/实现复现，不授KF全域最优或Transformer普遍替代。
- `SF-2025-ARXIV-2511-20102` — Daily2025-11-27补Nov26，消费sole R97 exact-v1必要与R99 current-v4机制/Alg/单attentionbound/真实费用修订，2+2+2=6，仅随机full-sparsemain/同层双向stopgradaux gap深入。保v1累加错已由v4修、局部bound不转任务/坍缩替代、RF人口/训练加费与分项退步；不采100%检索/普遍无损或免费稀疏，未核像素/code/训练复现；PRE/实际POST依后到。

- `SF-2025-ARXIV-2511-21550` — Daily2025-11-28补Nov27，2+1+2=5；R116 exact-v1 IV–VI/T2–4/敏感性必要，仅augmented affine drive/主state-v梯度和真实预算gap深入。保betaT/读出反侧、BIBO漏alpha/(1−beta)/不补Adam同affine、overlap split/直接test调参未知、.0052→.007s与增memory全费；未核代码/复现，不授梯度保证。

- SF-2025-ARXIV-2511-23319 — Daily2025-12-02补Dec1；2+2+2=6，§118/R169 exactv1必要标准；§135仅shared midlayerchunkproducer/双归一消费与local-global课程gap深入。当前块双向/完成时钟未闭，未采用精确causal recipe/未指控代码泄漏；保训练解释非因果/长文反退/整模型和全训练费，不采无限有效context/净速。未核像素代码复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-22813 — Daily2025-12-02补Dec1；2+2+2=6，R111必要标准/R212实际gap，§155仅同输入N组序列state-v-N轴attention/循环readout分工深入。保N²/状态全费、参数数据调参不匹配/L共享未闭/表数倍率张力与小词表退，不采bioAGI/独有稳定或服务净速；未核代码复现。PRE/SAVE/POST据实际。
- 2026-11-14：2607.10244v1原6，§3–6/A1.2/C3标准必要，仅显式delaybank-v固定state的采用差额；保零输入标量充分稳定/全模型边界、O(HNLmax)历史、FFT alias/contour数值与专用kernel对照资格/全费。不核全数值proof或实现复现。Owner MODEL-LONG-CONTEXT，标准SSM完整解释段后/momentum完整段前。
- 2026-11-14：2607.11796v1原7，仅§3 exact-permode/Prop1短证明与§4–5仪表采用域；保固定realizedinput/fullGram交叉项、Mamba2 prenorm、static-vsamewindoworacle权限/半窗缺额、freeze-signal有限归因/未过预注册churn与全费。未运行audit/pruning代码或核全proof。Owner MODEL-LONG-CONTEXT，SelectiveSSM完整基础段后/2611-03101完整basis分类段前。

- `SF-2025-ARXIV-2512-06966` — Daily2025-12-10补Dec09，2+2+2=6，sole R98 exact-v1§1–5/7–10/Fig1文字标准充分复用；writer仅因实际采用的density边界窄读式46–47/53定义，不复读全源。仅原eventpopulation/emit-migrate-dock-release-decay状态分责gap深入；C总量-v均值/ρ消费未闭明确不采用可微等价配方，finiteTTL非硬N界、§8步骤提案/9–10性能稳定待验及全部状态/训练费保。§6硬件映射原仅附带可见未验证，不读Darwin3规格/全A/代码或复现，不授严格强于tensor/LLM长程能力/芯片实现，PRE/SAVE/POST依实际。

- `SF-2026-ARXIV-2607-22361` — Daily2026-07-28 补 Jul27；2+2+3=7，作者实际 exact-v1 §2/§3/§4 全采用定义/证明及 §5/A1/A2/A4/A5，root 独核必要证据与 Ch22/21/23 actualowner；仅 query 顺序×更新代数×深度的受限分离。保 n-dependent 参数/PE、实算算子不含 sqrt、finite sweep 非证明/非固定 checkpoint 长泛化与全部费用；未核代码或复现。完整 PRE/授权 SAVE/双肩自读/actualPOST 仅以本日后到真实记录为准，不预 I/DAY。
- SF-2025-ARXIV-2512-12602（Experimental）：[exact-v1](https://arxiv.org/html/2512.12602v1) §3–6/T1、A/B必要与v1 PDF页首，R440。只同token常系数rank-one积分及仿射组合，保E21初态/E27/28记号、零key和小乘积数值、归一混杂、340M/1.3B部分反退，同阶非同费用及新旧权重不等效，非实际kernel/像素或复现。
