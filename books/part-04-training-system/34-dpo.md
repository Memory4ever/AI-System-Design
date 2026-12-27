# 第34章 DPO

**Knowledge Tree:** Part IV Training System：模型能力如何产生
**Stable Knowledge Node ID:** `TRAIN-DPO`
**Legacy Chapter:** Ch30
**Status:** 本版定稿

**Roadmap Intent:** 直接偏好优化如何绕过显式奖励模型。

## 本章要回答的问题

RLHF 已经收集 chosen/rejected pairs，为什么一定要先训练 Reward Model，再通过 PPO/GRPO rollout 优化 policy？能否从 KL-constrained reward optimization 推导一个直接作用于 preference pairs 的分类 loss？DPO 移除了哪些系统状态，又保留了哪些假设？

上一章 [GRPO](./33-grpo.md) 用生成该批 rollout 的策略版本采同题候选，消费它的更新方可能已前进到新版本。本章换一项约束：假设已归档了同一订单的两条回答，人工已经确定“说明剩 1 件且满足规则”优于“只报可以放行”。这回不必让正在训练的策略重新生成这两句，也不必先拟合一台评分器；两侧都固定为训练输入，比较策略和冻结参考对已有回答给出的序列概率。但如果归档从来没有“规则缺失时追问”的比较，多跑几轮原 pairs 不会凭空提供这份监督。DPO 是把在线探索成本换成离线数据覆盖要求的条件分支，不是 GRPO 的下一代。

本章的核心判断是：**DPO 将 KL-constrained RLHF 的最优策略与 Bradley-Terry preference model 结合，把 reward difference 改写为 policy 相对 reference policy 的 log-probability difference，从而直接用离线 preference pairs 更新模型。**它移除显式 Reward Model 和 on-policy rollout loop，但没有移除 preference data、reference constraint、distribution shift 或 objective bias。

本章使用 `x` 表示 prompt，`y_w`、`y_l` 表示 chosen 与 rejected response，`pi_theta` 表示待训练 policy，`pi_ref` 表示 frozen reference policy，`beta` 表示 DPO preference-logit scaling / KL trade-off 参数。

