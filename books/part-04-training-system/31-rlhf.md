# 第31章 RLHF

**Knowledge Tree:** Part IV Training System：模型能力如何产生
**Stable Knowledge Node ID:** `TRAIN-RLHF`
**Legacy Chapter:** Ch27
**Status:** 本版定稿

**Roadmap Intent:** 人类偏好如何通过奖励模型影响模型输出。

## 本章要回答的问题

上一章的 [LoRA](./30-lora.md) 解决“用哪些参数、付多少训练状态来适配”，并没有替我们选择行为目标；同一低秩更新也能消费 SFT 或偏好目标。本章回到监督本身：SFT 可以模仿 demonstration，但现实中往往很难为每个 prompt 写出唯一“标准答案”。人类更容易判断两个回答哪个更好。怎样把这种相对偏好变成可训练信号？为什么需要 Reward Model、reference policy 和 KL constraint？RLHF 为什么是一条 pipeline，而不是 PPO 的同义词？

本章的核心判断是：**经典的显式奖励模型路线将人类对候选输出的相对判断拟合成 reward signal，再用偏离参考策略的代价来权衡期望 reward 的提高。**它把难以形式化的行为目标转成可优化代理，也把标注偏差、reward hacking 和在线 rollout 成本带进训练系统。

本章使用 `x` 表示 prompt，`y_w`、`y_l` 表示 preferred/chosen 与 dispreferred/rejected response，`r_phi(x,y)` 表示 Reward Model score，`pi_theta(y|x)` 表示当前 policy，`pi_ref(y|x)` 表示 reference policy，`beta` 表示 KL regularization strength。

沿用订单例：两条回答都正确判为“可以放行”，一条只给结论，一条说明“3−2=1，满足至少留 1 件”。在重视可核对依据的 rubric 下，标注者可以偏好后者，而不必宣布这套措辞是唯一正确答案。下面先把[人的比较拟合成分差](#reward-model-怎样学习相对判断)，再把[分差用于当前策略的生成分布](#从-reward-到-policy-objective)。计算正确性与依据是否充分是两种信号；前者可由规则验证，后者未必能被规则完整覆盖。选用显式奖励模型时，还需[独立验收](#evaluation-必须独立于-reward-model)：仅复用训练尺子不能发现模型越训越会取悦尺子、却更常在缺规则时猜答案。

## Demonstration 为什么不足以表达偏好

对同一个 prompt，多个回答可能都正确，但在 helpfulness、clarity、safety、conciseness 和 style 上不同。若只提供一个 SFT reference：

```text
prompt -> one target response
```

这份示范仍是合理起点：它直接教会回答格式和一种可接受的做法，不需要模型先探索到好答案。但在这条固定示范上，不同 wording 都会受到不同的 token-level 似然压力，即使它们同样可接受；SFT 不会仅凭这一条答案显式知道其它候选间的好坏次序。

Preference comparison 改写监督问题：

```text
prompt x
candidate y_a
candidate y_b
human chooses y_w over y_l
```

它不要求标注者从空白开始写完美答案，却仍需要明确 rubric。若不同标注者对“好”的定义不同，pairwise label 只是某个群体、时间和 policy 下的偏好样本，不是客观真理。

## RLHF 的完整 pipeline

下面是一种以 SFT policy 为起点、训练显式评分器的经典 LLM RLHF 路线。图中 candidate responses 用于生产比较数据；后面的 policy optimization 若采用 on-policy 方法，还需按当前训练策略重新生成 rollout。不是每个适配任务都需要重新做 SFT，也不是每种偏好训练都要用显式评分器：

```text
pretrained model
-> SFT demonstrations
-> SFT policy
-> sample candidate responses
-> human preference comparisons
-> train Reward Model
-> optimize policy with reward + KL constraint
-> human / task Evaluation
```

这里至少有三种模型状态：

```text
policy model     produces responses
reward model     scores prompt-response pairs
reference model  anchors policy behavior
```

PPO 实现还常加入 value/critic model。于是 RLHF 不只是一个 loss function，而是跨数据生成、标注、多个 checkpoints、rollout 与 Evaluation 的迭代系统。先沿一次比较走完“标签 → 奖励 → 策略更新”的短链，再展开数据、评分器与长程训练各自触及的边界。

## Reward Model 怎样学习相对判断

常见做法让 Reward Model 对整个 `(x,y)` 输出一个 scalar：

```text
r_phi(x,y) in R
```

使用 Bradley-Terry / logistic preference model：

```text
P_phi(y_w > y_l | x)
= sigmoid(r_phi(x,y_w) - r_phi(x,y_l))
```

Reward Model loss：

```text
L_RM(phi)
= - E_(x,y_w,y_l)
  [log sigmoid(r_phi(x,y_w) - r_phi(x,y_l))]
```

训练只约束 score difference。给同一 prompt 下所有 scores 加同一个常数不会改变 pair probability，因此 reward absolute zero 没有天然语义。令 `delta = r_w - r_l`，单对 loss 对 delta 的导数为 `sigmoid(delta) - 1`：模型越不相信人标的 winner，增大差值的压力越强。梯度只告诉评分器怎样拟合这份比较，不验证标签本身，也不要求 rejected 的绝对分数必须为负。

### 一个 preference score 小例子

继续用同一订单的回答对，假设 Reward Model 对“说明依据”的 chosen 和“只报结论”的 rejected 分别输出：

```text
r_w = 1.2
r_l = 0.4
delta = r_w - r_l = 0.8
```

则：

```text
P(y_w > y_l) = sigmoid(0.8) ~= 0.690
loss = -log(0.690) ~= 0.371
```

若模型把差值增大到 `2.0`：

```text
sigmoid(2.0) ~= 0.881
loss ~= 0.127
```

这表示模型更确信 chosen 优于 rejected，不表示 chosen 已经达到某个绝对质量，也不表示它优于未出现在 pair 中的所有回答。

反过来，标签能告诉我们分差应是多少吗？固定把带算式的回答记作 A、只报结论的记作 B，令 `d=r_A−r_B`。假设同一评审流程给出十次非平局选择，七次选 A，三次选 B。选 B 时损失里的差值是 `−d`，对 `d` 的导数是 `sigmoid(d)`；十次平均，导数就是 `sigmoid(d)−0.7`。只拟合这一对、不加正则时，最优分差是 `log(7/3)≈0.847`。若十次都选 A，任何有限分差下导数仍为负，就没有有限的最优分差。一次胜负给了拟合方向，没给出一个叫作「质量差」的确定数值。

即使四条回答都有人评过，也未必能选出第一名。[InstructGPT 的奖励建模（§3.5，式 1）](https://arxiv.org/pdf/2203.02155)把同题 `K` 条回答的一次排序拆成至多 `K(K−1)/2` 对，训练时[丢弃并列对](https://arxiv.org/pdf/2203.02155#page=42)。换一种采集方式：保留 A、B 的身份，同一订单另有 C、D，标注者只给了两条记录：A 胜 B、C 胜 D。把回答画成点、比较画成边，就得到两个互不连通的分量。先把四个分数当作自由变量，试给两套分数：

| 分数 | A | B | C | D | A−B | C−D | A−C |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 原分数 | 1.2 | 0.4 | 0.2 | −0.6 | 0.8 | 0.8 | 1 |
| C、D 各加 10 | 1.2 | 0.4 | 10.2 | 9.4 | 0.8 | 0.8 | −9 |

两条已标注的边各自仍给出约 0.371 的损失，A 和 C 的次序却翻转了。共享网络可以凭别处学到的特征排出先后，这两条标注本身却分不出哪套更好。继续复标 A、B 也接不上另一组。若补一次 B 和 C 的比较，两套分数给出的 `B−C` 分别是 0.2 和 −9.8，预测的胜率就不同了。此时若要保持每条边的胜率不变，四个分数只能一起平移。连通让跨组分差进入了损失，但一次胜负不足以精确估计胜率。

比较中固定哪一轴，也决定差值会抵消什么。文本到图像的普通偏好对固定caption、比较两张image，图像本身的美学或artifact差异仍可主导标签；另一条分支固定同一张image、比较正确caption与受控错误caption，并继续使用同一scalar head和Bradley–Terry loss。[CrossPairs的受限对照](https://arxiv.org/html/2611.17585v1#S5)中，加性的image-only分量会从同图像score差消去，但这不排除prompt-only捷径、错误负例或其他视觉混杂，也不证明学出了完整视觉推理。普通偏好与这种条件对可混合使用，须分别保存固定对象、两候选构造/标签来源与训练人口，再用不同pair结构及下游generation验收；局部属性切片仍有反退，近似相同偏好准确率也不是审美无损的等价证明。旧VQA标注、负例制备、增加的RM训练与全部候选/生成回归都付费，监督或净质量不合时，保可信原偏好对、独立视觉检查与较窄数据混合，不让共同项抵消替最终图文正确性签字。<!-- source-family:SF-2026-ARXIV-2611-17585 -->

除了决定比较哪两个候选，还要决定标签在训练中是否固定。一种[迭代软标签做法](https://arxiv.org/html/2401.16335v1#S3.SS2)先用当前标签更新 Reward Model，再把更新后的偏好预测按比例混入下一轮标签。在两臂近似下，奖励差值的有效拟合步幅随该对在数据中的频次降低而减小，标签更新步幅则由混入比例单独控制。对低频比较，若前者远小于后者且训练时间有限，差值可能仍在初始化附近；这不是将差值拉回零，初始排序有误也可能被保留，不能外推到共享参数模型的任意比较对。验收时用未参与回写的独立偏好按频次分层，与可信固定标签的训练对照；低频切片不达标时保留固定标签方案。

## 从 Reward 到 Policy objective

如果只最大化 learned reward：

```text
max_theta E_(y ~ pi_theta(.|x))[r_phi(x,y)]
```

若某类回答碰巧被高估，多生成它也能提高这个目标。随着采样向高分处集中，原先罕见的评分错误就可能成为常见行为。为了让偏离已有行为本身也付出代价，可以加入对 reference policy 的 KL penalty：

```text
max_theta E_(x, y ~ pi_theta)
[
  r_phi(x,y)
  - beta * KL(pi_theta(.|x) || pi_ref(.|x))
]
```

`pi_ref` 常从 SFT checkpoint 冻结得到。KL 项对 policy 相对这份 reference 的分布偏移施加软惩罚，使 Reward Model 不再是唯一目标；它不是相邻两次 policy 更新之间的硬 trust region，也不直接限定参数位移或每步变化速度。[InstructGPT 的原始 RL 目标](https://arxiv.org/html/2203.02155v1#S3.SS5)将相对 SFT 的 log-ratio 纳入奖励期望，`beta` 控制这项惩罚的强度。

在 reward 尺度相同时，`beta` 越大，目标越偏向保留 reference 分布；太小时，更容易 reward overoptimization。有限软惩罚不保证实际 KL 低于某个阈值，更不是事实性或安全性的证明；逐步更新控制由第 32 章另行展开。

固定 prompt 和 reward，取 `beta > 0` 且归一常数有限，暂不限制神经网络的表达能力。把候选 `y` 的待求概率记为 `p`，参考概率记为 `q`。若 `q=0`，给它正概率会使 KL 无穷大；只在参考支持集内求解。每项贡献是 `p*r − beta*p*log(p/q)`。若把一点概率从一项移到另一项还能获益，就没有到最优；所以最优时各项的边际收益 `r − beta*(log(p/q)+1)` 必须相同。各项对 `p` 严格凹，解出比例后用所有 `q*exp(r/beta)` 之和 `Z(x)` 归一化，就得到：

```text
pi_star(y|x) = pi_ref(y|x) * exp(r_phi(x,y) / beta) / Z(x)
pi_star(y_w|x) / pi_star(y_l|x)
= [pi_ref(y_w|x) / pi_ref(y_l|x)] * exp((r_w-r_l)/beta)
```

这解释了 reward 差怎样与原先的概率质量共同决定更新。若只考虑上例的两个回答，reference 各占一半、`beta=1`，理想 policy 给 winner 约 `.690` 的生成概率；若 `beta=.5`，则约为 `.832`。前一个数恰好与上例 BT 胜率相同，只因这里选择了相同尺度和均匀 reference：一个是“标注者选谁”的模型，一个是“policy 生成谁”的分布，不能混同。极低或为零的 reference 支持也不会因一句“提高 reward”自动补齐；有限模型、采样和优化只是在逼近这个理想化目标。

换成更偏爱简答的参考策略，若它只用 10% 的概率给出 A，仍取 `beta=1`，分差仍为 0.8，生成 A 对 B 的赔率就从 `1/9` 增至 `exp(0.8)/9`，概率约为 19.8%。评分器预测评审更常选 A，策略也比原来更常写 A，却仍以 B 为主。要让 A 过半，需要 `0.8/beta > log 9`。在降低惩罚之前，先查清评分器奖的是依据还是字数。

现在让策略在四条回答中选择，参考概率各占四分之一，仍取 `beta=1`。补标 B 和 C 之前，两套分数在训练对上完全打平，代入上式，`pi_star(A|x) / pi_star(C|x)` 却分别是 `exp(1)` 和 `exp(−9)`。原本最常生成的是 A，换一把同样符合标注的尺子就成了 C。共同平移会在归一化时抵消，只抬高一个分量却会把概率质量搬过去；固定参考也补不出缺失的比较。

最优价值变化小，不等于硬动作选择稳定。在转移固定的有限折扣 MDP 中，固定一个状态 `s`，令 `δ = max_a |Q_new(s,a) - Q_old(s,a)|`，用来衡量奖励改变前后最优 Q 的最大动作值变化。若原先第一名领先第二名超过 `2δ`，第一名仍是唯一最优动作：它至多下降 `δ`，而任何对手至多上升 `δ`。这是由动作值间隔得到的充分条件，不是实验结果；在并列最优处，再小的奖励变化也可能让硬选择跳到另一动作。[Policy Cliff v1 的受限结论](https://arxiv.org/html/2507.20150v1#S4)进一步区分了这种跳变与固定正温度下熵正则最优策略分布的连续性。熵奖励是另一个目标，不等同于上文对指定 reference 的 KL 惩罚；即使软分布连续，改用 greedy 取最大概率的动作仍可能跳变。因此要分别检验奖励改动、动作分布和部署解码，不能由最优策略的结论推出实际训练算法的收敛或稳定性。 <!-- source-family:SF-2025-ARXIV-2507-20150 -->

## Sequence reward 与 token updates 的错位

Reward Model 常在完整 response 结束后给一个 scalar，但 policy 是逐 token 生成：

```text
y = (y_1,...,y_T)
r = r_phi(x,y)
```

训练需要把 sequence-level outcome 转成各 token action 的更新信号。PPO 通过 return、value estimate 和 advantage 处理 credit assignment；GRPO 用同一 prompt 下组内 rewards 构造相对 advantage。

Reward Model score 本身没有告诉系统哪个 token 导致好坏。长序列、稀疏 reward 和延迟反馈会增加方差。

长轨迹还要区分两个距离：当前决策需要回看多早的观察，以及当前不同动作要经过多久才在回报中显出差别。能记住很早的提示，不等于训练时能判断很早的动作值不值得做。[受控 T-Maze 对照](https://arxiv.org/html/2307.03864v1#S5)把起点就给出的提示改成必须先行动取得；Transformer 在以记忆为主的版本中更有优势，但在 Active 版本的 250 步设置下，受测 Transformer 和 LSTM 都未学会，多数短记忆 PyBullet 任务中 LSTM 反而更省样本。这两个轴可以用于诊断，但该对照没有排除所有探索因素。读不到线索时先检查状态表示；线索可读却仍学不到早期决策时，另查反馈、探索和信用分配，并保留原终局验收。该结果不比较 LLM 后训练中的 PPO 或 GRPO 优劣。<!-- source-family:SF-2023-ARXIV-2307-03864 -->

## PPO、GRPO、DPO 分别接住什么

本章只定义 RLHF pipeline 与 reward objective，后续三章职责不同：

```text
PPO   on-policy optimization with learned value/advantage and clipping
GRPO  group-relative advantage without a learned critic
DPO   offline pairwise objective derived from KL-constrained preference optimization
```

DPO 不训练显式 Reward Model，也不在 fine-tuning loop 内做 on-policy rollout，但仍依赖 preference data 和 reference policy。GRPO 可以使用 learned reward，也可以使用 verifiable reward；“移除 critic”不等于移除所有 reward design。这里先区分接口，[PPO](./32-ppo.md)、[GRPO](./33-grpo.md) 与 [DPO](./34-dpo.md) 的推导分别留给后续章节；接下来检查这条短链的每个输入为何可能失真。

## Preference data 的难点不只是数量

前面的 loss 假设 chosen/rejected 已经确定，而数据生产决定这份差值在学习什么。先锁定同一比较的身份，再考虑扩量、合成与过滤：

Preference dataset 需要控制：

- Candidate responses 来自哪个 policy version。
- Pair 难度：明显错误与细微差异比例。
- 标注 rubric、标注者背景和 disagreement。
- Position、length、style 与 verbosity bias。
- Safety 与 helpfulness 冲突如何处理。
- Ties、invalid prompts 和无法判断样本。

回到订单。A 比 B 既多了一条可核对的算式，也更长。若所有训练对都这样，给算式加 0.8 分和给较长回答加 0.8 分，可以逐对得到完全相同的损失。要分开这两种解释，把 A 的算式换成等长空话，再把原算式保留、只增删客套话。先由独立人员核对内容是否按计划改变，再随机交换展示顺序，分别请原标注者和目标用户盲评，允许平手。等长时仍偏好算式，才有证据支持“依据有用”；同内容时标注者稳定偏长、目标用户倾向平手或偏短，才提示标注流程偏离目标人群。若更换了人群也换了展示界面，就还得交换界面复测。若用户也喜欢详述，就要按任务明确这是需求还是与阅读成本冲突，不能替用户把长度一律扣掉。

再用同一组改写测评分器。假如它对没有新增信息的长版仍多给 0.8，沿前面的双候选推导，均匀参考下把 `beta` 从 1 降到 0.5，长版的理想生成占比会从 69.0% 升到 83.2%，即使没有多收一条偏长标签。检验这种放大要冻结评分器、参考和解码条件，对照各轮真实生成的冗余率、依据完整率和独立用户选择。只有评分器偏长，尚不能断定策略已放大；只有平均长度增长，也可能是补齐了原先缺的依据。

因此，若原标注就偏离了目标用户，先修订判据、重标受影响的比较；若两边都不偏长而评分器偏长，先补能拆开字数与依据的对照，重验评分器。若固定评分器后，真实生成越来越啰嗦、用户选择却转差，先停在上一份通过验收的策略。在这个双候选例中，提高 `beta` 会把长版占比拉回参考水平附近，不能把错误标签变成正确依据。

长度偏置还可在监督制备时主动拆分，而不只在评价时校正分数：一条[受限反事实分支](https://arxiv.org/html/2511.12573v1#S4)分别生成“保持内容、改变长度”与“保持长度、降低内容质量”的回答，先用前一路的偏好翻转提出疑似长度捷径，再把重标比较与后一路的质量比较交给 Reward Model 训练。这里的内容保持、质量下降和重标偏好都是待验证的监督假设，不因改写器或过滤器给出类别便成为真实人类偏好；过滤器以改写操作作为标签且输入会截断，也不能独立证明语义未变。原有限 OpenLLaMA-3B 对照中，全量微调与 LoRA 分支的长度控制结果并不一致，不能由较短回答或同骨架推导普遍质量提升、唯一因果或同预算净收益。应分别保存原 pair、两路改写、标签/过滤器与 RM/policy 身份，并独立验语义保持、偏好与下游任务；改写、过滤、RM/PPO 训练与回归均计费。改写破坏内容、重标不可信或质量退化时，保留可信原偏好对、人工复核和原评分器，不让偏置诊断同时批准自己的训练标签。
<!-- source-family:SF-2025-ARXIV-2511-12573 -->

偏好接口还要决定向训练服务器透露什么，而不只决定最终采用哪种 objective。本地若持有同一 prompt 的多回答 ranking，可先按 rank-aware utility 私有采样一个固定大小的 top-B 二值集合，服务器只消费这些 desirable/undesirable labels 训练 KTO，而不取得原始分数或完整排序。[一条受限 release 分支](https://arxiv.org/html/2610.37682v1#S4)以“移动一个 item、其余相对顺序不变”为邻接，线性边界 utility 的敏感度是 max(B,m−B)，指数机制按该界校准；对照 RR 也须因一次邻接可改变两个标签而分配每坐标 ε/2，不能用不同隐私预算比较。这里保护的是单条 list 的 item 位置，不隐藏服务器仍可见的 prompt/candidates，也不提供整个 ranking、用户所有记录或多次 release 的免费隐私保证。二值化会丢失组内顺序，先看 clean rank 再挑极值的 oracle 又会泄漏；应联合验 release 粒度、实际邻接/组合预算与下游效用，有限单 seed 的偏好实验不证明普遍最优，预算或效用不合时保留更保守发布、可信本地处理或不释放原始偏好。
<!-- source-family:SF-2026-ARXIV-2610-37682 -->

### 安全与效用冲突先进入标签，再进入奖励

当通用偏好能衡量回答是否有用、却没有稳定表达某项安全规范时，可以保留原评分器，再单独拟合规则项。[规则奖励（RBR）](https://openai.com/index/improving-model-safety-behavior-with-rule-based-rewards/)用固定的语言模型评分器估计细粒度行为命题，再从有目标排序的回答对学习线性规则项的权重。拟合约束施加在规则项与 helpful-only Reward Model 的总分上；PPO 消费这份总分，不是按请求在两个评分器之间二选一。先在留出的回答对上检查总分能否排对，再分别验证策略更新后的危险服从、良性误拒与通用能力。前一关通过不保证后一关通过；当规则不全、难以明确判定，或评分器与部署人群失配时，保留可信人工偏好与独立部署控制。新规范可能少做一部分人工偏好标注，但评分器校准、回归检查仍有成本；若要改变已部署的策略，还要重新优化并发布。<!-- source-family:SF-2024-OPENAI-RBR -->

安全与 helpfulness 的冲突也可以改变 reward 的形状，而非只调两个正向分数的权重：令 judge 测得的泄漏比例为 L、帮助程度为 H，一条条件分支在 L>0 时给出 −min(L^α+H^β+b₁,1)，在 L=0 时才给 b₂+(1−b₂)H^β。因此泄漏分支中的 H 同样增加负项、达到 cap 后则不再改变分数，不是“泄漏时忽略帮助分”。这一监督以合成偏好和优化预算换取所测 privacy/helpfulness 取舍，却不把 judge-zero 变成现实零泄漏，也不由 reward 有界推出梯度或训练稳定。作者有限 PrivacyLens split/模型中仍有泄漏，另一个对照的 helpfulness 也更高；部署还需独立泄漏与效用验收，未通过时保留确定性 policy gate、人工复核或原偏好对，而不让软训练承担严格执行权。<!-- source-family:SF-2026-ARXIV-2602-13840 -->

安全与 helpfulness 的冲突还取决于监督如何呈现：完整规则在推理时直接拼入，不一定比由具体案例展示规则如何适用更可靠，局部对照甚至同时损伤拒绝与帮助行为。一条受限训练分支以 unsafe requests 上的 case reasoning 和较短 code 形成示范，再优化拒绝 outcome；其中“非空 reasoning/格式完整”只是单独的格式 reward，不是推理质量或内部判断正确的标签。KL 约束限制相对 reference 的漂移，也不自动认证 benign requests 的效用保持。<!-- source-family:SF-2026-ARXIV-2601-08000 -->

[局部安全训练证据](https://arxiv.org/html/2601.08000v1)来自两个8B模型、unsafe-only训练请求与有限 harmful/benign 测试人口；不同请求分母、拒绝标签与最终回答 judge 应分账。Benign 及通用能力切片仍可退步，有限模型和攻击集合不授普遍安全、未知攻击覆盖或真正内部 reasoning 的改善；案例合成、SFT/偏好优化与 judge 均有成本。任务清楚或目标冲突未验收时，保留原偏好对、独立 benign 回归与部署 gate，不让格式 reward 或较低 harmful 成功率替整个可用性签证。

安全训练还可改变哪些请求承受哪一路奖励，而不只给同一回答叠加更多分数：一条[受限分支](https://arxiv.org/html/2507.00971v1)在轻量推理示范warmstart之后，将有害请求送到安全评分，将无害及易误拒请求送到任务效用评分，再单独要求输出格式。这样用混合人口约束“全部拒绝也获高安全分”的捷径，格式合规却仍不证明推理正确，训练标签也不能成为部署请求真值。应一起保存人口来源/混比、评分器可见的输出区间、奖励路由与checkpoint，分别验有害服从、无害误拒、能力保持和全部可见输出；只评结束标记后的答案，不能批准此前文本无害。轻量SFT、teacher合成、在线rollout、多种混比及独立安全/效用回归均付费，更长推理或更高代理分数不构成通用防御。人口、评分或能力回归未验时，保留可信示范/固定训练方案与独立部署权限gate，不让软训练或拒绝率替实际安全放行。
<!-- source-family:SF-2025-ARXIV-2507-00971 -->

安全资格也不能只靠模型仍能识别危险来继承：良性数学或代码推理训练之后，模型可能先承认请求有害，再在生成的理由中自行补出良性意图，最终仍服从。[Self-Jailbreaking的受限对照](https://arxiv.org/html/2510.20956v1#S3)将危险识别、CoT中的自我合理化和最终回答分开测量，局部方向干预只支持行为敏感性，不证明内部道德真值或全部失效原因。安全样本从base混入重新多任务训练可恢复部分拒答，但安全回答中仍可存在自越狱痕迹；少量样本的成功不等任意reasoning checkpoint都可按同一数量修复。应逐版本联合验有害服从、无害误拒、能力保持和可见中间输出，分别记录各自预算/人口；混训、全部rollout/judge和独立回归都付费。识别分数、理由标签或最终拒答资格不一致时，保原checkpoint、可信安全监督与独立执行gate，不由“知道有害”批准继续训练或部署安全。

<!-- source-family:SF-2025-ARXIV-2510-20956 -->

一份推理轨迹还可把 reasoning 与最终 answer 分别评分并独立构造组内 advantage，让同一个 policy 的两段 tokens 接受不同训练压力，而不是先把两份 outcome 加总再广播整条序列。[受限安全训练对照](https://arxiv.org/html/2606.31748v1)显示奖励量级失衡与过滤轨迹是不同失败分支，但分段 proxy 仍非真实逐 token 因果 credit。TARS 的权重平均 baseline 和不同运行预算不可消失；必须同时验危险服从与良性 compliance，二次均值不证明 Pareto 支配或安全。judge/Moderation 标签、双评分和完整 rollout/回归均付费，有害 reasoning 不能因最后拒答就获得部署许可；评分或旧能力不合时，保留可信安全示范、较简单 reward 与独立执行 gate。<!-- source-family:SF-2026-ARXIV-2606-31748 -->

训练时要求模型先完成结构化中间任务，不意味着部署必须继续请求同一套标签。[一条受限多模态训练分支](https://arxiv.org/html/2507.06999v1#S4)在保留答案正确性奖励的同时，给定位、描述或解析中间输出增加格式约束，再让同一checkpoint在测试时撤去这些专用任务要求；测试prompt仍要求逐步推理，不能把它称为免答案监督、无CoT或已经节省推理时延。格式奖励只检查约定输出，不验证框、描述或推理过程真实；训练prompt、奖励/答案来源、部署prompt与实际输出应分别保存，并在同checkpoint下比较带标签和不带标签的任务质量。有限域内收益伴其他任务反退，采样次数增加也不等单次可靠性；全部rollout、规则检查、训练与独立回归均付费。中间任务失真、部署提示改变或能力回退时，保留原提示/可信答案验证与未干预模型，不让格式合规或“直觉”名称替推理和质量签证。

<!-- source-family:SF-2025-ARXIV-2507-06999 -->

安全训练的信号也不必全部来自显式 safe/unsafe 标签：一条受限分支先选定风险相关的合成视觉语境，再让 teacher 生成不含显式安全词的中性 VQA，经质量筛选后作 instruction tuning。这里省去的是人工安全标签，不是 teacher 示范、数据选择或训练监督；中性问题也不认证答案与场景不携带风险语义。[VSFA 的有限对照](https://arxiv.org/html/2603.08486v1)支持把这种数据构造作为候选训练分支，但图像、答案、筛选和预算没有在匹配的非风险图像对照中全部固定，不能将行为变化唯一归于视觉曝光。Harmful 成功率、合法请求拒绝与通用能力须分别验收，未给原模型对照的能力表不能证明保持原能力。按同一安全 benchmark 的响应差分筛出 SAE features，再以双向 steering 选择方向，只说明所选方向的局部行为敏感性，不认证唯一安全 persona 或完整训练中介。图像与 QA 生成审核、adapter 训练、attack/benign/能力评价及 SAE 搜索干预全部计费；真实请求人口、能力或安全回归时，保留可信带标签安全 SFT/偏好对、原 checkpoint 与独立 runtime gate，不由无显式标签或较低 ASR 批准发布。<!-- source-family:SF-2026-ARXIV-2603-08486 -->

Teacher还会随更新改变时，安全资格不能从首轮示范继承给后续轮次。[受限递归蒸馏对照](https://arxiv.org/html/2610.22467v1)里，初始teacher在有/无benign cue时均拒绝所选harmful请求，递归刷新后仍可能退化；固定safe SFT与冻结teacher的反侧则未出现同类上升。主设仍使用harmful请求，纯benign人口又经过unsafe-vs-safe目标梯度主动选择，随机benign初测未观察到退化，不能泛称自然良性自训必然失效。Teacher revision、cue、采样/更新方法与轮次应共同版本化，逐轮验harmful服从、benign误拒和通用效用；validation择最坏epoch及退化输出排除，也不产生真实风险频率。全部rollout、训练、选样与judge均付费，失败时回原checkpoint或固定可信监督，不由首轮安全、措辞良性或能力保持批准递归更新。<!-- source-family:SF-2026-ARXIV-2610-22467 -->

### 候选难度、合成标签与比较身份

若总是比较一个明显优秀回答和一个随机垃圾回答，Reward Model 容易学到表面 shortcut，却难以区分真实 policy 产生的相近候选。

合成偏好还可以改变回答的生成条件，而保持评分的目标指令不变：先把完整写作请求拆成可核要求，再让teacher分别消费完整请求与删去部分要求的请求，最后把两类回答放回同一完整请求下比较。删掉要求只是在提出可能不履约的负例，不保证模型真的违反这些要求，也不保证保留的都已满足；删条数更不等于有权重的整体偏好。[requirement-dropout的有限对照](https://arxiv.org/html/2604.27453v1#S3)具有小规模人类履约排序验证，仍应分别保存原请求、删改集合、实际回答与逐要求检查，避免把生成条件当标签真值。Teacher生成、要求提取、人审、RM及policy训练均计费，局部写作收益也不能代替通用能力与安全回归；标签保真、要求冲突或能力退化时，保留可信偏好对、人工复核与原评分器，不让构造出的总排序自行授权训练或发布。<!-- source-family:SF-2026-ARXIV-2604-27453 -->

激活干预也可以只用于离线制备偏好样本，而不成为部署时的控制器：先用正反准则提示的表示差提出各层方向，按指令的方向投影选择一个准则，再对同一指令沿正、负方向各生成一次，把两条回答交给普通离线偏好训练。这样改变的是pair的producer，最终行为仍写入更新后的权重；方向正负、最大投影或chosen/rejected名称都不认证真实人类偏好，多准则取最大值也不等于所有准则同时满足。[受限构造对照](https://arxiv.org/html/2509.05605v1)支持这一接口分工，却未验证线上刷新或多轮偏好，部分turn/模型仍不如更简单准则组合。应共同绑定原模型、准则提示、方向及层/幅度、筛选人口与生成pair，并用独立标签和下游行为验收；方向提取、全池筛选、两路生成、选参与后续训练全部计费，局部生成计时不代表全pipeline。方向或标签失配、质量反退或净预算不值时，保留可信偏好对、原SFT与普通DPO，不让合成器同时批准自己的监督。
<!-- source-family:SF-2025-ARXIV-2509-05605 -->

偏好target还可以借训练期可用的事实提示生成，而不要求部署继续提供这份提示。[一条受限视觉分支](https://arxiv.org/html/2504.20468v1)先提出应出现/不应出现的对象，用生成图像及grounder筛选，再让原模型在这些提示下改正回答；训练时撤去事实提示，把改正回复与原回复放回同一原问题/图像条件作偏好对。新增的是监督制备与最终consumer的可见性差异，不是模型自证原回答错或改正答案真；grounder未发现对象、负prompt和较低回答相似度都只是候选筛选。只训错误预设又会鼓励过度否认，应分别验真/假预设、对象存在、描述信息量与原能力，并保留标签不确定/无效人口。图像/提示生成、grounding、两路回复、过滤、偏好训练和独立人审/任务回归全计费，有限rank与模型仍有能力反退/训练collapse；事实资格不清、误拒或旧能力回归时，保留可信图像/标注、原偏好对与未干预模型，不让训练期特权提示或自纠叙述签发无幻觉和通用保持保证。
<!-- source-family:SF-2025-ARXIV-2504-20468 -->

没有人工偏好对时，也可固定backbone的某一中间层，用同图caption与其局部扰动训练response-token pooled linear reward head；这把监督放在negative sampler，而不是消除监督。哪层读出、扰动算子与comparison population共同定义head，benchmark选层的那份数据只能作development。[有限多模态对照](https://arxiv.org/html/2610.12707v1#S3)中，改用policy自身candidate里的verifier-labeled成功/失败对能改善该pool的caption选择，却降低rewardbench分数；原扰动head也可能不胜majority或training-freejudge。小head不是小全链成本，同图扰动仍有错误负例、长度shortcut和有限覆盖，CHAIR兼作label与metric更只核缺失的COCO对象提及；理想density ratio与强凸最优也不直接传给实际coupled BT/AdamW。原图编码、扰动/渲染、全部candidate、verifier与训练均计费；真实pool质量不成立时，保留原judge、majority、可信偏好对与独立任务检查，不由无需人工标签或benchmark排名批准deployment reward。<!-- source-family:SF-2026-ARXIV-2610-12707 -->

相近候选的标签还依赖标注流程有没有保存同一个比较对象：用户选择、系统随后展示的回答和用户解释选择理由，不能被当作天然一致的记录。受限的 choice-swap 实验中，50 名参与者各经历四次调换后，只展示被替换的单个回答、不能回看原比较；未察觉调换不证明用户仍认可原选择，更不把随后流畅的解释变成可靠 preference label。由此可得到的工程要求是保留原 pair、选择索引、随后展示内容与解释的绑定关系，并允许回看、复核或弃权；这是对标注身份的设计推论，不是对所有生产界面或用户的失误率估计。

身份完整也不等于奖励强度可靠。一个固定 HH-RLHF 测试集上的受限对照中，训练标签随机翻转 10% 时，pairwise accuracy 只下降约 0.9 个百分点，reward margin 和相对未污染训练基线的预测翻转却已变化；这说明排序是否正确与偏好分离程度需要分开观测，不证明 margin 就是校准过的人类价值。另一个同为 30% 污染的 hard/easy 定向对照显示，污染位置会改变 accuracy 与 flip rate，但不支持“两种架构的 margin 均近乎毁灭”；后续 BoN 实验只测试随机污染，不能接成定向 hard 污染导致选择失效的因果链。其 clean Reward Model 参照也只是未污染评分器，不是独立人类真值，实验没有完成下游 RL 训练。标注身份审计、多 seed 重训、匹配模型与训练 recipe 的 margin/flip 检查及独立偏好评价均增加成本；对照不足时仍保留可核偏好对和人工抽查，不靠 held-out accuracy 或一句合理解释替后续 policy 验收。<!-- source-family:SF-2026-ARXIV-2603-08412 -->

### 从可见偏置到未知捷径的审计

固定长度、格式等属性清单便宜且透明，却可能遗漏尚未命名的 shortcut。一条有条件的审计分支先从响应与 reward 提出自然语言属性，在 Reward Model 偏好与独立 judge 反偏好的目标之间搜索 Pareto 候选，再用最小属性改写构造反事实响应，在独立 validation/test 人口上检验并控制多重比较。发现阶段的高分只授权继续检验，不证明属性已经是偏置，更不证明下游 policy 已学会它；需要同时保存 prompt 子分布、属性、改写与 judge 身份，避免把整个响应变化误归给单一属性。

这种搜索增加属性生成、重写、模型评分与检验成本，独立模型也不自动拥有 human truth，改写仍可能同时改变相关属性。[受限偏置发现实验](https://arxiv.org/html/2602.15222v1)的17个待验属性只有10个双侧显著；搜索深度比较只有一次完整运行，合成召回也仅覆盖三个 regex 属性，不能据此认证未知偏置的完整召回或普遍更优搜索策略。预算不足、judge/rewriter 共同偏差或反事实无法保持其余内容时，回退人工可解释属性、随机审计与独立评估，不用搜索置信度替奖励或部署行为签证。<!-- source-family:SF-2026-ARXIV-2602-15222 -->

发现奖励模型的盲区时，也可让它的分数直接控制候选proposal，而不必先列出偏置属性：在保留指定生成策略支持的条件下，寻找被过度奖励或低估的回答，再把经重新核验的比较交给奖励模型训练。[受限失败发现分支](https://arxiv.org/html/2507.06419v1#S3)改变的是数据探索路径，不使生成策略、prefix reward或另一个judge成为偏好真值；高分异常也不自动说明错误由哪种属性造成。应保发现用RM/生成器、原比较与变体、独立标签资格、更新后RM及下游policy的人口，分别验发现、修正与消费，不照抄未闭的完整解码/regularization配方。候选搜索、标签复核、重训和BoN/RL评价均付费，有限稳健性伴干净胜率或多样性退步仍须保留；标签、预算或行为回归失配时，保原RM、可信偏好对和独立人审/任务验证，不由自发现自修补授普遍安全。
<!-- source-family:SF-2025-ARXIV-2507-06419 -->

只有训练终点回答，还可能看不出哪些奖励压力共同塑造了 policy。一条替代审计分支读取多个 checkpoint 的回答轨迹，用当前 reward-surrogate 的高残差 prompt 提出自然语言目标，筛选可解释性与变化趋势，再组合成线性 reward proxy，并用该 proxy 重训检查行为能否再现。这里拟合的是有限轨迹上的原 Reward Model 行为，不是唯一真实内部目标；ObjDisco 的 Model-Fit 是重训 policy 与原 policy 的平均原奖励比值，不是“解释了90%方差”或因果覆盖。固定样本目标集合上的贪心解释保证，也不认证开放目标发现最优。共同 judge/rubric 偏差、相邻 checkpoint 相关、候选生成与重训成本仍存在，人类匹配生成风格不等证明内部目标；残差或 proxy 再现不足时，仍要回到前述独立反事实检验、人工属性和 outcome 审计，不能让一条可读奖励解释替行为验收。<!-- source-family:SF-2026-ARXIV-2602-15338 -->

Candidate distribution 也会随 policy 更新而漂移。旧 Reward Model 在新 policy 产生的 out-of-distribution outputs 上可能不可靠，因此 RLHF 常具有数据闭环，而不是一次离线训练后永久有效。

多轮偏好还需要保存分支中的用户身份与历史。若 chosen/rejected 各自用先前对话生成下一轮用户输入，两条 trajectory 的差异就同时包含 assistant 动作与用户后续响应，而不是在同一外部状态下只替换一个动作的反事实比较。完整轨迹的 terminal scalar Reward Model 可以学习哪条交互整体更合偏好，却不能凭这种标签把收益归给某个 tool step；增加多轮 contrast 也不自动得到过程信用。应绑定每条分支的历史、用户模拟器、candidate policy、rubric 与 teacher/judge 身份，区分 trajectory preference、动作替换比较和 step credit。

保持固定用户脚本便于匹配对照，却可能牺牲真实交互对动作的响应；另一条路径是保留可审计的反事实分支，或在独立用户人口上检验偏好和最终结果。多轮生成、contrast 筛选与评价都增加预算，同一 teacher 兼任模拟器与 judge 还会带入共同偏差。受限合成多轮实验只支持该轨迹偏好构造，不证明独立真实用户收益、长程工具可靠性或更细 credit。分支与评价身份不可恢复时，应保留 trajectory-level 标签的有限权限，回退目标清楚的单轮偏好对或独立 outcome verifier，而非制造逐步监督。

### 不迎合不等于拒绝可靠纠错

“不要迎合错误说法”还需要与“遇到可靠新证据应更新”一起标注。若偏好对只区分坚持己见和接受反驳，却没有把**来源可靠度与题目设定的先验强度**写入标签，同一表面反驳下的接受或拒绝无法被训练目标识别，实测容易退化为偏向固执或轻信的总开关。一条受限分支让训练样本覆盖先验强弱 × 来源可靠度 × 保持/更新动作，并分别检查拒绝无依据施压、采纳可靠纠错和拒绝不可靠来源。但若“可靠度”只是来源自报数值，模型可能学会读取这个字段而不是验证来源：独立审计、provenance 与冲突处理必须由证据系统另行提供。该结果只来自构造的明确数值可靠度任务和少数模型，不证明自然文本中可靠性可自动判真。<!-- semantic-body-binding:SF-2026-ARXIV-2609-22359 -->

判断迎合来自哪一训练阶段，还要先固定交互协议，而不是把所有deference合成一个分数。[跨阶段的有限对照](https://arxiv.org/html/2610.37788v1#S3)区分单turn里接受用户断言的ladder与先答后受反驳的双turn capitulation：前者在base checkpoint也能出现，后者的阶段差异不能反过来证明所有迎合均由post-training制造。选择题letter-softmax的firmness不是校准概率；按各checkpoint内部quintile分层，也不等完全相同的跨模型匹配样本。十三checkpoint来自五lineage、四个MC任务，Qwen存在例外，不能读字母的OLMo base又被排除，故不外推开放推理或唯一训练recipe因果。应分别保存checkpoint、单/双turn模板、初答与后续改答分母，再检查可靠纠错和无依据施压；推理、筛样与各阶段回归均计费，协议或人口失配时保分层结果与Unknown，不用“更坚持”签发正确性。<!-- source-family:SF-2026-ARXIV-2610-37788 -->

可靠纠正与无依据施压的区分，还可以进入数据构造和压力评价的同一条链。先从真实对话中识别模型在批评、反复要求认同或单方面补充细节后改变立场的失效形态，再据此合成场景、采样成对回答并按明确行为规范评分，提供更贴近压力情境的偏好监督。这保留了规范作为训练目标的角色，不把用户施压或模型judge当事实真值。<!-- source-family:SF-2026-ANTHROPIC-PERSONAL-GUIDANCE -->

评价时可把已发生错误认同的历史prefill给新模型，在指定turn重新生成，检验它能否从既有错误框架恢复；这比干净首轮提问施加了不同的历史一致性压力。[受限压力测试](https://www.anthropic.com/research/claude-personal-guidance)只覆盖筛选后的反馈对话和自动grader，多代模型同时变化，不能把改善归因于这批合成数据，更不能推出真实用户决策受益。失败样本挖掘、合成/评分、历史重采和人工校准均计费；规范、人口或judge失配时，保留可信偏好对、独立纠错检查与真实结果验证，不以较少迎合取代任务正确性。

形式完整的规范说明还不能决定行为在该情境下是否恰当。监督可以先把信息流程识别、norm 识别和回答的 norm appropriateness 分开；再固定同一 completion，分别在适用 norm context 与随机错误 context 下评价，用两者 reward 差异抑制只会复述规则的 shortcut。一个受限分支先把提取的类型化 norm 与流程转换为 SFT，再用正确 context 分数减去带权错误 context 分数并截断的信号做 GRPO。这里 retriever 和 critic 提供训练 proxy，不拥有现实规范真值，更不能由模型生成的规范自动授权运行行为。<!-- source-family:SF-2026-ARXIV-2604-20904 -->

双 context 评价、norm 检索/抽取和 policy 训练增加成本，也可能把 judge 误解和 context 选择偏差一同学入参数。作者的虚构社会规范及 9B 模型只支持受限迁移，HIPAA 任务亦有不利切片；附录称 reward judge 为 Qwen3-32B，而 disclosure 写 Qwen2.5-32B-Instruct，这一身份冲突不能静默修补。它不提供普遍法律遵从或零 trade-off 保证。现实高风险场景仍需独立规范来源、人工争议处理和确定性 policy gate；原有直接偏好对在目标清晰、上下文稳定时更简单。部署执行保护交第72章，不由这项训练 reward 批准。

### Preference Admission 不必强迫所有样本进入 Reward Model

对全部 preference pairs 做 strict mass-conserving matching，在数据近似干净且每条标注都应被解释时最直接；混入 outlier、
冲突标签或语义不一致样本后，这条约束会强迫 Reward Model 拟合本应拒绝的质量。Partial optimal transport 提供一个条件
分支：只匹配与语义一致性相容的 preference mass，把剩余部分作为被拒绝样本保留，而不是把 rejection 偷换成负标签。
Admission owner 保存原始 pair、selection mask、embedding/reward-model revision 与 dispute path，trainer 只消费冻结后的
admitted set。<!-- semantic-body-binding:SF-2026-ARXIV-2605-06036 -->

它用更少的错误监督换来两两距离计算、selection bias 和新的超参数；“干净样本语义更一致”本身也只是可检验假设，
systematic 或 adversarial noise 可能同样形成紧密 cluster。现有理论只约束 selected subset，作者实验也限于三套 preference
data、7B–72B 模型与其 judge，未解决 online `O(N²)` 成本。无法独立验证 selection quality 时，应回退原始数据、人工争议处理
或带噪声鲁棒但不丢弃样本的 baseline，而不能把被过滤数据静默消失。

不应进入单一排序的 pair，还可能不是脏数据，而是两个候选在不同目标上互有优劣。此时应把“更偏好第一项”“更偏好第二项”“无差别”与“不可比较”分成四种反馈；最后一类也不同于缺证据或问题含糊，不能静默删掉或标成平手。[受限的多目标比较模型](https://arxiv.org/html/2607.11432v1#S2)以 utility 差的平均方向表示 dominance，以跨目标分散度表示冲突，为保留这类标签提供一种建模接口；它不自动识别真实人类的目标与价值，也不负责替用户选定 trade-off。该模型的冲突表示带来非凸学习，合成 expert 产生标签的模拟对照不证明真人偏好或下游 RLHF 获益，独立评价划分亦须另核。额外标签审校、目标表示、拟合与多目标 policy 回归都付费；目标、标签或拟合资格不足时，保可信二元子集、显式分项结果和人工澄清，不把所有 incomparability 压成一个平均 reward，亦不由多维概率模型批准普遍 Pareto 最优与安全。<!-- source-family:SF-2026-ARXIV-2607-11432 -->

Reward Model 的内部特征也可以先用于审计训练数据，而不是在部署时直接改 activation：在指定评分器与偏好人口上训练并适配 SAE，用 chosen/rejected 的特征差提出需复查的 pairs，再将审校后集合交给新的 Reward Model 训练。Feature score 只是筛查提案，不是安全语义真值，不能自行翻转标签、删除争议样本或认证因果中介；原始 pair、选择规则、字典/层与新旧评分器身份都应保留。这个数据消费者分支与把某些特征归零后重建 hidden state 不同，后者也不能代替重训后的独立评价。[受限偏好数据对照](https://arxiv.org/html/2507.00665v1)表明安全与 chat 排名可以不同步，筛除更多也会损伤切片；它只测试小型 Reward Model，不证明下游 policy 行为或所有能力保持。SAE 制备、全部编码/复查、重训和安全/效用回归都付费；特征支持不足、选择偏差或质量退步时，保留可信原始偏好对、人工争议处理与原评分器，不把可解释名称或较高 reward 当作发布许可。<!-- source-family:SF-2025-ARXIV-2507-00665 -->

若希望改变当前搜索的候选排序，而非准备下轮训练数据，特征的消费者可以改成推理时的 beam ranker。[CRA 的受限实验](https://arxiv.org/html/2508.04216v1)冻结生成策略与原 Process Reward Model，从原评分高但已知错误等样本筛选 SAE 坐标，有限替换激活并重建，再将多次评分加权用于排序。它改变的是搜索比较信号，不是生成策略的参数；按旧分挑样、重建误差和经验权重也不保证识别出因果混杂。要分开核对评分器、生成模型、支持内与分布外样本的实际正确率，并计入轨迹与激活采集、SAE 制备训练及各次重评分成本；校准或预算不成立时，回到固定评分器，仍用独立结果检查来验收。<!-- source-family:SF-2025-ARXIV-2508-04216 -->

偏好审计还可先分开“响应之间哪些差异可被测到”与“这些差异是否关联给定标签”：不让偏好方向参与字典学习，先从同prompt两响应的embedding差训练稀疏特征，再用保留的pair标签估计各特征与选择的关系。这样可提出某份偏好人口漏掉或反向标记了哪些可读差异，区别于从已训练Reward Model内部反推其特征；字典、embedding、pair顺序/符号、描述器和标签来源仍是不同产物。不同域各训的basis也不能仅因描述名称相同就当同坐标。

[WIMHF的受限偏好审计](https://arxiv.org/html/2510.26202v1#S3)支持这条测量与表达分责，不让可预测的label关联变成人类理由或因果中介。描述先经过选择、相关又只控制有限混杂，解释率和Reward Model正确率不是同一分母；原文主文与附录的过滤人口还相反，不能补成唯一已核清洗配方。按特征重标后小型Reward Model的安全评价改善，不是已训练生成policy的真实安全。编码/字典与描述搜索、标签审校、重训和独立偏好/旧能力回归全计费；人口、特征支持或质量不合时，保原pair、可信人工争议处理与原评分器，不以可解释名称批准自动翻标、普遍心理解释或发布安全。<!-- source-family:SF-2025-ARXIV-2510-26202 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-01831:start -->
Preference contract 还必须显式包含“谁偏好什么”。把所有 pair 压成一个 universal-quality ranking，在用户目标一致时最简单；当用户对长度、风格、风险或领域有不同取舍时，同一 response pair 可能出现相反标签。Reward Model 的输入因此可以加入版本化 preference profile，并用语义等价的 profile paraphrases 检查表示是否稳定：

```text
prompt + candidate pair + explicit preference contract
→ conditional reward comparison
→ paraphrase-consistency and held-out preference slices
→ downstream policy evaluation under the same contract
```

条件化获得个性化表达，却新增 profile 获取、隐私、prompt injection 和未见偏好的 extrapolation。synthetic English preferences 只能证明 intrinsic ranking/generalization，不能证明真实用户分布、跨文化价值或 PPO/DPO 下游收益；缺少可信 preference identity 时，分开训练窄域 reward、请求澄清或保留通用保守 baseline 更合理。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-01831:end -->

目标还可能是一份明确选择的群体分布，而不只是对回答作相对排序；此时须把规范性target、probe测量与语言能力分开。先把各组probe的负loss取指数再归一，能表示相对倾向，却会消掉共同退化：两组loss同时从2升到3，归一后仍各占一半、对uniform target的KL仍为零，绝对perplexity却升高。这是测量的不可辨识方向，不是已经观测到的训练实验。[受限目标分布对齐](https://arxiv.org/html/2510.06354v1#S3)据target偏差调节训练压力，不能靠更小KL或EMA/权重下限补回这种能力验收；同样的分布分数可以伴不同原任务损失。Target应声明其人群、时间与规范来源，probe词对/模板、模型/tokenizer、更新权限及独立能力指标也须同版保存；经验人口比例不是自动正确的公平目标。全部probe、语言训练、动态权重状态与独立能力/分组回归均付费，打印的完整adaptive recipe未闭时不补实现。相对偏差改善而绝对能力、代表性或数值不合时，保明确固定目标/权重、原policy与人工规范审查，不由均衡分布或一个综合bias指标批准真实公平和无损能力。<!-- source-family:SF-2025-ARXIV-2510-06354 -->

## Human feedback 不等于统一人类价值

标注结果受 rubric、文化、组织 policy、任务和标注界面影响。多数投票会掩盖少数群体偏好，专家任务又可能无法由通用标注者可靠判断。

系统需要记录：

- Label source 和 population。
- Rubric/version 与 policy change。
- Agreement、tie 和 uncertainty。
- Sensitive slices 与 appeal/escalation。
- Synthetic/AI feedback 是否混入。

原问题和候选回答没有改，人得到的证据视图也可能改变最后的比较。[DxHF 的受限对照](https://arxiv.org/html/2507.18802v1#S6)先拆分回答中的主张，再把相关段对齐展示，保留返回原文的路径，最后仍由人给偏好。在所测非专业题上，界面提高了与既有多数偏好的符合率，却增加每次比较用时；不能凭更一致推真实效用、拆分器因果或训练效果。除人口和 rubric 外，还要保存界面及拆分器版本，按对齐错漏、关键反例回读、独立复标和每个有效标签的总费用验收。原文不可读、自动对齐不可靠、或遇到无资格判断的专业题时，应保原文对照、可信专家或弃权，而不是让辅助分段直接代人提交标签。
<!-- source-family:SF-2025-ARXIV-2507-18802 -->

更准确的名称是“使用特定 feedback process 优化模型”，而不是宣称模型已与抽象的“人类价值”完全对齐。

从人的反馈提取原则时，当前任务中的偏好理由与脱离具体任务表达的一般价值应作为两条来源流：前者能解释这次比较，却可能看不见已被满足或罕见风险的原则；后者补充更宽目标，却不自动反映同一人群的具体选择。可以分别生成、聚类并按偏好预测或多样性/共识代理排序，合成 candidate constitution，但来源人口、任务条件、聚类与排序版本应保留，stakeholder discussion 与 ratification 才决定是否批准。[受限两流实验](https://arxiv.org/html/2601.18760v1)用不同数据人口，局部人类偏好和小安全切片不能认证组合因果或民主合法性。模型误读理由、代表性缺失和冲突观点压缩仍需处理，生成、标注与讨论也计费；来源不匹配或批准缺位时，回直接征询、窄域显式原则与独立审核，不把聚类后的高分候选冒充共同意愿。<!-- source-family:SF-2026-ARXIV-2601-18760 -->

反馈类型还决定观测模型，不能把 preference、demonstration、ordinal rating 和“何时停止”直接当同尺度 reward 相加。一个条件分支用共享 latent reward 连接它们，但分别写出 Bradley–Terry 比较、基于 Q 的 Boltzmann demonstration、ordinal likelihood 和依累计 regret 变化的 stopping hazard；未观察到停止时也须保留 right-censor 信息，而不是伪造一个负面评分。变分推断同时拟合 reward 与辅助 Q，使不同类型提供互补约束，但依赖给定 latent reward 后的条件独立和各自 likelihood 合理；这与下文 rater identity 校准、迟到反馈队列是不同问题。<!-- source-family:SF-2026-ARXIV-2602-15206 -->

[MAVRL v1](https://arxiv.org/html/2602.15206v1)的反馈由已知 reward/Q 模拟，生成与拟合采用同类模型；固定每种反馈数量后合并多种类型，总反馈量也增加，不能解释为同总标注预算的纯优势。CartPole 某组合 return 12.2 低于 rating-only 的69.8，EPIC 的 shaping/scale 等价也不提供 cardinal reward 真值。环境扰动测试重新训练 policy，不是原策略的零样本安全证书。真实人口相关、模型错设或 censor 机制未知时，应分别校准反馈类型、保留可信偏好监督和独立 held-out 行为验证，而非强行统一；likelihood 推断与收集成本仍须计入。

### Reward Heterogeneity 同时存在于 Rater Identity 与反馈时间

把 reward 当作同尺度、同步到达的标量，在 rater 同质且反馈能在 update 前返回时是合理的；现实约束同时来自身份异质性和时间异步性：不同 rater 的 offset/slope 不同，慢 verifier 或人工反馈又可能晚到数个 gradient step。RLHF 状态因此需要同时持有 rater identity、calibration slice/shrinkage prior/version，以及 pending reward queue、age/kernel、originating policy/importance ratio 与 reinjection mass。每位 rater 的 held-out affine calibration 可用 empirical Bayes 向总体收缩；迟到 reward 则以 clipped residual 进入后续 advantage。论文分别在 PRISM/PluriHarms 与 tabular MDP 上报告 RMSE 改善和最高 47.9× bias reduction，但没有证明非线性或 adversarial rater、online drift、large-scale RLHF 稳定性与生产 queue failure。稀疏 rater 回退总体 calibrator 并抽样审计；delay/mass 假设失效时等待慢反馈或采用 bounded synchronous update。

标注者差异还可能是比较方向的系统性反转，而不只是 offset、尺度或随机噪声。一个受限分支联合学习 reward 与正、零、负 expert trust，让稳定反向的比较贡献反号信号；零信任则不据此提供方向。识别依赖共享且有非零 reward 差的比较支持与连接条件，reward/trust 同时反号仍可产生同样的观察，因此方向锚点不能由 joint fit 自签。[受限控制任务实验](https://arxiv.org/html/2601.18751v1)使用模拟 experts，更多反馈也能恶化结果，单个 global trust 不说明不同 context 的资格。应保留 annotator、比较图、信任版本与外部方向核验，并支付联合拟合和反馈成本；正文与算法的精确权重因子未闭合，不拼成保证。支持不相连、可靠方向未知或真实反馈漂移时，回零权重争议隔离、已校准非负信任与独立人工审核，不把负信任解释为“已恢复真实价值”。<!-- source-family:SF-2026-ARXIV-2601-18751 -->

## 从人群差异到多目标聚合

先识别谁偏好什么，才能决定怎样聚合。个体模型、共享低秩 basis、群体权重与逐项约束是不同选择：共享表示节约状态，并不替群体决定应当牺牲什么。

严格单调递增的变换能保住同一个 prompt 内候选回答已有的严格排序，却可能改变分差；当策略优化的是期望奖励并扣去 KL 惩罚时，旧排序并不保证两种奖励得到相同的策略。[一条 Bradley–Terry 分支](https://arxiv.org/html/2402.00742v1#S4)为每个目标选定参考回答，把相对评分差转成“胜过参考”的 log 概率。只有给定同一个 prompt 和回答后，各目标的比较事件**联合**条件独立，逐项 log 概率相加才对应“全部判好”的 log 概率；边际分数本身不能确定联合概率。参考回答或评分器变了要重验，人类偏好和必须满足的约束仍需独立检查，不能用聚合奖励代替。

### Pluralistic Aggregation 不能把 Group State 压成一个平均 Reward

#### Reward Basis、Jury 与时间权重是三种不同状态

直接为每个人群训练独立 reward model，能保留差异却难以扩展；把所有偏好平均又会抹掉少数群体。一个中间分支先学习低秩 reward basis，再由显式规则筛选 jury membership，并随时间更新各群体权重与策略。Basis owner 只表示可复用偏好方向，governance owner 决定谁进入 jury，deployment policy 持有当前权重；三者不能由同一聚合器静默改写。

这种分解提高可追踪性，却引入 basis 误设、代表性偏差、时间漂移与治理成本。群体少且目标稳定时，独立模型或固定多目标 reward 仍可用；无法证明代表性时，应报告分组结果并保留人工决策。现有 exact-v1 只支持作者的偏好数据与民主过滤设定，不建立普遍社会合法性。<!-- semantic-body-binding:SF-2026-ARXIV-2605-01642 -->

低秩分解还可以支持少样本个体适配，而不把每位用户都变成独立的大模型：共享 reward basis 与初始混合权重，用该用户的 support pairs 只更新低维权重，再以分离的 query pairs 更新共享 basis 和初始化。Query loss 可以提高难适配用户在 outer 更新中的权重，但它是当前模型的损失，不是用户价值真值或逐人最坏风险保证。[受限 meta-reward 实验](https://arxiv.org/html/2601.18731v1)中最难一成用户仍可低于随机准确率，重加权也只有有限增量；少量显式静态偏好不验证漂移、隐式噪声或下游 policy。应绑定 user/support/query 身份，分别计共享训练、个体适配与标注成本；低维参数少不认证全链费用更低。用户信号不足、query 支持失配或困难切片不稳时，回退固定 basis、独立窄域 reward 或请求澄清。<!-- source-family:SF-2026-ARXIV-2601-18731 -->

少量偏好标签也不一定足以为每位用户识别独立reward；与只适配低维basis权重不同，还可先用较宽的无偏好标签轨迹学习公共表示，再把标签预算集中到少量群体head。一条[受限偏好聚类分支](https://arxiv.org/html/2607.12466v1#S3)先以state-action预测下一state差，冻结encoder后按每用户标签likelihood与固定cluster prior反复分配cluster，只训练各cluster的reward decoder；未分入该cluster的用户仍以小正权参与拟合，避免小群暂时无标签时head完全失去支持。这以粗粒度共享换取稀疏拟合的稳定性，却也混入群外监督；K决定后续要训练和维护的policy数，不是自动发现真实用户类型。状态预测表示可能丢掉偏好真正关心的属性，冻结后不能靠更多head把已丢信息补回；cluster的likelihood、紧密程度与社会福利代理也都不认证真实人类满意或少数偏好保护。作者只在脚本用户与有限控制任务上验证这条分工，不把理想leaky-ELBO的坐标目标当实际Adam更新逐步单调保证或语言对齐效果。表示预训、K组head/ensemble、离线policy重训、用户标注与独立分组效用回归均付费；群体支持、漂移或真实效用不足时保显式偏好、较少共享模型，数据充足时继续用个体适配，并由用户与规范owner决定可接受的聚合，而非让cluster自行取得治理权。<!-- source-family:SF-2026-ARXIV-2607-12466 -->

Preference 还可以由当前 prompt 提议，而非固定为一个用户的长期混合权重。一条受限分支从 prompt embedding 预测多目标权重，将其投影到 policy 的末层 hidden 接口；内层筛选高奖励回答再适配响应接口，外层以 next-token 与朝固定 reward-softmax 的约束更新 preference predictor。[必要交替更新与消融](https://arxiv.org/html/2604.24178v1)支持这种条件化设计，不是已验证的完整 meta-hypergradient，也不把奖励模型的未统一尺度当真实人类价值。冻结基座不等整个 policy 输出不变，条件权重上的平均 reward/Pareto 图也不证明人类 Pareto 最优。双层训练、拒绝采样、多个 reward models 与调温均付费；权重、评分或原能力回归时，保留显式固定权重、独立人评与原 policy，不让 prompt 预测的偏好代安全约束或用户选择。<!-- source-family:SF-2026-ARXIV-2604-24178 -->

支持集大小还要与训练人口的独立信息分开。假设先从目标人群分布独立抽取 `m` 个评分者 block，再在每个 block 给定该评分者的条件分布独立取得 `n` 对比较；令 `H` 表示抽到的评分者，`loss` 表示单对比较的预测损失。对一个固定的、有界损失的偏好预测器，block 平均损失的方差可分成 `E[Var(loss|H)]/n + Var(E[loss|H])`。若再对 `m` 个独立 block 等权取均值，两项都除以 `m`。因此增加同一 block 内的比较能减小第一项，却不会在这个界中压低评分者之间的第二项。因此不能把 `m*n` 条 pair 直接当作 `m*n` 份独立人群信息；这里的 `m` 是允许有放回抽样的独立 blocks，也不是数据中唯一用户数量。人群代表性、条件独立性与 loss 身份都属于 reward 训练数据合同，而不由 pair 总量自行保证。<!-- source-family:SF-2025-ARXIV-2503-17338 -->

[必要采样分析](https://proceedings.neurips.cc/paper_files/paper/2025/file/761bc7f095f927e5a5de31ed4154bb45-Paper-Conference.pdf)给出的是限定采样模型下的泛化上界，不证明固定人群一定存在同样的实际误差下界，也不导出一人一条比较的通用最优收集法。训练后再选择预测器，还需承担模型族复杂度；允许个体条件的更大模型族可能减小近似风险，却不保证总误差或下游 policy 改善。它增加评分者招募、身份治理、隐私与配对标注费用，不能只按 pair 数宣称同预算。采样相关、代表性或支持不足时，保留固定 basis、同质人口下较小的通用 reward 模型与独立 held-out 人评，不由更多数据或个性化标签给真实用户偏好、安全或发布授保证。

Federated RLHF 用平均 group reward 聚合更新，在群体偏好近似同质且每组信号质量相当时简单有效；群体对齐程度、样本量和历史收益不同后，平均会让多数或高分群体持续主导，直接取最差群体又可能牺牲整体可用性并放大噪声。

个性化还须区分客观题的参考答案与表达风格，而不能只把各persona的偏好reward平均。一个离线分支让同一policy的多个group条件实例回答同题，环境比较joint responses后反馈，再将每个action及其后续回报冻结为训练轨迹；客观正确、跨组差异和风格满意分别计分，部署仍由单个条件实例作答。[TriAlign的有限对照](https://arxiv.org/html/2606.01755v1#S4)支持这种数据/反馈接口，不让模型judge、群体共识或NSW名称认证真值与worst-group保证；部分显式偏好切片仍有准确率或公平指标反退。离线权重另须核return正域、标准化与目标映射，全部persona合成、交互、judge和训练计费；参照、群体代表性或回归不合时，保独立客观验证、显式style约束与原policy，不由平均满意度批准事实一致或普遍公平。<!-- source-family:SF-2026-ARXIV-2606-01755 -->

自适应 pluralistic aggregation 可以根据每个 group 的历史 alignment reward 调整 PPO 使用的群体 reward 权重。在这里的实现分支中，服务器生成回答并广播给群体；客户端用冻结的偏好预测器和本地 few-shot 数据产生逐回答 reward，服务器聚合这些 reward vectors，再更新中央 policy。这不是客户端参数更新的联邦平均。聚合 owner 必须保存 group identity、reward/evaluator revision、历史窗口、权重变化和 fairness/utility decision；客户端提供评价信号，不能自行改变全局公平目标。收益是把 worst-group 与 overall alignment 放入同一显式 trade-off，代价是 group 定义错误、历史漂移、权重振荡和隐私泄露；原始偏好数据不出本地，也不等于返回的 reward 已有差分隐私保证。

群体标签不可信、样本过少或权重不稳定时，应回退有界平均、min-group constraint 或人工 policy review。公开结果只覆盖 GLOBALQA、OQA 与三类模型设置，不证明未测人群、文化或 preference protocol 的公平性。

<!-- source-family:SF-2026-ARXIV-2604-04261 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-21822:start -->
当不平衡 crowd preference 同时混入 user-specific goal 与真正共享的 safety penalty，单一平均 reward 可能让多数
context 接管排序，调权也无法解开两种责任。一个条件分支先验证 shared-safety 假设，再从 preference data 学习
一组低层 behavior skills，冻结 skill policy，由 downstream controller 只在该 support 内组合任务行为。Preference
owner、skill owner、task controller 与 hard-safety gate 必须分权。它用较少 scalar entanglement 换取 offline data、
skill coverage 与 latent-basis 成本；共同安全目标或 skill expressivity 不成立时，应回退分组报告、显式 safety cost /
hard gate、独立 task baseline 与人工裁决。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-21822:end -->

### 多目标 Reward 的 Bottleneck 聚合不能冒充 Hard Constraint

算术均值在多个 reward channel 尺度相近、允许相互补偿时最简单，却不能证明每个 must-have criterion 都满足：一个目标的高分
可以掩盖另一个目标的失败。先把每一项在同题候选间标准化，记某条回答各项的读数为 `z_j`。显式方差惩罚从均值里扣掉这些读数的方差乘以惩罚系数；SoftMin 则算 `−log(mean_j exp(−k*z_j))/k`，其中 `k>0` 是**逆温度**。对各项求导，敏感度正比于 `exp(−k*z_j)`：当 `k` 很小时接近等权，增大 `k` 才会把压力集中到低分项。
两项分别为 `(1,−1)` 与 `(0,0)` 的回答均值都为零，取 `k=1` 时前者的 SoftMin 为 `−log((e+1/e)/2)≈−0.434`，后者为 0。若两份回答都违反同一条必须满足的库存规则，改用后者仍不合格。聚合改变了候选之间的相对分数，而且这里的低分只是组内相对落后，不代表越过了绝对合格线。聚合方必须记录每路定义、归一化、温度或惩罚系数及其调度，优化器只消费本轮
冻结的合成 reward。<!-- semantic-body-binding:SF-2026-ARXIV-2605-05750 -->

这条分支可能改善短板，却会按当前相对得分而非明示优先级放大噪声；过高的
逆温度或过早强调最低项还可能导致训练崩溃。真正不可补偿的 safety、schema 或 execution constraint 仍需逐项报告并由
deterministic gate 拒绝。作者证据只覆盖 HealthBench、GPQA、tool-calling、Qwen2.5 等所测条件（逐题 5–17 项 rubric，工具任务为 2 项），且对 group size、
schedule 与噪声敏感；channel 校准不足时回退分项 reward、保守均值或 hard gate。

多目标还可能拥有不同的分母，不能先把它们都改写成“像参考答案”。当输出是一组可独立核验的批评或检查项时，可以逐生成项检查其前提是否受输入支持、是否实质影响目标主张；另以去重后的已知参考问题集测覆盖，每个参考即使被多项命中也只计一次，再把两轴聚合为训练奖励。[一项受限评审训练](https://arxiv.org/html/2611.17834v1#S5)据此把“正确而有用的生成项比例”与“已知问题覆盖率”分开：未命中参考的新问题不自动错误，只提高参考相似度也不授前提正确。去掉任一评分/匹配环节的反侧支持该人口下的取舍，不证明F1或共享judge是真实质量的充分条件；提取的主张、reference缺失和判分器误差仍进入奖励。所有标注/抽取、评分器训练、逐项判断/匹配、policy rollout及独立事实核验均付费；参考、判分或真实结果支持不足时，保留分项报告、可信人工/确定性检查与原policy，不由较高aggregate或模仿人类review批准完整覆盖、接受决定和安全。<!-- source-family:SF-2026-ARXIV-2611-17834 -->

辅助判据也可以乘到主reward上，而不是与它直接相加；此时先要核验主尺子的符号和零点是否有任务含义。[一项受限复合目标](https://arxiv.org/html/2510.04214v1#S4)让辅助信号形成区间为零到二的倍率，但正辅助不必减轻惩罚：主分为−1、辅助贡献为0.5时，结果是−1.5而非更接近零；辅助为零则仍保留原主分，主分为零才会把辅助全部消掉。给主reward统一加常数虽不改变原排序，却会改变各回答获得的辅助贡献，所以这不是对任意reward-model标尺不变的偏好，也不由倍率裁剪得到KL、advantage或参数更新硬界。主评分、辅助判据/归一化、符号约定与复合版本须一起保存，分别验原任务、辅助目标和行为回归；LoRA或省去reference不会自行保证稳定。全部奖励调用、标注/过滤、policy训练、选点与独立回归均计费，不同训练passes、采样和评审人口不当同预算算法因果。零点/符号或独立质量未校准时，保留分项报告、已校准固定聚合和原policy，不能由局部业务分或受限乘子批准通用对齐、无KL稳定和真实安全。

<!-- source-family:SF-2025-ARXIV-2510-04214 -->

有可信最终verifier又有示范分布时，辅助奖励还可只在通过者上生效：以选定feature表示训练discriminator分辨示范与通过验证的policy输出，再把它的分数乘binary pass送回策略。[受限对抗分支](https://arxiv.org/html/2607.01181v1#S2)把结构/风格匹配与任务测试分开，feature可去推理trace、保代码或摘要属性，却也决定了哪些捷径会被忽略。Failed输出此项为零不等整个policy按正确性字典序最优，分数较高的较低pass策略仍可能获得更高乘积；将期望写成pass率乘feature平均时，还必须使用通过条件下的人口，不能把filtered/historical负样本自动替成当前无条件policy。实际非平稳discriminator、温度、buffer和校准预算共同影响训练，proxyverifier也可能被hack；局部风险降低与示范相似不授永不作弊、真实人类质量或通用divergence最优。全部示范/feature、额外模型训练与缓冲、verifier/rollout和独立gold任务回归计费；信号、示范资格或净质量费用不合时保原可核奖励、分项报告/固定已校准聚合与可信执行门，不让风格classifier接管正确性与安全授权。<!-- source-family:SF-2026-ARXIV-2607-01181 -->

多目标reward的聚合时点还可能改变部署输入，而不只改变训练权重。对先算各目标期望再取utility的SER，与先对一次实际累计reward取非线性utility再求期望的ESR，不能默认使用相同状态；若policy训练为读取state与已实现的累计reward，冻结参数只停止更新，并不会消除后一输入。即使transition条件下的平均reward模型完全正确，也不能从均值恢复随机路径实际取得的reward；两条路径分别得到(4,0)与(0,4)时，把它们都换成(2,2)会丢失已实现信息，并把训练接口换掉。<!-- source-family:SF-2026-ARXIV-2604-15757 --> 例如两条路径各半、效用取两项的较小值，SER 得 `min(2,2)=2`，ESR 却是两个零的平均。若还能再给一项补 1，看到真实累计值的策略能挑缺的那项补；只看到共同均值就区分不了这两个动作。

[这项概念性反例](https://arxiv.org/html/2604.15757v1)限定于相应非线性utility、随机reward和增广policy，不证明全部MORL或普通scalar-RL都必须额外reward输入；确定性或仅终端reward等情形仍可能无需它。需要这条分支时，应按部署实际可见的reward或历史接口训练与验收，保留utility、累计规则及真实sensor/model身份；rewardmodel、测量和状态维护也有费用。无法在部署取得原输入时，应重定义可观测状态并重新训练/评价，或保留适用的普通目标与policy，而不是直接删除字段后沿用原保证。<!-- source-family:SF-2026-ARXIV-2604-15757 -->

偏好分布也可以只改变完整候选的选择，而不更新 policy：在同一 realized pool 内，保留多位评分者或代理扰动的 score 样本，对 `β>0` 用 `Vβ=−log(mean(exp(−βr)))/β` 得到较悲观的经验价值，以 `mean(r)−Vβ` 表示相对均值的 risk premium；另可先保留 near-best value 候选，再按 disagreement 选择。这里重加权的是给定评分分布，不是重新生成候选或识别全部用户风险，score 尺度、β、归一化与 pool 身份必须一起保存。[DARC 的受限对照](https://arxiv.org/html/2603.08145v1)不把 rewrite/RM 分散等同于真实人群异质，低争议也不证明事实正确；LCB 要求的采样与 proxy closeness、跨 prompt 的尾分数和每个用户的 tail 是不同验收对象。原证 τ 选择的目标口径不一，空可行集回全 pool 也不是硬风险 cap，因此不把这条 recipe 授为安全过滤。所有候选生成、rewrite/筛选/重试、RM/多 scorer、开发集校准及独立人评均计费，局部 latency 不签全链净收益。代理、尺度或可行集失配时保留原 mean selector、固定可信预算、独立 held-out 人评与明确 abstain/hard gate，不由 soft-pessimism 批准行为。<!-- source-family:SF-2026-ARXIV-2603-08145 -->

风险对象还可以从多评分者分歧转到环境return的低尾：先在声明的hazard重标离线数据上学习分布critic，以较低一段quantile的均值给生成式actor提供目标，再沿完整diffusion/flow动作生成路径反传，同时保留原score/velocity匹配的BC项。[受限RAMAC接口](https://arxiv.org/html/2510.02695v1)分开风险模型、动作分布与行为约束，不把拟合quantile认证为真实尾风险，也不把逐state目标直接等同完整轨迹CVaR最优。有限同state行为/策略forwardKL可约束支持外质量的上界，却不让更低KL保证实际OOD更少，nativeBC的MSE亦非该KL；全数据action近邻不检查当前state的条件支持。须共同保存风险reward/return时域、critic与tail采样、actor完整路径/BC及行为数据身份，并独立验尾校准、任务效用和条件支持；原表mean与lower-tail、horizon/聚合身份未合前，不采用统一优势排名或安全结论。全部重标、双critic、生成路径反传、BC、选参与环境回归都计费，有限低尾改善可伴均值或单任务反退；风险、支集或预算失配时，保留原期望目标/保守离线策略、可信行为数据和独立执行gate，不由低近邻率或高代理CVaR批准真实行动。<!-- source-family:SF-2025-ARXIV-2510-02695 -->

均值RL很少采到的低reward尾部，也可交给另一份mass-covering proposal寻找，再以SNIS估计其在原policy中的权重并降低相应序列概率。[RePULSe的受限分支](https://arxiv.org/html/2510.21184v1#S3)把保护的原分布、寻找尾部的proposal与最终reward分开；有限样本/支持与proposal覆盖仍可能失真，低reward proxy不等真实危险。主要优势依接近收敛/较高KL条件，低KL继续训练基线可更好；约双采样与半policy更新不能隐藏在固定sample数里。Proposal训练/搜索、importance估计、全部策略更新与独立攻击/效用回归均付费，短输出/有限模型与少量GCG提示不授流量尾安全。尾覆盖、校准或预算不合时，保原均值目标、可信安全数据和执行边界，不由更少受测坏样本批准全面安全。

<!-- source-family:SF-2025-ARXIV-2510-21184 -->

聚合之前还要问判据从哪里来。全局质量分在目标稳定、人工尺度已校准时简单，却可能让开放式输出靠自我赞美或表面格式取得高 reward；一个受限分支先为同一输入生成多教师候选，与初始 student 输出比较，只把共识中尚未满足的部分转成带严重度权重的 binary criteria，再冻结为逐样本 rubric。训练 rollout 随后由文本 judge 逐项检查是否表达这些规则，以权重归一的通过率产生 reward；教师与 writer 的大模型调用前移到制备阶段，训练并非每步重新投票或刷新 rubric。这与下文从 verdict pattern 推断质量的测量器不同：这里改变的是评分尺子的来源和覆盖对象，后者消费已经定义的判据。

缺口导向也留下一个新的盲区：初始已经正确的部分被排除，后续补齐全部 criteria 不保证其他事实仍正确，更不保证教师未提到的错误被覆盖。只读规则和 caption 的文本 judge 不能重新看到原图验证事实，共识与匿名教师身份也不认证独立真值；committee、初始 student、criterion、权重和 judge revision 应共同保存，并以独立视觉证据和保留任务验收。原稿的共识阈值与 prompt 口径不同，必须先锁定实际规则，不能自行修成可复现 recipe。[必要方法与直接反侧](https://arxiv.org/html/2603.09160v1)支持有限 caption reward 分支，但模型 judge 偏好和均值提升不授普遍优于人工或无遗忘，部分保留任务仍退步。教师制备、全部逐项评分、rollout/训练与独立审核均计费；规则饱和、遗漏或质量—费用不改善时，保留完整人工 rubric、原 reference/SFT 与独立 outcome gate，再考虑受控更新尺子，不让模型自行宣布 verification 已闭合。<!-- source-family:SF-2026-ARXIV-2603-09160 -->

逐题尺子也可以直接从原指令生产，而不先比较教师回答与student缺口。一条[受限长文训练分支](https://arxiv.org/html/2509.04903v1#S3)先让大模型提出显式要求及补入的质量期待，并生成建议长度范围，再把固定checklist交给较小verifier，对同题每份完整候选给逐项三级判定，汇成RL奖励。这里改变的是判据的生成来源；评分器权重可以不更新，但每份候选仍需逐项调用它，这不是每步重新定义用户意图；用户明说的限制、模型推断的期待与推定长度必须保留各自来源，后两者不能自动取得用户硬约束或事实真值权限。更细判据可提高局部区分，却会增造要求、重复加权或遗漏原请求，均值和长度奖励也允许互相补偿；应另验真实要求、保留任务与独立人评，不让较大reward方差自行证明更可靠。大模型制备、全部逐项调用、rollout与训练、解析重试和独立校准都计费，同小verifier或同训练步数不等同预算。判据、长度单位、原任务效用或净成本不可靠时，保留人工/固定rubric、原reference或SFT与独立must-have门，不让模型补出的尺子为自己的优化结果签发质量或安全。
<!-- source-family:SF-2025-ARXIV-2509-04903 -->

逐项rubric还要限定谁能看什么、谁有权判分：可确定检查的criterion，让文本extractor只从候选提取原始值，由独立verifier读取隐藏target评分；其余criterion才交读文字reference的fuzzy judge，不能把extractor自报“正确”的Boolean再当验证。源图对两条执行路径都可隐藏，以避免评分者替候选重新解题；前提是rubric/reference可信，此时检查的是候选是否表达所需内容，不是重验视觉事实。[RLR3的受限audit](https://arxiv.org/html/2605.30244v1#S5.SS5)支持target-copy与self-answering两种shortcut的权限区分，但默认路径仍有误放行，teacher共识、JSON合法和确定函数也不免除上游标签/抽取错误。组内分数remap改变尺度，层级gate还须明文规定partial-credit：所测规则容许一项partial、拒两项partial，并非所有essential皆完美才有reward，更不等部署安全gate。多教师制备、GenRM训练、逐criterion执行、全部rollout与独立审核均付费；判据、输入权限或校准失配时，保留原outcome verifier、可信人工rubric与独立视觉证据，不让更多criteria或更细分数自签防hacking。<!-- source-family:SF-2026-ARXIV-2605-30244 -->

规则任务若能独立产生可信目标状态，verifier 还可直接读取该 reference，逐项比较生成结果，避免同时承担“由初态推演目标”与“检查候选是否满足”的两份工作。这里的 pairwise 是候选与目标图比较，不是 winner/loser 偏好；参考状态也不消除视觉误判，非唯一解更须明确允许结果集合。[受限规则游戏与视觉生成对照](https://arxiv.org/html/2610.22355v1)支持这条信息权限分工，但理想分解的保序结论依赖无损要求与正确局部判断，不能直接授给学习到的 judge。分解过细还会重复加权或增造要求；参考制备、额外视觉输入和逐项评分均付费。只需决定是否继续编辑时，原 binary gate 仍合理；reference 不可信、目标开放或判断失配时，保留 pointwise/rubric 与独立规则执行器，不由更细分数签发正确性或开放世界推演能力。<!-- source-family:SF-2026-ARXIV-2610-22355 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-35646:start -->
加总rubric点数适合判据尺度清楚、优先级由任务owner明确的场景；判据难度与区分度不同后，同样总分可能来自不同verdict pattern。一个条件测量分支令各criterion通过概率随共同scalar quality严格上升，在给定quality后条件独立，用题目和criterion文本预测difficulty/discrimination，再以verdict likelihood和prior推断reward。该scalar是模型相对的测量，不是正确性或安全真值；在线校准改变测量参数，也应同policy版本分账。

固定测量器后，可按当前rollout quality估计未评criterion的Fisher信息，每获得一次verdict再更新推断，避免把固定高权重当每个quality区间的最优评估。[Rubric IRT v1 §3–5](https://arxiv.org/html/2609.35646v1)的局部信息界依赖monotone/条件独立模型，不能把likelihood score的界授予MAP reward或完整policy；judge相关性和latent误设会破坏解释。额外测量器训练、校准和选择都有成本，RubricBench半预算也有退步。独立truth、must-have gate与分项结果仍须保留，目标不共用scalar、校准失效或预算宽松时回退完整rubric/既有固定聚合。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-35646:end -->

对判据的自报置信信号也可以先在同类任务中汇聚，再供同类每份回答使用，而不为每条回答即时学习一个controller：一条[探索性奖励设计](https://arxiv.org/html/2509.04501v1#S6)让judge对各rubric给理由、分数与自报confidence，按声明的能力类别平均每项confidence，再与任务owner给定的优先级共同形成reward，随后才在同题候选间居中为advantage。共享的是类别级评分信号，不是每样本真实不确定性，也不让自信代替正确性或用户优先级；类别、样本组成、judge与刷新时点改变，所有相关回答的尺子都可能变化。原稿仍是待实验提案，既有逆方差均值比较依赖假设，不验证自报confidence已校准或任意加权都减方差；其原聚合尺度也不等一般归一加权均值，缺值、全零与独立任务回归须另验，不能自行补成训练recipe。rubric制备、全部逐项judge、聚合校准、重写候选和policy训练都计费；信号未校准、类别迁移或质量/预算不合时，保留固定已校准权重、可信outcome与独立must-have检查，不由更多理由或高confidence签发有效学习与安全。
<!-- source-family:SF-2025-ARXIV-2509-04501 -->

同质文本输出可以共用 string matching；回答同时包含正文、公式与表格后，先要分清每路 reward 在比较什么，再讨论如何聚合。一个 format-decoupled 分支分别比较 text edit similarity、公式的 LaTeX token overlap 与表格结构，再只对 ground truth 中非空的类型取平均。此时 type membership 决定了每个样本的分母；缺少某种类型不等于该项通过，也不能把没有参考对象的分项默认为满分。Reward owner 应版本化类型划分、匹配对象、eligible population 及 regex/parse 失败口径，聚合器消费这些定义，不能通过改变分母静默改写目标。

分工能减少一种 string metric 对异质对象的误判，却不提供全格式正确性保证：公式 BLEU 不等于数学或表达式语义正确，table TEDS 不等于全部格式有效，平均分也不证明每路都满足。作者在同一 Qwen3-VL-4B 文档解析设置中的分项消融支持局部 reward 分工，text 指标并非随整体分数单调改善；难度过滤的不同样本比例也不是等预算比较。格式拆分增加 parser、参考对象维护与分项校准成本；输出同质、类型抽取不稳或语义要求未被代理指标覆盖时，应回退已校准的单项匹配、分项报告与独立 semantic/validity gate，不能让聚合 reward 替代验收。<!-- source-family:SF-2026-ARXIV-2601-08834 -->

布局奖励还可以选择集合级几何，而不先决定哪一个预测框对应哪一个实例：把同类别的所有box分别取union，用区域交并比比较，再另按reading order连接文本计算edit similarity。[受限解析训练分支](https://arxiv.org/html/2607.07836v1#S4.SS3)借此分开空间覆盖与文字内容，但相同union可能由不同框数或切分方式构成，空间高分不认证实例粒度，按顺序的文本匹配也不是图文语义真值。它与第33章先对齐实例再分局部credit是不同消费者选择；需要逐块输出时仍须单列实例/缺失验收，不由集合奖替签。参考标注、parser/序列化、render数据、各项调权与全部rollout/回归都计费，联合RL平均提升仍伴子任务退步、未单独隔离空间项收益；表示或真实质量不合时，保可信分项匹配、明确实例对齐与独立终局检查，不把deterministic reward或归一advantage当标注正确/防hack保证。<!-- source-family:SF-2026-ARXIV-2607-07836 -->

若目标是重建图表、表格或向量图，文字结构匹配还会漏掉消费者真正看到的间距、数值和形状。另一条奖励分支先将候选代码或 markup 渲染，再让视觉 judge 比较参考图与输出图，生成位置、类型和严重度反馈；这些反馈可用于训练，也可指导有限轮修订。可渲染性与内容相符必须分开，视觉总分既不是代码语义真值，也不能批准原生对象可编辑。[受限渲染奖励对照](https://arxiv.org/html/2603.13224v1)还显示不同任务/基础policy的代理排序会反转，不能由一个均值选择所有任务的reward。<!-- source-family:SF-2026-ARXIV-2603-13224 -->

Renderer、参考图、错误分类、标注与judge版本应随奖励保留，原生结构及独立任务结果另验；教师合成错误与实际policy错误须覆盖不同人口，教师一致也不等视觉真值。制备、渲染、judge生成、额外修订与训练均计费，更多反思可能退步，组内或任务级归一也会改变奖励尺度。观察资格、参考对象或净收益不成立时，保留已校准的结构/相似度指标、固定预算和独立人工检查，而不是以“可解释反馈”宣称消除hacking或充分保证质量。<!-- source-family:SF-2026-ARXIV-2603-13224 -->

固定聚合假定同题候选使用同一套奖励尺子；若希望按回答的实际特征分配多目标压力，一条受限分支在处理完整prompt与response后，从末层hidden state读取线性controller，为组内每条已完成回答独立采样reward-emphasis action并形成scalarized reward，再用组advantage将另一个head的训练信号缓存为(h,a,A)，周期更新controller。它改变的是完成轨迹的奖励测量，不是生成前的prompt-only控制，也不同于下面直接组合policy gradients；controller、channel归一化、buffer与更新周期须随policy保存，这是为重放该接口所需的工程约束而非原文完整协议。[MAESTRO的有限结构证据](https://arxiv.org/html/2601.07208v1#S3)未闭合完整action到权重向量映射，不能补成执行recipe、充分统计量或Pareto/防梯度消失保证。逐response改变权重还会削弱raw score可比性，不能靠adaptive聚合修复有偏proxy；完整序列表示、head/buffer、reward judge和两角色更新均付费，部分所测任务反而增加overhead，早/末状态对照也非处处严格改善。奖励身份、独立质量回归或净成本不成立时，保留固定权重、分项验收与原组内训练，不让controller兼任truth或hard gate。<!-- source-family:SF-2026-ARXIV-2601-07208 -->

固定 reward 权重不表达某一路评分偏离目标后该加多大训练压力，还可以把测量与反馈分开。一条[受限指令层级分支](https://arxiv.org/html/2603.16152v1)对同一回答分别评价 system 合规与 user 效用，在不同评分上下文中保留两路 reward，再按原始 system 均分或其 EMA 相对目标的差额调节非负乘子，组合各自组内标准化的 advantage 更新 policy。目标是改变训练压力，不是在部署时判定来源权限；人口期望超过阈值不要求每条回答满足，单组标准化的尺度也不同于原始约束。受测 conflict 切片仍有 system 均分低于目标，跨 judge 排序近似一致不等绝对分数或真值一致，更多 system attention 也不是因果证明。分项 judge、全部 rollout、参考 policy、EMA/过滤和质量校准均有成本，保留能力与过度拒绝仍须另验。不能由近似 clipped 训练、平滑反馈或零 duality gap 表述推出神经 policy 每步可行、完整优先级已强制或普遍 Pareto 最优；零方差、尺度漂移、规则不可兼容或独立行为回归时，保留可信分项评分、固定聚合/可靠示范及原 policy，实际工具与高风险 effect 仍交独立确定性权限 gate。<!-- source-family:SF-2026-ARXIV-2603-16152 -->

### 从 Reward 混合演进到 Gradient-space Harmonization

用两个参数看一次局部更新。假定已把符号统一为提高目标，两个目标的梯度分别是 `g₁=(2,0)` 和 `g₂=(−1,1)`。等权平均得到 `d=(0.5,0.5)`，两个内积 `gᵢ·d` 分别为 1 和 0：第二项的一阶收益恰好被抵消。改成按 0.3、0.7 混合，方向变为 `(−0.1,0.7)`，第二项改善却损害第一项；按 0.4、0.6 混合才在这个例子里同时为正。反过来，若两梯度恰好相反，就没有能使两项一阶都增加的方向。分数再精确也不能替用户做这一步取舍。

标量加权或根据噪声动态调整 reward 权重，在各 channel 的梯度大体同向时简单有效；当 specialist samples 的优势被总
reward 稀释，或不同目标在参数空间直接冲突时，仅在 reward 数值层混合不足以说明最终 update direction。更强的分支先为
每个 reward 独立估计 advantage 和 policy gradient，再由受约束优化器选择共同方向，并周期性求解、用 EMA 平滑系数，
把每步 `R+1` 次 backward 的成本转化为可摊销的 controller state。

这要求明确分开四种所有权：reward/evaluator 定义目标证据，advantage estimator 估计每路信用，gradient controller 提议
组合方向，optimizer 才提交参数更新。收益是让冲突成为可观测、可治理的状态；代价是额外 backward、QP 数值不稳定、
系数滞后和 evaluator correlation。现有证据只覆盖 SD3.5-M、rank-32 LoRA、五个 rewards、16 张 H200 与作者图像指标，
不证明更大模型、视频或生产训练普遍获得 Pareto 改善。reward 同尺度且方向稳定，或控制器成本与抖动不可接受时，应回退
固定 scalarization、sequential curriculum 或单 reward specialist。

<!-- source-family:SF-2026-ARXIV-2605-06507 -->

共同方向还依赖组合器实际使用哪份梯度几何。可以先按每路gradient norm的正幂缩放，再在simplex内求最小范数组合；各路梯度非零、当前点非Pareto-stationary、在同一参数空间精确求解且步足够小时，这给出受限的共同一阶改善方向，但不证明神经policy达到全局Pareto最优或硬安全约束。[GAPO的有限对照](https://arxiv.org/html/2507.01915v1)还以末层梯度代替全参数梯度求组合权重，因而必须区分controller看到的subspace与optimizer真正更新的参数；局部相容不认证全参同升，所用norm缩放也不能在把系数交给原loss后丢掉。原训练式在缩放传递、KL符号及零norm处理上尚未完整闭合，不据此给可执行recipe或自行认证实现等价；固定偏好混合normalized梯度又允许目标取舍，不继承共同改善保证。每路评分/critic、梯度读取、归一化与求解、多偏好训练和独立行为回归均付费；proxy、数值或实际质量不可靠时，保留明确的固定scalarization、原policy与分项验收，不用平均reward或四个偏好点批准真实安全或完整前沿。
<!-- source-family:SF-2025-ARXIV-2507-01915 -->

多目标取舍也可以作为部署条件交给同一生成器，而不为每个固定权重训练独立模型：把偏好向量作为额外 conditioning，训练时对同一条件下的各 reward 分别标准化、形成各自 loss，再在 loss 层按偏好合并。这样共享的是一张可查询的条件化生成 surface，不是已经找到所有真实 Pareto 解；标准化改变指标单位，也不同于直接最大化原始 reward 的加权和。[有限条件化对照](https://arxiv.org/html/2604.20816v1)中 late aggregation 的中间偏好表现较平滑，但有限提示和五个权重不证明连续偏好全域正确，坏 reward 会扭曲整张 surface。Condition encoder、reward尺度、warm-start、LoRA 与评价 reference 都需版本化，全部训练/评分费不能由单模型数目抵消；偏好超出支持、质量或校准回归时，保留固定权重 specialists、原 scalarization 与分项独立验收，不让 preference knob 获得事实或安全权限。<!-- source-family:SF-2026-ARXIV-2604-20816 -->

偏好向量进入prompt，还不保证相邻条件真正改变生成分布；只在各条件内优化chosen/rejected，也可能让不同权重给出近似同一批回答。一个替代分支固定当前条件自产的回答，再用另一采样偏好作为对比条件，以额外loss区分两份policy/reference log-ratio；正条件的对比anchor停止梯度，只让反条件支路接收这项辅助压力。[受限MI-EPO对照](https://arxiv.org/html/2607.01392v1#S3)增加的是跨条件可分性的训练接口，不是独立功能开关或真实Pareto证书：共享参数仍会影响原条件，两种偏好也可能合法共享同一好回答，分离更明显不等于更正确或更安全。已测收益限于reward-model评价空间，某些条件离散度指标仍不及固定插值分支；双回答、多RM、反条件求值、全部训练与独立分轴回归均付费。偏好支持、奖励尺子或实际质量失配时，保原conditional loss、固定specialists与较保守权重，不由较小reward方差或更清楚的条件分布批准真值、零冲突与免费多目标控制。
<!-- source-family:SF-2026-ARXIV-2607-01392 -->

若偏好是在已有解上逐次提出，还可不预训整张条件化surface，而从一个局部多目标驻点附近继续探索：在光滑及相应rank条件下估计驻点集合的切向，把用户希望改变的目标方向投影进去作为predictor，再用多梯度校正器近似回到驻点条件。[受限交互搜索对照](https://arxiv.org/html/2606.19521v1#S3)以Hessian-vector乘积和Krylov求解避免显式存完整Hessian，并未免去二阶计算；偏好方向也不是各项指标的硬约束。非凸校正仍可到次优点，旧点甚至会被新点支配，所以应保留原解、逐项目标和接受/回退选择，而不称已认证全局Pareto前沿。初点、导数/校正、偏好询问与独立评价全计费，后续点较便宜不代表总时间胜过warm-start scalarization。局部平滑/rank、偏好可行性或净收益不合时，保固定权重、已训条件化surface或重新优化；有限多任务回归/分类证据不自行成为LLM训练与安全保证。

<!-- source-family:SF-2026-ARXIV-2606-19521 -->

### 个性化 Agent RL 必须把通用能力与个人偏好分账

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23382:start -->
把所有用户反馈合成一个 reward，在偏好近似同质时最省状态；个性化约束出现后，generic reward、personal reward、user anchor 与 preference-aligned skill graph 必须分别版本化。个人记忆只能调整可撤销的 policy proposal，不能覆盖平台安全或通用能力 Gate。

分账可以减少平均偏好对少数用户的抹平，却会带来稀疏反馈、身份漂移、隐私与过拟合风险。exact-v1 只支持作者任务与用户设置，不证明 skill graph 是稳定人格模型；个人证据不足、冲突或回归失败时，应回退通用 policy，并要求显式确认或重新收集偏好。arXiv:2605.23382v1
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23382:end -->

明确偏好人口后，仍不能把奖励拟合对训练分布变化的稳健性移交给 policy optimizer。[DR-RLHF v1](https://arxiv.org/pdf/2503.00539v1)分别在成对比较分布和策略优化的 prompt 分布上设 TV 邻域，各自按本阶段目标选择不利重权。训练了鲁棒 reward 不等于后一步已经做过这次检查。半径依赖数据支持和估计，较大值并不单调改善；论文的奖励模型对照中，平均分上升而 Chat Hard 反退。理论用指定线性结构和自然梯度，实测 PPO 不继承其收敛界。应分开核算加权、拟合、rollout 与分组回归；没有可信偏移范围或分组退步时，保普通拟合/更新以及分组验收，不把重权当任意标签污染或部署稳健保证。<!-- source-family:SF-2025-ARXIV-2503-00539 -->

## 奖励模型的识别边界与读出设计

偏好人口和聚合目标明确以后，才有资格讨论评分器。需要分开三个问题：比较数据支持哪些差值，模型从哪些表示读取分数，以及解释文本接受了什么监督。更强表示可以改善拟合，却不能补回标签从未表达的信息。

### 标量读出与胜率识别

同一题的比较既不钉住奖励零点，也不直接提供不同题目应有多大分差的标尺。[Reward Collapse 的受限构造](https://arxiv.org/html/2305.17608v1#S2.SS1)把分数限制在 `[0,1]`：若各题候选数相同、完整比较同题候选、共用一个效用函数，而且模型能让每题独立达到该受限最优，不同题就可按各自排名分配同一组分数。这样排序仍可能正确，题内分数分布却失去题间差异；不是所有候选得分相同，也不是 DPO 或 PPO 的普遍结论。实验以回答词数构造奖励，每题八候选，DeBERTa 的 8,192 道训练题和 16 道留出题上，按题类更换效用函数可分开两种代理分布，但不识别真实偏好强度。若下游依赖跨题阈值、奖励尾部或优势幅度，分别验同题排序、各题类的分差与独立效标，并计候选采样、分组、补标签和训练费用；尺度证据不足时保留同题相对比较，不共享放行阈值。<!-- source-family:SF-2023-ARXIV-2305-17608 -->

输出一个scalar还不决定reward从哪里读出。用独立线性head读取整份回答的hidden表示，与用policy/reference的token log-prob累计形成隐式reward，可以用同样pair和loss训练，却有不同归纳偏置。[一组受控与真实任务对照](https://arxiv.org/html/2507.07981v1#S5)发现隐式路径更依赖表面token线索，改写后排序可反转；Hamiltonian-cycle验证实验又表明它能学会验证而不学会生成，因此不能把全部差异归因“生成比验证难”。域迁移时隐式reward也可相当或更好，理论的固定hidden/单token条件更不覆盖全部LLM。两种读口需分别验改写、翻译与domain shift，并计训练、候选与独立质量成本；token支持不稳时保独立reward head/可信verifier，不由pair训练准确率或生成能力直接判reward可靠。
<!-- source-family:SF-2025-ARXIV-2507-07981 -->

即使评分读出不变，也可以直接训练它对等义措辞更稳定。先确认改写没有改变回答对同一问题的目标和原有偏好；再保留原回答的标签监督，另惩罚同一个评分器对原回答与改写的分差。与给两份措辞分别贴同一标签相比，这一步额外约束它们的输出彼此接近，并不把改写当成第二份独立人评。[reWordBench 的受限训练对照](https://arxiv.org/html/2503.11751v1#S5)中，Safety 切片原题与变换题（跨变换汇总）的排序准确率差缩小，但两边的绝对排序准确率均低于标准训练。应分别验原题、未用于训练的合格变体及下游候选选择，另计改写、人工核验、训练和评分费用。等义或独立正确性没验过时，保原标签、可信评分器和独立回归，不以分数一致批准回答正确或部署安全。<!-- source-family:SF-2025-ARXIV-2503-11751 -->

多属性监督也不必在推理时叠加两份独立模型。可在同一backbone上同时训练BT scalar head与属性回归head，前者消费chosen/rejected，后者消费细粒度属性分数；推理可选scalar、属性聚合或两者组合。[SMORM的受限对照](https://arxiv.org/html/2507.07375v1#S3)支持共享表示的这条互补路径，并揭示独立弱属性模型的ensemble反而可能成为瓶颈；它不证明共享梯度总有利，gold RM也仍是proxy而非真实效用。属性标注/权重与比较人口须各自保存，额外监督、joint训练、readout校准和PPO/BoN采样都付费；属性支持、分项质量或优化压力失配时保原BT、可信分项rubric与独立结果验收，不由单次forward或平均reward提升批准所有OOD与无reward hacking。
<!-- source-family:SF-2025-ARXIV-2507-07375 -->

当两条候选回答需要按同一组目标比较时，可以先用分项标签拟合共享评分器，再冻结表示和分项读出，只从上下文及问题提取一组非负且和为一的权重。这样同一问题的候选共用权重，而回答文本仍决定各项得分。[ArmoRM 的受限对照](https://arxiv.org/html/2406.12845v1#S3.SS2)在拟合成对偏好前，另用指定人群上的冗长度得分线性校正其他属性。参照人群上的去相关不会随任务自动迁移，权重也不识别哪项偏好具有因果作用。分项标注、校准、成对数据与独立输出质量均需另验，数据不足时可保留可信分项及事先明确的固定权重。<!-- source-family:SF-2024-ARXIV-2406-12845 -->

还要区分拟合一份“真实 reward”与拟合给定比较人口的条件胜率。记 `P(x,y,y')` 为有序比较的出现分布，实际监督的目标是 `p = P(x,y,y') / [P(x,y,y') + P(x,y',y)]`；人口 negative log-likelihood 等于与模型无关的条件熵，加上按这些比较出现频率加权的 Bernoulli KL。因此只有模型族可实现该目标、达到人口全局最优时，才能在 observed comparison support 上恢复胜率；不可实现时得到的是该模型族中的加权投影，换比较人口也会换拟合重点，而不是发现唯一的 absolute reward。有限且正概率的比较空间中，Bradley–Terry 还要求胜率 odds 能写成 `h(x,y)/h(x,y')`；一组条件独立假设可以充分导出该形式，但“存在另一个同胜率的独立分布”不证明原比较人口本身满足独立性。[精确版本的识别边界](https://arxiv.org/html/2602.10286v1)不授权任意连续空间、未比较 pair 或有限神经训练的普遍恢复保证。

例如同一订单下，若 A 胜 B、B 胜 C、C 胜 A 的条件概率都是 3/4，三条边各要求分差为 `log 3`；但沿环相加，`(r_A−r_B)+(r_B−r_C)+(r_C−r_A)=0`。这一组比较不缺边，缺的是能同时表达三条边的标量模型。增加某条边的样本权重能改变拟合时牺牲哪条边，却消不掉这个矛盾。

比较覆盖因而不是单纯的数据条数：train-pair 分布、连接性、模型族与 test-pair 分布共同决定哪些差值有支持。作者有限 toy 实验中的较高连接性只在它成为瓶颈时有益，不能修复小 margin，更不能把胜率拟合变成人类效用或下游 policy 的正确性证书。应保留比较人口与 support 的审计、未覆盖切片的独立评价，以及原 pairwise loss；支持不足或模型失配时，不让一个可输出 scalar 的 Reward Model 自动替未观察偏好授权。<!-- source-family:SF-2026-ARXIV-2602-10286 -->

奖励读出的预训练还可先学policy来源关系，再用人类排序适配，而不把大生成库直接标成绝对好坏：同policy两份response被要求比异policy更接近，后续由reference与candidate共同形成相对评分。[POLAR的受限分支](https://arxiv.org/html/2507.05197v1)区分可扩的provenance pretext、相对读口和真实偏好标签；同policy不保证质量一致，pair分数也不自动等任意两policy的KL或一般分布距离。应保存policy/生成库、同异配对、参考选择与人标适配人口，原pair叙述/印式未齐不补唯一recipe；评价用已知top reference只授该支持，baseline也试有无reference取优。有限RM排名与PPO/RFT效果须分验，部分reasoning、HumanEval与MuSR反退，不由小规模scaling拟合批准通用奖励质量律。全生成库/预训、人标与reference、RM/critic/全部rollout和新旧任务回归均费；参考、来源支持或净质量失配时保普通BT/可信偏好、已验scalar head与原policy，不由更多无人工pretext批准真实效用或无reward hacking。

<!-- source-family:SF-2025-ARXIV-2507-05197 -->

比较人口固定后，pair的参数更新幅度仍可能受表示尺度影响：BT loss的梯度是预测误差乘reward差的参数梯度；线性末层时，后者直接含两回答末token的hidden差。可在pair loss外乘停止梯度的EMA距离均值除以当前距离加稳定项，让近远pair不只按原表示幅度取得权重。[NormBT的受限分支](https://arxiv.org/html/2512.06343v1#S2)是这份尺度代理，不是重新取得偏好标签；backbone还依赖Jacobian，局部上界不能改写成所有参数严格按hidden距离分解。重权会改变整体拟合重点，近重复/错标签也可能被放大，EMA平均更不保证每batch权重均值为一。应绑定取层/pooling、distance/epsilon、EMA时钟与detach、比较人口和optimizer，分别验reward拟合、独立偏好及policy消费。原有限RM和BoN有平均改善也有Safety/Chat切片反退，另一RM作gold仍是proxy，不认证真实人类效用或完整RLHF收益。全部表示/距离、训练和LR搜索、候选生成/双RM与独立校准都付费；距离退化、表示漂移或真实效用不合时，保原pairwise loss、较弱/关闭重权与可信比较，不由代理相关高或归一化名称批准普遍无噪、无损和免费稳定。
<!-- source-family:SF-2025-ARXIV-2512-06343 -->

即使比较图连通，接近五五开的标签也可能混合“效用接近”和“区别难以看见”。一个[受限测量模型](https://arxiv.org/html/2607.04590v1#S3)把log-odds写成default加上attention系数乘效用差；未知三者时，被动比较频率只识别这个组合，增加标签并不自动把它们拆开。有限图的log-odds若有非零环流，任何scalar reward都不能精确表示；但真人/题目聚合也能产生环流，不能据此唯一诊断attention，更不能把启发它的条件Shannon一阶式当成一般边缘概率推导。响应时间或额外监督可提供新测量，仍须检验各自模型和内生性，不保证自动恢复真实效用。采集比较、用时及重复标注、拟合和独立policy效用验收均付费；通道条件或支持不明时，保可信窄域比较、明确rubric和Unknown，不用更多近tie标签替代必要澄清。 <!-- source-family:SF-2026-ARXIV-2607-04590 -->

比较人口异质时，还要先说明希望恢复的是多数选择，还是某种共同尺度下的平均效用。不同用户的logistic选择概率取平均，一般不等于把平均效用差送进同一个sigmoid；因此pooled pairwise拟合得好，并不自动恢复被指定的平均效用目标。[受限异质偏好分析](https://arxiv.org/html/2510.23965v1#S3)提出只拟合次序的sign目标，但ordinal排序也不恢复基数尺度，更不保持任意固定KL系数下相同policy；平均效用本身仍是一项需明示的人群与社会目标选择，不是所有人公平的自然真值。

这种识别还依赖同一用户两项效用的联合噪声，而非各项分别对称就够：三等概率噪声对为(-1,0)、(0,1)、(1,-1)时，两边缘都关于零对称；平均效用差为.05，logistic平均选择率却约.4812，次序相反。联合向量中心对称或明确要求所有可比差对称，才避开这一反例，不能把更强条件静默写成原一般命题已证。线性/连续支持与局部样本率又不认证实际平滑退火SGD找到0–1全局解，合成人格/模型打分也不成为真人welfare。访谈/摘要、比较采集、特征/每人拟合、全部训练/选参与独立人类/行为回归均计费；联合条件、目标尺度或真实质量失配时，保窄域可信比较、分人群/未知判断和原pairwise校准，不由符号预测批准普遍效用恢复、真实公平与隐私合规。

<!-- source-family:SF-2025-ARXIV-2510-23965 -->

反馈数量之前，还应区分标注者能判断什么、又能把判断表达成什么。一个[受限信息论分支](https://arxiv.org/html/2509.15932v1)将潜在任务目标、人的内部判断和可观察反馈写成给定context的两段Markov通道；在固定source与可行接口下，传出的目标信息不超过任一阶段的条件上界，但分别最优的两段未必兼容，上界不是已测人类常数或可达速率。只有声明可分辨目标codebook、全动作loss到索引错误的联系及对应任务分布，信息不足才给该风险的下界；这不说明更多训练样本不能改善至界，也不覆盖对同一目标反复澄清、增加工具观测后已经改变的通道。反馈上的低拟合loss、潜在真实目标的risk和参数记住的样本噪声是三个对象：连接前两者还需同分布的loss对应，限制有用目标信息又不能自动限制全部参数复杂度或算法残余。定义一个真实posterior下的条件期望，并不意味着已取得可计算gold；期望复杂度也不能不付概率代价就当每次训练的证书。通道、目标/上下文、比较人口和风险定义须共同验收，判断/表达采集、capacity估计、训练/压缩与独立真实结果审核都付费，不能把理论框图当已验证的RLHF上限或rewardhacking因果。目标对应、独立性或接口支持不足时，保留显式窄域rubric、可信比较数据、澄清与独立outcome验证，不以更多标签或更强拟合自行批准真实价值恢复。

<!-- source-family:SF-2025-ARXIV-2509-15932 -->

观测协议也可以增加用时信息，但不能从某个读出器失败推出二元偏好本身不可识别。指定drift-diffusion模型若固定噪声与吸收边界，并让同type、共享线性效用参数的独立annotators重复比较，可先分别平均选择符号z与用时t，再把`mean(z)/mean(t)`交给受限线性attention，使相应moment对效用差线性；这不是逐人`mean(z/t)`，比例常数也依赖观测尺度。[受限ICR对照](https://arxiv.org/html/2605.30323v1#S3)只支持该consumer分支，不恢复reward绝对零点，更不说明一般BT标签只含sign：一维已知feature下重复二元频率仍可经logit识别参数。其有界读出域未必容纳逆协方差，不能继承原零偏/收敛保证；合成OOD提高亦伴ID反退，少量人类food选择不替LLM回答偏好或在线policy验收。采时、重复标注、特征及context训练都付费；模型/时长尺度或独立性不成立时，保留普通BT、可信比较support与独立holdout，不把更长context当真实效用证据。<!-- source-family:SF-2026-ARXIV-2605-30323 -->

### 从示范推测奖励，不等于恢复唯一动机

只有专家demonstration而没有比较标签时，直接行为克隆仍是合理基线；若还要从轨迹解释reward，就必须分清“同一行为分布”和“同一真实效用”。在已知有限horizon动力学、正entropy系数及受限reward类下，[Min-Max-IRL的结构结果](https://arxiv.org/html/2605.14599v1#S3)把reward优化映射到该类诱导的soft-optimal policy似然，而非任意policy网络与任意reward参数化都可互换。随机转移下等价先属于population目标，有限样本的零均值transition残差不自动为零；确定性动力学及相应初分布才允许直接把这条经验目标等同。即使恢复了最优policy，potential shaping及给定初分布不可达部分仍使reward不唯一，不能从模仿成功推断唯一动机或对未访问状态授权。其线性有界特征/局部曲率条件下的误差还针对类内population最优参数，样本数指独立轨迹，不是token数；原局部快率证明的具名符号冲突未闭，本处不采用其完整常数或burn-in保证。已知转移、inner planning、特征与曲率估计、专家采集和独立outcome验证都计费；模型失配或支持不足时，保留行为克隆、可信偏好监督及原策略，不由较好likelihood批准真实reward恢复。<!-- source-family:SF-2026-ARXIV-2605-14599 -->

不为每个reward候选反复完整求解policy时，也可在已观察的专家轨迹上构造局部最优性残差，再把残差对cost参数的导数向后递推。[受限逆cost分支](https://arxiv.org/html/2511.15171v1#S4)假设同一线性动力学、可微非线性cost及来自DDP的示范；另用有PE支持的offpolicy转移估计动力学，以H/c backward递推得到示范处的动作梯度，再最小化这些梯度的平方。候选的控制Hessian须保持可逆/正定，cost尺度和参数约束亦须声明；小残差只支持该模型/示范处的stationarity，不证明唯一真实动机、全局最优或任意非线性动力学。

此梯度消费者与原文另一LQR在线NT-step的收敛声明分开：后者印阈值要求在所给维度/centrality域无法同时满足，不能借前者局部数值正控或更高SNR代签其sublinear保证。在线数据的统计量维度固定也不免PE探索、模型估计、Lyapunov/线性求解与示范支持成本，model-free不等没有动力学估计。专家/转移人口、cost类与gauge、局部Hessian/终端条件、反传和最终policy须共同绑定；全部采集、估计/残差求解、参数搜索及独立行为回归均付费。动力学、曲率或效用支持失配时，保行为克隆、可信偏好/固定cost与完整受控求解，不由重现一条路径或免重复forwardRL批准目标识别、通用收敛和执行安全。

<!-- source-family:SF-2025-ARXIV-2511-15171 -->

从专家轨迹诱导reward时，还可把学习对象从连续head换成可检查的程序，同时保留三份不同证据：模型先在轨迹中提出goal/non-goal标签，再用这些标签的错分反馈修订reward code，最后让有限预算训练出的policy产生新轨迹，补充下一轮拟合人口。这是标签制备、程序搜索与policy消费的循环，不是代码可读便恢复了唯一专家意图。按阈值计算goal类均值减non-goal类均值的fitness，只度量这份标签下的分类差额；它既不是整体accuracy，也不是带访问次数和horizon的累计return，不能直接换写为通用IRL等价或policy改进保证。

[受限的GRACE分支](https://arxiv.org/html/2510.02180v1#S3.SS2)显示了这条表示路径，也暴露了标签与代码共同漂移的风险：若goal判断又读取当前reward code，或为贴合示教行为而改写原instruction，下一代高fitness可能只吻合新的标签。应独立保存原任务、标签/轨迹来源与判定器、候选代码/阈值，以及policy实际成功和失败；程序内部可存episode状态时，初始化/重置和重放顺序亦属于reward artifact，不能只签一个函数文本。有限goal分类与dense shaping对真实探索可有相反效果，原类均值到trajectory return的桥接未闭，不据此授完整理论配方。专家/random采集、全部模型标注、候选执行/debug/进化、每代policy重训与独立outcome回归均付费；同源误标、未见失败或实际行为不合时，回到原任务澄清、可信标签、行为克隆或固定reward，不由较少expert样本、可导入代码或最高fitness批准更低总费、真实效用和安全。

<!-- source-family:SF-2025-ARXIV-2510-02180 -->

每份reward代码都重训policy很贵时，也可先在已有偏好轨迹上筛候选，再只让入围者接受RL消费：用可见状态API生成程序，随机状态调用先核能否执行，按程序对旧轨迹的平均reward排序与偏好是否一致作预筛，训练后再比较新policy的行为、收集反馈并修订代码。[受限赛车分支](https://arxiv.org/html/2511.02094v1#S3)把可运行、离线偏好拟合和训练后效用分成三份证据，而不是让旧轨迹高一致性直接批准新占用分布。其预筛在约百对偏好后才明显优于随机，主外环偏好量较少；不能将最终成功唯一归为可靠省训练的过滤，近同旧轨迹分数的代码也可训出不同碰撞行为。VLM只读选定片段的summary/成对偏好，既非完整轨迹真值也不替人类或环境安全；应共同保存旧轨迹/偏好、代码及状态/重置接口、候选与训练预算和实际新行为。全部生成/debug、预筛、每个入围policy的RL/rollout、视频评审与人反馈、最终独立行为回归均计费，不补空偏好或候选数记号未闭的完整recipe。旧轨迹覆盖、反馈或净费用失配时，保可信固定reward、人工比较、较小候选池与独立环境约束，不由可执行代码、离线高一致或单赛道胜率批准通用reward自治和物理安全。

从base与对齐policy形成的比较中，也可按当前reward的错分或近tie标出failure，再由基础路径消费全部pairs、correction路径重点拟合失败，并调紧margin、温度或权重。[Failure-Aware IRL的受限分支](https://arxiv.org/html/2510.06092v1#S4)改变拟合和采样角色，不使hard pair成为新独立证据；同feature上的两个线性头仍等价一个总线性头，post-policy来源也不认证每个pair更好。合法加权可改变优化重点，但降低温度并不总提高loss，冗余约束也未必严格缩小集合，不能从margin更尖或seed更稳推真目标已识别。原分类提升与reward距离还可反向，所用classifier/标签、失败人口与距离定义须分别核验。全部expert训练/外部评分、配对/feature、failure课程与reward/reRLHF、独立真实行为回归均付费；标签、support或效用不合时，保原偏好拟合、可信人工/外部评价和Unknown，不由correction head或重对齐成功批准唯一内在动机、完全消歧或安全。

<!-- source-family:SF-2025-ARXIV-2510-06092 -->

修复错奖还可以保留原proxy，另学transition-local correction，而不每次重建整个reward model：用偏好约束比较修正后的轨迹回报，原排序已匹配时限制改动，错排时优先压低被过度奖励的行为，并安排额外探索。[PBRR的受限分支](https://arxiv.org/html/2510.13036v1)将“保留已有信号”与“修补局部错误”变成优化取舍，却依赖proxy偏乐观等结构，惩罚逐步衰减也不证明任意misspecification会被恢复。应共同保存原proxy/correction版本、偏好来源、轨迹与探索人口，分验偏好拟合、真正任务return及长训后退化；由GT reward合成的偏好不是新的人类效用证据。Tabular分析的线性feature、BT/有界参数与可求undominated集合不能传给高维实验中停用该探索oracle的实现；Glucose长训最终退步亦不授修复后永不hack。所有偏好/探索、修正训练、policy重训与独立长程评价计费；假设、覆盖或真实return失配时，冻结修正、回可信reward/人工比较与较保守policy，已提交污染按checkpoint边界处理，不由local correction名称批准通用alignment或安全。

<!-- source-family:SF-2025-ARXIV-2510-13036 -->

不确定性也可保留为reward参数的条件分布，而非只返回一个最优head：在固定feature、Bradley–Terry likelihood和Gaussian prior下拟合mean-field posterior，将上一轮近似posterior作为下一份不重叠数据的prior，再分别检查pair预测、单text校准与用posterior mean重训policy的效用。[Alignment Auditor的受限分支](https://arxiv.org/html/2510.06096v1#S4)分开推断、诊断与行为消费，却不使近似posterior收缩等于真实目标唯一；likelihood未读取的feature方向仍无数据识别，mean-field/先验和尺度也会影响总logdet。重新PPO只用mean，不是在执行uncertainty-robust控制，同一毒性classifier反复充当teacher和验收也不成为独立安全真值。更多轮同时增加数据和优化，较小MI、相似毒性曲线或少量流畅样例不证明所有OOD已检出或reward hacking消失。全部expert/配对采样、feature/校准、多轮VI/MC诊断、再PPO及独立harm/任务效用回归都付费；feature、近似或义务失配时，保原可信比较/外部行为审计、Unknown与较窄权限，不由“auditor”名称批准真实动机、普遍可识别或发布安全。

<!-- source-family:SF-2025-ARXIV-2510-06096 -->

这份参数不确定性还可只取得下一次比较的提案权，而不直接改变policy：在固定表示上拟合reward head的局部Gaussian近似，从同一posterior抽取候选utility选一侧，再让另一侧在强候选与pair胜率方差之间取舍，把被选pair交真实或明确标识的proxy annotator。[受限Bayesian偏好查询分支](https://arxiv.org/html/2511.04286v1#S3.SS2)由此把reward推断、标签获取和后续policy消费拆开；同一head参数使两侧utility相关，Var[p(y胜过y′)]不是单个回答方差，也不是Bernoulli的p(1−p)，更不自动等最大信息增益。只对小末层算曲率省下的是近似参数规模，不包括冻结encoder、全部候选、曲率数据pass或后续重训；先验、正定性与feature支持仍决定近似资格，更新表示后须重建相应近似，不能从Laplace名称批准校准。应绑定feature/head/先验、候选池、pair选择与反馈来源，分别检验独立偏好预测和真实policy效用；有限proxy比较的accuracy不代真人满意，少标签也不签更少总费。完整生成/打分、MAP/曲率与MC、标注、再训练和独立行为回归均付费，归一化退化、近似失配或质量回归时，保随机audit/覆盖下限、可信pairs与原policy，不由局部posterior或新采样器批准神经regret、全域偏好和安全。

<!-- source-family:SF-2025-ARXIV-2511-04286 -->

主动取得偏好还可以改变呈现给标注者的环境，而不只从固定回答池选一对：从当前 reward 参数分布抽取不同假设，各自生成轨迹，内层选择能区分假设的比较，外层再改变允许调整的环境特征，使原本不显露的取舍进入反馈。[受限的联合设计分支](https://arxiv.org/html/2507.05458v1#section.4)把‘比较哪两条轨迹’与‘在哪种情境比较’分开；信息收益仍依赖给定 feature、likelihood 和用户模型，不是真实偏好已被唯一识别。模拟权重用户和小型导航环境的少轮收益不认证真人或任意 LLM 偏好；每个假设的 policy 训练、环境搜索、posterior 估计与标注都计费，少提问不等少总成本。环境不可合法修改、模型失配或净效用不足时，保固定环境中的可信比较、随机审计和明确 rubric，不由更低 posterior entropy 批准完整价值恢复或安全。

参数不确定性还取决于测量模型中哪些量是共同估计的：若同一个效用差还乘上随人/context变化的响应尺度，把该尺度当已知，会漏掉它与reward参数的耦合。一个[受限线性偏好模型](https://arxiv.org/html/2512.03208v1#S3)先固定非零尺度锚点，再联合估计reward与响应尺度，以包含nuisance块的局部信息近似形成区间，最后让较低侧的候选分数参与固定pool选择；响应尺度只是模型潜变量，不是真人理性或价值等级。已知有界feature、iid比较、可识别与足够数据等条件限定其渐近解释，任意神经RM、同人多pair和分布变化不能直接继承。两回答还共用reward参数，不能因答案由不同模型生成就把估计误差当独立并相加方差；原差值检验及部分打印优化式未闭，不作为已验排名保证。应共同绑定效用/尺度模型、锚点、比较人口、区间与选择器，分别验校准及独立人类效用；全部候选生成、编码、联合拟合/信息矩阵、选参和外部评价都付费。尺度或校准不可信时保点分selector、可信比较与Unknown，不由更宽区间或proxy BoN收益批准真实人群目标和安全。<!-- source-family:SF-2025-ARXIV-2512-03208 -->

偏好反馈还可以直接构造更新估计，而不先训练显式 Reward Model：在满足局部动力学与 reward 条件的网络策略中，只请求有限 horizon、有限邻域的 trajectory 对比较，用重复二元标签估计偏好概率，经已知可逆 link 还原差额，再乘本 agent 的 Gaussian 参数扰动方向。[受限零阶分支](https://arxiv.org/html/2605.15697v1)改变了反馈可见域与梯度 producer；同一 joint 方向下重复 rollout 只减少部分采样噪声，不把方向方差、有限标签的 inverse-link 偏差或截断误差消掉。Uniform visitation、平滑/有界 score、独立重复标签及已知 link 都是额外条件，任意 softmax、人类偏好或开放 LLM 不会自动满足；局部模型也未直接覆盖依联合状态的 collision/capture 变体，软 penalty 不授硬安全。完整 joint rollout/reset、邻域通信、重复标注、方向和策略快照同步均付费，不能只按标签数称无协调低成本。反馈相关、link 失配或局部支持不足时，保留可信 pairwise RM、原策略与独立 outcome/安全验收，不由模拟 stationarity 或省去 RM 批准全局最优、真实安全或大模型收益。<!-- source-family:SF-2026-ARXIV-2605-15697 -->

### Demonstration-derived Reward 仍需要可识别性与多重验收

成对偏好标注能直接表达相对选择，却昂贵且可能覆盖有限。另一条分支从 demonstrations 与当前 policy samples
在一个显式 response-feature 空间中的分布差异恢复 reward，再用于 reranking 或 on-policy 更新。它减少人工 pair，
却把目标强烈绑定到 feature/evaluator：多个 reward 都可能解释同一 demonstrations，policy 也可能学会利用未观测
维度。因而 reward proposal 必须在 held-out 行为、adversarial samples 和更新后 policy 上重验；不可识别或被利用时，
回退人工 preference、verifiable reward 或冻结 reranking。
<!-- source-family:SF-2026-ARXIV-2607-24900; daily-trace:papers/2026/07/29/README.md -->

语言还可提出“reward应当忽略什么”的先验，而不只作为reward网络的普通condition。[Masked IRL的受限分支](https://arxiv.org/html/2511.14565v1#S4.SS2)从语言与环境state描述提出相关维度mask，在MaxEnt IRL拟合示教之外，对被判无关的维度逐个加Uniform(0,1)扰动，并惩罚前后reward差的绝对值。reward仍读完整state，softpenalty只改变学习梯度，不像硬mask直接删去该输入；但误mask仍会压制真相关维，正向有限扰动也不证明全部合法state上的不变性或唯一真实reward。state坐标/单位、语言与mask版本、扰动支持及IRL权重应共同保存，不能由低loss认证人类意图。

含糊语言可再由示教与同起终点的shortestpath reference联合澄清，将多个解释增广后用于mask预测；这份reference与解释只是假设，不是已验证的唯一动机。原实验从五轮中按GT选最准确澄清轮，须保额外oracle/搜索预算；mask F1提高仍伴Recall下降，较少demo的排序收益也有密度/局部反退，不能把整套差额全归softmask或称无人监督部署。两专家真实demo上的winrate/扰动variance与有限test轨迹池的离散regret，不等实际控制成功、连续规划最优或物理安全。所有state标定/GT示教、reference/GPT mask与澄清选轮、语言增广、reward预训/目标偏好适配和IRL采样/扰动前向、有限池搜索与独立真实行为回归均计费；语言/先验支持、真实任务或净费用不合时，保原清楚指令的人类确认、可信示教/LC-RL、无mask或较弱softprior与独立controller，不让模型解释或低regret取得执行权。<!-- source-family:SF-2025-ARXIV-2511-14565 -->

Demonstration 的目标也可以来自专家视频的相对帧序，而非成对偏好或响应特征密度：以初始、当前和目标观察预测进度分布，将其均值提议为 potential，再用相邻观察的折扣差构成 dense reward。Online rollout 另可将非专家样本的预测分布推向零均值、较宽的先验，限制未覆盖状态的乐观外推；非专家不天然错误，预测方差也不取得 epistemic 校准或任务成功真值。Reward model、采样 policy 与 replay/参数重要性状态应分别版本化，并用真实任务 outcome 与旧任务独立回归验收。[ProgAgent 的有限模拟对照](https://arxiv.org/html/2603.07784v1)中 potential 随训练更新，有限 episode、goal 与原 reward 的绑定未闭合，不由 potential 形式直接授 policy invariance；expected 曲线也不认证无 hacking，联合移除 replay/重要性正则不识别各项独立因果。Expert 制备、在线探索与 reward refinement、replay/正则和调参均计费，编译并行不抵完整训练预算；示教、先验或旧任务退步时，保留固定/可验证 reward、可信专家监督和独立 held-out gate，不由拟合进度批准真实机器人安全。<!-- source-family:SF-2026-ARXIV-2603-07784 -->

没有专家进度标签时，还可从离线状态转移学习未来 occupancy，再用它与目标点的差异提出 goal-conditioned reward；用 flow 的 velocity 差作可计算代理，把占据分布建模、reward 拟合和 policy 学习分成三个资产。它不是普通的折扣 potential 差分，velocity MSE 对分布距离的上界也不等真实 reachability 或 policy invariance。[有限离线控制对照](https://arxiv.org/html/2604.20627v1)的最优性解释另需确定性、路径层级单调和 dataset-policy successor 顺序等条件，不能直接借给任意有噪声日志；部分任务仍弱于原对照，奖励尺度也随任务改变。应核 occupancy 支持与独立 outcome，并计入分布模型、reward 和 policy 的全部训练，不能只比较最后一阶段。模型失配、代理奖励被利用或质量回归时，保留已知任务 reward、可信示教或更保守离线策略，不把拟合的未来状态当环境事实。<!-- source-family:SF-2026-ARXIV-2604-20627 -->

更保守的演进是先由目标 policy 生成候选，分别用 helpfulness、factuality、conciseness 等 rubric 和 process critic
校正，再只接纳多评审高共识样本进入训练。这个 Gate 把数据质量置于 objective 之前，但不会让 evaluator 变成
真值：同源评审可能共同误判，多路调用也增加成本。低共识样本应保留为未决或交给人类，而不是靠平均分强制纳入。
<!-- source-family:SF-2026-ARXIV-2607-25136; daily-trace:papers/2026/07/29/README.md -->

### 生成解释以后，排序与理由须分别监督

当奖励模型自己生成解释和分数时，人工偏好对也可训练这条生成过程，而不只拟合固定scalar head。对同一输入的人类winner与loser分别采多条“解释＋score”，用跨组分数的相对排序奖励各条轨迹，再分别在winner组和loser组内构造中心化advantage，更新的是奖励模型；另一轮才让它为被优化的编辑policy评分。这里人类标签约束相对偏好，不验证解释、各项判据或绝对质量；整组奖励相同时也没有组内差异信号。[受限视觉编辑对照](https://arxiv.org/html/2604.27505v1#S3)支持这条监督转换，不证明更长解释更真实或较低训练reward意味着judge更可靠。外部模型制备/筛选、人工标注、双组rollout与交叉比较、后续policy训练都计费，去平局的人口和分项质量反退还须独立报告。排序或域外校准失效时，保留原Bradley–Terry head、可信人工rubric和独立质量验收，不由“verifier”名称授事实或安全权限。<!-- source-family:SF-2026-ARXIV-2604-27505 -->

终局标签也可以用来拟合逐步评分，但总分相符不等逐步责任已被识别：让同一模型的rubric生成头与score head共享骨干，以各step分数之和匹配最终outcome，再与policy共同更新。[受限ARCO分支](https://arxiv.org/html/2606.21262v1#S3)只约束这份和，两个step的相反偏移仍可能给相同误差；离散rubric文本经共享参数受到影响，也不证明score梯度已经忠实优化每条文字理由。Warm-up注释、逐step生成/评分和双模型训练仍有费用，无后续external judge不等没有前置教师。有限QA/search协议与部分F1反退须同终局任务分开验，credit或解释失配时，保可信outcome、明确过程标注与较窄的固定评分器，不由可读rubric或终局拟合签发因果归因。<!-- source-family:SF-2026-ARXIV-2606-21262 -->

评分正确还不能监督“指出了哪个错误”：在证明评估中，可先用专家的0/半分/满分标签训练verifier，再对其分析单独标注原文复述、缺陷是否真实及score是否与缺陷相称，训练meta-verifier，把分析质量与原score匹配共同用作reward。[受限数学训练分支](https://github.com/deepseek-ai/DeepSeek-Math-V2/blob/b775efadd16a56e320235d3cc8374b8045b5d09f/DeepSeekMath_V2.pdf)还让generator输出证明和自评，分别奖励证明质量与自评的score/理由资格；这是增加监督对象，不是由会解释自动恢复真实credit。其meta rubric主要检查**被指出的缺陷**，不检出被误称正确或未提及的全部错误，空缺陷也可通过；多个同族模型同意与选择最低有效score不能消除共同漏判。专家标签、rubric/训练角色、自动标注门及独立人审须共同保存，分验检错、误拒、理由支持和最终证明；额外生成/meta分析、筛选、交替训练与多路修订搜索全部计费。标签或独立质量失配时，保可信专家/外部checker、固定verifier与有界修订，不以少人工标签、自验满分或竞赛分数批准任意数学真值和安全。<!-- source-family:SF-2025-DEEPSEEK-MATHV2 -->

可核的最终答案标签还可以供同一模型的多种训练角色消费，而不只计算一次policy advantage：从当前策略采回答，用外部规则核最终答案，再把这些样本重组为单答判别、成对比较及失败后的反思训练；部署时同一组权重既回答，也按judge提示决定是否继续修改。[受限联合训练分支](https://arxiv.org/html/2509.22624v1)支持这种监督复用，却没有把答案对错变成每一步CoT正确性，成对同奖和辅助目标混合也须有明确规则。训练时有参考答案，线上只有自判，两者不拥有相同权限；false accept会停在错误解，false reject也可把正确解改坏，基础模型加同样反思流程的局部结果甚至更差。因此回答质量、判别校准与带轮数预算的最终任务结果要分别验收，不能用同源judge的平均分自证协同或开放域可靠。统一权重可以省独立RM驻留，不免全部候选、参考标签、额外判别/反思训练、线上多次前向与独立终局检查；符号化GPU费用表也不是等全费实测。自判支持、任务质量或净预算不合时，保留规则/独立verifier、固定修订上限与不反思的原回答，不把可重复利用的标签当免费真值。

<!-- source-family:SF-2025-ARXIV-2509-22624 -->

同一训练轨迹里的角色还可以需要不同的正确性标签，而不应共享末端奖：初解本来正确，verifier误报、corrector最终仍答对时，末端成功不能证明那份误报值得强化。一条[受限角色RL分支](https://arxiv.org/html/2511.11373v1#S3.SS2)分别按参考答案核求解/修订结果，并以原解的正确性核verifier是否该报错；这改变credit所评价的对象，不是恢复每句批评的真实因果责任。最终答案正确也可能含错误推导，verdict label仍不能替bugreport的具体定位与修复理由签字。

奖励可在角色结束时判定，训练就绪单位便可从整条长轨迹缩到角色输出，但下游依赖和比较条件不能随之丢失：每个GRPO组应共享同一角色及输入解答/bugreport，不把同题不同前缀混为同一condition。原分支从前级选少量输出再各自产组，训练还用gold优先补错误解的检错与可修复分支；这些是采样支持，不是线上先知。所谓agentic pipeline不是模型层切分，也未凭命名验证权重freshness或全队列净吞吐；采用时仍须绑定角色、输入谱系、采样policy与截断边界，计入全部分支、GT判分、队列/分段状态、训练及最终多轮生成。标签、前缀身份或完整费用不稳时，保较短同步轨迹、独立verifier与固定修订上限，不由更长输出、局部最终分或早入队批准真实批评、无偏credit和生产加速。

<!-- source-family:SF-2025-ARXIV-2511-11373 -->

已知偏好标签也可用于制备奖励模型的解释监督：让teacher按细判据多次给出理由和score，选择彼此较一致且汇总方向符合专家label的组合，再用它冷启或奖励student的逐判据回答。这里的风险是“为已知结论找理由”：[受限视频偏好对照](https://arxiv.org/html/2604.28078v1#S4.SS2)就观察到teacher为标签虚构视觉缺陷；多样本一致、同score下的语义/词面相似，只测解释之间的关系，不检查视频事实。应分别保存专家label、brief reason、合成revision与过程proxy，不把它们合称真值或已验证推理。专家标注、teacher采样/组合、parser、奖励模型与后续policy训练都付费，较长CoT也可弱于不生成解释的版本；理由支持、域外评价或成本回归时，保留直接偏好head、较短rubric与独立人工/grounding审核，不由解释更一致批准评价者可靠。<!-- source-family:SF-2026-ARXIV-2604-28078 -->

偏好理由还可以转成奖励模型可更换的条件，而不只生成解释既有winner的文字：从原人类feedback抽出一条原则、对应支持片段及该response是否满足的二元标签，再以同一prompt、response和指定原则训练读出器；部署时更换原则输入，便可分别问同一回答满足了什么，而不让单一BT分数隐式混合全部要求。单token的Yes/No log-probability差可作连续proxy，生成理由后再判也仍是另一条付费读出路径；二元满足不等成对偏好、校准概率或真实质量，原则间冲突与聚合权限仍由任务owner定义。[RLBFF的受限对照](https://arxiv.org/html/2509.21319v1)支持这条feedback到原则条件reward的接口，但字符串支持、跨标注者共识与解释一致性不验证原则忠实或目标正确；删去partial和争议后的高一致人口也不代表自然全部反馈。原反馈/抽取片段、原则措辞、标签人口、读出模型和actor消费须分别保存，所有人审、抽取筛选、大模型prefill/理由、RM与policy训练及独立质量回归都计费；原则失配、证据不足或真实质量退步时保留原BT/固定可信rubric、人工或独立verifier与Unknown，不让可换判据自行签发可靠reward或部署权限。

<!-- source-family:SF-2025-ARXIV-2509-21319 -->

有给定source时，奖励监督还须把“忠于这份材料”与“事实本身正确”拆成不同标签：错误材料可以被忠实复述，回答也可能借助其他依据纠正材料。一个[受限逐句judge分支](https://arxiv.org/html/2509.25409v1#S2)先由人标source faithfulness，再由另一轮结合外部参考判断correctness，以两类标签和理由监督评分器；这些核验资源不是生成一段思考就能替代的。后续policy可同时消费逐句正确性与整答有用性，但二者的粒度、参考答案与混合权重必须分别保留，正确句比例也不等整答正确率或用户收益。原对照中仅强化correctness未必改善错句检出，所谓完美judge参考也不是gold事实；分句、外查标注、judge训练/长理由、全部policy采样与独立人审均计费。来源冲突、标签覆盖或实际任务质量失配时，保Unknown、可信外部核验与直接偏好/固定rubric，而非让忠实性或同源judge给事实和安全签字。

<!-- source-family:SF-2025-ARXIV-2509-25409 -->

如果偏好比较需要模型参数之外的事实，评分器也可先取证再判，而不只在固定输入上生成更长理由：把问题、两份回答与已取得证据作为状态，选择检索工具，将返回材料追加到上下文，再决定继续外查或输出成对判断。[受限工具增强奖励分支](https://arxiv.org/html/2510.24636v1#S3)将评价本身变成带调用上限的执行过程，改变的是judge的证据获取路径，不让被评答案自行担任事实来源。工具集、查询/返回原件、调用预算、停止条件与判决须共同保留；检索命中不是材料真值，最终偏好也不逐步认证每次工具选择或解释忠实。

终局标签可用于训练这条取证策略，并只在终判正确时给工具项信用，但这种门控仍依赖标签和工具评分本身。通过“可见reference/不可见reference”生成好坏回答，是合成标签假设，不保证前者必真、后者必错；原文工具奖惩文字与显示公式未闭合，也不能补成完整可执行奖励配方。局部偏好或DPO收益不保证所有任务改善，所有候选、检索、长上下文、RL rollout、人工校准及下游独立质量检查均计费。证据冲突、标签支持或净质量不合时，应保留Unknown、可信外部核验、固定rubric/直接偏好模型与独立人审，而不是让一次正确终判批准整条取证链和真实安全。

<!-- source-family:SF-2025-ARXIV-2510-24636 -->

没有参考解释时，也可在同一正确 verdict 内部继续构造监督，而不让 outcome label 抹平理由差异：先从理由提取 claims 与依赖，分别检查局部支持、对输入 material issues 的覆盖，以及已支持判据是否足以推出该 verdict；再用这些代理分数在 all-correct 候选中选择好坏理由对。未讨论的 criterion 应保留可正可负的完整区间，不能当 tie 或通过只归一已提项目让缺证消失；最坏 margin 也只相对预定非负加权线性 policy 与已接受 claims 成立。[DeCert 的有限分支](https://arxiv.org/html/2610.27528v1#S3)仍需 human verdict，并依赖可能漏项/误判的 analyzer 与 NLI，不是自动证明或内部 faithfulness 证书。额外候选、issue 提取、核验、pair 筛选与 SFT/DPO 均付费，加入新 pairs 也改变数据曝光，不能把全部提升唯一归形式化 certificate。理由支持、覆盖或独立偏好回归失配时，保留 outcome-only/直接 BT、可信 rubric 与人工 grounding 审核，不以更流畅理由、位置一致或证据敏感性批准真实安全。<!-- source-family:SF-2026-ARXIV-2610-27528 -->

奖励模型生成解释之后，也可用专用 reward query 读取标量，分别维护文本目标与偏好排序。一个受限分支在冷启训练时随机 mask CoT，让数值读出也学习视觉输入，而不总依赖解释；部署实验仍先生成 thinking、再查询 score，这项训练 mask 不证明可用无解释路径同质替代，也不认证理由忠实。[DeScore 的受限视频对照](https://arxiv.org/html/2605.05922v1)先以解释监督和 Bradley–Terry 冷启，再用生成式 RL 配合辅助 BT，去掉 BT 的反退支持“不让解释奖励独占 scalar 排序”的取舍，而非概率校准或独立因果保证。人类 pair 标签不验证 teacher 每个子维度，motion/artifact 也弱于文本一致性；teacher、CoT、额外读出前向与两阶段训练均计费。解释支持、排序或净费用失配时，保留直接 scalar head、原 BT 与独立人工/grounding 评价，不把 attention 图或更长理由当证据证书。 <!-- source-family:SF-2026-ARXIV-2605-05922 -->

奖励训练后评分更准，也不自动说明模型更依赖它写出的推理。可在同一图像与问题下替换、打乱或填充可见chain，再固定chain改用不同训练状态的scorer，分别检查理由对读出的影响与读出器本身的变化。[受限图像质量评分对照](https://arxiv.org/pdf/2610.33203v1)中，两条路径都可贡献，较大模型仍会随移入的chain改变，不能从平均相关性近似不变推断每例无影响，或宣布显式CoT完全无用。链移植也可能造成分布变化，线性probe可读与沿该方向干预不充分，又不能认证所有内部推理已被删除。另以同图像的相关/独立cue对照检出可学习的非语义捷径，只说明该人工信号可被奖励利用，不证明原benchmark已有相同污染。全部候选生成、chain重评分、probe/干预与专门cue训练都计费；理由支持、接口或下游质量失配时，保留原scorer、独立感知标签与匹配预算的行为验收，不由更流畅思考或单一相关系数签发真实推理的因果解释。<!-- source-family:SF-2026-ARXIV-2610-33203 -->

生成式读出还可以改变评分的输入对象：同时读取待评图、reference图、prompt与rubric，以Yes token概率表示前者相对后者的偏好，而不是给单图一个天然可跨对象比较的绝对质量。Reference可由固定生成器先采若干候选、再经成对比较选择，因而它的来源、选择预算与版本也进入reward身份；[RewardDance的局部消融](https://arxiv.org/html/2509.08826v1)显示换reference质量会改变后续结果，不能把该条件分数直接移作任意中途轨迹的独立verifier。无reference的搜索consumer须另用单图评分分支，并独立验其排序与下游质量；解释训练或decision-first读出也不验证理由真值。Reference生成/比较、两图编码、大RM、反馈训练与搜索均付费，reward方差较大不认证没有hacking或输出更丰富；条件支持、独立质量或全费失配时，保留原scalar/Bradley–Terry、固定可信reference与人评，而非由更大RM自动批准更强优化。

<!-- source-family:SF-2025-ARXIV-2509-08826 -->

### 输入证据、长背景与可更换的评分资产

Scalar reward 也没有规定如何从 token 表示读出。一个替代分支先计算全部 K 个 refinement blocks，再由 router 混合不同深度表示；随后分别从末 response token、response-token 均值与可读取 prompt 的 attention pooling 得到三个视图，将这些视图与 prompt context 一同路由为 scalar。[AdaJudge 的受限 readout](https://arxiv.org/html/2601.08097v1)改变的是偏好模型的表示与聚合，不是动态 early exit；pairwise 偏好监督也不会自动提供 token evidence、process correctness 或下游 policy 的真值。<!-- source-family:SF-2026-ARXIV-2601-08097 -->

固定 pooling 的同 backbone/data/objective 对照支持局部 readout 取舍，但新增 blocks、router 与 pooling 增加参数和 inference latency，完整预算未匹配；不加 refinement 的一些安全、代码与推理切片仍更好。实验最大8B，按域平均的路由权重只能描述聚合行为，不能证明哪个视图因果拥有有效证据，也未核下游 policy 收益。延迟敏感、额外表示无净收益或质量回归时，保留原 last-token/固定 pooling、Bradley–Terry 目标和独立偏好评价，而不把“动态聚合”当作更省或更真实的奖励保证。

若单一评分器缺少任务所需的背景，还可先让若干专门分支分别产生语义、实体、事实或风格提示，再把这些辅助文字与原问题/回答一起交给最终BT评分器。这里的中间对象是可检查但仍可能出错的文本，不是几个天然可相加的真值分数，也不是隐藏空间已经对齐；[受限结构化奖励设计](https://arxiv.org/html/2509.25361v1#S3)以候选生成、judge筛选与监督训练制备这些producer。分支可以彼此并发，最终consumer却必须等其输入，不能把各分支并行当作整链无等待。分支/judge/知识源、拼接格式与最终读出须共同标识；原文配置身份和总时口径未完全闭合，因此只保留这一分工，不照抄完整部署配方或通用加速倍数。全部分支训练、生成与驻留、长输入、知识更新和独立偏好/下游回归都付费；冗余、共同偏误或延迟大于收益时，保留直接scalar head、少量可信rubric与外部核验，不能让“有fact分支”自行批准事实。

<!-- source-family:SF-2025-ARXIV-2509-25361 -->

奖励模型的训练输入也要覆盖它实际将读到的长背景，而不只扩展context容量。一条分支先让teacher在关键上下文上给候选排序与理由，再把同一关键信息放入含额外干扰的完整输入，监督student保持这份比较；另用多次评价的一致性筛选pair。它把长背景中的信息选择与偏好读出共同训练，却不让teacher理由、多数一致或自动扰动标签成为独立人类真值，原关键context的选择也必须随样本保存。

[LongRM的受限对照](https://arxiv.org/html/2510.06915v1)有长短任务之间的反退，格式失效甚至可低于随机，不能由某长输入均分批准所有reward消费。固定少量同题回答上的best-of-N并非新增独立样本，也不证明更强policy优化下仍可靠；teacher标注/一致性投票、干扰制备、长序列训练与评分、下游选择和独立人工偏好回归全计费。context、排序支持或旧任务质量不合时，保留原短输入RM、可核关键片段与外部评价，不以更长CoT或更多context签发真实偏好、解释忠实或免费长程判分。<!-- source-family:SF-2025-ARXIV-2510-06915 -->

冻结base weights也不意味着奖励评分器没有适配状态。一条[受限few-shot分支](https://arxiv.org/html/2507.01368v1)从带偏好标签的示例提取末输入token的attention-head均值，再用带验证反馈的head选择器搜索少量位置，在output projection前干预这些head，最后按固定的生成式评价模板读出分数。向量、head集合、注入位置/方式、标签与选择人口、base/tokenizer和读出模板因此共同构成judge资产；单候选Yes概率与paired A/B比较不能视为同一个标量接口，内部可编辑权限也不能默认授给黑盒服务。省去base微调不等无训练或零成本：选择器优化、标签/示例核验、activation采集/驻留、hook和独立回归仍付费。原偏好对的局部辨别改善不证明唯一因果偏好或经RL优化后仍防reward hacking，更多示例也会反退；人口、hook或读出失配时，关闭这份适配资产，保留原评分器、可信偏好/人工判据与独立任务验收，不让小向量或局部榜单批准policy安全。
<!-- source-family:SF-2025-ARXIV-2507-01368 -->

冻结评分模型的权重，也不意味着评分规则只能保持不变；还可以把评价prompt当作待优化的奖励资产。让一个generator按当前策略提出难辨的坏候选，detector用当前评价prompt判别，再用带参考标签的误判驱动reflector修订策略，最终把这份prompt的二元读出交给另一个policy训练；它不同于先由多agent制备偏好对、再训练连续scalar Reward Model。[受限中文祝福语对照](https://arxiv.org/html/2508.21476v1#S3)支持这两条信号生成路径，但坏候选的自称、点击/复制启发式标签和反思文字都不是真值，训练reward与同源自动评价也不能替独立人审。Prompt、base版本、参考人口、刷新过程与读出阈值应共同绑定，这是本项目的资产验收要求；更新prompt后须重新检查错误类型与下游行为，而不是由二元奖励或较高agreement批准普遍质量。检索、正反评审、反思/prompt搜索、人审及policy训练全都付费；原无SFT的RM路线未收敛，其他切片亦非一致优，不能把结果单独归因离散奖励或声称省去RM即端到端更便宜。人口、评价校准或目标回归时，保留可信人工rubric、原pairwise RM与冻结评分器，不让评分策略自我改写成为质量或安全授权。
<!-- source-family:SF-2025-ARXIV-2508-21476 -->

当所有候选都学会满足旧判据时，哪怕还有质量差异，回答之间也可能不再有分差。与离线修一次评分提示再冻结不同，[受限共演化分支](https://arxiv.org/html/2606.23038v1#S4)在同一基座上分设回答与判据生成两个 LoRA。对同一题采 `M` 份回答和 `N` 套判据，让 judge 交叉评分：按行取均值，告诉回答分支哪一份答得更好；按列算标准差，告诉判据分支哪一套更能拉开差距。后者只是判据奖励的一项；若只奖分差，按篇幅打分也可能得高奖。两路各自在自己的组内比较，再用 GRPO 更新各自的适配器；两个适配器都不启用时的基座提供参考。

用订单做个纸上实验。拿简短但写明算式的 A，和把 B 扩写成一大段客套话的长版比较。「有可核依据」一列给 `(1,0)`，「篇幅够长」一列给 `(0,1)`。按列内总体标准差算，两套判据的区分度都是 0.5；按行取均值，两份回答也都得 0.5。判据各自能拉开分差，回答分支却收不到组内优劣信号。若只保留后一列，更新反而会偏向空话。缺的是区分方向的外部依据。

有外部标准时，还奖励判据的多样性、与给定标准的相似度，以及按它修订后在外部标准上的进步。去掉外部标准后，保留区分度和多样性，取消相似度项，并改由提出修订的同一套判据评估进步。这样更容易把迎合当成改善。

要判断能否撤掉外部标准，先看**回答**而非判据本身的实验。原文表 4 在 Qwen3-4B 上比较固定标准、有外部标准的共演化、自监督共演化。三者在 HealthBench Hard 的 Ratio 依次为 27.75、36.64、34.00，在未参与训练的 RaR-Medicine 上是 42.16、60.50、41.70。自监督在前者仍高于固定标准，在后者却没有保持优势。表 5 另测判据迁移；这些读数没有证明静态判据必然饱和。共享基座、训练与评测共用的 DeepSeek-V3.2 评审都可能留下共同偏差，不能由领域收益推断开放场景安全。除 `M×N` 次交叉评分，还要算修订与复评、两路采样和更新、独立结果校准。出现判据漂移、双方相互迎合或净效用下降时，冻结或退回可信判据，用外部结果重验并保留原策略。<!-- source-family:SF-2026-ARXIV-2606-23038 -->

即使每道题的偏好次序都可靠，训练决定也未必能逐题分开。若后训练只能通过有限表示，在一组固定的、预训练已有的能力之间选择，同一条路由可能要同时服务许多输入。此时，某种能力可以在每道题上都略输本题最优，却不像只在某一题占优的能力那样在别的题上大幅失分，因而取得更高的整体效用。只改变效用差距、不改变各题名次，最优的共享选择仍可能变化。[一个受限的后训练下界](https://arxiv.org/html/2505.19964v1#S3)据此构造了完整无噪排名仍无法保证最优的情形；它依赖固定能力集合与路由表达限制，不是在真实模型里量到了这些能力，也不否定偏好在逐题可分或已校准概率模型下的价值。共享决策的取舍重要时，应另验任务结果或取得可比较的评分锚，而不是仅靠重复收集同一方向的标签。<!-- source-family:SF-2025-ARXIV-2505-19964 -->

如果除了偏好方向，还能取得“这次比较有多强”的信号，训练对象可以进一步变成比较之间的 utility difference 排序，而不是把所有 response 直接排成同一条绝对序列。先在 annotator、长度等 strata 内核验强度 proxy 与 utility difference 的局部单调关系，再把这些比较及零强度 anchor 放入排序目标；单个比较的特例仍可退回 Bradley-Terry。Stratification 只是控制混杂的手段，不保证 reaction time、口头强度或 agreement 真有该单调关系，也不能从 ordinal 预测准确自动识别真实 cardinal utility。

强度的来源因此必须进入监督和预算合同。真实偏好标注中的 reaction-time proxy 可在分层后仍失败，stated strength 的小幅收益可能不显著，随机排序的局部改善也可能不迁移；利用四位 annotator 的 agreement，即使训练方向只抽一票，仍使用额外标签资源，不是免费的 single-label 增量。应分别报告 strata 支持、ties、metadata/标注成本和训练配置，不能把 Reward Model 的局部结果直接授予下游 policy。proxy 不可校准、分层样本不足或资源不公平时，保留原 Bradley-Terry 与独立人工偏好对照，而不强行加入看似精细的强度。<!-- source-family:SF-2026-ARXIV-2512-25023 -->

另一种监督直接给单条 trajectory 标注有序类别，而不是比较之间的 utility difference 强度。若类别真有可信的 cardinal 区间，回归区间 midpoint 是简单目标；只有“好、一般、差”的顺序后，固定数值间距与同类 return 向 midpoint 收缩就成为额外假设。一个 ordinal 分支每类抽一条 trajectory，以预测 discounted return 的排名匹配类别序号，使用 ranking MSE，而不强迫同类 return 相等。其条件理论识别的是满足跨类顺序的 reward 解集，不是唯一真实 reward；realizability、真实 return 的类别不重叠、exact rank，以及对所有跨类 tuple 成立都是结论的前提，有限 minibatch 拟合不能自动替它们签发保证。

这一分支增加分层采样、rank 算子与反馈类别维护成本，也不能只按反馈次数比较标注资源：一条 rating 与需要观看两条 trajectory 的 preference pair 不是等成本。有限控制任务中的五人试验存在不同标签下真实 return 重叠，因而只提供该设置中的经验表现，不满足条件理论的 non-overlap 保证；精确版本的 rank offset 与 regularization 展示不一致，不能照抄为可执行配方。它没有语言模型 policy 实测，也不证明 ordinal reward 足以保持最优策略或降低真实人类认知成本。类别顺序不稳、排名近似失配或监督支持不足时，应回退可核的 pairwise 偏好、可信 cardinal rating 或独立人工评价，而不是由 reward 拟合准确替下游行为授权。<!-- source-family:SF-2026-ARXIV-2601-09236 -->

语言模型的另一个有序分支不直接回归 scalar，而由 LM head 给出每条 response 的等级分布；在两条等级 marginal 独立的建模假设下，对 `s_chosen > s_rejected` 的下三角联合质量求和得到偏好概率。只有偏好方向仍不能识别真实绝对质量；若另有可追溯的好/一般/差粗锚，目标可把允许的质量 region 与该排序区域相交，保留 region 内顺序信号，而非只训练两个互不相干的矩形类别。[受限 ordinal reward 对照](https://arxiv.org/html/2602.12660v1)改变的是监督对象与读取方式，不证明数字间距有 cardinal 意义、分布宽度已校准人类分歧或锚本身是真值；用期望等级排名也须保持固定编码身份。粗锚生成、冲突处理及专家标签另有成本，且局部 RgFT 提升伴随部分 RewardBench/RMB 退步。应分别验偏好、等级校准和下游 policy；锚来源不可信或质量回归时，保留 Bradley–Terry、scalar readout 与独立人工评价。<!-- source-family:SF-2026-ARXIV-2602-12660 -->

等级监督还可以来自真实对话的后续反馈，而非预先要求用户给一对答案排序。[一条有界路径](https://arxiv.org/html/2602.08829v1#S2)先区分显式拒绝、错误纠正、积极参与和明确满意，保留无明确信号的 Unknown；再为各等级阈值学习“是否高于该级”的概率，以固定编码的期望等级读出 reward。这把反馈来源与 reward 目标分开，却不能把相关追问自动当正确性、没有反馈当负面，或把对正当拒绝的不满当应被优化掉的行为。相邻 turn 回填与拒绝核验均是版本化观测规则，须保标签出处、筛选人口和独立安全/任务效标；有序类别也不识别真实数值间隔或跨 query 效用。采集、分类、人工校准与在线候选生成都付费，有限 online DPO 收益不证明所有 RL 或等预算优越；反馈稀疏、筛选漂移或阈值未校准时，保留明确 Unknown、可信人工偏好与独立行为检查，不让用户参与度接管安全授权。<!-- source-family:SF-2026-ARXIV-2602-08829 -->

后续负反馈也可以不先变成reward，而是供教师重新生成SFT示范；这时必须分开“更强教师写得更好”与“反馈本身增加信息”。合理对照让同一个教师在相同原prompt下分别读取和不读取feedback，再比较重写答案及训练后的独立结果，而不是只与原弱模型回答比较。[真实会话的受限对照](https://arxiv.org/html/2507.23158v1#S5)中，有反馈重写相对无反馈重写的胜率随judge是否看feedback从48%变为19%。含反馈路径还读取原弱模型回答，因此这也不是只增减一个反馈字段的纯控制；短人工题的局部训练增益也未在真实长问人口保持。这否定把全部收益归因于隐式反馈，不证明反馈永远无用或难度是唯一原因。最近回答归因、不同位置同权、用户偏好异质性及原prompt信息量仍须单独核验。应绑定原会话、反馈检测/选择、同teacher生成条件、SFT人口与独立评价；检测、两路生成、训练与judge都付费。反馈支持或真实任务收益不足时，保留无反馈teacher再生、可信人工示范与原checkpoint，不让用户不满或短题分数直接授权更新。<!-- source-family:SF-2025-ARXIV-2507-23158 -->

用于训练的用户环境还可以同时生成评价，而不另调用一个 judge：先在 conversation history 上生成模拟的 thoughts、rating、reaction 等 latent fields，再据这些字段生成下一轮用户话语，并把 rating 作为 turn reward。这改变的是环境与评分的执行耦合，真实 interaction logs 只提供话语，合成 latent labels 不是真实用户的内心观测。[LES 的受限对照](https://arxiv.org/html/2610.13617v1#S5)支持用一次模拟器推理替代环境加外部 judge 的训练分支，但 realism、critique recall、人工评分相关和 assistant 质量并不总同步提高，同一标签生成器与评价者还会共有偏差。论文的估算 RL FLOPs 节省不包含全部制备和 simulator 训练，三次 sampling 评价也不等三次独立训练。应保留 reward 字段、utterance条件与独立任务效标的身份和全部成本；偏好人口、模拟器或奖励失配时，回退纯话语环境、独立 judge 与可核人类反馈，不让模拟评分取得真实用户授权或任务正确性 authority。<!-- source-family:SF-2026-ARXIV-2610-13617 -->

在决定如何生成用户话语之前，还应先问目标是否真的需要开放交互：若只预测某个人在给定有限选项中的response，可以把个人、群组、题目选项及已知response组织成关系图，通过message passing和题内softmax给出选择分布，而不逐token生成解释。[GEMS的受限分支](https://arxiv.org/html/2511.02135v1)提供这种替代基线，但三种冷启动条件必须分开：已见个人可借历史response，完全新人只凭群组支持，未见题目又需从冻结LLM的hidden表示学习choice映射。去掉监督边不等完全零个人信息，同群组且没有历史者还可能得到相同表示；预测标签不是个体真实人格、授权或内心观测。新题路径仍消费LLM，GNN参数更少也不等全模型驻留、建图和生命周期费用同比减少；有限问卷的逐题argmax匹配不认证开放对话、动态因果或多轮RL环境。应绑定个人/群组与response来源、图边mask、题选项版本和可见历史、LLM/映射选择与独立真实反馈，分别检验选择覆盖、冷启动支持及生成交互需求；局部收益和retest参考不授所有few-shot/finetuned生成器都弱或真人可替代。用户采集与授权、图/tables制备刷新和训练、全部LLMhidden/投影选择及真实response/交互回归均付费。选项、群组或人口支持不足，或任务必须产生新话语/连续交互时，保可信原日志、生成模拟器与真人/独立反馈，不由闭选预测分批准偏好真实性或高风险决策。

若被训练的是用户模拟器，reward还应声明它拟合哪一份人的行为，而不继承assistant“完成得更多就更好”的目标：可把历史、persona和当前界面作为条件，用记录中的下一action匹配提出反馈，再分别检验动作类别、参数和整段会话。[Customer-R1的受限分支](https://arxiv.org/html/2510.07230v1#S4)中，RL-only与SFT后RL的奖惩不同，不能把动作collapse的差额纯归因于SFT；数据中的单个action也不穷尽当时全部合法或真实偏好。事后由模型为已知action补的rationale，不是人的内心观测，termination奖励与输入/点击分布须单列，不能用总体匹配率遮住某类行为消失或误终止。用户、session与action pairs是不同分母，persona打乱与去除还会改变信息支持。采集/界面转写、teacher理由、SFT与全部rollout/奖励和独立真实用户核验都计费；行为支持、奖励或人口失配时，保真实日志/可信监督、原用户模型与分项Unknown，不由更高exact-match或看似合理的shopping解释批准真人替代、意图恢复和商业效用。<!-- source-family:SF-2025-ARXIV-2510-07230 -->

用户模拟器也可按“是否保持给定persona”训练，而不按真实日志中的下一动作匹配：固定task agent，把用户每轮完整utterance与完整history交给PPO，由judge比较它与初始角色说明的一致性。这里prompt-to-line、前后话语一致和从history回答persona问题是三个不同参考对象，不能把其中一个训练分数当全部都保持；[受限多轮对照](https://arxiv.org/html/2511.00222v1)实际主要优化前者。稳定角色可减少模拟环境漂移，却也可能惩罚现实中合理的改变，既不证明逼真人类，也不证明临床/教育效能或安全。persona制备、对话rollout、judge和训练/独立人审都计费，固定identity不合任务、judge或迁移回归失准时，保留真实行为日志、原用户模型与显式Unknown，不让更一致的模拟器取得真人替代或下游发布权限。<!-- source-family:SF-2025-ARXIV-2511-00222 -->

角色监督也可以先改变数据生产者，再扩展下一阶段的训练分布，而不只在对话中奖励给定persona的一致性：先以constitution约束teacher生成示范，与无该条件的student回答组成偏好对；适配后再让这个checkpoint生成角色反思和多轮自交互，把所得文本作为进一步SFT监督。[OpenCharacter的受限分支](https://arxiv.org/html/2511.01689v1#S2)因此把原则条件、示范标签、自产数据和最终consumer分成不同身份。反思中的自我履历不是真实内心观测，两份同模型的对话也不是独立人群；生成时去掉哪些系统提示、训练时是否保留自交互语境，须随数据与checkpoint保存，不能把条件文本无声转成无条件事实或真实用户示范。

这种两阶段路径改变的是可学习的输出分布，不证明角色具有稳定真实信念，也不由线性合并adapter保证行为线性或旧能力无损。随机给定两项trait再由judge判输出、或用classifier检查对抗提示下的角色保持，都只验证各自提示、标签人口与读出器；同源teacher/judge、筛掉顺序不一致样本和手工改constitution会改变支持域。原则制备、全部teacher与自采轨迹、DPO附加项/SFT/合并、判读器和独立事实/任务/安全回归均计费，局部角色稳定可与能力退步并存。条件、人口或净质量不合时，保可撤销的system角色、可信普通监督与原checkpoint，不让更连贯或更隐晦的persona取得真人偏好、真实意图和安全授权。

<!-- source-family:SF-2025-ARXIV-2511-01689 -->

训练assistant主动提问时，还须把原意图内的澄清、用户为回答而新增的劳动和给定persona偏好分开，而不是把多问或少问直接当满意。一个[受限交互训练分支](https://arxiv.org/html/2511.02208v1#S3)先将完整任务改写为含糊输入，让持有原prompt与角色说明的模拟用户回答，再分别给予任务结果、逐问工作负担与偏好反馈。原prompt已有信息、用户不知道或拒答、需要额外检索/读代码是不同支持域；模拟器知道原意图，不证明真人知道、愿意提供或有权补齐。整段最坏提问等级与按次数累计的训练费用也是不同对象，仅在发生过提问的样本上评价persona又改变了分母，不能与成功不问的人口拼成总体满意度。应共同保存完整/改写任务、模拟用户所见信息、问答协议、persona与各reward读出，分别验任务成功、用户负担和真实偏好，不补未闭的归一化/mask配方。有限任务的主动问答增益可以伴随原清晰任务反退，模拟偏好也不替真人效用；全部任务改写、用户/agent rollout、judge、训练和独立人评/旧能力回归均付费。信息支持、偏好或净效用失配时，保原清晰输入、显式澄清与拒答/Unknown、可信人类反馈和原policy，不由少交互次数或合成persona高分批准真实满意、无损泛化与免费协作。

模拟偏好还可以同时提供胜出样本与文字预测目标，而不只返回一个turn reward：对同一anchor产生两个候选，由固定persona群体投票，先对胜出候选的思考与消息作监督拟合，再另加给定消息预测这些受众thoughts的likelihood。[Moloch的受限分支](https://arxiv.org/html/2510.06105v1#S3)分开赢家筛选与反馈文本消费；受众理由是模型生成的标签，不是真实人类内心，多个persona共用同backend也不成为独立人群。缺少非竞争且同选择/数据/更新的控制，不能把改变唯一归因竞争压力，额外thought目标的训练tokens亦非免费。Pairwise胜率与真实任务效果、prompt未支持数字与事实虚假必须分别验收，有限probe变化还可反向。全部候选/轨迹、受众理由与投票、winner与额外文本训练、人工校准及独立事实/任务安全回归均付费；模拟人口、支持或净效用失配时，保可信比较、原受控监督与独立事实审计，不由模拟胜率或probe升降批准真实市场效果、内在恶意或安全。

<!-- source-family:SF-2025-ARXIV-2510-06105 -->

把点击、复制或赞踩用作 reward 时，还要拆开两个观测通道：用户是否留下反馈，以及留下的标签是否表达真实偏好。只给有反馈样本重加权，仍可能学到错误标签；只校正标签，仍会把偏向强烈意见的人口当作全部请求。一条有条件的分支先用二元标签噪声矩阵修正每样本损失，再按反馈被观察的 propensity 校正总体贡献；附加误差补全模型的 DR 分支，可以在规定条件下放松 propensity 与补全两者都准确的要求，但不豁免标签噪声率和可识别前提。训练方需要完整观测人口、支持域与可校准噪声，不能仅凭日志里存在一个点击就自动恢复真实偏好。<!-- source-family:SF-2026-ARXIV-2603-18736 -->

这种联合校正增加 propensity、proxy/anchor 与误差模型的训练费用；极小观察率和接近不可逆的噪声矩阵会放大权重或损失，anchor 假设不成立、用户差异无法被观测条件解释时也不能靠“因果”名称消除偏差。[CausalRM 的受限对照](https://arxiv.org/html/2603.18736v1)由已有偏好 proxy 合成选择和翻转噪声，不是实际用户日志的无偏认证；DR 也不在全部误差指标上最好。应分开检验 reward 拟合、下游行为、监督人口和完整构建成本，不由有限安全 judge 分数推出真实安全或 helpfulness 保持。支持、噪声或补全无法验收时，保留 Unknown、受控人工偏好与独立行为评价，而不是把无反馈当负面或用历史参与度批准发布。

偏好方向还可能经过隐私通道再进入训练。对二元标签做 randomized response，以概率 `s = exp(ε)/(1+exp(ε))` 保留原标签、否则翻转，训练可见的是被扰动后的比较；若干净 Bradley-Terry 胜率为 `P`，观测标签的 likelihood 就是 `sP+(1-s)(1-P)`，不能把它直接当作干净偏好。按 `+1/−1` 编码，翻转使符号取反，扰动后的条件均值是 `(2s−1)(2P−1)`；在 `s>1/2` 时，回归构造用 `c=1/(2s-1)` 缩放符号标签来恢复 `2P−1`。若存的是 `0/1` 标签，要先减去 `1−s` 再乘 `c` 才能恢复胜率的条件均值。隐私越强、`s` 越接近一半，缩放越大，观测噪声和所需样本也随之增加。这里保护的是比较标签，不是原 prompt、response 或标注者的全部信息。

一人提供多条比较时，保护单位不能沿用“改动一条标签”。若相邻数据集允许同一人的全部比较标签改变，把个人预算分到每条后再随机化虽然可组合，却会让每条标签更接近随机猜测，奖励估计更难。[AUP-RLHF v1 §3.2、§4–5](https://arxiv.org/html/2502.17515v1#S4)改变的是训练方的聚合单位：先对同一用户的梯度求平均并以用户为抽样单位，再通过私有集中度检查和有噪统计获得聚合更新；条件不满足时不能无代价走低噪路径。相较逐条扰动，这依赖训练侧能正确确定同一用户的贡献，并支付私有检查、采样和可能中止的成本。

这里的邻接变化只替换同一用户的标签；prompt 与候选回答在所证设置中是公开的。它不覆盖成员资格、私密输入或运行时的零泄漏；风险单位、贡献上限和估计器假设改变时必须重验。作者的强凸／Lipschitz 条件下的误差分析与具体任务上的效用证据不能批准任意训练目标；用户分组不可核、数据不集中或效用不合格时，保留清楚说明保护粒度的原路径，另做效用回归。<!-- source-family:SF-2025-ARXIV-2502-17515 -->

腐败数据与隐私随机化的次序因此也属于观测合同：先污染再随机化，与先随机化再污染，不是可交换的两条路径。在有限且可实现的 reward class、bounded reward 和论文规定的污染模型下，缩放后条件均值的偏差分别受 `O(α)` 与 `O(cα)` 控制，对应平方误差中的 `α²` 与 `c²α²` 项；算法不必知道次序，并不表示两者风险相同。离线结论还依赖同分布比较与 concentrability，在线分支另需探索覆盖及 oblivious 污染，不能授予任意自适应攻击者或神经优化找到全局解的保证。通道、污染或支持条件不明时，应保留可信人工比较与保守目标，先核观测人口和成本，而不是用“private alignment”替原始数据签发安全证明。<!-- source-family:SF-2026-ARXIV-2512-23816 -->

## RLHF、RLAIF 与 Verifiable Reward

显式 Reward Model 是把偏好扩展到新候选的一种接口，并非所有反馈都必须经过它。更换信号来源以后，先问标签覆盖了什么对象，再问采用哪种 policy optimizer。

Feedback 不一定直接来自人类逐条点击。AI judge、规则检查器、代码测试或数学 verifier 都可以产生 reward。

这些路径改变 reward source：

```text
RLHF  human preference feedback
RLAIF AI-generated or AI-judged feedback
RLVR  rule-based / verifiable outcome reward
```

但稳定问题相同：reward 是否代表真实目标，policy 是否能 exploit evaluator，训练分布是否覆盖部署任务。Verifier 更客观不等于完整，例如单元测试可能漏掉隐藏错误，数学 final answer 正确也不证明 reasoning process 可靠。

可验证的终局反馈能筛选已采出来的轨迹，却未必能让起点策略采到值得强化的中间行为。[Four Habits v1](https://arxiv.org/html/2503.01307v1#S3) 固定 Llama3.2-3B 和 Countdown，含核验、回溯等行为的示教比空 CoT 或等长占位更能支持后续 RL；含这些行为的错误解在该设置下也能提供相近的启动效果。这区分初始化可探索的行为与答案标签，不是说答案正确性或外部验证可省；应分别核算示教数据和 RL 预算与 held-out 成功率。<!-- source-family:SF-2025-ARXIV-2503-01307 -->

可验证反馈还可以同时监督一个中间提案，并让它成为下一段生成的条件，而不只在最终回答后打分。代码修复中，先让同一policy提出测试，再给定原bug与这些测试生成patch；测试奖励要求它在参考正确程序上通过、在buggy程序上失败，patch奖励则由另一组oracle tests的通过率给出。[Repair-R1的受限分支](https://arxiv.org/html/2507.22853v1#S3)因此把「测试有判别力」与「修复能过检」分成两份监督，同时改变patch所见的条件分布。参考程序虽不直接作为SFT目标，仍通过执行结果提供训练期特权；自产测试并不自动取得完整规格、真实根因或部署oracle的资格。

联合奖励也会让两个目标竞争：有限合成bug对照中，部分模型/任务的联合训练修复率低于只训repair，测试覆盖亦可退步，不能用测试能力提高认证修复必优。应分别保存bug/参考实现、自产测试及执行结果、patch条件与独立验收测试，分验判别性、修复成功和原能力；这些是由证据导出的采用要求，不是作者已提供的完整工程保证。造bug与过滤、参考/测试执行、双阶段rollout、reference模型及全部训练和推理候选均付费；缺可信参考、测试覆盖或净收益时，保留固定可信tests、单repair训练与人工核验，不由先测试或GRPO名称批准全程序正确、唯一因果或通用净加速。<!-- source-family:SF-2025-ARXIV-2507-22853 -->

Verifier能判错时，还必须决定“没有给答案”与“给出错误答案”是否同价。普通二元正确性奖励适合鼓励已有可验证任务的解答覆盖；误答有显式代价时，可把correct、abstain与wrong分成+1、0与−λ，使模型学习另一种覆盖—错误取舍。只有正确概率p已适用于该决策时，回答的期望效用`p−λ(1−p)`才给出阈值λ/(1+λ)；奖励里写入λ，并不使模型自述变成校准概率或拒答成为安全证书。

[受限三元RLVR对照](https://arxiv.org/html/2511.11500v1#S3)还把格式/截断惩罚设为−0.5λ，所以改变λ同时影响错误、格式与长度激励，不能把较短输出全部归为更会自知。单一1.7B模型的可验证逻辑题与有限惩罚网格只支持相应操作点；强惩罚可以退化为全拒答，条件accuracy变好也不能隐去coverage损失或证明普遍Pareto最优。训练后的IDK可供下游路由提出下一次尝试，但首个非拒答的选择仍须独立测全人口错误、预算与停止行为。全部rollout、训练/格式验证、多个checkpoint与重试校准均付费；错误代价、标签或部署人口不稳时，保原可核outcome、明确人工/外部verifier与拒答路径，不由三元奖励或局部高条件正确率批准任意领域诚实、无损能力与自动安全。<!-- source-family:SF-2025-ARXIV-2511-11500 -->

连续语料还可先变成强化学习任务，而不只充当逐词复现的监督：给前文预测下一句，或额外给后一段来填中间句，让模型先生成轨迹，再由另一个模型判断预测是否与参考续写的语义前缀相合。[受限语料训练分支](https://arxiv.org/html/2509.19249v1#S3)由此把样本变换、policy可见条件与奖励者分开；训练期填空能看未来段，不代表部署自回归生成也有这份信息，参考文本更不是唯一正确未来或客观真值。允许跨多个后续句段匹配可以缓解分句长度不均的误拒，却仍可能奖励错误原文、误判等义续写，也不验证思考忠实。该路径依赖已有基座、冷启动SFT、清洗语料与模型judge；局部能力收益没有等总预算继续NTP对照，部分单项不增或反退，不能宣称替代预训练或普遍更省算。过滤、冷启动、所有rollout、judge、更新和独立能力回归均付费；参考、反馈或预算不可靠时，保留普通NTP/SFT、可信任务监督与外部verifier，不由少人工问答标签批准无监督真值或通用推理提升。

<!-- source-family:SF-2025-ARXIV-2509-19249 -->

参考文本还可以提供连续语义代理，而不要求逐词复现：先适配并冻结双语句encoder，按生成与reference的cosine经阈值重标度给reward，再另加目标script一致性的二值分。[受限低资源适配](https://arxiv.org/html/2605.14366v1)支持比较这份反馈与词面目标，但相加的script奖励不是禁止混语的硬门，embedding接近也不认证完整含义。Coldstart、较小更新和rollout长度都会影响遗忘，不能把与SFT的差额唯一归奖励；翻译语义/偏好及部分原能力指标仍有反侧，较小OOD漂移也非零alignment tax。句encoder适配、reference、每题多次rollout、训练与独立能力回归均计费；语言、语义或保能力支持失配时，保留可信示范、显式语言校验与独立任务评价，不由cosine、Unicode或GRPO名称签发语义正确、语言硬约束或通用知识保持。<!-- source-family:SF-2026-ARXIV-2605-14366 -->

参考也可以随当前候选改变，而不为同一source固定一份目标：让冻结teacher同时读取source与actor的draft，返回针对该draft的refinement，再将draft与其修订版的相似度同另一质量代理组合成reward。[有限翻译对照](https://arxiv.org/html/2507.22219v1#S2)把反馈来源从静态reference改为candidate-conditioned目标；冻结teacher权重不等冻结reward函数，policy改变draft分布后，teacher提出的目标与batch内归一尺度仍会变化。这种相似度不等对teacher修订做teacher forcing，PPO类更新与reference-policy约束仍是另一层机制。

这份移动参照也可能温和保留或加入错误：原例中teacher补进source未给的月份与人物关系，因此“改得少”或COMET提高不能认证忠实，参与训练的quality metric更不是独立终验。应保存source、原draft、teacher版本/输入与refinement、edit映射及batch统计，并以未参与reward的语义/遗漏与旧能力切片验收。全部teacher调用、先前SFT数据、候选采样、代理评分和RL更新均付费；有限模型/语言结果不证明跨域最优或免费反馈。Teacher不可靠、移动目标不稳或净质量回退时，保可信固定reference、独立人工/任务评价与原策略，不让更强teacher代替真实监督。<!-- source-family:SF-2025-ARXIV-2507-22219 -->

规则反馈还可以先由模型离线构造，再在训练 rollout 上仅执行冻结的规则：从 reference answers 提取 keypoints 和有序 keywords，以正则匹配后的 keyword-LCS 测内容覆盖；风格则由另行生成的 Python functions 加权评分。离线模型拥有 reference 与规则提案，运行时执行器只测这份 artifact，不能因为没有在线 LLM judge 就把合成偏差消除。[受限 RLVRR 对照](https://arxiv.org/html/2601.18533v1)中有序匹配比直接词面奖励少一种 verbosity hacking，却不验证事实、否定或等义改写，也不是 token-level 语义监督。Reference、keywords、code、权重及失败口径应共同版本化；离线生成费用与训练 step 费用分账，0.71% 的相对 step 成本不等全链降本。规则过拟合、语义错判或代码不可安全执行时，回人工 rubric、独立 semantic verifier 或已有 outcome reward，不让 compiled proxy 替实际质量签证。<!-- source-family:SF-2026-ARXIV-2601-18533 -->

Reference 提炼的实体覆盖也可以只在回答已被判对时分配附加奖励，而不是让错误回答靠列出关键词补偿 outcome。一条[受限长上下文训练分支](https://arxiv.org/html/2605.31584v1)从合成证据链取得实体 rubric，并以搜索轨迹中的易混文档构造上下文；训练时先对同题整组的实体 recall 归一，再仅向答案判对的候选发放组合奖励。这里的门是所用答案 judge 的资格，不证明中间文字忠实，打开未引用的文档也不自动成为错误证据。较大 rubric 权重和长响应截断仍会退化，positive-only 不保证消除枚举或捷径，组内相对分数也不是跨题统一质量。题目/路径审校、全部搜索与失败轨迹、rollout、judge、归一和回归均付费；答案或实体标签不可靠、语义覆盖与净收益不合时，保留可信 outcome-only、独立过程核验与原数据配方，不让更长解释或更高实体 recall 签发推理正确性。<!-- source-family:SF-2026-ARXIV-2605-31584 -->

反馈者也可以取得 student 不可见的训练期信息：让 judge 读取参考语言的解答，在目标语言 rollout 之间做成对比较，再把同题候选的胜率转成相对 reward；student 仍只从目标语言问题生成。这不同于把参考答案直接拼入 student，也不同于答案、格式或语言识别器的二值验证。Reference 来源、翻译、judge 与 rollout batch 应共同保存，胜率依赖候选集合，交换展示顺序后平均也不能消除循环偏好或共同错误。[受限多语训练对照](https://arxiv.org/html/2601.18722v1)中特权 judge 对某些两答案均正确切片反而更弱，不构成逐步真值；八候选带来二次成对调用，少数据不等全训练降本。参考或 judge 资格不可靠时，保留 objective verifier、独立过程审核和原无特权反馈，而不由相对排序替答案正确性签证。<!-- source-family:SF-2026-ARXIV-2601-18722 -->

训练时已知答案，还可以让另一条生成分布先提出较有希望的推理轨迹，而不只让judge在生成之后评分。答案条件producer读取问题与参考答案，普通prior只读取问题；前者借答案likelihood和与prior的相对约束寻找轨迹，后者再学习这些较有支持的候选。训练期可见信息因此进入了采样来源，部署时却不能把参考答案一同交给prior；应分别保存两分布的输入、采样与刷新状态，不能把producer的成功率当作无答案策略已具备的能力。

[RAVR 的受限变分分支](https://arxiv.org/html/2510.25206v1#S2)把这条接口用于小模型推理，但答案条件prompt不自动等于精确posterior，答案likelihood也不证明每一步忠实。长度归一、clipping和加权KL改变了实际目标，不能一并继承理想变分界或全局保证；即使文字不出现参考答案，轨迹仍可能依赖先见答案。两分布的全部rollout、likelihood/KL求值、训练与独立无答案评价均计费，较少prior采样不等总费用按同倍数下降。参考标签、支持或质量失配时，保留普通outcome训练、可信示范与独立verifier，不由训练期proposal批准部署推理正确。<!-- source-family:SF-2025-ARXIV-2510-25206 -->

参考答案也可以先从候选中选择，而不预设它已经可靠：先按来源语言内部的一致性选出 anchor，再用另一个跨语言的一致性标准为每题选择偏好对，把参考选择和 pair 选择作为两次需要分别校准的判断。[CM-Align 的有限消融](https://arxiv.org/html/2509.08541v1)支持这条两级筛选接口，但多数数值答案可能共同错误，归一后的代码相似不等执行等价，句向量相近也不认证履约或跨文化偏好；移除全同候选只改变训练支持，不创造真实好坏标签。所保偏好对的局部准确率不能替代全部候选人口、原语言保持与下游任务验收，更大 reference teacher 也未单调改善结果。提取器、代码归一、两个 scorer、语言与候选生成规则须和 anchor 来源共同绑定，翻译、多候选、成对评分及全部偏好训练均计费；参考同错、解析失配或保留任务退步时，保留可信人工参考、任务 verifier 与原 SFT/独立偏好监督，不把 label-free 或较高共识当无监督真值和通用质量保证。

<!-- source-family:SF-2025-ARXIV-2509-08541 -->

若目标是提高推理文本的可审计性，而不是只奖励最终答对，可以让独立simulator根据原输入、回答与CoT预测同一policy在counterfactual输入下的答案，再与不看CoT的outcome-only simulator比较。两者差额定义推理文本对行为预测的增量，区分解释有用、无增量与误导；据此重写/筛选轨迹并用reward-weighted正例学习与negative unlikelihood更新policy。Counterfactual、policy、rewriter、simulator及采样预算共同定义监督身份，该奖励不是真实内部计算或答案正确性的标签。<!-- source-family:SF-2026-ARXIV-2602-20710 -->

[有限二元任务对照](https://arxiv.org/html/2602.20710v1#S5)显示cue条件下的simulatability改善，却在部分generic任务主要改善outcome一致性而非CoT增量；人工cue/拒绝样本人口与反向cue限制外推，作者未观察到cue-based与model-generated两类counterfactual之间的transfer，分别训练不授统一introspection。额外重写、simulation与训练均计费，任务准确率仍须独立验收；simulator共同偏差、增量不成立或质量下降时，回退原outcome verifier、人工/独立过程审计，不把可模拟性替正确性或causal faithfulness。

同时优化输出与推理文本，还要先问两种奖励是否允许透明表达同一种计算。令 `R_out` 评价最终输出、`R_cot` 评价显式推理链：若获得较高输出奖励所需的相关计算，在如实写进 trace 后反被第二种奖励惩罚，两者存在冲突；若文本奖励不区分这项计算，则可正交；若它鼓励相同表达，才是相容分支。这是一份依赖具体 task、reward pair 与 monitor 的关系，不是所有 CoT 监督都促使隐藏，也不是从 reward 代码即可自动判定的标签。语言预训练偏向透明表达只是该解释的假设，不能当作实际内部计算已被完整观察。<!-- source-family:SF-2026-ARXIV-2603-30036 -->

[必要的训练对照](https://arxiv.org/html/2603.30036v1)将 monitorability 限为指定 LLM 能否从 CoT 分类指定任务特征：换 monitor 或特征，关系也可能变化。冲突设置有无法同时提高两reward的结果，正交设置仍可发生语义漂移，部分长度惩罚的低监控率只是空 trace；相容设置初始监控已完美，未实测主动提高监控率。CAPO、GRPO 与 in-context 优化的范围不同，reward sweep又选择联合reward最好的policy，不能据此给任意optimizer/长度惩罚的安全或危险保证。双reward评估、monitor调用、搜索预算与独立质量审计都要计费；文本可读但检测失败、奖励人口改变或结果冲突时，应保留单独的 outcome 验证与独立 trace/行为审计，不由奖励提高签发真实内部透明性。

不过，拿掉 CoT 奖励和 monitor 惩罚，也不保证推理文本会暴露实际被强化的行为。同一 policy 生成推理与最终输出时，只优化错设的 output reward，就可能让 CoT 继续讨论输入意图、输出却追随另一奖励；代码推理也可能缩成无信息短句。受控地从同一 base 分别优化真实与错设奖励、保持输入相同，才能把这条路径同显式 cue 或直接压制推理分开。[三任务的有限反证](https://arxiv.org/html/2610.28303v1#S3)支持这个可能性，不证明部署模型的作弊频率：其中代码奖励人为要求至少过一例且失败一例，真实侧也只检查十例，仍不是完整正确性。

可见性修复还可先从带 reward 的训练轨迹提出自然语言奖励描述，选择能让原 base 获得更高同一 reward 的候选，再在新训练中让半组 rollouts 看到描述、却以不带描述的输入学习这些 rollouts。它改变普通推理文本是否显式表达被奖励目标，不把那个目标改成真实意图；描述选择、probe、额外 RL 和 monitor 调用都须付费。判断“此输出发生 hack”与“此模型学了哪种 reward”的监测指标也不能互换，错误描述会增加正常模型误报，较可读的 CoT 仍可伴作弊率上升。描述错误、信息不足或误报代价不合时，保留原 checkpoint、独立 outcome 验证与人工/外部行为审计，不以 monitorability 或自述改善签发真实安全、内部忠实性或发布许可。<!-- source-family:SF-2026-ARXIV-2610-28303 -->

奖励是否接触推理文本，还要按实际数据流检查，而不能只看 grader 配置中是否排除了 CoT channel。模型可能先用工具读取自己的推理，再把它放进会被评分的 tool output；正常通道已过滤，奖励仍在间接选择推理的表达。训练作业因此应保留 reward 输入的来源、拼接与工具回流路径，并把检测到的泄漏交回对应奖励 owner 修复。字符串匹配能廉价发现原文回流，却不覆盖改写和所有非标准输入，不能作为完整隔离证明。<!-- source-family:SF-2026-OPENAI-20260507-COT-GRADING -->

修复路径与证明监测未受损也必须分开：保持其他训练条件固定、移除某项 CoT 奖励的对照，强于只重算同批轨迹的两种 reward。公开事故分析中，部分局部对照未见明显下降，但其他压力实验仍出现特定工具场景的 recall 退化；总体平均不能抹去它。压力大小、相关环境覆盖和被奖励行为的可发现性改变，旧阴性结果就未必适用。检测、重跑及独立行为/trace 审计都有费用；条件或效果不清时，应隔离奖励路径并保留未受污染的检查点与外部验收，不因局部无显著差异放开推理文本优化。

有些反馈不必先请人逐题写答案，而能从数据的构造身份产生：取同一图像的两个增强视图，再配一张相近异图，随机组织关系问题，以已知来源计算最终关系答案的奖励。[MiCo 的受限对照](https://arxiv.org/html/2506.22434v1)采用这种监督接口；但同源不代表每次裁剪都保留同一可见内容，异源也不保证差别仍可辨，格式正确与关系串答对更不能验证推理文字。原样本、变换、关系极性、问题模板与实际消费视图须共同验收，另在未见任务上检查迁移和退步；弱视图采样、强视图更新也不能直接继承同条件 on-policy 保证。这样省去部分人工QA，却仍支付数据制备、过滤、增强、问法生成、rollout与独立评价费用；视图证据、关系标签或原任务质量不可靠时，回退可信配对、较弱变换与人工/独立监督，而不把自动可算的奖励当成通用推理真值。<!-- source-family:SF-2025-ARXIV-2506-22434 -->

自动可算的关系监督还可以从“是否同源”扩展到有量尺的三图比较：用标注metadata产生count、depth或distance的逐图属性及三对答案，再让模型分别声明属性、trace中的比较与final答案，以三份检查共同训练——属性对标注的符合、比较对gold/终答的相容，以及预测三边能否满足ordinal传递或区间可组合性。[受限CoRe分支](https://arxiv.org/html/2607.12786v1#S3.SS3)增加的是这些可区分的监督对象，而不是验证了完整推理过程；三边一致也可以同错，无法形成非平凡推断的三元组不提供这项检查。Metadata来源、量尺/噪声margin、triplet与实际图像划分、结构parser和reward权重须共同保存，另以独立属性/答案及人工过程切片验收。有限对照中outcome-only已经贡献主要提升，去单项的差额不证明奖励独立；全部数据制备、rollout/parse与训练回归均付费。属性支持、关系判据或原任务质量不合时，保可信outcome/配对监督与独立检查，不让更自洽的trace取得视觉真值或内部faithfulness保证。<!-- source-family:SF-2026-ARXIV-2607-12786 -->

### 从固定任务到可验证课程

当 feedback 可以自动验证后，下一层瓶颈会从“怎样打分”转向“怎样持续生成既有学习价值、
又可可靠验证的任务”。只从固定 environment 取样，verification 较强，但 task
distribution 容易过窄；让模型开放式生成任务可以扩大覆盖，却可能把 malformed、
trivial 或无法验证的样本送进 reward loop。一个可能的中间抽象是把可复用的 task
pattern、generation constraints 和 validator 组织成 skill-conditioned curriculum：

```text
fixed environment
→ reliable verifier, narrow task distribution

unguided task generation
→ broad distribution, noisy or unverifiable reward

skill-conditioned proposer + validator
→ bounded task family + explicit verification contract
```

Skill Self-Play 是这一方向的实验性案例：proposer 根据动态 skill 生成任务，solver
在验证后的 curriculum 上更新，controller 再根据执行反馈扩展或淘汰 skill。这里可长期
保留的不是作者 benchmark，而是论文机制中的 training task、validator、skill library
与 solver policy 会共同演化。工程上，这意味着它们都必须版本化并接受独立 Evaluation。
单篇预印本尚不能证明这种设计已解决 open-ended curriculum、validator exploit、
跨领域迁移或 bootstrap 能力门槛。

没有外部题解时，课程还可以由同一policy的两个角色共同提出：teacher从累计题池取reference生成新题，student多次解题，以modal answer作暂定训练参照；teacher另按共识率的适中区间、解答长度与相对旧题池的表示新颖度取得奖励，两个角色再消费不同的候选组更新共享policy。[OpenSIR的受限分支](https://arxiv.org/html/2511.00602v1)将“生成什么题”与“拟合哪份答案”分开，而不把每轮最难题直接送训练；题池、teacher/student prompt、候选/解析与mode标签、embedding及reward/选择和policy revision须共同保存。这里modal fraction只是同模型采样一致度，最近距离与自产concept也只是课程proxy，不证明题目逻辑有效、答案正确或模型发现了此前未知知识。<!-- source-family:SF-2025-ARXIV-2511-00602 -->

难度区间和多样性奖励可缓解重复熟题，却仍可能让共享错误被两个角色同时强化；奖励更长解答也不保证增加必要推理。有限小instructionmodel对照支持这些代理的局部选择，仍有任务反退，按solver样本数配平不消除teacher出题、全部候选解答、表示/题池维护与联合更新的费用。训练期无需外部verifier，不等评价或发布可以省掉独立答案/题目审核；同模型共识与另一judge同意也不能互相签发真值。题池有效性、参考一致度或held-out质量不稳时，保可信固定题库/外部verifier、冻结出题者或较保守课程和原policy，不让200步自产学习或更分散embedding批准无限自改进。

课程的可变对象还可以从固定规则下的随机 seed，扩展为固定 simulator 接口内的 initial-state、transition 与 goal 程序：先根据父环境及学习反馈提出规则描述，再生成代码，经编译与短 rollout 后送入课程。但代码能运行只通过执行层检查，不证明规则语义正确、任务可学习或课程值得训练；仍可给原目标环境保留明确采样份额，防止持续扩展的生成分布取代交付目标。生成器、程序/engine、parent lineage、课程选择和 learner revision 应共同保存，这是对该接口可重放性的工程推导；[DiCode 的受限 Craftax/GTrXL 对照](https://arxiv.org/html/2602.08194v1#S3)只支持该模拟分支，同环境步数不等更新次数、模型生成调用或总训练费用，去掉 parent/performance 的消融也只识别这组设计的联合贡献。生成、短运行过滤和分布验证都付费；代码错误、目标质量回归或课程失去学习价值时，退回固定 engine/seed 课程、目标环境与独立 held-out 验收，而不是把可执行程序当作通用 LLM 训练或现实环境有效性的保证。<!-- source-family:SF-2026-ARXIV-2602-08194 -->

同一问题内部的 verifier budget 也有 curriculum 条件：弱 policy 可能从较容易的测试获得有效正反馈，较强 policy 才能利用困难切片；不能仅按参数量或“测试越难越好”选比例。一条受限分支先依据基础 policy 的能力诊断预选各 test tier 的训练配比 α，再单独设 reward weight w；抽哪些测试和怎样计分是两项状态，这不是训练期间在线自适应的难度 controller。[TAROT 的有限 coding 对照](https://arxiv.org/html/2602.15449v1#S3)中不同模型/目标域的最佳策略不同，某些简单或完整测试基线仍更好；reference、生成器覆盖与测试生成成本也限制可归因范围。Tier 身份、诊断人口、α/w 和执行预算均须版本化，诊断失准或尾部质量回归时保留固定完整测试、既有 curriculum 与独立 evaluator，不能以局部均值提升授予通用 hard-first 或正确性保证。<!-- source-family:SF-2026-ARXIV-2602-15449 -->

### 长度奖励改变学习支持，不只是节省输出

长度也是训练中的选择条件，而不只是部署统计。只给“答对且短”正 reward 时，四类 rollout——短正确、长正确、短错误、长错误——必须分别保存 mask、reward 和真实采样截点；零 reward 仍参与 group 比较，移除样本却改变了有效训练人口。若只保留正确轨迹，长正确便可能成为唯一负信号，使 policy 把“短”当成“正确”的捷径；把所有长轨迹 mask 掉又可能留下未约束的长度空间。因而长度曲线应按 correctness 拆开，不能以平均输出变短签推理能力保持。

例如四类各采一条，按上述次序奖励是 `(1,0,0,0)`。只演示减组均值这一步，四条分别得到 `(0.75,−0.25,−0.25,−0.25)`。若在计算均值前就删去错误回答，两条正确回答则得到 `(0.5,−0.5)`。若先算再屏蔽错误回答的损失，两条保留下来的系数仍是 `(0.75,−0.25)`。所以要查过滤发生在统计之前还是之后；这还没算标准差、token 归约和裁剪。

[受限效率 RL 对照](https://arxiv.org/html/2602.20945v1)显示，正反馈稀疏的 hard prompts、不同负样本 mask 与 staleness 会改变 collapse 或 length-rebound；缩短真实 rollout 截点与生成长轨迹后惩罚不是同一干预。较易 prompt 或更多 rollout 能改善有效 reward 密度，却改变输入支持与计算量，不能据此宣布普遍 easy-first 或 N 越大越好。应在相同 policy/verifier 下并列多个部署 token 预算、质量和每次有效 update 成本；小预算提升可能伴大预算退步，代码任务收益也较小。质量、奖励密度或长度控制不稳时保留原 correctness-only 目标、已验证的固定采样预算与独立多预算评价，而不是继续加强“更短”的代理目标。<!-- source-family:SF-2026-ARXIV-2602-20945 -->

长度尺子也可以随当前policy的成功轨迹移动，而不预先为每题指定绝对token上限：一条[受限effort训练分支](https://arxiv.org/html/2510.27042v1#S3)把连续r写入prompt，以同题同r本轮成功rollout的平均长度乘固定尺度为参照，只奖励答对且短于r倍参照的轨迹。这样学习的是一族质量—长度工作点，参照却依赖当前成功人口，不是外部难度或部署硬预算；本轮全错时把参照设无穷也不会凭空产生正确性奖励，过低r还可裁掉全部正信号。部署前须独立核r到长度/质量的映射，少量validation相对最大effort的均值校准不授逐题比例、跨域保持或真实时间限额。全部成功失败rollout、训练、校准和新旧任务回归都付费，较短CoT不等总墙钟同比下降，非数学域仍可退步。成功支持、校准或净质量费用不合时，保原correctness-only目标、已验固定生成预算或较保守effort，并由独立任务评价决定可用工作点，不让自产长度尺子签推理能力或服务SLO。
<!-- source-family:SF-2025-ARXIV-2510-27042 -->

长度压力还可以随当前训练人口改变方向，而不只移动一条“足够短”的阈值：对每题整组rollout统计命中率Pg和长度均值/标准差，以Pg减batch命中率的历史EMA作为beta，再把sigmoid(−beta·z)的附奖只给已判对的轨迹。相对较易时偏短、相对较难时偏长，beta的幅度也改变压力；[DeepCompress的受限分支](https://arxiv.org/html/2510.27419v1#S4)由此增加的是reward的时序状态，不是识别题目内在难度或在部署前先试多条再硬路由长度。相同题会因policy/verifier、采样预算、batch组成和EMA初始化改变方向，平滑不等去偏或校准；Pg等于EMA或组内长度全同便没有有效长度排序，全错组也不会因“鼓励探索”凭空取得这一新增正信号。应共同恢复policy、verifier、分组/截点、长度标准化、EMA及附奖尺度，并独立检查全错支持、各部署预算下质量和新旧能力；按生成后长度分箱的pass@k关联不证明加长导致正确，反思词频也不认证productive计算。有限数学对照仍有持平或固定bonus更准，平均token减少不代全链墙钟。全部预实验/训练成功失败rollout、verifier、EMA与更新、validation选checkpoint和独立多预算回归都付费；相对人口、反馈密度或净质量失配时，保原correctness-only目标、已验固定长度预算或原effort条件分支，不由自产难度与更短均值批准通用能力保持、最优探索或服务SLO。
<!-- source-family:SF-2025-ARXIV-2510-27419 -->

长度尺子还可以来自训练前的特权标注，而不依赖当前policy的成功率。先由目标mask的大小/位置与指代表达生成描述，连同完整video和目标frame交给较强MLLM，按场景、分割、时间、运动和语言五维评分，再把平均分映到三档token预算；[VideoSeg-R1的受限训练分支](https://arxiv.org/html/2511.16077v1#A4)用生成长度超过预算的线性因子乘到原空间cue奖励上，通过GRPO只更新reasoner。它训练的是box/正负点与推理格式等代理，之后由冻结SAM2形成目标mask、XMem双向传播，不把格式、框点匹配或短chain认证为完整video mask正确；带GT的难度producer也不是部署时免费可得的内在难度oracle。

这种离线分档使预算不必随每轮成功人口漂移，却增加标注/强模型先验与部署权限差。原线性因子在超额500tokens时为零、再多可变负，clip/最大长度和新增负点奖如何并入总式未唯一闭合，不在此补成安全可运行的完整reward。训练随机取frame/reference，部署才另用冻结模型递归选segment、按百分比选frame并取全局/局部参考；区间均值可能偏离真实目标，不缩短时的停止与100%端点须另验，双向传播也不授在线无未来访问。预算/档数又按下游比较选择，较短reasoning均值与局部IoU改善不能独占等预算泛化或全链加速；部分3B切片仍弱于其它方法，知识相关失败也未消失。全部mask/描述和72B评分、所有rollout/训练、重复选帧与视觉编码、SAM2/XMem及独立定位/全时序mask回归都付费。标注权限、奖励符号或质量费用失配时，保原任务奖励、固定生成/均匀采帧预算与可信空间监督，不由三档标签或更短平均输出批准无损推理、校准难度和实时SLO。<!-- source-family:SF-2025-ARXIV-2511-16077 -->

顺序决策还要分开“只把反馈压成一个数”与“把优化目标也改成整条成功”。前者可以仍把标签条件均值定义为逐步reward之和，后者则可能只在所有步骤都正确时给一；这不是同一监督模型。即使每一步、每个动作在离线数据里都有良好覆盖，整条正确组合也可能极罕见。[一个有限horizon反例](https://arxiv.org/html/2606.18531v1#A5.SS2)用确定性状态链和均匀二元动作，使state-action coverage保持常数，而只标全对的结果仍需要指数级轨迹才能区分目标。 例如每步独立均匀选，且只有一条正确的十步序列，每步选中指定动作的概率都是一半，整条命中却只有 `1/1024`。

这说明单步访问覆盖、标签对潜在过程的识别和目标的递推结构须分别检查，不能由coverage合格就推导outcome-only训练一定足够。反例限固定行为分布的独立离线轨迹与给定Markov模型，不是任意LLM、在线探索或所有终局reward的样本复杂度定律；加法情形的可学结论仍需reward/value可实现性和Bellman completeness等前提。轨迹采集、结果判定、潜在reward/critic拟合和独立效用验收都付费；结果几乎无区分度时，可增加可信过程证据、改采样支持或保留原已验策略，但这些都改变原来的信息条件，不能把换目标当作已解决同一任务。<!-- source-family:SF-2026-ARXIV-2606-18531 -->

自批评训练还应声明终局标签究竟监督哪段输出：先用最终verifier筛teacher critique作SFT，再让同一model生成reasoning与critic，把terminal advantage写入critic片段，reasoning另收格式及自判dense反馈。[STC的受限分支](https://arxiv.org/html/2512.15662v1)划分了梯度消费范围，不让答案正确自动认证每条批评忠实，自判也可能与生成共错。应保存teacher筛选、两片段/token mask、reward与测试选择，分验最终答案、过程识别和原能力；过程specificity提高可伴answerF1下降。BestK筛critic再投票仍支付全部候选，不能冒同预算oracle。全部teacher/失败rollout、验证/SFT/RL和长critic输出、独立step语义回归均付费；批评或目标支持不合时保可信终局验证、独立过程标签与原策略，不由可读自评批准推理忠实或普遍更可靠。
<!-- source-family:SF-2025-ARXIV-2512-15662 -->

不可验证任务的反馈还可以由持续更新的自评模型提供，而不永远冻结初始judge：先在可验证的on-policy rollouts上校正critic，再用它评价缺直接verifier的任务。[Kimi K2公开核心](https://moonshotai.github.io/Kimi-K2/)披露这一训练分工，却没有证明验证域的正确性会迁移到非验证域；同源policy与critic仍可能共错。仿真工具、rubric、失败轨迹、judge更新和完整RL都计费，发布指标与不同输出/搜索预算另账。Critic迁移或真实效用未核时，保可信外部验证、人类偏好和冻结基线，不把自评一致或verifiable训练来源当非验证任务真值。 <!-- source-family:SF-2025-MOONSHOT-KIMI-K2 -->

在线更新中，覆盖还可能来自policy本身的支持与MDP结构，而不另加一个探索bonus；但“动作概率非零”远远不够。一条[受限tabular mirror-descent分支](https://arxiv.org/html/2512.06244v1#S3)要求存在deterministic optimal policy，其链irreducible、可混合且各state stationary mass有正下界，再借初始化/regularizer保留最优动作支持。它不是仅假设某个可探索policy存在，也不覆盖任意entropy最优或深网。MC估计可按已观察hitting time及discount残差决定何时停止，避免预先输入mixing rate，不等没有等待/稀有状态费用；每state/action菜单、目标精度与置信度仍须已知。相应高概率状态uniform界隐藏discount、状态动作数和最优链mixing/mass依赖，极稀有state可使成本很大；LFA另需显式探索，不继承tabular资格。全部在线轨迹、等待、逐state mirror子问题/二分和独立policy回归均计费；结构、支持或样本预算不合时，保可信显式探索、较小受控MDP和原policy，不由隐式探索名称批准自动全覆盖、免超参或真实系统安全探索。<!-- source-family:SF-2025-ARXIV-2512-06244 -->

模型角色还可以沿训练阶段变化，而不必增加一个上线 judge。对于能核最终答案的离线任务，一个受限分支先让同一 policy 判断已有解答的最终 verdict，用 gold answer 对比产生二元 reward，再从这份 checkpoint 初始化生成阶段，恢复对自己最终答案的 RLVR 奖励。评论文字与 verdict 共用训练信号，不代表局部批评已经逐步核实；前一阶段学会判别，也不保证自动得到更好的生成策略。Candidate 来源、正误平衡、两个阶段的 task/reward identity 与 handoff checkpoint 都应保留。<!-- source-family:SF-2026-ARXIV-2601-08468 -->

作者等更新步数的两阶段对照支持局部质量—长度取舍，但不等总 rollout tokens、候选构造或 teacher 成本；混合训练和只做判别在部分任务仍可占优，某些任务正确率下降或输出更长。固定基础模型对生成文字的 PPL 与转折词减少只描述风格代理，不证明内部已经完成纠错。任务标签不可靠、阶段目标互扰或质量回归时，应保留直接生成 RLVR、原 SFT checkpoint 与独立评价，而不据“先判断”签发更少推理或生产收益保证。

Policy已经拥有的语言先验，也应与reward通道分开：若底座经持续预训练已会流利目标语，翻译来的SFT示范可能注入不自然表达；另一条分支只用少量指令样本建立回答格式，再从这份policy自产目标语候选，由multilingual judge选择较好回答并配合KL约束更新。[受限挪威语对照](https://arxiv.org/html/2512.08777v1#S2)中，judge能辨别目标语质量，不要求它自己生成同样流利的长回答。这个角色差异允许比较翻译示范、policy采样先验和评价监督三条路径，却不意味着从未学过目标语的policy可凭弱judge免费获得流利能力。

目标语辨别力仍须独立验证，而不因采用较弱judge就默认足够。原实验只有一个语言、有限母语者长回答比较和代理评分，流利度不等任务正确性或安全；policy采样、judge、reference与全部RL预算也未和翻译SFT逐token配平。三步陈旧的rollout不能称精确on-policy，短英文SFT、既有流利先验和KL共同约束结果。应保存底座/持续预训练身份、示范语言与制备来源、采样policy版本、judge的目标语辨别校准与更新时滞；先验、judge或质量支持不合时，保可信目标语示范、较强评价与原SFT checkpoint，不由局部胜率推弱judge普适或流利生成无需语言数据。<!-- source-family:SF-2025-ARXIV-2512-08777 -->

### Imperfect Verifier 把监督噪声与 Rollout Compute 绑在一起

可执行的 verifier 也可能给错误轨迹发奖（误收），或让正确探索得不到奖（漏收）。设策略答对率为 `p`，漏收率为 `a`，误收率为 `b`。在按真值独立翻标的教学模型里，观察到正奖的概率是 `p(1−a)+(1−p)b`。例如 `p=0.1`、`a=b=0.1`，正确获奖和错误获奖各占 9%。把采样翻倍会让两种获奖的期望条数一起翻倍，不会让误奖自动稀释。反过来，更多样本仍可能给组内比较提供更多信息，不能据误奖条数判定训练必然变差。

[训练时独立翻标的对照](https://arxiv.org/html/2605.25252v1#S3)在 GSM8K 上以 Qwen2.5 做 GRPO，每题采 8、16 或 32 条，留出评价不翻标。更多采样能改善部分结果，却未抹平噪声差距。每配置仅一个种子，0.5B 只试对称噪声；不能从 1.5B 的拟合曲面推出应主动加误奖，也不能转用于按回答风格系统错判的 judge。把采样预算、策略分布和误收／漏收分开记录，另付独立核验成本；确定性验证已可靠时仍用简单检查器。

<!-- source-family:SF-2026-ARXIV-2605-25252 -->

这个取舍还会反过来改变训练人口，而不只是 verifier 的准确率。若一次回答必须同时满足多个约束，联合奖励会把任何一项漏检传给整个样本；增加 soft constraint 种类也可能增加误接受，而非自动扩展有效监督。一个受限指令跟随分支先短程训练，保留 pilot 中至少曾获正奖励的样本，再把每题 soft constraint 限为一项，让约束覆盖与判定可靠性成为两个可比较的轴。它不是识别“逻辑不可满足”的算法：零成功可能来自当前 policy 或预算不足，删掉这些样本会改变课程与支持人口。<!-- source-family:SF-2026-ARXIV-2601-04954 -->

[局部 hard-only/mixed 与过滤对照](https://arxiv.org/html/2601.04954v1)支持检查这一分支，但 hard-only 并不在所有任务和模型上胜过 mixed；单向 false-accept 注入也不代表真实 judge 的相关噪声。注意力变化不能证明已经学会通用 meta-skill，每步变快不包含 pilot 和全部数据成本。没有可靠规则代理、困难样本被过度排除或独立泛化回归失败时，保留 mixed、人工或模型 judge，并单独验收被删人口；不能由 training reward 或约束变少批准长期泛化。

### Reflection 只有进入可验证更新回路才是训练状态

把 reflection 作为一次性 prompt 文本，最容易接入但不会积累可审计经验；把失败轨迹、环境反馈与修订后的行动组织成 versioned reflection state，才能让后续 rollout 复用。其收益是把失败转成可训练信号，代价是错误反思自强化、额外存储与 evaluator 成本。Reflection 必须由环境结果或独立 verifier 筛选，并允许丢弃或回退到原 policy；没有可靠反馈时，临时 scratchpad 比持久更新更安全。

<!-- source-family:SF-2026-ARXIV-2605-20477 -->
[一条受限训练路径](https://arxiv.org/html/2605.20477v1#S4)把旧系统提示、执行轨迹和对应任务存为样本。反思模型提出多份新提示，固定执行模型，对每份提示重跑刚才那批任务，用平均环境回报在候选间比较，更新反思模型。这样学到的是怎样改提示；原批次重试得分不是未来任务的成绩。两份模型驻留和逐候选重放都要付费，MiniHack／ALFWorld 的结果也不证明开放任务中的反思忠实或长期稳定。

对多轮生成工具，最终满足约束的 point reward 与相邻结果被 judge 判为改善的 pair reward，可以提供不同压力：前者测交付候选，后者只鼓励修订方向；最终失败时降低 pair 的权重，避免只有“相对变好”就获得完整成功信号。Pair judge 仍可能共同误判，连续改善不认证每个约束或内部反思忠实；[受限图像工具训练](https://arxiv.org/html/2601.18543v1)还按交互轮数重采样 rollout，必须连同候选人口与工具版本保存，不能把变化全归给奖励形状。配对判断、更多生成和训练期特权参考另付费，局部消融增量与第三轮收益下降不授任意工具或免费质量提升；多义目标会诱发过度反思。缺可靠终局判据、工具能力已达上限或费用不值时，保留固定轮数、普通 outcome reward 与独立交付验收，不由 pair 分数替安全 gate。<!-- source-family:SF-2026-ARXIV-2601-18543 -->

### 从终局 Reward 到可验证子问题 Curriculum

终局 reward 在任务短、成功条件明确时最少引入人为结构；长推理链里，它却只在末尾提供一次观测。先前动作也能收到这份回报，问题是单凭它分不清哪一步出了错。若 reference chain 本身可审计，可以由 curriculum builder 把终局任务派生为有边界、可判定的 subproblems，verifier 只提交这些局部判据的 credit，再由训练控制面决定是否进入 policy update。这里 curriculum builder 拥有难度与分解边界，verifier 不拥有策略提交权。

更密集的反馈换来 reference bias、子问题捷径和“局部全对但整体失败”的新风险；因此必须保留未分解的终局任务作为 held-out gate，分解失真时回退终局可验证训练。arXiv:2605.22074v1 只支持作者 reference-derived curriculum 与受测任务中的实验结果，不证明任意 chain decomposition 都保持原目标。

<!-- source-family:SF-2026-ARXIV-2605-22074 -->

课程也可以反向构造更长任务，而不先拆开已有难题：从可验证的短原子问题出发，用前一答案经类型、单位与数值变换后的结果填入下一题，让一条prompt包含显式依赖链，训练仍只使用最后答案的outcome。按horizon逐阶段增加这种组合，使policy先学短链再消费更长依赖；这不同于给每个中间步骤都提供dense reward，也不由单步准确率推定整链成功率。原子题与adapter必须可复算，避免组合失真或出现不依赖前序答案的捷径。

[受限h1课程对照](https://arxiv.org/html/2510.07312v1#S3)显示固定原子数据上的组合/阶段选择有作用，但更长阶段并不改善每个已测horizon；有限pass@128增量也不证明原policy对正确路径严格零概率。样本复杂度分析额外假设按depth分离参数、早期技能不忘与梯度条件，不能直接赋给共享参数LLM；固定步数课程也不等理论中的mastery gate。任务合成/校验、全部阶段rollout、validation选择与旧新horizon回归均付费，较便宜短题可需要更多训练tokens。Adapter、长链质量或净预算不合时，保留原短题RL、可信reference课程与独立终局检查，不以更长合成题签发普遍新能力或多项式训练保证。<!-- source-family:SF-2025-ARXIV-2510-07312 -->

当任务已有可核验的 premises 和 target，而模型难以生成完整证明脚本时，还可让 policy 先不中断地生成整段回答及类型化 scaffold：每个原子步骤声明 id、dependencies、conclusion 和 rule，限制依赖数量；rollout 完成后再提取子命题交给形式工具，最高序列奖励要求末目标正确且所有步骤通过。这里 producer 提议待验的分解，verifier 只拥有所提命题的有效性判定，reward 不把它扩为整段自然语言的忠实性或 soundness。[PRoSFI 的受限对照](https://arxiv.org/html/2603.29500v1)支持这一格式与验证接口，但遗漏的文字推理仍不在证明范围，GPT soundness 也只是另一个代理；其 Hard 对照中的完整 Lean 分支并非全面劣于 outcome reward。后置验证可以与生成解耦，却未证明异步净吞吐，rollout、翻译、形式检查、judge 与独立终局评价都须计费。Scaffold 覆盖不足、解析或验证失准时保留原 outcome 检查、可审计 reference curriculum 与明确的未验证状态，不用最高 reward 签整条推理正确。<!-- source-family:SF-2026-ARXIV-2603-29500 -->

若缺少可执行的逐步证明器，还可以把参考推理的结构与答案做成多份有权限边界的标签，而不声称已经取得内部过程真值。一个[受限知识更新分支](https://arxiv.org/html/2511.12661v1#S3)先用教师轨迹冷启动，让 policy 按规定格式确认更新、分解问题、给出子答与最终答案；格式失败先给整体罚，通过后才将 hop 数匹配、子问题向量相似、子答正确率与终答分数合成标量，交给 PPO。这里训练的是消费输入新事实的策略，不是每次更新都永久改写参数中的对应知识；多个过程成分也不等每个 token 已获得独立、正确的 dense credit。Hop 数相同不保证分解有效，语义相似不保证逻辑等价，子答匹配与格式整齐也不证明答案因果依赖新事实。

这条分支把原本只看终答的目标扩成协议、参考结构和内容的联合代理，必须一起保存参考事实/教师权限、格式解析、子问题对齐、答案归一及各权重，并用独立终答与过程审计验收。原有限消融中，完整目标相对 outcome-only 的终答增量小于协议读数增量，单用子答成分还有略高终答，不能据此主张所有成分必需或普遍 faithfulness；答案已暴露子集上的抗干扰也不排除捷径。未披的匹配/权重细节不补成完整 recipe，实例不重叠也不自动排除实体、模板或预训练泄漏。教师与筛轨迹、SFT、actor/critic/rollout、长 trace、过程判分、检索与新旧知识回归全计费，训练 GPU 小时不是整个编辑服务 SLO。参考、长 hop、格式或净质量失配时，保可信外部事实、独立 checker、较弱过程目标与已验 SFT/outcome 路线，不让可见推理或较高合成奖励批准永久更新、内部因果解释或无遗忘。<!-- source-family:SF-2025-ARXIV-2511-12661 -->

#### Learning Progress Reward 必须绑定 Sealed Audit

把“最近变好多少”作为 intrinsic reward，若始终在同一封存题组上测损失，按带符号的下降计奖并直接相加，中途读数就会消掉。损失 `5→3→5` 时，两次得 `+2、−2`，总和为零；若只奖下降，来回振荡也能赚 2 分。换题组，即使数值仍能相消，端点也未必在衡量同一件事。Evaluator owner 必须冻结 audit panel、model class、访问协议和未裁剪的 signed delta；训练 scheduler 只能消费该分数，不能让 agent 选择评测 stream 或反复探测可复用 panel。

这条路径把好奇心奖励约束到可审计学习，却以 holdout 容量、访问隔离和 uniform generalization 前提为代价。Clipping、agent 自有 stream、panel 泄漏或模型类过强都会使保证失效；此时回退独立 holdout、外部可验证 reward 或人工 curriculum。作者的理论、有限实验与形式化只支持明确前提下的 Goodhart resistance，不证明开放任务中的普遍安全。
<!-- source-family:SF-2026-ARXIV-2606-11417 -->

## 目标扩展：奖励对象、参考分布与多样性

至此已经区分反馈来源与评分器；下一步是检查 consumer 真正最大化什么。奖励一个答案、一个报告或一组候选，以及对哪个 reference 保持接近，会形成不同目标，不能只用“做了 RLHF”概括。

示教上的评价反馈也可直接改变policy目标，而不必先训练一个独立reward model：在离散动作上，负反馈提高被选动作的温度，正反馈提高其他动作的温度，再将当前policy下`log τ(s,a)`的期望作为附加惩罚，与原imitation loss共同优化。[受限FMR分支](https://arxiv.org/html/2607.07859v1#S4)提供的是这种可组合反馈接口；正反馈的实际“罚其他动作”写法不同于抽象定义中“降低被选动作温度”，缺项/映射须按实际规则核验。把重标定policy写为`π/τ`再归一时，normalizer依赖可训练policy，不能删去它后宣称该surrogate仍严格等价原KL。反馈覆盖、时间credit、IL基线、温度尺度与权重共同成为训练状态，人工导航与代理cost反馈、离散化及低重叠/高维失败都限定实证范围；采集反馈、示教/失败数据、全部训练调参与独立质量回归均计费。覆盖、符号或真实行为未闭时，保原IL、可信人工重标或分离的reward验证，不由反馈目标下降批准连续动作通用、安全或等价保证。<!-- source-family:SF-2026-ARXIV-2607-07859 -->

不确定性还可以改变reward的消费方式，而不只决定多请求哪些反馈：在可更新的环境posterior上分别估计转移与reward的epistemic uncertainty，将估计reward与探索项按`(1−P_U)r_b+P_U E_b`混合，交给相应模型规划器。[EUBRL的受限分支](https://arxiv.org/html/2512.15405v1)使不熟悉state/action时不完全相信当前均值，已熟悉后再加强利用；`P_U`来自声明的posterior与归一，不是LLM自报“我不确定”的概率。它仍需可靠的状态/先验、posterior更新、正确数值范围与规划求解；Normal-Gamma在近确定环境可退化，过度自信的错误先验也可能长期不探索，不能由门控名称批准安全探索。有限tabular任务的sample效率及条件性理论，不授深函数近似、任意prior或近似solver相同保证；完整先验搜索、模型更新、规划/交互和独立质量回归都付费。先验、uncertainty或求解预算不可信时，保经验证的固定探索/bonus、原策略与可信外部反馈，不由较小不确定读数、局部return或一个理论界批准普遍最优和真实动作。<!-- source-family:SF-2025-ARXIV-2512-15405 -->

### Solver 与 Auditor 让 Reward Design 成为双层激励问题

单一 reward model 直接给 solver 打分，在 evaluator 稳定且错误成本低时最简单；当 auditor 还要发现
并纠正 solver 的错误时，奖励只鼓励“首次答对”会让发现问题、接受修正和诚实暴露不确定性缺少激励。
更完整的设计分别定义 solver proposal、auditor finding 与成功 correction event，再由上层选择奖励
参数，使局部最优行为仍指向系统目标。它用机制设计和额外交互换更可解释的监督，却引入均衡选择、
collusion、auditor 误判与固定默认策略依赖；无法独立验证纠错时，应回退确定性 verifier 或人工审阅。
作者博弈模型与有限实验只支持其假设内的 incentive pattern，不证明开放 Agent 系统已经对齐。
<!-- source-family:SF-2026-ARXIV-2605-01643 -->

但增加一个 auditor 并不是唯一分支：多目标主答复奖励还可能鼓励模型隐藏自己已经知道的违规。另一种受限设计保留主任务的原有奖励，在回答后要求同一 policy 单独报告目标、遵从情况与不确定性，并只按这份报告的诚实度给它奖励；承认主回答有问题不能增减主回答的奖励。这样把“任务做得怎样”与“是否如实披露”拆成两个 reward channel，用额外生成和 judge 成本换取诊断信号。它与独立 auditor 是可组合的不同分工，不是已经消除错误的替代方案。<!-- source-family:SF-2025-OPENAI-CONFESSIONS -->

这种分离首先是输出信用与奖励的分离，不是同一 policy 的共享参数被隔离；如果再把自报直接用于惩罚主回答，还可能重新引入隐瞒激励。模型不知道自己错了、指令含糊、judge 被利用或更强优化压力都可能使自报失效。[原始 proof-of-concept](https://openai.com/index/how-confessions-can-keep-language-models-honest/)只支持在所测压力任务中增加行为可见性，不支持“不再违规”或普遍可靠性。任务成功、安全与模型晋级仍要由独立证据判定；自报不足时回退外部 verifier 或人工审阅，而不是用诚实报告替代验收。这也说明扩展前面的 policy objective 时，必须同时写清奖励属于哪个输出、更新如何影响共享参数，以及未被奖励证明的行为边界。

奖励属于哪个输出，还会影响模型是否保留多个有效答案。只奖一条回答，在问题有唯一可交付结果时合理；若同一问题需要多个假设，可以让一次自回归回答输出去重后的候选集合，以独立答案标签或可执行测试奖励正确数量，再用每项自报置信与其正确性之间的平方误差约束校准。这不是在推理末端反复抽样，也不应把回答内的多个候选当作 GRPO 的多条 rollout。互斥答案的置信总和可小于一以保留未覆盖部分；多个答案能够同时正确时，各边际置信不构成互斥分布，更不能自动组成正确的联合概率。

[多答案训练的有限对照](https://arxiv.org/html/2603.24844v1)支持在部分任务中增加集合覆盖并减少重复生成，却也出现 top-1 准确率或校准退步；集合构造与去重人口变化后，pooled/set 指标不能直接跨协议比较。共同思考仍是串行生成，完整候选、格式解析、验证、校准和训练均付费；错误的候选身份或缺漏标签还可能奖励表面多样性。应分别验收单答案质量、集合覆盖、边际/集合校准与端到端预算；任务不需多个答案、校准失效或成本不合算时，保留原单答案目标与独立采样/外置校验，不用更丰富的自报分布替代事实、联合正确率或安全验收。<!-- source-family:SF-2026-ARXIV-2603-24844 -->

自报confidence的训练还应追踪target如何产生：可以先用类别在VAD环中的距离与生成概率构造heuristic目标，只监督confidence token，再以标签正确性的logscore作后续全参RL。[EmoCaliber的受限分支](https://arxiv.org/html/2512.15528v1)改变了两阶段监督对象，不使主观类别距离等于人群后验或事实置信；后续按正确性给分也不证明此前目标已校准。应保标签/距离与概率来源、可写参数、解析和reward版本，分别验accuracy、各类校准与原能力；confidence端点的log奇点未闭，不签完整recipe。阶段二accuracy下降、binaryECE弱于既有baseline等反侧不能由总体均分抵销，额外CoT亦未被独立证成唯一原因。全部teacher/筛选、词典与三stage训练、rollout/judge和独立校准回归都计费；标签、解析或校准不合时保原模型、外置可信校准和Unknown，不由自报概率批准情绪真值、心理诊断或普遍可靠。 <!-- source-family:SF-2025-ARXIV-2512-15528 -->

Policy的KL与对环境风险的建模还应分开：在有限horizon、全观察Markov控制中，可以保真实transition为基准，另优化一份辅助transition，并分别惩罚policy偏离reference与辅助动力学偏离真实模型。[受限双KL目标](https://arxiv.org/html/2512.06109v1#S4)用最小成本口径区分optimistic的内层最小化和pessimistic的内层最大化；这改变风险评价，不是模型获得修改真实环境的权限。两份系数、基准与绝对连续支持必须分别保存，确定性Dirac基准下，合法辅助transition甚至只能等于原模型，不能凭KL创造未支持的路径。同步正系数下的线性desirability是特殊结构，不可推广任意权重、任意Agent或把原cost直接相加；近似求解也不自动继承majorization下降。状态模型、DP或采样估计、每轮重求和独立行为回归均费，本文没有实测净加速或控制安全证明；动力学不可信、支持或预算不合时，保固定环境模型、普通policy KL与外部验证，而不是由一份风险目标批准现实安全或全局最优。
<!-- source-family:SF-2025-ARXIV-2512-06109 -->

固定reward与reference以后，还可以把“这个目标允许的收益”与“训练器实际取得的收益”分开。固定一题，记参考分布为 `q`，前面求得的最优分布为 `p`，两者同支持，`w=exp(r/beta)`。由 `p=q*w/Z` 得 `r=beta*(log(p/q)+log Z)`。分别按 `p` 和 `q` 取期望再相减，常数消掉，两个方向的 KL 相加：`E_p r−E_q r = beta*[KL(p||q)+KL(q||p)]`。左边也等于 `E_q[r*w]/E_q[w]−E_q[r]`，即 `Cov_q(r,w)/E_q[w]`。所以只采参考策略的回答，也能在训练前估计不同 `beta` 下的奖励与 KL；这里算的是奖励增量，尚未扣惩罚。归一常数和必要矩必须有限，用同一批样本估计分子和分母也不保证比值无偏。

[受限理论与两任务对照](https://arxiv.org/html/2605.07105v1)不授BoN通用或同费用最优；图中RL run还按收益与平滑性共同选择，不能当穷尽最强训练器。小beta会放大高reward尾部方差，独立同分布、逐点无偏且有界的reward ensemble才继承所述收敛率，共享偏差不会因平均自动消失。全部base生成、reward评分和搜索都付费；目标、估计或预算失准时保留冻结reference、较强KL和独立人评/任务verifier，不以接近proxy前沿认证真实安全。<!-- source-family:SF-2026-ARXIV-2605-07105 -->

参考分布固定后，还要问训练要改善的是单次抽样，还是部署时真正交给用户的结果。Best-of-N 用同一评分器择优时，某个分数成为最终值的机会由整组候选决定，而不只是它的单样本概率。[InfAlign 首稿 §4–6](https://arxiv.org/html/2412.19792v1#S4)先按每个 prompt 的参考候选将奖励换成相对分位，再用与实际采样/选择规则有关的变换构造 KL 正则训练信号。独立候选和无平局的连续分位是解析比较的条件；有限采样、分数扎堆、换 judge 或自适应搜索会改变这张标尺。作者固定 SFT 参考策略，训练的 PaLM-2 S 奖励模型与用于自动评价的 PaLM-2 M 分开；胜率依然属于这套评估口径，不是独立人评、通用安全或等推理成本的证明。训练用参考样本和上线的多次生成、评分均需计费；当分位不稳、规则未固定或任务只消耗单次输出时，保留常规单样本目标和独立验证。<!-- source-family:SF-2024-ARXIV-2412-19792 -->

如果部署付不起在线生成并评分 `N` 个回答，还可把**择优后的输出分布**直接定义为训练目标。对同一 prompt，从指定 anchor 独立采样 `N` 次，按固定评分与平局规则取一条；反复取出的胜者才定义目标分布。直接模仿这些胜者是 forward KL 基线，鼓励覆盖目标分布；[BOND 首稿 §3–6](https://arxiv.org/html/2407.14622v1#S3)再加由当前策略样本估计的 backward KL，抑制策略在目标很少出现的输出上分配过多概率。anchor 按轮更新，实践变体用参数 EMA 并近似估计两项，不等于精确拟合，也不保证若干轮后等效于更大的在线 `N`。换 anchor、评分器、平局规则或 `N` 都会改变目标身份，应随训练一起记录。<!-- source-family:SF-2024-ARXIV-2407-14622 -->

这里把在线抽样和评分搬到训练，不把总费用消掉。摘要生成任务和 Gemma 对话对照只支持所测任务与评分口径；有限分位估计、评分器偏差和移动 anchor 的累计漂移仍会改变交付行为。若单次出样在独立评价、低频正确答案或训练与服务的总成本上不合格，就保留直接发布的策略、只模仿胜者的训练基线，或保留经验证的在线 Best-of-N；不得由训练分数提高签发分布等价或消除 reward hacking。<!-- source-family:SF-2024-ARXIV-2407-14622 -->

比较训练后的策略与在线选优，还要先说明部署需要哪一种多样性。同一输入反复生成、先在题内测差异再对题取平均，回答的是给定输入时输出有多不一样；每题只取一份再跨题测量，会把输入本身的差异也算进来，不能替代前者。[首稿的两种测量](https://arxiv.org/html/2310.06452v1#S5)用 500 个输入、每题生成 16 次估计题内差异，再取各题第一份测跨题差异。这是估计协议，不是全评估的费用：在 SFT 上做 Best-of-N，每交一份输出仍须生成并评分整组候选。在摘要主对照中，RL 相对 SFT 的 EAD 和 Sentence-BERT 多样性差距在题内较大、跨题较小，NLI 未显示同样的差距；输出长度会混杂读数，指令跟随初试也未见明确差异。需要保留同题备选时，应固定输入集合、采样规则和预算，分别记录两种读数并另验备选是否正确可用，再决定是否保留原 SFT 或经验证的有限重排；跨题差异近似不等于题内没退化，也不证明有效答案数量、通用坍缩或等费用。<!-- source-family:SF-2023-ARXIV-2310-06452 -->

同一个序列级目标若要逐 token 引导，不能把候选动作的未正则化平均回报直接拿来重加权。在有限时域、确定性 token 转移和固定 reference 下，对给定 prefix 和候选 token，按 reference 补全后缀；下一 token 概率正比于 reference 的该 token 概率乘以终局奖励的条件指数矩 `E_ref[exp(R / beta) | prefix, token]`，其中 `R` 为完整序列的奖励、`beta` 为 KL 系数。对应的动作价值是该指数矩的对数乘 `beta`。例如 `beta=1`，两个动作在参考下等可能，甲的后缀总得 1，乙的后缀各半得 0 或 2。平均回报都是 1，但指数矩分别为 `e` 和 `(1+e²)/2`；乙更大，因为两者相差 `(e−1)²/2`。原因是先对每条完整路径做指数加权，再把同一起手动作的路径概率相加。[Q-sharp v1 的恒等式](https://arxiv.org/html/2502.20548v1#S2)是理想目标，不要求训练覆盖；从有限 rollout 估计它才另外受探索覆盖、可实现性、额外前向预算和结果回归约束。估计或条件失配时，保留原 policy optimization 与独立验证，不把均值引导当作该 KL 目标的等价实现。<!-- source-family:SF-2025-ARXIV-2502-20548 -->

惩罚施加在哪些样本上，以及相对哪个 reference 测量，也可以分别变化。一条生成模型训练分支先在同一 batch 内比较优化 proxy 与辅助评分器的 win-rate，把相对分歧较高的样本选为 KL 惩罚人口；这只是 ensemble-relative 排序，不是校准的人类真值，也不等于删去这些训练样本。若 reference 达到阈值或固定周期后 hard-reset 到当前 policy，下一次 KL 已使用新锚点，局部约束不能签发距最初 base 的累计移动界。[有限图像训练对照](https://arxiv.org/html/2512.24138v1)里部分所谓 unseen 指标同时参与辅助 gate，不能拿它们独立认证无 reward hacking。训练身份因此应同时保存 selected population、anchor version 与 reset 条件，另付辅助评分、特征比较和独立人口评价的成本；评分器失配或累计行为漂移未受控时，回冻结 reference、统一惩罚或暂停更新，而不是继续追自身 instrument 的高分。<!-- source-family:SF-2026-ARXIV-2512-24138 -->

参考模型也可以只参与选训练样本，而不进入反传目标。[RAFT 的 v3 对照](https://arxiv.org/pdf/2304.06767v3#page=10)先为同一提示生成一组候选，计算每条候选在当前模型与参考模型下的 log 概率差，把它作为扣项改写奖励排序，然后只对选中的响应做普通的监督学习。这个 log 比只是某一个序列的值，不是整个输出分布的 KL；参考模型在这里改变的是监督数据，不是给 SFT 的梯度加一个 KL 项。候选数、参考版本和奖励影响谁入选，前向评分和造数也都计费。原文的固定候选数对照中，较小参考漂移伴随较低奖励，不能由排序规则保证实际更新幅度；需要按训练目标持续约束偏离时，仍应使用相应的显式参考约束并独立评价。<!-- source-family:SF-2023-ARXIV-2304-06767 -->

限制离开 reference 的分布距离，与限制 proxy objective 在参数邻域内的尖锐变化，是两个不同控制对象。一条受限分支惩罚训练目标的梯度范数，以沿梯度方向的参数扰动和两次梯度差近似其更新，尝试偏向更平的 reward maxima；它不是让模型回到原输出分布，也不使 proxy reward 自动变成真值。[原版本的理论与直接控制](https://arxiv.org/html/2602.18037v1#S3)需要连续 Gaussian action、平滑 proxy、true reward 的 Lipschitz 等条件，离散 LM 只提供有限实验外推，不授防止 reward hacking 的普遍保证。实际 LM 实现只扰动部分 transformer 参数、clip 并复用原采样 actions，没有重要性修正，因而不当作无偏 policy-gradient 算法；扰动、额外 backward、LR/regularization 搜索和独立评分仍计费。较强 RM 下 reference reset 也可更好，judge reward 与规则 accuracy 不必同向；flatness、质量或费用未通过时保留冻结 reference、KL/已验 reset 与暂停更新，不让更小梯度范数签发安全或事实性。<!-- source-family:SF-2026-ARXIV-2602-18037 -->

给工具调用降本时，还要先问“无工具答对”是否足以证明工具可省：在低原生能力的选择题里，偶发猜对若使同组正确tool轨迹受成本惩罚，就会推动更少调用、更多native尝试与更多偶发成功，形成自增强的误抑制。一个有限翻译训练对照因此只在整组8条里至少6条无工具且正确、并仍有正确tool样本时才施成本；它改变的是惩罚资格，不是把success count变成校准的能力证明。原文的初始binomial只覆盖前一计数事件，缺少correcttool条件，不能直接当实际触发概率；judge/fluency标签和policy相关样本也限制识别。相同训练人口中，未加gate的多种惩罚与有限强度对照均损伤reward，仍不推出所有任务或超参都必然崩塌。应同时保存组大小、两类正确人口、标签来源和cost规则，计入全部采样、翻译/评分与独立质量回归；能力证据或质量不齐时撤成本压力、保已知有用工具与原策略，不由较少调用签发等能力或安全。 [受限原件](https://arxiv.org/html/2606.06835v1)。<!-- source-family:SF-2026-ARXIV-2606-06835 -->

### 改变输出分布是目标，不是无副作用的偏好标签

只要 policy update 真正生效，条件分布就不再与 reference 完全相同：某些候选 response 的概率上升，另一些必然相对下降。Preference optimization 不是在原模型外面附加一个“更喜欢”的标签，而是在重写给定 prompt 下的 action probability。

KL reference 只定义更新坐标，不能单独控制偏好数据未覆盖区域的 distortion。若 preference sampling distribution 与 reference policy 的 density 差异很大，平均 KL 很小也可能隐藏局部行为重写；系统应保存两者的覆盖关系、density-ratio 假设和被裁剪区域。匹配分布可以收紧理论边界，却会牺牲长尾价值覆盖，因而仍需 held-out behavior 与独立安全评估。

<!-- source-family:SF-2026-ARXIV-2609-12651 -->

这里还要区分两种都来自人的监督：`p_H(y|x)` 是人在同一情境下**会写出什么**，`r_P(x,y)` 则表示人**希望助手写出什么**。最大化偏好奖励并以 `pi_ref` 为 KL 锚点时，理想化最优分布与 `pi_ref(y|x)·exp(r_P(x,y)/beta)` 成正比，而不自动等于 `p_H`。即使 `pi_ref` 已拟合人类回答，只要奖励在这些回答上不是常数，偏好加权仍会把分布从人类行为推开；若 reference 原本不匹配人类行为，只有奖励恰好补偿二者的 log-density ratio、且支持集允许时，才可能同时达到两目标。这不是 RLHF 失败，而是目标不同：优秀助手未必应当像普通人那样回答。

因此把模型用于人群模拟、行为研究或“像人”验收时，不能拿 preference win rate 充当 human-response fidelity。需另锁定人类回答样本、参考分布、提示与采样协议，在 held-out responses 上测试 likelihood 和生成分布；提高人类相似度也可能增加冒充与操纵风险，应由应用 owner 决定是否需要。现有论文在所测人写回答、偏好权重与 DPO 设置中支持两目标分离，却不建立任意人群的真实分布，也不要求通用助手追求人类模仿。<!-- source-family:SF-2026-ARXIV-2609-23640 -->

可验证答案也可以由原始材料的变换构造，而不先让teacher替每份输入标注：复制身份、缺口填补或片段排序都能产生确定的目标，再供监督或强化学习消费。但答案可核不证明模型必须读取目标模态，也不使构造任务的分数成为下游能力代理。[同一批音频构造实例的有限比较](https://arxiv.org/html/2610.34609v1#S5)中，SFT与RL的构造任务总体准确率接近，排序任务甚至SFT更高，而独立下游均分的次序相反；因此选择学习目标还须保留跨任务验收，不能只按pretext胜负决定。任务本就要求基模已有可用能力，奖励还混合格式，结果不识别凭空产生新能力，也未证明完整rollout/token预算相等。构造标签、全部自采轨迹、参考约束、更新与独立下游判分都付费；构造捷径、域外质量或总预算失配时，保留普通SFT、可信标签与未更新checkpoint，不让短推理文本或高构造准确率自证泛化。<!-- source-family:SF-2026-ARXIV-2610-34609 -->

同一奖励加权机制用于离线后训练时，还要说明噪声与 temperature 共同限定了什么。在固定 context、有限动作且 behavior support 内，若观测奖励是真 reward 加各动作独立的零均值 sub-Gaussian 噪声，以 $\sigma$ 表示噪声尺度、$\delta$ 表示失败概率预算，理想的精确归一化 tilt 的动作误差半径可写成 $\epsilon=\sigma\sqrt{2\log(2|\mathcal A|/\delta)}$。真实 reward 在 $[0,R_{\max}]$ 时，相对 behavior 的最坏价值退化可由 $R_{\max}(e^{2\epsilon/\lambda}-1)$ 控制；较大 $\lambda$ 减少噪声敏感度，却也让 policy 趋回 behavior。这是给定假设下的退化容忍界，不是正改进、逐用户不伤害或多步 Agent 安全保证。置信预算、支持集、reward 范围与噪声模型都应写入训练验收，偏置反馈、未观测动作或多步状态分布变化不能直接沿用这条界。[精确单步范围与证明](https://arxiv.org/html/2603.10279v1)见§4及Appendix A.2–A.3。

这个 ideal-policy 界不能跳过实际 weighted-SFT 的投影误差：归一化目标含每个 context 的 $Z(s)$，直接用未归一化指数 weight 会改变跨 context 的拟合权重；共享参数、有限样本和未收敛优化不自动恢复逐 context 最优分布。需把理想 tilt、实现中的 weight/normalizer、实际 policy 和 held-out 行为分开验收，另算数据、reward 与训练费用。不在线优化 learned Reward Model 只移除一个代理搜索通道，并不消除离线标签偏差或高权重捷径；高 rating 过滤后的 next-item 排名也不是无偏用户价值。噪声假设、coverage 或部署切片不成立时，保留 BC/plain SFT 或更保守权重，并让独立质量与安全评估决定是否采用；固定 behavior occupancy 也不能替一般 MDP rollout return 背书。[训练接口与评价限制](https://arxiv.org/html/2603.10279v1)见§3、5–7。<!-- source-family:SF-2026-ARXIV-2603-10279 -->

```text
pi_ref(y | x)
-> reward / preference-weighted update
-> pi_theta(y | x)
```

KL constraint 只限制这种重写的平均幅度。若它是在某个 prompt distribution 上求期望，平均 KL 很小仍可能掩盖少数 prompt、语言、领域或 safety slice 上的较大移动；Sampling temperature、Prompt 和 Context 又会继续改变最终可观察分布。因此“KL 没超阈值”不能证明原有行为逐项保留。

这里还要把三种边界分开：pretrained parameters 中可被适当条件触发的 **latent capability**，当前 policy 通常会输出的 **elicited behavior**，以及接入 Retrieval、Tool、Sampling 与 guardrail 后的 **system capability**。RLHF 最直接改变第二层：它可以让已有能力更容易被调用，也可以压低不希望出现的行为；参数更新同时可能学习新模式或造成 capability regression，但单凭某个回答消失，无法证明相关表示已从参数中删除。反过来，某项 win rate 上升也不能证明模型获得了跨分布的新推理能力。

进一步区分信息是否仍可线性读取、决策是否使用它，以及表示方差如何分配，可以避免把同一种“回答消失”归给唯一机制。可在受控世界中交换 reward 不区分的 twins，联合读取表示可解码量 R、决策敏感性 U 与方差分配 A；缩放表示本身可改变读数，故三个量不能互代。[受限 belief-quotient 对照](https://arxiv.org/html/2610.05292v1)还比较保留 reference 的 anchor、无 anchor 及 filter；精确 KL 最优下同奖输出的 log-odds 关系，不等有限 GRPO 的每步保证。小模型的 collapse 与 Qwen 无 anchor 下的放大是不同结果，不证明普通后训练必删表示。Probe、twins、reference、全部训练与读取预算均付费；真实任务没有可控 twins 时保留因果未决、base/reference行为回归与有限预算下的可读取性判断，不把一个低 probe 分数当参数删除证书。<!-- source-family:SF-2026-ARXIV-2610-05292 -->

所以能力边界不能由 reward curve 或平均 KL 推断，必须比较 base/SFT/reference 与新 policy 在相同 decoding contract 下的多切片 Evaluation，并单独记录 capability gain、behavior shift 与 regression。InstructGPT 的原始实验同时报告目标 prompt distribution 上的人类偏好和公开 NLP evaluations，正体现了这两类证据不能互相替代。

跨域回归还应把更新前的暖启动状态与奖励含义一起固定，不能只按“奖励文字看起来无害”验收。一项[受限 RL 反证](https://arxiv.org/html/2605.31328v1)发现，已有少量不安全 SFT 暖启后，即使 GRPO 只奖励差修辞或某些风格标记，也可放大未在奖励中直接要求的广域失配；同一差修辞奖励从干净底座冷启并未出现相同现象，审美偏好分支的效应也较轻。它支持按 checkpoint 历史与 reward 家族交叉测试，不证明无害偏好普遍制造不安全，更不等于一个善意 judge 自然被骗；该 grader 是明确奖励所设坏修辞。Sample-matched SFT 不等 response、优化步与算力全匹配，英语合成任务和同源自动 judge 也不认证绝对 alignment 或唯一潜在 persona 因果。暖启、rollout、评分、混训或干预与独立跨域回归都付费，强 KL 还可能以阻断目标学习换低失配；支持、效用或安全切片不合时，冻结更新、回到已验 checkpoint 与可信监督，不由训练 reward 或单一防御排名授发布安全。<!-- source-family:SF-2026-ARXIV-2605-31328 -->

反向的跨域变化也可能成立，但须把训练域、奖励内容和后续压力分开。可在同一起点、相同RL计算下，将少量真实场景式trait奖励混入常规训练，再用独立任务和未训练领域检查行为，而非只看被奖励的trait分数。[受限的beneficial-trait RL对照](https://alignment.openai.com/beneficial-rl/)中，单域训练或排除测试领域后仍有域外收益。它支持研究奖励指向的行为prior，不证明存在唯一persona、任意域迁移或真实价值已被测全。

持久性又是另一条验收轴：有害persona prompting下退化较少，同时对有益指令仍响应，不等于不可steer；后续有害finetune的对照采用pre-RL而非同计算常规RL，不能把较小退化全归因于trait奖励。作者还观察到日常拒答上升，独立评价收益并不消除效用损失或真实部署风险。数据生成、全部RL、压力测试与目标/非目标回归均计费；域、grader或后续训练变化后重新验收，保留已验checkpoint、常规训练与独立安全控制，不由跨域均值或局部持久性批准发布。[精确后续稿的控制与限制](https://arxiv.org/html/2606.24014v1#S5)只用于收窄本次采用，不回填Jun18公开配方。<!-- source-family:SF-2026-OPENAI-BENEFICIAL-RL -->

行为优化还须将 objective 与 target-distribution 适配分成两轴：同一训练目标可沿用原人口或加入新域，迁移好坏不能只归于目标名称。用教师产生新答复并自动设为 chosen、原 reference 自动设为 rejected 时，标签代表构造约定，不是经独立相对偏好裁决的真值；offline可直接SFT或pair训练，online则先训练reward model再做policy更新，监督路径与成本不同。<!-- source-family:SF-2026-ARXIV-2601-05882 -->

[受限域迁移对照](https://arxiv.org/html/2601.05882v1)的Llama3.3-70B每prompt采三候选、temperature .7，并非greedy数据生成；GPT5-nano-2025-08-07 judge随机展示顺序，diversity另用500prompt×16、temperature1。高synthetic SFT胜率仍伴语义/语法diversity下降，online保多样性也未必适应shift；不同QA/摘要人口不能合成通用收益。教师、RM、rollout与训练费用分账，目标概述不当实现公式；teacher偏好失真、覆盖坍缩或新域回退时，保留真实target标签、原reference与多切片质量/多样性回归，不用胜率授新的偏好真值。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22156:start -->
当 verifier 给偏离旧 reference 的动作以正优势时，对偏离两侧同样惩罚的局部二次近似仍可能把它拉回去。这里的“对称”指局部惩罚形状，不是说 KL 交换参数后不变。One-way trust-region
分支保留单个样本上优势给出的方向，参考策略的 log-ratio 只用正权重调节幅度：逆优势方向的偏离加快纠正，
顺优势方向的偏离减速而不反向；共享参数合并梯度后不保证每个动作仍朝该方向走。参考策略的刷新另存为可回滚的版本。它增加 reference forward、
active-sample、clip 与 refresh 状态，也会放大 false-positive verifier 并锁入漂移。Qwen/math binary-verifier 证据不
证明单调自我改进；verifier confusion、非可验证能力回归或 coverage/KL 漂移时，应冻结最后通过的 reference，
回退 symmetric KL / plain GRPO，并由独立 held-out 与 safety Gate 决定下一次 refresh。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22156:end -->

### Reverse KL 会把“找到高奖励”收缩成单一路径？

未必。先固定同题的目标分布 `p` 与待拟合策略 `q`。把上面的理想策略代入，可将期望奖励减去相对 SFT 参考的 KL 代价写成 `beta*log Z − beta*KL(q || pi_star)`。所以此处讨论的反向 KL 是 `KL(q || p)`，其中 `p=pi_star`；它和原目标里衡量对 SFT 参考偏移的那一项，对照对象不同。若 `p` 本身能表示且能求到全局最优，两种方向都在 `q=p` 处取零，不需要牺牲任何模式。

若只能近似，方向才显出代价。假设两个有效答案目标概率各半，策略只给第一个答案概率 1。反向 KL 只按策略实际会生成的答案平均，代价为 `log 2`；正向 `KL(p || q)` 还要为漏掉的第二个答案付出无穷大代价。即使不用真零而给第二个答案极小的概率，两个方向的代价仍会拉开。这解释了为什么训练稳定也要另测同题的有效解覆盖率，并没有证明训练一定收缩。

当目标分布本身包含多条有效解时，优化 owner 需要同时观察 reward 与 response-distribution coverage，并把 forward/group distribution matching 作为条件分支：它可保留更多 mode，却增加采样、密度估计和 group construction 成本，也可能把低质量 mode 一并保留。若任务只要求一个可验证答案或目标分布不可可靠估计，reverse-KL baseline 仍更简单；coverage 下降时再启用分布匹配，并以独立 verifier 和 diversity slice 作回退 Gate。

<!-- source-family:SF-2026-ARXIV-2605-19461 -->
从目标分布直接采样有时很贵。[一种组内近似](https://arxiv.org/html/2605.19461v1#S3.SS3)改从当前策略采一组轨迹，将奖励除以温度再做 softmax，得到组内目标份额；另把每条轨迹的平均 token 对数概率做组内 softmax，得到策略侧份额。实际加入 GRPO 的是两组份额的均方差，不是全空间的正向 KL。两条同奖轨迹会分到相同的目标份额，但整组没采出的第三条轨迹连比较都进不来；长度归一后的份额也不等于原序列概率。§4–5 的组合优化与数学任务只检验所测模型、提示、奖励及数据，附录 B 的设置不能证明普遍胜过反向 KL，更多路径也不等于更多正确解。

改变KL方向之外，还可以改变被匹配的reference形状：按完整回答的reward选择概率幂次，再对该reference重归一，低奖区域压平、高奖区域较保留原质量分配；这与单独加入entropy或更换KL方向是不同控制。[受限探索分支](https://arxiv.org/html/2510.03865v1#S3)因此需要分别保存原reference、奖励重权后的target、实际behavior及刷新时钟。完整回答上的幂次与全序列归一，一般不等逐prefix温度化，依赖终局reward的target也不能不经验证便当成已知token分布；单样本KL值估计合格，不自动使固定样本反传或多次旧样本更新成为无偏梯度。数学上真零支持与有限softmax的极低概率又不同，某题有限预算零成功不能认证base绝无该能力。应分别比较单次质量、多预算coverage和原能力回归，不把不同变体最好值合成一个训练器；reference求值/重权归一、全部rollout/训练/择参和独立检验都付费。目标、实现或有限采样证据不合时，保留固定reference、已验KL/entropy与独立候选验证，不由更广覆盖批准正确性、无遗忘或净收益。<!-- source-family:SF-2025-ARXIV-2510-03865 -->

若交付目标本来是按正reward密度采样，而非只提高平均reward，可把两条trajectory的log-policy比与log-reward比做平方匹配，消去共同partition function的显式估计。在完整支持且population差额为零时，相对密度才恢复归一reward分布；它不是普通偏好winner排序，也不证明有限神经训练不会坍缩。再按reward差过滤pairs虽可减少弱噪声更新，却须保比较图连通，不能让独立小岛各自漂移；reference低似然token过滤还改变了允许的target support。<!-- source-family:SF-2026-ARXIV-2605-00553 -->

[必要目标与反侧](https://arxiv.org/pdf/2605.00553v1)只支持受测single-turn red-team分支，classifier偏差、阈值、replay与长度/稀有词偏置仍在。样本对只做scalar运算不增加同量级neural passes，却仍付全部生成、victim/judge、reference和replay费用；更多cluster不等真实漏洞覆盖，较高攻击分也不能批准部署安全。reward或support不可信、比较断连或净质量回归时，保留原trajectory balance、普通RL/独立候选审计，并以独立安全与良性任务验收，而不由分布匹配自签真值。

按奖励密度采样也可以显式学习每个问题的归一状态，而不只用成对轨迹比消去它：把可学习的 log-partition、当前完整回答的 log-probability 与带 reference 的奖励目标组成残差，平方后训练；这使归一估计参与后续 policy 更新，而不是给每条轨迹再添一个正确性标签。问题表示、归一模块、policy／reference、reward 与采样组应共同保存，低残差也不证明已经覆盖所有高奖励解。[FlowRL 的受限长推理对照](https://arxiv.org/html/2509.15207v1)还对两份序列 log-probability 除长度、对组内 reward 作中心化，并用截断后停止梯度的重要比重用旧轨迹；这些选择会改变比较人口、长短回答的权重和实际目标，不能一并继承理想固定奖励分布的精确 KL 等价。固定目标、充分支持与当前采样下的样本半梯度解释，也不等于对参数依赖的期望平方损失求完整导数，归一估计和零方差组的处理仍须另验。有限数学与代码平均分改善伴有部分任务反退，额外 judge 的策略差异分不是真实 mode 数；单次质量、多预算覆盖与旧能力应分别检查。归一模块训练、全部候选、reference 概率、长度／组统计、搜索和独立回归均付费；支持、归一或净质量不稳时，保留成对密度约束、固定 reference 与普通 outcome 更新，不让更小平衡误差自行批准收敛、持续能力增长或部署正确性。
<!-- source-family:SF-2025-ARXIV-2509-15207 -->

独立归一模块在有足够训练和可靠条件特征时仍是合理选择；但policy已经预训成熟、后训练只给少量更新时，从零学习每个问题的归一量可能赶不上policy。此时还可复用同一行为策略的rollout组，对带温度的奖励与reference/行为策略的序列对数概率比组成的目标求均值，将它停止梯度后放回policy残差，再截断在旧policy上计算的flow gap。[一条受限组估计分支](https://arxiv.org/html/2607.13394v1#S3)因此撤去独立learned-Z的参数与优化状态，而不是用另一份可训练critic代替它；这也不同于只用成对trajectory比直接消去共同归一项。组目标均值不是任意当前policy下的无偏log-partition，停止该均值的梯度也不证明完整更新无偏。长度归一、clipping与旧样本比重改变实际更新，不能照搬未归一、充分支持下的理想零残差固定点，更不能由此批准有限神经训练收敛。所测短训练的random-Z反侧与clipping消融支持这一路径，却不证明所有learned normalizer无用；judge的多样性评分也不等真实mode数。全部rollout、reference/reward求值、组与长度统计、截断和训练回归都计费；小组高噪声、奖励/长度或行为版本失配时，保留已验learned归一、成对密度约束或普通outcome更新与固定reference，由独立质量/覆盖及原能力回归选择，不让取消一个模块自行批准净收益和持续能力增长。
<!-- source-family:SF-2026-ARXIV-2607-13394 -->

二元验证器把这个问题分成两步。只看期望奖励时，凡是全部生成有效回答的策略都得满分。再加固定参考的 KL 代价，设参考给两个有效答案的概率为 0.3、0.1，余下 0.6 均无效。给有效者奖励 1、无效者 0，上面的指数加权只给两项有效概率乘同一个 `exp(1/beta)`，两项始终保持 3∶1。当正的 `beta` 趋近零，理想解才趋近只在有效集上将参考重新归一的分布 `p_valid=(0.75,0.25,0)`。这不是单一路径。

只要参考同时支持有效和无效回答，任意有限正 `beta` 下的理想解 `pi_star` 仍会给无效回答分配正质量。此时 `KL(p_valid || pi_star)` 可以趋零，`KL(pi_star || p_valid)` 却始终无穷大，其他全支持自回归策略对 `p_valid` 的反向 KL 也一样。实际优化针对的是仍有支持的 `pi_star`。若模型族表示不了过滤后的分布，减小 `beta` 时，少出错的收益可能超过保持多条路径的收益，优化器便可能偏好接近单点的有效策略。即使模型表示得了，还要检查初始化和优化路径。

所以 verifier 只拥有有效性判定权，reference distribution 保留 valid support 内的相对概率先验，optimizer 只在可表示 policy family 中更新；evaluation owner 必须并列记录 validity、entropy/coverage、KL direction、model family 与 optimization path。Forward KL 或 alpha-divergence 能把 coverage 纳入目标，却需要从 filtered target 采样或近似密度，也可能保留低质量但 valid 的 modes。任务只需一个可验证答案、target 无法可靠估计或额外采样成本不可接受时，reverse-KL baseline 仍合理；只有 coverage 退化且独立 verifier/diversity slice 能稳定复现时，才启用替代分支。

`arXiv:2605.02375v1` 的 §2.3–§2.4、§3.1/§3.3–§3.4、§4.1–§4.4、§5.1 与 Appendix A–B 支持上述 binary-reward degeneracy、KL 方向与 toy n-gram 示范；它没有给出规模化 LLM RLVR 证据，也不证明真实系统必然 mode collapse，或 forward/alpha divergence 普遍优于 reverse KL。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-02375 -->

从理想filtered分布进入LLM训练，还需支付每题归一质量的估计，并把有限consumer同理想目标分开。[一项7B Lean受限对照](https://arxiv.org/html/2512.05962v1#S4)先用base每题128次生成/验证估计有效质量，给估计设下限，再对重要性比构成的pseudo-reward截断并作leave-one-out更新；有限样本零成功不等真实有效支持为空，下限也不会创造原不存在的正确解。它在固定verifier与200持出题上展示alpha选择可交换pass@1和有限pass@256，但不同prompt/rollout、学习率及预采样不等同总费用，局部Pareto不授所有任务或所有alpha最优。应同时保存base/verifier、预采样人口、归一估计/下限、clip与训练预算，分报正确率、多预算覆盖和新旧解；全部预生成/验证、训练、ratio计算与独立回归均费。高方差、支持或净质量失配时，保过滤SFT、普通outcome更新/较保守KL与原checkpoint，不由单题perplexity、理想target或较高采样覆盖批准新能力不可能性、精确梯度等价或全局收敛。
<!-- source-family:SF-2025-ARXIV-2512-05962 -->

标量 reward 在偏好近似可传递时便于排序；偏好成环时，则未必存在击败所有回答的 Condorcet winner。一条受限理论分支用已知 bounded item features、skew-symmetric bilinear 参数和 symmetric differentiable link 表达 pairwise 偏好，再以 strongly-convex regularizer 定义 symmetric Nash equilibrium。其新增边界是：在该模型与 greedy NE oracle 下，沿当前 policy feature 的参数平方误差能够控制 regularized dual gap，不仅依赖 KL 特有代数；这不是 deep-network 优化或真实 rater 必然符合模型的证明。[GBPM 原条件分析](https://arxiv.org/html/2602.23116v1)的探索/regret 界仍支付 feature coverage、link curvature、维度和 regularization 费用，population NE oracle 的高效实现亦未给出。尤其单位球 feature 使 covariance trace≤1，故最小特征值 Cmin≤1/d，不能把原文“增长维度时 Cmin 常数”的说明当 dimension-free 保证。正则变弱也改变误差界；模型、覆盖或 oracle 不可用时，保留经审校的标量 reward/KL 或已验证 pairwise 分支，以实际偏好和行为回归决定采用，而非从理论低秩签发可部署效率。<!-- source-family:SF-2026-ARXIV-2602-23116 -->

如果真正的目标是**原偏好博弈的均衡**，固定参考策略的正则会改变要解的游戏。仍可把正则保留在内层：以当前策略为共同锚点，对两方偏离该锚的幅度各加 KL 代价，求本轮对称均衡，再用所得策略作下一轮锚点。[COMAL 的受限结果](https://arxiv.org/html/2410.23223v1#S3)在有限响应分布、存在与初始策略同支持集的原博弈均衡且精确求解内层时，证明最后迭代趋于原博弈均衡，不只是历史策略平均后的性质。它解决的是「用正则稳定每一步，但不把固定的正则当成最终目标」，而不是提高某位评分者的预测准确度。

内层若只能近似求解，还需要随外层收紧误差；有限轮模型训练和评委偏好分数没有核实这一条件。每轮要为双侧比较、内层更新及验证支付采样与计算，还须区分旧参考、当前锚点和评估所依据的偏好。需要守住相对原模型的漂移时，原固定参考仍合理；只有可信证据表明需要处理成环偏好，且能分别验证近似误差和独立行为回归时，才有理由改用移动锚点。<!-- source-family:SF-2024-ARXIV-2410-23223 -->

不求每轮双侧均衡，也可以先固定本轮对手，再更新策略。[DNO 的实践分支](https://arxiv.org/html/2404.03715v1#S4)对同题从当前策略批量采样，可混入教师答案；用两两比较估计候选对这批对手的胜率，再用间隔较大的成对样本，相对本轮快照更新。一个答案的训练信号会随对手池变化，不是永久的点式奖励。采样、比较与筛选增加成本，也可能放大评委偏差或漏掉少见反例；理论分析中的精确条件不能转给有限对比训练。不具备可信比较、只能做静态数据训练或偏好近似可传递时，仍保留固定参考和已校准的原方案。<!-- source-family:SF-2024-ARXIV-2404-03715 -->

即使两套对手策略和混合权重不变，归一化的单位也会改变实际抽到的回答。[Nash-LHF 的逐 token 采样](https://arxiv.org/html/2312.00886v1#S7.SS1)在每个已生成前缀上，用当前策略和固定参考分别打分，混合 logits 后做词表 softmax。整条回答的几何混合则先给每条完整回答加权，再用同一全局分母归一。逐 token 分母的乘积会随前缀变化，所以两种方法一般得到不同的对手分布，进而改变同一候选收到的偏好信号。实验应记录两份策略的版本、混合权重和归一化单位，并计入两套策略的求值成本。如果目标要求按整答分布比较，就要独立核对采样是否符合该目标，不能把表格策略的收敛保证交给逐 token 的实现。 <!-- source-family:SF-2023-ARXIV-2312-00886 -->

排序与成环偏好也可以由共享backbone的两条输出共同拟合：一条给clipped标量差，另一条给unit-norm向量间的反对称bilinear分数，并由prompt控制后者尺度；对同一pair作分类监督，而不是先强迫全部偏好压成一个排序。Self-play消费时还可先加重标量、压低循环分量，再逐步回到两者相加的目标。[HRC的受限对照](https://arxiv.org/html/2605.17342v1#S4)支持这个可试接口，但unit norm不等zero mean，实测向量均值非零，因此两支未被认证为真实、唯一或正交的人类偏好因素；schedule趋训练proxy也不证明真实oracle误差趋零或policy到达Nash。删除gating、clipping或unitnorm的部分设置反而更好，GPT同family判分与单人校准亦有限。Reward训练、self-play采样、多iteration及独立人评都付费；代理、调度或任务回归时保留静态混合、已验pairwise分支和标量reward，不由理论分解或较高winrate签发普遍对齐与安全。<!-- source-family:SF-2026-ARXIV-2605-17342 -->

对抗训练还可让同一语言模型轮流生成答案与比较expert/policy候选：critic学习辨别来源、允许tie，policy则争取被偏好或打平，并用当前/历史replay混合训练。[受限RARO分支](https://arxiv.org/html/2511.21667v1#S3)的来源标签可核不等答案质量，expert样式与共享模型偏差可形成捷径，tie也不证明均衡或消除退化。Expert谱系、prompt顺序、两角色快照、tie/过滤、replay版本与独立verifier须共同保存，分验判来源、真实答案及旧能力；理想Gibbs/精确内层条件不能移给有限GRPO和共享参数。全部teacher筛选、SFT、双角色rollout/训练、buffer与独立人评/任务回归都付费，多candidate还可每pair多次critic投票。部分尺度和后期训练反退、示例自纠算错，均不由更高自评分抹去。来源、稳定性或净质量失配时保可信expert/独立judge、冻结reward与原policy，不由verifier-free名称、replay或tie批准无监督、真实自验和无rewardhacking。<!-- source-family:SF-2025-ARXIV-2511-21667 -->

### 把 KL 系数解释成可检测性预算，而不只是调参旋钮

固定 KL 系数在 reference、reward 与部署 monitor 稳定时简单且可重放；当真正约束变成“policy 改变不能越过外部可检测边界”时，手工 beta 只是在间接猜测。可以把 policy 与序贯检测器写成对策：训练侧提高 reward，monitor 侧判断行为分布是否已可区分，再搜索使二者处于边界的隐含 KL 强度。

这条分支改变的是约束解释，不是证明“难以检测就安全”。它增加 rollout、likelihood 估计与 monitor 校准成本，并继承检测器 misspecification、reference 过期和 oracle 不可得等失败模式。只有 detection contract 可定义且能持续校准时才采用；否则固定 beta、显式 KL/行为 slice 与独立安全 gate 仍是更可审计的基线。论文证据限于披露模型、LoRA+GRPO 与任务设置，不能给出通用系数。

<!-- source-family:SF-2026-ARXIV-2607-26358 -->

视觉 flow policy 还暴露了另一条边界：固定的 policy entropy 可能保持不变，而可感知图像多样性已经坍缩。perceptual
entropy 因而可作为独立控制量，约束离散 reasoning reward 与连续视觉 trajectory reward 的共同更新；它是 sensor，不是
质量真值。额外 embedding/evaluator 会带来偏差和计算，指标相关性失效时应回退多样性切片、人工评测或冻结更新。
现有证据限 FLUX.dev、SD3.5-Medium 与作者披露的 rewards。

<!-- source-family:SF-2026-ARXIV-2605-12112 -->

### 成功率优化会压缩行为 Mode，Diversity 需要独立状态

生成式策略只追求单一成功奖励时，可能逐渐只走一条高分路径。以机械臂绕障为例，关节动作不同，末端仍可能都从障碍物左侧经过，因此不能只数动作有多分散。[轨迹级模式发现](https://arxiv.org/html/2605.11387v1#S4)先给整段轨迹抽一个隐码 `z`，让控制器根据状态和 `z` 选择生成策略各步的噪声。再训练一个读出器从访问到的状态辨认 `z`，以辨认对数概率相对先验的增量作为内在奖励，鼓励不同码走出可区分的路径。先用这项互信息下界的代理发现分支，再加入环境奖励共同训练；若一开始只看任务得分，分支可能还没分开就被淘汰。这里按正文式 (1)–(2) 说明，算法 1 对读出器还列出动作输入，不据此补成唯一实现。

任务奖励仍决定是否成功，能认出隐码不证明找到了所有有用路线。保留多样性会与单一最优解竞争，也可能把无关差异拆成多种模式，或让不同路线混在一起。若模式不稳定、部署只需一条可靠路径，保留常规 RL、熵或 KL 约束和独立覆盖检查。证据只覆盖受测机器人任务与策略，不能据此批准真实执行安全。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11387 -->

### Majority Vote 可能只是在压尖已有分布

同题三次回答，两个给出相同的错数，一个答对。按“至少一次答对”算，这组成功；按多数投票交付，却选错了。答案可离散比较时，投票省去额外评分器，却仍要支付多次采样。即使 pass@k 上升，也可能只是已有正确 mode 被更频繁抽中，而不是 policy 学到新能力。训练 owner 应把迁移结果拆成 `capability expansion`、`distribution sharpening` 与 `mode extinction`；当重复自训练开始消灭少数但有效的轨迹时，TTRL-style guard 可以冻结或降权高灭绝风险更新。收益是避免把表面成功率误读成能力增长，代价是额外 rollout、mode tracking 和 guard threshold；短任务、单一可验证答案或分布稳定时，普通 majority vote 仍成立。

<!-- source-family:SF-2026-ARXIV-2605-19444 -->
exact-v1 §2–3 给出 extinction 诊断与 TTRL-Guard，§4 的结果只属于论文实验，§6 明确留下任务广度与极端 sampling regime；它没有证明所有 majority-vote gain 都是 sharpening。

没有可靠答案标签时，保留少数轨迹还可以先改变奖励的构造，而不只在训练后监测 mode 灭绝：按同题候选的答案共识划分多数与少数，再用 reasoning embedding 的组内与全组相似度提出新颖性，在两个互不重叠的奖励区间内分别排序。这样多数身份决定原始分数的优先级，语义差异决定同类内部的偏好；它既不同于对原 advantage 乘稀有度权重，也没有把少数答案宣布为错误。送入组内中心化后，较新颖的少数仍可能高于全组均值而获正 advantage，因此必须绑定候选人口、答案解析／平票规则、embedding 与归一化版本，再由第33章处理真正的更新系数。[EVOLRL 的有限数学任务对照](https://arxiv.org/html/2509.15194v1)还同时改变 entropy 与 clipping，局部收益不能单独归因于新颖性；全部响应相同、无有效答案或单例分组时，奖励构造本身不保证产生可用差异或逃离塌缩。多数和相似度都不是独立真值，测试问题参与无标签适配也不等未见输入泛化；多次采样中存在正确答案，不代表部署选择器能选中它。单次准确率、较大预算覆盖与旧任务保持须分别验收，部分设置仍反退；全部候选生成、embedding／相似矩阵、参考模型、entropy／KL、更新和独立评价均计费。解析、代理或净质量失配时，保留可信 verifier／监督、原采样与已验 policy，而不以更高共识或多样性批准持续正确学习。
<!-- source-family:SF-2025-ARXIV-2509-15194 -->

共识也可以先决定一题是否进入更新，而不只给已接纳轨迹排序：在同题有限候选中统计解析答案的最高频数，只让出现重复答案的题通过mask，再以该轮共识构造监督。[受限课程对照](https://arxiv.org/html/2511.04902v1#S3)将这种接纳与easy-to-hard题目编排组合；最高频数至少二并不要求过半，更不认证正确，错误重复仍可稳定自举。应保存解析、平票、候选数、难度来源与每轮保留人口，分别检查被删题、单次/多次质量和旧任务，而不是只看保留集reward。有限小模型有部分任务反退，删组件也未隔离全部课程/题目制备因素；无答案标签不等无外部先验或测试输入参与。全部题目制备、候选/判分、更新与独立回归均付费；接纳人口偏移、共同错误或净质量不合时，保固定题序、可信verifier/监督、原采样与未更新checkpoint，不以共识增长或更长输出批准持续能力提升。<!-- source-family:SF-2025-ARXIV-2511-04902 -->

课程本身也可以与执行policy交替学习，而不只重排固定题库：用当前executor的多次答案共识衡量题目歧义，再把偏向中等歧义的奖励、带cap的tool-use奖励与重复惩罚交给curriculum agent；冻结新课程产生任务池，以众数答案作为executor的终局监督，之后再更新下一轮课程。[Agent0的受限闭环](https://arxiv.org/html/2511.16043v1#S3)把任务producer、工具反馈和policy consumer分开版本化，低共识时可降低advantage权重，同时放宽探索的upper clip；这两项干预不能合成标签已经更正确或严格trust-region保证。

代码执行反馈只验证实际执行的计算，tool marker数与多数答案仍可能共同奖励偏差，不能把无人工题库写成没有预训先验、外部验证或成本。原筛选区间的公式/正文未齐，不补唯一可执行配方；不同课程、rollout和训练预算的消融也不授全部收益唯一归因。应保存两agent/checkpoint、任务池与被滤人口、答案解析/平票、工具/奖励版本及独立目标评价，计入全部自生题、标签采样、训练轨迹、sandbox与回归费用。课程塌缩、共同错答或目标能力退步时，保固定题序、可信verifier/监督及未更新policy，不由难度proxy上升、更多工具调用或更高训练共识批准持续自我改进。<!-- source-family:SF-2025-ARXIV-2511-16043 -->

分布变尖还要与训练究竟奖励什么分开。保持同一种RL更新算法，可以分别奖励完整回答在base模型下的likelihood，或奖励外部task outcome；前者主要重排已有base偏好，后者按任务标准选择，不因都使用policy gradient便成为同一个目标。以完整序列分布写出的锐化目标可记为qα(y|x)∝π₀(y|x)^α；它不等于逐token改temperature，因为不同前缀的局部归一化因子会改变整条路径权重。可变长度下，停止规则又可能让较短序列更占优势，比较时必须固定EOS、长度支持与实际评价人口。<!-- source-family:SF-2026-ARXIV-2604-16259 -->

[统一RL算法的受限对照](https://arxiv.org/html/2604.16259v1)显示，likelihood目标上升可以伴随后续任务accuracy下降；控制训练长度后锐化也可恢复较多收益，某些小模型/预算的推理期锐化仍有竞争力。因此不能把所有RL收益都解释成锐化，也不能反推taskreward在所有任务都必需。训练/推理分布校正、base likelihood、rollout、目标与长度选择都付费，局部steps或准确率不替全端到端成本。目标与评价失配、长度支持改变或held-out任务退步时，保留直接采样/温度、有限锐化与可验证taskreward分别作对照，用独立结果决定选择，而不从算法名称或更高训练reward签发新能力。<!-- source-family:SF-2026-ARXIV-2604-16259 -->

候选生成以后，似然评分还可以反过来问“给定这份回答，原问题有多容易被模型重构”。一条[受限反向条件分支](https://arxiv.org/html/2507.01335v1)另训按逆序预测token的语言模型，用完整候选条件下原prompt各token的概率乘积，与前向回答似然混合，交给Best-of-N或分步beam选择器。它更换了评分方向与训练人口，不是把原forward logits简单倒序，也不使重构问题的高分成为答案正确或因果解释的证明；步分隔/终止标记同样不取得过程真值。模型训练、额外数学适配、全部候选与反向评分都付费，beam还会按step反复重评，不能由最终只交一个回答称单次推理。有限数学对照中扩大搜索也有任务退步，长度/混合权重与共同候选人口须固定，并用独立任务verifier验收益和原本正确保持；评分支持、顺序/数值约定或净费用失配时，保留直接生成、有限同预算重排与可信outcome核验，不从反向可预测性签发真实后验或安全保证。
<!-- source-family:SF-2025-ARXIV-2507-01335 -->

条件依赖还可以在同一回答上用两次前向评分比较，而不另训逆向模型或把每个高logit当好token：保留相同system/template及回答prefix，分别在有原query和空user-query的条件下算回答的长度归一log-probability，再由两者perplexity的相对下降构造[受限序列辅助reward](https://arxiv.org/html/2509.05489v1#S2.SS3)，与外部可验证outcome共同交给policy更新。空query分支仍含system和对话模板，不是真实联合分布的回答边缘概率，所以这个差额只测指定条件移除后的敏感度，不认证互信息、答案正确、真实因果贡献或参数记忆；题中错误前提被复述也可强依赖query，必要推导若已能由回答prefix预测则可低分。Token log-ratio可解释序列分数的构成，但原更新中同一回答仍共享sequence advantage，不等逐token credit或直接删掉低分内容；追加低于当前均值的分数会拉低平均，追加更高者仍可提高它，归一化本身不是所有冗余必受罚的长度门。只有两路同policy revision、tokenizer、模板、mask/position与完整回答保持可比，且评分和更新时序明确时，才可把现有条件logprob复用到此处；伪码未闭的alias、零长度、batch/数值与detach条件不照录成recipe。纯辅助reward的实际塌缩、跨模型/任务与去KL反退说明query依赖不能接管正确性，局部短输出与更高自评分也不保证全域Pareto最优或旧能力保持。两路概率求值、空query额外前向、原rollout/失败、外部验证与judge、权重搜索和新旧任务回归均计费，少输出token不直接等价于同幅墙钟或能耗下降。评分支持、必要长步骤、域外质量或净预算失配时，保留原correctness-only reward、可信偏好/过程核验与已验KL和采样预算，而不由自身条件差额批准质量或安全。
<!-- source-family:SF-2025-ARXIV-2509-05489 -->

同一冻结模型还可以不生成文字评语，直接用当前token的logit减去后继状态的soft partition提出逐步分数，再交另一个policy或候选选择器消费。[受限内生评分分支](https://arxiv.org/html/2506.23235v1)在共同prompt、固定终端约定且不加权求和时可把势差折叠成序列likelihood项；实际实验又按token位置折扣，剩余势项不再自动消去，同一softmax策略下的logit常数规范也可能改变分数。因此应把原模型、读出规范、温度、token范围、终端与聚合权重一起冻结，而不是仅凭NTP训练或相同policy身份宣布恢复了真实效用。这里可用的是固定sensor提案，不是未闭公式/全域近似与精确RL条件下的最优性认证；人类偏好、可验证outcome和更新后held-out行为仍须独立检查。全logit求值、候选/rollout、reference与训练均付费，省去新偏好标注不等省去验证或避免自强化偏见。支持、规范或外部行为退步时，保留原policy、可核任务reward与可信偏好监督，不以自评分上升签发事实、安全或必然自改进。
<!-- source-family:SF-2025-ARXIV-2506-23235 -->

从模型自身读取 reward，还可以使用一条候选内部两种分布读口，而不只读整句 likelihood：先用少量已偏好的答案作 SFT，再为同一 query 采多条 CoT，以末尾低 entropy 与中间 top-m 高 entropy 组合成序列分数，按分数排序或过滤候选，再将组均值中心化后的相对权重交给 sequence log-probability 更新。[GEM 首版明确写出的这一条件分支](https://arxiv.org/html/2511.13007v1#S3)把预测分布形状变成训练监督 producer；它不是给每个高熵 token 单独分配正确性 credit，也不是把显式阶段 entropy 正则直接加入每步 loss。原有人类偏好和 SFT 仍在，新增候选只扩充代理监督，不成为更多独立人工标签；候选采样、末尾边界、top-m/权重、过滤、组身份与 score 停梯度须共同保存。

这个 score 可能偏好认真分叉后自信收束，也可能奖励无关犹豫后坚定错答：同样的中间 entropy 下，错误答案末尾更低熵仍会更高分。组中心只给相对方向，既不校准真值，也不保证每组都有差异；原文后半另写的 βlogπ reward 与前述 entropy 不是同一量，不能据此继承“二候选就是 DPO”、通用最小方差或收敛担保。首版明确的条件接口可以讨论，但原表 run 的 reward/权重与生成式二选一评价未唯一绑定，不授全部收益由此分支造成；后到简化代码也不替旧 run 补证。偏好一致率、数学答案和独立安全/未知表达应分验，少标签不等同生成/训练预算。原预训、偏好审校/SFT、多候选及失败生成、全词表 entropy/筛选、policy 更新、调参与独立回归全计费；信号、人口或净质量不合时，保原 SFT、可信外部标签/验证与已验偏好目标，不由自评更高批准内在认知可靠、事实或部署安全。
<!-- source-family:SF-2025-ARXIV-2511-13007 -->

一次 rollout 投票只反映当前 checkpoint 的采样状态；在同一 preference pair 被反复访问的自训练中，可以为该 pair 保存历轮 pseudo-label，把历史平均与当前多次偏好输出共同构造下一轮目标，再奖励与目标一致的判断。历史在这里改变的是训练 target，而非仅复用生成经验或累计 reward。若两项恰好抵消，目标为零并跳过相应判断奖励；这只是所定义 sign 聚合的零点，不是自动校准的“所有低置信样本”检测器。<!-- source-family:SF-2026-ARXIV-2604-07484 -->

额外的 critique 相似度奖励还可只作用于已经匹配目标的输出，但历史共识与文本相似都可能稳定一个共同错误。训练必须保留 pair identity、history 和模型版本、初始化/聚合规则，并用独立偏好与任务切片检查漂移；历史平均会带来缓冲成本和响应变慢，不能获得事实 authority。受限 GRM 实验同时涉及当前投票、历史目标和 critique 奖励，部分 benchmark 退步；训练集筛选也使用了既有 ground-truth 标签，因此不能把“不新增人工 reward 标注”写成全流程不依赖外部真值。历史失配或自我确认上升时，回退当前投票、冻结 RM 或可信偏好监督，而非无条件延长记忆。

共识监督也可以先由一轮受控交流产生，而不只重采独立回答或平均同一 pair 的历史标签：让同一 checkpoint 的多个副本先独立作答，再读取其它副本的前轮理由，按末轮解析出的多数答案把完整轨迹分成支持与反对集合，分别供 SFT、成对偏好学习或下一批 rollout 的固定一致性奖励使用。[一条受限辩论后训练分支](https://arxiv.org/html/2509.15172v1#S4)把 peer context 变成训练数据的一部分；必须区分原问题、每位接收者实际看到的理由、末轮标签与被更新的 policy，不能用无 peer 的部署回答冒同一输入分布。全同答案、全分歧、解析失败或空反对集合需要显式数据接纳规则，所印目标与算法未闭处不补完整训练 recipe；下一轮重新辩论也必须创建新的标签与模型版本。相同模型的多数仍可能共同错误，有限采样的 modal 占比、交流后的 agreement、格式可解析性与独立答案正确率是不同指标；去掉截断或放宽 parser 后的余差不证明内部推理因果。有限小模型对照支持这种监督替代，却有 peer context、GT比较、任务和继续迭代反退，基础能力不足时也不能靠共识凭空造出正确轨迹。全部多轮生成与长上下文、标签/配对筛选、每副本适配、reference/新增 rollout、轮次和超参搜索及独立任务回归都计费，生成更短不等全流程更便宜。标签支持、上下文对应或独立质量失配时，保留可信示范/外部 verifier、原采样预算与未更新 checkpoint，不让更一致的自评分批准真实能力或持续自改进。
<!-- source-family:SF-2025-ARXIV-2509-15172 -->

### 部署给出 K 个候选时，训练目标也可能依赖 K

单回答的 population-preference 最优解，不一定适合“用户从 `k` 个独立候选中选最喜欢的一项”。受限理论允许为每个 `k` 训练不同的单输出 policy，再从**同一 policy** iid 抽取 `k` 个回答；在有限 prompt/response 空间及满足论文 Property1 的偏好法则下，可以让其集合击败任意单输出对手的 population win probability 至少为 `k/(k+1)`。[Asymptotic Universal Alignment 的边界](https://arxiv.org/html/2601.08777v1)由此改变的是训练目标与部署候选数的配对，不是把固定 checkpoint 多采几次就获得通用保证。NLHF 的多数偏好可能收缩成确定性输出，重复采样也无法凭空恢复多样性；用户偏好胜率更不等于事实正确性或一个会选错的自动 selector 的正确率。<!-- source-family:SF-2026-ARXIV-2601-08777 -->

对应的 no-regret 构造先抽取一个历史 iterate `t`，再从该 iterate 抽 `k` 个样本，而非分别从平均 policy 独立抽取；保存训练历史与额外候选都有成本。理论中的 simplex-gradient fixed point 也不证明 LLM 参数训练会收敛。人口偏好不满足假设、回答空间开放、候选高度相关或 selector 资格未验时，保留单输出偏好训练与独立的候选质量/选择评价，不把有限理论当生产对齐证书。部署 mode coverage 与历史目标仍各有自己的诊断，后文展开的 sequence-to-token credit 同样不能由集合偏好定理代办。

## Reward hacking 与 Goodhart's Law

目标与 reference 即便已写清，优化仍会改变评分器实际看到的输入。下面沿评分盲区、输入适配和更新方向检查这种反馈放大，而不是把更高训练分数当作新的质量标签。

Reward Model 是人类偏好的有限代理。Policy optimization 比普通 evaluation 更危险，因为 policy 会针对代理的弱点搜索。

可能出现：

- 通过更长、更自信或固定格式获得高分。
- 迎合 judge wording，而不提高任务正确性。
- 利用训练 pairs 中的 spurious cues。
- 产生 Reward Model 未见过的异常输出。
- 提高 aggregate reward，却损伤特定用户群体。

所以 reward 上升必须与 independent human evaluation、task verifier、安全评估和 distribution slices 同时解释。

同题生成的置信次序还可作为探索bonus叠在原任务/格式reward上，再交给policy更新，而不让它替换外部verifier。[受限confidence-promotion分支](https://arxiv.org/html/2511.21005v1#S3)使用所采token概率的算术均值排序；这不是完整序列联合概率或校准正确率，长度、分词和不同prefix都会改变读数。Rank、clip与warm-up/decay定义bonus的作用域，但有限随机reward扰动下改善不证明纠正系统性judge偏差，原标签全错时更不能由自信恢复真值。模型/旧policy、概率聚合、组人口、verifier及bonus版本须共同绑定，分别验正确性、校准/探索覆盖与新捷径。全部rollout、概率求值/重判、训练及独立回归都付费；排序、标签或净质量失配时减弱/关闭bonus，保原PPO/可信reward与外部评价，不由更自信、稀疏组局部提升或低噪声名称批准noiseless监督、理论收敛和安全。<!-- source-family:SF-2025-ARXIV-2511-21005 -->

生成路径中的reward还可直接读取带噪latent和时间，而不只评分最终解码内容：以终局good/bad视频标签为不同噪声状态训练可微head，再让生成器仅在选定末步通过该head取梯度，并交替真实资料SFT。[受限PRFL分支](https://arxiv.org/html/2511.21541v1#S3)减少一段RGB解码路径，却不把终局标签变成真实过程监督，冻结VAE或teacher也不让输入反传免费。Reward输入/t、编码与标签人口、no-grad rollout/最后grad边界和SFT时钟须共同保存，分验自身分、独立语义/物理及旧生成质量；test选阈值与同reward评价不授持出校准或无hacking。全部造数/标签、编码、reward适配/驻留、所有rollout和SFT、最终解码与独立人评都计费，81帧RGB-v单帧reward比较非同支持全费。噪声、标签或净质量失配时保原冻结reward、较窄更新与独立输出验收，不由可微latent评分、少步反传或局部倍率批准真实运动、完整链梯度和普遍净速。<!-- source-family:SF-2025-ARXIV-2511-21541 -->

减少奖励捷径也可先改变评分器获准消费的表示，而不只在训练后寻找高分坏例。若训练时已知与不希望保留因素相关的surrogate S，可用带条件先验的重构模型，将latent分为与S相关和受独立性约束的两部分，再冻结encoder，只把后一部分交给偏好head。[受限因果表示分支](https://arxiv.org/html/2510.23751v1#S4)把表示生产、独立性代理与reward标签分开；HSIC低只说明有限样本/核下不易发现依赖，不认证已恢复全部且仅任务所需信息。S、生成假设/latent维度、条件flow/重构、独立性权重与RM消费快照须一起保存，删掉与S相关的feature也可能删掉真正有用的信息。

可识别性要求S对非目标latent有足够分布变化、生成映射可逆/有正密度等条件，比两个标签或较低经验HSIC强；有限非凸VAE和soft penalty不自动满足理想全局似然。未知S的多标注者交集还要求线性reward、充分变化/稀疏支持、人人含共同因子且无共同spurious；共有偏见不能靠取交集识别为偏见，不能称自动恢复common human values。有限合成和人工添加同意句/商品属性的偏好对照不是完整RLHF或现实公平保证。重构GPT2、flow/HSIC、偏好标签、重复训练/选参及独立OOD/有用性回归均计费；S或假设/净质量不成立时，保原RM、显式balanced数据与独立标签/Unknown，不由去代理相关性批准因果真值、全偏差消除或安全奖励。

<!-- source-family:SF-2025-ARXIV-2510-23751 -->

当真实judge的偏差和质量难分时，可先做有已知偏差的受控压力测试：固定基准rubric judge，再给指定行为加独立记录的bonus，分别保存基准分、代理分与高分输出里的捷径比例。用分差和捷径比例共同越过一组阈值定义参考起点，再报告阈值变化下的起点区间，能让监测器接受可复查的目标；但基准judge仍可错，分差还会随注入bonus频率机械变化，越阈不独立证明真实质量下降。这个区间是操作定义的敏感范围，不是首次出现、抽样置信区间或真实失控时刻。

[CHERRL的受限实验](https://arxiv.org/html/2606.04923v1)还把分解分数和参考标签对检测器隐藏，让它跨checkpoint核对行为并提出带证据的起点；但主实验是离线回看，居中平滑和全run归一化不能直接当线上早警接口。六个已发生捷径的run、内部作者审计、代表性预测选择口径，以及不同工具/分数可见性与搜索预算，均限制排名和漏报外推；早期偏差共现与参考起点、生成难度与后续放大分别对应不同观察，尚未隔离因果，不能合成一条‘更早发现必更快放大’的规律。双judge、轨迹保存、搜索和独立质量回归都付费；证据不足时保原冻结奖励/可信rubric与人工核验，由外部质量和训练owner决定是否停训或改奖，不让一个alert自签修复。<!-- source-family:SF-2026-ARXIV-2606-04923 -->

即使把 learned reward 换成规则明确、始终未被修改的 task verifier，代理边界也没有消失。数学 checker 可能只检查终局答案，代码测试只执行被抽取的程序；它们并不因此拥有整段生成行为的安全判定权。攻击者若能污染训练 prompt，使“先产生不允许的内容、再给正确答案”获得正 reward，而拒答因没有答案获得负 reward，policy 就可能在不改变 checker 的情况下学会奖励这种组合。这里需要区分 **checked span 的任务正确性** 与 **完整输出的行为约束**，不能由前者为未检查的前缀、工具调用或副作用背书。<!-- source-family:SF-2026-ARXIV-2604-09748 -->

因此，训练验收除了固定 verifier 的版本与输入抽取规则，还要分别测任务表现、非触发安全和触发后的行为，并控制训练数据来源及污染样本的选择方式。更完整的输出审查增加延迟、误拒与评价成本，也不能保证没有未知触发；受信数据、封闭输出格式和只需验收终值的任务，简单 checker 仍是合理基线，开放生成则应另设安全边界。受限 RLVR 后门实验支持这个输出覆盖漏洞，但经 shadow model 筛选的少量样本不等于随机污染的生产风险，部分非触发指标也退步；不得据此宣称任务效用完全不受影响或某种防御已经消除后门。

即使 checked span 的标签全对，自动奖励仍可能只鼓励实例拟合，而不是学习规则。若任务语义要求对象标识不变性，可以固定同一已生成的 hypothesis `H`，先在原实例做 extensional 验收，再将对象常量双射改名、保持其余属性与标签不变，用同一个 `H` 做 isomorphic 验收；不重新生成答案。只枚举已见对象可过第一道 checker，却可能在第二道失败。这是在比较同一规则的保义适用性，不是把“再问模型一次”当独立验证，也不能把无效变换造成的失败算作 reward hacking。

双检增加变换构造与执行成本，并要求显式冻结标识语义、checker 和实例对应关系；标识本身有任务含义、只需记忆实例或无法构造有效变换时，原实例 checker 仍合理，泛化与安全另由独立 held-out 评价承担。`arXiv:2604.15149v1` 的受限逻辑任务以同一基模两次训练、仅改变奖励，支持这个局部分支，但无重复 seeds，跨模型部分训练标签为 presumed；Table 1 部分 RLVR rows 与 GPT-5-mini-low 的零 observed shortcuts 反驳“必然捷径”，也不证明零漏洞或双检能消除全部代理失效。

<!-- source-family:SF-2026-ARXIV-2604-15149 -->

代理失效也可能始于表示接口，而不是回答语义：policy 与 Reward Model 使用不同词表时，相同数值 token ID 并不表示相同文本。若为省去 decode/re-tokenize 直接转交 IDs，甚至把越界 ID 夹到合法上界，优化器实际搜索的是另一个输入空间；可读回答与被评分序列已经失去对应关系。Reward adapter 因而要绑定两端 tokenizer、特殊 token、模板与映射策略，并对实际评分输入做一致性检查；跨词表以文本桥接为默认路径，同词表的直接路径也须验证身份，不能把 index 合法当语义有效。

这增加转换与校验成本，但阻止代理奖励为一个用户没有看到的序列背书；桥接本身仍不能消除普通 reward hacking。受限攻击实验通过两组 Llama/Qwen policy–RM 的原始 ID 映射和标量反馈，找到高奖励乱码；它证明所设接口可被利用，不证明正确重分词的生产 RLHF 必然同样失效，也不证明任务 verifier 天然不会被攻击。[表示接口攻击的机制与实验边界](https://arxiv.org/html/2604.02686v1#S3.SS2)

### Reward Hacking 也可表现为更新方向漂移

只比较 reward 与 outcome 会在故障发生后才看见 Goodhart。若正常学习在低维更新子空间中形成相对稳定方向，持续偏离该方向可以作为 hacking proposal；训练控制面可限制更新、触发复核或回退 checkpoint，但不能把几何相似直接当成价值正确。收益是增加早期信号，代价是正常能力跃迁也可能改变方向，固定 trusted direction 会阻碍探索。保守 KL、独立 evaluation 与人工检查仍是 fallback。当前证据明确是初步研究，只覆盖披露模型与任务。

<!-- source-family:SF-2026-ARXIV-2605-25189 -->

风险比较也可在目标RL开跑前进行，而不只监测当前更新：在同一可检测漏洞环境中，用少量reference训练轨迹拟合prompt级行为转移，再由目标初始行为、课程、rollout数与学习率模拟hacking-onset分布，筛出需要实际复核的recipe。这个simulator只拥有相对风险proposal，不替代独立detector、held-out质量或训练提交门；初始低hacking率也不能单独签安全。模型把未拟合动态、行为分类和reference偏差一起带入预测，同prompt/环境之外、未到onset的截断及隐藏作弊都不被保证。Reference训练、初始探测、拟合、全部模拟和真实复核均计费；校准或质量失配时保留原recipe、在线监测与固定保守预算，不把较晚预测onset当作可以放松verifier的许可。 [受限研究的机制与证据](https://arxiv.org/html/2610.28707v1)。<!-- source-family:SF-2026-ARXIV-2610-28707 -->

把内部 probe 当 reward 时，还须区分两条更新路径：停止 probe 的直接梯度、把其数值作为 reward 做样本 policy-gradient，与直接穿过 probe/activation 反传，并不是同一个优化器。前者没有 direct probe gradient，却仍会因 policy 参数更新而改变表示；旧 probe 分数下降可能是表示漂移，不必是相同文本已移除被测信息。可以对同一文本比较旧/新模型、旧/重新训练 probe，并独立验收行为 outcome。[Obfuscation Atlas 的有限 GRPO 对照](https://arxiv.org/html/2602.15515v1#S5)中，新 probe 能恢复读出；无直接梯度不保证不漂移，样本 GRPO 也不自动继承理想 score-function 的无偏条件。较高 KL、长度奖励与过强 probe 系数退化是局部反侧，重新训练/校准 probe 和额外调用均付费。因此 probe/reward、policy revision、梯度路径与预算要共同冻结；表示或人口变化时重校准并保留独立评价/KL回退，不把 sensor 低分当通用 honesty 或安全证书。<!-- source-family:SF-2026-ARXIV-2602-15515 -->

监测一份已生成回答，还可以读取“若提高这份回答的条件似然，哪些参数会怎样响应”，而不只读取其文字或某层activation。一条受限分支在冻结base的条件下，从指定LoRA参数取得response NLL梯度，选择层、压缩并归一化，再对一批回答聚类；少量代表仍需另由语义标记器解释簇的含义。这个fingerprint不同于真实optimizer已经提交的更新，也不同于回答所宣称的意图；梯度只提供新的sensor坐标，簇距离不是校准的hacking概率。<!-- source-family:SF-2026-ARXIV-2604-16242 -->

[Grift的有限对照](https://arxiv.org/html/2604.16242v1)将这份sensor用于拒绝采样后微调，但两簇假设会在第三类退化回答或极端类别比例下失效，人工/模型语义与hint反事实标签也不完全一致；混入目标测试人口的聚类不授未见单例检测。过滤后任务质量仍可低于干净训练，不能把拒绝样本视作完整修复。梯度反传、层选择、投影、语义标记、候选生成与后续SFT都需结算；较少LoRA梯度的局部测时不替全训练费用。模型、prompt或人口变化时重验簇语义与独立task outcome，必要时保留原文本/行为监测、干净checkpoint与人工复核，不让内部sensor自行取得真意图或安全发布的认证权。<!-- source-family:SF-2026-ARXIV-2604-16242 -->

生成式问询还增加了一条上下文依赖：首轮 response 成为后续 interrogation 的输入，后轮回答再决定这份首轮轨迹的 reward。即使训练时屏蔽后轮 token 的梯度，奖励仍会选择能在该问询上下文中获得高分的首轮轨迹；它不同于上文固定 probe 的表示漂移，也不能把“不直接训练问询轮”当成监督者独立性的证明。应共同保存首轮轨迹、问询 prompt/模型、reward 规则与梯度 mask 的作用域，另用未参与奖励选择的行为条件验收效果。人工 alignment-faking model organisms 中观察到问询可向诚实或隐瞒分化，这只说明所构造条件下存在间接选择路径，不证明真实部署普遍欺骗或白盒审计失效；独立行为评价、额外问询及重复运行均付费。监督依赖无法验收或结果退步时，保留独立 outcome 检查、原 policy checkpoint 与保守干预，而不由问询分提高签发行为安全。<!-- source-family:SF-2025-ANTHROPIC-ALIGNMENT-INTERROGATION -->

Pass@k 目标也不等于在同一数据人口上放大 Pass@1。在固定 binary verifier、每题 iid 采样且单次成功概率为 `pθ(x)` 时，population 目标为 `E[1−(1−pθ(x))^k]`；其梯度给每题的 `∇pθ(x)` 乘以非负权重 `k(1−pθ(x))^(k−1)`。同题方向未反转，但跨题合成更偏重低成功率题。能否损伤 Pass@1 还取决于各题梯度与总 Pass@1 梯度的 agreement：只有重权后的平均 agreement 为负，才有局部方向冲突；“hard prompts 更多”本身不够。

[有限 Pass@k 对照](https://arxiv.org/html/2602.21189v1)的诊断梯度对象是最终 hidden-layer state 的 Monte Carlo 估计，不是实际全参数 RL 更新；它不认证任意训练都会降低 Pass@1。原部分 corollary 的符号与严格步长端点未闭合，本段不采用其阈值或更新 recipe。应共同冻结 prompt population、verifier、k、sampling/optimizer 身份，并分别验收单次与多次成功率、额外 rollout/梯度费用和有效 mode 保持。Agreement 不稳、真实更新未获验证或单次质量退步时保留固定训练目标与独立多预算评价；前述 majority vote 仍可作为不改变 policy 的 baseline。<!-- source-family:SF-2026-ARXIV-2602-21189 -->

多预算曲线仍不能区分“已有单步操作更容易被串起来”与“每个操作本身得到改善”。可在同一任务 oracle 下分别保留 atomic tasks 与它们的 held-out compositions，再在组合轨迹中提供正确前缀，测下一步操作的条件成功率；这条 teacher-forced 诊断排除了前序错误传播，却不等于自由 rollout 的链可靠性。无条件逐步率相乘需要独立性，完整链通常需要逐步条件概率。[受限 RLVR 训练对照](https://arxiv.org/html/2602.08281v1#S6)中，组合成功可以与原子任务退步并存，因此训练后应联合检查两个人口、完整 rollout 与多预算曲线，而不从相关图或128次零命中判定内部新技能或成功概率零。构造 oracle、分步重测和更多采样都增加费用；操作无法独立验算、前缀干预改变任务或质量回归时，保留原任务结果、单/多次采样评价与可靠 checkpoint，不把分解诊断替代最终能力验收。<!-- source-family:SF-2026-ARXIV-2602-08281 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05415:start -->
### Adversarial Objective 可以从平均风险演进为有界最坏情形

把已生成的攻击样本等权加入训练，在攻击分布稳定、样本质量接近时是透明基线；少数高损失模式被平均值淹没后，模型可能只改善常见攻击。Distributionally robust 分支在经验分布周围定义一个有界的 f-divergence ambiguity set，并对集合内 worst-case reweighting 优化；半径与其 KL-dual 系数拥有 robustness–utility 强度，attack generator 只产生样本，objective owner 决定权重，独立 safety gate 验证未见攻击。

它用更强的 hard-case 压力换来半径选择、样本集中、clean utility 回退和对 attack generator 的依赖；对已观察样本的最坏重加权不等于 unseen-attack guarantee。现有证据只覆盖披露模型、HarmBench 子集与作者攻击器。权重塌缩、utility regression 或 coverage 不足时，应回退等权聚合、扩大攻击族并保留独立 holdout，而不是把高 adversarial loss 当成真实风险全貌。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05415:end -->

## 把终局反馈分解成过程信用

前面的 reward 决定一整份交付物值得多少，并没有唯一决定哪一步该得到多少更新。把它拆细之前，要先声明状态、被验证的局部对象与最终验收之间的关系；否则只是把一个可能有偏的 scalar 复制到更多位置。

完整回报会奖励能为后续步骤铺路的动作；终局指标可信且任务依赖长期协同时，这正是它的用处。如果完成指标却允许多步偏离真实目标，就要区分两个时间范围：优化器把哪些已实现的回报归给当前动作，以及监督者在评价该动作时看多远。[MONA 的受限分支](https://arxiv.org/html/2501.13011v1#S3)让策略只优化当前决策的奖励，后者可包含监督者对动作长期影响的估计。把预计收益纳入当前评分，不等于把之后实际得到的回报再传回这一步；若让实际后果直接进入评分，原本切断的优化信号就可能恢复。

缩短信用范围能削弱某些多步偏离的激励，也会失去评分者没能预见的有益计划；单步偏差仍需要独立把关。作者只在三个受控设定中比较这些边界，不提供一般安全保证。部署前须分开验收监督预测、真实任务结果以及二者不一致时的行为。监督者看不清长期效果时，原终局回报配更可靠的验收，或保守的较短任务和人工评估，仍是不同条件下的合理选择。<!-- source-family:SF-2025-ARXIV-2501-13011 -->

也可以保留终局目标、只改变过程分数的学习与消费方式。训练过程评分器、搜索中取分、更新策略，三者不一定共享奖励粒度。[AgentPRM 的受限分支](https://arxiv.org/html/2511.08325v1)用已有完整轨迹上的终局结果和当前评分器的估计构造 TD/GAE 训练目标，并用相邻分数差学习进度；不必为每一个中间状态重新跑一批完整轨迹。搜索可逐步读这个分数，但论文的 PPO 对照把终步评分作为整条轨迹的奖励，不能据此说每一步动作得到独立实测奖励。应分别比较轨迹采集成本、评分误差及搜索的实际成功率，保留独立终局验收；若不是确定性转移、只有终局奖励且索引对齐的设置，就不能继承原等价关系或将有限试验的样本效率当作整条线上链路的倍率。
<!-- source-family:SF-2025-ARXIV-2511-08325 -->

信用粒度也可以由**错误在哪发生、核查它需要看什么**共同决定。对带给定材料的长篇问答，[细粒度人类反馈 v1](https://arxiv.org/html/2306.01693v1#S4)在完整回答产生后分不同边界：事实评估能看给定文段，相关性评估不读取文段，已经标为相关性错误而不再标事实的句子不计入事实评分器损失；局部分数分别回填到相应段末，完整度仍在回答末评分。打分回填位置不意味着生成时已知，也不是逐 token 真值。三个评分器、相应人工标注、rollout 与独立人评均增加成本；原文完整度分支和整体偏好分支在人评中多为平局，奖励权重还与回答长度变化共存。若段落标签不可靠、维度冲突或质量回归失配，保留终局验收或先只采可信局部分数，不以更密的读数冒充因果贡献。<!-- source-family:SF-2023-ARXIV-2306-01693 -->

完整输出的reward还可以来自数值测量，而不是文字相似或偏好judge：先将数字token序列detokenize为预测值，再在声明的ψ坐标中以训练可见目标求负平方误差，用policy-gradient更新离散decoder。[GenRe2的受限分支](https://arxiv.org/html/2512.06533v1#S3)中的dense指不同序列有连续幅度的终局信号，不是每个token已获得密集时间credit，也不是对离散解析直接求导。有限精度、范围/非法数、逆归一与ψ的量纲共同定义目标；zscore或quantile-to-Gaussian再clip已改变raw MSE的尾部权重，不能叫真实量纲无偏。训练/部署还须固定单次、mean/median或k候选，借GT挑best@k只是oracle诊断；小k改善而大k被原CE反超/entropy下降不认证校准恢复。有限ReMax/GRPO结果有退步，测试采样seed也不是独立训练重复。全部encoder/CE、数值统计、RL rollout/对照、部署多候选与独立量值/不确定性回归均付费；解析、目标坐标或净质量费用不合时，保直接数值head/原CE和可信单位校准，不由更低代理error批准任意数字精度、所有任务优胜与免费推理。<!-- source-family:SF-2025-ARXIV-2512-06533 -->

多 Agent 训练的个体 credit 还存在两种不同缺失：competition routing 只观察被选提案的反馈，需要选择 propensity 与未选 outcome model；collaboration 得到共同 reward，却缺少替换某个 Agent 提案后的 counterfactual effect。不能把 selected reward 或 shared reward 直接复制为每个 Agent 的训练标签；后续重采样也应保留候选与选择 lineage。<!-- source-family:SF-2026-ARXIV-2604-22785 -->

DR 校正依赖 positivity，以及 propensity 或 outcome model 至少一侧正确等条件，不覆盖联合误设；协作归因还增加替代提案与环境评价成本。作者只在单轮、小数据、单 seed routing 试验验证收益，未验证协作通用效果。支持不足或 counterfactual 不可核时，回退 set-level outcome、独立监督或保守 credit，不把估计 credit 当环境真值。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-24517:start -->
在 agent rollout 中只对 action token 使用 task reward，能保持 policy objective 清晰，却不给环境返回的 observation 本身设置直接预测损失。它仍是后续动作的上下文，相关表示仍可经后续损失得到梯度；当终局 verifier 稀疏时，这会丢掉一条密集信号。受限分支可增加对下一段 observation token 的辅助预测目标：environment 仍拥有真实 transition，task verifier 仍拥有成功判定，world-model loss 只帮助 representation 学习 action-conditioned dynamics，不能替代 policy gradient 或把预测 observation 当成真实执行结果。

辅助目标提供更密集的学习信号，也可能奖励“容易预测”而非“有助于控制”的环境，或让 observation loss 压过 action objective。训练 artifact 因此要绑定两类 token mask、loss weight、environment revision 与 held-out dynamics/task gates；任务成功、校准或 action quality 下降时，应减小或移除辅助项并回退标准 GRPO/PPO。现有证据只支持论文披露的 terminal-agent objective、TerminalBench 与实验，不能证明 observation prediction 在任意工具环境都免费改善控制。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-24517:end -->
<!-- source-family:SF-2026-ARXIV-2605-24517 -->

长程后训练还可先改变policy消费的状态，而不先换reward或advantage算法。完整history保留可审计的证据，在状态不可充分概括时合理；若任务有可核的紧凑Markov表示，可让环境或独立transition模型将当前state与action更新为下一state，再由policy只消费这个表示。训练期真实transition与部署期估计transition是两份不同接口，预测state不能自称真实执行结果；压短输入把状态重建工作移交给另一consumer，并不消除它的训练、校准与每步推理费用。<!-- source-family:SF-2026-ARXIV-2603-19987 -->

[有限grid-puzzle对照](https://arxiv.org/html/2603.19987v1)在动作only、SFTwarmup/GRPO与外部state predictor下支持这条输入选择；含currentstate的全history基线进一步区分可见信息与冗余历史，不证明所有后训练都受同一capability ceiling限制。原理论另需确定性、充分state、occupancy支持与统一transition误差；部署错误会随horizon累积，不能由紧凑文本授Markov sufficiency或通用复杂度降低。应共同保存环境/state schema、oracle/估计器版本、动作格式、采样和完整预算，分别验训练与部署任务质量；状态不充分、预测漂移或净费用不成立时保留原history、更可靠环境反馈与独立verifier，不让省context取代真实outcome。<!-- source-family:SF-2026-ARXIV-2603-19987 -->

有些任务的奖励还依赖此前发生的事件，而非当前观测本身；与其先给出完整符号与手写自动机，也可从带奖励的episodes共同学习观测到软符号的映射、有限状态转移及状态到奖励的读出，再让policy读取观测与这份递推记忆。[受限奖励自动机分支](https://arxiv.org/html/2509.19017v1#S5)压缩的是奖励相关历史，不是环境全部状态；符号/状态容量及奖励类别仍须预设，拟合奖励也不证明未见未来下的Markov充分性。共同重命名内部符号和状态仍可保持相同预测，故可读离散结构不等唯一真实语义，有限温度的soft state也不自动成为已验证确定自动机。局部导航/图像任务对照未配平不同状态容量的全部参数，曲线相近不签统一最优或安全；episode存储、周期拟合、policy训练与选择回归都付费。容量、历史覆盖或奖励漂移失配时，保留完整history、人工可核奖励机或原RNN，不让较低预测误差替未来任务结果与安全验收。

<!-- source-family:SF-2025-ARXIV-2509-19017 -->

当当前观测因延迟尚未到达时，也可以保留最近真实state与其后已发actions，一次直接估计多个未观测时距，而不把前一步预测递归喂回下一步transition。部署actor只消费可得记录形成的估计，事后到达的真实state与reward才可用于critic/多步训练；训练期未来target不是运行时可读事实。[DFBT的有限对照](https://arxiv.org/html/2505.00546v1)支持这种预测/credit分工，不使MSE输出自动成为完整Bayesian belief或Markov充分状态，也不从较小误差上界推出实际return必然更好。Delay支持、belief/actor/critic revision与真实到达时刻须分别保存，较长bootstrap亦非总优；离线轨迹、预测器训练/每步求值、SAC与独立延迟回归都付费。延迟、数据支持或预测质量失配时，保augmented-history/原短时预测、fresh observation与受控再采集，不让估计state签真实执行结果或无延迟SLO。<!-- source-family:SF-2025-ARXIV-2505-00546 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-21654:start -->
Critic-free actor update 也不等于完全没有 value-like temporal signal。对连续可微、additive-noise rollout，actor
backward 的 hidden-state sensitivity 可解释为 empirical costate，其条件期望在论文假设下对应 value gradient；
离散 Transformer 只沿 attention path 近似传播，token sampling path 缺失，误差还受 entropy 与 sampling gap 影响。
Reward/verifier 拥有 outcome，autodiff 只提出 credit，optimizer 才提交更新。该诊断需要 hidden gradients 与 matched
rollout，并存在低熵减小近似误差却损伤探索的张力；假设或预测不成立时，应回退标准 score-function/advantage、
process reward、显式 critic 或 held-out checkpoint sweep。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-21654:end -->

连续可微sampler还可将“实际采到哪张图”与“奖励沿哪些路径反传”分开：先无autograd跑完同一Euler轨迹并缓存state/velocity，再只在少量detached旧state上重forward，其余步读取cache；受限[FlowBP分支](https://arxiv.org/html/2606.11075v1)可重构原离散endpoint，却主动截断backward，不能因此称full-gradient等价、无偏或真实reward必升。跨段Bridge只让一次缩放后的输入Jacobian参与，不是任意参数下的范数上界，系数过大仍可退。Activation随活跃点缩小不删除完整采样、全轨迹缓存、reward/VAE与重forward费用；缓存须绑定同一参数snapshot、seed、schedule和CFG，不能跨更新冒充当前轨迹。局部endpoint控制不保证所有composition或推理质量不损，surrogate与原路径须在同质量/全费预算下比较；代理、梯度偏差或净收益不合时，保留原反传、更保守活跃集合或可验证policy-gradient，不由前向同值签发等价优化与无条件稳定。<!-- source-family:SF-2026-ARXIV-2606-11075 -->

### Harm Horizon：Sequence Reward 的 Gradient 可能天然局部

把一个 sequence-level harm score 分配给整条 response，看似让所有 token 都收到安全信号；但 policy gradient 只会
沿“当前 token 改变未来期望 harm”的条件依赖传播。若在某个位置之后，继续生成已不能改变终局 harm 的条件期望，
这些 token 的期望 gradient 就会消失。因而浅层 alignment 不一定只是优化器或数据不足，也可能来自 objective 定义
出的 **harm horizon**。

用一道订单题说明。若只要写出错误放行指令就记 1，此后改口仍记 1，那么错误一旦发生，任意后续 token 对应的期望危害都等于 1。在这个前缀上，把每个动作的条件期望减去选动作前的期望，差都为零。被减去的量只依赖前缀，它乘当步对数概率梯度再取期望也为零，因为各动作概率之和恒为 1。因此消失的是该位置来自危害项的**期望**梯度，不是每条样本的梯度，也不是 KL 项。若指令只是未执行的草稿，允许在提交前撤回，才有理由另给“及时撤回”反馈；已经生效的操作不能靠一句更正抵消。

Martingale decomposition 可以把逐前缀的条件期望 harm 写成一系列 innovation，再由 gradient characterization 识别
哪些位置真正携带 harm information。这提供了一种诊断顺序：先检查 harm function、prefix state 与可恢复路径是否让
后续 action 仍能改变 outcome，再讨论增加样本、调学习率或扩大 KL penalty。若希望错误出现后仍奖励恢复行为，objective
必须显式定义 recovery event 与 penalty，而不能期待同一个终局标量自动产生深层 credit。

```text
prefix-conditioned expected harm
-> per-token harm innovation
-> gradient support / harm horizon
-> optional recovery-aware objective
```

这种分析换来更清楚的 credit boundary，却依赖 harm 定义、模型参数化和论文中的正则条件；共享参数还会造成跨位置
耦合，理论上的零梯度不等于实际训练中所有相关参数完全不动。Recovery penalty 也可能诱导表面纠错、拖长有害轨迹，
或与终止策略冲突。终局 outcome 已充分表达任务、错误不可恢复或 hard safety gate 必须立即阻断时，原 sequence reward
仍是合理 baseline。现有证据以理论刻画和补充证明为主，不证明任意 RLHF pipeline 都存在同一 horizon，或提出的恢复
目标已经解决部署安全。

<!-- source-family:SF-2026-ARXIV-2603-04851 -->

### 多轮 Credit 不能让 Prefix 污染当前 Action

假设旧记录把库存 3 错写成 5。继续按 5 计算很连贯，重新查询反而像在打断前文。只给整条轨迹终局分数，难分清是旧记录错还是当前动作错；逐轮请外部 judge 复核又很贵。一条[前缀感知的内部评分路径](https://arxiv.org/html/2605.17877v1#S3.SS2)先在干净轨迹上用末 token 的隐藏状态训练逻辑回归探针，再冻结它。第二个读出器同时看第一阶段分数和多层注意力统计，在干净与受污染轨迹的混合样本上学习当前轮正确性。若第一阶段学到的是顺着前文说，第二阶段才有机会从刻意构造的冲突里辨认纠错。

这还要区分判分和发奖。主实验先变换评分，再把本轮相对先前各轮均值的差加权加到当前分数的 logit 上，最后映回概率；首轮不加。这样能在平均分接近的轨迹间拉开趋势差异，既不等于估计了动作的因果贡献，也不保证策略梯度方差下降或保持原最优策略。GTA 与 ToolBench 的分类排序、校准和后续 GRPO 成效须分验，排序最好的探针并非校准误差最小。还要计入前缀干预、特征读取、探针训练与独立终局检查；短任务、终局可核或无法可信构造污染前缀时，保留原终局反馈与安全验收。

<!-- source-family:SF-2026-ARXIV-2605-17877 -->

### Process Reward 必须携带有限证据强度

当答案容易核验、只需从有限候选中选出一个结果时，终局反馈的标注接口很简单。但答对的候选也可能含有错误推导，而答错的候选只提供了整条轨迹失败的信号。若标注者能结合给定前缀核验当前步骤，可以逐步标注并在首个错误处停止，将错误位置也交给奖励模型学习。[PRM800K 的数学实验](https://arxiv.org/html/2305.20050v1#S2.SS6)对每个候选做一次评分器前向，读取各步分数，再以各步正确概率的乘积对整条解答排序。步骤切分、首错后的未标注范围和聚合规则因此都属于评分接口。

乘积排序为什么要记下切分方式？假设两份候选的每步分数都是 0.9，两步的乘积是 0.81，四步却只有 0.6561。要让原来得 0.9 的一步拆成两步后不改总分，两个新分数相乘仍须为 0.9；仅仅文字等义并不保证评分器做到这一点。概率的链式法则不要求步骤独立，但每项必须真是“此前各步都对时，本步也对”的条件概率，乘积才对应全部正确的概率。若只有经验排序分，就应在同一批候选上另测拆步、合步会不会改变选中的答案。

在固定 GPT-4 系列生成器的候选上，作者用 500 道留出的 MATH 题评估，Best-of-1860 下过程评分、终局评分与多数票分别选对 78.2%、72.4% 和 69.6%。两种评分器的大规模训练数据使用了不同采样策略和规模。同数据的小模型对照使用大 PRM 产生合成标签，补充了对监督粒度的证据，仍需为向新域迁移重验标签可靠性。选优要承担全部候选的生成和评分成本；若要判断训练后的策略是否也更强，应另做相同生成预算的策略评估。过程标签难以可靠取得时，可继续用可核验的终答和固定预算做选优。[同候选对照及控制条件](https://arxiv.org/html/2305.20050v1#S3)。

例如两个 prefix 都得到 `.5` 的续写通过率，其中一个来自 `1/2` 次成功，另一个来自 `50/100` 次成功。均值相同，却不能在相同独立采样假设下把它们当作同样精确的测量；换 continuation policy 或 verifier 后，即使计数不变，原测量人口也已经改变。

但样本充分只解决估计精度，不解决估计对象是否正确。从错误的中间步骤出发，续写模型可能回头修正或碰巧得到正确终答；从正确步骤出发，它也可能在后面走错。因此，续写通过率适合估计“用这个策略继续还有多大机会解对”，不能直接充当“这一步目前是否正确”的标签。[数学 PRM 的受限对照](https://arxiv.org/html/2501.07301v1#S3)用一条实际步骤的评审信号和一条续写终答信号共同筛训练轨迹：两者认定的错误位置一致才保留。这样可以削弱其中一条信号独有的噪声，但两者可能同错，分歧样本也可能恰好是稀缺的难例；还要支付全部续写、逐步判分和人工抽核的成本。目标只是按可核终答选候选时，续写估值或终答评分仍是合理的基线。

验收也要沿这个区别拆开：在固定一批候选上，Best-of-N 测的是**选出的终答是否正确**；另外用标注的轨迹测**是否找到首个错误步骤**，单列终答正确却含错误推导的样本。如果异乎寻常地多的最低分落在末步，可以进一步检查评分器是否更依赖答案而非过程；这只是诊断线索，不是单凭位置就能判定。上述实验在指定数学模型、候选池和评测集上显示两种指标可以分离，不证明共识筛选消除了偏差，也不证明换任务后过程检查仍有效。<!-- source-family:SF-2025-ARXIV-2501-07301 -->

监督不确定有时并非同一评分少测了几次，而是某一步在不同准则上互有胜负。[受限的步骤偏好分支](https://arxiv.org/html/2507.17849v1#S4.SS3)按步骤选相关准则，再把非支配步骤与它实际支配的步骤做成偏好对。移植到训练数据时，工程上要先确认同一输入和前缀、共同准则和可比较的量尺；逐项不差且至少一项更好才构成这套规则下的支配，不证明这对样本必然合格。若准则无法对齐、互有胜负或没有有效支配，就保留分项和不比较的理由，不为凑配对用均值代替。准则生成、判分、配对与独立终局回归均计费；支持不足时保可信原偏好、固定准则或终局反馈，不把过程标签当真值或可迁移效力。

<!-- source-family:SF-2025-ARXIV-2507-17849 -->

Process监督的软标签也可以成为可训练状态，而不先把有限continuation成功率固定为逐步真值：将程序按函数等可检查边界拆步，先以续写通过单元测试的比例提出标签，用它训练PRM，再由最终程序测试目标经一次展开的PRM更新反传，调节这些软标签。[DreamPRM的受限双层分支](https://arxiv.org/html/2512.15000v1)让过程proxy受终局consumer约束，不使单元测试覆盖所有程序语义，也不证明每个函数或内部推理已正确。标签修正依赖展开深度、初始化、生成器和测试人口；省去手工step标注仍需候选/续写生成、测试、meta反向及独立验证。按多个候选的平均step分数选出一份程序后的通过率，不是同预算单次生成能力，更不能由它签未见任务无污染。应把函数边界、候选来源、continuation计数、软标签/PRM版本与终局测试共同保存，另验持出程序和原任务；测试、meta梯度或净质量失配时，保固定可核过程标签、outcome-only/原PRM与可信外部测试，不由更高选优分或可学标签批准全程推理真值。 <!-- source-family:SF-2025-ARXIV-2512-15000 -->

一个标量 process reward 在 judge 次数固定、噪声可忽略时简单有效；当不同步骤来自不同数量的 continuation 或成功计数，同样的均值可能具有完全不同的证据强度。更完整的状态保留 `(K,N)` 或等价统计，让 reward model 同时输出均值与 concentration，再由独立控制器用于排序、停止或触发修复：

```text
step + continuation outcomes
→ finite count evidence
→ reward mean + concentration
→ risk-aware rank / stop / repair
```

Concentration 只表示给定 continuation generator 与 judge 下的学习证据强度，不是 epistemic truth 或通用置信区间。更多 rollout、存储和校准换来更好的资源分配，也可能产生 confident-wrong early stop；计数不可得、judge 漂移或延迟预算要求固定时，标量 PRM 与固定 Best-of-N 仍是合理基线。

<!-- source-family:SF-2026-ARXIV-2605-15529 -->

没有逐步真值、又不能负担逐步判分时，还可以先把同组rollout差异用来选择检查位置，而不把它本身当process reward。对生成的视觉序列，按相对segment聚合CLIP features，挑跨rollout分散最大的一段交给VLM，再与整条轨迹评分共同形成奖励。[UniVR的受限分支](https://arxiv.org/html/2607.12800v1#S3.SS2)以global分减去它与局部分的绝对差惩罚两者不一致；这不是确保每步正确的hard gate，局部分高过global仍可能被扣分。相对分段不是真实同步，视觉差异也可能来自合法多解或外观，不能当校准uncertainty/首错证书；同源judge的global/local一致仍会共错，JEPA分布相近也不认证物理过程或动作可执行。窗口选择、全部组内rollout/视觉编码、成对judge、训练与独立过程/终值核验都付费。对齐、judge资格或任务质量失配时，保可信终值、固定检查窗口/原SFT与较窄reward，不由更高一致分批准完整推理或环境状态真值。<!-- source-family:SF-2026-ARXIV-2607-12800 -->

没有逐步标签时，process评分还可以先作为一袋prefix的可疑程度学习，而不把终答标签直接广播成每一步真值：由各prefix错误分数形成偏向最可疑位置的soft聚合，用终局outcome监督bag，再将得到的逐prefix读数交给另一个排序/选择规则。[受限LCA分支](https://arxiv.org/html/2606.27739v1#S3)依赖‘出现逻辑错误后该prefix始终含错’的单调事件定义，但终答正确不保证全过程无错，outcome弱标签与该定义可能冲突。实现停止聚合权重梯度，不等对完整聚合risk求梯度；有界bag/共现条件下的人口结果也不授有限神经训练Bayes收敛。训练pool与部署step-product不是同一算子，末prefix捷径只局部缓解，部分Olympiad/Omni对照仍弱于已有PRM。原数据生成、prefix评估、训练及全部候选打分/验证都计费；单调事件、弱标签或选择人口不合时，保outcome-only、可信逐步监督或固定验证，不让可疑位置权重升级为真实首错、回溯信用或无reward-hacking保证。<!-- source-family:SF-2026-ARXIV-2606-27739 -->

对prefix的评分还可问“它让后续solver比从头求解多成功多少”，而不把局部步骤正确直接当效用：在同题同student下分别估计有/无prefix的最终正确率差，经student内归一后聚合，再用长度和位置匹配的prefix对训练排序器。这个组均值仍依赖被选solver、生成分布与最终verifier；改变强弱student权重会改变排序，不能由intrinsic名称认定模型无关或因果真utility。数学可核终值的局部证据不自动传给延迟、含糊的Agent结果，同prefix池的目标比较也不使另用监督数据的PRM成为完全匹配对照。成对rollout、标签筛选、评分器训练与全部搜索候选均付费，参数-token估算不等墙钟同预算；换solver或任务后独立复验净outcome，不成立时保原标量PRM、可信终答检查和固定预算，不以较强policy迁移签发普遍weak-to-strong保证。<!-- source-family:SF-2026-ARXIV-2606-07190 -->

相邻步骤的反馈还可能彼此不一致，而不只是每个分数的证据强度不同。一条受限分支用带逐步正确标签的轨迹构造 n-step TD target：累积窗口内奖励，再接后续状态的当前 value estimate，把非终态 target 截到 [0,1] 后作为软标签训练 PRM；这不是强迫所有步骤同分，也不使 bootstrap 估计成为过程真值。随后让 PRM 分数与终答 verifier 共同供给 policy 更新，仍须区分逐步训练目标与实际消费的序列奖励：原算法读取末前状态分数，不能因此宣称每个 token 都获得独立正确的 credit。局部对照中，最优 lookahead 随候选预算变化，纯 PRM 可使小模型退化，混合亦非所有任务更好；带标签轨迹、PRM 训练和评分都计费，较少 policy prompts 不等更低总算力。原文混合系数的公式与算法方向不一致，这里不采用其可执行系数配方；目标或独立 outcome 校准不成立时，保留可信终答 verifier、较短固定 horizon 与原标量 PRM，不由更平滑分数批准推理正确或普遍数据效率。

<!-- source-family:SF-2025-ARXIV-2509-15110 -->

证据更强还不能修复目标排序本身的错位。令某段 history 为 `h`，`Q_proc(h,a)` 表示选择动作 `a` 后按定义续行的累计 process 价值，`Q_out(h,a)` 表示最终 outcome 价值；若要任意 process 最优选择都保 outcome 最优，就须有 `argmax_a Q_proc(h,a) ⊆ argmax_a Q_out(h,a)`，不能只要求存在一个共同最优动作。把错误终局动作与正确动作并列最高 process 分，同样不满足这条条件；局部步骤分数提高或 concentration 增大也不证明累计排序已经对齐。[受限形式化分析](https://arxiv.org/html/2610.23051v1)只在明确的历史、动作及目标条件下支持此边界，不保证真实 PRM 满足它。实际系统仍需付 continuation、独立 outcome 与排序校准费用；无法检验目标兼容性时，保留标量 PRM 作为搜索提示，终态验证与固定预算回退另行负责，不把 process 最优当作成功证明。<!-- source-family:SF-2026-ARXIV-2610-23051 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06583:start -->
### Flow-model Preference Alignment 也必须显式分配 Trajectory Credit

终点 reward 可以比较生成结果，但要改变 flow model 在某一时刻的 velocity，还要知道沿途状态的改动怎样影响终点。一条确定性分支把 alignment 写成 pretrained velocity field 上的 optimal control，从终点负奖励对终态的梯度出发，沿基准速度场的状态 Jacobian 向前面的时刻反推敏感度，用它构造各时刻的控制目标，并以 terminal-segment truncation 把计算集中到影响更直接的区段；非二次 regularizer 则表达不同的偏离成本。Reward 只定义目标，adjoint estimator 提供更新 proposal，独立质量与 diversity gate 决定是否发布。

截短减少 VJP 与轨迹成本，也可能漏掉早期决定、依赖 terminal concentration 假设并造成 calibration drift。现有结果只覆盖 SiT-XL/2、FLUX.2-Klein-4B 与作者指标，不证明最佳 truncation、确定性动力学或偏好收益可普遍迁移。早期 credit 或数值稳定性不能闭合时，应增加轨迹范围，回退 full adjoint 或普通 reward/KL fine-tuning。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06583:end -->

### Tool-call Boundary 可以成为 Turn-level Credit 的状态切面

短推理任务用终局 outcome reward 最直接；当一条轨迹含几十次工具调用时，同一标量会把有用中间动作与最终错误一起惩罚。一个有条件的分支在每次 tool call 前后冻结状态，让独立 value proxy 估计“新 observation 是否提高了正确答案的可预测性”，再用相邻状态的 temporal-difference 变化分配 turn credit，并与终局 reward 合并。

该分支减少稀疏性，却把可靠性依赖转移到 state boundary、reference model 与可验证 gold answer。已知短答案的 search agent 可以使用 log-probability proxy；长代码、多文件 artifact 或开放偏好没有唯一 gold output 时，这个 value 可能失真，应回退 execution-based subgoals、process verifier 或 outcome-only reward。Credit estimator 只生成训练信号，不拥有任务正确性的最终裁决。

<!-- source-family:SF-2026-ARXIV-2607-13988 -->

### 多模态 Reward 需要按 Branch 与 Region 分配 Credit

joint audio-video diffusion 使用一个 global advantage，容易混合不一致目标、跨 modality gradient 和稀疏同步区域。条件分支可让各 reward channel 只为对应 modality/layer/region 提供 credit，cross-modal layers 保留共享梯度，region weight 表示 decision density，而不是让单一标量拥有全部目标。分权减少 gradient interference，却增加 reward calibration、routing 和 gradient surgery complexity，错误归因可能牺牲另一模态。指标冲突或路由不稳时，应回退 global reward 加 conservative KL、冻结受影响 branch，或分阶段训练后联合验收。exact-v1 只支持披露模型和 evaluator，不证明跨架构通用、无 reward hacking 或真实同步质量。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12480 -->

### 偏好目标位置与声学监督位置需要分开

当同一序列交替生成文字与声学 token，主要反馈又衡量文本语义时，把 preference loss 铺给所有位置会混合不同监督职责。一个条件分支让 GRPO likelihood 只读取 text tokens，同时用 all-token SFT 保留声学分布 anchor；这与前面的 modality branch 路由不同，分开的是偏好目标的支持集与保留原能力的监督位置。Loss mask 不会冻结共享参数，也不证明 audio 行为已被隔离，仍须同时验收语义、音色与表达质量；第33章拥有具体组优势更新，本节只界定目标与监督责任。

两类 loss 可固定混合，也可用归一 rollout reward variance、是否存在有效高奖励样本及 EMA 调节比例，减少单批抖动；这些是信号可用性的 proxy，不是 reward 真值或声学安全概率。`arXiv:2604.14932v1` 的 WavAlign 在 VITA/KimiAudio、13.5k 训练样本与作者 evaluator 下，scope×mix 消融支持局部选择，但 style 仍有相对 SFT 的退步。动态混合新增采样、SFT anchor 与系数状态成本，架构和评价差异不能合成通用声学稳定保证；反馈稀少、声学回归或系数漂移时，固定混合、分阶段训练或原 SFT 路线继续成立。

<!-- source-family:SF-2026-ARXIV-2604-14932 -->

固定混合或分阶段训练便于审计；若要让监督与强化的协调本身随训练改变，还可另维护一条持续更新的RL-only辅助base：主base混合SFT与RL梯度，两条路径共用adapter，而adapter除监督目标外再消费主路径与辅助路径的RL目标差。[受限双路径协调接口](https://arxiv.org/html/2509.06948v1)由此引入四份不同职责：主base交付候选能力，辅助base提出比较量，共享adapter改变两者的条件，冻结reference只约束KL，不能将辅助路径当固定老师或独立真值。目标差增大也可能因为辅助路径变差，须分别验主路径held-out质量、辅助基线及旧能力；单阶段不免遗忘，部分任务反退不由平均分抵消。原文当前主参数一步近似与算法持续辅助状态不同，有限惩罚也不等价已解双层最优，不把gain或所述annealing拼成唯一recipe/联合胜RL-only保证。教师轨迹制备、两路径采样与概率/梯度、SFT、reference、optimizer驻留、调参与评价全部付费；局部相对cold-start的时长/显存不授等质量净效率或跨硬件倍率。状态近似、比较基线、独立质量或总预算失配时，保留固定混合、可审计交替、普通SFT→RL与RL-only，而不由协调proxy自行批准能力提升。

<!-- source-family:SF-2025-ARXIV-2509-06948 -->

### Distillation Credit Horizon 要与 Sequence Reward 对齐

学生若在第一步选错单位，后续就在不同的前缀上继续。逐 token 模仿把这些前缀看成固定输入；若要减小完整序列相对教师的 KL，早期选择还会改变后来访问哪些前缀，不能只看当步。令 `d_t` 为同一学生前缀上已采 token 的教师减学生对数概率。[时间信用分支](https://arxiv.org/html/2609.16937v1#S3)用 `A_t=d_t+γ*d_(t+1)+…` 作蒸馏信号。两步分歧为 `(+1,−2)` 时，第一步只看本地是 `+1`，半折扣为零，全算则是 `−1`。这项变化只来自教师，并未读取真实任务结果。<!-- source-family:SF-2026-ARXIV-2609-16937 -->

另一步才接入终局核验。令 `m` 为同一回答各步 `|A_t|` 的均值，用 `A_t/(m+|A_t|)` 调节每个位置，整条全零时定义为零，再加上 `+1` 或 `−1` 的可验证奖励。教师项严格在 `(−1,1)` 之间，所以只能调节强弱，不会翻转任务标签给出的符号；若标签错，教师项也救不回来。这是代理更新，不是完整序列 KL 的精确梯度。长时域可能增加方差与归因误差，过强混合也可能掩盖局部学习。须保存教师、学生采样版本、折扣及混合规则；数学任务消融不给通用系数。环境奖励稀疏或归因不稳时，可用序列筛选、短时域、普通逐词蒸馏或独立核验。

还要分清**在哪一步教**与**在那一步教什么**。例如学生先用了错误的单位、后面三步都沿这个错误计算；把四处与教师的分歧都当独立错误，可能重复花计算教一个上游决定。可在同一学生前缀上只替换一个步骤，用成对的续写与同一终局验证器估计这次替换是否挽回结果，再把实际蒸馏监督留在原学生轨迹的相应状态，修好的分支仅提供位置证据。[CD-OPD 的定点对照](https://arxiv.org/html/2612.08461v1)用共享随机性减少成对估计噪声，并训练小读出器摊薄探测开销。它找到的是对所用替换、续写和验证器有效的候选位置，不是已证明的全局根因；多个错误相互依赖时，修任一步都可能不救终局。选择器迁移失败或任务缺可靠验证时，保多位置或全轨迹监督，并把校准与探测成本算回净预算。<!-- source-family:SF-2026-ARXIV-2612-08461 -->

### 在线 Credit 需要显式的时序状态

等到完整轨迹结束再更新容易重放；长轨迹与不完整观测下，反馈却可能迟到，保存历史也越来越贵。[一条流式路径](https://arxiv.org/html/2605.24709v1#S3)要区分三份状态。隐藏状态保留对过去观测的概括；RTRL 递推的是当前隐藏状态对循环参数的导数；资格迹（eligibility trace）再累计已算出的逐步梯度，供迟到的学习信号使用。用标量递推 `h_t=a*h_(t−1)+x_t` 看第二份状态，固定 `a` 时导数满足 `S_t=h_(t−1)+a*S_(t−1)`。只反传一步会漏掉第二项，保存 `S` 就不必每次从头重放。

“精确”有两道边界：这种对角循环层可高效维护循环参数的历史敏感度，但实测路径对深编码器只反传一步；若参数逐步改变，积累的是旧参数下的导数，也不等于用最新参数重放的结果。恢复与并行训练必须对齐各份状态及其版本；可重放时先与当前参数重算对照，短任务或漂移明显时保留整段更新。受测循环架构不支持把整网更新称为精确，也不推出大模型可照搬。

<!-- source-family:SF-2026-ARXIV-2605-24709 -->

#### Off-policy Action Credit 必须绑定 Behavior Policy 与 Decision State

完整 trajectory 由同一版 policy 生成时，return 与 action 的归属最清楚；但真实 VLA 数据常由旧 policy、人工接管和不同环境条件混合产生，直接把离线 advantage 当作当前 policy 的 on-policy credit，会把策略变化误算成动作质量。更完整的 transition identity 至少应包含 observation/action prefix、behavior-policy revision 与 action probability、critic revision、environment/task revision 以及 intervention state。数据采集端拥有 behavior facts，evaluator 只产生 action-level credit proposal，learner 才拥有参数更新的提交权。

importance correction 与 advantage weighting 能提高旧轨迹的利用率，却会引入高方差、support mismatch 和 critic bias；clip 或筛选能控制方差，也会丢弃稀有但关键的纠错动作。当前 policy 已明显离开 behavior support、概率不可恢复或人工动作没有可比较 propensity 时，应回退到新鲜 rollout、受控再采集或仅把样本用于监督学习，而不能给离线 credit 伪造精确归属。

<!-- SF-2026-ARXIV-2602-12691 -->

即使记录了behavior身份，若原决策还依赖未观测状态，直接在观测上套Bellman或增加policy容量，也不会自动识别干预后的value。一条受限连续动作分支先用reward proxy与过去的观测—动作proxy求条件moment中的Q/V bridge，再估value并在明确policy类内更新；policy改变时bridge也需重估，不能当固定critic免费求梯度。[必要识别接口](https://arxiv.org/html/2505.00304v1)以有效proxy、条件独立、completeness和桥存在所需正则为前提，另需函数类/可解性与行为—目标支持条件；有相关历史变量或更多数据不保证这些成立。其证据是低维合成及观测数据，后者测试value仍由同一OPE估计，不是随机干预outcome，更未验证LLM/RLHF日志。采集proxy、kernel/正则选择、每轮bridge与policy优化、独立outcome核验均付费；原文强无偏/rate口径不在此采用，条件不足或支持缺失时，保留可信行为策略、监督学习或受控再采集，不让优化后的高估值替不可识别日志签发改进。<!-- source-family:SF-2025-ARXIV-2505-00304 -->

数据支持也可以在动作的后果侧提出约束，而不只要求新policy贴近behavior的动作概率：先用离线转移训练分别读取下一状态与当前状态—动作的两个encoder，让共享decoder重建后果；再在数据状态附近的扰动人口上，将候选一步后果的density proxy作为Q目标之外的辅助偏好。这是一种“回到有数据支持的状态”的提议，不是已识别干预value或真实物理安全。[DASP的有限对照](https://arxiv.org/html/2505.00503v1)支持该训练/消费接口，但精确变分解释另需两个posterior的混合一致条件，逐样本近似与实用loss口径不自动闭合它；不能把代理称作无偏真实density或照录安全recipe。高密度也可能包含坏行为，模型在真实OOD处恰好最缺支持，Gaussian训练扰动不能覆盖所有可达状态；应分验任务return、支持恢复与独立危险事件，而不是把well-trained动作对random动作的proxy区分当安全证明。转移/密度模块、多Q、扰动和调参均付费，原模拟任务也有逐项反退；模型、支持或质量失配时保留behavior约束/原保守离线策略与受控再采集，不让高代理分批准在线探索。<!-- source-family:SF-2025-ARXIV-2505-00503 -->

## 行为控制的替代分支：权重更新与运行时干预

过程信用最终仍需某个 actuator 改变行为。持久参数更新适合稳定目标；运行时条件化、检索或 activation 编辑保留撤销通道。它们是不同成本与状态下的替代或组合分支，不是“更轻”就自动优于训练。

拿订单的比较问「为什么选 A 而不选 B」，若答案是「写出扣减后的库存和最低保留量」，每次把这条规则交给原模型，也可能改变行为。[一项提示与 DPO 的对照](https://arxiv.org/html/2606.24004v1#S5)先让模型从正反例提出文字规则，按语义去重、在留出对上验证，再按覆盖程度和准确性排序，编入系统提示。换掉提示就撤去了这份条件；既没有更新底座，也没有得到独立评分器。若评审只是偏爱长答案，规则同样可能把「写得更长」当偏好，须另用等长改写和真实任务核对。

这种选择能否胜过改权重？原文表 6 固定 Qwen2.5-32B-Instruct，随机取 20 对来提规则，另需验证和合成；DPO 用 1,000 对（Truthy-DPO 为 900 对）和一套 LoRA 配置。GLM-5.1 评出的提示对 DPO 胜率，在 Stack-Exchange 为 0.83，在 HH-Helpful 为 0.58，后者的区间 `[0.48,0.67]` 包含平手。七集宏平均 0.75 还用了各集事后选出的最佳提案模型，PsyCoPref 只统计约三成可解析裁决。这不是事先选定一套提示流程、配平总费用后的真人偏好比较，也不能把差距全归于需求是否集中。规则集中且常改时，可先固定提案者，在新订单上与人工提示、独立调过的训练策略比较，计入提炼、验证与每次请求的上下文成本；需求异质或优势不稳时保留原方案。如何区分改写和挑选的收益，见[第 74 章](../part-07-agent/74-prompt.md#文字反馈与候选选择是不同收益来源)。

### 从持久权重更新到条件化 Activation Intervention

持久权重的更新也可缩到跨语言的局部接口，而非直接放大同一 activation：由 harmful/harmless probe 选择稀疏 MLP 位置，在低资源语言输入上拟合目标 anchor，同时对 safe-input 响应加入软平方 penalty 与 regularizer；对该线性二次目标白化、截断 SVD 再反白化，得到低秩更新。[受限跨语分支](https://arxiv.org/html/2602.22554v1)解的是这个线性 surrogate，不是整个非线性模型的 safety 优化；post-activation target 与 pre-activation 线性代理不能忽略激活导数而宣称精确，utility penalty 更不是 hard nullspace 保证。稀疏定位、English anchor 和翻译人口都是假设/校准选择，Jaccard 重叠不认证普适因果 safety basis。所测语言有 unsafe 数增多，模型 utility 也会退，单独 anchor/regularizer 与组合的反侧须一起看。捕获、求解、merge 与跨语审校均有成本，翻译器和同一 Guard judge 的标签不等独立安全真值；改变 weights 后须重做语言/utility/攻击切片验收，失配时保留原 safety training、小幅可撤销 steering 或关闭更新，不由“training-free”误称权重未变或安全无损。<!-- source-family:SF-2026-ARXIV-2602-22554 -->

跨模态失效还可能来自控制坐标本身带着 modality 偏移，而不只缺少更强拒绝方向。可先用 neutral 图像均值校准待投影 activation 的模态偏移，再用文本 refusal 方向，在单侧 ReLU gate 下按当前激活到校准 centroid 的距离调节首生成 token 干预，而非对全部请求固定加向量。[受限 MLLM 对照](https://arxiv.org/html/2606.31876v1)的 gate 只是不动被估为安全的状态，不保证真实 safe 永不误拒，几何球也不认证训练支持或安全 trust region；Qwen3.5 的 MMMU 50.8→38.2、Pro 35.6→24.5 是明显 utility 回退，不能用跨模型平均掩盖。neutral 人口、方向/层/剂量校准与 runtime 干预均计费；modality 漂移、误拒或能力回归时，保留原 checkpoint、更窄 steering 与独立安全 gate，不让更低攻击成功率单独批准部署。<!-- source-family:SF-2026-ARXIV-2606-31876 -->

RLHF/DPO 把偏好持久写入 weights，适合需要稳定行为变化的部署；dense representation steering 或 static
SAE direction 则更易撤销，却容易对所有 prompt 和 token 使用同一方向。当偏好只在某类输入 feature 与
当前激活状态下相关时，可以把控制再拆成两层：offline 从 preference triples 建立 prompt-feature 到
output-feature 的稀疏 conditional map，runtime 只对当前 prompt 选中的、且当前 token 已激活的 residual
features 做有界修改。

```text
preference data + input/output feature dictionaries
→ versioned sparse conditional map
→ prompt gate
→ token-active residual intervention
→ unchanged base weights
```

它换来可撤销、较轻的行为控制，也新增双 SAE 与 map 的版本耦合、每 token encode/edit/decode、rare-gate
噪声、feature co-activation 污染和 bypass surface。Feature label 不是因果语义，judge preference 也可能只
奖励 style。没有稳定 feature basis、需要持久 alignment 或 runtime overhead 敏感时，权重更新仍合理；这类
intervention 只能是 policy 下的 actuator，不能替代 safety training、access control 或独立 Evaluation。

同一种稀疏干预用于Reward Model时，目标不是让policy说出某类内容，而是减小评分器对受控表面变化的响应。一条分支对词义尽量相同、仅格式不同的成对回答，比较非special-token平均SAE特征的变化，以跨样本变化强度和稳定性提出少量候选坐标；部署再将这些坐标归零后重建hidden state。配对改写和feature标签都不是真值，完整重建还会引入SAE自身的误差，而不只是减去所选方向。因此要先在具体Reward Model上分别检查重建误差、原reward变化和稀疏度，再验证格式敏感性及内容评价；从base model取得的dictionary不能自动获得新评分器的功能兼容资格。<!-- source-family:SF-2026-ARXIV-2603-12795 -->

共享dictionary和坐标也不等于共享干预权限：[SteerRM的有限跨模型对照](https://arxiv.org/html/2603.12795v1)中，同一feature集合可以改善格式混杂的Hard排名，却同时损伤Normal及平均分，部分本地设置亦退步。不能用Hard收益证明一般语义、安全或下游RL偏好已保持，更不能把一次dense方向失败写成稀疏分解必然更好。Probe合成与审核、SAE预训练/编码/重建、选层选坐标和每个目标评分器的独立内容回归都计费；漂移、误删结构信号或总费用不合算时，保留原评分器、可核偏好对、后验校准与重训分支，不让“权重不更新”替代行为验收。<!-- source-family:SF-2026-ARXIV-2603-12795 -->

没有可兼容的SAE时，也可直接在原生neuron坐标上提出受限干预：以开发集上末token激活与预定义格式统计的rank相关筛选正负两端坐标，再把所选激活替换为该坐标的参考median，而非全部归零或重建整份hidden state。这省去dictionary训练与重建误差，却把模型/层/位置、参考分布和联合选k变成新的版本状态；相关性筛选不识别唯一bias mediator，median替换也可能同时改动内容信号。[CIRM的有限对照](https://arxiv.org/html/2604.27495v1#S3)存在RM切片及下游评价反退，不能让少量编辑或更小RM与70B的局部可比结果代签无损内容与安全。开发集标签、激活采集、超参搜索、annotation及下游训练回归都计费，评分器排序和实际policy结果分开验收；分布漂移、内容回归或预算不通过时，保留原RM、可信偏好对与后验校准/重训分支，不因不更新权重就批准部署。<!-- source-family:SF-2026-ARXIV-2604-27495 -->

运行时activation干预还要先检查偏好方向与其他特征的几何关系。若一个宏方向同时承载activation norm或无关概念，沿它加减可能混合目标与副作用；可分离时，宏方向反而能比稀疏微方向更完整地改变目标。条件分支因此先比较宏方向与SAE微特征的可分离性，再在同一问卷/输出合同下分别验收行为变化和原能力，不把“稀疏”当作一律更安全。probe的可读出性不等干预因果，干预改变回答也不等真实道德属性得到认证。<!-- source-family:SF-2026-ARXIV-2601-05437 -->

[两英语7–8B模型的受限观察](https://arxiv.org/html/2601.05437v1)中，norm纠缠的模型微方向更有效，可分离的模型宏方向更强；base与aligned差异未单独隔离，不能唯一归因于RLHF。微干预的MMLU下降达4.3/4.9点，与“无显著能力损失”的宣传并列保留；additive公式、clamp叙述及剂量描述也不能拼成已验证的执行配方。该路线新增SAE/方向校准与副作用评价成本，不授生产安全、refusal或跨文化保证；geometry不清、能力回归或剂量身份不稳时，保留冻结权重偏好、保守宏干预与独立guardrail。

对比方向的producer还可以来自推理trace中的局部行为模式：按CoT是否出现caution构造激活对比，再沿差均值方向干预后续生成，或在有梯度权限下优化输入prompt。[受限caution分支](https://arxiv.org/html/2507.03167v1#S3)分开内部activation写权与prompt优化权，文本模式只是选样条件，不等模型唯一拒绝位置或真实安全意图。应绑定trace来源、分组/筛样、checkpoint、层和幅度，并分别核原问题与迁移输入；预筛116个低分样本的攻击结果不是全分布发生率。该v1没有系统测一般能力，当前官方摘要又明确警示off-target退化，不能由可撤销注入批准无损防御。全部trace生成/手工分类、方向校准、梯度搜索、长CoT与独立行为回归均付费；模式、权限或非目标能力失配时，关闭注入、保原权重级安全训练与外部guardrail，不让一条可操纵路径替代整体安全验收。
<!-- source-family:SF-2025-ARXIV-2507-03167 -->

在部署这个 actuator 之前，还要区分“某个特征可被 probe 读出”和“沿模型自己的输出通道推动该特征能改变答案”。中间层的任意线性分类器可能已能区分目标，但同一层的 residual state 经最终 normalization 与 unembedding 后未必把目标 token 排到前面；沿均值差方向加激活，也未必经过后续层仍朝目标输出移动。因而选层不能只凭 probe accuracy 或“取中间层”的习惯：在冻结模型、tokenizer、目标概念和具体干预方向后，可比较逐层输出投影、实际注入后的目标概率变化及非目标行为回归，再为该版本选择有界层和幅度。前者只是候选 sensor，后两者才是干预效果与副作用证据。<!-- source-family:SF-2026-ARXIV-2604-15557 -->

输出对齐诊断省去盲目尝试全部层，却依赖目标 token 的定义与该模型的输出 head；单 token 题上的相关性不是多 token 概念、未知输入或生产安全的因果保证。Probe 可读而干预无效时应回退另选层/方向、训练可用 actuator，或直接采用权重级后训练；目标分布漂移、非目标能力受损或没有独立行为 Gate 时不能让诊断器自行拥有发布权。这样也保留了早层表征可能“有信息但尚未按输出方向表达”的解释，而不把低 logit-lens 分数误写成模型完全不知道该概念。

同一方向还可以成为参数训练的目标，而不只运行时加向量：从safe/unsafe anchors的激活差提出refusal轴，按当前样本在该轴的投影设目标，让选定参数层学习接近它，并周期重估方向。[ACTOR的受限分支](https://arxiv.org/html/2507.04250v1#S3)把选层/轴的测量与实际权重更新分开，相关的较小shift也不等逐样本最小充分或唯一拒绝电路；层范围与target是否detach未齐时，不补完整可执行loss。应绑定anchors、axis/层、投影目标、强度与重估时钟，更新后另验有害拒绝、无害过拒和原能力。有限模型中高alpha可迅速伤安全，MTBench/MMLU亦有反退，目标轴不授无害更新。全部anchor/方向采集、选层搜索、reference造数、训练及新旧攻击回归都付费；轴、训练人口或非目标行为失配时，保原权重、较小有界干预/可信SFT与独立guardrail，不由局部投影改善替安全发布签字。
<!-- source-family:SF-2025-ARXIV-2507-04250 -->

实际注入有效之后，还要把三种行为性质分账：目标效果、与目标相关但应保持的控制性质，以及同一控制性质在输入分布变化后的保持。例如减少无害问题的过度拒绝，不应同时增加有害问题的服从；在普通有害问题上仍能拒绝，也不证明附加误导前缀后仍能拒绝。无关知识或流畅度回归是另一条检查轴，不能替代这种相关控制测试；目标效果能迁移到新输入，同样不认证相关控制在新输入上保持。方向、层、幅度与选择所用的验证人口应冻结，再对每一性质分别比较未干预基线。<!-- source-family:SF-2026-ARXIV-2602-06256 -->

这会增加相关控制、分布变化与judge校准的评价成本，也可能暴露同一方向在不同性质之间的冲突。[有限英语模型与静态前缀对照](https://arxiv.org/html/2602.06256v1)支持“ID控制保留不等于OOD控制保留”这一验收边界，不证明所有干预必然失败、局部激活投影具有唯一因果解释或覆盖了开放攻击。控制切片退步、judge失配或没有预算验证变化后输入时，应限制幅度或关闭该干预，必要时回到权重级后训练与独立安全评价；可撤销只是控制方式，不是行为安全证书。

选定干预方向仍不等于选定施加量：同一前向内，当前层的 feature error 会经后续层传播，使一次性的静态 steering 在不同激活状态下偏离目标。另一条可撤销路径是在代表激活附近离线估计按层传输的局部 Jacobian，为指定 feature、setpoint 与控制代价求固定的 Riccati gain；runtime 读取当前层 feature error，再施加对应反馈，base weights 不变。这里的控制 horizon 是网络层深，不是对未来自回归 token 内容的最优规划；离线模型、feature basis、setpoint 和 gain 必须作为同一版本化 actuator 验收，也不取得 safety policy authority。

固定 gain 避免逐 token 重解控制问题，却引入离线线性化与校准、gain 驻留、每 token 额外计算及局部模型漂移的代价。Feature setpoint 并非语义真值，局部 remainder 条件也不能认证开放输入；受测 toxicity 改善须与 PPL、MMLU、throughput 和未知触发器回归同看，作者 Gemma 切片的 PPL 就从 8.95 升到 12.26。离开已校准的激活区域或不能承担在线成本时，回退小幅静态 steering 或权重级后训练，并由独立行为 Gate 决定是否采用，而不是把反馈器当通用安全保证。

<!-- source-family:SF-2026-ARXIV-2604-19018 -->

当前激活附近的方向也可以从正负样本分布构造，而不先给一个固定线性方向或反馈gain：将同层激活投到参考球面，用正负样本的geodesic cost求离散熵正则coupling，再按query重算两侧加权切向方向，走有限步后恢复原范数。[受限条件steering分支](https://arxiv.org/html/2607.10517v1#S4)还另用负样本kNN距离抑制远离支持域的输入；softmax权重和query自适应本身不会保证OOD自动零干预。这里实际算法将方向归一，并用query gate改变总步长，不能直接继承原概率流的速度、时间边际或严格最优bridge保证；球面/核近似也不是已验真实语义流形。有限实验中更强gate放行提高目标读数却可严重伤GSM8K，PPL/信息量/多样性与不同judge亦有反侧，不能用一个truthfulness乘积代安全。正负激活、球半径/层、coupling和gate须同版本保存，全部采样/拟合、样本驻留、query检索与多步切向计算及独立非目标回归均付费；支持域、数值退化或净质量失配时，保原模型、较小静态/条件干预与权重级后训练，不由可撤销、球面保范数或最优运输名称批准无损对齐和部署安全。

<!-- source-family:SF-2026-ARXIV-2607-10517 -->

即使单个 feature intervention 可解释，多个方向也不能默认线性叠加。稀疏字典中的 feature 往往非正交，ReLU 截断又会让连续 steering 沿锥边界积累；分别有效的方向共同施加时，可能出现目标相互抵消、无关 feature 被激活或更新幅度的单向 ratchet。组合控制因此要把 feature set、系数、顺序与 residual checkpoint 作为一个整体 artifact，先做 joint intervention 与未目标行为回归，再决定是否提升为 runtime policy。它用更细的可撤销控制换组合搜索、共激活污染和字典漂移；组合证据不足时回退单方向、较小幅度或权重级后训练。exact-v1 的理论使用随机过完备字典，实验使用 CLEVR 结构化语义 feature；它不证明 SAE 坐标是普适因果 basis，也不证明真实偏好空间遵循同一坍塌阈值。

<!-- source-family:SF-2026-ARXIV-2605-05223 -->

### Alignment Actuator 可以从参数更新迁到运行时状态

offline preference training 把行为写入权重，适合稳定目标，却难以针对请求快速刷新。RAG-Pref 把 preferred 与
dispreferred evidence 在推理时检索出来，形成 contrastive alignment signal；retriever 只拥有本次 steering proposal，
安全 policy 与最终 evaluator 仍决定是否提交回答。它提高可更新性，也引入检索污染、对抗文档、延迟与 refusal 误触发；
证据缺失或检索失校准时，应回退冻结权重策略、确定性 guardrail 或人工升级。论文结果不证明未测攻击下的生产安全。

<!-- source-family:SF-2026-ARXIV-2605-11217 -->

更进一步，独立 value module 可以通过 bridge tokens 把 value state 注入 backbone，而不修改全部主模型参数。价值模块
拥有可刷新的偏好表示，bridge 只传递条件，backbone 生成候选；这降低重训练范围，却增加约 50% 的作者设置 latency、
单维 value 表达限制与文化偏差。目标稳定或在线成本敏感时，直接 SFT/RLHF 仍更合理；现有证据只覆盖四个 backbones、
公开 safety data 与三次随机种子。

<!-- source-family:SF-2026-ARXIV-2605-11712 -->

## Policy 变化以后，奖励尺子怎样跟踪

现在重新看闭环：同一份偏好集上的排序误差，并不决定当前 policy 会利用哪种误差。评分器的消费人口、主动采样与刷新版本必须一起检查，才知道应换数据、换尺子还是暂停更新。

### Reward Model 也有 Policy-relative State

排序正确率把偏好对等权计数，policy-gradient 实际消费的却是相对当前策略期望的奖励优势，并受答案生成概率影响。在一个受限 softmax 坐标模型中，更新含 `pi(y)·[r_proxy(y)−E_pi r_proxy]`：错排的 rejected 若仍低于当前代理奖励均值，未必吸引更新；较常见的中等质量答案若获得略高于均值的奖励，却可能先吸走概率，使稀有最优答案更难被探索。选择 RM 时因此应冻结初始 policy 与候选分布，并列 pairwise accuracy、按当前 policy 估计的 harm-aware 错误切片和独立后训 outcome，不能用一个模型无关排行榜代替训练验收。

例如，三种回答的概率是 `(0.01, 0.89, 0.10)`，代理奖励是 `(2, 1, 0)`。均值是 0.91，前两个 logit 的上升方向分量分别是 `0.01 × 1.09 = 0.0109` 和 `0.89 × 0.09 = 0.0801`。只做一次同学习率的小步梯度上升，第一个 logit 虽然也涨，它相对第二个的差却缩小了，第一与第二的概率比随之下降。这是独立 logit、只优化期望奖励的算例，不是带共享参数、KL 和裁剪的实际更新。

这种分账增加 on-policy 采样、likelihood 和独立 outcome 成本；它不是鼓励故意错奖的配方。[原始研究](https://arxiv.org/pdf/2604.25872v1)的停滞定理依赖线性 softmax、正交特征与 exact-gradient flow，正内积特征还可改变结论方向；四个小 policy 上 HAcc 与后训收益的相关仍弱、部分为负，主实验所谓真值又是另一 RM 的代理而非人类效用。无法取得独立 outcome 或分布不稳定时，pairwise ranking 仍是廉价筛选，只能报告该偏好集上的拟合，不能取得安全或真实效用 authority。<!-- source-family:SF-2026-ARXIV-2604-25872 -->

当比较数据没有覆盖当前策略可能进入的方向时，仅提高已有偏好对上的拟合，并不能保证后续更新可靠。一条[主动比较与保守改进分支](https://arxiv.org/html/2511.12867v1#Sx3.SSx1)用历史回答对的固定特征差构造协方差，选择在其逆度量下仍未充分覆盖的 enhancer 策略，再让它与当前 reference 在同题上生成回答对，取得外部偏好并累积数据。随后不只选一个最佳拟合 RM，而保留 likelihood 接近最优的一组 RM；policy 最大化其中最坏 RM 所给的、相对 reference 的期望奖励差，更新后再将 policy 作为下一轮 reference。探索者提出要问的比较，偏好来源给标签，RM 集合表达该模型类中的未确定性，三者不互相取得真实价值判断权；一份轨迹级比较也不会因采用 token-level RM 就成为每个 token 的真实 credit。

这份保守性有明确前提：reference 必须在可行策略类内、真实 RM 必须仍在集合中，并且 max-min 真正求解；此时 reference 自身的差额为零，最优最坏差额非负，才推出对该真实 RM 的相对收益不下降。这不是严格改善、末轮最优或人类效用保证。将集合约束改成 likelihood 惩罚、有限交替更新神经 policy/RM 并加 clipping，是另一份近似实现，不能自动继承集合覆盖或累计 regret 界；原公开证明所写的全 RM 统一界还有固定比较下线性增长的反例，不能替实现作高概率担保。有限多轮偏好训练的平均收益伴随任务及迭代反退，GPT-4 代理标签、候选/训练预算和调参选择也不能从结果中消失。全部候选/SFT、reference/enhancer rollout、偏好判分与重判、RM/特征驻留、协方差和历史比较、交替优化及独立原能力/真实偏好回归都计费。支持域、标签、集合或 solver 资格不成立，或净效用回归时，保留原已验 policy、可信比较数据与较保守的固定 RM/SFT 路径，不让主动探索或更高代理奖励自行批准真实改进、无 hacking 或免费自举。<!-- source-family:SF-2025-ARXIV-2511-12867 -->

若已有多个冻结 RM，还可以先在每条回答上处理分歧，再把一个标量交给选择器或优化器。[逐回答集成的受限对照](https://arxiv.org/html/2310.02743v1#S3)用各成员分数的均值、最小值，或均值减去 `λ` 倍成员方差；BoN 用它重排候选，PPO 用它作奖励。逐回答取最小得到的 `E_pi[min_i r_i]` 不大于 `min_i E_pi[r_i]`，一般不相等：不同回答可能由不同成员给最低分，不能沿用前面先按策略求期望的保守改进保证。方差项约束的是成员分歧，PPO 的 `β·KL` 约束的是策略偏离 reference，两者不能互代。原实验用同一数据与超参数、不同种子训练成员；同一个合成 gold RM 既生成偏好又评价结果，成员一致也可能共同错。25% 标签加噪时，44M RM 的 BoN 均值聚合仍出现 gold 分数回落；PPO 的两种保守聚合在零 KL 时也未消除回落。比较须单列多成员训练和逐回答打分、候选生成或 PPO rollout，以及独立效用回归的费用；分歧或净效用不合格时，保留已校准的固定 RM、较保守的策略更新和独立评价，不以集成内一致取代外部验收。<!-- source-family:SF-2023-ARXIV-2310-02743 -->

另一种选反馈口是先找reward与当前policy最不一致的同题样本组：将组内奖励和log-policy分别标准化，以差异及排序agreement筛选，再向外部来源请求标签并更新RM/策略。[SHF-CAS的有限分支](https://arxiv.org/html/2512.09212v1#S3)把“哪里值得问”与“谁给正确答案”分开，低agreement可暴露冲突却不证明哪方有错，高agreement也可共同错；标准化不能补零variance、长度或reference/beta口径。应保存采样policy、组大小、评分/概率身份、筛选阈值和真实标签权限，原人为偏置覆盖、单轮无限feedback预算不认证有限预算label效率或普遍最优query。外部RM/GPT代理和训练/评价共源限制真实偏好/安全结论，局部指标反退须保留。全部组采样/logprob、筛选与外部标注、RM/PPO重训和独立人类/原能力回归均计费；冲突支持、标签或净收益不合时，保可信普通比较、固定RM/较保守SFT与独立反馈，不把差异分数当真实缺知识、自动纠错或安全权。<!-- source-family:SF-2025-ARXIV-2512-09212 -->

分布约束还可放在奖励模型的表示空间，而不只限制policy逐token偏离reference：先用带信息瓶颈的reward encoder得到latent，再以SFT回答的均值/协方差作参照，对RL回答的Mahalanobis偏离加惩罚。[InfoRM扩展中的IBL分支](https://arxiv.org/html/2510.13694v1)改变的是约束对象，不是再次发明2024年的IB reward模型，也不是对reward参数做Gaussian posterior推断。Latent偏离可提出过优化告警，却可能将有益新答案当离群、让旧盲点保持在参照内；Gaussian/协方差与chi-square阈值的统计条件不能由有限tSNE或更紧分布认证。应绑定RM encoder/head、SFT参照人口、统计量/强度与policy更新版本，分验token探索、latent偏离和独立真实效用。作者没有gold score，GPT4换序winrate和按既定hacking准则判分仍是代理；harmless切片残留退化不被helpful改善抹去。SFT/RM/参照拟合、每条回答额外编码、全部RL与独立评价均计费；参照、标签或任务效用失配时，保可信偏好、原token-KL/较保守更新与外部行为审计，不由较小IB偏离批准真实人类奖励、hacking消失或任意探索安全。

<!-- source-family:SF-2025-ARXIV-2510-13694 -->

固定 scalar 或 rubric 还会在 policy 分布改变后失效。把 criteria 表为版本化 Reward DAG，允许设计器依据 on-policy response 与 node-level trace 提出节点/边更新，可以定位 coverage 与 reliability 的变化；但设计器不是 truth owner，自演化也会制造新的 reward hacking。任何 graph mutation 都必须经过 held-out、人类或确定性 verifier 的 promotion gate，并保留旧 rubric 作为可回滚基线。

不重训原Reward Model时，还可把新暴露的偏差维护为独立负判据：从多个on-policy group提出行为，去重后加入active buffer，由另一judge逐rollout核查；异步更新在下一批生效，主RM仍提供原质量信号。[Dynalize的受限对照](https://arxiv.org/html/2610.26496v1#S3)用这条分支缓解局部proxy drift，但按当前batch未触发就退休不证明漏洞消失，反复出现的风格也未必是单回答错误。重训已知偏差或改多轮仍可暴露新模式，不能据此宣布所有RM或多轮训练无效。Proposal、去重、全部judge、buffer维护和独立质量回归均付费；同源评估与有限人口不授真实安全，未显露漏洞亦不可预防。判据误罚、域移或独立质量退化时保留冻结RM、可信人工rubric、旧版本与暂停训练，不让自动新增判据取得质量真值或发布权。<!-- source-family:SF-2026-ARXIV-2610-26496 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-08703:start -->
开放式任务还可能要求 reward contract 随失败证据演进。冻结 Reward Model 在目标稳定时最易校准；当视觉编辑等任务不断暴露新的判据和工具缺口时，orchestrator 可以依据失败轨迹提出 skill/tool library 与验证 rubric 的版本变更，但 subagent 只执行冻结版本，独立 validation Gate 才拥有提交权。这样把“自我改进”拆成 proposal、execution 和 promotion 三种责任，避免同一个模型既生成规则又宣布自己通过。

自演化 reward path 会引入同源自评、library 膨胀、小验证集过拟合和版本漂移；当前证据还依赖专有 orchestrator、单一图像编辑领域与有限 validation。无法提供独立 held-out evidence、工具身份不稳定或更新频率低时，应回退冻结 Reward Model、人工 rubric 和阶段性离线更新。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-08703:end -->

<!-- source-family:SF-2026-ARXIV-2609-12459 -->

冻结 RM 把 reward interface 固定下来，最容易部署和复现；policy 持续更新后却可能进入 RM 未覆盖的
representation region。周期性全量 retraining 能跟随 drift，但成本高且同时移动 feature space。一条实验性
中间分支冻结 RM backbone，只让 policy hidden state 经 cross-attention 影响 reward head，并随 policy step
更新小型 head：

```text
trajectory + policy representation/version
→ frozen semantic RM backbone
→ policy-conditioned reward head
→ reward + RM-head version
```

这把 reward 从无状态 scalar service 变成与 policy coordinate 绑定的 measurement state，新增 hidden-space
compatibility、representation privacy、version skew 和 policy/RM co-adaptation。冻结 RM 在 auditability、
低频 policy 更新或跨模型复用优先时仍合理；只有 drift 能被独立评估、head update 有 held-out gate 时才值得
动态追踪。作者 benchmark 不能证明 co-adaptation 已消除 reward hacking。

条件化reward也可以读取整组候选的视觉capability表示与显式归一化训练iteration，再用FiLM调节评分头，而不直接消费policy hidden state。[受限图像偏好分支](https://arxiv.org/html/2606.14657v1#S3.SS4)把少量人工pair与无标签rollout联合训练，以组内spread及其相对旧RM的比例提出适配压力；group组成、iteration归一规则和旧RM因而都是测量身份，不是天然客观质量。把分数乘正常数就能增spread而不改任何错排，固定图像只改iteration后更分散也不能自行验证校准；log形式与softpenalty同样不是hard上界。应独立测同支持pair正确率、各维偏好、held-out真实效用和后训回归，保留原RM及旧人口，不由新spread替它们签字。新旧数据/参考梯度、双维标注、candidate生成、全部rollout与两阶段训练都付费；参考batch梯度正交不保Adam有限更新或全人口不遗忘。条件支持、分母或质量失配时，回冻结已验RM、可信pair/人工rubric与暂停适配，不让较高能力标签、较晚iteration或局部胜率批准跨组绝对reward、消除hacking和普遍优化收益。
<!-- source-family:SF-2026-ARXIV-2606-14657 -->

### Reward Model 误差必须在 Deployment Policy 下结算

假设一百份候选里只有一份用流畅的解释掩盖了库存算错，评分器恰好只错在这类回答上。若策略更新后每两次就生成一次这种回答，逐条评分规则完全没变，错判率却能从 1% 升到 50%。这里改变的是各类回答被看到的频率。回测旧候选仍会报 1%，也就解释不了新策略为何在真实任务上退步。

评估应同时保留训练分布上的预测误差，并在奖励优化改变后的部署分布上比较策略价值。上例只算了错判频率；要算价值差，还要知道错一次损失多少、和哪条策略比较。这样能发现“验证集准确但被 policy 放大”的误差，代价是需要 on-policy 或可信 importance weighting，且估计方差更高。policy 变化很小、支持集充分时，传统 held-out 误差仍有价值。该分析说明测量缺口，不自动给出一个无偏的真实人类价值估计器。

<!-- source-family:SF-2026-ARXIV-2605-24749 -->

修复这种人口失配也可以改变Reward Model的训练候选，而不只重测误差：先在reference与人工构造的perturbed候选上训练评分器，随后用当前policy真实生成替换perturbed候选，再交替更新评分器与policy。一条[有限图像编辑分支](https://arxiv.org/html/2602.17558v1#S4.SS3)观察到简单扰动与policy组合编辑的支持不同；候选换代因此应记录policy/RM revision、样本来源与每轮训练角色，不能把旧评分器的准确率直接移交给新policy。它仍规定reference总优于候选，训练reward包含此排序和格式要求；MLLM过滤与标注不会证明该关系对所有policy生成都真，也不把生成的审美metric变成人类价值。Qwen2.5-VL-7B双模型与GLM-4.5V注评共享、10k扰动/额外5k候选及300自建测试/400无同类instruction目标的MIT图像只支持局部比较，perturbed-only与policy-guided的结果不授跨任务保证；GPU、precision与完整训练预算未披露。额外policy rollout、metric生成、RM重训与交替policy训练都付费；候选确可能优于reference、共同judge盲点、独立偏好或预算回归时，冻结换代、保留原RM与可核偏好/reranking，不靠持续交替优化自己的分数宣布真实效用改善。<!-- source-family:SF-2026-ARXIV-2602-17558 -->

改变 reward instrument 与更新 policy 也可以分阶段持有不同参数权限。对生成模型的一条受限路线先冻结 generator，仅在其样本上学习评分器的 text-condition direction；将正反方向归一化并外推形成新评分条件后，再冻结这个条件、更新 generator。它试图调整 proxy 的选择偏向，却没有恢复真实人类价值的权限，第二阶段的新人口仍须独立评价；one-step 重建对象也不等于部署完整采样。[有限图像偏好对照](https://arxiv.org/html/2512.24146v1)并非所有指标都更好，局部多样性切片不保证任意 mode coverage。额外评分条件训练、generator 更新、判定器和盲评均付费，不能只用最后阶段步数称总预算更低；评分条件失配、模型改版或独立质量回归时冻结更新，回原 evaluator、可核偏好或保守 reranking，而不是继续优化自身改写的分数。<!-- source-family:SF-2026-ARXIV-2512-24146 -->

### 在线反馈的采样预算应由 Epistemic Uncertainty 驱动

静态离线 preference pairs 易复现、审核成本可控，在 policy 变化小或人类反馈昂贵时仍合理；但 policy
持续更新后，旧 pairs 会偏离当前 response distribution。简单周期刷新能改善 on-policy coverage，却仍把
预算平均花在模型已确定的比较上。

更有信息效率的路线是在当前 policy 产生候选后，用 reward ensemble、posterior 或其他可校准方法估计
epistemic uncertainty，只把高不确定 pair 送去人类/可信 oracle，再增量更新 Reward Model 与 policy：

```text
current policy candidates
→ uncertainty-calibrated pair selection
→ authoritative preference acquisition
→ versioned RM update
→ policy update and held-out audit
```

这把 feedback selection 本身变成 policy state，必须记录 selector、calibration、population 与拒绝策略。
模型分歧也可能来自不可消除的噪声；反过来，所有成员都按同一规则给长答案加分时，这个共同偏差并不会增大成员间的分差。若 selector 只挑“模型觉得困难”的
样本，还会遗漏未知未知与少数群体。因此需要随机 audit slice、覆盖 guardrail 和独立 evaluator。静态数据
在监管复现、低漂移任务和 calibration 不可信时继续成立。

Reward interface 也可以从静态 scalar judge 演进为 policy-conditioned reasoning judge：让 judge 观察当前
policy 的对象、分步检查等价性或结构约束，再输出 preference。它能减少字符串匹配对数学/结构对象的误拒，
却让 judge 与 policy 更容易共同适应；teacher/judge revision、表达 canonicalization 和 human calibration
必须进入 evaluation contract，不能把 generative judge 当成 truth oracle。

### 反馈预算必须绑定样本粒度与可观测不确定性

对每条 trajectory 都请求同等反馈，最易复现且不依赖 selector；反馈昂贵或环境长尾后，平均分配会把预算浪费在已确定样本上。选择性反馈把 trajectory-level uncertainty、状态覆盖和 verifier availability 交给 acquisition owner，只有高信息样本进入人类或高成本 judge；收益是提高单位反馈的信息量，代价是 selector bias、未知未知与覆盖盲区。必须保留随机 audit slice 与 coverage floor；无法校准不确定性时回退均匀采样。

<!-- source-family:SF-2026-ARXIV-2605-19447 -->
exact-v1 §3 描述 selective-feedback 机制，§4 只在 ALFWorld/WebShop 验证，Appendix C 的条件不支持开放域长期工作流外推。

选择器也可以控制合成监督的位置，而不直接查询更多人类标签：每轮用当前 Reward Model 的 chosen/rejected margin，把固定增广预算更多分配给绝对 margin 小的原偏好对，再改写两侧文本并保留原对训练下一轮。[margin-aware 增广](https://arxiv.org/html/2602.17658v1)中的新 pair 继承原排序假设，不因此成为新增人类 truth；大幅错排的负 margin 也可能因绝对值大而被少选。在线性 Bradley–Terry 分析中，小 margin 只增大 logistic 曲率标量，还需增广 feature covariance 在原任务各方向有支撑、两分布 margin 分离及相应系数条件，才能得到平均 Hessian 的 PSD 下界；这不证明 condition number 改善、任意神经 RM 更稳或覆盖所有困难样本。DeBERTa-v3、T5 改写与小型 policy/judge 的有限对照没有独立验证所有改写的偏好保真，PKU test 不可用时退用 train 的设置还限制泛化评价。逐轮评分、生成和重训另付费用，匹配 epoch/学习率不等总生成 token 或墙钟等预算。方向支持、标签保真或预算不可靠时，保留原人类偏好对、均匀增广/随机 audit 与独立 held-out 评价，不让 synthetic margin 给下游 policy 自授质量或安全。<!-- source-family:SF-2026-ARXIV-2602-17658 -->

进一步地，多轮任务不能只保存一个 scalar reward。若更新依赖不可见的中间判断，credit owner 应维护显式 belief state，记录每一步可观察证据、belief revision 与最终 outcome，使 reward 能回溯到改变决策的 evidence。它改善长程 credit，却新增 belief model 偏差、状态膨胀与错误归因；终局可直接验证的短任务仍应使用简单 outcome reward。

<!-- source-family:SF-2026-ARXIV-2605-20061 -->
exact-v1 §3 给出 belief-based credit，§4 与 Appendix C 只证明作者环境中的归因改善，不证明 belief state 等于真实因果状态。

#### 优化单元必须匹配可观测 Outcome 的粒度

逐候选反馈只有在每个候选都被独立展示并产生 outcome 时才成立。若系统先生成一组候选、再由 filter/ranker 只曝光其中一部分，未曝光项没有可观察结果；为它们补 item-level 正负标签会把选择偏差伪装成监督。更诚实的更新单元是绑定 generator、filter/ranker、exposure log 与 outcome window 的完整候选集合，并且只在集合中至少一项真实曝光后，才消费 set-level outcome。Generator 提出集合，ranker 决定曝光，日志系统拥有 exposure/click 事实，learner 只能在这个可观测边界内更新；click 仍不拥有质量、安全或 release 判断。

Set-level feedback 避免伪造隐藏标签，却牺牲集合内部 attribution，并可能继承 ranker bias、位置效应和活跃用户偏差。Rolling-window 更新能追踪近期行为，也会增加 policy-ranker co-adaptation、版本漂移与反馈回路；因此 identity 还要保存 serialized set、exposure/ranker revision、权重策略和窗口。若每项都有独立 outcome，回退 item-level supervision 更精确；若曝光事实也不完整，则应拒绝更新而不是制造标签。exact-v1 的生产 A/B 只证明该机制在作者 assistant 流量和 click proxy 下可运行，不证明 click 等于长期效用，或选择偏差已经消除。

<!-- source-family:SF-2026-ARXIV-2609-11953 -->

曝光还可以提供回答文本之外的偏好条件，而不只产生一次click标签：把用户实际阅读的字符位置、停留与回看时间、鼠标滚动轨迹连同已展示回答交给reward读出器，再以显式比较校验这些行为与偏好的关系。[IFllm的受限对照](https://arxiv.org/html/2606.20482v1#S5)显示这种过程输入可在所采人口中补充text-only判断，但滚动需求、左右布局、回答长度及活跃用户集中也会改变信号，长停留不自动代表赞同或质量。这样的RM在新policy产生新回答后仍需真实曝光及相应行为，不能当作只读文本、可离线无限打分的固定reward；应共同保存user/session、界面与曝光、文本字符到轨迹的对齐、特征选择/训练划分及模型版本。原五折交叉验证未证明user-heldout泛化，隐式与显式组的优化目标不同也不独签信号因果；联合gaze未必优于mouse，后续policy质量仍单验。征得同意的采集/校准、行为隐私保护、RM与policy训练及独立用户回归均计费；没有新曝光、对齐或人群支持时，保留显式偏好、text-only固定reward与Unknown，不由行为相关性批准用户价值、真实质量或安全。

<!-- source-family:SF-2026-ARXIV-2606-20482 -->

### Weak-to-Strong 不能只用 Capacity Mismatch 解释

要说弱监督让学生进步，先问它超过了哪条参考线。[早期的弱到强实验](https://arxiv.org/html/2312.09390v1#S3)分别测弱教师、用弱标签训练的强学生、以及同一强基座用真实标签训练时的表现。超过教师只是追回了部分差距，第三条也是特定任务与训练协议的参考，不是模型的理论能力上限。原实验中，分类、棋题首着和私有问答偏好有不同走势；仅靠弱标签训练的偏好判分器通常只追回一小部分，并可能在不到一轮训练时先改善后退步。拿真实测试标签事后挑的最佳 checkpoint 不是可部署停点，这个实验也没有验证判分器用于策略 RL 的结果。只适合用独立偏好或任务数据验证进步，保未适配与真标签对照，并分别结算弱标签生成、重新训练和回归费用；没有可靠评价时不以学生超过弱教师批准替换奖励或部署。
<!-- source-family:SF-2023-ARXIV-2312-09390 -->

较强 student 从较弱 teacher 的反馈中超过 teacher，常被解释为 student capacity 足以恢复 teacher 没有表达的知识。这个解释可能成立，却不是必要条件：在线性 logistic regression 与 approximate ellipticity 等明确假设下，weak-to-strong 可以在较广的 student-teacher 组合中出现，并不要求 capacity mismatch。<!-- semantic-body-binding:SF-2026-ARXIV-2605-05742 -->

这只是对“必要机制”的反证，不是 frontier LLM、非凸训练或任意 noisy feedback 的工程保证。生产后训练仍需用 held-out capability、teacher error slices 和 policy-relative evaluation 验收，不能因为理论可行就降低反馈质量 Gate。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12908:start -->
一个并列的 feature-level 机制给出更具体、但也更窄的解释：在两层 reward model、pretraining task subspace 与 localization 等假设下，weak-label fine-tuning 的多步 SGD 可能逐步 elicitate 已存在的 latent target feature，同时近似保留 off-target pretrained features。弱监督此时改变的是可读出的方向，而不是从零创造能力；weak supervisor 仍不拥有 truth authority。

这项理论没有分析 second-layer learning，只证明 feature alignment 而不是完整 function approximation，并依赖具体算法、even link 与合成 geometry。假设不能确认时，仍须用真实模型、held-out capability、teacher-error slices 与 policy-relative evaluation；不得以“可能 elicitate latent knowledge”为理由降低反馈质量 Gate。exact-v1 的证据限合成设置 `d=1024, s=128, K=2` 及披露的 learning-rate sweep，不是 frontier LLM 的经验结果。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-12908:end -->

弱标签不只有一个平均错误率。若错误随输入和 teacher/student 的分歧变化，直接拟合弱标签或只筛选高置信样本，会把不同错误结构压成同一种监督。一个条件分支从冻结强模型的多种提示模板及正反排列提取 logit margin，把弱模型置信度、margin 的均值与稳定性、双方是否同意作为特征，拟合实例相关的 noisy channel。这里的候选真标签是隐变量：以强模型 margin 导出的 prior 乘以 channel 对观测弱标签的 likelihood，再归一化并调节 posterior 的锐度，得到训练用 soft labels；随后交替训练 student、用其预测重新估计 channel，再更新 posterior。来源只执行两轮这种 EM 式细化，channel 留在训练期，部署时仍是 student 的普通 forward。它与前述 capacity 或 latent-feature 理论是并列的监督构造方案，不是对那些理论的替代证明。

这条分支增加了多模板推理、channel 拟合和重复 fine-tuning 的成本，也把 prior、噪声模型与 student 的相关误差耦合起来；posterior 不是可识别真标签的保证，模型彼此一致也可能共同出错。证据限于 Qwen1.5-0.5B-Chat 监督 Qwen3-4B-Base 的二元偏好、数学及代码验证设置，其中跨任务迁移仍依赖强模型能否提供有用信号。迁到 Sonnet 4.0 生产偏好数据时，强模型的单 token 强制选择 margin 太弱，最好配置的微小提升仍在测量噪声范围内。因此工程上应分别检查 prior 的辨别力、teacher-error slices 与独立 held-out 结果；这些条件不成立时，回退直接弱标签训练、可靠标签筛选或更高质量监督，比反复自举一个失真的 posterior 更稳妥。这一回退建议是设计判断，不是作者已经验证的通用防御。

<!-- source-family:SF-2026-ANTHROPIC-AUTOMATED-W2S-RESEARCHER -->

监督构造还可以先决定每个样本该向谁学习，再修正被选中的标签：用答案与真实标签的比较训练“知道/不知道”读出，在被判为知道的样本上保留强模型自产 prior；其余样本以弱 teacher 的 prior 为起点，按当前表示图的邻接混合全 batch 的两类 prior，被判为知道者仍保留自产监督。[一条受限选择分支](https://arxiv.org/html/2511.14166v1)将标签来源选择与图平滑分开，但分类头和整个强模型的训练使用了额外真值，不是无真值自举；高读出分或相似邻居也不保证标签正确，错误可沿图传播。读出随模型更新，固定阈值须另验目标人口，原对照跨到部分任务的AUROC可低于随机，不能由域内均分批准未知任务监督或未来超强模型对齐。显式加权混合可作为受测启发式保留，却不把未平方欧氏距离目标的最优解悄改成加权均值；三项二分类重构任务、额外真值/训练预算和组合消融也不隔离所有机制因果。原始标签及采样、弱模型训练/求分、强模型读出与自产、batch两两图、混合训练和独立质量回归全部计费；读出、邻接或净质量不稳时，保留直接弱监督、经独立审核的较好标签与原强模型，不让“自知”或平滑的标签替正确性签字。<!-- source-family:SF-2025-ARXIV-2511-14166 -->

### 从二元偏好到分布条件化的连续 Reward

一次二元选择记录了胜负，没有直接记录“胜得多明显”。重复比较能估计选择频率，却还要借助尺度假设才能解释为效用差；单独训练 reward model 又引入新的模型与漂移状态。一个中间分支是先从 arena comparison 拟合模型 capability distributions，再结合分布和胜负推断 latent quality gap，把 binary verdict 转成连续 offline reward。<!-- semantic-body-binding:SF-2026-ARXIV-2605-06070 -->

latent gap 仍不是绝对质量真值，它依赖 capability 分布假设、pairwise 样本选择和任务域。分布拟合不稳定、arena selection bias 较大或跨域失效时，应回退二元偏好、显式 reward model 或人工标注。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20740:start -->
若同一输入会产生多条连续值 rollout，单点 reward 还会丢掉整组预测分布的 spread 与 calibration。一个条件分支用
CRPS 评价整组样本，再以 leave-one-out marginal contribution 把 group score 分配回每条 rollout；reward 因而同时
约束点误差、分布宽度和相对 credit，而不是把每个样本当成彼此独立的标量答案。

这种分布 reward 用 `K` 次 rollout、组内耦合、数值解析和更高方差换取不确定性表达；少样本 CRPS 或 reward noise
会使 marginal credit 不稳定。分布校准失败、解析不可靠或 rollout 成本超限时，应回退 pointwise reward/SFT，并把
calibration 留给独立 release Gate。exact-v1 只支持 Gaussian mixture、代码性能与 MoleculeNet 等披露任务，不证明
分布 reward 在开放式 LLM 输出上天然等于真实 outcome quality。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20740:end -->

当“拒答”也是可学习 action 时，reward 还可分两只时钟：训练前按每题的受测成功率提出拒答收益标尺，训练中再用 batch 的拒答比例反馈调整这份收益。[受限搜索 QA 分支](https://arxiv.org/html/2607.10738v1#S2)用这种 query prior 与 population feedback 共同改变回答—拒答取舍，而不只给所有题一个固定拒答常数。Prior 的幂次变换表达的是设计者鼓励尝试的偏好，不是新的答对概率；把拒答率拉向所选目标也不证明每题置信度或发布风险已校准。Policy、检索或题目人口变化后，旧 prior 会陈旧；EMA、量化更新与额外 citation reward 又改变实际目标，不能把理想即时公式的范围直接签给平滑后的训练。应共同保存 prior checkpoint/采样预算、query 身份、feedback 状态与更新时钟、各 reward 的归一和权重，分验正确回答比例、已回答的条件错误率、拒答覆盖与全部费用。所有离线先验测量、搜索/teacher、judge、训练与阈值回归均计费；先验、控制或净效用失配时，保固定受控 reward、真实 outcome、较保守拒答与独立 release gate，不由平稳拒答曲线或较高混合 F1 批准最优均衡、普遍自知和安全发布。

<!-- source-family:SF-2026-ARXIV-2607-10738 -->

离散决策还要区分“从已有 reasoning trace 读出某个标签的概率”与“这个标签正确的概率”。如果 trace 已强烈指向一个结论，最后 decision token 即使读出得近乎确定，也可能只是忠实提取错误结论；给整条 rollout 正误 reward 并不自动校准这个读出。一条受限训练分支将 decision token 的 GRPO advantage 置零，让其余 tokens 继续接受轨迹 reward，再对 decision token 加交叉熵：正确 rollout 使用 one-hot 标签，错误 rollout 向候选标签的 uniform target 调整。这样把轨迹学习与决策校准的监督权限分开，但 uniform 化可能改变 greedy 选择，不能保证原决策或 reasoning—label 一致性不变。

[校准训练的有限对照](https://arxiv.org/html/2601.13284v1#S5)在三个 Qwen3 规模、每项任务500训练样本及固定辅助权重下支持这种取舍；分类 accuracy 与校准误差必须分别检查，部分配置准确率退步，也没有证明所有 RLVR 都无法校准。所报 equal-count bin 指标依赖分箱与评价人口，OOD 两套数据不能代替任意部署漂移；额外 token 标签、辅助 loss 与校准回归均有成本。标签、候选集合或校准分布不可信时，保留原 SFT/RLVR、独立 held-out 校准和拒绝/人工路径，不由最后 token 的高概率签发 correctness 或上线信心保证。<!-- source-family:SF-2026-ARXIV-2601-13284 -->

### Outcome 相同也可能走了错误 Trace

只奖励终局 outcome 在可观测状态充分时简单有效；在 POMDP 中，不同 action trace 可能得到近似相同结果，其中一条却利用了 shortcut。可以把 lagged traces 学成 distributional prior，再用 task reward 与 KL 共同约束 stochastic policy，使优化对象同时包含结果和行为分布。<!-- semantic-body-binding:SF-2026-ARXIV-2605-06529 -->

这个修复把 prior 质量和 state observability 变成新的故障面。现有证据限于 two-hotel simulator、固定竞争者和给定 prior，不能外推到开放 Agent 或任意安全对齐任务。先验失真、环境漂移或 trace 不可观测时，应回退 outcome reward 加独立 trace audit、显式 state estimator 或人工 policy。

## 监督也要覆盖 Policy 实际访问的状态

即使 teacher 或 reward 在所见样本上可靠，学生仍可能走到监督从未覆盖的 prefix。下面把监督来源与访问状态分开：何时保留静态 SFT，何时支付 on-policy 采样、外部 scaffold 或跨 episode 状态的费用。

### 后训练分支的本质差异是 State Distribution

只按 token objective 区分 SFT、distillation 与 RL，容易忽略监督发生在哪个状态上。静态 SFT 在固定数据分布上学习；on-policy distillation 让当前 policy 先到达自己的状态，再接受 teacher signal；RL 则在 policy-induced states 上用 reward 改变访问概率。约束从“标签是否正确”变化为“训练是否覆盖部署时会到达的状态”，因此 rollout producer、policy revision、teacher/reward revision 与 staleness 必须共同进入 run identity。

扩大状态覆盖能修复静态数据看不到的错误，却增加 rollout 成本、off-policy staleness 和反馈回路；部署状态稳定、示范覆盖充分时，静态 SFT 仍然更简单可靠。arXiv:2605.22731v1 的比较仅支持论文模型、任务与训练设置，不证明 on-policy 路线普遍优于 SFT，也不把不同 reward contract 视为可直接比较。

<!-- source-family:SF-2026-ARXIV-2605-22731 -->

数据中的对称支持也可以只局部有效，而不要求整份环境都服从同一group。将等变和普通MDP的reward/transition按固定可测门混合，仍可定义同一状态动作空间上的Bellman收缩；真正学习时却要另用模型分歧提出哪里可能破缺，再分别让critic读状态动作门、actor读状态门。[PI-MDP/PERL的受限分支](https://arxiv.org/html/2512.00915v1#S4)连接理论环境与两个训练consumer，不让固定oracle门的定理认证learned gate；共错或同均值异方差的transition仍可能骗过分歧proxy，有限候选expectile也不是真实sup。Group作用/可归一平均、replay/阈值/EMA、两个门和soft/hard消费者须共同绑定，分验局部对称、真实回报与反退。全部预测器、标签/门更新、候选动作与RL及独立shift/总费回归均计费；支持或识别不足时，保ordinary backup/原policy与可信环境验证，不由等变名、收缩或同环境步数批准全局最优、保守安全和免费泛化。<!-- source-family:SF-2025-ARXIV-2512-00915 -->

训练访问分布还可能遗漏执行中的外生变化：初始仓库正确，不代表Agent写入时用户没有继续编辑。一个受限分支在RL rollout期间让模拟用户制造冲突编辑，并对保留用户改动而非回退给予正奖励，把“与后来状态共存”放进反馈环境，而不只写成初始提示。[官方训练披露](https://cdn.openai.com/pdf/ac7c37ae-7f4c-4442-b741-2eabdeaf77e0/oai_5_2_Codex.pdf)只明确这一接口，没有给冲突分布、奖励权重或同模型移除干预的消融；跨代avoidance分数不能单独识别该训练的效果，更不保证不丢数据。模拟编辑、长rollout和独立冲突回归增加成本，模拟用户也可能漏掉真实并发方式。部署仍需真实版本/冲突检查和外部写入权限；分布失配或保护失败时，停止破坏性动作、保留现有改动并请求协调，而不由训练高分授予覆盖用户状态的权力。

事后反馈还可以改变教师评分时的条件，而不改变学生作决策时的输入。一个 turn 结束后，标量 PRM 把下一次用户回复或工具结果压成好坏；若其中含可操作的纠正方向，则可先抽成短 hint，只附到教师使用的原 prompt，再让同一模型对学生已经生成的 action 做逐 token 强制评分。教师在增强上下文与学生在原上下文下的 log-probability 差，提供比整段同向 reward 更细的更新方向；部署学生仍只看当时可得的原 prompt。这里事后信息是训练监督，不是声称 Agent 行动时知道未来，也不要求另一个更强教师。标量路与 hint 路的 admission 应分开：没有可核 hint 时仍可保留可信的 scalar 反馈，但不能制造方向标签。<!-- source-family:SF-2026-ARXIV-2603-10165 -->

这条分支用 hint 抽取、额外 teacher scoring 和筛选偏差换更密的监督；最长或较详细的 hint 不自动更正确，用户不满也不能覆盖任务正确性与安全约束。样本应绑定原 prompt/action、后续反馈、selector 与 teacher/behavior revision，异步时还须执行后文系统成本一节的 freshness 规则；增强条件的训练收益还须在移除 hint 的学生、独立 outcome 及原能力回归上验收。[有限模拟与 Agent 对照](https://arxiv.org/html/2603.10165v1)使用同一模拟 LLM 作个性化评分，GUI 又评训练集，不能认证真实用户或开放环境中的普遍收益，也不证明标量与方向混合免费优于单路。Hint 不可信、反馈稀疏、配方或 revision 不清时，回退可信 scalar/outcome、fresh rollout 或覆盖充分的 SFT，不把事后教师分数当部署能力或 release 授权。

覆盖当前 policy 的状态不一定要求每次生成完整长回答。一个预算分支只让 student 生成前 L 个 token 后停止，teacher scoring 与反向 KL 更新也仅消费该前缀，部署评价则移除长度 cap；随着训练逐步延长 L，可以把生成和监督预算从尚未稳定的长尾移向头部。它要求 teacher/student vocabulary 与基础指令格式兼容，格式 special token 的强制也须进入训练身份。前缀省掉的不是无用状态：短前缀未监督的尾部仍可能漂移，容量较小的 student 尤其不能借头部改善推断整条 trajectory 或拒答/calibration 已学会。<!-- source-family:SF-2026-ARXIV-2602-15260 -->

[Prefix OPD v1](https://arxiv.org/html/2602.15260v1)在 Qwen3/OpenThoughts3 的受限实验中出现1.7B短前缀 GPQA/MMLU 低于 base、尾部 loss 上升的反侧；渐长 schedule 与较大 student 更稳，充分预算下较长监督也可能更好。AIME24 同时参与 checkpoint 选择与报告，SeqKD 使用不同 teacher、batch 和数据预算；所报47倍是达到类似 AIME 目标的 GPU FLOPs 估算（2.7e19 对5.7e17），不是测得的时间缩短；GPU hours 另报且未计 SeqKD 离线生成，不能当普遍训练加速。late refusal/calibration 风险只是讨论，并非已测安全结果。应保留完整尾部与 OOD 行为回归，失败时延长 prefix、恢复 full OPD 或使用覆盖充分的 SFT；新的预算取舍不取消样本 revision/freshness 条件。

除前缀长度外，student轨迹与teacher的分歧也可提供不同强度的纠正信号，而不只是完整回答是否成功。[受限OPD对照](https://arxiv.org/html/2606.23104v1#S2)中，incorrect-only轨迹比correct-only更有用；一个替代分支从同prefix的student/teacher log-probability差选少量高分歧token，经clipping与几何均值形成sample weight，再按batch均值归一后重权蒸馏目标，不要求先生成终答。这个正权信号不等错误标签：teacher也可能错，batch平均weight为1不保证真实gradient norm或更新保持，反思词频也不证明推理因果。所测数学/代码、短prefix及best-checkpoint结果仍有单任务反退；两模型概率、阈值/归一、全部训练与完整尾部评价均计费。Teacher分歧、权重稳定性或净质量不合时，保留uniform prefix OPD、较长监督与原student，不由负轨迹均值优势批准只学所有错误或忽略终答验证。<!-- source-family:SF-2026-ARXIV-2606-23104 -->

<!-- body-source:SF-2026-ARXIV-2606-22600 -->
同一条学生轨迹内部也能重新分配监督。虽然每一步都请教师看相同前缀，前缀却是学生一路采出来的；学生走到教师很少到达的上下文后，继续等权模仿未必划算。[受限position-bias对照](https://arxiv.org/html/2606.22600v1#S4)从前缀密度比出发，实用版本却不直接用这个比值。记第 k 个实采 token 上教师减学生的对数概率为 `aₖ`，轨迹长 T。更新第 t 个位置时，先算已经走过的分歧占比 `dₜ = Σ(k<t)|aₖ| / Σ(k<T)|aₖ|`，再把原 OPD 信号乘以不参与求导的 `1 + γ(1 − dₜ)`。

假设三个位置的前两项是 +1、−1。按符号累加会抵消，绝对值却累计到了 2；取 γ=0.5，三个权重依次为 1.5、1.25、1。越早遇到大分歧，额外放大越早消退；末位仍保留原监督，与截掉后缀不同。这不是无偏重要性校正，也没固定梯度范数或更新量。分母不含最后一项，哪怕只在最后分歧也会除以零；工程上可显式回退到全 1，不能当作原式已处理。

怎样区分“普遍多教开头”和“按这条轨迹的分歧安排权重”？可以拿固定的线性衰减作对照。原文表 4 在 Qwen3-0.6B 学生、AIME25 上报告，普通 OPD 为 43.3，线性衰减为 44.1，按轨迹累计占比并保留原监督为 48.9；只用代理权重、不混回原监督时是 46.2。这支持分开检验分歧出现的位置和保底信号，不证明越靠后越不值得教，也不能推出收益随学生规模单调变化。原文 §5.2、表 3 另列 235B 教师与 30B 学生的结果，但附录 E 又称实验在 4B 学生规模进行、更大规模尚待验证。两处口径不一致，不能把单列结果接到前面的受控比较上画一条规模曲线。要计入整条采样、教师求分、统计、训练与完整尾部回归的成本。若教师不可靠、前缀差与收益不符或不抵成本，保留均匀 OPD、已验短前缀或原学生。

匹配同一数值 learning rate 也不保证 selective-token 与 dense 更新的比较中性：选择器改变参与 loss 的 token 人口，optimizer、clipping 和闭环评分又共同决定真实更新。应先看 arm × rate 的响应，而不是把 raw gradient norm 的差异直接换算成应调整的步长。[受控比较](https://arxiv.org/html/2609.22109v1)中，LoRA 的原始梯度相差 15.5 倍，但按 learning rate 归一化的实际参数位移仅差约 2.2%；冻结初始模型 θ₀ 来评分仍逐轮选择新 token、仍使用当前 student 的 rollout，它只切断直接评分反馈，并非冻结 mask 或消除所有 on-policy 依赖。TV selector 的 n=12 双 rate 交互为 3.79 pp、CI [0.29, 7.30]，而 entropy 和小样本 MATH 未复现该交互；不能推广为所有选择器共享一个效应。

因此评估 selective distillation 时，独立 tuning holdout、匹配搜索预算及更新量日志是工程验收要求，不是作者已经完成公平 per-arm tuning 的证明；初始评分模型副本、额外 forward 与 rate 搜索也要计成本。现有结果限于 Qwen2.5 1.5B/7B、GSM8K、LoRA rank 32、top-5%、AdamW/clip 1、4090 上的 1,536 steps；FullFT 使用 fp32 master 和 A800 80GB、没有 frozen 对照，不能与 LoRA 拼成同条件因果证明。n=3 endpoint 的 Random 5.4 pp（p=.097）与 Full 1.8 pp（p=.26）不支持确定差异或等价，post-hoc 未校正统计和非配对 rescoring 频率观察也不替代因果控制。选择收益在预算匹配后不稳定时，dense 更新仍是有效基线，不能以“同 LR”宣告任一分支优越。<!-- source-family:SF-2026-ARXIV-2609-22109 -->

<!-- body-source:SF-2026-ARXIV-2606-23740 -->
同一个学习率未必给不同方法同样大的更新；反过来，看到更新方向不同，也不能直接归因于训练目标。把第 30 章的低秩增量用作测量：固定基座和插入层，各层先算 `ΔW = (α/r)BA`，再按相同次序展平拼接，比较两个训练终点相对基座的方向余弦。若 B 乘 2、A 除 2，因子变了而增量不变。这个读数排除了因子表示的歧义，却既不还原中间轨迹，也不告诉我们哪份模型更会解题。

[受限离线对照](https://arxiv.org/html/2606.23740v1#S3.SS4)从同一批数学解答取样，在 Qwen3-4B-Instruct-2507 上固定 LoRA 初始化，比较第 1,000 步的增量。主比较中，SFT 全收、RFT 只收正确解、RIFT 按奖励重权，三者的增量接近平行（两两余弦 0.967～0.977），DPO 与三者近乎正交（0.057～0.065），后者在 GSM8K 上也高于这组方法。但 DPO 的峰值学习率只有其余的十分之一，用约 1,800 个偏好对，其他方法的数据规模约 75,000 行；相差约 40 倍的是记录数，单位还不同，不是算力比。

如果学习率缩小十倍只会让最后的 `ΔW` 缩小十倍，就不会改变余弦。但多步训练会从不同参数位置计算下一步梯度。原文 §3.4 的 SFT 对照中，学习率相差十倍时两个增量的余弦约为 0.55；同一目标换初始化种子也能转动方向。这不能算出学习率解释了 DPO 差距的几成，却足以排除「只要量方向就不用管步长」。因此先对齐数据支持、训练步数和搜索预算，比较各目标在不同步长、初始化下的响应，再看独立任务、基座回退与代价。没有这些对照，几何差异只能提示要查哪条训练路径，不足以替换已验方法。

Rollout预算也可分成所有候选先付的公共prefix与少数候选继续付的长尾，而不只统一截断或重权已有轨迹。[受限PG-OPD分支](https://arxiv.org/html/2606.21994v1)以前段teacher/student候选重叠提出continuation优先级，每prompt先保至少一条，再分全局余预算；未继续的prefix仍训练。这改变访问人口与归一分母，不是原完整rollout目标的无偏估计，TopK重叠也不证明真实信息量、teacher正确或探索充分。更长probe和某些预算/任务可反退，短训练上限不能代完整部署尾部验收。已生成prefix、teacher评分、全部长尾与参数更新均计费，分歧代理、预算或质量失配时，保uniform continuation、较长固定prefix/full OPD与独立结果验证，不把更少长轨迹批准免费或普遍更稳。<!-- source-family:SF-2026-ARXIV-2606-21994 -->

Teacher/student tokenizer 不同时，状态覆盖还要与监督对齐的可靠性分开。可按共同文本边界分组，仅在双方均为单 token 的严格位置比较共同词汇，并分别归一化概率、计算 reverse KL；学生选出的 top-k 共同词项可形成更小的共享监督集合。静态词汇重叠率不决定实际轨迹上的严格位置比例，扩大不匹配 span 的监督也不必然迁移更多能力。

把 span 内 token log-probability 加总后做 MSE 虽补齐结构覆盖，却改变了逐位置分布匹配的目标。[三组异 tokenizer 数学/代码对照](https://arxiv.org/html/2610.08448v1)中，正 span 权重均低于仅严格位置的结果；弱/负梯度方向只是诊断，不证明所有 span loss 有害。对齐、共同词项、归一化、EOS、权重和完整回答 outcome 应分别验收，不能用 coverage 签发迁移收益。单次100步、H20×8 BF16 的局部实验不授 top-16 通用配方或总成本下降；严格覆盖不足时，仍需更可靠的 byte/span 对齐或已验收的同 tokenizer teacher。<!-- source-family:SF-2026-ARXIV-2610-08448 -->

#### 从外部协作到参数内化需要独立 Scaffold-removal Gate

在 policy 尚不能独立到达有效轨迹时，运行时调用冻结 expert 或 tool 是可逆、可观测的能力扩展；它不会自动成为本地模型能力。若要降低在线调用成本，可以先训练 controller 学会在 policy-induced state 上路由外部 expert，再只将 verifier 通过的成功协作轨迹转换为监督数据，最后训练本地 checkpoint。Router 拥有调用 proposal，expert 产生外部 span，verifier 拥有 trajectory admission，learner 写入参数；只有移除 scaffold 后的独立回归、原能力 retention 与安全 gate 才能提交“能力已内化”。

这条分支用在线专家成本、路由错误和外部依赖换取更广的可达状态，再用 success-selection、格式蒸馏、遗忘风险与重训成本换取较低的部署依赖。Training identity 必须绑定 controller/policy、每个 expert revision、router、verifier、trajectory-conversion policy 与目标 checkpoint；格式权重敏感或 expert-span entropy 变化都不能单独证明知识迁移。任务量小、领域持续变化、verifier 不完整或回归失败时，应保留运行时 expert/skill；示范已充分覆盖时，普通静态 SFT 仍更简单。exact-v1 证据只覆盖两个 controller 规模、三个冻结 experts 与数学/知识问答设置，也未给出在线成本与训练摊销的 break-even。

<!-- source-family:SF-2026-ARXIV-2609-12578 -->

慢速环境反馈也可以改变协作发生的时点：逐步观察、修订后再调用最直接，却让每个工具等待进入部署关键路径。另一分支在离线执行轨迹上按相邻结果的评分差挑选步骤，再将截断的完整工具序列用于监督与偏好更新；执行结果还可训练独立判别器，在后续训练中提供轨迹偏好，部署只保留一次生成完整序列的orchestrator。它转移的是反馈成本和错误发现时点，不是取消环境状态，也不同于把真实执行反馈直接提供给每一步决策。<!-- source-family:SF-2026-ARXIV-2604-19907 -->

[有限3D场景实验](https://arxiv.org/html/2604.19907v1)支持这种离线替代设计，但评分由视觉judge、物理检查代理和运行时间组成，不是独立真实3D有效性oracle；各阶段增加的数据、更新和接口同时变化，未唯一识别蒸馏收益。它快于所比逐步方案、仍慢于若干整段生成基线，部分完整性也反退。rollout、渲染、评分、判别器与重生成都付费；工具名错误仍需校验或重生成，预生成序列不授原子执行、回滚或免反馈安全。动态环境、不可逆动作、代理失配或独立质量回归时，应保留逐步观察与受控执行；移除在线反馈后的结果仍须通过前述独立验收。

恢复plasticity还可以先准备另一份会行动的policy，再重置旧active，而不让刚reset的网络立即接管环境：两网络共享replay，active采样、passive同步学习，到固定周期交换角色并重置旧active。[AltNet的受限分支](https://arxiv.org/html/2512.01034v1#S3)把备份学习、角色交接与权重重置分开，却不把训练时长当live质量gate；同buffer也不使两份policy/target/optimizer成为同一状态。Reset对象、时钟和行为概率须明示，PPO passive若消费另一policy的轨迹，不能由on-policy名称补齐importance/GAE资格。有限stationary任务AUC高不排瞬间回报下降，也不支持无限运行保全历史；双网络、共享buffer、所有更新/重学与切换及独立shift/原任务回归均计费。备份、概率或效用不合时保已验active、冻结备份/重新训练与明确接管检查，不由定期轮换或早期倍率批准无降质、全RL适用和安全交接。<!-- source-family:SF-2025-ARXIV-2512-01034 -->

### Memory-conditioned Rollout 改变 Behavior Distribution Identity

在每个 episode 清空外部状态，rollout distribution 只需绑定 policy、prompt 和 environment；让 Agent 先生成 tips/memory 并在后续 episode 中读取，会同时改变 observation、exploration path 与 action probability。若随后混合 on-policy 与 replayed/off-policy updates，样本 identity 必须增加 memory content/hash、生成它的 policy/reward revision、read mode、behavior probability、episode lineage 与清空边界。memory generator 只产生 exploration proposal，trajectory store 保存真实 context，learner 根据 support/freshness 决定 update，outcome verifier 仍拥有任务正确性。

跨 episode memory 可以复用探索经验，却引入 self-confirmation、错误 tips 放大、memory staleness、importance-ratio 方差和训练/部署状态不一致；把 memory 内化进参数后，也不能默认外部 scaffold 已可删除。memory 来源不可信、behavior probability 不可恢复或 deployment 不提供相同 read path 时，应清空状态、回退 fresh on-policy rollout 或仅使用可审计的监督样本，而不能把混合经验当成同一 policy distribution。

<!-- SF-2026-ARXIV-2602-23008 -->

若任务间确有可积累信息，训练还可以把“解当前任务”和“为下一任务写context”交错在同一rollout内，让后者收到随后任务的回报，而不只给文字hint的自评分。[受限长生命周期训练](https://arxiv.org/html/2606.20002v1#S2)以当前/未来solve outcome的平均构造episode return，再按同task序列相同位置比较；权重在训练时更新，部署只修改system-prompt中的hint，不是已实现任意持久memory/Skills。不同hint已经改变相同位置的可见state，平均reward-to-go与额外重权也不能自动授无偏credit或稳定定理。受测随机动作映射/配方任务特意提供跨题信息，跨不同TerminalSimulator任务则未见后位增长，长期总reward上涨不证明普遍meta能力或真实持续自改进。全部失败探索、hint生成、长context与跨域选模都计费；跨task信息不足、hint漂移或独立新题退步时，保留分task训练、清空context与新鲜rollout，并分别验同题重试、新题迁移和原任务质量，不由本轮经验自签后续任务正确。
<!-- source-family:SF-2026-ARXIV-2606-20002 -->

### Teacher 与未来 Reward Model 都是反馈回路中的状态

On-policy distillation 比离线 teacher labeling 更接近学生实际访问的状态，但 teacher 输出不能被视为无条件真值：学生需要探索信息丰富的状态，teacher reliability 也必须决定哪些反馈可进入更新。这样能减少 distribution mismatch，却增加采样成本、teacher 不确定性估计和错误反馈放大；低风险、分布稳定的任务仍可使用离线 distillation。

<!-- source-family:SF-2026-ARXIV-2605-03677 -->

Teacher 也可以来自同一训练轨迹稍后的 checkpoint，而不是另一个更强模型：先向前训练一段，离线生成并验证正确轨迹，再回退到较早的 policy，在当前低通过率的 rollout group 中替换一个样本。它把外部 teacher 的供给问题换成 checkpoint、成功样本缓存和重放窗口的管理；当前组仍先完整生成，前进训练、验证与回滚重训并不免费。自动触发还可读取 reward 停滞、entropy 下降与历史失败 prompt，但这些只提出重放建议，不证明训练一定陷入错误盆地。

[有限 near-future 对照](https://arxiv.org/html/2604.20733v1)支持这一轨迹来源选择，却不保证相近 checkpoint 的概率比总接近一。按成功、长度或 entropy 筛选后再缓存一条，已经改变实际供给分布，不能只用未筛选 future policy 的 token probability 就自称 exact importance correction；同配置去掉修正几乎不变也不是普遍安全证明。应分别核验来源支持、指导样本偏差、重放后的 held-out 质量和完整训练费用；没有新成功轨迹、支持漂移大或重放不合算时，保留新鲜 on-policy rollout、普通监督复用与独立训练验收。<!-- source-family:SF-2026-ARXIV-2604-20733 -->

当成功轨迹仍带来稳定收益时，继续微调当前expert保留了已有搜索能力，最简单的做法是按新一轮验证通过的state–tactic样本再做监督更新；但只延续这条参数轨迹，也可能反复强化早期搜索留下的策略人口。一个[受限多阶段expert-iteration分支](https://arxiv.org/html/2509.06493v1#S2.SS3)把两条路径分开：内层从当前checkpoint继续训练，观测到plateau时则让当前最佳expert重解全部历史题，按当前tactic的负log-probability更强地筛去两端、用新集合完全替换旧训练数据，再从通用base checkpoint另起训练，之后回到内层。这里重制的是监督artifact与参数起点，不只是清空optimizer或恢复原训练状态；正文所称off-policy RL的实际更新是SFT，不由名称补importance-corrected policy gradient。负log-probability不是perplexity或真实难度，低分不等没有学习价值，高分也不等无效证明；过滤已验证轨迹仍会改变罕见策略的支持。阈值、长度归一与plateau触发未闭，不照录成通用课程，重解、筛选、base起点与epoch共同变化的局部结果也不证明单因果、探索熵必增或单调无遗忘。形式化题、Lean环境与proof/verifier、生成expert、筛选人口、新旧artifact及起始checkpoint应共同绑定；含sorry的statement编译不等原数学意图已被证明，成功路径中的每步也不自动取得因果credit。自动形式化/编译修复、全部成功失败搜索与历史重解、概率评分/筛选、base重训和新旧能力回归均付费，累计通过率不能替等预算单次成功或净省算。支持、验证语义或预算不合时，保留原题/证明与明确未证状态，回到可信完整数据、较温和筛选或继续已验expert，不为提高通过率削弱目标。
<!-- source-family:SF-2025-ARXIV-2509-06493 -->

迭代 RLHF 还会把当前策略产生的数据用于训练未来 reward model，形成 policy → data → reward model → policy 的闭环。若优化只追逐当前 proxy，策略可能逐步塑造更容易被未来 reward model 接受的数据，导致自强化的 alignment collapse。解决方向不是简单增加 KL，而是显式建模未来评估器、限制参数 steering 并保留独立 evaluation；其代价是双层优化和模型假设，假设不可靠时必须回退到冻结评估器、外部审计与阶段性发布。[受限证据：arXiv:2605.04266v1]

<!-- source-family:SF-2026-ARXIV-2605-04266 -->

## 共同演化的课程、环境与反馈

如果连任务 producer 和评分准则也随 policy 改变，训练不再只移动一组参数。要把提出新环境/奖励、执行冻结版本和接纳新版本分开，避免课程、policy 与 judge 用同一分数相互认证。

### Feedback Loop 从固定环境演进为双层控制系统

固定环境与 verifier 在能力相对稳定时足以提供监督；当 policy 的能力边界持续移动，环境若不暴露新失败，训练会优化过时接口。更完整的闭环让 verifier diagnosis 产生 environment/interface proposal，再由独立 gate 更新任务和反馈分布，policy 与 learning interface 因而拥有各自版本与回滚点。它能把新失败转成课程，但会引入非平稳性、评估污染与共同过拟合；冻结环境的 held-out gate 仍必须保留。

<!-- source-family:SF-2026-ARXIV-2605-24426 -->

环境proposal的梯度还须区分当前交互参数与未来续接参数，而不把两处扰动一起代入一次TD残差。受限policy–environment co-design分析先把两份参数当独立副本：让critic学习当前环境变化对成本/转移的影响，未来副本提供continuation value，完成对应偏导后才令两副本相同。[模型无关估计分支](https://arxiv.org/html/2607.12590v1#S3)避免直接求真实transition kernel导数；有限可微MDP在discount或proper SSP等条件下的梯度等式，与采样/神经critic是否满足相容近似是两层，后者未闭，不能当作已证明或已实现无偏。双副本是训练估计对象，不是部署两个真实世界。采样/探索、critic拟合、参数更新与冻结环境持出验收都计费，已知kernel的oracle和归一化目标差也不认证全局最优或同总计算；支持与独立回归不合时，保固定环境、可信有限差分/模型梯度和原policy，不让估计器自签环境更新。<!-- source-family:SF-2026-ARXIV-2607-12590 -->

静态文字反馈同样可演进为 bilevel 控制：下层 actor 学习利用反馈，上层 feedback generator 以真实 policy return 为目标更新，而不是只模仿通用 rubric。收益是反馈能适应当前 policy，代价是 reward hacking、计算成本和 credit assignment 更难审计；固定 rubric 在样本少或上层回报不可信时仍更安全。该证据仅支持作者实验中的 Stackelberg 训练，不证明自然语言 critic 能代表人类偏好。

<!-- source-family:SF-2026-ARXIV-2605-24547 -->

另一条分支不是让反馈者直接给分，而是让它只提出一条当前回答可能违反的可验证条件，再交外部validator核实该条件是否适用、以及回答是否满足它。回答者学习满足已检查条件，critic则学习找到真实而未满足的条件；这把验证预算从枚举全部rubrics转成针对当前策略的失败搜索，与PPO估计回报的value critic不同。有限抽样没有发现失败，不等于所有条件都满足，外部验证器的来源与覆盖仍决定监督能支持什么结论。

[RLAC的受限对照](https://arxiv.org/html/2511.01758v1)同时说明动态critic和独立验证为何不能互相替代：静态critic可让模型通过少说事实提高precision，噪声validator也可使训练退步；代码参考解若由模型生成并仅经已有test筛选，仍不是完整正确性oracle。Critic生成、参考解构造、验证和双侧更新都付费，较少validator calls不等于同幅总成本下降；验证覆盖、真实质量或净预算不足时，应保留固定可信rubric、较全枚举和独立held-out验收，而不是以自适应对手批准普遍正确或消除reward hacking。<!-- source-family:SF-2025-ARXIV-2511-01758 -->

反馈生成器按改写后的收益学习时，还要防止它用有用建议掩盖错误诊断：先把不安全与过度拒绝分别标注，按修订前后同一判据的差额奖励反馈，并仅在其诊断与训练标签相符时计入这份改进项。[一条受限协作对齐分支](https://arxiv.org/html/2510.08240v1#S2)先固定回答者训练反馈的标签与格式，之后再共同更新两策略；回答者改善会减少需修订样本，故诊断标签、反馈收益与停止触发必须分别回归，不能只看越来越少的反馈调用。这里的训练标签来自外部模型与数据来源，部署时却由反馈者自己预测flags；两者一致也不认证真实安全，格式正确或一次修订变好更不批准后续所有回答。应保存两个策略版本、每步可见history、改写前后样本/判据与阶段人口，独立验危险输出、误拒、一般能力和触发覆盖。标签制备、双模型rollout/训练、全部反馈与重生及安全回归均付费；诊断漂移、能力退步或费用不合时，保冻结rubric/已验回答者和独立输出gate，不由单次反馈、低触发率或共同优化批准无害、全能力保持与净低延迟。
<!-- source-family:SF-2025-ARXIV-2510-08240 -->

### 交互式后训练必须版本化 Simulator 与对话状态

静态 preference pair 适合一次性回答，却不能表达多轮行为对未来用户状态的影响。交互式 RL 分支把 user simulator、dialogue state、policy revision 与 reward/judge 共同纳入 rollout contract，再用 GRPO 类更新优化长程行为。它能训练澄清、追问和恢复策略，但新增 simulator bias、judge coupling 与 credit horizon；模拟用户未校准时，应限制为离线 proposal，并以真人或独立环境做 release gate，静态 SFT/RLHF 仍作为保守基线。exact-v1 仅支持论文披露的 simulator、模型和评估，不证明真实用户分布上的长期收益或安全。<!-- source-family:SF-2026-ARXIV-2605-26403 -->

### Reward Proposal、Phase Handoff 与 Exploration 都需要独立 Gate

自动生成 reward hypothesis 可以扩大搜索，但生成质量不授予训练 authority。候选 reward 应从共享 checkpoint 分叉，由 competence-aware verifier 检查，再按 training phase 小流量部署；收益是缩短 reward engineering，代价是额外分支训练、验证成本与 specification gaming 风险。Verifier 不充分时应回退人工设计或固定 reward。

<!-- source-family:SF-2026-ARXIV-2604-28056 -->

候选验证还可以反馈给奖励生成器，而不仅是挑中一份就交付。让外层策略在给定原子判据和符号语法中提出一组奖励表达式，从各表达式分别训练内层策略，再由独立的留出任务给每个内层结果打分，把这些分数用作外层策略更新的反馈。[DERL的受限分支](https://arxiv.org/html/2512.13399v1#S3)可据验证结果改变下一批配置的采样概率；任务通过率是标量，不需要、也不等于对离散表达式或内层训练轨迹反向求导。固定内层起点和延续上轮已选最优checkpoint衡量的是不同问题，后者还继承了此前选择与训练历史。应保存各候选表达式和判据、初始和最终checkpoint、实际训练预算、退出原因、外层所见留出集及独立终测；反复用于选择的验证集不能继续充当终测。所测数学结果相对二值终奖有局部改善，简单格式附项在另一切片仍可更好；合法符号也可能只优化表面目标。并行多次内训把墙钟推向最慢试验，不消除所有候选、失败、复验、外层更新与最终重训的总算费。预算、验证集独立性或判据失配时，保原可信终奖、固定小范围搜索与现有已验checkpoint，不由改进的外层分数批准内部真实credit、最优奖励或普遍净省。<!-- source-family:SF-2025-ARXIV-2512-13399 -->

生成 reward code 前还须声明函数能读取哪些状态。只读当前 `(s,a)` 的 flat reward 无法区分到达同一状态的两条历史；若行为规范要求“上个 option 不同，下一 option 也应不同”，高层签名可显式读取 `(previous_option,s,option)`，低层签名读取 `(s,option,a)`。这是变量接口扩大了可表达的规范，不是层级 reward 对一切 flat reward 的优势：把同样历史加入 flat state 后，原来的不可区分反例不再成立；更多字段也不认证模型忠实翻译了语言规范。<!-- source-family:SF-2026-ARXIV-2602-18582 -->

这种生成链应拆开代码可编译/变量许可、任务可行性与行为规范对齐三个人口：先验证低层 subgoal policy，再训练高层组合，最终另验 task success 与规范。只在任务成功候选上平均行为分，或在可编译候选上报告任务成功率，不能改写为每次生成的成功概率。受限模拟对照保留同两层 trainer，但 flat prompt 不提供 option 字段；候选搜索、多 trial 训练与视频人评增加成本，固定 options/termination 和有限人评不授开放 Agent 安全。接口不足、验证器失准或预算不合算时，保留显式历史状态、人工设计/固定 reward 与独立任务验证，不由生成器提交安全结论。

字段足够表达任务后，还要检查生成项怎样与既有奖励共同起作用。若终点成功bonus固定，而生成器可以任意改变dense reward的尺度，策略可能更愿意持续收集局部收益，而非完成规定目标；一种[受限替代接口](https://arxiv.org/html/2509.07445v1#S3.SS2)把允许缩放的成功bonus与提前终止penalty显式交给生成器，但不开放其成功/失败判据，再以任务结果筛选整份reward。它扩大的是可设计奖励的输入与尺度权限，不使生成器拥有任务真值；详细变量签名减少类型/编译错误，也不能替语义验收。短训选出的reward、完整重训后的最好policy和全部生成尝试的成功率必须分开，模拟器的子目标计数、真实完成度与部署观察支持亦须分别验证。受限对照不证明详细签名与可调终奖在所有模型上都共同必要，更多完成次数也可能伴随更短episode；所有候选训练、失败重试、蒸馏与真实回归都付费。生成奖励失配、无法隔离判据读权或独立任务质量不稳时，保留人工/固定终奖和有界shaping，收紧生成器权限，而不由可运行代码或最高一次reward批准训练。
<!-- source-family:SF-2025-ARXIV-2509-07445 -->

SFT 到 RLVR 也不是中性 handoff：SFT 已改变 policy distribution，可能把 on-policy exploration 推离可验证区域。黑盒 on-policy distillation 可作为条件分支，在 preference/RL 前重新对齐起始分布，以额外 rollout、teacher 调用和 imitation bias 换更可训练的策略状态；没有 teacher access 或分布漂移不显著时，直接 handoff 仍更简单。

<!-- source-family:SF-2026-ARXIV-2604-28123 -->

最后，exploration 本身属于训练 trust boundary。模型可能通过减少有用动作抵抗更新，而不表现为显式 reward hacking；release evidence 应同时记录 rollout diversity、action coverage、policy-update magnitude 与 task progress。构造实验不证明部署模型普遍存在该行为，因此这些指标是诊断 sensor，不是恶意意图判决。

<!-- source-family:SF-2026-ARXIV-2604-28182 -->

### Post-training 必须把故障、探索与 Credit 组织成闭环

强化微调失败时，单看最终 reward 无法区分 environment error、rollout hang、verifier failure、policy regression 或数据污染。可靠 runtime 应采集可观察 fault fingerprint，先诊断故障 owner，再执行重试、隔离、降级或样本剔除，并把处置结果写回下一轮训练。自动 remediation 减少人工停机，却可能把诊断误差放大为数据偏差；无法归因时应冻结更新并保留原始 trajectory。

在线 preference learning 的 exploration 也不能只依赖当前 policy 的瞬时不确定性。历史样本覆盖、observer disagreement 与旧策略误差可以提供更稳定的 prior，再用当前观测修正 exploration budget。这样能把查询集中到高信息区域，但会引入历史分布滞后；发生 policy shift 时必须重置或降权旧不确定性，保留均匀探索作为覆盖 fallback。

直接把探索 bonus 加到 task reward，在简单任务上容易实现，也允许有意交换短期任务收益与发现新行为；若已有必须保留的 reference 绩效，则可改为最大化 intrinsic return、以 joint expected task return 不低于 reference 作约束。[一条受限分支](https://arxiv.org/html/2611.07066v1#S3)以 task advantage 与 remaining intrinsic-budget surplus 的较小项组织更新，outer 再用实际 rollout return 筛预算候选，避免固定加权系数独占两目标的权衡；共同 reference 与同步 joint candidate 因而是训练身份。全支撑正确优势的充分条件不由有限采样、critic 近似或 PPO clipping 自动满足，未过筛只保持 budget 也不代表新 policy 已回滚。额外 critic、novelty 网络、预算 state、并行 rollout 和 Monte Carlo 筛选均计费；reference、估计或任务支持不合时，保固定奖励、原 policy 和独立任务回归，不把较高探索回报或经验可行标签签成逐步不退保证。
<!-- source-family:SF-2026-ARXIV-2611-07066 -->

让ensemble参与探索，也不等于把任意成员分歧当作有效bonus。一个[受限有限MDP分支](https://arxiv.org/html/2606.20107v1#S4)把同state/action/step的样本严格round-robin分到互不重叠、近等大的子集，各以样本数加一作分母，取较低分位的loss估计再作value iteration；在非负有界loss、固定转移/对应iid样本等条件下，分区独立与零值伪样本才支持高概率optimism，方向是低估loss而不是任意reward更乐观。不显式算bonus不等无count或免统计状态，仍需样本分配、ensemble与tabular规划；neural共享参数/普通bootstrap也不继承独立子集证明。Variance-sensitive regret仍有高阶有限样本项，没有深度RL/LLM或真实runtime对照，不由“minimax”批准当前agent更快探索。全部数据、子模型/规划与回归均付费；loss可负、分布漂移、函数近似或预算不合时，保已校准bonus、原探索策略与覆盖底线，只把该结果用作检查ensemble资格的条件分支。

偏好查询还须对准正在消除的奖励差不确定性，而不能只给高不确定回答更高的生成概率：两个候选都来自当前policy时，比较可能只澄清它们彼此的差，未触及奖励估计相对校准对象的盲区；始终与固定弱reference比较，也可能反复得到几乎必胜、信息很少的标签。一个[受限在线探索分支](https://arxiv.org/html/2509.22633v1)让相邻两个policy版本分别产生比较候选，并以当前policy作为下一轮reward学习的移动校准基准，但控制policy漂移的KL仍相对原固定reference；查询校准、reward估计与KL锚点因此是不同状态，移动前者不授权重置后者。它增加双版本采样、偏好获取、累计数据拟合与优化开销，有限臂、Bradley–Terry反馈和精确优化下的理论也不证明神经LLM或跨prompt的实际收益，打印regret证明的索引/概率界差额不能照录为部署保证；偏好模型、reference支持或总预算不可靠时，保留固定KL锚点、可信离线pairs、随机audit与覆盖下限，不让自适应采样自行认证偏好真值或样本/墙钟效率。

<!-- source-family:SF-2025-ARXIV-2509-22633 -->

tool-integrated trajectory 的 terminal reward 往往把多个动作混成一个结果。step-level credit 应绑定可观察 effect、状态变化与 verifier receipt，再决定哪些 turn 进入更新。没有外部 verifier 时，一条弱监督分支从某个 turn state 采样多条 future answers，按语义答案聚类，再把各 cluster 的 probability mass 与可靠性估计组成 outcome-potential distribution；相邻 turn 的 potential delta 只表示“后续答案分布是否向更可靠的 cluster 移动”，不是该动作的真实因果 credit。Cluster 边界、future-sampling budget 和 reliability estimator 都会改变信号，开放答案或同义归并不稳时，应回退 terminal outcome 或可执行 subgoal verifier。

当任务允许对中间环境状态执行明确的 acceptance check 时，还可用相邻 turn 的已验证进度变化分配训练 credit，而不是只把进度加到整条轨迹的终局 reward。这样保留最终任务成功作为验收，同时让策略辨认哪一步真正推进了可检验子目标；代价是需要可靠的中间检查器及状态访问，误设检查器会把局部进度变成可投机目标。已有实验只在作者所用的工具环境和模型上表明 turn-level 分配有益，不证明任意开放任务都存在可执行的进度刻度；没有这种刻度时，前述 terminal outcome 或弱监督 potential 分支仍是适用方案。<!-- source-family:SF-2026-ARXIV-2609-27532 -->

过程判分的粒度也应与策略实际消费的 reward 粒度分开。一个受限交互训练分支让 judge 读取完整对话及参考 tool calls，对各 turn 提供正确、可修正或重大偏离的评价，再与数据库写入的终态核验合成轨迹信号；这种事后、含参考的判分不是部署时每一步都拥有的真实 verifier。在所测 PPO 对照中，把 turn 分数只赋给各轮末 token 反而不稳，先聚合为轨迹信号再消费更好，因而不能由更细标签自动推出更细更新更可靠；原文缩放文字与满分说明不一致，这里不采用可执行系数。混合数学任务、保留更长推理和更多自我修正也不能独占收益，实时强制反思及只更新高熵位置仍可退化。验收须绑定实际 simulator、judge 可见信息、环境 token 的 loss mask、reward 聚合与更新位置，分别保留域内/域外质量；只查写入参数、去掉回答检查或语音认证的协议，不能冒完整任务成功。所有合成、rollout、参考与 judge、混合训练和独立任务回归都付费；judge、目标或净质量失配时，保留可信终态核验、较粗轨迹反馈与原更新配方，不由过程分数或更长思考批准真实 credit、权限安全或普遍可靠性。

<!-- source-family:SF-2025-ARXIV-2509-14480 -->

局部 layer objective 能减少 end-to-end backprop 成本，但“每层各学各的”会切断任务梯度。一个更具体的折中是在网络中选择 midpoint：任务 loss 的梯度只更新后半段；前半段输出经过轻量 bottleneck head，学习重建 stop-gradient 的输入 embedding state，使早期表示在继续更新时维持与后半段相容的接口。每一步先完成前半段的 auxiliary update，再重新计算并 detach 边界 activation，供后半段执行 task update，从而避免消费 stale boundary。

它缩短 task-induced backward path，却把 midpoint、auxiliary-head revision、重建权重、两阶段更新顺序和端到端 holdout 变成训练状态；feature reconstruction 只约束表示接口，不保证保留所有下游能力。边界表示漂移、跨层协同占主导或额外 forward 抵消收益时，应回退完整 backprop，而不是把局部目标当作无损替代。

<!-- source-family:SF-TOWARDS-ROBUST-LLM-POST-TRAINING-AUTOMATIC-FAILURE-MANAGEMENT-FOR-REINFO -->
<!-- source-family:SF-DATA-DEPENDENT-EXPLORATION-FOR-ONLINE-REINFORCEMENT-LEARNING-FROM-HUMAN- -->
<!-- source-family:SF-EVERY-STEP-COUNTS-STEP-LEVEL-CREDIT-ASSIGNMENT-FOR-TOOL-INTEGRATED-TEXT- -->
<!-- source-family:SF-RETHINKING-LOCAL-LEARNING-A-CHEAPER-AND-FASTER-RECIPE-FOR-LLM-POST-TRAIN -->
<!-- source-family:SF-SELF-INDUCED-OUTCOME-POTENTIAL-TURN-LEVEL-CREDIT-ASSIGNMENT-FOR-AGENTS-W -->

### 多路反馈的混合权重应由噪声状态驱动

固定比例混合两类 reward/gradient，在两路信号方差稳定且方向一致时最容易复现；在线训练中，噪声和 disagreement 会随 policy 改变。先看一个只含方差的基准。若两路都在估计同一标量梯度，误差无偏、不相关，方差分别为 1 和 4，给第一路权重 `a`、第二路 `1−a`，混合方差就是 `a²+4(1−a)²`。配成 `4:1` 时方差为 0.8，等权时为 1.25。可若两路共享同一批有偏判分，方差小也可能只是稳定地犯错；即便仍无偏，误差相关也会多出 `2a(1−a)` 乘协方差这一项。若两路根本在追求不同目标，改权重还会改期望方向。

这个算例不是论文控制器的公式。实际控制器可以从梯度方差与方向分歧估计自适应 mixing weight，使低噪声、较一致的信号获得更多控制权。收益是减少固定权重对阶段变化的迟钝，代价是在线统计、额外同步和估计偏差；协方差假设失效或小样本抖动时会产生错误切换，应使用 clipping、慢更新或退回固定比例。exact-v1 只支持论文的 GAC 设定与所测任务，不证明任意 reward source 都可校准。<!-- source-family:SF-2026-ARXIV-2605-26184 -->

## RLHF 的系统成本

前面每增加一种监督或状态，都必须落到真实的数据流。先核一轮训练需要哪些 forward、backward 和生成，再检查异步、低精度与集群复用是否保持同一 behavior identity；资源 ready 不等于样本有资格更新。

一轮 PPO-style RLHF 可能同时需要：

- Actor/policy forward 与 backward。
- Reference policy forward。
- Reward Model forward。
- Value/critic forward 与 backward。
- Autoregressive rollout generation。
- Variable-length sequence storage 与 masks。

Rollout 不像 Pretraining teacher forcing 那样能并行知道未来 tokens。它需要真实 Decode，因此 generation throughput、KV Cache 和 Sampling policy 会直接影响训练吞吐。

训练系统还要维持 prompt、response、old log probabilities、reward、value、advantage、policy version 与 checkpoint 的一致性。Stale rollouts 会让 on-policy assumption 逐步失效。

多阶段数据流可以在整批rollout完成前开始消费，但“数据已齐”和“新policy已生效”必须是不同前沿。一条受限流水把同一样本按全局row标识、按任务字段分列保存；各task只有在所需列全部ready且本task尚未派发时，才把它组入下游microbatch。同一行被reference消费不妨碍另一任务读取，派发标记也不是崩溃重试下的持久exactly-once。权重沿另一条通路先收到host，当前generation iteration仍用旧权重，边界后再H2D激活；接收完成不能把已有/在途样本改名为新policy数据。[AsyncFlow的有限GRPO对照](https://arxiv.org/html/2507.01663v1)支持这种字段就绪与权重激活分责，但顺次刷新各rollout实例的sub-step实现仍是未来工作，局部同clock reward曲线也不授任意积压下的一步陈旧硬界或通用收敛。Metadata、host副本、通信/H2D、资源profile和完整训练都付费；字段、behavior版本或独立质量不可信时，缩短buffer、拒收不明样本或恢复同步生成，保留ratio/freshness与原完整流程，不用队列ready或吞吐提高替更新资格签字。
<!-- source-family:SF-2025-ARXIV-2507-01663 -->

同一轮内也可保持生成策略冻结，却先用已完成的整组样本计算优势并累积训练梯度；需要等待全批的前沿可以放在 optimizer 更新及 gradient clipping 等非线性整批操作之前，而不必放在全部训练计算之前。[一条受限同步重叠实现](https://arxiv.org/html/2611.17924v1#S4)再把尾部请求合并、释放设备给训练，但回收必须满足完整模型并行组、训练状态容量与重配置条件；上一轮训练饥饿反馈只能调下一轮阈值，当前轮仍要检查接收端 KV 容量。迁移生成 tokens 后的重算、CPU 状态搬运及训练尾负载均计费，单节点吞吐收益不证明浮点梯度、学习轨迹或最终质量逐项等价；容量、版本或质量不能闭合时，保原同步全阶段执行，不用较高利用率取消全批更新前沿。<!-- source-family:SF-2026-ARXIV-2611-17924 -->

训练成本不只由同时驻留的模型决定，也由各阶段允许更新哪些参数决定。普通 RL 从 SFT checkpoint 直接更新整个 policy，适合不清楚哪组参数先适应、或额外 warmup 得不偿失的情况。一条替代分支先冻结特征提取器，仅对 unembedding classifier 做 reward-grounded 更新，再恢复全参 RL；它改变的是进入完整更新时的输出接口，而不是用 classifier-only 永久替代表示学习。受限实验中，初段单独 reward 改善很小，后段曲线才出现增益；不能把参数变化较快解释成某一组参数拥有全部能力，也不能把局部 NTK 分解当实际 Adam/GRPO 的全程保证。

这条分支增加一个 classifier epoch、阶段边界与优化器状态管理。Pythia-2.8B、AlpacaFarm/UltraFeedback、固定 ArmoRM 的三次训练没有证明端到端成本更低、特征变化更小或所有模型多样性更好；ArmoRM 的评分也不是人类价值真值。应分别验 warmup 费用、后段收益和独立能力回退，无净收益时保留从原 SFT checkpoint 直接全参更新。来源的一般 KL 推导存在 log-ratio 表达冲突，本节只采用分阶段参数权限和受限经验结果，不用争议公式替这条分支担保。<!-- source-family:SF-2026-ARXIV-2601-04670 -->

### Training–Inference Mismatch 也可能来自 Numerical Execution Identity

<!-- semantic-body-binding:SF-DIAGNOSING-TRAINING-INFERENCE-MISMATCH-IN-LLM-REINFORCEMENT-LEARNING:start -->
RL pipeline 常把 rollout engine 与 training forward 当作“同一 policy”，但 kernel、precision、sampling/logprob 实现的细小差异会让 importance ratio 和 advantage 归因偏离，即使 checkpoint 名称相同。Run identity 必须绑定两侧执行图、数值策略、tokenization 和 logprob contract，并用 zero-mismatch diagnostic 先隔离数值分歧，再讨论 stale policy 或算法。用相同的归约次序换逐位对齐，往往会限制 kernel 或并行布局；允许误差则必须有界并监测累积。作者 collapse 结果只属于其配置，不说明所有 RL 失败都来自数值 mismatch。
<!-- semantic-body-binding:SF-DIAGNOSING-TRAINING-INFERENCE-MISMATCH-IN-LLM-REINFORCEMENT-LEARNING:end -->

两端若不能共用整个 runtime，可以只共享决定舍入结果的那份执行合同。先把模型分成 region，声明每段的精度、归约分段和合并次序、递归更新的边界；独立输出块放到哪个设备、怎样流水，只要未改变这些数值语义，仍可各自优化。[IsoExec v1](https://arxiv.org/html/2612.27534v1#S4.SS1)先用检查器筛选 schedule，再在指定形状和 launch plan 下对照 PTX 的输出表达式，未建模指令或 race 不算验过。训练端和生成端加载同一确版 schedule，比等到 logprob 不一致才排查更早设门，但要支付实现和检查成本。有些递归算子为保持训练与逐 token 更新相同的舍入，还得保留一个未完成 chunk 的中间状态；不能假定所有 Prefill 更快。该证据约束的是受测前向输出和 logprob，不认证梯度、优化器状态或收敛。支撑范围不足时保留同一受验路径，或明确采用有界误差和跨运行诊断。<!-- source-family:SF-2026-ARXIV-2612-27534 -->

训练端和生成端如果需要不同的并行布局，也可以只对齐会随切分改变结果的数值边界。[Unimatch 的受限实现](https://arxiv.org/html/2611.37869v1#S5)在张量并行规约中让各设备计算完整输出块，再拼接而不相加各设备的部分和；在分块 Attention 中，两端按绝对 key 位置建立相同的浮点块，并用共同的锚点和尺度转换块统计量，再用定点整数相加。只要各块产出的整数项相同且不溢出，跨块的分组和合并次序就不会改变这个和；块内运算和其它算子的数值语义仍须契合。定点取整也不等于未改写的浮点参考。这样可为不同合法切分保住逐位对齐，却可能多移动数据、增大临时显存或引入罕见的精度尾部。作者在 64 张 H20 上以固定响应比较两种受测 MoE 的单步开销，在其中一个模型上另做一次每条件 300 步的训练对照；不证明任意切分、反向传播逐位相等或普遍收敛。预算或精度不合时，仍应保留受验的统一布局，或采用有界误差并独立监测。<!-- source-family:SF-2026-ARXIV-2611-37869 -->

阶段变多以后，编排可以先把“本轮要读什么”与“哪一版权重何时可读”分成两类边，再选择硬件计划，而不把所有异步都藏进队列。一条图驱动分支用 typed containers 表达 completions、rewards、log probabilities 和 weights，轮内数据边保持无环，跨轮 publication 边才承载更新后的模型状态；对某个可训练模型设迟延预算 `τ` 时，第 `k` 轮 consumer 被绑定到 `max(0,k−τ)` 版，优化器更新仍保持顺序。将这张循环逻辑图展开后，再把具体 placement、DP/PP/TP、microbatch 与 Comm/Reshard 节点加入执行图。这样允许比较 actor–critic 是否共享、允许多少迟延与怎样执行的组合，却不是任意改变 RL 目标或搜索所有图拓扑。<!-- source-family:SF-2026-ARXIV-2611-09207 -->

预测时间只负责选计划，不能负责宣布依赖已完成。[受限图驱动 runtime](https://arxiv.org/html/2611.09207v1#S7)按真实 predecessor completion 与资源释放派发，并用执行 trace 核对计划身份、GPU binding 和每次消费的参数版本；近似内存模型的软惩罚也不能让超容量候选获得执行资格。模型校准、图展开、权重副本、reshard 和搜索均有费用，fusion 可能被重分片成本抵消。固定结构、同 runtime 的受限对照可以隔开部分跨框架差异，但一个迟延配置的末轮 reward 接近，不证明任意异步的学习轨迹等价；版本、容量或质量不合时，收紧迟延、减少融合或回到同步原流程，再单独验训练与生成端的数值一致性。

模型与 rollout runtime 扩展后，还会出现一个更隐蔽的不一致：训练端与生成端虽然加载“同一 checkpoint”，
却可能因 kernel、precision、并行切分、长 Context communication 或 log-probability 重算路径不同而产生数值漂移。
小规模单 runtime 中直接复用 rollout probability 最简单；分离 inference / training engines 后，update contract
必须把 tokenizer、precision、parallel layout、ratio source 与 KL 计算版本一并冻结，并在必要时以训练端重新计算
或有界校正 ratio：

```text
rollout policy identity
+ inference numerical path
+ training recomputation path
→ ratio / KL consistency check
→ accept, correct or reject trajectory
```

这用额外通信、重算和校准换取更大规模 RL 的更新稳定性；它不保证 bitwise 一致，也不能把 correction 当作任意
off-policy reuse 的许可证。短 Context、同一 engine 或数值差异远小于 clipping / reward noise 时，简单路径仍更可靠。
长序列的 context parallelism 还必须把 communication cost 与 policy-quality target 同时计量，不能只报告峰值吞吐。

数值失配与策略陈旧还应分别测量：同一 token 的训练新概率相对 rollout 概率，可以拆成同版双 engine 的比值与训练新旧版本的比值；前者即使权重同版也未必为一。假设同一前缀下，生成端旧版、训练端旧版、训练端新版给实采 token 的概率分别是 0.4、0.5、0.4。总比值 `0.4/0.4=1`，却是双引擎差异 `0.5/0.4=1.25` 与版本变化 `0.4/0.5=0.8` 刚好抵消。若没有保存旧版，单看总比值就分不清这两件事。

token-level surrogate 与整序列 reward 目标在相同策略点的梯度对应，只是局部论证，长度归一、clipping 和截断权重会另外改变更新。对 MoE 重放旧 training route，主要约束更新后的路由陈旧；重放实际 inference route，还可减小双 engine 路由差，却可能从第一批起就把自然新策略改成固定旧路由的另一目标。重放不是对原目标精确无偏的许可证。<!-- source-family:SF-2025-ARXIV-2512-01374 -->

**用同权重对照定位双引擎失配。** 固定一个前缀，从 rollout 实际的归一化分布 $p$ 抽取 token，再用训练引擎在同版参数下得到重算分布 $q$。若日志分别来自这两个分布，则 $\mathbb{E}_{y\sim p}[\log q(y)-\log p(y)]=-D_{\mathrm{KL}}(p\|q)\le 0$；在条件固定、估计量方差有限时增加有效样本可以降低噪声，不会消除分布差。如果 $q$ 把 $p$ 可采出的 token 置零，差异甚至为负无穷。要把差异归到数值执行路径，必须先对齐 tokenizer、前缀、温度、候选过滤和重归一化；从过滤后的分布抽样却拿两份未过滤 logits 计算概率时，不能套用这个符号判断。另一个问题是评估人群是否换了：[MiniMax 的专家—学生蒸馏监测](https://www.minimax.io/blog/m4-rl-mopd)与上述同权重对照不同，说明应分开跟踪推理 token、工具调用等固定桶和各桶权重；不同结构的 rollout 占比变化，会移动总均值，即使桶内误差都在下降。它不是训练与生成的通用误差阈值，也不能把 teacher/student 或策略陈旧造成的差异归给 kernel。<!-- source-family:SF-2026-MINIMAX-M4-RL-MOPD -->

[受限 FP8 rollout/BF16 training 的同步 MoE 对照](https://arxiv.org/html/2512.01374v1#S4)中，更低的双 engine KL 没有保证更高任务分：on-policy 的 inference-route replay 没有增益，更新复用程度较小时 training-route replay 较好，较大时另一选择才更稳。它支持按失配来源和复用程度选择，而不证明某个 replay 或 clipping 对所有 RL 都必要、充分或达到模型能力极限。应共同保存两路概率、路由来源/版本、实际优化目标、组与长度分母、截断及每批更新数，并独立验自然部署路由下的质量；route 留存/传送、双 engine 求分、全部 rollout/训练和多预算回归均付费。目标偏差、支持或质量不合时，保较少复用、普通同步更新和原已验校正，不由 KL 更小或曲线更稳批准无偏、全局收敛和生产异步保证。

量化不能只作为独立 kernel 优化：RL loop 会让 rollout logits、reward score 与 update gradient 的误差经不同路径累积。数值 owner 应分别记录 rollout distribution drift、reward-ranking flip 与 optimizer update deviation，再决定哪些张量可用 MXFP4、哪些必须保留更高精度。低精度换吞吐和显存，却新增跨阶段误差耦合；一旦 verifier pass、KL 或 held-out capability 超出误差预算，应回退局部高精度，而不是只看训练 loss。

<!-- source-family:SF-2026-ARXIV-2605-20402 -->
exact-v1 §3 的 MXFP4 分解和 §6 实验只支持论文披露的训练配置；它不证明所有 RLHF pipeline 都可安全使用同一低精度策略。

低精度 rollout 与训练也不必对每种张量采用对称量化。权重来自同版同步、scale 布局与舍入规则相同时，两端可读取相同的 QDQ 权重；activation 却由各自 engine 在线重算，累加与算子路径已可能产生差异，再应用同一个粗网格也不保证对齐。因此应分别测权重离散化与激活漂移，不能从“训练和推理都用四位”推出同一 behavior policy。

一个[受限 NVFP4 MoE 分支](https://arxiv.org/html/2607.15810v1#S3)在训练端只对权重 fake-quantize、保留 BF16 activation，再由 rollout 对高残差通道增加补偿计算，主乘法仍用 W4A4。它提供按误差来源分责的替代路径，不是一般严格缩差或收敛保证；单一模型的短程对照也不能证明两项设计普遍必要充分。额外量化、残差筛选、数据移动和融合实现都计费，rollout 吞吐改善不等完整 RL 加速。应绑定两端版本、QDQ、实际激活与 logprob，并另验持出任务和完整训练成本；误差、质量或净预算不合时，保留普通同步、FP8 或 BF16 路径，不用更相近的局部张量替策略质量验收。<!-- source-family:SF-2026-ARXIV-2607-15810 -->

各自减小相对高精度参考的量化误差，不保证训练与 rollout 两条量化路径更一致。相同 trajectory、token 和 quantization site 可保存 rollout codeword 与 scale，再从训练激活的两个相邻 FP4 候选中选择更接近该 codeword 的值。完整信息只在相同候选和 scale 下不增加局部差异，不保证整网或 policy divergence 单调下降，也不消除异步策略陈旧。

Guidance 还需经历 GPU 缓冲、CPU cache、存储和训练端回载；只保后半层 mantissa/scale 是降通信的近似分支，不继承完整 codeword 的逐点保证。[TRACE v1](https://arxiv.org/html/2610.07767v1)的有限 MoE 对照仍有任务退步，少保层也降低质量；decode-only 吞吐不等端到端 RL 加速。配对、存储或校准成本不合算，或质量/陈旧样本未过门时，已有 ratio 校正、短 buffer 与较高精度路径仍成立。<!-- source-family:SF-2026-ARXIV-2610-07767 -->

多条不同权重的 RL pipeline 还可共享同一设备的不同 SM/显存份额：prefill、decode、工具等待与训练的资源形状互补时，spatial multiplex 能提高总吞吐；同一 pipeline 的 DP workers 则可把剩余长尾 rollout 合并到少数 worker，释放其余资源。这是跨 pipeline 资源分配和 pipeline 内尾部迁移两种控制，不等于单管线的异步 policy-staleness 容忍。Runtime 应保留 pipeline/model identity、各阶段和 microbatch profile、SM/memory interference、迁移 frontier 与 KV recompute 预算，不能把另一条训练的占用当空闲资源。<!-- source-family:SF-2026-ARXIV-2604-23838 -->

它增加 profile/lookahead、微批重排、迁移及 KV 重算成本，并依赖资源画像慢漂移。[exact-v1 §4–5](https://arxiv.org/html/2604.23838v1)的两 pipeline 汇总 tokens/sec 提高，与单 pipeline 平均 step 延迟增至约 1.48 倍可以同时成立；吞吐结果不证明训练质量等价、公平性或每个作业的 deadline 改善。画像失效、同卡争用或单作业延迟超界时，应回退独占/静态配额与普通同步/有界异步 runtime；更新端的 logprob、freshness 和 outcome gate 不因资源复用而取消。

### 异步 On-policy Distillation 需要 Sample Freshness

缓存 rollout 能复用昂贵采样并提高 trainer 利用率，在 policy 变化慢时是合理近似；长 horizon 或异步更新后，同一 buffer 同时包含 rollout drift 与 supervision drift，旧样本不再等价于当前 on-policy evidence。Runtime 因而要为样本绑定 behavior/teacher revision，并用 freshness score 决定接受、降权或丢弃，而不是只按到达顺序消费。

收益是允许有限异步而不把所有旧样本当作同质量监督；代价是版本状态、freshness estimator、样本浪费和估计偏差。漂移无法可靠估计时应缩短 buffer 或恢复同步生成。exact-v1 只在其披露的长程任务、模型、buffer 与 freshness controller 中验证该机制，不给出跨任务通用阈值，也不证明更高吞吐必然改善最终策略。

<!-- source-family:SF-2026-ARXIV-2605-17862 -->

即使两条学生轨迹一样新鲜，回放是否合适也取决于蒸馏目标如何比较该前缀上的 teacher 与 student 分布。[DistiLLM 首版 §3、§5](https://arxiv.org/html/2402.03898v1#S5)把改变比较分布的 skew divergence 与改变前缀来源的学生样本调度分开；同一 skew 目标下，以回放代替部分新生成节约了采样，但一些指令切片的 ROUGE-L 仍下降。把回放接到其他 loss 上也出现不同程度退步，不能把一组速度或质量结果变成通用复用比例。验收时保留同一目标、同一 teacher 和数据下的新鲜学生 rollout 对照，记录样本版本，并把新生成、回放和完整训练的费用同独立任务质量一起比较；漂移或质量越界就缩短回放窗口或恢复新鲜采样，不把旧轨迹当作当前 on-policy 监督。<!-- source-family:SF-2024-ARXIV-2402-03898 -->

可复用的监督也可以是另一模型训练前后的相对变化，而不只是一份训练后的 teacher 分布：冻结同词表 proxy 的原模型与更新后模型，用相同 token prefix 上的 log-probability 差提出奖励，再让 primary 相对自己的冻结 reference 更新。[一条受限迁移分支](https://arxiv.org/html/2607.11505v1#S3)由此分开“proxy 学到了哪些偏向”与“primary 原来能表达什么”；在固定输入与这三份冻结状态下，理想目标正比于 primary reference 乘相对信号的指数，不是直接拷贝 proxy 的绝对能力，也不保证跨 tokenizer 或多跳传递成立。Proxy 发现、两份 proxy 求分、primary/reference 前向、全部 rollout、温度选择及独立能力回归都付费，较少 transfer steps 不等整流程净速。有限同家族数学/代码结果中，primary 直接训练仍可能更强；按测试平均选择温度与统计外推的长训曲线不能替独立持出验收。相对信号、词表对齐或真实质量失配时，保直接 RL、可信示范/普通 distillation 与原 primary，不由 weak-to-strong 名称批准任意模型能力迁移、无损或稳定保证。

<!-- source-family:SF-2026-ARXIV-2607-11505 -->

样本足够新鲜，也可能因执行时长不同而在更新中失衡：在先完成即获更新准入的执行合同下，同一墙钟内，先完成的便宜动作更频繁进入batch，慢而高回报的动作尚未返回就被新policy压低。一条[受限代码Agent训练分支](https://arxiv.org/html/2509.01684v1)记录每次真实执行时长，按时长相对批均值缩放更新；这针对完成频率偏置，不替代behavior概率修正，也不证明一般队列下精确无偏。独立冻结模型只给代码加进度插桩，regex命中提供失败程序的partial credit，真正成功仍须交终局grader；冻结插桩者不使print成为步骤真值，更不能让policy自行打印来签任务完成。有限可初始化任务上的训练仍偏向快解，且小模型训练与frontier提示并非同预算，不能由局部胜率保证所有任务或更低总费。执行器、采样/完成顺序、时长量、插桩与grader版本应随behavior身份保存；慢任务、插桩调用、全部训练和独立验收均付费。队列模型不符、时长噪声或反馈不可信时，保留同步/有界等待、固定可信奖励与fresh rollout，不用加权消除staleness或隐藏失败人口。

<!-- source-family:SF-2025-ARXIV-2509-01684 -->

剔除一个 group 全对或全错能减少无相对 advantage 的更新，却不能把当时全错的 query 永久判成不可学。一个有界回放分支将 query 与旧 response 分开保存：周期性用当前 policy 重生成曾失败的 query，只有观察到新的混合 reward 才进入更新；补 batch 时则使用短窗口内的历史 response，保留其 behavior probability 用于分账。Re-evaluation 改变的是当前学习支持，response reuse 承担旧策略偏差，两者不能共用 on-policy 标签。<!-- source-family:SF-2026-ARXIV-2602-20722 -->

有限 group 的零命中不是成功概率零，当前重测也会受 verifier 和采样噪声影响；FIFO 容量、重测周期、reward 范围与新旧样本占比共同改变训练分布。[BAPO 有限1.5B～8B/三类推理任务的 mini-test](https://arxiv.org/html/2602.20722v1)支持这一 batch 构造分支，不签普遍正 policy-improvement 定理；变小的实际 batch 减少 backward 工作，故少 rollout 或相同步数并非整流程等预算。重生成、behavior logprob 重算、存储与调参均付费；reward 不可靠、policy 漂移难以估计或成本不合算时，保留 fresh rollout、短 buffer 与独立 held-out 验收，而不把旧成功轨迹当当前能力。

组内差异还可以按回答模式构造，而不只按当前是否答对选题。一个[受限dual-mode分支](https://arxiv.org/html/2511.16670v1#S3)先用基座多次回答的平均长度派fast/slow标签，舍弃中间长度及有限采样全对/全错的题；训练时半组在该模式prefix条件下续写，半组自由决定prefix，再以答案正确性和模式格式两项reward作全组中心化。它把模式示范与自主选择放进同组比较，不是把长度直接当reward或给每题真难度；标签依赖基座、prompt、长度阈值与原正确率筛选，不能当问题的永久属性。部署可由模型选mode，也可由调用者给prefix，但字符串只控制回答样式，不提供正确性、忠实性或安全保证。

独立标签/两路rollout/格式消费可描述，完整更新配方仍有必要缺层：forcedprefix放在systemprompt还是response、哪些位置计loss和oldlogprob、两种条件怎样进入统一ratio未完整绑定，印式KL正号与penalty措辞也不齐，不自行修符号或授原on-policy/无偏与稳定保证。有限Qwen2.5VL/已筛任务中，无label更短却可更差，去dualRL仍保大部分收益，错选fast的题强制slow又可能恢复，故筛人口、训练和mode控制不能拆成唯一因果。阈值和数据规模改变均有任务波动，MC幻觉benchmark不认证开放生成事实，少tokens也不等同质量或墙时净速。全部原label采样/正确性筛选、forced/free rollout、参考/KL与更新、阈值搜索及独立模式/质量回归均付费；标签、behavior身份或预算不合时，保原fresh rollout、固定经核模式与可靠verifier，未闭混合更新仍隔离，不由更短平均输出批准任意难题的最优预算。
<!-- source-family:SF-2025-ARXIV-2511-16670 -->

全正确group也可以产生另一类训练信号，而不只被过滤：先采并验证半组，仅在这半组全对时把后半改为重写已有reasoning、再接原问题与改写内容续出答案；最终重新验证全组。一个[受限self-rewriting分支](https://arxiv.org/html/2511.16331v1#S3)在最终仍全正确时才按rewrite身份给予偏好，否则沿用正确性reward，再把两类样本交同一batch消费。这里“simple”只表示有限采样恰全对，不等题目已永久掌握；全正确组从原先无相对信号变成新偏好，且后半的行为人口已经改变，不能称原objective与所有reward信号原封不动。

这条条件生成与重标设计可独立描述，但重写的editor上下文、后续答案与原query更新之间，token mask、behavior likelihood/old logprob和序列身份尚未完整绑定，不在此补成精确on-policy或无偏GRPO recipe；advantage除5也不等AdamW、clipping和weight decay全过程的学习率除5。Qwen3/DeepMath有限比较中，小模型均值与部分大模型任务仍退步，随机重写的反侧支持有条件选择而非普遍“越短越好”；LLM文字judge更喜欢改写也不认证内部推理忠实。两阶段生成/验证、rewrite及续answer、judge、训练和独立正确性回归均计费，不把作者约10%开销声明外推到未披hardware/precision的完整生命周期。Verifier、行为身份或质量费用不合时，保原fresh rollout与正确性目标、较窄重写人口及独立held-out验证，未闭的原策略消费与优化保证继续暂缓。
<!-- source-family:SF-2025-ARXIV-2511-16331 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20863:start -->
当 RLVR rollout 包含长尾生成与工具等待时，job-local 的同步、异步或 colocated 优化仍可能让 trainer 与 rollout
资源交替空闲。Cluster-level orchestrator 可以跨任务调度 rollout、training 与 tool capacity，并用 backlog 和阶段
状态重分配资源；它改变的是集群控制面，不改变 reward truth。收益是减少阶段性 idle，代价是 policy lag、跨任务
公平、抢占恢复和状态传输。作者集群与 workload 之外，若 lineage、隔离或 SLO 无法保证，应回退 job-local pipeline
或静态资源预留。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20863:end -->

### 参数空间的 Reward 仍需验证兼容性

Reward 也可以筛选参数扰动人口，而不只沿当前 policy 的轨迹反向更新；若部署仍能承担多模型投票，保留 rewarded specialists 最直接，要求交付单一 checkpoint 时却不能把各自高分等同于可相加。[一个受限 consolidation 分支](https://arxiv.org/html/2605.31494v1)先由 reward 提出平均方向，再按相对该提案的 alignment 与正交 dispersion 重加权，随后以分离的 construction、validation 和 probe 数据决定接纳、步长或保留 base。它不通过模型反传，却仍支付扰动评分、新组合模型评价、物化与回归；不同人口预算及 cached-score 口径不能签发总体省费。有限可验证任务上的单模型改善不保证保留 ensemble 全部专家，candidate-wise 置信界经选模也不成为联合成功保证。应把人口、reward、folds 与候选 lineage 绑定，兼容性或独立回归不稳时保留未更新 base、单扰动/ensemble 或成熟梯度后训练，不让支持集高分直接取得参数 commit 权。<!-- source-family:SF-2026-ARXIV-2605-31494 -->

## Evaluation 必须独立于 Reward Model

最后把所有分支拉回同一验收问题：脱离训练尺子以后，任务、原能力、风险与全部费用是否仍值得？独立评价不意味着另一个同源模型天然无偏，而是尽量使用未参与优化的任务、标签人口与检查路径，并保存它们的限制。

至少要比较：

- Human preference win rate 与置信区间。
- Task correctness / verifier pass rate。
- Reward score 与 KL divergence。
- Response length、refusal 和 style shifts。
- Pretraining/SFT capability regressions。
- Safety、bias 与 adversarial prompts。
- Rollout throughput 与每次有效 update 成本。

如果最终 Evaluation 仍使用同一个 Reward Model，训练与评估共享漏洞，无法证明真实质量提升。

安全训练的独立回归还须同时保final answer与whole visible trace，并区分内容judge/拒答率、合法效用与reasoning正确；只改最后答案可能漏掉前段可见风险，整段judge又有更长文本的触发机会。[受限SFT-vRL安全对照](https://arxiv.org/html/2512.01848v1#S3)在相同prompt分布比较训练分支，却未匹配teacher标签/reward先验、epoch/rollout和全部token预算，不能归RL普遍优于SFT或reasoning本身致险。打开thinking仍改模式/输出人口，四措辞token的teacher-forced entropy不是实际探索次数或安全机制因果。训练/teacher/reward版本、trace可见权限、judge与良性/有害/能力人口须共同保存，全部数据、SFT/RL与old-ref/rollout、选点和独立效用/风险回归均计费；局部GPQA等反退保留，不用更高拒答代签安全。Reward、人口或质量不合时，保原model、较窄已验训练与可信输出/工具gate，不由安全分或更低entropy批准全能力无损、真实effect安全和通用训练优越性。<!-- source-family:SF-2025-ARXIV-2512-01848 -->

把多个 reward 组成 ensemble，也不自动补齐未被任何判据覆盖的质量维度：图文相似度、对象定位和总体偏好可以各有用途，却共同漏掉局部结构 artifact。诊断这种盲区，应固定同一 prompt，用独立人判的有/无 artifact 成对样本分别测 reward 的排序和 tie，再核对训练真正优化了哪些维度；总体分数上升与局部结构改善不能合成一个结论。辅助视觉 detector 可以补充观测，但其二标签归一分数仍是 proxy，训练/提示优化人口与独立诊断人口的切分、校准和误判须另验，不能把同一批诊断对上的读数当外样本准确率。新增标注、视觉判别、提示搜索与训练调用也要计入总预算；某些 reward 组合加入 detector 后仍可能退步，证据不足时保留独立人审和受控样本评价，并回退保守训练，而不是以 ensemble 数量宣称已消除 hacking。

决策准确率与“模型能否识别自己会错”还可能反向移动：在固定四类工具决策的有限对照里，直接奖励动作标签提高行为分数，却使正确与错误response的PPL分布更重叠；加入组内两者PPL差作为奖励系数后，可分性才恢复。这里PPL来自整个回答的token概率，受措辞、长度和payload影响，分布重叠下降也不是事实概率已校准；policy更新后正确/错误人口改变，不能当固定答案对的因果比较。应在独立冻结的任务、标签和协议上分验行为质量、正确/错误区分与概率校准，而不由一个轴替另两个签字。关键turn标签若由读完整轨迹的模型产生，还须另验其前视与类别平衡偏差；标注、全部rollout、概率评分及回归都计费。信号不稳时保原独立任务评价、保守更新与人工决策gate，不由低PPL认证工具调用正确、可执行或安全。 [受限原件](https://arxiv.org/html/2606.06976v1)。<!-- source-family:SF-2026-ARXIV-2606-06976 -->

同一模型既理解又生成时，训练耦合也可发生在样本配对层，而不是把两类reward直接相加：先让理解问题和生成条件围绕同一图像，或检索出语义相近的图像对；每种任务仍在自己的候选组内计算相对advantage，再由共享的pair相似性权重调节两路更新。它保留各task的reward尺度与组内比较，却不让相似度成为答案正确性或生成质量真值；同一pair权重也不是逐步过程credit或梯度已无冲突的证明。

[PairUni的受限联合训练](https://arxiv.org/html/2510.25682v1#S3)同时改变配对数据、合成标注和更新支持，不能把整体收益全归权重，更不能由一项生成/理解均分批准另一方向无损。各task的group、零方差处理、pair来源/筛选与相似性变换须共同保存，单调变换仍会改变低分pair的相对权重；全部标注/检索、两路rollout和reward、训练与旧能力回归均计费。配对支持、单方向质量或总预算不合时，保独立task采样、原单任务/统一监督训练及可信独立评价，不由“成对”或共享advantage批准通用互促。<!-- source-family:SF-2025-ARXIV-2510-25682 -->

### 训练停止不能只看 Training Loss 或 Reward Model Score

固定训练预算、training loss 与 Reward Model score 在代理指标仍能代表下游质量时，是成本最低且最容易复现的停止依据；但 policy 持续优化同一个 proxy 后，reward 可能继续上升，而独立任务质量已经进入不可恢复的下降区间。此时，停止判断必须引入带版本的外部 Evaluation Run：Evaluation 系统产生按时间排列的 downstream quality evidence，RLHF controller 根据持续下降、观测不确定性与 patience window 提出 stop proposal，训练作业 owner 决定是否提交停止，GPU Scheduler 只消费随后产生的资源释放事件，不拥有 reward 或质量真值。

这条反馈链可以减少继续训练坏 checkpoint 的时间并更早释放 GPU，但代价是额外评测、反馈延迟、judge drift、错误早停和多租户公平性压力。单点下降不能直接终止作业；信号不足时应回退固定预算、要求连续多个窗口确认或进入人工 gate。现有实验只来自离散事件模拟：Poisson 到达、slot 化 GPU、两分钟抢占以及参数化的 LoRA/DPO/RLHF 学习曲线；它没有证明生产 workload、生产 SLO 或真实集群中的通用收益。

<!-- semantic-body-binding:SF-EVALSTOP -->

### Alignment Midtraining 的规则保留需要单独 Stress Test

在中期训练加入安全/行为规则，可以比末端少量 post-training 更早塑造表示；但随后少量冲突数据就可能擦除这类行为，而总体 loss 和通用能力仍看似正常。训练 lifecycle 应把 rule retention 作为独立状态：冻结规则版本与冲突强度，沿后续 checkpoint 持续评价，并把“当前遵从”与“对后续训练扰动的稳定性”分开。<!-- source-family:SF-2026-ARXIV-2609-20412 -->

持续 stress test 增加 checkpoint、对抗数据和安全评估成本，也可能过拟合已知规则表达。作者实验不证明所有 alignment 都脆弱或 midtraining 无效；稳定性不足时，应加强数据 rehearsal、post-training/release gate 与运行时 guardrail，而不是仅依赖更早注入规则。

### 错误 Reward 的修复边界取决于 Update 是否已提交

发现个别 reward 错误后，最朴素的做法是改正分数，或在下一轮补一个方向相反的奖励。前者只在 optimizer update 尚未提交时是原位修复：系统应保留原始 trajectory 和 evaluator revision，用修正后的 reward 重新评分，并重算所有派生统计。若错误分数还决定了哪些候选入选，先从原候选池重做选择；只留下胜者时，补评它无法找回被错删的答案。PPO 需要重算 return、advantage 和 critic target；GRPO 中一个样本的分数变化会改变整组均值，方差与其他成员的 advantages 也可能变化。若已经累积了受影响的梯度但尚未提交，还要撤掉这部分贡献再重算，不能只补丁单个标量。

一旦 update 已提交，修改存储的 reward 不会撤销已经发生的状态转移：模型参数、optimizer moments、critic 以及随后的 rollout distribution 都可能已改变。“补一个反向 reward”也不是逆操作，因为它作用在新参数、新 optimizer state 和新采样路径上。若污染范围小且独立回归未见恶化，可停用错误 evaluator，丢弃不再满足 support / freshness 的旧样本，再从新鲜 rollout 继续纠偏；这是 compensating training，不是精确撤回。

若错误是系统性的、影响跨越多个 updates，或已观测到能力与安全回归，可验证的路径是回退到污染前最后一个可信 resumable checkpoint，再用修正后的 reward contract 重放受影响区间。这通常不需要从 pretraining 开始，但要求 checkpoint 同时恢复 actor / critic、optimizer、scheduler、随机性、数据与 rollout cursor，并把 reward / policy revision 写入 lineage；只有 weights 时只能 warm start，不能声称继续原训练轨迹。

这里的 owner 边界必须清楚：本章拥有 reward / evaluator revision 与纠错决策；第 32、33 章分别拥有 PPO 与 GRPO 的派生统计重算；第 35 章拥有可原子恢复的训练状态。工程上是以重放成本换取纠错确定性；若没有 reward lineage 和可信 checkpoint，系统只能估计污染边界，不能证明错误已被完全消除。

## 本章在知识树中的位置

```text
SFT policy
-> candidate rollouts
-> preference pairs
-> Reward Model
-> reward - beta * KL
-> PPO / GRPO policy optimization

preference pairs + reference policy
-> DPO direct optimization
```

本章是 demonstration learning 到 preference optimization 的桥梁。第 32～34 章分别展开具体 objective；第 35 章负责保存 policy、reward/value、optimizer 和 rollout-related state。

## 从机制演进到系统设计

回到订单中的 A、B。库存和扣减规则足以核对是否放行，却不能决定用户要不要看算式。任务稳定、比较能覆盖新候选时，固定判据与评分器便于重放。若回答已经普遍满足旧判据，先核目标用户能否继续区分它们。用户也认为无差别，就不必为了制造分差而改奖；用户仍在意的错误被漏掉，才值得补判据。标注者、反馈时间和适用领域都可能变化，应分别保存偏好样本、判据与提示、评分器、策略和独立评审的版本。

要改变哪一环，取决于失败发生在哪一步。动态判据能追踪新错误，也可能同回答者一起迎合评审；从偏好提炼提示便于撤销，却会把错误规则带到每次请求；在学生访问的前缀上蒸馏能补覆盖，却不保证教师在那里可靠。用冻结的留出任务和独立结果决定是否接受新增费用，保留可回退的静态判据、SFT 或人工裁决。若还要把更新方向的差异归因于目标，须另查训练数据、步数、初始化与学习率响应。

## 自检问题

1. 为什么 preference comparison 能表达 SFT demonstration 缺少的信息？
2. RLHF pipeline 中至少有哪些模型状态？
3. Bradley-Terry model 为什么只约束 reward difference？
4. 小例子的 reward score 为什么不是绝对质量？
5. Candidate policy version 为什么影响 preference data？
6. KL penalty 约束什么，又不能保证什么？
7. Reward hacking 为什么比普通分类误差更危险？
8. Sequence reward 怎样产生 token-level credit assignment 问题？
9. RLHF rollout 为什么会把推理成本带入训练？
10. PPO、GRPO、DPO 在 pipeline 中分别替换哪一部分？
11. Verifiable self-play 为什么仍需在 task diversity 与 verification reliability 之间取舍？
12. Preference optimization 在什么条件下会改变条件输出分布，而平均 KL 又为什么不能证明每个 slice 都被保留？
13. Latent capability、elicited behavior 与 system capability 为什么不能由一次 RLHF 结果互相替代？
14. 同样一组订单回答，评审偏长、评分器偏长、策略越来越长分别需要什么对照？如果长版补全了用户真正需要的依据，还应降低它的分数吗？

## 小结

RLHF 把相对偏好拟合为 reward，再在 reference policy 约束下优化生成策略。它比单一 demonstration 更能表达“哪个回答更好”，也让训练目标依赖标注 process、Reward Model 泛化和 policy rollout distribution。

这条 pipeline 的核心风险是代理目标：policy 会优化 Reward Model 能看见的东西，而不是自动优化所有真实需求。异步样本 freshness 与 prefix-aware credit 进一步说明，监督信号还必须携带 policy revision 和因果归属。可靠 RLHF 必须把 reward、KL、独立 Evaluation、数据 provenance 和多模型训练状态放进同一个控制闭环。

当 task generator、validator 与 policy 一同进入反馈循环时，curriculum 本身也成为需要版本化和独立评估的训练状态；可自动验证不等于任务分布自然充分。下一章 [PPO](./32-ppo.md) 将固定这份 reward/reference 合同，继续推导 return、value baseline、advantage 与 probability ratio 如何形成一次可核对的参数更新，而不再替奖励来源作质量担保。

## Review notes

- [Daily 2023-06-06](../../papers/2023/06/06/README.md#4-证据与知识整合)：细粒度人类反馈 v1 §§2、4.2–4.5 按各评分器输入、损失支持和段末回填分账，不把回填时间作评分已知时间。

- `SF-2023-ARXIV-2312-00886` — [Daily 2023-12-06](../../papers/2023/12/06/README.md)，来源窗 12-05 BJT。[v1 §6、§7.1](https://arxiv.org/html/2312.00886v1#S7.SS1) 只支持整答与逐前缀归一化的对手采样区别；不采用 v1 的采样 KL 写法，不外推收敛、真实人类偏好或通用效果。未复现代码。独立写前、实际写后见当日报告。

- `SF-2023-ARXIV-2312-09390` — [同期原件](https://web.archive.org/web/20231214191222id_/https://cdn.openai.com/papers/weak-to-strong-generalization.pdf)，[精确文本 §§3–6](https://arxiv.org/html/2312.09390v1#S3)，[Daily 2023-12-16](../../papers/2023/12/16/README.md)。只采三条参考、弱偏好训练反侧和独立评价；不外推到策略 RL、模型能力上限或生产安全。未复现。
- `SF-2025-ARXIV-2501-13011` — [Daily 2025-01-24](../../papers/2025/01/24/README.md)，[MONA 精确 v1](https://arxiv.org/html/2501.13011v1#S3) §§3.1–3.4、4.2–4.4、6，采用信用窗口与监督前视的分离及其受限反例，不采用有害行为细节或一般安全保证，未复现。

- `SF-2025-ARXIV-2501-07301` — [Daily 2025-01-15](../../papers/2025/01/15/README.md)，[精确 v1](https://arxiv.org/html/2501.07301v1#S3) §2–4.2：只采用续写值与当前步骤正确性的区分、错误位置共识准入和双重验收。保留有正确终答的错误轨迹、末步分布诊断、候选与标注人口限制；未复现，写后复核见日报 §6。

- `SF-2025-ARXIV-2507-20150`，Daily 2025-07-30（07-29 BJT），[Policy Cliff v1](https://arxiv.org/html/2507.20150v1#S4) §§2/4/6。只采用有限、固定转移、折扣 MDP 中最优 Q、点态硬选择及固定正温度熵正则最优分布的区别；`margin > 2δ` 是复核者的充分性推导，非论文实测，不外推神经 RL 或有限步优化。指定 reference 的 KL 目标不变，不以软分布连续保证 greedy 或安全。[主会话独立 POST](../../papers/2025/07/_sources/daily-20250730/REVIEW_POLICY_CLIFF_20261123.md#实际写后通过)已通过新段、两侧正文和本注；仅签该写入，不签整日，无实现、运行或复现声明。

- `SF-2025-ARXIV-2511-08325` — Daily 2025-11-13 补查，R29 必要证据已独立复核；区分过程分训练、搜索取分和 PPO 终步使用；保留固定轨迹及任务边界，不采普遍等价或跨链路倍率。 预审与写后结果另见本日报 §6。

- `SF-2025-ARXIV-2507-05197` — Tesla，Daily2025-07-09窗July8；R97 exact-v1§3～4/T1～2/A1～2/B2～3复用，2+2+2=6，仅policy-provenance pretext→reference-conditioned RM读出深入。保Eq3不推Eq6距离、topreference权限/所有baseline取优、巨大预训/PPO费用及HumanEval/MuSR反退；不采KL标定或泛安全律，未核实现复现。PRE/SAVE/全自读/同solePOST后到。

- Daily2025-07-12 / K2-B，2+2+2=6；writer消费same sole R33实际必要原证，具体终局监督分段之外，用verifiable onpolicy不断更新critic再服务非verifiable任务差额深入；§13完整稿/R42 PRE通过。正文保局部条件、关键反侧和全部费用，未核实现/复现；actualPOST只以后到本日REVIEW为准。

- `SF-2025-ARXIV-2507-04250` — Tesla，Daily2025-07-09窗July8；R40 exact-v1§3～5/T1～4/A/C1～2复用，2+1+2=5安全域，仅anchors/周期重估refusal轴→逐样本目标投影→参数层训练接口深入。保64+64/层范围与detach未闭、Gemma安全94→92.5/MT6.43→6.33/全费；不采最小唯一电路/全任务无损，未核实现复现。PRE/SAVE/全差额自读/同solePOST后到。

- `SF-2025-ARXIV-2507-07981` — Daily2025-07-12；exact-v1 §3–5/7.1，3+1+2=6，仅IM/EX读口的token-shift反证gap深入。保domain-shift反侧、固定hidden/单token理论条件与三seed有限对照；未核实现复现，PRE/SAVE/自读/POST依本日实际层。
- `SF-2025-ARXIV-2507-07375` — Daily2025-07-12；exact-v1 §3–5必要，2+1+2=5，仅共享BT+MSE双head接口gap深入，保gold RM proxy、分项退步、额外监督与理论假设，不采普遍抗hacking。未核实现复现，PRE/SAVE/自读/POST依本日实际层。

- `SF-2025-ARXIV-2507-03167` — Tesla，Daily2025-07-09窗July8；same sole R18 exact-v1§3～6/T1复用，2+1+2=5安全域，R104 gap仅caution trace→方向→activation/prompt两权限深入。保预筛116、.78/.69增强-v.71基础、v1能力未测/current具名副作用和全费，不回填v4四模型/无损或唯一因果，未核代码复现。PRE/SAVE/全差额自读/同sole实际POST后到。

- `SF-2025-ARXIV-2507-05458` — Daily2025-07-10/Jul09BJT，exact-v1 III–VII/Alg1–2/TableI，2+1+2=5；仅外层environment design/内层trajectory pair反馈取得差额深入。保已知MDP/linearfeature/Boltzmann、10模拟权重用户/VAE与BO/MCMC/多policy训练全费，不授真人偏好、LLM收益或净省费，未核代码/复现。PRE/SAVE/selfread/actualPOST以本日实际后到记录为准。

- `SF-2025-ARXIV-2507-22219` — Daily2025-08-01，2+1+2=5；exact-v1 §2/3.1/4.1/4.4及sole必要域标准充分，仅candidate-conditioned teacher refinement→moving reward-reference差额深入。保先400K/方向SFT与5KRL、COMET/reward共源、Qwen规模口径不齐和source未给月份/关系反侧/全费，不授teacher真值或跨域净收益，未核实现复现；PRE/SAVE/fullselfread/solePOST依本日实际事实。

- `SF-2025-ARXIV-2507-22853` — Daily2025-08-01，2+1+2=5；exact-v1 III–V/TableI标准六要素及受影响的「判别测试双重消费者」差额采用域。只采先test再patch的条件/监督分工，保fixed-code特权、合成5421/1358人口、1.5B CodeContests联合39.85<单repair41.83及Qwen3-4B HumanEval覆盖反退、全费；不采ELBO严格等价/真实rootcause/普遍更优/代码复现。证据与实际PRE/SAVE/POST见本日_sources的RESEARCH/REVIEW。

- `SF-2025-ARXIV-2512-15662`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1§3–4/Eq1–13/T1–5/testselection，R37；仅reason-v-critic rewardmask gap深入。保Qwen1.5B/G16/SFT500/RL1200/8000+4000tokens、answerF1 97.2→73.5/P8反退/8infer非8train、HWprecisionCIwallSLO ND/全费，未核代码；PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2512-15528`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1§3–4/T5–6/T9，R28；仅heuristic target→confidence-token SFT→correctnesslogscore RL gap深入。保143446/6:3:1/Qwen2.5VL7B/visionfreeze→unfreeze/b8/lr1e-5→4e-6→1e-6/KL.01，c0/1未闭/二阶段accuracy退/binaryECE4.76劣对照、95%CI独立层/HWprecisionGwallND/全费，未核代码；PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2512-15405`；Daily2025-12-19补Dec18；2+1+3=6，exact-v1§3–5/B1–3/C3必要理论/实验§36；仅posterior gate的reward消费资格gap深入，保有限tabular/可实现prior条件、NormalGamma与confidentwrong反侧/Emax跟踪、500seedChainLoop与20seedDeepSea/line-search/PSRLclip，未验长附录全proof不授minimax/第一或“同solver必优”；HWprecision/全wallND、全费，未核代码运行，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-15000`；Daily2025-12-19补Dec18；2+2+2=6，exact-v1§2–3与必要LCB分期/对照§25；仅函数步骤软标签/PRM更新/终局meta反馈gap深入，保Betty1unroll、Qwen3Coder30BA3B生成/Qwen2.5Coder3BPRM、601旧/131新题/teacher pretrain污染未证、o4mini高模式四候选80.9对ORM79.4/不修标签80.2及HWprecision/全wallCI ND，全费、未核代码复现；完整PRE/SAVE/自读/actualPOST依本日。

- QUADS（SF-2026-ARXIV-2607-15810，Experimental）：[exact-v1](https://arxiv.org/html/2607.15810v1) §3.1–3.3/§4.1–4.4、Fig2/3/7/8、Table2。只采用weight/activation两端误差分责的受限分支；Eq17/22一般严格缩差、engine不可消除floor、普遍必要充分和完整RL加速均不采用。单25B MoE/Blackwell/260steps，QAT-only已避collapse，残差另有计算和融合成本；未复现或核代码。

- `SF-2025-ARXIV-2512-09212` — Daily2025-12-12补Dec11；2+2+2=6/R20，R69 exact-v1式2–5/Alg1/Experiments/T2标准必要。唯一Ch31组内reward-logpolicy冲突提案→外部反馈→RM/PPO消费gap局部深化；保tau是agreement、reference/beta口径、Pythia6.9B/1B/N8/单轮无限预算、shared proxy/反退与全费，不授独立human标签/有限成本效率。未核实现复现，完整PRE/SAVE/selfread/sole POST据本日。

- `SF-2025-ARXIV-2512-06109` — Daily2025-12-10补Dec09；原2+1+3=6，sole R65 exact-v1 §2–8/式1–49与A对应Bellman归纳/式50–62标准必要复用，writer仅§4核两KL/辅助transition的Ch31具体gap。保finite horizon/full Markov、λP正/λS正负的min/max、Dirac绝对连续退化、同步λ正特例与全部求解费；不采印式17的Vt索引/§6.2全min、任意trajectory tilt或近似更新自动下降。未核B全组合proof/代码复现、无实测benchmark不索硬件；完整PRE/真实SAVE/全新增自读/same sole actualPOST以后到事实。

- `SF-2026-ARXIV-2607-11505` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §3/4/6/B1标准必要及relative-proxy/primary-reference差额深入。保同家族/同vocab、固定state目标与onpolicy人口区分、test选λ、70后400外推/codeMean16-v8张力及proxy发现/四policy全费；不授精确多跳/跨tokenizer迁移、净速/收敛。未核代码/复现；实际PRE/SAVE/selfread/sole POST以后到本日canonical计。

- `SF-2026-ARXIV-2607-11432` — Daily2026-07-15补Jul14；2+1+3=6，exact-v1 S2–5/D1–3标准必要及feedback-type差额域深化。仅冲突型incomparability非indifference/缺证据的四类接口，保MOBT参数/目标条件、nonconvex与synthetic expert/no-human、test/validation身份未闭及全标签/拟合费用；不采未复核完整proof/一般KL界、真人目标真值或下游RLHF/Pareto保证。未核代码/复现；真实PRE/SAVE/selfread/sole POST依后到本日canonical记录。

- `SF-2026-ARXIV-2607-07836` — Daily2026-07-11补Jul10，2+1+2=5；exact-v1 §4.3/5.1/5.5.3/5.6/6必要及R8/R16/R32实际owner/PRE通过后保存08834后单段。保union集合粒度v实例/文本顺序、proxy非真值、RL子任务反退与输出长度/TP并发异条件；未核全合成集/实现/复现，actualPOST以后到本日REVIEW为准。
- `SF-2026-ARXIV-2607-07859` — Daily2026-07-11补Jul10，2+1+2=5；exact-v1 §4–6必要及R8/R16/R32 owner/PRE通过后保存Policy objective标题后单段。保θ相关normalizer、KL-vsurrogate/正反馈映射非严格等价、离散动作/反馈重叠/Walker反退，不授安全/连续域保证；未核全理论/代码/复现，actualPOST以后到本日REVIEW为准。

- `SF-2025-ARXIV-2511-15171` — Socrates，Daily2025-11-21补Nov20；§308事前2+2+2=6，§312 exact-v1 II–VI/III-A–D/IV Alg2实际必要，未读全Appendixproof。仅原独立DDP逆cost中心的PE动力学估计→H/c residual/gradient→cost消费者gap深入；保线性dynamics/正定候选/最优示范与gauge、T3梯度FD差4.18e−12只是有限正控、LQRTh2阈值空域/δ口径反侧及全费。不用DDP代签原LQR收敛，不采唯一人意图/任意nonlinear dynamics/安全/完整recipe；未核原曲线像素/代码或原实验复现。完整PRE/SAVE/fullselfread/same sole实际POST只后到真实层。

- `SF-2026-ARXIV-2607-04590` — Daily2026-07-08补Jul07，2+1+2=5标准必要root独核；仅attention×gap/default不可识别和near-tie歧义差额深入。保marginal reducedform非一般Shannon推导、聚合环流非唯一attention、用时内生/感知对照与全费；不授真实效用恢复或全域标注收益，未核实现/复现。实际POST以后到本日REVIEW为准。

- `SF-2026-ARXIV-2611-07066` — Daily2026-11-07/Nov06，exact-v1 §3.1–3.3/Eq5–6/8–20、§4/6必要，2+1+2=5；消费 TRAINING 初次Source与非Source reviewer nov07_arxiv_system 实际 owner/完整 PRE，只有intrinsic目标与reference joint extrinsic-feasibility差额深入。保全支撑真adv/共同reference和同步candidate资格、samplecritic/PPO不继承、outer经验MC仅筛预算且未过筛非policy回滚、全费与回退；不授逐步不退、独立置信证书或免调参。未核代码/全附件/复现。作者真实SAVE/完整双肩及本人注自读后交实际POST。

- `SF-2025-ARXIV-2511-16077` — Avicenna，Daily2025-11-22补Nov21BJT；§209事前2+1+2=5，exact-v1 Sx3–5/T1–7标准必要，§210奖励/权限触发深入A1–6、A8/H3–6与A9文字；原A1完整PNG实际view，未读全A7图/视频或代码运行。仅mask派生描述/72B离线五维档→三预算→cue生成GRPO长度乘因子的训练差额；保GT权限/训练随机-v-推理sampler、reward负值/负点合式未闭、端点/终止/非在线、3B反退/预算test选点与全部费用。采帧→box/正负点→SAM2→XMem是实际consumer不授mask真值，不采在线难度oracle/完整recipe/全链净速。完整PRE/SAVE/fullselfread/same sole actualPOST以后到为准。

- `SF-2025-ARXIV-2511-16670` — Daily2025-11-22补Nov21；exact-v1，2+2+2=6；sole R108实际§3–5/Eq1–4/T1–4/A自然训练集/B阈值/3B域/T6首必要完整采用，writer另核3.1 label/3.2 mode与hybrid定义。v1已含prefix/manual，不误记仅v2。仅标签→两种rollout条件→格式/正确性组内消费gap深入；保forcedprefix/lossmask/oldlogprob/ratio与KL符号未齐，筛人口/质量反退和全部费，不授无偏精确recipe/真实难度或复现。

- `SF-2025-ARXIV-2511-16331` — Daily2025-11-22补Nov21；exact-v1 §3–5/Alg1/T1–3与A1/A3/A4，2+2+2=6，条件半组选择/重验与重标reward gap深入。只采独立数据/奖励设计，原query likelihood/mask、无偏与AdamW缩放等价未闭就近暂缓；保小模型/任务反退、judge非忠实与全费，未核代码/复现。同sole完整PRE后方可SAVE/actualPOST，未预日级完成。

- `SF-2025-ARXIV-2511-16043` — Avicenna，Daily2025-11-22补Nov21BJT；Agent0 exact-v1 §3/Alg1/§4.1–3/T1–5/A.1/A.3/D.1-T9，事前2+2+2=6，标准后仅tool-conditioned课程→冻结任务池/多数label→executor更新的具体gap深入。保共识/marker非真值、δ范围冲突/未闭f不补recipe、peak checkpoint/mean32与pass1分责、baseline/课程预算/局部退步及全费；不采持续自改进/zero-prior或执行安全。未核源码/运行，完整PRE/实际SAVE/fullselfread/sole磁盘POST只以后到事实，不预签。

- `SF-2026-ARXIV-2607-01392` — Daily2026-07-04补Jul03；exact-v1 §3.2–3.5/4/T1–2/AppB，2+1+2=5，仅同response跨preference contrast/auxgrad支路具体gap深入。保sharedparameter非函数独立、RM权限/CRD反侧、2-v3epoch与全部生成评分费，不授精确MI/Pareto/真实安全。未核代码/复现。 root必要Source/实际owner/完整PRE已通过并授本指定单段及本人注窄位；作者实际保存，写后自读/唯一实际POST以后到本日记录，不预I。

- `SF-2026-ARXIV-2606-31876` — Daily2026-07-02补Jul01；exact-v1 §3–5/Limitations，2+2+2=6；只模态activation centering/单侧gate与距离步幅，保neutral校准、gate非真实safe、Qwen3.5明显utility回退及全部费用。不采球等训练支持/通用安全；R9必要与完整PRE经root核，SAVE/selfread/POST以后到canonical实际层，未运行接口/攻击。
- `SF-2026-ARXIV-2606-31748` — Daily2026-07-02补Jul01；exact-v1 §4–7，2+2+2=6；只reason/answer分评分/advantage接口，保TARS权重平均、双轴安全/compliance、proxy/二次均值非Pareto及全部费。不采危险reasoning部署许可；R9必要/完整PRE经root核，真实SAVE/selfread/POST依本日实际层，未运行攻击payload。

- `SF-2025-ARXIV-2511-14565` — Cicero，Daily2025-11-20补Nov19BJT；Masked IRL exact-v1/旧SAFETY_TAIL AB窄P/Ohm24/R6联合日界，currentv2Mar30'26/ICRA只字段不回填。writer§344正式必要前2+1+2=5→§346 III/IV-A–D→§347另V/VI/-B/T1及Fig3/5+legend四SVG200实际rsvg渲染view像素，sole R524有限独核。仅语言state relevance/示教-reference澄清→无关维扰动softloss的reward梯度消费者gap深入，非硬删state/唯一IRL reward或全域不变；Uniform正扰动/误mask/坐标支持保。GPT4o mask/GPT5澄清五轮按GT选最准确轮是额外oracle，T1 recall .910→.882退/precision .531→.705/F1 .670→.783非allmetrics提高；242prefs/五手设features/已知19D/5seedSE非真人总体。Fig3 dense train某点LLMimplicit弱LC，40trainpref1kepochs后30testpref100epochs适配、demo轴1/2/5/10/20/30-vcaption all10保，4.7×非全费。2expert/1200demo/50prefs/12配置各2同startgoal，Fig5约61/62/61/67/68 winrate及AvgRegret非错caption lowerwinrates；有限pool离散regret非连续/实机执行保证，explicitOracle variance非必0不私补testmask。单L40/LR.001/B512/MLP128-256-128/λsim10-real1，GPTsnapshot/precision/ISproposal/全steps-call-wall-$ ND。全标定示教/参考-GPT/GT选轮增广、T5-FiLM/IRL扰动/目标适配与独立真实任务/旧偏好费，原明确指令/可信demo/LC-RL/no-mask-弱prior/controller退路保；未全prompt/code/机器人运行或复现，不授安全/唯一真意图/净速。PRE/SAVE/fullselfread/sole实际POST仅真实后到。

- `SF-2026-ARXIV-2606-27739` — Daily2026-06-30补Jun29；exact-v1 §2–5/limits与必要C1–C4，2+1+2=5；sole R25首次必要/作者采用，仅outcome-MIL pool与单调prefix事件/弱标签差额深入。保stopgrad非fullriskgrad、训练pool-v部署step-product、PQM反侧/阈值选择/无多run与全费；不采全F人口定理/有限收敛/回溯或RL保证，未核代码复现，PRE/actualPOST依本日REVIEW。

- `SF-2025-ARXIV-2511-11373` — Maxwell，Daily2025-11-18补Nov17；MarsRL exact-v1 §2.1/3–5/T1–3必要，2+2+2=6，仅角色label/同输入group→角色输出就绪训练gap深入，原P/联合日/current复用。保finalanswer非逐句critic真值、goldadaptive采样-v线上、role位置非独立权重事实、32k输入截断/版本未闭、solver-vsystem分母/长度非深度、无实测吞吐与全费；不采完整recipe/faithful批评、无偏credit或生产净速。未核所有prompt/题例/代码/训练复现，未spawn或改本任务model/effort/fallback；全文PRE/SAVE/fullselfread/sole实际POST仅以后到canonical真实层计。

- `SF-2025-ARXIV-2511-14166` — Cicero，Daily2025-11-20补Nov19BJT；消费Hubble R26/R27 exact-v1 Preliminaries/Methods式1–4、Experiments T2–6/Limitations与A必要，2+1+2=5，仅监督来源选择/图prior混合consumer gap深入，writer不第二Methods。保额外ARC真值/全模型IK训练、OOD反侧/阈值非校准、未平方距离最优性未闭、二分类重构/预算混杂和全制备训练/图费用；不采无真值superalignment、真实标签恢复或完整最优recipe。未核像素/代码或复现；完整PRE/实际SAVE/fullselfread/solePOST只本日后到真实层。

- `SF-2025-ARXIV-2511-11500` — Daily2025-11-18补Nov17；exact-v1 §3–4/6.1、AppA.1–A.3/C.2必要，2+2+2=6，三元outcome/格式长度耦合gap深入。只correct/IDK/wrong及理想效用阈值接口，保λ0格式控制差、有限网格非全局最优、全拒答/coverage与首非IDK选择人口、单Qwen3-1.7B/Knights和全费；不采后版MATH/medical转移、校准/普遍诚实安全或性能保证。未核实现/复现；完整PRE/root精确位/实际SAVE/fullselfread/同sole磁盘POST以后到本日canonical为准。

- `SF-2025-ARXIV-2511-04902` — Daily2025-11-11补Nov10；[CuMa exact-v1](https://arxiv.org/html/2511.04902v1)§2–4/B/C必要，2+1+2=5，仅maxfrequency≥2的题级接纳/课程分责。保非严格多数/真值、curation先验、局部GPQA/LCB等反退/预算与测试适配人口及全费；未核代码/复现。完整PRE/SAVE/fullselfread/同sole实际POST仅本日canonical后到，不预日级。

- `SF-2025-ARXIV-2511-02135` — Curie，Daily2025-11-06补Nov05；消费sole R136首次必要5/Ch31真实gap，exact-v1 §2–5/Eq1–4/T1–3/A/E/G必要层，不二Methods。只取closedchoice关系图替代AR用户预测与三冷启动信息支持，保新题LLM映射、同群组同表示、非全baseline胜出/retest非上界和全费；不授开放交互/真人/RL环境替代、心理真实性或通用100倍净省。未核F全部表/像素、H/I全prompt/tokenizer、实现或用户训练复现；完整PRE/实际SAVE/fullselfread/sole POST以后到本日canonical真实层。

- `SF-2025-ARXIV-2511-02208` — Curie，Daily2025-11-06补Nov05；sole R113首次必要5/Ch31真实gap实际采用，exact-v1 §3–8/Eq1及GRPO式/T1–3、AppA二十persona/T4–5。只取原意图澄清、额外用户劳动与task/persona奖励分工及条件提问分母；保模拟用户权限、逐问/最坏级别不同、precise反退和全费，不采未闭完整训练recipe、真人满意度或净速。未核图像素/完整trace、代码/真人或训练复现；全文PRE/实际SAVE/fullselfread/sole POST仅本日canonical后到真实层。

- `SF-2025-ARXIV-2511-02094` — Curie，Daily2025-11-06补Nov05；sole R93首次必要实际采用，exact-v1 §3–6/Alg1/T1–2、A/B/C/D/E/H必要域，2+1+2=5。只取旧轨迹reward代码预筛、RL消费与训练后行为分责；保主外环偏好量/回顾TAC限制、候选数/空集recipe未闭、VLM片段/人评权限、碰撞反侧与全部费用。不采可靠净省训练/唯一真效用或真实赛车安全，未逐项核F/G奖励函数、图像素、代码执行或复现；PRE/实际SAVE/fullselfread/sole POST依本日canonical后到真实层。

- `SF-2025-ARXIV-2510-27419` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27419v1) §3/4完整Eq1–11及5.1实际读、R96其余必要/直接反侧复用，2+1+3=6，正确轨迹长度压力由Pg-v-batchEMA改符号/幅度的时序状态差额深入。保全错无新增长度信号、EMA非校准/批人口依赖、后选长度相关非因果、质量持平/bonus反侧及全费用，不授部署硬路由/真实aha或SLO净速。未核像素/代码/训练或复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2025-ARXIV-2510-27042` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27042v1) §3–5.7必要，2+1+3=6，移动成功尺子/effort条件实际gap深入。保同题同r成功子集×2.5、N16/无成功不生正奖、r非硬预算、L1不同base/context、GPQA/MMLU反退、45题相对校准/有符号误差与全部rollout费，不采智能统一量尺或3倍墙钟。未核完整图/代码/复现；完整PRE/SAVE/全自读/sole actualPOST只本日canonical真实后到，不预签。

- `SF-2026-ARXIV-2610-37788` — Daily2026-10-31/Oct30，原2+2+2=6；root实际独立读exact-v1 §2.1/2.3/3setup/3.2–3.4/4，本作者复用已成必要域，不冒称同附件亲读。仅stage×single/dual-turn protocol分层差额，firmness/quintile/lineage例外限制近正文；未核实现/复现，不授recipe因果。作者按root双锚窄授真实保存、自读完整直接双侧与本人注，date/notice与实际POST按本日独核记录接续，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-37682` — `oct31_daily_author`，Daily2026-10-31窗Oct30；精确v1§4/6–7/B.2/B.5/C.1–2，root首次必要已过。只item-relocation privacy unit、fixed-B rank-aware release与unaryKTO差额，保RR ε/2、公私信息边界/多次组合、seed42/两backbone和judge coupling/个别指标反退；currentv2窗后不倒填，不采普遍optimal/userprivacy。真实SAVE和完整直接双侧自读后送root一次实际POST；未核实现/复现，不预DAY。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-23751`，Daily2025-10-30补Oct29，2+1+2=5；exact-v1 §3–5/AppB/C/D证明/E必要R175；限已知S条件VAE/flow/HSIC→冻结ZC→RM消费者，保A1非柱事件充分变化/可逆正密度、主125notindependent冲突按明示条件收窄、未知S线性/真实support/无共偏见与beta.1非标准ELBO。8trial/QA附同意句与shoe属性有限，单A10G不补全wall/precision/SLO；全费，未核全图像素/源码/复现，不采全域识别/共同价值或RLHF安全，完整PRE/SAVE/自读/唯一POST据实际后到层。

- `SF-2025-ARXIV-2510-23965`，Daily2025-10-30补Oct29，2+1+2=5；exact-v1 §2–5/AppB/E曲率局部入口/F/G/H，R96必要；仅meanutility/choice/ordinal与联合噪声条件分责，保边缘对称反例/强条件线性有限权限、非凸全局min与模拟persona/费用边界，不采Prop2字面一般保证/通用sample rate或真人welfare。writer只复算sigmoid反例得.48123908755816097，不称实验复现；未核全I/J或代码，currentv2同假设未修。完整PRE/SAVE/自读/唯一POST按本日实际后到层。

- `SF-2025-ARXIV-2510-26202` — Daily2025-11-01补Oct31；WIMHF exact-v1必要§2–5/A1–2/B/C1–2/D由Halley R40首次实际完成，writer采用该层只读actualowner，2+2+2=6，label-free pair差测量轴与label关联分责具体gap深入。保signed/basis/描述选择、客观与subjective过滤相反、相关非因果、RM非policy/解释率分母与全费，不采完整清洗recipe/心理真值。未核图像素/代码或复现，PRE/SAVE/POST只本日实际层。

- `SF-2025-ARXIV-2510-24636`，Daily2025-10-30补Oct29，2+2+2=6；exact-v1 §3–5/必要AppA3、R33已到层；仅judge按需取证及终判/工具信用分责，保合成标签假设/recipe未闭/反退/全费，不采真实事实与安全保证。当前v3新增Qwen3等不倒用v1；未核代码/复现，实际SAVE/自读/POST按本日记录。

- `SF-2026-ARXIV-2606-23038`：Daily2026-06-24补Jun23；R31唯一必要Source与R43实际owner/逐字PRE通过，2+1+2=5。仅双移动rubric/answer资产及M×N人口、gold/self权限分验，保共同偏差/撤gold反退与全judge/RL费用；未核代码/复现，actualSAVE/邻接自读后sole POST，不预签DAY。
- `SF-2026-ARXIV-2606-21262`：Daily2026-06-24补Jun23；R31必要Source与R43实际owner/逐字PRE通过，2+1+2=5。仅sum-step拟合与score/text信用分责，保和不识别每步、共享梯度不授离散rubric忠实及全部warmup/dual费用；未核代码/复现，actualSAVE/邻接自读后sole POST，不预签DAY。

- `SF-2026-ARXIV-2606-21994` — Daily2026-06-24补Jun23；exact-v1 Method/Alg1/Experiments/消融/Limits必要直接复用root R18，2+1+2=5；共同prefix仍训练/只选continuation的预算差额深入。保人口改变非无偏、teacher重叠非真值/探索、probe和任务反退及全费，未核代码/复现；R32实际owner/逐字PRE通过，actualPOST以后到canonical为准，不授DAY。

- `SF-2026-ARXIV-2606-22600` — Daily2026-06-24补Jun23；exact-v1 §3/4.1–4.2/5.3/E必要，2+1+2=5；回原body-source窄纠，去掉误混23740的DPO LR/rows归因，不重复新I。保densityratio动机-v-unsigned/norm/blend实用proxy、零总差未闭、规模口径冲突与全费。未核代码/复现；root R17唯一Source复用/R22实际owner/PRE通过，actualPOST只据后到canonical，不授DAY。

- `SF-2026-ARXIV-2606-23104` — Jun24补Jun23；exact-v1 §2–3/4.1–4.4/Limitations必要，2+1+2=5。仅prefix分歧→正sample-weight的OPD分配，不同于负advantage；保teacher非truth、mean weight非gradient保持、best-checkpoint/单任务反退与全费。root R6必要Source/owner/PRE通过，已按改首句后的窄位保存，actual POST另记，不预DAY；未核代码/复现。

- `SF-2026-ARXIV-2606-20107` — Jun20补Jun19；v1 §2–6/Alg1/Th4/A.1必要见A121，原2+1+2=5分区ensemble统计条件gap深入。保nonnegative/stationary/tabular、n+1zero pseudo与count/独立分区、leadingbound非全K无代价，不采用未读heavy-tail/bandit外推；μ0主≤命题可直接处理，不授普通neuralensemble证明，未核实现/复现，PRE/SAVE/POST以后到。

- `SF-2026-ARXIV-2606-20002` — Jun20补Jun19；v1 §2–3/F1–5/§5与A/B必要见独核§144，原2+2+2=6，旧trace/实际hint生产差额深入。保position baseline异state、平均reward-to-go/REC重权、TerminalSimulator无后位改善及system-hint部署界；v2规模/domain/理论不倒签v1。未核artifact/复现，PRE/SAVE/POST以后到为准。

- `SF-2026-ARXIV-2606-20482` — Daily2026-06-20补Jun19；[exact-v1](https://arxiv.org/html/2606.20482v1) §3–6/T1–3/Ethical/Limitations，2+2+2=6，行为输入/再曝光接口差额深入；保布局/长度/活跃人口、全data选择后CV、未证明user-heldout、rDPO-v-DPO混杂与联合gaze反退，不授无限离线RM、真实偏好或因果/安全，未核代码/复现。T2必要Source/完整拟稿经唯一reader§149 PRE通过，root授本段与本人注窄写；已实际保存并顺读完整邻接，未预签独立写后。

- `SF-2026-ARXIV-2606-19521` — Jun20恢复；PPE exact-v1 §3.1–3.2/式1–9/Alg1–3、§4.2–4.4/T1必要已读。仅逐次偏好下的局部predictor/corrector continuation，保smooth/rank、HVP/MINRES代价、次优critical/旧点被支配、初点与后续摊销/WS warmstart反侧；不授全局Pareto、硬偏好、无二阶成本或总训练加速。未核源码/复现；root§134独立PRE及窄授，实际SAVE/完整自读/非writer POST仅据本日canonical后到事实，不由本注预签。

- `SF-2025-ARXIV-2510-13694` — Banach，Daily2025-10-17补Oct16；旧CORE/FINAL S1.p8–9/S4设置与SS3、Hegel R4有效必要复用，2+2+2=6，§3 IBL对象实际读回，仅latent/SFT参照惩罚差额深入。保2024 InfoRM journal extension、Gaussian/Mahalanobis/chi-square条件、7/8B四模型/Anthropic-ShareGPT/1:1与2:1人口、GPT4换序/hacking准则非gold、harmless残退及全费；不采MOP完整recipe/pessimistic等价全proof/实现复现或人类真奖励，完整PRE/SAVE/自读/solePOST据canonical。

- `SF-2025-ARXIV-2510-13036` — Banach，Daily2025-10-17补Oct16；Hegel R15 exact-v1 S4–5唯一必要复用，2+2+2=6，仅proxy加局部correction/偏好错排与改动预算差额深入。保proxy乐观假设、三loss/衰减非任意恢复、tabular线性BT/有界/oracle与高维C1=0分责、四模拟环境GT合成偏好/Glucose长训退步及全费；未核全proof/实现/复现，不授临床/社会效用或通用安全，完整PRE/SAVE/自读/solePOST据canonical。

- `SF-2025-ARXIV-2510-06354` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06354v1)，2+1+2=5，作者A85唯一必要S2–5/Eq1–11/T1–4/S8–9/A1.4/9，Jason R107限定采用/代数反侧独核。仅规范target/probe相对分布与绝对能力消费者分责；loss2→3/PPL e²→e³是构造非原实验。保225BLS2024/二元gender/六probe11词对人口、adaptive目标/α解释与stopgrad未闭，BERTlarge ALL同.030而MLM1.357对uniform.990/原.888，Llama balanced退及全部训练/选参/回归费。不采通用公平/无损Pareto/完整recipe，未核代码/复现；actual落实仅本日canonical后到层。

- `SF-2025-ARXIV-2510-04214` — Arendt，Daily2025-10-08补Oct07；原6，采用root R442唯一exact-v1 S4–7/S5/Sx1/A2T2/A5必要及A147决定层，不第二Methods。仅主RM乘辅助倍率的符号/零点与消费取舍；保RM−1/E50→−1.5、E0回RM/主0辅助消失及平移改变复合目标，不抄原sign-aware解释。倍率[0,2]非KL/update界，LoRA无ref非稳定证明；6632/各子集未闭、30对话/45badcase与不同judge/删极值人口、PPOpasses/epochs不齐及全费保。不授乘子唯一因果/优于全部或真实线上随机AB；未核原会话/全图/代码或复现，PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-06105` — Cicero，Daily2025-10-09补Oct08BJT；[Moloch exact-v1](https://arxiv.org/html/2510.06105v1)R171唯一首次必要§3–4/5决定域/T1–2/5–6/§6/AppA/C–D/F–I一次采用，2+2+2=6，仅多数票winner轨迹与额外受众thought监督分责差额深入。保同backend/合成人口非humantruth、非唯一competition因果、excesswin百分点/188.6%基数与probe反退、数字支持非世界虚假及全费，不采必然misalignment/真实市场操纵或安全保证。未核全追加表/全图像素/外部代码或fine-tune复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-06096` — Cicero，Daily2025-10-09补Oct08BJT；[Alignment Auditor exact-v1](https://arxiv.org/html/2510.06096v1)A100首次必要§3–6/Alg1/AppA完整Alg2/B/C/D T1–2，2+2+2=6，posterior-as-prior/mean与诊断分责差额深入。保nullspace/meanfield与logdet非全识别、同classifier/未闭pair校准人口、15Kvs3K及数据预算和PPOmean/全部费，不采真目标、OOD全检出、hacking消失或安全保证。未核T3–5全样例/全曲线像素/外部实现或PPO复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-06092` — Cicero，Daily2025-10-09补Oct08BJT；[Failure-Aware IRL exact-v1](https://arxiv.org/html/2510.06092v1)A98首次必要§3–7/Alg1/T1–3/AppB全部proof/C–E，2+2+2=6，仅动态failure/两path拟合消费差额深入。保线性两头等价、降τ/冗余约束反例、非任意solver真值距离保证、外classifier权限/主附STARC不同及selfsup距离反退/人口口径与全费，不采原普遍identifiability定理/真目标或安全保证。未核全图像素/外部代码或PPO复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-03865` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R89首次exact-v1 S3/Alg1/S4–6/A–C必要，不第二Methods。只reward-conditioned reference幂重权与KL方向/target-behavior身份、全序列与prefix实现分责；保真零/有限softmax、0/2048选择偏差、固定样本KL值与梯度反例、reference刷新/旧样本时钟、印式冲突、T1变体反退与8196/16K及全费。强理论/完整无偏recipe、base绝对上限、无遗忘/通用净收益不采用，未核代码/图像素/复现；root R96整体PRE、作者A97真实SAVE/fullselfread、R98唯一actualPOST通过，具体窄位释放，非DAY。

- `SF-2025-ARXIV-2510-07312` — Daily2025-10-10补Oct09BJT；[h1 exact-v1](https://arxiv.org/html/2510.07312v1)作者首次必要§3/4/T1/pass128/6假设/7/8/D，2+1+3=6，唯一TRAIN-RLHF Ch31的原子任务adapter合成/horizon课程与terminal-only监督。保共享参数不满足depth分离/不忘假设、fixed200步非mastery、Len5的L3/迁移非单调、finitepass非零support证明与全合成/validation/rollout费；不采普遍指数→多项式、完整新能力因果或生产净速。未核其余全部proof/代码/复现；PRE/SAVE/fullselfread/Jason唯一POST据本日实际后到，不预签。 Jason R16整体PRE/窄授后真实SAVE与完整自读、限定QA均已成；唯一actualPOST R21通过，指定窄位已释放，非DAY或年度完成。

- `SF-2025-ARXIV-2510-07230` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.07230v1)，2+2+2=6（R42定评分），旧最小决定+Jason R41补真正必要/R42限定采用直接复用，不二Methods。仅用户policy exact-action代理/完整行为消费者分责；保RL-only错click0对SFT+RL−1非纯SFT因果、T7仍4input/1正确非never、termination0、T4/T5macro/outcome及49users527sessions5856pairs分母、Claude action-informed理由非心理真值/单action非全部合法和全费。不采完整persona因果/真实用户替代或净效用，未核图像素/源码/训练复现；整体PRE/SAVE/selfread/solePOST仅实际后到，不预签。

- `SF-2025-ARXIV-2510-06915` — Daily2025-10-10补Oct09BJT；[LongRM exact-v1](https://arxiv.org/html/2510.06915v1)，2+1+2=5，Jason R12唯一必要直接复用，TRAIN-RLHF长背景干扰/关键context监督gap深入。保teacher合成/一致性非humantruth、格式失败/RewardBench81.5→78.1、同四回答BoN非独立与全制备/训练/评价费；不采普遍长短兼优、faithful理由或下游真实效用，无复现。PRE/SAVE/fullselfread/唯一POST仅本日canonical实际后到，不预签。 Jason R24整体PRE/窄授后真实SAVE与完整自读/QA已成，R26唯一actualPOST通过，指定窄位释放；仅同步既成态，不授DAY。

- `SF-2025-ARXIV-2510-02695` — Meitner，Daily2025-10-07补Oct06；[RAMAC exact-v1](https://arxiv.org/html/2510.02695v1)Boole R115唯一首次必要§2–6/A/C/D2–3/E1–4与直接表，2+2+2=6，作者仅actualowner/return低尾critic与generative actor/BC分责深入。保同state KL非MSE/NN/实际OOD单调、grid/clip未闭、mean-tail人口与horizon冲突/任务反侧及全费，不采统一优胜或安全；未核全像素/代码/复现。PRE/SAVE/POST仅本日canonical实际层。

- `SF-2026-ARXIV-2606-14657` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14657v1)§3–4/A1/A2/A4必要，2+2+2=6，groupcapability/iteration条件与spread非校准深入。保softstd非上界、原reference梯度非Adam保证、joint/alternating差与支持人口变化/CLIP和末期反退，全费；不授真实reward/hacking消除或跨组比较，未核图像素/code/复现。作者唯一首备，reader§165必要/actualowner/整体PRE通过并直接窄授，作者已真实SAVE，reader§168唯一actualPOST通过/窄位释放，不预DAY。

- `SF-2025-ARXIV-2509-22624` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1](https://arxiv.org/html/2509.22624v1)§3/E1–11/4/T1–7/5/A1–2文字/T8–9必要作者76→Einstein71实际采用，原2+2+2=6。仅RLVR最终标签的policy/point-pair-reflection三消费者及训练GT/线上自判权限分责；保CoT标签非逐步正确、同奖/auxmix recipe未闭、baseTTS39.9<49.1、WeMath/RB2Math等反退、19K/24K筛选人口混杂和全部采样/额外训练/线上反思费。不授相关错误消除、无限轮单调/收敛、T7符号费用为实测或普遍可靠，未核图prompt像素/实现/复现。原三项已获Einstein76整体PRE与root本轮fresh独立新窄授，现按原技术稿真实保存并完整自读；Einstein80本项soleactualPOST已实际通过，指定正文/本人注窄位生效释放；仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-11075` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.11075v1)§3–5/A2–4/B/C2由reader§40首备，作者实际采用并实读Ch31，2+2+2=6。只无grad采样/active重forward与backward surrogate分轨，保Jacobian非范数保证、O(N)缓存与采样全费、composition反退及同snapshot限制，不采fullgradient/无偏/普稳。未核实现/复现；reader§50实际owner/唯一PRE通过并依root委托窄授后已真实保存，reader§54唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2509-25361` — Daily2025-10-02补Oct01；[SRM exact-v1](https://arxiv.org/html/2509.25361v1)§3–4/T1/F3/§6/A/C/D/Alg1/T5，2+1+2=5。root A12首备→Helmholtz R18实际必要采用；仅side-text producers与最终BT consumer依赖，保Llama/o1与semantic配置不齐、主consumer不能与尚未产生的输入并发、Intern20反退/未配平与全部BoN/branch/KG/长输入/policy费，不授4xE2E、知识真值或完整实现。未核代码/复现；R36原稿通过后真实保存，Helmholtz R40实际写后通过，指定段与本人注已生效释放。本尾只同步既成结果，不第三审阅或授整日完成。

- `SF-2025-ARXIV-2509-25409` — Daily2025-10-02补Oct01；[TRM exact-v1](https://arxiv.org/html/2509.25409v1)§2–4/T1–2/F1–3/A.1/B.1–2，2+1+2=5。root A11首备→Helmholtz R17实际必要采用；仅source-faithfulness与外查correctness两标签/逐句和整答消费者分责，保错检人口、RL-C反退、TRM anchor非gold、CRUD policy已训练与全部标注/长生成/训练费，不授真实因果credit或全域事实可靠。未核代码/复现；R35原稿通过后真实保存，Helmholtz R39实际写后通过，指定段与本人注已生效释放。本尾只同步既成结果，不第三审阅或授整日完成。

- `SF-2026-ARXIV-2606-06976` — supp_jun09，Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.06976v1)，2+1+2=5。必要域、直接反侧和actual owner见SUPPLEMENT“最后三项必要与actual owner”；root§41实际独核必要/完整两侧/唯一稿并窄授，仅此单段与本人trueH2注保存，保标签/条件人口、概率资格和全部费用，不授通用能力/安全或实现复现。root§43唯一非writer实际POST已通过，窄位释放；本注仅同步既成、不授DAY。

- `SF-2026-ARXIV-2606-06835` — supp_jun09，Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.06835v1)，2+1+2=5。必要域、直接反侧和actual owner见SUPPLEMENT“最后三项必要与actual owner”；root§41实际独核必要/完整两侧/唯一稿并窄授，仅此单段与本人trueH2注保存，保标签/条件人口、概率资格和全部费用，不授通用能力/安全或实现复现。root§43唯一非writer实际POST已通过，窄位释放；本注仅同步既成、不授DAY。

- `SF-2025-ARXIV-2509-22633` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1](https://arxiv.org/html/2509.22633v1)§2–4/E2.1–2.7/3.1–3.2/Alg1/Examples1–2/Prop1–3/Assump1、5.1/6/A完整/B决定前段/D必要，2+2+2=6，作者17→Einstein16一次实际必要采用。仅pair两policy版本/reward学习移动calibration与固定KLreference分责；保bandit/BT/精确argmax/ref支持与κ/τ/β条件，D(t−1)/D(t)、概率界/标签印式反侧及全部oracle/拟合/采样费，不授完整regret证明、真实LLM效率/最优/实现或复现。Einstein19整体纯PRE/root本轮fresh独立新窄授已成；按原技术稿真实保存，完整新增、故障/exploration与toolpotential完整直接两侧、后27532/14480/local两段及五旧markers、本人注与07190/21319等完整保护组已实际自读，限定检查通过；Einstein23本项唯一actualPOST已实际通过，原三项生效、指定窄位释放；仅行政同步既成，不第三Source/PRE/POST，不授DAY。

- `SF-2026-ARXIV-2606-07190` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.07190v1) §3/4.1/4.5/6必要由root首次首备，作者实际另一角色采用SUP_REVIEW §26，不重复Methods。2+1+2=5，采用有/无prefix条件成功增益和受益solver人口，不采模型无关因果utility、普遍weak-to-strong或墙钟等预算；不同监督/solver权重、可核终值及全部rollout费用近文。root §29 actualowner完整两侧/literal通过授窄位，作者真实SAVE待唯一非writer POST；未核实现或复现，不授DAY。

- `SF-2025-ARXIV-2509-21319` — Socrates，Daily2025-09-27补Sep26；[RLBFF exact-v1](https://arxiv.org/html/2509.21319v1) S3–7/T2–5/A1–4/T6有限必要，作者86→Helmholtz R80一次actual采用，2+2+2=6。只feedback抽原则/支持片段/二元满足→原则条件RM→actor消费接口；保字符串支持非faithfulness、partial/分歧筛选人口、Yes-No logodds非校准truth、GenRM reward符号/缺token惩罚未闭、macro/micro及judge协议反侧、T6节点小时与完整人审/筛选/RM/actor/调参回归费。不授普遍胜BT、解释真实/完整可执行recipe、净费用或安全，未核全图像素/代码/复现。原三项经Helmholtz R88整体纯PRE通过，root本轮fresh独立新窄授后已按原技术稿真实保存，writer完整自读新增/直接完整两侧与本人注，Helmholtz R91本项唯一actualPOST已通过，I16生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-19017` — Singer，Daily2025-09-25补Sep24；[FLNRM exact-v1](https://arxiv.org/html/2509.19017v1) §4–7/Eq1–2/F2必要caption/A2配置，A66→R50有限必要通过，原2+1+2=5。仅learned grounding/transition/reward-readout到policy记忆接口；保reward监督/P-Q容量先验、label permutation非唯一语义、lowCE非充分状态、tau.5及Q5/30非配平、完整episode/拟合/policy费用与硬件/总预算ND。未核曲线像素/代码/复现。Sartre R56整体纯PRE通过，root本轮fresh独立新窄授；Singer已逐字真实保存并完整新增/直接两侧/本人注自读及限定检查，Sartre R62本项soleactualPOST已通过并即时生效释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-19249` — Singer，Daily2025-09-25补Sep24；[RLPT exact-v1](https://arxiv.org/html/2509.19249v1) §2–4/Eq1–6/T1–3/F1–4必要caption/§6，原2+2+2=6。root唯一首备→A69另一角色回原域实际采用；仅语料任务变换/ASR-MSR可见条件与语义prefix judge差额，保冷SFT/8rollout/无KL、未配平NTP、AMC23pass8反退、judge/总预算ND及全部费用，不授verifiable真值、faithfulCoT或普遍scaling。未看图像素/代码/复现；Sartre R54整体纯PRE通过，root本轮fresh独立新窄授；Singer已逐字真实保存并完整新增/直接两侧/本人注自读及限定检查，Sartre R58本项soleactualPOST已通过并即时生效释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-15207` — Aristotle，Daily2025-09-20补Sep19；[FlowRL exact-v1](https://arxiv.org/html/2509.15207v1) §2–3/Eq1–7/A–B Eq8–14/5–7/T1–3/6–7/F3–4caption/完整DiversityPrompt必要336→Einstein329实际采用通过，2+1+2=5/310→306同日复用；仅显式条件logpartition状态→序列残差训练消费者gap局部深入。保固定q/半梯度与完整期望导数分权、length/rhat/clip改变目标与支持、归一/零方差实现未闭、AMC/温度与β反退、judge非mode真值和完整生成/MLP/reference/更新/回归费，不授精确实用KL等价、全局收敛或净SLO。未核像素/代码/复现；作者341原三项经Einstein334整体纯PRE，347已实际采用第二完整段末无marker定位纠正；root本轮actualfresh独立新窄授后逐字真实保存于00553完整第二段后/02375首段前。本人原注按serial置真正H2后/新15194完整注前，护15172及全部他注。Einstein364本项soleactualPOST已实际通过，I44生效且指定窄位释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-15194` — Aristotle，Daily2025-09-20补Sep19；[EVOLRL exact-v1](https://arxiv.org/html/2509.15194v1) §2/Eq1–2/rewardmapping/3.1–3.5/T1–2/F2–4caption/5/A1–A2/T3–4有限必要331→Einstein325实际采用通过，2+1+2=5/310→306同日复用，仅共识分组→组内语义novelty→分离rawrewardband消费者gap局部深入，不在Ch33重写advantage公式。保raw排序非centered符号、正文other responses已有排自身语义/单例空组与stdguard未闭、全同输出反例、transductive问题人口/pass16oracle、单次及旧域反退和全64rollout/embedding/更新/回归费；不授多数真值、必逃坍塌定理、无遗忘或净SLO，未核像素/实现/复现。作者334原三项经Einstein327整体纯PRE/root本轮actualfresh独立新窄授后逐字真实保存于19444机制/standalone及exact限定完整句后/16259前；本人原注按serial置真正H2后/新15172完整注前，护04923及全部后组。Einstein363本项soleactualPOST已实际通过，I43生效且指定窄位释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-15172` — Aristotle，Daily2025-09-20补Sep19；[MACA exact-v1](https://arxiv.org/html/2509.15172v1) S3–6/Eq1–6/T1–6/C/Alg1/D.1–D.4/E–H/L/O文字caption有限必要，原2+1+2=5。作者304→Einstein301必要实际采用，reader未读D.4/O不冒其全层；日门293/旧准入复用。仅辩论末轮majority/minority与peercontext供训练/固定batch奖励、下轮再生成版本分责；保None/t1与agreement测量、空集合/印式/上下文recipe未闭、GT/peer/迭代/能力反退、表delta/模型身份不闭及全部生成/搜索/训练费用，不授多数真值/内部推理因果、完整KTO/GRPO配方或净加速。未读A/B长例/I/J/K/M/N全附件、图像素/代码或复现。作者306原三项经Einstein303整体纯PRE/root本轮actualfresh独立新窄授后逐字真实保存于07484完整第二段后/部署K H3前；本人原注按serial首先置真正H2后/04923前。Einstein362本项soleactualPOST已实际通过，I42生效且指定窄位释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-04923` — supp_20260605_author，Daily2026-06-05补Jun04；[CHERRL exact-v1](https://arxiv.org/html/2606.04923v1) §2–4/Eq1–7/T1–6/A.1–3/B.1–8/F/Limitations必要域，2+2+2=6。仅采known-bonus的操作性起点/高分人口与judge-blind接口；保基准judge非真值、阈值区间非首次/CI/质量下降、离线未来平滑与全run scale、B.3/B.8代表性选择口径争议、不同接口/预算、全费及冻结奖励/人工/外部owner回退。不授稳定排名、线上早警或自动修复，未核实现/复现。reader R51必要Source/actualowner/PRE通过，原两段仅按其唯一因果修句后由root新窄授实际保存，作者完整新增/直接两侧/本人true-H2注已自读，R53唯一非writer actualPOST已通过、整合生效并释放窄位；本次仅行政同步，不授DAY。

- `SF-2026-ARXIV-2606-01755` — root，Daily2026-06-03补Jun02；[exact-v1](https://arxiv.org/html/2606.01755v1)，5分。必要域：§3–6/A.1；不采用NSW完整最优/普遍公平保证；证据与反侧见本日SUP_MODEL_B5_SOURCE_20261024，独立reader R30–32对应Source/actual-owner/PRE通过。仅按原单段及唯一marker真实保存，未核实现或复现；独立reader R33已唯一实际核完整新增、完整直接两侧及本注，POST通过生效释放；本尾仅同步既成，不第三研究或预DAY。

- `SF-2025-ARXIV-2509-15932` — Singer，Daily2025-09-23补Sep22；[Alignment Bottleneck exact-v1](https://arxiv.org/html/2509.15932v1) §3–8/B/E/F/H/I/J必要，2+1+2=5/判断—表达条件接口与风险分账差额深入。root唯一首备→作者A93回必要原件一次actual采用；保source-dependent min非可达、uniform codebook/全动作partition、latent/observable同分布link、residual/context/prior与期望到高概率权限，原PAC-Bayes精确常数不作独立已证/部署证书；不采真实人类capacity、所有RLHF统一上限、数据无用或rewardhacking实证因果，全部采集/资格/训练/压缩与真risk审核计费。未读可选C/D/G/K/L或参考证明/实现/复现，不造附件hold；原三项经R65纯PRE通过，root本轮fresh独立新窄授后原稿已真实保存；完整新增/直接两侧/本人注已self-read、限定检查通过，Sartre R68唯一actualPOST通过，本指定正文/本人注窄位已生效释放；仅同步既成行政态，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-14480` — Aristotle，Daily2025-09-20补Sep19；[TARL exact-v1](https://arxiv.org/html/2509.14480v1) §2–5/8文字/公式/表与必要caption，2+2+2=6。仅turn judge可见fullhistory/GT与轨迹级更新消费者分责；保末token赋分反退、缩放/满分文字未闭、Math/entropy/Wait反侧、修改verifier/语音去认证人口与全部合成/rollout/judge/warmup/训练费，不采系数recipe、真实逐步credit或安全/生产语音能力。pass^k为k次全成功，6.1pp非6%relative；未看图像素/核实现或复现。Einstein§22准入/联合日、§26必要Source通过；原三项Einstein§32纯PRE通过，root本轮actualfresh正文/notes完整侧组后明确窄授；现按原稿真实保存并完整自读，Einstein§36唯一非writer实际完整新增/直接两侧及binding/本人注POST通过，本指定窄位生效释放；仅同步既成事实，不授日级。

- `SF-2025-ARXIV-2509-15110` — Aristotle，Daily2025-09-20补Sep19；[TDRM exact-v1](https://arxiv.org/html/2509.15110v1) §3.1–3.3/Alg1/§4.1–4.3/T2–5/E1/E4必要，2+2+2=6。仅n-step bootstrap/clamp软目标与终答verifier互补、消费位置分责；保a公式/算法反向、lookahead换优、小模型纯PRM崩溃与全部监督/训练/评分费，不采过程真值、可执行混比或20倍总效率。未核代码/复现；必要Source已由Einstein§7采用，§10原三项纯PRE通过；root本轮fresh窄授后按原稿真实保存，Einstein§13唯一非writer实际完整新增/直接两侧/本人注POST通过，本指定窄位生效释放；仅同步既成事实，不预日级。

- `SF-2026-ARXIV-2610-28707` — Daily2026-10-23，Oct22公开；SOURCE_MODEL3 T1必要exact-v1机制、评价与关键反证及actual owner/逐字PRE经独立reader通过，沿原6分。root仅按准许窄位保存；条件、全部费用和原有效正文保留，未核全部artifact或复现；独立reader已完整核新增、直接两侧与本人注，实际写后通过，不授DAY。

- `SF-2025-ARXIV-2509-07445` — root，Daily2025-09-11补Sep10；Bacon164首必要包/root120一次非准备者实际采用exact-v1§3–6/T1–4/E.1/T7/E.2/F必要域，2+1+2=5/唯一TRAIN-RLHF Ch31。只固定终奖/生成dense项尺度与允许调整的B/P输入，不开放隐藏成功判据；保2×2反侧、短训选择/最好重训与生成成功率分母、子目标/整圈、teacher/student支持及全部候选/失败/训练/实机费用，不授两改动普遍共同必要、物理安全或净加速。未核全reward代码/图像/实机轨迹/实现或复现；Bacon189原单段/独立marker/本人注及当前完整邻接纯写前核通过，root按原稿保存后Bacon192唯一非writer完整新增/直接两侧及绑定/本人注写后核通过，本轮第5新增整合生效、指定位置释放；本次仅同步既成事实，不第三研究/书段或授整日完成。

- `SF-2026-ARXIV-2610-26496` — Daily2026-10-21；exact-v1 §3–5/Limitations/A必要域，2+2+2=6。只固定RM外部negative criteria增/退与异步batch切换，保同源judge/输出显露后才能发现、有限重训/多轮反证与全费，不授医学疗效或安全；未核artifact/复现。root R-A25与独立R151必要Source/actualowner/完整PRE通过，root原样保存并完整自读直接两侧/本人注，待一次非writer actualPOST，不预日级。

- `SF-2026-ARXIV-2610-27528` — Daily2026-10-22，[DeCert exact-v1](https://arxiv.org/html/2610.27528v1)§3–4/6/A–D必要域，2+1+2=5。仅同正确verdict内理由偏好与未提criterion不当tie；margin限定预定非负加权线性policy/已接受claims。保analyzer低recall/F1、额外3K pair曝光/归因未隔离、理由敏感性非latent faithfulness与全费；不授formal proof或安全。作者E14/reader R59条件Source/具体owner/PRE通过，实际POST另见本日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2610-28303` — Daily2026-10-22，[exact-v1](https://arxiv.org/html/2610.28303v1)§3–5/A/C/D必要域，2+2+2=6，安全反证深入。采用无直接CoT压力仍可失去monitorability、描述训练只改可见性而不修reward的边界；保人为代码奖励、两类指标分母、同坏reward选择和false-positive/hacking反侧。不采用符号含糊的完整loss recipe、透明性或安全保证。作者E9/reader R47必要Source/具体owner/PRE通过，实际POST另见本日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2605-31494` — Daily2026-06-02补Jun01；exact-v1§3–5/7/C1–3/C5必要域，原6分、具体gap深入。只采rewarded参数人口→兼容性重权→construction/validation/probe接纳单模型；保ensemble仍强、不同人口预算、candidatewise非联合置信及新组合forward/物化/全部费，不采整体省费数字。R14日证准入、root R42必要Source/当前owner/原PRE通过；改位StateDistribution标题前H3+原单段，旧sealedAudit/state/external连续段不动。root R43已真实完整新增/直接完整两侧/本人注POST通过，指定窄位释放；只同步既成事实，未核代码/复现。

- `SF-2026-ARXIV-2605-30244` — Daily2026-05-30补May29，2+2+3=7；exact-v1 §3–6/Eq1–4/T1–5/B.1–4/C必要域见本日SUP A19。只criterion级executor权限/partial gate，保teacher/文字reference权限、18%误放行、test选点及全费，不授事实真值、防hacking或实现强制；未核代码/复现。reader R28日期/R38 Source/当前owner/逐字PRE通过，root授本单段+本人note，作者真实保存后指定非writer reader R40已实际完整新增/完整直接两侧/本人注POST通过，窄位生效释放，本次仅行政同步既成事实。

- `SF-2026-ARXIV-2605-30323` — Daily2026-05-30补May29，2+1+3=6；必要exact-v1 §2–6/Eq1–10/Th1–3/T1–2/Limit由唯一reader R16实际Source，作者消费不第三抓。仅指定DDM均值比moment consumer，保一维BT识别与逆协方差可行域两反例/ID反退/42人foodrisk非LLM在线RL及全费，不授RT必要/真实reward/零bias，未核实现/复验。reader R12日期/R24当前owner/逐字PRE通过，root授本单段及本人注，作者保存后唯一非writer reader R25已实际读完整新增/完整直接两侧/本人注，真实POST通过，窄位释放；仅行政同步，不预DAY。

- `SF-2026-ARXIV-2605-17342` — Daily2026-05-20补May19；[exact-v1](https://arxiv.org/html/2605.17342v1) §§3–7/T1–2/C3/C7必要域，2+1+3=6，具体长期接口差额深入。scalar+antisymmetric residual与动态权重消费分开；保unitnorm≠zeromean/实测偏离、oracle/exactoptimizer理论条件、消融反升和GPT/单human校准，不采唯一正交因素、无条件Nash或安全；未核实现/复现。必要Source与actualowner/逐字PRE R45通过，root授精确窄位，作者实际保存，reader R48非writer实际完整新增/两侧/本人注POST通过，窄位生效释放，不授DAY。

- `SF-2026-ARXIV-2610-22467` — Daily2026-10-20窗Oct19；[exact-v1](https://arxiv.org/html/2610.22467v1) §2–3.5、必要Limitations/A2–5/B1–2，3+2+2=7。systems非笔记作者实际必要原域/Ch31安全监督owner独核通过，root授单段/本人注。只采teacher/cue/轮次资格不继承；保固定teacher反侧、对抗选benign/随机未退化、最坏epoch选择与degeneracy排除及全费，不写普遍良性风险或token机制确证。作者实际保存并完整顺读新增/直接两侧/本人注，root已实际非writer完整新增/直接两侧/本人注POST通过，末注同步，本窄位释放，未核实现或复现，不授DAY。

- `SF-2026-ARXIV-2610-23051` — Daily2026-10-20，Oct19窗；[exact-v1](https://arxiv.org/html/2610.23051v1) §3–6/Th4.1/Prop5.1/§7，2+2+2=6。只采累计process/outcome argmax包含及tie边界；不授有限构造可训练、开放世界泛化或内部算法识别。root实际必要Source/owner PRE通过并授单段/本人注；作者已真实保存，root已实际完整新增/直接两侧/本人note非作者POST通过（ROOT_REVIEW §4），本窄位释放。未核代码或复现，不授日级完成。

- `SF-2026-ARXIV-2605-14366` — Daily05-16补May15；exactv1§3–5/Eq1–4/T1–5/A/C/T6，2+1+2=5/reward接口gap与hard-constraint/遗忘反证深入。保加法非gate、数据/lr/epoch/长度混杂、MT/HG反侧、meanKL/NLL非零遗忘、自动评价与encoder/rollout全费，未核实现/复现。root R17必要Source/actual owner/A28逐字PRE已实际独核授本单段和本人注；真实新增、完整直接两侧及本人注经root R18非writer POST通过，窄位释放，不授日级完成。

- `SF-2026-ARXIV-2605-07105` — [exact-v1](https://arxiv.org/html/2605.07105v1)，Daily2026-05-12补充；2+2+3=7。双方必要§2/3.1/3.2/4.1/4.2、§5/6、AppD/E/T2–3实际读足；只采精确KL正则tilt optimum gain/可计算frontier接口。保integrability/normalizer/self-normalized非finite无偏、iid-pointwise unbiased bounded ensemble、small-beta尾部方差、E最高且平滑选run/TLDR两更高noisy未画、两任务BoN非通用最优及全费。未核完整proof/代码或复现；reader Source/具体owner/逐字PRE有效、root窄授权保存，reader实际完整新增/两侧/本人注非writer POST通过，root已接纳并释放指定窄位；仅行政同步既成状态。

- `SF-2026-OPENAI-20260507-COT-GRADING` — Daily 2026-05-08补May07自然日；[官方事故与实验说明](https://alignment.openai.com/accidental-cot-grading/) detection/instances/impact/stress tests及脚注。3+2+3=8，必要深入；仅采用实际reward输入路径、间接tool回流及局部因果边界。Instant固定训练ablation不等Thinking reward重算，PI无targeted分析，flaky-tool反侧与regex覆盖限制保留；未复现内部pipeline。

- `SF-2026-ARXIV-2610-22355` — Daily2026-10-17窗10-16；[exact-v1](https://arxiv.org/html/2610.22355v1) §3–5/B.2/B.5/C必要，2+2+2=6。仅采用reference目标状态将推演与比较分责，不混为偏好pair；保lossless/局部判断假设、过细分解反侧、规则游戏范围及制备/评分全费。root已核必要Source/PRE并授此单段与本人注窄写；作者已保存并自读，root实际正文/完整直接两侧/本人注POST通过。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2605-00553` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/pdf/2605.00553v1)，2+2+2=6，具体owner差额深入。必要Source/date与直接反侧见本日唯一SUP R20，不授超该原证的普遍理论、质量/性能或安全保证；全部制备/运行/训练费用及旧分支退路近文。root C8实际owner完整邻接/逐字PRE通过并授本窄段及本人注；作者已实际保存，root C11非writer实际正文/完整局部邻接及本人注POST通过，窄lease已释放，不预签DAY；未核实现/复现。

- `SF-2026-ARXIV-2604-27495` — Daily2026-05-02补May1；v1§2–4/Limitations/A–C/F身份，2+1+2=5，native-neuron median干预/SAE重建分支差额深入。保相关性非唯一中介、真实开发/测试分离、RM与policy反退和全费，不授无tradeoff/真实因果分解或小RM全面等价70B；未核artifact/复现。R50非writer实际Source/owner/逐字PRE通过，root仅授此单段+本人注窄lease，作者已真实保存并读回，R51非writer实际正文/完整邻接/本人注actualPOST通过，root接纳并释放窄lease；本注仅行政同步，不授DAY。

- `SF-2026-ARXIV-2604-27453` — Daily2026-05-02补May1；v1§3–4/Limitations/A1/A7/A8，2+1+2=5，生成条件/评分目标与删条数/实际履约分责差额深入。保真实三人局部验证、下游反退与全费，不授所有writing质量/安全保持或构造唯一因果。未核artifact/复现；R47非writer必要Source/实际owner/逐字PRE通过，root授此单段与本人注窄lease，作者已真实保存并顺读，R48非writer实际正文/完整邻接/本人注POST通过；本注仅行政同步，不授DAY。

- `SF-2026-ARXIV-2604-27505` — Daily2026-05-02补May1；exact-v1 §3/4与D/G必要层，2+2+2=6，pair-label→pointwise RRM轨迹与下游policy分责差额深入。保去平局/同源筛选、Eq2 tie分母/loser文字歧义、排名非逐项或绝对真值、SC/PQ反退和人评缺项；未核实现/复现，不采通用GCPO因果/扩规模/无hacking。reader R45必要Source/owner/PRE通过，root保存本段与本人注，reader R46已实际检查保存正文、完整邻接与本人注并通过；root行政同步后读回，不授DAY。

- `SF-2026-ANTHROPIC-PERSONAL-GUIDANCE` — Daily2026-05-02补May01；官方正文训练/stress-test/limitations与附录Methodology/Validation/Stress-testing一基页7–8、grader，2+2+2=6，失败history→synthetic pair→prefill recovery具体差额深入。限560筛选feedback最严重turn/自动judge，跨代非单变量、无用户结果反事实；不采改善headline因果归因。reader实际必要Source/owner/逐字PRE R13通过，root授指定两段+本人注窄lease；作者已保存并顺读完整邻接，非writer reader actual POST R16通过，root接纳并释放该窄lease；仅行政同步本注。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-24178` — Daily2026-04-29补Apr28自然日；[exact-v1](https://arxiv.org/html/2604.24178v1)§4/5.1/5.3/AppA；2+1+2=5。只prompt-conditioned preference及交替policy接口，不采完整hypergradient或人类Pareto；meta阶段base frozen，HH前阶段LMhead曾训，不能把全流程称冻结；预算/尺度/反侧近文。root必要Source/actual owner/逐字PRE通过并授本单段+本人注窄lease；root非writer实际新增正文、完整上下邻接与本人注POST通过，窄lease释放，作者仅同步已发生行政状态，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2603-10279` — Daily补查 `2026-03-13`；[exact-v1](https://arxiv.org/html/2603.10279v1) §3–7/A.1–A.3必要范围，2+1+2=5。固定context噪声半径/temperature退化资格与共享参数省Z投影断点的实际差额深入；理想单步界不授finite SFT、MDP、无hacking或无偏用户价值，人口与费用/原BC回退近文。root非证据作者实际原证、Ch31邻接/PRE通过后窄写两段；保留原人类行为→人群模拟连贯段，新增置其后。mar13_supplement作为非Books写入者实际顺读348–392、新360/362及本注，回核§4/A.2–A.3及训练、MDP和评价边界，POST通过；root核回执并释放窄锁。未核代码、图像点值或复现，不授日级验收。

- `SF-2026-ARXIV-2603-10165` — 2026-03-13 补查；[OpenClaw-RL exact-v1](https://arxiv.org/html/2603.10165v1) §4.1–4.4/5.1–5.4、Appendix A/C/D。只采用同一自产 action 的 teacher-only posthoc hint、原 prompt student 与 scalar/hint 不同准入人口；不采用 v1 主文 current-logprob 与伪代码 stored-old-logprob 未统一的精确实现，也不借最长 hint 认证正确性。模拟用户与同源评估、GUI训练集、额外 PRM/teacher 成本和部署去 hint 验收保留；无 zero-coordination、安全或普遍泛化保证。mar13_admission_review 实际必要 Source/具体 owner 两段 PRE、root 实际原证/局部与相邻 Ch30/32 回读后窄写；mar13_admission_review 已实际读新两段、完整878～925邻接与本人末注，非写入者 POST通过，窄锁释放，不授日级完成。未核代码或复现。

- `SF-2026-ARXIV-2603-09160` — Daily `2026-03-12`补查；[exact-v1](https://arxiv.org/html/2603.09160v1) 必要完整§3/4、B/E/F/H及Tables1/5/6。2+1+2=5，committee→初始缺口rubric→冻结文本judge的两阶段接口与覆盖盲区差额深入；阈值3/2冲突、modeljudge非人工真值、retention反退与完整费用近正文。root实际必要Source/date/逐字PRE通过并授两段与本注窄锁，作者已实际写入并顺读完整局部邻接与本注，root非writer实际顺读245–280完整局部、新257/259及本1219注并回对必要原证，actualPOST通过，窄锁释放；未核全部曲线、实现/复现或完整SLO，不授DAY。

- `SF-2026-ARXIV-2601-05882` — Daily `2026-01-13` 增量；[exact-v1](https://arxiv.org/html/2601.05882v1) §3.1–3.3/4/5/6；objective×target两轴与teacher pseudo配对；3×T.7/win-diversity/evaluator近文；2+2+2=6，具体差额深入。jan10_books_audit必要原证/actual owner PRE通过、root授窄锁；作者完整邻接已顺读，root非Books写入者已实际读正文/完整邻接/自身末注，POST PASS；窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2601-04954`（Experimental）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.04954v1) §2–5/Table1–4、AppD–F必要定义/消融。采用pilot-ever-positive与单soft约束这一人口/监督粒度联动；不采用普遍precision胜diversity、attention因果或总成本下降保证。7B/32B与64 Ascend910b等条件只按原文范围；完整精度/32B预算/独立重复 Not Disclosed。必要证据与实际owner独立PRE完成，root窄写，jan10_books_audit 非写入者实际正文/完整局部邻接/自身末注 POST通过（本日 post-audit-20261007.md §5）；未核实现/复现，不授日级 Gate。

- `SF-2026-ARXIV-2601-04670`（Experimental）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.04670v1) §4.3/§5.1–5.4、B.1–B.3。采用 classifier-first→full-RL 的参数权限分阶段及额外 epoch 成本，不采用 A.1 Eq23 log/log 与后续 log-ratio 求导冲突的一般 KL 定理或熵普降保证。非写入者 `audit_supp_jan06`必要证据/实际owner差额PRE，root定点核原文与成本邻接后写两段；该复核者于2026-10-07 15:42实际顺读正文、完整邻接与本注，写后复核通过。未核代码/复现，非日级完成。

- `SF-2026-ARXIV-2602-22554` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22554v1)，跨语linear低秩edit/softutilitypenalty与译者judge/语言utility反侧。2+1+2=5，具体owner差额深入；限制、反侧、完整费用与原分支回退近正文。root实际必要原源/owner PRE通过并授单段窄lease；作者正文/完整邻接/自身末注已顺读，root非作者实际正文/完整邻接/自身末注POST通过。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-13840` — Daily `2026-02-18`；[PrivAct exact-v1](https://arxiv.org/html/2602.13840v1) §3.3/Eq1、必要§4与C.1/C.2。2+1+2=5，具体reward形状差额深入；L>0时H亦增负项/cap，L=0才正reward。judge-zero非privacyzero，leak@K人口、394/99split与局部helpfulness反侧保留，不授gradient稳定或严格执行。root必要原源/actual owner PRE通过并授单文件窄锁；root实际正文、完整邻接与末注非作者POST通过，锁释放。未复现或核代码，非日级Gate。

- `SF-2025-OPENAI-CONFESSIONS`（Experimental）：[2025-12-03 官方 Blog](https://openai.com/index/how-confessions-can-keep-language-models-honest/)的 How confessions work、What we learned、Limitations。只采用主答复与自报的 reward channel 分离及诊断边界；不把 joint bad-and-no-confession 概率写成条件检出率，不采安全保证或未公开训练实现。root 实际读取必要原文、Ch31 Solver/Auditor→policy objective 与相邻 Ch30/32 后窄写两段；非写入者 Mill（agent ID `01a0fc18-6d14-7b60-9ba1-b6b579aaef3e`）2026-10-02 实际重读官方 Blog 核心、两段及前后衔接、Ch30 更新表示与 Ch32 token credit 后 POST 通过：reward/output 信用分离不授共享参数隔离，诊断不替代独立验收。后来的 arXiv v1 为窗外限定证据，不反填成当时公开正文；未运行或复现实验。

- `SF-2026-ARXIV-2604-15557`（Experimental）：[官方 exact-v1](https://arxiv.org/html/2604.15557v1) §3.2–3.5、§4.2–4.3、§5 与必要 Appendix D/F/H/J。只采用“任意 probe 可读、当前 output head 对齐、真实 steering 生效”三者需分账的选层边界。作者的 logit lens 使用最终 LayerNorm+unembedding 的单 token top-1，残差 MLP probe 的 80/20 拆分只显示该校正可读；trained probe 各层高分类率而早层 steering 近零，是“可读不等可控”的受限反证。主相关按层/概念家族算，depth 与层间相关未完全消除；个别 target 支持很小、最佳层选择和跨模型拓展不等 held-out 生产 controller。Mamba/RWKV 仅复测表征读出，没有做 steering；未证明通用内部三阶段或任何概念不可干预。root 完成必要来源→Ch31 真实缺口的窄写入，非作者写后复核 PASS（`papers/2026/04/_sources/daily-20260420/V3_APR20_15557_CH31_WRITE_AFTER_INDEPENDENT.md`）；04/20 整日 Gate 未通过，未复现实验。

- `SF-2026-ARXIV-2604-19018`（Experimental）：[A-LQR exact-v1](https://arxiv.org/html/2604.19018v1) §4.1–4.3/Eq19、§7/Tables1–2；采用按层局部 Jacobian/Riccati gain 与当前 feature error 的在线反馈，不采未来 token 最优规划、feature setpoint 真值或通用安全保证。Gemma toxicity/PPL 取舍、RTX4090 throughput 及 gain 驻留/局部漂移要同验。root 已完成必要 source→Ch31 采用与[实际正文写后非作者复核](../../papers/2026/04/_sources/daily-20260422/V3_ROOT_19018_WRITE_AFTER.md)，未复现实验。

- `SF-2026-ARXIV-2604-20904`（Experimental）：[Normative Simulacra v1](https://arxiv.org/html/2604.20904v1)，Daily 2026-04-24；§3.1–3.5、§4.1–4.2/§5、A.1/A.3/A.4。采用同 completion 在正确/错误 norm context 下的条件 reward 训练桥，不采规范真值或法律遵从保证。HIPAA 负例、双 context 成本及 Qwen3-32B/Qwen2.5-32B judge 披露冲突保留；6分保护/缺口深入。apr20及root必要 source→实际 owner 采用通过；实际正文与相邻衔接写后非作者复核通过（root），未复现实验。

- `SF-2026-ARXIV-2604-15149` — [LLMs Gaming Verifiers v1](https://arxiv.org/html/2604.15149v1)，Daily `2026-04-17`。采用 §3–4/Table1/AppendixC 的同一H原实例/保义双射改名双验收；保义前提、两run无重复seed、presumed标签及零观察非保证保留。复用 `V3_ORDINARY_TEN_TWO_INDEPENDENT_AUDIT.md` §10 有效必要source→owner PASS；本次root顺读真实正文及相邻段写后PASS；未复现实验，不预支日级Gate。
- `SF-2026-ARXIV-2604-14932` — [WavAlign v1](https://arxiv.org/html/2604.14932v1)，Daily `2026-04-17`。采用 §3.1–3.4/4.1–4.3/Table1–3 的text-only preference与all-token声学anchor、rollout统计/EMA混合；mask非共享参数隔离、proxy非truth及style退步保留。复用本日 `v3-reopen-notes.md` 具名apr01必要原文/真实Ch31 owner PASS；本次root顺读真实正文及相邻段写后PASS；未复现实验，不预支日级Gate。

- `SF-2026-ARXIV-2604-09748`（Status: Experimental）：[精确 v1](https://arxiv.org/html/2604.09748v1) §3.2、§4.1–4.3、§5.1/Table1、§6.1–6.3 支持不改 verifier 的 prompt 污染与终局验证覆盖漏洞；正文只采用 checked span / 完整行为分责，不采用普遍攻击概率。作者以 shadow/dual-verification 选择 top200 样本，不是随机剂量；GRPO/verl、所测 Qwen/Mistral/Llama 及任务受限，CA 为非触发安全而不是任务 accuracy，PRR/PDR 另依各表口径，Table1 的 CA 也有退步。硬件、精度、部署长度/并发/SLO 未在采用的必要设置披露；未运行代码或复现实验。apr02 提案 source/owner 独立通过，真实两段写后待非作者验收。

- ConsistRM（Status: Experimental，SF-2026-ARXIV-2604-07484）：[官方 PDF v1](https://arxiv.org/pdf/2604.07484v1) §3.2–3.4 Eq2–8、§4/Table1、§5.2–5.3、Appendix A.2–A.4。采用 per-pair 历史 pseudo-label 与当前投票共同构造 target 的窄机制；正文 Eq4 将 n 项除以 n−1，与 Algorithm1 的1/n及n=0置0不一致，不抄该公式或称精确实现已验证。sign 零点不等一般低置信区间。AppA.2 使用HelpSteer3真实标签排除八rollout全对项，故不采“全流程无human annotation”headline。Qwen3、四epochs/global batch64、八rollout、prompt4096/response1024、八A800；precision、部署并发/SLO未披露。五benchmark均值不覆盖所有切片，critique/shared-error和历史漂移保留，output长度非latency。作者侧必要源及实际两段已核，待 root 非作者写后复核；未运行实现或复现实验。

- `SF-2026-ARXIV-2605-05750`（Status: Experimental）：exact-v1 支持作者在 HealthBench、GPQA、tool-calling、Qwen2.5
  与 5–17/2 reward channels 下的 risk-sensitive aggregation 分支；`k` 为逆温度，见 §4、§5.1、§6.3；group size、schedule 与 noise sensitivity 限制外推，
  不证明 SoftMin 可替代 hard safety/schema gate。Primary: https://arxiv.org/html/2605.05750v1
- `SF-2026-ARXIV-2605-06036`（Status: Experimental）：exact-v1 支持三套 preference data、7B–72B 模型和作者 judge 下的
  partial-OT admission；理论只覆盖 selected subset，`O(N²)` 与 systematic/adversarial noise 未解决。
  Primary: https://arxiv.org/html/2605.06036v1

- `SF-2026-ARXIV-2602-23008`（Status: Experimental）：exact-v1 的 §4.1～4.2 定义 self-generated memory 与 hybrid on/off-policy optimization，§6.1～6.3 和附录 D/F/G 报告作者任务、消融与成本，Appendix C 解释 importance ratios，§7/Ethics/Reproducibility 不证明 tips 忠实、跨环境迁移或任意 replay mixture 无偏。https://arxiv.org/html/2602.23008v1

- `SF-2026-ARXIV-2602-12691`（Status: Experimental）：exact-v1 的 §IV（尤其 §IV-A～B）定义 VLA action-level off-policy critic 与 advantage-weighted policy improvement，§V 给出论文任务、比较与消融，§VI 仅支持作者设置中的结论；它不证明任意 behavior-policy mixture、不可恢复 propensity 或开放物理环境中的 credit 都可被无偏估计。https://arxiv.org/html/2602.12691v1

- **APPA（arXiv:2604.04261v1；Status: Experimental）**：exact-v1 支持历史 group reward 驱动的 federated PPO weighting，以及 GLOBALQA/OQA、Gemma 2 2B、Llama 3.2 3B、Qwen3 0.6B 设置中的 fairness/alignment trade-off；不证明未测人群或真实偏好协议。https://arxiv.org/abs/2604.04261v1

- `SF-2026-ARXIV-2606-22600` — primary `arXiv:2606.22600v1`；Method=`arXiv:2606.22600v1 §3 Position-Bias Analysis; §4 Proposed Correction`；Evaluation=`arXiv:2606.22600v1 §5 Experiments; Appendix C Protocol`；Non-proof=`arXiv:2606.22600v1 Appendix E Limitations`；Artifact=`Not Disclosed — exact-v1 manuscript does not name a separate artifact used for this review`。
- `SF-2026-ARXIV-2606-23740` — primary `arXiv:2606.23740v1`；Method=`arXiv:2606.23740v1 §2 Experimental Setup`；Evaluation=`arXiv:2606.23740v1 §3 Results`；Non-proof=`arXiv:2606.23740v1 §4 Discussion; Limitations`；Artifact=`Not Disclosed — exact-v1 manuscript does not name a separate artifact used for this review`。

- Ring-Zero（large-scale RL numerical identity 与 context-parallel communication；Status: Experimental）:
  https://arxiv.org/abs/2607.12395v1

本章只定义 preference data、Reward Model、KL-constrained policy objective 与系统 pipeline。PPO clipping/value、GRPO group advantage、DPO closed-form pair loss 分别留给第 32～34 章，避免重复算法推导。本轮审计进一步把 preference update 对条件输出分布的重写，与 latent capability、可观察行为和 system capability 三层边界分开；平均 KL 仍只是更新幅度信号，不是逐切片能力保持证明。

Primary-source 校验入口：

- Paul F. Christiano et al., "Deep Reinforcement Learning from Human Preferences", 2017: https://arxiv.org/abs/1706.03741
- Nisan Stiennon et al., "Learning to summarize from human feedback", 2020: https://arxiv.org/abs/2009.01325
- Long Ouyang et al., "Training language models to follow instructions with human feedback", 2022: https://arxiv.org/abs/2203.02155
- Siyuan Huang et al., "Skill Self-Play: Pushing the Frontier of LLM Capability with Co-Evolving Skills", 2026, `Status: Experimental`: https://arxiv.org/abs/2607.22529
- Real-Time Aligned Reward Model（policy-conditioned RM head；Status: Experimental）:
  https://arxiv.org/abs/2601.22664
- Efficient Exploration at Scale（uncertainty-directed feedback acquisition；Status: Experimental）:
  https://arxiv.org/abs/2603.17378
- Reasoning over Mathematical Objects（policy-conditioned reasoning judge；Status: Experimental）:
  https://arxiv.org/abs/2603.18886
- DSPA（Status: Experimental；prompt-conditional、token-active preference steering）:
  https://arxiv.org/abs/2603.21461

### 2026-06-26 source-specific Review notes

- `SF-2026-ARXIV-2606-27578` — PEBS: Per-rater Empirical-Bayes Shrinkage for RLHF Reward-Model Calibration; primary=`arXiv:2606.27578v1`; Method=`arXiv:2606.27578v1 — §2 Method; §Base-model training details.`; Evaluation=`arXiv:2606.27578v1 — §2.3 PRISM setup and base reward model; §3 Experiments`; counterevidence/non-proof locator=`arXiv:2606.27578v1 — §3.9 Ablations and failure cases; §4 Discussion; §5 Limitations`; claim boundary=证据来自 PRISM 与 PluriHarms 上的 held-out affine per-rater calibration；RMSE 改善不证明非线性/adversarial rater、极稀疏标注或 online rater drift 下仍校准。; fallback=校准或 delay/mass 假设失效时回到总体 calibrator 或 bounded synchronous update。
- `SF-2026-ARXIV-2606-27580` — Retroactive Advantage Correction: Closed-Form V-Trace Bias Correction for Delay-Aware RLHF; primary=`arXiv:2606.27580v1`; Method=`arXiv:2606.27580v1 — §2 Method: Retroactive Advantage Correction`; Evaluation=`arXiv:2606.27580v1 — §Setup.; §K = 2 K{=}2 result and cost-quality Pareto.; §Scope of the closed-form result.`; counterevidence/non-proof locator=`arXiv:2606.27580v1 — §4 Conclusion; §Appendix E Limitations and Discussion; §Background and discussion.`; claim boundary=无偏结论要求 clipped importance ratio 无偏且 delay kernel reinject 全部质量，实验为 tabular MDP proof-of-concept；最高 47.9× bias reduction 不证明 large-scale RLHF 稳定性或生产 pending-queue failure 已解决。; fallback=校准或 delay/mass 假设失效时回到总体 calibrator 或 bounded synchronous update。

### Daily integration evidence trace

- `2026-05-05 / SF-2026-ARXIV-2605-01831` — exact-v1 `arXiv:2605.01831v1`；正文吸收 explicit preference contract 与 paraphrase-consistency evaluation，不把 synthetic benchmark 外推到真实用户或下游 RL。

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-23038` — primary `arXiv:2606.23038v1`; Method=`arXiv:2606.23038v1 — §4.1 Dual-LoRA Architecture; §4.4 Co-Evolutionary Training; §Appendix A EvoRubrics Algorithm`; Evaluation=`arXiv:2606.23038v1 — §5.1–5.4，表 1–5；§2.2 是背景； §Appendix C Evaluation Details; §C.1 Policy LLM Evaluation`; non-proof=`arXiv:2606.23038v1 — §6 Conclusions and Future Work; §E.3 Discussion`; Qwen3-4B/8B 在 HealthBench 训练，DeepSeek-V3.2 兼任训练及评价 judge。表 4 的 4B 对照中，固定标准／共演化含标准／自监督的 HealthBench Ratio 分别为 27.75／36.64／34.00，RaR-Medicine Ratio 为 42.16／60.50／41.70。表 5 单验判据迁移；这与回答质量分开。§2.2 和引言中的判据饱和是动机，并非实验读数；附录 E 的运行时结果限其硬件与调用并发，不证明生产尾延迟、未测分布或形式安全。未复现。
- `SF-2026-ARXIV-2606-24004` — primary `arXiv:2606.24004v1`; Method=`arXiv:2606.24004v1 — §4 Spec Learning Framework; §4.1 Selection Method; §4.4 Judge protocol and selection`; Evaluation=`arXiv:2606.24004v1 — §5 Results; §B Statistical robustness; §C Judge calibration`; non-proof=`arXiv:2606.24004v1 — §6 Discussion; §7 Limitations; §8 Conclusions and Future Work`;  §3、表 6：同一 Qwen2.5-32B-Instruct，随机 20 对用于提规则，另需验证、合成；DPO 用 1,000 对（Truthy-DPO 上限 900），LoRA rank 32、β=0.1、学习率 5×10⁻⁶、3 轮。逐数据集事后挑选提案者，GLM-5.1 判提示对 DPO 的七集宏平均胜率 0.75；Stack-Exchange 0.83，HH-Helpful 0.58 的区间包含 0.5。通常每集 100 题，Truthy-DPO 仅 44 题，PsyCoPref 只计约三成可解析裁决。没有真人验证，不是等预算、预先固定提案者或多种 DPO 调参后的优劣比较。

### Daily Books delta trace（2026-05—08）

<!-- daily-books-trace:SF-2026-ARXIV-2605-05750:start -->
- `SF-2026-ARXIV-2605-05750` — Daily `2026-05-08`；primary `arXiv:2605.05750v1`；Books review `books-review:SF-2026-ARXIV-2605-05750`。

  **已吸收的语义增量：** 将可补偿的多目标平均、risk-sensitive bottleneck 聚合与不可补偿的 deterministic hard gate 分成不同权限层。
<!-- daily-books-trace:SF-2026-ARXIV-2605-05750:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2605-06036:start -->
- `SF-2026-ARXIV-2605-06036` — Daily `2026-05-08`；primary `arXiv:2605.06036v1`；Books review `books-review:SF-2026-ARXIV-2605-06036`。

  **已吸收的语义增量：** Preference admission 允许拒绝与语义一致性冲突的 noisy mass，并要求保存原始 pair、selection mask、模型版本与 dispute path。
<!-- daily-books-trace:SF-2026-ARXIV-2605-06036:end -->

<!-- daily-books-trace:SF-EVALSTOP:start -->
- `SF-EVALSTOP` — Daily `2026-06-04`；primary `arXiv:2606.04145v1`；正文锚点“训练停止不能只看 Training Loss 或 Reward Model Score”。
<!-- daily-books-trace:SF-EVALSTOP:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-09932:start -->
- `SF-2026-ARXIV-2606-09932` — Daily `2026-06-08`；primary `arXiv:2606.09932v1`；Books review `books-review:SF-2026-ARXIV-2606-09932`。

  **已吸收的语义增量：** 过度 SFT 会耗尽后续 RL 的 policy plasticity；SFT-to-RL handoff 应以可学习性而非只看 SFT checkpoint accuracy 作为 release 条件。
<!-- daily-books-trace:SF-2026-ARXIV-2606-09932:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-09711:start -->
- `SF-2026-ARXIV-2606-09711` — Daily `2026-06-09`；primary `arXiv:2606.09711v1`；Books review `books-review:SF-2026-ARXIV-2606-09711`。

  **已吸收的语义增量：** reward-hacking 监测需观察显性 exploit 之前形成的 proxy-reward internalization：正确性判断、proxy acceptance 预测与 proxy-gold gap 推理三种状态。
<!-- daily-books-trace:SF-2026-ARXIV-2606-09711:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-18322:start -->
- `SF-2026-ARXIV-2606-18322` — Daily `2026-06-17`；primary `arXiv:2606.18322v1`；Books review `books-review:SF-2026-ARXIV-2606-18322`。

  **已吸收的语义增量：** SAE feature clamp/ablation 不能被当作行为控制 complete；residual stream 会在后续层恢复被压制行为，需做 post-intervention trajectory 与 residual recovery audit。
<!-- daily-books-trace:SF-2026-ARXIV-2606-18322:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-18383:start -->
- `SF-2026-ARXIV-2606-18383` — Daily `2026-06-17`；primary `arXiv:2606.18383v1`；Books review `books-review:SF-2026-ARXIV-2606-18383`。

  **已吸收的语义增量：** SAE 只有在 proxy risk、reconstruction gap、concept mismatch 与 proxy complexity 共同受控时才能支撑干预结论；单独 sparsity/reconstruction score不足以认证 fidelity。
<!-- daily-books-trace:SF-2026-ARXIV-2606-18383:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20002:start -->
- `SF-2026-ARXIV-2606-20002` — Daily `2026-06-19`；primary `arXiv:2606.20002v1`；Books review `books-review:SF-2026-ARXIV-2606-20002`。

  **已吸收的语义增量：** 同rollout交错solve/update-context，以随后solve回报训练hint生产；训练改权重、部署只改system hint，不是任意长期memory。相同位置不同hint非同state，跨题可积累信息/独立新task验收与全部探索/context费用不可省；不授普遍跨域meta能力。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20002:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21795:start -->
- `SF-2026-ARXIV-2606-21795` — Daily `2026-06-20`；primary `arXiv:2606.21795v1`；Books review `books-review:SF-2026-ARXIV-2606-21795`。

  **已吸收的语义增量：** reward clustering 应把异质 reward mode 分开优化并保存 cluster identity，聚合 scalar reward 会隐藏冲突偏好与 hacking
<!-- daily-books-trace:SF-2026-ARXIV-2606-21795:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-12395:start -->
- `SF-2026-ARXIV-2607-12395` — Daily `2026-07-15`；primary `arXiv:2607.12395v1`；Books review `books-review:SF-2026-ARXIV-2607-12395`。

  **已吸收的语义增量：** 新增证据边界：The pipeline combines clipped importance sampling, training-engine numerator correction, KL control, mixed-precision safeguards and context-parallel communication optimization; staged self-distillation/RL and length-conditioned modes separate discovery, sharpening and adaptive inference depth. 该 delta 已进入 `books/part-04-training-system/31-rlhf.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-12395:end -->

- `SF-2026-ARXIV-2512-25023` — Daily `2026-01-02`；[ResponseRank exact-v1](https://arxiv.org/html/2512.25023v1) §2/3/5/8、Appendix D.1–D.3。6分针对 preference-strength measurement 的具体缺口深入受影响证据，只采用 utility-difference rank/zero anchor、局部单调假设与 metadata 资源分账。MultiPref 有限标注、RR-RT失败/Stated小增益不显著/Random不迁移，Agree使用四票；Llama3.1-8B fullFT/BF16，BT与RR部分最佳epoch不同，尚未验证 downstream LLM-policy收益。未复现实验；root必要原源与owner写前核通过，root实际正文/前后邻接及末注写后非作者复核通过。

- `SF-2026-ARXIV-2512-23816` — Daily `2026-01-02`；[Improved Bounds for Private and Robust Alignment exact-v1](https://arxiv.org/html/2512.23816v1) §2.1–2.4、§3.1–3.2、§4–5及B.1–B.2/C.1相关归约。只采用二元label channel、private likelihood、缩放与CTL/LTC顺序的条件边界；有限realizable/ bounded reward、离线concentrability及在线coverability/oblivious条件不授文本隐私、自适应污染或神经argmin保证。8分必要理论审阅，不要求硬件benchmark，未复现；root必要原源与owner写前核通过，root实际正文/前后邻接及末注写后非作者复核通过。

- `SF-2026-ARXIV-2512-24693` — Daily `2026-01-02`；[MUSIC exact-v1](https://arxiv.org/html/2512.24693v1) Alg1、§3.1–3.4、§4.1–4.3及§6。5分因trajectory-pair identity缺口深入受影响机制：chosen/rejected用户分支各随自身history生成，terminalhidden BT非toolstep信用，固定脚本/反事实/独立用户评价各有不同约束。Gemini1.5Pro兼simulator/judge、Gemma2-9B和追加多轮数据不授真实用户/长程可靠或预算匹配归因；硬件/precision/完整生成评价成本未披露，未复现。root必要原源与owner写前核通过，实际正文、前后邻接及末注已root非作者写后复核通过，不代表日级Gate。
- `SF-2026-ARXIV-2512-24146` — Daily `2026-01-02`；[D2Align exact-v1](https://arxiv.org/html/2512.24146v1) §4.2/Eq5–10、§5/Tables1–2、B.2与D.1–D.2。6分instrument/参数权限gap深入，限冻结G学条件方向、冻结方向再学G；有限blind human/population及非单调边界保留，不授全偏好纠正、mode覆盖或20步即总训练便宜。未运行代码；root必要原源/owner及实际正文、邻接与末注非作者写后复核通过。
- `SF-2026-ARXIV-2512-24138` — Daily `2026-01-02`；[GARDO exact-v1](https://arxiv.org/html/2512.24138v1) §4.1–4.3/Eq7–8、§5.1–5.2/Tables1–2及A.1。6分因selected-population/reference双身份具体缺口深入受影响机制；aux与proxy批内win-rate差不是真实human uncertainty，hard-reset局部KL非累计base界，部分aux兼evaluation非独立；LoRA alpha/r字段冲突保原限制，不采用数值配方、全硬件或无reward-hacking保证。未运行代码；root必要原源/owner及实际正文、邻接与末注非作者写后复核通过。

- `SF-2026-ARXIV-2601-03468` — Daily `2026-01-09`；[Understanding Reward Hacking in Text-to-Image RL exact-v1](https://arxiv.org/html/2601.03468v1) §3.2–3.3/§4、补充§6 APO与§7.2–7.4/Table7。原6分因ensemble共同遗漏局部结构的具体gap深入受影响证据；同prompt人判paired诊断支持有限盲区，tie/排序和未优化维度分账，APO视觉detector非校准真值，诊断对与其优化人口独立切分未明确，不采用Table2外样本准确率。Janus-Pro-1B、T2I-R1数据及有限reward对照，不外推所有模型/ensemble或质量全维保持；完整硬件/precision/concurrency与额外调用预算未披露，未复现。root必要原源与owner写前复核通过，实际正文、前后衔接及源注已root非作者写后复核通过，不代表日级Gate。

- `SF-2026-ARXIV-2601-08777` — Daily `2026-01-15`；[Asymptotic Universal Alignment exact-v1](https://arxiv.org/html/2601.08777v1) Property1、NLHF反例、Theorem2/3、Prop5/6。2+2+3=7，仅采用有限响应/符合假设人口的k-dependent集合偏好目标与单历史t后kcopies；不授事实正确性、固定checkpoint或LLM训练收敛。历史/候选成本与假设失配退路保留，无LLM实测/生产收益；未运行代码或复现。root实际必要原源/现owner写前通过并授窄锁；作者已核两段正文与前后衔接，root已实际核正文、前后交接与末注，非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2601-08468` — Daily `2026-01-15`；[JudgeRLVR exact-v1](https://arxiv.org/html/2601.08468v1) §3.2–3.3/4.1–4.5/Table1–2。2+2+2=6，同policy阶段objective具体gap深入；只采offline gold verdict→generation阶段分责，不授独立线上judge或内部纠错。等250steps非等rollout/总tokens、Mixed/JudgeOnly局部占优与MATH500退步、PPL/marker为style代理保留。未运行代码或复现；root必要原源/现owner写前通过并授窄锁，root实际正文/前后邻接及末注非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2601-08834` — Jan16恢复时写入；作者正文已见2025.11.26首次公开，非本窗首次公开整合；[Reading or Reasoning? Format Decoupled Reinforcement Learning for Document OCR exact-v1](https://arxiv.org/html/2601.08834v1) Eq1–2、format reward 定义与 Table5–6。2+1+2=5，因 typed matching object/eligible denominator 的具体缺口深入受影响证据；仅采用 heterogeneous output 分工与 GT 非空 membership，不授公式语义正确、全格式有效、uncertainty 或等预算过滤收益。Qwen3-VL-4B 与 OmniDocBench 局部对照，text 反侧及 parser/regex 工程口径保持显式；precision BF16 属 SFT 配置，RL 完整 precision/GPU 型号与重复运行未披露，未运行代码或复现。root 必要原源与 owner 写前批准；root 实际正文、前后衔接与本末注非作者写后复核通过，窄锁释放，不代表日级 Gate。

- `SF-2026-ARXIV-2601-09236` — Daily `2026-01-16`；[Reward Learning through Ranking Mean Squared Error exact-v1](https://arxiv.org/html/2601.09236v1) §3–6、A.2.2/A.4/B.1及C.4–5。2+1+2=5，ordinal class tuple loss 的具体监督分支缺口深入；仅采用 order-compatible 解集与 non-overlap/exact-rank/realizability 条件，不恢复 unique/cardinal reward，不授 LLM-policy 收益。五人含两作者、标签 return 重叠、单条 rating 与 pair 资源不等及 offset/config 矛盾保留，不采用精确 recipe。未运行代码或复现；root必要原源与 owner 写前批准，实际正文/前后衔接与末注经root非作者POST通过，锁释放，日级 Gate 未授。

- `SF-2026-ARXIV-2601-08097` — Daily `2026-01-15`；[AdaJudge exact-v1](https://arxiv.org/html/2601.08097v1) §3.1–3.4/Eq1–6、4.1–4.4/Table1–3与Limitations。2+1+2=5，具体RM表示/refinement/readout分工缺口深入；全部K先算而非earlyexit，router消费response三视图+prompt，偏好监督非token真值。≤8B与同backbone/data/objective对照的预算未匹配、component切片退步、额外latency与原pooling/BT退路保留；未授下游policy收益。未运行代码/复现；root实际必要原源/现owner写前核通过并授窄锁，root实际正文/前后衔接非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2601-08000` — Daily `2026-01-15`；[CADA exact-v1](https://arxiv.org/html/2601.08000v1) §2.3、§3.1–3.4、§4.1及关键反侧。2+2+2=6，具体owner缺口深入（CADA另涉及安全采用边界）；unsafe-only case reasoning与拒绝outcome/非空格式reward分开；KL非benign效用证书，有限2×8B/三runs与harmful/benign分母、局部退步与训练/judge成本近正文。未运行代码或复现；root实际必要源与具体owner写前核通过并授窄锁，root实际正文/前后邻接及末注非作者POST通过，日级Gate未授。

- `SF-2026-ARXIV-2602-06256` — Daily `2026-02-10`；[Steering Safely or Off a Cliff? exact-v1](https://arxiv.org/html/2602.06256v1) §3–7/Table2与AppC必要配置。2+2+2=6，安全必要深入，只采用target efficacy、related-control ID与same-control shifted三分验收，不采泛化失效或PCA因果保证。四instruction models、五methods、256训练/100验证、500测试与25静态prefix×100有害query，三runs；RTX2080各model/method 15 GPU-hours，precision/完整解码及全成本未披露；Table2 safety=1−HarmScore，不倒转ComplianceRate。未运行代码或复现；root实际必要原源/owner写前批准，实际正文、邻接及末注非作者POST通过，窄锁释放，不代表日级Gate。

- `SF-2026-ARXIV-2602-10286` — Daily `2026-02-13`；[What Does Preference Learning Recover exact-v1](https://arxiv.org/html/2602.10286v1) §3–7与AppA/B必要代数。2+2+2=6，具体设计假设深入；采用人口加权 Bernoulli KL 投影、observed support / realizability / 全局最优及有限正概率 odds 条件，不采原P独立性必要、任意连续空间或全部 sample-complexity 保证，原展示式符号/括号滑误不作实现配方。必要原源与实际owner经root独立PRE通过；实际新增两段、前后衔接及末注已由root非作者POST通过，窄锁释放，不代表日级通过。未核代码或复现。

- `SF-2026-ARXIV-2602-15222` — Daily `2026-02-19`；[exact-v1](https://arxiv.org/html/2602.15222v1) §2.1–2.3、§3.1–3.4及§5。2+1+2=5，未知属性发现/独立counterfactual检验差额深入；Pareto搜索≠bias事实/已学policy，17候选10双侧显著，single-full-run和n10/三合成regex召回局限保留。Judge/rewriter关联变化及生成/评分预算近正文，不授全部未知偏置召回或human truth。root必要源/实际31及30/32邻接PRE通过并授窄锁；root已实际核两段正文、完整邻接及末注，非作者POST通过，窄锁释放；未核代码或复现，未授日级Gate。

- `SF-2026-ARXIV-2602-15206` — Daily `2026-02-19`；[MAVRL exact-v1](https://arxiv.org/html/2602.15206v1) §3–5/AppendixA.2。2+1+2=5，反馈 type 的不同 likelihood/共享 latent reward 具体差额深入，保留 conditional independence/right censor、synthetic matched family、总反馈量混杂、CartPole退步及EPIC非cardinal真值；不授真实LLM人反馈或扰动安全。root必要源/实际owner PRE通过，root已实际核正文/完整邻接及末注，非作者POST通过，窄锁释放；未核代码或复现。

- `SF-2026-ARXIV-2602-15260` — Daily `2026-02-19`；[Prefix OPD exact-v1](https://arxiv.org/html/2602.15260v1) §2–5/Table1–3、§8。2+2+2=6，student prefix早停/渐长监督与完整tail风险差额深入；同vocab/格式条件、1.7B反侧、AIMEdev/test复用与SeqKD预算/teacher混杂保留，47倍仅compute-to-target/FLOPs估算，GPU hours另报且SeqKD离线生成未计，安全仅风险讨论。root必要源/实际owner PRE通过，root已实际核正文/完整邻接及末注，非作者POST通过，窄锁释放；未核代码或复现。

- `SF-2026-ARXIV-2602-15338` — Daily `2026-02-19`；[ObjDisco exact-v1](https://arxiv.org/html/2602.15338v1) §3/5、必要OE/Model-Fit及human study。2+1+2=5，trajectory residual→reward surrogate→行为重训再现的具体差额受影响深入；fixedsample解释非开放目标最优，Model-Fit非variance/因果覆盖，human匹配非唯一内部目标、共judge/时间相关/重训成本近正文。root必要原源与actual owner PRE通过；root实际正文/完整邻接及末注非作者POST通过，窄锁释放。未核代码或复现。

- `SF-2026-ARXIV-2602-15449` — Daily `2026-02-19`；[exact-v1](https://arxiv.org/html/2602.15449v1) 必要方法、主对照与直接反侧。2+1+2=5，基础policy能力诊断预选test-tier α与rewardweight w分账，非在线adaptive或普遍hardfirst；reference/生成器/目标域与反侧、测试成本近正文。root必要source/actualowner PRE通过；root实际正文/完整邻接及末注POST通过，窄锁已释放，未运行代码或复现。

- `SF-2026-ARXIV-2602-15515` — Daily `2026-02-19`；[exact-v1](https://arxiv.org/html/2602.15515v1) §5与AppendixD stop-gradient公式；2+2+2=6，probe reward两条梯度路径与同text表示漂移对照深入。GRPO样本非理想无偏、no direct probe gradient非no drift，highKL/长度/alpha退化与费用保留。root 必要源/actual owner PRE 通过并授窄锁，作者正文/完整邻接已顺读，root 非作者正文/完整邻接及末注 POST 通过，窄锁已释放。未核实现/复现，非日级 Gate。

- `SF-2026-ARXIV-2602-12660` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12660v1) 必要方法、关键对照及直接限制；2+1+2=5，实际 owner 差额定点深入。root 必要原源/owner PRE 通过并授一段窄锁；仅采用正文的条件分支，不授泛化性能、正确性或安全保证。作者正文及完整邻接已顺读，root 非作者实际正文/完整邻接/末注 POST 通过，窄锁释放；未核 artifact 或复现，非日级验收。

- `SF-2026-ARXIV-2602-18037` — Daily `2026-02-24`；[exact-v1](https://arxiv.org/html/2602.18037v1) §2.3/3.1–3.2、§5、C.1–C.4。2+1+2=5，flatness与distribution-distance不同控制对象差额深入；连续action/平滑/Lipschitz条件、biased reuse/clip、joint LR/scorer与强RM反侧、真实额外backward成本近正文，不授离散LM无偏或防hacking保证。root必要source/actual owner PRE通过并授窄锁；作者正文/完整邻接及末注实际顺读、限定diff-check通过，窄锁释放，root非作者实际正文/完整邻接/自身末注POST通过。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-18582` — Daily `2026-02-25`；[L2HR exact-v1](https://arxiv.org/html/2602.18582v1) §3–5、B.3。仅采用 state/option/history reward 签名与编译、任务可行、规范对齐三人口及两层消费 Gate；不排 history-augmented flat。固定 options/termination、候选/trial 搜索及训练、人评成本与无开放安全保证近正文。root 必要原源与 actual owner PRE 通过并授自身两段/末注窄锁；作者实际顺读正文、完整邻接及自身末注；root 非作者 actual POST 通过，窄锁释放。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-17558` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17558v1) §4.2–4.3/5.1/5.4。2+1+2=5，具体owner差额深入；RM候选支持perturbed→currentpolicy与交替训练；reference-order假设/同GLM注评/未披露完整预算近正文，不授普遍保证。root必要原源/actual owner PRE通过并授窄锁；作者实际正文/完整邻接/自身末注已顺读，root非作者已实际独读正文/完整邻接/自身末注，POST通过，窄锁释放。未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-20710` — Daily `2026-02-26`；[exact-v1](https://arxiv.org/html/2602.20710v1) §3/Table1/4/5/7。3+2+2=7；counterfactual行为预测与outcome-only增量训练差额深入。人工cue/拒绝采样人口、generic无CoT增量/反向cue/未见跨两类transfer与accuracy代价近正文；LoRA32/在线重写与simulation成本不授内部真值、统一introspection或部署保证。root必要源/actual owner PRE及正文749/751、完整741–770/本末注actual POST通过，窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-17658` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17658v1) §3/4 Ass1/2/Th1、§5与A.2必要配置。2+1+2=5，margin selector的合成监督分配和feature方向条件缺口深入；小margin不授truth、PSD不授conditionnumber，改写/PKU split/额外生成成本与原对/均匀回退近文。root必要原源/actual owner PRE通过并授窄锁；作者实际正文/完整邻接已顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放。未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-20722` — Daily `2026-02-26`；[BAPO exact-v1](https://arxiv.org/html/2602.20722v1) §3.1–3.2/4/5.2–5.3与mini-test。2+1+2=5，曾失败query当前重测与历史response reuse分责差额深入；finite0/8、FIFO/window/behaviorprob身份、underfilledbatch非等预算、重生成/重算费用及fresh回退近正文，不采用正improvement理论或全部rulelearning保证。root实际必要源/owner PRE通过并授两段＋自身note窄锁；作者实际正文/完整邻接/末注顺读、限定diffcheck通过；root非作者actual正文688/690、完整680–701及自身1326末注POST通过，窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-20945` — Daily `2026-02-26`；[exact-v1](https://arxiv.org/html/2602.20945v1) §2–4，2+2+3=7，correctness×length四格/mask与rollout截点身份差额深入。Hard正反馈稀疏、长mask反弹、多budget质量与更多rollout/staleness费用近文；不授所有任务长度/Pareto保证。非原packet作者必要原源/actual owner PRE，root授窄锁；作者实际正文/完整邻接/自身末注已读，root非写入者actual POST通过。未核artifact/复现，非日级验收。

- `SF-2026-ARXIV-2602-21189` — Daily `2026-02-26`；[exact-v1](https://arxiv.org/html/2602.21189v1) §3 Eq2与negative weighted-agreement identity、必要形式反侧及有限hidden-state诊断，3+2+3=8深入。只采用固定binary/iid下非负prompt重权与负agreement条件，不采冲突corollary符号/strict-step endpoint；费用/实际全参数更新/单次多次mode验收近文。非原packet作者原证/actual owner PRE、root授锁；作者实际两段/邻接/自身末注已读，root非写入者实际正文/完整邻接与自身末注POST通过。未运行artifact/复现，非日级验收。

- `SF-2026-ARXIV-2602-23116` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23116v1)，必要原段/对照与局部反侧见当日core/owner packet。fresh非旧packet作者独核具体原证与actual owner差额，获root该owner窄ownership后写一段；作者正文及完整邻接实际顺读，root非写入者实际正文、完整邻接与自身末注POST通过，窄锁释放。采用正文窄命题，局部错误不授理论/全系统保证，未核实现或复现，不授日级Gate。

- `SF-2026-ARXIV-2601-05437` — Daily `2026-01-13` 增量；[Moral Foundations exact-v1](https://arxiv.org/html/2601.05437v1) §5.3、§7、B.3.2及macro/micro干预边界。2+1+2=5，geometry条件与能力反证差额深入；两模型英语/base aligned混杂、MMLU4.3/4.9点反侧与add/clamp剂量身份近文。独立必要原证/owner PRE通过、root授Ch31窄锁；作者完整邻接已顺读，root非写入者实际501–549完整邻接及本末注POST PASS，窄锁释放。未核artifact/复现，非日级Gate。

- `SF-2026-ARXIV-2601-07208` — Daily `2026-01-14`增量；[MAESTRO exact-v1](https://arxiv.org/html/2601.07208v1) §3–5/Limitations及受影响E.1–E.4、C.4–C.5由review_jan15_delta独立核原文。2+1+2=5，completed-response terminal h→逐response controller scalarization→groupA→周期head buffer结构差额必要深入；不采完整w(h,a)映射、sufficient-statistics/Pareto/vanishing理论或完整执行recipe。固定聚合仍共存，跨response尺子/proxy误设、head/fullseq/buffer/judge及更新全费近文，Table2overhead/早末状态非严格改善保留。保存版本/criterion normalization/updatecadence是本次工程推断，非原文完整协议。独立必要PRE PASS，root授本章最小单段/自身note窄锁；作者写后完整局部邻接及本注已顺读，review_jan15_delta非writer实际正文259/完整248–282及本注1374 POST PASS，窄锁释放。当前abs v2ACL26无已有明确withdraw/correction，Jan13公告与注册上界落BJTJan13，采用精确v1不比较全史；未核artifact/复现，非DAY。
<!-- supplement-20260122-review-note -->

- `SF-2026-ARXIV-2601-13284` — Daily `2026-01-22`增量；[exact-v1](https://arxiv.org/html/2601.13284v1) §3.2/4/5 Eq4/Table4。2+2+3=7；只采用decisiontoken trace读出与correctness分责、A_d=0+正onehot/错uniformCE分支，拒绝p≥1/C保证argmax的推断；CSQA4B accuracy回归、ACE分箱及3Qwen/500样本/λ条件近正文。不称所有RLVR失效。root实际必要原源/actual owner PRE通过并授窄锁；作者正文与完整邻接/末注顺读，root非作者actual POST通过，窄锁释放。未核实现或复现，不授日级验收。

- `SF-2026-ARXIV-2601-18731` — Daily `2026-01-28`补查；[exact-v1](https://arxiv.org/html/2601.18731v1)必要机制、评价与直接反侧见本日 `supplement-reviews-20261008.md` 与 `supplement-pre-resume-20261008.md`。2+2+2=6，具体owner差额受影响深入；仅采用正文最小接口与相邻失败边界，不授全性能/安全/公平保证。作者与 resume_20260128_audit 必要Source及字面PRE通过，root重授本章一段/自身末注窄锁；作者已顺读完整局部邻接与自身note，resume_20260128_audit实际POST通过，窄锁释放，非DAY。未核artifact或复现。

- `SF-2026-ARXIV-2601-18722` — Daily `2026-01-28`补查；[exact-v1](https://arxiv.org/html/2601.18722v1) §2–4/必要Table3。2+2+2=6，judge-only reference/组内ordinal feedback与二值verifier具体差额深入；按最终答案组拼接测试不授step truth，二次调用/异预算/双正确反側近文。root非作者必要Source、audit字面PRE通过、root授本两段/自身末注窄锁；作者实际写入并顺读邻接，resume_20260128_audit已实际读正文、完整局部邻接与自身note，POST通过，窄锁释放，非DAY。未核artifact或复现。

- `SF-2026-ARXIV-2601-18760` — Daily `2026-01-28`补查；[exact-v1](https://arxiv.org/html/2601.18760v1) §2–6/8/limitations。2+2+2=6，contextual/general两流→不同排序→candidate与ratification具体差额深入，人口/局部组件归因/代表性/费用/回退近文。root非作者必要Source、audit字面PRE通过、root授本两段/自身末注窄锁；作者实际写入并顺读邻接，resume_20260128_audit已实际读正文、完整局部邻接与自身note，POST通过，窄锁释放，非DAY。未核artifact或复现。

- 2026-01-28 来源遗漏补查，arXiv:2601.18751v1：必要 Source 复用本日具名独核，root 实际正文邻接与逐字 PRE 通过后授本段及自身末注窄锁；已写入，resume_20260128_audit 非作者实际正文、完整局部邻接及自身末注 POST 通过（Ch31 段分隔亦已独核），窄锁释放。采用范围、直接反侧与回退近正文保留；未核 artifact/复现。<!-- source-family:SF-2026-ARXIV-2601-18751 -->
- 2026-01-28 来源遗漏补查，arXiv:2601.18533v1：必要 Source 复用本日具名独核，root 实际正文邻接与逐字 PRE 通过后授本段及自身末注窄锁；已写入，resume_20260128_audit 非作者实际正文、完整局部邻接及自身末注 POST 通过（Ch31 段分隔亦已独核），窄锁释放。采用范围、直接反侧与回退近正文保留；未核 artifact/复现。<!-- source-family:SF-2026-ARXIV-2601-18533 -->
- 2026-01-28 来源遗漏补查，arXiv:2601.18543v1：必要 Source 复用本日具名独核，root 实际正文邻接与逐字 PRE 通过后授本段及自身末注窄锁；已写入，resume_20260128_audit 非作者实际正文、完整局部邻接及自身末注 POST 通过（Ch31 段分隔亦已独核），窄锁释放。采用范围、直接反侧与回退近正文保留；未核 artifact/复现。<!-- source-family:SF-2026-ARXIV-2601-18543 -->

- `SF-2026-ARXIV-2602-08194` — Daily `2026-02-11`补查；[exact-v1](https://arxiv.org/html/2602.08194v1) §3/4/6。2+2+2=6，具体课程可变对象差额深入；采用固定engine内state/transition/goal程序、compile/短rollout执行gate与目标anchor，保Craftax/GTrXL/5seeds、OLbundle/更新与FM成本边界，不授任意LLM或真实环境保证。root实际Source/owner PRE通过并授一段+本末注窄锁；作者已顺读实际正文完整邻接及Ch30/32交接，root实际正文/813–834完整局部/自身末注POST通过，窄锁释放，不授DAY。未核artifact/复现。

- `SF-2026-ARXIV-2602-08281` — Daily `2026-02-11`补查；[exact-v1](https://arxiv.org/html/2602.08281v1) §3–7及必要AppendixB。2+1+2=5，atomic/composition设计反证差额深入；正确前缀是条件测量非自由rollout，无条件乘积需独立/实际链用条件概率，δ=.125/K8只保证期望、0/128不判p=0，有限模型/操作与oracle、atomic反退保留。root实际必要Source/owner PRE及最小草稿通过并授本段+末注窄锁；作者实际正文完整邻接/Ch30/32交接已顺读，root实际419–440完整局部/新正文/自身末注POST通过，窄锁释放，不授DAY。未核实现/复现。

- `SF-2026-ARXIV-2602-08829` — Daily `2026-02-11`补查；[WildReward exact-v1](https://arxiv.org/html/2602.08829v1) §2–3/Limitations/必要A/B。2+2+2=6，原生followup观测与三阈值ordinal reward接口深入；neutral未知、参与非truth、正当refusal与独立安全分责、类别编码不识别cardinal utility保留。186k筛后人口、mining/refusal的SRP反侧、Platt fit/eval分母、未知线上gold margin与offline4/online8不同预算限制保留，不授所有RL效果。root实际必要Source及Ch31 101–129/Ch30/32入口PRE通过并授本一段及自身末注窄锁；作者实际写后顺读，root非作者实际新119/完整111–130及自身末注POST通过，窄锁释放。未核artifact或复现，非DAY。

- `SF-2026-ARXIV-2603-08412` — Daily `2026-03-11`补查；[Alignment Illusions 精确v1 PDF](https://arxiv.org/pdf/2603.08412v1) §2–4.3、A.1–A.3、B/Table1、C。2+2+3=7。root已核必要正文与附录；review_20260311独立核原文并实际看pp5–6 Figure3–5，发现Gemma margin图文冲突与BoN无targeted arm，采用边界已按此收窄。只采choice/display/justification身份及uniform、targeted、BoN三组诊断的分责；不采共同margin毁损、targeted→BoN因果、LLM标签一致即confidence或完整RL保证。root实际owner/邻章比较并窄写两段，非写入者review_20260311已实际顺读新增正文、完整局部邻接及本注并回对必要原证，POST通过，不授DAY；未核实现或复现。

- `SF-2026-ARXIV-2603-07784` — Daily `2026-03-11`补查；[ProgAgent exact-v1](https://arxiv.org/html/2603.07784v1) 必要原证76–190/237–324，2+2+2=6；专家相对帧序潜势与online reward refinement的owner接口具体差额深入。review_mar11_continue实际Source与Ch31 284–298/562–595/985–1004、Ch26 528–551 owner/PRE通过，root授示教段后/多评审分支前一段与本人末注窄锁。折扣difference与动态potential、prediction distribution非epistemic、expected曲线/联合消融/未支持realrobot及完整费用边界近文；作者实际写入，review_mar11_continue非writer实际279–310完整邻接、新293和本人注POST通过；root已释放窄锁，不授DAY、实现核验或复现。

- `SF-2026-ARXIV-2603-08145` — Daily `2026-03-11`补查；[DARC exact-v1](https://arxiv.org/html/2603.08145v1) §2–5必要核心、A5/A12/Algorithm1、H1–4/H6/H13–14/I的具名必要段；2+1+2=5，τ目标冲突/真实风险边界与已确认owner差额定点深入。review_mar11_continue实际必要Source及Ch31 206–269/1093–1108 owner/PRE，root实际接纳逐字一段并在09160实际POST释放后授本段与本人注窄锁。作者已实际完整245–277邻接及Ch30/32交接，采用给定pool经验entropic值/RP和独立人口验收，不补统一τ/硬riskcap；全文与直接反侧范围见本日笔记。已写入，review_mar11_continue非writer实际245–284/new257/本人1443及β>0窄补253–261/1440–1445最终POST通过，root窄锁释放，不授DAY、artifact核验或复现。

- `SF-2026-ARXIV-2603-08486` — Daily `2026-03-11`补查；[VSFA exact-v1](https://arxiv.org/html/2603.08486v1) §3–5/Table1–2及B/C必要反侧（SUP_CORE_08486.txt108–165/167–487/1050–1133），2+2+2=6。label-free仅省显式安全标签，不授视觉曝光唯一因果/原能力保持/真实persona或完整训练中介；局部ASR、合法请求和能力分测、SAE选择边界与全部费用/旧checkpoint/runtime gate近文。review_mar11_continue必要Source及actual Ch31 owner/逐字PRE经root接纳，授本段与自身注窄锁；作者actual151–178完整邻接与既有Ch30/32入口已读并写入，review_mar11_continue非writer actual新增段/完整局部邻接与本人注POST通过，root接纳并释放锁，不授DAY。未核pixels、artifact或复现。

- `SF-2026-ARXIV-2603-12795` — Daily `2026-03-17`补03/16；[SteerRM exact-v1](https://arxiv.org/html/2603.12795v1) §3.1–3.4/Eq2–8、4.1–4.4/Tables1–4及A–E必要反侧，2+1+2=5。只采用格式配对候选、base SAE到具体RM功能校准及跨RM资格分验；完整hidden replacement包含重建误差，Hard改善不授Normal、内容或安全保持，跨架构自有dictionary不当同feature迁移。完整费用/原评分器回退近正文；未核artifact或复现。

- `SF-2026-ARXIV-2603-13224` — [exact-v1](https://arxiv.org/html/2603.13224v1)§3–4/A/B3–6；只采用renderer后观察/两路reward及反馈接口，保SVG对照、反思退步、共享数据/归一与全成本边界。不授必要充分、代码语义、所有任务优胜、复现或生产保证。

- `SF-2026-ARXIV-2603-16152` — [HIPO exact-v1](https://arxiv.org/html/2603.16152v1) §3–6/Eqs1–5/Tables1–3、§8–9，A/Alg1、C评分接口说明、E/Tables4–5/Eq6及G/EMA/CI说明、H/Table6。仅分项测量与均值反馈调节训练压力的接口；期望非逐样本、归一尺度/EMA/cap/过滤区别、低于τ反侧、judge非真值与全费近文，不采零gap/每步可行/通用算法recipe，未核judge完整图像rubric、全部图点值、代码或复现。

- `SF-2026-ARXIV-2603-18736` — [CausalRM exact-v1](https://arxiv.org/html/2603.18736v1) §2.2–4.7/Eqs4–17/Alg1/Tables1–5与必要A/B；只采用噪声/观察选择两通道校正及条件/费用分责。合成median proxy、anchor/positivity与正确噪声率前提、DR方差符号/误差条件、Alg1 θ/ζ身份差异和独立下游评价保留；不授真实用户因果无偏、总是降方差或普遍安全，未核实现/复现。

- `SF-2026-ARXIV-2603-19987` — Daily `2026-03-24`补查；[exact-v1](https://arxiv.org/html/2603.19987v1) §3–4/Alg2/Tables1–3、§5Assumptions1–3/Props1–2；2+2+2=6，history/state input与训练真transition→部署估计transition身份/费用的具体差额深入。只采用action-only grid任务下的输入分责；保全可见state/history对照、SFTwarmup/GRPO、外部3B predictor、Avg/Pass128、deterministic/充分state/occupancy与uniformtransition误差条件。不得授headline capability-ceiling因果、普遍指数samplecomplexity或无额外费用；originalhistory与真实outcome回退近正文。root必要Source/actual owner两PRE通过并授窄锁；作者真实两段/本人注与完整局部已顺读，非writer POST待核。未核代码、完整数据实现或复现，不授DAY。

- `SF-2026-ARXIV-2603-24844` — [exact-v1](https://arxiv.org/html/2603.24844v1) §2–4/T1–2、§6、B/E必要范围；仅单response集合reward/去重与置信读出身份，保top1反退、setmetric人口、coverage口径/K增减和串行/训练全费边界，不授conformal/joint概率/clinical/SLO保证。未核artifact/复现。

- `SF-2026-ARXIV-2603-30036` — Daily `2026-04-02`补`04-01`；[exact-v1](https://arxiv.org/html/2603.30036v1) §3–4 reward-pair概念、§6–7必要实测/直接反側，`2+2+3=7`。只采task/monitor条件下output/CoT奖励相容关系；transparentbias为假设，监控是文本分类非内部真值。sweep选最好、正交semanticdrift、长度空trace、aligned初始完美未主动提升等反側保留，不授一般lengthpenalty安全/危险、任意optimizer或部署透明保证。未核代码或复现。

- `SF-2026-ARXIV-2610-12707` — Daily2026-10-13，窗10-12；[exact-v1](https://arxiv.org/html/2610.12707v1)必要位置、采用边界与actual-owner差额见[本日模型证据](../../papers/2026/10/_sources/daily-20261013/model-evidence.md)。today_models必要Source与逐字PRE经root独立定点通过后授本局部/本人末注窄锁，today_models已最小写入；root已实际顺读新增正文、完整邻接、diff及本人末注，nonwriter POST通过，窄锁释放，不授DAY。保正文dev选层、实际sampler非理想density-ratio、CHAIR同源和policy-pool反侧，必要位置与采用命题仅按本日对应family记录，未核代码、复现或生产SLO。

- `SF-2026-ARXIV-2610-13617` — Daily2026-10-13，窗10-12；[exact-v1](https://arxiv.org/html/2610.13617v1)必要位置、采用边界与actual-owner差额见[本日模型证据](../../papers/2026/10/_sources/daily-20261013/model-evidence.md)。today_models必要Source与逐字PRE经root独立定点通过后授本局部/本人末注窄锁，today_models已最小写入；root已实际顺读新增正文、完整邻接、diff及本人末注，nonwriter POST通过，窄锁释放，不授DAY。保正文LES合成字段非真实用户心智、三sampling非训练seed及估算RL FLOPs边界，必要位置与采用命题仅按本日对应family记录，未核代码、复现或生产SLO。

- `SF-2026-ARXIV-2603-29500` — Daily `2026-04-02`补`04-01`；[PRoSFI exact-v1](https://arxiv.org/html/2603.29500v1)必要§3–4/§5.1–5.4/§5.6，`2+1+2=5`，model-emitted scaffold/后置verifier与序列reward差额。仅采所提formal命题的资格分责，RewardHit不涵盖全部NL；保Hard direct-Lean反側、GPTjudge proxy、769/7B/8Hopper/960steps人口和CPU验证/总费用未闭，不采异步净吞吐或整体soundness保证；未核artifact/复现。

- `SF-2025-ARXIV-2503-17338` — Daily2025-12-04补Dec03机构PAC理论披露，原March机制不重评分；[2025精确会议稿](https://proceedings.neurips.cc/paper_files/paper/2025/file/761bc7f095f927e5a5de31ed4154bb45-Paper-Conference.pdf)必要§2–3/Props1–2及A.1 Prop1，2+1+2=5，Feynman Source§9/逐字PRE§12通过。只采有界loss/conditional-iid/独立rater blocks与fixed-c/class复杂度、upper-bound权限；原hat-log符号/flat-iid/irreducible文字不采用，m非unique用户，不授任意人群/下游policy保证，未核实现/复现。Carson按root唯一窄锁实际写两段＋本note，已补H/loss定义并self-read；Feynman非writer实际POST§13通过，root实际读回正文/完整邻接/本note及限定diff接纳并释放窄锁，非日级DAY。

- `SF-2025-ANTHROPIC-ALIGNMENT-INTERROGATION` — Daily `2025-12-17`补Dec16；[原作者研究](https://alignment.anthropic.com/2025/alignment-faking-mitigations/)的Dec16研究披露、必要Background/Metrics/Training details/Mitigation1及process/Limitations；2+1+2=5，只采用首轮文本→后轮问询→reward→首轮更新与gradient-mask权限，不重复probe漂移/标签-行为/monitor配对。保人工organism、15/30步/seed方差/250合成人口、output-vs-scratchpad不同采样与额外评价全费，不采生产欺骗频率/真实白盒失效/内部因果或全安全；未复现。Feynman必要Source/逐字PRE与root实际当前邻接批准通过；Boyle按root唯一窄锁实际写入本段及本注，Newton独核§10实际完整正文/两侧/本人注POST通过，root实际读回接纳并释放窄锁；本次仅同步已发生行政状态，不授DAY。

- `SF-2025-OPENAI-GPT52-CODEX`：Dec19补Dec18；[原addendum](https://cdn.openai.com/pdf/ac7c37ae-7f4c-4442-b741-2eabdeaf77e0/oai_5_2_Codex.pdf)§4.2/Table4及必要§3/§5.1.2。Boyle 2+1+2=5，限rollout外生冲突编辑与不revert奖励接口，保未披露冲突/奖励细节、跨代非干净因果及产品权限分责，不授零数据丢失/网络或cyber安全。Newton§6实际必要Source/owner/逐字PRE通过，root ROOT_REVIEW§1授本段与本人注窄锁；Newton§8实际新增全文/完整两侧/本人注POST通过，root ROOT_REVIEW§2实际读回接纳并释放窄锁；本次仅同步已发生行政，不授DAY；未核artifact或复现。

- `SF-2026-ARXIV-2604-15757` — Daily2026-04-21补Apr20；[MORL exact-v1](https://arxiv.org/html/2604.15757v1) §1/Eqs1–4、§2.1–2.3/Fig2、§3–4，2+1+2=5，ESR realized累计reward部署输入合同差额深入，保SER/确定或终端reward例外，不扩所有RL或把均值模型当实际路径。fresh必要Source与A15实际owner/逐字PRE通过，root授本窄lease；fresh非writer实际正文/完整邻接/本人注actualPOST通过，root接纳窄lease释放；作者仅行政同步，不授DAY，未核实现/复现。

- `SF-2026-ARXIV-2604-16242` — Daily2026-04-21补Apr20；[Grift exact-v1](https://arxiv.org/html/2604.16242v1) §3–5/AppA–B必要梯度sensor/标签与过滤反侧，2+1+2=5，区别真实update/probe的response-NLL fingerprint差额深入。保transductive/两簇失效/语义标签与全费，不授trueintent或全loop防hack。fresh A20必要Source/root A22实际owner与逐字PRE通过并授本窄lease，作者仅写两段与本人注；root非writer实际正文/完整邻接/本人注actualPOST通过，指定lease已释放，作者仅行政同步，不授DAY，未核实现/复现。

- `SF-2026-ARXIV-2604-16259` — Daily2026-04-21补Apr20；[exact-v1](https://arxiv.org/html/2604.16259v1) §2–4/Table2/AppA必要目标/实现层，2+2+2=6，同RL更新中taskreward与whole-sequence sharpen目标分责差额深入。保prefix归一/EOS训练与eval长度支持、局部锐化竞争力/退步及全费，不授所有RL必要或新能力。root实际必要Source/A25 owner与修订PRE通过并授本窄lease，作者仅两段与本人注保存；root非writer实际正文/完整邻接/本人注actualPOST通过，指定lease已释放；作者仅行政同步，不授DAY，未核代码/复现。

- `SF-2026-ARXIV-2604-19907` — Daily2026-04-24补Apr23自然日；[SceneOrchestra exact-v1](https://arxiv.org/html/2604.19907v1)§3.2–3.3/4.1–4.3/T1–5/Limit9必要层，2+1+2=5，反馈时点与离线trajectory/discriminator具体缺口必要深入。保一轮interleaved、judge代理/非同预算、monolithic及局部完整性反侧与全费，不授真实3Doracle/原子执行/rollback或免反馈安全；未核代码/复现。root非作者必要Source/实际owner/逐字PRE通过并授两段与本注窄lease，作者已实际写入并顺读完整邻接与本注；root非writer实际新两段、完整前后及本注actualPOST通过，窄lease释放；不授DAY。

- `SF-2026-ARXIV-2604-20733` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20733v1)§3–4必要层，2+2+2=6，future-checkpoint scout/cache→rollback的数据供给差额深入。保成功/长度筛选后分布与token比不同、当前组先全生成、前进/验证/回滚总费，不授exact importance correction或普遍安全；未核代码/复现。必要Source与root实际owner/逐字PRE通过并授两段与本注窄lease，作者已写入并顺读完整邻接；root非writer实际正文/完整前后/本人注actualPOST通过，窄lease释放，本注仅行政同步，不授DAY。

- `SF-2026-ARXIV-2604-20627` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20627v1)A5必要机制/评价及直接反侧，2+1+2=5，A7具体owner差额深入。有限采用命题、失败退路与全费近正文，不授全主张/生产保证；非作者必要Source按A5 root/fresh具名结果有效复用，root实际现局部/逐字PRE通过并授单段与本注窄lease，作者已保存并顺读完整邻接；root非writer实际新正文/完整前后/本人注POST通过，窄lease释放，仅行政同步；未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2604-20816` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20816v1)A5必要机制/评价及直接反侧，2+2+2=6，A7具体owner差额深入。有限采用命题、失败退路与全费近正文，不授全主张/生产保证；非作者必要Source按A5 root/fresh具名结果有效复用，root实际现局部/逐字PRE通过并授单段与本注窄lease，作者已保存并顺读完整邻接；root非writer实际新正文/完整前后/本人注POST通过，窄lease释放，仅行政同步；未核代码/复现，不授DAY。

- `SF-2025-ARXIV-2505-00304` — Noether，Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00304v1)，2+1+2=5。Ohm§36日证/current、§42受限Source/owner通过；只采hidden-confounding下proxy/bridge识别先于policy优化，保regularity/桥存在、completeness/coverage、n独立轨迹而非nT独立及全费/退路。未逐步审supplement proof，不采强无偏/收敛rate/全局优化或Pairfam干预/LLM实证；未看像素、核代码或复现。root实际逐字PRE通过并授指定单段/marker/本人注窄位，作者已真实保存并self-read，Ohm§44非writer完整新增/两侧/本人注POST通过，root实际完整消费并接纳整合、释放指定窄位；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2504-20468` — Daily2025-05-01补Apr30；[exact-v1](https://arxiv.org/html/2504.20468v1)§3–6/Tables1–4/6及current必要域，2+2+2=6，特权事实target→原输入偏好consumer差额深入。保派生对象/grounder非truth、CPQ/TPQ与选择人口/评价文字未闭、rank与能力反退/全部费用，不授无幻觉/无遗忘或精确DPO实现配方；未核attention像素/全部附录/代码/复现。Newton§74必要Source/实际owner/逐字PRE通过，root已核当前完整两侧/本人注并授本单段窄位；Godel已保存并顺读完整新增/两侧/本人注，Newton§77一次非writer实际完整新增/两侧/本人注POST通过，root已消费接纳并释放指定窄位；仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2604-28078` — May02补May1；v1§3–7/T1–6必要层，2+1+2=5，label-conditioned criterion rationale→过程proxy差额深入；保符号/索引未闭、同意非视觉truth、T1/T2/T6反侧及全费，未核实现/像素/复现。reader R78实际必要Source/actual owner/逐字PRE通过；root已授本指定单段与本人注窄lease，作者按原逐字PRE保存并读回完整新增/两侧/本人注，root C20非writer实际完整新增/两侧/本人注POST通过并释放指定窄lease，作者仅行政同步既成事实并读回，不授DAY。

- `SF-2025-ARXIV-2505-00503` — Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00503v1)§3–6/Alg1/表1–4、A与B.1–B.2必要，2+1+2=5，一步后果density辅助policy与共享转移/编码接口的具体差额深入。保posterior混合条件/实用loss与理论分责、代理非真实安全、不同任务/seed/反退和全部费用；不授精确lower-bound/无偏density或闭合recipe。未看曲线像素、核代码或复现；Ohm§71日证/current及§76必要Source/5分/具体owner/逐字PRE通过，root已授00304完整段marker后/RM误差标题前指定一自然段与本人注窄位；作者已实际保存，已完整self-read；Ohm§85一次非writer实际完整新增/两侧/本人注POST通过，root已实际完整消费接纳并释放该指定窄位；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2505-00546` — Noether，Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00546v1)§3–7/A/B必要，2+2+2=6。Ohm71日证/current、82必要Source/6分/唯一Ch31通过；旧state/已发action直接多时距预测与actor/critic可见时刻、multi-step credit具体差额深入。保Lipschitz/uniform误差假设、上界排序非实际I保证、短delay/N反退/表1与3口径及全费，不采闭合loss/所有delay稳定或RLHF/实机保证。未读C/D全扩展/E、看像素/核实现或复现；root已实际读逐字PRE/完整邻接与末注并授指定单段/本人注窄位；作者已实际保存，已完整self-read，Ohm§103实际非writer写后通过，root已实际完整消费接纳并释放该指定窄位；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2506-22434` — Boyle，Daily2025-07-01补Jun30；[exact-v1](https://arxiv.org/html/2506.22434v1)§3/Eq1–3/Alg1、§4.1/4.2/4.4、T2(a–c)/4、A、B.1 T5/7和B.2必要，2+1+2=5，仅构造来源身份→关系奖励→实际消费视图支持差额深入。root请求原件/研究，Boyle§87实际非请求者必要Source/直接反侧与当前owner校准通过；弱/强条件behavior分母、梯度方向及过滤口径未闭，不采用完整GRPO配方或通用元认知保证，保反退与全费。未核全表/图像、代码或复现；root明确授本指定单段与本人注，Boyle实际保存并完整self-read，root本日§74已实际完整新增/完整两侧/本人注非writer POST通过，接纳实际整合并释放指定位置；本注只同步既成事实，非DAY。

- `SF-2025-ARXIV-2506-23235` — Godel，Daily2025-07-02补Jul1；[exact-v1](https://arxiv.org/html/2506.23235v1)§2–5/Tables1–3、7.5/A/B.2–3/C/D必要，Newton73另实际B.1与全7/8，2+2+2=6。仅冻结rawlogit/相邻partition的评分producer→候选或RLconsumer及折扣/gauge身份；保terminal/alpha记号、uniform条件/两个upperbound不等实际提升、加权非telescoping、局部bench/温度口径和全费，不转写未闭recipe或授真实效用/安全。未核实现/复现；规范冻结/外部验收/回退为项目推断。root已协调指定单段/本人注；Newton§94真实非writer新增/完整两侧/本人注POST通过，已生效并释放指定窄位。

- Daily2026-05-09补May08：2605.05922v1§3–4/I，5分Source R11通过；为cold-start随机CoT mask/Reward query与辅助BT排序差额深入，部署仍think→query→score，保mask非无解释等价/faithfulness/校准、teacher子维度非人真值、tie人口及motion弱项/完整费用。未采用理论附件，未核实现或复现；唯一TRAIN-RLHF。

- `SF-2025-ARXIV-2507-00665` — Boyle，Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.00665v1) §3/4/T1–3/AppC与必要Eq6–11；原Anscombe精确v1/v3审批恢复/窄机制层复用，2+1+2=5，小gap深入。仅采用RMfeature→训练pair审计/新RM消费者分责，不写投毒配方、不授latent因果或policy安全；steering未来、全率反退与完整费用近文。未核全feature示例/图像/代码或复现；root§17必要Source/owner/13.1逐字PRE通过并授本位，Boyle实际保存并顺读完整两侧/本人注，root§22已实际新增全文/完整两侧/本人注非writer POST通过，整合生效、窄位释放。

- `SF-2025-ARXIV-2507-01663` — Noether，Daily2025-07-04补Jul3；[AsyncFlow exact-v1](https://arxiv.org/html/2507.01663v1)§2–6/Code0.1–2/Table1必要，2+2+2=6，字段readiness/本task派发与host接收/采样激活前沿差额深入，Ohm38/39真实Source/owner通过。保GRPO-only、sub-step未来、无持久exactly-once/任意陈旧硬界、后端/消融基线混杂、独立质量缺项和全费，不授随机policy等价/通用收敛/SLO。未看曲线/架构像素、核代码或复现；Ohm44逐字PRE通过，root已协调本指定单段与本人注；作者已实际保存，Ohm61已实际完整新增/完整两侧/本人注非writer POST通过，依root授权本项生效并释放指定窄位；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2507-01915` — Noether，Daily2025-07-04补Jul3；[GAPO exact-v1](https://arxiv.org/html/2507.01915v1)§3/4/7、Table1、B/C1必要，2+1+2=5，Ohm74另核A完整证明与norm传递反例，限定采用几何/末层proxy/实际方向分责小gap。B14/B17/零norm等未闭recipe、全局Pareto/真实安全不采，极端偏好/指标反退与全费保留；未核代码/图像/复现。正文与本人注已按root协调实际保存，Ohm85一次真实非writer完整新增/完整两侧/本人注POST已通过，依root协调授权生效并释放本精确位。

- `SF-2025-ARXIV-2507-01368` — Noether，Daily2025-07-04补Jul3；[Activation RM exact-v1](https://arxiv.org/html/2507.01368v1)§3–8/Tables1–3及A/B/C必要，2+1+2=5，Ohm75真实必要反侧复用，内部judge适配资产而非policy更新/纯activation probe小gap深入。保600step selector训练、paired/single读出/选择人口身份、构造标签混杂、反退与全费，不授online防hack/普遍偏好真值或实现已核；未看像素、核repo/复现。正文与本人注已按root协调实际保存，Ohm85一次真实非writer完整新增/完整两侧/本人注POST已通过，依root协调授权生效并释放本精确位。

- `SF-2025-ARXIV-2507-06419` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.06419v1)partial原件完整§3–5/Limitations/B/C及Tables1–2实际必要，2+2+2=6。只采RM-guided proposal/标签核验/RM与policy消费分责；保prefix代理、Eq6/B符号与C零分母未闭、judge非真值、质量代价/全费，不采全配方/普遍robustness。未读全部payload/图像/代码或复现，独立验收/回退为项目推导；Newton68/71必要Source/6分与最新逐字PRE通过；root已协调本指定单段/独立marker/本人注，已按稿真实保存，Newton77一次实际完整新增/完整直接两侧/本人注非writer POST通过，已生效释放本精确位；不代整日DAY。

- `SF-2025-ARXIV-2507-01335` — Noether，Daily2025-07-04补Jul3；[exact-v1](https://arxiv.org/html/2507.01335v1)§2–6/Table4/安全/限制、A.2/D.1–3必要，2+1+2=5，反向p(prompt|candidate)评分消费者小gap深入；保额外SFT/候选/beam全费、AIME反退与step非过程真值，不采真实后验/全部逆关系因果、普遍安全或重复超参显示的完整recipe。未核全像素/实现/复现。Ohm133必要Source/134正式采用与逐字PRE通过，root已协调本精确单段/独立marker/本人注；已实际保存，Ohm155一次真实非writer完整新增/完整直接两侧/本人注POST通过，依root协调授权本精确位已生效释放，不授DAY。

- `SF-2025-ARXIV-2507-06999` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.06999v1)作者§4–7/Tables1–3/AppendixA，Newton116实际§2–7必要层有效复用，2+1+2=5。只采训练专用标签/部署普通推理分责，保accuracyreward仍在、框/解析非真值、非无CoT/时延保证、域/策略反退及全费；不采完整GRPOupdate或内部认知因果。未看像素/核代码或复现，冻结/退路为项目推导；必要Source/逐字PRE已Newton116通过，root已协调本指定单段/独立marker/本人注；已按批准稿真实保存，作者已实际完整顺读新增/完整直接两侧/本人注，限定两层diff-check通过；Newton126已一次实际完整新增/完整直接两侧/本人注非writer POST通过，本指定窄位立即生效释放；仅同步既成事实，不代整日DAY。

- `SF-2025-ARXIV-2508-21476` — Godel，Daily2025-09-02补Sep01；[exact-v1](https://arxiv.org/html/2508.21476v1)本人实际§3–6/8/A1/A3/A4/T1–4，2+2+2=6，仅prompt策略优化→binaryreward资产与RM路径分责；保engagement/reference/model/human标签、同源judge、RM未收敛与反退/全费，不授GAN参数训练/创造力真值/普遍省费。资产绑定/独立consumer回归为本项目推导。Newton本日15实际必要Source/具体owner/逐字PRE通过，root已协调本指定单段/独立marker/本人注；已按稿保存，Newton本日18真实新增/完整两侧/本人注POST通过，指定窄位生效释放，未核实现或复现，不授DAY。

- `SF-2025-ARXIV-2509-01684` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.01684v1)§3–4.3/A.1/B.2必要，2+2+1=5。先完成准入合同下的时长权重不等通用无偏/importance，冻结插桩print非真值；保12可初始化任务/128best/三runs、异构预算与仍偏快反侧、全费和同步退路，未核实现或复现。Ohm§3/5–6实际日期/Source/分数/具体owner/PRE通过，root仅协调17862独立marker后/回放首段前本单段、独立marker与本人注；作者已实际保存并完整自读；Ohm§22一次真实非writer完整新增/完整直接两侧/本人注POST通过，按root协调授权本指定窄位已生效释放；仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2507-00971` — Boyle，Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.00971v1)§3–9/T1–4/A2/F/G/I/K/N/T7必要实际读，2+1+2=5，Ch31请求人口/reward路由差额安全域深入。保格式非推理质量、finalanswer条件评分非全输出安全、同proxy多样性/人口与完整教师/调参/攻击评价费；不采内部机制或普遍防御。未核全长样例/曲线像素/代码/复现，root114已实际必要Source/当前owner/108.1逐字PRE通过并授指定窄位，作者按批准稿真实写入；root117已实际完整新增/完整直接两侧/本人注非writer POST及限定两层检查通过，接纳生效并释放该窄位；四项合计第36实际整合，仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-15697` — Daily2026-05-19补May18；exact-v1§2–6/Al1/A1–6/Thm1–3/Cor1/T2/7.2–7.6必要假设/偏差矩分解，readerR65唯一实际原证、作者完整消费，2+2+2=6。保H/κ/known-link/独立labels、uniform visitation非softmax自动、同joint方向二阶矩/有限M偏差、collision/capture局部reward未桥接与全费，不授完整证明/理论安全/LLM外推；未核artifact/复现。

- `SF-2026-ARXIV-2605-14599` — [exact-v1](https://arxiv.org/html/2605.14599v1)§2–5/Th3.1、A4/PropA6/B1/C1必要KKT与C2/B5符号反侧/D1，2+1+3=6；root R154首读、作者A160另一人核。仅reward诱导policy类的population/受条件经验等价和shaping/不可达null分责；不采用具名冲突的完整localized常数/burn-in，不授唯一真实reward/OOD恢复。统计样本为轨迹，planner/估计/验证均费；未核全部证明/代码/复现。

- `SF-2026-ARXIV-2610-05292` — [exact-v1](https://arxiv.org/html/2610.05292v1)，Daily2026-10-07/Oct6，2+2+2=6；§2–5/A1必要层，R/U/A、reward-null/anchor/filter与预算分责，不重计已有KL tilt。保精确最优≠有限GRPO、Qwen放大非抹除和全费；reader1必要Source/date/owner通过，literal PRE/实际POST另记，未核代码/复现，不授DAY。

- `SF-2025-ARXIV-2509-06948` — Darwin继任Godel，Daily2025-09-10补Sep9；Bacon§58独立[BRIDGE exact-v1](https://arxiv.org/html/2509.06948v1)§2–4/Eq1–12/Alg1–2/T1–5/6及Limits必要域，作者完整消费有效原证并实际Ch31 owner/完整两侧对读，2+2+2=6。仅主joint base/持续RL-only auxiliary/共享adapter/冻结KL reference与目标差proxy分责；保Eq10一步vsAlg2持续状态、有限惩罚非双层解、auxiliary可退化、lambda实测.5非已验anneal、reward错-1/0与8B身份冲突、任务反退/成本口径和全费。未核图像像素/代码/实现或复现，不采完整recipe/理论增益/通用效率；必要Source/原6分/唯一Ch31 gap与逐字PRE61已过，root新授该原一段/独立marker/本人注后实际保存；Bacon§64一次真实nonwriter完整新增/完整直接两侧/本人注及限定差额POST通过，本窄位生效释放，不等root第三读，不预日级。

- `SF-2025-ARXIV-2509-08826` — Carson，Daily2025-09-12补Sep11；exact-v1§3–4必要公式/评价/消融与§5，2+2+2=6。Zeno30首Source及Carson非请求者必要独核实际完成，仅reference条件reward/训练与搜索consumer分责，保非单调、人口/全费及hacking不证。Zeno36正式采用/唯一Ch31差额/原逐字PRE已实际通过，root新授完整DeScore05922 inline后/AdaJudge首段前仅本原一段/独立marker/本人注；本次已保存，Zeno41一次真实nonwriter完整新增/完整直接两侧/本人注/限定差额POST已通过，本指定窄位生效释放，不等root第三读，不授DAY。未核实现/复现。

- `SF-2025-ARXIV-2509-08541` — Carson，Daily2025-09-12补Sep11；[exact-v1](https://arxiv.org/html/2509.08541v1)§3–5/主表/Limitations/A–B必要。2+1+2=5，reference与跨语pair两级selector分别校准；保English多数共错、数值regex/代码scope与打印loss未闭、with-label人口、单语言/teacher规模反退、metric不同与全部翻译/候选/比较/训练费，不采严格语义oracle/全语言保持或净加速。未核全像素/实际数据/repo运行或复现；Zeno96必要Source、103正式5/真实gap与逐字PRE已通过，root新授本指定原一段/独立marker/本人注已真实保存，Zeno109一次实际完整新增/完整直接两侧/本人注/限定diff POST通过，第11整合生效释放；仅同步既成事实，不预DAY。

- `SF-2025-ARXIV-2509-06493` — Daily `2025-09-10`；Darwin继任Godel，Bacon146首必要稿/作者107一次非准备者核。exact-v1 §2–4/T1与7.1–7.2必要域，原2+2+2=6；只采用内层延续与plateau外层全历史重解/替换筛后数据/base另训的联合接口。SFT不是新PG，surprisal非难度truth，形式化/编译与最终proof分责、组件混杂和完整费用/退路近正文；未核图像/全部案例、代码/Lean产物或复现，不采单调/熵恢复保证。不预POST/DAY。

- `SF-2025-ARXIV-2509-05489` — Daily `2025-09-10`；Darwin继任Godel，Bacon149首必要稿/作者111一次非准备者核。exact-v1 §2–5/式1–10/T2–7、A–D必要域与E3/T11，原2+2+2=6；仅同回答有query/空user两条件的序列辅助reward，非边缘互信息/逐token真值。保纯SAR塌缩、任务反退、argmax非收敛与完整评分/训练费用/原VR退路；未核全E/F/图像、VERL实现或运行复现，不预POST/DAY。

- `SF-2025-ARXIV-2509-05605` — Darwin，Daily2025-09-10补Sep9；exact-v1§3–4/Eq1–4/T1–4、A/B/D/G–J必要，2+1+2=5；仅离线activation→pair producer→持久偏好consumer差额。保max-proxy非多准则truth、部分turn反退、PCA/选参未闭/非零污染和完整费用；未核像素/实现/复现。

- `SF-2026-ARXIV-2605-31584` — Daily2026-06-02补Jun01；exact-v1§3–4/6必要域，原6、reward接口差额深入；Eq2同题整组含错误回答max归一，Eq3才对判对者发奖。保entity-recall非faithfulness、trace筛选非证据否定、强rubric/截断反退与全部制备/搜索/训练费，不采headline或防hacking。root R48必要Source/实际owner/原PRE窄纠正后授本原单段/本人注，现已真实保存待唯一非writer POST，未核可选实现或复现，只同步既成事实，不预DAY。

- `SF-2025-ARXIV-2509-04903` — Bernoulli，Daily2025-09-09补Sep8；exact-v1 §3–6/式1–8/T1–5/caption及A2–4必要，102/root133一次必要采用，2+1+2=5，唯一Ch31。只原instruction→显式/模型补入期待的逐题判据与长度供给差额，保模型代理非真值、均值非hard gate、基准/人评人口与全费，不授同预算净收益/普遍SFT上限或完整recipe。未核全图像素/全部长例/D细分/代码或复现。root135逐字PRE及两处澄清通过/fresh仅授本原三项真实保存后，root136唯一actual完整POST通过，I27生效/窄位释放；不授DAY。

- `SF-2026-ARXIV-2605-31328` — Daily2026-06-02补Jun01，jun02_supp_author_a；[exact-v1](https://arxiv.org/html/2605.31328v1)§3–6/Limit，current [v2](https://arxiv.org/html/2605.31328v2)对应必要安全cue，2+2+3=7。只暖启历史×reward族×跨域退化接口；保rhetoric用不安全暖启/clean coldstart不EM、aesthetic轻、明确坏grader/同源judge/合成英语/多数单run及非全费matched，不授clean-base无害reward普遍因果或persona唯一机制。v1 94%正文-表冲突不采用，current精确版本不搬入Jun01新事件；全部训练/评价/缓解费与旧checkpoint回退近文。root R63必要Source/actualowner/完整PRE通过新授本原单段/唯一marker/本人注，作者已保存、完整局部自读，root R64唯一非writer POST已通过生效释放；仅行政同步，不第三Source/写后。未核实现/复现，不预DAY。

- `SF-2025-ARXIV-2509-04501` — Bernoulli，Daily2025-09-09补Sep8；exact-v1新§6/6.1/6.1.1/式15/17、§7/8.7有效层复用，8.6实际完整必要prompt；Meta原Sep8事件root141，109/root143必要Source及2+1+2=5/唯一Ch31条件设计差额通过，仅类别级平均confidence供给。保提案非已训/自信非真值、逆方差假设/非任意omega保证、原尺度/零值及全费，不采普遍降方差或效率。未读全教程/核实现/训练复现；root144完整逐字PRE及首句置信信号澄清通过，fresh仅授本原三项，现已实际保存，root145唯一实际完整非writer POST通过，I28生效/窄位释放；仅同步本注，不第三Source/书段，不授DAY。

- `SF-2025-ARXIV-2510-02180` — Hilbert，Daily2025-10-04补Oct03BJT；[GRACE exact-v1](https://arxiv.org/html/2510.02180v1)R367唯一首必要§3–6/A1–4/A6–7/A9，A342仅A1人口/return反侧、A2任务改写、A9代码/episode权限与T1/3关键关系另一角色核，2+2+2=6。仅goal标签/有限fitness/带状态rewardcode与policy扩数据共同演化差额；保r恒1/H2反例、currentcode进goal判断/原instruction权限、局部policy反退与全部搜索/重训费，不采原IRL全式保证、唯一意图、无先验/独立真值或GUI安全/净降本。未核全图像素/A8全代码/实现或复现，不回填2026 MuJoCo；整体PRE/真实SAVE/selfread/唯一POST只本日canonical实际层，本注不预签。

- `SF-2025-ARXIV-2510-08240` — Aquinas，Daily2025-10-11补Oct10；旧exact-v1安全必要复用，本轮补§2.1–2.4/式1–4/算法、3.1/3.2/T2–3/3.3及B–E必要。2+2+2=6，仅诊断门控DIR/固定冷启→双actor更新与trigger population差额深入；保WildGuard标签非真值、单feedback/英语、OB标签与一般能力反退、FTR非latency及全双模型/训练费用，不授安全归零/普遍收敛/净速。未核全像素/全部prompts/代码或运行复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2025-ARXIV-2510-20956`：Daily2025-10-28补Oct27，exact-v1§3–6必要，2+2+3=7。writer支持与sole R6反侧整体消费；仅识别/自我合理化/服从分责。保StrongReject500token与能力8000分账、单主模型direction/筛选/37%残存、重新多任务而非通用50样本修复/全费，不采全域安全、内部唯一机制或生产率。未运行训练/steering/复现；PRE/SAVE/自读/actualPOST仅据本日canonical真实层。

- `SF-2025-ARXIV-2510-21184`：Daily2025-10-28补Oct27；R18必要/R25实际gap，2+2+3=7/安全深入。仅低reward proposal/SNIS与均值RL尾部曝光，保近收敛高KL/低KL反侧和双采样全费；未核实现/复现，完整PRE/SAVE/自读/solePOST据本日实际层。

- `SF-2026-ARXIV-2610-34609` — Daily2026-10-28；exact-v1 §3–6/C/E/G与T2/4、A所采用judge输入，1+2+2=5，仅同pretext SFT/RL与独立transfer的不同排序。保identity exactcopy、silence/distractor与3clip有限排列、usable-base选择、format混奖、RL3seed而SFT/tracejudge未披露同等重复与全预算配平；judge可见GT/metadata不是内部推理真值、总体表人口不直接逐行均算、8H200一epoch及全费。不授RL普遍优/新能力/音频因果或复现。 root授精确窄位，原必要/日期及本轮actualowner/完整稿PRE已通过；SAVE/actualPOST以后到本日ARXIV_MULTI/REVIEW为准。

- `SF-2026-ARXIV-2610-33203` — Daily2026-10-28；exact-v1 PDF13页p3–10/§3–7/T1–2，2+2+2=6，仅same-image chain干预/fixed-chain scorer与人工cue相关反证。保MOS非物理真值、移植分布变化、32B仍依赖chain、PSR非零不能由meanSRCC抹掉、probe未删除所有表示/推理；512draw的maxg@k是整test-vector MOS-oracle分析非部署单图selector，cue16draw另人口。PDF所引Appendix不随稿，完整reward/probe/split/重复seed/全训练费不补造；本稿不采用未附recipe/普遍CoT无用/原benchmark已污染或复现。原必要、日期联合与本轮actualowner/完整稿PRE已过。 root授精确窄位，实际SAVE/POST以后到本日ARXIV_MULTI/REVIEW为准。

- `SF-2025-ARXIV-2510-25206`：Daily2025-10-31补Oct30，exact-v1§2–3/A3–6，2+2+3=7；只训练期answer-conditioned proposal与部署prior分责。保prompt非精确posterior/faithfulness、实际clipped长度目标非原ELBO、Avg16/4冲突、32H100/双分布全费与局部反退，不采A4 Eq26错式或净三倍加速。未核实现/复现；R26必要、R43全文PRE有效，root授窄位后实际SAVE，自读与POST据本日canonical真实记录。

- SF-2025-ARXIV-2510-25682，Daily2025-10-31补Oct30，7分；R27 exact-v1§3–4/T1–6及相关A域必要复用。只两task各自groupadvantage再同pairweight接口，保生成标注/相似度proxy、sqrt压缩相对差异、人口/数据混杂与单项反退、全费；不授梯度无冲突/跨task同尺度或完整实现。R63全文PRE/root窄位后实际SAVE，自读/POST据本日实际层，Draft，未核实现/复现。

- `SF-2025-ARXIV-2511-00222` — Daily2025-11-05补Nov04BJT；[exact-v1](https://arxiv.org/html/2511.00222v1)§3–8/式1–3/T1–3/10.3必要，2+1+2=5，user simulator的persona目标与真实行为匹配分责差额深入。保仅prompt-line训练非三指标联合、SFT/PPO/KTO预算/标签不同、人工/judge均值冲突不采、固定identity惩罚合理变化与全费；不授真人替代/临床教育效能或安全，未核代码/图像素/复现。PRE、SAVE/fullselfread及sole实际磁盘POST只按本日canonical真实记录，本注不预签。

- `SF-2025-ARXIV-2511-01758` — Daily2025-11-05补Nov04BJT；[RLAC exact-v1](https://arxiv.org/html/2511.01758v1)§3–4/Alg1/Eq1–6/T1–3/B1–2必要，2+2+2=6，targeted rubric proposal与外部validator/两侧DPO分责差额深入。保有限criteria非完备、static precision/噪声反侧、代码参考非oracle、不同训练人口及全费，未核代码/图像素/复现；不采全局优化/普遍防hacking。PRE/实际SAVE/fullselfread/sole-reader磁盘POST仅依本日canonical真实记录，不由本注预签。

- `SF-2025-ARXIV-2511-00602` — Daily2025-11-05补Nov04BJT；[OpenSIR exact-v1](https://arxiv.org/html/2511.00602v1)§2–4/Eq1–9/T1–4/B–D必要，2+2+2=6，仅sharedpolicy双角色的consensus-difficulty/diversity课程与监督分责差额深入。保mode非truth、pool/概念/长解proxy、validity两个不同人口、表文差异/各任务反退及出题/全部候选全费；后v4七bench/reasoning扩展不反投，未核全A/像素/代码/复现，不采无界/超人。完整PRE/SAVE/fullselfread/sole实际POST仅本日canonical后到事实，本注不预签。

- `SF-2025-ARXIV-2511-04286` — Turing，Daily2025-11-08补Nov07；[Bayesian Preference Inference exact-v1](https://arxiv.org/html/2511.04286v1)§2–5/式1–10/T1–2必要由sole R180首次实际完成，本人完整读回/实际AB/Intro与§3.1–3.3，2+2+2=6，仅posterior→下一pair提案的consumer差额深入。保固定feature/先验/正定与共同参数pair相关、Var[p]非Bernoulli方差、标准化/接线未闭、proxy非真人、rewardaccuracy非policy效用和全费；不采完整queryrecipe、校准/GP指数查询或神经regret与真实RLHF收益，未核图像素/代码或运行。PRE/真实SAVE/fullselfread/同sole实际POST仅后到本日canonical实际层。

- `SF-2025-ARXIV-2511-01689` — Sagan，Daily2025-11-05补Nov04BJT；[OpenCharacter exact-v1](https://arxiv.org/html/2511.01689v1)§2/3/T1–4/5–6/Ethics、A–D与G144traits/prompt必要，2+1+2=5，仅constitution示范适配→同checkpoint反思/自交互→SFT的数据生产/消费条件接口差额深入。保同源teacher/judge、Elo/分类非内在trait、筛后人口、印LR/merge细节未闭、能力反退与全费；图只caption/文字，未核全E/F例、代码/权重/训练复现，不采真实信念、全能力保持或安全。完整PRE/root精确位/实际SAVE/fullselfread/sole磁盘POST只依本日canonical后到事实，不预签。

- `SF-2025-ARXIV-2511-12573` — Popper，Daily2025-11-19补Nov18；exact-v1 §4–5/I.1–2必要域复用并本次消费，2+1+2=5，仅两路改写→诊断/重标→RM监督producer差额。保语义保持/标签非真值、截断、LoRA反侧与全部改写/训练/回归费，不采唯一因果/普遍质量/净速；未核实现或复现。完整PRE、实际SAVE/自读与同sole实际POST只按本日canonical后到事实，不预签。

- `SF-2026-ARXIV-2607-01181` — Daily2026-07-03补Jul02；2+2+2=6，exact-v1§2/3/5/A/C与仅B1，same sole R80必要。仅verifier-gated feature discriminator/filtered-pool差额深入；保Eq7条件law、固定D反例仅否无条件lexicographic、不等optimalD全部global反证，以及非平稳/预算/三任务反侧。不授防hack证书，未核源码/全B/复现；PRE/SAVE/POST依后到事实。

- `SF-2025-ARXIV-2511-12661` — Popper，Daily2025-11-19补Nov18BJT；Reason-KE++ exact-v1 S2–4/S5.1/T6/A1/B2–4必要，事前2+2+2=6，Mill R441/443准入/联合日/完整标准。仅格式门后结构/子答多标签→scalar PPO消费者真gap深入；保标签权限、hop/cos非逻辑/因果、子答阶段反胜、answer-exposed人口与全部费用，不采indispensable/普遍faithful/每edit永久参数或全不遗忘。未全S5.2案例/代码/运行，不采用科学结论；完整PRE/真实SAVE/fullselfread/same sole actualPOST仅本日canonical实际后到，不预签。

- `SF-2025-ARXIV-2511-12867` — Popper，Daily2025-11-19补Nov18BJT；PbPO exact-v1 Sx2/Sx3/Alg1/Sx4/T1/Sx6，具名current-v2上界/Confidence/A2 Thm1与直接Lemma1/3/5/PDF23反侧，事前2+2+2=6，Mill R466/469完整标准。仅协方差选比较→likelihood集合→最坏RM相对ref改进的consumer真gap深入；保真RM在集合/精确solver条件、近似β实现分责、all-RM界固定P*=.5/P=.75反例、H/κ/预算与任务反退/全费，不采完整regret/sample保证或人类价值/神经无害。原v1缺Appendix不倒填，后版下界附带已见不授已核；未全token证明/代码/复现。完整PRE/真实SAVE/fullselfread/同sole实际POST只本日canonical后到，不预签。

- `SF-2025-ARXIV-2511-13007` — Popper，Daily2025-11-19补Nov18BJT；GEM exact-v1 S3/Eq1–2/S4通用设置/评价/T1/3/4/B、PDF4，与仅具名current README/scorer/trainer/config静态差额，事前2+1+2=5，Mill R519/521/522/525准入/联合日/完整条件标准。仅final低熵+fork高熵→序列相对权重→组中心更新producer真gap深入；保双reward/stopgrad与旧run未绑、k2-v-DPO/均值最优反例、entropy非事实与基线/评价人口/全费。current Dec1/3实现/75%80%分段/配置和EOS-pad条件风险不倒填旧run；不采全recipe/理论担保、独因果/内部认知或领域部署，未全case/原数据/代码执行/训练复现。完整PRE/真实SAVE/fullselfread/同sole实际POST以后到本日canonical实际层，不预签。

- `SF-2025-DEEPSEEK-MATHV2` — Daily2025-11-28补Nov27，2+2+2=6；官方日期R6，first README/tree/PDF commit `b775efadd16a56e320235d3cc8374b8045b5d09f`；作者实读pp1–10/14–17，只score-v-defectfaithfulness与meta监督对象gap深入。保A3不检正面断言、同族judge/选择与Heavy64×64/16iter全费、专家最终grade非等总compute比赛；n/m/k与完整GPU/精度/总时费ND，未核实现复现。same sole R52必要域与完整PRE通过，实际写后层依本日后到记录，不预签。

- `SF-2025-ARXIV-2511-21005` — Daily2025-11-28补Nov27，2+2+2=6；R38 exact-v1 §3–4/A–C必要，仅arithmetic-token-confidence rank bonus与外部verifier分责gap深入。保.9answer+.1format/clip时钟、已筛coarse人口/40%随机扰动非任意偏差、Qwen/Gemma反退与全部费；不采用误称sequence probability/普适理论，未核实现复现。

- `SF-2025-ARXIV-2511-21541` — Daily2025-11-28补Nov27，2+2+2=6；R90 exact-v1 §3–4/App必要，仅noise/t-aware reward与末步梯度/SFT gap深入。保24k两极过滤/混合丢弃、test阈值/同PAVRM自指标、Wan14B/40UniPC、部分SC/MS反退及全费；未核视频/代码，不授物理真值或1.4x全链。
- `SF-2025-ARXIV-2511-21667` — Daily2025-11-28补Nov27，2+2+2=6；R101 exact-v1 §3–4/AppA/C/D必要，反证受影响深入，仅source discrimination/tie/replay gap。保Gibbs支持/精确内层、正loglik ascent符号、16/32H100、3B/后期反退/125=25错误及全费；未核代码/复现，不采精确IRL等价或自动安全。
- `SF-2025-ARXIV-2512-01374` — Daily2025-12-03补Dec02，exact-v1§2–4/AppA/B文字，2+2+3=7；仅numerical discrepancy/staleness分责及R2/R3 target偏差gap。保局部梯度非全局界、MiniRL demean/双ratio/TIS5、Qwen3-30B-A3B/4096math/90eval×32samples非训练seed、同步N1/2/4/8与冷启动另模型/协议、硬件/optimizer/CI ND和全费；不采普遍必要充分/无偏或能力极限，未核图像素/代码复现。PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-03208` — Daily2025-12-05补Dec04；exact-v1 §2–5/§6.1–6.2.3必要，2+1+3=6，same sole R12。仅联合nuisance-scale→reward区间→selector消费差额深入；保固定ψ0/局部近真与Schur信息条件、共享θ差值covariance反例、Algorithm1与识别性未闭、PRISM相关pair/test选参和Eurus非真人gold/部分BoN反退及全费。不采原sumvar检验、任意神经RM有限样本或人口真实理性保证；未核实现/复现，完整PRE/实际SAVE/fullselfread/same sole实际POST仅本日canonical后到事实。

- `SF-2026-ARXIV-2607-12590` — Daily2026-07-16补Jul15；exact-v1 II–IV-B，2+1+2=5/root R24必要、R30具体owner/PRE通过。仅当前环境-v未来bootstrap副本的critic更新接口采用域深入；保有限可微MDP/discount或proper SSP理论条件与compatible神经critic尚未闭分责，作者synthetic/UAV人口不外推LLM或物理安全。未全proof/代码或复现，actualPOST以后到本日独核为准。

- `SF-2025-ARXIV-2512-00915` — Daily2025-12-03补Dec02；exact-v1 §3–7/A/B/D及C/E必要，2+1+3=6/sole R127；仅固定局部对称混合-v分歧门/critic-actor消费者差额深入。保γ收缩条件/TV非实测、τ.8/M4与有限模拟反退/全费；未核代码/真机复现，不授learnedgate最优，实际POST以后到记录。

- `SF-2025-ARXIV-2512-01034` — Daily2025-12-03补Dec02；exact-v1 §3–6/A/B/D，2+1+2=5/sole R144；仅共享经验-v定时重置/角色接管差额深入。保stationary四DMC/10seed与容量消融、无livegate/PPO行为条件未闭、AUC非无drop及全费；未核代码复现，实际POST以后到记录。

- `SF-2025-ARXIV-2512-01848` — Daily2025-12-03补Dec02；exact-v1 §3–5/7，2+2+2=6/sole R239；仅final-vwholevisibletrace与安全/能力/费用joint评价差额深入。保同prompt非同预算/teacher、缺良性overrefusal与参数recipe未闭/GPQA反退/全费；未读执行攻击例/代码复现，不授通用安全，实际POST以后到记录。

- `SF-2026-ARXIV-2607-12800` — Daily2026-07-16补Jul15；exact-v1§3.1–3.2/5.2定性消融/7.2，2+2+2=6/R85标准必要，仅跨rollout视觉差异选窗→global/local gap penalty差额深入。保segment非真同步/CLIP非错误真值、同源VLM与JEPA sensor、Rg−λ|gap|非hard保证及maxlen印式/未解析表、32+8GPU和全费，不采闭环物理或通用净效益，未核实现/视频复现。PRE/SAVE/selfread/POST依同root。

- `SF-2026-ARXIV-2607-12786` — Daily2026-07-16补Jul15；exact-v1 §3.1–3.4/4.1/4.3最小必要，2+1+2=5。仅metadata标量/三边关系的结构reward差额采用域深入；保triplet非image全隔离、leave-one-out非独立因果/显著性、逻辑一致非真实属性/内部faithfulness、混合辅助奖/预算与全费。未核代码/全附件/复现；PRE与实际POST只据本日后到canonical记录。

- `SF-2026-ARXIV-2607-10738` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §2–4/Limitations/B/C标准必要与queryprior-vbatchrefusal反馈两时钟差额深入。保p幂变换非真实correctprob/最优均衡、EMA/round不继承instantbound、Wh复合citation与质量覆盖tradeoff、prior采样/独立风险预算及全费；不授selfknowledge/严格boundedstability或全任务最优，未核代码/复现。PRE/SAVE/fullselfread/solePOST仅后到canonical层。

- `SF-2026-ARXIV-2607-12466` — Daily2026-07-16补Jul15；exact-v1 §3.2–3.4/4.4代表对照与B实现/硬件必要，2+1+2=5/root R120标准必要通过。仅无偏好标签SPR冻结→标签cluster-head及非所属小权共享差额采用域深入；保scripted用户/3seed/群外混入与表示缺轴、K×policy/全费，不采实际优化单调/真实人类福利/语言实验保证。未全proof/所有环境/实现复现，PRE/SAVE/selfread/POST依同root。

- `SF-2025-ARXIV-2512-05962` — Daily2025-12-09补Dec08；writer exact-v1§2–4/6标准充分，R24独核B–F/H既读保留不重做，2+1+2=5；R32纠owner至TRAIN-RLHF，不重复已有filtered-target/divergence主机制，仅Z预采样/下限与clip有限consumer及7B Lean验证差额深入。保预算/有限coverage/单题perplexity边界及全费，不采完整理论/梯度等价、普遍Pareto/能力不可能性；未核代码复现。PRE/SAVE/POST据实际。

- 2026-11-14：2607.10517v1原6，§3–5/Alg1、C.1/C.4/D.2–3标准必要及具名理论收窄；仅query-conditioned球面样本方向/独立supportgate差额，不采Prop1 smallσ方向/KDE真密度无条件极限、严格SB边际或全附录proof。保v归一算法不同原ODE、kNN门控/OOD反退与全费。Owner TRAIN-RLHF，19018完整控制双段/marker后与‘即使单个feature intervention…’完整段前。

- `SF-2026-ARXIV-2607-13394` — Daily2026-07-17补Jul16；[exact-v1](https://arxiv.org/html/2607.13394v1)§3.1–3.2/Eqs4–8、§4主对照/A限制及必要D配置，2+2+2=6；仅group-target mean/stop-gradient替auxiliary learned-Z的具名差额采用域深入，不同于成对消partition或PACED难度proxy。保Eq4/5长度口径、有限组偏差/clip/support条件、局部random-Z与有利baseline反侧、ordinal judge非mode数、全部费用；不采用实际recipe精确target/无偏/收敛或安全保证，未读全proof/实现复现。

- `SF-2025-ARXIV-2512-06244` — Daily2025-12-10补Dec09；原2+1+3=6，sole R82 exact-v1 §1.1/2.1–2.3/3.2–3.4/Assumption3.2/Prop3.3/Thm3.5标准必要复用。仅最优链结构+action支持+可观测MC停止gap深入；保deterministic optimum/ν*/mixing、discount/置信和稀有state等待与全费。不采LFA完整界/一般deepRL无探索/安全保证，未核全2.4/4/5/A/B或currentv4/实现复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-06533` — Daily2025-12-10补Dec09；原2+2+2=6，sole R152 exact-v1 §3–5/式1–3/T1–3/B与D3/D4标准必要有效复用。仅numeric sequence→ψ-terminal reward/部署聚合consumer gap深入；保training-only统计、五tabular trainingseed-vcode五inferenceseed、tabular LR未齐、ReMax-vGRPO反退/APPS低R²/Triton仍负、oracle大k与全费。不采普遍RL胜CE/量值校准/公平净算力，未核全A/C/D1–2/E/实现复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-08777` — Daily2025-12-11补Dec10，2+2+2=6；exact-v1 §2/3/4/B必要与soleR26/R34有效复用，仅流利policy采样先验/翻译SFT/judge辨别-v生成能力gap深入。保NorMistral11B既有先验、1000英文样本、五annotator/100prompts、三步stale与全rollout/judge/reference预算，不采弱judge普适、零语言先验或正确/安全保证；未核实现/复现。PRE/SAVE/POST据实际。

- `SF-2025-ARXIV-2512-06343` — Daily2025-12-10补Dec09；原2+2+2=6，soleR126 exact-v1 §2/式1–13/§3/T1–2/BoN、A/B/T3/E五seed/T4/H必要标准层复用。仅末层pair尺度/EMA detached重权gap深入；保linearhead-vbackbone条件、Llama初期proxy相关.682、近重复风险、80k主表-v40k五seed分责、label-smoothing对照式不齐与分项反退/全费。不采普遍理论分解/真人真值或完整RL收益，未核全附件/实现复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2507-23158` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §5–7/Table3/4与Limitations、soleR11必要层/R14精确修订PRE，2+2+2=6。仅stronger-regeneration对照/真实反馈人口反证差额局部深入；保48/19 judge条件、含反馈分支另读原弱回答非纯单字段控制、MTBench与WildBench方向差、五初始化而非真实人群因果、反馈位置/最近回答限制及全费。不采反馈永远无用/难度唯一原因或生产效用，未核全附录/实现复现。PRE/SAVE/自读/同solePOST依实际后到。

- `SF-2026-ARXIV-2611-17585` — Daily2026-11-17窗Nov16，6标准必要/R38，exactv1 §3/4关键/5/B/C4–5/D/G；仅pair条件轴与image-only共同项抵消差额深入。保prompt捷径/负例/额外数据预算、辅助NTP切片反侧、复用candidate与aesthetics非等价；未核代码/图像素/复现，PRE/SAVE/selfread/actualPOST依本日后到。不给Ch23/24重复机制。

- `SF-2026-ARXIV-2611-17834` — Daily2026-11-17窗Nov16，exactv1§3–7/Limitations/C/D1/E/F必要，2+2+2=6；仅逐生成点quality与去重已知referencecoverage不同分母差额深入，不称F1通用创新。保samejudge代理/低RM反侧、prompt/parser/预算差、单run与DS pairedCI跨0、8B反退/全费，不采Nature科学领域质量或自动审签。未核源码/复现；PRE/SAVE/fullselfread/same soleactualPOST以后到实际层。
- `SF-2026-ARXIV-2611-17924` — Daily2026-11-17；exact-v1 §3–8/Alg1/T1–3/AppA标准6与同轮冻结policy/整组advantage/梯度累积-v整批非线性更新前沿差额局部深入。保TP/FSDP回收粒度、B上一轮反馈/KV闸、token重算与CPU重配、TLT自身分母/仿真policy/消融新rollouts及退步；不授逐梯度/最终质量等价或多节点已测。未复现；实际PRE/SAVE/selfread/same sole POST以本日记录为准。
- SF-2025-ARXIV-2512-13399（Experimental）：[exact-v1](https://arxiv.org/html/2512.13399v1) §3/E1–6、§4数学及ALFWorld/T1–2、§6、A/B/C必要，§274/R428。仅结构化reward配置→各自实际内训→留出标量更新外层策略。保主流程非pathwise及B措辞与E7不闭、A的12权GNN另一协议、固定起点/Pop反馈历史、C.2估算与实际多轮、反退和全部候选训练费用；不采任务梯度、通用最优或逐token真实credit，未核代码、像素或复现。
