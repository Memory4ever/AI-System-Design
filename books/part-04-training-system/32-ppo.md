# 第32章 PPO

**Knowledge Tree:** Part IV Training System：模型能力如何产生
**Stable Knowledge Node ID:** `TRAIN-PPO`
**Legacy Chapter:** Ch28
**Status:** 本版定稿

**Roadmap Intent:** 从策略优化角度理解传统 RLHF 的训练过程。

## 本章要回答的问题

[第 31 章](./31-rlhf.md#从-reward-到-policy-objective)给出了奖励和偏离参考策略的代价。先固定这把尺子：怎样把完整回答的得分变成逐 token 的参数更新？既然生成很贵，为什么不能把同一批高分回答反复用下去？

本章讨论带 critic 的 PPO-Clip。**优势告诉策略想往哪边改，概率比记录从采样起已经改了多少，裁剪决定这个样本是否还值得沿原方向继续推。** 第一次更新后，这批回答就不再是从当前策略新采的了。PPO 用采样、估值和多份模型状态换取可监测的更新过程；裁剪本身不给参数变化或 KL 划硬边界。

本章使用 `pi_theta` 表示当前 policy，`pi_old` 表示生成 rollout 的旧策略，`a_t` 表示第 `t` 个 token action，`s_t=(x,y_<t)` 表示当前 prefix state，`A_t` 表示 advantage，`epsilon` 表示 PPO clip range，`V_psi(s_t)` 表示 value model。

库存 3 件，订单要 2 件，至少留 1 件。让旧策略自己回答，它先选了“放行”，又给出“还剩 1 件”的依据。为便于复算，把这两次选择各抽象成一个动作，不假定这两段文字各只占一个 token。先看任务项：前一步不给分，最后验收通过给 1 分，不折扣。沿[估值与优势](#valuereturn-与-advantage)、[旧策略概率](#为什么需要旧策略概率)和[裁剪对照](#两个-clipping-小例子)跟踪同一条采样，再把参考策略放回[一轮训练](#ppo-的一次训练迭代)。

## 把语言生成写成策略过程

对 prompt `x`，模型逐 token 生成 response：

```text
s_1 = x
a_1 ~ pi_theta(. | s_1)
s_2 = (x,a_1)
a_2 ~ pi_theta(. | s_2)
...
y = (a_1,...,a_T)
```

每个生成的 token 是一个动作，前缀是状态。EOS 可以标志回答终止；达到长度上限只说明这次采集停了。后面若会续写，窗口末尾仍有未来回报；若任务规则规定到上限就按现有回答评分或判失败，则按终局结算。Reward Model 或 verifier 常在完整回答后给出终奖。

这与 Pretraining teacher forcing 不同。训练数据不是固定 labels，而是 policy 自己采样出的 actions；policy 一旦改变，trajectory distribution 也改变。

## 最直接的 Policy Gradient

目标是最大化期望 return：

```text
J(theta) = E_(tau ~ pi_theta)[R(tau)]
```

这里先取 `gamma=1` 的有限回答，以总奖励为目标。若目标改为 `E[sum_t gamma^(t-1) r_t]`，按整条轨迹求和的梯度还须带相应的 `gamma^(t-1)` 权重，或把它吸收到折扣 state 占用测度；不能只换成折扣 return、却默认未加权的时间人口仍给同一精确梯度。后面 GAE 中也可把折扣用作估计的偏差–方差旋钮，届时应与原目标区分。

在上述未折扣目标下，Policy gradient 可写成：

```text
grad J(theta)
= E[sum_t grad log pi_theta(a_t|s_t) * A_t]
```

这里的优势不是原始得分。先把它理解成“选这个动作后，预期比从这里照常采样好多少”。`A_t > 0` 时，这一项鼓励提高该动作在该前缀下的概率；`A_t < 0` 时则鼓励降低它。

为什么不能直接把 1 分当作 loss 反传？固定验收规则后，已经采出的回答得几分不随参数变；变的是采到它的概率。对每条可能的回答写出 `P_theta(y|x) * R(y)`，求导用 `grad P = P * grad log P`，再求和，就能用实际采样估计这份期望，不需要奖励可微。两步回答的概率是两个条件概率之积，取 log 后相加，所以终奖会同时乘到两步的 `grad log pi` 上。若还有中间奖励，动作之前已拿到的分数在给定前缀后是常数，可以像下一节的基线一样减掉，只留下从这一步开始的回报。

对 softmax 的整组 logits，`grad log pi(a)` 是“被采动作的 one-hot 减当前概率向量”。多个样本经共享参数合并后，不保证每个动作的概率都沿自己的建议单独变化。训练策略（actor）时，已构造的优势按常量使用，不顺着估值器（critic）的计算图反传。

直接让每一步都乘终奖，估计的方差可能很大。例如同一句“放行”之后，有时理由正确，有时算错。要判断这次得 1 分有多意外，至少得知道从每个前缀出发通常能得几分。

## Value、Return 与 Advantage

即时奖励是 `r_t`，从当前位置开始的折扣回报是 `R_t=sum_(k>=0) gamma^k*r_(t+k)`，其中 `gamma` 是折扣因子。订单例里即时奖励为 `[0,1]`，两步看到的回报却都是 1。问“按采样策略从这里继续，平均能得几分”得到状态价值 `V(s_t)`；先指定当前动作再照常续写，得到动作价值 `Q(s_t,a_t)`。两者之差 `Q−V` 才是真实优势。一次采样给出的是回报的一个实现，既不是条件均值，也不能证明某个 token 导致答对。

Value model：

```text
V_psi(s_t) ~= E[R_t | s_t]
```

在一批旧策略轨迹上，估值针对 `pi_old` 续写；复用这批数据时，不把它改称更新后策略的价值。以下沿用 `A_t` 表示交给更新的优势估计。最简单的做法是用一次实际回报代替 Q：

```text
A_t = R_t - V_psi(s_t)
```

为什么能减baseline？在固定state上，若`b(s)`不依赖当前所采action且更新时停止梯度，`E_a[grad log pi(a|s)*b(s)]=b(s)*grad sum_a pi(a|s)=0`。因此用真实采样回报减这样的baseline不改变原score-function期望；但baseline若含本action的奖励泄漏、或以有偏bootstrap替代回报，就不能只凭“detach”继承这个结论。合理拟合可以降方差，任意baseline却不保证更好。

等到终局才用样本回报，会把后续采样的运气也带给第一步。若只等一步，就得用后继状态的估值代替余下回报，这叫自举（bootstrap）。用这份一步预测减去原估值，得到时序差分残差 `delta_t`。广义优势估计（Generalized Advantage Estimation，GAE）还让后面各步的残差回来纠正这份预测：

```text
delta_t = r_t + gamma V(s_(t+1)) - V(s_t)

A_t^GAE
= delta_t
  + gamma lambda delta_(t+1)
  + (gamma lambda)^2 delta_(t+2)
  + ...
```

`lambda` 控制后续残差传回当前步骤时衰减得有多快。若估值准确，给定当前状态和动作，一步残差的期望已经是 `Q−V`；后续残差按策略平均为零。若估值不准，缩短这条纠正路径通常能减少后续采样带来的波动，却可能留下自举偏差。[GAE 式 (16)–(18)](https://arxiv.org/pdf/1506.02438#page=5)给出了这两个端点。LLM RLHF 常有稀疏 terminal reward，并加入每 token KL shaping；具体 return construction 必须与实现一致。

取两步轨迹、`gamma=1`、奖励为`[0,1]`，当前value为`[0.2,0.4]`、真正终点value为0，则TD残差是`[0.2,0.6]`。`lambda=1`时首步优势为`0.2+0.6=0.8`，正好是采样回报1减初始value；`lambda=0.5`时变成0.5，更依赖中间估值。这里的`lambda`控制trace，不改变真实奖励；终点、普通采样截断和主动判失败的停止必须分别定义，不能都把下一value默认为0。

Value model 也需要训练：

```text
L_value(psi) = E[(V_psi(s_t) - R_target_t)^2]
```

这里要决定标签 `R_target_t` 从哪里来。若取采样回报，两步标签都是 1。若取冻结的 `V_old + A^GAE`，用上例 `lambda=0.5` 得到的则是 `[0.2+0.5, 0.4+0.6]=[0.7,1]`。首步标签一半来自真实终奖，一半来自中间估值 0.4；若这个估值偏高 0.2，首步标签和这份优势都会高 0.1。改回 `lambda=1` 时相邻残差中的中间估值一正一负抵消，首步仍要减初始估值。由此可见，估值失准既会给策略更新添噪声，也可能被写回下一次训练标签。

长回答只有终局奖励时，还要分开处理 critic 的起始误差与奖励在长轨迹上的衰减。一个[受限的 VC-PPO 构造](https://arxiv.org/html/2503.01491v1#S3)先用固定 SFT 策略的 rollout 和可验证终局回报预训练 critic，再用 `lambda_actor` 形成 actor 更新所读的 advantage，用独立的 `lambda_critic` 形成 critic 回归所读的 return target。后者可取更大的 λ，让终局信号抵达更早的前缀，不必同步改变 actor 的更新估计。预训练和两个估计消费者都要单独核验：旧策略的回报不保证对新策略仍校准，较长 trace 会改变偏差与方差。作者在所测 Qwen 长 CoT 数学任务中观察到收益，但增加 critic 预训练步数并非单调更好，也不能据此宣称共享 λ 普遍失效。<!-- source-family:SF-2025-ARXIV-2503-01491 -->

## 为什么需要旧策略概率

Rollout 由 `pi_old` 生成，但 update 后评估的是 `pi_theta`。Importance ratio：

```text
rho_t(theta)
= pi_theta(a_t|s_t) / pi_old(a_t|s_t)
= exp(logp_theta_t - logp_old_t)
```

当 `rho_t=1`，新旧策略对已采样 token 概率相同；`rho_t>1` 表示概率增大，`rho_t<1` 表示概率减小。

为什么是新概率除以旧概率？在同一前缀下，旧样本中“放行”占比的期望是 0.50。若当前概率为 0.65，每次看见它给 `0.65/0.50=1.30` 倍权重，期望贡献的概率质量才回到 `0.50×1.30=0.65`。这一换算要求旧策略能采到当前要计入的动作；若生成时过滤掉它，保存过滤前的 logit 也补不回样本。

但到了第二步，样本中“已经放行”的前缀仍来自旧策略。即便两份策略在这里给同一依据的条件概率都是 0.40，第二步比率为 1，整条回答出现的概率也已从 `0.50×0.40=0.20` 变成 `0.65×0.40=0.26`。所以先固定旧前缀和优势，只重加权当前这一步的动作，得到的是一个局部代理目标。

朴素 surrogate objective：

```text
L_PG(theta) = E[rho_t(theta) * A_t]
```

第一步优化前，若两边计算的是同一分布，比率全是 1，为什么还能更新？分母是记录下来的常数，只有分子对当前参数求导，故 `grad rho_t = rho_t * grad log pi_theta(a_t|s_t)`。在起点，这就给出前面的策略梯度样本项。若同一批做很多轮，比率可能远离 1，前缀分布也越发不合，更新就可能不稳定。

既然代理目标只在旧策略附近可信，能否先划出允许更新的范围？在每个前缀 `s` 上比较新旧策略对**全部动作**的分布，记 `D(s) = KL(pi_old(.|s) || pi_theta(.|s))`。若要求所有前缀的 `D(s)` 都不超过同一上限，就要处理数量庞大的约束。[TRPO 式 (12)–(13) 与 §6](https://proceedings.mlr.press/v37/schulman15.pdf)把逐状态限制近似为按旧策略访问状态的分布取平均，再用样本估计，借助共轭梯度和线搜索近似求解。

平均约束放过了什么？假设一类前缀只占旧策略访问量的 1%，这类前缀的 `D(s)=0.5`，其余全是 0。平均值为 0.005，能通过 0.01 的上限，那 1% 的前缀却远远超限。若还希望直接用一阶优化器反复训练小批样本，省去每轮的约束求解，能否换个问法：当某个动作的概率已沿优势指示的方向改了很多，目标还应不应该继续奖励它？

## PPO clipped objective

PPO 使用：

```text
L_clip(theta)
= E[
    min(
      rho_t A_t,
      clip(rho_t, 1-epsilon, 1+epsilon) A_t
    )
  ]
```

训练最大化`L_clip`。`min`给出未裁剪surrogate的逐样本下界，而不是新policy真实return的无条件下界；当update已沿advantage指示方向走得太远，该样本项不再提供继续向外的收益。[原始PPO §3](https://arxiv.org/pdf/1707.06347)定义的正是这个区别。

Clipping 不是把所有 ratios 强制截断后再训练。它截断 surrogate improvement，gradient behavior 还取决于 advantage 正负。

## 两个 clipping 小例子

设 `epsilon=0.2`。先接着算订单：固定上面 `lambda=0.5` 得到的优势 `[0.5,0.6]`，暂不归一化。复用时若比率为 `[1.30,1]`，首步取 `min(1.30×0.5,1.20×0.5)=0.60`，后一步取 `1×0.6=0.60`。两项数值相同，斜率却不同：首项再提高概率也不加分，第二项对自己比率的斜率仍是 0.6。

为单独观察符号，下面另取绝对值为 2 的优势作对照，仍固定同一个动作和前缀。

**正 advantage：** 假设带依据的订单回答在某个前缀对应的采样动作获得正优势。比较同一前缀、同一动作的新旧概率，不比较两条不同回答：

```text
A = 2.0
rho = 1.30

rho * A             = 2.60
clip(rho,0.8,1.2)*A = 2.40
min                 = 2.40
```

策略已把正优势动作的概率相对提高了 30%，超过 20% 的部分不再增加该样本的目标值。

**负 advantage：**

```text
A = -2.0
rho = 0.70

rho * A             = -1.40
clip(rho,0.8,1.2)*A = -1.60
min                 = -1.60
```

策略已把负优势动作的概率相对降低了 30%。乘负数后大小关系反转，目标取更小的 `-1.60`，继续压低概率不再获益。

只交换优势符号，结果就不同。`rho=0.70` 配 `A=+2` 时取 1.40，对比率的斜率是 +2；`rho=1.30` 配 `A=−2` 时取 −2.60，斜率是 −2。两者都保留纠偏梯度。若只把比率夹进 `[0.8,1.2]` 就乘优势，这两项的梯度反而都会消失。因而统计越界率时还要区分真正截平的比例，并与实际 KL、质量和重采样频率一起看。

就算一次也没越界，能给整个分布划上限吗？设只有三个候选，旧概率是 `[0.50,0.25,0.25]`，在这个前缀只采到第一项。若新概率是 `[0.50,d,0.50−d]`，其中 `0<d<0.50`，采到的比率始终为 1，而 `KL(old || new)` 中的 `0.25 log(0.25/d)` 在 d 趋近 0 时可以任意大，另两项有界。没采到的动作根本没参加上面的比较。即使采到且截平，也只是关掉了这一项的局部激励；同批其他样本、共享参数和有限步长仍能把它推得更远。

共享表示退化会让界外漂移出现可诊断的结构。若不同状态的策略特征趋于共线，在一个状态上还未截平的更新，就可能沿共享方向继续推另一个状态已截平的概率比。平均熵也可能漏掉退化：所有状态输出近似同一个高熵分布时，状态间策略差异仍可消失。可把特征秩、跨状态的策略方差、概率比超出上下界的方向和幅度与任务回报并读。[受限 PPO-Clip 对照](https://arxiv.org/html/2405.00662v1#S3) 用两状态模型解释这个路径，在所测 ALE 和 MuJoCo 的一些条件下，多轮复用同批轨迹加快表示退化；在部分 ALE 对照中，相对采样策略约束同一状态的预激活变化减轻了退化，稀疏奖励的 Gravitar 则有共用 actor/critic 主干反而更差的例子。这里的诊断和干预均依赖训练条件。<!-- source-family:SF-2024-ARXIV-2405-00662 -->

## KL penalty 与 PPO clipping 不是同一约束

RLHF 常同时加入 reference policy KL。先看完整回答分布：下面的 `r_total` 要对当前策略采样的 `y` 取期望。第二项对同一题的所有回答是同一个数，但它本身依赖当前参数。

```text
r_total(x,y)
= r_RM(x,y)
  - beta * KL(pi_theta(.|x) || pi_ref(.|x))
```

二者角色不同：

```text
PPO clipping  constrain update relative to pi_old rollout policy
KL penalty    constrain behavior relative to fixed pi_ref
```

`pi_old` 会随 rollout iteration 更新；`pi_ref` 通常保持冻结。把它们混成同一模型，会破坏算法和 checkpoint 状态理解。

回到“放行”。采样时概率为 0.50，当前为 0.65，参考策略给 0.10。PPO 比率是 1.30，当前相对参考的比率却是 6.50。如果下一批直接用当前策略生成，新一轮起点的 PPO 比率回到 1，相对参考的比率仍是 6.50。原始 PPO 另有相对**旧策略**调节 KL 惩罚强度的方案；看到日志里的 KL，先查两边是谁、方向如何。

把这个整题的 KL 当常数减给每条回答，再停止它的梯度，会怎样？在未裁剪、同策略采样、按整条回答求和的策略梯度期望里，它就像前面的题面基线一样被消掉了。[InstructGPT 式 (2) 的 RL 项](https://arxiv.org/pdf/2203.02155#page=9)用的是**随采样回答变化**的对数概率比。若在收集订单样本时就把参考代价写入奖励，一种做法是在第一步记 `−beta × log(0.50/0.10)`，随这批优势一起冻结；这里既不用 1.30，也不用更新后的 6.50。即使任务只在终局给分，合成奖励也不再是 `[0,1]`，要重新算回报和估值。为什么可以这样估计？完整回答的概率相乘，取 log 后沿步相加；按生成分布采样，对它相对参考的 log 比取期望才得到相应 KL。

对这个期望求导时，log 比本身也依赖策略参数。为什么采样后还能先把它冻结？在参考固定、策略支持不变且可交换求和与求导时，直接求导多出的项正比于 `E_y[grad log pi_theta(y|x)]=0`。剩下的是采样概率的导数乘以每条回答自己的 log 比。这一消项说的是当前策略下的期望，并不保证复用、裁剪后的更新仍是精确梯度。单次 log 比可负，旧样本的平均值也不自动估计更新后策略的 KL。改用全词表求和，会改变估计的波动和计算费用。

把数代回订单。作为教学对照，令第二步采样和参考概率同为 0.40，取 `beta=0.4`。先固定旧估值 `[0.2,0.4]` 来隔离奖励变化，并不假设它已对新目标校准。即时奖励变成 `[−0.4 log 5,1]`；首步回报仍为正，约 0.356。用原来的 `lambda=0.5`，首步优势却是 `0.5−0.4 log 5≈−0.144`，第二步仍为 0.6。因而在同一个 `rho=1.30` 处，首项从截平变为有纠偏梯度。若改用完整回报减基线，首项反而是 `0.356−0.2≈+0.156`。排查一个答对却被压低概率的动作时，需要同时查奖励分项和估值参与了几步。

[条件 KL 估计](https://arxiv.org/html/2504.10637v1#S3.E17)从当前策略采前缀，在每个未停止位置对完整词表计算当前策略相对 reference 的条件 KL，再沿序列累加；每条估计非负，按全期望对同一有限截断的序列 KL 无偏。EOS、词表支持及截断目标必须对齐，只算 top-k 不自动保目标。条件化去掉的是单步在该前缀下的抽样波动，不能保证整条路径降方差：不同步用不同前缀，原 log-ratio 的跨步协方差可能抵消波动，固定两步且四条路径均有正概率也能反转比较。[IMDB 对照](https://arxiv.org/html/2504.10637v1#S5.SS1)观察到较低标准差，但不是通用或等算力结论。优化时还要分开给定前缀的条件 KL 导数和当前策略到达前缀的概率变化；固定样本只反传第一项不是完整的 on-policy 梯度，旧策略采样需另核支持与重要性校正，`pi_old` 不是 reference。两份全词表求值、归约和梯度均计费；目标支持、方差实测或预算不合时，保留已验的 sampled estimator 并明确采样与梯度口径。这不为 PPO 提供硬 trust region。<!-- source-family:SF-2025-ARXIV-2504-10637 -->

## 完整 PPO-style loss

训练实现常组合：

```text
maximize policy surrogate
minimize value loss
encourage or monitor entropy
penalize reference KL
```

一种抽象总 loss：

```text
L_total
= - L_clip
  + c_v * L_value
  - c_e * H(pi_theta)
```

这里按最小化写，故希望提高的策略目标和熵 `H` 前面都是负号，`c_v`、`c_e` 分别控制估值误差和探索奖励的权重。参考 KL 若已进入回报，就通过优势进入第一项；若改作独立损失，则需另加带正系数的惩罚，核对采样分布和梯度路径。两个位置都加会让同一偏离付两次代价，不能默认等价。

还要查分母。设同一题的一条简答有 2 个有效动作，另一条详答有 6 个。把所有有效位置一起平均，简答占 `2/8`；若各条先平均再等权，简答占 `1/2`。若两条每步的未裁剪项分别都是 +1 和 −1，前者得 −0.5，后者得 0。这里比较的是样本权重和目标值，不是把不同位置的梯度当成同一向量。即使裁剪公式完全一致，长度、掩码与归约顺序也会改变训练。

## PPO 的一次训练迭代

```text
1. sample prompts
2. pi_old generates variable-length responses
3. store old token logprobs and masks
4. reward model / verifier scores responses
5. reference policy computes logprobs
6. value model predicts values
7. build rewards, returns and advantages
8. update policy/value for several minibatch epochs
9. measure KL, clip fraction and reward
10. refresh pi_old and collect new rollouts
```

顺序中真正不能交换的是数据依赖。奖励、参考和估值可以对同一条已生成回答分别求值，但第 8 步反复读的旧概率、优势和回归标签要先定好；若每次都用刚更新的 actor 覆写分母，起点就会移动，累计变化看起来又接近 1。若 rollout 与 update 异步太久，`pi_old` 过旧；若序列掩码错误，填充值会进入优势和损失；若在不同分词或提示模板下重算旧概率，分子和分母甚至没有比较同一动作。

## 为什么 PPO-style RLHF 很耗资源

常见内存/计算对象包括：

- Trainable actor parameters、gradients、optimizer states。
- Trainable critic/value parameters 与状态。
- Frozen reference policy。
- Frozen Reward Model。
- Rollout tokens、old logprobs、values、rewards、advantages 和 masks。

这些模型可以共享初始化权重，却不代表运行时能无条件共享同一份 mutable parameters。不同并行布局、offload、quantization 和 checkpoint policy 会影响资源设计。

Autoregressive rollout 往往是重要成本。更快的 training backward 不能解决 generation bottleneck；训练系统可能需要专门 rollout workers、policy weight synchronization 和 variable-length batching。

## 目标与动作空间变化：先确认仍在优化什么

到这里可以直接用[诊断指标](#关键诊断指标)检查一次标准更新。若订单验收规则和动作定义都不变，主要分歧是[用什么估优势](#优势估计的分辨率成本与成立条件)、[旧样本还能否复用](#行为概率与旧数据复用的扩展边界)和[限制哪一步变化](#更新约束的条件分支)。先看一个更早的分岔：若交付物、打分方式或可选动作本身变了，原来的期望回报还代表想要的结果吗？

普通期望目标适合反复部署的policy；若交付物变为“在单个可验证问题上找到一次最好的解”，最大样本reward与平均policy return就不再是同一目标。一个受限分支用 `log E_a[exp(beta(s) R(s,a))]` 强调高reward尾部，按当前起始state调节beta，再以子节点的最大reward而非均值选择复用的解状态。它同时改变训练偏好与搜索起点：复用历史artifact延长有效修改链，不代表获得可反复部署、跨状态稳健的policy；前面的基础部分仍以普通期望目标解释PPO。<!-- source-family:SF-2026-ARXIV-2601-16175 -->

[必要方法与同采样对照](https://arxiv.org/html/2601.16175v1#S3)只支持可信、连续可测 reward 下的适应性目标分支，GPU kernel 例证须先通过 correctness/timeout evaluator。beta 过大早期不稳定、过小后期改进信号消失，max-child 也依赖历史状态与探索预算；LoRA 更新、重复执行、远端评价和 artifact 保存均付费，同 sampling 次数并不匹配总训练 compute，单 run 最佳 kernel 也不是统计支配或生产 SLO。reward 不可信、只关心复用 policy 或净预算不足时，保留 frozen-policy 搜索/普通期望优化和独立解验证，不由一次极值改写通用 RLHF 目标。

策略初始化也可先消费环境内的控制能力目标，而不立即优化下游任务：在固定transition与观测/动作接口下，分别求不同horizon的动作序列—后继状态channel capacity，将其折扣和作intrinsic reward预训，再保持动力学不变、换extrinsic reward适配。[Discounted Empowerment的受限分支](https://arxiv.org/html/2510.05996v1#S3)因此区分单state达到容量的输入分布，与导航到高容量state的policy；前者的信息几何不自动证明后者最接近每个下游最优。各horizon独立最大化也不保证同一policy同时达到它们，容量依接口且仍需horizon/折扣，不能称无目标先验或未知环境零样本理解。原有限gridworld收益及PPO未见明确改善只约束受测reward，不授无害探索；全部transition/容量表、预训或行为克隆、逐goal微调与独立任务回归均付费。动力学、reward、覆盖或净预算不合时，保原task训练、已验intrinsic探索与硬安全限制，不由更高容量或较少下游步数签发总费更低、通用最优初始化或语言模型已具相同能力。

<!-- source-family:SF-2025-ARXIV-2510-05996 -->

### 共同的分数，能不能拆给不同动作？

把订单的决策和理由画成两个输出头，假设两头在给定输入后独立采样。取一个参数方向，沿它的两项 log 概率导数分别为 +1 和 −1。共同优势为 1 时，这条样本在该方向上的贡献是 `(1−1)×1=0`；若把优势分成 0.8 和 0.2，各头只乘自己那份，贡献却变成 `0.8−0.2=0.6`。优势总量没变，梯度已经改了。这个算例只检查求导，不能从单条样本推断整批更新的好坏。

联合动作即使能按heads因子化，原任务的policy gradient仍由共同优势乘各head的score之和；把优势拆成多份后，$\sum_h A_h=A$ 并不允许越过不同的 $\nabla\log\pi_h$，变成 $\sum_h\nabla\log\pi_h A_h$ 仍估计原梯度。[一份受限factorization对照](https://arxiv.org/html/2606.26574v1)中的state-only正权重或归一到和1，也不足以恢复这个等式：不同state通过共享参数产生相反方向时，重权会改变抵消，一个共享logit分量的原梯度可为−0.125、重权后却为+0.0875。这是对打印保证的解析检查，不是训练复现；单分量反向与完整参数向量的上升性也须分开，不能据正权重自行签发原目标ascent。应声明head优势、stop-gradient权重、state人口及实际weighted estimand，分别验原return和改变后的目标；PPO clipping、critic近似或权重和为1不会自动修复错配。有限实测仍可支持branching critic/factorization的局部取舍，不等所有分头无效；各head/critic、rollout/replay、continuous积分、温度/训练调参与独立原任务回归均付费。依赖、估计对象或净效用不合时，保共同advantage、标准PPO和已验动作接口，不由加权GAE授无偏、通用收敛或真实控制安全。
<!-- source-family:SF-2026-ARXIV-2606-26574 -->

baseline 的合法粒度还取决于被减去的量是否随动作变化。固定 scorer 与共同用户 history 参考分布 Q，可把 协同过滤（CF）奖励 写为 item 在 Q 上的均值与用户相关 residual；[一项受限推荐训练对照](https://arxiv.org/html/2611.07588v1#S3)发现 frozen scorer 的直接排名仍有个性化，但 raw reward 进入 GRPO 后会集中 exposure，mean-only 更集中、residual 训练更分散。这里减去 item-dependent mean 已改变 action reward 和优化目标，不是无需条件的 state-only baseline，也不能把该均值直接命名为 popularity；两分支对照未识别原坍缩的完整因果比例。共同 history 人口、统计样本与冻结版本须跟随 reward 保存，分别验曝光、HR/NDCG 和真实用户目标，分散本身不等公平或准确性保持。全 catalog 预评分、统计与训练都计费，有限两数据集/小模型仍有准确性反退；Q、域或净效用失配时，保原 reward、较保守更新与独立评价，不由 residual 名称批准通用无偏降噪或稳定个性化。
<!-- source-family:SF-2026-ARXIV-2611-07588 -->

信用噪声还可能来自同一动作的不同文字实现，而不只是终奖离当前决策很远：固定文本policy与参数无关parser，若奖励及优势只依赖解析后的动作，字符串score可拆成动作边缘score与条件均值为零的表述score，边缘化后者保期望更新并去掉相应方差。[受限决策平面分析](https://arxiv.org/html/2611.02455v1#S2)据此把动作概率与理由/格式分责，但直接训练单次menu读出已经换了策略参数化，不能继承同policy恒等式，也不自动等价token平均、裁剪后的PPO。理由若进入后续状态，这个独立性条件也会失效；移除表述噪声更不能解决哪些动作应得奖的temporal credit。菜单/状态编译、标签偏置校准和完整rollout/优化均付费，须用相同信息与预算分别回归真实任务；菜单缺支持或质量失配时保原文本policy与可信advantage，不由无格式错误或少生成token批准推理能力和动作安全。
<!-- source-family:SF-2026-ARXIV-2611-02455 -->

上式的score-function路径不要求沿动作坐标取得Q的梯度，因而仍适合离散token；连续控制若同时具有可微动作密度、可用的Q动作梯度及合法的支持/边界条件，还可先在动作空间提出概率质量的输运方向，再局部投影回参数化策略。[WPO的受限分支](https://arxiv.org/html/2505.00663v1)由此将“怎样移动动作分布”与“当前策略族怎样实现这次移动”分开，但理论Fisher逆投影不等于实践中对Gaussian均值/尺度梯度按variance重标的启发式，后者没有计算完整网络Fisher。另加旧策略到当前策略的KL只能缓解、不能保证阻止variance坍缩；replay中的旧state与当前重新抽取的action也有不同分布身份，不能合称无偏on-policy轨迹。此接口依赖critic梯度质量，有限步、神经近似和更高局部Q不认证真实return单调；密度/边界不适用、方差或质量失配时，保留原score-function、已验SAC/MPO路径及独立rollout评价。critic、混合导数、多action采样、投影近似、KL、环境交互与调参全部付费，受限控制对照不授离散LLM更新、全局保证或完整训练加速。<!-- source-family:SF-2025-ARXIV-2505-00663 -->

### 两个动作分布合成后，用哪个概率训练？

若“放行”的概率受两个分支共同决定，只记主分支的 0.50，未必记到了真正采样的概率。先确定两个分支各读了什么，再看它们在归一化之前怎样组合。

若想调节同一个 actor 对状态信息的依赖，可以增加一条不读状态的 null 分支。以下 `gamma` 是引导强度，与回报折扣无关。将策略定义为归一化的乘幂积：`pi_hat(a|s) ∝ pi_null(a)^(1-gamma) * pi_cond(a|s)^gamma`。它不是两个动作概率的线性混合，也不是新增真实行为先验；离散softmax可混合logits，共享covariance的Gaussian可混合均值，其他支持或协方差须另验可归一。`gamma=1`只取这份产物的conditional分支，不还原另训的vanilla PPO；训练与部署的gamma都属于策略身份，改变部署值会改变动作和后续访问状态，而非只优化原分布的执行速度。

只保留“放行”和“拒绝”两个动作。设条件分支给 `[0.5,0.5]`，null 分支给 `[0.2,0.8]`。取 `gamma=2`，两个未归一权重是 `0.5²/0.2=1.25` 和 `0.5²/0.8=0.3125`，所以“放行”实际占 `1.25/(1.25+0.3125)=0.8`。若新旧两版都用这套分支和系数，更新起点的比率应是 `0.8/0.8=1`；只把分母错记为 0.5，起点就会报出 1.6，误把正优势项截平。

[受限的policy guidance分支](https://arxiv.org/html/2510.02148v1#S4)还暴露了归一化与advantage的交接：对参数求导会多出 `−grad log Z(s)`，其中 Z 是刚才两项权重之和。在给定状态的未裁剪策略梯度期望里，这一项乘的是引导策略下优势的条件均值。同一策略的真实优势满足 `E[Q−V|s]=0`，所以能消掉它；只要估计量也满足该条件，就不要求每个动作的估值都精确。近似critic、GAE名称或全batch中心化不认证该条件；PPO实现仍应使用完整归一策略的old/current概率、ratio与entropy，不能把理想消项当作手工漏掉normalizer的许可。双分支训练可给部署留下旋钮，却增加全部rollout/update、critic、探索和gamma校准费用；离散与连续局部结果均有更大guidance反退，等环境步数不等总compute，模型/种子与回归预算亦须绑定。支持、critic或实际return不合时，保留原actor/已验PPO、较弱guidance与独立rollout验收，不由CFG类比或单次最优gamma批准普遍稳定、无成本控制或物理安全。

<!-- source-family:SF-2025-ARXIV-2510-02148 -->

条件分布的另一条分支让辅助head也读取state，并从rollout的相对优势学习一份动作偏好，再与main policy的密度作加权乘积后归一化，而不是混合两次采到的动作。[一项受限PrefPoE研究](https://arxiv.org/html/2511.08241v1)采用这种双head接口；对正定Gaussian，合并后的precision是main precision加上带权pref precision，均值也随两者共同改变。离散分布要在共同支持上重新归一，不能照搬Gaussian的方差结论；采样使用的fused law、旧/当前完整density与实际接受更新的参数路径须各自明确，不由共享backbone或PPO名称补齐ratio和stop-gradient。

更窄的动作分布不是完整trust region：辅助均值足够远时，Gaussian乘积的方差虽小于main，合并分布对main的KL仍能任意大；pref的权重也使其自身方差比较需要带上系数。固定rollout的带符号advantage加权log-likelihood目标，与在待求分布下最大化advantage再加熵，是两份不同优化问题，不能用后一份Boltzmann解批准前一份收敛。全部rollout、两head/critic、归一与KL、调参和独立return/旧能力回归均付费；有限模拟收益不保证更低绝对训练方差或通用稳定。支持、目标或净质量不合时，保原actor/已验PPO、可核行为密度和独立KL监测，不由低方差、较低变异系数或soft-trust名称批准单调回报与行动安全。

<!-- source-family:SF-2025-ARXIV-2511-08241 -->

### 最优动作的分数升高，它会更常被采到吗？

随机更新还会改变动作之间的竞争顺序，而不只增加同一梯度估计的方差。在一个受限的 Gaussian bandit 连续模型中，令 `pi_a` 为动作概率，`gap_a` 为最优动作与动作 a 的平均 reward 差，`R` 为当前策略相对最优动作的即时期望 regret。最优动作与竞争动作的 logit 差，其漂移为 `eta * [pi_a * gap_a + (pi_best - pi_a) * R]`，其中 eta 是恒定学习率。两动作且存在唯一最优动作时，括号化为正值 `2 * pi_best * pi_a * gap_a`；多动作且最优动作概率已被噪声压低时，第二项却可能使相对漂移变负。提高最优动作自身的期望 logit，因而不等于及时恢复它相对于强竞争者的采样概率；探索预算与有限训练时域必须一起看，不能从渐近学习能力反推当前预算内一定脱离错误竞争状态。<!-- source-family:SF-2026-ARXIV-2603-10219 -->

这条边界由[连续模型与 logit 差推导](https://arxiv.org/html/2603.10219v1#S3)支持：固定 Gaussian reward、tabular softmax、无 clipping、恒定学习率及指定初始化。作者去掉 action-sampling 随机性，并未证明其扩散近似给离散训练同样的 regret 保证；特殊多臂下界也不能移作通用 PPO 或 LLM 学习率公式。已知 gap、动作概率和噪声资格不可信时，应保留普通 rollout/critic 与较保守更新，独立监测采样概率和实际行为，不把理论步长当发布许可；更小步长延长所需更新时域，重新采样与诊断同样付费，本文没有验证真实训练总成本或 SLO。下面的 baseline 解决估计与归因问题，不凭自身消除上述竞争效应。

## 优势估计的分辨率、成本与成立条件

### Baseline Granularity 是 Rollout Cost 与 Attribution Fidelity 的交换

Token-prefix Critic 为每个 state 估值，能支持 temporal attribution，却增加 Critic forward/backward、state
storage 和训练不稳定性；GRPO 用同 prompt 多次 rollout 的 empirical baseline 换掉 learned Critic，却付出 group
rollout。中间分支可只学习 prompt solvability scalar，再把 `outcome - V(prompt)` 广播到整条 response，同时仍
使用 token ratio/clipping：

```text
prompt-only Critic + policy revision
→ one/few outcome rollouts
→ sequence-level advantage
→ token-ratio PPO update
```

相对每题采一组，它可少做 rollout，代价是校准和刷新 Critic，并没有识别哪个 reasoning step 导致成功。Prompt 分布、
policy 变化或 stochastic environment 会让 scalar baseline 过期。短 horizon 需要 step credit 时 token Critic 仍合理；
group rollout 便宜且同 prompt variance 可测时 GRPO 仍合理。SPPO 的证据仅覆盖其 math/control contract，不是
长时程 Agent 的通用方案。

订单例里，若只在题面估一次 0.2，再拿终奖减它，两步都会收到 0.8。按前缀分别减去 0.2 和 0.4，则是 0.8 和 0.6。两种估计都只用了一条真实回答，省掉的是第二个估值位置，不是生成第二步的费用。要验证 0.4 是否比 0.2 更适合“已放行”这个前缀，需要按同一策略从这里另采续写，不能凭这一次成功判定。

#### 估值器从哪里取证，什么时候可以用？

从group baseline切向单rollout异步更新时，冷critic也需要自己的就绪边界，而不只初始化一个value head。可以先让actor用同题group-relative advantage，同时以这些outcome训练critic；待独立记录的残差校准与排序指标持续达标，再一次切换到singleton GAE。[受限bootstrap分支](https://arxiv.org/html/2610.40726v1#S3)还让已prefetch的group任务完成后丢弃剩余组数据，避免同一更新混入两套estimator；“critic已训练”与“当前policy下已可消费”不是同一事实。

中心化return、mask、terminal ranking和切换阈值共同定义此分支；去residual消融同时去掉mask/ranking，不能独归中心化。有限Qwen数学训练的墙钟改善依赖actor/rollout配额与轨迹长度，同trajectory数不等同prompt/token或总预算；真实clip/mask与冷启动也不继承理想on-policy定理。Bootstrap rollout、critic/actor训练、在途任务和校准全费须保留；切换后失准或净收益不足时，保留已验收group baseline或独立critic，并重做outcome回归，不用group-free名称签发稳定与免费异步。
<!-- source-family:SF-2026-ARXIV-2610-40726 -->

不另训练policy规模的critic，还可以用actor已有hidden state与entropy训练轻量value probe，但“来自模型自己”不能取消baseline的独立性条件。每题采两条独立rollout，让一条的baseline读取另一条的features；先用历史冻结probe形成stop-gradient advantage并更新actor，再以当前交叉reward训练probe和维护短buffer，才避免用当前受更新rollout的reward反向泄漏入它自己的baseline。[POISE的有限RLVR对照](https://arxiv.org/html/2605.07579v1)支持这个producer接口，不把raw score-function条件无偏扩大为clipped PPO、多inner epoch或token长度平均的完整保证。Probe预测误差、advantage方差和gradnorm也不是同一个降噪量，promptbatch/rollout数/训练步数齐变时不能只归probe。Hooks、buffer、probe与完整actor采样/训练均付费；policy漂移、独立性或校准失准时保留独立scalar/token critic、可信group baseline与真实rollout验收，不由较少sample或较低gradnorm签发稳定、无偏或通用credit。<!-- source-family:SF-2026-ARXIV-2605-07579 -->

不训练value网络的另一条分支，是把同题已采prefix及终局return存成估值池：按末层表示压缩后的近邻距离聚合returns，或只以prefix出现过的数字集合定义抽象state，再将所得baseline交给原更新。[受限Hista/Numca对照](https://arxiv.org/html/2605.29782v1#S5)改变的是baseline producer，没有新增真实续写，表示或数字接近不证明同一Markov state、正确步骤或相同continuation value；逆距离更不是same-reward概率，零距离还需显式规则。估值pool、policy版本、query及reference续写的重用/排除必须分别记录，本轨迹reward若进入自身baseline，detach不消除统计依赖；论文未闭这些隔离口径，不授无偏、bias必降或SVEB的MC均值即真值。部分算法/模型平均分反退，hidden提取、pool查询、阈值与全部rollout都付费，少value参数不证明端到端省费。抽象state失配、池权限或actor outcome不合时，保留独立critic/交叉rollout probe、可信group baseline与新续写校准，不由更低估值误差自行批准更可靠credit。<!-- source-family:SF-2026-ARXIV-2605-29782 -->

传统 scalar value head 在一次 forward 中直接估计 prefix return，延迟和训练路径简单；若它在受限长推理状态上持续失准，还可以保留语言建模 head，让 critic 先生成一段分析，再把解析出的 0～10 整数分除以 10 作为 value。这里新增的是估值计算路径，而不是给 actor 增加部署时推理；value 仍应表示沿当前 continuation policy 的预期 outcome，而非这段分析是否正确。显式条件可以附上 actor 的模型规模和近期训练成功率，再用当前 actor 的 sampled outcomes 更新 critic；能力 hint 不能代替 policy revision、真实目标和独立校准。一个具体流程以合成分析做格式冷启动、冻结 actor 时用 outcome 的平方误差奖励训练 critic，之后交替更新 actor 与 critic；按启发式分段的估值可广播至段内 token，但必须绑定实际读取的 prefix、广播到哪些 token states 与 return 定义，广播本身不证明逐 token 对齐、无偏 advantage 或因果 credit。<!-- source-family:SF-2026-ARXIV-2604-10701 -->

这条分支以 critic 自回归生成、冷启动监督和额外训练换取更强的受限估值能力，并新增 score 解析失败、policy hint 过时与分析迎合监督等风险。[GenAC 的支持范围](https://arxiv.org/html/2604.10701v1#S5)是 Qwen3 数学训练、Monte Carlo continuation 估值和所列校准/排序对照；生成分析不证明解释忠实，较少 actor samples 也不代表总算力更少。其 FLOPs 是带分段长度和 prefix 复用假设的估算，且六个任务并非全部改善，不能签发通用 critic 更优或 wall-clock 加速。预算不合算、policy 改变后失准或解析不稳定时，保留一次 forward 的 scalar critic、真实 rollout 估值或 group baseline，并独立验收 actor outcome。<!-- source-family:SF-2026-ARXIV-2604-10701 -->

#### 估值器意见不一时，改奖励还是改训练位置？

假设两个头对同一前缀的预测是 0.1 和 0.7，另一对则都报 0.4。若后续只用均值，两种情况的 TD 残差完全相同。若想让这份分歧影响本次策略更新，可以把它另送进奖励或损失掩码；此时还得检查，究竟是哪一项损失在用它。

估值的均值与探索信号还可以分账：让共享 backbone 的多个 value heads 各自读取无放回子样本，均值继续进入 GAE，而 head 间标准差只作为额外探索 bonus；另一条互补信号是 actor 对已生成回答的负平均 logprob，按原 reward 幅度封顶并随训练退火。这改变了探索信号的 producer，不让“模型自己不确定”自动成为正确性、真实访问次数或校准概率。[CDE 的有限数学训练对照](https://arxiv.org/html/2509.09675v1#S4)只支持所测策略与 bonus 配方，部分任务和 head 数仍反退；负 reward 或 advantage 不被 bonus 反号还需实际 weight/cap 条件，线性 MDP 的渐近子样本结论也不认证有限神经 critic 的 posterior 或伪计数真值。多 head、子样本更新、logprob、退火选择与全部 rollout/训练均付费，同训练步数不等同总预算；分歧失准、质量或净费用不合时，保留原 scalar critic、固定 bonus 或可信 group baseline，以独立 outcome 验收，不由更高 novelty 或分歧自行批准稳定收敛。

<!-- source-family:SF-2025-ARXIV-2509-09675 -->

多个估值还可以用于选择哪些token接受哪份训练loss，而不直接加成探索reward：让独立的小critic在每个问题内各取等量、不重叠的回答，仍共同覆盖这批问题，再以平均value计算GAE，避免把问题差异和critic分工混在一起。一条[受限双mask分支](https://arxiv.org/html/2510.01656v1#S3)将低value-std一端的advantage置零，却只把高value-std一端排除在entropy bonus之外；两份mask控制不同loss，不是把两端都删掉或改变真实reward。分歧来自已训练估值器，同意可能是共享错误，高分歧也不证明状态没有决策价值，不能把它当校准概率或因果credit。每题多回答、critic更新顺序、聚合方式、两个分位mask及old-policy ratio都属于更新身份；同批critic拟合与mask还改变原更新，不能附赠无偏或稳定保证。有限Qwen3数学/8k长度对照仍有critic容量门槛，增加critic或扩大mask也非单调收益；小模型参数节省不代全费用，全部rollout、critic/actor训练、统计和阈值搜索均付费。共享偏差、代理失准或净预算不合时，保留原单critic/无mask PPO、可信group baseline及独立outcome回归。

<!-- source-family:SF-2025-ARXIV-2510-01656 -->

#### 旧数据怎样影响新估值？

同一个样本进入小批量的概率翻倍，入选后损失权重却减半，在固定分母和相同梯度下，期望贡献不变。若按批内保留的权重和再归一化，就连这个简单抵消也不能直接套用。以下先看抽样和支持范围，再看被选中的样本如何产生估值标签。

离线转在线时，同一条新经验的抽取优先级与估值更新强度也可以分开控制。先用离线动作训练行为克隆参照，再按当前state上的动作偏离，让新transition更容易进入replay batch，同时对它的TD或value误差降低权重；[一条受限连续控制分支](https://arxiv.org/html/2511.03695v1#S4)用这两个方向不同的量，尝试兼顾看见新行为和避免过强相信未覆盖估值。动作距离不是行为密度、校准不确定性或真实收益，多峰行为与新state上的参照外推都会使它失真；固定距离尺度也不等已实现随confidence自动放松。最终更新人口由抽样概率与loss权重共同决定，优先采到不代表获得更大梯度，没有换测度校正更不能称恢复了原on-policy目标。行为参照、动作单位/归一化、两个尺度、offline与online来源及replay生命周期应共同保存；本局部对照仍有任务退步，删去baseline的ensemble也改变了比较对象。额外BC与原离线训练、优先级维护、权重求值和全部在线交互/更新均付费，较早normalized return不是净训练加速。参照支持、估值或预算不合时，保普通混合replay、可信保守/直接critic与真实rollout验收，不由较小行为距离批准无偏、单调提升或真实部署安全。

<!-- source-family:SF-2025-ARXIV-2511-03695 -->

离线数据没有覆盖的动作怎样外推，还可能取决于函数族的归纳偏置，而不只由估值罚得多低决定。若已知一组真实任务对称变换，可用匹配的输入增强或输出一致性限制等价状态的整份动作估值；[受限无限宽分析](https://arxiv.org/html/2607.02288v1#S3)只在NTK、训练最优策略的状态支持、目标保持最优动作排序与正action-gap等条件下比较这种约束与悲观程度，不能推出有限网络或支持外状态的普遍可靠性。真实symmetry必须由任务支持，任意噪声、坐标旋转或conv名称不自动取得同一资格；不对称目标的反例也否定越悲观必越能泛化。应把数据support、state变换/固定action坐标、函数族、罚项与实际策略输出共同冻结，分开验训练拟合、未见等价人口和独立真实return；满足输出一致性不保证输出本来正确。增强/多前向、一致性训练和选参及闭环回归均计费；对称、support或净收益不合时，保原行为约束/已验保守估值、更多真实数据与独立rollout，不把理想核结论、较低Q或小环境提升转成LLM后训练与部署安全保证。
<!-- source-family:SF-2026-ARXIV-2607-02288 -->

#### 只需要一个均值，还是还要拟合回报分布？

在只需算一步 `r + gamma V` 时，标量回归最直接。若改从一个生成器里多次抽出估值再取均值，先问随机性代表什么。对同一输入，始终输出 0.5，和各半概率输出 0、1，均值完全相同；即便两者都拟合对了均值，也不能据此说后者还原了真实回报分布。

估值计算还可以从直接输出Q，改成在state/action条件下由噪声沿一维velocity多步积分得到Q样本：先用滞后的target flow在下一状态与策略动作上多噪声求均值，制造bootstrapped TD target，再以噪声到该target的随机插值监督中间velocity。[受限flow critic分支](https://arxiv.org/html/2509.06863v1)改变的是估值监督与计算分配，不是flow policy或已有真实Q分布；有限网络可能忽略噪声/时间条件而退化，目标尺度漂移与噪声支持不匹配也会破坏学习。若actor需要廉价可微Q，还可另训一步critic拟合flow估值均值，不能把这一consumer的低费继承成target制造也便宜或蒸馏无偏。target/策略版本、Q范围、噪声/时间编码、积分与蒸馏身份须共同绑定；更多积分步并非质量单调，局部forward匹配不等参数、搜索和训练总预算配平。多噪声×积分、TD与蒸馏更新、策略采样/交互及验证均计费，原式/算法时间口径未闭不拼运行配方；支持、target或蒸馏consumer失准、净预算不合适时，保留直接scalar/已有critic、真实rollout或可信group baseline，并以实际actor outcome独立验收。

<!-- source-family:SF-2025-ARXIV-2509-06863 -->

若critic要保留整份return分布，沿生成路径加密监督还须先修正Bellman对象，而不能把clean-return方程原样套给每个noisy state：折扣会同时缩小噪声方差。一条[受限Value Forcing分支](https://arxiv.org/html/2611.02160v1#S4)在Gaussian初噪声下，把当下reward乘生成时刻、把next-state同噪声级return乘折扣，再补独立Gaussian项，使纯噪声端保持原方差、干净端回到distributional Bellman；再对该路径微分，训练V/Q velocity相互提供中间目标。固定policy与相应矩条件下的分布算子收缩，不保证有限网络交替更新、expectile求解或PPO本身收敛。实际reward尺度、target版本、候选动作与多噪声积分仍共同决定结果；四个固定状态的heldout-return检验与有限offline任务只支持局部分布和策略收益，不能将较密监督等同全状态校准或把全部收益独归校正项。V/Q与BC训练、候选和return采样、积分与独立outcome回归均付费；noise family、支持或预算失配时保直接scalar critic、终点监督与真实rollout校准，不由分布更宽批准可靠credit、尾部安全或净省费。
<!-- source-family:SF-2026-ARXIV-2611-02160 -->

Bootstrapped critic的target也可以保留滞后副本，却有条件消费当前估计：对同一个next state/action，先取当前与lagged Q的较小值，再按原动作选择或策略期望构造target，并对整份target停止梯度。[MINTO的受限off-policy对照](https://arxiv.org/html/2510.02590v1)用这一选择抑制较高当前值的追涨，同时允许较低新估计进入监督；两个值来自同一学习器的不同时态，不是独立ensemble，取min也不认证较低者更真或已消除偏差。原lagged状态/更新周期仍存在，额外current next-state forward亦付费；IQN分支只在action选择上比较均值，随后仍由lagged分布提供quantile target，不能改述成逐quantile取min。非扩张算子与tabular条件收敛不传给任意神经critic、PPO/GAE或无限stale副本，较保守估值还可能伤探索或单任务return。应绑定current/target revision、lag/同步、动作与quantile消费者、stop-gradient及独立actor outcome；全部交互/replay、两路求值、训练与质量回归均计费，AUC或样本效率非墙钟净速。负偏、探索或成本失配时，保原target/MC监督、已验critic与可信group baseline，不由更新更“新”或估值更小自行批准稳定和正确credit。<!-- source-family:SF-2025-ARXIV-2510-02590 -->

#### 固定策略以后，估值为何仍然波动？

稳定估值还可以改变当前样本的更新方式，而不更换target producer：对average-reward估计与线性differential value的当前trace自项作局部implicit更新，闭式分母让有效步长随trace范数收缩，每步仍为线性复杂度。[受限TD分支](https://arxiv.org/html/2510.06149v1#S3)没有把旧bootstrap、下一value与全部两timescale同时隐式化，分母为正也不证明整个迭代收缩。固定policy、有限混合链、有界reward/线性feature与投影球条件不传给任意changing-policy SARSA、非线性critic或PPO；常步长理论仍保非零残差，原矩阵式/投影口径未齐不拼全recipe。全部feature/trace、norm与投影、独立轨迹/种子和policy评价均付费；尺度、mixing或实际估值不合时，保较小/衰减步长TD、可信表示与独立rollout校准，不由更大步长下较缓的loss增长批准任意超参、最优policy、tail安全或端到端净速。
<!-- source-family:SF-2025-ARXIV-2510-06149 -->

固定policy下的critic波动，还不能只用单步TD噪声方差描述：沿Markov链采样时，长期有效协方差包含各lag的相关项，正负相关可放大或抵消，而局部误差又由value更新的收缩矩阵传播。[受限线性TD扩散近似](https://arxiv.org/html/2606.18183v1#S3)以Poisson分解连接这两份对象，在有限不可约/非周期链、有界feature/reward、稳定矩阵和小步长等条件下，才可用相应SDE或固定点附近OU近似误差。有限时域的弱误差不是同路径等价，OU保留初始误差也不自动全程Gaussian；稳态Lyapunov协方差更不能替非平稳训练置信度签字。因子化构造可处理部分奇异协方差，不表示任意平方根默认Lipschitz或Γ已免费已知；常数中未显式写mixing也不使步长与相关性无关。Transition/Poisson与协方差估计、全部轨迹/模拟和critic校准均计费；policy改变、非线性或off-policy支持失配时，保真实return/较保守TD与独立rollout验证，不把这份固定critic解释迁成PPO actor、Adam或通用稳定训练recipe。<!-- source-family:SF-2026-ARXIV-2606-18183 -->

#### 跨任务能共用特征，还是只能借用先验？

多个client的策略面对不同transition时，共享critic表示不等于共享policy，更不等于把所有参数平均。一个[有条件的联学分支](https://arxiv.org/pdf/2605.14423v1)把value拆成跨client共同的特征子空间、本地线性head和本地actor：服务器只聚合子空间更新并重新正交化，本地head与actor保留各自身份。它还区分两份采样合同：critic读取原环境链，actor读取带初分布reset的伴随链，不能拿同一份任意replay替换二者。其分析要求已知有限特征、所有相关policy的value都精确落在共同低维子空间、统一探索/混合及跨client子空间覆盖；单时间尺度是步长保持固定比例，不是免除稳定条件。按轮数的主导收益还需随client数增加轨迹长度并控制高阶项，不认证固定总交互下的线性加速；非线性PPO迁移实验也不证明这些线性假设。两条采样链、可reset环境、通信/正交化、前期联学与迁移回归均付费。共享结构不成立、reset不可得或本地value失准时，保留独立critic/head与本地策略、真实rollout校准，不由共享维度较小批准异构任务间的行为保持。<!-- source-family:SF-2026-ARXIV-2605-14423 -->

跨任务复用估值时，还可共享线性Q参数的分布，而不是共享所有critic参数或只共享特征子空间：先在一批任务上探索并估计各自参数，再把估计噪声与任务间变异分开，扣除噪声、扩宽协方差后，为新任务的后验采样提供先验。[Prior-Aligned Meta-RL的受限分支](https://arxiv.org/html/2510.05446v1#S3)改变了探索的信息来源，却不让bootstrapped OLS自动无偏、扣噪后的矩阵自动半正定或Gaussian近似自动成为真实任务分布。原逐行特征外积的正最小特征值条件在维度大于一时不成立，且有界Q与非退化Gaussian的无界支持须区分；不能以累计特征可能满秩修补原条件，或把特例rate交给一般神经critic。全部前期任务交互、参数/噪声估计、协方差处理、先验搜索与新任务验证均付费，较少新任务探索不等较低总成本。共享分布、可识别性或实际return失配时，保独立任务估值、prior-independent探索与较保守先验，不由超过受限模拟oracle签发精确Bayes最优、无条件迁移或稳定训练。

<!-- source-family:SF-2025-ARXIV-2510-05446 -->

#### 一个环境步需要多少次估值？

长轨迹若每次环境动作都有可核的dense反馈，critic也不必复制actor的整套语言模型：可让小型视觉网络读取每turn观察，回归该策略下的discounted return，再把turn advantage交给生成该动作的policy更新。此处value时间单位是环境交互，不是文字token，也不让当前frame自动成为完整Markov state。[必要游戏对照](https://arxiv.org/html/2605.00347v1)支持所测CNN critic相对critic-free分支的稳定作用，不证明所有长任务都需critic或小网络总够用；只保正advantage及其人口归一又改变目标，不能附带原无偏/安全保证。真实rollout、critic与完整actor训练、teacher冷启动都计费，多任务逆轨迹长度采样也须与真正难度/保留质量分验。观察不足、value漂移、负样本过滤损害行为或总费用不合适时，保留原token/turn critic、可信group baseline、更多真实状态支持与独立controller，不由局部进度提升批准通用Agent或物理执行。<!-- source-family:SF-2026-ARXIV-2605-00347 -->

#### 同一昂贵状态的候选复用，不等于多条真实 Transition

当在线状态来自延迟高、不能可靠 fork 的 GUI 环境时，每次实际动作都让环境进入下一状态，直接收集同状态的多条后续轨迹很贵。一条条件分支先用真实执行轨迹训练 action-value critic，再在已观察状态上由当前策略独立抽取多个候选动作，只用 critic 估值而不执行；每个候选的优势减去其余候选 Q 值的均值。它以更多 action 采样和 Q forward 换取较少环境交互，也省去单独的 state-value baseline，却没有获得这些候选的真实 transition 或扩大已观察 state 的覆盖。过程奖励与真实终局结果形成 critic target，二者的身份和误差仍须分开，不能把未执行动作的预测值当作环境真值。<!-- source-family:SF-2026-ARXIV-2604-07277 -->

对固定 critic、同状态独立采样的普通 score-function 更新，leave-one-out baseline 不改变该 Q 代理的期望梯度；这不修正 critic 与真实 Q 的差异，也不消除 PPO clipping 的偏差。常数平移不变仅说明优势使用相对值，不足以证明完整梯度方差总会降低。[受限 GUI 对照](https://arxiv.org/html/2604.07277v1#S3)支持候选复用接口，收益仍受 critic 预训练、过程监督与部署外状态漂移限制；新增模型训练、采样、估值和 verifier 都计费，同在线 RL 时间预算不证明全部预处理费用已匹配。critic 失准、过程标签不可核或总预算不合算时，保留真实执行的 PPO；环境多 rollout 便宜时，也可保留不训练 critic 的 group baseline，而非让预测候选自签优化收益。<!-- source-family:SF-2026-ARXIV-2604-07277 -->

### 时间单位、终止边界与代理目标

部分可观测环境里，优势也可以直接由history条件的return分解来估计，而不把当前observation当完整state：令action advantage在当前policy下均值为零，再为给定history/action后的reward与next-observation随机性保留条件均值为零的校正项，训练多步return与两项相容。[受限DAE分支](https://arxiv.org/html/2606.20411v1#S3)用少量离散latent预测下一embedding以近似未知转移条件矩，而非重建全部pixels；它仅在behavior覆盖目标history等条件下拥有对应唯一性，有限LSTM并不自动等完整history，模型误差仍会使零均值近似失准。Dynamics/reward等额外heads、replay/burn-in与WTA防塌陷训练都付费，样本效率不等全部compute更少；现有Atari对照不证明LLM后训练或连续动作已受益。历史支持、模型或总预算不合时，保显式belief/较长历史、已校准GAE与真实transition，不用低latent熵签发状态充分性或无偏优势。<!-- source-family:SF-2026-ARXIV-2606-20411 -->

#### 是收集窗口结束，还是任务真的失败？

把两步订单刚好切在“放行”之后。若还会继续生成依据，手上只有第一步的 0 分和后继估值 0.4，截到这里的一步残差为 `0+0.4−0.2=0.2`。若规则改成此处直接判失败、终奖为 0，残差变成 `0+0−0.2=−0.2`。同一前缀，更新方向相反。所以必须先查停止原因，不能统一把窗口末位标作终点。

控制rollout费用还可以从重分配advantage，转为提前结束当前轨迹；但主动停止不是普通time-limit截断。一个条件分支把旧策略下已采token的mode-gap，经batch间冻结的统计归一与平滑后，同critic value驱动的阈值比较，超过阈值便进入失败吸收态、给失败reward且不bootstrap。PPO与GAE的公式可以不变，采样MDP、终点和优化目标却已经改变，模式gap也不识别真正错步。[受限数学训练对照](https://arxiv.org/html/2605.29860v1#S4)仍有任务反退，高置信错误会漏检、可恢复的高不确定prefix会被误杀；critic warm-up或平均reward更高都不证明没有这种偏差。应冻结sensor、阈值、policy/critic与终止reward的身份，另用完整续写人口测恢复损失；只mask停止点后梯度的诊断不等物理停止生成，也不能直接签端到端节费。额外critic、续写审计与阈值搜索均付费；目标改变不可接受、sensor失准或净费用不合时，保留完整rollout、原GAE与既有截断语义，不让更少训练tokens自行批准无损学习。<!-- source-family:SF-2026-ARXIV-2605-29860 -->

计算窗口结束时若轨迹仍会继续，策略和价值模型可以在不同时间收到更新。[T-PPO v1](https://arxiv.org/html/2506.15050v1#S3)让 actor 只消费本窗新生成且经过筛选的响应 token，截短残差和并近似边界的后继 value；靠近截断点的未完成 token 可因估计不稳而排除。Critic 等到轨迹结束后，再用完整响应的回报作为 Monte Carlo 目标。窗口当下尚未观测最终奖励，早先冻结的前缀也可能来自不同策略版本，因而要保留生成版本、两组训练 mask、结束原因及回报。边界 value 近似与跨版本状态都可能改变梯度，即使 critic 已取得完整响应的回报。现有吞吐与质量比较限于 Qwen2.5-32B 的定长窗口数学实验，实际要把续写、估值和最终质量一起验收。条件不合时保留完整同步 rollout 与原 GAE。<!-- source-family:SF-2025-ARXIV-2506-15050 -->

#### 哪些边界要衰减，哪些边界要换估值器？

同样隔了十个 token，可能只是补完一句固定格式，也可能已经换了子任务。若仍是同一种状态价值，可以改残差跨过每个位置时的权重；若边界两侧由不同决策接手，就得先问下一项价值具体估的是什么。

先看前一种。仍用订单的任务奖励 `[0,1]`，把“放行”后的估值暂写成 `v`。若第二个残差传回第一步的系数为 `c`，首步优势便是 `(v−0.2)+c(1−v)=c−0.2+(1−c)v`。段内取 `c=1`，中间估值整个抵消；若这里恰是边界，取 `c=0.5`，则保留一半中间估值。边界划在哪里，决定的是**信任哪些中间估值**，不是哪些 token 才能训练。

固定token时间的GAE无需额外边界判定，适合状态变化较均匀的轨迹；若希望减少段内反复引入intermediate value的影响，还可在rollout已采token的旧策略概率低于阈值时划界，让段内trace系数为1、跨界才用λ。在[SAE的受限定义](https://arxiv.org/html/2601.07320v1#S3)中γ=1、只有terminal binary outcome并明确终点value约定，仍递推每个token的`A_t=delta_t+lambda_t A_(t+1)`、保留一个flat critic，不是仅边界token接收更新，也不同于连续熵时间或下面换两value head的subgoal分支。采样token低概率只提供控制sensor，不证明真实语义转折或因果credit；阈值、rollout/checkpoint、return与critic状态须共同绑定，不能直接迁移到一般γ/KL shaping。uniform等长分段的误差上界不授动态边界实际bias或方差更低，端点各32次续写所得value差广播全段也只是构造的近似reference，不是真实逐token advantage。所测数学切片并非处处胜出，GRPO对照更新步数也不同；阈值校准、policy/critic与额外reference rollouts均付费，不能以相关性或较少衰减签发净收益。边界不稳、critic失准或总费不合算时，保留固定token GAE、普通PPO与独立outcome验收。<!-- source-family:SF-2026-ARXIV-2601-07320 -->

GAE 把每个 token 当作同样长的一步，在中间状态信息量近似均匀时最简单；长推理中大量低不确定性 token 也会消耗折扣跨度，使末端奖励难回传到早期分叉。一个实验性分支以冻结旧策略的下一 token 熵作为局部“信息时间”代理，让折扣与 trace decay 按累计代理量而非裸 token 数推进，再按同一代理量调节 clipping；token state/action 没有消失，改变的是 credit horizon 与允许更新幅度。熵高不等于语义重要、真实因果贡献或正确答案，且代理随策略迭代需重算；这换取较少无效衰减，也增加全词表熵计算、归一化和更新稳定性负担。无法验证代理与任务关键转折相关、或固定时间 PPO 已稳定时，应保留普通 GAE 与固定 clip。现有分析依赖论文的信息密度/策略散度假设，实证只覆盖所测 Qwen3 数学 RLVR，不能外推任意长链、工具环境或在线对齐。<!-- semantic-body-binding:SF-2026-ARXIV-2609-24380 -->

压缩历史还会让同一 task 的训练轨迹拆成 execution 与 summary 片段：若 summary 也由可训练 policy 产生，它应与后续动作共同接受任务终奖，而不是只在部署时外接摘要器。[CompactionRL 的受限方法](https://arxiv.org/html/2607.05378v1#S4)按所有可训练 token 归一 PPO loss，不再让每个 segment 的整项平均等权；这不意味着所有 rollout 等权，也不消除长轨迹的 token 权重。对局部 GAE 再乘后继训练 token 跨度的折扣，可以修正把终奖重复放在每段末端造成的虚短距离；它只恢复相应终奖项的距离，learned-critic 与多边界下仍是近似，不等完整轨迹 GAE 或真实因果信用。summary/critic、额外重prefill、全部 rollout 与原任务回归均计费；代码任务的收益不稳定迁移到禁压缩模式，摘要失真或净预算不合时，保留较完整历史、原 PPO/GAE 与不压缩执行，不让上下文变短自证状态充分。<!-- source-family:SF-2026-ARXIV-2607-05378 -->

工具轨迹若已经按 subgoal 分段，credit 的时间单位还可以显式绑定执行边界，而不只改变 token 折扣。一个条件分支在段内用 low-level value 估计执行 advantage，在段尾改为 bootstrap 到下一边界的 high-level value；high-level 用该段累计 reward 与持续时间折扣评价 subgoal，switch 则比较继续旧 subgoal 与重新选择的 value。一个 actor 可以顺序输出 KEEP/SWITCH、subgoal 和 action，一个 critic backbone 也可以带两种 value head；这不是只把 Plan–Execute prompt 拆成两模型。[HiPER 的有限对照](https://arxiv.org/html/2602.16165v1#S4)支持 boundary-aware advantage 这条接口，但所证方差对象是同策略、exact value/Monte Carlo条件下的低层 advantage，不是完整 score-weighted gradient 的普遍方差下降；实际 λ 小于1与 learned critic仍有偏差。critic训练/显存、分段状态与switch正则都有成本，KEEP penalty也显著影响收益，较少optimizer steps不等端到端wallclock加速。subgoal边界不稳定、critic失准或额外状态不合算时，保留 flat GAE、普通 PPO 或无需critic的group baseline，不让显式层级自身充当正确 credit 的证明。<!-- source-family:SF-2026-ARXIV-2602-16165 -->

执行边界还可来自工具接口本身，而非另学subgoal切换：invoke先产生代码并取得raw stdout，assimilate读取它后生成紧凑extraction，随后用extraction替换原工具返回，commit才提交答案。这里critic消费的边界有两种身份：转瞬的raw-observation state与替换后的persistent-context state。在γ=1、只有terminal binary outcome的限定下，可用相邻边界value差给前两类segment分账，末段用R−V，并把每段scalar广播给其模型生成tokens。[CARL的受限设计](https://arxiv.org/html/2605.27788v1#S3)因此可让同次工具调用的查询与提取获得相反符号；这些差额求和可望远镜化，却不证明按段长度归一并clip后的参数梯度等价原trajectory PPO，也不证明critic找到了真实因果credit。

这条路径把成本移到边界定义、context替换和critic校准。终局标签的MC训练与forced-tool/no-tool warm-up仍须付费；“五次no-tool均失败”只是参考策略有限采样下的competence proxy，不是缺知识的事实。Qwen2.5-3B/7B检索/计算对照在匹配warm-up后支持受限分段收益，差critic、段内混合质量及BM25返回无关证据仍限制结果。工具返回替换还要求可重放的history与相应KV重算，不能因target只含模型tokens就授任意engine透明兼容；partial re-prefill、每段round-trip及warm-up均入总费。状态、critic或净收益不稳时，保留raw返回、flat token GAE/PPO或原group baseline，不让更细边界自证信用准确。<!-- source-family:SF-2026-ARXIV-2605-27788 -->

若环境只在完整动作提交后转移，估值和策略更新可以用不同的时间单位：[VL-DAC v1 的式 3–6](https://arxiv.org/html/2508.04280v1)在每个真实环境步估一次 value、用步级 GAE 得到一个优势，供该环境步生成序列中的 token（包括后续解析前的模型输出，而不只环境消费的动作片段）共用；每个 token 仍用自己的新旧条件概率比率做 PPO clipping，再对该环境步完整生成序列的 token loss 取均值。这不是对整动作的联合概率比率做 clipping，也没有逐 token 的环境反馈。Actor 与独立 value head 共用视觉语言主干的特征，但 value loss 不向主干反传，actor 仍可更新主干。作者对照限于所测模拟器及 warm-up、KL 等稳定化设置，须计入全部交互、训练和独立任务回归。状态或估值不稳、质量或预算不合时，保留已验证的步级基线；拆分时间单位不保证无偏归因或普遍稳定。<!-- source-family:SF-2025-ARXIV-2508-04280 -->

#### 如果没有可直接回归的回报，还能比较什么？

Advantage 也可以从同批轨迹的目标可达性代理产生，而不先回归手工 reward 的 return：用当前轨迹的未来 observation 做 hindsight positive、其他轨迹做 negative，训练 state-action 与 goal encoder，再把所选 action 的负距离分数减去当前 policy 下 action 分数的均值，送入普通 PPO clipping。[CPPO 的有限对照](https://arxiv.org/html/2605.13554v1)支持这条 contrastive producer 分支，但它仍训练 Q-like proxy，不是 critic-free；负距离也不自动成为校准的 occupancy probability。离散 action 可全枚举均值，连续 action 要 Monte Carlo，所测连续任务反而落后；不能把差额唯一归因采样方差，更不由 clipping 得到硬 trust-region 或单调改进。Goal 与 hindsight 规则仍含人工设计，免 reward 不等免目标与 shaping 先验；更新顺序和 negative-set 身份未闭时不拼完整执行 recipe。Encoder、动作采样、rollout、调参及重复评估均计费，匹配环境步数不等全生命周期预算相同；目标不稳、代理失准或连续均值代价不合时，保留已验 reward、learned value 与 GAE，不让目标可达性分数替真实 outcome 和稳定 policy update 签字。<!-- source-family:SF-2026-ARXIV-2605-13554 -->

### 从可信估值到探索与过程信用

估值误差需要控制，也不意味着所有 critic 都只应忠实拟合当前策略的 return。面对昂贵的未知环境交互，另一条探索分支共同选择 Q 与 policy：提高起始状态的预测价值，同时惩罚它们对已有转移的 Bellman 不一致；辅助回归项把数据可解释的误差与候选 Q 的额外误差分开。这是有意偏向高价值、又受观测约束的探索目标，不是普通 PPO baseline 自行变乐观。[VAC 的条件理论](https://arxiv.org/html/2506.22401v1)依赖函数类可实现性、Bellman 闭合与受控复杂度等假设，联合优化的 regret 界不自动属于实际神经网络的交替梯度步骤，更不等降低总训练时间。历史转移、辅助 critic、策略期望与探索均付费；函数支持、优化或真实 outcome 不合时，保留原 value 回归、已验探索和独立 rollout，不由一个更高的预测值签发策略进步。<!-- source-family:SF-2025-ARXIV-2506-22401 -->

任务奖励稀疏而轨迹反复返回相同反馈时，也可给探索一个较窄的负向信号：在episode内保存已见observation的字符串集合，只惩罚重复，不给新字符串额外正奖，再交普通PPO消费。[受限文本环境分支](https://arxiv.org/html/2610.25957v1#S3)由此减少重复失败；若所有非法动作返回同一反馈且不改状态，首错以后不同非法动作也会触发惩罚。但字面新旧不是完整环境状态或任务进展，合法回访、部分可观测别名和随机反馈都可能改变其意义；固定episode长度下少重复才等于覆盖更多唯一observation，也不等于最大化访问熵或完成任务。单seed同设置消融支持所测shaping差额，不把引用旧榜单当匹配因果；不同环境的invalid统计也须分开。集合、全部交互、惩罚调参、训练和独立outcome回归均付费，较强惩罚还可使训练不稳；重复是必要检查、反馈不具稳定身份或质量不合时，保留原任务reward/GAE、较弱shaping与显式动作合法性检查，不把避免相同文本当学会了真实动力学。<!-- source-family:SF-2026-ARXIV-2610-25957 -->

### Final-only Reward 到 Temporally Coherent Prefix Value

只在 response 末尾训练 reward score，与 pairwise preference 数据最匹配，也避免为中间 token 虚构标签；但若把这个 head 的每个 prefix 输出用于 credit 或 process monitoring，未受约束的中间值往往只是噪声。

<!-- semantic-body-binding:SF-2026-ARXIV-2604-22981:start -->
一个条件分支把 prefix score 解释为“给定当前前缀、沿当前 continuation policy 继续生成时，最终 reward-model score proxy 的条件期望”，在 Bradley–Terry final-preference loss 之外加入 Monte Carlo 与 temporal-difference coherence regularizer。

以“可以放行”为前缀，假设接下来有两条续写路径，概率分别为 0.8、0.2，进入两条路径以后预计的终局分数分别为 1 和 −1。没有中间奖励、不折扣时，前缀的目标值便是 `0.8×1+0.2×(−1)=0.6`。蒙特卡洛方法从这个前缀出发，实际写完并平均末端分数；时序差分则用下一步的估值约束当前估值，省去等到结尾的需要，也会传递下一步的估值误差。若只把续写概率换成各半，目标就降到 0，哪怕前面“可以放行”四个字没变。故而中间分数不是这四个字固有的对错标签。

Reward model 拥有独立的 prefix-value state，policy 仍只通过明确的 advantage/reward construction 消费它；coherence 提供更密的 critic signal，却不等于 ground-truth reward、逐步过程正确性或因果 credit，并会随 continuation policy 和 response distribution 改变。Regularizer 错配、off-policy drift 或中间分数未经校准时，应回退 final-only reward 与独立 process verifier。作者在 preference、ProcessBench 与 PPO 设置中的结果支持该建模分支，不证明 token score 是通用 truth signal。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-22981:end -->

这个条件期望还允许一种复用，但必须先核reward究竟是什么。若只有终局二元正确性奖励`R=c`、没有中间shaping且`gamma=1`，沿固定policy继续生成的value，就是在该grader与数据分布下最终被判对的条件概率；在同一prefix、数据与函数类上，平方损失的confidence估计和critic回归甚至是同一目标。这不把任意value都变成事实置信度：KL、长度或格式项若混入return，估的就是合成奖励；只放进actor loss的KL则不改变这条target身份。训练时读取reference的特权critic还需另核部署可见输入，不能把不可得的信息悄悄带入推理。

[受限critic复用对照](https://arxiv.org/html/2610.31820v1#S4)保留actor不变，只读取配对的critic来评分候选；省掉的是专门微调actor表达信心的阶段，不是critic训练、驻留与forward费用。最优条件概率的校准性质不保证有限拟合已达到它，policy/decoding改变、训练滞后和域移仍需独立检查；把回归输出clip到`[0,1]`只修范围，不修校准。GRPO没有现成critic，后拟合value是另一个成本分支；八候选selection也应支付八次生成与评分。若要按prefix早停，还须以完整续写对照验证可恢复损失和实际节费，不能由事后相对长度处的ranking直接批准在线停止。配对输入或目标失配、校准不足或净收益不合时，保留原policy、独立校准器/可信verifier和完整生成，不让value高分自行取得答案真值或授权。
<!-- source-family:SF-2026-ARXIV-2610-31820 -->

二元正确性reward的概率解释不能直接移到连续误差任务；若下游要按预测误差筛选回答，可以改变critic所拟合的终局目标，而不是把任意value直接改名为confidence。令定量预测的绝对误差为ξ，terminal reward取−ξ或α exp(−ξ²/(2σ²))，再用相应return训练PPO critic；在γ=λ=1且估值准确的理想条件下，前者读取的是负条件期望误差，后者是误差经有界核变换后的条件期望。两者都不是P(|error|≤δ)，核变换也不保证保持期望误差的排序；有界训练目标不约束有限神经critic的所有输出，除以α更不消除训练尺度的影响。[受限定量预测对照](https://arxiv.org/html/2607.12687v1#S4)因此只支持一种双用途producer：同一critic服务advantage与部署时误差排序，而非通用校准概率。消费时必须绑定actor/critic revision、任务误差单位与σ、实际prefix/读出及其校准人口，不能从较低AUSE的排序指标授予绝对可信度；作者未闭完整读出细节，部分MAE也不优于SFT。额外critic推理、训练与验证选模都计费，任务或policy改变后失准、质量/净费不合时保留独立误差估计器、可信验证集或不输出confidence，不让更方便的value读数自行批准答案。<!-- source-family:SF-2026-ARXIV-2607-12687 -->

#### 估值不准，还是这批只看到了某个阶段？

同步rollout还可能在每批集中同一种episode相位：当收集窗口远短于horizon，大量环境同时reset会让critic短期只见相近阶段；可在启动时作不同长度pre-advance，再按组错峰允许reset。[受限staggered分支](https://arxiv.org/html/2511.21011v1#S3)仍是同步on-policy收集，不是异步learner或自动off-policy校正。相位更均匀不等当前policy的折扣占用测度，旧随机policy的暖启与terminal/truncation等待、mask和bootstrap亦必须明确。环境/行为版本、K/H、分组/reset gate、pre-advance与更新次数和每样本复用应共同记录，分别验批人口、value误差及真实policy；PCA或对GAE target的MSE不是独立trueV。暖启、等待/reset、全部模拟/更新与独立任务回归都付费；短K不收敛、reset过细或任务收益不合时保自然/原reset、较长rollout与普通GAE，不由更多并行环境或phase混合批准无偏梯度和普遍墙钟收益。<!-- source-family:SF-2025-ARXIV-2511-21011 -->

### Critic 稳定性是一个联合合同

Critic的输出范围固定，还不意味着它读取的状态已经稳定。当策略会不断新增候选特征时，actor可以对变长候选集合做attention、按head→operation→tail的实际条件逐步选择，而central critic另以固定统计量和置换不变pooling读取整个候选池。[HAFT的受限特征生成分支](https://arxiv.org/html/2511.21934v1)展示了这两种接口的分工，不是已实现LLM工具策略或任意动态动作的通用优化器。固定向量只解决维数，不保证压缩state足以区分未来return，也不保证新特征无标签泄漏；同一旧策略概率仍须对应当时真实候选支持和选择顺序。应绑定pool构造、合法操作mask、state编码、actor更新顺序及critic目标，独立检验新增支持后的value与下游泛化，不把attention或共享critic当单调改善证明。全部feature生成/筛选、MI与反复下游训练、actor/critic和搜索都付费；未闭的MI梯度不补运行recipe，状态混淆或净收益不足时保固定特征池、简单统计/独立critic与原policy回归，不由较小critic输入批准无损状态压缩和全局最优。

<!-- source-family:SF-2025-ARXIV-2511-21934 -->

“Critic 不稳定”不能只归因于 value model 容量不足。Critic 输出什么范围、向什么 target 回归、怎样进入
advantage，以及不同长度 response 如何接收 terminal reward，会共同决定 policy update。一个典型失败链是：

```text
bounded outcome reward
→ unbounded value head produces impossible estimates
→ bootstrapped target recycles critic error
→ batch normalization rescales a nearly-zero advantage back to unit scale
→ fixed lambda weakens terminal evidence for long responses
→ policy follows amplified estimation noise
```

对应修复分别位于不同控制层。若所回归 return 的已知范围是 `[R_min, R_max]`，value parameterization 可以把预测限制
在该范围；在单一终局奖励、`gamma=1` 且无其他 shaping 时，可以直接沿用 outcome reward 的范围。逐 token KL、其他中间奖励、折扣或 horizon 改变后，须按实际 target 重新确定界，不能直接套用终奖的范围。在前面的两步例子里，还可把 critic 首步的回归标签从 0.7 换回真实终奖 1，避免旧估值误差进入标签；actor 仍可用较短的 trace。

即使标签无误，对优势做批内中心化也会改变裁剪的方向。假设一批只有两个优势 `[0.001,0.003]`，按总体标准差归一且忽略稳定项，减去均值 0.002 再除以 0.001，得到 `[−1,+1]`。第一项不仅被放大，还从鼓励该动作变成了抑制。保留原尺度，能让接近最优时本已微弱的信号保持微弱。

最后看长度。`gamma=1` 时，最早一步收到终点残差的权重是 `lambda^(L−1)`，L 为回答长度。固定 `lambda=0.99`，L 从 101 变为 1001，这个权重就从约 0.366 降到 0.000043。一个长回答用的选择是 `lambda(L)=1−1/(αL)`，其中 α 为正常数；长序列上该权重趋近 `exp(−1/α)`。短回答若 `αL<1`，算出的 λ 已是负数，不宜照搬。另一种减轻估值负担的办法，是仅在训练时让 critic 读取参考答案或评分细则，actor 采样与部署仍看不到它们。

这些机制并不组成无条件默认 recipe。Monte Carlo target 降低 bootstrapping bias，却提高方差；bounded head
要求 return target 的范围有定义；privileged input 能加快 critic fitting，也可能更快 overfit 或让 reward 泄漏被误判为
policy 能力；length-adaptive weighting 仍依赖 outcome reward 和 horizon contract。训练系统至少应按 policy / critic
分别观测 loss、explained variance、value range violation、advantage RMS、response-length slice、update-to-weight
ratio 与 held-out reward，而不能只看训练 reward 上升。

这些因素的证据来自[同一研究的分步对照与扩展实验](https://arxiv.org/html/2608.23566v1#S3)，但各轮比较的对象不同。作者先在 1.5B 模型和 1,460 道可解数学题上把普通 PPO 换成按概率绝对变化设裁剪门槛的 DPPO，再逐项检查估值范围、标签、归一化、特权输入和长度；最后一项实验没用特权输入。过拟合是实在的反例：小数据上给 critic 答案能更快拟合，验证表现也更早回落。

换到 40.3K 数学题以及另用 DAPO-Math-17k 训练的两个 30B-A3B MoE 时，各组都用 DPPO。原 critic 基线也已有独立的回归标签和长度自适应，普通 BPCO 相对它改的是限制估值范围与去掉批内优势归一化。匹配总批量、对照每题 16 条的 Dr. GRPO 时，每题一条的 critic 方案在这组数学设置中可持平或超过组基线。不能把这些结果归给原版 PPO 裁剪，也不能推断换奖励、工具环境或模型规模后仍稳定。

MC prefix 概率还可以先改写为多续写 surrogate，再用于局部 credit：若同一 policy 从同一 prefix 独立继续 k 次，至少一次成功的概率为 `g_k(q)=1-(1-q)^k`。[一个受限 single-rollout 分支](https://arxiv.org/html/2606.25451v1#S3.SS3)用一条终局标签拟合 prefix 的 Pass@1，再以这类参数化输出的相邻差及 terminal residual 提出 token 更新；它没有实际为每个 prefix 采 k 条续写。高 q 处的压缩改变了 credit 目标，不保证原 return 的无偏 advantage；每 token 广播的 terminal 修正还可能主导信号。k 趋无穷只逐点区分当前采样支持中的零/非零成功，统一误差还需正的成功概率下界，不能由有限 k 或拟合 head 获得精确可达性。该实例 fresh-batch 单次更新时 ratio 为一、clipping 不活跃，也不继承多 epoch PPO 的控制结论。单 seed 数学结果及大 k 评价不保证小 k 或长程 Agent，更少 rollout 仍支付独立 critic、校准和全部生成；估值、目标或净预算不合时，保原 MC/GAE、可信 outcome 和已验 group baseline，不由稀疏 credit 自签正确步骤或稳定学习。

<!-- source-family:SF-2026-ARXIV-2606-25451 -->

Critic的更新还可能先受新head的梯度尺度支配，而不是先受value容量限制：新初始化的value head产生大梯度，若它与backbone共用一次global norm clipping，缩放系数也会压低主干更新。[受限长CoT actor-critic对照](https://arxiv.org/html/2610.35518v1#S3)把head初始化、轨迹覆盖及clip配方分别列为条件；提高阈值能改变早期clip比例，却不能由相近的末value loss推断整个policy训练等价。保留强弱策略与不同长度轨迹还会同时改变数据量，不能将收益唯一归于长轨迹覆盖。需要分别观察head/backbone梯度与actor结果，原单一global clip在尺度已协调时仍是简单基线。

同一个critic还可在rollout之前提出prompt选择，而不等每题生成完再丢掉容易或全错的组：将初始状态value转换的难度proxy与衰减的success/attempt历史组合，保留正的采样下限，再让实际答案reward完成更新。它增加难度估计、历史和训练人口状态，value高低不是真实可解性，所选best checkpoint也不是固定终局质量；critic额外训练费用须与省下的rollout一起核算。该数学任务分支不认证多轮工具轨迹或跨域稳定，完整初始化/critic训练、候选、更新和回归均付费；value校准、覆盖或净预算失配时，保留原prompt采样、group-relative baseline与可信outcome验收，不由少生成几组或较好value拟合自签能力提升。<!-- source-family:SF-2026-ARXIV-2610-35518 -->

即便 value range 与 target 构造正确，密集地在每个 token state 回归同一条 rollout 的 Monte Carlo return，也可能产生另一种失败：真实 continuation value 沿推理过程明显变化，critic 却因相邻状态高度相关和隐式方差惩罚而预测成近乎平坦的曲线。把 critic loss 只施加在少量、彼此分离的 state 上，可以减少冗余梯度并恢复局部 value contrast；代价是 anchor 选择、监督稀疏度和未观测区间的偏差。作者只在 FrozenLake、Qwen3-4B/8B 与数学推理设置中验证该分支，不能推出稀疏监督普遍优于 dense critic。平台应同时报告 state-distance、target variation、prediction variation 与 actor outcome；value flattening 不存在或 anchor 不可靠时，原 dense loss 仍是合理基线。

<!-- source-family:arxiv:2609.18708v1 -->

这些后续分支分别改变了信用目标、梯度尺度、选题和监督位置，并非前述受控研究共同验证的一套配置。面对同一笔生成预算，仍要比较两条路径：

```text
token-prefix critic
  finer temporal credit + fewer same-prompt rollouts
  <-> value state, calibration and optimization risk

group-relative baseline
  no learned value state
  <-> more rollout compute, coarser credit and tail makespan
```

选择哪条分支应由 credit granularity、reward structure、mixed-outcome probability、rollout price 与 critic
calibration 共同决定，而不是把“移除 Critic”理解为单向技术进步。第33章接过 group-relative 分支及其
trajectory lifecycle。

### 当 Temporal Credit 不足：Counterfactual Credit 是有条件分支

假设订单的放行决策没错，但另一个请求恰在扣减前抢走一件库存，导致验收失败。从同一前缀重新试一次，若这次无人争用，成功也不能说明修改动作有效。要问“当时换个动作会怎样”，就得保证替换动作时，用来比较的那次外部扰动仍是同一份。若只能重新抽取扰动，多次续写回答的是平均结果如何。

Return、value baseline 与 GAE 沿时间传播 reward，在 dense signal 或无法重放环境时仍是最稳妥的默认；但 sparse、delayed、stochastic outcome 会把 skill 与 luck 混在同一 return 中。只有当环境提供 structural causal state、可冻结同一 exogenous noise，并允许把某步 action 替换为 baseline-policy action 时，才可以估计 counterfactual coalition 的 Shapley contribution，把 episode return 重分配成 PPO 消费的 per-step reward。

Environment 与 baseline policy 定义反事实语义，estimator 只拥有 credit，PPO 仍拥有 policy update。该分支以 `O(T × M)` counterfactual/value evaluation、baseline-dependent story、bootstrapping bias 和 simulator fidelity 为代价；没有可信 counterfactual world 时，不应把相关性 attribution 写成 causal credit。

多agent共享团队reward时，还可在同一个时间步定义另一种有限信用分支，而不重放整段suffix或学习完整joint-action Q：训练方能取得global state、替代动作的一步transition及reward时，固定其它agent的动作，逐一替换当前agent的有限候选，用共同state-value critic计算各分支的 `r + gamma V(s_next)`；实际分支的值减去按该agent策略加权的替代均值，产生交给PPO的per-agent advantage。

例如两个协作者中，先固定第二位的动作。第一位可选“复查”或“提交”，策略概率为 0.25 和 0.75，两条分支的即时奖励加折扣后继价值分别是 1 和 0.2。基准是 `0.25×1+0.75×0.2=0.4`；若实际选了复查，得到 +0.6，若选提交则是 −0.2。这里要把已选动作也纳入策略期望，两个优势按原策略加权才恰好为零。换到第二位时就应固定第一位的实际动作重算，并非把团队得分切成两份。

[受限的状态价值分支](https://arxiv.org/html/2511.13103v1#S3.SS2)的critic仍学习GAE构造的bootstrapped return，不是取消整个训练loop里的GAE。它依赖可访问的环境分支和V/model质量；固定其它动作不自动固定外生随机性，未声明可信噪声耦合时只能作model-based credit surrogate，不继承上面coalition分支的因果解释。逐时间步跨agent归一又改变比较人口，有限模拟对照同时改变advantage与normalization，不能把全部收益归于单一机制或授无偏/普遍降方差。应绑定global-state与transition/reward版本、候选支持、其它动作/随机条件、critic及归一化人口；局部state修改便宜不免全部agent×action分支、全局V前向、驻留与actor/critic更新，连续动作采样也另有近似误差。只在可核分支的训练环境使用这一接口，不把网络应用结果搬成真实世界控制保证；无法fork、V失准或总费用/任务回归不合时，保留普通MAPPO/GAE、真实rollout或有界Q候选估值，而不补造不可得的反事实world。
<!-- source-family:SF-2025-ARXIV-2511-13103 -->

### 从整条 Outcome 到可重放的局部 Credit

整条 trajectory 共用终局 reward，在步骤短、失败点清楚时足够；长推理会把正确前缀与错误后缀一起惩罚。Counterfactual credit 分支由训练系统持有 intermediate-state identity，在候选错误点 reset，并重采样 suffix 来估计局部改动的结果差。它提高归因分辨率，却成倍增加 rollout、依赖可重放环境，并可能被错误 localization 误导；无法可靠 reset 时仍应使用 sequence-level advantage 或 process verifier。exact-v1 只支持 CPI/RRPO/SRPO 与论文披露的 verifiable reasoning 环境，不能证明开放任务中的因果归因。<!-- source-family:SF-2026-ARXIV-2605-25507 -->

同样能 reset，还可以不作单步反事实，而是改变**从哪些状态采集训练数据**。[DR-PO](https://arxiv.org/html/2404.08495v1#S4)用离线数据提供 prompt 加一段既有回答作为起点，从这个文本状态起用当前策略生成新的后缀。旧前缀不是这一批由当前策略走过的动作，不能替后缀提供行为概率；部署从原 prompt 出发的总体质量也要另验。这样可把探索放到较有信息的状态，但前缀支持范围、重组与预填费用、剩余长度和 reward 误差会限定收益。原文的理论条件与有限的 PPO 对照分开，文本可重建不等外部世界可回滚；缺可靠前缀或部署分布差异太大时，保从原始初态采样。<!-- source-family:SF-2024-ARXIV-2404-08495 -->

### Credit Transport 应服从真实 Computation Graph

固定 GAE 用 reward/value 的时间结构传播 credit，在 action chain 与 computation chain 接近时最清楚；多模块、路由或长内部推理中，真正产生成功证据的 hidden/routing path 可能与 token 距离不一致。一个条件分支把 outcome evidence、credit transport operator 与 policy-update geometry 分开，让 detached attention/activation statistic 参数化 transport，再由 critic 消费 actor computation state。它可能提高 attribution fidelity，却引入 model-internal coupling、额外状态与因果误读；attention concentration 不是责任证明，开放环境或 probe 未校准时仍回退 GAE/group-level credit。`arXiv:2608.21501v1` 的结果限五个 Qwen3-4B seeds 及有限 Llama/Qwen 设置，不证明通用优越性。

<!-- source-family:SF-2026-ARXIV-2608-21501 -->

多轮终局目标还可先经当前policy下的真实对话MC回报拟合response级Q，再冻结这份Q作为单轮token PPO奖励，部署更新后重新收多轮资料。[受限迭代提案](https://arxiv.org/html/2511.21638v1#S2)压缩的是未来return的估计接口，不是取消多轮credit或真实数据；人类可采纳/改写suggestion，实际发送消息与用户转移应进入history身份。Q须绑定policy、用户/人类行为、探索支持与outcome标签；不同behavior的MC不自动估Qpi，旧state分布也不覆盖新policy全部占用。真实Q且每state期望改善时可用policy-improvement结论，有限误差/普通clippedPPO不自动满足；非负KL无正margin不能抵消估计误差，方向也不得交换。全部对话、MC/Q拟合、单轮训练与迭代AB及独立效用安全回归都计费；原稿无真实实验，示例与部署提议不冒生产证据。Q、支持或净质量失配时保普通多轮PPO/GAE、同步重采和可信reward，不由单轮更新、理论条件或小平均误差批准单调改进与转化提升。<!-- source-family:SF-2025-ARXIV-2511-21638 -->

## 行为概率与旧数据复用的扩展边界

### 先恢复实际动作分布与可计算密度

从训练日志里读到“放行”的当前概率 0.65，还需要知道采样器当时到底用了多少。假设当时服务端实际用 0.50，同一旧版权重在训练端重算却得 0.55。总比率 `0.65/0.50=1.30` 可以拆成 `(0.65/0.55)×(0.55/0.50)`。若只拿第一项做判断，约 1.18，仍在 20% 的区间内；换成总比率，对于正优势，更新项已被截平。想排查原因，先对齐执行路径，再拆版本差异。

MoE的概率身份还包括执行过哪些expert：固定rollout route再训练可减少重算路由差，却会让多次更新后的route陈旧。一条预测分支用旧router输入与logits提出下一短期route，在rollout实际采样并缓存这些indices，训练只重放indices而使用当前router权重与expert；predictor由后到router的stop-gradient KL单独更新，下次rollout才生效。[受限路由重放](https://arxiv.org/html/2606.00395v1#S4)的偏差界另需bounded gradient kernel与soft-route条件，不授硬top-k、完整prefix/KV或PPO无偏保证，个别任务也弱于普通replay。旧features、routes、预测器/同步和全部rollout训练计费；预测失配、lag或质量反退时，缩短重用、保普通replay或同步重采，不让固定indices替行为概率签字。<!-- source-family:SF-2026-ARXIV-2606-00395 -->

旧概率还要说明来自哪条前向路径。同一weights版本的training policy与实际inference behavior可能因数值路径不同；总current/behavior比值可拆为current/历史training与历史training/behavior两项，分别观察版本陈旧和两栈差异。异步partial rollout若跨更新，保存behavior log-prob并不等于保存每段历史training log-prob。[Missing Old Logits的受限对照](https://arxiv.org/html/2605.12070v1#S4)比较保历史snapshot后重载、独立old-model求值、更新前中断partial rollout并补算三种精确路线，分别支付状态与IO、专用资源、同步停顿费用。若改用当前或平滑policy作proxy，两个因子虽仍代数相消，其单项已不再是纯staleness或纯train-infer discrepancy；由它们决定的mask和clip也会改变。EWMA参数平均不是历史policy分布的精确混合，经验reset阈值不是有效性证明；质量、版本归属或净费用失准时，保留可核历史density、收紧异步窗口或回同步rollout，不由可计算比值签发无偏更新与普遍稳定。<!-- source-family:SF-2026-ARXIV-2605-12070 -->

轨迹的行为身份还可能逐token切换，而不只是整条response来自某个旧checkpoint：两个同tokenizer模型交替生成，一方固定，另一方学习，可以让后者在搭档提供的prefix上适配。[受限tandem实验](https://arxiv.org/html/2510.13551v1)只训练senior，却未在likelihood中屏蔽junior生成的位置，因此这份更新包含对他方tokens的拟合，不是原senior单独策略的无偏policy gradient；共同词表也不使两个conditional law相同。应保存每token producer、实际prefix/behavior概率、可训练参数与loss mask，把交替协作的结果同senior独答、junior独答及原语言质量分开验。较少jargon不证明真人更懂，准确率仍可从39降到33；单一GSM8K/两rollout/短上下文与不同模型条件不授通用反reward-hacking。两个模型驻留、交替解码、全部训练及独立人/任务评价均计费；producer、支持或质量失配时，保清晰producer mask/可核行为目标、单模型更新或可信蒸馏，不由冻结搭档与更易读文字批准无偏、净省和真实人类效用。

<!-- source-family:SF-2025-ARXIV-2510-13551 -->

#### 能生成动作，却算不起它的边缘概率怎么办？

逐动作比率要求能够计算新旧策略给该动作的概率或密度。Categorical token 或显式 Gaussian action 很自然；flow/diffusion 这样的隐式连续策略则可以采样，却未必能便宜得到 marginal log-probability。一条条件性分支先从冻结 reference policy 采样 `a0`，再用可计算密度的 conditional Gaussian 生成 `a`；PPO ratio 在给定 `a0` 的条件分布上更新，随后用 flow matching 将 reference 与 conditional correction 的 marginal 重新蒸馏成下一轮可采样策略。由全期望得到的未裁剪收益恒等式解释了为何能保留复杂 reference 的表达，而不需要每轮累积所有历史 correction。<!-- source-family:arxiv:2603.04790v1 -->

为什么不能交换边缘化与裁剪的顺序？用离散例子只检验这一步。假设两个隐含分支各占一半，旧策略在两支下选“放行”的概率都是 0.5，新策略则分别为 0.8 和 0.2。只看最终动作，新旧边缘概率都是 0.5，比率为 1。只看旧样本中“放行”的那部分，两支仍各占一半，条件比率为 1.6 和 0.4。共同优势取 +1，未裁剪时平均仍为 1；按 `epsilon=0.2` 分别裁剪再平均却得 `(1.2+0.4)/2=0.8`。高的一项被截平，低的一项仍要纠偏。

所以全期望恒等不证明 conditional clipping 与 marginal clipping 等价，也不授迭代单调改进保证。实际 rollout policy、reference 与蒸馏后的策略可能不同，conditional entropy 也不是 marginal entropy；EMA、score regularization 与 fitting budget 都成为稳定性条件。CPPO 的受限连续控制实验显示 flow steps 不进入全部优化反向链，却仍增加采样、额外训练与拟合误差；作者 Ant 配置比 Gaussian PPO 慢约七成到一倍，不能当作无成本表达扩展。它不是离散 LLM policy 的现成替代；density 可得、预算有限或蒸馏不稳定时保留标准 PPO/Gaussian。 [机制与限制](https://arxiv.org/html/2603.04790v1)见 §3.1–3.3、§4.2/4.3 与 Appendix A/C。

离散block生成也要分别声明条件粒度和ratio粒度：同一block内多个token可以读取同一已揭示prefix，却不必把它们的surrogate ratios相乘后共同clip。将各token的比值分别加权和裁剪，可避免一个位置的概率变化直接乘进整块权重；代价是它已成为另一个token-local surrogate，不能凭因子化写法宣称得到了边缘化全部denoising states后的精确block likelihood。PBPO的两LLaDA初始化和有限短生成对照支持这种分支，额外prompt/prefix corruption的最好选择仍随任务改变。条件state、噪声采样、likelihood近似和clip单位都应随更新保存；复用rollout不免逐块概率求值、训练及独立回归的费用，不能由少生成或较低方差推总墙钟更低。质量或估计失配时回到已验块级目标、普通mask训练或原checkpoint，不由较低方差签全程稳定。[07783 §3–4](https://arxiv.org/html/2611.07783v1)
<!-- source-family:SF-2026-ARXIV-2611-07783 -->

另一条连续动作分支不再为 flow policy 构造可计算的 conditional density ratio，而是从当前策略为同一 state 生成多个候选，让 critic 的相对值形成归一化软权重，再用候选端点与噪声之间的条件 flow-matching 回归拟合下一策略。这样训练保留多个候选，不必反传全部采样 solver 链；但[受限加权回归](https://arxiv.org/html/2603.17685v1)在交互和 critic backup 时仍选最高值候选，训练人口与真实执行消费者并不相同。共同高估、候选支持缺失和回归误差不会由 softmax 自动消失；它不是原 PPO ratio/clipping 的等价改写，也不直接替换离散 LLM policy。<!-- source-family:SF-2026-ARXIV-2603-17685 -->

该选择把密度求值压力换成候选采样、critic 与回归预算，ODE 积分并未从交互路径消失。若另用 latent divergence 和 tanh Jacobian 修正调节探索，需分别核实际 flow 人口、线性训练插值人口和部署离散 solver：某点的 trace 无偏不保证真实策略熵已无偏，候选权重的集中度也不签发训练后策略的硬 trust region。原有限控制对照有任务和阶段反退、不同网络/候选/solver预算及最大 checkpoint 选择；全部采样、双 critic、trace 梯度、拟合与评价付费，不授免费表达扩展、单调改进或真实安全。密度可得、critic 或代理不稳时，保留显式 Gaussian/标准 PPO、独立结果验收与受限拟合，而不以坐标落界或更分散权重批准物理行动。<!-- source-family:SF-2026-ARXIV-2603-17685 -->

隐式连续 policy 还可以用学习的平均 divergence 近似动作密度，再用两种 proposal 估计由 Q 诱导的 Boltzmann 目标分布下的速度场：一支来自当前策略，另一支来自显式 Gaussian，各自形成 self-normalized importance estimate，再按估计 ESS 提议混合。MeanFlow 的少步动作生成、Hutchinson/JVP divergence 训练与候选 Q 选择需要分别验收；有限步生成映射不自动等于连续 ODE 的精确密度，SNIS 的有限样本归一化也有偏。<!-- source-family:SF-2026-ARXIV-2604-14698 -->

[MFPO 的必要连续控制对照](https://arxiv.org/html/2604.14698v1)支持这条有限近似分支，而非精确无偏或普遍最小方差保证。ESS 主要诊断权重退化，不代表任意被积函数的方差；由同批样本估出的随机混合权，不继承固定权且独立估计器的最优证明。受测两步、十候选仍慢于 Gaussian TD3/SAC，额外 divergence 训练、双 proposal、critic 与 rerank 都计费，步数不是完整速度。密度拟合、proposal 支持或总预算不可靠时，回显式 Gaussian/标准 PPO 与独立结果验收，不从 MeanFlow 投影误差或局部控制分数推出全局 soft policy improvement、LLM 策略或真实机器人安全。

### 从Token比率到Prefix与历史池

<!-- semantic-body-binding:SF-2026-ARXIV-2605-07331:start -->
旧订单样本里第二步比率是 1，可是“放行”前缀已比过去常见了 30%。要校正**走到这一步并选中当前动作**的概率，就得从头乘到位置 `t`。第二步用的累计比率为 `1.30×1=1.30`，恰好是整条回答的 `0.26/0.20`。代价是把前面各步的波动也带进来。若单步 log 比独立且方差同为 `σ²`，累加到 t 的方差就是 `tσ²`；实际各步有关联，还要计入协方差。

[累积前缀分支](https://arxiv.org/html/2605.07331v1#S3.SS3)据此让 log 空间的裁剪阈值随位置的正幂增长，取平方根增长时对应上述标准差尺度。实际还用了组内相对终奖和逐回答长度归约。比率粒度、位置规则与校准长度要一起记录，按位置检查越界率和截平比例。若后段波动仍过大，先缩短策略同步间隔，或回到已验证的逐 token 或整序列目标，后者也要另验方差。`arXiv:2605.07331v1` 只支持论文披露的任务、长度与训练设置，不证明任意长文本或异步 rollout 稳定。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-07331:end -->

前缀校正还应拆开理论恒等式与实际优化：有限 horizon、共同支持、规范化 prefix 人口及精确旧策略 advantage 下，累计至当前 token 的概率比才给逐步收益的精确换测度；`r-1-log r` 的旧策略期望也才等于 prefix reverse KL。用它反解位置相关的非对称边界，可避免只用局部二次近似，但再换成几何平均 ratio、组相对终奖和只过当前 token 的 straight-through 梯度，已是另一份实用 surrogate，不继承精确 advantage 的单调改进证明。Clipping 平台仍可与很大 KL 共存，旧 prefix 概率的几何校准也不等全分布的硬预算。应分别保存真实 behavior law、EOS/存活人口、advantage、校准和梯度路径，并报告绝对/分位置 clip rate；额外求值、rollout、校准与独立结果验收都计费。受限 MoE 数学实验的 driver CPU RSS 不等集群或 GPU 总内存；漂移、支持或质量失准时，缩短重用、保原 token/N-step 更新并重采样，不由 exact 坐标签发实际训练的无偏或稳定保证。 [受限机制与证据](https://arxiv.org/html/2610.29999v1)。<!-- source-family:SF-2026-ARXIV-2610-29999 -->

前缀风险还可约束“累计改变了多少分布”，而不去累乘已采token的likelihoodratio：用位置权重让前部token的divergence额度较紧，同时累计每个prefix的weighted divergence，决定本token的向外更新是否仍可保留。[受限CPPO分支](https://arxiv.org/html/2606.10968v1#S3)把单token额度与prefix额度分开，但后部放宽、首步slack及纠偏例外都属于实际规则，不能当成免费更强的全路径hardcap。训练中的Top-K/other TV只是full-vocabulary TV的下界，matched proxy下的收益不证明真实散度也满足理论阈值；完整response算出的自适应额度更不是线上prefix-only sensor。需共同保存rollout law、有效长度/位置、divergence分区、权重和cumsum规则，并计入评分、mask、rollout与选点费用。数学验证集择优不等独立发布测试，漂移/质量或全费不合时，保原token/N-step ratio、已验uniformdivergence规则与更频繁重采，不由更多被保留的更新项签发单调改进。<!-- source-family:SF-2026-ARXIV-2606-10968 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20865:start -->
还有一种容易和前缀累乘混淆的问题：**在这一步改变选择，后面改用新策略续写，会怎样影响终奖？** 假设固定题目、两步、终奖 R，旧策略覆盖新策略。以旧样本估计新旧期望回报之差，要对 `R × (rho_1 rho_2 − 1)` 取平均。把括号写成 `(rho_1 − 1) rho_2 + (rho_2 − 1)`，第一步的变化乘的是**后一步**的比率。把订单例的第二步条件概率从 0.40 改成 0.28，两个比率就是 1.30 和 0.70。第二步的累计前缀比为 0.91；第一步的后续校正因子却是 0.70，差额两项相加为 `0.30×0.70−0.30=−0.09`。这只是一条样本的系数，不等于总体回报下降了 9%。

[NFPO 首版式 (1)、(6) 和 §3.3](https://arxiv.org/html/2605.20865v1#S3)正是沿这个方向保留当前动作**之后**最多 `N−1` 个比率。`N=1` 时没有后续校正，上例只剩 `0.30−0.30=0`；覆盖到终点才恢复未裁剪的总体恒等式。它不是回看最近 N 个动作来修复前缀分布。窗口越长，遗漏的后续变化越少，但长乘积可能让少数样本主导更新。有界奖励和有界比率下的误差上界，不保证每一批的实际方差都随 N 单调变化。

实际训练先裁后续各比率，再裁乘积并停止这一路的梯度；更新项还使用当前比率、回答优势和按总变差与纠偏方向决定的掩码，不能把总体恒等式当成实际梯度保证。两个 Qwen3 尺寸的数学测试中，8B 在 Minerva 上仍低于 DPPO。窗口、行为版本、重同步频率和裁剪规则要一起保存，计入后续概率求值、乘积和筛选的费用。策略滞后或乘积不稳时，缩短窗口或重新采样，不能把某个 N 当作跨模型和长度的默认值。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20865:end -->

#### 拿到了比率，哪些旧样本还能用？

把同一条订单生成记录复制十份，形式上有十个比率，平均起来却仍只观察过一次结果。换十个相邻的历史版本，也要先检查它们的估计误差是否一起波动。筛整批会改变入选数据；屏蔽位置或调整轨迹权重还要单独查归约。比如四个位置原本各贡献 1，屏蔽两个后仍除以 4 得 0.5，改除以保留数 2 则得 1。即便筛掉的位置完全一样，传给优化器的梯度尺度也可能不同。

若进一步从历史 policies 中选择可重用 rollout，admission 不应只看每条 importance ratio，也要看这些估计量共同形成的采样人口。可以先估计各历史 policy 的 likelihood-ratio gradient variance，再按阈值决定 reuse set；但平均后的方差还含跨历史估计量的 covariance，不能自动按集合大小同比下降。动作概率 ratio 也未修正 evolving-policy history 的 state occupancy，随机 downsampling 只改变抽样方式，不把已有历史变成独立数据。[VRER 的 exact-v1](https://arxiv.org/html/2602.05379v1)在有限控制任务中支持这种 variance-conditioned reuse 分支；moving-block bootstrap、KL/Adam-moment 近似各有混合与矩估计前提，buffer 增长还进入偏差和收敛条件，不授通用 LLM 收益或无偏保证。选择、KL、历史参数与重用计算都需计费；高相关、近似失真或旧数据退化时，应缩小 buffer、收紧 admission 或重新采样，普通短窗口 PPO 与更频繁同步仍是合理基线。<!-- source-family:SF-2026-ARXIV-2602-05379 -->

旧样本能否继续更新，也可以在当前batch内部决定，而不只按历史policy整批准入。固定逐token clip可能压掉有信息的更新，完全取消约束又会放大极端比值；一条受限分支用行为与当前策略的`log rho`平方构造非负偏移统计，只对`A>0且rho>1`或`A<0且rho<1`的向外更新token，逐次去掉偏移最大者，直到剩余trust set的均值落到阈值内。Masked surrogate仍按全部response token数归一化，而非只按保留token归一化；这改变了哪些更新项付诸优化，不是把旧trajectory变回on-policy。真实全分布KL并没有正负抵消问题，抵消发生在本文所比较的单样本`-log rho`平均估计；平方统计也不是importance ratio本身的二阶矩。

[M2PO的精确v1](https://arxiv.org/html/2510.01161v1#S5)给出该分支及受限数学训练证据，但`chi² <= R² E[(log rho)²]`另需全支持上的`1/R <= rho <= R`，不能由batch mask自动推出。论文使用受控stale-k回放、在八项数学基准上定期选最佳checkpoint，不是生产异步调度或独立测试保证；保留更多token和较低clip fraction不等净训练加速。行为log-prob、mask人口、阈值、求值/排序、rollout与全部更新预算都要一起记录；漂移、覆盖不足或质量反退时，收紧重用并重新采样，普通短窗口PPO/GRPO仍是基线，而不是凭256-update局部结果批准任意陈旧数据。<!-- source-family:SF-2025-ARXIV-2510-01161 -->

如果历史轨迹来自固定的行为策略，还可以不删任何样本，只让正负轨迹在偏离时具有不同的有效权重。[TOPR 的受限目标](https://arxiv.org/html/2503.14286v1#S3)按当前策略与行为策略的整条轨迹概率之比做截断：经典设置把正例乘数固定为 1，负例乘数取该比率与 1 的较小值。比率为 0.1 时，正轨迹的乘数仍是 1，负轨迹为 0.1；这并不说两条轨迹的梯度恰差十倍，回报与 score 方向还在。它要在已有行为支持内减少低概率负轨迹的影响，同时保住小概率成功的训练信号；代价是改变估计目标，不能由截断证明原策略梯度无偏或无限重放安全。应保存行为版本与轨迹概率，分开核正负有效权重、总生成和重采费用；覆盖或质量开始退步时缩短复用、回到可信新采，而非调低旧负例权重就声称修复了分布。<!-- source-family:SF-2025-ARXIV-2503-14286 -->

重用旧rollout也可以只作为早期训练阶段，而不永久维持同一混合比例：在历史与fresh样本间分配预算、重复更新后，再显式清空历史池、转回fresh采样，并将正则anchor重置为交接时的policy。[受限混合策略分支](https://arxiv.org/html/2507.06892v1#S3)同时改变样本支持、更新次数与约束目标，不能把切阶段简化成只降低policy lag。每条trajectory的behavior概率、每批更新的起点policy与KL所用base/recentanchor是不同身份，重置后也不能替旧样本改写生成概率；双KL加权不是对一个混合分布的KL，clip或短历史不自动修好stateoccupancy与advantage估计。应独立验收交接前后质量、保留能力和全部生成/更新费用，较少rollout、较短回答或reflection词频不能自证净加速及稳定推理。额外history/logprob、critic/双anchor与回归均付费；漂移、模板或质量失配时，缩短重用窗口、保原reference并回普通fresh PPO/GRPO，不从有限阶段收益批准无偏、单调或无限训练稳定。

<!-- source-family:SF-2025-ARXIV-2507-06892 -->

### 直接回归价值是另一种目标

重用历史还可以改变更新目标，而不只为 PPO 选择低方差旧策略。对离散语言模型，一条 value-based 替代分支把同一模型的 logits 当作 soft Q、其 log-sum-exp 当作 V，以起点 value 相对 reference 的偏移、整条 response 的 log-probability 差与已验证 outcome 构造 trajectory residual；FIFO 保留轨迹供当前模型重新求值，再对这个 residual 回归。这不是把旧 rollout 自动变成 on-policy，也不是原 clipped policy-gradient 的等价改写；完全同参数初始化且零 reward 时 residual 为零，只是初始一致性检查，不证明所有最优解唯一、value 校准或所有历史支持充分。<!-- source-family:SF-2026-ARXIV-2603-23355 -->

[ReVal 的受限数学对照](https://arxiv.org/html/2603.23355v1#S4)把 fresh 与旧数据更新、reference 重置、reward 归一化和 β 共同带入训练合同：reference 重置改变锚点，零 reward 也不等显式压低错误答案；过弱/过强约束和不同负样本构造均可退化。部分任务低于 GRPO，重复更新预算、局部达到目标的步数与全训练 wall-clock 不能互代；原文 reward-shaping/Bellman 桥与 value 项反传说明尚未闭合，不能据此补造已验证执行配方。轨迹、reward/参考版本、重新求值、buffer 与额外更新及评价都计费，应分别验更新目标和真实 outcome；数据覆盖、偏移或实现不可靠时，缩小历史支持、重新采样并保留普通 PPO/GRPO，而不由可算 residual 自签收敛或净加速。

## 更新约束的条件分支

### 比率形状、投影与自适应半径

先分清要限制的量。订单的两条回答原先各有 0.20 概率，更新后各有 0.30，其余回答合计从 0.60 降到 0.40。两条回答各自的新旧比率都是 1.5，但彼此的对数概率差始终为 0。只限制这个差，无法看出它们一起从其他回答拿走了多少概率。

裁剪也可以作用在两条完整回答的相对概率上。只有终局偏好的任务中，普通 PPO 用训练得到的 value 为单条回答估优势；它仍适合需要逐步信用的场景，但[成对偏好只识别同一提示下的奖励差](34-dpo.md#从-reward-difference-到-policy-difference)，不会教 critic 如何对齐每道题的奖励零点。[受限的成对在线分支](https://arxiv.org/html/2310.00212v1#S4.SS2)从同一旧策略为同一提示独立采两条回答，把奖励差乘上两条回答的新旧完整序列概率比之积，作为停止梯度的权重；被优化的是当前两条回答的对数概率差。联合裁剪在旧策略的对数概率差两侧设置范围，并在原项和裁剪项之间取小；不约束任一回答的实际概率，也不等同于逐条计算组内标准化优势。同题两条奖励共同加上常数时，固定样本的更新不变；奖励缩放、复杂多步反馈和真实偏好并不享有同样保证。免训练 critic 不免成对 rollout、奖励求值、长序列概率比的方差和独立质量回归；作者的摘要与问答对照中，裁剪改善部分奖励—KL 取舍也可能压低最终代理奖励。两条轨迹的行为概率不可信、反馈必须沿步归因或配对成本不合时，保留普通 PPO 与已校准的 value。<!-- source-family:SF-2023-ARXIV-2310-00212 -->

#### 有界的是训练目标、投影结果，还是下一批采样的模型？

若确实希望限制更新比率，另一条分支是先构造已归一的目标 policy，再拟合它，而不把 clipped surrogate 当投影。[BRRL/BPO 的有限定义](https://arxiv.org/html/2604.18578v1)用旧 policy 加权的 soft median 中心化真实 action value，经有界 tanh 得到目标比率，再用加权 TV 型目标拟合；归一依赖这个中心条件，普通组 median/std 不自动满足它。理想目标的界不等于参数网络拟合后的硬界，旧 occupancy、value 误差、覆盖和优化残差也不能消失；它与 PPO 的逐样本 min-surrogate 不是只差常数的同一函数，例如正 advantage、比率低于下界时，原 PPO 仍有增大概率的梯度。有限控制与小模型实验有收益及反退，不把 group 近似继承为任意多轮单调改进。目标估计、拟合、rollout 与回归均有成本；归一、覆盖或预算不成立时，保留普通 PPO/可靠 value 与独立结果验收，不由 bounded-target 名称认证实际 trust region。<!-- source-family:SF-2026-ARXIV-2604-18578 -->

若policy与表示共同更新，trust-region对象还应包含被改写的输入映射，而不只约束旧feature上的action head：辅助reward/transition学习可以改善表示，却同时改变实际策略；可把相应局部预测误差纳入受clip约束的utility参照。[受限联合表示分支](https://arxiv.org/html/2510.12312v1#S4)的改进结论依赖有限状态动作、full-support采样/初策略和精确优化等条件，world-model读出还另需Lipschitz与分布支持，不能把数值PPO自动变成普遍单调策略。仅某子网用GroupSort不证明完整平均策略满足所有条件，低transition loss也不认证imagined planning，后者局部median仍可更差。Encoder/辅助模型、采样policy/occupancy、误差与clip须共同保存，全部环境、辅助训练/前向和独立行为回归均付费。覆盖、误差或旧能力失配时保冻结表示/普通PPO与真实rollout，不能只加aux-loss就继承旧trust region、安全或改进证书。

<!-- source-family:SF-2025-ARXIV-2510-12312 -->

离散token还可把候选分布直接投到旧策略的KL球，而不先用tanh规定ratio形状：固定old policy与已采prefix，在simplex上求接近当前raw分布的proposal，并约束`KL(proposal||old)≤epsilon`，再用proposal计算surrogate，另以`KL(raw||stopgrad(proposal))`把参数模型拉回。[受限投影分支](https://arxiv.org/html/2510.03817v1#S3)的硬界只属于数值求解合格的proposal，有限权重的回归不让raw模型或下一次rollout自动满足它；逐prefix约束也不等整条变长轨迹共享同一额度。旧/当前概率的稀疏保存还须共同绑定token集合、保留mass、尾项与归一，Top-K选择不自证KL误差最优，填入正默认值也不是原概率下界；超出已证共同mask/mass条件时仍需核完整散度。正支持、退化边界、投影梯度与实际optimizer更新分别验收，不能把打印式或伪码补成已运行配方。旧logit缓冲、topK/标量solve、投影和raw回归、全部rollout/训练/择参都付费，短response受控迭代的开销与任务反退仍在；支持、数值、质量或总费失配时，保留普通clip/可信KL监测及更频繁重采，不由proposal合格签发全模型稳定或任务安全。<!-- source-family:SF-2025-ARXIV-2510-03817 -->

#### 仍用裁剪，谁应该获得更宽的比率区间？

Clipping 的半径还可以按轨迹而不是固定为同一 ε：以当前 policy 的全词表 token 熵求轨迹均值，再在该 batch 内 min–max 归一化，结合 advantage sign 提议样本半径。[SWE-Fuse 的受限规则](https://arxiv.org/html/2603.07927v1)让正 advantage 的高熵轨迹采用较大半径，而非正 advantage 的高熵轨迹采用较小半径；不是“所有高熵样本都更宽”，也不同于前述冻结旧策略的局部信息时间。熵不是真实难度或正确性，batch 人口、退化的 min=max、策略 revision 与半径计算进入训练身份；entropy/ε 是否 detach 及最终 loss/guard 未披露，不能补成只缩放 gradient 的实现或参数 trust 硬界。该规则仍须回到 min-surrogate 与符号解释，不替代 reference KL；冷启动、模型规模与测试选择的联合对照没有独立隔离 clipping 因果，不能由终态 tests-pass 签发完整 patch 正确或无泄漏。全词表 entropy、轨迹与 batch 状态、teacher/sandbox、训练和全部候选测试均计费；代理或 outcome 失配时保留固定 clip、原有 baseline 与独立结果/污染核查，不由可变半径自动认证稳定收敛。<!-- source-family:SF-2026-ARXIV-2603-07927 -->

按轨迹熵调半径之外，还可让每个 token 的比率半径依赖冻结旧策略的概率。局部展开中，KL 的二阶项为 `½Σ p_old(r−1)²`，因此以 `sqrt(p_old)(r−1)` 衡量位移可提议 `sqrt(δ/p_old)` 的半径，再送入原有有符号 min-surrogate。[受限的概率自适应分支](https://arxiv.org/html/2607.10169v1#S3)由此给低概率 token 更宽的比率空间，但它不是归一分布上的硬投影；softmax 耦合、负 advantage、同批多次更新及低概率处过大的位移，都不能由局部 Taylor 展开批准实际 KL 或参数 trust region。边界处某项二阶矩趋于常数，也不是包含 advantage 和均值项的完整梯度方差保证。匹配的数学 RL 对照支持这套 surrogate 在受测模型和任务中的选择价值，不保证每项指标改善；非对称额度的反退只支持保留该消融，不能把正文与表格不一致的方向解释当定律。达到同分数的较少训练步数不是已测净墙钟加速。旧概率与 rollout 绑定、逐 token 半径、全部采样/optimizer 更新、校准和独立 KL/质量回归均付费；近似、支持或质量失配时保固定 clip、可信散度监测与更频繁重采，不由几何命名或 Pass@k 改善推新能力、单调收敛与安全。<!-- source-family:SF-2026-ARXIV-2607-10169 -->

### Reference、散度与探索各自控制什么

固定reference限制偏离，不等于保住所有高reward响应的采样机会。以完整response为动作、reward有界的一个tabular-softmax反例中，即使使用精确梯度、base原本容易采到最优响应，期望reward上升仍可伴随最优响应概率指数级下降；对base的固定KL也不能普遍消除这种路径。[这项受限分析](https://arxiv.org/html/2611.14467v1#S2)用各prompt最优响应概率倒数的期望衡量coverage困难度，不能把它换成平均成功率的倒数，更不能从一次reward曲线认定真实LLM发生了同样机制。

一个替代分支是在外层把reference重置为最近policy，再以内层优化逼近该reference经reward指数倾斜的目标。严格解沿mirror-descent路径推进；近似解的覆盖结论则要求每轮内解KL误差随base覆盖困难度和总轮数平方收紧，只在大多数prompt上保住各轮至少base一半的最优响应概率，不保证每题、每步单调改善。端到端多项式采样/更新界还依赖冻结特征的softmax-linear policy、同特征可实现reward及规定内解算法，不直接覆盖全参数PPO/GRPO。重置增加参考版本、内解计算、质量与保留能力回归，且真实任务通常不知道全部最优响应，不能把coverage定理当线上可直接测的安全证书。若只是控制相对原模型的漂移，原固定reference仍有独立用途；条件不合时保它与clip、独立KL/质量监测，不把定期reset自行升级为收敛保证。

<!-- source-family:SF-2026-ARXIV-2611-14467 -->

参考信号还可由训练历史生产，而不只冻结初始模型或重置到最近policy：把历史checkpoint在参数空间按选定规则合并，作为独立teacher，为thought生成SFT目标，或在同一自产thought上计算相对它的log-ratio辅助reward；action仍按真实环境反馈更新。[受限历史teacher分支](https://arxiv.org/html/2512.13043v1#S3)因此多出合并窗口、参数/符号处理和teacher刷新时钟，不能把这份teacher等同rollout旧策略、独立外部知识或原始固定reference。采样log-ratio可负，截掉负值会改变reward对象，不由KL名称或同源teacher批准每条轨迹的精确非负散度、真实推理与无rewardhacking。初始SFT、可成功探索和环境反馈仍是前提；对整份response连action一起指导会限制探索，极端历史权重与部分任务也会退步。应共同保存checkpoint谱系/合并规则、teacher/rollout/current身份、thought与action的监督范围，另验任务成功、探索与旧能力；历史驻留/合并、第二张teacher卡、思维buffer或logit前向和全部rollout均计费，所报美元仅方法附加费不是完整训练成本。初始能力、teacher质量或净预算不合时，保可信外部示范/固定reference、普通PPO与独立环境验收，不由“free teacher”批准零监督、零费用和通用自进化。<!-- source-family:SF-2025-ARXIV-2512-13043 -->

#### 用散度限制哪一项更新？

以上几种参考策略都在提供行为锚点。另一类公式里虽然也有 log 比，目的却是重现裁剪梯度。固定样本与优势，令 `w=pi_theta/pi_old>0`，避开裁剪折点。未截平处保留 `wA`；截平处写成 `wA−β(−log w)`，令 `β=−wA` 且对 β 停止梯度。此时对 w 求导得到 `A+β/w=0`。例如 `w=1.30, A=2` 时，系数是 −2.60；若把它也放进求导路径，乘积法则会多出一项，抵消就不成立。

[KLip-PPO的受限重写](https://arxiv.org/html/2606.23932v1)只给这个逐样本、逐当前点的梯度身份，β须随当前点重算且可能为负，不说明两个目标值相等，也不把它变成对固定reference的非负analytic KL约束。共享参数的实际一步更新仍可改变其他样本，原性能对照又混合analytic Gaussian KL与sampled log-ratio，不能将全部差额归于系数设计。概率支持、detach、advantage/rollout身份、全部采样与更新费用均须保持可核验；越出这些条件时保留原clip定义与独立KL监测，不由代数重写批准硬trust region、单调改善或稳定训练。

<!-- source-family:SF-2026-ARXIV-2606-23932 -->

动作分布具有可算结构时，还可将“采到了哪个动作”与“同一state下分布变了多少”分开：对共享同一正协方差的Gaussian新旧策略，用均值位移直接求KL，再决定哪些ratio–advantage项继续更新。[受限flow微调分支](https://arxiv.org/html/2606.11025v1#S3)由此去掉单action ratio的部分采样噪声，却仍有state/advantage与模型求值费用；协方差变化或零噪声端点不能照用这个简式。实际超阈值mask还用A(r−1)的符号区分向外/纠偏项，但该符号不保证共享参数更新后KL真的下降，未验证的预测mask也不是已部署能力。旧/新分布KL、reference penalty和更新后硬trust region是三件事；当前点少更新不授单调reward、全状态hardcap或无遗忘。旧均值/方差身份、rollout、当前前向、mask与质量回归都计费；结构、质量或预算失配时保留原clipping、独立KL监测与重采样，不由closed-form divergence批准无损稳定。<!-- source-family:SF-2026-ARXIV-2606-11025 -->

离散词表下，散度门已经超额之后，还要问“这份局部更新把散度推向哪里”，不能继续只看被采 token 的 ratio。固定同一 state 与旧分布，若把当前 logits 沿单 token surrogate 的 logit-gradient 方向移动，正向 KL 的一阶变化包含 sampled-token 概率差，也包含 softmax 归一引起的全词表耦合；二者可异号。[受限 predictive-mask 分支](https://arxiv.org/html/2607.10848v1#S3)据此替换向外更新的判据，而不改变原 advantage 或超额阈值。这个方向属于独立 logits 的局部模型：真实共享参数、optimizer、同 batch 其他 token 与有限步长都会改变结果，不能由其符号签下一次更新必收缩。Top-K 加尾桶的 KL 只是完整 KL 的下界，将尾质量聚成一项或均摊又给方向不同近似，保留质量高也不保证近零处符号不翻；必须保存相同词表分区、旧/新概率、采样与 mask，并独立测更新后的真实散度和质量。额外概率统计、tail估计、全部 rollout、训练与选阈值回归均计费，少量被保留的纠偏项不等净训练加速。分区、方向或净质量失配时，保普通 clipping、可信散度监测和更频繁重采，不由较低局部误保率批准全词表 hard cap、单调改善或任意 FP8 稳定。

<!-- source-family:SF-2026-ARXIV-2607-10848 -->

#### 正则项改变了哪一个最优解？

KL方向还会改变被优化目标的几何，而不只改变一个sampled estimator：在有限MDP、逐state独立tabular softmax和固定正支持reference下，[一份受限PPO分析](https://arxiv.org/html/2512.16565v1#S3)区分`KL(ref||pi)`的全局非均匀PL结构，与`KL(pi||ref)`首版仅有的驻点及附加局部条件下线性结论。常数还依策略支持/有界superlevel等条件，不能将局部性质教成任意初始化的全局率。这里的精确regularized Q/advantage包含未来KL代价，初始state分布也须有足够探索支持；终奖减一次token log-ratio、组相对reward或共享神经参数并不自动实现同一oracle。Clipped内层以冻结occupancy下的精确更新近似真正目标梯度，整轮累计步长受限，不是无限复用同batch的许可。应共同保存KL方向/系数、reference和参数化、state支持、advantage定义与内外层更新预算；其理论界不提供大LLM训练净速或安全保证。精确求值、reference、全部内步/rollout和独立质量回归均付费；oracle、支持或局部条件不合时，保普通已验PPO/GRPO、保守clip与重新采样，不由换KL方向或首版定理签发全参数收敛和稳定发布。<!-- source-family:SF-2025-ARXIV-2512-16565 -->

对抗学习中的KL还会改变被比较的均衡，而不只是让同一目标优化得更平滑：在零和matrix或有限horizon Markov game里，将双方策略相对reference的KL计入payoff，再用估计NE、乐观best-response与带约束的bonus探索。[受限KL-game分析](https://arxiv.org/abs/2510.13060v1)的正beta快速regret对应正则后的目标，beta为零已是另一问题，不能把log-squared形式当作原非正则博弈的无条件加速。Iid次高斯反馈、已知feature的精确线性奖励/转移、有界参数、有限动作与NE/oracle可求性共同限定该结论；约束候选NE也是控制KL项范围的一部分，不因写出正则就自动满足。应共同保存reference/强度、反馈与查询预算、可实现假设和均衡求解器，分别验正则目标、原任务效用及全部探索费。原文无LLM实验、未在此认证完整附录proof；假设、oracle或目标偏移不合时，保原无正则任务比较、可核固定reference与普通有限探索，不由更快理论率批准任意neural selfplay、普适稳定或安全对齐。

<!-- source-family:SF-2025-ARXIV-2510-13060 -->

隐藏信息下的自博弈还可把正则强度与更新尺度联动，而不把更弱正则或更多search单独当改进方向：保留一份鼓励探索的magnet policy与另一份生成当前数据的policy，分别约束偏好什么动作分布、以及本轮离采样策略多远，再随训练阶段降低探索压力和步长。[受限Stratego分支](https://arxiv.org/html/2511.07312v1#S2)用不带search的自博弈训练两份互赖的setup/move网络；测试时才由另训belief提出隐藏配置，以原policy续演和值头估计当前动作，做只作用于该position的双KL tabular更新。它将跨状态共享参数的训练更新与单状态选择分开，不是把神经PPO的clip换成一次搜索便取得同一保证；self-play value与belief也不因此成为真实对手的best response或校准后验。过快退火可使探索坍缩、过慢又保留目标偏移，有限power-law配方不认证全网收敛/Nash或任意LLM稳定。应共同保存两个reference、实际采样/筛选人口、正则/步长时钟、belief支持和局部搜索预算；所有模拟器、两policy与belief训练、调参及逐动作rollout/求值均计费。对手/信念失配、支持不足或独立质量退步时，保已验较保守策略/正则、减少局部更新并重核真实结果，不由低entropy、更高自博弈值或单次人类赛果批准普遍安全改善和净加速。

<!-- source-family:SF-2025-ARXIV-2511-07312 -->

#### 让策略保持探索，改熵的形状还是权重？

改变探索压力不只有调熵系数，还可以改变正则目标的形状：在有限离散动作上，用策略熵乘以相对均匀分布的平方偏离度，使完全均匀与确定性两端的目标值都为零、中间分布可以更高。[受限离散策略分支](https://arxiv.org/html/2509.20509v1#S4)保留原policy/value目标，但两个因子都依赖当前策略，完整梯度包含两条product-rule路径；把偏离度detach后当动态系数，已不是同一目标。目标形状也不保证逃离均匀：此处偏离度及其梯度同时为零，实际能否破对称仍依赖reward更新、采样与参数化；概率单纯形上的偏离方向不等共享网络每个动作的更新方向，更不授不坍缩或全局最优。小离散环境的跨系数稳健观察不等无调参、LLM大词表或连续动作已验证，动作数改变还会改变正则尺度。全部动作概率、系数搜索、环境交互、训练与独立质量回归都计费；需要强随机探索、动作支持变化或净收益失配时，保留已验entropy bonus、无该正则的原策略目标及可信探索schedule，以实际return而非更高“复杂度”决定采用。

<!-- source-family:SF-2025-ARXIV-2509-20509 -->

系数本身也可能需要反馈，但先区分熵正则的权重与生成时的采样温度：前者改变训练目标，后者改变采样分布。固定熵权重或围绕目标熵调节，在阶段稳定时更简单；一条受限的平均奖励 actor–critic 分支，改用近期奖励的时间自协方差估计策略适应的阻力，在波动持续时减慢熵权重退火。它改变调度器的观测量，不改变 reward 的真实性，也不是 PPO clipping 的替代。相关几何解释依赖策略近似平稳、混合与缓慢驱动；实际使用 replay 近期片段会混入旧策略，重新收集当前策略轨迹则增加成本。单个连续控制环境的五次实验不证明 LLM/PPO 更优，单调退火还可能妨碍重新探索；统计不稳或阶段变化时，应保留固定系数、目标熵反馈和独立质量对照，而非把理论路径当通用训练保证。<!-- source-family:SF-2026-ARXIV-2603-12324 --> [受限方法与证据](https://arxiv.org/html/2603.12324v1)。

## 工具轨迹中哪些位置属于Policy动作

把同一张订单改成需要查库存的任务。序列里依次出现模型的“查库存”、工具回的“库存 3 件”、模型的“放行”。若每段暂按一个位置写，actor 的动作掩码是 `[1,0,1]`。最后一项要算的是看过“库存 3 件”之后放行的概率；删掉回执再求值，前缀就变了。反过来，把三个位置全纳入策略损失，又会让模型为没有采过的库存数字负责。

多轮工具轨迹还要把“环境信息参与估值”和“哪些位置是policy自己的动作”分开。工具回执仍进入后续state，ToolEnv依据真实返回形成新观察、reward与终止信号；它们不是actor采样出的token，不能只因出现在同一序列就获得policy likelihood loss。[Agent-R1首版的受限接口](https://arxiv.org/html/2511.14460v1#S3.SS2)用action mask限定policy ratio/loss的位置，同时让给更新使用的advantage与实际action坐标对齐；仅在loss末端乘mask，并不能替代此前return/advantage和动作身份的绑定。这里不等于删掉环境span、忽略其reward或默认跳过环境时间，critic/return仍须按声明的state与终止语义单独训练。

应共同保存自产与环境span、完整prefix/behavior logprob、工具回执/状态、reward与stop、return/advantage及loss消费位置；token-vturn折扣、bootstrap和critic-mask未披时，不补首版精确GAE配方。框架的process reward支持与所测稀疏终态reward须分开：其QA实验只用格式/EM，PPO依次移除advantage对齐与loss mask、GRPO只移除loss mask，不是完整双因素或各算法独立因果。三数据集结果与单次RAG/未RL工具调用同时改变训练和交互预算，不能由EM倍率授无偏credit、工具执行正确或净速。环境token虽不进actor loss，仍消耗读入/KV、检索及actor/reference/critic计算；完整rollout、更新、reward核验与独立任务/工具行为回归都计费。轨迹身份、反馈或净质量费用不合时，保已验PPO/GRPO与明确producer mask、朴素RAG/工具策略及真实环境验证，不让格式正确或训练分数取得事实和执行安全权。<!-- source-family:SF-2025-ARXIV-2511-14460 -->

## 关键诊断指标

只看 reward mean 不足以判断 PPO 健康。至少观测：

- Policy loss、value loss 与 explained variance。
- Approximate KL to `pi_old` 和 KL to `pi_ref`。
- Clip fraction、ratio distribution。
- Reward components 与 response length。
- Advantage mean/std 和 normalization。
- Entropy、EOS rate、truncation rate。
- Rollout/update throughput 与 policy lag。

Clip fraction 持续过高可能表示 update 太大；value loss 很低也不一定好，可能是 return 构造或 mask 错误。指标必须和 sampled outputs 联合审查。

### 稳定算法之前，先验证三条更新链路

PPO 公式正确并不意味着实现真的在优化预期目标。小模型或参数高效训练中，至少有三类故障会产生相似的“不收敛”外观，却属于不同控制面：adapter 参数可能在装载、合并或重新初始化后没有进入 optimizer；低精度计算的 old/new log-prob 差可能让 importance ratio 溢出或失去解释；reward model 可能没有足够判别力，使 policy 在看似稳定的 ratio 下仍向单一行为塌缩。

因此一次 rollout→update 应分别建立三个检查点。先选有非零优势且未截平的对照样本，确认该更新的参数已进优化器，按预期出现有限梯度和实际权重变化；再以稳定精度计算并监控 ratio、KL 与 clip fraction；最后检查 reward 分布、对照样本和行为多样性。任一检查确认失败都应停止本轮更新，保存失败回执并回退最近可信 checkpoint，而不是同时调 learning rate、clip range 和 reward scale 后把原因混在一起。adapter 生命周期不可信时重新建立可训练参数身份，ratio 不可信时以 FP32 路径复算，reward 退化时则先恢复 evaluator，而非继续让 PPO 放大错误信号。

零梯度本身不够定案。若只留下订单例中 `rho=1.30` 的正优势项，屏蔽其他损失，裁剪就该给零。把优势翻成负值再测，同一比率处应该恢复纠偏；若此时目标参数仍不动，才继续查计算图、梯度累积和优化器。

这套诊断增加数值复算、canary rollout、reward whitening 校准与 rollback 存储；whitening 还可能隐藏绝对 reward 漂移，过严 gate 会降低训练吞吐。规模小、全精度路径稳定、reward 已独立验证时，标准 PPO loop 仍是更简单的基线。现有 exact-v1 证据只来自 70M–500M 模型和 250-step PPO，证明这些故障可以被分离并修复，不证明相同阈值适用于更大模型或更长训练。

<!-- source-family:SF-2026-ARXIV-2607-25091 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23565:start -->
最终 reward 相同的两条 sequential-RL 训练路径，可能因为任务顺序和早期显著特征不同而形成完全不同的 OOD goal generalization。因而 checkpoint 不能只保存最终参数与回报；训练历史还应记录 task order、feature exposure，并以 latent-policy-gradient probe 检查当前策略对哪些特征方向敏感。这里 probe 只拥有诊断 proposal，真实 OOD rollout 与反事实重训才拥有泛化判定权。

这种历史审计增加 feature basis、probe 训练和重放成本，并可能把低维相关性误当成策略因果机制。作者在百余条训练流水线和二百五十余个合成 OOD 环境上的结果只支持其特征化环境；latent policy gradient 不是实际 policy 的因果证书。probe 与真实行为不一致，或任务无法定义稳定特征基时，应回退直接 OOD rollout、counterfactual retraining 与人工 goal audit，而不是据 probe 单独调整 PPO 超参数。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23565:end -->

## PPO 没有解决 Reward correctness

PPO 只控制怎样优化给定 reward。若 Reward Model 偏好错误，PPO 可以更稳定地把错误偏好放大。

它也不保证：

- Policy 不会 reward hack。
- KL 范围内的行为都安全。
- Value model 能正确分配 token credit。
- On-policy samples 覆盖部署长尾。

因此 PPO correctness、reward correctness 和 product Evaluation 是三层不同问题。

## 与 GRPO、DPO 的边界

第 33 章 GRPO 保留 rollout、importance ratio、clipping 与 reference KL 的主线，但使用同 prompt 多个 responses 的组内 reward 统计构造 advantage，不再训练单独 critic。

代价可以先按订单题算一笔。固定 32 条等长回答，每题一组，组内独立采样，每次通过验收的概率都是 1/2。只按过与不过给分，一组 `G` 条里只有两种结果都出现时，才有[组内任务分差](./33-grpo.md#一个三样本小例子)。扣掉全过和全不过，概率是 `1 − 2 × (1/2)^G`。每组 2 条，16 组里预计有 8 组可比，含 16 条回答；每组 8 条，4 组里预计有 `4 × 127/128 ≈ 3.97` 组可比，却含 `32 × 127/128 = 31.75` 条回答。多采同一题能让更多回答有相对信号，代价是覆盖的题更少。这里数的是裁剪前可作任务对比的回答，不是独立梯度数；若同组只是复制一次采样，组再大也没有分差，若长度不同，固定条数也不再固定生成的 token 预算。

第 34 章 DPO 则使用离线 preference pairs 直接优化分类式 loss，不在 fine-tuning loop 中执行 on-policy rollout 或 value estimation。

```text
PPO   actor + critic + online rollout
GRPO  actor + grouped rollout, no learned critic
DPO   offline chosen/rejected pairs
```

## 本章在知识树中的位置

```text
RLHF reward + reference constraint
-> on-policy rollout by pi_old
-> reward / value / advantage
-> clipped policy update
-> new policy
-> repeat
```

本章负责 PPO policy mechanics。第 35 章将 actor、critic、reference、reward、optimizer 和 rollout version 放进 checkpoint/lifecycle 视角；分布式执行留给第 36～41 章。

## 从机制演进到系统设计

从标准return estimator出发，本章比较了有条件的反事实credit、privileged input与长度自适应GAE等分支；它们不是必须依次升级的一条路线。核心仍是把rollout outcome转成可核对的advantage，而不是把value estimate当成真值。结构化环境或额外观测可能减少delayed-reward ambiguity，但必须与policy可用信息和evaluation boundary分开。

额外critic容量或信息可能降低估计方差，也可能增加偏置、泄漏、额外模型状态和训练成本。因果假设不成立、value range漂移或privileged signal不可部署时，应按实际目标选择标准GAE、更保守clipping、GRPO或SFT；Reward correctness仍不由PPO本身解决。

## 自检问题

1. LLM 生成中的 state、action 和 trajectory 分别是什么？
2. Advantage 为正或为负时，policy probability 应怎样变化？
3. 什么条件下减去baseline不改变原policy-gradient期望，为什么仍不保证任意value model都能降方差？
4. `rho_t` 为什么必须使用 rollout 时的 `pi_old`？
5. Clipped objective 为什么需要同时看 `min` 与 advantage sign？
6. `pi_old` 和 `pi_ref` 分别约束什么？
7. Terminal reward 为什么产生 token credit-assignment 问题？
8. PPO-style RLHF 为什么常同时持有四类模型状态？
9. Clip fraction 与 KL 分别能诊断什么？
10. PPO 为什么无法修复错误 Reward Model？

## 小结

PPO 把 policy rollout、advantage estimation 和受限更新组织成循环。Probability ratio 连接旧数据与新 policy，clipping 限制单批样本上的过度改善，critic/value 则为 sequence reward 提供 baseline。

代价是训练状态与系统复杂度显著上升：old logprobs 必须对应实际生成策略，actor、critic、reference、reward 与 rollout 也要各自记录版本，并绑定到本次更新。PPO 提供优化稳定性机制，不提供 reward 正确性证明。

如果前缀级 value 已经有用而且成本可承受，就不必换掉 critic。只有当同一个订单问题能以合理成本采出若干候选、评分足以分辨它们时，[下一章 GRPO](33-grpo.md)的组内基准才是一条值得比较的替代路径。它省的是 critic，不是生成或核验本身。

## Review notes

- `SF-2025-ARXIV-2511-08241` — Daily2025-11-13补Nov12；writer §90 exact-v1 §3–6/AppA–F首次必要与sole R122对应有效复用，2+2+2=6，state条件pref密度/加权precision与behavior-update/trust分责gap深入。保Thm2正确Σmain/λ^-1Σpref界，不反证它；原weighted-loglikelihood/Boltz目标置换、Gaussian KL555.59/离散方差反侧、印ratio/entropy未闭、五seed统计/多人口/全费隔离。不采普遍收敛/softtrust或LLM已实现，未核全部像素/代码或复现；完整PRE/root精确碰撞/真实SAVE/fullselfread/同sole实际POST仅后到层，不预I/DAY。

- `SF-2026-ARXIV-2607-10169` — Daily2026-07-15补Jul14；2+2+3=7，exact-v1 S3–5深入必要，仅old-probability局部KL二阶位移与token自适应clip接口；保min/sign/softmax耦合、Taylor范围、边界二阶矩非完整gradient variance、非对称方向文表冲突、math-RL预算与步数非净墙钟。未核代码/复现，不授硬trust/通用稳定；真实PRE/SAVE/selfread/sole POST依后到本日canonical记录。

- SF-2025-ARXIV-2511-21934 — Daily2025-12-02补Dec1；sole R14 exact-v1 §2/3.1–3.4/Eq1–10/§4.1–4.2/Table1/直接消融必要，2+1+2=5；仅变长候选actor-v-固定critic-state输入gap深入。保MI梯度/test隔离未闭、HAPPO成熟条件与非同搜索费，不采单调/全局最优/LLM部署，未核实现或复现；PRE/SAVE/POST按本日后到事实。

- `SF-2026-ARXIV-2607-05378` — Daily2026-07-08补Jul07；exact-v1 §4–5/Table1–4/Limitations，仅summary/task终奖、token分母与后继跨度校正；保近似credit、禁压缩反退、SWE200子集及全费，不采full-trajectory等价，未核代码/复现。

- `SF-2026-ARXIV-2611-07783` — Daily2026-11-07/Nov06；精确 v1，采用 TRAINING 对应必要证据与独立 reviewer nov07_arxiv_system 亲核的完整 PRE-P，仅本 TRAIN-PPO 最小差额深入。正文保原有限条件、关键反侧、完整成本与回退；未核实现/复现，不授普遍保证。作者真实 SAVE/完整两肩与本人注自读后交该非 Source 作者实际 POST。

- `SF-2026-ARXIV-2611-07588` — Daily2026-11-07/Nov06，exact-v1 §3–5/T1–4，2+1+2=5；只 CF itemmean/residual 改变 action-reward 目标的差额深入，保 mean≠popularity、非 state-only 无偏 baseline、有限准确性反退与全 catalog 统计/训练费。root 已核必要/actual owner/完整 PRE 授窄位；作者实际 SAVE/完整两肩自读后交独立 actual POST。未核代码或复现，不授公平/稳定个性化。

- `SF-2026-ARXIV-2606-26574` — Daily2026-06-27补Jun26；[exact-v1](https://arxiv.org/html/2606.26574v1)。原2+1+2=5；readerB B54 sole必要§4–10/相关A并因A.10–11具体PG声明定点纠错，root只消费有效Source/实际Ch32 owner并核算术，writer亲读score/advantage及decision-plane/WPO完整邻接。只共同score-v-分拆优势与正state重权资格差额；保数值为共享logit分量、不是完整自由双head全向量下降证书，weighted estimand/局部实测与全费不删。范围通过，actualPOST以后到；未核代码/复现。

- `SF-2025-ARXIV-2511-14460` — Cicero，Daily2025-11-20补Nov19BJT；Agent-R1 v1 Training Powerful...，currentv2改题Unified/Modular仅字段不回填。旧完整AB/§3.2-4.3最小决定窄P/R6日界复用，writer§309正式必要前2+2+2=6→§310只S2.1–4/S3.1与旧具名决定域消费→§312另调用S4.1/2/S5/T3及仅两原生成/学习图实际像素，sole R501有限必要独核由writer完整消费。仅环境state/reward/stop→自产action身份→advantage坐标与policy ratio/loss双消费→critic-return完整接口gap深入，不删环境span/跳过环境时间/补exactGAE或criticmask。原混合web重复L编号邻接DataSage句不用于本family。Qwen2.5-3B/51200 Hotpot-2Wiki train均量/三完整dev含MusiqueOOD、NousToolEnv native/wikisearch KILT36M bge Top5；实验只稀疏format-EM，不把process图归因已测收益。PPO Musique.1552>GRPO.1485而均.3719<.3877；PPO先去adv至.3136再去loss.3022，GRPO仅去loss.3722，非全2×2/独立GRPOadv，RAG.1328/BaseTool.0847非同训练/全调用预算。optimizer/steps/LR/KL/gamma-GAEλ/采样-group-B/seq-envcap/HWprecision/seedCI/fullwall-$ ND。全data/env/检索失败/actor-ref-critic/环境span驻留/mask-return-rollout更新/独立真实任务工具回归费保，未全工具例/源码/后版/新RL，不授无偏/部署安全/净E2E或复现。完整PRE/SAVE/fullselfread/sole实际POST仅后到真实层，不预签。

- `SF-2026-ARXIV-2610-40726` — Daily2026-11-03窗Nov2；[exact-v1](https://arxiv.org/html/2610.40726v1)§3–5/C.1/G.3–4必要，2+2+2=6。sole reader R14 Source/R25 actualowner通过，root授SPPO后/POISE前两段及本注。只采group bootstrap→calibration gate→singleton GAE及pending任务边界；保合件消融/有限预算/全费，不授收敛。未核代码或复现；actualPOST待本日REVIEW，不预DAY。

- `SF-2026-ARXIV-2606-23932` — Jun25补Jun24；消费sole reader R15唯一必要exact-v1 Source，2+1+2=5，actual Ch32 clip与KL相邻正文差额深入，仅fixed rollout/advantage、off-kink、detach有符号β的当前点梯度身份。保非等值objective/非非负analytic KL、Gaussian baseline与sampled项归因差和全部费用；未核实现/复现。reader R21限定逐字PRE通过，root授sampled logratio后指定窄位；作者真实SAVE/完整自读后，reader R22实际新增/直接两侧/本人note POST通过，窄位已释放，不授DAY。

- `SF-2026-ARXIV-2606-20411` — Jun20补Jun19；exact-v1 §3/Prop1/3.1、§4/T1/F4–5/6/8.1–3，原5分具体history/action-v-environment残差深入。保完整history/support唯一性与有限LSTM/latent近似、recurrent/B/n消融和样本非总费；仅有限离散RL，不授LLM/连续动作泛化，未核代码/复现，SAVE/POST以后到。

- `SF-2025-ARXIV-2510-13551` — Banach，Daily2025-10-17补Oct16；writer exact-v1 §3–5与Hegel R35必要复用，2+2+2=6，仅token producer/可训policy与loss支持差额深入。保同tokenizer两Llama7B/p=.5交替、junior未mask非无偏seniorPG/作者承认需mask、GSM8K两rollout一epoch/QLoRA16/BF16-4bit/256out512ctx、39→33反退与双驻留全费；未核实现/真人理解或复现，不授通用安全，完整PRE/SAVE/自读/solePOST据canonical。

- `SF-2025-ARXIV-2510-13060` — Banach，Daily2025-10-17补Oct16；Hegel R17 exact-v1 PDF pp1–9/11–16唯一必要复用，2+1+2=5，仅正则NE/比较目标与feedback-oracle条件差额深入。保matrix iid次高斯/knownfeature精确线性/有界、SOMG有限H奖励转移/Markov有限动作/NE约束、beta>0与beta0非同目标、双查询及全费；未采p10全部算法或B/C全proof、未核实现/LLM实验，不授通用selfplay最优，完整PRE/SAVE/自读/solePOST据canonical。

- `SF-2025-ARXIV-2510-12312` — Herschel，Daily2025-10-16补Oct15；消费Cicero R36 exact-v1 §4–6/7首次必要，2+2+2=6，仅joint representation/实际policy及局部误差utility差额。保Th1有限S/A/fullsupport/exactargsup、worldmodel额外Lipschitz/support、ALE sticky.3/NOOP60/128env×8、DreamSPI median反退及全部环境/aux/训练费，不授普遍monotonic/规划或物理安全。未第二Methods/代码/复现；PRE/SAVE/selfread/solePOST只canonical实际层。

- `SF-2025-ARXIV-2510-06149` — Cicero，Daily2025-10-09补Oct08BJT；[Implicit Average-Reward TD exact-v1](https://arxiv.org/html/2510.06149v1)R218唯一必要§2–6/Alg1/3.1闭式/§4条件定理/AppB1全/D1–3一次采用，2+1+2=5，仅双估计量局部implicit自项/有效步长consumer深入。保fixedpolicyfinitechain/linear/mixing/投影条件、常β残差、Eq5缺β与projection/oraclefeature口径、大步loss仍增和全费，不采全proof认证/任意deepRL或tail安全。未核AppC全有限时proof/图像素/实现/复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05996` — Cicero，Daily2025-10-09补Oct08BJT；[Discounted Empowerment exact-v1](https://arxiv.org/html/2510.05996v1)R150唯一首次必要§3–5/AppA全设置/AppB完整决定域一次采用，2+1+2=5，intrinsic预训/固定P换reward与容量两消费者差额深入。保逐horizon各max、随机channel非uniform、KL中心非policy最快适配、stochastic实用5-step/观测与算法预算差及全费，不采主policy通用最优、安全/高维可扩展或LLM能力。未核图像素/引用定理全再证/代码或复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05446` — Cicero，Daily2025-10-09补Oct08BJT；[Prior-Aligned Meta-RL exact-v1](https://arxiv.org/html/2510.05446v1)A74首次必要§2–6/C及D1直接陈述、R124独核一次采用，2+1+2=5，跨任务Q先验/估计噪声与协方差消费差额深入。保逐点rank/有界Q与Gaussian支持、未知噪声/PSD及索引/模拟M与K冲突和全费，不采general rate、完整recipe或真实推荐收益；§5.2方向误读已撤，不指控原文相反。未核全proof/图像素/代码或复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-03817` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R79首次exact-v1 S3–6/A全推导/B伪码/C/D1/D4–6必要。只categorical KL-ball proposal投影与raw回归/稀疏表示分责；保raw KL.685/projected.05反例、A1 topK排序反例、A2同mask/同mass/qmin、mainEq4/App10和伪码未闭、逐prefix非全轨迹、T4反退及controlled256token最高+54.2%/全部费。不授raw-update硬界、通用稳定/免费，未核代码/全曲线/像素或复现；root R84实际owner/原稿整体PRE直接窄授，作者真实SAVE/fullselfread后root R86唯一actualPOST通过，指定窄位即时释放；仅同步既成末态，不预DAY。

- `SF-2025-ARXIV-2510-02590` — Meitner，Daily2025-10-07补Oct06；[MINTO exact-v1](https://arxiv.org/html/2510.02590v1)§3–6/A/BAlg1–4/C1–4/Listing1与直接Dcaption必要，2+1+2=5，current/lagged bootstrap与action/quantile消费者差额深入。保stopgrad/负偏与探索、tabular非neural/PPO保证、14/15与seed人口及DMC反侧/全费，不采免费或通用收敛/净速；未核全部像素/外部实现/复现。PRE/SAVE/POST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-01656` — Hilbert，Daily2025-10-04补Oct03；AsyPPO exact-v1 §3/Alg1/4–5/Limit/AppB/C1–2/D必要，2+2+2=6，每prompt内response分片与低σ advantage/高σ entropy双loss筛选gap深入。保摘要非实现、mean-GAE/old ratio与critic先拟、σ非校准/因果、单family/seed42/peak与配置差别、40%文字反侧/表差额和全部训练费；不授无偏/稳定/安全或生产净速。未核代码/全部图像素/复现；PRE/POST只按唯一reader实际记录同步。

- `SF-2025-ARXIV-2510-01161`：Daily2025-10-03补Oct02；[M2PO exact-v1](https://arxiv.org/html/2510.01161v1#S5)，2+2+3=7。只采batch内向外token的平方log-ratio筛除与全response-token归一化；保全支持ratio有界额外条件、受控stale-k、八基准同集选点及全部费用，不授E[rho²]约束、无偏、生产异步/任意陈旧稳定或净加速。未核代码/复现；Kuhn R2日期/R3必要、实际owner及整体PRE通过，Locke真实SAVE与fullselfread，Kuhn R6唯一actualPOST通过，窄位释放，不预签DAY。

- `SF-2026-ARXIV-2606-11025` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.11025v1)§2–4/E/F，2+1+2=5。只同state等正covariance Gaussian KL与ratio-sign mask分责；保E方向heuristic/预测未验证、当前mask非hardprojection、质量/全费反侧，不采普遍monotonic或variancefree。未核实现/复现；reader§43必要/actualowner/唯一PRE通过，root窄授后作者真实保存，reader§46唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预签日级。

- `SF-2026-ARXIV-2606-10968` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10968v1)§3–4/D，2+1+3=6。只weighted token+prefix divergence双额度，保TopK-TV下界非full保证、initialslack/correction/后部松界、整responseδb与bestvalidation及全费，不采无条件monotonic/hardcap。未核实现/复现；reader§44必要/actualowner/唯一PRE通过，root窄授后作者真实保存，reader§47唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预签日级。

- `SF-2025-ARXIV-2509-20509` — Socrates，Daily2025-09-27补Sep26；[CDPO exact-v1](https://arxiv.org/html/2509.20509v1) S3.2/4–7/A与B有限必要，2+1+2=5。作者25→Helmholtz R24一次actual必要通过；仅entropy×disequilibrium目标/完整productrule接口，保uniform零梯度、共享theta/尺度/动作支持、有限离散任务/三seed跨系数聚合及全部费用/原探索退路，不授LLM、连续action、无调参或必不collapse。未核全部像素/外部代码或复现。作者32原三项/完整侧组经R31整体纯PRE，root本轮fresh独立新窄授；作者41原技术稿真实保存/完整自读，Helmholtz R36唯一actualPOST通过，I6生效/指定窄位即时释放；本尾仅行政同步既成，不第三Source/PRE/POST。

- `SF-2026-ARXIV-2606-00395`：2+2+2=6；exact-v1 §3–5/Eq1–8/T1–2必要；rollout预测/训练current重放/下轮predictor分责，保bounded soft-route条件与局部反退，不签硬top-k/PPO无偏或全prefix/KV一致。未核实现或复现。独立Source/owner/逐字PRE通过，root实际保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2026-ARXIV-2610-29999` — Daily2026-10-23，Oct22公开；SOURCE_MODEL5.md Q3必要exact-v1/actual owner及逐字PRE经独立oct23_live_org通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_org已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-25957` — Daily2026-10-21窗Oct20；exact-v1 §3–4/Limit/A2.3–4/A3必要，2+1+2=5。保字符串非真实state、fixedL条件/invalid首错后、不同分母/单seed及全部费用，未核代码/复现。core B-R8必要Source/actualowner/完整PRE原样通过，root既授VAC完整段后/Final-only标题前原单段/本人注；作者已真实保存并完整自读新增/完整直接两侧及本人注，core B-R15唯一非writer actualPOST已通过，窄位生效释放；仅行政同步既成事实，不第三核。未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2605-29782` — Daily2026-05-30补May29，2+2+3=7；必要exact-v1方法/保证/关键对照由唯一reader R26实际核，作者完整消费不第三抓，具体采用域见本日SUP A16。仅同题prefix/数字抽象估值producer，保pool隔离/零距未闭、1/MD非概率、MC20非真值/actor反退和全费，不授无偏/自动bias下降；未核Mayv1实现或复现。reader R17日期/R30 owner/逐字PRE通过，root授本单段+本人注，作者实际保存后，指定非writer reader R32已真实完整新增/直接两侧/本人注POST通过，窄位生效释放；本次仅行政同步既成事实，不重复Source/POST。

- `SF-2026-ARXIV-2605-29860` — Daily2026-05-30补May29，2+2+2=6；精确v1 §4–8/Eq6–9/T1/AppA/B必要Source，具体termination/目标边界深入，原件及反侧见本日SUP A9。保false-stop、mode-gap非错步oracle、mask非停采样及完整费用，不采错误aggregate或通用节费；未核代码/复现。reader R12日期/R18必要Source/owner/逐字PRE通过，root授本单段及本人注，作者保存后唯一非writer reader R20已实际读完整新增/完整直接两侧/本人注，真实POST通过，窄位释放；仅行政同步，不预DAY。

- `SF-2026-ARXIV-2605-12070` — Daily05-14补May13；exactv1 §3–6/B/H必要，3+2+2=7。只采historical training density/behavior分责、三精确恢复路线与proxy分解语义，保EWMA/reset启发式、mask/clip耦合、resource-ratio反退与完整费用；不授无偏或生产普遍收益，未核实现/复现。root实际必要Source/owner/A10逐字PRE已通过并授本单段/独立marker/本人注窄位；作者实际保存，非writer actualPOST待，不预支整合或DAY。 截至后续有效结论：root R6已实际非writer完整新正文/直接两侧/本人注POST通过，窄位释放；此前待核仅过程时态，本注只行政同步，不授DAY。

- `SF-2026-ARXIV-2605-07579` — Daily2026-05-12补May11，POISE exact-v1必要§2–5/8/Alg1/B4–5，2+2+3=7。只采actor内部cross-rollout probe及冻结/更新时序，保独立性仅raw scorefunction、clipping/length/multiepoch不继承、batch/step/rollout混杂和4B反退；hooks/buffer/完整采样训练全费，未核代码/复现。reader Source/actual owner/逐字PRE通过，root单段窄授后保存，actual非writer POST待执行。 截至本轮后续有效结论：本项独立reader已实际完整新增/直接两侧/本人注非writer POST通过，root已接纳并释放指定窄位；此前“待”仅过程时态，本次纯行政同步、不重Source/正文、不预授DAY。

- `SF-2026-ARXIV-2605-00347` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00347v1)，2+2+2=6，具体gap深入。必要Source/date/反侧见唯一SUP A20/R38；root C20实际owner完整邻接/逐字PRE通过，授单段与本人注。数学/实验边界及全费近正文，不授完整配方、普遍性能或安全；作者已保存，root C21非writer实际正文/完整局部及本人注POST通过，窄lease释放，不预签DAY；未核实现/复现。

- `SF-2026-ARXIV-2603-12324` — Daily `2026-03-17`补03/16自然日；[exact-v1](https://arxiv.org/html/2603.12324v1) §2–5/Appendix A–B/Eq4–9/Algorithm1，2+1+2=5，近期reward时间自协方差调节熵系数观测量差额深入。root必要原证/实际owner及逐字一段PRE经resume_review17_18独核通过，resume_mar17不重复原证，仅顺读实际Ch32 278–350完整局部后依root窄锁落实。平均奖励ASAC/平稳混合慢驱动、replay偏差、五次单环境而非LLM/PPO、总成本/原系数回退近文；非writer resume_review17_18实际Ch32 310–347完整局部邻接及449–461本人455注回对已核PRE/必要Source，局部POST通过；更新本人注后最终定点回读待核，不授DAY、一般最优、artifact核验或复现。

- `SF-2026-ARXIV-2601-16175` — Daily `2026-01-24`补查；[Learning to Discover at Test Time exact-v1](https://arxiv.org/html/2601.16175v1) §3/4.2/4.5，method与matched-sampling/无复用反侧。2+2+3=7，采用single-best artifact与期望policy return分责、adaptive entropic与max-child复用的条件目标；仅GPU kernel例证，不展开Science。50×512=25600，不采Fig4错分母256000；sampler/learner与总compute分账、可信reward及beta失效近文。root必要原证及actual Ch32 opening PRE通过授窄锁；作者实际正文/完整邻接/自身末注顺读，root非写入者实际35–74邻接与自身末注447 POST通过，窄锁释放，不授日级。未核artifact/复现。

- `SF-2026-ARXIV-2601-07320` — Daily `2026-01-14`；[SAE exact-v1](https://arxiv.org/html/2601.07320v1) §3–5必要完整读；Eq5–10、Table1、§5.3.2/3与uniform theorem假设仅采用受限边界，非全附录证明。2+1+2=5，sampled-token概率二值trace gate相对固定GAE/连续entropy-time的字段差额深入。γ1/terminalbinary、flat单critic/逐token更新、低prob非语义/因果、uniform bound非动态保证、32×端点reference近似与AMC负侧/不同更新步数/全费保留近正文。root实际必要源与actual owner PRE通过授一短段窄锁；作者新正文与完整局部邻接已实际顺读，peer非writer实际新101/完整75–117/自身443注POST PASS，root采纳释放窄锁；未核artifact/复现，不授日级Gate。

- `SF-2026-ARXIV-2602-16165` — Daily `2026-02-20`；[HiPER exact-v1](https://arxiv.org/html/2602.16165v1) Eq6–15/Th4.2–4.3、§5.3–5.4与AppA.3/C/D1–D2有限条件。2+2+2=6，segment boundary换value head的credit接口差额深入；advantage variance非完整gradient variance、critic误差/KEEP penalty/样本效率非wallclock保留近正文。root必要source/actual owner PRE通过授一段窄锁；作者正文/完整邻接已顺读，root实际正文/完整邻接/末注非作者POST通过，窄锁释放，未核实现或复现，非日级Gate。

- Daily 2026-03-07：[CPPO exact-v1](https://arxiv.org/html/2603.04790v1) §3.1–3.3、AppendixA与§4.2–4.3。conditional Gaussian update与marginal flow蒸馏分责，全期望identity不证明clip等价；Isaac八任务五seed、Ant 1kepochs的4.68/8.05/9.31min与拟合代价保留，不采用免费PPO/通用LLM保证。root已实际核必要原文、两段正文及邻接，非作者POST通过；未复现实验。

- `SF-2026-ARXIV-2604-22981`（Status: Experimental）：exact-v1 支持在 Bradley–Terry 目标上加入 MC/TD temporal coherence，使 prefix 输出逼近 policy-distribution-dependent 的条件期望；不证明中间值具有过程正确性或因果归因。https://arxiv.org/abs/2604.22981v1

- SPPO（prompt-level scalar Critic；Status: Experimental）: https://arxiv.org/abs/2604.08865

本章完整展开 policy gradient、value/GAE、importance ratio、clipped objective 的正负 advantage 小例子，并区分 `pi_old` 与 `pi_ref`。Reward Model pipeline 属于第 31 章；GRPO 和 DPO 只在后续章节对比其替换部分。

Primary-source 校验入口：

- John Schulman et al., "High-Dimensional Continuous Control Using Generalized Advantage Estimation", 2015: https://arxiv.org/abs/1506.02438
- John Schulman et al., "Proximal Policy Optimization Algorithms", 2017: https://arxiv.org/abs/1707.06347
- Long Ouyang et al., "Training language models to follow instructions with human feedback", 2022: https://arxiv.org/abs/2203.02155
- Counterfactual Shapley Credit Assignment（Status: Experimental；要求可冻结 exogenous noise 的 structural causal environment）:
  https://arxiv.org/abs/2607.16999v1

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-BPCO-CRITIC:start -->
- `SF-2026-BPCO-CRITIC` — Daily `2026-08-25`；primary `arXiv:2608.23566v1`；Books review `books-review:SF-2026-BPCO-CRITIC`。

  **已吸收的语义增量：** 新增 value range、unbiased target、raw advantage、length-adaptive GAE 与 privileged critic input 的条件链，并保留实验边界。
<!-- daily-books-trace:SF-2026-BPCO-CRITIC:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-16999:start -->
- `SF-2026-ARXIV-2607-16999` — Daily `2026-07-19`；primary `arXiv:2607.16999v1`；Books review `books-review:SF-2026-ARXIV-2607-16999`。

  **已吸收的语义增量：** 新增证据边界：Given a structural causal environment and baseline policy, matched-noise counterfactual coalitions estimate per-action Shapley contributions, redistribute delayed return into per-step rewards and feed PPO with an explicit causal-credit branch. 该 delta 已进入 `books/part-04-training-system/32-ppo.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-16999:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-25091:start -->
- `SF-2026-ARXIV-2607-25091` — Daily `2026-07-29`；primary `arXiv:2607.25091v1`；正文锚点“稳定算法之前，先验证三条更新链路”。
  证据限 70M–500M 模型与 250-step PPO，支持区分 adapter 可训练性、ratio 数值与 reward 判别三类故障，不给出大规模训练的通用阈值。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25091:end -->

- `SF-2026-ARXIV-2603-10219` — Daily `2026-03-13`补查；[exact-v1](https://arxiv.org/html/2603.10219v1) §1、连续算法、Lemma7与Appendix D。2+1+2=5；root非准备者实际独核采用的多动作相对logit漂移、合法三动作例、两动作正漂移和未证明离散近似边界，Ch32具体差额/PRE通过。两段融入policy-gradient方差与baseline交接；不采用整套上下界为离散PPO保证，未核artifact或复现。mar13_supplement非writer实际新增、完整局部邻接与本人末注POST通过，root实际回读、同步并释放窄锁，不授日级验收。

- `SF-2026-ARXIV-2603-07927` — Daily `2026-03-11`补查；[SWE-Fuse exact-v1](https://arxiv.org/html/2603.07927v1) 必要94–192/242–280/405–494（§5仅header）。2+2+2=6，数据泄漏/clip身份边界与actual owner差额深入；Ch27数据责任已有，不双owner新增。review_mar11_continue实际必要Source/Ch32 owner及逐字PRE通过，root授原276完整后单段+本人末注窄锁；作者实际204–321完整局部与Ch31/33交接已读，新增已写。Current entropy/sign、退化minmax/梯度guard未补、非参数硬界、因果与test权限、全费用与固定clip/独立audit退路近文；review_mar11_continue非writer实际完整正文/邻接与本人注POST通过，窄锁已由root确认释放，不授DAY、artifact核验或复现。

- `SF-2026-ARXIV-2603-17685` — [FMER exact-v1](https://arxiv.org/html/2603.17685v1)必要§3–5/Eqs4–20/Alg1/T1–5与A1–3/B/C/D，current [v3受影响entropy/ESS](https://arxiv.org/html/2603.17685v3)§4.2–4.3/B4–6定点。仅候选加权CFM回归与交互Top1分责；保Gaussian-path ELBO→部署ODE桥、真实flow/OT人口和ESS非硬KL隔离、质量反退、solver/critic/trace及全费用。不采严格entropy/单调改进/全域trustregion、离散LLM替代或物理安全，未核代码/全部曲线像素/复现。

- SF-2026-ARXIV-2603-23355 exact-v1 §4–5/Eq2–3/Alg1/T1/F3–9+A/C/D/E必要范围；只采用独立定义的logit Q/V trajectory residual与FIFO重复求值更新合同，初始zero仅同参数，不采两shaping转换/Bellman等价桥、Eq4遗漏value梯度完整recipe、唯一定理/全局optimum或4.3x全费；保β/negative/reset与任务反退、预算/评估人口及全费用，未核实现/复现。

- [Android Coach v1](https://arxiv.org/html/2604.07277v1) §3.2–3.4/Eq2–4、§4.1–4.3、A1/A2与D：深入审阅，仅采用已观察state候选重采/Q代理及独立LOO baseline边界；不采通用真实梯度无偏/方差下降或端到端1.4x，8A10080GB/BF16/受限GUI作者评价。必要证据、逐字正文与实际写后独立复核通过；未核代码或复现。<!-- source-family:SF-2026-ARXIV-2604-07277 -->

- `SF-2026-ARXIV-2604-10701` — Apr15 来源补查（Apr14 自然日）；[GenAC exact-v1](https://arxiv.org/html/2604.10701v1) §5.1–5.2/§6.1–6.3、AppB Alg1/T5、AppC T7：6分具体缺口深入，只采用生成式估值×policy能力hint、分段prefix/state/return广播合同与校准成本边界，不采用TC0/P真实LLM普遍障碍、faithful解释或因果信用保证。Qwen3/DeepScaleR数学、MCcontinuation标签及10seed近似实验限定；A10080GB节点的GPU数量/precision未披露，2.1倍FLOPs是有prefix复用假设的估算，非实测wallclock/全预训练成本。root实际必要Source/日期/owner/PRE与正文完整局部邻接/本人注非writer POST通过，作者已读回同步注，窄锁释放；未核代码或复现。

- SF-2026-ARXIV-2604-14698 — Daily2026-04-18补Apr17；[MFPO exact-v1](https://arxiv.org/html/2604.14698v1) §4.1–4.4/Eq9–30/5.1–5.2/T1、§8.4/§10T2，2+2+2=6。平均divergence近似density/双SNIS与随机ESS不继承精确/最优证明，finiteT/critic rerank/全费用和Gaussian反侧近文。必要Source/root独核及date有效，作者actual owner，root逐字PRE通过；限定保存，root实际正文/完整邻接/本人注POST通过，窄lease已释放；未复现。

- `SF-2026-ARXIV-2604-18578` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.18578v1)fresh必要Source与root互斥actual owner/PRE有效，原分6，具体接口差额必要深入。只采用上述限定机制，保近文反侧/全费与原回退，不授普遍质量、分布等价、安全或SLO。root逐字PRE通过授本窄lease；作者实际保存并顺读完整邻接，root实际非writer新单段/完整前后/本人注POST通过，窄lease释放；作者仅行政同步并实际读回，未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2505-00663` — Noether，Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00663v1)必要§2/4–7、A.2/Algorithm1、B.1–2/C.3与限制，Ohm131实际Source/2+1+2=5、132唯一TRAIN-PPO/Ch32具体差额通过；仅取连续可微密度的action-gradient输运→局部参数投影分支。不照录W2/TD/指数冲突公式，不采一般policy/完整Fisher实现、有限步单调或离散LLM保证；保坍缩、target/预算混杂、反退及全部费用。未核代码/曲线像素或复现，AI for Science应用不采用；Ohm136逐字PRE通过，root已实际读稿/当前完整两侧及末注并授本指定单段/本人注；作者已保存，已完整self-read新增/完整两侧/本人注，Ohm141已实际非writer完整新增/完整两侧/本人注POST通过，按root最新一次POST即生效规则，本指定窄位已生效释放；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2506-22401` — Boyle，Daily2025-07-01补Jun30；[exact-v1](https://arxiv.org/html/2506.22401v1)§2.1、§3.1–3.2/Eq13–22/Alg1/Assumptions1–3、B.3/Assumptions4–7/Theorem2，2+1+2=5，仅乐观Q与数据约束探索的有限理论接口差额深入。root为原件请求者/研究者，Boyle§86实际非请求者必要原域/反侧及当前owner校准通过；不采任意函数类、交替神经梯度的regret或总时间保证，保辅助回归/全费用/原value回归退路。未核全证明、代码或复现；root明确授本单段与本人注窄位，Boyle实际保存并完整self-read，root本日§74已实际完整新增/完整两侧/本人注非writer POST通过，接纳实际整合并释放指定位置；本注只同步既成事实，非DAY。

- `SF-2025-ARXIV-2507-06892` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.06892v1)§2.2/3/4.1/4.3/4.4/A/C/Tables1–8必要，current/v3具名4.3与caption差额限定，2+2+2=6。只采行为比率/双KL与清buffer/fresh/reset的stagehandoff，不采未闭完整loss/Vtrace配方、占用校正/知识保持或30–450倍净费；保局部反退、T/7B与图/模板口径问题。未看图像素/核代码/复现，handoffidentity/退路为项目推导；必要Source/逐字PRE已Newton87/88通过，root已协调本指定单段/独立marker/本人注；已按批准稿实际保存，作者已实际完整顺读新增/完整直接两侧/本人注，限定两层diff-check通过；Newton93已实际完整新增/完整直接两侧/本人注非writer POST通过，按已协调规则生效并释放指定窄位；本注仅同步既成事实，不代整日DAY。

- `SF-2026-ARXIV-2605-13554` — Daily2026-05-15补May14；[exact-v1](https://arxiv.org/html/2605.13554v1)§2–4/Alg1/Eqs1–9/T2/B/D及Limit必要域，readerR67独核、2+1+3=6/contrastive advantage producer具体差额深入。保same-batch hindsight/goal先验、负L2非校准occupancy、连续MC反侧、更新次序/negative-set未闭与H100/搜索重复全费；不授critic-free、硬trust-region/单调改善或普遍省费，未核实现/复现。

- `SF-2026-ARXIV-2605-14423` — [exact-v1](https://arxiv.org/pdf/2605.14423v1)正文§3–7/Al1/Eq5–12/Ass1–5/Th1必要域，2+2+2=6；root R153首读、作者A159另一人核。只共享critic子空间/本地head与actor、原链/伴随reset链分责；保全policy线性/覆盖混合条件、L=K²和非线性PPO不同权限及全部采样/通信费，不授K倍墙钟、全局最优或行为保持。未核全部证明/实现/复现。

- `SF-2025-ARXIV-2509-06863` — Darwin继任Godel，Daily2025-09-10补Sep9；Bacon§28独立[floq exact-v1](https://arxiv.org/html/2509.06863v1)§3–6/T1/B完整算法与调参、A必要反侧单元，作者直接复用有效原证并实际Ch32 owner/两侧对读，2+1+2=5，具体gap深入。仅target-flow TD制造/随机插值监督与另蒸馏mean-Q双估值接口；保moving-input/collapse、noise/time支持、积分非单调、公式/算法时间歧义和多噪声×K/蒸馏/策略全费，不授真实分布、无偏PG/所有task胜出或墙钟保证。未核全部50任务表/像素/实现或复现；Bacon§28 Source/正式评分/唯一Ch32小gap、§30逐字PRE已过，root已新授本原一段/独立marker/本人note精确位；已按原稿真实保存，Bacon§34一次真实非writer完整新增/完整直接两侧/本人注/限定差额POST通过，本指定窄位即时生效释放；本注仅行政同步既成事实，不等root第三读，不预日级。

- `SF-2025-ARXIV-2509-09675` — Carson，Daily2025-09-13补Sep12；[exact-v1](https://arxiv.org/html/2509.09675v1)旧14条件理论反侧复用，R3实际§3/§4/T1–4/A设置与Zeno24必要Source/正式2+2+2=6/唯一TRAIN-PPO gap通过；仅多head子样本分歧与actor novelty的探索信号接口，不授一般calibration、posterior/pseudocount或单调/净加速。保cap实际条件、任务反退与全费用/原critic退路；未看曲线像素、核实现或复现。Zeno26逐字PRE通过，root本次新授本原一段/独立marker/本人注，现已实际保存；Zeno39已一次实际nonwriter完整新增/完整直接两侧/本人注/限定差额POST通过，本指定窄位按root授权实际整合生效释放；仅同步既成事实，不第三读或预DAY。

- `SF-2026-ARXIV-2605-27788` — Daily2026-05-29补May28；精确v1必要方法/评价/反侧与实际owner差额见SUP_SOURCES A7。root必要Source与具体完整邻接通过并授本窄写＋本人注；作者已保存，root已实际完整新增、完整直接两侧与本人注唯一非writer POST通过，窄位释放；不预DAY。仅采正文限定机制，未核无关附件/代码或复现实验。

- `SF-2025-ARXIV-2510-02148` — Hilbert，Daily2025-10-04补Oct03BJT；[PGG exact-v1](https://arxiv.org/html/2510.02148v1)A333唯一首必要§3–9/E1–10/Alg1/A/B T1–2，R361另一角色关键消项/归一与表格反退采用，2+1+2=5。仅state-conditioned/null powered-product策略与训练/部署gamma、normalizer/advantage消费差额；保逐state同guided A条件、近似critic非自动消项、gamma1非另训PPO、表中局部反退/CI人口与双branch全部费，不采完整recipe、普遍稳定/控制安全或净加速。未核曲线像素/实际CleanRL版本源码或复现；整体PRE/真实SAVE/selfread/唯一POST只本日canonical实际层，本注不预签。

- `SF-2026-ARXIV-2610-31820` — Daily2026-10-27，exact-v1§2–4/Limitations/AppA/C必要，2+2+2=6，terminalcorrectness下critic-confidence同target及actor不变复用差额深入。保gamma1/samepolicy-grader/shape可见性、有限拟合非calibration保证、GRPO额外训练/N8成本和相对长度回读非真实早停，不授所有critic免费/概率正确/域移可靠。未核代码/复现；实际独核/写后以本日REVIEW为准。

- `SF-2026-ARXIV-2606-18183` — Daily2026-06-18补Jun17；exact18183v1，消费sole§129必要2–4/定理假设/J。只longrunΓ-v-A几何/finiteweak-v-path/fullGaussian资格，奇异Γ因子不是任意principal sqrt。n5/8、d2、1024independent runs/α1e−3/两MRP与独立TD/SDE empiricalquantiles非policy改进，hardware/precision/全wall未披，全费；未核artifact/复现，原5不变，sole§136完整PRE通过，实际SAVE/selfread，待sole实际POST。

- `SF-2026-ARXIV-2610-35518` — Daily2026-10-28；exact-v1§3.3–3.4/4.1/4.3–4.4/Limits，2+2+2=6，只head-globalclip/backbone耦合与rollout前DAPS的critic生产消费链；不计成熟GAE/CISPO/分学习率本身。保clip1/10末loss近、coverage同时改数据量、budget内bestcheckpoint、critic额外27–40%wall/未全系统RL多seed与非agentic范围，positive-floor与全部费用/旧group路径。不授单纯调clip普遍更优、critic真难度或复现。原必要/本轮日期、actualowner与两个完整自然段PRE已过；root已授本窄位。实际SAVE/POST以后到本日MODEL_REVIEW/REVIEW为准。

- `SF-2026-ARXIV-2611-02160` — Daily2026-11-04（Nov03BJT）；[Value Forcing exact-v1](https://arxiv.org/html/2611.02160v1) §3–7核心、A1完整proof、A2自洽假设与V-minimizer、B/D必要控制/资源，2+1+2=5。作者首次必要/actualowner见RESEARCH E53，root完整消费并实读flow critic与MINTO两肩后授原短稿；仅同噪声级Bellman的独立Gaussian校正及路径微分监督，不把算子收缩给neural/PPO，不采用未全核A2完整expectile最优性证明。保reward缩放、candidate actor与4固定state人口、不同train/eval K/M/积分和全费，硬件/dtype/总墙钟未披；未核实现或复现。作者实际SAVE并完整新增/前后整肩/本人注自读，实际POST待root，不预I/DAY。

- `SF-2026-ARXIV-2611-02455` — Daily2026-11-04（Nov03BJT）；[RLiD exact-v1](https://arxiv.org/html/2611.02455v1)，2+2+2=6。`nov04_source_slice`唯一首次必要§2–4.1、§5协议/决定性反侧、§6.2必要及AppendixA完整proof；root actualowner与本最小稿逐字PRE后仅授此段与本人注。仅同action表述score的条件零均值方差与temporal优势误差分责；保参数无关parser/可微支持与有限二阶矩、reward/adv仅经动作依赖、理由回写history破条件、新menuhead与tokenmean/clippedPPO不继承同policy恒等。匹配控制中label校准承担大差额、ARC质量反退与固定policy小训练增益预注册未复现均留本日canonical；score二阶矩不是PPO训练方差或因果credit。菜单/反馈memory、compiler、LoRA/rollout、蒸馏/评测及搜索全费，不拼sharedhost与exclusive计时/不同eval计费。未核全部附录、代码或复现。实际SAVE及完整新增/直接两肩/本人注自读后交root唯一POST，不预I/DAY。

- SF-2025-ARXIV-2511-03695 — Faraday，Daily2025-11-07补Nov06；BAQ exact-v1 §1–6/Eq1–10/Alg1/T1–2、AppendixA/B必要，2+1+2=5，TRAIN-PPO具体gap加深。仅BC距离控制replay抽取与TD/value权重分责，不冒density/confidence或自动退火；保净p*w人口/非原PPO无偏、任务反退/去ensemble/全费。不授普遍可靠、安全或净训练速度，未核图像素/JAX代码/训练或复现；sole完整PRE/root精确位/实际SAVE/fullselfread/同solePOST只后到canonical真实层，不预签。

- SF-2026-ARXIV-2606-25451，Daily2026-06-26补Jun25；exact-v1§3–4/T1/Fig1–3/Limit/AppA.1完整证明，2+1+2=5，prefixsurrogate实际gap深入。只MCprob→gk信用接口，保inversepass1fit、terminal主导/非无偏、iidcontinuation与alpha条件、单stepclipinactive/异预算/单seed/所有费，不采futurev2、精确reachability/clip稳定或Agent普胜；未核代码/复现。

- `SF-2025-ARXIV-2511-07312` — Daily2025-11-12补Nov11；Stratego exact-v1§2–4/D1–7/J1–2/K必要writer首次与sole R351独核，2+2+2=6，仅正则/更新尺度联动及训练共享参数-v-测试局部tabular更新接口gap深入。July评估/Aug公开demo为早活动，Nov11只首次arXiv书面报告事件，不冒全球展示/机制first或2026Nature后版；保selfplaybelief非真实对手posterior、D5符号未闭、adv筛选/100-v-200规则、20局非iid/40局到场人口、最终run非全探索费/估租价非同质量成本比和单H100平均1.26s非SLO。未核图像素/作者code/仿真运行或人类逐局复现；不采全网Nash/普遍superhuman与无损净速，全文PRE/窄SAVE/fullselfread/sole实际POST仅本日后到层。

- `SF-2025-ARXIV-2511-13103` — Popper，Daily2025-11-19补Nov18BJT；STACCA exact-v1 E12–14最小三独立调用→停→事前2+1+2=5/R201，受限II-A定义/III-B-C/Alg1/IV-B信用文字与Fig4两reward/legend，R204标准/唯一TRAIN-PPO gap与公告通过。仅同step固定其它action、一阶分支r/nextstate经共同V生产policy加权baseline的surrogate深入，保transition权限/噪声耦合未闭、V误差/归一化联合改变与全部分支/critic费；不采Science应用效果/完整meanfield、真实因果/无偏/净速。writer正式II-A附带应用式已见但未采用，reader更窄；未全环境/泛化/源码/运行，不将当前v2替v1。完整PRE/实际SAVE自读/sole磁盘POST以后到真实层，不预签。
- `SF-2026-ARXIV-2607-02288` — Daily2026-07-04补Jul03；2+1+2=5，消费root R46首次必要，仅真实symmetry/functionclass与offline pessimism外推控制的条件差额深入。保NTK/最优策略状态支持/最优动作排序/positive gap、非对称反例、有限不同seed人口与全费；未遍proof/代码复现，不授有限LLM/RLHF、越悲观越好或输出truth。root完整PRE/精确窄修已授；作者真实SAVE/selfread，actualPOST仅本日canonical后到事实，不预签。

- `SF-2026-ARXIV-2611-14467`：Daily2026-11-12，3+2+2=7；R9深入，root实际§2/3.1及Ch32首尾衔接。仅coverage-collapse反例与APMD条件边界，保inverse-probability期望、内解误差、most-prompts同步覆盖及frozen-feature/reward realizability，不把reset/clip或固定KL当任意LLM保证；未遍141页证明/源码或复现。

- `SF-2025-ARXIV-2511-21011` — Daily2025-11-28补Nov27，2+2+2=6/设计反侧深入；R57 exact-v1 §3–5/B1–3/D–E必要，仅short-window批相位/reset/value时钟gap。保NB≈H/K非占用law、terminal gate/旧随机暖启、UTD-v更新频率、K1–4 DNC/K100同效/十seed局部与全费；未核实现复现，不授无限并行或稳定保证。

- `SF-2025-ARXIV-2511-21638` — Daily2025-11-28补Nov27，2+2+3=7；R96 exact-v1 §2–3/AppA/B必要深入，仅Qproducer/冻结消费/新policy重收gap。保实际人发送/terminal transition、Thm1逐state/新occupancy条件、Thm2KL方向/误差margin未闭、无实测与全费；未核实现，不采无条件保证。

- `SF-2026-ARXIV-2607-10848` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §2–4/E1标准必要与sampledratio-v词表耦合局部mask差额深入。保独立logit方向非共享参数JJᵀ/batch/optimizer实际方向、TopK下界与tail符号近似/近零、61seed仅单更新局部与均值-vpooled分账及全费；不授hardTR/全FP8或净速，未核代码/复现。PRE/窄位SAVE/fullselfread/solePOST仅后到canonical实际层。

- `SF-2026-ARXIV-2607-12687` — Daily2026-07-16补Jul15；exact-v1 §3/4最小机制、关键匹配比较与直接反侧，2+1+2=5/root R104标准必要通过。仅terminal loss-shaped return→critic部署consumer差额采用域深入；保γ=λ=1理想估值-v有限神经critic、Gaussian期望非阈值概率/排序不保、AUSE-vMAE与读出ND/全费，不采用领域效能，未核实现/全附件或复现。PRE/SAVE/selfread/POST依同root后到记录。

- `SF-2025-ARXIV-2512-13043` — Daily2025-12-17补Dec16，事前2+1+2=5；exact-v1§3–5/式1–7/T1/3/5/6与B.1/A1必要，标准六要素足，仅参数合并teacher/role消费gap深入。保Qwen2.5VL7B/Points2430K/ALFWorld20K/两GPU、SFT外知识、峰值-v整population、ALFWorld .15<.16/额外SFT成本反高、logratio截断非exactKL/全response抑探索/EMA反退与全部费用；未核全部伪码/图点/代码或复现，不采无hack/零费/全域自进化。完整PRE/真实SAVE/selfread/sole actualPOST仅本日canonical后到。

- `SF-2025-ARXIV-2512-16565` — Daily2025-12-20补Dec19；2+1+3=6，§26/R47 exact-v1§2/3.1–3.2/4.1–4.2标准理论充分，仅KL方向几何-vexactregularizedoracle/冻结occupancy gap深入。保forward全局非均匀PL-vreverse首版stationary/局部、有限tabular独立softmax/positive ref/explorative u/受限整轮步长；不倒填v2global或授共享LLM/常见GRPO同保证，理论无硬件实测/全部oracle费保，未复现，PRE/SAVE/selfread/solePOST按实际。
