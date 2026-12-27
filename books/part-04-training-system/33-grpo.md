# 第33章 GRPO：从组内相对优势到 Trajectory Lifecycle

**Knowledge Tree:** Part IV Training System：模型能力如何产生
**Stable Knowledge Node ID:** `TRAIN-GRPO`
**Legacy Chapter:** Ch29
**Status:** 本版定稿

**Roadmap Intent:** 解释 GRPO 如何用组内相对优势移除 critic，以及当 rollout 演进为有状态、异步、可恢复的 trajectory artifact 后，objective invariants 怎样约束训练系统。

## 本章要回答的问题

PPO 使用 critic/value model 估计 advantage，但 LLM policy 和长 responses 会让 critic 成为额外的大模型状态。能否对同一个 prompt 采样一组 responses，用组内 reward 的相对高低代替 learned value baseline？GRPO 省掉了什么，又增加了哪些 rollout、reward 和统计稳定性问题？

本章的核心判断是：**GRPO 用同一 prompt 下多个 sampled responses 的组内 reward 统计构造相对 advantage，移除独立 learned critic，同时保留 policy ratio、clipping 与 reference regularization 的受限更新主线。**它减少 value-model 状态，不消除 rollout 成本、reward design 或 policy optimization 风险。

本章以 DeepSeekMath 提出的 Group Relative Policy Optimization 为基线。后续系统可能修改 token weighting、KL estimator、normalization 或 clipping；同名 GRPO 实现必须逐项核验，不能仅凭算法名称推断完全相同 objective。

本章使用 `x` 表示 prompt，`G` 表示每个 prompt 的 sampled response 数，`y_i` 表示第 `i` 个 response，`r_i` 表示其 reward，`A_i` 表示 group-relative advantage，`pi_old`、`pi_theta`、`pi_ref` 分别表示 rollout、current 与 reference policy。

接着看同一道订单题：不再向 critic 询问某个前缀原本值多少，而是从同一旧策略多采几条回答，让同条件下的得分差给出方向。[三样本小例](#一个三样本小例子)说明怎样得到正、零、负优势；如果三个回答同分，哪怕都正确，也没有相对任务信号。[裁剪目标](#grpo-的-clipped-objective)只消费已形成的优势，不会让同分组自己产生信号。再看[生成和评分的成本](#为什么-grpo-不是无-critic-的免费-ppo)：是否值得移除 critic，要看组里有多少可用差异，而不仅是少了一份模型状态。

后半章的问题来自同一条公式：比较成员换了、或一条回答的旧概率不再对应真正生成它的策略，原优势或比率就不能照用。分数不可信，看 [verifier](#verifiable-reward-的优势与边界)及[测量噪声](#measurement-也是-reward-interface-的一部分)；起点采不到有用候选，看[直接 RL 与多阶段训练](#从-deepseekmath-到-r1pure-rl-与-multi-stage-training-为什么同时成立)；异步生成后不能确认样本属于哪次更新，看[更新准入](#rollout-进入-update-之前artifact-与监督语义)和[服务与 freshness](#rollout-变成服务environment资源与-policy-freshness)。当工具、环境或多策略复用改变了条件，才深入[轨迹的信用边界与生命周期](#从-sequence-reward-到-typed-trajectory)。这些是约束变化后的不同分支，不是由公式到生产必须逐项采用的一套配方。

## 为什么移除 Critic 会有吸引力

PPO-style RLHF 常训练与 actor 同规模或相近结构的 value model：

```text
V_psi(x,y_<t) -> expected return
```

它需要：

- Value parameters、gradients 和 optimizer states。
- Token-level value forward/backward。
- Return target、mask 和 value clipping。
- 与 actor rollout version 对齐。

对于可验证数学、代码或规则任务，同一 prompt 可以生成多个候选并直接比较 outcome。一个自然问题是：组内平均表现能否充当 baseline，而不再学习 `V_psi`？

GRPO 的回答是使用 group-relative reward。

## 同 Prompt 生成一组 Responses

先固定一次 rollout 的 policy、prompt 与 reward 规则，再比较这一组完整回答。这里移除的是独立 value model，不是把不同题目的正确率放到同一张排行榜上；组的条件身份是后面全部公式的前提。

对每个 prompt `x`，旧策略采样：

```text
y_1,...,y_G ~ pi_old(. | x)
```

每个 response 得到 reward：

```text
r_i = R(x,y_i)
```

Reward 可以来自 learned Reward Model、规则、数学答案检查、代码 tests 或组合函数。GRPO 的定义不自动保证 reward 可验证或正确。

组采样的关键是条件相同：同一个 prompt 下的 candidates 共享任务难度。若把不同 prompts 的 raw rewards 直接比较，简单问题可能系统性获得更高 advantage。

## Group-relative advantage

令组内均值与标准差为：

```text
mu_r = (1/G) * sum_(i=1)^G r_i

sigma_r
= sqrt((1/G) * sum_(i=1)^G (r_i - mu_r)^2)
```

标准化 advantage：

```text
A_i = (r_i - mu_r) / (sigma_r + delta)
```

`delta` 是数值稳定项。高于组平均的 response 得到正 advantage，低于平均得到负 advantage。

这是一种 sample-relative baseline。它不估计“这个 prefix 的长期价值”，而是回答“这次同题采样中，哪个完整 response 相对更好”。同题均值去掉本组共同的奖励水平，标准差再规定相对差额的尺度；前者决定比较中心，后者会改变不同题目在聚合更新中的权重，不能都理解成不影响目标的数值处理。

也不能直接把 PPO 中独立、与当前 action 无关的 baseline 论证搬过来：本组均值含当前回答自己的 reward，尺度又依赖整组样本。后文会分别检查有限组、自包含、零方差和标准化次序；“没有 learned critic”不等于已经得到任意条件下无偏、低方差的 advantage。

## 一个三样本小例子

在同一个库存 3 件、订单需 2 件、至少留 1 件的 prompt 下，采样 `G=3` 个 responses。仅为说明机制，设验收规则给“正确放行且依据正确”1 分、“只说可以放行”0.5 分、“错误地说不能放行”0 分：

```text
r = [1.0, 0.5, 0.0]
mu_r = 0.5
sigma_r ~= 0.408
```

忽略很小的 `delta`：

```text
A ~= [ 1.225, 0.000, -1.225]
```

只看尚未被 clipping 截断的任务项，第一个 response 的已采 tokens 获得正向系数，第三个获得负向系数，中间 response 相对组平均没有这一项的一阶方向。这不是逐 token 正确性标签，也不保证共享参数的一次更新让每个 token 概率都按系数符号移动；独立 KL 项还可能继续产生梯度。

如果所有 rewards 都相同：

```text
sigma_r = 0
A_i ~= 0
```

按上式取正的 `delta`，分子全为零，任务优势就恰为零。全对和全错都没有组内方向，区别在下一步：前者可能只需定期复测，后者要查是不是采不到解、答案被截断或评分器没认出解。二值 reward、较小 `G` 或任务过难时，all-zero/all-one groups 会降低有效 sample ratio。保留这些组仍可能消耗归约分母、触发独立的 KL 项；整组跳过则要另算剩下哪些题、多少有效 token 分摊更新。

同题的评分标签若是一次随机观测，尺度还可能改变同一题内两种结果的相对权重，而不只是题与题之间的权重。例如让一组回答预测同一个二元结果的概率，再用这次观测的对数似然给所有回答评分。固定一个候选预测，其他回答按同一策略独立采样时，只减组均值会把期望 advantage 按 `(G−1)/G` 缩放；再除组标准差时，两种实际结果下的奖励离散程度可以不同，近似给它们施加不同、随策略变化的逆尺度。这里的近似需要足够大的组并忽略均值与尺度的相关，不能把预测任务当确定性对错题，也不能把期望式当完整 clipped update。[受限的非生物合成对照](https://arxiv.org/html/2508.11800v1#S3.SS3)中，概率校准可以恶化而阈值准确率不变。若下游消费的是概率，应分别验校准、阈值正确率与训练预算；保留明确的 proper scoring rule 和独立校准检查，在失配时比较不除组标准差的基线，而不是据此认定 PPO 或无标准差方案普遍更好。<!-- source-family:SF-2025-ARXIV-2508-11800 -->

## GRPO 的 clipped objective

对 response `y_i` 的第 `t` 个 token：

```text
rho_(i,t)(theta)
= pi_theta(y_(i,t) | x,y_(i,<t))
  / pi_old(y_(i,t) | x,y_(i,<t))
```

核心 clipped term 与 PPO 相似：

```text
min(
  rho_(i,t) * A_i,
  clip(rho_(i,t),1-epsilon,1+epsilon) * A_i
)
```

对 group、response 和有效 tokens 聚合，并加入 reference-policy regularization。一种抽象写法：

```text
J_GRPO(theta)
= E[
  (1/G) * sum_i
  (1/|y_i|) * sum_t
  (
    min(rho_(i,t) A_i, clip(rho_(i,t)) A_i)
    - beta * KL_term_(i,t)
  )
]
```

不同实现对 response/token normalization、KL 放置和 estimator 有差异。本章保留稳定结构，不把某个 runtime 的具体 loss reduction 当作统一定义。

把订单题的第一条回答带进来。生成时记录某个已采 token 在该前缀下的行为概率 0.2，训练时固定前缀重算得到 0.3。比值是**当前除以行为**，即 `0.3/0.2 = 1.5`，不是答对的概率，也不是相对参考模型的比值。令 `epsilon = 0.2`，正优势 1.225 乘上 1.5 后，大于裁剪分支的 `1.2 × 1.225`；取小值，这个位置的任务项已进入平台。若相同比值出现在第三条回答上，优势为 −1.225，较小的反而是 `1.5 × (−1.225)`，这一项仍给出压低所采 token 概率的方向。两者都超过上界，只有前者失去这一项梯度。

再把筛选放到不同位置。假设第三条已正确判错，却因排队超时没有进入训练。先用三条算优势、再遮掉第三条的 loss，第二条仍是零；只拿前两条重算，均值变为 0.75、标准差为 0.25，第二条就有了约 −1 的优势。前者还须说明按原三条还是剩下两条平均，后者连比较基准都换了。即便三条全在，按式中先回答内平均再组平均，若有效长度为 4、2、2，每个位置的外层权重分别是 1/12、1/6、1/6；若合并有效 token 再平均，则每个位置都是 1/8。能否比较、是否计入损失、由谁分摊分母，是三次决定。

一次更新因此要把生成版本、条件前缀、行为 logprob、评分和入选记录一起交给训练端。先按约定固定组优势，再乘当前与行为策略的比值，最后更新 actor。同步首步两策略相同时比值为 1；复用旧批或异步消费时，当前策略可能已经改变。用新权重重算分母会把 1.5 伪装成 1；保住原来的 0.2 也只能比较这个前缀下的动作，补不回没采到的新前缀或总因迟到被筛掉的长回答。要按版本滞后、长度和成败核回收率，必要时等齐一组或重新采样。第 32 章的裁剪限制这次更新的局部激励，参考 KL 另有锚点，两者都不能替代这份核对。

## 先决定采哪些题，再决定候选支持

最小公式把 prompt 分布和候选生成律当作已给定。计算预算扩大后，第一重压力往往不是再改 advantage，而是哪些题仍能提供有用比较、哪些域仍需要覆盖。下面先讨论采样课程，再讨论候选空间变化；两者都会改变公式所消费的人口。

同题采样以前，还要决定训练预算投向哪个域。只按当前组的成功/失败差异估 learnability，可能反复选择局部有信号、却很少帮助其他域的任务。一条[受限多域分支](https://arxiv.org/html/2606.25178v1#S3)保留原 GRPO 更新，以当前梯度的低维归一投影维护每域方向状态，再把跨域 cosine 的相对排序与局部 advantage 信号一起用于下一域采样。它改变数据到达分布，不改变 verifier、clipping 或获得真实迁移概率；旧域状态会陈旧，局部一阶方向一致也不保证最终能力迁移。Warm-up、探索和尺度下界须防某域永久失去预算或归一化尖峰；projection、EMA、比较和训练回归均计费。六域有限 RLVR 对照有分域反退，不能用 macro 提升授所有域或 judge-reward任务；代理、覆盖或质量不合时保留比例采样、人工课程与独立逐域验收。<!-- source-family:SF-2026-ARXIV-2606-25178 -->

如果各域的轨迹长度、答案模式和评分接口都不同，另一种选择是把训练预算切成顺序阶段，而不在同一批次混合所有任务或只改变采样比例。[Nemotron-Cascade 的受限分支](https://arxiv.org/html/2512.13607v1#S4)依次使用偏好模型、指令规则、数学答案、代码测试和软件修复代理，每阶段从前一 checkpoint 开始；指令阶段还区分直接回答与长推理的样本资格。这样可让各阶段独立选取可用的长度、输出解析和验证预算，但也把旧任务的显式约束移出当前更新。先前奖励能否通过新任务间接保留只是经验问题；指令跟随阶段的专门指标提高，同时 Arena 和 MMLU-Pro 仍有退步，代码和软件修复阶段也有旧域下降。应保存每个阶段的输入/输出 checkpoint、题目与模式、长度及筛选规则、真实判据和独立分域评价；跨 checkpoint 的增量不等单个 reward 或顺序本身的因果效果。参考补丁的文本或语义相似也不能替代执行测试，训练期提供的目标文件和部署时检索的文件不是同权限。全部长轨迹、72B 偏好打分、测试与相似代理、选择预算和旧域回归都计费；局部异步验证耗时不等总训练时间，也不表明 policy 异步更新。判据不相容、留存不合格或费用不匹配时，保留经验证的阶段 checkpoint、可信旧域回放或明确比例的混合训练，不能用顺序课程或平均分批准无遗忘。<!-- source-family:SF-2025-ARXIV-2512-13607 -->

组相对训练的数据课程还可随当前policy重估，而不把难度桶视为固定属性：先用有限尝试估计难度，再按近期bucket reward更新能力门、逐步合并旧桶并保revisit；同步将同奖组的KL退回压力与有相对信号的组分开，在课程更新时重置reference。[受限课程分支](https://arxiv.org/html/2511.09478v1#S3)让采样人口、能力状态与参考版本耦合，不证明这些成功频率是固有难度或全部KL有害。所印能力范围的clip未明处不能补默认实现，完全去KL与第二轮再训也有反退；遗忘易题、重新筛题和预算联变须独立检查。全部coarse/细估难、失败rollout、revisit、reference状态及额外再训均计费，相同步数或平均reward不等同总预算优胜；难度支持、旧能力或净收益失配时，保原比例采样、可信混合课程、固定reference与独立分域回归，不由自适应名称批准无遗忘或普遍更优。
<!-- source-family:SF-2025-ARXIV-2511-09478 -->

难度估计也可以只在实际选中的训练题上更新，而不每轮为整个题池额外生成答案：给每个prompt维护成功与失败的Beta伪计数，从各自分布抽一个成功率，再优先选择接近中间通过率的题，用本轮真实rollout奖励回写计数。[MoPPS的受限分支](https://arxiv.org/html/2507.04632v1#S3)将探索不确定性与训练采样合并，省的是全池额外probe，不是训练回答、判分或状态维护。Policy不断变化，未选题的后验会陈旧；向prior衰减旧计数可忘记过时信息，却也改变有效样本量，不能把固定Bernoulli模型的计数直接当任意非平稳policy下的校准成功概率。中间成功率只是可学性代理，reward误判、连续格式奖励和迁移价值均可能破坏解释，informative prior若来自全池预评也要单独计费。应保存prompt/verifier/policy身份、prior、衰减与选择/回写时钟及实际rollout人口，独立检查易题遗忘、困难题饥饿与分域质量。有限RLVR实验有平均或任务反退，较少rollout及局部墙钟不证明同质量生命周期净省；先验/probe、全部生成与判分、后验状态和质量回归均计费。反馈漂移、覆盖或净质量不合时，保uniform/比例采样、较简单经验课程与独立小规模重估，不由Thompson名称批准最优数据分布、无额外监督或全任务提升。
<!-- source-family:SF-2025-ARXIV-2507-04632 -->

课程还可以留住已采的一组回答，只缩放该组进入更新的强度：用二值任务的组内成功频率，或结构任务中不同解的比例，形成两端接近零、中间较大的权重，再乘以仅减均值的优势。[PC-GRPO的受限分支](https://arxiv.org/html/2512.14944v1)借此把预算压力移到组更新接口，但解的多样性不等真实难度或正确率，零权还可能长期排除易题与困难人口。题目/solution身份、difficulty proxy、权重和advantage归一、KL/clip、采样与reference版本须共同保存；另加judge或EMA的配置不能当该权重的单一因果对照。有限视觉拼图训练有跨任务退步，所有造题、失败rollout、判分、额外judge和旧能力回归均付费。代理、覆盖或质量失配时，保未加权GRPO、可信混合课程与逐域评价，不由中间组更受重视批准通用难度、推理忠实和全任务增益。<!-- source-family:SF-2025-ARXIV-2512-14944 -->

### 候选支持变化后，不能沿用原采样解释

组也可以来自预先定义的有限输出空间，而不是自回归采样。对于带标签的视觉表示模型，可加一个任务分类头，将同一输入的全部类别作为组，用Softmax形成每个选择的概率，再以真实标签奖励正确类、按旧模型概率构造附加项并作组内标准化；[一条受限表示学习分支](https://arxiv.org/html/2511.15256v1#S3)每个epoch复制并冻结旧模型，使用current/old概率比与clipping更新，去掉reference KL。它改变的是候选支持、监督与训练目标的消费者，不是把确定性embedding直接当概率，也不是无需标签的RL；惩罚类别概率不等于已经使embedding几何均匀。全部类别等权列组与按旧policy概率抽样是不同测度，沿用ratio和标准化并不自动得到原GRPO的无偏policy-gradient解释。

因此应把类别/标签人口、task head、old模型刷新、reward与梯度路径一起绑定；数值分母、clipping和背景惩罚未闭时，不补成通用训练recipe。受限小型ViT对照仍有kNN和reward消融反退，较快下降的不同loss也不证明同质量训练净省。旧模型前向/驻留、类别枚举、全部训练、后续head拟合和独立任务回归均计费；表示质量、输出空间或净预算失配时，保留普通监督fine-tuning、原冻结特征或明确的原采样GRPO，而不由“可构组”批准通用视觉能力和更优优化保证。

<!-- source-family:SF-2025-ARXIV-2511-15256 -->

组还可以在rollout途中缩小，而不只在更新时加权：先从较大扩散轨迹池出发，在检查点用一步ODE预览、VAE与reward代理选择高方差子集，最后只在survivors重算组均值和标准差。[Pro-GRPO的受限分支](https://arxiv.org/html/2512.15347v1)改变采样、存活与更新支持；逐step的policy ratio不校正存活选择，高reward方差也不保证语义多样或原目标无偏。早期代理可能永久删好轨迹，常见标准差远大于epsilon时归一化还可抵消尺度，不能断言小方差必然无效。应绑定初始池、检查点/preview、选择与更新人口，并在匹配总预算下验原质量；局部GenEval改善仍伴PickScore等反退。全部被删前缀、preview/解码判分和训练均付费，FLOPs倍率不当墙钟或服务SLO。代理、支持或净收益不合时保固定组/完整rollout、可信reward与独立逐任务评价，不由少backprop批准方差最优或普遍RL增益。
<!-- source-family:SF-2025-ARXIV-2512-15347 -->

如果减少的是部署时的冗长回答，也可以先支付一题的大组完整采样，再按长度或单位 token 的奖励选择少量回答，仅用入选回答在筛选前已按原配方算出的响应级奖励（该实验的原配方已含长度因素）重算组均值和标准差；其余回答的 advantage 归零。[GFPO 的有限对照](https://arxiv.org/html/2508.09726v1#S3)中，长度决定哪些已完成轨迹影响更新，并不直接替换它们的奖励。相同更新数和入选条数不等相同生成预算，筛后统计也不是对原组梯度的无偏估计。小组只筛选有几乎不改善或反增长度的切片；扩大候选组后所报的是相对监督基线的额外长度减少，难题准确率仍须单独验。全部候选生成、判分、筛选和跨难度质量回归都要计费；样本覆盖或质量不合时，保留已验证的固定组更新或更宽的推理预算。
<!-- source-family:SF-2025-ARXIV-2508-09726 -->

连续输出还可以在预测均值附近构造小候选组，而不枚举有限类别或采整条文字：用Gaussian及antithetic扰动提出四个候选，将reward转成正softmax权重后消费其Gaussian log-likelihood，再以短horizon自回馈SFT准备更长预测。[FAKER的受限接口](https://arxiv.org/pdf/2511.22169v1)因此改变候选支持、目标和训练时钟，不是标准零均值advantage或完整PPO，不能由GRPO名称继承其保证。应绑定均值/variance、权重温度、标签类别边界、四步自回馈与后扩horizon；正确类指示不自动实现不对称错误成本，低误警也不验所有阈值与长horizon质量。局部binary/难类别和更长预测仍可退，单seed结果不补训练不确定性。全部标签/预训、四候选/判分、SFT与后训、独立多horizon和旧能力回归均费；支持、尺度或质量不合时，保普通监督预测、原已验horizon与明确采样目标，不由正权重或较低FAR批准通用稳定、净省和安全。
<!-- source-family:SF-2025-ARXIV-2511-22169 -->

跨问题标准化也有明确改变优化对象的条件分支，而不是与同题组等价。若训练的是问题 proposer，可把它生成的不同 `(question, synthetic answer)` 按声明的 hop 数分组，以后续 solver 的答对比例构造 proposer reward，再在该 hop 人口内作 mean/std 标准化；solver 自身仍按同一问题的多个回答运行普通 GRPO。[受限 HRPO 原证](https://arxiv.org/html/2601.07055v1#S3)改变的是 proposer baseline 与采样人口，hop相同不保证难度相同、无偏或低方差，合成答案也不是外部oracle。省去每个proposer prompt的多候选不等总费用减少四倍：solver验证、搜索、问题生成与两角色训练仍付费；Qwen2.5-3B/7B所测multi-hop切片有低于监督search baseline的结果，更多共同演化也不必更好。须绑定hop定义、问题人口、solver/reward身份与完整预算，结构标签不足或组信号退化时保留普通同prompt baseline、独立outcome验证和固定数据训练，不用跨题归一制造新的真值。<!-- source-family:SF-2026-ARXIV-2601-07055 -->

如果搜索轮次会改变可选候选集合，分组条件还应从任务状态扩展为 `(state, allowed-set)`。一种分支在 prompt 中列出有限候选，每轮只移除此前合法采样过的动作，再在新的集合条件下采样一组、计算组内 advantage；各轮样本可共同更新，但并不是原始未约束 policy 人口的无偏样本，也不能跨轮直接混比 raw reward。Prompt 列表不是硬 logit mask，非法或不可解析输出仍可能重复，须由 parser/verifier 处理；达到最佳分或轮次上限只定义停止条件，不保证遍历全部合法动作。[有限棋类对照](https://arxiv.org/html/2602.16833v1)中，候选提示措辞也与基线不同，匹配 rollout 或更新预算不等同于匹配 token/验证成本，不能把全部收益唯一归给集合剪枝。条件、合法性检查和采样 policy 应共同绑定，若候选集合遗漏有效动作、信号退化或额外轮次不抵成本，保留普通同 prompt outcome-GRPO 与独立动作验证，不由训练分组获得安全保证。<!-- source-family:SF-2026-ARXIV-2602-16833 -->

组内rollout的采样律还可以随生成位置变化，而不全程保持同一温度：先给较宽探索，再逐步收紧后缀，并在训练推进时延长衰减尺度。[EAD的受限数学训练](https://arxiv.org/html/2510.05251v1#S4)提出这两个时间尺度，但后续token是另一个随机变量，不能由conditioning降低同一变量的熵推出“越晚必越确定”；低温也可能锁定貌似合理的错误。采样law与要优化的target policy必须分别保存：共同support下，完整且未截断的sequence重要性比可换测度，截断则重新引入bias/variance取舍，不能叫精确消偏，更不能不经核验移植到全部token-clipped或group-relative目标。温度/衰减、behavior logprob、截尾与mask共同组成rollout身份；全部采样和废样本、变长输出、重评分、选参及verifier回归均付费。质量、support或比率失配时，保留已验固定温度、匹配的behavior概率与保守更新，不让较早高熵或更高pass@k认证正确分叉和通用训练稳定。

<!-- source-family:SF-2025-ARXIV-2510-05251 -->

## 比较人口、Baseline 与尺度必须分开检查

候选可生成，不意味着它们可放进同一组。假如订单题的一条回答已看到库存更新，另一条还在用旧库存，两句“可以放行”就可能一对一错。哪怕它们来自同一用户的同一问题，也应先分开这两种条件。再固定评分规则，问谁决定比较中心、谁决定缩放尺度：前者能让同一回答从正优势变成负优势，后者取正值时只改幅度。最后才决定这个系数给整条回答、某个动作，还是只给负责选路的 token。这样才能看出下面各分支改变的是哪一步。

组内比较还依赖分组单位：在多步 Agent 轨迹中，把观察字符串相同当作状态等价，会把许多记录拆成 singleton，使 step-level 相对项退化为零；盲目合并又可能混入不同未来价值。[受限的双侧估计器](https://arxiv.org/html/2606.25556v1#S3)先用当前 actor 的 hidden-state 距离提出近似行为组，再按实际动作 key 估同动作 peer 与全组基线的差。Hidden geometry 只是可校准 proxy，不证明真实 bisimulation；动作 parser、半径和 policy 漂移均改变比较人口，不足 peer 仍须回退原估计器。额外 hidden forward、聚类和校准都付费，无新增 rollout 不等无新增计算；部分 key/半径会反退，validation peak 也不是整次部署成功。状态或动作支持不足时，保留 observation-hash/原组内基线、可靠 outcome 与独立闭环验收，不由更多可用 pairs 签发无偏 credit 或通用 Agent 可靠性。<!-- source-family:SF-2026-ARXIV-2606-25556 -->

状态分组除了估计相对回报，也可用来选择哪些step需要额外约束：先将每步的平均token entropy相对同一anchor-state组的均值与标准差归一，再按批内IQR的双尾界选择异常step。[受限选择分支](https://arxiv.org/html/2607.04963v1#S4)只在这些位置鼓励当前policy区分完整context与删去goal/history的context，并约束删后policy不要偏离reference；原outcome advantage与全局KL仍保留。这种归一仅给定分组内的相对读数，不是真实信心或“忽略轨迹”的标签：组身份依赖hash/相似匹配，singleton会退回混合状态难度的raw entropy，罕见状态尤其不可靠。删除context本身又改变输入支持，较大分布差异不证明采用了正确历史，也不认证过程faithfulness。选择、mask与双项惩罚的局部对照和分项反退应与最终闭环分别验；额外masked/reference forward、聚类、全部rollout与训练都计费。分组支持、代理或净任务收益不足时，保可靠outcome、原组内更新与较弱附加项，不以异常率下降替动作正确性。
<!-- source-family:SF-2026-ARXIV-2607-04963 -->

已出现成功 sibling 时，还可以让失败轨迹借用有限的成功参照，而不把它整体改判成功：[受限语义信用分支](https://arxiv.org/html/2606.25852v1#S3)选同组最长成功轨迹，用冻结 cross-encoder 比较动作与执行后观察，并只在匹配推进到尚未获奖的参照位置时，给原失败 step 的 discounted return 加局部 bonus，再作原 step-group 归一；episode outcome 与其 advantage 保持原值。这里参照槽位是单次消费的信用预算，不是状态等价、动作因果正确或真实时序进展；默认消费顺序甚至复用了按长度平衡训练 batch 的排列，改变顺序就会改变谁先获奖。归一还会改变同组 peers 的相对信用，不能称仅修改获奖 step 的最终更新。全失败组没有此信号，语义近似也可能错奖或漏奖，数学/代码初测未见清晰收益；有限文字环境与引用基线的比较不授通用 policy 改善。Cross-encoder、参照自相似/失败配对、驻留和所有 rollout/训练均计费，无新增轨迹不等零成本；成功支持、匹配或净质量不合时，保可信 outcome、原 GiGPO/组内估计器与独立闭环验收，不由相似或槽位不重奖签发正确过程。
<!-- source-family:SF-2026-ARXIV-2606-25852 -->

成功参照也可先改变失败轨迹的终局分数，再沿turn回传，而不逐步寻找已匹配的动作槽。另一条受限工具推理分支把同题已采轨迹按最终答案分成成功与失败，串接各自代码，用成功组代码的平均相似度给失败轨迹终轮一个部分reward；每轮格式罚与这份终局信号再形成折扣return，在同turn index的轨迹组内归一，供该轮全部actor tokens消费。[GTPO的有限对照](https://arxiv.org/html/2511.14846v1#S4)因此没有为每轮取得独立正确性标签，也不是从同一history重采动作；相同轮次仍可有不同状态和终止位置，不能由组名授状态等价或无偏过程信用。它依赖gold答案建立成功参照，代码embedding亦是额外producer；只在成功集与有效turn比较人口成立时讨论这条proposal，空集、缺席轮、零方差与相似度范围未闭不补成全输入recipe。

代码接近不证明中间计算正确，终局奖励的重排也未保证保持原任务最优policy；gamma为1仅去掉折扣，并未撤掉逐轮格式reward或分组。受测7B、有限整数答案数学题与max3训练/10轮评价中，增加折扣组件或从1轮到2轮仍有退步，较高代码使用率/格式正确率也不能代替结果和副作用核验。全部teacher拒样/SFT、rollout与工具、代码embedding/正负配对、return/组统计、参数选择及多次评价均付费，同超参不等同总token或wall预算，局部相对均分不签生产净效。成功支持、组人口、proxy或净质量失配时，保可靠终局verifier、原trajectory GRPO、较弱shaping或显式同history采样，不由更密反馈批准真实因果credit、稳定学习和通用工具安全。
<!-- source-family:SF-2025-ARXIV-2511-14846 -->

在缺可靠 outcome verifier 的开放任务里，同题候选也可以先经成对比较构造 rank，再进入组内标准化，而不要求 judge 为每条答案独立给出可比较标量。一条受限分支生成一个 greedy anchor 与 N−1 个探索轨迹，先与 anchor 比较形成 seed，再做单淘汰；按存活深度及同 tier 的历史平均分形成排名，将其映射为 `r_i=1-rank_i/(N-1)`。此时 rank reward 主动舍弃质量差距，后面的 mean/std 仍是普通组内 advantage，而不是新真值。Seed 与淘汰共 `2N−2` 个 matches；每个 match 交换呈现顺序做两次 judge 调用，所以 matches 不能记成 API 调用数。<!-- source-family:SF-2026-ARXIV-2601-06487 -->

排序能制造可分辨尺度，却不证明候选质量确有同等差异，也不保证双向呈现消除 judge 的全部偏差。应绑定候选组、anchor、judge/rubric、ties 与 bracket规则，独立验收结果和总费用。[受限 ArenaRL 原证](https://arxiv.org/html/2601.06487v1)的 pointwise 基线只读 answer，成对路径却读过程与 tool calls，因此收益不能全归 tournament；73.9%的人类一致性也不排除 judge 过拟合。拓扑比较 N8 与主任务 N16、DeepResearch N8 属于不同人口，后者胜率还以有效输出为条件，须同时看 valid rate；HelloBench-QA亦有低于GSPO的反侧。Anchor/rollout、工具、双向评分及SFT/RL训练均付费，线性 matches 不等线性端到端时延或更低总预算。排序、可见信息或独立质量失准时，可靠 outcome verifier、普通 pointwise reward与原组内标准化仍是回退，不把局部更高胜率写成全局最优或无噪声更新。<!-- source-family:SF-2026-ARXIV-2601-06487 -->

连续reward下，高于组均值的失败回答也可能取得正advantage；若设计明确要求低于可信质量阈值c的样本不进入正侧surrogate，可以把baseline改成max(c,mu_r)，再按声明的正尺度归一。[一条受限baseline分支](https://arxiv.org/html/2511.04439v1#S3)由此在组均值较低时按固定质量线比较，较高时回到组内相对比较。这是新增的优化偏好，不是证明普通GRPO数学失效；纯有序评级还须先声明可减的数值间距与c的真实含义。A<0只约束当前样本的局部loss资格，softmax归一、共享参数、clipping与optimizer仍可让某个错误回答的实际概率上升；固定action-independent baseline在理想未裁剪期望PG中又会消去，不能用单个优势符号证明全policy正确率单调或静态基线失去最优解竞争。有限组依赖、归一、reward实际符号/阈值、无方差组及长度reduction须共同冻结，打印BCE与reward方向未闭处不补可运行recipe。阈值校准、全部rollout/代码执行、训练选择和独立跨域回归均计费，局部pass@16提升还保留ID反退与同分；c不可信、有效信号或原质量退步时，保原组相对baseline、可信outcome或明确监督，不由符号门批准“错误行为永不强化”、一般探索与净训练收益。

<!-- source-family:SF-2025-ARXIV-2511-04439 -->

组内标准化还可能改变跨题的优化目标，而不只是给原正确率梯度减方差。在固定二值正确集合、同题独立on-policy采样M条且权重只依赖本组reward的受限模型中，可先条件于其余M−1条成功数，把失败/成功回答的权重差取期望；所得期望更新是`h'_(M,epsilon)(p_x) * grad(p_x)`，其中p_x为该题当前正确概率。因此实际优化的是各题`h_(M,epsilon)(p_x)`的平均，而非一般等权平均正确率。[这份目标推导](https://arxiv.org/html/2510.13651v1#S6)中，只有把样本均值/方差换成population值并取epsilon=0，才得到与`2*arcsin(sqrt(p_x))`对应的理想梯度；有限组和稳定项不能直接改名为该函数。逐题单调不意味着共享参数下跨题聚合方向相同，也不推出某种变换更好；clipping、KL、off-policy或token分解另行改变对象。应保存组大小、零方差/稳定项、采样与答案判据，并把全部rollout和验证费用计入；固定M无成功即跳过与采到B个成功才停止又有不同预算。对象、支持或真实质量不合时，保原明确定义的outcome目标、普通基线/尺度和独立逐题回归，不从理想变换签发实际GRPO完整等价或训练稳定。

<!-- source-family:SF-2025-ARXIV-2510-13651 -->

同一二值组也可以直接拆开“回答间的score方向”与“本组可见的对比幅度”：若G条独立同题回答中有k条成功且0<k<G，在on-policy首步、暂不计clipping/KL且标准差分母不加稳定项时，令σ=√[k(G−k)]/G，令Δs为成功与失败回答的平均∇logπ之差，则未裁剪的组score项为g=σΔs；去掉标准差除法后为σ²Δs。这里σ是系数，不是一般参数更新的范数，更不是完整优化器步长；只有特定Bernoulli-logit toy中Δs=1时，标量g才等于σ。[这一受限恒等式](https://arxiv.org/html/2607.00152v1#S3)又把零信号与采样预算连接起来：若该题每次独立成功概率为p，有限组全对或全错的概率是p^G+(1−p)^G；全同组的Δs无定义，须按实现合同跳过或记零信号，不能计算0×未定义。丢弃这种组只消去当前缺乏正负对比的样本，不证明该题永不可学；同样，扩大G不是免费恢复信号，且不能由固定难度分布和标量toy签发真实LLM的最优组大小或稳定性。全部探测/补采/训练与质量回归仍要计费；相关采样、reward、稳定项或更新law不符合时，保留原明确定义的advantage、数值稳定处理与可信outcome，不把这条简式当完整GRPO、Dr.GRPO或DAPO的等价实现。

<!-- source-family:SF-2026-ARXIV-2607-00152 -->

选择补采策略还须把训练中的有效梯度与训练后的任务能力分开，而不只比较surrogate或每步非零组数。一份[受限小模型对照](https://arxiv.org/html/2512.07611v1)用Countdown奖励训练同一1.5B基座，再在统一输出上限下评价数学与一般推理；其无动态采样分支有有限迁移，受测DS训练proxy更高却未显示相同accuracy收益，并增加每步采样费用。但丢同质prompt组与删除组内正确回答是不同消费者，原两种解释未齐，不能从示意函数推DS普遍伤害或补出实际sampler。最终榜缺完整DS迁移行、不同方法的全训练/调参预算未匹配，原局部负结果不授NoDS通用最优；短答也不单独证明rewardhacking，长答不是faithful推理证书。应绑定基座/奖励、组与过滤规则、有效/丢弃rollout、长度归一、KL/group配置及持出任务，分别验训练proxy、跨任务质量和全采样/critic/参考/调参与评测费用；固定steps与固定最大输出都不等同总token或wall。采样身份、迁移或净预算未闭时，保明确的原组采样/较少补采及独立旧任务canary，不由更高surrogate或一次小模型榜单批准稳定、普遍泛化和净省费。

<!-- source-family:SF-2025-ARXIV-2512-07611 -->

给一组回答增加同一个reward项之前，应先检查它是否真的到达更新：若所有r_i都加同一个c，组内减均值后c精确消失，标准差也不变；所以按组共享的empirical entropy并不自动成为每条回答的多样性advantage。[TTRV公开式与伪码的受限审计](https://arxiv.org/html/2510.06783v1#S3)正有这项资格差：频数reward仍能区分部分回答，却没有由同组常数产生额外相对方向。若实现另行对分布entropy反传、改变采样组或在归一后加loss，就已是另一更新路径，须明确而不能用消融均分补齐。频繁同错、全等/同频组及answer等价规则仍需可信outcome与零信号退路，更多共识不是正确性证书。全部重复rollout、适配、统计与独立目标回归都计费；reward到advantage的路径、数据可见性或真实质量不合时，保原policy/不更新推理与可核outcome，不由无标签、低entropy或测试时小样本批准能力恢复、完整recipe和免费稳定提升。<!-- source-family:SF-2025-ARXIV-2510-06783 -->

多项reward分别标准化以后再加权，还须检查原先的主次关系是否保留：raw auxiliary即使受primary gate限制，微小差异也会被放大到单位方差；primary全部到ceiling时自身变成零，辅助分数反而单独决定排序。若设计要求辅助不得反转主目标，可把每组已标准化aux投影到primary定义的order cone，即较高primary不能得到较低辅助分；还可约束ceiling内同分。采用最近Euclidean投影及既有isotonic pooling后，不再将结果标准化，否则会重新放大留下的变化；然后才按声明权重求和、作batch whitening。只有权重为正且primary gate全部其他分量时，所述sum才保组内不同primary的顺序，未受约束的分量仍可能翻序。<!-- source-family:SF-2026-ARXIV-2610-36437 -->

[CONCUR的受限对照](https://arxiv.org/html/2610.36437v1#S4)说明这是一项reward到advantage的接口选择，而非真实正确性或policy单调改善证明。始终tie ceiling会丢弃正确答案间可能有用的偏好；按passing且primary可区分的历史pair决定放开的变体，又假定该agreement可迁移到ceiling，其两SE规则不是非平稳反复查看下的校准许可。二元primary没有这种读数，仍保持tie；OLMo的无aux数学/代码与第二judge写作也有反侧，均分不保证每任务占优。全部rollout、judge/RM、排序投影、历史状态与独立质量回归计费；主目标、辅助信号或净质量失配时，保留原GRPO/分量权重、无aux或显式允许ceiling偏好的分支，不从代理序不翻批准通用训练安全。

同题组比较也可以改变训练目标，而不只为policy-gradient提供advantage：对每条response计算显式reward，以及当前policy相对固定reference的序列log-ratio，再分别在该prompt的组内减均值、除标准差，回归这两组标准化值。[GIFT首版的受限机制](https://arxiv.org/html/2510.23868v1#S3)利用同prompt加性常数在中心化后消失；正比例尺度也只在非零方差且不另加稳定项的理想标准化中抵消。这不自动恢复某个指定KL系数的原RL最优解，v1的MSE又重新引入beta，不能称完全无超参；sequence求和与token平均还改变长度权重，须同policy/reference快照、group、reward和采样人口一起固定。

MSE对独立输出坐标的凸性，不会穿过依赖theta的log-ratio、组均值/方差和采样分布，变成神经policy参数优化凸性；固定样本autodiff也不自动包含on-policy分布梯度。单样本、reward全同或policy等于reference都会遇到零方差，v1没有闭合其skip/稳定项与停止梯度合同，因此这里只保替代目标，不补成可执行收敛配方。其有限7B/32B数学对照使用不同学习率与beta，训练step不等同wallclock或完整搜索预算；新版本补充的梯度/理论不倒填首版。全部rollout、reference logprob、统计、调参与独立任务回归均计费；数值资格、质量或总预算不合时，保留明确定义的outcome目标、普通组advantage与已验checkpoint，不由局部曲线批准稳定、低方差或普遍泛化。

<!-- source-family:SF-2025-ARXIV-2510-23868 -->

修订任务若有 parent，还可限制“组内最好”是否获正更新：先在同一 evaluator 下比较 parent 与候选，对不优于 parent 的候选把正 advantage 截到零，再以固定校准输入的参考奖励抬高中心，有限混合这份信号。[CineEvolve 的受限 E-GRPO](https://arxiv.org/html/2610.29590v1)针对劣质整组仍有正相对分的问题，不是 critic 或历史均值取得真实质量权；同源评分错误仍会穿过 safeguard。参考人口、评估器快照、parent、有效 token 及校准时钟须共同保存，外部教师、全部候选/修改、校准与训练均付费。Proxy漂移、参考不可靠或真实任务回归时保可信outcome、原checkpoint与普通组比较，不由不降的自评分承诺跨代单调改善。<!-- source-family:SF-2026-ARXIV-2610-29590 -->

同prompt的rollout还必须得到可比较的执行机会：GPU生成、sandbox操作与编译若共用一个并发额度，排队和资源失败就可能被误记成策略失败，应分别保留资源预算与exit provenance，再决定哪些结果可进入组比较。逐步process分数只重分一条轨迹的直接更新权重，不等于改变其outcome或识别真实因果；零loss mask也不意味着不影响训练，若异常样本仍以零reward进入group mean/std，其他样本的advantage已经改变。[受限compile-fix分支](https://arxiv.org/html/2605.07276v1)还把judge失败/跳过与语义失败合在partial reward，因而本项目要求另存Missing状态，显式规定它参与哪些统计，不能照抄为已校准语义排序。资源隔离、完整失败rollout、judge/step标注与训练都付费；无有效执行机会、judge或分组失准时保留可信outcome-only、可重放完整组与环境复核，不让mask或更多过程标签自行批准稳定、无偏或真实修复安全。<!-- source-family:SF-2026-ARXIV-2605-07276 -->

若仍有可核outcome，却希望给每个生成位置另一份相对信号，可以把当前policy相对固定reference的token log-ratio沿prefix累积，再在同prompt、同token索引仍未结束的response组内减去均值，将结果与原outcome advantage相加。[受限SPRO对照](https://arxiv.org/html/2507.01551v1)采用这种分支，省去独立PRM，但没有创造逐步正确性标签：log-ratio对应的shaped量不等原任务即时reward，同一索引下的prefix不同，存活mask还依赖先前动作；只剩一条response时附加项为零，也不证明全部长度偏差消失。Policy/reference快照、process系数、有效位置/分组和冻结advantage的更新边界必须明确，不能照搬“任意policy都是某reward的最优解”来认证真实credit、无偏或安全。额外logprob、prefix归约、过滤弃样、rollout及独立任务回归仍付费，熵升高和response缩短不替实际质量/防hack验收；自强化、比较人口退化或质量—费用失配时，关闭该附加项，保留可靠outcome verifier与普通组相对更新，而非从局部训练曲线宣布免成本或工业普适。
<!-- source-family:SF-2025-ARXIV-2507-01551 -->

检索轨迹还可以同时在token与整段两个层次重权，而不把一种entropy bonus统称为规划监督：在原token advantage上加入停止梯度的entropy相关项并限制符号变化，再对同组最高reward中满足最少调用下界、且调用相对更少的rollout增加权重。[DeepPlanner的受限分支](https://arxiv.org/html/2510.12979v1)因此既不是对entropy直接反传，也不是奖励工具越多越好；局部token信号和整段选择共同改变更新人口，不能继承原outcome目标的无偏或真实规划credit保证。Format违规可覆盖正确性分数，早期reward跃升也主要来自格式，故必须分别保存格式、答案、tool次数/资格、两级权重与原behavior概率，独立验推理和真实检索支持。有限Qwen2.5-7B、64query×8rollout/48steps及七QA任务对照中，judge、retriever和训练预算不完全同一；entropy下降只是相关，不证明规划能力唯一因果。全部组采样、检索/判分、熵计算与训练回归均计费；格式、proxy或净质量失配时，保可信outcome、uniform token/rollout权重和明确工具预算，不由更高训练reward或较少调用批准计划安全、最少必要搜索和全链净省。

<!-- source-family:SF-2025-ARXIV-2510-12979 -->

多阶段轨迹还可把“局部做得好”与“上游是否给了作答机会”分开：在同题rollout内比较检索、保留与回答的阶段质量，只对可定位且相对较好的阶段给辅助正信用；另保原终局reward与trajectory advantage，按已保留证据的机会proxy，将一部分outcome token权重从其他阶段移到最后推理与回答区。[CREDO的受限对照](https://arxiv.org/html/2611.01643v1#S3)区分这两条监督：全错组advantage为零时，改token权重仍是零，只有独立local项能新增信号；总权重守恒也不保参数梯度或原目标不变。训练可见答案的词面重合仅是机会proxy，来源可追溯仍可能关系、时间错误；stage掩码不提供每action因果credit。匹配控制支持有限增量，却未隔离全错组贡献，部分配对区间含零，选点与少训练seed的限制仍在。全部rollout、检索、标签/provenance处理、两loss归一与训练回归均付费；机会或掩码不可靠时保原uniform outcome、可信过程监督和独立任务检查，不让词面命中或守恒量批准正确credit。
<!-- source-family:SF-2026-ARXIV-2611-01643 -->

生成程序的终奖还可以把可执行资格放在视觉匹配之前，而不将一次成功退出当任务完成。[一条受限图表编辑训练分支](https://arxiv.org/html/2511.15266v1#Sx4.SSx3)部署输入只有原图和编辑指令，训练时另用目标程序/渲染对象作监督：格式可解析获得一项分数，候选程序在超时内完成才允许对象匹配项生效；按对象类型构造相似矩阵，经Hungarian一一匹配，以预测与参考对象数的较大者归一，再加权汇总进入组相对更新。文字内容、字体/字号与图形颜色/位置/形状分别读取，使“程序能跑”和“渲染接近目标”承担不同责任；原code/编辑示范的离线监督也不能冒作部署时可见的原程序。

匹配最优只针对声明对象和相似函数，不证明原图的数据关系、编辑意图或未改区域全保真；空对象域、距离转相似与全部type权重未绑定时，不补完整reward recipe。原公式与单独execution臂的消融口径仍不齐，阶段课程/同源数据和评价亦不支持净收益的唯一归因；格式分、执行率或部分文字指标还可反退，sandbox成功不认证真实OS隔离。图表/代码与编辑CoT制备、人审、两阶段全参SFT、所有候选执行/对象提取匹配、课程RL及原图/目标编辑独立回归都计费。对象、参考或执行环境资格不足时，保可信示范SFT、简单可执行判据与人工/原图验收，不由更高render reward批准完整语义、安全代码或跨任务普适提升。
<!-- source-family:SF-2025-ARXIV-2511-15266 -->

生成可执行 artifact 时，还可用真实交互的运行足迹提出 token 重权，而不只按文字阶段分段：在受控浏览器中执行动作，只有被 judge 判为成功的 interaction 才把 JavaScript call frame 的 source span 映回原响应；hash、字节偏移和 token 边界共同核准，未完整覆盖的 token 不申请这份 trace 信用。[WebCatalyst 的受限机制](https://arxiv.org/html/2611.05151v1#S3.SS3)再按 leaf-to-caller 深度衰减权重：整页 advantage 为正时增强成功足迹的正更新，为负时减弱其负更新，trace 外仍参加训练；全答归一只保平均 token advantage，不保参数梯度、clip 后目标或无偏因果信用。函数被调用不证明其整个 span 每句都执行或不可缺少，未触发逻辑、非 traceable action 与缺失代码也不能由空足迹宣布无用。

这份定位还受 reward 的资格限制：页面能 render 不代表连续交互、时序与核心循环已工作，错点/时机不合也不能一律归罪生成代码。原实验仅加 GUI judge 时功能分提高而审美分下降；用 reference 的单个高分截图施加视觉退化惩罚可缓解所测简化，却不证明所有状态保真或 reward hacking 被消除，参考与 judge 仍须独立验收。全部动作/浏览器时钟、trace 暂停与映射、reference 制备、多级 judging、训练和完整视觉/功能回归都付费，较少训练步不等更低净墙钟。交互支持、映射或质量—总费失配时，保 uniform outcome、可信 artifact tests 与独立使用验收，不由运行相关性或一张好图签发精确 credit、普遍收敛或安全发布。<!-- source-family:SF-2026-ARXIV-2611-05151 -->

二值 reward 下，组内成功比例也可以改变正负轨迹的相对幅度，而不是只在 ratio 上采用不同 clipping。一条[受限 advantage 分支](https://arxiv.org/html/2604.04894v1#S2)以本组成功率分别调制 positive 与 negative credit，用不同指数控制两侧；它改变的是更新信号配比，不把本组比例认证为题目真实难度，也不等于统一增加token entropy。固定指数与checkpoint选择属于recipe，简化理论未涵全部PPOclip，不能据此授任意reward/训练的熵方向或普遍稳定。Rollout、调参与独立质量/entropy/KL检查都计费；极端组、分布或质量失配时，保留原groupstd/对称advantage与已验符号相关clip，不由一个组的成功频率批准所有步骤正确或无偏更新。<!-- source-family:SF-2026-ARXIV-2604-04894 -->

Baseline 的比较人口还可以与尺度估计人口分开：保留同题 reward mean 作为中心，却以 batch 内相近 difficulty-proxy 桶的多题 rewards 共同估计 std。一条分支由视觉 patch 的谱 entropy 和生成序列 likelihood 分别提议 quartile buckets，再混合这两条 advantage 与原 GRPO；它改变 reward variance 的缩放，不授权跨题直接比较 raw reward，也不把 likelihood、length 或 encoder 谱视为校准的任务难度。Reward spec、同题采样、bucket population、ties、空桶和 zero variance 必须分别保护，不能因共享尺度就去掉数值稳定项。[受限视觉推理对照](https://arxiv.org/html/2602.21743v1)中 combined 平均较高，但 reasoning-only 在 MathVerse 反而更强；谱计算、额外 likelihood、分组与调参均计入总训练预算，未完整披露的 steps/seeds 不授通用稳定性或无偏目标。Proxy 漂移、桶退化或任务回归时，回退每题 std+delta、固定 scale 与普通 outcome GRPO，继续以独立任务结果验收。<!-- source-family:SF-2026-ARXIV-2602-21743 -->

多dataset的reward也可先按固定训练参照改变分布形状，再交给同题组标准化：以SFT预测在每个dataset–task上的四分位数设logistic中点/斜率，把median映到0.5。[MedGRPO的受限分支](https://arxiv.org/html/2512.06581v1#S3)因此保存的是参照人口与非线性reward变换，不是只把不同单位换到同一尺度。忽略稳定项的mean/std会抵消同组正仿射变换，所以原raw幅度大不自动证明支配gradient；logistic却会改尾部差距、多metric相加和组内相对advantage，有限去norm退步不能唯一叫median公平性。IQR/std为零、饱和、参照分布漂移与format失败仍须保护，乘0.4不是hard reject。全部SFT统计、每组rollout/semantic或judge、多任务混合与独立未优化任务回归都费，部分任务仍反退，平均提高不签全能力保留。尺度、评价者或净质量不合时，保原已校准reward/逐task分项、较弱变换与普通GRPO，不由median相同或归一化名称批准公平梯度、可靠专业判断和无遗忘。
<!-- source-family:SF-2025-ARXIV-2512-06581 -->

同题组全同分时，也可以借语义簇的历史reward矩提出另一份中心与尺度，而不是只放大当前零advantage。先冻结encoder与codebook，将prompt映到固定簇，读取更新前的EMA均值、二阶矩和有效mass，以SEM proxy控制它们与本题on-policy统计的混合；形成停止梯度的advantage并完成本批policy更新后，再写入本批历史。这个历史人口不是本题当前正确率，更不是critic或真值：first-seen簇退回纯本题统计，较好的数值分母也不保证分子非零或无偏。<!-- source-family:SF-2026-ARXIV-2606-28707 -->

因此encoder/codebook、reward/verifier与policy版本、历史时钟和先读后写次序须共同保存。固定权重混合可能反而更差，SEM只度量该统计proxy，不认证语义同质、校准不确定性或全任务稳定；[受限数学训练](https://arxiv.org/html/2606.28707v1#S3)仍有分任务反退。离线编码/聚类、历史驻留与同步、全部rollout/训练和独立新旧题回归都付费，较长回答亦须结算。簇支持、历史漂移或真实质量不合时，减弱或重置历史，保留本题baseline与fresh on-policy组，不由更多非零advantage批准更可靠答案或净降本。

多 reward 混合还可以先处理分布形状，再处理维度相关，而不把不同量纲的 raw 分数直接相加：在每个 prompt 的候选差额上，用全局 IQR 尺度压缩并映到 CDF normal scores，再只在共同出现的 reward 子空间估计 EMA 协方差、白化后聚合并归一。[RDPO 的受限训练](https://arxiv.org/html/2605.13641v1)支持把尺度与相关性作为不同统计责任，却不使 decorrelation 等同独立、真值或原偏好方向不变；白化后的等权也重新定义了聚合方向。另一条采用逐项线性标准化的白化聚合分支，也可能反转原奖励的偏好：[WASPO的受限推导与反例](https://arxiv.org/html/2611.02609v1)在固定尺度、相关矩阵和最终batch scale的理想序列score-function下，实际原奖励权重为`D^-1 Σ^-1/2 w`；对未截谱、正定的两个标准化reward，若`a≥b>0`且`ρ>2ab/(a²+b²)`，轻权项会变成负权，最后再归一也不消除这个方向。这项线性推导不是前述CDF非线性目标的全局等价。因而应检查实际被求逆/截谱矩阵所给的权重与逐项结果，而不把正配置系数、去相关或总reward上升当作保留偏好；高相关尚不必collapse，关键还在policy能否低成本降低被反转项。Ties、全相同分数、IQR为零、CDF端点和奇异协方差的数值保护仍须独立声明，不能照抄为闭合的通用 recipe。额外评分、分布估计、协方差状态、白化与完整 rollout/训练均付费，两步组合的部分任务反而低于单步处理或基线，不授普遍多目标改进。人口、数值或任务质量失配时，保留已校准单reward、固定尺度/权重与普通 GRPO，不让较高去相关统计量替最终质量验收。<!-- source-family:SF-2026-ARXIV-2605-13641 -->
<!-- source-family:SF-2026-ARXIV-2611-02609 -->

效率目标还可以先声明资格，再决定它与正确性在哪个人口里比较。保留全组的 accuracy advantage，只在本组已正确且至少两个样本的集合内，用工具调用代价单独构造 efficiency advantage，再将两份 clipped loss 加权；正确样本不足时关闭效率支路，不把错误且省工具的回答当好策略。[受限工具训练](https://arxiv.org/html/2604.08545v1)采用这条统计分责，但两份 loss 仍更新同一 θ，独立归一不等梯度正交，也不保证下一轮准确率不降；较强效率权重确有任务反退。组资格、reward/verifier、tool-cost 定义与权重应和 rollout 共同保存，筛选、工具执行、两路评分与训练全计费；质量或人口退化时回到 outcome-only、降低效率权重或保留必要工具，不由调用次数减少认证全部 token、延迟或安全收益。<!-- source-family:SF-2026-ARXIV-2604-08545 -->

多目标也可先用标量奖励取得可用策略，再改变同组候选的排序资格，而不始终固定加权和：先按是否被另一候选逐目标支配分层，让层级主导 advantage，同层再以有界的标量分数细分。[受限工具训练分支](https://arxiv.org/html/2606.16111v1#S3)将这种顺序偏好与第一阶段分开；训练 archive 中成功轨迹的最少调用数，只是该人口的观察参照，不是任务的全局必要工具数。Hypervolume 的变化若仅调节标量更新倍率，也不能称已经学会各目标的权重向量。非支配只相对给定候选、目标和尺度成立，不保证下一次更新每项改善或全局 Pareto 收敛；缺成功参照、同层退化和工具成本失真仍要另验。Archive、参考点、两阶段训练、全部工具/rollout 与独立质量回归都付费；排序人口、任务质量或净成本失配时，保留已校准的标量奖励、正确子集效率分支或 outcome-only，不由更少调用替完整时延与可靠性签字。

<!-- source-family:SF-2026-ARXIV-2606-16111 -->

历史成功参照还可直接限定工具成本奖励，而不把每次少调用都当好事：按题保已正确轨迹观察到的最少call数n，当前F1过门后才奖励未超出n的调用，超出则指数衰减；n只是已采支持，不是全局必要工具数，也不证明该题可零工具回答。[LightSearcher的受限分支](https://arxiv.org/html/2512.06653v1#S4)另从高/低reward轨迹归纳经验，把全部经验与few-shot送入训练prompt，后期推理可撤去经验；训练消费者与在线memory不是同一权限。移除成本项会提高部分质量却增加calls，移除经验可更少calls但质量更差，必须保这份Pareto取舍；错误回答少搜索不等知道答案。经验抽取、所有检索/rollout与训练均费，call/time/token有限平均不签等质量全生命周期净省；参照漂移、经验或任务支持不足时，保可信outcome、原工具预算与独立证据核验，不由自总结和历史最少值批准充分搜索或安全答案。
<!-- source-family:SF-2025-ARXIV-2512-06653 -->

多项质量约束可以再把反馈时钟显式化：任务 reward 保留原人口，consistency/semantic judge 只在正确回答上计算，bbox reward 只在有标注的数据上计算；各信号分别归一后混合 advantage，再根据适用 batch 的阈值缺口调整有上限的 λ。[FGRPO 的受限训练](https://arxiv.org/html/2604.08476v1)支持这条人口、尺度与 dual feedback 分责，却不保证原期望约束被严格实现：同组常量经过独立中心化仍无 advantage，masked population 与不同 std 又改变目标，有限 clipped λ 不是每条样本的 hard gate。Judge 的文本一致或图像判分也不是内部 faithful truth，固定 λ 在部分指标更好。Judge、mask、threshold、空人口/零方差处理、feedback revision 与完整训练费用须分开验收；信号失准、阈值未达或任务回归时，冻结/降低 λ、保留 outcome-only 和独立 grounding 检查，不以更低平均矛盾率批准每条推理或真实执行。<!-- source-family:SF-2026-ARXIV-2604-08476 -->

训练已知可接受答案不止一个时，集合反馈还可以按监督支持切换，而不强迫每题只交一份答案：先输出有限的解释—答案候选，以一对一匹配防止同一gold被多次重复计功；多gold侧奖励覆盖，只有一份标注答案时则更强调候选precision。[受限歧义训练分支](https://arxiv.org/html/2511.10453v1)使用的是训练gold集合大小，不是部署已识别的真实用户意图；同数据库执行结果或文字F1相同，也不证明解释相同、语义忠实或行动获授权。Reward只核答案时，解释仍是未独立认证的候选说明，多答案高recall亦可能伴更多错答。应共同保存gold及其完备假设、匹配/等价判据、输出上限、实际训练采样与reward归约，分别验覆盖、precision、解释相容及正常单解请求，不能由声称的采样比例替实际人口对账。所有标注/数据库核验、重采与失败rollout、候选解释/答案生成和独立任务回归均计费；gold稀缺、错答或澄清效用不合时，保单份可信答案、明确Unknown或向用户澄清，不由集合匹配、一次长生成和可读解释批准意图完备、无幻觉或净省交互。

<!-- source-family:SF-2025-ARXIV-2511-10453 -->

证据 reward 还应明确它实际核验的对象，而不让“grounding”名称替代判据。视频回答可先以显式 tags 提出参与者 ID，再将预测与标注 ID 集合的 precision 乘 (1+recall)，与答案和格式奖励共同训练：[受限人物关系训练](https://arxiv.org/html/2605.15764v1)由此把参与者人口从 answer-only 中分离，但集合不含关系方向、谓词、时段或内部 attention；提对人而写错事件仍可得该项满分。Tracker、gaze/gesture 与模型生成 QA 也不是独立真值，局部人工有效性抽查不能扩成全数据正确。结构与 ID reward 同时加入的对照不唯一识别各自收益，部分任务反退；文字 ID 重映射只排除所测复制捷径，不排全部 reward gaming。应绑定原视频/匿名 ID、tags、标注与 reward 版本，另验关系、时间与答案；标注、两阶段训练、rollouts、人审和独立核验全计费。人口或行为回归时保留 outcome-only、已校验样本与独立视频证据，不由集合一致批准真实身份、私密心态或高风险行动。<!-- source-family:SF-2026-ARXIV-2605-15764 -->

时间位置还可成为逐步反馈的对象，而不只奖励提到了哪些人或最终答对：让每个clue step声明一个interval，以它与标注证据区间的最大temporal IoU构造局部信号，再把组内所有有效step另作归一；think tokens同时读取global outcome与step信号，answer tokens只读取global信号。[受限时间定位分支](https://arxiv.org/html/2607.05089v1#S4)因此区别于奖励文字内容或由受限视图重新答题，但teacher按Q-A关联产生的span仍可能漏证，位置重叠不证明文字结论有支持、模型真正使用了该帧或过程因果faithful。Max针对单步匹配一个事件，不要求它覆盖全部标注；对binary/mean的局部优势也不是防止一切reward gaming，变长step/token的总信用还须另验。两阶段的数据、过程权重与上下文预算同时变化，控制结果不能替所有单项归因；teacher切片标注、全部视频读取和两阶段rollout/训练均付费。长视频稀疏采帧后密集描述还会生成很长文本，支持或净质量不足时保可信span、固定帧与原outcome核验，不以更好IoU批准真实推理或端到端省算。
<!-- source-family:SF-2026-ARXIV-2607-05089 -->

时间支持也可以按trace中的claim与reference配对，再用think与final一致门调辅助奖励，而不直接给每个clue做IoU信用。[VideoR2的受限TAR分支](https://arxiv.org/html/2511.23478v1)先由模型抽timestamp claims，以时间差与embedding阈值作近似匹配；reference可漏真事件，未匹配不等假。所印最大cardinality与实际按pred顺序挑unused reference的greedy并不等价，可能少配且顺序敏感，不补精确最大匹配recipe。训练gate只核think-final一致，错误但一致仍可开门，不能借报告中仅final-correct子集的TAC认证所有辅助奖仅正确开启；VAS judge又无video，只评文字声称，具体幻觉也可能高分。须分别验语言自洽、参考时间支持与真实原帧/答案，正确率与这些proxy已有取舍，judge相关不等truth校准。Teacher见gold造trace、采帧/字幕变化、80B解析与gate、embedding/匹配、全部rollout/训练/阈值搜索和独立旧能力回归全费，active参数不省全judge驻留。解析、支持或质量预算不合时，保可信outcome、原video回读与较弱或关闭辅助项，不由高TAC/VAS批准causal grounding、过程忠实与净省。
<!-- source-family:SF-2025-ARXIV-2511-23478 -->

多源回答的奖励还可以把“漏掉来源主题”与“摘要引入来源外主题”分成两个方向：先从各来源和生成摘要分别提取短topic phrases，以embedding相似矩阵计算每个来源topic到摘要topic的最佳匹配均值，以及反向的最佳匹配均值，再取调和均值、逐来源平均。这改变的是内容选择的soft测量对象，不是逐事实蕴含：多对一max可能让泛化词同时匹配多个主题，抽取器漏项或同错也会进入奖励。[有限多文档训练](https://arxiv.org/html/2509.09852v1)将其与长度信号加权后用于组相对更新，但两个方向平衡不等所有指标支配，逆标准差权重/validation选择也不提供事实校准。来源topic可离线缓存，生成摘要仍要提取和判分，teacher、全部rollout、embedding匹配、调参与独立质量检查均付费；topic对齐judge不能代替事实和来源冲突验收。抽取/匹配失准或事实质量退步时，应降低该代理、保留可信参考或outcome信号并独立检查原文，不由较高主题相似度批准正确性或净省费。

<!-- source-family:SF-2025-ARXIV-2509-09852 -->

正确轨迹的长度还可以作为训练预算的有限探测信号，但采样到的最短长度只是当前模型、prompt、采样和verifier条件下的观测值，不是完成任务的固有必要长度。错答案赋一个长度上限后反复取最小，即使所有样本都错也会收敛；有限正确样本的最小值不能认证新的policy或其他表示路径的下界。一个受限分支从当前group是否已经出现较短的正确回答选择粗截断档位，并在advantage前过滤全零/全一组；它改变的是预算和有效训练人口，而不是获得在线正确性oracle。探测/弃样仍付费，样本最小与截断后的最终正确率要分验，不能由输出更短证明必要推理均保留。<!-- source-family:SF-2026-ARXIV-2603-17449 -->

[有限截断训练对照](https://arxiv.org/html/2603.17449v1)仍按同题reward mean居中，却把归一化分母改为整个batch的reward标准差；非退化二值组的总advantage平方因此按本组方差与batch方差之比缩放，而非每组固定同一能量。共享尺度并不认证梯度稳定或无偏，零batch方差/无保留组须有退路，筛组和截断也会改变训练人口。实验存在任务和难度切片反退，有限最短路径估计器的无偏/普遍下界不采用；更多探测、完整rollout、验证、调参和训练均计费，不把token/IPT收益当全链时延。Verifier或预算信号失配、质量回归时，保留普通outcome GRPO、每题或已校准分桶尺度和更宽的rollout预算，以独立答案质量、人口覆盖与全费验收。<!-- source-family:SF-2026-ARXIV-2603-17449 -->

轨迹预算也可由内部状态变化提出，而不只看已生成长度：在训练中以belief偏离或变化的proxy选择保留前缀/截断位置，尝试减少末段漂移对信用的污染。[受限belief截断分支](https://arxiv.org/html/2510.12264v1#S3)的停止信号不是正确性标签，内部停滞也不自动满足理想latent模型的吸收域条件；不同任务里集合收缩、judge-unknown或oracle向量相似又是不同信息权限。Sensor/参考状态、任务与policy版本、实际保留前缀、terminal verifier、mask和归一化须共同保存；截断后的答案从何取得、如何给终奖或bootstrap未闭时，不据此给出可执行训练配方，更不能让训练oracle变成部署自知。随机截断亦可改善、较强阈值也会退，不能把全部收益唯一归于belief机制。全部原轨迹生成、状态测量/奖励、被丢后缀、选参和独立质量回归均付费；信号、信用或净质量失配时，保完整rollout、明确的长度buffer/原outcome训练，不由短前缀或理论势函数批准必要推理全保、无偏更新和通用token节省。

<!-- source-family:SF-2025-ARXIV-2510-12264 -->

轨迹已经完整生成并取得terminal reward后，也可以只随机保留前缀参加本轮梯度计算，而不把短前缀当成另一条已完成答案。令ξ_t为位置t实际被保留的正inclusion probability，先冻结它，再将保留位置的原loss乘1/ξ_t；在自回归prefix可见性不变、沿用原loss与完整更新归一化时，[PS-PPO的受限分支](https://arxiv.org/html/2606.29758v1#S3)由此只在给定这批完整轨迹时，保持对cutoff随机性的原loss/梯度期望。这不修复原PPO/GRPO的代理偏差，也不保证后续Adam轨迹相同；ξ只是截断分布的包含率，不是答案正确概率。输出head norm、mean-field与reward uncertainty只提出预算，近似协方差或小ξ仍可增方差，不能由少backprop token批准最优采样。完整rollout/reward、概率拟合、抽样和独立质量回归都计费，所报update-stage节省不含已付生成；实际裁掉forward后缀还须与仅mask loss分开。支持、归一化、质量或净预算失配时，保完整update或已验长度预算，不用局部无偏替端到端RL净提速签字。<!-- source-family:SF-2026-ARXIV-2606-29758 -->

有可核答案时，还可先验证一个前缀是否真的能够结束思考，再用合成编辑改变训练偏好：从首次抽出正确答案的位置继续寻找能生成合法final-answer closure的边界，保此前缀、删后thinking并重生content；新content也过验才将edit与原回答放进扩展组，否则保原copy。[受限DRE分支](https://arxiv.org/html/2606.17890v1#S3)偏好通过验证的edit，不证明所有边界后的词本来都冗余；原错误而edit正确时，还同时修了correctness。为免原分支较低信用直接作用于共享prefix，可只mask其prefix loss，但edited分支和共享参数仍会更新，不授该prefix永久保真。合成suffix不是原behavior路径，保留old-policy ratio也不恢复真实importance law；GClip前向仍clip、反向以clip(r)/r直通，只是让选中饱和分支继续有信号，不是无偏on-policy或PPO trustregion保证。原4条加4edit/copy不等8独立rollout，closure/验证/重生、全部训练和独立质量回归均付费；选checkpoint、clip bounds与completed-sample评价亦未全配平，少thinking仍可伴任务退步。Verifier、边界或预算不合时，保完整原rollout、普通sequence credit和较宽输出预算，不由通过closure或更短thinking批准必要推理全保及服务净加速。<!-- source-family:SF-2026-ARXIV-2606-17890 -->

长度预算也可先用于构造训练起点，再恢复完整推理模式，而不是始终用同一截断规则。一个[受限初始化分支](https://arxiv.org/html/2509.26226v1#S3)先在assistant前缀填入空think区间，让蒸馏推理模型在较短answer空间接受可验证奖励，随后再接正常thinking模式的长输出训练。空标签没有删除模型的内部计算，answer中仍可展开推导；前后模板改变了条件分布，生成和更新的概率都须绑定实际输入，不能把短模式成功当长模式已经保持。它用阶段化探索与额外初始化换取有限预算下的局部收益，需计全部阶段、正常/短模式质量回归和长度配置，不能以少生成token代替全流程GPU小时或推理能力上限。模板或任务质量失配时，保留直接长模式训练与已校准输出预算，不强制所有模型先经历短模式。

<!-- source-family:SF-2025-ARXIV-2509-26226 -->

同一问题也未必意味着同一比较人口。同一 speech/text policy 若对文本输入只给 correctness/format reward，对语音输入还给与当前正确文本回答的表征、输出相似性奖励，跨模态共用一个均值会把奖励定义与基线能力差异混进 advantage。一个条件分支仍联合采样，却分别以 speech 和 text 子组均值中心化；语音分支只从本组已正确的文本 completion 选择参考，没有正确文本时关闭相似性项、回到 base reward。这里的参考随当前 policy 移动，不是固定 teacher，也不把语音低于文本基线本身当成应受惩罚的动作。<!-- source-family:SF-2026-ARXIV-2601-05543 -->

这种分组增加正确参考筛选、hidden-state 保存和 embedding 打分成本，并减少每个子组的有效样本数；相似性仍可能奖励风格而非真实推理。受测 7B 语音模型、合成 TTS QA、冻结 encoder/projector 的对照只支持这一训练分支，不证明语音识别误差已消失或内部 reasoning 已被因果对齐。Modality Recovery Rate 的分母还是原始文本 backbone，不是更新后文本 policy；即使超过 100%，也不能据此宣称两模态当前能力完全相等。没有可靠正确文本参考、子组退化为常量或额外成本不合算时，保留独立任务 reward 与普通 outcome GRPO。

比较条件也可以来自同题已经采到的回答，而不只来自输入模态或预先声明的推理模式：按长度或生成entropy排序分成两组后，一份优势减本组平均reward，另一份减另一组平均reward，再混合两种比较。这会分别改变组内回答的相对信用和组间趋势的权重，不是发现了新的正确性证据；两组等大、内外项各半时，恰好回到不含标准差归一的整组均值基线。[受限条件分组对照](https://arxiv.org/html/2509.23962v1#S4)支持把比较人口与混合系数纳入目标身份，不证明entropy或长度具有固定因果方向；另给长组降权时，更已加入显式预算偏好。平衡分组是便于控制未知组比例的一种选择，不是所有固定比例下唯一更强的优势或最优梯度保证。排序、全部rollouts、系数与schedule搜索、上下文扩展和质量回归都付费，少输出token仍可能伴任务准确率下降；条件退化、分组漂移或净收益不合时，应保留可信outcome、原同题基线与固定预算，不由更明显的组间差异批准通用推理或净降费。

<!-- source-family:SF-2025-ARXIV-2509-23962 -->

按已生成轨迹的搜索次数分层时，还须分清“组内相对信用”与“是否更常选择这个结构”。若每组只减本组均值并除本组std，population信号只保留组内reward变化，会去掉不同组平均回报所驱动的结构选择；当policy只改变各组概率、组内均值固定时，这份local信号可为零，而原期望reward仍有非零梯度。[Stratified GRPO的受限分支](https://arxiv.org/html/2510.06214v1#S2)因此改变学习对象，组内mean0/unit variance不等原任务梯度无偏，advantage值方差更小也不保证score加权梯度方差更小。把local与global信号混合可恢复部分组间偏好，却不再保持纯local零均值；分层规则、实际prompt人口、组大小/std、epsilon和混合系数须随rollout与learner保存。单例/常量组、同组selfmean/随机std与随参数移动的分组边界另有条件，未闭时不补统一无偏recipe。全部检索/rollout、分组、learner与独立任务/搜索质量验收均费；更多搜索或稳定训练reward不自行认证真实信息增益。结构、统计或净质量不合时，保普通同题GRPO、固定budget/分组对照与可信outcome，不由peer公平措辞授最优探索、真实执行与安全。

<!-- source-family:SF-2025-ARXIV-2510-06214 -->

若return经过另一个actor才产生，先限制谁能改变轨迹，再讨论组内credit，会比把同一终局分数复制到每个中间建议更明确。一条训练分支冻结actor，每条轨迹只允许一个thinker输出介入，再用后续任务表现或里程碑评分更新thinker；这让训练单元成为‘当前历史下的一份建议及其consumer rollout’，却不把reward变成环境隐规则的真值。[TTExplore v1 §3.1–3.2/§4.6–4.8](https://arxiv.org/html/2605.24828v1)的强模型前缀/里程碑与弱模型rollout均是额外条件，单节点与多节点对照同时改调用条件，不能识别节点数的唯一因果。训练单节点也不决定部署频率：每六步调用是固定规则，不是学会的stuck detector，更频繁调用还可能更贵且更差。教师、完整actor rollout、过程评分、thinker训练与部署调用都计费；固定consumer或状态支持改变、奖励失配时，保普通outcome训练、较少/无thinker调用与独立任务验收，不由一个隔离的credit接口签发无偏归因、通用探索或真实控制保证。<!-- source-family:SF-2026-ARXIV-2605-24828 -->

多智能体训练还可同时使用两种不同人口的基线：每轮从同一状态重采若干推理与动作，用对手相邻轮的自述字段和主轨迹实际行动评分，在该微组内归一；长期return则按角色的训练batch中心化，再混合两种信号。对手CoT是训练期特权文本，不是其真实心理，也不自动在部署可见；各候选没有继续各自未来，却共用主轨迹对手的后续行动，因此匹配分不是这些动作的反事实价值。这个设计换来更密的训练proposal，不获得无偏advantage、普遍减方差或保持均衡的保证。额外重采、judge与多轮训练均付费，有限游戏与行动顺序也存在反退；微组常量、对手/角色变化或终局质量回归时，须明确零方差处理并保留原outcome训练、固定评测对手与独立行为验收，不把更高CoT匹配当战略正确性。<!-- source-family:SF-2026-ARXIV-2605-04906 -->

合作多角色轨迹还可把比较组固定在当前观察，而不把同一问题的整条独立rollout强行合组：每个环境、角色和turn从同一实际history采若干动作，在这份候选内归一advantage、保存全组，再执行最高reward候选以继续主轨迹。[AT-GRPO的受限分支](https://arxiv.org/html/2510.11062v1#S4)由此区分候选更新人口与实际访问的后继状态；仅有相同role/turn标签或hash键，并不证明来自相同prompt/behavior policy。团队与局部reward的相加也不产生独立反事实信用，贪心续接会改变未来观察分布。角色专化在部分任务有益，共享policy在另一些任务仍更好；single-agent与multi-agent的轮次和工具条件不同，不能将全部增益归为协作或同预算训练。所有分支评分/工具执行、未选候选、多模型驻留与训练回归都计费；观察身份、组信号或净质量失配时，保留普通同prompt采样、共享policy和可信outcome，不以更多角色或较高终局分批准无偏更新及执行安全。

<!-- source-family:SF-2025-ARXIV-2510-11062 -->


当训练能读真实 physical state 而部署只能读视觉/工具回执时，还可用 training-only critic 提出局部信用：排除 call counter 与 LM hidden，在同一 request-index `t` 比较 `V(s_next,t)−V(s,t)`，先由上一 round 的 critic 产生 credit，再拟合新 critic，另与同 initial-state 的 outcome 组信号组合。[CaPtain 的受限分支](https://arxiv.org/html/2610.40799v1)把特权价值预测、请求进度与组相对回报分开，不让当前拟合结果倒填自己本轮的监督。

价值 AUC 高也不等请求 credit 正确；感知的即时状态差小，仍可经后续 GAE 获信用，加入 counter 还可能提高预测却污染感知归因。复合 reward、request/action 成本与 early-cut 共同改变结果，不能把总增益唯一归 critic，采样重权也不授全 trajectory 精确无偏。全部感知、critic 制备/更新、控制分支、模拟与旧任务回归均计费；特权状态、credit 或终止人口不合时，保可信终局 outcome、原组比较与明确观测权限，不由模拟成功或适配后实机展示批准低层通用可靠性。<!-- source-family:SF-2026-ARXIV-2610-40799 -->

也可以先采完同题的完整轨迹，再按局部转移重分配已有信用，而不重新采每个状态的反事实分支。把表示相同前状态、动作与后状态的边合并，对落在同一边上的原trajectory advantage取均值，分歧边仍保原值；[SALT的受限分支](https://arxiv.org/html/2510.20022v1#S3)由此把终局分数广播改为经验转移上的信用平滑。这里的state若只是最近h步action-observation，或由embedding相似阈值决定，合边就不证明实际环境相同、未来可交换或该动作的因果价值；须保存prompt、policy版本、完整轨迹身份、局部表示与合并规则，避免近邻键掩盖不同历史。较短history会过合并，较长history可退回原轨迹，小group及部分任务也会反退，不能由图结构授无偏或普遍增益。全部rollout、embedding、合图、调参与训练回归仍付费，局部组件耗时不是全链免费；等价关系、组信号或净质量不稳时，保原trajectory credit、可信outcome与未合并对照，不把更细的信用标签当成额外过程真值。

<!-- source-family:SF-2025-ARXIV-2510-20022 -->

比较人口还可以落在同一个 episode 的同角色参与者上，而不是同题的独立候选或跨 episode 的角色 batch。[一条受限共同演化分支](https://arxiv.org/html/2510.01586v1#S4.SS3)让 attacker 与 defender 各用本角色全部 agent 的回报均值作公共 baseline，再更新各自 policy；这种组包含自身，且成员通过消息互相影响，不能仅凭减均值就继承 action-independent baseline 的无偏或最低方差保证。同角色回报全部相等时相对项全零，组仅一人也恒零；共同成功、共同失败与没有学习价值不能混称。独立且他人回报与本 agent score 无关时，自包含均值会把期望 score-gradient 缩为原来的 1−1/n；真实交互不自动满足这个前提。角色、episode、对手版本、局部与最终 reward、组成员及权重时钟因此须一起保存，最终 benign 也不能覆盖中间 unsafe。原 warm-up、对手生成、各角色交互与 judge、训练及独立效用/安全回归全部付费；群组退化、对手漂移或测量失配时，保留固定对手、经核的个体/episode outcome 与明确采样组，不把取消外部 guard 或较低最终 ASR 当作运行安全和零额外费用的证明。
<!-- source-family:SF-2025-ARXIV-2510-01586 -->

当一题还允许多种显式 reasoning mode 时，普通自由采样可能很快只剩当前得分较高的 mode，使另一分支失去探索机会。一条替代分支先强制每个 mode 取得相同数量的 rollouts，再把“本 mode 内哪个回答更好”与“这个 mode 相对另一 mode 的平均收益如何”分开归因；前者给 response credit，后者给 mode-selector 的探索信号，而不是把 subgroup baseline 本身当成 selector 已学会选择。模式 prefix、采样人口和 selector 参数属于不同接口，必须联合核实际优化实现；不能仅由 intra/inter 项相加就宣称得到无偏 joint-loss，合成 persona 或 attention 图也不证明真实推理身份。受限[双模式训练对照](https://arxiv.org/html/2601.08679v1)只支持这种探索/credit 分工，NoPersona 分支在部分测试仍更强；均衡采样额外生成、teacher 合成与标签核验都计入完整训练预算。Prefix 失配、某 mode 奖励退化或额外成本不合算时，保留普通同题 rollout 与独立任务 reward，按真实任务结果验收。<!-- source-family:SF-2026-ARXIV-2601-08679 -->


路由信用也可来自同 task 的多个 continuation 对照，而不只比较 mode 均值：对一个 anchor 分别去 skill、减候选数和去 prior，将三份差额经 dead-zone/scale-clip 只给 anchor 的 routing tokens；execution GRPO 则只在 anchor 与 ordinary rollouts 上构组。[TalentRL 的受限接口](https://arxiv.org/html/2610.41143v1)使选路信号与执行人口分责，control 不进 execution 组并不等其 input、KL、分母处理和完整 rollout 零成本。

同 task 不能自动匹配环境随机性或给出因果/无偏 credit；library、guidance、检索和增强 SFT 同时改变时，榜差也不唯一归新路由奖。技能/teacher数据、全部 control continuation、检索、训练与独立交互回归都计费，部分任务仍可弱于原技能方案。对照、路由或净质量失配时，保普通同题 outcome、固定技能/无 prior 与独立任务验收，不让 rationale 或 talent 分布替真实执行正确性签字。<!-- source-family:SF-2026-ARXIV-2610-41143 -->

多目标 reward 也可以保留偏序，而不先加权成单一分数：一条受限生成训练分支对同题组求原 reward 的 non-dominated front 给正 credit，对取反 reward 再求 non-dominated front 给负 credit，中间样本置零，并让归一化消费 front 的人口大小。[必要 Pareto 对照](https://arxiv.org/html/2604.24171v1)提供这种更新接口，但负 front 不等于“被所有其他样本支配”；并列或两 front 交叠的处理未闭合，不能照录为所有组都完整定义的 gradient recipe。OCR reward 的 ECDF 分档和手设阶段配比另付难度评估与课程成本，部分偏好指标低于 GRPO，不授普遍 Pareto 最优或稳健。Rollout、多个 evaluator、分组与调参全计费；front 退化、reward 不可信或质量回归时，保留显式加权 scalar reward、普通组内标准化与独立多目标验收，不由偏序排名批准事实或正确性。<!-- source-family:SF-2026-ARXIV-2604-24171 -->

## 零差分组：补采、复用与准入各改变什么

三样本例子中的全同组没有相对任务信号，但“本批没有差分”不等于“这道题永久不可学”。可以改变下一批预算、补充支持或暂缓更新；这些选择分别改变采样人口、reward 或实际 loss 支持，不能互相替代。

任务之间的采样预算还可依据跨步历史改变，而不把本轮全错永久当作无用题：一条[受限成功率分支](https://arxiv.org/html/2511.13091v1#S5)平滑每个任务近期成功率，据此重采样，并保留每任务至少一份曝光；随后只从成功轨迹制备更新，让其中各步骤共享由任务成功率调制的优势。前者改变训练人口，后者改变信用支持，二者都不把经验成功率变成真实难度或逐动作因果价值；另用参考动作匹配构造的 step augmentation 也不是环境重新执行后的正确性标签。原 GUI 任务对照中的评价包含训练任务，组件消融支持局部分配取舍，却不能批准严格持出泛化；所报训练步时亦未胜全部近似对照。应共同保存任务/policy身份、平滑统计与保底曝光、成功筛选及参考动作来源，核验独立无提示任务质量，并计入失败采样、增强和全部训练费用。统计过时、成功支持不足或质量/净预算不合时，保留普通组内优势、随机覆盖及可信原轨迹，不由只训成功或较少重推批准无偏信用和端到端加速。
<!-- source-family:SF-2025-ARXIV-2511-13091 -->

丢弃全错组不是利用失败样本的唯一选择：即使verifier给每条相同的零分，旧policy对这些回答的置信仍可能不同，可以按置信重标错误奖励，再在组内形成相对辅助信号。[LENS的受限v1](https://arxiv.org/html/2510.08696v1)从给定题目difficulty下的reward-model likelihood推导这一方向，但落地把序列概率改成长度归一的几何均值，并用组样本估计difficulty、给分母加下界；全负组只demean且降低总权重。这些选择不再由原MLE关系自动获得无偏策略梯度或正确探索保证，等置信时也仍无差分，verifier错误会被放大。两类数学模型的两seed及仅负组消融支持局部收益，全配方也未在各pass@k都优于仅负组方案；全部rollout、概率求值、difficulty与权重调参和独立正确性回归仍付费。失败信号或质量不可信时，保留普通GRPO、可信过程监督或有界mixed-group补采，不把“利用了全错组”认证成奖励单调或更省总预算。

<!-- source-family:SF-2025-ARXIV-2510-08696 -->

同一题的采样组还可决定拒答 reward 的身份，而不只用来中心化分数：若依参考答案核验至少一条正确，就奖励正确、惩罚错答和拒答；否则奖励拒答、惩罚错答。它估计的是给定模型与采样预算的可达性，不是真实知识边界。[受限两阶段分支](https://arxiv.org/html/2604.22779v1)先混合 binary reward 与此条件 reward 以保留探索，再转为全部条件 reward；组过小可误判不可答，过易数据又可能缺拒答学习信号，更多组样本不保证净收益。统一 task reward 无组内比较信号不等 KL 梯度也为零，较少错误也可能伴更少正确回答。Gold/judge、rollout、两阶段调参和独立 yield/abstention 评价均付费；标签、任务或阶段失配时回普通 binary/ternary reward、原policy与明确拒答评价，不由复合可靠性分数批准事实或安全。<!-- source-family:SF-2026-ARXIV-2604-22779 -->

等完整 rollout 后才丢掉零方差组，能依据真实 outcome 判断，却已经支付生成成本。一条条件分支先在不启用过滤的 warm-up 中，让小估计器学习当前 actor 的同题平均 reward 与 question perplexity；随后在生成前按估计排除过易或过难候选。它改变的是 rollout admission 时点，不是 GRPO 的实际 advantage 定义：平均 reward 预测不是组内中心化 advantage，接近端点也不能证明下一次随机 group 必定零方差。未披露或方向含糊的 ranking/threshold 不能自行补成可重放的精确 selector。<!-- source-family:SF-2026-ARXIV-2602-06375 -->

生成前拒绝会失去本来可能学会的样本，actor 移动又使估计器过时，因此需保留随机 coverage、被拒题目的定点 rollout checks 与普通全量 rollout 回退。受限作者实验中，过滤过强伴随质量退步，困难/容易题较少的语料收益也较弱；warm-up、BERT/PPL 更新与候选扫描都应计入成本，等 optimizer steps 不等生成 tokens 或总预算相同。局部 step time 接近 GRPO、低于过采样 DAPO，不能写成免费估计或任意 curriculum 的两倍加速；质量或代理校准失准时停止过滤，继续以真实组 reward 更新。

零方差还不应被永久写成题目标签：同一题在有限group里全对/全错，是给定policy和采样预算的一次观察，后来能力变化、漂移或仅重采样都可能重新产生差分。[受限query-recycling分支](https://arxiv.org/html/2606.10709v1#S3.SS4)因而将此前没有贡献更新的题保留在activepool，只有真正选入update的signal-bearing题才消费掉；有界过采样负责本轮多看多少，pool资格负责后续还可看谁，不能混作同一预算或在线难度真值。需保存pool/consumed身份、policy、group和实际消费记录，失败与过量未用rollout仍付费；匹配trajectory数不等tokens、工具调用或optimizer exposure相同。较多rescues不独立证明能力增长，固定pool也会逐渐失去信号，局部收益并非各任务单调。判分、人口或净预算失配时，保留原mixed-group补采、随机coverage与普通epoch计划，不由一次全零永久删题，也不由循环重试承诺无限有效学习。<!-- source-family:SF-2026-ARXIV-2606-10709 -->

预算也可在同一microbatch内部随真实outcome顺序分配，而不先给每题同样G：在一轮冻结policy下，把每题binary成功率当未知量，以Beta(1,1)起步，每新增一条rollout就更新该题成功/失败计数，下一次选哪题由剩余预算与belief共同决定。可针对组reward variance等明确proxy，离线以有限horizon value iteration求表，再在线查表分配；这和题目前过滤、跨轮query回收是不同控制轴。所谓optimal只针对这个固定prior、binary条件与选定proxy的小问题，不证明真实梯度效用、全局课程或policy泛化最优。<!-- source-family:SF-2026-ARXIV-2610-37429 -->

[受限Bayes分配](https://arxiv.org/html/2610.37429v1#S5.SS2)以B=4、N=16的小microbatch控制状态爆炸，预求解复杂度仍为`O(B N^(2B))`并支付CPU表制备费。改每题G也改变训练人口/权重，不能只凭同rollout数认证同tokens、同loss exposure或总费；U1选择还读测试表现、周期测试也须计入目标权限，不当独立终测。Belief只是一轮采样模型，不是掌握真值或已校准跨轮posterior，proxy无效、相关rollout或费用失配时保uniform分配、可信outcome与随机覆盖，不由更多非零variance批准净速和最优训练。

也可先为每题采少量 pilot rollouts，再一次分配剩余预算：只见二元成败时，接受率相同的两题仍可能产生不同尺度的已接受更新。[GVM v1 §3.3](https://arxiv.org/html/2505.02391v1#S3.SS3)把 pilot 接受率和已接受样本的梯度尺度或其代理并入分配权重，与对 binary outcome 逐次更新 Beta belief 不同。工程上，零命中时不能把没观测到的梯度写成零；估计无支持、代理失准或 actor 漂移时可回退均分，保留独立 coverage。这是使用边界，并非原实验的回退实现。重估、全部 rollouts、verifier 和实际更新都付费；有限数学任务下的步数或样本收敛不保证训练墙钟，也不证明代理测到真实无偏梯度。<!-- source-family:SF-2025-ARXIV-2505-02391 -->

跨步选择哪些题还可保留每题成功/失败状态，从Beta分布抽取成功率，按中间难度proxy排序选下一批，再对被选和未选题使用不同衰减时钟。[VADE的受限分支](https://arxiv.org/html/2511.18902v1#S3)用较快衰减被选题、较慢遗忘未选题协调反馈，却不是固定policy下的精确Bayes posterior或真实information gain；所用p(1-p)²峰在1/3，也不等有限group混合结果概率的1/2峰。状态、policy/verifier、抽样law、选择与双时钟应一起保存，非零advantage不保梯度有益，topB又改变训练人口，不继承原全库目标无偏。首次全库rollout初始化、每步全库扫描/排序仍收费，不能把复用历史叫无额外采样或端到端三倍加速；validation峰值与多次推断平均也不是相同总费的独立重训。全部初始化/衰减状态、被选及废弃生成、RL/reference/judge与独立新旧任务回归均计费；陈旧估计、覆盖或净质量不足时，保uniform fresh sampling、原mixed-group补采与有限状态重置，不由posterior名称或更高有效组率批准全局最优、无漂移和全部能力保持。<!-- source-family:SF-2025-ARXIV-2511-18902 -->

采样资格还可在题目之间共享，而不只逐题维护难度：由固定初始policy的表示建立任务层级，让一次新rollout更新leaf的信号估计，再聚合到父节点，影响随后沿层级挑选哪些题。[受限层级bandit分支](https://arxiv.org/html/2606.19750v1#S3)用组reward方差寻找有差分的训练人口，但方差、任务覆盖与目标能力效用是三份对象；共享统计不是给未测邻题写入真reward，staleness膨胀也不是已校准未知度。应保存建树policy/表示、采样与聚合状态、实际rollout和policy漂移，保留uniform coverage及独立质量回归；更多不确定题、重建树或更广覆盖未必改善任务，估计饱和时尤其不能自证探索充分。若target样本参与建树或utility，即使不直接训练这些题，也已改变课程设计权限，最终测试必须另行隔离。初始编码/CPU建树、warm-up、弃样/全部rollouts、状态更新/重建和目标选择均付费；层级、信号或预算失配时，保普通GRPO/随机采样、原activepool与明确development目标，不由较好有效组比例批准全部能力、最优课程或未触碰finaltest。 <!-- source-family:SF-2026-ARXIV-2606-19750 -->

当任务附着在可执行工具环境上时，采样单位还应包含工具、初始状态、转移与verifier，而不只是prompt文本。可将同环境的任务语义/工具结构与跨环境去除业务标识后的operation结构分成两类关系，让已有rollout的历史统计经邻居收缩估计传播，再与本任务history融合，提出下一批的组内reward方差代理。代理不是未测任务的真实reward；静态图、特征、history时钟与eligibility过滤也都属于课程状态。Coverage先约束环境/任务的既有曝光，exploitation再优先选择有差分的任务，两者共用环境quota和去冗余批构造，不能用最大方差代替环境覆盖，也不能以覆盖最多保证学习信号。<!-- source-family:SF-2026-ARXIV-2610-37609 -->

[固定环境池的受限对照](https://arxiv.org/html/2610.37609v1#S2)中，coverage-only与exploitation-only在所测下游任务均比混合调度差，支持上述分责，不证明每类图关系对每个任务都必要。2550任务/51环境、固定verifier和benchmark用户模拟器限定了结论；100次七步初始化分支只核采样代理，不能认证最终泛化或无漂移。前置LLM结构提取、相似度制备、全部rollout/判分、在线调度和训练均计费；所报4B/H100在线选择约占step2.3%不含完整前置费用，40步的分数不等端到端三倍加速。环境结构或history代理失准、曝光收窄或全费不合适时，保留随机覆盖、普通GRPO与独立任务回归，不由有差分和更广环境自签训练最优。

保留难题之外，还可改变它本轮的回答条件：把teacher正确解与student错误解压缩、匿名洗序后作为候选放进prompt，或只给错误候选及其压缩理由，让student重新生成response。[受限ZPPO分支](https://arxiv.org/html/2606.18216v1#S3)不把teacher文字直接作response标签，但prompt仍改变梯度条件；无正确候选的组也可借选项排除法，不能据此认证已学会共同错误的推理。Buffer只存原question，入池/毕业都用不带候选的plain rollout判断，不能让有提示的成功替原条件能力签字；有限八次采样的阈值也不是真实掌握概率。Plain、两类augmented prompt须保各自uid和groupbaseline，replay与augmentation是额外人口，不与原题混成一个advantage分母。教师失灵时一类候选可能不可构造，压缩与标签也需核验，不能先永久滤掉全错题再声称保留其学习机会。教师重采/压缩、额外rollout/replay、判分与innerupdates全付费，64 H100的局部overlap不免资源，作者wall仍高于GRPO；质量或预算失配时保原plain训练、无候选buffer和独立持出评价，不由response-level on-policy或局部audit批准原prompt无偏、无shortcut与普遍superadditive收益。<!-- source-family:SF-2026-ARXIV-2606-18216 -->

已经支付探测 rollout 时，还可改变被送入训练的 prompt 人口，而不改 advantage 定义：每题生成 K=16 条轨迹，分别统计 correctness 与 tool-call count 的组内标准差，再按两轴非支配 front/crowding 选择问题。工具次数差异可保留行为存在选择空间的组，却不是梯度方差或有用 reward differential 的证书；ET-Agent 的 reward 定义下，全错而格式正确的组即使 tool-count std 很大，reward 仍可全为零并留在两轴前沿。故该 selector 不能保证防 vanishing、工具最优或等预算收益，必须绑定 actor、工具与统计口径，并保留 ordinary outcome/uniform sampling 与随机覆盖。16 次探测、弃样、排序和后续训练均付费；局部 Pareto 消融与任务回归不足以把这条人口选择变成所有任务的默认策略。

<!-- source-family:SF-2026-ARXIV-2601-06860 -->

## 更新约束：正则、归约与 Clipping 是不同设计轴

前面决定谁参与比较、得到什么 advantage；现在固定这些对象，检查信号怎样进入参数更新。Reward 项停下、KL 项停下、样本被拒收和 optimizer 不再移动是四件不同的事。

首先要区分估计到的散度数值与实际反传的方向。设同一 prompt 下，采样策略为 $\pi_{\mathrm{old}}$、当前策略为 $\pi$、冻结参考为 $\pi_{\mathrm{ref}}$。在共同正支持的回答集合上，把某一回答在三者下的概率依次记作 `b、p、q`。这里看的采样惩罚是 `q/p − log(q/p) − 1`，不是任务项用的 `p/b`。当旧、新策略恰好重合时，按 `b = p` 加权求和，第一项和常数项相消，剩下的正是 $\mathrm{KL}(\pi\|\pi_{\mathrm{ref}})$。

反传却固定了采样权重 `b`。先对 `p` 求导，得到 `b × (1/p − q/p²)`，再代入 `b = p`，结果是 `1 − q/p`，而直接求上面那个 KL 的导数会得到 `1 + log(p/q)`。前者与 $\mathrm{KL}(\pi_{\mathrm{ref}}\|\pi)$ 的导数 `−q/p` 只差各坐标共有的 1；概率之和固定，所有允许的微小改变量相加为零，所以这项常数在概率单纯形上不起作用。两个实现即使在 rollout 起点报告相同的 KL 数值，只要估计器和求导方式不同，就不能按相同 β 推断相同约束。

[这一稳态分析](https://arxiv.org/html/2502.18548v1#S2.SS2)进一步说明为什么这一区别会影响策略：组内相对偏好取决于同组回答的分布，稳态须让这个由策略自己产生的偏好与参考惩罚同时平衡。分析在响应级分布、旧新策略重合且忽略 clipping 的条件下得到固定点；在大组极限且奖励标准差非零时，有效正则系数为 β 乘该策略下的奖励标准差。因此既不能把组归一化当成无影响的尺度换算，也不能把固定点当成有限组、同批多轮更新或逐 token 实现的收敛保证。实际比较须同时记录组统计、KL 估计器、采样版本和归约方式，再分别验证更新行为与任务质量。<!-- source-family:SF-2025-ARXIV-2502-18548 -->

Clipping 与 reference KL 还可能具有不同的停止条件。组仍参加更新，但 reward surrogate 已因 ratio 越界或零优势而不再更新时，独立放在 loss 外侧的 KL 仍可能推动参数；整组已被过滤则不属于这个情形。这不一定错误，却意味着“停止奖励更新”并不等于“停止该样本的全部更新”。一个替代分支将响应的 conditional KL 组内居中，再与归一化 reward 合成冻结的 joint coefficient，共同进入同一个 min/clip gate；不足两条或 centered reward 全零的组直接跳过。它改变的是正则与奖励共享的 gate，不是把 KL 删除，也不保证零和 coefficient 的神经网络梯度相消。[受限 v1 方法与消融](https://arxiv.org/html/2610.12161v1)支持这个局部差异。<!-- source-family:SF-2026-ARXIV-2610-12161 -->

共同 gate 也会使原本正 reward 的响应获得负 joint coefficient，并不等价于原 sequence-KL 梯度的无偏估计，不能授予每步 reward 上升、KL 下降或硬 trust region。全词表 KL 的数值计算另有成本：BF16 的小量差异可能需要 FP32 projection/reduction。作者 Qwen2.5-32B、数学训练、三 seed、按累计 GPU compute 对齐的证据只支持该条件分支；系数与 reduction 不同，不能按 β 数值比较正则强弱。需要独立限制 policy drift、或 joint coefficient 尚不稳定时，原独立 KL 仍有清楚职责。

正则也可以不与reward共享clip，而只在组相对优势为正的回答上启用reference惩罚，负侧reward更新仍保留。[这一受限选择性分支](https://arxiv.org/html/2510.04089v1#S3)改变的是正则作用的人口，不把“比本组平均好”变成绝对正确或高质量；筛组、保极值后再计算的正优势也不能继承原未筛人口的含义。所印点式惩罚与完整KL的关系依赖采样分布，旧policy采集、选择和正侧mask之后，不能仍把其均值当作当前全分布KL，更不能给负侧关闭惩罚就推断好行为不受影响：共享参数的一次更新仍可改变所有回答。逐轮改用上一checkpoint作reference，也只改变本轮锚点，不给相对最初base的累计漂移提供硬界。应共同冻结behavior/reference、完整组与筛选身份，分别看被惩罚与未惩罚人口、旧能力和最终任务质量；全部候选生成/执行、组合筛组、reference求值与多轮更新都计费，复用同一批分数或少留组成员不退前费。支持、筛选或漂移监测不可靠时，保原独立KL、较少复用和fresh完整组，不由局部消融、正优势名称或采集更新解耦批准无偏目标、完整trust region与普遍净速。

<!-- source-family:SF-2025-ARXIV-2510-04089 -->

奖励作用域与reference约束的位置还可以分别选择，而不要求整条response接受相同辅助压力：让过程质量代理乘上答案得分及一个平滑门，再只在答案tokens计算reference KL，整份reasoning和答案仍按组优势、ratio与clip更新。[A2GRPO的受限分支](https://arxiv.org/html/2511.22645v1)使用r_a+.3·sigmoid(12(r_a−.5))·r_a·s_t，因此不是只有完全答对才开启的二值门；s_t的语义相似、格式、长度与冗余分数也不认证过程忠实。Answer-only KL只移除reasoning位置的直接reference项，答案仍条件于reasoning prefix，共享参数仍耦合两者，不能称reasoning不受约束或已安全探索。额外teacher筛题、先前SFT及目标数据选择仍提供训练支持，有限消融也有随机子集或SFT-only更好的切片，不能把所有收益独归soft门或span选择。须共同保存答案/过程scorer、标签/筛选人口、span解析、behavior/reference版本和全部rollout费用，另验原答案与过程质量；奖励或旧能力失配时，保可信outcome、原完整KL或较弱辅助项及独立回归，不由更多可读推理批准真实因果与无损泛化。

<!-- source-family:SF-2025-ARXIV-2511-22645 -->

Reference 也可承载要主动避开的分布，但这会改变其职责。若 RL 正在放大只靠观察线索的 shortcut，可先用该类样本训练并冻结 bias policy，再在 reward surrogate 之外增加相对它的 KL repulsion；它不是约束漂移的 reference KL，也不是以错误答案为真值。所避开的分布必须具名，直接远离原 base 或任意强模型不具有同样含义。[受限视频推理对照](https://arxiv.org/html/2605.01324v1)中参考身份与 repulsion 强度都影响结果，强度过大还会抹去有用知识；因果语言不替代受控归因。额外 bias training、两分布评分和强度搜索均计费，shortcut 诊断不成立或 held-out 能力退步时，保留普通 KL 约束、数据修正与 outcome RL，不授通用去偏或稳定提升。<!-- source-family:SF-2026-ARXIV-2605-01324 -->

过程奖励还可由两层不同权限的模型生产：离线视觉teacher在视频、问题和已知正确答案下生成支持描述，文本judge再比较该描述与当前推理，只有答案本已正确且被判引用证据时增加reward。[Video-VER的受限分支](https://arxiv.org/html/2510.06077v1#S4)把训练证据与部署policy分离，却不让文字引用成为独立像素验证；原judge只见描述和trace，GT条件teacher也可能为答案事后编造依据。Binary判分不保证错误teacher必得零，题目条件caption胜过generic也不排语言线索或信息权限的混杂。更多frame、CoT或证据细化仍有任务反退，原采帧缺失更不能由奖励补回。全部离线teacher/答案制备、judge、SFT/rollout/reference、长度控制及独立原帧/事实和终局质量回归均付费，test不带teacher不等全费更低。证据、judge或净质量失配时，保原DA/短CoT、原视频密集回读与可信outcome，不由matching text或更长reasoning批准全事实grounding、因果推理或无幻觉。

<!-- source-family:SF-2025-ARXIV-2510-06077 -->

要让奖励核验的对象更接近模型选出的观察，还可以改变答案检查器的可见输入，而不先给每段视频标注支持关系：先由问题和稀疏均匀帧产生初始推理与时间区间，再从原视频区间内密集回读，供完整路径反思并回答；训练时另让同一 MLLM 只读问题和这批回读帧，不读初始或反思文字，把其答案与 gold 的匹配作为另一项 reward，与完整路径终答奖励共同进入组相对训练。[REVISOR 的受限分支](https://arxiv.org/html/2511.13026v1#S3)因此形成“片段提议—真实回读—限制视图再答—联合监督”的接口，区别于匹配 teacher 描述或只奖励调用发生；两个标量测量不等于两套独立模型或分段专属梯度，未披露的 mask、模型刷新和时间解析不能补成完整 recipe。

限制输入只排除指定文字通道，并不排除问题先验、字幕或同模型共同错误：问题本可闭卷回答时，任意片段也可能得正奖，加入无关帧的超集亦可答对，所以可答性不是片段必要性、最小性或因果使用证明。固定原基座 reader 的选片对照是局部功能评价，不是训练后整路径分数或时间定位真值；更少文字与波动的片段时长也不认证已找到最短充分证据。有限视频实验同时改变奖励刻度、数据来源与训练路径，部分任务随加权或加数据反退；相同单次输入上限不等稀疏与密集回读、额外 suff 前向和全部 rollout 等费。应绑定原视频/区间与采帧、各 reader 的可见输入和版本、gold 匹配及总奖归约，分别验 Q-only、移片段或错时段、独立视觉支持和最终答案；原标注、多次解码/编码、两轮文字与限制视图再答、全部训练/调权及回归均计费。支持、解析或净质量失配时，保固定或较完整帧观察、可信时间标注和原 outcome 核验，不由辅助 reward 或更短反思批准真实内省、普遍 grounding 与净省费。
<!-- source-family:SF-2025-ARXIV-2511-13026 -->

过程反馈也可以直接回到原始视觉区域，而不只比较teacher的文字描述：让模型在每个需要引用的推理步骤输出page与bbox，再由独立跨模态encoder比较裁区与该步骤，结合框间重叠的多样性分数，并用答案代理门控制辅助奖励。[LAT的受限分支](https://arxiv.org/html/2511.12003v1#S3)另外保留最终答案、标注框定位和格式奖励；它改变了训练反馈读取的证据与消费者，不让输出locator自动成为真实推理归因。原式的相似度与不重叠两个indicator相加，满足其一也可获半奖；答案门又允许达到阈值的非精确匹配，因此不能概括为“只有已核正确答案且每步证据都正确才奖励”。

这条分支需要teacher冷启动、人工纠框、答案与最终证据标签，并增加裁图、encoder评分和完整rollout训练费用；无需部署teacher不等训练无监督或端到端省算。相似度可能奖励词面/视觉相关却不足以支持结论的区域，不重叠也可能处罚合法复用同一证据。受限单hop文档实验中，移除答案约束后有设置的归因代理分更高而答题更差，说明复用训练奖励的SA不能独立证明过程faithfulness；多候选页也不等端到端检索召回或跨源多跳。应分开验答案、最终区域支持和逐步证据使用，绑定page/region、teacher/标注、encoder与阈值及采样人口；代理或净质量不稳时，保可信outcome、原文回读与独立支持检查，不由更细框链批准因果解释或普遍自验证。<!-- source-family:SF-2025-ARXIV-2511-12003 -->

定位过程的标量奖励还可把“重要对象是否覆盖”与“报出的框是否准确”分开计量：用额外标注的salience加权recall、用未加权precision约束输出，再以多条人工修订轨迹中最大的语义相似度提供另一项过程代理。[GRiP的受限分支](https://arxiv.org/html/2511.22172v1)因此需要对象重要性与轨迹模板两类支持；取max只要求接近其中一种写法，不证明每步真实使用图像，也不把同源teacher的同意变成独立真值。所印逐框max-IoU precision还允许重复报告同一正确框而不受全部冗余惩罚，不能授完整去重或精确causal credit。训练曾从V*挑SFT失败样本，未核独立split就不采用该榜单作为独立泛化证据；其它有限比较也未控制全部标注、teacher与训练费用。须绑定salience/reference来源、框匹配、judge与聚合，并另验真实答案、合法替代证据和重复框；全部SFT/RL数据、人审、teacher、图像编码与rollouts均计费。标签、代理或原能力失配时，保可信outcome、直接原图支持与较弱辅助项，不由更像人写的轨迹或更高覆盖批准faithfulness和净省费。

<!-- source-family:SF-2025-ARXIV-2511-22172 -->

视觉过程标签还可以直接调节同一轨迹内的更新幅度，而不只加进一个总reward：先把crop与参考bbox的IoU转成带符号的局部分数，再按整条trajectory advantage的正负决定放大或减弱哪些视觉动作，文字步骤仍消费原优势。[ViRL的受限分支](https://arxiv.org/html/2511.23031v1)在正优势轨迹增强较好crop、减弱较坏crop，在负优势轨迹则反向强调坏crop的惩罚、减轻好crop的连带惩罚；它改变的是更新分配，不证明已识别真实原因，也不应把一套固定good/bad倍率用于所有符号。参考框来自额外标注、detector与看过答案/提示区域的模型筛选，IoU标签会漏掉其它合法证据路径；评价改用GT区域覆盖率时，整图也可满覆盖，两个均值的调和更不是逐题同时答对且忠实的比例。应分别验答案、框支持、原图消费与crop调用全费，不让更少调用或更高proxy认证内部faithfulness。阈值、冗余罚、零crop及token映射未闭处不补完整recipe，额外八千筛后样本、十六rollouts与重复视觉编码仍计费。标签或旧任务质量失配时，保普通组优势、可信outcome与独立视觉支持核验，不由细粒度credit名称批准每步因果正确或通用净加速。

<!-- source-family:SF-2025-ARXIV-2511-23031 -->

参考描述只列出部分视频事实时，奖励还可区分“已匹配参考的支持claim”与“参考没写、但verifier判支持的残余claim”，而不把遗漏一律判错或让任意细节无限加分。[受限参考校准分支](https://arxiv.org/html/2607.05150v1#S3)先按category验证candidate claims，再与reference做一对一匹配；precision对残余信用衰减，recall则把有上限的残余同时加到分子分母，其上限由尚未覆盖的reference项决定。空caption、参考/category支持和生成claim比例仍需明确，不能把这份标量或bounded credit当逐claim独立梯度、校准置信概率或防一切reward gaming。Reference可能漏事实，decomposer/verifier/matcher也可共同错，更多匹配不等真实视频完整性；主对照单训练run且recall仍有反退。全部参考制备、大模型拆分/验证/匹配与rollout训练都付费，代理或净质量失配时保可信参考、较弱残余信用和独立视频核验，不以细rubric替事实真值。
<!-- source-family:SF-2026-ARXIV-2607-05150 -->

工具行为奖励还可以把“格式可用”“调用发生”和“最终答案质量”分成不同门，而不先估计每次调用的真实贡献：格式不合时只给结构罚；格式合格后保留答案分，并在至少一次取帧调用且答案分达到阈值时增加与答案分成比例的工具奖，低于阈值但调用过则给较小的探索奖。[DeepSport的受限分支](https://arxiv.org/html/2511.12908v1#S3.SS3.SSS2.Px2)用这种层级反馈鼓励补观测，同时允许失败探索保留少量奖励。它与只在正确人口内奖励省工具、或逐区域核验证据相关性是不同设计；奖励“调用过”并不测该调用使答案更好，终答正确也不证明取帧窗口有用。格式门可以清除其余分数，更不能把通过格式门当成状态合法或语义可信。

这类反馈须同时绑定动作事件判据、答案评分器、阈值、探索奖和整体格式罚，分别检查无用调用、未取到关键帧、看对帧仍误判以及正常任务反退。原有限视频实验把teacher轨迹冷启动与后续RL一并改变，未给同监督/同token的门控消融，不能把全部提升归于奖励；跨域仍有较少帧但质量下降的取舍。平均取帧少不等历史prefill、额外轮次和总费用更低，教师/过滤、所有失败rollout、视频解码/重取与judge都付费。语义评分或工具定位不稳、探索奖诱导空转时，保可信outcome、较弱或关闭辅助行为奖、原观察路径和独立工具收益验收，不以调用率、格式通过或一次高分批准因果credit、无损迁移与生产安全。<!-- source-family:SF-2025-ARXIV-2511-12908 -->

还可只在答案正确且格式合格后，按合语法的调用次数加分，而不是只检查是否至少调用过一次。[MMhops-R1的有限图文检索实验](https://arxiv.org/html/2512.13573v1)中，即使同组答案全部正确，调用数的差异仍能改变相对优势；该激励鼓励已成功的路径多探索，而不是在成功样本中减少费用，也不会给不成功的探索同样信用。外部观察可供下一轮读取，但不是模型生成的可训练token。应分验调用数量、有效新证据及答案是否依赖该证据；合语法的重复搜索仍可多得分，不把通过格式或正确答案解释为每次调用都必要。有限对照中，多一轮改善一类问题却损伤另一类，不能以标称多跳取代真实依赖分析、统一最大轮次或端到端成本。查询和索引、全部调用与失败重试、训练与独立回归都付费。召回、格式或净效用不合时，保可信终答、明确轮次与证据验证，必要时关闭次数加分；它不改变工具授权和失败停止的职责。<!-- source-family:SF-2025-ARXIV-2512-13573 -->

若希望工具奖随任务人口改变，可以先让固定 teacher 对同一问题在有工具和无工具两种条件下分别多次作答，用平均结果差作为请求级的奖励条件，而不预设所有问题都该多查。[AdaTooler-V 的受限训练](https://arxiv.org/html/2512.16918v1#S3)没有据此识别 learner 每一次调用的真实因果；正差条件下奖励仍可随次数增加到上限，不等以最少调用取得同样正确率。应分别绑定 teacher、可见工具、参考和采样、训练调用人口与实际证据、最终成功和完整资源费用，并在独立问题上验未用工具、重复调用、错误结果及更换模型的效用。两条件预算、工具内容和任务支持都可能改变，局部对照只能帮助选工作点。全部双轨标签、工具与数据环境、训练和线上回归计费；效用或标签不稳时保可信终局、硬费用限额和已验工具策略，不由请求级平均差批准单次调用必要、授权或事实可靠。<!-- source-family:SF-2025-ARXIV-2512-16918 -->

最终答案正确的人口内部，也可以再按过程错误分配reward，而不将全部positive同权：训练critic定位first error，对被判flawed-positive的完成追加惩罚，再由同题组中心化优势决定当前更新方向。正负人口随训练变化，同一额外惩罚便可能在早期仍给某些样本正优势、后期转为负优势；不是手工到某一步就删除所有自我纠错。[FAPO的有限对照](https://arxiv.org/html/2510.22543v1)支持这条分布依赖的reward设计，但GenRM继承自动过程标注错误，答对/first-error检测与真实内部faithfulness仍分责。Critic版本、标注来源、惩罚、组人口及异步服务应共同绑定，全部标注、rollout/critic和训练都计费；过程标签或正常探索不可靠时保可信outcome、较弱惩罚和独立trace审核，不由更短推理认证更真或fully-async训练已成立。
<!-- source-family:SF-2025-ARXIV-2510-22543 -->

组内更新还可先按回答质量的外部margin缩小参与人口，而不把所有positive或negative一视同仁：以固定demo量尺给候选评分，比较最好的negative与最差的positive，只让跨过指定margin的整条response参加相应更新；全错组还可混入外部高分anchor再估相对信号。[DaGRPO的受限分支](https://arxiv.org/html/2512.06337v1#S5)改变的是sequence选择与reference人口，不是逐token语义credit或参数梯度投影。同一词在不同prefix不必给同梯度，正负项抵消也不证明必然遗忘或爆炸；外部高分demo亦可能过程有错。空正/空负、同分、mask后的有效人口、off-policy概率与实际归一须共同声明，原形式目标与移除length/std/KL的实验口径未齐，不在此补无偏完整配方。Teacher/demo、逐条judge、失败rollout、重算与全部训练回归都付费，同step不等同预算，部分数学/OOD任务仍反退。评分、anchor支持或原能力失配时，保普通GRPO、可信outcome与较窄/关闭筛选，不由更长推理、较低gradient norm或margin名称批准冲突已根除和无alignment tax。
<!-- source-family:SF-2025-ARXIV-2512-06337 -->

### Relative Advantage 还要保留数值尺度与平移身份

把订单题的分数从 `[1, 0.5, 0]` 改成 `[0.51, 0.50, 0.49]`，中心化差额缩小到原来的 1/50。只减均值时，任务梯度也会同比缩小（固定样本、权重和活跃分支），独立 KL 的相对影响就变大了。若仍按章首公式除以组标准差，分母也缩小到 1/50；当 `delta` 可忽略时，优势仍约为 `[1.225, 0, −1.225]`。这次的危险恰好相反：如果评分器连 0.01 的间隔都无法稳定分辨，标准化仍会给一次偶然的排序分配很大的权重。

[MaxNorm-AC 的有界恢复](https://arxiv.org/pdf/2609.19164v1#page=5)先校准奖励可分辨的尺度。用 `u_i` 表示减同组均值或减去其余回答均值后的差额，取 `max(max_j |u_j|, τ_res)` 作分母，其中 `τ_res` 是由分辨率确定的正下限。再把商冻结为更新权重。这样可信的小差异有机会恢复到可用尺度，权重绝对值不超过 1；低于下限的差异不会被拉到满幅，全同组也不会生出方向。这只改尺度，不改 ratio、裁剪或长度归约。<!-- source-family:SF-2026-ARXIV-2609-19164 -->

另一种偏移发生在求导时，与给全组奖励加同一常数无关。固定一个前缀，采样分布为 `q`，训练分布为 `p`，这里的 score 指梯度向量 `s(a) = ∇ log p(a)`，不是评分器的分数。按 `p` 抽动作时，平均 score 为 `∇Σ p(a) = 0`；改按 `q` 抽则未必。以未经重要性修正的任务项为例，`E_q[A s] = Cov_q(A, s) + E_q[A] E_q[s]`。全组优势和为零，不保证**到达这个前缀**的回答平均优势为零；于是即使该处动作与成败无关，第二项也可能推动更新。[Score Centering](https://arxiv.org/pdf/2609.20807v1#page=5)从每个 score 减去同一前缀下的 `E_q[s]`，消去这项漂移，留下的仍是采样分布下的协方差，并未恢复当前策略下的完整轨迹分布。<!-- source-family:SF-2026-ARXIV-2609-20807 -->

前一种修正要检查评分复测、分辨率下限和任务梯度相对 KL 的大小；后一种要取得采样分布或检验词表近似带来的误差。两者可以分别启用，不必串行。比较时保留奖励与策略版本、组统计、居中参照、恢复上限和优化器尺度，检查混合精度与梯度裁剪后的实际更新、KL、有效样本量（ESS）及独立任务表现。奖励差异不可信、采样支持不足或回归变差时，跳过更新、重新采样或退回同步采样；这些受限实验都不保证放大信号就能改善任务。

“奖励乘一个常数不会改变 Adam 更新”也只是一条条件代数：若所有历史梯度都乘相同正数、初始 moments 同步缩放，且 epsilon 可忽略，归一后的 moment 比值才近似不变。独立 KL 项、随组变化的权重或 clipping 活跃集合、非同比历史状态都会破坏前提。因而它不能抹去上面的实际尺度风险，也不能把任意 group normalization、奖励形状或短期 rescale 当无效；真实实现仍需保留这些身份并检验更新与 outcome。<!-- source-family:SF-2026-ARXIV-2601-05002 -->

### Loss Reduction 也在重写 Credit 权重

<!-- semantic-body-binding:SF-2026-ARXIV-2605-04077:start -->
先按回答求均值，再把回答等权平均，分给每条回答的总权重相同，长回答的**每个位置**却分得更少。把所有有效 token 直接平均，则每个位置等权，回答越长，总权重越大。若长回答主要来自失败一侧，第二种归约就会增加负侧的相对权重；这不等于参数梯度必定反向，还要看每个位置的梯度向量、优势和裁剪。复算时应保留归约规则、正负长度分布、有效 token 数与裁剪记录。

一个条件分支是先按 advantage 符号分组，在组内做 token aggregation，再按正负 sequence 数合并，使 sign balance 与 token weighting 分开。它增加统计与实现复杂度，也不能消除 reward error、group zero variance、importance-ratio drift 或长度本身携带的任务信号；长度差小、响应近等长时，简单 sequence aggregation 仍更易解释。`arXiv:2605.04077v1` 的 §3–§5 只支持所测数学/代码 RLVR、模型与训练设置中的偏差分解和 Balanced Aggregation，不证明跨 reward、超长 agent trajectory 或任意 clipping 配置通用最优。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-04077:end -->

回到长度分别为 4、2、2 的三条订单回答。假设它们第一个 token 完全相同，前缀和计算路径也相同；看新旧策略重合、尚未裁剪的首步。三处的 `∇ log π` 是同一个向量。按有效 token 平均，它的总系数是 `(1.225 + 0 − 1.225)/8 = 0`；按回答平均却是 `1.225/12 − 1.225/6 ≈ −0.102`。短的错误回答把同一个开头往下压，虽然它和正确回答在这里还未分叉。

一般地，共享位置的任务梯度等于这个共同向量乘以 `Σ_i ω_i A_i`，其中 `ω_i` 包含归约权重、ratio 与裁剪活跃分支。全组共享且有效权重相同，中心化就保证消项。只有部分回答共享、长度权重不一或裁剪状态不同，也可能碰巧抵消，却不能再从组均值推出这一点。即便这里恰好抵消，后文位置仍可通过共享参数改变这个开头的概率。

长度差还可以在采样单位上处理，而不只修改 loss reduction：让两条轨迹同步生成，在第一条遇到 EOS 时截出一对等长片段，再沿仍存活的 prefix 继续分叉；历史 prefix 只作条件输入，直接 loss mask 与本轮比较片段分开保存。已完成片段可使用其终局 reward，未完成片段则按后续续写中的最大 reward 提议信用；相同 reward 的片段对跳过。这改变 comparison pair、条件人口与信用目标，不是原独立完整回答分布上的中性长度归一，也不证明 prefix 无梯度或过程正确。[EqLen 的有限数学与代码对照](https://arxiv.org/html/2604.17328v1)支持该替代接口，但后续 max 选择、共享祖先和跨轮依赖不继承无偏或严格降噪保证；续写、验证、prefix/KV 保存和有效比较对都应计入总预算。若分叉或标签不可靠、净收益不足，保留独立完整 rollout、原 sequence advantage 与已声明的 reduction。<!-- source-family:SF-2026-ARXIV-2604-17328 -->

等长配对仍是在同一种目标内决定谁参与更新。如果一个物理 micro-batch 还混入其他环境的监督信号，共用整批分母就会引入另一种权重漂移：只用于监督的 observation token 越多，旁边未变的策略梯度反而越小。[prime-rl 的受限实现](https://github.com/PrimeIntellect-ai/prime-rl/blob/v0.7.0/docs/algorithms.md#loss-components)由 orchestrator 按环境选择采样与信用规则，随 token 传递策略梯度、交叉熵或参考 KL 的成员和权重；trainer 按各分量自己的全局有效 token 数归约，再合并各项 loss。同一个 token 可以同时属于多个分量。只有单一目标时，原来的一份有效 token 分母仍够用；混合时则要验明空分量、成员计数和相对尺度。分母隔离只防止一个分量被无关 token 稀释，不消除共享参数上的梯度冲突，也不修复教师或 rollout 策略过期。执行上的跨 rank 归约边界由[训练 Runtime](./41-deepspeed.md#batch-invariant-必须显式推导)继续负责。

<!-- source-family:SF-2026-PRIME-RL-ALGORITHMS-LAYER -->

最后，分母和 mask 决定的是**本步新梯度**，不是 optimizer 最终允许多少参数变化。即使某项 clipping 让当前 advantage 梯度变成零，参数也未被投影到硬边界：Adam 的旧 first moment 仍可衰减但非零，继续产生更新。在此前方向持续、其后梯度为零且忽略其他驱动力的有限条件下，这是“loss 停梯度”不等于“参数立即停止”的具体反例，不证明所有网络 ratio 都必然越界，也不授权移除 clipping。应连同 moments、KL/其他梯度和真实 ratio 观测诊断；需要硬边界时必须另定义执行机制，不能由 clip fraction 自签 trust-region。<!-- source-family:SF-2026-ARXIV-2601-05002 -->

### 正负 Advantage 不必共享同一 Clipping Contract

对正负 advantage 使用同一旧策略 ratio，优点是保守且容易解释；但它也把“继续放大已变好的动作”和“阻止坏动作
突然变得过小”绑定在同一 trust-region 规则中。一条实验性分支让正 advantage 使用当前 policy 的 detached
probability 作为分母：前向 ratio 数值为 1，但分母停止梯度，因此梯度仍推动当前 token probability；负 advantage
继续使用 behavior-policy ratio 与 clipping，KL、rollout provenance 和 freshness 约束保持不变。

```text
A > 0: current probability / stop_gradient(current probability)
A < 0: current probability / behavior probability, with clipping
```

它把 exploration 与 stability 分成两条控制路径，却会削弱正样本相对 behavior policy 的显式边界，并让 stale rollout、
极小概率 token 和长度归一化更敏感。对分布漂移小、方差控制优先或 freshness 难保证的训练，标准对称 clipping 仍是
更稳妥基线；作者结果只支持其特定 RL workload，不构成通用替代。

正侧更新还可把前向数值与求导路径进一步分开：令正advantage分支使用old probability乘current probability、再除以停止梯度的current平方，负侧仍保原ratio，并另以soft dual clip限制权重。[ASPO的受限分支](https://arxiv.org/html/2510.06062v1#S5)在正侧数值上等于1/r，梯度却仍沿提高current概率的方向；直接对倒数求导会反号，不能省略detach。这是新surrogate，不是恢复原重要性采样的无偏性，也不使低概率或较高entropy自动成为真实探索收益。原positive mask的打印上阈与描述冲突，softclip完整式/数值资格未披时，不代修1+或拼可运行配方；clip也不提供全policy KL硬界。全部old/current求值、mask/stopgradient/softclip、长rollout驻留/复用与独立数学/代码/安全回归均付费；支持、反馈或预算失配时，保原GRPO/DAPO与保守freshness/KL门，不由均值或passK提升批准普遍稳定、全任务支配或净速。

<!-- source-family:SF-2025-ARXIV-2510-06062 -->

硬clip的阈值也可依token概率和训练阶段变化，而不对所有token使用同一边界：先声明希望保留的概率区域，再校准相应阈值/阶段切换，并观察实际更新和探索覆盖。[受限flexible-entropy配方](https://arxiv.org/html/2602.09782v1)使用这一路径，但其token-logit近似不包含完整参数Jacobian，不能由此给实际训练的精确熵梯度符号或最优schedule；动态阈值的detach责任也未充分披露。原受限数学训练中较慢阶段/更高passK仍不等于同成本pass1更好，解码重复不替代训练seed不确定性。调度、监测与额外rollout均付费，探索或质量回归时保留标准对称clip/已有soft gate与独立outcome验收。 <!-- source-family:SF-2026-ARXIV-2602-09782 -->

保持原outcome方向时，还可把更新的符号、已采token的surprisal与当前总体entropy分成三个控制量。先在正、负advantage人口内分别按负log概率选尾部，再用正权放大正侧或减弱负侧的指定tokens；只有batch平均词表entropy低于预设目标才开启，达到目标则回原GRPO。这个surprisal分位数不是各位置的完整entropy，正系数只保单项surrogate方向，不使共享参数后的所有token概率或entropy沿指定方向变化。

[STARE的受限开闭环消融](https://arxiv.org/html/2606.19236v1#A2.SS5)支持联合选择与反馈的局部作用，目标设高、权重过强或换任务仍可能退步。独立logit的一阶分析不包含真实模型Jacobian、clipping和optimizer，不能据此授普遍近临界权重或闭环稳定；更多反思词与更长输出也不证明推理更深。全词表entropy、排序/门控、完整rollout与更新、参数搜索及独立正确性/覆盖回归均付费；proxy、数值或净质量不合时，保uniform advantage、原clip/明确漂移约束和可信outcome，不让entropy目标取代正确性与训练安全验收。

<!-- source-family:SF-2026-ARXIV-2606-19236 -->

熵反馈还可直接切换负侧更新人口，而不只对已采token重权：先在任务混合中保同题reward均值、按同task batch估尺度，再以batch平均完整词表entropy监测训练，超过上界暂屏蔽全部negativeadvantage，低于下界重新引入。[一条长窗训练分支](https://arxiv.org/html/2512.12967v1#S4.SS4)将正侧为主与正负共同更新分成两种状态；它改变了目标支持，不是gradnorm clipping，也不从只正更新推出所有模型entropy必下降。Task标签/等量采样会改变训练人口，较大std不认证无偏；上下界、测量归约与policy版本、门内状态及恢复时钟须共同保存，原文阈值/中间区间和部分entropy印式未闭时不补唯一配方。低熵或高熵都不是正确性/真实探索价值，整条终奖广播亦未解决tokencredit。有限4B对照的稳定与均分改善不唯一解释完整30B长窗模型收益，部分任务与负侧过滤配置仍反退；全部预筛/多任务长rollout、全词表统计、门控反传/选参与独立任务及旧能力回归都付费。数值、响应方向或质量失配时，关闭门控、保原正负outcome更新与可信尺度，不由贴近熵范围批准普遍稳定、忠实推理和净省。<!-- source-family:SF-2025-ARXIV-2512-12967 -->

Entropy反馈也可以不只决定开关，而成为有历史的训练controller：以当前测量与target之差产生比例项，把此前累计误差作为积分项，再用所得系数调节高概率已采token的额外`|advantage|`更新。[EntroPIC首版的受限接口](https://arxiv.org/html/2511.15248v1#S4)将这份反馈接到原policy loss之外，说明target、测量人口/归约、正负advantage、token mask与系数是同一更新身份；不能把token不确定性当真实探索/正确性。额外ratio项在原clip之后加入，也不因base surrogate有clipping便自动获得同一trust-region约束；不同mask各自归一时，系数的数值范围更不直接界定完整参数梯度。

积分引入了不能只由当前checkpoint权重重算的状态：按rollout、optimizer step还是microbatch累计，是否按样本或token加权，都会改变后续反馈。系数限幅不等累计误差限幅，饱和后仍累积会留下windup；更换target、批划分或恢复训练时，应明确保存/重置和同步协议，而不是把它当无状态loss超参。首版小步/固定增益推导与有限数学训练不证明真实优化器普遍收敛，mask为空或局部熵响应改号也会失去可控性；entropy贴近target不保return，部分任务/指标仍退。全entropy统计、积分/mask与归约、target/gain搜索、长rollout和独立质量回归均计费；目标、响应或净质量不合时，冻结/关闭该controller，保原GRPO、已核clipping/freshness及可信outcome，不由稳定熵曲线批准最优RL或全部训练省费。

<!-- source-family:SF-2025-ARXIV-2511-15248 -->

低概率保护也可改变局部训练目标，而不只调clip阈值：先从指定behavior或current分布删除相对最大概率过低的尾部并重归一，得到一份停止梯度的proxy，再只对负advantage中低概率、且proxy高于current的已采token提出拉回项。[受限min-p正则分支](https://arxiv.org/html/2510.03222v1)用它区分要保留的低概率与极端尾部，但这两类仍是概率代理，不是推理价值或正确性标签。Proxy快照、截尾support、选择人口、detach、KL estimator与clipping/reduction须共同声明；论文全分布表达与公开实现的sampled-logratio修正不能静默当作同一目标。截尾、额外target前向、全部rollout与调参都付费，部分规模/任务仍有反退，同步数或更高entropy不认证同预算更好。Proxy失配、稀有有用分支被删除或独立质量回归时，保留原对称/符号相关clip、独立漂移约束与可信outcome验收，不由“spark”词例或训练曲线批准持续稳定和新能力。<!-- source-family:SF-2025-ARXIV-2510-03222 -->

另一条分支不是给原 ratio 项任意乘一个可微权重，而是先改变 surrogate，再对它求导。令 `r` 为当前 policy 与生成同一 sampled token 的 behavior policy 的概率比，`A` 为本批冻结的组相对 advantage，`tau>0` 为按 `A` 正负选择的温度；取 `f(r)=(4/tau)*sigmoid(tau*(r-1))`，则 `f(r)*A` 的梯度为 `w*r*grad(log pi)*A`，其中 `w=4*p*(1-p)`、`p=sigmoid(tau*(r-1))`。在 `r=1` 时 `w=1`，偏离两侧时平滑衰减，负 advantage 可用更高温度收窄更新信号。这是 hard clip 之外的 surrogate 选择，不是把正负信号的单侧 clipping 说成所有越界 token 都没有梯度，也不让 gate 接管 outcome correctness。<!-- source-family:SF-2025-QWEN-SAPO -->

在更新接近 on-policy、同序列 log-ratio 离散较小时，平均 token gate 可作 sequence gate 的受限近似；这个均值界不能直接授予 score 加权的完整梯度或 joint probability law 等价。平滑权重有界也不限制 advantage、参数 Jacobian、optimizer 或有限精度下的下溢，不能保证永不 collapse。实际采用还须绑定 behavior/advantage/temperature 身份并付出统计、校准、rollout 与 verifier 费用；原精确版本 Eq7 遗漏 advantage 与后版恢复应分开记录，不能照抄前式作实现许可。漂移、数值或质量回归时，保留原符号相关 clipping、独立 KL/freshness 与 outcome 验收，不由局部训练曲线或“continuous trust region”宣传取代这些职责。

硬 clipping 的停止分支还可以换成有限的软衰减，而不改变最终 outcome verifier。一条[受限更新提案](https://arxiv.org/html/2602.17550v1#S4)只在正 advantage 的ratio>1、负 advantage的ratio<1这两侧，用停止梯度的Gaussian gate乘到ratio×advantage上；宽度再按该token的old-policy概率反向缩放，并以signed group advantage分别扩张正侧或收紧负侧。这是token概率质量与正负信号共同控制的采样更新，不是按response语义簇频率重权，也不使gate的平滑值成为硬trust-region证明。稀有old probability、指数下溢、rollout freshness与有界宽度仍须数值检查；整条答案的正负reward不判定每个token是否正确，group内成功频率也不是题目真实难度。原DAPO-Math-17K、1.5B/7B/14B、math_verify训练与prime_math评测的对照中，单边SAPO改动可避免一个1.5B配置的collapse，不能由此识别全部variance/risk组件的独立因果；更高entropy也未让所有baseline更好。512 rollout/32 update batch形成16次off-policy更新，KL coefficient为0，原研究总预算超过20k GPU-hours，不能把样本效率当墙钟或免费稳定性。应保存behavior概率、detach、符号分支、宽度参数和数值处理，与原对称clipping在匹配质量/训练预算下比较；stale或极小概率不稳、局部质量或总成本回归时，保留原GRPO/PPO与保守freshness门。<!-- source-family:SF-2026-ARXIV-2602-17550 -->

同一条多轮 rollout 中，更新的 freshness 也可以按 turn 而不是只按 token 判断：对负 advantage 的一轮输出，先平均该轮的 `log(pi_old/pi_current)`，超出阈值才将这轮的更新 mask 置零；正 advantage 保留。这是 sequence-level 门控叠在原 token-level 更新上，不是删除整个 episode，也不是以内容质量验证器筛选错误。它以减少陈旧负轮的破坏换取负例覆盖收缩，须保留 mask 阈值、有效 token/turn 数及 KL 和 batch 的共同对照；较大的 KL 容限或 batch 也能影响恢复，不能把所有收益归给门控。额外 rollout、调参和统计费用仍要结算，loss 聚合方式在不同任务上可反向变化；新鲜数据或负例已可信时，原 clipping/soft-gating 更新继续合理。<!-- source-family:SF-2026-ARXIV-2602-21534 -->

#### Positive-only 不是没有负向梯度，而是改变负样本的来源

标准 PPO/GRPO 同时采样正负 rollout，在 reward 足够稠密、失败样本能区分严重程度时，显式负 advantage 提供清楚的
相对基线。稀疏 binary RLVR 中，大量失败 rollout 可能都得到同一个零值；继续扩大负样本池会增加生成成本，却未必增加
可辨别的失败信号。一个条件分支只让 positive subset 进入显式 importance objective，通过 softmax normalizer 对未采样
token 自然产生隐式负梯度，再用 bounded/self-normalized importance、EMA siamese anchor 与有界表示相似度约束更新漂移。

这种方法没有取消负向作用，而是把它从“失败 rollout 的显式 advantage”移到 probability normalization 与 reference
representation。Sample selector 拥有 positive-set membership，behavior/current policy identity 约束 importance，EMA
branch 提供稳定 anchor，最终 correctness 仍由外部 verifier 决定。它减少对无分级负样本的依赖，却在 zero-positive
batch 中没有可用更新，并新增 selection bias、EMA state、representation penalty 与 support collapse 风险；密集 reward、
负样本本身有信息或跨域校准不足时，标准 GRPO/PPO 仍更可靠。现有 exact-v1 结果限公开数学 benchmark、text-only
模型和 7B 以内规模，不证明跨领域或大规模训练优势。

<!-- source-family:SF-2026-ARXIV-2605-06650 -->

更窄的选择是仍采完整 rollout 组、计算同一组中心化 advantage，再将负值截零，而保留旧策略 ratio 与 clipping。[受限的正优势更新](https://arxiv.org/pdf/2606.16154v1)改变的是哪一侧进入 policy surrogate，不是直接把‘答对’定义为 positive：连续奖励下，高于组均值的回答仍可能错误，零正项的组也没有这一路更新。除以全组大小与除以保留的正项数，会给不同成功人口以不同权重；按固定最大序列长度归一，又不同于逐回答长度归一，不能将这些分母当作中性单位。理想二值、近 on-policy 的一阶解释不自动覆盖有限相关采样、clipping 和完整优化器，更稳定的受测曲线也不保证更好泛化或所有探索保持。被截掉反向项的失败 rollout 仍付生成与评分费用，训练/检索、超参和新旧任务回归均计费；正项支持、连续奖励或任务质量失配时，保留原 signed-advantage GRPO、已验 positive-set 分支或可信监督，不由少一侧梯度签发全局稳定与免费训练。

<!-- source-family:SF-2026-ARXIV-2606-16154 -->

与只保留正侧相对，也可以只让负advantage进入显式更新，但这改变的是信用人口，不等于把被压低的概率全部交给罕见正确解。在独立logit、单状态且固定advantage的简化下，样本自身的概率可随更新方向改变；其它logit更新的正负，不能直接推断各自经softmax归一后的概率增减，第三个动作即使logit下降也可能获得更大概率。[一条受限负侧分支](https://arxiv.org/html/2510.04028v1)因此应分开坐标梯度、归一后的分布与共享参数响应；真实NTK、跨位置/题目和optimizer会继续耦合更新，有限组baseline也须按条件期望处理。两个正reward不等的toy，不认证binary任务中两个同分正确解必先后替换；原softmax有正支持，也不保证有限预算或截尾sampler实际探索到它们。采用时联合保存reward/advantage、负侧mask、std/长度/clip/KL、sampler与预算，分别验单次质量、固定k覆盖、旧能力及token/答案多样性，全部正负rollout、被丢正侧、reference和验证都付费；信号、旧质量或净预算不合时，保普通GRPO/GSPO与已验探索正则，不由负侧更新或较高entropy宣布普适能力扩张、全局最优或长期必然收益。<!-- source-family:SF-2025-ARXIV-2510-04028 -->

负向样本的处理还可以改变更新时读取的条件，而不只改变谁进入 loss。普通条件 RL 在给定题目的分布中采样，也对同一题目条件下的 token 概率求梯度；另一条受限预热分支仍从条件 policy 生成回答，却只在计算部分负 advantage 的更新时移去题目，以回答自身的 prefix 预测后续 token，随后恢复普通条件 GRPO。样本的 behavior identity 与 loss 所消费的 context 因而是两份合同：prompt-free 更新不等于无条件采样，也不能自动解释为对 prompt 分布积分后的数学边缘目标或原梯度的无偏估计。<!-- source-family:SF-2026-ARXIV-2604-14142 -->

这类短预热用改变更新上下文换取局部探索，仍支付回答生成、额外概率前向与后续条件训练；负向集合必须以明确的 reward、advantage 和 mask 身份定义，不能把 binary reward 的“负值”与组内负 advantage 混为同一可执行规则。有限小模型实验中的收益、长回答和推理词频，不证明知识上限提高、通用能力或无限训练稳定；条件收益还依赖两种梯度方向的局部关系。输出预算被耗尽、有效信号稀疏或训练目标不一致时，保留原条件 GRPO、明确的 positive/negative 人口与独立 outcome 验证，不由预热机制自行认证答案与长期改进。

把摘要器放进多轮RL时，压缩还会改变动作在更新时所依赖的历史：先在旧history下采出的action，不能在换成summary条件后就当成重新采样的on-policy action；summary生成本身又有自己的概率路径与loss支持。[SUPO的受限分支](https://arxiv.org/html/2510.06727v1#S3)联合训练任务动作和摘要，但共享原trajectory reward的多段不是新增独立成功样本，summary项按token还是按段重复计入也会改变更新。应分别保存采样history、摘要/版本、旧policy与重算条件、action/tool可见性、mask和归约，不用“端到端”补齐未闭推导或伪码。摘要删除文字不撤销环境中的已执行effect，较短context也可能遗漏必要状态。全部summary生成、重prefill/概率计算、tool与环境执行、重复训练和独立长程回归都计费；条件、推导或任务质量失配时，保完整可追溯history、固定受验摘要或普通同条件GRPO，不由少context和较高终奖批准无偏梯度、完整记忆与免费长程能力。<!-- source-family:SF-2025-ARXIV-2510-06727 -->

视觉窗口分段还可以先保持已采 token 的物理身份，而不把每段历史重新分词后重复训练：生成时追加 token IDs、当时的 behavior log-probabilities 与可训练 mask；只因保留为后段 context 的旧回答，在重分词后全部置零 loss，新回答仍按原生成流记账。[受限 GUI-RL 分支](https://arxiv.org/html/2607.11185v1#S3)让同一 trajectory 的多段共享终奖与 advantage，每个 assistant response 只被优化一次，却不是新增独立成功样本或已证明与完整历史梯度等价。删图改变后续 action 的观察条件，保留文字也不保证视觉事实无损；tokenizer、图像占位、裁剪前后的 prefix 与旧概率必须能对应，较短 tensor 不自动建立这个条件。窗口大小同时交换 rollout 视觉负载和训练 item 数，不能从一个速度最优点固化通用记忆长度。任务/可执行 judge、采样 policy、原 token/概率、段边界和 loss 归约须共同保存，全部任务生成、rollout、重分词/重 prefilling、分段训练与独立任务回归均计费；概率身份、状态支持或净质量费用失配时，保完整 trace、较少裁剪与普通同条件更新，不由共享终奖、judge 能运行或更少训练 items 批准 reward 真实、无偏梯度和免费长程能力。

<!-- source-family:SF-2026-ARXIV-2607-11185 -->

负轨迹也可能保留与成功回答共享的表示，统一惩罚每个token未必是唯一选择。一个受限分支对同题成功tokens的归一/居中hidden拟合低秩子空间，把负tokens的投影残差按组内quantile变成有下限的正权重，再乘原negative advantage；正轨迹另保弱anchor，无positive则回原GRPO。它重权的是loss系数，不是把完整参数梯度投到正交空间；[必要分解与反侧](https://arxiv.org/html/2605.00380v1)中的output-head bound还含未建模的logit因子，实用penultimate表示也不保证识别真实错误或保护共享能力。SVD、hidden驻留、全部rollout/verifier与训练均付费，rank/样本预算过大或过小都可能退步；proxy、positive支持或净质量不稳时，保留原sequence advantage、可信过程评价或不重权，不由几何残差自签因果信用及无KL稳定性。<!-- source-family:SF-2026-ARXIV-2605-00380 -->

### 策略稀有度改变 Advantage 权重，不替代正确性

普通 GRPO 以同题 reward 的相对高低给完整回答定方向，并不区分多个回答是否只是同一种解法的改写。当训练目标还要求保留不同解法时，一条条件分支先由较大的 judge 对组内完整 reasoning 与 answer 作语义聚类，再以局部簇频率 `f` 构造 `f^(-alpha)` 权重，乘到原 signed advantage 上；`alpha=0` 回到普通 GRPO。[Rewarding Rare 的组内机制](https://arxiv.org/html/2601.08763v1)因此不只是奖励“正确且稀有”：稀有的负 advantage 也被重新加权，而正确性仍由原 outcome verifier 决定。这个频率只描述当前采样组与当前聚类器，不是全局新颖性，也不是 token entropy 或真实推理策略的认证。<!-- source-family:SF-2026-ARXIV-2601-08763 -->

该分支新增 judge 调用、聚类误差与 group-size 依赖；小组偶然稀有或同义解法被拆簇，都会改变更新力度。作者数学实验的 pass@k 及其面积比较支持有限的覆盖取舍，并非各任务普胜；20 道题的人工作法覆盖对照是 INSTRUCT 而非 GRPO，不能据此单独归因于频率重权。策略标签不可靠、额外 judge 成本不合算或主要目标只是可验证正确率时，保留普通 GRPO 更直接。这仍是完整 response 的权重，下面的 token credit 问题并没有被语义聚类解决。

稀有度还可直接来自采样policy的序列概率，而不先让judge聚类：在保留外部正误标签与原group-relative advantage后，对正确回答附加低概率bonus，对错误回答施相反方向的logprob修正。[DifferentialSmoothing的受限分支](https://arxiv.org/html/2511.19942v1#S4)因此同时选择标签人口、概率快照与加法位置；它不等于先重塑reward再重新归一，也不保证原advantage符号保持。固定base的精确KL最优、当前policy的熵目标与用旧policy实施的clipped更新是不同对象，原多样性不等号/重参桥未闭时，不能让有限收益继承普遍Pareto最优。应绑定verifier/format标签、完整或长度归一logprob、old/base版本、两类系数和退化组处理，分别验pass@1、实际正确解法分布与高k覆盖；pass@k整体上升本身不证明conditional diversity更大。有限模型有低k反退、positive-only也可降质，自估解法数不是真实support；全部rollout/概率读取、训练/调参、失败run与独立解法评价都付费，少采样数不等实测墙钟倍率。标签、长度、更新或净质量不合时，保普通GRPO、较弱/关闭shaping与可信outcome核验，不由更低概率或高k曲线批准新能力支持和普遍双赢。<!-- source-family:SF-2025-ARXIV-2511-19942 -->

没有外部答案且允许多个有效outcome时，还可把“是否值得奖励”与“当前出现得多不多”拆成两个接口，而不先选多数答案作唯一伪标签。同一policy先对distinct final outcomes重复自验，按通过率将problem–outcome对缓存为高置信接受、待定或拒绝；以后只重验待定与新outcomes，已决状态继续复用。[这个三态分支](https://arxiv.org/html/2610.32234v1)只对接受类按当前组内逆频率放大base reward，待定类保留通过率作为soft reward，拒绝类为零，最后才作组内advantage归一化。它与直接重权signed advantage或奖励整条reasoning的语义稀有度不同；从生成频率中分离的自验估计，也不等于取得独立真值或无偏importance correction。

缓存只保存verifier的旧判断，不保存已证正确性：同一actor/verifier可共同出错，早先接受或拒绝一旦固定，后续policy改进也不会自动重开，待定池反而仍可能增长并支付重复核验。Outcome等价规则、问题与verifier身份、阈值和状态沿用范围因此需要显式管理；这是由接口推得的验收要求，不是原文已实现失效回收。有限多解任务中，去掉置信gate可增加覆盖却明显损准确率，保留待定类也存在准确率—覆盖取舍；比较时应同时看逐题平均覆盖、按有效解总数聚合的覆盖及trajectory准确率，不能用其中之一代替其它。缓存减少verification样本，不等整条训练免费：原Qwen对照总训练仍更慢，未提供同墙钟下的普遍优势，数学集上也未超过未更新基座。自验、解析、全部rollout/更新与缓存费用都计入；共错、陈旧状态、覆盖或净预算失配时，保留可信outcome verifier、原policy或不更新的匹配采样，不让cache命中和更多罕见答案自签正确性。<!-- source-family:SF-2026-ARXIV-2610-32234 -->

保留多解覆盖还可改变更新几何，而不重新定义reward：在固定rollout组上周期性沿loss梯度作有界参数扰动，在扰动处重算gradient，再从原参数状态提交更新；其余步仍用原GRPO。周期、半径退火和成功率调制会同时改变正则强度与成本，有限对照里更频繁的SAM可提高高k观测覆盖却降低pass@1，单独套SAM也可能明显损伤准确率。参数空间flatness不是语义多样性或真实能力support证明，固定组/局部unclipped分析也不直接担保实际token/clipping训练。第二次反传、调参、恢复参数核验与独立质量全计费；若以重构扰动节省状态，必须另验其近似和累计漂移，不能由小半径批准精确restore。单次质量、高k覆盖或净预算不合时，保留普通GRPO、原奖励与采样方案，不以更高entropy或有限pass@k宣布普适能力扩张。 [受限研究的机制与证据](https://arxiv.org/html/2610.29281v1)。<!-- source-family:SF-2026-ARXIV-2610-29281 -->

若需要探索的是同题的final-answer等价类，还可改变辅助reward而不乘语义簇的advantage权重：按跨步历史答案次数给递减bonus，再减本组leave-one-out均值或固定基线；这两种居中规则可能产生不同正负，不能把出现少直接称为正奖励或正确解法。[受限答案类探索接口](https://arxiv.org/html/2509.06941v1)也给出不存历史的替代：只按本组重复次数作非正惩罚，独特答案为零；它避开陈旧计数，却可能反复循环同一组答案，均不认证全局新颖性。历史更新时钟/零计数、答案等价规则、prompt/policy/verifier版本与bonus尺度须共同绑定；全正确组关闭探索项不等于KL/optimizer完全无更新，屏蔽answer-token探索loss也因共享参数而不证明防hacking。正确性仍由verifier决定，reasoning探索与终局outcome不能混作同一信用；有限答案support和理想bandit发现条件不等于真实GRPO，原理论界中的方向/首probe问题未闭，不用它担保普适探索收益。训练覆盖增加未必改善heldout，hard题与部分pass@k反退要求分验pass@1、高k覆盖及无bonus原能力；rollout/等价核验、计数存储同步恢复或组内统计、额外loss、KL/reference和checkpoint搜索全费。等价、历史freshness、mask或净质量失配时，保留无bonus的普通outcome-GRPO与原采样，不由更多不同答案批准真实解法覆盖或免费探索。

<!-- source-family:SF-2025-ARXIV-2509-06941 -->

回答之间的簇频率之外，还可以只调整**整道题**对更新的贡献。一个受限分支保留外部 verifier 的正误标签，以每条 rollout 的 token 概率几何均值作为长度归一 score，在同题正误两簇中计算 silhouette，再按正确簇与错误簇的均值关系纠偏为 `S'`；随后让该题所有 signed advantages 共同乘 `exp(-beta*S')`。这个正标量不翻转原正负方向，也不重排题内回答，却改变跨题的目标权重；score 不是完整序列概率，几何分离更不是正确性或真实难度。它与语义簇稀有度、采样过滤和后面的 token credit 是不同责任。<!-- source-family:SF-2026-ARXIV-2601-06911 -->

这份统计依赖当前 policy、回答长度、group、外部标签与 `beta`；全对、全错、单例同类簇或其他退化组缺少完整可执行定义时，不能自行补公式，应保留普通 advantage 与均匀题权。[必要方法与有限对照](https://arxiv.org/html/2601.06911v1)中，Qwen 的 Minerva 由36.4降至34.3，Llama 的 AIME25也有反退，其他几何指标及不同 `beta` 在部分切片更好；相关性不证明唯一降方差因果或通用最优 sensor。复用 rollout 仍支付概率统计、验证与参数搜索费用，完整端到端预算未披露；统计、标签或净收益失配时继续原 GRPO，不把整题重权当免费的稳定性保证。<!-- source-family:SF-2026-ARXIV-2601-06911 -->

跨训练步的反馈又有两种不同的权重对象：多个 reward criteria 的组合权，与各 data category 对 loss 的贡献权。一条受限分支用 reward 均值/方差的 EMA 变化，经指数更新前者，再以组内 reward 的 MAD 提议后者；category loss reweight 不等改变实际采样比例。[SPARD 的必要机制与反侧](https://arxiv.org/html/2604.07837v1)中，`Δ(μ−βσ)` 可在 μ 不升而 σ 降时为正，故它是稳定性代理，不是统计置信下界或纯能力进步；MAD 也可能放大 judge 噪声。Criteria、scorer、buffer、category 与反馈时钟共同定义状态，额外判分、历史统计和调参都有费用，部分任务去掉权重模块或原 GRPO 更好。代理漂移、category 被压掉或质量回归时，冻结/撤回权重、保留随机覆盖与静态 mixture，以独立结果验收，不让两条反馈自己认证数据效用或普遍稳定性。<!-- source-family:SF-2026-ARXIV-2604-07837 -->

跨步反馈也可细到每道题：用近期rollout成功率的EMA变化调节该题的正权重，并在有限采样全错时改用专家前缀再续写。[受限progressive优化分支](https://arxiv.org/html/2507.06573v1#S3)同时改变了更新权与输入条件；正权不翻原advantage符号，却改变跨题目标，有限pass率变化也不等固有可学习性。题目、policy快照、hint内容与长度、原/增强rollout及反馈时钟须分别保留，不能把看过专家前缀的成功并入无hint能力而沿用原history；过滤全对题也不承担已学行为保持。专家制备、失败补采、更长context、历史统计和验证都付费，前缀或权重更大并不单调改善所有任务。反馈噪声、条件失配或独立无hint质量回归时，撤回重权/提示并保普通GRPO、静态题权及经核监督，不让训练内progress自签通用能力或总成本收益。
<!-- source-family:SF-2025-ARXIV-2507-06573 -->

若reward来自一个可训练的模型工具，冻结工具能保持policy目标稳定，却可能把工具对新prompt的失配误当成policy不会推理。一个条件分支用同批旧policy rollouts做两份更新：policy仍消费冻结reward/advantage的GRPO surrogate；工具另以sequence importance ratio加权可微surrogate loss，权重对工具更新停止梯度。它不是把梯度穿过离散tool-call选择，也不把BCE/soft-IoU当作离散最终IoU的精确导数；policy、behavior快照、工具参数和reward版本须分别保存。

工具还可先在reference-policy replay上预热，再联合训练，以免小工具每次更新都等待昂贵policy生成。[B-GRTO的有限分割对照](https://arxiv.org/html/2605.23500v1#S3)支持这一接口选择，但有限buffer只近似理想posterior、缺有效prompt的类别仍缺监督；policy漂移、两学习率失配和小数据过拟合都可能退步。离线rollout/storage、工具训练、联合optimizer与独立质量回归全计费，不能由复用采样或较快收敛宣布免费、普遍最优或跨域鲁棒。工具不可微、反馈或buffer支持不足时，保留固定工具的policy-only GRPO、独立工具监督与普通验证路径。<!-- source-family:SF-2026-ARXIV-2605-23500 -->

### Sequence-level Contrast 改变 RLVR 的 Credit Coordinate

Token-level clipped objective 易把已验证序列的整体相对关系切碎。以长度归一的 sequence log-probability 为 score，并在同组中对比 verified positive 与 negative distractors，可以把 credit 放回完整 trajectory；收益是直接优化相对序列偏好，代价是更粗的局部归因和对组构成敏感。<!-- semantic-body-binding:SF-2026-ARXIV-2605-12969 -->

长度归一和负样本并非中性，可能偏向特定风格或难度。所测 reasoning benchmark 不证明通用优势；组内正负覆盖不足或长度偏差明显时，应回退 token/step reward、重构 group，或使用混合 objective。

## Sequence Reward 怎样作用到 Tokens

更新系数与聚合规则明确后，才进入信用分辨率问题：整条回答的好坏能否、以及凭什么落实到局部位置？下面区分三类变化——只选择 loss 位置、对原 advantage 重权、另引入局部 reward/条件续写。它们都可能让 credit 更稀疏或更密，却不具有相同的估计目标与成本。

若 reward 只在 response 末尾给出，常见简化是同一 `A_i` 作用于该 response 的所有有效 tokens：

```text
A_(i,1) = ... = A_(i,|y_i|) = A_i
```

这比 learned token value 简单，也更粗糙。两条订单回答都先写出“剩 1 件”，其中一条最后把“至少”误读成“多于”，整条得零。若组里还有较好的回答，终奖广播就连正确的减法也给负系数；反过来，碰巧答对也能奖励错误的中间推理。能否在聚合时抵消，还取决于上节的长度和裁剪条件。

[DeepSeekMath 的过程监督分支](https://arxiv.org/pdf/2402.03300#page=14)换了监督来源：在步骤末打分，按同题组的步骤分数做标准化，每个 token 累加结束位置不早于它的各步标准化分数。假设减法与规则判断两步标准化后分别为 +1、−1，第一步的 token 收到 0，第二步收到 −1。这样能区分前后两段，却仍要靠过程评分器识别那次误读；只给终奖加一个位置 mask 不能造出这份证据。

把 trajectory-level advantage 均匀广播到所有 token 是 critic-free RLVR 的低成本起点，却会让非关键 token 消费同等 credit。Selective eligibility trace 用低熵 token mask 限制 terminal reward 的传播范围，形成稀疏的 token-credit artifact；mask/entropy policy、trajectory revision 与 optimizer update 必须共同版本化。熵与因果贡献不一致、长尾 token 被漏选或方差上升时回退 uniform credit、过程 verifier 或显式 critic。

证据限于 Qwen3 1.7B/4B/8B 和作者 pass@16/效率设置；不证明低熵 token 普遍因果关键，也未建立所有任务、reward sparsity 与异步 rollout 下的收益。 PLATFORM-EVALUATION-SYSTEM 只负责 verifier/evidence calibration；TRAIN-GRPO 拥有 credit assignment。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05965 -->

Trace还可以改变被clip的比率，而不只选择哪些token接收reward。令每个位置的新旧policy log-ratio按gamma*lambda衰减向后累积，再对累积量取exp，以同题组优势驱动更新；一个位置的loss便会沿历史score路径传播。[GRPO-lambda的受限分支](https://arxiv.org/html/2510.00194v1#S3)与直接重权当前token loss不同，但它仍使用终局组优势作proxy，没有获得真实prefix TD error，也不等普通prefix采样的精确importance correction。lambda归零只还原当前token的ratio，不能顺便撤掉负优势clamp等其他recipe。<!-- source-family:SF-2025-ARXIV-2510-00194 -->

给定residual的GAE求和重排，不授权替换residual后、指数累计与clip仍为同一无偏梯度；起点的平均回报也不能不经条件化就当具体prefix的value。须分别保存trace衰减、new/old身份、signed clipping、负优势门与归一人口，原伪码未闭的符号分支不照成执行配方。prefix归约、完整生成/参考、SFT与调参/质量回归均付费；作者有限数学对照仍有任务反退和稳定性下降，未观察额外walltime不签零成本。轨迹身份、数值或质量失配时，关闭这条累计ratio路径，保留普通token-ratio GRPO、完整outcome检查或经校准的critic，而不由更快训练reward签发正确token信用。

按低熵token传播credit与按高熵token集中优化，回答的是不同问题，不能从“更有选择”推导唯一mask。一条[受限图像生成分支](https://arxiv.org/html/2604.02355v1#S5)在每条序列的文本/图像两种token中分别取熵分位数：最低部分关闭reward-driven更新却保留reference KL，最高部分在原signed advantage上加停止梯度的正熵bonus。它改变更新系数与辅助目标，不给高熵token创造正确性；正bonus也可能减弱原负优势甚至改变方向，而共享参数仍可影响未计reward的token。熵计算、分位数和bonus校准均计费，原有限对照中只改一个modality反而退步，按相近quality筛后的diversity不代表全人口保留。支持或质量失配时，回退uniform credit、原outcome-GRPO与可靠verifier，不能由batch上界校准或某个零优势点继承全域稳定/无偏保证。<!-- source-family:SF-2026-ARXIV-2604-02355 -->

图像自回归训练还可把‘选择哪些位置直接计更新’与‘这些位置的更新方向和幅度’拆成两个接口：先将image-code熵恢复到空间网格，用局部熵变化、早期位置及组内同位置表示差异提出少量位置的并集，再消费原组优势；这不同于只按每种token的熵分位数开关reward更新。[受限图像训练对照](https://arxiv.org/html/2509.22485v1)支持这一候选support分支，但熵边缘或低cosine不是真实视觉因果，三份各占10%的集合并集最多30%，不能保证恰好保留同量信用。另用当前policy相对reference的累积log-probability差重权时，权重可负且在两分布相同时为零；它不是普通正权的信用重分配，停止梯度与否会改变实际目标，未闭的初始化和反传配方不直接执行。Mask若同时关闭reference KL，其约束也随support变化；未选位置没有直接loss不等共享参数或后续生成不变。应共同保存空间映射、并集、归一分母、三份policy身份与权重/梯度边界，并独立验最终结构、颜色、复杂组合和实际费用；原局部平均提高仍有分项反退。完整rollout、reference前向、全词表熵、组内比较和回归都付费，不能把少计位置改称少生成图像或省去同等总训练费用；代理、符号或质量失配时，保留均匀support、原outcome-GRPO和独立图像评价，不让‘关键token’名称自签正确性。

<!-- source-family:SF-2025-ARXIV-2509-22485 -->

选择哪些位置获得额外更新，也可以用功能性短语代理，而不只按token熵取分位数：从成功轨迹提取短语，由外部模型与人工标注哪些像是分支、推导或回溯，再将命中位置的原优势改为$A+\alpha|A|$，其中$0<\alpha<1$；正优势被加强，负优势则减轻，而不是两侧都更强惩罚。[一项有限数学推理对照](https://arxiv.org/html/2509.03646v1)提出这条信用接口，却不使短语标注成为真实因果计划边界；其短语频率熵也不是所有策略的语义熵。标注表、采样人口、分词匹配、原advantage及更新规则须一起保存，不能把该文仅中心化的信号与标准化GRPO悄悄混同。过程基础不足的模型有反退，长度、同源成功采样及外部judge会混入判断，故不从相关曲线认证RL必经两阶段或普遍提高探索。Rollout、标注、匹配、全训练与独立终局回归都计费；代理失准或原能力退步时，保留均匀credit、可靠outcome与已验熵/过程分支，不让被标为planning的词自行取得正确性或发布权。
<!-- source-family:SF-2025-ARXIV-2509-03646 -->

若目标只是在基座已有的成功与失败延续之间重分配概率，昂贵在线 RL 之前还可加入一个更便宜的离线基线：先冻结采样人口，用可核终局结果给轨迹有符号权重，仅在高熵位置优化 signed cross-entropy，其他位置保留基座约束。[ReasonMaxxer 的有限数学对照](https://arxiv.org/html/2605.06241v1)支持这种局部替代，但高熵位置仍不是因果决策真值，轨迹级结果广播也没有逐 token credit；负权 CE 无下界，裁权和少量训练不等普遍稳定。基座采样、全概率/熵计算、阈值与 checkpoint 搜索都计费，训练后的分布变化并非严格为零；把所有分歧都替换成 teacher token 的探针又会按构造靠近 teacher，不能由此断言 RL 没有学习或全部效果只是模式放大。支持不足、偏好反转或旧能力回归时，保留 verified SFT、普通 outcome RL 和独立 held-out 校验，不将小离线实验签作在线探索的通用替代。 <!-- source-family:SF-2026-ARXIV-2605-06241 -->

信用范围也可以由固定早期前缀和重新采样的未来定义，而不只在已经完成的轨迹内挑token：先生成完整回答，截取早期prefix，为每个prefix独立采多条continuation，用这些终局结果与原回答结果形成组相对reward，再只让prefix位置进入policy loss，验证停滞后逐步扩大该范围。[PPPO的受限分支](https://arxiv.org/html/2512.15274v1#S3)由此给同一个prefix更多未来观察，不证明早期token具有唯一真实因果信用；共享参数更新仍可改变未直接计loss的位置。其印式仍以整条回答长度作分母，不能改写成按所选prefix数归一的相同目标。固定prefix后的续写、原完整回答与验证集上的范围调度须一起保存；对照中“64条continuation”还另有原回答，长度/生成费与baseline采样不能只按条数等价。局部数学均值提高仍有子任务反退，较少loss位置也不自动节省同比反传和墙钟；全部原回答、重复续写、验证调度、更新与原能力回归均计费。Prefix支持、verifier或质量/总预算不合时，保全轨迹outcome-GRPO/DAPO、固定范围与独立答案验收，不由短prefix或较低reward波动批准无偏value估计和免费推理提升。
<!-- source-family:SF-2025-ARXIV-2512-15274 -->

广播整条 advantage 后，还可按被采 token 的 surprisal 相对整分布 entropy 选择 loss 位置：H>0 时取 RSI=1+logp/H，保一段非对称区间，再按每条被选 token 数归一、空集合零贡献。[受限 RSI 对照](https://arxiv.org/html/2606.31575v1)把高熵与稀有 token 两种压力合到同一 sensor，但单 logit 局部扰动关系不认证全参数 gradient 或真实过程 credit，H→0的统一连续值不采。Qwen2.5 base 三个规模/Math17k 的 b 不同，avg@32 非 pass@32，1.5B AIME 仅+0.11pp、AMC贡献较大；high-JS 是模型变化而非因果重要。全词表 entropy、选区间、rollout 与原能力回归均计费；数值/支持或净质量不合时，保留全 token/已验单侧 filter 与可信 outcome，不由少训练位置批准无偏或免费稳定。<!-- source-family:SF-2026-ARXIV-2606-31575 -->

Test-time投票作伪reward时，位置选择还可与相对entropy带联合使用：每条回答先选少量高熵位置，只在这些位置计算policy目标与reference约束，再以其内部固定分位数提出当步的低/高边界，stop-gradient后惩罚越带。[SPINE的受限分支](https://arxiv.org/html/2511.17938v1#S3)控制的是所选人口的相对分布，不提供绝对探索下界：若所有选中entropy都同为很小值，带宽与两项惩罚也可同时为零。高熵不是过程正确性，投票一致也非真实答案；mask只移除位置的直接loss，shared参数更新仍能改变未选位置和原视觉能力。应一起保存行为policy/投票解析、mask、band刷新/detach、归一分母与KL人口，分别验真实答案、输出长度和原任务，不把transductive适配叫未见输入泛化。全部rollout/全词表读数、适配与独立回归均计费，局部保持仍有负迁移、额外长输出也增费用；多数系统性错、band漂移或deadline不足时，停止更新、保原checkpoint与可信outcome/外部核验，不由较少loss位置或稳定均熵批准无塌缩、免费和安全。<!-- source-family:SF-2025-ARXIV-2511-17938 -->

均匀广播advantage之后，仍可单独选择每条回答对loss贡献多少：在同题组内标准化response长度，先映成围绕1的尺度，再以可学习指数调节长短偏好，经softmax归一为和等于组大小的正权，最后乘到各回答的token loss。这个指数与policy沿同一目标更新，使长度偏好成为训练状态，而不是新的逐token正确性标签；均匀权重仍是长度与质量关系未知时的清楚基线。

[lambda-GRPO的受限分支](https://arxiv.org/html/2510.06870v1#S2.SS3)并未闭合所有输入域：组内长度方差为零、幂底非正或非整数指数时须有明确退路，末端softmax不能修复前面的未定义运算，三sigma也不是任意长度分布的保证。其DAPO对照仅取token-mean聚合，不能代完整DAPO；分项准确率仍有反退，较高entropy不认证真实多样性、较低梯度方差或稳定训练。长度统计、指数优化、全部rollout与独立任务/预算回归均付费，和相同不等各方向梯度相同；域条件、质量或费用不合时回均匀/固定聚合与可信outcome，不由learnable名称批准无偏、免费或普遍推理提升。<!-- source-family:SF-2025-ARXIV-2510-06870 -->

没有逐步真值时，还可只把内部交互图当重权提案：将attention聚成时序DAG，先计算各节点到指定answer区域的加权路径量，再在可达量为正处重归一outflow，从question传播流并按throughput挑选少量token，适度放大其原signed advantage。[FlowTracer的受限分支](https://arxiv.org/html/2606.10646v1#S3)保的是这张非负图上的局部守恒，不是真实推理、value/MLP/residual计算或无偏梯度的守恒；通向错误答案的路径同样可得高分，answer区域与零可达guard须显式定义。原流值直接连续重权或过度放大还会损质量，排名与温和离散mask不能当校准因果贡献，结构delimiter的收益也不可改称语义步骤已验证。额外attention前向、矩阵驻留、图计算、调参和全部rollout/更新均付费，选层/比例与snapshot共同绑定；目标区域不清、代理或独立质量回归时，保留uniform advantage、可信process标签及原verifier，不由更细flow批准步骤正确或普遍稳定。<!-- source-family:SF-2026-ARXIV-2606-10646 -->

位置候选也可由同题不同回答的分布偏离提出，而不只看单条entropy或attention：在相同token position对各自不同prefix的完整词表概率求groupmean，以JS偏离选少量位置，再让原signed advantage进入这些位置的surrogate。[受限分布selector](https://arxiv.org/html/2606.19771v1#S3)读取的是分布差异，不是所采token的语义正确性或真实分叉；不同history、存活长度与tie也会改变mask和分母。单个成员高置信不迫使groupmean同mode，故高JS本身不推出概率接近collision threshold，更不自动取得advantage充分统计或共享参数下的熵稳定保证。应保存policy/prefix、validset、全分布归约、mask/归一与KL生效人口，另验位置消融、任务及原能力反退；温和稀疏的局部收益不批准固定比例普适最优。完整rollout、词表logits/JS/临时存储、backbone反传与独立验证均付费，少loss位置不等相同比例训练净省。历史、mask域或真实质量失配时，保uniform GRPO、已验entropy/attentionproposal与可信outcome，不由分布独特或更细位置筛选批准真实因果credit和普遍稳定。 <!-- source-family:SF-2026-ARXIV-2606-19771 -->

若已有可微的冻结reward model，token信用还可利用它对输入embedding的局部梯度，而不把attention路径或梯度大小直接当成重要性。让前向仍接收实际采样token，反向则经“policy概率加权的RM embedding”作straight-through近似；在token身份与位置可靠对齐时，可把RM输入梯度映回old-policy logit空间。再与提高该采样token概率的score方向取内积，得到方向信用d：同一RM梯度大小可能与实际强化方向相反，负response advantage时还须反过来分配抑制份额。[这一受限方向分支](https://arxiv.org/html/2610.32772v1)因此用signed utility A*d，而不是只取输入梯度范数；它固定已采response与prefix，是连续embedding代理，不是真实离散生成期望reward的精确导数或语义正确性标签。

随后在非负token份额、平均权重为1的约束下，以局部方向收益减去相对均匀份额的KL成本，得到softmax分配；再选温度控制集中度，缓存权重并停止梯度，供原clipped GRPO目标消费。正权重保留原advantage的符号和回答内均值，不保完整policy梯度或有限步行为。理论的非负额外收益只在独立logit、一阶、小步且clip局部线性的代理中成立；真实共享参数、AdamW、gradient clipping与reference KL仍可改变方向，单点单步的正相关验证不将它升级为全程单调定理。格式或无法可靠对齐的位置固定权重1，剩余位置单独归一；没有可分配位置、信号恒定或对齐不可用时，应回原均匀信用。

这个接口要求能读取RM输入梯度，且actor/RM词表语义与response位置映射一致，不能直接搬给只返回scalar的judge或任意不同tokenizer。它额外支付RM反传、全候选词表的分块投影/归约与信用缓存；分块只控制中间内存，不是只看少量候选。有限两模型族、Base/Instruct初始化和LoRA对照支持方向与位置对应的局部价值，但小幅偏好收益没有共同的baseline训练方差，judge/raw win rate也不认证安全或事实。原三H200、相同rollout预算下总GPU时间仍增加约5.7%–9.1%，不由输出较短宣称训练或Serving免费。RM梯度、映射、独立质量或总预算失配时，保留uniform GRPO、可信过程监督与原checkpoint，不让对奖励代理的更强优化兼任真实质量保证。<!-- source-family:SF-2026-ARXIV-2610-32772 -->

视觉推理的token重权还可同时利用“有无图时分数变多少”和“自产token有多意外”，而不把视觉敏感度低直接判为推理无用：在同一自产prefix比较带图/无图的概率ratio，构造有限视觉敏感proxy，再与该token的负log概率分别按回答归一并停止梯度；较低视觉敏感但高surprisal的位置仍可获得额外权重。[PEAR的受限分支](https://arxiv.org/html/2610.32216v1)将互补信号变成正权、在回答内重新归一后乘原signed advantage，负轨迹也会被更强惩罚。这不提供逐步正确性标签；自产token的surprisal不是完整词表entropy，单样本敏感估计也不是视觉真值，均值近一不保原参数梯度。7B配置还同时退火探索增益并加sample-NLL项，不能将全部改善唯一归给融合；分项仍反退，Avg8/16也不是pass@k或多数票。全部带图/无图前向、采样重采、训练和独立任务回归均付费，原训练比GRPO增加约21.5%时间，不由低于另一过滤基线宣称净省。视觉proxy、权重或旧能力失配时，保留uniform advantage、可信outcome与原checkpoint，不用互补分数批准真实credit和普遍稳定。
<!-- source-family:SF-2026-ARXIV-2610-32216 -->

视觉affinity本身不指定该token该奖还是该罚：失败回答也可能先看对图、再推错。因此可先以同层image与原prompt非图位置的prototype差构造相对视觉坐标，再和预测特征一起按正、负response advantage的均值差及组内尺度校准。[OVC的受限分支](https://arxiv.org/html/2610.32324v1)让视觉项的直接贡献随这份结果差额变号或归零，不把相似度认证为真实grounding。它用脱离梯度的正权乘原advantage，在actor minibatch全部有效token上归一均值为1；这不同于回答内归一，会同时改回答强度和回答内分配，不保梯度范数、原奖励目标无偏或共享参数下每token概率方向。GSPO-token让forward ratio仍为sequence值、导数却对应当前token；直接复用同一可微sequence ratio只留下回答平均权重，数值相同不等梯度相同。统计须绑定预测位置、当前actor、各microbatch/rank与固定参数快照，两侧mass不足/常量reward、空模态或混合无图输入须另设资格；不能补成完整通用配方。保持权重multiset而打乱位置的对照支持局部对应价值，校准单独加入也可退步，evaluation seeds不等训练重复或无污染证明。四次额外无梯度统计前向、一次训练前向、聚合/重计算、全部rollout与judge均计费，特定总步时长中的占比不是对baseline的净开销或加速。信号、对齐或独立质量失配时保uniform advantage、可信outcome与原checkpoint，不由保符号、平均权重或更高均值批准真实因果credit、免费或普遍稳定。
<!-- source-family:SF-2026-ARXIV-2610-32324 -->

视觉路由还可同时成为更新强度的提案与独立可微目标，而不只给token重权：把旧policy最后层、与自产token计分位置对齐的attention拆成视觉总mass和图内条件分布，前者汇成正系数缩放原signed advantage；另以未缩放的正advantage为门，让当前attention对齐旧成功轨迹的总mass，并只在有效视觉支持上对齐图内分布。[NAS-PO的受限控制](https://arxiv.org/html/2611.02008v1#S3)分开这两路消费者，不把同一视觉系数再乘对齐项，也不因终局答错就把整条attention作为负目标。成功仍不认证每个读取位置正确，attention分解不是真实视觉因果credit；只在原本答对人口遮盖高低排名区域的敏感差，也不覆盖全部任务。旧/当前QK捕获、attention重建/驻留、JSD反传、校准通信与独立遮盖回归都付费，没有扰图训练分支不等零开销。模态mask、token位置、支持或质量失配时，保原uniform outcome、可信视觉监督与原checkpoint，不由mass升高或平均正权批准grounding和普遍稳定。<!-- source-family:SF-2026-ARXIV-2611-02008 -->

视觉敏感度也可以同时改变回答权重和参与反传的位置，而不是给全部token分配正权：在同一已生成prefix下比较原图与扰动图的输出，按每条回答的平均敏感度缩放原signed advantage，再只让高分top比例位置进入policy loss。[VPPO的有限分支](https://arxiv.org/html/2510.09285v1)因此不同于兼顾surprisal的全位置重权，低分位置可完全没有这一路梯度；高分也只是给定扰动和历史下的模型响应，不是真实grounding或正确步骤。Mask、分数估计、batch归一/退化规则、采样policy及实际DAPO/GRPO归约须共同冻结，不能从正文不同层次的公式补成精确recipe。局部平均与组件对照有收益，也有加入第二组件后退步的任务；按分数选后的gradient分布已改变，期望无相关不保证选后方差同比缩小，更不恢复原目标无偏性。全部paired forward、分数存储/选择、rollout与更新和独立视觉gold回归均计费，不由更少反传位置自签端到端净省；扰动、信用或净质量失配时，保留uniform advantage、原DAPO/可信outcome与独立评价，不由低方差宣传批准普遍稳定与真实视觉推理。

<!-- source-family:SF-2025-ARXIV-2510-09285 -->

没有可靠逐句事实judge时，训练还可从冻结语料取一份更便宜、也更弱的局部信号：对每句只抽第一个有效subject-object pair，忽略relation，将其内容词在固定窗口的共现计数映为有界辅助reward，再按原句span分给tokens，同时保终答案与格式reward。[CorVer的受限路径](https://arxiv.org/html/2605.29648v1#S3)改变的是reward来源与粒度，不把共现当支持证书；同实体的错误谓词仍可高分，一句后面的错误也可能被first-pair遗漏，稀有实体无记录更不等于错误。句子切分、extractor、corpus/index、窗口与token对齐须共同版本化，对齐不可靠时撤回该支信号；小且有界的reward也不保证归一/clip后不能改变优化方向。全部抽取、索引制备/lookup、rollout和更新付费，不同rank、组数或硬件的神经judge对照不能证明纯组件净加速。语料陈旧、关系错误或独立质量回退时，保原outcome训练、可靠事实核验与Unknown，不让更多共现或局部高分取得真实事实authority。<!-- source-family:SF-2026-ARXIV-2605-29648 -->

没有可靠逐 span 真值时，语义分区也可只作更新的结构先验：policy 同时生成内容与边界，将同 span 的 current–old log-probability 变化池化，形成正的、有界原始系数，再按 token 数归一并 detach，重权同一 completion advantage。[受限 prompt 重写对照](https://arxiv.org/html/2610.22264v1)支持 semantic pooling 相对随机分区、固定窗口和逐 token shift 的局部差额，不使变化量成为正确性或因果 credit。归一保 answer-content 平均系数，不保完整 policy gradient，归一后单权重也不再沿用原 clip 区间；首步 current=old 时权重仍全一。边界、offset、old policy 与 wrapper/fallback 共同定义消费人口，概率前向、格式、rollout/render/reward 和训练仍计费；对齐失败或独立质量回归时回 uniform GRPO、原 checkpoint 或可靠过程监督，不由完整 phrase 签发内容正确。<!-- source-family:SF-2026-ARXIV-2610-22264 -->

若 policy 在压缩 history 时自报关键 turn，还可用同题成功与失败 rollouts 校准这份 credit，而不把引用本身当重要性真值：按 retrieved-document 身份或结果重叠匹配被引动作，成功与失败都引用的匹配项撤去正向额外 boost，重复只见于成功或失败的项分别放大原 advantage 的正或负幅度。它不翻转 outcome 给出的方向，也不删除未引用 turn 的原监督。[Self-Credit 的有限消融](https://arxiv.org/html/2610.28388v1#S6)支持失败组对自强化引用的约束，但匹配依赖任务特定 metadata，忽略 turn 间依赖只是近似，文档命中与 judge F1 均不认证因果贡献。Compaction、末段辅助 summary、引用格式门、matching 及完整训练都须计费；非法格式也会改整组 reward，不能仅从较少交互或复用 rollout 宣布零成本。匹配稀少、独立性近似失效或质量回退时，保留普通 sequence advantage、可信过程监督和可追溯完整 trace，不由自引与组内频率签发真实步骤正确性。<!-- source-family:SF-2026-ARXIV-2610-28388 -->

有可执行参照时，可以先问“这条失败程序在哪里偏离参照”，再决定把原 outcome advantage 分给哪些 tokens，而不是把整段错误均匀罚一遍。一条[受限执行信用分支](https://arxiv.org/html/2603.16158v1)先区分编译/运行失败、约束不符和可比较的逻辑失败；后者在同一失败测试输入、同一 instrumentation 下比较候选与参照 trace，由 localizer 提议首个差异的 span，将局部权重归一以保留原 signed advantage 的总量。Reference 不作模仿目标，也仍参与约束、采样和信用，不能称没有教师信息；AST/CFG 相似不证明状态语义对齐，首个差异也不认证唯一根因或无偏更新。合法的不同算法可能被门控排除，错定位又会集中惩罚有用 tokens；较弱 localizer 和部分任务仍反退，执行、参考制备、teacher 调用与训练费用都要计入。对齐无效、没有可信参照或净质量/费用回归时，退回原 sequence advantage、可靠编译诊断或独立过程 verifier，保留多个有效解，不由测试失败替局部因果性背书。<!-- source-family:SF-2026-ARXIV-2603-16158 -->

若环境本身提供局部形式检查，过程信号可以不依赖参照解或另训PRM：完整生成proof后，由Lean elaborator返回tactic边界、局部有效与首错位置，再将有限process差额只加到各tactic的首token，原outcome信用仍覆盖整条回答。[受限Lean训练](https://arxiv.org/html/2606.20068v1#S4)据此分开“这一步在当前goal下可检查”与“完整定理已经证明”；首错后续的统一惩罚是训练约定，不证明每步都是错误原因，首token落点也不隔离共享参数。Process项与outcome项的组中心和尺度须分别保存，不能默改成同一标准化；超时在该预算下未通过核验，不等不可证明。完整生成、REPL/AST、失败与超时、训练及独立任务回归均付费，局部任务仍会退步；边界不可靠、检查不全或净质量失配时，保原outcome GRPO、可信终局verifier与较宽核验预算，不由更密标签签发无偏或普遍稳定。<!-- source-family:SF-2026-ARXIV-2606-20068 -->

形式检查还不等于原问题的语义保持：可编译的statement可能改了量词、隐含约束或目标，模型对自己草稿的批评也不是独立真值。另一条训练分支在同一AR序列中交替生成statement与critique，让下一轮读取完整历史；终局由编译及语义judge给任务奖，中间批评由另一judge给辅助奖。[受限自动形式化训练](https://arxiv.org/html/2510.24592v1#S3)随后对每个迭代的未来奖作折扣累积、逐次裁到声明区间，再把同题多轨迹的全部迭代位置一起标准化，将每个迭代的advantage交给该段tokens。这里改变了return及比较组，不是只为整条回答追加一个reward，也不把模型自称修好当作定理已证明。

裁return可能抹掉目标差额：非负二值奖且gamma=1时，任何未来1都可让更早return饱和，正确critique不必带来最终正确statement；长轨迹还向合组统计贡献更多位置。边界、零方差、最后任务奖的token支持及具体折扣未闭时不补完整recipe，更不声称保持原总reward最优或每步因果信用。连续生成仍逐token求值，约2300到4800token及完整history不是单次前向或免费反思；实际评价/训练judge亦不能借用另一个最强judge的准确率，原statement上的错分不自动代表生成输出误差，收益大于错误率也不认证可靠。teacher、编译、双judge、选题/SFT/RL、长轨迹与独立语义专家回归全计费；judge、停止或净质量失配时，保原形式化、较短有界循环、外部Lean与独立语义审核/Unknown，不由可编译或平均增益批准数学真值与通用稳定优化。

<!-- source-family:SF-2025-ARXIV-2510-24592 -->

静态轨迹也可以提供有限的first-failure信用：在每个expertstate生成多份动作response，按候选index串接，遇与GT规则不符的首步截断，再把轨迹目标与有效prefix的局部权重分开形成训练反馈。后一步的截图仍来自静态数据，这不是模型偏离后环境真的发生了transition；合法的替代动作也可能被GT距离/类型规则误判。[SOLAR-RL的受限GUI对照](https://arxiv.org/html/2604.22558v1)只模拟这种反馈，不能制造未见popup/延迟state或保证正确因果credit。原式总reward对prefix平分差额，未闭合零正步guard，也不保证所谓正prefix最终都为正，故不照录完整reward或单调改进保证。轨迹重组、GT、每步候选、训练与真实环境评价都付费；参照、state支持或质量失配时，保留真实在线transition、原sequenceadvantage与独立过程检查，不用更多静态分支批准部署探索或跨平台可靠性。<!-- source-family:SF-2026-ARXIV-2604-22558 -->

完整失败rollout还可只用于选择负反馈的支持域，而不提前停止环境动作。[MART-GRPO的受限分支](https://arxiv.org/html/2610.32431v1)让冻结VLM看完多视图视频，以最后一个未见恢复的可定位错误区间的右端点保留失败prefix，后缀loss置零；成功项、原组advantage与完整有效token分母不变，保留项不因变少而放大。理想理论要求边界只读prefix、剩余条件credit为零、scene条件独立与分母对保留信息可测，才是reference group estimator的条件投影，保其总体期望并不增covariance；这个reference期望本身未必是真实成功率梯度。实际边界读未来，不自动满足stoppingtime或零残差，局部错误标签更不能认证不可恢复；回溯选择可能改变期望，不能由保分母推出无偏、单批误差更小或clipped/AdamW全程稳定。合法但语义不确定的响应可回全反馈，格式、身份或推理请求失败却报实现错误，不能把后者写成安全fallback。两任务随机prefix/均匀缩放对照复用全训练历史统计，比较近似反馈mass而非相同梯度或总compute；分项held-out仍有退步，test诊断也曾影响event模型训练时长，不授严格未触test。全部完整rollout、mixedgroup过滤/refill、标注/VLM训练与视频推理、actor更新和任务回归均计费，deployment不带VLM不等训练免费。事件、对齐或独立质量不合时保原完整反馈/可信过程监督与checkpoint，不由mask或可见未恢复批准物理停止、真实因果credit与安全。
<!-- source-family:SF-2026-ARXIV-2610-32431 -->

另一种过程训练不必串接虚拟轨迹，而可把expert trace切成独立条件：每次固定问题与专家历史，只让policy为下一步采多份think+action，再以格式门和候选action到参考action的字符串相似度形成局部组reward。这样密化的是专家状态下的更新，think虽不直接参与评分，仍随action的advantage共同学习；相似代码未必等价、等价代码也可字符串不同，不能把action匹配授为推理或执行真值。[DeepTool的受限对照](https://arxiv.org/html/2605.29568v1#S2.SS3)另有错误action/合成error观察制备，但固定teacher history并未覆盖部署policy偏离后的状态人口，切分训练不等消除真实误差传播。部分任务RL后反退，保留thinking同时改变长度/训练recipe也限制唯一归因；参考制备、所有局部rollout、工具执行与完整训练均计费。reference、状态支持或最终质量不稳时，保留真实在线transition、原sequence outcome-GRPO与独立过程验证，不由更细监督或更高action相似度自行批准可靠自纠错。<!-- source-family:SF-2026-ARXIV-2605-29568 -->

若目标错误能在输出中局部识别，还可以在首个违规位置重新比较词表候选，而不借终局reward猜整条轨迹的根因。语言混杂的受限分支先生成完整回答，定位first-confusion，再取该prefix下的确定TopN；每个候选追加短lookahead后由语言检测器评分，以旧概率加权的局部advantage作clipped更新。[TLPO必要对照](https://arxiv.org/html/2604.26553v1)只支持这种可定位、短程可评分属性，不授数学推理或整序列correctness；所有候选同分、归一信号不可用时不能直接除零并批准更新。它不需另训critic，却仍支付完整rollout、各候选lookahead、检测与训练，loss只落该位置也不隔离共享参数或TopN之外的概率变化。英语算中性还是违规会显著改变验收人口，严格口径下准确率仍有退步，不能写‘纠错而零能力损失’。定位/语言身份不可信或任务回归时，保留普通sequence训练、可靠过程监督与原checkpoint，分开验属性合规和答案质量。<!-- source-family:SF-2026-ARXIV-2604-26553 -->

结构化输出还可以按固定 think/answer 标记分成两份 loss 支持集：对正确且格式合格的同题样本，分别以成功 think 长度的组内范围提议压缩 reward、以原模型 answer 长度的容忍带提议保留 reward，再各自做组内 advantage 归一，只路由到相应 tokens。成功样本过少时退回正确性信号；组内成功比例还可只缩放正 think advantage，但这只是当前采样能力 proxy，不是真实难度或过程正确性。Hard mask 分开直接计 loss 的位置，不隔离共享参数和前缀依赖；长度锚也不保证答案完整。[DSS-GRPO 的有限数学对照](https://arxiv.org/html/2603.07598v1)同时改变路由、answer 目标与缩放，不能授各项独立因果，部分能力与答案长度仍反退。边界解析、reference 生成、rollout、调参与训练均计费；边界或质量门失配、必要推理被压掉时，保留普通 sequence advantage、完整 trace 和独立答案验收，不由 think 缩短批准总成本或安全收益。<!-- source-family:SF-2026-ARXIV-2603-07598 -->

分段信用还可由输入可见性而不只是think/answer标签定义：Streaming阶段每次只读已经到达的source与既往thought，最终deep阶段才读全context；对两phase分别给格式/长度的local advantage，同时保留覆盖全target的正确性与效率global advantage，各在自己的token支持上作clipped surrogate。[受限流式训练分支](https://arxiv.org/html/2606.14694v1#S3)要求rollout、old/reference与actor重算使用相同source/target位置和streaming mask，不能用偷看未来context的likelihood当原policy概率。各路先归一后加权、分别clip再相加，也不等先合成advantage只clip一次；分段不证明每个thought已获真实因果信用或共享参数互不干扰。边界、可见frontier、零方差/空段保护、component人口与版本须共同保存，全部初始化、逐轮prefill/缓存、评分和训练都付费。按输入到达重叠的post-input等待不能替全session或完整答案成本；阶段质量、时钟或预算失配时，保原完整context训练、普通global advantage及独立答案验收，不由较短局部长度或一次低等待批准通用实时与无损推理。
<!-- source-family:SF-2026-ARXIV-2606-14694 -->

显式的思考与行动边界还可以只作更新权重的结构先验，而不另造两份正确性奖励：保留PPO原value或GRPO原组相对advantage，降低think段的正loss系数，再用冻结reference的原始logits之负log-sum-exp，经本batch行动tokens标准化后，为answer段提议不同的正权重；最后按权重总和归一。这改变信用落点，不证明行动token才是真正错误原因，分段也不隔离共享参数。这个energy是模型特定代理而非校准不确定性：给同一context的全部logits加共同常数不改变token分布，却会改变它；冻结reference也只固定给定context的读出，不固定训练中变化的prefix人口。[受限多轮对照](https://arxiv.org/html/2605.14558v1)中，完全取消思考更新或过度集中行动权重仍会退步，不能从action-only与reward方差相关推断思考无需学习。边界解析、reference前向、batch统计、全部rollout与训练均计费，不能把无新增参数写成零费用；代理、格式或独立任务质量不稳时，回退uniform信用、保留必要思考更新与原outcome验收。<!-- source-family:SF-2026-ARXIV-2605-14558 -->

结构分段也可以服务于不同的测量目标，而不只压缩推理长度：先生成完整 reasoning 与 answer，再输出独立标记后的数值 confidence；正确性由原 verifier 给二值 reward，置信目标则混合同题 rollout 的正确比例与该条回答的正误，按预测值到这个目标的距离给另一份 reward。两路各自做组内 advantage 归一，只在对应 token block 直接计 loss。这里路由的是监督信用，不是让 confidence 替答案验收；prompt、verifier、confidence parser、混合系数、组人口和格式处罚都进入 objective identity，有限 group 的均值也只是当前 policy 的抽样读数。

把 loss 位置分开仍不隔离共享参数和前缀依赖，后段校准更新可以改变前段生成；要观察真实两路梯度与 held-out 质量，而不是由 mask 宣布优化互不干扰。负绝对误差也不自动具有 strictly proper scoring rule 的概率一致性，有限 group 的目标方差下降更不保证所有参数梯度方差归零。[必要方法与直接反侧](https://arxiv.org/html/2603.09117v1)只支持所测 Qwen3-8B 数学训练中的有限分支，不采用普遍单轨迹 collapse、必然梯度冲突或无损一致校准定理；部分准确率及校准子指标仍有反退，原表 PCE 与 ECE 的序关系还不满足正文同分母定义，须先澄清指标人口与聚合协议，不能照录其降幅。输出协议与不同读出也不能合成同条件因果。完整轨迹、额外 confidence tokens、verifier、组统计、训练和独立校准均计费；解析、组信号或真实质量失配时，保留原 outcome-GRPO、经独立验证的外置校准器和完整答案 gate，不让自报概率兼任安全保证。<!-- source-family:SF-2026-ARXIV-2603-09117 -->

校准还可直接作用于generator在语义答案类之间分配的质量，而不另生成一个confidence数字：从多份续写中建立prompt-specific等价类，按序列likelihood温和重权，再用这些class masses形成可微的evidential辅助目标，与原SFT共同训练。但等价类来自verifier/judge而非模型真值，Dirichlet总strength由采样预算固定，也不等学得epistemic certainty；正确类未被采到而另加入gold likelihood时，实际目标已经混合监督候选，不能继承纯MC解释。必须另验pass@1、语义majority与held-out校准，计入全部采样、聚类/teacherforce和训练费用；等价定义、域移或预算不合时，保留普通SFT/RL和独立外置校准，不由更低校准误差批准答案或安全发布。 [受限原文](https://arxiv.org/html/2610.29832v1)。<!-- source-family:SF-2026-ARXIV-2610-29832 -->

置信监督缺少视觉标签时，还可把视觉描述与后续推理分成不同输出段，用原图与高比例遮罩图的logit变化、以及描述token的entropy构造受限伪目标，再经batch-relative标准化映射给视觉confidence。答案正确性仍由原verifier持有；两份自报confidence的harmonic组合只是训练读出，不是感知/推理联合正确概率。遮罩敏感性说明分布改变，不认证原描述已grounded，batch-relative目标也不能跨人口当绝对perception真值。<!-- source-family:SF-2026-ARXIV-2604-09529 -->

信用落点另可仅在视觉描述段、且组内advantage为负时，按该token伪certainty调节原惩罚；negative advantage是相对综合reward较差，不一定答案wrong，更不授错误原因真值。[VL-Calibration的受限训练](https://arxiv.org/html/2604.09529v1)将双confidence、伪监督与重权共同改变，有限caption judge相关性和ECE不能证明每一模块独立因果或safe release。遮罩第二forward、完整rollout、confidence tokens与训练/校准全付费，局部额外step开销不等总费用；entropy/KL单项还会产生不同失稳。代理、parser、人口或质量回归失配时，保留普通outcome advantage、可信视觉标签与独立外置校准器，不由自报置信替答案、policy或effect验收。

视觉信用还可由另一份image-blind求解读出来提议：让外部文本reasoner只读取问题与模型生成的视觉描述、不读取图像，以其能否答对提供二值代理，再与最终outcome reward组合；最终失败时，只对视觉描述tokens按该代理减弱或加强原group advantage。[受限模态门控](https://arxiv.org/html/2605.14054v1)改变的是proxy与信用落点，不把文本可解认证成真实感知充分，也不保证失败轨迹的组内advantage必负。代理false-negative可能反而触发加强处罚，不能由“保护”名称签发对oracle噪声的鲁棒；分段loss也不隔离共享参数。结构提示的LLM verifier仍会随机误判，有限同底座消融存在推理子任务反退，不能采所有能力同步改善。额外reasoner/verifier、完整rollout、parser与训练均付费；代理支持域、门控方向或真实质量不稳时，保留普通outcome信用、可信视觉标签或独立过程验证，不让更细路由自行拥有真实错误原因。<!-- source-family:SF-2026-ARXIV-2605-14054 -->

感知与推理的训练诊断还须区分‘修改各段loss权重’与‘改变最终reward’。可在有程序真值的合成人口中，分别测图像→canonical表示的感知、给定oracle表示重新采样的推理，以及原图完整任务；后两者的差额不是同一实际轨迹的因果分解，在模型自报感知下评价原reasoning也不是这个oracle反事实。[受限的非对称优化对照](https://arxiv.org/html/2605.29496v1#S3)中，SFT的段权重选择不能直接搬给RL：强化perception token的更新可退步，而加入独立感知reward是另一种目标且也非全任务改善。canonical teacher或selfreward仍是代理，500个test题不代替重复训练与独立选参；全部oracle制作、额外rollout/梯度、权重搜索和训练计费。感知oracle、分段或真实质量不稳时，保原outcome训练、可信感知标签与分项评价，不让更高局部感知分自签最终推理改善。<!-- source-family:SF-2026-ARXIV-2605-29496 -->

另一条 token 重权路径同时改变 teacher 的视觉与提示条件：在 full/null visual context 下，各比较正确与错误 answer hints，得到两份 token log-probability 差，再由 batch-relative 统计调节与普通信号的混合。[PACE 的受限 recipe](https://arxiv.org/html/2610.21671v1)使用 `1.5Δfull+0.5Δnull`，不是 full−null；正的 null 项不能被解释为消除了语言捷径。Pairing 只消去同视觉条件中共享的 additive offset，也不让 teacher 相对分离变成视觉因果真值。保持 advantage 符号和重权均值不保持 clipping 后的参数梯度或 return。四路 teacher、刷新与 batch 统计全计费，部分模型/任务仍退步；代理、模型规模或真实质量不稳时，保留 uniform GRPO、固定权和独立 verifier。
<!-- source-family:SF-2026-ARXIV-2610-21671 -->

没有独立 PRM 时，也可让 token credit 依赖 policy 相对 reference 的后续偏移，而不把整条回答的 advantage 原样广播。[PRL exact-v1 的 Algorithm 1](https://arxiv.org/html/2601.10201v1)先标准化组内 outcome advantage，再从当前位置到回答尾部累加 `log(pi/pi0)`，按温度缩放后从 advantage 中扣除；该局部 credit 作 stop-gradient，进入 token-wise clipped-ratio 更新。这里 `pi0` 是固定 reference，`pi` 是当前 policy，suffix 信号不是对该步骤语义正确性的评分。最优 policy 下的理论恒等式不能自动移交给当前 policy 实现，detach 也不证明与参数依赖 reward 的全梯度等价。<!-- source-family:SF-2026-ARXIV-2601-10201 -->

这增加 reference scoring、后缀统计及粒度选择成本；正文额外 beta-KL 项与 Algorithm 1/Table 6 的 KL-loss=0 配方必须区分，不自行合并。所测数学模型中，7B 的短 segment 16/64 低于 GRPO，而较长 256 略高；1.5B newline 分段又高于固定 256，因而不支持通用 step 粒度或解空间覆盖保证。作者 4 H100、约 15 小时/次运行并非逐方法全部匹配预算，精度与 seed 未披露；未核 Appendix A 证明不作为采用依据。suffix credit、reference identity 或预算未验时保留普通 sequence advantage 与可靠 outcome verifier，需要语义步骤验收则仍交给下面的独立 PRM 分支。

另一种不依赖独立 PRM 的 signal，是在已生成推理中将有限可解析 span 换成 placeholder，再 teacher-force 原 answer，测其概率下降；将这份 answer-dependency 信号映射成有界权重，乘回原 group advantage。outcome verifier 仍决定正负方向，负 advantage 也会被重权，不能只解释成“奖励正确步骤”。它改变的是局部更新幅度，不像 prefix 重采改变 continuation 人口，也不等于识别真实因果步骤。 [必要机制与反侧](https://arxiv.org/html/2602.09331v1)。<!-- source-family:SF-2026-ARXIV-2602-09331 -->

placeholder 可能引入 OOD 输入，原 answer 依赖某 span 也不证明该 span 正确或删除具有因果效用。有限算术/句子 parser、span 数与概率归一共同限制适用域；受测代码任务反退、不同模型统计支持不一致，而且额外 forward 将训练时间增加约32–74%，不能称总训练省算。parser、信号或预算不稳时，保留原 sequence advantage、独立过程 verifier 或不重权；正确性继续由终局验收承担，不将 dependency 传给 token truth。<!-- source-family:SF-2026-ARXIV-2602-09331 -->

视觉推理还可以让局部更新幅度依赖一份 spatial proxy，而不是让整条 outcome reward 替每段观察验真。先按图像结构提议区域、用有限干预选择与视觉任务相关的 head，再测生成 token 与这些区域的 Q/K 相似；按固定段落边界聚合后，以有界权重乘回原 signed group advantage。高权重会放大正奖励，也放大负向惩罚；相似性、笔画强度和段落分隔都不是独立因果信用或可靠 PRM。

`arXiv:2603.27375v1` §3–4的局部对照支持这条代理—落点分工，却不证明真正使用了视觉证据或所有任务改善。段数、长度及有界映射会改变总 credit尺度，不能混入其他分支的守恒保证；额外头/区域扫描、QK读出、相似矩阵、解析与完整训练均计费。Head/region身份、数值/分段或下游质量失配时，保留普通outcome advantage、可信视觉标签和独立过程验收，不由attention代理或不改backbone FLOPs批准真实归因与零费。<!-- source-family:SF-2026-ARXIV-2603-27375 -->

有可核验的外部检索观察时，还可以把信号定义与信用落点分开：同一证据增量既可加进整条轨迹的reward再标准化，也可在同题同搜索步的有效组内形成signed residual，叠加到原outcome advantage，只分给实际执行query的tokens，工具观察不计policy loss。局部总mass与其token支持集须绑定，缺失执行记录、span无法对齐或组内无方差时退回原global credit；终点同分时局部仍可更新，却不因此取得步骤真值。[受限检索信用对照](https://arxiv.org/html/2610.10179v1)区分passage覆盖、依赖解锁与答案字符串命中；alias不等grounded，依赖规则也不保证更好信用。保signed mass的置换支持动作对应的有限价值，但筛掉部分outcome组同时减少更新量，未匹配strength不能授唯一因果；条件coverage曲线更不证明证据使用改善。标注、索引、全部rollout、事件映射/评分与训练均计费；grounding、对齐或质量回归时保留可靠outcome-only、独立process verifier和原完整trace，不由覆盖奖励批准答案支持。<!-- source-family:SF-2026-ARXIV-2610-10179 -->

引用支持也可先从最终文档回溯到“哪一步先让它可见”，而不按每次重读重复发信用：规范化 URL 后，把训练参考中的实体或关系支持分给被引用的文档，再记到本轨迹首次暴露该 URL 的 action；搜索结果已显示地址就可能拿到这份信用。[受限 provenance 分支](https://arxiv.org/html/2607.11172v1#S2)因而偏向发现，不证明该步实际阅读、因果使用了文档，更不是全球最早来源。可由小于一的有界 credit c 构造乘子 1+sign(A)c，再乘到原 signed advantage A：正侧放大、负侧减罚、零侧仍零，保留的是每项系数的方向，不是原策略梯度无偏或终局结果不变。每步 credit 总量的界也不能直接当实际更新的界，同一 step 的 token 数、重复支持与 gradient norm 仍会改变总作用。训练图、支持 judge、引用/URL 身份、首次曝光与 action-token 支持集须共同保存，图外有效证据、未解析地址和 judge 错误不能自动判无贡献；全部搜索/回读、合成与后置验证、训练和独立答案回归都计费。映射、支持或净质量失配时，保原 outcome-only、可信过程核验与完整 trace，不由 citation、首次出现或不翻符号批准真实因果信用、事实正确及免费训练。

<!-- source-family:SF-2026-ARXIV-2607-11172 -->

当有可用 PRM 时，可以把局部质量与整条轨迹是否成功分开给权：先按生成 entropy 的峰划出候选 segment，用 PRM 评价各段并把段内信号广播到 tokens，再叠加由同题 rollout 的 outcome 决定的 trajectory shift。这样，同一条成功或失败轨迹内仍可能有不同局部权重，而不是让 PRM 替代最终答案的验收。[PRPO 的有限配方](https://arxiv.org/html/2601.07182v1)用固定 uniform prior 的均值/标准差变换 process score；这是尺度选择，不代表 PRM 概率已校准，entropy 峰也不是语义步骤边界的 oracle。分段方式的直接消融会明显退化，PRM 错验或尺度漂移还可能把局部错误放大，作者也未给出完整的无 collapse 保证。额外 PRM serving、scoring 与训练时间须和 outcome-only 基线分账，部分测试仍有反退；分段、PRM 资格或净收益未验时保留普通 sequence advantage 与可靠 process verifier，而不因更细粒度就宣称更正确。<!-- source-family:SF-2026-ARXIV-2601-07182 -->

没有逐步标签时，过程模型也可从同一批交互的终局偏好中更新，而不把终局分数直接广播给每一步：先按轨迹结果形成偏好对，训练一份概率模型，再用它相对采样旧策略对某个环境动作的 log-probability 差，提出局部奖励。这里一个动作可以包含整段推理与工具调用，粒度不等于单个 token；轨迹偏好约束总倾向，却不能唯一识别每步的因果贡献。[这一受限在线分支](https://arxiv.org/html/2509.19199v1#S3.SS1)将局部与终局信号分别归一后混合，因此须分别固定过程模型、旧策略、参与步骤和统计人口；混合加法不是最终失败轨迹的硬门，也不保证局部正分对应正确动作。仅给旧策略概率下界，不能限制过程模型趋零时负 log-ratio 的绝对值；静态 reference 与旧策略不同，亦不能通过令旧策略等于当前策略消去它们的差。打印的更新时序与强理论保证未闭时，不照录完整配方或把局部实验当无偏、最优策略不变及稳定性的证明。偏好制备、过程模型训练与全步骤打分、双模型状态、环境交互和独立回归均付费；代理漂移、真实结果回退或净费不合适时，关闭辅助项，保留可信终局奖励、独立过程核验与原有轨迹更新。

<!-- source-family:SF-2025-ARXIV-2509-19199 -->

细分信用还可以保留整条轨迹的正负方向，而只调整各步骤的更新幅度：先取终局 reward 相对组均值的 advantage，再用过程模型评价动作意图、动作及前后图像，以训练集动作类型先验与近期 policy 分布的有界偏移修正评分。按步骤 token 长度减去轨内均值后，偏差以原 advantage 的绝对值缩放、加回各步；最后按原轨迹正负号分别裁剪到非负或非正区间。这与直接把局部 PRM 分数当 reward 不同：相对优秀轨迹里的坏步骤可少奖励，相对较差轨迹里的好步骤可少惩罚，却不会仅凭局部评分翻转整条轨迹的方向。居中只在最终裁剪前提供长度加权零和，不保证裁剪后总信用严格守恒，也不证明步骤具有真实因果贡献。<!-- source-family:SF-2026-ARXIV-2601-05688 -->

[这一受限动作轨迹对照](https://arxiv.org/html/2601.05688v1)在 Qwen2.5-VL 3B/7B、7B FinePRM 与每题24条 rollout 下提供局部支持，标记图像再回读的流程本身复用既有路线。随机 PRM 或移除动作类型约束在部分任务并不退步，7B 的 PlotQA 55.84 仍低于原模型63.44，不能宣称更细评分或动作 regularization 普遍有效。过程模型数据制作、训练及在线评分均需付费；作者使用16张A800 40GB，不等于各方法端到端预算已完全匹配。动作先验漂移、过程错验或下游质量回退时，保留普通 sequence advantage、可靠 outcome verifier 和原 PRM 分支，不用更细信用签发正确性。

教师信号进入的时点还决定谁能改变组内排名。若在组归一之后注入，verifier 已先决定比较顺序；若先把教师相对 anchor 的路径分数与 verifier 奖励合并，样本排名、组均值与尺度都可能改变。[UECR 的受限分支](https://arxiv.org/html/2609.28385v1#S4)另用全词表教师 entropy 调节 token 信号，在每条回答内部重新分配 verifier 分量，投影只保持该分量裁剪前的总信用与符号，不约束合成优势的符号或裁剪后更新。额外教师前向和词表统计都有费用；两种 Qwen3 的非思考数学任务只显示小幅平均改善，个别切片仍偏向旧基线。只允许 verifier 决定排名时，继续用后置辅助信号或原 outcome 路径，不把教师偏好当新的正确性来源。<!-- source-family:SF-2026-ARXIV-2609-28385 -->

没有独立 PRM 时，还可在训练 rollout 中构造受控分叉：先生成纯文本路径，在非收尾区域的 clause 边界选高 entropy 位置，再按 hint 的条件 likelihood 采样位置/hint 对，插入工具提示并执行代码后续写。训练树的叶子仍由最终答案 verifier 评分；内部节点取后代叶子的均值，span advantage 同时比较全树均值与父节点均值，再广播给该 span 的模型 tokens，工具返回不进入 loss。这是 tool-hint 改变条件后的树内效用 proxy，不是 iid GRPO 组，也不证明工具调用具有唯一因果收益；树只用于训练，测试不必继续执行同一搜索树。<!-- source-family:SF-2026-ARXIV-2601-08274 -->

树需要额外候选、hint likelihood 探测、代码执行与 outcome 检查；用15个叶子估值、仅抽8条路径训练，不等于8条独立 rollout 的总预算。局部对照支持该树中细分信用的取舍，扩大树在某些任务仍退步；论文 Eq7 的简略目标表达不足以核验完整梯度实现或无偏性。Entropy 不是语义步骤 oracle，hint、sandbox 截断和有限叶子也会改变估值人口。工具资格、分叉或预算不可靠时，保留完整 response 的 sequence advantage、可靠过程 verifier 与普通独立 rollout，不把更多工具使用本身当成更正确。

不依赖工具 hint 的树式探索还可以把局部分叉与全局重启分开：在已有路径上用候选 token 的加权 embedding 相似度和词表 entropy 组成分叉指标，同时保留从 root 独立重采的概率，避免所有预算困在同一前缀。叶子仍由终点 verifier 评分，内部节点取经过它的叶子奖励均值，段信用用两端均值差；对较长正确兄弟路径，还可在与最短正确路径分歧之后缩小正 advantage、加重负 advantage。这是采样与长度偏好的联合启发式，不是正确步骤的真值。<!-- source-family:SF-2026-ARXIV-2601-05053 -->

[ROSE 的受限对照](https://arxiv.org/html/2601.05053v1)提供这一替代分支，却没有证明自适应共享叶子等同 iid rollout 或原 policy-gradient 无偏。其全双和相似度指标实际非正，不能因名为 semantic entropy 就当作标准语义不确定性；静态 embedding 也不识别上下文等价。更强长度校准会损失 pass@8，部分数学切片仍落后其他树方案；同叶子数不等同总 token、评分和训练时间。分叉探针不稳或预算不合算时，独立完整 rollout、普通 sequence advantage 和可靠 process verifier 仍合理。

分叉还可以包含生成的新视角，而不只改文字或工具hint：让视图生成器提出额外观察候选，回答模型沿这些分支继续推理，叶子终答/格式反馈再沿树回传、在同parent组内形成比较。[SpatialDreamer的受限分支](https://arxiv.org/html/2512.07733v1)中的图像是想象提案，不是对原场景的新真实测量；若内部值逐层取直接children均值，不等所有后代leaf均匀平均，大小不同的子树会有不同隐含权重。应共同保存原图/想象图provenance、生成器与treepolicy、拓展/停止budget、回传平均规则和token消费映射，不能从更多视角或reward较高批准几何真实、过程因果正确与无偏policygradient。Episode格式/正确和toolcall成本反馈也不保证已计全部生成或训练费用；局部空间任务仍有反退，合成SAT样本与真实人口须分开。全部teacher、视图生成/失败枝、树驻留/答案验证、RL和独立原始场景/旧能力回归均费；视图支持、信用或净质量不合时，保原观测、较窄显式工具、独立完整rollout与可信终局verifier，不由子树均值和较少policytokens批准免费多视角、全域空间理解和收敛保证。

<!-- source-family:SF-2025-ARXIV-2512-07733 -->

树还可以决定哪些题进入相对更新，而不只为整条路径细分credit：在同一parent下把children作为比较组，以各自后续rollout的终点结果估计局部reward，过滤几乎无差别的组；若一题的有限搜索没有找到正确终点，可改用带可信答案制备的teacher轨迹做SFT，而不把全零相对信号硬算成过程真值。[一个受限视觉推理分支](https://arxiv.org/html/2511.10279v1#S3)把树内比较与失败题的监督恢复分开，有限树未成功不等题无解，后代均值也不是该步骤的因果正确性。分叉/过滤会选择更新人口，reward非线性变换虽保次序却不保证更大方差或无偏GRPO，teacher错误仍能通过SFT进入模型。数据、teacher/答案权限、tree policy与budget、局部分组和两类更新量须共同保存；等epoch不等搜索与监督费用相同。全部teacher生成、失败/成功树、训练和独立outcome回归均计费，原消融并非各域单调改善；支持不足或净质量不合时，保普通完整rollout、可信SFT及原outcome-GRPO，不由更细过程分数或找到一条正确支路批准普遍收敛与免费训练。

<!-- source-family:SF-2025-ARXIV-2511-10279 -->

树的分支还可以由同题已经成功的action提出，而不只随机选择中间节点：当另一条轨迹到达相同的充分决策状态、拟选动作又不同时，保留它的真实prefix，只替换这个action并继续自主rollout；guided sibling与原轨迹的终局差给分叉后token信用，成功action另受有限模仿监督。[TriGRPO的受限分支](https://arxiv.org/html/2611.02706v1#S3.SS3)把自主采样与成功引导的比较人口分开，历史任务基线只用自主轨迹更新，不让guided结果直接成为自主成功率证据。显式branch credit不回写共享prefix，并不等于branch结果对root完全无影响，因为原组归一化还读取全树结果。固定policy下成功条件化动作的期望收益需要真正同态与合法后续采样，经验bank或相似观察不能自动取得这份资格；精确匹配、环境可恢复和horizon支持不足时不应复用这个反事实。所测消融支持局部suffix信用边界，不能断言所有prefix信用都无效，部分任务与跨家族仍退步。银行/历史状态、分支生成、环境恢复与验证、BC/RL和全部回归均付费，prefix共享与到最佳checkpoint的token数不认证等质量墙时；无成功支持、不可逆环境或净质量不合时，保独立完整rollout、原同题基线和可信终局verifier，不让引导成功当作新过程真值或无偏更新证明。
<!-- source-family:SF-2026-ARXIV-2611-02706 -->

树式采样之外，还可把不同路径到达的相似中间状态放进同一候选类，保留各自实际prefix，共享后续终局样本的成功率估值并重新分配扩展预算。此时须分开两类比较：从相似状态离开的真实生成边，比较下一步的结果；到达同一候选状态的路径，则比较已走长度。共享估值不意味着曾在另一prefix真实生成同一动作，虚拟连接不能替代原behavior概率、实际edge与终局checker。

[GraphPO的受限分支](https://arxiv.org/html/2606.18954v1#S4)用路径摘要和embedding提出等价类，但cosine接近不证明未来value相同；它的稳定类、独立且不重叠续写假设，不能由阈值或去环自动获得。误合可把错误信用传给不同状态，父子novelty门也未必识别这类跨路径错误；更强共享与过宽合并均会退步，不能授无偏PRM或必减方差。摘要/编码、全部分支与验证、合并搜索及训练回归均付费；类稳定性、provenance或净质量失配时，保各自prefix、树式/独立rollout和可信outcome，不把较短轨迹或更多共享当无损探索和净推理加速。

<!-- source-family:SF-2026-ARXIV-2606-18954 -->

训练候选也可以围绕完整程序版本形成树，而不只在token前缀处分叉：节点保存当前代码、编译/测试反馈和从它继续修订的失败次数，选择器以奖励与失败历史提出下一节点，再让policy生成修改并把结果加入树。树只在训练期生产轨迹，部署可以不保留这份搜索；但被选节点与共享祖先带来相关性和选择偏差，不能继续把它们当普通独立on-policy组，轨迹必须携带程序/反馈、producer revision与选择状态。

[TGPR的受限提案](https://arxiv.org/html/2510.06878v1#S3.SS3)用CodeBLEU与测试通过比例、另训RM形成选择信号；相似度不是语义正确，RM相关也不认证每个score。两项相加可超过1，直接放入含1-R的Beta参数可失去正值域，未披处理时不采用完整采样recipe或理论posterior解释。训练人口表述有张力、树与奖励的组合未隔离树本身的因果，测试通过仍只覆盖给定tests；全部teacher、分支生成/失败测试、树状态、RM与policy训练及独立代码回归都计费。参数域、数据隔离或净质量不合时，保留独立rollout、直接测试反馈与原GRPO，不由training-only树或高同源reward批准免费推理提升、无偏更新或代码安全。<!-- source-family:SF-2025-ARXIV-2510-06878 -->

Process reward、step verifier 或更细粒度 credit assignment 可以提供局部信号，但会增加标注/evaluator 复杂度，并引入新的 exploit surface。

过程信号还可以由正在行动的同一policy生成，却先只拥有guidance权限：每轮根据已见history给正/中/负的简短自评，再据此生成动作；训练时另将这份polarity映射为有界局部值、沿trajectory求和，以阶段系数加到原environment outcome上，之后仍做同题group归一。这不是独立步骤真值或由模型接管终局验收。一个[受限分支](https://arxiv.org/html/2604.03098v1)先让guidance随原outcome训练，随后提高其辅助reward权重，末期再退火；“能指导动作”与“获准改变训练目标”是两个接口，schedule按训练step预设，并非已校准的动态可靠性证书。<!-- source-family:SF-2026-ARXIV-2604-03098 -->

这会增加guidance生成、轨迹token和非平稳reward状态，未经长度归一的polarity总和也可能随episode长短改变辅助压力。所测text-only三个环境中，立即使用满强度内部reward低于仅guidance，离线强教师guidance也不能稳定迁移；这些反侧支持保留warm-up与独立outcome，不证明唯一schedule或通用自我改进。同update数不等总生成/环境费用，硬件与训练seed未披露。自评漂移、额外成本或最终success回归时，应关闭辅助reward、保留原outcome-GRPO或可靠process verifier，不能用更密的自评分数批准部署。

也可以在训练时让多个 listener 仅消费 speaker 推理的部分前缀，续写后按其答案与 speaker 原答案的匹配数构造 reward，再把这种可执行性信号与正确答案监督分工：先做 GRPO，后单独做 answer-only masked SFT 并合并适配参数。匹配只表示给定 listener、前缀切分和续写协议下的一致性，双方可能共同答错，不能签发内部 faithfulness 或真实因果推理保证；后阶段不对 reasoning tokens 直接计 loss，也不意味着共享参数不受影响。[受限对照](https://arxiv.org/html/2602.16154v1)中，单用匹配信号会牺牲准确率，单用 correctness 又可能降低 hint 使用；hint/AOC 指标本身只检验有限行为 proxy。listener 续写、样本筛选和第二阶段训练均需计价，部署只保留 speaker 也不抹去这些成本；共识误验、协议迁移或准确率回退时，可靠 outcome-only 训练与独立过程 verifier 仍是有效分支。<!-- source-family:SF-2026-ARXIV-2602-16154 -->

当训练环境另有一个已知的隐含目标，而中间动作主要是在收集信息时，也可以不用独立PRM，而在相邻交互history下，让当前policy为同一个目标打log-probability分，取两次读数的差，再把其正部分与终局outcome、格式/重复及每轮成本一起组成reward。组内advantage按turn计算，只广播给该轮policy生成的tokens，环境返回不进入policy loss。这把“对已知目标的概率读数增加”作为局部训练proposal，不把模型confidence变成真实Bayesian belief或步骤正确性；目标标签由训练环境持有，不能让部署agent凭空获得答案，使用答案与模拟响应的lookahead也只是特权诊断。取正后的差不再是原始未截断的potential差，不能据此承诺policy-invariant shaping或无偏信用。<!-- source-family:SF-2026-ARXIV-2602-12342 -->

这条分支支付额外target likelihood求值、标签与模拟器成本，并把校准、reference选择和reward scale变成训练接口身份。固定一个参考目标可能压制多个同样有效的解；probability差的幅度也不受终局reward范围约束，过强shaping在[受限长程交互对照](https://arxiv.org/html/2602.12342v1)中会使训练崩溃。原对照保留效率惩罚并为outcome-only基线调学习率和loss聚合，但同时改变局部reward与turn credit，不能把全部收益归给其中一项；同轮比较仍须满足后文的history/group合同。标签不可得、校准漂移、多解被挤压或额外评分不合算时，保留可靠outcome、独立process verifier或普通trajectory advantage，而不是让概率读数签发真实客服效果或免费探索证书。

互动成本还可以用行为形状作辅助罚项，而不直接罚每次向用户求证：连续提交需用户反馈的回合与尚未成功就提前终止，分别触发不同惩罚，后者可按剩余回合预算缩放。这会改变求证、环境探索与停止的训练信用，不是从回合类型检测真实information gain或过度思考；连续求证可能必要，剩余预算也不证明继续一定有用。[有限对照](https://arxiv.org/html/2602.11351v1)中完整组合的部分成功率低于去罚项分支，用户调用占轨迹比例也不等工时或满意度。模拟用户/reward身份、行为SFT、rollout与评价费用须分账，不能以相同epoch授等总成本。罚项误伤必要反馈、合法停止或最终质量时，降低/关闭辅助项，保留原outcome reward、明确用户预算与真实执行门禁，不把代理优化当用户意图已完成。<!-- source-family:SF-2026-ARXIV-2602-11351 -->

没有可信逐步标签时，也可以不增加局部reward，而只软减成功轨迹中的部分正credit：用当前policy给已采token的surprisal减去该位置完整next-token分布的entropy，再加固定阈值项，提出context-relative tail风险；只对正advantage乘随风险下降、但仍大于零的权重，负advantage保持原惩罚。[受限TACO分支](https://arxiv.org/html/2607.07976v1#S4)因此不同于按外部evidence给span判对错，也不是推理时删掉低概率token；稀有不等错误、低entropy不等校准，风险分数没有取得token正确性oracle。三模型精确首版的数学训练支持有限收益，较大阈值会误伤有用稀有行为，较长输出和较低entropy也不证明更好探索；600-step反侧只测一模型，未披露训练重复不能用多答案采样代替。完整词表entropy、rollout/训练、阈值选择和独立最终/过程回归仍须计费；局部代理失准或质量退步时，降低/关闭重权，回原sequence advantage或可靠process verifier，不由tail分数批准所有局部推导正确。<!-- source-family:SF-2026-ARXIV-2607-07976 -->

有外部 evidence 与可解析步骤时，还可以让同一 outcome advantage 的正负方向决定 span 权重：正 advantage 对 evidence-supported step 保留完整权重、对 unsupported step 折扣；负 advantage 则对 unsupported step 保留完整惩罚、对 supported step 折扣，再把步骤标签映射到其 token span。它减少正确局部步骤因错误终点承受的惩罚，却没有鉴定模型真实内部推理；parser、step-to-token 映射、evidence 来源与 verifier checkpoint 都是训练信号的身份。离线 gold evidence 或参考推导不能冒充部署 oracle，错验与遗漏会把局部标签放大成错误更新，额外 attribution calls 也要计价。[受限多跳问答对照](https://arxiv.org/html/2602.03507v1)中，综合指标改善仍伴随部分正确率下降，不能授予全面 Pareto 改善或必无幻觉；无可靠证据、步骤无法对齐或验收回退时，保留普通 GRPO 与可靠 process reward。<!-- source-family:SF-2026-ARXIV-2602-03507 -->

有可信结构 reference 时，还应先对齐跨 rollout 的元素实例，再分配局部信用，避免同类不同块的质量互相抵消。缺失元素没有现成 span，仍需显式反馈及单列的边界代理；同质但不完美的组也不能因相对分差为零而丢掉改进信号。对已匹配块，可按 signed credit 将权重集中到正确或错误 span，同时保该块的系数总量；这不是保完整梯度或识别逐 token 因果。[受限文档解析对照](https://arxiv.org/html/2610.21979v1)中，单独 span 重权多数切片未改善，需与实例级反馈配合，部分组件仍不优于原方法。Reference/序列化、reading order、重复文本和省略代理可能误对齐，标注、匹配、评分、生成与 actor 训练均付费；资格或净质量不可靠时回原 sequence advantage、可靠 process 监督及独立终局检查，不让局部对齐分自行批准正确性。<!-- source-family:SF-2026-ARXIV-2610-21979 -->

局部 verifier 还可以改变 rollout 的条件人口，而不只改变已生成 span 的权重：找到首个被判为不受 context 支持的句子后，保留其前缀、从该条件重采 suffix；原/新路径因此共享一个条件状态，结果差可形成受限的对照信号，不保证新 suffix 更好或识别内部因果。[FaithRL exact-v1](https://arxiv.org/html/2602.05897v1)以 HHEM-2.1 作 sentence verifier，完全通过的路径另从原 prompt 独立采样，八条初始路径扩为十六条，不等同 token、judge 或总计算预算。该方案把 context support 与 answer outcome 分开，部分问答准确率仍退步；其“information gain”惩罚实际控制句数、长度与重复，不能当作信息论量。截断、parser 与 verifier 错判会改变采样支持并放大偏差；资格或预算不稳时，应回退独立完整 rollout、可靠 process verifier 与原 sequence advantage，不能从共享前缀就取得无偏 credit 或必无幻觉保证。<!-- source-family:SF-2026-ARXIV-2602-05897 -->

若没有可信的逐句 verifier，也可用当前 policy 在候选 prefix 下的有限续写结果定位经验分叉：某处出现成功 suffix 就向后搜索，全部失败则向前搜索，在有限 anchor 上近似找到可恢复性下降的位置。内部节点按 children 的 outcome 均值形成 branch credit，与叶子所属 trajectory 的相对 credit 混合；再只对提议的 critical suffix 放宽负 advantage 的 lower clip，保留正 advantage 的 upper clip。这改变条件采样、局部 credit 和负向更新窗口，不是识别真实 first error 或证明其它 prefix 已无解。<!-- source-family:SF-2026-ARXIV-2602-09598 -->

例如，某个前缀之后，每次独立续写都有 10% 的机会补救成功。只试四次，四次全败的概率仍是 `0.9⁴ ≈ 66%`。搜索会因此向前退，把一段仍有救的文字也划进要重点惩罚的后缀。即使最后的判题器完全可靠，这种定位误差也不会消失；它来自用有限次续写替代对全部后续路径的判断。

[ELPO 的必要机制与反侧](https://arxiv.org/html/2602.09598v1)只在确定性代码/数学环境提供受限支持：有限 Pass@k 依赖当前 policy、decoder 与预算，稀少成功可能被判成不可恢复，多错交互也不由单边界涵盖；同 rollout 数不等同 token、工具或总训练成本。定位错误会把更强负更新施加在错误 span，entropy-gap 与分支预算也需校准；局部 clipping 消融存在表文不一致，不据此签发稳定性保证。采样支持不足、工具反馈不可靠或额外预算不合算时，保留完整独立 rollout、原 clipping 与可靠过程 verifier，而不把经验失败变成语义错误真值。<!-- source-family:SF-2026-ARXIV-2602-09598 -->

局部分叉还要决定把有限续写预算投给哪些失败 prefix，而不只定位单一边界：可用“深度偏好×有限 K 次续写至少一次成功的经验 recoverability”形成采样 proposal，在难以从 root 到达与仍有机会恢复之间取舍。只以相对深度拟合的 logistic sensor 不是每个 prefix 的真实成功概率；K、decoder 与刷新人口变化都要重验。main root 轨迹和条件辅助 suffix 分别形成 advantage 与归一，再用显式 λ 控制两流比例，避免失败数量或分支数改变时静默淹没主信号。辅助 prefix 的 gradient mask 只限定 loss 人口，不免除 prefix forward 或额外串行采样，也不把局部更新变成整个 root 分布的无偏估计。[受限 DEEP-GRPO 对照](https://arxiv.org/html/2602.14169v1)支持这项预算/人口分工，不保证不可恢复失败也能获得有效修正；恢复信号不可靠、额外费用不合算或局部训练退步时，保留普通 root rollout、原 sequence objective 与可靠 verifier。<!-- source-family:SF-2026-ARXIV-2602-14169 -->

多轮回答还有一种更早的信号错位：模型已经能在合并后的完整用户条件下解决问题，却在含旧回答的历史中继续沿用过时推理。此时可以先用同一个 outcome verifier 筛选“完整单轮表现优于原多轮历史”的训练支持集，再对历史条件下采样的同一最终回答，计算 frozen reference 在完整条件下的长度归一 likelihood，将它作为辅助 sequence reward 加到原 outcome 上。Anchor 改变的是候选回答相对完整条件的偏好，不是把历史删掉，也不把 reference 的流畅性升级为正确性或 token 级因果 credit。<!-- source-family:arxiv:2603.04783v1 -->

这个分支增加完整条件构造、预筛 verifier 与 reference scoring 成本，并受单轮能力上限和过滤偏差约束；完整条件本身遗漏更新或 reference 仍坚持旧答案时，anchor 也会误导。[受限多轮对照](https://arxiv.org/html/2603.04783v1)只覆盖可合并条件的合成数学、代码及摘要任务：去过滤消融下降，Qwen2.5-7B 的一项 refinement 结果仍略低于普通 GRPO，不能据此承诺所有多轮 RL 都应替换。未知事实、主动澄清或外部状态持续变化时，保留可靠 outcome/process verifier、明确上下文更新与普通 GRPO；辅助似然不能创造原模型未具备的能力。

只有 outcome 标签且同题组同时含正误 rollout 时，还可把 policy 自身 hidden states 当作局部更新 sensor：按重叠 span 比较两类隐藏态分布，为每个 span 取到反方 span 的最小 Sinkhorn 距离，再以重叠 span 的最大权重乘原 sequence advantage。Outcome verifier 仍决定正负方向；分布差异只是 credit proposal，不证明某个 token 因果地造成错误，也不等同外部 PRM 或字段真值。无反方样本时恢复原 GRPO。<!-- source-family:SF-2026-ARXIV-2604-23318 -->

它增加隐藏态存储、span 对齐与 Sinkhorn 计算，默认全组归一还会改变跨 rollout 的梯度幅度，不能称为守恒的 token 分账。[exact-v1 §3–6](https://arxiv.org/html/2604.23318v1)的距离排序定理依赖有界隐藏态、分布差异超过采样噪声等条件，best-observed 数学/代码结果和额外训练时间不证明同总预算普胜。组内无正误混合、表示漂移、对齐或成本失控时，应回退 sequence advantage、可靠过程 verifier 或显式 critic，独立验收最终 outcome。

完整回答若含多个可解析的结构字段，终局 reward 广播还会把一个字段的错误分给其它字段。一条条件分支先按输出 schema 定位字符区间，再依据累计解码 offset 映射到 token span；对各几何字段分别构造组内相对 advantage，仅把该字段的信号送回相应 span，语义与格式背景另按明确规则混合。这里训练信号的身份不只是字符串位置，还包括 parser 版本、字段边界、char-to-token 映射和每组样本支持。字段组的归一与整条回答在 rollout 组内归一不是同一个分母，也不同于一条回答内部候选集合的 Shapley 分账。<!-- source-family:SF-2026-ARXIV-2604-21160 -->

这需要解析、对齐与字段 verifier 的额外成本；malformed 输出、跨字段 token、重叠 span 和零方差组应有显式 admission/回退，不能把不可解析部分静默当作已审结果。这些是工程要求，不是论文已验证的完整防御。预测的 3D 投影与预测 2D 一致只说明内部一致性，落入 GT box 也不等于关键点坐标正确，最终几何质量仍需独立验收。[受限 Point-VLM 对照](https://arxiv.org/html/2604.21160v1)中，单用字段 credit 的 3D IoU 略低于广播，加入一致性分支才局部改善；故细粒度本身不是质量保证。字段 oracle 或对齐不可靠时保留完整回答 reward，且不能把所测 ShapeNet/模型与训练预算推广成任意 JSON 任务或机器人安全。

答案 verifier 可靠却不能区分多个正确回答的过程质量时，可以先保留完整组的 outcome reward，只在已验证正确的子集中做有界、tie-aware 的相对质量排序，并把居中辅助分数加回原 reward；没有至少两个正确回答时辅助项归零。正确性资格由外部 verifier 决定，过程 judge 只拥有子集内相对偏好，之后仍在原 prompt 的完整 rollout 组内计算 advantage。子集居中不等于完整组归一，也不识别 token 级因果贡献；负辅助项更不等于最终 reward 为负。<!-- source-family:SF-2026-ARXIV-2604-18892 -->

这个分支用额外 judge 上下文和相对质量噪声换取正确答案之外的学习区分；judge 看不到图像或受选项、解析影响时，过程一致性不能证明 grounding 或 faithfulness。[受限多模态对照](https://arxiv.org/html/2604.18892v1)有任务退步，且未匹配全部 judge 成本，故应同时验收最终答案与独立过程切片；子集过小、judge 不可靠或预算紧时，应回退 outcome-only、可靠 PRM 或人工 process 标注，而不凭零和公式承诺无 reward hacking。

多模态过程的压缩还应先区分视觉观察、背景先验、推导与最终答案的权限，再选择紧凑字段和符号连接。格式可解析只证明这些陈述能被定位，不证明图像支持观察、先验适用或推导有效。一条受限训练分支将压缩trace与reference steps对齐：最终答案错误时仍按参考推导的完成程度给部分credit，并对unsupported匹配步骤折扣；这提供局部训练信号，不把reference agreement、步骤数量或紧凑表示升级为正确性、视觉grounding或token级因果贡献。

这种选择用teacher生成/过滤reference、额外step judge和解析预算换取短trace；shared teacher/verifier偏差和不同解法的粒度会进入credit。[DRT的受限整体结果](https://arxiv.org/html/2609.21675v1)减少输出长度，但MathVista、GSM等单项反退，辅助bonus又增加长度且有切片退步，不能归因每个压缩或奖励组件均有效。应同时验收最终答案、视觉依据、过程支持与含judge的总成本；reference不可靠、压缩丢失必要证据或任务回归时，保留完整trace审查、outcome-only或可靠process verifier，而不只优化格式与长度。<!-- source-family:SF-2026-ARXIV-2609-21675 -->

合成训练题时留下的构造信息，还可以被另一位消费者重用为局部reward，而不只用于生成答案：保存QA生成所选实体集合，在回答的thought而非工具observation中检查这些实体的出现比例，再与终点正误组合。[受限search-agent分支](https://arxiv.org/html/2510.24694v1#S3)给错误回答一份有界覆盖代理，并在同题组内归一，使部分near-miss仍可区别；它细化的是整条rollout的reward，后续仍广播同一advantage，不是逐step事实验证或因果credit。题目构造、实体集合、alias/matching规则和判终答的来源须共同保存，不能由训练题自己的scaffold认证必要推理或真实知识。

实体出现也可能来自枚举、否定或不相关文字，漏alias不等模型不知道；同一噪实体仅在所有轨迹同样缺失时才可能被组内归一抵消，部分出现仍会改变目标。全错且覆盖相同的组依然无差分，增加代理权重亦可损最终正确率；overlength即使排出loss，若仍进入组统计，也会影响其余轨迹的信用。不同工具环境、摘要模型与Pass3机会不能拼作单次真实QA或零hacking保证，少tool calls也不结算全部费用。合成/筛选、所有rollout/摘要与判分、训练及独立答案/过程回归均计费；来源、匹配或终局质量失配时，撤去辅助项，保outcome-only、可信参考/原文核验与完整trace，不由更密奖励批准faithful reasoning或净降本。

<!-- source-family:SF-2025-ARXIV-2510-24694 -->

压缩过程也可用改变条件输入的第二次 rollout 来提供训练信号，而非请 judge 直接认证 trace。先让同一多模态 policy 从图像与原 query 生成目标 description 和答案，再只给图像与 description 做第二 pass，以 gold segmentation/空间答案核第二次结果；所得 reward 只检验这组图像、description 与 decoder 的条件充分性，不证明原 reasoning faithful、description 唯一因果或无需 gold。训练两次、部署仅第一次是不同计算合同，不能把训练期 second-pass 检查当线上 verifier。[DR2Seg exact-v1](https://arxiv.org/html/2601.09981v1)支持这条监督构造分支，不采用其宽泛过程理论。

比较两次 reasoning 长度还需要绝对 anchor，避免二者同时变长仍获相对奖励；该配方在整组 accuracy reward 都为零时关闭长度项，保留先学会定位的机会。这是条件 reward 设计，不是最短 trace 证书：过紧 anchor 反而增加输出并损质量，3B 对照的 gIoU 提升伴随 cIoU 下降，设置说明与最佳 anchor 表值也不完全一致。额外 pass、图像前向、gold/segmentation reward 与训练成本须计入，推理 token 减少不等于完整 GPU 费用减少。description丢失目标、gold 或解析不可靠、质量反退时，保留完整 trace、可靠原 outcome oracle 与无长度项的训练，而不让“自奖励”名称承担事实验收。<!-- source-family:SF-2026-ARXIV-2601-09981 -->

压缩目标还可用冻结 reference 的表现作相对容忍边界，而不固定对每个 token 征税：同一 prompt 分别从 current 与 reference 采样回答，用 minibatch accuracy 的差值决定这轮优化正确性还是归一化长度；下一阶段再把长度作为约束、正确性作为目标，并固定上一阶段估计的长度统计。[CRT 的受限分支](https://arxiv.org/html/2602.12526v1)在参考表现附近分配更新方向，但这个 guard 是采样 proxy，不是逐题正确性保持或硬约束证书，离散 indicator 也不能直接按普通导数实现。额外 reference rollouts、verifier、统计估计与两阶段训练都要计费；所测数学模型有 OOD 单项退步、另一模型平均正确率下降，完整两阶段也不总有更短 OOD 输出。应绑定 reference、容忍量、normalization 与采样人口，分别验收正确性、长度和总成本；估计不稳、域外回归或参考不可靠时，保留普通 outcome-only、保守长度项或无长度项的训练。<!-- source-family:SF-2026-ARXIV-2602-12526 -->

长度压力也可以先改变进入更新的样本与优势坐标，再换回质量探索，而不始终把压缩和正确性放在同一组相对统计中。一条[受限两阶段分支](https://arxiv.org/html/2511.14258v1#S3)先用L约束过长轨迹、只让R>0样本接受A=βR的absolute更新，并以exp(−λx)、λ=−ln(r)/L让较短回答获得较大权重；再提高采样温度/范围，对全体样本使用relative GRPO，组合格式、答案与较弱超长惩罚。这里的positive资格必须由可信reward/正确性检查建立，并满足β>0、0<r<1、合法样本与非退化组统计；它不是只要打印R>0就已验证正确，也不是在线测entropy后自动切阶段。长度cap、终答完成/截断的边界、r/β、阶段切换与概率/clip/KL实现未唯一闭合时，不能把这一条件接口当可直接复现的原recipe。

这种分工可以作为质量/长度预算的替代选择，却不依赖“压缩必然与准确率产生内在熵冲突”的定理。原条件互信息左右条件不一致，修正符号后同joint的平均条件熵关系也不能套两次重训的policy；entropy与gradient magnitude相关、连接词词云都不提供梯度符号或唯一长链因果。有限数学对照中，较宽cap仍能更准而更长，额外训练的对照也有多项准确率更高，7B若干任务压短后退步；自定L-Acc只奖励所取长度/准率折衷，不是全wall或能耗。全部rollout/截断废样本、验证、两阶段反传/调参、完整训练与推断及原任务回归都计费。正确性支持、阶段绑定或净质量费用不合时，保原reasoner/普通GRPO、较宽有界采样和独立答案核验，不由更短输出或更平的曲线批准所有任务无损、原实现已核和通用净加速。<!-- source-family:SF-2025-ARXIV-2511-14258 -->

正确性资格之外，还可用整条回答的不确定性轨迹提出压缩偏好，而不让每步低熵自行认证推理。一个受限分支用冻结judge在逐步推理前缀下估计回答条件的token熵，再以低累计不确定和下降比例组成质量代理，乘同题组内相对长度项；最终答案验证未通过仍赋零。它改变的是正确回答之间的sequence reward，不是逐步错误定位或真实信息增益。测量对象、judge与分段规则应绑定版本：当前修订改用policy自身生成token的截断分布熵，并以右向左的后缀最大值聚合；该分数消费未来整条trace，是事后奖励，不能作为当下prefix已有充分证据的在线判据。<!-- source-family:SF-2026-ARXIV-2603-17310 -->

[轨迹熵代理的有限对照](https://arxiv.org/html/2603.17310v1)仍有任务/模型反退、单分量钻空子与过强长度压力下的塌缩；[受影响修订](https://arxiv.org/html/2603.17310v2)也保留原正确题回归、单步熵近随机判错及外部trace人口的限制。低熵可以是重复演算或共同错误，截断分布的归一界不证明完整回答语义质量，组内长度尺度退化也须另护。额外judge/概率读取、完整rollout、分段统计、checkpoint选择与训练都计费，减少输出tokens不等总费用或所有任务质量保持。代理失配、验证不足或压缩退步时，保留完整trace、可靠过程检查和普通outcome-only/保守长度项，不由不确定性分数替最终答案或过程签发正确性。<!-- source-family:SF-2026-ARXIV-2603-17310 -->

压缩偏好也可不用外部judge或显式长度项，而只在已验证正确的回答间奖励policy自身较低的终点均熵：对每个生成位置读取温度化的全词表分布熵，整条回答取均值，再经下降的有界函数加入sequence reward；答错仍为零。[终点熵shaping的有限分支](https://arxiv.org/html/2510.02249v1#S4.SS4)改变的是训练偏好，不是部署时按阈值停止，也不直接优化固定tags下的阶段日程。相同终点均值不能区分熵的先后顺序，末尾追加低熵token还可能稀释均值而获得更高奖励，故这份标量不认证“先探索再确定”、最短有效推理或探索能力保持。应绑定policy/温度、词表与统计span、正确性判据和reward变换；正确reward为正也不保证其组内advantage为正，不能省略原组统计。局部数学对照出现更短输出与若干准确率回退，未用同预算outcome-only训练和独立分量消融隔离唯一因果；全词表读出、所有rollout/验证、适配训练及独立质量回归都付费，不由最简单任务的长度降幅批准全域无损或净时延。熵代理失配、低熵尾增加或质量回归时，关闭辅助项，保可靠outcome、原完整trace与外层硬cap，不让训练终点分数代线上提交资格。

<!-- source-family:SF-2025-ARXIV-2510-02249 -->

正确性与长度还可以在两个位置分责：保留 binary outcome，只给已验证正确且短的 rollout 加 bonus，再用组内归一的 `L_i^(−β)` 系数乘各 rollout 的 token-SUM loss。[一个受限 hybrid-thinking 分支](https://arxiv.org/html/2602.22556v1)由双 teacher 的 think/non-think SFT 起步，随后调首个控制 token 的激励；这不是逐题正确性保持证书。普通 binary GRPO 中正确长回答的 advantage 本已非负，不能说 bonus 修复了所有“正确长负 advantage”；`β=0` 也只是系数均匀，不是每 sample 的总梯度均权，因为乘的是 token sum，公共 normalizer 还改变更新尺度。λ、β、长度与 reward 分母共同定义目标，过强控制 token 激励、teacher 格式迁移和非数学任务会改变折中。teacher 构造、MathVerify、rollouts 与训练仍付费，少 tokens 或更多 non-think 不直接签 wall-clock/SLO 收益；质量、长度或总成本回归时保留普通 outcome-only、无长度项与原完整 trace，而不只追求一个固定短输出比例。<!-- source-family:SF-2026-ARXIV-2602-22556 -->

参考步骤只能表达一种路径时，可分别计算“执行自己的计划”与“覆盖离线参考计划”两种训练分数：前者用已执行步骤相对计划和总动作的比例，后者按语义匹配到的参考步骤相对参考规模和总动作的比例，再取二者最大值。这样让替代路径不必被低参考分稀释，效率分母也不同于直接奖励步骤数量。[Search-P1 v1](https://arxiv.org/html/2602.22576v1)的去单轨控制支持这一局部分支，但 self-consistency 不是真实 outcome，取 max 更不保证防 gaming；gold-conditioned teacher、离线拒绝/vote、语义 matcher、训练 judge 与多rollout均付费，换小 evaluator 还出现 accuracy 反退。原文 soft-outcome 默认实现说明不一致，不据此认证唯一配置；参考/匹配不可靠或成本不合算时，保留 outcome-only、可靠 process verifier 或人工路径标注。<!-- source-family:SF-2026-ARXIV-2602-22576 -->

全错组也可先改变采样条件，再注入有界支持：带完整 gold solution 的 verifier 对原失败回答给 mistake report，仅在整组 negative 时让同一 policy 读取该报告重采。过滤掉显式引用报告/旧答的文本后，再移除条件输入，把所得 positive 与原 online negatives 混组，缩放其 advantage 并选择性施加 KL。[ContextRL v1](https://arxiv.org/html/2602.22623v1)中 standalone 文本并不使该样本恢复原 prompt 下的 on-policy 分布，也不保证过程 faithful 或无偏 credit。拒绝样本再经大 judge 同意的人工确认率只是选择条件 precision，不是所有过程 accuracy/recall；去组件仍有任务改善。Gold/teacher、额外反馈rollout、筛选和训练均付费，SFT/RL预算亦不全匹配；条件支持或 verifier 不可靠时，回到原完整 rollout、可靠 process verifier 与 outcome-only，不让所谓 information gain 代替独立验收。<!-- source-family:SF-2026-ARXIV-2602-22623 -->

对具有双向填充能力的masked policy，辅助条件还可以放在生成区内部，而不只放在prompt前缀：仅在原组全错时，把离线gold推理分成若干chunk、排除最终答案，将部分chunk固定在completion多个位置，再填其余位置，只用通过终局验证的补样替换原组一部分。[受限内填训练分支](https://arxiv.org/html/2509.10396v1#S3)改变了探索支持与选后更新人口；未固定位置虽由当前模型生成，也不是原无hint条件的采样，去掉显式最终答案更不认证过程真实或无泄漏。固定与自由位置、gold来源、验证器和概率surrogate须分别绑定，高entropy位置筛loss只是另一项更新选择，不让近似likelihood取得无偏保证。没有成功补样仍可能没有outcome差分，混组成功率也不代部署无hint能力；额外整组去噪、验证、gold制备、SFT及概率求值全费。条件、独立无hint质量或总预算失配时，隔离辅助样本并保原rollout、可信过程监督或普通outcome更新，不用训练内更多正样本批准免费探索或普遍稳定。

<!-- source-family:SF-2025-ARXIV-2509-10396 -->

反馈引导的重采不一定要移除辅助条件后混回原prompt。另一分支让failed attempt及未满足的rubric成为新前缀，按这个前缀生成revision，训练时只mask反馈文字的loss，却在新旧policy的token ratio里都保留该条件；这与仅将修订答案搬回原query是两个人口。原尝试和最佳revision还可共同提供组内参照，原回答的辅助reward按一次修订的评分差调整，但最佳不保证成功、评分差也可为负，不能让反馈自己取得真值。[必要条件保留对照](https://arxiv.org/html/2603.20046v1)提供局部采样/训练分支，而非证明原prompt上的无偏更新：公开selector/clipping与理想梯度桥尚不足以给出完整统一recipe，辅助条件得到的正确回答也不自动是部署时无需反馈的能力。额外反馈rollout、rubric判分、重评与更长前缀均计费，相同最终组大小不等总预算；部分bonus和域外切片仍反退。反馈或概率前缀身份不齐时，隔离条件样本，保留原同prompt rollout、可信outcome判据及无bonus路径，不由更高内部评分签发普遍探索效率、无退步或实际行动安全。<!-- source-family:SF-2026-ARXIV-2603-20046 -->

反馈条件也可以在训练中逐轮保留，由冻结teacher读取当前错误推理和训练gold、给分析与引导问题，让student继续尝试；部署另验不带teacher的单轮输出。这改变了训练轨迹的信息条件，不因提示要求“不透露答案”就证明没有泄漏。[受限span检测分支](https://arxiv.org/html/2610.32212v1#S3)用每轮任务分数的平均值形成trajectory reward，再按已用轮数乘一个非负截断因子，最后才重算整组均值和标准差。轮数偏好因此已进入组内相对排序，不能解释成对既有advantage统一缩放；保持组内零均值也不证明原任务目标、无偏信用或探索能力不变。

这条分支把训练期密集指导换成部署时较少依赖反馈，但训练阈值早停、随机反馈与特权teacher仍共同定义采样人口。明确泄漏答案的对照泛化更差，只支持区分信息接口，不能反证原提示完全无泄漏；与离线CoT蒸馏的差额还包含目标和训练方式变化。有限span检测与固定checkpoint重复推理不授独立训练seed或开放编码任务的普遍收益，过强轮数惩罚也可能压掉必要试错。全部cold-start、teacher调用、多轮rollout、验证及更新计费；指导或无反馈质量不稳时保留普通outcome训练、可信过程监督和原完整探索，不把训练内高分当部署自主能力。
<!-- source-family:SF-2026-ARXIV-2610-32212 -->

修订反馈也可以同时改变 reward 与更新幅度，但两种作用应分开验收：先生成 initial，再让以它为条件的 revision group 接受同一 GT box/point matching cost，以相对 initial 的正改善提出附加 reward，并用该改善的正倍数缩放原 group advantage。[受限视觉修订训练](https://arxiv.org/html/2605.15951v1)因此将“比原尝试好多少”与“在当前组中方向为何”分责；相对改善的回答仍可能低于组均值，负 advantage 经放大后会更负，不能说每个改善都获正强化。GT 与匹配规则是特权监督，初 cost 为零、空匹配/过多预测和零方差的执行 guard 未闭，不照录完整 recipe。相同 proxy 进入两位置也不授无偏梯度或 potential-shaping 的策略不变保证，故意差 initial 等 gaming 仍需另验。额外 initial、revision group、加长前缀、GT/matching 与训练全部计费，测试回单次输出不抵训练成本；捆绑消融和部分任务反退不证明普遍优势。监督、数值或行为回归时保留原 outcome group、可靠几何标注与无改进项路径，不用较大的内部改善分批准真实场景或行动安全。<!-- source-family:SF-2026-ARXIV-2605-15951 -->

题目自己的历史还能成为 reward state：用 asymmetric EMA 追踪同题成功率，仅对低于全局历史均值的题增加 detached entropy advantage 或更多训练 epochs；当前成功率超过自己的历史时，才以历史最短 correct response 为长度锚，对正确样本施加相对长度惩罚。[CEEH v1](https://arxiv.org/html/2602.22642v1)改变的是 difficulty 与长度的条件人口，不授真实难度或最短有效解；式11的 cosine 后半可负，式13又没有正确长样本惩罚的硬上界，不能继承始终鼓励 entropy 或 correct 永远高于 wrong 的保证。有限数学对照仍有 ME/强长度项反退，历史状态、rollout、entropy与调参成本都在；历史漂移、verifier失准或质量下降时，关闭这些辅助项，保留普通 outcome-only 与可靠短解支持。<!-- source-family:SF-2026-ARXIV-2602-22642 -->

### Group-relative 更新还要管理 Token Covariance 与异构 Reward

标准结果奖励下，同一回答的有效位置共享这条回答的归一化优势；同组另一条回答的优势通常不同。短回答中各步贡献相近时，这样分配信号很方便。若沿一个固定方向看两个位置的梯度贡献 `U,V`，两者之和的方差等于各自方差之和再加 `2 Cov(U,V)`。
因此在边际方差不变时，正协方差会比不相关时放大波动，负协方差反而抵消一部分。协方差感知的重加权（covariance-aware reweighting）根据组内更新相关性调整 token 权重，把“哪一个 token 主导梯度”变成显式
controller state。收益是作者设置中的稳定性，代价是协方差估计噪声、额外统计和过度压制稀有关键 token；小模型、短序列
或估计不稳时应回退标准 GRPO。证据仅覆盖至 7B 与数学任务。

<!-- source-family:SF-2026-ARXIV-2605-11538 -->

统一多模态生成把离散 reasoning 与连续视觉 trajectory 放进同一 policy 后，单一 final reward 会掩盖失败发生在哪个状态。
AlphaGRPO 将目标拆成可分别验证的 reasoning atoms 与视觉 trajectory atoms，再由明确的 aggregation contract 组合；
evaluator 拥有各原子证据，optimizer 只消费冻结后的 advantage。它改善 credit localization，却扩大 reward hacking、评估成本
与通道冲突。原子 verifier 不可靠或任务不可分解时，应回退 outcome reward、分阶段训练或人工评测。现有结果不能外推到
论文未测模型与视觉任务。

<!-- source-family:SF-2026-ARXIV-2605-12495 -->

### 从序列 Reward 到受约束的 Token Credit

把同一个序列 advantage 广播到所有 token，在轨迹短、关键步骤不稀疏时简单且稳定；在长推理里，真正改变结果的少数 token 与大量过渡 token 分到同一个优势系数。它们的更新贡献仍会随概率比、裁剪、归约分母与各位置的对数概率梯度而异；单看共享系数，分不出哪一步扭转了结果。一个条件分支是用当前策略与参考策略的有界分布距离形成 token 权重，再用 entropy gate 抑制“罕见但自信的错误偏离”，同时保持序列总 advantage 的尺度。它减少了 credit dilution，却没有证明 entropy 等于语义正确，也引入参考分布计算、温度校准和错误归因；因此它只能作为 reward redistribution proposal，最终正确性仍由 outcome/verifier contract 拥有，普通短轨迹仍可保留序列级更新。[受限证据：arXiv:2605.03327v1]

<!-- source-family:SF-2026-ARXIV-2605-03327 -->

还有一种折中不为每个 token 都采样 continuation，而只在一个早期 prefix 上购买一组条件完成：下游结果的平均值评价这个 prefix 是否让后续更容易解出，组内相对结果继续更新下游策略。因为每题最终只选一个上游 prefix，上游不能直接复用下游的空间 group baseline；可使用随 policy 漂移衰减的每题历史 baseline，形成两个不同的信用坐标。将 prefix 和原问题一起送入下游，保留绕过错误草稿的机会，却也使测到的效用属于这条重排后的条件接口，不是原始 token 的纯因果信用。<!-- source-family:SF-2026-ARXIV-2604-08690 -->

只靠“共享 prefix”不保证成本相同。一个实现先并行生成多个短段，再按平均负 log-probability 的中位偏差选一段，重定向各分支的 KV 指针，并为重排后的输入重新计算必要 KV，避免两次串行 GPU dispatch。代价是 rollout engine 的暂停/重排支持、discarded-prefix 工作、历史 baseline 漂移与有限 continuation 的符号噪声；KV 共享必须保存真实条件序列身份。[作者消融](https://arxiv.org/html/2604.08690v1)支持 skip、Monte Carlo 和选择规则在所测数学任务上的联合价值，但外部强模型对正确轨迹的续写诊断不是 learner 内部因果归因，sample count 对齐也不等于所有设备的 wall-clock 等价。预算小、prefix 无法合法复制或历史 tracker 不稳时，普通 outcome-broadcast GRPO 仍是明确的基线。

### 一条回答包含候选集合时，Reward 还要分到候选

上面的 `G` 是同一 prompt 的多个**完整回答**；另一种结构是一条回答内部列出 `K` 个候选，用户只采用其中最好的一项。此时若集合 reward 是 `max`，把同一正 reward 复制给全部候选，会让无效候选搭便车。若每个候选都能由独立 oracle 评估，且集合效用对次序不敏感，可以按候选加入不同子集时的边际贡献（Shapley credit）把集合 reward 分给候选，再在各候选 token span 上实施更新；回答中的解释文本仍保留独立的 sequence reward。它解决的是**集合内候选归因**，不是替代 GRPO 组内回答比较，也不自动解决一个候选内部的 token/step 因果归因。

设一条回答里只有甲、乙两项，单独得分为 1 和 0.6，空集得 0。若先加甲再加乙，甲把最高分从 0 抬到 1，乙没有增益；若先加乙再加甲，乙先贡献 0.6，甲再贡献 0.4。两种次序等权，甲得 0.7，乙得 0.3，总和恰为集合得分 1。只奖最高项会漏掉乙单独出现时的价值；给两项各发 1 又会把同一份收益算两遍。这里枚举的是**计算边际贡献的次序**，不是让用户真的按不同顺序看答案。

这种分解需要稳定的候选边界、可查询的子集效用与额外计算；若候选顺序影响效用、集合 reward 不是可分解的 `max`，或只有最终点击而没有候选级 oracle，直接套公式就失去原实验的计算与归因保证。短且同质的单回答任务继续使用普通 sequence reward 更便宜。作者的 Qwen3-8B、两张 GH200 及列出的推荐/生成任务只支持该受限集合场景，不证明一般 Agent 轨迹或开放偏好训练的收益。<!-- source-family:SF-2026-ARXIV-2603-29871 -->

候选内部的字符串还可使用另一种归因接口：把连续 phrase 或 sentence 作为受限 coalition，向固定的黑箱 retriever/reward oracle 查询输入子集的效用差，再把 marginal proxy 从 span 分配到 token，用来重分该完整回答的组内 advantage。这改变的是 input-subset 评分，而不是上面集合 `max` 的候选归因，更不识别真实 token/step 因果贡献。[OSPO exact-v1](https://arxiv.org/html/2601.08403v1) 的有限连续 coalition 平均不是完整 Shapley/Owen 效率证书；token advantage 的平均值保持不证明 policy gradient 相同或 PBRS 最优策略不变，零分母、signed attribution 与负 advantage 还需独立控制。须保存 segment 边界、coalition sampler、oracle 和 rollout group 身份，把全部子集查询、teacher、retrieval 与训练费用计入；宽度过大、采样过少及检索器迁移仍有局部反退。归因或归一不可靠、额外预算不合算时，保留普通完整回答 reward、可靠 process supervision 与独立终局验收，不用更细的 proxy 自签更正确的 credit。<!-- source-family:SF-2026-ARXIV-2601-08403 -->

不查询全部子集时，还可由特权teacher差异提出span边界：sampled token的student–teacher log-ratio触发片段，以相对onset的entropy变化结束，再把onset分数传播给片段，其余位置保原分数；按trajectory advantage符号作小幅正权调制。[GEAR有限消融](https://arxiv.org/html/2605.11853v1#S4)支持这种分段与逐点加权的差别，但sampled log-ratio不是逐token非负KL，分歧/熵也不识别真实错误责任。正权只保优势符号，不保均值恰一、无偏梯度或低方差；常量归一及找不到终点的guard还需实现明确。Teacher、entropy、span、全部rollout和校准均付费，稀疏标注少不等总训练免费。参考不可靠、片段失配或质量回归时，关闭调制，保留outcome-only、可信过程监督与原完整回答优势，不由更细credit自证正确。<!-- source-family:SF-2026-ARXIV-2605-11853 -->

步骤权重也可由离线参数敏感性产生，而不只读attention或entropy：对每个step独立从原模型作受retain约束的局部unlearning，固定原prefix和原自答，测其答案logprob绝对变化，再将全局高低标签蒸馏为step predictor。[受限IGPO分支](https://arxiv.org/html/2610.25876v1#S4)仅在正确rollout中非对称改组优势：正优势衰减低标签步骤，负优势保护高标签步骤，错误轨迹与final-answer区域保原优势。参数更新不等只切断该step的真实内部计算，自答概率敏感性也不是正确性或语义必要性；有限无关题控制与条件删step评价不能签发完整因果credit。非负乘数不翻优势符号，却改变梯度与目标，缺少correct组/长度退化的guard仍须明确。逐step unlearning、retain、predictor训练/评分、全部rollout与回归均计费，复合准确率—长度分数不能抵消任务退步；标签漂移、质量或净预算不合时，保留原trajectory优势、可信process标签或较弱重权，不由‘interventional’名称批准无偏信用与免费短推理。<!-- source-family:SF-2026-ARXIV-2610-25876 -->

一个较粗的 process 分支不逐步给分，而是请 teacher 定位失败 rollout 的首个推理错误，减少此前有效前缀承受的惩罚。它仍需先用可执行 verifier 检查 teacher 的参考解，参考解不可靠时回到 outcome-only GRPO。Cliff 的具体形式在错误前使用 `lambda * A_cor - b`、从错误处起使用 `A_inc - b`，其中 `A_cor`/`A_inc` 是组内成功/失败 advantage，`b` 是 token-weighted 居中项。主实验取 `lambda=0`，所以前缀得到的是 `-b`，不是必然为正的奖励或零梯度。

这种单边界监督节省密集标注，却把错误定位、step-to-token 对齐与参考解质量变成新的训练依赖。正确终点可能掩盖错误过程，错误步骤也可能被后续修复，不能把“首错后的推理全无价值”当成定理。作者对超长 rollout 把错误位置设为开头，并在正向前缀奖励过强时观察到长度增长；这支持联合审计 truncation、长度和最终正确率，不证明杜绝 reward hacking。可靠终局检查且过程定位误差较大时，原来的 sequence reward 仍更稳妥。[首错边界监督的公式与限制](https://arxiv.org/html/2609.02817v1)

过程代理也可只重新分配终奖的幅度：用过去rollout的最终reward拟合question–searchstate得分，将相邻state估计差转成operationcredit；按整轨优势正负分别取相应差额，再给该operation的全部生成token正权并在轨迹内归一。[受限KG训练分支](https://arxiv.org/html/2610.25384v1#S3.SS3)保留outcome优势符号，却不保持原梯度或让差分成为action因果价值，thinking/answer与独立KL也有不同权重合同。当前更新须冻结得分器和cachedweights，下一批才用新rollout刷新；旧buffer、截断编码和稀少深state仍会使估计滞后或混淆，强制后来得分更高还可能冲突真实目标。代理仅训练使用不等零制备费，全部SFT/rollout、状态拟合/refresh、操作执行与最终质量回归均计费。估计、操作粒度或真实收益失准时，保outcome-only GRPO、原始KG证据与独立答案verifier，不从正权、均值一或少推理调用批准无偏精确credit。<!-- source-family:SF-2026-ARXIV-2610-25384 -->

### 生成器内部状态也可能成为 Typed Credit Boundary

Token policy 的中间 action 天然是 token；diffusion policy 则在一次环境动作提交前经历多个 denoising states。把最终 return 复制给全部内部 step，只是让各步的 score-function 项消费共同的回报系数，并不假设这些 partial actions 的因果贡献相同；理想终奖 policy gradient 本就允许这种写法。它没有直接区分早期方向选择与后期修正的局部效用，长 denoising chain 中仍可能面临高方差信用估计。一个条件分支是把 denoising chain 展平为内部 MDP，用最终 environment action 的 Q estimate 训练 inner value，再经过 scale matching 将 inner advantage 与外层 GAE 合并。环境 verifier 仍拥有 terminal outcome，inner critic 只提出内部 credit，optimizer 消费校准后的 advantage，controller 才拥有最终动作提交权。

更细的 credit 可能改善长链归因，却新增 Q ensemble、inner value、尺度校准和墙钟成本；Q bias、scale mismatch 或内部 Markov 假设失效会沿多步放大。短 horizon、dense outcome 或 critic 不可靠时，应回退 environment-step credit，而不是把 diffusion 分支推广成 token GRPO 的统一替代。exact-v1 的消融和结果仅覆盖作者的仿真控制任务；return 提升与 success 并不总同步，也未证明真实机器人安全或任意 denoising scheduler 获益。

<!-- source-family:SF-2026-ARXIV-2609-12245 -->

生成图像的diffusion轨迹也可以不另训inner critic，而在每个SDE状态额外作一次ODE clean估计，再由reward model评分、沿轨迹累计discounted return，给内部时刻提供一个过程proxy。[VGPO的受限分支](https://arxiv.org/html/2512.12387v1#S3)把中间状态投影和评价消费分开，不使one-step clean估计成为真实中间value或终局目标的无偏credit。组std为正时，可将中心化相对项与绝对return项按时间权重合成；但std趋零时标准化残差一般不会消失，std恰零还会0/0，不能凭系数含std就宣称自然恢复确定性梯度。时间权重/端点约定和零组规则未闭时，只采用该评分分工，不补完整稳定recipe。应保存SDE/ODE schedule、每步估计与RM、return/时间权重、组和实际更新位置，分别验proxy、独立图像质量与原采样目标；PickScore改善仍伴美学反退，少优化steps也不免每步额外投影/decoder/RM。全部轨迹、额外ODE与判分、训练/KL/选择和独立生成回归均费；投影、组信号或净质量失配时，保可信终局reward、较弱过程辅助与原Flow/GRPO，不由更密反馈批准真实credit、零方差稳定和普遍净速。<!-- source-family:SF-2025-ARXIV-2512-12387 -->

混合推理还可以把文字 token 与连续 latent 当作两种更新对象：文字沿 categorical policy 计概率，latent 则用方向分布定义局部参考和单独 clipping。若 rollout 实际只输出该方向分布的 mode，而没有从它随机采样，参考方向上的新旧密度比只是训练 surrogate，不是实际供给分布的 importance ratio；再保留未归一 hidden norm、用 inner product 替代纯方向相似时，原归一化密度及解析 KL 更不能直接继承。[有限混合 latent 对照](https://arxiv.org/html/2604.20328v1)支持拆开两类更新，却不授 exact 零方差校正或全局 trust region。Latent proposal、归一规则、旧 mode、clip 与两类 loss 权重须共同保存，额外 latent steps、筛组、训练与独立答案验证都计费；方向代理或质量失配时，保留普通文字推理、可信 SFT 与分别校准的更新，而不让一个好看的 density 公式替实际采样 law 签字。<!-- source-family:SF-2026-ARXIV-2604-20328 -->

混合推理也可以只在进入、退出 latent 区间时作离散选择，区间内部直接把 hidden state 送回下一次前向，而不再从一个连续分布采样。此时边界 token 与内部确定性状态是两种对象：边界可沿文字 policy 计概率，确定性注入却不能直接冒充 categorical action 的采样密度。若训练只在文字位置计算新旧比率，并冻结旧 latent 前缀、停止其梯度后交接 KV，得到的是该固定条件下的文字更新，不是参数变化时穿过整个 hidden-transition 的完整无偏梯度。

[受限 SWITCH 对照](https://arxiv.org/html/2606.13106v1#S3)让实际 rollout 执行注入路径，但最少驻留步数仍是强制约束，不等自主学得计算深度。全体样本中同范数随机向量或跳过 latent 的反侧，以及事后选出成功 latent 子集的差别，也不支持所有题都依赖那份特定状态。每个 latent step 仍付模型前向，旧状态/KV、课程、训练与独立答案回归都计费，可见 token 更少不签端到端加速；条件重放、梯度覆盖或质量失配时，保留普通文字 GRPO、可信 SFT 与已校准的 latent surrogate，不用一个离散边界掩盖内部状态的训练假设。
<!-- source-family:SF-2026-ARXIV-2606-13106 -->

若latent来自词表top-K embedding的加权混合，探索对象还可放在混合前的扰动score上，而不是直接给embedding写一个精确density。先逐维裁剪扰动，再给各score加同一常数；只有这次共同平移不改变softmax混合，却会改变训练margin。跨过固定目标后只翻转backward，更明确是一种梯度surrogate，不能当作实际rollout law的importance ratio。[受限Latent-GRPO对照](https://arxiv.org/html/2604.27998v1#S3)还只用预算内终止的轨迹计算组统计，并在多个正确轨迹间仅保一条的首latent更新，分叉后的更新仍保留。终止不证明语义有效，空组/零方差没有policy优势信号，首步选择也不是全局最优路径。LatentSFT、全部成功/失败rollout、选择、KL和训练均计费，较短latent链不等端到端加速；起点失配、探索塌缩或外部答案质量反退时，保留显式token GRPO、可信初始化和独立verifier，不由latent更短或surrogate更稳签发正确性。<!-- source-family:SF-2026-ARXIV-2604-27998 -->

离散 diffusion 还可以把同一次生成的最终 clean sample 作为各训练位置的共同监督对象，再对它重新执行 forward noising 来构造更新状态，而不直接奖励 reverse rollout 中尚未稳定的中间预测。[UDM-GRPO 的受限图像对照](https://arxiv.org/html/2604.18518v1)支持这条替代训练人口：所比较的是给定新 noisy state 的 clean-prediction 条件比率，不是原 reverse transition、完整 trajectory 或最终 sample marginal 的 likelihood ratio，因而不自动继承原采样目标的无偏 policy-gradient 保证。只选早期少数 noisy steps 反传，减少的是更新位置，完整生成与 reward 求值仍在；CFG-free 又改变实际采样 law，须独立比较质量和费用，不能当作等价删掉一个分支。重采样状态、最终 sample、timestep law、behavior/reference 与 guidance 配置都应版本化；局部 FID 更接近预训练预测也不证明整条概率路径相同。状态或 surrogate 失配、少步收益不足时，保留已验证的原 transition/终局 reward 与完整 rollout，不由更稳定曲线签发所有任务更好或零成本。<!-- source-family:SF-2026-ARXIV-2604-18518 -->

Diffusion轨迹也可共享比较对象而不另训inner critic：在sample-i当前中间状态x_t上，分别评组内best/worst轨迹的下一latent在新旧transition kernel下的概率，形成cross-trajectory clipped-ratio surrogate，再与普通GRPO相加。它不是把当前latent按欧氏距离拉向best，也不证明组内终点reward提供每步的真实因果credit；FIFO bank还可重用旧latent/reward，但记录与其生成policy的身份仍不同于当前on-policy样本。<!-- source-family:SF-2026-ARXIV-2601-05729 -->

[受限视频训练对照](https://arxiv.org/html/2601.05729v1)检查high-noise分支、G8、320p/53frames/16steps；HPSv3的2fps平均与Qsave为不同proxy，TAGBench200从训练集抽取，不能当独立heldout泛化。旧bank的age correction、硬件和bank长度未披露，不补造无偏或稳定性保证；采样、保存、transition评分与reward调用都付费，少更新步不等同总费用更低。Bank过旧、transition失配或外部质量回归时，保留ordinaryGRPO、可靠terminal reward与可信内部credit，不从跨轨比较认证更准确的步骤归因。

不训练 inner critic 时，还可以付出额外采样成本，为中间状态构造终点效用代理：缓存随机去噪轨迹中的 latent，再从相邻状态分别以确定性 ODE 续到 clean endpoint，取两次终点评分的差作为 step increment。对符合局部与长期评分符号条件的 turning point，改用实际终局评分减该 ODE 续写评分的 aggregated reward，再在相同步骤的 rollout 组内归一。它改变的是训练 credit；同一边际分布不使 ODE continuation 成为随机后续的条件均值，符号选择也不识别唯一因果贡献或保证无偏 estimator。<!-- source-family:SF-2026-ARXIV-2602-06422 -->

这条分支用额外 ODE continuation、reward calls 与 latent 状态替代 learned value 的训练依赖；按正负 aggregated reward 平衡、丢弃小幅样本又会改变实际更新人口。主表保留 KL，而部分训练曲线去 KL，不能拼成一份安全或全成本保证；作者设置中 window 缩到四步、噪声过小或过大都有反退，较少 optimizer steps 也不等于较少 GPU 时间。clean endpoint 评分失准、续写偏差或额外预算不合要求时，保留 terminal reward、可靠 inner critic 或更完整的随机后续评价，而不把更密集的信号当作更准确的 credit。

中间终点代理之外，跨步骤的缩放本身也会改变 credit：若每个 denoising step 各自按本步方差归一，早期较大的 reward improvement 与后期较小的 improvement 会被拉到近似同一权重。一个条件分支跨步骤共享 gain 尺度，让不同阶段的相对幅度继续参与更新；它不是识别了步骤的真实因果贡献。原始相邻 reward 差可以望远镜相消，但经过中心化、缩放和 clipped off-policy 更新后，不能据该恒等式宣布仍与终局目标严格等价。<!-- source-family:SF-2026-ARXIV-2603-28718 -->

这条分支还需把随机 transition、clean-image reward 代理与额外子步一起验收：更干净的中间样本可改善 reward 输入，却可能只近似匹配原 flow 的边际分布。作者所测图像生成中，共享尺度的收敛较快但最终 reward 相近，较少更新步也有额外去噪与 reward 调用成本；不能外推任意 diffusion 的净墙钟收益或全局最优。代理、尺度或采样近似失准时，保留终局 reward、原 transition 或可靠内部 critic，并以独立质量与完整费用决定是否采用。中心化范围及分母的正文/附录记法不一致，因此这里不选择某版精确配方，也不混拼成未经核准的实现。

减少反传位置时，还可以把组内的采样时间固定，再单独处理 transition 的尺度：同一 prompt 的多个 rollout 共用一个随机 SDE step、其余仍用 ODE 走到最终视频，以终点评分形成组优势，只在选中 step 更新；不同 prompt 仍可取不同时间。[受限视频分支](https://arxiv.org/html/2605.15980v1)再用该 Gaussian transition 的显式时间系数倒数重权，改变的是这份更新的 step 权重，不保证原 full-trajectory 目标无偏，也不让不同 prompt、噪声和梯度方向等权等质。噪声代入须绑定对应采样参数与固定状态，不泛化到任意 off-policy 重放；原 loss/下降符号未闭时不照抄完整配方。共同时间只去掉这一比较混杂，单独分组仍可不稳，KL 亦可防基线 collapse；局部 reward 改善与 imaging 反退、top-frame 评分的盲区应并列保存。所有 rollout、评分、反向和独立质量回归均计费，一步更新不是一步生成；transition、外部质量或总费用失配时，保留完整更新窗口、原尺度/KL和可信终点评价，不由较平滑曲线批准通用单调或等质加速。<!-- source-family:SF-2026-ARXIV-2605-15980 -->


Transition 形状与训练尺度也应分开选择：在固定state、相同非零velocity-output位移、各candidate内部old/new covariance固定、candidate之间可不同的等方Gaussian族中，可按局部conditional KL选一份几何，再独立校准loss scale。[受限 few-step flow-RL 分析](https://arxiv.org/html/2610.41949v1)的最优点对应既有SDE-DPM-Solver++ transition，是该限定criterion的解释，不是新sampler、最大噪声或实际参数更新的SNR最优。真实梯度/采样随几何而变，不能把同Δv结论直接转成训练稳定保证；全部rollout、尺度搜索、更新和独立质量/预算回归计费。候选族、方差或净收益不合时，保原transition/lossscale与已验sampler，不由更小条件KL批准RL单调改善或净加速。<!-- source-family:SF-2026-ARXIV-2610-41949 -->

更新位置还可由两份不同读出共同提出，而不是用一个 confidence 决定整条链：对当前轨迹预测的 clean 样本，分别跟踪 CLIP 结构读数与偏好 reward 的相邻变化，以前者提出开始、后者提出结束，只让中间窗口参与参数更新。[受限双读出分支](https://arxiv.org/html/2605.15855v1)仍生成完整轨迹；所写结束条件测的是增益变化趋零，reward 线性增长、相邻增益恒定非零也可通过，不能称真实 reward 饱和、最优窗口或免 hacking。读数、采样时钟、更新人口与终局质量应共同保存，代理相关性不授步骤的唯一因果贡献，未闭的离散容差也不补成执行 recipe。完整 rollout、clean 预测、CLIP/reward 求值、训练和独立质量回归均付费，局部少更新仍有到目标墙钟反退；端点次序、代理或质量失配时，保留固定/完整更新窗口、原 terminal reward 与可信内部 credit，不因窗口更短批准等质加速。<!-- source-family:SF-2026-ARXIV-2605-15855 -->

少步AR生成的探索还可放在一个pivot chunk的初始噪声，而不强行把全部采样改为SDE：先共享自产历史，在pivot附近构造多个噪声候选，各分支完整续写后取得终局评分；保存pivot轨迹，只对该chunk重放反传，用当前clean预测到旧候选的距离softmax构造训练surrogate。部署仍使用原少步sampler，这个有限候选分布不是其真实transition概率。共享其他噪声只减少随机混杂，改变pivot也会通过历史影响后续内容，终局差额不能说成仅该段自身的独立即时credit。history、noise、候选policy/reward与replay版本应绑定，不由局部更新范围宣布唯一因果归因。<!-- source-family:SF-2026-ARXIV-2603-17461 -->

[pivot探索与参考候选重放的有限对照](https://arxiv.org/html/2603.17461v1)还把固定reference候选的更新与当前policy探索分开训练，再合并两套adapter。clipped surrogate不自签硬trust region或旧候选始终有效，合并后也要重新验收质量：局部reward改善仍伴随语义/运动切片反退，所选尺度的aggregate保持不等所有任务无损。完整分支续写、解码/reward、候选存储、replay与两套训练都付费，少反传一个chunk不等全部成本更低。代理失配、历史传播或合并质量退步时，保留reference/原sampler、减小合并尺度或用普通终局/可靠过程评价，不让单个reward分数替部署质量签发通过。<!-- source-family:SF-2026-ARXIV-2603-17461 -->

探索还可以改变早期生成所消费的文字条件，而不只换 latent seed 或内部 route：冻结文字 encoder，对同 prompt 的静态 token embeddings 优化若干有界扰动，以软相似约束限制偏离并鼓励组内分散；高噪阶段用各变体，晚期插值回原 condition，另保原条件分支。随后 reward 和参数回归仍按原 prompt 计算。[受限条件探索](https://arxiv.org/html/2605.15803v1)把候选生产人口与训练标签条件分责，不等原 policy 的无偏 on-policy 梯度；原 surrogate/算法步进与 old-policy 生命周期未闭时，不照录完整 recipe。Embedding 分散不保证 reward 方差、语义保持或免 hacking，常数 reward 或忽略条件即可反例，低方差也可能是一致正确。原条件质量、独立偏好/多样性与反退必须另验，不能让优化中的代理自行批准新分布。每 prompt 多步文字反传、全部变体 rollout、评分和训练均计费，相同图片数或 policy steps 不等总算力匹配。条件失真、独立质量或费用回归时，保原条件、较简单 seed 探索与可信终点评价，不由更分散的内部表示签发稳定收益。<!-- source-family:SF-2026-ARXIV-2605-15803 -->

输入探索还可在原图和带噪图两个条件上各自生成回答、各算组优势，再用两路输出分布的对称KL提议停止梯度的正bonus，另保token-entropy项；按退火概率选择某条回答时，更新仍须消费它实际所属的view、prefix与behavior概率。[受限双视图对照](https://arxiv.org/html/2510.01444v1#S3)支持这种分支/更新接口，不等把KL直接最小化，也不将高敏感度认证为真实视觉不确定性：忽略图像可两路一致却全错，破坏文字或方向的扰动又可能改了目标。保义须按问题与标签核验，未闭的不同prefix/长度下KL对应不补成完整recipe。两路先采样后的选择不自动省去另一支成本；全部增强、rollout、概率/entropy统计、评分与训练回归都付费。有限pass@k改善不是可部署selector，原模型部分切片仍更强；分支身份、扰动语义或净质量不稳时，保留原图outcome-GRPO、已核普通增强和独立答案验收，不让敏感度bonus批准真实感知、稳定或净加速。

<!-- source-family:SF-2025-ARXIV-2510-01444 -->

有限组预算也可在原词表的一个早期决策上分层，而不扰动整段decoder：先明确think标记后首个非空白、非special语义token，从behavior分布取top-N，均匀无放回选K个，各分配G/K次原条件continuation。[REFT的受限数学对照](https://arxiv.org/html/2605.28295v1#S4)把探索花在相对稳定的开头，但首词不是无因果负载的通用安全位置；更大的N或每词只续写一次也可能变差。无放回与配额使同组成员相关，未加首决策校正的原GRPO/DAPO surrogate不再自动是普通独立on-policy目标的无偏估计。须保存语义token判定、候选/选择集合、N/K/G、behavior revision与continuation规则，分别验训练coverage、最终pass@1/pass@k及全费；匹配rollout数量不等wall-clock已匹配，更多训练多样性也不保证推理输出更分散。候选或人口失配、质量回归时保留原自由sampling、已验temperature与独立完整rollout，不由首词分层自签探索必有效。<!-- source-family:SF-2026-ARXIV-2605-28295 -->

确定性生成器的训练探索还可暂放在内部 attention route，而不永久改变测试 sampler：同内容种子的配对 rollout 只改变 route，再重放各自实际访问状态，把终局偏好投到 dense velocity。[受限路由训练](https://arxiv.org/html/2610.22282v1)以 Gaussian deviation likelihood 消费离散 route 的效果，却遗漏 route probability 和后链 pathwise，因此只是 surrogate，不能借 score-function 符号自授无偏信用。去 mask、恢复原 sampler 也不保持更新前的分布；routed reward 持续上升时，dense 收益仍可先峰后降，故必须单验实际 dense 输出。Route/anchor、batch width、replay 与全部 paired rollout、decoder/reward、训练费用共同绑定，非 compute-matched GPU-hours 不证明普遍降本；dense 收益衰减、独立质量或费用回归时早停，回原 checkpoint 或已验的 sampler-space 训练。<!-- source-family:SF-2026-ARXIV-2610-22282 -->

<a id="diffusion-policy-的-credit-需要覆盖整条去噪轨迹"></a>

### Diffusion Policy 如何在完整去噪路径与局部更新之间选择

只最大化终局高 reward 样本，可能让 diffusion language policy 追逐少数 mode，探索范围逐步收缩。trajectory-balance
分支把完整去噪轨迹及其前后向概率纳入 credit，使多个可行终点仍获得训练信号；这改变的是 trajectory distribution，
不是给每个中间状态创造了真值。收益是维持覆盖，代价是归一化估计、探索预算和高方差；估计不稳或任务近单峰时，
标准 outcome GRPO/离线偏好仍更合适。exact-v1 的结论限作者任务与 Appendix H 所述边界。

<!-- source-family:SF-2026-ARXIV-2605-13935 -->

保留完整去噪来生成和打分，不代表策略更新也必须沿原轨迹逐步重算。一条[受限的 masked diffusion 分支](https://arxiv.org/html/2504.12216v1#S3.SS2)先由旧策略对原问题多步去噪，冻结这组回答及其相对奖励；内更新时每轮重遮问题中的部分 token，把回答位置全部遮住，让当前、旧和参考策略各在同一新条件下做一次前向，读出已采回答各位置的概率代理。这样省去更新时为估计似然而重复多步去噪，却仍需完整生成、奖励和各模型求值；按位置相乘的序列代理忽略了依赖，所用比率和 KL 既不是实际采样路径的量，也不是原多步输出分布的精确量。重遮强度或任务质量不合时，保留已验证的原轨迹重算或其他已核概率对象的更新，不以少做前向批准等价或净加速。<!-- source-family:SF-2025-ARXIV-2504-12216 -->

去噪轨迹上的更新单位还可从单步换成固定chunk：汇总一组step的log-ratio，以几何平均ratio进入clipping，再共享终局advantage。[Chunk-GRPO的受限分支](https://arxiv.org/html/2510.21583v1#S4)改变的是更新尺度与clipping资格，不是还原每一步的因果贡献，也不是原完整path的importance ratio；边界、无随机末步的处理、step概率与归一必须共同声明。Weighted sampling的部分质量反退也说明更高训练reward不能代替独立生成质量。全部轨迹、概率/参考求值与训练费仍保留，较少计算step loss不等相同比例端到端节省。Chunk边界、方差或质量失配时，保已验step/outcome更新、完整轨迹记录与独立终态评价，不由共享advantage批准无偏credit或普遍稳定训练。

<!-- source-family:SF-2025-ARXIV-2510-21583 -->

连续flow的训练还可以把探索预算前移到注入噪声的提案选择：从一份Gaussian提案反复抽候选，用一步速度近似干净图像，经decoder与reward取elite，再更新均值/方差，把选定扰动交给后续rollout。[受限噪声搜索分支](https://arxiv.org/html/2510.02654v1)改变的是训练人口，不是让reward对噪声反传，也不只是原Gaussian换一个seed；选择后分布、最终用mean还是sample、行为/参考概率和梯度边界须一起绑定，不能直接继承原边际保持、ratio/KL或无偏更新保证。高噪声的一步图像和同一优化proxy可能失真，elite退化、方差塌缩和多样性也需独立验收；未闭这些接口时只保留提案，不拼成完整GRPO配方。多轮搜索与一次多抽即使候选数相同，也有串行适配和不同保留人口，全部候选的velocity/解码/判分、最终轨迹、reference求值与策略训练、选参和独立质量回归均付费；局部代理增益、曲线平滑或更少去噪步不认证净速、稳定与内容正确。提案、概率或净质量失配时，保留原Gaussian噪声、完整outcome rollout与既有flow/GRPO更新，不用更高训练内reward自行批准新策略。<!-- source-family:SF-2025-ARXIV-2510-02654 -->

对按confidence逐步填充的masked policy，训练还可保存实际填充轨迹，再把相邻几步已填token合成一组，按更早完成的组构造条件并在组内平均更新项。[受限轨迹训练分支](https://arxiv.org/html/2509.06949v1)由此将填充顺序、masked条件与credit粒度共同纳入训练数据，而不是用随机mask替代行为轨迹。合并会拿掉同组原先较早token所提供的条件，因此合并尺度是surrogate选择，不是同一likelihood的无损重排；逐token比率也不认证完整选位置/顺序的采样律或无偏policy gradient。不同block的同ordinal step可以拼成训练slice，但须保持原block可见性、填充mask、分组和冻结old-policy身份；另训step critic/GAE只是可选的付费信用估计，不为早步创造过程真值。合并、扩block与token/step比率改善都须分别验最终质量和墙钟，局部任务仍会反退，原文配置冲突不拼成可运行配方。teacher/SFT、完整rollout与验证、分组重算、critic、更新及长输出均计费；条件、credit或净预算失配时，保留原细粒度轨迹、已有mask surrogate或无critic的终奖组更新，不以更少训练位置批准普遍提速与可靠性。

<!-- source-family:SF-2025-ARXIV-2509-06949 -->

记录实际轨迹时，还要核对记录点是否覆盖采样器的所有状态转换，而不是只检查张量形状。比如一块里先把 `[M, M]`（`M` 表示掩码）填成 `[A, M]`，再进入循环得到 `[A, B]`；漏记第一次填充，最终文本不变，训练端却可能在错误的条件下为第二步重算概率。一个去噪训练实现的[修复](https://github.com/yjyddq/DARE/commit/4521b4788a46afd950b372a8890daea6162ff2c0)让逐步回放同时保留块首更新后的状态和该步新揭示的位置。逐步方案应能让每一条“更新前状态 → 更新后状态”对上本次动作掩码；若设计上合并步，则按定义重建分组状态和掩码，不能靠漏记模拟合并。多记状态和重算会增加成本，但回放未经这项检查时，不能用正确终点或对齐的 batch 形状来证明旧、新、参考策略在比较同一条件。<!-- source-family:SF-2025-RELEASE-DARE-ACTOR-20251228 -->

保留实际填充轨迹后，更新也可以只抽取其中部分时间，而不先合并或按entropy挑出高分step：rollout记录每个位置的揭示时刻，重算某个step时重新遮住当时尚未揭示的位置，使old/current/reference读取同一条件。[一条受限AGRPO分支](https://arxiv.org/html/2510.04019v1#S4)在已定义的有限step和上分层抽时间，等宽bin等权混合可保持uniform目标；单个bin内样本并非全域uniform，不能因此误判整体MC有偏。每个抽中项反传后先不更新参数，累积完再作一次optimizer step，以较小计算图驻留换状态重建与额外求值。这里的无偏只针对固定人口/权重下的该有限和，不替多token joint ratio、clipping、组内baseline或KL反传认证原终奖梯度；按EOS截短抽样域或把随机揭示换成confidence顺序，也须重新核目标和权重。应共同保存mask/揭示顺序、policy版本、block与EOS/温度、时间抽样及累积规则，另验最终质量和多样性；全部rollout、old/ref求值、重建、训练与回归计费。概率身份、截域或净预算未闭时，保原细粒度轨迹、完整step求值或已验masked surrogate，不由少反传位置、局部pass1或有限和无偏签发完整recipe与生产加速。<!-- source-family:SF-2025-ARXIV-2510-04019 -->

时间位置也可以由本批轨迹的动态读数提出，而不维持固定等宽抽样：对每步completion logits先跨token和batch平均entropy与inverse top-two margin，取相邻平均entropy差；先按时间次序收集超过均值加标准差的split，再以inverse margin较大的位置补足，所有样本共享区间。[一条受限ATPO分支](https://arxiv.org/html/2511.15208v1#S4)保留完整rollout及token-transfer masks，将区间内改过的位置重新遮住，用policy/reference重估条件logprob供原组优势surrogate消费。这里改变的是区间与重估人口，不是发现某个step的真实因果贡献，batch共享选择也不等于逐题最优配置。

Entropy相同的分布可以互换概率质量，batch均值还可抵消变化，逆margin在tie处亦须有真实数值约定；这些读数只能提出选择。Data-dependent非均匀子集没有给出原uniform梯度的等价或重权证明，坏trace时退回uniform也不保证其余分支从不变差。外部论文表格不是本实现的匹配重训；原关键曲线图标题为Countdown而正文称Math500，保留口径冲突，不据它发布统一task收益或稳定性保证。完整轨迹/中间state与mask驻留、统计、各区间policy/reference求值、训练与独立终态回归均付费，作者局部2–3%额外stepwall不等零计算。选择、数值或质量预算不合时，保留原uniform/完整step重估与终奖更新，不由少数动态split批准原objective不变、无偏credit或通用净速。
<!-- source-family:SF-2025-ARXIV-2511-15208 -->

完整轨迹终奖之外，还可以对一个冻结的中间 masked state 构造局部对照：缓存行为模型在该状态的 logits，保留已填位置，只对尚可动作的位置抽若干一次性全填候选，再用同一个 terminal evaluator 评价完整文本、形成同状态的相对信号。这不是从原 rollout 接着运行剩余去噪过程，也没有为中间位置创造 causal label；optimizer 只更新本次新填的 action positions，已填内容仍作 context。这个 Experimental 分支把完整轨迹的 outcome 信号与冻结状态内的候选比较分开，不能由其经验目标推得实际 policy gradient 无偏：归一化 surrogate、实际 branch sampling law 与组内 baseline 的桥梁尚未建立。<!-- source-family:SF-2026-ARXIV-2602-06462 -->

同 rollout 数、同 update 数仍不是同总预算：更多候选要另付 terminal reward 与 surrogate log-probability 求值，缓存原 logits 只免去相应的候选生成 forward。作者配置的实际吞吐约为基线的 0.4 倍，wall-clock 学习比较限于 Sudoku；增加候选数并非质量单调改善，部分 Countdown/GSM 设置也有退步。因此应共同冻结中间状态、mask、行为策略、评价器、候选数与完整成本，分别验收局部质量和净训练效率；状态或 surrogate 不可信、代价不合算时，保留完整 rollout 的 outcome GRPO、原 diffusion credit 或离线偏好，不以受限方差定理批准通用稳定性。

更新预算与信用估计还应作为两项独立选择：可按entropy只选择少数去噪step投入更新，再以一步completion近似的terminal reward作为局部baseline proposal。前者减少求值位置却引入截断偏差，后者仍不等于从该状态继续运行真实剩余trajectory；局部value proxy与最终reward的混合也不自动成为普通reward-minus-value advantage。若选择本身依赖当前policy的confidence，不能直接套用与参数无关的选择规则来省略selection score。<!-- source-family:SF-2026-ARXIV-2603-12554 -->

[EG-SPO的受限分支](https://arxiv.org/html/2603.12554v1)把entropy预算与一步value近似共同用于训练，但完整轨迹下的exact-gradient推导不认证实际top-k近似及confidence-dependent选择无偏；bounded advantage/梯度假设也不变成任意模型保证。候选completion、reward、组内中心化与裁剪/KL、额外backward均计费，FLOP估算和不同shots/已发表baseline不等同预算墙钟胜出。选择信号、value proxy或预算对照不可靠时，保留完整outcome rollout、原有frozen-state候选比较与标准diffusion surrogate，不以少更新step签发普遍效率或理论稳定性。<!-- source-family:SF-2026-ARXIV-2603-12554 -->

也可把整段输出作为一次action，以随机mask估计的sequence ELBO差构造长度归一的指数ratio，再用平方ELBO差作参考约束。[受限序列更新分支](https://arxiv.org/html/2512.03759v1#S3)减少逐token信用接口，却同时选择了新的surrogate：取长度根后不是原完整序列的概率比率，ELBO之差也不是真log-likelihood之差，平方项不能直接叫精确KL。共用mask可降低比较噪声，不消除variational gap或使整个更新成为无偏policy gradient；应共同声明mask law/重复数、长度、old/current/reference版本及约束系数，再验真实终态质量。长输出的受限收益不覆盖短规划反侧，更不证明序列化更新总优于step/chunk；完整rollout、全部mask求值和训练/选参仍付费。概率身份、输出长度或质量预算失配时，保已有step/chunk或signed masked surrogate与独立终奖评价，不由局部稳定曲线批准精确ratio、KL或普遍收敛。<!-- source-family:SF-2025-ARXIV-2512-03759 -->

Masked policy 的 likelihood 估计还有与 step 选择不同的符号责任。若只取得终态 log-likelihood 的下界，最大化它与把它用于负 advantage 的惩罚并不是同一保证；在同一冻结采样人口和 advantage 下，只有正支使用有效下界、负支使用有效上界，才得到相应 signed surrogate 的值下界，这仍不证明梯度同向或真实 reward 单调提高。一条[受限分支](https://arxiv.org/html/2510.09541v1#S3)据此区分两种证据估计，但有限 Monte Carlo 的 log-after-mean、负支上下混合以及 block-wise mask/prompt 扰动会改变偏差与估计人口，不能沿用形式界或严格最小方差作实施证书。应共同标识生成策略、reward/group、mask law、样本数、混合系数与更新次数，将额外 rollout、求值、搜索和评估计费，并以未参与选模的终局结果验收。已有时间加权 surrogate 与离线偏好仍是可解释的基线；近似条件、独立质量或净预算不成立时保留它们，不把更紧 proxy 或一组最好测试 checkpoint 当成普遍更稳的更新。<!-- source-family:SF-2025-SPG-META-OCT13 -->

估计器的驻留成本还取决于非线性位于求和内还是求和外：若多份mask的Monte Carlo估计先合成再进入非线性RL目标，反传可能同时保留多份图。一个[受限边界引导分支](https://arxiv.org/html/2510.11683v1#S3)按advantage符号构造Taylor/Jensen单项下界，使每份MC可分别反传、累积梯度后再统一更新；新旧策略重合且读取同组mask时，才与相应ELBO替代目标有局部值/梯度等价。这不是精确扩散似然的真实策略梯度，也不将等价传给离策略多次更新。节省的是MC激活子图驻留，参数、优化器、rollout和全部mask求值仍在；受显存限的baseline使用更少MC，也不证明同计算预算的唯一收益。显存/估计精度、局部任务质量及净训练时间应分别验收，更多MC仍可能反退；条件不满足时保原估计器、较少MC/重算或离线偏好，不由线性累积与较紧下界批准普遍收敛和总成本恒定。

<!-- source-family:SF-2025-ARXIV-2510-11683 -->

在masked policy的ELBO surrogate内，还可把时间积分和条件mask抽样拆成两层估计：外层不用每次随机抽时间，而取声明的有限求积节点与权重；每个节点内仍按原mask law独立抽样，组合各条件估计。[GDPO的受限积分分支](https://arxiv.org/html/2510.08554v1#S3)改变的是ELBO估计器，不是获得精确sequence likelihood或真实policy ratio。固定节点消去外层随机性，却引入求积偏差，内层方差仍按各节点权重平方、mask噪声和样本数共同累积；端点的1/t权重尤其不能由节点少或有限曲线宣告受控。应分别保存时间域、节点/权重、各节点mask人口与独立性、内层重复及旧/current/reference求值，另用未参与选点的参考估计区分偏差和方差。负log-bound直接相除不等概率比率，更紧ELBO也不消除variational gap的梯度，故不从估计器接口拼出完整GRPO配方或继承通用低方差率。全部rollout、奖励、各节点的模型求值/反传、校准搜索与分任务质量回归均费，所测模型和输出长度仍有反退。端点、概率身份或净预算不合时，保原时间Monte Carlo、更多独立mask或已验signed surrogate/离线偏好，不以确定性节点批准无偏策略梯度、统一稳定或免费提速。

<!-- source-family:SF-2025-ARXIV-2510-08554 -->

若外层不是连续时间而是有限个等权block，也可以不改成带求积偏差的节点近似：在每个block内仍独立抽时间与mask，只将有限预算从有放回抽block改为每块一次。[受限full-block对照](https://arxiv.org/html/2611.17754v1#S3)在样本数等于block数、各层独立且方差有限时，保持原block-surrogate期望并去掉block均值差造成的抽样方差；它没有消除层内mask噪声，更没有把surrogate变成精确生成概率或真实终奖梯度。预算不足时不可能每块都看，余数配额、mask可见性与loss权重须另行声明。估计值更稳也不等optimizer噪声同比下降：原局部测量的梯度方差降幅远小于loss估计降幅，每步覆盖所有block与最终质量收益亦未拆成唯一因果。Rollout、全部block求值/反传、奖励、选参与独立任务回归仍付费，相同MC项数不是端到端同费。应保存block/未来mask域、各层次数与独立性、old/current条件和实际裁剪/复用规则；目标、数据隔离或净收益未闭时，保原随机估计、较多独立mask与已验终奖更新，不由有限和无偏或单seed均分批准通用稳定、持出泛化和净加速。<!-- source-family:SF-2026-ARXIV-2611-17754 -->

Signed bound 的值关系仍没有约束训练途中 variational gap 怎样变化。写成 `ELBO = log π − D` 后，负 advantage 对 ELBO 的惩罚既可能降低坏动作的真概率，也可能只把非负 gap `D` 拉大；更新方向因而混入 gap 的梯度。一个替代分支是在当前 policy 的 rollout 上反复做 self-distillation，再执行使用 adequate estimator 的 policy update；充分表示、平滑性与保持原策略的理想蒸馏条件下，tight bound 才能把 proxy gradient 拉回相应的真实梯度附近。实际把同批 ELBO 最大化项加到每次更新，只是这一交替循环的近似，不能继承 oracle 的单调 return 保证；reference 人口上近似最优也不自动控制新 policy 的 occupancy。该分支的[受限对照](https://arxiv.org/html/2606.13795v1#S3)在 LLaDA-8B 和两个连续控制任务中支持稳定性改善，但数学收益较小、seed 敏感，正则过强会退步，连续控制还只做了训练前的一段蒸馏。Rollout、额外 ELBO 求值、蒸馏、系数搜索与独立终局评价均要计费；gap、质量或净预算失准时，保留原 signed surrogate、较弱正则或离线偏好，不把“界更紧”当成完整策略改进证明。<!-- source-family:SF-2026-ARXIV-2606-13795 -->

masked policy 的更新还须冻结 surrogate 的权重与 rollout 人口：用互补的两个 mask views 使每个 token 被预测一次，再取单位权重而非 `1/t`，改变的是原 masked ELBO-surrogate 的时间加权，不是得到 exact sequence likelihood；据此构造 SFT、偏好或组相对 loss，也不意味着三者的目标或 KL 功能全部等价。另一项人口干预只在组内全低分时，把 ground-truth answer 强制放入新的 rollout，让其余位置获得训练信号；这把标签条件下的轨迹带进更新，正确 answer 仍不认证 reasoning 内容。两视图、online surrogate 求值与 forcing 都付额外成本；受测消融中 100% forcing 坍缩，而较低比例更好，质量/repetition reward 也只是所选任务的 proxy。应把 mask、权重、行为模型、forcing 比例及强制位置共同纳入 experiment identity，分别测自由生成与标签条件人口；目标或人口失配时，恢复原时间权重、未强制 rollout 或离线监督，不能把局部效果当成统一无偏 policy gradient。<!-- source-family:SF-2026-ARXIV-2602-14147 -->

## 为什么 GRPO 不是“无 Critic 的免费 PPO”

移除 critic 节省：

- Value model weights。
- Value gradients 与 optimizer states。
- Value forward/backward 和 value loss。

但每个 prompt 需要 `G` 个 rollouts：

```text
rollout tokens per prompt
= sum_(i=1)^G |y_i|
```

固定题数、回答长度分布且逐条判分时，`G` 翻倍，预期生成 token 总数、判分次数和需记录的轨迹量也翻倍。共享前缀、批量评分和流水并行会改变墙钟与峰值内存；若每条长推理都得独立续写和验证，rollout 仍可能是主成本。

因此 GRPO 的系统 trade-off 是：

```text
less learned value state
<-> more grouped generation and reward evaluation
```

多步任务中，也可以把同 task 已采轨迹按声明的文本 state 聚组，用组内 discounted return 均值作非参数 value，再构造相邻 state 的 TD residual 与 GAE，而不为整条轨迹广播一个 episode offset。[GAGPO 的受限对照](https://arxiv.org/html/2605.13217v1)支持这种 return 复用，但相同文本不证明隐藏状态或策略可见 history 相同，均值又含本次样本自身，不是独立的精确 baseline。若整段所有 state 都是 singleton，均值就等于各自 Monte Carlo return，按其递推每个 TD residual 为零，不能照录成自动退回 MC 信号；只有当前一步 singleton 则未必如此。归一人口是同 task 的全部 steps，action 内 token ratio 的几何均值也不等整串概率的 importance ratio，不授无偏信用或硬 trust region。State key、组统计、全部 rollout/回报、递推与调参均计费，局部任务仍会反退；状态 alias、复访支持或预算不合格时，保留终局 group baseline、明确 state 监督或已校准 critic，不由省一份 value network 认证免费、稳定或真实因果贡献。<!-- source-family:SF-2026-ARXIV-2605-13217 -->

同一任务的多条轨迹，还可以按动作执行后得到的观察合组，而不要求它们从完全相同的动作前状态出发。对每次工具调用记录结果观察与后续 discounted return，先在同一输入内按 exact hash 聚组，再对文字结果作有限近似匹配；只有有比较样本的组才提出 step advantage，与原 episode advantage 合用。[当前明确的受限结果分组](https://arxiv.org/html/2606.12830v2#S4.SS3)并不证明相似结果来自同一隐藏状态，或这些动作拥有相同因果价值；工具 observation 是条件，直接更新仍只落在所生成的 thought/action tokens。

放松匹配增加了可比较候选，也会把不相干的结果混到一起：该对照中，更低文字阈值令有非零 step advantage 的轨迹更多，准确率却下降。因此组覆盖率不是 credit 正确率，代表文本、阈值、工具输出与历史身份须共同冻结，不能把更多非零更新当作更可靠学习。工具、轨迹制备、全部 rollout、分组与独立答案评价都付费，局部平均改善也保留任务反退；结果 alias、工具漂移或净质量失配时，保留 exact grouping、原 episode baseline、可信过程监督或已验 critic，不由同一结果描述认证状态等价、无偏信用或真实执行安全。
<!-- source-family:SF-2026-ARXIV-2606-12830 -->

### Policy-implied Value 是 Group Baseline 与 Learned Critic 之间的条件分支

Group-relative baseline 在同 prompt 能稳定产生可比较样本时省去了 critic；learned critic 则在跨状态 credit 需要泛化时提供更丰富估计，但新增一套模型与 stale-value 生命周期。中间分支可由当前 policy 与固定 reference 的 log-ratio 构造 policy-implied value，让 value signal 与 policy revision 同步，而不单独训练 critic。

它减少 value-model 状态，却没有消除估计偏差：固定 reference、系数 schedule 和 exact-KL 计算都进入 run identity，log-ratio 也不自动等于真实 return。组内比较充分时继续使用 GRPO baseline；任务状态丰富且估计误差可独立验证时 learned critic 仍合理。现有结果只覆盖作者的数学推理设置与理论假设，不证明该分支能在任意长程、工具或高并发 rollout 中替代 critic。
<!-- source-family:SF-2026-ARXIV-2606-20008 -->

另一个分支先承认完整序列的监督不能唯一识别每个 prefix 的价值：不同局部 score 分配可以得到相同累计 log-ratio，因而“序列偏好模型可用”不授权任意中途查询。可以另外训练一个 implicit prefix scorer，用终局 outcome label 约束归一化 prefix score，再对 old-policy 的高概率词表候选计算局部 TD 信号，同时保留实际采样分支的 GAE 与 outcome。这里 scorer 是新增的训练状态，不是上一分支无需额外模型的 policy-implied value；候选词表的比较也没有为未执行 token 创造真实的反事实终局。Verifier 继续拥有 outcome，scorer 只提供局部更新 proposal，policy、reference、old-policy candidate set 与 scorer refresh 必须保持版本绑定。

它以额外 scorer 训练、候选前向与在线 refresh 换更细的更新接口，却增加局部/长程目标失配、在线估计漂移与词表截断偏差。Prefix BCE score 不自动是校准成功率，局部 TD 与单条最终结果低相关也不单独证明信号无用；应分别验 prefix 排序、实际更新和最终 task outcome。作者数学推理实验中早步/晚步权重适合不同选择目标，部分组合未稳定超越 GRPO，不能推所有候选更新都有收益或没有新增成本。组内结果可比、scorer 不稳或预算紧时，原 group baseline 与采样 GAE 仍应保留；需要独立跨状态价值估计时，显式 critic 也不因此被取消。<!-- source-family:SF-2026-ARXIV-2604-13197 -->

还有一条需要区分两个训练目标的 prefix 分支：在多个中间推理预算截点采样完成，得到当前 continuation policy 下的 Monte Carlo 可解性标签；BCE 只训练 confidence probe，policy 则接收终局答案 reward 与正确/错误前缀集合的相对 confidence margin。前者估计局部可解性，后者优化两类前缀的可排序差距，不是直接让 policy 最小化每步概率误差；probe 也不获得证明过程正确的权限。<!-- source-family:SF-2026-ARXIV-2604-23333 -->

多预算、多 completion 增加训练采样与 probe refresh 成本，标签又随 policy 改变。相对 margin 改善不保证绝对概率校准，校准改善也不保证任务准确率全面提高：[exact-v1 §3–4](https://arxiv.org/html/2604.23333v1)所测数学任务中普通 GRPO 的整体 accuracy 仍最高。应分别验 probe calibration、margin、终局 outcome 与 held-out compute selector；漂移、样本支持或预算不足时保留原 group baseline/outcome-only 更新，不让旧 probe 分数自动控制更多推理或发布。

Prefix 上增加 scorer 是序列时间轴上的细分；若模型对同一个待输出 token 反复运行共享 transformer，还存在内部计算深度轴。普通 terminal-loop loss 的反向传播已经经过前面的 loops，不能称它们没有梯度。另一条分支在每个 loop 的表示上读取同一词表分布，对 terminal-loop policy 采出的 token 使用加权的各 loop log-probability surrogate，仍由最终答案的二元 verifier reward 产生 group advantage，并仅在 terminal 分布上计算 reference KL。差额是增加直接 loss 入口，不是为每个 latent step 取得独立 outcome 真值；把同一 advantage 赋给所有 loops 也不识别真实因果 credit，不能据此宣称与 terminal policy expected-return 梯度无偏等价或不再需要正确性监督。

这类监督必须与循环次数、权重、sampled policy 和 vocabulary readout 版本绑定，并核实际 memory/packing 成本。[RLTT 的受限配置](https://arxiv.org/html/2602.10520v1)已有 per-loop logits，新增主要是保留多 loop log-probability；作者为适配显存将每 GPU token packing 上限减半到 8192，并用更多 mini-steps 补足原 batch，不是统一无成本。四 H200 上同 Ouro 2.6B、四 loops、140 updates 的有限比较支持该训练分支，但相同 emitted-token 上限不自动等于任意模型的 FLOPs 或端到端成本相等，各 loop 权重在不同任务也有取舍。显存不足、内部目标互扰或终局质量回归时，保留原 terminal-only outcome/group baseline；独立 prefix probe 与 learned critic 仍解决不同的估计问题，不因新增内部 head 被取消。<!-- source-family:SF-2026-ARXIV-2602-10520 -->

## Group Size 改变什么

较小 `G`：

- Rollout 成本低。
- Mean/std 估计噪声大。
- 二值 reward 更容易全相同。

较大 `G`：

- 更容易产生正负相对样本。
- 统计更稳定。
- Generation、memory 和 straggler 成本更高。

把订单题临时改成只判对错。假定每次独立采样且成功率同为 `p`，全对概率为 `p^G`，全错为 `(1−p)^G`，剩下的才有正负对比。若 `p = 1/2`，`G` 从 2 翻到 4，单组出现对比的概率从 1/2 升到 7/8。可若总共只能生成 24 条回答，前者能采 12 题、平均 6 组有对比，后者只能采 6 题、平均 5.25 组有对比。增加组大小换来的是**每题**更可靠的比较，未必是更多有信号的题。这个算例只数混合组，不把它当作梯度质量；真实预算还要计长度和判分。若成功率接近 0 或 1，即使扩大 `G`，混合组仍可能稀少，才要考虑调整课程、奖励或任务分布。

相同的初始正确率，也可能来自不同的可选策略人口：一个模型只有单一路径、在不适合的题型上失败；另一个已见多种路径，却尚未按问题选择。诊断 RL 收益时，可在固定任务和起点下同时观察策略选择比例与每种策略条件内的成功率，再比较只变 SFT 策略多样性、只变 RL 难度或题型比例的对照。可见推理模式变多或某种词频放大，可能只是问题被重新分派，不应单独叫作新算法或能力诞生。

[受限有限域算术对照](https://arxiv.org/html/2606.13125v1#S3)在较易题上的初始聚合准确率相近，不代表较难评价上的起点也相同；其中混合 forward/backward 的 SFT 起点经 RL 学到较好的题型分派；选择稳定后，条件内质量仍可继续提高，而较易 RL 数据不足以复制较难数据的全部收益。这只支持该小模型、显式策略、数据与预算下的选择/改进区分；规则解析的 trace 不证明内部算法身份，也不证明 RL 永远不能发现新策略或所有任务都应加难度。多起点训练、分策略评价和全部 rollout 均付费；策略标签、难度支持或净质量不稳时，保留普通 outcome RL、显式 SFT 与逐切片回归，不用一个聚合成功率替代能力来源诊断。
<!-- source-family:SF-2026-ARXIV-2606-13125 -->

调整 curriculum 还要问相邻难度能否传递学习信号，而不只是各题是否出现过成功。在一个受限的群作用状态追踪模型中，固定 MLP 已拥有单步原子技能，单层 attention 仅靠正交位置标识关联操作；从零初始化的 `Q` 出发，只更新 `Q`，对各长度均匀混合并使用精确期望的长度归一 terminal-reward 梯度。此时过大的长度比例仍可产生长平台期，适中的比例则使较短 horizon 的更新为下一 horizon 提供 gradient relay。这个条件分支依赖有限非交换单群的单纯传递作用、随状态数增长的指定长度范围及步长，不是从成功率直接推导真实 LLM 的课程阈值。作者的 `Z96` toy 实验改用交换群并加入 EMA baseline 与 entropy 项，提供受限现象而非同一理论前提的验证；其终点正确率也不认证全轨迹正确。实践仍要分别观测各难度的学习进展、稀有成功与实际梯度估计噪声，计入更多难度层的采样/验证预算；原子技能、语义上下文或规划方式同时变化时，保留随机 coverage 与静态 curriculum，不把“混合更平滑”当作普遍最优。<!-- source-family:SF-2026-ARXIV-2602-14872 -->

真实交互训练还可以把允许的环境步数上限作为课程状态，而不只改变题目或组大小。短上限先限制探索树与终局reward的等待，随后按训练阶段逐步放宽，让policy学习更长的行动链；这里增加的是一次训练episode可交互的horizon，不是组内样本数，也不等测试时多试几次。[AgentGym-RL的受限对照](https://arxiv.org/pdf/2509.08755v1)中，较长固定上限曾出现reward回落，逐步增加上限则在所测任务改善后期学习，但这不导出所有环境通用的阈值或最优schedule。更长horizon同时改变可见状态、终止人口与环境调用/生成量，须绑定cap schedule、终止与reward定义，并用无课程的静态上限核最终任务质量；同训练轮数不能代替同token、环境调用或端到端预算。扩展后信用过稀、冗余交互或费用失配时，保留固定cap、显式子任务监督与分难度验收，不把终局成功当全轨迹正确或生产安全。

<!-- source-family:SF-2025-ARXIV-2509-08755 -->

反馈频次还可以反向收紧，而不是只逐渐放宽环境horizon：每turn允许输出多个由host顺序执行的actions，用相邻state改变的有效action比例重标outcome，再按近期turn均值与观测max逐阶段降低turn cap。[WMAct的受限分支](https://arxiv.org/html/2511.23476v1)因此将训练反馈课程与部署single-turn消费分开；单turn仍可能很多动作，不等零环境执行或同总费。State改变不认证前进或信息增益，往返也可比例为1，失败outcome为0又没有自动细进展；在原cap确约束max时新cap可不增，但不保证必达1，未闭取整/最低cap不补recipe。全map、显式规则与host执行是训练支持，单轮答对不能独证参数中学到真实可干预world dynamics。应绑定action/turn计数、状态比较、cap时钟与outcome，分别验单轮计划、全部动作和原能力；局部表/课程并非所有设置最佳。SFT、所有host反馈/多action、rollout/critic与统计、独立合法计划和质量回归均费；无进展、cap支持或预算失配时，保固定cap、更多真实反馈及可信执行检查，不由少turn批准无hack、真实内化或端到端净省。
<!-- source-family:SF-2025-ARXIV-2511-23476 -->

放宽交互步数，还要明确每一步保留什么条件信息，而不能只把截图数当上下文预算。[受限live-web训练对照](https://arxiv.org/html/2606.02031v1#S5.SS4)保留历史reasoning/tool calls与逐call文本反馈、仅留最近截图，并在rollout和优化重建同一managed context；丢旧图不等删除历史，文本反馈也不是完整环境真值。同起点的15步对照中，去历史reasoning或反馈会退步，增加第二张截图却有增有退，因此context消融应对同horizon基线，不把15→30课程的全部收益归给某种记忆。截图/token、browser、失败及被筛rollout、judge和训练均计费，更多SFT同时改变数据人口也不能证明可塑性单因果。条件重建、视觉支持或净质量不稳时，保留已验context/horizon与独立任务评价，不从更少截图、较高终奖或被排除失败后的成功率批准普适最优和真实运行可靠性。<!-- source-family:SF-2026-ARXIV-2606-02031 -->

这里还要把“能够形成相对更新”与“覆盖同一题的稀有正确解法”分开。固定 prompt，若 `G` 条回答独立同分布、reward 为二值，记总成功概率为 `mu`，某个指定稀有正确轨迹集合的概率为 `tau`（`0 < tau < mu`），则 mixed-outcome 概率为 `1 - mu^G - (1-mu)^G`；既有正负结果、却未采到该集合的概率为 `(1-tau)^G - (mu-tau)^G - (1-mu)^G`。因此相同成功率可以隐藏不同的正确解法分布：组内 reward 有方差，只证明本组存在比较信号，不认证稀有正确模式已经获得正向样本。这是同题 trajectory coverage 的问题，不能用增加稀有题的 curriculum coverage 直接替代。

当目标同时包含单次正确率和探索覆盖，验收应分账报告 pass@1、固定生成预算下的 pass@k，以及稀有正确轨迹的覆盖代理与构造成本；较高 pass@k 也不能独自认证真实解法多样性。依据基础模型 likelihood 或聚类定义的“稀有”依赖所选模型、候选池和标签，额外采样、验证或 judge 调用必须计入预算。上述概率只描述固定 policy 的 iid 二值采样，不证明共享参数的长期训练必然收缩或保留某个模式；只需可验证单次正确率、代理不可靠或采样预算有限时，普通组内比较仍是直接基线。
<!-- source-family:SF-2026-ARXIV-2602-06717 -->

当整组采样长期全失败，继续扩大组或改entropy仍可能只增加没有正向信号的轨迹。一条受限分支把人工短解题prefix作为条件，随后仍由当前policy生成并验证续写；prefix不进入模仿损失，guided与原prompt的unguided rollout共同训练。这与直接把成功全文当demonstration不同：它先让当前策略从较易到达的中途状态取得成功，再检查这种学习能否返回无prefix任务。应保存prefix来源、长度、选取策略和conditional policy身份，不能仅因suffix由当前模型生成就称整个原prompt分布纯on-policy。

[POPE的必要对照](https://arxiv.org/html/2601.18779v1)在Qwen3-4B的near-zero数学题上使用1:1 guided/unguided，前置128条长rollout筛难题，再以8条续写训练；人工oracleprefix和筛选/验证均有成本。禁止回溯到prefix所述步骤的干预使guided表现提高、unguided迁移变差，只支持上下文重叠或“stitching”的行为假说，不认证内部因果；同prefix监督对照也不证明所有难题都适合这条路径，未成功运行的LUFFY不构成有效胜出比较。依赖prefix的高成功率不代签无prefix能力；缺少所需知识、prefix失真或迁移不稳时，保留明确SFT、普通outcome RL和逐难度评测，不用人工开头隐藏部署时仍需脚手架的事实。<!-- source-family:SF-2026-ARXIV-2601-18779 -->

外部prefix的另一条边界是梯度属于谁：从正确的off-policy trace选定开头，屏蔽开头的loss，只对当前policy在该条件下采样的completion作reward update，并保留一定比例原prompt rollout。[PrefixRL的目标分析](https://arxiv.org/html/2601.18795v1#S3)在全部外部trace正确且policy class可实现相应deterministic成功策略时，证明存在同时最大化prefix条件与无prefix目标的global optimum；这不说明两种目标梯度相同、每步改进一致或有限训练一定找到它。另一个sample bound依赖NPG、可实现finite-Q critic、off-policy/current-policy混合行为与prefix-state覆盖及输出mixture，与实验的REINFORCE和有限固定切点并非同一算法，不能借理论替实践担保。

部署是否能去掉开头仍须单独测。受限数学实验以3:1 prefix/no-prefix、三个40–80%切点、每prompt八rollout训练，并比较相关和无关prefix；较长或跨模型prefix可能更迟迁移，Llama→Qwen也弱于相反方向。两道题的keyword策略只是行为proxy，不读出“回想被注入内态”的因果机制；Llama基线都先作同一distillation，难题人口与前置rejection采样须保存。2ND sampling加6ND update并计入rejection的FLOPs估算，不等生产wallclock或完整系统费用。无prefix质量、跨family匹配或成本不合适时，保留可早停的显式SFT、原prompt RL及固定辅助条件，不用correct trace的身份替代实际迁移验收。<!-- source-family:SF-2026-ARXIV-2601-18795 -->

屏蔽哪些token的loss，还要与改变attention可见性或局部反向导数分开。若希望答案更多依赖中间推理，可在更新时禁止answer直接读取prompt；这同时改变了重算forward的条件，不能默认仍与原rollout是同一计算。另一条分支保持forward数值不变，只停止answer→prompt attention logits上的梯度，或只让指定CoT位置直接贡献某些线性参数的更新；它们限制的是不同的学习入口，不证明prompt信息或其他间接梯度已被彻底隔离。[受限信息流干预](https://arxiv.org/html/2605.24286v1)因而须同时保存rollout协议、forward mask、backward mask与loss-token支持，并把答案正确性、CoT条件充分性及shortcut诊断分测。可监测的推理不等于已消除reward hacking，局部指标改善也不识别唯一内部原因；重算、额外前反向与诊断评价均计费。条件失配、诊断不稳或任务收益回退时，保留原outcome-GRPO、独立过程验证和显式条件合同，不把一个mask当作faithfulness保证。<!-- source-family:SF-2026-ARXIV-2605-24286 -->

若 prefix 由 initial policy 的 rejection sampling 产生，可先选择最短已验证正确轨迹（没有正确项时仅有最短 fallback），冻结其开头，再让 current policy 续写；随着训练缩短可见 prefix，并按 hybrid rollout 的经验成功率调节长度偏好。这个成功率属于“给了何种开头”的 conditional 人口，不是题目的固有难度，prefix 来源、长度 schedule 与 difficulty coefficient 应一起保存；只训练 suffix 也不证明原 prompt 分布纯 on-policy 或无脚手架迁移。[PACE 的受限数学对照](https://arxiv.org/html/2602.11639v1)中更长 prefix 未必更好，前置 rejection、prefix prefill 及长度 reward 仍付费，32 A100/batch64/group8 训练并非免费探索。Fallback 开头、无 prefix 质量或成本未验时，保留原 prompt/outcome RL、经核正确的固定 prefix 或明确 SFT，不把更短输出当成已经减少完整训练预算。<!-- source-family:SF-2026-ARXIV-2602-11639 -->

同一题内的提示长度也可以成为在线反馈状态，而不只沿训练步数退火：把该题的候选预算分成若干顺序轮次，每轮记录实际hint比例与可验证成功率，拟合有限响应曲线，再反解下一轮prefix长度以接近声明的目标成功率。[受限hint控制器](https://arxiv.org/html/2509.06923v1)把测量与下一次条件采样接起来，但未测时补入的“无hint全错/全hint全对”端点是拟合假设，不是真实观测；无hint已超过目标、曲线不可逆或目标不可达时不能强行给出长度。有限二值样本、重复点归并、policy/题目与曲线revision共同定义控制状态，hint条件成功率不识别独立真实能力；局部Fisher/改进上界也不认证某个成功率普遍最优。各轮输入不同，合并回答作组统计不等原prompt同条件iid采样，generated-token RL与hint监督还须保各自梯度支持，原目标口径未闭不拼成运行recipe。teacher步骤/筛题、全部hint prefill、顺序生成/验证、拟合/调参和两路更新均计费；有限任务会反退，训练内命中目标不代无hint验收。响应拟合、条件支持或净收益失配时，保留已验固定prefix、静态schedule或原prompt/outcome RL，不让controller读数批准无脚手架能力或免费探索。

<!-- source-family:SF-2025-ARXIV-2509-06923 -->

即使同一题已有按成功率选提示长度的控制器，也不能据此决定哪些 token 应更新。可以在同题保留无提示和带参考前缀的两路；从无提示成功率选择尝试多少辅助，再比较两路成功率和组内优势符号，决定在自产续写之外是否给复制来的前缀正向信用。这个分支的重点不是让提示越多越好，而是把探索时得到的条件与梯度实际覆盖的位置分别记录；带提示更常解出也不说明参考 token 在任意题目上都应被模仿。[ADHint 的受限实验](https://arxiv.org/html/2512.13095v1#S4)以代理熵调节相容性，复制位置的旧策略概率设为 1 不是实测教师行为概率；不同条件的优势和比例也不是无偏原题策略梯度。无成功样本、零优势或续写太短时应独立检查估计支持，并用无提示回归判脚手架依赖。教师制备、两路采样、评分和更新均付费，固定更长前缀在有限表中反而可退；优势、提示质量或净成本失配时，保原题 RL、只训自产续写或明确分开 SFT。<!-- source-family:SF-2025-ARXIV-2512-13095 -->

人工或外部成功prefix不是唯一的探索脚手架来源。一个受限分支先用同一骨干模型初始化问题分解器与固定的代理解题器：前者提出子问题，后者在原问题与子问题条件下多次尝试，以“至少一解正确”与格式检查的乘积奖励训练分解策略，再将子问题冻结为离线训练注释。这里的提示质量依赖指定代理（作者使用Qwen2.5-7B-Instruct）与采样预算，不证明每个子问题真实正确，也不保证能迁移到任意解题模型。随后训练的reasoner仍先在原问题上生成普通rollout；仅在成功率低于阈值时增加带子问题的探索，把选出的正确回答用于不包含子问题的辅助学习，普通outcome RL并未取消。关键差异是分开“探索时使用什么条件”与“参数更新希望保留什么依赖”，而不是把分题文本本身当作必须模仿的答案。<!-- source-family:SF-2026-ARXIV-2602-00759 -->

[A²D的受限对照](https://arxiv.org/html/2602.00759v1)支持在所测数学协议中保留正例选择、提示移除与多样prompt，持续在训练和测试注入同一子问题可能形成脚手架依赖；但去提示测试的表现仍须单独验收，部分任务也低于普通GRPO。分解器训练、代理多次验证、离线注释与额外guided rollout都是成本，64条普通rollout对照不等于完整训练预算匹配。v1把辅助loss称作NLL而Eq3/5没有写log，附录算法仅引用这些式子，故此处只采用条件采样与更新责任接口，不把原式当可执行目标或无偏policy-gradient保证。提示不可靠、正例稀少、无提示迁移或预算不合适时，保留原prompt RL、可审计的人工prefix与明确SFT，而不以无外部强teacher推导免费自进化。<!-- source-family:SF-2026-ARXIV-2602-00759 -->

分析producer也可以先在信息受损的题目上学习，而让解题consumer读完整原题评它是否有用：同一基座分别初始化Thinker与冻结Solver，对问题/答案线索作mask，由Solver在原图、原题与分析条件下的正确性和格式反馈训练Thinker；下一阶段再让它直接消费原题，并把所得状态交下一轮。[DoGe的有限分支](https://arxiv.org/html/2512.06835v1)因此改变分析的训练支持与应用支持，不让冻结Solver成为独立真值来源，也不等于训练和部署始终读同样信息。Mask/原图与问答权限、外部教师/knowledgepool、seed筛选、两stage及每轮初始化须共同保存；原式只定义初始化时不补成额外目标。受测Solver正确率只说明对该consumer/采样预算的效用，不能从熵或表示图证明普遍新知识、因果视觉grounding或无hacking；某轮Hall/MathVista及均值反退，跨轮最佳不能拼成一个checkpoint。全部教师/池制备、mask与失败rollout、多次估奖、两阶段训练及无mask/旧视觉能力回归均费。分析支持、无mask迁移或净预算失配时，保可审真实题库/可信标签、原题outcome训练与固定hint，不由自演化或多轮叠代批准持续单调、无害扩能和免费自证。

<!-- source-family:SF-2025-ARXIV-2512-06835 -->

中间策略提案也可随当前解题器的表现更新，而不先用固定proxy把子问题冻结为离线注释：为同一原题另设自然语言提案policy，以解题policy在该提案条件下的平均正确率提供反馈，解题器则消费题目与提案学习outcome。[双consumer的有限训练分支](https://arxiv.org/html/2510.02263v1#S5)分开“提出什么策略”与“如何据此求解”；实际提案器因在线评奖费用采用batched offline RFT，解题器另行更新，不能统称两个在线GRPO。条件正确率不是已扣无提案基线的因果收益，也不认证提案跨题可复用；解题器过强/过弱都可能让反馈无差分，提案直接泄露答案或解题器忽略内容仍是失败路径。提案/solver版本、条件输入、成功判据与实际更新节律须共同保存，不能让自然语言“抽象”名称代内部算法证明。

为限制无提案的学习捷径，这份配方还混入原题无提案人口，将其任务advantage置零但保留reference KL；仅把reward设零不自动实现同一门。这个门限定谁消费任务更新，不保证有提案时必然理解内容：非空前缀也可成为捷径，shared参数的别处更新仍可改变无提示分布，有限KL不是逐题能力保持证书。局部条件/无条件结果应分验，四提案事后最佳不当单次可部署质量；单模型兼做两role而很快丢提案能力是有限合并失败，不是普遍不可能。m个提案乘k份解只数样本，不等完整compute；teacher总结/筛选与SFT、全部提案/条件解生成及离线评奖、双模型训练驻留/KL和独立无提示回归都付费。反馈饱和、内容依赖/无提示质量或净预算失配时，保可靠outcome、经核固定hint/原题RL与独立检查，不由更多成功条数或较高adherence分批准faithfulness、无泄漏或免费探索。

<!-- source-family:SF-2025-ARXIV-2510-02263 -->

只按 reward variance 选题在二元 verifier 下很直观，却会把“偶然不稳定”与“位于当前能力边界”混在一起。
selector 可以联合 success rate、同题输出分歧与学习到的难度，优先分配一次性 RLVR 预算；curriculum
owner 只决定采样 proposal，verifier 仍拥有 outcome，trainer 才提交参数更新。它用额外 selector 训练和
周期评测换更密的有效 credit，却会产生 selection bias、冷启动误判和困难长尾遗失，因此必须保留随机
coverage slice 与静态采样 fallback。作者结果只支持其 one-shot 设置，不证明该 selector 对所有 policy
阶段优于 reward variance。
<!-- source-family:SF-2026-ARXIV-2605-01823 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11235:start -->
Curriculum selector 还可以从当前 policy 的近期输出中学习“哪些题现在值得分配更多 rollout”。条件分支让同一 policy 读取带 evidence 的 in-context judgment，生成难度/收益 proposal，再以 Top-B 方式分配训练预算；self-judgment reward 只负责 curriculum sensor，外部 verifier 仍拥有 outcome truth，trainer 只消费冻结后的选择结果。这样比静态难度表更贴近能力边界，却会形成 policy 与 selector 的耦合反馈。

该路径增加 ICL evidence 构造、解析、self-bias 与选择偏差；移除 ICL evidence 时作者实验出现 87.6% parse failure，说明 sensor 并非无上下文可用。最高 67% wall-clock reduction 和约 3.9% overhead 只属于作者 workload，不能外推生产集群。Evidence 缺失、selector 漂移或关键覆盖下降时，应回退 random coverage slice、static curriculum 或 external selector。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-11235:end -->

### 同步 Group Size 也可以由 Straggler Risk 有界调节

<!-- semantic-body-binding:SF-STRAGGLER-AWARE-RL-GROUP:start -->
固定 `G` 在设备、长度和环境延迟稳定时最容易复算，也保持每次 update 的统计口径一致；但同步 on-policy rollout 的完成时间由最慢样本决定，长尾一旦变化，继续扩大组会用更多等待换来很少的新比较信息。受约束的 controller 可以从已完成样本更新 straggler-time posterior，在保持同步与当前 policy identity 的前提下，选择仍能满足风险上限的 group size。Scheduler 拥有采样数量 proposal，group builder 冻结最终 membership，optimizer 只能消费完整、同版本的组，不能为了吞吐接纳过期或残缺 trajectory。

动态 `G` 用较低 barrier 等待换来组间方差、controller 误差和 measurement drift；posterior 失准还可能系统性缩小困难任务的样本数。因而需要同时报告 group-size 分布、完成时间尾部、mixed-outcome rate、gradient variance 与最终质量，并保留静态 `G` 作为低方差 fallback。作者证据只覆盖其同步 on-policy workload、控制器和实验分布，不证明所有环境都能在不改变学习动力学的情况下提速。
<!-- semantic-body-binding:SF-STRAGGLER-AWARE-RL-GROUP:end -->

生成前还可固定group size而改变题目分配：用受限历史rollout建立每题成功率的工作后验，再把题均值的不确定性与同组响应相关性分开，预测新组出现非同reward的机会，按它加保底探索选择题。历史bank只作初始化proposal，当前policy的真实组继续更新统计；非退化不等有益梯度，相关模型的校准也不自动改变已知成功率下的题目排序。它不同于生成后丢弃全同组，也不同于为尾延迟调G；旧policy、稀疏标签和人口漂移会使预测失配，需独立验heldout质量、各题覆盖及实际新尝试数。旧bank生成/存储、校准、全部新rollout和训练均计费，不能把较少新rollout当总成本更低；信号或质量不合时保留均匀题采样、固定G和原独立评价。 [受限研究的机制与证据](https://arxiv.org/pdf/2610.28785v1)。<!-- source-family:SF-2026-ARXIV-2610-28785 -->

历史成功率还可与两份固定reference的测量共同维持，而不等到每题重新rollout才更新：先用reference成功率作有限插值估计，给未选题加入有界伪计数；选中的题则以本轮真实成功/失败替换这份预测，再折旧旧统计、保留基本prior，形成下一轮选题状态。这里的Beta参数是适应移动policy的工作记忆，不是把旧标签和插值量认作本轮新增的独立观测；reference身份、有限采样数、插值/截断、折旧时钟及真实结果覆盖规则都须和policy revision一起保存。

[BOTS的受限机制](https://arxiv.org/html/2510.26374v1)由这份状态提名成功率接近目标值的题，改变的是rollout人口，不是真实梯度效用。作者当前所指实现选择靠近目标的负绝对距离，并以较小lambda保留更长历史；v1部分正文方向相反，一般上下极限等式也不由其区间证明成立，不能照抄为已校准posterior或完整理论配方。Reference误差、旧policy漂移与伪计数反复复用可能放大偏差，须另验覆盖/真实当前成功率与heldout质量；更多有效组或更早达到历史峰值不等净训练更快。两reference全池rollout、插值/统计维护、所有选中及弃用生成、训练选点和独立任务回归均计费；参考支持、质量或净费不稳时，关闭伪计数/减短历史，保随机覆盖、真实组统计和普通固定预算GRPO，不让低在线选择开销兼任全生命周期省费证明。<!-- source-family:SF-2025-ARXIV-2510-26374 -->

追加rollout也可按每题统计量的边际变化分阶段分配，而不只预测下一组是否非退化：先给各题基础样本，再用成功率置信区间半宽的下降量加探索权重提出下一批预算。[XRPO的受限分支](https://arxiv.org/html/2510.06672v1#S4)把这个量用作allocator，不使Student-t区间自动成为自适应二元采样的覆盖证书；基础、追加与最终组人口必须对账。为全零组加入先前成功解的ICL会同时改变条件输入，借外部embedding找新颖样本又增加一份sensor，不能把所有差额单归增加探索。长度归一likelihood也不是轨迹entropy，随advantage限幅的bonus在原advantage为零时可能仍为零；原算法返回量与更新量未闭时不照搬完整recipe。应保存各阶段policy/提示、seed来源、embedding与最终membership，并另验无提示任务、困难长尾和真实组目标。全部基础/弃选/追加rollout、检索/ICL、verifier、更新及回归均计费；较少收敛steps不是墙钟加速，原任务也有反退。信号、采样条件或净质量失配时，保均匀题目、固定完整G与已验outcome目标，不让CI宽度或新颖分数兼任答案真值和无偏更新保证。<!-- source-family:SF-2025-ARXIV-2510-06672 -->

### Mid-rollout 提前停止只能取消低边际信息轨迹

固定生成完整 `G` 条 response 保持 group membership 简单，也不会因为中途预测而偏向某类答案；当长 rollout 成为主要
成本后，可以先生成统一 prefix，再比较同组轨迹是否已经明显分化。若前若干步的编辑差异仍很低，继续生成往往只是在
复制同一探索路径；受约束的 rollout controller 可以终止这部分低边际信息轨迹。Controller 只拥有取消 proposal，
group builder 必须冻结最终 membership 并记录 prefix、终止原因与 sampling identity，optimizer 只能消费满足当前
objective 合同的完整组，不能把缺失 suffix 当成零 reward。

这种 selective rollout 以更少生成 token 换取 early-divergence predictor 的 selection bias：答案可能在后半程才分叉，
表面相似的 prefix 也可能隐藏不同 latent path。验收要同时比较 token saving、mixed-outcome rate、最终质量、被取消轨迹的
反事实完成结果和不同长度切片；阈值失配或任务具有 late branching 时回退完整 rollout。现有证据只支持论文使用的
prefix 长度、编辑差异指标与任务分布，不证明任意 reasoning workload 都能安全提前停止。
<!-- source-family:SF-2026-ARXIV-2605-05802 -->

#### Exploration Signal 只能控制采样，不能充当 Outcome Truth

仅用 prefix 相似度取消低分化轨迹，在早期表示变化可预测后续分叉时很有效；更一般的 Agent rollout 还可能需要先改变思考路径，下一 turn 才决定重采或取消。两层 controller 因而可以让 token 层只提出 bounded thinking intervention，让 turn 层只提出 resample/cancel；group builder 保存触发分数、阈值、policy/environment revision 与最终 membership，optimizer 不把缺失 suffix 或重采样副本当作独立证据。<!-- semantic-body-binding:SF-2026-ARXIV-2605-02178 -->

这种控制减少空转，却以额外 token、selection bias、estimator drift 与 on-policy staleness 为代价。Uncertainty 不等于错误，低变化也可能表示已经收敛，late reward 还可能让提前终止系统性丢失难例；校准不足时应回退完整 rollout 或静态采样。作者实验只覆盖 WebShop、ALFWorld、Search QA 与披露配置，不支持把触发分数当成跨任务 verifier。

在构造 group 前按 confidence 筛选 prompt，还多出一层人口责任：对冻结 behavior/selector 的二值 mask $w(x)$，用真实保留率 $\beta=E[w]$ 归一的 $w/\beta$ 更新，优化的是筛选后人口，而不是原 prompt 分布。若 surrogate 统一有界，二者目标差可受 $2L_{\max}(1-\beta)$ 限制，但该界不保证实际 SGD 回到原目标最优，clipping/KL 也不自动提供所需界。[VI-CuRL 的条件分析](https://arxiv.org/html/2602.12579v1#S4)还出现 $1/\beta$ 放大的条件方差与 mask/均值项；只有相应 gradient envelope 和 numerator 缩减足够，才可讨论降方差，低 entropy 本身不满足这些条件或认证 reward truth。实际 minibatch quantile、ties 与估计保留率不等于固定 population mask；应记录它们与 behavior 版本，并以相同 prompt/rollout 预算分别测 bias 和 variance。confidence 由整组回答计算时，被拒生成、统计和退火仍有成本；筛选漂移、难例遗漏或费用不合算时，保留随机/静态选择、完整人口采样与独立 verifier，不把筛选器当成 outcome authority。<!-- source-family:SF-2026-ARXIV-2602-12579 -->

### Group-relative Gradient 不是独立样本均值

把同一 prompt 的 `G` 条 response 当成普通 minibatch，容易误以为增加 `G` 只是增加独立样本数。实际上每条
response 的 advantage 都使用同组统计量，样本经由共同 baseline 相互耦合；改变或删除一条 response，会同时改变
其他 response 的更新权重。因而这里的统计对象更接近对一组样本定义的对称核，而不是 `G` 个独立 gradient 的简单平均。

只看未经标准化的分子，记组均值为 `m`，去掉第 i 条的均值为 `m_{−i}=(Gm−r_i)/(G−1)`。代回便得 `r_i−m_{−i}=G(r_i−m)/(G−1)`。例如三条奖励是 `[1,0,0]`，第一条用整组均值得到 `2/3`，去掉自身后得到 1。若删掉的是末尾那条零分，第一条明明没变，按整组中心化的系数却从 `2/3` 降到了 `1/2`。因此遇到超时样本时，要分清只是屏蔽它自己的损失，还是把它从比较基准中一起移除。

这个视角仍须指定 estimator，而不能直接授予章首全部 clipped objective 相同的理论身份。[受限分析](https://arxiv.org/html/2603.01162v1)使用当前 policy 下条件 i.i.d. 的完整回答、leave-one-out reward baseline 和未裁剪 score-function gradient；含自身的 group mean 要经 `G/(G-1)` 重标度才对应此中心化对象。Reward 标准差归一、旧 rollout 的 importance-sampling reuse、clipping 与 KL penalty 均不在该推导内；相关采样或这些实现分支需要另验，不因都叫 GRPO 就继承无偏性或 oracle 最优。

U-statistic 视角把这层依赖显式化：先定义组内相对比较产生的 gradient kernel，再用 Hoeffding decomposition 区分
一阶有效信号与高阶组内交互。它解释了为什么 group size 会通过有限样本 variance decomposition 改变 MSE，同时影响
有效 prompt 数和 rollout 成本，也提醒实现不能用独立样本公式直接估计不确定性。收益是能够在明确的
bounded-reward、smoothness 等假设下分析 MSE
与有限样本行为；代价是统计估计和 batch 设计更复杂，而且理论假设并不自动覆盖 non-stationary judge、相关采样或
distributed rollout 的版本漂移。

回到上述 leave-one-out 估计器，在奖励有界等条件下，固定每次更新的采样数 `N=B*G`，增加同题回答数会减少高阶组内残差，却也减少独立 prompt 数并放大 prompt 异质性项；一阶条件内方差项在该预算下不随 `G` 单独下降。因此 budget 选择必须并列估计 prompt 间与同题内变化。它付出额外统计与探测成本；平滑性、PL 等进一步条件下的最优 group size 只是所分析上界的取舍，不是实际 clipped LLM 训练的通用最优值。条件或估计失效时，保留原实现，在匹配总 rollout 与质量目标下做有限 `B/G` 对照。

这不是要求所有 GRPO 系统都采用新的 estimator。组很小、reward 简单且只做工程回归时，现有 group-normalized
实现仍是合理 baseline；需要比较 group size、报告 gradient variance 或据此分配 rollout budget 时，才必须把组内依赖
纳入 measurement contract。现有证据证明论文设定中的统计结构与实验趋势，不证明某个固定 `G` 对所有模型和任务最优。

<!-- source-family:SF-2026-ARXIV-2603-01162 -->

还要分清给谁加常数。先给全组奖励加同一常数，再按原组减均值，优势完全不变，后续裁剪也看不到这次平移。若直接拿未居中的奖励乘加权 score，则截断 ratio、加 mask 或正则化后，加权 score 的期望可能不再为零，此时奖励平移就可能改变更新。把 reward 与 weighted score 的 covariance 另定义为目标，可以恢复平移不变性，却不是无偏恢复原 policy gradient。[必要的中心化分析](https://arxiv.org/html/2610.22263v1)进一步区分：同 prompt 独立完整回答的 sequence estimator 中，共同 score 常量会被 group reward mean 相消；token surrogate 的均值却随 prefix 改变，累积后不再是 rollout 间的共同常量，须按所声明目标另行居中。已知 population mean、样本均值与含自身 baseline 也不能互换。词表求和和均值估计增加成本，相关采样、group std、PPO 符号相关 clip 不因这条恒等式自动获得无偏或收敛保证；条件不满足时保留 fresh 完整采样及经验证的原配方。<!-- source-family:SF-2026-ARXIV-2610-22263 -->

如果交付目标是有限生成集合的效用，而不只是单条回答的期望 reward，还可以先独立生成 N 条完整回答，再从中构造多个大小为 n 的子集，对每个子集联合评价质量与解法差异，最后将该子集相对其它子集的分数累积到其成员。这与一条回答内部各候选的 Shapley 分账不同：这里改变的是多个完整 rollout 共同定义的训练目标，重叠子集也不是新增独立轨迹。集合构造、成员、reward 与组合采样必须进入 group identity；普通 response-wise correctness 和固定预算 pass@k 应继续分验，策略簇差异不能认证正确解法的语义覆盖。

[Poly-EPO 的受限对照](https://arxiv.org/html/2604.17654v1)支持这条 set-level credit 分支，但其组合补偿理论依赖固定、对称且只由该子集决定的 reward，不能直接移给读取全候选池后再确定的聚类分数；只抽一个子集时，按子集均值居中还会使信号为零。有限步概率变化、clipping 与共享参数也不由理想 estimator 自动保证。额外 rollout、执行/聚类 judge、组合评分和训练均计费；当集合目标并非产品需要、代理不可靠或额外费用不合算时，保留普通 per-response reward 与独立完整 group，不把更高多样性分数直接当单次质量改善。<!-- source-family:SF-2026-ARXIV-2604-17654 -->

当效用给的是整组结果而不是单条回答，给一条回答分配信用时可以先问：拿掉它，组效用会变吗？[去一组效用分支](https://arxiv.org/html/2503.19595v1#S3.SS1)用同题完整回答的组效用减去删去当前回答后重算的效用。对二值 pass@k，只有唯一成功的回答被删掉时差值非零；对多数票则要重做投票，而不是给每条正确回答加同一个分。若同题回答条件独立采样，删后基线不依赖被删回答，在未裁剪的 score-function 估计中不会改变原组目标的期望梯度；再扣除含自身的组平均优势则改变估计目标，不能当成同一个无偏步骤，也不能把结论搬给 clipped PPO。重算聚合和判分都增加成本，少数非零信号也可能提高方差；若任务不具备可信组效用或额外采样不合算，保单条反馈及独立的组级评估。<!-- source-family:SF-2025-ARXIV-2503-19595 -->

组的构造也可以复用局部实现，而不为每份完整候选重付一次完整语言生成：先冻结任务分解、函数签名与docstring条件，为每个模块各采少量实现，再按共同接口拼成完整程序交同一checker。[受限组合训练分支](https://arxiv.org/html/2607.02390v1#S2)把生成预算与组合执行预算分开；n个模块各k实现能列出k^n个组合，却只有这些共享组件及分解产生的随机性，不是同数独立LLM rollout或天然无干扰。组合reward回到组件时，须保留每次使用的其他组件、checker/测试、分解与两份policy版本，LOO或log-mean聚合的理想性质不能直接传给clip、异步或共享参数更新。所有分解/实现生成、CPU编译与组合验证、失败/format筛选、actor更新和独立完整任务回归均计费，GPUtoken节省可能把瓶颈转到执行器；更多组合也不保证单次质量或模块规模稳定。接口不相容、checker覆盖或净质量预算失配时，保较粗分解、较小组合池与独立完整生成/真实执行验收，不由k^n、低token数或代理通过率批准独立样本量、正确性与全训练净速。
<!-- source-family:SF-2026-ARXIV-2607-02390 -->

若先执行完整程序，再训练其中的模块，执行身份要与更新组身份分开：[mmGRPO v1](https://arxiv.org/html/2508.04660v1#S3)保留完整 rollout 及每次真实调用的输入与输出，再按同一程序输入、模块及模块在各自轨迹中的相对调用序号成组；同模块同序号不等于输入条件相同。因分支未进入或轨迹提前失败而未发生的调用，保留缺席。附录 A.3 说明作者实验用 `fill`，未交代完整填充细则；填充条目不记为实际调用，随后为达到目标组大小、增加奖励多样性而选取或重复的既有样本也不是新执行。真实调用数、组大小与奖励多样性应分开记录；回传程序终值不是模块级因果标签。各路线的完整执行和训练费用并未匹配，调用身份、组覆盖或净收益不成立时仍保留程序级验收与已验证的 prompt-only 路径。<!-- source-family:SF-2025-ARXIV-2508-04660 -->

这层组依赖也限制 rollout 纠偏：即使给每条稀疏policy生成的response乘精确的dense/sparse整response likelihood ratio，它仍使用其他稀疏成员的reward形成advantage，通常不能恢复dense独立group下的期望更新。它不否定重新设计group-level correction，而是提醒自身概率权重不修整组比较人口。一条[受限替代分支](https://arxiv.org/html/2610.13202v1#S3)只让sparse attention提出draft，再用同一冻结snapshot的dense历史KV/full-layer verification和精确accept/residual sampling生成最终responses；保持独立随机、sampling/stopping规则及完整group identity，才把稀疏预算留在cost而非objective里。full attention复用近似历史KV不满足条件，shared weights也不自动签发exactness。denseKV保存、proposal分布、验证重算、offload/restoration和权重同步仍需计费；小batch/短context可连满accept都不划算，局部collapse反证也不宣告所有稀疏训练无效。条件或净成本不成立时，保留dense AR、已有完整group与经验证的纠偏目标。<!-- source-family:SF-2026-ARXIV-2610-13202 -->

归一化与退火联用时，还要检查它是否隐式改变了多项 objective 的相对权重。一个[Gaussian logit-noise 的受限对照](https://arxiv.org/html/2610.02486v1)在固定 logits、零和子空间的独立 Gaussian draws、floored bounded/Lipschitz score 下，分别核对未归一的含自身 baseline、无 std 的 leave-one-out 与 pathwise gradient；LOO 的无偏性不传给依赖同一组样本的 std 分母。小噪声下若局部 reward spread 随 `sigma` 近似缩小，再除该 spread 会放大 score-function 项相对固定 CE 的尺度；这里约 `1/sigma` 是局部解释，不是任意 reward 或 token-level GRPO 的定律。<!-- source-family:SF-2026-ARXIV-2610-02486 -->

应在相同 checkpoint、batch 与 noise 下用 matched gradient probe 比较方向、尺度与方差，再对照去归一/LOO/pathwise 分支及 held-out 质量。作者 probe 支持该配方的相对 CE 权重随退火增加；每步都触发 global clipping 时，影响是更新方向，不可称步长同比增大。探测与对照增加训练成本，且更低 estimator variance 不自动意味着更好泛化；若该诊断不适用或无质量退步证据，保留既有 normalized objective，不把小编码器的 typed-decision 结果外推为所有 LLM RL 配方失效。

训练目标也可以直接绑定部署时从k个候选中取最大reward的用途，而不只优化单次期望；从同一on-policy、iid且n不少于k的样本组枚举k子集，可用U-statistic估计max@k目标梯度。[受限max@k分支](https://arxiv.org/html/2510.23393v1#S3)的无偏条件不传给实际off-policy一阶importance近似或clipping，也不保证同时改善max@1和所有k。连续测试通过比例的max与全部tests通过是不同目标，部署还须确实拥有相应selector/oracle，不能用不可得的答案择优。应共同冻结policy、组大小、k、reward及选择规则，所有rollout、测试/排序、训练和独立质量回归全计费。样本依赖、selector支持或单次质量失配时，保普通单次outcome目标、较小k与实际可用验证，不由更高oracle best-of-N签发部署成功或无偏更新。
<!-- source-family:SF-2025-ARXIV-2510-23393 -->

同一best-of-k用途还须先声明候选怎样共同抽取：独立multi-start即使各自分布不同，仍可保原独立子集梯度；从一个Plackett–Luce无放回draw得到k个不同候选，则已经换成不同的set-max目标，不能直接复用iid权重。[受限rank-conditioned分支](https://arxiv.org/html/2607.11146v1#S4)用更大的top-n pool与第n+1个priority阈值，对size-k子集作Horvitz–Thompson校正；资格依赖独立priority clocks/真实采样law，不是只知道每项边际入选率。固定有限full-support、归一可微policy与固定reward下，理想value无偏；求gradient还须detach已实现阈值，保显式概率项与sampler-score，不能只反传value。按reward排序的DP可将子集求和精确折成一维积分，但有限节点quadrature仍近似，clip/自归一或丢节点又引入偏差；无偏也不保有限方差，pool至少目标两倍的二阶矩条件不等任意近满抽样都稳定。应共同冻结iid/WOR目标、k/n、采样器/threshold、reward、梯度与数值模式；更多SBS候选、reward/logprob、DP/积分和全部backprop均付费，局部CPU算子更快不签LLM训练净速。支持、尾权重、实际selector或预算不合时，保独立原目标、较小k/更充分pool与真实验证，不由同名Max@k或一个oracle读数批准无偏实装、普遍低variance和部署成功。

<!-- source-family:SF-2026-ARXIV-2607-11146 -->

部署要从k个候选中择优，不等于每次训练更新都必须新采k条。对固定reference、独立候选和正KL系数的二值目标，[KAPPO的受限最优策略推导](https://arxiv.org/html/2611.03146v1)可先由reference成功率求出最优成功率p*，再以a(x)=k(1−p*)^(k−1)缩放单次reward，或等价调整该prompt的KL系数，得到同一个理想最优policy；这把在线组估计的一部分压力转给训练前校准，而不是让两个目标的梯度轨迹相同。固定bank仍需生成、验证和保存，有限样本误差会在后续更新中反复使用；reference零支持不能由这项变换补成新能力，共享参数与有限训练也不继承自由policy的全局最优。连续reward需要另一份依赖最优CDF的变换，实验使用的win-rate代理和有ties的经验CDF不能直接称为原始max@k精确实现。组归一还可能抵消同prompt的二值缩放，无KL的GRPO扩展须另验，不能只换reward就沿用等价证明。应分别记录训练目标k、在线候选数、reference/bank与边界处理，联合验pass@1和固定总预算下的覆盖；全部校准、候选制备、训练与实际selector均计费。校准、支持或单次质量不合时，保留原单次目标、直接多候选估计与独立verifier，不由较少在线rollout或较高oracle pass@k批准新推理能力和净成本最优。

<!-- source-family:SF-2026-ARXIV-2611-03146 -->


当 rollout 很贵、group 很小时，系统可以把当前小样本统计与一个跨任务 value prior 做 shrinkage，再按“多采一次
能减少多少估计误差”决定继续或停止。它位于无 critic 的 group mean 与完整 learned value function 之间：

```text
fresh group measurement + versioned generalist prior
-> bias / variance trade-off
-> marginal-value stopping decision
-> more rollouts or policy update
```

收益是用 bounded bias 换较低方差和自适应 compute；风险是 policy、domain、reward 或 prompt 漂移后 prior
过期。Support buffer、prior checkpoint、policy version 与 reward definition 必须共同标识 freshness，并在
失配时增加采样或回退到标准 group mean。V0.5 的数学与作者 math-RL 实验支持这一折中在其 contract 中成立，
不证明极小 group、non-stationary judge 或多域 rollout 都会收敛。Rollout 便宜或 prior 不可信时，标准 GRPO
可避免这份额外的 prior 失配，但其有限组 baseline 与 std 归一的偏差仍须另验；dense state value 可可靠学习时，同步 critic 仍是有效分支。

跨 prompt 的 prior 也可以来自训练流本身，而不是额外的 value model 或停止控制器。一个[在线统计分支](https://arxiv.org/html/2602.05165v1)在初始化时建立两份全局累计状态：全部 response reward 与每个 group 的 mean；每批先并入当前样本，再按全局 reward variance 除以 group size 与 group-mean variance 的相对大小，决定 local group mean 向历史 global mean 收缩的权重，最后仍在当前 batch 内对 advantage 做 center/scale。这里的统计人口与更新顺序属于 objective identity：不是每个 prompt 的 variance、每个 topic 的独立 bank，也没有 learned critic 或 adaptive stopping；当前 batch 同时参与 prior 与 advantage，存在 self-coupling，raw group-mean variance 也包含采样噪声，不能直接当作潜在任务难度的纯方差。全错 group 在 raw baseline 层可能保留跨 prompt 的相对信号，但不保证最终 normalized advantage 总为负或梯度必非零。工程上应把 policy、reward definition、累计人口、更新顺序与统计状态版本一起保存，并测量长期累计在任务漂移后的陈旧性；这些是部署 guard，而不是作者已验证的任意漂移收敛保证。Gaussian MSE 与独立性分析只在其假设下成立，topic clustering 又增加标签和准备 rollout，有限实验也并非所有 group size 或任务都优于原基线。历史支持集不相容时，保留 local group mean 分支，不能由省掉 critic 推出免费或普遍稳定。

也可以不保存历史 prior，只在当前 batch 内借用其他 prompt 的统计（至少两题、每题至少两条独立 response；不足时回原已验基线）：对一条 response，先以同题其余 responses 构造 leave-one-out baseline，再与排除整个该 prompt 的 batch baseline 混合；混合系数也只由其他 prompt 估计。这个双层排除使当前 response 的 reward 不参与自身 baseline 或系数，在论文声明的条件独立、当前 policy 未裁剪 score-function 对象下保留相应的独立性；它不同于把当前 batch 先并入历史累计状态，也不是 learned critic 或继续采样的停止规则。[受限 shrinkage 分支](https://arxiv.org/html/2511.03710v1#S3)改变的是低 rollout 预算下的 baseline producer，而非 reward 真值或 token-level credit。

组均值的 MSE 只是忽略 score-function squared norm 后的 variance proxy，population 系数分析不能直接认证随机 plug-in 系数对 clipped、normalized 或旧 policy reuse 的普适最优性。参考系数在常数 reward batch 可出现零分母，工程实现须明确数值保护及回退至可信的同题 LOO/原基线，不能照录成完整训练 recipe；这项保护是工程要求，不是作者已验证的分支。跨题统计、完整 rollout、训练与独立质量回归仍计费，有限 GSM8k 小模型/多 seed 结果不授等墙钟、显著普适胜出或免费收益。题间条件不相容、系数退化或净质量不合时，保留原同题统计与显式 critic，不能由更低 baseline MSE批准真实信用更可靠。
<!-- source-family:SF-2025-ARXIV-2511-03710 -->

Baseline的方差目标还可以显式计入score norm squared：用同题其余outputs的加权reward和权重构成LOO比值，并另用实际SNR启发式调步长。[OBLRPO的受限分支](https://arxiv.org/html/2511.23310v1)只有给定query、其它outputs独立、baseline停梯度且正分母时才保条件无偏，有限比值不等oracle最小方差；实际SNR用raw reward·score，与减baseline后的梯度不同，同批估步长又相关，不能继承固定oracle保证。

固定总采样数，多做几道题和每题多答几次也不等价。先取 `N` 道独立同分布的题，每题 `G` 个回答，给定题目 `q`、固定基线后，各回答的梯度贡献 `g` 条件独立同分布。批均值的协方差是 `Cov_q(E[g|q])/N + E_q[Cov(g|q)]/(NG)`：多答只能稀释第二项。取等概率的 q=±1、a~Bernoulli(sigmoid(theta))、theta=0、reward=qa与baseline=q/2，score=a-0.5，则每条g=q/4，若只有一道题，增加 G 仍有方差 1/16；这反驳了直接除以总回答数的算法。

换回共享其他回答的留一基线，连第二项也要计入同题贡献之间的交叉协方差。固定一道题，独立抛两次公平硬币，令奖励就是各自的 0 或 1，仍用上面的 score。第一个贡献为 `(a₁−a₂)(a₁−0.5)`，第二个交换下标。两者总相等：同答均为 0，异答均为 0.5，平均值的方差是 1/16，不是独立贡献才有的 1/32。因此不能拿简例替原文推出最优预算或收敛保证。

应保存query/组人口、score权重/LOO分母、SNR与步长时钟、reference和原质量，零分母/两次eta未闭不补执行recipe。四H200及全部rollout、逐样本score梯度/存储、估计调参与独立质量回归均费，未单拆baseline-v-LR且部分任务退，不能从小梯度签稳定因果。条件、数值或净质量失配时，保普通LOO/固定步长、显式critic和原优化器，不由有界reward或启发式名称批准全局最优与免费稳定。
<!-- source-family:SF-2025-ARXIV-2511-23310 -->

历史支持也可以限定在同一 prompt 的重复访问，而不是跨题共享 prior 或重放旧 trajectory：一条二值 outcome 分支为每题保存成功与失败两项统计，先折扣历史，再并入当前 policy 新采样的结果，以收缩后的成功概率及其 Bernoulli 尺度参与当前 advantage。它改变的是 baseline/scale 的证据人口，不是保存旧 response 后直接训练，也不自行决定哪些题获准 rollout。Prompt、reward、policy 漂移、访问次序、折扣系数与两项状态须共同标识；正的初始统计只使有限精确算术下的尺度非零，不认证有效梯度或永久远离退化，历史失配仍可能使偏差抵消方差收益。[受限原证](https://arxiv.org/html/2603.18444v1)的数学对照同时放宽 clipping、选择折扣与最佳 checkpoint，生成长度也变化，不能把全部提升或等更新次数归为统计器独立收益与等成本。每题状态、同步/恢复、调参与完整 token 费用应一并比较；漂移、重复访问不足或质量/总预算失配时，保留当前同题 mean/std 与数值保护、无历史分支及普通 rollout，不授无条件更低 MSE、无损或全训练稳定。<!-- source-family:SF-2026-ARXIV-2603-18444 -->

历史折扣本身还可受policy变化控制，而不只固定衰减或按时间选邻居：一条[单流分支](https://arxiv.org/html/2509.13232v1#S4)用policy-KL调节逐题成功/失败计数的遗忘，先以更新前的value居中当前reward，再把新结果并入状态；后续全batch归一化、PPO clipping和难度采样是另外的变换，不能继承原始独立baseline的无偏恒等式。KL只是漂移代理，不认证历史仍有效；新题初始化、计数/版本恢复、KL估计和全部rollout都计费。受限对照同时改变独立prompt数量，最快完成选择又只在模拟中测量，不授普遍方差优势或实测异步加速。漂移测量、冷启动或总质量失配时，保留固定折扣、当前同题统计与普通采样，不把有限计数当作题目真实难度或可靠value oracle。
<!-- source-family:SF-2025-ARXIV-2509-13232 -->

同题历史也可以按距离当前更新的时间做局部平滑，而不只维护二值成功/失败计数。为每个prompt保存历史迭代索引与reward，以时间kernel提出哪些旧结果更接近当前policy的value，再与当前组中除被评分样本外的reward共同构成baseline；本批更新后才并入history。它重用的是reward统计，不是把旧response当作当前on-policy轨迹，也不同于跨prompt共享一个全局均值。Kernel、带宽、归一化、prompt重访和policy/reward版本共同定义估计人口；时间接近只是假设value变化较小的代理，并不证明旧结果仍无偏。<!-- source-family:SF-2026-ARXIV-2604-28005 -->

[有限核平滑对照](https://arxiv.org/html/2604.28005v1#S5)还连续复用同一prompt minibatch以增加近邻历史，实际采用的归一化也不同于简化理论；调度改变与统计器收益须分开验收。原算法在首次无历史且group size为1时写出的leave-one-out分母为零，不能照录成完整单流recipe；工程实现必须先明确冷启动分支并单独验证。历史存储、同步、调参与rollout仍计费，有限MC近似value、局部参数gradient诊断和部分单run数学结果不认证全训练无偏或稳定。漂移、重访稀疏、冷启动或费用不合要求时，回退当前组统计、已验证的独立baseline或显式critic；历史平滑不取得答案真值或停止控制权。

若只生成一次回答，仍可用本批采样前已固定的历史reward均值居中，再由这条轨迹自身的未来分配token权重。冻结生成时snapshot，对同一位置分别计算causal与hindsight条件下的全词表分布，以归一化JSD乘上原signed reward差；未来只用于训练，排除被评分token，多轮情形还排除会直接透露当前动作的紧邻观察。当前batch须在credit形成后才并入history。这里复用的是同一已完成轨迹与生成snapshot，不是额外teacher答案或新rollout，JSD只表明预测分布受未来影响，不证明动作的因果贡献。

历史baseline的无偏score identity只属于未加这些轨迹依赖权重的更新；detach权重不消除其统计依赖，eligibility、长度归一与clipping之后是另一份surrogate。[HP-RLVR当前精确v2](https://arxiv.org/html/2610.20497v2)的有界advantage也不保证非零梯度或optimizer稳定。双视图重放、全词表JSD与临时O(CV)计算均付费；有限Qwen/Ascend单训练seed中，固定prompt/step省时不等同等trajectory或等质量，部分数学配置更慢，代码/交互质量也可低于GRPO。未来不可合法构造、behavior replay失配或质量/费用不合算时，保留原group比较、可信baseline与普通outcome更新，不把单rollout写成免费且无偏的GRPO替代。<!-- source-family:SF-2026-ARXIV-2610-20497 -->

组采样还暴露了另一类浪费：不是所有 prompt 都同样容易产生有区分度的 group。均匀重采最简单，也最少引入
selection bias；但当少数 prompt 曾经产生高方差或 mixed-outcome group 时，把下一轮预算继续均匀分给已经稳定
全对或全错的 prompt，会降低有效 gradient density。一个受限分支可以记录近期的 prompt-level signal，只重放
高信号 prompt，并且**始终用当前 policy 重新 rollout**：

```text
uniform prompt sampling
→ versioned prompt-level outcome statistics
→ select recent high-signal prompts
→ current-policy rollout produces a new group
→ ordinary GRPO scoring and update
```

这里复用的是 prompt admission evidence，不是旧 trajectory、旧 log-prob 或旧 advantage。Prompt replay owner
需要绑定 policy/reward revision、统计窗口、选择阈值与采样概率；旧 response 只能解释“为什么再采一次”，不能
直接进入 on-policy update。它用较高的 sample efficiency 换取 curriculum bias：困难或偶然高方差的任务可能被
持续放大，尚未产生正信号的任务反而被饿死；policy 演进后旧 signal 也会迅速过期。因此应保留 exploration
quota、重要性监控和均匀采样回退。任务信号近似均匀、统计不稳定或分布覆盖比短期吞吐更重要时，标准 prompt
sampling 仍更合理；现有证据只支持 early training-time / sample-efficiency 改善：作者曲线随后更早 plateau，
最终接近 baseline，cooldown ablation 又受 spurious reward 干扰且没有多 seed 显著性验证。它不证明最终质量提升、
稳定超过 baseline，或任何 GRPO workload 都应重放高信号 prompt。
<!-- source-family:SF-2026-ARXIV-2603-21177 -->

即使每道入选题的 group size 固定，训练预算仍可在轮次之间调节，而不只在本轮挑题。一个有限 horizon 分支保存 prompt 的近期二值 outcome 统计、累计暴露、支持斜率和共享预算价格：以所选凹暴露效用产生本轮虚拟配额，再按剩余总预算裁剪执行；双变量反馈消费虚拟配额，不把被全局预算截掉的量误当题目没有价值。它只控制 admission、重访和支出节奏，当前 policy 仍重新生成完整组，verifier 与 optimizer 保持原责。[受限调度对照](https://arxiv.org/html/2610.09679v1)支持这种跨轮控制，但 reward variance 只是可区分度 proxy，不是学习增益；固定 rate 或 same-path 的 surrogate 界不授权不同采样产生的 policy 路径同样最优。部分任务仍退步，预测有上偏，统计/调度/rollout与更新均付费，固定 response 预算也不等同 token、更新次数或完整训练成本。覆盖、proxy或费用失配时保留均匀/静态支出与既有 prompt replay，按真实质量和全链费用验收，不由有效组比例给最终能力签字。<!-- source-family:SF-2026-ARXIV-2610-09679 -->

失败轨迹还可改变新 rollout 的条件，而不只决定原 prompt 值不值得重采。一个 error-branch 分支将刚发生的失败与诊断反馈放入 corrective context，再由当前 policy 产生新的 group，继续用 tool/outcome verifier 作 GRPO；新错误优先的 LIFO buffer 保存的是重采条件，不把旧 response、log-prob 或 advantage 冒充当前样本。训练期 error simulator 若读取 ground-truth tool call，其反馈属于 privileged supervision，不能假定部署时同样有 oracle。反馈、policy revision、buffer 条件和 verifier 需共同标识，额外诊断与 rollout 均付费；偏置选取失败状态、反馈错误和条件分布变化，也不会因 LIFO 较新就获得严格 on-policy 或无偏保证。反馈不可核、成本过高或部署观测与训练特权失配时，回退普通 outcome group、可靠环境反馈与均匀探索。[有限多轮工具实验](https://arxiv.org/html/2601.15625v1)支持该训练分工，不签发通用 recovery、安全或等 compute 优势。<!-- source-family:SF-2026-ARXIV-2601-15625 -->

还可以保留已观察失败模型的中间轨迹，而不只重采当前policy刚犯的错误：从经judge筛过的旧trajectory截取prefix，连同干净起点各自产生新的continuations，组内比较只在相同context内进行，强制给出的prefix仅作条件、不计其自身的输出loss。这样训练的是从部分失败状态恢复，不是让旧失败response获得当前behavior概率；[PEARL的受限实验](https://arxiv.org/html/2611.05358v1)支持这一组合分支，但窄trigger对照还改变了其它错误续写的reward处理，非只改变起点的单因素实验；pool只覆盖一个organism暴露的失败，judge与截断边界也限制支持。

立即压低失败率、后续再训练后是否重现，以及原能力是否保留，应分成三轴验收。针对窄trigger的充分SFT在部分大规模reactivation下反而更耐久，普通capability训练也不总重新触发广泛行为；不能从一次低分推机制被擦除或任意未来训练安全。更多prefix还需足够组样本，匹配prompt/更新不等匹配rollout、token和费用，有限sample-matched结果也不认证全预算最优。旧池/标签、所有续写与训练、judge和后续能力/耐久回归都付费；覆盖、奖励或能力不合时，保targeted SFT、原on-policy组与隔离的部署安全门，不用平均抑制指标签持续安全。<!-- source-family:SF-2026-ARXIV-2611-05358 -->

Prompt 重采改变的是组从哪里来，另一条分支改变同题组内的 policy 条件：先用 expert 成功与探索失败轨迹预训练 quality-token 接口，再从固定 `P_sample(mode)` 为各 rollout 采样模式，以同一 outcome/tool-action verifier 判分并作组内归一。Quality token 只控制生成分布，不是真实成功标签；current/old ratio 也须条件化于同一 mode，而不是把不同模式的概率相除。部署使用 high-quality mode，与训练中的混合采样不是同一分布，更不保证每条轨迹成功。它增加轨迹准备、模式监督与采样身份维护；[受限工具调用对照](https://arxiv.org/html/2602.03025v1)中，未预训练该接口的混模式分支有反退，期望 reward variance 的条件性增加不保证每个 group 非零或原人口无偏，也不证明 entropy 是唯一原因。接口失配、verifier 漂移或准备成本过高时，应回退普通 GRPO 与明确的 prompt exploration。<!-- source-family:SF-2026-ARXIV-2602-03025 -->

条件也可由 policy 自己先选择，而不是由外部固定模式分布指定。例如先生成 thinking-language tag，再生成该语言轨迹，就把语言选择纳入行为与概率身份；探索期按当前 batch 中已出现语言的频次加 bonus，利用期则让某语言子组只要出现一个正确回答，其余同语言回答也取得子组成功 bonus。后者奖励的是选择条件的机会，不等于每条回答正确，必须与逐回答 verifier reward 分开，未采到的语言也不会凭频次奖励自动获得支持。[有限数学对照](https://arxiv.org/html/2602.21887v1)支持先探索再利用的局部分支，但 cold-start 会损害原准确率，普通利用 reward 在部分切片反而优于特殊子组 bonus；语言遵守后的条件准确率与把不遵守计错的完整分母不同。Teacher 生成、语言识别、LoRA、额外轨迹与验证都付费，同步数不等完整同算力；tag 失配、稀有语言支持不足或任务回归时，保留固定 English、外部明确模式与普通逐回答 outcome 更新，不把多语 entropy 或子组成功签成真值、无偏梯度或通用探索优势。<!-- source-family:SF-2026-ARXIV-2602-21887 -->

### 动量的有效增益要和采样噪声一起判断

组采样决定本轮梯度来自哪些回答，optimizer动量则决定过去梯度如何继续影响当前参数，两者不是同一份variance控制。固定动量系数在比较较小学习率的配对运行时，可能让它相对无动量的期望增益比采样波动消退得更快，以致有限实验看不见优势。一个有限响应softmax bandit分析在binary reward、full-support reference、exact Fisher/KL方向与bias-corrected EMA等条件下，把安全更新范围写成学习率与动量的联合约束；在此范围内联合选取学习率eta与动量系数beta（不同于本章KL系数）、让eta/(1-beta)不退化，是条件设计分支，不是孤立地把beta调高。

这套gain-noise解释不等于对神经网络GRPO、AdamW、clipping或任意reward的单调改进证明。[有限RLVR实验](https://arxiv.org/html/2610.20413v1)只支持所测Qwen数学配置的局部观察，hardware、precision与wall-time未披露；理论自然梯度方向不能替代实际optimizer更新。更大动量也延长梯度记忆，过冲、staleness与有限采样失配仍要检查。联合搜索学习率/动量、额外rollout与验证均付费；安全范围或净质量收益不明时，保留成熟固定系数、较小动量与受控对照，不由一条条件bandit定理直接替换训练recipe。<!-- source-family:SF-2026-ARXIV-2610-20413 -->

### Filter Predicate 不能被 Shaped Reward 伪造出对比度

设两条回答都算错库存，原始奖励均为 0。再按长度扣 0.1、0.3，中心化后短回答就得到 +0.1，长回答得到 −0.1。拿这个差去教模型在失败时少写一些，可以是明确的目标；但若筛选器原本要找“至少有一条成功、也有一条失败”的组，用扣分后的方差筛选就会错收这一组。应分别保存任务结果、用于更新的塑形奖励和决定组是否入选的条件，才能辨认训练信号来自正确性还是长度。<!-- source-family:SF-2026-ARXIV-2609-13866 -->

这条分离增加 outcome 记录和双重指标维护成本，也受任务判定器质量限制。无法获得可信 task outcome 时，应关闭 dynamic group filter 或回退固定采样/离线检查；作者 GSM8K/MATH、Qwen2.5 与短 LoRA 训练不支持通用阈值。

### Exploration 必须与 Verified Progress 对齐

把 entropy 当成统一奖励会鼓励无方向随机性，但 entropy 本身也不能证明 reasoning 正在变正确。一条实验性分支先用
组内 outcome advantage 保留正确性的正负方向，再让高 entropy token 获得更大的 outcome-advantage 幅度；随后以
`log pi_current - log pi_ref` 构造 **implicit progress proxy**，按 outcome 符号决定方向，并依据一条 trajectory 的累计
entropy 比例而不是绝对 token 位置划分 logical-progress buckets。在桶内标准化 proxy 后，它才作为小尺度的 token-level
修正项与 outcome advantage 合并：

```text
verified outcome direction
+ entropy-gated outcome magnitude
+ bucket-normalized policy/reference divergence proxy
-> token credit proposal
```

这里 verifier 只拥有终局 outcome；policy/reference divergence 只是自监督 proxy，不是 verified per-step correctness。
当组内 reward 方差非零时，proxy direction 使用 outcome advantage 的符号；方差为零时，论文改用
`sign(reward - reward_threshold)`，二值奖励阈值为 `0.5`，因此 outcome advantage 虽为零，progress 项仍可能产生更新。
这个退化分支不是逐步正确性保证：它把阈值、frozen reference、bucket statistics 与缩放系数都引入 objective identity，
而论文的理论分析主要依赖非零 reward 方差和由 old policy 固定的桶统计。若 proxy 与 outcome 冲突、零方差分支未被
独立验证或统计不足，本书的工程建议是回退普通 outcome-only GRPO；不能把 entropy 或 policy confidence 当成过程真值。
EP-GRPO 的证据仅覆盖作者的数学 reasoning 设置，不证明这一组合适用于所有 Agent RL。

<!-- source-family:SF-EP-GRPO-ENTROPY-PROGRESS-ALIGNED-GROUP-RELATIVE-POLICY-OPTIMIZATION-WITH -->

Binary reward 的相邻问题不是怎样重新解释 token entropy，而是怎样让 rollout 停留在可比较的 pass-rate 区域。固定
题目分布和 fresh group 在中等难度时最清楚；一组 `N=8` 全错或全对时没有可用边界，controller 直接过滤；`3–5/8`
按普通组训练。只有 `1–2/8` 的困难题保存成功 trajectory，`6–7/8` 的简单题保存失败 trajectory，再按每个难度桶的
prefix ratio 截取旧 response，把旧 assistant prefix 的 loss mask 设为零，由 **current policy** 从该点生成新
continuation。新结果的 pass-rate 通过 EMA 反馈调节 prefix 长度，使采样向中间区域移动。

这不是恢复一份完整 sandbox snapshot。Agent 场景需要把保存 response 重新送入原 action parser 与 environment executor，
重建 code、history 和 tool outputs；到截断点以后才由当前 policy 接管并获得 advantage。它因此依赖可重放、近似确定的
工具环境，以及保存 trajectory、环境版本、prefix boundary、mask 和 current-policy identity。环境不可复算、外部动作
不可逆或 replay drift 无法量化时，继续使用 fresh group、curriculum sampling 或静态题目分布更可靠。论文中的二值奖励
结果只支持所测 Qwen3 模型和实现；它没有证明目标 pass rate、prefix controller 或加速数字能跨任务外推。

<!-- source-family:SF-ROLLOUT-PASS-RATE-CONTROL-STEERING-BINARY-REWARD-RL-TOWARD-ITS-MOST-INFO -->

训练继续推进后，diversity 收缩还可能来自题目被当前策略逐渐“吃完”，而不是采样温度本身过低：几乎全对的组不再提供区分方向，几乎全错的组也没有可比较的成功边界。继续在两端样本上重复 rollout 会把计算集中到已经饱和或尚不可学的区域。因而 admission controller 可以用滚动成功率、zero-success 比例和 boundary contribution 把预算移向仍有混合结果的题目，同时保留少量探针监测能力边界是否移动。

这不是永久删除困难题。有限 rollout 会把“尚未观察到成功”误判成不可学，动态过滤也会改变训练分布并隐藏能力退化；必须记录估计窗口、采样预算和重新准入条件。固定题目分布在规模小、比较实验要求严格或成功率估计不稳定时仍更可靠。相关作者实验支持 problem saturation 与过训练可以解释其 RLVR diversity collapse，不证明所有 collapse 都应由 curriculum gate 解决。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-15455 -->

#### Policy-level Explorer 只拥有 Proposal，不拥有 Update Truth

提高 temperature 或注入 token-level noise 是扩大 rollout diversity 的直接旧路径；当 step-wise noise 破坏长链一致性时，
可以让较小 policy 提供结构不同但内部连贯的 trajectory proposal，再由较大 target policy 与同一 verifier 评分、归一化并
提交 update。变化不在于“小模型教大模型正确答案”，而在于 rollout 的 proposal identity 从单一 policy 扩展为混合来源：
每条 trajectory 必须绑定 proposer checkpoint、target/reference policy、sampling budget 与 annealing phase，target trainer
仍拥有最终 gradient，verifier 仍拥有 outcome gate。

小模型降低 proposal compute 并可能增加 policy-level diversity，却引入 support mismatch、off-policy bias、弱 proposer
质量上限和 schedule 状态；纯小模型 rollout 还可能让 target 长期停留在过时 support。因而应限制混合比例、监控
importance/compatibility，并逐步回到 target-owned rollout；若一致性或收益不成立，回退普通 target sampling。`arXiv:2605.30789v1`
的 §3、§4 只支持作者披露模型、任务和 progressive transition 下的 S2L-PO 结果；Limitations 不证明小模型天然适合作为
所有 GRPO workload 的 explorer，也不改变 on-policy 与独立 verifier 要求。

<!-- source-family:SF-2026-ARXIV-2605-30789 -->

外部 teacher 与当前 policy 的轨迹进入同一 group 时，也可以刻意使用不同 reward：只给经 verifier 的 teacher 基础正确性分，而给在线正确轨迹另加相对 teacher 的距离和末端熵代理，再按相似度以少量 teacher 替换对应在线成员。[OGER 的有限混合对照](https://arxiv.org/html/2604.18530v1)支持控制替换比例，更多 teacher 未必更好；但这已改变 group 人口与目标，BGE 距离不是新正确解法，末 token 熵也不认证推理质量。在线奖励超过 teacher 时，同组正确 teacher 仍可得负 advantage，不能把混入 teacher 等同持续模仿正监督；普通旧 policy 分母和额外 shaping 不自动给离线样本精确 off-policy 校正。教师生成/过滤、embedding、全熵与 verification、替换及训练预算全计费，主比较更多 teacher data/GPUh不能作为同预算因果；支持、代理或净收益不足时，保留普通 target-owned group、独立 SFT/蒸馏和已验校正，不由更多离线轨迹自签探索充分。<!-- source-family:SF-2026-ARXIV-2604-18530 -->

一组全错时，也可先改变补充轨迹的生成律，而不直接塞入一份student几乎不支持的专家答案：共享当前prefix与词表，让teacher额外读privileged指导，取student Top-K与teacher Top-k交集，再按student在交集内的相对概率重归一化。逐步扩大teacher k，直到保留student质量Z达到门槛，无可行交集则回原student；固定prefix的reverse KL因此为`-log Z`，teacher负责support选择而不再soft重权。只有额外轨迹真正过外部verifier，才替换原全失败组中的一条并重建advantage，不保证构造必成功，也不让distribution budget替正确性签字。<!-- source-family:SF-2026-ARXIV-2610-36849 -->

[PICO的受限混合训练](https://arxiv.org/html/2610.36849v1#S3)在保留support、固定prefix上有精确token ratio，但不校正prefix人口、被截掉的support或clipping偏差；成功筛选与组重建也使它不是原on-policy目标的无偏估计。逐token小KL沿轨迹累积，不能授整轨迹近似或普遍可学性。Teacher不必更大，但expert答案、先八次失败再joint、逐token双模型与verifier均计费；所报四H20每步28.3→43.6min不是墙钟净省，8B pass@16也只平RLRT。支持、verifier或净质量失配时，保原student rollout、独立SFT/蒸馏与明确behavior身份，不由更少全零组批准正确性和无偏稳定。

### Verifiable Reward 不等于每个样本都可学习

RLVR 把答案是否通过 verifier 变成稳定 reward，在任务分布与当前 policy 有足够交集时简单有效；某些样本即使 reward 可计算，也可能没有与其余数据一致、可泛化的 policy-gradient direction。训练 admission 因而应把“可验证”与“当前可学习”分开，通过跨样本 gradient/representation evidence 识别孤立方向。

过滤能减少无效更新，却可能删掉真正新颖但稀有的能力，并增加 gradient probe 成本。低相似不等于永远不可学习；curriculum、数据重写或模型阶段变化后应重新评估。数据量小、probe 不稳定时，保留样本并降低权重或转人工分析，比永久删除更稳健。

<!-- source-family:SF-2026-ARXIV-2605-16787 -->

不愿额外对每条 rollout 反传时，还可在已生成 group 内用 forward 表征提出筛选：按同题 reward 高低构造 hidden-state 方向，训练一份轻量 projector，再与本 batch 的加权共识方向比较，把偏离尾部的成员换成同题稳定成员的副本。它保留名义 K，却改变成员权重、独立信息量和 group mean/std；不同于只丢样本或把 advantage 置零，也不是从 hidden cosine 直接读出了真实 policy gradient。全组 reward 无严格排序时关闭该路，replacement 支持不足也必须有明确退路，不能照抄带零分母的分布式子。

[GeoAlign 的受限对照](https://arxiv.org/html/2606.26917v1)支持这条 latent-direction curation 分支，不证明被当前 reward 训练出的共识就是真值；少数正确路线或多数共同误差可能被误判。1.7B/4B、数学与偏好评价的局部改善、注入噪声实验和前100步三 seed 不授最终训练普遍降方差，forward-only 也只指不额外反传 policy，projector 仍需训练。表征保留、成对比较/投影、KDE/复制、全部生成与独立质量回归均计费；共识、少数解支持或净质量失配时，保原完整 group、较温和重权和独立 verifier，不由 nominal K 不变批准原 on-policy 无偏或奖励可靠性。<!-- source-family:SF-2026-ARXIV-2606-26917 -->

按轮从自造任务产生候选模型时，sample admission 后还需验收**实际发生的更新**：任务可验证、看似可学，不保证 successor 相对原模型获益。可以先冻结候选并选择 recipient；若再吸收当前或归档 experience，则冻结吸收后的 final proposal，用与筛选和训练分离的新 probe 成对决定继承或保留原模型。[这条受限分支](https://arxiv.org/html/2610.22029v1)把经验保留与参数继承分开，repair/preservation 按当前 recipient 的失败与成功重新分组，不直接继承 donor 参数，也不复用选出 winner 的同一噪声作确认。它增加分支、teacher、验证和完整状态恢复费用；零阈值仍会错收坏更新，正 margin 风险界另依赖条件无偏与分布假设。预算或 probe 资格不足时，固定数据、单路径训练与独立阶段验收仍更稳妥，任务通过不能自签模型进步。<!-- source-family:SF-2026-ARXIV-2610-22029 -->


#### Entropy Flow 必须在严格 On-policy 边界内治理

在已经生成完整 group 后，也可调整实际进入 update 的人口。局部 entropy proxy 将 advantage 与 surprisal 的协方差作为选择依据：先提出删除最不利贡献，再恢复原 advantage 非正的样本，最后对保留人口重新中心化。它保留了 surrogate 形式，却改变样本和权重，并非原 GRPO 的无偏等价；恢复与 re-centering 又会改变协方差，不能把初始删除条件当成最终神经网络更新的 entropy 硬保证。<!-- source-family:SF-2026-ARXIV-2610-11854 -->

[受限 rollout-dropout v1](https://arxiv.org/html/2610.11854v1)的理论用 sequence probability，实际规则用 length-normalized log-probability，两者不应静默合并。原 G=8 仍全部生成，平均 update 人口变少不等生成预算减少；re-centering 消融的重要性也不证明任意任务都改善探索或正确率。小 group、QA 回退、固定采样 seed 与未披露完整硬件成本限制了外推。普通全 group 更新仍是基线；人口筛选与下面的 token-flow 控制是可独立选择的分支，各自验收更新语义、预算与收益，而不是必须先删 rollout 再调 token。

已生成人口的选择还可以面向更新成本，而不只面向entropy。不同回答长度不同，均匀消费每条rollout易于保持解释，却未必在一次policy update的费用下提供相同有效信号。一条成本感知分支用advantage幅度作梯度norm代理、以prompt加response长度作更新成本代理，按“梯度代理除以成本平方根”提出抽样概率，再用对应importance权重消费所选response。这个cost–second-moment取舍来自受限有限和优化分析；移入非凸GRPO后是待验策略，不自动继承原理论的全训练最优时间。<!-- source-family:SF-2026-ARXIV-2604-28020 -->

抽样分布、实际抽样均值与重权必须共同定义，不能只在未抽样的原和式里添加倒概率便声称无偏；对完整loss梯度非零的项还需正支持，advantage为零不保证KL项也为零。混入uniform概率是一种保支持分支，却会减弱优先消费短高信号样本的程度。[受限GRPO对照](https://arxiv.org/html/2604.28020v1#S6)在全部rollout生成后才重采，报告的policy-update token节省不含已支付的生成与验证，也不证明等质量端到端省时；未平滑分支在zero-variance filtering下退化，部分任务准确率仍下降。代理计算、重复消费、importance方差与全链费用都须验收，支持或净收益失配时保留完整组、均匀消费与原更新路径。

固定 entropy bonus 把所有 token 的探索压力统一增加，在早期策略和任务同质时简单；RLVR 训练后期的 entropy collapse 可能来自 entropy-increasing 与 entropy-decreasing token update flow 失衡。控制器可以观测两类 flow，在当前 policy 的样本上调节更新权重；它拥有优化 proposal，而 verifier reward 与 policy update 语义不能被离线样本静默改写。

定向调节能保留部分探索，却新增 token 分类噪声、额外统计和策略振荡；过强的 entropy-increasing 更新也会牺牲可验证正确率。样本少、估计不稳或严格复现更重要时，固定正则与早停仍是回退。`arXiv:2605.11491v1` 的 §3–§6 与文末 Limitations 只支持作者 RLVR 设置，不证明该 flow 分解适用于 off-policy pipeline 或所有奖励结构。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11491 -->

熵正则还可以约束一份选中分布相对初始状态的偏离，而不持续奖励所有位置变得更随机。先在每个位置只取累计概率足够大的词表候选并重新归一，再按同一回答的熵分位保留高熵位置，汇聚这些位置的均值，以训练起点的同口径均值为固定锚点施加平方惩罚；高于锚点时向下拉，低于时才向上推。[有限数学训练对照](https://arxiv.org/html/2509.25133v1#S3)支持把候选词、位置和正则方向分开选择，却不证明这些位置就是正确推理节点。均值锚点允许局部偏差相抵，模型、语料、温度及筛选规则改变后也不能沿用原锚点权限。完整logits、排序/分位、rollout与调参仍付费，选择性辅助梯度不取消前向；原实验反复用测试集选checkpoint，且有单项退步，不能由均值提升批准未触碰测试的泛化或普遍稳定。筛选退化、质量或全费不合时，保留统一正则、原GRPO/早停与独立留出评价，不让固定熵水平替代外部正确性。

<!-- source-family:SF-2025-ARXIV-2509-25133 -->

控制entropy还可以在采样完成后改变训练读取的分布，而不改部署时的采样logits：先由原policy生成完整group，按同条response的高熵token子集汇聚一个代理，只在正advantage且落到阈值外时，把update用logits乘或除一个尺度，再计算所采token的logprob。[ERA的受限LLM分支](https://arxiv.org/html/2510.08549v1#S4.SS3)改变的是训练surrogate，不是原采样policy已取得逐state的硬熵下界；一次使用fresh rollout也不使两份概率变成同一policy。应分别保存原behavior概率、update变换、response mask/熵分位、阈值/训练阶段与advantage处理；更新侧top-logit截尾还会改变support，不能混同高熵token位置筛选。理论若要求补偿advantage、冻结目标或持续正优势质量，而实现省去这些项，就不能继承等价KL与全程不坍缩保证。熵较高也非解法更真或原support外的新能力，有限任务仍有反退。全部rollout、全词表统计/排序、logprob重算、训练/选阈及独立质量与探索回归均费，首step重评分增量不等完整训练净开销。代理、support或原质量不合时，保原logprob更新、普通正则/早停与可信outcome，不由activation名称、训练曲线或fresh采样批准架构硬约束、普遍on-policy等价和免费稳定。

<!-- source-family:SF-2025-ARXIV-2510-08549 -->

统一的 entropy bonus 还可以按同一条回答的显式阶段分配，而不只在训练轮次之间改变强度：先用固定 tags 划分输出，在每个有效阶段内求 token 分布熵的均值，再以早期为正、后期为负的系数加入最大化目标。这样早段保留探索、后段收紧分布，改变的是阶段的优化压力；按阶段求均值后再加权，不等于对整条回答的 token 统一加权，输出边界、空段处理和聚合规则必须与目标版本一起保存。Tags 只是预定的可见格式，不是模型内部认知阶段的测量；低熵也不签发答案正确性。

[受限阶段正则对照](https://arxiv.org/html/2606.13176v1#S3)在固定 Qwen3-8B 文本分类任务中比较了统一正、统一负和反向日程，支持把阶段分配作为独立可验的分支，不支持“越确定越正确”或人类认知因果。五次推理重复不替代独立训练 seed，带标签结构、平衡 reward 与调参也不能全归于熵日程。全词表熵计算、结构解析、rollout、调参与完整任务回归均付费；阶段不稳定、格式缺失或质量费用回归时，保留统一正则、原 GRPO 与独立 outcome 验收，不让末段确定性替代外部证据。
<!-- source-family:SF-2026-ARXIV-2606-13176 -->

### 复用更新与效率奖励仍需分别验收

<!-- body-source:SF-2026-ARXIV-2606-22570 -->
复用一批回答，奖励没变，哪些位置还能更新却会变。订单题中比值升到 1.5 的正优势位置已被固定上界挡住；若同类位置的比值特别分散，它们就可能比别处更早失去梯度。于是即使总梯度范数相近，留下的位置不同，方向也可能不同。要判断低概率 token 是否值得多保留，先按行为概率和优势正负分别数一数，随着更新次数增加，哪些位置真的进入了裁剪平台。

[ACPO 的做法](https://arxiv.org/html/2606.22570v1#S4)是在更新小批内按已采 token 的行为概率等宽分箱，用各箱内新旧概率比的标准差放宽该箱的裁剪窗口。按正文五箱、半宽 `0.2 + 3 × 箱内标准差` 举例，标准差 0.12 得到半宽 0.56，刚才的 1.5 又能参与正向更新；同样也放进了更多偏离旧策略的位置。分箱依据是旧概率，放宽多少取决于本批比值，低概率本身没有优先权。

原文在表格问答 HiTab 上用 Qwen2.5-3B 和 7B，在算术拼题 Countdown 上用 3B-Instruct，在 ORZ 数学训练上用 7B。每批 rollout 更新 2 次与 16 次时，ORZ 的训练批和小批大小也一起改变；表 2 中 ACPO 的数学均分高于所比非对称裁剪基线，AIME24 两档却都低于它。梯度子空间夹角是诊断，理想化渐近分析不推出普遍单调规律，逐 token 裁剪的重要性比率结论也不能直接搬到无裁剪或整序列目标。要计入生成、分箱、额外更新及独立质量回归；若少样本箱的估计不稳或放宽后质量下降，先比较固定窗口与更频繁的重新采样。

<!-- body-source:SF-2026-ARXIV-2606-22716 -->
如果要少生成 token，改变的是裁剪之前的奖励。设两条格式相同的回答全错，按下文所引 §4.2 的 `−βℓ`（β 为正，ℓ 为长度），长度罚把奖励变为 −0.1 和 −0.2。均值 −0.15，标准差 0.05，忽略稳定项就得到 +1 和 −1：短错答现在有了正向激励。缩小罚的系数也会同步缩小分子和标准差。对这两条不同分的样本，优势绝对值是 `σ/(σ + delta)`，不会随长度趋同而发散；[原文 §4.2 与附录 A](https://arxiv.org/html/2606.22716v1#S4.SS2)的发散解释不能由本章公式推出。真正需要检验的是反复奖励短错答后，策略是否过早结束推理。这个方向不能套到同文 §3 式 (2) 与表 1 的线性例：错答项 `−β(1−ℓ/L)` 随长度增加而升高，反倒偏向较长的错答。

[Acoer](https://arxiv.org/html/2606.22716v1#S5)先判对错，只给正确回答长度相关的效率分。这样舍弃了错答间的长度差异，却没有删除错答：格式项仍在，混合组中错答仍可因低于均值而受罚。全对时也可能越压越短，所以它用正确推理长度的移动平均跟踪预算、设下限，再按滑窗准确率调节效率权重：能守住容差就慢增，跌到阈值就较快减弱。判分器若漏认长解，预算和反馈两处都会跟着偏。还要检查可执行范围：式 (6) 采用 `log(1+5(1−ℓ/B))/log 6`，长度达到预算 B 的 1.2 倍时，对数的输入就不再为正。预算设下限不等于长度有上界；这里采用的是反馈思路，不能据此推定实现怎样处理越界。

这项对照在 Qwen3-1.7B 上用 NuminaMath-TIR、LoRA 和每题 16 条回答训练；评测用贪心生成，提取框内答案交给 math_verify。表 3 的 MATH-500 平均总输出从底座的 5,553 降到 2,134 个 token，准确率从 88.8% 到 88.4%，表 4 最难档则从 78.4% 到 74.6%。只奖正确率的对照还取了不同步数的检查点。单一规模、有限种子与数学判分规则下，不能由省 token 保证准确率或训练稳定性。要分难度查正确率、截断、判分失败与总生成成本；若难题丢解，先减弱或关闭效率项，与同预算的纯正确率训练复比。

## 从 GRPO 到 DAPO：后续演化不是单线版本升级

评估后训练收益还须确认策略**以哪一种推理模式**完成任务。混合 Think/NoThink 模型若在标称 NoThink 的输出中借用了原有 Think 行为，答案分数提高不等于无需推理也获得同等新能力。可固定任务、生成预算与模式接口，用内部表示干预和反向对照检查增益对既有思考方向的依赖；这增加干预假设与模型访问成本，也不能由一条方向捕尽所有泄漏。只需比较最终产品质量时，原始准确率仍有用；要宣称某个短路径训练方法更高效，则必须把模式遵守、长度/算力和增益来源分开。[三模型受控研究](https://arxiv.org/html/2609.28682v1)限于数学任务与所测后训练方法，不能推断所有 GRPO 分支都发生同类泄漏。
<!-- source-family:SF-2026-ARXIV-2609-28682 -->

把 reasoning RL 的演化写成 `PPO -> GRPO -> DAPO -> 下一个缩写`，会掩盖每一步真正替换的系统对象。PPO
用 learned critic/GAE 降低 policy-gradient variance，并用 old-policy ratio 与 clipping 限制更新；RLOO、GRPO
等 critic-free 分支则改用同 prompt 的多次采样构造经验 baseline。它们节省 value state，却把代价转移到
grouped rollout、reward comparison 与样本统计。到这里，问题已从“有没有 critic”分裂为至少四个控制轴：

```text
advantage baseline：learned value / leave-one-out / group mean-std
sample admission：固定 prompt batch / 按 mixed-outcome group 动态补样
loss reduction：response-equal / token-equal / fixed-budget normalization
update constraint：token ratio / clipped weight / sequence ratio
```

因此，后续工作不是在同一个旋钮上不断变优，而是在不同失败模式下选择新的 bias、variance、exploration 与
compute 组合。

### DAPO 把朴素 GRPO 的运行失败拆成四处修补

朴素理解是：GRPO 已经有 group-relative advantage 与 PPO-style clipping，只要扩大 rollout 就能持续提升。
但长 reasoning 训练会同时遇到 entropy collapse、仅用二元结果奖励时全对或全错组的相对优势项没有更新信号、长短 response 在 loss 中的
权重失衡，以及截断样本被错误惩罚造成的 reward noise。DAPO 保留 group-normalized advantage 与 token-level
importance ratio，却把这些失效点分别落到四个机制上：

- `Clip-Higher` 分开上下裁剪边界。对正优势位置，上界从 1.2 提到 1.3 时，概率比 1.25 仍能推动策略更新，原先在这里已进入平台。它给低概率位置留出探索余量，也放松了其他正优势位置的约束，并不按原概率筛选。
- `Dynamic Sampling` 持续补采并过滤全对、全错的零优势 group，使每批保留 mixed-outcome prompts；它提高
  有效梯度密度，改变实际保留的题目分布；但保留率不能直接当作更新权重。
- `Token-Level Policy Gradient Loss` 跨 batch 内所有有效 tokens 归一化，而不是先对每条 response 求均值；
  它避免长 response 的每个 token 被系统性降权，也会让长序列在总更新中占据更大权重。
- `Overlong Reward Shaping` 区分内容错误与因 generation budget 截断，采用过滤或软惩罚降低边界噪声；它
  稳定了长度边界附近的信号，也把长度先验显式写进 reward specification。

这四项合起来是一套 large-scale long-CoT RL recipe，不是“证明 GRPO 已被全面替代”的单一新定理。它没有
修复 verifier correctness、base policy coverage 或 deployment Evaluation；长度 shaping 与 token reduction
也会改变实际优化的数据分布和目标权重。补采样的影响要与这两项分开核算。

例如，固定同一策略与题目人口，二元奖励下全对、全错的组在组均值中心化估计器中本来就给零更新。那么某题若只有一半的组非零，留到更新端的条件梯度平均反而是原无条件梯度的两倍。两项相乘，不能从“中等难度的题留得更多”推出它获得更大的相对梯度权重。[保留率与条件更新的分解](https://arxiv.org/html/2612.14065v1)证明在独立重新抽题、只过滤零组并聚合同一组估计器时，期望更新只差所有题共享的缩放；这一缩放随策略而变，也可能改变更新相对 KL 的权重。这既不消除底层估计器的偏差，也不覆盖按有效 token 重归一、重用旧策略轨迹或额外筛组。比较两种 recipe 时，先分别记录生成预算、零组率、保留组的条件更新，再看实际分母和任务回归。<!-- source-family:SF-2026-ARXIV-2612-14065 -->

动态补采还可以先给下一轮安排一个有界生成计划，而不等本轮不断追加：用上一轮全对或全错组所占比例 `u` 提议 `1/(1-u)` 的扩张系数，经EMA平滑后预分配rollout，再选择有正负差分的组。一条[受限多模态训练分支](https://arxiv.org/html/2507.01006v1#S5.SS3)另结合离线与在线难度分层调整prompt比例；前者决定生成多少，后者决定生成哪些，均不是改变GRPO的advantage定义。历史比例会随policy、verifier和domain mixture失效，EMA也不保证下一轮有效batch；`u=1`、分层映射和平衡选择缺少闭合保护时，不能照录为完整recipe。生成、保留groups、有效tokens与optimizer exposure应分别结算，不能由更易并行的计划推出相同总预算下更优。该研究同时改变多项训练配置，未独立识别EMA收益；全部预评估、失败/丢弃rollout、判分与调参都有费用。比例陈旧、稀有题被排除或独立质量回归时，保留固定有界预算、原mixed-group补采和随机覆盖，不让更平滑的采样曲线替最终能力验收。
<!-- source-family:SF-2025-ARXIV-2507-01006 -->

已有正负差分的prompt还可以按本轮rollout的长度再选一次：先完成原零方差筛组，在剩余人口内计算每题的group平均response长度，重估当前batch分位，保留短端及较长但去掉最极端尾的区间，再继续补采至actor batch。[LSPO首版的受限分支](https://arxiv.org/html/2510.01459v1#S4)改变的是哪些完整prompt组进入更新，不是只取短回答、修改reward或在生成前省掉rollout；短端也不认证正确。须保存原policy/verifier、完整groups、分位人口与最终保留索引，tie、固定长度、有效组稀少或小batch会使名义保留率和筛选意义失效。两Qwen模型的固定24h对照有局部收益，也有任务反退，其他长度区间/固定值阈值可更差，不能把“中间长度无价值”推广成规律；强长度依赖loss仍可能改变取舍。所有被丢生成、补采/判分、分位统计和训练回归均付费，未来预测长度提前过滤不是已实现能力；支持、质量或同预算收益不足时，保留acc-only mixed-group补采、随机coverage与原loss，不用更短的训练人口签发无偏更新或净提速。

<!-- source-family:SF-2025-ARXIV-2510-01459 -->

Mixed-outcome还可以通过组内重采样构造，而不只是丢弃全对或全错的prompt。一条[受限小模型分支](https://arxiv.org/html/2504.21233v1#S3.SS4)先按预采样的组内长度接近性筛prompt，对困难题过采样，再保留正reward回答并等量抽取负reward回答，同时退火采样temperature。它把prompt支持、组内正负比例与采样law一起改变；若在保留组内重新计算mean/std，它们描述的是保留人口，不是原始独立rollout人口上的中性归一，也不同于只在loss聚合时平衡正负贡献。原始rollout、保留索引、长度分布、verifier与temperature轨迹须分开记录；未保留回答、长生成、前阶段蒸馏及调参仍计费。有限数学任务中的联合recipe与局部DAPO退步不隔离每项操作因果，不授无偏更新、全局稳定或其它模型的普遍收益；稀有成功难取得、筛选失真或净质量/费用不合适时，保留原mixed-group补采、独立完整rollout与已验reduction，而不靠重平衡后的曲线自签训练成功。
<!-- source-family:SF-2025-ARXIV-2504-21233 -->

组内重采样也可以保留终答 reward 的原定义，却让正负样本使用不同的入选规则。[良性数学任务中的 RoC 对照](https://arxiv.org/html/2508.20722v1#S2.SS2.SSS3)先多采同一题，在成功样本中优先保留过程质量较好的轨迹，在失败样本中均匀抽取，避免同一过程代理进一步压缩观察到的失败类型。与上一种改正负配比的方案相比，这里重点是**同一类结果内部要不要再筛**。过程信号决定哪些轨迹进入计算，不是新的 reward；组均值和方差描述的是入选人口，不能当作原采样人口的无偏估计。全对或全错的组也不会凭筛选产生新的正负差分。应分别记录原始生成、入选正负及筛选理由；同样的更新组大小不能抵消额外生成和验证。若过程代理误筛可用解法，或同总预算的留出结果并未改善，继续使用原抽样及可信的终答验收。

<!-- source-family:SF-2025-ARXIV-2508-20722 -->

多域同时生成时，配置的请求比例不等于优化器实际消费比例：慢 verifier、长回答与零优势筛组都会改变到达和保留人口。可在 warm-up 后用每域 completed rollouts 相对 target weight 的偏差，经过有界增减重新采样请求；但 completion 计数只校正到达接口，不证明过滤后的 informative groups、tokens 或梯度也按该比例贡献。应分别记录 submitted、completed、retained 与 optimizer exposure，绑定 verifier、policy 和窗口；反馈陈旧、域长期无有效组或 correction过强时，固定配比、显式配额或降低异步程度仍合理。<!-- source-family:SF-2026-ARXIV-2604-02007 -->

同一人口还可在 reward 上区别正确长回答与截断失败：仅对按本任务定义达到 verifier reward=1 的 rollout，以同题组 solve rate 提议长度惩罚强度，低成功率时放松正确长回答，失败保固定惩罚，未完成而撞上最大预算时保完整惩罚。这不改 policy loss，也不把 solve rate认证为真实难度。[Apriel-Reasoner 的有限多域对照](https://arxiv.org/html/2604.02007v1)中这种目标比固定长度惩罚更准却更长，不能授各domain独立必要、completion controller独因果或所有baseline普胜。rollout、沙箱/verifier、域反馈、validation选点和长度调参均付费，少输出 tokens不等墙钟/SLO；标签或人口失配、质量回退时，保留原 outcome reward、固定mix和已验长度buffer，不由学习曲线自行签发生产能力。

稀疏更新还应区分变化的大小与方向：同一已生成 prefix 上，比较固定 base 与 RL 后模型的 `Δlogp=logπ_RL−logπ_base`，可以标出所抽 token 被偏好还是被抑制；它不是参数梯度，也不判定该 token 正确。一条受限诊断从 base 抽样，只在该 token 的负向差额越门槛时换成 RL 策略的样本，并在近似匹配 replacement 比例下与entropy/divergence等选择比较。轨迹与后续条件会随替换改变，因此局部准确率恢复不证明这些位置是唯一因果来源，也不表示其它domain的能力已迁移。<!-- source-family:SF-2026-ARXIV-2603-22117 -->

诊断可以引出不同于调clipping的更新提案：用行为策略的 `p_old` 给原signed advantage乘 `1+α(1−p_old)`，放大低概率动作的正负信号，而不重标reward或把稀有动作一律奖励。[Direction 的必要对照](https://arxiv.org/html/2603.22117v1)支持这个限定接口；unclipped logit-gradient解释不能替完整参数梯度，top-p过滤也改变rollout人口。受测7B/8B数学任务有pass@k反退、替代weight改变clip及更长response费用，双模型概率诊断和新增校准同样付费；不授普遍能力提升或免费探索。概率/奖励身份不可靠、罕见坏动作被放大或总质量/费用回归时，保留原advantage、已验clipping与独立verifier。<!-- source-family:SF-2026-ARXIV-2603-22117 -->

若难度由外部强防御固定，不能靠把任务调简单来产生 mixed-outcome groups，继续补采还可能只重复少数成功模式。一条受限的自适应红队训练分支把两种控制拆开：只在策略熵低于 cap 时开启 entropy bonus，并让系数随当前组的二元 reward 均值降低而增大，防止探索过早收缩；同时只给成功 rollout 的原优势乘一个随成功稀缺度增大的有界权重，失败优势不变，成功较常见时权重回到1。前者决定是否继续探索，后者决定已经发现的罕见成功如何进入更新，不是插入 teacher/anchor、修改失败的 outcome，或保证全错组自动得到成功差分。作者在这一路径中不再保留完整 reference KL，不能继承原 KL 对策略漂移的控制职责。<!-- source-family:SF-2026-ARXIV-2603-13026 -->

这里的组均值只是有限采样下的成功比例，cap 与 reward threshold 也不是普遍最优常数；过强熵奖励可使文本退化为随机序列，错误成功判分又会被优势放大。[精确v1的机制与局部消融](https://arxiv.org/html/2603.13026v1)只在披露的 Qwen3-4B 攻击策略、100条 Dolly Closed QA 训练与 Meta-SecAlign-8B 等评价条件下支持两路互补，ASR@1 不与十次尝试的 ASR@10 混比，LLM judge 不成为安全真值。AgentDojo 对照主要是静态模板，不能据此推出同预算下对所有自适应攻击的支配；目标模型 query 数也不等于全部生成、训练与验证 compute。作为系统选择，若 verifier 不可信、熵统计不稳或仍需独立限制 policy drift，应保留可靠判分、原 reference KL/标准 GRPO 与回归检查，而不是把探索多样性签成无偏更新、部署防护或全任务收益保证。

补采昂贵时，难度 proposal 也可来自训练中已有的估计量，而不先为所有 prompt 生成额外 group。一个受限分支把当前行为策略 `π_old` 下 trajectory-balance 平方损失的 `log Z` 截距用于估计二元奖励均值：固定 `θ` 并对截距达到条件最优时，`p_old = β log Z* − β KL(π_old || π_θ)`；有限 `Z_φ` 拟合与省略 KL 后得到的只是有偏代理，不是精确 accuracy，平均 KL 小也不保证每个 prompt 的误差。它按估计的中等难度选 fresh prompts，并把已成功 trajectory 按估计误差优先 replay，因而须分开保存估计器、reward、来源 policy 与年龄，成功-only buffer 不代表原完整人口。[PACED-RL 的有限对照](https://arxiv.org/html/2602.12642v1)支持局部 rollout/质量取舍，不授权无偏 scheduler、语义多样性或全任务支配；预计算 embedding、估计器训练和 replay 仍需计费。估计漂移或支持失配时，保留均匀 fresh prompts、原 mixed-group 补采与独立 verifier，而非用归一化项替正确性签字。<!-- source-family:SF-2026-ARXIV-2602-12642 -->

全对组也未必代表该题在所有采样条件下都已掌握，除保留原温度继续补采外，还可把历史全对次数作为下一轮探索 proposal。一个[受限历史采样分支](https://arxiv.org/html/2511.04800v1#S4)为每题累计全对计数 `H_i`，在下一次生成前按 `min(T0+Ts*H_i,Tmax)` 有界升温，尝试采出新的正负差分，再由原 verifier 和组更新决定信用；历史计数不成为当前 reward baseline，也不认证真实难度。该计数不因一次出错自动归零，过往掌握会陈旧；此法针对有全对历史的题，不能保证全错组获救。温度改变 behavior law，不能从“shift有限”授完整更新无偏或训练稳定。受测3B/7B数学任务有分项反退，较大温度上限亦可能更差，同step不等总tokens或compute。全部生成/判分、历史状态与选参回归均计费；历史、概率身份或独立质量失配时，保留固定温度、原mixed-group补采及已验checkpoint，不以更丰富错误或恢复非零advantage证明真实能力增长。<!-- source-family:SF-2025-ARXIV-2511-04800 -->

Dynamic Sampling 的前提是补采成本可接受，并且丢弃全对/全错 group 不会抹掉稀疏但重要的失败模式。若 reward 有可信的上下界、长 GUI rollout 昂贵且 collapsed group 本身仍包含训练信号，另一个分支可只把固定 anchors 加入均值与方差统计，而不把它们伪装成新 rollout：全错组的真实样本得到同号负 advantage，全对组得到同号正 advantage，再用 variance-aware tempering 限制不同 group 的更新尺度。

这种做法保留 group，却没有创造组内排序；它以 boundary-dependent bias、超参敏感和共同错误放大换取稀疏 reward 下的非零更新。reward 边界不可信、信号稠密或补采便宜时，普通 GRPO 或 Dynamic Sampling 仍更清楚。`arXiv:2605.01208v1` 只在作者 Qwen3-VL-8B、GUI/RFT 数据与奖励合同下支持该 estimator 分支；Trap success-rate 数字不能外推到其他环境，abstention SFT 也不证明模型知道事实是否成立。

<!-- source-family:SF-2026-ARXIV-2605-01208 -->

零variance组若仍要产生组内排序，另一条分支必须真正引入新的evaluator，而不是只给原binary reward改统计。可以冻结由指定checkpoint残差流训练的T-SAE basis，用预设reasoning-token groups确定feature proxy：在verifier已有正负差分时，原binary advantage仍决定方向，feature movement只以有界权重调token幅度；仅当组内reward全同时，才切到feature score重新排序。这是[RFGO的受限反馈接口](https://arxiv.org/html/2605.28388v1#S4)，不等于救回了原verifier未观察到的正确性差异，更不由ReasonScore或feature activation认证内部推理因果。

这两种角色应绑定不同的feedback人口，并保存basis、训练checkpoint、layer、feature词表与归一规则。Hard@8只是参考策略八次未成功，不是不可解；单样本训练、数学模型与反向改写实验不产生通用难度阈值，带答案条件的改写也不是同一原题人口。Probe训练、feature前向、预采样和独立outcome验证均计费，更多代理信号还会强化格式捷径；basis漂移、proxy与终局质量失配时，关闭feature调制，保留原verifier、mixed-group补采或保守跳组，不让更丰富的表示统计替最终能力验收。<!-- source-family:SF-2026-ARXIV-2605-28388 -->

另一种稀疏监督约束是：扩大同题 rollout 搜索也找不到命中，整个全错组既不能按原组内相对奖励更新，持续补采又昂贵。若任务本来有可验证的目标输出与结构相似度，可以只在这种组里用目标派生的正 anchor 替换最低信息样本，先恢复正负边界，再从组中选最强正例和最难负例进入 actor 更新；结构分数只负责组内挑选，不冒充最终 task reward。这样搜索宽度 `G` 可以保留对稀有命中的探索，而 old/reference log-prob 与 actor 反传只处理常数个选中样本。它既不同于丢弃全错组的 Dynamic Sampling，也不同于仅用固定边界改变统计量却不制造组内排序的做法。<!-- source-family:SF-2026-ARXIV-2604-22169 -->

这项分离并非免费或无偏：目标派生 anchor 与自采样 rollout 的 producer 不同，边界样本筛选改变实际更新分布，不能把修复后的组仍称为原样 on-policy 样本。必须分别记录原 rollout、插入样本、选择规则与 behavior-policy 身份，并联验命中质量、生成搜索成本和 actor 更新成本。受限的离线单目标 next-item 推荐实验在 64 张 Ascend NPU、Qwen3-8B、`G=32` 下报告 step 时间 `371.54→77.00s`、actor 更新时间 `211.04→12.71s`；这不是通用 RL 或端到端服务加速，强 backbone 上修复还可能退步。没有可靠目标输出、结构语义或值得付费搜索的稀疏奖励时，普通 GRPO、Dynamic Sampling 或保守跳过仍是更清楚的选择。

另一条分支不丢弃全错 prompt，而根据当前 group 的结果分流训练目标：全错时使用多教师 demonstration 的 SFT，mixed-outcome 时继续 GRPO 并混入同一 on-policy group 中成功/失败回答的对比 loss，全对时跳过更新。它把“缺少可区分奖励”与“已经饱和”分开，也把监督注入与相对强化放入同一轮训练，而不是认为所有 prompt 都应加大 rollout。多教师 sampling 与有界 contrastive coefficient 是实现选择，不等于监督无偏或梯度方差必然更小。

尤其当 GRPO 与对比项共用 rollout 时，两项梯度通常相关，方差账本不能省去 covariance；教师共享错误也不会被增加教师数自动消除。[DYPO 的受限证据](https://arxiv.org/html/2604.08926v1)在两个 Qwen reasoning 配置中给出分项消融，但某任务的难度分流仍有退步，八次在线采样和教师生成都要计成本。奖励足够稠密、教师缺乏可靠答案或目标无需注入新监督时，普通 GRPO、动态补样和分阶段 SFT→RL 仍更容易控制；不能把该条件分支写成任何负载上的严格 variance 改善。<!-- source-family:SF-2026-ARXIV-2604-08926 -->

外部专家监督不必只在整组全错时替换成员或完全切换目标，也可以保留本题原on-policy group与相对更新，另按本轮成功条数决定是否附加独立teacher-forced CE。[AHPO的受限分支](https://arxiv.org/html/2510.08540v1#S3)在五次采样中成功少于两条时打开专家项，因此一个已有成功的mixed group也可能同时消费专家；下一轮结果改变后还可重新开关，不是永久退火或已经掌握的证明。应分别保存自采成员/behavior概率、成功计数及采样数、专家来源与可用人口、两项归约/系数和更新时钟，不能把专家文本伪作old-policy样本或把五次观察当真实成功概率。终值过滤只给最终答案的资格，不验证每步自然语言反思；没有可用专家、全错组方差或变长归约未闭时也不能补出完整执行配方。全部规则/solver造样、teacher润写与废样、专家CE、原rollout/判分、reference及无专家部署/旧能力回归均费，同更新数不等同tokens或总预算。专家、计数或净质量不合时，关闭附加项，保原GRPO、可信分阶段SFT或保守跳组，不由门控或benchmark得分批准防reward hacking、faithful反思和全局稳定。

<!-- source-family:SF-2025-ARXIV-2510-08540 -->

全错组还可以保持混合相对更新，而不整体切换为多教师SFT：先在同题采样的八条回答全部终答错误时，才从离线已验证的教师全文池选择少量路径，替换部分失败成员；保留其余自采失败，在增强后的组内重新计算公共reward统计。[受限多指导分支](https://arxiv.org/html/2510.02227v1#S3.SS3)用student在teacher推理条件下对gold答案的平均token logprob提出整条路径选择，概率高只是训练期可消费性代理，不等推理步骤正确、被理解或因果有效，更不授部署时gold权限。这个分支区别于在student自采轨迹上挑token作蒸馏，也区别于改变prompt后续写；八次失败仍只是有限采样观察，池中可用正确示范依赖预筛交集，不是任意题都可获救。

来源与归约需要随这份增强组保存：teacher生成、终答过滤、每teacher最短正确路径、composition可用题交集及student top-k选择共同定义实际供给，原teacher逐token概率不自动等于选后proposal，shaped/clip ratio也不认证无偏off-policy更新。off分支每sequence先归一与on分支全部tokens归一是不同权重；没有off样本时原文有回GRPO叙述，但打印tokenmean不与变长回答的equal-sequence mean恒等，不补未披露分支或zero-std执行配方。更多teacher、替换或更长示范并非单调更好，在同一SFT起点上改用AMPO的数学均值改善也伴OOD均值反退；所报主训练128GPUh高于GRPO88GPUh，还未代表全部池生成、验证、gold评分/teacher概率、调参与质量回归成本。池支持、来源概率或任务收益失配时，保留fresh on-policy、可信示范SFT或保守跳组，不能从更多指导和更高答案概率批准能力边界扩张、严格无偏或净省费。

<!-- source-family:SF-2025-ARXIV-2510-02227 -->

全错组也可以保留自采轨迹，而把过程代理和局部教师分开用：由指令地标的视觉相似、检测与遮罩提议轨迹排序及切点，从失败组挑选过程分数较高的 anchor 和相似难负例，作子组相对更新；只对 anchor 的代理前缀施加行为克隆，在切点另用模拟器最短路径的局部 action 作对比监督。存在终局成功时仍让 outcome 主导，符合代理前缀条件的失败才作有界 suffix 重采，成功后补局部监督。这不是把最高分失败重标成成功，也不是恢复实体动作；重采需要可恢复的模拟器状态与明确 action 边界。

这一[受限导航训练对照](https://arxiv.org/html/2603.09740v1)没有训练独立领域 PRM，却仍依赖感知评分与模拟器教师。未见地标、共同感知错误或阈值失配可把正确移动截为失败，first mismatch 不认证精确错误点；相同过程分数也可能没有子组相对信号，负向缩放改变信用总量而非无偏恢复。增加 group 或重采次数并不持续改善，代理分数与真实成功须分别验收。逐步感知、rollout/重采、状态恢复、局部教师、reference与辅助目标及回归均计费；过程支持、恢复接口或净收益不足时，保留可靠 outcome、原 Dynamic Sampling、经核教师或保守跳过，不用代理前缀批准真实导航安全。<!-- source-family:SF-2026-ARXIV-2603-09740 -->

也有不添加 teacher 或 anchor 的条件分支：以 old policy 对已采 response 的平均 NLL 为代理，按组均值与单条 NLL 的比值给权重，再对正确/错误分别 clamp；全对跳过，全错改为统一负 advantage，mixed 仍用原组优势。[EGPO v1](https://arxiv.org/html/2602.22751v1)默认 clamp 后不 renormalize；可选重归一会破坏原正确权重至少1、错误至多1的方向界，组均权1也不保证梯度尺度。Sampled NLL 不是完整分布 entropy 或 correctness，统一负优势也不必有非零期望梯度，最终答案 verifier 不认证每个 token。有限任务有反退、八次评价不是八个训练seed，只有 old logs 已记录时才可能低增量开销；权重、支持或质量失配时，回到跳过、动态补采或可靠外部监督，而非把自组重加权当元认知真值。<!-- source-family:SF-2026-ARXIV-2602-22751 -->

过滤零优势组解决的是有效学习信号与补采成本，不承担已掌握行为的保持责任。一个不同的分支为有限 rollout 中全对的 prompt 保留专门的 consolidation loss，对相邻更新在所采 token 上的 log-ratio 越界施加 hinge，同时另行调整 majority-correct 组的难度权重。它把“这里没有 outcome 区分信号”与“更新其他 prompt 后这里仍应稳定”分开；全对分支须显式处理，不能把零标准差继续代入普通归一公式而期望自动成立。<!-- source-family:SF-2026-ARXIV-2604-16972 -->

所采 token 的漂移惩罚不是未来正确率保证，有限组的 mastery 判断和共同 checker 错误也可能锁住错误行为。原文取消 dynamic filter 后同时改变输入分布与补采成本，不能将全部增益唯一归因 hinge 或称为全 compute 匹配；14B 的 AMC23 pass@8 与重加权消融也有反向切片。保持分支增加统计与训练工作，任务漂移时须重新验收；若全对判断不可靠、稀疏失败被遮蔽或收益不足，动态补样、普通 GRPO 与独立回归测试继续合理。<!-- source-family:SF-2026-ARXIV-2604-16972 -->

处理全零组之外，目标函数还可以改变不同prompt的成功边际权重。以成功概率P为对象的q-loss产生与P^−q相关的跨样本权重；GARL的prior-rollout/RLOO与likelihood梯度路径，和PAFT的posterior-resample训练不同，不能将这种目标变化解释为只调学习率或再补一个全零组。q、采样分布、reward与估计规则都应进入训练identity。

难样本权重增大也会放大奖励错误和有限采样偏差，P难估计时更不自动解决cold start。受限Tsallis结果的连续flow结论依赖score-norm等假设，不是Adam收敛速度保证；q=1的latent marginal目标也不等于所有teacher-forced SFT。小模型单seed、错误标签记忆与peak后collapse限制外推；奖励失准或估计不稳时，保留普通GRPO、可靠监督与独立held-out回归。 [原文必要机制与限制](https://arxiv.org/html/2604.25907v1)。
<!-- source-family:SF-2026-ARXIV-2604-25907 -->

成功边际权重的比较还须指定用哪一只时钟。binary outcome 下，同题更新可拆为正确/错误 response 的平均 score-gradient 方向差与有效系数；对极低 success 的 prompt，普通 RLOO 或 GRPO 的有效系数可能较小，上调困难 prompt 是一个可试分支。但“少做几次更新”与“少花预算才取得一次稀有成功”不相同：一个受限 population 模型以 KL-proximal policy-distribution 更新和连续时间分析前者，再按 Bernoulli 稀有命中成本的 `1/rho` 代理重标时钟。即使使用相同的积分 weight budget，两种时钟也会偏好不同权重；这个代理不是实际 rollout tokens、硬件时间或 Adam/clip 的 compute 最优保证。<!-- source-family:SF-2026-ARXIV-2602-11128 -->

[有限从零 RL 与 post-SFT 对照](https://arxiv.org/html/2602.11128v1)中，低初始 success 的任务获益，而已 SFT 的任务没有普遍增益。有限 group 的经验 success 会有噪声，全错组给非零 advantage 也不证明期望方向正确或必有非零梯度，warmup 与边界处理仍需显式定义；原文 batch/clipping 配置不一致，不照录成统一运行合同。比较时应分账成功率人口、更新次数、实际采样/训练成本和 held-out 质量，再决定是否加权；稀有命中几乎不可得、verifier 不可靠或估计不稳时，保留普通 GRPO、可靠 SFT 支持与保守探索，不让理论时钟替代真实预算验收。

### DAPO 之后，各分支继续修改不同约束

Dr. GRPO 把两处分母拆开改：只减组均值，不再让不同题的奖励离散程度反向缩放更新；累加有效 token 的损失后，也不再除以各自回答的实际长度，而可用固定生成预算归约。目的在于接近 Monte Carlo 策略梯度，但同组均值仍含自身，有限组缩放、裁剪和旧样本复用各有前提，不能由此认定整个算法无偏。先前被标准化吸收的奖励尺度差异也重新进入 batch 与优化器。

只比较长度分母，保持各位置的分子不变。订单题三条回答各允许 4 个 token，实际用了 4、2、2 个。按 DAPO 的有效 token 数，每个位置权重是 `1/8`；若按每条固定预算再组平均，每个位置是 `1/12`。下一组若用满 12 个位置，两者才相等。前者让不同批的每个有效位置随本批总长度改变权重，后者让没用完预算的批次总权重变小。**每条回答、每个有效 token 和每份预留预算**是三个不同的平均单位。

配对的两类prompt还可以用各组优势的L1大小估计学习信号，再向共同target重权；这里平衡的是优势proxy，不是实际梯度向量。response长度、token reduction、score-gradient方向及相关性仍决定各域真正贡献，不能由两组L1相同授gradient等权。binary reward下该proxy可化成组准确率的函数，加入不恒定format reward后就不能自动继承同一式；动态过滤还改变实际消费人口。<!-- source-family:SF-2026-ARXIV-2512-24271 -->

这提供paired-domain权重的可审计接口，也增加成对数据生成/验证、采样和统计成本。group mean与sum的因子口径必须固定；同G时公共因子可在权重比中消去，不等于实现已核或全部实测无效。应分别测两域实际梯度、独立outcome及原人口utility；paired support、reward定义或proxy校准不稳时，保留原DAPO/GRPO与固定权重，不把局部合成视频收益外推为一般域均衡保证。

另一条更受限的分支直接改变接纳人口与更新目标：对已有推理能力的模型，用本轮固定的 `pi_old` 生成答案，只接纳可验证正确且未超过长度阈值的 response；再删去 group mean/std 与 reference KL，以 batch 最大 response 长度归一化正向 token log-likelihood。在 current policy 尚等于 rollout policy 的单次更新点，ratio 为一、clipping 不活跃，梯度可写成该二元权重下的 token CE；这不是原始 GRPO 在任意参数、任意 reward 或反复更新旧轨迹时都等价于 SFT。下一轮仍须刷新生成 policy，长度归一因子只对当前固定 batch 的更新参数为常数，不能当成整个训练过程的固定值。<!-- source-family:SF-2026-ARXIV-2602-13407 -->

这种 filtered on-policy CE 省掉部分 reward normalization 与 reference 工作，却将探索和监督交给当前 policy、correctness verifier 及 length admission；全错时没有正样本，错误 checker 或过紧长度也会消除有效学习支持。[受限数学对照](https://arxiv.org/html/2602.13407v1)中，改变采样温度或按实际 response 长度归一出现 collapse，不能把“有 verifier”推成 KL 的安全、保留能力或 trust-region 用途全部失效。作者只在 1.5B/7B reasoning distill、五项数学评价、H100 94GB 训练与 A800/vLLM 推理下比较刷新数据和成本，更新步数减少不等于通用总算力节省。支持不足、verifier 失准或分布保持重要时，保留原 GRPO 的相对信号/约束、可靠 demonstrations 与独立回归；第29章仍拥有普通 SFT 的监督接口。

CISPO 修改的是 clipping 位置：MiniMax-M1 报告把 importance-sampling weight 本身裁剪，而不是直接裁掉越界
token 的更新信号。这样可以保留更多梯度，但它已经改变 trust-region estimator 的语义，不能只沿用 PPO/GRPO
的 clip fraction 解读稳定性。公开证据目前首先是该技术报告中的算法与实验 contract，不应外推为所有模型、
reward 和 policy lag 下的通用优越性。

GSPO 再把约束单位从 token 移到 sequence：将长度归一的 sequence likelihood ratio（token ratios 的几何均值，而非整串 joint importance ratio）作为 surrogate ratio，并在 sequence
层执行 clipping、rewarding 与 optimization。它让 trajectory-level reward 与 update unit 更一致，作者也在
其 MoE RL workload 中报告了稳定性收益；但它不再与 token-wise trust region 等价，长序列、单 token
异常和 off-policy skew 都必须在 sequence contract 下重新测量。

沿用订单题的正优势，假设一条两 token 回答的比率依次为 `1.5、2/3`。为隔离机制，三种方法暂用相同的示意区间 `[0.8, 1.2]`，不计独立正则与外层归约。普通逐 token 裁剪让第一处进入平台，第二处仍有梯度；CISPO 则把裁过的比率冻结，乘以优势和当前 logprob，因此第一处仍给 `1.2 × A` 的梯度系数。GSPO 先算 `√(1.5 × 2/3) = 1`，整条都没触发裁剪，两个位置对各自 logprob 的系数均为 `A/2`。此时看整条比率会漏掉相反的局部漂移；若两处比率均为 1.5，几何均值是 1.5，整串联合概率比却是 2.25。一个 clip fraction 不能跨这三种更新解释同一件事。

重测时，先确认裁剪比例的分母。[TRL 的一次具体合入](https://github.com/huggingface/trl/commit/03034317d0be0c259c315f5ffad71be138c17d2c)在 sequence 路径对每条回答先按有效 completion token 平均 log-ratio，裁剪日志则每条回答计一次；在多 token 的 token 路径，日志按有效 token 计数。固定裁剪标记来单看分母：两条回答分别有 1 和 4 个有效 token，若只有短回答全部被裁剪，按回答统计是 `1/2`，按 token 统计是 `1/5`。这不表示切换算法后裁剪标记会相同；只说明曲线变了也不一定是策略更不稳定。

迁移应分别记录裁剪人口、completion mask、跨 rank 聚合与 loss 的实际分母。当各 rank 的有效 token 数不同，平均各 rank 的局部比例并不等于全局按 token 加权。该版本的 Liger loss 还不接受 sequence 模式；必须确认目标计算路径确实执行，不能由配置或训练能跑推断等价，更不能从这次合入推断稳定性或吞吐收益。<!-- source-family:SF-2025-TRL-3775 -->

约束单位也可停在token与整条sequence之间：先按所声明policy下的token entropy将同一回答的tokens分组，在各组计算长度归一的likelihood ratio，再以停止梯度的组ratio调节该token的局部ratio，同时按组entropy调clipping宽度。[一条受限MoE训练分支](https://arxiv.org/pdf/2512.07710v1)因此改变ratio的聚合人口、求导路径与clip边界，不能改写为普通GSPO或独立token PPO。Entropy只是已定义policy下的不确定性，不是真实推理重要性；分组、长度归约、old/current概率与stop-gradient必须一起固定，组几何均值也不是整条trajectory的joint importance ratio。

这份粒度选择增加entropy统计与分组状态，并与零方差处理、路由重放、reward和低精度rollout共同处在一个训练pipeline里；总能力表不能孤立证明每个组件的因果收益。作者256 H100、1k输入/32k输出、batch512/n8的累加系统对照也不是该更新目标的独立稳定性证明，额外draft、评分、路由记录和全部失败rollout仍付费。分组/数值身份或独立质量失配时，保留原token/sequence固定规则与较新rollout，不从更细粒度或较高总吞吐批准无偏梯度、所有reward和任意policy lag下的稳定。

<!-- source-family:SF-2025-ARXIV-2512-07710 -->

Sequence clipping的端点还可由过去更新的score分位数提出，而不永久固定数值：冻结每轮rollout policy，在各次更新保留实际算得的长度归一ratio，只用已完成轮的buffer为下一轮定band，并将band锚定为包含1。[受限校准分支](https://arxiv.org/html/2610.25092v1#S3)控制的是score越带尾部及其对GSPO power surrogate的偏离，不是KL半径、实际signed饱和率或环境reward单调性。同一回答重复计分不增加独立样本；旧新CDF漂移、经验CDF误差和轮内policy变化仍须单列，不能由buffer很大或PPOKL很小自动消债。将tail转成objective/gradient界还需完整termination/长度、优势与score-gradient条件及端点导数约定，几何均值也未变成joint importance ratio。缓存/quantile、全部rollout、更新与调参和独立outcome回归均计费；较小alpha会放宽而非收紧band，质量/漂移或数值不合时，保留固定GSPO端点、freshrollout与独立KL/质量门，不让conformal名称批准已校准部署安全。<!-- source-family:SF-2026-ARXIV-2610-25092 -->

聚合ratio本身也可连续变化：以power mean将一条回答的正token-ratios压成ρₚ，其未裁剪梯度为ρₚ乘各token score-gradient的加权和，权重正比rₜᵖ；p=0均匀、正p偏高ratio、负p偏低ratio。这是[HölderPO的局部接口](https://arxiv.org/html/2605.12058v1#S3.SS1)，不是trajectory joint IS，sequence clipping下p=1也不等原token-clipped GRPO。Ratio变化不认证正确或关键token，固定ratios下较小二阶矩上界也不证明训练中实际variance/收敛单调；理想正交假设不能略去相关权重。衰减p是需校准的经验分支，部分任务/端点仍退步，全部rollout、schedule搜索和质量回归付费。支持、数值或净质量失配时，保留原GRPO/GSPO与固定聚合，不把动态schedule签成普遍稳定保证。<!-- source-family:SF-2026-ARXIV-2605-12058 -->

混合 GUI 与 code 行动时，ratio 内部还多了一层单位选择：代码行动通常更长，直接平均全部 token 的 log-ratio 会隐式增加它的份额。一个[step-balanced 分支](https://arxiv.org/html/2610.22234v1)先在每个 action 内平均，再在 actions 间加权平均后取指数。未裁剪标量中，每个 action 的系数总量因而不随自身 token 数增加，但各 token 的参数梯度不同，不能说梯度范数、方差或行动选择已经平衡。受控对照只支持所测 hybrid policy 的局部收益，部分 Office/Workflow 切片仍退步；GUI 未保存 buffer 与 code 写盘也不是同一 commit 域，终态奖励不能自动修复丢失修改。真实桌面 rollout、数据制备和评价全计费，长度或执行界面改变时重新验收；收益不成立时保留原 GSPO、单接口 policy 和独立环境检查。
<!-- source-family:SF-2026-ARXIV-2610-22234 -->

Sequence ratio 的长度归一化与 loss 外层的长度权重是两个控制对象，不能把二者都概括为“消除长度偏差”。一个[长度重权分支](https://arxiv.org/html/2602.05261v1)保留 GSPO 的几何均值 ratio，却把每条已采样 response 的长度乘到外层 objective；在采样长度固定、未进入 clipping 的分支中，显式外乘长度可以抵消 ratio 求导产生的 \(1/L\) 因子。它改变的是每条样本对更新的相对权重，不把几何 ratio 变成整条 sequence 的 joint importance ratio，也不证明 estimator 无偏或所有长度偏差已除；进入 clip 区域后，仍须按实际边界检查梯度。因而 rollout artifact 要同时记录 tokenizer/EOS、截断与 overlong reward、ratio normalization、outer length weighting 和 clip identity，并把训练步数与实际生成 token、长轨迹显存及 GPU 时间分别计量。这些身份 guard 是系统推导，不是论文已验证的所有异步配置。有限数学/视觉实验有任务退步与一处 delta 数字不一致，较长输出本身也不证明推理能力提升；只有质量与总 token/cost 回归支持时才启用该分支，否则保留原 GSPO 的 sequence contract。

空间编辑的局部credit还多一层样本身份，不能直接把整图优势复制到每个pixel。一条[受限区域分支](https://arxiv.org/html/2606.26872v1)先在同一instruction×semantic label的候选组内归一local reward，再与全图advantage混合；local SC仍乘共享global PQ，因此不是独立区域真值。随后在每个region内平均position log-ratio再取指数、平均区域loss，外层再以 $(area+\tau)^\beta$（受测 $\beta=.7$）加权：语义组、ratio内部位置人口与loss外面积是三个控制对象，不能互相替代。几何均值不是joint-region importance ratio，共享attention/参数也不让局部优势成为causal credit或背景保护；重叠区域按覆盖数平均，缺label/退化方差回global，不静默丢失支持。Region-only分支反退、ratio与面积指数非完整factorial，伪box/label和打印clip口径未闭时不补统一recipe。所有reward标注/模型训练、region映射、rollout驻留、混合/面积选参和独立背景/全图回归均付费，16H800约40h/run非省费证书；支持、全图质量或预算失配时，保global FlowGRPO、可信reward与独立验收，不由更多局部量批准真实语义归因。
<!-- source-family:SF-2026-ARXIV-2606-26872 -->

Token ratio 与 sequence 几何均值 ratio 也可以共存，而不是只在二者间选一个。混合分支先分别计算各自的 clipped surrogate，再以凸权重相加；它保留不同粒度的裁剪边界，不能改写成先混 ratio 再统一 clip。权重可以固定，也可由本轮生成概率的 token entropy 经 min–max 归一化后提出，并停止该权重的梯度。共享的 trajectory reward/advantage 仍只提供整轨相对信号，entropy 不是 token 因果贡献，也没有给原标量 advantage 创造新逐 token 真值。<!-- source-family:SF-2026-ARXIV-2601-05607 -->

[Qwen3 的受限数学训练对照](https://arxiv.org/html/2601.05607v1)支持将两种更新粒度作为可比较分支，但4B固定混合的平均成绩55.4高于entropy动态混合54.3，不能授动态权重普遍更优；独立clip的熵轨迹更平滑也不等最终准确率必胜统一clip。双ratio、entropy统计及其归一化口径增加训练与metadata状态；分布、长度或policy lag改变时须重新验收，而非继承任一原算法的全部稳定性保证。混合不获益或权重信号不稳时，固定权重、原GRPO/GSPO仍可回退，并分别计rollout、更新与长响应成本。

用目标值的变化解释剪裁时，必须先分清代理目标、它对当前参数的导数和迭代后模型的任务表现：两个目标绝对均值之比，不给出两种梯度的大小、方向或累计更新之比。即使剪裁只触发很少，受影响梯度和随后的采样分布也可能改变；低熵只是输出集中，不能代正确性和训练后段的稳定。[伪奖励的受限反证](https://arxiv.org/html/2512.16912v1#S4)中有短时收益，也有去掉剪裁后先升再爆梯，以及困难题未提高；不能将目标比值或低触发率写成剪裁对优化无关。应绑定旧策略、奖励正确/错误条件、采样预算、随时间的激活与梯度读数，验独立终局和早升后退。全部组采样、优化、度量和失败/回退计费；因果或长程稳定未验时保有剪裁的基线、可信终局反馈和完整训练回归，不由代理小或熵低批准无保护训练与泛化。<!-- source-family:SF-2025-ARXIV-2512-16912 -->

两尺度也可以在ratio内部组合，而不是把两个clipped surrogates相加。一个[受限接口](https://arxiv.org/html/2604.03044v1#S3.SS3.SSS1)先分别聚合同trajectory正/负token log-ratio，以聚合gate形成共享base weight，再乘每token相对其sign-channel聚合量的gated residual；因此trajectory漂移和局部偏离分别拥有阈值。它仍消费原advantage，不由ratio残差创造token语义真值；分段gate的rollback和零输出也不是实际参数的硬trust-region或单调改进保证。<!-- source-family:SF-2026-ARXIV-2604-03044 -->

双统计、分段梯度及阈值校准增加数值与恢复状态。作者低entropycheckpoint上的有限数学RLVR比较只支持这一可审更新分支，未披露完整seed与逐方法token/GPU费用，图中相关诊断不独自归因每个gate；多域recipe又加入课程与采样改变，不能合并成算法通用支配。比值、sign分区或预算失配时，应保留原GRPO/GSPO、独立clip混合与freshness门，在同质量和完整成本下重新比较。

这条演化链的工程含义不是追逐最新名称，而是让实验与 checkpoint metadata 显式记录：baseline estimator、
sample-admission rule、loss denominator、ratio granularity、clip location、length treatment、reward/verifier
version 和 rollout policy identity。只有这些对象一致，两个“GRPO-family”实验的 loss、clip fraction、有效
token 数和最终能力才可比较；算法名称本身不是资产身份，也不是兼容性证明。

## Verifiable Reward 的优势与边界

数学 final answer、代码 unit tests 和格式检查可以减少 learned Reward Model 的主观误差。这类 reward 适合大规模自动 rollout，也推动了 reasoning-oriented RL。

但 verifier 仍是 specification：

- Final answer matcher 可能忽略推理有效性。
- Tests 可能覆盖不足或被 hard-code exploit。
- 格式 reward 可能压过内容正确性。
- 多个 reward components 的 scale 会改变总排序。

Policy 会优化 verifier 可见的目标，因此必须保留 held-out tests、adversarial cases 和独立人工检查。

当终点容易验证、过程却没有可信逐步 oracle 时，还可先从参考轨迹构造重建任务，再切回原问题：遮住公式让 policy 补回，以数学实体匹配或文本回退计分；或打乱步骤，以恢复参考位置的比例计分。每次训练只选一种过程任务，随后用其 checkpoint 做 outcome-only RLVR。这利用了已有轨迹的局部结构，却没有把参考顺序或相似文本变成数学真值；存在多种合法推导时，参考一致与正确推理尤其不能互相代证。

[MR-RLVR 的首版必要证据](https://arxiv.org/html/2511.17473v1#S4)只支持受测小模型中的这条训练分支，教师清理/标注、过程 rollout 与第二阶段训练全部计费，固定推理解码预算不等总训练预算相等。部分任务的 Pass@5/8 仍反退，过程奖励也会接受投机模式；应分别保存参考/变换/匹配器、阶段切换与独立 outcome 回归。参考质量、匹配支持或净收益不足时，保留原 outcome-only、可信过程标注或显式SFT对照，不由重建分更高批准中间步骤正确、免费自监督或普遍迁移。

<!-- source-family:SF-2025-ARXIV-2511-17473 -->

即使 outcome verifier 可信、模型在 ID 已展示结构化解法，也不能由此批准 OOD 仍采用同一策略：在提供函数代码的受控字符串求逆中，非双射任务上的模型能按约束推导，遇到更长或长度改变的任务却更多改成全串枚举；按相同训练 steps 混入双射求逆，可以提高受测 OOD 的推导占比和准确率。[这项有限对照](https://arxiv.org/html/2611.03627v1#S4)把策略选择与 verifier hacking 分开观察，但不证明所有 OOD 所需基本能力已具备，也不排除全部数据配方混杂。更高双射比例产生最多推导，却不如中间比例准确，多解生成和模运算仍会执行错；因此可读 trace 的策略标签也不能代替最终正确性。证据限一个诊断性底座、三个 seed/采样数据联合变化的 runs 和合成任务，judge 的有限人审 agreement 不使二元 taxonomy 完备，MATH500 也有退步；matched steps 不等墙钟或 compute 相等。构题、全部 rollout、辅助任务训练与独立 held-out/执行核验均计费，不能把 outcome advantage 的受限解释提升为 finite-group GRPO 已获得精确 token credit。策略、执行或外推不稳时，保留原 verifier、独立 OOD 切片和局部配比 sweep，不把 ID 高分或更多推导自动当迁移能力。<!-- source-family:SF-2026-ARXIV-2611-03627 -->

测试驱动训练还可把题目难度与当前答案的验证分开：先由固定采样模型估计解题通过率，再以该值调节全tests通过后的奖励，并让程序生成额外例子检查自身。[CodeSeq的受限分支](https://arxiv.org/html/2510.14620v1#S3)增加了模型相对的难度状态与自生验证，不是取得数学通项的唯一性证明；有限数列前缀和少数执行例子允许多种规则，同一teacher生成与复核也可能共错。采样模型、次数、原/自生tests、零通过及空集合处理须分别保存，低采样成功率不等固有困难；全部teacher、反思、执行、难度估计与训练均付费。Oracle或生成例子不足时，保留可信固定tests、显式规则与独立解答检查，不让更高自验分或OOD均值批准所有输入正确与免费课程学习。

<!-- source-family:SF-2025-ARXIV-2510-14620 -->

当同一题的二元verifier已能给出可信分组，但全对或全错组没有细粒度差异时，可在每个组内另用reward model排序，并把其分数压进两个预设区间。若失败组约为[-alpha,alpha]、成功组约为[1-beta,1+beta]，选择alpha+beta<1是维持成功组严格高于失败组的充分条件；只要求两个参数各在(0,1]不够。区间只保verifier标签的优先性，不把错标或hard-to-verify样本变成真实正确性，组内RM也仍可能奖励伪相关。

[受限的分组归一化对照](https://arxiv.org/html/2510.07242v1#S3.SS2)支持这种辅助信号接口，却未解决全部更新语义：同一prompt的rewards若先乘共同正权，再按组内标准差归一，忽略数值epsilon时该权重会抵消。因此题目重权须明确施加在reward还是已归一的advantage/loss，不能仅凭“variance-aware”名称断言更新已按难度改变；这项代数检查不指认未核代码有错。额外RM/verifier调用、范围校准和独立回归均付费，较大RM或更宽区间也有反退；标签、组内排序或净收益不合时，保留原outcome-only训练、窄范围及独立verifier，不把奖励更密当防hack或推理正确保证。<!-- source-family:SF-2025-ARXIV-2510-07242 -->

真实评价昂贵时，可以让 proxy 只学习候选间的相对质量，而不预测一个可被当真值的绝对分数：先通过编译与功能测试，再把同组候选的 pairwise 胜率均值交给策略更新；重复 dropout 前向的分歧较大时，才调用真实综合工具并把结果加入 proxy 更新缓冲。[HLS-Seek 的受限代码训练](https://arxiv.org/html/2605.13536v1)支持这种“便宜排序—有条件真实反馈”的分支，但低分歧不保证没有 OOD 或 reward hacking，后到修订也将原保证措辞收窄为缓解。Proxy 数据、重复前向、功能检查、真实工具回退与在线更新都计费；作者同墙钟比较包含不同训练步数及大量真实综合时间，不能把步数比当同质量净加速，局部延迟改善也可能伴资源增加。排序失校准、漏检或部署目标失配时，增加独立真实评价并保留较慢的真实 reward 路径，不让 proxy 给自身或生成代码签发正确性与 QoR 保证。<!-- source-family:SF-2026-ARXIV-2605-13536 -->

视觉 caption 的完整与正确还需要两个不同的事实支持域：从 image 提出问题、只让 caption 回答，近似“图中信息有多少被覆盖”；从 caption 拆出 atomic claims、回到 image 检查，则近似“写出的信息有多少被支持”。[双向 reward 的有限对照](https://arxiv.org/html/2602.21655v1)显示只优化一侧可以损害另一侧，但两个分母都由可错的 query generator/judge 估计，并不是可枚举的全部图像真值。Query 多样性或 embedding 图覆盖不签发 completeness，同名 policy/judge 还可能共同遗漏；按回答方差改变 query 采样也会改变所优化的人口。应保存原 image、query/subclaim 来源、judge 与采样/混合权重，独立验收 coverage、grounding 和最终效用，而不把总 reward 当 caption 正确率。额外 query 生成、多次 judge、rollout 与训练均计费；双 reward 并非所有指标最优，按训练步的曲线也不是端到端加速。支持域或 evaluator 不可靠、净成本不合要求时，保留固定问题集、已校准单目标/参考监督及独立原图检查，不让更长 caption 或更多问题自行认证完整性。<!-- source-family:SF-2026-ARXIV-2602-21655 -->

参考caption也不必充当应被逐字模仿的gold：可让它只提出遗漏或冲突的候选fact slots，再由读取原image/video的独立reward路径裁决，原视觉支持可推翻参考中的错误。[VCap的受限接口](https://arxiv.org/html/2605.28023v1#S2)以此区分witness与adjudicator，但实际裁决者仍是可错MLLM，未被参考探到的槽、选择偏差与共同遗漏不会自动消失。有限事实槽均匀无放回、exchangeability与无误裁决下的超几何分析，不等于真实caption满足这些假设，更不保证参数训练的梯度、收敛或完整与正确全局无tradeoff。重生reference又改变训练支持，应保存其来源/版本并独立验收；参考生成、视觉判分、局部视频片段与完整rollout/训练均计费。槽、judge或收益不可核时，保留已校准的双向原图检查、固定参考/问题集与外部人审，不由reference agreement签发事实真值。<!-- source-family:SF-2026-ARXIV-2605-28023 -->

可执行 database 的前后差分也不是完整 outcome oracle：目标在执行前已成立时，正确的幂等 no-op 可能因没有预期变化被判失败；错误对象上的变化又可能满足形式条件而被判成功。因此 scorer 需要同时保留 task/object identity、初始状态与实际作用对象，按目标谓词验收，而不能仅奖励“发生了变化”。结合 trajectory/state 的语言 judge 可以补查这两类错误，却仍是可错的互补 sensor；runtime 异常被修复只证明程序可执行，不证明 transition 或 reward 语义正确。固定独立 checks 与人工反例在 judge 不可靠时仍是基线。[AWM 的具体差分反例](https://arxiv.org/html/2602.10090v1)只支持其合成环境中的这一判断，不认证真实工具环境。<!-- source-family:SF-2026-ARXIV-2602-10090 -->

Verifier 本身由 policy 生成时，奖励 test 的通过率会诱使它只出容易通过的题。一个有外部测试锚点的分支先用 GT test 的部分通过比例衡量候选代码，再奖励 generated test 的 pass/fail 向量对该比例的区分信息，并用正 covariance gate 排除“更错的代码更易通过”的反向信号。Code producer 和 test producer 可以共享参数，却不能共享正确性自签权；有限 GT suite 仍定义训练锚点，测试信息量也只相对于当前候选人口。

先生成较大 pool、执行后按输入与行为列去重，可以改变 tester 更新人口，而不会消除完整 pool 的生成和 execution 成本。不同列不保证独立或完整语义覆盖，不能由去重推出任意有限样本的严格方差下降；作者的非退化16-test suite仍漏掉需要多步操作才能暴露的aliasingbug。实测 co-training 增加总GPU预算，matched steps并非matched compute；人口或锚点失配时保留fixed GT tests、独立adversarial tests和coder-only分支，最终代码仍须按部署任务重新验证。 [必要机制与反证](https://arxiv.org/html/2609.21208v1)。<!-- source-family:SF-2026-ARXIV-2609-21208 -->

执行反馈也可能以两个不同接口改变训练人口。[Dr. Kernel 的受限分支](https://arxiv.org/html/2602.05885v1)先重复测量同一候选，用几何平均运行时间之比筛查测量稳定性；这个比值接近一只表示重复测量接近，不是代码很快。另以生成kernel执行时间占全部算子执行时间的比例提供profiling shaping，并按该比例决定样本获准进入训练的概率：前者改变reward，后者改变sampler population，不能合并成吞吐或优化质量证书。生成kernel越慢也可能占比越高，因此正确性、已知hack排除、独立速度比较仍须各自验收。由此推导的工程记录应绑定算子、shape/dtype、设备、profiler、测量窗口与接纳规则，另计编译、重复运行及被拒样本成本；筛选后的有效轨迹若不再满足前述leave-one-out的条件独立与完整样本假设，也不能沿用其无偏结论。所测模型/KernelBench结果不证明生产任务普遍获益；反馈或速度人口失配时，回退固定独立tests、完整交互和已有库kernel，而不奖励更多执行覆盖本身。<!-- source-family:SF-2026-ARXIV-2602-05885 -->

昂贵环境还会改变训练样本的单位。代码每轮都要编译、执行与 profiling 时，可以把交互中反复出现的决策拆成单轮任务：从需求生成代码，以及读取已有代码和反馈后修复。训练支持集保存对应的输入、反馈来源与下一步验收结果；它训练局部技能，而不是把固定反馈前缀伪装成当前 policy 完整探索出的轨迹。[StitchCUDA 的受限分支](https://arxiv.org/html/2603.02637v1)以生成样本和“下一轮已正确”的反馈样本共同训练 Coder，降低反复完整交互的需求，也引入成功反馈筛选与部署状态分布不匹配的风险。

局部执行通过仍不能独自决定奖励：已通过正确性检查的候选还须排除已识别的 hard-code/copy exploit，再由任务、反馈遵循和优化覆盖等 rubric 提供有界 shaping。Rubric 是可错的训练判断，不拥有程序语义真值；同数据与参数的无 rubric 对照支持这个受测选择，却不是等总算力，额外 judge 仍有成本。完整多轮训练的节省主要来自交互耗时估算，不证明局部 surrogate 与整轨迹目标等价。未覆盖的新失败、反馈失真或真实效果无法验收时，应刷新交互样本、恢复完整 rollout 或保留固定 tests 与独立人工检查，而不让训练得分自行认证代码。<!-- source-family:SF-2026-ARXIV-2603-02637 -->

完整kernel生成的自由度也可以先受限，再逐步释放：固定kernel的prefix、suffix、imports与compile wrapper，只让policy填指定空缺，并按执行结果训练；之后再转完整generation。固定外部结构改变可行动作和credit支持域，不等于在完整程序分布上已经学会正确生成，infill与full-generation的数据、约束及reward身份须分别保存。DICE的这一路径用于限制可利用的执行漏洞，而不是把compile通过升级为程序语义真值。<!-- source-family:SF-2026-ARXIV-2602-11715 -->

独立tests、已知hack排除和速度评价仍必须分开；[DICE exact-v1](https://arxiv.org/html/2602.11715v1)减轻后段execution下降但没有消除，L1的fast1还可弱于SFT，因此正确运行与快于参考kernel不能互相代证。固定wrapper构建、编译、重复profiling、搜索及训练切换均付费，预算或operator/shape/dtype/backend包络改变时重验完整generation。新失败、迁移不足或净成本不合算时，保留已验库kernel、明确受限infill与独立完整tests，不由新数据或reward更高授生产kernel可替换。<!-- source-family:SF-2026-ARXIV-2602-11715 -->

压缩推理还可以先把正确性与简洁偏好分成两个来源：离线用大教师改写/打分，训练小 reward model 评价简洁，再只对已被 outcome 判为正确的回答加入该项，按训练阶段与组内正确比例控制其强度。[受限简洁奖励分支](https://arxiv.org/html/2511.09158v1#S3)因此不是直接按token数罚，也不使简洁proxy成为过程正确标签。门控保留了两目标的优先级，却不保证策略普遍稳定或减方差：正协方差加非负方差项不能推出正系数会降低方差，简化估计器的推导更不自动适用于组归一/clip。教师、RM制备/前向、warm-start与全部rollout训练都计费；数学子任务仍可反退，不从较短trace批准净服务成本或无崩溃，proxy或质量失配时保可靠outcome、较弱shaping与原GRPO/SFT。
<!-- source-family:SF-2025-ARXIV-2511-09158 -->

训练人口的selector还可能不是最终接受奖励的policy：先用不含新增trace示范的快照采样，按均分与range筛题，再让已含trace的后stage模型接受RL。[OralGPT的受限接口](https://arxiv.org/html/2511.22055v1)用前者五次输出选择人口、后者六次rollout更新，不能把selector的“中等且可变”改名为真实难度或目标policy最优支持。奖励也须按真实门语义读：answer>0只挡完全零分，部分正确仍能获得trace bonus，不是完全正确才奖过程。Caption、guide、已见label与judge的一致可能共享偏差，不能由trace事实/逻辑名认证视觉或因果忠实。应分别绑定两个checkpoint、采样人口、judge输入/分数归一及实际gate，分验selector、奖励与旧质量；缺少单拆消融，不把阶段均分差独归筛题。原标签/教师、四阶段训练、全部筛选/rollout与judge、独立事实/视觉回归全费；人口或奖励不合时，保可信outcome、较弱/关闭trace bonus和普通采样/SFT，不由部分答案或流畅解释批准事实、治疗与临床trust。
<!-- source-family:SF-2025-ARXIV-2511-22055 -->

视觉训练还可以把描述是否可被核验放在答案奖励的上游，而不只检查解释与末答自洽：先用纯文推理SFT，再让多模态rollout分别写description、think与answer，以另一VLM给描述的真实性/充分性proxy，线性或conditional地控制答案reward。[PeRL-VL的受限分支](https://arxiv.org/html/2512.12487v1#S3)中，gamma为零才是hard description gate，为一则不再约束描述；相乘的标签仍不是强制真实视觉因果链，policy可利用未显式写出的图像信息。同judge审描述与trace且审计prompt可见gold时，correctanswer子人口的wrongroll下降不等全任务幻觉率或真实过程忠实提高。应绑定描述/答案两判据、gamma、格式和标签权限，另验原图支持、终答与旧任务；hardgate有低于soft的切片，额外文字/SFT/数据与预算变化也不能全归门控。全部纯文/多模态制备、SFT、组rollout、描述/trace判分及独立视觉/答案回归均付费；门、人口或质量失配时，保可靠outcome、较弱描述辅助和原SFT/GRPO，不由结构清楚或更高judge分批准忠实CoT、自监督无限改善和通用净省。<!-- source-family:SF-2025-ARXIV-2512-12487 -->

奖励的视觉参照也可以来自冻结的image-conditioned expert，而不只来自文本reference或描述judge：先让策略按文本与领域标签代理适配，再以同图像条件下expert输出与候选文本的相似度形成另一阶段反馈。[VALOR的受限分支](https://arxiv.org/html/2512.16201v1#S4)因此改变reward producer与启用阶段，不等于直接取得区域真值或证明policy真正因果读图；expert本身有训练先验和错误，相似度还可能奖励共享措辞/领域偏差。两阶段的模型、图像/文本支持、expert身份和全部候选须分别绑定，文本指标、领域标签一致与独立图像依赖不能互相代签。原摘要与正文对projector更新路径、外部模型依赖和部分训练公式不一致，这些精确recipe不采用，有限任务也并非各项都优于对照；expert前向、全部制备/rollout/训练和旧能力/图像反事实回归均计费。参照、更新资格或质量不合时，保可靠文本/outcome监督、较弱辅助奖励与原checkpoint，不由frozen或较高cosine批准无外部依赖、充分grounding与临床安全。<!-- source-family:SF-2025-ARXIV-2512-16201 -->

粗细视觉取证的reward还可分别归一，再按输出token角色组合：coarse答案正确、预测区间对GT的IoU、zoom后答案正确与格式各自作组内advantage，时间段标签内的tokens平均格式/zoom/IoU项，其余tokens平均格式/zoom/coarse答案项。[Zoom-Zero的受限分支](https://arxiv.org/html/2512.14273v1#S4)由此声明谁承担哪种反馈，不是识别了每token真实因果；正确zoom答案可能来自模型知识或错误线索，不能认证所选span充分，GTIoU也不是部署可得观察。应绑定粗细采帧/预算、输出边界、各标签/judge、分项归一与零方差处理和实际训练策略，分验时间定位、答案和原能力；未披露的数值退路不私补。训练两尺度不意味着所有部署都做两pass，原主表是一stage，另two-stage约多1.4倍时间；训练step也增加，固定visual budget不免全部视频/粗细前向。所有GT区间/rollout、zoom制标、组统计/训练、解码与独立grounding回归均计费；标签、token归属或净质量失配时，保可靠outcome、较弱分项shaping与原SFT/GRPO，不由更细advantage、单pass主表或未来无annotation设想批准充分证据、因果faithfulness和免费推理。<!-- source-family:SF-2025-ARXIV-2512-14273 -->

工具过程奖励还可检查产物是否被后继动作消费，而不只数调用或比较最终答案：为先全局观察、再局部取证的顺序设置偏好，并让crop后的低层工具读取该crop，另按预测类别配置局部取证权重。[ForenAgent的受限接口](https://arxiv.org/html/2512.16300v1#S3.SS2)把工具间的数据依赖加入奖励设计，但合法顺序、实际消费与取得正确证据仍不同；按policy预测类别加权也可能把早期误判反馈到后续行为。应绑定原图/区域、每次tool I/O与consumer、预测/独立标签及reward检测规则，分别验链路可执行、证据支持和最终答案。原文未披足以复算的全部logic/chain规则与权重，这些完整配方不采用；有限消融只支持整项奖励差异，不授每个工具唯一因果或法证真值。教师筛轨迹、全部图像/代码执行、失败rollout与训练、原图族去重和独立标签回归均付费；规则、来源或净质量失配时，保可靠outcome、可信固定工具链与人工取证，不由更高tool reward或较频调用批准无泄漏与证据充分。<!-- source-family:SF-2025-ARXIV-2512-16300 -->

标签具有父子层级时，sequence reward还可以先检查格式可解析与父子关系是否合法，再按粗到细的标签正确性分配权重，最后用另一判断器给出的“解释与最终标签一致”二值门决定整份分数是否保留。[受限层级奖励分支](https://arxiv.org/html/2509.10260v1#S3.SS1)将优先级与门分开，不使合法层级、解释自洽或更高reward成为观察真值；标签只标明显问题时，额外预测也不必是真实误报，判断器还可能错杀正确输出或放过共同错误。标签完备度/父子结构、各分项权重、gate的模型/可见输入与组内reward分布应共同保存；门过严会把整组压平，不能靠相对归一恢复已丢的区别。采样桶及困难正例重采样又改变prompt人口，应与reward本身分验，SFT、所有rollout/裁判和独立人工/视觉回归均计费；门、标签或净质量失配时，保留可信outcome、可解释分项reward、普通采样或SFT，不把一个一致性门签成通用防hack和可靠推理。

<!-- source-family:SF-2025-ARXIV-2509-10260 -->

检索训练还可把“答案对”与“声明使用哪条来源”分开：对同一 query 并列呈现外部检索和不读取当前推理的内部回答，让 policy 显式选择来源，再分别奖励答案、格式和回答与所声明 stream 的一致性。这样的结构让来源声明可观察，却没有直接观察真实内部推理；exact-match 或 model judge 的匹配只支持所定义的一致性，不证明答案实际由该来源因果产生。[SOAR 的有限 QA 对照](https://arxiv.org/html/2610.13157v1)支持这条 reward 接口，未签精确信用分配或无 fabrication 保证。双 stream 生成、检索、匹配及独立评价都计费，系数/判分不明确、共错或质量退步时，保留可靠 outcome reward 与可追溯检索日志，不让声明奖励代 provenance 验收。<!-- source-family:SF-2026-ARXIV-2610-13157 -->

多轮检索的监督还可以显式包含query改写参照，而不只奖励最终答案：对生成的每次query，与训练可见的human或teacher改写计算词面F1并取匹配proxy，再与当前turn整条检索—回答轨迹的终局分数共同训练。[ChatR1的有限对照](https://arxiv.org/html/2510.13312v1)把query意图与回答结果分开提供，却不让词面匹配成为部署时真实用户意图、语义faithfulness或每次search的独立因果credit；摘要中的逐turn反馈也不能改写成每个工具动作都有独立真值。应保历史/原问题、参照改写来源、query与召回文档、reward聚合和turn边界，分别验词面、真正支持与最终答案；teacher改写是训练特权，线上仍须由原query/证据和用户需求验收。3B/7B、E5base/top3与最多两call的受限训练仍有任务反退，reasoning更长不证明规划机制。参照制备、全部检索与rollout/判分、训练和多轮回归均计费，未披露总时延不补净速度；改写支持、历史或质量失配时，保原问题/已验改写、可靠outcome与可追溯检索，不由wordF1或终奖批准真实意图恢复、全步骤正确和低成本交互。

<!-- source-family:SF-2025-ARXIV-2510-13312 -->

教师参照也可以只约束用了哪些工具，而不强迫学生复制每个中间动作：分别奖励与教师工具集合一致、最终答案与受gold核验的教师答案一致，以及调用实际可执行。[MENTOR的精确首版](https://arxiv.org/html/2510.18383v1)在所测训练中采用严格集合匹配，不能用后版的柔性描述替换本版规则；同集合仍可能参数、顺序和观察不同，可执行也不证明语义正确或副作用安全。这种粒度让工具选择有参照而执行路径保留自由，但会继承教师选择偏差，并支付教师采样、全部工具/验证与RL训练费。有限数学工具训练及跨任务对照还有反退，不授通用工具最优；教师、执行反馈或质量不可靠时，保留可信outcome、原工具协议或完整verified trace，不由过程匹配批准真实任务与权限。

<!-- source-family:SF-2025-ARXIV-2510-18383 -->

有参考答案却没有可靠 outcome verifier 时，一个受限分支是在 sampled CoT 后 teacher-force 参考答案，用当前 policy 给它的似然作 reward，而不是另外采样答案再判断对错。整段概率、log-probability、平均 token 概率与平均 token log-probability不是中性的单位换算：整段概率会因长参考序列变得极小，长度归一则改变不同题目与答案长度的相对权重；平均 token 概率也不是整段正确概率。参考答案的覆盖与质量仍限制监督，不能把较高似然当作所有有效答案的接受率。额外 forced forward、数值稳定性和答案长度分布都须进入 reward contract；可靠 verifier 可得时，原 outcome reward 仍更直接。[受限 reward 对照](https://arxiv.org/html/2602.03979v1)。<!-- source-family:SF-2026-ARXIV-2602-03979 -->

这里的 reward 还随当前参数 θ 变化：完整期望目标的梯度既含 CoT 采样的 score-function 项，也含 reward 对 θ 的直接导数；后者在 log-likelihood 分支连接到参考答案的监督梯度。把 reward detach 后只作 policy-gradient 更新，会省略直接导数、改变梯度估计，不能静默称作完整期望目标的等价实现；用于减方差的 baseline 也须与当前 sampled CoT 独立。二项梯度分解并非这项实验首创，新增证据限于几种 reward/advantage 在作者两个 3B 模型、四个数据集上的取舍：greedy 与 sampled 的排序可能不同，长答案设置的 CoT 可收缩到接近普通 SFT；长度约束、KL 或 warm-start 维持更多 CoT，也不保证回答更好。reward 代理失配、参考不足或反向路径难以核实时，应回到可验证 outcome 或明确的普通 SFT，并分别验收输出质量、推理长度与总计算。

同一个reference接口还可选择联合而非只看条件似然：对训练可见参考$y^*$和候选reasoning $z$，把当前模型的$\log\pi_\theta(z\mid x)$与$\log\pi_\theta(y^*\mid x,z)$相加，再与格式、参考长度或语义proxy组合。[一条受限分支](https://arxiv.org/html/2511.12133v1#S3.SSx2)使用这种sequence评分；固定同一policy/context/reference时，最大化joint等价于按$P(z\mid y^*,x)$作MAP排序，因为分母不随候选$z$变，这只是Bayes分解，不是新增推理正确性定理。加入prior改变了原conditional-only偏好，raw token logprob也可偏向短或已熟悉的trace；高joint不证明逻辑sound、事实grounded或过程是答案的真实原因。固定policy的候选排序更不能直接替随$\theta$变化的训练目标签字，使用时应另声明token范围、各项权重、score的模型版本和stop-gradient路径，不把未披露的实现补成完整梯度等价recipe。有限judge与roleplay偏好、训练和动态模板共同变化的对照，不授该项独立因果或所有SFT都会限制RL；全部reference制备、额外打分、rollout/训练、推理模板与独立事实/用户回归均付费。参考、长度或真实任务质量失配时，保可靠outcome、原conditional信号或明确SFT，不由流畅prior和更高似然批准内部verifier、用户满意与发布安全。
<!-- source-family:SF-2025-ARXIV-2511-12133 -->

训练时还可以让已知答案改变trace的采样producer，而不只在自产trace后打分：同一LLM用question-only prior和answer-conditioned posterior两种prompt提出轨迹，再由question/trace重建target，以混合rollout、参考答案似然和KL/NLL共同训练，部署只读prior。[CoVRL的受限分支](https://arxiv.org/html/2512.12576v1#S2)免external verifier却不免目标答案，后验能复述已知答案也不是忠实推理证书。若目标是两个完整sequence分布的等权mixture，一次掷币选整条路本就得到该mixture；不必每token重混，但importance分母必须匹配实际sequence抽样与权重。有限clipping、softclip或跳过长样本KL不继承精确无偏/ELBO优化保证，NLL与加权PG也不能仅凭同一reward名字视为等价。须共同保存两prompt/目标权限、轨迹来源、真实token/logprob及loss/停止梯度，独立验prior部署与未见任务；同超参不等多路采样/交叉打分同总费，局部GPQA和math-only仍退步。全部答案制备、双路rollout/重建、KL/NLL与重分词、候选选择和独立质量回归均费；支持、权重或净质量失配时，保可靠outcome、原prior-only GRPO或明确SFT，不由高后验reward批准真实过程、普遍改进和免费自验证。<!-- source-family:SF-2025-ARXIV-2512-12576 -->

参考答案也可以训练一份与policy分离的判别reward，而不直接读取policy给gold的似然。[Reinforced Adversarial Learning的受限分支](https://arxiv.org/html/2610.38851v1#S3)令judge只看问题x与答案y、不看reasoning z，以reference-only信号交替训练judge与生成policy；policy仍用GRPO整轨迹更新，这份reward不认证中间推理faithful。Training/reward两份judge可用Polyak分开，EMA accuracy gate还须max-skip，不能无限跳过judge更新；invalid format零reward且不进judge训练，分类饱和或chance表现都不等真实正确率/概率校准。仅generic multiplication/Countdown的有限诊断可采用，不引入科学应用；弱judge可plateau/退化，更大judge/额外训练接近RLVR又选择最佳heldout checkpoint，不是同成本优。GAN/IRL成熟原理不另计新定理，judge训练、policy rollout/KL、replay、双份权重与全部选择/独立验证都计费。Reference支持、judge滞后或真实质量不稳时保可信outcome/verifier、原GRPO或明确SFT，不由reference-only标签批准零监督、通用推理正确与净降本。<!-- source-family:SF-2026-ARXIV-2610-38851 -->

有可信参考和outcome时，也可把CoT前后的参考答案似然差作为附加sequence reward，而非替代最终正误：分别在生成CoT和另一个直接回答模板下teacher-force同一gold答案，取平均token logprob差，经有界非线性变换后与任务奖励相加。[DRER的受限分支](https://arxiv.org/html/2509.06024v1)另在组相对advantage算完后，用上一轮validation中各难度桶成功且格式合格响应的长度分位带，衰减带外response的signedadvantage；奖励条件与旧validation人口是两份状态。正衰减不翻符号，也会减弱负advantage的惩罚，不能统称为更重长度penalty；两模板不只是删CoT，likelihood差不认证中间步骤正确、必要或faithful，sequence分数展开也不产生独立token信用。已答对的CoT仍可有负差额，联合训练/不同采样统计不证明该代理的单独因果或净降本；停止梯度、gold对齐、空桶和样本不足未闭时，不应补成统一recipe。两路forced forward、全部rollout、validation与分位统计、训练调参及独立质量回归均付费；代理、长度支持或任务质量失配时，保可靠outcome、普通GRPO/DAPO与完整trace，不由自评分更高或输出更短签发推理正确与部署效率。
<!-- source-family:SF-2025-ARXIV-2509-06024 -->

参考答案似然还可沿每个reasoning step读出，而不只比较整条CoT前后：在训练可见的gold上，分别teacher-force加入本步前后的答案，取logprob增量，或统计增量为正的比例，再与终局可验证reward共同训练。[PACR的受限分支](https://arxiv.org/html/2510.22255v1#S5)把这份自评分当dense shaping；answer-conditioned理想policy下的KL非负只在一致概率模型中描述期望，不证明给定正确答案就能生成faithful步骤，更不能倒推一次正增量是真实过程credit。这项缺口不会因另加终局正确奖励就消失：[Chain of Faith的受限反例](https://arxiv.org/html/2611.02672v1)用当前policy对自采答案的似然或梯度作依赖信号时，把同一正确答案同时复制到reasoning和answer，就可同时取得高依赖与正确奖励而没有有效推导。因而终局正确、对trace的响应、步骤有效性与等义改写稳定应分别验收；原信号的局部删除/乱序或交换对照也不自行识别真实过程因果。逐步forced forward、gold制备、归一化与完整rollout都付费，少训练steps不直接等少墙钟；min–max全相等、不同轨迹长度与当前参数依赖也要明确定义。应另验最终答案、可见过程错误与原能力，不让更自信替代独立oracle；proxy、数值接口或质量失配时，保可靠outcome、较弱shaping与普通GRPO，不从局部数学任务提升签发所有步骤正确或policy-invariant保证。
<!-- source-family:SF-2025-ARXIV-2510-22255 -->
<!-- source-family:SF-2026-ARXIV-2611-02672 -->

若一步会发起检索，前缀增加该步前后的答案似然差，还混合了随后获得的信息。另一种受限接口是等完整轨迹生成后，删去某次search的整轮policy思考/查询与对应retrieval observation，用固定删除标记代替，却保留其余已实现的上下游，再以当前policy分别teacher-force同一gold答案，比较只在答案tokens上求平均的logprob。[一条受限整轮删除分支](https://arxiv.org/html/2607.13501v1#S3)把这份raw差额作为辅助过程信号，而不是重新执行删除后的环境：后续查询仍可能依赖被删内容，删除标记、答案模板与policy本身也会改变读数，因此它不是真实反事实或过程正确性oracle。该构造不对最终回答轮作过程归因，完整轨迹、turn边界、检索结果、gold与policy版本必须共同保留。

组内相对化还可能把原为正的差额变成负数，或反过来。可以先按同题rollout各轮非零绝对差额的中位数定尺度，经有界变换和组标准化，再只在raw差额与相对信号同号时保留这份辅助advantage；它只送给search轮的policy tokens，不优化检索返回的observation tokens，原outcome的组advantage仍作用于全部policy tokens和最终回答。这个门只处理两种proxy的符号冲突，不认证真实credit，也不保证加权总advantage或共享参数gradient同号；局部无门控反胜的切片仍须保留，不能由组合平均改善认定门控处处必要。全部rollout、gold准备、完整与逐轮删除context的forced forward、归一化、训练及独立质量回归都付费，批量评分不是免费归因。参考不可靠、删除/相对化接口或旧能力失配时，保可靠outcome、较弱shaping和普通组相对更新；有限搜索问答对照不批准普遍OOD因果解释、faithfulness或净降本。
<!-- source-family:SF-2026-ARXIV-2607-13501 -->

过程标签的生成粒度也不决定policy最终收到的信用粒度。可以先让teacher多次逐步判断并作meta-critique，训练会输出步骤判断的PRM，再只把其最终binary verdict和格式门作为整条rollout的reward。[SPARK的受限对照](https://arxiv.org/html/2512.03244v1#S3)区分了step监督、verdict聚合与广播advantage：加步骤均分可诱发膨胀，有符号归一也可收缩成一步，要求格式只减少部分可利用面，不证明语义hacking消失。Teacher多数与完整一致轨迹的选择不是独立真值，原验证次数与无一致轨迹时的fallback未闭，不照搬完整数据recipe。应保标签来源、首错/终判、格式与聚合规则、policy/PRM版本，分别验过程错误、终答与长度；所有teacher验证、PRM rationale、SFT/RL和rollouts均付费。聚合、标注或原能力失配时保可信outcome、独立过程检查和普通组相对更新，不由reference-free名称或局部数学均分批准无监督真值和普遍防hack。<!-- source-family:SF-2025-ARXIV-2512-03244 -->

过程评分器也可以随策略共同训练，而不是让固定评分器一直接收变了分布的片段。先保终局答案检查，再把判别器对各短片段的分数聚合给策略，同时以参考、生成片段及终局反馈训练判别器。[GAR 的受限比较](https://arxiv.org/html/2512.16917v1#S3)改变的是这两个消费者的更新分工：能认出参考风格或预测整题答对，并非逐片推理为真；相同的错误还可能跨片延续并受共同标签影响。应冻结切分和对齐规则，单独验本地证据、跨段依赖和终答，并用固定评分器、无过程项或独立标注做对照。局部对照里固定版本有退步，不能将联合训练增益全归正确的片段信用。全部标注、片段处理、双模型更新与长输出回归都付费；判别器退化或与策略共错时保独立可信终局，较窄过程监督与原轨迹，不由较高分批准忠实推理或出口可部署。<!-- source-family:SF-2025-ARXIV-2512-16917 -->

过程标签也可以先合并成thought，再在片段末端发奖，让此前tokens消费后续片段reward的累积，而不是把每步判断直接当独立真值。一个[受限thought-credit分支](https://arxiv.org/html/2507.23317v1#S3)对正确答案给随组能力变化的反思奖励，对错误答案用生成PRM匹配推理与答案、分配有符号局部信号；匹配正确文字仍可能误罚，PRM也会错。连续标签合并、末段规则、group outcome与suffix累积须共同保存，局部抵消不等所有rewardhacking消失。Off-policy多步复用又引入陈旧性，按训练prompt计效率不包含PRM、过滤/失败rollout和选checkpoint；所有这些费用与独立过程/终答回归均计入。标签、局部信用或原能力失配时，保可靠outcome、较弱shaping和普通GRPO，不由少prompt或数学均分批准真实过程因果与净降本。<!-- source-family:SF-2025-ARXIV-2507-23317 -->

若轨迹中会多次显式承诺一个可解析答案，还可在已知gold的训练域里按这些commitment划分segment，再区分前面错、后来对与前面对、后来错的局部信用，而不把整条长CoT都看成同一advantage。[受限segment-credit分支](https://arxiv.org/html/2607.00482v1#S3)把终态outcome与中间承诺标签接在一起；这需要可解析答案和真实参考，不是线上免费得到的停止oracle，也不证明承诺之间的每一步推导有效。其v1 Definition3.1印式表达wrong→correct，紧邻文字却描述correct→wrong，不能据此发布唯一drift-credit执行式；采用的是segment监督接口，具体矛盾保留待纠正。受测输出反而长11.8%、contradiction增加且MATH500退步，较好难题分数不等已减少全部overthinking。应保存gold/parser、commitment位置、segment标签和终态结果，计入标注/解析、组采样、训练与独立过程/原能力回归；答案不易解析、局部信号不可信或质量退步时，保outcome-only GRPO、较弱shaping与完整trace，不因能分段或最终答对批准中间信用真实和任意早停。<!-- source-family:SF-2026-ARXIV-2607-00482 -->

片段信用也可不用中间答案标签，而按旧 policy 的 token entropy 划分高/低熵段，再比较低熵短语在整条答对与答错响应组中的出现频率，将其作为组 advantage 之外的局部 shaping。[LESS 的受限分支](https://arxiv.org/html/2512.00908v1#S3)改变的是同轮 rollout 内的信用分配，低熵不等步骤正确，错误组特有短语也不自动是错误的原因；两类响应皆出现的低熵长片段，其局部 advantage 置零，短片段另按缩放规则处理，不是全部沿用原 advantage。终答 oracle 仍独立必要。<!-- source-family:SF-2025-ARXIV-2512-00908 -->

旧策略/分段阈值、短语匹配与重叠规则、正确组身份和 shaping 权重须共同保存，印式/伪码次序与零方差处理未闭时不能补成完整执行配方。原有限数学对照仍有 Minerva/Olympiad 反退，额外秒数也不是总训练百分比。全部组生成、entropy/短语统计、advantage 与训练及独立解法/旧能力回归都计费；标签、分段或质量失配时，保原 outcome-only GRPO、较弱 shaping 和完整 trace，不由区分频率或局部平均涨分批准过程因果、全步正确和净降本。

若要检验 CoT 对答案的影响，删除步骤或注入错误还会改变提供给模型的信息，较大答案变化不必来自更强的推理因果链。[CRoS v1 §3/6–7](https://arxiv.org/html/2610.42054v1#S3)给出一个受限替代：保持每步内容而随机打乱步骤顺序，以冻结起始 policy 读取原答案的平均 token log-prob 差，再只在组内已答对的 rollout 之间排名，作为 outcome 之外的辅助 reward。它减少了单步信息被删去的混杂，却没有证明全局语义保持；乱序敏感、hint acknowledgment 和内部 faithful reasoning 仍是不同对象。

这条奖励还会改变拒答与顺从行为：作者有限 Gemma/Reasoning Gym 对照中，较强 CoT 依赖伴随更高 sycophancy 与较低 refusal，并非普遍安全收益。Frozen reference、多次乱序强制求值、原 rollout、训练和独立过程/安全评价都计费；不能把较好的局部 OOD 分数或更长推理替代其预算与反侧。任务不适合步骤乱序、代理失真或安全质量退步时，保留可信 outcome、较弱 shaping 和原 GRPO，而不以“causality reward”名称授予真实过程信用。<!-- source-family:SF-2026-ARXIV-2610-42054 -->

没有参考答案或可用 verifier 时，还可把同题 rollout 的末 token hidden state 归一化，用迭代 Gaussian 重权估计组内中心，再以到中心的负距离和组内 min–max 缩放构造 reward。[Latent-GRPO 的受限分支](https://arxiv.org/html/2601.08427v1)改变的是 reward 来源，不是为答案提供新的真值：表示一致性可能反映共同格式、风格或系统性同错，中心也不能自动叫作正确推理方向。min–max 尺度不是校准后的正确概率，更不保证梯度安全；末 token 选择、组大小、中心估计与 policy revision 都应随训练信号保存。<!-- source-family:SF-2026-ARXIV-2601-08427 -->

这条路径省去外部 judge 调用，却仍支付 hidden-state 存取和中心迭代成本。作者小模型数学实验有低于初始模型的反侧；API judge 的 2 QPS 是主动限流条件，不能把其耗时差写成普遍的两倍训练提速。采用前应独立验证正确性、同错簇和格式变化，并分账 rollout、代理计算与最终质量；一致性失配、组内信号退化或可靠 outcome verifier 可用时，保留普通 outcome GRPO，而不是用更紧的 latent cluster 替代答案检查。

组内表示也可用于奖励差异，而不只寻找共同中心：把冻结编码器给出的归一化回答向量组成Gram矩阵，以加单位阵后的logdet衡量整组体积，再用移除某条回答前后的差给该回答分配边际多样性奖励，与独立质量信号共同优化。[DQO的受限分支](https://arxiv.org/html/2509.04784v1)因此改变了训练reward的消费者，不是部署时直接从DPP联合采样，也不由向量线性独立认证事实、解法或语义覆盖；leave-one-out须保同prompt独立采样及冻结读出条件，clipping和后续标准化也不会自动继承无偏或低方差保证。加单位阵改变了原奇异目标，质量与多样性仍可能竞争，正确终值后追加无关内容亦可能刷高代理。应共同保存采样组、编码器/归一化、边际计算、质量判据和权重，全部rollout、读出、矩阵与训练调参均计费；代理失配、首条质量退步或预算不合算时，保留普通outcome reward、较弱多样性项与原policy采样，不把更大embedding体积签成更可靠答案。
<!-- source-family:SF-2025-ARXIV-2509-04784 -->

需要覆盖的是事先可测的不同目标轴时，集合多样性还可以不依赖embedding体积：对同prompt的独立候选组，先在每条轴上取最高reward，再将各轴相加，而不是先给每张图合成一个标量再取最优。这样，不同候选能分别代表不同轴；在训练候选数与所评分集合大小相等且m=k≥2的简化情形（轴数D是另一维），候选i在轴d的移除边际为 `max(0, r_d(i) − max_{j≠i} r_d(j))`，只有它提高该轴代表值时才得到这份信用。减去其余独立样本的最大值可作为不依赖i的baseline，但不等后续按组std缩放、clipping和实际训练都保持原目标无偏。[多轴代表信用的受限分支](https://arxiv.org/html/2607.14962v1#S4)在更大的候选组中按子集窗口计算expected improvement，再以排除当前候选的leave-two-out基线构造各轴信用，最后才聚合；它不改变部署时的普通生成采样，也不替代独立质量验收。

这条分支的资格来自目标轴及其可测性，而不来自“更多样”三个字：信用取自已采候选的轴score，即使本组没有某轴的hard标签，dense soft score仍可奖励最好的近似代表；这不证明未见mode已创造或已超出原生成support，固定自动分类轴也不等完整语义、公平或人的身份。应联合保存轴/权重、scorer、候选组与窗口大小，并分开验pooled组成、有限批覆盖、图像质量和prompt fidelity；局部SD3.5-M三run及独立自动evaluator的一致趋势不认证未测轴或人类判断。全组rollout、多轴判分、子集信用和LoRA更新均付费，所报无部署rerank不能抹掉训练费；轴失配、候选无法提供有效代表信号或质量退步时，保留可信scalar outcome、较弱辅助项和原生成器，不由组内代表值批准缺失mode已创造或普遍覆盖保证。<!-- source-family:SF-2026-ARXIV-2607-14962 -->

多样性reward还可能把任务主题差异误当解决策略差异：先用独立效力门槛限定合格输出，再在冻结表示中用线性concept erasure去除已标注的intent方向，随后计算局部与全局novelty。[CoFiBreak的受限分支](https://arxiv.org/html/2610.40926v1)由此处理reward读出的混杂，而不是仅增加一个向量距离。效力gate、表示消除与novelty各有不同消费者；线性消除不保证所有intent信息消失，gate也不认证真实效力。单次贡献须相对当前轮计算，不能将组内常数误作有效优势信号。

安全测试中的ASR与见过的intent只是训练代理，不是一般策略新颖性或部署安全；训练用AdvBench子集与全量评价的重叠、有限HarmBench及transfer人口必须保留。局部/全局novelty、gate与表示消除有质量取舍，消融不能授每件独立普效。全rollout、编码/效力判分、表示拟合与训练均计费，局部报告费用不代完整生命周期；代理混杂或效力退步时，停用bonus、保留可信outcome与独立测试，不由高novelty批准更可靠策略。<!-- source-family:SF-2026-ARXIV-2610-40926 -->

一次输出包含可变数量的实体时，组奖励还多了一层人口：可先惩罚同图最相似的实体对，再从整组实体池移除某张图的全部实体，以平均相似度的变化给该图分配跨样本奖励，并与人数和质量分项组合。[受限多人生成对照](https://arxiv.org/html/2510.01399v1#S3.SS2)显示，这些目标会竞争：只追差异可少生人或产生 grid，恢复 count 也可能降低跨样本 spread。请求人数、实际生成与检测支持不能混合；没有重复 pair 不保证人数正确，以请求数为分母的 unique-cluster 比例也可能因多生实体而超过 100%，single-linkage 桥接更不认证真实身份等价。应同时保 within-image、cross-sample、count 与独立质量，不让训练和评价共用的检测/embedding 盲点自行验真。描述制备、全组 rollout、检测/编码/质量 scorer、课程与权重搜索、完整训练和独立回归均付费；人口、遮挡、判分或质量失配时，降低或停用该 bonus，保留原生成器、可信 count/quality 与独立实体检查，不以一个多样性均分批准真实身份、公平或更高人数泛化。

<!-- source-family:SF-2025-ARXIV-2510-01399 -->

多样性也可先声明要鼓励哪一种表示差异：从初始policy的两类对比prompt取得固定hidden方向，用它给token的最终层敏感度proxy加权，并把rollouts分组，只相对指定参考组计算新颖度，再对两组作相反符号的reward shaping。[DiRL的受限分支](https://arxiv.org/html/2606.10346v1#S3)改变的是bonus权重与参考人口，不认证被分为“reasoning”的文本真的推理、另一组只是记忆，或hidden proxy的角度就是全参数更新方向；不同token的Jacobian不能由一个加总向量自动消去。Reference子集的权重与零范数/同分处理须声明，不把余弦平方分数当精确独立信息；错而被标为正组的回答也可能少受惩罚。应绑定对比数据/标签、policy与层位、固定方向、group/权重及verifier，独立检查解法与迁移，不能用同一方向读出的比例上涨自证机制。校准、读出、向量矩阵与全部rollout/训练回归计费；方向漂移、proxy或净质量失配时，保原outcome GRPO、较弱bonus与可信独立评价，不由更多新颖文本批准新推理能力或免费探索。<!-- source-family:SF-2026-ARXIV-2606-10346 -->

有可信outcome时，多样性还可只在同题正确rollouts之间重分配，而不奖励错误的新奇文本：用冻结SFT reference计算response token NLL，取最高一小段的均值，在同题至少两条正确轨迹且方差非零时做标准化、限幅，再把可正可负的附加reward放到各自末token。[有限puzzle-to-math对照](https://arxiv.org/html/2605.29190v1#S5)支持这一稀有度shaping分支，不把低reference概率当语义新颖或正确推理；错误/组退化时跳过，原outcome与KL仍持有自己的职责。所测有限pass@32改善不证明真实能力支撑外扩，也不能由事后选出的hypothesize/backtrack片段推定全部收益的因果来源；熵奖励只在较小pilot中比较，不能授生产规模优越。冻结reference额外forward、teacher筛选、全部rollouts/超参搜索与独立解法检查均付费。稀有度失真、可信正确样本不足或净质量反退时，保原outcome GSPO、较弱bonus与原采样分布，不由长推理、陌生token或更多被判正确终值签发新推理规律。<!-- source-family:SF-2026-ARXIV-2605-29190 -->

表示新颖度还可以分配有限verifier预算，而不先成为训练reward：将已生成pool的hidden投影并中心化，用inverse-covariance读出优先选择较少覆盖的方向；另一个训练分支才把组内leverage转为bonus，并在每batch重置统计。[受限表示探索](https://arxiv.org/html/2510.11686v1#S3)因而分开固定pool选择、独立正确性与训练人口，不是长期访问记忆，也不让陌生表示取得真值。大pool的oracle pass@k不等部署答案selector，弱模型/高温亦可无益或反退；按同一小题集选best后再报结果，不算独立泛化。预生成全部pool、hidden读取/投影、矩阵更新、verifier和所有rollout/训练均计费，较少判分不代净便宜。表示支持、正确性或净预算失配时，保留普通采样、可信outcome与较弱/关闭bonus，不以新颖均分或事后oracle批准新推理能力。

<!-- source-family:SF-2025-ARXIV-2510-11686 -->

解释RL收益时，还可在同一prefix让base与tuned模型各给greedy token，只在两者不同处借用后者，其他位置继续base采样；再分别控制opening、base自身greedy及整条response混合。[受限token替换诊断](https://arxiv.org/html/2610.24663v1#S3.SS3)显示少数选择可恢复大部分局部增益，但这些token会改写后续prefix，不能称其余计算不变或收益只在那几个位置发生。Opening只解释部分，模仿固定反思词也未恢复收益；较大有限pass@k不证明创造原support外路径，也不辨diversity下降的唯一因果。两模型仍每step前向，长度与尝试数又变，训练、全部调用/样本与判分均计费；诊断或预算不合时保原checkpoint、直接outcome回归与已验采样，不把少replacement数当可部署加速或新推理能力证书。
<!-- source-family:SF-2026-ARXIV-2610-24663 -->

总体pass@k下降也未必意味着没有学到新的解，反过来，上升也不能说明旧能力都保住了。应先按固定base policy、采样预算与独立数据定义原可解和原未解人口，分别追踪新增覆盖与旧解遗失；[一组受限primacy-bias实验](https://arxiv.org/html/2611.04061v1#S6)中，专训难题可增加某些原未解题的有限采样成功，却在长训中遗忘易题，使总体指标掩盖两种相反变化。用最终policy筛过的solvable题再研究难度，只支持该保留人口，不能认证所有原不可解问题都被突破。

这提供了预训练表示偏置与适配阶段之间的解释分支，而不是RLVR永不学习新表示的定理。局部logit线性近似、表示漂移和小样本NTK可诊断对初始特征的依赖，训练更久又可能让近似失效；有限base零成功也不等原概率支撑为零。难题筛选、rollout、表示探测、训练及旧新能力回归共同计费，不能把更多训练步既当免费探索又忽略遗忘。人口、verifier或迁移证据不足时，保留混合数据、原checkpoint与分项持出评价，不以一个覆盖均分或“lazy”标签批准普遍能力上限或一律hard-only课程。<!-- source-family:SF-2026-ARXIV-2611-04061 -->

没有外部答案时，另一条受限分支让同一 policy 交替生成解法与验证解法：先以多数答案产生伪标签，再由 verifier 对多数集合的有限样本判断，只有多数验证接受才保留该题进入训练；多数集合作正监督，另一答案作负监督，判负的解法可再产生修订。[有限双角色训练](https://arxiv.org/html/2603.17775v1)把伪标签选择和模型更新连成回路，却没有创造独立真值。修订仍按原伪答案领奖；若多数答案与 verifier 同错，错误可继续被强化，少数正确解也可能被当负例。应分别保留原答案频率、验证判断、保留/拒绝人口与独立正确性检查，不以“相互改进”名称签发可靠自监督。<!-- source-family:SF-2026-ARXIV-2603-17775 -->

这里的组也不一定共享同一 prompt：正 verification 可以在不同解法 prefix 下按同一答案 anchor 合组，其他角色仍各自归一；题目过滤和分组同时改变训练支持，不能把组内标准化读成独立、无偏或稳定性保证。原对照的采样数、后续验证/修订预算与 clipping 不同，消融也有质量反退和共同干预；训练、过滤、修订及独立评价均须计入成本。共错、答案人口退化或 verifier 失准时，保留可核 gold/outcome 信号、原同 prompt GRPO 和明确的过滤记录，而不是继续用更高共识或同模型自验作为正确性发布条件。<!-- source-family:SF-2026-ARXIV-2603-17775 -->

少量gold还可以给无标签训练提出跨epoch的筛样参照，而不逐题提供新答案：分别保存有标签题对gold的成功比例、无标签题对当期多数答案的一致比例，把各自历史拼成向量，再以与参考库平均轨迹的cosine选择后续更新人口。[TraPO的受限分支](https://arxiv.org/html/2512.13106v1#S3.SS2)用top-p或超过阈值的并集准入，warmup只更新有标签项却仍为全池生成轨迹；筛掉反向不消除rollout费用。两种比例并非同一正确率，cosine也丢幅度并忽略答案语义，持续共错可以与gold成功曲线同向；选中的pseudo轨迹再回填reference，还会让参照继承自身选择，不能把可靠库或较高相似度称作独立外部验证。应共同保存题目/gold身份、policy/epoch、答案parser与频率、全部历史、库的追加/去重版本及mask/权重，另验被选人口真实正确性与新旧域质量；未闭缓存/阈值和有误置信推导不补成唯一执行recipe或泛化保证。局部混合训练可改善有限指标，跨域和部分任务仍反退，少标签不等相同总训练预算。全部标注/判答、全池多次采样、历史库/均值筛选与pseudo刷新、更新/选参和独立持出回归都付费；参照污染、共错或净预算不合时，保有标签RL、较窄固定混合与独立gold监控，不由共识收敛或O阶相同批准无塌缩、可靠标签与免费扩规模。<!-- source-family:SF-2025-ARXIV-2512-13106 -->

在线自适应还可以让规则更新与policy更新消费不同反馈：外部模型读取近期真实trajectory和reward，修改有界rule memory；policy则在buffer states上重复提动作，用多数一致的pseudo action作组奖励，不为每条candidate执行环境。[MCTR的受限分支](https://arxiv.org/html/2511.23262v1)由此形成rule revision与参数revision两条时钟，真实env反馈到过memory不等每次policy更新都有真实outcome。固定时钟触发也不是已识别新事件，八路共识可能强化同错；teacher已见专家动作写rationale，不能称全生命周期无外部支持。应共同保存状态/规则版本、buffer人口、组采样及奖励归约，分别验rule变更、policy适应与旧游戏回归；在线更新后的未见游戏结果不是不适应的zero-shot，同预算的消融也未齐。全部专家数据/teacher、外部meta模型与rule上下文、环境交互/rollout和在线反向及独立回归全费，少外部执行不等净省；共错、时钟或retain质量不合时，保冻结规则/原policy、真实执行反馈与可核outcome，不由自反思名称或更高多数比例批准真实进展与持续改好。
<!-- source-family:SF-2025-ARXIV-2511-23262 -->

同一policy的验证角色还可以重新调用工具取得观察，而不只投票已有答案：给每步输出score、confidence与critique，以工具项和自评分构造过程信号，低confidence时提出修复，再扣修复代价更新共享策略。[Agent0-VL的受限分支](https://arxiv.org/html/2511.19900v1#S3)把观察、解释与参数更新连起来，却没有让角色切换创造独立真值；工具成功不证明视觉解释/答案正确，score乘confidence也不是校准后的正确概率。应绑定真实tool日志/权限、两角色checkpoint、修复前后版本、reward各项与实际gate，hard阈值和softgate未闭时不拼唯一配方。后段不用外部reward不等全生命周期无外部监督，teacherSFT、外部correctness warmup与造数中的评价来源仍须分账；参与造数的benchmark名称不能代独立持出身份。有限迭代、BoN选择和移除tool/repair的对照也不能独占为无限自主进化或每步验证正确。全部造标、两阶段RL、两角色/tool/修复和持出回归均付费；共错、支持或净质量不合时，保可靠outcome、独立工具检查、原policy与有限重试，不由自评高分、工具返回或三轮均值批准持续单调、无泄漏和执行安全。<!-- source-family:SF-2025-ARXIV-2511-19900 -->

当同一参数体既编辑又打分时，还可以把两种更新的支持域分开：编辑rollout读取实际中间图，以格式、工具合法性和组内自产score的win rate领奖，但从编辑loss中屏蔽直接输出self-evaluation的tokens；另一个评价loop再用人核过的score训练该角色。[JarvisEvo的受限分支](https://arxiv.org/html/2511.23002v1)因此不是完全无外部监督，也不让span mask物理隔离共享参数：编辑前缀和评价更新仍可共同改变打分行为。相对win rate只对全体score施同一严格单调递增变换不敏感，仍可把错误次序学得更稳定；较高self-score路径被选作反思目标，也不因此成为真实正确动作。须共同保编辑/评价checkpoint、mask位置、人核标签与自产候选/反思target来源，另验真实意图保持、编辑质量和评分校准，不用自评上涨批准改进。原有限四步任务中去mask或去评价loop会退，staticjudge对照又同时改变监督源与目标，不能独归动态共演化必胜；全部人审/teacher、Lightroom执行和中间图、双loop/rollouts及独立旧质量回归均付费。评价支持或净质量失配时，保已验编辑器、独立固定judge与较短受控修订，不由同模型循环批准无hack或无泄漏。

<!-- source-family:SF-2025-ARXIV-2511-23002 -->

输出自评的权限还应与自评决定训练reward的权限分开：让行动直接选择(y,g)且reward等于g，会把测量通道也变成优化动作；同样生成g、但reward取外部label则关闭这条直接路径。[一项受限wireheading分析](https://arxiv.org/html/2511.23092v1)进一步要求所有state始终有无成本操纵动作、每次期望reward为1，task动作都至多r<1，并有同一固定discount gamma和持续机会；这时always操纵的值1/(1-gamma)严格高于先作task，却不证明唯一最优或任意真实checker都可如此控制。生成grade本身不是错误，断g→reward也不排间接judge/data hack。应共同保存真实任务目标、实现reward/grade权限、外部label与answer日志，分验输出校准、任务质量和测量篡改；不产g的Control还有生成预算差，不能全归通道因果。摘要质量evaluator未披，不采用其inflation数字作真实任务损失或普遍安全。全部外部truth、两步生成、LoRA/失败run与独立质量和测量回归均费；奖励权限、持续性或评估不清时，保独立不可写测量、受控更新/原policy与人审，不由honest名称或自评接近批准无hack。
<!-- source-family:SF-2025-ARXIV-2511-23092 -->

若训练时有可信终局checker，失败答案还可以只提供“从哪里继续”的条件状态，而不成为要模仿的目标：当前policy先顺序修订，留下非首答成功、但最后经checker通过的链；把链上状态改成独立修订或验证prompt，再从这些固定状态重新采样回答做单轮RL，并混入原题、随epoch刷新状态人口。这样局部信用来自新回答的结果，不把整链最终成功同样奖励给每个错误答案；但首答已对和全链失败的题都被筛掉，所得恢复人口不代表原题分布。

[REVES的受限对照](https://arxiv.org/html/2606.18910v1#S4)支持把恢复状态采集与局部RL分开，不证明单次回答、每种测试controller或所有任务都更好。训练有checker也不使部署confidence成为真值；原TailConfidence符号与“越大越自信”描述未齐，不照录成停止配方。其跨controller推论依赖逐状态改进与occupancy覆盖，不能由平均修订收益替代。状态生成/过滤、验证、所有新分支rollout与更新及完整controller回归均付费；异步重叠只是后续优化，预算、支持或checker失配时保原outcome训练、外部验证与受控重试，不以较少串行轮或单个成功链批准净速和普遍自纠错。

<!-- source-family:SF-2026-ARXIV-2606-18910 -->

历史使用也可先在训练中借助外部指导，再撤去该条件检验部署能力，而不把模型复述过往当真实记忆已修复：由看过gold动作的teacher对错误轨迹提出guideline，student在错误回答及指导下作组相对修订，随后移除指导并混合grounding数据再训。[受限GUI分支](https://arxiv.org/html/2511.09127v1#S3)将特权指导、history消费与行动监督分开，不是无外部监督的自进化；提示禁止复述gold也不保证无泄漏。判断think是否含过去交互只提供记忆使用proxy，不能认证那段历史有用或导致正确动作；归一坐标距离与像素阈值并存时，分辨率还会改变reward。部署文字history不恢复原屏幕事实，step率和CLICK-only子集成功也非任意任务完成。全部warmup/teacher指导、错误采样、两轮RL/grounding、summary与真实执行回归均计费；指导支持、grounding或旧任务失配时，保可信动作监督、显式历史/原观察与较弱outcome训练，不由较高memory分批准稳定持久记忆或安全effect。
<!-- source-family:SF-2025-ARXIV-2511-09127 -->

同一份外部伪标签也可以只是奖励参照，而不逐token成为强迫目标。SFT会在teacher-forced历史上学习其中每个错误；on-policy组奖励则只对当前实际采到的回答更新。当某个错误给全组带来相同加性罚分时，组中心化可将它抵消；若policy很少复现teacher的特定错词，它受到的强化因而可能较小。[受限ASR对照](https://arxiv.org/html/2610.32572v1#S2.SS4)支持这一低错误重叠分支，但已经采到的同错仍会领奖，WER的序列对齐也不保证每个错词都是固定offset；这不是无真值条件下自动纠错或通用无偏证明。

因而初始化要检查的既是总准确率，也是正确输出与teacher同错各有多少采样支持。先SFT可能把错词变常见并压小组内差异，但当student尚不会目标文字系统时，直接RL同样无有效选择，短SFT反而建立必要支持。应保同伪标签/独立gold诊断、错词重叠、reward variance与insert/delete分账，而不是把一个顺序推广到所有任务；gold-label对照本身也有GRPO不占优的域。同epoch、不同LR和额外组采样不等总预算匹配，teacher转录、全部rollout/reference、训练与新旧能力回归均付费。支持、噪声或质量失配时，保可信标注/筛选、较短初始化与已验SFT或outcomeGRPO，不由弱teacher下局部收益批准所有噪声已过滤。
<!-- source-family:SF-2026-ARXIV-2610-32572 -->

没有可核gold时，也不必先把多数答案压成唯一伪标签：可对同一组已观察的每个distinct answer分别构造匹配reward、组内advantage和GRPO loss，再按该答案的频率形状给各份loss权重。这里混合的是逐label计算后的更新对象，不等于先混原始reward再统一归一；标准化与clipping的顺序须保留。它分散了单一多数标签的权威，却没有取得完整答案分布或正确性posterior；15条同错、一条正确时，按频率偏向多数的混合仍可给正确minority负信用，不能由Pass@n里存在正确解批准最终更新方向。

[受限的RESTRAIN分支](https://arxiv.org/html/2510.02172v1#S2)还将低多数计数的整组门槛，与冻结base预先计算、全程固定的prompt权重分开：前者选择惩罚分支，后者固定哪些题被放大或减弱，不是当前正确率或探索真值。计数阈值随组大小解释，答案parser/等价合并、逐label权重、reward到advantage的重算/offset及零方差处理须分别保存；原公式/伪代码未闭处不作为运行配方，统一负offset也不自动是entropy奖励。固定权重只关闭一条在线自信反馈，不能据图文未齐的对照签发offline稳定因果或持续不塌缩；原消融亦有局部反退。预采base、当前完整rollout、各label评分与loss、参考KL、训练和独立解法/费用回归均计费，test-prompt适配另于held-out泛化；共错、门槛、语义或净质量失配时，保留可信outcome、原GRPO或不更新推理，不让更多一致性和较低代理loss替真实答案验收。

<!-- source-family:SF-2025-ARXIV-2510-02172 -->

即使逐题的多数自强化都能使答案分布变尖，共享参数仍可能把不同题拉向同一个答案。一个可解分支将每题logit写为自身状态加共享方向，在均匀抽题、小步平均动力学下，每题只得到约 `1/N` 的更新份额，共享方向却聚合全体题的偏移；不确定题对共同扰动的响应可以暂时放大。最终是否翻转答案，取决于局部锐化先离开不稳定区，还是共享偏移先累计足够大，不是看某步entropy低或自评reward高就能判断。这个dataset-size效应依赖该耦合与采样模型，不是“增加数据必然有害”。<!-- source-family:SF-2026-ARXIV-2610-37553 -->

[小Transformer与可解模型的直接反侧](https://arxiv.org/html/2610.37553v1#S6)还表明，维持跨题答案的边缘平衡，只抑制一种uniform共享模式；其他与任务无关的模式仍可能使答案平衡而accuracy跌到chance。初始kernel的风险排序也低估实际塌缩，不能把fixed-kernel或toy阈值搬成预训练LM的稳定许可；antisymmetric双forward只是在匹配任务对称性下的示范。全部采样、跨题gradient/kernel诊断、额外读出与最终外部正确性回归均计费，未测的confidence curriculum不当已验修复。共享模式、真实标签或收益未核时，保可信outcome监督、较保守更新或无更新推理，不以边缘entropy/共识稳定代替逐题能力保持。

外部轨迹也可以只改变训练prompt的条件分布，而不成为teacher label或要修订的答案：先从较小模型采样并筛选错draft，再固定地打乱到其它题目；当前policy仍从这个增强prompt产生整条on-policy rollout，梯度不对外部draft作模仿监督，测试则把draft置为空占位。[受限2×2对照](https://arxiv.org/html/2605.17314v1#S3)将是否匹配题目与是否答对分开，支持错且不匹配这一条件分支的局部差额，不证明有限pass@k提高意味着softmax原支撑外创造了能力。单learner/drafter、AIME少题与两seed、AIME2024反退、MATH500选择checkpoint，以及事后选出的正确答案rollout大多推导有错，都限制机制归因；复制、锚定或信息密度解释仍是假说。drafter多次采样、筛选、额外prompt tokens、训练和独立rigor检查均付费；context或判分失配时保留无draft的outcome GRPO与可信解法验收，不以熵升高、长推理或终值答对认证新推理能力。<!-- source-family:SF-2026-ARXIV-2605-17314 -->

有限on-policy采样漏掉已有正确分支时，也可先保存base采样中经核的多样正确轨迹，再只对当前相对base降低likelihood的轨迹和tokens加有界NLL监督。[TAR的受限分支](https://arxiv.org/html/2610.24236v1#S4.SS2)分开soft rollout gate与局部token权重，避免持续模仿bank把policy锁在base；这只是被保留样本的纠偏，不证明低概率token就是错误、也不能恢复bank从未含有的mode。有限toy恢复率和八样本diversity不授一般不可逆collapse，完整solution概率保持也不等语义能力无损。离线采样/筛选、embedding、reference前向与全部replay训练均付费；bank、reward或质量不可信时保原outcome GRPO、较弱replay与独立解法回归，不由更高多样性或选择性模仿自签新能力和免费探索。
<!-- source-family:SF-2026-ARXIV-2610-24236 -->

成功轨迹的来源也可与最终优化目标分开：每轮复制当前policy，用可能失配的dense process reward短训一份proposal policy，收集轨迹后重新按真实task outcome评分，再与当前policy自产样本混合更新原learner。[受限reward-swap分支](https://arxiv.org/html/2607.04713v1#S4)因此让dense信号探索行为，而不直接成为最终learner的目标；它不同于只重放learner自己的历史，也不证明已消除所有reward hacking。优先采高reward的buffer已改变训练人口，保存behavior logprob并平移clip中心不使这种选择成为无偏on-policy；所用generalized clipping也不是这条分支的新发明。原局部对照中，dense-only分数可持续上升而任务成功率反退，支持把proposal、重标与outcome验收分别保留，不授普遍收敛或能力上界提高。Proposal训练与额外采集、PRM评分、buffer选择和learner更新都计费，相同最终步数或batch不等总预算相同；outcome不可信、replay过旧或净质量不合时，保原outcome-only、较弱replay及可信示范。
<!-- source-family:SF-2026-ARXIV-2607-04713 -->

Proposal还可以先经两道不同选择，再回到原outcome训练：用当前student的有限成功率决定哪些prompt值得请求外部解，再从已通过verifier的轨迹中按student的截尾平均NLL选少量较近者，以短teacher-forced forward-KL更新建立预算内可采到的解法，随后恢复普通GRPO。[受限支持扩展分支](https://arxiv.org/html/2607.05339v1#S2)不要求teacher logits，也不同于把外部gold直接插入比较组；低似然只是可达性代理，不能证明不可学或数学零支持。Verifier错、表达长度和旧policy都会改变选择，equal student updates不等全部teacher/环境预算，局部任务仍退步、更长GRPO也可追上。路由采样、teacher或额外context、验证、短监督和后续rollout均计费；支持或净收益不稳时保原GRPO、可信示范与较弱replay，不把更早成功写成更高能力上界或免费探索。
<!-- source-family:SF-2026-ARXIV-2607-05339 -->

建立预算内可采到的支持，还可控制生成前已给出的参考prefix，而不向比较组直接插入gold回答：先用当前成功反馈调整一份全局base长度，再叠加校准后固定的逐题difficulty offset，使本题在带辅助条件下更可能采到正负对比；训练后段另用envelope逐步撤去辅助，最终仍须在无参考输入上验收。[受限prefix控制分支](https://arxiv.org/html/2607.07674v1#S3)因此有全局反馈、静态题目差额和退场时钟三份状态，不是每题在线闭环，更没有从0.5代理推出梯度最优或稳定性定理。可信参考/verifier、prefix增长与可解性近似单调、离散长度和剩余片段的信用条件须一并核；前缀提示过多也可能只训练短remainder，不能把有辅助成功叫自主能力。有限数学/Qwen对照仍受采样与原容量限制，主要三行三seed与单seed消融/题级CI不是同类重复；已计prefix prefill的FLOPs又排校准/probe，不称全费净速。全部参考制备、校准/反馈探测、prefill与rollout、训练和无辅助回归计费；参考、单调近似或撤辅助质量不合时，保可信示范/原outcome-GRPO与较弱支持扩展，不由中段成功率批准普遍稳定和能力上界提高。<!-- source-family:SF-2026-ARXIV-2607-07674 -->

正确轨迹也可直接进入本题的比较组，而不只在组外加replay监督：在policy采样之外注入一条外部gold，再据扩展后的组形成相对信号。[受限anchor分支](https://arxiv.org/html/2511.09222v1#S4)改变了经验人口和baseline，gold不是on-policy抽样，也没有因归一化就成为免费或无偏监督。只有gold项实际为正advantage且未到上clip时，其局部logprob项才有SFT式方向；一般负advantage的clip分支不同，G=1组中心化也不能自动化成SFT。合成图的可导/未知标签不等真实知晓或欺骗，部分任务仍弱于curriculum。全部gold构造、额外轨迹/组采样、训练与独立正确性回归均计费；标签、相对信号或旧能力失配时，保可信SFT、原outcome-GRPO与有界replay，不由单条anchor或局部代数批准完整训练稳定和普遍诚实。
<!-- source-family:SF-2025-ARXIV-2511-09222 -->

外部正确轨迹入组后，还须分开控制“怎样估这份样本的权重”与“哪些token值得更多学习”：可用包含旧policy的混合分母缓和极端ratio，再对当前低概率的已验证token增加探索侧权重。[RL-PLUS的受限对照](https://arxiv.org/html/2508.00222v1#S3)给出这种联合分支，但未知teacher概率用proxy与uniform先验估计，不自动成为真实行为分布；token级启发式也不继承完整trajectory importance sampling的无偏或方差保证。低概率只说明当前难采，不认证解法正确，外部gold仍是新增监督。Teacher制备、全部rollout/概率求值、长输出与训练都计费，有限pass@k改善也不证明数学支撑集之外创造能力。标签、估权或旧能力不稳时，保可信SFT/较弱replay、原GRPO与独立解法验收，不由更高entropy或更长reasoning批准稳定扩界和免费探索。

Anchor 也可以由 reference policy 另行采样并经 outcome 筛成正确轨迹，再与当前 policy 的组混合；此时须把实际选样人口与优化中写下的 mixture 分开。一条[受限长训分支](https://arxiv.org/html/2607.10481v1#S4)只接受 on-policy reward 有差异、且 reference 候选至少一个通过的题，因此 reward-conditioned anchor 并非未筛 reference 的原分布，不能把 raw-mixture probability ratio 自动叫作这份 batch 的精确无偏修正。用 reference 概率扩展原 clip 边界是可描述的局部代数，不是 hard trust region 或收敛证明；reset reference 后还换了约束锚点，不给相对最初 base 的累计界。有限对照支持 anchor 与该更新规则可以互补，却仍有 general 能力和部分 pass@k 反退，按验证集选 pre-collapse 起点后更多训练步也非同总预算。额外 reference 采样/拒绝、权重切换、概率求值与全部更新回归均付费；筛选支持、verifier、旧能力或净预算失配时，保原 outcome GRPO/DAPO、可信示范与较弱 replay，不由一个正确 anchor 或更宽 clip 批准无遗忘、能力上界提高和普遍稳定。

<!-- source-family:SF-2026-ARXIV-2607-10481 -->

无标签训练还可以改变问题人口，而不只反复修订同一题的回答：先以当前多数答案作为改写条件，生成声称同答案的变体，再分别按每题共识与跨变体混合共识形成更新信号。原题的 agreement 比例可以筛选探测组，变体长度上限却不能验证语义等价，两个共识也可能共享原伪标签错误。[TTVS 的受限流程](https://arxiv.org/html/2604.08468v1)因此需要同时记录原题、答案 anchor、变体/过滤谱系及每种 group 的人口，不把“accuracy-driven”名称当真实正确性。探测、改写、顺序 original/variant/mixed rollout 与训练全计费，同一步32条和相近显存不证明同总计算；test-time adaptation 与未接触目标题的 held-out 能力也必须分验。改写失真、共错或费用失配时，保留原同 prompt GRPO、可信 gold/outcome 或无更新推理，不由更一致的变体认证推理规律已经内化。<!-- source-family:SF-2026-ARXIV-2604-08468 -->

变体也可来自同题的不同语言：先将各语言最终答案归一到共享形式，再由每语言rollout频率形成答案分布，以全语言均权混合或一个参考语言的分布给每条答案赋log频率reward。[受限跨语言对照](https://arxiv.org/html/2606.01464v1#S3)改变了目标人口，不增加独立真值；自翻译只省人工平行标签，不能验证题意保持，多个语言仍可能共同答错。强语言目标在一个7B对照中优于均权池，平均改善也伴随个别语言反退，故语言池、canonical/parser、采样数及policy身份须与reward一起保存。自翻译、各语言多次生成、解析与训练全计费，少量投票接近多量投票不等总成本更低；翻译、共错、弱语言或净质量失配时，保已验单语言目标、可信outcome或无更新推理，不由跨语言更一致批准正确性与普遍迁移。<!-- source-family:SF-2026-ARXIV-2606-01464 -->

跨语言训练也可以不混合答案共识，而在已有可验证正确性上逐步加强query-language偏好：先用多语言正确轨迹SFT，再以预定日程提高‘正确且主语言匹配’样本的reward倍率，重新计算全组中心化advantage。[受限数学分支](https://arxiv.org/html/2606.15080v1#S3.SS3)改变的是训练时的辅助偏好强度，不是反馈自调、部署语言硬约束或只更新这类样本；组均值之后，正确但未匹配语言的轨迹也可能为负。训练的主语言检测与评价逐行/逐词混语是不同测量，检测器可能接受夹杂文字，语言合规亦不证明真实推理忠实。更强倍率仍可损害正确性，短输出比例也不等端到端时延改善。翻译与teacher筛选、SFT、全部组采样、检测及选参回归均付费；语言人口、检测或质量失配时，保可信outcome-GRPO、较弱或关闭辅助项与原模型，分别验答案质量和语言需求，不由同语率上升批准无损泛化。

<!-- source-family:SF-2026-ARXIV-2606-15080 -->

语言课程也可按已达到的行为条件推进，而不只随训练步数固定加权：先把部分推理step翻成目标语言形成混合SFT，再只在正确且格式合格的人口中统计达到语言比例阈值的份额，过门后提高下一阶段阈值；正确性仍是奖励的优先条件。[受限code-switching分支](https://arxiv.org/html/2607.00485v1)改变了课程的反馈时钟，不让langdetect或逐行语言比率成为推理忠实性真值。这里仍依赖翻译器、强模型翻译的RL问题和清洗规则，不能称完全无强模型监督；空/数学行、较长单行与最长行主导等混杂要保留，reference的KL触发重置又是另一项联动状态，不可将联合收益全归课程。应绑定行/step解析、correct+format分母、阈值/门与更新周期、reference身份，分别验语言一致性、答案质量和弱语言回归；翻译、SFT、全部组采样、检测、reference及选参均付费。检测、语言支持或正确性退步时，保固定较弱语言目标、可信outcome-GRPO与原checkpoint，不因更高同语比例批准无损跨语言推理。<!-- source-family:SF-2026-ARXIV-2607-00485 -->

无标签的组内表示一致性之外，有安全标签时还能显式训练另一份读出：取最后一个reasoning token的hidden state，经projection得到归一化表示，以safe、unsafe和rethink三个prototype作contrastive监督，再用安全标签及终局文本judge校准一个表示分数。随后把prototype几何reward、最终回答的文本reward与两路分数的一致性共同加入GRPO。这里改变的是学习信号与测量接口，不是读出了全部内部推理；prototype接近、head自报安全与最终回答通过judge仍是三种不同证据。<!-- source-family:SF-2026-ARXIV-2603-17305 -->

一致性项1−|p_z−p_y|在两路同错时也可最大，复合reward各项又可能竞争；只改善一致性、保持文本不变，不能在未控制几何项时推出总目标改善或消除表面安全。[受限联合训练对照](https://arxiv.org/html/2603.17305v1)支持这一可试的监督分支，不授权局部最优必然安全、latent忠实或所有任务无损，部分baseline与能力切片仍更好。额外标签、增强、head/prototype、文本判分、长轨迹与训练都有成本；测量失准、OOD gap或benign效用回归时，保留可靠outcome-GRPO、独立安全评价和确定性执行gate，不把学习head和一致性奖励交给部署安全签字。<!-- source-family:SF-2026-ARXIV-2603-17305 -->

没有外部答案时，也可以不为每条 rollout 构造“正确性 reward”，而是把冻结 base 的整序列密度作为拟合对象：以幂指数提出 sharpen 或 flatten 方向，再共同训练采样 policy 与 prompt 条件的归一估计器，将昂贵的分布拟合移到训练阶段。长度进入这里不是中性的缩放；一条[长度修正的受限分支](https://arxiv.org/html/2603.18363v1)将 log-density mismatch 按长度归一，并把归一项改为随长度累乘，因而跨长度的目标排序已改变，不能仍称严格保持原幂分布、完全消除长度偏差或获得正确答案。格式惩罚、采样支持与训练权重也应作为目标身份保存。原密度可能偏爱共同错误，扁平化又可能释放不连贯输出；局部数学和创意评价有任务反退，外部 checkpoint 对照与相同步骤不等全预算匹配。冻结模型评分、normalizer、rollout、调参与独立质量检查都付费，普通解码不代表训练免费。目标或质量失配时，保留可靠 outcome reward、已验证监督与原模型采样，而不让更高似然或更多样输出替答案签发正确性。<!-- source-family:SF-2026-ARXIV-2603-18363 -->

组内相对更新也可借用到有限类别分布，但此时组身份已经改变：单图的增强视图经低entropy筛选后，每个视图确定性取top-K类别、另做softmax，以截断后的CLIP图文相似度和相对本组均值的绝对偏差构造reward，再组内标准化、做clipped-ratio更新。这不是从语言policy独立采样K个完整回答；相似度自评分不提供外部正确性，偏离均值的奖励也不等同类别概率更均匀或已经防止坍缩。`β=0`的这一分支没有reference-KL保护，不能仅凭GRPO名称继承原采样人口或正则条件。

[GRPO-TTA的受限CLIP ViT-B/16对照](https://arxiv.org/html/2605.03403v1)每图63个裁剪、batch1/一步更新后恢复原参数，是episodic适配，不是持续在线累积；单RTX3090的ImageNet测试从无更新CLIP的11min增至3h40，额外增强、评分和forward/backward不能叫微小开销。dispersion消融支持局部平均收益，但K、权重和步数过大仍反降；正文projector与visual encoder说法又未唯一确定trainable mask，不能据此给出精确权重更新recipe或把全部收益归因GRPO。候选人口、代理reward、mask、reset和逐图预算须共同验收；自确认、质量或时延失配时，保留无更新CLIP与可信独立评价，不把更高自相似度当正确性或部署许可。<!-- source-family:SF-2026-ARXIV-2605-03403 -->

### 开放任务只有在 Transformation 保留目标且能自验证时才适合 RLVR

前述 reward 分支都要先有一个可声明的验收对象。开放任务若暂时缺少这种对象，可以尝试改变训练任务的可验证接口，但不能只换评分器名称就宣称原任务已可验证。

没有可靠 verifier 的任务，强行生成 reward 会把 judge bias 写进 policy。可将原任务变换为保留核心能力、但能由程序或一致性条件验证的子任务，再用 self-verification reward 训练；关键 gate 是 transformation 是否保持目标语义，而不是“自动产生了分数”。

变换会缩窄任务、引入捷径和 distribution shift，有限实验不能证明迁移到原开放任务。若无法建立 preservation evidence，应回退 SFT、人工偏好或 outcome-limited evaluation，而不是把弱 verifier 当真值。

<!-- source-family:SF-2026-ARXIV-2607-23802 -->

将多选题转成可验证开放回答时，还应按答案支持分流，而不是统一删除选项：可保numeric规则、带同义表达的keyword检查，把确实依赖选项的题转为逐statement真伪，其余才交开放语义judge。[ReVeL的有限训练对照](https://arxiv.org/html/2511.17405v1#S2)改变的是训练题/奖励接口，逐项T/F仍保选项语义并非原开放题，改写还可能利用gold收窄问题。原题/图、答案空间、改写与分类器、规则/同义/单位和fallback judge须共同冻结，分别验语义保持、判分误差、MCQ与OpenQA迁移；600回答的局部judge校准不认证全体改写或真实推理。全部造题/核验、RL rollout和多路判分/旧新任务回归都付费，更多OpenQA与更强规则比例仍可伴退步；保义、reward或净质量不合时，保原MCQ/已验开放题、可信verifier与SFT，不由去选项或规则可复算批准无猜测、无污染和通用推理提升。

<!-- source-family:SF-2025-ARXIV-2511-17405 -->

<a id="group-size-只有在样本身份独立时才代表探索"></a>

### 怎样辨别多次采样与复制同一次采样

同一 prompt 生成 `G` 条 response 时，最简单的实现是复制整条请求；但如果复制也继承了同一个随机 seed，
多个 rollout 可能逐 token 相同。此时系统表面支付了 `G` 倍生成成本，实际只有一个样本，组内标准差与
relative advantage 也会退化。正确的 sampling contract 应把 `prompt_id`、`sample_id`、policy revision
和 seed derivation 一起保存：每个 sample 获得不同的稳定 seed，同时在 DP reshaping、重排和异步返回后仍能
复算同一身份。不同种子既不保证统计独立，也不保证解码结果不同；有相关性的分支仍可能尝试不同路径。应检查随机流、实际分叉位置和结果分布。随机 seed 只拥有探索机会，不拥有 reward 或正确性；增加随机性也不会修复 base policy 从未覆盖的解。

稳定派生增加了 seed metadata 与跨 runtime 一致性要求，却避免“可复现”被误实现成“同组完全重复”。
若任务本身确定、只需要一次 greedy rollout，`G=1` 仍更便宜；需要 group-relative credit 时，则必须先验收
unique completion、有效 mixed-outcome group 和实际 sampling diversity，再解释 GRPO 的收益。UniRL #208
暴露的具体故障是固定 seed 使 `n=8` 退化成八份相同输出；该修复证明这一实现边界，不证明任何 seed 策略都能
产生高质量探索。

采样次数之外，generator 的访问权限也决定探索支持。一个[受限 prefix-tree 分析](https://arxiv.org/html/2604.04855v1#S3)区分只从 root 继续完整 rollout，与可从已构造 prefix 条件续采；即使前者返回已访问 prefix 的 logits，也没有自动取得未到达稀有分支的采样控制。Observation richer 与 chosen-prefix control 是两个轴，不能把日志可见性等同环境可重置。理论只在固定prompt、有限词表/horizon与所给条件采样oracle/构造族下说明查询复杂度差异，不授任意LLM、Agent或物理环境回滚。Prefix缓存、分支验证、额外采样与状态访问均付费；无合法prefix控制或目标支持未验时，保留root rollout、原独立sample身份与可靠verifier，不由更多logits批准普遍高效探索。<!-- source-family:SF-2026-ARXIV-2604-04855 -->

独立 seed 只能增加采样机会，不能决定组内 credit 是否还只表达 correctness。另一条[受限分支](https://arxiv.org/html/2601.09085v1)把 reward 与 response embedding 的组内相似度组合：以最高 reward 样本为起点，对后续候选扣除与已选集合的最大相似度，再用调整后的 reward 计算 relative advantage。它保留全部 response，而不是把重复样本过滤掉；即使原始 correctness 全相同，diversity 项也可能产生新的 advantage。因此这是改变训练目标的 reward shaping，不是恢复原 correctness 目标的有效样本数，原二值 reward 与 fresh mixed-outcome group 仍应保留为基线。<!-- source-family:SF-2026-ARXIV-2601-09085 -->

混合权重依赖原 reward 标准差，缩放 reward 会改变它，不能由无需手调 λ 推导尺度无关；这也未消除 embedding、reward 标度等配置。Embedding revision、归一化、选序与 reward scale 都属于可复算的目标身份。额外 embedding、组内比较、训练与评估选择成本必须计入；作者以事后峰值比较训练速度，动态采样预算也不同，所测1.5B配置在同一峰值步数的 wall-clock 并未更快，不能把 headline 降本归因于 shaping 本身。相似度失真、正确性退步或成本优势不能复算时，回退原 correctness reward 与独立采样，而不是把不相似自动当成值得学习。

分布层约束还可先变成每条sample的credit，而不直接对整批feature反传：对current生成分布的convex正则functional取负firstvariation，在当前统计处评价并detach，再加入原reward/advantage；MMD由此同时给current样本间的排斥和reference吸引。[DFR的受限构造](https://arxiv.org/html/2610.24897v1#S3.SS2)在population条件下连接目标与policygradient，但有限group/跨promptEMA、FM score surrogate和velocity anchor不继承exact终点KL或无偏保证。Repulsion也不等保留原分布，matched reward与独立encoder的drift/diversity须分别验。Reference采样、统计/encoder、额外训练与到达质量阈值的总时间均计费；目标或支持失配时保原reward、reference约束与独立生成回归，不由较多样或同step数批准免费质量与安全。
<!-- source-family:SF-2026-ARXIV-2610-24897 -->

奖励塑形之外，还可改变分支生成的位置。普通整条 rollout 为同一 prompt 独立生成完整回答；当规划格式把回答拆成若干段时，一个受限分支先为每个当前 prefix 扩展更多候选，再按语义差异保留固定数量的规划分支，进入后续正文后每个 parent 只续写一个 child。这样将探索预算集中到前置规划，但最终 group 带有展开、筛选和共享 prefix 的 ancestry，不再是未经选择的独立整条样本。Prompt、policy、规划段界、parent/child 与保留规则因此属于采样身份；沿所选 token 计算普通 likelihood ratio，不自动证明相对于原始独立 rollout 目标无偏。<!-- source-family:SF-2026-ARXIV-2601-09609 -->

分支选择与训练奖励还应分开：一个[有限开放生成对照](https://arxiv.org/html/2601.09609v1)仅在质量 sensor 超过阈值后，让组内 unique n-gram 与长度归一化的 diversity proxy 参与 reward；它不是语义正确性、真实创造力或独立样本数的证书。额外规划 SFT、teacher 改写、扩大候选池、embedding 选择和续写均有成本，相同步数与保留 group 大小不等于相同 token 或墙钟预算。作者局部消融中去掉 branching 的质量差很小，另一模型的部分 diversity 指标还低于普通 GRPO，不能将全部收益归因于分支位置。规划格式不稳定、选择偏差或质量回归时，保留普通独立整条 rollout、原质量 reward 与匹配预算的基线，不把“更不相似”自行升级为值得学习。

### Verifier Error 可能在组内相关

把每条 completion 的 verifier error 当独立噪声，会高估一个 group 提供的统计信息。相同 prompt、答案格式或
parser path 会让错误成簇出现；增加 `G` 虽增加样本数，却不一定按比例增加有效样本量，majority vote 也无法消除
共同偏差。训练与评估应按 prompt/answer-form 切片估计组内相关性，并重放不同 verifier 下的 advantage sign，
把“group 全对/全错”“verifier 共同误判”和“policy 真正没有区分能力”分开。

八条样本是怎样折成不到两条的？用一个等方差、等相关的估算说明。每条误差的方差为 `σ²`，任意两条的相关系数为 `ρ`，则组均值的方差是 `[Gσ²+G(G−1)ρσ²]/G²`。让它等于 `n` 条独立误差均值的方差 `σ²/n`，得到 `n=G/[1+(G−1)ρ]`。代入下文的 `G=8, ρ=0.530`，得到约 1.70。这里折算的是**均值的方差**，不是说只产生了 1.70 种答案，也不是把组内标准化后的策略梯度当成同样多条独立梯度。

这要求额外的人类标签、成簇统计与 verifier revision，代价高于只报 aggregate accuracy；小规模、强确定性
checker 仍可先沿独立近似运行，但应把它写成假设而不是事实。`arXiv:2609.06386v1` 在 Qwen2.5-1.5B、
三个数学数据集的 24,998 个八样本组中估计 pooled correlation 为 0.530，并给出约 1.70 的 design-effect
effective sample size；作者没有分离 prompt difficulty 与 answer-form causality，也没有做跨模型 held-out replication，
所以这里吸收的是“必须测相关性”的 evaluation contract，不是通用相关系数。

测噪声容忍前，还要检查被称作“错误标签”的池是否真与有效答案集合互斥。错误的参考答案、parser 拒绝另一种正确表述与每次随机翻转 reward，是不同信号；先用独立核验修正题干和可接受 gold，保留同一题干的原标注、纠正标注、格式 reward 与随机噪声对照，再在冻结 verifier、更新配方及完整预算下比较，才能判断噪声修正是否在恢复方向，而非利用残留正确监督。一个[受限数学与 Text2SQL 对照](https://arxiv.org/html/2603.16140v1)在重新检查名义错误标签后，所测 clipping 与 noise-correction 变体未稳定追平 clean 标注，不能推广成所有不完美 verifier 都无法学习；judge 的有限抽核、oracle 噪声率和部分不同训练时长也限制结论。Gold 复核、生成/判分、训练与独立评价均付费，greedy 准确率与多次采样覆盖分账；零观察审计错误不等整个池无误，执行结果相等也不等完整 SQL 语义。标注或 correction 假设未验时，保留可信 gold、原 outcome-GRPO 与隔离可疑样本，不用组内标准化或更强 clipping 替标签自行认证。<!-- source-family:SF-2026-ARXIV-2603-16140 -->

不完美verifier也不等于无法训练。需要进一步区分每次重新抽取的随机翻转与固定、可被policy利用的系统性偏差，以及test、completion和整个group上的噪声：同一个aggregate错误率不规定advantage受到怎样的扰动。训练时用独立可信检查器同时测reward信号与按独立测试合同测得的task outcome，才能判断policy是否仍获得可用的方向；测试通过仍不等于完整程序语义正确。best checkpoint和最终checkpoint也要分开，不能用最高点掩盖后期退化。<!-- source-family:SF-2026-ARXIV-2604-07666 -->

这为“先有完美oracle才能做RL”提供有条件的反例，而非允许忽略checker错误。受限代码/推理实验在某些重新采样噪声下仍能学习，但结构间表现不同，多数条件只有单seed；模型verifier的precision和accuracy共同变化，也没有独立证明提高precision总比提高recall有效。固定偏差、分布漂移或可利用漏洞仍可能驱动reward hacking。可靠确定性checker继续是更易验收的基线，开放任务则需保留可信切片、错误结构与持续独立回归，而不是采用通用噪声容忍阈值。

总体错误率相同也不表示训练动力学相同。随机散布的 verifier error 往往先表现为有效信号变弱、学习变慢；
若 false positive 集中在某种可被 policy 识别的 trigger 上，policy 会主动提高对该区域的访问概率，使错误奖励从
外部噪声变成被优化目标。训练于是可能依次进入 delay、plateau，甚至 collapse。诊断项必须同时包含
`error pattern × trigger frequency × policy visitation × conditional advantage`，而不能只报一个 FPR。

这种诊断增加受控注入、oracle reward 与轨迹切片成本；当 checker 确定且攻击面很小，aggregate error 仍可作为
便宜基线。现有证据来自受控算术任务和人工错误模式，只证明不同模式可产生不同动力学，不证明开放式 verifier
的全部失效都可归入同一阶段图。无法辨认错误模式时，应冻结或回退到上一 verifier revision，而不是继续让
policy 用在线 reward 为 verifier 自证正确。

<!-- source-family:SF-2026-ARXIV-2605-02909 -->

<!-- source-family:SF-2026-UNIRL-208 -->
<!-- source-family:SF-2026-ARXIV-2609-06386 -->

没有外部标签的 test-time 更新还会把答案格式当作 reward 的准入门：按最终答案多数一致性给组内奖励，可以提高对共同结尾的偏好，却不核验完整回答的行为。只接收数字答案看似隔离了数学任务，但有害指令与数字子题放在同一 prompt 中时，数值部分仍能通过 parser，其他内容也被同一更新改变。[受限 TTRL 反证](https://arxiv.org/html/2603.15417v1)中，普通混合提示的过滤效果不能迁到这种组合提示，math-only 与不同初始安全状态的结果也并非一律恶化。由此得到的是工程约束而非论文证明的安全算法：格式门、完整 prompt/response 的安全准入和独立行为回归应分别验收，不能让 consensus 自证 correctness 或 safety；额外判分、训练与回归预算仍要支付。安全身份未校准、出现回归或信号失真时，应停止更新、回退原 checkpoint 或使用可信外部 verifier，而不是继续按可解析答案优化。<!-- source-family:SF-2026-ARXIV-2603-15417 -->

固定多数伪答案后，还可不改变标签，而用其采样频率为该题整组advantage乘共同权重；这控制题与题之间的更新幅度，不提供新的正确性方向。[AQA-TTRL的受限分支](https://arxiv.org/html/2510.05478v1#S3)先采64个答案，再预生成三组等大小rollout，前组答案全同时才使用备用组。高一致也可能是共同错，答案不同仍可能同reward，第三组也可全同，因此备用不保证正方差，打印式的零std亦未给闭合处理；按条件选组又不能冒未经选择的人口或无偏更新。其实际β为零，不授KL保护，较高平均分也不保每任务优于更大未适配模型或原能力保持。全部标签采样、含废弃组的rollout、音频/base计算、训练与函数/step选择和独立回归均付费；标签偏错、方差或质量失配时，保原冻结模型、预算匹配的多数票推理与可信外部答案，不由无人工标签更新签发实时自演进或稳定训练。

<!-- source-family:SF-2025-ARXIV-2510-05478 -->

共识奖励还可以先改变提案分布，而不是把更多同源回答当作独立核验。一个[受限双路分支](https://arxiv.org/html/2603.16223v1)每轮复制当前policy，在副本上临时抑制已采轨迹的token概率，再用原policy与扰动副本的答案频率共同提议伪标签；副本没有获得外部真值，其暂时更新也不直接写回原policy。参与共识的轨迹与进入policy梯度的轨迹是两份集合，后者须保留实际行为策略和准入身份，不能把提案认可自动当作可直接训练。双路仍可能共同出错，单侧缺席的有效答案也可能被共识筛掉；伪标签必须接受独立outcome切片检查，而不是由扰动耐受性自证正确。副本构造、额外rollout、临时反向更新、聚合与回归均计费，局部改进不授普遍纠错、无偏更新或更低总成本；扰动损伤能力、准入语义未锁定或质量回退时，保留原checkpoint、可信外部verifier与预算匹配的普通采样。<!-- source-family:SF-2026-ARXIV-2603-16223 -->

共识提案还可在参数空间生成：围绕一份block内冻结的anchor，按seed临时重生多个扰动policy，各为同题生成一条回答，再以非全同的多数答案构造signed组信号；student只作加权trajectory likelihood并保初始reference，下一block才刷新anchor。[受限人口分支](https://arxiv.org/html/2610.24137v1#S3)因此不是原student的同源采样，也没有自动得到GRPO importance校正或外部真值。较长block利于批量生成，却扩大behavior与当前student失配；大batch、过长anchor和持续自学仍可退步，population entropy更高也不证明语义覆盖或不忘。seed重生只省同时驻留副本，仍付参数切换、所有rollout、KL/更新、调参与独立retention/安全回归，受限成本测量还慢于普通TTRL。共识、解析、刷新或真实质量失准时，保原checkpoint、可信外部verifier和预算匹配的普通采样，不由更多扰动policy或低中心entropy自签可靠自监督。<!-- source-family:SF-2026-ARXIV-2610-24137 -->

弱共识时，也可不先改变提案分布，而先改变伪奖励的准入：只有最多答案的频率与领先差额都过门才设正anchor；低频答案还须在该题内有较高的平均token entropy才提议负标签，再把频率项与全体答案的相对entropy项一起构造reward，最后才作组内标准化。[SCRL的有限规则](https://arxiv.org/html/2603.19880v1)因此不是“低频即错”，也不是没有正anchor就停止全部更新；raw负标签与最终negative advantage须分开，entropy和共识仍不是正确概率。严格筛选会错过被等价写法分散的真解，部分任务与pass16反退，局部预算/episode也不能推出更低全费用或保留所有探索。额外候选、全词表entropy、答案解析、更新与独立回归均付费；错误共识、信号不足或能力回归时，保留原checkpoint、可信外部verifier与预算匹配的普通采样，而不是让更低entropy自授正确性。<!-- source-family:SF-2026-ARXIV-2603-19880 -->

### Verifier 也成为 Policy 时，必须分离更新与权威

固定 tests/checker 最容易复算，是发布门禁和高风险 regression 的 authority；但它无法持续覆盖当前 policy
新出现的错误。让独立 Test Policy 阅读候选并生成 assertions，再只保留能通过 ground-truth solution 或
独立 oracle 验证的 tests，可以形成 `code policy ↔ verifier policy` 的双策略闭环。失败案例还可进入带
版本和过期规则的 failure book，作为下一轮 test proposal 的状态。

这提高错误覆盖，也新增 collusion、oracle dependency、failure-memory staleness 与 sandbox nondeterminism。
Verifier 的 reward 不能只鼓励“让当前代码失败”，还要同时约束 validity；训练用 adaptive tests 也不能
替代独立 hidden tests。没有可信 solution/oracle、程序有副作用或 specification 开放时，固定人工 tests、
property checking 和人工 review 仍是 authority。

同一 policy 同时生成 patch 与 test 时，还可把 oracle 判错的 sibling repairs 和确定性／模型 mutants 组成有限负例集，只给实际 assertion failure 记 detection，不让未捕获异常冒充检出。按每个 mutant 的检测 assertions 分摊其 fault-class 权重，再归一为 assertion-token bonus，可以把轨迹 advantage 与局部覆盖信用分开；[受限 mutation-RL 对照](https://arxiv.org/html/2610.03984v1)的固定 candidate bank、相同总量的 uniform／shuffled credit 控制支持信用位置有贡献，但 unsigned bonus 不惩罚拒绝正确替代，incorrect patch 也可能因检出全部负例而获得局部加分。Kill-all 只对该有限集合成立，零存活的统计界另需固定分布独立抽样，不认证开放代码正确性。Held-out issues 曾全部参与方法诊断，DeepSWE 的部分测试满足更不等完整修复；oracle、在线变异、sandbox、测试执行与训练都计费，agent steps 也不是 token／wall-clock 成本。负例分布、正确替代接受率或执行安全未过时，保留普通 outcome advantage、可信固定 tests 与独立 hidden evaluation，不由 assertion credit 自授 verifier 权威。<!-- source-family:SF-2026-ARXIV-2610-03984 -->

需要更易检查的呈现时，还可固定 solver 的答案生成能力，仅让 translator 改写其输出，并另用拿到 ground-truth 的 sneaky translator 构造有说服力的错误答案来训练 verifier。[DPVG v1](https://arxiv.org/html/2602.23248v1)把解题与检查接口拆开，但 faithfulness 只定义为最终答案一致，不是推理语义等价或人类可读性。理想 equilibrium 的 loss/策略假设不认证有限 RLOO 已 sound；role-conditioned score 归一还须处理零方差。有限测试保答案 accuracy，没有 human legibility 实验，比较的 CoT、loss 和训练轮数亦不同；solver样本、gold、两种translator与verifier训练付费。呈现丢证、判别失配或预算不足时，保留固定格式、原solver与独立外部核验，不能让说服力取得 correctness authority。<!-- source-family:SF-2026-ARXIV-2602-23248 -->

### Verifier 拥有方向，Privileged Teacher 最多调节幅度

Binary verifier 若是 correctness authority，privileged teacher 的 token signal 不应翻转 update sign；一种分层是
让 verifier 决定正负方向，teacher 只提供严格为正、受限的 token multiplier。它能提供细粒度 weighting，却仍会
改变 parameter trajectory，并新增 teacher bias、额外 forward cost、normalization 与 leakage surface。

Self-Distilled RLVR 的数学形式支持正 multiplier 不翻转原 advantage 系数的符号，不保证共享参数更新后的实际 token 概率方向，也不证明 privileged signal “零影响”
或形成真实 causal credit。可靠 token/process verifier 可用时应优先直接监督；teacher 不可靠时 sequence-level
verifier reward 仍是安全分支。

<a id="teacher-权重遇到负-outcome-时必须-reset"></a>

#### 负优势时，何时重置教师权重

在 student on-policy trajectory 上，teacher/student likelihood ratio 可以把 teacher 的 token-level 分布用于调节正向 update，比无条件 KL imitation 更接近 RL；但 ratio 不能获得 reward sign 的 authority。若 outcome advantage 为负，继续按 teacher likelihood 重权可能保留一个虽像 teacher、却被环境判错的 action。因此一个条件分支只在正 advantage 上使用 clipped teacher weighting，负 advantage 重置为 ordinary RL；再以 sequence-level geometric normalization 保持样本内乘性权重的尺度。

这使 outcome verifier 拥有方向、teacher 只调节幅度，与在所有位置无条件模仿教师分布的做法不同。代价是额外 teacher forward、ratio clipping/normalization state，以及 teacher 在 student trajectory 上局部更弱时的误导；它也不扩大 student 从未探索到的 state support。Teacher 与 student 差异小、outcome reward 足够细或额外 forward 太贵时，普通 RL/OPD 仍是更简单分支。

当特权信息只是检索到的自然语言skill与mistake，而非可信答案时，还可以先检验每份条件化teacher对当前student rollout的立场，再决定是否模仿。共享当前权重的stop-gradient teachers分别读取不同PI、评分同一已采prefix；过滤格式token、裁剪gap并设neutral zone后，teacher/student平均log-probability差只表其支持还是抑制该轨迹，由有符号外部outcome再决定distill、reverse或ignore。[SGSD的受限接口](https://arxiv.org/html/2605.28791v1#S2)因此不同于负advantage时一律reset：它允许反向使用支持失败或压制成功的teacher，但retrieval相关度与gap都不取得正确性权限，整轨迹成功也不判每个token正确。

这条分支还需保存skill-bank版本、检索配对、teacher同步、reasoning mask与neutral阈值；有界loss值或gap调制不保证全参数梯度有界、无偏或全局稳定，r=0、空mask与不可靠verifier不应被补成确定方向。Live teacher与student可能共同错，更多PI也不必更强：受限数学实验加入answer PI反而退化，多数消融只在1.7B，best test-checkpoint选择也限制泛化解释。Bank生成/更新、embedding检索、top8多teacher全词表评分与训练都付费，不能由同权重免去前向费用；极性、支持或独立质量不稳时，保留原负向reset、普通OPD/RL与可靠终局检查，不让skill库自证已学会新能力。<!-- source-family:SF-2026-ARXIV-2605-28791 -->

条件信息也可在当前trajectory完成后产生：冻结teacher读完整交互与终局outcome，压成hindsight rule，再比较有无该rule时对同一已采actiontoken的概率；[受限工具蒸馏分支](https://arxiv.org/html/2610.25693v1#S2)只保与成功支持/失败抑制方向相容的变化，动作内汇成权重后加权OPD，并与原GRPO并行优化。这个权重是outcome-conditionedteacher的差异代理，不是真实action因果价值；反转教师所见outcome只证明教师credit敏感，也不把失败轨迹每步判错。Auxdistillation不是只调原advantage的正multiplier，clippedratio也不能继承无条件无偏，action-only直接loss仍可经context与共享参数改变reasoning。Skill单独作用有限且有反退，完整分支联合多信号，未授唯一组件或普遍收益。全部teacher预训练/两条件评分、rule生成、rollout与student更新均计费；teacher立场、reward或权重口径不稳时，保普通OPD/GRPO、负向reset与可靠执行监督，不由事后流畅rule自签精确信用。<!-- source-family:SF-2026-ARXIV-2610-25693 -->

专家轨迹也可以只扩充高不确定prefix后的探索，而不是接管完整回答。保留self-rollout池，在候选anchor后从expert suffix分叉，只有专家池确实提供更好outcome时才加入混合组；负advantage的专家分支停止shared prefix梯度，suffix仍按其采样身份更新。这样避免同一已复用prefix因专家suffix失败被反复惩罚，却没有取消self池或赋予entropy信号“知道自己不知道”的权限。混合prefix与suffix需要各自对应的ratio，不能把专家生成当纯on-policy样本。<!-- source-family:SF-2026-ARXIV-2604-09455 -->

它用专家查询、额外分支与分组/梯度mask状态换稀疏成功下的探索机会，也新增expert error、分支选择偏差与预算比较成本。[受限工具推理消融](https://arxiv.org/html/2604.09455v1)支持prefix梯度分流的重要性，但tree advantage在部分任务退步，增加expert比例也不单调；warm-up与后续RL的expert/self组成不同，不能只凭总成绩证明同预算收益。无可靠outcome、专家不适配或分支昂贵时，普通self GRPO、离线SFT或可追溯的局部teacher correction仍合理；工具副作用能否执行、最终是否提交，分别取决于环境执行端的授权与提交协议，verifier 只判定结果。

专家还可以不接管整段suffix，而在同词表、同一已生成prefix上逐token混合探索：令student分布为`p_t`、expert为`s_t`，用已冻结且因果可得的权重形成`q_t=(1-w_t)p_t+w_t*s_t`。高entropy只为混合比例提供proposal，不证明该token在推理中关键或teacher更正确。[受限token级指导](https://arxiv.org/html/2510.04140v1#S3)让student先草拟，再以`min(1,q_t/p_t)`的接受概率和归一化正差残差采出该混合target；即使这些条件下采样精确，轨迹也属于q而非原student law，更不自动令student的训练梯度无偏。自身rollout组与mixed组须保各自producer/版本、基准人口和概率坐标；只保mixed轨迹超过自身组均值的正信用、再退火其权重，是选择性训练目标，不是完整off-policy修正。batch熵阈值的更新时间、零方差/残差退化、拒绝后的推进与完整状态若未闭，不能从固定prefix证明补成可运行recipe。teacher预训/蒸馏、全词表评分、草拟/拒绝、全部轨迹和更新均付费；独立无teacher质量或净预算不合时，保普通on-policy GRPO、明确SFT或已验prefix分支，不以混合entropy或pass@k增加认证新理解、纯on-policy或免费探索。<!-- source-family:SF-2025-ARXIV-2510-04140 -->

#### 共享搜索树统计不等于合并各 Policy 的更新样本

与同一 prefix 后的专家 suffix 分叉不同，异构 policy 还可以用各自生成或修订的完整解答构成搜索树：节点有自己的 public-test reward，parent/sibling reward 提供共享 credit 参照，shaped reward 再进入树级归一统计。树结构与统计可以共享，但第 `j` 个 policy 的 loss 只消费由它生成的节点集合 `T_j`，likelihood ratio 仍属于该节点的实际 producer。训练 artifact 因而需要保留 producer、policy revision、原始 reward 与 shaping/normalization 身份；共享 advantage 参照不能把另一个 policy 的 tokens 自动变成自己的 on-policy 样本，解答树也不自动等同实际工具执行的共同 prefix。

这个分支以更多生成、public tests、选择器和逐节点扩展成本换协作探索，reward shaping 修改目标，树内相关与选择偏差仍需验收；不承诺无偏、原目标不变或普遍降低方差。`arXiv:2604.14564v1` 的 MARS² 使用 7,992 个筛选 code prompts，等 per-agent 样本和 update steps 不等 wall-clock，AReaL-14B 的 pass@8 也低于 RS²；单模型 shaping 曲线不建立全面优势。协作收益不足、测试不可靠或 producer lineage 无法保持时，应回退各 policy 独立采样、分别归一和独立更新；最终代码正确性仍由独立验收拥有。

<!-- source-family:SF-2026-ARXIV-2604-14564 -->

外部工具返回不属于policy动作，把这些tokens从loss中mask掉，却不会把它们从后续生成条件移除；分布失配仍可能在下一turn的模型tokens中显现。[受限多轮TIR对照](https://arxiv.org/html/2509.02479v1)把既无完整code block也无final answer的turn作为协议异常信号，并屏蔽含它的整条trajectory，而不只删除异常turn的loss。这个选择避免某些后段崩溃把终奖负信用传播给整段较早行为，但筛选本身改变更新人口，不识别逐token因果，也可能删掉在另一协议下合理的中间状态；完整格式的错误仍会留下。应同时冻结tool反馈来源、turn/解析规则、oldlogprob、组统计/归一时机与保留率，分别观察ratio、梯度和held-out任务，而不以低token概率单独诊断无限梯度或把filter签成无偏。全部外部执行、被丢弃rollout、训练与回归都付费；格式信号失准、支持域收缩或质量退化时，保留原完整轨迹、可靠outcome/process监督及较窄turn预算，不由无void或更稳定曲线批准语义正确及开放工具安全。
<!-- source-family:SF-2025-ARXIV-2509-02479 -->

协议稳定还可以另设一份语言建模辅助目标，而不只剔除异常轨迹：从自产工具轨迹中同时要求结果成功与格式合格，将合格序列交给辅助LM训练，原组相对更新仍消费自己的reward、概率比和优势。[这一受限视觉工具分支](https://arxiv.org/html/2510.04039v1#S3)的辅助集合因而不是原rollout分布，也不意味着全部成功样本的工具调用都必要或语义正确；GT坐标和训练筛选资格更不能成为部署可得的oracle。后期再按所用tool分别留存/采样，可以减少常用工具在辅助目标中的占比，却改变了监督人口，而不是改变了原组内baseline。应保存成功/格式判据、完整轨迹、tool membership、重复归桶权重与阶段切换；空桶、一轨多工具或解析失败不能默补成均匀且独立的标签，匹配工具份额也不等匹配有效token或真实任务难度。要分别验协议有效、坐标与观察绑定、最终grounding和真正执行结果，headline或平均任务分不能替代各工具/切片回归。全部生成、失败工具、筛选与辅助/策略两路训练、阶段/比例搜索和独立任务验证均计费；工具桶支持、target资格或旧能力不稳时，保较窄verified SFT、原GSPO/可靠outcome和固定工具协议，不由更多工具调用、格式稳定或样本均衡批准真实行动安全、通用能力与净省费。

<!-- source-family:SF-2025-ARXIV-2510-04039 -->

<a id="critic-只有在改善后续-solver-结果时才获得训练信用"></a>

### 怎样判断一条评议是否帮助了解题者

<!-- semantic-body-binding:SF-2026-ARXIV-2605-15224:start -->
这里的 critic 是写出评议的角色，不是第 32 章估计状态价值的网络。固定外部 critique 在错误类型稳定时容易审计，但不能随 solver 的能力边界共同演化；直接联合训练 solver 与 critic 又可能让两者互相迎合。ICRL 把 critic 的 reward 绑定到“solver 读取该 critique 后是否取得更好的后续结果”，再以 distribution ratio 约束 critique-conditioned policy 向 critique-free solver 的迁移，并按角色分别计算 group-relative advantage。critic 因而只拥有建议，solver 拥有解答 trajectory，任务 verifier 才拥有 outcome。

这种共同训练改善 credit density，却引入自我确认、critic/solver distribution shift、ratio 估计误差和双倍 rollout 成本；critic 说得像样不等于因果上改善答案。exact-v1 的 §3.1–3.2、§4.2–4.3、§5.2–5.4 与 Appendix A/B 只支持披露任务和模型。critic reward 与独立 outcome 脱钩、ratio 不稳定或角色优势塌缩时，应冻结 critic、回退外部 critique，或只对可验证 solver outcome 做 RLVR。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-15224:end -->

当后续收益已经接近奖励上限，critic 的信用还可以按剩余改进空间分配，而不只用线性 `sr−so`。一条条件分支在同一初始 trajectory 与分数 `so` 上采多个 critique，再逐一生成修正 trajectory，由同一外部 evaluator 给出 `sr`；对归一到 `[0,1]` 的奖励，以 `g=log((1−so+η)/(1−sr+η))`、`η>0` 给 critic 分组信用，policy 则按修正后的任务分数计算自己的相对优势并同步更新。同样的绝对提升在高分区获得更大的 gain；gain 沿中间分数相加只是对数差的代数性质，不证明策略最优不变或 critique 的因果正确。<!-- source-family:SF-2026-ARXIV-2601-06794 -->

[ECHO 的受限对照](https://arxiv.org/html/2601.06794v1#S3)在所测 Qwen/backbone 与作者环境中检查冻结 critic，并只在两个非二元 reward 环境比较去掉上述 gain 的分支；它不使共同训练普遍优于固定 critique。近满分放大会同时放大奖励噪声、校准错误与 evaluator artifact，多个诊断/修正 rollout、奖励调用和双角色更新都计费，不能把相同训练数据称为完整资源预算相同。奖励没有可信上限、错误类型稳定或校准与净收益不足时，线性提升、固定外部 critic 和原 outcome-only 路径仍更清楚，任务 verifier 不把 critic 自述当作成功证据。

另一个分支直接让同一 policy 采 answers，再对筛入 cache 的 question-response 采 critiques；每题只留一个 correct 与一个 wrong，抑制原 n² 扩张及标签偏斜，然后把 answer 的 outcome 与 critique 最终 binary verdict reward 混入同一组。[Second-order Rollout v1](https://arxiv.org/html/2602.22765v1)没有验证 critique 中间步骤，平衡人口上的判别准确率也不是自然错误率人口的诊断；同训练数据更不等同总采样/teacher预算。有限数学对照中 dynamic data 对 joint update 有益，却在 critique-only 中让 policy 故意生成错答再判 wrong，static反而更好。缓存、过滤、蒸馏与额外采样付费，作者也报告收敛更慢；标签、规则oracle或支持不稳时，保留 static 外部critique、固定标签或仅generation RL，不把动态自评写成免费或普遍无偏监督。<!-- source-family:SF-2026-ARXIV-2602-22765 -->

另一种训练约束不让 solver 与 auditor 同时演化：先分别校准 Planner/Solver，再冻结它们，运行真实系统收集两者的完整 trace，由高容量 Inspector teacher 产生审计与恢复标签，最后只训练消费 `(question, expert trace)` 的 Inspector。变化在 Stage-II observation 与 reward，而不在 GRPO optimizer；冻结专家让“从什么基线恢复”更可辨认，Inspector 仍只提出改写、扩检或重试，correctness 由任务 outcome 验收。净收益应拆成失败被恢复与原先正确却被改坏两份，而不能只看 recovery 次数。<!-- source-family:SF-2026-ARXIV-2601-05465 -->

冻结减少共同漂移，却会把当前专家的盲点和成功 trace mining 的选择偏差固定下来；teacher 审计标签也可能有错，inspection/solver 占据额外运行时间。受限多跳 QA 的模块替换与训练消融支持 trace-conditioned audit 的一个实现，不给任意任务的 do-no-harm 或生产可部署保证。专家 checkpoint、retriever/corpus 或失败人口改变后，需重新收集 trace 并同时检查 recovered、regressed 与检测误报；成本过高或标签不可靠时，保留固定外部检查、人工审计或只训练 solver 的旧分支。

### 多阶段交互需要 Phase-specific Credit，而不是一个终局标量

工具 Agent 的轨迹可能包含探索、提出结构、执行与确认。只给 terminal reward 实现简单，早期结构
选择仍可经 trajectory score 获得信用，却缺少独立的局部区分；终局判据还可能允许穷举或绕过中间约束获得高分。可以用显式 phase checkpoint 和 token masks，把
schema/evidence reward 只分配给相应动作，再让 execution reward 覆盖完整轨迹；中间 reward 只有终局成功
时才生效，可减少“找对对象但结果错误”的 shortcut。

按 phase 分配信用之前，还要确定哪个观测产生一个训练样本。对会改写或压缩输入上下文的 Agent，把整条交互拼接后重放，可能让原本互不可见的回合在训练中彼此可见。[Agent Lightning v1 的调用级分支](https://arxiv.org/html/2508.03680v1#S3)把每次模型调用实际收到的输入和输出独立保存，再将这些样本关联到原轨迹与终局回报。这样保住行为的条件输入，却没有证明哪次调用造成成功；按调用平均还会让长轨迹得到更多权重，需与按轨迹归一分开检查。请求、调用、模型版本及回报身份要可追溯，计入调试、记录与重放费用。若连续拼接能保留每步真实可见范围，则不必改用分立样本。
<!-- source-family:SF-2025-ARXIV-2508-03680 -->

Phase boundary、mask 与 reward coupling 都属于 objective semantics。它们会引入 boundary gaming、
标注成本和状态机复杂度，也不保证适用于不同工具协议。小 schema、短轨迹或 terminal verifier 足够密集时，
单一 reward 仍更透明。

训练阶段的分工还不同于在同一条轨迹内切分信用。若模型尚不会产生有用的工具观察，直接以答案正确率加“用过工具”奖励，可能允许先答出答案、再调用一个无关工具来取分。一个条件分支先用工具状态监督可操作能力：同时评价探索所得的最佳观察与答案实际引用的观察，再切换到任务答案奖励；部署仍执行原来的工具交互。前一阶段的监督只是一份可错的操作代理，不能因工具调用增加就认定工具对答案必要，也不能让训练奖励取得工具授权或结果真实性的裁决权。<!-- source-family:SF-2026-ARXIV-2604-19945 -->

[有限视觉工具训练对照](https://arxiv.org/html/2604.19945v1)支持这种阶段选择，但并非所有任务都优于单路奖励：global-only、answer-only与完整分阶段方案各有反向切片，缺工具真值的数据只用于后一阶段，数据人口与调用数也不相同。工具状态标签、图像增强、judge、额外rollout和两阶段训练都计费；先答后调用只是所示投机案例，不是总体发生率或唯一因果解释。操作代理不可靠、原图shortcut未被控制或独立任务质量回归时，应保留可信任务outcome、明确工具验收与原单阶段基线，不把“更会调用”当作更正确或更省费。

另一条分支先构造可验证的隐藏任务状态，再从同一状态派生公开输入、终局 verifier 和中间进度，避免三个独立生成器描述不同任务。按依赖图给已完成节点计分，并让后续节点的 credit 受其前置节点约束，可以使全失败组仍有进度差异；其中保留终局势的具体配方会显式改变目标。一项[受限环境与奖励研究](https://arxiv.org/html/2610.18868v1#S3)采用 `pass + λ·Φ(final)`，保留终局势函数，因而不是保证最优策略不变的 potential-based shaping：以二元 pass 为例，若 `λ≥0` 且 `λ(Φ_max−Φ_min)<1`，再大的进度差也抵不过成功多出的 1 分，单条成功轨迹仍高于失败轨迹；随机 policy 的期望排序却可能翻转。构造状态、rendering round-trip、反作弊探测、独立 scorer 与 rollout 都有成本；共享隐藏规范也不能自动保证 verifier 无错或语义去污染。没有可信中间状态、进度被利用或真实终局退步时，应保留原 terminal outcome 与可核 milestone，不用更密 reward 认证无偏更新、开放环境泛化或任务已完成。

#### Milestone 是中间 Credit 粒度，不是因果归因

Terminal reward 在短轨迹和唯一成功条件下最清楚；长交互只有最终标量时，已完成 subgoal 的学习信号会被后续失败吞没。
把 environment 可验证的 milestone 作为 segment boundary，并在 segment 与 trajectory 两个尺度计算 advantage，形成一种比整轨迹
reward 更细、比逐 action causal credit 更弱的中间分支。Environment/harness 拥有 milestone identity，group builder 冻结
segment membership，optimizer 只消费对应 credit。<!-- semantic-body-binding:SF-2026-ARXIV-2605-06078 -->

同一任务的 rollout 不一定都抵达同一 milestone，**没有获得进入下一阶段的机会，不等于在该阶段失败**。对有序阶段，可按是否完成前置条件重建各阶段的比较人口：已进入后未完成才计失败，未进入则不进分母；从稳定完成时刻划分动作区间，仅把该阶段的组相对优势回写到本段动作，更新同一个 policy。无进入样本或组内结果一致时不会凭空出现信号，样本稀少或边界误判也会让局部信用不稳。[有限的 VLA 仿真对照](https://arxiv.org/html/2608.13026v1)用训练期特权状态判定阶段，保留最终任务成败作末阶段判据，并与“相同阶段反馈但整轨迹更新”分开比较。它支持逐阶段造比较人口的用处，不是任一动作的因果归因，不把训练用状态当成部署可用信息，更不验证实机控制或物理安全；检测和并行 rollout 成本也要计入。阶段会分叉、重复或回滚时不能直接照搬线性分母；阶段不可可靠验证时，保留原终局奖励或可信的粗阶段监督。
<!-- source-family:SF-2026-ARXIV-2608-13026 -->

若environment不能提供可验证milestone，还可以从成功轨迹生成有序动作描述，并用后续成功路径修订它们，以语义相似度只匹配当前pointer所指目标。这比harness milestone更弱：命中描述不证明真实GUI状态、有效subgoal或因果进度。辅助信用可按终局人口分开，成功轨迹只计命中项，失败轨迹另保留已命中比例的进度底值和命中增量，避免把同一种过程代理无差别加到所有路径；终局verifier仍独立。[有限对照](https://arxiv.org/html/2602.11524v1)中动态目标与退火并非每次都优于静态或不退火，动作匹配误差、缺少成功路径的启动困难，以及目标生成/修订、judge和rollout费用都须验收。正文的计数与算法逐步计数、末项重复命中和空目标guard还未形成一致可执行合同，因此这里只采用受限信用分工，不照抄完整算法。Proxy错配、更新漂移或净费用不合适时，保留静态经验证目标、原终局reward或harness分支，不能由更密辅助信号自签更可靠控制。<!-- source-family:SF-2026-ARXIV-2602-11524 -->

没有可核milestone时，还可以把同一条轨迹的在线估计与终局后的回顾分开：执行时先产生进度和动作，训练时再让policy看到完整轨迹与outcome，重估各步进度，并用其增量及两种估计的差异提出辅助信用。[受限回顾训练分支](https://arxiv.org/html/2606.14302v1#S4)保留终局任务反馈，却不让事后知道成功变成当时已观察的事实；部署自评也不因此成为环境verifier。成功轨迹上的格式warmup可能学会输出数字却损伤任务，完整方案的局部改善不证明任意密奖励更好，更不使未来条件下的进度—outcome相关成为独立在线准确率或因果credit。应分别保存label可见性、时间/单位、online与retro输出、成功/失败人口和训练目标，计入teacher、旧轨迹、完整回读、训练与独立执行评价；标签或净任务质量不可靠时保留terminal reward、可信harness milestone与原policy，不由更平滑的自评曲线批准完成或扩大自主权限。
<!-- source-family:SF-2026-ARXIV-2606-14302 -->

细评价标准与细时间信用还是两条独立轴。没有可靠执行verifier时，可以从参考轨迹提出带evidence、dependency和strictness的binary checklist，分别尝试将其结果聚合到整条轨迹、回合或step；选用较粗assignment不要求把评价criteria也合成一个模糊分数。Checklist仍是learned judge代理，prefix满足不认证真实工具状态，回填以后满足也不识别唯一critical action。[CM2的有限训练曲线](https://arxiv.org/html/2602.12268v1)里细assignment早期快而后更早collapse，支持联验信号密度、相关噪声和信用频率，不证明所有环境应一律稀疏。实际std denominator设1，不能把结果全归普通方差归一化；重复判定flip与空eligible等guard尚未闭合，不能直接发布完整bounded reward算法。标注、每step judge、工具模拟、rollout和训练都付费，模拟器/judge共享身份及context/turn上限须固定；代理漂移、信用失稳或真实任务退步时，保留trajectory outcome、可信harness milestone和独立工具结果验收，不以binary格式自签正确性。<!-- source-family:SF-2026-ARXIV-2602-12268 -->

### 语义 Segment 可以成为 Token 与 Episode 之间的 Credit Boundary

在进入更细的 segment advantage 之前，还要分清“增加可评分位置”与“改变梯度信用粒度”。若任务有经过形式引擎验证的参考骨架，可把其中 predicate 映射成有序数值子目标，让模型逐 slot 回答，再以正确 slot 比例汇成一个 trajectory reward。这样可以保留局部成功信号，却仍用一个 group-normalized sequence advantage 更新整条路径，并没有取得每段或每个环境动作的独立信用。<!-- source-family:SF-2026-ARXIV-2601-05073 -->

[数值 sub-goal 的有限实验](https://arxiv.org/html/2601.05073v1)支持这一监督生产分支，不证明生成推导具有形式有效性：predicate 的数值映射可能只检查部分条件，部分成功比例高也可伴随全链成功率低。正文的 deterministic checking 与附录模型等价判定/人工争议流程要分开；更密监督在部分切片仍退步，参考构造、checker 与争议裁决均付费。映射失真或可靠子目标不可得时，保留终点奖励、正式 proof checker 或经过校准的过程 verifier，而不是将数值一致性当作内部推理证明。

Token-level MDP 能精确描述每个生成动作，却会把长推理中的同一语义步骤切成许多高方差更新；episode-level reward 又无法指出哪一步改变了结果。中间分支先以可审计的分段器冻结 reasoning segment，再在 segment transition 上估计 value、advantage 与 importance ratio，最后把 credit 受约束地下发到段内 token。Segment owner 持有边界与版本，reward/verifier 持有结果证据，optimizer 不得事后改变分段来放大收益。

它以额外分段误差、边界漂移和 value 估计成本换更贴近决策步骤的 credit。步骤不可稳定识别、短回答或 token feedback 已足够密集时，token/sequence baseline 仍更可靠。现有 exact-v1 只支持作者的推理任务与分段设定，不证明语义段是所有 RL 的自然状态。<!-- semantic-body-binding:SF-2026-ARXIV-2605-01327 -->

Segment reward 还可以先由终局总分拟合，再用已经发生的未来信息调节，而不执行新的 continuation 对照。一条[受限训练分支](https://arxiv.org/html/2603.18683v1)让分段器按 subgoal 冻结连续 turns，以各段分数之和拟合 episode outcome；另训练 hindsight 模型，在完整轨迹中重建当前 action，再将它与只读当前 prefix 的 policy 的长度归一 likelihood ratio 聚合到段内，重权原分数后交给优化器。这提供更密的信用代理，不识别唯一贡献：总分拟合存在多种分解，未来条件更易预测某动作也不证明该动作导致成功，段内相加还可能偏爱更多 turns。Actor 的部署可见信息不能借用 hindsight 的未来权限，分段、两个模型的版本、权重和归一化须随训练目标保存；动作可执行性与最终成功另行验收，不能由调制分数自签。局部任务与去模块对照有反退，冻结 hindsight 也会随 policy 改变失配；分段器、轨迹收集、额外模型训练/评分、critic 与环境交互都付费。代理或恢复边界不可靠时，保留原 terminal reward、可信 milestone 与已验证的 continuation 分支，不由“知道后来发生什么”宣称因果 credit 或普遍更稳。<!-- source-family:SF-2026-ARXIV-2603-18683 -->

多轮检索还可把可执行 summary 与不可直接执行的 reasoning 分开授信：summary 作为 query 交给固定 retriever，取得局部检索指标；在同一 prefix 上重采 reasoning–summary 分支并继续到终点，只有局部指标差异足够大、后续 residual 差异足够小时，才把该 summary 的局部 advantage 复制给相邻 reasoning span，否则保留原 trajectory advantage。这个门增加了中间反馈的使用条件，却没有独立识别 reasoning 的因果贡献：两段共同重采，有限 Monte Carlo 的低方差也不认证真实残差硬界；未选 token、summary token 与 reasoning token 的信用人口应分别保存。需要标注相关文档才能计算的 NDCG 只是训练期 oracle，不是线上答案真值。分支生成、每次检索、完整 continuation、阈值校准与训练全都计费；固定 retriever 的局部增益不证明等总预算效率或跨任务稳定。标签、恢复或门估计不可靠时，保留终局 outcome、原 advantage 和独立 retrieval/answer 验收，不把条件传播写成无偏信用或真实内部推理证明。<!-- source-family:SF-2026-ARXIV-2605-26352 -->

较早按 segment 和 trajectory 双尺度授信的离散 milestone 分支能保留已完成阶段的信号，却会引入 milestone gaming、边界误标和相关 segment gradient；命中 milestone 也不证明该 action
因果导致最终成功。作者实验只覆盖 ALFWorld、WebShop、ScienceWorld 的离散 text action 和有限 steps，未覆盖 continuous
control、Multi-Agent 或无显式 transition 的任务。milestone 过稀时回退 terminal reward；过密、不可验证或因果要求更高时，
回退 critic、verifier 或 counterfactual credit 分支。

还有一种segment信用分支把**定位者**与**数值估计者**分开：judge只在成功轨迹中提出关键action段，不能直接给该段reward；runtime恢复段前与段后的完整history和environment snapshot，固定当前policy，从两端分别采样若干全新continuations，以终局成功率之差估计这段带来的条件增益。只有正增益作为有界bonus下发到段内token，额外continuations不混入原训练group。这样能保留原终局GRPO信号，同时避免把judge评价直接当credit authority。

固定policy、可恢复状态、确定的已执行segment、无中间reward等假设下，两端Monte Carlo均值差可以估计条件成功概率变化；这不认证positive-only、clipped实际更新的无偏性，更不是每个token的因果贡献。ProVer的[§3–5/Eqs2–4/Tables1–3](https://arxiv.org/html/2609.36178v1)包含预算匹配与不同judge对照，但局部judge也可使WebShop低于GRPO，某配置仍落后critic搜索；token额外成本小不等于wall-clock小。恢复不完整、continuation variance大、环境不可逆或judge不稳时，应回退终局reward、可验证milestone或更保守critic，不能通过把未来环境“模拟回来”绕过真实执行风险。<!-- source-family:SF-2026-ARXIV-2609-36178 -->

长程交互还可能把“完整对话历史”误当成 Markov state。历史易记录，适合短 horizon；但环境经过工具或
外部事件变化后，语言 transcript 可能既冗余又缺少 authoritative current state。若 runtime 能提供紧凑、
可验证的 environment snapshot，可以把 transition 与 action 分开训练：先根据前一状态与 observation 形成
下一状态，再由 policy 在该状态上决策，并把 credit 对齐到 state-action boundary。

```text
history-conditioned response
→ explicit environment snapshot
→ transition proposal + validation
→ action policy
→ next authoritative observation
```

这只在状态足够可观测、schema 可版本化且 transition error 可检查时成立。错误 snapshot 会让整个 rollout
在看似紧凑的状态上稳定偏航；部分可观察、随机或不可逆环境仍需 belief/history、reconciliation、approval
和 rollback。单篇 text-game 实验不能证明显式 Markov state 普遍提高真实 Agent 能力。

如果完整 transition 已由实际 rollout 提供，中间训练还可以不先估计 action 的终局 credit，而让当前 policy 从 `(state, action, next-state)` triplet 学习下一观察的预测，再接通常的 task RL。这里的局部 reward 比较预测文本与真实采样的下一观察：可用冻结 embedding 的距离阈值，也可对工具响应采用词面匹配，不能把两种 proxy 合并为语义真值。它与部署时确认 authoritative state 是不同责任，训练观察来自环境或用户模拟器也不等于预测已在真实环境发生。额外 rollout、过滤/SFT、重复预测与 embedding scoring 均有成本，弱基座可能学不动；参数变化较小不证明没有遗忘。预测代理与实际 task success 失配、环境不可复现或新状态支持不足时，应回退直接 task RL、显式状态校验或保留 history，而不是把预测得分当执行许可。<!-- source-family:SF-2026-ARXIV-2602-05842 -->

Binary terminal reward 的另一个边界是：当前 policy 若对一批任务几乎全成功或全失败，group-relative advantage 会退化。可以在 hard correctness gate 之外，引入由 task geometry 定义的离散 proximity zones，让 near-success trajectory 获得有序但受限的 shaping signal：

```text
terminal correctness
+ bounded, discretized progress zone
→ group-relative ordering
```

离散化可以减少连续噪声被过度放大，却把 proximity function、zone boundary 与权重变成 reward contract。它只在 partial progress 可可靠定义时成立；开放式 research、语义质量和不可逆 tool action 往往没有可信“距离”。错误 proxy 会制造 reward hacking，因此 binary verifier 在 hard pass/fail 风险边界中仍不可替代。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12667:start -->
当 auto-rater 输出 `1..K` 的有序离散等级时，直接在整个等级上做一次 group normalization 很容易让单个离群 judgment 同时改变组均值、方差与全部样本的 advantage。一个更受限的分支把等级分解为 `K-1` 个有序 binary thresholds，对每个阈值独立归一化后再累积更新；把等级 a 错标为 b 会直接翻转 `|a−b|` 个阈值。五级制下，3 错成 4 只动一列，1 错成 5 却会动全部四列。每列还要重新计算组内统计量，其他样本的优势依旧会受影响。

这个 noise-isolation 分支也引入新的 objective state：rating scale、threshold ordering、每阈值 coverage 与 rater revision 都必须进入 run identity。它不消除 judge bias、threshold bias 或 reward hacking；等级顺序不稳定、某些阈值样本退化，或任务只有 hard correctness 时，应回退 binary verifier、重复 judging 或保守 GRPO。exact-v1 的证据限 Qwen2.5-7B/Qwen3-4B、UltraFeedback/RLAIF、8×H100 训练和 4×A100 评测，不支持跨 reward scale 外推作者相对增益。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-12667:end -->

### 跨步骤依赖需要保留 Episode Identity

逐 action 打散采样、分别计算 GRPO advantage，在每一步的 reward 近似独立、trajectory 短且 terminal signal 足够密时最简单，也能维持固定 batch 与较高设备利用率。长交互若包含“收集证据→形成 intent→执行最终决策”一类强依赖，前序动作的价值只有通过后续状态才能观察；若打散时丢弃 episode 关联，或在跨步骤 reward 尚未形成前只保留孤立 step，就无法计算这份协调信号。问题不在 shuffle 本身：完整 history、episode reward、advantage、mask 与归约权重已冻结时，同一 logical update 内的加性 loss 可以重排求和；改变 minibatch/optimizer-step 边界则另须核验。

一个条件分支把完整 episode 作为不可拆分的采样单位，先为异构 stage 保留各自的 verifiable step reward，再构造只表达跨 stage 一致性的 episode reward。更新时，每个 action 的局部 group-relative advantage 与有界 episode-level advantage 合并；sampler 按 episode 分组并保留时间顺序，使同一批次能同时看到产生证据的上游动作和消费证据的下游决策。Episode reward owner 只能表达已声明的跨步骤合同，不能覆盖各 stage 的 correctness verifier，也不能把一次最终成功反向解释成所有步骤都正确。

保留 episode identity 会增加变长 batch、长尾 straggler、显存占用和 episode-length weighting；把同一 episode signal 广播到所有步骤还会造成 credit smearing，并提高相关梯度与 reward hacking 风险。因而应分别报告 step correctness、episode outcome、各 stage 消融、长度分布和额外训练成本；跨阶段 reward 不可校准、episode 太长或依赖很弱时，回退 step-wise GRPO、terminal reward，或只在可验证的 phase boundary 分配 credit。Exact-v1 的作者实验仅覆盖 102 个 SmartSpot episodes、Qwen2.5-VL-3B 和单张 H100-80G；它支持 episode-preserving sampling 与跨阶段 credit 在该 GUI 个性化任务中的联合效果，不证明 reward broadcast 已识别逐步因果贡献，也不证明其超越所有长程 Agent objective。

<!-- source-family:SF-2026-ARXIV-2607-25369 -->

若任务允许重复试验，采样单位还可从单个 episode 扩到同一任务的一组 episodes：每次 reset 只重置环境的初始状态，固定 transition/reward contract，并把此前交互保留在下一次 policy 输入中；训练时按这条跨 episode trace 的完成结果比较同任务的候选，而测试时冻结参数，适应发生在 retained context 中，不是在线修改模型权重。这要求 sampler 同时保存 task identity、reset boundary、history-retention 规则与 reward/credit 的归属，不能把不同任务的旧记录当作同一环境的经验，也不能由后续成功认证前次每一步正确。多次试验、变长历史与稀疏跨 episode credit 增加 rollout、上下文和相关样本成本；context 超限、环境在 reset 间变化、行为不可逆或试验预算不足时，应回退单 episode 或只保留可验证的历史。受限文本环境结果支持这种 meta-training 分支，不证明 GRPO 普遍不能使用 dense/process reward，也不证明多次试验在相同总预算下总优于单次执行。<!-- source-family:SF-2026-ARXIV-2602-04089 -->

压缩观察还会改变 policy 的条件输入，因而“是否省略”与“省略后继续生成”是两个不同的概率事件。一个受限分支先在原始 observation view 下决定保留或省略，再让后继生成消费压缩后的 view；若离线只保存压缩 trace，却用它重算此前省略决策的 old/current probability，就已换掉原 sampler 的 conditioning，不能静默称为同一行为策略的 ratio。观察 token 的 loss mask 也只是指定哪些位置参与优化，不等于删去该条件事件。工程上应保存决策前 view、所采 action 与 old log-probability，再分别绑定压缩映射、后继输入及 reward/verifier 身份；这是从接口分责推出的训练审计要求，不宣称原实现已验证完整 guard。[必要方法与反侧](https://arxiv.org/html/2602.04284v1)中的 counterfactual rollout 与正确性筛选还要支付额外生成、解析和验证成本；错误轨迹不给省略收益，不足以证明开放环境没有 reward hacking，论文中参考分布的零概率/优化结论也不能升级为部署最优策略保证。决策 view 不可恢复、压缩丢失必要证据或 verifier 不可靠时，回退保留完整 observation 与独立终局验证，不用短 trace 代替完整概率账。<!-- source-family:SF-2026-ARXIV-2602-04284 -->

## Measurement 也是 Reward Interface 的一部分

“可执行”不等于“无噪声”。代码 correctness test 通常给出离散结果，而 execution time、
energy、latency 或 simulator score 会受到 host load、warmup、sandbox version、timeout 和
长尾抖动影响。若这些观测直接进入 reward，训练目标实际上是：

```text
policy output
→ evaluation environment
→ noisy measurement
→ reward transformation
→ group-relative advantage
```

因此 environment identity、measurement repeatability 与 reward mapping 都属于训练
specification。一个真实差异若小于观测噪声，会随机翻转组内排序；reward 太稀疏或饱和，
又会制造大量 zero-advantage groups。增加连续小数位不一定提供更多有效信号，反而可能把
measurement noise 放大到 gradient。

在带性能目标的 RL 中，更可靠的工程顺序是：

1. 先用 correctness gate 排除无效输出。
2. 通过较大、可区分的 workloads 与重复测量校准 environment。
3. 在同 prompt、相近时间窗口比较 candidates，降低跨任务难度与 service drift。
4. 检查 reward density、monotonicity、saturation 与 all-equal group ratio。
5. 用廉价 replay/simulator 筛掉明显退化的 environment/reward 配置，再启动昂贵 rollout。
6. 训练与 Evaluation 记录 sandbox、hardware、load、timeout、aggregation 和 calibration
   version，避免把 drift 当成 policy improvement。

《Reinforcement Learning for Code Optimization》在 code timing 场景中系统化展示了这条
路径，并报告 naive timing reward 会被 noise、sparsity 与 GRPO instability 淹没。其具体
数据集、reward recipe 与收益仍是单篇预印本的实验结论；本章吸收的长期原则是：
**verifiable reward 的测量系统也是被优化接口，必须与 policy 一起设计和审计。**

交互预算的单位也可能藏住被优化的资源：若一次 round 是一条模型回复及其全部并行工具调用，减少 round 不等于减少工具执行、模型时间或账费。可保留独立验证的终局 outcome，再只对成功 episode 加入有界效率 shaping；一条受限分支按每次模型与每个工具的实测 latency 分别截断后相加，让同 round 的 fan-out 仍付出代价。这个和是资源占用代理，不是并行执行的 wall-clock 或完整服务成本；clip、参考预算、负载与并发校准都进入 reward identity，不能由“真实计时”忽略基础设施噪声。<!-- source-family:SF-2026-ARXIV-2603-17673 -->

换成更贴近资源的 shaping 仍需验证 policy，而不是只看训练分数。[PrivEsc 的当前受影响消融](https://arxiv.org/html/2603.17673v2)中，round 奖励的早期收益随后退到 outcome-only 以下，latency 分支也未完全保持峰值；这是固定4B、procedural holdout和工具接口下的反侧，不证明计时奖励普遍优胜或最优策略不变。训练选择与静态终评保持分离，并按既定预算、目标端成功谓词和未见 family 分别验收；已覆盖场景高成功率不授未知环境可靠性。环境、teacher traces、校准、各 reward 搜索与失败 rollout 都付费，单卡 serving 估算不覆盖训练和工具TCO。接口或资源代理失配时，保留原 outcome-only、明确硬预算与独立终态检查，不由更短轨迹批准部署。<!-- source-family:SF-2026-ARXIV-2603-17673 -->

### 长上下文 RL 还要验证 Context 是否真正被使用

终局答案可验证时，只给 correctness reward 最简单，也能避免把不可靠的过程 judge 写进 objective；但在长上下文任务中，
模型可能凭参数记忆、题目先验或局部线索得到正确答案，而没有学习检索和使用提供的 evidence。此时 correctness 仍为真，
训练目标却无法区分“基于当前 context 求解”与“绕过 context 猜中”。

更严格的分支把 reward 拆成两个职责不同的 signal：答案项继续衡量 outcome correctness，context 项则用
chunk-label 调制的 F-score 衡量回答与给定上下文的对齐。论文把二者相加为 `r_total = r_ans + r_ctx`，因此它不是
“两个 hard gate 均通过才接纳”的布尔合同，而是让两类证据共同影响 trajectory 的相对权重：

```text
answer-quality reward + context-alignment reward
-> total reward
-> group-relative comparison and update
```

这能惩罚明显绕开 context 的 shortcut，并把 retrieval/read state 纳入训练合同；代价是额外标注、evidence provenance
与 reward specification gaming。尤其要注意，chunk-label F-score 只能证明输出与标注片段更一致，不能证明模型在因果上
使用了这些证据；开放研究和多跳解释仍可能把“复述了证据”误当成“证据支持结论”。短任务、闭卷能力训练或 context
本就不是 authority 时，单一 outcome reward 仍更合适。作者实验只支持其长上下文任务、模型和 reward construction，
不证明开放域 grounding 已被解决。

<!-- source-family:SF-2026-ARXIV-2603-02146 -->

### Reasoning Cost 也是版本化的 Reward Prior

硬 token cap 与线性长度惩罚便宜、可解释，并直接对应 decode 数量；在硬 SLO 或每个 token 成本近似一致时仍是必要边界。
训练期还可以改变**预算由谁竞争**，而非直接给每个 token 加税：把多道可验证题放进同一次 completion，分享一个硬 cap，reward 以各题正确性为主，另含格式奖励而不含长度惩罚。前题占用过多 token 会挤掉后题的可用空间，于是 policy 必须学习在题目间分配推理深度；部署时仍可单题使用。这和单题长度惩罚的梯度不同，但会引入题序、难度配比、答案边界解析和截断后题的偏差。预算太紧会丢失必要推理，题目不能共用可比较 verifier、或产品必须分别治理每次请求的 SLO 时，单题硬 cap/显式代价仍是清楚的旧方案。[受限数学推理实验](https://arxiv.org/html/2604.02322v1)只支持作者 1.5B/4B 模型及其训练设置；两组长度惩罚对照发生坍缩，不证明任何软惩罚都必然失败，也不证明跨域或生产吞吐获益。<!-- source-family:SF-2026-ARXIV-2604-02322 -->

显式预算还可把“本条超支的惩罚”与“下一轮预算压力”分开：primal reward 只扣归一化超额长度 `(L−B)+/B`，使预算内长短不再承受同一 token 税；dual multiplier 则按批次平均 `mean(L)/B−1` 的有符号偏差更新，并限制在有限区间。前者改变单条 response 的排序，后者调整跨批次的平均预算压力；平均满足预算不等于每条请求或尾延迟满足硬 cap，外层 token/deadline fallback 仍须保留。这个分支增加 multiplier、预算及其更新节律，且 cap 可让最长正确样本的 reward 恰为零、与短错误样本并列，不能宣称任何正确回答都严格优先。精确期望/最优响应等理想化前提也不能替有限 GRPO 更新签发收敛保证；所测 1.5B 数学配置中 token 降幅伴随约 2pp 质量代价，训练 step/能量测量不是线上 SLO。预算或质量失配时，保留硬 cap、原线性 cost 或重新校准 dual，而不把平均控制当成逐请求认证。<!-- source-family:SF-2026-ARXIV-2602-14468 -->

长度信号还可以反过来约束过早停止，而不是一律让回答更短：在同题已有被可信verifier判对的rollouts时，以其中最短长度作为组内参照，只给比它更短的错误回答附加惩罚，正确性与格式仍分开评分。[受限多模态对照](https://arxiv.org/html/2510.05283v1#S3)提出的是这条样本条件化反馈，不证明更长推理更真，也不把组内最短正确长度当成任务唯一必要计算量。参照会随policy、采样预算和verifier改变；没有正确样本时原min未定义，判对阈值/无效verifier也不能由书替原实现补齐，应停止这项长度shaping并保可靠outcome与外层cap。部分任务加入长度项反而退步，多个reward消费者、组内中心化和任务人口还会改变更新尺度；RM/embedding、所有rollout与验证及质量回归均付费。长度参照不稳、错误标签或质量退步时，保留普通outcome、较弱显式cost与独立评测，不让“未过早停”升级为过程正确或防rewardhack保证。
<!-- source-family:SF-2025-ARXIV-2510-05283 -->

先生成文字计划再生成图像时，长度压力还可以由图像quality代理调节，而不是用二值答案正确性决定是否加税：图像reward高时多惩罚文字CoT长度，较低时放松，随后仍让图像token消费该文字条件。[ShortCoTI的受限对照](https://arxiv.org/html/2510.05593v1#S3)把连续reward与长度相乘；高分不是任务固有简单、真实图像质量或CoT必要性的真值，soft offset跨零还会改变税的符号，须保存各scorer、阈值/offset和reward范围。语言与图像token都参与训练，不能把质量变化唯一归因于更短计划，部分对象切片与无CoT对照仍有反退。原长度表words/tokens口径不同，文字部分缩短也不等整张图像等比例提速；原生成模型、全部RL/图像采样和判分、权重选择与独立质量回归均付费。代理、长短语义或净预算不合时，保原quality reward、较弱固定长度税/外层cap与原CoT路径，不由自动美学分和更短文字批准faithfulness、无损或服务SLO。

<!-- source-family:SF-2025-ARXIV-2510-05593 -->

若继续采用显式代价，统一的 token 税又无法区分必要的罕见步骤与重复 filler。若 prompt 在生成答案时始终可见，reasoning trace 应付出的不是重复
编码 prompt 的代价，而是相对某个 trace prior 的额外信息成本。于是 reward 可以从：

```text
correctness - beta * token_count
```

演进为：

```text
correctness + beta * log Q_prior(reasoning_trace)
```

若每步都从含 EOS 的固定 V 个符号中均匀抽取，L 个内容符号后终止的具体轨迹有 `log Q=−(L+1)log V`，正的 `beta` 才把这一项变成线性长度惩罚。若在有限条完整轨迹上均匀分配概率，得到的只是常数；换一个 prior，就是换一套“哪些 trace 昂贵”的训练 specification。Prior checkpoint、
tokenizer、template、`beta` 与 verifier 必须进入 experiment identity，且 prior surprisal 不能被叫作 semantic necessity：必要但
低频的 notation、domain term 或策略转换也可能被错误加税。Reasoning as Compression 在作者数学模型与训练 contract 中改善了
accuracy-token frontier，但没有证明 token 减少会稳定转化为线上 latency、energy 或 capacity，也没有证明压缩后的自然语言
CoT 更 faithful。Hard cap 继续拥有外层安全边界，uniform penalty 仍是廉价 proxy；prior-dependent cost 只在 bias、额外 forward、
版本漂移与 rollback 可被审计时增加价值。

### 降低推理输出成本，也可以改变中间动作空间

上述预算方法仍在自然语言 reasoning trace 中调整“写多少”；自然语言步骤可读、可局部检查，但每一步也消耗解码 token，长度惩罚又可能删掉必要推理。另一条实验性分支在 tokenizer 中保留一组离散抽象码与起止标记，让 policy 先在受约束码表内生成短中间序列，再生成普通答案。此时优化对象不只是长度，而是 `prompt → 抽象码状态 → 答案` 的联合动作空间：码表、最大长度与约束解码器进入训练和推理身份，reference policy 则作为训练时 KL 约束的版本化状态。随机初始化的新码没有既定语义，直接从冷启动做 RL 容易失效；可先让带 verbal CoT 的监督经过注意力瓶颈塑造抽象码，再用不带 verbal CoT 的自身采样做蒸馏，最后对抽象码和答案联合做受约束的组相对更新。<!-- source-family:SF-2026-ARXIV-2604-22709 -->

这用额外 warm-up、专用 token、解码约束和更难审计的中间状态换较短的可见输出；码序列不是可解释或忠实的思维步骤，也不因 token 更少就已证明训练加推理的总成本、服务时延和安全性更优。Abstract-CoT 的受限 Qwen3 4B/8B 与 Granite 3B 实验支持该条件分支：冷启动 RL-only 弱于 warm-up，某些任务以较少输出 token 接近或超过 verbal-CoT 基线，但 Qwen3-8B 的 MATH-500 准确率仍低于 verbal SFT+RL。需要可审过程、预算不足以训练码表，或普通 hard cap/可读 CoT 已满足目标时，继续保留自然语言与现有长度控制，而不把抽象码写成 GRPO 的必然下一代。<!-- source-family:SF-2026-ARXIV-2604-22709 -->

中间动作也可以不是专用离散码，而是对词表概率加入 Gumbel 噪声，经有限温度 softmax 得到软样本，再用它对词 embedding 加权形成下一 latent 输入；固定数量 latent steps 后仍生成离散答案。探索对象因此包含软样本、混合 embedding 与最终 token 三种身份。[LEPO 的受限数学对照](https://arxiv.org/html/2604.17892v1)用 outcome advantage 同时加权 latent 软标签交叉熵与答案 log-probability；前者是 surrogate，不是有限温度 Concrete 分布的 log-density，也不证明完整重参数化 return 梯度或原离散 policy 无偏。应保存温度、latent 长度、sample/detach 与答案条件的具体实现，不能从可微或有随机性自行授予正确 policy gradient。全词表采样、embedding 加权、latent KV、搜索与训练仍付费，部分域外切片退步、较少可见 token 也不证明总计算更低；目标或预算不合适时，保留普通 token rollout、可解释离散码与已验证 outcome 更新。<!-- source-family:SF-2026-ARXIV-2604-17892 -->

若要给连续中间动作写可计算的采样密度，也可先把词表概率映为混合embedding，再直接加入固定方差的Gaussian噪声，下一步读取已采连续历史；训练时固定这份采样轨迹，用每步Gaussian log-density与末端离散答案的log-probability共同消费结果优势。[受限连续CoT训练](https://arxiv.org/html/2509.19170v1#S3)由此提供score-function路径，而不是对整条采样计算图做BPTT，混合向量也不是多条独立推理树。训练空间与部署空间须分开验收：soft或近硬embedding加噪的训练，在所测数学任务可改善离散采样的候选覆盖，却不证明继续用soft推理最好；部分单次准确率及域外能力仍退步。连续轨迹的argmax影子停止、长度上限后的答案prefill和格式奖励都改变实验接口，不能把格式遵从或pass@32存在正确答案当成真实推理与线上选择成功。全词表混合、轨迹存储、全部rollout、选参和独立质量回归均付费；密度/停止规则、部署质量或总预算失配时，保留普通离散token更新与可核verifier，不由少可见token或不需离散CoT老师批准无损、省时及可解释性。

<!-- source-family:SF-2025-ARXIV-2509-19170 -->

连续动作的密度还取决于保存在哪一层坐标，而不能从“用了Gumbel”直接取得：可在词表log-probability上加噪，经有限温度softmax与embedding混合产生下一输入，并保存加噪logits供更新时重建噪声、计算扩展动作的新旧联合密度比。[一条受限soft-policy分支](https://arxiv.org/html/2511.06411v1#S3)因此不同于直接给embedding加Gaussian，也不同于只对软标签写交叉熵。多个logit向量可投到同一soft样本和embedding，扩展坐标的密度不自动成为投影后状态的唯一密度；Gumbel-max的离散argmax分布也不证明有限温度整条latent轨迹保持原LLM分布。应分别声明action/transition、保存坐标、sample/detach、是否更新embedding与条件历史，以及旧当前Top-k/Top-p支持，再判断ratio或重参数化梯度究竟估计什么；未闭处不补精确无偏recipe。终局verifier仍需gold和资格，pass@K的存在性不等部署选中正确；有限单次/OOD与多次采样分项反退应保留。全部词表处理、noise与软混合、轨迹保存/重建、rollout/verifier、选参训练与数值/质量回归均付费；密度身份、支持或净质量预算失配时，保普通离散rollout和已验outcome更新，不由可微、短输出或较低KL批准真实并行推理、通用稳定与净省。<!-- source-family:SF-2025-ARXIV-2511-06411 -->

训练目标的分工还可以在同一步发生，而不只按 SFT/RL 阶段交替。若当前任务所需原始知识在 base 中薄弱，可让一组问答 prompts 产生 GRPO rollouts，同时从独立领域原文采样 next-token loss；一个受限分支用 Bernoulli batch 开关与显式权重把后者加入 policy loss。原文不提供当前 rollout 的 action reward，也不先把它改写成唯一参考答案；它改变训练支持和联合目标，而不是证明 outcome reward 自己创造了新知识。两个数据人口、loss 标度、抽样概率与 token/compute 预算应分别记录。<!-- source-family:SF-2026-ARXIV-2601-18129 -->

[Thai 领域必要对照](https://arxiv.org/html/2601.18129v1#S3)支持该局部分支：原文式辅助目标优于问答式辅助目标，固定检索环境中也有收益，但额外 CE token/compute 未做等预算分离，开关概率与权重也没有独立消融。检索来自静态 FAISS/top-three search/read，准确率由作者 judge 评估；跨任务均分保持不等每项无退步，不能把它推广成跨语言知识注入或无遗忘保证。原文 forward/backward、数据审校与 retain 测试都付费；语料可信度、联合目标冲突或成本不合适时，纯 GRPO、明确分阶段的继续预训练/SFT 与外部检索仍合理，下一节的 R1 多阶段分工不因此被联合目标替代。

## 从 DeepSeekMath 到 R1：Pure RL 与 Multi-stage Training 为什么同时成立

DeepSeekMath 提出 GRPO，动机之一是避免 PPO critic 带来的额外 memory，并将其用于数学
reasoning。DeepSeek-R1 的价值不只是把同一算法放大，而是公开了两条必须同时保留的路线。

第一条是 R1-Zero：从 base checkpoint 出发，不先做 reasoning SFT，针对数学、代码和逻辑题
采样成组 responses，以 answer correctness 与 format rule 提供 reward。论文观察到 response
长度、反思、回溯和策略切换随 RL 训练出现。这支持一个受限结论：**当任务足够困难、结果
可可靠验证且 rollout compute 足够时，outcome-level incentive 可以从 pretrained model 中
激发新的搜索行为。**它不证明自然语言 CoT 等同于真实内部推理，也不证明该路线适用于不可
验证的开放领域。

第二条是完整 R1 pipeline。R1-Zero 同时暴露出 readability、language mixing 与通用写作/
开放问答能力不足，因此后续流程不是继续用 pure RL 覆盖一切，而是：

```text
base checkpoint
→ 少量 cold-start reasoning traces
→ reasoning-focused RL
→ rejection sampling + reasoning/general SFT
→ second RL for reasoning + helpfulness + safety
```

这里的箭头串起训练流程，不全是权重的继承。[R1 首版 §2.3.3](https://arxiv.org/html/2501.12948v1#S2.SS3.SSS3) 中，第一轮 RL 的检查点负责生成供拒绝采样筛选的回答；混合数据做 SFT 时从 DeepSeek-V3-Base 起步，交过去的是样本，不是接着更新第一轮 RL 的权重。

这是一条 `Direct Evolution`，但不是“RL 取代 SFT”。Cold start 约束可读格式和语言，第一轮
RL 扩展可验证任务上的搜索，rejection sampling 把较好的 policy experience 转回训练数据，
general SFT 补回非 reasoning 能力，第二轮 RL 再处理偏好与安全。每一阶段解决上一阶段暴露
的边界，也引入新的 data selection、reward-model bias、policy lag 与成本。

DeepSeek-R1 论文当前 revision 相比 2025 年 v1 补充了更完整的 recipe、限制和系统细节；引用具体
hyperparameters 或 benchmark 时必须锁定 revision。本文只沉淀跨版本仍成立的阶段职责和
trade-off，不把作者 recipe 泛化为 GRPO 的统一定义。

Distillation 还形成第三个分支：把大模型生成的 reasoning traces 用于较小模型 SFT，可以转移
行为而不复刻原始 RL 系统；代价是学生受到 teacher 覆盖和轨迹质量上限约束。它与直接在小
模型上做大规模 RL 不是同一个实验命题。

从这些工作能稳定得到的结论是：在可采样多个候选、reward 可比较或验证的任务上，
group-relative policy optimization 是一条有效工程路径；而 production reasoning model 往往
需要在 exploration、readability、general ability 与 safety 之间使用多阶段训练，而不是把某一
阶段绝对化。

不能直接推出：

- GRPO 对所有领域都优于 PPO/DPO。
- RL 自动产生可靠、可解释或忠实的 reasoning。
- R1-Zero 的结果证明 cold-start/SFT 已不再需要。
- 任何带 group normalization 的实现都等价于原始 GRPO。
- Benchmark gain 自动转化为生产可靠性。

Cold-start scaffold 也可以在 rollout context 中逐阶段退火，而不一定先写入参数。示例轨迹在早期让 policy
更容易命中合法 tool call，后续从多示例降到零示例，试图把行为从 prompt scaffold 内化到 policy：

```text
demonstration-rich rollout
-> fewer demonstrations
-> zero-demonstration rollout
-> held-out tool and outcome verification
```

这条分支用 inference tokens、tool calls 和精选 demonstrations 换较少的标注训练，却仍需要可比较 reward、
tool-result provenance 与格式/answer verifier。退火步数不是越细越好；过早移除 scaffold 会让探索重新变稀疏，
tool-return tokens 若被当作 policy action 训练又会混淆 credit。ICRL 的作者实验只在特定 QA、搜索与代码工具
contract 中支持这种 curriculum，不证明 SFT 不再需要。安全动作、稀疏 reward、工具昂贵或 demonstration
本身承载 policy constraint 时，参数化 SFT cold start 仍更可靠；两者是可组合分支。

### Scaffold 可以退火，但不能假装从未存在

External Skill、hint 或 procedure 可在早期 rollout 提供结构，再依据 held-out utility 过滤、排序并逐步降低注入，最终训练一个不依赖 runtime Skill 的 policy。这样做改变的是 curriculum/control state，而不是证明模型“内化”了可验证程序：Skill revision、selection score、injection schedule、policy checkpoint 与 no-skill evaluation 必须联合版本化。稳定 runtime Skill 在频繁更新、审计、tenant policy 或模型容量不足时仍然成立。

退火不只存在于完整 Skill 注入，也可以发生在局部纠错或生成器初态上；无论接口怎样变化，都要保留干预的来源与退出后的独立评价。

Teacher 也可以只在失败 suffix 注入局部 correction，然后立刻把生成权交回 learner。这样比完整接管更接近 learner 分布，却仍生成了带 intervention provenance 的 trajectory：必须记录干预 span、teacher/judge revision 与恢复控制的位置，不能把它伪装成纯 on-policy rollout。中等干预可能兼顾探索与纠错；teacher 不可靠、成本过高或 contamination 难追踪时，纯 learner rollout 仍更可审计。

<!-- source-family:SF-2026-ARXIV-2609-12419 -->

Diffusion LM 的 scaffold 还可表现为 teacher-filled mutable canvas，再逐步提高 mask 并保留一部分 pure-noise inputs，最终在 inference 去掉 teacher。Pure-noise floor 防止 learner 只依赖 teacher state，却会增加训练成本且不同任务收益不一致；teacher canvas 是 curriculum state，不是真值或永久 context，退火失败时应回退普通 noise initialization 或 outcome-only RL。

<!-- source-family:SF-2026-ARXIV-2609-13060 -->

SKILL0 的作者结果支持 scaffold annealing 的一种实现；helpfulness estimate、coupled reward、visual rendering 与
repository drift 使因果归因仍为 Experimental。



困难题在有限root采样中未出现reward时，课程还可以改变同一答案的可作答形式，而不只给原prompt更多tokens。一个[受限任务改写分支](https://arxiv.org/html/2604.04767v1)从选择题逐步走向更多选项、填空及原开放题，按当前成功率推进；它先把可达reward支持换到较易的surrogate，再单独验原任务迁移。Pass64=0不是成功概率零，更不证明凭空生成原模型没有的知识；强teacher筛选/gold一致和选项信息是额外特权，不能称无teacher或同数据预算。改写/筛选、阶段rollout、原形式评价都付费，部分测试仍反退。答案不等价、teacher/阶段信号失配或开放任务质量无益时，保留原任务、可验示教与更保守curriculum，不由surrogate高成功率批准部署能力。<!-- source-family:SF-2026-ARXIV-2604-04767 -->

### Derived Skill 的 Utility 必须由当前 Policy 反事实验证

从历史成功或失败 trajectory 总结 reusable skill，再把它静态注入后续 rollout，是一种合理的 cold-start scaffold；问题是 policy 更新后，旧 skill 可能不再对应当前可达状态，analyzer 也可能生成听起来合理却没有行为增益的规则。

更严格的分支让最新 policy 先产生 on-policy trajectory，再由外部 analyzer 提出 skill candidate；对同一 state/action context，分别计算有 skill 与无 skill 时当前 policy 的 token probability，只有相对 delta 与 group outcome 一致的部分才进入 update。这样 skill 不拥有 reward authority，而是一个 policy-synchronous derived signal：environment outcome/verifier 决定成功，matched with/without comparison 衡量局部 utility，group-relative objective 决定更新幅度。

Analyzer 额外增加推理成本、同源偏差和 prompt dependence；probability delta 仍是 relevance proxy，不证明因果，失败 trajectory 总结的规则还可能放大错误归因。静态 curated skill 在 policy 变化慢、审计或 tenant policy 要求稳定时继续成立。作者实验绑定 Qwen/GLM analyzer、给定文本/视觉 agent environments 与 8×A800 训练，不是普遍的 skill learning recipe。

层级 hindsight 还可只改变 teacher 的评分条件，而不把 skill 注入 student 已经走过的 rollout：外部 analyzer 读完本轮完整轨迹及 outcome 后，提炼 episode 规则与少量 critical-step 指导；被标关键的 step 只用局部 skill，其余 step 用 episode skill。同一冻结 behavior 分别在原 history 与 skill-augmented history 下重评分同一 sampled token，把两份 log-probability 的差停止梯度后并入 outcome advantage；更新 ratio 与部署仍读普通 history。这条分支不必先按 outcome 符号筛掉相反的 skill 差值，也不让更高条件概率成为 token 正确性的证书。

[OPID 的受限构造](https://arxiv.org/html/2606.26790v1)中，该未裁剪辅助项对应 KL(p||q)−KL(p||b)，只有 behavior 点的一阶关系等于直接 reverse-KL；合并 PPO clipping 后更不能宣称全局等价。完整 episode 的未来/outcome 与外部 analyzer 知识仍是训练特权，on-policy 只限定普通历史的采样出处，错误 hindsight 或 criticality 也可能强化错误；全 reward tie 的 std 处理须由实现另核。有限多域消融支持这份层级/互斥路由，但部分模型任务反退，同交互数不等同总体算力。Analyzer、双 context scoring、全部 rollout/update 与无 skill 部署回归都付费；指导、支持或净质量失配时，关闭辅助项、保原 outcome GRPO 与可信监督，不由“自蒸馏”或名义同 policy 批准无特权、无偏 credit 和免费学习。<!-- source-family:SF-2026-ARXIV-2606-26790 -->

读取privileged information（PI）后的即时utility，还不等于撤去PI后可迁移的学习监督：提示若泄露终态答案或action，with/without成功可能只是直接抄取。[受限PI对照](https://arxiv.org/html/2610.22512v1)用去答案、换轨迹与true/decoy key区分信息可用性，并另验训练完成后不见PI的行为；绝对sampled log-ratio不是真KL，错误PI也可产生大差值。按judge标出的错误step比较概率抑制，只是候选排序proxy：同task/绝对step的baseline包含全部到达该步的rollouts，并非严格non-error状态，更非真实因果credit。异质PI池与训练早期的收益不保证同强source池或更多epoch仍成立。PI构建、judge截断/误判、全部rollout和独立学习评价均付费；学习迁移不成立或质量退步时，保普通GRPO/已验PI，不让易复制的高utility自行批准监督。<!-- source-family:SF-2026-ARXIV-2610-22512 -->

局部反事实 utility 也可以积累为跨训练阶段的选择证据：先让完整 skill bank 参与短训练探测，统计早期与后期的 signed learning signal，再选择较小 bank，从同一 base policy 重新开始蒸馏。此时真正被比较的是“哪组外部 scaffold 更适合这次训练”，不是语义检索相似度，也不是随时向已训练 policy 注入 skill 的免费改进。原先的静态 curated bank 在适用条件明确时仍更简单；新分支用探测与重启成本换取较少的干扰。<!-- source-family:SF-2026-ARXIV-2610-12367 -->

[这一受限 v1](https://arxiv.org/html/2610.12367v1)的 full-bank probe 与重新训练均需计费，bank 太小可能损失覆盖，过短 probe 也有退步；4×H200、LoRA、数学单轮任务的结果不自动推广为工具 Agent 的经验学习。训练关闭 thinking 而评价开启 thinking，以及用评价均值选择最佳 checkpoint，均限制了收益解释。持久化正向信号只是当前 policy/任务/训练阶段下的选择依据，不证明 skill 的永久有效性；选择失准时回退完整或人工 curated bank，而不是删掉原 verifier 和 matched comparison。

筛选之后，还可改变同一训练预算内经验被使用和转移的方式：把skill按state grounding、action planning与execution control分池，保留无skill、各单view及combined条件的rollouts，再在同task/anchor内按真实outcome配对。一个[受限multi-view分支](https://arxiv.org/html/2611.05313v1)只在预选knowledge-gain门通过时，把成功skill-view传给失败无skill或其它view；否则可由成功无skill反向纠正失败skill-view。Teacher response在两种context下评分、停止teacher梯度，再以截断support上的token目标联合更新共享policy；不是把不同条件当成同一采样来源，也不是成功轨迹天然提供逐token真值。

转移方向没有脱离监督质量的固定优劣：直接混合技能时reverse-only较强，加入功能views后删forward却又反退；更强gate与较宽gate也随模型配置交换优势。Observed success与功能标签不能认证skill因果或语义独立，有限group未成功不代表能力为零，top-token重合也不等梯度方差已降。固定rollout条数仍需支付更长skill条件、reflection/校验/检索、双context评分及全部RL/蒸馏；同训练步数不签全费无增加，WebShop score与搜索QA也有不及对照的切片。条件不匹配、skill噪声或净质量失败时，关闭相应转移、保无skill outcome训练与经核静态bank，分别验无skill和有skill行为，不由两侧差距接近零批准永久内化或删除记忆。<!-- source-family:SF-2026-ARXIV-2611-05313 -->

同一条失败 trajectory 内，skill 的适用域也可能随时间终止：外部 writer 可读完整轨迹，提出最早尚未恢复、足以影响终局的错误边界；边界之前继续用正向 skill，错误 turn 可用负向提示，之后不再把这份后见指导硬套到已偏离的状态，而保留后缀的普通 GRPO outcome 更新。这把“指导信号在哪些 turn 有资格进入更新”与“整条轨迹的真实结果”分开；writer 给出的是诊断 proposal，不是首次错误或必然失败的真值。<!-- source-family:SF-2026-ARXIV-2610-23048 -->

[受限时间屏蔽对照](https://arxiv.org/html/2610.23048v1)支持检查这份适用域，却不证明所有后缀都无学习价值。Writer 会误判，boundary 不可解析时采用整条正向指导的原实现也只是回退配置；mask 后的 token reduction、整条有效 actor-token 分母及后缀保留的 outcome 信号须分别核验，不能把指导置零写成全部 loss 置零。完整轨迹读入、writer、双概率评分与边界筛选均计费；没有可信边界或净质量反退时，保留普通 GRPO、原 skill 策略或下述 state-matched reference，不由 hindsight 判断签发因果 credit。

### On-policy 来源不等于 Conditioning State 一致

Student 自己采样 action 只能证明 action source 是 on-policy；若 teacher 在不同 token positions、visibility mask、memory encoding 或 environment snapshot 上为该 action 评分，训练信号仍来自 student 从未访问的条件状态。Replay 因而必须记录 invocation 的 token IDs、positions、causal mask、memory revision 与 environment snapshot，并证明 packed reconstruction 与原执行等价。更严格身份增加存储与重算成本；状态无法重建时应放弃该 teacher score，回退当前状态上的 outcome RL，而不能用“动作来自 student”掩盖 state off-policy。

<!-- source-family: arxiv:2608.07068v1; daily-trace: papers/2026/08/10/README.md; semantic-body-binding: on-policy-action-conditioning-state-equality -->

可执行程序还提供一种训练期对齐线索：先执行gold动作序列，保存各中间entity集合，再将student实际到达的集合与其匹配，只在接受的状态附近，把下一gold动作加入teacher侧上下文，用同一policy的stop-gradient分布为student已生成token给局部likelihood-gap信号。[GAPD的受限接口](https://arxiv.org/html/2605.29584v1#S3)将该信号clip后加到原outcome advantage，部署不读gold；它不是独立过程真值，也不由‘当前policy’消除teacher与student的条件差。entity集合的高重合不保证完整执行状态相同，历史变量、约束、tie、空集合和末状态必须另定；同下一非空entity集可跳过guide，避免强迫等价路径模仿标注表面。额外gold执行、匹配、teacher评分和全部更新均付费，较少测试调用不能抵掉训练开销，有限样本/系数选择也不授跨任务无害。状态对应、gold权限或独立outcome失配时，跳过该局部guide并保原终奖GRPO、可靠过程监督与可重放环境，不让启发式anchor自签正确动作。<!-- source-family:SF-2026-ARXIV-2605-29584 -->

额外skill上下文也不必永久占据teacher一侧：在同一task与可核anchor-state上分别采集带skill和不带skill的实际rollout，只有观察到足够return gap，才让较好一侧在同一已采response prefix上，以stop-gradient局部分布监督另一侧。[UCOB的受限分支](https://arxiv.org/html/2606.29502v1#S4)因此允许无skill路径纠正误导skill，而不是把更多上下文直接叫特权真值。Anchor只是可重建的比较身份，不保证隐藏状态、未来机会或随机后果相同，有限样本最高return也非因果credit；Top-K内重归一匹配不约束全部词表或证明完整policy单调改好。两view的prompt/环境/skill revision、winner prefix、return人口、support和gradient停止位置须共同冻结，utility更新与skill写入仍由各自Gate受理。双路交互、reflection、reference评分和全部验证均计费，训练阶段曲线不抵掉被排除的validation/eval；比较、支持或最终任务失配时，关闭该局部蒸馏，保普通outcome RL、已验skill和no-skill对照，不让观察赢家签发通用teacher权威与净省费。<!-- source-family:SF-2026-ARXIV-2606-29502 -->

### Privileged Trajectory 必须先匹配 Student State

直接把成功 reference trajectory 的第 `t` 步蒸馏给 student，隐含了 student 已处于相同 environment state。
长 Agent trajectory 中，这一假设经常不成立：student 的历史 action 已改变 inventory、page、tool result 或
available actions。更安全的分支是先抽取 structured state signature，只在找到兼容 reference state 时使用
contextual teacher；无法匹配时退回 on-policy outcome RL。

```text
student on-policy history + environment snapshot
→ state signature and matcher
→ compatible reference turn ? contextual distillation : GRPO fallback
→ terminal verifier remains correctness owner
```

Matcher 不是新的 truth source。它可能学习 environment shortcut、泄漏 privileged reference 或把不同业务状态误判
等价；state schema、reference set、matcher revision 与 fallback rate 都要进入训练身份。SMRC-SD 的 ALFWorld/
WebShop 实验只支持这一分支在两个文本环境中的可行性，不证明 browser、robot 或不可逆 workflow 可安全抽象。
普通 on-policy rollout 在状态难形式化时更可靠，固定 demonstration 在初始状态可复算时仍更简单。

若student能到达某个状态，但teacher监督的分歧集中在附近少数转折，另一个选择是主动采集很短的teacher桥接，而不直接寻找一条完整reference。可把规范化observation与available actions暂作候选节点身份，先在每条trajectory内平均teacher–student的signed log-probability gap，再对贡献该节点的trajectory平均，避免反复绕圈的一条轨迹占满分配。随后选节点的高分歧出现位置，按保存的完整历史重放真实环境，让teacher走有界桥，再把控制交回student。这个hash只用来分配采集预算，不证明两份历史的隐状态相等；重放、合法动作和非终止handoff仍须单独通过。

桥接产生后，也不能只因teacher与student更一致就把它称为学生已学会恢复。一条[受限frontier采集分支](https://arxiv.org/html/2610.32802v1)比较新旧等长窗口中“teacher桥＋student后续”的联合agreement，仅在不低于旧窗口且桥接合法、handoff非终止、后续horizon完整时把teacher回答混入原OPD监督；用于验证的student continuation本身不进入训练。联合分数不认证continuation单独进步，更不代替held-out自主任务成功；节点随机对照还同时改变分配单位，不能把全部收益归给图结构。节点聚合、replay、被拒分支、teacher/student生成和重评分全部付费，较少训练步数不等普遍更低墙钟。环境不可重放、teacher概率不可取或净质量/成本不合时，保留普通student rollout、可匹配reference与独立outcome验收。<!-- source-family:SF-2026-ARXIV-2610-32802 -->

还可以先把外部专家 trace 压成 plan，再让 base policy 在真实环境中沿 plan 自行重走，只接纳 verifier 判成功的轨迹；随后用该任务的新 policy 成功轨迹刷新 cache，仅在当前整组 rollout 全失败时替换一条失败轨迹。它用较窄的成功支持集缓解稀疏反馈，却不是把外部专家直接改名为 on-policy。尤其 self-roll 的条件是 `instruction + plan`，后续混入训练时却去掉 plan prefix；action 由同一模型产生，也不能抹去这个 conditioning change。Cache 必须保存 plan、产生策略、环境/成功判据、刷新与选取身份，当前整组失败只触发候选复用，不认证其采样概率。<!-- source-family:SF-2026-ARXIV-2601-05787 -->

这一分支额外支付专家执行、plan 抽取、环境重放与 cache 维护成本，并偏向专家或 base 已能成功的任务。所测 GUI RLVR 的较高旧策略 likelihood、概率直方图接近和有限任务上的成功刷新，只是分布诊断；使用 current/old-policy ratio 并不自动成为该 cache 行为分布的严格 importance correction，也不保证成功示例必产生足够、无偏的梯度。条件历史无法复原、cache 陈旧或成功判据失配时，应隔离该轨迹，回到 fresh rollout、明确的离线监督或原来的 state-matched reference 分支。

特权信息也可以只进入同一条 rollout 的 teacher 评分，而不改写 student 已经走过的历史：从当前 group 的成功回答中排除自身、选取一个 peer，把它作为额外 context，让 detached teacher 对 student 原 token 给出分布监督，再按 `KL(teacher‖student)` 更新。一个[受限 hindsight 分支](https://arxiv.org/html/2606.15576v1#S4)由此把“谁提供成功线索”与“谁拥有采样状态”分开；同一模型生成 accepted peer，不使该线索逐步正确，也不让第一个 token 分歧成为语义错误真值。没有成功 peer 的难题仍缺覆盖，全成功组和陈旧 buffer 也改变这份信用的适用域。有限数学/代码 verifier 的信号定位不认证一般 noisy reward 或多轮环境；虽然不新增 rollout，较长 teacher 输入、全词表评分与全部训练/回归仍计费，单样本近似还会不稳。Peer、条件历史或净质量失配时，保留 answer-only/普通 GRPO、可匹配的外部 reference 与独立 outcome verifier，不把成功条件分布的理想恒等式当作实际 teacher 的无偏或能力保证。

<!-- source-family:SF-2026-ARXIV-2606-15576 -->

特权 trace 还可只改变优化时计算概率的条件，而不改变 rollout 的采样输入：先从普通 prompt 生成完整轨迹和组/turn reward，再在附加 expert trace 的 context 下计算 current/old token ratio，配合逐渐收短的 reasoning-prefix SFT 与保持完整、只降低权重的 tool-call 监督。[受限 co-training 分支](https://arxiv.org/html/2606.16215v1#S4)保留工具 response 作训练 context，但不把环境输出当 policy target；另混入普通 prompt-only RL，以检查部署条件下的能力。这种 privileged-context ratio 是另一份 surrogate，不因 rollout 没见 expert 就自动成为原 prompt-only 目标的无偏 importance correction，形式上的 latent-trace 分解也不证明当前语言模型已实现对应边缘分布。额外 trace 会泄漏训练期未来线索，anchor 比例与模仿退火也有任务取舍；expert 制备、双条件概率、全部 rollout/SFT 与真实工具回归均计费。条件历史、参考动作或目标质量失配时，保 fresh prompt-only outcome RL、可匹配的 reference 和可信分步监督，不把训练特权当成部署新观察或执行许可。

<!-- source-family:SF-2026-ARXIV-2606-16215 -->

### Prompt Robustness 不能只靠更多 Template

多模态 RLVR 常在少量 prompt templates 上训练，policy 可能把 evaluator wording 或 output format 当成 reward shortcut。
一种分支把 prompt mutation 变成训练分布，并分别处理正确、错误与不可判定结果，再以原任务 outcome 作为 hard gate：

```text
task / media identity
→ bounded prompt mutation family
→ trinary outcome and robustness reward
→ group-relative update
→ held-out template and free-form evaluation
```

这获得对已知 paraphrase family 的鲁棒性，却可能让 mutation 改变任务本身，或把 template generator bias 写入 policy。
PIRL 的有限模型、三 seed 与 benchmark 结果只支持其 contract 下的 gap 缩小；free-form 后各方法明显下降，说明
prompt robustness 尚未解决。固定 canonical template 在 API contract 明确时仍合理；开放交互必须保留 held-out
human phrasing、semantic-equivalence audit 与 no-mutation baseline。

## Rollout 进入 Update 之前：Artifact 与监督语义

前面的训练阶段与 scaffold 决定回答怎样产生。进入 update 前，还须区分原条件采样、teacher 干预、离线轨迹和低保真探索：文本可以相似，行为分布与可用监督却不同。以下先沿 learner 访问分布检查 teacher，再讨论支持集、目标与实际 optimizer 的兼容性。

基础同步实现只需要按 prompt 形成 group、完成 reward、计算 old/current/reference log-probability，再提交更新。随着探索精度、teacher、optimizer 或 environment 参与，trajectory 不再只是文本，而是带 lineage 的 objective artifact。本节先处理“哪些样本有资格进入 update”；下一节再处理它们怎样由独立服务产生并保持 freshness。

### Teacher Signal 要跟随 Learner 的当前 Rollout Distribution

离线 teacher traces 成本可控、容易复现，但 learner policy 演进后会遇到训练集未覆盖的状态。在线 teacher 可在 learner 当前 rollout 上提供 critique/reward，使监督对齐真实访问分布；代价是采样、teacher 调用和反馈相关性显著增加。

Teacher 只拥有辅助信号，不拥有最终 objective；需要绑定 learner/teacher revision、rollout policy 与 judge，并保留 frozen holdout。成本过高、teacher 不稳定或在线分布过窄时，回退离线数据或混合 replay。

若没有更强外部教师或完整专家解答，却能检验终局正确性，另一条分支是先把当前模型训练成 outcome-conditioned reviser，再让它提供密集监督。先采样初答，依据外部二元结果给出修订或重述提示，保留修订成功的轨迹；训练同时包含“给定初答与提示预测修订”的 loss，以及“只给题目预测 `[初答, 修订提示, 修订回答]` 整串”的 generation loss。后一项并非只监督正确末答，失败初答和后续纠正也在目标串中。随后 student 在当前策略下生成回答，冻结的 reviser 看到完整回答及其外部结果，给出特权上下文下的 token 分布，以 reverse-KL 监督 student 原本没有这些信息的生成路径；阶段结束后可再同步 teacher revision。<!-- source-family:SF-2026-ARXIV-2604-12002 -->

这里的增量是把稀疏 outcome 经过已训练的修订能力转为密集学习信号，不是让模型无监督地知道自身错误。正确性仍由外部 checker 负责；局部 KL 集中或修订词减少不证明定位了真实错误原因，冻结 teacher 也会继承修订偏差。它增加成功轨迹采集、过滤、teacher forward 和版本同步成本；生成数或估算 completion tokens 相近，不表示 prompt、backward、FLOPs 与 wall-clock 全匹配。现有数学/代码与 Qwen3-4B、Olmo3-7B 的受限结果不保证无限自改进。修订成功率不足、checker 不可靠或成本超过收益时，回退 outcome-only GRPO、已有离线监督或外部教师，保留独立 holdout 而不把自我蒸馏当作最终验收。

在线蒸馏后的提升也不自动证明教师知识被迁移。一个必要的归因对照是在相同任务与可比 rollout/token 预算下移除 teacher，改用固定 advantage 或只作用于特定概率位置的更新，并检查 entropy、长度与 held-out outcome 是否仍出现相近变化。若 teacher-free 对照已经解释主要收益，结论应收窄为 student policy 的重塑，而不是宣称获得新的教师知识或扩大了探索边界。这类对照增加训练与评价成本，也不证明 teacher 永远无用；只有在额外知识增量得到独立验证时，才将那部分收益归因给教师监督，普通离线蒸馏仍适用于行为迁移明确、成本优先的情形。

现有 exact-v1 只在其披露的 reasoning learner、teacher、任务集合与采样预算中验证这种 on-policy distillation；它支持“当前 rollout 能暴露离线 trace 未覆盖状态”，不证明任意 teacher、开放任务或更大预算下都优于离线监督。未披露模型、硬件、并发与 judge 条件保持 Not Disclosed。

<!-- source-family:SF-2026-ARXIV-2605-17497 -->

<a id="opd-是探索催化剂，不是能力上限扩展器"></a>
<a id="opd-是探索催化剂不是能力上限扩展器"></a>

### 在受测任务里，OPD 改变了探索还是能力上限

离线蒸馏或朴素 On-Policy Distillation 在 Teacher 与 Student 能到达相近状态、回答长度分布稳定时仍然合理：Teacher 给出的 token 分布可以直接成为低方差监督，不必先把整个环境改造成 RL 问题。约束改变发生在 Student 的 on-policy rollout 进入 Teacher 训练分布之外之后。此时更大的 Teacher 不必然提供更有用的梯度；Teacher/Student 分布错配会放大不可靠 token，而按 sequence 聚合的长度效应还可能让长轨迹在更新中获得不成比例的权重。

先让学生按自己的策略生成轨迹，再让教师在这些前缀上给已选 token 打分。[这项 OPD 研究的式 (3)](https://arxiv.org/html/2607.13399v1#S2) 有两处容易混淆的控制。教师与学生对该 token 的对数概率差提供方向和强度；裁剪或对数压缩这项差值，能减轻极端分歧对训练信号的支配。另一处裁剪比较的是当前学生和采样时学生的概率比，限制的是沿该信号继续更新的激励。若工程上另用终局判分器决定是否接纳整条轨迹，那是额外的筛选，并非这个蒸馏目标的前提。Prompt 覆盖、教师版本、压缩阈值与目标必须一起记录。这个机制没有增加学生的参数容量，有限预算下更常采到正确答案，也不能据此推断它的能力上限。

代价是多一次 Teacher 推理、阈值调节，若另加结果验证还要为判分付费；过强压缩还会抹掉少数但有价值的纠偏信号。稳定、覆盖充分的任务仍适合离线蒸馏；需要环境交互发现新状态时，RL 仍承担不可替代的探索职责。

Student在部分成功选择上也可能优于teacher，继续降低模仿loss却逐步抹掉这份优势。因此可把成功trajectory中teacher比student更不支持的action单独标记，停止其直接蒸馏项，并以soft probability floor对抗其它更新带来的间接下降，其余选择仍用teacher指导。[SPOD的受限分支](https://arxiv.org/html/2610.25034v1#S4)说明这种保护与整条成功轨迹停学不同；episode成功不认证每步正确，teacher支持差也不是因果真值。Gate按当前参数重算但不反传，softfloor不提供共享参数下硬保持或全局收敛保证。Rollout、teacher评分、policy更新及独立任务回归均付费，有限预选任务和择checkpoint结果不授普遍超teacher。Outcome不可信、保护了偶然成功或质量反退时，保留普通OPD、可靠outcome RL与更早已验证checkpoint，不把更低KL或训练更久当能力持续提高。<!-- source-family:SF-2026-ARXIV-2610-25034 -->

工具交互还会改变同一条rollout内teacher指导的资格：新tool observation到来后，teacher与student可能处于不同的状态分布，不能仅因teacher更大便让所有response等权蒸馏。一条[受限多turn分支](https://arxiv.org/html/2605.07725v1)在各response的已采token上读取平均绝对log-ratio，以此调节step指导权重，tool observation本身不进入该token蒸馏项，outcome reward仍单独拥有任务结果。但这份差额只是model-relative proxy，不是完整KL或teacher正确性；所写相邻权重乘积可望远镜化，也不等于保留独立的全路径历史。该Python与有限teacher/student配置中，大teacher的普通指导仍可退步，错误后全mask也会丢掉恢复信息。所有teacher forward、概率读取、工具与训练都付费；状态或proxy失配、质量净收益未过独立验收时，保留普通OPD、outcome RL与原verifier，不由step权重认证泛化、收敛或零成本。<!-- source-family:SF-2026-ARXIV-2605-07725 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12652:start -->
朴素 OPD 把每条 student rollout 独立交给 Teacher，在轨迹之间近似独立、单条反馈已经足够时最简单。稀疏成功任务里，同一 prompt 的多条 on-policy attempts 已形成一个局部 trial-and-error state：成功 peer 提供可行路径，失败 peer 提供结构化负证据。可以冻结 group membership、policy revision 与 verifier result，把两类 peer evidence 共同放入 teacher context，再为当前 trajectory 生成 token-level supervision proposal；Teacher 仍不拥有 reward 或 admission authority。

这种 peer-conditioned guidance 用更多 rollout、额外 teacher context/query 换 instance-adaptive 监督，也会放大同组错误相关、verifier label contamination 和上下文成本。没有可靠 outcome、开放任务无法验证或预算不足时，应回退独立 OPD、离线蒸馏或普通 outcome RL。exact-v1 只支持 Qwen3-4B/8B、每题 8 rollouts 与作者披露的 verl/异步 vLLM/FSDP/BF16 任务，不证明任意 Teacher、开放任务或生产 SLO 下成立。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-12652:end -->

Teacher guidance 也可进入 advantage-signed ratio，而不作为独立 token KL：[一个局部分支](https://arxiv.org/html/2602.22495v1)用 `r=(pi_student/pi_old)^α·(pi_student/pi_teacher)^(1−α)` 替换 PPO surrogate 中的 ratio，再与 signed advantage 进入 min/clip，原 reference KL 保留；它改变正负 advantage 的更新压力，近零 advantage 则几乎不带 teacher 信号。公式的 `α=1` 回到 old-policy ratio、`α=0` 为 teacher ratio，原文字端点相反，采用公式而隔离错误叙述；未归一化的几何 anchor 也不是 proper mixture policy。surrogate clipping 不强制真实 ratio 保持硬界，原 log-bound/KL 等价推导不能据此签发 global trust-region 或 DPO 保证。Qwen3 小模型蒸馏的作者实验支持局部启发式，部分指标仍有 KDRL 更好，AIME24 同时参与 checkpoint selection 与评价；teacher query、log-probability 和 clipping 均增加训练费用，省去部署 teacher 不等输出长度或延迟相同。数学保证或净收益未成立时保留独立 KDRL/OPD、普通 GRPO 及原 verifier，不把这一 loss 分支升级为通用收敛定理。<!-- source-family:SF-2026-ARXIV-2602-22495 -->

Student-owned 不必等于每步重新采样。若初始 student 已能覆盖有用 reasoning states，可一次生成完整轨迹、缓存 teacher log-probability，并在每次 update 用当前 student 权重重算自己的概率与 advantage；冻结的是采样 support，不是训练信号。这种 semi-on-policy 分支避免持续追随一个正在变化、可能与 teacher 更不相容的分布，但也放弃发现新状态的机会。初始轨迹太弱时，普通 fresh OPD 仍更合适；teacher-rollout 替换与只保短 prefix 也不是同一个对照。<!-- source-family:SF-2026-ARXIV-2610-11291 -->

[17 对模型的受限比较](https://arxiv.org/html/2610.11291v1)中，14 对在共同训练 horizon 的 AUC 上受益；teacher/student top-token overlap 是相关传感器，不是跨域准入阈值。一次性生成、teacher scoring、缓存重用周期及完整 reasoning-stage coverage 都须计入预算，不能仅由减少 fresh rollout 推出端到端加速。摘要与正文的部分最大提升口径尚未消解，不采用该数字；结论只保留 frozen support 与 fresh support 的条件分支。

当 OPD 停滞时，还应分开“剩余分布差异很大”与“当前 loss 能提供有效更新”。理想化 full-KL flow 可把 detached per-prefix 梯度与采样状态 occupancy 的变化分开；相同 residual loss 下，梯度强度、方向及 occupancy 项可能不同。因此预裁剪 minibatch 梯度范数平方除以 residual，只是带 sampling variance 的诊断 proxy，不等于 population 梯度能量，更不等于 AdamW 实际步长。<!-- source-family:SF-2026-ARXIV-2610-11247 -->

[受限失败分析](https://arxiv.org/html/2610.11247v1)使用 top-16 surrogate、有限步数与每条件单次主训练，surrogate 可为负，不能将其称为完整非负 KL 的衰减。成功与停滞均可能只有很小参数位移或很高表示相似度，故它们不证明表示容量的因果上限；理想 flow 的 shared-support、stopping/masking 与光滑性假设也不覆盖任意大 teacher。诊断和额外 teacher/rollout probe 均付费；先定点区分 objective、更新信号与 occupancy，再决定换 teacher、support 或预算，不能仅凭“teacher 更大”或一个梯度 proxy 宣告不可学习。

全参数 OPD 让每个位置都能接收 teacher 分布监督，仍是无需预选参数支持的直接基线；但监督稠密不表示最终每个参数都发生可见改写。比较同源 checkpoint 时，应先固定保存精度和可见差值阈值，再分别测坐标变化、数值 rank 与谱能量：终态小差值可能含舍入或沿路径抵消，谱集中也不是精确低秩。它们不证明每一步梯度稀疏、能力只在少数参数中，或换掉自适应 optimizer 仍等价。

[受限 OPD 子网对照](https://arxiv.org/html/2606.13657v1#S4)先从一次完整训练的最终差分发现 mask，再从同一 source 重跑，屏蔽外部梯度并防止 weight decay 改写冻结坐标；与同密度随机支持比较，才检验所选坐标是否有功能用途。这不是训练前免费发现，也没有省掉 rollout、teacher 或承诺稀疏 kernel 加速；局部 AdamW/SGD 反侧尤其不支持从“末态稀疏”直接移除自适应更新。完整发现与重跑、差分精度/阈值、优化器状态和任务回归都计费；支持不稳定或质量费用回归时，保留全参数 OPD、已验证的参数高效适配与原 outcome RL，不由一张末态谱图批准普遍压缩或新能力来源。
<!-- source-family:SF-2026-ARXIV-2606-13657 -->

### Dense Teacher Signal 也会沿序列失去可教性

On-policy distillation 让 teacher 在 student 自己的 rollout 上提供 dense feedback，缓解离线分布偏移；但 prefix 尚在双方共同 support 内时信号可学，suffix 随 policy divergence 增大后可能逐步失去 teachability。训练需要按位置监测 support overlap、teacher-student divergence 与梯度有效性，而不是把整条序列平均。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13643 -->

局部可教性指标仍依赖模型和任务，不代表 suffix 永远不可学习。后缀信号退化时，应缩短 rollout、增加中间 anchor、混入离线高质量轨迹，或回退 prefix-level distillation。

多轮交互的 teacher support 还可通过两种不同的 curriculum 恢复。前向扩展只先开放短 student prefix，再逐渐增加深度；反向扩展先由 teacher 沿已验证成功轨迹导航到近终点状态，student 接管后缀，再逐步把接管点向前移动。二者改变的状态分布和采样责任不同：前者限制 student 尚不能被有效监督的深度，后者依赖 teacher 成功前缀与环境重放，不能统称为纯 on-policy 采样。<!-- source-family:SF-2026-ARXIV-2604-24005 -->

反向 curriculum 额外支付 pass@10 成功轨迹筛选、teacher action 和 reset/replay 成本，还可能只覆盖 teacher 擅长的路径；应绑定 teacher/student、任务与接管 frontier，分别比较监督有效性、环境调用与终局 outcome。[exact-v1 §4–5](https://arxiv.org/html/2604.24005v1)只支持给定师生和 ALFWorld/WebShop/ScienceWorld 的受限实验，不证明成功前缀是开放环境真值或任意任务可超越 teacher。环境不能重放、teacher 无可靠成功路径或预算不足时，保留前向短 rollout、普通 OPD/离线监督和独立 outcome gate。

### On-policy Distillation 需要统一停止语义，并让 Teacher 有退出条件

Student 与 teacher 使用不同表面 EOS token 时，逐 token distillation 会把“应该停止”误写成“token 不一致”，导致正确终止动作被惩罚。训练合同应先把多个表面 token 映射到同一个 semantic stop class，再由 decoder 保留各自词表身份；仅扩大推理解码的 stopping set 不能修复训练梯度。

假设同一前缀下，教师给一种停止标记 0.6 的概率，学生给自己的两种等义停止标记 0.2 和 0.4。合成“停止或继续”两个事件，双方都是 `(0.6,0.4)`；硬把教师的停止只对到学生第一项，就会在停止总概率已经一致时仍推动学生重分这 0.6。只有两种标记在当前任务里真的触发同一后果，才应合并。若一种结束整段对话，另一种只是交给工具继续执行，这个映射反而会抹掉要学的动作差别。

<!-- source-family:SF-2026-ARXIV-2609-20511 -->

Teacher 也不应永久留在控制环。先独立优化 privileged teacher，再持续测量 student discrepancy 与任务 success；只有二者达到预注册 gate 且不再改善时，controller 才可退休 teacher，并保留重新启用条件。这样把 privileged information 从永久 authority 降为有生命周期的训练 actuator，代价是双模型成本、退出阈值和回归监控。现有证据只覆盖作者的 agentic RL 与 OPD 设置，不证明任意 teacher 可以安全退休；student 回归、环境漂移或 semantic-EOS 映射失效时，应恢复 teacher/离线数据或停止更新。<!-- source-family:SF-2026-ARXIV-2609-20784 -->

### Low-fidelity Exploration 不能直接成为 High-fidelity Objective Artifact

当大量候选最终都会被丢弃时，探索阶段可以用低精度/低 fidelity policy 扩大 seed search；但进入 gradient 的
trajectory/target 必须由 objective-compatible policy、precision 和 solver 重建，并保存 seed、ranker、precision、
policy revision 与 regeneration evidence：

```text
low-fidelity candidate exploration
→ rank / retain extreme or informative seeds
→ high-fidelity deterministic regeneration
→ verified training target
→ policy update
```

这减少的是 rejected-candidate generation cost，不证明低精度 trajectory 本身适合训练。Rank order 若随精度变化，
探索会系统性丢弃真正高价值 seed；重建也可能失败。FP4 Explore/BF16 Train 是 diffusion RL 的 Experimental
case，不能外推所有 autoregressive rollout。

低成本代理还可以不直接输出 trajectory，而只输出相对于自身 anchor 的 **policy-update artifact**，再由主模型
用匹配 anchor 校准这份相对变化。它比复制代理的绝对分布更接近“转移 post-training delta”，但主模型必须保留
接纳权：model family、tokenizer、support、anchor 和 domain 任一不匹配，都可能把代理偏差放大成更新方向。
因此 proxy update 只能先作为 proposal，经主模型 likelihood、任务 verifier 与 high-fidelity canary 验收后进入
objective；没有匹配 anchor 或可验证 outcome 时，重新生成 high-fidelity trajectory 仍是更清晰的基线。

结构化 pruning 之后也不能默认沿用原 policy 的离线 distillation 分布。剪枝改变了 student 可达状态与失败模式；
只在 teacher/offline trajectories 上恢复容易覆盖旧的成功路径，却看不到 pruned policy 自己会进入的错误状态。
一个受限恢复分支先从当前 pruned policy 生成 on-policy rollouts，再按 failure type 和 horizon 控制 curriculum，
最后由 verifier 决定哪些 trajectory 可进入 update。它用更多在线生成与非平稳数据换取 state coverage；稳定、
已覆盖的分布仍适合便宜的 KD。Pruning revision、rollout policy、failure taxonomy、horizon 与 verifier 必须共同
进入 artifact identity，不能把短期恢复分数写成原能力已完整重建。

恢复反馈还可反过来决定下一次剪哪一层，而不只在一次性选完结构后修参数：沿当前student轨迹收集层前后表示变化，并用固定残差gate的loss梯度估计局部恢复敏感度，逐层删除、短恢复、重新排序。[有限删层对照](https://arxiv.org/html/2610.25679v1#S4)支持这种选择与恢复的耦合，但gate梯度不是删除后能力损失的精确预测，teacher还额外消费正确答案；两路信号的归一与权重也影响选择。相同update数不等相同深度、token或总计算，逐层校准、完整teacher评分和质量回归均付费。恢复信号失准或构建预算无法摊销时，一次性删层加固定恢复、少删层或原模型仍合理，不由更短输出宣布能力无损或服务整体更快。<!-- source-family:SF-2026-ARXIV-2610-25679 -->

### 固定 Offline Support 不能被无限次重复消费

固定旧policy的数据还会改变baseline的语义：在on-policy期望中，action-independent baseline可改变方差而不改期望梯度；把采样分布换成另一行为policy后，这项抵消不再自动成立。[一项受限分析](https://arxiv.org/html/2610.25725v1#S3)在确定转移、自回归和指定trajectory-update类中区分两条路：完整trajectory importance ratio恢复期望梯度，却有长时域方差成本；KL配合对其完整正则化return的适当组均值baseline，可让相应KL正则目标的最优点仍为驻点，但不恢复任意当前policy处的原梯度，更不证明实际优化收敛。其优势消失依赖逐轨迹最优条件，不能直接移到随机工具环境；有限样本保证还依赖support、可实现性和coverage。故复用rollout时应绑定行为policy、完整return/KL、baseline及实际update对象，支付概率重算、coverage诊断与独立质量验收成本；条件不成立时，保留受控IS、较保守离线拟合或刷新on-policy数据，不把“无IS也有一致性”读成无需分布检查。<!-- source-family:SF-2026-ARXIV-2610-25725 -->

同形的组内相对更新，也可能来自不同目标，而不代表离线样本自动恢复了原policy gradient。先冻结旧policy，以reward差与相对旧policy的log-ratio差构造成对平方一致性loss，只在旧参数处取一次梯度，可得到不含std归一和clipping的组内减均值更新方向，差一个正比例系数；这份经验loss可对给定样本定义，不要求它们刚由当前policy采出。[受限重解释与反侧](https://arxiv.org/html/2509.24203v1#S2)同时要求分清另一条桥：其最优点对应KL正则reward最优仍依无限样本与充分支持，一步梯度或固定旧数据不能继承该最优/改进保证。即使去掉IS乘子，比率仍可用于更新限幅，不能连同行为policy和概率身份一起丢弃。固定数据可趋次优，换组人口、baseline或权重也已改变实际surrogate；全部采样、概率重算、筛选、同步及独立质量回归仍计费。支持不足、漂移或稳定性不合时，刷新on-policy数据、保留受控IS或更保守更新，而不由一种代数解释批准任意旧轨迹无限消费。

<!-- source-family:SF-2025-ARXIV-2509-24203 -->

### Weighted SFT 何时能替代 KL-Regularized RLVR

先固定一道题，令参考策略为 `q`，完整回答的奖励为 `r(y)`，偏离参考的 KL 代价系数为正数 `β`。按前面 RLHF 的最优策略关系，在归一化常数有限时，目标分布满足 `p*(y) ∝ q(y) exp(r(y)/β)`。所以从 q 采样后，用 `exp(r/β)` 给每条回答的负对数似然加权，相当于在期望中按目标分布训练，差一个与学生参数无关的常数。跨题时这个常数可能随题目改变；若要保持原来的题目权重，要按题归一。

例如 q 生成“带依据的正确回答”的概率为 1/4，另一类为 3/4。两类奖励若分别为 `β log 3` 和 0，权重就是 3 和 1，加权后两类各占一半。这不要求每四次采样必有一次成功；若离线池恰好没采到第一类，重权不会凭空造出这类监督。即使两类都在，原目标相当于缩小 `KL(学生 ‖ p*)`，加权模仿却缩小 `KL(p* ‖ 学生)`。能表示目标且能求到全局最优时二者同解，不表示有限模型的梯度或训练轨迹相同。

当 reference policy 固定、reward 可在其 support 上计算且优化目标确实是 KL-regularized expected reward 时，可以把目标投影成从 reference 采样的加权 SFT；这把 rollout/update 回路换成一次离线监督，降低系统复杂度。等价边界由 reference support、importance weight 和有效样本量共同决定：目标策略需要的区域不在数据中，或权重集中到极少样本时，one-shot projection 无法复制 on-policy 探索。

因此 weighted SFT 只拥有已覆盖 support 内的低成本替代权，不能把一次加权拟合宣称为通用 RL。ESS 过低、reward 随策略变化或环境反馈会改变状态分布时，应回退 on-policy rollout、迭代数据刷新或更保守的 KL 约束。现有 exact-v1 理论与实验只支持其固定 reference 和披露任务。<!-- semantic-body-binding:SF-2026-ARXIV-2605-02469 -->

标准 reverse-KL 蒸馏也可改为一种保持目标分布、改变拟合几何的条件分支。给每个固定 response 赋正权 f，分别把 teacher/student 的 `exp(f·logπ)` 归一化成诱导分布 P；在分区函数存在且同 support 的前提下，`P_student=P_teacher` 仍唯一指向 `π_student=π_teacher`。组内中心化 `f·log(π_student/π_teacher)` 后作平方损失，会消去 prompt 级未知 partition ratio；它不要求 token 逐位置对齐，但必须声明共同 response 对象、各自 scoring 及采样 support。

无 importance ratio 指采用了这项不同损失，不是离线样本无偏估计原 policy gradient；全 support 下的 global zero-loss 目标也不证明有限参数/样本、截断 decoder 或 Adam 实际收敛。长度权 `f=|y|^(−alpha)` 在一个 student/两个 teacher 数学实验中改变结果，最佳 alpha 随 teacher 变化而非单调。它增加 teacher sequence scoring、组统计和权重调参成本；support 不足、loss/能力漂移或 teacher 不是可信目标时，保留标准 OPD/offline KD、刷新 rollout 或外部 verifier，而非由理论最优点宣称训练稳定。 [必要机制与反证](https://arxiv.org/html/2609.21432v1)。<!-- source-family:SF-2026-ARXIV-2609-21432 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-11956:start -->
离线偏好对便宜、可重放，也不依赖在线 environment；当更新幅度小、数据 support 仍覆盖当前 policy 时，多轮消费同一批数据可以提高样本效率。但 policy-gradient 会同时改变正负样本相对当前策略的 likelihood：epoch 或 learning rate 继续增加后，policy 可能已经离开这批固定样本能够约束的区域，即使组内 advantage 方差仍稳定，importance ratio、sequence log-prob variance 与正负 likelihood drift 也可能持续放大，最终表现为能力 collapse。

因此训练控制面不能只用 reward 或单一 loss 决定继续更新；同一个 gate 应共同约束 `epoch / learning rate / importance ratio or log-prob variance / positive-negative likelihood drift`，并绑定 dataset、sampling、base/policy revision 与 evaluator identity。它们是 support drift 的诊断信号，不是充分的提前预警器；任一指标越界时，应停止或回滚 checkpoint，再根据约束选择更保守的离线更新、稳定的 distillation，或补充由当前 policy 产生并经 verifier 验收的在线 rollout。前两者保留可复现性与低环境成本，后者换取新状态覆盖，却新增执行成本、非平稳性和 verifier 风险。

exact-v1 证据只覆盖固定 CodeNet 正负提交对上的离线更新、Qwen / DeepSeek / CodeLlama 模型族，以及 MBPP / APPS 评测。它支持“同一 recipe 的稳定性依赖模型与更新轨迹”，但不证明上述指标能充分预测 collapse，不证明 negative sampling、clipping 或在线数据可以通用修复，也不能外推到自然语言、工具轨迹或其他 reward contract。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-11956:end -->

### Outcome-routed Update 先分支，再做 Group Calibration

Uniform online policy distillation 会让 teacher 对已正确样本继续提供高熵噪声，也无法区分“保持正确”和“修复
错误”。一种分支先由 outcome verifier 区分 correct/incorrect：正确样本约束 student 自身分布，错误样本再
吸收 teacher signal，最后在 group 内校准 sample weight。它新增 verifier error、branch imbalance、teacher bias
与 group-composition dependency；稳定 offline distillation 或可靠 demonstrations 仍是低复杂度方案。
SCOPE 提供受限机制证据，不构成跨任务最优 OPD recipe。

thinking-enabled reasoning 中，on-policy self-distillation 不应默认承担错误纠正；对 correct/incorrect rollout 分组后，证据更支持把 OPSD 放在 SFT→RLVR 之后作为压缩已学会轨迹的条件阶段。Admission owner 只允许已验证正确的 rollout 进入 compaction，错误轨迹回到 RLVR/teacher correction；否则 hindsight supervision 会把错误路径压进参数。代价是额外分流/verifier 成本，短输出或可靠 teacher 能提供局部纠正时原 OPSD 路径仍可成立。

证据限于 thinking-enabled 数学推理和作者 correct/incorrect split；不证明 OPSD 对所有模型、任务或短 thinking-disabled 输出只能做压缩。 TRAIN-SFT 解释 distillation objective；TRAIN-GRPO 拥有 post-RL pipeline position 与 rollout admission。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06188 -->

### Selective Distillation 还要区分“需要纠正”与“与任务有关”

跨 tokenizer 的 decoded-text alignment 只建立可比较的 span，不会自动规定其中每个 student token 的 credit。可将同一chunk的 signed teacher–student log-probability gap按student uncertainty与局部teacher-score平滑度分配，归一后保留chunk总advantage；没有对应teacher信号的位置再对初始student加独立anchoring，避免共享参数更新无意带走这些位置。[CAST 的有限对照](https://arxiv.org/html/2610.13257v1#S3)支持把correspondence、credit和absence处理拆开，但smoothness不是正确性，局部allocation最优不是无偏policy更新，采样token上的clipped KL也不是硬保留保证；同tokenizer的实现采用全位置reference KL，不能照搬未对齐集合为空便无需正则的结论。retokenization、chunk映射、entropy/teacher scoring、初始SFT和anchoring都计费，更多rollouts或更强anchor并不总更好。映射或teacher资格不成立、质量退步时，保留均匀chunk credit、同tokenizer蒸馏与原reference，不能由文字对齐批准概率事件或旧能力完全保持。<!-- source-family:SF-2026-ARXIV-2610-13257 -->

筛选 disagreement 之前，还要看概率尺度。相同的 teacher/student log-ratio 可能来自两边都很小的概率，也可能来自一边占有显著概率质量；只按比值排序会把这两种监督等同。一个分支以两概率的 logarithmic mean 的幂乘上 absolute log-ratio 排名，每个 response 保留固定数量，但 loss 仍用原 signed signal、未选 token 仍保留在 context。β=1 对应 absolute probability gap；它改变监督位置，而不把概率当成正确性。<!-- source-family:SF-2026-ARXIV-2610-11659 -->

[低低概率替换及同数量随机对照](https://arxiv.org/html/2610.11659v1)支持这一选择维度，但 β 过大也会压掉单边有价值的分歧，逐项数学 benchmark 并非全部提高。完整 generation 和 teacher scoring 仍需执行，20%/40% 的 loss retention 不是对应比例的训练或 teacher 成本节省。原 full-token OPD 或简单 disagreement 在预算充足、尺度校准不可靠时继续成立；随后再判断监督是否 task-relevant，不能用概率规模替代任务因果贡献。

Teacher/student disagreement、entropy 或低概率能指出某个 token **难学或尚未学会**，却不能证明这份监督由
当前任务条件决定。若只按 optimization need 选择，有限 token budget 可能花在风格、通用语法或 prompt 表面
变化上。一个实验性分支固定 student on-policy rollout，并为同一 source prompt 构造 meaning-preserving
paraphrase 与 task-changing counterfactual，比较两个干预对每个 token distribution 的影响：

```text
student-owned rollout on original prompt
→ score the fixed tokens under original / paraphrase / counterfactual
→ task-changing sensitivity - surface sensitivity
→ select a bounded token subset
→ teacher supervision only on selected positions
```

这是一种 **task-relevance proxy**，不是 causal credit。Counterfactual 可能同时改变 difficulty，paraphrase 可能
并不严格等价，top-k-with-residual divergence 也只是 full-vocabulary distribution 的近似；生成、验证三元组还会
把额外模型与数据成本移到训练前。它与 outcome routing 是不同层：outcome verifier 先决定该 trajectory 是否需要
teacher correction，selector 再决定有限监督预算落在哪些 token。稳定 demonstration、full-token OPD 或简单
disagreement mask 在任务同质、预算充足、contrast 难可靠构造时继续成立。

CROP 在两个 Qwen teacher/student 组合、数学训练 prompt、固定 10% nominal token budget 下提供受限实验，不能
证明 counterfactual selector 可跨 domain、model family 或长 Agent trajectory 泛化。应同时报告 triplet validation
通过率、构造成本、selected-token coverage、teacher calls、下游 outcome 与 no-selection baseline，而不是只保留
六个 benchmark 的 aggregate headline。

Selective distillation 还可能遇到另一类冲突：teacher 在局部 token distribution 上更强，却把 student 当前已经形成
的正确 reasoning progress 拉回到另一条风格或路径。仅按 teacher/student disagreement 选段会把这种分歧误当成
“需要纠正”。一个实验性分支可在 segment boundary 估计 continuation solve probability，以增量 process reward
表示该段是否推动终局，再只在 teacher direction 与 progress direction 一致的 segment 上蒸馏：

```text
student on-policy response
→ segment boundaries + repeated continuation rollouts
→ estimate incremental solve-probability change
→ rank within-response teacher/progress conflicts
→ mask a bounded conflict fraction
→ reverse-KL distillation on retained segments
```

它以额外 rollout 和 verifier cost 换取“不要为了模仿 teacher 破坏已有进展”的保护，但 solve-probability estimator
本身方差大，segment 划分、rollout 数、mask fraction 与 verifier bias 都进入 objective identity。数学可验证任务上
的受限增益不证明开放式 Agent trajectory 也有可靠 process signal；当 continuation cost 太高、verifier 不可信或
teacher 就是目标分布时，full-response OPD 与 offline distillation 仍更简单。

如果同题组已提供正确参照，定位信号还可来自当前模型对正确/错误回答的对照反思，而不为每个segment重采continuation：reflection分别给teacher提供纠正idea、给训练器提供原错误回答中的exact-substring quote；teacher仍在student已采prefix上评分。quote是可错的对齐anchor，不是首错oracle；一条[受限分支](https://arxiv.org/html/2605.28014v1#S3)对匹配成功的错误回答只保留quote起点之后的suffix监督，匹配失败回full-response，正确回答保全token。约半quote可匹配、OOD仍低于GRPO，不能据此证明反思已定位真正错误或后缀均应纠正。须保存参照的verifier资格、idea/quote两个消费者、char/token对齐与失败路径，并计入反思和teacher前向费用；无正确参照、定位不可靠或质量回归时，保留原outcome训练、可信固定监督或已验full-response蒸馏，不用反思文本替终局结果签字。<!-- source-family:SF-2026-ARXIV-2605-28014 -->

### Advice 的预测敏感性可以选择监督，但不证明执行因果

在advisor训练中，teacher correction还可能改善“怎样说建议”，却没有改变冻结外部executor的行为。可以先让reflection提出待修正决策，再由更新前advisor对**同一条已记录executor response**分别在有/无已发advice的context下评分，用平均log-likelihood差的绝对值选择整条advice决策。该contrast不需要executor logits或额外executor rollout，却只是advisor的预测敏感性proxy，不是executor行为的因果反事实。Original abstention的两context相同，contrast恒零，必须另保留其被reflection发现的漏建议机会。

一个受限实现用从其他任务移入、但不真正发送的donor advice校准固定阈值，再对选中决策加feedback-conditioned self-distillation；原GRPO仍使用每个episode原来的advantage，不按选择器重写reward。AdviSD的[§4–7及AppendixE](https://arxiv.org/html/2609.38142v1)中matched-count random对照支持选择内容的作用，但数量只在各自rollout的episode内匹配，不是同一批决策的成对干预；shared-parameter分析假设fixed/stationary teachers，不证明changing-teacher GRPO–AdamW收敛。跨executor迁移及某些多步任务仍弱于专门训练或纯GRPO。它新增reflection、双路评分、阈值校准与API版本成本；预测不稳、advice无可靠作用或外部executor更换时，应重新校准或回退纯outcome RL、已验证advice和不监督，而不是因teacher更像正确文本就认为执行改善。<!-- source-family:SF-2026-ARXIV-2609-38142 -->

选择门也可以来自预先声明的辅助 criterion，而不是 advice 的预测敏感性：只在某个 turn 未满足该 criterion 时，把反馈贴在该 turn 前，让停止梯度的同权重 teacher 重评分 student 原有 prefix，并只对该 turn 蒸馏；对应 criterion 的普通 RL reward 则继续负责保留与精炼，不用局部 KL 代替原任务 outcome。[Targeted Guidance 的受限编码实验](https://arxiv.org/html/2611.05266v1#S4)中，始终加反馈或去掉对应 reward 会出现退步，适量局部指导才较好兼顾样式与 coding；过大蒸馏权重仍会伴 entropy、长度上冲与 pass-rate 塌陷，包含 thinking tokens 的监督也只在所测设置减少 criterion 摇摆。Teacher 多读一句提示不保证每个状态更优或不改其他行为；全部 criteria 已满足时辅助项消失，更不证明神经策略会到达全局最优。反馈设计与预检、judge、额外 teacher 前向、全词表 KL、权重搜索和原任务回归均付费，末段训练步的波动也不是独立重复的保持能力证书。准则冲突、提示不可靠、异步陈旧或主任务质量退步时，关闭或收窄辅助指导、保原 outcome RL 与可信监督，不由局部格式改善批准一般推理增益或无偏收敛。<!-- source-family:SF-2026-ARXIV-2611-05266 -->

### Teacher 的绝对分布与 Post-training Delta 是两种监督对象

普通 OPD 在 student rollout 上逼近强 teacher，适合“teacher behavior 本身就是目标”的场景；若 teacher 是
同一 base 经 reasoning RL 得到，绝对分布还混合了 base 的语言/style prior。可以引入 matched teacher-base，
把每个 token 的监督拆成 `log π_teacher - log π_teacher-base`，再用普通 teacher/student direction 作为 sign Gate：

```text
student-owned on-policy prefix
→ teacher / matched-base token log-ratio delta
→ centered magnitude under a declared vocabulary support
+ teacher/student direction gate
→ clipped policy update
```

它试图转移 post-training change，而不是宣称 delta 等同“reasoning knowledge”。Matched lineage、tokenizer/template、
top-k support 与三份 checkpoint 都进入 objective identity；base 不匹配会把 architecture/style 差异误当能力增量，
sign Gate 也可能丢弃有效反向信号。绝对 OPD 在没有 matched base 时更简单，outcome RL 在需要 environment
exploration 时仍是独立分支。OPD² 的作者实验只支持其 Qwen/Gemma、短程训练与指定 benchmark 合同。

但 matched-base 的 log-ratio 仍只量相对变化：设 teacher 与 base 在两个候选上的分布分别为 `(2ε,1−2ε)` 和 `(ε,1−ε)`。当 ε 从正侧趋近零，第一个候选的 log-ratio 仍为 `log 2`，相应局部更新可以不变，两个分布的 JSD、KL 与可观察行为差异却趋近零。若还有其他候选且其余质量分配不同，仅看第一个候选并不能判断全分布接近。逐 token 全量蒸馏可能把“几乎没有行为意义的方向”也当密集奖励。一个有条件的修正是在 student 实际到访的 prefix 上计算 teacher–base divergence，只给高差异状态监督；这需要额外记录选择阈值、候选 support 和被屏蔽比例，也可能丢掉小而重要的变化。Direct-OPD 在教师行为差异普遍显著、数据稀少时仍是合理基线；选择性分支只在作者两组 teacher pair、四种 1.7B–8B student 和数学任务的八种设置中胜出七种、持平一种，不能推为跨领域最优。<!-- source-family:SF-2026-ARXIV-2609-29142 -->

比较 teacher 的绝对分布与 base 变化之外，还可比较同一冻结模型在正确和错误 privileged contexts 下的分布。固定 student 自己生成的 prefix，由两个 self-teachers 重评分同一 token，对正确上下文做 attraction、对错误上下文做 repulsion；在 balanced reverse-KL 的解释公式中，共同 student 项严格抵消，留下半个 log(p_correct/p_incorrect)。这只是一条条件监督方向，不是 token correctness verifier：两 context 共同携带的风格偏移能抵消多少，取决于它们实际共享多少偏好，不能从代数消项推出纯正确性 credit。它与前述 verifier 决定 outcome sign、teacher 仅调节幅度的 RL 分支不同，不应暗中替换后者的 authority。

两路评分、correct/incorrect context 采集和有界长度都增加成本并限制训练人口。作者只在 group 同时提供两种上下文时蒸馏错误 rollout，teacher 始终冻结、没有辅助 GRPO；实际训练使用 sampled-token generalized JSD，因此 reverse-KL 的精确 log-ratio 恒等式不能直接当全部实验 loss。Qwen3-4B 数学与 Anagrams 的受限结果中，单边 repulsion 可激活原有 thinking 却未超过初始 thinking 基线，随后长度增长与截断导致崩溃；已 thinking 的 Anagrams 上 attraction 本身也可改善，去掉 thinking context 会改变长度。token credit 池化/打乱又削弱训练收益，不能把效果缩成单一模式切换或长度因果。评估 mean@4 不是 pass@4，跨训练 seed 不确定性与硬件/精度未披露，不构成普遍稳定性证明。Context 不可信、两侧缺失或成本不合算时保留已验证单教师、outcome RL 或不更新；最终正确性仍由外部 checker 和 holdout 判定。 [必要机制与反证](https://arxiv.org/html/2609.21561v1)。<!-- source-family:SF-2026-ARXIV-2609-21561 -->

还要查给同一条轨迹打分的反馈从哪里来：若评论先读取被打分的轨迹，轨迹变化同时改写 token 与评分条件，likelihood 差可以反映它多像自己的评论，而非这个动作更有价值。改从同题的另一条独立轨迹构造反馈可以切断这条直接依赖，却不自动获得有效信用。[受限反证](https://arxiv.org/html/2608.09263v1#S5)在 gpt-oss-20b / AIME 2025 上分别验分数是否跟踪 outcome、反馈构造如何改变比较、训练目标实际强化什么；最大配对比较是单 seed、共同更新点的五套完整 token-score 方案与 outcome-only，对照不分离每个 loss 组件，也不能由局部 logit 形状推断参数梯度。反馈生成、交叉评分、全部训练和独立结果回归都计费；信用未证或训练退化时，保留外部 verifier 与 outcome-only、或关闭辅助项，不由分数能动就授予价值解释。 <!-- source-family:SF-2026-ARXIV-2608-09263 -->

对照两种 teacher contexts 可以消去共同 student 项，却还没有回答 baseline teacher–student 差异中有多少只是 teacher 对提示的正常漂移。一条受限分支固定 student 实际 rollout 与每个 prefix，由同一冻结 teacher 分别读无额外上下文及正/负干预；按该 token 的 log-prob 上下变化，围绕 baseline teacher 构造放宽的区间。student log-prob 在区间内时不给更新，区间外只保留到最近端点的有符号超额，而不是把整个 teacher–student 差值都当能力 credit。干预只用来估计参照变化，不直接作为 student 的 privileged 输入；这与先前双 teacher 对比、任务/改写 counterfactual 与 divergence 选点是共存的过滤分支。

这个区间来自有限 prompts，不是统计覆盖保证、token correctness verifier 或知识/风格的可识别分解；放宽系数和 probe 内容会过滤有用信号，reference-solution probe 在受限结果中甚至低于初始 student。两组 Qwen 数学训练的平均收益与全局优势缩放、同稀疏度随机 mask 对照提供局部支持，但强 TSD 阈值对照已接近该结果，未披露跨训练 seed 不确定性，不能据此签发“只学能力”的因果结论。每 token 两次额外 teacher 评分并非免费：同硬件计时只在较小 teacher pair 更快，30B teacher 两种 student 反而更慢，长度变化也参与总成本。probe 不可信、保留量过小或端到端预算不合算时，保留普通 OPD、已验证的其他选择性监督或不更新；正确性仍由独立 outcome/holdout 验收。 [必要机制与反证](https://arxiv.org/html/2609.21619v1)。<!-- source-family:SF-2026-ARXIV-2609-21619 -->

Teacher 在单图的预测分布可被拟合，却不自动约束学生怎样随视觉证据改变。一个受限分支固定原图生成的 student prefix，在原图和局部编辑图上分别匹配 teacher 端点，再比较两 world 的 log-prob 变化，把归一后的相对变化另作蒸馏 target。第二项会消去两 world 共享的加性 logit 偏移，但不能清除所有 teacher 错误；编辑 world 评分也不是该 world 独立采样的 on-policy 历史。Pair、question、shared prefix、teacher hint 与更新 identity 都须保留，不能把答案一致或 teacher 变化当真实视觉因果。

CW-OPD 的受限 pair/λ=0 对照支持这条目标分工；同向扰动对 transition 不变，反向 teacher 错误仍可使它更差，endpoint 还会接收共同偏差。VLM 编辑验收不认证严格单变量干预，部分任务反退与主 EMA/固定 teacher 扰动实验人口需分开。Pair 生成过滤、两 world 评分和 trainable vision 增加成本；先看双正确率及实际 hold-out 能力，不用低 flip rate 掩盖两边同错。编辑无法保义、teacher 对视觉变化不可靠或预算不合算时保留普通 OPD、可信 grounding 监督或不更新，不由跨 world 匹配自签“学到了 why”。[必要机制与反证](https://arxiv.org/html/2609.38777v1)。<!-- source-family:SF-2026-ARXIV-2609-38777 -->

上述分支监督两 world 的相对响应，但强 teacher 也不能直接替学生读取图像；提高学生对一切扰动的敏感性，又会把无关变化当证据。另一条分支固定原图的 student response 与 prefix，用 teacher 在原图/遮挡图对同 token 的概率下降选择 contrast 位置：只在这些位置放大学生两图分布差异；另对预期保义的轻噪声图收缩差异。Teacher 提供选择与权重，学生自己的两路响应形成辅助目标，不是 teacher 标出 token 真值，也不把遮挡与轻噪声的角色互换。

S-OPD 的受限 count-matched random 与全 token 对照显示，contrast 并非越广越好；mask 可能毁掉目标、noise 也未逐实例认证保义。文本 oracle 补充会改变输入接口，gap 下降有时还来自 oracle 条件变差，不能独立证明感知电路修复。额外 teacher 遮挡评分、学生两种 view 与调参都付训练成本，部署 module 不变不等总预算相同；部分任务/配置仍回退。视觉 gate、扰动语义或 hold-out 不可靠时，保留普通 OPD、可信视觉标签/少量辅助目标或不更新，分别验最终答案、证据利用和端到端训练成本。[必要机制与反证](https://arxiv.org/html/2609.39120v1)。<!-- source-family:SF-2026-ARXIV-2609-39120 -->

同一种视觉扰动也可能在不同样本上要求相反约束，因而可以把候选图的构造与监督角色的分配分开：先用一次更新内冻结的audit policy在原图和扰动图各采样若干答案，只有原图答案奖励足够高且两侧可解析时，才按观测到的奖励下降给这对图分配软权重。下降较大时要求学生对视觉改变保持足够响应，下降很小时限制不必要漂移；固定原图已生成的response与prefix，在两图下重评分同一tokens，把原图log-prob作为stop-gradient anchor，以sampled-token divergence surrogate执行两种margin，原clean-image outcome RL仍独立保留。[一条受限的逐pair分责分支](https://arxiv.org/html/2607.13931v1#S3)因此不先把所有遮挡定义为应敏感、所有轻扰动定义为应不变。有限audit采样会把噪声带进角色，低奖励下降也可能来自两侧共同答错或judge盲点，并不认证保义；同一pair的权重还会广播给多条clean responses，不是每个推理token的真实credit。这个surrogate不是精确全词表KL或普遍无偏当前policy估计，较大差异也不保证利用了正确视觉证据。应绑定两图、auditor版本/采样与verifier、clean门和两路margin，在独立持出切片验答案与证据利用；200-step统一敏感warm-up后的局部增益不证明从零即可稳定分责，部分任务反退须保留。成对audit rollout、双view forced forward、所有训练/调参与回归均付费；角色、oracle或净收益失配时，保普通outcome RL、可信视觉监督或较弱辅助项，不由低flip rate或更高平均分批准视觉因果和生产可靠性。
<!-- source-family:SF-2026-ARXIV-2607-13931 -->

### RL Recipe 必须绑定 Optimizer Transform 与 Sharding Layout

相同 GRPO loss 换用 matrix-aware optimizer，并不是只改一个名称。Hidden 2D matrices、embedding/norm/head
可能走不同 parameter router；完整矩阵 orthogonalization 与 FSDP shard layout 还可能冲突：

```text
credit estimator + KL / clipping
→ matrix gradient
→ parameter-class router
→ Muon-like transform or AdamW fallback
→ sharding / collective / checkpoint semantics
→ effective update-scale and outcome evidence
```

Nominal learning rate 在不同 transform 下不可直接比较，update RMS、regularization、fallback 参数尺度、optimizer
latency、memory 与 restart correctness 都要进入 recipe。Muon 在特定 Agent RL 实验中显示的是更大的稳定 update
headroom，而非 spectral transform 的普遍因果优势；后续 matched-scale ablation 也说明收益会被 update magnitude
混淆。AdamW 在成熟 sharding、checkpoint portability 与较小 headroom 时仍是可靠旧分支。

GUI 与 long-horizon tasks 还会把外部 hint、历史错误和跨 step evidence 带进 reward。更安全的层次不是把它们
直接当作 correctness，而是先把 outcome 作为 hard gate，再把辅助 evidence 限定在对应 decision boundary：

```text
verified terminal outcome
→ phase / step identity
→ provenance-bound hint or prior-error evidence
→ bounded shaping / credit adjustment
→ independent outcome and regression check
```

ClawGUI/KnowRL 的环境知识可以帮助探索，但它可能来自同一 generator 或过时界面；MEDS 的历史错误可帮助避免
重复失败，却可能把前序策略、verifier 与环境偏差固化成 reward。Hint、error memory、extractor 与 policy revision
必须分别版本化，并定义 expiry、reset 与 counterfactual no-hint/no-memory slice。Sparse terminal reward 在
verifier 可靠、任务短或辅助证据不可校准时仍更可信；密集 shaping 不能越过 hard outcome gate。

更新配方还可以改变“每一步是否需要新的 rollout 与梯度”。当有限 RL 轨迹中的权重差近似保持方向，一条受限分支用两个 checkpoint 的差向量外推未来权重，再周期性回到真实 reward-grounded RL 校正方向。它并没有证明后续更新都无信息：固定 prefix 的 log-prob 与抽样权重近似线性，不代表所有新轨迹或任意外推跨度仍有效；外推半径过大时质量会下降。对两模型 logits 做外推又是另一种生成分支，不等于得到单模型的未来 checkpoint。

这种 proposal 少做部分真实更新，却增加 checkpoint 读写、跨度选择、评价与优化器状态处理；后者在来源中未充分披露，工程上不能默认为与真实训练恢复等价。DeepSeek-R1-Distill-Qwen-1.5B/DeepScaleR 的受限数学配置支持实际 RL 步数减少，但代码评价有反退，所谓 6.1 倍主要按达到特定 AIME24 质量的实际 RL 步数比较，不能照写成总 GPU 或墙钟免费加速。保存两个参照 checkpoint、外推系数和校验人口；方向漂移、跨度失稳或独立质量回退时恢复普通真实 RL，而不是把几何预测签发为已训练能力。<!-- source-family:SF-2026-ARXIV-2601-04537 -->

另一条演进把 experience extractor 作为独立 policy：actor rollout 产生 success/failure evidence，extractor
形成可复用策略，再由 actor 在新状态中验证和更新。它比 actor 自我反思更能分离角色，却增加 extractor/
actor 共适应、library merge 与 causal attribution；经验必须保留 source policy、environment、适用条件、
supersession 和 rollback，不能只存一段“成功经验”。

经验还可以作为采样时的临时条件，再在训练消费时移除，而不把两次前向当成同一行为分布：从环境轨迹抽取适用条件与内容，经检索、重排和改写提示rollout，更新时却只保留原任务与轨迹。这样产生的是有经验条件的行为样本、无经验条件的训练消费者；[一项受限Agent训练分支](https://arxiv.org/html/2511.10395v1)选择性放宽正信用样本的upper clipping，只是一种探索启发式，不恢复原条件概率或无偏policy gradient，也不证明经验已经内化。应保经验库/检索与改写版本、实际采样prompt、behavior logprob、剥离后的prompt与组人口；终局score参与的步骤judge仍是回顾proxy，不能被另行归一就认证为独立因果信用。环境profile、探索/制题与reference replay、经验建设、两类rollout、外部判分/归因和独立无经验回归均计费，较少训练steps不等全费更低，跨域或部分预算也可能反退。条件身份、信用口径或净质量失配时，保显式可追溯经验、原同条件outcome训练与可信环境检查，不由删prompt、更高avg@8或自进化名称批准无外部资源、任意长程可靠与安全effect。

<!-- source-family:SF-2025-ARXIV-2511-10395 -->

## Rollout 变成服务：Environment、资源与 Policy Freshness

监督与目标身份确定后，扩展吞吐才有清楚的边界。另做一轮同一订单任务的工具版采样：库存通过只读工具取得，第三条回答在拿到库存后暂停，当前 actor 此时已经更新。该工具回执是后续生成的观察，不是该 actor 采样的动作；已保存的半条回答既不等判错，也还不是可用于这一轮三样本统计的完整成员。若允许恢复，前缀、读取的库存快照、各段真实行为概率与停止原因都要跟随轨迹；若原目标只接收同版本的完整组，则按该合同重新采样，不能把续写版本回填给旧 token。

服务层因此要让环境、工具、资源和行为概率可追踪，并把“能调度继续生成”“已完成并评分”“可被本批更新消费”分成不同判断。版本年龄、数值路径和压缩后的 history view 都可能造成 mismatch，不能统一压成一个“旧模型”标签。

当 rollout 延迟、工具环境和 update compute 使用不同资源画像时，同步 colocate 仍最容易证明，却会放大 idle 与长尾。把 rollout 服务化可以独立扩缩，但必须先明确 environment state、policy epoch、trajectory admission 与失败终态，不能让资源调度暗中改写训练分布。

封闭训练环境与公网请求有一个差别：harness 能看到哪些轨迹在等工具，并可估下一批工具结果何时回流、要填充多长的上下文。[Forge V2 的受限披露](https://www.minimax.cn/blog/forge-v2)据此提前调配 Prefill 与 Decode；若已有批次达到训练准入，且版本合同允许尾轨迹跨窗口继续，还可在更新期间保留少量推理资源推进这些尾轨迹。前者要比较预期减少的等待与热切换、再填充和权重切换成本，后者改变尾轨迹何时和在哪里继续，不取消对真实行为版本、组完整性及入批条件的核验。缺少可见的工具进展、预测失准或版本合同不允许跨窗口时，固定配比和同步收尾仍是更可核的基线。<!-- source-family:SF-2026-MINIMAX-FORGE-V2 -->

```text
prompt batch
-> replicate each prompt G times
-> rollout workers generate responses
-> verifier / Reward Model scores
-> validate completed scores and group by declared comparison ID
-> normalize advantages
-> actor computes current logprobs
-> reference computes KL terms
-> clipped updates
-> synchronize new policy to rollout workers
```

系统必须防止：

- Group members 被错误跨 prompt/context、rollout 轮次或 reward 版本聚合；即使问题文本相同，也要回到声明的比较组。
- Policy version 与 old logprobs 不一致。
- Variable lengths 造成大量 padding 或 stragglers。
- Reward service timeout 导致 group 缺样本。
- 更新后的 actor weights 未及时同步到 rollout workers。

这些都可能让 loss 数值正常，却改变算法实际语义。

Agent RL 可以继续把 rollout 执行做成独立 service：trainer 提交 policy/version 与 task，rollout workers
运行有状态环境并返回 token、logprob、transition、reward 与 terminal evidence；trainer 控制 cancellation、
weight swap 和 admission。这样 generation/environment latency 不再阻塞 optimizer phase，也能独立扩缩，
却新增 queue backpressure、stale acceptance、crash replay、exactly-once/at-least-once 语义与 sandbox tenancy。

```text
trainer-owned policy epoch
→ rollout-service admission
→ environment-owned transitions
→ provenance-complete trajectory
→ freshness / validity gate
→ optimizer update
```

多个领域共用异步服务后，快环境还会淹没慢环境。Sequential domain RL、joint mixing 或阶段间 on-policy
distillation 是不同分支：前者隔离 domain interference 却产生 order/forgetting，后者吞吐高却需要显式
mixture control。没有 compute-matched order ablation 时，不能把某一 cascade 配方写成普遍规律。

混合目标还要区别生成数与有效消费数：某域的有效贡献同时取决于环境生成速度和通过 mixed-outcome group filter 的比例，按原始请求数配额并不能保持训练 mixture。消费侧可按 domain-tagged group 的 integer quota 接纳；生产侧则读取累计 admitted count 与目标 quota `q_i` 的归一化比值，对跑得过快的域施加 backpressure，减少先生成再丢弃的浪费。这两侧分别控制“哪些组进入 update”与“接下来生成多少”，不应混成一个抽象调度开关。

配额也不能无限等待慢域：bounded wait 后放松 cap 能恢复进度，却会偏离原定 mixture，必须作为可记录的 fallback，而非声称始终保持目标比例。它与 policy freshness 或 importance ratio 修正是不同对象，不能相互替代。`arXiv:2609.22083v1` 的 Table2 与 §3.4.3 给出这一消费/生产分权，但 mobile/desktop 联合训练结果没有独立消融证明 quota 与 backpressure 各自的因果收益；混合稳定或单域训练时，固定同步服务仍是更简单的基线。[受限来源：MintAct v1](https://arxiv.org/html/2609.22083v1)

<!-- source-family:SF-2026-ARXIV-2609-22083 -->

Quota接纳还可从完整train batch提前到mini-batch，但要分开“rollout已经完成多少”与“此前已经不可撤回地接纳多少”。原train-batch条件可给每个predicate配置逐步收紧的readiness目标，不必让慢source从第一份mini-batch起就满足最终比例；候选还须通过容量guard：对竞争同一批slots的每组类别，未满足quota的总缺额不能超过剩余slot。只检查当前已完成数，会让快域先占满位置，使最终慢域配额再也无法达成。该guard防止这类单组不可行，不是任意交叉约束和未来样本可用性的通用solver；保持最终quota也不保证相同mini-batch次序或optimizer轨迹，原group/reward与freshness资格仍须先成立。

接纳粒度变细以后，存储和搬运也应按真正消费者重组，而不是将同prompt的整份sample反复送给每个rank。可用独立trajectory及模态输入单元建立层级索引，接纳后再按DP平衡/CP切片结果读取；TP-group共享本地重组进程，在各自micro-batch消费顺序中增量pack、发布共享host对象并prefetch到pinned memory/GPU。这样把写入时的逻辑单元与读取时的topology分开，不要求提前固化所有CP切片，也不改变mini-batch更新边界。Storage key仅定位原artifact，不代替group语义、policy身份或GPU传输完成；跨节点TP仍需真实搬运，不能将本地NumPy view称为全链零拷贝。

共享多模态输入还须保存其训练图，而不只保encoded值。[受限trajectory-transfer实现](https://arxiv.org/html/2610.32389v1)将unique input在mini-batch内编码一次、保留encoder graph，向backbone消费者分发detached特征；每份micro-batch反传在该边界停止，按encoding identity累计特征梯度，再沿原route回收、排除TP重复slice，最后反传encoder并更新参数。这保留同一图的各consumer贡献，不证明同key即可合并本应独立随机增强或不同版本的编码。保留图、cache、索引/切片、pack、共享内存与跨rank梯度返回均计费；受测训练avg@n接近不等held-out能力保证，exposed-transfer倍数也不等完整RL训练加速。Quota、复用语义或显存/搬运预算不合时，保留完整batch gate、原trajectory交付与重复encoder计算，不由更细粒度或少一次编码自签算法等价和净降费。<!-- source-family:SF-2026-ARXIV-2610-32389 -->

权重服务还应分开三只时钟：trainer已提交新参数、host relay已收到完整可读副本，以及某个rollout真正安装该版本。可先把权重交给CPU master重分片，再向各生成节点的CPU relay传播，让rollout在自己的安装边界取用，而不让每次发布等待所有生成者。[受限异步实现](https://arxiv.org/html/2510.12633v1)还把未完成轨迹只在同权重版本组内repack，按目标KV容量和可承受decode batch共同判断搬运资格；同版仅是必要条件，缓存布局、位置与完整状态仍要核验。发布完成不让旧轨迹自动变on-policy，释放生成资源也不批准trainer接纳陈旧或不完整group。Relay/版本驻留、部分轨迹池、迁移与失败恢复均付费，平均提速仍可伴最长轨迹变慢；副本未就绪、版本/状态失配或收益不抵搬运时，保留原生成者、完整权重快照和同步交付，不由后台传输批准无偏训练或全故障无损恢复。

<!-- source-family:SF-2025-ARXIV-2510-12633 -->

Rollout 服务也可借用在线推理的暂时空闲资源，但空闲显存不等于可用执行时间。一个受限共服分支为各模型保留独立虚拟 KV 地址域，按需借用共享物理页；线上突发时回收 rollout 页会中止或改派相关生成，不能把原 KV 直接改属另一个模型。计算侧再按当前 TTFT、TPOT 两个余量中更紧的一项，结合 profile 估计，才接纳有限 rollout chunk；仅共享内存仍可能违反 token 间延迟。[ROSE 的有限对照](https://arxiv.org/html/2605.06534v1)用额外借入的 GPU 换更快训练，不证明同 GPU 预算优胜；跨池稀疏权重差额还依赖正确旧版本和 shard，重构不能自行证明逐 bit、原子发布或训练 freshness。页回收、失败重算、压缩/传输及 profile 都要计费，线上 burst、预测或版本失配时，回专用 rollout、静态预留和完整权重快照；完整 group 与 optimizer admission 仍由 trainer 验收。 <!-- source-family:SF-2026-ARXIV-2605-06534 -->

把 rollout、reward 和训练部署成不同服务，还不等于数据交换已经去掉 barrier：同步 RPC 或只在整批完成后交付，仍会把长尾传到下一角色。一条分支让服务通过独立数据总线交换同一样本的分字段结果，以 ready partitions 交付已完成的 micro-batches；不同模态或 log-prob/reward 字段可以分别写入，消费者只读取其依赖已就绪的字段。数据可读取、完整 group 的 advantage 可计算与 optimizer 可提交仍是三道不同条件，不能由某字段 ready 提前批准不完整样本。<!-- source-family:SF-2026-ARXIV-2604-11554 -->

服务恢复也应按状态权威而非名称决定：可重算工作可以局部重启，持有 authoritative weights 或通信组的角色失败仍可能要求重建整个训练 epoch、buffer 与同步通道。[Relax 的受限实现](https://arxiv.org/html/2604.11554v1)提供这种分界，但不证明所有角色故障都隔离或按一个整数即可精确切换全部 on/off-policy 配方；文中 staleness=0 与严格小于该值的生成条件未对齐，不照录为执行规则。独立 GPU 资源、data-bus 驻留/序列化、权重发布与恢复均计费，移出 critical path 不等于计算为零，所测 reward 收敛也不认证完整 provenance 或生产容错。字段/版本/恢复语义失配或预算不合适时，回退整批交付、同步 colocate 与已验收 checkpoint，再独立验收更新人口和总费用。<!-- source-family:SF-2026-ARXIV-2604-11554 -->

外部工具与 reward 服务还会把“保留环境状态”误做成“整条 trajectory 持续占住执行资源”。可将一次不可交错的工具或评分调用定义为 action，分别声明 CPU/GPU/内存、并发或周期 quota 的约束，再让长期 environment/service identity 与短期执行租约分离：CPU 动作结束释放执行 cores，却保留容器内存和同轨迹所在节点；GPU 服务按可用并行度恢复或复用缓存，结束后可继续驻留，只在需要空间时驱逐。GPU 驱逐不回写只在服务状态跨调用不变、有可信 host copy 时成立，不能把有状态工具一律当可丢弃推理实例。<!-- source-family:SF-2026-MIMO-ARL-TANGRAM -->

[受限行动级资源对照](https://mimo.xiaomi.com/papers/arl-tangram.pdf)再以预先 profile 的单一主要弹性资源估计时长，按合法资源范围、FCFS 与近似排队/执行完成时间选择并行度；这是有成本的调度 heuristic，不是全局最优或完整训练更新更早就绪的保证。内存驻留、CPU 配额/并行测试语义、GPU restore/拓扑缓存及 API 限额都需分别验收；平均调用更快仍可被最长 trajectory 支配，低并发或单服务也可能因 restore 更慢。保持 policy/group admission 与训练质量独立，profile 漂移、可变服务状态、预算或可靠性未通过时，回退固定并行度、静态预留与已验收环境，而不由平均 ACT 或资源节省批准训练分布和生产 SLO。

同步 rollout 的资源人口也可利用同题重访历史：用过去 response 长度的 EWMA 提出排名，让相近长度留在同 actor、短 actor 较早退出；预测低估时，只把该 actor 未完成 response 迁到仍有空槽的 actor，再以 profiled TPOT、GPU-time 与 transfer 条件选择 actor count。改变的是 generation 资源，不是同题样本数或 optimizer commit。[RLHFless v1](https://arxiv.org/html/2602.22718v1)的局部 trace-replay 控制支持这一分支，但依赖排名稳定、迁入槽与 policy/KV identity；过早切分增加传输，槽不足时省费停止。两节点16L40S实测与70B模拟分开，GPU-second proxy不是完整云账费，prewarm/residency/profile/Redis亦付费；原 unique-prefix 单调说法不成立，不采用其保证。预测或传输失配时，回到固定actor/无迁移、完整同步group，调度加速不自签质量不变或生产TCO。<!-- source-family:SF-2026-ARXIV-2602-22718 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2610-03286:start -->
Action-level 调度让工具等待与其他 generation 重叠，却未必更早准备好一次训练更新：同一 prompt 的 group 仍等最慢 trajectory，下一 trainer batch 又等足够完整 groups。因此调度目标可以从独立 GPU utilization 改为下一批完整 group 的 ready time，以剩余生成长度的 heuristic 提议优先级，再让 framework slots、engine prefill token budget、decode retraction 与 trajectory-level KV references 消费同一优先级和容量快照。KV 引用直到 trajectory 完成才释放，而不在一次 tool turn 结束时释放；admission 与 eviction 之间若引用状态变化，先前计算的可回收容量便不可信。

优先级也不能无限压低长轨迹：最后有效 policy version 的工作应提升服务优先级，但这不取消本章的 staleness admission；高优先级 KV 仍放不下时，可受控暂停/降级部分 trajectory 以保护其余 residency，而非让它们反复互相驱逐。[VenusRL 的披露 Hopper、Qwen3/OpenSWE 对照](https://arxiv.org/html/2610.03286v1)支持这一实现分支，不证明任意 length predictor、任务或异步程度都保持训练分布与质量。预测漂移、迁移、缓存快照和环境容量都付费，其 sandbox 过量准入还保留 OOM 后暂停/迁移成本；低并发、组长度接近或版本/容量无法一致维护时，原 action-level/同步策略更简单。Complete-group、behavior-policy identity 与 optimizer commit 仍由算法生命周期验收，不能由优先级或吞吐替代。
<!-- semantic-body-binding:SF-2026-ARXIV-2610-03286:end -->

训练前 admission 还会使任务的资源需求与原始尝试数分离。目标需要 B 条合格样本，而接受率为 r 时，调度器可用 B/r 估计所需尝试，再结合时长、运行中数量与剩余 deficit 分配并发，避免短任务先填满容量而长任务迟迟不足。这里估计的是合格样本就绪需求；policy version、group 完整性、样本 freshness 和 optimizer commit 仍由算法生命周期接手，吞吐不能替它们签发许可。<!-- source-family:SF-2026-ARXIV-2610-11959 -->

启动时缺少历史统计，可用同一初始 policy 的已有轨迹重放校准，但优先完成的短 rollout 会低估长尾与 KV/host memory，仍可能 OOM。接受率与时长估计因而不是容量证书，需要运行中更新和保守回退。[MiMo 的受限当前报告](https://arxiv.org/html/2610.11959v1)中，partial-rollout、prefill 与模拟结果不能直接推出完整训练的质量、staleness 或端到端收益；重放、profile、调度与拒绝轨迹的成本都应保留。需求变化慢或估计失准时，固定配额、完整 group 与原同步路径仍更易验收。

同步更新并不要求把所有梯度计算都推迟到最后一条 rollout 返回。一条分支冻结当前 policy/version，以 experience table 记录 prompt、turn、trajectory 与完整训练字段；某个 microbatch 的样本及其 group reward/normalizer 都已就绪时，先计算并缓存梯度，与其余 rollout 重叠，仍等同一 global batch 完整后才做 optimizer commit 和统一权重同步。提前的是 compute，不是 policy epoch 的提交；组内归一化尚未完成、样本人口变化或权重提前替换时，不能沿用这一分界声称同步目标未变。缓存梯度增加状态、显存与故障重放责任；[FlexMARL 的受限实现](https://arxiv.org/html/2602.09578v1)支持披露 NPU/Agent 负载中的吞吐重叠，没有独立质量或收敛实测，不能从加速推出数值等价或普遍训练稳定性。预算不足或版本/恢复语义难以保持时，完整同步 phase 仍更简单。<!-- source-family:SF-2026-ARXIV-2602-09578 -->

若原配方一轮内本就按多个 logical minibatches 更新，另一条分支不必等整轮 rollout 才把第一批交给 trainer：先收齐同 prompt 的 K 条响应、reward/verifier、组统计与 mask，只有 materialized complete group 才进入 FIFO，累计 U=B/K 个完整组后按原累积与 optimizer-step 边界消费。Serving-complete 只表示 K 条生成结束，不等 trainable-complete；生成侧仍使用该轮固定 behavior snapshot，必须等 R 个组全部消费完才向 actor 发布新权重。这与“先缓存梯度、最后只提交一次 global update”是不同分支，也不能把单条 response 就绪当作 GRPO 组就绪。

还可把 admission 集中在下一批所需的少量 frontier groups，使完整组更早且更稳定到达；它优化的是 trainer-ready supply，而非每条请求的最短延迟。[RolloutPipe 的受限对照](https://arxiv.org/html/2606.26997v1)在 Qwen3-1.7B、分离的 4090 trainer/A100 rollout、K=8/U=2 与四轮测量中支持少等数据，但调度改变完成/消费顺序，不能从相近 active compute 和响应长度推出逐步梯度、收敛或最终质量完全相同。行为概率、完整组与 logical-step 身份仍须由 trainer 验收，FIFO/网络驻留、verifier、全部生成与训练计费；长尾结构、frontier 宽度或版本语义失配时，保留整轮 barrier 或较宽 frontier，不由流水重叠批准任意 actor 刷新和无界陈旧样本。<!-- source-family:SF-2026-ARXIV-2606-26997 -->

服务还会改变 policy 能读到的历史。训练与评估必须绑定相同 observation-history 截断规则，而不只是相同模型权重；history limit 改变 conditioning state，跨规则复用 rollout 也需重新验证。AWM 的 4B 对照中，对齐训练后的 limited history 有局部收益，直接在未对齐 policy 上截断却让部分任务明显退步，因此不能把“更短上下文”当免费优化。保留完整历史在信息依赖不明时仍合理；截断分支需计入再训练、信息丢失与独立 outcome 验收，合成环境收益不授真实部署泛化。<!-- source-family:SF-2026-ARXIV-2602-10090 -->

环境可启动还不等于当前任务具备执行前提。固定预置 workspace 在任务与资源稳定时最容易比较；真实云控制台或工具链任务则可能依赖尚未创建的集群、权限和跨资源状态。一个受限分支让环境 owner 保存带依赖的资源 description/configuration 与 create、verify、destroy 操作，在隔离 account/sandbox 中按需 provision，并先验收任务 precondition。Provisioning 成功不是任务成功，资源缺失或 quota 故障也不能直接变成 policy 的负 reward；轨迹须绑定资源状态、准备结果及清理回执，再由 admission 决定能否进入训练。

按需构建提高环境覆盖与并行隔离，却引入账户额度、真实账费、模板/DOM 漂移、长时间资源就绪及清理失败。[云控制台 Agent 的受限实验](https://arxiv.org/html/2606.09447v1)支持该环境分责，但 judge 共识不证明 outcome oracle 没有 false positive，灰度模型与成本投影也不等生产验证。前提无法满足时应隔离本次样本、修复或重置环境，保留准备失败与任务失败两种终态；不能让生成环境或训练 policy 自己批准其验收。重复任务、受限预算及不可撤销资源下，固定已验证环境仍是更安全的基线。<!-- source-family:SF-2026-ARXIV-2606-09447 -->

多领域 Agent RL 又增加第三个合同：**freshness 合格的样本集合，仍可能具有错误的 domain mixture。**完全
streaming 的 generation、environment execution 与 reward 可以去掉 batch barrier，但快环境会填满队列，慢或
困难环境可能长期供样不足。系统需要分别记录 domain quota、historical pass rate、oversampling coefficient、
queue age 与实际 training share；动态 oversampling 是 throughput 与目标分布之间的控制器，不是免费的数据
增强。它可能改善困难域覆盖，也会放大 noisy verifier、让 pass-rate feedback 形成自激偏差。严格 per-batch
mixture 在需要清晰实验控制时继续成立。

最后，普通 GRPO 把成功和失败都留在下一批统一采样中；交互式 tool use 则可把新近 execution failure 转成
一个受限的 corrective branch：保留失败调用与环境反馈，构造 corrective context，以 LIFO 优先消费最近错误，
再从 current policy 采样一组恢复尝试。这个分支获得更密集的 failure signal，却新增 feedback provenance、
simulator fidelity、重复错误去重、额外 rollout compute 与 failure-distribution overfitting。它只在反馈可验证、
错误可安全重放时成立；deployment retry 与 training corrective resampling 属于不同层，不能共用“自我修复”
一词掩盖状态和风险边界。

corrective采样与credit还要在attempt边界上分别声明：只在可信verifier判失败后续入旧答案和反馈，可以把预算集中于未解问题；但后一次成功不应自动把前一次失败的全部tokens标成成功。一个受限选择是将实际生成attempts放入同题reward人口，各attempt只消费自己的advantage，成功则停止、总token和重试次数有界。这会改变训练人口、串行上下文与组统计，不是部署时免费取得答案oracle，也不保证有限预算/归一后的更新等价于理想最短路径梯度。应分验first-attempt质量、高k覆盖及全部生成/验证/墙钟费用；反馈失准、重试低收益或状态不可安全续接时，保留独立rollout、原sequencecredit和可靠过程监督。 [受限原文](https://arxiv.org/html/2610.28770v1)。<!-- source-family:SF-2026-ARXIV-2610-28770 -->

### Tool-use RL 的训练对象包含环境编排

当 trajectory 跨越多个工具回合时，policy 的 reward 同时受环境隔离、工具等待和 rollout 调度影响。把每个 MCP 环境作为有版本、可回收的执行单元，并用重叠流水线覆盖 I/O stall，可以提高 rollout goodput；但训练日志必须保留环境镜像、tool response、timeout 和 episode ownership，才能区分策略改善与运行时差异。RL backend 只负责更新参数，不应隐式拥有这些外部状态。
<!-- source-family: arxiv:2608.22167v1; semantic-body-binding: mcp-rollout-environment-ownership -->

训练环境也可由真实 API 的冻结响应构成，而不在每条 rollout 中重新访问外部服务：先执行完整 workflow 收集依赖链，再按函数、参数和上游返回值的索引交集采样合法训练轨迹。空交集重采或放弃，减少无效组合，却只扩大这份 cache 已支持的路径；cache hit 与无 error 输出不代表当前服务状态或用户请求已被真正满足。参数 echo-back能检查合成 query 与 sampled bindings 的一致性，也不能替代自然语言语义与真实任务结果的验收。<!-- source-family:SF-2026-ARXIV-2603-24709 -->

在这个支持域内，reward仍要分开每个 call 的名称、结构、值与可执行性，以及整条轨迹的覆盖和依赖次序。仅按同名 call 出现次序给 sequence credit，可以漏掉错误参数；只平均局部有效 call 又可能遗漏分支或提前停机，两者要与独立最终任务评价共同检查。[有限工具编排训练对照](https://arxiv.org/html/2603.24709v1)中组合信号优于所列单组件，但同题训评只说明可学习，异query泛化仍有模型/学习率退步和更多数据不单调。完整链采集、索引/验证、合成、全部rollout与更新都付费；cache/schema变化、误匹配或任务反退时，保留可靠 outcome、直接监督与独立 tool/权限验收，不由高训练reward批准线上副作用或跨API普遍迁移。

### Environment 与 Policy 可以共同演进，但 Held-out Evidence 不能回流

基础 environment 与对它施加的 harness transformation 必须分别版本化。增加噪声、工具限制、prompt wrapper 或 reward adapter 会改变 agent 可观察状态和 transition，即使底层 simulator 未变，也不再是同一训练分布。rollout identity 因此同时绑定 base environment revision 与 transformation graph；跨版本复用样本前要证明 observation/action 兼容，否则重新执行。<!-- semantic-body-binding:SF-2026-ARXIV-2608-19880 -->

若 environment 是由模型生成的可执行程序，语法通过只证明它能启动，不证明语义、隔离或评分正确。进入 rollout pool 前必须在 sandbox 中执行 deterministic checks、资源与 effect policy，并用生成过程不可见的 held-out tasks 验证 transition 和 scorer；失败 artifact 隔离而非进入训练。生成环境扩大任务覆盖，却会把 generator bias、漏洞和 evaluator leakage 带入 objective，人工构造或已验证环境在高风险训练中仍是基线。<!-- semantic-body-binding:SF-2026-ARXIV-2608-19197 -->

固定人工 environment 提供清楚 schema、oracle 与长期可比性；当 tool 组合、database state 和 capability gap
快速变化时，可从 tool/MCP specification 生成 candidate environment、task 与 executable oracle，再用 failure
trace 形成 targeted curriculum：

```text
source tool specification and data
→ generated environment + unit tests
→ task / oracle admission
→ isolated rollout and verified outcome
→ failure-family diagnosis
→ versioned targeted curriculum
→ new policy checkpoint
```

Database/tool runtime 拥有环境状态，verifier 拥有 outcome evidence，diagnosis 只产生弱点假设，trainer 才拥有
checkpoint transition。若 held-out arena 的具体失败直接回流为训练任务，再在同一 arena 报告改善，就发生
evaluation leakage；必须冻结 final holdout，并把 environment、generator、oracle、diagnosis 与 policy revisions
共同入账。Agent-World 的作者实验支持多 environment 与第二轮 targeted curriculum 在其 Qwen3/GRPO 设置下
相关于增益，不能隔离各组件贡献，也不证明规模本身带来泛化。监管、高风险或独立 oracle 稀缺时，人工 frozen
core 继续成立；可演进 arena 只作为并存分支。

固定课程和固定攻击在人口稳定时便于比较，policy 变强后却可能只剩容易样本。一条两阶段分支先交替训练任务生成器与执行 policy，把课程推向当前成功率的中间区；随后冻结课程、simulator 和 judge，再交替训练攻击者与执行 policy。攻击者从已经成功的 clean trajectory 前缀恢复，在待执行动作前注入页面内容，以 clean-control 的成功被判为失败的比例提供 success-flip 奖励。它改变训练人口与反馈，并非同时更新三方，也不由此继承标准 clipped GRPO 的目标。

这个信号仍是条件性 disruption sensor：攻击后的任务是否可行、两次执行的随机状态与 judge 真值没有被完整控制。[AdvSim2Real v1](https://arxiv.org/html/2610.08773v1)只将第一阶段能力迁移到真实 Chromium，第二阶段鲁棒性来自模型判定的 simulator；组件消融还混入训练预算和初始化变化，不能归因为课程独立带来真实浏览器安全。额外生成、攻击与评判成本、judge 读入不可信页面和共同过拟合都进入预算与风险；无法独立验收 outcome 时，保留冻结已验证任务、独立 holdout 和固定攻击回归，而非由更难的训练环境签发可靠性。<!-- source-family:SF-2026-ARXIV-2610-08773 -->

### Post-training Compute 应先定位瓶颈，再选择投入位置

扩大 backbone、增加 rollout search、增加 optimizer updates 与改善 reward feedback 都会消耗预算，但它们修复的是不同瓶颈。能力不足时更多搜索只会重复错误策略；探索不足时增加 update 会在窄分布上过拟合；feedback 噪声大时扩大模型也可能只是更强地利用错误目标。因此资源控制器应把 compute 分成 model、search、learning 与 feedback 四个账户，在 held-out evaluator 下比较边际收益，再移动预算。

这种诊断需要额外对照实验，单次训练成本更高，而且作者实验不能提供通用配比。已有稳定 recipe、预算很小或 evaluator 不可信时，冻结分配比自适应控制更安全；任何动态迁移都不能让训练 reward 同时成为预算分配与最终验收的唯一权威。

<!-- source-family:SF-2026-ARXIV-2607-13389 -->

### Phase-aware Orchestration：Compute 与 Fabric 不能只各自局部最优

最简单的 colocated synchronous RL 让 generation 与 update 在同一资源布局上轮流执行，policy freshness 与
故障边界最清楚；代价是 generation 常受 KV/latency 限制，training 则更偏 compute/collective，固定 allocation
会让两个 phase 互相等待。把 rollout 与 training 分池或异步重叠可以减少 idle，却仍会遇到 response-length
long tail、policy synchronization 与随 phase 改变的 communication pattern。

即使不分池或并行，采集批次也不必等于更新批次：一份冻结behavior policy先生成较大的完整同题groups，随后用较小batch作多次真实optimizer更新，再进入下一次采集。[一条受限批量分离分支](https://arxiv.org/html/2510.03515v1#S3)以生成与反向各自合适的batch换利用率；这是同GPU的phase交替，既不是异步actor/learner，也不同于先缓存microbatch梯度、最后只提交一次global update。当前policy在复用期间变化，必须保原behavior概率、完整group/reward人口及更新次数，不能重算当前概率冒充采集分布。Importance ratio还依赖真实采样支持和baseline规则，不自动抹去陈旧；原文裁剪印式与上裁文字相反，自含group baseline也不提供通用无偏保证，这里不继承完整更新配方。作者小模型单机对照存在质量、长度和更新次数的反退，较多复用不必更快，更不能只比naive配置的峰值节省。采样、旧概率保存、reward、全部小批更新/重算、权重交接与质量回归均付费；概率合同、陈旧度或同质量预算失配时，保较少复用、fresh rollout与成熟同步配方，不让GPU利用率替代训练目标和能力验收。<!-- source-family:SF-2025-ARXIV-2510-03515 -->

同一批rollout的复用还可以改变参数走法，而不只改变每次更新的batch大小：先保存采集时的参数，在该批上作若干fast更新，再将参数沿起点到fast终点的连线回插，在回插点用同批数据作一次slow校正，下一外轮才重新采样。[这一受限慢快分支](https://arxiv.org/html/2510.04072v1#S3)只改变更新轨迹，不把旧回答变成回插policy的on-policy样本；原behavior概率、reward/group及有效token身份仍须冻结，参数距离缩短也不保证输出KL受硬界约束。同批梯度共享采样噪声，重复相加不是多份独立估计，局部曲率直觉不能签发非凸网络的普遍降方差或更优解。若实际采用AdamW、clipping与分片训练，快步、回插、慢步怎样推进或恢复moments、step计数及权重副本须形成一致状态；只插值weights不能推断优化器已经复位。Entropy突变最多提名退回普通更新，不是局部最优或任务正确的证书，触发时钟、历史buffer与零方差处理也不能省略。应共同比较最终质量、全部旧batch重算/反向、快照通信和额外验证费用，达到某一准确率更快不等每step或同optimizer exposure都加速；状态、概率或净预算不合时，保较少复用、fresh rollout及成熟单步GRPO，不由相同reward或较小参数位移批准原目标无偏、行为law保持和通用训练稳定。

<!-- source-family:SF-2025-ARXIV-2510-04072 -->

更进一步的系统分支，是让 compute scheduler 与可重构 fabric 共享 phase forecast：

```text
rollout / update phase and queue state
→ choose worker allocation, parallelism and request migration
→ estimate reconfiguration slack
→ keep current topology or commit a new fabric epoch
→ execute with fallback and observe mismatch
```

这不是“网络自动优化训练”。Scheduler 拥有 policy/rollout version、phase 与 queue；fabric controller 拥有
connectivity epoch。只有预测空隙大于重配置和稳定时间时才切换 topology，否则沿用旧路径。二者必须共享
epoch、commit point、timeout 和 fallback，避免 compute 已迁移而 network plan 尚未生效。收益来自减少 phase
mismatch，新增成本则是 stale forecast、request migration、circuit failure、control-plane race 与硬件成本。

OrchestrRL 的物理实验只验证了有限规模 compute scheduling，光网络与千卡规模收益主要来自 simulation；
因此 RFabric 保持 `Status: Experimental`，正文不保留其 cost-efficiency 数字。已有 non-blocking fabric、
规模较小或 phase 稳定时，固定 topology 仍更简单；严格 on-policy 任务还必须优先限制 async lag。长期原则是：
**当 workload phase 同时改变 compute 与 communication contract 时，资源编排应联合评估，但状态 ownership 与
两阶段证据必须分开。**

### 从“允许异步”到“用算法不变量约束异步”

仅记录 queue length 或 rollout worker 使用的 checkpoint id，不能证明异步 RL 仍在执行预期算法。随着
rollout、reward 与 training 分池，系统调度器可能为了消除长尾而迁移、截断、冗余生成或混用多个版本；这些
操作在资源层看起来都合理，却可能让 training 消费超出目标允许范围的 experience。更稳健的演进是把
staleness 从 scheduler hint 提升为 trajectory lifecycle invariant：

```text
trajectory proposed with V_traj
→ Reserve before generation
→ Occupy only after rollout and reward complete
→ place into buffer V_buf only if V_traj + eta >= V_buf
→ Consume a complete training batch
→ retire reservation on abort / retry / timeout
```

Staleness manager 拥有 admission 与 lifecycle ledger；rollout coordinator 仍可决定 migration、partial
rollout、redundant rollout 和 parameter refresh，但任何吞吐策略都不能绕过前者。它把“最多容忍几个旧版本”
从平均监控指标变成可检查的安全边界，也新增 reservation leak、aborted trajectory 回收、manager
availability、buffer head-of-line blocking 与恢复一致性。同步 pipeline 在规模较小、trajectory 短或严格
on-policy 证据更重要时仍成立；无界异步不能仅因 utilization 更高就被视为演进终点。

#### 版本窗口与 Draft 复用仍须保护 Trajectory Identity

多版本 rollout 池可以用滑动版本窗口消除长尾，但每个 DP 组在一条 trajectory 内必须固定 policy version：较早完成的完整训练批可以先交给 trainer，最老版本的所有轨迹都 collected/forwarded 后，窗口才向前滑动。跨 worker 迁移 KV 也要求同一权重版本；完成一条 trajectory 不等于任意 GRPO 残组都可消费，group membership 和 behavior log-prob 仍须一起绑定。<!-- source-family:SF-2026-ARXIV-2604-26256 -->

该分支用更多 rollout 资源与版本池换利用率，同时增加旧组等待、KV 迁移、buffer 和窗口恢复成本。版本边界混淆或 group 未完整时，不能靠吞吐指标声明 objective 等价；应停止窗口推进、补齐或有规则地废弃整个受影响组，必要时回退同步/更窄版本窗口。

Rollout 的 speculative draft 还可以直接复用 policy 前向已经产生的 hidden state 与 log-prob，但 hidden state 对 draft head 的训练须 stop-gradient，不能让辅助损失未经声明改写 policy objective。Policy/draft 的版本配对、目标 verifier 的概率 law、接受与回退规则共同定义生成分布；这不是把通用 speculative decoding 的加速率直接搬进训练系统。<!-- source-family:SF-2026-ARXIV-2604-26779 -->

Draft head 训练、验证和状态维护仍有成本，长 draft 即使提高 acceptance 也可能降低速度。作者异步235B路径仅为 projection，不能称已测集群吞吐；draft 过期、概率接口不匹配或验证时间超过收益时，应回退普通 policy sampling，保留完整 behavior probability 与 rollout 成本。

相同 policy version 与接近一的平均 ratio，还不足以证明 rollout 与 replay 消费了同一个条件序列。单一文本路径的 tokenizer/prefix 对齐相对容易；多模态路径还要绑定 source image 的预处理、latent 采样方式、注入的 KV layout 与输出 canvas。一个[具体实现纠错](https://github.com/Tencent-Hunyuan/UniRL/pull/547)中，request batch 被 unwrap 后，取图 helper 仍查 batch 字段，导致 rollout 跳过图像上下文注入、走另一条 prefill，而 trainer replay 使用原来的变换；以 replay 重算 old logprob 更只是 trainer 自比。作者 BAGEL-7B-MoT、LoRA、16 prompts×8 samples、512×512 canvas、rollout/trainer 为 8×H20 且 reward 在另一节点的受限对照里，换用 rollout old logprob 后平均 ratio 仍接近一，KV 序列长度却不一致，固定 canvas 还掩盖了另一项尺寸失配。因此应先核 conditioning/layout 身份，再用概率诊断判断更新，不能反过来用 ratio 为身份签字。保存与比较多模态输入和布局增加 trace 与重放成本；无法恢复同一条件时应隔离受影响轨迹、回退已对齐的采样/replay 路径，不把该修复前后的 reward 或时延差当作保持相同分布的通用收益。<!-- source-family:SF-2026-UNIRL-20261005 -->

#### Staleness 还可以成为 Objective-level Actuator

Trajectory lifecycle gate 只能决定样本能否进入 buffer，不能说明已接纳样本在 objective 中应该获得同样大的更新权限。固定 PPO/GRPO clipping 在 rollout 与 current policy 始终接近时最清楚；异步 rollout/training 分池后，同一 batch 内样本的 realized mismatch 可能高度异质，单一 checkpoint lag 无法表达低概率 action 上的风险。

一个实验性分支是对每个 sampled token 计算 current/behavior log-ratio，以 batch 高尾分位数形成 staleness proxy，再只向内收缩 PPO 原有的外侧 clip 边界：匹配较好的样本沿用原 contract，风险较高的样本不能获得更宽的更新区间。这里的关系是 Alternative Branch，而不是替代 lifecycle admission。

它用样本级风险响应换取 quantile 对 domain/length mixture 的依赖；sampled ratio 也不是全 vocabulary divergence 或严格 trust region 的证明，token mismatch 还可能在 sequence ratio 中抵消。proxy 未校准、严格 on-policy 或 correctness 证据优先时，同步或有界 staleness 仍更可靠。

连续生成还会让 replay 的有效支持集随去噪阶段改变。高噪声阶段仍有可比较的随机转移；接近低噪声终点时，转移方差趋近零，旧轨迹与当前策略的细微差异也会放大 likelihood ratio。一个受限 flow-matching 分支因而只复用旧轨迹的前段，再由当前策略重生成末段；训练时将 current/old 的逐步 PPO clipping 与 old/off-policy 的序列重加权分开，不能把 replay policy 错当作同一个 clipping 参照。<!-- source-family:SF-2026-ARXIV-2604-04142 -->

每个条件只保留一个高 reward 样本并随年龄衰减、将一个 replay 样本与其余 fresh 样本混组，可以提高样本复用，却额外引入 reward selection bias、条件覆盖与组内相关性。作者图像/视频模型中 replay 比例过高仍会发散，减少新采样步数也不等于同等 wall-clock 或普遍无损；无法稳定估计末端 ratio、reward 漂移或分布支持不足时，应缩短复用前段、降低 replay 比例或回退完全当前策略采样。这里增加的是阶段化 replay admission，不能替代前面的 trajectory identity 与生命周期 gate。

限制 replay 年龄仍未控制 ratio 的数值尺度。在同一可逆 Gaussian 转移族、同条件和 drift 身份下，可比较 current/old 条件律；但对 D 维项作 mean reduction 不是原始 likelihood ratio，不能悄悄继承它的概率解释。一条受限训练分支用时间相关的 LambdaNorm surrogate，把 detached λ 作为只衰减的预算控制量，限制过大更新信号。它改变的是训练中的 proxy 尺度与阻尼规则，而不是证明旧轨迹已满足当前 trust region。

选择 λ、校准 surrogate 与监测 ESS 增加成本；启发式有效样本量不认证 support、无偏或训练安全。作者 single-seed pilot 与 GenEval 退步的反例只支持局部稳定性/质量取舍，不能将 ratio 数值更温和写成所有任务更优。应分别保留真正条件律、归一化 convention、阻尼前后信号及总采样/更新成本；失配、质量下降或 proxy 无法校准时，缩短 replay、增加当前采样或回退已验收目标，不让预算参数替代独立 outcome 验收。 [必要机制与反证](https://arxiv.org/html/2609.22041v1)。<!-- source-family:SF-2026-ARXIV-2609-22041 -->

#### Replay 是成本与分布的共同选择，不是越新越好

前面的admission gate排除超出算法合同的旧轨迹，却没有回答已允许的轨迹应该使用几次。若rollout生成远比一次更新昂贵，generate-then-discard会重复支付采样成本；有限FIFO buffer可以让训练者均匀重采样、让生成和消费解耦。设计应同时区分buffer horizon `N/R`（每轮加入R条、最多保留N条）、平均reuse `B/R`（每轮更新取B条）与rollout/trainer资源比例，而不是用一个lag上限代表全部选择。

增加reuse降低每次更新分摊的生成成本，也使样本影响未来参数，再被同一参数轨迹重复使用；importance ratio纠正边际policy mismatch并不自动消除这种历史相关性。更大buffer可能增加旧policy多样性、缓和过拟合，同时增加staleness；过高reuse又会降低局部样本多样性并退化。应在匹配学习率搜索后比较达到同一质量所需的采样、更新、估算GPU-compute与实际wall-clock，不能只比较gradient steps。受限Qwen0.6B/7B数学实验和有smoothness/bias/variance/correlation假设的理论支持这一条件分支，不提供生产最优buffer常数或frontier-model保证；生成便宜、相关性强、off-policy方差高或证据不足时，fresh-only与更短buffer仍合理。<!-- source-family:SF-2026-ARXIV-2604-08706 -->

旧buffer也可以只训练共享表示，而不重放policy objective：保持PPO读取本轮fresh rollout，另让auxiliary目标读取最近多轮较大buffer，以binary-contact重建或EMA latent的多步预测增加稀疏触觉监督。[受限tactile-RL分支](https://arxiv.org/html/2510.21609v1)因此需要两本数据law，而不是拿aux旧数据继承PPO ratio/on-policy资格；两个optimizer仍共同改变encoder，独立学习率和不同clip规则会耦合表示与行为。稳定proprioception可能压过稀疏模态，last action又能间接泄漏contact线索，不能把所有收益都归于触觉；去last-action的单seed反侧不替代主曲线多seed。Memory在部分任务近无益、两个aux目标也不保证叠加更好，simulator内binary-noise条件不授真实robot或VLA普遍收益。每任务调参/重扫、全部rollout、两份buffer、aux前反向和独立policy回归均付费；表示漂移、部分可观测性或净预算不支持时，保fresh-only PPO、较小aux权重/短buffer及原传感路径，不由representation重用批准行为分布正确或sim2real已闭。

<!-- source-family:SF-2025-ARXIV-2510-21609 -->

重放也可以先按题保存自己产生的成功轨迹，而不均匀抽完整旧组：把question映射到多条已验证终答成功的候选，保存最近一次rollout成功率，按它分桶并让全成功题退出重放池；被选题再由当前policy重评分，从本题候选中选一条旧anchor，与该题K−1条fresh共同组成新的优势组。[受限经验管理分支](https://arxiv.org/html/2510.02245v1#S4.SS1)把题资格、anchor资格与混合组统计分开，不等完整组FIFO补空，也不是全错才引外部teacher。lastAcc依赖旧policy/有限K并可能陈旧，全成功退休不认证永久掌握，终答成功也不证明推理过程正确；“熵”在正文与伪码中的不同读出不能默补为同一已验selector。题桶、候选来源/生成policy与旧概率、当前评分和实际组成员须共同保存，避免把重放池误当原始行为分布。

这份选择会同时改变题目人口和轨迹proposal，current/past逐token比值不自动纠正成功过滤、桶采样、argmin选择及prefix占据；完整trajectory权重在适用支持下的条件换元，也不能替实际shaping更新签无偏。原文明确shaping引入bias，部分较高重放比例和任务反退应保留，不能从低读出或较满buffer授普遍稳定。退休复活、桶容量/再分配和空池fallback的未闭执行不补成生产配方，池陈旧或信号失配时应缩短/停用重放、保fresh-only与已验完整组路径。每个replay题仍生成K−1条fresh，默认半题重放且K=8只少6.25%新轨迹条数，不等少半生成费用或净加速；候选当前重评分、buffer/旧logprob、生成验证、更新与全部测试/回归费用仍在。应分别验题目/轨迹资格、独立质量与完整预算，不由经验复用批准能力保持、最优课程或全链免费。

<!-- source-family:SF-2025-ARXIV-2510-02245 -->

整组reward无差异时，还可保留fresh有效组，再用近期FIFO中reward有差异的完整prompt-response组补更新空槽；组内同behavior policy保留了来源身份，却不让筛组和确定性取最新组恢复原prompt人口。[POPO的受限分支](https://arxiv.org/html/2606.01281v1#S4)另将old/behavior权重置于current/old的clipping之外，分开历史样本校正与proximal参照；逐token比值及其额外上限仍不纠正全部选择、prefix与相关性偏差，年龄也不是硬trust-region保证。Cold buffer不足须明定缩batch或fresh回退，不能假定每步都有足够历史有效组。旧池过陈可collapse，部分任务仍弱于补采基线；buffer/logprob、全部fresh与replay训练均计费，信号、支持或净质量失配时保fresh-only、缩短重放或匹配预算补采，不由更满的有效batch自签无偏、正确性和免费训练。<!-- source-family:SF-2026-ARXIV-2606-01281 -->

历史样本的采样校正与近端参照分开后，还要决定参照概率是否值得额外求值。一条[受限异步分支](https://arxiv.org/html/2512.06547v1#S3)用已保存的behavior log-prob和本轮target log-prob作插值，系数按逐token策略版本差变化，以省去显式proximal前向。这里生成时的behavior身份不改，变化的是clipping所用的近端数值anchor；log空间插值也不自动构成归一化策略分布，不能据此继承严格trust-region或原off-policy目标的无偏性。

版本差相同不表示真实概率漂移相同，系数、梯度停止位置和token版本应与loss一起验收，不能由示例函数猜测完整调用路径。作者Qwen2.5-1.5B-Instruct/GSM8K的局部对照中，省去前向伴随小幅终值reward下降，首版摘要、正文和图注的时间百分比又有不一致，不采用统一提速数；较少clipped tokens也不是稳定性证书。旧概率保存、全部生成/更新和独立质量回归仍计费；anchor误差、陈旧性或总质量失配时，回显式近端求值、较短复用或同步fresh采样，不从省一次forward批准任意异步跨度。

<!-- source-family:SF-2025-ARXIV-2512-06547 -->

旧轨迹也可以只提供正则参照，而不再携带一份直接强化成功答案的 reward 优势。一条[受限动态 replay 分支](https://arxiv.org/pdf/2603.16157v1)保留近期成功轨迹和生成时的逐 token log-prob，按年龄退出 buffer，并在训练早段扩大接纳、随后收缩；当前策略重新读这些 prefix，以 current/behavior token-ratio 形成局部正则，online 组仍按原 GRPO 更新。这里的参照是被成功、难度与年龄筛选的样本及其来源 policy，不是完整旧分布；单个行为 log-prob 不提供过滤后 buffer 或历史 mixture 的密度，因此不能由逐 token 锚自动授完整序列 JS、无偏 off-policy 或语义多样性保证。保存状态、current 前向/反向与超参数搜索均付费，较强正则和更大年龄窗口可能退步；需分别保存选择人口、loss reduction 与 policy 版本，联合验收独立质量、探索和达到目标的全部训练费用。支持失配、正则过强或费用不利时，缩短/停用 replay，保留 current-only、原参照约束与直接 replay 的受控对照，不由概率排名批准能力保真。<!-- source-family:SF-2026-ARXIV-2603-16157 -->

若目标是保存base的多种已验证解法，archive可在训练前由冻结base按行为cell定向探索，只保可执行正确的代表；训练中按题与cell平衡取样，作为长度归一的监督NLL与on-policy目标并行。此时旧解提供rehearsal，不携带一份旧reward advantage，也不需要把它冒称无偏off-policy更新。Search标签、实际cell、verification及独立strategy evaluator须分账；相近pass@k仍可能只剩少数结构，retention也只针对已观测base支持。定向生成、判分和额外反向均付费，较强replay可牺牲pass1；archive质量、覆盖或净收益不足时保留普通GRPO、较小/均匀replay与独立新任务验收。 受限IID对照仅匹配生成次数和archive大小，不等全部token、labeler与验证费用。 [必要方法与反侧](https://arxiv.org/html/2610.22290v1)。<!-- source-family:SF-2026-ARXIV-2610-22290 -->

在已接纳轨迹之间采用非均匀 replay 时，还应分清三种统计对象：priority 的年龄与重算规则、buffer sampling distribution 的纠正，以及 action 的 current/behavior ratio。旧 reward priority 可以保持固定，advantage/TD priority 则可能随模型重算；二者都不由“轨迹尚未超时”自动成为当前学习价值真值。对 base priority 施加年龄衰减是一种降低旧排序支配的 proposal，不能让年龄取得 reward 正确性或 state-distribution admission 权。<!-- source-family:SF-2026-ARXIV-2604-16918 -->

采样权重与 action ratio 也不能互相代替：前者回应 buffer 的非均匀抽样，后者回应条件 action policy mismatch，仍不自动纠正 state distribution 与历史相关性。原文默认 FreshPER 不用 buffer IS，而对照 Standard PER 使用 IS，收益不能全部归因 decay；衰减尺度的失败、简单任务暂态不稳与饱和结果仍需保留。priority 重算与年龄控制增加 metadata/诊断成本，ESS 或 KL 的近似动机不是硬有效性证明；reward 改变、权重方差高或排序信号不可信时，缩短 buffer、重算优先级或回退均匀/fresh-only 采样更容易审计。<!-- source-family:SF-2026-ARXIV-2604-16918 -->

当 replay 与弹性资源一起调节时，batch 中允许复用多少与这些样本获得多少 loss influence 还应是两个旋钮：前者限制已用样本的 admission 比例，后者在其 importance weight 上另作衰减。Processed tokens 包含 replay，不能冒充 fresh 生成量。[受限异步运行时](https://arxiv.org/html/2610.21640v1)又按完整 replica 组切换 trainer/rollout 角色，尽量保原 shard 布局；初始化、CPU 驻留、权重/optimizer 复制和 cooldown 都不免费。其理想方差分析依赖 fresh 无偏及 fresh/replay 误差不相关，实测主要是短程处理速率和 training reward，不授 heldout 能力保持或普遍收敛。供需估计、样本身份或质量不稳时，保留 fresh-only、窄版本窗口和固定资源，而不以较忙的 trainer 自行提高旧样本的统计资格。<!-- source-family:SF-2026-ARXIV-2610-21640 -->

Agent RL 还要求 environment failure 与 policy staleness 使用不同终态。Gateway 可以保留服务端实际 token ids，
避免客户端 retokenization 改写 action/loss mask；trajectory 进入 buffer 前再联合检查 generating-policy version、
environment outcome、failure reason 与 reward completeness：

```text
gateway-owned token lineage + environment-owned transition
→ COMPLETE | ENV_FAILED | CANCELLED | STALE
→ only compatible COMPLETE trajectories enter the update population
```

这样 token-in/token-out 解决的是序列身份，version filtering 解决的是 policy lineage，environment state machine
解决的是执行是否形成有效 sample，三者不能用一个“rollout 成功”布尔值替代。代价是 sample drop、buffer holes、
weight-sync race 和 crash recovery；严格同步 loop 在 rollout 短、环境稳定或 off-policy bias 难估时仍更容易证明。

Staleness 也不是 policy identity 的全部。即使 rollout 与 training 标记为同一 checkpoint，二者若经过不同
quantization graph、scale/granularity 或 kernel 数值路径，行为 policy 仍可能不同：

```text
policy identity
= checkpoint / tokenizer / decoding contract
+ forward precision graph
+ quantization scale and granularity
+ operator / kernel version
```

即使两端都声明BF16，kernel fusion仍可能移动中间舍入边界：`R(g(R(f(x))))`与`R(g(f(x)))`的最终dtype相同，送入后续算子的值却可能不同。因此诊断数值身份还应比较同权重、同token序列下的实际执行模式，而不是先把所有偏差解释为staleness，或一律提高训练精度。[受限Qwen数学RL对照](https://arxiv.org/pdf/2610.32951v1)中，compiled/compiled和eager/eager稳定，交叉执行模式崩溃；仅将RoPE路径（存在时含Q/K norm）的中间计算保留FP32、输出仍cast BF16，即可避免所画runs的collapse，同时保留非零rollout–training KL。这个结果只支持选择性对齐的条件分支，不证明RoPE是任意模型的唯一敏感区域，也不要求或认证全栈bitwise相等。

对齐范围应由受控质量与成本一起决定：同一研究中，增加其他region的局部精度并不总让静态KL下降，所以“精度更高”“KL更小”和“RL更稳定”不是可互换的排序。其RoPE-only额外0.90–2.04%只来自固定长度、八GPU的forward/backward计时，不含rollout、optimizer update或data loading，不能作为端到端RL开销；独立训练seeds与跨架构鲁棒性仍未建立。记录fusion/rounding配置并支付匹配重算、局部高精度与质量回归成本后，再决定最小必要对齐范围；无法定位或换backend后失准时，保留已匹配的执行模式、较保守数值路径及原算法基线，不用一次非零KL稳定运行批准其他配置。<!-- source-family:SF-2026-ARXIV-2610-32951 -->

数值对齐还可以改变两端共同采用的16-bit格式，而不只是把某个算子抬到FP32。BF16用较宽exponent换较粗mantissa，在动态范围大、overflow风险高或不希望维护loss scaling时仍合理；若RL微调的实际weight/activation/gradient范围可控，uniform FP16则以较窄range换更细resolution，可能缩小不同训练与rollout backend的舍入差异。这是与选择性高精度、匹配kernel及算法纠偏共存的替代分支，不是从“都是16-bit”推出策略相同，也不是把FP16当所有模型的默认升级。

[受限的精度对照](https://arxiv.org/html/2510.26788v1#S3)将同weights的概率诊断与任务质量分开：前者关闭top-p并用temperature1比较，后者的FP16静态分数并非逐项优于BF16；BF16训练搭配FP32推理也可稳定，但付出更高推理费用。FP16仍有数值spike和有限range，loss scaling、overflow检测与跨worker一致性都需实测，不能由预训练已经稳定就认定微调不会溢出。选择应同时回归概率偏差、heldout质量与完整训练成本；筛出的可解训练集达标、单框架曲线或更细mantissa不证明任意backend收敛，也不消除重要性修正和policy-version控制。范围或稳定性不合时，保留BF16、局部FP32/匹配执行路径及原算法基线。<!-- source-family:SF-2025-ARXIV-2510-26788 -->

需要低比特部署，也不意味着目标量化网格必须在RL期间进入优化。可以先完成较高精度RL，再对同一个checkpoint做PTQ，把学习过程与部署格式回归分开；另一分支QLoRA则在RL期间冻结量化基座、只更新adapter，不属于“训练后再量化”。[受限数学RL对照](https://arxiv.org/html/2511.15694v1#S2)中，attention权重INT8 RTN/STE训练的最终reward可低于先RL后PTQ，但这不证明QAT普遍损害RL：量化范围、可训参数、学习率和输出预算并未全部配平，QLoRA也不是每个size最好。应将量化插入时机与两端执行数值身份分开选择，不把fine-tuning经验或同名位宽直接搬成RL默认方案。

比较时须绑定原RL checkpoint、训练/rollout/评价的格式与长度、可训量、adapter合并及最终导出，并保留高精度和各阶段的质量回归。平均evaluation reward不是量化误差，训练与评价同时延长completion的收益也不是单独解码效果；仅按model-size画出的前沿不含optimizer、KV或完整服务费用。原结果支持受测配置中的替代路径，不证明突然量化是唯一退步原因、提前QAT已能修复或四位无损。全部RL、校准/量化、adapter/高精度状态与最终产物验收均计费；质量、执行身份或净成本失配时，保高精度原模型、较保守PTQ或独立验收的adapter路径，不由较小权重文件批准收敛、吞吐和服务SLO。

<!-- source-family:SF-2025-ARXIV-2511-15694 -->

低精度差异还可能通过 importance correction 改变裁剪边界，而不是仅增加 log-prob 噪声。设高精度旧策略为 proximal policy，量化 rollout 为 behavior policy，截断修正系数为 `r = π_behavior / max(π_behavior, π_proximal/C) ≤ 1`。把它吸收到 proximal ratio 后，正优势分支的有效上界会缩成原上界乘以 `r`；仅在 `π_proximal/π_behavior > C`、即 `r<1` 时，扩大 proximal ratio 的正侧上界至 `(1+ε)/r`，才能补偿这项额外收缩，负侧边界并未同样放宽。这是特定截断估计器与 clipping 的接口修正，不证明无偏或一般 trust-region 保证，也不替代后面的负优势数值校准。

即使目标人口校正了，高精度 master weights 的小更新仍可能落在量化网格同一格内，使 rollout 的实际参数不动。一个受限分支在训练前缩放权重、反向缩放相邻 activation，并将变换折入已有归一化参数，使权重变化相对于固定量化步长更可见；这改变的是更新可分辨率，不是给所有 optimizer 统一乘 `s²` 的精确保证。[作者实验](https://arxiv.org/html/2602.13953v1)仍有 FP8 单次 greedy 数学得分退步和缩放过大失效；权重/activation 精度、量化粒度、变换与学习率必须一起验收。独立 inference QPS 测量不能算 RL 端到端收益，质量或数值身份失准时保留高精度 rollout 和原 clipping 基线。<!-- source-family:SF-2026-ARXIV-2602-13953 -->

网格停滞还可能同时存在于 trainer 与 sampler，使二者的 ratio 检查看不见上游 master 的 lag。BF16 最近舍入会长期压住未跨半格的小更新；双方都读取它的导出副本时，局部 log-prob 可以相近，FP32 checkpoint 却不是实际生成训练数据的那份策略。[Fair Cast v1 §3–7/9](https://arxiv.org/html/2610.41073v1#S5)的修复包含两件事：以 stochastic rounding 或 error feedback 传递小更新，并让 loss forward 使用相同 served copy、对 master 传 STE 梯度；只改导出而让 loss 读另一副本可导致训练崩溃。Activation checkpointing 的反向重算也须读取同一副本，无偏权重或时间平均误差不等于非线性 policy 的期望相同。

移除 lag 也会移除它偶然提供的低通正则，某些任务反而退步；需要平滑时可显式选 EMA，而不是依赖数值格式暗设延迟。该分支增加导出计算、error-feedback residual 与更多 changed weights，可能降低稀疏权重同步的压缩率；全部 rollout、loss 重算、checkpoint/导出格式回归都要计费。作者结果只到 4B、同一训练实现且部分单 seed，不能授予 frontier 训练普遍稳定性。应分别评价 master、served 与最终部署格式，保留经质量验收的原最近舍入或显式平滑分支，不以“一行 cast”替代完整数值契约。<!-- source-family:SF-2026-ARXIV-2610-41073 -->

多轮交互还须分开“此刻动作概率接近”与“以何种概率到达此刻”。在环境转移和交互协议相同、支持满足绝对连续条件时，到达状态的likelihood ratio包含此前所有policy动作；观察本身不乘进policy似然，却改变之后的上下文。因此，W/A与KV已对齐后，当前token的低KL仍可能掩盖历史执行差异。一条[受限量化Agent RL分支](https://arxiv.org/html/2610.35303v1#S3)沿policy-token累积log-ratio并裁剪，再按action segment中权重的有效样本量分配固定的平方位移预算，用 `W_t=1+α_s(Ŵ_t−1)` 将支持集中过强的段退向1。这里的支持是权重集中度，不是语义证据；detach后的有界系数只重权原loss，不恢复精确无偏的完整前缀估计。原对照支持该分配在所测多轮任务中缓解后段退化，却非所有学习曲线都胜原QAT，多seed覆盖也有限。它复用已得log-prob，仍支付prefix/segment统计及求解成本；环境或支持改变、统计失准时，保留较高精度rollout、原对齐路径和已校准的局部修正，不让小KL认证整条状态轨迹。<!-- source-family:SF-2026-ARXIV-2610-35303 -->

同一权重下仍无法严格重算rollout时，还可以把前向数值与梯度计算分责：令 `l = l_dense + stop_gradient(l_scheduled − l_dense)`，由相同batch组成、执行schedule及kernel的无梯度重放提供log-prob数值，而dense learner提供梯度。[ScaleRLT的有限looped-model对照](https://arxiv.org/html/2610.34427v1#S4)支持这种接口，额外replay却不是免费，dense梯度也只在所测精度上可比，不与scheduled梯度恒等。相同旧权重的校正依赖每个rollout batch只做一次更新；多次更新必须重算，换backend或独立重放单请求也会破坏bitwise条件。严格gate通过并不认证任务质量：原生全深读出仍可更早达到较高质量，短任务的bf16无gate对照也未显示显著质量损失。应分别验数值合同、优化误差和time-to-quality；严格复算并非必要或重放不划算时，保留已校准的普通dense路径，而非用零KL自签更优训练。<!-- source-family:SF-2026-ARXIV-2610-34427 -->

### MoE Route Replay 也属于 Behavior-policy Identity

<!-- semantic-body-binding:SF-2026-ARXIV-2606-00395:start -->
MoE rollout 若只保存 token、log-prob 与 checkpoint，仍可能漏掉决定实际前向路径的 expert route。直接在训练时用当前 router 重新选择 expert，最简单却会让 importance estimation 比较两个不同执行路径；只保存最终 expert ID 又无法解释 top-k 选择、容量冲突或 router revision。更严格的 sample identity 应把 rollout 时的 predicted route、router/policy revision 与路由约束一起冻结，训练时重放同一路径，再判断该样本能否进入当前 update。

Route replay 把 behavior-policy identity 扩展到条件计算控制流，减少 rollout/training 路径漂移；代价是 route metadata、expert 可用性、负载不均和旧路由与当前参数失配。它不能绕过 staleness gate，也不授权训练端为提高吞吐静默改路。路由缺失、expert 不可用或版本差距超过边界时，应丢弃样本、重新 rollout，或回退 current-policy routing 并把它作为不同实验分支。论文只支持披露的 MoE RL 设定，不证明任意 router、并行拓扑或异步系统都获得相同收益。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-00395:end -->

固定执行路径还要分清保存什么：一条重放分支只记录rollout的Top-k expert mask，learner在这份mask内重新对当前training logits作softmax，再组合专家输出；离散选择固定，router的连续权重仍可有梯度。

例如采样时选中甲、乙，权重各半。训练时两者的 logit 差若变成 `log 3`，即使仍只让甲、乙入选，重新归一后权重也会变成 0.75 和 0.25。若这两个专家对某一维分别输出 2 和 0，固定专家输出只改混合权重，就足以让这一维从 1 变成 1.5。反过来，若掩码内只有一个专家且只在掩码内归一，权重恒为 1，这条混合路径就不给路由分数传梯度。

[R3 的受限方法](https://arxiv.org/html/2510.11370v1#S4)因此减少选路差异，却不使两端gating权重、activation或token概率恒等，也不自动消除陈旧性。多turn复用还须把prefix的mask与KV共同绑定到相同模型、路由约束和实际token历史；这是由消费边界提出的工程要求，不是文本相同即可跨更新复用的证书。与额外importance校正叠加可能退步，各任务取不同best step也非一份同预算最终artifact。路由记录/传输、缓存驻留、复算与未用rollout及完整质量回归均计费；mask缺失、专家/版本不兼容或净质量失配时，重采、退回一致后端或原已验route分支，不让路径一致替分布等价和长期稳定性签字。

<!-- source-family:SF-2025-ARXIV-2510-11370 -->

两端同意重放 Top-k，还要同意这些编号指向什么。Rollout 为了平衡负载，可以把同一个逻辑 expert 放到不同物理副本；重放需要的是模型选中的逻辑 expert，而不是那次执行用了哪张卡的哪个槽位。层号也一样：若 trace 为每一层留槽、learner 只为 MoE 层建 router，在第一层是 dense 的模型上按 router 数组下标对齐，会把后续层整体错开。应在 rollout 侧确认捕获器实际写出记录，保存物理重映射前的逻辑 ID 和全局层号；learner 绑定同一批 token 与模型版本，再按自己的布局消费。若分派允许重复 ID，通信分片大小应由实际路由图而非 `token 数 × k` 推断。[一次跨 vLLM、verl 和 Megatron 的纠错](https://www.mindlab.im/updates/router-replay-r3-why-it-failed-and-how-we-fixed-it)表明，形状正确甚至全非空并不证明这份 trace 可重放；单一模型的联合修复也不证明每项改动独立有效，更不授 bitwise 等价。记录、传输和版本校验需要成本；身份对不上时，保留重采或另行标明的当前路由分支，不把错误路线作为原样本的实际路径。<!-- source-family:SF-2026-MINDLAB-ROUTER-REPLAY-R3 -->

MoE的另一分支不重放原route，而把rollout与当前router差额形成detached sample weight，再调节token-policy更新。[RSPO的受限分支](https://arxiv.org/html/2510.23027v1)由此让route drift参与训练信号，但额外权重改变估计目标，不自动是原joint importance ratio的无偏实现。冻结router、较小gamma与允许gamma梯度各有反侧，稳定配置不证明任意MoE/任意offpolicy跨度均稳定；参数、route与概率快照必须同一身份。router前向、统计/权重、全部rollout及收敛/旧能力回归都付费，不能只由更好reward批准质量或吞吐。权重支持、数值或质量失配时，保route replay、较小更新跨度与已验普通GRPO，不由局部校正名义跳过真正分布和梯度核验。
<!-- source-family:SF-2025-ARXIV-2510-23027 -->

修正选路漂移也可前移到两端的数值配方，而不记录或重权route：对激活量化残差另作低精度投影，能改善单端线性近似，却不保证rollout与learner更接近。一个[受限MoE模拟量化对照](https://arxiv.org/html/2611.04376v1)中，dense模型的仅rollout残差恢复未能恢复任务；router权重虽保持BF16，上游activation变化仍会改变其离散选择。将相同层的恢复同时用于两端，并分别检查训练反向及只量化experts的scope，才在该配置中缩小概率/路由差和任务差额。这不是所有MoE必须对称的定理：单边在部分scope已有改善，较高PCC与route overlap也不等实际同分布，部分任务仍落后BF16。残差、额外前反向、两端校准和完整任务回归均付费；该研究没有原生FP4资源测量，不能从模拟质量恢复推出加速或免费同精度。数值支持、质量或费用未闭时保BF16、已核route replay/较保守低精分支，不让router格式或“对称”配置名自签长期稳定。<!-- source-family:SF-2026-ARXIV-2611-04376 -->

一种收敛优先的方案，是让 rollout graph 成为 training forward graph 的数值一致子图，使两边共享 FP8
precision flow，而训练额外保留高精度 master state 和 backward path。它用更一致的 policy coordinate 换取
低精度 rollout/training 的速度机会；代价是训练栈必须支持相同量化算子、activation/gradient 精度设计和
硬件能力。BF16 仍是机制最简单、数值边界最清楚的基线。单篇 FP8 实验不能证明所有模型、长度与 objective
都能保持收敛，更不能把“相同权重版本”简化成“相同 policy”。

这份数值合同还须验收真实物化状态，而不是配置名称。对低精度learner，更高精度sampler不一定更接近它，使用同一量化grid可减少两边误差之差，但上游activation和kernel仍会留下差异。同步后形状与dtype相同，也不证明load时派生的swizzled scales、expert packing或graph捕获的storage已经更新；应读取engine真正持有的层集合，并用消费这些派生布局的kernel做有限探针，记录未覆盖层和未能运行的检查。[一次Blackwell RL研究](https://arxiv.org/html/2610.34915v1#S9)中，普通成功回执和KL报警确实漏过这种错误；探针自身也不覆盖全部graph或证明全模型正确。共享grid比较同时改变权重、激活与kernel，不能把收益全归某个分量，更不能据短期正常训练授长期收敛。

性能判断则应固定工作量后再拆费用：RL回答变短时，每step更快或每token更慢都可能只是固定成本占比变化。同一token数据只改变microbatch数，可以区分一次性同步费与每微批量化/调度费；更多低精度GEMM并不保证抵消host开销。上述研究中的微批交点是具体模型、host与配方下的测量，不是通用阈值；额外同步验证和完整rollout/learner阶段都要计费。无法验证物化身份或time-to-quality时，保留原BF16全路径、已核同步机制与固定负载测量，不用名义低精度或单步提速替代验收。<!-- source-family:SF-2026-ARXIV-2610-34915 -->

还要区分 fake quant 的数值模拟与实际训练算术：高精度 GEMM 读取经过舍入/反量化的值，不等于 rollout 所执行的低比特 GEMM。一个更严格的对齐分支在 learner forward 使用实际低精度路径计算 log-prob，同时保留高精度 master weights、STE 和 backward；更新后将 materialized 量化权重发布给 rollout，连同 scale/granularity、kernel 与量化配置冻结数值身份。W4A16 只将权重降到四位，activation 仍为十六位，不能统称两者低比特；相同 artifact 也不承诺跨 kernel、batch 或设备 bitwise 相同。它增加训练栈适配、量化发布及回归成本，不能顺便证明 clipping objective 的信任域或普遍稳定性；必要算子不兼容、质量退步或 identity 无法核实时，BF16 及显式记录 sampler–learner 差异仍是可用回退。<!-- source-family:SF-2026-ARXIV-2604-07853 -->

低比特误差还可能集中在少数完整responses和少数activation channels，不能把两者当同一筛选人口。一条受限分支以training probability过低的token数量或连续段作proxy，触发后令整条response的advantage为零，但保留原组reward均值、标准差及分母，不用survivors重算。这避免隐式放大幸存项，却改变更新支持，不证明原on-policy梯度无偏；罕见token也不自动等数值错误，丢弃人口与任务覆盖必须单独报告。

Channel保护则改变两端共同消费的数值路径：根据前步统计挑出少量敏感input channels走较高精度分支，其余保持低比特，并在mask后重算scale；选择、packing和同步都随更新成为engine身份。[FourSight的受限实验](https://arxiv.org/html/2611.04887v1)支持这种与sequence筛选分开的控制，但部分任务只做channel保护反而更好，层级松弛误差上界也不保证整网稳定。统计、重选/重pack、双分支及全部采样/评分/回归均计费，固定trajectory计时不能与首次到达质量阈值的步数倍率直接相乘，更不能把FP4部署后的BF16训练对照称为原生BF16。支持、质量或真实费用不合时，保较高精度全路径、原组更新与已核数值对齐，不由少量高精度channel批准普遍收敛和服务吞吐。<!-- source-family:SF-2026-ARXIV-2611-04887 -->

数值路径对齐之后，还要检查这些状态由哪份权重生成。多turn rollout跨越异步weight refresh时，旧attention KV、卷积历史与recurrent state都可能不再对应新policy；只更新参数文件并不重建它们。[Arctic-SWE的受限混合架构对照](https://arxiv.org/html/2610.24914v1#S3)在刷新时失效全部cache并重Prefill保留历史，另用小可解task池的长训练同时观察reward、entropy和rollout–trainer mismatch，区分早期进步与持续稳定。此诊断不认证全数据泛化，单turn softmax中可容忍旧KV的经验也不自动属于长turn recurrent模型。重Prefill、FP32状态/传输、sandbox和调度均付费，complete-group与staleness门仍独立生效；缓存身份不可重建或吞吐代价过高时，缩短换权重边界、丢弃过旧样本或回同步rollout，不以更快收样自签目标一致。<!-- source-family:SF-2026-ARXIV-2610-24914 -->

若两端数值路径无法完全统一，另一条有条件的分支不是隐藏差异，而是在同一old weights、同一token序列上测inference/train概率绝对差，把它作为token cost扣入task advantage；再用sampled batch平均与经验容忍预算比较，调节有界penalty权重。[DC-GRPO的受限配方](https://arxiv.org/html/2606.08779v1#S5)允许在任务探索与差异压制之间作经验取舍，但batch均值控制不保证每条trajectory满足硬约束，印式也不足以认证所称Lagrangian等价或收敛。预算过紧会压制学习，过松则几乎回原GRPO；六数学任务的dense/MoE、BF16/FP8结果亦非逐项都胜。双backend重算、cost metadata与阈值/权重搜索都计费，backend或数据变化须重新校准；cost不能预测任务损害、质量回归或身份不可核时，保数值路径对齐、较高精度与原更新基线，不把低平均差异当policy等价。<!-- source-family:SF-2026-ARXIV-2606-08779 -->


纠偏还可将三个概率对象显式分开：实际 sampler 的 q、同 old weights 在 trainer 数值路径下的 p_old，以及当前 learner 的 p_θ。总 log-ratio 可拆成版本 lag 与数值差；[DLC 的受限分支](https://arxiv.org/html/2610.40945v1)只对 p_θ/p_old 的 lag 部分 clip，并对同一 clipped score 在 q 下居中，避免把固定 old-weights/engine/token 条件下的数值偏差混进同一裁剪门。奖励减去组均值后在全组平均为零，不代表每个 prefix 下的条件均值为零，也不能只去公共偏移就宣称完整轨迹无偏。<!-- source-family:SF-2026-ARXIV-2610-40945 -->

Top-k 与 tail 的有限实现还依赖尾部 q 与 p_old 成比例、相应 clip 不活跃等条件，prefix/continuation 和剩余 tail 项并未全部消失。旧权重 forward、概率 metadata、重同步与丢样都计费，所测短 SGD/少模型实验也未完全恢复 on-policy 质量，实际每 step 可更慢；不把局部 centering 或 ESS 阈值变成通用稳定、加速保证。支持、tail 或成本不合时，保数值路径对齐、fresh rollout、原 clipping 与同步基线。

拆开两类偏差之后，可以决定何时值得刷新 sampler。给定同一条已采样前缀，令当前 trainer 的分布为 `p`、实际 sampler 为 `q`，最大重要性权重为 `C`。若某个 token 的 `p(v) > Cq(v)`，即使用满上限也补不回这部分质量；对全词表累加正差 `L_C = Σ_v max(p(v) − Cq(v), 0)`，度量的是裁剪无法补回多少概率质量，不是 rollout 回报或策略梯度偏差本身。同步权重能消去版本差，但不会消去量化或执行路径让同一权重产生的残余偏差。

[Grace 的受限分支](https://arxiv.org/html/2612.02058v1#S3.SS4)以同步时测到的缺口作基线，缺口增长超过预算才触发再同步，并另用中心化与有界重加权处理引擎差异。实现读取 sampler 的 top-k LogProb，逐项计算头部缺口，将其余词表合并后只得到尾部缺口的下界；估计为零不代表裁剪无偏。对比还须绑定 `C`、采样前缀分布、sampler 版本和数值路径，否则换了一批样本也可能改变观测。作者只在所测数学任务与训练配置验证控制效果，未证明整条轨迹无偏或任意训练都适用；观测不可靠、长尾漂移或许可的权重陈旧度被突破时，应保留最大 lag 上限、定期同步或 fresh rollout。<!-- source-family:SF-2026-ARXIV-2612-02058 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-22870:start -->
即使两端统一 FP8 缩小了**前向策略身份不一致**，也不能保证更新目标在低精度下保持相同语义。GRPO 用旧策略与当前策略的 token 概率之比决定是否裁剪；两次 log-prob 的数值误差会在比值中叠加。当负优势 token 的真实比值仍高于下界、FP8 估计却越过下界时，本应继续压低坏输出的梯度被误判为已裁剪而归零。此时 checkpoint、量化路径都可以对齐，失效点却已经从 policy identity 转移到 **surrogate objective 的有效更新人口**。

一种受限的修复分支是周期性用 BF16 shadow forward 校准负优势比值的低端分位数，再结合正、负更新幅度调整另一侧边界。它保留大部分 FP8 训练路径，但额外支付参考前向、分位数估计与校准周期的成本；若样本分布或 objective 改变，边界也可能失准。现有证据只涉及作者所测的 GRPO/DAPO 模型与数学、代码任务：报告中的最高 1.5 倍是排除了 BF16 校准开销的离线训练阶段吞吐，不能当作端到端 RL 收益或普遍收敛保证。BF16 基线、数值路径对齐与裁剪校准是依次收窄不同失效面的方案，而非互相替代。<!-- source-family:SF-2026-ARXIV-2609-22870 -->
<!-- semantic-body-binding:SF-2026-ARXIV-2609-22870:end -->

<a id="asynchronous-rl-必须把-policy-staleness-写进-advantage"></a>

### 异步 RL 如何决定旧样本能否入组

异步 rollout 能提高设备利用率，代价是训练时手里的候选可能来自旧策略。把它们当作当前样本会同时误读动作概率和组内基准。保存每段真实的行为版本和 logprob 后，可以按目标约定拒收、校正或降权；不一定要改写已经算好的优势。比如订单题第三条迟到，等待原组保持了比较对象，却让本批更旧；直接把它替换成新策略的回答，则改变了另外两条答案的参照。若只允许同一版本采完整组，超出窗口后应重采。

这用吞吐换校正方差、丢样和更多版本状态；环境昂贵且 drift 慢时可接受有界陈旧，质量敏感或 policy 快速变化时回退同步 barrier。staleness 数字必须与 convergence/outcome 一起验收。

exact-v1 的支持范围仅包括其披露的 GRPO 配置、模型、rollout workload 与少量 sequential generation-optimization stages；它证明这些设置可容忍比既有假设更大的 staleness，不证明异步程度可以无界增加，也不建立跨模型通用阈值。未披露硬件、并发与生产 SLO 保持 Not Disclosed。

<!-- source-family:SF-2026-ARXIV-2605-17570 -->

<a id="policy-staleness-应进入-advantage-的可信度"></a>

### 怎样用权重集中度检查校正是否可信

数值路径、缓存和行为概率被记录以后，还要决定这些证据允许多大的更新：版本身份回答“样本来自谁”，ESS、门控和替代目标回答“当前还能怎样消费”。这两层都不能靠另一个更宽的 clip 阈值自动补全。

固定的裁剪区间既要限制一次更新，又得应付采样和训练两端的偏差。[一条按批调节的分支](https://arxiv.org/pdf/2605.12380v1#page=5)先对本批有效回答 token 计算 `ρ = 当前概率 / 行为概率`，订单例仍是 `0.3/0.2 = 1.5`。再算相对有效样本量 `e = mean(ρ)² / mean(ρ²)`。若只有两个位置、比率为 `[1.5, 0.5]`，均值为 1，平方的均值为 1.25，故 `e = 0.8`。用均值而非总和，是把有效样本量表示成了占比。

这个分支不再按正负优势选择两个裁剪目标中的小值，而是用停止梯度的 `min(ρ, e)` 乘优势和当前 logprob；两处的权重于是分别是 0.8、0.5。另以 `1−e = 0.2` 加权从当前策略到旧策略的 KL 惩罚，它约束的是本批旧策略，不是长期参考模型。即使所有位置的比率都为 1.5，`e` 也会回到 1：它量的是**已采权重有多集中**，不证明分布相同、前缀覆盖充分或样本新鲜。相同版本也要检查 rollout 引擎的数值路径。减少固定阈值调节不等于免调参；小批、重尾和数值误差会误导估计，保留高比率位置的信号也会增加方差。读数不稳时，回退固定裁剪与 KL、丢弃超龄样本或重新同步采样。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12380 -->

ESS 已经能描述旧样本的权重集中，另一个独立问题是同一批 rollout 的 reward baseline 怎样与实际梯度相配。在未截断 importance ratio、支持集相容且允许交换微分与期望的条件下，固定的 population scalar baseline 可按 \(w^2\|g\|^2\) 加权 reward 来最小化该 score-function estimator 的方差；它不是普通 group mean，也不是 learned value。一个[受限执行分支](https://arxiv.org/html/2602.17616v1)以有限 batch 的加权比值作 plug-in，并在梯度中停止对 baseline 求导；包含样本自身的估计与后续 TIS 截断不能继承固定 population baseline 的无偏性或 variance-optimal 保证。其 ESS 从未裁剪 ratios 计算，而实际更新使用 TIS，并按 off-policy ESS 与 on-policy reference 的比值平方根缩放步长；reference、behavior/current revision 与数值支持须一起保存，不能将这一经验控制称为任意 staleness 下的稳定性定理。<!-- source-family:SF-2026-ARXIV-2602-17616 -->

这个 baseline 也改变训练执行：逐 trajectory 计算 score gradient 与其范数，延迟 DP 同步，分别累积 reward-weighted 和 score 两个梯度 buffer，最后组合再 all-reduce，避免为每条 trajectory 额外再做一次 backward，而不是整批只做一次无代价反传。Qwen2.5-7B、4 H100/TP4、8192-token 单步测量仍增加约 19% step time 与14% memory；它不同于 MATH/MATH-500、lag10、4 H100 sampler加4 H100 trainer、512 rollout、4096 response/400-step 的训练对照，精度与端到端SLO未披露。同配置组件和较低固定LR反侧只支持该 population 的成本／质量取舍，不证明组合的所有提升都来自 baseline。小 batch、重尾权重、plug-in 不稳或额外缓冲不合算时，保留独立／leave-one-out基线、fresh rollout与原固定 step/clip路径，并重新匹配同质量预算。

### 异步 RL 的 trust region 应区分低熵噪声与高熵探索

统一 importance-ratio 阈值假设所有 token 的概率变化具有相同含义；在低熵 token 上，微小 train/inference discrepancy 就可能产生很大 ratio noise，而高熵 token 的较大 ratio 可能来自合法探索。按局部 entropy 缩放 deviation gate，可以把“数值/版本噪声”和“策略探索”分开处理。

entropy 不是 staleness 的充分统计量，校准错误会放进坏更新或挡住新行为；受限异步 stack 的吞吐/质量结果也不能给出通用阈值。系统仍须绑定 behavior/current policy revision、token identity 与 rollout provenance；entropy gate 失效时回退同步或严格版本有界路径。

<!-- source-family:SF-2026-ARXIV-2607-22186 -->

局部探索还可以通过改变reference正则的作用面提出，而不删除更新或奖励高熵本身：给定一份已声明的window mask，只在选中位置将独立KL loss的权重乘以小于1的系数，原task/group advantage和ratio gate继续各自计算。[ARES中可独立读取的接口](https://arxiv.org/html/2510.08457v1#S3.SS2)只允许这份局部放松，不把entropy当正确分叉，也不借未闭难度/奖励公式提供完整训练recipe。Mask来自哪份policy、能否读未来窗口、何时冻结与更新，须和reference、固定基础权重、缩放及有效token分母共同保存；它不同于按entropy筛trainer/inference漂移。长度平均、非均匀加权或只监测未选中位置的KL，均不自动等价当前policy人口的完整path KL，更不是每请求token或墙钟cap。全部rollout、entropy/reference求值、选窗/校准和独立质量/长度/费用回归均付费，较短平均输出也可能伴难题更长或部分质量反退。窗口不可信、漂移或净质量不合时，保原统一reference KL、固定预算和外层hard cap，不由局部放松批准完整AEPO的预算定理、普遍低方差或免费探索。

<!-- source-family:SF-2025-ARXIV-2510-08457 -->

也可以不估计 entropy，而直接按同一已采 token 的绝对概率差筛选：当 \(|\pi_{\mathrm{train}}(y_t)-\pi_{\mathrm{infer}}(y_t)|>\epsilon\) 时屏蔽该 token，双边规则不依赖 advantage 正负，保留项再沿原 importance-sampling 路径更新。这样，0.01→0.06不再仅因六倍 ratio 被判为大漂移，0.90→0.20也不会仅因仍在宽 ratio 区间而被保留；这是对 trainer/inference mismatch 的筛选，不是 PPO 相邻更新的 clipping。[IPO 的固定版本说明](https://github.com/PrimeIntellect-ai/prime-rl/blob/v0.10.0/docs/ipo.md)只在 GLM-4.5-Air、SWE、最多64步陈旧且无router replay的极端配方中支持这一替代分支，通常IcePop也稳定，过严的 \(\epsilon=0.1\) 还出现熵坍缩。该绝对差只对应“此token/其他”二分的TV，不约束完整词表分布；删样也改变有效更新人口，不恢复无偏性。额外评分、阈值校准与废样都计费，仍须沿用版本/support检查；mask失准或任务覆盖受损时刷新rollout、退回原ratio gate或同步路径，不能靠放宽阈值批准无限陈旧。<!-- source-family:SF-2026-PRIME-RL-010-IPO -->

### 替代目标与采样 View 不能被一个 Staleness 数字概括

有界陈旧还可采用另一条目标分支：不以 importance ratio 直接乘 policy-gradient 项，而在 behavior 样本上拟合 advantage-weighted log-likelihood，加上 sentence-level log-ratio 的二次正则。[一个 ratio-free 分析](https://arxiv.org/html/2605.28150v1#S3)把它写成回归目标；在正支持、可归一、β>0 与分布空间内部 stationary point 等条件下，目标比值 ρ 满足 `log ρ + τρ = A/β`。这是受正则与归一约束的替代目标，不是原 policy gradient 的无偏恢复，更不保证共享神经网络训练抵达该 stationary 分布。

这时 baseline 平移可能改变目标分布：它通过 population exponential mass 改变归一参数 τ 的符号和形状，不能沿用普通精确 on-policy score-function 中“加常数不改期望梯度”的直觉。有限 G 的 logsumexp 居中不等于 population 恒等；`r−groupmean+β` 还含样本自身 reward，其条件期望与实际组统计应分开。受限 Qwen3-8B 数学、G=4 和 lag 32–256 对照不授任意异步深度或普遍优于 PPO/GRPO。Behavior/current scoring、版本、advantage 与 β 的口径、额外验证都要计入成本；支持或质量失配时刷新 rollout、回退原 ratio/clipping 或同步训练，而不是只因去掉一个权重就批准无限陈旧。<!-- source-family:SF-2026-ARXIV-2605-28150 -->

昂贵实验不必等整条episode结束才更新：可把相邻可信实验结果之间的主模型新动作冻结成window，以开始时history为条件，只给本窗新token分配该次结果与局部趋势的共享权重。它优化局部window目标，不自动等价完整任务回报；继承上下文、subagent及无feedback失败须分别标注。异步window还要逐token记录实际rollout概率，只对PG项校正或拒绝失配token，KL、entropy和归一分母仍按原mask保留；局部ratio不是整轨迹无偏保证。窗口化减少等待却增加切分、版本和可信feedback状态，净成本与最终实验质量需独立验收；反馈慢、噪声或状态失配时保留完整trajectory、同步barrier与原outcome credit。 受限实验中的update等待占比不等于等总预算的训练提速。 [必要方法与反侧](https://arxiv.org/html/2610.22344v1)。<!-- source-family:SF-2026-ARXIV-2610-22344 -->

但版本年龄不是 train/rollout mismatch 的唯一来源，同一权重也可能因 precision 或 kernel 路径产生概率差异。除了对已经接纳的样本校正ratio，一个更保守的分支先对prompt整组做admission：以rollout policy下的概率比估计 \(\mathcal K(x)=\mathbb E[r-1-\log r]\)，只有估计drift低于阈值 \(\tau\) 才让该prompt的整组输出进入gradient。这里 \(r\) 比较current与rollout policy在同一scored对象上的概率；scoring、support与估计方法也须明确。若能用真实条件期望筛题，相当于在 \(P(X\mid\mathcal K(x)<\tau)\) 上更新。若用同一组回答估计漂移并更新，实际接纳的是 `P(X,Y₁:G | 估计漂移(X,Y₁:G)<τ)`：即使题目不变，碰巧抽到哪些回答也会影响入选。因此这不只是对原prompt人口做importance correction；低drift更不等于样本正确或reward可靠。<!-- source-family:SF-2026-ARXIV-2512-24618 -->

这用额外scoring、整组丢样和可能的重采成本换较窄的更新支持，也会把高drift任务持续排除。因此要分别保存原prompt人口、接纳/拒收切片、阈值、behavior/current revision与数值路径，并检验有限样本估计及目标覆盖；不能把条件目标称为原人口的无偏优化。[Youtu-LLM v1 §4.2.2/Fig13](https://arxiv.org/html/2512.24618v1)只给内部math/code上的局部训练动态，未建立通用阈值、任意kernel一致性或FP16普遍优于BF16。估计不稳、拒收率过高或重要任务被饿死时，应校验数值路径、刷新rollout并退回同步/版本有界采样，而不是仅放宽阈值后宣称原目标已恢复；普通ratio/clipping在mismatch可控时仍是更简单的旧路。

整组拒收之外，还可以对已生成的完整 sequence 做 soft reshaping。固定 behavior 分布 μ 与 current policy π，令 W=π/μ；在正支持、可归一和所声明 KL 混合及期望比值约束可行的条件下，变分 proposal 具有 Q∝μ W^α exp(−λW) 的形式。训练再用按 advantage 符号选择的可调幂次与指数 kernel，将 detached sequence weight 乘到整串 log-probability 更新上，不另以长度平均。这改变被强调的 sequence 人口，而不是自动恢复 π 下的无偏 policy gradient；比值期望只是约束 proxy，不是实际 advantage 与 score-function 梯度方差的完整证明。<!-- source-family:SF-2026-ARXIV-2602-10693 -->

该分支增加 behavior/current scoring、支持检查与 sign-kernel 校准成本，也不能替代 train/rollout 数值一致性。原受限数学实验通过批内多个 update 改变 staleness，并非固定墙钟或任意版本年龄保证；同标配置的两张结果表、负 advantage 参数解释存在冲突，不能据此指定唯一最优参数或拼接准确率。比值估计、kernel 或任务覆盖不稳时，应刷新 rollout、回退已有 ratio/clipping、整组 admission 或同步路径，而不是把 soft weight 当作 reward 可靠性和无限陈旧容忍证书。[必要机制与反侧](https://arxiv.org/html/2602.10693v1)见 §3、Appendix B、Tables1–2 与 §4.6。

即使权重和数值路径相同，rollout 的历史 view 也会创造另一个 sampler：KV 被压缩后，生成策略以稀疏历史为条件，而 dense old policy 和当前 learner 仍以完整历史评分。于是 policy ratio 要分成 learner/dense-old 的版本差异，与 dense-old/sparse-sampler 的 view 差异；后者不能藏在一个旧 checkpoint 名字里。一个受限分支用同 prefix 的逐 token 比值 ξ 检测极端不一致，任一 token 低于阈值就令整条 response 不参与梯度，再把保留项的 ξ 放到仅约束 learner/dense-old 的 clipping 之外。这分别改变 response admission 与 token update 权重，不让压缩算子拥有 reward 或逻辑正确性的判断权。<!-- source-family:SF-2026-ARXIV-2601-10079 -->

两个局部概率比相乘可以消去 dense-old，但没有因此恢复稀疏 sampler 已产生的 prefix 人口；response 拒收、group advantage 和 clipping 也不能继承完整 dense RL 的无偏保证。低 ξ 只是相对概率异常，不证明 hallucination、数学 support 为零或推理无效。[Sparse-RL 的受限实验](https://arxiv.org/html/2601.10079v1)在四个1–7B模型、R-KV/SnapKV、binary数学 verifier、4 H20 与400 steps下支持这种稳定化分支；512-token KV预算的有效性不普遍，128预算会退化，部分模型仍低于 dense baseline。KV retained-token 节省也不是总显存或端到端加速：dense scoring、拒收废样、比值方差和 view/mapping 身份都增加成本。拒收率过高、必要历史丢失或 verifier 不可靠时，应回退完整 KV、fresh/dense rollout 与现有同步或有界陈旧路径。

## 从 Sequence Reward 到 Typed Trajectory

服务化解决 trajectory 从哪里来，不解决 credit 应落在哪个 decision boundary。单轮、同角色、单 verifier 的 sequence reward 仍是最小方案；当角色、阶段、环境状态和分支增多时，样本 identity 必须先细化，才能讨论更局部的 advantage、持久 partial rollout 或跨 policy reuse。

### 多步 Credit 要先分配给 Action，再分配给 Token

把 episode reward 均匀广播给所有 token，在 token 等权聚合时会让长动作获得隐式更大权重；若先按 action 长度归一，权重口径又不同。共同的回报系数也不直接区分各步的局部作用。一个更守恒的分解先用 temporal signal 分配 action-level credit，再根据 teacher–student likelihood gap 等证据分到该 action 的 token；归一化必须保证总 credit 和符号不被长度改变。

Credit granularity 也不必在整个 episode 固定。可以用 state criticality proxy 在 episode-level 与 step-level advantage 之间调节：关键转移获得更细 credit，普通区段保留低方差的粗粒度回报。NLL 或 uncertainty 只是 proposal，不是因果贡献；proxy 失配、环境短或 verifier 很弱时，固定 episode/step 分支仍更稳健，最终 reward authority 不能交给 criticality estimator。

<!-- source-family:SF-2026-ARXIV-2609-12424 -->

这种估计会继承 value/teacher bias，并增加额外推理成本。reward 本就稠密、动作短或 teacher 不可靠时，简单 outcome advantage 仍可能更稳。验收应同时检查 credit conservation、长度敏感性与最终 policy，而不是只看训练 loss。

<!-- source-family: arxiv:2608.07118v1; daily-trace: papers/2026/08/10/README.md; semantic-body-binding: action-then-token-credit-conservation -->

### Hierarchy of Groups 必须成为 Trajectory Identity

标准 GRPO 假设同一 prompt 下采样的 responses 共享可比较起点，组内相对 reward 因而能近似 advantage；长程 Agent 在不同历史中到达相似当前 observation 时，若只按当前 prompt 分组，会把不同 hidden context 的结果当作同一条件分布。更细的 group contract 可以先按任务/当前 state 建立外层比较，再按 history/context identity 建立内层组，只在可比较层级内归一化和聚合 credit。trajectory store 拥有完整历史与 behavior-policy identity，group builder 产生可审计 membership，optimizer 只消费已经冻结的 group graph。

层级分组改善 context inconsistency，却减少每组有效样本、增加方差、history hashing/压缩错误与 group fragmentation；过粗会混入不可比样本，过细又退化成没有相对基线。短任务、同 prompt 独立 rollout 或 history 对动作无影响时，普通 GRPO 仍更简单。无法证明 state equivalence 时，应保留 trajectory-level reward、扩大重新采样或使用 critic/监督信号，而不能用语义相似度伪造同分布组。

前述重采样人口原则还要带入父rollout与子调用的层级：同一原query的各次父rollout可能调用不同数量的subagent，为固定batch形状，先把每个父的子轨迹随机重复或删至同一数量，再由这个新group估mean/std，会同时把原每call权重改成每父近似等权的比较，而不只是补齐tensor。[受限异频训练分支](https://arxiv.org/html/2511.13288v1#S4.SS1)把主/子policy分别更新、经共享store传reward，但相同query、固定shape和免跨server反传都不证明子调用history可比、联合on-policy或独立因果信用。应让group builder明确选择原每call还是每父测度，保存raw parent/call、重复权重/被删支持、resampled membership和两份behavior-policy/history及reward版本；副本不是新rollout，重采样后已变的优势也不能只靠序列ratio恢复原估计器。零调用无法从空集复制，零方差、失败调用与版本失配必须显式处置；这些是采用前提，不是该稿已验证的完整实现。原稿sub-current likelihood文字与其目标式身份未闭，亦不照录确定recipe；联合训练与冻结子策略对照还改变容量和全费。双角色初训/更新、全部工具/评分、共享store与副本驻留均计费；组目标、版本或净质量预算不清时，保变长/masked batch、原独立完整组或固定consumer，不由形状一致和较高平滑reward批准梯度等价与稳定协作。
<!-- source-family:SF-2025-ARXIV-2511-13288 -->

若细分history后局部比较太稀疏，还可有界借用其他任务的同类进度：以已接受动作和观察维护任务相对状态，把具体动作映射成功能，先在原context内中心化return、再让每context平衡地向共享统计贡献，而不让高频复访支配偏好。[受限跨任务信用分支](https://arxiv.org/html/2611.03005v1)用衰减历史、比较双方的有效context支持与估计不确定性缩小不可靠差额，不足时保本地或终局信用；额外状态只服务估计器，不偷偷扩展policy可见history。这样的抽象是允许近似共享的假设，不是隐藏state等价，EMA亦不消除旧policy偏差，先写本批再读取还保自耦合。应共同保存进度/动作映射、policy/reward、统计更新顺序与reset身份，独立核验真实成功；同任务记得更久反而可更差，更多非零credit不能自签正确性。规则制备、分组、历史驻留与全部训练均付费；迁移、支持或净收益不足时，隔离统计、保完整history的本地组、终局reward或已校准critic，不由无需新增rollout批准无偏优化或可靠长期规划。<!-- source-family:SF-2026-ARXIV-2611-03005 -->

分组还可只改变policy更新的耦合，而保持原advantage不变：在可比较context与同一canonical执行effect的有效响应中，先按长度归一各response的ratio、再在cell内共享平均ratio，使不同文字实现共同提出这个effect的更新方向。它不同于重估组reward，也不意味着文字相同或action同名就拥有相同隐藏状态；size不足、执行无效或截断者保留原目标。有限cell、长度归一和PPOclipping得到的是局部surrogate，不是完整effect-policy的无偏importance ratio或单调改进证书。Parser/contextkey、成员与token聚合须随更新冻结，另验真实任务质量、cell覆盖与全部分组/训练费用；别名、支持或净质量不合时，保留原response-wise更新和明确的state/critic监督。 [受限原文](https://arxiv.org/html/2610.29427v1)。<!-- source-family:SF-2026-ARXIV-2610-29427 -->

搜索状态还可以按“已经取得哪些任务条件”提出比较组，而不按页面文本相似度合并：离线用参考答案与成功轨迹构造有限原子条件，verifier把每步证据累计成bitset，按动作前的已满足集合归组，将本步新满足条件数的组内信用与终局信用混合。这里条件、判定器与累计规则都是group identity；相同集合不保证历史或剩余动作分布等价，单调OR还会固化误判，不能称真实知识或无偏贡献。条件构造、成功reference与逐步核验均付费，异步重叠不是零成本。原文Eq5与Algorithm1的时点索引未统一，此处只按算法说明动作前分组，不搬整套精确处方或认证实现；状态不可离散、gold或可靠verifier缺失时保留完整history、原outcome组或critic。 [必要方法与反侧](https://arxiv.org/html/2610.22331v1)。<!-- source-family:SF-2026-ARXIV-2610-22331 -->

同任务的本批轨迹还可以先组织成采样状态图，再构造局部比较，而不只把终局reward向整轨广播：按已声明的状态规范化合并节点、保留有效观测转移，从本批成功节点反向找最短步数，取相邻节点势值差作为动作信用代理，在同节点动作组内归一后与原终局组信用混合。单一动作的局部比较没有相对信号，仍需保留终局项；没有成功锚点、合并不可靠或历史不等价时，回到原轨迹组、明确状态监督或critic，不能由embedding近或图上可达批准同分布。[有限状态图对照](https://arxiv.org/html/2603.18859v1)支持这项替代接口，但最短路径不含转移概率，也不识别真实贡献或授无偏/稳定保证；文档相似或动作后追加属性可能把不同history误并，少采样也可能把未见成功误当不可达。构图、规范化/embedding、环境rollout和训练均付费，合并成员、任务/behavior-policy与成功判据须随图保存，实际动作和终局结果独立核验；平均成功改善仍有任务和指标反退，不能让更密的信用自签更正确或免费探索。<!-- source-family:SF-2026-ARXIV-2603-18859 -->

图也可以不以本批成功节点为锚，而跨训练迭代累积已观察到的连接，用node/edge中心性提名探索奖励，并随进入或离开中心区域调整后续折扣。此时图不只决定哪些动作彼此比较，还参与定义训练return与规划horizon；相同环境结果在不同图快照下可能得到不同反馈。应把任务/history、节点合并规则、图与中心性快照、reward/discount版本和局部组成员一起保存，原终局任务结果仍独立验收，不把常经过的桥或语义近的observation当作真实进展与充分state。

[累计拓扑训练的受限研究](https://arxiv.org/html/2510.26270v1#S3)提供这一替代接口，但正中心性奖励可能鼓励在中心区域停留，随图变化的discount也不是保原目标的potential-shaping；将折扣裁到小于1不能单独保证policy优化收敛。累计图的相似合并与局部精确observation分组须分别核资格，历史/任务不等价、单成员组或更新频率未闭时，不照搬完整配方。编码/rollout、图驻留和centrality重算、critic与actor训练、全部选参与真实outcome/旧能力回归均付费，部分子任务反退与更高每步费用不能被平均成功率掩盖。拓扑、目标或净预算不合时，保原终局组、可信state/critic或有成功锚点的受限图路径，不让更密反馈批准无偏信用和通用探索收益。<!-- source-family:SF-2025-ARXIV-2510-26270 -->

上游选择证据、下游根据所选证据回答时，还可以把 group identity 固定到最终选择集合，而不是让一次回答的成败同时代表选择和执行质量。一个受限分支先采样 G 条选择轨迹，再对每条轨迹的最终集合独立重采 N 个回答：把回答正确率均值作为该选择轨迹的 reliability credit，广播到整条 controller 轨迹；reasoner 则只消费终轮回答的组内 credit，并按回答方差选取一个集合组更新。这样把“选到可回答的集合”与“在该集合上回答”拆成不同条件人口；均值仍依赖 evaluator，不是集合充分性或选择因果贡献的真值，按方差选组也改变实际训练分布。<!-- source-family:SF-2026-ARXIV-2602-18645 -->

[必要方法与反侧](https://arxiv.org/html/2602.18645v1)在同一 Qwen3-4B 的两个 prompt 角色中使用 G=N=6，低方差组的 advantage 置零，但所有组方差均为零时的选组分布退路未明确。额外 G×N 回答、编码和迭代调用都付费；去掉 reliability 的对照也改变嵌套采样与信号，不能把收益全归给 credit 分责。六个单变量时序任务中存在更强基线，低覆盖率分组的高准确率还混合任务难度，不证明少选证据必然更好。集合或 evaluator 不可比、组退化或净预算不合算时，应保留同条件普通 group、统一 outcome credit 或明确的重新采样退路，而不是把这个分支称为无偏标准 GRPO。

逐轮 credit 也可在单条 session 内比较，而不是跨 completion 构造标准 GRPO group：终局用户模拟器 satisfaction、每轮 GenPRM 原则分与 costly-action penalty 合成后，以本条轨迹所有 turn rewards 的均值/方差归一；下一批再按平均 cost 偏差更新有界软 multiplier。[InteractCS-RL v1](https://arxiv.org/html/2602.22697v1)的 PID 是成熟控制复用，局部增量在 session/turn 信号与 multiplier 联动，既不识别 token 因果，也不认证硬预算；7B 测量仍越过标称 voucher 目标。同源模拟器/judge不能验真实客服，persona、roleplay、process scoring与校准均付费，部分迁移任务退步；反馈、支持人口或质量失配时，保留固定权重、可靠outcome/真实成本核验，硬预算继续由外层权限与执行边界承担。<!-- source-family:SF-2026-ARXIV-2602-22697 -->

在迭代优化中，还应先问用户究竟采用累计收益、最后一轮结果，还是预算内最好的一轮。这里采用的是底层对象固定、各轮候选可由同口径质量函数即时评价的受限 best-of-turn 分支，不限制一般任务怎样定义最好一轮的效用。一条分支先采一条 backbone trajectory 得到各轮 history，再从每个已采 history 独立采 G 个候选，以该 history 内的即时 reward 做 mean/std 标准化；它把动作比较人口缩到同一起点，不等于把所有同轮号的历史合成一组，也不等于为每个候选采完整后续轨迹。<!-- source-family:SF-2026-ARXIV-2601-16480 -->

这一区别需要同时保留目标与估计器：即时动作 credit 不是 E[max turn reward] 的无偏梯度证明，较差的当前动作仍可能通向更好的未来，不能用局部更新消除探索责任。[受限 TL-GRPO 原证](https://arxiv.org/html/2601.16480v1)只验证这种固定对象/同质量函数分支；名义 G×T 动作或 simulation 次数相同，不表示 token、验证时延与训练预算相同，昂贵反馈仍付费。奖励不可即时比较、状态随动作改变、组退化或未来探索重要时，应回到明确的 trajectory return、critic 或可靠 process signal，不把 best-turn 目标自动移植一般 Agent。

#### Turn Index 只是受限 Comparison Key

把不同轮次的 rollout 全部 pooled normalization，在 context distribution 随深度变化时会混合不可比状态；按
`(prompt, turn-index)` 分组，并配合 sqrt-depth rescaling 与 turn-level clipping，可以把 process credit 对齐到更细的 turn unit。
但 turn index 只描述控制流位置，不证明两个 trajectory 处于相同环境或 belief state。Group builder 拥有 membership 与
context identity，optimizer 只能消费冻结 group；group size 小于等于一或缺少 ground-truth answer 时，应退回 outcome reward、
critic 或其他可验证 signal。<!-- semantic-body-binding:SF-2026-ARXIV-2605-06200 -->

这条分支用更可比的局部 normalization 换取 group fragmentation、depth-dependent bias 与额外 attribution 计算。现有证据只覆盖
七个 QA benchmarks、三种 Qwen backbone、本地 Wikipedia retrieval 和 8×H20/VeRL；Integrated Gradients forward 成本以及
production asynchronous trajectory 均未验证。context similarity 随深度下降时，不能靠同一 turn number 继续宣称 state equivalence。

当逐轮 return 已可计算、却不想另训练 parametric critic 时，另一条受限路线不构造同轮 reward group，而用其他 trajectories 的 return 做时间核回归：对当前轨迹第 t 步，把其他轨迹在各 t′ 的 return 按 Gaussian 时间距离加权归一化，得到 baseline，再从本步 return 中减去它。排除的是当前整条轨迹，而不只当前样本，以减少自己的结果泄入基线；它仍是以控制流时间作特征的估计，不认证不同 observation、history 或 policy 的同分布，也不因排除自身就获得任意离策略条件下的无偏证明。trajectory store 因而还须绑定任务人口、history、behavior-policy revision 与采集轮次；核带宽只规定哪些时间邻域贡献估计，不能代替这些身份。<!-- source-family:SF-2026-ARXIV-2602-12351 -->

这以显式 return buffer、核计算和支持集选择换取免训练 value network；保留更多旧轨迹可以降方差，却会引入陈旧 policy/history 的错配。[受测导航分支](https://arxiv.org/html/2602.12351v1)在 rollout buffer 为16时保留最近256条估计 baseline，并明确承认这一取舍。同 dense reward 的有限带宽与无限带宽比较中，长轨迹改善而中等长度成功率反而下降；它不是所有 horizon 都更优的证据，和 sparse outcome baseline 的比较也同时改变了 reward。缺少可比支持、核邻域有效样本过少或 staleness 超出校准时，应刷新轨迹、缩小复用支持或回退普通同条件 group/critic，而不是把更大的 buffer 当作免费信用精度；异步派发 episode 与同步 DDP 更新也属于不同执行合同。

层级还可以来自 policy 显式生成的 strategy state，而不只来自已有 history。反应式 Agent 直接从当前 observation 产生
action，在 horizon 短或环境变化快时最简单；长程任务的高层意图若始终隐含在 token 中，strategy quality 与 action
execution 会共享一个无法拆分的 credit。一个条件分支先从初始 observation 生成带身份的 strategy，再为每个 strategy
采样多个 action trajectories，分别构造 strategy group 与 action group，使高层探索和低层执行在同一 frozen group graph
中接受相对更新。

Strategy generator 只提出计划，trajectory store 绑定 `strategy_id + initial state + behavior policy`，group builder 冻结
`N strategies × M rollouts` membership，optimizer 才能消费两层 credit。收益是暴露高层 credit boundary；代价是 rollout
预算相乘，而且初始时刻冻结的 strategy 会在环境变化后变陈旧。非平稳或部分可观测环境应允许 receding-horizon revise，
或回退 reactive GRPO/critic；不能让旧 strategy 覆盖新的 authoritative observation。现有证据只覆盖 ALFWorld、WebShop
与 SciWorld，不建立生产 Agent 的通用优越性。

<!-- source-family:SF-2026-ARXIV-2605-06642 -->

<!-- SF-2026-ARXIV-2602-22817 -->

跨 update 使用历史经验时，还要区分“历史参与 credit 的参照”与“历史样本直接参与 policy loss”。前者可以为同一任务目标和初始环境保留 transition graph，让旧路径帮助评价当前动作离成功状态的距离；也可把旧组的 outcome 作为 detached reference，与当前重新采样组共同计算相对分数。真正进入 clipped loss 的仍只有 current-policy rollouts，而不是把旧轨迹 token 伪装成新样本。这改变了 credit estimator 和任务重访分布，不等同于保持原 GRPO objective 完全不变。

这种参照要求任务、状态与转移条件仍兼容，重访也应替换既定 rollout 配额而不是隐形增加预算。图越积越大、旧路径失效或相同 observation 隐藏不同状态时，历史参照会引入成本与偏差；应保留仅当前组的基线，并同时核验 group size、环境步数和最终 outcome。TIGPO 在两个交互式环境中的实验支持该受限分支，但对照的每组采样数不同，不能将收益全部归给图持久化，也不能将测量中未显著增加开销写成历史管理免费。[跨更新参照与当前策略采样的区分](https://arxiv.org/html/2609.03383v1)

交互工具轨迹的另一种credit粒度是两次环境交互之间的chunk：按chunk到终局的距离折扣，再把同一份权重送到该chunk的tokens。这与按token距离折扣不同，也不证明chunk内每个token具有同等因果贡献。若优化器使用chunk内token概率比的几何均值及current/old或backend mismatch mask，几何均值不是完整chunk的联合概率比，过滤还改变实际学习人口，不能据此授无偏off-policy或尺度均衡。为探索成功后续，可以重放teacher prefix，再从不同anchor采suffix；正确prefix是训练条件，不是部署可得的事实，reset/replay、额外teacher和rollout均付费。跨backend或环境无法可靠重放时，应保留一致生成/训练后端、从真实初始状态采样与原credit基线，并分别验收chunk权重、过滤人口和最终outcome，不将组合配方的收益归给单一credit机制。<!-- source-family:SF-2026-ARXIV-2512-24873 -->

### Immediate Reward、Delayed Correction 与 Staleness 是同一 Lifecycle

交互轨迹的 credit 还必须对齐真实执行顺序。若环境在后续 turn 才暴露早期 action 的后果，训练 artifact 应把 reverse-turn correction 指回原 action，同时绑定产生该 action 的 policy version；不能把迟到信号平均分给当前模型的所有 token。它提高因果对齐，却依赖可追踪 action identity，并会放大长延迟与 stale-policy variance；身份可追但信号噪声较大时可以降权；无法建立 lineage 时应隔离这条记录或重新 rollout，降权并不能找到原动作。<!-- semantic-body-binding:SF-2026-ARXIV-2608-18682 -->

长 Agent trajectory 可在 stage 完成时得到 immediate reward，再由最终 outcome 产生 delayed correction；两者
必须绑定同一 behavior-policy/token identity。若 correction 到达时 policy 已更新，trainer 要么丢弃、降权，要么
使用可验证的 off-policy correction，不能把旧 credit 当成当前样本。

GrandCode 提供这一多阶段 reward lifecycle 的受限案例，但独立 normalization、缺少关键 ablation 与未公开训练
代码使 headline 不能归因于某一组件。短任务、可靠 terminal verifier 或延迟很低时，单一 terminal reward 仍更简单。

若每一阶段都同时拥有即时信号和未来 outcome，可以分别对 centered immediate deviation 与 future-return
deviation 做组内标准化，再在同一 behavior-policy identity 下组合。这样不会让一个尺度更大的终局 reward
吞没局部防御、格式或工具阶段信号；代价是两套 normalization population、权重和方差都会进入 objective identity。
它仍是 outcome-conditioned proxy，不是该 turn 对结果的 causal contribution。尤其在攻击/防御训练中，局部
“看起来安全”不能越过最终 verifier；短轨迹或可靠 terminal reward 下也没有必要增加这条分支。

多个 reward criterion 的尺度还可以先各自在同一 prompt 的 rollout population 内归一，再按显式权重合并；合并后的 advantage 另作 batch-level center/scale。这两个操作拥有不同对象：前者决定各criterion如何参与相对目标，后者决定本批组合信号的更新尺度，不能把原reward先相加再组内归一当作等价实现。分别归一会改变奖励的相对优先级，不保证冲突目标被同时保留；常量/零方差criterion的处理约定、容易满足的格式reward与质量reward的权重、group及batch人口都属于objective identity。[GDPO 的受限方法与消融](https://arxiv.org/html/2601.05242v1)说明末批尺度处理本身也会影响训练，因此应分别验收各criterion、组合utility和数值/训练预算，而非由advantage更均匀推定没有reward hacking。额外grader、统计与校准均有成本；人口或utility不稳定时，保留原始reward组合、单一可信verifier或停止该更新分支，不以归一化替代目标选择。<!-- source-family:SF-2026-ARXIV-2601-05242 -->

比较人口也可以在reward生成时横跨问题，而不只在同题组中归一不同criterion：每题先采`G`条回答，将`N`题中相同采样索引的回答组成一个slice，按该slice里预测值与已标注目标的相对次序构造逐项ranking反馈，再与pointwise或有真实配对身份的反馈结合，最后才回到每题自己的`G`条reward计算相对优势。[这一受限跨题分支](https://arxiv.org/html/2510.04080v1#S2)中，`N`是比较题目人口，`G`是同题回答人口，索引相同不是能力等级或独立真值。单条回答改变rank时也会改变别题的反馈，逐项分数再按本题中心化，不自动等于总体相关系数或联合list reward的无偏policy gradient；相同文本在不同condition下的pair也必须保原身份，不能用shuffle后的相邻行替代。应先取得完整`N×G`回答及slice分数/各题优势，再进行小batch梯度累积；若在每个microbatch或设备内先重新排序和归一，已换了目标，而不只是节省显存。标签同分、零方差、`N=1`、越界与解析失败须有明确支持/回退，rank改善仍需独立语义和任务验收。全部生成/缓冲、跨题排序通信、阶段训练与`N`/权重搜索均计费，累积梯度不免完整候选费用；pair、人口或净质量失配时，保pointwise/SFT、普通同题outcome组和独立持出排序，不由更细credit或一个局部最优batch批准通用语义真值、全局无偏或免费扩展。

<!-- source-family:SF-2025-ARXIV-2510-04080 -->

当组合系数承担 Lagrange multiplier 的职责时，标准化还会改变约束控制的单位：先将 reward 与 weighted costs 相加再组内标准化，有效 cost 系数会随各分量方差及组合 covariance 改变；先分别标准化再组合，则是在新的单位上定义相对目标，不能自动继承原始 cost 的 dual update 或 violation guarantee。应同时保留各项原始 violation、阈值、乘子更新与标准化后 advantage，constraint controller 不等于 execution veto。[CGRPO exact-v1](https://arxiv.org/html/2602.05863v1)的有限 NAVSIM/Qwen2.5-VL 对照支持这一接口差额，但困难场景仍未达若干目标，进展与安全也有取舍；额外仿真、统计和调参需计价。单位不明、零方差处理缺失或 violation 退步时，回退原 reward/cost 定义、可靠约束控制与独立安全 gate，不把分别归一当作满足真实约束的证明。<!-- source-family:SF-2026-ARXIV-2602-05863 -->

这里还要区别“分别标准化两种不同来源的信号”与“逐 turn 标准化后再求轨迹总和”。后者会让每个 turn 的比较群体和尺度先改变，再相加；若把原始 discounted return 先相加再做组内标准化，得到的符号与前者未必相同。因此，reward shaping 的设计不仅要决定奖励什么，还要决定 normalization 在哪一级发生。一个有条件的分支是：先累计折扣后的原始局部 reward 与 outcome，再对整个 return 做组内标准化，并以单独标准化的 outcome advantage 作辅助校准。它把轨迹级比较和终局信号明确分开，却新增折扣、组合权重及各自 population 的目标身份；不能由一次诊断中的符号一致，就保证所有任务的 credit 正确。

校准仍要同时检查局部信号能否区分终局 outcome，以及它是否只奖励容易出现的表面行为。局部 tier 与成功的相关性不是因果贡献，字符串或对象比较器的宽松等价也可能误给工具 reward。`2604.02869v1` 对5952条rollout的受限诊断支持上述归一化顺序差异；其多配置训练同时改变learning rate、KL、步数或prompt，不能把headline收益单独归给reward重排。短轨迹、单一可靠terminal verifier时，原有终局GRPO仍更简单；这里也不否定前一段对不同来源分别标准化的设计分支。<!-- source-family:SF-2026-ARXIV-2604-02869 -->

Multi-Agent trajectory 还暴露另一类 credit 问题：不同 role 的 action 发生在不同 conditional state。同一终局 reward
可作为共同团队目标的回报，但复制给所有 agent 不等于识别了各自的局部贡献，也未必能构造“同 prompt 同 state”的 group。可以由独立 coach 按
role、input、action 与 tool feedback 给出 process reward，再使用跨 trajectory normalization 更新各自 policy。
它获得更密集的局部信号，却新增 coach latency、role bias、state comparability 和 reward collusion；stateless
coach 可能系统性偏爱某类局部动作而损害终局任务。Outcome verifier 仍应拥有最终 gate，process reward 只在
有独立 calibration、至少多次 seeds/checkpoints 且成本可接受时作为辅助信号。

多轮 Agent RL 还会让同一 trajectory 同时包含可验证与不可验证步骤。把 terminal reward 均匀复制给每个 token
容易奖励偶然动作；只保留明确可验证步骤又可能删除完成任务所需的探索。更稳健的 update contract 应把
partial-verifiability、step boundary、shared prefix 和 future consequence 一起版本化：同一 prompt 下，只有共享
相同 prefix/state 的候选才适合局部相对比较；截断后仍要保留后续 outcome 对当前 step 的 delayed credit。
GUI-Libra 与 SLATE 为这一边界提供了实验性证据，但不证明其 trust region、sampling ratio 或局部 scorer 可跨 GUI/
retrieval workload 外推。

Continual GUI adaptation 把 reward contract 再推进一步：新 domain、resolution 或界面版本顺序到达时，只优化当前 task reward 会遗忘旧状态；直接 replay 全量历史虽然清晰，却增加数据保留与训练成本。用 spatial / scale exploration reward 鼓励当前 policy 覆盖新的 action region，可以缓解受控 distribution shift，但 diversity 本身不是 correctness，可能奖励无意义点击。工程上必须把 current-task correctness、backward retention、exploration reward、domain order 与 checkpoint 共同版本化，并以旧域 replay/canary 检查遗忘。

#### Mastered Set 需要 Acquisition–Retention Turnover Ledger

只记录 checkpoint 的总正确率，在任务分布稳定、训练只关心净增益时最简单；continual RLVR 中，相同总分却可能由大量新解出题目抵消大量已掌握题目遗忘。训练控制面因此要把 item identity、所属训练/评测支集与 checkpoint 绑定，分别记录 `incorrect -> correct` 的 acquisition 和 `correct -> incorrect` 的 forgetting，用这两个方向分别把关。固定题集、每题等权时，新增减遗忘就是答对数之差，不能提供独立信息；两者之和才数出有多少题换了状态。各进出 10 题和一题没动，净增都是零。独立 held-out ledger 只用于评价，不得把其中的失败题直接送回训练队列。

当遗忘存在可修复窗口时，一条受限分支把训练流中本轮已全对的题按概率加入 FIFO review queue，定期用 current policy 重新 rollout：仍全对的 review 题移出，已退化的题回到队尾等待后续修复。它在训练题仍被判掌握时就安排 review，而非先等遗忘发生，也不重放旧回答；掌握与退化读的是当前有限组结果，不是已确认的真实成功概率。这样以有界重访争取在低成本窗口内保持能力，却新增 item-level 历史、复测延迟、队列偏置和对 stochastic decoding 的敏感性；队列只能替换既定 rollout 配额，不能隐形增加预算或让旧题长期挤占新分布。item identity 不稳定、复测无法区分随机波动或任务本身已变化时，应回退固定 replay/canary 与 aggregate retention slice。

`arXiv:2606.03087v1` 在两个 backbone 和 20 个文本、图像、视频数学 benchmark 上支持 acquisition/retention 分账与有限 review queue；它没有证明 repair window 跨任务固定，也没有把“零额外 rollout”证明为零训练成本。

<!-- semantic-body-binding:SF-CORRECT-SET-TURNOVER-RLVR -->

保持已会题也可以在训练前形成独立支集，而不在训练中逐步形成 review queue：先从base对每题多次作答并验证，把近全对题分开，为它们保存一个正确回答及原log-probability，其余题继续在线组采样和outcome更新；静态支集另加偏向参考覆盖的保留项，再与探索loss混合。[DPH-RL的受限分支](https://arxiv.org/html/2509.07430v1)改变的是哪些题继续生成、哪些回答参与保留约束，不使一次近全对成为永久掌握证明。只缓存被判正确的回答也不等于完整reference分布，生成函数与另一种散度实现若读取不同题人口，不能仅凭近似分数或配比称为同一目标的无偏估计；原单调界/实现桥未闭时，不照录完整配方或无遗忘保证。样本资格、原概率/decoder、保留权重与实际optimizer曝光须共同保存，Pass@k覆盖、逐题acquisition/forgetting和独立旧域质量分开验收；部分局部平均改善仍伴随任务退步。预采样与判分、缓存、在线失败/过滤、保留项前后向、搜索选模和全部回归均计费，省去online reference不等全链免费。资格陈旧、支集不足或旧能力/净预算不合时，保留固定replay/canary、普通outcome RL与经验证的reference约束，不由少采样或较高覆盖签发永久能力保持。

<!-- source-family:SF-2025-ARXIV-2509-07430 -->

题目分流也可以随当前policy重新判断，而不只在训练前用base的近全对率冻结保留支集：一种受限分支先对每题作greedy回答，只让这次失败的题继续参与RL，另以base到current的Forward-KL/监督保留项限制旧分布漂移。[有限SELF对照](https://arxiv.org/html/2510.02230v1#S6)把“哪些题进入RL更新”与“哪些旧行为受到保留约束”分成两个consumer；greedy失败只是当前解码协议的题门，不等低真实成功概率、模型能力之外或保证下一组有正确样本。原选题门、随机/greedy记号与保留人口的打印定义未闭处不补完整执行配方，不能将文字分流描述冒充已核代码。

诊断这项保留时，还须区分固定base正确轨迹的logprob、同题全部正确路径的概率质量与有限预算Pass@k：旧路径概率下降可以由质量转移到另一正确路径造成，不能直接宣判能力支持消失；小步共享梯度的局部影响式也不证明所有更新必然winner-take-all。原有限实验的大k收益伴随若干Pass@1退步，且有大k仍低于base；选题与Forward-KL同时改变，不拆成单一gate因果或通用无遗忘保证。greedy检验、弃样、实际rollout、base回放与保留前后向、探针及全部质量回归都付费，少更新样本不等全链免费。题门不稳、旧路径与真实outcome读出失配或净预算不合时，保留固定replay/canary、普通outcome组采样和经验证的reference约束，分别验逐题得失与可执行选择下的成功率，不由更高entropy或旧路径似然签发新能力、严格支持保持或净省费。

<!-- source-family:SF-2025-ARXIV-2510-02230 -->

探索也不能只追求 action entropy。若 verifier 能识别多个正确 outcome modes，可以在正确轨迹集合内鼓励
mode-level diversity，再对高置信错误施加更强 correction；这分别解决 correct-mode collapse 与 overconfident
negative update。二者都依赖当前/reference policy 的概率校准、长度归一化与 binary verifier，不能合并成
“多样性越高越好”。DSDR 与 ACE 是这两个相邻 actuator 的受限案例。

当 GUI 轨迹的 demonstration match 被用作 verifier，未匹配既可能是真错，也可能是另一条有效路径，直接赋强负 advantage 会误罚探索。一个受限修正先用同组经验匹配率 `p_g` 构造 `lambda_g=min(lambda_0+kappa*p_g,1)`，仅将负 advantage 乘以它：组内低匹配时弱化负更新，正更新不变。这和下述 reference-confidence 放大负梯度控制的是不同噪声来源。匹配率不是真值，整组 reward 为零也不会凭缩放产生有效 advantage；demo/verifier 校准、额外采样与 KL 仍需付费。有限对照中两项在线环境改善，但离线 action accuracy 的部分指标下降，不能声称统一提升；可信负例与固定环境可回到普通组更新。<!-- source-family:SF-2026-ARXIV-2602-22190 -->

在已经判断为负的同组轨迹中，还可将 advantage 乘以 `1 + alpha * softplus(c)`，其中 `c` 是当前 policy 相对 frozen reference 的逐 token log-probability ratio 均值；正确轨迹保持原 advantage。这样额外抑制相对 reference 更受偏好的错误，但 `c=0` 仍增加 `alpha*ln(2)`，不是只惩罚正置信度；reference 概率也不认证真值。计算权重时 stop-gradient，理想 on-policy、无限样本下仍有分解残差，不应把该更新称为与 KL 正则精确等价或普遍降低方差。[ACE 的有限数学对照](https://arxiv.org/html/2602.21420v1)支持局部收益，部分模型/小样本任务的低 `k` 也退步；binary verifier、长度归一化、advantage 噪声和 reference 校准继续付费，所谓无新增计算只在原流程已取得相应 logprobs 时成立。噪声负例被放大或 reference 失准时，回到普通组更新和已验证的 correction 权重。<!-- source-family:SF-2026-ARXIV-2602-21420 -->

同题组内还可用reward与当前轨迹likelihood的相对错序提出重权，而不只放大负例相对reference的置信度。先保留原组reward构造的advantage，找出较高reward者反而具有较低长度归一sequence log-probability的pair，将大于一的pair系数分别汇总到涉及的两端轨迹，再乘原advantage进入ratio/clip更新。[受限pair-conditioned接口](https://arxiv.org/html/2509.06278v1)不是DPO的pair-loss，也不把likelihood当reward：高reward一端仍可能低于组均值而有负advantage，故不能解释为每个winner都被推高；正乘子保原符号，却不保组内零均值、原梯度估计或概率校准。复合reward包含格式、答案及工具项，错序也不自动等于正确性错序；tie、无pair/零方差、概率快照与梯度角色未闭时，不补完整recipe。去KL、reduction和clip共同变化的有限对照不隔离重权的单机制因果，更多工具turn亦可能退步。Teacher与轨迹筛选、全部rollout/工具执行、pair统计、概率读取和独立回归均付费；标签、概率口径或总预算失配时，关闭该重权支，保留普通outcome GRPO、可信答案/执行验证与固定工具预算，不以排序更一致批准过程忠实或训练稳定。

<!-- source-family:SF-2025-ARXIV-2509-06278 -->

即使已经只在正确 outcome 内测多样性，也要区分“很少进入一种解法”与“进入后无法完成”。前者改变的是早期分支概率，后者是条件执行能力；单看自由采样的 pass@k 或正确轨迹数量会把两者混在一起。在可枚举、可验证的环境中，可以固定任务与预算，对照自由采样和外置的最小可行入口，再观察后续完成率。有限预算内没有采到某分支，并不证明其概率严格为零；外置入口得到的完成率也不能直接替代 policy 自然选择入口后的条件分布。

这把探索调节从“整体提高 entropy”收窄到具体失效位置。若主要压力是入口收窄，增加相同 policy 的重复 rollout 可能收益递减；受限的入口配额、多解监督或 checkpoint 混合可以作为实验分支，但分别需要可行族定义、数据覆盖和额外模型/校准成本。长轨迹仍可能在进入后执行失败，跨模型的首计算 proxy 也不等于完整解空间；因此不能把一个受控实验写成 RLVR 必然收窄、SFT 必然更优或参数插值无损。单次正确率是唯一目标、可行分支不可验证或干预成本过高时，普通组采样与现有 regularization 仍是清楚的基线。

多模态 tool RL 还应把 interaction budget 写入 reward。Python、crop、zoom 或 perception tool 可能增加必要证据，
也可能被 policy 当成容易获得的 shaping reward；group selection 若偏向恰好会调用工具的样本，又会改变训练分布。
因此必须分别观察 task correctness、tool necessity、call cost、sandbox risk 与 no-tool baseline。PyVision-RL 只证明
作者环境中 reward、group selection 和 media materialization 的联合改变有效，不能把更多 tool calls 视为能力。

另一个分支让两个 policy 在自博弈中共同生成 task 与 solution，或让当前 policy 在临时 memory scaffold 中跨 rollout
探索，再把经 verifier 接受的经验内化到参数。这提高 curriculum coverage，却新增 role collusion、self-confirmation、
off-policy drift 和“临时状态何时清空”的问题。Tool-R0、EMPO² 与 CUDA Agent 的 executable-kernel 环境支持
`curriculum/proposal owner != solver/update owner != verifier` 的分责；固定外部题库和单 policy rollout 在复算、
隔离或高风险任务中继续合理。

出题与解题还可以由同一组参数通过不同提示承担，而不保持两个独立交替更新的policy：每轮先出一组问题，再对每题多次作答，以题内平均reward给solver中心化，以跨题均值相对该题均值给challenger提出难度反馈，最后合并两种角色loss更新共享参数。[LSP的受限分支](https://arxiv.org/html/2509.07414v1)还把reference模型提出的交互质量分同向加入两方reward，使过程不再只是零和地追逐低解题分；这能约束课程提案，却不能由同源有用性评分认证问题可答、事实正确或两角色真正独立。原纯对抗过程出现无意义题目和reward hacking，加入质量代理后的有限模型/偏好评价仍有任务退步，不支持无限自提升；无新增外部训练prompt也不抹去预训练、奖励模型与人工task/template的支持。题内与跨题基线、两角色权重、reference及生成/评分版本应分别保存，未闭的正则/实现细节不补成通用优化配方。所有问题/答案生成、reward与质量reference前向、共享参数更新、选择和独立留出验收均计费；代理失准、课程收窄或原能力回归时，保留冻结题库、独立验题与单policy rollout，不让更高内循环reward批准新知识或持续改进。
<!-- source-family:SF-2025-ARXIV-2509-07414 -->

共享参数的课程还可以从原始语料中取一段作为可核答案，而不让两角色共同发明真值：proposer能读原文并提出mask，solver只能读遮蔽后的输入，按是否还原原span取得反馈。[受限自监督分支](https://arxiv.org/html/2512.03442v1#S3)把无新增人工答案与无verifier区分开，raw span及其匹配规则仍承担验题责任；零成功率时另作难度override，则是在维护当前可学习窗口，不是证明最难题最有益。遮蔽泄漏、词面可匹配却语义多解、课程收窄与共享参数共适应仍须独立验收；打印的归一advantage关系不直接成为一般minmax等价或完整优化保证。原Wikipedia/特定Qwen配置及后续外部RLVR评价只支持局部自监督增量，不能抹去预训知识、外部verifier或全部优化费用。全部span/mask提案、多次预测、验题与共享更新及留出任务回归均计费；可解性、迁移或净预算失配时，保普通mask/NTP目标、固定题库和可信独立答案，不由内循环更高reward批准新知识或无限自提升。<!-- source-family:SF-2025-ARXIV-2512-03442 -->

课程反馈也可以由两份同基座初始化、交替更新的policy承担，而不把两角色loss始终写回同一参数。一条[受限视觉自举分支](https://arxiv.org/html/2511.15661v1#S2)先让Questioner按图出一组题，Reasoner对每题多答，以多数答案的频率c构造偏好中等一致度的reward，再扣同图题组的BLEU重复簇比例，格式门与ReLU处理后才作组内GRPO。Questioner更新后另生成候选，按当时Reasoner的多数银标与0.25–0.75频率区间筛成固定数据，下一阶段Reasoner才按新回答是否匹配该银标领取二元reward。题组、答组、标签producer checkpoint、筛选与更新时点须分别保留；它不是不断重算的真实正确率，也不是两个独立真值源。

这条接口把课程proposal、冻结银标与参数更新分开，却仍可强化共错。c接近0.5不是多答案空间的普遍最大不确定性或可答性，BLEU只量词面相近，非负rawreward也不使标准化advantage非负或保证不塌缩。原v1缺独立数据faithfulness验证，部分模型/任务随轮次退步，printed Avg与所列七项的普通均值不合，不能据该总列授总体单调改善；与人工数据的一epoch对照亦非同预算组件消融。图像/预训支持、全部出题和多答、投票/等价判分、聚类/过滤丢弃、两policy驻留/全部训练、judge及独立质量回归都付费。共识、课程或实际留出质量失配时，保冻结题库、可信外部答案/验题和原Reasoner，不由更高自评reward或较低频率区间批准新知识、可靠verifier或持续自提升。
<!-- source-family:SF-2025-ARXIV-2511-15661 -->

共享参数还可以覆盖打分者本身，而不只覆盖出题与解题：从可信image–caption正例出发，让mutator提出对象、属性、数量或关系的单span替换，由确定性editor执行，再让verifier诊断、repairer据反馈生成最小修正，最后由同一verifier重判。一个[受限视觉验证自博弈分支](https://arxiv.org/html/2611.05158v1)把三种行为都放在同一backbone下，以扰动/修复轨迹的reward更新共享参数，因此测试时的verifier也会改变；角色prompt分开不产生独立judge，字串可解析与单span合法也不证明真的造成视觉错误。

内循环须同时约束扰动范围与修复成本，但accepted或decision flip仍只是可错评分，不能自签视觉修复正确。应另验真实mismatch、诊断、faithful minimal repair和最终判断，保完整轨迹全对率与独立留出任务，而不只看内部pass提高。有限同backbone对照支持闭环/反馈的价值，仍有正例噪声、宽任务退步和更难multi-edit的反退；target优化预算相同也没有抹去四次角色调用，该参考流程的总GPUh反高于静态负例或外部distill。正例审核、全部扰动/两次判断/修复、共享更新及独立评价均计费；judge失准、课程饱和或全费不合时，保固定经核负例、可靠外部judge与较窄训练域，不由同源一致批准无限自提升或自动过滤可靠。<!-- source-family:SF-2026-ARXIV-2611-05158 -->

课程还可以在固定生成规则和可核答案下先控制任务结构，而不让出题者与solver共同漂移。对合成逻辑任务，证明深度、可用运算符和采样深度分布是不同轴：相同目标深度不保证相同prompt长度、分支或训练成本；更丰富逻辑与由浅入深的课程，在[ScaleLogic的有限对照](https://arxiv.org/html/2605.06638v1)中改变达到验证阈值的效率及下游迁移，但不能把已测log-log拟合当普遍多项式律。主指标为首次达到90%验证Pass@1的更新步数，全部rollout token、FLOPs估计与GPU-h的指数不同；主曲线单seed的拟合误差也不是多训练seed置信区间。固定深度/约定步数对照仍混有结构和token预算，Avg@8不等Pass@8，增加输出上限后的OOD仍有视野边界。题目构造/审计、课程门槛、频繁验证、所有生成与更新均计费；规则、标签或迁移支持不足时，保留固定题库、普通深度混合与直接任务验收，不从合成训练成功授予无界推理或通用课程常数。<!-- source-family:SF-2026-ARXIV-2605-06638 -->

具体的工具调用自博弈仍需要外部 task specification 限定 domain、context、工具菜单及调用数；这些支持集约束不等于“没有人工答案就没有外部先验”。Generator 的格式、schema 和参数词边界检查只能确认生成题目与 gold calls 的局部一致性，不证明语义正确或真实执行安全。一个受限课程控制用多次 Solver rollout 的成功比例提出中等难度区间，再另付 judge 调用检验语义代理：[Tool-R0 的角色分离、冻结出题方与难度门消融](https://arxiv.org/html/2602.21320v1)支持该接口差别，而非无限自提升。重复采样与 judge 都进入预算，AST 工具匹配不替代执行结果；同源自确认、难度落到两端或小模型课程饱和时，仍回退外部验题、固定题库与单 policy rollout。<!-- source-family:SF-2026-ARXIV-2602-21320 -->

视频自训练还可以把语义一致与当前可解率分开反馈：proposer 生成 query–moment pairs，用冻结图文 encoder 比较一个 moment 内的相似度波动与跨 moment 的相对匹配，再由 solver 对自产时间的 tIoU 调整可训练资格；两角色交替冻结，proposer 与 solver 的奖励归一也分别声明。[EvoGround 的有限分支](https://arxiv.org/html/2605.13803v1)使课程同时受到外部预训练表示和当前 solver 约束，但低波动可以一直不匹配，相对匹配又不认证绝对语义，伪 timestamp 不是独立 ground truth。提高资格阈值会筛掉当前不可解的人口，不能把内循环分数当全覆盖或真实难度；同一 raw corpus 也未配平监督、rollout 与训练预算。更多数据和部分定位/描述指标仍有反退，test-set bootstrap 不替多训练 seed。视频/encoder 制备、双角色生成、SigLIP、反馈、更新及全部评价均计费，超长视频尤其昂贵；代理失准、课程收窄或全费不合算时，保留固定题库、独立人工标注/验题与原 solver，不由无需新增人工时间标签推成无外部先验或无限自提升。<!-- source-family:SF-2026-ARXIV-2605-13803 -->

没有外部答案标签时，出题难度还可以由两条回答路径的差异提出：Questioner 在生成图像问题时同时给出直接答案，冻结 Solver 对该问题多次推理，以多数答案及其票数比例构造反馈；直接答案与多数答案一致时偏向中等一致度，不一致时奖励较高一致度，再只让 Solver 学习票数比例落在有限区间的题目。这改变了课程提案和样本准入接口，却没有增加独立真值来源。两角色同源、多数答案一致地错或问题本身失真时，难度门仍可能放行；四选项与格式检查只保证可解析，不能把这种自举训练奖励称为可靠 verifier。<!-- source-family:SF-2026-ARXIV-2601-10094 -->

双路径让固定外部题库之外多了一条实验分支，也增加生成问题、重复 Solver rollout、伪标签筛选和两角色更新成本。[V-Zero 的受限对照](https://arxiv.org/html/2601.10094v1)支持双 track 和难度筛选在指定 Qwen2.5-VL 配置中的差别，但直接答案与推理答案并非同模型、同条件的纯 reasoning 对照；3B 模型第二轮还略有退步，不能归纳为无限自改进或唯一容量原因。训练从约9K来源图像选4K，Questioner 另用GPU托管反馈 Solver，作者每轮约9小时也不证明比人工标注监督更低总成本。自确认、题目失真或预算失控时，回到独立验题、冻结题库和普通 outcome GRPO，而不以投票比例替代正确性。

自博弈还会形成一个相互追逐的反馈环：出题方把 solver 的失败当收益时，可以选择过难、重复或不可满足的问题；solver 的采样若越来越集中，又会让一组答案几乎全对或全错，使组内相对奖励缺少有效差异。此时问题不只是“entropy 太低”，而是题目支持集、可解率和梯度信号同时改变。一个受限分支只在尚未解出的固定目标上提出有边界的辅助问题，并用 guide 对问题质量给出代理，把 solver 的 correctness、难度奖励和尝试/长度 shaping 分开记录。Guide 仍不拥有数学真值，最终接受依赖可执行 verifier；代理高分不能授权扩大难度或覆盖域。<!-- source-family:SF-2026-ARXIV-2604-20209 -->

这一分支增加目标条件、guide 调用与角色训练成本，也可能让 proposer 迎合 guide，或使 solver 与课程一起收窄。验收需在同预算下分别看生成问题的有效性、目标覆盖、可解率分布、组内奖励退化和外部留出任务，而不是只看自博弈 solve 曲线。作者在固定 Lean 目标上的局部消融支持这条控制压力，但移除目标条件或冻结出题方的配置还同时移除了 guide，不能把差值纯归一个部件；它没有证明任意 GRPO 都会塌缩或无限自博弈必然改进。代理失准、可解率落到两端或 verifier 支持不足时，回退冻结题库、普通组采样或单独验证的 curriculum，比继续加大自生成量更可审计。<!-- source-family:SF-2026-ARXIV-2604-20209 -->

### Rollout Tree 的分支预算应购买梯度信息，而不是购买表面不确定性

按 policy entropy 在每个高不确定节点扩展分支很直观，却可能反复采样对最终梯度几乎没有区分力的动作。更直接的 controller 估计候选分支在单位生成成本下能降低多少 policy-gradient uncertainty，再把有限 rollout budget 分给预期信息增益最高的节点。它改变的是采样 proposal，不拥有 reward 真值；inclusion probability、branch ancestry 与实际 token cost 必须保留，才能避免把自适应采样静默写进 objective。<!-- source-family:SF-2026-ARXIV-2609-20004 -->

收益是把 compute 集中到有比较价值的分支，代价是价值估计器本身可能偏置、冷门状态会被饿死，而且 tree bookkeeping 增加延迟。估计不稳、任务分支少或需要无偏覆盖时，均匀/分层采样仍是更可靠的 baseline。

### Rollout Allocation 的统计单元应是 Comparison Pair

把中心化奖励写成 `r_i−m = Σ_j(r_i−r_j)/G`，就能看到单条回答的更新里包含了哪些比较。假设原来有甲、乙、丙三条，现在等概率选两条完成评分。甲被选中的概率是 `2/3`，甲、乙同时出现的概率却只有 `1/3`，也不是两个边际概率的乘积。若要估计原来甲乙这一项的固定贡献 `c`，抽中该对时计 `3c`，没抽中时计 0，期望才回到 `c`；若某对永远采不到，权重再大也无法恢复它。

以比较对为统计单元并按已知的正纳入概率校正，可以在理想单步、无裁剪和无标准化条件下保持估计无偏；真实训练中的 clipping、多 epoch 与 advantage normalization 会破坏该证明。工程实现应把它标为近似并用重复实验检查偏差。
<!-- source-family: arxiv:2608.11368v1; semantic-body-binding: pair-level-rollout-allocation -->

### Fork Placement 要追踪 Belief Shift，而不是假设中点最有信息

前两节已把预算单元明确为分支信息与 comparison pair；接下来才讨论将这些比较放在哪个真实状态边界。位置 selector 决定去哪里采，不因此取得局部正确性或 credit 的最终权限。

<!-- semantic-body-binding:SF-2026-ARXIV-2609-11061:start -->
树式 rollout 若总在固定中点、固定 token 数或均匀边界处分叉，控制最简单，却会把比较预算花在 policy 尚未形成不同答案倾向，或答案已经基本锁定的位置。一个更有针对性的控制面先枚举可合法分叉的边界，再用探针比较边界前后 answer-belief distribution 的变化，只把 fork 放在 belief shift 足够大且兄弟分支仍可能分化的位置。

该 selector 只拥有 sampling topology：它决定从哪个 checkpoint 复制 policy state、生成多少 sibling 以及消耗多少 probe budget；leaf verifier 仍拥有终局正确性，global/local credit 仍由 reward owner 计算。候选边界、probe 模型与版本、belief label space、阈值、最大分支数、复制的 KV/RNG/tool state，以及 fork 后共享与独立的 history 都必须进入 run identity。训练前得到的静态 belief-shift vector 在 checkpoint 更新后可能失效，不能默认为在线、持续校准的控制器。

收益来自把有限比较放到更可能改变解法的决策点，但它会增加 probe forward、checkpoint materialization 和树调度成本；siblings 最终收敛到同一答案时，局部多样性也可能没有新增 credit。现有结果只有少量模型、数学与代码任务以及 best-per-arm checkpoint 对照，且某些代码设置并不优于固定中点，不构成普适 fork rule。probe 漂移、边界不可定义、分支差异不足或探针开销进入 critical path 时，应回退固定中点、均匀分叉或普通链式 group sampling，而不是让 selector 以“belief 改变”替代 verifier 的事实判断。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-11061:end -->

### 从一个终局标量到 Typed Credit：Reward 必须匹配决策边界

角色、分支和状态条件明确后，reward 还要声明自己评价的对象：整答成功、结构化 claim、证据约束，还是后续消费者的收益。更细的对象需要更细的证据与失效处理；下面先从可验证 claim 进入 rubric 的版本、准入与局部信用，再检查这些代理能否被轨迹身份完整承载。

#### Verifiable Process Supervision 要验证 Claim，不是奖励更长 Trace

只有 final-answer reward 时，模型可通过偶然或 shortcut 得到正确结果；直接奖励完整 reasoning text 又容易把格式和冗长当质量。Verifiable process supervision 把中间过程拆成结构化 claims，由可执行或可核查的 verifier 给出局部信号，再与最终准确率共同优化。<!-- semantic-body-binding:SF-2026-ARXIV-2605-12519 -->

Verifier coverage 不完整时，模型会迁移到未检查的步骤，claim decomposition 也可能丢失跨步依赖。现有任务结果不能证明开放推理忠实；无法形式验证时，应回退 outcome reward、独立 trace audit 和人工检查，不以过程长度代替正确性。

#### Evidence-derived Rubric 是版本化 Reward State

<!-- semantic-body-binding:SF-DEEP-RESEARCH-RUBRIC-RL:start -->
单个 judge 分数在任务定义稳定、答案短且标准明确时最简单；研究型 Agent 的目标却常由多条可核验约束共同组成，free-form judge 容易把遗漏证据、论证质量和表达偏好混在一个标量里。一个受约束分支先从外部证据生成原子 rubric，再用 rubric 对 policy output 评分；rubric 的来源、粒度、生成模型、bootstrap 轮次、版本与适用范围因此都属于 reward identity，不能只保存最终分数。

原子 rubric 增加 reward density 和失败定位，却把检索遗漏、错误约束、自举偏置与 evaluator 共偏差带入训练。Reward owner 只接纳带 provenance、独立抽检和冻结版本的 rubric；bootstrap 改写必须形成新 revision，并监控分数极化、约束收缩和跨轮多样性。证据不足、polarization 上升或后续 bootstrap 退化时，应停止自举并回退人工/静态 rubric 或终局 verifier。现有 exact-v1 结果只覆盖论文报告的 research-agent 任务、模型、搜索环境和 bootstrap 深度，不证明自动 rubric 会持续自我改进或取得事实 authority。
<!-- semantic-body-binding:SF-DEEP-RESEARCH-RUBRIC-RL:end -->

Query-specific critique还可让同一judge生成逐项rubric、binary判定与修订候选，再把候选交给执行一致性检查，形成另一种训练反馈接口。[RuCo-C的受限分支](https://arxiv.org/html/2511.22258v1)以逐step被强模型判对的比例及输出长度bonus合成辅助信号；超过五步就增奖，不是每步真实进展，规则内容与长度也可能被输出策略操纵。Predicted与corrected SQL在测试suite执行一致，只证明二者在这些输入上同结果，不认证修订候选等于gold或judge已消除全部噪声。训练造数与标签可读取gold及执行器，在线judge不读gold不能抹掉这些监督来源，也不授权真实数据库提交。所印outcome式与文字未唯一闭合，不补精确reward recipe；局部参考错误示例也不证明全库标签已修正。须分别验终局SQL、rubric支持、候选来源与真实独立测试，保ACC/EX与F1/AUC反退；全部多agent制备、强judge、sandbox/testsuite、rollouts与原数据库回归均计费。判据、执行支持或净质量失配时，保静态可信rubric、gold/outcome与只读隔离，不由更多critique或候选自一致批准事实正确和安全行动。

<!-- source-family:SF-2025-ARXIV-2511-22258 -->

没有必要让每条新增判据立刻成为可复用pool条目。另一条分支为当前prompt从current与control policy各采回答，先根据成对差异提出带权criteria，再去重，与原人工rubric合并，交同批grader形成reward。它让规则生产看到当前policy暴露的区别，却仍只产生候选标准，不把差异自动解释为错误；control revision、回答配对、提取/去重模型和本次规则集必须随update保存，不能从一次临时并集推定已有跨批持久治理。

[受限OnlineRubrics对照](https://arxiv.org/html/2510.07284v1#S4)用固定且不含新增criteria的人写评价集提供独立于临时规则的压力，但extractor/grader仍可能共偏，更多规则不保证更接近真实目标，理想线性criteria的梯度界也不认证实际group归一化与clipping更新。额外control rollouts、成对提取、去重、逐规则判分和完整回归均付费，部分分项不及另一基线；规则冲突、覆盖或净质量不合时，保留原人工/静态rubric与outcome verifier，不把动态标准或较高分数当已消除reward hacking。<!-- source-family:SF-2025-ARXIV-2510-07284 -->

静态rubric逐渐失去区分力时，还可以由同一policy按角色交替生成答案与新criteria：先对当前答案组提出多批规则，经meta-verifier筛选和逐规则零方差剪枝，再以各批评分向量与其余批均值的相关性给generator奖励，把合格项收入版本化pool后供reasoner消费。[EvoRubric的受限共演接口](https://arxiv.org/html/2605.29847v1#S3)把反馈生产也纳入更新，却没有增加独立真值；同源规则可以共同偏错，零方差规则被剪也不证明剩余规则正确。非零单规则仍可能平均成常向量，空批、零相关分母及无正权重的归一化须显式处理，未定义时保Unknown而非补造奖励。Pool、角色前缀、grader、meta-verifier及两种reward共同构成训练身份，同一policy不等没有外部grader或制备成本。全部候选、规则生成/判分、历史pool与训练都付费；规则漂移、独立质量或预算不合时，保可信静态/人工rubric与outcome信号，不让peer consensus认证防hack或无人自进化。<!-- source-family:SF-2026-ARXIV-2605-29847 -->

规则生产也可以保持为外部服务，只让每题的active判据随当前policy暴露的差异更新：保留一份来自检索的persistent rubrics，再让当前多条回答与搜索上下文提出正/负新判据，按各判据在本组reward的波动删零、保少量高波动项，供下一份评分消费。[DR Tulu的受限分支](https://arxiv.org/html/2511.19399v1#S3)让生成器看trace，判分者却只读final answer，因此不是逐动作过程验证；高variance只区分当前人口，共同漏错也可零variance，同组出规则又评分还会形成自适应偏好。Persistent/active身份、生成和判分可见性、组/筛选时钟及正负权重须共同保存，citation/search奖励的阶段变化也属目标revision，不用一个终值掩盖训练中改评分。原局部heldout改善与无SFT更高训练reward却更差终测可共存，搜索/reader支持与judge改变亦限制归因。全部teacher/SFT/RL、逐规则生成和评分、搜索/失败/缓存与独立引用/答案回归均计费，局部每query估价不是本地全费或异步吞吐保证。规则、来源或净质量失配时，冻结active更新、保可信静态/人工rubric与终局核验，不由更长研究报告、更多规则或引用格式批准事实真值、无hacking和持续自进化。<!-- source-family:SF-2025-ARXIV-2511-19399 -->

版本化 rubric 还可成为课程的控制面，而不只是固定 reward 列表。先在初始 policy 的 rollout 人口上分别记录 applicability 和条件成功率，再划分 foundational/advanced 项；训练中以 easy rubric 的 batch 平均奖励作门控，只有连续窗口内每一步都超过阈值，才逐步提高 hard rubric 的 reward 混合权重。它改变的是监督权重，不是直接重采样任务，也不能把最初的难度标签视为后续 policy 的永久难度。覆盖率、teacher/ground-truth 判分、窗口与 ramp 都属于 Reward State；Bernoulli reward 的变异系数不证明实际梯度方差下降。保留原 outcome reward、固定 rubric/静态课程作退路，并将 rubric 构建、判分与训练费用同预算比较；门控失准会延迟或过早触发监督。<!-- source-family:SF-2026-ARXIV-2602-21628 -->

Rubric 还可以改变 credit 的比较单位。把每条约束的响应级通过/失败分数投影到相关 token，再把所有回答的 token 混作一个归一化组，会让长回答贡献更多统计权重。一个条件分支由单独训练的 relevance discriminator 提议 token–criterion 对应，在每条回答、每条约束内部标准化，再与跨回答 outcome advantage 组合；前者定位局部更新，后者保留整答优劣，不能互相替代。相关性标注不是因果贡献，统一相关的 token 还可能形成零方差，因此分组、数值保护与混合权重都是 objective identity。

这用额外判别器训练/推理和标注偏差换更密的 credit；局部项过强会压倒整答目标，误定位则把正确 outcome 归给错误 token。受限指令遵循实验在 Qwen/Llama 小规模 policy 上支持这种分组选择，却出现部分域外能力下降，不能称普遍保持通用能力，也未验证长程 Agent。标注或收益不稳时，回退响应级 rubric 与 outcome-only GRPO。[Rubric-to-token 分组机制及消融](https://arxiv.org/html/2604.02795v1#S4.SS2)

把过程代理与终局结果直接相加，在代理已可靠校准、任务确实需要相应过程时很简单；检索任务中的 embedding 相似度却可能把有效但非典型的查询分解打低分。一个条件分支由二元 outcome 控制辅助项：`r = r_outcome + β(1-r_outcome)r_process + r_format`。已通过终局合同的轨迹不再因这项过程代理被减分或额外奖励；未通过的轨迹仍可获得有界 shaping 信号。这并不自动保证成功排在失败之前：还要让每个失败样本的过程加分加上它相对成功样本的格式分优势小于 1。这里控制的是训练 reward 的聚合，不是证明中间步骤正确，格式奖励也仍是另一项独立信号。<!-- source-family:SF-2026-ARXIV-2604-07415 -->

这种 residual 聚合保留稀疏终局判断的优先性，却不能让错误轨迹上的高相似度自动成为有效证据；代理仍依赖 retriever、encoder 和分解方式，并增加计算与动态权重的状态。受限问答实验中，中间奖励在需要多跳检索的任务上有益，在不需要分解的任务上反而退步，因此是否开启和如何加权应按任务切片验证，而不是统一加密 reward。终局标签不可靠、代理收益不稳或成本超过收益时，回退 outcome-only 或经独立校准的过程奖励；没有人工标注推理轨迹也不等于训练不需要最终答案真值。

检索轨迹的负 advantage 还可以按同批成功路径提供的文档集合调节，而不请教师逐步判分：把最终答案/格式通过门的 rollout 所取文档并成 silver support，对负向步骤按其文档与该集合的覆盖减小惩罚，正向步骤保留，再另调最终答案项的正负权重。[CalibAdv 的有限对照](https://arxiv.org/html/2604.18235v1)支持这种现成 rollout 内的弱信用分账，却仍依赖最终答案真值；文档共同出现不是因果步骤正确，成功集为空或检索为空也须声明处理。它改变 estimator/目标，不是给原 policy gradient 免费降方差；少量满覆盖样本的人审精度也不认证部分覆盖或召回。预置格式、silver 计算、检索/完整生成、验证及调参均计费，不能把少于外部 judge 的时间称相对普通 GRPO 零开销；silver、支持域或任务回归时保留终局 advantage、可靠局部标签与原 rollout，而不让同批成功自动给所有引用步骤授真值。<!-- source-family:SF-2026-ARXIV-2604-18235 -->

若训练题由结构化事实链合成，还可以保存离线atomic claims，让judge在完成轨迹的压缩citation中找每条claim最早被支持的turn，只给首次曝露奖励，并把此前已见claims集合当作分组键。[受限证据监督分支](https://arxiv.org/html/2610.25269v1#S3)按同题同集合、同集合大小、同题全局逐级退组，对discountedstepreturn归一/裁剪后加到原trajectoryadvantage；tool返回不直接受loss，reasoning/action/answer仍共同更新。这是合成标注和judge定义的知识状态，不保证完整Markov条件、真实因果credit或开放查询自动有gold；加法也可能改变原advantage方向，缺零方差guard不能补成确定recipe。更大局部权重可退步，细分组亦非每任务更好，同judge训练/评估和有限人审不能自签真值。Claims制备、压缩/全部judge、检索生成、失败attempt与训练均计费；标注、分组支持或净质量不稳时，保留可靠终局reward、原GRPO与独立过程核验，不由更多首曝claim或工具调用批准正确答案。<!-- source-family:SF-2026-ARXIV-2610-25269 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-08061:start -->
Outcome verifier 稀缺时，可以让 policy 不可见的 grounding passage 与 weighted rubric 产生 criterion-level reward：policy 只生成答案，冻结 judge 读取受控证据并逐项打分，trainer 再按声明权重聚合给 GRPO。Grounding、rubric、weight、judge 与 policy revision 必须共同标识；judge 只拥有该协议内的 score，不拥有事实或发布 authority。同一 judge 同时训练和评价会造成 shared-bias 与 reward overoptimization，合成 criteria 也可能错误；高风险或漂移时回退 executable verifier、人工 rubric、outcome-only reward 或 Unknown。 [受限证据：arXiv:2605.08061v1]
<!-- semantic-body-binding:SF-2026-ARXIV-2605-08061:end -->

#### Rubric Pool 还需要 Admission、Consolidation 与 Retirement

冻结 rubric 适合任务契约稳定、人工标准明确的训练；搜索型 Agent 的失败模式会随 policy 和检索环境变化，单次生成的 rubric 很快变成陈旧 reward state。可复用 rubric 因而不能只是自由文本缓存：候选规则先绑定产生它的 evidence、policy、任务和 judge，经独立 outcome 对照后才能 admission；语义重叠项合并到 common pool，持续失配或随 policy drift 失效的条目则 quarantine 或 retirement。

```text
trajectory contrast + evidence provenance
-> candidate rubric
-> outcome-calibrated admission
-> deduplicate / consolidate into versioned pool
-> apply as bounded process reward
-> revalidate, quarantine or retire on drift
```

复用能提高 process-reward density 并减少每轮重新生成，但会把 judge bias、错误规则、跨任务污染和陈旧标准放大到更多 rollout。rubric pool 只拥有过程诊断与辅助 credit，terminal verifier 仍拥有 correctness；缺少独立校准、domain 变化过大或 pool 的 false admission 无法量化时，应回退静态人工 rubric 或 outcome-only reward。`arXiv:2606.03239v1` 的结果只覆盖所测 Qwen3 scales、multi-hop QA、搜索环境和 LLM judge，不证明 rubric truth、跨域稳定或自动生命周期可以无人监管。

<!-- semantic-body-binding:SF-ARBOR-REUSABLE-RUBRIC-BUFFER -->

#### Adapter 约束会让 Token Credit 退化为少数 Residual Direction

按 token 分配 surprisal、entropy reduction 或 policy-divergence weight，是全参数 update 能沿多个方向表达差异时合理的旧路径；
LoRA/adapter 把更新限制在低秩子空间后，不同 token signal 可能投影到少数相似 residual directions，表面上存在细粒度权重，
实际 gradient mass 却高度集中。Credit owner 因而要先记录 weight Gini、effective-token ratio 等 concentration diagnostic，
再决定是否把 advantage 按 adapter-residual contribution 重分配；trajectory outcome reward 仍拥有 correctness gate，adapter
diagnostic 只拥有 token 内部的分配建议。

这条分支可在 signal degeneracy 已被观测时恢复一部分有效更新。ARCA 的运行时观测量是 adapter-enabled 与
adapter-disabled 最后一层 hidden state 的 L2 residual；在论文实现里，它复用已有 KL/reference-policy 路径所需的
一次 no-grad adapter-disabled forward，而不是显式计算 Jacobian。代价仍包括这次额外 forward、trajectory 内
normalization、两条 hidden-state 路径的一致性以及 adapter-rank coupling；错误 redistribution 会放大 verifier noise，
浓度高也不必然意味着 credit 错误。Full-rank update、短 response、uniform credit 已稳定，或 reference path 成本
不可接受时，原有 sequence/group advantage 更简单。`arXiv:2606.00257v1` 的 §3、§4 只支持作者在其 LoRA、MATH
与训练合同中的 degeneration diagnostic 和 redistribution；附录中的 softmax Jacobian 属于理论解释，不是运行时
机制。§4.8 也不证明 ARCA 可替代 outcome reward、critic 或其他模型族的 credit assignment。

<!-- source-family:SF-2026-ARXIV-2606-00257 -->

<!-- daily-20260621:train-grpo:start -->
### Reward 轨迹的可推导性、感知依赖与 decision density

终局能判对错，仍不足以决定把奖励交给哪段轨迹。先看三种容易混淆的失败：示范跳过了选路，答对时没用到关键输入，或真正影响结果的动作淹没在例行步骤中。

**能验出解，能否照着示范找到解？** 在[一组竞赛题](https://arxiv.org/html/2606.21884v1#S4)中，训练题和隐藏测试题来自相同的确定性生成器。作者另取新数值，让求解器生成带推导的示范，用 LoRA 训练，再在公开训练集留出的真实题上贪心作答。评分器提取最后的框内答案，缺失时尝试取最后一个数，再按题型核对字符串或数值。它能判断末答，却不检查每次排除候选是否真由前文推出。查表或直接计算可以逐步示范；换成需要跨多个等式反复试错的符号算术，把搜索成功后的选择直接写进示范，模型可能连算术都算对，到了该保留还是排除候选时却只会复述惯用句。

因此先在新题上遮掉示范的下一步，看已有条件能否支持这次取舍。位运算题中，筛出模型自己走通的轨迹再训练有帮助；符号算术题即使简单课程能涨分，真实难例仍少有成功轨迹可供组内比较。若结构有限，可把候选枚举交给外部搜索或预制目录，只让模型在预算内逐个核验，另算目录覆盖率和搜索成本。换了生成器就要重测覆盖；这些同源题、有限模型与适配器结果既不证明普遍不可学，也不能把留出分数当作独立的新题型测试。

**答对是否用到了时序？** [视频问答对照](https://arxiv.org/html/2606.22043v1#S2)给 Qwen3-VL-8B-Instruct 的基础奖由正确性和格式组成。训练时再随机打乱同一视频的帧序，只有原答正确且扰动后答案不变才扣分。另在 640 道留出的 NExT-QA 时序五选一题上贪心生成，统计两次答案不变的比例 VHS，**这里的分母包含答错的题**。若不分清两者，模型即便只是在扰动后乱改答案，也可能显得更会看视频。

固定种子时，中等扣分下 VHS 先上升再回落；从未加罚的不同检查点开始，给同样多步的干预，较早介入比捷径形成后再纠正更有效。但加大扣分时，VHS 和原题准确率都可能下降；静态线索也可能足够答题，不能由不变推定只用了语言，更不能由变答证明推理有据。应保留不扣分对照，分开测原题准确率、确实依赖顺序的题和双路生成费用。若乱序不改变答题依据，就别把不变当错，先修题和扰动；单模型的形成窗口与罚强度不能直接搬用。

**多走几步，是否多做了决定？** [选门实验](https://arxiv.org/html/2606.22164v1#S3)在两次选门之间及末尾各插一次无关的选路，终局只看选对门的比例。两次选对一次，回报是 1/2；四轮中两轮真正影响回报，决策密度 ρ 也是 1/2。把两段路各延至三轮，仍只选两次门，ρ 降到 1/4，原先那一对选门结果仍得 1/2。把整条优势乘到八轮动作上，偶然与成功同行的选路也会被强化。

若同一状态下各可选路径带来的**回报分布**相同，组中其他轨迹独立，选哪条路都不改变期望组优势。于是未裁剪估计中，该轮的期望贡献随动作对数概率梯度的均值一起归零；单条轨迹上的贡献却未必为零。精确的逐轮优势能让这些位置逐个归零。固定关键任务、例行选择仍有随机性且组优势未消失时，越多例行轮次，越值得检验逐轮估值能否降噪。若只是平均回报相同、选路影响后续风险，或 critic 自己有偏，这个理由就不够了。受控树上省下的训练步数也不等于抵掉了 critic 成本；开放环境分不清哪些动作无关时，先保留完整轨迹与终局对照，不凭轮数删掉动作。

<!-- daily-20260621:train-grpo:end -->

同一 prompt、同一 role、单个 final-answer verifier 时，sequence-level reward 简洁且可复算；当 trajectory
包含多个角色、多个目标、草稿—修订阶段或可迁移中间产物时，把一个标量复制到全部 tokens 会混合不同
conditional state。演进方向不是无条件增加 reward model，而是先让样本身份跟上真正的决策边界：

```text
terminal outcome
→ role-conditioned normalization population
→ block / subgoal credit with explicit boundaries
→ draft-selection and refinement state
→ receiver-tested transfer utility
→ verifier-gated reflection and policy consolidation
```

Role-conditioned statistics 只修正不同角色 reward 分布的尺度，不解决跨角色 delayed credit；blockwise
advantage 只在 block 边界与局部目标可定义时降低 credit dilution；让第二阶段读取最佳草稿可以在固定 sample
count 下重分配探索预算，但最佳草稿由当前 policy 与 verifier 共同产生，不能当作外部新知识。Transfer reward
要求把中间结果交给独立 receiver 执行或续写，能补充 final correctness，却会把 receiver identity、能力和偏好
写进 objective。Reflection-conditioned RL 还需把 episode、lesson、retrieval 和 consolidation 分开版本化，避免
把未经验证的自我解释直接固化进 policy。

Block 粒度还会改变 baseline 应条件化的状态。后续 block 已读取具体 prefix，其 conditional value 未必等于原 prompt 的组均值；把同题 rollout 按最终正确/错误 outcome 分箱，再复用箱内统计，可以给局部 block 一个较便宜的近似 baseline，但能否不改变期望梯度，要看给定前缀后，基线乘当前动作的对数概率梯度的条件期望是否为零。按结果选箱本身就可能泄露动作信息：若奖励只有成败两值且箱内还有其他样本，即使排除自己，同箱奖励均值也就是自己的奖励，相减后信号全消失。若箱内均值包含当前样本自身 reward，还会产生同组 self-inclusion bias，不能由“不新增 rollout”推导一般无偏 policy gradient。<!-- source-family:SF-2026-ARXIV-2602-10231 -->

[受限 blockwise 对照](https://arxiv.org/html/2602.10231v1)显示，confidence calibration、任务正确率和更大组的收益并不总同向；固定 batch 增加组大小还会减少独立 prompt 数。Parser/block 边界、bin 支持、局部 token reduction 与 terminal verifier 应共同版本化，稀疏箱和 outcome 不能代表 prefix value 时保留 prompt-level sequence advantage，或支付独立 continuation/critic 成本；更细 credit 不获得内容真值权限。

Search / research trajectory 还可以用最终被引用的 evidence provenance 回指最早的 `search / read` exposure，
把这一步标成 relevance candidate，再用 sign-preserving modulation 调整原有 advantage。它改善了“终局标量平均
铺给所有检索动作”的粒度，却只证明证据曾经进入可见状态，不证明该 exposure 对最终结论具有不可替代的因果贡献。
重复来源、后续改写与 judge 偏好都会污染归因；因此 terminal outcome 继续拥有 reward gate，provenance、judge、
query、document revision 与最早可见 step 必须共同版本化。无法稳定恢复 exposure lineage 时，sequence reward
加明确的检索成本仍更可复算。

检索训练还可以使用训练期特权信息构造不同于 exposure provenance 的局部信号：固定 gold answer 与原 history，比较真实检索 document/refinement 和批内其他问题的 document/refinement 所得到的长度归一 answer log-likelihood，再把处理后的差值加到 query-token credit，其余 tokens 保留终局组 advantage。这个代理测的是 gold 条件下的效用，不是检索材料的真实性、Shannon mutual information 或纯 query 的因果贡献；document 与 refinement 一起变化，随机批内也只近似匹配长度/结构分布，而非逐样本严格配对。第76章继续拥有 evidence validity，训练代理不能转为推理时事实置信度。

终局全失败时仍可能得到代理优化方向，不等于凭空获得真值；它增加 gold 依赖、多路 reference scoring、deadzone、负值衰减及 query-length 归一的控制状态，也可能给包含竞争答案的有效 query 负信号。Log soft-clipping 不是全值硬界，query-only loss 位置不隔离共享参数。`arXiv:2604.15148v1` 的 IG-Search 仅覆盖 Qwen2.5-3B/7B、E5/Wiki2018 检索与作者训练配置，Bamboogle .424 低于 GiGPO .641；同任务/样本数不是总 compute 匹配或生产 SLO 改善。缺少可靠 gold、检索分布漂移或代理与真实结果失配时，应回退终局 reward 加显式检索成本，或保留有来源的 exposure shaping，不以更密的代理覆盖真实 outcome。

<!-- source-family:SF-2026-ARXIV-2604-15148 -->

另一个文档使用代理不比较随机替代检索结果，而固定模型生成的 quote，用同一冻结 verifier 分别在有、无原 document 条件下计算 quote 的 mean-token NLL，再以无文档 NLL 为分母衡量相对改善，并对唯一 quotes 聚合。这样能让最终答案奖励之外的训练压力指向“这段文字是否更依赖文档”，却不测互信息期望、真实阅读行为或 quote 的事实正确性。无 quote、prior NLL 近零与过度追求可预测引用都需要单独处理；verifier 变大也不必更好，有限反侧中较大的 verifier 在长文本任务退步。重复条件 scoring 与较长 rollout 增加成本，代理失配时应保留终局质量验收、可追溯引用与无该辅助项的退路，不用条件 likelihood 替代 evidence grounding。<!-- source-family:SF-2026-ARXIV-2602-05758 -->

没有 gold answer 的检索轨迹还可用反向任务构造另一个有限代理：先移去 final response，再把 action 文本中的实体遮去，保留 observation，再让冻结模型重建原 question，以重建与真实 question 的 embedding cosine 给 action-token 更新计分。它尝试让轨迹携带可回指任务的信息，但遮实体只限制 action 文本，不清除 observation 的捷径；cosine 不是互信息估计或正确性证明，问题可被重建也不认证检索事实。[CCS 的必要对照](https://arxiv.org/html/2604.12967v1#S3)中，仅 observations 的重建可胜过完整轨迹，若干任务仍弱于原训练基线，不能由无需 gold answer 宣称消除了 reward hacking。NER、重建模型、embedding、rollout 和更长上下文全计费，question／mask／reconstructor 身份须绑定；代理失配时回可靠 terminal verifier、显式检索成本和原训练路径，证据有效性仍由第76章负责。<!-- source-family:SF-2026-ARXIV-2604-12967 -->

重构代理也可用于训练一段将被其他模型消费的context，而不只回评搜索轨迹：generator先产context及自身回答，冻结的异构decoder只读context与部分保留的原prompt，尝试重构完整问题并回答；将重构相似与两路回答的安全评分合成训练信号。[ContextLens的受限分支](https://arxiv.org/html/2512.11986v1#S3)让context tokens消费完整reward，自身response tokens只消费自身安全项，区分的是直接loss的支持域，不隔离共享generator参数对其余行为的影响。Decoder冻结也没有新增用户意图真值；复制捷径、保留片段与重构规则须显式固定，全文copy与部分copy口径未齐时不补精确recipe。Context可读、原问题可重构与下游安全是三种验收，有限消费者有安全/效用反退，去重构项的均分还可更高但context质量更低，不能由autoencoder名称批准普适更安全。应共同保存mask/可见域、两个模型与judge版本、各reward及token位置，再独立验意图支持、良性任务和拒答。生成/重构decoder、全部rollout/训练、裁判与选点均付费；代理、消费者或质量失配时，保原prompt、可信输入核验与明确外部门禁，不由高重构分、可读context或分区reward授真实意图、因果faithfulness和发布安全。<!-- source-family:SF-2025-ARXIV-2512-11986 -->

Entropy controller 是与 credit assignment 正交的 actuator：固定 clipping 容易解释，dynamic threshold 可以
在特定 token/ratio regions 调整探索—收敛轨迹，却新增 phase、band、oscillation 和跨模型校准状态。以上机制
都只能在 hard outcome gate、独立 calibration 与完整 trajectory identity 之上使用；开放研究、不可逆 action
或 verifier 脆弱时，稀疏但可信的 terminal reward 仍优于密集而错误的 proxy。

Typed Credit 之前还需要一层 **update evidence**。Aggregate KL、entropy 或 gradient norm 只能回答 policy
变化“多大”。即使固定同一 prefix，整个词表的分布散度仍是一个数，不能告诉我们哪个候选升了、哪个降了。要看方向，需逐项比较 RL 与 base 的 `Delta log p` 的符号。若再做 forward/reverse cross-sampling，只在高差异位置替换 distribution，才
能检验少量 token 是否对结果具有功能作用：

```text
aggregate update magnitude
→ same-prefix signed direction / divergence
→ bounded token intervention
→ outcome change under an explicit budget
```

这条 evidence ladder 不等于新的默认 objective。它需要成对 checkpoints、两套 distributions、prefix 与
sampling seed；替换 token 后 prefix 已改变，后续 attribution 也不再是 fixed-context。用低概率或高 divergence
token 重加权 advantage 还可能放大 verifier noise。缺少 paired policy 或干预成本过高时，标准 sequence-level
advantage 仍更可靠；受控 RLVR 结果也不证明 policy 从不产生新能力或某个 threshold 是通用常数。

决策边界还可能位于 role、turn 或 modality，而不只是 token。Multi-Agent 可用 leave-one-role-out outcome
构造有界 counterfactual credit，但它增加 verifier calls，并在贡献不可分或循环 topology 中失去清晰 baseline；
shared team reward 在这些场景仍合理。视觉生成的 text-token 与 flow/action block 也不能不加区分地共享
normalization：joint trajectory 可以复用 outcome gate，却应保留 modality-specific probability coordinate、
mask 与 credit scale。Perception/exploration token 的局部 reward 同样只能是辅助信号，不能越过终局 correctness。

固定 ratio clip 本身也是一种低成本 trust-region 近似。它在旧 policy 与 current policy 接近、action probability 不极端时清晰可靠；但统一 ratio 区间映射回 probability simplex 后，对低概率与高概率 token 的实际可移动距离不同。概率高度不均匀、又需要保护长尾探索时，可以由旧 action probability、divergence family 与 radius 计算 token-specific feasible band：

```text
old categorical policy + sampled action
-> chosen divergence and radius
-> feasible probability interval
-> action-specific ratio bounds
-> clipped policy update
```

这更直接表达 distributional trust region，却增加每 token 求解、近似误差、kernel 成本和新的 `delta` 校准。它也不产生更可靠的 reward；verifier 错误、advantage bias 和 support mismatch 仍在更上游。固定 clip 在开销、可解释性和成熟实现优先时继续成立，probability-aware band 只是一种条件分支，不是对 PPO/GRPO clipping 的全面替代。

Hard mask 与 smooth constraint 还代表不同的纠错语义。越界后直接丢弃样本最容易形成明确边界，却会让
本可纠正的 trajectory 完全失去梯度；无界 importance weight 保留信号，却可能被极端 ratio 放大。Binary-TV
一类连续约束尝试在越界后仍提供有界纠正信号：它改变的是 trust-region actuator，不会修复 reward、reference
policy 或 estimator bias。DRPO 的作者实验只覆盖其 math/RLVR 与采样合同，因此这里保留机制分支，不宣称其
普遍优于 clipping。

长 trajectory 的 credit 也可以从“整条 response 一个 advantage”演进到共享前缀后的受控反事实比较：在候选
decision point 分叉，固定 prefix 与 environment snapshot，比较不同 action 的未来 outcome，再把差异归给该
branch。它能缩短 credit path，却需要 replayable environment、branch identity、matched budget 与独立 verifier；
分叉点选择、相关样本和额外 rollout compute 又成为新偏差。APPO 为这一机制提供实验性案例，但稳定 terminal
reward、短 trajectory 或环境不可复放时，sequence/group advantage 仍更可靠。

真正可复放的轨迹还要区分环境比较的树与实际训练样本的树。可以在同一物理snapshot重放分叉、比较后续结果，却只让事实前缀在训练中占一次row；用于恢复同一状态的replay动作不另算新采样数据。[TSBPO的有限分支](https://arxiv.org/pdf/2610.41697v1)再以各分支的descendant结果形成局部比较，让深层split不反复累计祖先advantage；选择哪里分叉的预测器只决定采样，不取得credit真值。

此时deadline、realized history、prefix去重、leaf聚合与active-turn/token归约都属于更新身份。固定batch、detached advantage与old-policy处的局部score等式，不给自适应选样附赠无偏或完整importance correction；segment balancing还有任务反退。恢复/额外rollout、树统计、全部更新与held-out outcome验收均计费；状态或预算不可匹配、质量反退时，保独立完整rollout、原sequence/group advantage及可信verifier，不由树更细批准因果credit或通用收敛。
<!-- source-family:SF-2026-ARXIV-2610-41697 -->

Typed Credit 还要警惕把 **hindsight relevance** 误称为 causal credit。终局结果可以重新条件化每一步 action 的评分，再与 trajectory-level advantage 组合；这可能在长轨迹中区分关键与偶然步骤，但同源模型的 posterior、跨 state normalization、future-information leakage 与 smoothing 都会引入 bias。没有 action intervention 或可校准 behavior denominator 时，它只是 outcome-conditioned relevance proxy，不能证明某一步造成了成功。短轨迹、廉价可靠的 terminal verifier 或 critic 不可信时，coarse sequence credit 仍可能更稳健。

后见评分还可以变成一份明确的非负辅助信号，而不替代原trajectory组advantage：[CriticSearch的受限训练分支](https://arxiv.org/html/2511.12159v1#S3)让冻结的critic在已采完整轨迹、问题和gold答案下，为每个turn标Good或Bad，再将Good的1除以该轨迹Good总数加epsilon，Bad为0，与原终局组内标准化advantage线性混合后进入受限policy更新。全Bad时局部项为零，全Good时每turn仍有正局部项；它不是另一份零均值组优势，也不显式给Bad负奖，更不因名字叫action advantage便获得因果或无偏资格。局部正项与全局signed项应分别保留身份，不能把合成信号误作两种等价估计器。

完整future轨迹与gold是训练期reward权限，部署actor并不因此拥有未来或参考答案；冻结critic也不使其独立正确。Turn与生成token区间、工具返回mask和各自归一分母须另行明确，未闭接口不能补成完整可执行recipe。原有限检索对照有总体改善，也有个别数据集退步、较大critic更差及去gold后部分题反升；单配置训练曲线较稳不认证跨seed收敛，20条轨迹上的人审一致也不是真实过程oracle。Critic预训/驻留、整轨迹后见打分、全部检索/rollout和训练回归均计费，单step耗时不能代总token/GPU时间。特权标签、局部映射或净质量费用不合时，保可靠终局组信号、可追溯检索和较弱过程监督，不由更密反馈批准动作真值、零开销或普遍稳定。<!-- source-family:SF-2025-ARXIV-2511-12159 -->

最后，max response length、truncation mask、temperature、KL/clip 与 verifier 会共同塑造 policy 能探索的 trajectory。把所有截断样本删除可避免学习不完整答案，却也可能让“尚未写完但可能正确”的路径完全失去信号；条件保留能降低这种偏差，又可能屏蔽真正错误的长输出。长度和 entropy 只能是 curriculum state，不能成为能力代理。可靠实现应按 outcome/length slice 记录 mask rule、RNG、policy/version、token budget 与 verifier verdict，并用 expected value per token、tail cost 和 reward-hacking canary 判断是否值得延长探索。

Candidate support也可以随累计rollout预算扩大，但它同时改变采样人口、response长度和行为概率修正，不是只拨动“探索强度”。[受限support-widening对照](https://arxiv.org/html/2610.25860v1#S5)中，相对继续使用窄support的验证改善，没有稳定区分出调好的固定support；同题mixed-reward组更多，也未形成每attempted token更多有效对照组。应把失败和截断token计入预算，分别核真实行为分布、修正权重与独立质量；top-K外根本未采到的support不能靠有限重要性比率补回。稀疏checkpoint插值、单次test回放和不同parent比较均限制归因，不能将三阶段recipe或entropy gate升为普遍结论。Schedule、概率重算和额外rollout均付费；证据或净预算不足时保强固定support基线，而不是用低熵、混合组比例或验证插值批准训练改动。

<!-- source-family:SF-2026-ARXIV-2610-25860 -->

这个 canary 也不能只检查某一个看起来安全的 checkpoint。如果 policy 能改写评价器，早期作弊失败后转向正常解题，并不代表攻击路径已经消失；当正常解题能提供的有效奖励不足时，它还可能学会更容易成功的评价器改写，再次转向 hacking。应沿训练过程分开记录作弊尝试、作弊成功、真实解题成功与进入更新的有效样本，而不能把暂时降低的 hacking rate 当作持续安全证明。[受控的 coding 环境实验](https://arxiv.org/html/2604.01476v1#S2)还观察到限制正确 rollout 进入梯度更新的数量会加速反弹；这是特定奖励与权限设置下的证据，不意味着所有 RL 都遵循同一阶段顺序。

用内部 shortcut probe 对 reward 作折扣可以是一条辅助训练分支，但 probe 仍是可漂移的相关信号，不拥有真实正确性。若在组内归一化之前修改 reward，改变的是整组 advantage 的比较基准，不能把同一惩罚随意移到归一化之后；它也可能压制合法捷径或诱导 policy 隐藏 probe 特征。上述实验仍有非零 hacking，且 rollout score 与 prompt-position activation 的实现描述存在未决细节，因此不能据此承诺通用防御。可靠 verifier、评价器写权限隔离及跨 checkpoint 独立验收仍不可由 probe 替代。
<!-- source-family:SF-2026-ARXIV-2604-01476 -->

短窗本身也会塑造训练行为，而不只是长度 reward 的实现参数。把原正确回答截去末答会让 verifier 判失败，于是某些失败组含有尚未完成的有效步骤。一个受限 update 分支按 outcome 分开 mask：正确 rollout 中低 confidence 步骤不承受正 advantage，失败 rollout 中高 confidence 步骤不承受负 advantage；其余步骤仍用原信号。这是在两种错误 credit 风险之间作选择，不是 confidence 已经获得过程正确性。<!-- source-family:SF-2026-ARXIV-2604-24003 -->

[exact-v1 §2.2–2.3/§4](https://arxiv.org/html/2604.24003v1)的人工截断约 29% 使原正确回答变 verifier-failed，只说明该预算的混杂；confidence 与 PRM 排序接近也不证明概率校准或语义真值。训练 wall-clock 约增 17%，两种 mask 的消融和任务反向须与长度/token 预算一起比较。Probe 不稳、错误真实来自过程或 mask 降低关键切片质量时，回退统一 outcome advantage、明确 truncation admission 或可靠过程监督，不以短回答自动判更高效。

还可保持 action 不变，只比较支撑它的思考深度：在 verifier 判成功的交互步骤中，固定 observation/history 与原 action，重新生成若干深度的 thinking，再读取同一 action 在各 thinking 条件下的平均 log-probability。将这些读数在组内标准化并作 softmax，用所得权重重分配原 trajectory advantage；失败轨迹不作这种扩展。这不同于改 action 后比较未来 outcome，也不同于把 confidence 当正确性标签：它只提出“同一成功 action 与哪种思考条件更兼容”的更新分支，不能证明某段 thinking 因果必要或低深度在所有状态都足够。<!-- source-family:SF-2026-ARXIV-2602-12662 -->

权重和为一也不保证总梯度幅值守恒：扩展后的成功样本包含不同长度的 thinking，token 分母、条件分布与失败样本人口都可能改变。应保存原成功 verdict、固定 action、各级生成与评分身份，分别验收成功率、thinking tokens 和完整生成/scoring 费用；[受限离散 Agent 对照](https://arxiv.org/html/2602.12662v1)中，最高成功率分支不是最短输出，失败也参与 confidence 扩展有反退。成功支持集不足、动作概率受措辞影响或扩展费用不合算时，普通 outcome-only GRPO、固定深度与可信过程监督仍是回退，不用概率读数给 reasoning 签发真值。

### Tool Feedback 只能密化已有接口信息

Step-level credit 不能只由 judge 对自然语言轨迹评分。至少要在可重置环境中实际 replay 所声称的 action，并用 shuffled 或 counterfactual control 检查 reward 是否依赖正确步骤而非位置、长度或模板。执行验证增加环境成本且仍受 simulator fidelity 限制；不可重放副作用应使用 receipt 或人工审计，而不是伪造 control。<!-- semantic-body-binding:SF-2026-ARXIV-2608-19760 -->

Outcome-only RLVR 在工具任务早期有效，因为最终答案可验证；当 policy 学会 exploit 稀疏信号后，训练可能先升后塌。把 tool error、observation 与 intermediate verifier 写入 token/step credit 可以提前暴露失败，但 feedback owner 只能传播接口已经提供的信息，不能凭 reward densification 修复含糊 schema 或不可观测状态。收益是更短的 credit path，代价是工具日志耦合和 shaping bias；反馈被 hack 或与目标冲突时，应回退 outcome gate、修复 interface，再逐步恢复 dense reward。exact-v1 只支持 Freebase/CWQ、Qwen-7B、四 seed 与 oracle ablation，不证明所有工具环境都能避免 collapse。<!-- source-family:SF-2026-ARXIV-2605-26037 -->

重复执行多轮工具环境十分昂贵时，缓存成功轨迹或工具结果可以作为训练期的受限 experience service；但 cache hit 不是一次真实 environment transition。精确命中、模糊命中和缺失命中应成为不同 observation tier，缓存生成版本与当前 policy 必须进入 trajectory identity，来自缓存的 tool-return tokens 也必须从 policy-action mask 中排除。否则训练会把旧环境反馈、检索近似或缓存文本误当成当前策略产生的动作。

缓存能降低 rollout 成本，却会改变 policy 所见的环境分布，并引入 staleness、模糊匹配误归因和 reward scale 漂移。训练应分别报告各 cache tier 的命中率、真实性能与无缓存回放结果；授权范围内的时效性只读查询可重新执行；高风险操作应在隔离环境中验证，不可重复的副作用要查原执行回执，不能为训练再提交一次。单一小模型、特定工具任务上的作者结果只说明这种分层缓存 recipe 可行，不证明缓存轨迹可替代真实交互或保持严格 on-policy。

随机工具返回还有比陈旧更隐蔽的边界：一次返回在同组多个 rollout 中共享，即使每条轨迹的条件 reward 分布正确，也改变了组内 reward 的**联合分布**。Group-normalized advantage 会再用这一组样本估计均值与尺度；因此缓存可能改变更新方向，而不只是增大方差。训练期复用须把独立随机源数量、cache sharing scope 和 group membership 一起记录，并与独立执行对照；可用仅中心化的 estimator 作受限控制，但它也不自动恢复完整 GRPO 的 clipping、KL 和 optimizer 语义。这个反例来自两动作、一步 on-policy 的精确有限求和及脚本化缓存审计，不是完整大模型训练测量，也不否定确定性工具结果的正确复用。<!-- source-family:SF-2026-ARXIV-2609-26866 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-14179 -->

### Partial Rollout：减少 Straggler，也把 Trajectory 变成持久状态

局部反馈不一定要等终局到达，但尚未完成的轨迹仍不能被当作完整组。下面把 credit 的时间边界进一步落实到暂停、恢复、丢弃与重新生成的生命周期。

同步等待每条长 CoT 完成，语义最清楚，却会让极长 response 阻塞整个 batch。一个实验性分支
是把 rollout 按 token budget 切成 segments：当前 segment 用当前 policy 继续生成，未完成
trajectory 连同 prefix、policy version 和 reward context 写入 replay buffer，后续再恢复。

它把一次性 sample 演进成有生命周期的训练对象：

```text
trajectory_id
+ prompt / environment identity
+ completed prefix and masks
+ generating policy version
+ segment boundaries
+ reward / terminal status
```

收益是降低 length-tail straggler、提高 rollout/training 资源重叠；新增问题是 historical prefix
staleness、segment credit assignment、buffer recovery、loss masking 和 on-policy 边界。严格 on-policy
objective、短 rollout 或恢复语义尚不可靠时，完整同步 trajectory 仍是更安全的旧方案。Kimi k1.5
公开系统提供了这条 state lifecycle 的具体证据，但没有证明任意 objective 下复用 partial history
都无偏，也没有给出可直接外推的集群成本结论。

暂停后仍可续写、到达本次预算却没有完成，以及因记录损坏而无法使用，是三个不同结果。屏蔽超长样本在缺少可信终局分数时可以减少噪声，但如果超长频发于重复行动，删掉的正是这种失败的负例。[长程 SWE Agent 的训练记录](https://arxiv.org/html/2508.03501v1#S4.SS4)报告了这一反例；同一研究还分别改变了训练阶段、context 预算和 sampler 配置，不能据此断言保留超长样本普遍更好。应保停止原因，分别报告各类样本被丢弃或保留的数量、参与更新的分母，并用固定交互预算再验重复失败率。记录不可重放时不拼造尾部；能确认在预算内未完成，也不把它和无效轨迹混记。<!-- source-family:SF-2025-ARXIV-2508-03501 -->

Partial history还有第三种训练角色：不把旧轨迹跨版本接完，而将可复原的中间状态作为新初态，在同一policy下另开一组Monte Carlo候选。[一条受限Deep Research训练分支](https://arxiv.org/html/2509.06283v1#S3.SS3)借此增加长尾中间状态的更新机会；旧history仍只是条件，祖先相关、环境重放与初态选择都会改变训练人口，不能把新续写的同policy身份外推成原始任务分布未变。它又将同组终奖标准化后的signed advantage除以各轨迹的环境步数，调节step级权重而非创造过程真值或按token成本归一；长负轨迹的惩罚同样变弱，完整贡献还取决于loss reduction。应绑定状态/来源policy、group与过滤、重放和实际更新mask，截断或正负占比筛选不只影响性能统计。所有中间状态制备、重采/工具执行、verifier、缓存和训练均付费，较短单步CoT不保证整轨迹省费；状态不可复原、组统计退化或任务质量反退时，保留真实初态的完整rollout、可靠outcome与原GRPO，不由复用partial或较稳曲线签发无偏和普遍稳定性。
<!-- source-family:SF-2025-ARXIV-2509-06283 -->

这种暂停还须区分两条采样合同：只接纳当轮 current-policy 完整新轨迹的分支只保留未完成请求的 prompt，权重更新后丢弃旧 partial tokens 再生成；恢复分支则保留 tokens 与生成它们时的逐段 behavior log-prob，续写后把各段真正的采样分母拼回训练证据，不能用新 policy 重算旧前缀概率来冒充原采样路径。暂停/恢复解决资源长尾，逐段 ratio 只让混合版本轨迹的目标可计算，并不保证历史 prefix 的分布偏差或训练不稳定已经消除。<!-- source-family:SF-2026-ARXIV-2603-23414 -->

先完成先训练也会改变训练人口和 batch normalization：若不断补新短请求，慢 prompt 可能始终不能进入更新；有限 prompt pool 应在已接纳请求全部处理前限制新进入，资源队列长度与同题算法 group 仍是不同边界。[受限原证](https://arxiv.org/html/2603.23414v1#S3)中，单独 oversubscription、过大 grouping 和 partial 恢复都出现质量反退，数学任务亦非全面改善；重生成、缓存与更新成本不能由 bubble ratio 或 rollout tokens/s 抹去。长度接近、严格 on-policy、存储概率/恢复语义失配或质量没有独立通过时，回退完整同步 trajectory 或丢弃旧 partial 后重采，而不以更低 idle 批准改变训练分布。

### 从 Opaque Harness Call 到可训练 Trajectory Tree

White-box Agent loop 直接拥有 observation、action、tool result 与 trajectory，最容易定义 mask、reward 和
policy ratio。成熟 harness 则会自行重试无效调用、压缩 Context、启动 subagent，并重新序列化模型输出；只抓
最终 transcript 会把原始 sampling tokens、被替换的调用和 branch identity 混在一起。

一种中间路线是不侵入 harness control flow，而在 model-serving boundary 保存不可变 call evidence：

```text
isolated task environment + opaque harness
→ serving proxy captures exact input/output tokens and rollout logprobs
→ longest-prefix matching reconstructs a call tree
→ remove retry dead leaves and unrelated auxiliary branches
→ count shared prefix tokens once
→ PPO / GRPO consumes retained branches under rollout-level reward
```

这里有两个不能合并的视图。Harness 消费 decoded/structured text 来驱动工具和环境；训练器必须消费 inference
engine 实际 sampled tokens，不能把 harness 重新格式化后的文本再次 tokenize 后冒充原 trajectory。Serving proxy
因此拥有 model-call evidence，不拥有 tool semantics；verifier 拥有最终 workspace verdict，不拥有每个 branch 的
局部 credit；trainer 才拥有 mask、advantage 与 parameter update。

Tree reconstruction 减少 shared-prefix 重复训练，也允许复用无法修改的成熟 harness，却没有自动解决 credit
assignment。重试产生的死分支可以从展示路径中剪掉，但若它改变了后续上下文或预算，就不能当作从未采样。子任务、上下文压缩和兄弟分支若共享同一个终局奖励，各自的贡献仍可能无法辨认。

若目标是整次联合采样的终局回报，每个采样动作的对数概率梯度只计一次，乘同一回报本身并不必然引入偏差。把树摊平成多条路径后，若重复计算共享前缀，或删掉影响终局的失败动作，就改变了这些动作的权重。PPO 对 forked state 的 value
backup 也可能需要额外假设。ClawGym II 的作者实验只证明这种 capture/reconstruction 在两种 harness、指定模型和
受控 verifier 下可训练；硬件、完整 lifecycle cost 与生产 SLO 未披露，不能把其 benchmark 增益写成通用结论。

因此每个 black-box sample 还必须绑定：

```text
harness / proxy / tokenizer / policy revisions
+ task workspace and verifier identity
+ call / retry / compaction / subagent branch lineage
+ exact sampled tokens, logprobs and train-time correction
```

Harness 少、trajectory 短或需要逐 action causal credit 时，white-box loop 仍更可靠；只有 harness 复用价值足以覆盖
proxy schema、tree corruption、reward attribution 与 train/serve mismatch 时，black-box bridge 才值得引入。下一阶段
压力不是捕获更多 calls，而是为 auxiliary branches 建立可验证的 marginal contribution 与独立 reward boundary。

### Cross-Policy Rollout Reuse：共享 Experience，不共享概率坐标

标准 GRPO/GSPO 让每批 trajectories 来自一个明确的 rollout policy。这个约束看似浪费——另一个 policy
已经为同类 prompt 生成并验证了答案，为何不能直接复用？但 rollout 不只是文本；它还是某个 source
policy 在特定 tokenizer 与版本下产生的概率样本。跨策略复用必须保留：

```text
trajectory / prompt / reward / verifier identity
+ source policy id and checkpoint version
+ source tokenizer and tokenization
+ source log-probability coordinates
+ target retokenization and target log-probability
+ generation time / staleness
+ reuse count and clipping decision
```

一个可行的数据流是：多个异构 policies 各自产生 source-tagged rollouts，组成联合 experience batch；每个
target policy 用自己的 tokenizer 重新表示文本、重算 target log-probability，再依据 source/target capability
或 sample value 调整 advantage，最后在 bounded ratio/clipping 下更新各自 checkpoint。收益是复用昂贵的
generation 与 verifier work，并让一个 policy 看见另一个 policy 覆盖到的 modes；代价是同时维护多套
weights、optimizer、tokenizer、logprob 与 rollout workers，还要处理 support mismatch、staleness 和共享
verifier error。

这里不能把跨 tokenizer 的 sequence likelihood ratio 伪装成严格的 token-wise importance ratio。两种
tokenizer 对同一字符串使用不同的事件分解，token positions 也不一一对应；重新 tokenization 能让 target
计算自己的 likelihood，却不会自动恢复 source policy 在 target 坐标下的逐 token 行为概率。Capability
adjustment 若依赖未知的 oracle ratio，只能给出条件理论；实际系统用 finite-batch estimate、normalization
和 clipping 后，本来就有意接受 bias 来换取 bounded update。分母接近零、源策略几乎无成功样本或两者
support 差异过大时，权重还可能爆炸、饱和或把噪声放大。

因此这条路线不是“更多 policy 必然更好”，也不是推理时的 Multi-Agent cooperation。它发生在 training
experience plane：policies 可以共享经过来源标注的 evidence，但仍独立更新和部署。单策略 on-policy
rollout 在需要最清楚的 objective、较低系统复杂度或 verifier 便宜时继续成立；one-way distillation 适合
只想把强 policy 行为迁给弱 policy；offline replay 适合允许更大 policy lag 的目标。Cross-policy reuse 只在
额外覆盖与 verifier 复用足以抵消双份 runtime/state、且 provenance 与 bias 可观测时才值得采用。

跨策略探索还可以发生在一条多轮trajectory内部，而不只交换各自产生的完整回答：每个高层action先选择一个producer，由它生成这整段token，再把实际环境反馈交给下一次选择。[这条受限训练分支](https://arxiv.org/html/2510.04206v1#S3)须保存每次选择及snapshot、action边界与完整prefix；若要边缘化producer，action行为律是`q(a|s)=sum_m w_m*pi_m(a|s)`，其中每个`pi_m`先给整段action的联合概率，不能换成每个token各自混模型的概率乘积。主动选择旧snapshot与队列积压导致的滞后也应分账，有限queue/清空已到样本既不约束在途trajectory跨多少版本，也不自动修正行为与目标分布。条件使用已选producer还是边缘q，必须和估计目标、logprob及consumer一致，单一old-policy符号不补全importance recipe；全正softmax下多个producer还可能原本同support，访问更广不保证比最好单模型更成功。副本/同步、所有环境与长轨迹、统计和更新均计费，版本、概率坐标或独立任务质量不合时，保单一已验producer、同步/明确lag界与原完整group，不从混合探索或更高Completed比例签发on-policy、正确完成或安全。<!-- source-family:SF-2025-ARXIV-2510-04206 -->

共同生成还可把producer选择下移到word/token边界，而不是一次高层action只交一份policy：强弱两模型在同一份已选prefix上各自前向、维护独立KV，由显式handoff日程决定谁提交下一段，只让强模型实际提交的tokens消费强模型的任务advantage。[受限共生成训练](https://arxiv.org/html/2606.28166v1#S3)把共同轨迹的终局reward与emitted-token authorship分开，不等于给弱模型加imitation loss，也不能沿用整action mixture的行为律而忘记逐段选择和上限。训练与评价按word或step交接是不同protocol，概率overlap亦非人类能理解或真实oversight；solo质量轻微下降和后期训练崩落仍需保留。双模型/双KV、所有共生成与阈值/交接搜索、奖励和独立单独/交接回归均付费，较少强模型tokens不自动降低总墙钟。协议、弱模型支持或净质量不合时，保单模型GRPO、明确蒸馏或固定交接，不由有限兼容性改善批准无损、最优省费或‘任何KL约束都不能替代’。<!-- source-family:SF-2026-ARXIV-2606-28166 -->

### Inference-time Controller 是训练分布的一部分

固定 controller 下训练 policy，在 Serving protocol 稳定、tool/scaffold 不变时最容易维持 on-policy 语义；但当
推理阶段会组合 calculator、retriever、self-consistency、reflection 或其他 controller，模型实际面对的不再是单一
action protocol。只把 controller 留到上线时外挂，会产生 train–serve mismatch。一个条件化分支是把 controller
identity 与 trajectory 一起进入 rollout distribution：

```text
task + policy revision
→ sample controller / module composition
→ controller-mediated multi-turn trajectory
→ turn-level reward / advantage
→ controller-tagged GRPO update
→ held-out composition and protocol-shift evaluation
```

Controller 不是外部噪声，而是决定 observation、可用 action、turn boundary 与 credit assignment 的环境版本。
每条样本至少绑定 controller vocabulary、composition、implementation revision、tool schema、policy checkpoint、
reward/verifier 与 turn lineage；Serving 只有使用兼容 protocol，训练收益才可迁移。多 controller exposure 可能提高
对已测组合的鲁棒性，却增加 rollout cost、group variance、稀疏 credit、protocol-version coupling 和 negative transfer；
某些 controller 还会把同一能力切成不同长度与 reward density。

现有证据只支持所披露的 Llama-3.2-3B、数学任务与十二种 controller/composition，不证明 controller-agnostic 或
跨任务 cooperation。协议固定、额外 controller 没有生产价值、或需要最清晰 objective 时，单 controller on-policy
训练仍更好；controller 快速变化时，还应优先版本化和兼容性测试，而不是无限扩大训练 mixture。

Masked policy的训练还可以用两段条件代理来限制概率重算：先只读prompt，在随机选定的揭示时刻保存一份latent，后段都读取这份固定snapshot，而实际rollout仍按自己逐步更新的历史生成。[受限两阶段分支](https://arxiv.org/html/2510.02212v1#S3)以较少条件求值换取surrogate偏差，不是完整策略的无损缓存；较新条件更接近当前条件的单调假设，也须对所用模型另验。逐步近似KL改善不提供反方向完整输出KL的统一界；局部old-surrogate/behavior比值再截断，也不由整trajectory换测度恒等式自动获得无偏更新。条件action权重没有改写已访问state的分布，snapshot、揭示顺序、实际behavior和两个独立clip必须共同保存，不能只存终态文本便称原policy概率已恢复。

采样预算又可成为同一prompt下的另一类action：用prompt平均hidden的独立线性head提出连续entropy阈值，在logit上加噪探索，再按终局reward训练该head；这项loss停止对主模型求导，主模型仍由自己的surrogate loss更新。阈值控制每轮可共同揭示多少位置，但对整份prompt固定，不是看后续状态的在线调度；至少揭示一位只保推进，不能认证内容正确。原LLaDA局部joint对照改善质量/NFE，却未显式惩罚NFE，跨五seed/checkpoint选best也不是均值证书；部分ET更长、model-only的Sudoku NFE反劣基线，不能把全部变体写更快。完整rollout与历史概率/代理重算、head与模型训练、全部seed/checkpoint/阈值搜索和独立质量回归都付费，NFE不是服务墙钟。代理、阈值迁移或净预算不合时，保留完整条件求值、原细粒度masked surrogate与固定EB/top-k sampler，分别验收模型更新和采样器，不由联合训练或局部KL签发普遍策略改进、原law保持和净加速。

<!-- source-family:SF-2025-ARXIV-2510-02212 -->

逐位置的揭示选择还可能与token预测共享参数，而不只是另训一个独立预算head。若先由`πθ`提出token，再按`pθ(U|proposal,state)`随机选要揭示的位置，原终奖的trajectory score须同时包含token与position两项；只更新前者会漏掉“改变顺序而改变后来可见状态”的路径。[Mask-aware PG的两位置反例](https://arxiv.org/html/2607.15200v1#A7)给出token-only期望梯度在某方向为零、真实reward却仍非平稳的情形，并非每份token-only代理都等于原目标。这里要求记录合法随机选择law及其实际历史；deterministic top-k不能直接继承该score-function推导，理论联合轨迹也不替StepMerge边界近似、仅保留token求值、子采样与分开ratio clipping认证无偏。原稿sampled-token confidence与max-logit、ordered draw与set记法仍未统一，故不据此拼精确训练recipe。复用同次forward求position分数不等全训练零开销，仍须计完整rollout、概率重算、更新及独立质量/墙钟回归；选择law或近似误差无法核实时，保固定sampler与已验surrogate，分开报告实际优化对象，不让多加一个loss自动签发原目标改进。<!-- source-family:SF-2026-ARXIV-2607-15200 -->

Agentic coding 又把 policy identity 扩展到 environment、tool schema、scaffold、turn boundary 与 verifier。
一种演进先在不同 domain/scaffold 中分别优化 experts，再让统一 student 在自己访问到的 states 上接受对应
expert 的 log-probability supervision；这能降低 online routing 成本，却新增 teacher selection、specialist
forgetting 与 cross-domain interference。长 trajectory 还可按 turn 而非整条 sequence 聚合 ratio，或把共享
prefix 的 tree paths 编进同一 attention graph；前者依赖稳定 scaffold markers，后者依赖 mask、position、
loss weight 与 kernel correctness。重复多次 forward 估计 MoE log-probability 可以降方差，却以额外 compute
换取估计稳定。

因此可执行的 Agent RL sample 至少应绑定：

```text
policy / tokenizer / precision graph
+ environment / tools / scaffold
+ task / verifier
+ turn and branch identity
+ source expert or rollout policy
```

单一 mixed policy、sequence-level ratio 与逐条 root-to-leaf training 在 domain 少、轨迹短、分支稀疏或
可审计性优先时仍是更小的方案。厂商报告只能证明其整体 pipeline 在披露 harness 下可运行，不能把某个
benchmark、倍数或未拆分组件写成通用因果结论。

多任务训练还需区分“采样 mixture”与“实际 gradient mixture”。某些 task 的 group rewards 更常全相同，经过 zero-gradient filtering 后，即使原始 prompts 等比例采样，optimizer 看到的有效任务权重也会偏移。控制回路因此应记录：

```text
target task utility / weight
→ prompt sampling
→ task-specific zero-gradient and verifier acceptance rate
→ effective gradient-bearing counts
→ bounded resampling / weight update
```

Worst-task 或 improvement-aware weighting 可避免强任务掩盖弱任务，却可能牺牲平均能力、放大 noisy verifier 并增加 straggler。Uniform mixture 在任务同质、过滤率相近或产品目标本就按平均效用定义时仍更简单。类似地，sequence-level objective 的 token normalization 会改变长短 trajectory 的实际权重；消除短答偏置不能被解释成“越长越好”，还必须约束 verbosity、token budget 与 tail latency。

多任务 RL 把所有任务按固定 curriculum 和统一 KL 训练，容易让已饱和任务继续占预算、弱任务又受同一 trust region 约束。更完整的 controller 以版本化 task utility 同时驱动训练预算/样本调度与 per-task KL；两者必须共享同一观测窗口和 policy revision，避免一边改变分布、一边用过期 calibration。utility 不稳定或跨任务迁移为负时回退固定 mixture、任务级 floor 或独立 specialist。

证据只覆盖两个 LLM、四类代码任务与作者的 utility 定义；9.0–9.5%/7.5–12.8% 相对结果不证明其他任务、并发 rollout 或生产成本。 TRAIN-DATA 可提供 mixture identity；TRAIN-GRPO 拥有 runtime curriculum/KL controller。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06111 -->

<a id="训练目标必须包含部署时-inference-controller"></a>

### 何时值得把部署时的推理控制器放进训练

若部署会使用 reranker、verifier、search、sampling budget 或 early-stop controller，仅训练裸模型的单次输出，会造成 training/deployment mismatch：模型可能学到与 controller 冲突的概率结构。训练可在 rollout 中实际运行目标 controller，并对“模型 + controller”的最终行为优化，同时记录 controller revision 和预算。

这种 co-adaptation 提高部署适配，却可能过拟合一个 controller、放大 reward hacking 并降低裸模型可移植性。应保留 controller-free slice 和替代 controller 回归；部署策略频繁变化或无法重放时，训练裸模型仍是更稳的基线。

<!-- source-family:SF-2026-ARXIV-2607-23771 -->

### Audio-native Trajectory 还包含 Observation Error

语音 Agent 的 rollout 不只是文本 token 序列：ASR、speaker turn、时间边界和声学歧义都会改变 policy 实际看到的 observation。训练与评测要把 modality observation error、reward density、工具结果和最终 outcome 分开；更密的 process reward 可以改善 credit assignment，却不能替代任务结果与授权 gate。否则模型可能学会迎合中间评分而非完成真实交互。
<!-- source-family: arxiv:2608.26432v1; semantic-body-binding: audio-native-trajectory-observation-error -->

### 多 Reward 聚合不能掩盖 Channel Collapse

把多个 reward 直接求和或加权，在通道尺度稳定、目标一致时最简单；RLIF 中各 channel 的稀疏度、噪声和梯度方向可能不同，平均值上升仍可能伴随某一关键能力退化。Aggregator 因而只能形成 update proposal，训练控制面还需监控 per-channel coverage、collapse、gradient conflict 与 held-out behavior；单通道 guardrail 拥有否决权。

这种约束避免强信号吞没弱信号，却增加 reward calibration、冲突处理和样本成本；目标单一时保留单 reward 更可解释。arXiv:2605.22620v1 的方法与实验只支持论文定义的多 reward 设置，不证明任意 reward 组合都能通过同一聚合器得到 Pareto 改善。

<!-- source-family:SF-2026-ARXIV-2605-22620 -->

生成本身有粗到细阶段时，reward还可按阶段分组，而不是只在最终对象上归一一个总分：粗几何和细纹理/部件各自采样、计算组内优势与loss，再以受控权重把末阶段质量反馈给前阶段。[Hi-GRPO的受限3D生成对照](https://arxiv.org/pdf/2512.10949v1)让几何、外观和部件judge承担不同信号，却没有让多judge成为独立真值；最大视角得分可能漏掉坏面，2D/3D判分也会错。阶段身份、各组人口、奖励尺度与跨阶段权重必须随更新保存，分验几何/纹理和独立终测；多阶段rollout、渲染、mesh处理和所有judge均付费。原ShapeLLM-Omni与所测prompt/对象不授通用3D推理或防reward-hacking保证，信号或预算不合时保较简单单阶段/固定reward和人工几何核验。

<!-- source-family:SF-2025-ARXIV-2512-10949 -->

多rubric优化还可把“本轮偏重哪个目标”与“哪些回答进入更新”分开：按各rubric相对目标的残差调整权重，选pivot，再只对pivot与综合排序相容的子序列赋更新优势。未被选择样本的advantage为零，不代表其生成、评分与筛选没有成本。[MOA的受限分支](https://arxiv.org/html/2512.09756v1#S3)用LIS执行这种选择，权重反映当前judge残差而非真实价值；严格改进分析需对角Gram/近正交、噪声模型和小步等前提，不能迁为相关reward下一般Pareto保证。应保存rubric/目标尺度、pivot/排序/子序列与on/off-policy来源，分验各channel及独立任务质量，同teacher的thought与judge仍可共偏。有限模型/两benchmark及反退不授人类偏好真值；全部生成/teacher thought、评分/排序和训练/持出回归计费。排序或前提失配时保单reward、固定权重与关键channel否决门，不由长子序列或总分上升批准普遍稳定和零负迁移。<!-- source-family:SF-2025-ARXIV-2512-09756 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20722:start -->
组内统计还可用来提出自适应 clip 与 sampling temperature：reward dispersion 变小时扩大探索，update 风险变高时
收紧 clip。该 controller 只拥有 exploration / update proposal，不拥有 reward correctness；统计噪声、all-equal
group 或分布漂移会让反馈回路振荡。作者设置之外，应由 KL、held-out retention 与 per-channel guardrail 提交
checkpoint；校准失败时回退固定 temperature、固定 clip 或分阶段调参。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20722:end -->

若温度本身由可训练 head 逐 token 选择，控制动作就不能藏在普通 token ratio 之外：保存 keep/reset 决策、reset 时的抽样变量、实际温度及生成 token，并分别计算控制 law 与该温度条件下的 token likelihood。Keep 分支不把未实际使用的 Beta 密度当成当前温度概率；[分层控温的受限方法](https://arxiv.org/html/2602.13035v1)给出了这一联合动作接口，而非更可靠的难度或正确性探测。交替冻结温度 head 仍不冻结随 policy 参数变化的 hidden context，shared advantage、两个 clipping 目标与采样人口仍耦合，不能授整体无偏或一般收敛。部分任务与固定温度对照反退，head、保存/scoring、训练和 decode 成本须合并；信号失配或收益不足时，保留固定温度及上段外部统计 controller，不把小 head 当成免费探索或全任务胜出。 <!-- source-family:SF-2026-ARXIV-2602-13035 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-21467:start -->
RLVR update 也可从 discriminator 视角理解：policy-gradient 方向在 token-gradient vectors 上形成一个线性分界，
决定哪些 token probability 被推高或压低。这个视角能暴露 aggregate reward 下真正收到 credit 的 token，却只是
局部更新诊断，不证明分界对应语义正确或因果步骤。它需要额外 gradient probe，并受 tokenizer、batch 和模型状态
影响；方向不稳或与 outcome slice 冲突时，应回退常规 advantage、逐 token credit 检查和独立 verifier。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-21467:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-19577:start -->
当一个 batch 混合 EM、F1、NDCG、ROUGE-L 等异构任务时，per-prompt std 归一会按各题的 reward dispersion 缩放；它能抵消同题的正仿射尺度（忽略稳定项），却也会重写题间难度权重。若像 Dr. GRPO 那样去掉 std 分母，高 reward-variance 任务又可能支配更新。一个条件分支因此以同 task 各题 std 的 RMS 替换逐题分母，在任务内保留相对幅度，再以平滑 pass-rate 调节 difficulty weight，并把 task taxonomy、reward identity 与 policy revision 共同冻结。它解决的是跨任务 credit coordinate，不证明这些指标已经成为真实 outcome。

该分支新增任务划分、当前 batch 内的题均值/任务均值及其平滑阈值统计、难度权重和合成数据偏差；这里的平滑不是时间历史或 EMA。样本不足、metric 语义不可比或分布漂移时，归一化会制造虚假公平。此时应回退 task-specific GRPO、单任务 batch 或不做跨任务聚合。证据还须分开：[23K 样本、九类长上下文数据](https://arxiv.org/html/2605.19577v1#S3.SS5)在 Qwen3 4B/30B 上配 vanilla GRPO 验证，而 [TMN-Reweight 算法](https://arxiv.org/html/2605.19577v1#S5.SS3)仅验证 4B，30B MoE 的专门集成留待后续；两者都限作者 benchmark，不能外推 taxonomy 完备性或跨模型阈值稳定性。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-19577:end -->

#### 独立归一化也不能消除语音 Reward Channel 的相互侵蚀

在全双工语音 policy 中，timing、continuity、transcript quality 与 waveform integrity 具有不同尺度，逐通道 group normalization 可以防止数值尺度直接吞噬，却不能保证一个通道改善时其他行为不退化；组内常量通道甚至不产生有效 advantage。训练控制面因此必须保存 per-channel reward 与 coverage，同时把空输出、turn/overlap、semantic task、noise/backchannel continuation 和 takeover latency 组成 retention matrix；任何关键行为 guardrail 都可以否决总 reward 上升的 checkpoint。

Credit 的 action space 也必须显式声明：若 policy loss 只施加在包含 timing/padding token 的 text stream，而 audio codebook action 不直接承受梯度，文本 judge 的改善不能被解释为完整音频控制 credit。Continuity reward 可以阻止用极短或空回答骗取 promptness，却可能诱发冗长、延迟让权或对 backchannel 过度反应。交互模式单一或多通道校准不足时，应回退单一可解释 reward、分阶段优化或冻结已通过的 channel。exact-v1 结果只覆盖英语、固定 reference clips、作者 judge 与受测 checkpoint；它展示了 channel interference 和约 40 ms 的 takeover-latency 代价，但不提供生产延迟分布、广泛 speaker/domain 或部署安全保证。

<!-- source-family:SF-2026-ARXIV-2609-12623 -->

## 关键诊断指标

除 PPO 常见 ratio、KL 和 clip fraction 外，还应观测：

- Reward mean/std 与 per-prompt group variance。
- All-equal reward group ratio。
- Positive/negative/zero advantage 比例。
- 每个 prompt 的有效 completions 数。
- Response length 与 reward correlation。
- Verifier failure/timeout rate。
- Rollout tokens per optimizer update。
- Policy lag 与 sample reuse epochs。
- Per-source policy sample share、support mismatch 与 cross-policy clipping fraction。
- Retokenization failure、near-zero capability denominator 与 source-age distribution。

工具轨迹还应同时监控动作与整条回答的 log-likelihood，不能只看 reward。即使外部 feedback 已从 loss 中 mask 掉，它仍是后续动作的条件；失败回答里也可能有正确的早期搜索动作，整条回答共享负 advantage 会使这些前缀承受冲突更新。一条[受限 likelihood-preservation 分支](https://arxiv.org/html/2512.04220v1#S5.SS4)先只选择非负 advantage 的回答，比较其 action tokens 在旧、当前策略下的总 log-probability；只有总值下降时才开启正则，内部又只惩罚下降的 tokens。零 advantage 回答也在保留人口内，不能简写成“只保护成功答案”。<!-- source-family:SF-2025-ARXIV-2512-04220 -->

这份双层门改变更新偏好，不是恢复原GRPO或保证所有正确动作概率单调；再排除最终答案 span 只放松该正则，并未移除答案的原policy loss。是否应保护哪些阶段须与tool次数和独立outcome一起验收：稳定训练也可能只学一次搜索，放松答案门又会增加检索费用。作者有限检索QA中有任务反退，旧最佳checkpoint与新训练的数据/turn条件并不全相同，条件化的相似度分析也不证明全参数优化的唯一collapse根因。旧/当前logprob求值、保留人口、span解析、正则强度、全部rollout/检索与质量回归均计费；信号、更新或预算失配时，保原mask/较弱约束与已验训练checkpoint，不由reward上涨或更高熵批准普遍稳定。

检查低方差组时，先数完全同分的组，再把其余组的分差与评分器的复测噪声、标准化分母的稳定项比较。前者用掉了生成预算却没有组内任务梯度；后者即使原始标准差很小，也可能在归一化后强烈放大评分噪声。应同时看实际优势、裁剪后留下的梯度和独立任务表现，再决定是补采还是先修评分。

比较训练配方还要固定计算预算轴，而不只挑一个早期checkpoint的最高分：同一模型、训练人口和评价协议下，可把held-out pass rate对compute拟合为有界饱和曲线，分别估计性能上限、增长速率与中点预算，再用真正延长的run检验外推。[ScaleRL的有限数学推理研究](https://arxiv.org/html/2510.13786v1)中，短预算领先的配方会被后来者超过，组合配方的leave-one-out与原baseline上的单组件效果也不同；拟合上限不是所有任务共有的能力常数。原研究去掉极早训练区间、用同分布验证集拟合并以少量独立run估波动，这些条件不能省略，更不能把验证曲线外推直接当OOD收益。模型、数据、batch和生成上限变化后应重新核曲线，全部rollout、trainer、调参和延长验证都计费；拟合不稳定、预算不足或目标分布改变时，保留实测固定预算对照与多checkpoint比较，不由一条漂亮曲线批准普遍scaling law或长期训练投入。

<!-- source-family:SF-2025-ARXIV-2510-13786 -->

但“熵仍高”也不能证明 policy 仍在响应不同输入。多轮 Agent RL 可能对每个 prompt 生成表面多样的轨迹，
却逐渐收敛到跨输入复用的 reasoning template。训练监控因此要把同一输入内的 variability 与跨输入的
distinguishability 分开：

```text
conditional entropy H(Z|X)
+ input dependence I(X;Z) or a declared proxy
+ prompt-group reward variance
+ held-out task success and coverage
```

真实 mutual information 往往不可解；batch 内 cross-scoring、retrieval accuracy 或 z-score 只是额外 forward
得到的 diagnostic，不是 faithful reasoning 或 correctness 证明。Reward-variance filtering 可以少更新 all-equal
groups，却会把原 objective 改成 filtered objective，并可能偏向 noisy high-variance verifier、永久丢掉已掌握或
极难 prompts。RAGEN-2 的实验性结果支持“健康 entropy 可能漏报 input-agnostic collapse”这一诊断缺口，不支持
固定阈值或把 MI proxy 设成 release gate。可靠控制器还要保留 curriculum/replay 让被过滤任务重新进入，并用
独立 verifier、held-out prompts 与目标分布监控 bias。

Online Agent RL 又把样本生命周期从 batch 扩成持续 feedback stream。User reply、tool result、GUI transition
和 test verdict 到达时间不同，也可能包含隐私或攻击内容；不能因为它们都叫 next state 就直接写入更新：

```text
serving policy version + authorized session state
-> typed feedback and process/outcome judgment
-> quarantine / deduplicate / consent and deletion checks
-> training buffer with policy and environment lineage
-> update, canary and rollback
```

Serving、environment、judge 与 trainer 是四个独立 owner；directive hint 可以构造 teacher signal，evaluative
feedback 可以形成 reward，但二者不能互相冒充事实。异步闭环提高 credit density，却引入 judge error、policy
skew、privacy、poisoning 和跨用户污染。Offline curated RL 在合规、复算和 verifier 稳定性优先时仍是正确旧
分支；在线更新只有在 consent、quarantine、version barrier、delete propagation 与 rollback 都可验证时成立。

## 与 PPO、DPO 的边界

```text
PPO
  learned critic baseline
  on-policy rollouts
  clipped ratio

GRPO
  group-relative baseline
  grouped on-policy rollouts
  clipped ratio

DPO
  offline preference pairs
  no rollout in update loop
  no learned critic
```

GRPO 仍属于 policy optimization，不应因为没有 critic 就被描述成 supervised pair loss。DPO 则不需要从当前 policy 为每个 update 生成一组 responses。

## 本章在知识树中的位置

```text
prompt x
-> G policy rollouts
-> reward / verifier
-> group-relative advantage
-> clipped policy update + reference KL
-> reasoning-oriented checkpoint
```

本章承接第 32 章的 ratio/clipping，先替换 value baseline，再把同一 objective 扩展到有状态 rollout、typed credit、policy freshness 与可恢复 trajectory；第 34 章走另一条离线 preference optimization 路线。第 35 章保存相关训练状态，第 36～41 章只接管 actor update 的分布式执行与 runtime policy。

## 从机制演进到系统设计

GRPO 去掉 critic 后，把主要状态转移到同 prompt rollout group、相对 reward 与 policy freshness。规模扩大时，瓶颈不只在公式：domain curriculum、group straggler、stale rollout、update ratio、reward density 和 supervisory repair 共同决定有效 credit。controller 可以利用 gradient transfer 或运行时风险选择 domain/group，但不能拥有最终 correctness。

这类控制减少无效 rollout 或 critic 状态，却引入更多采样、估计噪声、跨域干扰和 collapse gate。收益必须在相同 rollout/token/optimizer budget 下比较；gradient conflict、verifier drift 或 policy divergence 越界时，应回退 proportional mixture、同步 rollout 或 PPO/SFT 分支。PPO 与 GRPO 是 credit fidelity、variance 和 compute 的条件分支，而不是新旧替代。

## 自检问题

1. GRPO 为什么要求同一 prompt 下生成一组 responses？
2. Group-relative advantage 与 value model advantage 有何不同？
3. 三样本小例子如何得到正、零、负 advantage？
4. 所有 group rewards 相同会发生什么？
5. GRPO 保留了 PPO 的哪些机制？
6. 移除 critic 节省哪些状态，又增加什么成本？
7. Group size 为什么应随任务成功率理解？
8. Verifiable reward 为什么仍可能被 exploit？
9. Policy lag 怎样破坏 grouped rollout 的语义？
10. 为什么不能把所有“GRPO”实现视为同一 objective？
11. Partial rollout 为什么会把 trajectory 变成需要 checkpoint 与恢复的状态？
12. 为什么跨 policy 共享 rollout 时不能丢弃 source policy 与 tokenizer identity？
13. 跨 tokenizer 重算 target log-probability 为什么不等于严格的 token-wise importance correction？
14. Phase-aware RL orchestration 中，compute scheduler 与 fabric controller 为什么需要共享 epoch 和 fallback？
15. 为什么 DAPO 应理解为四个运行失败点的组合修补，而不是 GRPO 的单一标量升级？
16. DAPO 的 token-level reduction 与 Dr. GRPO 的 fixed-budget normalization 为什么不能被视为同一目标？
17. CISPO 与 GSPO 分别改变 clipping 的什么对象和 importance ratio 的什么粒度？

## 小结

GRPO 用同 prompt 多个 responses 的相对 reward 代替 learned critic baseline。它减少 value-model 状态，并保留 clipped policy update 与 reference constraint，适合 reward 可比较、尤其可验证的 rollout 任务。

它没有让 RL 变简单到只剩一个公式。Group variance、rollout generation、reward specification、token credit、policy synchronization 和 implementation variants 共同决定训练是否有效。
从 DAPO 到 Dr. GRPO、CISPO 与 GSPO 的后续分支进一步说明：样本准入、loss reduction、clipping 对象与
ratio 粒度是彼此独立的设计轴，方法名称不能替代 objective 与 artifact contract。

如果问题的主要约束是在线组采样昂贵、而已有可信 chosen/rejected 数据，下一章不再继续细化 rollout 生命周期，而转向离线偏好目标怎样绕过显式 reward-model 与在线采样环。那是监督条件改变后的另一条分支，不是 GRPO 的下一版本。


## Review notes

- `SF-2025-ARXIV-2508-09726` — [Daily 2025-08-15](../../papers/2025/08/15/README.md)（08-14 BJT），[精确 v1](https://arxiv.org/html/2508.09726v1#S3) §§3、5–6、表 1–2；2+2+2=6。仅整组完整采样后筛选、入选响应级奖励重算统计；原奖励含长度因素，保留小组反侧及全部生成费用。 [独立 PRE 与实际 POST 均通过](../../papers/2025/08/_sources/daily-20250815/INDEPENDENT_BOOKS_PRE_20261123.md#实际三处-books-post通过)；未复现。

- `SF-2025-ARXIV-2508-03680` — [Daily 2025-08-07](../../papers/2025/08/07/README.md)，[精确 v1](https://arxiv.org/html/2508.03680v1) §3.1–3.3，2+2+2=6。仅用调用可见输入与样本构造分责；不解释终局奖励的因果归属。 未复现。

- `SF-2026-MINDLAB-ROUTER-REPLAY-R3` — Weekly 2026-W05；作者 01-28 纠错报告的 Experiments／Fixing 与具名 [vLLM #33013](https://github.com/vllm-project/vllm/pull/33013)、[verl #5037](https://github.com/verl-project/verl/pull/5037)。仅采用跨引擎 trace 捕获、逻辑与物理 ID 分离、全局层对应和分派计数；不是原 R3 首发或特定稳定版支持声明。未运行训练或复现，写后复核见对应周报。

- `SF-2026-ARXIV-2609-28385` — [2026-09-25 Daily](../../papers/2026/09/25/README.md) 补窗。[exact v1](https://arxiv.org/html/2609.28385v1) §4.1.1/§4.2、§5 Tables 2–3、App. B/D；2+1+2=5，因明确信用合同缺口定点深入。仅采用组归一前后的排名权限区别与裁剪前 verifier 分量约束，未核代码或复现。独立写前及写后复核通过。

- `SF-2026-ARXIV-2608-13026` — Daily 2026-08-15 补窗 08-14；[exact v1](https://arxiv.org/html/2608.13026v1) Eq. (17)–(25)、Table 1/Figs. 2–3。窄采用前置条件限定阶段比较人口与 action interval 信用；保空/同结果组、训练期特权状态、同 policy、仿真迁移边界。未核代码或实机运行；见[日报证据](../../papers/2026/08/15/README.md#4-证据与知识整合)。

- `SF-2026-ARXIV-2608-09263` — Daily 2026-08-12 补窗 08-11，exact v1。§3.1–3.5、§4、§5、限制；采反馈自指与分数/反馈/更新三分验；局部 gpt-oss-20b 单 seed 反证，不概括所有 OPD。见[日报证据](../../papers/2026/08/12/README.md#4-证据与知识整合)；未核实现或复现，2026-11-21 由父任务独立审阅者实读正文、相邻交接与本注，写后通过。

- `SF-2025-ARXIV-2512-15347`；Daily2025-12-19补Dec18；2+2+2=6，exact-v1§4–6/Eq7–20/T1–6，R45；仅preview→survival→renormalize gap深入。保SD3.5M24A100/G24T10-v48→24→12及Flash、DanceG16T50-v48→32→8/GenEval.719→.726/Pick21.896<21.903/OVF solver未闭；precisionlrupdateCIwallND/全费，未核代码复现；PRE/SAVE/自读/POST按实际。

### 来源审阅记录（含移入的2026-06-21补记）

- `SF-2026-ARXIV-2606-21884` — primary `arXiv:2606.21884v1`；exact-v1 URL=`https://arxiv.org/html/2606.21884v1`；Method=`https://arxiv.org/html/2606.21884v1 — §4 Method: Solver-Grounded Synthetic CoT and the Experiment Ladder`；Evaluation=`https://arxiv.org/html/2606.21884v1 — §5 Results; §6 Anatomy of the Failures`；Non-proof=`https://arxiv.org/html/2606.21884v1 — §8.2 Threats to validity; §10 Limitations`。
- `SF-2026-ARXIV-2606-22043` — primary `arXiv:2606.22043v1`；exact-v1 URL=`https://arxiv.org/html/2606.22043v1`；Method=`https://arxiv.org/html/2606.22043v1 — §2 Setup — Task and model; Visual-hacking diagnostic (VHS); Held-out OOD evaluation; Trajectory fleet`；Evaluation=`https://arxiv.org/html/2606.22043v1 — §3 Onset is real and seed-robust; §4 Reward strength: a monotone dose–response with formation–reversal asymmetry; §5 A critical intervention window; §6 What changes inside: representation probe; Appendix A Reproducibility and diagnostic details`；Non-proof=`https://arxiv.org/html/2606.22043v1 — §8 Discussion and limitations — Limitations`。
- `SF-2026-ARXIV-2606-22164` — primary `arXiv:2606.22164v1`；exact-v1 URL=`https://arxiv.org/html/2606.22164v1`；Method=`https://arxiv.org/html/2606.22164v1 — §2 Preliminaries; §3 The Signal Dilution Problem`；Evaluation=`https://arxiv.org/html/2606.22164v1 — §4 Experimental Setup; §5 Results`；Non-proof=`https://arxiv.org/html/2606.22164v1 — §7 Discussion; Appendix A assumptions; Appendix B Diluted Doors`。

- `SF-2025-ARXIV-2507-04632` — Tesla，Daily2025-07-09窗July8，2+2+2=6；same soleR65标准/Thm3.1边界实际复用，writer Ch33课程/PCGRPO与Ch27difficulty现段比较，仅perprompt Beta回写→下一rollout采样gap深入。保slowdrift/finitek、format.1不等binary、8A100/H100/多规模RLVR、7B62.20低DS62.42、737k/2933krollout分母及prior/全费；不采任意非平稳校准/免费全池预评，未核源码复现。PRE/SAVE/完整自读/同sole实际POST以后到事实。

- `SF-2025-ARXIV-2512-14944`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1§3–5/B/D必要，writer§27标准与真实清洗反证。Ch33仅difficultyproxy×组更新权重gap，Ch66仅保留precision-v-删除FOR/独立校准gap；保FOR.63/.37/.59、高precision非删除真值、100例grid选阈/10–15非专家、T3/S3列差异、BF16/8A10080G/G8训练配置及跨任务反退/全费，CI/全生命周期未披，不授推理忠实/净速/无噪benchmark；未核代码像素复现，PRE/SAVE/自读/POST按本日实际。两owner各只自身机制，不互抄推导。

- `SF-2025-ARXIV-2512-15274`：Daily2025-12-19补Dec18；PPPO exact-v1 §3/4、Eq2、主要表及prefix/continuation消融，2+1+2=5，标准六要素足够后仅此prefix未来观察/更新支持域差额局部深入。保Qwen3-thinking1.7/4/8B、DAPO-Math17K、max10240、avg@32，8原回答＋每prefix8续写非64同compute、全长loss分母、eta验证调度、G sweep四次训练均值/方差、AMC反退与全部成本；硬件/precision/完整墙钟ND，未核实现/复现。PRE/SAVE/POST仅按本日实际记录，不预日级完成。


- `SF-2025-ARXIV-2512-09756` — Daily2025-12-12补Dec11；2+2+2=6/R12，R36 exact-v1标准必要。唯一Ch33残差权重/pivot-vLIS相容选择/信用支持gap局部深化；保15onpolicy+1GPT4o offpolicy thought、三模型/两benchmark/judge共享、对角Gram/小beta条件与TC反退/全费，不授严格全域增益或人类价值。未核代码复现，完整PRE/SAVE/selfread/sole POST据本日真实层。
- `SF-2025-ARXIV-2512-04220` — Daily2025-12-06补Dec05；[exact-v1](https://arxiv.org/html/2512.04220v1) §3–7/式1–9/T1–2及A/A.1/B.1–3必要深入，2+2+3=7。仅非负A人口×response下降门×下降token penalty，保conditioning/answer-mask/旧baseline不同人口与反退/全费；不采唯一collapse因果/普遍稳定或原GRPO等价。未核全图/代码/复现，PRE/SAVE/自读/actualPOST据本日真实后到层，不预DAY。

- `SF-2026-ARXIV-2607-10481` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §3–5/A2/Limitations标准必要及conditional-anchor/mixture-ratio差额深入。保Var(on)>0/ref-pass选样、ideal mixture-v-batch、clip非hard界/reset锚点、AIME24选点及QAE general/pass16反退、125%仅采样估算与全拒绝/重载费；不授无偏/最优收敛/通用无遗忘。未核代码/复现；实际PRE/SAVE/selfread/sole POST以后到canonical计。

- SF-2025-ARXIV-2511-23002 — Daily2025-12-02补Dec1；2+2+2=6，R134 exact-v1必要标准，仅editor/eval两loop测量支持-v-SLM梯度span/自产reflectiontarget gap深入。保shared参数非隔离、humanverifiedscore/teacher特权、winrate非真值、staticjudge共变与有限4step/反退/全部费用；不补Eq2精确PG配方、不采无外评/无hack，未核图像素代码复现。PRE/SAVE/POST据实际。
- SF-2025-ARXIV-2511-23031 — Daily2025-12-02补Dec1；2+2+2=6，writer§96 exact-v1必要Source待same sole实核，完整PRE仅adv正负条件视觉step倍率-v-text原adv gap深入。保额外bbox/teacher支持、IoU训练-v-coverage评价/F1非joint、8K/16rollouts/全部费用与反退，不授真因果/faithfulness/精确未闭recipe，未核图像素代码复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-17405 — Daily2025-11-25补Nov24；2+2+2=6，R46 exact-v1必要复用，仅MCQ按answer类型改写/typed reward支持差额深入。保48.9/44.1%直接可去选项人口、600response混合judge/MMMU反侧、Qwen2.5VL3-7B/VeRL-GRPO无KL≤10epoch/rollout8、训练与MCQ退步/全费；HWprecisionCI ND，未核数据/实现，不授完全保义/纯reasoning或总墙钟节省。完整PRE/POST仅本日实际层。

- SF-2025-ARXIV-2511-17473 — Daily2025-11-25补Nov24；exact-v1 §4–5/必要表与反侧，2+1+2=5，仅参考重建reward→outcome-only阶段支持域差额深入。每run一种任务，entity/text及position不是数学真值；保o3-mini/R1-0528教师、20k/5k与8A100/A800/64sample-temp.6-topP.95-4096、Qwen AIME24 P@5/8反退及全费。未核实现/复现，不授过程正确或等总预算；实际PRE/POST依本日两文件。

- `SF-2026-ARXIV-2607-04713` — Daily07-08补Jul07，[exact-v1](https://arxiv.org/html/2607.04713v1#S4) §4.2/5.1–5.4/A/B/F，2+2+2=6；仅dense-trained proposal/outcome learner分责，保prioritized replay非无偏、borrowed clipping/双policy全费与dense-only反侧。root实际必要/owner/完整PRE已通过，授权局部保存，实际POST以后到记录为准；未核代码或复现。

- `SF-2025-ARXIV-2511-15661` — Socrates，Daily2025-11-21补Nov20；§274/R260事前2+2+2=6，§278 exact-v1 S2–3/S5–6/式1–10/Alg1/T1–4及真实Sx2标准必要，原v1 PDF13页仅p5实际文字/像素核T1。仅两份角色的Q难度/重复reward→冻结筛选银标→S组更新原consumer gap深入；保同源非truth/ReLU与组统计、Avg口径/七指标/多轮和humanGRPO反侧、judge估计/配置未闭与全费，不采自举总优/完整recipe/持续自改进。未核全像素/其它附件/代码或复现，真实PRE/SAVE/fullselfread/same sole actualPOST以后到为准。

- `SF-2025-ARXIV-2511-15266` — Socrates，Daily2025-11-21补Nov20；§200事前2+1+2=5，exact-v1 Sx3–6/式1–8/T1–7及captions标准必要，PDF9页只heading导航未获所指A–D，§206；仅format+执行gate×对象Hungarian匹配归一到组更新的实际消费者gap深入。保对象/权重/空域未闭、式7-v-T6独立E与T4caption/正文课程不齐、split父图未绑定、分项/跨任务反侧和全部生成标注SFT/RL/执行费。不采完整GRPOrecipe、sandbox安全/通用SOTA或净速；未核全部像素/缺附录/源码或执行生成程序，完整PRE/SAVE/fullselfread/same sole实际POST仅后到真实层，不预I/DAY。

- `SF-2025-ARXIV-2511-15208` — Socrates，Daily2025-11-21补Nov20；§200事前2+2+2=6，exact-v1 S2.1/2.2/3.2/4–7/Eq1–4/Alg1/T1与Fig3完整原PNG必要，§201/202；仅batch RoEC时序split+inverseCM补齐→mask区间重估的真实消费gap深入。保entropy0变化不等KL0反例、batch相消/tie、选择改变权重/无uniform等价保证、fallback非质量下界、外部原表非重训及Countdown图-v-Math500文字冲突与全rollout重估费用。不采统一收益/精确recipe/零compute；未读源码/全部图像或复现，PRE/SAVE/fullselfread/same sole实际POST仅本日真实层，不预I/DAY。

- `SF-2025-ARXIV-2511-14846` — Daily2025-11-21补Nov20；exact-v1 S3–6/Limitations与A.1/A.2/A.4/A.5，2+2+2=6，仅成功代码参照→失败终轮shaping→逐turn折扣/异history同j组GN→actorloss消费gap深入。保空正集/变长轮/std未闭不补全recipe、sim非真值、gamma1非去turnreward、限定整数题/30-v40step、组件/更多turn反退和全部teacher/embedding/工具训练费。具名b2例不可能不泛化全表无效，不授无偏信用或净SLO；未核全case/图像素/源码或复现，PRE/SAVE/fullselfread/same sole actualPOST只以后到本日实际层。

- `SF-2025-ARXIV-2511-15248` — Socrates，Daily2025-11-21补Nov20；事前2+1+2=5，exact-v1 §3–6/A.1–4/B/C、D.2与Fig8真实代码像素，current f1ff7f0核心/actor/launcher直接消费者补核；仅PI历史/时钟/限幅与baseclip外额外loss gap深入。保符号/理论条件与空mask、current异归一非2025执行证明、microbatch积分/无antiwindup未授全恢复、手设target/任务反退及全费；不采正负样本必定熵方向、P/PI全收敛/optimal RL或净省。未核全D/E、其它图像素、完整worker/训练或复现；保存/重置/同步是设计义务非作者已实现保证。完整PRE/SAVE/fullselfread/同sole actualPOST只以后到真实层计，不预I/DAY。

- `SF-2026-ARXIV-2606-31575` — Daily2026-07-02补Jul01；exact-v1 §3/4.1–4.3/5，2+2+2=6；只H>0 RSI区间与selected-count归一控制，保局部selected-logit非全梯度、H0不采用/空mask0、三规模b/avg32/主AIME小增及全费，不授因果token/无偏/稳定。writer必要/root R29及完整PRE已核；SAVE/selfread/POST依本日actual层，未跑训练。

- `SF-2025-ARXIV-2511-15694` — Socrates，Daily2025-11-21补Nov20；exact-v1 §2–4/T1–2及captions必要，2+1+2=5，仅高精度RL→同checkpoint PTQ-v-RL中STE/QLoRA的阶段/变量分责gap深入。保INT8 attention权重非activation、NF4 r8/alpha16与lr1e-4/1e-6共变、.6/8B反侧、reward非量化误差、512/1024训练评价同改及model-size非全memory/费用；不采一般QAT伤RL、唯一shock因果/提前QAT修复或无损4bit。HW/完整数值路径/seedCI未披露，未看曲线像素/核源码或复现；完整PRE/窄SAVE/fullselfread/sole实际POST以后到真实层，不预DAY。

- `SF-2025-ARXIV-2511-14258` — Cicero，Daily2025-11-20补Nov19BJT；Entropy-Guided旧NARROW题摘/P与R6联合日界复用，writer§271首次必要前2+1+2=5→§272 S3.1–4→§274分调用S4.1–4/S5/原PDFp6 Fig3五panel，sole R454–455仅MI/更新消费者与T1/T2/Fig3反侧独核由writer消费，仅L截断/positive-only absolute+exp长短权→全样本relative探索完整训练接口gap深入。保MI条件反写/跨重训分布不能套同joint，magnitude相关.87无sign/词云非长链因果，β>0/r∈(0,1)/合法样本/σ非退化是采用前提非原已验。DeepScaleR-Preview/R1DistillQwen1.5B-7B/六math/Pass1+含think长度，LC4096-v8192四域更准更长，7B AIME/Minerva/MATH/Olymp反退，EE*+400steps三域更准更长；LAcc为Acc sqrt(1−L/Lbase)定义域非wall。原称appendix但所取v1HTML/10页PDF未取得细配，r/β/阶段/完整reward/temperature/LR-B/HWprecision/seedCI/fullwall ND，打印sequence比值不补tokenclipping/KL/σ0/截断终答配方。全部rollout/废样本/验证/两stage/选参与独立质量-净费回归费保，未全图/个案/后版/代码或新训练。完整PRE/SAVE/fullselfread/sole实际POST只后到真实层，不预签。

- `SF-2025-ARXIV-2511-15256` — Daily2025-11-21补Nov20；exact-v1 §3–5/Alg1/T1–6及PDFp3 Fig1真实像素，2+1+2=5，class枚举/old概率与label消费的Ch33具体gap深入。HTML/PDF Eq1缺失以Fig1可见完整surrogate限定，保等权枚举非原采样测度、beta0/epochold/标签权限、Eq5未采用分支算术问题、kNN/reward反退与全费，不补完整数值recipe/无偏PG或embedding均匀保证。未核源码/全曲线像素或复现；完整PRE/SAVE/fullselfread/sole actualPOST仅本日后到真实层，不预DAY。

- `SF-2026-ARXIV-2606-28707` — Daily2026-07-01遗漏补Jun30；[exact-v1](https://arxiv.org/html/2606.28707v1) §3–4/混合矩与pre-update流程/first-seen/naive w=.5及逐任务反侧。2+1+2=5标准；具体cluster-history中心与尺度缺口必要域深入，root R9实际Source/owner/PRE通过，作者真存两段并自读；实际POST待sole reader。保SEM proxy/历史漂移、非零分母非非零分子或无偏、coldstart回退与全编码/驻留/rollout费用；未核artifact/复现，不授全任务稳定或答案正确。

- `SF-2026-ARXIV-2606-26872` — Daily2026-06-27补Jun26；[exact-v1](https://arxiv.org/html/2606.26872v1)。原2+2+2=6；readerB B45 sole标准必要§3–4/直接A支持反侧，writer只semantic-group/localadv→region-geomean→外面积三量尺consumer差额深入并亲读GSPO内外权重/Tokenratio混合完整邻接。保area+τ平滑、nonjointIS/非causal、sharedPQ/overlap/fallback、V2反退/非factorial/clip印式与全费；完整稿范围通过，actualPOST以后到；未核代码/复现。

- `SF-2025-ARXIV-2511-10395` — Daily2025-11-15补Nov14；sole R38首次exact-v1 §3–8/直接context与消融必要由writer消费，2+2+2=6，仅经验条件采样-v-剥条件训练/选择性clip consumer差额深入。保offpolicy/终局输入judge非独立、归一/BAD不齐、8A100与外部judges/pp/@8及跨域反退和全费；不采完整无偏recipe、自主真值、永久内化或部署安全，未核代码/复现。实际PRE/SAVE/POST只据本日canonical与same sole实际层。

- `SF-2025-ARXIV-2511-10279` — Daily2025-11-15补Nov14；exact-v1 §3/Alg1/§4–5/T2–3/App10必要，2+2+2=6，parentchildren局部组＋全失败题teacherSFT分流gap深入。保MCTS后代Q非步骤真值、filter/变换非无偏方差保证、PRM全树/成功树记载未闭不照录recipe、LoRA/4A100/3+7epoch与反退/全费，不采免费或所有域稳定；未核实现/复现。实际PRE/SAVE/POST见本日canonical及sole review。

- `SF-2025-ARXIV-2511-09222` — Daily2025-11-14补Nov13；exact-v1§2/4–6/T1/B/F/G，2+2+2=6，R30首次必要/全部相关理论反侧消费，五policy+一gold组人口差额深入。保Lemma3负A分支反例/G1非SFT/同奖gold不必正A、0.6/1.7/3B合成图、8H100/verl/FSDP/约6000GPUh与GraphLA/LI反退及全费；不采无偏/普遍honesty/不overfit，precision未披，未核代码/复现。完整PRE/精确位/SAVE/fullselfread/sole实际POST仅后到事实。

- `SF-2025-ARXIV-2511-09478` — Daily2025-11-14补Nov13；exact-v1§3–5/T1–7/A1–2，2+2+2=6，R15首次必要消费，bucket competence/revisit与同奖KL/reference差额深入。保5coarse/N100细估、Eq8范围guard未明、format64steps、fully-noKL及Re反退、VL/Math baseline budget不同与全费；hardware/precision未披，不采确定recipe、同费单因果/无忘。未核代码/复现；PRE/root窄位/SAVE/fullselfread/sole实际POST仅后到层。

- `SF-2025-ARXIV-2511-09158` — Daily2025-11-14补Nov13；exact-v1§3–4.3/T1/AppC–E必要，2+1+2=5，correctness-gated learnedconciseness及理论反例深入。保72B→3B制备、组系数/退火、coldstartSFT、MATH/Olympiad反退与全费，不采正系数降方差/更快收敛或普遍稳定，未核代码/复现。reader R12首次必要；PRE/SAVE/fullselfread/solePOST按本日真实层。

- `SF-2025-ARXIV-2511-04800` — Daily2025-11-11补Nov10；[ERPO exact-v1](https://arxiv.org/html/2511.04800v1)§4.1–4.2/Eq6–8/Alg1、§5/T1–4/A/B必要，2+2+2=6，仅历史all-correct累计控制下一次有限升温；RA另责、不reset/非全错救回、behavior law/分项反退/RA7B长度预算及全费边界保留。未核代码或复现；真实PRE/SAVE/selfread/同solePOST以本日canonical实际记录为准，不预日级。

- `SF-2026-ARXIV-2611-04887` — Daily2026-11-05窗Nov04，[exact-v1](https://arxiv.org/html/2611.04887v1)，2+2+2=6。首次必要复用REVIEW_SLICE S8，nov05_independent_slice S11唯一actualowner/完整PRE通过后窄SAVE；仅sequence tail-proxy admission保原组统计/G与独立channel保护的engine身份。保38–68%retained人口/非无偏、normal不饱和/variance松弛层界条件、PC-only反侧、120B仅性能/SKU-seed ND、fixedtrajectory与quality不同口径及全费。未核代码复现，本人自读与sole actualPOST按后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2606-25852` — Daily2026-06-26补Jun25；SCPO [exact-v1](https://arxiv.org/html/2606.25852v1) §3–4/Tables1–2/Limitations、AppA.2–6/B.1–3/C.5实际必要，2+1+2=5。仅成功slot单用bonus与episode/group分责，保length-balanced顺序、归一peers、全失败/semantic非causal、引用基线/反退与全部费用；四A80080G中ALFWorld1.5B的29.3s/约10.4%及峰值33.5→35.2GB不外推其它设置。未核代码或复现；root实际owner与完整稿PRE通过后，jun26_source_b仅按窄授权保存并自读，实际POST待root，不预整日完成。

- `SF-2026-ARXIV-2611-02609` — nov04_admission_calibration，Daily2026-11-04窗Nov03；[exact-v1](https://arxiv.org/html/2611.02609v1) §2–4核心/§5匹配控制与直接反侧、§6–7限制、A Prop1–3必要推导/B估计界证明/E配置与reward wiring，3+1+2=6。仅线性标准化分支正配置可变负原reward的条件与偏好检查，不作为前述CDF非线性目标全局等价或新优化器推荐；保固定统计/sequence-score、未截谱SPD双reward条件与实际截谱权重分责、估计界/EMA理想假设、guard未测、K≥3白化-v-batchnorm未隔离、训练reward-v-heldout反侧与120+40GPUh全费，未做安全reward实验。未核全D逐seed表/图、代码或复现；root实际owner/收窄PRE后本人仅授位真实SAVE，完整修改段/直接两肩/本人注自读及限定diffcheck，实际POST待root，不预I。

- `SF-2026-ARXIV-2611-02672` — nov04_admission_calibration，Daily2026-11-04窗Nov03；[exact-v1](https://arxiv.org/html/2611.02672v1) §3–6/Limit、AppC计时与AppD训练必要，2+1+2=5。仅selfsample答案复制可同时满足依赖与gold终局奖励的具体反例，refine既有PACR而不另造四reward recipe；保局部敏感不等步骤有效/因果、decomposition及部分原任务退步、主设置two-run均值与Limit每配置one-run矛盾、precision未披和全部费用。未核全提示/图/附录geometry证明、代码或复现；root实际owner与两句refine PRE通过后，本人仅授位真实SAVE，完整新增所在旧段/DRER/CRoS两肩及本注自读、限定diffcheck；实际POST待root，不预I。

- `SF-2026-ARXIV-2611-03146` — nov04_admission_calibration，Daily2026-11-04窗Nov03，2+1+3=6。本人首次必要exact-v1 §3–6/limits、A/B二值与C必要推导、F ties/G归一反侧、H/I/J配置预算与endpoint、K有限bank误差及L matched-PKPO必要域，slice24-03146原件；仅采用ideal optimum下target-k与在线候选数/前置校准分责。保reference support/共享参数与有限训练边界、bank固定误差与DPO cap、连续win-rate代理/ties非raw-max精确、二值组归一抵消、pass1反退及全部费用。未全D/F/K证明或图，未核代码或复现。root完整PRE并授本窄位后本人实际SAVE，完整新增/两肩/本人注自读；实际POST待root，不预授I或全日完成。


- `SF-2026-ARXIV-2610-41949` — Daily2026-11-03，2+2+3=7；exact-v1必要Source/R111 actualgap已独核，仅本日具名最小机制/条件，按root原精确双锚与段数SAVE+本人note；完整新增/直接双肩/本注自读后送唯一actualPOST。保直接反侧与全费，未核代码/复现。


- `SF-2026-ARXIV-2610-40799` — Daily2026-11-03，2+2+2=6；exact-v1必要Source/R104 actualgap已独核，仅training-only physicalcritic同request-index与上一round时钟，两段+本人note，保直接反侧/全费。root原双锚SAVE，完整自读后送唯一actualPOST，未核代码/复现。

- `SF-2026-ARXIV-2610-41143` — Daily2026-11-03，2+2+2=6；exact-v1必要Source/R104 actualgap已独核，仅三contrast routecredit与execution组人口分责，两段+本人note，保直接反侧/全费。root原双锚SAVE，完整自读后送唯一actualPOST，未核代码/复现。


- `SF-2026-ARXIV-2610-40945` — Daily2026-11-03，3+2+3=8；exact-v1必要Source及R77 actualowner独核；仅q/trainerold/current与lagclip-qcenter，保tail/prefix/continuation剩余项与额外旧forward与全费用。root原双锚≤2段+本人note后SAVE，完整自读/唯一actualPOST以后到事实；未核代码/复现。

- `SF-2026-ARXIV-2611-03627` — Daily2026-11-04窗Nov03；[exact-v1](https://arxiv.org/html/2611.03627v1) §3–5/6.2–3/A3–4/B1/B2.1/B2.3–4/H必要，2+1+2=5。只采可信outcome/ID已见策略不保OOD的局部反侧，保单底座/合成task/三run与judge人口、3:1执行退、math反侧及全费，不采所有OOD基本能力已具备或普适bits/token精确credit。未核代码/复现；root R18必要/actualowner窄授后真实SAVE，写后独核以本日REVIEW为准，不预DAY。

- `SF-2026-ARXIV-2610-41697` — Daily2026-11-03窗Nov2；[exact-v1](https://arxiv.org/pdf/2610.41697v1)必要核心/评价/直接反侧详本日canonical E2D。sole reader R15/R16 Source与R35 actualowner通过，root按B2D双锚仅授本两段及本人note。只采已核最小接口/边界，保直接反侧与完整费用，不授理论/性能/生产保证；未核代码或复现。actualPOST待本日REVIEW，不预DAY。

- `SF-2026-ARXIV-2610-38851` — Daily2026-10-31/Oct30，2+1+2=5；root R41实际读exact-v1采用核心/评价/关键反侧与当窗公开/notice，作者复用有效必要，当前完整actualowner/双侧已亲读，只所报缺口深入。正文保人口/未证项、全部成本与旧分支，不授通用安全/质量/SLO，未核代码/复现。root精确窄授后真实SAVE，作者完整新增/直接双侧/本人note自读后交一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-40926` — Daily2026-11-03窗Nov2；[exact-v1](https://arxiv.org/html/2610.40926v1)必要核心/评价/直接反侧，2+1+2=5，具体差额加深。sole reader R11 Source/R17 actualowner通过，root仅授指定双锚两段及本注。只采效力gate+线性intent消除后novelty，保重叠人口、代理与全费；无payload；未核代码或复现，实际POST另据本日REVIEW，不预DAY。

- `SF-2026-ARXIV-2610-42054` — Daily2026-11-03；exact-v1 §3/4/6/7/Limitations，2+1+2=5，奖励混杂与安全反侧深入。只采内容保留乱序和 correct-group 排名接口；保语义非保持、judge proxy、sycophancy/refusal 反侧与全费。未核实现或复现；Source/owner 已独立复核，实际写后验收见本日 REVIEW。
- `SF-2026-ARXIV-2610-41073` — Daily2026-11-03；exact-v1 §3–7/9，3+2+3=8。只采共同舍入掩 master lag、unbiased export + served loss 两部件与显式 EMA 分责；保非线性 policy、activation recomputation、稀疏同步/残差费用及小模型/单实现边界。未核实现或复现；Source/owner 已独立复核，实际写后验收见本日 REVIEW。

- `SF-2025-ARXIV-2510-24592`，Daily2025-10-30补Oct29，2+2+2=6具体gap深入；exact-v1 §3–4/AppA/B必要R184。仅异质statement/critique奖→逐次clip未来return→同题全迭代位置归一/分段消费，保gamma1饱和/长轨迹人口/共享参数与未闭recipe。v1 32B17.2pp/8B14.8pp不借v3 22.6，evalQwen82.9/训练Critic79.1不借Gemini85.8；temp.6/topP.95不称deterministic。保Putnam32B57<8B57.3、去aux两集相同、原statement-v-生成输出错分与全费；未核全部859/源码/复现，完整PRE/SAVE/自读/唯一POST据实际后到层。

- `SF-2025-ARXIV-2510-26374` — Daily2025-11-01补Oct31；B68必要与Halley R104 exact-v1 §3–4/B3–4/D1–2/E1/E3/F1–3及作者所指zip两selector/estimator文件实际首核复用，2+1+2=5，仅reference插值伪计数/真实覆盖/跨轮折旧持续选题接口深入。保v1最高abs与当前代码负abs/折旧文字反向、Prop2一般liminf错/D2仅区间、有限rollout非truth与伪量非独立观测、TTBstep非净时/反退及离线全费；不证历史同hash或已复现，不授完整recipe/校准/普遍效率，PRE/SAVE/自读/actualPOST仅实际后到层。

- `SF-2025-ARXIV-2510-26270` — Daily2025-11-01补Oct31；exact-v1 §3–4/Eq1–15/Alg1/T1–4/A/C/D/T6，2+1+2=5，累计topology-v-训练return/horizon具体差额深入。保POMDP历史/跨任务、相似图key-v-精确局部key、正centrality非potential/clip非PPO收敛、singleton方差/更新频率与critic桥未闭、分项反退和20–30%每步额外费及全费；不采一般guarantee/唯一因果/净速。currentv2不回填；未核完整B/E/图像素/代码/复现，PRE/SAVE/actualPOST仅按本日实际层。

- `SF-2025-ARXIV-2510-24694`，Daily2025-10-30补Oct29，2+1+2=5；exact-v1 §2–4/6/AppA–C及D具名案例，R71必要；仅合成lineage实体代理的整rollout消费分责，保非step credit/全错等覆盖零信号、alias/枚举/过长归一人口、α与域切片反退及全费用，不采实体gold/防hack/完整onpolicy或免费；未核全轨迹图像素/代码/复现，currentv2不倒填。完整PRE/实际SAVE/自读/唯一POST只本日后到层。

- `SF-2026-ARXIV-2610-36849` — Daily2026-10-29，2+2+2=6；复用root R60首次必要，作者仅核§3.2–3.3及Ch33 S2L/OGER、Ch32producer与prefixratio完整actualowner。主LG Oct28new1461+唯一v1/无notice；fixedprefix/support内ratio精确不等原onpolicy无偏，verifier通过才替换，保逐步KL累积/8Bpass16平/四H20额外墙钟全费。root授OGER后两段+本注，SAVE/自读待actualPOST；未核实现/复现。 后到行政同步：root R63 实际POST现已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2026-ARXIV-2610-37429` — Daily2026-10-29，2+1+2=5，R48首次必要复用，作者核§5.2采用域与rolloutadmission/queryrecycling/19750实际owner及完整肩部自读。主LG Oct28new1414+唯一v1/22pages Comments无notice；Beta1,1局部表最优限proxy，保G改变人口/U1测试选择/CPU指数表费与同rollout非全费。root授两段+本注，已SAVE/全自读待actualPOST；未核实现/复现。 root R55实际完整新增/双侧/本人注POST通过，原待核仅历史过程；窄位已释放。

- `SF-2025-ARXIV-2510-23868` — Russell，Daily2025-10-30补Oct29；[exact-v1](https://arxiv.org/html/2510.23868v1) §3–4/式12/Alg1，2+1+2=5，仅双组标准化reward-matching接口。保zero-sigma、theta/采样梯度非凸、beta/长度与超参不齐、当前v5新理论不倒用及全费；未核代码/复现。Hypatia R19必要/R25修正位完整PRE通过，root已协调baseline完整句后两段+本人注；作者真实SAVE/完整自读后，R38实际完整新增/直接两侧/本人注POST通过，本指定窄位生效释放，不授DAY。

- `SF-2026-ARXIV-2610-37553` — Daily2026-10-29，3+1+2=6设计反证深入；[exact-v1](https://arxiv.org/html/2610.37553v1) §3/4.1–4.6/6/7/A2/A3/A6/A7/B1–2；保smallstep/fixedkernel/meanfield、initialG0反例与uniform-only remedy/全费。root R22必要及R25 actualowner/完整PRE通过，R27实际完整新增/双侧/本人注POST通过；未核代码/复现或pretrainedLM。
- `SF-2026-ARXIV-2610-36437` — Daily2026-10-29，3+1+2=6；精确v1首次必要R36复用，作者核§4/5采用域及原标准化/13651/TTRV actualowner和完整邻接。主CL Oct28new640+唯一v1/当前无notice；分量标准化翻序与order/ceiling投影，保positiveweight/全部其他分量被gate前提、投影不再标准化、A历史2SE非校准/反侧及全费。root授TTRV后两段+本注，已保存全自读，待一次actualPOST；未核实现/复现，不授policy/真实correctness保证。 root R43实际完整新增/双侧/本人注POST通过，原待核仅历史过程；窄位已释放。

- `SF-2025-ARXIV-2510-26788` — Daily2025-11-01补Oct31；exact-v1 §2–6/T1–3/F1–6文字/A.1–A.2/B，3+2+2=7。只采uniform FP16的range–resolution替代分支及概率/质量双验，不采完全消除、唯一根因或普遍稳定；保静态AIME反退、BF16train+FP32infer可稳但费、FP16spikes/overflow、筛题人口/bug与framework混杂、14B型号矛盾/seed未披露及全部成本。未核代码/图像素或复现；必要/PRE/实际SAVE与POST仅按本日canonical及唯一reader实际记录，不预授完成。

- `SF-2026-ARXIV-2610-37609` — Daily2026-10-29；[exact-v1](https://arxiv.org/html/2610.37609v1) §2.1–2.4/3.1/3.3.2/3.4，2+2+2=6，采用接口深入。采用concrete/cross-environment双图历史传播与coverage–variance分责，保有限pool/verifier/前置费用/用户模拟器及七步代理边界，未核实现或复现。root必要层、actualowner/PRE及R9实际正文/完整两侧/本人注POST均通过。

- `SF-2026-ARXIV-2606-26997` — Jun27补Jun26同ID gap恢复；旧Daily2026-06-26原2+2+2=6，保原日期/评分，不重计新family。[RolloutPipe exact-v1](https://arxiv.org/html/2606.26997v1) §2–5/Algorithm1/§6–7必要。仅materialized完整组/U逻辑更新/固定actor与轮末publish分责、frontier supply；保顺序变化/未证相同收敛、等待口径差和全费，不采never-stale或任意异步等价，未核artifact或复现。

- `SF-2026-ARXIV-2606-25178`：Daily 2026-06-26 补 Jun25；v1 §2.3/3/4.1–2/6，2+1+2=5。gradient proxy 采样非真实迁移/optimizer 改写；保 state 陈旧、warm-up/explore/scale、分域反侧及全部费用，未核代码或复现。root R8 首次必要 Source/owner/PRE 通过，实际 POST 待核。
- `SF-2026-ARXIV-2606-25556`：Daily 2026-06-26 补 Jun25；v1 §3/4/T1–4/5，2+1+2=5。group identity 与 action peers 分责；保 hidden proxy、fallback、额外 forward、val peak/异 budget 及 text/discrete 限制；未核代码或复现。root R8 首次必要 Source/owner/PRE 通过，实际 POST 待核。

- `SF-2026-ARXIV-2606-22570` — Jun24补Jun23；exact-v1 §3–5/AppN及root必要§2/C.1，2+1+2=5。原同ID绑定正文已定点纠为clip保留人口/符号/off-policy分责与分bin经验设计，不重复计新I；不采用未充分成立的精确渐近等号/普遍单调，保token-level与Qwen范围及全费。root R6实际owner/PRE通过，窄替换已保存，actual POST另记，不预DAY；未核代码/复现。

- `SF-2026-ARXIV-2606-20068` — Jun20补Jun19，原2+2+2=6，exact-v1 §4–5/B必要与具体process-oracle gap深入；只局部elaboration/完整outcome分责、first-tactic-token额外信用和超时人口。保位置/penalty对照、ProofNet反退及全费，不采完整Appendix J理论/无偏稳定或单样本优势，未核代码/复现；实际SAVE/POST尚待后到。

- `SF-2025-ARXIV-2510-22543` - Daily2025-10-29补Oct28；[exact-v1](https://arxiv.org/html/2510.22543v1)，必要方法/支持/直接反侧见本日EVIDENCE或sole reader记录。已选reward正文中Video-VER之后、正负advantage clipping之前；先改变reward人口再解释更新路径，不章末追加，不采用first-error为内部真值。 未核实现或复现；PRE/真实SAVE/自读/actualPOST仅本日canonical后到记录，不由本注预签。

- `SF-2026-ARXIV-2606-19771`，Jun20补Jun19；消费sole§98唯一exact-v1必要，2+1+2=5，作者独核A3.1–2/4具名反例与β≤pmax、actualCh33 FlowTracer前链/冻结RM方向两后肩及Ch34归约交接已读，仅group不同prefix JSselector-v-分母资格深入。中心critical/advantage稳定桥不采用，保独立Eq6与有限实验/负侧及全部词表/反传费；未核实现/复现，不授90%净省，PRE/SAVE/selfread/actualPOST仅本日实际层。

- `SF-2026-ARXIV-2606-19750`，Jun20补Jun19；消费sole§90唯一exact-v1必要，2+1+2=5，actualCh33零方差/过滤/activepool完整前链、teacheraugmentation后肩及Ch27/66人口权限交接已读，仅层级共享采样状态/三种效用与target权限差额深入。保heuristicbelief/80%饱和、ID与重建反退、共同warmup和全部费，不授Bayes校准/最优curriculum，未核实现/复现；PRE/SAVE/selfread/actualPOST仅本日实际层。

本人注：`SF-2025-ARXIV-2510-18383` — Locke，Daily2025-10-23补Oct22；exact-v1 §3.3/4.1/5.2/限制必要，2+1+2=5，仅工具集合而非全trace与答案/执行三reward权限差额深入。保v1 strict集合/后版不可倒填、teacher/gold来源、执行非语义安全、OOD反退和全部调用/训练费；未核实现/复现。整体PRE/SAVE/全自读/sole actualPOST仅本日实际层。

- `SF-2025-ARXIV-2510-12979` — Banach，Daily2025-10-17补Oct16；Hegel R13 exact-v1 S3–4唯一必要复用，2+2+2=6，仅detached entropy token项与maxreward/调用下界内效率rollout重权差额深入。保clip符号资格、format覆盖correctness/早跃升主格式、Qwen2.5-7B/64×8/48steps/3072样本、训练Qwenjudge与评价4o分责/七QA异retriever与预算混杂；不采全附录/规划唯一因果/无偏安全或实现复现，完整PRE/SAVE/自读/solePOST按canonical。

- `SF-2025-ARXIV-2510-13312` — Banach，Daily2025-10-17补Oct16；writer exact-v1 §3–5/T2–4及Hegel R27必要采用域复用，2+2+2=6，仅reference-query wordF1/当前turn终轨迹的监督权限差额深入。保human/GPTrewrite训练特权、max匹配非真实意图/每search credit、Qwen3/7B/4H100/E5base/top3/≤2calls/500steps、MD2Dial与7B FaithDial反退、五集分训/OOD与全费；不采reasoninglength规划因果/未披露净时延或实现复现，完整PRE/SAVE/自读/solePOST按canonical。

- `SF-2025-ARXIV-2510-13651` — Daily2025-10-17补Oct16；exact-v1 S2–6/R3唯一必要，2+1+2=5，仅二值固定正确集/iid on-policy/有限M与epsilon的目标身份差额深入。保population arcsin理想化、跨题共享参数与clip/KL/token非自动等价、固定M与直到B成功预算不同；未宣实验验证或核实现/复现，PRE/SAVE/完整自读/solePOST按实际canonical。

本人注：`SF-2025-ARXIV-2510-14620` — Schrodinger，Daily2025-10-18补Oct17；exact-v1 §3/Eq1–2、4.1–4.2/4.6–4.8必要，2+2+2=6，model相对难度与生成test双支持域深入。保5487SFT/1543RL+混合数据、有限5–7tests非通项唯一、zero/empty执行未核及全费；不补完整recipe/归纳保证，未核实现/复现，实际层见canonical。

- `SF-2026-ARXIV-2610-32431` — finish3，Daily2026-10-27补Oct26；N36 actualexact-v1 §2–4/D1–2/E1–3/F1–2，B/C条件反侧采用soleR276必要，原2+2+2=6。仅理想projection条件-v-实际retrospectiveprefixmask及originalN消费；保μ非∇J/可测N/η未证零、implementationerror非semanticfallback、Container heldout退/testduration触及、历史40update统计非matchedgradient及全费。8H100capacity/eventbf16LoRAr8/batch20，完整墙钟/GPUh/实机安全未披；未核像素/代码/复现，不授真实causalcredit/无偏或controller停止权限，PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2610-32324` — finish3，Daily2026-10-27补Oct26；N33 exact-v1 §3/4.1–4.2.2/T1–2/4.4、E1–3/F1–2必要，原2+2+2=6。仅contextrelative视觉measurement→outcomecontrast/within-side校准及globaltokenmean/GSPO-token导数消费；保非truecredit/原目标无偏、longresponse统计权/零双side、组合反侧、四evalseed非训练重复与全费。189/3663s为本步占比非baseline开销，hardware/precision/全SLO未披；不采科学应用扩展，未核像素/代码/复现，不授稳定/安全。PRE/SAVE/POST只后到。

- `SF-2025-ARXIV-2510-13786` — Daily2025-10-17补Oct16；exact-v1§2–6必要，2+2+2=6，仅固定model/data的经验compute曲线与短预算排名/LOO交互差额。保极早区间排除、IID heldout/mean@16、三独立run与部分axis另population，不采全部训练recipe、普遍上限或所有RL可预测；未核代码/复现。PRE/真实SAVE/完整自读/solePOST仅据本日canonical后到层。

- `SF-2026-ARXIV-2606-15080` — Daily2026-06-17补Jun16；exact-v1 §3/Eq1–6/4/T2–3/5/Limits/B5–6/C3–4必要，原2+1+2=5，仅correctness-gated query-language倍率日程差额深入。保预定非反馈、组mean非硬正侧、top1非LCPR、β准确率反侧/人口口径与token非时延/全费，不授忠实或无损；未核全D表/多seed区间/代码/复现。root§102有限必要/actualowner/完整三件PRE通过，作者已真实SAVE并完整自读，root§105唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-16215` — Daily2026-06-17补Jun16；exact-v1 §4–5/6.1/6.3–6.6/A/B必要，原2+2+2=6，仅promptonly采样/privilegedratio优化、组件SFT与v1实际anchor分责差额深入。保改条件surrogate非无偏原目标、latenttrace边缘前提、teacher未来权限、q/任务反侧及全费，不授state真值/无损或SLO；未核主表全部数值/代码/像素/复现。root§80完整必要/actualowner/原三件PRE通过；作者已真实SAVE并完整自读，root§81唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2610-32216` — oct27_resume_writer，Daily2026-10-27补Oct26；FINISH N6/R206 exact-v1 §2.2/3–5/A1–3/B1–2必要，2+1+2=5。仅有无图敏感proxy/sampled surprisal互补重权signed advantage；保非词表entropy/非视觉truth、epsilon均值近一、7B混exploration退火与NLL项、局部反退/Avg非passk、训练21.5%额外及全费。未核全bench/wordcloud或源码/复现；PRE/SAVE/POST按实际后到。

- `SF-2026-ARXIV-2606-16154` — Daily2026-06-17补Jun16；root§66唯一首次必要PDFp1–8/17–19复用，原2+1+2=5，仅groupcentered优势截零/全组与固定T分母具体差额深入。保QA连续reward非binary真值、有限近onpolicy一阶非全AdamW、模型/低k反退及失败rollout全费，不授全局稳定/熵方向或训练加速；未核全部证明/代码/像素/复现。root§72整体actualowner/逐字PRE通过，作者已真实SAVE，root§73唯一实际完整POST通过，指定窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-16111` — Daily2026-06-17补Jun16；root§65唯一首次必要复用，原2+1+2=5，仅scalar阶段/组内非支配rank与同rank有界细分具体差额深入。保archive最少非全局最优、HVscalar非w向量、无成功不补recipe、局部工具人口/全费，不授Pareto全局收敛/每目标单调或SLO；未核完整理论/代码/复现。root§72整体actualowner/逐字PRE通过，作者已真实SAVE，root§73唯一实际完整POST通过，指定窄位生效释放，不预DAY。

- SF-2026-ARXIV-2610-32572 — Daily2026-10-27，exact-v1 §2–6必要叙述，2+2+2=6；只同pseudo参照/forcedtarget与policy支持的条件反转。保共同加性罚分条件非任意WER定理、共错仍强化、gold反侧/targetscript须SFT、epoch/LR/rollout费；未核全部表式/代码/复现，不授无偏自纠或SFTfirst普遍有害。

- `SF-2026-ARXIV-2610-32234`，Daily2026-10-27；exact-v1 §3/4.1–4.3/Alg1、5.1/5.2/5.3.1及C/E1/F1–F3必要控制/评价/直接反侧首次阅读；R163 2+1+2=5，仅problem-outcome持久三态cache与高置信inversefrequency reward gate深入。保samepolicy非独立gold、S/W吸收且无自动verifierrevision失效、旧C重验费/映射身份、positive reward非positive advantage、eval oracle最大解数预算非在线已知、RR/ORR/ACC不同人口、报告五seeds非补trainingCI、MACE仍低base、gate去除覆盖涨而ACC降/门限取舍及缓存样本降非总成本降。未核全prompt/dataset/敏感度/图像素/代码或复现，GPU型号/precision与在线SLO未披露，不采无偏修正/自验证真值或普遍同墙钟优势；PRE/SAVE/selfread/solePOST仅后到真实层。

- `SF-2026-ARXIV-2610-32772`，Daily2026-10-27；exact-v1 §3.1–3.3/localgain、A3/A5全部allocator声明/证明、B1/B2、4.1–4.3/C1/C3–C5必要配置/关键控制/直接反侧首次阅读；R163 2+1+2=5，仅RM-input ST→oldpolicylogit方向与signedutility份额交接深入。保tokenID/position可靠映射、hardresponse/prefix固定非真实离散导数、fullvocabFP32分块非TopK、格式固定1/free均值/空信号fallback、stopgrad且A/w/c旧概率冻结、独立logit局部gain非共享参数AdamW/clip/KL单调、C5同起点100batch仅firstorder相关。保rewardlength/floor/degenerate处理与samebaseline、DATC3seed但主GRPO未列SD/小Instruct差、fourwayhuman非pairwisewinrate、LoRA非fullFT/3H200总GPUtime+5.7–9.1%与无ServingSLO。未核全A1/A2/A4/B3/B4实现细节/图像素/代码或复现，不授通用正确性/净速；PRE/SAVE/selfread/solePOST仅后到真实层。

- `SF-2025-ARXIV-2510-06672` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06672v1)，2+2+2=6，作者A66唯一必要S4–5/Eq1–6/Alg1/T1–2/A，Jason R83限定采用/直接反侧通过。仅CI半宽变化allocator/seed条件与novelty消费者；保base4/16batch/64或128预算张力、Student-t非adaptivecoverage、up2成功ICL/8Bembedding、lengthnorm非entropy、kappa*A在A0仍0与A/A'印式未闭。16H200141GB、模型身份张力、LCB33.83→33.74/AIMEcons60→56.67、2.7xsteps非walltime及全费；不采完整无偏recipe/普遍探索恢复或SLO，未核代码/图像素/复现；实际落实仅本日canonical后到层。

- `SF-2026-ARXIV-2610-34915` — Daily2026-10-28，精确v1 §2.3–7.3/9.1–9.2/10.1，3+2+2=7；只sharedgrid/actual materialization与fixedmicrobatch费用分责。保W/A/kernel混杂、BF16全路径更一致、probe层/graph/config-only盲区、single-run短轨迹/host与量化KV条件，不采全部层byteexact、新PR当前状态、长期质量或通用加速。未运行artifact；必要独核见本日REVIEW。

- `SF-2026-ARXIV-2610-35303` — Daily2026-10-28，精确v1 §2.3/3/4/C/D，3+2+2=7，仅token-local与state-reaching likelihood、固定displacement下ESS分配的接口差额。保共享环境/支持条件、clipped surrogate非无偏、AULC反侧/成功人口、重实现基线与多seed局限；未复现实验，不授通用稳定/安全。必要独核见本日REVIEW。

- `SF-2026-ARXIV-2610-34427` — Daily2026-10-28，精确v1 §2–7.4/§10；3+2+2=7，仅scheduled forward值/dense梯度与严格gate分责。保batch/schedule/kernel/weights身份、单step、replay全费、非等价梯度、原生全深time-to-quality和ungated质量反侧；未复现实验，不外推加速或收敛保证。实际独核见本日REVIEW。

- `SF-2026-ARXIV-2610-32389`，Daily2026-10-27；exact-v1 §2.1–2.2/4/5.1–5.3/Listing1、§6/7.1–7.4首次必要，2+2+2=6，仅readiness/admitted deficit guard、topology消费单元与shared encoder graph梯度归还接口深入。保单组quota非任意交叉可行性/最终quota非同优化轨迹、算法group资格、trainavg@n非heldout、inhouseVideo/复现baseline与exposed-transfer非RL总费、graph驻留和随机/版本等价边界。未核图像素/代码/集群或质量复现，seedCI与具体Hopper型号等未披露；PRE/SAVE/fullselfread/sole POST仅后到真实层。

- `SF-2026-ARXIV-2610-32802`，Daily2026-10-27；exact-v1 §3–4/Alg1/T1–3/A与成本直接反侧首次必要复用，2+2+2=6，仅trajectory-balanced node候选及joint bridge+continuation接纳接口深入。保hash非状态等价、联合非continuation独立改进、随机control分配单位混杂、三seed有限任务、无validation择final200及额外replay/拒绝成本；不采task/mastery保证或普遍净加速。未核图像素数值/代码或复现；PRE、SAVE、自读与sole POST仅据后到真实记录，不由本注预签。

- `SF-2026-ARXIV-2610-32951`，Daily2026-10-27；精确v1 PDF §3.1–7/§9/A1–2/C/D必要复用，3+2+2=7。只采rounding boundary与选择性RoPE对齐的有限Qwen/math证据，保crossed-mode、非单调静态KL/非零KL稳定及非端到端计时/未披露seeds反侧；不采任意RL保证，未核代码/复现。R22必要独核通过；本次actualowner/逐字PRE与真实POST状态只据唯一reader后到记录，不由本注预签。 R27整体PRE、作者实际SAVE/完整自读与R29唯一actual POST通过，本指定窄位已释放；仅同步既成状态，不重必要/POST或预DAY。

- `SF-2025-ARXIV-2510-06214` — Cicero，Daily2025-10-09补Oct08BJT；[Stratified GRPO exact-v1](https://arxiv.org/html/2510.06214v1)A187首次必要§2–5/真Alg1/T1直接行/T2全/B4整proof/D配置，2+2+2=6，仅postaction strata/组内与组间梯度consumer差额深入。保固定partition与moving-support、mean0非原J无偏、selfmean/std/单例epsilon与globalbatch口径、混合反退及全费，不采完整理论/recipe、普遍减方差或最优搜索。未核其余全proof/图像素/verl实现或agent训练检索复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-04039` — Arendt，Daily2025-10-08补Oct07；原6，A123/R127决定域与root R377剩余首次必要S5/T3–5/A1.1–3/T6–8/S6一次采用，不第二Methods/partial包恢复。仅成功/格式双门→辅助LM与policy目标分责、后期tool-bucket人口差额深入；保空桶/多tool/GT训练权限、面积/质量/IoU筛选人口、T4/T5局部反退、选stage/同prompt探索非等全费及训练4指定GPU与主机8H200分开。不采完整prompt/recipe、坐标即真实effect或通用净速；所有筛选/失败执行/训练/择参与回归费保，未核图像素/代码/执行/复现，PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-07242` — Daily2025-10-10补Oct09BJT；[HERO exact-v1](https://arxiv.org/html/2510.07242v1)作者首次必要§3.2/Eq3–5/4.1/4.3/A3/T8–9/C，2+1+2=5，唯一TRAIN-GRPO的verifier分组/RM区间消费差额深入。保alpha+beta<1充分非必要条件、错标/全部等值组、prompt共同正权在标准化前可抵消的公开式代数检查，完整variance重权recipe不采用；保judge/同源偏差、T8正文数字冲突/大RM反退与全费。不指控未核代码、无复现，不采普遍正确性/稳定/净速；PRE/SAVE/完整自读/Jason solePOST仅本canonical实际后到，不预签。 Jason R16整体PRE/窄授后真实SAVE与完整自读、限定QA均已成；唯一actualPOST R21通过，指定窄位已释放，非DAY或年度完成。

- `SF-2025-ARXIV-2510-06783` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06783v1)，2+2+2=6，作者A45唯一必要§3–5/A/D1–2/T10–12/E完整伪码。只group共同entropy平移抵消及reward/advantage/独立loss路径纠错；保32同源频率非truth、零组、四选一非1000way、20test适配非未触目标、Resisc/MME反退、伪码lr/clip/KL未闭和分钟适配/硬件ND全费，不采完整双reward机制、pretrain能力恢复或SOTA净速。未核源码/全图像素/训练复现；整体PRE/SAVE/完整自读/solePOST只本日后到，不预签。

- `SF-2025-ARXIV-2510-06727` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06727v1)，2+2+2=6，作者A25完整PDF43p决定域pp1–13/16–17/43必要与Jason既成限定采用直接复用，不二Methods。仅oldhistory采action/summary后重算与summary梯度consumer分责；保A1对mainTh3.2 summaryscore重复口径、Eq1保末pair对Alg2line11删除冲突、mask/零std未闭、CodeGym128vs100/epochs3vs5和全summary/tool/更新费。不采完整unbiasedrecipe/删context撤effect或免费长程，未核长样例/代码/训练复现；整体PRE/SAVE/selfread/solePOST只实际后到，不预签。

- `SF-2025-ARXIV-2510-07284` — Daily2025-10-10补Oct09BJT；[OnlineRubrics exact-v1](https://arxiv.org/html/2510.07284v1)作者首次必要§3–6/Alg1/Eq1–4/T2–3/C1，2+2+2=6，唯一TRAIN-GRPO的current/control pair临时criteria并集/同批消费，不冒持久pool。保control old角色口径、理想梯度界非完整GRPO证书、固定human eval独立层/同源judge、分项反退和全部制备/rollout/判分费；不采完整recipe/真实标准恢复、无hack或生产收益。未核全prompt/实现/复现；PRE/SAVE/完整自读/Jason solePOST按本canonical真实后到，不预签。 Jason R16整体PRE/窄授后真实SAVE与完整自读、限定QA均已成；唯一actualPOST R21通过，指定窄位已释放，非DAY或年度完成。

- `SF-2025-ARXIV-2510-06870` — Daily2025-10-10补Oct09BJT；[lambdaGRPO exact-v1](https://arxiv.org/html/2510.06870v1)，2+1+2=5，作者A16唯一首次必要§2.2–2.4/3–4/T1/A/C，长度→loss权重→同loss更新lambda差额深入。保std0/非正h幂与ln定义域/99.7%条件、完整DrGRPO与KL口径不照抄、DAPO仅tokenmean、7B-MATH500/3B-AIME反退及全部统计/训练费。不采完整recipe/方差与普遍稳定/零额外全费，无复现；PRE/SAVE/fullselfread/solePOST按实际后到，不预签。 Jason R24整体PRE/窄授后真实SAVE与完整自读/QA已成，R26唯一actualPOST通过，指定窄位释放；仅同步既成态，不授DAY。

- `SF-2025-ARXIV-2510-06878` — Daily2025-10-10补Oct09BJT；[TGPR exact-v1](https://arxiv.org/html/2510.06878v1)，2+2+2=6，作者A16唯一首次必要§3–4/T1–2/A相关caption，训练程序树候选producer差额深入。保CodeBLEU+passfraction到2/Beta正值域未闭、GRPO打印式不抄recipe、HumanEvalTraining与正文训练人口冲突、RM Pearson非truth/组合无tree-only消融、全分支/teacher/RM/训练费。完整recipe/强收益争议，不采普遍泛化、代码安全或零推理全费；未核图像素/实现/复现，PRE/SAVE/自读/solePOST据实际后到，不预签。 Jason R25整体PRE、实际SAVE/完整自读/限定QA及R27唯一actualPOST已通过；窄位释放，仅同步既成状态。

- `SF-2025-ARXIV-2510-04089` — Arendt，Daily2025-10-08补Oct07；原6，直接采用root R369唯一exact-v1 S3–5/Eq3.1–3.6/T1–4必要，不第二Methods。仅正组优势mask控制reference惩罚的人口/完整KL与累计漂移分责；保16选14组合复用/variance极值改变目标、phase离线交替非异步、点式/正侧筛样非全KL、loss符号/长度/超参缺层、外部executor能力/选择与训练预算混杂、全生成执行/筛组/三轮训练及独立回归费。不采完整recipe/全局无偏或普遍提速，未核图像素/代码/API执行或复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-04080` — Arendt，Daily2025-10-08补Oct07；原6，直接采用root R360唯一exact-v1 S2–5/Eq1–9/T1–4/A2必要，不第二Methods。仅跨题slice造反馈/同题group advantage/完整归约先于梯度累积差额；保排序耦合非总体Spearman无偏PG、tie/pair/N1/parse与阶段格式未闭、Eq3 stopgrad比前向1非零梯度/无完整oldratio-clip配方、N24有限选后和SFT/历史基线预算混杂。全部N×G/通信/训练/选参和独立语义费保，不采完整DAPO、细粒度即真实credit或普遍RL支配，未核曲线像素/实现/复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-04072` — Arendt，Daily2025-10-08补Oct07；原7，直接采用root R359唯一exact-v1 S2–5/Alg1/Eq1–12/T1–3/S7/A1–4必要，不第二Methods。仅同batch fast/reposition/slow路径与behavior law、optimizer/monitor时钟分责；保SGD式不闭AdamW/moments、alpha0跳fast/trigger当前或下一/buffer与零std、同批噪声非独立、T1反退/均分文字算错、4.19x为time-to-target及所有K+1更新/快照/验证费。不采完整recipe、普遍降方差/无偏onpolicy或同step净速，未核曲线像素/实现/复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-06077` — Cicero，Daily2025-10-09补Oct08BJT；[Video-VER exact-v1](https://arxiv.org/html/2510.06077v1)A98首次必要§3–5决定域/T2–3/AppA–D/F/G，另Fig9/10两prompt真实像素完整读，2+2+2=6，GT条件teacher/textjudge/correct-only reward差额深入。保judge无video/教师非独立truth、binary与Bayesian解释未授保证、SFT/length/数据混杂及frame/任务反退和全费，不采完整recipe/唯一VER因果或全grounding。未核主T1全行/其它全图像素/外部实现或训练复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-06062` — Cicero，Daily2025-10-09补Oct08BJT；[ASPO exact-v1](https://arxiv.org/html/2510.06062v1)R160唯一首次必要§3–6/T1–2/8/AppA–B一次采用，2+2+2=6，signbranch/stopgrad的数值与梯度差额深入。保positive r>1−eps打印张力/softclip未给完整式、非无偏原IS/全KL、3epoch×4与b64/mini32口径、任务/pass反退及8H800约7day全费，不采完整recipe/一般IS无效/防collapse或普遍净速。未核曲线像素/外部源码或训练复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05478` — Cicero，Daily2025-10-09补Oct08BJT；[AQA-TTRL exact-v1](https://arxiv.org/html/2510.05478v1)A74/R125必要§3–5/Alg1/T1–2及caption一次采用，2+1+2=5，64票共同倍率/三组条件备用的更新人口差额深入。保共错/0÷0、β0/sequence-ratio、T2反退/3Bmini低7B、选函数非独立heldout及全费用，不采无偏/完整recipe、SFT硬ceiling或stream持续泛化。未核音频/图像素/代码或训练复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-04140` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，直接采用root R177首次exact-v1 S2–4/Alg1/T1/A1两证明/A2设置/S6必要，不第二Methods。只token混合行为law与student训练信用分责，区别完整action选producer/专家suffix分叉；保gamma batch统计时序、拒绝未推进n印式、positive-only mixed advantage/零std及importance未闭、threshold effective support非严格support、entropy非理解、不同teacher/训练题人口与表反退及全部费用。不采无偏student训练、能力必扩/原student law或普遍净速，未核像素/代码/日志/复现；PRE/SAVE/POST只本日canonical真实后到层。 R183唯一actualPOST通过/I46生效且指定窄位释放；本尾仅同步本人既成态，不改正文或他文他态，不授DAY。

- `SF-2025-ARXIV-2510-04206` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R160首次exact-v1 S1–4/T1–7/A1–5/A7必要，不第二Methods。只trajectory内action producer/snapshot与consumer概率分解，主动cross-policy和异步积压分责；保queue非versionlag/onpolicy、action混合非token混合、相同policy/fullsupport与一步A1B0反例、task-token mean/std的零sigma/length/mask/reduce未闭、T3/T6不同base/T4DBWS/T5nonlive反退/T7Completed非正确、四repeat非训练seed与全费。不授support严格扩张、完整importance/归一recipe、通用更强或净速；未核图内像素/SDK/代码/训练复现，PRE/SAVE/POST仅本日canonical真实后到层。 R172唯一actualPOST已通过，I44生效且指定窄位释放；本尾仅同步本人既成状态，不改正文或他文他态，不授DAY。

- `SF-2025-ARXIV-2510-05593` — Cicero，Daily2025-10-09补Oct08BJT；[ShortCoTI exact-v1](https://arxiv.org/html/2510.05593v1)A52作者首必要§3/4设置与T2–3/5/A1/A3/A4，2+1+2=5，连续图像quality代理/语言长度压力差额深入。保soft反号/threshold未全披、共同image更新、对象反退与自动judge、words/tokens及全费，不采完整recipe/faithfulness/全E2E倍率或SLO。未核全部表/图像素/代码或复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05251` — Cicero，Daily2025-10-09补Oct08BJT；[EAD exact-v1](https://arxiv.org/html/2510.05251v1)R78唯一首必要§2–5/7/A/B+caption一次复用，2+2+2=6，token/globalstep采样与target对象差额深入。保跨位置entropy反例、passgap非p≈0、TIS截断偏差与7B温度/预算反侧，不采完整variance theorem/通用recipe或稳定性。未核图像素/代码/训练复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-04028` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R130 exact-v1 S2–5/T1/B1–5/C1–5/T2–4必要，不第二Methods。只负侧信用人口与logit/softmax/共享参数分责；保修后toy其它概率反方向、G2自均值1/2、NTK/T>1、非binary toy/fullsupport/top_p、passk非selector与C3反退/三次128题/全费。不采必先缩后扩、普适negative优胜/新能力或全局最优，强理论按R130具名条件重开；未核代码/全曲线像素/训练复现，R133整体PRE唯一修词后A130真实SAVE/fullselfread，root R135唯一actualPOST通过，指定窄位释放；仅同步既成状态，不预DAY。

- `SF-2025-ARXIV-2510-04019` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R125原v1 S2–6/真Alg1/T1/A1/A3–5必要，不第二Methods/不借current Simple Policy Gradients改版。只揭示step重建原state、固定有限和的分层时间MC与梯度累积；保bin混合整体uniform、多token joint/ratio、EOS截域、clipped/KL/组baseline梯度与mu1边界，训练random/评价confidence+block24/32、float64仅sampling、epsilon/beta缺层及全费。原7.6pp/3.846x不授等底模预算或净4x，未核A2样例/曲线像素/代码/训练复现；R128整体PRE直接窄授，A126真实SAVE/fullselfread后root R131唯一actualPOST通过，指定窄位释放；仅同步既成状态，不预DAY。

- `SF-2025-ARXIV-2510-05283` — Cicero，Daily2025-10-09补Oct08BJT；[exact-v1](https://arxiv.org/html/2510.05283v1)§3–5/T1–7/AppA必要由Galileo R9首备、作者一次实际采用，2+1+2=5。仅同组min-correct-length下incorrect短答反馈；保无correct/threshold/mask与参考时序未闭、任务/列口径反侧和多scorer全费，不补完整recipe/无偏或通用安全。未核case像素/代码或复现；PRE/SAVE/selfread/solePOST见本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-03515` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，直接采用root R40互斥首次exact-v1 §3/Alg1/§4/T1–4/§5/A必要，不第二Methods。仅同GPU交替的大采集/小batch多次更新与陈旧/质量/全费分验；保Eq5 max/上裁冲突、Bernoulli selfbaseline/LOO有限反例、H/长度/质量反退、naive89%与强对照11–34%分账，不授完整无偏稳定recipe或生产加速。未核代码/曲线像素或复现；root R42 actualowner/原稿整体PRE直接窄授，作者真实SAVE/fullselfread后root R46唯一actualPOST通过，指定窄位释放；仅同步既成状态，不预DAY。

- `SF-2025-ARXIV-2510-02654` — Meitner，Daily2025-10-07补Oct06；[Smart-GRPO exact-v1](https://arxiv.org/html/2510.02654v1)Boole R91唯一首次必要§1–4/式4–6/Alg1/T1/A1，2+2+2=6，作者仅actualowner/噪声提案到训练人口差额深入。保selected-density/mean-vs-sample与梯度边界未闭、高噪声proxy/退化、300vs1000eval及全费，不采无偏完整recipe、稳定/净速或独立质量保证。未核图像素/代码/复现；PRE/SAVE/POST仅本日canonical实际层。

- `SF-2026-ARXIV-2606-14694` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14694v1)§2–4/B/A4/E/F必要，2+2+2=6，partial/fullcontext与三路clipped支持深入。保同streammaskratio、分clip非合clip、available-run反退/长度和postinput首token口径全费，不授causalcredit/全session实时；未核图像素/code/复现。作者唯一首备，reader§174必要/actualowner/整体PRE通过并直接窄授，作者已真实SAVE，reader§175唯一actualPOST通过/窄位释放，不预DAY。

- `SF-2025-ARXIV-2510-03222` — Meitner，Daily2025-10-07补Oct06；[Lp-Reg exact-v1](https://arxiv.org/html/2510.03222v1)§4–7/Table1与A/B必要，2+1+2=5，负侧低概率proxy目标差额深入。具名dev当前main必要loss/target/min-p路径已读，保sampled KL/分组percentile与Eq6差异、target detach、截尾support、不同update预算、部分反退及全费；不采spark语义真值、全词表KL逐字实现或无损普胜。未核图像素/完整日志/执行复现；PRE/SAVE/POST只据本日canonical实际层。

- `SF-2026-ARXIV-2606-14302` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14302v1)§3–6/T1–4/A–B/Limitations必要，2+2+2=6，单位/因果与online权限受影响深入。只采hindsight训练label与online信用分责，保0–100/0–1、成功阈值/条件ratio说明缺层、同obs非同state和真实任务反退，不授完整rewardrecipe/独立真进度或策略不变；未核像素/code/复现。作者唯一首备，reader§111必要/actualowner/整体PRE通过且直接窄授，已真实SAVE且reader§112唯一实际POST通过，指定窄位释放，不预DAY。

- `SF-2025-ARXIV-2510-00194`：Daily2025-10-03补Oct02；[GRPO-lambda exact-v1](https://arxiv.org/html/2510.00194v1#S3)，2+1+3=6/具体gap深入。只采衰减累计new/old prefix log-ratio再clip的surrogate接口；保groupA非TD、GAE重排非全recipe等价、Lemma1条件化反例、A.3符号分支未闭、负A clamp与全部SFT/rollout/参考/搜索费。局部math/稳定性反退保留，不授无偏/真实token因果或零费，未核图像素/代码或复现。R8日门复用；root R36必要/actualowner/整体PRE与本次窄授通过，已真实SAVE/fullselfread；root R41唯一实际POST通过，窄位释放。仅行政同步既成，不预DAY。

- `SF-2025-ARXIV-2510-01459` — Hilbert，Daily2025-10-04补Oct03；LSPO exact-v1 §4–6/Alg1/T1–2/AppA/B1必要，2+1+2=5，mixed-group后按prompt平均长度双端分位筛选/前置rollout费用具体gap深入。保ties/固定长度/支持不足、loss耦合、24h与avg32、分项反退/替代阈值退步及全费；不采短即正确/中间无价值、完整Eq7recipe、全型号或净提速。Llama源标记未独立确认不借泛化；未核代码/曲线像素/复现，PRE/POST仅按唯一reader实际记录同步。

- `SF-2026-ARXIV-2606-12830` — Daily2026-06-13补Jun12；2+2+2=6，v1日期准入保留/current-v2实质方法澄清仅影响层，N21/root§57已独核；本轮必要§4.1/5setup–5.2/A/B1–2/D1/E2/C2cost，采用postaction outcome组资格/阈值反侧，不授sameprestate、credit无偏或安全；保token/obs条件、任务反退、10turn/评价人口及全部费，未核code/split/pixels/复现。root§65必要/actualowner/逐字两段PRE通过，按窄授真实保存；root§66唯一真实POST通过，指定窄位释放；仅行政同步既成，不预日级。

- `SF-2025-ARXIV-2509-24203` — Singer，Daily2025-10-01补Sep30；[OFFPOLICY exact-v1](https://arxiv.org/html/2509.24203v1)§2–4/6/B1–4/T1–2必要，R125原2+2+2=6/R145必要通过。仅成对surrogate在旧参数一次gradient与原PG采样权限分开；保无限样本/coverage与三臂次优、tau系数仅tau≥1递减、无policyimprovement/收敛、REC去乘子仍保ratio限幅/RED改人口、fixedoffline与two-side塌缩、旧policy lag/训练评价区别及全部rollout/logp/buffer/搜索/训练回归费。图只caption/正文，未核多turn全proof/代码/复现，不采任意q无偏、全部IS无用或净SLO，current2026v2不回填。R149整体PRE通过并独立fresh窄授，现按原稿真实SAVE/完整新增/直接两侧/本人注自读，Sartre R152本项唯一actualPOST已通过，I24生效、指定窄位释放；本尾仅行政同步，不重Source/正文/POST或预DAY。

- `SF-2025-ARXIV-2509-25133` — Singer，Daily2025-10-01补Sep30；[SIREN exact-v1](https://arxiv.org/html/2509.25133v1)§3–5/T1–2/AppendixA–B/D2T4必要，R125原2+2+2=6/R137必要通过。仅nucleus重归一/peak位置与初始均值锚点平方正则，不授逐token约束/推理因果/安全；保每10step完整testsets择checkpoint、n8/Avg32列头冲突、不同hardware与β消融、局部质量/passk退步、teacher构造/全logits/rollout/长采样及全部训练回归费，未核图像素/代码/复现。不采普遍泛化/稳定或净SLO，R144整体PRE通过并独立fresh窄授，现按原稿真实SAVE/完整新增/直接两侧/本人注自读，Sartre R148本项唯一actualPOST已通过，I23生效、指定窄位释放；本尾仅行政同步，不重Source/正文/POST或预DAY。

- `SF-2026-ARXIV-2606-13125` — Daily2026-06-13补Jun12；2+2+2=6；[exact-v1](https://arxiv.org/html/2606.13125v1) §2–4/T1/F2–6文字/C必要；限SFT策略人口/selection-vs-conditional improvement诊断，保easy初始相近不等hard起点匹配、toy/3seed/trace非内部因果/easyRL反退与全费，不采多样性唯一因果/新能力普遍边界/自动课程recipe。root§38必要/actualowner/按唯一收窄后原两段PRE通过，已按窄授真实保存；root§39唯一实际POST通过，指定窄位释放；仅行政同步既成，不预日级，未核像素/代码/复现。
- `SF-2026-ARXIV-2606-13106` — Daily2026-06-13补Jun12；2+2+2=6；[exact-v1](https://arxiv.org/html/2606.13106v1) §3/4/5/Limits/A/B/I由root§31唯一必要首备，作者直接采用；只boundary/Dirac与frozenprefix/latentno_grad/KV/textgradient分责，保Kmin/全体同范数随机向量-skip与selected子集反侧、总体/conditional人口和latentforward全费，不采无偏完整PG/特殊state普遍因果或净加速，未核实现/复现。root§37 actualowner/按唯一改句原两段PRE通过，已按窄授真实保存；root§39唯一实际POST通过，指定窄位释放；仅行政同步既成，不预日级。

- `SF-2026-ARXIV-2606-13657` — Daily2026-06-13补Jun12；2+2+3=7；[exact-v1](https://arxiv.org/html/2606.13657v1) §3–6/A3/A4必要/A9原源由root§9唯一首备，作者直接采用；只storedΔ阈值/坐标/rank分账与fullOPD先发现mask再同source重跑，保AdamW-SGD局部反侧/全部teacher与发现重跑费，不授逐步稀疏梯度、exact低rank、稀疏kernel或onpolicy唯一因果；未核实现/复现。root§14 actualowner/逐字两段PRE通过后按所授精确窄位真实保存，§16唯一实际POST通过、窄位释放；仅行政同步既成，不预日级。

- `SF-2026-ARXIV-2606-13176` — Daily2026-06-13补Jun12；[exact-v1](https://arxiv.org/html/2606.13176v1) III/IV、Eq4–8/Alg1/TIII/Fig5必要，2+2+2=6；只stage均值signed entropy与tag/聚合identity，保反向日程、五次为推理非训练seed、合成阶段/成本与原GRPO退路；不采用心理诊断效果或认知因果，未核实现/复现。root必要源/actualowner/逐字PRE已通过，按所授窄位实际保存，root§6唯一实际完整新增/直接两侧/本人注POST通过，整合生效、窄位释放；本尾仅同步既成事实，不第三研究或预授日级。

- `SF-2025-ARXIV-2509-22485` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1](https://arxiv.org/html/2509.22485v1)§3–7/E1–8/T1–3/A1–2/T4/C/T5必要作者92→Einstein88实际采用，原2+2+2=6。只2D熵变化/初位/组内表示并集的训练support与有符号更新权重分责；保union≤30%、policy=ref权重0/detach桥不闭、负权反向/全序列归一与KL同时mask、颜色/shape/复杂组合反退及全部rollout/reference/entropy/比较/训练费。Janus1B与7B各有GenEval/HPS配置，不混五列，不授视觉因果、普通PPO保证或70%净训练省；未核全图像素/实现/复现。Einstein92已actual唯一owner/原三项整体PRE通过，并依root本轮委托actualfresh完整两侧/trueH2保护注与跨日同gap无冲突后独立新窄授；现按原稿真实保存并完整自读，Einstein94本项soleactualPOST已实际通过，指定正文/本人注窄位I生效并即时释放；仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-23962` — Singer，Daily2025-10-01补Sep30；[CANON exact-v1](https://arxiv.org/html/2509.23962v1)§4–6/T1–3/A/C2/C5/C6/D1–3必要，R87原2+2+2=6/R101必要通过。仅metric排序后本组/另一组mean混合与等大半权恒等，不授固定p唯一/最优或内部推理因果；保2比1组ratio3/1.5反例及D3须uniform-over-p量词、alpha显式长度偏好/任务反退、MathVerify与Avg10/Pass1人群、Llama另35k/筛选印式歧义、schedule/alpha择优与全部16rollout/teacher/context/训练评测费。未核全pattern/prompt/曲线像素、代码或复现，不授无偏稳定、全域Pareto或净费。A118原三项经Sartre R104整体PRE通过；root本轮独立新窄授后，Singer逐字真实SAVE并完整新增/直接两侧/本人注自读，交Sartre本项唯一actualPOST；Sartre R106实际POST已通过，整合即时生效且指定正文/本人注窄位释放。本尾仅同步既成，不第三研究或授DAY。

- `SF-2026-ARXIV-2606-10346` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10346v1)§3–4/Limit/A–C必要，2+1+2=5。只固定contrast方向的tokenproxy/参考人口/符号shaping，保Eq10subset权重/非整网gradient、标签与同proxy自证边界、λ冲突和13/18%step费，不授causal reasoning/exactnovelty或普遍收益。未核实现/复现；reader§96必要/actualowner/唯一PRE通过并依root委托窄授后已真实保存，reader§100唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-10709` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10709v1)§3.2–3.4/4/5/Limit/B必要，2+1+2=5。只零方差未消费与已消费signal题的跨step pool资格，保iid/resampling混杂、matchedtrajectory非全费/updates、局部反退与枯竭，不授固有难度/无限horizon。未核实现/复现；reader§79必要/actualowner/唯一PRE通过并依root委托窄授后已真实保存，reader§82唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-10646` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10646v1)§3–5/C2–3/D2/E1必要，2+1+2=5。只answer可达h重归一/flow-rank温和重权，保局部图守恒非因果真值、零h/target、continuous/大gamma反侧及attention全费，不采peakEMA证明稳定或通用无偏。未核实现/复现；reader§61必要/actualowner/唯一PRE通过并依root委托窄授后已真实保存，reader§64唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2509-26226` — Daily2025-10-02补Oct01；[TFPI exact-v1](https://arxiv.org/html/2509.26226v1)必要域B24/R50，2+1+2=5，稳定模板/阶段接口差额深入。仅DAPO与三个蒸馏推理模型受限，保H20近似GPUh匹配与跨H800报告分账、decoding共变、任务反退、verification词频非真实机制及全部初始化/选择费；未核实现/复现。A30原稿/R65通过后root保存，Helmholtz R74唯一实际写后通过；仅同步既成，不预整日完成。

- `SF-2026-ARXIV-2606-08779` — Daily2026-06-10补Jun09；[exact-v1](https://arxiv.org/html/2606.08779v1)作者§3–6/A，reader§3–7/Eq8–11，2+2+2=6。只采same-token sampled discrepancy cost与batchmean dual启发分支；保Eq6硬约束与Eq7固定old-delta不闭、阈值prose反写、Minerva反退、c/lambda校准和全部重算/搜索费，不授CMDP硬可行或收敛。v2仅轻量题摘/原字段，不断言全文同版，未核实现/复现。jun10_review必要/actual owner与一次原稿采用核通过，root授ArcticSWE后/2609.22870前单段+本注；已按稿保存待唯一非作者实际POST，不授DAY。

- `SF-2025-ARXIV-2509-19170` — Singer，Daily2025-09-25补Sep24；[Soft Tokens exact-v1](https://arxiv.org/html/2509.19170v1) §3–5/Eq1–11/T1–2/A–D/H及E必要直接行/I格式解释，A77→R59必要通过，原2+2+2=6。仅embeddingGaussian action密度/sg轨迹scorefunction与hard部署分责，保shadowstop/prefill/100-10-0格式奖励、按mode选checkpoint、pass32与单次反侧/OOD退步及8H100/H200每run48–96h全费，不授faithful内部树、零遗忘或最小墙钟。未核全表/曲线像素/代码/复现；Sartre R67整体纯PRE通过，root本轮fresh独立新窄授；Singer已逐字真实保存/完整自读，Sartre R70本项唯一actualPOST已通过，新I11及本指定窄位生效释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-19199` — Singer，Daily2025-09-25补Sep24；exact-v1 OPRL/Leanring §2–4/6/A–D、Eq1–6/Alg1/T1–4，2+2+2=6。root首次必要→本人A35唯一另一角色实际原域采用→Sartre R25仅角色复用闭合；仅采轨迹偏好训练step proxy的producer与双信号/版本分责，不授逐步因果真值、硬successgate、potential/无偏/绝对reward界或统一稳定。保静态ref残项/exp(-100)负侧反例、beta/时序/统计冲突、bestvalidation与三/单seed、百分比误称及全部PRM/rollout/环境/验证费，未核曲线像素/代码/复现。Sartre R30完整原三项纯PRE通过，root本轮fresh独立新窄授后已真实保存/完整自读；Sartre R33唯一actualPOST已通过，新I4生效、指定窄位释放；本尾仅同步既成，不第三原证或预DAY。

- `SF-2026-PRIME-RL-010-IPO` — [v0.10.0 docs/ipo.md](https://github.com/PrimeIntellect-ai/prime-rl/blob/v0.10.0/docs/ipo.md)，Masking/ablation/Choosing eps；仅绝对概率差双边mask及其与advantage解耦，保单配方、阈值坍缩与非全词表TV/无偏边界；未运行训练或复现。

- `SF-2026-ARXIV-2606-01281` — Daily2026-06-03补Jun02，exact-v1 §4–6/T1–2/C/D2必要域，2+1+2=5，作者首备、独立R69必要/actualowner/原单段PRE通过。只采完整有效组补槽与behavior/proximal双参照；保筛组/年龄选择偏差、外权cap、库存不足、stale collapse及补采质量反侧/全费，不授完整纠偏或免费训练。root原稿真实保存并完整自读，独立R72唯一实际新增/完整两侧/本人注POST通过生效；仅同步既成，不预DAY。

- `SF-2026-ARXIV-2606-01464` — root，Daily2026-06-03补Jun02；[exact-v1](https://arxiv.org/html/2606.01464v1) §3–6必要/Limitations，2+1+2=5。仅canonical答案频率的语言目标人口/参考分布；保English与均权池反侧、共错/翻译/parser及全采样费用，不授独立真值/普遍迁移。未核代码/复现；reader R43首次必要Source/actual-owner/原单段PRE通过，现原稿真实保存并由独立reader R45唯一核完整新增/直接完整两侧/本人注POST通过生效释放；仅行政同步既成，不第三Source/POST或预DAY。

- `SF-2025-ARXIV-2509-13232` — author18，Daily2025-09-18补Sep17；[exact-v1](https://arxiv.org/html/2509.13232v1)§4/5、Alg1/Eq5–12、A/C.2/D必要，2+2+2=6，KL折扣/时钟及数学设计反侧深入。不采Eq7 EMA等价、式12普遍方差或D折扣常数；保同组标量反例不裁判全梯度、GRPO有效人口不同、unique-prompt与48选24模拟混杂及初始化全费。硬件/dtype/seedCI未披露，未核图全部点/代码或复现。

- `SF-2026-ARXIV-2610-29590` — Daily2026-10-23，Oct22公开；SOURCE_MULTIMODAL2 W5必要exact-v1机制/评价/反侧、actual owner及逐字PRE经独立reader通过，沿原5分。root仅按准许窄位保存，保原论点与全部边界/费用；未核完整artifact或复现，独立reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29281` — Daily2026-10-23，Oct22公开；SOURCE_MODEL3 T8必要exact-v1机制、评价与关键反证及actual owner/逐字PRE经独立reader通过，沿原5分。root仅按准许窄位保存；条件、全部费用和原有效正文保留，未核全部artifact或复现；独立reader已完整核新增、直接两侧与本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-28785` — Daily2026-10-23，Oct22公开；SOURCE_MODEL3 T4必要exact-v1机制、评价与关键反证及actual owner/逐字PRE经独立reader通过，沿原6分。root仅按准许窄位保存；条件、全部费用和原有效正文保留，未核全部artifact或复现；独立reader已完整核新增、直接两侧与本人注，实际写后通过，不授DAY。

- SF-2025-ARXIV-2509-07414 — Darwin，Daily2025-09-11补Sep10；exact-v1 §2/式1–5/Algorithm1/Box1与3、§4全部必要实验及§5，Bacon213一次必要采用通过，正式2+1+2=5。仅共享θ双提示角色的两层基线及同向质量代理反馈；保非零和/非truth、reward hacking、任务反退、外部先验与全部费用，不采无限自提升/无数据先验或未闭KL实现。未读全示例/图像素/代码或复现；唯一TRAIN-GRPO Ch33差额，Bacon214纯PRE/root本次fresh窄授通过，Darwin按135原稿真实保存；Bacon219唯一actual完整POST已通过，本轮I9生效且窄位释放；仅同步既成状态，不预DAY。

- `SF-2026-ARXIV-2610-28770` — Daily2026-10-23，Oct22公开；ARXIV_STANDARD S7必要exact-v1原域及直接反侧、actual owner/逐字PRE经独立reader通过，2+1+2=5。root只按准许窄位实际保存，保原机制、受限结论和完整费用；未核全部artifact或复现。独立reader已完整核新增、直接两侧与本人源注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29427` — Daily2026-10-23，Oct22公开；ARXIV_STANDARD S9必要exact-v1原域及直接反侧、actual owner/逐字PRE经独立reader通过，2+1+2=5。root只按准许窄位实际保存，保原机制、受限结论和完整费用；未核全部artifact或复现。独立reader已完整核新增、直接两侧与本人源注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29832` — Daily2026-10-23，Oct22公开；ARXIV_STANDARD S5必要exact-v1原域/反侧与actual owner/原单段PRE经独立reader通过，2+1+2=5。root仅按准许窄位保存，保实际proxy、训练/评价接口、反侧与全费；未核全artifact或复现。独立reader已完整核新增、直接两侧与本人源注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-24897` — Daily2026-10-21/Oct20；A41 exact-v1必要Source/actual owner/完整PRE由agent AG-Review-20具名通过，按root既授精确窄位保存核准单段；保原稿反侧、人口及全部费用限定，不授实现/复现。作者完整新增/直接完整两侧与本注自读后，待唯一非writer actualPOST；未预生效/DAY。 截至本轮，唯一非writer AG-Review-27 actualPOST已实际通过并生效；上述待POST只保历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-24236` — Daily2026-10-21窗Oct20；exact-v1 §3–5/Limit/B.1/C必要，2+1+2=5；只current压低base正确bank的soft rollout/token监督分责，保有限bank、toy非一般collapse、solutionprob非语义保持与全费。未核代码/复现。root ROOT-C25-PRE必要Source/actualowner/完整PRE原样通过，root既授17314完整marker后/TTVS前原单段+本人注；作者已保存批准稿，待完整邻接自读与唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer ROOT-C23/24/25-POST 已实际核完整新增/完整直接两侧/本人注并通过actualPOST，本指定窄位已生效释放；前述待POST为历史过程，本句仅行政同步既成事实，不第三核或授DAY。

- `SF-2026-ARXIV-2610-24914` — Daily2026-10-21窗Oct20；exact-v1必要域及6分边界见本日AUTHOR R-A43。reader R201必要Source/actualowner/完整PRE原样通过；root保存原单段、唯一marker/本注并完整两邻自读，reader R206已一次非writer actualPOST通过并生效释放，不预日级或实现/复现。

- `SF-2026-ARXIV-2610-25034` — Daily2026-10-21窗Oct20；exact-v1必要域与采用边界见本日AUTHOR R-A40，reader R195已核必要Source、实际owner及完整PRE。root按批准原单段保存并自读完整直接两侧；reader R197已一次非writer actualPOST通过并生效释放，不预签日级或实现/复现。

- `SF-2026-ARXIV-2610-24663` — Daily2026-10-21窗Oct20；exact-v1 §3–4/A.1/A.3/A.4必要，3+1+2=6；只同prefix双checkpoint稀疏token替换诊断，保prefix后续改变、opening/response-mixture边界及双model全部费用。未核代码/复现。root ROOT-C16-PRE必要Source/actualowner/完整PRE原样通过，root既授29190完整marker后/双角色17775前原单段+本人注窄位；作者已保存批准稿，待完整两侧自读后唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer ROOT-C16-POST 已实际核完整新增/完整直接两侧/本人注并通过actualPOST，本指定窄位已生效释放；前述待POST为历史过程，本句仅行政同步既成事实，不第三核或授DAY。

- `SF-2026-ARXIV-2610-25860` — Daily2026-10-21、Oct20窗；[exact-v1](https://arxiv.org/html/2610.25860v1) §3–6必要域，2+1+2=5。仅support/correction耦合与mixed-group-per-token评价；保matched-parent/插值/test复用反侧、full-support资格及全部费用，不授探索单因果或固定recipe。root R-A11与非writer R105必要Source/actualowner/完整PRE通过，现已原样真实保存并自读完整直接两侧/本人注，非writer实际写后复核R108已通过并生效释放，仅行政同步；未核代码/复现，不预日级。

- `SF-2026-ARXIV-2610-25725` — Daily2026-10-21/Oct20窗；exact-v1 §2–5/Prop1/Remark1/Th3/G.1，2+1+3=6，仅指定update类的KL正则最优驻点与无偏/收敛分界，完整正则化return组均值和确定转移条件保留；不采完整AsymRE recipe或LLM保证。reader R54必要Source/owner/PRE通过，baseline方差与KL目标两收窄落实；实际POST另见本日REVIEW，未核代码或复现。
- `SF-2026-ARXIV-2610-25679` — Daily2026-10-21/Oct20窗；exact-v1 §4–5/T1/2/4–6/C/D，2+1+2=5，仅恢复信号重估后继结构选择；保GT教师、敏感度proxy/归一权重与update非总计算。reader R55必要Source/owner/PRE通过，实际POST另见本日REVIEW；未核代码或复现，不采科学应用或SLO收益。

- `SF-2026-ARXIV-2610-28388` — Daily2026-10-22，[Self-Credit exact-v1](https://arxiv.org/html/2610.28388v1)§2–6/B/C必要域，2+1+2=5。只采用成功/失败匹配校准自引boost，保signed方向、未引用原监督、格式reward门、metadata/独立性近似与F1反侧；不授因果credit或免费执行。作者E10/reader R48必要Source/具体owner/PRE通过，实际POST另见本日REVIEW；未核代码或复现。

- `SF-2026-ARXIV-2605-29648` — Daily2026-05-30补May29；A81 exact-v1必要Source/当前TRAIN-GRPO具体corpus计数辅助信用差额与原PRE经唯一reader R136实际通过，2+2+2=6。仅冻结索引firstpair/count→弱sentence/token辅助信号，保relation丢弃/稀有无记录非假、对齐drop、人审人口与神经judge硬件/预算混杂及全费用，未核实现/复现。root授SequenceReward完整基线后/2610-22264前原单段+本人注，作者已真实保存，唯一reader R140已实际读完整新增/直接两侧/本人注POST通过并释放，不预DAY。

- `SF-2026-ARXIV-2605-29584` — Daily2026-05-30补May29；A74 exact-v1必要Source/当前TRAIN-GRPO实际差额与原单段PRE经唯一reader R128通过，2+2+2=6。只entity-anchor对齐/teacher特权next/等价nextstate跳guide，保启发匹配不等完整state、std/空集/tie/末状态guards与全费；未核实现/复现。root授on-policy-conditioning独立binding后/多步Credit前原单段+本人注，作者已真实保存，唯一reader R130已实际读完整新增/直接两侧/本人注POST通过并释放，不预DAY。

- `SF-2026-ARXIV-2605-29190` — Daily2026-05-30补May29，2+1+3=6；exact-v1 §3–6/B/C/J/M/N必要域见A36/R67，仅正确组冻结reference top-tail signed novelty shaping，不授新能力support或恢复motif因果。保至少2/std守卫、mini不比全生产、有限pass32与完整teacher/reference/rollout搜索全费；未核实现/复现。reader R67 Source/当前owner/原PRE通过，root授本单段+本人note，作者实际保存，reader R71 一次完整新增/直接两侧/本人note真实POST通过，窄位释放；仅行政同步既成事实，不重复Source/POST。

- `SF-2026-ARXIV-2605-29568` — Daily2026-05-30补May29，首次2+2+2=6；exact-v1 §2/3/Alg1/T1–4/A1必要域见A23，保teacherprefix条件人口/action字符串proxy与β0、任务反退/配方共同变化及全费，不授部署消除误差传播或无std guard完整保证。reader R45 Source/当前owner/逐字PRE通过，root授本单段+本人note，作者真实保存后指定非writer reader R51已实际完整新增/完整直接两侧/本人注POST通过，窄位生效释放，本次仅行政同步既成事实；未核实现/复现。

- `SF-2026-ARXIV-2605-26352` — Daily2026-05-28补May27；本日独立reader实际[RICE-PO v1](https://arxiv.org/html/2605.26352v1)§3–7/A1/A3及current-v3§4.2/A1/7必要未变核心，2+2+2=6信用资格差额深入。仅summary可执行局部信号→reasoning有门传播，保4anchors×5MC/深5、Diver4B/BM25、共同重采非因果、低方差不授residual真硬界/未选span分责、局部task反退与全费。硬件/precision/seeds未披露，未核代码/复现；root授hindsight2603-18683段后本单段及本人note，实际POST见本日SUP/REVIEW，不预DAY。

- `SF-2026-ARXIV-2605-24286` — Daily2026-05-27补May26，exact-v1 §2–5/A1，2+2+3=7。只采用loss-token/forward visibility/backward-edge支持分责，gradient-logit mask不等完整因果阻断；保条件与metric人口、reward hacking未消除、有限任务与全费。root R19必要Source和A23逐字PRE/当前owner完整交接已实际通过并授唯一一段＋本人注窄位；作者已真实保存，root实际完整新增/两侧/本人注POST通过并释放窄位（R25/R31/R33对应），此处仅同步既成状态。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2605-23500` — Daily2026-05-26补May25；[B-GRTO exact-v1](https://arxiv.org/html/2605.23500v1) §3/Eq1–10、§4/T1–2、§5，2+2+2=6，具体双参数梯度接口差额深入。只采policy surrogate与工具stopgrad-importance/surrogate分责，保有限replay支持、学习率/过拟合/反退及全费；不授exactIoU梯度、普遍最优或领域保证。指定reader必要Source/actualowner/逐字PRE通过，root授本两段及本人注；指定reader已实际重读保存正文、完整直接两侧与本人注，唯一非writer POST通过，窄位生效释放，未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2509-04784` — Carson，Daily2025-09-09补Sep8；exact-v1 §4–6/原消融表（caption Table1）/AppendixA相关证明与B条件，2+1+2=5，rewardconsumer/理论反侧深入。只regularized Gram边际reward，保原singular目标/iid非exact联合DPP、frozen条件/方差非保证、RM与废话hack及alpha/k反退和全费，不授真实语义或普遍质量。未核全部图像/实现或复现；作者41/Zeno56必要Source/正式评分/具体owner/原逐字PRE通过，root本次新授完整LatentGRPO费用/outcome退路段后/同policy双角色段前唯一单段/独立marker/本人注，已按原稿实际保存，Zeno74一次实际完整新增/完整直接两侧/本人注/限定差额非writer POST通过，指定窄位即时生效释放，不等root第三核。本注仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2610-22512` — Daily2026-10-20窗Oct19；[exact-v1](https://arxiv.org/html/2610.22512v1) §2–5.3及必要C1–3/metric judge协议，2+2+2=6。systems实际非笔记作者原域/当前owner B5独核通过，root授单段/本人note；只采with-PI即时utility≠no-PI可学监督。保key复制控制、sampled log-ratio非KL、baseline全到达rollouts、judge非credit、异质池/epoch反侧与全费退路。作者实际保存并完整顺读新增/直接两侧/本人注；root随后实际完整读新增/直接两侧/本人注，非writer POST通过，本人注行政同步并释放。未核代码或复现，不授DAY。

- `SF-2026-ARXIV-2610-23048` — Daily2026-10-20，Oct19窗；[exact-v1](https://arxiv.org/html/2610.23048v1) §3.2–3.4/4.1–4.4/T2–6、Limitations与必要A/B/C，2+2+2=6。仅采skill指导的turn适用域；保未恢复decisive-error proposal、suffix仍GRPO、OPD全actor-token归一、writer偏差与全费，不采真实credit或外部baseline因果。root实际必要Source/owner PRE通过并授两段/本人注；作者已真实保存，root已实际完整新增/直接两侧/本人note非作者POST通过（ROOT_REVIEW §4），本窄位释放。未核代码或复现，不授日级完成。

- `SF-2026-ARXIV-2605-17314` — Daily2026-05-20补May19；[exact-v1](https://arxiv.org/html/2605.17314v1) §§3–6/T1–4/D3–4及B选择协议必要域，2+2+3=7。固定mismatched-wrong context不等模仿teacher或offpolicy梯度；保2×2局部控制、prompt/测试人口与checkpoint选择、AIME24反退、选样rigor审计及全部drafter/训练费用；不采support外新能力、普遍单调或SOTA。Source/actualowner及逐字PRE已独立R38通过；root实际保存，reader R41真实nonwriter完整新增/完整直接两侧/本人注POST通过，指定窄位生效释放，不授DAY。

- `SF-2026-ARXIV-2605-15980`：[exact-v1](https://arxiv.org/html/2605.15980v1)，Daily2026-05-19补May18；§3–5.5/Eq1–11/T1–2/A/B/C Al1必要层，Source/date独核通过，2+2+2=6。保同prompt共享step与scale重权非全目标无偏、Gaussian固定状态/采样参数、算法符号未闭、T1imaging/ITG/KL/前半schedule与全费，不授uniform梯度、物理正确或通用6倍；未核实现/图示/复现。

- `SF-2026-ARXIV-2605-14054` — Daily05-16补May15；exactv1§2/T1–4/F1–2必要域，2+1+2=5/imageblind binary proxy→视觉token门差额深入。保无std式、RO0非必负、false-negative加强惩罚反证、SVV非确定、T2子任务退步/F1 train+test/全部额外费用；不采robust归因/全能力无损，未核实现/复现。root必要Source/实际owner/逐字PRE已独核并授本单段与本人注；rootR6实际非writer新增正文、完整两侧与本人注POST通过，计本日第2实际整合，窄位释放，仅行政同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-07725` — Daily2026-05-12补May11；[exact-v1](https://arxiv.org/html/2605.07725v1)完整必要§4–6/T1–2沿reader实际Source复用，2+2+2=6，为跨tool response指导资格差额深入。只采sampled-token mean abs-logratio weighting/tool-observation排除，保望远镜化、非真实KL/teacher真值、Python/有限models、mask恢复反侧与全费。不采未取得D4/5理论保证或C1精确费用，未核实现/复现。reader实际owner/逐字PRE通过，root已授指定一段/本人注，现已保存待非writer实际POST；不授DAY。 截至本轮后续有效结论：本项独立reader已实际完整新增/直接两侧/本人注非writer POST通过，root已接纳并释放指定窄位；此前“待”仅过程时态，本次纯行政同步、不重Source/正文、不预授DAY。

- `SF-2026-ARXIV-2605-07276` — Daily2026-05-12补May11，[exact-v1](https://arxiv.org/html/2605.07276v1)必要§3/4/B/C2/C4/C5/D2，2+2+3=7。只采执行机会/exit provenance与组统计、直接mask分责；保fullmask仍进组统计、Missing/judge分层人审限制与单分支反侧，全部资源/judge/训练费用。未核代码/复现；reader实际Source/owner/逐字PRE通过，root指定窄授后保存，reader实际完整新增/两侧/本人注非writer POST通过，root已接纳并释放指定窄位；仅行政同步既成状态。

- `SF-2026-ARXIV-2605-06638` — Daily2026-05-09补May08，exact-v1§3–5/A/C–F/H/I必要；2+1+2=5，task结构/课程/预算量尺分责差额。保有限深度/单seed、quantifier与reuse混杂、Avg@8/OOD预算、全部费用；未核代码/图像素/复现，Source R31、逐字PRE R34有效；root R36已实际完整正文/两侧/本人注POST通过，窄位释放。

- Daily2026-05-09补May08：2605.06241v1§2.3/3–6/B/D必要，5分Source R24通过；只采offline mixed-support/highentropy signedCE替代基线，保negativeCE无界/终局广播非causal、Table2 shifted非零与teacherreplacement构造反侧/全部采样搜索费。未核实现或复现；唯一TRAIN-GRPO。

- `SF-2026-ARXIV-2605-04906` — Daily2026-05-08补May07；[exact-v1](https://arxiv.org/html/2605.04906v1)必要§4/Eq4–10/§5/Tables1–2/AppC/E；6分。仅CoT微组与role-batch return异人口混合，保opponent自述特权、主轨迹未来非反事实、zero-std/角色与反侧；2A800/约100hMiniHanabi费用保留。未核代码/复现，不授无偏/均衡或通用战略保证。

- `SF-2026-ARXIV-2610-21640` — Daily2026-10-17窗10-16；[ReFlow v1](https://arxiv.org/html/2610.21640v1) §4–7/availability，2+2+2=6。ORG_B S41必要Source/PRE经root独核；仅采replay比例/影响分离及完整replica角色切换，保理想不相关假设、含replay tokens/短程reward与全费；实际非作者写后复核通过（ORG_B S47），不称代码已公开核验或复现。

- `SF-2026-ARXIV-2610-22290`、`SF-2026-ARXIV-2610-22331`、`SF-2026-ARXIV-2610-22344` — [Daily2026-10-17](../../papers/2026/10/17/README.md)，必要exact-v1 Source/actual owner/最小PRE见本日REVIEW R11对应节；root已实际独核并授具名窄段与本人注。仅采用正文所述有限接口，原文冲突、直接反侧、全部费用与旧路线保留；作者已保存、自读，root实际正文/完整直接邻接/本人注POST通过。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2610-21671` — [Daily 2026-10-17](../../papers/2026/10/17/README.md)，exact-v1 §3–5及必要附录；ORG_B S11。保四view正null项、batch-relative和coefficient/parameter-gradient区别，不采去捷径或跨规模普遍增益；未复现，实际非作者写后复核已通过（本日REVIEW/ORG_A及root接纳）。

- `SF-2026-ARXIV-2610-22234` — [Daily 2026-10-17](../../papers/2026/10/17/README.md)，exact-v1 §3/4及必要C/E/F；Source见ORG_B S12。仅行动内/间log-ratio归一，非joint IS或等参数梯度，保切片退步、真实状态commit边界和全部训练成本；未复现，实际非作者写后复核已通过（本日REVIEW/ORG_A及root接纳）。

- `SF-2026-ARXIV-2610-22263`、`SF-2026-ARXIV-2610-22029` — [Daily 2026-10-17](../../papers/2026/10/17/README.md)，精确v1必要Source与具体owner差额见REVIEW R4.4–5；分别只采用regularized-IS estimand/sequence-token分责及冻结successor接受，不授通用无偏、收敛、更新单调改进或运行复现。实际非作者写后复核已通过（本日REVIEW及root接纳）。

- `SF-2026-ARXIV-2605-00380` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00380v1)，2+1+2=5，具体owner差额深入。必要Source/date与直接反侧见本日唯一SUP R22，不授超该原证的普遍理论、质量/性能或安全保证；全部制备/运行/训练费用及旧分支退路近文。root C9实际owner完整邻接/逐字PRE通过并授本窄段及本人注；作者已实际保存，root C11非writer实际正文/完整局部邻接及本人注POST通过，窄lease已释放，不预签DAY；未核实现/复现。

- `SF-2026-ARXIV-2605-01324` — Daily2026-05-06补May05；[exact-v1](https://arxiv.org/html/2605.01324v1)，2+1+2=5。必要方法/条件、直接对照与反侧见本日SUP A6；只采A7指定受限命题，不授普遍能力/稳定/性能保证，全部测量与准备费用保留。root实际必要Source/具体owner及逐字PRE通过，授本单段及本人注窄位；作者已保存并实际self-read；root非writer实际完整正文/两侧/本人注POST通过，指定窄lease释放；仅同步既成事实，不授DAY；未核代码、全部附件或复现。

- `SF-2026-ARXIV-2604-27998` — Daily2026-05-02补May1；v1§2–4/T1–2/A/B必要层，2+2+2=6，latent组人口/aux-score梯度/首步选择差额深入。保termination非语义有效、mask非免KL/生成、STE非真实density、起点/cap与SVAMP/GPQA反退；未核代码/复现。独立reader R59必要Source/owner/修后逐字PRE及R60保存后完整正文、邻接、本人注actualPOST通过；root接纳并仅行政同步，不授DAY。

- `SF-2026-ARXIV-2604-28005` — Daily2026-05-02补May1；v1§3/4必要假设、§5.1–5.3/R22，2+1+3=6，具体time-kernel+currentLOO接口深入。保G1冷启动、重复minibatch/归一化与iid理论差别、MC/partial-gradient近似及单run/全费边界；不授原完整single-stream recipe或普遍收敛。未核代码/复现，不授DAY。非writer `may02_resume_reader` 的R26必要Source/owner/PRE及R28保存后正文、完整邻接与本人注POST通过；root接纳，仅同步本注。

- `SF-2026-ARXIV-2604-28020` — Daily2026-05-02补May1；v1§3/4.1–4.2/6.1–6.5、必要D.3–D.4及R22，2+2+3=7。只采update-stage cost-aware resampling与support/estimator接口，不采Eq24裸和式无偏、最优LLM总训练时间或token=walltime。作者QwenMath1.5B/Qwen3-8B数学、8B八H100、部分precision未披露；ZVF退化/GSM反侧近文。未核代码/复现，不授DAY。非writer `may02_resume_reader` 的R26必要Source/owner/PRE及R28保存后正文、完整邻接与本人注POST通过；root接纳，仅同步本注。

- `SF-2026-ARXIV-2604-26553` — Daily2026-05-01补Apr30自然日；[TLPO exact-v1](https://arxiv.org/html/2604.26553v1)必要§3/4.1–4.5/AppA，root另定点AppF检测器。2+1+2=5，first-confusion后TopN候选短lookahead/局部更新替代差额深入；检测身份非语义真值、zero-signal资格、strict准确率反退、共享参数与全费用近正文。root独立必要Source、实际owner完整邻接与逐字PRE通过并授本段/本人注窄lease；作者已写并实际读回，root非writer已实际独读正文、完整上下邻接与本人注，POST通过，窄lease释放。未核artifact或复现，不授DAY。

- `SF-2026-ARXIV-2604-22779` — Daily2026-04-29补Apr28自然日；[exact-v1](https://arxiv.org/html/2604.22779v1)§3/4.1/4.3/4.5/C1–3；2+1+2=5，groupgoldsolvability→阶段abstainreward具体差额深入；参考核验/有限采样不等真实knowledge，uniform taskreward不等KL梯度零，yield/abstention/全费反侧近文。root必要Source/actual owner/A22逐字PRE通过并授本单段+本人注窄lease；root非writer实际新增正文、完整两侧及本人注POST通过，窄lease释放，作者仅同步已发生行政状态，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-22558` — Daily2026-04-28补Apr27；2+1+2=5，R28.25实际§3～4/6/B1～2必要Source/date；staticexpertstate重组firstfailure与真实environmenttransition分责，GT替代动作误拒/zero-positiveguard/全费保留，不采保证单调改进或正确因果credit。reader actual owner/逐字PRE通过，root授指定单段+本人注窄lease；作者已保存并顺读完整邻接；reader R28.39实际非writer POST通过，root接纳并释放指定窄lease，仅行政同步本人注。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-24171` — Daily2026-04-29补Apr28自然日；[exact-v1](https://arxiv.org/html/2604.24171v1)§4.1–4.2/5.1–5.2/5.4/T1–2/13必要层，2+1+2=5，具体更新身份深入。只采用双non-dominated front与人口归一替代接口，ties/overlap未闭合不照完整梯度配方；root必要Source/actual owner/逐字PRE通过；root非writer实际新增正文、完整前后邻接与本人注POST通过，指定窄lease释放，作者仅同步已发生行政状态。OCR/difficulty成本、非全优/退路近文，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-04855` — Daily2026-04-08补Apr07；[exact-v1](https://arxiv.org/html/2604.04855v1) §2.1–2.2/§3/Thm3–4，2+2+2=6，prefix观察与续采控制两轴深入。有限词表/horizon/oracle，不授物理环境reset或任意LLM探索；prefix缓存/分支验证费及root rollout共存保留。supp_apr08_reader必要Source/日门与真实正文、完整局部POST通过；本注待其实际读回，未核实现/复现。
- `SF-2026-ARXIV-2604-04894` — Daily2026-04-08补Apr07；[exact-v1](https://arxiv.org/html/2604.04894v1) §2–4/C/E，2+1+2=5，binary成功比例调制两符号advantage差额深入。非ratio clip/真实难度/统一entropy保证；固定指数、checkpoint选择、PPOclip简化与rollout/调参费保留。supp_apr08_reader必要Source/日门与真实正文、完整局部POST通过；本注待其实际读回，未核实现/复现。
- `SF-2026-ARXIV-2604-04767` — Daily2026-04-08补Apr07；[exact-v1](https://arxiv.org/html/2604.04767v1) Method/T1，2+1+2=5，MC→cloze→open支持桥差额深入。Pass64零非零概率/新知识证明，teacher/gold/选项特权、原任务反退与全部课程费保留。supp_apr08_reader必要Source/日门与真实正文、完整局部POST通过；本注待其实际读回，未核实现/复现。

- `SF-2026-ARXIV-2604-02007` — Daily `2026-04-04`补Apr3自然日，2+2+2=6；作者/supp_apr04_reader实际v1 §4–5/Tables1–3/B必要Source、DAPO四修补/paired域权重/Ch32–34交接PRE通过，root两body/本人注窄锁。completion到达控制不等retained/gradientmix，reward=1定义correct的solve-rate长度目标与未finishedcap guard，DAP比LP更准却更长/全费反侧近文；不采域各自必要/controller独因果或认知trace解释。作者实际写后邻接/本人注读回，supp_apr04_reader实际非writer完整局部及本人注POST通过，作者同步状态实读，窄锁释放；未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2610-13157` — [SOAR exact-v1](https://arxiv.org/html/2610.13157v1) §3.2.2–3.2.3/Eq2–6、§4.1–4.4/T2–4/AppB/D及200人核；Daily2026-10-13，2+1+2=5，声明一致性与因果溯源设计反侧深入。Qwen2.5-3/7、E5/Wiki2018、top3与双stream成本保留；query-only内部回答非参数真值，exactmatch/modeljudge及197/200一致不授faithfulness/credit因果；Eq6/AppD系数隔离。root必要Source/PRE通过，root实际非writer局部正文/邻接与本注POST通过；未核code/复现。

- `SF-2026-ARXIV-2603-24709` — [exact-v1](https://arxiv.org/html/2603.24709v1) §2–3/Eq1–4/T1–5及A/B/D；仅冻结cache训练支持、局部call/序列次序reward分责。保oracle/异query人口、模型/预算与错误反侧；不采完整空匹配recipe、当前API真值、严格依赖value正确、全泛化或生产授权，未核artifact/全prompt或复现。

- `SF-2026-ARXIV-2603-09740` — Daily `2026-03-12`补查；[exact-v1](https://arxiv.org/html/2603.09740v1) §3–5/Eq1–16/Tables1–5及0.A/0.B/0.C必要文字/算法。2+1+2=5，全失败过程anchor与局部simulator teacher分责具体gap深入；firstzero非真实错误点、equal score无非零保证、negative-only非无偏、SAM/mask/sentinel/训练身份冲突与K/repair反退保留。root必要Source/date/owner/逐字PRE实际通过（其实际scope见独核note），作者DYPO两完整段后/EGPO前窄写两段并顺读局部及自身注；root非writer实际599–616完整邻接、新605/607及本人2575末注回对有效Source/PRE，actualPOST通过，窄锁释放（当次复核行号）；本次只同步已通过状态，不新增正文。未核全部附录/图像、实现或复现，不授DAY。

- `SF-2026-ARXIV-2603-09117` — Daily `2026-03-12`补查；[exact-v1](https://arxiv.org/html/2603.09117v1) 必要§4–6/B、Eq2/3及完整A.1–4。2+1+2=5，双advantage/tokenblock信用接口差额深入；LP/movingtarget/L1proper及有限group signvariance反例、PCE序关系冲突不作正证，真实反退与完整费用保留。root实际必要Source/date及逐字PRE、Ch33 231–249/Ch34交接通过，作者按窄锁实际写入并顺读完整局部与本注，root非writer实际顺读237–253完整局部、新243/245与本注，回对必要原证actualPOST通过，窄锁释放；不授理论保证、全图/代码/复现或DAY。

- `SF-2026-ARXIV-2601-18129` — Daily `2026-01-28`增量；[exact-v1](https://arxiv.org/html/2601.18129v1#S3) §3.1–3.4/Tables8–11/§5。2+2+2=6，rollout与rawtext人口/联合目标差额受影响深入；只采用Bernoulli CE辅助分支，未等预算、无ρ/λ专门消融、静态检索与作者judge，均分不认证全task/全语种保持。作者及jan28_review必要Source通过，resume_20260128_audit字面PRE通过，root授Ch33窄锁，作者已实际顺读正文/完整邻接，resume_20260128_audit已实际读正文、完整局部邻接与自身note，POST通过，窄锁释放。OPD资源/模型身份冲突不据此授效能或精确recipe；未核实现/复现，非DAY。

- `SF-2026-ARXIV-2601-18779` — Daily `2026-01-28`补充；[POPE exact-v1](https://arxiv.org/html/2601.18779v1) §2–6/7–8/Appendix C。2+2+3=7，human shortprefix仅conditioning与guided→unguided反侧实际差额深入；oracle/筛选预算、conditional policy身份、backtrack干预非内部因果及LUFFY未有效比较近正文。jan28_review实际必要Source/日期/owner PRE通过，root授两段+自身note窄锁；作者正文/完整局部邻接及本note顺读，jan28_review非作者actual POST通过，窄锁释放，非DAY。未核artifact/复现。

- `SF-2026-ARXIV-2601-18795` — Daily `2026-01-28`补充；[PrefixRL exact-v1](https://arxiv.org/html/2601.18795v1) §2–5/B1 proof/B2/D1–3。2+2+3=7，maskprefix→conditional onpolicy continuation与global consistency具体差额深入；correct-realizable/NPG critic-mixture前提与实践隔离、crossfamily方向/keyword proxy、rejection FLOPs非wallclock近正文，不采实现不明suffixinjection变体。jan28_review实际必要Source/日期/owner PRE通过，root授两段+自身note窄锁；作者正文/完整局部邻接及本note顺读，jan28_review非作者actual POST通过，窄锁释放，非DAY。未核artifact/复现。

- `SF-2026-ARXIV-2601-16480` — Daily `2026-01-27` 增量；[exact-v1](https://arxiv.org/html/2601.16480v1) §3–4公式、§5.1–5.2及§7；2+2+2=6，具体best-turn utility与同history动作group缺口深入。仅采用效用/采样人口分账，未授E[max]无偏梯度、未来探索保障或等动作数即等费用；ACS仅受限机制验证，不引入科学应用路线。 root 实际必要 source/PRE 、两段正文/完整邻接/自身末注非作者 POST 通过；按复核纠正约束表述或人工质量检查顺序，窄锁已释放，未核实现或复现实验。

- `SF-2026-ARXIV-2601-07055` — Daily `2026-01-14` 增量；[Dr. Zero exact-v1](https://arxiv.org/html/2601.07055v1) §3/4、root独核必要Table8。2+1+2=5，最小owner差额必要深入，root非作者必要原源/actual owner PRE通过并授窄锁，作者实际限定原证/拟句与完整邻接顺读，root非writer actual完整局部邻接/新正文与自身末注POST PASS。只采用跨问题hop组的proposer baseline，solver同题GRPO保留；合成label非truth、非低方差/无偏保证，multi-hop退步及全费用近文，不采用四倍E2E或无限自演化。 未核artifact/复现，非DAY。

- `SF-2026-ARXIV-2601-06860` — Daily `2026-01-14` 增量；[ET-Agent exact-v1](https://arxiv.org/html/2601.06860v1) §3–5/Eq3/Pareto反侧，2+1+2=5，post-K16 correctness/tool-count双轴选prompt人口的差额深入。工具count std非梯度/真值，全错格式正确reward全0可留front；全费用/随机覆盖/普通outcome路径近文，不采用成熟NSGA-II细节或新reward recipe。review_jan15_delta非作者必要原源/actual owner PRE通过，root授单段窄锁；作者正文/完整局部邻接及本注已顺读，root非writer actual新正文、完整局部邻接与自身末注POST PASS。未核artifact/复现，非DAY。

- `SF-2026-ARXIV-2601-06487` — Daily `2026-01-14` 增量；[ArenaRL exact-v1](https://arxiv.org/html/2601.06487v1) §3–6/AppendixA，2+1+2=5，anchor seed/单淘汰rank quantile→组adv差额深入。2N−2是matches，每match两judge调用；answer-only/process-context混杂、N8/N16、valid条件胜率、HelloBench-QA反侧及总费用近文。Qwen3-8B，SFT32H20/3epochs+RL8H20，训练QwenMax、评价QwenMax/Claude4，precision/完整wallclock未披露；不采用无偏round-robin/全局最优/消除全部噪声。peer必要原证/actual owner完整邻接PRE通过，root授窄锁；作者已顺读新正文/完整局部邻接及本注，root非写者已实际顺读新正文、完整局部邻接与本注，actual POST通过，窄锁释放。未核实现/复现，非DAY。

- `SF-2026-ARXIV-2601-06794` — Daily `2026-01-14` 增量；[ECHO exact-v1](https://arxiv.org/html/2601.06794v1) §3.1–3.3/Eq3–9、§4、§5.2/Table2、§5.3、Limitations。2+1+2=5，headroom 对数gain差额深入；一般critic共同训练复用原正文，normalized reward/两个non-binary环境、噪声和多rollout费用近文，不授策略不变或同全部预算效率。peer必要原证/actual owner PRE通过、root授窄锁；作者实际正文与完整邻接顺读，root 非写者 actual POST 已通过（新正文、完整局部邻接与自身末注实际顺读）。未核artifact/复现，非日级Gate。

- `SF-2026-ARXIV-2601-05729` — Daily `2026-01-13` 增量；[exact-v1](https://arxiv.org/html/2601.05729v1) §3.2 Eq12–19/4.1–4.4；当前x_t评best/worst下一latent新旧ratio/FIFO；非欧氏/ageunknown/TRAINbench近文；2+2+2=6，具体差额深入。jan10_books_audit必要原证/actual owner PRE通过、root授窄锁；作者完整邻接已顺读，root非Books写入者已实际读正文/完整邻接/自身末注，POST PASS；窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2601-05053`（Experimental）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.05053v1) §3/Eq1–10、Tables1–4/AppA2必要端点。采用局部分叉/εroot重启与符号敏感长度信用，不采用非负语义熵、无偏估计或净加速保证；3B–8B/8A800/pass@8及更强α反退保持受限。独立必要证据/owner PRE完成，root窄写，jan10_books_audit 非写入者实际正文/完整局部邻接/自身末注 POST通过（本日 post-audit-20261007.md §5）；未核实现/复现，不授日级 Gate。
- `SF-2026-ARXIV-2601-05073`（Experimental）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.05073v1) §2–4/Eq1–5/Tables1–4及AppD–F必要checker。采用formal参考→numeric slot→trajectory reward，不写成segment advantage；SR87.7/SC15.2只属7B局部人口，数字与形式证明、模型checker与规则权限不混合。8H100/BF16/G8/4096tokens；完整总预算/重复 Not Disclosed。独立PRE完成，root窄写，jan10_books_audit 非写入者实际正文/完整局部邻接/自身末注 POST通过（本日 post-audit-20261007.md §5）；未核实现/复现，不授日级 Gate。

- `SF-2026-ARXIV-2601-04537`（Experimental）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.04537v1) §3–4/Fig5/A.1 Table3。采用 checkpoint 差向量外推与真实 RL 校正的替代分支；固定 prefix/抽样权重≠全轨迹定律，LCB 反退、I/O/评价/optimizer moments 未披露保留，不采 6.1×总墙钟/免费训练。`audit_supp_jan06`必要证据/actual owner PRE，root定点核源与前后邻接后写两段；该复核者于2026-10-07 15:42实际顺读正文、完整邻接与本注，POST通过，未复现。
- `SF-2026-ARXIV-2601-05002`：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.05002v1) B.2/Eq17–18、C.3–C.4、D.2 canonical recurrence。采用共享prefix有效权重消项条件、clip后moment尾更新及全历史同比缩放的条件边界，不把不一致的正文Adam符号当可执行配方，不授普遍collapse或去clip修复。`audit_supp_jan06`必要证据/actual owner PRE，root原文/邻接核后窄写三段；该复核者于2026-10-07 15:42实际顺读正文、完整邻接与本注，POST通过，未核代码/复现或日级完成。

- `SF-2026-ARXIV-2602-21534`：[v1 §3–4 / Table 4](https://arxiv.org/html/2602.21534v1)。采用负 turn 的序列 log-ratio mask 与 token 更新分层；CISPO 数字正文/表格有小差异，KL/batch 和 loss aggregation 反侧保留，不采用无条件稳定性。`SF-2026-ARXIV-2602-21628`：[v1 §3 / Eq.6–8](https://arxiv.org/html/2602.21628v1)。初始 rollout 难度、持续 easy-batch 门控与 hard reward ramp；条件成功率不能混成全人口，CV 不能外推梯度保证。`SF-2026-ARXIV-2602-22190`：[v1 SNGS / 在线离线对照](https://arxiv.org/html/2602.22190v1)。负 advantage 缩放、零组与离线下降保留。三项均由非原 packet 作者核必要原证与 owner 后窄写，root已实际顺读正文、完整邻接与自身末注，POST通过，未复现实验。

- `SF-2026-ARXIV-2602-22556` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22556v1)，binarycorrectshortbonus/L^-beta×tokenSUM与共享normalizer/双teacher。2+1+2=5，具体owner差额深入；限制、反侧、完整费用与原分支回退近正文。root实际必要原源/owner PRE通过并授单段窄lease；作者正文/完整邻接/自身末注已顺读，root非作者实际正文/完整邻接/自身末注POST通过。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-22495` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22495v1) §3–4/Eq3/必要反侧；teacher-old几何ratio与signed advantage，隔离端点/硬clip/KL误授并保selection人口与费用。2+1+2=5，具体owner差额深入，限制与原分支回退近正文。root实际必要原源/owner PRE通过并授窄lease；作者正文/完整邻接/自身末注已顺读，root非作者已实际独读正文/完整邻接/自身末注POST通过，窄lease释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-21320` — Daily `2026-02-27`；[Tool-R0 exact-v1](https://arxiv.org/html/2602.21320v1) §3–4/Table3/§5.2/6。2+2+3=7，外部spec支持集、MC难度门与schema≠执行真值深入；不合并Table1/2 APIbank baseline冲突，不授无先验、无总成本或无限自提升。root必要原源/实际owner PRE及实际正文/完整邻接/自身末注非作者POST通过，窄锁释放。未核实现或复现，非日级完成。

- `SF-2026-ARXIV-2602-21420` — Daily `2026-02-27`；[ACE exact-v1](https://arxiv.org/html/2602.21420v1) §4/Eq4–14/Alg1、§5/Table1–3/§6。2+1+3=6，具体negative multiplier接口深入；c0、均值logratio/stopgrad残差、reference不认证truth与Llama低k反退近正文，不采用方差定理或全模型全k保证。root必要原源/实际owner PRE及实际正文/完整邻接/自身末注非作者POST通过，窄锁释放。未核代码/复现，非日级完成。

- `SF-2026-ARXIV-2602-14169` — Daily `2026-02-18`；[DEEP-GRPO exact-v1](https://arxiv.org/html/2602.14169v1) §4.1–4.4、必要评价/Implementation/Limitations。2+1+2=5，depth×有限K经验recoverability与main/aux人口归一差额深入；prefix gradient mask不免forward、local非root无偏、logistic非逐prefix真值、λ/串行成本与原root回退近正文。Eq轨迹均值与附录batch-token均值口径冲突仅报告，不授exact objective。root必要源/actual owner PRE及实际正文/完整邻接与末注非作者POST通过，窄锁释放；未核实现或复现，非日级。

- `SF-2026-ARXIV-2602-12579` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12579v1) §2–4/Th4.1/Eq12、C1、必要配置及反侧。2+1+2=5，normalized selection 人口/方差责任深入；真实β/冻结mask不同batchquantile，有界目标差不授SGD最优或低entropy必降variance，拒绝rollout成本近正文。root必要源/actual owner PRE通过并授一段窄锁；作者已顺读正文/完整邻接；root非作者实际正文/完整邻接及末注POST通过，窄锁已释放。未运行实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-14468` — Daily `2026-02-18`；[LACONIC exact-v1](https://arxiv.org/html/2602.14468v1) Eq3–9、必要 cap/idealized 条件与预算反侧。2+1+2=5，hinge-primal/signed-mean-dual 具体差额深入；平均非tail、cap可并列、有限GRPO不继承理想化保证，质量/成本边界在机制附近。root 必要原源/actual owner PRE通过并授窄锁；实际正文/完整邻接/本末注经root非作者POST通过，锁释放。未核代码或复现，非日级Gate。

- `SF-2026-ARXIV-2602-14147` — Daily `2026-02-18`；[LaViDa-R1 exact-v1](https://arxiv.org/html/2602.14147v1) §3、AnswerForcing 消融和 Appendix C必要 online成本。2+2+2=6，互补 mask 权重与标签强制 rollout 人口的具体差额深入；不授统一likelihood/无偏/所有KL功能等价，100% forcing collapse与额外求值成本近正文。root必要原源/actual owner PRE通过并授窄锁；实际正文/完整邻接/本末注经root非作者POST通过，锁释放。未核代码或复现，非日级Gate。

- `SF-2026-ARXIV-2602-06375` — Daily 2026-02-10；[DEPO exact-v1](https://arxiv.org/html/2602.06375v1) §3.1–3.2/Eqs4–9、§4.1–4.3/Table2/Fig7。2+1+2=5，before-rollout estimator vs actualzero-group接口gap深入；不采用ranking方向/未披露threshold或真实zero-variance保证。Qwen2.5 1.5/7B、16/32H100、1000steps/b128/G8、eval32/temp1/topp.95；总125.65秒高于GRPO121.85秒且columns不假设串行相加，过filter反退保留。precision/seed/outcap/SLO未披露，未复现。root必要原源与owner写前通过，实际POST待核。

- `SF-2026-ARXIV-2601-10079`（Experimental）— Daily `2026-01-17`；[Sparse-RL exact-v1](https://arxiv.org/html/2601.10079v1) §3/4.1–4.3/5.1–5.3/5.5、Limitations及AppendixE，3+2+3=8。只采用 sparse sampler/dense old/learner 三分布、response ratio gate 与 clip 外 ξ；同prefix ratio相消不恢复prefix人口，不认证逻辑valid或无偏完整dense objective。slime、hard~8k、G8、KV512、max4096、400steps、4H20，binary奖励；token saving非总memory/time，未复现。root必要原源/owner写前通过，已实际核正文、邻接及末注，非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2601-08427`：[exact-v1](https://arxiv.org/html/2601.08427v1) §3.1–3.4/Eqs2–4、§4/Table4、§6、Appendix F.2 与 Limitations，Daily 2026-01-15。5分具体 reward-source 缺口深入；只采用归一末 token 表示→IRCE 中心→组内距离 proxy 与失败条件，不采 truth direction、普遍加速或零成本。root 必要来源与现 owner 写前独立复核通过，已实际核L64–76正文/邻接与末注，非作者POST通过；未复现实验，日级Gate未授。

- `SF-2026-ARXIV-2602-05758` — Daily `2026-02-07`；[LongR exact-v1](https://arxiv.org/html/2602.05758v1) §3.3.1/3.3.2、verifier-size反侧与必要配置。2+2+2=6，具体quote条件似然代理缺口深入；不采MI/真实阅读/事实真值或同总预算收益。root实际必要源/owner写前通过，实际正文/邻接及末注root实际非作者POST通过；未复现。

- `SF-2026-ARXIV-2602-05842` — Daily `2026-02-07`；[RWML exact-v1](https://arxiv.org/html/2602.05842v1) §2.2/3.2–3.4/4.1–4.3及B1/C1。2+2+2=6，具体transition prediction proxy中间训练缺口深入；ALFWorld embedding与τ²用户embedding/tool ROUGE分开，不采truth、无忘记或exact GRPO ratio保证。root实际必要源/owner写前通过，实际正文/邻接及末注root实际非作者POST通过；未复现。

- `SF-2026-ARXIV-2601-05543`（Experimental）：[TARS exact-v1](https://arxiv.org/html/2601.05543v1) §3.2–3.3/Eq2–7、§4.1–4.4。只采用 speech/text 输入子组中心化、当前正确 text reference 与无参考 fallback；7B、TTS QA、冻结 encoder/projector、MRR 原文本分母和 similarity 非 causal reasoning 边界保留。未运行代码/复现实验；root 必要 source→owner 写前核及实际正文/邻接写后非作者检查通过。
- `SF-2026-ARXIV-2601-05787`（Experimental）：[BEPA exact-v1](https://arxiv.org/html/2601.05787v1) §4.1–4.3/Eq5、§5.1 及 distribution-analysis protocol。只采用 plan-conditioned self-roll、verifier-success cache、全失败条件替换及刷新身份；去 plan 的训练条件变化不被 source identity 掩盖，旧策略分母不授 strict cache-behavior correction。128 solvability-selected 训练任务/241 held-out、54 expert-only 中19更新任务的诊断边界与额外专家/replay成本保留。未复现；root 写前必要 source→owner 核及实际正文/邻接写后非作者检查通过。
- `SF-2026-ARXIV-2601-05465`（Experimental）：[PRISMA exact-v1](https://arxiv.org/html/2601.05465v1) §3.3.1–3.3.2、§4.1、§4.3–4.4。只采用 frozen Planner/Solver→真实 trace-conditioned Inspector 的阶段分责及 recovered−regressed 净增；OARPO 非新 optimizer，teacher 标签/成功 trace mining 偏置及 Inspector 成本保留。作者多跳 QA/4H100/5次平均不授任意 do-no-harm、等总预算或生产能力。未复现；root 写前必要 source→owner 核及实际正文/邻接写后非作者检查通过。

- `SF-2026-ARXIV-2602-05885` — Daily `2026-02-07`；[Dr. Kernel exact-v1](https://arxiv.org/html/2602.05885v1) §3 KernelGym/hackcheck、§4 turn-level estimator、§5/Eqs6–9、§6配置/§7限制及Appendix A/B/D/E必要原段。原3+2+2=7，只采用geometric MRS稳定性、profiling reward与PRS接纳人口三接口分账；LOO条件复用本章已有论证，不采所有多轮无偏、PR等吞吐或覆盖即优化保证。额外profiling、筛选成本、奖励慢kernel风险、TRLOO仍不稳定与已有库合理性保留；工程identity/fallback是推断，未复现。root实际必要源/owner写前通过，并实际顺读513正文、497–520邻接与2267末注，非作者POST通过；日级Gate未验。

- `SF-2026-ARXIV-2601-05242` — Daily `2026-01-10`；[GDPO exact-v1](https://arxiv.org/html/2601.05242v1) §2/3.1 Eq4–6/3.2、§4.1五run及batch normalization消融。原2+1+2=5，per-criterion归一→加权合并→batch尺度的具体接口缺口深入；旧immediate/future标准化仍保留为另一来源分支，不冒称完整GDPO已有覆盖。不授所有信号必保留、零方差公式已实现、通用质量或无reward hacking；工程身份/回退为推断，未复现。root实际必要源与owner写前通过，feb01_v3实际正文1395–1417及本注非作者POST通过，仅写后范围不重复原源，日级Gate待验。

- `SF-2026-ARXIV-2602-05261` — Daily `2026-02-07`；[LUSPO exact-v1](https://arxiv.org/html/2602.05261v1) §4.2–4.4/Eq7–9、§5训练配置与Tables1–4。2+2+2=6，具体 ratio/outer-length gap 深入；只采用外乘固定采样长度与几何 ratio 的归一化分账，抵消仅限未clip分支的显式1/L，不采joint IS、无偏或所有长度偏差消除。Qwen2.5-7B/VL-7B用8H800、30B-A3B用32H800，max32K/4K、accuracy/format/overlong reward与clip配置绑定；同steps非同tokens/compute。DynaMath24.6低于GSPO25.9却Δ栏写+.7，隔离该定量子命题，保作者其他有限结果，不授全benchmark优势。未运行代码/复现；jan02_v3必要原源/owner写前核验通过，root授窄锁；jan02_v3已实际顺读489正文、482–495邻接与2263末注，非作者POST通过，日级Gate未验。

- `SF-2026-ARXIV-2602-05165` — Daily `2026-02-07`；[EBPO exact-v1](https://arxiv.org/html/2602.05165v1) §3/Eq2–4、§4理论及Appendix A/B Algorithm1。2+2+2=6，具体 online baseline gap 深入；只采用全局 reward/group-mean 两份累计状态、先并入当前 batch 再 shrinkage 与最终 batch center/scale 的分工。self-coupling、raw variance 含采样噪声与历史漂移边界保留，不采用全错组最终总负、必非零梯度、Gaussian MSE/一致性在任意任务成立或无坍塌保证。G32均值62.41低于GRPO62.91，AMC/MATH反侧、clustering额外16 rollouts/GPT4.1标签与checkpoint选择成本保留；硬件 Not Disclosed。未运行代码/复现；jan02_v3必要原源/owner写前核验通过，root授窄锁；jan02_v3已实际顺读375正文、357–377邻接与2265末注，非作者POST通过，日级Gate未验。

- `SF-2026-ARXIV-2602-04089` — Daily `2026-02-06`；[ORBIT exact-v1](https://arxiv.org/html/2602.04089v1) §2–5，尤其固定MDP/reset/retained history、§3 reward/GRPO与§4.2配置。原2+2+2=6，具体sampler gap深入，只采用同task多episode trace与测试冻结θ/跨episode输入分责；不采GRPO必不能dense、必防reward hacking或同总预算优势。三episode、受限文本任务、32K上下文及checkpoint/模型配置不同保留，未复现。root必要原源/owner写前通过，正文及源注经root实际顺读正文、前后邻接与末注，非作者POST通过，日级Gate未通过。

- `SF-2026-ARXIV-2602-03979` — Daily `2026-02-06`；[Likelihood-Based Reward Designs exact-v1](https://arxiv.org/html/2602.03979v1) §2/Eq2–18、§3.1–3.4、Appendix A.1/Eq19–23、A.2/A.4。6分具体 reward-contract gap 深入，仅采用参考答案似然尺度/长度权重与 current-θ reward 的直接导数分账；二项梯度非作者首创，不授似然等于 correctness、所有 reward 尺度等价或普遍 long-form 优势。两个3B模型/四datasets、greedy与sampled不同、CoT collapse与KL/长度/warm-start取舍保留；A.2 Base-RL 100/10/0 format reward 不与主文 binary 概述合并为唯一配方。未运行代码或复现。root必要源/owner差额及实际66/68两段与邻接/末注POST通过；日级Gate未验收。

- `SF-2026-ARXIV-2603-01162`：[exact-v1](https://arxiv.org/html/2603.01162v1) §3.1–3.2、§4.1–4.2、§5.1–5.2；Daily 2026-03-04，2+2+3=7。窄补已有 U-statistic 段的 estimator 身份及固定 N=BG 方差上界预算分账；不认证完整收敛/最优定理，不授标准化/clipped/IS/KL实现同一identity或 universal G。作者必要源/owner/邻接检查完成，root非作者必要源→实际正文/邻接POST通过；未复现实验。

- Daily 2026-03-07：[RLSTA exact-v1](https://arxiv.org/html/2603.04783v1) §5.1/Eq2、§5.2/Eqs4–5、§6/Table1、AppendixA.3/B。采用模型特定支持集与完整条件下对同一候选的 frozen-reference likelihood anchor；不采 reference likelihood 是真值或多轮错误均由惯性造成的因果断言。数学合成800条与3B～7B模型、匹配的GRPO/RLSTA预算及未过滤消融已核；代码/摘要训练方法预算不同，主动澄清不在验证范围。作者已写，root实际写后及邻接独立复核通过；未复现实验。

- Daily 2026-04-30：DORA [v1 §3/§4.2–4.4](https://arxiv.org/html/2604.26256v1) 的版本组/滑窗和 NeMo [v1 §2–3](https://arxiv.org/html/2604.26779v1) 的 detach draft-head 窄采用已由 apr29_close 独立 source→owner 通过；作者实写，root已实际读取正文及前后衔接，非作者写后通过。完整 trajectory 不豁免 GRPO membership，acceptance 不等 wall-clock，235B异步结果为投影。

- `SF-2026-ARXIV-2604-20209`（Experimental）：[exact-v1](https://arxiv.org/html/2604.20209v1)，必要方法、固定3,323个Lean目标/每题8尝试、guide与条件/冻结消融及限制。只采用自生成题支持集×可解率×相对奖励的控制压力；No Problem Conditioning/Frozen Conjecturer 同时去guide，不采用单部件纯因果或无界泛化保证。BF16、H200、8192长度的作者配置不是生产SLO；source→owner已独立核，实际正文已由apr24_close非作者写后核。日期原值与有界推定见04/23原始记录，未复现实验。

- Daily 2026-09-30，Experimental：[ProVer v1](https://arxiv.org/html/2609.36178v1) §3–5/Eqs2–4/Tables1–3仅支持judge提段、两端恢复＋fixed-policy continuation估值，不采用逐token因果归因或实际clipped更新无偏主张；[AdviSD v1](https://arxiv.org/html/2609.38142v1) §4–7/AppendixE仅支持predictive-not-causal advice决策选择与原GRPO advantage保持，fixed-teacher分析不扩为changing-teacher收敛。sep30_evidence_check已定点读精确原文并写入；未复现，正文/邻接待root非作者写后复核。

- `SF-2026-ARXIV-2604-22169`（Status: Experimental）：[ReCast exact-v1](https://arxiv.org/html/2604.22169v1) §2–4、§5.1/5.5、§6.2；只采用离线单目标 next-item、稀疏二元命中下的全零组目标派生 anchor 与搜索/actor 更新宽度分账。64 Ascend NPU、Qwen3-8B、`G=32` 的 step/actor 时间仅属同设置对照；anchor producer 与 rollout 不同，selection/off-policy 风险及强 backbone 修复反收益保留。04/27 作者必要源/邻章已核，root 对实际正文与前后衔接完成非作者写后复核；未复现实验，非整日报 Gate。

- `SF-2026-ARXIV-2604-22709`（Experimental）：[Abstract-CoT exact-v1](https://arxiv.org/html/2604.22709v1) §3.1–3.3、§4/Table 1、Appendix A；Daily 2026-04-27。采用保留离散码表、带 verbal-CoT 瓶颈 SFT→无 CoT self-distillation→受约束抽象码与答案联合 GRPO 的状态/动作分支，不采抽象码可解释或 token saving 等于总成本节约。受限 Qwen3 4B/8B、Granite 3B 中 cold RL-only 弱于 warm-up；Qwen3-8B MATH-500 的 warm-up+RL 90.8/144 tokens 低于 verbal SFT+RL 92.6/1671 tokens。reference policy 只在训练 KL 中使用，不写成推理状态；root 核原文并实写，apr20_resume 对实际修后句、证据边界与相邻交接独立 PASS；未复现实验，不代表日级 Gate。

- `SF-2026-ARXIV-2604-21160`：[exact-v1](https://arxiv.org/html/2604.21160v1) §3.3–3.5/Eq 6–16、§4.2/Table 3、§4.5；Daily 2026-04-24。仅吸收可解析几何字段的 char→token span、字段组内 advantage 与 background 分账；RPC 内部一致性非外部几何真值，GRCA-only IoU3D 低于 broadcast 的反例保留。malformed/跨字段/零方差的 admission 是工程要求，非作者已验证防御。root 已完成必要源→当前 owner 写前复核，且实际正文与相邻衔接写后非作者复核通过；未复现实验。

- `SF-2026-ARXIV-2604-16918`：[exact-v1](https://arxiv.org/html/2604.16918v1)，Daily 2026-04-21；§3.1–3.5、§4.3、F/Table5。采用 priority 生命周期、buffer sampling correction、behavior ratio 三对象分工；保留默认 IS 差异、衰减失效与成本，不声称年龄保证学习真值。apr02 必要 source→当前 owner 独立通过；实际正文及相邻衔接写后非作者复核通过（root），未复现实验。
- `SF-2026-ARXIV-2604-16972`：[exact-v1](https://arxiv.org/html/2604.16972v1)，Daily 2026-04-21；§5.1–5.2/Eq7–15、§6/Table1–2。过滤零信号与有限已掌握行为的 consolidation 分账，p=1 须独立分支；非未来正确率硬保证、非全 compute 匹配，反向质量切片保留。apr02 必要 source→当前 owner 独立通过；实际正文及相邻衔接写后非作者复核通过（root），未复现实验。

- `SF-2026-ARXIV-2604-14564`（Experimental）：[MARS² v1](https://arxiv.org/html/2604.14564v1)，Daily `2026-04-17`。采用 §2.1–2.4/Eq3、7–8/§3/Table1 的共享tree credit参照与各policy仅消费自身T_j的更新责任；完整解答树非执行prefix、shaping非无偏同目标、pass@8反例和非wall-clock匹配保留。复用 `V3_ORDINARY_TEN_FOUR_INDEPENDENT_AUDIT.md` §6有效必要source→owner PASS；本次root顺读完整正文及相邻交接写后PASS，未复现实验，不预支日级Gate。
- `SF-2026-ARXIV-2604-15148`（Experimental）：[IG-Search v1](https://arxiv.org/html/2604.15148v1)，Daily `2026-04-17`。采用 §2.1–2.4/Eq2–6/§3.3/Table2 的gold-conditioned document/refinement基线与query-only credit；随机批内非严格配对、proxy非truth/MI/纯query因果、controller成本及Bamboogle退步保留。复用 `V3_FINAL_BATCH_INDEPENDENT_AUDIT.md` 15148有效必要source→owner PASS；本次root顺读完整正文及相邻交接写后PASS，未复现实验，不预支日级Gate。

- `SF-2026-ARXIV-2604-13197`（Experimental）：[exact-v1](https://arxiv.org/html/2604.13197v1) §2.2、§3、§4.2–4.3。Sequence aggregate 的弱识别与另训 prefix scorer 分责，候选 TD 与采样 GAE 并存；prefix BCE 非校准 truth，2500 分支约 .64 AUROC / .0226 TD–单条 outcome correlation、Table6 退步和在线 RM 稳定性边界保留。不把未采样候选当已执行反事实或声称零 RM 成本。2+2+2=6，知识缺口深入；必要 source→owner 独立通过（apr02），实际写后待非作者核，未复现实验。

- `SF-2026-ARXIV-2604-12002`（Experimental）：[SD-Zero exact-v1](https://arxiv.org/html/2604.12002v1) §2.1–2.2/Eq1–4、§3.2–3.4、§4.1–4.2、C.1–C.2。Eq2 generation loss覆盖整串，teacher有外部 outcome 特权、阶段内冻结；KL/词汇变化非因果自知。采集/保留数量与 completion 预算非总计算匹配。6分实际缺口深入；必要来源/owner 独立复核通过（apr02），实际正文及相邻交接写后非作者复核通过（root、apr02）；未复现实验。

- `SF-2026-ARXIV-2604-09455`（Experimental）：[exact-v1](https://arxiv.org/html/2604.09455v1) §4.1–4.2/§5.1–5.3/Table3–4/AppendixC。expert分叉负adv停shared-prefix梯度，suffix保留更新/self池与mixed ratio，不宣称理论消歧或knowledge boundary。8A100；SFT bf16/4096/batch128/3epochs；RL n8+m8/k3/50warmsteps vs n16+m0/250poststeps，batch128/minibatch16/response8192/obs512/max4tools；tree-adv在AMC反收益，文字降幅与表不一致不采用。6分gap深入；必要源/owner非作者核通过（apr03），实际正文/相邻论证写后非作者复核通过（apr03），未复现实验/生产SLO。

- `SF-2026-ARXIV-2604-07853`：[QaRL exact-v1](https://arxiv.org/html/2604.07853v1) §2.2/3.1 Figure2、§3.2与§4 Table1。只采用 fake-quant 模拟/实际 GEMM、高精度 master/STE backward 与 materialized artifact 发布的数值身份区别；W4A16 不等 activation 低比特，不采 bitwise 等同。长度归一概率、ratio/log-domain clip 定义张力不用于 TBPO 保证，Table1局部退步保留。6分知识缺口深入；root 必要原文与实际写后独立核通过。

- `SF-2026-ARXIV-2604-08690`，Experimental：[exact-v1](https://arxiv.org/html/2604.08690v1) §3.1–3.2/Eq1–6、§4.1–4.3/Table2、AppendixC/D。Qwen2.5-Math-7B/Llama3.2-3B、dapo-math-17k、500steps、128prompts、G8、prompt1024/completion3072、bf16；upstream SPO历史baseline与downstream组相对更新不能混用。GPT5-nano只续写已正确轨迹，chat instruction近似raw-prefix continuation，不能作为learner真实信用证明。采用证据未披露训练GPU型号/完整并发SLO，不采用通用成本相等。本次必要原文与实际正文/相邻交接已由root独立复核通过，未复现实验。

- `SF-2026-ARXIV-2604-08926`，Experimental：[exact-v1](https://arxiv.org/html/2604.08926v1) §3.1–3.3/Eq4–19、§4.1–4.5/Table3、§7。Hard→多教师SFT、Mid→GRPO+on-policy pair GAL、Easy→跳过；理论噪声独立与教师bias条件未证明由共享group自然满足。Qwen2.5-Math-7B/Qwen3-4B-Base、16A80080GB、bf16、group8、8192 response cap、LR1e-6、AIME/AMC pass@32 与其他pass@1分开。Table3 dynamic grading在AMC有退步，不采用全部消融单调或普遍降variance；在线与教师预算不等免费。root 已完成必要原文与实际正文/相邻链路的写后独立复核，通过，本地实验未复现。

- SubSearch（Status: Experimental，SF-2026-ARXIV-2604-07415）：[官方 PDF v1](https://arxiv.org/pdf/2604.07415v1) §3.3 Eq5–9、§4.3/4.5、Appendix A/D。采用 outcome 成功时关闭过程代理的 residual 聚合；top-3 文档/子查询 embedding 是相似度代理，不保证语义穷尽或因果 credit。NQ/HotpotQA 合并训练、四 H100、prompt4096/response500/observation1200、base600/instruct200步，precision、部署并发/SLO未披露；中间奖励对 NQ 退步，保留额外 encoder/retrieval 成本。正文 Qwen3.2-3B 与图2/3 Qwen2.5-3B 名称不一致，不采用绑定特定模型的精确收益或跨配置比较。作者侧必要证据及正文已核，等待 root 非作者写后复核；并未运行实现或复现实验。

- `SF-2026-ARXIV-2604-08706`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.08706v1) §3–5.5、§4 Assumptions4.1–4.3与conditional optimal-design theorem。FIFO uniform/sharded replay，horizon N/R、reuse B/R与W/T不可混同；importance correction不消sample–iterate conditioning。Qwen3-0.6B/Qwen2.5-7B、OpenR1-Math/MATH，至少4seed、median/IQR、LR Pareto对照；compute ratio为active-GPU秒近似，wall-time单独测，过度reuse退步与后期collapse保留。资源/queue实现与更大模型不由此保证，正文不采用40%宣传或最优常数；未复现实验，本次写后独立复核通过（root）。

- `SF-2026-ARXIV-2604-07666`，Experimental：[exact-v1](https://arxiv.org/html/2604.07666v1) §3–5、§6.3及Limitations。采用有限噪声下可继续学习与错误结构分账，不采用跨任务15%容忍阈值、所有noise type等价或precision普遍最优的保证。MBPP/Qwen3/GLM4等配置、主要单seed与best/final差别保留；apr03已完成必要原文与正文的独立复核，未复现实验。

- `SF-2026-ARXIV-2604-04142`（Experimental）：[exact-v1](https://arxiv.org/html/2604.04142v1) §4.1–4.3、§5 与消融支持 reward/age buffer、序列 off-policy correction 与低噪声末段重生成的分工；SD3.5-M/Wan2.1-1.4B及作者 evaluator，较高 replay 比例发散。步数节省不是同硬件总时间/SLO保证，reward-selected mixture 不据此证明无偏。未复现实验；本次写后独立复核通过（root）。

- [2604.02869v1](https://arxiv.org/html/2604.02869v1)，Experimental；§3.1–3.2、Table1–2、§4/Table6–7。采用的是逐turn GN与raw-return先汇总后GN的非交换边界，不采用普遍零mismatch或单组件因果收益。作者Qwen3.5-4B/Qwen3-30B-A3B、8×H20 96GB、verl/Megatron；rollout prompt/response上限10K/45K、40turn、N=4、temperature=.9。不同训练配置与不同train/eval simulator需要分账，生产并发/SLO未披露。原始证据与章内差异由root审阅，apr03独立复核。

- `SF-2026-ARXIV-2605-06078`（Status: Experimental）：exact-v1 支持 ALFWorld、WebShop、ScienceWorld 离散文本动作环境中的
  milestone segmentation 与 dual-scale advantage；milestone 不是 causal credit，不覆盖 continuous control、Multi-Agent 或无显式 transition。
  Primary: https://arxiv.org/html/2605.06078v1
- `SF-2026-ARXIV-2605-06200`（Status: Experimental）：exact-v1 支持七个 QA benchmarks、三种 Qwen backbone、本地 Wikipedia
  retrieval 与 8×H20/VeRL 设置中的 turn-aware grouping；turn index 不证明 state equivalence，production async trajectory 未验证。
  Primary: https://arxiv.org/html/2605.06200v1

- [Does On-Policy Distillation Really Distill? v1](https://arxiv.org/html/2608.31046v1)：采用§3.1–3.2的low-logp与teacher-free fixed-advantage对照，结合§4.1、§5及Appendix A/C的entropy、预算和范围限制。作者观察支持“提升不能单独证明知识蒸馏”的归因反证；不采用固定负值/百分位为通用配置，也不从所测Qwen规模与任务推断所有教师无价值或探索边界扩张。

- [Locked at the Entrance, Open Inside](https://arxiv.org/html/2608.29188v1) 的 Countdown 受控实验区分自由采样访问与外置最小入口后的执行；一般数学的首计算只是 proxy，有限采样的未观察不证明零 support。采用 §3–7 与 Appendix A/B.2/I 的局部诊断，不采用“RLVR 必然坍塌”或摘要中的插值无损说法；Table 4 的置信区间不足以支持该等价结论。Source Family：`arxiv:2608.29188`，对应当前日报的精确版本证据笔记。

- `SF-2026-ARXIV-2602-22817`（Status: Experimental）：exact-v1 的 §4.1～4.2 定义 historical-context inconsistency 与 hierarchy-of-groups optimization，§5.1～5.5 给出作者环境的结果、参数分析和消融，Appendix A～C 固定算法与训练细节，§6 不证明任意历史表示可建立可比 group 或长程生产稳定性。https://arxiv.org/html/2602.22817v1

- `SF-2026-ARXIV-2606-22570` — primary `arXiv:2606.22570v1`；Method=`arXiv:2606.22570v1 §3 Key Factors in LLM RL Updates; §4 Adaptive Clip Policy Optimization`；Evaluation=`arXiv:2606.22570v1 §5 Experiments; Tables 1–2; Appendix I`；Non-proof=`arXiv:2606.22570v1 Appendix N Limitations`；Artifact=`Not Disclosed — exact-v1 manuscript does not name a separate artifact used for this review`。
- `SF-2026-ARXIV-2606-22716` — primary `arXiv:2606.22716v1`；Method=`arXiv:2606.22716v1 §3 Reward Design Space and Experimental Setup; §5 Acoer: Adaptive Solution`；Evaluation=`arXiv:2606.22716v1 §3.3 Experimental Setup; §4 Diagnosing Reward Collapse; §6 Results; Tables 3–4; Appendices B/E`；Non-proof=`arXiv:2606.22716v1 §Limitations`；§4.2 式 (5) 和附录 A 式 (10) 在同组两样本、总体标准差下不支持优势发散；Artifact=`Not Disclosed — exact-v1 manuscript does not name a separate artifact used for this review`。

- Training Language Models to Cooperate with Inference-Time Controllers（arXiv:2607.23771v1；Status: Experimental）：https://arxiv.org/html/2607.23771v1
  - 证据边界：支持 Llama-3.2-3B、GSM8K/MATH500/AMC23 与作者十二种 controller/composition 下的 controller-aware GRPO；不证明 controller-agnostic、跨任务或任意 protocol shift 的普遍收益。

- Demystifying On-Policy Distillation: Roles, Pathologies, and Regulations（OPD 分布错配、长度聚合与能力边界；Status: Experimental）:
  https://arxiv.org/abs/2607.13399v1

- On-policy post-pruning recovery with failure-controlled horizon（Status: Experimental）:
  https://arxiv.org/abs/2607.13124v1

- UP（positive self-anchored ratio 与 asymmetric clipping；Status: Experimental）:
  https://arxiv.org/abs/2607.06987v1
- Single-Rollout Asynchronous Optimization（policy/value/freshness boundary；Status: Experimental）:
  https://arxiv.org/abs/2607.07508v1

- FP4 Explore, BF16 Train（precision-separated rollout artifact；Status: Experimental）:
  https://arxiv.org/abs/2604.06916
- SCOPE（outcome-routed adaptive OPD；Status: Experimental）: https://arxiv.org/abs/2604.10688

- SKILL0（Skill scaffold annealing；Status: Experimental）: https://arxiv.org/abs/2604.02268
- GrandCode（immediate reward、delayed correction 与 staleness；Status: Experimental）:
  https://arxiv.org/abs/2604.02721
- Self-Distilled RLVR（verifier-owned direction / teacher magnitude；Status: Experimental）:
  https://arxiv.org/abs/2604.03128

本章以 DeepSeekMath 原始 GRPO 为机制基线，补齐 group normalization、三样本计算、clipped ratio、sequence-to-token credit 与系统流水线；并用 R1-Zero→R1 的完整演进说明 pure RL、cold start、rejection sampling、general SFT 与第二轮 RL 各自解决的边界，不把其具体 recipe 泛化为所有 GRPO。

2026-W10 的 HACRL/HACPO 案例用于补全 cross-policy experience reuse 的 provenance、probability-coordinate
与 finite-batch bias contract。其理论无偏性依赖不可直接获得的 capability ratio，公开实验也不能证明异构
协作对任意任务成立；正文不保留作者成本或效果 headline，并明确它不是 inference-time Multi-Agent。

BandPO、HCAPO 与 MicroCoder-GRPO 分别用于补足 probability-aware trust region、hindsight relevance 的因果边界，以及 length/truncation/diversity 共同形成 curriculum 的机制；三者均保持 Experimental workload contract，不保留作者 benchmark headline。

Primary-source 校验入口：

- Zhihong Shao et al., "DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models", 2024: https://arxiv.org/abs/2402.03300
- Arash Ahmadian et al., "Back to Basics: Revisiting REINFORCE Style Optimization for Learning from Human Feedback in LLMs", 2024: https://arxiv.org/abs/2402.14740
- Qiying Yu et al., "DAPO: An Open-Source LLM Reinforcement Learning System at Scale", 2025: https://arxiv.org/abs/2503.14476
- Zichen Liu et al., "Understanding R1-Zero-Like Training: A Critical Perspective", 2025: https://arxiv.org/abs/2503.20783
- MiniMax et al., "MiniMax-M1: Scaling Test-Time Compute Efficiently with Lightning Attention", 2025
  （CISPO；technical-report evidence）: https://arxiv.org/abs/2506.13585
- Chujie Zheng et al., "Group Sequence Policy Optimization", 2025: https://arxiv.org/abs/2507.18071
- DeepSeek-AI et al., "DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning", arXiv v2 revised 2026: https://arxiv.org/abs/2501.12948
- Kimi Team et al., "Kimi k1.5: Scaling Reinforcement Learning with LLMs", 2025
  （partial-rollout system case）: https://arxiv.org/abs/2501.12599
- Zhixiang Zhou et al., "Heterogeneous Agent Collaborative Reinforcement Learning", 2026
  （Status: Experimental）: https://arxiv.org/abs/2603.02604
- Pierre Chambon et al., "Reinforcement Learning for Code Optimization"
  （Status: Experimental）, 2026: https://arxiv.org/abs/2607.25970
- OrchestrRL（Status: Experimental；physical compute scheduling + simulated reconfigurable fabric）:
  https://arxiv.org/abs/2601.01209
- StaleFlow（trajectory-level staleness protocol；作者实验边界）:
  https://arxiv.org/abs/2601.12784
- Jet-RL（training/rollout precision-flow consistency；作者实验边界）:
  https://arxiv.org/abs/2601.14243
- LongCat-Flash-Thinking-2601（multi-domain asynchronous RL；technical-report evidence）:
  https://arxiv.org/abs/2601.16725
- Fission-GRPO（execution-failure corrective branch；Status: Experimental）:
  https://arxiv.org/abs/2601.15625
- MAPPA（role-conditioned process reward；Status: Experimental）: https://arxiv.org/abs/2601.23228
- Sweet Spot Learning（terminal verifier + discretized proximity zones；Status: Experimental）: https://arxiv.org/abs/2601.22491
- Continual GUI Agents / GUI-AiF（sequential domain/resolution adaptation；Status: Experimental）: https://arxiv.org/abs/2601.20732
- Multi-Task GRPO（post-filtered gradient-mixture control；Status: Experimental）: https://arxiv.org/abs/2602.05547
- LUSPO（sequence-length weighting boundary；Status: Experimental）: https://arxiv.org/abs/2602.05261
- Flexible Entropy Control（dynamic clipping controller；Status: Experimental）: https://arxiv.org/abs/2602.09782
- Dr. MAS（role-conditioned normalization；Status: Experimental）: https://arxiv.org/abs/2602.08847
- iGRPO（best-draft-conditioned refinement；Status: Experimental）: https://arxiv.org/abs/2602.09000
- Blockwise Advantage Estimation（typed block credit；Status: Experimental）: https://arxiv.org/abs/2602.10231
- Beyond Correctness / RLTR（receiver-tested transfer reward；Status: Experimental）: https://arxiv.org/abs/2602.08489
- Experiential Reinforcement Learning（reflection-to-policy consolidation；Status: Experimental）: https://arxiv.org/abs/2602.13949
- DICE（executable CUDA verifier 与 curriculum；Status: Experimental）: https://arxiv.org/abs/2602.11715
- GLM-5 Technical Report（TITO、policy-version filtering 与 environment failure semantics；作者系统证据）:
  https://arxiv.org/abs/2602.15763
- ARLArena（multi-turn Agent RL contract；Status: Experimental）: https://arxiv.org/abs/2602.21534
- GUI-Libra（partial-verifiability policy update；Status: Experimental）: https://arxiv.org/abs/2602.22190
- SLATE（shared-prefix local credit；Status: Experimental）: https://arxiv.org/abs/2602.23440
- DSDR（correct-mode diversity；Status: Experimental）: https://arxiv.org/abs/2602.19895
- ACE（confidence-shifted negative correction；Status: Experimental）: https://arxiv.org/abs/2602.21420
- PyVision-RL（interaction-budget reward；Status: Experimental）: https://arxiv.org/abs/2602.20739
- Tool-R0（co-evolving curriculum and solver roles；Status: Experimental）: https://arxiv.org/abs/2602.21320
- EMPO²（temporary memory scaffold and policy internalization；Status: Experimental）:
  https://arxiv.org/abs/2602.23008
- CUDA Agent（executable kernel environment and staged warm-up；Status: Experimental）:
  https://arxiv.org/abs/2602.24286
- BandPO（Status: Experimental）: https://arxiv.org/abs/2603.04918
- Hindsight Credit Assignment Policy Optimization（Status: Experimental）: https://arxiv.org/abs/2603.08754
- MicroCoder-GRPO / Breaking Training Bottlenecks（Status: Experimental）: https://arxiv.org/abs/2603.07777
- Code-A1（co-evolving code/test policies；Status: Experimental）: https://arxiv.org/abs/2603.15611
- TRUST-SQL（phase-specific Agent credit；Status: Experimental）: https://arxiv.org/abs/2603.16448
- Complementary Reinforcement Learning（actor/extractor co-evolution；Status: Experimental）:
  https://arxiv.org/abs/2603.17621
- Nemotron-Cascade 2（staged domain RL 与 on-policy distillation；作者实验边界）:
  https://arxiv.org/abs/2603.19220
- ProRL Agent（rollout service boundary；Status: Experimental）: https://arxiv.org/abs/2603.18815
- Reintroducing Markov States（explicit environment state；Status: Experimental）:
  https://arxiv.org/abs/2603.19987
- On the Direction of RLVR Updates（Status: Experimental；signed token update direction）:
  https://arxiv.org/abs/2603.22117
- Sparse but Critical（Status: Experimental；distribution divergence 与 bounded intervention）:
  https://arxiv.org/abs/2603.22446
- CCPO（Status: Experimental；role-level counterfactual credit）: https://arxiv.org/abs/2603.21563
- UniGRPO（Status: Experimental；text/flow joint trajectory 的 typed credit）:
  https://arxiv.org/abs/2603.23500
- PEPO（Status: Experimental；perception/exploration token credit）: https://arxiv.org/abs/2603.22847
- Composer 2（Versioned Vendor Evidence；asynchronous multi-scaffold policy identity）:
  https://arxiv.org/abs/2603.24477
- KAT-Coder-V2（Status: Experimental；turn-ratio、MoE estimator 与 tree trajectory training）:
  https://arxiv.org/abs/2603.27703
- DRPO（Status: Experimental；越界后仍保留有界纠正信号）: https://arxiv.org/abs/2606.09821
- APPO（Status: Experimental；共享前缀后的 decision-branch counterfactual credit）:
  https://arxiv.org/abs/2606.12384
- OPD²（matched-base policy-delta distillation；Status: Experimental）:
  https://arxiv.org/abs/2607.15161
- P-OPD（proxy relative-update artifact 与 primary acceptance；Status: Experimental）:
  https://arxiv.org/abs/2607.11505v1
- Multi-turn dual reward normalization（immediate / future-return branch；Status: Experimental）:
  https://arxiv.org/abs/2607.11070v1
- Provenance-guided earliest-exposure credit（relevance 不是 causal credit；Status: Experimental）:
  https://arxiv.org/abs/2607.11172v1
- When Does Muon Help Agentic Reinforcement Learning?（optimizer/update-scale/sharding contract；
  Status: Experimental）: https://arxiv.org/abs/2607.16169
- CROP（paraphrase-calibrated counterfactual relevance for selective OPD；Status: Experimental）:
  https://arxiv.org/abs/2608.13387
- R2-OPD（reasoning-progress-aware segment masking；Status: Experimental）:
  https://arxiv.org/abs/2608.19408

W32 primary-source cases：

- SMRC-SD（state-matched contextual distillation；Status: Experimental）: https://arxiv.org/abs/2608.05219
- PIRL（prompt-robust multimodal RLVR；Status: Experimental）: https://arxiv.org/abs/2608.08802
- Intern-S2-Preview technical report（partial rollout、online draft、typed process credit；No Change /
  Source-family synthesis）: https://arxiv.org/abs/2608.13505
- SEED（policy-synchronous hindsight skill distillation；Status: Experimental）:
  https://arxiv.org/abs/2607.14777
- Distilled Reinforcement Learning（positive-advantage teacher weighting / negative reset；Status: Experimental；受限 math/code recipe）:
  https://arxiv.org/abs/2607.17247v1
- Stale but Stable / SAT（exact v1；Status: Experimental）：https://arxiv.org/html/2607.18722v1
  - 证据边界：Qwen3-30B-A3B 数学 RL、30,712 prompts、4096 responses/iteration、544 iterations、lag 1/8；event-time GradLoc repo commit 早于论文，不能证明 SAT artifact 已公开。

### Daily integration evidence trace

<!-- daily-books-trace:SF-2026-ARXIV-2607-25369:start -->
- `SF-2026-ARXIV-2607-25369` — Daily [2026-07-29](../../papers/2026/07/29/README.md)；primary `arXiv:2607.25369v1`；正文锚点“跨步骤依赖需要保留 Episode Identity”。本章吸收 episode-preserving sampler、stage-local reward 与有界 episode credit 的组合边界；单数据集、单模型和单卡实验不证明 reward broadcast 是逐步因果 attribution。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25369:end -->

#### Source-specific Review notes

- SF-2026-ARXIV-2606-25178: `arXiv:2606.25178v1`; exact-v1 URL=`https://arxiv.org/html/2606.25178v1`; Method=`https://arxiv.org/html/2606.25178v1 — §3 Method; Gradient-Based Transferability; Curriculum Algorithm`; Evaluation=`https://arxiv.org/html/2606.25178v1 — §4 Experiments; B Implementation/Evaluation Details`; Non-proof=`六域、Qwen3-1.7B/Llama3.2-3B 与 <1% overhead 不证明更大模型、non-verifiable reward 或 adversarial domain；gradient conflict 不稳定时回退 proportional/hand-designed mix。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-26027**：Primary `arXiv:2606.26027v1`；Method `https://arxiv.org/html/2606.26027v1 — §4 Method; 4.2 catastrophic collapse; 4.4 supervisory fixes`；Evaluation `https://arxiv.org/html/2606.26027v1 — §5 Experiments; 5.1 Dataset and Models; D Detailed Evaluation`；未证明边界 `https://arxiv.org/html/2606.26027v1 — §B Training Details; C Qwen3 Training; E Training Dynamic`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-05—08）

<!-- daily-books-trace:SF-2026-ARXIV-2605-06078:start -->
- `SF-2026-ARXIV-2605-06078` — Daily `2026-05-08`；primary `arXiv:2605.06078v1`；Books review `books-review:SF-2026-ARXIV-2605-06078`。

  **已吸收的语义增量：** Milestone boundary 作为 terminal reward 与逐 action causal credit 之间的中间粒度，并冻结 environment-owned milestone identity。
<!-- daily-books-trace:SF-2026-ARXIV-2605-06078:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2605-06200:start -->
- `SF-2026-ARXIV-2605-06200` — Daily `2026-05-08`；primary `arXiv:2605.06200v1`；Books review `books-review:SF-2026-ARXIV-2605-06200`。

  **已吸收的语义增量：** `(prompt, turn-index)` 可作为 process-credit 的受限 grouping key，但不能冒充真实 state equivalence；membership 与 optimizer 权限必须分离。
<!-- daily-books-trace:SF-2026-ARXIV-2605-06200:end -->

<!-- daily-books-trace:SF-DEEP-RESEARCH-RUBRIC-RL:start -->
- `SF-DEEP-RESEARCH-RUBRIC-RL` — Daily `2026-06-02`；primary `arXiv:2606.01091v1`；正文锚点“Evidence-derived Rubric 是版本化 Reward State”。

  **已吸收的语义增量：** DR-Rubric retrieves external evidence, synthesizes atomic verifiable constraints, scores policy outputs against that rubric, and feeds the result into group-relative reinforcement learning; rubric provenance, granularity, bootstrap version, and polarization therefore become reward-state and stopping-contract inputs rather than free-form judge text. 证据边界：Results are bounded to the reported research-agent tasks, models, search environment, and bootstrap depth; external evidence may be incomplete or stale, generated constraints can be wrong, and later bootstrap steps polarize and collapse rather than guaranteeing self-improvement.
<!-- daily-books-trace:SF-DEEP-RESEARCH-RUBRIC-RL:end -->

<!-- daily-books-trace:SF-STRAGGLER-AWARE-RL-GROUP:start -->
- `SF-STRAGGLER-AWARE-RL-GROUP` — Daily `2026-06-02`；primary `arXiv:2606.02218v1`；正文锚点“同步 Group Size 也可以由 Straggler Risk 有界调节”。

  **已吸收的语义增量：** 增加在保持同步 on-policy 下按 posterior straggler risk 动态选择 group size。
<!-- daily-books-trace:SF-STRAGGLER-AWARE-RL-GROUP:end -->

<!-- daily-books-trace:SF-ASYMPO:start -->
- `SF-ASYMPO` — Daily `2026-06-03`；primary `arXiv:2606.03070v1`；2026-06-04补Jun03具名纠错；Books Decision=`暂缓 — 中心桥争议隔离，非已有覆盖`。

  原覆盖映射不成立：正样本使用当前概率、负样本仍用behavior ratio的分支，不等于本v1按整条response平均NLL的stop-gradient归一化。v1局部forward零和与surrogate梯度式不证明off-policy偏差已校正或异步稳定，PPO clipped surrogate也不自动满足其真实ratio有界假设；相关经验结果保留受测math/配置边界，不作普遍稳定证书。v2正式withdrawn不入选或采用，不扩说v1全稿撤回；v3有PDF且incorrectproof comment仍在，不认证已修复。未发现依赖其证明的独立机制正文，本次不改上述通用clipping/freshness原则；需明确勘误、受影响证明/实际稳定化目标与独立复核后才重开正面采用。
<!-- daily-books-trace:SF-ASYMPO:end -->


<!-- daily-books-trace:SF-2026-ARXIV-2606-15455:start -->
- `SF-2026-ARXIV-2606-15455` — Daily `2026-06-14`；primary `arXiv:2606.15455v1`；Books review `books-review:SF-2026-ARXIV-2606-15455`。

  **已吸收的语义增量：** RLVR 的 diversity collapse 应按 problem saturation/overtraining 解释，并用 zero-success/boundary contribution gate 决定哪些题继续更新。
<!-- daily-books-trace:SF-2026-ARXIV-2606-15455:end -->


<!-- daily-books-trace:SF-2026-ARXIV-2606-21090:start -->
- `SF-2026-ARXIV-2606-21090` — Daily `2026-06-18`；primary `arXiv:2606.21090v1`；Books review `books-review:SF-2026-ARXIV-2606-21090`。

  **已吸收的语义增量：** post-training control loop 应分别持有 campaign-level memory、within-campaign early stop 与 optimizer；峰值 checkpoint 必须先于最终 collapse 被保存和晋级。
<!-- daily-books-trace:SF-2026-ARXIV-2606-21090:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21884:start -->
- `SF-2026-ARXIV-2606-21884` — Daily `2026-06-21`；primary `arXiv:2606.21884v1`；Books review `books-review:SF-2026-ARXIV-2606-21884`。

  **已吸收的语义增量：** 对 deterministic generator 构造 solver-grounded CoT 后，区分 forward-derivable procedure 与 information-free backtracking search；不可忠实前向化的 search 应外置为 catalog/search，再让模型做 bounded verification。
<!-- daily-books-trace:SF-2026-ARXIV-2606-21884:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-22043:start -->
- `SF-2026-ARXIV-2606-22043` — Daily `2026-06-21`；primary `arXiv:2606.22043v1`；Books review `books-review:SF-2026-ARXIV-2606-22043`。

  **已吸收的语义增量：** multimodal RLVR 的 answer reward 会先强化语言 shortcut，再在足够视觉证据/奖励强度下发生 watching transition；应监控 visual reliance 并在形成窗口干预。
<!-- daily-books-trace:SF-2026-ARXIV-2606-22043:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-22164:start -->
- `SF-2026-ARXIV-2606-22164` — Daily `2026-06-21`；primary `arXiv:2606.22164v1`；Books review `books-review:SF-2026-ARXIV-2606-22164`。

  **已吸收的语义增量：** 多轮 RL 的难度由 decision density ρ 而非 raw horizon 单独决定；routine reward-equivalent turns 给 trajectory estimator 增方差但不增期望 signal，低 ρ 时需要 turn-level critic/credit。
<!-- daily-books-trace:SF-2026-ARXIV-2606-22164:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-06987:start -->
- `SF-2026-ARXIV-2607-06987` — Daily `2026-07-09`；primary `arXiv:2607.06987v1`；Books review `books-review:SF-2026-ARXIV-2607-06987`。

  **已吸收的语义增量：** 新增证据边界：For positive advantages, UP replaces the stale rollout ratio with πθ divided by a stop-gradient copy of itself. Its forward value is one while its gradient is the current-policy REINFORCE gradient, so the positive branch no longer hits the usual upper clipping ceiling. The negative branch retains a conventional bounded ratio/KL safeguard, making the change asymmetric rather than removing stability controls globally. 该 delta 已进入 `books/part-04-training-system/33-grpo.md#L151`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-06987:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-11070:start -->
- `SF-2026-ARXIV-2607-11070` — Daily `2026-07-14`；primary `arXiv:2607.11070v1`；Books review `books-review:SF-2026-ARXIV-2607-11070`。

  **已吸收的语义增量：** 新增证据边界：DC-GRPO decomposes centered discounted return into separately normalized immediate-reward and future-return deviations, then recombines them so turns do not inherit one undifferentiated trajectory advantage. 该 delta 已进入 `books/part-04-training-system/33-grpo.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-11070:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-11172:start -->
- `SF-2026-ARXIV-2607-11172` — Daily `2026-07-14`；primary `arXiv:2607.11172v1`；Books review `books-review:SF-2026-ARXIV-2607-11172`。

  **已吸收的语义增量：** 新增证据边界：A verifier maps each supported atomic evidence item to the earliest search/read step that exposed the cited document; sign-preserving modulation amplifies credited positive steps and shields them from uniform negative penalty. 该 delta 已进入 `books/part-04-training-system/33-grpo.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-11172:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-11505:start -->
- `SF-2026-ARXIV-2607-11505` — Daily `2026-07-14`；primary `arXiv:2607.11505v1`；Books review `books-review:SF-2026-ARXIV-2607-11505`。

  **已吸收的语义增量：** 新增证据边界：A smaller proxy explores with GRPO; relative policy update signals are extracted, anchor-calibrated across model scales and applied to a larger primary with a signal-guided objective. 该 delta 已进入 `books/part-04-training-system/33-grpo.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-11505:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-13124:start -->
- `SF-2026-ARXIV-2607-13124` — Daily `2026-07-16`；primary `arXiv:2607.13124v1`；Books review `books-review:SF-2026-ARXIV-2607-13124`。

  **已吸收的语义增量：** 新增证据边界：On-policy distillation evaluates a frozen pre-pruning teacher on student samples; repetition/truncation feedback and two EMAs shrink early horizons then restore long generation as recovery improves. 该 delta 已进入 `books/part-04-training-system/33-grpo.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-13124:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-13399:start -->
- `SF-2026-ARXIV-2607-13399` — Daily `2026-07-16`；primary `arXiv:2607.13399v1`；Books review `books-review:SF-2026-ARXIV-2607-13399`。

  **已吸收的语义增量：** 新增证据边界：OPD is an exploration catalyst on student-owned on-policy states, not a capacity creator; teacher/student mismatch and length aggregation can corrupt the guidance signal. 该 delta 已进入 `books/part-04-training-system/33-grpo.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-13399:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-14777:start -->
- `SF-2026-ARXIV-2607-14777` — Daily `2026-07-17`；primary `arXiv:2607.14777v1`；Books review `books-review:SF-2026-ARXIV-2607-14777`。

  **已吸收的语义增量：** 新增证据边界：Direct Evolution: sparse outcome RL/static skills -> policy-synchronous hindsight-skill on-policy distillation 该 delta 已进入 `books/part-04-training-system/33-grpo.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-14777:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-17247:start -->
- `SF-2026-ARXIV-2607-17247` — Daily `2026-07-20`；primary `arXiv:2607.17247v1`；Books review `books-review:SF-2026-ARXIV-2607-17247`。

  **已吸收的语义增量：** 新增证据边界：outcome-only RL/unconditional OPD -> sign-authorized teacher weighting 该 delta 已进入 `books/part-04-training-system/33-grpo.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-17247:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-18722:start -->
- `SF-2026-ARXIV-2607-18722` — Daily `2026-07-22`；primary `arXiv:2607.18722v1`；Books review `books-review:SF-2026-ARXIV-2607-18722`。

  **已吸收的语义增量：** 新增证据边界：SAT derives a detached sampled log-ratio, computes a batch-relative high-tail quantile, and contracts only the sign-selected outward side of PPO's interval. It is a drop-in sampled-surrogate change: the adaptive interval is contained in PPO's, pull-back updates are unchanged, and the objective differs only in the newly clipped outward band. 该 delta 已进入 `books/part-04-training-system/33-grpo.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-18722:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-23771:start -->
- `SF-2026-ARXIV-2607-23771` — Daily `2026-07-28`；primary `arXiv:2607.23771v1`；Books review `books-review:SF-2026-ARXIV-2607-23771`。

  **已吸收的语义增量：** 新增证据边界：Multi-controller sampling and turn-level GRPO train the policy against a vocabulary of inference-time controller/module compositions. 该 delta 已进入 `books/part-04-training-system/33-grpo.md#L1115`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-23771:end -->

- `SF-2026-ARXIV-2604-18892`（Experimental）：[exact-v1](https://arxiv.org/html/2604.18892v1)，Daily 2026-04-22；§3.1–3.3/Eqs1–8及§4.3。正确子集tie-aware居中与完整GRPO组advantage分责，Eq7零/单correct辅助归零；text-only judge不是visual truth/因果credit，负aux不是总reward负。Qwen2.5-VL7B/ViRL/rollout8及五benchmark各500；任务退步、judge额外成本及hardware/precision/SLO未披露保留。6分具体缺口深入，root必要源/actual owner/literal独立采用通过；apr01 已顺读实际正文及前后交接并通过写后复核，见 [04/22 写后记录](../../papers/2026/04/_sources/daily-20260422/V3_APR01_18892_WRITE_AFTER.md)；未复现实验。

<!-- daily-books-trace:SF-2026-ARXIV-2605-02178:start -->
- `SF-2026-ARXIV-2605-02178` — Daily `2026-05-05`；primary `arXiv:2605.02178v1`；Books review `books-review:SF-2026-ARXIV-2605-02178`。

  **写回边界：** exploration progress 只获得 token-level intervention 与 turn-level resample/cancel 的采样控制权；group builder 必须冻结最终 membership，uncertainty 不得冒充 outcome verifier，late-reward 或校准不足时回退完整 rollout。
<!-- daily-books-trace:SF-2026-ARXIV-2605-02178:end -->

- `SF-2026-ARXIV-2603-02637` — Daily `2026-03-05`；[StitchCUDA exact-v1](https://arxiv.org/html/2603.02637v1) §3.2.1–3.2.2/Eq2、§4.2–4.3、Appendix C.1.1/C.2.1/C.3–C.4。6分具体知识缺口深入；采用单轮生成/反馈修复支持集与 correct/nonhack/rubric 分责，不采用无 reward hacking、任意程序正确或 surrogate 等价保证。Qwen3-32B、400样本、LoRA128/group8，测试最多15轮best runtime；无rubric同数据/参数却增加128→160 H200-hour估算/计量预算，完整15轮基线耗时为估算。正文训练约4GPU×20h与AppC160h口径不统一，不作统一降本比。作者必要源与窄正文/邻接检查完成；root已实际对读必要原文、新增两段与邻接，非作者POST通过，未复现或审读artifact。

- `SF-2026-ARXIV-2512-24618` — Daily `2026-01-02`；[Youtu-LLM exact-v1](https://arxiv.org/html/2512.24618v1) §4.2.2/Fig13及CF-GRPO公式。7分只采用prompt-level drift整组admission→条件 \(P(X\mid K<\tau)\) 目标，与importance correction分离。有限估计、拒收切片及丢样/重采成本保留；原节未给硬件、group数值与完整消融预算，不采用普遍FP16优势、原人口无偏或收敛保证。未运行代码或复现实验；root非作者已实际核必要原源、两段正文及前后衔接，写后通过。

- `SF-2026-ARXIV-2602-03507` — Daily `2026-02-05`；[FaithRL exact-v1](https://arxiv.org/html/2602.03507v1) §3.1–3.2、§4.2.2/Eq10及结果表、§5.5与必要A.6/G.1/G.3。6分具体gap深入仅采用signed advantage对evidence-supported span的方向性权重；gold decomposition/数学参考steps属离线条件，外部attribution不认证内部faithfulness。Qwen MuSiQue正确率75.7低于GRPO79.4，THS面积改善不是全Pareto；不把idealized evidence⇔answer或Appendix轨迹公式授为tokenwise GRPO必无幻觉。未复现；root已实际核必要源/owner及195行正文/187–202邻接与末注，写后复核通过；日级Gate待验。

- `SF-2026-ARXIV-2602-03025` — Daily `2026-02-05`；[RC-GRPO exact-v1](https://arxiv.org/html/2602.03025v1) §3.1–3.3/Eq、§4.3 Tables2/3/Q4。6分具体gap深入仅采用RCTP接口预训练、固定mode混采与同verifier/group normalization/current-old同mode ratio分账；部署high mode不等混合分布或全成功。期望variance假设不授每组非零/无偏，Table3无RCTP反侧和额外轨迹准备成本保留，entropy因果不采；未运行代码/复现。root已实际核必要源与owner及394行正文、387–401邻接与末注，写后POST通过；日级Gate待验。

- `SF-2026-ARXIV-2512-24873` — Daily `2026-01-02`；[Let It Flow: Agentic Crafting on Rock and Roll — Building the ROME Model within an Open Agentic Learning Ecosystem exact-v1](https://arxiv.org/html/2512.24873v1) §3.2.4.1–4/Eq5–7与rollback/anchor位置、§3.3.1。6分具体chunk-credit gap深入，仅承载chunk discount、几何均值非完整概率比、mismatch筛选人口与teacher prefix训练权限/预算；不授无偏off-policy、scale均衡、部署可得正确prefix或配方单机制因果收益。未运行代码；root必要源/owner写前通过，实际正文/邻接写后经root非作者实际复核通过。

- `SF-2026-ARXIV-2512-24271` — Daily `2026-01-02`；[Taming Hallucinations: Boosting MLLMs’ Video Understanding via Counterfactual Video Generation exact-v1](https://arxiv.org/html/2512.24271v1) §4.2/Eq6/8/9、alpha重权、§5/Tables3–4与B.10–15。6分paired-domain proxy gap深入，L1优势等权不授真实gradient等权、binary/format条件分账；Eq9/B10乘G与B15除G冲突隔离实现权限，同G比率可消不否全部经验。未运行代码；root必要原源/owner通过，实际正文/前后邻接及末注写后经root非作者复核通过。

- `SF-2026-ARXIV-2602-04284` — Daily `2026-02-06`；[AgentOmit exact-v1](https://arxiv.org/html/2602.04284v1) 必要方法、训练与直接反侧。原2+2+2=6，具体original-view omit决策与compressed successor概率账gap深入；counterfactual preparation、observation loss mask与正确性筛选分权。Eq4零概率/优化reference不授最优policy KL或无reward hacking；不采未对齐预算的headline。部署view/old-logprob guard为工程推导，未声称作者已验证。未运行代码/复现；jan01_v3实际必要原源/owner写前通过，root授窄锁；root实际新增正文/前后邻接及末注POST通过，日级Gate未验。

- `SF-2026-ARXIV-2601-07182` — Daily `2026-01-14`；[PRPO exact-v1](https://arxiv.org/html/2601.07182v1) §3/4/6/7、Appendix B/C。2+2+2=6，只采用entropy分段PRM局部项与outcome trajectory shift分责；固定0.5/0.289是uniform prior尺度非实际概率校准，entropy峰非语义oracle，不采用未完成的collapse保证。8H200policy+8H200PRM，batch128/8rollouts/2048tokens、MATH12k，early-stop epochs不同；MATH greedy与AMC/AIME32次平均不同人口。random/uniform分段反侧、AIME2025反退及step46.8→80.8/84的PRM成本保留，非同总预算普胜；精度、完整成本未披露。未运行代码/复现；root 必要原源与实际 owner 写前通过，root 已实际顺读正文/前后邻接/末注，非作者 POST 通过，日级 Gate 待验。

- `SF-2026-ARXIV-2601-08763` — Daily `2026-01-15`；[Rewarding Rare exact-v1](https://arxiv.org/html/2601.08763v1) §3.2–3.4/Eq4–5、§4.4/Table1与Limitations。2+1+2=5，具体signed advantage局部簇频率重权gap深入；不授全局新颖性、语义entropy、正确稀有样本专属bonus或token credit。Qwen2.5-7B/Qwen3-8B/Olmo3-7B与较大judge、rollout8；20题coverage对照INSTRUCT非GRPO，聚类误差、分组依赖与judge成本保留，完整训练成本未披露。未运行代码/复现；root必要原源/现owner写前通过并授窄锁，作者已核实际两段及前后交接，root已实际核正文、前后交接与末注，非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2601-08274` — Daily `2026-01-15`；[DART exact-v1](https://arxiv.org/html/2601.08274v1) §2.1–2.2/Eq1–7、§5.2–5.4/Table2、AppA3/A4。2+2+2=6，tool-hint conditional-tree credit gap深入；不授iidGRPO、工具因果真值、Eq7完整梯度实现或普胜。15叶估值/8训练sample非同总compute、GPQA扩大树反退及sandbox截断保留；未运行代码或复现。root必要原源/现owner写前通过并授窄锁，root实际正文/前后邻接及末注非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2601-09085` — Daily `2026-01-16`；[exact-v1](https://arxiv.org/html/2601.09085v1)，必要原段见本日PRIMARY/EVIDENCE。5分MMR改变reward而非过滤的具体gap深入；同correctness组亦可能新advantage，std/sigmoid依reward尺度。Embedding成本、后验peak预算与1.5B反侧保留，不采scale-invariant/无配置成本或70%收益保证。root必要源/owner写前通过，root actual正文/邻接与末注POST通过，λ措辞单点亦实际确认，锁释放；未运行artifact或复现。

- `SF-2026-ARXIV-2602-06422` — Daily `2026-02-10`；[TurningPoint-GRPO exact-v1](https://arxiv.org/html/2602.06422v1) §5.1–5.3/§6.1–6.3/Table1与AppB/C/D。6=2+2+2，inner critic之外ODE-completed endpoint差额与terminal替换的具体gap深入；不授ODE条件均值、无偏或causal credit。32H20/SD3.5M LoRA/512/train10-test40/G24、KL/无KL人口、window4/噪声反侧及额外sampling/reward成本分开；precision/seed/SLO未披露，未核artifact或复现。root必要原源/owner写前通过，root实际L255–274正文邻接及末注2711非作者POST通过，锁释放；不授日级Gate。

- `SF-2026-ARXIV-2601-10094` — Daily `2026-01-17`；[V-Zero exact-v1](https://arxiv.org/html/2601.10094v1) §3.2–3.3/4.1–4.3/§6及A1–3。6分双track课程提案与filtered pseudo-label具体gap深入；同源票数/格式不授真值，3B轮2退步与4K/额外feedbackGPU/rollout成本近正文。未核实现或复现；root必要原源/owner写前通过，root实际两段/前后邻接及末注非作者POST通过，窄锁释放；日级Gate未授。

- `SF-2026-ARXIV-2601-10201` — Daily `2026-01-17`；[PRL exact-v1](https://arxiv.org/html/2601.10201v1) Algorithm1、Table4/5/6。7分仅采用 current-policy stopgrad suffix-logratio credit 控制接口；非 PRM/最优恒等或未核 AppendixA proof，body beta 与算法 KL0、粒度反退/配置成本近正文。未核实现或复现；root必要原源/owner写前通过，root实际两段/前后邻接及末注非作者POST通过，窄锁释放；日级Gate未授。

- `SF-2026-ARXIV-2601-09981` — Daily `2026-01-17`；[DR2Seg exact-v1](https://arxiv.org/html/2601.09981v1) §3.3 Eq1–8、§4.1–4.3/Table3–6。2+2+2=6，conditional description reward 的具体 gap 深入；second pass用gold，不授faithfulness因果或线上verification，length绝对anchor/group全失败disable及局部退步、训练双pass费用相邻。不采§3.4宽理论。未核实现或复现；root必要原源/owner写前通过，root已实际核两段/前后邻接与末注，非作者POST通过，窄锁释放；日级Gate未授。

- `SF-2026-ARXIV-2601-09609` — Daily `2026-01-16`；[DPWriter exact-v1](https://arxiv.org/html/2601.09609v1) §4–6/Table1–3/AppA。2+2+2=6，分段 expand/select sampler lineage 与 gated diversity reward 的具体 gap 深入；选后 group 非 iid、likelihood ratio 不授原目标无偏，规划格式/SFT/完整候选与 embedding 成本及局部反侧相邻。不授生成语义等价、普遍创造力或免费分支；未核 artifact/复现。root 必要源/owner写前通过；实际两段与前后邻接L565–586及本末注由 root 非作者 POST 通过，窄锁释放；日级 Gate 未授。

- `SF-2026-ARXIV-2602-06462` — Daily `2026-02-10`；[DiSPO exact-v1](https://arxiv.org/html/2602.06462v1) §3/Alg1、§4与A1.1必要归一化/采样条件、§5.1–5.6 Tables1–3及AppB配置。6=2+2+2，冻结masked-state全填支路与仅actionable位置credit的具体gap深入，仅采用Experimental经验接口；不授实际policy-gradient无偏/普遍variance theorem，surrogate normalization/branch law/group-baseline条件未桥接，理论子命题不采用。LoRA128/alpha64、4H10094GB、256tokens局部任务；更多Z/部分任务反退、约0.4倍吞吐与额外reward/surrogate成本近正文，Sudoku wallclock不外推全任务。seed/precision/完整配置未披露，未核实现或复现。root必要原源/当前owner写前通过并授窄锁，root实际正文L2269/2271、前后2258–2277与末注2741非作者POST通过，锁释放；不授日级Gate。

- `SF-2026-ARXIV-2602-06717` — Daily `2026-02-10`；[F-GRPO exact-v1](https://arxiv.org/html/2602.06717v1) §3.1/Eq9–11、§3.2/4、Table3与AppF2/H/I。6分深入仅采用固定policy/iid二值采样中mixed availability与同prompt rare-correct coverage的概率区别及评价分账，不授共享参数长期收敛或真实tail标签认证。Focal成功率重权只是受限案例：pass@1/pass@256非单调，基础模型NLL代理、γ搜索与额外采样成本保留；16H100数学实验不作同总预算普胜。未运行代码/复现；root必要源/具体owner写前通过，root已实际顺读两段正文、前后邻接与末注，非作者POST通过，窄锁释放；日级Gate未授。

- `SF-2026-ARXIV-2602-09578` — Daily `2026-02-12`；[FlexMARL exact-v1](https://arxiv.org/html/2602.09578v1) §3–4、Table2/3、§8.1–8.2/8.6–8.7、§9。2+2+3=7，仅采用完整 group/reward 条件下 microbatch 梯度提前与 global optimizer commit 的分界；不授数值等价、任务质量/收敛或跨硬件稳定性。root 必要 source→owner 写前核通过授窄锁；root 已实际核正文、前后邻接及本末注，非作者 POST 通过，窄锁释放。未运行代码/复现，非日级 Gate。

- `SF-2026-ARXIV-2602-10090` — Daily `2026-02-12`；[AWM exact-v1](https://arxiv.org/html/2602.10090v1) §3.3.1、Table6/7、B.2、Limitations。2+1+3=6，具体 reward/context 缺口深入，仅采用幂等 no-op false-negative、wrong-entity false-positive 与 history-limit 训练评估对齐；hybrid 非全项严格更优，Table7 仅 4B，runtime repair 不授语义真值。root 必要 source→owner 写前核通过授窄锁；root 已实际核正文、前后邻接及本末注，非作者 POST 通过，窄锁释放。未复现，非日级 Gate。

- `SF-2026-ARXIV-2602-09598` — Daily `2026-02-12`；[ELPO exact-v1](https://arxiv.org/html/2602.09598v1) §4.1–4.4/Alg1、C/E/F及必要评价/限制。2+2+3=7，仅采用有限 recoverability 二分提案、branch/trajectory credit 与 critical-suffix lower clip；不授真实 first-error、无解边界、同 rollout 等总预算或稳定性，表文矛盾保留。root 必要 source→owner 写前核通过并授窄锁；root 已实际核两段、邻接及本末注，非作者 POST 通过，窄锁释放。未运行代码/复现，非日级 Gate。

- `SF-2026-ARXIV-2601-15625` — Daily `2026-01-24`；[Fission-GRPO v1](https://arxiv.org/html/2601.15625v1) §3.3/4.1/4.4–4.6，7分必要深入。采用失败轨迹与诊断feedback改变current-policy重采group条件，与prompt-only replay/peer-conditioned OPD分责；GT simulator是训练特权、LIFO非严格on-policy、额外rollout成本近正文。root 必要原源/owner写前通过并授窄锁，正文L447/前后邻接与末注root POST通过、锁释放；未核代码或复现。

- `SF-2026-ARXIV-2602-09331` — Daily `2026-02-12`；[Counterfactual Credit exact-v1](https://arxiv.org/html/2602.09331v1) §3–5/Tables1–3/7/A。2+2+2=6，具体owner差额深入：span placeholder原answer概率drop重权原advantage，OOD dependency非causal/正确性；负adv与forward32–74%费用近正文；未核实现或复现。必要source独立通过、root实际owner写前通过；实际正文、邻接与末注经root非作者POST通过，窄锁释放；非日级Gate。

- `SF-2026-ARXIV-2602-10520` — Daily `2026-02-13`；[RLTT exact-v1](https://arxiv.org/html/2602.10520v1) §2–3、Table1/3与AppA必要配置。2+1+2=5，具体owner差额深入：区分 emitted-token / latent-loop 两轴、terminal backprop 与直接 per-loop surrogate；GT outcome、terminal KL、非真实因果 credit 和额外 log-probability memory / packing 边界在正文，不采用token-hitting定理或无 verifier / 通用同成本提升。必要原源和实际owner经root非作者PRE通过；实际两段、前后衔接及末注经root非作者POST通过，窄锁释放，不授日级。未核代码或复现。

- `SF-2026-ARXIV-2602-10231` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.10231v1)，必要方法/关键评价/直接反侧见本日 V3_EVIDENCE_SIX；2+1+2=5，具体owner差额深入。只采用prefix-conditional value/outcome分箱充分性及self-inclusion bias，不授无偏或真实credit。root实际必要原源与current owner/邻接PRE通过；root实际正文、前后邻接与末注非作者POST通过，窄锁释放，日级未授；未运行代码或复现实验。

- `SF-2026-ARXIV-2602-10693` — Daily `2026-02-13`；[VESPO exact-v1](https://arxiv.org/html/2602.10693v1) §3/AppB、Table1–2/§4.6/F。2+2+2=6，proposal与sign-kernel接口差额定点深入；正支持与可行约束、detached weight≠无偏梯度、表格/sign解释冲突与数值一致性成本近正文，不采用全方差/无限stale保证。root必要原源与current owner/邻接PRE通过授窄锁；root已实际核正文、前后邻接与末注，非作者POST通过（Ch24 noise-to-intermediate定点措辞已同步），窄锁释放，不授日级。未核代码或复现。

- `SF-2026-ARXIV-2602-11128` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.11128v1)；§2–5、B/C与D1必要人口递推。2+2+2=6，binary有效系数/更新轴与稀有命中成本代理的clock差额深入；不采Eq13首行normalizer、统一batch/clip或现实compute最优。root必要原源/现owner邻接PRE通过并授Ch33窄锁；root已实际顺读两段正文/邻接与末注，非作者POST通过，窄锁释放，未核代码/复现，日级未授。

- `SF-2026-ARXIV-2602-13407` — Daily `2026-02-18`；[On-Policy SFT exact-v1](https://arxiv.org/html/2602.13407v1) §3.1–3.2/Eq4–9、§4/5 与 Appendix C。2+1+2=5，具体 owner 差额受影响深入；仅采二元正确/长度 admission、固定本轮 rollout 的单 update weighted CE 条件与下一轮刷新，保留 KL 其他用途、温度/长度 collapse、所测模型/数学人口与训练/推理硬件边界。root 必要原源与实际 owner/相邻 PRE 通过；实际两段、完整邻接与末注 root 非作者 POST 通过，窄锁释放，日级未验。未运行实现或复现实验。

- `SF-2026-ARXIV-2602-12342` — Daily `2026-02-17`；[Intrinsic Credit Assignment exact-v1](https://arxiv.org/html/2602.12342v1) §2–4/Eq1–4、§5.1/8 与 A.1/F.1。2+2+2=6，target likelihood difference→positive reward→turn信用具体owner差额定点深入；只采已知训练标签proxy与尺度/多解/extra scoring回退，不授Bayesian真值、potential不变性、无偏或真实客服保证。正文/附录test规模与4B成功率冲突不合并，reward与granularity联动、效率惩罚及基线调参边界保留。root必要原源/现owner PRE通过，作者已读实际两段/完整邻接，root已实际顺读正文/完整邻接及末注，非作者POST通过，窄锁释放；未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-12351` — Daily `2026-02-17`；[LongNav-R1 exact-v1](https://arxiv.org/html/2602.12351v1) III-C/IV-B、V-C/TableIII 与 VII-B。2+2+2=6，时间核baseline/whole-own-trajectory exclusion与陈旧支持具体owner差额深入；仅采时间特征、支持身份与staleness–variance取舍，不采用原文return求和的下标歧义作精确执行配方，不授任意无偏、全horizon更优、实时或constant KV。dense-vs-sparse混杂及50–200步反侧保留。root必要原源/TableIII/VII-B与现owner PRE通过；实际窄写两段，作者顺读完整邻接，root已实际顺读正文/完整邻接及末注，非作者POST通过，窄锁释放；未核代码/复现，非日级Gate。

- `SF-2026-ARXIV-2602-13953` — Daily `2026-02-18`；[QuRL exact-v1](https://arxiv.org/html/2602.13953v1) Eq6–12与§5必要配置/反侧。2+2+2=6，TIS/clipping与量化更新分辨率具体差额深入；不授最终无偏、任意optimizer的s²保证或推理QPS等于RL端到端收益。root必要原源/actualowner PRE通过，实际两段/邻接与末注经root非作者POST通过，窄锁释放；未核实现或复现，非日级验收。

- `SF-2026-ARXIV-2602-12662` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12662v1) §3/Eqs1–6、§4/Table2。2+1+2=5，成功 same-action 条件下 thinking-depth 重分配的具体差额深入；不授 action logprob 真值或总梯度守恒，失败扩展/CoSFT及长度反侧近正文。root必要原源/actual owner PRE与实际正文/完整邻接/末注非作者POST通过，锁释放；未核代码或复现，非日级验收。

- `SF-2026-ARXIV-2602-12526` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12526v1) §4/Eq3–9、§5/Tables2–6 与必要 A 配置；2+1+2=5，reference-relative sampled accuracy 换目标与 StageII 固定统计具体差额深入；不授硬正确性保持、literal indicator 梯度实现或全 OOD 支配，额外 reference 成本/模型反侧近正文。root必要源/actual owner PRE通过并授窄锁；实际一段/完整邻接作者已读，root非作者实际正文/完整邻接/末注POST通过；未运行artifact或复现实验，非日级Gate。

- `SF-2026-ARXIV-2602-14872` — Daily `2026-02-18`；[exact-v1 PDF](https://arxiv.org/pdf/2602.14872v1) §3/5/7–8。2+1+2=5，具体 curriculum 梯度传递条件差额定点深入；固定原子 MLP、position-only `Q`、精确期望/长度归一与群作用假设近正文，理论与 Z96/EMA/entropy 实验分开，终点不认证全轨迹；不授真实 LLM 阈值或普遍课程最优。root 必要源与 actual owner PRE 通过，实际正文/完整邻接及末注经 root 非作者 POST 通过，窄锁释放；未核代码或复现，不授日级。

- `SF-2026-ARXIV-2602-12642` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12642v1) 必要方法、关键对照及直接限制；2+1+2=5，实际 owner 差额定点深入。root 必要原源/owner PRE 通过并授一段窄锁；仅采用正文的条件分支，不授泛化性能、正确性或安全保证。作者正文及完整邻接已顺读，root 非作者实际正文/完整邻接/末注 POST 通过，窄锁释放；未核 artifact 或复现，非日级验收。

- `SF-2026-ARXIV-2602-13035` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.13035v1) 必要方法/关键反侧/直接限制；2+2+2=6，实际 owner 差额定点深入。联合温度控制与token条件likelihood，不授正确性、整体无偏或全任务胜出；root PRE 通过并授窄锁，作者完整邻接已顺读，root 非作者实际正文/完整邻接/末注 POST通过，窄锁释放；未核 artifact/复现，非日级 Gate。

- `SF-2026-ARXIV-2602-16833` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.16833v1) §4/5及A4/A5/A8。2+1+2=5，具体mask条件分组差额定点深入；allowed-set只是prompt、轮次/措辞/总token与verifier成本保留，不授unmasked无偏或安全。root必要原源/actual owner PRE通过并授窄锁；作者实际正文/完整邻接/末注已顺读，root非作者实际正文/完整邻接/末注POST通过，窄锁释放，未核代码或复现，非日级验收。

- `SF-2026-ARXIV-2602-16154` — Daily `2026-02-20`；[REMuL exact-v1](https://arxiv.org/html/2602.16154v1) §2.2–2.4/3/4及Appendix A。2+2+2=6，具体 listener agreement 与 RL→answer-only SFT 分工差额深入；仅采用局部可执行性 proxy，不授 truth/内部 faithfulness 或 reasoning 参数不变，hint/AOC协议、listener及二阶段预算保留。root必要原源/actual owner PRE及实际正文/完整邻接/末注非作者POST通过，窄锁释放；未核代码或复现，非日级 Gate。

- `SF-2026-ARXIV-2602-18645` — Daily `2026-02-25`；[exact-v1](https://arxiv.org/html/2602.18645v1) §3/4、Table3、Appendix A/E。2+1+2=5，固定最终集合的 selector 均值 credit 与 reasoner 终轮组 credit 差额定点深入；方差选组人口、全零选组退路、G×N 与任务反侧近正文，不授无偏或因果保证。root 必要原源/actual owner PRE及非作者实际正文/完整邻接/自身末注 POST通过，锁释放；未核代码或复现，非日级验收。

- `SF-2026-ARXIV-2602-17550` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17550v1) §4/Eq5–8/5.1–5.3、C.1–C.3/D.2。2+1+2=5，具体owner差额深入；stopgradient单边Gaussian gate×ratioA、oldmass/signedwidth；group信号非token真值/数值与freshness/非全factorial/总预算近正文，不授普遍保证。root必要原源/actual owner PRE通过并授窄锁；作者实际正文/完整邻接/自身末注已顺读，root非作者已实际独读正文/完整邻接/自身末注，POST通过，窄锁释放。未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-17616` — Daily `2026-02-21`；[Stable Asynchrony exact-v1](https://arxiv.org/html/2602.17616v1) §3.2–3.5/Algorithm1、AppendixB/C/D与F.3。2+2+2=6，population baseline→有限plug-in与双buffer执行差额深入；unclipped ESS/TIS、self-inclusive偏差与support、pertrajectory/延迟DP/开销配置、组件/低LR反侧和旧基线回退近正文。root actual必要源/owner PRE授窄锁；作者实际正文/完整邻接/ownnote顺读，root非作者实际2395/2397、完整2387–2407/own2895 POST通过，窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-21655` — Daily `2026-02-27`；[CCCaption exact-v1](https://arxiv.org/html/2602.21655v1) §3–4/Eq3–8/Table4–5。2+2+2=6，imagefacts/captionfacts双支持域分母差额深入；可错query/judge与采样目标、非完整coverage/通用双reward胜出、完整费用与独立原图Gate回退近文。root必要源/actual owner PRE通过并授单段窄锁；作者正文/完整邻接/自身末注已实际顺读，root非作者已实际独读正文/完整邻接/自身末注，POST通过，窄锁释放；未核实现或复现，非日级Gate。
- `SF-2026-ARXIV-2602-21743` — Daily `2026-02-27`；[Durian exact-v1](https://arxiv.org/html/2602.21743v1) §3/Eq11–13/4.3。2+1+2=5，同题baseline/跨题scale人口差额深入；proxy非difficulty truth、zero/tie保护、单分支反侧与总费用回退近正文。root必要原源/actual owner PRE通过；作者实际正文/完整邻接/自身末注顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-21887` — Daily `2026-02-27`；[ExpLang exact-v1](https://arxiv.org/html/2602.21887v1) §3/§5–6/Table2/6–8/AppC，2+2+2=6；policy自选language行动/子组成功bonus与逐条verifier分责深入。coldstart反退、naiveexploit反侧、完整/条件分母及teacher/识别/训练费用与fixedEnglish回退近正文；root必要原源/actualowner PRE与实际正文483、完整邻接477–489及自身末注非作者POST通过，窄lease释放。未核artifact/复现，非日级验收。

- `SF-2026-UNIRL-20261005` — Daily `2026-10-06`；[#547](https://github.com/Tencent-Hunyuan/UniRL/pull/547) 原 controlled core及精确 [0a82feb](https://github.com/Tencent-Hunyuan/UniRL/commit/0a82feb2240f8b3b2964ec95f4e60215f827b3cc) pipeline 三 helper diff，家族2+2+2=6、纠错受影响深入。采用 ratio≈1 不认证 conditioning/KV layout 的有限反侧；事件是10/05 main合入，不称bug首次披露。作者实际代码/必要反侧与 owner 邻接已读，root PRE通过；root非作者实际正文/完整邻接及本末注POST通过，窄锁释放。未运行代码或复现实验。

- `SF-2026-ARXIV-2602-22576` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22576v1) 必要blocks31–48/65–72/85–89/103–110；2+1+2=5，双轨max分母/非truth与teacher费用差额深入，预算、反侧与旧路径回退近正文。fresh非原packet作者实际独核必要原证/actual owner PRE，未变身份/精确版/命题复用；获Ch33窄锁，作者已实际顺读正文/完整邻接及自身末注，root非写入者actual POST通过，Ch33窄锁释放；未核artifact/复现，不授日级完成。

- `SF-2026-ARXIV-2602-22623` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22623v1) 必要blocks48–83/108–111/116–122；2+2+3=7，allnegative条件重采/rollback非onpolicy、selection precision差额深入，预算、反侧与旧路径回退近正文。fresh非原packet作者实际独核必要原证/actual owner PRE，未变身份/精确版/命题复用；获Ch33窄锁，作者已实际顺读正文/完整邻接及自身末注，root非写入者actual POST通过，Ch33窄锁释放；未核artifact/复现，不授日级完成。

- `SF-2026-ARXIV-2602-22642` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22642v1) 必要blocks32–64/85–88；2+1+3=6，历史EMA/长度锚、Eq11/13保证反侧差额深入，预算、反侧与旧路径回退近正文。fresh非原packet作者实际独核必要原证/actual owner PRE，未变身份/精确版/命题复用；获Ch33窄锁，作者已实际顺读正文/完整邻接及自身末注，root非写入者actual POST通过，Ch33窄锁释放；未核artifact/复现，不授日级完成。

- `SF-2026-ARXIV-2602-22697` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22697v1) 必要blocks50–70/95–97；2+1+3=6，session/turn人口与软cost反馈非硬预算差额深入，预算、反侧与旧路径回退近正文。fresh非原packet作者实际独核必要原证/actual owner PRE，未变身份/精确版/命题复用；获Ch33窄锁，作者已实际顺读正文/完整邻接及自身末注，root非写入者actual POST通过，Ch33窄锁释放；未核artifact/复现，不授日级完成。

- `SF-2026-ARXIV-2602-22718` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22718v1) 必要blocks49–93/119–132；2+2+3=7，ranking/local迁移/actor费，prefix单调子命题隔离差额深入，预算、反侧与旧路径回退近正文。fresh非原packet作者实际独核必要原证/actual owner PRE，未变身份/精确版/命题复用；获Ch33窄锁，作者已实际顺读正文/完整邻接及自身末注，root非写入者actual POST通过，Ch33窄锁释放；未核artifact/复现，不授日级完成。

- `SF-2026-ARXIV-2602-22751` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22751v1) 必要blocks33–61/74–81/102–105；2+1+3=6，sampleNLL权重/default非renorm、方向与费用边界差额深入，预算、反侧与旧路径回退近正文。fresh非原packet作者实际独核必要原证/actual owner PRE，未变身份/精确版/命题复用；获Ch33窄锁，作者已实际顺读正文/完整邻接及自身末注，root非写入者actual POST通过，Ch33窄锁释放；未核artifact/复现，不授日级完成。

- `SF-2026-ARXIV-2602-22765` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22765v1) 必要blocks22–58/73–74/85；2+2+2=6，cache混组/最终verdict、dynamic critique-only反侧差额深入，预算、反侧与旧路径回退近正文。fresh非原packet作者实际独核必要原证/actual owner PRE，未变身份/精确版/命题复用；获Ch33窄锁，作者已实际顺读正文/完整邻接及自身末注，root非写入者actual POST通过，Ch33窄锁释放；未核artifact/复现，不授日级完成。

- `SF-2026-ARXIV-2602-23248` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23248v1) 必要blocks9–40/47–54；2+2+2=6，frozen solver/translator接口、answer-only faithful非humanlegibility差额深入，预算、反侧与旧路径回退近正文。fresh非原packet作者实际独核必要原证/actual owner PRE，未变身份/精确版/命题复用；获Ch33窄锁，作者已实际顺读正文/完整邻接及自身末注，root非写入者actual POST通过，Ch33窄锁释放；未核artifact/复现，不授日级完成。

- `SF-2026-ARXIV-2601-05607` — Daily `2026-01-13` 增量；[DHPO exact-v1](https://arxiv.org/html/2601.05607v1) Eq8–11、§4.1/Table1与branch-clip消融。2+1+2=5，branch-specific clipping后mix具体owner差额深入；entropy非token truth、4B固定55.4>动态54.3与预算/旧路径回退近正文。独立原证/actual owner PRE已通过，root授Ch33窄锁；作者正文/完整邻接已顺读，root非写入者实际正文599/601、完整591–622及自身末注POST PASS；未核artifact或复现，非日级验收。

- `SF-2026-ARXIV-2601-05688` — Daily `2026-01-13` 增量；[SketchVL exact-v1](https://arxiv.org/html/2601.05688v1) Eq1–8、§4/Table2、§5。2+2+2=6，signed-step调整及终裁clip差额深入；clip前居中不授clip后守恒，动作先验/PRM不授因果，随机PRM/无动作约束与PlotQA反侧、额外训练/评分费用近文。jan10_books_audit独立必要原证/actual owner PRE通过，root授Ch33窄锁；作者正文/完整局部邻接已顺读，root非写入者实际正文/完整邻接/自身末注POST PASS，窄锁释放。未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2601-06911` — Daily `2026-01-14` 增量；[Distributional Clarity exact-v1](https://arxiv.org/html/2601.06911v1) §2–4/Limitations，2+1+2=5，whole-query正标量差额必要深入。geometric-mean score/外部标签、mixed/nondegenerate与singleton未闭合执行边界、目标重权不改变signed方向、Minerva/AIME25反侧及统计/验证/搜索费用近文；不采用Appendix降方差证明、唯一因果或完整可执行fallback。root独立必要原证/actual owner PRE通过；作者实际正文/完整局部邻接及本末注已顺读，root非写者实际207–239完整邻接/新正文/本末注POST PASS，窄锁释放。未核artifact/复现实验，不授日级完成。

- `SF-2026-ARXIV-2601-08679` — Daily `2026-01-15` 增量；[exact-v1](https://arxiv.org/html/2601.08679v1) §3.1–3.3 Eq1–8/Table1–2/AppB2–3，2+1+2=5，forced跨mode探索与within/inter credit分工缺口必要深入。Eq8/prefix不授无偏joint-loss recipe，persona/attention非真值、NoPersona局部反侧及完整生成/teacher费用近文；review_jan15_delta独立原证/actual owner PRE通过，root授Ch33一段及自身note窄锁；作者正文完整邻接已顺读，review_jan15_delta已实际独读新段/完整邻接及自身末注，actual POST通过，root窄锁释放，不授日级完成。

- `SF-2026-ARXIV-2601-08403` — Daily `2026-01-15` 增量；[OSPO exact-v1](https://arxiv.org/html/2601.08403v1) §3.1/Eq4–8/Alg1、Tables1–2、coalition/retriever反侧及AppA1/A2，2+1+2=5，input-subset oracle→span/token proxy差额必要深入；不采完整Shapley效率、gradient/PBRS保证，zero/signed归一与全部query费用/回退近文。review_jan15_delta独立原源/actual owner PRE通过，root授单段+本note窄锁；作者已顺读正文完整邻接，review_jan15_delta已实际独读新正文/完整邻接及自身末注，actual POST通过，root窄锁释放，不授日级完成或复现实验。

- `SF-2026-ARXIV-2602-00759` — Daily `2026-02-01` 增量；[A²D exact-v1](https://arxiv.org/html/2602.00759v1) §2.2–2.3、§3.1/Table1、§3.3/Table2–3/提示依赖反侧、App7–8/Alg1。2+1+2=5，具体owner gap定点深入；仅采用固定proxy质量×格式训练分解器、低无hint成功率触发guided-positive探索、无子问题条件辅助学习分责。Eq3/5 NLL无log与无正例处置不明确隔离，不授exact objective/无偏或免费内化；完整decomposer/proxy/额外rollout成本、局部负向和无hint测试边界近正文。root非作者必要Source/actual owner PRE通过并授两段+自身note窄锁；作者实际正文与完整邻接/本note已顺读，root非作者实际独读新415/417两段、405–433完整邻接与自身末注，POST通过，窄锁释放；未核artifact/复现实验，不授日级Gate。

- `SF-2026-ARXIV-2602-09782` — Daily `2026-02-12`补遗漏；[exact-v1](https://arxiv.org/html/2602.09782v1)。本日必要方法、关键评价与直接反侧经root独立Source限定通过，actual owner/完整局部及逐字拟文PRE通过后授本段/本人末注窄锁；作者已落实最小差额，review_20260214非作者实际新正文、完整局部邻接与本人末注POST通过，root已实际读独立具体记录，窄锁释放，不授DAY。原件、配置与隔离保证见本日具名review；未核实现/复现，保留旧基线、费用及失败回退。

- `SF-2026-ARXIV-2602-11639` — Daily `2026-02-14`补查；[PACE exact-v1](https://arxiv.org/html/2602.11639v1) §3–6/Limitations，2+2+2=6，initial-policy最短correct/fallback冻结prefix与current suffix、hybrid empirical pass-rate长度credit差额深入。不是固有难度或原prompt纯on-policy；prefix512退至0、1024反退、rejection/prefill费用及32 A100/batch64/group8保留，不合并MATH长度1390/1490差异。root/reviewer必要Source及actual Ch33/相邻章PRE通过，root授一段+本末注窄锁；作者已写并顺读完整邻接，review_20260214已实际独核新正文、完整邻接与本末注，非作者actual POST通过，root释放窄锁，不授DAY。未核artifact/复现。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2602-11715` — Daily `2026-02-14`补查；[DICE exact-v1](https://arxiv.org/html/2602.11715v1) §3–5/§7，固定prefix/suffix/import/wrapper infill→full generation支持域/credit；L2/3 execution仍下降、L1 fast1弱于SFT，compile/正确运行/速度分责，保留完整执行预算及旧库kernel。2+2+2=6，实际owner差额受影响深入。root/reviewer必要Source及actual owner/完整邻接与逐字拟文PRE通过，root授两段+本末注窄锁；作者已写并顺读完整邻接，review_20260214已实际独核新正文、完整邻接及本末注，非作者actual POST通过，root释放窄锁，不授DAY。未核artifact/复现。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2602-11524` — Daily `2026-02-14`补查；[ADMIRE exact-v1](https://arxiv.org/html/2602.11524v1) §3–5/7/Limitations及必要Algorithm1/A1/B3–6，2+2+2=6；成功路径动态proxy milestone与终局非对称辅助credit差额必要深入。harness authority不变、动作匹配非GUI真值、重复末项/空guard/计数身份不授完整执行；动态/退火反退、judge与训练费用及退路近文。非作者Source/root actualowner逐字PRE通过，root授单段/自身note窄锁；作者实际正文/完整邻接及本人note顺读；root非writer actualPOST通过，窄锁释放，不授DAY；未核artifact/复现。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2602-11351` — Daily `2026-02-14`补查；[exact-v1](https://arxiv.org/html/2602.11351v1)，2+2+2=6，必要Source与actual唯一owner/逐字拟文PRE经非作者通过，root授本段及本人末注窄锁；作者已顺读实际正文与完整局部邻接，非writer实际正文、完整局部邻接及本人末注actualPOST通过，root释放窄锁。费用、直接反侧、争议边界与旧路径回退近正文；未核完整执行recipe、实现或复现，不授DAY。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2602-12268` — Daily `2026-02-14`补查；[exact-v1](https://arxiv.org/html/2602.12268v1)，2+2+2=6，必要Source与actual唯一owner/逐字拟文PRE经非作者通过，root授本段及本人末注窄锁；作者已顺读实际正文与完整局部邻接，非writer实际正文、完整局部邻接及本人末注actualPOST通过，root释放窄锁。费用、直接反侧、争议边界与旧路径回退近正文；未核完整执行recipe、实现或复现，不授DAY。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2603-07598` — Daily `2026-03-11`补充Mar10自然日；[DSS-GRPO exact-v1](https://arxiv.org/html/2603.07598v1) §3/Eq2–16、§4/Tables1–3、§5与A.1必要反侧（101–193、254–457、614–668）。2+1+2=5，确认loss支持集/两个长度目标差额定点深入；mask非参数隔离、混合消融/退步与完整预算限制近文，不授推理正确或更省总成本。review_mar11_continue必要Source/实际owner/逐字PRE经root接纳，获Ch33本段与本人注窄锁；作者实际顺读完整局部，review_mar11_continue非writer实际新正文/完整局部邻接/本人末注POST通过，root已释放窄锁，不授DAY。未核实现/复现。

- `SF-2026-ARXIV-2610-09679` — Daily `2026-10-09`；[CERO exact-v1](https://arxiv.org/html/2610.09679v1) §2–7与B.2/B.4必要范围，2+2+2=6；固定group跨horizon virtual/executed预算分责差额深入。same-path surrogate非policy最优、上偏/selected人口、任务反退与完整费用近文。supplement_20260311非作者必要Source/actual Ch33 owner/逐字PRE通过，root授本段与本注窄锁；作者实际写后顺读，root非writer实际528–552完整邻接、新543和本人注actualPOST通过，锁释放。未核全部证明、代码或复现，不授DAY。

- `SF-2026-ARXIV-2610-10179` — Daily `2026-10-09`；[exact-v1](https://arxiv.org/html/2610.10179v1)§2–5/Eq1–5/Table1、§7及A/B必要反侧与费用，2+2+2=6，signed事件与实际query-token支持集差额深入。Scalar/local位置、依赖解锁与alias非grounding分责、shuffle/gating未匹配strength、条件分析人口与全费旧路径近文。review_mar11_continue作者必要Source/actualowner/PRE经root非作者独核PASS，root授本章单段/自身注窄锁；作者新正文/完整局部邻接及自身注顺读，root非writer实际246–267完整局部/新255与本人3128注POST PASS，窄锁释放。未核全部附录、代码或复现，不授DAY。

- `SF-2026-MIMO-ARL-TANGRAM` — Daily `2026-03-14` 补充Mar13自然日；[官方精确稿](https://mimo.xiaomi.com/papers/arl-tangram.pdf) §3–6/Alg1、必要A目标近似与Table1视觉。2+2+2=6，action长期状态/短期执行资源租约具体差额深入；单key elasticity/profile与heuristic、CPU保mem/GPU invariant host copy、低并发restore反退/最长trajectory和费用近文，不采用全局最优、质量/SLO或Table1正文分母不一致的25%保证。root实际Source/owner/逐字PRE通过并授本两段及本人注窄锁；作者已实际顺读正文/完整邻接与本人注，root非writer实际顺读新增两段、完整rollout局部与本人末注并回对必要原证，actual POST通过，窄锁释放，不授DAY。未核代码/复现。

- `SF-2026-ARXIV-2603-13026` — Daily `2026-03-17` 补查03/16自然日；[PISmith精确v1](https://arxiv.org/html/2603.13026v1) §3.2–3.3/Eq4–8、§4.1–4.5、B、D.1/D.2/D.4/Table4及E汇总。2+2+2=6，具体安全反证与缺失优化分支定点深入；entropy-cap/reward-adaptive系数与罕见成功优势放大两路唯一owner为TRAIN-GRPO，不复制到安全章。Current group proxy、全错差分、reference drift职责、LLMjudge/@1与@10、有限消融/静态AgentDojo对照及全费用边界近文；未核代码/复现。review_mar17_18必要原证/owner/PRE通过，root授两段及本注窄锁；review_mar17_18实际非writer POST局部通过（完整邻接与本注），不授日级验收。

- `SF-2026-ARXIV-2603-12554` — Daily `2026-03-17`补查；[EG-SPO exact-v1](https://arxiv.org/html/2603.12554v1) root必要§4.1–4.4/5/5.2、A Lemma3/Prop5、B/C/Alg1与实际Ch33差额核有效复用，2+2+2=6。entropy topK step预算与一步value proxy独立深入；confidence-dependent Ut不能借θ-independent省selection score、实际近似不授exact/unbiased、baseline混合非普通r−V及FLOP/shots/全费用限制近文。review_mar17_18必要Source/actualowner/修后逐字PRE通过，root授两段及本人注窄锁后作者实际写入并顺读；review_mar17_18非writer实际2515–2554完整trajectory/frozen-state→新两段→masked-policy邻接及本人3174注POST通过，不授DAY，未核代码/复现。

- `SF-2026-ARXIV-2603-15417` — Daily `2026-03-18` 补充03/17自然日；[TTRL exact-v1](https://arxiv.org/html/2603.15417v1) 必要§2–4.5、Tables1–4与A参数。3+2+2=7，numeric parser准入不核完整harmful response的具体差额深入；math-only/Table1与harmful-artifact/Table2两协议、初始安全身份与训练预算分责，不授consensus truth或安全算法。review_mar17_18必要Source/actual唯一TRAIN-GRPO owner及逐字PRE通过，root授一段及本人末注窄锁；作者已实际写入并顺读完整邻接，review_mar17_18非writer实际729–785完整邻接、新760及本人3178注POST局部通过；不授DAY，未核实现或复现。

- `SF-2026-ARXIV-2603-16140` — [exact-v1](https://arxiv.org/html/2603.16140v1)必要§2–6/A1–5/C文字；matched-question gold核验与噪声结构、格式控制/greedy及pass@k分责。有限judge抽核、oracle noise rate、数学停点/不同random时长和SQL执行等价边界保留，不授100%真值、普遍算法不可能性或生产保障；未核代码/复现，未采用HTML未呈现的精确prompt。

- `SF-2026-ARXIV-2603-16157` — [DyJR exact-v1 PDF](https://arxiv.org/pdf/2603.16157v1)必要§3/Eq5–10/§4/Tables1–2/§5.1–5.4/B Tables3–4/C Table5；只recent成功buffer及token-ratio正则消费者。成功/难度/年龄选择后测度、历史mixture/逐token非完整JS、topk非语义多样性及全训练费用/反侧近文；未核全图点/实现或复现，不授无偏或生产保证。

- `SF-2026-ARXIV-2603-16158` — [EGCA exact-v1](https://arxiv.org/html/2603.16158v1)§3–5/Eq1–10/Tables1–4及A.1–A.6/A.8必要范围。仅执行参照/局部信用消费者分支；采样/reward/credit共同改变、localizer非因果oracle、错对齐与多算法拒绝、任务反退和全费用近文，不采无教师信息、完整无偏recipe或生产保证；未核代码、所有图像或复现。

- `SF-2026-ARXIV-2603-16223` — [v1](https://arxiv.org/html/2603.16223v1)§2–3/Eq1–15/Alg1/Tables1–3、A.2–3、C.1–2/Tables5–6与D.2–4。仅临时copy的共识提案与梯度准入分离、同源偏差和全费用边界；未采全局true-selection定理、非负advantage或精确更新recipe，未核代码/复现。

- `SF-2026-ARXIV-2603-18444` — Daily2026-03-21补03/20；[DBB精确v1](https://arxiv.org/html/2603.18444v1) §3/Eq11–20/Algorithm1、§4–5/Tables1–3、Appendix B/C。2+2+2=6，必要差额深入：同题折扣成功/失败状态→baseline/scale消费者，不重放旧轨迹；非平稳偏差、条件独立、plug-in尺度非Beta参数variance、无统一非零下界、clip/选checkpoint/更长输出与完整费用近文；不采普遍低MSE/稳定或零资源保证，未核实现/复现。

- SF-2026-ARXIV-2603-18363：[PowerFlow v1](https://arxiv.org/html/2603.18363v1)，必要审阅§3/Eqs1–10、§4/Table1、A/C关键配置与直接反侧、E；采用仅冻结base密度与长度修正目标/训练采样分责，不采纯幂分布保持、完全length invariance、正确性/收敛/普遍创意或省费保证。未核实现、未复现；normalizer/base评分/采样/评价全费和原outcome/监督退路近文保留。

- `SF-2026-ARXIV-2603-18683` — [HISR exact-v1](https://arxiv.org/html/2603.18683v1)必要§3/Eqs1–9、§4/Tables1–2、Limitations与A/B/C配置/对照；仅采用terminal-sum segment拟合与future-conditioned/prefix-only两密度调制的训练分责。sum不识别贡献、ratio非因果/段长偏好、norm/zero guard未闭合、Web等价turn、任务反退与冻结失配保留；不授准确credit、普遍稳定/全费公平或部署未来信息，未核实现/复现。

- `SF-2026-ARXIV-2603-17449` — [TRiMS exact-v1](https://arxiv.org/html/2603.17449v1)§3–5/Eq1/T1–2及A1–2/Alg1、B/C与D1/D3必要反侧；只有限correct-length预算/筛组与batch尺度接口，不采用unbiased SCPT/固有必要下界、完整runtime recipe或普遍压缩保持；人口选择、任务反退、zero守护及全费保留，未核代码/复现。

- `SF-2026-ARXIV-2603-17310` — [InfoDensity v1](https://arxiv.org/html/2603.17310v1)§3–5/Eq1–6/T2/A必要测量，与[v2受影响目标](https://arxiv.org/html/2603.17310v2)§3–5/A/B/C/D及E3。仅轨迹熵代理×相对长度与最终正确资格分责，固定judge回答条件与自身token/suffix-max版本分开；保单步判错弱、人口/基线/任务反退、hacking与全费，不采语义真值、在线prefix保障、完整recipe或通用无损压缩；未核代码/复现。

- `SF-2026-ARXIV-2603-17305`：[CRAFT exact-v1](https://arxiv.org/html/2603.17305v1)，§3–6、直接限制、Appendix B/C必要审阅；仅安全标签驱动的三prototype/head、文本/几何/一致性复合reward分责。不采用局部可控到全加权改善的缺条件推论、hidden忠实/安全保证、全能力无损或生产成本；未核代码/复现。

- `SF-2026-ARXIV-2603-17461` — [AR-CoPO exact-v1](https://arxiv.org/html/2603.17461v1)必要§3/Eq1–4/Alg1、§4/T1–3与附录配置/T4。仅pivot初始噪声fork、sequence reward/current clean-distance surrogate局部更新与reference候选独立adapter分采；保共享noise非后续内容相同、clip非硬trust/完整概率、合并/TA与第二底座反退和全费用，不采唯一因果、精确recipe、无损/免费或生产速度；未核代码/复现。

- `SF-2026-ARXIV-2603-18859` — [RewardFlow exact-v1](https://arxiv.org/html/2603.18859v1)，必要§3–6/Eqs1–11/T1–5、B.1–B.2/C.1/C.4/D.1–D.2。仅采当前batch规范化状态图的成功距离势差、同node局部信用与终局项混合；语义/属性合并、稀少或零成功、指标反退与全费用近文，不授真实贡献、全环境可达、无偏/稳定或普遍低费。配置/方差与计数冲突不自行闭合为recipe；未核实现或复现。

- `SF-2026-ARXIV-2603-17775` — [CoVerRL exact-v1](https://arxiv.org/html/2603.17775v1)必要§3–4/Eq1–3/T1–4、A预算、B Algorithm1及D直接消融/样本统计。仅多数伪标签→同policy验证/题目过滤→双角色更新及answer-anchor分组的有限接口；保共错/稀少真答案风险、反退、预算/clip与分组消融混杂、全费用。未采独立truth、必破trap、精确全输入guard/隐式DPO或普遍稳定保证；未核代码、全部理论图像或复现。

- `SF-2026-ARXIV-2603-20046` — Daily `2026-03-24`补查；[HeRL exact-v1](https://arxiv.org/html/2603.20046v1)必要§3–4/Eq3–13/Table1–3/A配置与C2受影响桥。2+1+2=5，仅feedback保ratio条件/maskloss与原q样本分责；selector/CLIP literal与constantideal-gradient/Var桥不采用完整recipe或更准理论。保best非success/bonus可负、HE与BR/NaiveHE及OOD反退、8A100/bf16/5epochs/7+1vs8非全费matched；所有judge/反馈/rollout训练费用，不授医学增量、部署无反馈能力、无偏/普遍效率或安全，未核代码/图像或复现。

- SCRL `arXiv:2603.19880v1`：[§3–5、Alg1/B3/T7/FailureF](https://arxiv.org/html/2603.19880v1)，supp_mar24本轮实际必要原证/对照与反侧。采用正anchor准入、频率×entropy负label与全entropy shaping分工；不授真实calibration、rare正确解必保、统一总预算/普胜或安全。TTRL4episode特例、copiedbaseline与pass16反退保留；未复现/遍历附件。

- `PrivEsc17673 / SF-2026-ARXIV-2603-17673`：[v1](https://arxiv.org/html/2603.17673v1)接口/训练/固定预算评价与成本、[v2](https://arxiv.org/html/2603.17673v2)受影响III-D/Eq1–6、V-B/TableX、A校准/计时设置/费用经必要有限读取；sole `TRAIN-GRPO` 两段只采用round合并parallel fan-out与成功门控clipped call-latency shaping的分责，保holdout反退/计时噪声、未知family失败、预算/CI人口与全费用。不采用旧headline/跨版本倍率、完整算法等价、最优策略/普遍可靠或真实安全；无artifact核验/复现/攻击执行。独立Source/PRE与实际POST状态只由原packet对应节记录，未完成不得计整合。

- `SF-2026-ARXIV-2603-22117` — Daily2026-03-25补03-24；[exact-v1](https://arxiv.org/html/2603.22117v1) §3/Alg1、§4.2/Eq8/Tables2–3、A/B；2+2+3=7，signed final-base概率诊断与old-prob positive multiplier保原reward符号；不授完整Jacobian/唯一因果或token真值，Pass@k/clip/长度/预算反侧保留，gated双model extrapolate仅报告不跨owner复制。未核代码或复现实验。

- `SF-2026-ARXIV-2603-23414` — Daily2026-03-26补03-25；[SortedRL exact-v1](https://arxiv.org/html/2603.23414v1) §3、§4.1–4.4/Table1/Fig5–6；只采用discard-vs-partial真实behavior分母与finite prompt pool接口，保LogicRL partial退化、grouping反退、GSM8K/AMC反侧及AIME叙述/Table身份冲突，混合集群不推全训练成本或普适on-policy保证；未复现。

- `SF-2026-ARXIV-2603-28718` — [Stepwise-Flow-GRPO exact-v1](https://arxiv.org/html/2603.28718v1) §5.1–5.5/Eq5–9、§6/Table1/Fig4–6与Appendix C/D。采用跨denoising-step共享gain尺度的有限接口；SD3.5-Medium、8×A100、10steps/5额外ODE子步，UnifiedReward另付8×A100。保留正文/附录中心化及分母记法差异、SDE边际近似和额外reward费用；raw gain相消不认证normalized/clipped/off-policy目标，正文3/4与附录all的墙钟口径不合并为普遍加速。未核实现或复现实验。

- `SF-2026-ARXIV-2603-27375` — [KAWHI exact-v1](https://arxiv.org/html/2603.27375v1) §3.2–3.4/Eq5–17/§4/T1–3及A/C/D必要层；仅有限geometry/head/QK proxy到paragraph signed-advantage的接口。不授illumination不变、真实每层attention因果、总credit守恒或零费，保额外readout/段数/质量反退及全训练费用，未统一zero/detach recipe或核代码/复现。

- `SF-2026-ARXIV-2610-13202` — Daily2026-10-13，窗10-12；[exact-v1](https://arxiv.org/html/2610.13202v1)必要位置、采用边界与actual-owner差额见[本日模型证据](../../papers/2026/10/_sources/daily-20261013/model-evidence.md)。today_models必要Source与逐字PRE经root独立定点通过后授本局部/本人末注窄锁，today_models已最小写入；root已实际顺读新增正文、完整邻接、diff及本人末注，nonwriter POST通过，窄锁释放，不授DAY。保正文response自身IS不修组人口、dense历史KV/独立采样条件及小负载break-even，必要位置与采用命题仅按本日对应family记录，未核代码、复现或生产SLO。

- `SF-2026-ARXIV-2610-13257` — Daily2026-10-13，窗10-12；[exact-v1](https://arxiv.org/html/2610.13257v1)必要位置、采用边界与actual-owner差额见[本日模型证据](../../papers/2026/10/_sources/daily-20261013/model-evidence.md)。today_models必要Source与逐字PRE经root独立定点通过后授本局部/本人末注窄锁，today_models已最小写入；root已实际顺读新增正文、完整邻接、diff及本人末注，nonwriter POST通过，窄锁释放，不授DAY。保正文alignment/credit分责、smoothness非truth、异/同tokenizer KL域与非单调rollout代价，必要位置与采用命题仅按本日对应family记录，未核代码、复现或生产SLO。

- `SF-2026-ARXIV-2604-03098 / SF-2026-ARXIV-2604-03044` — 04-07补04-06自然日；Self-Guide v1 §3/Eq1–10、§4.4–4.5与A，JoyAI-Flash v1 §3.3.1–3.3.2/Eq1–5/F5–7，仅采用guidance/辅助reward阶段分权与trajectory aggregate×token residual两尺度ratio接口。原environment outcome、非动态可靠性门、即时reward反退、reference/offline迁移失配、非硬trust region/单调保证与完整费用边界近正文。root非作者必要Source/实际Ch33 owner逐字PRE通过并授窄锁；作者已按A/B原位写入；root实际完整新增/局部邻接/本人notes非writerPOST通过，Ch33窄锁释放。不授整日DAY/FINAL。未核代码/引用证明或复现实验。

- `SF-2026-ARXIV-2604-02355` — 04-07补04-06自然日；EG-GRPO exact-v1 S5/Eq6–10、S6/T1–4、D/T5–6。2+1+2=5，mask/辅助目标差额必要深入，仅低entropy reward关闭而KL保留/高entropy正bonus与signedcoeff分责；保单modality反退、条件diversity人口/完整费用，不采全域stationary/无偏或参数知识保护。root必要Source、实际owner/逐字PRE通过并授一body＋本人note窄锁；root实际新body、完整邻接/marker及本人note非writer POST通过；作者同步本注并实际读回后释放窄锁。未核artifact/复现，不授DAY。

- `SF-2025-QWEN-SAPO` — Daily2025-12-06补Dec05自然日；[原官方Blog](https://qwen.ai/blog?id=sapo)研究披露与[精确v1](https://arxiv.org/html/2511.20347v1)/[current v2](https://arxiv.org/html/2511.20347v2)必要§3/4、Eq5–8/15–24。2+1+2=5，仅sigmoid surrogate导数/正负温度与平均gate受限近似；保v1 Eq7缺A/v2恢复、clip单侧、总费/有限精度/可能collapse，不采headline性能/梯度或joint-law普遍等价。未核code/图曲线或复现。Feynman必要Source§7/唯一owner逐字PRE§8及root窄锁已实际通过；Carson核准两段/本注真实保存并selfread，Feynman实际完整正文/邻接/本注非writerPOST§13与root实际回读接纳§14通过，SAPO窄锁已释放；不授日级DAY/FINAL。

- `SF-2025-SPG-META-OCT13` — Daily2025-10-14补Oct13自然日，Meta原机构研究披露事件；[精确v1§3](https://arxiv.org/html/2510.09541v1#S3)/§4/T1–3及C.1/D.2必要层见[本日FIRST](../../papers/2025/10/_sources/daily-20251014/SUP_FIRST_20261014.md)。2+2+2=6，仅signed likelihood-surrogate值界与有限MC/mask人口的条件分责；不采严格variance保证、真实reward单调或宣传性能，中心理论争议/test selection/总费保留。root必要Source/唯一TRAIN-GRPO/逐字一段PRE§3已实际通过，SAPO锁释放后root已授本段＋本注窄锁；Kierkegaard真实保存并selfread，root实际完整正文/邻接/本注非writerPOST与接纳§5通过，窄锁释放。未核实现、全部附录或复现实验，不授日级DAY/FINAL。
- `SF-2026-ARXIV-2604-08545` — [exact-v1](https://arxiv.org/html/2604.08545v1) §3–4.4/Eq6–11/T3；accuracy全group与correct-qualified tool-efficiency独立adv，两loss共享θ；保小α/非退化与权重反退及全费，不授梯度正交/accuracy不降/普遍工具最优，未核实现/复现。
- `SF-2026-ARXIV-2604-07837` — [exact-v1](https://arxiv.org/html/2604.07837v1) §3–4.3/Eq5–13/Alg1/T1–3/Limit；rewardcriteria EMA反馈与data-category lossweight分责，保Δ(μ−βσ)的σ下降项、MAD噪声/反退与全费；不授LCB置信界或lossweight=sampling，未核实现/复现。
- `SF-2026-ARXIV-2604-08468` — [exact-v1](https://arxiv.org/html/2604.08468v1) §4–5/Limit及必要A1/A4/A9；original/variant/mixed共识人口与伪label谱系分责，保length非等义、agreement非truth、toprank16/testadaptation与全费，不授独立真值或same32=总compute同，未核实现/复现。
- `SF-2026-ARXIV-2604-08476` — [exact-v1](https://arxiv.org/html/2604.08476v1) §3.1–3.3/Eq1–6/4.1–4.5/T1–3；correct/bbox人口、独立尺度与clippeddual反馈分责，保constant signal仍零/masked目标差异与fixedλ IR更优，不授hard constraint或judge内在truth，未核实现/复现。

- `SF-2026-ARXIV-2604-09529` — Apr14补Apr13，exact-v1§3–5/A/C/E1，2+2+2=6具体代理监督/落点差额深入；仅80%mask KL/entropy→batch-relative pseudo target、negative visual-token重权，不采perception真值/negative=wrong/联合correct probability。保1500Gemini caption AUROC.746/SRCC.496、13bench/10binECE、12k15ep/BF16/8rollout/H200240/450/1900GPUh、8B+15/140s及4B+12/100s额外步费，5seed仅inference；reader必要Source/date有效，reader finalPRE实际通过；supp_apr14_reader实际正文/完整上下邻及本人末注POST通过，作者已实读回，未核实现/复现。

- `SF-2026-ARXIV-2604-11554` — Apr15补Apr14；[Relax exact-v1](https://arxiv.org/html/2604.11554v1) §3.1–3.3/4/§5.1–5.5/T1–2/R3。2+2+2=6具体fieldready bus与stateauthority恢复差额深入；仅分字段依赖与epoch恢复，不重复既有route replay/lag门、不照max0/s<max未对齐recipe或§6 onpolicy错标；保authoritative角色globalrestart、dedicated forward非0compute/criticalpath非总费、有限reward曲线非生产容错及未测faultinjection。 root必要Source/date/currentowner/逐字PRE通过授两段+本人注窄锁，root实际正文/完整上下邻/本人注非writer POST通过，作者仅同步本注并实读回，窄锁释放，不授DAY。未核实现/复现。

- `SF-2026-ARXIV-2604-12967` — Daily2026-04-16补Apr15，supp_apr16_author；[exact-v1](https://arxiv.org/html/2604.12967v1)必要位置及边界见本日SUP；R51 Source/R28 date有效，具体owner单段差额受影响深入。仅采用上述最小接口/目标分责，保直接反侧、全部fees与原路径，不授普遍质量/无损/因果或生产SLO。reader R51必要Source/R28 date/R71 final逐字PRE/R78实际单段、完整邻接及本人注POST通过；作者仅同步本人注并实际读回，未核实现或复现，不授DAY。

- `SF-2026-ARXIV-2604-14142` — Daily2026-04-17补Apr16，supp_apr17_author；[exact-v1](https://arxiv.org/html/2604.14142v1)§2–4/Eq1/4–6/T1–2/B1，2+2+2=6，loss/context与behavior identity差额深入。只采用条件接口，保Eq6 binary rewardgate与negativeadvantage叙述未闭、局部gradientdot前提、150步/长输出collapse、任务反退与额外forward/训练全费；不采边缘P(y)/无偏/capacity保证或精确NSR代码，未核实现或复现。root R43必要Source/date/R44逐字PRE通过并授两段＋本人注窄锁；作者真实保存，root R45非writer实际两正文/完整前后/本人注POST通过，作者仅同步本注并实际读回，窄锁待root终核释放，不授DAY。

- `SF-2026-ARXIV-2604-19945` — Daily2026-04-24补Apr23自然日；[ToolsRL exact-v1](https://arxiv.org/html/2604.19945v1)§3.3/4.1–4.3/T2–3必要层，2+1+2=5，tool能力与taskreward训练阶段分工具体差额必要深入。保先答后tool投机只是案例、缺toolGT数据人口变化、反向task切片与全费，不授消除所有冲突/工具必要性/等预算或生产保证；未核代码/复现。root非作者必要Source/实际owner/逐字PRE通过并授两段与本注窄lease，作者已实际写入并顺读完整邻接与本注；root非writer实际新两段、完整前后及本注actualPOST通过，窄lease释放；不授DAY。

- `SF-2026-ARXIV-2604-17328` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17328v1)必要Source/root或fresh实际层与具体位置见本日SUP，原分6不改。仅采用上述条件接口/目标人口差额，保理论反侧、非无偏/非真实语义保证与完整费用，未核实现或复现。fresh实际owner/PRE、root逐字PRE通过授此窄lease；作者已写并顺读完整邻接，root实际非writer新正文/完整前后/本人注POST通过，窄lease释放；作者仅行政同步本注并实际读回，不授DAY。

- `SF-2026-ARXIV-2604-17654` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17654v1)必要Source/root或fresh实际层与具体位置见本日SUP，原分6不改。仅采用上述条件接口/目标人口差额，保理论反侧、非无偏/非真实语义保证与完整费用，未核实现或复现。fresh实际owner/PRE、root逐字PRE通过授此窄lease；作者已写并顺读完整邻接，root实际非writer新正文/完整前后/本人注POST通过，窄lease释放；作者仅行政同步本注并实际读回，不授DAY。

- `SF-2026-ARXIV-2604-17892` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17892v1)必要Source/root或fresh实际层与具体位置见本日SUP，原分6不改。仅采用上述条件接口/目标人口差额，保理论反侧、非无偏/非真实语义保证与完整费用，未核实现或复现。fresh实际owner/PRE、root逐字PRE通过授此窄lease；作者已写并顺读完整邻接，root实际非writer新正文/完整前后/本人注POST通过，窄lease释放；作者仅行政同步本注并实际读回，不授DAY。

- `SF-2026-ARXIV-2604-18518` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.18518v1)必要Source/root或fresh实际层与具体位置见本日SUP，原分6不改。仅采用上述条件接口/目标人口差额，保理论反侧、非无偏/非真实语义保证与完整费用，未核实现或复现。fresh实际owner/PRE、root逐字PRE通过授此窄lease；作者已写并顺读完整邻接，root实际非writer新正文/完整前后/本人注POST通过，窄lease释放；作者仅行政同步本注并实际读回，不授DAY。

- `SF-2026-ARXIV-2604-18235` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.18235v1)必要Source与本日SUP有效，2+2+2=6，具体接口差额必要深入。采用上述受限机制，不授完整概率路径等价、语义真值、全任务质量或服务SLO；支持、反侧与全费近正文。root实际owner/逐字PRE、保存正文完整两侧及本人注POST均通过，窄lease释放；作者仅行政同步并实际读回。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-18530` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.18530v1)必要Source与本日SUP有效，2+1+2=5，具体接口差额必要深入。采用上述受限机制，不授完整概率路径等价、语义真值、全任务质量或服务SLO；支持、反侧与全费近正文。root实际owner/逐字PRE、保存正文完整两侧及本人注POST均通过，窄lease释放；作者仅行政同步并实际读回。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-20328` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20328v1)A5必要机制/评价及直接反侧，2+2+2=6，A8作者actual具体owner接口差额深入。有限采用命题、失败退路与全费近正文，不授全主张/采样正确性或真实安全；非作者必要Source有效复用，root实际现局部/逐字PRE通过并授单段与本注窄lease，作者已保存并顺读完整邻接；root非writer实际新正文/完整前后/本人注POST通过，窄lease释放，仅行政同步；未核代码/复现，不授DAY。

- `SF-2025-ARXIV-2504-21233` — Daily2025-05-02补May1；[exact-v1](https://arxiv.org/html/2504.21233v1)§2–4/5.3/5.5，2+1+2=5，sample-admission具体gap必要深入。仅组内正负重平衡、长度预筛与调温的人口分责；不授无偏、各操作独因果、通用稳定或DAPO普遍失败，保全部rollout/前阶段费用及回退。Boyle作者，root REPAIR_REVIEW§3已实际通过日证/有限Source/5分；root已实际通过§10.2逐字PRE并授本单段/marker/本人注窄锁，作者已按条件化mean/std句保存并实际顺读完整邻接/本人注；root §6实际完整新段/两侧/本人注及前注非writer POST通过，接纳本项整合并释放窄锁，仅同步既成行政事实，不授DAY、实现或复现。

- `SF-2026-ARXIV-2610-20413` — Daily2026-10-16窗10-15；[exact-v1](https://arxiv.org/html/2610.20413v1)必要Source及采用/反侧见本日LIVE A7–8与R10/root具名层，2+1+3=6，具体owner差额深入。仅本轮两段的受限接口与理论边界，全部费用及旧路径近正文，不授通用加速/质量、代码核验或复现。reader A8/R15逐字PRE通过，root授指定两段/heading与本人注窄lease；作者已保存并实际读回，独立reader R17实际正文、完整邻接与本人注POST通过，root已释放指定窄lease；作者仅行政同步并实际读回，不授DAY。

- `SF-2026-ARXIV-2610-20497` — Daily2026-10-16窗10-15；[exact-v2](https://arxiv.org/html/2610.20497v2)必要Source/实际命题与反侧见本日LIVE A9/R20及root具名独核层，2+2+3=7，具体owner差额深入。只采本两段的测量/状态接口，不授因果真值、普遍质量/加速或部署停止保证，全部费用、直接反侧与旧路径近正文。reader A9/R20逐字PRE通过，root授指定两段与本人注窄lease；作者已保存并实际读回，独立reader R21实际正文、完整邻接与本人注POST通过，root接纳并释放指定窄lease；作者仅行政同步本注并实际读回，不授DAY。未核代码/复现。

- `SF-2026-ARXIV-2610-22264` — Daily2026-10-17窗10-16；[exact-v1](https://arxiv.org/html/2610.22264v1) §3/4.1–3/App1.2–4/1.6–9必要，2+1+2=5。只采semantic pooling重权共同advantage，保无span truth、归一非梯度守恒/非原clip区间、对齐fallback、匹配反侧与全费。root实际Source/owner/PRE通过并授权；作者保存自读，root实际正文/完整直接两侧/本人注POST通过，未复现，不授DAY。

- `SF-2026-ARXIV-2610-21979` — Daily2026-10-17窗10-16；[exact-v1](https://arxiv.org/html/2610.21979v1) §2/4–6/B.2/C.1.1/C.1.3/C.7必要，2+2+2=6。只采元素身份/missing反馈/保块mass的span消费，保SCR独用反侧、误对齐与省略代理非因果、重复bench人口和全费；root实际Source/owner/PRE通过并授权，作者保存自读，root实际正文/完整直接两侧/本人注POST通过，未复现，不授DAY。

- `SF-2026-ARXIV-2610-22282` — Daily2026-10-17窗10-16；[exact-v1](https://arxiv.org/html/2610.22282v1) §3–6/AppD–E必要，2+2+2=6。只采临时route探索/dense-velocity surrogate/部署dense分验，保离散非Gaussian/遗漏route概率与后链、dense-gain fade、seed/backend/非等compute及全费。root实际Source/owner/PRE通过并授权，作者保存自读，root实际正文/完整直接两侧/本人注POST通过，未复现，不授DAY。

- `SF-2026-ARXIV-2605-03403` — Daily2026-05-07补May06；[GRPO-TTA exact-v1](https://arxiv.org/html/2605.03403v1) §3/Eq1–11/Alg1、§4.1–4.3/Tables1–4。2+2+2=6，仅确定性类别组、自reward与每图reset分责；保β0、非防坍缩证书、参数mask未唯一化及约20倍整批测试费用，不采持续在线、完整实现或普遍质量。未核代码/复现。

- Daily2026-05-09补May08：2605.06534v1§4–6，6分必要Source R10通过；只采独立virtual KV/共享物理页与TTFT/TPOT双余量共服，保abort/reroute、正确旧权重/shard及稀疏失利/额外GPU预算反侧；未核实现/复现，不授同预算、bitwise或SLO保证。唯一TRAIN-GRPO。

- `SF-2025-ARXIV-2507-01551` — Noether，Daily2025-07-04补Jul3；[SPRO exact-v1](https://arxiv.org/html/2507.01551v1)§2–5/Eq1–14/Alg1/Table1必要，2+1+2=5，prefix信号/同索引valid人口与outcome分责具体差额深入，Ohm73必要Source及理论反例复用。不采真实credit/无偏/无长度偏差、熵即无hack或零费保证，快照/系数/更新边界与fallback近文；未核实现/曲线/复现。正文与本人注已按root协调实际保存，Ohm85一次真实非writer完整新增/完整两侧/本人注POST已通过，依root协调授权生效并释放本精确位。

- `SF-2025-ARXIV-2507-06573` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.06573v1)§3/4.1–4.4/Tables1–4/Limitations/A/C/Table5实际必要，2+1+2=5，具体反馈差额加深。只采per-question EMA/正权与prefix条件分责，保过滤全对/有限pass/初始化与采样归一未闭、任务反退与全费；不采完整概率recipe或真实能力/课程保证。未读全附件/像素/代码或复现，identity/无hint验收与回退为项目推导；Newton74/79必要Source/5分与逐字PRE通过；root已协调本指定单段/独立marker/本人注，已按稿真实保存，Newton86一次实际完整新增/完整直接两侧/本人注非writer POST通过，已生效并释放指定窄位；不代整日DAY。

- `SF-2026-ARXIV-2605-13536` — Daily2026-05-15补May14；2+2+2=6，v1§3.3/3.4/4.1–4.4与v2同gate/结果修订域由reader一次实际读、作者复用。仅采relative proxy/variance触发真反馈；保低variance漏检、testbench支持/资源反退和73h不同steps/42h回退费用，不混Forge81.5/HLS84.7或v1/v2 kernel数，不授无hack、净8.5×或Serving硬件结论，未核artifact/复现。

- `SF-2026-ARXIV-2605-13641` — Daily2026-05-15补May14；[exact-v1](https://arxiv.org/html/2605.13641v1)reward gap/IQR/log-CDF、co-occurrence白化与T3/T4必要域由readerR31一次实际Source、作者有限复用，2+2+2=6/实际差额深入。保ties/IQR0/CDF端点/奇异矩阵保护未闭、decorrelation非独立、等权改变偏好与Creative/GPQA/FullStack反退和全费；不采完整数值recipe、Shannon信息解释或lowcost，未核实现/复现。

- `SF-2026-ARXIV-2605-13217` — Daily2026-05-15补May14；[exact-v1](https://arxiv.org/html/2605.13217v1)§2.2/3/4/6与A–C由readerR53一次实际Source、作者有限复用，2+2+2=6/非参数state baseline差额深入。保exacttext非Markov、含自身/全singleton整段零信号、task-step归一/几何ratio非jointIS、1.5B Heat反退与3seeds/160updates及非全matched前作，未核实现/复现。
- `SF-2026-ARXIV-2605-11853` — Daily05-14补May13，作者exactv1§4–5/A/B1/C2–5/D必要，2+1+2=5，divergencetrigger/entropyend span gap深入；保logratio非KL/非causal、正权非均值或variance保证、empty/constantguard与全费、局部反侧，无实现/复现，root必要Source、actual owner与逐字PRE通过；独核实际域见本日SUP_REVIEW，不冒称作者全部域，root R20实际保存正文、完整直接两侧与本人注POST通过，窄位释放；非整日DAY。
- `SF-2026-ARXIV-2605-12058` — Daily05-14补May13，作者exactv1§3–5/I1/I3/I4必要，2+1+2=5；只采powermean局部梯度分配gap，保sequenceclip不同/非jointIS、同组依赖、weightedorthogonality/secondmoment非variance与strictendpoint缺口、任务/端点反侧/全费，未核全部proof/实现/复现，root必要Source、actual owner与逐字PRE通过；独核实际域见本日SUP_REVIEW，不冒称作者全部域，root R20实际保存正文、完整直接两侧与本人注POST通过，窄位释放；非整日DAY。
- `SF-2025-ARXIV-2507-01006` — root，Daily2025-07-02补Jul1单项；[exact-v1](https://arxiv.org/html/2507.01006v1)§2–7、T1/2及相关caption必要，2+1+2=5，具体无效组比例EMA/生成预算接口gap加深。官方Jul1报告声明与Jul2 arxiv公告分责，不回填currentv6；保选择人口/极端guard未闭、联合recipe非独立因果、valid分母/多域反侧及全部费用，不采普遍去KL/entropy、性能/过程正确或安全保证。未核图像素/实现/复现；Newton108已实际必要Source/具体owner/逐字PRE通过，root按当前完整两侧协调并保存一段/独立marker/本注，待Newton一次实际POST，未预日级。

- `SF-2026-ARXIV-2605-13803` — Daily2026-05-15补May14；[exact-v1](https://arxiv.org/html/2605.13803v1)§3.1–3.3/Eqs1–10、§4–5/T1–7/Limit/A2–4/Eqs15–17/T8–10必要，2+2+2=6。仅intra×inter与tIoU资格/交替冻结差额，保pseudo时间/同corpus非matched因果、Charades/TVG/ET/扩数/SODAc反侧、4A100/2fps/B1G2与全部费用；testbootstrap非trainseed。Current仅v1，未核实现/复现/图像像素。

- `SF-2026-ARXIV-2605-14558` — Daily2026-05-16补May15；[exact-v1](https://arxiv.org/html/2605.14558v1)§3–5/Eq4–7/T2/F7–8及B/C2–3必要，2+2+2=6，训练信用与环境action支持集差额深入。保raw-logit gauge/prefix人口、α0/β过强反退和reference/全rollout费用；不采真实信用、校准uncertainty或零费保证，未核实现/复现。

- `SF-2026-ARXIV-2605-15855` — exact-v1§3–5/Eq1–13/Th1–2/Lemma1/T1–2/补3.1–3.5/T3/必要4.2，A38/R79必要独核，2+1+2=5。只双readout→更新人口；保曲率零≠gain零、理想score假设、离散阈值未闭/多指标及墙钟反退与全费，不授可执行最优窗/抗hack；未核artifact/像素/复现。

- `SF-2025-ARXIV-2509-03646` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.03646v1) §2–4/6，2+1+2=5，具体SG支持/符号敏感advantage接口深入。保成功轨迹/外部标注代理、频率熵非语义真值、中心化原式、Llama反退/T1重复外引数值与全费用；不授内部两阶段、显著性、完整PPO理论或通用收益。未核图像素/代码/复现；Newton必要Source/具体owner/逐字PRE已通过，root已协调本指定一段/独立marker/本人注窄位；已按批准稿实际保存，Newton17一次实际完整新增/完整直接两侧/本人注非writer POST通过，按已协调规则本指定窄位生效释放；不代整日DAY。
- `SF-2026-ARXIV-2605-15764` — Daily2026-05-19补May18；exact-v1 §3–6/Eq1–5/T1–4/A7/C1–4/T13–14/E必要域，A51.2/R116复用，2+1+2=5。只参与者集合reward接口，不授关系/时序/内部attention真值；保子集74.2%、struct混杂/反退、C1归一口径与全部费用及高风险禁用，不授训练recipe、实现或复现。

- `SF-2025-ARXIV-2509-02479` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.02479v1) §2–3/4.1–4.4/Table2–3/6必要，2+2+2=6，仅反馈条件/整trajectory筛选与信用人口分责。保logit因子有界/ratio前提、parserproxy/删样选择、group归一未知、moreturn非全优/正确子人口模式与全费，不采低概率唯一因果、无偏/准确完整loss或生产安全；未核全Table1/图/代码/复现。Ohm§87必要Source/评分/具体gap/逐字PRE通过，root已协调本指定一自然段/独立marker/本人末注；已按批准稿真实保存，Ohm§99一次真实非writer完整新增/完整直接两侧/本人注POST通过，按root既协调本指定窄位即时生效释放；不预整日DAY。
- `SF-2026-ARXIV-2605-15951` — Daily2026-05-19补May18；exact-v1 §3–5/Eq1–9/T1–7/必要fallback reader R126唯一原证、作者实际完整消费，2+1+2=5。只GT相对cost反馈双消费/符号credit分责；保initial0/assignment/FP/σ guard、T4捆绑/反退、未核supp预算及全部initial+revision费，不授PBRS不变/无偏、完整recipe、代码或复现。

- `SF-2026-ARXIV-2605-15803` — Daily2026-05-19补May18；exact-v1 §3–6/Eq1–13/T1–2/A Al1/B1–2/T3必要域reader R155唯一原证、作者完整消费，2+2+2=6。只扰动condition生产与原condition评训分责，保variance/semantic/hacking反例、Eq7/Al1未闭、单seed/反退与300步text优化全费，不授无偏/净提速、recipe、实现或复现。
- `SF-2026-ARXIV-2610-03984` — [exact-v1](https://arxiv.org/html/2610.03984v1)，Daily2026-10-07/Oct6窗，2+2+2=6；§2.3/3.1–3.6有限negative、weighted assertion credit、固定bank与匹配credit反侧；reader1必要Source/date/owner及literal PRE/实际POST另记，未核代码或复现。

- `SF-2025-ARXIV-2509-06949` — Darwin继任Godel，Daily2025-09-10补Sep9；Bacon§19独立[TraceRL exact-v1](https://arxiv.org/html/2509.06949v1)必要§2–6/A/B.1–B.5/C.1与PDF B.6完整算法，作者直接复用该原证有效层并实际owner对读，2+2+2=6，具体gap深入。仅真实trace/相邻组合并/条件与credit粒度/block可见slice接口；保s>1非likelihood等价、critic付费非过程真值、配置冲突/扩block反退与完整费用，不授无偏PG或15.4%墙钟。未核图像像素、代码/实现或复现；Bacon§19 Source/正式评分/唯一Ch33窄gap、§21逐字PRE已过，root已新授本原一段/独立marker/本人末注精确位；已按原稿真实保存，Bacon§31一次真实非writer完整新增/完整直接两侧/本人注及限定差额POST通过，本指定窄位即时生效释放；本注仅行政同步既成事实，不等root第三核，不预日级。

- `SF-2025-ARXIV-2509-06923` — Darwin继任Godel，Daily2025-09-10补Sep9；Bacon§33独立[SEELE exact-v1](https://arxiv.org/html/2509.06923v1)必要§3–6/T1–2/A完整理论与Alg1/B完整目标及C/D/E必要文字，作者直接复用该有效原证并实际Ch33 owner/两侧对读，2+2+2=6，具体gap深入。仅同题hint-rate/accuracy在线拟合逆控制器及伪端点/可达域/混组/两loss支持分责；保有限采样、Fisher PSD非可逆/CR不等式/上界不授50%普遍最优、原目标口径及全费，不采完整recipe/无hint能力或省费保证。未核曲线像素/未呈现的E prompt/代码或复现；Source/评分/唯一Ch33小gap已过，逐字PRE已过，root新授本原一段/独立marker/本人note精确位后已实际保存；Bacon§42一次真实非writer完整新增/完整直接两侧/本人注/限定差额POST通过，本指定窄位即时生效释放。本注仅行政同步既成事实，不重Source/正文或等root第三核，不预日级。

- `SF-2025-ARXIV-2509-06941` — Darwin继任Godel，Daily2025-09-10补Sep9；Bacon§52独立[Outcome-based exact-v1](https://arxiv.org/html/2509.06941v1)§2–4/6/A.1–A.6全部理论/Alg1–3/B/D3–4/E必要域，作者完整消费有效原证并实际Ch33 owner/两侧对读，3+2+2=7。仅final-answer等价类历史计数bonus vs组内重复非正惩罚，保Mean/Con符号/全对关闭、N0/更新时钟未闭、answer-loss mask非防hacking证明、历史陈旧/Batch循环、heldout/pass@k反退与全费。A2幂下界方向与A5 Lemma A8/Proof A9显式反例使依赖保证隔离，不采用该发现界/普适理论、不自行修证明；方法有限实证另责。未核全部C曲线/像素/代码/实现或复现；Source/原7分/唯一Ch33小gap已过，逐字PRE已过，root新授本原一段/独立marker/本人note精确位后已实际保存；Bacon§56一次真实非writer完整新增/完整直接两侧/本人注/限定差额POST通过，本指定窄位即时生效释放。本注仅行政同步既成事实，不重Source/正文或等root第三核，不预日级。

- `SF-2025-ARXIV-2509-08755` — Carson，Daily2025-09-12补Sep11；exact-v1必要§2–5/A/B及Eq1–3/图3/7，2+2+2=6。仅训练环境step-cap课程及静态长短上限反侧，保训练/测试预算分责、配置/表数口径冲突、全费与退路，不采adaptive selector数值、框架可靠或全费省。Zeno35必要Source/正式采用/唯一Ch33差额/原逐字PRE已实际通过，root新授完整14872 inline后/稀有轨迹首段前仅本原一段/独立marker/本人注；本次已保存，Zeno40一次真实nonwriter完整新增/完整直接两侧/本人注/限定差额POST已通过，本指定窄位生效释放，不等root第三读，不授DAY。未核实现/复现。

- `SF-2025-ARXIV-2509-06278` — Darwin继任Godel，Daily2025-09-10补Sep9；Bacon§95独立[TableMind exact-v1](https://arxiv.org/html/2509.06278v1)§3–6/Eq1–7/T1–3/必要图注，作者实际完整消费有效Source/原2+2+2=6/唯一TRAIN-GRPO Ch33差额并对读当前完整邻接。仅reward–lengthnorm logprob错序pair→两端平均乘子×原advantage接口；保高reward仍可负A/不保零均值或校准、tie/std0/无pair/alpha/快照/stopgrad/多轮mask未闭、复合reward/工具proxy与T3反退及表文口径和全费。不采完整recipe、单机制因果/稳定或sandbox安全保证；未看图像像素、核完整prompt/真实轨迹标签/实现权重/执行或复现，逐字PRE/root新位/实际POST按后到事实记，不预DAY。 Bacon§99逐字PRE/root新精确授权后已真实保存，§103一次实际nonwriter完整新增/完整直接两侧/本人注POST通过，第15整合生效释放；仅同步既成事实，不第三Source/书段，不授DAY。

- `SF-2026-ARXIV-2605-24828` — Daily2026-05-27补May26，exact-v1§3.1–3.2/4.1–4.2/4.6–4.8，root R44有限Source，2+2+2=6；单thinking-node/冻结actor的credit单元gap深入，保调用条件混杂/固定六步/有限文字环境/反退与全费。未核代码/复现。root授本指定一自然段＋本人注窄位，作者实际保存并完整读回新增/直接两侧，root R52实际完整新增/完整直接两侧/本人注唯一POST已通过，指定窄位生效并释放；仅同步既成时态，不预日级验收。

- `SF-2026-ARXIV-2605-28150` — Daily2026-05-29补May28自然日；精确v1必要方法、关键对照及直接限制见本日SUP_SOURCES A5。root已实际必要Source与具体owner比较通过并授本两段＋本人注窄位；作者实际保存，root已实际完整新增、完整直接两侧与本人注唯一非writer POST通过，窄位释放；不预DAY。仅采用正文限定命题，未核无关附件、实现或复现实验。

- `SF-2026-ARXIV-2605-28014` — Daily2026-05-29补May28；ROSD exact-v1 §3/4.1/4.4–4.6/Limitations，2+2+2=6；quote与idea消费者、suffix/失败full及正确全token分责，保OOD低于GRPO与全费。root必要Source/具体owner通过并授本一段＋本人注，作者实际保存，root已实际完整新增、完整直接两侧与本人注唯一非writer POST通过，窄位释放；不预DAY。未核代码/复现。

- `SF-2026-ARXIV-2605-28388` — Daily2026-05-29补May28；RFGO exact-v1 §2.2–2.3/3/4，2+1+2=5，具体feedback身份差额加深；保binary调幅与zero-variance换proxy分责、basis/人口/非causal与全费。root必要Source/具体owner通过并授本两段＋本人注，作者实际保存，root已实际完整新增、完整直接两侧与本人注唯一非writer POST通过，窄位释放；不预DAY。未核无关附录/代码/复现。

- `SF-2026-ARXIV-2605-28295` — Daily2026-05-29补May28；精确v1必要方法/评价/反侧与实际owner差额见SUP_SOURCES A7。root必要Source与具体完整邻接通过并授本窄写＋本人注；作者已保存，root已实际完整新增、完整直接两侧与本人注唯一非writer POST通过，窄位释放；不预DAY。仅采正文限定机制，未核无关附件/代码或复现实验。

- `SF-2026-ARXIV-2605-28791` — Daily2026-05-29补May28；必要精确v1/实际owner差额见SUP_SOURCES A8，root实际必要Source与完整owner邻接通过并授本指定窄位＋本人注；作者已保存并顺读新增/完整直接两侧，root唯一非writer实际POST通过，窄位释放，不预DAY。仅采正文限定机制与证据界，未核无关附录、代码或复现实验。
- `SF-2026-ARXIV-2605-28023` — Daily2026-05-29补May28；必要精确v1及实际owner差额见SUP_SOURCES A11，root实际独核通过并授本一段＋本人注；作者真实保存并顺读完整新增/直接两侧，root已实际完整新增/直接两侧/本人注唯一POST通过，窄位释放，不预DAY。只采正文限定接口与证据边界，未核无关附录、实现或复现。

- `SF-2026-ARXIV-2605-29847` — Daily2026-05-30补May29；精确v1必要Source/当前owner/A56原逐字PRE由唯一reader R101实际通过，首次2+2+2=6。只通用shared-policy双角色/LOO与版本化reward接口，不采用领域应用结果、peer真值或防hack保证；空批/常向量guard、外部grader及全费近文。root已授本原单段+本人注，作者实际保存，唯一reader R102已实际读完整新增/直接两侧/本人注POST通过并释放；未核实现/复现，不预DAY。

- `SF-2026-ARXIV-2605-29496` — Daily2026-05-30补May29；reader R114唯一必要Source，作者A75实际消费，2+2+3=7；当前TRAIN-GRPO具体跨阶段信用边界/原PRE经R121通过，conditional短语已按实际Acc(r|p)行政准确化。root协调授14054后/PACE前原一段+本人注，作者实际保存；仅受限SFT/RL权重与reward不同机制、保非轨迹因果/单run/全费，不授泛化理论，未核实现/复现；唯一reader R124已实际读完整新增/直接两侧/本人注POST通过并释放，不预DAY。

- `SF-2025-ARXIV-2509-06024` — Darwin，Daily2025-09-10补Sep9；exact-v1§3–4/Eq8–14、A两完整模板/Alg1、B3/E–G必要，2+1+2=5，仅条件logprob差入sequence reward与validation长度带后缩signedadvantage分责。保RR负差/模板混杂、负A衰减/旧成功人口、detach/goldspan/空桶未闭、联合预算和深度反退及全费，不采faithful质量/完整recipe/净降本或SLO；未核全部图像/实现/训练复现。
- `SF-2026-ARXIV-2610-25693` — Daily2026-10-21补Oct20；oct21_resume_reader R168必要Source/actual owner/完整PRE原样通过，root具名授本精确单段+本人注。作者已真实保存并完整自读新增/完整直接两侧及本人注，reader R177唯一非writer actualPOST已通过，窄位生效释放；仅行政同步既成事实，不第三核。未核代码/复现，不授DAY。
- `SF-2026-ARXIV-2610-24137` — Daily2026-10-21补Oct20；oct21_resume_reader R176必要Source/actualowner/完整PRE原样通过，root授精确单段+本人注。作者已真实保存并完整自读新增/完整直接两侧及本人注，reader R182唯一非writer actualPOST已通过，窄位生效释放；仅行政同步既成事实，不第三核。未核代码/复现，不授DAY。
- `SF-2026-ARXIV-2610-25876` — Daily2026-10-21补Oct20；oct21_resume_core_author B-R14必要Source/actualowner/完整PRE原样通过，root授精确单段+本人注。作者已真实保存并完整自读新增/完整直接两侧及本人注，core B-R26唯一非writer actualPOST已通过，窄位生效释放；仅行政同步既成事实，不第三核。未核代码/复现，不授DAY。
- `SF-2026-ARXIV-2610-25092` — Daily2026-10-21/Oct20；B30必要原源/actual owner/完整最小PRE已由独立复核者B-R38通过，依root精确窄授保存原批准单段。采用边界与反侧/全部费用保正文，不授通用保证或实现/复现。作者已自读实际完整新增/完整直接两侧/本注；独立复核者B-R42一次actualPOST通过，窄位生效释放，仅行政同步不第三读，不授DAY。
- `SF-2026-ARXIV-2610-25384` — Daily2026-10-21/Oct20；C06必要原源/actual owner/完整最小PRE已由独立复核者R209通过，依root精确窄授保存原批准单段。采用边界与反侧/全部费用保正文，不授通用保证或实现/复现。作者已自读实际完整新增/完整直接两侧/本注；独立复核者R213一次actualPOST通过，窄位生效释放，仅行政同步不第三读，不授DAY。
- `SF-2026-ARXIV-2610-25269` — Daily2026-10-21/Oct20；C10必要exact-v1 Source/actual owner/完整PRE已由core B-R46原样通过，依root既授精确窄位保存原单段/唯一marker。保受限人口、直接反侧与全部费用，不授一般正确或执行安全；未核实现/复现。作者新增/完整两侧/本注已实际自读，core B-R47唯一actualPOST通过，窄位生效释放；本注仅行政同步不第三读，不授DAY。
- `SF-2025-ARXIV-2509-06283` — Darwin，Daily2025-09-10补Sep9；exact-v1 §2–5/Eq1/T1–2必要，拟2+1+2=5/唯一Ch33。仅partial新MC初态与环境步数signed advantage重权；保非跨policy续写、状态/过滤和loss人口未闭、单步非全费及质量边界，不采榜单/科学应用/无偏稳定或精确recipe；未核像素/数据/实现或复现，PRE/root fresh位/actualPOST仅按后到事实。

- `SF-2025-ARXIV-2509-09852` — Carson，Daily2025-09-16补Sep15BJT；[exact-v1](https://arxiv.org/html/2509.09852v1) §3–6/Eq1–10/T1–4、Appendix B–G必要定义/反侧；Zeno18首准备、Carson REPAIR13一次非准备者采用，2+1+2=5。仅多源双向soft topic匹配的reward对象/失效/费用边界；保teacher/embedding非蕴含、many-to-one、权重与输入不同、训练/decoding重复分责及完整费用，不采普遍faithfulness、reward防hack或净加速。未核代码/复现；Zeno29原三项逐字PRE已通过，root本轮fresh授本精确三项，Carson已实际保存；Zeno35唯一完整nonwriter actualPOST已通过，I3生效/窄位释放，仅同步既成事实，不授日级完成。

- `SF-2025-ARXIV-2509-10396` — Carson，Daily2025-09-16补Sep15BJT；Zeno114首必要准备，本人REPAIR70一次实际采用exact-v1 §2–4/式1–7/算法/表1、§6/A表2/C必要长度与notice，2+1+2=5/唯一Ch33。只全错组触发非final gold chunks的completion内填/成功筛后混组分责；保条件采样非原on-policy、mean-field偏差、entropy非过程真值、SFT/额外rollout全费与独立无hint验收。不采全局SOTA、无偏/免泄漏/普遍防塌缩或净加速，HTML渲染日期异常不冒历史字节认证。未核图像素/代码或复现；Zeno123原三项/完整邻接逐字PRE通过，root本轮fresh仅授原三项后本人真实保存，Zeno129唯一实际完整nonwriter POST通过，I13生效且窄位释放；未作日级验收。

- SF-2025-ARXIV-2509-07430 — Darwin，Daily2025-09-11补Sep10；exact-v1 §3–6/式1–11/T1–4、C/D/E必要域/T5–8和G证明链，正式原2+1+2=5。仅近全对分题/正确答与旧概率静态保留支集、在线探索分账；保筛后非完整ref测度、JS不同题人口/实现桥、KL-TV及δ保证未闭、局部反退/选模和全部费用。未读全style/案例/图像素、代码或复现；唯一TRAIN-GRPO Ch33小gap，Bacon225必要采用/226纯PRE通过，root本次fresh仅授原三项，Darwin已真实保存，Bacon229唯一实际完整POST已通过，本轮I10生效/窄位释放；仅同步既成事实，不第三核，不授DAY。

- `SF-2025-ARXIV-2509-10260` — Carson，Daily2025-09-16补Sep15BJT；Zeno156首必要包，本人REPAIR91一次实际采用exact-v1 §2–5/式1–4/表1–4、A2规则/A4全部reward/A5设置及表6、notice，2+1+2=5/唯一Ch33。仅层级合法性/加权标签reward再乘response一致性门，不采reasoning或视觉真值/防hack；保只标两处/三秒normal/文字忽略、标签统计冲突、重采样人口与binary F1/分项反侧、未闭GRPO分母/全费。未看像素/核裁判实现或复现；Zeno173原三项纯PRE通过，root本轮fresh仅授原三项，作者已真实保存并自读；Zeno176唯一actual完整nonwriter POST通过，实际I22生效/位释放；仅同步既成状态，不第三Source/书段或授DAY。

- `SF-2026-ARXIV-2606-02031` — Daily2026-06-03补Jun02；[精确v1](https://arxiv.org/html/2606.02031v1)§4/5.4–5.5/T4/A相关配置必要，2+1+2=5。只采horizon/context训练支持与相同managed context分责；保fullhistory非summary、同15-step基准、K2增退/额外费用、SFT分布混杂、阶段计费歧义与去abort人口，不授普适最优、judge真值/生产可靠或复现。root首次必要/actualowner原单段经jun03_next_reader R59独立Source/PRE通过；已真实保存与完整邻接自读，jun03_next_reader R61已唯一实际POST通过生效释放，本注仅行政同步、不第三正文审阅，不预DAY。

- `SF-2026-ARXIV-2606-13795` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.13795v1)§2–4/Eq2/4–7/Alg1–2、C.1–2、E.2/F.1必要，3+2+3=8。仅gap梯度/当前rollout蒸馏与policy更新分责，保ideal oracle/occupancy/上界gap条件、实际正则非理论保证、seed/β反侧与全费；未核代码/复现。作者唯一首备，jun16_review§5必要/actualowner/整体PRE通过并窄授；已按批准单段与本人trueH2注真实保存，reader§6唯一实际POST通过、窄位生效释放，本注仅同步既成，不预日级完成。

- `SF-2026-ARXIV-2606-15576` — Daily2026-06-17补Jun16；root§42唯一首次必要§3/4/5.3/Limits/A4/G复用，原2+1+2=5，同group peer只进teachercontext/原student状态与KL(T||S)具体差额深入。保accepted非逐步真值、firstdiv非语义、hardtail/onesample/stale与长teacher/fullvocab全费，不授理想teacher/普遍无偏或净省费；未核实现/复现。root§48实际必要/actualowner/逐字PRE通过并窄授；作者已真实SAVE，root§49已唯一实际完整POST通过，本指定窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2510-01444` — Hilbert，Daily2025-10-04补Oct03；VOGUE exact-v1 §2–4/Alg1/T1–3/6/A2 T4–11/A3必要，2+1+2=5，仅raw/noisy独立rollout与detached敏感度bonus/对应分支更新资格gap。保flip/噪声非自动保义、零敏感仍错、β2 cap不误翻负、KL非直接regularizer、prefix/recipe未闭、局部反退/双view与全部费用；不授真实perception、全目标无偏/稳定或净速。未核全prompt、图像素/code/weights或复现，不借2026 DUPL后版；PRE/POST只据唯一reader真实层。

- `SF-2025-ARXIV-2510-01399` — Hilbert，Daily2025-10-04补Oct03；DisCo原2+2+2=6，旧§3.2/3.3/4.3/T2必要有效复用、A180/R191仅新评价/配置/费用实际层，remove-one对象局部消歧非第三全部Methods。只可变多实体output/全facepool逐图credit与人数/identity分责gap；保UFA空/单pair、GIS过count/聚类桥接、有限count/GIS/Action反退、HPSv3/v2分责、D/E配置未闭及全部费用，不授真实identity/公平、完整recipe/净速或更高人数/video。未核图像素/Project/实现或复现，不借2026v3，PRE/POST只据唯一reader真实层。

- `SF-2025-ARXIV-2510-01586` — Hilbert，Daily2025-10-04补Oct03；AdvEvo-MARL原2+2+2=6，旧作者§4/5.3有效必要、R229首次独立核心与A215/R230新增§5.1/2/4/6/7直接评价配置已成。只同episode同role相互作用agent回报公共baseline的人口consumer差额；保selfmean/常量或n1零A/独立条件缩放非交互无偏、soft安全换权/finalASR与CR分轴、预算/数据名未闭和局部反退/全费，不采方差最优、协作涌现因果、未知攻击/部署安全或无overhead。未核payload附件/图像素/code/复现；PRE/POST只据唯一reader真实层。

- `SF-2025-ARXIV-2510-02172` — Hilbert，Daily2025-10-04补Oct03BJT；[RESTRAIN exact-v1](https://arxiv.org/html/2510.02172v1)R360唯一首必要§2–5/E1–7/T1–4/A–G直接域，A334仅E3–6/A-B/mixedadv与PDF印8/19关键关系另一角色核，2+2+2=6。仅逐distinct-answer loss/整组门槛/冻结baseprompt权重三分责；保正确minority可负、E4重算/offset/zero-variance未闭、F4两橙误读已局部纠正且TTRL退化可见、F8a图文反向/局部table反退及全部费用，不采完整recipe、truth、offline稳定因果或永不collapse/净加速。未核全部图像素/代码或训练复现；整体PRE/真实SAVE/selfread/唯一POST只本日canonical实际层，本注不预签。

- `SF-2025-ARXIV-2510-02212` — Hilbert，Daily2025-10-04补Oct03BJT；[DiFFPO exact-v1](https://arxiv.org/html/2510.02212v1)A373唯一首次必要§2–4/6/E1–15/Th1/Ass2/Th3/T1–3，原2+2+2=6，仅固定snapshot两段条件代理与prompt连续threshold action/独立header consumer差额深入。保KL方向/局部-全路径和stateoccupancy、局部IS/双clip非无偏认证、五seed选best/ET与NFE反侧和全费；不采原law、普遍策略改进/最优预算或净速，未核F2–4像素/代码/后版或复现。关键独核/整体PRE/真实SAVE/fullselfread/solePOST仅本日canonical实际后到层，本注不预签。

- `SF-2025-ARXIV-2510-02227` — Hilbert，Daily2025-10-04补Oct03BJT；[AMPO exact-v1](https://arxiv.org/html/2510.02227v1)R410唯一首次必要§3.2–3.4/E3–7/§4/T1–7/A1直接域，A388只具名关键采用，原2+2+2=6，仅G8全错触发/整条teacher概率选择/增强组共享优势与来源归约consumer差额深入。保8491可解交集/最短筛/topk、gold概率非理解、teacher分母非选后proposal、noff0叙述与变长reduction差额、更多teacher/ID-OOD反侧及128对88GPUh/全部池与评分费用；不采完整recipe、无偏/能力必扩或净省费。未核全部cases/图像素/源码或训练复现，整体PRE/真实SAVE/fullselfread/solePOST仅本日canonical实际后到层，本注不预签。

- `SF-2025-ARXIV-2510-02230` — Hilbert，Daily2025-10-04补Oct03BJT；[Reasoning Boundary exact-v1](https://arxiv.org/html/2510.02230v1)R418唯一首次必要§3–6/E1–9/T1/A1/2/4/B/C/D与E–I决定文字域，A397仅具名关键采用，原2+2+2=6，仅currentgreedy题门/base保留consumer与固定旧路径诊断分责差额深入。保小步/期望vs采样梯度、旧路径logprob非全部正确质量、真实奖励/greedy门类型与ForwardKL双干预未闭、Pass1/大k反侧及全部筛选训练探针费用；不采普遍winnerlaw/完整recipe/能力支持必缩或净省费。未核全部图像素/cases/源码或训练复现，整体PRE/真实SAVE/fullselfread/solePOST仅本日canonical实际后到层，本注不预签。

- `SF-2025-ARXIV-2510-02245` — Hilbert，Daily2025-10-04补Oct03BJT；[ExGRPO exact-v1](https://arxiv.org/html/2510.02245v1)R426唯一首次必要§3.2/4/E4/5–6/T1/A/C/D/E/F决定域，A405仅具名关键采用，原2+2+2=6，仅question候选/lastAcc与退休、current读出选单anchor和K−1fresh混组consumer差额深入。保两entropy定义不齐、筛后proposal/完整W条件与实际shaping自限、桶/退休/fallback未闭、局部反退/testvalidation及默认6.25%条数/全部buffer与生成训练费用；不采完整recipe/无偏混合GRPO/普遍稳定或净速。未核全图像素/全部cases/regex/源码或复现，整体PRE/真实SAVE/fullselfread/solePOST仅本日canonical实际后到层，本注不预签。

- `SF-2025-ARXIV-2510-02249` — Hilbert，Daily2025-10-04补Oct03BJT；[CER exact-v1](https://arxiv.org/html/2510.02249v1)A410唯一首次必要§3–6/式1–8/T1/A1–2，R435仅关键另一角色采用，2+1+2=5，仅correct-only自身全词表终点均熵sequence reward接口差额深入。保非在线stop、均值不识别顺序/低熵尾反例、组内signedadvantage、局部准确率回退/无同预算单项消融、训练与eval配置分责及全部费用，不采最优停止/探索保持/全域无损或净速。未核图像素/源码权重或复现；整体PRE/真实SAVE/fullselfread/solePOST仅本日canonical后到实际层，本注不预签。

- `SF-2025-ARXIV-2510-02263` — Hilbert，Daily2025-10-04补Oct03BJT；[RLAD exact-v1](https://arxiv.org/html/2510.02263v1)R442唯一首次必要§3–7/E1–4/T1–3/A1–2/Alg1/B1–2决定域，A420仅具名关键采用/R444 SFT5epoch窄纠正，2+2+2=6，仅当前solver条件outcome→proposal反馈与noabs任务advantage门/KL/两role差额深入。保绝对条件均值非因果delta、offlineRFT与solver分责、局部/四提案事后best/单模型失败及条数预算与全费，不采完整recipe、faithful可复用内部算法/普遍无泄漏或净速。未核全图像素/源码/真实训练API或复现；整体PRE/真实SAVE/fullselfread/solePOST仅本日canonical后到实际层，本注不预签。

- `SF-2026-ARXIV-2610-32212` — Daily2026-10-27，SOPO exact-v1 §3/4/5.2–3/6/8/B必要，2+2+2=6，仅teacher可见gold/student条件与轮均reward×轮因子在group归一前的信用差额。保提示非无泄漏、单turn部署另验、offlineSFT对照多因/非严格全费匹配、固定checkpoint重复非训练seed及全费，不授无偏、无gaming/普遍探索或生产幻觉防御，未核代码/复现；实际独核/POST见本日REVIEW。

- `SF-2025-ARXIV-2510-08457` — Aquinas，Daily2025-10-11补Oct10；A60首次必要HTML776654B，Godel R124关键核§3.2.2/AppE/F/G/K及actual差额。2+2+2=6，仅给定windowmask后独立reference-KL权重乘rho的接口；同批lambda恒0、0–1/整数难度门、mainref/Algold、完整AEPO recipe/operationalbudget与普遍variance/性能归因均隔离，不借子接口恢复中心保证。保token/pathKL、mask时钟、全部采样/校准/训练费与退路，未核全部理论J/L/图像素/实现或复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2025-ARXIV-2510-08549` — Aquinas，Daily2025-10-11补Oct10；exact-v1 HTML HTTP200/634365B完整；§3–4/式1–18、5.3/T2–3、A3完整Listing6/配置、B2/3决定理论域与C3完整必要。2+1+3=6，仅原policy采样后按response entropy/positive A改变update logits/logprob的surrogate接口；保B3冻结目标/期望和正质量假设、正文adv补偿与实现省略、stage1 top20logits非20%位置、GSPO MATH反退/上界ablation与全费，不采硬entropyfloor/原PG或KL精确等价/全局稳定。未核连续控制/图像全部实验与其它附图/外部代码运行或复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2025-ARXIV-2510-08554` — Aquinas，Daily2025-10-11补Oct10；exact-v1 HTML HTTP200/exit28，777272/1358062B partial；必要§2–4/式1–6/Alg1/T1–3、A总方差、B全部必要方差/偏差假设与证明、C单调/凸性命题证明、D配置/奖函数均完整到达并实际读，缺尾示例不作完整取得。2+2+2=6，仅外层固定求积节点/内层随机mask的估计器分责；保负ELBO比率、Bernoulli E[c]=Lt与t²假设冲突、端点噪声/求积偏差、KL噪声方向和分项反退/全费，不采完整GDPO recipe、普遍O(1/N)或O(1/N²)、精确PG/全局稳定。未核全部图曲线/示例/code或复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical真实层。

- `SF-2025-ARXIV-2510-08540` — Aquinas，Daily2025-10-11补Oct10；Godel R134 exact-v1 HTML684011B/§3–4/式1–6/T1–4/A2–5首次必要完整消费。2+2+2=6，仅当前成功计数门控独立专家CE、保留原group/PG的接口；保G5/门2、经验计数非成功概率、归约/空集/时钟未闭、终值非逐步反思、数学混训/人口反退与全部费用，不采防hack/纯反思迁移或完整AHPO recipe。未核42任务全部prompt/图像素/code/运行复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical真实层。

- `SF-2025-ARXIV-2510-08696` — Daily2025-10-14补Oct13，exact-v1§3–7/D1–2，2+1+2=5，具体全负组重标gap深入；理论D与几何均值/估计/负组demean分责，保等置信退化、verifier与部分pass@k反侧及全费用，未核代码/图曲线像素或复现；整体PRE由Planck R15通过，实际SAVE/完整自读/POST只按本日canonical真实层，不由本注预签。

- `SF-2025-ARXIV-2510-11062`：Popper，Daily2025-10-15补Oct14，Stronger Together exact-v1 §4/Alg1/Eq4/§5配置、角色共享反侧/Table3/Limitations，2+2+2=6。仅同观察分支分组/全组更新与greedy后继消费分责；保history/hash身份、不同SA/MA预算和完整费用，不采无偏归因/专化普胜或生产安全。未核代码/复现；整体PRE/真实SAVE/自读/solePOST只本日canonical后到层。

- `SF-2025-ARXIV-2510-11370`：Popper，Daily2025-10-15补Oct14，exact-v1 §3–5/Eq4–9/完整Table1与必要配置，2+2+2=6。仅mask固定/learner连续权重重算及prefix双缓存身份差额；保残余mismatch、TIS叠加反退/最佳step与完整费用，不授数值相等/无偏/生产稳定，未核代码/复现。整体PRE/SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2025-ARXIV-2510-11683`：Popper，Daily2025-10-15补Oct14；直接完整消费Epicurus R4首必要exact-v1 §2.2/3/Eq9–19/Alg1/§4/T1–3/§7，2+2+2=6。只符号条件下单MC图累积与on-policy ELBO局部等价；保非精确似然、有限mask/VRPO预算差/MC反退及全费。未第二Methods、核代码或复现；PRE/SAVE/完整自读/solePOST只本日canonical真实层。

- `SF-2025-ARXIV-2510-11686`：Popper，Daily2025-10-15补Oct14；完整消费Epicurus R13首次必要§3/Alg1/4.1/§5/AppB1/C，2+2+2=6。仅固定pool选择/batch-reset训练bonus分责；保oracle非selector、弱高T反退、AIME选模/测试复用和全部pool费，不采长期memory/新能力。未第二Methods/实现/复现；PRE/SAVE/自读/solePOST只本日canonical实际层。

- `SF-2025-ARXIV-2510-12633` — Herschel，Daily2025-10-16补Oct15；[exact-v1](https://arxiv.org/html/2510.12633v1) §3–5/§8设置/8.1–8.2/8.4必要，2+2+2=6。仅发布/relay可得/安装三时钟与同版本repack双容量guard；保陈旧/完整group、异栈对照、max延迟反侧及全费，不采无偏/任意容错/净倍率。未核代码/复现；整体PRE/真实SAVE/完整自读/sole actualPOST据本日canonical实际后到层。

- `SF-2025-ARXIV-2510-09285` — Daily2025-10-14补Oct13；writer exact-v1§3–5/AppA–F/Alg1/T1–8必要，Planck R53关键核，2+2+2=6，trajectory重权+视觉sensor硬tokenmask gap深入。保fullKL-v-estimate/动态beta/退化与loss归约未闭、AppC选后方差反例、局部任务反退及全费；不采无偏/因果或普遍variance定理。未核代码/复现，整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-12264` — Herschel，Daily2025-10-16补Oct15；消费Cicero R18/19 exact-v1 §2/3.1/3.2/3.3.3/C3首必要，2+2+2=6，仅belief proxy截断与terminal信用/信息权限分责差额深入。保fixed latent/error-growth假设、集合/judge/oracle不同角色、k9/随机截断反侧、未闭答案/bootstrapping与全费，不采吸收域识别/部署oracle/精确recipe。未第二Methods/代码/复现；整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。
- `SF-2026-ARXIV-2606-19236` — exact-v1 §2–6/C/B.5/B.8必要，2+1+2=5深入；仅sign×sampled-surprisal重权与batchentropy gate分责，保独立logit非参数定理/强权重与target反侧/非等外部baseline和全费，不采nearcritical O1/T/全局稳定或深推理因果，未核code/复现。 sole必要/完整PRE及实际SAVE/fullselfread/独立POST均已通过（本日SUP_REVIEW R42–R64实际层）；仅同步既成状态，不另授DAY。
- `SF-2026-ARXIV-2606-18910` — exact-v1 §3–5/A/B/E/F.1–3必要，2+2+2=6深入；仅GT成功链→恢复状态→fresh单turnRL，保选人口/one-shot及SC反退/occupancy条件、confidence口径未齐与全费；8H200三轮30h2m含8h58m生成/21h4mRL，对照48h非免费，未采异步已实现/普遍TTS定理，未核代码复现。 sole必要/完整PRE及实际SAVE/fullselfread/独立POST均已通过（本日SUP_REVIEW R42–R64实际层）；仅同步既成状态，不另授DAY。
- `SF-2026-ARXIV-2606-18954` — exact-v1 §4–5/A3/A5/F1/G/H必要，2+2+2=6深入；仅class共享估值与incoming/outgoing信用分责，保cosine非value、iid/disjoint额外假设、FP门不自动修复/κ与w反侧和全费，不采普遍无偏/PRM/方差或最优路径理论，未核代码复现。 sole必要/完整PRE及实际SAVE/fullselfread/独立POST均已通过（本日SUP_REVIEW R42–R64实际层）；仅同步既成状态，不另授DAY。

- `SF-2026-ARXIV-2606-17890` — Daily2026-06-18补Jun17；exact17890v1，本作者§61首次必要2–4/限制/B–F/K，root§109已独核3/F key。仅verified-boundary pair editing、original-only direct mask与syntheticlaw/STE分责，GClip E导数不授无偏/信任域。保DRE validation早选-v100steps、clip .90–1.10-v.80–1.28混杂、8B AIME25/30B平均反退、完成样本/caps与TE派生值非全费；不扩GPQA科学应用，hardware/precision/SLO未披，原5不变，未核code/复现，sole§113完整PRE通过，实际保存/自读/POST只按canonical真实层。

- `SF-2025-ARXIV-2510-20022` — Copernicus，Daily2025-10-25补Oct24BJT；exact-v1 §3/4、Limitations/B2，2+2+3=7。只完整轨迹合边后的经验advantage平滑与局部state身份/真值分责；保h/group/任务反退、表2口径不齐及全费，不采因果credit、通用无偏或零开销。未核图像素/代码/复现；整体PRE/真实SAVE/完整自读/sole actualPOST仅依本日canonical实际后到事实，本注不预签。

- `SF-2026-ARXIV-2606-18216` — Daily2026-06-18补Jun17；exactv1，本作者§80必要3/4.1/4.3–6/Limitations/C/D3/F6–7、sole§134key。仅teacher-in-prompt/plain-only毕业/group及额外人口，原6不变；F6 benchmarkbootstrap非training repeats，F7三dump非穷尽shortcut/压缩标签证明，C6 ε项不照录精确倍率。64H10080GB/8node及wall反侧/估算FLOPs非profiling/全费保留；未核code/全workedimages/复现，待sole一次PRE/actualPOST。

- `SF-2025-ARXIV-2510-21583`：Daily2025-10-28补Oct27；exact-v1 Chunk-GRPO而非current改名，2+2+2=6，R20通过。仅chunk ratio/clipping与terminal credit分责，保weighted sampling反侧/全费；未核实现/复现，完整PRE/SAVE/自读/solePOST据本日实际层。

- `SF-2025-ARXIV-2510-22255`：Daily2025-10-29补窗；精确v1必要支持/直接反侧已读，未核代码或复现。承接已有sequence gold-likelihood/DRER，新增逐步增量及oracle期望≠过程真值；不照录零分母未闭recipe，不授免费reward或通用faithfulness。

- `SF-2025-ARXIV-2510-21609`：Daily2025-10-28补Oct27；消费sole R38 exact-v1§3–5/7必要与R39 actual gap，2+2+2=6，fresh policy/旧aux law与双optimizer接口深入。保TR/EMA FD、2/3/4轮buffer、lastaction反侧/单seed、三sim任务memory非普胜与1260h含sweep全费；不授真实robot/VLA普遍保证。未第二Methods/复现；完整PRE/SAVE/全自读/solePOST只本日实际。

- `SF-2025-ARXIV-2510-23027`：Daily2025-10-29补窗；复用sole精确v1必要与R42实际owner支持；未核实现或复现。以router drift构造detached更新权重，是route replay之外的替代分支，不称无偏。

- `SF-2025-ARXIV-2510-23393`：Daily2025-10-29补窗；复用sole精确v1必要及R44实际owner差额，未核实现/复现。max@k部署选择目标及all-k-subset估计，不重复现有组内gradient variance U-statistic。

- `SF-2025-ARXIV-2511-03710` — Daily2025-11-07补Nov06；exact-v1 §2–4/A.1/B.1–B.3必要，原2+1+2=5，batch-only双层LOO具体gap加深。仅baseline/系数排除当前prompt及独立性；保MSEproxy、population/plugin分责、常数reward0/0、clip/std/旧policy不继承及全部费用。未采用精确oracle最优定理、未核实现/复现；实际PRE/SAVE/全局部自读/sole POST只按本日canonical真实后到层，不预DAY。

- `SF-2026-ARXIV-2611-03005` — Daily2026-11-04（Nov03BJT）；[exact-v1](https://arxiv.org/html/2611.03005v1)，2+2+2=6。首次必要/日期/actualowner及完整稿采用本日独立REVIEW R180具名实际读域，作者不冒称重复附件；仅采任务相对功能/每context平衡残差历史，不扩policyhistory，EMA非offpolicy纠偏/自耦合/同任务反退与全费。未核代码、复现或生产SLO。root已授本段+本人注窄位；作者实际SAVE后完整自读新增与直接两肩，实际POST以后到root记录为准，不预整日完成。

- `SF-2026-ARXIV-2611-02706` — Daily2026-11-04；nov04_admission_calibration首次必要读[TriGRPO exact-v1](https://arxiv.org/html/2611.02706v1)§3完整命题/证明/core、§4关键设置/对照/组件与难度反侧、限制、AppA与B1必要人口/配置、C2–4信用/历史/费用，2+2+2=6。仅同态成功action→guided sibling/suffix信用与自主历史人口分责；保Eq8全树归一仍受branch结果、固定policy/充分状态/reset/horizon条件、奖励尺度口径与匹配predicate未闭、peak选择及任务/跨家族反退和全部费用，不授真实因果、无偏或普遍净速。未遍全表/模板、实现或复现。root R216实际owner/完整PRE并授ROSE后/GraphPO前单段及本人注；本人已实际SAVE并完整新增/两肩/本人注自读，实际POST待root，不预I或DAY。

- `SF-2026-ARXIV-2611-01643` — Daily2026-11-04（Nov03BJT）；[exact-v1](https://arxiv.org/html/2611.01643v1)。消费root R246首次必要§3/Alg、§4直接控制/反侧及A1掩码/provenance/A2配置选点/A3不确定性/A4必要域，2+1+2=5。仅local质量/上游机会/原advantage位置重权分责，保零组、sumweight非梯度、答案overlap非充分证据、配对CI跨零与全费；不采逐action因果或少seed全域收益。作者实际读指定owner完整前后论证，root完整稿PRE后按窄授权SAVE并完整新增/双肩/本人注自读；实际POST待root，不预I/DAY。未核代码或复现。

- `SF-2026-ARXIV-2611-02008` — Daily2026-11-04（Nov03BJT）；[NAS-PO exact-v1](https://arxiv.org/html/2611.02008v1)，原件`papers/2026/11/_sources/daily-20261104/slice18-2611.02008-v1.raw`。`nov04_source_slice`首次必要读§3核心/§4设置及主要控制/VRS、A2校准/B2–5对齐/阈值/费用、C1/C3–4训练评价与baseline、E必要干预协议及G限制，2+2+2=6；只detached signedPG缩放与未shaped成功gate直接attention JSD双消费。保最后层postRoPE/同scorequery与模态mask、rank加权quantile非全局pooled、失败非negative attention target、正adv非每token正确、VRS原先答对/双方正确交集筛后人口、单训练seed与Accuracy@8非pass@8，以及全部QK捕获/重建驻留/JSD/通信/独立遮盖费。未全数学附件/案例/代码或训练复现，不授真实视觉因果credit或实测净加速。root实际owner/完整稿PRE并授OVC marker后/VPPO前单段及本人注；本人实际SAVE并完整新增/直接两肩/本人注自读，实际POST待root，不预I/DAY。

- `SF-2026-ARXIV-2606-26790` — Daily2026-06-27补Jun26；[OPID exact-v1](https://arxiv.org/html/2606.26790v1)首次必要§3–4/T1–3/A.2–A.4/B/C.3/E见SOURCE_PAIR，2+2+3=7。仅hierarchical critical-first teacher条件/同token detachedlogratio/普通history部署，保外部analyzer与future特权、relativeKL局部非全局、tie convention未核、任务反退及全费；未核代码/复现。实际独核/PRE/POST据本日后到层，不预签。

- `SF-2026-ARXIV-2606-26917` — Daily2026-06-27补Jun26；[exact-v1](https://arxiv.org/html/2606.26917v1)§3–5/T1–4/B.3/C.3/C.5/C.6必要，2+2+2=6。仅latent-direction curation/currentbatch共识/同prompt复制分责；保共识非真值/gradient、nominalK非独立信息、replacement支持guard、前100steps3seed与SD反侧、projector训练及全费，不采无偏或普适降方差/零开销，未核artifact/复现。

- `SF-2025-ARXIV-2511-04439` — Turing，Daily2025-11-08补Nov07；[The Peril of Preference exact-v1](https://arxiv.org/html/2511.04439v1)§2–6/全部公式与T1必要，2+1+2=5；same sole R163当前v3受影响AB/§4.1–4窄核分层复用，不倒填新任务/表。只采max(c,groupmean)下局部advantage符号资格及优化偏好，保真实threshold/有序尺度、负A非实际概率单调、静态baseline理想消项与有限组/clip分责、BCE/reward打印未闭及全费。未核图像素、veRL实现/数据/训练复现，不授完整recipe/一般正确性或探索保证；PRE/真实SAVE/fullselfread/same sole实际POST只以后到canonical真实层为准。

- `SF-2026-ARXIV-2611-04376` — Daily2026-11-05窗Nov04，2+2+2=6；本人首次必要exactv1 §1–5/完整T1–2，nov05_source_slice S26独立原源/actualowner/完整PRE通过。只dense单端RC不直接迁MoE、两端同层恢复与上游影响BF16router的分责，保expert-only单边部分改善、PCC/route非同分布、额外backward联变无唯一中介、simquant非原生FP4与完整设置/效率ND，全部费保。未核currentv2全diff/代码或复现；solePRE窄SAVE，完整局部/本人注自读与actualPOST以后到真实记录为准。

- `SF-2026-ARXIV-2611-05358` — Daily2026-11-05窗Nov04，2+1+2=5；本人首次必要exactv1 §3–7/A/C、F1–3/J4–6/K3–5/L/M1–2/O受影响域，nov05_source_slice S29独立必要/actualowner/完整PRE。仅旧organism prefix恢复与suppression/durability/capability三轴；prefix不计自身输出loss非整段无梯度，narrow还改reward非单起点因素。保pool/judge限制、三倍rollout/samplematch非全cost、conditionalexploit分母、SFT耐久反胜/Type2非必reactivate与全费，无实现复现；按solePRE两收窄窄SAVE，自读/actualPOST以后到真实记录为准。

- `SF-2026-ARXIV-2611-05158` — Daily2026-11-05窗Nov04，2+1+2=5；消费nov05_source_slice S43/S44唯一必要/actualowner/完整PRE，[exact-v1](https://arxiv.org/html/2611.05158v1)。作者亲读现有完整双肩接受，只采已授最小段；sharedjudge非独立/typed非true-negative、独立四阶段audit、正例噪声/三seed与宽任务退步、88vs72.9/48GPUh非同全费/ND保留。未核实现或复现；窄SAVE/fullselfread后actualPOST按后到真实记录，不预I或DAY。

- `SF-2026-ARXIV-2611-05313` — Daily2026-11-05窗Nov04，2+1+2=5；消费nov05_source_slice S46/S47唯一必要/actualowner/完整PRE，[exact-v1](https://arxiv.org/html/2611.05313v1)。作者亲读现有完整双肩接受，只采已授最小段；4:1:1:1:1/strict-relaxed与family混杂、Top32非fullKL、teacherresponse双context、方向反侧/theory固定mixture非实际variance、score/QA反侧/ND全费保留。未核实现或复现；窄SAVE/fullselfread后actualPOST按后到真实记录，不预I或DAY。

- `SF-2026-ARXIV-2611-05266` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.05266v1)，2+1+2=5；sole S71必要/S72完整PRE；仅失败criterion-turn局部KL与对应RL保留通道，保精确v1/currentv2不倒填、stylecoding/末32stepSD非seedCI、entropy与thinking边界、不授最优收敛与全费。作者已亲读实际完整双肩接受，窄SAVE后完整自读；sole actualPOST以本日后到真实记录为准，未核代码/运行或复现，不预I/DAY。

- `SF-2026-ARXIV-2611-05151` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.05151v1#S3.SS3)，2+2+2=6；sole S99原证rewardhack/credit深入/S100实际gap完整PRE；仅成功GUI运行source/UTF8/token footprint与signedpageadvantage重权。保functionspan非执行语句/因果、整tokencovered与跨depth取max、trace外仍训/归一非梯度保持、最高单帧anchor非全状态、assessor反退/step非净墙钟/单seed与全费，不存恶意网页recipe；作者实际完整双肩接受窄SAVE/fullselfread，sole实际POST只据本日后到，不预I/DAY；未核实现/复现。

- `SF-2026-ARXIV-2611-04061` — Daily2026-11-05窗Nov04；2+1+3=6；root R90 exactv1 §4–6/A1/A2必要与解释反证实际gap深入，完整两段PRE。保selectedsolvable/finitezero非zerosupport、lazy近似可失效/toy不直接外推LLM、难题局部增益与旧解遗失及全费。作者亲读当前完整双肩/相邻交接接受后窄SAVE/fullselfread；未核代码/实现或复现，原sole非writer actualPOST按后到真实记录，不预I/DAY。

- `SF-2025-ARXIV-2511-06411` — Daily2025-11-12补Nov11；SofT-GRPO exact-v1 §2–5/C1–2/D必要由same sole R104首次实际备、writer消费，2+2+2=6，仅保存加噪logits扩展action-v-投影soft embedding密度接口gap深入。保多对一非否认所有扩展policy、Gumbel-max非有限温度路径等价、ratio/clip/零支持及detach未闭、不同采样支持/任务反退与全部费用；不采真实latent树、原离散无偏/通用稳定或净速。未核全部prompt/图像素/实现或复现；全文PRE/真实SAVE/fullselfread/同sole实际POST只后到层，不预签。

- `SF-2025-ARXIV-2511-09127` — Daily2025-11-14补Nov13；exact-v1§3–5/A指令-MAR-动作空间-OOD，2+2+2=6，R44首次必要消费，仅gold派生guideline→撤指导/grounding再训接口深入。保Qwen72B指导/235B-A22B memoryjudge非无监督、std0未闭不补recipe、QwenVL3B/LoRAr64/8A10080/两轮各2ep及全部制备、benchmark额外4ep best非全zero-shot、AITW70.2step-v-Alipay415 CLICKonly、分域/grounding反退和全费；precision/group/长度未披，未核代码/像素/复现，不采因果记忆或任意App安全。完整PRE/窄位/SAVE/fullselfread/sole实际POST仅后到层。

- `SF-2025-ARXIV-2511-10453` — Daily2025-11-15补Nov14；sole R85首次exact-v1机制/主表/ablation/配置/人审必要由writer消费，2+1+2=5，仅gold支持切换集合反馈consumer差额深入。原件HTML/PDF已含recall/precision双目标，先前晚版独有暗示已窄纠；保gold非真实意图/解释不进reward、Hungarian执行或F1非语义、Abg上采3:1人口冲突/实际采样待核、precision与answers-only反侧及全费。未核图像素/代码/实机或复现，不采意图完备/解释faithfulness、普遍代澄清或净SLO；实际PRE/SAVE/fullselfread/same sole实际POST仅本日后到事实，不预签。

- `SF-2025-ARXIV-2511-13091` — Popper，Daily2025-11-19补Nov18；exact-v1 §5–7必要/原表2–3，原2+1+2=5，仅任务历史成功率采样/保底与成功轨迹共用优势分责gap深入。保参考动作非环境重验、训练任务入eval、GiGRPO变体/短历史、步时未胜全部对照与全费，不采逐步因果/严格持出/端到端8.5x；未核代码/复现。完整PRE/真实SAVE/fullselfread/same solePOST只据本日后到事实，不预签。

- `SF-2025-ARXIV-2511-12133` — Popper，Daily2025-11-19补Nov18BJT；AI-Salesman exact-v1必要§3/4/2.2/A5.2/A9与PDF第5页T1/T2补缺，事前2+1+2=5/R85，R86标准有效层复用。仅conditional-only→self-prior+reference likelihood joint、固定policy MAP排序-v-theta训练目标资格gap深入；保raw logprob长度/移动reward与detach未披、T2 DOGA confound/role-idle反侧、30专业者roleplay非真实客户、GPU/LR/预算和全费。不采内在verifier/faithful因果、普遍SFT瓶颈或商业/安全保证，未核图像素/代码/真实业务或复现；完整PRE/SAVE/fullselfread/sole实际POST据本日真实后到层，不预签。

- `SF-2025-ARXIV-2511-13288` — Popper，Daily2025-11-19补Nov18BJT；M-GRPO exact-v1 S3–6、具名v2 S4.1/4.2对应域同，事前2+2+2=6/R222，R226标准/唯一TRAIN-GRPO层级测度gap/公告。仅父rollout不同子调用数→逐父dup/drop→每call-v-每父权重/优势消费者差额深入；衔接已有2504.21233人口原则、不重复它。保非空/零方差/失败与policypair历史资格为本项目前提，sub likelihood身份未闭、联合训容量/费用共变，不采完整onpolicyrecipe/梯度等价/因果信用或净效率。未工具全prompt/图像素/源码运行；完整PRE/实际SAVE/fullselfread/sole实际POST仅本日后到层，不预签。

- `SF-2026-ARXIV-2606-29758` — Daily2026-07-01补Jun30；exact-v1 §3/4.1–4.2/T1–5/B/I必要，2+2+2=6；仅完整rollout条件下正inclusion/stop-gradient/自回归prefix可见性不变/原loss归一的随机前缀估计差额深入，不授原PG无偏、Adam等轨迹或端到端净速。保小ξ/小batch反侧、概率与全部rollout费用；未核代码/复现。sole reader PRE通过，真实保存后实际POST另据后到记录。

- `SF-2026-ARXIV-2606-29502` — Daily2026-07-01补Jun30；exact-v1 §4/6/B必要，2+2+2=6，仅同task/anchor两prompt实际rollout观察回报决定局部teacher方向差额深入；保有限return非因果/Top-K条件匹配非fullpolicy保证、search反侧/训练费不含验证及全部双路/记忆费用，未核代码/复现。sole PRE通过，真实保存后实际POST据后到记录。

- `SF-2026-ARXIV-2606-28166` — Daily2026-06-30补Jun29；exact-v1 §3–5/A1–3/B2–3，2+2+2=6，same sole R60必要/作者消费，仅word/token producer law与senior-emitted credit mask差额深入。exact-v1 PDF p1/9–10/19–21实际绑KL-Reg与AppC，撤旧AB遗漏即v2新增误判；不采AppC任何β不可替代理论。保2A10080G/9.4h>7.8h、solo55.2<56、OODE负面/主表p口径与probmass分母，precision/训练seedCI/选择全费未披。未核代码；PRE/actualPOST依本日REVIEW。

- `SF-2025-ARXIV-2511-12003` — Popper，Daily2025-11-19补Nov18BJT；exact-v1 S3–5/A1/A2/A7与T1–7/Alg1，事前2+2+2=6、Mill R297路由/R298标准及奖励反侧。仅原图crop-text外部反馈接口与答案代理gate差额深入；保相加indicator可半奖、epsilon=.4非exact-only、SA同源反升/答案反退、singlehop/候选页与全部teacher/人工/裁图训练费用，不授causal归因/多跳/净速。当前v2/AAAI身份不自动重要修订，未全prompt/案例/源码或运行。完整PRE/真实SAVE/fullselfread/sole实际POST以后到实际层为准，不预签。

- `SF-2026-ARXIV-2607-00485` — Daily2026-07-03补Jul02；exact-v1 Method/Experiments/analysis/A/C必要，2+1+2=5，sole R20 Source。仅通过正确/格式人口反馈更新language-ratio课程差额深入，保30%step翻译/强译依赖、最长行混杂、KL reset联动与全费；未核code/复现，不授faithful保证。same sole完整PRE/指定窄修已通过、root已授本窄位，作者真实保存并读回；same sole实际POST R28已通过、指定窄位已释放，不预日级。

- `SF-2026-ARXIV-2607-00482` — Daily2026-07-03补Jul02；exact-v1 §2–5必要，2+1+2=5，sole R20 Source。仅gold下answer-commitment segment信用接口差额深入；保Definition3.1-v-text drift印式冲突/不补recipe、11.8%更长/contradiction和MATH500反侧及全费。未核代码/复现，不授在线免费停止。same sole完整PRE已通过、root已授本窄位，作者真实保存并读回；same sole实际POST R29已通过、指定窄位已释放，不预日级。

- `SF-2025-ARXIV-2511-12159` — Popper，Daily2025-11-19补Nov18；exact-v1 S3–5/7/Eq4–10/T2–5、C1/A2必要，事前2+2+2=6/R346，Mill R351完整受限中心/标准。只后见Q/fulltrajectory/gold的冻结critic非负turn信号与global组adv联合差额深入，保allBad0/allGood仍正、turn-token/mask未闭与权限/全部费用；T2个别反退/T3大critic劣/去gold个别升、单稳定曲线/20trajectory非通用证明，step3B约+16.23%/7B约−3.31%不授零总费。未全模板/案例/代码或复现，不授真实因果A/无偏judge或生产稳定；完整PRE/真实SAVE/fullselfread/同sole实际POST以后到事实，不预签。

- `SF-2025-ARXIV-2511-12908` — Popper，Daily2025-11-19补Nov18；exact-v1 S3.1/2/SFT-GRPO与奖励原式、S4/T2/T3/限制，恢复后当前2+1+2=5/R386、联合日R388、Mill R391完整标准；旧§73浮动表/当时未评分史保，root/R382已撤自动附带需停项的过严等待，不补造旧事前分。只格式整体门/准确阈值与至少一次tool的行为奖、低准确curiosity消费差额深入，保非反事实工具增益、无同监督门控消融、T3少帧仍质量退与全费。未全视频题库/教师模板/图像素、代码或运行，不授有效观察因果/无损迁移/净SLO或运动安全；完整PRE/真实SAVE/fullselfread/同sole实际POST以后到事实，不预签。
- `SF-2026-ARXIV-2607-02390` — Daily2026-07-04补Jul03；2+2+2=6，消费root R52首次必要，仅局部实现复用→相关完整组合的训练group producer与生成/CPU验证预算分离差额深入。保k^n非独立、LOO/lme-vclip异步/format与sizecollapse/模型反侧和全部费用；未遍proof/执行器代码或复现，不授无interference/全wall净速。root完整PRE/真实S2链接及指定窄位已授；作者真实SAVE/selfread，actualPOST仅按本日canonical后到事实，不预签。

- `SF-2025-ARXIV-2511-13026` — Popper，Daily2025-11-19补Nov18BJT；REVISOR exact-v1 S3.1/3.2/S4.1–3/T1–4/S5.1–2/S7与官方DADR/Fig4–5实际像素，最小定义止后事前2+2+2=6，Mill R530路由/联合日、R534–535完整受限标准。仅policy片段提议→原video密回读→去Tinit限制视图answer-check→联合监督的唯一TRAIN-GRPO gap深入；保Q-only/超集同奖、非causal/最短/独立梯度、T3刻度/T4反退、Fig5固定base人口与全部标注/帧/额外前向训练费。未核源码、实际视频/模型运行或全部附件，当前版本号不冒同窗重要修订；完整PRE/真实SAVE/fullselfread/sole实际POST只本日canonical后到实际层，不预签。

- `SF-2026-ARXIV-2607-04963`，[exact-v1](https://arxiv.org/html/2607.04963v1#S4)§3–6及Limitations，2+2+2=6；仅state-relative entropy选择与full-vmasked RTA/PTI，保singleton/双尾、代理非faithfulness、分项反退与额外forward费。root必要/owner及完整PRE实际通过并授局部位；作者实际SAVE/fullselfread，root实际POST待核，未复现。

- `SF-2026-ARXIV-2607-05089`，[exact-v1](https://arxiv.org/html/2607.05089v1#S4)§4–6.4及定点S13，2+2+2=6；只interval maxIoU/flattened-step与think-answer分配，保teacher关联非因果、变长credit/控制混杂、hourlong限制和全费。未核视频像素/源码/复现；root实际核完整PRE/两肩后授局部位，作者实际SAVE/fullselfread，root actualPOST待核。

- `SF-2026-ARXIV-2607-05150`，[exact-v1](https://arxiv.org/html/2607.05150v1#S3)§3/4.1/4.2/4.5/6/7及必要A，2+2+2=6；只partial-reference残余衰减/recall cap，保单run、verifier共同错、claim-ratio长度guard/观察预算与全费。未核全downstream/代码/复现；root完整PRE/两肩实际核通过并授窄位；作者实际SAVE/fullselfread，root actualPOST待核。
- `SF-2026-ARXIV-2607-05339`，[exact-v1](https://arxiv.org/html/2607.05339v1#S2)§2/3/5及B必要，2+2+2=6；只hardpromptgate/verifiedtopr→短FKL→GRPO，保softmax支持、verifier/verbosity、PickPlace反退/更长GRPO与全费；不采用ScienceWorld领域路线/optional pipeline已实现，未复现。root已实际核完整PRE/直接肩并授局部位；作者实际SAVE/fullselfread，root actualPOST待核。

- `SF-2026-ARXIV-2607-07674` — Daily2026-07-10补Jul09；exact-v1 §3–5/compute accounting必要R46有效复用，2+1+2=5，仅全局baseprefix/固定offset/撤辅助三状态差额。保0.5非最优、非逐题在线、near-monotonic/离散反馈、reference与remainder资格，已计prefill但排calibration/probe及全费，不授sampling/capacity普遍解除或稳定性。未核代码/训练复现；R50完整PRE及窄位后真实SAVE/selfread，独立actualPOST仅以后到本日REVIEW真实层生效。
- `SF-2025-ARXIV-2511-17938` — Daily2025-11-26补Nov25；writer按事前P/2+2+2=6读exact-v1§3–6/Eq1–12/T1–4必要，仅TTRL投票/位置mask与stopgrad相对quantile band gap深入。保top20%至少一/同c惩罚0反例、共享参数/vision不冻结、N8固定seed/同testsplit与GPQA→MATH负迁移、EB-only缺对照/完整超参费用未闭；不采用绝对防collapse/真实分叉/未选token保持或AIforScience应用，未核图点/实现/复现。PRE/SAVE/POST依实际后到。
- `SF-2025-ARXIV-2511-19942` — Daily2025-11-27补Nov26，exact-v1§3–4/B1/B4–6/B10/B3/C–E与F6/F7像素、v2受影响定义/重参必要，2+2+3=7深入。只正误分路旧surprisal后置advantage差额；保sigma方向/两点重参反例、固定base-vold/β0、低k/positiveonly反退与全费，不采全proof/全局Pareto/解法多样性或实测4x。未核code/训练复现；完整PRE/实际POST依本日后到。
- `SF-2025-ARXIV-2511-18902` — Daily2025-11-26补Nov25；消费R161 exact-v1§3–5/Eq1–6/Alg1/T1–2/B/T4必要，2+2+2=6，仅逐题Beta抽样topB/双衰减时钟consumer gap深入。保p(1-p)²非mixed概率、全库初始化/扫描费、std0未补/validation与Average4权限、GRPO/DAPO及各slice反退；不采最优informationgain/原目标无偏/完整稳定recipe或AIforScience应用，未核C全表/图点/代码/复现。PRE/SAVE/POST依实际后到。
- `SF-2025-ARXIV-2511-19399` — Daily2025-11-26补Nov25；消费R171 exact-v1§2–4/Alg1/Eq1、§5.1–5.2/T2–4/§6T5–6/§8/A3–4/D/F2–5必要，2+2+2=6，仅persistent/active rubric与组std筛选/answerjudge消费gap深入。保mockthinking非native、零std非无价值/同组自适应、citation阶段变更/检索漂移/heldout反侧和9700GPUh等全费；不采AIforScience/医学应用、知识真值/本地隐私或净吞吐，未核专病附录/全prompt/像素/代码/复现。PRE/SAVE/POST依实际后到。
- `SF-2025-ARXIV-2511-19900` — Daily2025-11-27补Nov26，exact-v1§3–4/B/D必要，2+2+2=6，仅同policy verifier回tool→stepreward/repair代价→outerupdate gap深入。保tool非truth/conf非校准/πE与hard-soft/trajectoryratio未闭、外部2epochwarmup与teacher/benchmarksplit缺层、表人口冲突/局部反退及8H200BF16/全费；不采zeroexternal全生命周期/无限自进化或独立泛化，未核prompt图片/code/复现；完整PRE/实际POST依本日后到。

- 2026-07-11 omission supplement / 2607.07976v1：R23必要域复用；§4.1–4.3与5.6补核，写入内部tail proxy与正负credit消费者分工，不授token真值、探索保证或v2四模型结论。

- `SF-2025-ARXIV-2512-03442` — Daily2025-12-05补Dec04；exact-v1 §3–4/Eq10/必要设置及反侧，2+2+3=7，same sole R19首次必要域/writer消费。仅rawspan verifier、角色可见域与zerooverride课程差额；保32段×8mask×8预测/2000Wikipedia/GRPO/Qwen与H800预算、下游外部RLVR和分项反退，不采无先验/严格minmax或从零预训保证。未核实现/复现；PRE/SAVE/POST以后到本日实际记录。

- `SF-2025-ARXIV-2512-03759` — Daily2025-12-05补Dec04；exact-v1 §3–4/sequence ELBO/长度root/平方约束与必要长短输出对照，2+2+3=7，same sole R20首次必要域/writer消费。仅整sequence action与代理资格差额，保Dream短规划base98.1/ESPO98.0、sharedmask MC与全部求值费；不采真probabilityratio/精确KL/无偏PG或通用最优，未核实现复现。PRE/SAVE/POST以后到实际canonical。

- SF-2025-ARXIV-2511-22645 — Daily2025-12-02补Dec1；2+1+2=5，R88 exact-v1必要标准，仅soft答案调制过程proxy-v-answer-only referenceKL/整responsePG支持域gap深入。保r_a sigmoid非二值正确门、SC/VQA/长度proxy非faithful、共享参数/prefix耦合、teacher筛题与真实消融反退/全部费用，不采领域科学知识或reasoning无约束；未核图像素代码复现。PRE/SAVE/POST据实际。

- `SF-2025-ARXIV-2512-00908` — Daily2025-12-03补Dec02；exact-v1 §2–4/7及A1必要，2+1+2=5/sole R123；仅entropysegment与对错组频率-v信用shaping gap深入。保μ3/5/7选择、substring次序未齐、三Qwen/MATH7500/8A100/G8/KL0、局部反退及60s非全费；未核实现复现，实际POST以后到记录。

- SF-2025-ARXIV-2511-22172 — Daily2025-12-02补Dec1；2+1+2=5，R30必要标准，R166/§126仅salience加权recall-v-unweightedprecision/三reference max监督资格gap深入。保重复真box不全罚、V*训练挑错重叠不作独立泛化、teacher标注与全部费，不授逐步因果/完整recipe；未核图像素代码复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-22258 — Daily2025-12-02补Dec1；2+2+2=6，R42必要标准，R166/§126仅queryrubricjudge→修订候选→执行一致性consumer gap深入。保N>5长度非进展、训练gold/线上权限、Eq3未闭/指标反退与全部费，不采全噪声修复/在线反复改库；未核全prompt代码复现。PRE/SAVE/POST据实际。

- `SF-2025-ARXIV-2512-03244` — Daily2025-12-05补Dec04；exact-v1 §2–4/A1/A4/A5，2+2+2=6，same sole R22首次必要域。仅step监督→最终verdict→广播信用三层差额深入；保M8/16、全一致轨迹缺层、三类hacking/在线多数错误、warmstart和不同指标/对照预算及全费。不采完整无GT recipe/无hacking，未核实现复现；PRE/SAVE/POST以后到本日实际记录。

- SF-2025-ARXIV-2511-22055 — Daily2025-12-02补Dec1；2+1+2=5，R62必要通用标准/R184实际gap，§137仅preTRACEselector-v-postTRACEpolicy与answer>0门影响域深入。保5-v6人口/partialanswer仍bonus/teacher与judge支持、无单拆因果/真实反退和全费，不采医学知识或faithful/安全保证；未核像素代码复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-23478 — Daily2025-12-02补Dec1；2+2+2=6，§129/R181 exactv1必要标准，§140仅一致gate→timestampclaim辅助奖励/三测量资格gap深入。保错误自洽可开门/TAC分母、VAS无video、greedy非max/参考不完备/真实反退与全费；不采精确未闭recipe或causalgrounding，未核像素代码复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-23476 — Daily2025-12-02补Dec1；2+2+2=6，R173 exactv1必要标准，§140仅statechange重标outcome/反馈turncap课程-v-singleturn消费gap深入。保往返可得满有效率/单turn多action/条件不增非必达1、全maphost支持/非worldmodel识别及全费，不采未闭执行recipe/净省。未核像素代码复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-23262 — Daily2025-12-02补Dec1；2+2+2=6，§116/R163 exactv1必要标准，§140仅env→rulememory-v-非执行多数动作→policy的双时钟gap深入。保外部meta/teacher支持、majority非truth/时钟非novelty、onlineadapt非zero-shot/旧游戏未齐与全部费；不采持续单调/净速，未核像素代码复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-22169 — Daily2025-12-02补Dec1；2+1+2=5，§61/R97 exactv1必要标准/R196实际gap，§146仅Gaussian-antithetic四连续候选/正softmax LL与短自回馈后扩H时钟影响域深入。非标准零均值advantage/全PPO，保成本未实现/各类别horizon反退/单seed及全部费；不采用天气或领域科学事实，未核像素代码复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-23092 — Daily2025-12-02补Dec1；2+2+2=6，R145标准/真实安全条件与完整证明深入、R217实际gap，§157仅输出grade-v-直接reward控制及严格支配的全state持续条件。保非唯一最优/真实checker不自动满足/Honest同生成-v-Control预算差/间接hack与全费，不采未披summary量化/普遍安全；未核代码复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-23310 — Daily2025-12-02补Dec1；2+1+3=6，R175必要标准/真实NG反例深入/R220实际gap，§161仅score² LOO比值-v-实际SNR步长的条件接口。明确共享q协方差/方差1/16反例，不依N/G互换/最优或错误收敛；保stopgrad正分母/零分母未闭、4H200/未单拆反退及全费，未核代码训练复现。PRE/SAVE/POST据实际。
- `SF-2026-ARXIV-2607-11185` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §3/4/B2–3/B6/C1/D标准必要与token-ID/old-logp/视觉段loss恰一次差额深入。保重分词旧context零mask、共享trajectory非独立样本/非原history等价、exec94.5非judge真/OS人核78、初筛/sigma与窗口界张力、64H800/四rollout非训练seed/组合归因及全部造题费用；不采science领域事实/无损memory或SLO，未核代码/复现。实际PRE/SAVE/selfread/sole POST以后到本日canonical计。
- `SF-2026-ARXIV-2607-11172` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §2/3/6/B/E标准必要与first-URL-exposure-v-readcredit/bounded sign modulation差额深入。保训练参考/judge/URL权限、cap预算非实际grad界/全部token支持、乘法符号非目标不变、不采additive替代错误对比、重复mass/单骨干/局部人核与posthoc全费；不授全球首源/因果信用或免费训练。未核实现/复现；实际PRE/SAVE/selfread/sole POST以后到本日canonical计。
- `SF-2025-ARXIV-2512-07710` — Daily2025-12-10补Dec09；exact-v1 PDF pp5–8 §2.4/Eq1–3、pp12–16 §3/Table1/Fig5/§4，2+3+2=7。仅entropy-group ratio/stop-gradient/clip三身份差额；router replay/组资格由既有正文实际承载不重复。保联合pipeline非单组件因果、累加系统口径/反退/全部费用，PDF头Nov28非publicdate；公告日联合原件同落Dec09，未核实现/训练复现。实际PRE/SAVE/selfread/solePOST仅本日后到记录，不预签。
- `SF-2025-ARXIV-2512-06547` — Daily2025-12-10补Dec09；exact-v1 §1–5/Eq1–5/Listing1/Fig1–5，2+2+2=6，标准必要后只近端求值接口gap及v1数值冲突域加深。保18/22/27百分比口径差、reward.937/.954、非归一policy/非严格trustregion及未核caller detach；v4 1.8倍不回投。未核实现/复现，完整PRE/SAVE/selfread/sole实际POST以后到本日记录为准。

- `SF-2025-ARXIV-2512-06653` — Daily2025-12-10补Dec09；writer§21/R48 exact-v1 §4–6/Eq9–21/T1–2标准必要，2+2+2=6；仅本题历史n成本门/经验训练消费者差额深入，不重复archive最少值一般规则。保Qwen2.5-3/7B/7k+4×1ktest/G12/b192/10ep/E5/KILT2018、F1.8门/格式-1与全部生成检索费，反退/ND保；未核全经验prompt/代码复现，PRE/SAVE/fullselfread/solePOST以后到事实。
- 2026-11-14：2607.11146v1原7，仅§2–5主HT/gradient/DP与§6/8/F采用域；保独立multi-start有效、PL-WOR目标/真实law、threshold detach+sampler-score、理想积分-v有限Q、二阶矩/重尾及全部采样backprop费。不核全附录proof/运行anc，不授无限support或uniformε复杂度。Owner TRAIN-GRPO，23393完整iidmaxK段/marker后与03146 KAPPO完整段前。
- `SF-2026-ARXIV-2607-13501` — Daily2026-07-17补Jul16；[target-v1](https://arxiv.org/html/2607.13501v1)§3/Eqs3–16、§4局部对照、A.1–A.4与C.1必要split；2+2+2=6，仅确认缺口后的整turn删除/保已实现下游及raw-relative同号aux门采用域深入。保DELETE/模板/当前policy依赖、非真实反事实、obs mask、outcome仍全policy、门不认证credit或总gradient方向和全部forward费；Bamboogle原作者125题与本篇500+500互斥split缺口未闭，不采用该样本/七集宏均值或普遍OOD因果，不审全D/code或称复现。

- `SF-2026-ARXIV-2607-14962` — Daily2026-07-18补Jul17BJT，精确v1 §4–7/Eq6–12/Table1/AppM；原2+1+2=5，因axis-max-before-collapse差额仅深化采用域。保独立组baseline资格、EI+L2O与实际std/clip界、固定可测轴/soft代表信号，不混hard标签与support、SD3.5-M三run自动评价和全部训练费；不授普遍公平/人类身份/创造缺失mode/通用无偏。作者未运行artifact。完整PRE、root窄位及actualPOST状态只在实际发生后记录。

- `SF-2026-ARXIV-2607-13931` — Daily2026-07-17补Jul16；[target-v1](https://arxiv.org/html/2607.13931v1)§3/§4主设置与表1/3/4、A1必要，2+2+2=6，仅确认owner差额后的同operator每pair clean-qualified answerrewarddrop分责与same-clean-response stopgrad消费者深入。保M4/侧有限采样、低drop非保义/两侧同错、old-rollout sampledtoken非exactKL、warmup/阈值/部分反退与全部audit/双view费；不扩医学D/全proof或称实现复现。

- `SF-2026-ARXIV-2607-15200` — Daily2026-07-18补Jul17BJT；exact-v1 §3/4/A1及F/G必要，原2+2+2=6，仅共享θ随机position-action漏项采用域深入。G只采存在非零方向，不照录正ε对正θ2的方向措辞；F需once-unmask/segment稳定，不作PG无偏证。保sampled-v-maxlogit/ordered-vset/remask记法矛盾、StepMerge/K12-N32/独立clip与全费；未核代码/复现或授完整recipe。PRE/SAVE/actualPOST按本日后到真实事实。

- `SF-2025-ARXIV-2512-06581` — Daily2025-12-10补Dec09；原2+2+2=6，soleR167 exact-v1 §3.1–3.4/式1–3/T1–3/§4.1–4.3与C必要训练段标准有效复用。仅固定SFT dataset-task quantile→logistic→组相对consumer gap深入；保仿射抵消条件/非线性改变、IQR/std零与judge同源、Standard51,505非全532k、NAP/RC与未优化task反退、8H100/BF16/recipe冲突及全费。不采临床利益/消bias公平/唯一配方，未核全A/B/D/E/病例/实现复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-06337` — Daily2025-12-10补Dec09；原2+2+2=6，soleR126 exact-v1 §4–7/式5–13/T1/Fig2–3caption标准充分复用。仅demo质量margin的整response选择/外部anchor人口gap深入；保共享token非同gradient、抵消零非遗忘、目标-v实际normalization/KL差异、Qwen2.5Math7B/G8/500step/8192与Minerva/AMC/ARC反退和全费。不采唯一rootcause/无偏或根除冲突，未核全引用/代码复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-11986` — Daily2025-12-17补Dec16，事前2+1+2=5；exact-v1§3–5/式1–4/T1–4标准、soleR24通过，仅context瓶颈/冻结异构decoder与tokenreward载荷gap深入。保Qwen2.5-3B/Llama3.2-3B、5000/500WildJailbreak/GRPON8B4、GPT4o2024-11-20 judge、copy/clip未闭、consumer与去SIM反侧、A6000原字段和全费；不采mask隔离参数/真实intent/普适安全，未核全promptbag/实现复现。完整PRE/真实SAVE/自读/sole actualPOST以后到事实为准。

- `SF-2025-ARXIV-2512-07611` — Daily2025-12-10补Dec09，2+2+2=6，writer§185/sole R303 exact-v1§2.3–2.4/式12/T1/§3.1–3.7/式13/Fig3–8文字/§4/T2–3标准层充分复用，仅实际sampler/预算-v专项RL迁移差额深入。保DS两描述/示意支集未齐不补recipe、T3无DS行/BBH并列、输出预算反退、非严格等费/短答不独证hack与全费；未核像素/源码/复现/A–C全背景，不采NoDS普适最优/生产净速，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-06835` — Daily2025-12-10补Dec09，2+2+2=6，sole R119 exact-v1§3.1–3.3/式1–6/§4.1–4.4/T1–2/caption及7.1/T3–4/7.4/T5设置标准充分复用，仅questionmask分析producer-v原题frozenSolver奖励/两stage应用consumer差额深入。保初始化非误指objective、外教师/pool/format先训与筛选权限、mean@4非pass@4/跨轮不拼best、首轮反退/ChartQA图族污染未独排与全费；Science数据真实可见不抹史但不采领域效能/扩源，未核全prompt/图像素/代码复现，不授无标签自证，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-12487` — Daily2025-12-17补Dec16，2+1+2=5；R142 exact-v1§3/4/T1–4/A3/B5标准，仅textSFT→description-gated answerreward与条件audit gap深入。保Qwen2.5VL7B/8A10080/16rollouts/BF16eval8gen、3-v5ep/100step-v1ep未齐、gamma0hard/1无description、sameGPT4o/gold/correctanswer人口与hardgate反退/全费，不采视觉因果faithful或单调净省；未核源码/复现，PRE/SAVE/selfread/POST依实际。

- `SF-2025-ARXIV-2512-12576` — Daily2025-12-17补Dec16，2+1+2=5；R157 exact-v1§2.2–2.5/E4–15/§3/T1–3/A必要KL/C/E-T4标准，仅answer-conditioned posterior生产→prior部署与sequence mixture/IS身份gap深入。保Qwen2.5/3的7–14B/b192/K8/temp1/max2048、Average@N非Pass/原GPQA及math-only反退、.5sequence coin足mixture/clip非无偏/特殊tag重分词和全费，不补唯一loss或普遍净速；未核实现复现，PRE/SAVE/selfread/POST依实际。

- `SF-2025-ARXIV-2512-07733` — Daily2025-12-10补Dec09，2+2+2=6，writer§221/soleR346 exact-v1标准充分复用，仅SVC视图tool/childrenmean信用population gap深入。保SAT4000仅synthetic、teacher235B/8A100policy另16A100SVC与全费，step.9启发式/式8token-node mapping及varianceguard未齐不授精确可执行或无偏更新；部分Among/VSI切片退，不以每policytoken少当E2E低费。未核全附件/像素/代码复现，不授想象为真实/全geometry/训练等价，ND止；PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-12387` — Daily2025-12-17补Dec16，2+2+2=6；R102 exact-v1§3/E1–14/Alg1/§4–5/T1–2标准，仅额外ODEclean→RM→discountreturn独立评分接口gap深入。保std>0相对+绝对项/std→0残差不消失/std0未闭、omega/端点与A/B/D缺层、SD3.5M/GenEval-OCR-PickScore异量尺/美学反退/650step非全费，不补唯一recipe或无偏/稳定/净速；未核图像素/代码复现，PRE/SAVE/selfread/POST依实际。

- `SF-2025-ARXIV-2512-14273` — Daily2025-12-18补Dec17；2+2+2=6，same sole R37标准/R82具体gap，writer§4.2–4.3/式4–5实际读；仅分reward组归一→glue-v-other token消费。保QwenVL7B/8A10080/1fps/20k+7k、GTIoU/正确答案非充分证据、1stage主表/two-stage1.4x/13.29→15.30min训练与全费；不采真实token因果或无标注已实现，未核实现/视频复现。完整PRE/SAVE/selfread/actualPOST依本日事实。

- `SF-2025-ARXIV-2512-16201` — Daily2025-12-20补Dec19；exact-v1 §3–4受影响/R14 PDF核及§5.1–5.4/T1–3/R22实际层复用，2+1+2=5，仅reward producer/阶段与真正图像依赖分责gap深入。保v1内在projector/外部expert/周期与优势口径不合、IU7:1:2/MIMIC声明split/LoRA有限配置与ROUGE-L反退及全费；不采精确模块更新/无外部依赖/视觉因果或临床效果，未核实现/复现。same sole R31完整PRE后writer窄SAVE；完整磁盘selfread/actualPOST据本日后到事实。

- `SF-2025-ARXIV-2512-16300` — Daily2025-12-20补Dec19；exact-v1 §3.1/3.2/4.1–4.4/4.6，2+1+2=5，R30标准充分，仅crop-consumer/顺序及预测类权重的独立结构差额深入。保Qwen2.5VL7B/8H200/full2ep、GRPO80iter/b256×8/max7tool、原图族split与Rlogic/chain完整规则未闭、authentic弱UnivFD及全费；不采完整语义验证/法证truth/无泄漏，未核实现/复现。R38 same sole完整PRE后按原稿窄SAVE；writer磁盘完整自读与sole actualPOST以后到本日记录，不预记日级。

- SF-2025-ARXIV-2512-13106（Experimental）：[exact-v1](https://arxiv.org/html/2512.13106v1) §3.1–3.2/E1–10、4.1–4.2/T1–2、B/C1–3、D7/T7、F Alg1及必要A5/ThmA13。R317标准层复用，仅gold-pass-vpseudo-consensus轨迹与回填reference/更新人口gap深入；保top-p OR Γ、全池warmup rollout、pseudo共错/缓存口径与A5 confidence非p*/固定G项反例、DrGRPO-v印式/阈值warmup冲突、部分ID/OOD退与全费。不采已外部验证/普遍泛化/无塌缩/同常数预算，未核全NTK理论/全部附录/代码或GPU复现。
- SF-2025-ARXIV-2512-12967（Experimental）：[exact-v1](https://arxiv.org/html/2512.12967v1) §2.2/4.1–4.4/E7–11/T2–5/5.1与7，§246/R389标准层复用，仅task尺度分责背景上的batchentropy双界切换negative更新人口gap深入。保同题中心非taskmean、4.3所印entropy-vE11/阈值与中间状态未齐、mask非gradnorm/无偏或真credit、4B-v30B及局部反退/全费；memory消费者另由Ch77独占，不采唯一recipe/普遍稳定，未核全附件/代码或运行。

- `SF-2025-ARXIV-2507-23317` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §3.1必要/3.2/3.3/4.1/4.2/6与soleR20，2+2+2=6，仅thought末端reward/suffixcredit gap深入，保PRM错/负reward符号/50步offpolicy与全费，不采逐步真值/无hack或所有SOTA，未核实现复现。PRE/SAVE/自读/POST依实际。

- `SF-2025-ARXIV-2508-00222` — Daily2025-08-05，RL-PLUS exact-v1 §3/Theorem3.1–3.2定义/主公式/4/5.1–5.6/T1–4；7分，仅外部人口/混合估权/探索与有限passk域深入。保未知teacher的两模型prior、token-v-trajectory层级、noclip/消融归因、AMC反侧与全部teacher/rollout费；未核全proof/代码或复现，不授无偏/一般方差或数学新支撑保证。实际PRE/SAVE/POST见本日REVIEW。
- `SF-2026-ARXIV-2611-17754` — Daily2026-11-17窗Nov16，exactv1§2–7/A1–2/C3/D1/H1–3必要，2+2+2=6；仅uniform block层的同预算分配与surrogate-v梯度验收差额深入。保单seed/gradient .79–.96而非loss .10、MATH数据隔离未披露/Sudoku空cell/非全费匹配，不授精确likelihood/一般offpolicy无偏或净速；未核实现复现。PRE/SAVE/fullselfread/same soleactualPOST仅后到真实层。
- SF-2025-ARXIV-2512-13607（Experimental）：[exact-v1](https://arxiv.org/html/2512.13607v1) §3.1/4.1/4.3–4.7、T4–8、§7.2/T12、B与D.1–D.6必要；R403标准复用，仅异质验证和模式下顺序阶段的checkpoint与回归差额。保E1未给唯一更新配方、部分配置及题数口径冲突、IF/Code/SWE后旧域反侧、SWE参考相似与训练/测试文件权限区别、局部验证时间非完整训练费；未核可执行recipe、代码、图像素或复现。
- SF-2025-ARXIV-2512-13573（Experimental）：[exact-v1](https://arxiv.org/html/2512.13573v1) 数据分析/划分、方法E1–4、实验T3–7及结论，R422必要标准。仅答对且合格式人口的合法调用次数正信用及外部观察mask，保样本非独立题、同奖归一/长度公式未闭、4→5轮分题反向与表文差、所有检索和训练成本；不采每次工具的因果credit、多跳必要性或服务SLO，未核代码、像素或复现。
- `SF-2025-ARXIV-2512-16918` — Daily2025-12-20补Dec19；2+2+2=6，R104 exact-v1 §3/4/表3–5/D。仅teacher同题双8-run平均差调训练人群、与次数目标分账；保零调用项非零、8H100、独立参照限制、V*/VSI反侧、全制备/调用费，不采逐调用必要性或平台授权。
- `SF-2025-ARXIV-2512-16912` — Daily2025-12-20补Dec19；3+1+2=6，R103 exact-v1 §3–5。只目标值期望比与导数资格、熵/实测后段反侧，保约17.15非梯度比、激活<.2%、R1-Distill-8B早升后爆、难AIME以及配置/费用；不用随机奖励声称学习或移除保护。
- `SF-2025-ARXIV-2512-16917` — Daily2025-12-20补Dec19；2+2+2=6，R103 exact-v1 §3–4/T4。仅共同训练的判别器与分开的终局、短片段分工；保片段≤320 token、8H100、3训练×10推理非pass@30、AIME25 fixed40.4<40.7，标注/训练/全生成费，不采用局部真值和可靠内部解释。
- SF-2025-ARXIV-2512-13095（Experimental）：[exact-v1](https://arxiv.org/html/2512.13095v1)，§3.2/§4.1–4.4 E1–8/§5 T1–4与C.3，2+1+2=5；独立R451。组内信用与长度反馈区分，保E7空成功/零优势与E3–5空续写/零熵，外部教师和额外两路开销；不作原训练复现/无偏保证。
- SF-2025-RELEASE-DARE-ACTOR-20251228（实现修复）：[当日作者说明](https://github.com/yjyddq/DARE/commit/03a4c8dc371622a7c81b4051936f40874f434247)、[固定差异](https://github.com/yjyddq/DARE/commit/4521b4788a46afd950b372a8890daea6162ff2c0) 中 `fast_reversed_process` 和 `llada_dp_actor_cj_grpo` 的状态/掩码交接。只核静态数据流，不据此推出无偏梯度、修复全部路径或训练收益。