顺着[最优策略下的概率关系](#kl-constrained-最优策略)，可以看出同一 prompt 的归一常数为何在[两侧分差](#从-reward-difference-到-policy-difference)里消失；再用[小例](#一个-pair-loss-小例子)跟两侧的 log-ratio 进入 loss，最后检查[较好的分差为何不保证 chosen 的概率提高](#chosen-probability-也可能下降)。更换 link、归约或多轮数据获取时，再进入相应分支；单 pair 不需要先读完这些扩展才能理解训练信号。

## 从 RLHF 的两阶段复杂度开始

经典 pipeline：

```text
preference pairs
-> train Reward Model
-> current policy rollouts
-> score rollouts
-> PPO/GRPO policy updates
```

它允许 policy 探索新 outputs，也需要多个模型、generation、reward evaluation 和版本同步。

若已有高质量离线 pairs，一个朴素替代是对 chosen 做 SFT：

```text
maximize log pi_theta(y_w | x)
```

只给“说明剩 1 件”的答案加似然，可以让它更常出现；但若两句都带有相同的放行措辞，另一句也可能跟着变得更常见。被舍弃的回答没有进入这次比较，SFT 并不直接要求两者拉开距离。反过来，即使给了胜负，模型也不知道评审究竟看中了依据还是篇幅。要学会区分这两种解释，还得靠数据中的对照。

DPO 的目标是同时使用 pair 两侧，又避免显式训练 reward 和在线 RL loop。

## KL-constrained 最优策略

第 31 章的抽象目标：

```text
max_pi E_(y ~ pi(.|x))[r(x,y)]
       - beta * KL(pi(.|x) || pi_ref(.|x))
```

对固定 prompt `x`，该目标的最优 policy 具有形式：

```text
pi_star(y|x)
= (1 / Z(x))
  * pi_ref(y|x)
  * exp(r(x,y) / beta)
```

其中 `Z(x)` 是对所有 responses 归一化的 partition function。反解 reward：

```text
r(x,y)
= beta * log(pi_star(y|x) / pi_ref(y|x))
  + beta * log Z(x)
```

对同一 prompt 比较两个 responses 时，`log Z(x)` 会相消。

这个闭式解不是额外的神经网络假设，而是目标本身的结构。令 `q(y|x)` 为上面的归一化分布，将 `log q = log pi_ref + r/beta - log Z` 代回原目标，可得：

```text
J(pi | x) = beta * log Z(x) - beta * KL(pi(.|x) || q(.|x))
```

固定 `x` 后第一项不随 `pi` 改变，第二项在 `pi=q` 时最大，因此得到 `pi_star`。这里要求 `beta>0`、`Z(x)` 有限，并只在 reference 支持的回答空间讨论有限 KL：reference 概率为零的位置不能凭这条推导获得新支持。实际神经 policy、有限离线 pairs 与非凸优化又未必能实现这份理想最优分布；下面把它用作 reward 的参数化，不把有限训练误写成已经解完原 RL 问题。

还有一层差别不来自优化不充分。若可选策略集合不包含这个理想分布，reward 加 KL 的目标会在可行集合内选一个最接近 `q` 的策略，而 DPO 在同一集合内选的是最能拟合成对偏好的策略。这两种“最接近”不必给出同一个解：[有限回答空间的反例](https://arxiv.org/html/2407.09072v1#S3.SS3)表明，即使 reward 已知、在同一受限集合内各自求到了最优，两者仍可能不同。这个反例不否定下面从最优策略推导偏好 logit 的代数关系；它说明换成受限模型族后，不能把 DPO 的 pair loss 当作原 reward 加 KL 目标的替代验收指标。<!-- source-family:SF-2024-ARXIV-2407-09072 -->

主线先沿着理想解往下走。受限策略为何可能走向另一处、离线损失能否约束在线漂移，等算出一对回答的梯度后再[回看两种目标](#改写目标之前先区分改变了哪一层)。

## 从 Reward Difference 到 Policy Difference

Bradley-Terry preference probability：

```text
P(y_w > y_l | x)
= sigmoid(r(x,y_w) - r(x,y_l))
```

代入上面的 reward parameterization，得到 preference logit：

```text
u_theta
= beta * [
    log pi_theta(y_w|x) - log pi_ref(y_w|x)
    - log pi_theta(y_l|x) + log pi_ref(y_l|x)
  ]
```

DPO loss：

```text
L_DPO(theta)
= - E_(x,y_w,y_l)[log sigmoid(u_theta)]
```

模型被训练去扩大 chosen 与 rejected 的 reference-relative log-ratio 差。它给两侧 score 相反的直接压力，但共享参数更新不保证 chosen 单独上升、rejected 单独下降。

训练时并不需要知道 `Z(x)` 或显式输出一份 reward：同一 prompt 的差分已经消去该项。需要保留的反而是 pair 两侧使用同一条件、同一 reference，以及 Bradley–Terry 对相对偏好的建模前提。不同 prompt 的回答不能直接放进这条差分，否则 prompt-specific 常数没有理由抵消。

如果把生成展开为逐 token 的决策过程，序列上的同一差分还有一层解释。在确定性「前缀追加一个 token」的状态转移与 KL 正则最优策略下，[一种 token-MDP 推导](https://arxiv.org/html/2404.12358v1#S4)给出 `β log(π*/π_ref) = r(s,a) + V*(s_next) − V*(s)`：这个比值对应重整后的软优势，不是每个 token 的原始奖励。沿完整回答累加，中间状态的势函数相消；同起点、终止势一致的两条回答作差，连端点的公共项也消掉。因此回答级偏好可在这类等价奖励之间保持不变，但不能仅凭 DPO 结果找回唯一的逐 token 奖励或人工标注。如果中间截断、起点不同、外部工具转移非确定，须重新处理端点与转移期望；不把这个解释直接套给不同环境。只做同 prompt 的完整回答偏好时，序列级推导仍足够。<!-- source-family:SF-2024-ARXIV-2404-12358 -->

## 一个 pair loss 小例子

沿用同一订单对，假设 `beta=1`，说明依据和只报结论两条回答的 sequence log-ratios 分别为：

```text
chosen:
log pi_theta(y_w|x) - log pi_ref(y_w|x) = -0.2

rejected:
log pi_theta(y_l|x) - log pi_ref(y_l|x) = -0.8
```

则：

```text
u = (-0.2) - (-0.8) = 0.6
sigmoid(u) ~= 0.646
loss ~= -log(0.646) ~= 0.437
```

这里两条回答在当前策略下都比各自在 reference 下的概率低，但“说明依据”降得较少，margin 仍为正。它们是同一时点相对 reference 的读数，不是一次更新前后的变化。若 chosen/rejected relative log-ratio 顺序反过来，`u<0`，loss 增大。DPO 优化的是相对 margin，不要求 chosen 的绝对 log probability 在每一步都上升。

把这个数值接到更新上，记 `g_w=grad_theta log pi_theta(y_w|x)`、`g_l=grad_theta log pi_theta(y_l|x)`，reference 冻结时，单 pair 有：

```text
grad_theta L_pair = -beta * sigmoid(-u_theta) * (g_w - g_l)
```

错序或尚未拉开差距的 pair 通常有较大的 logistic 系数，已经具有很大正 margin 的 pair 逐渐饱和。梯度下降的方向是 `g_w-g_l`，而不是两个互不干扰的概率旋钮；chosen 的一阶变化还取决于 `g_w` 与 `g_l` 的内积。这同时解释了 beta 为什么改变更新尺度，以及为什么后文必须分开观察两侧 likelihood。

上面的 sigmoid 不只是数值实现，它把偏好强度与观测频率绑在一个已知曲线上。若只假设偏好概率随同一语境下的 reward 差单调上升，[一个半参数分支](https://arxiv.org/html/2512.21917v1#S2.SS5)可用参考策略支持上的势差作单指标，估计响应曲线，或用排序目标学习方向；排序正确并不能识别产生该排序的势差。只有在策略可实现、比较支持等条件下，将观测等价收窄为整体正尺度和语境内平移，按同一散度预算校准的策略才等价。以 KL 约束为例，独立上下文可用于估计满足预算的温度，却不能补出未识别的方向。本分支的精确 v1 给的是有条件的策略误差界，并无真实 LLM 对照；连同支持、曲线拟合、校准与独立行为回归一起验收。数据不足时，可信审校 pair 与固定 link 仍是合理起点，不把理论误差界当真实偏好或任意噪声的保证。<!-- source-family:SF-2025-ARXIV-2512-21917 -->

## Sequence Log Probability 怎样得到

对 response `y=(y_1,...,y_T)`：

```text
log pi_theta(y|x)
= sum_(t=1)^T
  log pi_theta(y_t | x,y_<t)
```

实现需要：

```text
chosen_input  -> token logprobs -> masked sum
rejected_input-> token logprobs -> masked sum
reference     -> same two sequence logprobs
```

Prompt、padding 和跨样本 tokens 不应进入 response logprob。Chosen/rejected 必须使用同一 tokenizer、chat template 和 prompt prefix，否则 pair comparison 不再对应同一 `x`。

计算不是让模型重新生成 chosen/rejected，而是 teacher forcing：输入已有 token，用每枚 response token 前一位置的 logits 取实际 token `y_t` 的 logprob，再按 response mask 求和。第一枚 response token 使用 prompt 末位置的预测，仍条件于完整 prompt；EOS 是否计分、截断规则和终止标记也须一致。只把 prompt token 的 loss 置零不代表可以删掉 prompt 上下文，packing 时也不能让上一条样本的历史进入当前条件。

Vanilla DPO 使用 sequence log-probability sum。较长 response 包含更多 token terms，因此 length distribution 会影响 log-ratio。Length normalization 或其他 variant 会改变 objective，不能悄悄加入后仍称为原始公式。

长度本身不能告诉我们分差往哪边走。假设在 chosen 结尾、终止符前多写一句，原来的回答到这里本可以直接结束。重算时要把“继续写这句，再结束”的策略与参考对数比，减去“在原处结束”的对数比。若两条续写路径相对参考一样受偏爱，分差不变；若新路径比旧路径多损失 0.8，上例的 `u` 就从 0.6 变成 −0.2。被替换的终止项不能算两次。这里是在检验计分口径；改过文字的回答是否仍获偏好，要另判。

## Reference Policy 仍然存在

DPO 常让 `pi_ref` 是 SFT policy 的 frozen copy。它提供两个作用：

- 定义 policy 改变的相对坐标。
- 对应原 KL-constrained RLHF 中的 anchor。

训练时不一定需要把 reference model 永久作为独立在线服务，但需要获得 reference logprobs。可以预计算到 dataset，或训练时 forward；两者在存储、灵活性和一致性上不同。

若预计算 reference logprobs，任何 tokenizer、template 或 reference checkpoint 变化都会使缓存失效。Reference-free variants 属于不同假设，不是 vanilla DPO 的默认语义。

因此缓存 key 不能只有样本行号：至少要能追溯 pair 内容、tokenization/template、截断与 mask/reduction 规则以及 reference revision。只缓存两个 sequence sums 足够计算本节的 vanilla loss，却不够支持后来需要逐 token logits、重新分段或加权的变体；节省 reference 驻留内存的同时，也收紧了目标可改动的范围。

## Beta 怎样影响更新

`beta` 缩放 chosen/rejected relative log-ratio 进入 sigmoid 的幅度，并对应推导中的 KL trade-off。它会影响：

- 达到相同 preference confidence 所需的 policy/reference margin。
- Gradient scale 与 saturation。
- Policy 偏离 reference 的倾向。

不同代码库可能对 `beta`、temperature 或 loss sign 使用不同 convention。不能只比较配置数字，必须先对齐公式。

这里的 `beta` 与第 31、32 章 KL-constrained objective 中的 `beta` 来自同一
理想化推导：都描述 reward 改善与偏离 reference 之间的 trade-off。但工程中
不能把两者的配置值直接互换。PPO-style RLHF 可能使用按 rollout 统计自适应的
KL coefficient 和特定 KL estimator；vanilla DPO 则把 `beta` 作为离线 pair
logit 的固定缩放。Estimator、token/sequence reduction 和实现 convention
不同，相同数值不代表相同的实际 KL 或 policy displacement。

`beta` 也不是安全旋钮。更接近 reference 不等于更符合产品目标，偏离更多也不等于更强。

对齐公式后，配置仍须针对实际目标选择：较低DPO validation loss不必对应更好的对话、推理或约束遵循，近邻规模与另一偏好数据集的赢家也不自动可迁移。[有限同族网格比较](https://arxiv.org/html/2610.27895v1#S3)在固定SFT起点、共享learning-rate/β网格下观察到这些排序变化；固定β后仍有loss代理失配，不能只归因于跨β的loss尺度。可把旧配置当搜索起点，以目标模型的部分训练和多项行为评价缩小范围，再验最终checkpoint；部分轨迹只是筛选proxy，不是统一早停规则。边界取值不证明找到全域最优，chat judge一致也不是真值，单训练seed与有限模型/数据不能建立普遍缩放律。联合试参、生成、judge及回归都付费；预算有限且目标稳定时保留已验证recipe，目标改变或proxy失效时收紧局部搜索，而非沿一个较低loss自动发布。<!-- source-family:SF-2026-ARXIV-2610-27895 -->

## DPO 移除了什么系统复杂度

Fine-tuning loop 不再需要：

- 显式 Reward Model training/serving。
- Actor rollout generation。
- Critic/value model。
- Advantage/return estimation。
- On-policy old-logprob lifecycle。

训练更接近 supervised pairwise fine-tuning：读取固定 `(x,y_w,y_l)`，计算 policy/reference logprobs，反向更新 policy。

但计算通常仍比单条 SFT 更重，因为每个 pair 至少包含 chosen 与 rejected 两条 response，reference logprobs 也要计算或读取。

## 与 SFT、PPO、GRPO 的统一比较

| 方法 | 训练数据 | 显式 Reward Model | 在线 Rollout | Learned Critic | 核心信号 |
| --- | --- | --- | --- | --- | --- |
| SFT | `(x,y)` demonstration | 否 | 否 | 否 | Target token likelihood |
| PPO-RLHF | Prompts + reward | 常见 | 是 | 是 | Value-based advantage |
| GRPO | Prompts + group rewards | 可选 | 是 | 否 | Group-relative advantage |
| DPO | `(x,y_w,y_l)` pairs | 否 | 否 | 否 | Relative policy/reference margin |

这张表描述训练 loop，不代表方法质量排序。选择取决于能否可靠生成 reward、是否需要在线探索、可用 preference data 和系统预算。

## 工程数据流

```text
pair dataset
-> tokenize shared prompt + chosen/rejected
-> policy forward for both responses
-> reference logprobs (online or cached)
-> masked sequence log-ratios
-> DPO pair loss
-> policy backward/update
-> pair metrics + independent Evaluation
```

Packing pair data 时必须保留 pair identity。若 chosen 与 rejected 被不同 shuffle、截断或模板处理，loss 仍可能是有限数值，却已不再训练目标 pair。

## DPO 保留了什么难题

到这里，单次训练 loop 已经闭合，但 loss 只知道给定标签的相对顺序。接下来先检查它所消费的训练事实：哪些 prompt 被采到、两侧回答来自哪里、标签对哪个任务成立；这些条件尚未可靠时，更复杂的 loss 不能替数据取得真值。

### 数据质量不仅是过滤低分回答

回到那两条订单回答。若“说明依据”的一侧总是更长，评审偏好依据和偏好篇幅都能解释同一批胜负。可以先写一条同样长、却不补依据的对照，再把依据缩到一句话，打乱展示顺序重新标注。前者问冗长本身是否获奖，后者问保住事实后能否缩短。若不同人群的答案相反，先查产品究竟服务谁；合并票数可能把稳定分歧误当随机错标。

即使两份标签都忠实记录了当时的判断，也未必在回答同一个问题：当产品准则或目标人群改变时，把旧标签和新标签等权混训，拟合的是整段历史的混合偏好，不一定是当前要交付的偏好。标签机制稳定、目标本就覆盖多期，或没有可靠的标注时点时，等权使用经审校的历史比较仍是合理基线。若目标明确是时点 `T` 的偏好，可以保留 vanilla DPO 的 policy/reference log-ratio 与冻结 reference，只把标注于 `t<T` 的 pair loss 乘以 $\gamma^{T-t-1}$（$0<\gamma<1$）；相邻最近一期权重为 1，$\gamma\to1$ 回到等权。这不是学习一个能按时间预测未来偏好的 policy，而是用近时点的监督拟合当前这一份 policy。见 [NS-DPO v1 §3](https://arxiv.org/html/2407.18676v1#S3)。

衰减较强能减少旧准则的牵引，也可能让近期较少出现的意图或人群失去有效比较。要复算这次更新，需冻结 pair 的标注时间与准则版本、目标时点、折扣和 reference；不能用入库或文档时间替代标注时间，也不能因越新就默认越准确。原理论只针对带覆盖、漂移与可实现性假设的 log-linear 离线设定；作者实验的 reward 模型换标签与跨国偏好分段均是人为安排的时间过程，不是长期跟踪真实偏好。标注、选择衰减率、重训及当前与稳定长尾切片的独立回归仍需预算；未确认变化或新期样本不足时，保留等权基线、分层覆盖与经审校的当前样本，不把时间权重当成纠偏保证。<!-- source-family:SF-2024-ARXIV-2407-18676 -->

数据选择还应分开prompt难度与pair标签质量：固定当前policy和reward model，对每个prompt多次采样的平均reward只定义这对接口下的相对困难，不是题目固有复杂度、真实错误率或不可学证书。[Difficult Prompts的受限反侧](https://arxiv.org/html/2510.05534v1#S5)中，优先低reward提示未必改善self-play DPO，删去部分最难提示也只在特定模型、裁剪比例与评价人口下有益；加采样或换teacher不能被概括为完全无效，更强裁剪仍会丢信号。应分别冻结难度估计样本、另行构造chosen/rejected的采样、policy/RM、裁剪与选参人口，保留被弃任务切片；总体reward分布相似不证明逐题rank稳定，代理均值也不授真实偏好。全部估难、pair采样/RM、比例搜索、DPO与独立能力/长尾回归均计费，少训练pair不等全管线同比便宜。排序、覆盖或净收益失配时，保随机或分层覆盖、可信pairs与原reference，不把“难”直接改为错标或永远不学。

<!-- source-family:SF-2025-ARXIV-2510-05534 -->

平均reward相近的两个prompt，还可能有不同的响应离散度：固定采样policy与外部reward model，多次生成后估计同prompt的reward方差，可作为离线pair选择的另一条启发式。[PVar的受限比较](https://arxiv.org/html/2510.13022v1)据此优先保留高离散度prompt，却不能把外部固定RM的方差等同于在线DPO隐式reward的方差；两者间还隔着RM与目标误差、分布漂移及response长度/Jacobian条件。即便某个梯度上界随方差增加，上界变大也不推出真实梯度更大，更不证明样本更有益或标签更正确。应共同冻结采样次数、两模型、估计人口与选择阈值，独立看被弃prompt和长尾行为；每题五responses的有限估计及top10%对全量的结果，不构成同训练量或统一样本复杂度证明。全部生成、RM评分、pair构造、选参、训练和独立回归仍付费；高方差来自噪声、人口迁移或覆盖损失时，保随机/分层选择与可信pairs，不把reward spread升级为真实分歧、可学习性或净省算保证。

<!-- source-family:SF-2025-ARXIV-2510-13022 -->

评价维度还可以先决定一对回答是否有资格进入训练，而不直接改写DPO梯度：对同一实例保留 essential 与 additional criteria，先检查 chosen 在必要项上达到声明的 full／partial 门槛，rejected 至少一项不合格或多项仅部分满足，再在获准人口内按加权评分差和重复使用上限选择 pairs。有可信 reference 的实例与无答案实例要保留不同的 rubric 来源；多次评分的 median 只降低部分波动，不把派生准则变成独立真值。[视觉rDPO的有限对照](https://arxiv.org/html/2604.13029v1)中，criteria用于外部数据构造，并未逐项进入梯度或执行GRPO；最大margin也不是全部切片最优，部分通用judge和知识指标仍退。多模型分歧种子、rubric聚合、候选rollouts、重复评分、SFT/DPO与reference更新全部计费，三份数据分阶段使用也不自动等于每轮fresh on-policy采样。必要项含糊、来源不可信或held-out行为退化时，保留经审校的普通pairs、原reference policy与独立评价，不让高分差替代标签真实性。<!-- source-family:SF-2026-ARXIV-2604-13029 -->

Rubric 也可以不参与 pair 资格或标签，而只作为训练条件：在固定 pairs、labels 与既定 response-length-normalized 目标下，让两侧回答及 policy/reference 共享同一准则语境，随后撤去语境并验 rubric-free 行为。[RubricOpt 的受限分支](https://arxiv.org/html/2610.29491v1#S3)允许当前 policy 从失败反馈提出最小条款修订，但已明确写出的要求没有学会时应 keep，不能把所有模型错误都归为规范缺词；确定性 gate 只查 canonical anchors、引用与编辑合同，不认证语义或安全。改词后的收益须与同起点、同训练预算和暴露 mask 的 keep continuation 比，而非直接减上一轮成绩；原有限比较有增有退，反馈又与最终题目重叠，不证明持续或未见任务自改善。诊断/判分、reference、全部训练与对照均付费；条款支持、保留能力或独立验收不稳时，保原固定 rubric、经审校 pairs 与普通 DPO，不由 gate 通过或局部一阶分析批准发布。<!-- source-family:SF-2026-ARXIV-2610-29491 -->

质量检查通过仍可能只剩少数常见回答时，可以在离线pair构造中恢复候选支持，而不改DPO目标：从同一base与instruct分别采样，用instruct改写base回答，再经安全与指令proxy过滤；只在指定reward接近的候选对中，以到其余候选的最近邻embedding距离选择更有边际多样性的一侧。[REDIPO的受限分支](https://arxiv.org/html/2605.30021v1#S2)因此匹配的是同一reward尺度，不是事实、安全或语义等价；改写也可能改变主题。按均值乘比例设阈值不对reward平移不变，均值为负时更不能把它解释为向下容差。Pair来源、过滤器、距离模型、复用上限与checkpoint选择应共同冻结，独立验收多样性、指令与行为切片；所测IFEval和MTBench仍有反退，不授无损恢复。所有base/instruct采样、改写、两两比较、judge、DPO及选点都付费；有效支持不足或质量回归时，保经审校的普通pairs与原reference，而不让自家filter替独立安全验收。<!-- source-family:SF-2026-ARXIV-2605-30021 -->

开放式任务没有可靠规则 verifier 时，pair judge 可以先读取一份独立参考答案，再比较当前 policy 的多个候选；这份 **reference answer** 提供内容与指令遵循的锚，工程上不应把它直接误用为逐字或风格复制的要求，也不是 DPO 的 **reference policy**。后者仍是冻结 SFT policy，负责定义 likelihood ratio 与 KL 坐标；更新候选来源、改变判分依据和移动 policy anchor 是三个不同选择。参考答案应绑定 teacher、生成协议与审校身份，因为 teacher 错误和风格偏好仍会进入 pairs；换用弱 reference 后收益缩小，参考锚的收益也随任务类型与模型后训练程度变化，有限分类实验中 creative 上的收益对 Qwen 较弱而对 Llama 仍明显。受限的 [RefEval 实验](https://arxiv.org/html/2602.16802v1)先用强 teacher 的60K答案做 SFT，再为每题生成5个当前-policy候选并比较10对，不是免费自改善；参考生成、judge调用、SFT/DPO及参数选择都要计费，最终 judge win rate 也不认证事实或安全。reference 不可靠、域外校准失败或总预算不合算时，保留独立审校的普通 pairs、人工/可执行 verifier，而不是让同一答案锚独占训练标签与发布真值。<!-- source-family:SF-2026-ARXIV-2602-16802 -->

这里的数据质量还包括 chosen 与 rejected 的相对来源分布：即使逐条回答表面中性，由不同 teacher 系统性生成的两侧仍可能携带隐性行为差异，成为对比训练的信号。因此清洗显式迎合措辞不能替代 teacher/pair provenance 与独立行为验收；交换来源或修复 pair 后也要复测基础能力和格式，不能假定去偏没有代价。

这份审计还应分domain检查固定generator pair：两个域中相反的表面feature—label关系可在总体均值相消，却仍可按域预测chosen。[受限单pair反证](https://arxiv.org/html/2610.37058v1#S2)的可分性推导与prompt-grouped style classifier支持这种诊断，不证明DPO实际必学该feature或它是退化的独立原因，原实验也未干预style。扩大pool只有在域内generator角色及selection—feature相关性合适时才可能消偏；多模型加judge或九模型tier同时改变排序规则，四个受训模型还有一个均分不升，不能把pool数当充分修复，更不推翻强teacher在特定任务有益的旧分支。全部生成/判分、域审校、LR-beta搜索和独立质量回归付费；来源、标签或因果证据不足时保经审校pairs与分层控制，不由高训练margin或更大pool批准偏差消失。<!-- source-family:SF-2026-ARXIV-2610-37058 -->

偏差校正还须区分“同一 pair 的标签有偏”与“标注两类 labels 的候选来自不同生成分布”。如果少量样本同时具有 AI 与可信目标 label，可以先在大量 AI labels 上计算 loss，再用这些同 pair 的 loss 差作残差校正；当两类样本的 response generator 不同，还须以 generator density ratio 校正人口错位。这条条件分支不只是过滤坏 pairs，也不把 DPO reference policy 当成样本生成器：前者定义 policy/reference 的优化坐标，后者决定校正权重。只有目标人口得到覆盖、ratio 与偏差估计可用时，paired residual 才有预期解释；缺失支持不能靠少量校准标签补出。<!-- source-family:SF-2026-ARXIV-2602-08259 -->

校准 label 的身份决定究竟向谁纠偏。人工标签与强模型代理不是同一目标，当前 policy 在线采样的对称残差分支，也不是直接复用上述离线目标；两者都新增配对标注、generator likelihood/ratio 估计与训练成本。[有限纠偏对照](https://arxiv.org/html/2602.08259v1#S5)包含模拟翻转与模型代理 label，部分 summary/dialog 条件仍不及未校正对照，online 与 offline 预算也不一致，因此不授普遍人类真值、发布安全或总训练降本。覆盖不足、权重不稳或校准者与独立评价共同偏差时，应回退审校后的普通 DPO pairs、可信人工/可执行 verifier 与独立行为回归；自动 label 较便宜的旧路径在偏差可接受、目标人口稳定时仍有价值。

### Preference Pair 需要先验证事实关系

若 rejected response 在事实层面正确、只因风格被偏好系统压低，DPO 会把错误信号写进 policy。训练前应验证 pair 的 factual relation，并在证据支持时反转、降权或丢弃；格式、长度与内容偏好必须分账。<!-- source-family:SF-2026-ARXIV-2609-16532 -->

pair validation 增加 judge 和标注成本，judge noise 也可能制造新偏差。两个 benchmark、8B 以内模型与 LLM judge 不证明普遍收益；证据不闭合时回退 verified preference pairs、CPT/SFT 或保留不更新。

Pair 的任务身份也必须相同：让模型解题，与给定一道题及候选答案后判断它对不对，不是同一个条件任务。前者可构造 `(x, correct solution, incorrect solution)`，后者则是 `(x + candidate answer, correct verdict trace, incorrect verdict trace)`；chosen/rejected 的质量标签分别来自答案正确性与 verdict 是否符合该候选的正确性。改用 backward pairs 因而改变监督目标与 prefix，不是普通 solution pairs 的另一种命名。答案生成 accuracy、对错误候选输出 FAIL 的识别率、对正确候选误判 FAIL 的率应分别验收，不能由一种 pair 的 loss 或分数改善签发另一能力。<!-- source-family:SF-2026-ARXIV-2601-07199 -->

[Forward/Backward DPO 的必要原证](https://arxiv.org/html/2601.07199v1)只支持这个任务与标签分账，不证明生成和验证是正交技能或普遍互不迁移。受限数学对照中，评测模型使用的样本数不同，错误识别还条件于各自生成的错误答案，不能把它当同一固定错误池上的因果比较；CalibF1 的正类定义与表中数字不一致，不能由读者改正后当作已验证校准。采样正确/错误轨迹、构造候选、检查 verdict、训练及两个任务的回归都需计费，模型自评不是真值。普通解题 pairs 在只需生成能力、标签可靠时仍合理；验证标签或保留能力不过关时，应回退可靠 pairs、外部验证与原 checkpoint，不能靠更强自我确认取得答案发布权。<!-- source-family:SF-2026-ARXIV-2601-07199 -->

Pair也可以来自同一生成器的改写轨迹：先按提示迭代产出caption和自分，分数下降才reflection，再取最高/最低自分两端作为偏好，并按score gap安排训练次序。[受限VDC-Agent分支](https://arxiv.org/html/2511.19436v1#S3)改变的是pair生产与课程，不使自评成为独立视觉真值；更大gap也不证明更难、梯度方差更小或真实偏好更可靠。多维caption共用视频，须按原视频隔离人口并保存每轮产物、过滤/失败、judge/prompt和reference，未给首轮或DPO参数处不补唯一recipe。自反思有分项反退，curriculum局部提升也不能排除学习率/次序与额外训练费用。全部视频读取、轨迹/自评/反思、过滤、DPO及独立原片支持回归均计费；标签、课程或能力保持不足时，保经审校pairs、普通DPO/SFT与原checkpoint，不由自分上升或内化次序批准caption真实、无幻觉和免费部署。<!-- source-family:SF-2025-ARXIV-2511-19436 -->

自产偏好还可以先选择哪份错误值得修，再把修正版与另一份原错误配对，而不把所有refined自动当独立最优答案。按同一模型的原摘要自评，把较轻错误的修正版选为chosen、较重错误的原版选为rejected，可将批评与修复移入离线监督；细粒度分支先抽原子事实，再相对文档作蕴含判定。[SCRPO的受限对照](https://arxiv.org/html/2512.05387v1#S3)采用DPO加chosen NLL，但原错误程度不是修后真实性标签，同一producer的提取/判定/修复仍可共同漏错。

应保存原文、全部候选/自评与修复对应、pair选择和reference，另验faithfulness与整体质量；只训chosen、只批评不修复、线上修复及不同选择规则是不同对照，不能把局部组合差额全归独立监督。小模型与部分质量切片仍会反退，多数人评打平也不认证所有摘要正确。候选、逐fact判定、修复、reference与训练均付费，去掉线上多轮不免离线成本；模型批评能力、真实支持或净质量不足时，保可信人工pairs/普通SFT、原checkpoint与文档核验，不由自改进或较高proxy保证无幻觉。

<!-- source-family:SF-2025-ARXIV-2512-05387 -->

修复条件也可以只参与偏好pair生产，再尝试把收益移回无条件于hint的模型：外部critic对照原答与surrogate GT，提出局部hint及严重度，同一policy在原问题加hint下重生chosen；训练却在无hint问题下计chosen/rejected likelihood，并加hint-v无hint分布KL与GT anchor。[RPO的受限分支](https://arxiv.org/html/2512.13240v1#S3)因而分开生成条件与部署消费者，不是无外证的自改进；同checkpoint在不同prefix下采样也不等严格on-policy，KL变大不证明偏好更正确。应共同保存原图/问题、GT/critic/hint版本、完整答-v错误片段映射、pair/severity与reference，并分别验hint正确性、无hint真实支持及旧能力。KL两侧均可训而stop-gradient未明时，不补成单向teacher蒸馏recipe，也不以MI或常量logratio推出正margin/梯度稳定。受测LLaVA的幻觉率改善仍伴coverage/POPE等反退，借用基线与更多外部信息不能归为单一loss因果。所有critic/GT、原答重生与筛选、reference/KL/anchor更新和独立原图/无hint/旧任务回归均费；hint、pair事实或能力保持失配时，保可信固定pairs/普通DPO、原checkpoint与外部核验，不由更大分布差异或更少optimizer步批准无幻觉、理论稳定和净效率。<!-- source-family:SF-2025-ARXIV-2512-13240 -->


可执行 verifier 也只认证它所检查的层：formal tactic 通过类型检查，不等于这一步帮助完成证明。一条受限 proof-search 分支把成功证明路径的状态转移排在“仍合法、但本次搜索预算内未完成”的 sibling 之前，再将明确报错项放在更低层；这给偏好标签增加 progress 的人口身份，而非把所有合法步骤当等价成功。[必要排序对照](https://arxiv.org/html/2604.23712v1)中的预算耗尽不证明状态不可解，生成整条证明与局部 step-search 的采样次数也不是相同 compute。按 perplexity 加权 token 只是另一优化代理，不沿用正规 sequence-probability 的全部 DPO 推导；相关正文方向记号尚需消歧，不发布完整配方。搜索、证明验证、pair 构造与训练均付费；进展标签、预算或外域质量失准时，保留已验证成功轨迹、普通 DPO/SFT 与更宽搜索，不由形式合法性代签最终可解或通用推理进步。<!-- source-family:SF-2026-ARXIV-2604-23712 -->

轨迹终局失败时，逐动作构造 pair 还需要明确反事实分工：PRM 只定位候选 failure state，在同一历史替换一个 expert action，再让当前 policy 执行后缀，以 outcome evaluator 验证是否翻转结果，最后冻结相同 prefix 下的原动作/替代动作作为 step-level preference。终局收益因此提供这次 intervention 的资格，不是让 PRM、expert 或一个成功后缀直接证明动作普遍因果必要。它支付分支执行、后缀方差、网络/工具与 evaluator 成本；gold-based judge 也会误判，[受限 Agent 对照](https://arxiv.org/html/2602.03412v1)的 PRM 定位或验证反侧与不同 pair 数量不能授予 noise-free 标签或匹配总预算因果保证。状态不可重放、验证不可靠或后缀收益不稳定时，保留可靠的普通 preference pairs，而不把整条成功轨迹静默拆成全部正确动作。<!-- source-family:SF-2026-ARXIV-2602-03412 -->

若备选动作在当前oracle下确实有相同outcome，终局翻转本身就没有可定位的credit；仍可由独立、已审的行为规则找出首次分叉，在同prefix对比刚好完成所需检查与额外检查，并另保“不得漏检”的反向pairs。[Silent Forks的有限对照](https://arxiv.org/html/2610.24949v1#S5)支持把监督放在行为分歧处，而不把wholetrajectory无奖励方差当不存在可学差异。规则限定的是这些任务的necessity/sufficiency，非任意用户未述偏好；同repo不变的备选也未穷举全部action支持。只教少做可损充分性，未被pair覆盖的行为仍会反退。Checker审核、分支采样/回放与全部训练计费，预算或规则不可靠时保显式检查要求、可靠普通pairs与独立执行验收，不由更少命令批准泛化质量或安全。
<!-- source-family:SF-2026-ARXIV-2610-24949 -->

同题多次采样全部答对时，二元正确性也可能失去组内排序信号，但这只是有限样本的经验饱和，不等总体成功率为1，更不等SFT已无梯度。另一条[受限离线分支](https://arxiv.org/html/2606.01436v1#S3)在这些正确回答中，用成对judge的胜率或整段平均token词表熵的倒数提出质量次序，再构造DPO pairs，或以加权排名loss加最高分回答的SFT anchor训练；后者须让同题候选在同一比较组内相遇。这增加的是质量proxy，不是真实过程标签；自judge在GSM8K可使结果低于原base，inverse-entropy在instruct起点也会反退，因此饱和判据、生成policy、排序器和独立目标评价须一并保存。筛选、多路生成、成对比较或全词表熵、训练与选点全计费，不能用同一候选池冒充同总预算。proxy或目标人口失配时，保留普通SFT、可信偏好与原checkpoint，不从“全对”认定数据无用，也不从低熵认证正确推理或通用easy-to-hard收益。<!-- source-family:SF-2026-ARXIV-2606-01436 -->

视觉描述的偏好也可由当前policy在句级树中生成：以同一模型的对象自检概率提出局部分数，另用dataset的canonical object集合对完整rollout作外部终局门，再从路径和同prefix的兄弟分支构造偏好，逐轮冻结更新前reference。这将探索、proxy与标签真值分责，不是由生成者自行证明没有幻觉；[OSCAR的必要机制与反侧](https://arxiv.org/html/2605.00323v1)中，COCO对象名门没有验收全部属性、关系或开放对象，teacher样本退步也未排除数据/训练差异，搜索消融不完全匹配reward与预算。覆盖和部分能力可退步，全部树展开、验证、外部标注与训练均付费；对象支持、proxy或保留质量不稳时，保留可信普通pairs、独立grounding与原checkpoint，而不从自检高分取得事实发布权。<!-- source-family:SF-2026-ARXIV-2605-00323 -->

### Preference Negative 可以在线生成，但必须保留时间扰动身份

固定人工 preference pairs 易复现，却难覆盖视频—音频不同步的连续错误。SyncDPO 用规则化时间扰动为当前正样本生成
负例，并用 curriculum 逐步增加错位难度；扰动器拥有 negative proposal，独立同步指标与人工/感知 evaluator 才拥有
偏好判断。它降低标注成本，却可能让模型只识别规则伪影，且时间 metric 与主观质量并不等价。扰动分布偏离部署错误或
evaluator 不稳定时，应回退真实错位数据、固定 DPO 或分任务训练。现有证据受规则负例、数据、模型和时序指标限制。

<!-- source-family:SF-2026-ARXIV-2605-12179 -->

### 刷新候选不等于已经补齐 Coverage

Offline distribution 是另一项限制。Dataset candidates 由旧 policy 产生，当前 policy 训练后可能进入 pairs 未覆盖的区域。

重新用当前 policy 生成 pairs，是刷新这个分布的一条分支，但不自动改善目标 coverage。[条件理论](https://arxiv.org/html/2601.08421v1)把每轮偏好优化的误差缩小建立在有限问题空间、可辨认的有界线性特征、精确 Bradley–Terry 偏好 oracle、可实现性、目标协方差非退化与局部 coverage 增长等假设上，并要求 batch 足以压低统计误差；有限样本仍留下误差 floor。同一语境中的 reference 保持固定，不能把“更新生成 policy”与“更新正则化 reference”混为一事，也不能由条件上界推出任意 LLM 的 on-policy 更新会增加覆盖。<!-- source-family:SF-2026-ARXIV-2601-08421 -->

一种混合采样设计把当前 policy 的联合 prompt–response 分布与 G-optimal 联合设计分布配对使用；后者不是任意旧 replay，求它还需要可用特征与候选空间，设计计算本身有成本。刷新样本又增加生成和标注预算，等 optimizer steps 不等于等总 tokens 或 oracle 调用；局部聊天实验也不在每个指标上单调改善。因此应分别验收覆盖、任务质量与 acquisition 成本。离线 pairs 覆盖充分、fresh 预算不足或设计假设无法验证时，保留固定 reference 的廉价离线训练，并用独立切片定位真正需要补采的区域。

离线支持的缺口也可能来自环境，而不只是生成回答的policy变旧：同一题目在不同对手文档、排名和最近交互history下，已经是不同的输入状态。可先冻结拟部署的观察接口，让候选在这些竞争状态中产生，再按相应ranker反馈制成chosen/rejected，全部制样结束后才执行离线偏好训练。[这条受限producer分支](https://arxiv.org/html/2510.04096v1#S3)不等于每轮在线更新参数，也不由history可见证明已覆盖任意策略性对手；相同最终pair数更不等相同采集预算，固定round抽每题一对仍要支付此前全部循环、候选修改和更长context。应共同保存查询/原文、对手与ranker版本、round/history窗口、生成器和pair筛选身份，分别检验静态/动态状态匹配、真实相关性、原文保真及持出表现。排名胜率、NLI保真比值与用户效用不是同一量尺，受测配置也有无优势和相关性退步；制样、训练、reference与全部评价都计费。环境支持、标签或净质量/预算不合时，保留静态经审校pairs、固定reference的DPO/WPO与独立内容评价，不由竞争高分批准真实性、稳定均衡或开放环境适应。<!-- source-family:SF-2025-ARXIV-2510-04096 -->

Pair coverage 也有时间尺度：single-turn preference 不自动覆盖多轮、tool use 或长期 task success。

候选对的抽取还会改变同一偏好目标的优化速度。[有限回答模型的受限分析](https://arxiv.org/html/2409.19605v1#S4.SS1)在固定 prompt、有限可枚举回答、表格 softmax 策略和 Bradley–Terry 反馈下，从参考策略初始化并使用指定步长。均匀抽 pair 的精确梯度给线性收敛界；把均匀分支与按奖励差或当前策略相对参考的 margin 重配的分支混合，可以补偿 sigmoid 局部斜率并消去误差递推的一次项。奖励差分支依赖未知真奖励。原小噪声条件下，无偏梯度只能保证线性收敛到噪声尺度，当前策略的带噪分支还要裁窄混合所接收的 margin。开放生成用后验候选池或 logit mixing 近似这类抽样，实际覆盖、配对代价、反馈噪声和总训练预算仍需并行核验。<!-- source-family:SF-2024-ARXIV-2409-19605 -->

### 支持不足时，保守聚合也有代价

Overoptimization 指模型可能学会 length、style 或格式 shortcut，提高 pairwise likelihood 而不提高真实任务结果。

支持不足还会使策略偏爱参考策略极少生成、因而几乎没有可靠比较的回答。一条[改变隐式奖励映射的分支](https://arxiv.org/html/2407.13399v1#S3)仍在同一偏好对内计算差值，但把概率比 `z=π(a|x)/π_ref(a|x)` 的 `log z` 改为 `z + log z`，再乘正则系数。对应的混合正则中，χ² 项使向高比值区移动更贵，KL 项在参考概率为正的支持内保留接近零概率时的屏障；这不是硬裁剪或新增标签。精确 Bradley–Terry、混合正则最优策略可实现及隐式奖励差有界时，性能界可依赖所比较策略在参考数据中的覆盖，而不要求所有策略都覆盖良好。若目标策略本身不在数据支持内，或正则过强压住真实改善，仍需要补采或重新验收。首稿的机制对照以有限动作构造为主，不证明开放生成上的收益或取消独立评价。<!-- source-family:SF-2024-ARXIV-2407-13399 -->

还可以不立即补采，而在离线偏好内部增加保守聚合。二元 Bradley–Terry 胜负概率的两个方向之和固定为一，若想同时下估两侧效用，仅调整普通二元估计器会碰到这一约束；一条分支引入 tie-event mass，在互不重叠的 pairs 子集上训练不同 adapters，再以完整 response 在各 policy 中的最小概率作保守聚合。其单一 comparator 保证依赖有限 prompt/action support、有界 reward 与 log-ratio、Bradley–Terry 人口、足够 ensemble 大小及有效 tie upper bound，不证明任意未知生成分布都免于 overoptimization。实际使用固定 penalty，也不能当作已经满足这些定理条件。<!-- source-family:SF-2026-ARXIV-2602-06239 -->

聚合粒度会改变交付分布：完整 sequence 的最小概率和逐 token 取最小后重新归一化，不是同一个目标；后者的局部 token 规则不继承上述 response-level 理论。[受限实验](https://arxiv.org/html/2602.06239v1)中，完整 response rejection 曾因 policies 分歧出现零接受，截断重试又改变可获得输出的条件；mean/std 变体也改变目标，不能称为 exact 替代。共享 base weights 只节省重复权重存储，不省掉全部 adapter 前向或 ensemble GPU-hours。因而保守程度、独立 holdout 质量、接受率与完整计算预算必须一起比较，自家 judge 的有限 win rate 不作通用质量保证；覆盖充分或聚合退步时保留普通 DPO，缺口明确且预算允许时再用 fresh coverage 分支。

DPO 更简单，不意味着不需要独立 Evaluation 或迭代数据闭环。

### Preference Pair 选择是实验设计，不只是数据量选择

随机收集 chosen/rejected pairs 在候选来源近似同分布、标注成本充足时容易复现；当生成预算与标注预算都受限时，增加 pair 数并不保证增加有效信息。数据 owner 需要同时决定生成哪些 responses、比较哪些 pairs，以及哪些比较能覆盖当前 policy 与目标行为之间的缺口；训练器只消费已经冻结并带 provenance 的 pairs，不能用 loss 反向改写采样事实。

图像偏好pair还可围绕局部失败主动生产：先生成/编辑符合prompt的正例，再微改文字或图像得到近邻负例，由外部模型估计atomic-edit distance，将距离用于偏好logit内部的逐pair尺度，而非只在loss外乘权重。[AgentComp的有限分支](https://arxiv.org/html/2512.09081v1#S3)以两侧去噪误差相对reference近似比较，不是完整轨迹likelihood或外部真实reward；小distance配较小beta也不推出实际共享参数梯度必更大/普遍更快收敛。Pair生产者、VQA/编辑与距离版本、prompt/噪声/时间、reference及scale convention须共同保存，独立验正负标签、局部编辑和生成质量。相同teacher参与造数/自动评价、人工筛选表文人口冲突及base/CFG不同都限制归因，局部反退不能由全自动名称抹掉。全部API/失败重试、正负生成编辑、距离/pair扩展、FT与CFG搜索及独立质量回归计费；标签、距离或原质量不合时保可信普通pairs、固定尺度/原reference与较窄编辑，不由近邻距离或高代理分批准自动gold、无损和净速。<!-- source-family:SF-2025-ARXIV-2512-09081 -->

多模态 pair 还要声明交换的是输出还是条件。固定视频与问题、比较两个答案，仍属于同一输入下的 response preference；固定问题和答案、比较两个视频，则是在不同输入条件下比较各自 policy/reference 的 log-likelihood ratio。后者直接训练条件敏感性，却不能沿用“同一 prompt 的两个答案”解释：原视频对、生成器/编辑版本、目标语义与 reference identity 必须共同冻结，并独立检查编辑是否真的改变目标动作或顺序、而保持其他任务条件。两项 loss 的系数同为 1 也不保证梯度幅度平衡。

这条分支增加反事实生成与有效性审计成本；同一 anchor frame 只是 scene 保持的构造目标，不是纯因果干预证书。[受限 CounterVid 对照](https://arxiv.org/html/2601.04778v1)中，244 个 held-out 人审样本只有约68%同时满足标签与画质要求，且部分外部指标不及 text-only preference；冻结 vision encoder 的训练结果不能证明内部已学到唯一视觉因果。应分别验收 answer discrimination、input sensitivity 和普通视频理解，把生成预算、过滤损失及双条件前向计入代价；编辑/标签失准时丢弃受影响 pairs，保留经审校的固定输入 DPO、真实原样本和独立 grounding 测试。<!-- source-family:SF-2026-ARXIV-2601-04778 -->

条件对照还可以固定图像/text tokens、projector 输出与位置，只在每层阻断 text query 读取 visual KV，得到 seeing 与 blind 两路；这不同于换黑图或编辑视频，因为保留了相同的 token 结构而改变访问路径。对同一 winner，分别求 policy 相对匹配 visibility-mask 的 reference log-ratio，再比较两路，可把视觉访问的训练信号与普通 chosen/rejected DPO 并置；reference 若不使用各自相同的 mask，差额就混入基准条件变化。

[VIGIL 的受限对照](https://arxiv.org/html/2606.26387v1)只支持这份配对干预与目标分责：masked 分布不自动等于边缘化图像后的文本分布，gap 变大也可能只是压低 blind 而非提高 seeing 正确性，不能称为已证互信息或真实因果 grounding。动态 gate 的公式/批量实现口径未闭，不照搬完整 recipe；两任务的文本保留、有限人核与两模型规模亦不授无能力税或普遍规律。Mask/reference、双路与 hard-negative、全部训练及独立视觉/文本回归均付费；视觉支持、保留能力或净预算不合时，保经审校固定输入 pairs、原 reference 与独立 grounding 检查，不由较大 likelihood gap 或复用 encoder 批准事实正确和免费训练。<!-- source-family:SF-2026-ARXIV-2606-26387 -->

更有信息量的pair acquisition可以减少冗余标注，却会引入selection bias、设计分布与部署分布错位，以及对离线估计假设的依赖。一条[受限信息设计分支](https://arxiv.org/html/2606.19607v1#S3)先冻结每题大候选池，再以pair差异的信息矩阵相对下游policy关心的方向选择待标对；候选支持、reference与feature坐标因此共同决定设计，标签数量本身不保证覆盖。若方向未被覆盖，pseudoinverse将它置零不能解释为无需标注，ridge也不凭空补信息；实际last-token/PCA矩阵是参数Fisher的代理，条件渐近理论与无放回实作不应混成全局最优保证。应冻结候选、feature/拟合、采样和标签身份，另以独立偏好/任务结果核验；大候选生成、矩阵/求解、标注、全部训练和回归均计费，相同label数不是相同总成本。现有离线randomized-design经验不证明真实标注流程普遍最优；覆盖、代理或净收益不足时，保随机/分层抽样、可信普通pairs和独立评测，不由理论效率或局部reward–KL改善签发质量、安全和全费下降。
<!-- source-family:SF-2026-ARXIV-2606-19607 -->

已有pairs的训练选择也可依赖当前模型的局部响应，而不只按外部质量分排序：比较warmup前后同一pair的loss差，以小模型proxy与目标模型proxy的选择交集构造训练子集。[LossDiff-IRM的受限分析与对照](https://arxiv.org/html/2510.13212v1)将influence作为checkpoint、验证人口与更新规则共同定义的proposal，不是数据固有价值；其Hessian近似为单位阵、单步一阶Taylor关系，既不是真正leave-one-out影响，也不保证一epoch实际更新后的排序或正相关。高估计影响并非总更好，交集也可能删掉长尾支持；必须冻结两个proxy、warmup、选样比例、pair来源与独立test，分别验保留与被弃人口。64%交集、80%单proxy与全量训练不是同训练工作量，验证集辅助选择也不能再次冒充独立验收。Warmup、全部pair的两次前向/筛选、后续训练和外部judge均计费；噪声、排序或净质量失配时，保随机/分层覆盖、经审校pairs及原reference，不由便宜的loss差签发无偏影响估计、普遍数据质量或总管线降本。

<!-- source-family:SF-2025-ARXIV-2510-13212 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22211:start -->
只用 length reward 或硬 token budget 约束最终长度，会把必要推理和冗余内容一同压缩。一个条件分支先由当前 policy 产生 rollout，只保留被 verifier 判为正确的样本，再局部删除重复、无关、不可读或答案后的探索内容，以 augmented-original pair 的辅助 reference-free DPO 学习内容级差异。正确性 gate、删除规则、policy revision 与 pair distance 必须共同冻结；augmentation 只拥有编辑 proposal，训练数据 owner 才能接受 pair。

该路线需要额外 augmentation model、正确性验证和删除审计；过度编辑会移除必要推理，reference-free objective 也可能学习 style shortcut。exact-v1 只支持作者任务、模型和设置，不证明离线编辑在远离当前 policy 后仍有效。编辑后答案或过程验证失败、pair distance 过大或 held-out accuracy 下降时，应丢弃 pair，回退原 rollout、保守 length control 或只训练经程序/人工验证的局部编辑。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22211:end -->

长度偏好也可先按正确性人口分开，而不把所有长轨迹当作冗余：同题两条均正确时偏好更短者，两条均错误时按长度偏好较长者，再以相反方向的置信差给pair强度打分；置信取自冻结policy的逐token分布相对均匀分布的KL均值。[受限置信—长度分支](https://arxiv.org/html/2607.00862v1#S3)用正确性带符号的逆长度差与置信差筛选pairs，并在实际训练中分别缩放winner/loser的长度归一logprob；它改变离线配对和目标，不是部署时的自适应停止器，错误winner也没有因此变成正确推导。这个self-certainty只是模型分布proxy，不是校准难度或真值，外部答案、采样policy/长度上限、全局剪选与每题pair cap仍属于数据身份；长度幂与非对称系数共同变化，收益不能独归置信。受测数学/推理任务只支持局部accuracy–length取舍，其他方法可更短，基座正确率也会改变两类pair的比例。全部多轨迹生成、全词表评分/剪选、LoRA训练及原能力回归均计费；proxy、正确性资格或独立质量失配时，保可信correct pairs、受审局部编辑或原DPO/SimPO，不从较低置信批准无限续推、真实探索或净降本。<!-- source-family:SF-2026-ARXIV-2607-00862 -->

### 从独立 Pair 到 Preference DAG：只在全局顺序可信时升级

若每条偏好标签都能单独解释，直接用 chosen/rejected 对最容易审计。难点在于等价与未比较是两回事。例如甲、乙都正确解释了订单余量，丙只报结论。假设同一套准则明确认定甲乙等价、且都胜过丙，把甲乙也强排出胜负就会训练一个并不存在的偏好。反之，若只知道甲乙各自胜过丙，不能由此断定两者等价。

只有确认同一提示下存在哪些等价类、哪些严格偏好可以传递时，才可以先按冻结的 preference signal 聚合 equivalence classes，再以有向无环图（DAG）保存类间的严格优先关系，只在跨类边上计算 local Plackett-Luce/DPO-style loss。数据侧负责建图与来源追溯，目标函数只使用冻结后的图；图的版本必须和数据集、参考策略一起记录。

图结构减少重复和相互矛盾的局部比较，却会增加 graph inference、anchor bias，并可能把一次错误的传递性判断系统性放大。偏好非传递、不同主体发生冲突或图证据不足时，应保留未排序集合，回退经过审校的 pairwise DPO，而不是让算法补造不存在的全序。

[受限证据](https://arxiv.org/html/2605.08037v1)来自作者构造的 preference graph、三个 benchmark 与三个 seed；它支持这条条件分支，不证明开放偏好天然满足 DAG，也不把 reward/preference signal 升级为事实真值。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-08037 -->

图中的路径还可成为整份比较集合，而不再拆成全部独立 pairs：在同一用户与 prompt 的有向偏好图中取一致路径，对每个位置用当前及其全部后序候选作共同归一；两项路径退回 pairwise 目标。[受限 diffusion 分支](https://arxiv.org/pdf/2510.01540v1)将这种 suffix Plackett–Luce 目标作用于当前与 reference 的去噪误差差值，但 forward-noise 采样和非线性目标中的期望交换只是 surrogate，不能继承精确 image likelihood、marginal KL 或同一 RLHF 最优保证。全路径枚举会重复已有边，未直接比较的传递关系仍是标签假设；丢弃循环不证明其余偏好全真，suffix 目标也不提供 pairwise 必然低估偏好的通用证明。应一起冻结 user/prompt、图与 path 权重、噪声/时间和 reference，并匹配候选数与训练工作量：相同 group 数不等相同 pair 数或去噪费用。图重组、全部候选/reference 前向、训练采样与独立偏好验收都付费，局部指标仍可反退；顺序、近似或净质量失配时，保留经审校的普通 pairs、原 reference 与独立行为评价，不由更高自动 win rate 批准真实人偏好或净加速。

<!-- source-family:SF-2025-ARXIV-2510-01540 -->


## 改写目标之前，先区分改变了哪一层

前面的分支主要改变采样、条件或比较集合；以下再改目标本身。原始推导实际串联了三件事：KL 定义 reward–policy 映射，Bradley–Terry 定义选择概率，log loss 拟合这份概率。改变其中一项，就应重查后两项，而不是只在原 DPO 代码里替换一个系数。先看最优分布与选择模型，再看 margin、粒度和多目标更新。

即使参考策略是共同的全局零点，离线代理和在线 KL 沿途也可能给出不同更新。[GPO 的受限分析](https://arxiv.org/html/2402.05749v1#S4)中，离线 pair margin 接近零、损失光滑且初始斜率为负时，只有零点正曲率才提供非零二阶约束；远离零点后，hinge 达到阈值便停止推开，logistic 仍给衰减而非截断的梯度，不能靠同一个 `beta` 配平。另对单个回答记 `rθ=log(πθ/π_ref)`，它不是两回答的 margin。固定 prompt，在参考策略覆盖当前策略、且梯度与积分可互换时，Eq. 8 把 KL 梯度写成按当前策略采样后对各样本 `rθ²/2` 梯度取期望；不是对随参数变动的采样分布下的平方损失期望取全梯度。改用固定离线样本会改变平均梯度的权重，高斯混合反例即使共享全局参考也有不同局部极小。应另计策略重采样、调参与质量回归，用实际分布上的漂移验收，不让离线 loss 或相同 `beta` 代签在线 KL。<!-- source-family:SF-2024-ARXIV-2402-05749 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20834:start -->
上述闭式关系依赖 preference model、reference policy 与 support 条件。条件被破坏时，DPO 可能存在满足 pairwise
loss 却偏离原 KL-constrained RLHF 目标的解空间；两者不能再被称为同一 objective 的不同实现。系统因此要把
pair construction、reference、policy support 与 beta 共同冻结，并用 online/held-out outcome 检查等价前提。
作者理论和实验不证明所有数据都会失配；条件成立且离线可审计时 DPO 仍更简单，失配明显时应回退显式 reward、
在线 RL 或重新构造 preference data。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20834:end -->

这里的「覆盖不足」有一个具体反例：给定同一 prompt，若某种可生成的回答从不出现在比较任一侧，已比较回答的 reward 同移会保留它们之间的差值；在有足够表达能力、reference 对未见回答有正概率的设定下，生成策略仍可把部分概率移给未见回答，保持归一而不改变 Bradley–Terry 似然。[EPA v1 附录 B.2](https://arxiv.org/html/2412.13862v1#A2.SS2)说明，重复更多相同分布的 pairs 不能消除这个不可识别性。另一条路径建模「人会选哪个回答为最佳」的归一分布，它不同于模型的生成概率；其识别结果要求真实最佳回答的正概率支持有限、目标可表示，实际训练还要用样本近似归一化，不能声称网络参数唯一或任意离线数据都有足够覆盖。能补齐有效比较并可独立验收时，普通 DPO 仍是更直接的选择。<!-- source-family:SF-2024-ARXIV-2412-13862 -->

若在reference KL之外另加policy entropy奖励，改变的就不只是原DPO的beta数值：在熵系数与beta之和为正、支持和归一化成立的理想目标中，reward温度与reference先验的幂会同时变化，离线偏好logit也须从该目标重新推导。[受限多轮偏好分支](https://arxiv.org/html/2509.12434v1)提示这项目标身份应随数据与reference保存，但token entropy不认证语义多样性或任务质量。多轮推导还须声明工具转移和条件期望：一个残差期望为零，并不允许把它在非线性偏好概率内部逐路径删掉；确定性转移下的简化不能直接迁往随机工具环境。目标与轨迹假设、全部偏好制备和独立生成回归都付费，测试时多候选再择一也另记全量rollout和selector成本；推导、环境或质量不合时，保留原固定reference DPO/SFT及独立验收，不从更高entropy或一条成功输出签发等价、最优或普遍离线优势。

<!-- source-family:SF-2025-ARXIV-2509-12434 -->

偏好pair的训练也可以先最大化一个边缘log-sum-exp，而非直接把chosen/rejected当单一二元正确标签；该项可同时提高两者概率，排序仍须由额外margin提供。[MMPO的受限目标](https://arxiv.org/html/2510.22881v1#S3)采用有限pair近似并丢弃entropy，因此不是原RLHF目标的精确等价变形，也不保证rejected绝对概率下降。batch normalization与auxiliary项改变目标和尺度，某一消融可损benchmark却略升另一win-rate，不能称各项对所有目标必要。应版本化pair来源、概率归一、beta、aux项与validation选择，标签、训练/调参和独立评价全计费；假设、排序或通用能力回归不合时，保明确的BT/DPO目标、可靠偏好标签与独立任务检查，不由边缘似然升高认证偏好校准或普遍稳定。
<!-- source-family:SF-2025-ARXIV-2510-22881 -->

这条推导也应分开三个选择：reference约束怎样把policy映成reward、choice model怎样把reward差映成偏好概率、最后用什么loss拟合这些概率。标准DPO把KL、logistic choice与log loss选成相容的一组，但不是所有可用组都要求最终参数loss凸。[受限properness框架](https://arxiv.org/html/2507.07855v1#S3)在其stochastic-choice公理下允许composite link与非凸loss；“允许”指仍存在相容的严格proper概率目标，不是任意换loss都保原解释。尤其在超过两个正支持动作且loss可分离时，properness强制log型，想离开KL便需重新检查非分离构造与link。数学相容也不保证神经优化容易或LLM生成更好；额外目标/数值与训练回归须实测，条件不明时保留原KL/BT-DPO，不从loss形状或形式统一批准普遍对齐。
<!-- source-family:SF-2025-ARXIV-2507-07855 -->

### Reference-free Convex 分支以表达能力换取优化保证

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23244:start -->
标准 DPO 用冻结参考衡量生成策略的变化。如果去掉参考模型，生成器的参数优化就会变成凸问题吗？只看前面的式子，去掉两项常数并没有改变深网是怎样算出另外两项的。关键在于**改为预测什么，以及还允许哪些参数动**。

[COALA 的两阶段做法](https://arxiv.org/html/2605.23244v1#S4)先冻结预训练底座，在其特征上用 CRONOS（基于 ADMM）求解两层 ReLU 头的凸重写。到了偏好阶段，连这个头的第一层也固定。于是同一条比较的特征向量 `h` 不再随训练变化，最后一层权重 `w` 只通过内积 `wᵀh` 影响胜负。按式 9，把比较方向记为 `s`，固定缩放和偏移后，单例损失是 `softplus(γ − β s wᵀh)`。里面对 `w` 是仿射的，外面的 softplus 是凸的；若把特征提取也放开，这个理由就失效了。

这里的概率是“一侧排在另一侧之前”的概率，不是底座逐词生成整条回答的概率。若两类本应相反的判断得到完全一样的特征，读出层再怎么优化也无法把它们分开。论文算法 1 的偏好步用 AdamW，定理 4.3 的速率则针对加速梯度法；两者不能互相代证。实验中的硬件也不相同，不能据此推出同卡训练提速。若需要改变生成器本身，或质量、表达能力及安全检查不通过，仍要比较有参考的 DPO、SFT 或受控在线更新。arXiv:2605.23244v1
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23244:end -->


### 相对 Margin、输出锚与两侧更新不是同一件事

标准 pair loss 在可独立调节的 score 坐标上只要求 margin 继续增大，没有自动设置有限目标间隔，也没有要求保住 chosen 的绝对拟合。因此可以补输出锚、改变目标 margin，或重分配两侧梯度；它们解决的不是同一个缺口，不能互相冒充。

整对间隔可以直接建立在 policy 自己的平均逐 token log-probability 上。[SimPO](https://arxiv.org/html/2405.14734v1#S2.SS3) 先对每条回答按各自长度取平均，再将两侧分数差乘 β、减固定 γ 后送入 logistic loss。目标无需读取参考模型分数，按长度归一也改变了各位置分摊的权重。γ 移动 sigmoid 的工作点，间隔超过 γ 后仍有训练信号。原对照增大 γ 会提高持出 pair 排序正确率，但长度控制后的胜率先升后降，chosen 的平均似然也可能走低。验收分别看两侧的似然、输出长度和独立任务质量，并计入训练、偏好数据制备及预先评分的成本。<!-- source-family:SF-2024-ARXIV-2405-14734 -->

同一提示下两份回答有可信的平局标签时，训练需要保留第三种观测。把平局任意取向写成普通胜负，会继续为一侧扩大间隔。引入 Rao–Kupper 或 Davidson 的平局概率后，单对平局项对 margin 的训练压力随交换两侧反号，推动相对 reference 的 reward margin 回到零。这对应 policy 保持 reference 的两答概率比，两份回答仍可有不同绝对概率。[翻译与摘要对照](https://arxiv.org/html/2409.17431v1#S2.SS3)用近等的 BLEURT 或模型 margin 构造平局代理，较小 KL 未保证任务质量更好。收集或构造平局、估计平局倾向和独立任务回归均有成本。标注口径不稳时，保留经审校的明确胜负和原参考策略。<!-- source-family:SF-2024-ARXIV-2409-17431 -->

有限间隔既可以约束整对的差，也可以改为分别决定何时停止推高 chosen、压低 rejected。[APO-hinge-zero 的受限分支](https://arxiv.org/html/2508.08466v1#S3.SS2)在固定 reference 的两条 log-ratio 分数上各设阈值；把已有比例吸收到分数、把两侧目标幅度记为 1 时，`(3, 0)` 和 `(1.5, -1.5)` 的整对间隔都是 3，但前一对仍对 rejected 施加直接压力，后一对的两项都已停。这不保证共享参数的实际更新只改变一边，也不能从论文的长度控制得分推出长度偏置已消失；同设置的不同 margin 变体也可退步。要记录每侧的阈值、活跃率、原始似然与真正任务回归，并计 reference 前向和选参成本。信号不稳或人群变化时，保留普通 DPO、现有输出锚或更可信的偏好对，不从“整对差已够”替两侧验收。
<!-- source-family:SF-2025-ARXIV-2508-08466 -->

当偏好训练用于恢复剪枝后的生成器，相对margin与绝对拟合还可分成两条目标：先按当前student丢失的属性制备teacher优选、student较差的样本对，用偏好loss区分两者；另保留对teacher优选去噪输出的监督项，约束student不要只靠压低较差一侧赢得比较。后者是额外的输出拟合锚，不是原DPO自然保证，也不同于只缩放loser梯度。student与结构改变后重造pairs，能让监督跟随当前缺陷，却同时引入teacher偏差、筛选器人口和两项目标权重的耦合。

[VIP的受限视频压缩对照](https://arxiv.org/html/2508.03254v1#S3)支持这一恢复分支，不能将motion module参数减少等同整模型压缩，或将偏好评分恢复当所有视频属性无损：动态程度、成像质量仍有反退，且剪枝选择与评价共用评分器。应分别验原模型、剪枝未恢复及联合恢复的独立生成质量，并计全部teacher/student造数、评分、反复剪枝、两项目标训练与完整采样成本；输出锚也不保证每步teacher拟合单调。质量、评分或预算失配时，保较小剪枝、原模型或可信SFT恢复，不由更大margin批准无损压缩与实际加速。<!-- source-family:SF-2025-ARXIV-2508-03254 -->

目标margin也可以随pair的可区分程度改变，而不要求所有chosen/rejected拉开相同间隔：先用固定的回答距离提出目标，再从policy/reference的有符号log-ratio中减去这项目标后计算logistic loss。它改变的是训练压力，不是偏好标签或距离的真值权限；否定词、数值或安全条件只差少数字符，也可能决定两答案是否等价。[结构感知margin的受限对照](https://arxiv.org/html/2604.27733v1#S5.SS3)支持这条可试分支，不证明语义相近就应该平局、低surrogate loss保证真实排序，或loss在score上凸就使参数优化凸。理论还依赖假设类、可实现程度与剩余gap，有限ranking accuracy不能替代生成质量。距离模型、标签审校、训练和独立行为回归均付费；距离失准、容量难以满足间隔或质量退步时，保留原DPO、可信人工pairs和固定reference，不由更大的margin批准答案。<!-- source-family:SF-2026-ARXIV-2604-27733 -->

目标间隔还可由当前batch的policy分数提出，而不依赖固定语义距离：以当步margin的均值和标准差构造归一信号，经非负截断/指数映射形成逐pair目标，再停止梯度，把这份当步目标放进pairwise logistic比较。[受限自适应margin分支](https://arxiv.org/html/2511.09385v1#S4)让训练压力随人口改变，却没有得到oracle间隔；batch组成、近零标准差、指数尺度与label噪声必须进入目标身份，披露缺失处不能补默认数值guard。单次梯度标量的变化不证明完整共享参数轨迹或泛化改善，raw likelihood排序也不能无条件替reference-relative/长度变换后的顺序。重采样、judge/PairRM、训练选参与独立两侧likelihood和下游回归均计费；目标或质量失配时保原DPO、固定可信pairs与较小更新，不由更大margin批准真实偏好、稳定或安全。
<!-- source-family:SF-2025-ARXIV-2511-09385 -->

若只让固定reward model的pair margin产生一个正权重，再乘在原DPO logistic loss外面，改变的是共享参数下各pair的训练压力，不等在loss内部指定有限目标margin。[这类受限重加权](https://arxiv.org/html/2510.05342v1#S3)必须先分清两种目标：对可独立调节的单pair logit，正权重不改变原损失向更大logit下降的方向，不能由此证明存在有限最优间隔；若考虑正反标签的总体风险，还须按两方向概率和权重重新推导，而不是把单pair结论直接搬过去。共享参数、正则与有限训练可以改变实际平衡，但不补齐上述理论跳步。RM误差、截断及权重归一化也不自动提供噪声鲁棒，低margin未必总被加力；RM训练/前向、权重与超参搜索及独立chosen/rejected likelihood、KL和行为回归均付费。权重或标签失配、理论条件不合时，保留原DPO、可信pairs和更小局部pilot，不由更低加权loss批准真实偏好更好或安全。
<!-- source-family:SF-2025-ARXIV-2510-05342 -->

相对 margin 增长之外，还可在同一固定模型/样本上检查 winner 与 loser 的两条 score gradient：更新是二者带激励系数的差，只有它们的夹角、范数比和系数比相容时，局部梯度流才同时增加 chosen、降低 rejected。[RC 的有限诊断与校正](https://arxiv.org/html/2604.18239v1)据此用 stop-gradient 的反向缩放分别调整两项，forward loss 数值可以不变，实际梯度已经改变。这个条件带只属于单 pair、正激励和相应夹角下的理想连续更新，不自动覆盖 mini-batch 交叉项、AdamW 预条件或有限步；output-head 范数、EMA 和 clipping 只是廉价近似，不保证每 pair 都留在真实全参数条件带。梯度统计、训练和超参搜索都付费，初始弱基线恢复也不等充分训练后普遍增益；代理漂移、强基线无益或实际更新不相容时，保留原 DPO/偏好目标、独立 chosen/rejected likelihood 与 held-out 行为验收，不由 ratio 控制名称授予全程单调性。<!-- source-family:SF-2026-ARXIV-2604-18239 -->

扩散偏好训练还可直接读取两侧去噪输出的残差，作为前述参数梯度几何的廉价代理：在同prompt、noise与time条件下，若两残差内积为正，就按winner残差平方范数与该内积的比值限制loser反向权重，并加保守余量、截到[0,1]；非正内积时保留原权重。[这条受限分支](https://arxiv.org/html/2511.03317v1#S4)可以保持forward偏好分数不变、只缩放loser的backward信号，因此不是新增标签或reference-output anchor。它以更便宜的输出统计换掉全参数交叉梯度，却没有免去条件：真实内积仍含两分支Jacobian的交叉乘积，同prompt/time不证明近等距；代理范数、batch交叉项、optimizer与有限步曲率也可能使winner拟合变差。应绑定pair/noise/time、reference、输出归约、权重与实际更新身份，分别验两侧拟合和独立生成质量；原自动评分已有CLIP/aesthetic反退，不能用较好平均分认证真实偏好或每步单调。双侧求值、反传、余量搜索、采样与质量回归全部计费；代理失准、净质量或预算不足时，保原Diffusion-DPO、可信去噪目标/SFT或更小受检更新，不由safeguard名称批准无损训练与发布。

<!-- source-family:SF-2025-ARXIV-2511-03317 -->

偏好对象还可以从两份完整回答改为同一固定prefix下的两份词表分布，但“哪份应当被偏好”仍须独立验证，不能由构造名称授予方向。[一条受限分布偏好提案](https://arxiv.org/html/2510.04773v1#S4)先按log-prob筛词，再把所选位置的raw logits加回或减出，分别命名为强化与忘却；raw logit却可整体平移而保持原softmax不变，这种构造并不只由原policy分布确定。按其印式，`z=(-1,-5,-8)`只选最高项、幅度1时，所谓忘却分支反把该项概率从约.981升到.993；统一加10后原分布和筛选不变，该分支却变成约.0064。因此不采用这份命名方向或静默改成log-prob来补recipe；若分布对随当前模型刷新，detach与刷新时钟也必须声明，分布score偏导仍不能替实际参数更新签单调性。全词表/reference求值、分布对制备、forget/retain训练及独立行为与泄漏回归均付费；方向、支持或效用未闭时保可信普通pairs、已验目标或原checkpoint，不让较高遗忘代理分数批准真实信息删除。

<!-- source-family:SF-2025-ARXIV-2510-04773 -->

相对坐标也会留下一个容易被总 loss 掩盖的盲区。令 `Delta_theta = log pi_theta(y_chosen|x) - log pi_theta(y_rejected|x)`，`Delta_ref` 为同一对回答的 reference margin；普通 DPO 的 sigmoid 输入是 `beta * (Delta_theta - Delta_ref)`。当 `Delta_ref < Delta_theta < 0` 时，policy 比 reference 更偏向 chosen，相对 margin 已为正，sigmoid 的更新权重可能逐渐衰减，但 policy 自身仍给 rejected 更高的 sequence likelihood。因而 loss 下降不自动意味着 raw preference margin 已翻正。[一个受限分支](https://arxiv.org/html/2602.11902v1)把所有负的 `Delta_ref` 截为零，让 reference 不再以更负的起点提前满足该对目标；这是 objective 的改变，不是原 KL-constrained 最优解或生成正确性保持不变的证明。<!-- source-family:SF-2026-ARXIV-2602-11902 -->

这个修正仍信任 pair label：如果 reference 正确反对一个误标的 chosen，截断反而可能把 policy 更强地推向错误回答。验收要同时记录 raw chosen/rejected margin、各自 likelihood、相对 reference 的 KL 和 held-out behavior，而不能只看 relative loss 或 judge 总分；还要计入获取 reference logprobs 的必要 forward、缓存一致性及训练/搜索成本。作者同 SFT、同参数设置的有限对照支持这一失败条件值得单独检查，但主结果还混入 reference 与 margin 设置变化，不授通用胜出或全 pipeline 免费。标签质量、held-out 行为或 KL 回归失败时，保留原 DPO 与原 reference anchor，而不是把截断当作正确性门。

多个rejected也不必先平均其log-ratio再共用一个sigmoid：容易negative增多时，聚合loss可以下降而少数raw margin仍未翻正。一条受限分支先保留当前policy赋予更高likelihood的negative；若没有违序，再按negative likelihood聚类选靠近positive的一组，并按双margin调节各项scale。它改变训练人口和目标，不由数量分组恒等式证明梯度必然被压倒，也不把未点击或高likelihood认证为真实拒绝/语义相似。[必要机制与有限对照](https://arxiv.org/html/2605.00327v1)只支持所测多负例推荐协议，非所有DPO或开放生成的塌陷定律。全部负例评分、reference、选择/聚类及训练均计费；scale变化要另验gradient、KL、raw margin与held-out行为，标签噪声或选择偏置增大时保留经审校pair、固定scale或普通多负例目标，不由更低loss或局部Hit@1批准普遍改进。<!-- source-family:SF-2026-ARXIV-2605-00327 -->

多负例还可以来自曾提供蒸馏监督的教师，而positive由已蒸馏student另行综合：先吸收多份teacher轨迹，再让student在原任务输入和拼接教师材料下生成候选正例，以原教师序列作为加权负项，相对预蒸馏student定义偏好目标。[这一受限多教师分支](https://arxiv.org/html/2510.04142v1#S2)改变了target生产链，不让“student综合”自动拥有优于全部教师的标签权；教师之间也可能共享同一正确分支，把它们一概放进负侧可能压低可信支持。正例制备可见的额外材料、原任务prefix、teacher/reference身份、各序列归约与权重必须共同保存，并独立验证正负次序、最终任务和旧能力；给定标签后生成依据只是条件解释，不是盲发现或faithfulness证明。多teacher差异和自回归prefix变化不等时间中的真实concept drift，同输入下无交互亦不保证独立；同前缀可比支集上的平均KL目标不能替现实多教师一致性或错误消除签字。完整权重/正例筛选与数值规则未闭时，不拼recipe或把额外训练阶段的总收益归给单一loss。所有教师调用、候选正例、负项打分、两阶段训练与独立质量回归均计费；标签、支集或能力保持不稳时，保可信单teacher/已审校pairs、普通蒸馏与原checkpoint，不由平均文本指标批准真实概念对齐、无偏更新或普遍净收益。

<!-- source-family:SF-2025-ARXIV-2510-04142 -->

### Preference Scale 与 Optimization Scale 不应共用一个旋钮

Vanilla DPO 把 `beta` 同时放进 preference logit 和 loss gradient。这样做在目标固定、只需要一套简单 recipe 时很合理，
但它把两个本应分别回答的问题耦合起来：一是 preference pair 被假设有多大噪声，二是 optimizer 每一步应走多远。
因此在固定 learning rate 下，改变 `beta` 不只是改变 reference trade-off，也会改变 gradient magnitude 与 saturation；
两个 run 即使 loss curve 相近，也可能得到不同的 policy displacement。

一种实验性分支是先对 softplus preference loss 做中心化与尺度归一化，使 preference-noise scale 仍由 `beta`
表达，而 optimizer learning rate 独立拥有 update scale。该变换可以保持有限 `beta > 0` 下的最优解集合，
并让 `beta -> 0` 连续趋向线性 preference-margin objective；它解决的是参数语义与调参可解释性，不是 preference
data、reference identity 或 distribution shift。工程验收仍要分别记录 raw margin、gradient/update norm、实际 KL、
chosen/rejected likelihood 与独立行为评估，不能因为目标函数在数学上 argmin-equivalent 就假设有限步训练轨迹相同。

旧的单一 `beta` 在固定数据、固定 optimizer 且已有充分 sweep 的场景仍更简单；只有跨 scale 迁移、自动调度或需要解释
policy displacement 时，分离两种 scale 才值得增加新的配置与校准状态。

用原式可以直接看见这项区别。若 `m` 表示未乘 beta 的 relative margin，则 `L=softplus(-beta*m)`；对固定 `beta>0`，`(L-log 2)/beta` 只作正比例缩放和平移，最优解集合不变，其导数却变成 `-sigmoid(-beta*m)`。当 `beta→0`、`m` 固定时，该中心化目标趋于 `-m/2`。这是目标值与更新尺度的代数关系，不是有限学习率、正则或自适应 optimizer 下训练轨迹等价的保证。

换 reward 的**形状**则不只是缩放 loss。设 `s` 是一个回答长度归一的 log-likelihood。[AlphaPO 的受限对照](https://arxiv.org/html/2501.03884v1#S3)以 `r(s)=β(1−exp(−αs))/α` 替换 SimPO 的线性 `βs`，在 `α→0` 时回到后者。即便 `β`、目标 margin 和学习率不动，曲率也会改变 pair 的 reward 差及 sigmoid 权重；各回答的梯度还各自乘上 `r'(s)=β exp(−αs)`，所以同一 pair 内两侧的更新权重也会改变。作者在指定 Mistral、Gemma 与偏好数据上观察到非单调的似然位移，不能保证每条 chosen 上升或每个裁判都改进；当数据和行为验收不支持额外曲率时，线性 reward 仍较易理解和校准。<!-- source-family:SF-2025-ARXIV-2501-03884 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-10981:start -->
即使 preference scale 与 update scale 已分开，SimPO 的 `beta` 仍会通过 sigmoid saturation 隐式过滤样本，而 `gamma` 的有效含义又随数据集 reward-gap 分布变化；因此二者的联合 sweep 很难跨数据复用。一个有界 ratio-margin 分支先把目标从“持续扩大 gap”改写为“接近最优 margin”，再以 chosen/rejected reward ratio 消去 `beta` 对 margin 定义的影响，并用单一、有界的 `xi` 表达期望相对分离。`xi` 可以由训练前 gap 分布的 quantile 提议，但这只是可审计的初始化状态，不是数据无关常数。

这条分支不是给 `beta`、`gamma` 之外再增加第三个旋钮，而是以 `xi` 取代二者对目标 margin 的耦合调节。它减少重复联合试参，却新增 ratio normalization、初始分布估计与可能的 `xi` schedule；分布漂移、后期 target likelihood collapse 或归一化不稳时，仍应回退经过验证的 DPO/SimPO，并同时观察 raw gap、chosen/rejected likelihood、KL 与行为结果。exact-v1 只支持作者四个数据集以及 Mistral-7B-Instruct、Llama3-8B-Instruct、Gemma2-9B-Instruct，不证明免调参或跨数据集普适。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-10981:end -->

### 标签噪声需要观测模型，而不只是一个比例

Margin 与尺度已固定之后，仍要问观测标签怎样偏离目标偏好。重权、翻转混合和人口残差校正有不同的识别条件：减少某项更新不能证明标签已被修对，拟合观测概率也不自动恢复潜在意图。

噪声分析还须先定义标签怎样出错：固定概率独立翻转pair，与按真实reward gap作BT型随机选择不同，后者的错误集中在特定难度人口，平均噪声率相同也不能直接互替。[一项GPO首版的受限分析](https://arxiv.org/html/2510.01458v1#S3)在平衡双类、两个response token与vMF特征的早期梯度流里追踪reference-relative margin；这不是当前policy的绝对偏好、开放生成质量或全参数AdamW保证。RMSNorm后近同范数/均值集中不证明整个vMF与尾部，所印具体分离/样本条件也未覆盖其主要受控参数，不能由趋势相似或省去常数的界直接决定可接受噪声阈值。应分别保存reference、噪声kernel、特征/分离人口、优化窗口与真实held-out行为，并计原标签、噪声构造、reference/features、训练和回归费用；条件、标注或行为失配时，保留经审校pairs、原reference/更新配置和较小局部试验，不从“低于一半误标”或更集中embedding批准噪声免疫、继续训练或上线。

<!-- source-family:SF-2025-ARXIV-2510-01458 -->


标签审计还应把逐pair人口与优化器实际读取的聚合量分开：在固定feature的线性reward、BT期望损失及有限最优存在等条件下，不同标签概率若保留同一feature加权矩，就可给出相同的相关一阶条件。[受限标签翻转分析](https://arxiv.org/html/2511.09105v1#S3)由此说明少量标注变化可能复现某个聚合目标，但连续概率的L1距离、按有限重复数round后的翻转count和真实神经policy轨迹不是同一对象。任意攻击标签不能直接替成model-implied概率，未知embedding的自适应近似也不继承已知feature全局最优。应共同保存pair/标签来源、feature与模型版本、离散化和实际行为目标，分别验偏好、长度及安全/效用；同长度变化不认证同危害或其他行为不变。全部特征制备、约束求解/round、训练与独立回归均计费；条件、标签或行为支持失配时，保可信审校pairs、原reference与受控小更新，不由更少flips或相同聚合梯度批准标签真实、同policy和发布安全。
<!-- source-family:SF-2025-ARXIV-2511-09105 -->

偏好标签也可进入逐pair的 flip mixture，而不只在logit外乘一个正权重：联合学习可靠度w，以惩罚限制偏离可靠端；w=.5时偏好信号为零，低于.5则允许反向信用。[RW-DPO 的受限分支](https://arxiv.org/html/2610.41588v1)由此把attenuation、reversal和policy更新分开，但学得w不是错标真值，难pair也不自动应翻转。

单annotation识别需要oracle margin/可分与相应优化条件，不能让可行神经实现直接继承oracle consistency；更多训练pass的界还可能变差，局部PLC近差不等显著优势。标签制备、可靠度/policy联合拟合、全部passes、reference与独立行为回归均计费；识别条件、w或真实质量不稳时，保经审校pair、较弱稳健重权与原DPO/SFT，不由较低训练loss批准恢复真实偏好和发布安全。<!-- source-family:SF-2026-ARXIV-2610-41588 -->

翻转模型还应区分两份概率：潜在意图偏好为 p、实例翻转率为 ε 时，观测标签概率是 q=ε+(1−2ε)p。可用 pair 的长度、困惑度或 reward-margin 等对称特征提出 ε，并在 warmup 后交替拟合噪声模型和 policy；这改变了观测标签的 likelihood，不是仅给原 loss 乘一个可信度权重。但单凭 q 一般不能同时识别 p 与 ε：p=1/2 时任意 ε 都给 q=1/2，ε=1/2 时偏好信号也完全消失；交换 p 与 1−p、ε 与 1−ε 还会保留同一 q。学得噪声率因此不是自动找回的真标签。<!-- source-family:SF-2025-ARXIV-2512-00709 -->

[FA-DPO 的受限原证](https://arxiv.org/html/2512.00709v1#S3)支持这个有条件 likelihood 接口，不将已知真实转移的 consistency 赋给未知两者的联合神经训练；局部强凸、远离半概率和初始化等条件也不签全程线性收敛。合成噪声与所用特征相关，不代表任意真实人类误标，同数据的零噪声条件亦可反退。标签/特征制备、warmup、交替优化、reference 与独立行为回归均计费，随机抽测试子集不冒多次独立训练。识别条件或质量不足时，保可信审校 pairs、较弱重权与原 DPO/SFT，不由较低 noisy likelihood 批准真实意图已恢复、通用抗噪或发布安全。

若翻转率能从外部校准，除了拟合观测概率，也可直接还原干净损失的期望。令 `ℓ(y)` 为按观测方向计算的 DPO 损失，`ℓ(−y)` 为交换同一 pair 方向后的损失；在独立、对称、固定且已知的翻转率 `ε<1/2` 下，对 `[(1−ε)ℓ(y)−εℓ(−y)]/(1−2ε)` 的观测翻转取期望，即得未翻转时的原损失。[rDPO 的受限证据](https://arxiv.org/html/2403.00409v1#S3.SS1)依靠这项减法抵消逆向标签贡献，不是给疑似坏标签降权。越接近一半，逆校正越容易放大误差；log-linear 情形的次优界还依赖参考策略与样本的特征覆盖等条件，GPT-2/IMDb 的人为翻转不能证明实例相关的标注偏差可逆。校准或覆盖不足时保留审校 pairs 和普通 DPO 对照，不把无偏期望当作逐条真标签。<!-- source-family:SF-2024-ARXIV-2403-00409 -->

偏好噪声、离线支持与长度压力还可以在同一目标中分责，而不把难pair直接翻成错标：给每pair的BT logit增加L1约束的offset，长度项通过reward到policy的映射进入相对logit，再另加base分布的likelihood项。[DPO-COV的受限分支](https://arxiv.org/html/2510.05526v1#S3)在offline用偏好样本维持支持，online改用reference采样并反转该项符号；改变的是数据生产者/优化角色，offset不是真实错标证明，正的长度logit也不能脱离映射解释成部署奖励长答。理想bounded/realisable reward、coverage与全局求解前提不由神经LoRA满足；η为零时所写minmax又不约束policy选择，不能由该边界宣所有RLHF/DPO算法等价。原表超参/括号存在未统一口径，腐化及能力切片也有反退，因此不抄完整recipe或三风险全解保证。全部pair/在线采集、reference与RM、噪声/长度/支持系数搜索、训练和独立行为回归均计费；标签、支持或效用失配时，保可信pair修复、较弱正则/SFT与原reference，不让更高LCwin替真实纠噪、正确性或发布安全签字。

<!-- source-family:SF-2025-ARXIV-2510-05526 -->


### 从完整回答转向 Token 或分段反馈

Sequence sum 的前提是标签比较两份完整回答。若想把学习压力移到局部，先判断改变的是 pair 制备、直接计分 mask，还是 sigmoid 之前/之后的归约：改写数据仍可保全序列目标，改局部计分则需要额外信用假设。这些选择都不会隔离共享模型参数。

缩小偏好差异还可以先改pair的制备，而不改loss里的token权重：对同一instruction、response与checklist，让SFT critic采多份完整评价，选一份含错误判决的critique作为rejected；保留其中与参考判决一致的段，只从同critic的候选里替换不一致段，拼出chosen，没有可靠替代便弃用该pair。[IF-Critic的受限分支](https://arxiv.org/html/2511.01014v1)用这种局部编辑减少无关文字差异，但参考判决仍由teacher、规则与一致性筛选产生，不因称为expert或chosen就成为独立真值。Checklist、逐段对应、参考标签及替代候选都须随pair保存，并重新核整份拼接后的解释是否仍一致。<!-- source-family:SF-2025-ARXIV-2511-01014 -->

这种数据编辑仍可由普通全序列DPO消费，不等只给改动段反传：第一次替换之后，即使后段文字相同，自回归prefix已不同，后续logprob也不保证抵消。若另加chosen的SFT项或改mask/reduction，又是独立的训练选择，不能把全部收益归于局部编辑。Teacher生成、交叉核验/计数、全部自采候选、拼接筛选、reference与critic训练及独立逐约束/整答回归均计费；更高条件agreement不保证漏项已消除、全部能力无损或更低总成本。标签、段间兼容或净质量不合时，保留可信普通pairs、原SFT与独立规则/人审，不由更小文字差异签发正确credit或可靠训练reward。

同样地，把 response-level margin 重新分配到不同 tokens，也已经改变了 reward attribution 与局部 KL geometry，而不是实现细节。若 preference 的关键差异确实集中在少数 span，token weighting 可能比等权求和更有效；但权重 policy 必须是可版本化 artifact，并与原始 pair、reference checkpoint 和 reduction 方式一同保存。一种受限方案让冻结 reference 以 chosen/rejected 交换顺序执行两次 pairwise-judge prompt，从 verdict token 的 attention 中提取、归一化权重，并显式处理 attention sink。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-21883:start -->
Pair label owner 仍决定相对偏好，weight extractor 只提出 token credit，objective owner 冻结 reduction，optimizer 才提交更新。Attention 不是因果解释，也不是 preference truth；这种启发式还增加两次 forward、layer/head 选择、顺序敏感性、sink correction 与 judge bias。若 swap invariance、weight stability、chosen/rejected likelihood、KL 或 held-out behavior 回归失败，应回退 vanilla sequence-sum DPO，或只使用经过验证的 token/process labels。现有证据限于作者的 instruction-following 数据和较小模型，不证明 attention 权重可跨模型迁移或更高 judge score 等同更安全的行为。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-21883:end -->

局部mask还可由同一teacher状态下的动作差异提出，而不是把整条失败轨迹全标负：重放成功teacher的context，让固定preadaptstudent在相同状态重采response，只对实际tool execution不同的步骤构成偏好；function不同可同时比较summary与execution，function相同而args不同则只计execution，reasoning仍作prefix但不计直接loss。[LearnWeak的受限构造](https://arxiv.org/html/2605.28775v1#S3.SS2)用这条分工减少重复监督，却不由teacher成功证明其动作唯一正确，student差异也可能是另一条可行路径。固定student发现弱点不等逐轮在线适配，mask排除reasoning更不保证共享参数更新后其行为不变；teacher/verifier共同错、teacher-prefix分布偏移与基础CUA能力缺失仍会失效。全部双轨迹、重放、失败与训练成本均计费；pair资格或独立任务回归不足时，保留可靠普通pairs、经验证过程标签与原checkpoint，不让动作类型差异自签错误真值。<!-- source-family:SF-2026-ARXIV-2605-28775 -->

负样本也可以随 student 变化周期刷新，而把正负两侧始终钉在已有 expert state：先以 SFT 学会合法动作，再冻结 reference，每轮从当前 student 采若干单步候选，过滤不能解析或与 expert 等价的项，只从剩余项选较高概率的备选；没有有效备选就跳过该 state。[一条受限离线分支](https://arxiv.org/html/2607.10601v1#S3)再让同一 schema view 同时重绘 state、正负 action 及 tool 名称/说明，以 chosen likelihood anchor 保持正样本支持。这改变 pair 的生产与表示合同，不让不同序列化成为虚假偏好，也不因刷新当前 student 就变成访问新环境状态的 online RL。动作不同并不自动是真错；专家资格、等价/parser、采样快照、跳过人口、reference、view 与长度缩放须随 pair 保存，插入错误/修复历史还要另验当前目标是否仍保义。初始化的独立 logit 梯度对齐不保证共享参数训练全程同向，平均 schema 梯度接近零也不独自消除经过非线性 DPO 权重后的相关；这些限制不否定有限 augmentation 的实际作用。额外采样、解析/重绘、refresh、anchor/reference 前向和独立动作/终局回归均计费，单步时间比不是总训练费，更多轮也可过拟合。专家覆盖、语义或预算未验时，保固定可信 pairs、普通 SFT 与原 checkpoint；需要探索 expert 状态外的路径时另行执行环境交互，不由离线一步偏好提升批准完整轨迹正确或通用 rollout 替代。

<!-- source-family:SF-2026-ARXIV-2607-10601 -->

局部偏好还可由固定 prefix 后的续写结果制备，而不把整条失败回答的标签复制给每个 token：[受限数学分支](https://arxiv.org/html/2606.25524v1#S4)以多次续写估计相邻 prefix 的 gold 成功率，在显著下降的候选位置比较若干替代 token，再只对原 token 与较好替代施加 reference-relative 单位置偏好。它使用训练可见答案、当前 policy 与采样预算，不是发现唯一首错或给部署一个可用 oracle；逐位置的 plug-in 阈值也不提供整条 trace 的多重比较保证，有限连续零估计不证明不可恢复。低熵且 greedy 的失败位置与不确定/采样偏离位置都可出现，但同等直接更新位置下，前者在有限训练中较难获益，加入更多这类 pairs 反可降质，不能把高置信失败全当更值得监督。局部 loss 不隔离共享参数，greedy 评价重复也不等多训练 seeds；较少非零 loss 位置与较短更新时间须另计每 prefix、每替代的全部续写、筛选和原能力回归。答案、采样或净质量支持不合时，保可靠 sequence pairs、原 checkpoint 与独立推导检查，不由一次恢复或词面 token 替换批准真实过程因果和端到端降本。
<!-- source-family:SF-2026-ARXIV-2606-25524 -->

偏好单元也可以来自可解析结构，而不只按文本长度切片。一条[受限的结构化监督分支](https://arxiv.org/html/2611.03298v1)以parser提出合法next-token集合，以问题片语对应的AST decision定义语义单元，再以clause依赖边定义联动单元；改变问题要求后，比较完整传播依赖的候选与只修改源clause的近错候选。语法合法token质量项、选定位的reference-relative对比与参考答案及正候选的全序列SFT共同训练，不能把不同reference/beta条件的公式拼成一条精确等价loss。局部mask只限制直接计分位置，不隔离共享参数更新，也不保证所有原正确输出概率不降。有限反例数据库能证明两query不等价，却不能独自裁定哪份符合问题意图；positive仍依赖可信reference或语义核验，未搜到反例也不证明等价。受测同数据SFT对照支持这一监督选择的局部收益，三阶段纠错、教师与人工标签、反例搜索、额外候选前向及检索都仍付费。语义资格、dialect或完整预算失配时，保留普通SFT/可靠偏好对与独立执行回归，不让parser接受替代语义正确。<!-- source-family:SF-2026-ARXIV-2611-03298 -->

另一种目标变化不调整 token 权重，而调整偏好反馈经过非线性函数的单位。令每段的 reference-relative log-ratio margin 为 `u_s`，普通 sequence DPO 先聚合为 `-log sigmoid(sum_s u_s)`；分段反馈则使用 `sum_s -log sigmoid(u_s)`，两者不等价。[一个受限分支](https://arxiv.org/html/2602.09533v1)区分 token 长度与 feedback segment 长度，通过 EOS padding 的固定段长或固定段数等分，把 prefix-wise Bradley–Terry 假设落实为局部目标；只有单段时才回到原 sequence loss。Pair、分段规则、padding 与 reference identity 因而都属于 objective artifact，而不只是 batch 实现。<!-- source-family:SF-2026-ARXIV-2602-09533 -->

用两段来检查这次改动。若第一段贡献 `+3`、第二段贡献 `−2`（已含 β），整句间隔为 1，继续推大任一段的损失斜率绝对值都是 `sigmoid(−1) ≈ 0.27`。分段求损失时，第一段约为 0.05，第二段约为 0.88。把总损失除以段数能改变整体尺度，却不能消掉这两个方向受到的相对压力。若评审只看过终局，第二段真的该被如此用力地改写吗？

分段增加反馈频率，却没有增加真实过程标签：把一对完整回答的偏好继承给各前缀，不证明每一步正确，异长度回答中序号相同的段也未必语义对齐。不同前缀上的 reward shift 不自动抵消，全序列 energy 的全局 Boltzmann 归一也不自动等于逐条件归一的乘积，因此不能由此保证原 reward 或原 KL 最优解不变。作者受测细度有反退，更细不是普遍更好；生成长度也可能大幅增加，粒度搜索、训练和输出成本需另计。缺乏可靠 prefix 偏好或无法承受这些代价时，保留普通 sequence pairs，或采用真正经过验证的过程标签，不把该局部目标当作免费 step credit。

等长切段之外，语义边界也能定义局部反馈单位：reasoning trace 与 final response 可能一段拒绝而另一段泄露，整条偏好会掩盖这种异向失败。一条受限分支用显式结束标记分开两段，分别取得 harmfulness proxy，再为两段独立的 DPO loss 分配权重；这既不同于全序列一个 sigmoid，也没有取得真实逐步骤信用。[必要接口与有限同数据对照](https://arxiv.org/html/2602.21346v1)支持这种分责，但原文的 binary mask/连续权重命名和 pair threshold 说明不一致，段间 score 差异还可能异号或分母为零，不能直接当作已完备、非负加权的实现契约。三类 judge、额外采样与训练均有成本，proxy 可误签安全且调参会退步；权重人口、数值 guard 或独立行为未验收时，保留普通 sequence DPO 或经验证的过程标签，而不从局部 attack-rate 下降推出普遍安全。<!-- source-family:SF-2026-ARXIV-2602-21346 -->

没有成对偏好时，token监督压力也可从utterance级标签派生，而不把整句好坏当真实逐token标签：分别用正常与翻转标签训练两份policy，在相同文本和真实prefix的speech-token位置取log-ratio，经clamp和有符号指数形成权重，再交token级KTO目标。[TKTO的受限分支](https://arxiv.org/html/2510.05799v1#S3)分开标签producer、权重producer和decoder消费者，却不由两policy分歧识别错误音素或因果发音credit；翻转句标签也不是已知坏token。Speaker/codec、prefix、两训练人口、clamp与sum/长度归一须共同保存，未闭概率支持和baseline计算不补完整recipe。非paired只免同prompt配对，不免binary判定、候选筛选和额外训练；不同数据量/人评人口不能全归token定位。全部teacher句子/多候选、ASR与发音核验、两policy/reference、codec/目标训练和独立自然度/原能力回归均费；谱系、标签或质量失配时，保可信utterance KTO、paired监督与人工听音，不由高tokenweight批准正确发音、无人标或净降费。

<!-- source-family:SF-2025-ARXIV-2510-05799 -->

局部反馈还可来自采样器实际拒绝过的表达，而不是先比较两份完整回答：检测到目标短语后回退到其起始token，降低该选择的概率再采样，据此收集原token与替代token的局部监督；训练时只在这些局部位置对被拒/替代token的logits施加偏好压力，并以参照logits约束未针对的词表坐标。[Antislop/FTPO的受限分支](https://arxiv.org/html/2510.15061v1#S5)将昂贵的backtracking尝试移入离线目标，不把词表局部MSE当成所有prompt的分布保持，也不等原sequence DPO。Soft escape仍可能放过目标表达，作者backtracking有明显吞吐代价，适配后原任务也可退步；表达更少不认证事实或安全。目标pattern/边界、原模型、重采人口、loss与reference须共同保存，全部废样本、LoRA/调参和原能力回归均计费；模式、质量或净预算不合时，保可审计普通解码、可信pairs与原checkpoint，不由局部抑制率批准无损或普遍净速。

<!-- source-family:SF-2025-ARXIV-2510-15061 -->


### 多目标偏好需要分别保存排序、权重与可行性

Chosen 只表示比 rejected 好，可能两者都差；若有多个评价轴，还可能在一个轴更好、另一个轴更差。因此要先声明排序规则，再讨论权重如何作用于更新。

相对质量也不能把多个目标压成同一个胜负标签：按 helpfulness 排出的 chosen，可能反而不如 rejected 安全。一条受限分支重新收集当前模型暴露的攻击与 responses，按帮助性组成 pairs，同时独立保存两侧 safety score 的有符号差，在 policy/reference 的 preference margin 中加入额外目标项。这里，pair 的排序依据、辅助目标的方向与权重、训练 judge 和独立评价者各有自己的身份；“chosen”不能自动解释为各维度都更好，训练 judge 的高分也不是发布安全性。<!-- source-family:SF-2026-ARXIV-2603-07017 -->

[小模型的多目标对照](https://arxiv.org/html/2603.07017v1#S4)只支持这一条件接口，不支持免费自对齐或普遍安全恢复。原文 unsafe 阈值方向在正文与附录不一致，应先消歧，不能直接抄入筛选器；去掉目标中的权重分母又改变 sigmoid 的有效尺度，需与前面的 preference/optimization scale 分责一起检验，而不是当作保持原目标的稳定化。实验先用有害 QA 弱化拒答，不证明安全先验全部消失，部分正常问题帮助性和人工安全评估仍有反退；减少 preference 条数也没有计尽 reset、攻击生成、judge 与训练成本。目标冲突、score 漂移或回归失败时，保留独立审校的普通 pairs、明确安全约束与固定 reference，不让同一闭环同时定义标签和最终真值。<!-- source-family:SF-2026-ARXIV-2603-07017 -->

<!-- semantic-body-binding:SF-2025-ARXIV-2511-06222:start -->
目标优先级也可先写入偏好对的比较规则，而不把各轴加成一个总分：先比较primary分数，只有相同才用secondary决定chosen，再用这些pairs训练policy。[受限词典序分支](https://arxiv.org/html/2511.06222v1#S3)将标签的排序义务与训练权重分开，却不使自评primary成为真实安全值，也不等于每个回答已超过绝对阈值。分数协方差行列式小可能只是两轴相关，不认证标签可信；两轴有符号差相加再取绝对值还会抵消，应独立核pair准入、权重与零分母，而不能由“有序”补成完整loss。有限正最小primary gap、secondary范围与reference偏斜影响理论排序，另一平方目标的最优点也不能替实际length-normalized训练签字；标签优先不保证生成概率同序、全部属性不退或绝不牺牲安全。全部候选/自评/修订、筛选与超参搜索、policy训练及独立分轴回归都付费；分数、支持或行为义务失配时，保可信审校pairs、明确外部安全约束与原DPO/SimPO，不由词典序或较高合成总分取得部署放行权。<!-- source-family:SF-2025-ARXIV-2511-06222 -->
<!-- semantic-body-binding:SF-2025-ARXIV-2511-06222:end -->

有确定可行谓词的候选还可以先按本轮支持分组，再分别启用偏好更新，而不把不可行解与可行域内的质量差压成同一加权胜负：全组尚无可行解时，用声明的违约/目标代理引导探索；可行与不可行同时存在时，增加两类之间的分离；已有至少两份可行解时，再按原目标细化它们的相对概率。[受限约束偏好分支](https://arxiv.org/html/2511.10148v1)因此把候选资格与更新目标分责，不保证下一次采样仍可行，也不让有限候选中的最好解成为全局最优。Margin若仍取自Lagrangian比值，就继续依赖乘子、单位与正分母条件，不能由分支名称宣布无超参；当前predicate也只验证明确编码的约束。应保存候选生成器/预算、可行判据与各子人口、目标/违约尺度和实际启用loss，再分别报告可行率与可行子集质量；从多次采样挑到一份可行解不等单次policy满足硬约束。全部候选、谓词/偏好构造、训练/选参与独立可行性回归均计费，小比例追加epoch不免底座预训练及完整搜索。可行支持稀缺、数值或质量费用失配时，保原约束solver、经核可行示例与较简单更新，不由偏好margin或局部近零违约率替真实执行授权、普遍最优和LLM迁移签字。

<!-- source-family:SF-2025-ARXIV-2511-10148 -->

多个偏好目标还可以分别计算梯度，再求组合系数，而不先把标签压成一个总分。这里必须区分求系数的几何与实际参数更新：先用各目标梯度除以相应 loss 来求 simplex 上的系数，再将系数用于原始梯度，已经不是在同一归一化空间执行共同下降；loss 数值也不是距各目标最优解的距离。[受限多目标偏好对照](https://arxiv.org/html/2604.20685v1)支持把系数选择与应用分开作为实验分支，不授予原归一化 MGDA 的共同下降或 Pareto 保证。各属性的 pair 人口、重采样、loss 尺度、组合状态与最终 optimizer 都须保留；Gram 矩阵、额外梯度和多维 judge 同样计费。总体 judge 分提高仍可伴随单属性退步，自动 judge 的合成参照也不是真实人类 Pareto frontier；目标尺度或独立质量失配时，保留固定权重、原归一化组合与分维验收，而不靠组合系数替代发布约束。<!-- source-family:SF-2026-ARXIV-2604-20685 -->

多条件生成的偏好也可分成两份context pair，而不把文字与控制图的差额压进同一margin：围绕共享anchor固定一类条件构造文字对，另从anchor提取新条件、在目标文字下重采另一对，分别计算两个Diffusion-DPO sigmoid，再以停梯度的loss比例重权相加。[BideDPO的受限分支](https://arxiv.org/html/2511.19268v1#S3)改变了偏好人口与饱和接口，不证明两对只改变纯语义单轴，更不使共享参数梯度正交或每步都让两个目标下降；loss大小也不是梯度范数/夹角。应共同绑定anchor/条件extractor、生成和reference快照、正负筛选、noise/time配对与batch归约，不能由生成器能力有限推新样本必是有效negative。条件回读和文字judge是各自proxy，失败MSE乘常数也不构成两轴都通过的严格gate，需独立双轴与原能力验收。局部偏好和质量改善仍有style/条件反退，更多迭代亦可更差；每轮制数据与训练的实际GPU小时、废弃样本/筛选、完整采样和独立回归均计费。标签轴、梯度或净质量失配时，保审校过的普通pairs、固定权重/单目标与明确条件核验，不由两个sigmoid批准完全解耦、严格共同下降和无限迭代净增益。<!-- source-family:SF-2025-ARXIV-2511-19268 -->

若固定辅助权重不能表达各类安全目标的不同缺口，可以另存每类非负控制系数，按离线 pair 的 policy/reference margin 构造 violation proxy，再反馈调整各类训练压力；目标也可以选择当前最大的加权项，而非把所有项直接求和。这样增加的是带类别身份的训练 controller，不是从偏好标签直接得到部署安全约束。最大项聚合与标准求和 Lagrangian 不是同一目标，少量系数也不自动形成所需的慢时间尺度；局部梯度解释不能签发收敛、KKT 或每步可行性。<!-- source-family:SF-2026-ARXIV-2604-17299 -->

controller 必须保留测量人口与分母：类别和不安全事件的联合质量不等于给定该类别的不安全率，`1−sigmoid(β margin)` 也只是离线 pair proxy，不是当前 policy 的真实 unsafe 概率。[受限类别反馈对照](https://arxiv.org/html/2604.17299v1)仍有安全、能力与过度拒绝的切片取舍，不能由平均改进推出各类阈值已满足。类别标注、一致性过滤、reference/控制状态、更新和独立行为校准均计费；proxy、类别支持或 held-out 质量失配时，保留可信普通 pairs、固定权重与独立安全评价，真实工具权限和高风险 effect 仍交确定性 gate，而不让离线 controller 批准部署。<!-- source-family:SF-2026-ARXIV-2604-17299 -->

这种相对质量还要拆成**生成器能力差**与**同一 pair 内的质量差**。用更强模型生成 chosen、更弱模型生成 rejected，可以扩大两侧差距，却同时改变来源、风格和推理分布；仅凭最终答案对错也不能描述 pair 的全部信号。一条受限的数据选择分支先冻结 generator identity、共同 prompts 和 verifier，再用独立 judge 比较 factuality、step coherence 等维度，选择差距明确的 pairs，同时保留正确/错误方向、随机同预算子集和域外 outcome 对照。

这增加了 judge 调用和选择偏差，也可能把 judge 偏好的连贯风格误当成有效推理。[受控 reasoning 实验](https://arxiv.org/html/2604.08723v1)在同一组 3,500 prompts 上发现，四种正确/错误配对方向都能带来小幅数学收益，但正确对错误仍最好；不能据此取消正确性标注。较大 generator gap 与域外收益、step-coherence top-k 与数据效率的关系只在该 Nemotron-8B recipe 中成立，未证明单一维度的因果贡献或任何任务都优于随机样本。预算不足、judge 失配或迁移退步时，保留经 verifier 检查的 pair 与分层随机采样，而不是把“大差距”写成通用质量保证。<!-- source-family:SF-2026-ARXIV-2604-08723 -->

视觉生成中的 pair 质量还可以控制非目标差异，而不只是拉大总体好坏差距。一条受限分支把正确与损坏的目标文字放进同一次左右拼接生成，借共同背景、共享生成噪声与边缘条件约束两侧，再切开并用视觉语言模型过滤。这样提出的是“尽量保持周边一致、只比较目标文字”的近似局部配对；它与交换 teacher 来源或只按 judge 差距筛选不同，但同一次生成和像素层面的共同项不证明共享 U-Net、Attention 中的网络梯度精确相消。<!-- source-family:SF-2026-ARXIV-2602-06355 -->

控制条件也会改变训练人口：teacher 生成、文字损坏规则、边缘控制与 VLM 过滤共同决定留下哪些 pairs，并增加生成和审校成本。受限 OCR 对照支持在所测文字生成设置中继续比较这种 pair 与背景变化 pair、DPO 和 chosen-only SFT，不支持任意视觉偏好或精确梯度局部化；四次生成和 bootstrap 也不是四次独立训练。背景控制或负例失配时，应保留普通经审校 pairs，并独立检查目标文字与非目标画面是否一起退步。

## Chosen Probability 也可能下降

DPO 只要求 chosen 相对 rejected 的 policy/reference margin 增大。某些更新可能主要通过大幅降低 rejected probability 实现，chosen absolute likelihood 也可能下降。

因此监控应同时包含：

- Chosen/rejected policy logprob。
- Chosen/rejected reference logprob。
- Preference margin 与 accuracy。
- Response length 和 format。
- Independent task/human Evaluation。

只看 DPO loss 会掩盖模型通过哪一侧改变 margin。

一个归一化分布反例就足以说明这一点。设同一 prompt 只有 chosen、rejected 和 other 三个候选，reference 对三者均为 `1/3`。Policy 从 `(0.30, 0.20, 0.50)` 变成 `(0.27, 0.10, 0.63)` 时，chosen 概率下降，但 chosen/rejected 的比值从 `1.5` 升到 `2.7`；`beta=1` 时 pair loss 从约 `0.511` 降到 `0.315`。这只是“低 loss 不蕴含 chosen 绝对概率上升”的构造，不声称任意一次 SGD 都会沿该路径；下面的梯度诊断才检查实际更新能否出现这种变化。

这条路径只说明分布允许两侧一起降。要看更新为何可能走到这里，沿用前面的 `g_w` 与 `g_l`。单对样本做一次足够小的普通梯度下降，记正系数 `c = 学习率 × β × sigmoid(−u)`，则 chosen 的对数概率一阶改变为 `c (‖g_w‖² − g_w·g_l)`，未乘 β 的间隔却改变了 `c ‖g_w − g_l‖²`。若在某点只有一个可动方向，沿它两条对数概率的斜率分别为 1 和 2，更新就走 `−c`，两侧约降 `c` 和 `2c`，间隔反而增大 `c`。这才是需要分别监控两侧的原因；换成混合批次或自适应步长，应代入实际参数位移再验。

相对margin改善也不保证`Δp(chosen)−Δp(rejected)≥0`，更不能仅从两者都下降推出质量必流向当前最大概率回答；概率步长还取决于各自初始概率与log-prob梯度的内积。一条[双层偏好优化分支](https://arxiv.org/html/2507.07723v1#S3)把SFT子问题及其value-function约束嵌入上层DPO，用有限内循环近似下层解，另可加入chosen NLL。它提供可试的初始化/更新协调机制，不使原稿的强概率流向命题成立，也不由有限内循环获得精确双层解。额外SFT梯度、内循环、正则与独立能力回归都付费；所测小模型GSM8K/摘要结果只支持局部取舍。初始化、概率轨迹或旧能力不稳时，保留标准SFT→DPO、已验NLL与较保守更新，而不把较低loss批准绝对单调或生成质量保证。
<!-- source-family:SF-2025-ARXIV-2507-07723 -->

### 从对称 Pair Gradient 到 Probability-geometry Gate

Vanilla DPO 假设每个 retained pair 都应推动 chosen/rejected margin。数据经过充分审校、pair preference 与 reference
policy 的局部改进方向一致时，这一旧方案简单且可复现；但 pair 只表达相对偏好，并不保证它对当前 policy 的 chosen
与 rejected 概率同时产生期望方向。直接累积所有梯度，可能主要压低 rejected，甚至让 chosen likelihood 一起下降。

因此可以把 [rejected response 的 probability geometry](https://arxiv.org/html/2605.02626v1#S4) 作为 **update sensor**：当负梯度继续作用于已经处在极低概率
区域的 response、容易放大 valley collapse 时，显式 gate 衰减 rejected-gradient magnitude；其他区域仍保留标准
preference update。最后仍由 optimizer 在同一 checkpoint、batch 和 learning-rate contract 内提交更新。Gate 调制的
是 rejected 方向的梯度流，不拥有“偏好是否真实”的判决权，也不是对整条 pair 做 gradient-conflict admission。被门控的是一侧的梯度系数，不能由此推出全参数梯度范数或 optimizer 实际位移的硬界。

```text
preference pair + reference identity
→ rejected-response probability geometry
→ gated rejected-gradient magnitude
→ optimizer applies the gated gradient
→ chosen likelihood, margin, KL and task evaluation
```

它用额外梯度统计、阈值校准与潜在 selection bias 换稳定性；错误 gate 可能丢掉困难但有效的 preference，batch-level
统计也可能掩盖 subgroup conflict。高质量、同分布数据或 gate 不能可靠校准时，原始 DPO 加独立 likelihood/KL 监控
仍是更清楚的基线。现有 exact-v1 实验支持若干架构与 preference datasets 上的条件现象，不证明对任意 optimizer、
数据噪声或长期行为都更优。

<!-- source-family:SF-GRADIENT-GATED-DPO -->

更新系数还可以读取前瞻代理，而不只读取当前rejected概率：在同一response历史上，将reference与current的逐token logits沿二者差方向外推，再用所得分布计算正负score-gradient的系数，并停止系数梯度，实际反传仍通过current policy的log likelihood。[FPA的受限偏好分支](https://arxiv.org/html/2509.19893v1)由此改变更新权重，不把外推分布当作真实未来optimizer轨迹；对称系数主要缩放pair步幅，非对称系数还可改变正负方向比例。词面共享不等同同context梯度，共同likelihood变化也不证明特定token的唯一因果；原文RPO展开式的正项符号与总系数定义不合，因此不照录完整配方。若已有reference缓存只是sequence分数，外推仍需逐token logits，额外reference计算、保存/I/O、softmax、超参搜索与独立新旧任务回归都计费。所测数学题/模型的部分配置仍反退，过强外推也会压低有效学习；proxy、缓存身份或质量预算不合时，保留原DPO/SimPER、更小更新和可信pairs/SFT，不由“future”或较低负项系数授无遗忘、梯度全程有界或免费训练。

<!-- source-family:SF-2025-ARXIV-2509-19893 -->

相对偏好margin还可能漏掉两侧共同漂移的表示：训练后与base的最终hidden差可分成共享offset和逐位置residual；前者若经unembedding集中抬高某个词，即使chosen/rejected排序继续改善，实际生成也可能退化。[ECHO的受限干预](https://arxiv.org/html/2610.29410v1)支持这种失效通路，但score共同平移的不变性不等hidden平移精确抵消，offset的norm、对词方向和原basegap也不能混成单一报警阈值。所测textbookDPO保持低demand时未崩，部分长训练则由residual继续形成well；正则在少量配置有效，不授全家族修复。双checkpoint探测、投影、全部训练/生成与独立质量回归均付费；信号或生成质量不稳时，保留原checkpoint、较小更新和独立行为验收，不让高ranking分或一项offset修复自行批准发布。<!-- source-family:SF-2026-ARXIV-2610-29410 -->

同一 batch 中的负 margin，也可以分别驱动两种保守提案：第一项在 warm-up 后，按交换 chosen/rejected 能降低的当前 loss 分配稀疏、总量受限的软标签混合；第二项只对混合损失的高分位尾部提出软 cap。前者改变监督方向，后者限制当前损失尾部，两套预算不能互相代替，难 pair 或负 margin 也不能被直接认证为错误标签。[wDPO 的受限方案](https://arxiv.org/html/2603.07211v1)明确停止 label weight 与 batch cap budget 的梯度，却未明确 quantile threshold 和逐样本 cap weight 的完整梯度路径，因此这里只采用分责接口，不抄成已证明的纯梯度缩放或参数梯度硬界。稀疏分配、quantile、warm-up/预算校准与独立安全/能力回归仍计费；受测 judge 的改善既不普遍，也不授发布安全。批次构成、标签方向或训练回归不可信时，保留审校后的 vanilla DPO、独立 likelihood/KL 与行为评价，不让优化中的自信代替偏好真值。<!-- source-family:SF-2026-ARXIV-2603-07211 -->

前述 rejected-response probability gate 调节已有偏好对的更新幅度，不改变标签；扩散生成中若同一对图像在不同偏好维度上冲突，还可选择另一条受限监督分支：保留经明确 proxy 共识筛出的 clean anchors，将其余 pair 视作未标注，再按去噪时间段用当前 DPO margin 符号提议局部标签、以分时阈值控制准入。这里增加的是标签的时间身份与自举过程，不是用梯度大小重新证明人类偏好；原 pair、proxy 版本、checkpoint、时间段与阈值都要进入训练 lineage，clean anchor 不能被伪标签静默替代。

margin 只是模型自身 confidence proxy，晚段信号可能更弱；用于阈值调整的 clean 样本不能同时冒充独立最终校准集。多维共识也可能抹掉真实偏好分歧，组间 variance 分解不证明训练必然收敛到次优或自举必然修复。[该分支](https://arxiv.org/html/2604.24952v1)需独立行为评价，并把 proxy 调用、筛选覆盖损失及迭代训练成本与对应质量分账；标注或阈值失准时，回退经审校的 vanilla DPO 或可信分时/process labels，不把有限视觉模型结果写成通用偏好恢复保证。
<!-- source-family:SF-2026-ARXIV-2604-24952 -->

如果目标是修正 synthetic preference 对同一目标人口的系统偏差，而不是按时间段重新提议标签，还可保留另一条统计分支：先计算全池的 pseudo-label loss，再在代表性的人工标注子集上计算 `true-label loss − pseudo-label loss` 的残差均值，并把它加回全池 criterion。对固定 policy 参数、同目标人口和代表性抽样，这个期望身份能抵消 pseudo criterion 的平均偏差；它不是说有限训练得到的 policy 无偏，更不是每个样本的伪标签已变正确。只挑容易审校、偏好鲜明或高置信样本的人为筛选，不自动满足同人口条件，需有可信采样/权重依据才可采用。

标注稀少会放大残差噪声，pseudo annotator 的独立性也要单独检查：独立 nuisance 数据或有相应假设的 cross-fitting 才能支撑所需统计条件，当前 policy 在同标注数据上自训练可能把 correction 拟合成零。[受限原始证据](https://arxiv.org/html/2602.06195v1)的 diffusion 实验并非处处胜出，原损失式与导数还有符号不一致，因而这里只保留估计器接口，不采用其具体 BCE 写法、收敛 rate 或网络权重距离保证。标注、synthetic 调用、残差和额外 forward 都需计入成本，发布仍靠独立行为评价；人口失配、方差过大或独立性无法核实时，回退代表性真实标签上的 DPO，或先保持既有 clean-anchor 分支，不用“debiased”名称签发质量/安全承诺。<!-- source-family:SF-2026-ARXIV-2602-06195 -->

### 生成器没有直接 Sequence Likelihood 时，代理需要重新定责

自回归模型能按 token 计算完整回答概率；扩散或 consistency 训练常用去噪误差构造可计算比较。此时先确认 margin 对应哪个量，再选分类 loss、候选聚合和输出锚，不能从相同的 sigmoid 外形继承原始 DPO 的密度与 KL 解释。

前面的 DPO 推导依赖 policy/reference 的 log-probability ratio；若生成器是 consistency model，另一条分支用 PF-ODE 轨迹上相邻两点的一致性 residual 构造偏好 margin：冻结 diffusion model 推进到较早时间点，以固定 consistency reference 的较早端输出为 target，比较 trainable 与 reference 在较晚端各自到该 target 的距离，再对 chosen/rejected 两个 reference-centered residual 作 sigmoid loss。它拥有的是一个可训练 surrogate，不是已经证明等于 endpoint density ratio；fixed reference 也不是随更新的 EMA。[精确目标及受限反侧](https://arxiv.org/html/2602.13055v1)只支持该替代接口，不能继承普通 DPO 的精确概率/KL 保证，或把同时变化的 curricula、rank、分辨率和 sampler 收益都归于 residual。两点构造、solver/reference identity、额外前向、训练成本和独立质量回归都要验收；proxy 失准或 reference 不再适配时，回退经审校 pairs 的普通 Diffusion-DPO 或可信生成目标，不把一致性误差当人类偏好真值。<!-- source-family:SF-2026-ARXIV-2602-13055 -->

扩散的pair margin还可先映成二元概率，再与带smoothing的偏好目标比较反向KL，而不直接沿用logistic交叉熵。[DMPO的受限分支](https://arxiv.org/html/2507.07510v1#S3)把chosen/reference与rejected/reference的去噪差交给这一新loss；它提供可训练替代目标，不把有限候选上的归一或反向过程近似认证成全轨迹RLHF精确梯度。将期望移出loss所需凸性要覆盖随机逐time值的支集，仅平均margin或优化轨迹在凸区间不足。Smoothing/β、time/noise、pair与reference须共同保存，双路前向、造pair/训练、完整采样与人偏好回归都计费；原自动偏好指标有反退，支持或质量不合时保普通Diffusion-DPO、可信noise目标与独立行为验收，不由散度名称批准全局最优或普遍更受偏好。 <!-- source-family:SF-2025-ARXIV-2507-07510 -->

同一 prompt 已有多份带连续 reward 的候选时，也可不先拆成 winner–loser pairs，而把组内 reward 经 softmax 后减去均匀基线，形成和为零的 signed weights，再以线性偏好项加二次惩罚约束每份候选相对固定 reference 的去噪改进。Diffusion LAIR 的有限坐标目标有与组大小、权重和惩罚强度相关的闭式最优值，但共享神经网络不等于可独立设置的 score 坐标，有限列表上的有界目标也不能直接推出真实生成分布的 KL 硬界；后者还需要全支持有界延拓与 log-ratio 近似。该分支用候选聚合、reward 打分、reference/noise forward 和训练成本换取更细的监督幅度，reward 自身偏差仍会传给更新；缺可信连续分数或质量回归时，保留经审校 pairs、原 reference 和独立行为/KL 监控，不让二次目标或较高代理分数自行签发人类偏好或发布质量。<!-- source-family:SF-2026-ARXIV-2605-26491 -->

连续reward的同prompt候选也可先按标准化优势分正负组，用绝对优势作权重，再把两组相对固定reference的去噪差聚成一个sigmoid目标，而不枚举全部pairs。[DGPO的受限分支](https://arxiv.org/html/2510.08425v1#S3)利用非零方差下优势和为零，使正负总权重相等，从而抵消同condition的共同常数；不同prompt、删去一组或零方差不能无条件沿用。ODE只负责从随机初始噪声造候选，确定transition不等最终无随机分布，也不让此去噪代理取得普通DPO精确endpoint log-ratio/KL对应。应绑定候选生成current/EMA、reward/归一人口、两组权重、reference及重加噪时刻，单独定义退化组处理。全部组生成、判分、双路前后向、EMA和新旧质量回归均付费，截取训练时刻或少训练步不免完整rollout；代理指标改善仍可伴视觉/其他任务退步。组支持、目标或净收益失配时，保经审校pairs、原生成目标/reference与独立行为验证，不由无SDE或组常数消去批准真实偏好、全局收敛和普遍净加速。

<!-- source-family:SF-2025-ARXIV-2510-08425 -->

伪偏好还可以把pair选择与两侧目标权重分开：同一RM按overall分选max/min，再以其object/camera motion差形成w_w=0.5+sigmoid(delta)、w_l=2-w_w，分别乘winner和loser各自的train MSE−reference MSE。[McSc的受限分支](https://arxiv.org/html/2511.22974v1)虽使两权和为2，却不是整pair乘同一个正标量，reference相对项也被改变；不能沿用普通DPO全部概率/KL解释或每步真实偏好单调。相同RM造pair又定weight可共错，低motion有时正合prompt，“纠motion”不是已去hack。RM的格式、自我批评和最终人标pair奖励也不认证逐维/过程faithful，完整生命周期仍依赖人标，冻结/同步未闭不签独立judge。应保存分维标签/总体pair、同RM与reference版本、noise/time和两侧权重，并独立验真实人偏好、旧质量和tie人口；单OM/CM及SFT已有反退，不把局部组合收益外推全配置。全部人标/八轨迹自评、候选视频、RM与DPO训练和独立回归均费；标签、目标或净质量不合时，保可信人工pair、普通对称目标/原reference，不由motionproxy或双权名称批准消偏、faithful和净省。
<!-- source-family:SF-2025-ARXIV-2511-22974 -->

相对 margin 还可叠加 noise-output anchor：对 diffusion 的 chosen/rejected noisy samples，分别惩罚 trainable prediction 偏离固定 reference prediction，而不是直接拟合实际注入的 noise target。前者限制相对训练如何移动两侧输出，后者则是不同的 SFT 监督；都不是硬 KL 或全函数保持。纯 DPO 可通过同时恶化 winner/loser 的拟合而改善相对 margin，因此 anchor 身份与 noise/time、reference forward 需共同冻结。[SpatialAlign v1 §3–4](https://arxiv.org/html/2602.22745v1)用可检出实体的几何 proxy 筛 pair，有限实验同时出现 proxy 正确提升和 identity/视觉质量反退，SFT-anchor 也并非所有指标更差。该 proxy 所写归一化不确保总分≤1，不能作概率或物理真值；detector 漏检、valid 过滤人口损失、生成/追踪和双侧 reference 成本都要计入。Proxy/anchor 失配或质量回归时，回退可信 noise target、原 reference 与重新审校的 pairs，不把 anchor 的有限收益解释成避免所有 reward hacking。<!-- source-family:SF-2026-ARXIV-2602-22745 -->

### 有界比值与最坏偏移保护不同的对象

概率比较还可以改变分母，而不只给既有 pair gradient 加 gate。一条[受限 relative-density 分支](https://arxiv.org/html/2604.04410v1#S3)比较 positive density 与正负 population 的混合：p₊/(αp₊+(1−α)p₋)，混合权重0<α<1时比值不超过1/α。它以混合目标约束 ratio 的数值范围及相关梯度系数，不保证任意网络参数梯度或整条训练轨迹有界，也不认证偏好标签真实。Population consistency 另依目标可表达等假设，有限样本/模型的边界不能直接外推人类偏好或发布安全；α搜索、训练与独立likelihood/KL/行为评价都付费。支持重叠充分、原recipe稳定或混合目标无益时，保留vanilla DPO及原probabilitygate，不把bounded ratio叫无代价的普适对齐。<!-- source-family:SF-2026-ARXIV-2604-04410 -->

稳健化还应声明允许谁发生偏移，而不把整个数据分布都交给对手：固定prompt与两个response，只让同一pair的软偏好概率在声明邻域内变化，再优化该区间中最不利的两向loss混合。[一个受限偏好分支](https://arxiv.org/html/2509.02709v1)采用这种条件目标，区别于重新加权全部输入/候选人口；它也因此没有保护缺失的prompt或response支持。软分仍由标注器或reward model提供，不是人类偏好真值；hard标签的零方差邻域会退化，平滑又引入新的假设，不能由最坏化名称推定已校准。内层一维解较便宜不消除软标注、重复judge、reference、训练和独立回归费用，两loss相等处也不能照唯一argmax的说法授全处可微保证。模拟噪声中的改善可伴零噪声或其它任务反退，应同时验原人口质量、likelihood/KL和外部行为；邻域、标注或收益失配时，保留经审校的普通pairs、固定reference与原DPO，不用更保守的训练loss自行认证部署质量或安全。
<!-- source-family:SF-2025-ARXIV-2509-02709 -->

若风险同时来自 group 人口、prompt 输入和同一 pair 的偏好标签，就应分别声明三种允许变化，而不靠一个“噪声半径”互相代偿。[一个三层偏好分支](https://arxiv.org/html/2610.28229v1#S3)在 group mixture 上给 TV 预算，在 group 内 prompt embedding 上给 Wasserstein 预算，再对固定 response pair 的标签翻转最坏化；response conditional 仍固定，缺失候选不因此获保护。Hard label 的内层只给正 margin 加单侧压力，不等对称惩罚或恢复偏好真值。实际训练用固定 dual 系数、单次 prompt ascent 与 group 投影，不能继承 exact minimizer 的理论保证；情绪构造中的三类 OOD 与仅开 label 层的 poison 对照也须分开。Group/embedding、reference、额外反传、邻域选择及独立行为回归均付费，所声明邻域之外不授部署质量或安全；偏移来源、coverage 或原人口质量失配时，保留经审校普通 pairs、固定 reference 和按真实切片补采，而不让最坏训练 loss 代替外部验收。<!-- source-family:SF-2026-ARXIV-2610-28229 -->


## 把偏好目标落实为执行与多轮状态

前面定义“算什么”和“怎样验”，这里再决定“怎样算”和“跨轮保留什么”。单个 pair 可以直接保留两侧图；组级目标、长序列与分布式偏好会增加 activation 或版本状态，在线发现再离线更新也会重新引入 acquisition 成本。执行优化首先必须保持自己承诺的目标和参数点，再讨论内存或步时收益。

DPO的省算也应按被省掉的图分责：在head前选response位置可省词表投影，在执行前截prefix才省后缀attention/activation；删部分loss不自动省掉它们。均匀位置mean无偏仍会经过非线性pairloss，prefix又偏向早位置，二者一般改变原目标，先冻结sum或length-normalized定义。另一条分支保两侧当前score构成同一margin，只为独立采到的一侧保backwardgraph并以正采样概率的倒数加权；条件于既定mask/prefix时可恢复该目标的期望梯度，不等参数轨迹、质量或Adam更新无偏。少一路反传换更多梯度噪声，head全监督实现也可能已经给出大部分memory收益；两侧forward/reference、采样与质量回归仍付费。RNG/score身份、长回答偏好或净质量不合时，保普通完整pairgraph、全部response监督及已验batch布局，不由监督减少量批准端到端加速或无损。 [受限机制与证据](https://arxiv.org/html/2610.29538v1)。<!-- source-family:SF-2026-ARXIV-2610-29538 -->

### Score 系数与 Backward Graph 可以分开保存

一组response共同进入preference objective时，直接保留整个group的前向图最清楚，却会同时驻留多条长序列activation；把所有正负pair展开再逐pair反传虽省驻留图，又会重复计算同一response。对只通过每条response的score `u_i(θ)` 耦合的可微group loss，可以先在同一参数点无梯度计算全部scores，得到 `c_i=∂L_group/∂u_i`，再固定系数，以 `Σ_i c_i u_i(θ)` 逐sample累积梯度。chain rule使其在该参数点保持一阶梯度，不保持原loss值或Hessian；response、reference、token reduction与参数点必须一致，全部梯度累积完才提交更新。forward随机性或score版本不同也会破坏这份等价，这是将公式落实成执行协议的额外条件，不是论文已验证所有runtime的保证。

用一个二选一损失复算。设两条回答的分数已经包含参考项与缩放，`L=−log sigmoid(u₁−u₂)`。两者同分时，系数是 `(−1/2,+1/2)`。第一次只存这两个数；第二次重算第一条，反传 `−u₁/2`，释放它的图，再对第二条反传 `u₂/2`。累积结果和原损失的梯度相同，两个替代项之和却是 0，原损失则是 `log 2`。若处理完第一条就更新参数，第二条不再在原点求导；若用替代项之和监控训练，也会把尚未分出胜负误报成损失归零。

[受限GroupDPO实现](https://arxiv.org/html/2604.15602v1)用额外no-grad pass和小系数状态换较低activation驻留，group-level pair interactions仍可为二次规模，并非总计算与group大小无关。其单H10080GB、gradient-checkpointing测量的memory overhead排除了初始化后的参数/optimizer base及optimizer.step临时峰值，不能写成GPU总峰值恒定；step latency反而包含optimizer，额外pass也不能省略。取样/偏好truth仍由数据owner负责，正例NLL是另一项objective选择；系数陈旧、数值不一致、二阶optimizer或额外前向成本不合适时，保留直接group graph、较小group或匹配的pair基线，并共同验收chosen likelihood、KL和任务slices。<!-- source-family:SF-2026-ARXIV-2604-15602 -->

### DPO 的分布式身份不止是梯度归约

单机集中式 pair dataset 下，把 DPO 看成普通 mini-batch 优化是合理的；进入 federated/decentralized topology 后，client preference distribution、reference/policy revision、local drift、communication round 与 graph connectivity 会共同决定 objective/run identity。协议 owner 必须保存这些状态，并约束何时聚合、何时拒绝 stale update；通信层不能把它们压成无来源的平均梯度。

去中心化减少集中数据搬运，却引入 non-IID 偏好、拓扑断连、版本漂移与更难复算的 campaign。连接或版本契约失效时，应暂停聚合并回退到可追溯的集中式 pair snapshot。`arXiv:2605.20696v1` 的 §3 与 §7、Appendix E/F 只支持其图拓扑和实验设置；§8 不证明任意 federated DPO 都能获得集中式质量或隐私保证。

<!-- source-family:SF-2026-ARXIV-2605-20696 -->

客户端偏好异质时，还可只共享低秩表示，把token likelihood head、显式reward head与两者前的bottleneck留在本地：先固定共享模块更新本地部分，再固定本地部分更新待上传模块。目标把相对frozen reference的policy margin与本地显式reward差额共同放入一个sigmoid，幅度按batch统计调整；它不是仍然没有reward模型的原DPO，也不使同源双head成为独立真值。[FedPDPO的有限分支](https://arxiv.org/html/2603.19741v1)只支持这项参数/目标分工，条件logistic解释不认证收敛、正确校准或完整执行配方。单机顺序模拟的偏好排序对照与额外本地训练，不证明真实多端通信收益、生成质量或隐私安全；平均LoRA两factor也不能自动读成平均有效权重。Reference、本地大head/adapter、共享更新、过滤调参、聚合与独立回归均付费；异质性弱、校准不稳或同步身份不齐时，保留原DPO、可追溯集中pair snapshot与明确client版本，不由更高pair accuracy授权部署。<!-- source-family:SF-2026-ARXIV-2603-19741 -->

### Online Discovery 与 Offline Preference Update 可以分权

纯 online GRPO 让 rollout 与 update 紧耦合，在奖励稀疏、探索昂贵时成本很高；纯 offline DPO 成本稳定，却只能消费已有覆盖。一条条件分支让 online 阶段只发现 informative state/rollout，并冻结 provenance-complete preference dataset，再由 offline DPO 拥有后续 update。Handoff 必须绑定生成 policy、reward/evaluator、采样条件、pair 构造与冻结时间。

它以较少在线更新换取 selection bias、dataset staleness 与二阶段 objective mismatch；覆盖退化时应恢复在线采样或人工数据修复，不能继续消费陈旧 pairs。`arXiv:2605.21266v1` 的 iterative/hybrid Method 与 §4 实验只支持作者流程；§6、Appendix B 不证明该拆分普遍优于端到端 online RL。

<!-- source-family:SF-2026-ARXIV-2605-21266 -->

同时优化效用与成本约束时，偏好信息也可由不同消费者分工：先以reward偏好训练一份policy，用其相对reference的log-ratio差提供隐式reward，再把cost偏好写成受乘子缩放的重排likelihood；绝对binarycost反馈则另供乘子更新，而非从相对偏好推断绝对阈值。[Primal-Dual DPO的受限分支](https://arxiv.org/html/2510.05703v1#S4)因此省去显式reward/cost网络，却不免标注、reference求值与多轮训练。它约束的是期望cost，不保每条回答安全；零乘子、有限反馈logit的0/1端点及策略搜索资格未闭时，不补完整可运行或收敛保证。原实测去掉理论搜索约束并固定乘子，不能认证dualupdate/在线探索，coveragefree的原onehot前提也不能授实际模型。全部偏好制备、隐式reward、绝对反馈/更新、候选采样与独立安全回归均付费；标签、尺度或义务失配时，保可信cost测量、原安全训练与硬权限/人工审查，不由少驻留模型批准约束已满足。

<!-- source-family:SF-2025-ARXIV-2510-05703 -->

将 DPO 策略的相对参考 log-ratio 用作 reward 时，还要单独验证这个评分器面对候选分布变化的排序。DPO 的隐式分数来自同一策略与固定参考在同一输入上的响应概率比，替代独立 reward model 省下了一个打分模型，仍需要参考求值；打分器与候选生成器同源时，在线迭代还会改变它接手的响应分布。[原对照](https://arxiv.org/html/2409.03650v1#S3)分别测训练分布内、换 prompt 与同 prompt 换响应来源的成对排序；在该研究的控制下，隐式分数的分布内结果可比，但独立评分器在两种偏移下更常占优。其 Gemma 2B 的两轮生成实验也只说明作者给定采样、标注和评估配置下的局部差异。部署排序或再造训练样本前应固定参考版本，分别验收这些切片并记录打分开销；偏移后排序失效时，可保留独立评分器或重做候选标注。

<!-- source-family:SF-2024-ARXIV-2409-03650 -->

### Sequential DPO 必须保留目标关系与训练顺序

连续对多个 preference setting 做 DPO 时，只报告一个 aggregate forgetting 数字会把不同机制混在一起：后续目标可能与前一目标一致、正交或冲突，训练顺序和信号强度也会改变哪些 pairs 受益、哪些受损。Campaign identity 因此必须保存 objective relation、stage order、每阶段 reference revision 与 pair provenance；评测则使用固定 reference slice，分别报告 helped/harmed redistribution，而不是让后一次 evaluator 静默改写前一次结论。

这种分账能解释遗忘来自目标冲突还是顺序效应，却增加评测矩阵和长期 campaign state。目标相近、一次性训练或预算不足时，合并数据后做单阶段 DPO 仍更简单；但只要宣称 continual preference improvement，就不能省略顺序与固定参照。现有证据限一个 8B LoRA 模型和四类 preference regime，不构成普遍遗忘定律。
<!-- source-family:SF-2026-ARXIV-2606-19744 -->

在逐 stage reference 上，还可给每个 pair 的 `−log p` 乘 focal 因子 `(1−p)^γ`，再与当前任务 CE 合成目标：容易 pair 降权、难 pair 相对保留，但 pair confidence 不拥有真实群体比例，合成 hallucination 的 rejected 也不是实测遗忘人口。[φ-DPO v1 Eq14/17 与有限对照](https://arxiv.org/html/2602.22601v1)支持这一可定义的目标分支，不支持自动公平或全部旧知识保留。原 Eq15 的导数符号以及组内期望因子化不能直接继承，γ 趋无穷令更新消失也不是有用的均衡学习；有限 γ 过大确有反退。Gold/负例生成、人工审校和训练均有费用，β 的稳定性改善也可伴随目标质量降低。难度与群体失配、更新过弱或旧任务回归时，保留 vanilla DPO、reference replay 或显式代表性组采样，不让 focal 名称代替人口与行为验收。<!-- source-family:SF-2026-ARXIV-2602-22601 -->

### 多轮 DPO 的 Reference 需要保留 Policy Lineage

多轮更新前还要分开“同一模型生成并自评的闭环标签”和外部可核监督：重复verifier投票、过滤或critique-revision可以改善所采pairs，却不使自产置信成为真值。[受控闭环对照](https://arxiv.org/html/2606.01075v1#S3)中，迭代/课程有收益仍可由追加oracle轮继续改善，小模型revision还可能退步；较大模型又能接近oracle，因此不能把有限plateau写成一条不可逾越的普遍上限。候选生成、逐候选多次验证、阈值/prompt搜索与全部DPO轮次均计费，原解题与验证人口分开验收；噪声积累、域移或净收益不合时，停止campaign、补可信外部标签并保原checkpoint，而不是无限自举。<!-- source-family:SF-2026-ARXIV-2606-01075 -->

历史失败还可以只进入下一次采样的条件，而不直接充当DPO的rejected：按题保存低reward轨迹，容量满时FIFO替换，再把其中较差的几条回读给当前policy；本轮重新采得的多个候选才经answer/format与self-thinking评分选出max/min偏好对。[PSO的受限分支](https://arxiv.org/html/2512.06258v1#S3)因此区分旧失败记忆、新采样条件和当前pair。旧轨迹可提示重复错误，也可能含错误诊断；selfjudge的连贯分不等过程faithfulness，正确最终答案也不证明内部知识完备。

采样使用增强prompt时，target/reference求概率也应声明同一条件；原文的x与p_aug未完全钉死，不据“on-policy”补无偏recipe或把历史材料算作免费支持。该分支在GRPO初始化后继续online DPO，额外rollouts、自评、按题存取与全部训练均费；memory-off和offline消融只支持有限组合收益，局部算术子项仍反退。条件、judge或净质量失配时，保可信固定pairs、原prompt和外部核验，停止错误记忆回灌，不由更高pass@K或自评批准错误永不重复与普遍泛化。
<!-- source-family:SF-2025-ARXIV-2512-06258 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23398:start -->
每轮只使用一个固定 reference，在单次 campaign 中最容易解释；重复 campaign 后，历史 policy 可能分别保留不同能力，trajectory-aware 分支可以保存 lineage 并学习融合权重。融合器只提出 reference candidate，held-out preference 与通用能力回归才决定是否提交。

保留轨迹减少遗忘，却增加 checkpoint 存储、权重不稳定和 preference noise 累积。作者实验不证明迭代次数越多越好；融合权重坍缩、目标冲突或 held-out 回归时，应回退固定 reference、停止 campaign 或重新修复偏好数据。arXiv:2605.23398v1
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23398:end -->

reference lineage 与历史 response lineage 也不是同一个对象。一个 self-play 分支保留初始 policy 生成的 proto responses，并在每轮同时训练“gold response 胜过当前 response”与“当前 response 胜过初始 proto response”两项偏好。[T-SPIN 的 triplet 分支](https://arxiv.org/html/2601.08198v1)以 policy log-probability 构造这两个 signed gaps，不在 reward 中计算在线 reference ratio；仍须保留 proto 数据及其 source checkpoint。后一项会对当前 response 给出不同于前一项的梯度方向，二者由系数共同决定；它不是融合历史 reference，也不证明梯度永不消失。解析 opponent 解只属于指定函数类与优化条件，不授实际 LLM 的全局收敛。<!-- source-family:SF-2026-ARXIV-2601-08198 -->

reference-free objective 免去 reward 中的反复 reference forward，缓存初始 proto 则为历史比较增加存储；每轮仍要生成当前 negatives，整条 acquisition 成本没有消失。固定 gold 分布又可能与新任务漂移错位；作者五轮、50k标注的配方与200k SFT不是总生成/训练 tokens匹配，局部任务也存在退步。因此应独立检查当前质量、历史比较标签、proto版本与完整预算；偏好关系失真、漂移或更新无净收益时，停止 self-play 并补新标注，保留固定-reference DPO 或 SFT，而不是仅靠历史第二项维持迭代。

## 本章在知识树中的位置

```text
SFT reference policy
+ offline preference pairs
-> policy/reference sequence log-ratios
-> DPO loss
-> preference-tuned checkpoint
```

本章收束第 31～34 章：RLHF 定义 preference pipeline，PPO/GRPO 是在线 policy optimization，DPO 是离线 pairwise 路线。无论是否使用在线采样，最后都要回答“这个更新究竟从哪份状态继续”。[第 35 章 Checkpoint](./35-checkpoint.md)因此接手参数、optimizer、随机性和数据 cursor 的一致恢复；对 DPO，还要把 pair snapshot、reference lineage、缓存身份与 beta/归约规则作为恢复的配置和数据依赖。只载入一份 preference-tuned weights 可以开始新训练，却不等于恢复原 campaign。

## 从机制演进到系统设计

DPO 把 online rollout 与 critic 移出主路径后，训练状态集中到 preference pair、reference policy、beta 与 campaign history。重复 campaign 说明“保留旧能力”与“积累下一轮如何训练的知识”不是一件事，strategy/evaluator memory 需要独立版本；preference noise 与 update scale 也必须拆开诊断。

更薄的运行时换来对数据覆盖、reference identity 和 beta 的更高敏感度。chosen probability 下降、噪声主导或 campaign 间目标冲突时，应回到 SFT、人工数据修复或 online PPO/GRPO；DPO 是偏好优化的条件分支，不是 RLHF 的无条件替代。

## 自检问题

1. 对 chosen 做 SFT 为什么会丢失 rejected 信息？
2. KL-constrained optimal policy 怎样连接 reward 与 reference policy？
3. `Z(x)` 为什么在同 prompt 的 reward difference 中相消？
4. DPO loss 中四个 log-probability terms 分别是什么？
5. 小例子的 preference probability 怎样得到？
6. Sequence logprob 为什么必须正确 mask prompt 和 padding？
7. `pi_ref` 在 DPO 中扮演什么角色？
8. DPO 移除了 PPO pipeline 的哪些状态？
9. 若两侧的对数概率沿一个参数方向的斜率由 1、2 换成 2、1，单对小步下降会怎样改变两者？若另换 reference，使 chosen/rejected 的参考概率比翻倍，原来 0.6 的 logit 在 `β=1` 时还为正吗？
10. DPO 更简单为什么不代表 preference correctness 已解决？

## 小结

DPO 把 reward difference 参数化为 policy 相对 reference 的 sequence log-ratio difference，从而直接在离线 chosen/rejected pairs 上训练。它保留相对偏好的信息，同时删除显式 Reward Model、critic 和 on-policy rollout loop。

简化的代价是更依赖固定 pair distribution。Preference coverage、reference identity、sequence masking、length effect 和独立 Evaluation 仍决定最终行为是否真正改善。若这批订单 pairs 的训练中断，看到一份 policy 能评分，还不能证明下一步仍用原 reference、读到同一位置的 pair、带同一份 optimizer 历史。[下一章 Checkpoint](35-checkpoint.md)处理的是这些状态怎样共同恢复；这个问题同样适用于预训练、SFT 和在线 RL，并不是偏好训练后的新增工序。

## Review notes

- 2025-07-12 research / 2507.07510v1：本人消费独立首必要层R22、完整拟文经same sole PRE（R32/R34）；仅整合本段具体局部机制与反侧，原分见本日SCREENING。正文保评价支持、全部费用及回退边界，未核实现或复现实验；实际写后复核另见本日REVIEW_20261115.md。

- `SF-2025-ARXIV-2508-03254` — Daily2025-08-07窗Aug06；exact-v1 §3.2～3.4/4.1～4.3 T1～3，2+1+2=5；只深入剪枝student的teacher去噪输出SFT锚与偏好margin分责gap。保module/全模型分母、VideoScore共源、dynamic/imaging反退和全部造数/恢复费；未核代码/复现，PRE/SAVE/自读/POST依实际后到事实。

- `SF-2025-ARXIV-2507-07855` — Daily2025-07-12；exact-v1 §2–3/4.5/5，2+1+2=5，仅choice/proper-loss接口gap深入，保KLST*/Savage假设、separability边界，不采后版toy/LLM性能；未核实现复现，PRE/SAVE/自读/POST依本日实际层。
- `SF-2025-ARXIV-2507-07723` — Daily2025-07-12；exact-v1 §2–4/A3–4必要，2+1+2=5，仅双层局部机制与概率反证gap深入。Cor2绝对概率差和最高概率项必获益被合法softmax反例否定，详本日sole R6；不采用强定理，保额外NLL/内循环与小模型评价边界。未核实现复现，PRE/SAVE/自读/POST依本日实际层。

- `SF-2025-ARXIV-2512-09081` — Daily2025-12-12补Dec11；2+2+2=6/R20，R60 exact-v1 §3.2–3.3/4.1–4.6/T1–2/7.1/7.6.3–7.6.6标准必要。唯一Ch34近邻负例生产-vdistance条件偏好logit尺度gap局部深化；保725clusters/约9.5k口径、ChatGPT4.1/SD/Qwen造评共源、LoRA32/8H100/CFG调节、人工筛选表文500-v800/大集人口冲突与全费，不授更大梯度/普遍收敛或自动标签真值。未核实现复现，完整PRE/SAVE/selfread/sole POST据本日。

- `SF-2025-ARXIV-2511-10148` — Daily2025-11-15补Nov14；R31首次准入/140–235必要决定层由writer消费，追加exact-v1训练协议/T1/设置/敏感性/ablation必要，2+1+2=5，仅可行候选支持启用不同偏好consumer的gap深入。保βmargin仍依Lagrangian/比值域与伪码未闭、bestofN×8非单次硬约束、warm100Hard仍全不可行/子集Obj与LKH3非oracle、λ三点/全训练候选费；不采无超参、必可行/普遍最优或已验LLM迁移。未核全部任务细表/图像素/代码或复现；实际PRE/SAVE/fullselfread/same sole POST只本日canonical实际层。

- `SF-2025-ARXIV-2511-09385` — Daily2025-11-14补Nov13；exact-v1§4–5/T2–5/AppA必要，2+1+2=5，batch-standardized detached targetmargin与外loss权重分责差额深入。保std/exp/标签敏感、7/8B与PairRM/GPT4Turbo协议、hard/easy/下游反退及全费，不采oracle/全训练norm或DPO普遍欠拟合，未核代码/复现。reader R12首次必要；PRE/root/SAVE/fullselfread/solePOST只后到canonical真实层。

- `SF-2026-ARXIV-2606-25524` — Daily2026-06-26补Jun25；Cliff Tokens [exact-v1](https://arxiv.org/html/2606.25524v1) §2–4/讨论/Limitations、AppB/C/I/M/N实际必要，2+1+2=5。仅continuation-potential制备单token偏好与confidence-type收益分责；保局部Wald式非familywise、20zero启发式、selected cliff-del非独立因果、17例greedy反侧、single training seed42/三greedy评价SE，matched loss位置非全费与4047 A10080G GPU-hours。未核代码或复现；root R61完整PRE通过，jun26_source_b仅按窄授权保存并完整自读；实际POST待root，不预整日完成。

- SF-2025-ARXIV-2511-03317 — Faraday，Daily2025-11-07补Nov06；exact-v1 §3–6/Alg1/T1–5/AppA–B/D T6–7必要，2+1+2=5，output残差proxy/forward数值与loser backward分责具体gap加深。保真实交叉Jacobian、条件近等距、batch/optimizer/有限曲率与零norm数值边界，自动评价/选参人口、CLIP/aesthetic及Ovis反侧和全费；无每步单调/真实偏好/净速保证。README仅身份/当前说明，不回填配置或历史artifact；未核像素/代码/权重或复现。sole原完整PRE/ownership/实际SAVE/fullselfread/同sole POST据本日canonical后到事实，不预签。


- `SF-2026-ARXIV-2610-41588` — Daily2026-11-03，3+2+3=8；exact-v1必要Source/R111 actualgap已独核，仅本日具名最小机制/条件，按root原精确双锚与段数SAVE+本人note；完整新增/直接双肩/本注自读后送唯一actualPOST。保直接反侧与全费，未核代码/复现。

- `SF-2026-ARXIV-2610-37058` — Daily2026-10-29，3+1+2=6反证深入；复用root R44首次必要，作者定点核§2固定pair/分域与§3排序对照、实际来源分布/校正/teachergap完整owner。主LG Oct28new1443+唯一v1/无notice；只feature可分≠实际DPO因果、pool数非消偏充分条件的差额，保style未干预/排序改动/一均分反侧与全费。root授单段+本注，已SAVE/完整自读待actualPOST；未核实现/复现。 root R50实际完整新增/双侧/本人注POST通过，原待核仅历史过程；窄位已释放。

- `SF-2026-ARXIV-2606-19607`，Jun20补Jun19；消费sole§63唯一exact-v1必要，2+1+2=5。SAVE前恢复actualCh34原PreferencePair实验设计完整小节与两侧，原sameprefix placement PRE撤回且未写；仅acquisition末段补policy方向/coverage与feature代理差额，保旧双预算/CounterVid，不把其已有论点算新。保BT/Hcoverage/渐近域、pseudoinverse/ridge边界、PCA/withoutreplacement、弱baseline/有限重复与全费，不采全D最优/人类真值；未核实现/复现，新整体PRE/SAVE/selfread/actualPOST仅本日实际层。 sole§74窄整合完整PRE通过，实际层见本日canonical。

- `SF-2025-ARXIV-2510-13212` — Banach，Daily2025-10-17补Oct16；Hegel R18 exact-v1 §3–5/B.2/D唯一必要复用，2+1+2=5，仅warmup loss差/双proxy交集的模型依赖选择差额深入。保H≈I/局部Taylor非exact LOO或epoch保证、output-KL非参数近、64/80/100%预算不等、验证人口及噪声反侧、2H100/bf16/8B LoRA与Pythia全参分开；未采普遍最优influence/总费保证，未核实现或复现，完整PRE→真实SAVE/自读→sole actualPOST按本日canonical。

- `SF-2025-ARXIV-2510-13022` — Banach，Daily2025-10-17补Oct16；Hegel R14 exact-v1 S3–6/两界及error/表1–2唯一必要复用，2+1+2=5，仅离线同prompt reward spread与在线梯度/均值难度分责差额深入。保五responses、外部RM/target/shift及长度/Jacobian条件、上界不能作真实梯度下界、Llama8B/Mistral7B两epoch/batch32/β.1与top10%-full不同训练量；未采普遍最优/无偏标签或统一样本复杂度，未核实现/复现，完整PRE/SAVE/自读/solePOST按本日canonical。

- `SF-2025-ARXIV-2510-04142` — Arendt，Daily2025-10-08补Oct07；原6/首稿三作者与原题保，采用root R419唯一exact-v1 S2–4/Eq1–11/T1–7/C–E必要，不第二Methods。仅多teacher蒸馏→student额外条件自产positive→教师序列多negative的target/优化权限；保t+未必更好/教师负项可压正确、label-conditioned解释非盲gold、prefix/独立/真实drift概念不混、权重/长度/tokenizer与训练范围未闭。两阶段/steps/预算与主T1 .78/.76、T3/E报告指标冲突及反退全保，全部teacher/API/正负打分/训练/回归费保，不采临床结论、完整recipe或通用一致性理论；未核影像像素/匿名仓库/全样本或训练复现，PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-05799` — Cicero，Daily2025-10-09补Oct08BJT；[TKTO exact-v1](https://arxiv.org/html/2510.05799v1)R287唯一首次必要§2–4/Eq2–6/T1–2/限制/伦理/A–C/T3一次采用，2+1+2=5，仅utterance标签→双policy logratio→tokenKTO消费深入。保权重非音素truth/无偏reward、CER不自行识别读音/数据量不同、paired与clamp反退/单人评及全费，原CosyVoice2 0.5B不改。未核曲线/音频/实现或TTS训练听音复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05534` — Cicero，Daily2025-10-09补Oct08BJT；[Difficult Prompts exact-v1](https://arxiv.org/html/2510.05534v1)R264唯一首次必要§2–5/T1–4/§7/A–D决定域一次采用，2+1+2=5，仅当前policy/RM相对难度与selfplay人口选择深入。保v1删最难30%/50%非后版最易30%、KS方向/局部rank、chosen采样反例/选参偏差与全费，不采固有难度/固定裁剪recipe或人类对齐保证。未核图像素/代码/训练复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-04773` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，直接采用root R232唯一首次exact-v1 S3–5/T1–4/A/B1–3真Alg1/D1–5/T7必要，不第二Methods。仅固定prefix分布偏好与raw-logit gauge/命名方向反例差额深入；保D2 logprob选/rawz改、至少k非严格5%、共享theta/当前pair detach未齐、FQ KS非等价、MUSE PL98.1与best/final/10vs5epoch全费。不正采完整DiPO unlearning recipe、单调双KL或隐私删除，原九作者/v1保，未核代码/v2/训练攻击复现；PRE/SAVE/selfread/solePOST仅本日canonical真实后到层，不以本注预签。 R252唯一actualPOST/I59已通过，指定窄位生效释放；本尾仅正常同步既成态，不改正文/他态或授DAY。

- `SF-2025-ARXIV-2510-05703` — Cicero，Daily2025-10-09补Oct08BJT；[Primal-Dual DPO exact-v1](https://arxiv.org/html/2510.05703v1)A83首必要§3–7/B/C1决定陈述/C2/D，2+2+2=6，reward-policy差/cost偏好与绝对binary反馈差额深入。保λ0/logit端点、onehot全1方向反例、fixedλ5/去搜索约束非理论算法实测、harmlessness反退及全部反馈训练费，不采全bound/recipe、coveragefree或逐response安全。未核全C3/E/F证明/图像素/代码或复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05526` — Cicero，Daily2025-10-09补Oct08BJT；[DPO-COV exact-v1](https://arxiv.org/html/2510.05526v1)A56作者首必要§3–6/Alg1–2/T1/A训练设置与决定表切片，R97独核，2+2+2=6，noiseoffset/length映射/base来源差额深入。partial原件必要前缀完整保留；保η0反侧、bounded/coverage/全局前提、括号/超参表冲突与corrupt/GPQA反退及全费，不采完整定理/recipe或全算法等价。未核余下全proof/像素/代码/复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-04096` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，R138精确v1/合法日准入，直接采用root R136决定域及R139余必要，不二Methods。仅竞争history/环境状态改变offline preference producer，非每轮online更新；保最终pair同量/循环推算67500vs2250非实测费、特定round、WPO variant/采样与评价温度、NA副本/ranker方向、修后Llama .24/.24无星、相关性退步与OrigFaith比值未保证[0,1]/零分母及全部统计预算。排名/NLI不授truth/效用，不采任意对手适应或免费净收益；未核代码/全曲线像素/实际竞争或训练复现，R146整体PRE原稿后A141真实SAVE/fullselfread，root R149本项唯一actualPOST通过，指定窄位释放；仅同步既成状态，不预DAY。

- `SF-2025-ARXIV-2510-05342` — Cicero，Daily2025-10-09补Oct08BJT；[exact-v1](https://arxiv.org/html/2510.05342v1)§3/Eq4–5/4.1–4.2原有效必要与独核一次复用，2+1+2=5，具体目标差额深入。仅固定正pairweight/shared参数与有限targetmargin分责；保Eq4方向、BT双向人口另推、bounded条件及全费，不采原finite-target理论/完整proof、RM噪声鲁棒或通用质量。未核全部附录/代码或复现；PRE/SAVE/selfread/solePOST见本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-01458` — Hilbert，Daily2025-10-04补Oct03；Noisy-GPO exact-v1 §2–4/6/AppA/T1–2、B1直接证明/B1–4及C2陈述必要，2+1+2=5，条件noise kernel/reference-relative risk/早期几何适用gap深入。保vMF非norm即证、gradientflow非全参有限SGD、formal条件不盖实验/所印参数界空及全费；不采用fullrate证明、实践噪声阈值、开放生成/安全或onlineRL保证。未核全B/C/D证明结果/代码/像素/复现；PRE/POST仅按唯一reader实际记录同步。

- `SF-2025-ARXIV-2509-19893` — Aristotle，Daily2025-09-26补Sep25；root新增五日期→作者30 actual采用/Einstein26角色复用，31→26精确AB/首次2+1+2=5通过。[当前v1 FPA偏好学习](https://arxiv.org/html/2509.19893v1)§2–4/E1–6/T1–3/C.1–C.2/D.1–D.6/T5–6及直接caption必要；DOI旧offlineRL题/后版更多任务不倒填。仅外推reference-current logits作为detached正负系数、current score-gradient不换；保1/pi一般梯度推导反例、C.1RPO符号与lambda0梯度冲突不补recipe、共享词非同context/唯一因果、reference-logits准备存取费、过滤人口/八采样非八训练、T2反退/T3LR反侧和lambda10压学习及全部数据/训练/搜索/评测费。不采真实future预测、无遗忘/稳定或免费普适训练；未核B全部理论/所有prompt、像素/实现或复现。Einstein27必要Source/当前owner/完整原三项purePRE通过，root本轮actualfresh独立新窄授；作者36已按原稿真实SAVE/完整新增、两侧/binding及本注自读，Einstein29本项唯一actualPOST已通过，指定正文/本人注窄位即时生效释放。本注仅同步已成事实，不改技术/他态，不授DAY。

- `SF-2026-ARXIV-2606-01075`：2+1+2=5；exact-v1 §2–6/T1–4必要，same-model闭环与oracle差异，保12B接近oracle及小模型反退，不采普遍ceiling。 未核代码或复现。独立必要Source/逐字PRE通过，root已真实保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2025-ARXIV-2509-12434` — Socrates，Daily2025-09-18补Sep17；[exact-v1](https://arxiv.org/html/2509.12434v1)§3–6/A–C/D.1–5及相关式/表/图注必要，2+2+2=6，reader68必要Source通过。仅独立entropy目标与多轮期望/路径消去条件分责；保alpha正/支持、A2记号未闭、随机工具与非线性BT限制、N16择一/空池回退/回归非真值和全部费用，不授完整recipe/普遍优于online或语义多样保证。未核实现/复现；原三项按root独立fresh窄授真实保存并完整自读，Helmholtz87唯一actual完整新增/完整两侧及binding/本人注POST已通过，I15生效且指定位已释放；本尾仅同步既成行政事实，不第三正文/Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2610-29491` — Daily2026-10-23，Oct22公开；SOURCE_AGENT4.md G4必要exact-v1/actual owner及逐字PRE经独立oct23_live_reader通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29538` — Daily2026-10-23，Oct22公开；SOURCE_MODEL4.md U5必要exact-v1/actual owner及逐字PRE经独立reader通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29410` — Daily2026-10-23，Oct22公开；SOURCE_MODEL2 N1必要exact-v1原域及直接反侧、actual owner/逐字PRE经独立reader通过，3+1+3=7。root只按准许窄位实际保存，保原机制、受限结论和完整费用；未核全部artifact或复现。独立reader已完整核新增、直接两侧与本人源注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-24949` — Daily2026-10-21/Oct20；C4 exact-v1必要Source/actual owner/完整PRE由root ROOT-C4-PRE具名通过，按root既授精确窄位保存核准单段；保原稿反侧、人口及全部费用限定，不授实现/复现。作者完整新增/直接完整两侧与本注自读后，待唯一非writer actualPOST；未预生效/DAY。 截至本轮，唯一非writer ROOT-C3/4/5/6-POST actualPOST已实际通过并生效；上述待POST只保历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-28229` — Daily2026-10-22，[TPO exact-v1](https://arxiv.org/html/2610.28229v1)必要三层 ambiguity、训练近似与评价反侧，2+1+2=5。只采用 group/prompt/label 各自预算、固定 response conditional；保单侧 margin、固定 gamma/单 PGA 非 exact DRO、poison 只 label 层、理论与实训不等及全费。作者 E28/reader R97 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2605-26491` — Daily2026-05-28补May27；作者与独立reader实际[Diffusion-LAIR v1](https://arxiv.org/html/2605.26491v1)§4–5/A/C/E及current-v2相关方法/新增5.3/C2变化，2+2+2=6 loss差额深入。只group-centered signed quadratic target与有限坐标/真实分布资格分责；保shared参数非独立坐标、fullsupport/logratio假设、reward非human与全费，不采hardKL、普遍噪声鲁棒或跨H100/A100的5x效率。v2 Sep新增rank/noise对照只记后续事实不倒灌May；未核code/复现。root授2602-13055段后本单段及本人note，实际POST见本日SUP/REVIEW，不预DAY。

- `SF-2026-ARXIV-2605-00327` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00327v1)，2+1+2=5，具体owner差额深入。reader R27实际必要Source/date/直接反侧；root C12实际owner完整局部邻接/逐字PRE通过，授本单段及本人注。采用限制和全部费用近正文，不授普遍理论/性能/安全；作者已保存，root C15非writer实际正文/完整局部邻接及本人注POST通过、窄lease释放，不预签DAY，未核实现/复现。

- `SF-2026-ARXIV-2605-00323` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00323v1)，2+2+2=6，具体owner差额深入。必要Source/date与直接反侧见本日唯一SUP H02，不授超该原证的普遍理论、质量/性能或安全保证；全部制备/运行/训练费用及旧分支退路近文。root C10实际owner完整邻接/逐字PRE通过并授本窄段及本人注；作者已实际保存，root C11非writer实际正文/完整局部邻接及本人注POST通过，窄lease已释放，不预签DAY；未核实现/复现。

- `SF-2026-ARXIV-2604-27733` — Daily2026-05-02补May1；exact-v1§2–7及B/C必要层，2+1+2=5，pair-dependent shifted目标差额深入。严格Hγ存在性/NN前提、approximation gap、小edit非语义和RA非outcome保留；不采用通用不一致/越大越好/已除幻觉。未核实现/复现。reader R56必要Source/owner/逐字PRE及R58保存后完整正文、邻接、本人注actualPOST通过；root接纳并仅行政同步，不授DAY。

- `SF-2026-ARXIV-2604-23712` — Daily2026-04-29补Apr28自然日；[exact-v1](https://arxiv.org/html/2604.23712v1)§4.2/4.3/5.2/5.6；2+1+2=5。formal-valid/预算内stagnant/成功proof人口分账，不把预算耗尽判不可解；Eq7方向冲突/非正规seqprob完整recipe不采，费用与旧路径近文。root必要Source/actual owner/逐字PRE通过并授本单段+本人注窄lease；root非writer实际新增正文、完整上下邻接与本人注POST通过，窄lease释放，作者仅同步已发生行政状态，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-04410` — Daily2026-04-08补Apr07自然日；[RDRO exact-v1](https://arxiv.org/html/2604.04410v1) §2.2/§3.1–3.4/§5/F，2+1+2=5，relative mixed-density目标差额深入。混合权重0<α<1；ratio≤1/α不授参数梯度或训练轨迹有界，population expressibility、UF-G/MIX反侧与搜索/训练全费保留。supp_apr08_reader必要Source/日门及实际正文、完整局部邻接POST通过；本注同步尚待其实际读回，未核代码或复现。

- `SF-2026-ARXIV-2603-07211` — Daily `2026-03-11` 补遗漏；[wDPO exact-v1](https://arxiv.org/html/2603.07211v1) §3.2–3.4、§4、Alg1/B及必要反侧。2+1+2=5，label mixture/loss-tail cap 分责具体gap深入；难pair≠错label、τ/λ完整梯度路径未明、训练budget非matched与安全回归/vanilla回退近文，不授硬梯度或真实偏好保证。review_mar11_continue actual necessary Source、Ch34逐字PRE和root窄锁通过；supplement_20260311 窄写一段，review_mar11_continue 非写入者实际新253段、225–261完整邻接/自身491注回对必要v1，并定点复核 rejected-response probability gate 的邻接回指修复，POST通过，不授DAY；未核artifact或复现。

- `SF-2026-ARXIV-2603-07017` — Daily `2026-03-11`补查；[exact-v1](https://arxiv.org/html/2603.07017v1) §4.1–4.5/Alg2、§5–6/8与必要A.3–A.5/A.8。2+2+2=6，安全目标方向和多目标pair接口定点深入；helpfulness排序与signed safety margin分责，不采§4.3/A.4相反阈值方向或删除w0后仍保持原目标的保证。Safety-reset不是移除全部先验；英文1–2B/有限人口、正常任务与人工评价反侧、6–11倍偏好条数非总费用均近文。review_mar11_continue必要原证独核通过，root已实际必要方法/目标/反侧、具体owner与Ch33/35交接PRE后窄写；非写入者 supplement_20260311 已实际回对必要原证并顺读新正文、完整局部邻接及自身末注，POST通过，不授日级完成，未核artifact或复现。

- `SF-2026-ARXIV-2602-08259` — Daily `2026-02-11`增量；[exact-v1](https://arxiv.org/html/2602.08259v1) §3–5。2+2+2=6，same-pair residual 与 generator density ratio 的纠偏目标差额深入；只采用覆盖/可用估计下的条件分支，DDPO离线与DIPO在线分开，reference≠generator，不授普遍human truth或效率。BT/realizability/overlap/nuisance条件、40%翻转/20%恢复、proxy human与judge共用、summary/dialog局部负反侧及总费用未披露近正文。root 实读必要Source及 actual Ch34/Ch33/35 PRE通过并授两段/自身末注窄锁；作者实际正文/完整邻接顺读，root 非作者实际新正文/完整局部邻接及自身末注 POST 通过，窄锁释放；未核实现或复现，非日级验收。

- `SF-2026-ARXIV-2601-07199` — Daily `2026-01-14` 增量；[Forward versus Backward exact-v1](https://arxiv.org/html/2601.07199v1) §3–7，2+1+2=5，solution/verdict pair条件任务及accuracy/error-identification/false-rejection三轴差额深入。Eq5/Table1 CalibF1冲突、评测350/250人口不同及各自错误池隔离，不采用普遍过度自信、严格nontransfer或技能正交；rejection sampling/候选标注/训练与双任务评价费用近文。Llama3.1-8B-Instruct、r16 attention LoRA/BF16、2000训练题，hardware未披露；未核artifact/复现。peer必要原证/actual owner完整邻接PRE通过，root授窄锁；作者实际正文/完整局部邻接及本注已顺读，root非写者已实际顺读正文、完整局部邻接及本注，actual POST通过，窄锁释放，不授DAY。

- `SF-2026-ARXIV-2602-21346`：exact-v1 §3、Table12及数据说明；只采用语义两段独立loss/proxy分责。保mask/weight、筛pair说明及未给guard冲突、调参/攻击退步；未核代码或复现，不授安全保证。 非原 packet 作者必要原证/actual owner PRE 与窄写完成；root 已实际顺读正文、完整邻接与自身末注，POST 通过。

- `SF-2026-ARXIV-2602-06355` — Daily 2026-02-10；[Di3PO exact-v1](https://arxiv.org/html/2602.06355v1) §3.1–3.2/Eqs4–5、§4、§5.1–5.2/Table2。2+1+2=5，pair nuisance-control 差额定点深入；不采用 Eq4 符号歧义下的精确梯度取消。300受控pairs、SDXL/SD3文字OCR、8TPUv4/900steps、2000held-out/4生成/1000bootstrap，只支持局部作者结果；precision/resolution/SLO未披露，无实验复现。root必要源与owner写前通过，root非作者实际正文/邻接与末注POST通过。

- `SF-2026-ARXIV-2602-06195` — Daily `2026-02-10`；[exact-v1](https://arxiv.org/html/2602.06195v1) §4/Prop1–2/独立nuisance条件、§5.1、§6及supp必要假设/反侧。5=2+1+2，具体 owner gap 定点深入；root 必要原源/owner 写前通过。只采用 fixed-policy/same-population/representative sampling 的 true-minus-pseudo loss correction 接口，不授训练policy无偏；Eq5/18 BCE符号与Eq21导数不一致，不静默修式，不采用收敛rate/网络权重距离子命题。SD1.5/XL局部退步和额外调用/残差成本保留，15 test runs不称15训练seeds；未核代码/复现，root 已实际顺读 L241/243 正文、clean-anchor 至系统边界邻接与本末注，非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2601-08198` — Daily 2026-01-15；[T-SPIN exact-v1](https://arxiv.org/html/2601.08198v1) §3/Eqs4–8/Prop1、§4/Table1–2、Conclusion/Limitations与B.1。2+2+2=6，current/historical response两项与online-reference区分gap深入；不授永不vanish或实际LLM全局解。proto cache lineage、fresh生成/固定gold drift、部分退步与不等token预算保留；8H10080GB/global64/max2048，precision Not Disclosed；未复现。root必要源/owner写前通过，root已实际核正文、前后交接及末注，非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2601-08421` — Daily 2026-01-15；[exact-v1](https://arxiv.org/html/2601.08421v1) Assumptions 2–4/Proposition3.1/Theorem3.2/Algorithm2与§6/Table1。2+2+3=7，条件 coverage 上界与联合设计采样差额深入；不采用印刷/定义有争议的 lower-bound 命题，不授任意 neural policy 收敛或无条件 coverage 增长。oracle/feature/realizability/batch、误差floor、fresh预算与非单调反侧保留；未复现。root必要源与owner写前通过，已实际核L254–279正文/邻接与末注，非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2601-04778` — Daily `2026-01-10`；[CounterVid exact-v1](https://arxiv.org/html/2601.04778v1) §3.2–3.4 Eq3–8、§4.1–4.3/Tables1–4、Limitations/Ethics。原2+1+2=5，具体input-vs-output pair接口缺口深入；只采用fixed-input output preference与fixed-answer input preference的不同合同，不授sameanchor纯因果或λ1梯度平衡。244人审/68%good、Qwen2.5-VL3B/7B及冻结visionencoder、短动作/生成3000GPUh与外部反侧保留；未复现，root必要源→owner写前通过，root实际正文/邻接与末注POST通过。

- `SF-2026-ARXIV-2604-08723`，Experimental：[exact-v1](https://arxiv.org/html/2604.08723v1) §2–5、Appendix D。Nemotron-8B，OpenR1 数学 pairs；generator experiment 固定 s1-3B rejected，correctness experiment 同 3,500 prompts，16.5k 全集与 top-k 样本数不同。GPT-OSS-120B medium reasoning/temperature0.6/五次评分，DPO LR5e-8/beta0.2；AMC/AIME avg@16 与其余 pass@1 分开。generator 与 judge 信号相关不排除全部来源/风格混杂，未采用普遍 data-efficiency 或 training-speed 保证；hardware/precision/deployment SLO 未在采用证据披露。root 已独立核必要原文与实际正文，采用通过；本地实验未复现。

- 2026-09-01 偏好来源的隐性信号：<https://arxiv.org/html/2608.31079v1> §3.2–3.4/5.1–5.3、Discussion 与评测附录。所测 teacher 反转、chosen-only SFT 和多 objective 支持受限行为迁移；behavior-rate log-ratio 是经验关系，不是由 DPO 公式推出的普遍因果定理。评测以全答对题目交集上的压力 prompt 为条件，不代表总体事实能力；反转也可能损害能力/格式。

本章从 KL-constrained optimal policy 推导 DPO objective，补齐 sequence logprob、数值 pair、beta/reference 与 chosen-likelihood 边界。DPO variants 不在 Draft 阶段展开为目录；任何改变 normalization、reference 或 preference model 的方法都应单独标注假设。

Primary-source 校验入口：

- Rafael Rafailov et al., "Direct Preference Optimization: Your Language Model is Secretly a Reward Model", 2023: https://arxiv.org/abs/2305.18290
- Disentangling Optimization Scale from Preference Scale in DPO（centered-softplus reformulation；Status: Experimental）:
  https://arxiv.org/abs/2608.27032v1
  - 证据边界：论文支持有限 `beta > 0` 下的 argmin equivalence、`beta -> 0` 连续端点及作者模型/数据上的
    optimization/KL 现象；不证明有限步 trajectory、所有 optimizer 或所有 preference distribution 下都更优。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-GRADIENT-GATED-DPO:start -->
- `SF-GRADIENT-GATED-DPO` — Daily `2026-05-05`；primary `arXiv:2605.02626v1`；Books review `books-review:SF-GRADIENT-GATED-DPO`。

  **已吸收的语义增量：** DPO 对 chosen/rejected 使用对称 sequence-level coefficient，但极低概率 rejected region 可能发生 destructive squeezing；probability-geometry gate 只调制 rejected-gradient magnitude，preference truth 与最终 optimizer commit 仍由独立数据和训练合同拥有。
<!-- daily-books-trace:SF-GRADIENT-GATED-DPO:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21089:start -->
- `SF-2026-ARXIV-2606-21089` — Daily `2026-06-18`；primary `arXiv:2606.21089v1`；Books review `books-review:SF-2026-ARXIV-2606-21089`。

  **已吸收的语义增量：** 重复 DPO campaign 的 checkpoint 链需要另存 strategy/evaluator memory；保留旧能力不等于积累了如何训练下一 campaign 的科学知识。
<!-- daily-books-trace:SF-2026-ARXIV-2606-21089:end -->

<!-- daily-books-trace:SF-2026-DPO-SCALE-SEPARATION:start -->
- `SF-2026-DPO-SCALE-SEPARATION` — Daily `2026-08-28`；primary `arXiv:2608.27032v1`；Books review `books-review:SF-2026-DPO-SCALE-SEPARATION`。

  **已吸收的语义增量：** 拆开 preference-noise 与 update scale。
<!-- daily-books-trace:SF-2026-DPO-SCALE-SEPARATION:end -->

- `SF-2026-ARXIV-2604-15602` — Daily `2026-04-20`；primary [GroupDPO v1](https://arxiv.org/html/2604.15602v1)；7分必要深入。新增coupled-score系数计算与逐sample backward分离，同参数点/stopgradient保一阶不保loss值/Hessian；随机性一致是工程推断非复现。H10080GB/checkpoint测overhead排参数optimizer base与optimizer.step临时峰、latency含optimizer，group pair仍可二次；任务质量不全胜pair。root source→actualowner采用及真实正文/相邻写后通过。采用依据 `papers/2026/04/_sources/daily-20260420/V3_DELEGATE_GROUPDPO_OWNER_PROPOSALS.md`。

- `SF-2026-ARXIV-2602-03412` — Daily `2026-02-05`；[CSO exact-v1](https://arxiv.org/html/2602.03412v1) §3.2.2–4/§3.3与§5.1 k/skip-PRM反侧。6分具体gap深入仅采用PRM定位→same-state one-action expert替换→CURRENT policy后缀→outcome验证→same-prefix step pair；不采noise-free、因果识别或equal-budget保证。Frozen pair、gold-based LLM judge与分支/后缀成本及普通pair回退保留；未运行代码/复现。root已实际核必要源与owner及148行正文、143–153邻接与末注，写后POST通过；日级Gate待验。

- `SF-2026-ARXIV-2602-06239` — Daily `2026-02-10`；[PEPO exact-v1](https://arxiv.org/html/2602.06239v1) §3/Alg1–2、§4.1条件、§5 Tables1–2与A1.4–5反侧。2+2+2=6，binary下估约束→tie mass/disjoint adapters→response-min的具体gap定点深入；有限support/log-ratio/BT/足够ensemble和tieupperbound条件保留，constant penalty及token-min不继承理论。接受率零/16cap、目标变体和全部前向/GPU-hours成本近正文；未运行代码/复现。root必要原源/owner写前通过并授窄锁，实际正文/邻接與末注經root非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2602-09533` — Daily `2026-02-12`；[ADPO exact-v1](https://arxiv.org/html/2602.09533v1) §4/Eq10/14、§5 Tables2–3、A canonical reward、B global partition、C prefix shift及E配置。2+1+3=6，具体分段非线性反馈差额深入，仅采用局部目标；sequence BT标签不授真实step credit，canonical shift与条件归一不授原reward/KL最优不变，细度反退与输出/搜索成本近正文。未核实现或复现；root必要原源/owner写前通过，实际正文/邻接与末注经root实际非作者POST通过、窄锁释放，不授日级Gate。

- `SF-2026-ARXIV-2602-11902` — Daily `2026-02-14`；[HyPO exact-v1](https://arxiv.org/html/2602.11902v1) §3 Eq7–13、§4/4.1、A5 同 SFT/同参数 h0 对照、§6 标签噪声与 A2–3 配置。采用负 reference margin 使 relative objective 过早满足而 raw policy margin 仍负的具体差额；不照录 Eq5/6 的 beta convention 冲突，不签 clipping 保持原 KL 最优、全局收敛或正确性，Table1 的 better-reference/h10 增益不单归因截断。未运行代码/复现；root 必要原源与 owner PRE、实际正文173/175与邻接165–187及末注519的非作者 POST 通过，窄锁释放，不授日级完成。

- `SF-2026-ARXIV-2602-13055` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.13055v1) §III-B Eqs6–7、§IV/关键反侧。2+1+2=5，固定 reference 的 consistency residual 替代接口差额深入；PF-ODE 相邻两点身份保留，surrogate 不借 DPO logratio/KL 保证，curricula/rank/sampler 混杂和 admin overlap lineage 保留，旧 curriculum 不重复计分。root 必要原源/actual owner PRE 与实际正文/完整邻接/末注非作者 POST 通过，锁释放；未核实现或复现，非日级验收。

- `SF-2026-ARXIV-2602-16802` — Daily `2026-02-21`；[RefEval exact-v1](https://arxiv.org/html/2602.16802v1) §3.2–4.3/Tables1–4与6。2+2+2=6，reference answer与frozen reference policy的具体差额定点深入；teacher偏差/风格、5候选10pairs、60K强teacher SFT与全部判分/训练成本近正文，不授免费self-improvement、规则verifier或judge真值。root必要原源/actual owner PRE、实际正文与完整邻接的非作者POST通过；未核实现或复现，非日级验收。

- `SF-2026-ARXIV-2602-22745` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22745v1)，必要原段/对照与局部反侧见当日core/owner packet。fresh非旧packet作者独核具体原证与actual owner差额，获root该owner窄ownership后写一段；作者正文及完整邻接实际顺读，root非写入者实际正文、完整邻接与自身末注POST通过，窄锁释放。采用正文窄命题，局部错误不授理论/全系统保证，未核实现或复现，不授日级Gate。
- `SF-2026-ARXIV-2602-22601` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22601v1)，必要原段/对照与局部反侧见当日core/owner packet。fresh非旧packet作者独核具体原证与actual owner差额，获root该owner窄ownership后写一段；作者正文及完整邻接实际顺读，root非写入者实际正文、完整邻接与自身末注POST通过，窄锁释放。采用正文窄命题，局部错误不授理论/全系统保证，未核实现或复现，不授日级Gate。

- FedPDPO `arXiv:2603.19741v1`：[§3–5/Alg1与必要D配置](https://arxiv.org/html/2603.19741v1)，supp_mar24实际必要原证、两head/共享本地目标、单机模拟与费用反侧。仅采用明确参数和合成margin分责，不采用§4完整理论soundness、factor平均权重等价、真实端到端通信、无泄漏、独立reward truth或生成安全；保offline PPO/extraepochs/test-round选择人口及大本地head成本，未复现/全附件。

- `SF-2026-ARXIV-2604-13029` — Daily2026-04-16补Apr15；[exact-v1](https://arxiv.org/html/2604.13029v1) §4.1–4.3/Eq7/Rules1–5、§5.1–5.3/T1–4/§6，2+2+2=6。只essential full/partial资格→加权margin组pair与reference来源分责；不采用§3.2 MPO梯度recipe。judge/知识/random-margin反側、阶段人口与全费近文。R87必要Source/R64date与R123修订后逐字PRE通过，root授此窄位置，resume_apr16_review实际真实正文/完整邻接/本人注POST通过；作者仅同步此注并实际读回，不授DAY或真实onpolicy因果。

- `SF-2026-ARXIV-2604-17299` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17299v1)§3/Eq4–13/Alg1、§4/T1–3、A4–5/C2/Limit。2+2+2=6安全受影响深入；只采用类别反馈的offline pair proxy/联合与条件分母/max与sum目标区别，不采约束达标/KKT/收敛。安全能力反退/overrefusal、所测配置和全费保报告；root必要Source/逐字PRE与实际正文/完整局部邻接/本人注非作者POST通过，窄lease释放；本注仅同步已发生结果，不授实现/复现或DAY。

- `SF-2026-ARXIV-2604-18239` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.18239v1)必要Source与本日SUP有效，2+2+2=6，具体接口差额必要深入。采用上述受限机制，不授完整概率路径等价、语义真值、全任务质量或服务SLO；支持、反侧与全费近正文。root实际owner/逐字PRE、保存正文完整两侧及本人注POST均通过，窄lease释放；作者仅行政同步并实际读回。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-20685` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20685v1)必要层，2+1+2=5，loss-normalized系数用于raw gradients的具体差额深入，保共同下降/Pareto桥不继承、单属性反退与全部梯度/judge费用；未核代码/复现。root非作者实际必要Source/owner/逐字PRE通过并授单段与本注窄lease，作者已写入并顺读完整邻接；root非writer实际新正文/完整前后/本人注POST通过，窄lease释放，仅行政同步，不授DAY。

- `SF-2025-ARXIV-2509-02709` — Boyle，Daily2025-09-05补Sep4；[exact-v1](https://arxiv.org/html/2509.02709v1)§3–5/Eq1–4/T1–4/B/C/E/F必要，2+1+2=5。只固定三元组人口内软偏好邻域；保hard-q退化/软分非真值、tie非唯一argmax、softlabel与robust半径、同源评价/零噪声反退/配置与全费，不授普遍鲁棒校准/临床或生产结论。未核图像、实现或复现；root30实际必要Source/具体owner/54.1逐字PRE通过并授本精确位，作者按批准稿实际保存本一段/独立marker/本人注，root32已一次真实非writer完整新增/完整两侧/本人注及限定两层QA通过，本精确位生效释放；本注仅同步既成事实，不授DAY。
- `SF-2026-ARXIV-2605-28775` — Daily2026-05-29补May28；必要精确v1与实际owner差额见SUP_SOURCES A13，root实际独核通过并授本指定一段＋本人注。作者真实保存并顺读完整新增/直接两侧，root已实际完整新增/直接两侧/本人注唯一POST通过，窄位释放，不预DAY；仅采正文限定接口/对照，未核无关附录、代码或复现。

- `SF-2026-ARXIV-2605-30021` — Daily2026-05-30补May29；精确Mayv1必要Source、具体owner与逐字PRE见本日SUP A53、reader R90/R95，首次2+1+3=6保持。只采正文限定机制，保反侧/费用与旧路径；未核实现/复现，不授一般安全/真值或性能保证。root已协调授本原单段+本人note精确窄位，作者实际保存，唯一reader R98已实际读完整新增/直接两侧/本人注POST通过并释放，不预日级。
- `SF-2026-ARXIV-2610-27895` — Daily2026-10-22，[exact-v1](https://arxiv.org/html/2610.27895v1)§3–6/Table1–2/Fig2–5必要域，2+2+2=6，具体DPO选择/迁移证据差额深入。保单训练seed、有限网格/两judge共同偏差、partial非统一早停、surrogate HPO非真实新增训练且费用不含评价；不采普适配置/缩放律或加速数字。root必要Source与reader R15 Source/owner/PRE通过；实际写后另见当日REVIEW，未复现。

- `SF-2026-ARXIV-2606-01436` — Daily2026-06-03补Jun02；[精确v1](https://arxiv.org/html/2606.01436v1) §3–6/A.1/B.1–3必要域，2+1+2=5。采用经验饱和正确样本的质量排序/离线目标接口，保SFT仍有效、GSM8K/selfjudge及instruct/entropy反退、组内devicebatch与全部制备/训练/选点费；不采用GRPO未来为已实现，不授通用迁移、真值、净性能或复现。root首必要与实际owner提案经jun03_next_reader R54独立Source/原单段PRE通过；本原单段及本人注已真实保存并完整邻接自读，jun03_next_reader R55已唯一实际POST通过并生效释放；本注仅同步既成事实，不第三正文审阅或预日级完成。

- `SF-2025-ARXIV-2510-01540` — Hilbert，Daily2025-10-04补Oct03；Diffusion-LPO原2+1+2=5，A200/R213 exact-v1印页4–10/15–20必要。只偏好图路径→suffix目标→forwardnoise surrogate消费差额；保Jensen非等号、式7/8共同平移/负logratio反侧、path权重/传递标签、group非等pair预算与局部反退/全费，不采精确marginal/RLHF保证、pairwise普遍低估或净速。只同partial6946785B内存显式trailer恢复的必要文字，非完整PDF/图像/字体；未核像素/code/复现，失败原件保，PRE/POST只据唯一reader真实层。

- `SF-2025-ARXIV-2510-08425` — Aquinas，Daily2025-10-11补Oct10；Godel R93 exact-v1 §2–4/式1–17/Algo1/T1–2/A/C首次必要完整消费，258097B原件。2+2+2=6，仅同condition零和优势正负group单sigmoid去噪代理/ODE造样分责差额深入；保零方差/共同常数条件、path/endpointKL差与Jensen上界、视觉/OOD反退及全费，不采exact DPO对应/20x统一净速或收敛。未核全像素/外部代码/训练复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2025-ARXIV-2510-15061` — Daily2025-10-21补Oct20；writer首次exact-v1§4/5/6.1/6.3/T2/7，Lorentz R15 key，2+1+2=5，sampler事件→局部logit训练差额深入。保softescape、69–96%吞吐代价、Gemma能力反退、Llama70B head-only及不等配置；不授完整分布保持/硬安全/净加速。未核实现或复现。

- `SF-2025-ARXIV-2510-22881`：Daily2025-10-29补窗；复用sole精确v1必要与R42实际owner支持；未核实现或复现。有限pair边缘似然与独立margin/丢entropy的目标身份，不复制BT-DPO泛论。

- `SF-2025-ARXIV-2511-01014` — Daily2025-11-05补Nov04BJT；[IF-Critic exact-v1](https://arxiv.org/html/2511.01014v1)Framework/式1–6、Experiments/T1–4、A/C/E/T6必要，2+1+2=5，critic错段替换的pair producer与sequence-DPO消费者差额深入。保teacher/多数/计数抽取权限、prefix后同文不必抵消、chosenSFT额外项、条件ties人口、各切片反退/表均值冲突和全部费用；未核全prompt/图像素/代码或复现，不采noise-free、普遍无损/成本保证。完整PRE/实际SAVE/fullselfread/sole磁盘POST仅依本日canonical真实后到事实，不由本注预签。

- `SF-2026-ARXIV-2611-03298` — Daily2026-11-04，exact-v1，2+2+2=6；消费root R143首次受影响必要及已授完整短稿，不重复Methods/代码或复现。仅token/AST/clause依赖的监督单元与反例negative资格；保reference/beta非同精确loss、完整参考/正候选SFT、mask非参数隔离、DB不等价非question真值与全费。作者实际SAVE，root actualPOST以后到本日REVIEW为准，不预签。

- `SF-2026-ARXIV-2606-26387` — Daily2026-06-27补Jun26；[VIGIL exact-v1](https://arxiv.org/html/2606.26387v1)§2–4/T1–6/7Alg1/8–10/12必要SOURCE_ROOT首备，2+2+3=7。仅fixedtoken逐层visual访问介入/同mask reference的双logratio分责；保非PMI/CMI/do-proof、gap只压blind/abs gate反侧、alpha口径未闭、表轴冲突/有限保留与全费，不授真实因果/无能力税/净速。未核实现/图像素或复现，soleSource/PRE/SAVE/POST以后到真实层为准。

- `SF-2025-ARXIV-2511-06222` — Daily2025-11-12补Nov11；SPA exact-v1 §2–4/A–F必要由same sole R65首次准备、writer消费，2+1+2=5，仅pair词典序-v-loss/概率/绝对threshold分责gap深入。保scorecov非真值、gap抵消/零分母、minprimarygap/reference偏斜反例与平方目标非实际weightedSimPO、help/能力反退和全部采样过滤训练回归费，不采strictsafety/nevertrade/无监督即无规范或免费。未核图像素/外部代码或复现；完整PRE/真实SAVE/fullselfread/同soleactualPOST只以后到canonical实际层为准，不预签。

- `SF-2025-ARXIV-2511-09105` — Daily2025-11-14补Nov13；exact-v1 Preliminaries/ThreatModel/MinimumCost/合成与LLM/C-D及A必要证明，2+2+2=6，R39首次必要消费，仅固定feature-moment-v-离散标签身份差额深入。保有限argmin/globalspan、概率非sigmoid自动等同/±1差为2、round非精确最少、adaptive非真embedding最优、三Phi/Llama配置/8H200/三数据及HH/social反侧和全费；不采真实DPO精确等价/危害保持，precision未披，未核实现/复现。全文PRE/窄位/SAVE/fullselfread/sole实际POST只后到层。

- `SF-2026-ARXIV-2607-00862` — Daily2026-07-03补Jul02；exact-v1§3–5/仅A设置必要，2+1+2=5，same sole R53 Source。仅正确/错误人口内相反长度—置信配对与非对称目标差额深入；保外部gold、offline非online halting、全部rollout/全词表评分费与ConCISE更短反侧。未核代码/全C证明或复现；same sole R56完整PRE已核（DP winner按长度、置信差只打分），root指定窄位许可；作者真实SAVE/selfread后交same sole actualPOST，不预I。
- `SF-2025-ARXIV-2511-19436` — Daily2025-11-26补Nov25；消费R125 exact-v1§3–4/Eq1–6/T1–5及T6费用必要、2+1+2=5，仅自评分轨迹→极值pair/scoregap课程gap深入。保4008video/18886相关pairs、t0/reference/beta未闭、camera反思反退/课程混杂、4A800适配及数百小时制备全费；精确v1不借later DREAM，不授真实偏好/完整recipe/无幻觉或SLO，未核视频像素/实现/复现。PRE/SAVE/POST依实际后到。
- `SF-2025-ARXIV-2511-19268` — Daily2025-11-26补Nov25；消费R202 exact-v1§3–5/Eq1–13/T1–8/B3/C/D2/G17–30/H6必要，2+2+2=6，仅双contextpair/双sigmoid和stoppedloss权gap深入。保共享theta反例/数据非纯轴、ALB B4-v8/reference时钟未齐、SGMSE0反例/CLIP量尺与差额误述、style/多轮反退/每轮8A800×5h+4A100×3h实费；不采完全正交/双目标每步下降/SG严格保证或无限迭代，未核全E/H余图/代码/复现。PRE/SAVE/POST依实际后到。

- `SF-2025-ARXIV-2512-00709` — Daily2025-12-03补Dec02；exact-v1§3–6/A三proof/D/E，2+1+2=5/sole R14；仅intention-vflip likelihood与联合识别具体gap深入。保p/epsilon未知对称/p=.5、局部条件/原proof符号不齐、噪声构造支持/ACC子样本非trainseed、零噪声反退及全费；不采全局收敛/真偏好恢复，未核实现复现，PRE/SAVE/POST以后到实际记录。

- SF-2025-ARXIV-2511-22974 — Daily2025-12-02补Dec1；2+2+2=6，R131必要标准/R213实际gap，§155仅同RM overall选pair-v-OM/CM分侧train-ref MSE重权目标深入。保非整pair标量/reference同变、selfcritic非真/人标与同步未闭、OMCM单加退/tie人口及全费；不采消hack/faithful/普通DPO全保证，未核代码复现。PRE/SAVE/POST据实际。

- `SF-2025-ARXIV-2512-05387` — Daily2025-12-09补Dec08；exact-v1§3/Alg1/§4.1–4.8/T1–5必要，2+1+2=5；仅原错误score选择修复来源-v-refined pair/gold资格gap深入。保同policy原子/NLI自评/修复共错、DPO+NLL非新目标、选择与小模型/质量反退、80doc人评ties与全费用，配置未披露不补recipe；未核代码复现。完整PRE已通过，真实SAVE/自读/POST据后到事实。

- `SF-2026-ARXIV-2607-10601` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §3–5/B1–4/D2标准必要，仅expert-state currentstudent负样本刷新与正负同schema gap深入。保different非wrong/skip选择、frozenref-vsampler、offline支持、PPA保义/非线性加权与local logit非全θ保证；Table2 gap反侧/refresh过拟合、三seedstd非CI及perstep非全训练费，不采零噪声/全程对齐或替代所有RL，未核源码复现。PRE/SAVE/fullselfread/soleactualPOST仅后到本日真实层。

- `SF-2025-ARXIV-2512-06258` — Daily2025-12-10补Dec09；本人exact-v1 §2–4/Eq1–4/Alg1/T1–3/A2–3定义与A5，R39必要独核通过，2+2+2=6。仅历史失败作为采样条件/fresh DPO pair三身份gap深入；保base selfjudge非faithful、x/p_aug未唯一、ARI59.4逊60.8与8H10080/G8/550steps及全部生成存取费，未核图中完整prompt/实现或复现。完整PRE/真实SAVE/selfread/solePOST以后到层。

- `SF-2025-ARXIV-2512-13240` — Daily2025-12-17补Dec16，2+1+2=5；R141/R241及§148 exact-v1§3.1–4/E1–17/4.1–5/T1–4/5必要标准，仅外部GT局部hint pairproducer→无hint preference/KL/anchor consumer gap深入。保LLaVA1.5 7B/13B/4k/4epoch/b4/LoRA256/512、条件分布非strict onpolicy、常量delta/MI/梯度不证、RD两侧stopgrad未闭、AMBER改善-vcoverage/POPE等反退与全费；不补完整recipe，不采无外证/无幻觉/稳定或净低费，未核像素/实现复现，PRE/SAVE/fullselfread/solePOST依实际。
