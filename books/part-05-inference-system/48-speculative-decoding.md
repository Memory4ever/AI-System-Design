# 第48章 Speculative Decoding

**Knowledge Tree:** Part V Inference System：为什么推理是 AI Infra 的核心战场
**Stable Knowledge Node ID:** `INFER-SPECULATIVE-DECODING`
**Legacy Chapter:** Ch44
**Status:** 本版定稿

**Roadmap Intent:** 用小模型猜测，大模型验证，缓解自回归串行瓶颈。

## 本章要回答的问题

自回归 Decode 每次只能生成一个 token，这是 LLM 推理延迟的根本瓶颈之一。Speculative Decoding 为什么能让大模型“看起来一次生成多个 token”？它为什么不是简单地用小模型替代大模型？它在什么条件下才真正有效？

Speculative Decoding 的直觉可以概括为一句话：**小模型先写草稿，大模型批量审稿。**

本章的核心判断是：**Speculative Decoding 用额外且便宜的 proposal work，换取一次 target-model verification 推进多个 output tokens；经典算法通过 acceptance 与 residual sampling 保持 target distribution，而不是用 draft model 改写模型行为。**

[上一章的分页](./47-pagedattention.md)让更多请求的 KV 可以按需驻留，却没有消除同一请求内部的串行依赖。本章沿这条未解压力前进：先把一轮 draft–verify 的正确性和成本算清，再讨论怎样改善草稿、分配验证容量、恢复状态与跨设备协作，最后区分主动改变质量合同的替代分支。

## 从 Decode 串行瓶颈开始

普通 Decode 的流程是：

```text
大模型生成 token 1
→ 把 token 1 接回上下文
→ 大模型生成 token 2
→ 把 token 2 接回上下文
→ 大模型生成 token 3
...
```

对于 `K≥1`，若未处理的 prompt 由一次整段 Prefill 完成，普通基线从头需 `K` 次 target forward：首个输出来自 Prefill，随后是 `K−1` 次 Decode，最后一个已提交 token 不必为本次结束再运行一轮。若 Prefill 分多块，还要按实际执行的块计前缀成本。这个串行依赖无法简单通过扩大 batch 消除，因为同一个请求内部下一个 token 依赖上一个 token。

逐 token 执行因此不是错误设计：它不需要第二份 proposal 资产，状态与采样顺序也最容易审计。只有当单请求 Decode 的小矩阵执行、权重读取或其他固定费用足够昂贵，而一次多位置验证仍有可用并行容量时，额外草稿才可能回本；高并发已吃满计算资源时，投机反而会与其他请求争夺容量。

这就是 speculative decoding 试图突破的地方：既然大模型一步一步生成很慢，能不能先让一个便宜的 draft model 猜出多个未来 token，再让大模型一次性验证这些猜测？

## 草稿模型和目标模型

Speculative Decoding 通常有两个模型角色：

- `Draft model`：较小、较快，负责快速生成候选 token。
- `Target model`：原本要服务的较大模型，负责验证候选 token，并保证最终输出仍然符合目标模型的分布。

假设两个方案处在相同的已提交前缀之后，末尾已采出的 token 尚待输入模型，用户还允许再输出 4 个 token。可以把经典逐项验证拆成五步：

```text
1. 传统 baseline:
   若无提前结束，target model 接着生成 4 个 token，需要 4 次串行执行。

2. 投机:
   draft model 快速生成 3 个候选 token，留一个位置给 target 的输出。

3. 验证:
   target 一次读入尚待处理的末 token 与 3 个候选。
   用每个候选之前的位置所产 logits 验证该候选。

4. 接受 / 拒绝:
   连续通过的前缀 token 可提交，仍遵守 EOS/长度上限。
   第一个被拒的 token 与依赖它的候选不提交。

5. 回退:
   若发生拒绝，从校正分布为该位置采样，再按停止条件决定是否继续。
   若全部通过且原停止条件还未触发，在有剩余预算时可由 target 采第 4 个 token。
```

如果 draft model 猜得足够准，那么大模型一次验证就能接受多个 token。这样，单位大模型 forward 产出的有效 token 数增加，Decode 吞吐和 latency 都可能改善。

## 为什么验证可以并行

自回归生成慢，是因为“生成下一个 token”依赖前一个 token 的结果。但如果 draft model 已经给出一串候选 token，大模型就可以把这串候选当作已知序列，计算每个位置上目标模型会给出的分布。

也就是说，大模型不需要一步一步“发现”这些 token，而是在一次前向中检查：

```text
如果上下文是 prefix，
draft token 1 是否可接受？
如果上下文是 prefix + draft token 1，
draft token 2 是否可接受？
...
```

这利用了 Transformer 在一个序列内部并行计算多个位置表示的能力。生成是串行的，但验证一段给定序列可以并行。

如果不等一整段草稿，而想缩短相邻两个 token 之间的等待，还可以先从同一 target 的中间层为当前 token 提出少量猜测。在当前 token 的余下层继续运行时，用额外可用的计算单元按各猜测预跑下一位置的前段；当前完整 logits 的 greedy 结果出来后，只接续与实际提交 token 及原前缀一致的分支。若没有匹配分支，就从正确的已提交前缀为下一位置跑完整前向，不重算当前 token，也不回滚已提交前缀。[Predictive Pipelined Decoding 的受限分析](https://arxiv.org/html/2307.05908v1#S3)改变的是关键路径，不是一轮接受多 token。受测 Vicuna-13B 的中间层命中率为估算提供输入，实际层时延、额外执行资源、分支状态、同步与搬运都要另算；这不证明线上加速或随机解码分布保持。

## 它不是近似替代

先明确经典的分布保持分支：一个常见误解是，Speculative Decoding 就是用小模型替代大模型生成。

不是。小模型只负责提出候选，大模型仍然决定哪些 token 被接受。经典 speculative decoding / speculative sampling 的目标是在加速的同时保持目标模型原有输出分布。也就是说，系统希望加速的是采样过程，而不是换成另一个模型的行为。

区别在于谁决定最终提交。若让小模型直接输出、不再由 target 验证，那是换了服务模型；小模型可以来自蒸馏。若仍由 target 验证、只是放宽接受规则，则仍是投机解码，但已换了输出分布的合同，不能再借经典算法担保无损。

## 接受规则为什么不能只是“两个模型输出相同”

先回到[第20章的两步树](../part-02-model/20-sampling.md#greedy-decoding每步取最大值)。如果要保持的是逐步贪心结果，首步就应选 `a`，第二步在并列的 `x、y` 中按约定选 `x`。即使搜索能找到联合概率更高的 `bx`，验证器也不该改选它。

[Stern 等的严格块验证（2018，第 2 页）](https://arxiv.org/pdf/1811.03115v1#page=2)让基础模型给出第一词，辅助模型从同一段已知历史并行猜更远的位置。假设猜成 `ay`，基础模型沿候选前缀验证时，第二步看到的是含 `a` 的历史，选出的却是 `x`。这一轮只接上 `a`；若猜成 `ax`，就能一次接上两个。只取从头连续匹配的最长一段，是因为第一处分歧之后，验证所用的历史已经不再是贪心历史。在数值选择、并列与停止规则一致时，每轮如此续写就保住了原贪心轨迹。

若要求按原分布抽样，首步就不能只核对最大项。设目标分布 `p` 与草稿分布 `q` 在 `a、b` 上分别为 `(0.6,0.4)` 和 `(0.8,0.2)`。两者贪心都选 `a`，但若因此放行所有草稿样本，`a` 会多出 0.2 的概率。让两边独立抽样，只在碰巧相同时沿用草稿，又会浪费候选；不匹配时怎样处理还会影响输出分布。

[Leviathan 等的推测采样（2022 年预印本，§2.3、算法 1）](https://arxiv.org/pdf/2211.17192v1#page=3)改为按这两份分布计算接受概率，拒绝时再从校正过的剩余分布抽样。这里的 `p` 和 `q` 都已计入各自实际的采样策略。此时说 target 要选出「正确 token」容易误导：验证要保住的是同一前缀下每个词应有的概率，而非某次恰好选中的词。

## Exact Acceptance 机制

设 draft distribution 为 `q(x)`，target distribution 为 `p(x)`。对 draft 采样出的 token `x`，经典 acceptance probability 是：

```text
a(x) = min(1, p(x) / q(x))
```

若接受，则继续验证下一 draft token；若拒绝，则从校正后的 residual distribution 采样：

```text
p_residual(x)
= normalize(max(0, p(x) - q(x)))
```

这组规则保证在同一个已确认前缀下，下一次交付的 token 服从目标条件分布。工程实现还需处理 floating-point、zero probability、batch mask 和第一个 rejection 后的 KV rollback，但不能把规则简化成“概率更大就接受”。

为什么恰好是这两条规则？固定同一个已成立的 prefix，记总接受概率为 `α = Σ_x min(p(x),q(x))`。草稿先以 `q(x)` 提出 x，再以 `a(x)` 接受，所以经接受路径交付 x 的概率质量是 `q(x)a(x)=min(p(x),q(x))`。总拒绝概率则是 `1−α=Σ_x(p(x)−q(x))₊`，恰好等于 residual 的归一化常数。因此完整输出的质量为：

```text
P(output = x | prefix)
= min(p(x), q(x)) + (1 - α) × p_residual(x)
= min(p(x), q(x)) + max(0, p(x) - q(x))
= p(x)
```

回到首步：`a` 以 `0.6/0.8` 接受，`b` 总接受；接受路径贡献 `(0.6,0.2)`，剩下 `0.2` 的拒绝质量全部补给 `b`，结果才是 `(0.6,0.4)`。拒绝后直接再从 p 抽样，会得到 `(0.72,0.28)`，并不正确。`q(x)=0` 的词不会从草稿路径提出，但仍可由 residual 补足；当 p=q 时没有拒绝，零归一化 residual 也不应被调用。

这也解释了为什么拒绝后必须换掉后续的计算。假设本轮只猜首词，猜成 `a` 时已预先算出它后面的分布。若拒绝并补出 `b`，下一步就要用 `P(x|b)=0.99`，不能沿用 `P(x|a)=0.5`。这样 `bx` 的概率才有 `0.2×0.99 + 0.2×0.99 = 0.396`：前一项来自直接接受 `b`，后一项来自拒绝后的更正。若后者误用旧行，首词频率仍然全对，`bx` 却只剩 `0.298`。

上述论证必须在每个实际到达的 prefix 下成立。接受一个位置后再对其条件分布重复，链式法则才给出整条序列的 target law；只证明无条件边缘相同不够。全段都接受时，经典实现还可从相应 target 行额外抽一个 bonus token，但 EOS、长度上限与该 token 的后续 KV 物化都必须服从原 decoder 合同。

### 接受长度小例子

Draft 一次提出 4 个 tokens。若前 3 个依次通过，第 4 个拒绝，则本轮 target verification 至少推进 3 个 accepted positions，并在拒绝位置按 target-corrected distribution 产生 replacement token；第 4 个以后依赖错误 prefix 的候选全部作废。

这轮通常实际提交 4 个输出 token：3 个草稿加1个更正，而不是“接受率 75% 就加速四倍”。被拒位置之后虽已有 target 计算结果，其条件 prefix 已经失效；它们只能当辅助 proposal 信息，不能继续提交。下面先固定这份语义合同，再计算被省掉的串行步骤是否值得。

## Lossless Verification 是分布契约

比较两种验证策略时，关键是改变执行路径后，是否还要求保持原 target 的采样分布：

```text
lossless verification:
execution path changes
target sampling distribution stays unchanged

lossy verification:
acceptance rule changes
output distribution also changes
```

一旦系统为提高 accepted progress 而放宽 acceptance rule，它就不再只是 runtime
optimization，而是在引入新的 decoding policy。此时必须同时说明质量目标、允许的
distribution shift、适用 workload 和 rollback 条件，不能只用 acceptance rate、
block efficiency 或 tokens/s 宣称“更快”。

即使草稿只有一条路径，保持目标分布也不要求一看到局部拒绝就停止检查整块。逐 token 验证先取每步的条件概率较小者，逐步相乘得到相应路径的可接受质量；它简单、能早停，但局部不足会丢掉后面重新相合的概率质量。

只算一条两步路径 `AB`。草稿先出 A 的概率为 0.8，接着出 B 的条件概率为 0.25；目标对应的是 0.4 和 0.5。逐步取较小者，相乘只有 0.4 × 0.25 = 0.10。若先看整条路径，两边恰好各有 0.20 的质量可以配对。第一步草稿多给 A 的份额，在第二步恰被更少选 B 抵消了。这里的 0.10 和 0.20 都是所有试验中沿 `AB` 接受两步的概率，不是已经抽到 `AB` 后的条件接受率。只改善这条路径还不够，其他路径也必须分到正确的目标质量。

[BlockVerify](https://arxiv.org/html/2403.10444v1#S4)对固定的草稿与目标块分布 `Q`、`P` 从长前缀向短前缀回退，先用块的重合质量，整块拒绝时再在较短前缀内分配尚未用掉的目标质量，并从余额采样更正 token。尚未填满的块位置仍按剩余条件分布处理，不能补一个 token 就直接切回未校正的 target 分布。在两边保持各自边际、只接收草稿开头连续前缀的条件下，长度 `ℓ` 的接受质量上限是 `∑_{x^ℓ} min(P(x^ℓ), Q(x^ℓ))`；把各长度相加得到可达到的期望接受长度，而不是逐位置的条件最小值乘积。这里比较的是同一块内的验证，它不增加模型前向次数，但求剩余概率、回退及缓存核销仍有代价；当块太短或额外词表操作抵消了收益时，逐 token 验证仍是合理基线；算法用于补偿的概率不再对应真实采样时，则不能沿用这份分布保证。期望接受长度最优不等于墙钟最短、任意草稿树最优或有限精度下逐 token 重放。<!-- source-family:SF-2024-ARXIV-2403-10444 -->

如果草稿是树，保持目标分布并不规定 verifier 必须先接受父节点、才检查子节点。逐 token 的从根向下验证便于尽早剪掉被拒分支，但父节点的局部拒绝会一并放弃已有的后缀。[Traversal Verification v1](https://arxiv.org/html/2505.12398v1#S3)提供另一种选择：按路径把上一位置的接受概率乘本位置的目标/草稿条件概率比，再截到 1，用叶端的值判断是否接受整段前缀。叶端拒绝后，用父路径的接受概率给目标质量加权，减去草稿质量，取正部后归一；草稿侧排除已试子节点也要重新归一。父路径的接受概率需按剩余质量另行修正，才能重算剩余路径，不能只删叶子而沿用旧概率。该分支要求满足论文的草稿树采样前提；分布等价不保证任意相关候选树、有限精度逐 token 重放或更高吞吐，期望接受长度的最优性只证明到单链。树遍历和残差维护若抵消了多接受 token 的收益，仍可保留从根向下验证或简单链；无论怎样遍历，未获验证的后缀都不能提交。<!-- source-family:SF-2025-ARXIV-2505-12398 -->

### Lossless 要区分分布、有限精度轨迹与任务结果

理论上的 distribution equivalence 不等于 BF16/FP32、不同 reduction 或 kernel path 下逐 token trajectory 完全相同，更不等于 downstream benchmark 不变。Speculative artifact 应分别声明算法分布保证、有限精度 replay 身份和任务质量 gate；strict replay 失败且执行差异无法修复时，应关闭 speculation，回到已固定数值路径、采样与 RNG 身份的 target-only 基线，而不是假定任意 target-only 配置都能重放同一轨迹。<!-- source-family:SF-2026-ARXIV-2609-15504 -->

如果还要求更换草稿模型时，固定随机事件的 target 样本不随之改变，可以换一种验证思路：草稿和目标各自从自己的分布取样，但让同一词表项消耗同一个公开随机扰动。在一个已确认的位置，草稿和目标若恰好抽出同一 token，就可复用草稿进展；不同则以目标自己的 token 提交，不在拒绝后另从一个依赖草稿的残差分布抽样。两端各自的抽样边际仍须正确。这里的「无通信」只指双方不用交换彼此的概率分布来配对抽样，不是整个推理系统不交换候选、接受结果或状态。

[共享 Gumbel 耦合的 v3 定理](https://arxiv.org/html/2408.07978v3#S4)把此前的经验比较变成一个有条件的选择：对同一有限支持上的任意一对离散分布，按词表项共享独立 Gumbel 噪声的相等概率不低于文中分析的 Weighted MinHash；这没有提高无通信协议对所有分布对都能提供的最坏界，也不证明总能达到交换分布时的最优匹配。要复用到整条序列，还需要让随机事件与已确认前缀和位置绑定，使验证进度不会改写 target 的索引。生成随机量、读 logits、同步验收及实际净进度仍要计费；不能由单位置匹配率批准有限精度重放或服务加速。需要普通分布等价而非固定路径时，原接受/残差算法仍是合理基线。<!-- source-family:SF-2024-ARXIV-2408-07978-v3 -->

这里的target还必须是逐步处理后的同一条件分布，而不只是同一组原始logits。Logits processor只能读取该位置已成立的logical prefix，即block前已提交prefix加本轮此前已接受的draft；带可变状态的processor还须按串行调用语义推进，在草稿拒绝、分支与重试后恢复或重建与该逻辑前缀等价的串行状态。把未验证draft也交给history-dependent处理，或验证候选时累计了状态却只crop KV，都可能让实现偏离原逐token decoder，即使acceptance公式本身正确。Stopping、隐藏内部token及返回序列映射也属于可见输出合同，不能只比较内部采样一步。

[BADC的受限tiny-model及冻结event干预](https://arxiv.org/html/2611.04042v1)支持这类组合失效，不证明所有processor或当前engine普遍有错；未检出也不等conformance。其directed选择未优于random，部分新版本run及跨host analyzer仍为inconclusive，private artifact亦未由本书独立复现，不能把单prompt事件差值当总体故障率或诊断优势。测试应分开processor输入/状态witness、returned-law差异和内部logprob记录；预算不足或未确认状态可恢复时，保留原processor合同的target-only或完整串行重放，只有原请求本就允许才切换无状态processor。重建state、验证、采样与回滚都需计费，不让crop KV替整个decoder签精确性。<!-- source-family:SF-2026-ARXIV-2611-04042 -->

即使processor合同相同，还须区分理想目标分布与实际数值执行身份。固定条件分布p时的accept/residual定理，不证明改变verify block边界与KV写入位置后，未来每一步的实际p仍相同。一条[受限draft训练分支](https://arxiv.org/html/2611.05345v1)改变拒绝出现的位置，使拒绝后提交的替换token在下一块slot0计算KV；它没有放宽acceptance公式，却可能经有限精度路径改变后续行为。所测stack中有任务收益，也有置信区间跨零的比较，噪声与布局证据尚未唯一识别精度为收益中介，更不能声称实际整条trajectory law严格不变。训练、target features/fork数据、全部draft/verify及端到端回归均付费；teacher-forced agreement或greedy-chain长度只是效率代理，不能替实测墙钟。数值身份、质量或净费用未闭时保原drafter、已验证的串行target与分项不确定性，不由公式未改或代理接受长度近同签lossless和无减速。<!-- source-family:SF-2026-ARXIV-2611-05345 -->

要定位这类偏差，可沿同一已提交前缀交叉替换两项：本轮 query 的执行宽度，以及先前 KV 的生产路径。[受限 greedy 对照](https://arxiv.org/pdf/2611.27554v1)发现，只把本轮回退为单 token，却继续读宽块写入的 KV，仍可能在 logits 近并列时改变 argmax。按原串行路径重建已生成部分的缓存才恢复了该对照中的 greedy 匹配，但重放开销可超过直接串行解码。若系统能重新定义验收参照，也可以让有草稿和无草稿的执行均使用同一固定宽度；这样只要求它们对该固定形状互相匹配，并没有还原原单 token 参照。小模型、BF16 和有限 prompt 的观察不能证明跨 backend 的位级一致或净时延。需要旧轨迹时沿旧参照校验并在不满足时回退，不用较低拒绝率替代回放身份。<!-- source-family:SF-2026-ARXIV-2611-27554 -->

Draft与target的词表不同，还须先证明被比较的概率属于同一proposal事件：多个draft subtoken组成相同文字，不意味着其单token概率可以直接与target合并token相比。一条[受限跨词表分支](https://arxiv.org/html/2507.02659v1#S3.SS1)缓存上下文相关的subtoken-to-token映射，以条件概率乘积表示已匹配chunk，再重分其prefix质量；但仅修当前采到的ngram、逐点近似residual，并未建立全target词表上的一致归一proposal，因此不能直接继承lossless验收。交集token的分布蒸馏与chunk的NLL监督也有不同权限。应保存tokenizer/上下文、cache/匹配规则与真实proposal，独立核输出分布和质量；较高acceptance也可能因draft变短或额外控制而不更快。全映射/重分词、cache建造驻留、online训练与验证费用计入净收益，A100上的局部结果不认证edge终端。映射或specialtoken支持、质量或净费用不合时，保同词表已验draft、较窄映射或target-only，不由同一文字、近似残差与更高接受率签发exact分布和普遍加速。<!-- source-family:SF-2025-ARXIV-2507-02659 -->

若要在不同词表之间精确验证，而不是近似修补这一条已采到的路径，先固定当前前缀和草稿停止规则。把所有经重分词后首项为同一个 target token 的草稿路径概率相加，得到该 token 的实际提议分布 `ψ`；再用 `min(1, p/ψ)` 接受，拒绝时从归一化的 `(p−ψ)₊` 取样。[精确跨词表分支的定理 3.2](https://arxiv.org/html/2502.05202v1#S3.SS3)保证在其分词和采样条件下，该步仍输出目标分布 `p`。但接受一个 target token 可能只消费了某个较长草稿 token 的一部分，剩余字符并没有按新前缀独立抽过，不能直接沿用单步证明提交整块。枚举路径的开销还可能随 token 长度指数增长。成本不合算时，可缩到两边一致的 token 并重新归一，或回到已验同词表 draft、target-only；理论分布等价不是服务提速的证据。<!-- source-family:SF-2025-ARXIV-2502-05202 -->

如果愿意把草稿本身改成确定性提议，就不必把源词表的整份概率搬到目标词表。[DraftPort v1 §3.2–3.4](https://arxiv.org/html/2612.39087v1#S3.SS3) 在迁移已有并行 drafter 时，先在两模型读入同一文本、停在同一字符边界的读出上，用小批校准样本拟合由新目标特征到旧 drafter 输入的仿射变换；这和转用另一模型的 K/V 是两回事。运行时让旧 drafter 贪心提出文本，再按目标词表重分词。给定当前前缀，提议在目标 token 空间是一个确定值：用目标概率接受它；若拒绝，从排除它后的目标剩余分布抽样。重分词不得改写已提交前缀，拒绝后的两份历史也必须重新对齐。

这条分支减少从头训练及枚举词表路径的需求，但仍支付两端特征校准、交接、重分词和额外验证。目标差异变大、可对齐边界稀少或上下文回滚不可靠时，草稿接纳可能下降，名义采样等价也不能替代部署复验。已有同模型专用 drafter 仍可直接使用；无法闭合前缀状态时保留 target-only。<!-- source-family:SF-2026-ARXIV-2612-39087 -->

若把端云 draft 限在两边都认识、且能按各自历史对齐的共同 token 上，先要把实际用来采样的受限 draft 归一化。然后，target 独有 token 的 draft 概率为零，拒绝后的正部残差就能按共同区与 target 独有区的总质量选区：共同区在设备侧用两边概率重采样，独有区在 target 侧按区内条件分布取样。另一条[受限通信分支](https://arxiv.org/html/2609.09166v1#S3)先由 target 抽定量替换候选，设备以残差与 target 概率之比再验；候选用尽仍执行上述分区重采，不把默认退路换成直接采 target。这里节省的是传完整分布的机会，不是取消残差或把同串不同分词的概率互换。

该等价性依赖两侧历史、共同 token 和实际 proposal 对齐，以及所声明的采样算术；不认证任意词表、有限精度的逐 token 重放或服务 SLO。发候选增加消息轮次，回退仍可付共同区的全量概率、独有区往返与重分词；这些成本要与 draft、verify 和端到端质量一并计量。论文对照限 TITAN RTX/A100、FP16 与给定链路条件，不能外推到手机或长 RTT。映射、质量或净收益不成立时，保留已验同词表或 target-only 路径。<!-- source-family:SF-2026-ARXIV-2609-09166 -->

受 grammar 约束时，当前位置合法也不保证剩余前缀存在任何可完成后缀。若 verifier 只有局部 mask，它可能保持逐 token 合法却采到最终死路，得到的是 projected law 而不是目标 grammar-conditional law。更强的分支用 future-validity function 对局部 transition 做 Doob transform，再执行 exact acceptance：grammar owner 定义语言，validity evaluator 判断可完成性，target verifier 仍独占 commit。<!-- semantic-body-binding:SF-2026-ARXIV-2605-07698 -->

它以未来可完成性换取计算复杂度；一般 CFG 的 exact validity 存在 #P-hard 边界。只能近似时必须显式报告分布误差，或回退可枚举 grammar、普通 constrained decode 与明确的 projected-law 语义。exact-v1 对 Dyck、有限 JSON 等语法给出的理论、TV bound 与实验不证明一般 grammar 可廉价保持目标条件分布。

约束也可以成为草稿来源，而不只在verify时过滤：若有限关系系统给出的本步allowed set只有一个token，就可提出确定草稿；仍有多项时再用learned或n-gram proposal，全部分支在同一grammar与relation mask下验证。[受限关系推测分支](https://arxiv.org/html/2611.02297v1#S3)的lossless参照是逐token的这份masked decoder，不是原LM条件于全部valid records的分布；精确算术下的同分布或greedy等价，也不抹掉浮点verifyshape近tie差异。CPU服务只能沿已确定token ahead，accept、rollback与fork须保持各前缀的关系/tokenizer状态；有限domain与tablebudget外应报不支持，声明关系满足不代表用户原意或最优任务已完成。Same-mask同records对照支持草稿机制，但主实验Qwen3-8B、单A6000、BF16、每rank八worker实际消耗约7–8CPUcores与8–10GiB，较快GPU或更多自由文本会使检查难以隐藏；动态width在B1也可反慢。最高validgoodput还混入syntaxbaseline的无效率，同valid的solver先求解再emit仅有较小吞吐差，而最优meeting目标的correctgoodput反胜，不能把有效记录数当业务质量。关系编译/表、memo与host共享内存、猜测/拒绝重试和GPU全费均结算；表预算、token接口、尾延迟或目标质量失配时保普通grammar、solver+emit与原drafter，不由certain节点和validity签通用加速、条件分布或执行安全。<!-- source-family:SF-2026-ARXIV-2611-02297 -->

但语法唯一确定一段**文字**，不代表逐 token 的 allowed set 只有一个元素。同一批空格可能合并成一个 token，也可能分几步输出。若 grammar proposer 直接提交规范分词并跳过这些位置的目标评分，输出仍可满足语法，后续模型却读到不同的 token 历史；从算法上，这不保留普通 masked decoder 的分布。[Grammar-as-a-Draft 的同版精度对照](https://arxiv.org/html/2611.28349v1#S5.SS4)用 FP32 greedy 参考区别分词差异与调度引入的 BF16 近并列翻转，未测试采样分布。可以为生成有效结构选择这条分支，但不能称为保持 masked target；需要逐 token 等价时，保留原 mask 下的目标选择。结构化请求与自由文本混跑还要单独看自由文本等待：减少结构槽的 logits 不意味着整轮等待随之减少。<!-- source-family:SF-2026-ARXIV-2611-28349 -->

保持 target 分布之外，带 key 的采样还需要让 drafter 只决定推进长度，不决定 watermark 可见的 token。一个条件分支按完整 context 索引共享 Poisson clocks，将同一底层过程分别映射到 target 与 draft 分布；target 的第一个 winner 始终提交，只有它也在 draft 的多候选集合内时才沿树继续，否则提交该 target token 后结束本轮。候选可重复，合并后的 context 还须保留 multiplicity。理想的跨 context 独立 clocks 下，固定 target、keyed randomness 与初始 prefix，已到达的输出链由 target 侧决定，drafter 影响 stopping time；这比用接受来源决定 key 更清楚，也不同于把一个普通随机 seed 按不同执行顺序消耗。

精确性相对于所声明的 processed target law，并以独立 clocks 和完整 context 身份为条件；key 的伪随机实现与浮点行为还需另外验收。有限 support 可为每 token 生成 B 次 arrival 再选最早 B 个，支付约 support×B 的 clocks、树验证与水印 bookkeeping；单 context 的 acceptance 下界不证明总体吞吐。Unbiased watermark 是对随机 key/source 的边缘性质，不是每个固定 key 都等同无水印输出，也不证明任意改写攻击或法律归属。受限摘要/解释任务的检测与 drafter 替换对照不认证所有模型，实际输出一致性也未达到逐字全等；论文承认耦合记账开销。支持、key/context 复现或端到端收益不成立时保留普通 rejection sampler/target-only，安全审计另按第72章的 observation contract 验收。 [必要机制与反证](https://arxiv.org/html/2609.21858v1)。<!-- source-family:SF-2026-ARXIV-2609-21858 -->

独立drafter不是构造proposal的唯一方式，但省掉它需要另一份oracle合同。若同一目标可在任意已固定坐标下返回所需条件边际，而不只回答当前前缀，就可并行构造序列候选，以整序列密度比、拒绝残差和fallback树恢复目标law。[Autospeculation的条件式分析](https://arxiv.org/pdf/2511.07869v1)研究这一同oracle分支；它不是把普通causal LM多问几次就获得任意坐标条件，也不是取消接受/校正后仍保持同一分布。可查询集合、目标/提案密度、残差采样与leaf的精确资格共同定义算法。

并行轮次与总工作量因而要分账：离散结果的expected rounds可到带对数因子的sqrt(n)，expected queries仍有O(q n log n)规模，不能解释为总算力或墙钟都按sqrt(n)下降。Diffusion扩展另需bounded support等条件，精度针对Gaussian平滑目标而非任意denoiser已正确。Oracle求值、序列候选/校正、fallback构建、全部内存与独立分布回归均计费；目标只能读prefix、密度/残差不可得或实际预算不合时，保留普通draft-target rejection与target-only。部署回到原逐token decoder后，前述processor、数值与状态合同仍须逐步成立，不由条件式并行界批准decoder-only服务加速、GPU实现或无损生产吞吐。

<!-- source-family:SF-2025-ARXIV-2511-07869 -->

## 从 Accepted Progress 到真实成本

正确性回答哪些 token 能交付，成本模型回答这轮值得做多少工作。令 γ 为草稿长度，A 为连续接受的草稿个数；在每轮额外产生一个更正或 bonus、尚未遇到 EOS/长度截断时，提交量 `G=A+1`，所以 `E[G]=1+Σ_{i=1}^{γ}P(A≥i)`。这里要估计的是前缀存活概率，不是把所有位置的平均接受率直接相乘；只有额外采用同一独立接受概率 α 的简化假设时，才退成 `1+α+…+α^γ`。

只猜两步，比较两组教学假设。第一组首步通过率 90%，通过后第二步通过率 50%；第二组把两个数对调。两步都通过的概率同为 45%，但平均提交量分别为 `1+0.90+0.45=2.35` 和 `1+0.50+0.45=1.95`。若一轮都要花 2 个串行步的时间，前者回本，后者不回本。先被拒绝时，后面的草稿再准也救不回本轮的进度。

在稳定、可比的测量区间里，平均每输出 token 的费用可用“全部轮次时间／全部提交 token”估计。记一轮起草、验证和额外状态/调度时间为 `T_d、T_v、T_o`，对应串行 target 单步时间为 `T_AR`，粗略的回本关系是 `E[T_d+T_v+T_o] / E[G] < T_AR`。这不是单请求每轮的随机比值恒等式；并发、上下文增长、网络与 offload 会同时改变分子和存活概率，必须按真实工作区间重新测量。

衡量收益时应记录：

```text
accepted_tokens_per_target_step
draft_cost
verification_cost
rollback / scheduling overhead
```

Acceptance rate 高不等于端到端加速一定高。若 draft 自身昂贵、verification shape 低效或 target batch 被打散，节省的 serial steps 可能被额外 work 抵消。

目标权重沿主机到设备路径搬运时，一次目标前向可以顺带为多个可能到达的前缀计算下一 token 分布。[SpecExec 的受限实现](https://arxiv.org/html/2406.02532v1#S4)按草稿的累积前缀概率分配树节点预算，由同一目标模型沿各自祖先路径计算条件分布。实际生成仍逐 token 使用目标模型的采样规则：命中前缀就读其目标分布，未命中就用同一目标模型重算，并可填入新的候选树。草稿决定预计算位置，分布和提交仍归目标模型。这里需要核验前缀、掩码、目标版本及数值路径，命中率只影响成本。每轮要计候选树、额外目标前向工作、暂存和未命中开销。受测优势依单请求与权重卸载，权重常驻或大批量时需重测；预算不足或状态对不上时回退目标模型逐步生成。<!-- source-family:SF-2024-ARXIV-2406-02532 -->

一个粗略的判断框架是：

```text
benefit exists when
cost(draft + one verification + extra state and scheduling)
< cost(replaced target serial steps)
```

它是测量框架而非通用 speedup 公式；真实结果必须绑定模型、draft length、batch、hardware 和 workload。

上述成本分解给出共同判断：Speculative Decoding 的收益取决于几个条件。

用轮均提交量检验选择。若平均每轮提交 3 个 token，执行与投机状态合计付出 `2.4` 个 target 单步时间，每个提交付 `0.8`；若 draft、排队和验证的费用增加到 `3.3`，输出分布和提交量即便不变，每个也要付 `1.1`，应回到逐步 target。若同一目标下每轮只提交 2 个，原来的 `2.4` 已不划算。这个设定只说明回本判据，不预测真实硬件加速；尾时延仍需看完整请求。

第一，draft model 必须足够便宜。如果小模型生成候选的成本太高，就抵消了大模型少跑几次的收益。

第二，draft model 必须足够准。如果候选 token 很快被拒绝，大模型每次只接受一两个 token，收益有限。

第三，target model 的验证必须能高效并行。如果验证阶段本身开销很大，或者 batch / kernel / memory 状态让验证效率下降，收益也会变小。

第四，系统调度必须支持它。Speculative Decoding 改变了 Decode 的 token 产出形态：一个请求一次可能接受多个 token，也可能回退。这会影响 KV Cache 追加、batch scheduling、streaming 输出和 latency 统计。

Speculative Decoding 的核心 trade-off 是：用额外的 draft computation 换取更少的 target model serial steps。

它适合 target model 很贵、draft model 很便宜、候选命中率高的场景。它不适合所有 workload。如果 prompt 分布复杂、draft model 和 target model 行为差异大，拒绝率高，收益会下降。

它也可能增加系统复杂度。服务端需要管理两个模型或一个带多 token prediction 能力的模型，需要处理候选 token 的 KV 状态，需要在验证后决定哪些 cache 可以保留、哪些需要回退。

此外，它和 batching 并不是天然独立的优化。一次请求接受多个 token，另一次请求只接受一个 token，会进一步增加 batch 内 token 进度差异。调度器需要能处理这种不均匀推进。

还要区分“谁令这一轮变长”和“谁得到了额外 token”。同一 batch 的活跃请求都要等共享验证步结束，不接受草稿的请求也承担这段时间；只看平均接受率会掩盖这种外部成本。[Cadence 的受限控制](https://arxiv.org/html/2612.04294v1#S3.SS2)给每个受约束的请求维护时间余量：共享步按实测时长扣除，按各请求实际提交的 token 数乘以同批规模下的 AR 参考步时补回，再加允许的放宽。下一步先用最紧请求的剩余预算筛掉过慢的方案，才比较其预测收益；不合格则保留普通 AR 路径。此处预算属于调度器，草稿和验收仍各走原控制合同。

相对限制依赖可对照的 AR profile 和步时超出估计值的界，硬件争用或主机停顿都可破坏它，且进入 decode 前的排队不由这份账单覆盖。不同负载、动态批和尾延迟需另验；profile 变化、极紧预算或低接受率下，短草稿或不用投机仍合理。批内共享成本减少，并不保证每条请求都获得固定加速。<!-- source-family:SF-2026-ARXIV-2612-04294 -->

这份采样边界也改变 benchmark baseline。若 verification 只接受 `min-p`、`eta` 等
truncation policy 所允许的候选，比较对象应是 target model 在**相同 truncation
policy** 下的 sampling。拿它与未截断 target baseline 比较，会把 truncation 自身的
行为变化和 verification 的效果混在一起。

因此，一个可审计的实验至少要固定：

```text
target / draft model revision
+ tokenizer
+ temperature and truncation policy
+ verification rule
+ draft length / tree shape
+ precision and hardware
+ workload, concurrency and SLO
```

这里的 workload 不能只固定输入输出长度。随机 token、重复文本与真实请求即使 shape 相同，也可能让 target 产生不同可预测性的续写，改变 drafter 的接受长度和最优 draft depth；padding、position 协议与并发还会改变实际执行成本。因此应在相同模型、采样合同与长度切片下保留真实语义流量，并同时测 accepted progress、draft/verify 开销和端到端吞吐。高 batch 下较短 draft 可能更合适，不能从单请求 acceptance 较好就推出 fleet 收益。<!-- source-family:SF-2026-ARXIV-2604-09557 -->

高 batch 也不总意味着投机更难回本。短前缀时，并行验证可能更早用满算力，起草开销摊不掉；长前缀时，普通 target 每个串行步都要读随上下文和 batch 增长的历史 KV，一次验证多个位置才有机会摊薄这笔读取。[MagicDec 的受限对照](https://arxiv.org/html/2408.11049v1#S3)用初始 attention sinks 和近期窗口给 draft KV 设定预算；target verifier 仍读完整历史并决定提交，缩的是 proposal 的读取，不是 target 的历史。窗太小会损失草稿接受长度，宽验证和专用 GQA kernel 的实现成本也仍在。该论文采用 PG-19、固定 batch、greedy、每次 50 样本、生成 64 token；它支持一些长度与 batch 切片发生回本反转，短前缀高 batch 仍可退化。切换点须用目标硬件、模型、KV 布局与实际接受长度重测；保留普通 AR 和较短草稿作为同条件对照，不把论文拐点当动态调度阈值或 SLO 保证。<!-- source-family:SF-2024-ARXIV-2408-11049 -->

实际执行的 batch 也不等于 acceptance 的测量人口。为对齐 attention-DP 或 CUDA Graph 填入的占位请求会占用设备时间，却不应计入真实请求的接受率或平均接受长度。[TensorRT-LLM 的统计修正](https://github.com/NVIDIA/TensorRT-LLM/pull/16571)只在聚合时排除占位项，不改变调度、前向或采样。比较版本时要对齐统计人口，但端到端费用仍须计入 padding；修正计数不能证明生成质量或吞吐改善。

<!-- source-family:SF-2026-TRTLLM-SPEC-ACCEPTANCE-POPULATION -->

词表剪枝是另一条降低 proposal 成本的分支，却可能削弱跨语言、稀有 token 的长尾覆盖，使草稿更常被拒绝；在 exact target verification 仍成立时，这不等于最终 target 输出必然更差。需要分别验收 proposal 的接受效率与目标输出的 sampling/质量合同，而不是把两者混成一个准确率。作者 SPEED-Bench 的有限模型、B200及部分多卡配置还受 temperature、padding 与客户端并发实现影响，不支持通用合成流量偏差或生产 SLO 常数；语义分布变化、长尾 miss 或 draft 成本抵消收益时，完整词表、短 draft 和 target-only 仍是合理回退。

2026 年一项预印本把现有 lossy verification 归纳为 truncation-based 与
collaborative 两类，并报告 draft probability overshoot 是后者的重要 failure mode。
该 taxonomy 和经验结论仍属 `Status: Experimental`；本章只吸收更稳定的原则：
**放宽 exact verification 就是在修改 sampling contract，必须用 matched-policy
baseline 同时评估速度与质量。**

## Drafter 的演进：从辅助模型到受治理的 Serving Artifact

成本模型留下两项可以分别改进的量：降低 proposal 本身的时间，以及让同样的验证工作换来更长的 accepted prefix。先从独立小模型理解，再比较 target feature、共享主干、并行 block 与检索来源；这些是不同约束下的分支，不是取消旧方案的统一替换路线。

Classical speculative sampling 把 drafter 看作一个独立小模型。它语义清晰、可替换，却可能
因为与 target 的分布差距而很快拒绝。后续演进没有取消 verification contract，而是在不断
提高“便宜候选与 target 一致”的能力：

```text
independent small LM
→ EAGLE: reuse target top-layer features, feature-level autoregression
→ EAGLE-2: context-aware dynamic draft tree
→ EAGLE-3: direct token prediction + multi-layer feature fusion + training-time test
→ model-native MTP head
→ SpecForge training pipeline
→ versioned draft checkpoint / SpecBundle
```

图中的后半段表示从算法接口走向训练和产物治理的阅读路线，不表示 MTP、SpecForge 或 bundle 是 EAGLE 的直接技术后代；模型原生 head、独立 drafter 与 feature-coupled drafter 可以并存。

EAGLE 利用 target hidden features 降低近似难度，但 feature regression 也限制了 draft model
随数据扩展。EAGLE-3 去掉 feature prediction loss，融合 target 的低、中、高层 features，并在
训练时把 drafter 自己的多步输出重新喂回模型，以暴露 inference 时的 error accumulation。
这解决了 train/inference input mismatch，却让 drafter 更依赖 target architecture、selected
layers、LM head、tokenizer 和训练数据分布。

复用主模型特征，不一定要让主模型逐 token 参与起草。[Tandem 首版 §3–3.1](https://arxiv.org/html/2402.08644v1#S3)把这次交接放在块边界：块内由副模型逐 token 自回归，并读取自己在块内已算的表示；过块时主模型对上一块的 token 成块重算，经投影把主模型表示交给副模型，供后续块读取。裸 Tandem 的结果是这个混合模型的输出；接入 SPEED 才由主模型验证并纠正，按验证结果提交，未获接受的草稿状态不能作为下一轮已提交历史。逐位置比对、以主模型纠正首个分歧的 greedy 式规则及论文的质量对照，不证明任意随机方案无偏。即使冻结主模型，副模型和投影仍需适配训练；推理也要计入主模型的块计算、表示投影与搬运，以及副模型的逐步递推。接口不兼容或这些开销抵消收益时，保留独立 drafter 或 target-only。<!-- source-family:SF-2024-ARXIV-2402-08644 -->

除了让草稿更贴近 target，也可在**同一草稿 token 的层间**并行以缩短起草时间。[EasySpec 首版 §3](https://arxiv.org/html/2502.02493v1#S3) 让同组 Attention 层读取同一份已就绪的较早隐藏状态，取消这组 Attention 之间的输入依赖，MLP 与残差仍按原次序执行。这样生成的是近似 proposal，不能把原小模型的概率填进标准随机 verifier；要保持 target law，接受率和拒绝后的残余采样必须使用实际提案分布，且按原条件提交 target 状态。即使候选 token 被接受，近似草稿 KV 也全部丢弃：把已接受前缀的新增 token 与 verifier 给的下一 token 拼成一段，在草稿模型上按层顺序重算，以 token 并行补齐草稿 KV，再开始下一轮。验证权与两套缓存各自独立；重算、通信和接受率损失必须一起验算，无法抵消时保留串行草稿或 target-only。<!-- source-family:SF-2025-ARXIV-2502-02493 -->

短草稿也可以沿两个不同轴组织依赖：先融合target少数层状态，以causalattention读取已提交context，再用位置专用投影展开多个draft槽，只在这些槽内作双向attention后并行预测token。[SpecFormer的受限分支](https://arxiv.org/html/2511.20340v1#Sx3)不必靠串行小模型先写完全部草稿，也不让双向槽看见真实未来；位置参数与draft长度改变会同时改变proposal和费用。Target层/归一、位置投影、draftmask、LMhead与实际verifier须一起绑定；非自回归预测本身不保targetlaw，随机接受/残差与KV提交仍按本章独立合同验收。按draft位依次投词表并累积hidden梯度可降低训练临时峰值，却不免head训练或反向；自蒸馏也新增base生成费，不能由异teacher反退认证任何数据都必须重造。有限小token预算吞吐优于受限对手，不是对方全优化配置或全部流量SLO；roofline的权重读数与κ只是代理，更多草稿/更宽头未必更快。全部造数、四层状态、头训练/计算、验证和拒绝回收均付费；预测、mask或净收益不合时，保短固定草稿、因果/独立drafter与target-only，不由更大batch下局部TPS签发无损、零空闲费用或普遍提速。<!-- source-family:SF-2025-ARXIV-2511-20340 -->

并行预测还要选一个问题：让每个草稿槽独立猜 token，还是让草稿在同一前向中学习选择之间的依赖，每个位置只读取该位及此前因果可见的采样变量？[一种共享辅助随机数的分支](https://arxiv.org/html/2512.21323v1#S2.SS3)采用后者；随机数只确定给定条件下如何取样，不是提前看到了真实后缀。有限草稿并不自动实现理论上的联合分布：验证器要在同一前缀和采样规则下复用对应随机数，逐位置比较其 target 选择；首个分歧提交 target 的纠正 token，取消未确认后缀。报告的接受长度含该纠正 token，不能直接当草稿完全一致的长度，也不等墙钟收益。辅助变量编码、蒸馏和验证仍付费；随机数无法可靠对齐、接受过短或验证成本占主导时，保留现有独立 drafter 或 target-only 解码。 <!-- source-family:SF-2025-ARXIV-2512-21323 -->

多模态 target 的不同深度还可能保留不同类型的条件，固定抽取少数层未必最适合容量较小的 drafter。一个替代接口把同一 token 在各 target 层的只读特征作为一组 key/value，让跨 token 共享的 learned queries 沿深度轴聚合，再经独立的中间 decoder 转成 draft 输入；随后才由轻量 draft 层递推候选。这不是扩大时间历史，也不把聚合结果当作已验证的 target KV。[受限多模态分支](https://arxiv.org/html/2509.18824v1#S3.SS1)还用 residual、零初始化和 target 分布加硬标签监督来降低接口适配难度，但接受长度只说明 proposal 更容易被消费，不证明每个组件独立有效或任意采样分布不变。全部层特征的提取、临时存储与搬运、中间聚合、draft 训练和验证仍须计费，target 版本、层集合或模态输入改变时要重验接口；生成分支换成少步模型后，即使恢复原理解权重，变化的图像及 latent 上下文也不能自动继承原质量。接受量、状态兼容或净收益不合适时，保留固定少数层融合、较小独立 drafter 或普通 target decoding，最终输出与 prefix 提交仍由原验证合同决定。

<!-- source-family:SF-2025-ARXIV-2509-18824 -->

如果既不能重训目标，又不希望为独立 drafter 多驻留一份权重，可以在同一个 checkpoint 内构造便宜的近似前向。[Draft & Verify v1 §3–4](https://arxiv.org/html/2309.08168v1#S3)只在起草时跳过离线选定的 Attention 或 MLP 子层，不要求把主干按连续浅层和深层切开。在线置信阈值决定何时停止提议，完整目标模型才负责验证：greedy 时逐位比对 top-1，首个分歧由目标模型纠正、后续草稿丢弃。跳过更多计算会降低起草代价，也可能降低接受率；选层、被拒草稿、状态管理和完整验证都要计费。这里不改原目标权重，不等于零额外状态、有限精度下逐位一致或任意 sampling 规则均已验收。 <!-- source-family:SF-2023-ARXIV-2309-08168 -->

如果允许重训目标主干，起草和验证还可以分用**同一前向的前、后两段**。[LayerSkip 首版 §4、§6、附录 A.4](https://arxiv.org/html/2404.16710v1)在训练时让靠后的层更常被跳过，并在不同深度用同一个 LM head 加早退损失，让浅层预测更有用，而不是在每层加一个独立头。推理时先用连续的前 `E` 层自回归起草；验证时复用已算的浅层 KV 和切分处激活，让剩余 `L−E` 层一次处理草稿块。对照是该 checkpoint 的完整深度解码：greedy 路径只提交与完整模型一致的前缀，由完整模型纠正首个分歧，并回收未提交状态。单独早退没有这项保证，这些实验也不证明任意采样均保持原分布。起草深度越深越可能提高接受率，却抬高逐步起草成本；还要计入重训、切分处临时状态及验证。不能重训原目标或接受收益不足时，原权重跳层、独立 drafter 与 target-only 解码仍有价值。 <!-- source-family:SF-2024-ARXIV-2404-16710 -->

如果希望保留已适配的完整 backbone，也可以让浅层承担 draft，但冻结主干，只训练小 imitation 网络将浅层 hidden 映到末层附近的表征，复用原 LM head；浅层 KV 则供 full verifier 继续执行。[受限VLM自投机对照](https://arxiv.org/html/2510.22641v1)用末四层融合及CE/cosine/KD改善proposal，保住目标权重并不让浅层预测本身正确。Greedy逐token验证/首错纠正仍决定commit，sampling分布保持须另证，拒绝后provisional KV也须回收。Imitation训练、共享状态管理、起草与完整验证全计费；短一两token回答难摊销，平均per-token倍率不是tail-SLO。接口、接受率或净收益失配时保普通target、独立drafter或较保守层数，不因来自同一backbone就省略验证。
<!-- source-family:SF-2025-ARXIV-2510-22641 -->

MTP 把候选预测头放进目标模型训练或 checkpoint，省去寻找另一套小模型并提高架构一致性；
旧的独立 drafter 仍适合没有原生 MTP head、需要独立更新或跨 runtime 复用的 target。两者都
必须由 full target verification 决定 accepted prefix，不能因为 drafter “来自 target”就绕过
sampling correctness。

<!-- semantic-body-binding:SF-2026-ARXIV-2609-36590:start -->
同模型复用还有一条不同于 early exit 或新增 MTP head 的分支：完整 verification 已为前缀产生深层 KV，下一轮只让末端薄层读取这份 cache，并把最新 token 的 raw embedding 直接送入薄层起草，避免重新执行大多数前层。SEED 在所测模型中使用最后两层；这里的“cross-attention”只是标准 self-attention 读取缓存的描述，不是新加的 encoder–decoder 模块。浅输入起草态仍属 provisional，完整 verifier 只提交 accepted prefix 对应的深层状态，拒绝后的候选及 cache 不能进入下一轮 committed prefix。

这也不是 training-free 跳层：AR cross-entropy 与 block-causal speculative loss 联合训练，才让薄层适应“已验证深前缀 + 当前浅输入”。Verification authority 因而是重新训练后的 target，不保证保持原 checkpoint 分布。薄层加深能改善候选却增加 draft 成本；深表征 probe 是动机而非因果证明。Qwen3-1.7B/4B-Base、逐任务 SFT、greedy、单 A6000 的实验不证明大模型或生产并发收益，代码未复现；无法重训、兼容身份变化或收益不足时，仍选独立 drafter、原生 MTP 或普通 target decoding。[exact-v1 §4.1–4.3、§5、AppA](https://arxiv.org/html/2609.36590v1)
<!-- semantic-body-binding:SF-2026-ARXIV-2609-36590:end -->

不能再直接复用的cache，也未必只能等待丢弃：prompt编辑使旧suffix的KV失去精确前缀资格后，可将其重定位成provisional状态，先提出草稿，同时由另一实例重算新prompt的exact KV。[一条PD服务分支](https://arxiv.org/html/2611.18459v1#S4)只利用这段修复等待，不让重旋位置代替重算依赖；异步覆盖期间混合新旧数据的读口也仅供proposal。Exact全部传输完成且无load error之后，验证必须换回exact块，重新计算草稿自身KV，仅发布接受前缀和修正后的状态；未验证块不能进入prefixcache。重算者写入的registered块须保留到所有远端写完成，本地scratch亦待使用者退出才回收，abort或抢占不提前释放。可投机窗口还受decode空槽与staging干扰限制，ready请求优先；全部重算、旧cache驻留/搬移、草稿及拒绝、验证和被扰动请求都计费。两实例cache格式、block/并行支持或完整收益不合时，停止投机并回普通remote-KV等待，不由较高acceptance、无同步proposal读口或少数fingerprint测试批准exactcache复用、任意硬件race安全和净提速。<!-- source-family:SF-2026-ARXIV-2611-18459 -->

候选来源还可以更轻：不训练独立 drafter，也不新增原生 MTP head，而是从 target model 的 hidden
state 在 embedding space 探测未来 token，再交给 target exact verification。它把 proposal-source
演进补成三条并列分支：

```text
independent draft checkpoint
| target-coupled learned MTP head
| training-free latent / embedding probe
→ exact target verification
```

Training-free 不等于 free：tree construction、nearest-token search、额外 hidden-state access 和较低
acceptance 都可能抵消收益；公开实现、TP、并发与 stochastic sampling 语义若未验证，就只能保持
Experimental。独立 drafter 在 artifact 可治理和接受率更高时继续合理；原生 MTP 在训练链可控制时更
紧密；latent probe 适合不能重训 target、又能接受受限候选质量的场景。

Training-free 的 embedding probe 还可以不训练特殊 token：先用当前 prompt 的 embedding 均值填充额外 mask slots，随后随已生成 token 更新这份向量；各 slot 共享值，却以不同 position 与祖先 context 提出未来 token 候选。Tree expansion 和重复 token 裁枝只管理 proposal，target verifier 仍决定同一已接受 prefix 的输出与 KV commit；不能把 mask 表征或候选置信度当作未来真值。预算也要包含 root、draft 与 mask 的全部处理位置，而不是只报树节点数。<!-- source-family:SF-2026-ARXIV-2603-17942 -->

[有限原证](https://arxiv.org/html/2603.17942v1)与[受影响修订](https://arxiv.org/html/2603.17942v2)支持这条候选来源，但不授 cosine 相似度的普遍保证、随机采样分布审计或全部模型加速。Mask/PID 复用依赖静态树；额外 forward、候选选择、KV 与回滚仍计费，naive 实现可比普通 AR 更慢，复制丰富的任务也可由 lexical baseline 胜出。更多 mask 不一定改善收益，版本间硬件与计时口径不能混合。Prompt 统计失配、验证语义未落实或完整费用不值得时，保留普通 target decoding、lexical proposal、独立 drafter 或已训练 MTP，而不因“training-free”静默覆盖它们。

当 EAGLE-3 进入工程系统，问题继续从算法迁移到 artifact lifecycle。SpecForge 的 online
mode 在训练时运行 target、减少磁盘但需要更多 GPU；offline mode 预先物化 hidden states，
降低同时驻留的算力需求，却增加 TB 级数据、target-version coupling 与再生成成本。SpecBundle
进一步把 draft weights 发布成面向特定 target 的版本化产物。这条演进的长期结论是：

```text
draft artifact identity
= target revision + tokenizer/template + feature contract
+ training data/generator + draft architecture + verification runtime
```

Target weights、chat template、domain mix 或 runtime kernel 改变后，acceptance length 可能
漂移而 correctness tests 仍通过。平台因此要同时做 compatibility gate、acceptance/SLO
canary、rollback 和 provenance。作者报告的 speedup 只在其模型、数据、硬件、batch 和
参数条件内成立；不能把某个 draft bundle 当成可跨 target 通用的加速插件。

若仍保留独立自回归drafter，架构也不必先人工固定再只学teacher。可以从target出发，用连续gate选择层、attention结构与FFN通道，同时拟合target自产response与硬件特定的延迟代理；后者先由真实dense架构的single-token测量训练，再冻结供gate反传。最终须把gate实体化为较小dense模型并继续适配，软mask本身不批准物理省费。[受限目标派生草稿](https://arxiv.org/html/2610.34103v1#S4)展示这条联合选择，但response CE与预测延迟只是代理，不保证最佳接受长度、实际kernel效率或全请求净速；target仍独占验证/commit。应绑定测量硬件、序列与batch、目标decode和剪枝/恢复版本，重新验离散架构的真实draft/verify开销与原target合同；造数、架构profiling、predictor、联合搜索和恢复训练全计费，代理/质量或摊销预算不合时保手工较小draft、普通蒸馏与target-only，不由更少参数或更低CE批准lossless与通用加速。<!-- source-family:SF-2026-ARXIV-2610-34103 -->

Draft path 也可以从 autoregressive model 演进为并行 refinement model。Diffusion/block draft 能一次提出多个 provisional tokens，减少 draft critical path；若再注入 target hidden features，可提高候选与目标分布的匹配。它没有改变 correctness owner：target 仍必须执行 exact verification，拒绝后只提交已验证 prefix。

```text
target feature snapshot
→ parallel block proposal
→ target exact verify
→ commit accepted prefix / rollback remainder
```

这条路线新增 target-feature interface、block denoising schedule、feature/cache compatibility 与专用 runtime；draft 更快也可能因接受率、verification batch 或并发机会成本而得不偿失。Autoregressive drafter 在实现成熟、target coupling 低或短 draft 足够时继续成立。

当并行 proposal 足够便宜时，不必先把每块修到高接受率。可用极少去噪提出一小段，再以本轮草稿自身的置信度决定是否追加下一段；遇低置信就停止扩长，仍把已有整段交给 target 验证。[有限 greedy 对照](https://arxiv.org/html/2512.20573v1#S4)中，上一轮的接受率不足以预测当前片段；降低每次起草的费用可容忍较低接受比例，容易片段少做几轮 target 验证才是另一项收益。置信度不是允许提交的证据，候选观察后才决定长度也不自动保持随机采样分布；还要测 target 验证长块与并发机会成本，置信或费用失配时保固定短窗和 target-only。 <!-- source-family:SF-2025-ARXIV-2512-20573 -->

若 block-diffusion 模型在 block size 收缩为 1 时本身退化成 autoregressive factorization，同一组权重还可以在两个执行模式间切换：正常 block decoding 负责并行 proposal，block-size-1 路径负责逐 token verification。它避免维护独立 verifier 或再蒸馏一个模型，但没有消除额外 forward；因此轻量 router 只能根据当前状态决定“本轮验证是否可能回本”，而不能改变 acceptance 与 commit 规则。

这种 self-speculation 把风险从 model-version mismatch 转成 mode-switch correctness、router calibration、两种 cache/state layout 的一致性和失败后的重算。接受率低、block 很短或 router 开销接近节省时，直接 diffusion decode 仍更合理；需要严格 target-distribution 等价时，仍必须证明 block-size-1 路径就是 authoritative verifier。`arXiv:2603.25702v1` 只在 §4.1–§4.4 的 same-model block-size-one verifier、routing policy 与 fallback，以及 §5–§6 所披露的模型、任务和实验边界内支持该分支，不证明其他 diffusion 架构或 serving workload 获得相同收益。<!-- source-family:SF-2026-ARXIV-2603-25702 -->

Hybrid backbone 的 self-speculation 还取决于 **component composition topology**，不能从“模型包含 local attention、SSM 或 recurrent block”直接推出某一层可以成为 drafter。可用的 proposal path 必须保留目标函数所需的信息流，并为被跳过组件定义可重放的 provisional state；target 拒绝候选时，KV、recurrent state、SSM state 与 token frontier 要回到同一 commit point。

```text
component graph + committed state frontier
→ choose one topology-valid proposal subpath
→ produce tokens and provisional component states
→ target verifies under the full path
→ atomically commit all states or roll back all states
```

较短 subpath 以更低 draft cost 换 representation gap、跨组件 state conversion 和更复杂 rollback。组件顺序改变、state interface 不稳定或 acceptance 不能覆盖转换成本时，独立 AR drafter 或不做 speculation 更合理；component presence 只用于发现候选，不是 admission evidence。

<!-- source-family:SF-COMPONENT-AWARE-SELF-SPECULATION -->

维持rollback资格本身也可能让投机不回本：某些recurrent NPU路径一旦要求每token中间state，就会把大段Prefill从matrix kernel切成逐token vector更新，而短GUI动作根本省不回这笔费用。[受限hybrid实现](https://arxiv.org/html/2610.26660v1#S4.SS3)当n≥K且只需末K份state时，先用chunk/matrix路径处理前n−K+1个token并保存首个所需state，再对末K−1个逐token留snapshot；verification让多候选column共享同一weight-block读取，trimmed drafthead也须映回原tokenID、交完整target词表验证。这降低的是有界rollback与验证成本，不改变target拥有接受/提交的责任，也不由单步action相同授任意采样分布等价。少量stateplanes、draftmatrix、checkpointcopy及kernel支持均计费；原基线中speculation更慢，截图编码、短batch、thermal与并发又可主导总时间。需在相同model/precision、prompt形状与冷却条件下分别验完整step、质量及总内存/能量；所需state、数值或净预算不合时，保留原无投机或短draft路径，不能从短输出或较高acceptance推定投机必赚。<!-- source-family:SF-2026-ARXIV-2610-26660 -->

对于重复使用同一组权重的 **looped LM**，浅递归深度已经能产生 draft，完整深度才是 target。朴素的“先 draft 一段、再整段验证”容易实现和回滚，却把两个阶段串行隔开；当不同 token 分别处于不同递归深度时，可以将它们组成同一批次，令新位置继续浅层提议、旧位置同时向完整验证推进。这里摊薄的是重复读取共享权重所需的串行调用，不是减少每个已提交 token 必经的目标计算。拒绝时只清空未确认前缀之后的在途位置，完整深度输出仍拥有唯一 commit 权。

这个波前调度用更宽的在途状态与跨深度 KV 访问换取更少的串行间隙：上下文变长或请求批量增大时，KV 流量和计算会吃掉收益。即使不共享跨深度 KV，重排 batch 与 reduction 后也不能保证 BF16 逐 token 重放等同普通 AR；跨递归深度共享 KV 虽可缓解流量，却可能进一步改变原模型读到的状态，必须另作为近似分支评估，不能沿用 exact self-speculation 的保证。它是 looped 架构的条件性选择，普通固定深度模型、KV 流量占主导或浅层 draft 命中率低时，分阶段验证或直接 decode 仍可能更合适。<!-- source-family:SF-2026-ARXIV-2609-23033 -->

完整深度拥有commit权，并不要求错误草稿也一路跑到完整深度才丢弃。可在looped波前中加入多个中间readout检查：按深到浅处理组，首次不符就更正该位置并使自身和后继状态失效，停止本步后续admission；只有full-depth在已确认前缀上才真正提交。[LoopSkim的受限分支](https://arxiv.org/html/2611.19896v1#S3)沿用下文按位置固定的采样noise，带随机初态的模型还固定该位置的初态，使重选/重启改变提前计算而非最终目标；这份资格依赖精确算术、AR一致的状态与失效规则，不从共享seed取得BF16逐token同轨。中途检查可少浪费错误后继计算，却扩大在途position、读出与总loop工作；head还增加训练费，长context/大batch要重选配置。全部lookup、检查、KV/初态、预填充与capture及独立质量回归均计费；浮点状态、接受进度或净预算不合时保原波前/分阶段验证或普通AR，不由decode倍率与有限FP32同轨批准低精度lossless、能耗或生产SLO。<!-- source-family:SF-2026-ARXIV-2611-19896 -->

若同一网络本就支持AR验证与diffusion起草，还可让两种attention模式在同一次call中消费同一已确认旧prefix：AR侧核上一轮draft，diffusion侧同时提出旧prefix之后的W个位置，而不等待本轮新接受的内容。提交匹配前缀和一个target更正/bonus共A个token后，丢掉新proposal前A个位置，只把未决suffix带入下一轮。[受限packed self-speculation](https://arxiv.org/html/2610.33379v1#S3.SS1)由此将新增uncached计算位置保持为O(W)，却付出更旧条件与更短draft，不能把并行提出的Z当作已经验证或让它写入永久target历史。

单call仍须分别保AR因果验证与draft可见性、原position/cache映射和拒绝后的截断；mask位置的KV不等预测token的KV，更正token还须在后续call真正进入cache。共享weights不证明错误mask或低精度packing等价，所测greedy也出现少量输出分轨。少call比较还要求同一位置一旦被draft正确预测，增加已确认context就不再变错，这不是普通模型天然满足的单调性，也不等于少walltime；随机采样必须另核真实条件proposal与rejection/residual，不能从greedy实验补造。原双模式适配、全部packedforward、padding/mask与cache维护、hostreconcile和输出回归均付费；支持、命中率或净预算不合时，保两call串行draft/verify、较小W与target-only，不以共享主干或线性新增位置签发无损热替换和生产SLO。<!-- source-family:SF-2026-ARXIV-2610-33379 -->

普通分层 target 也可以提出一条 pre-step 起草调度：不同在途 token 各取当时已经算出的浅、中、深 features，最新位置只用 embedding，让 speculator 的工作尝试与下一 stage 推进重叠，而不是等待全深度状态。[受限 pipeline 提案](https://arxiv.org/html/2605.30852v1)因此把 feature 深度和采集时点纳入 drafter 身份；只有 target 表示已完成的位置，其 speculator KV 才可跨步复用，未完成尾部必须刷新。拒绝后须一起截断 target KV、清空在途状态并以更正前缀重种，greedy 全深度匹配才有提交权；随机采样仍需完整 proposal/rejection 合同，不能从一句 standard sampling 补造严格同分布实现。该 v1 的公开实现尚无真正 stage 异步，理想等 stage 和 draft 完全隐藏也不由层数证明；特征搬移、训练、flush/refill 与全部调度均付费。阶段不平衡、cache 失配或净收益未兑现时，保留串行验证、独立 drafter 与普通 target decode，不将 acceptance-length 代理当墙钟加速。<!-- source-family:SF-2026-ARXIV-2605-30852 -->

当target本身被切到多台设备时，填补空泡还可以靠持续验证同一棵proposal树，而不是等待整树验证完再重起草：按路径累积概率优先送入高分节点，同时维持祖先先于后代的拓扑顺序；某一草稿分段走完全部target stages后，才把接受前缀与新target token交回draft侧决定续树。[受限边缘流水线分支](https://arxiv.org/html/2507.02620v1#S3)要求所有stage按同一全局保留集合修剪局部token、位置/mask和KV；新target token不在剩余树中时，应结束该轮并重建，不能为保持忙碌继续消费失效分支。合法拓扑只解决依赖顺序，不单独证明随机采样的target分布契约；target仍独占接受与提交。草稿树、在途状态、索引广播及flush/refill都有费用，五台Jetson上的短输出局部实验也不授高并发服务SLO。阶段不平衡、网络或接受率使净收益失配时，保留分阶段验证、短固定proposal与target-only路径，不以pipeline利用率代替完整时延、质量和状态一致性验收。<!-- source-family:SF-2025-ARXIV-2507-02620 -->

若两条路径共享同一份量化权重，仍可让草稿以更低的激活精度前进，验证用原目标路径重算。[QSpec 的受限构造](https://arxiv.org/html/2410.11305v1#S3.SS1)以 W4A4 产生临时草稿及 KV，以 W4A16 按同一已确认前缀逐位置核对 greedy top-1。接受区间的临时 KV 由目标路径实际计算的 KV 覆盖；首次不符时丢弃未确认尾部，目标给出该位置的更正 token，其缓存需等该 token 真实经过目标计算后再提交。下一轮因此读取已确认状态，同时避免保两份持久前缀。权重共享仍要结算低激活精度算子、临时缓存、重算和覆盖的费用；实验只支持所列 W4A16 目标及确定性接受方式，随机采样分布、逐 bit 协议或等价于未量化目标均需独立验收。缓存布局、接受率或净延迟不合时，保留目标路径直接解码。 <!-- source-family:SF-2024-ARXIV-2410-11305 -->

同一份权重的复用还可以发生在 bit planes，而不只发生在递归深度或 block 模式。把 target 的权重与 KV 统一存为 shared-exponent BFP，按 batch/context 校准 draft 的 weight/KV 精度对，draft 只读高位 planes，验证再读完整表示；bit-plane-major 布局与可变位数 datapath 才能把少读 bits 变成实际少搬运/少计算。Key 的跨 channel 分组尚未满时仍需临时 buffer，草稿也产生 provisional KV；省独立权重副本不等零额外状态，只有已接受前缀可进入持久状态。<!-- source-family:SF-2026-ARXIV-2610-22877 -->

[BS-Spec 的受限构造](https://arxiv.org/html/2610.22877v1)把 target 本身改为 BFP9 权重/KV、activation仍 BF16，验证权威因此相对该 target，不能直接继承原 BF16 分布的等价声明。少量任务 accuracy 近似不证明泛任务无损；更低 draft bits 还可能因接受率损失而不回本。其 LUT/bit-serial 执行与速度来自28nm综合及 SRAM/HBM cycle模型，QuantSpec也被重映到自制 systolic baseline，不是现有GPU直接收益或实芯片服务SLO。离线接受率/精度校准、target转换、分组buffer、临时KV、LUT与完整draft/verify均付费；格式不可按plane读取、支持或净费用失配时保留原精度target、独立drafter或普通AR，不由单副本签发零存储与通用加速。<!-- source-family:SF-2026-ARXIV-2610-22877 -->

并行 draft 还要分别解决两个容易混淆的问题。第一是 **architecture dependency**：完全独立的 block proposals
延迟低，却忽略 block 内因果关系；轻量 causal encoder 或低秩 correction 可以在不恢复完整逐 token critical path
的前提下修正后续候选。第二是 **training distribution**：若 drafter 只在 target/SFT prefixes 上学习，部署时却连续
消费自己的错误 proposal，就会遇到 exposure mismatch；target-assisted rollout 与 verification-error replay 可以
把被拒状态重新纳入训练。

```text
parallel proposal backbone
→ cheap intra-block causal correction
→ drafter-owned rollout states
→ target verification-error replay
→ exact target commit
```

两条改进可以组合，却不互相证明：架构修正不能自动解决 on-policy drift，on-policy data 也不能保证 runtime
kernel 更快。Domino 与 Draft-OPD 分别为这两条分支提供受限实验；其结果绑定作者的 Qwen、A100、Transformers/
SGLang、低并发和训练合同，不能外推为通用倍数。经典独立 AR drafter 在实现简单、数据有限或可独立升级时仍合理。

Draft 的 cache 选择还有随输出增长而过时的问题：prefill 中重要的位置不一定持续支持后续长输出，固定活跃 KV 预算下可在近期 token 与历史显著位置间重新分配，并用较稀疏的自适应刷新摊薄重评分；训练时暴露稀疏 attention mask，则能单独改善压缩后的 target agreement。这些变化只提高 proposal 的可用性，target verifier 的接受权不变。[RIFT 的受限对照](https://arxiv.org/html/2610.31098v1)主要测 acceptance length，刷新还要求完整 draft 历史继续留在 HBM 或外存，所以较小 active cache 不是总 KV 消失，也不是端到端加速证书。全历史存储、评分、搬运、额外训练与验证都要计费；短输出、刷新成本高或 alignment 回归时，静态保守选择、较大预算和原 drafter 仍合理。<!-- source-family:SF-2026-ARXIV-2610-31098 -->

### Chain Depth 会累积 Attention Drift

把 drafter 误差只归因于参数量差距，在短 proposal 中常够用；chain depth 增长后，hidden norm 与自生成 token 的 attention share 可能逐步偏移，使候选在进入 verifier 前已经离开 target 的高概率路径。Runtime 可按深度观测漂移，在 calibration 支持的阈值处执行 normalization、缩短 draft 或提前终止，但 target-only acceptance 始终保留唯一 correctness 与 commit authority。

更细的深度监控和归一化会增加统计状态、训练校准与控制分支，阈值漂移也可能过早终止有价值的 proposal。短 draft、接受率稳定或监控成本高时，原有固定策略仍成立；观测失配时应回退短链或关闭 speculation。exact-v1 只支持论文披露的模型、训练和 benchmark，不证明生产尾延迟的普适改善。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-09992 -->

### Attention 转换必须保持 Draft Function，而不只是压缩 KV

把已有 MHA/GQA checkpoint 转换成 MLA，可以缩小 draft model 的 cache；若只优化 weight reconstruction、低秩误差或 standalone perplexity，转换后的模型仍可能作为普通生成器工作，却因 proposal ranking 与 target 偏离而显著降低 speculative acceptance。这里约束已经改变：draft 的成功标准不是独立生成质量，而是单位 draft/verify 成本下的 target agreement。

因此转换可以增加一个 training-time-only 的 functional reconstruction 阶段：冻结原 attention block，以真实 calibration hidden states 为输入，优化转换后模块的 query/KV projections，使其在 output projection 之后逼近原模块响应；随后再用 target acceptance 和端到端 output-token throughput 验证，而不是只看重建误差。

```text
MHA/GQA checkpoint
→ MLA structural conversion
→ reconstruct post-projection attention function
→ measure draft-target acceptance under exact verifier
→ deploy unchanged MLA cache and inference graph
```

这个机制保持 target 为唯一 correctness owner，也不需要读取 verifier logits 作为训练监督；代价是额外 calibration data、转换训练、artifact lineage 和 backend-specific 验证。功能逼近并不保证所有任务都改善，draft size、converter、backend 与模型 family 仍会交互。若 drafter 不需要架构转换、转换后的 acceptance 已足够，或维护额外训练 artifact 的成本高于 cache 收益，原始 draft model 继续成立。

浅层 drafter 还可把近期/草稿位置的交互与已提交历史分开：[HyFlash](https://arxiv.org/html/2611.07263v1#S3)以 local attention 处理前者，以固定递归状态压缩已提交的 target features。只有真实 commit 才推进这份 memory，拒绝的 proposal 不能进入历史；递归摘要是容量受限的 proposal 先验，不改变 target 验证权限，也不保证保留任意远程细节。所报约 5 MiB 仅是该逻辑状态，不含 drafter 权重、target KV 与 workspace；训练、状态更新和完整 draft/verify 费用仍计。历史失真、acceptance 或净吞吐不合时，增大可读历史或回原 drafter，不由常数 memory 批准 lossless 历史。
<!-- source-family:SF-2026-ARXIV-2611-07263 -->

并行 drafter 的另一个独立压力是随 prefix 与并发增长的 **drafter-side KV**。为每个历史位置从 target hidden state 投影一套 draft KV，条件信息丰富，接口也容易训练，却复制了随请求长度增长的驻留状态；直接读取 target KV 可省掉副本，但可能失去最后位置 hidden state 已汇聚的上下文摘要，并让较远的 draft token 更难命中。一种条件性分支让 drafter 只读 target 已提交前缀的既有 KV，以最后位置 hidden state 初始化有界 recurrent state，再生成并行 proposal；这不阻止 target 在接受后继续写自己的 KV，target 仍单独验证和提交。它把额外 KV 容量换成 target/drafter 层维度与位置编码兼容、混合 backbone 计算和版本耦合。短输入、低并发或接口不兼容时，独立 KV 的旧方案仍较简单且可能更快；因此验收应同时量接受长度、实际 KV 占用和并发吞吐，而非只看单请求 draft 质量。<!-- source-family:SF-2026-ARXIV-2609-24197 -->

若 target 本身包含 gated linear Attention，drafter 还可以读取已经存在的 recurrent matrix，而不另建随 token 数增长的 context source。每个 draft 位置从自身表示产生一个 learned query，向同一份已提交 prefix state 读取不同方向的关联，再以低秩投影与 residual 注入草稿层；读操作不推进 target state。它补充了既有 hidden features，却不能恢复未来 token 尚未写入的内容，也没有证明完整多层 hidden features 必然不足。Target 仍按原规则验证，在接受与更正后才更新正式 KV、recurrent state 和输出；拒绝分支不能成为下一轮 reader 的历史。

这里固定的是新增 context source 的尺寸，不是 hybrid target 的全部缓存或实际 memory traffic。低秩读取仍须准备完整源 state，gather、归一化与 feature packing 也会吃掉接受长度收益；因此 reader 需要和不读 state 的同预算适配 drafter 对照，而不能把全部继续训练收益归给接口。[ReaDy 的受限对照](https://arxiv.org/html/2610.20503v1)只支持 Qwen3.8-27B、单 B200、BF16、并发1、greedy、block7/最长1024输出及排除 Prefill 的 Decode TPS，不能批准生产 SLO、随机采样或其他架构。没有兼容 recurrent state、读状态成本难摊销或接受率下降时，保留原 hidden-feature/独立 drafter 与 target-only 路径。<!-- source-family:SF-2026-ARXIV-2610-20503 -->

即使上下文来源不变，短窗训练的轻量drafter也可能因远距离位置映射失配而降低接受率。直接裁近期窗口最省读取，但丢掉全部远证据；另一分支只改draft Attention：local仍保留精确相对位置，far条目共享一个虚位置，并保留全部历史。未旋转key的side cache让query一次旋转后读取远区；这里压掉的是远区细粒度位置，不是内容、数量或target的原位置语义，target仍独立验证并拥有commit。

远区条目变多还会稀释注意力，因此段内sharpness与far相对local的总mass须分别控制，不能只把位置映射改掉就认为长窗问题已解。[FOLD的有限长上下文对照](https://arxiv.org/html/2610.20392v1)不改变target verifier，却仍需线性随历史增长的读取与额外side cache；排Prefill的单请求greedy TPOT和request速度比均值不授高并发或端到端SLO。部分streaming基线更快、短窗及低接受组仍有反侧。映射、side-cache revision与内存占用需和drafter一起验收；读完整历史不合算、接受率退步或显存不足时，保留近期窗口、已验证检索、原drafter或target-only。<!-- source-family:SF-2026-ARXIV-2610-20392 -->

### 多模态 Drafter 应按状态取证，而不是固定携带视觉预算

不同任务和 decode 阶段需要的视觉证据并不相同：固定少量 token 会削弱 grounding，固定大量 token 又会拖慢 drafter 并降低接受率。可复用视觉 memory 配合有界、state-conditioned retrieval，把视觉读出作为 hidden-state correction 而不是反复插入自回归上下文，可以改善 cache 复用。它仍需在目标模型、视觉任务和质量门槛下校准；动态取证错误必须能退回完整视觉条件。
<!-- source-family: arxiv:2608.22883v1; semantic-body-binding: state-conditioned-visual-speculation -->

视觉取证还可以在训练与推理之间分离。直接让小 drafter 读取完整 visual KV，条件最直接，在容量足够时仍合理；长视觉序列却可能稀释 attention 并压低接受长度。一条替代分支在训练时用 target 中层 visual state bridge 和递归 multi-token prediction 适配 drafter，推理时只消费 target 已融合视觉的 text hidden states 与有界 text window，把完整视觉计算留给 target。它不是从整个系统删除视觉，也不把 draft 的窄视图授为完整 evidence；target 继续拥有 verification、输出分布责任与 accepted-prefix commit。

Bridge、hidden-state interface 和训练分布新增耦合，不能由训练用过视觉推断任意任务在推理时都能少读视觉。[受限实验](https://arxiv.org/html/2602.15318v1)中，25k visual tokens 的平均接受长度可由1.21恢复到4.37，但短序列消融也有3.82→3.79的小幅退步；LLaVA-OneVision7B/L20、temp0的平均 decode speedup 为2.82，而包含 prefill 的 end-to-end speedup 为1.93。Prefill 仍付费，训练与接口成本也未被这两个比率消除；受测任务不证明全部质量、并发或 SLO，更不等于本书已核验 lossless 实现。接口漂移、接受率或独立质量回归时，退回完整视觉条件、较简单 draft 或普通 target decode，不让局部长序列收益覆盖这些旧分支。<!-- source-family:SF-2026-ARXIV-2602-15318 -->

### 同模型窗口复用仍要重新核验 Proposal

同一causal AR模型也可并行检查一个Jacobi草稿窗口，而不另训小drafter：把尚未完成的后缀当条件一次前向，连续prefix经概率验收，首拒绝点校准重采，再让部分高confidence后缀作为下一轮proposal。[SJD++的有限图像分支](https://arxiv.org/html/2512.07503v1#S4)复用的是未提交token，不是已验prefix或可无条件沿用的KV；普通causal前向也没有获得任意坐标条件oracle。Confidence筛选/保留会改变实际proposal law，下一轮不能仅把旧prefix下p值当q就继承精确分布；topK/CFG、零支持和residual归一亦须匹配真实采样。本分支只保有限速度-质量工作点，不把SJD的理论断言、两个logp矩或同seed外观转给SJD++作无损保证。原imagebench有FID/HPS/CLIP和部分composition反退，步数比与其倒数也不能混用；较大窗口/空间repeat可能增加算力与连续artifact。全部prefill、窗口forward/旧p与draft驻留、验证/补采、解码及独立分布/内容回归都付费。提案law、质量或净预算未核时，保较短窗、重新制备draft与target-only，不由免训练、少NFE或高confidence批准精确采样和普遍实时。
<!-- source-family:SF-2025-ARXIV-2512-07503 -->

Jacobi窗口还可以先通过训练适配，而不只对原checkpoint换执行次序：把逐渐加噪的轨迹与clean参照打包，以consistency和AR目标共同更新模型，再在部署对并行proposal逐步核验。[Jacobi Forcing的受限分支](https://arxiv.org/html/2512.14681v1#S3)中的greedy等价参照因而是训练后的target，不是旧AR模型，亦不能转成任意随机采样law不变。N-gram recycle或pseudoblock只是候选身份，保留到下一窗口仍要重新验证；真正可沿用的KV必须属于已接受路径，不能由相同token或clean训练标签提前commit。应共同保存原/适配checkpoint、噪声/packing mask和两目标、候选来源与验证/推进规则，分验旧质量、训练后greedy一致与完整吞吐。第二轮训练可增加接受却降低部分任务，token-parallel硬件拐点也使更长窗并非总省费。全部两轮数据/训练、候选/窗口前向、拒绝重验与独立内容/数值回归均计费；目标身份、质量或净预算失配时，保原checkpoint、较短窗/普通speculation与target-only，不由训练后lossless或roofline上界批准原模型无损和通用Serving净速。<!-- source-family:SF-2025-ARXIV-2512-14681 -->

### Diffusion Draft 需要重新建立可验证前缀

并行 proposal 不意味着 verifier 可以忽略候选间依赖。若草稿或目标含双向 mask，必须重新说明哪份状态可读、哪个位置可验证；否则所谓一次验证可能已把未来候选泄漏给当前判断。

#### Draft Capacity 可以借用 Target Feature，但不能借走 Commit Authority

独立小 drafter 成本低，却可能因容量不足产生低 acceptance；直接放大 drafter 又会吞掉 speculation 的收益。对于
block-diffusion drafter，可以把 target 的只读 hidden feature 按 draft layer 注入，使较宽的并行 proposal 更接近 target，
同时把 `target revision + feature interface + draft layer + denoising schedule` 固化为 proposal artifact。它改变候选质量，
不改变 target verification、accepted-prefix commit 与 rejected-suffix rollback。

更多 target feature 会增加内存、带宽和 drafter critical path，并可能在 interface 漂移后产生表面高 acceptance 的错误
状态。收益必须以 accepted progress 减去 feature extraction、draft 与 verify 总成本衡量；低 acceptance、feature 不兼容
或 batch 无法摊薄开销时，回退较小 drafter 或普通 target decode。作者证据只覆盖所测模型、任务和实现。

<!-- source-family:SF-DFLARE-DIFFUSION-SPECULATION -->

Target feature的价值还取决于怎样编码和保存，而不只取多少层。可以按层标量混合同一hidden坐标，避免把所有坐标dense投影后再让小drafter重学对齐；验证中已计算的拒绝postfix特征也可作为下一轮的辅助KV，让每个mask位置自行读取，而不直接混进mask embedding。拒绝状态仍是proposal条件，不是已提交prefix；它引入跨轮依赖，训练需覆盖相应speculative rollout，层选择与隐藏维度接口也须随target绑定。

[DNeo的有限消融](https://arxiv.org/html/2611.21925v1#S4)支持这组归纳偏置，但coordinate-preserving编码、rejection memory、causal head和局部卷积共同组成配方，删masked self-attention并非通用免费优化。单Qwen3-4B/H100结果在greedy部分任务仍不如较简单draft，高并发下收益也接近target-only；多保拒绝特征、特征搬运、串行head及on-policy训练都计费。接口、训练分布或净进度不合时保留原feature encoder、较简单草稿或target-only，target verification继续独占提交权。<!-- source-family:SF-2026-ARXIV-2611-21925 -->

#### 双向 Mask Context 必须先改写成 Temporal-causal Verification Layout

AR target 天然把已确认 prefix 与未来位置分开；diffusion LM 的 mask slots 可以双向交互，若直接套用 token-level
verification，同一次 forward 中的候选可能互相泄漏未来信息。可验证分支把 reference/data token 与 prediction slot 分开，
按 denoising temporal order 构造 causal mask，并让 RoPE position 与该顺序一致；draft 只收集候选，target 仍在单次
forward 后决定可提交集合。mask、position 或 block identity 不一致时，整块候选失效。

这条布局恢复了受限的 verification boundary，却可能降低 diffusion 并行度，并引入额外 KV/layout 与不同 temporal factor
的质量—吞吐选择。无法证明目标分布保持、tokenizer/position contract 漂移或质量 gate 失败时，应回退原始 blockwise
denoising，而不是把更快的近似路径标成 exact speculative decoding。

<!-- source-family:SF-2026-ARXIV-2606-02544 -->

另一条分支不把双向target改成temporal-causal布局，而把commit顺序本身作为draft提案：stale分布给出候选token，小预测器依据其top概率/统计提出commit顺序，fresh target则在各个完整block副本上重算真正的下一position-token。副本只读同一已提交prefix和自身分支，不能用AR ancestor packing让它们相互读取；相符才沿该路径继续，提交权仍归target，而不归顺序预测器。由此并行化的是若干完整状态的验证，不是只计算几个候选token。

[On the SPOT的条件证明](https://arxiv.org/html/2610.22543)还要求同state的数学target一致、固定tie，以及authoritative target的位置选择不窥视未消费noise；为每个绝对位置×词表索引同一组独立Gumbel，才能将draft-free自适应法则与验证路径逐实现耦合后再边际化。相同PRNG seed不提供这些条件，浮点batch-shape一致性也须另验。每个draft付整block，少NFE不保证省wall；低温近argmax证据不外推高温，后者目标质量与速度可退，小模型padding也可抵消收益。full-attention迁移使用approx cache时不继承lossless；样本口径/计时重跑限制与generation-loop单卡计时不等完整服务成本。副本、KV隔离、预测及校准全费不能省略；法则/状态或净收益不成立时，回原draft-free（DF）采样。<!-- source-family:SF-2026-ARXIV-2610-22543 -->

### AR 与 Diffusion 可以组成双视图 Proposal/Verification

AR 保留精确左到右 factorization，diffusion 则能并行提出多个 token；双视图架构让 diffusion 负责 proposal，AR owner 负责验证和最终 commit，从而把并行机会与输出语义分开。<!-- semantic-body-binding:SF-2026-ARXIV-2605-12825 -->

收益来自更长的可接受 proposal，代价是同时维护两套模型状态、额外内存和一致性协议。所测模型与吞吐结果不能证明所有 workload 都加速；接受率低、状态同步出错或内存超限时，应回退普通 AR decoding 或更小的 draft model。

双视图也可以放进同一个继续训练的 checkpoint：训练时并置 causal clean tokens 与双向 mask slots；解码时用一次 forward 验证旧 draft，同时为多个可能接受长度预先提出下一轮候选，结果出来后只保对应分支与已提交前缀的 KV。[一条受限混合分支](https://arxiv.org/html/2511.08923v1#S4)减少下一轮依赖等待，却让 query slots 随 block 长度呈二次增长；所谓空闲算力只在指定 memory-bound 工作点成立。其混合 AR/diffusion logits 的 argmax 匹配不是经典随机 acceptance/residual 算法，精确因果 KV 也不证明原 checkpoint 输出分布保持。额外继续训练、候选/拒绝状态、完整 forward 与质量回归都计费，单 H100/BF16/batch1和不同训练配方的对照不授所有并发的倍速；较长上下文、质量或净预算不合时，保较短 block、原串行路径与独立的 exact 验证，不把共享模型权重当作无损或免费前瞻。
<!-- source-family:SF-2025-ARXIV-2511-08923 -->

如果需要冻结原 AR 主干，还有一条更窄的共享路径：[TriAD](https://arxiv.org/html/2612.29567v1)冻结原验证器，只在草稿路径加低秩适配和独立归一化。草稿运行后段选定的层，按层借读 AR 已提交的历史 KV，未缓存的锚点仍随草稿窗口计算；草稿的临时 KV 不提升为已提交状态，仍由 AR 验证器接受前缀并保留自己的 KV。这样减少了独立草稿维护另一套历史的压力，但要求层与缓存确实兼容，还要支付草稿适配、计算和验证成本。扩展适配到全层后的独立 diffusion 模式直接提交时，实测质量并不等于原 AR；这不是浅层草稿不经验证的对照。实现的贪心匹配依赖一致的目标条件、tie 与停止语义；附录的随机分支在温度 1、不截断目标分布时直接抽取目标 token 再比较，不是接受比率／残差算法，也不承诺相同种子逐 token 一致。单卡、小批次的 Decode 对照不涵盖 Prefill、排队或并发；借读不合适时，独立草稿或普通 AR 仍有用。<!-- source-family:SF-2026-ARXIV-2612-29567 -->

## 并行草稿的条件依赖与训练目标

前面的候选来源只决定能使用哪些信息；下面追问这些信息足以预测哪些未来。Greedy 下看似稳定的单条续写，在随机采样或强块内依赖下可能分成互斥未来，问题因而从“再加参数”转向接口、联合分布与训练信用如何对应真正的 accepted progress。

### Stochastic Target 改变了 Block Drafter 的 Factorization

在 greedy target 下，block drafter 可把未来位置近似为较稳定的单一路径；sampling entropy 升高后，各位置存在相关的多模态 continuation，独立预测会组合出 target 几乎不会采样的 block。更合适的 drafter 应显式建模跨位置依赖，并以 expected verified progress 而非逐 token likelihood 作为训练目标。

设目标只生成 `AA` 或 `BB`，各占一半。分开看两个位置，草稿每处都报 A、B 各半，边缘完全正确；独立抽样却会浪费一半机会在 `AB`、`BA` 上。让第二位看到第一位，只须复制它就能消除这类浪费，但两位不再能按原方式独立起草。若目标本来就让四种组合等可能，复制反而会丢掉一半组合。选结构前要查的是条件依赖，不是单个位置的熵。

exact target 仍拥有最终验证与 commit 权，因此该变化提高的是 proposal quality，不改变 correctness owner。它会增加 drafter 复杂度，且收益依赖 target entropy、batch 和验证成本；低熵或短 block 场景仍可使用简单独立 draft。
<!-- source-family: arxiv:2608.05448v1; daily: 2026-08-07; semantic-body-binding: stochastic-block-draft-factorization -->

### 接受率损失要分成 Information Floor 与 Model Gap

Block drafter 在一次 proposal 中并不知道 target 将实际提交的前序 token，因此后位置缺少 realized prefix information；
这部分是接口带来的 information floor。除此之外，drafter 对已知条件的建模误差才是可训练的 model gap。只观察平均
accepted length 会把二者混在一起，进而错误地把所有拒绝都归因于 drafter 太弱。

可用一个只补充已实现前序 token 的诊断 probe 估计 floor，再与当前 block drafter 比较；但 probe 不是新的 serving
方案，也不能绕过 target verification。这个分解帮助判断应该改 model、改变 block interface，还是接受不可偿还的串行依赖；
代价是额外诊断执行与更细的 workload slicing。若单 token drafting 已经满足 SLO，或 block 内依赖弱，原来的 aggregate
acceptance/cost profile 仍是足够的工程指标。

2026 年 DSpark 预印本用 semi-autoregressive drafter 与动态 verify length 展示了这条方向，
随后也出现 runtime integration；论文中的生产收益仍是作者在特定 DeepSeek workload 上的
实验，缺少完整 workload contract，故本章只吸收长期原则：**speculation policy 必须看到
全局 target capacity，而不能只最大化单请求 draft length。**

缺realized prefix的parallel draft也不必用完整串行corrector修复：单pass保留每slot top-K，用相邻候选与slot hidden一次并行打分全部K²交互，再从首slot argmax沿已选predecessor逐row选后继。轻量串行walk保留prefix-first偏好，却不等全路径最优，也无法召回top-K外的正确token。评分只提proposal：若选路确定，stochastic verifier面对的是point mass，应按target对该token的概率接受、拒绝后从排除它的target残余采样，不能拿draft原logit或训练softmax冒充真实proposal。额外候选/scorer和联合训练要计费；[DCOCO v1](https://arxiv.org/html/2610.12570v1)的B200平均吞吐最优仍有单suite反侧、训练预算与native drafted长度差别，不授生产tail或所有任务收益。依赖弱、候选coverage低或scoring抵消收益时，原parallel/AR drafter与target-only回退继续有效。<!-- source-family:SF-2026-ARXIV-2610-12570 -->

若愿意为块内条件多付少量串行计算，也可冻结一次并行预测的marginals，让轻量AR层读取已实现的草稿prefix，只在每个位置原top-K候选内加残差logits并重新归一。[Weaver的受限分支](https://arxiv.org/pdf/2607.06763v1)由此补入prefix信息而不重投完整词表，却无法救回候选集外的token；它与相邻候选打分后选路是不同的质量—费用折中。扩树时可成批展开frontier以摊薄带宽，但draft概率只是接受率代理，批量取节点也放弃严格best-first最优。实际验证必须绑定真实proposal和采样coupling，不能用原marginal当已修正proposal；原单B200/batch1对照中，更高接受长度仍可更慢，各自最佳coupling的主表也不独占drafter因果。额外AR训练、teacher重算、候选/树制备与target验证均付费；top-K支持、依赖强度或净费用不合时，保原parallel、较短AR/chain或target-only，不从较高τ批准生产并发、tail或任意采样无损。<!-- source-family:SF-2026-ARXIV-2607-06763 -->

也可以从整块草稿寻找证据，而不是只看相邻候选或已选前缀：先对全部位置的草稿分布做一次并行读取，再顺着已选路径决定某位置是保留原候选还是从原候选池改选。早位一旦不通过，后面的草稿即使单看正确也不能延长连续提交前缀；目标词还在候选池时，后位的草稿分布有机会帮助重选，但后位并未变成真实未来，已选路径也只是给 target 的单条 proposal。[受限 DRelay 对照](https://arxiv.org/html/2610.01439v1#S4)区分第一次错误的 greedy oracle、模型实际重选和 target 提交；候选池漏词不能修，teacher-prefix 下训练的后缀也不是实际访问轨迹。全块读取与串行 selector 增加每轮费用，验收要看端到端进展，不能用接受长度批准随机采样正确性或生产吞吐。候选覆盖、额外成本或原验证契约不合时，仍保原并行 draft、短 AR draft 或 target-only。<!-- source-family:SF-2026-ARXIV-2610-01439 -->

### Diffusion proposal 与 AR verifier 必须对齐同一个 Prefix 条件分布

masked diffusion 一次给出多个位置的 marginal，AR target 却按已接受 prefix 逐 token factorize。直接按 diffusion marginal 排序候选，会把彼此不一致的未来 token 组合交给 verifier，造成 acceptance 浪费。proposal adapter 应把候选重新条件化到当前 committed prefix，或只提交能够被 target 顺序验证的结构。

对齐增加 proposal 计算和实现复杂度，也不能保证高 acceptance；特定模型与任务结果不能外推。target verifier 始终拥有 exact commit，factorization mismatch 或预算超界时回退普通 AR decode。

<!-- source-family:SF-2026-ARXIV-2607-22634 -->

这份条件不匹配还会进入 drafter 的训练 target：并行位置只读块前 context，verifier 却分别看到每条 sampled prefix，同一候选在另一前缀下合理，却可能被当前前缀的蒸馏信号压低。[MDraft 的受限分支](https://arxiv.org/html/2610.37778v1#S3)从同 context 采多条 drafts，先对 verifier 的全词表概率作算术平均，再与每条前缀的条件分布在 log 空间混合、归一后做 reverse-KL。训练中 prefix、target 与 survival weights 被固定/分离求导；它改变提议模型的监督，不改变 target 的接受和 commit 权限。

固定 prefix 人口、均匀位置权重的理论说明混合可减轻前缀分歧惩罚，不是完整在线训练的最优性证明；有限 drafts 的 log-mean 仍留 Jensen 残差，`alpha=1` 也不使所有梯度等于 forward-KL。更多 verifier 前向、全分布 target 和数据制备都付费，作者同 DFlash 路径比较的接受长度还包含 bonus token，不是端到端速度；8B greedy 平均也弱于另一基线。所测模型、六任务、输出上限与单评价 seed 不能授给任意并发/SLO。预算、人口或实际延迟失配时保留原蒸馏、较短 block 或 target-only，分别检查接受进度和真实成本，不以多个训练 drafts 自行认证更快或更正确。<!-- source-family:SF-2026-ARXIV-2610-37778 -->

允许改变目标采样合同后，还要把两项预算分开：diffusion drafter用多少步改进proposal，与verifier允许多大偏离原target，是不同旋钮。更高draft投入可能提高候选质量却多付去噪，放宽接受则改变交付分布，不能一概归为“验证更快”。[受限联合扫描](https://arxiv.org/html/2610.31819v1#S4.SS2)中，多种denoising投入共同组成测得的速度—任务质量前沿，固定其中一个再只调另一个会漏掉可行点；某些专门单步feature-conditioned drafter又不能直接多跑K步，比较须保架构/训练与verifier身份。

这份前沿仍是已测配置的结果，不是线上最优路由。改变leniency会改变后来访问的prefix，旧profile中的固定TV距离/统一acceptance率不能直接沿用；EOS、draftblock和回答长度也同时改变付费。应共同看整题latency、token throughput与实际任务质量，并支付两个模型、全部去噪/verify、缓存和joint sweep费用。末步概率、较高接受率或任务分数接近不证明完整随机算法lossless；要求原target law而对应证明/校正实现不足时回target-only或已验exact路径，只允许近似时也应显式批准质量预算，不由漂亮Pareto线自动释放验证责任。
<!-- source-family:SF-2026-ARXIV-2610-31819 -->

### 训练信号要对齐可达前缀，而不是只压低平均 Loss

这也反向约束 drafter training objective。Forward KL 在 drafter 容量足够时与 perfect acceptance 共享全局最优，
且 early training 梯度平滑，因此仍是合理基线；但在 capacity-limited 可达区域，更低 KL 不保证更大的
distribution overlap。单 token exact acceptance 满足 `alpha = sum_x min(p(x), q(x)) = 1 - TV(p,q)`，因此可用
KL 到 TV 的自适应 hybrid，或对 `-log(alpha)` 优化，让训练信号更接近 runtime 实际消费的 overlap。

直接对齐 acceptance 会增加 target、temperature、domain、draft architecture 与 verification rule 的 coupling；
低 overlap 还可能放大 gradient，必须做数值保护。它改善 proposal quality 也不等于 goodput，因为 verification
shape、batching 和 scheduler cost 仍存在。LK Losses 为这条 objective-to-runtime alignment 提供了实验性证据，
不证明其固定 mix、head weighting 或作者吞吐结果可跨 workload 外推。

同一目标也可以通过选择监督位置而不是更换全部loss来逼近。容量有限的draft若均匀拟合所有teacher token，会把预算花在难以学会的位置；一个受限分支先用同初始化的reference学习target，再按每个位置的`KL(target||draft)-KL(target||reference)`差额选top-k位置，仅在这些位置更新draft。这里选的是相对reference仍有可学习空间的差额，不是简单选择最低loss或把困难token全部删除；它改变训练监督人口，不改变target的验证与提交权。Reference制备、双模型判分及额外训练必须计费，固定epoch不等全部训练预算相同。指定两组draft/target与任务上的acceptance改善，及单A100/greedy的局部墙钟结果，不能推出所有负载净加速；RKL/TVD选择对照也有退步。模型、任务或摊销预算不合时，保留普通CE/KL蒸馏与target-only，而不由更高接受率跳过端到端验收。[受限选择蒸馏证据](https://arxiv.org/html/2510.19779v1)。

<!-- source-family:SF-2025-ARXIV-2510-19779 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-18810:start -->
单 token overlap 也不足以指导 parallel block drafter。固定的 head/position loss weight 在 acceptance bottleneck
长期停在同一位置时简单且可重放；但早位逐渐变准后，限制 accepted prefix 的位置会向后迁移。此时可把 expected
accepted length 写成可微 surrogate，再按每个位置对 prefix survival 与 continuation value 的边际贡献分配 CE credit。
这只改变 drafter training owner 的 loss weight；target verifier 仍独占 accept/commit，drafter architecture 与
inference procedure 也不随之改变。

动态 credit 更接近 runtime 真正消费的 accepted progress，却把训练目标与 target-generated token、draft
confidence、block size、temperature 和 acceptance surrogate 耦合；累计 survival probability 还会让后位权重消失，
需要不对称平滑和数值保护。相关性下降、低置信度不稳、训练开销超过收益，或 target/temperature 漂移时，应回退
固定衰减 CE、普通 Forward-KL/CE，或重新标定后再启用。现有证据只覆盖 exact-v1 披露的 DFlash 单轨迹 parallel
drafter、有限模型与 benchmark，以及指定 H200 训练和 L40S serving 配置；不能外推到 tree/autoregressive drafter、
其他 verifier、batch/concurrency 或生产 SLO。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-18810:end -->

多模态drafter的训练credit还可读取target对输入模态的敏感性，而不只看位置和draft自身confidence：固定文本与已生成前缀，分别有图/去图运行target，用两份下一token分布的差异提出需要图像条件的候选位置，再结合target是否已集中、draft尚未拟合和前缀存活代理分配额外CE权重。[受限VLM对照](https://arxiv.org/html/2611.18482v1#S4)显示这是一条训练支持轴，不证明高差异token就正确grounded，去图也可能改变输入支持；各门共同改变的收益不能唯一归某一项。离线双target评分与再生成、全部hidden/训练和draft–verify费用仍在，提前存分不使它免费；更大接受长度也可伴更慢起草。应绑定target/模态删减条件、同prefix、score人口与responseproducer/损失版本，并在最终模态任务及全负载预算下重验。敏感性、语义或完整收益失配时，保普通衰减CE/已验credit与target-only，不由图像KL、稀疏attention或局部decode倍率批准视觉真值、全请求无损与Serving SLO。<!-- source-family:SF-2026-ARXIV-2611-18482 -->

接受目标还须分清两种信号饥饿：局部TV对target有质量、draft却几乎不给概率的token，其logit梯度可趋零；精确accepted-length目标又会被前缀存活乘积压低后位信用。[TVP的受限分析](https://arxiv.org/html/2611.00588v1#S4)因此用固定target人口上的加性power surrogate，先加强undercoverage、再向局部TV退火，保留罕见到达位置的训练信号，而不声称它仍是原EAL的精确梯度或退火轨迹必单调。比较须保已调TV及TV+KL、训练预算与实际verifier，重新核全词表teacher/造数/训练和完整draft–verify费用；短预算、支持或净收益不合时保原混合loss、较短draft与target-only，不由更高tau批准全服务加速。
<!-- source-family:SF-2026-ARXIV-2611-00588 -->

当部署使用扩展、重排和剪枝后的候选树，训练也可以消费同一套树构造，而不只奖励一条greedy草稿路径。一个[受限树训练分支](https://arxiv.org/html/2509.22134v1)先以target在各路径上的前缀概率形成长度代理，再比较当前draft与冻结reference在同一prefix下的两棵树，并对相邻prefix组内的差额标准化、沿选中路径作受clip约束的更新，另保留teacher分布CE。这里相邻prefix不是同一个state的多次独立rollout，reference相减不证明难度已完全消除；树的共享前缀、路径取舍和代理聚合也不能冒充真实接受事件。平滑最大值升高仍可能伴按目标rollout匹配定义的树接受长度降低，因此不把这个训练reward的单调性当成verification正确性或净速度保证。两draft、target判分、全部树构造与额外适配、搜索和独立输出/墙钟回归均计费；树人口、数值支持、质量或摊销预算失配时，保留原CE/KL草稿、固定树与target-only路径，target仍独占accept/commit，不由较高代理分授lossless或部署SLO。

<!-- source-family:SF-2025-ARXIV-2509-22134 -->

训练目标的增量还取决于谁写了训练response。固定外部回答与target自身再生成的回答，虽共享prompt，也不是同一监督分布；后一种CE本身已在大多数位置逼近target的greedy token。因此KD或survival gate相对external-CE的接受量提升，不能直接归为在target-regenerated pipeline中的同等收益。[受限对照](https://arxiv.org/html/2610.29013v1)在匹配监督长度、改变训练时长与两种drafter后仍见增量缩小，但没有证明KD无用，也未测端到端速度或答案质量。比较应固定target、再生成decode policy、数据/监督长度与训练预算，同时报告regenerated-CE基线和目标token一致率；再生成、teacher分布、训练与验证都付费。缺这组控制时，保留CE/KD成熟基线并收窄objective收益，不把较长response或某一训练checkpoint的优势当普遍训练规律。<!-- source-family:SF-2026-ARXIV-2610-29013 -->

并行draft还可以先学连续block的joint flow，再把多步积分蒸馏成少数jump，而不只独立预测各slot；targethidden和anchor提供同一条件，target verifier仍拥有实际接受权。[FlashMap的受限控制](https://arxiv.org/html/2610.24365v1#S6.SS2)另把同noise产生的draft与逐slot独立重组比较，保各slot marginal而移除joint依赖，避免只凭conditionalacceptance曲线归因。普通flow的一次denoise与学得one-jump map不是同物，后者仍只部分恢复teacher，更多jump也可提高acceptance却降低净速度。Teacher/data制备、额外蒸馏、全部draft/verify及状态费均计；参数/训练预算未全匹配、单GPU单并发也不授普遍优势。目标、joint支持或净费失配时保factorized/AR draft与较小block、原target路径，不由joint建模或少NFE替runtime exactness和SLO签字。
<!-- source-family:SF-2026-ARXIV-2610-24365 -->

On-policy监督也不一定要串行收完整验收轨迹：可以在固定reference的多个锚点，让当前drafter各自采样分支，再共享共同前缀给target打分。这里on-policy只指锚点之后的新采样，不代表真实服务的全部状态分布。[受限分支并行训练](https://arxiv.org/html/2611.02846v1)要求每个打分位置读自己的predecessor和祖先：full Attention用tree mask保逻辑位置，sparse Attention还须重建跨锚的压缩indexer组，linear Attention则从只读checkpoint恢复私有递归状态并沿本支回放，不能靠mask撤销已覆盖state。权重冻结也不保证跨布局数值相同，路由、top-k tie、卷积历史和累积顺序均须验收。所用prefix-overlap乘积仍是acceptance surrogate，不是条件分支真实接受长度的无偏目标；同step或更高监督token吞吐也不等达到同质量更便宜。参考制备、分支采样、打分、checkpoint/replay与训练同步全计费；分布、路径数值或净费用不合时，保留独立full-prefix评分、串行rollout或原drafter，target仍独占实际accept/commit，不由训练并行批准未验token。<!-- source-family:SF-2026-ARXIV-2611-02846 -->

### Drafter 更新从离线训练演进为受 Gate 的在线状态循环

离线训练并冻结 drafter 的做法并没有错：当 target revision、请求分布与接受率长期稳定时，它把训练故障隔离在
Serving 之外，也让 rollback 只需切换一个经过验证的 artifact。约束在流量持续漂移时改变——drafter 训练时看到的
prefix 与线上 target 真正访问的状态逐渐分离，固定 artifact 的 proposal cost 仍在，却不再稳定换来 accepted progress。

第一步演进可以复用 target 在正常服务中已经产生的 hidden states，作为 drafter 的训练信号，而不重新加载 target
或为训练重复 target forward。Serving runtime 只拥有请求执行与 hidden-state capture；独立 trainer 拥有 gradient、
optimizer 与 candidate draft revision；控制器根据观测到的接受率、训练开销和 GPU 机会成本决定是否启用 speculation
及训练。target verifier 仍是 correctness owner，线上信号不能越权成为 acceptance authority。

```text
committed target serving state
→ bounded hidden-state capture
→ decoupled draft training
→ candidate revision evaluation
→ gated promotion or rollback
```

这样可以降低重复 target compute，却新增 signal retention、privacy、训练资源争用和 revision lineage。训练信号若偏向
高频租户，还会把少数 workload 的 drafter 质量掩盖在平均接受率里；预期节省不能覆盖训练与同步成本时，应关闭在线
训练并继续使用离线 drafter。<!-- source-family:SF-2026-ARXIV-2602-05145 -->

训练反馈还须保留verification在哪个位置停止：冻结backbone与target，只更新浅层draft head时，可先用teacher分布暖启动，再用已接受prefix及首个reject构造轻量更新。[DVI的受限分支](https://arxiv.org/html/2510.05421v1#S3)中，首拒之后的候选prefix并未被同一真实轨迹验证，不能当成已核监督；replay须绑定draft revision、prefix、sampler与target，旧样本也不自动成为当前on-policy梯度。与target一致的reward只衡量接受关系，不是答案truth或安全，greedy下保持原输出仍依赖每步真实verification与正确cache回滚。teacher/logits、buffer、LoRA反传与优化器、同步和Serving资源争用全计费；少训练prompt或较长accepted prefix不等净训练便宜和服务更快。流量、接受量或更新预算失配时，冻结/回退draft、缩短候选或保留原AR，target仍独占accept/commit，不由训练head直接提交未验token。

<!-- source-family:SF-2025-ARXIV-2510-05421 -->

若 target 本身随 RL 更新，draft trainer 还可以复用同批 rollout 已产生的 target logits 与轨迹 reward：在真实 prefix 上构造 teacher 分布，以 reward 调整各条轨迹的 KL 蒸馏权重，只对当前 drafter 求梯度，再通过有界 buffer 和版本化同步更新 proposal。这里 reward 选择的是 drafter 的训练关注点，不拥有 actor 的采样或 learner 更新权；低 reward 轨迹被降权，也不等于它们可以从 target 所声明的输出分布中删除。与冻结或均匀 KD 相比，这增加 reward 口径、权重归一化/截断、logits 留存和更新预算，reward 噪声或覆盖偏斜时仍需回退均匀 KD、冻结 drafter 或 target-only。

[ReSpec 的受限实验](https://arxiv.org/html/2510.26475v1#S5)在 Qwen 数学 GRPO 上观察到不同 draft 更新方式伴随奖励差异，但没有证明差 drafter 会使严格 exact sampling 偏离 target law：若每个真实 prefix 的条件分布都由同一 target 和正确 residual correction 保持，链式法则仍保持整条轨迹分布。因而不能把其“长 draft 方差导致 policy 偏置”的解释或 reward-weighted KD 当作 verifier 正确性的替代；数值、采样实现、stopping 与 policy revision 仍要分别核验。作者有限 H100 配置与平滑曲线不授普遍收敛、零开销或端到端生产保证，profile、teacher/logits、反传、buffer、同步及 rollout/learner 全部成本仍须计入。<!-- source-family:SF-2025-ARXIV-2510-26475 -->

Draft更新还可把已完成rollout的worker临时借作可抢占trainer，而不提前用partial responses更新actor。[一条受限spot-training分支](https://arxiv.org/html/2511.16665v1#S4)复用target正常阶段已有hidden/token，训练共享冻结embedding/head的轻量drafter；早完成数据偏短，再以跨步buffer中的旧长序列补这份人口。旧信号的staleness只被允许进入draft训练，不由此取得当前policy的learner资格；保存可训参数与attention隔离packing减小抢占损失，也不保证恢复全部optimizer/版本状态或没有资源争用。

运行端另按active batch决定是否启用SD，再将batch buckets、target/draft分开capture和相同shape合并用于控制graph常驻；有限候选中以滑窗的accepted progress/时间选策略，而非只追接受长度。切换仍需re-prefill，全部buffer/hosthidden、预热/反传、checkpoint/传权、图驻留和探索都计费，“idle”不等零机会成本。原三step计时、部分reward曲线与不同temperature/模型的消融不认证数学等分布、全程免费训练或线上SLO；实际候选验证/拒绝/commit仍须保持原target合同。尾部不足、支持漂移或净预算失配时，保冻结drafter、n-gram或target-only、较简单graph配置与完整actor同步，不由free-byproduct名称批准任意异步RL或免费部署。<!-- source-family:SF-2025-ARXIV-2511-16665 -->

第二步演进把更新变成持续的 on-policy loop：专用异步 training server 消费 serving traces，生成新 draft revision，
再经版本化同步送往 inference workers。异步化避免训练直接进入 Decode critical path，但也使 serving 中可能同时存在
多个 draft revision；因此同步频率、promotion epoch、worker pinning 与 rollback point 必须成为显式状态。训练服务器
只能提出 revision，Evaluation/acceptance telemetry 才能授权发布，request 一旦开始则应绑定已提交版本，不能在中途
静默换权重。

这条路线用对 domain shift 的更快适应，换来 stale-gradient、短期过拟合、跨 worker 版本偏斜和同步流量。线上轨迹
并不天然代表未来分布，错误 proposal 也可能形成自我强化；无独立 holdout、接受率校准或稳定 rollback 时，周期性离线
刷新仍更容易审计。`arXiv:2602.06932v1` 只支持作者披露的异步 on-policy 架构与控制关系；本轮 exact-v1 packet
没有独立 Evaluation locator，因此不吸收性能 headline。<!-- source-family:SF-2026-ARXIV-2602-06932 -->

在线刷新drafter还可把“是否训练”与“训练哪些参数”一起选，而不把更新集合永久固定：用target在拒绝位置已给出的token及drafter对该token的概率提出漂移信号，在skip、仅更新输出/rank heads和更新完整drafter之间，按后续测量区间的净throughput决定动作。两份副本把训练与当前提议分开，同步到新revision及连续退步回滚仍是显式状态，不能让bandit取得target接受权。[SpecBlock的有限对照](https://arxiv.org/html/2605.07243v1)支持这份成本/更新面分工，不使更长accepted prefix自动更快；短请求流可能无法摊销训练，同卡stream仍争用SM、双卡仍付同步费。其tree verifier只给抽象接口，不能据此宣称非独立block proposals已有完整等分布证明。特征捕获、两copy、反传、测量与同步全计费；信号、验证合同或净收益不成立时保留固定更新集合、离线drafter和target-only，不由局部吞吐批准生产SLO或概率正确性。<!-- source-family:SF-2026-ARXIV-2605-07243 -->

### 从 Lexical Reuse 到 Verifier-state Semantic Retrieval

训练独立 drafter 能覆盖语义变化，却增加训练、部署和兼容生命周期；suffix/table drafter 无训练成本，
但通常只能复用 lexical overlap。介于两者之间的分支，是复用 verifier 已产生的 hidden state 作为 semantic key，
从跨请求 store 取回 draft candidates，再与 suffix 或 rejected-branch candidates 合并成 verification tree：

```text
verifier-owned hidden key
→ tenant- and revision-scoped retrieval store
→ semantic + lexical candidate merge
→ target verification tree
→ verifier commits exact prefix or rejects branch
```

Correctness owner 没有改变：retrieval 只提案，target verifier 逐 token 决定 commit。代价是大 key、index/eviction、
tenant privacy、store drift、retrieval latency 与 cross-request poisoning；batch 增大后 verification capacity 还可能
抵消单请求收益。Oilbird 的 greedy、指定 Llama/Qwen 与 batch sensitivity 实验只说明该分支可行，不证明高并发
production goodput。独立 drafter 在接受率稳定时更通用，lexical drafter 在低成本与隔离优先时仍更简单。

### 历史 Logits 与 N-gram Cache 只能提出候选

词面重复不一定都来自当前请求。[llama.cpp 的早期 lookup 实现](https://github.com/ggml-org/llama.cpp/blob/50ccaf5eacb50a2ca378a4ef0dc7aeb45fead652/common/ngram-cache.cpp#L151-L193)先在本请求的 prompt 与已提交历史找后续 token，再用门槛更严的持久历史频次，最后尝试静态通用语料表；静态频次也参与前两层的候选排序。三者的数据寿命不同：请求结束可丢第一层，持久表要另管写入权和租户边界，静态表至少须绑定 tokenizer 与语料版本。能提出候选不等于可以提交输出或 KV；无可靠匹配时本步不提交草稿，回到普通解码。动态表的读写、保留成本和额外验证也要计入预算；只在本请求内有重复、或历史请求不能共享时，保留局部查找反而更简单。<!-- source-family:SF-2024-LLAMA-CPP-5479 -->

独立 drafter、原生 MTP 和 latent probe 都在试图给未来 token 提供更好的 proposal；上下文重复模式充分时，另一条不重训模型的分支是保留已验证位置的 target logits 与 n-gram。最近一次相同 token 之后的 logits 可作为未来分布的 surrogate，而不是未来真分布；检索结构则通过触碰祖先更新近期性、只淘汰 LRU leaf 来限制状态容量，再将检索树与 logit 树合并交给 target 验证。状态维护和 failure-link 重建影响能找出哪些候选，不获得 token 输出或 KV commit 的权限。

这条路径省下 drafter 训练，却增加 logit 存储、模式查找、树构造及重建成本；相同 token 的语义上下文改变时，旧 logits 可能完全不适合新的 continuation，候选 budget 也会挤占验证计算。`arXiv:2604.14885v1` 的 RACER 证据限于 greedy、batch 1、FP16、RTX 4090/A800 与最多 1,024 output tokens；其中 Llama-3.1 的 SpecBench speedup 2.41 低于 EAGLE-3 的 2.51，不支持通用胜出、并发 SLO 或随机采样 exactness。重复模式稀少或维护成本过高时，应回退普通 target decoding 或已有 drafter；acceptance 与 commit 的合同仍由 target verifier 维持。

<!-- source-family:SF-2026-ARXIV-2604-14885 -->

当词面检索只有常见的下一个token可作线索时，匹配多不代表找到了正确continuation；也不必先训练新的多步预测head。一个受限分支复用当前target已产生的last logit：先确定next token，再把同一logit的top-k条目当作next-next猜测，分别组成普通与向前扩一步的n-gram查询，合并本请求prompt和已生成历史中的候选，并裁成有限树交target验证。这里logit提供的是扩大查找范围的线索，不是未来位置的真实条件分布，也不同于复用历史相同token后的logit状态；重复少时仍可回退较短匹配。扩查询要支付hash索引构建/增量维护、内存、分支选择、mask/position准备与验证费用，不能把“找到参考”当成接受率；只保last-logit猜测时最多推进两个token，也不自动有净加速。[有限greedy、batch1的对照](https://arxiv.org/html/2507.01449v1)支持这条proposal来源，却不认证随机采样、并发SLO或通用提速，真实接受/残余与KV提交合同仍独立验收；候选质量弱、维护或验证成本抵消收益时，普通lexical检索、已验证drafter或target-only继续合理。<!-- source-family:SF-2025-ARXIV-2507-01449 -->

固定离线文档 draft 也可以沿已接受 prefix 做窗口匹配和树状 realignment，但局部 crop 的并行校正不能直接拥有整页输出。一个分层分支先对 crop 提出并校正候选，再交给 full-page target 在整页语境下最终验证；global 阶段仍循环推进，不等于一次 forward 验完。[HSD 的受限机制](https://arxiv.org/html/2602.12957v1)中，τ=1 只在同 processed greedy 与 tie 约定下维持该验证，较低阈值容忍非 argmax，是近似质量分支而非随机采样 exactness；target confidence 也不认证 OCR 真值。仅 crop 路径会失去语境、部分文档仍慢于原 decoding，筛去重复或超长输出后的 timing 人口不能代替全部文档。Draft、crop/full-page 编码、trie 与验证循环的成本都需保留；draft 不准、页级质量退步或视觉 prefill 主导时，回退整页 target decoding 或已验收 drafter，不从区域接受率宣告全流程加速。 <!-- source-family:SF-2026-ARXIV-2602-12957 -->

### 一个 Target 可以对应多个 Workload-specific Proposal Artifacts

下面先比较同一主干可承载的不同 proposal 接口，再讨论多份专门化 artifact 的组合。是否保留独立 verifier 是关键分界：共享权重、置信度裁剪或更长块输出本身都不提供 exactness。

#### 同一 AR Backbone 也可以承担 Masked Multi-token Proposal

独立 drafter 与 auxiliary MTP head 都不是唯一分支。若训练时保持 causal attention 和 clean AR loss，同时让同一
backbone 在额外 masked positions 上产生多 token candidates，runtime 可以省去第二模型/head artifact；但 proposal
仍不等于 exact acceptance：confidence threshold、left-to-right commit、target distribution 和 block KV lifecycle
必须共同定义。

```text
AR state
→ masked multi-position proposal from same backbone
→ confidence / acceptance policy
→ ordered commit + block KV update
```

训练序列/compute 增加，proposal signal 可能随 block size 衰减；低 threshold 会改变输出分布，block batching 又会
让快请求等待最慢请求。独立 drafter 在 target 不可重训、可独立伸缩或 workload specialization 明确时仍合理；
single-token AR 保留最简单 exactness。MARS 的证据仅覆盖其训练与 one-token benchmark contract，不是严格
lossless speculative decoding 的证明。

[块式提交还须区分输出与因果物化](https://arxiv.org/html/2610.28500v1#S3)：已输出token不一定已拥有可供下一轮读取的因果KV。状态可明确拆成已提交prefix、已物化KV长度与pending suffix，并维持“prefix长度＝KV长度＋pending长度”；按置信度提交的候选在下一次因果replay才物化，verifier分支只提升已接受候选的行，correction或bonus仍待下一轮计算。重复anchor、padding、mask与拒绝尾部不能写入正式历史；不同width/role的静态图可共享同一段KV，却必须按上述边界复制与迁移容量。省掉的轮次仍要支付宽计算、graph准备和额外状态内存；未经验证的confidence/hybrid提交另属质量—速度政策，不能继承strict verifier的greedy保持，更不能推成原checkpoint的随机采样无损。<!-- source-family:SF-2026-ARXIV-2610-28500 -->

若选择不经 target verifier 的 standalone 块输出，训练时还要处理块内前缀归谁所有。一个受限分支让 student 一次给出整块 argmax tokens，再让冻结 AR teacher 依次读取这些 student tokens，对块内条件概率评分；不同块之前仍使用真实训练前缀。这不是逐位置独立对齐 gold token，也不保证并行 marginal 恢复 teacher 的 joint distribution，原式标为 KL 不授完整 KL 期望等价。部署用置信度决定块长并直接提交，因而接受的是质量—并行度取舍，而非 lossless acceptance；训练 teacher forward、mask/KV 更新、模板与较长训练均须计费。作者有限 Qwen 设置约三倍 chunk factor伴随准确率退步，也不等 wall-clock 三倍。质量回归或块内依赖不满足时，逐 token AR 或保留 target verifier 的 proposal 分支仍成立。<!-- source-family:SF-2026-ARXIV-2602-06019 -->

同一 backbone 已能一次提出整块时，较小模型还可只读已实现的候选前缀，用其条件概率与 proposer 的 placeholder confidence 共同决定截断长度；它只裁剪、不生成 correction，因此这条角色反转是质量—速度仲裁，不是小模型替大模型拥有 exact target law。[另一种自验证路径](https://arxiv.org/pdf/2610.27815v1)由 proposer 自己再作一次因果验证，匹配前缀后补其 greedy correction/bonus，算法才相对重训后 proposer 的 greedy 轨迹保持；随机采样尚未实现，BF16 实测也已出现逐 token 轨迹分歧，不能把算法 greedy 保持写成逐 bit 一致。额外 pass、两套权重/KV、调度及拒绝尾部清理都付费，固定 shape 开销和并发还会缩小收益；阈值失准、质量或净成本不合适时，保留 self-verification、原独立 drafter 或普通 AR，不能把多接受 token 当作无损保证。<!-- source-family:SF-2026-ARXIV-2610-27815 -->

单一 generic drafter 的 residency、缓存和回滚最简单；当 chat、math 或 code 的 proposal distribution 明显
不同后，只有 target/tokenizer compatible 仍不足以保证高 acceptance。可以训练多个 domain specialists，
再选择三种组合分支：离线混合数据训练一个 drafter、对 aligned weights 做受验证的 merge，或在运行时让
多个 drafter 从同一 prefix 产生候选 tree，再执行 confidence selection / merged-tree verification。

Merged tree 要保持每个 subtree 的 ancestor mask、depth position 与 token identity，并屏蔽 cross-subtree
attention；最终仍由 target exact verification 和 KV commit boundary 决定输出。它保护 sampling semantics，
不保护 goodput：多份 weights、双 tree generation、更大的 verify shape、router calibration、batch
fragmentation 和 cache rollback 都是新增成本。流量同质、显存紧或 SLO 稳定性优先时，generic/mixed drafter
仍更合理；未经 matched cost 的 acceptance length 不能当作端到端加速。

多 proposal artifact 还会把 verify depth 从单请求超参数变成 batch-level shared budget。Scheduler 需要结合
request confidence、expected accepted work、在线负载与硬件 cost profile，在一批请求之间分配验证深度；
target model 仍执行 exact acceptance。这个分支用更高潜在吞吐换来 artifact multiplication、routing drift、
难请求饥饿与 fairness 风险。Homogeneous workload 或强公平 SLO 下，固定 drafter 与固定验证预算仍可能更稳定。

Agent负载会随read、edit、test和新assistant turn改变下一段token分布，因此aggregate acceptance不能独自决定验证深度。[TraceSpec的受限对照](https://arxiv.org/html/2610.41177v1)按trace动作与任务状态观察接受行为，再用状态条件的prefix接受概率乘积和延迟预算选择draft长度；exact acceptance仍由原target执行，状态预测不是提交凭据。应同时保留动作人口、接受前缀、切换位置与各长度实际成本，不把高接受动作推广到全任务。

真实read/edit/test traces的反馈仍经模拟，matched late-action控制不证明任意现场状态都可预测；训练事件数相近也不等训练FLOPs相同。PyTorch计时与SGLang中的acceptance验证是不同证据，不合并成统一服务倍率。trace制备、drafter训练、状态读出和长度选择均付费；漂移、成本或公平SLO不合时，保留固定drafter/短draft与target-only，不由平均接受率签发在线收益。<!-- source-family:SF-2026-ARXIV-2610-41177 -->

### 多个 Drafter 可以非破坏地嫁接到共享 Speculation Tree

不同 drafter 的调用成本和命中区域不同，若每次都重建候选树，就会重复支付 target state 与验证开销。把新分支非破坏地 graft 到共享 tree，并依据在线接受状态决定 call、skip 或切换更强 drafter，可以把成本集中在最可能被提交的路径。代价是 tree ownership、节点去重和 verifier commit 必须保持一致，错误分支不能污染已经验证的前缀。
<!-- source-family: arxiv:2608.26112v1; semantic-body-binding: multi-drafter-shared-speculation-tree -->

共享树是同时组织多个候选来源；另一条alternative branch每轮只调用一个drafter，用当前block的target/draft分布距离形成alignment反馈，再以UCB等策略兼顾探索与利用。每个新query重新估计任务匹配，与同一query内通过discount/window追踪漂移，是两种不同更新范围。Selector只决定proposal来自谁，不取得target验证或committed-prefix权。

在线选择可适应异质输入，却增加驻留weights、未跟上当前prefix的drafter KV补齐、探索和切换成本。[Multi-Drafter的stationary/i.i.d.及随机停止时间分析](https://arxiv.org/html/2604.05417v1)不直接保证wall-time收益；对齐距离也不是业务质量分数。切换贵时可先探索再固定，但误淘汰最优drafter与query内漂移仍会失败。任务同质、pool过大或显存/反馈预算不足时，固定单drafter继续更合适，严格target commit不随选择器改变。<!-- source-family:SF-2026-ARXIV-2604-05417 -->

### Draft 结构必须同时优化 Coverage 与 Verification Waste

固定宽度 tree draft 易实现，却会在不确定分支上生成大量最终被拒 token；只走一条 greedy draft 成本低，又可能错过高概率替代路径。渐进 tree 分支根据局部置信与剩余验证预算逐层扩展，controller 拥有 expansion policy，target model 仍拥有 acceptance 与最终 token commit。它用额外 tree state 和不规则 kernel 换取更好的 coverage/waste 平衡，短输出或 acceptance 已高时线性 draft 仍更简单。

先在同一前缀、只验证下一个 token 的情形拆开两个问题：候选联合分布有没有覆盖 target 需要的概率质量，验证器又用了其中多少？设 $P(H)$ 是 target 在词表子集 $H$ 上的概率质量，$Q(H)$ 是同一轮的所有候选都落入 $H$ 的概率。若 $Q(H)>P(H)$，至少有 $Q(H)-P(H)$ 的轮次必须从候选外补采，才能保持 target 边缘分布。[最优耦合的结果](https://arxiv.org/html/2502.18779v1#S3)说明最紧的约束给出单位置最大接受率 $1-\max_H[Q(H)-P(H)]$。因此候选数及各候选的单独命中率相同，候选之间的相关性不同，接受率上限仍可能不同；换验证器只能缩小与给定上限的差，不能弥补候选联合分布缺少的覆盖。

这是概率上限，不是通用低成本验证器。论文的快速求界只适用于有额外结构的候选分布；多 token 树还须按实际祖先存活和条件分布计算推进，不能用一个单位置上限替代。设计时先比较相同候选预算下的覆盖与实际接受，再计 draft、校正与验证代价；没有净收益时，短线性草稿或直接 target 路径仍合理。<!-- source-family:SF-2025-ARXIV-2502-18779 -->

并行block draft还可把预算分给“在哪里重起一条后缀”，而不只延长原链或逐层加宽。第一草稿一次给出整块token和位置置信，再将前缀存活与下一位置拒绝的乘积作为启发式评分，选若干重锚点；保留各自原草稿前缀，由第二个variable-prefix drafter一次batch填其余mask，再把原链与这些共享prefix分支交target验证。[一个受限双draft分支](https://arxiv.org/html/2606.04446v1)为第二drafter训练可变可见前缀，并提高重锚附近masked位置的loss权重，避免把固定anchor训练的模型直接用于未见mask布局。评分只是候选放置依据，token-bin校准不证明真实条件拒绝后验；保留的原草稿前缀也尚未获提交，仍须target按完整路径验证。

重锚位置与第二draft训练适配须分开验，不能把同分支数当同训练成本，也不能以更多接受token证明更快。有限消融中，复用原drafter重锚可提高进度却未达到可变前缀训练分支；再加第三级反而因额外forward与验证费降低速度，部分sampling任务也比原DFlash慢。两drafter权重/KV、训练、topK/mask、graph预热及共享prefix验证均计费；若要声称随机target law不变，还须独立闭合候选相关性、接受/拒绝纠正与KV提交回滚协议，不能由cascade attention名称代证。校准、训练人口、状态身份或净费用不合时，保短block/固定树、原单drafter和target-only，不把有限任务均值或greedy路径结果授给任意采样、并发与SLO。<!-- source-family:SF-2026-ARXIV-2606-04446 -->

当一棵树混用不同来源的候选时，局部置信还不够：上下文匹配的连续片段与历史 logit 转移候选可能具有不同接受率。若仍按来源无关的概率分配验证节点，就会把深度浪费在低接受率路径上。一个有条件的分支是在固定节点预算内，让高接受率来源形成深 spine、低接受率来源在各层提供较宽 fallback；target 仍统一验证，只提交通过的前缀。这样优化的是每次验证的预期 accepted progress，代价是来源级接受率估计、随 workload 漂移的树形选择和不规则验证布局。相关理论依赖候选接受事件的近似独立与来源异质性；作者五个模型、五个数据集、greedy batch-1 的结果不证明 sampling、并发或生产尾延迟普遍受益。来源差异不稳定或估计开销过高时，原来的单源链/固定树仍是更稳的基线。来源异质性也不能独占实测收益归因：Qwen3-8B 五任务中保留非对称 shape、换掉 context-source tokens 后宏平均 τ 未降（+0.2%），单项仍可略降；同预算12–33%比较的是 accepted-token 进度而非 wall-clock 加速。全深度候选的边缘匹配概率连乘未处理已选父路径可达性，因此不采用全域严格支配或非退化保证，预算仍需在可达路径下校准并计实际构建／验证费用。<!-- source-family:SF-2026-ARXIV-2604-02047 -->

## Verify Length 不是孤立的固定超参数

候选质量提高后，仍不能把所有候选无条件送给 target。对于深度 i 的节点，其价值取决于所有祖先能否存活；树形预算不仅要保 ancestor closure，还要保持真实 proposal 的抽样与接纳顺序。下面把吞吐选择与概率正确性放在同一个决策点讨论。

一次提出更多 draft tokens，不代表应该全部进入 target verification。越靠后的候选需要前面
所有 tokens 都被接受才有价值，其 expected prefix survival 往往逐步下降；与此同时，
verification positions 会占用 target batch 的 token budget。高并发时，把低存活概率的
suffix 塞进 batch，可能挤掉其他请求更确定的 Decode progress。

因此 verify depth 更适合被理解为容量决策：

```text
choose verify depth to balance
expected accepted progress
- draft and verification cost
- opportunity cost of target batch capacity
```

临时关闭投机不等于之后可以零成本打开。若停用期间只推进 target，重新启用前 drafter 必须补齐各请求已经提交、但自身尚未缓存的前缀。[Nightjar 首版](https://arxiv.org/html/2512.22420v1#S2.SS2)用批大小和同批请求中最大的未追齐 token 数估算切换延迟，而不是用平均落后量或稳态接受率报价；这个最大值是该补齐路径的成本代理，不是所有调度器的延迟定律。其单卡 ShareGPT 对照中吞吐提高时平均延迟仍可反退。应把 profile、探索和补齐计入，另验请求尾延迟；状态不完整或预计回本不足时，维持 target-only 或固定短 draft，target 仍独占验证与提交。<!-- source-family:SF-2025-ARXIV-2512-22420 -->

这不是说某一种动态算法天然最优。在线策略需要估计 prefix survival，并结合当前 engine
在不同 verification shapes、batch composition 和硬件上的 throughput profile。若
confidence calibration、traffic mix 或 scheduler 行为变化，旧 profile 就可能失效。候选也可以先按模式无关的形式保留，到实际verifier batch admission时才结合本轮已接纳的roots、prefill与容量预算确定linear/tree结构和深度，而不是在起草时或整个请求期间锁定模式。[Uni-LaSpec的受限调度](https://arxiv.org/html/2611.01617v1)在每次pass内固定计划，各请求只沿自己的ancestry评分、保留自己的accepted cache和committed history，下一轮才可换模式，target仍独占验证与提交。Profile与动态头训练、候选驻留及状态compact都增加成本，负载漂移、状态或净收益失配时，保留固定短draft与target-only；这份greedy调度证据不替随机树的抽样接纳合同签字。
<!-- source-family:SF-2026-ARXIV-2611-01617 -->

验证形状的价格还随 target 精度而变：量化能先降低单 token 解码基线，但树加宽后的验证费用不必按同一倍率下降。[HierSpec v1](https://arxiv.org/html/2505.22179v1#S3)在所比的 Llama-3 低比特树配置上观察到接受长度增加、相对加速却下降，因而让小模型先验证树，再将得到的序列交给 W4A16 target 验证。中间模型只生产下一层 proposal，不取得最终提交权。应在同 target 精度、kernel 和 batch 下先测单步解码、链/树验证及额外 drafter prefill，再决定保树、用短链/分层候选，还是回到 target-only。A100/SpecBench 的主要收益只计 decode，额外 prefill、并发与完整请求延迟须另验；相对所用量化 target 的验证不保证等同原精度模型。
<!-- source-family:SF-2025-ARXIV-2505-22179 -->

旧 block 的接受长度统计还受自身上限截断：接受到顶只说明后续没有被这次测量观察到，不等于下一位置已被拒绝；频繁到顶可提示需要另测更长 block，但不能直接把缺失尾部当成可兑现收益。尤其双向 block drafter 扩大 horizon 后，原有位置的 proposal 分布也可能改变，因此必须重新测量完整接受长度、EOS处理和实际验证成本，不能把旧 histogram 无条件外推成更长 block 的吞吐承诺。

删失还应按采取的 action 建模。以 state、draft method 和长度为条件预测 rejection hazard，部分接受 ℓ 的 likelihood 是存活至 ℓ 再在 ℓ+1 拒绝；完整接受 k 只贡献存活至 k 的 likelihood。请求级选择并固定 expert，block 级再根据此前反馈选择深度，能把较慢的方法决策与较快的预算决策分开；后者不得使用本轮尚未发生的接受结果。

[APEX v1](https://arxiv.org/html/2610.07780v1)用离线训练的 utility head 作深度决策，survival/cost 等为辅助监督，在线动作调整不等于网络在线学习。标签、状态人口、cost profile 和 verifier 身份仍需校准；有限 Qwen3-8B/vLLM 对照中固定配置也有胜出，硬件、精度、实际采样配置及主实验并发等未披露。它不认证通用加速、功耗或所有 backend 的 exactness；漂移或收益不足时，固定短 draft、既有 controller 与 target-only 仍成立。<!-- source-family:SF-2026-ARXIV-2610-07780 -->

Draft调用次数也可先在离线环境中学成continue/stop动作，而不是只回归一份最佳深度：对同一prefix枚举不同调用数的树、由target verification形成接受长度分布，训练小controller用候选confidence历史在预计进展、draft/判断成本间取舍。[RADAR的受限分支](https://arxiv.org/html/2512.14069v1#S2)不改target的最终验证权，离线已枚举动作却仍不证明部署状态/分布一致或消除了全部外推误差。原v1的多child拒绝式可产生负值，当前artifact改用剩余target mass等定义；这份版本差额不能回签原制标/结果，精确树概率及抽样非预见性仍须另验，不以controller预算代理取得lossless证书。应绑定prefix、proposal/child构造、接受分布producer、cost profile与controller版本，分别验决策收益、实际分布和端到端质量；更少draft调用不等接纳率变高或所有batch净速。全部树枚举/target制标、小模型训练与每轮判断、draft/verify/rollback和硬件回归均计费；状态、概率或净预算失配时，保固定短draft、已验预算器和target-only，不由RL名称、离线速度reward或当前修式批准原结果、一般最优和Serving SLO。<!-- source-family:SF-2025-ARXIV-2512-14069 -->

多头一次起草时，预算还须在本轮候选抽样之前确定，不能先看候选再决定保留长度：[一个exactness反例](https://arxiv.org/html/2610.28619v1#S3)中，即使draft与target都是独立公平bit，看到第二位为1才保留两位、否则保留一位并补采样，也会把第二输出为1的概率改成3/4。根据已提交历史与独立随机性预选horizon，才不让预算选择偷偷改变采样人口。短窗口又看不到后部的验证反馈，可用少量随机全窗口探索及逆概率加权学习survival；这会支付探索、预测和实际round-cost校准费用，假设失配或净收益不足时仍保留固定短窗口或target-only，不从单序列无KV实验承诺cached serving加速。<!-- source-family:SF-2026-ARXIV-2610-28619 -->

这里的“事前”还可细化到每个待接纳位置，而不必整轮只能用一个固定预算：把位置 k 的置信分数错后一位、只读此前 proposal，仍不足以保证资格不看当前 token，因为从整块分数事后选择 K 时，当前 token 可经子孙分数改变 K，再反过来决定自己是否被保留。一个条件式做法是按前沿逐步、不可撤回地接纳，未决定祖先前不暴露子孙分数；另一个是由旧历史在当前块抽样前固定 K，再按 shifted scores 分配，并让请求间抽样随机性独立。[D-cut Appendix B](https://arxiv.org/html/2607.14647v1#A2)给出这两条非预见性路径，但前者可能错过后续预算最优点，且主实验的 deterministic drafts/target-only verification不等通用随机proposal的RS实现已验。不能只由“分数未读当前token”或“接受公式未改”认证最终分布；未闭合时保原固定预算验证或target-only。 <!-- source-family:SF-2026-ARXIV-2607-14647 -->

把线性 draft 扩成树，还需要区分“这个 token 的边缘概率”和“它在已接受父路径下的概率”。一次 block backbone 前向可以共用，但后续节点用低秩 parent-conditioned head 修正分支分布；用于预算的边接受率则应在所有祖先已接受的条件人口上校准，而非混入祖先已拒绝、实际不可达的边。各边估计的乘积提供 path-survival 预算信号，不是未经检查的独立性证明。负载控制器再把这个信号与同 engine、硬件、batch 和温度的验证成本配对，以边际价格裁树；收益不成立时回到代码相同的 chain，必要时关闭 speculation。它增加条件头、校准与部署 profile 成本，不能由更高接受长度推出更高端到端吞吐。

另一条树构造分支可以不补 parent-conditioned head，而直接使用一次 block-diffusion 前向给出的各位置边际分布。把路径质量近似成这些概率的乘积，只是在 factorized draft 分布下挑选有希望的前缀，不是恢复 target 的真实条件联合分布；以节点预算限制 best-first heap，保留所选前缀的全部祖先，再用按 depth 的 position 与 ancestor attention 一次评分整树。验证时由 target 自身的解码规则先选下一 token，只有它恰好命中当前节点的 child 才沿该路径继续，首次未命中的 target token 留给下一轮；最终 KV 只保留已接受路径。这里是 target-own-token 的匹配路径，不把剪树 proxy 当成下述随机 proposal 的接受概率。<!-- source-family:SF-2026-ARXIV-2604-12989 -->

[DDTree 的受限研究](https://arxiv.org/html/2604.12989v1#S4)把树优化限定在该 factorized surrogate，不能由 surrogate 最优授真实 target acceptance-length 最优。一次 drafter 和一次 verifier 也不是恒定费用：堆、tree tensors、更多验证节点和 KV compact 都计费，较大 B 增加覆盖也加重验证；主表按每个 dataset/model/temperature 选最佳 B，不能当不需校准的部署策略。8×H200、有限模型/benchmark与两温度的结果不证明任意 backend 的 exactness、并发 SLO 或净收益；mask、位置、target sampling/commit 或费用验收不成立时，回到原 parent-conditioned tree、DFlash chain 或 target-only，而不是让较高 draft 概率批准输出。

当一个block可能沿几条互斥的未来继续时，仅把每个位置的边际概率相乘，还会把不同未来的片段拼成高分却不连贯的路径，消耗有限树预算；无tie等条件下的构造给出这种chimeras开销下界，不说明所有真实续写都服从该例。[一个替代分支](https://arxiv.org/html/2611.13017v1#S3)在同一drafter前向中引入多个mode embedding，各自提出整块候选，以共享latent mode保留跨位置耦合，再让target沿自己的已接受路径选中可覆盖的未来。它不把排序heap的best-mode proxy等同完整mixture概率，也不恢复target联合分布本身；验证仍须守ancestor mask、位置和仅提交已接受路径的状态合同。多mode新增queries、训练与树构造/验证费用，少量新增参数不等恒定计算，较大batch还会输给原树或chain。Hybrid kernel的实数等价亦不保BF16近tie逐token一致；模式、数值或净收益不合时，保单mode、parent-conditioned tree或target-only，不由较长接受路径签分布/质量与SLO全保证。

<!-- source-family:SF-2026-ARXIV-2611-13017 -->

随机解码下，树的选形与验证还须共享同一个抽样合同：先决定是否接纳下一 slot，再看该 slot 抽到的 token；兄弟节点从排除已有抽样的 proposal 依次无放回抽取，target 按同一 draw order 重构对应 proposal、执行接受比与正部残余更新，不能按 token 值事后丢弃或重排兄弟。否则确定性 top-k 树即使看似高概率，也可能改变输出分布。[受限树状研究](https://arxiv.org/html/2609.22098v1)保留了这一偏差反例，以及 greedy-match 校准标签到 sampling 拒绝率仍未单独隔离的差异；其 H200/BF16 matched research harness、A100 动态引擎和排除 drafter/prefill 争用的模拟不是同一生产吞吐证据。校准漂移、draw-order 重构或实际成本验收失败时，保留原 chain/target-only 路径，不将预算估计当作 exactness 保证。<!-- source-family:SF-2026-ARXIV-2609-22098 -->

树形选择并非只能在确定性 top-k 与完全随机扩展之间二选一。一个受限混合分支先保留 top-m，再从归一化 tail 抽一个 token，最后补不重复的高概率候选；供树排序的 proxy 与用于 target 验证的真实 proposal 必须分开。对 m≥1，取 proxy=min(q_m,tail mass)，既不依赖抽到的身份，又不小于最高 fill 概率，使 sampled slot 固定在 fill 前。按 path proxy 裁树还须保持祖先闭合与明确 tie order；单说 proxy 与 token 独立不够，低于 fill 的 proxy 仍会让是否保留取决于抽中谁。验证先按真实 tail 执行接受/正部残余，再处理确定性点，不能拿排序分数冒充抽样概率。

这条受条件构造的 lossless 论证不授予任意事后剪枝。正文 m=0 的 q_1+ε 与附录基例的 z=1 未统一，不继承该分支的全域保证；树排序用原概率、抽样/验证经温度处理时也必须保存各自身份。受限 A6000、三个 target、六项任务的三 seed 结果支持小幅 accepted-length 与速度收益，但低温下收益收窄，更多 deterministic slots 会剪掉随机探针。稀疏概率实现又牺牲 tail 覆盖，完整词表 PyTorch 对照未作同等优化；排序、采样、真实 proposal 重构与 KV commit 都有成本。边界或测量无法核实、温度/模型改变或收益不足时回到原 chain/top-k/target-only，不以理论精确性认证任务真值或生产 SLO。 [必要机制与反证](https://arxiv.org/html/2609.21827v1)。<!-- source-family:SF-2026-ARXIV-2609-21827 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-37532:start -->
预算决策还必须能落到 executor 的 shape。Block-diffusion drafter 保留全长候选最容易复用已训练资产，但每请求等宽验证会把低存活 suffix 和 padding 一起付费；统一裁短又会丢掉长可接受前缀。一个受限实现保留 full draft，以独立 predictor 给 prefix 打分，在同一 batch 的较小验证容量内分配不等长窗口，再把这些窗口紧凑打包。固定地址、固定 shape 的 workspace 将变化的 offsets/lengths 当作数据传递，使 token、position、KV reference 与 acceptance row 对齐同一请求边界，而不是每步由 host 重切 tensor 或重新捕获图。

Controller 只选择验证工作；target 仍拥有 acceptance、successor sampling 与 accepted-prefix/KV commit，长度选择不得依赖本轮接受随机数。Predictor 仍需按 target–drafter pair 监督训练与版本绑定，图兼容也不证明输出分布或质量已验收。[DScale v1 §III–IV](https://arxiv.org/html/2609.37532v1)的主证据限两种 Qwen targets、数学/代码、A100 和 closed-loop 并发；accepted-token retention 对照同时扩大了预算，不能归因于纯重分配。低并发、预测漂移或边界/packed layout 无法一致提交时，固定窗口与普通 draft–verify 继续成立；tile/kernel 实现属于第49章，这里的 owner 仍是验证容量与提交语义。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-37532:end -->

若先从同一个 drafter 独立抽多条完整 path，再按 target 相关的规则选其中一条，验证面对的已不是原始单 path proposal：选择改变了中选路径的分布，必须重构该 selection-induced distribution，再校正接受与残余抽样。[多路径 block verification 的受限构造](https://arxiv.org/html/2602.16961v1)用 q^Γ 表达这个分布，并在“接受一个 prefix、再补一个 correction token”的算法类中分析最优接受长度；其 greedy 多路径实现不继承全局最优。排序还必须有一致严格全序：原文 injective 排序定义与可能相等的 p/q 打分未统一，直接用严格小于公式处理 ties 会漏概率质量，因而不能把未澄清 recipe 当作所有输入均 exact 的已验证实现。更多候选也增加 draft、选路和验证费用：有限 OPT 对照中 K=4 的接受进度增加而 walltime 更差，较大模型在温度1时连每次调用进度也可能下降，低温又可改变取舍。只有 selection distribution、支持域、tie policy 和实际成本均可核验时才采用该分支；否则原 block verifier、chain 或 target-only 继续合理，接受长度不替代端到端 SLO。<!-- source-family:SF-2026-ARXIV-2602-16961 -->

分支预算还可以改变fork发生的位置，而不只是选择多少条完整path。先生成一段共享trunk，再在其已实现prefix下独立展开多条suffix，能复用共同草稿工作；代价是减少早处分叉的覆盖，并把trunk长度、suffix长度和宽度耦合到同一验证成本。[延迟树展开的受限实现](https://arxiv.org/html/2602.16994v1)让selector从有限三元组中选择，但selector的输入必须是当时可取得的状态：上一token的target/draft特征可复用，当前root的target特征缺一行KV，读取它要另付target forward；原接口只额外取当前draft特征。共享prefix下的proposal仍须按相同条件验证，selector不拥有acceptance或commit权，也不能沿用任意事后选路的原proposal。离线多次验证标签、warmup硬件曲线和MLP推理都要计价，forward延迟和accepted progress的surrogate不是生产并发/SLO实测；有限对照中某些模型的每次进度或tokens/sec反退，NDE也不在所有模型上提高速度。feature时点、采样合同或成本校准失配时，固定tree、较早fork与普通chain仍合理，不把dataset级oracle最优形状当作线上免费信息。<!-- source-family:SF-2026-ARXIV-2602-16994 -->

### 从全局 Verify Length 到输入自适应 Block Policy

全局动态 depth 让 runtime 根据 acceptance profile 和 batch capacity 调整本轮预算，但同一 workload 内的输入
也可能拥有不同可预测性。固定长度在分布稳定、controller 不可校准或 batch 形态简单时仍最容易复算；当最优
长度集中在训练 block 附近的小范围内，可以把选择改写成受约束分类，而不是无界搜索：

```text
current hidden-state snapshot
→ predict one block size from a bounded local set
→ draft that many provisional tokens
→ target exact verification
→ commit accepted prefix / rollback suffix
```

这里 predictor 只拥有 proposal budget，不拥有 correctness。Target 的 verification、sampling policy 和 rollback
语义保持不变；因此 controller 预测错时应退化为额外 draft/verify work，而不能静默改变输出分布。相应 identity
至少绑定 target/drafter revision、hidden-state interface、candidate set、sampling contract 与 runtime profile。

输入自适应获得更细的 acceptance/cost 匹配，却新增离线 label search、controller training、distribution drift 和
batch fragmentation。BlockPilot v1 的受限实验还显示 label construction 会随模型和候选数增长；它没有证明
controller 可跨硬件、并发或 SLO 直接迁移。若 acceptance 差异小、label 成本高或 scheduler 已能用更便宜的
online statistic 调整 depth，全局固定或 runtime-level policy 仍更合理。

预算选择还包含两个互相耦合的问题：树要继续生长多深，以及已经生成的节点中要交给 target 验证多少个。只训练前者而固定后者，会让控制器适应一个上线后不再成立的验证成本；只训练后者也可能依赖固定深度形成的候选分布。一条受限分支先分别训练“继续/停止”的 depth policy 与 verification-size policy，再交替冻结其中一个、更新另一个，使二者适应彼此改变后的候选和成本。奖励采用本轮接受 token 数除以 draft 与 verification 时间，而不是单独最大化 acceptance length；它只调整 proposal 和验证工作量，target 的接受、采样与提交合同不能交给控制器。

联合适应新增策略训练、硬件成本校准与分布漂移风险，局部每轮吞吐也不等于多请求公平性、尾延迟或 fleet goodput。[受限实现](https://arxiv.org/html/2603.01639v1)的组件消融并未显示每个组件在每种模型上都单调增益，且采用 HumanEval 训练后在指定任务上测试；没有证明策略可跨硬件、并发和 SLO 无校准迁移。运行时应另计决策开销并保留正确性回归，成本分布稳定或学习成本无法摊销时，固定 tree、单一在线 depth policy 仍是合理选择。<!-- source-family:SF-2026-ARXIV-2603-01639 -->

请求之间的最优 draft length 也可能同时不同并随轮次变化。把整个 batch 锁在同一 draft/verify barrier 上，虽然实现简单，却会让短 draft 请求等待长 draft 请求；异步分支允许同一次 mixed forward 中部分请求继续 draft、部分请求执行 target verification，并依据在线 acceptance/cost 为每个请求更新计划。它改变的是 per-request control state 与 batch composition，不改变 target 对 accept/commit 的最终所有权。代价是更复杂的 KV refresh、混合 kernel、饥饿与调度公平性；作者的 1.70–4.58 倍结果绑定三模型、五类 workload 和披露 GPU，低并发、短输出或 mixed forward 效率不足时仍应回退同步 batch。

<!-- source-family:arxiv:2609.17943v1 -->

不消除同步barrier时，端侧draft还可与共享接入带宽联合分配。设设备k起草Lk个token、每token计算Tsk，上传每token概率记录Qtok，所得带宽Bk与频谱效率rk；一轮等待可近似写成 `max_k Lk(Tsk+Qtok/(Bk rk))`，再加server的batch验证时间。[Multi-SPIN的条件模型](https://arxiv.org/html/2606.04581v1#S5)在给定长度、已知稳定参数和可连续分配带宽时，先等化各端整段draft-upload时间，再比较长度组合；统一长度下等化的是每token时间。因而改变一端长度也会改变共同最慢界与带宽份额，不能把各请求的单机最优长度与平均带宽直接拼成共同最优方案。

这只是proposal资源控制，不接管target验证与提交。模型用逐位置iid的平均acceptance估计输出进度、忽略下行并把验证时间近似成batch-size函数，不能直接描述真实prefix survival、padding/长上下文或尾延迟；连续放松、整数取整与有限搜索也没有自动获得离散全局最优。Profile、acceptance估计、搜索、完整概率上传与控制往返均计费，截断概率后的residual与状态回滚须另验，sum-goodput不保证每用户公平。链路、人口或净费失配时，保留固定短draft、保守带宽/同步batch或target-only，再用完整轮次和质量回归验收，不从低带宽下相对固定baseline的局部收益签发exactness或SLO。<!-- source-family:SF-2026-ARXIV-2606-04581 -->

更细的请求预算也不要求在每个 draft depth 都运行一个停止判据。若深度间的置信信号并非同样有用，可在离线校准后只保留少数有区分度的 depth gates，并为这些深度分别设阈值；在线把有限的共享节点预算优先分给更有希望继续延伸的请求，没有合适的深度延伸时再考虑局部加宽。这是 proposal-tree 形状与请求间分配的替代分支，不是赋予置信模型提交权；target 的验证与回滚仍决定哪些 token 能进入正式历史。

稀疏 gate 减少控制开销，却可能错过请求可预测性突变，优先分配还增加校准漂移、公平性与 ragged-tree 执行成本。尤其“剩余预算大于零”不等于还能放下下一次整组扩展：runtime 必须按实际将分配的节点做 admission，不能把启发式伪代码当成严格容量或最优性证明。ECHO v1 的高低负载配置同时改变 depth、width 和节点预算，接受长度或平均深度也不是节点利用率，不能据此分离每个控制组件的收益或承诺通用 SLO。置信不足、负载稳定或展开成本不能摊销时，固定 tree 和更简单的 depth policy 仍应保留。<!-- source-family:SF-2026-ARXIV-2604-09603 -->

### Acceptance 不是独立常数，在线决策必须结算系统状态

固定 proposal 长度在负载稳定、draft/target 成本可预测时最容易实现；进入共享 serving runtime 后，同一请求的收益会随队列、形成中的 batch、draft 与 verification 成本以及 acceptance 分布一起变化。在线策略因此应比较“继续串行 target decode”与“本轮 proposal + verify”的条件期望，而不是只追逐接受率：

```text
request state + live load + emergent batch
+ draft / verify cost + acceptance estimate
→ speculate | shorten | bypass
→ observe latency and accepted boundary
```

这把 speculation 从静态模型属性提升为 runtime policy，却引入估计误差、控制开销和策略抖动。负载较小、draft 极便宜或估计器尚未校准时，固定长度乃至关闭 speculation 仍是更可预测的基线；评估必须同时报告端到端 latency、goodput、拒绝回滚和额外算力，而不能用 acceptance 单独替代系统收益。

<!-- source-family:SF-2026-ARXIV-2605-15051 -->

## 验证预算还要支付驻留、搬运与执行成本

共享容量不仅是本轮有多少验证 positions。两模型的历史、expert 权重、图与临时状态都要实际放得下，读取与重建也会随树形改变；因此先看 residency 与 transfer，再讨论能否用更便宜的 kernel 执行同一份验证工作。

### Memory-limited Speculation 要联合规划树与驻留状态

固定 draft depth 或只最大化 acceptance，在 draft/target state 都能常驻设备时容易实现；内存受限后，扩大候选树会同时增加 KV、intermediate state 与 verification batch 占用。级联自适应树把候选扩展顺序、存活概率和 memory budget 放进同一 plan，scheduler 拥有分配与裁剪权，draft 只提出候选，target verification 仍拥有 commit authority。

联合规划可能提高单位内存的有效接受长度，却带来在线估计、树管理和不规则 kernel 开销；预测偏差会让高价值分支被过早裁掉。短输出、低并发或显存宽裕时，固定 verify length 仍更稳定。`arXiv:2605.11186v1` 的 §4–§6 只支持作者模型、显存和 workload 下的级联树结果，不证明 production serving 的端到端 SLO 必然改善。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11186 -->

内存预算不只决定候选树，也决定验证如何读取历史。显存不足时，整层历史 KV 搬回后再验证最容易复用成熟 attention，却把完整传输停顿放到关键路径。另一分支将 target 已提交的旧 prefix 复制到 CPU：用 H 表示已完成迁移的历史边界、C 表示 committed 边界、L 表示候选 frontier，维持 H≤C≤L；只有 copy 完成并确认可用才推进 H，释放对应 GPU 历史。近期 committed tail 与未验证 frontier 留在 GPU，拒绝只撤销 frontier，不回滚 CPU history。每个流入的 history chunk 服务本轮所有 verification queries，但每个 query/head 分别维护 running maximum、按新最大值重标定的分母与加权和，最后各自归一化；候选区域仍保留各 query 的 causal mask。分块的实数 full-attention 等价，不代表浮点逐 token 重放相同。

传输窗口还可在同 GPU 推进 drafter，但只有估计的 target 延迟增量和剩余窗口同时允许时，才准入一个完整 token forward；收到完成 ACK 后再考虑下一步。过期 round 不启动，已启动工作则等结束后退回 target 独占。TPC 限制不隔离 L2 或带宽，draft 越快也可能越妨碍目标。[SpecStream v1 §4–5](https://arxiv.org/html/2609.33184v1)的有限 A800 配置中，acceptance 增长仍可能吞吐下降，长历史 offload 仍慢于全 GPU 路径，drafter KV 也继续增长。离线调参、copy、共享资源和完整请求成本均需核算；窗口不稳、容量足够或收益不足时，串行 draft–verify、完整恢复和普通 AR 继续成立。<!-- source-family:SF-2026-ARXIV-2609-33184 -->

与在同一 GPU 寻找空档不同，[DuoDecoding v1 §3](https://arxiv.org/html/2503.00784v1#S3)让 CPU 沿带未验证尾部的共同输入继续草拟，同时 GPU 验证上一轮的尾部；此前尾部一旦发生拒绝分歧，依赖它的新草稿也作废，CPU 不取得提交权。草稿预算按 CPU 单步时间与 GPU 验证窗口估计，概率同步、首次草拟和分歧重起仍计费。受测单 A800 和 16 核 Xeon 上，首 token 仍慢于普通自回归，个别负载的静态两序列也略胜动态分支。硬件、链路、并发或接受率不匹配时，保同设备方案或普通 AR，不由重叠推断普遍加速或分布等价。<!-- source-family:SF-2025-ARXIV-2503-00784 -->

若target的expert权重已需逐层从host搬入、历史KV也驻留DRAM，speculation的粒度还会同时改变两条资源路径。可以让CPU直接为一组draft queries计算chunk attention，把历史读取服务于多个待验证token，GPU则执行该批触达的experts；draft自身的参数和KV仍有独立容量预算，GPU放不下时可按请求batch分成GPU-only与CPU-attention/GPU-FFN两组，而非默认小模型的历史免费常驻。[受限offloading对照](https://arxiv.org/html/2508.21706v1#S5)支持这个验证粒度与驻留计划的耦合，不证明draft越长越快：更大chunk摊薄搬运，也会增加CPU attention、候选生成及KV占用，所选k依赖当前prefix、容量和同workload的acceptance/profile。Target仍拥有分布验证与KV提交权，原mask文字不一致不能转成已核exact实现；把batch设到DRAM上限也不是在线服务SLO的最优解。Profile、两模型状态、全部CPU/GPU执行、传输、候选与拒绝重算均付费；原无SD变体已有memory/pinning改进，跨硬件还改变CPU和DRAM，不能把全部吞吐差唯一归于speculation。长度或接受率漂移、CPU验证成瓶颈或净收益不足时，缩短draft并重校准，保留固定placement/普通AR；容量足够且时延敏感时，原全GPU路径仍合理，不由局部吞吐批准普遍更快、无质量差异或低成本服务。
<!-- source-family:SF-2025-ARXIV-2508-21706 -->

即使draft参数很小，长历史也可能使其每个proposal反复扫描一份独立的全长KV，令便宜候选不再便宜。另一条分支只给draft保留sink与近期窗口：在其逻辑索引中拼接这两个key集合，沿用原绝对position；target仍读取完整已提交历史并拥有最终验证权。若运行时还把draftpool物理缩成sink＋窗口＋本轮候选槽的环形驻留，就能同时减少每轮读取和独立draft历史容量；只裁attention索引而不收回allocation则只有前者。两份cache的逻辑长度、位置、bonus与拒绝回滚仍须分别对齐，不能因target留有旧历史就假定被逐出的draft状态可直接拷回。缩的是proposal信息，不是target的历史；经典随机路径仍要求用真实proposal分布执行接受比与正部residual，不能用“拒绝后直接从p抽样”代替校正，也不能从greedy结果推任意sampling或BF16逐bit等价。

[Windowed-MTP的受限长上下文对照](https://arxiv.org/html/2607.21535v1#S4)支持把draft的可见历史与target的验证历史分开预算，不支持所有窗口都净赢：远处证据有用时接受长度会下降，较短历史无扫描收益，低接受/高batch下target-only还可赢峰值吞吐。单种窗口、框架与硬件上的decode收益不是TTFT或生产SLO；后端切换、按臂调整KV预算、同一记录复制batch和单seed/轮内统计也不能当独立混合请求验证。Sink/窗口与候选槽驻留、双模型prefill、索引/环写入、全部draft/verify/拒绝重算及数值/任务回归都计费；参数、位置或状态接口失配、远程依赖使接受下降或净费用不合时，保完整draft历史、缩短proposal或target-only，不让更小draftpool取得提交或安全保证。<!-- source-family:SF-2026-ARXIV-2607-21535 -->

若不愿改变target权重，又没有合适的小模型，proposal还可由target自身的低比特替身构成：仅为卸载层另存驻GPU的量化权重，已驻GPU层则共享，并让draft读取target已验证的历史KV，再由target验证覆盖本轮新追加状态。[受限替身起草分支](https://arxiv.org/html/2509.18344v1#S4)改变的是proposal的驻留与历史接口，不证明量化层会产生相同KV，更不允许任意跨模型cache互换；树的位置、mask与回滚也须对应同一已提交前缀。Target搬权重昂贵时可以容忍更深draft来摊薄forward次数，但接受长度增长同时增加起草、树和验证费，不能只最大化它；proposal降温也不能顺带改变目标采样分布。所测单请求/程序显存限额、不同驻留层数及AR五例对SD二十例不授统一配对加速，部分任务反退，独立量化模型在允许改目标时仍可更快。替身制备、编译、两路状态与全部搬运/验证均付费，完整随机校正实现未核，不由lossless标题认证同分布；容量、兼容性或净收益不合时，保普通offload、较浅draft或验收过的直接量化。

<!-- source-family:SF-2025-ARXIV-2509-18344 -->

冻结 target 的浅层 imitation 与读取 target KV 的 recurrent proposal 之外，还可为已部署主干新增 late-exit dense Transformer head：以 final hidden 起草，沿时间历史 cross-attend target 已有 KV，而不是把浅层 hidden 拟合到末层或另建独立 drafter history。这是新增 head 的结构/训练接口选择，不是首次冻结主干或共享 cache；只训练该 head 允许 retrofit 已有资产，省去其独立 history prefill 与重复 cache，却不省 head 参数、求值和 KV 访问。冻结主干不让 proposal 取得验证/提交权，也不单凭权重未变证明任意采样与有限精度缓存代码逐 bit 等价。

[Gemini Nano 的受限部署说明](https://research.google/blog/accelerating-gemini-nano-models-on-pixel-with-frozen-multi-token-prediction/)给出这条 retrofit 分支：当前仍严格验证错误 draft，放宽验证只是未来方向。原文性能比较的正文与脚注基线不同，且未披露完整长度、并发、精度与能耗协议，不在这里签发普适倍率；兼容的 target/head revision、已确认 prefix、cache 读口与拒绝回滚须一起验收。Head 适配、全部 draft/verify、驻留与独立输出回归均计费；接口、接受率或净收益不合时，保留 target-only、成熟独立 drafter 或原联合 MTP，不由零额外历史声称整请求零内存、零训练或无损热替换。<!-- source-family:SF-2026-GOOGLE-FROZEN-NANO-MTP -->

固定NPU图还会使“稍后可能接受的长draft”与“当前可驻留并执行的图”成为两个预算：可先让小chunk图运行，再按profile渐进加载后续prefill/decode图；检索到的draft经目标prefill分布校准，拒绝后若仍有匹配子段，可暂存为下一轮待验证候选。[CoordGen的受限分支](https://arxiv.org/html/2510.15312v1#S3)不沿用原前缀下的接受资格，重新分词或修正前缀后仍须由target重新verify；语义相似不能让旧子段直接提交。图调度是profile下的贪心选择而非全局最优，短或无关draft仍可能不回本。三款手机上的时延与A100接受率实验分账，校准、retokenization、候选状态、全部图加载/驻留及CPU/GPU残留算子都付费；图/状态支持、热条件或净收益失配时，保短固定draft、原串行加载与target-only，不从更高接受率批准任意采样exactness或移动端实时SLO。

<!-- source-family:SF-2025-ARXIV-2510-15312 -->

### Edge 场景先管理 Draft Residency，再谈 Acceptance

多个 draft model 理论上可以按阶段选择最佳 proposal，但 edge device 的主要代价可能是把 draft 从存储搬进内存。把“哪个 draft 可能有效”和“哪个 draft 当前 resident”分离后，scheduler 可以根据预测维护一个有界 working set，并把加载与 target execution 重叠：

```text
phase signal → draft-effect prediction
→ memory-feasible resident set
→ prefetch / evict
→ propose, verify and update prediction
```

它用 predictor、驻留抖动和预取带宽换更少 reactive load。Draft pool 小、内存足够或预测不稳定时，固定单 draft 更简单；切换成本必须计入 acceptance gain，不能只比较被接受 token 数。

#### MoE verification 还要结算 target-expert expansion

Edge MoE 的 speculative cost 不能只看 draft acceptance。若 target experts 从 CPU 或 Flash 按需搬运，多 token block 的 verification 会激活各 token expert 的 union；更长 proposal 可能减少 target steps，却触发更多 weight loading。一个受限分支使用固定驻留的 draft expert 产生候选，再由 confidence 与预计 expert expansion 共同截断 block，并预取 target experts；最终 token 与 KV 仍只由 target verification 提交。

它用额外 draft training、router-agreement state 和误预取带宽换更少 reactive load。模型已全驻留、batch 足以摊销 loading、预测漂移或 draft artifact 不可治理时，普通 target-only offload 或现有 speculative path 仍更简单。Acceptance、expert union、residency 与 transfer 必须进入同一个 workload contract，不能用接受率代替端到端 latency。

如果多验证几行会触发更多专家换入，却又想提早知道哪些权重可能用到，就不必让两个窗口一样长。[H-OPT 的受限做法](https://arxiv.org/html/2612.35846v1#S3.SS2)只让短前缀进入验证；较长草稿的后段只给出何时可能用到某个专家的预测，供缓存暂留、提前取回或驱逐排序。即使后段不参加验证，或该草稿链因短前缀中的拒绝而偏离实际生成，预测仍可能有用，但不能授予任何 token 或 KV 提交资格；实际路由仍以 target 为准，必需权重按需取回。估计下一次使用步数会受接受长度偏差影响，过期预测须失效；额外草拟、预测器和共享传输队列的拥塞都计费。有权重常驻、预测不稳或需求被预取拖延时，缩短预测或回到按需加载；小批、部分权重驻留的单 GPU 对照不证明任意并发下有净收益。<!-- source-family:SF-2026-ARXIV-2612-35846 -->

还可以不另训练 draft model，而直接借用 target 的非 expert 参数和 GPU 中驻留的少量 hot experts 生成 proposal。draft阶段不换入CPU专家；缺失expert只在proposal路径由驻留子集或离线affinity替代，完整target验证仍按真实路由取权重并裁决输出，再按本轮激活热度更新下一轮驻留集合。这改变的是 draft artifact 与 residency 的关系，不是允许替代 expert 的结果直接提交；验证中的 expert union、换入字节与 accepted progress 必须共同结算。

它省去独立 draft 训练，却增加 affinity校准、热集替换、缓存抖动与额外验证工作；更多驻留draft专家提高接受率，也可能因compute增加而更慢。作者的NLLB/WMT greedy精确匹配与Mixtral/Scout的sampling配置是不同验证合同，借用同一target权重本身不证明任意采样exactness。Xeon、H100/PCIe5与有限batch结果中，小batch缓存可优于speculation；模型已全驻留、hotness漂移或替换成本超过收益时，应回退target-only decode、静态cache或已有draft。运行时仍须先核自己的正确性与负载，而不是采用一个最大吞吐倍率。

<!-- source-family:SF-2026-ARXIV-2604-10152 -->

MoE target 还暴露第二个成本轴：draft 的 token acceptance 高，不代表验证便宜；若候选触发大量分散 Experts，weight movement 与 All-to-All 会吞掉收益。drafter selection 因而需要联合估计 acceptance、verification FLOPs、Expert-set overlap 与通信，并在预测失准时回退普通 Decode。作者实验只覆盖其 MoE、draft 与硬件，不能把某个 Expert 阈值当成通用配置。

<!-- source-family:SF-2026-ARXIV-2607-10661 -->
<!-- source-family:SF-2026-ARXIV-2607-12696 -->

但 expert union 的额外成本还取决于普通 decode 已经触达多少 expert。假设有 8 个等大的专家，每个位置独立均匀选一个。连续 m 个位置全都绕过某个专家的概率是 (7/8)^m，因而预期触达 `8·(1−(7/8)^m)` 个不同专家。把 1 个位置扩为 4 个，预期从 1 个专家升到约 3.31 个；把 32 个位置扩为 128 个，却只是从约 7.89 个升到接近 8 个。两次都把位置数放大四倍，要新读的权重却可能很不一样。这里假定一次前向内相同专家的权重能复用，不是对实际访存次数的测量。

小 batch 时，每次验证多个 token 可能读到普通 decode 没触达的 expert；batch 增大后，普通 decode 可能已经触达大多数 expert，而每个 FFN 仍受读权重的带宽限制，此时多验证几个 token 才适合摊薄成本。batch 再大、FFN 转为受计算限制时，这个收益又会收窄。[MoESD 的受限对照](https://arxiv.org/html/2505.19645v1#S3)因此先在同一 batch 比较 target 一次验证多个 token 与单 token 的前向成本，再合算 draft、拒绝采样与每轮实际提交的 token。其分析假定路由近似独立、均匀且 KV 不是主瓶颈；短输入的 Qwen2 MoE 测试和人工改 top-k 的消融不提供其他模型、硬件或长上下文的固定转折点。若实测验证成本吃掉了提交收益，保留普通 decode 或缩短 draft。<!-- source-family:SF-2025-ARXIV-2505-19645 -->

MoE还会让“少读专家字节”与“更快验证”分离。一次verify内去重expert可减少请求的权重字节，但原per-slot kernel的重复读可能命中片上缓存，具有更高的有效带宽；把同一峰值带宽分给两种kernel会误判。令 `u=E_dedup/E_slot` 为同编码下请求字节之比、`r=β_dedup/β_slot` 为各自实测有效带宽之比，在相同固定开销条件下，去重只有 `u<r` 才更快；编码膨胀、launch和其他开销不同须另计。[受限MoE推测研究](https://arxiv.org/html/2610.34440v1#S3)支持这一反例，不能从路由复用率直接挑draft长度。其几何接受率、oracle draft和batch1限制外推，主体模型在整机测量后拟合，跨模型迁移亦会失准；requested bytes不是实际DRAM流量，单层微测不等全图。应按目标模型、kernel和负载重测，再支付drafter/verify/host完整成本；去重交点未到或净收益不合时，保留原per-slot kernel、较短draft或target-only。<!-- source-family:SF-2026-ARXIV-2610-34440 -->

### Flash-resident Target 改写 Draft/Verify 成本模型

模型都驻留 DRAM/GPU memory 时，speculation 主要比较 draft compute 与 target verification；在手机等受限设备上，大 target 可能每轮都从 flash 流式读取权重，而小 draft 常驻 DRAM。此时多 token verification 的主要收益是摊薄 target weight IO，state placement 本身进入决策。

它用 draft memory、候选回滚和额外控制换更少 target loading；acceptance 低、flash bandwidth 足够、target 已驻留或 thermal/power 约束改变时，普通 decode 仍可能更快。手机实验必须绑定设备、模型、量化、长度、温控和 batch，不能把 flash-backed 收益外推到 server GPU。

<!-- source-family:SF-2026-ARXIV-2605-16786 -->

装载窗口也不是任意并行的许可。[LLMCad 的受限端侧实现](https://arxiv.org/html/2309.04255v1#S3.SS4)只在目标权重装载期间、内存仍有余量时让小模型多起草，目标开始计算便让出计算资源。若验证拒绝了某个前缀，依赖该错误前缀的后续草稿也要废弃，不能把重叠产生的候选记成已提交进度。装载、起草、验证及废弃要在同一轮记账；没有足够内存或重叠收益时，保留不重叠的验证或普通解码。原设备与任务结果不能给不同存储介质、热状态或并发下的调度阈值。<!-- source-family:SF-2023-ARXIV-2309-04255 -->

### Verification 可以稀疏化，但 Exactness 不能稀疏化

先区分稀疏的是候选路径还是最终目标。长前缀上，小模型省权重读取，却未必能提出与目标相近的续写；同一目标权重若只读取选中的历史 KV，又能更接近目标，但依然是近似分布。[TriForce](https://arxiv.org/html/2404.11912v1#S4)把两者串起来：小模型先提出草稿，使用检索 KV 的同权重模型检查并续成较长候选，只有读取完整 KV 的目标模型能决定最终提交。中间层接受并不给 token 提升提交权限；拒绝后的更正和缓存推进仍以最终目标为准。多维护两条候选路径会增加 KV 驻留、选块刷新和验证成本。长前缀下减少完整 KV 读取才可能摊销这些成本；低接受率或短前缀仍可保留单级投机或普通解码。
<!-- source-family:SF-2024-ARXIV-2404-11912 -->

如果开销来自候选树太宽，还可以在同一次 target 验证中途减少后段要计算的分支，而不是缩短历史 KV、让浅层起草，或在验证前缩小整棵树。[ProPD 首版 §4/Fig. 5 与 §5/Table 2](https://arxiv.org/html/2402.13485v1#S4)先计算前几层，再用中间 head 给各父节点的可能后继排序，只把保留路径送入剩余层。切片后仍须保留祖先可见性和逻辑位置，只有完整目标的结果能提交；若目标选中的后继不在树里，用目标结果推进一步再起草，不把中间排序当成接受判据。剪得更早可能省下更多后层工作，却也可能缩短当轮接受前缀；要把额外 head、掩码切片、重排和调度都算进去。论文的对照限于 greedy，不证明随机采样、近并列时的逐 token 重放或任意后端的 KV 等价；净进度不增时保留原验证路径。<!-- source-family:SF-2024-ARXIV-2402-13485 -->

另一种情况是最终目标本身就使用稀疏注意力。这时可以优化稀疏验证的执行，仍应保持它声明的目标分布。

长 draft block 让 target 一次处理多个 verifier queries，但动态稀疏 Attention 为各 query 选取不同历史块，逐 query 执行会反复搬运重叠 KV。一个保持该 sparse target 选择语义的分支把附近 queries 分组，合并其 selected-block 索引，只加载一次 union 中的块，再按每个 query 原本的块集合和因果位置施加 mask；它减少的是验证内部的 KV 搬运与 launch，不是跳过可能出错的候选 token。分组、sort/merge 与 mask 也有成本，重叠少或 draft 短时应保留独立 query 路径。

让整组复用代表 query 的索引、或跨层继承索引，可以继续省 routing 与融合成本，却已改变 sparse Attention 选择，必须与每 query 独立选块的 strict 路径区分；保持分组前后的 sparse target 语义也不等于恢复 dense target。Controller 只在明确 precision class 内选择树形、分组与 refresh/reuse，target 仍决定接受和提交。[SpecSA exact-v1 §3–7](https://arxiv.org/html/2605.19893v1)的证据限 H100 PCIe、NSA-adapted 模型与所列负载；四项1B质量对照不证明任意模型或采样分布不变，6.86×局部 kernel 与3.49×相对AR NSA的端到端收益也不可互换。Profile 漂移、质量或净收益未通过时，回退独立选块、全 refresh 或原 verifier，不以 acceptance 较高认证无损与生产 SLO。<!-- source-family:SF-2026-ARXIV-2605-19893 -->


候选树也会令不同 query 重读同一祖先的 KV。按节点把读取该节点的 queries 归组可以复用 KV，长短节点落到不同计算块时，则可能有的线程块早早结束，有的长期占用资源。[DeFT v2 的分块](https://arxiv.org/html/2404.00242v2#S3.SS3)把树按深度优先顺序展平，再切成近等长的 KV 块。块内各节点或片段以位掩码记录哪些 query 可见，最后按每条 query 的全局 log-sum-exp 合并局部输出。物理切分保留逻辑祖先，验证与提交仍按原规则。KV 等长只平衡一部分工作，query 重复加载、掩码、归并和不同有效读数仍会影响耗时。短树、共享弱或元数据费用较高时，可保留已验的按节点路径。<!-- source-family:SF-2024-ARXIV-2404-00242 -->

当 verifier 的主要费用是历史 KV 读取时，还可以让 draft 不只提名 token，也提名 target 将读取的历史位置。先用离线 attention 的 KL 相似性建立单调层映射，再从 draft attention 挑选 key，合并同一 draft block 各 query 的索引为 CSR，交给 target 的稀疏验证 kernel；这条分支把选址工作移给另一个模型，与在既定 sparse target 内合并重复读数不同。[SpecAttn 的方法与直接反侧](https://arxiv.org/html/2510.27641v1#S3)同时划出权限边界：draft 保留的 p 质量不等于 target 的 p 质量，离线层相似不认证每个在线 query/head；删 key 后重新归一化的 attention 也不同于对完整 softmax 权重作零掩码。即使 acceptance 对这个近似 target 精确，输出也不再自动保持原 dense target 的条件分布。固定十轮二分取最后阈值还不能保证达到指定质量或最小集合，阈值、实际保留质量与回退应另验，不把无排序当 exact nucleus 证书。作者单 RTX4090、TinyLlama1.1B/Llama2-7B、PG19 截2048且10% prefill 的设置中，p=.95 的 PPL 从6.435增至7.419，换取所列78.4% KV load减少；p=.97 端到端59.95 token/s却低于完整 speculation 的68.26，不能用局部 attention 加速覆盖质量或净收益反退。应固定双模型/checkpoint、层映射、precision、gamma、密集首层、索引与因果 mask、目标分布身份和完整质量预算；离线采集/匹配、双模型 prefill、draft attention materialization、选址/union/CSR、验证、拒绝重算及独立质量回归均计费，少读 KV 不等于少驻留全部 KV。目标保真、阈值资格或端到端费用不合时，回退完整 verifier、原 draft/target 校正协议或已验收的稀疏路径，不把未细化的 argmax/CheckAcceptance 补成 sampled rejection、rollback 的完整实现保证。
<!-- source-family:SF-2025-ARXIV-2510-27641 -->

### 动态候选树必须编译为 Accelerator-safe Commit Plan

容量可行之后，还有提交可行性：动态控制器选出的树，必须在目标 executor 上保留 token、ancestry、position 与状态边界。编译只改变执行组织，不能用静态形状替代验证语义。

预算固定时，规划器还要决定把节点留给哪条路径。[OPT-Tree 的受限分支](https://arxiv.org/html/2406.17276v1#S3)把草稿沿路径给出的条件概率相乘，作为节点的候选分数。分数沿路径不增，所以从已展开的节点中取分数最高的一组，并在同分时先取祖先，可以保持前缀闭合。若继续加深只带来很小的分数和增量，就停止扩展。这些分数之和反映草稿估计的覆盖，目标模型的接受和随机采样合同仍由验证器决定。额外的草稿前向也须计入墙钟，估计失准或净收益不足时可保留固定树或更短的链。 <!-- source-family:SF-2024-ARXIV-2406-17276 -->

例如共享 prefix 后有 a→b→d 与 a→c 两条候选，把输入行平铺为 `[a,b,c,d]` 时，逻辑深度是 `[1,2,2,3]`，不能按物理行号生成 position。除共同 prefix 外，d 行只可读 a、b、d，不能读兄弟 c；c 行只可读 a、c。候选 token 的概率还要取其父前缀对应的对齐 logits 行，而不是拿“输入 x 后的 logits”验证 x 自己。最终若提交 a、b、d，cache compact 必须保这条路径及其逻辑位置，而非简单保物理前三行。这正是 ancestry、position、概率行与 commit plan 必须一起编译的原因。

在 GPU 上逐层扩展候选树、动态裁枝并回滚 KV，控制流灵活且容易根据 acceptance 调整；专用加速器若要求静态 shape、规则 batch 和预先规划的 memory layout，同一算法会被 host orchestration、动态分支与不可表达的回滚吞掉。此时不能取消 target verification，而应把候选树编译成静态批结构，并显式分开 provisional candidates、verification result、accepted prefix 与 KV commit frontier：

```text
dynamic candidate tree
→ flatten with ancestor / position identity
→ static accelerator batch
→ target verification
→ ordered acceptance
→ atomic KV and output commit
```

Tree builder 仍只拥有 proposal；target verifier 拥有 acceptance，runtime 拥有 KV/output commit。静态化降低动态控制开销，却可能计算更多无效候选、限制树形自适应，并把 mask、position 与 rollback correctness 写进 execution plan；接受率低或静态批浪费较大时，普通 Decode 或较小固定 proposal 仍更稳健。`arXiv:2603.08088v1` 的 §3.1–§3.3 支持 branchable KV、tree flattening/mask/position 语义与 fused teacher 机制，§4.5 只定义 timing methodology，§5.1–§5.2 才构成所测 Ascend NPU 的实验边界；Limitations 之外不证明其他 draft/target、加速器或生产 SLO 获得相同收益。<!-- source-family:SF-2026-ARXIV-2603-08088 -->

KV state 也必须事务化处理。Runtime 可以先把候选 K/V 写入临时 slots，验证后只提交 accepted prefix；也可以写入预留 blocks，再回滚被拒绝的 suffix。无论实现如何，block table、cached length 和 streamed tokens 必须在同一 accepted boundary 上一致。

异长batch的speculative路径还须让矩形张量布局与每条逻辑prefix同时一致：padding、position/mask、draft/target cache推进、接受长度以及bonus token的物化必须绑定同一序列身份，不能只把张量变contiguous就称协议正确。[受限batch修复分析](https://arxiv.org/html/2510.22876v1)指出这些状态接口与TPS相互影响，但all-match索引/bonus伪代码未闭时不照录完整recipe；非spec batch也可有浮点mismatch，输出不同不能逐个都归给接受算法。分组收益依实际长度分布与受测GPU kernel布局，应同时验output alignment、分布条件和完整吞吐，不把greedy对齐当任意sampling lossless。padding/compaction、概率行、KV写入与全部验证付费；身份、索引或收益不合时，保单序列/较小同长batch及已验target路径，不由矩形batch更快跳过真正联合分布不变量。
<!-- source-family:SF-2025-ARXIV-2510-22876 -->

在单序列CPU执行中，正确的接受规则之外还有图与线程的生命周期成本。draft与target若每轮各自重建context、切线程池或复制候选KV，即使接受长度不变也可能没有净收益；[一个受限实现](https://arxiv.org/html/2610.28671v1)把两张静态图放进共同arena，按依赖顺序复用全部线程，并把尚未提交的KV写入预置scratchpad。只推进已接受prefix的写指针，下一轮覆盖或屏蔽其余slot，可以把物理搬运与逻辑回滚分开，但必须同时维持position、可见mask和模型各自状态身份。该CPU设计不是GPU多租户paging的普遍替代，固定arena也支付容量与并发隔离代价；源论文的单NUMA/AVX2实验和有限KL检查不证明所有sampling、浮点路径或memory安全。模型形状不静态、隔离不足或线程争用抵消收益时，保留普通context与严格重算，并把图切换、draft、verify和rollback一起计时。<!-- source-family:SF-2026-ARXIV-2610-28671 -->

## 拒绝之后：从 KV 截断到跨状态原子提交

前面的执行计划可以多算，却不能多提交。先看按 token 追加的 KV 如何裁掉 suffix，再看将历史压进矩阵的 recurrent state 为什么需要另一种恢复办法；所有模型状态与可见输出必须描述同一条已接受历史。

沿用[首步拒绝 `a`、补出 `b` 的例子](#exact-acceptance-机制)。若验证时把已提交但尚待输入的末词和候选 `a` 一起送入 target，前一行写下的 K/V 留在历史里，后一行写下的 K/V 及据此计算的后续分布都不能交给 `b`。此刻输出可以提交 `b`，但要到下一轮输入 `b` 才有它的 K/V。若两行落在同一页，缩短有效长度也不能整页归还；已有读写结束后，才可把作废的槽位交给下一次写入。

### Hybrid Recurrent State 不能只移动 KV Pointer 回滚

纯 Attention runtime 的 speculative branch 通常把候选 K/V 写入临时 slots；拒绝 suffix 后，移动
`cached length`、回收对应 blocks，再提交 accepted prefix。这种做法成立，是因为 KV Cache 是按 token
追加、可以按位置截断的 exact state。Hybrid attention/recurrent model 还包含另一类状态：例如 gated
linear recurrence 已把整段 suffix 压入一个 lossy matrix state。它不是 token 列表，推进到候选末端后无法
靠缩短一个 pointer 恢复到任意 accepted boundary。

用简化的矩阵递归 `S_t=a_t S_{t−1}+u_t v_tᵀ` 看这个区别：一个候选已把旧矩阵整体缩放并加上新项，删去 token ID 不会撤销这些数值。即使某次 `a_t≠0` 时可形式求逆，`a_t=0`、量化与舍入也让通用精确逆不成立，兄弟分支更不能共享一份被原地覆盖的 S。这里的标量 gate 只是解释状态覆盖的简化例子，不是所有 hybrid 层的实际更新式。

将多步更新展开则能看到另一条路：`S_n=(∏_{j=1}^n a_j)S_0+Σ_{i=1}^n(∏_{j=i+1}^n a_j)u_i v_iᵀ`。与其为每个节点物化完整矩阵，可以保留能描述路径作用的因子，在接受边界已知后重建；更一般的 gated/delta 更新要使用各自的组合代数与依赖求解，而不能直接套这条标量式。它解释了下面 snapshot、延迟重算和 compact-update 三种方案为何支付不同的内存与计算成本。

最直接的旧方案是为 tree 中每个候选节点保存完整 recurrent-state snapshot。它正确、易审计，在 tree 很小或
state 很小时仍合理；但 snapshot 数量随候选节点增长，兄弟分支也不能像 KV blocks 那样自然共享。另一条分支
是延迟 recurrent update，等 target 确认后再串行重算 accepted tokens；它节省临时状态，却会重新引入本来想
消除的串行路径。

当回退状态大到无法为整棵候选树常驻片上时，还可以按两类模型的搬运机会分别选策略：逐token起草须反复载入权重，保存草稿状态的搬运可能被这段时间遮住；目标侧一次载权验证多个token，则可保留较轻的中间激活和重建锚点，在真实接受边界确定后恢复状态，避免搬运每个完整快照。树验证也不能直接套用Attention mask：对逐项递推的状态，按父依赖以广度优先次序计算同一tile，只保留尚有后继要消费的父状态，消费完再释放FIFO项；线性层可向多token广播权重块，状态递推仍遵守节点因果顺序。这里改变的是状态生存期和搬运—重算位置，不改变target的接受与提交责任。[受限FPGA对照](https://arxiv.org/html/2509.19873v1)只支持INT4 Mamba2、batch1及所测板卡；更长接受并非更高净吞吐，跨板带宽/频率和更多资源也不能唯一归因算法。快照、激活buffer、FIFO、重建、量化及全部draft/verify和搬运都付费；依赖、容量、数值或净费用不合时，保留完整snapshot、短chain或target-only，不由硬件调度签发任意采样无损与服务SLO。

<!-- source-family:SF-2025-ARXIV-2509-19873 -->

Tree-structured WY update 展示了一个中间设计：先把 branch-local gated updates 保持成可组合的 compact
representation，用 tree dependency 和 triangular solve 并行完成 target verification，只在 accepted path
确定后重建其 recurrent state：

```text
committed recurrent state
+ branch-local gated deltas over a draft tree
→ algebra-aware parallel verification
→ reconstruct accepted-path recurrent state
→ atomic commit with KV / output frontier
```

关键不是某个 kernel 名称，而是 **rollback protocol 必须理解 state algebra**。Verifier 仍是唯一 commit owner；
KV blocks、recurrent state、accepted length 与 streamed output 必须跨过同一个 frontier。否则 token 已被拒绝，
recurrent state 却可能已经吸收它，后续输出就从不可见的错误历史继续。

这条证据目前只覆盖论文给出的 Qwen3.5 hybrid variants、matched correctness points 和相应硬件/shape；作者报告的
收益主要出现在 recurrent-state memory pressure 占主导的区域，非 memory-bound 区域可能付出额外开销。更宽的
draft tree 也不自动等于更高 goodput，因为 verify shape、acceptance、batch interaction 与 state reconstruction
仍共同决定成本。小 tree、低并发或状态很小的系统继续使用 snapshot；短 chain 且 target verification 已是瓶颈时，
deferred update 也可能更简单。

混合循环层与MoE的target还会让verify长度改变每轮实际成本：GDN要推进并恢复循环state，多个候选又可能激活不同expert。可先按draft侧校准的接受概率和target延迟选长度，再只把额外一个候选跑到首层router，在expert执行前决定是否保留；[一条受限两阶段分支](https://arxiv.org/html/2611.04055v1#S3)用GPU条件图续跑选定前缀，而非把长度搬回CPU再dispatch。首层expert读数只是后层成本估计，不决定token真值，预跑额外token和多graph亦有成本。

提交仍须覆盖循环state、conv与KV：可保留块内紧凑因子，在接受边界重构各GDN层，而不为每个候选存完整state；被消费的旧anchor与已接受draft组成commit前缀，新发出的target token留作下轮anchor。因子、原state与workspace仍驻留，跨层并行只发生在state重构，不是整个targetforward。理论等价要求causal prefix不受截掉suffix影响，受capacity限制的MoE或不同浮点运算顺序均需另验；局部质量非劣不能冒充逐token或bit-exact。

已接受的紧凑因子还可暂存为 pending buffer，等下一轮 verification kernel 加载 state tile 时先按原递归应用，再从推进后的 state 验证新草稿；这避免独立 state-update kernel 的额外 HBM 往返，而不是等下一轮才决定哪些 token 被接受。此时 logical commit frontier 由基态及已接受的 pending 因子共同表示，不能只凭物理 state tensor 判断当前提交位置。[SpecLA 的受限融合](https://arxiv.org/html/2607.16673v1#S5.SS2)支持单 H100、GDN-1.3B 的这条实现分支，不证明任意 hybrid 或随机服务等价；pending 因子驻留、选择和恢复仍计费，数值或净收益未闭时保留立即物化的 commit 或原串行路径。<!-- source-family:SF-2026-ARXIV-2607-16673 -->

依draft内容或router读数选择长度时，还必须核采样规则。若每个已固定proposal按target对该token的概率接受，拒绝后从排除它的target重归一采样，且length在随机draw前确定，可在原理论条件下逐位置保持target分布；一般draft分布的p/q接受则只在按原q采proposal的平均意义上成立，提前挑选哪些proposal送验可能破坏条件。因而greedy、这类point-mass采样和一般speculative sampling不能互换保证。校准、draft/target、图与state制备及完整质量/运行回归均计费；规则、state或净收益不合时，保固定长度、原验收核或target-only，不以较高接受率和微kernel速度批准无损或生产SLO。<!-- source-family:SF-2026-ARXIV-2611-04055 -->

## 跨轮重叠与云边协作：工作可以提前，提交不能提前

状态恢复明确后，才有资格让下一轮 draft、另一进程或网络消息先行。重叠隐藏的是等待，不会赋予旧 prefix 下的候选新的提交权；每种方案都需要说明预测错、消息迟到和拒绝之后如何回到唯一的 committed frontier。

异步不必先为每种可能的后继前缀铺好草稿。当前已提交前缀确定时，target 可以提前算首候选的分布；首候选若被拒绝，换入更正 token，并丢弃剩余草稿、跳过后续整块验证。另一侧则可在验证整块时暂按「本块全接受」继续起草；只有全接受才把延长段留作下一轮待验候选，否则作废。[PEARL 的受限对照](https://arxiv.org/html/2408.11850v1#S3)消融显示，去掉任一步都会影响受测任务的加速。按机制推断，首位拒绝较多时提前筛除更有机会省下整块验证，而整块常被接受时续起草更可能复用；消融没有按接受率独立验证这两条关系。提前计算不等于提前提交，也不保证已启动的草稿计算可立即取消。双模型驻留、同步和作废的工作都计费；请求短、续接命中不足或没有可重叠的资源时，普通 draft–verify 或仅用 target 仍合理。<!-- source-family:SF-2024-ARXIV-2408-11850 -->

这里作废的是提交资格及对应错误 prefix 的 KV，不意味着已经计算的辅助 hidden feature 永远不能作为下一轮 proposal 的条件；这种跨轮复用仍须从更正后的 prefix 生成并重新验证，不能把辅助 feature 冒充正确前缀的 target KV。它用额外特征对齐、有限生命周期与 reset 管理换取较好的下一轮草稿；当失效状态难以隔离或收益不足时，丢弃并重算仍是更简单可靠的路径。

把下一轮 draft 与当前 verify 重叠后，还要区分检索 proposal、target-verified guidance 与 committed chain。目标侧可以对检索候选做验证，用更正后的前缀刷新下一轮 draft 的条件；但“来自 target”或使用 causal mask 本身不证明整条 guidance 已符合 greedy 路径。只有在同一更正路径上已逐位置验证的 guidance 才能延伸提交；随机解码发生拒绝时，residual sampling 的 replacement 可能不同于预计算路径，后续 guidance 必须失效，不能绕过重新验证。[受限双侧检索方案](https://arxiv.org/html/2601.05524v1)支持这种状态与权限分层，但其 EM accuracy 不是 token-law 证明，本文不继承全局 lossless 宣称。检索、跨模型同步与状态刷新都增加成本；没有同路径验证依据、过期草稿难以隔离或 overlap 收益不足时，普通 rollback、短 draft 和 target-only 仍是合理回退。<!-- source-family:SF-2026-ARXIV-2601-05524 -->

跨轮重叠时，复用对象也可以从一条延伸链扩到按祖先与路径保留的候选树。[CARD 的受限设计](https://arxiv.org/html/2508.04462v1#S3)让 target 每次只验证排序选出的一条路径，不为整棵树背书；验证反馈更新可用前缀，并修正或丢弃不再匹配的分支。在此类 runtime 中，候选应绑定所依赖的前缀与分支，过期回复不能推进提交。保留更多分支会增加草拟、驻留、通信和作废开销，论文台架也观察到命中率上升而吞吐下降的配置。该结果不证明任意路径选择均保持随机采样分布；收不到匹配的验证反馈或没有净收益时，退回同步核验或 target-only。<!-- source-family:SF-2025-ARXIV-2508-04462 -->

被target计算过的概率行，也不一定是下一轮可直接采样的target分布：其身份是完整prefix，不是最后一个token相同即可复用。若本轮额外提交了continuation，下一轮所需行必须正好条件于这个新prefix；旧地址的行最多辅助挑proposal。仅评分候选树、沿一条path接受、发出一个continuation且对所选tree条件exact的类别内，保住下一轮root行意味着比完整遍历少接受了token；[这一受限分析](https://arxiv.org/html/2610.29210v1)不是任意verifier或任意跨轮调度的普遍不可能定理。另算当前root行、先抽首token再分配树预算可改变接受效率，却增加target pass和调度成本；双GPU、batch1下能被draft遮住的成本不自动迁移到单卡或高并发。状态地址、未来随机性隔离或重叠费用不能核实，仍保普通树构造与target-only，不以旧row来自target就跳过当前prefix验证。<!-- source-family:SF-2026-ARXIV-2610-29210 -->

被 verifier 拒绝的 hidden state 也并非必然无用：它可以作为下一轮只读 proposal state，减少 drafter 重算，但不得越过 target commit frontier。reuse drift、ancestry/bookkeeping 不完整或额外状态抵消收益时，应丢弃临时状态并恢复普通 drafting。<!-- source-family:SF-2026-ARXIV-2609-14717 -->

另一条重叠分支预先计算多个可能验证结果对应的下一轮 draft：cache key 不是只有接受长度，还包含拒绝后 sampled bonus token；真实结果到达后仅选命中分支，否则执行 backup drafting。Verifier 仍按普通 acceptance/residual 规则提交，且不必把整个 draft cache 交给 target 验证。[Saguaro 的受限机制](https://arxiv.org/html/2603.03251v1#S4)还揭示 acceptance 与 cache hit 不是同一目标：压低 cached top-token 的 draft 概率会让 residual 更易命中缓存，却可能降低 draft 接受率。若改变 proposal 分布 q，就必须以相同 q 计算 acceptance 与 correction，不能一边用偏置 draft，一边沿用旧 residual 来声称 target-law 不变。

batch 越大，至少一请求 cache miss 导致整批等待的机会越高；低延迟但低质量的 backup 因而可能胜过高质量 just-in-time draft。这个转折依赖 batch barrier、命中率与两种 draft 的实际成本，不是随机 backup 普遍最优。它还要支付额外 draft device、分支 mask、fragmented KV 整理和每轮通信；作者配置用 target TP4 H100 加独立一张 H100，计时排除 Prefill，不能把 decode 改善当成同 GPU 预算的全请求或生产 SLO 保证。命中率低、分支太贵或吞吐已 compute-bound 时，同步 draft–verify 或 target-only 路径仍成立。<!-- source-family:SF-2026-ARXIV-2603-03251 -->

进一步并行化时，下一轮 draft 通常依赖本轮 verifier 的接受长度与 bonus token；若提前猜测这两个结果，猜错就必须退回串行路径，batch 越大越容易有请求触发回退。一条条件性替代方案是把昂贵的 draft backbone 与轻量 token correction head 分开：验证尚未结束时，backbone 对每个可能的接受边界预计算互不污染的 proposal 表示；verifier 给出真实接受前缀与 bonus 后，只选择对应分支并运行短 head。target 始终拥有 token/KV 的最终提交权，这消除了**猜错验证结果导致的 backbone 串行回退**，但不消除 head、同步屏障与分支预计算的成本。分支数、显存和 draft GPU 预算可能抵消收益；backbone 赶不上 verification、batch 小或旧 drafter 已足够便宜时，顺序 draft–verify 仍更简单。DPara 的作者证据限于 Qwen3-8B/14B、所列数学/代码/聊天任务及 H800/GB200/A10 配置，不能外推为任意采样、并发与 SLO 的普遍加速。<!-- source-family:SF-2026-ARXIV-2609-27396 -->

### Asynchronous Drafting 需要有界 Staleness 与可取消 Proposal

同步 drafter 让状态最清楚；target 与 drafter 速度失配时，异步生成可隐藏等待，但 proposal 必须绑定 prefix/version、允许取消，并在 commit 前重新验证。收益是提高 overlap，代价是浪费 draft、队列状态和 stale proposal；低并发或 acceptance 低时同步路径更稳。<!-- source-family:SF-2026-ARXIV-2605-20022 --> exact-v1 §3–5 只证明其 flexible async 设计，§6 不保证所有 workload 的尾延迟收益。

当 drafter 与 verifier 为了独立扩缩容、异构并行或 failure isolation 被拆成不同进程，原本同进程隐含的
committed prefix、future branch 和 rollback state 必须升级成协议。Verifier 应是唯一 commit/client-stream owner，
Drafter 只能发布带 base-version 的 provisional buffer：

```text
verifier committed length / epoch
→ drafter builds versioned future-token buffer
→ verifier accepts only matching buffer
→ commit accepted prefix or fall back to one-token verify
→ close / cancel / retry idempotently
```

One-round-ahead enumeration 可以移除 per-token host reconciliation，却增加 speculative compute、buffer memory、
fanout、staleness、late message 与 liveness state。Colocated path 在单机和低隔离需求下更简单；response-based
协调在吞吐压力低、协议可读性优先时仍可用。SGLang issue #27462 只证明 current roadmap 的 ownership 与
fallback design，尚未完成的 checklist、无 benchmark/SLO 和持续修订意味着它不是事件日实现或 production guarantee。

设备分离后，还可以只放松draft对verification反馈的等待，而不取消依赖。[一条受限rollout执行分支](https://arxiv.org/html/2511.16193v1#S4)在大active batch阶段按profile选择draft/verifier的设备份额与初始窗口，让draft在有界前瞻内和verify重叠；误猜会废弃更多未来工作，因此窗口不是越大越好。批次逐渐缩小时，控制器主要调整低接受请求的窗口，必要时恢复coupled执行，而不反复迁移整份设备放置；相同batch中的不同窗口仍要由真实graph/kernel共同消费。

这是一份资源与等待策略，不是新的概率接受规则。原稿另提出在空闲worker增加多种drafter及对应verifier，但未完整闭合多路随机结果的合并、残余校正和共同commit；该保真子主张暂缓，不由temp1计时或各路“已验证”自动放行。Profile稳定性/吞吐近似、额外target驻留、host上的draft副本、graph预热、丢弃工作与KV迁移/重算均计费；仅抽checkpoint的step均值与单step消融不等完整同质量闭环训练。窗口、验证合同或净费用不稳时，保原coupled SD/单一路drafter或target-only与已提交prefix，不由提前执行、闲置GPU或平均速比批准lossless BoN、全域最优和训练/服务SLO。<!-- source-family:SF-2025-ARXIV-2511-16193 -->

跨到边云后，提交协议还必须与概率数据的搬移一致。完整词表分布每轮往返最直接，却会在受限带宽下抵消投机收益；一条分支仅上行已抽候选的 proposal 概率，让云端验证，拒绝时才下发 target 分布，由边端保存同一前缀下的完整 proposal 分布并执行正部残余校正。理想完整概率下，移动校正位置不必改变原采样规则；但若为省带宽只传 target 的 Top-K，便须另证尾部与残余恢复，不能由“保留大部分质量”继承 exactness。[受限 PicoSpec 对照](https://arxiv.org/html/2603.19133v1)没有补齐这条压缩保证，也未统一接受长度与 bonus、吞吐与逐 token 延迟的口径，不认证 WAN 延迟免疫或最差不退步。下一批在旧批未确认时提前计算，仍是可取消的 proposal；拒绝后完整回退，额外计算、概率存储、网络与两侧 prefill 均计费。带宽、状态身份、尾部修正或净收益不能验收时，保留完整概率、短 draft、同步验证或 cloud AR。<!-- source-family:SF-2026-ARXIV-2603-19133 -->

### Edge / Cloud 分离：Draft 复用把 Verify Depth 变成网络控制问题

<!-- semantic-body-binding:SF-PIPESD-AN-EFFICIENT-CLOUD-EDGE-COLLABORATIVE-PIPELINE-INFERENCE-FRAMEWOR:start -->
Edge drafter 与 cloud target 若严格串行，会把网络 RTT 加到每个 verify cycle。Pipeline 可以让下一段 draft 与上一段 cloud verification 重叠，但每个 proposal 必须携带 prefix/target revision、sequence number 和 rollback frontier，网络乱序或拒绝时只提交连续已验证前缀。收益是隐藏 RTT，代价是 speculative state、带宽浪费和断连恢复；网络稳定、设备足够或隐私不允许上传时，本地 target/普通 speculative 仍更简单。作者结果只属于其 edge/cloud 拓扑与 workload。
<!-- semantic-body-binding:SF-PIPESD-AN-EFFICIENT-CLOUD-EDGE-COLLABORATIVE-PIPELINE-INFERENCE-FRAMEWOR:end -->

当 drafter 位于 edge、target 位于 cloud，独立小模型方案仍然最直接：target 稳定、网络良好且 edge
容量足够时，它拥有清晰的 artifact identity。困难出现在 target 持续 fine-tune，而 edge 不能随每个版本
同步新 draft；此时可以冻结一份与 target family 共享的 anchor，让 drafter 跨多个受约束 target revisions
复用，再由在线 controller 选择本轮提出多少 tokens：

```text
target-family compatibility
+ observed prefix acceptance
+ edge draft latency
+ uplink/downlink condition
+ cloud verification profile
→ verify depth K or direct-cloud fallback
```

这里 `K` 不再只是 model confidence 的函数。提得太少，无法摊薄 network round trip；提得太多，低存活
suffix 会占用带宽和 target batch，并在 mismatch 后产生 rollback traffic。Controller 因而拥有一份随 channel、
acceptance 与 cloud load 变化的 policy state；需要 calibration version、hysteresis、safe fallback 与 per-request
KV commit boundary。Tokenizer、architecture 或 target behavior 越过 anchor 的兼容域时，继续复用旧 draft
不是 graceful degradation，而是 artifact mismatch。

FlexSpec 在受限 edge/cloud 设备、模型与部分模拟网络条件下展示了这条设计分支，但没有覆盖真实蜂窝 tail、
multi-tenant cloud 或任意 target drift。正文吸收的是“artifact reuse + network-aware verify control”的机制，
不是其作者 speedup。低 acceptance、低带宽或 target 跨 family 变化时，直接 cloud decoding；target 稳定且
同机时，经典 speculative decoding 仍更简单。

窗口controller也可先在受限模拟器中为接受率、排队、draft/verify计算和链路状态生成标签，再学一份离散窗口/同机模式映射，以平滑、限幅和hysteresis抑制抖动。[DSD的受限分支](https://arxiv.org/html/2511.21669v1#S4)把在线选窗和离线profile/训练分开，但模拟器拟合局部请求的误差不能认证分布式队列、collective与kernel外开销，fused模式也不等target-only。训练标签、profiling硬件、网络与服务人口须随controller版本保存，另验真实SLO与原target-law，不能从acceptance轨迹或输出相似推精确随机采样。模拟中的局部吞吐/TPOT改善仍有heuristic反例；离线搜索训练、预测、更多草稿/传输和全部回退均计费。状态漂移、预测或净预算不合时，保固定短窗、原heuristic/直接target，不把一项平均模拟倍速当部署保证。<!-- source-family:SF-2025-ARXIV-2511-21669 -->

### 云边 Speculation 把网络消息纳入 Exact Verification

draft 位于边缘、target 位于云端时，经典 acceptance 之外还多了一条非对称通信路径。常见接受路径可以只上传 acceptance-sufficient 信息；拒绝时再由下行逐级补充 correction，只有 total-variation certificate 证明有限 top-k 足以恢复 residual distribution 时才允许提交，否则升级到更完整表示。调度器只在 confirmed-prefix frontier 上跨请求流水，不执行依赖尚未确认前缀的同请求 runahead。收益是隐藏受限上行链路，代价是证书计算、多轮纠正和复杂恢复；网络稳定或同机验证时经典协议更简单。`arXiv:2608.04974v1` 的 2.82–28.03× 仅属于三组模型 pair、两类 workload 和三个网络 profile。<!-- source-family:SF-2026-ARXIV-2608-04974 -->

### Edge–Cloud Draft Length 是通信条件下的 Optimal Stopping

在本地 draft、云端 target 的路径中，固定候选长度容易实现，但网络 RTT/带宽、acceptance 与本地 compute 会共同改变“再生成一个 draft token”是否值得。Controller 可在每步比较预期接受收益与新增本地计算/上行/等待成本，选择发送或继续。

在线停止减少部分通信空洞，却依赖网络和 acceptance 估计，误差会造成过长 draft 或频繁小请求。网络稳定、估计器未校准或高 tail-risk 时，固定短 draft 是更可预测的 fallback；评估必须绑定设备、链路、模型、长度与 SLO。

<!-- source-family:SF-2026-ARXIV-2606-20591 -->

### Device–Edge Offload 是受约束的 Proposal Placement

固定在设备端生成相同长度的 draft，适合网络和电量稳定的场景；移动环境中，每个 token 的 entropy、剩余 energy/latency debt 与链路状态都会改变继续本地生成是否值得。Controller 可以据此在线决定继续 draft 或发送到 edge target，但该 action 只改变 proposal placement，不能越过 target verifier 的唯一 commit boundary。

在线控制以额外估计器、网络观测和策略抖动换取资源适应性；模拟中的平均收益不能代表真实无线尾延迟。估计失准、链路剧烈变化或安全预算不足时，应回退固定短 draft、直接 target inference 或保守 offload。exact-v1 证据只覆盖其模拟拓扑、draft/target pair 与资源 envelope。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-10124 -->

## Agent 与 Rollout：同一提交原则遇到新的状态边界

对 Agent，下一段可能从自然语言切到 schema 或外部调用；对 RL rollout，target revision 又可能持续更新。二者可以复用前面的 proposal、预算和验证机制，但生成 token 的提交与工具 effect、训练样本资格不是同一份权限。

### Agent Workflow 让 Proposal Budget 与 Residual State 都变成动态对象

经典 speculative decoding 假定 token stream 结构近似稳定，可以用统一 draft budget 提出连续候选。Agent workload 会在 reasoning、tool schema、JSON/action 与 observation 等语义块之间切换；重复模式和可接受长度随阶段变化，固定 budget 容易在结构边界产生低接受率，也会让一批异质 Agent 请求互相拖累。

一种演进分支是由 Agent runtime 暴露非权限性的 block hint，serving scheduler 仍拥有 proposal budget：

```text
workflow phase / semantic block hint
→ isolate drafting context by block
→ allocate draft budget from observed redundancy
→ target verifies under the original sampling contract
→ commit accepted tokens or rollback temporary state
```

hint 只改变 proposal policy，不能改变 target authority；缺少显式 metadata 时应退化到普通 speculation。它用 Agent–serving interface、per-block statistics 与更多调度状态换取潜在接受率，结构少、batch 小或 workload 漂移大时，统一 drafter 仍更简单。

对工具调用文本，block hint 还可以细化成 **schema 状态决定 draft 来源**。有限状态机区分 tool name、parameter name、parameter value 与普通文本：前两类从已知 schema 提出结构候选，开放值则利用 token recycling 和历史成功调用的 hidden-state/suffix 检索。这样将结构冗余与内容复用分开，所有分支仍由原 target 验证，并没有把 target 约束成只会生成 schema 中的候选。Schema 合法、历史调用成功也不等于当前业务或权限合法；这一层只改变 token proposal，不能越过第 78 章的工具执行授权。<!-- source-family:SF-2026-ARXIV-2604-13519 -->

状态解析、schema revision 和历史检索增加维护、隐私与检索成本，开放值与结构边界判断错误还可能压低接受率；格式不稳定、复用弱或大 batch 下应回退统一 drafter/普通 target 生成。作者 Qwen/Llama、API-Bank/ToolAlpaca/BFCLv2/ToolBench 的 batch-1 实验支持这个条件分支，不证明高并发 SLO 或任意精度下分布完全相同；训练型 drafter 的准备成本也不能从单请求加速中消失。下一层的 read-only tool speculation 则真正提前发起外部调用，它另有 effect frontier，不能与本节的 token 草稿混为一件事。

历史调用还可以不经参数训练而在线更新：target确认完整call后，将它连同当前query键写回有界draftstore，不因本次草稿只接受了短prefix就放弃更新；生成被确认不等工具已成功，store只拥有下一次proposal。[SpecMem的受限对照](https://arxiv.org/html/2610.31840v1)中，跨session新调用持续到达时，在线写回解释了主要接受量收益，按用户分区与淘汰分别提供隔离和容量界，而非额外准确率；warmup已覆盖全部任务时，冻结store仍可合理。私有store之外若回退population-seeded共享候选，必须另核其来源和访问资格，不能把按用户keying写成所有fallback都保密。外部执行仍服从下一节的effect frontier，检索相似度或幂等性都不批准错误对象上的动作。Embedding、写回/淘汰、canonicalization与验证均计费，canonical-call前缀接受代理也不是部署采样接受率或完整Agent吞吐；证据只覆盖模拟重复/到达流及一次生成后重放的轨迹。来源、更新资格或净收益不合时，保留隔离的schema草稿、冻结store或target-only，不由历史相似和较长接受量替代实际验证、权限及完整费用验收。
<!-- source-family:SF-2026-ARXIV-2610-31840 -->

### 从 Token Draft 到 Read-only Tool Speculation

Token-level speculative decoding 只提前产生候选 token，外部工具仍在完整 action 生成后启动。对长 reasoning
与慢 read tool 的 Agent turn，可以增加一层 action speculation：main stream 产生首 token 后复用同一 prefix
KV fork 当前模型，以 forced tool-call prefix 探测下一 action；只有 probe confidence 达到门限才并发执行被
manifest 标为 read-only 的工具。Main stream 完成后，最终 tool name 与 canonical arguments 完全匹配，
precomputed observation 才能进入会话；不匹配则丢弃结果并走 serial fallback。被拒 probe 的已验证 token
prefix 可以继续作为普通 speculative draft，但仍由 target verification 决定提交。

这里存在两个不同 frontier：tool execution 可以提前，conversation/effect commit 不能交给 probe。Exact
action match 只保护会话采用哪个结果，不会撤销已经消耗的查询、quota、隐私暴露或远端可见副作用，也不能让
非确定网络结果与稍后 serial call 相同。因此 write/non-idempotent tools 继续串行，除非另有 sandbox、
checkpoint、transaction 或 compensation。收益只在剩余 decode/tool latency 覆盖 probe overhead、tool
schema 稳定、prefix cache/logprobs 可用且 serving 有 spare capacity 时成立；短工具、no-think、格式漂移或
heavy batching 下，serial execution 更合理。

Proposal artifact 也不一定是独立小模型。目标 Agent 可以在 partial trajectory 上切换到受限 speculator mode，
复用 prefix KV，并用自身 rollout 产生下一次 tool call 的训练目标。这减少 draft/target 行为漂移，却让
speculator quality 与 Agent policy revision 更紧密耦合。无论预测命中率多高，它仍只拥有 proposal 权限：
canonical Agent 输出匹配后才能提交副作用；不可逆工具最多预取输入，或在隔离且可丢弃的事务里执行。

Proposal artifact 还可以来自同一 RL prompt 的历史 rollout，而不再训练一个小 drafter。[受限的复用分支](https://arxiv.org/html/2601.09083v1)把历史 response 的 substring 组织成计数树，用当前 suffix 匹配后提出频繁 continuation；没有可用匹配时继续普通 decode。历史文本只提出 token，不拥有 learner trajectory：仍由当前 policy 验证后决定实际接受的轨迹，不能把旧 rollout 直接当作当前 on-policy sample。同一 group 正在生成的文本可以更新候选树；空闲时为未来 prompt 做 runahead 也可以补充草稿，但这些预生成轨迹本身丢弃，不成为训练 target。<!-- source-family:SF-2026-ARXIV-2601-09083 -->

这用检索、树维护与缓存容量换 draft-model 训练和执行成本，也新增 prompt/policy identity、历史文本泄露与过时草稿问题。受测实现支持局部 rollout 加速，未完整披露随机采样下的 rejection/residual 验证细节，不能据此认证 target distribution；runahead 的接受率模拟也不是端到端训练收益。验收需分别记录 rollout、完整 step、被丢弃工作与缓存开销；复用弱、内存紧或验证语义不清时，回退普通当前-policy decode 或已验证的 drafter。

持续更新的RL policy还可把当前权重的量化副本用作drafter，而非依赖固定小模型或历史文本。每次更新后刷新副本，能降低草稿与policy的版本失配，却增加量化、权重和状态费用；高接受率仍不自动省时间。同步rollout开始时active batch大，verification可能受算力限制，待短轨迹结束、batch收缩进入tail后才有闲置算力承接验证。因此可按模型—硬件实测校准的成本模型决定何时从AR转入speculation，再以此前step的接受效率和patience调整草稿长度；target仍独占采样与commit，预算器不改训练样本的分布契约。

[精确v1的受限消融](https://arxiv.org/html/2606.18967v1#S5)中，always-on量化self-SD在某模型反而慢，说明refresh与运行区间必须联合验收；不能将接受率或仅rollout耗时当完整训练收益。模型/硬件profile、量化准备、全部rollout与learner步骤均计费；本轮开启后保持的规则还依赖active batch单调收缩，不直接适用持续补入请求的serving。异步rollout、多节点或负载/量化质量失配时需重校准或回到当前policy的普通AR，而非由数学任务结果授生产SLO或任意平台无损保证。<!-- source-family:SF-2026-ARXIV-2606-18967 -->

多候选验证还暴露另一个边界：一次拒绝后用于 correction 的 residual distribution 不能沿用已被候选集合消耗的概率质量。Residual shaping 可以重新分配剩余质量并在证明条件下保持 target distribution，但增加 shaping loss、numerical path、candidate interaction 与验证成本。它与 workflow-aware drafting 是正交分支：前者修正拒绝后的采样语义，后者改善候选生成；两者都必须以 empirical distribution test 验证 exactness，不能用吞吐提升代替分布契约。

## 允许改变分布之后：质量仲裁不是透明加速

到这里，经典路径始终把原 target 的条件分布视为权威。接下来的分支主动改变 verifier、接受规则或提交依据，以换取新的质量—成本工作点；它们可以有价值，但要分别定义新 target 或效用目标，不能仅凭更长 accepted prefix 继承前面的 exactness 证明。

### Routed Slim Verifier 只接管中等成本分支

两级 draft/full verification 也不是唯一 ownership 结构。当中等置信候选很多时，把所有 rejection
直接升级到完整 target 会浪费算力；可以在两者之间插入共享 embedding/output head 的 routed slim
verifier：drafter 提案后，中间层分别选择接受、局部重写或升级到 full verifier，最早重写位置拥有
rollback boundary，其后的 speculative suffix 全部失效。控制流由 binary fallback 演进为：

```text
draft proposal
→ intermediate verifier: accept / rewrite / escalate
→ full verifier for unresolved suffix
→ commit one verified prefix / rollback the rest
```

层级越深不代表越快。每一层都新增 model/KV state、threshold calibration、offline mask search、batch
fragmentation 与 rollback coordination；更多层在作者受限实验中反而可能因 routing cost 变慢。传统两级
方案在 drafter acceptance 已高、输出短或 backend 无法高效承载 routed submodel 时仍更简单。VIA-SD
只为其模型、任务与 threshold contract 提供实验性证据，不证明生产多租户与 tail SLO。

若draft与中间验证来自同一已训练early-exit backbone，还可以把中间层通过的token跨轮留在暂定缓冲区，累积到一定token数后才调用完整target，而不是每轮都核或只数轮次。此时至少有draft候选、中间暂准与target提交三条边界：中间拒绝要裁剪对应KV和hidden，完整target拒绝则使其后整段暂定状态失效，不能因共享权重就让浅层状态越过最终提交线。[HiSpec首版的受限机制](https://arxiv.org/html/2510.01336v1#S3)支持这份状态与窗口分责，但算法只写TopPredictions membership，未给随机接受比和residual校正，不能据此宣称任意采样严格同分布或原checkpoint无损。窗口拉长可摊薄完整验证，却放大错误长尾的flush/重算，层位和窗口须在同一EE模型与负载上测；EE训练、buffer及两级核验均付费，受测任务也有持平或落后于单层方案的切片。兼容性、回滚或净收益不合时，保留普通两级draft–target验证或target-only，不把更多暂准token当作交付吞吐。

<!-- source-family:SF-2025-ARXIV-2510-01336 -->

### 当 Draft 可能优于 Target，系统进入效用仲裁分支

经典 speculative decoding 的正确性前提是 target 拥有最终分布，draft 只是 proposal，因此 rejection sampling 必须保持 target exactness。若某些输入上 draft 本身质量更高，选择 draft 输出就不再是 exact acceleration，而是新的 model-routing 决策；仲裁器必须显式拥有 utility、风险和成本契约，并与 lossless verification 分开。收益是可能避免“更大 target 覆盖更好 draft”，代价是失去单一分布保证、需要独立校准和回滚。要求保持原 target law 时，应使用已验证的 exact 路径，例如经典接受/残余校正、前述 target 自采后匹配候选，或直接 target-only；它们都不能由效用仲裁替代，逐轨迹重放则还须满足前述数值与 RNG 条件。当前证据只支持特定评测中的相对质量现象，不证明 draft 普遍优于 target。

<!-- source-family:SF-2026-ARXIV-2605-24793 -->

按效用仲裁 reasoning step 时，问题还可从“草稿分数够不够高”改成“重生是否值得”。令同一 prefix 下草稿与目标续写的固定 PRM 分数分别为 s_d、s_t，按 delta=s_t-s_d 的正收益分配有限目标调用，比统一拒绝低分草稿更贴近增量收益；两模型可能犯同样错误，低草稿分数本身不保证重生能修复。但真实 delta 要先生成目标续写才能知道，[受限分差路由](https://arxiv.org/html/2512.05033v1#S3)用双模型/PRM配对训练轻量分类器，只预测 P(delta>0)。获益概率不保证与期望获益幅度同序，类下采样后的概率和跨任务阈值还须重新校准，不能直接继承按真实分差排序的 oracle 最优性。<!-- source-family:SF-2025-ARXIV-2512-05033 -->

该 oracle 的预算结论另假设本步选择不改变后步 PRM 分数；实际提交不同 reasoning step 会改变未来 prefix，因此局部得分和调用次数的界不是整条推理最优，也不是 target 分布保持。Rank correlation、固定数学题的 matched-accuracy 时延与最终正确率须分别检查，PRM一致不等真实推理正确。双模型造标、router训练/每步forward、被拒草稿与目标重生均计费，低并发专用GPU的收益不外推服务容量；代理、校准或质量失配时，保留target完整生成或经典严格验证，不由相对分数更好批准无损解码。

还可以先按词表元素重定义target，再对这份新分布做精确验证，而不在每个位置整份选择大模型或小模型：令d_v指定从base分布p移走哪些元素的质量，alpha=Σp_v d_v，再构造pi_v=p_v(1−d_v)+alpha q*_v，由小模型q*将移走的质量重新分配到整个词表。[受限knapsack-deferral分支](https://arxiv.org/html/2510.27017v1#S3)用loss阈值或排序近似选择d，同词表是前提；概率质量预算并非调用次数或墙钟，未知真实分布上的约束也不能由p插件或固定dual阈值自动认证。q*可兼作proposal，但ratio/residual验证保持的是pi，不是原p或完整大模型aligned分布；训练小proxy和双模型/KV、排序、全部draft/reject/correction与独立质量回归仍付费。更高接受率可能只是proposal更接近改过的target，受测Qwen工作点甚至比base AR更慢，故应同时验任务质量、新target身份与请求完成总费，不把任务适配叫安全保证。预算或质量失配时保原base/已验完整aligned模型及经典target-only或exact验证，不由免调大模型参数批准原分布无损或服务净速。
<!-- source-family:SF-2025-ARXIV-2510-27017 -->

即使每轮第一个token仍来自原LM head，也不能据此承诺额外span无损：同一hidden上的MTP可提出后续tokens，再由长度classifier及confidence门决定接纳多少，但未逐个target验证的bonus一旦提交，就改变下一轮prefix。[受限CLP分支](https://arxiv.org/html/2606.10935v1)因此应标为近似spanproposal，而非exact speculative decoding；最大类别概率不是整段正确率，只有退到零bonus的原AR或真正验证吻合的路径才保相应greedy轨迹。Classifier训练/校准人口、head与backbone、阈值和KV更新要共同绑定，少量prompt的TPS/低重复率不替独立任务质量；保守阈值也可能比原AR更慢。全部hidden/label制备、MTP与gate训练、额外参数/logits和质量回归均计费；误差、校准或净收益不合时，保零bonus原AR或已验draft-and-verify，不由native首token、轻classifier或zero-loss名称签发完整生成分布与生产加速。<!-- source-family:SF-2026-ARXIV-2606-10935 -->

安全效用仲裁还可复用target验证的内部状态，但必须分清读出位置：draft先提出segment，在同一因果forward中以候选末boundary的hidden读安全probe，再于评分prompt末读质量；风险失败进入回滚/反思与多候选选择，质量失败则可由target重生。[受限安全仲裁分支](https://arxiv.org/html/2606.19755v1#S3)改变了conditioning与选择law，不是逐token ratio保持原target分布。Probe阈值只给其训练人口下的模型判断，多个候选取最高head也不保证真实安全；回滚generation/KV更不能撤销已经交付或外部执行的effect。应绑定segment、两个读出位置/因果mask、标签/阈值、候选与重试状态，分别验未知攻击、良性过拒和任务退步；反思或更多触发不是安全正确的替代证据。标签/head训练、全部双模型forward、回滚/失败候选与独立安全回归均付费，良性快路和对抗慢路分账，不能由免独立guard调用签净SLO。Head、缓存恢复或质量失配时，工程系统可另接已验外部guard/人工审核、严格验证或停机，但须另行实现验收，不冒称论文已提供该fallback，也不让安全head取得工具effect权限。 <!-- source-family:SF-2026-ARXIV-2606-19755 -->

草稿与 target 分在端侧和边缘服务器时，verification 还会支付网络轮次与内部状态传输。一种协议一次上传候选 token 及 hidden states；另一种先传 token ID，让边缘定位严格 greedy mismatch，再请求必要位置的 hidden，代价是新增请求/响应轮次。前者带宽重，后者在大量 mismatch 或高 RTT 时未必省。[WISV 的有限链路与设备对照](https://arxiv.org/html/2604.17701v1)另用 draft/target hidden 与 CSI 预测是否值得修复，并允许接受非 target-argmax token，这已经是质量—资源仲裁，不继承经典 residual sampling 的 target-law 保持。任务 outcome 诱导的重要性标签也不是语义等价或安全标签，坏信道放松 critical 门只改变取舍，期望预算不等逐 episode 硬上限。头训练/标签、双向 headers、RTT、hidden上传、rollback 与两模型计算都计费；质量、校准或链路失配时，保留严格 verification、固定协议或 target-only，不把少字节与局部准确率认证为无损或服务 SLO。<!-- source-family:SF-2026-ARXIV-2604-17701 -->

端侧 proposal 也不一定只能运行一个完整小模型。若 target 已有可迁移的原生 MTP head，可将它放到设备上供给串行 chain 的深度，再让独立小模型用一次 pass 补分支宽度；server 回传 head 所需的 hidden、embedding 与有限 verifier KV，剪枝后仍保 ancestor-closed tree。这样转移的是 server 的 sequential-head work，不是取消草稿计算：设备增加 head 权重、状态与求值，链路增加双向传输，并暴露中间表示。分支 proxy 只决定保留哪些候选，不自动成为其采样概率。<!-- source-family:SF-2026-ARXIV-2610-21436 -->

[HyCo 的受限端云对照](https://arxiv.org/html/2610.21436v1)必须将 exact 与 epsilon 路径分开：前者由 target 在当前节点自采 token，命中 child 才继续，未命中仍提交该 target sample；后者按概率门槛放宽接受，已是有损仲裁。单手机、commercial LTE/5G 与单 server GPU 的 busy-time 节省不是并发容量、能耗或用户 SLO；长输入首包、手机额外时间及传输可抵消收益，翻译也有质量反退。head 迁移对照同时改变精度、词表保留与窗口，不能全归 placement。状态、tokenizer 或隐私边界无法核清、端侧预算不足时，保留 server head、普通 drafter 或 target-only，不把较少 server 时间当作免费部署。

还可以只把 target 的中段放在云端，而不是把最终读出也留在服务器。[一种固定切分](https://arxiv.org/html/2503.18989v1#S3.SS4)在端侧保存原模型前部与同一输出头，draft 用中间 adapter 把这两者接起来；真正验证时，浅层 hidden 上行、经云中段计算后深层 hidden 下行，再由端侧原输出头计算 target 并匹配候选。云回包仍是中间状态，不是可提交 token；草稿停止门也不等于验证门或保分布证明。这种拆法减少端侧模型重复，却新增两向状态流量、端侧读出和落空草稿的费用；链路、内存或验证规则不满足时，保已验的共置 target 或普通 draft，不由组网方式推隐私或无损。<!-- source-family:SF-2025-ARXIV-2503-18989 -->

### 声学草稿让验证分成两级仲裁

在带非自回归模态头的模型里，便宜的 proposal 也可能已经在输入编码时产生。语音识别的一个分支复用冻结 CTC encoder：先把逐帧 greedy 路径折叠为整句文本；只有所有 frame 的 entropy 都低于阈值，才直接提交该句。否则让 LLM 在同一因果前向里计算 draft 各 token 在 draft prefix 下的条件 likelihood，逐 token 均过门才接受；在首个失败点停止接受，并从已保留 prefix 续跑 AR。它无须另训独立 drafter，原模型与模态头仍需既有训练；这不是 target-law 不变的验证：输入 confidence 拥有一条绕过 target 的路径，likelihood 阈值也不同于 ratio acceptance 和 residual correction。低 entropy 不证明转写正确，若要求复现 target 的分布，就不能把这条仲裁路径当作 exact acceleration。

这条分支的合同是 ASR 误差与批量处理成本，而非复现 LLM 原输出；流畅的 target 输出也可能较不忠实于声学证据。两个门分别控制直接接受和较保守的 verify，校准必须覆盖当前语言、噪声与 utterance 长度。失败后仍要支付整句 verify 与余下 AR 的成本；verify/fallback 分别组 batch 时，还要结算 acoustic embeddings 的暂存和 CPU 搬运。单 H100/BF16、按音频长度排序的作者结果只支持该批量配置下的局部 Pareto 取舍：较低平均 WER 不保证每个语料都更准或更快，高吞吐配置也付出了 WER 代价，不能把 RTFx 提升读成无损或在线 SLO 认证。低接受率、在线单句延迟目标、没有合适 CTC 头或任务不是 ASR 时，普通 AR 或已有双遍转写仍是合理分支。<!-- source-family:SF-2026-ARXIV-2603-11243 -->

连续视频 block 也可以走质量仲裁，而不先假定存在离散 token 的精确 ratio acceptance：让小生成器提出一段 latent，经 decoder 转成可评分帧，再以外部质量代理决定保留还是由大生成器重生。第一段可强制使用 target 作为锚；后续采用帧级最差读数或均值，是不同的质量/接受率政策，不是恢复 target law 的概率校正。图像 reward 也没有直接观察全部时间一致性，较高接受率不能认证视频语义或完整感知质量。<!-- source-family:SF-2026-ARXIV-2604-17397 -->

这时提交边界还必须覆盖状态而不只覆盖帧：draft 与 target 各自读取哪份历史、候选 decoder state 何时复制、拒绝后恢复哪份快照，都要独立定义；不能把接受 latent 等同于跨模型 KV 可直接拷贝。[必要 block 对照](https://arxiv.org/html/2604.17397v1)只在特定 Self-Forcing/双 GPU 配置下支持有限质量—时间取舍，target cache 的实际更新接口仍不能由一句“commit”补齐。首段锚定后的随机接受已接近质量门结果，不能把另一条未锚定随机基线的退步全归给 reward；被拒 draft、VAE 解码、评分、状态复制和 target 重生均付费。状态更新不闭合、代理失准或净成本不足时，保留 target 完整生成、较短 block 和严格分布保持路径，不将局部代理比值写成无损加速。<!-- source-family:SF-2026-ARXIV-2604-17397 -->

分布改变还会改变完成一条回答需要走多远。令严格与放宽验证的平均完成长度为 `L_s`、`L_r`，每轮平均提交 token 数为 `g_s`、`g_r`，忽略尾轮取整时，验证轮次之比近似为 `R_r/R_s ≈ (L_r/L_s)(g_s/g_r)`。因此每轮多接受一些 token，若同时延长推理轨迹，未必减少完成原任务所需的轮次；即使轮次减少，verify shape 与已提交长度相关的费用也可能上升。该关系是近似成本记账，不是每个请求的随机比值恒等式。

评价这种分支应在同一组 prompt、停止条件与质量目标下，联合保存实际完成长度、未完成/截断人口、验证轮次和端到端时间，而不是为两种策略强行截成同一输出长度后只报 tokens/s。[受限验证对照](https://arxiv.org/html/2610.23818v1)显示长度膨胀可能抵消接受量收益，也存在更短或准确率保留的设置，不能据此宣布所有有损验证无效。增加重复运行、计时和任务验收有成本；要求保持原 target law 时继续采用 exact verification，允许分布变化的应用则另行验收这份质量—完成时间取舍。<!-- source-family:SF-2026-ARXIV-2610-23818 -->

一条明确支付分布偏差的分支，是保留 ratio acceptance，同时接受 target nucleus 内原本会被拒绝的 proposal，并保留理想 residual recovery。若 q 是实际 proposal law、p 是 processed target law，nucleus 内 draft excess mass `E = Σ[x∈S](q(x)−p(x))₊` 既是额外接受概率，也等于完整单步输出 kernel 与 p 的 TV 距离。扩大 nucleus 因而不是无损加速，而是在更改 decoding policy。

单步恒等式不能直接认证整条 speculative block。之前的接受、proposal selection、bonus 和 rollback 会改变给定已提交 history 的下一输出 law；只有真实条件 kernel 始终满足局部误差界，才能通过 sequential coupling 累计 sequence-TV。这不是任意相同 seed 的重放保证或任务准确率置信度。[Nucleus Speculative Decoding v1](https://arxiv.org/html/2610.07822v1)中的数值 floor、低 residual fallback 还需另验，受限任务亦有质量回退，主要 timing 的硬件、精度、batch 与输入输出预算未披露。分布或 backend 条件未核时，普通 exact rejection sampling/target-only 仍成立。<!-- source-family:SF-2026-ARXIV-2610-07822 -->

放宽量也可由同位置target置信proxy产生，而不先定义nucleus：取δ=β(1−maxp)，在原ratio接受概率上加δ并截到一，相当于把uniform门槛降低。[EARS的受限分支](https://arxiv.org/html/2512.13194v1#S0.SS0.SSSx3)因此明确改变采样law，低maxp不证明被拒草稿语义正确或“随机拒绝本不必要”。例如p=(.5,.5)、q=(1,0)、β=.1时，第一词至少以.55被接受，已超过目标.5，拒绝后的非负补样不能消掉该过量；缓存max或数值clamp亦不恢复exact。应共同保存processed p/q、温度、β/阈值、RNG、实际拒绝补样与prefix/KV提交，另验完成长度、任务质量和完整时间。原γ5下“连续接受1563-v1395”的文字不能直接作单block长度，tok/s提升与平均latency只小降也不互代；单GSM8K降.84个百分点不认证开放域无损或工具安全。全部max/cache、draft/target、回退、额外输出和独立质量/分布回归均费；要求原target law、误差或净收益不合时，保β0的已验exact ratio/residual或target-only，不由高温更宽容、更高接受量和简单集成批准全链无损加速。<!-- source-family:SF-2025-ARXIV-2512-13194 -->

混合草稿还可能按来源使用不同验证规则，而不只是切换proposal：先用已提交前缀的target熵提出是否值得检索，再按历史位置的接受反馈选择少数复制候选；模型草稿走严格匹配，检索草稿则允许top-k内、与最高概率相差有限的token，只在后接一段greedy匹配时延伸。[ReSpec的受限分支](https://arxiv.org/html/2511.01282v1#S3)借此改变复制的质量—计算工作点，但来源身份本身不给放宽正确性的许可。被接受的非greedy token已经改写prefix，后面即使全部严格验证，也只对新prefix成立，不能恢复原target的整条greedy轨迹或sampling law；局部概率接近与后续匹配更不证明同义、事实或schema正确。

反馈选择也须带着验证合同一起解释：同一位置在宽松规则下的accepted/draft比例，不能当严格验证下的命中率；把未获胜候选记零，又混入了竞争与筛选删失，而非识别每条候选的独立质量。应共同绑定prefix、候选来源/位置、验证policy与阈值、反馈更新和SAM/cache版本，另验空候选/失败回退及连续prefix提交，不由EMA或低熵签发最优探索。有限单卡batch1吞吐与单项judge质量不证明六类任务无损，更多接受也须覆盖实际完成长度和全部验证费用。熵/logits取得、检索/score维护、多候选树、原drafter与rollback和独立质量回归均付费；要求原target轨迹、严格结构或净收益不成立时，所有来源恢复strict verification或target-only，不让曾复制的token取得更高提交权。<!-- source-family:SF-2025-ARXIV-2511-01282 -->

目标身份在连续latent生成中还可能先被蒸馏改变，再进入speculation：先将原扩散teacher压成较便宜的target，让AR feature drafter提出后续状态，并按attention entropy决定继续草拟还是交target验证。[Fast-ARDiff的受限分支](https://arxiv.org/html/2512.08537v1#S4)因此至少有原teacher、蒸馏target与draft三份消费者身份；借用连续acceptance的分布保持结论，只能相对于声明的新target，不能追回原teacher的输出分布。Attention entropy是draft内部读取的代理，不是连续输出density的熵，也不自动证明所有低熵草稿正确。

所测图像生成在加速时仍有FID/IS退步，参数与任务质量须连同完整生成时间一起报告；未闭的consistency loss/teacher梯度式不能拼成已验recipe。Teacher与fake分支、target/draft训练、所有草拟/验证与最终decoder均付费，局部倍率不认证服务SLO。应绑定codec、蒸馏版本、feature坐标、gate与连续验证law；target质量、代理或净费用失配时，保原teacher/target-only、较短已验draft和独立输出评价，不由continuous或lossless名称批准原模型无损。<!-- source-family:SF-2025-ARXIV-2512-08537 -->

### Semantic Draft 仍需要唯一 Commit Boundary

Token-exact speculative decoding 的验证边界清楚：草稿中只有从头连续通过的前缀可以提交；按原解码规则产生的更正或 bonus 另计，还要服从 EOS 与长度上限。语义 draft 可以一次提出多个 prefix 并并行验证，扩大 proposal 空间，却不能把“意思相近”直接当作可提交状态；runtime 仍需选择一个 maximal valid prefix，明确 reject、rollback 和 residual state。收益是降低串行验证深度，代价是 verifier 成本、语义误判和更复杂的缓存回滚；不能证明 verifier 与目标分布兼容时，应回退 token-exact 路径。[受限证据：arXiv:2605.04263v1]

<!-- source-family:SF-2026-ARXIV-2605-04263 -->

图像生成还存在一条主动放宽这个前缀边界的分支。低分辨率模型先起草完整行，再由训练过的上采样器映射到高分辨率 token；目标模型并行计算这些位置的概率，以 codebook 邻域的概率总和与阈值决定局部接受。拒绝后不必丢弃整个 raster suffix：将拒绝位置扩成二维邻域，逐位置重采该区域，同时保留较远的已接受位置；更新后的高分辨率结果再经下采样成为下一轮 draft 条件。这把 proposal 的尺度和纠正的空间范围一起变成设计变量，而不是仅换一个更小的 drafter。它依赖远端条件变化足够弱，邻域内的概率相近也不等于语义相同；这种局部保留没有经典 acceptance/residual 的 target joint-distribution 保证，必须明确属于质量—速度合同，不能沿用上文 token-exact 的无损声明。<!-- source-family:SF-2026-ARXIV-2601-05149 -->

局部重采可能传播未修正的依赖误差，上下采样失真还会污染下一轮条件，因此阈值、扩张半径、映射器版本与完整运行成本需要共同验收。[受限图像实验](https://arxiv.org/html/2601.05149v1)中的 Tar-1.5B、512p/1024p、单 A100、batch1 对照支持这一取舍，部分质量指标退步，更快的并行基线也仍存在；阈值扫选、额外映射器训练和 CUDA-event 计时不授生产 SLO 或任意模型加速。低分辨率 draft 本身还可能成为瓶颈，不能只计少做的 target 步数。空间依赖强、映射质量不稳，或应用要求保持原目标分布时，应回到完整 target 生成或已验证的 exact speculative 路径，而不是继续扩大局部接受范围。

### MoE Verifier 的 Expert Budget 应对齐真实提交概率

树验证会同时展开多个位置的 expert demand，原本稀疏的单 token 路由也可能形成很大的 expert union。若必须保持原 target 的输出分布，完整路由、缩短 draft tree 或减少并行分支仍是合理选择。允许质量近似时，另一条分支是逐层等权累加整棵树的 router mass，只保留固定预算的 top-B experts；名单外的 expert 可以被截断为零，也可以由名单内的 expert 替换并重算组合权重。这是在改变 verifier 的 target routing，不只是裁剪 draft：经典 acceptance rule 即使实现正确，也只对应修改后的 target，任务分数接近不能证明保留原 target 的分布。

[MoE-Spec 的受限实验](https://arxiv.org/html/2602.16052v1)支持这种质量与专家流量的局部取舍，而不是通用无损加速：作者用三种 MoE、五类任务、每类 80 个样本，在 FP16、A100 和 single-request 条件下按质量容忍度选择预算；温度 1 的结果含五次运行，但所沿用 EAGLE tree 的 q=1 实现本身有分布偏差，不能用两者共享的偏差证明 exactness。选择器还付出作者所报 2–3% 开销与部署预算校准，长尾质量、小树和高 batch 下的专家共用可能抵消收益；执行全部专家后才选择的 oracle 也不能当作可部署加速。严格正确性或质量回归时应回退完整路由与较简单的 proposal，而不是把放宽质量合同悄悄写成原模型等价。<!-- source-family:SF-2026-ARXIV-2602-16052 -->

MoE target 验证一个 draft block 时，各位置到达最终输出的概率不同；把每个 draft token 的 router mass 等权相加并固定 expert 数，会为很可能被前序拒绝截断的位置搬运无效权重。更合理的 verifier selector 以离线估计的 position commitment probability 加权 expert demand，用需求分布有效秩自适应决定集合大小，再在不移除 root token 自然 top-k 的前提下按 residency 裁剪。收益是减少 verifier expert traffic，代价是提交概率漂移、额外统计和 rerouting 风险；校准失效或正确性预算紧时回退完整路由。`arXiv:2608.02989v1` 只在 12 个 model-task pair 上验证该机制。<!-- source-family:SF-2026-ARXIV-2608-02989 -->

### Context Asymmetry 是质量—成本分支，不是免费 Exactness

经典 speculation 让小 drafter 提议、完整 target verifier 读取同一条件并执行 exact acceptance。长 Agent context
使 verifier 成本占主导后，可以让 drafter 保留完整输入，而让 verifier 只读取压缩条件，再用少量融合或
divergence signal 调节接受：

```text
full context → drafter proposal
compressed context → verifier score
fusion / divergence gate → accept, correct or fallback
```

因此该路线属于 bounded quality–latency alternative，不能沿用经典 speculative decoding 的 target-distribution
exactness 结论。压缩器、融合参数与 divergence threshold 都成为版本化 artifact；低置信、Context 冲突或
高风险请求必须回到 full-context verifier。完整 Context 仍是正确性基线；只有 matched quality、batch、长度、
硬件与 SLO 证明节省覆盖压缩和 fallback 成本时，asymmetric verifier 才成立。

### 接受函数、粒子与响应级仲裁改变不同的 Law

当逐 token 级联本来就在每个前缀选择较小模型 `q` 或较大模型 `p`，可先冻结这条选择规则，再让 speculation 加速同一套级联。[Speculative Cascades v1](https://arxiv.org/html/2405.19261v1#S4)根据候选当前前缀的两份条件分布计算二值规则 `δ(q,p)`，在接受该位置草稿之前确定目标 `T=(1−δ)q+δp`。对从 `q` 提议的项用 `min(1,T/q)` 接受，拒绝时从归一化的 `(T−q)₊` 取样，并丢弃该位置之后未经支持的草稿；同一词表及有效前缀下保持的是预先约定的级联分布，原大模型分布只在选择 `p` 或两者相同时保留。批量 verifier 可以为各候选前缀预先提供 `p` 以评价两模型的置信差，仍要结算实际评分、拒绝后重做及所有 verifier 调用。需要原大模型分布时保留经典严格校验；级联规则变化时重新检验任务质量和延迟。<!-- source-family:SF-2024-ARXIV-2405-19261 -->

严格 acceptance 会截断被拒绝的 draft；允许质量—成本取舍时，也可以显式放松接受函数，并随 draft 位置衰减放松量，将更大的偏离预算放在较早位置。拒绝后的 residual 必须随该接受函数一起定义，不能只调 acceptance 而继续沿用原纠正分布。[受限图像 speculation 的理论](https://arxiv.org/html/2601.09212v1)中，给定接受函数后的正部 residual 最小化的是固定长度、包含虚拟 target 续写的混合分布误差上界，不是任意完整生成序列的全局最优 law，更不是图像语义保证；只有接受函数逐点不低于经典规则等条件成立时，特定 residual 等价关系才可使用。位置衰减的平均归一化 schedule 可能让后段系数低于一，不能自动沿用这一条件。

这种放松属于有损替代分支，而不是更高效的 exact verification。小扰动、特定区域质量平衡与每个 prefix 的分布距离条件，不能由有限样本平均距离替代；接受长度改善也不能替代最终质量和端到端时间的验收。受限图像模型的质量指标已有退步 slice，draft 训练、验证树、lookup、调参和额外采样的完整预算仍须计入。需要严格 target law、质量回归或误差条件无法校准时，回退经典 acceptance/residual 或普通自回归，而不把经验退火配置提升为通用无损配方。<!-- source-family:SF-2026-ARXIV-2601-09212 -->

同一模型在激活稀疏和完整前向之间切换时，纠正还要决定缓存和候选分别提交到哪里。[Sirius v1 §4](https://arxiv.org/html/2409.03856v1#S4)让稀疏 FFN 逐 token 填充共享 KV，隔一段由完整模型并行补写最近窗口的 KV。完整模型还按自身给出的概率阈值检查草稿，首个不通过时截断其后的草稿、回退对应缓存进度，并在该位置采样替换。完整前向仍读取窗口前的共享历史，只重算近期状态，因而概率阈值不能签发原 dense target 的输出分布。早先稀疏状态、检查阈值、纠正周期与回滚预算要一起验收。即便平均每 token 读取的权重减少，完整权重仍须可用，补算、候选树和废弃进度也有成本。要求严格保真时保留完整自回归或已验收的 exact speculative decoding。<!-- source-family:SF-2024-ARXIV-2409-03856 -->

有损分支还要分清“按某个draft token选择的目标分布”和最终算法的混合输出分布。可以在单步divergence预算内提高当前proposal的接受概率，但这一目标随抽到的token变化；把各条件路径及拒绝后的recover sampling混合后，最终law的偏离并不直接等于局部预算δ。[Cactus的理论](https://arxiv.org/html/2604.04987v1)给出另一隐式控制函数Γ(δ)，并非可直接套用的同一δ上界；实用KL求解还有Taylor近似。

因此接受长度增加必须与最终输出law、任务质量及实际wall time一起验收，不能把单步分布界升级为整序列事实正确率。调参、求解、额外采样和质量回归是接受率收益的代价；需要严格target-distribution合同或近似边界无法校准时，仍回退经典exact acceptance，不能把有损路径更名为无损。<!-- source-family:SF-2026-ARXIV-2604-04987 -->

另一条有损分支不再遇到首个拒绝就停止当前 draft，而是维护多条尚未提交的粒子轨迹。每个粒子先生成一段，target 批量计算该段的 likelihood ratio，以 importance weight 修正 proposal；有效样本数不足时重采高权重祖先，再继续推进，最后从归一权重中选出一条完整输出。这里的权重、祖先和 KV 引用是候选状态，不是已经验证可提交的 exact prefix；重采复制的 metadata/refcount 必须与真正共享的 KV 区分，内部一步推进更多 token 也不等于用户同时收到多条序列。要求严格 target law 的请求仍用经典 acceptance；允许近似的请求则必须验收最终混合分布和任务质量，不能沿用 verifier 的逐 token 无损合同。

单轮重要性采样的一致性也不是整轮重采历史的有限误差保证。受限 [SMC v1](https://arxiv.org/html/2604.15672v1) 的定理要求 iid proposal、目标绝对连续和有限四阶权重矩，完整多轮误差仍未证明；有限粒子不能称 exact。并行粒子只在权重搬运主导、总验证 token 满足 `BN(K+1)≤R` 的 roofline 条件下便宜，输出仍只有一条，不能把粒子数直接乘进交付吞吐。Paged/Radix 的祖先元数据复用减少 KV tensor 复制，却仍有随序列长增长的元数据和重采成本；其单 H100、Llama/Qwen 结果还须保不同 draft 容量、质量容差以及额外 GPU 基线的分母，不能外推同质量、同预算或生产 SLO。权重退化、长轨迹相关或质量回归无法校准时，保留普通自回归与经典 speculation 回退。<!-- source-family:SF-2026-ARXIV-2604-15672 -->

若DLM并行候选与AR目标相差过远，另一条近似分支先在每个位置把两者概率几何插值并归一成bridge，以其接受/纠正候选，再对多个候选按AR/bridge权重重采。[受限PoE桥接](https://arxiv.org/html/2606.08048v1#S4)把直接低接受率换成bridge权重、候选数与质量损失的联合选择；它不保持exact target law。混温候选扩大多样性，却需要各proposal自己的归一常数，实际省略这些常数不能由标准IS一致性代证；有限粒子、chunk条件近似与候选停止长度还须共同验。作者单A100/同tokenizer双7B、batch1结果各任务仍低于AR，部分任务加入重采反而较差，生成长度上限也不同，不能把接近accuracy与吞吐拼成同质量保证。两模型驻留、候选生成/评分、纠正与重采全费；只允许近似且匹配质量/真实预算时选择这条分支，需要严格law、结构化输出或质量回归时保经典acceptance/residual与target-only，不由较长接受前缀签无损或并发SLO。<!-- source-family:SF-2026-ARXIV-2606-08048 -->

经典 speculative decoding 以共享条件和 exact acceptance 保持 target distribution；当 verifier、网络或长 Context 成本上升后，分支扩展到 response-level cascade、稀疏 target attention、edge-cloud offload 和 asymmetric context。此时 proposal、verification 与 commit 的接口仍相同，但不一定继续拥有 exactness。

降低 verifier 成本可以增加 accepted progress，却引入 router error、稀疏读取遗漏、WAN RTT、Context mismatch 和新的质量阈值。只有 target-aligned matched arm 能区分算法差异与 dtype/framework 噪声；低 acceptance、schema-critical request 或 invariance screen 失败时，应回到 dense target 或普通 autoregressive decode。

不共享词表或内部logits的API还可在整份response上做近似cascade，而非token级拒绝采样：按请求规则走便宜draft直出、draft后由另一模型语义accept/rewrite，或对特定工具请求直接走原模型三条路。[受限RLM-Cascade接口](https://arxiv.org/html/2606.22840v1#S3)没有target-law保证，语义接受也不证明事实与schema正确；verify故障直接回draft是fail-open，工具旁路仍须独立验结果与权限。原稿2%调用比例所依算式与实际计数不符，错误阈值/倍率和ENHANCED代理风险界均不采用；12/125/39/20不同评价人口也不能拼同一质量–成本点。所有provider调用、顺序验证/重写、失败重试、proxy与运维均付费，严格target复现或高风险任务仍用target-only/可靠工具gate，只有独立任务质量与完整费用通过时才启用响应级近似，不让speculative名称取得lossless权限。<!-- source-family:SF-2026-ARXIV-2606-22840 -->

## 和其他加速方法的关系

Speculative Decoding 解决的是 Decode 串行性问题。

它和 KV Cache 不冲突。KV Cache 仍然用于保存历史 K/V，只是 speculative verification 会让 cache 的追加和回退更复杂。

它和 Continuous Batching 也不冲突，但会让调度更复杂。不同请求在一次 iteration 中可能产出不同数量的 token。

它和量化、图优化、FlashAttention 属于不同层次。量化降低单次计算和带宽成本，图优化降低 kernel / memory overhead，Speculative Decoding 试图减少昂贵 target model serial step 的数量。

## 本章在知识树中的位置

```text
Decode
→ 自回归串行瓶颈
→ Speculative Decoding
→ KV Cache 状态管理
→ 推理调度
```

它是 Part V 中少数直接挑战 Decode 串行性的技术之一。

## 自检问题

1. Speculative Decoding 为什么需要 draft model 和 target model？
2. 为什么生成是串行的，但验证候选 token 可以并行？
3. 为什么它不是简单的小模型替代？
4. acceptance rate 对加速效果有什么影响？
5. `min(1,p/q)` 与 residual sampling 怎样保持 target distribution？
6. 为什么 acceptance rate 高仍不保证端到端加速？
7. Speculative Decoding 会给 KV Cache 和 batching 带来哪些额外复杂度？
8. 为什么 lossy verification 不能只被描述为 runtime optimization？
9. 含 truncation policy 的 verification 为什么必须使用 matched-policy baseline？
10. 为什么 draft checkpoint 必须与 target revision、tokenizer 和 runtime 一起版本化？
11. Edge/cloud speculation 中，为什么 verify depth 必须同时看到网络状态与 target capacity？
12. 为什么 hybrid attention/recurrent model 的 speculative rollback 不能只移动 KV cached-length pointer？

## 小结

Speculative Decoding 没有取消 autoregressive semantics，而是让便宜的 drafter 先提供已知候选，使 target model 能并行验证多个 positions。Exact acceptance 保护输出分布，系统收益则取决于 accepted progress 是否覆盖额外 draft、verification 和状态管理成本。放宽 verification 可以改变速度—质量 operating point，但那是新的 sampling contract，不再是语义透明的纯执行优化。

至此第46～48章分别从 batch membership、KV placement 和 serial target steps 三个正交方向优化 runtime。[下一章](./49-tensorrt-llm.md)从 execution plan、kernel 与量化接手：即使候选树和接受规则正确，也只有目标硬件上的真实执行费用与输出验收通过，机制才成为可交付的加速。

## Review notes

- `SF-2024-ARXIV-2408-07978-v3` — [Daily 2025-01-30](../../papers/2025/01/30/README.md)，[精确 v3](https://arxiv.org/html/2408.07978v3) §4、定理 3；旧 [v2](https://arxiv.org/html/2408.07978v2) 仅定点核对该命题尚为经验观察。采用逐分布对的碰撞比较，不将固定随机事件自动推成数值重放、最坏界提高或端到端收益。未复现。

- `SF-2026-ARXIV-2610-01439` — [Daily 2026-10-03](../../papers/2026/10/03/README.md) 补 10-02；[精确 v1](https://arxiv.org/html/2610.01439v1) §3–6、Table 1 和 §6.2–6.3，2+2+2=6。只采跨位 proposal 证据与按已选前缀重选，保候选缺失、训练访问信号和 selector 计时边界，不授任意 sampling law，未复现。

- `SF-2025-ARXIV-2512-21323` — [Daily 2025-12-26](../../papers/2025/12/26/README.md) 补 12-25，v1 §2.1–2.3、§3.1/3.2/3.4/T1/T3/Fig.4，3+2+2=7。只采随机变量进入 draft 与同变量核验的职责差；T3 不是墙钟，小序列 IAT 不是大型模型从头训练。

- `SF-2026-ARXIV-2611-19896`，Daily11-18窗Nov17；exact-v1 §3/4/Limitations/A4必要，2+2+2=6，仅中间depth纠错与固定位置noise/初态、fullcommit差额深入。保精确算术/BF16分轨、own-engine倍率比/同engine对照、timing对齐长度-vquality各EOS、总loopwork4.74–7.74×/prefillcapture/head费用；未核代码/运行复现，不采全服务/能耗保证。PRE/SAVE/POST以后到实际记录为准。

- `SF-2026-ARXIV-2611-21925` — Daily2026-11-19；DNeo exact-v1 §3～5/Tables2～7，2+1+2=5标准及具体gap采用域有限加深。仅同coordinate层混合/rejected-postfix辅助KV/on-policy接口差额；保单target、配套消融、Temp0反侧和SGLang B64近AR parity，未核代码或复现。

- `SF-2025-ARXIV-2507-02659` — Lovelace，Daily2025-07-05；exact-v1§3/4.1–2/4.4/A1/B1必要，2+2+2=6，仅跨词表ngram概率/residualapprox资格gap；保当前matchedgrams/FP16A100/temp.01/3seed有限人口、samevocabadaptivehead与GSM反退、cache/specialtokens/全部费，不授lossless或edge实测，未核实现复现。same sole完整PRE通过后真实SAVE，actualPOST依本日REVIEW后到事实。

- `SF-2025-ARXIV-2507-02620` — Daily2025-07-05（Jul04BJT）；[exact-v1](https://arxiv.org/html/2507.02620v1) §3.1–3.4/Fig1–2、§4.1–4.2/Table1及C必要域，2+2+2=6。标准六要素充分，仅跨stage持续验证树的topological ordering/全局保留索引与flush差额深入；保五Orin8GB、13B W4A16/短输出/两温度、v1摘要正文倍速不一致、LAN/负载披露不足及全费用，不采随机target-law证明或生产SLO；未核代码/复现。同sole必要原证/实际owner/完整稿PRE通过；实际写后核验见本日独核记录，不由本注预授POST或DAY。

- `SF-2026-ARXIV-2607-21535` — Daily2026-07-25补Jul24；[exact-v1](https://arxiv.org/html/2607.21535v1)§3–7/A配置必要，2+2+2=6；仅draft sink/recent可见历史与物理ringpool、target完整验证历史/状态边界及成本回退。保greedy/BF16非sampling/bitexact证明、实际proposal/residual合同、远context接受损失/窗口反退、低接受高batch dense胜、后端/按臂容量/复制batch/单seed与TTFT未实现；未核代码或复现。完整PRE/真实SAVE/fullselfread/sole actualPOST以后到层为准，不预DAY。

- `SF-2025-ARXIV-2512-05033` — Daily2025-12-06补Dec05；[exact-v1](https://arxiv.org/html/2512.05033v1) §2–4/6、AppB/C/D，2+1+3=6；标准＋oracle/实际sign-router与接纳合同必要深入。仅相对PRM增益路由分支，保P(delta>0)≠期望幅度/B.4无后效假设/类下采样与全部费，不采near-oracle、target-law保持或普遍净速。未核代码/全部图曲线或复现；PRE/SAVE/actualPOST据本日真实后到层，不预DAY。

- `SF-2025-ARXIV-2511-21669` — Daily2025-11-28补Nov27，6分；消费R14 exact-v1 §3–5/SimPy-VIDUR与配置必要，actual Ch48网络controller/optimal stopping及47/49交接亲读，只离线label到离散mode/window的校准边界深入。保20targets/600–1000draft/RTT10–30ms模拟、100request局部校准非distributed验证、EMA.4/离线100epoch/heuristic反例、fused-v-targetonly与缺NCCL/全费用；未核实现/随机exactness或真实网络运行。

- `SF-2026-ARXIV-2611-07263` — Daily2026-11-07/Nov06；exact-v1，消费 SYSTEM 对应必要证据及 nov07_arxiv_training 独立核准的具体 owner/最小 PRE，仅此差额深入。正文保有限配置、关键反侧、完整费用与回退；未核代码/复现或普遍保证。作者真实 SAVE/全段双肩/本人注自读后交该非 Source 作者 actual POST。

- `SF-2025-ARXIV-2511-16193` — Avicenna，Daily2025-11-22补Nov21BJT；事前2+2+2=6，exact-v1 Best-of-N §2–6/Alg1–3，标准后仅大batch初始放置/有限前瞻窗口→低acceptance请求调窗/回coupled的独立gap深入。保BoN多路随机合并/残余/共同commit未闭为暂缓子主张、不借current-v3 Fastest-of-N；profile/抽step/单消融/资源差异与全部驻留/迁移/废算费保留。不采全lossless/新MoE/全闭环训练质量或SLO，未核代码/运行，完整PRE/真实SAVE/fullselfread/sole实际POST以后到层，不预签。

- `SF-2025-ARXIV-2511-16665` — Avicenna，Daily2025-11-22补Nov21BJT；事前2+2+2=6，exact-v1 §3–7/Alg1/T1–4，标准后仅idle spottrainer/跨步longseq-buffer与三路graph复用/策略consumer的具体gap深入。保draft-stale非actor-stale、抢占/optimizer未认证、re-prefill/争用/全部费用、3step与预热/temperature/模型口径分开；不采free/interference-free、reward曲线等exact或全算法/Serving保证。未核代码/训练复现，完整PRE/真实SAVE/fullselfread/sole实际POST以后到层，不预签。

- `SF-2025-ARXIV-2511-08923` — Daily2025-11-14补Nov13；exact-v1§3–5/T2–5/F4–6必要，2+2+2=6，共享混合模型的全接受长度前瞻/提交与输出合同差额深入。保b(1+b)slots、50B/150B适配费、单H100/BF16/B1、EAGLE训练混杂/AR质量gap，不采随机lossless/原checkpoint分布或普遍SLO，未核代码/复现。reader R9首次必要；PRE/SAVE/fullselfread/sole实际POST仅依本日canonical真实层。

- `SF-2025-ARXIV-2511-07869` — Daily2025-11-13补Nov12；exact-v1 PDF §1/footnote1/Theorems1–2/Algorithms3/5、§3 Ass16/RS2/fallback-tree，2+2+2=6。消费sole R13唯一必要，实际any-order同oracle/整序列校正gap深入；保prefix CLM不满足、round/query两预算、density/residual资格及bounded-support Gaussian-smoothed TV条件，不授噪声oracle任意精度/全部形式证明/GPU或E2E净速。未核代码/复现；完整PRE/精确位/SAVE/fullselfread/唯一sole实际POST以后到真实层为准，不预签。

- `SF-2026-ARXIV-2611-04042` — Daily2026-11-05窗Nov04，3+2+3=8；[exact-v1](https://arxiv.org/html/2611.04042v1)首次必要复用SOURCE_SLICE §04042，helper nov05_source_slice唯一采用命题/actualowner/PRE S7及后到实际POST。只采processor逻辑前缀/等价串行状态与stop-returnmap组合合同，保tiny/frozen-event、directed无优random、currentrun/analyzer INC与privateartifact反侧，不授当前全engine结论/故障率/诊断优越或实现复现。按S7三项精确收窄后窄SAVE，本人自读和POST按后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-01617` — Daily2026-11-04窗Nov03；nov04_admission_calibration首次必要[Uni-LaSpec exact-v1](https://arxiv.org/html/2611.01617v1)§III完整方法/预算/提交、IV-A设置、IV-B固定linear的视觉/all-none/selector/OOV/aux对照、IV-C固定drafter负载与arrival主控制/反侧，保2+2+2=6。视觉state-conditioned retrieval与一般边际费用已有覆盖，仅refine候选身份与实际verifier admission时的linear/tree结构选择分责；不另写视觉recipe。保surrogate survival非真实joint/全局最优、21/144未达bestfixed、单Poisson trace与四重复对强短draft仅5.8/9.6%收益、树sampling完整校正未证明、precision/独立训练seed/总GPU时及第二动态stage预算未披露；全部训练/profile、候选驻留、selector/prefill、mask/state compact与验证计费。未读全巨表/代码或复现，不授随机树无损或生产SLO。root实际owner及3句完整窄PRE通过后，本人仅接原profile完整段末真实SAVE，保旧全字/marker，并完整段/直接两肩/本人注自读、限定diffcheck通过，实际POST待root，不预I/DAY。

- `SF-2025-ARXIV-2510-27017` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27017v1) §2–4/6/Limit/AppI与PDFp18/T4–5必要，2+2+2=6，具体gap深入。仅按元素保留p与alpha q*再分配的新target/验证分责，保同vocab、未知P质量预算与dual/plugin资格、pi非原p/p*、Qwen低于base/完整费用，不授安全或普遍净速。未核全证明/源码/复现；完整PRE/SAVE/全自读/solePOST只本日canonical真实后到，不预签。

- `SF-2026-ARXIV-2610-41177` — Daily2026-11-03窗Nov2；[exact-v1](https://arxiv.org/html/2610.41177v1)必要核心/评价/直接反侧，2+2+2=6，具体差额加深。sole reader R11 Source/R17 actualowner通过，root仅授指定双锚两段及本注。只采trace状态条件prefix乘积/预算；模拟反馈、两runtime证据与全费分离；未核代码或复现，实际POST另据本日REVIEW，不预DAY。

- `SF-2026-ARXIV-2610-37778` — Daily2026-10-31，exact-v1 §3.1–3.3/4.1–4.5/10必要配置，2+2+2=6，parallel-prefix蒸馏target具体gap深入。保概率mean/logblend、fixedprefix/uniformweight理论与detach实际分责、finiteK残差、τbonus/8Bgreedy反侧及训练全费，不采FKL全梯度等价/端到端倍速，未核code/复现。root必要/date/currentnotice通过并授2607.22634后两段/本注；真实SAVE/完整直接双侧自读后POST以本日后到事实为准，不预签。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-26475` — Daily2025-11-01补Oct31；ReSpec exact-v1 §2.2/Eq1–3、§3–6.3/Alg1/T2及F3–15说明，2+2+2=6，中心解释冲突强制深入。仅采reward-weighted draft-only KD接口与权限分责，不采proposal方差必致target-policy偏置、收敛/zero-overhead或性能headline；保w(r)规则未闭、Qwen数学GRPO/H100/seed与协议限制及全部成本。未看图像素/核代码或复现；本轮reader必要/PRE与实际POST按真实结果另记，不预授通过。

- `SF-2026-ARXIV-2606-22840`：Daily2026-06-24补Jun23；复用同日必要Source，root R46实际owner差额与§23逐字PRE通过，2+1+2=5。只response近似三route/semantic verify及fail-open接口，错误2%/阈值/概率界不采用，tool/schema/结果独验。未核代码/复现，actualSAVE及完整邻接自读后sole POST，不预签DAY。

- `SF-2025-ARXIV-2510-22641` - Daily2025-10-29补Oct28；[exact-v1](https://arxiv.org/html/2510.22641v1)，必要方法/支持/直接反侧见本日EVIDENCE或sole reader记录。新增冻结target/浅层imitation及共享KV的替代分支，置已有EAGLE到MTP之间；与既有nativeMTP及deepfeature读取不合并。 未核实现或复现；PRE/真实SAVE/自读/actualPOST仅本日canonical后到记录，不由本注预签。

- `SF-2026-ARXIV-2606-19755`，Jun20补Jun19；消费sole§97唯一exact-v1必要，2+2+2=6，actualCh48仲裁/CLP完整前链与WISV/分布contract后链、旧trace和Ch72权限交接已读，仅同forward boundary安全-v-末端质量/风险慢路差额深入并纠正trace。保head通过非安全、generation非effect回滚、良性/对抗成本与质量反退/全费ND；未核实现/复现，不授targetlaw/生产安全，PRE/SAVE/selfread/actualPOST仅本日实际层。

- `SF-2025-ARXIV-2510-19779` — Volta，Daily2025-10-24补Oct23；[AdaSPEC exact-v1](https://arxiv.org/html/2510.19779v1)§3/4.1–4.6/5/A.2，2+1+3=6，采用reference loss-gap选监督位置及完整训练成本。保RKL/TVD反退、validation epoch搜索与单A100/greedy局部墙钟，不把acceptance当SLO。未核代码/复现；PRE/SAVE/selfread/solePOST只以本日canonical实际记录为准。

- `SF-2026-ARXIV-2610-34440` — Daily2026-10-28，精确v1 §1–5，2+2+2=6，仅expert-byte share/effective-BW及相同fixedwork/bytefactor条件。保requested非DRAM、不同开销另计、几何/平稳路由与oracle/batch1、主体后拟合/DeepSeek部分前测、跨模型拟合失准。不声称已核Lean或源码/复现，不采通用最优draft或服务SLO；必要独核见本日REVIEW。

- `SF-2026-ARXIV-2610-31840` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.31840v1)§3–5/Limitations/A1–2首次必要见本日CHINA§11.1，2+2+2=6，actual Ch48单段差额。仅verified完整call→在线bounded draftstore写回与liveness/scoping/eviction分责；原tokenproposal/lateeffect一般原则已有覆盖。保shared fallback/正确annotation与per-call资格、模拟用户/once-trace replay、MAT/canonical/greedy代理、warmup全覆盖差额收窄及全维护/验证费，不采按用户key即全隐私、幂等即无害、targetcall即真人授权或zero harm/生产SLO；未核实现/真实多session日志或复现。PRE/SAVE/selfread/solePOST仅本日实际记录，不预签。

- `SF-2025-ARXIV-2510-05421` — Cicero，Daily2025-10-09补Oct08BJT；[DVI exact-v1](https://arxiv.org/html/2510.05421v1)R240唯一首次必要§3–4/commit公式/T1–3/AppA配置全部一次采用，2+2+2=6，仅固定verifier/浅head的KL暖启与accept/首reject反馈差额深入。保censoredprefix/replay权限、greedy非任意law、exposure非同FLOPs/全费、EAGLE2局部反退和未披在线争用，不采无训练费/lossless随机分布或净SLO。未核图像素/代码/训练复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。
- `SF-2025-ARXIV-2510-01336` — Hilbert，Daily2025-10-04补Oct03；HiSpec exact-v1 §3–6/Alg1/AppA必要，2+2+2=6，暂定窗口/双frontier状态裁剪gap深入。保EE模型身份、TopPredictions非完整sampling合同、Table1持平/反退与所有训练/buffer/验证/重算费，不授strict同分布、原checkpoint无损或生产SLO；未核代码/曲线像素/复现。必要Source/actual owner/整体PRE和实际POST只按reader已发生记录同步。

- `SF-2026-ARXIV-2606-10935` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10935v1)III–VI由reader§76首备，作者实际采用并读Ch48，2+1+2=5。只nativeanchor/lengthgate额外span的近似接口，保未verifybonus改变prefix、confidence非整段正确、验证复用/有限TPS与全head费，不采zero-loss/exact。未核实现/复现；reader§80actualowner/唯一PRE通过并依root委托窄授后已真实保存，reader§83唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2509-22134` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1](https://arxiv.org/html/2509.22134v1)§3/E1–13/Th1、4/T1–5、5/A/B1–3/Alg1/C/D必要作者41→Einstein39一次实际采用，原2+2+2=6。仅部署tree-policy进入训练与current/reference同prefix两树、相邻prefix组及proxy/accept/墙钟分责；保Th1强单调有限反例仅按原A rollout语义、共享prefix/整数偷换、Alg零长度/E11差与m1、额外FT非等总费、T1部分<7%与全部两draft/target/200–900GPUh。未核真实verify stack/实现或复现，不授无偏GRPO、完整recipe/lossless或净SLO。作者45原三项经Einstein43整体PRE通过，root本轮明确新窄授后已按原技术稿真实保存；已完整自读新增、完整直接两侧及本人注；Einstein54唯一actualPOST已通过，整合生效且本次指定窄位释放。本尾仅同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-08048` — Daily2026-06-10补Jun09；[exact-v1](https://arxiv.org/html/2606.08048v1)§3–7/A必要，2+2+2=6；local PoE桥→accept/residual→finite候选resample具体差额深入。保mixed-temp normalizer省略/variable stopped候选与chunk近似、不授IS一致性或exactlaw；双7B/A100BF16/batch1、MATH215/三seed无CI、DLM2048 vsAR16384、四任务低AR/加IS可反退与全费近文。不借精度接近签无损或并发SLO，未核实现/复现。jun10_review必要/actualowner/唯一literal§38通过，root仅授SMC两完整段后/经典概括前本单段及本人H2注，作者真实保存并顺读完整直接两侧，待唯一实际POST，不授DAY。

- `SF-2025-ARXIV-2509-18344` — Singer，Daily2025-09-25补Sep24；[SubSpec exact-v1](https://arxiv.org/html/2509.18344v1) §2.2/3–5/Eq1–3/T1–3/A/B/D/E/H必要域，原2+2+2=6。root唯一首备→A70回原域实际采用；仅lowbit替身proposal/target已验证历史与覆写追加状态差额，不授任意cache共享或已核随机exact实现。保4090程序限额、batch1/静态2048、AR5对SD20/驻留不同、HumanEval/GSM反退、直接HQQ更快及全制备/执行/搬运费，未图像素/代码/设备复现。Sartre R55整体纯PRE通过，root本轮fresh新窄授；Singer已逐字真实保存并完整新增/直接两侧/本人注自读及限定检查，Sartre R60本项soleactualPOST已通过并即时生效释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-04581` — [Multi-SPIN exact-v1](https://arxiv.org/html/2606.04581v1)，II–VI/Eq1–39/Alg1/TI与D–G，6分；只采共享uplink下同步draft长度—带宽clock和给定长度的等化。IID平均acceptance、通信/验证近似与profile/合成设备人口均有限；不采连续放松后整数全局最优、重新求公共变量后的严格alpha单调、截断概率exactness或生产SLO，未核代码或复现。

- `SF-2025-ARXIV-2509-18824` — Singer，Daily2025-09-25补Sep24；exact-v1 §3.1/Eq1–2原最小N复用，§2/3.2/4.1–4.3/T1及T2–3直接对照有限必要A42→Sartre R32通过，2+2+2=6。仅采同token跨target层的learnedquery/独立中间decoder读出与feature成本/版本分责，不授全部feature普遍更好、所有温度exactness或生成分支无损。保zeroinit/CE交互、缺独立metaCA消融、6NFE分项反退、NFE比非墙钟和cleanlatent输入变化、1NFE质量取舍及全部五阶段/teacher/数据/部署费；未核其它图像素/代码/复现。Sartre R36完整原三项整体PRE通过，root本轮actualfresh独立明确新窄授；Singer已按原稿真SAVE并完整新增/直接两侧/binding/本人注自读，Sartre R40本项唯一actualPOST已通过，新I5生效且本轮指定正文/本人注窄位释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-19873` — Aristotle，Daily2025-09-26补Sep25；[SpecMamba exact-v1](https://arxiv.org/html/2509.19873v1)II–VIII/T1–5与F3–10必要caption/实验说明实际读，Einstein3首日门/准入2+2+2=6通过。仅角色非对称snapshot/activation重建与BFS父依赖tile/FIFO差额；保Eq2/解释不闭、接受长度非条件rate、跨板/资源/功率混杂和完整费用，不授精确recipe、target-law/bitwise、普遍加速或SLO。未核图像像素/代码/综合工程/实机或复现；Einstein5必要Source/当前owner/原三项纯PRE通过，root本轮actualfresh独立新窄授后按原技术稿保存；Einstein8唯一actualPOST已通过，本轮指定正文/本人注窄位生效释放；仅行政同步既成态，不第三Source/PRE/POST，不授DAY。

- `SF-2026-ARXIV-2610-31098`（Experimental）：[精确v1](https://arxiv.org/html/2610.31098v1)；必要方法、对照与反侧见[Oct24证据](../../papers/2026/10/_sources/daily-20261024/ARXIV.md)。独立Source及精确PRE通过，root已实际保存，非writer实际完整写后复核通过（Oct24 REVIEW R11/R15）；未复现实验。

- `SF-2026-ARXIV-2610-29210` — Daily2026-10-23；exact-v1 §3/Def1、4.1/T1–2/4.2、5.1/5.4/6、A2 coupling proof/D14必要。3+1+3=7，只采完整prefix row地址及tree-only/path-aligned/conditional-exact/单continuation的单轮coverage冲突，不授任意verifier或跨轮不可能。保未来随机性隔离与额外root pass费用，双A6000/batch1 overlap不授通用加速，未核实现/复现。独立reader Source/actualowner/逐字PRE通过；root已保存，独立reader实际POST已通过。

- `SF-2026-ARXIV-2610-29013` — Daily2026-10-23；exact-v1 §2–5/7、A1/A4必要，3+1+2=6，实际response-source混杂反证深入。只采regenerated-CE对照与目标增量条件，保length treatment非纯长度、2run/prompt bootstrap、部分选点及未测wall/quality；不授KD无用或通用收益缩小，未核实现/复现。独立reader Source/actualowner/逐字PRE通过；root实存本单段，独立reader实际POST已通过。

- `SF-2026-ARXIV-2610-28671` — Daily2026-10-23；SubTernary exact-v1 §2.1–2.2/4.1–4.3/A/C/D1–2、F1/T8必要。2+1+2=5，CPU图/线程生命周期具体gap深入；只采arena/顺序全线程/scratchpad逻辑提交，保mask/position条件与不同模型状态。有限KL非全分布/无silentcorruption证明，T8 contention反退不支持正文普遍positive scaling；不采用数字速度或跨硬件保证，未核实现/复现。独立reader Source/actualowner/PRE通过；root实存本单段，独立reader实际POST已通过。

- `SF-2026-ARXIV-2610-24365` — Daily2026-10-21窗Oct20；exact-v1 §3–6/Limit/G必要，2+1+2=5；只jointflow→learnedjump与保marginal破joint shuffle诊断，保训练/参数预算不全等、两jump较高accept但较慢和全费。未核代码/runtime或复现。root ROOT-C22-PRE必要Source/actualowner/完整PRE原样通过，root既授18810完整end后/benchmarkbaseline前原单段+本人注；作者已保存批准稿，待完整邻接自读与唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer ROOT-C22-POST 已实际核完整新增/完整直接两侧/本人注并通过actualPOST，本指定窄位已生效释放；前述待POST为历史过程，本句仅行政同步既成事实，不第三核或授DAY。

- `SF-2026-ARXIV-2610-26660` — Daily2026-10-21窗Oct20；[Tandem exact-v1](https://arxiv.org/html/2610.26660v1#S4.SS3) §3–6必要域，2+2+2=6。仅rollback-aware matrix/tail及weight-shared verification；n≥K才用n−K+1/末K−1切分，保same-baseline修复、原投机更慢、冷却/能量条件分账与额外state/全费，不授bitwise、任意随机exactness、隐私或SLO，未核artifact/复现。oct21_resume_reader R66必要Source/日证/实际owner/完整PRE经n≥K收窄通过，root授此单段与本人注；作者保存并完整两侧读回，oct21_resume_reader R73 actual POST已通过并生效释放，不授DAY。

- `SF-2026-ARXIV-2610-22543` — Daily2026-10-20窗Oct19；[读取HTML页头v1](https://arxiv.org/html/2610.22543) §3–6/A1–3必要数学条件证明，3+2+2=7。systems非笔记作者B7实际主文/完整必要证明及D2/3/7/8费用独核后通过，root授两段/本人note。采用双向fresh完整state replicas、commit-order proposal与位置索引共享noise条件；不授同seed充分、浮点bitwise、AR packing或approx cache的lossless。非作者另核主文n350/164与附录first100不一致及wall outlier重跑/归档，因此正文不采用精确n/数字胜出或服务SLO，保温度/完整block成本/DF退路。作者实际保存并完整顺读新增/直接两侧/本人注；root随后实际完整读新增/直接两侧/本人注，非writer POST通过，本人注行政同步并释放。未核实现或复现，不授DAY。

- `SF-2026-ARXIV-2610-22877` — Daily2026-10-20窗Oct19；exact-v1 III-A–D/IV/V-A–B/D、TableIII–VII必要域实际独核，2+2+2=6，systems作者必要Source由oct20_author_resume非作者通过。实际当前same-backbone/block/looped与draft-residency/flash两侧比较，仅补共享BFP bit-plane存储+W/KV precision pair+支持执行的接口。保BFP9 target非原BF16、暂存/accepted state、量化质量与校准/综合模拟边界及全费，不授实GPU/实芯片/生产SLO或复现。root授Ch48新内容窄写，oct20_author_resume保存两段及自身注，已实际完整顺读新增/直接两侧/本人注，root已真实非writer POST通过，指定新增位释放，不授DAY。

- `SF-2026-ARXIV-2610-23818` — Daily2026-10-20；[exact-v1](https://arxiv.org/html/2610.23818v1) §2–5及Limitations必要域，3+2+2=7。仅完成长度内生变化与平均轮次成本记账；单H100/batch1/vLLM0.26.0、单次主cell/有限seed与实现差异不支持普遍速度定律。root实际Source、core非writer PRE及保存后完整新增/两侧/本人注POST通过；未核代码或复现。

- `SF-2026-ARXIV-2605-07243` — [SpecBlock exact-v1](https://arxiv.org/html/2605.07243v1)，Daily2026-05-12补充；2+2+3=7。双方必要§3.1–3.4/§4/T1–2、A.3/A.5、D1–2/F实际读足。只采target chosen token+drafters probability的drift signal、skip/head/full按interval净throughput选择与两copy/sync/rollback分责；不由抽象M.verify(tree)授完整非独立proposal correction/cache proof。保batch1/A100/HF/三target两temperature、短流不adapt/部分static反退、共享SM/同步与2K重复8epoch非freshstream泛化及全费，未核代码/复现。reader Source/具体owner/修正后逐字PRE通过、root窄授权保存，reader实际完整新增/两侧/本人注非writer POST通过，root已接纳并释放指定窄位；仅行政同步既成状态。

- `SF-2026-ARXIV-2610-21436` — Daily2026-10-17窗10-16；[HyCo exact-v1](https://arxiv.org/html/2610.21436v1) §3–5及Limitations，2+2+2=6。仅native MTP端侧depth/单pass SLM width与server state回传分责；exact target-own-token与epsilon有损分开，保单client GPU busy-time非容量/SLO、长首包/手机/通信费与翻译反退。root必要Source/最小PRE语义独核后授本两段及本注窄写；作者已保存并顺读；root已实际新两段、完整局部邻接及本人注非writer POST PASS，作者仅行政同步既成事实，不授DAY。未核实现/复现。

- `SF-2026-ARXIV-2604-02047` — 04-04去重补查：原04-03同v1/6分/Ch48采用复用，不新增家族/评分/I；仅把[exact-v1](https://arxiv.org/html/2604.02047v1)Table1–2/E.3–4的τ/来源身份归因与可达父路径反侧合入旧canonical。reader必要差额/逐字PRE通过，root窄锁，作者实际原段/完整局部邻接与本注已读；supp_apr04_reader实际完整局部邻接/原段与本注nonwriter POST通过，锁释放。保旧机制，不采全域理论/抽样保证，无代码核验或复现。

- `SF-2026-ARXIV-2603-11243` — 2026-03-14 补查；[exact-v1](https://arxiv.org/html/2603.11243v1) §2.1–2.3/Eq3–7、§3.2–3.5/Table1 与直接限制。只采用 CTC 复用的两级有损 ASR 仲裁、前缀回退及分批/搬运成本；单 H100/BF16 的批量 RTFx 不授在线 SLO。Table1 高准确平均 RTFx548<AR564，高吞吐 WER6.56 相对 AR5.75 约增14.1%，不沿用摘要12%或各语料无代价断言。mar14_supplement 必要源/具体 owner 提案、root 实际独立 Source/PRE 通过后窄写；mar14_supplement 已实际核新正文、完整局部邻接与末注，非写入者 POST 通过，窄锁释放，不授日级完成。未核代码或复现。

- `SF-2026-ARXIV-2601-05149` — Daily `2026-01-10` 增量补查；[exact-v1](https://arxiv.org/html/2601.05149v1) §3.2–3.3 Eq5–7、§4.1/4.3、Appendix Implementation/Latency Analysis。只采用低分辨率 proposal 与空间局部纠正的有损分支；邻域 pooling/阈值并非经典 residual 校正，保留远端位置不授 target joint 等价。A100/batch1、Tar 与两分辨率、模块训练、阈值扫选及质量反侧限定作者结果；精度、并发服务与 SLO 未披露，未复现或核 artifact。作者 `audit_jan02_root_evidence` 必要原文与 actual owner PRE、root 独立必要原文及邻接检查后窄写；写后复核另在本日报记录，不以本注自授验收。

- `SF-2026-ARXIV-2602-16994` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.16994v1) §4–6/T4–7、AppendixE Eq8–12/footnote4；2+2+2=6，共享trunk后fork与selector可取状态差额深入。采用current-target-root须额外forward的接口边界，不授oracle免费、全模型收益或surrogate生产SLO；有限反侧/额外成本/旧tree共存近正文。root必要原源/actual owner PRE通过并授窄锁；作者正文/完整邻接及末注已顺读，root非作者实际正文/完整邻接及自身末注POST通过，窄锁释放，未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-06019` — Daily `2026-02-07`；[MTP with Student Forcing exact-v1](https://arxiv.org/html/2602.06019v1) §3–4/§5.1–5.5与A1。2+2+2=6，具体standalone块内student-prefix训练缺口深入；跨块真实prefix，Eq3非完整KL期望，4GH200/100Ksteps与Qwen模板配置/质量牺牲保留，不采chunkfactor=walltime或lossless。root必要源/owner写前通过，正文/邻接与末注root实际非作者POST通过，未复现。

- `SF-2026-ARXIV-2601-05524` — Daily `2026-01-13`；[Double exact-v1](https://arxiv.org/html/2601.05524v1) §2.2/4.2–4.3/D.2。只采用双侧检索与overlap下proposal、同路径已验证guidance和commit分层；随机拒绝使suffix失效。causal mask宣称及EM accuracy不单独证明token-law，不继承全局lossless；未运行代码。root必要原源/当前owner写前通过，root实际新增正文/前后邻接及末注写后复核通过。

- `SF-2026-ARXIV-2603-03251`：[exact-v1](https://arxiv.org/html/2603.03251v1) §3/Alg1/Theorem7、§4.1–4.3/Theorems12/15/17、§5–6、Appendix B.1–B.3；采用 accepted-length+bonus cache、changed-q residual 及 batch-miss backup 成本边界。geometric fan-out 推导有 acceptance/power-law 假设，backup 阈值以整批等待和两种 draft 成本为条件，不是所有 scheduler 的最优保证。BF16、单机 H100、target TP4/SSD 另1 draft GPU；Llama70B/1B和Qwen32B/0.6B，四数据集各128 prompts、512 decode tokens，默认 greedy/batch1，计时排除 Prefill。高 batch 多 draft GPU 图为预测而非实测扩规模；mask/fragmented KV extend 位于 critical path，性能重复/不确定性及生产 SLO 未完整披露。作者必要正文审阅完成；root 已实际对读必要原文、两段与邻接，非作者 POST 通过，未本地复现或实现复验。

- `SF-2026-ARXIV-2604-09557`（Experimental）：[SPEED-Bench v1](https://arxiv.org/html/2604.09557v1) §6–8.4/Table1及配置。采用语义流量→proposal可预测性→接受长度/容量的测量边界；词表剪枝损害draft覆盖不等exact target输出质量下降。不同模型、B200/多卡、采样例外、padding和client成本不合并外推。apr01必要源→实际owner采用通过；真实正文及相邻衔接已由apr01非作者实际写后通过，未复现实验。

- `SF-2026-ARXIV-2604-10152`，Experimental：[exact-v1](https://arxiv.org/html/2604.10152v1) §III–VI。采用self-borrow resident target experts、proposal-only affinity及verification hot-set更新；保留expert-union/loading成本、greedy/sampling配置区分、更多N与小batch反例，不推免费驻留或任意sampling exactness。apr02必要来源→实际owner及真实正文/相邻衔接写后复核通过，未复现实验。

- `SF-2026-ARXIV-2604-14885` — [RACER v1](https://arxiv.org/html/2604.14885v1)，Daily `2026-04-17`。采用 §3.1–3.3 与 Table 1 的历史 logits / 有界 n-gram proposal 状态分支；保留 target verification 权限、容量/重建成本及 greedy batch-1 反例边界。单篇必要原文/owner 独立 PASS 复用 `V3_ORDINARY_TEN_TWO_INDEPENDENT_AUDIT.md` §4；root已重开必要v1/实际正文及两侧交接写后独立PASS，真实整合；Ch48锁释放。

- `SF-2026-ARXIV-2604-13519`（Status: Experimental）：官方 exact-v1 §4.1–4.3/§5/§6.1/AppB.2；schema FSM 与 free-value 检索均只产生 target 验证的 draft。2×A100-PCIE40GB/PyTorch2.5.1/CUDA12.4、batch1与 fp16 质量边界不能外推 concurrency/SLO 或实测全分布等价；实际两段置于 Agent block-hint→read-only tool speculation 之间，待非作者写后核。https://arxiv.org/html/2604.13519v1

- [2604.04987v1](https://arxiv.org/html/2604.04987v1)，Theoretical / Experimental；§2–3、Theorem3。条件h与最终h_alg不同，Γ无闭式、实用KL Taylor近似；acceptance length不等于wall-time或事实质量，保留严格target-law分支。
- `SF-2026-ARXIV-2604-15672`（Theoretical / Experimental）：[exact-v1](https://arxiv.org/html/2604.15672v1) §3 Algorithm 1、§3.1–3.3、§4。采用多粒子未提交祖先状态→target 批量评分/重采→终点单输出的近似 law 分支；Theorem 3.1 仅 iid proposal、`p≪q`、四阶矩下的单轮界，`BN(K+1)≤R` roofline、metadata 成本及 3pp/10pp/15% 不同质量容差保留。单 H100/Llama/Qwen、draft 不 matched 及 SSD 多一张 GPU，不能推同预算普遍 SLO；root 写前及真实正文/相邻交接的非作者写后核验通过，未复现实验。
- [2604.05417v1](https://arxiv.org/html/2604.05417v1)，Theoretical / Experimental；§2.3、§3–4、H.1–H.2。采用每round单drafter及alignment-feedback边界；stationary/i.i.d. regret不能外推生产SLO，switch成本含missing-KV重算，query间reset与query内漂移处理分开。

- `SF-2026-ARXIV-2609-27396`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2609.27396v1) §3.1–3.3 给出 multi-anchor backbone、独立 acceptance-boundary 分支、verifier 后 bonus-conditioned AR head；§4 与附录 A–D 给出 Qwen3-8B/14B、H800 主实验、batch/采样/异构设备条件与 fallback 分解。它只消除因预猜验证结果错误而产生的 backbone fallback，不保证分支预计算免费、所有 batch/SLO 加速或实现已由第三方复现。

- `SF-2026-ARXIV-2605-07698`（Status: Theoretical / Experimental）：[exact-v1](https://arxiv.org/html/2605.07698v1) 支持 future-validity、Doob transform、TV bound 与受限 grammar 实验；一般 CFG 的 exact validity 为 #P-hard，近似函数不自动保持目标条件分布。

- **Ceiling-Clipped Acceptance Histograms — Experimental**：[exact-v1](https://arxiv.org/html/2608.30427v1)§3、§4.1、§5.5、§7.2仅支持接受长度的上限删失、双向horizon改变与重测职责。anchor和proposal计数、EOS过滤、近似相同均值与浮点tie须分开；正文不采用附录A6的普遍保证、硬件条件不明的加速或无条件exactness。

- ReTrace（Status: Experimental）：[exact-v1 PDF](https://arxiv.org/pdf/2608.29748v1)第3–6页支持上一轮verification辅助特征参与下一轮draft、位置对齐与有限轮次状态的设计；正文只吸收proposal条件与target提交状态分离。Dense/low-rank实验不互相替代，不据此主张可以复用错误prefix KV或任意并发下都加速。

- `SF-2026-ARXIV-2602-05145`（TIDE；Status: Experimental）：exact-v1 的 §3.1 定义从 target serving
  hidden states 复用训练信号、解耦 inference/training 及 runtime activation gate；§A.4 披露 heterogeneous GPU
  evaluation configuration；§6 不证明线上训练在任意 workload、隐私边界或 GPU 配置下都值得启用。
  https://arxiv.org/html/2602.05145v1
- `SF-2026-ARXIV-2602-06932`（Aurora；Status: Experimental）：exact-v1 的 §3.1 定义 dedicated
  asynchronous training server、on-policy serving traces、GPU-aware RPC 与 draft synchronization；Evaluation=
  `Not Disclosed — exact-v1 packet 未提供独立 Evaluation locator`；§7 不证明持续更新可避免 domain shift、
  revision staleness 或生产 rollback 风险。https://arxiv.org/html/2602.06932v1

- Block Drafting Information Floor（realized-prefix information 与 model gap 分解；Status: Experimental）：
  https://arxiv.org/abs/2608.27339v1
  - 证据边界：论文给出特定 target/domain/draft interface 下的分析与实验；information floor 不构成跨模型接受率
    常数，单 token probe 也不等于端到端更快。

- AsymSpec（full-context drafter + compressed-context verifier；Status: Experimental）：
  https://arxiv.org/abs/2608.26004v1
  - 证据边界：论文结果绑定所披露的 Qwen3-32B、vLLM、任务与确定性设置；该路线改变 verifier
    条件，不能被描述为经典 exact speculative decoding 的无损替代。

- DraftExpert（MoE target-expert expansion-aware drafting 与 prefetch；Status: Experimental）：https://arxiv.org/html/2607.24434v1

- Functional Reconstruction for MLA Draft Models（转换后的 draft 以 target acceptance 对齐功能，而不只做 KV/weight reconstruction；Status: Experimental）:
  https://arxiv.org/abs/2607.27269v1

- MemSpec（edge draft residency 与 adaptive scheduling；Status: Experimental）: https://arxiv.org/abs/2608.10362

- SGLang parallel speculative decoding roadmap（revision-sensitive design evidence）:
  https://github.com/sgl-project/sglang/issues/27462

- Domino（parallel proposal 的 causal correction；Status: Experimental）: https://arxiv.org/abs/2605.29707
- DARTree（depth-wise causal correction + deferred tree pruning；No Change / Experimental evidence）:
  https://arxiv.org/abs/2608.13524
- Draft-OPD（drafter on-policy distribution；Status: Experimental）: https://arxiv.org/abs/2605.29343

- MARS（same-backbone masked multi-token proposal；Status: Experimental）: https://arxiv.org/abs/2604.07023

Primary-source 校验入口：

- Fast Inference from Transformers via Speculative Decoding: https://arxiv.org/abs/2211.17192
- Accelerating Large Language Model Decoding with Speculative Sampling: https://arxiv.org/abs/2302.01318
- Revisiting Lossy Verification in Speculative Decoding:
  https://arxiv.org/abs/2607.26627
- DSpark: Dynamically Optimized Speculative Parallel Drafting for LLM Inference: https://arxiv.org/abs/2607.05147v1
- SPORK（read-only action speculation；Status: Experimental；write/non-idempotent tools 不在证据边界内）: https://arxiv.org/abs/2607.03333v1
- EAGLE-3: https://arxiv.org/abs/2503.01840
- SGLang Multiple Token Prediction: https://www.lmsys.org/blog/2025-07-17-mtp/
- SpecForge: https://www.lmsys.org/blog/2025-07-25-spec-forge/
- SpecBundle / SpecForge v0.2: https://www.lmsys.org/blog/2025-12-23-spec-bundle-phase-1/
- FlexSpec（Status: Experimental；edge/cloud reusable draft 与 network-aware verify control）:
  https://arxiv.org/abs/2601.00644
- TreeWY（GDN accepted-state reconstruction；Status: Experimental）:
  https://arxiv.org/abs/2608.20961
- DFlash（target-conditioned diffusion drafter + exact verification；Status: Experimental）: https://arxiv.org/abs/2602.06036
- LK Losses（acceptance-aligned drafter objective；Status: Experimental）:
  https://arxiv.org/abs/2602.23881
- Efficient Training-Free Multi-Token Prediction via Embedding-Space Probing（Status: Experimental）:
  https://arxiv.org/abs/2603.17942
- TAPS（Status: Experimental；workload-specific proposal artifacts 与 lossless tree composition）:
  https://arxiv.org/abs/2603.27027
- VIA-SD（Status: Experimental；routed intermediate verifier ownership）:
  https://arxiv.org/abs/2606.12243
- Bebop / MTP with Rejection Sampling（Status: Experimental；distribution-aligned MTP proposal）:
  https://arxiv.org/abs/2606.12370
- Self-speculative tool prediction（dual-mode Agent、shared prefix state；Status: Experimental）:
  https://arxiv.org/abs/2607.25816v1
- AngelSpec（workload-specific proposal artifacts 与 batch-level verification budget；Status: Experimental）:
  https://arxiv.org/abs/2607.25852v1

本轮 Review 补充了 greedy verification、distribution-preserving sampling 与 lossy
verification 的边界，并补入 EAGLE-3→MTP→SpecForge→SpecBundle 的 artifact evolution。
候选生成机制、verification contract 与 runtime scheduling 仍保持分层；2026 论文的 taxonomy、
动态 verify policy 与 benchmark 保持 `Status: Experimental`，只用于验证 matched-policy
baseline、capacity-aware verification 与 network-aware fallback 三项长期原则。

- Oilbird（verifier-state semantic draft retrieval；Status: Experimental）:
  https://arxiv.org/abs/2608.03839

### Daily integration evidence trace

- `2026-05-05 / SF-COMPONENT-AWARE-SELF-SPECULATION` — exact-v1 `arXiv:2605.01106v1`；正文只吸收 component topology 与多状态原子 rollback 的设计约束，不把组件存在写成可用 draft path 的充分条件。

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22840`：旧泛Source定位仅保provenance；本次Jun23补查已在exact-vs-response总结后/自检前实际采用近似三route与失败权限边界，原错误费用数字/概率上界不采用。PRE后真实保存，写后状态以本日canonical后到记录为准，不由本注预签。

#### Source-specific Review notes

- SF-2026-ARXIV-2606-24957: `arXiv:2606.24957v1`; exact-v1 URL=`https://arxiv.org/html/2606.24957v1`; Method=`https://arxiv.org/html/2606.24957v1 — §3 Observation; 4 Dustin Sparse Verification`; Evaluation=`https://arxiv.org/html/2606.24957v1 — §5 Experiment; Accuracy and End-to-End Decode Throughput`; Non-proof=`静态/动态 budget、memory capacity、SRH identification 与 configuration search 有成本；模型/任务迁移、低 ARR 或长尾输入应回退 dense target attention。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`
- SF-2026-ARXIV-2606-25091: `arXiv:2606.25091v1`; exact-v1 URL=`https://arxiv.org/html/2606.25091v1`; Method=`https://arxiv.org/html/2606.25091v1 — §II Background and Setting; III Gain Window`; Evaluation=`https://arxiv.org/html/2606.25091v1 — §III-A/B/C comparisons; IV Pipelining`; Non-proof=`这是 closed-form position analysis，不是广泛实测；closed API 无 verifier-only interface 时不可部署，WAN RTT 越界应回退 cloud AR 或 colocated SD。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`
- SF-2026-ARXIV-2606-25097: `arXiv:2606.25097v1`; exact-v1 URL=`https://arxiv.org/html/2606.25097v1`; Method=`https://arxiv.org/html/2606.25097v1 — §3 Methods; Serving-stack Configuration; TAIS Screen`; Evaluation=`https://arxiv.org/html/2606.25097v1 — §4 Results; E0/E1/E2/E5; B Reproducibility`; Non-proof=`证据绑定列出的 Llama target/draft、<=4,006 samples、temperature/framework 与非 tree-speculation 配置；无 matched arm 的 70B probe 不能算 TAIS pass。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-DFLARE-DIFFUSION-SPECULATION:start -->
- `SF-DFLARE-DIFFUSION-SPECULATION` — Daily `2026-06-02`；primary `arXiv:2606.02091v1`；Books review `books-review:SF-DFLARE-DIFFUSION-SPECULATION`。

  **已吸收的语义增量：** 增加 per-draft-layer target-feature fusion 作为扩大 draft capacity 的机制与成本。
<!-- daily-books-trace:SF-DFLARE-DIFFUSION-SPECULATION:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-18967:start -->
- `SF-2026-ARXIV-2606-18967` — Daily `2026-06-18`；primary `arXiv:2606.18967v1`；Books review `books-review:SF-2026-ARXIV-2606-18967`。

  **已吸收的语义增量：** RL rollout 的 draft policy 可由当前 policy 自身派生，但 acceptance、KV/state rollback 与训练版本 identity 必须共同绑定，避免把 serving speculation 当成离策略数据复用。
<!-- daily-books-trace:SF-2026-ARXIV-2606-18967:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-19755:start -->
- `SF-2026-ARXIV-2606-19755` — Daily `2026-06-19`；primary `arXiv:2606.19755v1`；Books review `books-review:SF-2026-ARXIV-2606-19755`。

  **本日已核采用边界：** `SafeSpec: Fast and Safe LLM via Dynamic Reflective Sampling`归属`INFER-SPECULATIVE-DECODING`；draft为segment，同targetforward的boundary安全probe与末端quality分读，风险改变rollback/reflection/多候选路径，非ratio无损。旧‘外部guard仍作已实现fallback’归因撤回，A9只是另baseline；外guard须工程另实现验收，generation回滚非effect撤销。旧Daily字段仅历史追溯，不证明本窗日期或旧归因正确；必要/差额见本日A63/sole§97。
<!-- daily-books-trace:SF-2026-ARXIV-2606-19755:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-31315:start -->
- `SF-2026-ARXIV-2606-31315` — Daily `2026-07-01`；primary `arXiv:2606.31315v1`；Books review `books-review:SF-2026-ARXIV-2606-31315`。

  **已吸收的语义增量：** 新增证据边界：固定 verify length 在 acceptance 分布稳定时简单，但不同输入的可安全推进深度不同。输入级 controller 可从当前 hidden state 选择局部候选 block size，再交给 target 做原有 verification；它不改变 correctness owner，却新增离线 label search、predictor drift、版本绑定与 batch opportunity-cost accounting。 该 delta 已进入 `books/part-05-inference-system/48-speculative-decoding.md#L215`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2606-31315:end -->

<!-- daily-books-trace:SF-2026-AGENTSPEC:start -->
- `SF-2026-AGENTSPEC` — Daily `2026-08-26`；primary `arXiv:2608.24004v1`；Books review `books-review:SF-2026-AGENTSPEC`。

  **已吸收的语义增量：** 新增 workflow block hint 与 dynamic proposal budget，并明确 target authority 和无 hint fallback。
<!-- daily-books-trace:SF-2026-AGENTSPEC:end -->

<!-- daily-books-trace:SF-2026-RESISPEC:start -->
- `SF-2026-RESISPEC` — Daily `2026-08-26`；primary `arXiv:2608.24411v1`；Books review `books-review:SF-2026-RESISPEC`。

  **已吸收的语义增量：** 新增 residual shaping 的分布契约、数值代价及与 workflow drafting 的正交关系。
<!-- daily-books-trace:SF-2026-RESISPEC:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-03333:start -->
- `SF-2026-ARXIV-2607-03333` — Daily `2026-07-07`；primary `arXiv:2607.03333v1`；Books review `books-review:SF-2026-ARXIV-2607-03333`。

  **已吸收的语义增量：** 新增证据边界：Token speculation can be layered with read-only action speculation: fork the main model from shared prefix KV, confidence-gate an early tool probe, execute only read-only calls, and admit the observation only after exact final action match. The main action retains commit authority; mismatches use serial fallback, while verified rejected-prefix tokens may be reused as ordinary draft. This spends probe compute and read traffic and adds calibration, cancellation and side-effect boundaries. 该 delta 已进入 `books/part-05-inference-system/48-speculative-decoding.md#L510`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-03333:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-24434:start -->
- `SF-2026-ARXIV-2607-24434` — Daily `2026-07-28`；primary `arXiv:2607.24434v1`；Books review `books-review:SF-2026-ARXIV-2607-24434`。

  **已吸收的语义增量：** 新增证据边界：Direct Evolution: self-speculation optimized for acceptance -> include target-expert expansion/residency cost -> fixed-footprint draft expert + expansion-aware truncation -> exact target verification and token/KV commit. 该 delta 已进入 `books/part-05-inference-system/48-speculative-decoding.md#L548`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-24434:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607.25816:start -->
- `SF-2026-ARXIV-2607.25816` — Daily `2026-07-29`；primary `arXiv:2607.25816v1`；Books review `books-review:SF-2026-ARXIV-2607.25816`。

  **已吸收的语义增量：** 新增证据边界：Direct Evolution: separate tool-call predictor -> same-model speculative mode -> self-rollout targets -> joint agent/speculator optimization with canonical commit. 该 delta 已进入 `books/part-05-inference-system/48-speculative-decoding.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607.25816:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607.25852:start -->
- `SF-2026-ARXIV-2607.25852` — Daily `2026-07-29`；primary `arXiv:2607.25852v1`；Books review `books-review:SF-2026-ARXIV-2607.25852`。

  **已吸收的语义增量：** 新增证据边界：Direct Evolution: universal drafter + fixed verify length -> workload-specialized proposal structures -> batch-level utility/cost allocation -> exact target verification. 该 delta 已进入 `books/part-05-inference-system/48-speculative-decoding.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607.25852:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607.27269:start -->
- `SF-2026-ARXIV-2607.27269` — Daily `2026-07-31`；primary `arXiv:2607.27269v1`；Books review `books-review:SF-2026-ARXIV-2607.27269`。

  **已吸收的语义增量：** 新增证据边界：Functional reconstruction trains an MLA-compatible draft path to preserve target-relevant behavior rather than merely reconstruct KV tensors. Better functional alignment can raise accepted progress, but still requires exact target verification and adds target-specific coupling. 该 delta 已进入 `books/part-05-inference-system/48-speculative-decoding.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607.27269:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-10362:start -->
- `SF-2026-ARXIV-2608-10362` — Daily `2026-08-12`；primary `arXiv:2608.10362v1`；Books review `books-review:SF-2026-ARXIV-2608-10362`。

  **已吸收的语义增量：** MemSpec 将 draft 选择与 draft residency 分离：轻量 predictor 估计阶段性 draft 效果，memory-aware scheduler 提前维护 resident working set，避免 edge device 上的 reactive model load。Jetson Orin Nano 结果只支持给定 draft pool 与内存压力；预测失误和模型切换竞争可能吞掉 speculative gain。
<!-- daily-books-trace:SF-2026-ARXIV-2608-10362:end -->

<!-- daily-books-trace:SF-2026-ASYMSPEC:start -->
- `SF-2026-ASYMSPEC` — Daily `2026-08-27`；primary `arXiv:2608.26004v1`；Books review `books-review:SF-2026-ASYMSPEC`。

  **已吸收的语义增量：** 当前书稿 diff 已把以下长期机制写入该 owner：让轻量 drafter 读 full context、large verifier 读 compressed view，以 contrastive delta-fusion 和 divergence-aware acceptance gate 传递被压缩信号；并保留边界：只在特定确定性设置验证；不是 token-exact 的普通 SD 等价保证，压缩器与 verifier drift 仍可能失效。 相邻章节对读：books/part-05-inference-system/47-pagedattention.md#L119;books/part-05-inference-system/49-tensorrt-llm.md#L735。PagedAttention 拥有 KV storage，Execution Engine 拥有 compiled runtime；draft/verify acceptance semantics 属于 Speculative Decoding。
<!-- daily-books-trace:SF-2026-ASYMSPEC:end -->

<!-- daily-books-trace:SF-2026-BLOCK-DRAFTING-FLOOR:start -->
- `SF-2026-BLOCK-DRAFTING-FLOOR` — Daily `2026-08-28`；primary `arXiv:2608.27339v1`；Books review `books-review:SF-2026-BLOCK-DRAFTING-FLOOR`。

  **已吸收的语义增量：** 补足 information floor 与 model gap 的诊断分解。
<!-- daily-books-trace:SF-2026-BLOCK-DRAFTING-FLOOR:end -->

- `SF-2026-ARXIV-2601-09083` — Daily `2026-01-16`；[exact-v1](https://arxiv.org/html/2601.09083v1)，必要原段见本日PRIMARY/EVIDENCE。6分历史RL substring-tree/current-policy verification具体gap深入；同group更新与idle runahead discarded分开。§4.1实际配置不含runahead，4.2模拟非E2E；随机acceptance/residual实现未完整披露，不授distribution guarantee，成本与普通decode退路相邻。root必要源/owner写前通过，root actual正文/邻接与末注POST通过，锁释放；未运行artifact或复现。

- `SF-2026-ARXIV-2601-09212` — Daily `2026-01-16`；[exact-v1](https://arxiv.org/html/2601.09212v1)。6分 position-decaying relaxed acceptance/residual 具体差额深入；Theorem2/Proposition1 与 Appendix F 条件、COCO/config/质量反侧已由 root 必要原源与 owner 写前复核通过。固定接受函数下的上界最小化不授整序列全局最优，平均 TV 不授 every-prefix 条件，late ω<1 不自动满足经典规则下界。正文两段保留有损合同、完整成本与 exact fallback；root 非作者实际正文/邻接与末注 POST 通过，窄锁释放，未运行实现或复现。

- `SF-2026-ARXIV-2602-15318` — Daily `2026-02-19`；[Sparrow exact-v1](https://arxiv.org/html/2602.15318v1) §2–4/Table2/5/6、§6。2+2+2=6，训练visual bridge/递归MTP与推理text-hidden分离差额深入；Table6 Qwen2.5VL7B/A800长序列恢复不授全部长度胜出，短3.82→3.79反侧保留。Table2 LLaVA7B/L20四video任务temp0 DSR2.82/ESR1.93，prefill与feature接口成本近正文，不授lossless实现已核、全任务质量/并发SLO。root必要源/实际48及47/49邻接PRE通过并授窄锁；root已实际核两段正文、完整邻接及末注，非作者POST通过，窄锁释放；未核代码或复现，未授日级Gate。

- `SF-2026-ARXIV-2602-16052` — Daily `2026-02-20`；[MoE-Spec exact-v1](https://arxiv.org/html/2602.16052v1) §3.1–3.3、§4、§6 与 Appendix A–C 必要预算/实现反侧。正文区分等权 tree-wide budget 的 truncation/substitution 与原 target exactness，并与已有 position-weighted selector 连续比较；质量容忍度、q=1 偏差、选择成本和 oracle 非部署性保留。root 非作者 PRE 与实际正文/完整邻接/末注 POST 通过，窄锁释放；未核 artifact 或复现，不授日级完成。

- `SF-2026-ARXIV-2602-12957` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12957v1) 必要方法、关键评价与直接限制；2+1+2=5，实际 owner 差额定点深入。只采用正文条件机制与明确有限适用范围，不授随机采样 exactness、全页质量或全流程加速保证；root 必要原源/actual owner PRE 通过并授窄锁，作者正文/完整邻接已顺读，root 非作者实际正文/完整邻接/末注 POST 通过，窄锁释放；未核 artifact 或复现，非日级 Gate。

- `SF-2026-ARXIV-2602-16961` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.16961v1) §3–6、AppendixC/D必要证明与Eq27–29；2+2+2=6，选中IID路径分布差额/中心tie反側深入；不授greedy全局最优、ties未统一全域exact recipe或更长接受必更快；反侧、额外成本与原方案回退近正文。root必要原源/actual owner PRE通过；作者正文/完整邻接及末注已顺读，root非作者实际正文/完整邻接及末注POST通过，窄锁释放；未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2603-17942` — Daily2026-03-20补03-19；[v1](https://arxiv.org/html/2603.17942v1)§2–4.4/A/E/F/G.3与[v2](https://arxiv.org/html/2603.17942v2)受影响§3.1/§4/A。仅promptmean/生成EMA的maskproposal及staticmask/PID预算边界，不采错误norm inequality所授cosine定理、全stochastic exactness或通用speedup；版本间A100/H100计时分开，复制任务/naive反退/全fee保留，未核代码或复现。

- `SF-2026-ARXIV-2603-19133` — [PicoSpec exact-v1](https://arxiv.org/html/2603.19133v1) §3.1–3.4/§4.1–4.4/Tables1–4；仅分离候选概率上行/拒绝分布下行与完整残余校正接口。Top-K尾部保证缺失、EL/bonus口径、吞吐/TPOT分母与未披露网络/采样/长度/并发限制保留；不授exact压缩、WAN免疫或最差性能界，未核实现/复现。

- `SF-2026-ARXIV-2610-12570` — Daily2026-10-13；[DCOCO exact-v1](https://arxiv.org/html/2610.12570v1)§3–5/全部必要eq、AppA/B/C/G与Table10负侧，2+2+2=6，proposal/sampling correctness受影响深入。保parallel K²score/轻prefixwalk、确定proposal point-mass accept=q与排除draft residual，训练softmax非proposal。B200十suite平均非每suite最佳，Llama MBPP/LCB反退、训练/长度预算差和含prefill request-rate保留。root必要Source/实际owner/邻接及PRE独核通过，today_institutions已按窄锁写入，作者顺读正文/完整局部邻接与本注；root已实际读正文/完整局部邻接和本注非writer POST通过，六owner窄锁释放；不授DAY。未核代码、复现或生产SLO。

- `SF-2026-ARXIV-2604-12989` — Daily2026-04-16补Apr15，supp_apr16_author；[exact-v1](https://arxiv.org/html/2604.12989v1)§3–5/Prop1–3/§4.4/Tables1–2，2+2+2=6，onepass边际Q surrogate与target-own-token treewalk具体owner差额深入。proxy最优非真实target最优，depth/ancestor/bonus/acceptedpath-KV分账；逐人口bestB非部署策略与整树/compact费用近正文，不授任意backend exactness/SLO。reader R40必要Source/R28 date/R44逐字PRE及R47实际两段、完整邻接与本人注POST通过；作者仅同步本人末注并实际读回，未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-17397` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17397v1) §2–5/Eq1/T1–2，2+2+2=6，continuousblock quality arbitration/decoder rollback与双历史分责gap深入。非exactrejection/跨modelKVcopy；force-reject+random .0771与ours.0773及表/正文锚定口径冲突，2A6000/BF16/质量proxy和全部费用保报告，不授98%全质量/targetcache实现。root必要Source/逐字PRE及指定位置通过并授窄lease，作者已写并顺读完整邻接；root实际非writer正文/完整邻接/本人注POST通过，lease释放，作者仅行政同步并实读回；不授复现或DAY。

- `SF-2026-ARXIV-2604-17701` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17701v1)必要Source与本日SUP有效，2+2+2=6，具体接口差额必要深入。采用上述受限机制，不授完整概率路径等价、语义真值、全任务质量或服务SLO；支持、反侧与全费近正文。root实际owner/逐字PRE、保存正文完整两侧及本人注POST均通过，窄lease释放；作者仅行政同步并实际读回。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2610-20503` — Daily2026-10-16，live_oct16_author；[ReaDy exact-v1](https://arxiv.org/html/2610.20503v1) §2–4.4/§6，2+2+2=6，因新增 committed-recurrent-state query 接口必要深入。逐位置learned query/低秩reader/residual不推进target，不恢复future writes；5.68%是对no-state FT的局部TPS对照，7.97%还含继续适配，原文未充分证明两者完整训练预算严格相等；singleB200/Qwen3.8-27B/BF16/concurrency1/greedy/block7/max1024及排Prefill口径保正文，不授随机采样、全cache恒定或生产SLO。reader实际必要Source/具体owner/逐字PRE通过，root只授本两段与本注窄lease；作者保存后顺读正文完整局部与本注，reader实际两段/完整邻接及本注差额POST通过，root已接纳并释放窄lease；作者仅行政同步并实读回。未核代码或复现，不授DAY。

- `SF-2026-ARXIV-2610-20392` — Daily2026-10-16窗10-15；[exact-v1](https://arxiv.org/html/2610.20392v1)必要Source及采用/反侧见本日LIVE A7–8与R10/root具名层，2+2+2=6，具体owner差额深入。仅本轮两段的受限接口与理论边界，全部费用及旧路径近正文，不授通用加速/质量、代码核验或复现。reader A8/R15逐字PRE通过，root授指定两段/heading与本人注窄lease；作者已保存并实际读回，独立reader R17实际正文、完整邻接与本人注POST通过，root已释放指定窄lease；作者仅行政同步并实际读回，不授DAY。

- `SF-2025-ARXIV-2507-01449` — Daily2025-07-04补Jul3；Noether，[LogitSpec exact-v1](https://arxiv.org/html/2507.01449v1)§3–6/T1–4/AppB/C/D，2+1+2=5，proposal/verification边界必要深入。采用当前last-logit next-next扩n-gram键及有限树/hash成本，不授未来真实分布、随机采样exactness、全任务加速或服务SLO；Table3实现混杂与retrieval-match非acceptance保报告。未看图像素/核代码/复现。Ohm4实际Source/5分/逐字PRE通过，root已授RACER独立14885 marker后/HSD前指定单段及本人一注；作者已按许可实际保存，Ohm37已一次实际非writer完整新增/完整两侧/本人及前注POST通过，按root本次授权实际整合生效并释放该指定窄位；仅同步已发生事实，不授DAY。

- `SF-2025-ARXIV-2508-21706` — Godel，Daily2025-09-02补Sep01；[exact-v1](https://arxiv.org/html/2508.21706v1)§3–7/Tables1–3必要实际，2+2+2=6，只采用host-KV CPU chunk验证/draft KV按batch异构驻留/k选择耦合。保大batch假设、mask表达未闭、CPU/DRAM与memory优化混杂、估计子项误差/长k反退和全部profile/执行/搬移费用，不授代码exactness、全局凸最优、吞吐普效/生产SLO/质量或总费保证；未看像素/核实现或复现。Newton27实际Source/具体owner/本逐字PRE通过，root已协调SpecStream完整两段/33184 inline后、drafter标题前一段/独立marker/本人注；已按稿保存，Newton30已一次实际完整新增/完整两侧/本人注非writer POST通过，按协调规则生效并释放本精确位，不授整日DAY。

- `SF-2026-ARXIV-2605-19893` — May21补May20发现对05-20既有exact-v1归因的局部纠错；[SpecSA§3–7](https://arxiv.org/html/2605.19893v1)区分union-load/query mask的strict重排与共享/跨层索引近似，修正原‘定位分歧并减少验证positions’误述。原候选归属/评分不搬；H100 PCIe、1.2B NSA/ChildrenStories与1B四任务边界保留，不采通用target-law或生产收益；root一次必要Source/PRE及R8非writer实际两新增、完整两侧和本注POST通过，指定窄位生效释放。未运行代码或复现。
- `SF-2026-ARXIV-2610-28619` — Daily2026-10-22，[exact-v1](https://arxiv.org/html/2610.28619v1)§3–6/C–D必要域，2+1+2=5，抽样前选horizon正确性差额深入。仅采用fair-bit反例及探索/删失边界；保no-KV/单次unseeded、fixed非最优搜索、plain子集与摘要聚合口径限制，不采用加速/普遍no-regret或实现exactness。作者B1与reader R13 Source/owner/PRE通过，实际写后另见当日REVIEW；未复现。
- `SF-2026-ARXIV-2610-28500` — Daily2026-10-22，[exact-v1](https://arxiv.org/html/2610.28500v1)§3–5/Alg1/A–D必要域，2+2+2=6，语义commit/因果KV/pending差额深入。保hybrid非lossless、spec-only仅重训本checkpoint greedy、完整训练费及量化/graph冷启动/拒绝退幅，不采相乘加速或原checkpoint随机分布保持。作者B2与reader R18 Source/owner/PRE通过；实际写后另见当日REVIEW，未核artifact或复现。
- `SF-2026-ARXIV-2610-27815` — Daily2026-10-22，[ProVe exact-v1 PDF](https://arxiv.org/pdf/2610.27815v1)§2–4/A/D/E必要域，2+1+2=5，cut-only与self-verification角色边界深入。保 BF16 已见轨迹分歧、随机采样未实现、两GPU型号未披露及全部训练/验证/状态费用，不采用宣传倍率或生产SLO。作者E2与reader R41条件Source/owner/PRE通过，正文落实已知反侧；实际POST另见当日REVIEW，未核代码或复现。

- `SF-2026-ARXIV-2605-30852` — Daily2026-06-02补Jun01，jun02_supp_author_a；[SPD exact-v1](https://arxiv.org/html/2605.30852v1)§3/4.1–4.2/6，2+2+2=6，具体owner差额深入。复用root R52必要Source并实际消费原作者完整PRE/当前owner与完整直接两侧，root本轮R59重新授本单段/唯一marker/本人注。只采pre-step异深feature/已定cache资格与rollback分责；保v1无stage异步/未测真实墙钟、随机q/residual未闭及全部训练搬移调度费用，不采严格随机同分布实现或倍率，未核代码/复现。当前abs为Jul27 v3，摘要已报告墙钟结果；属窗外具名cue，不由v1否定新实现或迁日采用该数。root已批准正文单句明确“该v1”的历史适用范围。作者已实际保存并完整局部自读，root R60唯一非writer POST已通过生效释放；仅行政同步及范围澄清，不第三Source/全套POST，不预DAY。

- `SF-2026-ARXIV-2606-04446` — supp_20260605_author，Daily2026-06-05补Jun04；[D²SD exact-v1](https://arxiv.org/html/2606.04446v1) §1–4/Eq1–7/T1–7/F1–2说明/§6必要，正式2+2+2=6。仅并行block预测拒绝位置重锚→variable-prefix训练匹配/共享prefix候选预算；confidence-bin非条件hazard/完整拒绝后验，原前缀未提交，target逐路径verify仍必要。保T6训练适配与放置分责/T7三级α增反降速/GPT sampling局部慢、训练权重/KV/topK-mask/graph/verify全费及短block/固定树/单drafter/target-only退路。完整dependent sampling/residual/KV提交回滚协议未闭，不授随机无损/并发/SLO；未核图像素/代码/checkpoint或复现。reader R109–110首次必要/6分/actual Ch48小gap与原两段PRE逐字通过无修句；root本轮fresh双锚新窄授后A111按原稿真实SAVE于渐进tree完整段后/来源异质性完整段前（正文位于Review notes之前），本人单注在true-H2 Review notes下；reader R111唯一非writer actualPOST已通过，整合生效/指定窄位释放，新增I23＋旧Kimi1合24；本注只行政同步，不授DAY。

- `SF-2026-ARXIV-2610-31819` — Daily2026-10-27，exact-v1 §3–4/6必要，2+2+2=6；仅denoising effort×acceptleniency联合observed frontier/变化prefix的consumer控制。保TV非task、EOS/长度、不同drafter训练/可multiK资格与全费；未采用Prop2整block lossless/全部F速度配置或已实现动态路由，未核全证明/源码/复现。

- `SF-2025-ARXIV-2510-15312` — Daily2025-10-21补Oct20；Lorentz R14首次exact-v1§3.2–4/4.1/4.3–5，writer核§3.4拒稿子段仅重新提案，2+2+2=6，图驻留/候选资格差额深入。保Qualcomm12/16/24GB、QNN/mllm、Qwen0.5/1.5B及Llama3.2-3B、CPU/GPU敏感算子、profile贪心与额外校准/状态费用；不采无条件随机采样精确性或SLO，未核实现/复现。

- `SF-2025-ARXIV-2510-22876`：Daily2025-10-29补窗；复用sole精确v1必要及R47实际owner差额，未核实现或复现。异长矩形layout的padding/position/cache/bonus联合物化，7分设计修正深入而不照未闭recipe。


- `SF-2026-ARXIV-2610-34103` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.34103v1)首次独立必要/准入2+2+2=6/日期通过，author核§4拟采机制与Ch48 actualowner/邻接。仅target派生结构gate、冻结latency MLP/自产response CE联合选择与physicaldense恢复。G未披露架构样本数/划分/heldout误差及测量context/batch/dtype/runtime，不能称predictor已校准；固定5layer跨target、ShortGPT ratio sweep非随机NAS，Sheared不配size/预训，Qwen3 roleplay1.00不授全域加速。CE/predictor非overlap/globaloptimum/生产SLO，全造数/测量/搜索/训练费保；未核代码/复现。root授ServingArtifact标题后单段/note，真实SAVE/POST以后到记录为准。

- `SF-2026-ARXIV-2610-33379` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.33379v1) 2.2/3.1/B1/D1–3/greedy4.1/5/E1–5/F1–3/F6–7首次独立必要/date通过，2+2+2=6；author只3.1拟采/actualowner完整肩。仅LTRgreedy旧P verify+Ddraft丢Z前A保tail与conditionalcall界；O(W)仅uncachedrows，Nemotron2Bmask隔区/SetDLM三种row同position异visibility、maskKV非预测token/correction下call写cache。B1单调仅NFE非wall；finiteprecisiongreedy分轨，SetDLM5/1319与13/1319异输出同correctness非逐字等价。NemotronB32-v-QuadraticB8近maxrows非sameW，前10GSM8Ktest择B非独立dev；单A10080Gb1 NemotronBF16/SetFP32，wall含prefill排load/tokenize等、promptbootstrap。F2 proposalLoRA NFE少12%却wall1.749>1.698/throughputratio.978 CI[.969,.987]，sharedfinetunedckpt未release，不借潜在adapter移除授快。未采随机exactness/B2/anyorder/T1，未核代码/复现；root只授2609.23033后两段/note，actualPOST以后到记录为准。

- `SF-2025-ARXIV-2510-27641` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27641v1) §3 Alg1/3.3–3.5/Alg2与十轮实现脚注实际读，R153同版本全部必要/主表/AppA–C直接反侧复用，2+2+2=6，目标分布变更深入。保跨模型路由-v-既定sparse target融合、draft-v-target质量、两种attention算子差别、阈值不保证、PPL与端到端反退/全费；不补完整sampled校正/rollback或10K+生产。未核代码/复现，PRE/SAVE/fullselfread/solePOST以本日canonical实际层为准，仍Draft。

- `SF-2026-ARXIV-2611-02297` — Daily2026-11-04，exact-v1，2+2+2=6；消费root R114首次标准必要，未重复附件/源码或复现。仅relation singleton certainproposal/同maskedreference验证与逐token CPUahead状态接口；保非原LMvalid条件律、浮点近tie、finitebudget/真实意图/目标质量与Qwen3-8B单A6000/BF16/每rank八worker的host约7–8cores/8–10GiB及全费，不把ctxcap写固定I/O。root R130 actualowner/完整稿通过并窄授；作者已SAVE，actualPOST以后到本日REVIEW真实层为准，不预签。

- `SF-2026-ARXIV-2611-02846` — Daily2026-11-04（Nov03BJT）；[exact-v1](https://arxiv.org/html/2611.02846v1)，2+2+2=6。root R193首次必要/日期/actualowner及完整稿复用，仅采固定reference锚并行训练的三类history恢复/数值合同，surrogate非无偏AL、单步吞吐非同质量净费；作者不冒称重复Methods或核代码/复现，不授生产SLO。按已授一正文段+本人注真实SAVE并完整自读新增/两肩，实际POST以后到root真实记录为准，不预全日完成。

- `SF-2025-ARXIV-2511-01282` — Sagan，Daily2025-11-05补Nov04；[exact-v1](https://arxiv.org/html/2511.01282v1) §3–5/Eq1–7/Alg1全/T1必要，2+2+2=6，仅source-aware验证policy与prefix/feedback分责差额。保固定entropy阈值/最佳key失配、EMA竞争置零/过滤探索与空tree未闭、非greedy两token反侧/全链偏差、局部acceptance反退/仅Sum judge及全费。不采完整sampler/rollback recipe、无损/最优selector、≤1%真实error或生产净速；未核曲线像素/代码/全prompt或复现。全文PRE/真实SAVE/fullselfread/solePOST只据本日canonical后到真实层。

- `SF-2026-ARXIV-2611-00588` — Daily2026-11-04窗Nov03；[TVP exact-v1](https://arxiv.org/html/2611.00588v1)，2+2+2=6，本人唯一首次必要parts306–779 §3–5全core/主EAL下界proof，780–1064/1110–1625采用设置与直接反侧，A.1–3 1996–2349完整EAL换测度/两梯度/power规则，C2933–3020/D.1–2 3020–3129必要；未全A.4–6/全D表/代码或复现。仅TV本地undercoverage梯度与精确EAL prefix存活双饥饿、加性power surrogate分账；固定target/positive概率及tie次梯度、固定beta下界不授退火单调/有限参数全局最优或任意block verifier。BF16 AdamW、同target自产thinking数据匹配、有限FT三seed/多数单run和promptbootstrap、Eagle弱增量/短预算与反向退火反侧保；hardware/cardcount/完整GPUh/peak/$未披不补。全部target造数/hidden capture/全词表、LR/schedule训练与两model驻留/验证回归费保，单request tau/速度不授服务SLO。root实际Ch48 175–217/18810完整两肩并逐字PRE后仅授三句+新SF/本人注；真实SAVE/selfread交root唯一POST，未预I/DAY。

- `SF-2026-GOOGLE-FROZEN-NANO-MTP` — Daily2026-06-27补Jun26；[官方技术说明](https://research.google/blog/accelerating-gemini-nano-models-on-pixel-with-frozen-multi-token-prediction/)late-exit/frozen/zero-copy/real-world/future与脚注必要，2+2+2=6。仅冻结已部署target的head适配/targetKV读历史分责；保strictverify、未来leniency、50%基线口径差/费用未全披露与全费，不授任意sampling逐bit等价或普适设备收益，未核实现/复现。独立PRE/POST以后到真实记录为准。

- `SF-2026-ARXIV-2611-05345` — Daily2026-11-05窗Nov04，3+2+3=8；消费nov05_independent_slice S14首次必要exactv1 §3–6与S22实际owner/完整PRE。仅拒绝布局与后续数值KV身份；替换token在下一块slot0计算，保fixed-p非actual完整trajectorylaw、DS DeepSWE CI跨0/仅三行为比较、precision中介未独证及agreement/chain非墙钟。训练/target数据/验证全费，未核实现或复现；按solePRE窄SAVE，自读与actualPOST以后到真实记录为准。

- `SF-2026-ARXIV-2611-04055` — Daily2026-11-05窗Nov04；2+2+2=6；root R87 exactv1 §3/4.1–3/A3.2–3/A4.3/A5.7正确性与实际接口gap深入；三完整段保routerprobe成本、旧anchor+accepteddraft提交-v-新targetanchor、GDN因子/causalprefix/浮点界及pointmass-v-一般p-q采样规则，保decodeonly/微kernel非全链、batch反退与全费。作者实际读当前完整双肩及相邻交接接受唯一完整PRE；未核代码/实现或复现，窄SAVE/fullselfread后root sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-13017`：Daily2026-11-12，2+2+2=6/R74标准，仅factorized tree多未来耦合与mode分支的具体差额深入。保无tie下界条件/heap proxy非mixture概率、target-own-token/ancestor/commit、K×L实际工作、matched compute与bestbudget分开、BF16 near-tie与批量反侧及全费，不授bitexact或生产SLO；未核实现/复现。

- `SF-2026-ARXIV-2607-06763` — Daily2026-07-10补Jul09；exact-v1 PDF §3.2–3.4/4–6，2+2+2=6；root R10必要/必要页实际视核、R15具体owner/完整PRE通过。GDN三角验证与acceptedpath重建已有覆盖，只整合受限marginal-topK内AR prefix残差接口。保真实proposal/coupling、高τ反慢、单B200/batch1、候选外质量与全训练/prepare费，不授Eq12全树捷径、并发吞吐或任意采样保证；未核代码/复现。按窄授真实SAVE/fullselfread，actualPOST以后到root事实为准。
- `SF-2025-ARXIV-2511-20340` — Daily2025-11-27补Nov26，exact-v1 Sx3–4/A1–2/T1–6必要，2+2+2=6，仅context因果-vdraft位置双向/展开head gap深入。保四层/GroupRMS/分位LMhead、自蒸馏独立费与异人口、A800/precisionND/限制k基线、κ/roofline非实测与局部反侧；不采FA2永恒限制、随机sampling exact或连续服务SLO，未核code/复现；完整PRE/实际POST依本日后到。
- `SF-2026-ARXIV-2607-14647` — 2026-07-18遗漏补查，D-cut exact-v1：仅采用Appendix B中shifted score经事后K回流及causal frontier/history-fixed K两条非预见性路径；§2–4/App C–D限定deterministic/target-only实验。未声称通用RS或artifact已复现；same sole PRE/actualPOST只以本日REVIEW实际记录为准。

- `SF-2025-ARXIV-2512-08537` — Daily2025-12-11补Dec10，2+2+2=6；exact-v1 §4–6/必要S2.3/S3与soleR24/R25/R51复用，仅teacher→蒸馏target→entropy-gated连续feature draft身份差额深入。保FID/IS负侧、attention entropy非density、CD印式未闭和全部teacher/fake/draft费；不授原teacher lossless，未核实现/复现。PRE/SAVE/POST据实际。

- `SF-2025-ARXIV-2512-07503` — Daily2025-12-10补Dec09；原2+2+2=6，writer§145/soleR260 exact-v1 IV-A/B/式2–5/V-A/B/D–G/TI–X/caption/VI标准必要复用，soleIII-A/B/式6真实补读保。不因浮表要求全证明；仅Jacobi未commit后缀/选择后q与速度质量consumer gap深入。保五model/W/K/CFG、单GPU型号未披、TI/TIII/TIV质量退/JanusGeneval退/TIX非SJD++、TX逆比口径与全费。未核V-C像素/全所谓appendix/代码复现，不采通用精确/零损，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-14681` — Daily2025-12-18补Dec17；2+2+2=6，same sole R46标准/R74具体owner；只clean/noisy packed训练后target身份/greedy verification gap。保consistency+AR/two10k rounds、round2质量反退、KV/pseudoblock重验、A100/H200训练与B200roofline不拼及全费；不采原target/任意sampling lossless、Serving保证，未核实现/复现。完整PRE/SAVE/selfread/actualPOST依本日事实。

- `SF-2025-ARXIV-2512-14069` — Daily2025-12-18补Dec17；2+2+2=6，same sole原标准与固定SHA ec3cfa4cfd717683d5df5f30ab7cf10be96463c2当前evaluate_posterior必要层；writer§2/式1–10消费者，仅offline接受长度分布→continue/stop接口gap深入。保v1负概率反例/current剩余mass非历史映射、ShareGPT/EAGLE3/三个target/温度工作点与全部制标/部署费；不采无外推/exactness或通用净速，未复现。完整PRE/SAVE/selfread/actualPOST依本日事实。

- `SF-2025-ARXIV-2512-13194` — Daily2025-12-17补Dec16，2+1+2=5；R141/§120 exact-v1§3.1–3/4.1–3/T1–2/§5必要标准及实际law反侧，仅δ=β(1−maxp)→acceptance门/温度绑定gap深入。保单作者v1/Qwen332B-Eagle3/γ5/T.9/β.1、.55>.5过量反例、OpenQA未披配置/1563-v1395非γ5单block、吞吐18.12-vlatency4.08/GSM8K−.84pp/全费；不采exact/无损/普遍SLO，未核实现/复现，Source/PRE/SAVE/selfread/solePOST各按实际。

- `SF-2026-ARXIV-2611-18459` — Daily2026-11-17；exactv1§4–6/A/C/E1–3与§7有限必要，2+2+2=6，只失效KV在exact修复并行时proposal-vpromotion接口深入。保exactcomplete/step-role/hash/registered与scratch生命周期、TP1同block/bf16KV、bothcomplete/固定replay及transfer-vspec/普通请求反侧和全费，不冒实现复现或96GPU实测。PRE/SAVE/POST依真实后到层，不预I。

- `SF-2026-ARXIV-2611-18482` — Daily2026-11-17；exactv1§4–6/C1/D1–3/E1必要，2+2+2=6，仅target固定prefix含/去模态敏感性→训练credit输入差额深入。保combined门非单项因果、target再生成/双评分全费、video稀疏accept升速退/同train支持与并发/层tap反侧，不冒源码/复现/目标真值或全服务SLO。PRE/SAVE/POST依真实后到层，不预I。

- `SF-2026-ARXIV-2609-09166` — Daily 2026-09-11 补 09-10；[exact v1](https://arxiv.org/html/2609.09166v1) §2.2、§3.1–3.2、§4/T1–2/F3–4。只写共同区/独有区的 exact residual 权责及有界候选的回退；链路与模型结果限作者条件，未核实现或复现。
