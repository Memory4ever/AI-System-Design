# 第25章 World Models：从生成画面到预测环境

**Knowledge Tree:** Part III 多模态、生成与世界模型：从跨模态表示到物理行动
**Stable Knowledge Node ID:** `MULTIMODAL-WORLD-MODELS`
**Legacy Chapter:** N/A
**Status:** 本版定稿

**Roadmap Intent:** 区分 video generation、predictive environment model 与 causal/controllable world model，解释 action-conditioned transition、latent dynamics、imagination 和 persistent state 的演进。

## 本章要回答的问题

[第24章](24-multimodal-generative-paradigms.md)问怎样生成一个可能的后续片段。本章沿用夹爪靠近物体的片段，把目标物设为部分遮挡的杯子。即使续写画面自然，规划器仍需要另一种答案：从同一份当前估计出发，继续推和停住，各自会不会移动杯子？模型如果总是续写训练视频里常见的推杯动作，画面可以很合理，仍不适合比较这两个动作。

规则和参数已知时，显式 simulator 可以改变动作、重复试验并检查不变量，不必先学习画面。难以写全环境和传感规律时，才有用数据学习转移的动机；为反复比较候选，还可只预测与任务相关的 latent，不必渲染每一步。代价是动作覆盖不足时容易把相关性当后果，压缩也可能删掉会改变接触结果的细节。要把预测用于规划，应注明它从哪份观测估计出发、在什么动作和预测时域下有效、误差与不确定性怎样验证；超出验证范围时用较短预测、补观测，或使用在相应范围内已经验证的显式模型。

先看[生成、预测与可控转移的区别](#从三个容易混淆的对象开始)，再用[三种预测通道](#在谈-state-之前先声明预测-channel)确认条件和输出没有反置；沿[潜状态校正](#latent-dynamics)和[想象轨迹](#imagined-rollout)算一次价值，再连读[状态归属](#state-ownership)和[闭环](#control-flow-与数据流)，看哪份状态可以更新、哪份只能供比较。想进一步实现或验证时，回到[动作接口](#action-接口从命令条件到可验证后果)、[候选打分的算例](#planning怎样消费-imagined-rollout)、[跨轮状态修订](#persistent-state身份空间与可修订记录)和[干预验收](#evaluation从画面质量到干预结果)。

## 从三个容易混淆的对象开始

### Video generation

给定文本或已有 frames，生成视觉上连贯的后续视频。主要目标可能是 perceptual quality、prompt alignment 或 temporal consistency。它不要求 action 可执行，也不要求相同 action 在相同 state 下产生可校准后果。

### Predictive environment model

给定历史 observation，预测未来 observation 或 latent state。它开始建模 dynamics，但若没有 action 条件，无法回答“采取不同动作会发生什么”。

### Controllable world model

给定 state/belief 和 action，预测 next state 或 outcome：

```text
p(s_{t+1} | s_t, a_t)
```

式中的动作是要拿来比较的选择，不只是日志里与结果一起出现的标签：在旧策略的数据上拟合这个条件分布，并不自动识别[改选动作后的后果](#policy-支持内的续写不等于任意干预下的动力学)。要分开问：模型输出的是画面还是任务状态？它预测的是既有策略下的续写，还是在经过验证的范围内换一个动作会得到什么结果？能够画出未来不保证后者，能够比较动作也不要求渲染画面。

一个只规划下一步的例子：在一维网格中，已知转移是 `s′ = s + a`，当前 `s=0`，目标在 `1`。比较 `a=-1` 与 `a=+1` 的后继到目标的距离（分别为 2 和 0），规划器便有理由选后者。这不需要多步展开或单独估计不确定性。若一步得失不能代表最终目标，才需要估计后续价值或展开更远的动作；若状态不完全可见或后果随机，则要说明如何比较不同可能结果，执行后再用新观测修正估计。

## 在谈 State 之前，先声明预测 Channel

“World Model 预测未来”仍然不够精确。在交互系统中，未来序列至少可以属于三种不同的条件 channel：

```text
environment channel: observation sequence given action sequence
agent channel:       action sequence given observation sequence
joint channel:       realized action-observation sequence
```

第一种回答“若执行这些 action，环境可能如何变化”，因此由 World Model 拥有；第二种更接近 policy 或
self-model，回答“看到这些 observation，agent 会怎样行动”；第三种描述二者闭环后实际可见的 trajectory。
三者可以在观测到的 policy support 上给出相同 continuation，却不拥有相同的 counterfactual contract。

## 为什么旧的 Simulator 仍然合理

传统 simulator 用显式规则、物理方程或游戏引擎推进 state。它可解释、可重复、能执行 counterfactual action，也容易定义 invariant；但建模成本高，难覆盖开放世界视觉和长尾交互。

learned world model 用数据学习 transition，能吸收复杂 observation distribution，并在 latent space 压缩预测。代价是 approximation error、distribution shift 和难以证明的物理一致性。**学习模型扩展了可建模范围，没有让显式 simulator 失效。**安全关键动力学、精确 contact 和法规验证仍可能要求显式模型或 hybrid residual correction。

## 演进路线

```text
next-observation generation
→ action-conditioned prediction
→ compact latent dynamics
→ imagined rollout for planning
→ persistent and revisable world state
→ policy/world-model co-adaptation
```

这是一条按约束加深的阅读路线，不是必须逐项替代的架构清单：显式 simulator 可以提供 transition，latent model 可以不重建 pixels，想象可以用于训练而非在线搜索，持久状态也可以存放在模型之外。先用一条完整闭环理解这些职责，再讨论不同表示与实现怎样交换误差、计算和可修正性。

展开前面的推杯子例子：单帧看不清夹爪与杯壁是否接触，过去几帧可以帮助估计位置和运动，却未必消除歧义。规划器可以从同一份当前估计复制两个分支，让模型分别预测继续推和停住的后果；每个分支的动作都要按同一坐标、单位和时钟解释。若执行其中一个动作，只有新观测能为该动作的实际结果提供证据；另一个分支仍是假设。环境模型可以帮助比较，是否需要部署这样一个模型以及哪个动作能实际执行，是两件事。

### Next-observation generation

它让模型学习 temporal regularity，适合 representation pretraining 和短期预测。但 observation correlation 可能由 camera motion、dataset bias 或常见脚本解释，不等于模型识别了 action cause。

验收状态读取也不能只逐个视频判断“物理上看起来合理”。可在同一场景和相机下，只微调一个决定结果的量，构造位于临界点两侧的初始帧；除要求预测结果跨边界翻转，还要加入同侧等大扰动与密集sweep，分别检查选择性和边界定位。这样能区分没有表现出对关键状态的选择性响应、对同侧扰动也反应，以及边界估偏；不单凭输出定位是表征缺失还是读取失效。[一组single-frame、mostly-rigid阈值任务](https://arxiv.org/html/2611.19822v1#S3)中，视频模型常给两侧同一未来，而同帧测量agent较好；但agent有约十分钟与大量工具预算，不是同成本替代证明。真实分支300帧中241为反事实编辑/合成，双judge读出的600视频人标子样本吻合也只有79%；25%只是一对独立二元猜测均正确的基线，不是一般chance下界。这些控制不授所有复杂动力学失败的结论。构造/测量、所有rollout和独立结果读出都有费；真实状态、judge或预算未核时，保留显式测量/可信simulator、短预测和真实观察，不以视觉逼真或单条plausibility分签发因果状态。<!-- source-family:SF-2026-ARXIV-2611-19822 -->

下一帧补全也可以提供视觉读口。完整前帧和稀疏后帧分别给出外观与有限的运动线索。[CWM v1 §3.1](https://arxiv.org/pdf/2306.01828v1#page=9)固定已知后帧 patch，只在前帧加一个外观示踪扰动，两次补全的差值用来估计光流或遮挡。§3.2 保持前帧不变，把一个前帧 patch 放到假设的后帧新位置，从补全后的光流读出哪些区域随之共动。后者在拥挤场景中可能连带邻物体，也可能把多种运动平均成模糊图。两者均为模型的短时感知响应，需另验真实对应，不是环境动作、状态事实或控制接口。<!-- source-family:SF-2023-ARXIV-2306-01828 -->

不给定外部action时，未来预测也可以先决定关系预测覆盖哪些对象，而不始终沿用最后观察帧的对象集合：将观察到的scene graph合并成时间片段，先提出各未来帧可能出现的对象类别，再为每个候选对象读取其观察历史、预测人与它的关系并合并结果。[受限两阶段对照](https://arxiv.org/html/2509.05661v1)支持这种对象支持与关系细化的分工；漏提对象不能由只处理已提对象的后级自动补回，多提对象也会生成自洽但不存在的关系。这里的类别不是持久实例地址，预测帧号不是未来观测，整条路径也没有action-conditioned或闭环控制资格。应分别验前端检测、对象增减和关系质量，不能把每帧Recall@K的K当预测时域；对象预判在部分模型和观察比例下仍退步。视觉图制备、两阶段训练、全局预测及每对象调用都付费，局部每对象计时不是每视频端到端延迟；对象支持或预算失配时，保已知图/末帧对象的受限预测与较短horizon新观测，不让语言prior替真实状态写入。
<!-- source-family:SF-2025-ARXIV-2509-05661 -->

### Action-conditioned transition

把 action 放入条件后，模型可以比较候选行动。前提是 action schema、time interval、coordinate frame 和 actuator semantics 清楚。一个语言标签 “move left” 远弱于带 reference frame、magnitude 和 duration 的 action contract。

如果动作标签昂贵，可以先用视频学状态表示，但这个表示必须区分可控变化和恰巧一同发生的变化。[视频预训练的受限理论结果](https://arxiv.org/html/2403.13765v1#S4)说明：在不同潜状态的观测可分、采集有覆盖、采集策略不依据外生扰动选择动作，且预测可实现、区分余量为正的模型里，若给定状态后额外扰动没有跨帧依赖，时间对比或未来预测可用多项式样本量学习有用的状态表示。外生变量若自身沿时间变化，下一帧预测就可能把它和受控状态一起编码；论文构造了一个反例，只给无动作视频、限制状态解码器大小，且下游只通过该解码器观察时，不能保证达到有动作轨迹可实现的样本效率。它不是说任何无动作视频都无用。工程上可先用便宜视频覆盖外观，再留一批带动作和时间对齐的轨迹区分干预结果，最终以动作条件下的预测和真实反馈验收；若只需要视觉读出而不接控制器，视频表征可以单独交付。<!-- source-family:SF-2024-ARXIV-2403-13765 -->

视频来源杂时，可先给图像解码器一张同片段参考帧，让它从旁路读取大致稳定的场景外观，降低转移状态兼顾外观重建的压力。ContextWM 用多尺度 cross-attention 让解码器读取参考帧，无动作预训练后再用带动作的下游数据学习受控转移。参考帧有视角或背景变化时，可用线索也会改变，旁路只提供一种分工假设。六个 Meta-world 仿真任务中五项的样本效率优于 vanilla world model，dial-turn 两者都没解开。这里用下游任务结果检查迁移，同时保留对照以确认收益是否来自构造本身。[ContextWM v1 §4–5](https://arxiv.org/html/2305.18499v1#S4)。

视频预训练与动作监督并不需要来自同一批数据。[V-JEPA 2 的双阶段真机案例](https://arxiv.org/html/2506.09985v1#S3)先在普通视频上学习预测被遮住的视频块的表示，再冻结编码器，用带末端状态和动作记录的遥操作片段单独训练转移预测器。部署时，目标图像在同一表示空间里定义规划代价，不作为预测后态的输入；规划器比较候选动作，执行一步后用新观测重算。这样能复用不带机器人动作的视频，但不能从这些视频直接获得动作语义，也不能用视觉探针成绩替代真机结果。作者的单视角桌面操控依赖所用机械臂与相机设置，部分任务还需要人工给定中间目标；跨本体、接触不可见或搜索超出控制时限时，仍要用适配后的动作反馈、短视距规划或已验证的直接控制策略。
<!-- source-family:SF-2025-ARXIV-2506-09985 -->

复用视频预训时，除了冻结观察编码器，还要决定是否冻结预测器本身。[DINO-world 的动作适配对照](https://arxiv.org/html/2507.19468v1#S4.SS3)在同一个冻结的图像编码器下，分别从头训练预测器、保原预测器只训练动作块，以及放开预测器适配；在受测三项模拟任务里，只训练动作块均落后于微调整个预测器；这是当前动作轨迹设置下的冻结范围取舍，不是动作数据量定律，也不等视频预训自然获得可执行动作。候选搜索、编码、反馈与实机执行分账；受测目标来自可达轨迹且所选动作开环执行，不作每步重规划、跨本体或真实安全证明。动作和观测失配时，应保更短计划、重新取得观测或回到已验控制策略。
<!-- source-family:SF-2025-ARXIV-2507-19468 -->

如果另一只手也在移动杯子，单动作转移就不够了。直接学习每种联合动作的后果，可以保留两只手的相互作用，却要求数据覆盖大量组合。[COMBO](https://arxiv.org/html/2404.10775v1#S4)采用另一种分工：先把局部 RGB-D 视野投影到同一俯视图，补全后的图只作当前状态估计；再对同一预测视频分别计算各行动者条件下的去噪方向，在无动作条件的基准上叠加各自修正。它先学习每个动作单独会怎样影响画面，再用联合动作样本训练组合。规划器拿结果比较动作，不把补全图或想象结果写成新的观测。<!-- source-family:SF-2024-ARXIV-2404-10775 -->

这里减少的是把每种组合当独立条件学习的压力，并没有消除联合数据或多分支去噪的成本。若两只手争用同一个物体，各自预测都合理也不能证明叠加后的转移正确。原实验只考察少量模拟任务和有限的伙伴策略；耦合强、观察不可靠或搜索超出时限时，仍需显式联合模型、可信模拟器或较短的真实反馈环。无论使用哪种联合条件，接下来还要决定：规划器是否真的需要预测整段像素？

### Latent dynamics

直接预测 pixels 代价高，且许多低层变化与决策无关。latent model 学习：

```text
z_t = E(o_t)
z_{t+1} ~ F(z_t, a_t)
o_hat = D(z)
```

它可以更快 rollout，却可能丢失 contact、object identity 或安全关键细节。reconstruction 好不证明 latent 对 control sufficient；必须用 action-conditioned outcome 验证。

这里的「充分」要相对任务来问。假设两段被遮挡的历史都被编码为同一状态：甲中的杯子离目标还差一点，乙中的杯子已有惯性，停手恰好能到目标。两种动作的下一帧都只见挡板；到结算时，甲中继续推得 +1、停住得 −1，乙中继续推会过冲，得 −1、停住得 +1。若两类等频且各自都均衡试过两个动作，只读这个编码和动作的预测器对每个动作都只能给出混合结果，条件平均回报均为 0。即使能画对下一帧、猜对两种结局的频率，也无法为甲乙分别选对动作。

怎样查明状态究竟少了什么？在可重置且动力学可信的模拟器里，分别从甲、乙的同一个起点分叉试推与停，固定后续策略和结算时刻；随机环境需重复比较结果分布。先用保留速度的历史估计作对照，再去掉这部分信息，看模型能否在两组中都恢复真实的动作排序。只在甲试推、乙试停，日志里的两条成功都无法排除「换哪个动作都行」。若连完整可用历史都辨不出两者，再大的预测头也无法从相同输入选出不同动作，只能保留不确定性、补测或选两种情况都能接受的方案。

上式是最小接口，不表示单帧编码必然就是充分状态。杯子被遮挡后，当前图像可能相同，先前速度却不同；因此有些实现将历史保存在 recurrent state，并分开“读到真实观测后的校正”与“尚无未来观测时的预测”。以 [RSSM 的一种具体实现](https://arxiv.org/html/2301.04104v2) 为例：

```text
h_t = f(h_{t-1}, z_{t-1}, a_{t-1})
z_t ~ q(z_t | h_t, o_t)       # posterior: 当前观测可用
z_t^imag ~ p(z_t | h_t)       # prior: 想象中不能读取未来观测
model_state_t = (h_t, z_t)
```

训练时，观测重建、奖励（reward）与是否继续（continuation）的预测目标约束状态保存什么。只训练这些头，模型却可能依赖「看到本帧才知道」的细节，一旦拿掉未来图像，预测器便接不上。DreamerV3 v2 用同一方向的 KL 散度构造两项损失，区别在于梯度传给哪一侧：在动力学损失中把校正后的 `q` 当固定目标，让只读历史的 `p` 去追；在权重较小的表示损失中固定 `p` 一侧，鼓励 `q` 保留可预测的信息。两项都有 1 nat 的下限，低于下限就不再靠这两项把分布拉近，给观测细节留下空间。这个训练信号不保证保住杯速，仍须做前面的换动作对照。

想象从真实历史校正出的 `(h_t, z_t)` 起步。把候选动作代入第一行得 `h_{t+1}`，这时没有下一帧，只能从 prior 采样，再由新状态读出奖励与继续信号。把真实未来的 posterior 填进来，测到的就不是自主推进误差了。真正执行后，用实际动作推进历史，再让到达的观测校正它。这里的 RSSM、像素重建和损失配方是一种实现，不是所有世界模型的必选项。

即使状态能继续推进，也不必把所有能预测的分量交给策略。先区分某分量是否受上一步动作直接影响，再看它是否沿模型中的因果路径影响未来累计回报；没有一步直接作用的量仍可能影响回报，有直接作用的量也可能与当前目标无关。[IFactor v1](https://arxiv.org/html/2306.06561v1#S3) 在受控任务里让模型共同学习这四类潜状态，只让策略读取两类与回报相关的状态。可辨识只是在作者指定的时滞图、从含噪潜变量到观测与未来累计回报的联合映射平滑可逆，以及 Jacobian 支撑与张成条件下成立的块级结论；它允许块内换坐标，不把互信息估计或模拟得分当成真实系统的分解证明。时间采样粒度、奖励或观察变更时重验状态支持与旧任务；联合建模、估计器、策略再训和独立 rollout 均要计费。状态或预算不足时保留较完整的潜状态与可核的观测，另验动作结果，不用较小的策略输入批准真实控制与安全。<!-- source-family:SF-2023-ARXIV-2306-06561 -->

### Imagined rollout

planner 在模型内部展开候选轨迹并估计 reward/risk。更长 horizon 可以看得更远，却也会让前一步的状态偏差成为下一步的输入。以同一初态、同一 action 序列的确定性轨迹为例：若真实转移在包含真实与预测状态的所访区域对状态是 L-Lipschitz，即一次状态偏差经真实转移最多被放大 L 倍，且模型在该区域的一步误差一致不超过 epsilon，令 e_k 为第 k 步预测与真实状态的距离，则：

```text
e_0 = 0
e_{k+1} <= L × e_k + epsilon
e_H <= epsilon × (1 + L + ... + L^{H-1})
```

L = 1 时这个界退成 H × epsilon；L < 1 可抑制旧误差的传播，但每步仍有新的模型误差项，L > 1 则允许放大。因此多步误差不普遍等于 horizon 乘一步误差，也不是必然超线性增长。这个示意界不保证模型在未见状态仍有同样的一步误差，随机 dynamics 还要另行声明分布度量或耦合。planning 越强，越可能把搜索带到模型漏洞所在区域。需要 uncertainty、short-horizon replanning、real observation refresh 或 robust objective。

对一次生成多帧的预测器，还要分清帧数、每轮联合生成的帧数和实际回灌次数。同样预测一段视频，可以每次只提交几帧、提早把自产历史喂回模型，也可以让更多帧在同一块内联合更新。[HiDi 的固定权重对照](https://arxiv.org/html/2612.04834v1#S4.SS4)保持预测块大小不变，只缩短每轮提交的帧数：同一时域中多了回灌轮次和被丢弃的块尾，受测驾驶视频的长窗画面质量反而下降。这个对照能说明提交策略值得独立检查，不能把差异全部归因于回灌次数，更不能从视觉质量推出动作预测更可靠。若新观测必须尽快进入，短提交仍给控制器更频繁的修正机会；要把这个收益与整段误差、重复采样和等待一块所花的时间放在一起验。<!-- source-family:SF-2026-ARXIV-2612-04834 -->

在推杯子的例子中，可以从同一个校正后的 belief 复制“轻推”和“重推”两条分支，各自推进并读取目标距离、碰撞风险与不确定性；这份比较不修改当前事实状态。在线 MPC 可以只提交所选序列的第一步，再用新观测重规划；前述 DreamerV3 则用 imagined trajectories 训练 actor，交互时由 actor 给出动作，不必逐次搜索。若接入真实机器人，提议仍需控制器检查。因此“能 imagined rollout”与“每次行动都做 lookahead planning”不能画等号。

想象只展开有限步，为什么策略还能学到视野以外的得失？按 [DreamerV3 初稿](https://arxiv.org/pdf/2301.04104v1)式 (7)，记模型给第 `k` 步的奖励为 `r_k`、继续信号为 `c_k`，critic 估计的后续价值为 `v_k`。从想象末端的 `G_T = v_T` 倒推：`G_k = r_k + γ c_k [(1−λ) v_{k+1} + λ G_{k+1}]`。折扣 `γ` 降低远期收益的权重，`λ` 在直接使用下一步估值与沿想象继续累计之间分配权重。作一个教学代入：本步奖励 0，`γ=0.9`、`λ=0.5`，下一步估值 2、继续展开所得回报 4，则继续时得到 2.7，若本步终止则为 0。漏判终止会凭空多出后续价值，延长想象也修不好这个错误。

这份回报在训练中走两条路，不能用一次「归一化」概括：

- **critic 要学会预测它。** 初稿式 (8)–(10) 先以 `symlog(x) = sign(x) ln(1+|x|)` 压缩目标，再把单位概率按距离线性分给相邻两格，用交叉熵训练。目标在两格之间走了四分之一，左右标签就是 0.75 和 0.25；读出时先求格点的加权平均，再用逆变换 `symexp` 还原。上文链接的 v2 式 (10) 则先把格点映射到原回报尺度，在那里插值和求平均。非线性变换与平均不能随意交换，核对实现时要把标签和读出按版本配对。
- **actor 要在回报和探索之间取舍。** 初稿用批内回报第 95 与第 5 百分位之差的指数移动平均估计尺度 `S`，将回报除以 `max(1, S)`，熵项不跟着除。若平滑后的跨度只有 0.01，直接除会把 0.003 的估计噪声放大到 0.3，可能压过原有的探索激励；下限让它仍是 0.003。v2 的策略梯度用回报减去当前估值作权重，分母仍按回报跨度算。这一步不能用 critic 的目标编码代替。

初稿附录 D、E 的稀疏奖励对照支持这项策略缩放选择，不保证任意任务通用。维护额外统计和离散预测头后，仍要分别验价值误差与实际交互回报，失配时重调探索系数。<!-- source-family:SF-2023-ARXIV-2301-04104 -->

若训练 actor 要沿想象轨迹回传策略梯度，预测器如何取条件会改变计算图。用预测状态递归推进，每次只读已有历史，易于表达逐步转移；但即使单次预测用了 self-attention，梯度仍可沿多次外部状态递推连乘。[动作历史世界模型](https://arxiv.org/html/2402.05290v1#S4.SS2)从初态和截至当前的动作历史直接预测后态，不再把预测出的中间状态接回预测器；策略仍按状态逐步决定动作。这样去掉的是预测器外的状态迂回路径，不是消除模型偏差，也不证明真环境梯度更准。有限模拟对照与确定性分析须分开；实际还要验动作历史覆盖、长序列前向与反传、真实反馈。若支持域或净收益不合，保留短递推、已校准的规划或真实观测刷新。<!-- source-family:SF-2024-ARXIV-2402-05290 -->

还可以把动作和状态放在同一次轨迹去噪里，不必每推进一个环境步就重跑完整扩散。这时额外的问题是：生成的动作是否还像当前策略在那些状态下会选的动作？[PolyGRAD v1](https://arxiv.org/pdf/2312.08533v1)在去噪过程中用估计的干净状态查询策略，并据此校正动作；状态仍由去噪模型更新。汇总的「动作减去该状态下的策略均值」在有限模拟条件下接近目标残差分布，并不证明联合轨迹正确：Walker2d 的低方差策略出现失配，HalfCheetah 的逐步扩散对照仍更准。应把去噪成本、动作匹配和同动作下的状态误差分别测；策略或轨迹支持改变时，保留短步滚动与真实观测刷新。<!-- source-family:SF-2023-ARXIV-2312-08533 -->

训练 actor 还可以让生成的未来状态先成为优化参照，而不把它当已经发生的状态或可任意调节的物理轨迹。联合生成器提出动作与未来latent，冻结的action-conditioned world model只按动作推进；优化器在目标cost之外惩罚动作和rollout偏离这两份参照，再将优化解的局部敏感性传回生成器。[WATO的受限分支](https://arxiv.org/html/2611.17626v1#S3)由此让未来状态经“参照影响所选动作”取得任务梯度，不等同于把优化轨迹detach后作蒸馏标签，也不需更新world-model权重；冻结权重仍可保留对动作输入的Jacobian。隐式导数依赖局部stationarity、可逆曲率与固定active set，阻尼、有限求解和边界切换会使实现近似；有较低目标cost也不证明真实环境可达。部署可去掉迭代trajectoryoptimizer，但仍须生成多个候选、按模型rollout评分并取动作，以真实观测重规划；额外训练求解/反传、候选生成与全部world-model评估都计费。模型支持、数值敏感性或净任务收益失配时，保直接policy、已验蒸馏/显式规划和较短horizon真实反馈，不由“amortized”批准无在线模型成本、全局最优或物理安全。<!-- source-family:SF-2026-ARXIV-2611-17626 -->

### Persistent world state


若杯子离开视野的时间超过窗口长度，且新图不足以重新识别它，就不能只靠固定窗口重建当前状态。系统需要保留 object permanence、camera/view change、已发生 action 和环境 revision。但 persistent state 不等于无限累积 memory；旧 belief 可能被新 observation 推翻。

```text
new observation + prior belief
  -> reconcile -> revised belief -> imagined branches
```

这里的观测校正须由真实新 observation 提供证据；想象分支可供比较，却不能因自身连贯就当作观测校正写回。按已执行 action 推进的预测 belief 仍可保留，但须声明尚未获新观测确认。每条状态必须带 provenance、timestamp、confidence 和 supersession relation。

## State ownership

安全的 world-model runtime 至少区分：

- **Environment** 拥有真实物理状态，系统只能观测一部分。
- **Sensor/ingestion** 拥有原始 observation 与时间、校准。
- **Belief store** 拥有从 observation 派生的当前 state estimate。
- **World model** 拥有 transition parameters 与 ephemeral predicted states。
- **Planner/policy** 拥有候选 action 和 utility/risk 比较。
- **Controller** 拥有实际 action authority。
- **Evaluator** 拥有 prediction、intervention 与 outcome evidence。

world model 不能把自己的预测写成 observed fact。planner 也不能因为 rollout score 高而越过 controller 的 safety envelope。

共享 token interface 也不能合并这些 owners。把 reasoner、video/audio generator 与 action projection 放进同一
checkpoint，可以减少组件间翻译并复用 attention；不同塔仍可能拥有独立 normalization/MLP、diffusion objective、
采样时钟与 runtime：

```text
shared semantic / attention interface
→ modality-specific codec and clock
→ separate reasoner / generator / action states
→ certified controller and environment outcome
```

Unified checkpoint 改善参数与数据迁移，却新增 objective interference、token packing、codec compatibility、
Serving 分叉与安全认证困难。Modular VLM/world-model/VLA pipeline 在需要独立升级、硬实时 controller 或明确故障
隔离时仍更合理。Cosmos 3 的技术报告为 shared-attention / separated-tower 分支提供大规模作者证据，但生成质量、
短时预测和单一 robot benchmark 都不能证明 action-conditioned causal correctness。

## Control flow 与数据流

一个闭环可以表示为：

```text
observation o_t
  -> encode and timestamp
  -> reconcile belief b_t
  -> propose actions {a}
  -> world-model rollouts {b_t+1...t+H}
  -> score risk / utility / uncertainty
  -> policy chooses bounded action
  -> controller executes
  -> environment changes
  -> new observation corrects belief
```

关键提交边界在动作下发前。尚未执行的预测分支可以丢弃；已经发生的物理作用不能靠回滚模型状态撤销，补偿也是一次新的动作，且未必能恢复原状。新观测若与预测冲突，要先核对时钟、来源以及实际执行的命令，再用可信观测修正当前估计，并丢弃依赖旧估计的预测分支。这里修的是系统的判断，不是现实。

## World Model 与 Agent Memory 的边界

Agent Memory 保存任务历史、事实、偏好、策略经验或 artifact provenance；World Model 估计环境如何随 action 演化。二者都需要检索和更新，但 correctness 不同：

| 对象 | 核心问题 | 典型失效 |
| --- | --- | --- |
| Agent Memory | 过去发生了什么、学到了什么 | stale fact、错误归纳、provenance 丢失 |
| World Model | 采取 action 后会发生什么 | dynamics bias、causal shortcut、rollout drift |

Memory 可以向 world model提供观察历史，world model 可以把受限预测作为 planning evidence；预测不得未经验证写回事实 memory。

至此闭环已齐：观测提供证据，belief 汇总历史，transition 提出后果，planner 消费分支，controller 提交动作，新观测再推翻或保留旧 belief。后续依次加深条件与支持域、环境载体、action 接口、dynamics 表示、规划消费、持久状态及 runtime，最后讨论如何验收与回退；这些分支共享刚才的状态责任，而不各自建立一套“世界真值”。

## 条件与支持域：先判定预测在回答什么

同一组观测可以支持行为续写、动作后果预测或联合生成。接入规划前，先检查哪些变量是已给条件、哪些是预测目标、哪些在部署时根本不可得；只有接口说清，后面的误差与收益才有可比较的含义。

同一骨干也可以通过两份噪声状态选择预测channel，而不只更换任务文字：给video与action分别指定noise-time，保持action干净、去噪video形成动作条件后果预测；保持未来video干净、去噪action则是逆动力读取；另一模态始终保纯noise与两者共同去噪又是不同的边缘/联合生成模式。[Motus的受限统一分支](https://arxiv.org/html/2512.13030v1#S4)以专用expert参数与共同attention交换条件，但同架构不证明各conditional兼容一个精确joint，也不让逆动力训练可见的未来进入在线policy。光流重构产生的latent action还混有相机与观测运动，少量真实action监督及目标本体适配仍必要；维度相同、统一noise接口或图像更像，不认证可执行command和真实因果动力学。应绑定各mode的clean/noisy可见域、latent与原生命令schema、帧率/chunk及消费者checkpoint，分别验后果预测与闭环行动；部分任务、预训阶段与实机partialsuccess会反退，平均分不代完整episode成功。原先验、光流/codec、弱标签与三阶段训练、各mode全部去噪和实机回归均计费；支持、动作语义或净质量不合时，保独立policy/短时预测器、真实动作标签与可信controller，不由五模式共存批准全域能力保持或安全执行。<!-- source-family:SF-2025-ARXIV-2512-13030 -->

对给定观察和目标指令，还可直接预测scene-level三维运动trace，而不先渲染未来像素。视频管线先跟踪点、估深度/相机pose，将轨迹变到同一reference camera并重采样时间尺度，生成器再输出短时轨迹增量；这种压缩可复用跨embodiment的几何运动，却已支付点跟踪、坐标恢复和数据过滤成本。指令条件下的机器人与物体联合运动prior不是任意外部action下的environment transition，不能因作者称World Model就授counterfactual动力学。<!-- source-family:SF-2025-ARXIV-2511-21690 -->

[受限trace-space对照](https://arxiv.org/html/2511.21690v1#S5)还需每任务少量demo适配、RGB-D的深度rescale及camera-to-base/IK，四任务“每任务五个”不能写成全任务共五个；混源预训练的量也大于单源对照，速度比较又含不同硬件/API与不匹配warmup。可保留的是表示与控制接口的替代分支，不是跨embodiment免费泛化或物理可行性保证。完整预处理/预训练、适配、ODE采样与真实闭环回归都付费，几何、细粒度接触或新embodiment不合时保原像素/显式模拟器、较短horizon与真实反馈，低层controller仍由下一章接手。

同一预测channel内部，指标最优输出也未必是一条可供决策的未来轨迹：给定历史与整段未来状态条件，多次生成视频再按像素平均，会把不确定运动平滑掉；这能减少平方误差，却可能把互斥的未来分支混成环境不会实际经过的画面。[1X挑战的受限对照](https://arxiv.org/html/2510.07092v1#S2)中，均值采样的PSNR和SSIM提高，同时LPIPS/FID变差，说明不能只用一个更高预测分批准可规划state。这里完整未来state属于已给条件，不是模型从当前观察自主辨认出的未来；若部署拿不到它，就必须重验条件与支持，不能继承竞赛成绩。Teacher-forced loss与自产历史rollout也要分开，前者较低不是任意已训练模型的数学下界；用validation再训练的运行点不能兼任独立验证。应保存条件可见性、训练集合、samples×steps、CFG/decoder及真实任务指标，保留未来各分支与不确定性，不把平均视频当新增真实观察。基础模型/tokenizer、全部微调/重训、多样本生成/后处理与独立闭环决策回归均付费；没有合适质量目标、可用条件或净预算时，保逐样本分支、较短horizon和真实反馈，不由PSNR赢家、较低teacher loss或比赛耗时签发物理动力学与控制安全。<!-- source-family:SF-2025-ARXIV-2510-07092 -->

即使视频确由动作条件预测，选模型时也应让规划器实际使用它：固定观测与动作接口、候选搜索和重规划规则，再由模拟器的最终状态独立判定任务是否完成。[VP² 的受限对照](https://arxiv.org/html/2304.13723v1#S3.T1)中，同一 FitVid 骨干在 robosuite 推物任务上的 MSE 基线为 FVD 30.7、成功率 65%；加权重为 10 的 LPIPS 后，FVD 改善至 24.3，成功率却降到 35%。权重为 1 时则为 18.0 和 67%，说明并非加入感知损失就会退步，画质仍是有用的一项读数。应分别记录画质、终局成功、训练费用和完整规划预算；更换任务、设备或控制时钟时重新验收，不把模拟结果当作真机控制的依据。<!-- source-family:SF-2023-ARXIV-2304-13723 -->

传感序列的AR生成还可以同时消费外给场景控制与自身上一步latent：用前后boxes/ego状态搬移前景、近似旋转背景，再向旧生成latent及其几何变换结果加噪，减轻下一步只信自己旧输出。[受限LiDAR分支](https://arxiv.org/html/2511.21256v1#S3)中的最近同类center不是真实object身份，未来boxes/pose是已给条件，不是模型从初帧自主预测完整环境或取得action因果。Range codec/时间、对象匹配/出生遮挡、条件来源、自产历史与noise law须共同保存，分验teacher条件、真实rollout误差与独立感知/控制。全部VAE、匹配/变换、逐帧去噪和训练/回归均计费，加噪不等校准不确定性，也不保证长程误差消失；条件、身份或历史支持失配时保真实扫描/可信tracking、较短生成与独立环境校核，不由分布分更好、可移动框或局部稳定批准真实交通反事实、实时和控制安全。<!-- source-family:SF-2025-ARXIV-2511-21256 -->

未来运动也可以先以分布而非单点交付：用poke条件与点query读取视频表示，输出带完整协方差的混合分布；各query不互读时可并行取得各自边缘预测，但要生成相容的联合样本，仍需把已采点回灌、按序条件化。[受限点运动分支](https://arxiv.org/html/2510.12777v1#S3)因此分开边缘并行、联合采样与均值轨迹；逐点取均值可能混合互斥模式，不能直接当可执行未来。Poke来自视频轨迹/相机静态等proxy时不是真实力干预，uncertainty与误差相关也不构成全域概率校准。视频/track、条件与query位置、GMM/采样顺序及后续消费者须共同保存，局部小poke任务仍可弱于专用方法。图像encoder联合训练、轨迹制备、混合读出、联合采样与闭环回归均付费，单query延迟/并行吞吐不代整规划SLO。条件支持、跨点一致或预算失配时，保逐分支不确定性、可信tracker/真实观测与较短预测，不由高斯协方差、并行边缘或低EPE批准因果物理、完整joint与安全行动。

<!-- source-family:SF-2025-ARXIV-2510-12777 -->

给下游交接点轨迹时，还要区分场景共享坐标与某个点的起点。[MolmoMotion](https://arxiv.org/html/2606.18558v1#S2)以预测起点（查询帧）的相机为共同参照，再让每个查询点相对于自己的起始位置预测米制轨迹。这样，模型不必反复预测点的绝对初始坐标，消费端仍要知道哪一个点、从哪里出发、在什么参照系中恢复；深度尺度错误或遮挡后的点身份错误不会被改坐标自动修好。自回归坐标和连续 flow 是不同的生成路径，固定 flow 步数也仍要为查询点数和预测时长付费。渲染器与控制器可以消费同一份预测，但一个视频看起来合理、或模拟中的策略初始化变好，都不能替代真实动作与接触的闭环验证。

<!-- source-family:SF-2026-ARXIV-2606-18558 -->

有限分叉也可以直接作为可枚举后继交给规划器，而不先把多个expert加权回一个latent：保留多份predictor输出，以观测target的最近head作训练分配，再让只读当前state/action的router预测各head权重。[受限hard-winner分支](https://arxiv.org/html/2607.05238v1#S4)改变的是训练与输出接口，不保证每个真实mode都有head，固定hard assignment的usage项也不能自动提供防止空head的可微梯度。平方损失偏好条件均值，但均值并非必在所有mode之外；罕见分支、有限head与seed不稳定仍会漏掉后继。验证不能只看oracle coverage：静态codebook也可覆盖，把context打乱、限制router-active heads及检查错误边，才分别检验条件性与精度。Blind proposal图中存在真实路线也不等planner选中的路线能执行，在线重规划还可能补偿差图；三种结果须分账。多head/路由训练、图搜索和全部执行回归均付费，分叉支持或真实闭环不稳时保专用概率模型、较宽不确定分支与短horizon真实反馈，不以更多候选或图中可达认证物理正确。
<!-- source-family:SF-2026-ARXIV-2607-05238 -->

能生成所有分支也不代表它们出现得合乎比例。再看杯子，固定历史和动作，假设实际有 8 成到位、2 成过冲，模型给「到位」的概率是 `q`。若把独立生成的一条结果与一条记录相同就奖励 1，期望得分是 `0.8q + 0.2(1−q)`；把 `q` 从真实的 0.8 推到 1，得分反而从 0.68 涨到 0.8。规划器若据此估风险，就看不见过冲了。

一种[受限训练方案](https://arxiv.org/html/2611.24512v1#S3)在同一历史下独立采样多个未来，并在冻结的结果分格中估计模型自己的频率，用同权重奖励匹配记录、扣除对其他样本的匹配。减去的基线须排除当前采样对同组奖励的影响，尺度不能由本组决定；这样期望目标约束的是每个历史的分格概率，而不是凑对后全数据的总频率。共用噪声、跨历史配对、分格或读出错误会破坏所需解释，因此应另验每历史分布与单片质量。多个候选、读出、独立校准都要计费；局部频率拟合不表示连续物理分布已校准，更不授权动作。

<!-- source-family:SF-2026-ARXIV-2611-24512 -->

预测器还可以先按状态属性提出需要额外适配的区域，而不把当前模型最大的误差直接定义为世界中的稀有事件：从运动学、几何、时间与交互关系构造连续tail proxy，再让它参与原型memory的分组、更新与分配，最后由已适配表示产生多个未来候选。[一条受限语义适配分支](https://arxiv.org/html/2511.06649v1#Sx3.SSx6)将“怎样提出稀有状态”和“怎样改变预测支持”分开；属性选择、Bayesian参数分布的KL或非负分数都不是经验频率、单样本校准不确定性或真实风险。原型由该proxy分组和加权更新，又作为相似度参照，会形成训练反馈，不能用匹配到原型自证未见事件已被理解。原稿相似度门控的印式方向与文字override条件未闭，两个分配向量的归一与部署更新时钟也未齐，因此这里只保提案到适配的接口，不发布完整vigilance配方。分别排序proxy与预测误差后匹配边际分布，更不能证明逐样本难度次序；每个模型各取最坏1–5%测到的是不同尾部人口，不是同一真实事件上的安全改善。有限消融与预测误差收益仍有短时域、其它模型和模糊意图的反退，best-of多候选也不是可执行的最可信未来。属性/语义标签、原型支持与版本、内外更新边界和未来读出应共同保存，全部预训、Bayesian采样、memory/元学习、候选与独立同事件/新域回归均付费；支持、适配方向或净质量不合时，保原预测器、显式不确定分支和真实观测校正，不由较低误差或“tail-aware”名称批准完整世界状态、普遍稀有率识别与物理安全。

<!-- source-family:SF-2025-ARXIV-2511-06649 -->

联合预测外部环境与主体反应时，还可以先保持两条观测流，再用外部 latent 控制向内部状态的门控注入，并只读取因果历史。它提供的是模型条件化接口：固定记录、覆盖 gate 或删去某条输入后观察预测怎样变化，可以定位模型是否对该条件敏感；这种干预修改的是模型计算，不识别人类真实反应的因果效应，也不为未观测 action support 提供环境证据。<!-- source-family:SF-2026-ARXIV-2605-05092 -->

均值运动误差可能掩盖外部语义敏感任务，但两者应分别报告：受限驾驶员预测中，去外部输入重训的部分运动指标与完整模型接近或更好，外部语义任务差额更明显；干预预测与 factual 预测之间的偏移也不是对 ground truth 的误差增长。双流、门控、历史状态和预测训练仍有费用；外部信号失配、支持不足或收益不稳时，保留单流/重训基线、真实观察与 Unknown，不把输出敏感性升级为因果必要性或驾驶安全保证。

### Policy 支持内的续写，不等于任意干预下的动力学

这里有一个容易被压缩结果掩盖的区别。若训练与评估只覆盖某个 policy 实际选择的 action，模型只需在这部分
support 上预测；对于 policy 从未采取的 action，可以显式进入 `⊥` / unsupported 状态。这样的
support-restricted predictor 可能非常紧凑，但它不能回答任意 action intervention：

```text
compact closed-loop continuation
≠ compact unrestricted counterfactual environment model
```

这不是缺陷，只是契约不同。固定 policy、有限 action menu 或只需回放已观测行为时，restricted predictor
更便宜也更容易校准；planning、off-policy evaluation 或安全 red-team 则需要扩大 action support，或在遇到
unsupported action 时拒绝推演并请求 simulator / real observation。Policy revision 还会改变 support，因此旧的
compact state 可能需要 invalidation、retraining 或重新验证，不能只把 policy version 换个标签继续使用。

即使两种动作都有充足数据，分别知道各自的后继分布，也不知道在**同一次隐藏扰动**下两条分支怎样对应。这是缺跨动作的配对信息，不是缺某个动作的样本。例如推和停各有一半成功，既可能是同一半杯子在两种动作下都成功，也可能是适合推的那一半恰好全不适合停。观测到这次推成功了，对「刚才停会怎样」就有相反的答案。若事后已观察到真实后继、短时动力学中动作与扰动一阶分离，且两动作的干预条件均值可以识别，可用“已观察的后继 + 备选动作的条件均值 − 已执行动作的条件均值”作局部反事实；这里不是在模型中另抽一次扰动。[受限结果](https://arxiv.org/html/2611.24778v1#S3)的界只对具有统一余项界限的特定光滑类及理想均值成立，学习误差与状态读出另计。遇到缺少动作支持、坐标折叠、接触或乘性故障，应保留不确定性，回到可信模拟、配对干预或真实反馈。不把事后取得的观测当在线先验，也不把一次修正直接用于未知扰动的后续多步。

<!-- source-family:SF-2026-ARXIV-2611-24778 -->

若训练数据本身没有足够的动作差异，问题不只在读出阶段。设同一个当前状态的短时变化由共同状态项加局部动作项 `B a` 组成。只记录原策略选择的 `a` 时，即使模型把观测到的后继全部拟合正确，也不能单独确定 `B` 在未试过方向上的作用。让模拟器恢复同一个起点，实际执行两个动作，取它们的后继差作为监督，便可在这个模型下抵消共同状态项。只有分支残差对所选动作对的条件均值为零、动作差对目标方向有非退化变化时，才能分辨该采样方向上的响应；仍需普通轨迹锚定绝对后继，表征也得保留要比较的物理差异。

[Fork-JEPA 的受限证据](https://arxiv.org/html/2611.28350v1#S3)分开比较实测分叉、模型自产目标和从结果恢复前态的监督。良好的状态读出与较差的动作差读出可以同现；实测配对在给定环境中改善后者，却不能把所有规划收益归给它。有些任务单用前态监督也已很强。恢复误差会把两个起点的差混入训练目标，采集、重置与验证均耗费资源；真实环境不能可靠复位或动作超出采样支持时，保留原行为预测与不确定性，交给另外验证过的模拟或真实反馈。<!-- source-family:SF-2026-ARXIV-2611-28350 -->

扩大危险action支持时，还须区分“提出一个错误轨迹”与“拥有它真实后果的标签”。可从正常日志合成偏航/碰撞条件，将已有future occupancy刚体变换、插值到新坐标，再训练模型不要忽略所给轨迹，并把预测交给policy的模型内reward。[AD-R1的受限分支](https://arxiv.org/html/2511.20325v1#S3)据此改变训练支持，却没有重新模拟其他agent的反应、接触动力学或真实碰撞severity；条件gate与ego位置拟合也不把syntheticfuture变成因果真值。原日志/合成参数、坐标插值、危险标签/预测与reward消费者应分别保存，以真实或可信simulator的同action后果另验，不能由模型更会复现合成危险批准安全。局部主稿报告普通worldmodel驱动RL反使规划分下降，完整附材/评价配置未得又限制量化归因；不把顺序增件或几张示例写成所有组件因果。全部数据合成、WM/actor训练、候选想象与独立真实后果/旧任务回归计费；反事实支持、几何或净质量不合时，保原policy、Unknown/短rollout和可信simulator/独立controller，不由“impartial”、较高occupancy分或模型内惩罚批准危险动作与实体安全。<!-- source-family:SF-2025-ARXIV-2511-20325 -->

检验state maintenance时，还应把转移规则与action分布分开：固定同一初态、合法规则和状态标签，让一组轨迹遵循常见策略，另一组逐步从合法actions均匀采样，再逐prefix检查整份状态而非只看平均field准确。[Chess-World-Model的受限对照](https://arxiv.org/html/2605.30100v1#S2)中，human-play近饱和仍伴random-legal明显失误，说明熟悉轨迹上的低误差不足以证明普遍规则更新；所有action token都见过也不代表其组合支持已覆盖。这里目标只含75项FEN-style字段、排除重复和棋所需完整历史，不是全部决策充分state，更不是感知、随机动力学或闭环控制能力。模型容量、precision与完整优化搜索仍需分账，game-level disjoint也不等stateprefix不重合。全部轨迹重放、训练/选点与OOD回归都付费；罕见规则、分布或state资格未验时保显式规则执行器、真实观察与unsupported状态，不由ID全过签发任意counterfactual rollout正确。<!-- source-family:SF-2026-ARXIV-2605-30100 -->

跨环境context还要与当前时刻的belief分开：前者可保存其他episode的action–observation转移，后者只估计当前不可直接观察的状态。固定权重预测器收到更多历史后，一条便宜路径是在预训练学过的有限环境中辨认当前分支，另一条则要从新环境的轨迹支持估计conditional transition；增加context长度并不自动把前者变成后者。[受限长context对照](https://arxiv.org/html/2509.22353v1)因此同时改变训练环境多样性与轨迹长度，比较已见、未见环境及不同context预算，而不由单个预测均分判定内部机制。离散有限状态、理想state估计与均匀独立覆盖下的两个误差上界，不证明有限网络实际选择哪条路径；更小上界也不保证实际误差更小，任意增加context都严格改善尤其不是部署保证。视觉latent与导航轨迹并不满足全部理想前提，地图可解码或预测PSNR较高也不等新环境动力学已识别，更不授reward、policy或规划安全。环境生成、oracle轨迹、codec、全部预训/微调与长context读取都计费，须保留局部反退和覆盖不足的状态；未见环境、稀疏action支持或长rollout失配时，保显式地图与simulator、较短预测和新观测校正，不让context容量替真实转移证据签字。

<!-- source-family:SF-2025-ARXIV-2509-22353 -->

训练特权还可以只用于生产可迁移的world-model表示，而不让学生继承teacher的动作或value。先以dense reward训练teacher，冻结其world model，再让学生用自己的观测与sparse reward学习新actor/value，同时将学生posterior的确定性/随机性状态及prior向teacher对齐；teacher仍需编码学生采集的新轨迹。这条[受限奖励特权分支](https://arxiv.org/html/2512.04279v1#S3)把表示监督与决策目标分开，不是复制一个依赖特权reward的policy，也不让较低latent距离认证所有任务充分信息。<!-- source-family:SF-2025-ARXIV-2512-04279 -->

特权来源、teacher/checkpoint、观测与动作接口、冻结/可更新组件和学生实际reward必须共同保存；dense teacher全程训练与持续前向、状态对齐、学生rollout和独立控制回归均计费，同更新次数不等同项目总预算。原对照限语义BEV与模拟器任务，有低未见成功率、碰撞反退以及同HER组合失败，不由相对倍率批准无特权传感、真实驾驶或通用稳定；印式与categoricallatent实作也不擅拼成唯一Gaussian配方。Teacher支持、latent兼容或学生目标失配时，保可信监督/原sparse训练、较弱对齐或旧policy与真实反馈，部署安全继续交给controller，不以特权只在训练期出现替闭环验收签字。

跨scenario适配还可以同时改变latent的职责与训练读出，而不只为原预测器增加context长度：让有限context与当前action生成一份条件状态，让当前history生成另一份动态状态，再以辅助状态共同重构观察，并用scenario的value监督约束表示。[MrCoM的受限分支](https://arxiv.org/html/2511.06252v1#S3)保留这几条不同输入路径，但给变量起名不使它们自动成为真实环境因素、校准不确定性或跨场景共同坐标。压低某份状态与观察的信息proxy，也可能丢掉reward或后续转移需要的信息；重构和value蒸馏各自通过仍不证明全部控制充分。训练context可读expert轨迹、迁移时又更新policy和worldmodel，就不是无特权的固定模型zero-shot；换state/action空间须另验映射，reward变化也不能只靠原转移误差界覆盖。应共同保存context来源/替换时钟、各latent输入与目标、critic/reward和实际更新组件，并在新旧scenario分别验真实return和状态支持。全部expert数据、context/多分支训练、真实与imagined rollout、适配和独立回归均付费；表示、目标或支持失配时，保单scenario/较弱context模型、显式短rollout和可信真实反馈，不由更低KL、几项误差或meta名称批准完整信息界、普遍迁移与净样本效率。

<!-- source-family:SF-2025-ARXIV-2511-06252 -->

决策表示也可以不先解码未来观察。为什么有时只要在同一组特征上换一个线性读出，就能完成一次 Bellman 更新？以有限状态为例，设状态与动作的特征是 `φ(s,a)`，预期即时奖励为 `r(s,a)=φ(s,a)ᵀw`，每个后继的概率 `P(s′|s,a)=φ(s,a)ᵀμ(s′)`。给定任意后续价值 `V`，一步备份就是 `φ(s,a)ᵀ[w+γ∑_{s′} μ(s′)V(s′)]`，换价值只换方括号里的系数。若两个动作在特征里已相同，预期即时奖励却不同，第一项假设就不成立。

实际训练可用带噪下一状态的对比目标提出这份feature，让价值更新消费它。[受限谱表示分支](https://arxiv.org/html/2512.15036v1)区分了模型信息与像素重构，不说明有限网络已精确覆盖该空间，更不把理想无限维结论直接交给实际TD3。部分可观测推广另需有限历史可解码条件，堆几帧本身不证明充分；负样本支持、特征维数、原/扰动转移、reward和critic更新应共同保存。原文印式中对比目标的符号/归一未闭，不在此补成已核执行recipe；有限多seed控制实验也不验证神经实现具备原条件性PAC保证。全部表示/对比训练、负样本、critic/actor、搜索与真实任务回归均计费；表示、历史充分性或预算不合时，保原TD特征、更完整状态与可信环境交互，不由线性读出、有限return或谱名称批准任意动力学已识别和深网普遍样本效率。<!-- source-family:SF-2025-ARXIV-2512-15036 -->

在线 MPC 还可把刚执行的 action chunk 与真实下一观测用于更新 latent predictor，再用更新模型重新规划，而不只让冻结预测器多读历史。[有限测试时适配](https://arxiv.org/html/2606.32026v1)每 episode 从同一预训练起点重置，只保有限 transition buffer，不是跨 episode 持续写回；一小步/stop-gradient 不证明抗坍塌或闭环稳定，预训练缺特征时只调 predictor 亦不足。三 seed/每设置50 episode 的规划收益与额外适配延迟、重规划次数分账，不能按“几乎可忽略”授普遍低成本。真实 transition 采集、buffer/梯度与新旧闭环回归均计费；shift 支持或净质量不足时，回原 predictor、更短 horizon 与真实观测校正，不让在线自监督升为控制安全。<!-- source-family:SF-2026-ARXIV-2606-32026 -->

诊断转移是否偏离已有模型，也不一定先求出归一化likelihood。若有前后两种候选动力学的代表性相邻状态对，可分别学习下一状态方向的conditional score；对下一状态求导会消去只依赖当前状态的归一化因子，再用score的半平方范数加divergence形成Hyvärinen分数，累计两模型的分数差。[受限Markov检测分支](https://arxiv.org/html/2511.03953v1#S5)还把每次增量截到有界区间，避免极端值主导统计量；它需要两套候选支持，不是只见正常数据就识别任意未知变化。Score matching依赖光滑、有限矩和边界项消失，有限网络的score误差又不控制其divergence误差，因此必须另验实际截断增量在前后人口中的漂移方向、幅度与依赖结构。截断有界不自动保正负漂移，遍历也不等uniform mixing；原文理论常数、重叠pair的转移写法与启发式浓度参数存在未闭差异，本处不采用其误报/延迟数值保证。两模型训练、导数求值、阈值/截断标定与长轨迹验证均付费，单次越阈也不是环境变化或控制安全证书。候选支持、实际漂移或混合条件不足时，保原模型/残差诊断、真实观察与重新标定，不由较低score MSE或一条模拟检测曲线批准动力学已识别或自动更新policy。

<!-- source-family:SF-2025-ARXIV-2511-03953 -->

预测器与 policy 一起修订时，可靠性判断只能覆盖已获得真实 feedback 的候选支持；数据不足应保留 Unknown，不能据低误差或无失败宣布可用。可先在预算内构建候选更新，分别比较各组件与当前版本，再在同一评价条件下验收组装后的 policy–predictor pair；单组件通过仍不保证二者兼容，pair 失败则保留整个旧 pair。更新数据、决定保留的 gate 数据与最终 held-out audit 须分开。[RSI-Anything 的受限代码/GUI 证据](https://arxiv.org/html/2610.13912v1)支持这条更新控制分支，不授任意 counterfactual 准确或递归持续增益；采集、重训、组件及 pair 回归都有费。支持、评价或预算不足时，固定 policy、原 predictor 与真实执行反馈继续合理。<!-- source-family:SF-2026-ARXIV-2610-13912 -->

现有证据给出了 environment、agent 与 joint channel 的形式化恒等式、support restriction 及有限 POMDP
示例；它澄清了 representation identity，却不是 learned world model 的开放世界经验性证明。工程上仍需用
action-conditioned outcome、counterfactual coverage 和 calibration 分别验证各 channel。

预测接口还可以区分“给定作用”和“希望发生的结果”。一条视频分支把直接力、目标力与相对质量分别编码为局部 Gaussian 通道，用配对 cause/outcome 与随机 mask 学习按条件补足另一部分；作用、目标条件和质量不应混成无类型控制向量。相对质量和力图是生成条件，非标定的米制物理参数，不证明完整动力学被辨识；目标视频看起来满足要求，也不等于存在安全且可执行的机器人动作。<!-- source-family:SF-2026-ARXIV-2601-05848 -->

[球体/多米诺等受限对照](https://arxiv.org/html/2601.05848v1)在冻结 Wan2.2 主干的 high-noise 分支上训练条件模块，使用3000对样本、4张A100 80GB与81帧/16fps。50次生成先筛22个有效样本，其中12个目标成功；54.55%是有效子人口成功率，按全部生成为24%，不能互换。视觉质量也可下降，有限种子、人审与相对质量关系不授通用动力学或闭环安全。配对、模块训练、筛选和生成付费；条件越出支持、响应不可信或需要真实执行时，应回 simulator/真实观察、短 horizon controller 与原有 predictor，不让条件生成签发物理状态。

从一条 policy 的轨迹难以辨识完整环境，与从强 policy oracle 恢复 transition 是不同命题。在有限、stationary、communicating 的环境中，若 goal 族能表达真实状态（POMDP 中包括隐藏 state），没有时间惩罚，并能从指定初态查询近优 policy 的 first action，可以构造二选 goal 的概率比较来辨识 transition。这里可用的信息来自足够丰富的 goal/initial-state queries，不是普通单任务 policy 已经在内部拥有世界模型；只有 observation、缺少真实状态表达与该 goal-query 接口的情形不继承该结论。它还支付 oracle 访问与近优误差控制成本；[有限可识别性结果](https://arxiv.org/html/2602.03146v1)的宽度二结论另限确定性规则，不能与 stochastic/partial 扩展混同。条件不成立时，仍需真实 transition、显式模型和已校准的 support-limited predictor。<!-- source-family:SF-2026-ARXIV-2602-03146 -->

采样出的动作不稳定，也不能单独证明模型没有地图。诊断至少分开 map 是否可解码、地图信息是否通过干预改变行为、当前 localization、合法移动与 goal direction。一个受限 Transformer 研究用 causal teleport 与连续位置干预拆这些对象，再将 affordance packing 约束局部合法性；packing 不能补齐位置真值或目标 compass。好地图被读出、模型知道自己在哪、并能持续按图行动，是不同成立条件。

有限 Taxi 分布外实验在更深更远位置、包括未训练位置 99 上暴露这些分离，连续正确位置输入只用于诊断，不是已部署传感器。模型大小与 map 可读性、采样行为之间的局部差异不形成“小模型普遍更好”的结论；受限 probe 与干预也不证明所有环境拥有同一坐标。位置/地图审计、行为干预与约束编码付费，localization 不可信时应回真实观测、显式地图和合法 action gate，不用可解码的 latent 自动认证导航。 [必要机制与反证](https://arxiv.org/html/2609.21748v1)。<!-- source-family:SF-2026-ARXIV-2609-21748 -->

即使只关心影响未来观测的方向，低 rank 也不等于一个固定、closed latent state。沿 factual Jacobian 链提取对 future response 有作用的局部 image，可把一次 intervention 放在这个子空间，再在后续状态重启分析；后续 factual 演化不继续注入同一 counterfactual 修正，因此相关子空间会移动。它描述局部线性干预的可达方向，不校准有限幅度响应，也不能把所有状态投进一个固定低维模型。

这种诊断增加 Jacobian、SVD、重启与未来观测成本。受限两对象 GRU 的 rank-four 结果与 LSTM 的 privileged counterfactual anchor rank-six 是不同设置；全幅干预的部分失败阻止把局部 rank 解释成任意幅度或任意 recurrent state 的缩维保证。子空间漂移、局部线性近似失效或未来响应无法核验时，应保留较完整 latent、缩小干预或回到真实观测；表示压缩、因果方向和响应大小仍需分别验收。 [必要机制与反证](https://arxiv.org/html/2609.21787v1)。<!-- source-family:SF-2026-ARXIV-2609-21787 -->

局部响应还可以沿action方向定量比较，而不只检查预测误差或latent rank：固定同一观测context及可复查的恢复状态，对一段动作施加声明的有限扰动，让模型与环境的结果进入同一输出表示，再比较有限差分的G=JᵀJ。若整段动作共用一个偏移，测到的只是这个共享子空间，不是所有动作序列的响应。[受限LeWM诊断](https://arxiv.org/html/2610.31716v1#S2)据此分开相对方向/谱形和绝对gain；按trace归一会去掉公共强度，condition number相近也不代表最敏感action方向相同。

Gram一致仍不能认证行动效果：J与−J具有同一Gram，却把结果推向相反方向；目标相关有符号响应和闭环成功须另验。扰动尺度、pose/pixel/embedding量尺、encoder与reset/replay版本都会改变诊断，重复一个尺度不能替跨尺度稳定或独立训练重复，后续放宽容差与失败重放也要保留。有限差分、模拟/渲染、编码、谱分解与真实控制回归均付费；可恢复性、度量或目标不合时保留原predictor、较短action rollout与新观测，不以较小几何差或更像isotropy批准训练目标、净规划收益或物理安全。
<!-- source-family:SF-2026-ARXIV-2610-31716 -->


预测未来的安全语义也要做 permission-matched 测量：固定 scene、goal 与 candidate action，只改变当前 permission，分别核未来描述是否保留授权条件、同一目标是否仍有合法路径，以及 Execute/Ask/Block 是否逐条件判对。[SafeWebWorld 的受限反证](https://arxiv.org/html/2610.40798v1)中，预测未来看似 plausible 与 gold 下不安全可以同时发生；从冻结 label scores 恢复一个较好 readout，也不代表模型已正确辨别这组授权反事实。分数朝预期方向移动和三条件全判对，必须分别报告。<!-- source-family:SF-2026-ARXIV-2610-40798 -->

该结果只来自构造的预测任务与有限人工核验，candidate 从未真正执行，ordinal risk 也不是真实事故概率；受限 matched triplets 的 exact 判别仍低，不能由 holdout 聚合分或有限零 false-safe 签发授权理解与执行安全。构造/人审、所有 score forward、校准/训练和逐条件审计均付费；permission、目标或未来真值支持不足时，保 Unknown、澄清与独立运行时 authorizer，不让 imagined future 或可恢复分数取得提交权。

观测异常时还可以先选择让哪些表示进入 world model：按各传感 posterior 相对动态 prior 的 KL 排序，沿逐步屏蔽的一条候选链提出低 surprise 状态；单传感分支则以重构差筛选，拒绝时暂沿 prior 续推。[受限 surprise 分支](https://arxiv.org/html/2512.01119v1#S4)是表示选择与缺观测延续，不是遍历所有子集或无偏拒绝采样；低 KL 只近旧先验，真实新障碍也可能高 surprise，删去它会强化旧错。重构阈值不识别全部噪声，接受后如何重接观察与 state reset 须另验，不能默补唯一安全 controller。候选/排序、保留传感支持、阈值与状态时钟须共同绑定；原冗余场景至少一传感未坏，单视频 proxy 不授机器人闭环能力。全部 dropout 训练、反复编码/候选求值、校准/额外去噪和真实新事件回归均计费；支持不足或长期盲推时应请求新观察/停止、保原 predictor 与可信 controller，不由 predictable、min surprise 或局部 cost ratio 批准真实安全。<!-- source-family:SF-2025-ARXIV-2512-01119 -->

World Model 的预测 channel 还必须声明信息如何到达各个 consumer。训练时的真值参数，部署时可能成为带偏差估计；另一条缺失 channel 也可能由历史状态与已执行动作重建。重建器没有消除依赖，而是把依赖移到它自身使用的 calibration、normalization 和动力学路径。应固定真实环境、policy/planner 与权重，分别扰动单个 consumer 和共享 source 的所有读取点，再比较预测响应及配对 closed-loop 结果；只降低某个局部误差不足以决定 repair 值得部署。

共享误差还可能被重建残差吸收，与下游 nominal model 偏差互相补偿；只修一条路径可能破坏原组合。[受限 quadrotor 研究](https://arxiv.org/html/2609.21155v1)中，抗不确定训练在孤立重建错误下更好，却在同源错误进入重建器与预测器时更差。瞬时可逆的残差恒等式只是补偿路径，不证明真实扰动被识别、长 horizon 精确抵消或所有误差符号同样成立。组合审计增加 shared-fault、nominal 和闭环试验成本；没有可靠配对或路径覆盖时，保留原组合并缩短预测 horizon、回到真实观测和保守 controller，不能凭 isolated benchmark 直接替换重建器。<!-- source-family:SF-2026-ARXIV-2609-21155 -->

即使已明确需要 alternative-action rollout，也不必强迫同一个 latent 同时负责目标比较和未来预测。规划器只需把某些状态坐标与 goal image 比较；同一坐标却可能丢掉速度、接触历史等决定下一步响应的信息。受限的分解让 typed configuration 进入 terminal goal cost，让 history-dependent dynamics fiber 只补足 transition prediction，两者一起由 action-conditioned model 更新。这样 goal score 的语义更清楚，代价是 grounder、fiber 和 action schema 的版本必须共同绑定；若配置遗漏影响后果的变量，漂亮的目标距离仍会指向错误计划。

一条离线轨迹在某个访问时刻只记录了实际采取的那一串动作，CEM 等搜索器却会比较多条未执行分支。若能在训练环境的同一**公开 reset interface** 状态上执行不同 action，再将 branch outcome 用于 transition 监督，就能为被搜索的 action support 增加反事实证据；这不等于完整 simulator memory 被恢复，也不保证真实机器人能复现同一 reset。该路线在所测 TwoRoom、Reacher、Cube 有受限收益，持续接触的 Push-T 反而落后比较基线。需要密集接触或无法做可靠 common reset 时，旧的较完整 simulator、短 horizon 真实观测重规划与保守 action gate 仍不可替代。<!-- source-family:SF-2026-ARXIV-2609-22816 -->

同一initial world下分别生成不同action的未来，是增加反事实支持的合理起点；各branch单独看起来可行，却可能分别需要不同摩擦或质量才能解释。可让action–outcome interpreter为每条branch输出mechanism分布，再用去掉重复initial prior的共同支持信号耦合训练或sampling，而不强迫不同动作生成相同视频、也不强迫信息少的branch具有同样尖锐后验。无信息branch应不增加证据；learned latent mechanism与真实物理参数仍是不同对象，只有真实Bayesian/conditional-independence条件才授evidence-ratio解释。

[受限多干预检验](https://arxiv.org/html/2609.30946v1)同时报告各branch独立物理fit、共享一个参数组的fit及两者gap：gap小但两种fit都差不能认证一致世界。训练时冻结interpreter不禁止梯度通过输入回生成器；sampling的局部guidance又可detach velocity，不能混作全backbone导数。共享score会继承模型族/状态提取偏差，branch增多或guidance过强可退步；多branch、importance估计与每步解释器增加时间和内存，有限重建simulator与tied-min恢复不证明唯一真实物理识别或控制安全。共同机制无支持、score漂移或预算不足时保留独立预测、原sampling，并用真实观测/可靠simulator及短horizon闭环验收，而非让自洽分数提交物理状态。<!-- source-family:SF-2026-ARXIV-2609-30946 -->

如果无法取得同状态的多 action outcome，仍可在事实转移监督之外给**模型自己生成的**下一 latent 加 action-recovery 约束：residual predictor 保留小变化，逆动力学或归一化恢复头检查从当前与预测状态能否辨别拟执行的 action；部署时丢掉辅助头，MPC 继续比较候选。它提供 action discrimination 的训练代理，而不需要另建在线 planner，却不能证明未观察分支的物理结果已被校准。验收应同时看被 CEM 保留的 elite 在环境中的 regret、闭环任务结果和 factual error，而不能只看恢复损失。恢复头可能编码动作标识却仍预测错结果；权重和模型家族变化时，必须回退多分支 simulator/真实观察或保守重规划。作者的 Cube 消融中 residual 结构本身贡献很大，完整损失未必优于 residual+单一恢复项；五个仿真环境、单站点 Franka 的受限结果不能外推真实物理安全。<!-- source-family:SF-2026-ARXIV-2609-30264 -->

若要约束 representation 本身对动作的敏感度，逆头也可只读取相邻真实观测 embedding 之差，重建已执行 action，而不把两个 endpoint 拼接后让 decoder 走静态 shortcut。[受限差分分支](https://arxiv.org/html/2606.31232v1)将 latent forward prediction 同该逆目标联合，collapse 会损动作信息，却不保证所有物理状态/动作可辨或真实因果动力学。四连续环境、ViT-Tiny/六层 predictor/另三层 decoder 中 lambda 过小近塌、过大损规划；无 pixel 重建不等无监督/无成本。完整预训、逆头/权重搜索及真实闭环和 rollout 回归均计费；动作多解、支持或质量失配时，保留较完整表示、endpoint baseline、可信真实 transition，不由分离图认证长 rollout 安全。<!-- source-family:SF-2026-ARXIV-2606-31232 -->

无动作标签的视频又少了一层可核监督：可以先从相邻特征之差推断一个低维 latent action，再让 conditional predictor 预测正反向后继，并以 EMA target 和方差/协方差约束防止表示坍塌。这里的逆头不再恢复已执行的真实 command，而是在学习一份足以帮助预测的隐变量；差分输入仍含未来信息，双向一致也不保证物理可逆或动作唯一可识别。<!-- source-family:SF-2025-ARXIV-2512-00074 -->

[AFRO 的受限点云对照](https://arxiv.org/html/2512.00074v1#S4)支持把动态预训练表示交给冻结 encoder 下的动作学习，不能由更好 latent 重构、特征图或组件均值下降认定已消除所有 shortcut。固定视角、任务内预训练和选取高分 checkpoint 限制了外推；真实动作仍需机器人示教和独立闭环验收。视频/点云制备、双向预测与防坍塌训练、policy 适配和全部实体回归均付费；多解动作、表征支持或训练稳定性失配时，保留真实 action 监督、较完整观察与原表示，不把 action-free 预训练误写成无监督的因果动力学。

进入因果识别之前，还可先把离线表示的预测支持验得更具体：固定同期state、action相关target与episode划分，让latent路线不只胜过state-only，也胜过由validation选出的进度等非动作线索路线，并用同一probe家族在持出数据比较。[LASR的受限反例](https://arxiv.org/html/2611.17775v1#S3)中，有些latent虽改善state-only预测，却未胜过更强的非动作参照；正prediction gain因此不能独自批准“含动作信息”。应保每target/fold的支持，平均比率较好仍可藏最弱cell失败；有限probe、控制池和所选轨迹人口又不等完整Bayes信息或真实可执行动作。只读latent的确定性adapter不能创造新信息，即便它让原信息更易被受限读出器使用。审计标签、表示抽取、所有reference/probe选择与训练、adapter和独立环境回归均付费；同状态teacher-forced一步replay只是局部行为关联，不替代自主多步和native-policy闭环。Action支持、参照或真实效果不齐时，保真实action标签、较完整表示、已验controller与短horizon重观察，不由一个低分或预测图更像批准因果身份、全任务控制和物理安全。<!-- source-family:SF-2026-ARXIV-2611-17775 -->

若要进一步把 action-relevant latent 与 nuisance 分开，稀疏读取还需要可识别性条件，不能从预测准确或选中少量 token 直接推出。一个受限分析在同一 noise 的 pathwise coupling、可逆观测映射、充分支持、action Jacobian 行张成条件、固定混合支持不抵消及估计支持不超过真实支持时，才约束 action-relevant block 不混入 nuisance；只有观察分布相同或一般线性头，不满足这些前提。<!-- source-family:SF-2026-ARXIV-2610-42096 -->

[CausalWAM 的必要机制与反侧](https://arxiv.org/html/2610.42096v1#S3)将条件识别与实际 router 实验分开：soft top-k/mass surrogate 不等 hard Jacobian 支持，默认 dense visual→action 路径仍活跃，synthetic probe 也未验证全部理论条件。模型/路由联合改变、部分任务选择消融及有限真实试验，只支持该训练接口的局部证据。支持诊断、路由损失、模型训练和闭环比较均付费；条件、分布或质量未成立时，保留较完整状态、原预测器与真实 action-outcome 验证，不由稀疏名字批准因果识别或物理控制安全。

上述恢复头约束的是已有预测；当新的物理交互很贵时，还需要决定**先去哪一处取真值**。直接按当前 World Model 的 uncertainty 选择样本，在熟悉区域容易校准，在最缺 action 数据的区域却也可能最不可信。一条条件分支先用无 action 视频提出仍在可见环境分布中的候选后继状态，再用只读 action-relevant 状态坐标的稀疏逆动力学推测可达动作，最后让前向模型按该动作预测结果；候选状态与预测结果的差异用于排序下一次环境交互。这样把“状态看起来可能出现”和“由这个动作能否到达”分开，并让真实环境回传而非模型自洽承担新 transition 的监督。它补的是探索数据的 admission，不等于上段的训练期 action-recovery loss，也不把视频先验升级为物理 simulator。<!-- source-family:SF-2026-ARXIV-2604-01985 -->

这种反向提出目标、再正向核对的顺序，在 action 可由较小的状态子集辨别、该子集跨新场景仍在训练支持内、且无动作视频覆盖较广状态时，可能比从不可靠的前向预测出发更容易找到有信息量的交互。代价是视频 prior、逆模型和前向模型三次推断，以及三者共享错误造成的虚假一致；动作别名、接触导致的反作用或新场景改变 action-relevant 子集时，稀疏验证器也会失效。不能只凭循环差异低就提交想象状态或物理动作：还要在真实环境上验收选样后的预测误差与闭环策略结果。无动作视频不覆盖目标域、逆动作不可识别或交互不可安全试验时，旧的受控多分支 simulator、保守探索与短 horizon 真实观测仍更合适。现有九项 MiniGrid、RoboMimic 与 ManiSkill 任务只是这条采样分支的受限证据，不证明开放世界自验证或真实机器人安全。<!-- source-family:SF-2026-ARXIV-2604-01985 -->

当探索预算有限、每次交互后都会更新预测模型时，还可以让另一条在线 critic 学习“同一样本更新后仍会剩下多少误差”，用当前预测误差与该基线的差来排序取样，而不是把最惊讶的区域直接当作最有学习价值的区域。这条分支把取样信号的估计交给 critic，把真实 transition 的监督仍交给环境：在所选损失和训练配方下，持续随机的观测可能误差很高，却不应因不能稳定降低的部分反复占据探索预算。它提供的是可学习进展的代理，不是已知的不可约噪声下界，更不是 planner 的真实 return；更新是否值得 promote，仍由后文的 update/hold 反事实效用合同验收。

在线基线需要额外训练、历史样本和归一化状态，同样本更新后的评价也可能乐观；critic 与预测器共享偏差、环境噪声变化或尚未访问区域，都可能让差值失真。作者的受限格子环境以确定与随机像素混合观察比较 neural critic、tabular baseline 和随机探索，支持这条噪声环境采样分支，不证明高维真实控制或任意误差指标下的最优探索。基线不稳定、交互不能安全试验或新区域缺少支持时，应保留 count/random 混合与保守探索，再用实际预测改进和闭环结果验收，不能把代理分数升级成动作执行权。<!-- source-family:SF-2026-ARXIV-2604-18701 -->

若已有少量示教，还可以用示教上的访问匹配计数定位当前能力前沿，采样其附近目标；goal-conditioned policy 负责从声明的示教初态尝试到达目标，达到目标或耗尽该阶段步数后由行为克隆的 explorer 延伸真实交互，把这些 transition 写入 World Model 的 replay，再由模型内 imagined rollout 训练目标策略。这条分支把“去哪采集”和“用什么分布训练预测”连起来，而不是只给已有 rollout 换课程顺序；示教附近的匹配距离与计数却仍是支持域代理，不证明完整轨迹分布接近示教。[受限模拟方法与反侧](https://arxiv.org/html/2601.08731v1)的模型误差界另依赖 BC occupancy 距离、BC 分布上的预测误差与 imagined 轨迹距离，不能用访问阈值或最终成功率替它们认证，也不能把示教初态 reset 外推为任意内部状态重置。

该分支仍支付示教匹配、BC、goal predictor 和真实环境交互费用，图像距离计算随交互步数及示教长度增长；局部噪声或失败示教实验不证明所有数据质量都无关，失败轨迹实验仍保留成功标签及成功示教的目标训练。距离代理、初态重置或示教支持失配时，应限制模型内训练的 rollout，补真实 replay，保留普通 count/random 混合与保守采集，而非把 imagined 成功当作新域真值或部署 shield。<!-- source-family:SF-2026-ARXIV-2601-08731 -->

预测误差还取决于 latent 的距离如何组织未来分支。可在已有视觉 encoder 上加入 Euclidean→Poincaré 映射，让 action-conditioned predictor 在曲率可调的空间拟合下一状态，并另用多步 rollout 约束检验长程漂移；这改变的是预测坐标与训练目标，不是给真实环境建立了已知的树或 geodesic。[GeoWorld 的受限 SFT/rollout 对照](https://arxiv.org/html/2602.23058v1)在视频动作序列中显示两者可分别改善长 horizon，但原文三角差的正部按所写距离恒为零，不能采用其 geodesic 正则公式或“几何保证消除累积误差”的结论。曲率、映射、额外微调与 rollout 训练均计费，离线规划分数不证明机器人闭环安全；前提、实现或新域质量不可核时，保留 Euclidean latent、普通 rollout loss、短 horizon 重规划与真实反馈，不能因坐标更有层次就提交动作。<!-- source-family:SF-2026-ARXIV-2602-23058 -->

同一边界也解释了为什么面向实时 steering 的 World Model 不必总生成完整画面。若决策只需在执行前淘汰明显危险
的 action proposal，可以从当前 policy latent 与 planned action 蒸馏一个较小的 language-outcome predictor，
先描述决策相关后果，再用该描述或 latent score 做 rejection sampling：

```text
policy latent + candidate action
→ compressed, decision-relevant outcome proposal
→ risk / utility screening
→ accepted action enters controller
→ real observation remains transition authority
```

这是一条 support-restricted prediction branch，不是完整 environment simulator。它以低延迟换掉 pixels、contact、
geometry 和部分不可语言化状态，因此 language description 只能提出风险证据，不能拥有物理安全 commit。Predictor
identity 必须绑定 policy、action schema、distillation data、语言/latent representation 与 rejection threshold；policy
更新或动作越出 support 时需要拒绝、重验或回退高保真 simulator。窄动作空间、低频风险筛选可以使用该压缩分支；
接触密集、分布外 action 或需要反事实规划时，视觉/物理 World Model 与真实 observation 仍不可替代。事件时实验
只支持所测 policy/task 的 failure prevention 和 latency，不证明语言摘要保存了全部安全变量。
<!-- source-family:SF-2026-ARXIV-2603-23149 -->

### 时间单位与消费位置也是预测契约

假如一次模型调用覆盖四步，比较八步动作就只需递推两次。但只预测每块末态，第一步碰到杯沿又弹开、第四步回到原位的分支，可能和从未接触的分支交出相同末态。此时要判断碰撞，必须保留块内事件或在该块的代价里记录它；控制器多久能打断也需另算。

预测器自身的时间步还可以是一整段action chunk，而不只让controller连续执行多步：由当前state与chunk预测末state及chunk reward，再用多个chunk的value expansion减少递归模型应用。[MAC的受限分支](https://arxiv.org/html/2512.08108v1#S3)交换的是bootstrap bias、局部模型误差和调用数，不能把较长模型步等同更安全的控制horizon；从BC提出有限候选后选best也不是精确rejection sampler或所有state都在数据支持内。

较长chunk会退步，未闭合的Eq7不补通用误差界或完整算法保证。应共同绑定chunk长度/边界、transition/reward/value、数据支持与候选选择，并核全部flow、模型训练、value、搜索和真实rollout费用；减少模型递归次数不等净训练更快。支持或误差失配时，保single-step/短chunk、可信行为policy与真实反馈，不由较高return批准长程预测正确或任意离线控制。<!-- source-family:SF-2025-ARXIV-2512-08108 -->

跨人类与机器人训练时，action channel还可以先约定一份可比较的几何载体，而不假定各本体joint向量同义：以同一旧camera frame中的两手keypoint跨帧差，加上camera平移/转角，机器人再由FK或声明的dummy hand映射到该接口。冻结视觉patchencoder，以这些动作条件回归未来features，并另预测局部腕/指尖heatmap；[DexWM的受限分支](https://arxiv.org/html/2512.13644v1#S3)把通用embedding预测与局部手质量分开，展示decoder不参与物理验真。共同坐标不使human hand成为robot控制，单图latent也不保证Markov充分；应绑定手点/相机frame与时钟、FK/dummy映射、history支持、双预测目标与goalcost。CEM在robot候选上FK再rollout只是计划proposal，真实两步openloop不冒每步反馈MPC；遥操dummy初始化也不能被“无真实微调”抹去。模拟接触一秒/距离阈值不等提起搬运或真实安全，局部手指标变好仍可伴embedding误差更差。全部人/robot数据与keypoint、encoder/双目标训练适配、每轮CEM全部候选/多步预测、初始化及低层执行/独立目标接触回归均费；映射、状态或目标支持不足时，保目标本体示范、较短预测与真实重观测/可信controller，不由确定性回归、共享动作或小样本握持批准真物理、零示范与普遍dexterity。<!-- source-family:SF-2025-ARXIV-2512-13644 -->

生成环境也可反向开始：固定已有motion或reward及其文字说明，把它当作待解释的effect，先提出多个可能事件、实体与属性，再将可支持的路径转成状态检查/FSM，让显式simulator求出能运行的配置。[受限inverse-design分支](https://arxiv.org/html/2511.04769v1#S2)扩大的是同一行为可出现的情境，不是从真实轨迹识别唯一cause；LLM选边只给plausibility，solver满足的是已翻译约束，二者都不认证真实意图和物理因果。Asset不支持的动态会被简化或舍弃，过严时序也会让本可运行叙事变成不可满足；应保原行为/图提案、asset能力、符号翻译与实际sim结果的对应。全部扩图、拒采、求解、手工转换与policy/真实闭环回归均计费，较高文字多样性、合成碰撞率或更低VLM分数不能代安全和sim-to-real验收。约束、物理支持或净覆盖不合时，保专家场景、可信simulator与原行为验证，不让可生成叙事自授环境事实。<!-- source-family:SF-2025-ARXIV-2511-04769 -->

同一action-conditioned未来还可以同时交付RGB、depth与本体mask，而不让policy分别消费彼此未对齐的预测：保留模态专用输入/输出层，用共享条件tokenizer压缩当前上下文与未来动态，再让action-slot条件下的AR模型生成各模态状态。[iMoWM的有限分支](https://arxiv.org/html/2510.09036v1)将这些rollout用于policy训练或imagined replay，改变的是预测输出及其消费者，不使共同生成的depth/mask成为独立真实观测；外部teacher产生的模态误差也会进入训练。有限模态消融和实机子任务有反退，共享表示不保证每项都更好，子任务成功数不能合成完整长程成功率。Tokenizer/teacher、action与模态布局、训练/预测horizon及policy版本须共同保存，所有标注/预测器、编码训练、rollout、policy更新和真实闭环回归均计费；较少tokens或单卡生成时间不授完整服务倍率。几何、模态一致性或动作支持失配时，保原RGB/独立传感器、真实示教与较短rollout，不由更逼真画面批准物理状态、可执行action或sim-to-real安全。

<!-- source-family:SF-2025-ARXIV-2510-09036 -->

没有可校准action输入时，也可以先把对象的辅助运动/几何表示纳入未来预测，而不把RGB外观分数当作全部能力。一条[受限视频分支](https://arxiv.org/html/2511.16484v1#S3)以实例mask同时分解RGB、depth和point-flow，将通道联合送入class-specific VQ codec，再由时空/跨实例Transformer预测未来code并联合解码；point-flow由跟踪坐标的相邻差与visibility栅格化，depth来自模拟或外部估计器。辅助模态因而同时占编码容量、重构目标与未来输出，不是免费旁观测，也不是用视频自动识别了物理action transition。应共同保存实例/类别与mask、tracker/深度producer、时间截止、codec/codebook、未来horizon与输出读口；来自RGB的派生特征仍携带额外预训先验。

该设计的遮挡收益仍受具体consumer限制：原文未唯一说明test预处理只读history还是整clip、完全遮挡时mask与不可见点怎样保留，不补成已证无未来信息或完整遮挡恢复recipe。另训mask predictor从同codec读位置，再作归一pixel集合的OT，只是派生运动评价；印式距离与squared-Wasserstein名称、空mask/实例关联未齐，不作为真实轨迹oracle。有限Kubric/KITTI对照中，motion代理改善可伴像素质量与codec重构退步，多加模态并不单调，不能把全部差额归temporal模型或推广物理预测。SAM2/跟踪/深度、实例制备、joint codec和预测器、mask evaluator/OT及独立像素/运动回归全计费，单3090/近参数不授全预训同预算、服务净速或安全。时序支持、遮挡关联或质量费用不合时，保原RGB/较窄辅助通道、可信实例与短horizon真实反馈；严格causal/遮挡保证和metric recipe留待一致原始说明，不由可见生成图取得世界事实或控制权。
<!-- source-family:SF-2025-ARXIV-2511-16484 -->

不具备可校准 action channel 的视频生成器，仍可作为训练材料的候选来源，而不是直接作为在线规划器。一条分支先从生成的未来视频恢复带 pose/depth 的 semantic-spatial map，将目标与障碍转为统一平面下的规划输入，再由显式 planner 产生伪路径，监督只读取部署观测的 trajectory student。[WorldMAP 的受限方法](https://arxiv.org/html/2604.07957v1)改变的是想象的消费位置：生成误差先进入重建、grounding 和伪监督，部署不必运行整条 teacher 链；这不使 map 或路径成为真实环境证据。GT+pseudo 优于 pseudo-only、2D projected trajectory 误差不认证实体导航或安全，未知区 blocked 与 margin 也只是保守建模。Video、重建、地图/规划、筛选和学生训练都计费；几何或标签不可校准、任务变化或闭环质量退步时，保留真实示教/地图、原规划器与短 horizon 实际反馈，不让生成流畅补齐 action-conditioned contract。<!-- source-family:SF-2026-ARXIV-2604-07957 -->

想象也可以保留在每次在线决策中，但只给既有 planner 增加一项候选分数：对每条候选控制序列生成 action/pose 条件的短未来，将语言相关性、可通行性与障碍线索投到同一局部坐标网格，再沿候选路径采样这份值图，与 planner 的原分数融合；最后仍只执行所选轨迹的首步并重新观测。它不同于把生成地图制成离线伪监督，也不是让视频生成器直接取得动作权。<!-- source-family:SF-2025-ARXIV-2512-00041 -->

[VISTAv2 的有限室内模拟](https://arxiv.org/html/2512.00041v1#S3)中，路径效率改善仍伴 test success 与终点误差退步；反光、单目深度和 pose 错误会把虚假通路投成高值，按 rollout variance 设 gate 也不能认证可达。训练、每候选生成/解码、空间投影、融合权重校准与规划全部计费，平均效率不替真实控制 deadline。想象、几何或净预算失配时，关闭想象项、保留原 planner 与短视野真实反馈，再由独立 controller 验收执行，不让高值图继承环境事实或物理安全。

未来生成还可以只在训练中塑造动作模型的共享状态，而不在每次决策先rollout视频：以未来视觉token预测或latent diffusion作辅助目标，再由action expert读取与大backbone共同交互的状态，部署绕过视觉生成头。[受限训练期未来分支](https://arxiv.org/html/2510.12796v1#S3)区分预测监督与运行时规划，不把移除生成头叫作免跑主干或稀疏expert。视觉/动作目标、冻结集合、上下文和动作query/AR/flow消费者须共同保存；模态数变化、action-only/vision-only的局部对照不证明唯一迁移原因，排名随训练人口变化也不是纯数据规模定律。未来保真与动作结果须分验，best-of与单样本、不同传感输入和延迟点不能合成一个实时SLO。全预训/辅助生成、action训练和真实闭环回归均付费；未来支持、动作或净时限失配时保action-only/原policy、真实观测与独立controller，不由更好辅助预测批准真实未来、在线imagined planning或实路安全。

<!-- source-family:SF-2025-ARXIV-2510-12796 -->

预测状态也可以先成为可校正的训练标签，而不是部署时另跑一个外部模拟器：让agent自交互收集带当前/下一状态描述的trajectory，再用环境ground-truth替换这些描述中的状态，先监督适配内部表示，随后才用环境回报更新policy。[SPA首版的受限分支](https://arxiv.org/html/2510.15047v1#S3)改变的是监督来源与训练次序，不是让同模型的belief证明环境真实；部署没有独立world-model模块，也不等于内部状态已具可校准的反事实动力学。格式相同而坐标随机的对照会退化，更多SFT epoch亦是额外预算，不能用相同RL步数批准同总费用。环境状态权限、描述schema、筛选人口、SFT checkpoint与RL版本须共同保存，全部交互、状态校正、训练和独立闭环回归都计费；状态标签、随机性或格式支持失配时，保真实观测、短horizon反馈与原policy，不由更高游戏成功率签发真实物理状态或控制安全。

<!-- source-family:SF-2025-ARXIV-2510-15047 -->

未来监督也可以来自已保存轨迹的后续，而不先由环境提供完整状态：将同一轨迹suffix概括成未来milestones和成功估计，作为给定当前history的预测目标，再分别训练如何按约定格式输出、如何按实际执行后果修正它。这里未来suffix是训练期可见材料，部署生成的未来只是预测；teacher给的初始成功率也是启发式标签，而非真实action价值。[受限语言Agent分支](https://arxiv.org/html/2606.27483v1#S3)将预测数据、格式与执行回报拆开，支持“会写look-ahead不等于预测已grounded”的局部检查，不证明SFT/RL普遍不能学习新能力或三阶段对所有模型必要。预测milestones可按真实后续匹配，生成的成功估计可受终局return的Brier目标约束，再参与policy的step反馈；但这是同policy后续的校准尝试，不是各反事实action的Q真值，也不由loss形式取得防reward-hacking资格。有限2B搜索/数学对照仍有普通RL退步、子任务反侧和小幅grounding消融，未来摘要、teacher制备、增加的token、全部阶段训练与独立执行回归均付费。预测、标签或净收益未验时，保outcome-only policy、原格式与更密真实反馈，不让自产confidence自动批准计划或执行。<!-- source-family:SF-2026-ARXIV-2606-27483 -->

Agent的环境文本轨迹还可同时提供两种辅助监督：给定当前观察与动作预测下一观察，再由两次观察预测中间动作，与原policy reward共同更新，并逐步降低辅助权重。[受限EnvRL分支](https://arxiv.org/html/2606.17680v1#S3)复用当前rollout不等额外计算为零，训练信号也不是部署时已校准的规划器。文本观察可能部分可见或泄漏动作，两状态间的逆动作还可多解，token CE下降与更短成功轨迹不能证明唯一因果动力学、Markov充分性或真实反事实。应保存rollout/policy、观察/action schema、SP/ID目标及权重日程，分别验预测、actor结果与支持外迁移。强辅助权重/早期滞后与局部退步保留，cosine schedule的光滑也不构成收敛证明；成功人口的turn/字符少不等全请求token或墙时低。全部rollout、双目标前向/梯度、调权和独立新环境回归均付费；可见性、逆目标或净质量失配时，保原outcome-only、固定较弱辅助与真实反馈，不由无额外环境采样批准免费世界模型、在线规划或执行安全。<!-- source-family:SF-2026-ARXIV-2606-17680 -->

## 环境载体：显式模拟、重建与可执行假设

闭环需要一份能推进候选状态的环境载体，但它不一定是纯神经网络。下面先比较显式物理、数据驱动近似与重建场景，再引入可执行程序；关键区别始终是哪些状态已声明、哪些只是待证假设，以及谁裁决下一次真实交互。

先看同一只杯子的三个用途。换个视角拍摄，能查到杯面外观就可能够用；要判断夹爪会不会穿过杯壁，碰撞体的尺度与位置就不能靠外观代替；要估计推完还能滑多远，还得知道运动和接触参数。后两种方案即使共用一个网格，也要分别用已知接触位置和受控推力下的运动校准。若杯子还静止，换一组摩擦系数也能渲染出同一张图；再多生成几个视角仍分不出哪组系数正确。

显式simulator还可承担数据工厂，而把快速预测交给另训模型：先从短视频粗到细校准物性，再按语义part的相似关系对物性作相关扰动，生成交互数据训练GNN，最后用真实轨迹在冻结GNN上细调物性。[PhysWorld的受限路径](https://arxiv.org/html/2510.21447v1#S3)避免把每个粒子的随机扰动都当独立，却不证明语义part等于真实材料或参数已唯一辨识。截断仿真梯度、少量真实帧和合成分布均会影响迁移，快速GNN也不继承MPM全部守恒与接触资格；无GT新动作的画面平滑分数不是真实动力学。重建、校准、相关采样、全部仿真与GNN训练和真实闭环回归都付费。物性/接触或长rollout失配时，保可信显式模型、更短预测和真实反馈，不由数据工厂或实时预测名称批准物理安全。

<!-- source-family:SF-2025-ARXIV-2510-21447 -->

不另训快速dynamics时，也可让VLM直接消费显式simulator的rollout来改动作候选：由RGB-D、分割与补全的mesh/particles建立场景，先猜物性，再反复提出、渲染和评价动作。[SIMPACT](https://arxiv.org/html/2512.05955v1#S3)改变的是候选搜索与模拟证据交接，不使单视角补全或VLM物性取得真实状态资格。五任务各十次的有限实机结果当前仅open-loop，模拟通过不等重观测MPC或执行安全；Gaussian sampler消融的候选预算与其他法不同，不能把全部差额归优化器。应保存重建/pose/物性、候选及渲染、VLM verdict和真实动作结果，计所有失败rollout、模型调用与实体验收；预算耗尽的返回候选不等成功证。遮挡、物性或sim2real支持失配时保新观察、可信显式模型/短horizon和保守执行，不由逼真渲染或自判成功批准真实物理和闭环可靠。
<!-- source-family:SF-2025-ARXIV-2512-05955 -->

数据工厂也可先从现有policy在真实日志中的失败处建立，而不等待被动收集更多平均场景。对碰撞或离路的seed，一条[受限驾驶分支](https://arxiv.org/html/2606.19836v1#S3)把日志重建为可按ego/他车pose渲染的场景，另由行为模型在历史和goal条件下提出交通轨迹，再将反事实rollout交给后训练消费者。重建器负责观测如何随pose变化，行为模型负责哪些主体怎样变化，两者不因共享同一日志就共同获得物理真值；端点扰动、intent改写及初态/路域校验也不证明未来互动可实现。训练还须分开固定回放与可响应rollout：受测合成replay提高无碰撞SR却降低progress和common质量，加入行为扩增后SR/PDMS更好但progress又不及无该模型，不能只看binary success。日志挖掘、场景重建/资产、生成与失败校验、后训练及真实common/rare回归全付费；本文闭环他车采用IDM，路测仅约200km/三次，数据10倍比较来自外推而非已运行的等费训练，多轮后训练还可能失稳。未记录的新失败类型、偏离日志的渲染或行为支持失配时，保真实日志、可信显式simulator/短rollout和独立controller，不由可探索的长尾场景或一次SR改善批准道路安全与持续自改善。
<!-- source-family:SF-2026-ARXIV-2606-19836 -->

行为producer内部还可先在每个instance的局部frame编码，再把相对query的pose与route indicator交给后续聚合，使静态map表示跨步复用、动态agent仍逐步更新。[受限交通行为模型](https://arxiv.org/html/2512.05812v1#S3)不免pairwise context和Perceiver费用，也不让全部表示成为永久cache；map、encoder或坐标变更须失效。其AIRL按epoch移动平均reward到target，还会改变有限可终止episode的survival incentive，不是保持全部最优policy的免费常数。两dataset按location内recording划分、六seed只给相应仿真结果，跨dataset及VRU/小模型仍退，reward目标过高也损realism；A100单network forward不等完整sim或驾驶SLO。训练/判别器/PPO rollout、静态编码驻留与query交互全费，坐标、支持或净质量失配时保重编码、原reward与可信显式行为/独立闭环回归，不由局部frame和更快forward批准真实交通安全与无损复用。
<!-- source-family:SF-2025-ARXIV-2512-05812 -->

显式物理模型的辨识成本还可分成每个对象的粗校准与跨对象复用的细化：先从观测轨迹拟合spring graph及全局参数，再让共享codebook按当前形变、伸缩方向与图特征预测局部log-stiffness修正，而非对每根spring重新做测试期梯度优化。[受限的可变形模型分支](https://arxiv.org/html/2606.16202v1#S3)仍需当前对象的粗拟合、接触与几何恢复，学习到的是所设模拟器下的可用先验，不是唯一真实材料参数。训练时的逐对象辅助残差不应当作已迁移的共享状态，时域持出与新对象持出也须分开；可渲染、未来轨迹误差和真实执行结果不是同一验收。重建/补全、全部粗优化候选、先验训练、仿真与规划回归均付费，后校准细化更快不等整条流程实时；接触、材质或观测支持不足时，保逐对象细化、可信simulator与短horizon真实反馈，不由开放loop样例或预测终态距离批准物理安全。

<!-- source-family:SF-2026-ARXIV-2606-16202 -->

若显式spring拓扑还未给出，也可先从观测形变学习较低维的可操纵状态：由静止几何生成handle权重，用handle变换重建观测，再学习各向异性能量来约束这些自由度。[GDGen的受限分支](https://arxiv.org/html/2510.15041v1#S4)同时学习表示与近似动力学，不是只拟合一个固定simulator的参数残差；只有降低观测能量会退化到零stiffness，须另加stiffness倒数正则，并用扰动handle形成高能量negative约束，而这些正则也不证明真实材料可辨识或形变基严格正交。Handle可驱动渲染不等接触已正确，碰撞仍需外加处理，布料/毛发也不在其支持内。几何/轨迹恢复、基与能量训练、全部交互求解及独立未来轨迹/接触回归都计费；短预测或视觉拟合不足以签发长期物理控制。观测、形变族或接触支持不合时，保留已校准显式模型、逐对象辨识与真实反馈，不让低维可编辑性替真实动力学验收。

<!-- source-family:SF-2025-ARXIV-2510-15041 -->

静态环境表示也可以先由真实 RGB/depth/pose 同步形成对象 anchor，再把语言标签、度量与 typed 关系分开交给检索和测量消费者；多条深度 ray 的聚合不同于直接让语言模型猜距离。[Words into World 的受限分支](https://arxiv.org/html/2512.00294v1#S3)据此把感知与图查询接合，却没有把单帧图变成可预测动力学。图里混合几何和语言分数后选关系，不是硬几何 rejection；边存在、可解析或高分也不认证真实因果、可达与对象身份。<!-- source-family:SF-2025-ARXIV-2512-00294 -->

跳过重新感知还需要新鲜度和支持资格，clarification 与 cache 路由只是提案，旧 anchor 不能批准移动对象/跨会话身份。原单帧评价不验完整动态 history，端到端 median 4.74 秒也与 subsecond 概括冲突，不授实时 SLO。同步/标定、检测/网络、ray/graph/cache和全部查询/重验都计费；遮挡、状态或时间支持不足时，刷新真实观察、保原传感数据和人工澄清，不由 typed worldmodel、关系高分或较短工具路径批准持久世界事实与物理操作。

对象anchor的语义也不必过早压成一个类别：prior可保多视点观察到的候选label频率，当前query保多label分数，再以语义重叠与邻接几何提出对象对应，最后交位姿solver检验。[受限语义图匹配分支](https://arxiv.org/html/2512.03522v1#S3)把类别歧义、实例对应与位姿估计分开，标签候选更丰富不等知道对象真实身份；频率、归一confidence与邻居最大匹配也不是校准的joint posterior，不保证one-to-one全图一致。多候选和上下文可缓解单label误配，却仍有切片反退、稀疏观测和错误地图的失败；success-frame上的误差须与全部frame成功率分报。应共同保存RGB-D/标定与map revision、label词表/producer、历史频率、邻接和候选预算，再独立验语义、对应与几何；detector/分类器、建图、全部候选/随机位姿与回归均付费，图匹配毫秒数不代整感知链deadline。遮挡、类名漂移或对应不可信时，保多个假设、原观测/可信feature匹配与重新定位，不由top-k名称或更高平均定位率批准永久对象身份、动作可达和控制安全。<!-- source-family:SF-2025-ARXIV-2512-03522 -->

静态地图还可以只保标名区域footprints，而让当前观测负责确认哪些名字可见：已标定相机的VLM返回有限label集合，几何消费者对各候选pose投射视域、模拟可见集合，再以二者一致程度给位姿假设评分。[VLG-Loc的受限分支](https://arxiv.org/html/2512.12793v1#S4)由此把可读语义与米制位置分责，不要求语言模型直接估pose，也不等地图没有几何/坐标；词表、区域、camera内外参与观测时钟都属于同一map/observation身份。只按正交集计分会忽略误认或缺失，空集合也不给辨识；把分数经sigmoid压到有界区间不是校准likelihood，多个最高分pose取算术均值更不保证仍为MAP或可达，应保多假设并让几何/真实观察另验。与LiDAR分数相乘还要声明尺度与条件独立假设，共地图和遮挡可使误差相关，有限融合在某些环境也会反退；map标签更易辨后的改善不能唯一归因encoder。全部地图/标签维护、三视角VLM请求、标定/raycast/大量pose与scan估计及独立闭环回归均费，原估计GT也不等独立motioncapture；API通信与均值定位误差不能授实时动作或物理安全。语义支持、地图新鲜度或多峰/费用不合时，保原scan/可信feature、重新定位与人工澄清，动作controller须另持停止权，不由较粗地图、单峰分数或平均定位改善批准持续世界真值和安全行走。<!-- source-family:SF-2025-ARXIV-2512-12793 -->

生成器还可以补充simulator的资产供给，而不负责推进环境状态：先由参考图生成mesh，再从生成的多视图分解albedo、metallic与roughness，投影到UV并补全遮挡处纹理，得到可导入的渲染资产。这里的PBR参数不是摩擦或质量的辨识，隐藏面补全也不是新的观测；一个受限接口另由视觉语言模型估尺度，由物理引擎生成碰撞形状并设置默认接触参数。视觉相似与少量人评只检验资产外观，不能批准contact、实机或simulation-to-real可靠性，GT多视图输入的较好结果也不能当作同配置端到端提升。数据处理、分阶段模型训练、采样与补纹理、collision构造和物理校准都付费；几何或尺度不可信时，保留已测资产、显式参数与独立碰撞/真实观测校验，不让“可导入”成为“动力学已正确”的证书。<!-- source-family:SF-2025-ARXIV-2510-19944 -->

如果场景在演示过程中还能修改，就要给**创作轮次**和**仿真步**分别编号。回到桌上的杯子。第 *k* 轮把杯子移近夹爪，再让角色伸手，解决的是怎样布置一场够得着的演示。[一个可编辑场景的公开设计](https://github.com/Tencent-Hunyuan/Hunyuan3D-WorldClaw/blob/cd13e98db3319ead29e20c13c3e5495c5e7cfb5d/site-v2/index.html#L382-L408)先根据上一版世界和新要求改写脚本、布置物体与角色，再由 MuJoCo 按质量、碰撞形状和关节推进状态，最后用 Blender 回放接触过程。

要问「这一推使杯子移动了多少」，可以在同一版场景里保存第 *t* 步的完整仿真状态。从这份状态分出推与停两条轨迹，固定物理参数和后续控制规则，在相同的结算时刻比较杯子位置。若只在推的分支把杯子移近了一点，接触成功就同时受初始间距和动作影响。这组对照需要额外存储状态，并为两个分支分别计算后续轨迹。即使两段回放差异清楚，能归因的也只是这套仿真条件下的动作效果，真杯子的摩擦和接触响应仍需实测。

稀疏真实视图的材质辨识还可分stage消费不同生成先验，而不把一份像素重建当几何、材质和光照共同真值：先用depth/normal与novel-view prior定几何，固定后以渲染派生的分割/特征约束材质一致，再以diffuse-albedo与多光prior调材质和environment light。[GAINS的有限分支](https://arxiv.org/html/2512.09925v1#S3)只增加先验相容，不消除几何/光照不可辨识；派生mask非真实材质标签，平滑一致也可能抹subpart差异，SDS印式未闭不补完整梯度recipe。应保相机/颜色域、每stage冻结权限、真实capture与合成view、prior及GT scale对齐；八输入加一百render不是新增一百观察，真实集NVS定量不能补材质/relight真值。局部albedo/relight与更多denseviews仍有反退，全部先验/两stage逐scene优化、render/分割lift、lighting和独立材质回归均计费。支持、照明或净质量不合时，保可信几何/已测材质、较多真实views与独立renderer，不由自洽或局部NVS批准唯一物理参数、真实动力学和净速。<!-- source-family:SF-2025-ARXIV-2512-09925 -->

单图生成的对象 mesh 还可先补尺度资格，再交给要求 known scale 的 pose 消费者：由 mask 边界投影与给定 depth 建立约束，固定当前可见极值作最小二乘，再迭代更新极点和旋转。[CC-FMO 的受限接口](https://arxiv.org/html/2512.00493v1#S3)连接粗几何、细几何与 pose，而不是任意混两种 latent；单 RGB 加 intrinsics 仍不足唯一确定米制尺度，depth/normal 与遮挡补全都有各自来源权限。<!-- source-family:SF-2025-ARXIV-2512-00493 -->

定量若用真实渲染 depth/normal 替掉估计器，且另对齐 GT 方向/offset，就只验证该条件下的子链，不能叫普通 RGB 整管线原位姿已准。矩阵秩、正尺度、近零深度和错误 mask 仍需验，图像一致也不证明隐藏几何。全部检测/补全、两个生成表示、深度/法线、迭代 raster/求解与独立几何回归都计费；尺度、观测或预算不合时，保真实 depth/已测 mesh、显式多视重建与可信 pose，不由 solver 毫秒或漂亮场景批准物理状态和控制安全。

部分场景的补全还须按字段分清已知、部分已知与未知，而不把整张生成图当同一权限的state：对完全观察的字段，在每步恢复与当前噪声层相容的已知值；对只知局部boundary的房间，先decode候选几何，与观测边界取union，再encode回latent，未知房间与对象另由条件模型提出。[受限hierarchical分支](https://arxiv.org/html/2607.10879v1#S4.SS1.SSS3)把knownfield masking与partialgeometry projection分开，房间布局先于对象配置也不证明真实未知空间或唯一joint关系。Latent里的union接口不是最终硬支持证书：autoencoder重构、点云去离群/多边形简化和轴对齐均可能改动观测边界，必须在实际输出坐标重验已知部分、连通与重叠；生成逼真或distributionmetrics不能代替逐例检查。须共同保存sensor/pose、原图与字段mask、partialboundary、codec与每步覆盖/投影规则，以及后处理和生成状态的provenance。全部建图/标注、codec与生成训练、每步decode-union-encode、对象条件生成和独立几何/实际任务回归都付费；有限室内样例与重复生成不授导航安全或action dynamics。观测支持、几何或预算失配时，保原局部地图/Unknown、显式几何约束和新观测，不由完整scene graph批准真实完整环境与可执行计划。

<!-- source-family:SF-2026-ARXIV-2607-10879 -->

多实例场景还可先生成各对象的 canonical mesh，再把旋转、尺度/平面位置与stacking高度交给不同消费者：图像重画补全提供shape提案，render匹配筛绕竖轴的yaw，另生成topview并用尺寸anchor估比例与布局，最后交simulator装配。[TabletopGen的受限接口](https://arxiv.org/html/2512.01204v1#S3)不把新生成视图当额外观测，commonsense anchor也不消除单图metric不可辨识；单侧轮廓/感知匹配低不保证唯一pose或隐藏几何真实。相机/canonical frame、anchor、尺度和placement须共同绑定，错误anchor可传播到全scene，默认物性/凸collision只让引擎可计算，不授无碰撞/真实动力学。原best-of-160-view视觉评价不是同一真实pose，局部collision非零与约32min九对象的装配前费用须保。全部分割/补全/mesh先验、render搜索/topview、校准装配和独立几何/任务回归均计费；几何、接触或预算不合时，保已测资产/尺度、显式多视重建与可信simulator，不由training-free、可编辑或模拟抓取演示批准实体安全和sim-to-real。<!-- source-family:SF-2025-ARXIV-2512-01204 -->

缺少可直接训练的3D表示样本时，静态资产的latent也可先由投影监督学习，而不先为每个scene预优化一份3D真值：单reference图编码为latent分布，reconstructor输出可渲染splats，再以已知pose/intrinsics的多视图重投影训练；随后另学该latent的图像条件diffusion，采不同latent补足未知区域。[受限AutoReconstructor分支](https://arxiv.org/html/2508.21542v1#S3)因此仍需要多视图/相机监督，图像拟合不识别唯一真实几何，多解也不是校准的环境后验。高频skip可保外观，却可能绕过latent；训练随机断skip和生成时是否启用skip必须分别绑定，不能把不同配置的高质重建与遮挡补全拼成无损全场景能力。单sample仍会退步，二十候选的GT-best只给先知选择人口，不能当部署时已会选对；frustum受限的静态splats更不具备action-conditioned dynamics或contact保证。两阶段训练、全部候选、相机/渲染与独立几何验收均计费；相机/隐面支持不足、latent或预算失配时，保留原图和已测几何、直接reconstructor/显式多视重建与可信simulator，不让生成的隐藏面升级为新观测或物理资产许可。
<!-- source-family:SF-2025-ARXIV-2508-21542 -->

场景已经由静态 splats 表示时，训练可按地理范围分块，渲染却要按可见粒度调出资产。[层级 3D Gaussians 的同期稿](https://web.archive.org/web/20240501102759id_/https://repo-sam.inria.fr/fungraph/hierarchical-3d-gaussians/hierarchical-3d-gaussians_low.pdf)先用共同的粗重建作支架，分块训练时可读邻近相机及支架，合并时去除跨块冗余。渲染时比较节点在画面中的投影范围，沿包围盒层级选取一组粗细节点，再用父子参数插值缓和改变视点时的外观跳变。屏幕阈值只约束选取规则，调度仍要计块加载、展开、插值和近景质量，无法由较少可见节点直接推出全场景训练或帧预算。视点变化只改变静态场景的读出，不提供物体动力学。 <!-- source-family:SF-2024-ARXIV-2406-12080 -->

生成补全还可由重建器的不确定性proxy引导，并将生成结果按同一proxy加权写回重建状态：以局部Gaussian/曲率近似和ray聚合形成pixel读数，分别控制生成condition/repair与3DGS更新。[受限重建—生成分支](https://arxiv.org/html/2511.21113v1#S3)新增两个消费口，不让Fisher trace上界、对角近似或加权ray和成为校准的真实EIG；生成像素也不是新独立测量，同一prior的错可能经写回强化。相机/稀疏depth、曲率/正定修整、阈值、两个生成器与每次写回版本须共同保存，分验原观测拟合、新view几何与独立任务。全部GS/曲率重算、teacher/生成修复、投影与迭代训练都计费，无额外LiDAR condition不等训练全流程未用LiDAR；支持、校准或几何失配时保原观测/可信重建、较窄生成候选和独立几何检查，不由低不确定性、流畅图像或自洽回写批准真实未知世界、物理安全和无外部监督。<!-- source-family:SF-2025-ARXIV-2511-21113 -->

复用视频生成器的3D接口也可先寻找可接合的中间层，而不重新训练整套3D latent prior：在clean videoencoder latent上作线性匹配以选切层，用伪3D target适配重建decoder，再以decode/render质量与一致性反馈联合调校。[VIST3A的受限构造](https://arxiv.org/html/2510.13454v1)连接的是特定producer与consumer，不证明任意带噪生成latent本来就能解码，伪几何与多视图一致也不是真实形状。应绑定encoder/生成分布、切层、相机与有序平滑views、decoder和伪target，分别验clean重建、生成latent消费与独立几何；任意乱序多视图不在该视频接口支持内。Consistency-only损画质、完整方案非全轴最优，噪声latent对照还改变consumer适配，不能独归latent来源。全部层搜索/scene、伪标、50epoch适配/LoRA与生成/渲染回归计费，硬件未披不推净速度；接口、顺序或几何失配时，保显式多视重建、原视频/独立3D生成器与可信几何校核，不由stitching或一致渲染批准真实3D、物理可交互和全链省费。

<!-- source-family:SF-2025-ARXIV-2510-13454 -->

复用对象生成先验还可以先扩大它所更新的场，而不先生成独立对象再装配：保留一份全场noisy状态，将重叠局部块分别交给同一object velocity模型，再以空间权重归一融合各块在重叠位置的预测，更新共同场。[受限场景分支](https://arxiv.org/html/2510.23880v1#S3)对结构occupancy和sparse latent两阶段分别这样处理；它是局部prior对共享场的提案，不是多个真实对象的独立状态。局部权重可形成凸组合，却不保证这些提案来自一致联合3D分布，也不证明全局拓扑、碰撞或物理可交互。

去噪中的重叠融合还须与末端decoder分开：原decoder分块stride等于块宽、不做blend，不能由前段平滑批准所有解码边界。该方法不能把生成对象任意分离，全部场同batch仍有内存与远距关联压力，多GPU只是潜在路线；十五场景的多视图也不等大量独立场景，CLIP及重叠区间不直接度量接缝或显著改善。具体GPU/显存表述未闭时不补成匹配硬件5倍净速，完整两阶段去噪、overlap重算、解码、选prompt/失败场景与独立几何回归均计费。边界、长距离支持或预算失配时，保更小场景、原对象生成/显式装配与可信几何检查；产物继续只是待验资产，不由可环视渲染或免训练取得真实世界状态与动力学权限。

<!-- source-family:SF-2025-ARXIV-2510-23880 -->

一份可渲染场景还可以只提供对象的空间 anchor，而不让原表示直接承担碰撞：先从 Gaussian 场景提出对象 inventory 与区域，移除目标并补背景，再独立生成对象 mesh、构造简化 collision proxy，以配准和渲染/接触约束把新对象放回场景。[受限对象化接口](https://arxiv.org/html/2605.15843v1)让外观表示与可编辑实体分开交付，原 splat 是定位参照，不是最终真实网格；补出的隐藏面、mask 和语义 inventory 也不变成新观测或完备对象分区。独立资产的对象级外观改善可以伴整scene人评下降，姿态/碰撞代理相容不辨识质量、摩擦、关节或动力学。生成场景、分割/补图、深度与对象生成、全部配准候选和独立用途验收都计费，抓取样例或单卡局部用时不授实机迁移与普遍效率。对象身份、遮挡或几何失配时，保留原可渲染场景、已测mesh与独立collision/simulator校核；替换后的状态继续待验，不能由“可交互”签发物理事实或安全。<!-- source-family:SF-2026-ARXIV-2605-15843 -->

单视图补形若作为后续模块的输入，应先确认有没有可读资产，再评价这个有条件人口上的几何误差，最后独立检验下游是否获益。[受限重建对照](https://arxiv.org/html/2512.16449v1#S4)里，能交付网格的比例更高，成功样本上的表面误差却可更差；只报告重建成功者会错过这条取舍。未看到的表面一直是补全假设，不能当额外拍到的几何或物理可用性。要保原观察、遮挡类别、失败样本、两边尺度和参考，再分别记制备／生成／重建／独立消费费用。形状不可靠时保原可见表面、多个待核候选或未知，不由高交付率授权真实几何或行动。<!-- source-family:SF-2025-ARXIV-2512-16449 -->

静态生成先验也可以用于拟合可动对象，而不先训练一套覆盖全部关节的新生成器：把几何放在canonical状态，另显式保存部件与关节参数，对给定状态先作运动学变换，再让冻结的静态3D先验和多状态观测监督同一份对象。这使外观先验、共享几何与状态变换成为可分别检查的资产；可在新关节值渲染，不代表已学到action-conditioned dynamics，更不识别力、摩擦或接触响应。

[FreeArt3D的受限对象对照](https://arxiv.org/html/2510.25765v1#S3)仍依赖已知关节类型、少部件、多状态图、尺度参照与多视初始化，每对象还有数千次优化，不是免优化或从任意单图识别真实运动。生成先验可能偏向错误几何，显式运动学也不保证无自交；阈值式综合成功应保各轴/外观指标与对齐人口，部分指标反退和较长优化时间不隐藏。基础模型、初始化/参照制备、全部逐对象优化、分部清理与渲染/几何核查均付费；类型、尺度、遮挡或接触支持不足时，保已测静态资产、显式辨识与可信simulator/真实观测，不让可动渲染取得物理执行许可。<!-- source-family:SF-2025-ARXIV-2510-25765 -->

关节结构也可以从单段移动相机视频的短时运动提出，而不先给完整部件mesh或可靠长track：逐帧mask内采点，经估计depth/camera映到共同坐标，附单步scene flow与可选语义feature，再用时空邻域和video attention形成part queries，读出关节类型、轴、pivot与幅度。[sim2art的受限分支](https://arxiv.org/html/2512.07698v1)免去的是全程点对应，不免ViPE/SAM2/GMSF/DINO等前处理与相机/尺度共同误差。合成渲染训练的几何监督、真实视频估计输入与下游运动学三份权限应分开，短flow仍会遮挡/错绑，单目少运动也不足以唯一识别所有关节。坐标/归一、时间/flow、part matching、joint族与slot上限须共同绑定；未齐的单位/轴符号/空part guard不补通用配方，revolute/prismatic/static不代表任意机构。合成IoU/轴误差的优势仍有类与子项反退，五类实景只有有限示例，不把feedforward或可动显示写成定量sim2real/真实物理。全部渲染标签、原视频前处理/先验、点与flow/邻域训练、匹配/关节head及独立遮挡/尺度/可动资产核验均费。观察、身份或运动支持不合时，保较完整多状态观测、显式part/关节辨识与可信simulator，不由少track或高合成分批准动力学正确、完整实时和物理执行。

<!-- source-family:SF-2025-ARXIV-2512-07698 -->

已知姿态变化时，可以监督那些在源与目标仍能一一对应的表示，并把新露出来的表面交给单独的几何生成，而不迫使所有 token 都有旧对应。[受限可变姿态表示](https://arxiv.org/html/2512.16767v1#S3)以成对资产训练局部变换，无对应处另验表面；已有的几何绑定方法也可能更快，已知真权重的上游参考仍有优势。应保存根资产、局部对应支持、目标控制和生成区域，区分原表面偏移、未见形状假设及所测拓扑人群。全部配对、编码、变换和渲染独立回归均费；没有新面证据或预算不适配时保原模型、显式形变和未知区域，不由可姿态改变批准真实形体恢复。<!-- source-family:SF-2025-ARXIV-2512-16767 -->

已有刚体资产需要变为可动对象时，也可保留原 mesh 部件，让学习模型只提出它们怎样连接，而不再检索或生成替代外形。一条[几何到结构描述的分支](https://arxiv.org/html/2511.12977v1#S3.SS2)分别编码完整对象与逐部件点云，用独立 adapter 将两类特征交给语言模型，并按固定文件名顺序绑定 part token。模型先给不含数值的 JSON 关节树，再输出引用原 mesh 的 URDF，把 parent/child、joint type 与 axis/limit 分开表达；复杂运动还可增加 helper link。几何 payload、部件身份、结构假说与数值运动学因此可以分别检查，不把语言模型生成的关系当成原资产已经实测的运动。

这份复用保住的是文件与局部形状，不自动保住组装姿态或真实物理。部件独立归一化后，global token 与文件名未必能恢复每个具名 part 的原尺度、平移与 pivot，静态形状也可对应多种运动；坐标/单位和 mesh-to-link transform 必须另存并核验。原流程仍需半自动人工分割，输出还省略惯量和碰撞项，语法可读或 joint 参数接近标注不能代替完整可交互资产的验收。有限结构指标有改善也有 JSON/模型规模切片反退，matched-joint、对象/场景分母与阈值未齐时不采用精确可用率，更不外推真实机器人。分割与合并、点采样/归一化、双路编码、全模型训练、JSON/URDF 解码解析、mesh 组装和独立关节/几何/碰撞验证都计费。身份、坐标或运动支持不合时，保留原 rigid asset、显式 transform、人工核定关节与可信 simulator，不让两段结构化输出自行批准几何无损、动力学正确或物理执行。<!-- source-family:SF-2025-ARXIV-2511-12977 -->

另一条可动资产分支把跨对象学习前移到视图生成器：把两个已知关节状态下的稀疏RGB、相机射线与相对状态码共同编码，按目标相机与状态查询RGB、depth和部件mask。[受限关节重建模型](https://arxiv.org/html/2511.11563v1#S3)中的0/1可以只是两份观察状态的相对标号，不是已测角度或位移；稀疏的是部署输入，训练仍使用多视渲染和dense depth/mask监督。相机变化与关节变化有了不同条件入口，也不证明未知表面、运动类型或物理scale已由少量图唯一识别，更不是学得了动作、力与接触决定的transition。

显式关节与mesh还要由下游恢复：在相同相机下生成不同state，匹配movable区域并用预测depth提3D对应，在给定jointtype后拟合轴、pivot与scale，再将多视点云分别重建body/part的canonical mesh。这里合成对应不是新实测，生成视图间一致也不能独立验证关节；feedforward视图不等整条asset管线免逐对象优化。观察camera/state、生成器与aux监督、匹配/阈值、jointtype/单位和mesh应作为同一资产保存，分验已见图像、未见状态、真实几何及目标simulator用途。全部预训/标注渲染、生成、匹配/拟合/RANSAC、mesh与独立几何回归均付费；遮挡、反射/无纹理、复杂链或域移时，保已测静态资产、较完整多状态观测与显式辨识，不由平滑插值、可动渲染或局部重建分数批准真实动力学和物理执行。

<!-- source-family:SF-2025-ARXIV-2511-11563 -->

可交互资产也可以按重建依赖逐级提交，而不把一次生成的完整场景直接交给 simulator。[WorldMirror的受限分支](https://arxiv.org/html/2610.31834v1)从示教视频及已记录机器人轨迹构造可编辑 world program：静态外观、对象、空间关系与反馈分别存放，专职 agent 的候选须经阶段检查才进入 committed model；失败保留旧状态，回退上游则使受影响下游失效并重建。Router 在固定构建图内选择下一合法步骤，并非任意工具自治；共同米制坐标、相机/机器人标定以及独立的碰撞支持几何把视觉资产接到物理执行。检查来自渲染、配置与模拟结果，不是形式正确性或真实物理 oracle。原轨迹不重规划直接 replay，可揭露场景与既有运动的不相容，却不证明新 policy、安全或实机迁移；小规模示教上的完成也可伴非完美 contact F1，视觉/布局指标并非全部优于替代方案。更多自适应修订与固定轮数对照预算不同，去 memory 的单任务仍成功，不能把组合收益拆成各组件必要性。资产/标定、全部工具与返工、模拟 replay 和独立真实验证均计费，预算耗尽不是检查通过。坐标、资产身份或接触支持失配时，保留上一有效场景、已测资产与显式 simulator/真实观测，不把内部 committed 状态升级为外部世界事实。
<!-- source-family:SF-2026-ARXIV-2610-31834 -->

场景生成还可把“希望保留的关系”固定在几何修正之前，而不要求错误的原始pose保持不动：按功能zone联合采样家具图，lift成对象后，从尚未修改的proposal提取面对、相邻、对齐等有限关系，再让几何compiler修正数值位置。[SceneBloom的受限分支](https://arxiv.org/pdf/2610.32978v1)先围绕anchor消除组内冲突，冻结各zone的envelope后以刚体方式拼装，必要时扩大room，再按关系predicate提出局部转动/平移并检查边界与footprint。固定contract防止随修补漂移的目标，不使VLM置信度成为关系真值，也不保证所有关系可同时满足；扩大房间还改变了原空间约束。家具内同资产对照仍有残余违约，视觉proposal加contract时稳定率略退，文本proposal的关系恢复甚至增加碰撞、降低稳定性，因此关系、碰撞检出和动态settling必须分别验收。主比较的资产与LLM配置不全同，有限零碰撞不授全scene稳定；真实扫描上的导航是在simulator中评价，不是机器人实机迁移，随机布局对照还改变walkable连通性。Asset/adapter与检索制备、图像采样/lift、全部编译和失败候选、物理settling、policy训练及独立用途回归均计费，layout计时排渲染与settling，不授全流程净速。关系支持、空间尺寸或接触不可信时，保留原合法场景、已测资产与显式几何/物理检查，不让可编译的room升级为真实环境事实或动作许可。
<!-- source-family:SF-2026-ARXIV-2610-32978 -->

场景控制也可先把语言与CAD条件编译成可编辑的building、room和object对象，再分别解释结构限制和语义偏好，而不直接修改渲染像素。[RoomPilot的受限分支](https://arxiv.org/html/2512.11234v1#S3)以统一IDSL保持各层参数与关系，用分阶段规则和局部energy差驱动位置修补，再接资产与程序化生成器；这种表示使修改有明确对象，却不让soft energy最小或局部annealing成为全部硬约束满足证书。CAD/语言解析、单位/坐标、对象关系、规则优先级与资产revision都应保留，并在最终几何重新检查可通行、重叠和原始条件。<!-- source-family:SF-2025-ARXIV-2512-11234 -->

分层构造和局部更新减少重算范围，也会把上层解析错误传给更多房间；局部修好可能破坏另一关系，软分数不等独立物理真值。原有限场景、GPT判分与30人选择只支持可控合成的人口条件，不证明action-conditioned dynamics、contact或sim-to-real；不同控制指标和去模块结果不拼成统一可靠率。全部解析/资产检索、层次构造、优化候选、渲染与独立几何/用途核验均付费，条件、资产或预算失配时，保显式已验layout、人工参数/较小场景与可信simulator，不由可编辑和较高偏好批准真实环境完整及行动安全。

若任务只是修改已有静态场景，也可直接在选定区域内更新高斯参数，而不先把整个表示变成可交互物体。先冻结区域外的高斯，再交替用局部对象与带背景的全景渲染接受生成先验监督，可把局部细节与对象在场景中的尺度、位置关系分开约束；一条[受限编辑分支](https://arxiv.org/html/2509.26055v1#S4)还用多视图类别先验缓解各视角外观冲突。这里背景参与条件，不等于其全部几何已被识别；类别先验也可能覆盖参考对象的特殊细节，bbox夹杂物或遮挡会让编辑边界失准。场景重建、概念适配、多模型引导、纹理细化与重新验收均付费，静态渲染更协调更不代表接触、动态形变或机器人可执行。局部/全景质量、对象身份或预算失配时，保留原场景、可信区域分割与独立资产编辑，让产物继续接受几何和用途检查，不以一组更相似的视图批准环境动力学。
<!-- source-family:SF-2025-ARXIV-2509-26055 -->

快速静态scene生成还可同时接受两种训练压力：以3D表示的可渲染反馈约束跨视图结构，再用多视图teacher蒸馏外观，而不把每个新scene都优化到同样预算。[FlashWorld的受限分支](https://arxiv.org/html/2510.13678v1)把外观迁移与共同3D状态相容分开，但teacher和CMC约束仍可能共享错误，统一Gaussian表示也不认证真实几何。去掉CMC后部分定量指标更好，故减少floating与视觉proxy须分轴；修改WorldScore采样/省camera指标及静态子集不能证明action-conditioned动态世界，4D仍属后续方向。应绑定teacher、renderer/相机、3D产物与评价采样，分别核外观、几何和用途。所有teacher训练/蒸馏、600prompt生成/渲染与独立重建回归计费，视频baseline的估计相机与实际运行条件不混同；细几何、镜面或关节对象失配时，保显式重建/已测静态资产与可信simulator，不由秒级产物、可渲染或蒸馏质量批准真实动力学、完整场景和普遍速度优势。

<!-- source-family:SF-2025-ARXIV-2510-13678 -->

动态场景的编辑还可以把运动提案与重建后的对象选择分开：先将方向要求写成逐帧2D轨迹或boxes，在视频采样时用区域attention引导运动，再重建动态Gaussians和motion scaffold，将2D语义特征蒸馏到共同表示供颜色、提取或删除查询。[这一受限生成—重建分支](https://arxiv.org/html/2510.04390v1)由此让同一对象的静态编辑跨帧消费共同选择，而不是每帧独立改图；它不表示任意新动作或运动都无需重采样、重建和优化。候选文本间的相对softmax不是已校准membership，LLM选阈值或达到迭代上限也不证明对象和背景保留正确；需共同保存视频/相机尺度、motion scaffold、特征与decoder版本和选择参数。框内运动、单视重建及新视角外观不识别真实遮挡几何、碰撞或action-conditioned动力学，固定生成相机与真实移动相机的比较也不能独占归因。免训练video基座仍付每场景Gaussian/feature优化、阈值调用、全部去噪/追踪/渲染与独立对象和几何回归费，画质各指标亦可反退。选择、几何或预算失配时，保原视频、可信重建与人工限定edit；控制继续消费可靠simulator/真实观测，不由可编辑的4D表示批准真实环境transition和机器人安全。

<!-- source-family:SF-2025-ARXIV-2510-04390 -->

视频预测的反馈还可能先改变训练仲裁，而不是提供更准确的物理方程。纯 reward 优化在有限探索中未生成好样本时，难案例可能持续缺少有效学习信号；一条受限分支先比较同 group 的平均轨迹 offset，超过阈值时在 GRPO 之外加入 ground-truth 视频的 Flow Matching 监督，其余 group 主要使用生成反馈。轨迹和碰撞邻帧 proxy 来自跟踪/标注，不是严格物理约束；pixel-level 模仿与 trajectory feedback 各负责一部分训练压力，不让 reward 取得环境状态真值的所有权。<!-- source-family:SF-2026-ARXIV-2601-11087 -->

[必要机制与反侧](https://arxiv.org/html/2601.11087v1)限于有五帧 context 的受测 V2V/刚体运动，不证明 action-conditioned transition 或控制收益；轨迹接近目标时，换色、多出物体与形状错误仍可能未被惩罚。两阶段适配、成组生成、轨迹跟踪/标注、阈值校准和监督均付费，特定超参的等 GPU-hours 对照不代表全部生成器总预算相同。Tracker、reward 或阈值失配时，保留普通监督训练、独立视觉/物理评价与显式 simulator；安全关键状态仍由真实观测和经过验证的动力学承担，不由一个更好的运动分数放行。

生成视频还可以先提出一个目标，再被两个不同 reward 消费者读取：一条比较最近观察视频与生成视频的 latent，另一条选择生成帧、编码为 goal，让学得的 successor 表示提供访问代理；这些信号只周期性加入原环境 reward。[GenReward 的受限分支](https://arxiv.org/html/2512.00961v1#S3)不是 reward-free，也不把生成目标当专家真实轨迹。视频相似、CLIP 挑帧与 successor 内积各有自己的尺度和支持，不能叫已校准可达概率或真实任务完成。<!-- source-family:SF-2025-ARXIV-2512-00961 -->

两个目标表示之间的映射、训练随机状态与部署所选 goal 的分布、shaping 权重/周期和实际评价 reward 须分别保存，原维度/符号未闭处不补完整 recipe。生成/适配先验与已知环境奖励共同参与，局部 return 涨幅不能唯一归生成知识；更多权重也有退步。全部视频预训/适配、生成与挑帧、编码/successor训练、每次历史读出和真实交互回归都计费；目标、尺度或独立成功支持不足时，保原环境 reward、可信目标与较弱辅助，不由漂亮未来或更大代理回报批准物理真值、无示教和控制安全。

生成反馈也可以训练条件表示，而不只训练生成器本身：先联合适配视觉条件head与视频模型，再用成对视频偏好校准生成模型，最后冻结该consumer、只更新输入图像产生的condition head，使它更支持偏好视频的生成。[PhysMaster的受限构造](https://arxiv.org/html/2510.13809v1)把“消费者已能响应这份条件”作为后一阶段的前提；直接在未校准consumer前只训head的反侧，阻止把全部收益归小head。Head提供的是learned condition，不是已辨识的密度、速度、接触或真实物理定律；自由落体由初帧决定的说法依静止起点/仅重力等限定，一张图不能恢复任意隐藏运动。应共同保存三阶段artifact、偏好来源、参考模型/seed与初态，分验生成质量、具体物理proxy和未见过程，不能由本模型反馈自签世界状态。受限L2/CD/IoU与人偏好并非全轴更优，T2V/I2V异consumer和硬件不拼通用倍数。全部SFT/DPO、人工pair、生成/筛选与条件前向均计费；consumer响应、初态或物理支持失配时，保原生成器/普通视觉条件、可信simulator与真实转移校核，不由frozen generator或physical名称批准守恒、因果世界模型及控制安全。

<!-- source-family:SF-2025-ARXIV-2510-13809 -->

生成可交互场景也应把proposal、资产与可行性检查分责：语言模型提出floor参数，diffusion生成unordered对象位置/尺寸等，再检索近邻真实资产；empty-slot控制数量，扩张bbox近似 articulated workspace，最后在固定placement上缩小/替换资产以提高空地面积。训练Eq1已经包含约束梯度，不能把它描述成纯test-only guidance；原梯度符号与cost方向不作为已验执行配方。Floor面积减footprint总和不是路径连通、机器人宽度或动力学证书，达到面积阈值也不授真实可导航。<!-- source-family:SF-2026-ARXIV-2601-05810 -->

[受限室内资产对照](https://arxiv.org/html/2601.05810v1)在maxiter或无replacement时可仍未达标，复杂关节bbox近似可能过保守或不足。Collision .191→.109仍非零，FID29.02差于DiffuScene25.00；数据域与功能代理不代表实机训练已迁移。作者single3090 24GB/i9-12900K约1500h训练、三室约300s生成，原文130000epochs不自行改成steps；多阶段模型、资产检索、约束梯度与后处理均付费。几何、支持或预算失配时，保留原资产场景、显式碰撞/连通检查与可靠simulator，不让生成器自行提交环境事实。

场景可导航还可以分成两个层级：共享的 scene–portal 图约束每条跨场景边的入口、出口与目标身份，每个 scene 内再检查玩家从出生点能否到达这些入口；二者都通过后，仍须在实际引擎中触发 portal 并核落到哪一 scene。[受限多场景生成分支](https://arxiv.org/html/2607.11594v1#S3)让统一计划供各 scene 规格与 transition scripts 消费，避免各自生成后只凭名称拼接，但图连通不证明局部通路、二维 flood-fill 不证明真实 player 的体积与三维运动可行，脚本可编译也不等触发和目标正确。到重试上限返回最佳 connectivity 的产物仍可能堵路，不能把 best-effort 优化改写成硬验收已过；外观是否符合 portal 名称又应与真实 transition 分报。图/端点、资产与碰撞体、局部网格和最终运行版本须共同绑定，全部规格重生、资产装配、引擎运行、候选发现与独立玩家路径回归都计费；跨文件身份、可达性或运行证据不合时，保较少 scene、可信手工连接与显式阻断，不由图中有边或生成项目能启动批准可交互世界完整正确与现实物理安全。

<!-- source-family:SF-2026-ARXIV-2607-11594 -->

静态场景也可以保留语义对象及其尺度，只把可行性修正限制在 pose：按重要性分阶段生成子场景，几何消费者仅调整位置与朝向，再把修正后的布局而非原 proposal 交给下一阶段。[受限桌面接口](https://arxiv.org/html/2605.16137v1)因此改变了语义生成与几何修复的交接状态，而不必删除或缩小物体；但稀疏 SDF、支持面距离及其同源评价代理不证明动力学平衡，沉入桌面还可能让表面漂浮指标变好。它也不保证所有语义维度均胜过后处理。资产/SDF制备、分阶段训练、pose 修正和独立碰撞/接触验收均计费；训练扰动端点描述未闭时不照抄可执行配方。几何、支持或语义不合格时，保留原 proposal、真实资产和显式 simulator 校核，让纠正状态继续作为待验预测，不批准物理安全或实机迁移。<!-- source-family:SF-2026-ARXIV-2605-16137 -->

若输入变成单幅照片，几何修正还要同时对观察负责，而不只让生成场景内部可行：先将grounding得到的对象与layout当作初始化，再在结构化状态上用离散平移、旋转、缩放动作修订假设，可以把‘看见了什么’与‘怎样调整当前几何解释’分开。训练可从合成逆扰动轨迹学习修复，再用偏好目标调整策略；它不是在真实环境执行这些动作。[LaP v1 §3–4与assembly说明](https://arxiv.org/html/2605.25326v1)只支持受限单目layout流程，合成示教、policy修正和后续asset/scene assembly都可能影响最终结果，before-after不能把收益全归policy，照片一致也不认证米制几何或物理可行。Grounding/扰动数据、训练、搜索与assembly后处理均计费；对象漏检、视角歧义或修复支持失配时，保留原图、初始layout与显式几何校核，必要时补真实观测，不让一份自洽scene替外部世界提交真值。<!-- source-family:SF-2026-ARXIV-2605-25326 -->

压力场景生成还要区分“直接修改谁”与“哪些状态随后响应”。在联合多主体轨迹模型中，可以先从记录的冲突几何与到达时差选一个目标，只对该目标施加空间吸引和时间同步的 guidance，其它主体则继续按模型条件动力学演化；jerk 与地图约束另管轨迹平滑和几何偏离。这样给局部场景探针一个较窄修改接口，但单个目标不等于最小干预，学习到的 interaction graph 也不自动成为真实因果图。目标与冲突点若来自原记录的未来，应标为离线 privileged 条件，不能移作在线系统已经观察到的事实。<!-- source-family:SF-2026-ARXIV-2603-21104 -->

这条分支适合补充模拟压力案例，而不是替真实驾驶安全签字。[CounterScene 的必要方法与反侧](https://arxiv.org/html/2603.21104v1)中，固定 backbone/guidance 的有限选择对照支持局部场景控制；离记录更近、生成碰撞更多却分别不证明物理可信或真实控制器更不安全，选定冲突人口与多次生成择优也不能当道路事件率。直接梯度修改范围、guidance 的时间轴、制动方向/计数人口都须单独核对，不让命名为 causal 或 counterfactual 的分数代替它们。离线挖掘、joint rollout、约束梯度、候选搜索与回归付费；支持、坐标或指标失配时，保留原记录、显式高保真 simulator 与真实反馈，不将生成状态或局部风险代理提交为安全证书。<!-- source-family:SF-2026-ARXIV-2603-21104 -->

不施加外部 action 干预时，联合未来预测也可以在自产状态上重建交互关系，而不始终使用观测末刻的一张图：以上一片预测位置更新主体与地图邻域，先预测当前片的粗中点/末点，再用粗末点重构关系并细化全片轨迹。[ProgD 的有限对照](https://arxiv.org/html/2509.09210v1#S3)将“用什么状态建图”和“在这张图上细化什么”分开，属于观测条件下的预测分支；更新图没有引入新观察，共享联合 mode 也不是校准后验或真实因果图。终点、平均路径与碰撞代理会有不同取舍，best-of-K 的留出评价不能替部署时选择正确未来。全连接主体交互、逐片重构、双尺度解码和全部候选都增加成本，局部较快于某基线仍可能慢于自己的静态图。场景支持、地图/坐标或预测质量失配时，保留静态图、较短 horizon 和真实观测刷新，由独立 planner/controller 决定动作，不让自洽预测或低离线碰撞率签发控制安全。
<!-- source-family:SF-2025-ARXIV-2509-09210 -->

观测条件的轨迹预测还可以让未来位置反过来决定读取哪一块场景：先用目标主体的历史、当前动态状态与场景表示提出稀疏终点，再以这些终点为几何参照读取局部BEV信息、生成候选轨迹，并沿预测路径点细化。[受限目标引导分支](https://arxiv.org/html/2509.10080v1#S3)把场景聚合与未来假设交替使用，而不是只在历史末刻读取一次；终点和路径点仍是自产假设，不能当新观察，也不等action-conditioned transition或可直接执行的控制命令。无在线矢量地图输入仍可依赖地图分割预训练、检测跟踪和坐标标定，不等无地图监督。候选支持、坐标与场景读取须联合验收，best-of-K和扩大BEV范围都不保证每个终点/路径指标改善；前级漏掉的模式也不能由局部细化必然补回。多传感器制备、场景预训练、全部候选及迭代读取均计费，ego轨迹离线预测不认证闭环规划或净服务时延；支持或预算失配时，保留历史条件预测器、较短horizon与真实观测刷新，由独立planner/controller处理行动和安全。
<!-- source-family:SF-2025-ARXIV-2509-10080 -->

未来场景的读取单位还可以是少量动态queries，而不总在完整dense grid上推进：让query坐标随history与waypoint缩放，以ego未来条件回归scene状态，再按训练timestamp日程分配这些query。[SparseWorld的受限接口](https://arxiv.org/html/2510.17482v1)把稀疏计算状态、ego条件和后续occupancy/规划读出分开，query少不证明真实世界稀疏或motion相互独立。未来GT occupancy只在训练提供监督，部署固定时间条件与实际temporal mask应保精确身份，不能把未来真值借作在线观察或替印式含混补因果方向。场景/历史编码、ego预测、所有query与训练日程、occupancy和独立规划回归均计费；跨GPU的FPS不能拼公平净速，无ego条件的collision也有反退。支持、mask/时间或质量失配时，保较短horizon、dense/原预测和真实观测刷新，由controller另验动作，不以mIoU或少queries签安全及未见场景泛化。
<!-- source-family:SF-2025-ARXIV-2510-17482 -->

历史表示也可以先按已知运动条件推进到当前时刻，而不直接把旧query当新观察：以相对ego pose作为action条件，学习历史BEV/query到当前特征的转移，再让temporal路径与single-frame路径共享后续decoder、并行训练。[FASTopoWM的受限分支](https://arxiv.org/html/2507.23325v1)为历史不足时保留快路径，却不证明已实现可靠的错误pose检测gate，也不把预测feature认证为当前真实场景。Pose/坐标、历史年龄、两路权重与对齐目标须共同绑定；未来轨迹条件可反退，不能从局部拓扑分数推物理世界充分性。两路训练、额外WM/传播和最终消费者回归均付费；pose或历史支持失配时，保当前帧、较短历史与可信原感知，不由预测自洽或更高mAP批准动作和净服务速度。<!-- source-family:SF-2025-ARXIV-2507-23325 -->

稀疏预测的中间表示还可以直接面向occupancy消费者，而不先把未来编码为离散VAE或BEV：每帧保存有限anchors及其点/feature，用相机标定与egopose从历史多视图读取，再与future trajectory/time条件融合，解出位置偏移和语义。[SparseWorld-TC的受限分支](https://arxiv.org/html/2511.22039v1)改变这条表示交接，不代表没有几何先验、量化近似或容量上限；anchor数、每anchor点数、encoder与attention组织共同决定资源。Future GT ego比预测轨迹提供更多信息，较高occupancy分不能借给只读部署轨迹的配置，更不证明其他对象会按假想动作真实响应。应绑定历史传感/坐标、trajectory来源与时间、点预算、训练监督和消费者，分别验同信息预测、长程与反事实支持；定性改轨迹图不代真实配对后果。全部sensor编码、标定/轨迹制备、anchors与attention、训练和独立闭环回归均付费；条件或容量失配时保dense/原预测、短horizon与真实观测刷新，由独立planner/controller验收，不由绕开VAE、更多点或局部mIoU批准任意可控世界与驾驶安全。

<!-- source-family:SF-2025-ARXIV-2511-22039 -->

缺失历史也可以先被预测，再进入未来预测器，但补出的内容与它的不确定性应作为两种条件交接。一条[受限轨迹分支](https://arxiv.org/html/2510.04365v1#S4)让过去扩散支路同时输出历史样本与逐坐标方差估计：前者被重新编码成未来支路的上下文，后者另调未来扩散的噪声日程。这里没有新增观察，学习方差也不是已校准环境后验；只改日程的局部对照还会退步，不能由完整组合较好断言两个组件各自充分。双阶段训练、历史编码与多候选采样均付费，best-of-20误差不代表部署已经会选正确未来，换快sampler也要重新验质量。历史支持、不确定性或预算不稳时，保留只用真实观测的预测器、固定日程和较短horizon，由独立planner/controller验动作，不把观测条件的轨迹生成改名为action-conditioned世界模拟或真实控制安全。<!-- source-family:SF-2025-ARXIV-2510-04365 -->

两条路径也可在同一组几何参数上交接，而不让渲染外观与碰撞模型各维护一套独立形状。一个刚体分支把 Gaussian 限为 isotropic spheres，以其中心和尺度同时产生可渲染状态与接触几何：初始化先冻结 appearance 拟合 geometry，再冻结 geometry 拟合 appearance；后续图像误差通过预测刚体状态和可微 simulator 回传，geometry 只经 collision 支路调整，不直接借 rendering gradient 补偿外观。这样约束两套表示的漂移，却没有让图像损失取得真实物理状态的所有权。<!-- source-family:SF-2026-ARXIV-2602-11021 -->

共享参数的代价是更强形状先验与受限接触近似。球体并集的平滑距离、内部穿透 penalty 与梯度投影不是任意形状的精确 signed distance，深穿透和退化梯度仍会失效，刚体设定也不覆盖形变。[有限碰撞/渲染对照](https://arxiv.org/html/2602.11021v1)支持这个接口可行，真实数据缺少 state ground truth、仅有 PSNR，不能从视觉拟合授动力学可识别或安全；图像生成 FPS 也不等闭环控制 deadline。分阶段拟合、物理参数辨识与 rollout 回归均需成本；几何/接触不可靠时，保留独立高保真 collision backend、显式 simulator 与真实观测下的短 horizon 校正，下一步仍须分别检验 action-conditioned transition。

### 可执行 World Hypothesis 是 Symbolic 分支，不是真实环境替身

纯文本解释容易随失败事后改写，latent rollout 又难直接检查中间规则。一个可反证的中间分支，是由 action/observation history 构造可执行 transition program：先在历史 transition 上 replay，只有通过已见证据的候选程序才用于 provisional rollout。Program generator 拥有 world-hypothesis proposal，sandbox 拥有执行边界，history verifier 判断与已观察 transition 是否一致；真实环境仍拥有下一状态的最终提交权。<!-- source-family:SF-2026-ARXIV-2605-05138 -->

例如日志里全是空闲时的推杯动作，「推就移动」与「未被夹紧才移动」两条程序都能通过回放。下一步若要在夹紧时规划，两条规则才开始分歧。优先在可控环境里补这一类转移，比再回放一批空闲动作更有辨别力。若日志中压根没有夹紧状态，先得补上能记录它的字段和观测，再讨论哪条规则成立。

这条路线用可读、可执行和可反例化换来程序搜索成本、sandbox 风险、历史过拟合与 harness prior。ARC-AGI-3 的作者实验只覆盖 25 个公开游戏、主要每局一次 fresh run，并只解出其中 7 个；固定 API 和公开环境也可能泄露任务结构。规则无法唯一确定、环境开放或程序执行不安全时，应回退 latent uncertainty、显式 simulator 或真实观测下的短 horizon replanning，不能把通过历史 replay 的程序当成真实世界定律。

程序世界也可先从一张图和描述提出，而不已有一段可回放的真实transition：模型先选择2D/3D抽象、初始运动与simulator，再调用分割、几何恢复和render，把画面及时间着色轨迹交critic提出结构化修改，异常trace另走debug。[受限scene-to-program分支](https://arxiv.org/html/2512.11061v1#S3)让几何工具、可编辑初态、执行和视觉复核分别可见，却不能由程序能跑或画面更像认证抽象、隐藏初态和真实动力学。原图/文字、工具输出及版本、坐标/抽象、程序/修改和render consumer应共同保存；critic也可能顺从错误工具，必须另留真实观察与独立反证。<!-- source-family:SF-2025-ARXIV-2512-11061 -->

已知规则的模拟不等从未知物理辨识规律，改后的metric、best-of多候选和不同baseline支持不能合成普遍物理胜出；原fluid/thermo反侧及约十分钟建world也不批准在线实时。全部解析/工具、场景候选搜索、critic/debug、simulation/render和真实验证都付费，可编辑性没有免除错误几何和先验。抽象、tool可信度或净预算失配时，保手工/可信simulator、较宽未知与真实观察下短horizon，不把视觉合理的可执行程序作为已观测世界或安全控制依据。

历史replay失败还可能来自状态词汇本身缺了一种对象或局部情境，而不只是同一schema下的transition rule写错。一个替代分支把对象类型、局部context及其规则行一起保留为可修订假设，用type/row uncertainty指向下一轮真实probe，再让程序候选回放已观察buffer；规划只消费经历史回放接纳的模型，真实执行逐步对照预测，不合即退回探索。[受限ontology-guided分支](https://arxiv.org/html/2607.01531v1#S3)改变的是“应探索哪项抽象缺口”的接口，不是给uncertainty以校准概率或让LLM重新命名世界便获得真值。两次相同输入得到相同输出也不能排除未观测隐藏state，buffer一致不认证未见transition；有限公共游戏、单run与异base对照不能把全部覆盖收益归给本体修订。对象提取、探索动作、程序生成/回放、规划与独立真实验收都付费；抽象、程序或观测支持不足时保手工schema、可信simulator、较短horizon与真实重观测，不由可读程序或已clear条目批准物理提交。
<!-- source-family:SF-2026-ARXIV-2607-01531 -->

程序假设也可以按当前对象状态局部激活，而不要求一份完整transition程序覆盖所有情境：先声明可观察量与提取器，用precondition选择当前可用laws；对每个observable，只让真正给出预测的active laws参与，再拟合它们的组合权重。[受限程序定律分支](https://arxiv.org/html/2510.12088v1#S3)把schema、适用条件、预测支持与组合分开，不是从原始像素自主发现本体，也不使可执行law成为世界真理。缺失预测不该被默补成完整覆盖，law之间条件独立及乘积/score口径未闭时，不能据此发布校准概率或通用融合配方。应共同保存对象/observable定义、extractor、law来源、激活集合与权重，分别验预测、fidelity和真实决策；预设候选plan的排名改善仍可伴较低fidelity，不授开放自主规划。环境实现、LLM prior/程序搜索、拟合、全部rollout与独立结果回归都付费；支持、提取或净质量失配时，保显式可信模型、较宽Unknown与真实观测下短程重规划，不由可读规则、较高rank批准完整动力学或物理安全。

<!-- source-family:SF-2025-ARXIV-2510-12088 -->

可执行世界假设也可以先是一张从视觉轨迹归并的离散状态图，而非完整transition程序：在对象可互换、pick/place严格交替且action/role已有标注时，可用视觉距离选择候选归并，再在着色过程中检查观测到的动作—后继约束和分支上限。[受限视觉抽象分支](https://arxiv.org/html/2509.14460v1#S6)把DINO attention的OT距离用于可行颜色间的选择，所得图还需另训图像到节点的localizer；视觉接近、结构可行与当前图像被正确定位不是同一承诺。原式“同state/action至多一个后继”也不等于文字“同一对节点至多一种动作”，不能把两种约束混成已闭的执行recipe。过度切碎可得到更纯的局部边和更小视觉距离，却失去全图连通性；反过来，枚举路径后只要有一条经真实transition事后验证可行，也只是oracle存在性，不证明部署selector会选中。应分别保存trace/先验、抽象与观测映射、图上可达性、定位错误及实际动作结果，不能把各自分数相乘补出闭环成功率。全部特征/成对距离缓存、着色回溯/网格搜索、localizer训练、规划与真实回归均付费；未见transition、对象身份相关、定位或约束含义不稳时，保原观察、显式手工状态/可信simulator与短horizon实测，不让可导航的抽象图取得物理事实提交权。

<!-- source-family:SF-2025-ARXIV-2509-14460 -->

感知状态要接语言名称时，也可把“怎样形成code”与“怎样把code绑定到名称”放在不同写入通道：一条受限分支冻结投影产生离散地址，用带标签的观察更新地址—名称计数表，并对发生冲突的地址显式split，而不是让语言目标经梯度直接重塑这个投影。[write-protected bottleneck对照](https://arxiv.org/html/2607.08312v1#S3)提供这种绑定替代，仍依赖scripted teacher和有限对象支持；计数confidence不是外部真值，冻结投影也不能在上游表示变化时保证code永久不碰撞。六种Gumbel训练失败只说明受测接口可失效，不证明所有端到端语言grounding必然失败；有限零collapse亦非零概率证书。投影/上游版本、地址/碰撞规则、标签表和实际world-model消费者应共同保存，探索/标注、split及下游回归均付费；绑定冲突、表示漂移或真实预测失配时，保显式标签/可信状态和原连续表示，不由写保护自行批准语义完整、可规划或物理安全。<!-- source-family:SF-2026-ARXIV-2607-08312 -->

隐藏 state 不可直接观测时，程序候选也可以接受软观测检验，而不只做确定 transition replay：先由语言 prior 提出 initial、transition、observation 与 reward components，按真实 action 推进粒子，再用候选 observation 与实测的 distance kernel 更新 belief，并以该候选 filter 后 belief 下的 expected log-kernel 排名。[Pinductor 的有限 MiniGrid 对照](https://arxiv.org/html/2605.13740v1)支持这种候选修订接口，score 却不是 marginal likelihood、ELBO 或校准的真实 posterior；reward/termination 只经局部诊断进入修订，不由观测分数认证其正确。无 hidden-state label 也不等无结构先验：空间/API、任务描述与人工选的成败轨迹已经限定候选，低 entropy、委员会分歧或较高 score 都不证明唯一辨识。程序/API、粒子重播、rejuvenation、planner 与真实交互全部计费，少交互的配置仍可能墙钟更慢，真实模型加近似 planner 也不是最优 policy oracle。先验、观测支持或预算不合适时，保留显式模型/可信 simulator、短 horizon 实测重规划与更宽不确定性，不让自诱导 belief 或想象状态取得真实环境的提交权。<!-- source-family:SF-2026-ARXIV-2605-13740 -->

可执行状态与它的文字 readout 也应分开验收：由程序维护 belief、预测 action 后果并在真实 observation 到达后修正，再由 render 接口给 planner 提供候选后果；训练轨迹的局部残差检索可以只修 readout，而不改变内部状态更新。[PatchWorld 的受限对照](https://arxiv.org/html/2605.30880v1)中，这样修补提高一步文字匹配，却在同 planner 的多环境汇总中降低任务成功率，说明 observation fidelity 不能替代决策效用。反侧并不支持简单的“文字都坍缩”解释，也不证明程序优于所有 LLM predictor；有限 replay 一致仍不能唯一辨识隐藏动力学。程序诱导、反例修订、全部 replay、残差存储、候选生成与 reranking 都要计费，预测模块不用 LLM 不等整条规划免费。状态或 readout 失配、候选分差不足时，保留默认策略、显式 simulator 与真实观测下的短 horizon 重规划，不由更像真值的文本批准真实动作。<!-- source-family:SF-2026-ARXIV-2605-30880 -->

共享隐状态还可同时承担数值预测和文字生成，而不把文字只当外置解释：同一步先由LLM的summary tokens与数值共同形成Bayesian posterior，再让latent分别条件数值decoder与LLM prefix decoder。[受限LLM-integrated state-space分支](https://arxiv.org/html/2510.20952v1)用一个latent接口耦合两种观测，但没有外部action的passive forecasting不是可供反事实控制的action-conditioned world model，文字连贯也不证明事实、latent语义可辨或后验已校准。低维容量与文字/数值loss权重会互相牵制；同一LLM每步encode/decode两次，按时间single-step stateful训练不能冒称长BPTT或latent overshooting已实现。两个局部时序任务、不同horizon训练协议及十个prior states的定性方差，不提供任意多模态forecast或coverage保证；更大模型也可因瓶颈和目标配重反退。全部双pass、状态/ELBO训练、调参和独立两类输出评价均付费；观测支持、容量或事实效用不合时，保数值滤波/预测器、独立文字readout与真实观测修正，不让共享latent批准可信解释或真实行动。

<!-- source-family:SF-2025-ARXIV-2510-20952 -->

隐状态估计也可以只替换滤波器的预测模型，保留已知传感器的观测修正：为每个sigma点维护按索引连接的历史，让学得的history-conditioned dynamics分别预测，再用Gaussian矩近似汇总，并以已知measurement model和噪声完成更新。[一项受限模型—滤波分支](https://arxiv.org/html/2509.04213v1)因此把动态预测与sensor consumer分开，换sensor无需重新训练该预测器并不等于认识任意未知sensor或无需完整state/control训练监督。同索引sigma-history的连贯性/充分性是模型假设，不是真实多条trajectory，矩近似也不认证belief校准；原patch配置与归一分母约定未闭，不补执行recipe。全sensor切片未普遍优于原滤波，去已知运动学integrator反退，又限制了收益归因；模拟参数筛选和手调噪声不授真实新系统外推。合成/状态标签、预训、全部sigma-history前向、噪声调参和观测/真实回归全计费；history、已知观测模型或预算失配时，保留简单运动学/已知模型滤波、扩大不确定性并重新观察，不把学得预测或较低局部误差当真实环境提交与动作安全权限。
<!-- source-family:SF-2025-ARXIV-2509-04213 -->

若transition和observation能模拟却难以求density，也可以直接学习后验更新器，而不先把学得score当likelihood：从候选prior生成state—observation对，以独立噪声训练条件采样map，真实观测到达后再读取它。[受限生成滤波分支](https://arxiv.org/pdf/2511.04552v1)每步重训该map以跟随predictive prior；预训一次则需把history或前步belief压成summary，并检验stationarity、训练支持与summary充分性，通常得到的是partial posterior而非完整Bayes更新。未知参数还可按最新的其他block值轮流读取学得conditional maps，但各map近似可用不证明它们兼容同一精确joint或整条链已混合，不能把短trace和局部coverage升级为一般采样证书。其证据限单变量状态模拟，极端尾部被筛、部分coverage及参数反退，reference近似也非真值；原伪码还省必要参数，不作完整执行recipe。全部模拟、summary选择、大网络预训或逐步重训、重复采样/burn-in和独立后验/任务回归均付费；支持、充分性或校准失配时，保解析/可信数值滤波、较完整history与更宽belief，不让可快速采样的隐状态取得真实观测或controller权限。

<!-- source-family:SF-2025-ARXIV-2511-04552 -->

近似belief还须按怎样使用reset来验：从历史只采一次latent再连续推进，需要它足够接近真实latent后验；每一步都按新history重新采样的模拟过程，则可在额外horizon/覆盖条件下依赖较弱的一步observation分布匹配。两者不是相同近似，下一观察相像并不识别潜在状态，错误latent也可能到后面才暴露。[受限POMDP分析](https://arxiv.org/html/2511.20870v1#S3)用可控latent/emission sampler和真实观测的独立holdout比较候选belief，但要求真候选在有限集合、可分辨性、判别器可学与采样支持，不能从任意真实trace免费恢复state。候选pair的多分类器、重复模拟和分布外history覆盖全付费，近似两阶段选择还可能先淘汰真候选；应共同保存reset语义、history人口、候选和holdout，分别验一步分布与后续策略return。识别、覆盖或预算不合时保较宽belief、可信simulator与短horizon实测，不由局部TV或较少真样本批准任意世界模型、因果latent和物理控制安全。<!-- source-family:SF-2025-ARXIV-2511-20870 -->

已有transition与observation密度时，也可直接迭代整条trajectory的近似posterior，而不每次重训一个采样map：在ELBO目标之外约束`KL(q_new || q_old)`，用新旧density的几何混合形成一次受阻尼更新。[Proximal Approximate Inference首版的受限推导](https://arxiv.org/html/2511.15409v1#S4)再让同一joint按forward或reverse Markov conditional分解，保边缘一致性与归一后得到双向消息递归。联合KL包含边界边缘项，以及按新边缘加权的各conditional KL，不等逐时刻无权求和或每步各用完整预算；posterior conditional也不是原transition本身。Forward分解仍可先向后累计未来观测，再向前求边缘，因而离线smoothing不因递归方向名称取得onlinefilter权限。

可算性还须另付近似代价：Gauss-Markov family与二阶统计展开把消息变成矩阵运算，矩/积分可得、precision正定与共同支持都需核验，多峰/尾部信息不由KL自动保留。原自动damping伪码要求达到KL边界，但约束本可不活跃，旧posterior已为目标时便无正半径等式root；不把条件density推导升级成所有近似递归都可收敛的配方。随horizon线性只描述固定维数下一次消息pass，外层迭代、damping试算、quadrature与矩阵状态都计费；本稿未给生产速度或后验校准的实测证据。密度、曲率或数值支持不足时，保已验解析/数值滤波、较完整history与更宽belief，限制或停止近似更新，不让受阻尼的推断状态冒充新观测、已学得可控动力学或物理执行许可。

<!-- source-family:SF-2025-ARXIV-2511-15409 -->

快速生成候选状态与判断真实观测支持哪个候选，还可由不同模型承担：用带真实state/action/observation的模拟转移训练条件生成器，再以相同noise和condition下ODE teacher的终点蒸馏单次sampler，供粒子与树扩展消费；另一个score评估当前观测。[受限生成式规划分支](https://arxiv.org/html/2606.19729v1#S4)将T/Z采样速度与belief权重资格分开，单次采样并不等于已得到可比的观测density。若对比loss只在每个state/action行内区分observations，任意state-dependent行offset不改loss，却会改变同一观测下跨states的particleweights；例如两种等先验状态对「看见杯子、没看见」都打 `(0,0)` 分；第二行改成 `(5,5)`，两行内部归一后依然各半。若把「看见」列的原始分数取指数当似然，两粒子的权重比却从 `1:1` 变成 `1:exp(5)`。温度只改锐度，不能消这份自由度，故经验score不自动取得Bayes likelihood权限。应绑定状态/codec支持、teacher与蒸馏目标、score归一人口、particle/tree预算和真实反馈，分别验采样、filter校准与最终任务。模拟先验、全部采样器/评分训练、造数、树搜索和真实controller均付费；网络采样倍率不是全planner倍率，规划时限与policy直接出动作也不能混比。支持、跨state校准或净任务收益失配时，保已知观测模型/可信simulator、更宽belief与短horizon实测重规划，不让快采样或集中粒子批准真实后验、物理安全和控制deadline。<!-- source-family:SF-2026-ARXIV-2606-19729 -->

参数不确定性也可以直接进入学得的transition接口，而不先选定一组摩擦或形状再规划：用模拟器已知参数与reward学习共同latent，维护多份参数假设和动作—观测历史，再用带known/unknown mask的同一flow模型提出belief更新、动作与下一观测。滤波时还须阻断生成粒子之间以及经known token绕行的通信，避免把多个样本坍缩成同一个答案；部署更新的是参数belief，不是在线重新训练权重，也不因此得到真实后验校准。

[PLUME的有限操作对照](https://arxiv.org/html/2606.11396v1)支持这条联合接口，但point/no-belief或其他消融在部分任务更好，失败过滤与规划预算也限制归因。用inverse-dynamics loss近似轨迹likelihood、再按事后调阈值停止，只是经验OOD启发式；valid条件下的距离和少量真实接触不能代签全部执行成功或物理安全。模拟参数/失败数据、表示与历史训练、全部particles/候选rollout、阈值调节和真实观测回归均付费；参数支持、观测或预算失配时保留多个假设、已知模型/可信simulator与短horizon实测重规划，不让想象分数取得真实环境提交权。

<!-- source-family:SF-2026-ARXIV-2606-11396 -->

状态分路也可以保持相同的预测时间单位，而不先划分快慢层：从相邻 structure 表示的差经 inverse-dynamics 瓶颈提出 latent action，只预测下一 structure residual；content 路径维护历史，再由 structure query 读取 content 与初帧特征，融合成下一视觉表示，rollout 后继续回写 content。[受限双路径预测](https://arxiv.org/html/2605.15725v1)改变了目标与消费者分工，不保证瓶颈已去净 appearance、content 不含 motion，也不把 latent action 直接变成机器人命令。固定 structure 表示或同 IDM 的 cycle-transfer 仍是同源诊断，camera motion 被移作手臂运动等失败说明循环好不等物理可行。下游另有动作标签、adapter 和再训练；若规划评价每迭代实际执行 GT candidates 再择优，更不能作为部署时仅依靠预测的闭环能力。冻结 encoder/RAE、双路径、rollout 训练、动作适配和全部试验均计费，容量与目标联变不授唯一解耦因果。内容迁移、动作绑定或真实结果失配时，保单体 predictor、专用 dynamics/可信 simulator 与短 horizon 实测，不由表示解耦或低循环误差批准物理行动。<!-- source-family:SF-2026-ARXIV-2605-15725 -->

预测状态还可以先是手、物体与背景的分割mask，再由另一模型恢复RGB，而不让同一predictor同时学习动力学和外观。[受限两阶段分支](https://arxiv.org/html/2607.04546v1#S3)用较大模拟数据训练action-conditioned mask dynamics，再用少量真实数据对齐mask，并另训真实图像renderer；模拟数据优先覆盖动作范围，真实数据承担mask分布与外观接口，不等于两类误差已完全解耦。三类颜色没有实例身份，遮挡又缺depth，因而长rollout仍会丢物或漂移；自产mask回写也不是重新取得真实观察。少量单关节扰动与像素/感知指标只能分别验证局部动作响应和画面，不能认证接触、真实物理或安全控制。分割、模拟校准、两模型训练与连续两次diffusion都付费；mask支持、相机或误差累积不可靠时，保真实重观测、较短预测及原单体/可信simulator，不由清晰结构批准物理状态正确。 <!-- source-family:SF-2026-ARXIV-2607-04546 -->

### 把 Reason、Execute 与 Render 拆成不同状态责任

Video generator 直接预测 pixels 时，视觉连贯性与可执行 state transition 混在同一 latent state；coding Agent
直接生成每一帧又会把高频确定性更新变成长链语言推理。一个实验性分支让 Agent 只在低频修改 executable
mechanism，由代码推进高频状态，再让 video model 渲染 observation：

```text
high-level intent / diagnosis
→ coding agent revises executable mechanism
→ deterministic state transition S_exe
→ addressable visual proxy S_vis
→ video renderer
→ observation and next revision
```

低分辨率 entity、camera、pose、trajectory 与 spatial relation proxy 是 state-to-render interface，不是世界真值。
这条分解获得可编辑机制与高频执行，却新增代码安全、state/proxy drift、renderer inconsistency 与 recovery 问题。
当前证据只有小规模 gameplay data 与 qualitative 结果，没有 real-time、causal fidelity 或完整 open-world simulator
证明；简单动力学或已有 simulator 仍应使用显式环境模型。

另一条较弱分支只把观察解析为可编辑object记录，再由LLM提出轨迹、修改初帧，并将这些描述交给视频生成器。[CWMDT的有限对照](https://arxiv.org/html/2511.17481v1#S3)分开了对象属性编辑与后续画面生成，却没有上面可执行机制/真实transition的权限：估计的深度、object JSON和语言传播都可能错，输入压缩成文本也不保证数值轨迹被精确消费。观察revision、对象/坐标来源、编辑请求、生成轨迹与实际视频条件须共同保存，分别核编辑支持、画面一致性和真实物理结果；相似度、motion分或judge偏好不认证因果digital twin。感知/分割、所有LLM提案、初帧编辑、视频适配与候选生成/独立回归均付费；状态、物理支持或净预算不足时，保真实观察、显式simulator和原未编辑记录，不由可控画面批准环境事实、控制执行或安全调试。

<!-- source-family:SF-2025-ARXIV-2511-17481 -->

可执行世界若要边走边扩展，还须分开语义前沿、几何驻留和已接受的世界记录：先沿预测路径准备计划，再在更近范围编译几何；eviction 只释放实现，重访读取保留的计划、对象变更、边界与兼容 generator/asset 版本。[WorldStream 的受限构造](https://arxiv.org/html/2610.28827v1)让邻 tile 共读已接受边界，后台结果在安装时核 source revision 与当前 target，防止旧编译覆盖新编辑；dense 参数化内容被单独编辑后还须提升为显式对象记录。它没有学得未知物理，有限预算也不使累计记录恒定；route readiness 排除浏览器安装，语言测试未证明完整 edit–evict–revisit。规划、校核、资产、编译、存储与重建均付费，版本、边界或修订不合时保留已接受记录、拒绝旧结果并回到较小区域/显式 simulator，不让可重访画面或 backend 就绪替完整交互签字。<!-- source-family:SF-2026-ARXIV-2610-28827 -->

在规则已声明的交互里，还须约束render之后的反馈：先由rule ledger结算event，再以typed script和空间preview指导冻结视频生成；VLM从clip读到的可见变化只有与已结算规则相容才可进入下一turn，冲突只记作rendering inconsistency，不倒写规则。[相同初图与action、隐藏值不同的twins](https://arxiv.org/html/2610.26811v1#S4)能检查这种分权是否真的产生两个所需结局，单clip成功不够。规则与expected outcome同源、有限人审和仍有错误都限制结论；这不是学得未知物理规则。Ledger/编译、preview、视频与反馈检查计费，rule或观察资格不足时保留显式simulator、可信原state或停止回写，不让生成clip取得新的事实与动作权限。
<!-- source-family:SF-2026-ARXIV-2610-26811 -->

## Action 接口：从命令条件到可验证后果

回到推杯子的例子，“向右”必须落到坐标、时长和名义轨迹，执行器还可能没有完整实现它。以下分支先区分训练监督与上线后果查询，再展开动作表示、几何条件和接触观测；共享接口降低翻译成本，不会自动扩大已验证的动作支持域。

以一维位置为例，夹爪位于 3 cm，命令「到 5 cm」此时可改写为「向右 2 cm」。执行前若已滑到 4 cm，重发同一绝对目标只差 1 cm，重发同一增量却要去 6 cm。即便都按 3 cm 这个起点发出，碰到阻力后也可能实际只到 4 cm。要分清参照状态过期、预测器没学会两种写法等价、执行器未走完这三种错，必须同时保留换算时用的状态、下发值和实测终点。

同一条命令轨迹也可能有两种数值表达：给定当前状态，绝对关节目标与相对增量可以相互换算，但学到的转移函数不一定给出等价预测。[一组受限的跨编码对照](https://arxiv.org/html/2609.23252v1#S5)固定轨迹和状态，改写动作输入后，后继检索与候选动作排序仍会退化。两种表达共同参与训练可以恢复主指标，最差情形的一致性却要另验；多步实验每跳仍给真实动作和状态，也不是闭环验证。只有给定信息足以重建、命令语义不变并通过跨编码及多步尾部回归时，才把另一种编码交给同一预测器；否则保留已验证的原接口及真实反馈，不把动作可换算当作预测正确或执行安全。<!-- source-family:SF-2026-ARXIV-2609-23252 -->

动作后果也可以只作为训练信号，而不成为部署时新增的想象环：同一on-policy轨迹已经提供执行动作及真实next observation，可在同一policy上分别对action与后续observation计算目标，因果attention使action位置看不到后续observation，辅助loss仍更新共享policy参数。[PaW的受限对照](https://arxiv.org/html/2606.02388v1#S3)用选择过的transition、减轻低概率噪声压力的观测loss和按reward调节的权重，保留普通动作推理接口；这不同于上线时逐候选调用worldmodel。额外序列和辅助优化仍计费，直接改用CE可低于原RL，一步监督与重复rollout也不解决长程误差或覆盖不足。真实transition收集、所有训练token与独立任务回归须共同预算；噪声、return尺度或辅助任务失配时，保留原RL目标、真实反馈与显式短horizon预测，不让“没有额外forward”变成无成本或已辨识动力学的保证。<!-- source-family:SF-2026-ARXIV-2606-02388 -->

规划与观察生成还可在同一训练栈中共享理解条件，却消费不同的未来支持：理解与flow规划共用attention、分开FFN，再把理解hidden和动作交给视频生成器；训练动作条件可混合GT与一次去噪提案，部署则读取模型自己给出的轨迹。[UniUGP的有限分支](https://arxiv.org/html/2512.09864v1#S3)把这份条件交接显式化，不因联合loss或CoT文本就获得causal world model。Teacher用未来计划造CoT与部署当前可见证据不是同权限，必须保造数/训练各stage、GT-v自产比例、动作坐标及生成/规划checkpoint，另验动作偏差如何传播到未来。Open-loop轨迹误差/碰撞代理、视觉质量和语言judge不替closed-loop控制；原CoT/动作不一致、若干指标反退与long-tail split资格仍保留。全部teacher/人工、四stage双expert与视频训练、动作/生成采样及独立真实闭环验收计费；支持、条件一致性或费用不合时保模块化planner、短horizon/真实反馈与可信controller，不由联合视频、未来文字或可关generation批准安全、真实因果和移动实时。<!-- source-family:SF-2025-ARXIV-2512-09864 -->

动作条件还需要数据揭示不同动作的后果，而不只是有一列action标签：近确定性expert轨迹可能让模型忽略命令、继续生成专家式未来。[AIM的受限分析](https://arxiv.org/html/2610.27387v1#S3)比较给定action与按同一policy边际化时的真实transition预测误差，把差额上界写为该状态—动作分布的conditional mutual information；这不是固定训练集对所有evalpolicy的能力上限，也不保证高信息就有正确动力学。采集因而可优先探测已有行为附近尚未解释的action consequences，再逐步扩大覆盖，而非只堆更多成功示教或孤立失败样本。

实际分支用学习的inverse/behavior/state密度重标replay，再以保守RL选择下一批真实交互；固定state分布、精确density和support条件下的bandit改善，不自动转成sequential collector的单调保证。有限模拟中end-effector预测改善仍伴物体后果难题，部分无重估/单reward项反而更好，trajectory效率不等全费下降。全部密度/critic/world训练、采集重置及独立evaluation均计费，预测互信息也不能靠自产画面自证；分布支持、density校准或动作后果不足时，保留原数据/显式simulator、短horizon真实反馈与独立controller，不由高信息分数或更大数据量批准行动。<!-- source-family:SF-2026-ARXIV-2610-27387 -->

跨 domain 训练还可把动作 schema 写成语言条件：用固定 template 保留数值、方向与域语义，由同一 language-model predictor 读取视觉 latents 和这些文字，预测下一 latent；没有动作标签的图像编辑或视频变化描述也能提供同一文本入口，但它们不因此成为可执行 action 或等价因果干预。[LaLa-World 的受限接口](https://arxiv.org/html/2610.27851v2)统一的是条件表面，不是物理单位与执行器：CEM 仍可在数值空间选候选、文字化后评分，再将原数值交 controller；若把多个 substeps 先求和再均摊，步内变化已经丢失，须单独验 transition/执行偏差。有限多域与措辞干预支持这个替代接口，不由较低 latent loss、定性 future 或短 horizon 平均分授任意自然语言控制。标注、LM/encoder 训练、所有候选 rollout 与重新观测均计费；动作 frame/时间尺度、文字歧义或长程支持不清时保留原数值 condition、专用短时 dynamics 与可信 simulator，而非让语言描述或 latent 规划分数代签物理动作。<!-- source-family:SF-2026-ARXIV-2610-27851 -->

没有逐步执行日志时，交互条件也可由不同资格的数据生产，而不把所有视频变化都叫真实action：固定camera下由start-end图像编辑构造变化，动态camera下从首帧自由生成片段；真实gameplay则经切段/动作边界和质量过滤，估计相机，再以相邻caption的语义差提出interaction label。[GameCraft-2完整报告的新增披露](https://arxiv.org/html/2511.23429v1)把这些派生支持接到不同消费者：键鼠沿camera参数/Pluecker token路径，自由文本由MLLM解释后注入。合成端点、估计pose与caption差都不是实际动作的因果记录，不能由控制端口齐全认定环境已学会真实响应；应共同保原片/合成来源、camera资格、标签producer与条件映射，不补未披的精确变换。

交互验收还要把是否触发与触发后的质量分开：其InterBench在Trigger为零时将后续五维全部置零，因此这些维度的全人口均值也含启动机会，不是独立的成功后质量；手设ordinal聚合更不等真实物理概率。应另报完整分母、触发率、条件质量与judge身份/校准，保不触发、错误触发和长程漂移，不从Physics或EndState名称批准真实动力学。少量图像/闭门子集、不同底座/推荐采样费及部分FVD/动态程度反退只支持有限交互代理，未给独立模块因果或多阶段执行保证。游戏/teacher/MLLM与相机/标签制备、四阶段训练、全部sink/local历史与prompt变更的KV重算、解码和独立交互回归都付费；支持、judge或长程状态不合时，保短片/明确camera条件、可信simulator与真实观测，不由新指令响应、连续画面或局部FPS批准可玩世界和安全行动。

<!-- source-family:SF-2025-ARXIV-2511-23429 -->

一个action向量也不必在整帧产生同样影响：局部离散事件与连续ego-motion可以通过不同条件通路消费。先把latent重排成每个空间位置的时间序列，让局部视觉feature查询离散事件tokens；连续控制则与相应时间窗的feature融合，再做时间attention，最后把两路残差加回原生成器。它把“哪些位置响应哪类控制”变成可学习接口，不是已有显式物体mask、真实作用区域或动作因果的保证。

[SCOPE的短片对照](https://arxiv.org/html/2605.23345v1#S3)支持该分支的局部价值，但跨模型baseline先把telemetry经Gemini译成文字，不能把整段差额都归因架构；同telemetry的global-injection消融才提供较窄对照。双通路、端到端finetuning、动作标注/归一化和CFG采样都计费，合成初帧的五秒响应不等持久world state或真实physics。动作支持、局部响应或长程状态无法验证时，保留全局/单条件生成、短horizon与显式simulator，不把稳定画面或可控外观交成真实行动许可。<!-- source-family:SF-2026-ARXIV-2605-23345 -->

多个主体还可能共享同一帧，却各自消费不同控制流；把所有按键拼成一个向量，却未显式给出身份对应，换位或遮挡后便可能把动作交给错误角色。一条[受限双玩家分支](https://arxiv.org/html/2607.12592v1#S3)为每位玩家预置角色画像，由冻结CLIP产生identity条件，先让video queries读取这份条件，紧接着注入该玩家的按键，再串行处理另一玩家。画像身份、控制流所有者与屏幕位置因此是三个对象；这里的条件先后次序只提出可学习绑定，不是确定性的对象地址、权限或任意遮挡下的身份保证。局部因果键盘窗口还必须与VAE时间压缩、输入捕获和chunk边界共同验收：chunk内双向生成以及未闭的压缩细节，不能由一个local mask升级为逐帧零未来输入或低交互延迟；FPS也只是生成吞吐，不是输入到画面的deadline。只覆盖单游戏、两位可区分角色及input-asymmetric动作的VLM评价，不能认证对称动作、精细规则或N玩家稳定；串行追加identity→keys子块更会增加计算与数据支持压力。画像编码虽可按会话复用，游戏数据、全部训练/蒸馏、每玩家条件注入、流式KV/视频解码和真实输入响应回归仍付费。身份、时钟或长期漂移不合时保显式角色—输入映射、较短生成与原规则引擎，不让可控画面自行取得环境事实或动作提交权。<!-- source-family:SF-2026-ARXIV-2607-12592 -->

当一个video latent压进多帧时，条件token有效还不够：局部事件可能在这些源帧之间变值，把状态平均后就丢掉变化次序。一条[受限交通信号控制分支](https://arxiv.org/html/2611.00596v1)保各source-frame slot的状态，并用相机投影的区域mask限制该条件支路的直接写入；首latent只有一帧时重复初始状态给各组，不把空槽补成额外观察。这里限定的是条件的时间身份和直接作用支持，不保证后续跨视角/层传播不影响区域外，也不让signal schedule自动与actor轨迹一致。专门分支未被独立消融验证，整体生成指标不能替逐帧事件正确性签字；投影标定、slot/区域维护、额外attention和训练全部付费。压缩约定、标定或条件同步不足时，保更细时间粒度、原条件通路与显式场景校验，不从可编辑画面批准真实动力学或闭环安全。<!-- source-family:SF-2026-ARXIV-2611-00596 -->

控制相机走向与控制主体动作也不必只靠不同旁路注入：可把视角类别、动作和相机分别编码成有时间身份的 tokens，与视频共同参与 attention，让文字只描述场景构成。[一组受限交互视频对照](https://arxiv.org/html/2610.33169v1#S4)中，同一路径在自由漫游与第一人称下有不同运动语义；动作与相机信号联合使用，也比把全部运动归给任一条件更能兼顾局部响应与几何稳定。跨帧关联还可读取这段区间内的控制次序，而不只比较端点，补充普通时空位置；这只是 attention 的条件偏置，不是已辨识的物理 transport。控制标签主要由估计相机反推，联合训练也混有单条件与无条件样本，不能由端口分开就宣称真实动作已解耦。默认双向生成与另训因果变体须区分，视角切换高分另依赖切换样本；伪标、混合训练、额外 token、历史与完整生成评分均计费。视角、动作支持或总质量失配时，保留独立条件通路、已校准相机和较短生成，由真实观测及 controller 验收，不让可控画面或视频评分批准物理闭环。<!-- source-family:SF-2026-ARXIV-2610-33169 -->

第一人称生成还可把完整身体轨迹分成两种粒度消费：整段head/root与关节条件经全局投影调制生成层，每帧pose另成有时间身份的tokens供视频cross-attention读取。[EgoControl的受限分支](https://arxiv.org/html/2511.18173v1#S3)因此同时提供区间级运动背景与逐帧姿态，而不是把相机运动当作全部肢体动作；两条通路并不保证各指标都更好，也不使mocap条件成为从当前视频自主辨认的未来。未来条件可见性、序列长/时间网格、变换方向/参考坐标、关节及Euler约定应共同保存，差分变换不自动获得任意worldbasis不变性，整体flatten也不能免验变长接口。相机估计后scalealign与稀疏可见手臂mask只测代理响应，不认证真实关节、接触或环境后果；不同历史FPS/分辨率和预测终点亦不能拼作同预算对照。全部动作采集/codec、双支路适配、完整CFG视频采样与独立人体/观测回归均计费，短期画质与少量selfrollout不授长程可控或实时。坐标、动作支持或净质量失配时，保已校准轨迹、原单条件模型/短horizon与真实观测，由专用controller验动作，不由可控第一人称画面批准物理真值、安全和任意身体泛化。<!-- source-family:SF-2025-ARXIV-2511-18173 -->

异构动作共享预测器时，还可以先分开离散身份与连续作用坐标，再让动作元素与视频tokens共用原骨干的位置几何：joint身份对应可见位置，camera命令借canonical位置标识方向，force则以同刻head/tail偏移编码。[UniAction的受限分支](https://arxiv.org/html/2610.32977v1)将坐标映到VAE/token尺度后共用3D RoPE与self-attention；这统一条件接口，不把图像位置或伪位置升级为已标定物理单位。不同动作元素数还会改变共同softmax中的质量：对视频query的每个action-key logit加log(Nref/N)，可把action总未归一质量写成Nref乘平均exp(logit)，保留action内部相对权重；它只消显式count因子，不能消除新增元素改变的平均兼容度、视频key总量或真实控制差异，零元素分支也不能由这条式子补齐。训练与推理须共同采用该校正，不能只在部署插入；追加新身份仍需学习，并非随机token已带语义。有限联合训练支持四类共享，camera的原条件LPIPS、人评手部质量与去校正的手部消融有反向取舍；tracker/flow/去drift相机评分只验代理响应，合成初帧上的少量组合不授真实动力学或任意控制。标注与坐标制备、原视频预训、全部动作/视频交互和适配、生成及独立行为评价均计费，单denoise-forward增量不能当全视频净延迟。坐标、元素数或动作支持失配时，保独立条件通路、专用预测器与显式simulator/真实反馈，不由共享attention批准物理动作。
<!-- source-family:SF-2026-ARXIV-2610-32977 -->

跨 embodiment 时，action 还必须先通过统一但可追溯的 schema。把 joint value、URDF、camera 与 timing 映射为 action-conditioned video，能让异构真实/仿真轨迹共享训练接口；它统一的是 conditioning protocol，不是物理语义或控制权限。模型可以提出 rollout，真实 controller 仍拥有动作提交；schema、geometry 或时钟不匹配时，应回退对应 embodiment 的专用 dynamics 或 simulator。

<!-- source-family:SF-2026-ARXIV-2609-12036 -->

异构条件还可以分别投影后，在chunk级自回归视频denoise中按action类型选择gated experts，并对历史块独立加噪。[Astra的受限分支](https://arxiv.org/html/2512.08931v1#S3)让camera、robot与key等输入共享预测骨干，但各schema/模态投影和时间支持仍须保留；历史压缩与加噪不是保全全部状态，模型响应条件也不等真实反事实控制。应保存动作单位/坐标、history噪声、causal读边和expert路由，分验各动作响应与长期漂移。

原Table2与附录baseline行口径冲突不合成统一胜出，部分质量反侧和不同条件人口保留。全部视频预训/动作适配、历史编码、各块AR/denoise和独立控制回归均计费；20fps文件格式不是端到端实时生成。Schema、历史或净质量失配时，保专用条件模型、较短rollout和真实观察，不由共享expert或流畅视频批准完整world state、物理执行与实时SLO。<!-- source-family:SF-2025-ARXIV-2512-08931 -->

行动计划与视觉生成也可共享训练目标，而不组成推理闭环：[UniDrive-WM 的 plan-first 接口](https://arxiv.org/html/2601.04453v1)把 plan tokens 放在 image tokens 之前，让后者消费计划，联合视觉监督更新共享参数；它不是先生成未来图像再送回 planner，更不证明计划具有物理因果资格。训练目标与 decoder 配置须一起比较：Eq11 的 flow-matching 与随后 deterministic reconstruction 口径不能当作唯一可执行 loss，AR 的 192×128 与连续生成的 256×256 也不是纯 decoder 匹配。有限设置中 L2/box collision 改善仍伴 mASE 反退，不能由开放环指标或 Bench2Drive 闭环签发真实道路安全。8 H200、16-step history、LoRA 及 visual head/训练费用限定了采用条件；共享监督损伤规划或总账不合算时，保留专用 planner、reactive 真实观测和原 action schema。<!-- source-family:SF-2026-ARXIV-2601-04453 -->

共享历史也可以交给两个独立的连续预测消费者，而不先把未来画面生成完再规划。[一条受限分支](https://arxiv.org/html/2506.24113v1)以同一历史表示提出连续轨迹和下一帧，视觉分支另读取预测或外给的下一步motion；仅需轨迹时可以跳过视觉采样，但不免联合训练与状态编码成本。为让下一次预测见到部分自产误差，训练可周期性地从noisy样本和当前velocity作一步clean估计，再把它放入后续context；这份历史不是从纯noise跑完整部署采样器所得，有限展开也没有消除全部训练—推理错配。应分别绑定两条输出的目标时间、action来源、history生成方式与梯度边界，并独立验视频、轨迹及真实行动结果；画面长、轨迹短时误差低或共同loss下降都不构成物理辨识与动作许可。Codec、双head训练、额外forward和全部采样/回归均付费，有限history、自产误差或控制质量失配时，保留真实观察、专用planner、已验视频模型与短horizon反馈，不把模块计时或共享表示签成完整实时闭环。
<!-- source-family:SF-2025-ARXIV-2506-24113 -->

共享监督之外，还可以把生成的未来观测回送训练中的planner，而不让在线动作路径每次都运行视频生成器。一条受限分支由LLM不同query分别形成waypoint与world条件，视频generator消费后者；单步联合训练后，冻结generator，在短展开中把预测视频再次送入感知/语言路径，让生成损失继续更新planner。这是训练期的自生成feedback与参数适配，不是已经执行的未来观测，也不同于plan-first只让image消费计划。<!-- source-family:SF-2026-ARXIV-2604-08719 -->

[LMGenDrive的有限驾驶对照](https://arxiv.org/html/2604.08719v1)在线只输出planning并丢弃diffusion，离线视频路线才持续自回馈；两者的费用、累计误差与验收人口必须分开。移除world query/generator联变、相同iteration不等相同FLOPs，故不认证视频监督唯一因果；长horizon生成会漂移，CARLA闭环DS不授真实道路安全或最坏deadline。预训视觉、联合与多步训练、离线视频、真实观测和controller全部计费；生成反馈失配、规划回归或成本不合算时，保留专用planner、原联合监督与短horizon真实反馈，不把好看的未来帧交为事实或动作许可。

给定运动条件的生成器还可以由独立producer供值，而不是要求用户手写每个camera pose。一个分支将图像和语言汇聚为camera-context表示，条件DiT在Euclidean pose序列上提出可能的轨迹，再将转换后的camera条件交给视频消费者；训练以Haar多尺度的预测—目标差赋不同权重，倾向保留整体运动、减少局部抖动。这是轨迹分布与渲染的接口分责，不是辨识唯一SE(3)运动、观测真值或可执行动作；CAM供值与learnable embedding的精确连接未闭，不发布完整recipe。<!-- source-family:SF-2026-ARXIV-2604-09201 -->

[CT-1的受限对照](https://arxiv.org/html/2604.09201v1)以伪pose/VLM标注和人工caption建立训练支持，以两专家共同接受generated video作100例评价，不能用它独立认证轨迹物理正确；81.6相对64.9是16.7个百分点，而动态程度仍有反退。轨迹训练、频域损失、全部pose生成和后续视频采样共同计费，单GPU13step轨迹22.81s另有49frame视频429.02s，不是实时控制或免开销插件。标注、camera转换、语义或运行预算失配时，保留给定已校准轨迹、原视频生成器或显式simulator；动作权限和物理安全仍由真实controller验收。

轨迹供值正确，也不表示生成器能消费任意大的相邻camera步长。若原模型更熟悉小步视点变化，可在同一路径插入pose，用冻结的原生成器先生成dense参照，再在共享camera pose处比较稀疏候选，而不是把不同采样率的同序号帧直接配对。[受限自teacher分支](https://arxiv.org/html/2610.33566v1#S3.SS2)用对齐后的深度/feature差与另外的重投影、轨迹跟随代理构造偏好，离线更新视频模型；逐阶段加大步长时仍保留较小步支持，避免只训最难条件挤掉原能力。

Dense画面仍是生成参照，不是新增真实观测；共享camera pose也不保证动态物体处于同一时刻，更不能消除teacher偏差、单目scale或geometry估计错误。逐frame对齐、内部几何一致与是否跟随给定轨迹应分别验，静态画面可能重投影误差小，画面更动也不等跟对了条件。所有dense/student候选采样、外部geometry/codec求值、偏好筛选与累计训练均付费，同训练step不等同总预算。模型、路径密度、动态场景或代理支持失配时，保给定已校准轨迹、原小步模型与短horizon/显式simulator，不由self-distillation、局部camera指标或生成视频签发真实worldstate、动作许可或净效率保证。<!-- source-family:SF-2026-ARXIV-2610-33566 -->

多个相机的未来观测还可以用不同接口消费异质条件，而不把所有信息混进一个text prompt：未来自运动的velocity、curvature、roll/pitch经时间对齐进入动作调制，camera标定作为附加embedding，检测得到的周边对象与道路控制分别进入cross-attention，appearance文字保留独立分支；跨view与time的交替读取让这些条件共同影响视频预测，但分支分开不证明几何硬一致或无串扰。应同时标识history、future kinematics、camera和scene-control来源；这些是候选模拟条件，不是已执行动作或真实未来。[必要模型说明](https://arxiv.org/html/2603.19979v1)还将无history的condition-to-video明确与状态转移模型区分，生成初帧不能作为当前观测。少步因果chunk与FIFO历史缓存减少保留范围，却不认证persistent world state、真实时间预算或长程稳定；公开短片与两闭环示例只支持有限设计说明，未给出足以量化各port因果与物理安全的对照。多camera标注/编码、额外分支、self-rollout与teacher训练、decoder和KV均付费；标定、条件来源或新场景支持不齐时，保留可靠观测、原单条件预测或显式simulator/短horizon反馈，真实动作提交仍由controller验收。<!-- source-family:SF-2026-ARXIV-2603-19979 -->


Camera-conditioned world model 还可与本体响应分离：先识别某个 embodiment 的 command→camera egomotion template，再让 body-agnostic depth predictor 消费该运动条件。[Hourglass 的受限分支](https://arxiv.org/html/2610.41330v1)把响应资产与视觉未来各归其位；用 virtual-camera rig 制备 synthetic depth 是不依赖机器人轨迹的训练方式，却不免部署前的本体识别/标定，也不使预测成为真实状态。

支持仅覆盖所测 flat-ground/camera 运动，不能把 camera-SE2 结果推广到任意三维机体、接触或复杂地形。当前系统与较早三-seed版本、不同设备计时须分开，局部碰撞/任务反退仍保留；模板识别、数据生成、depth/world-model训练、全部规划与真实闭环都计费。Template、相机或场景支持失配时，保已标定响应、较短 horizon 与显式 simulator/真实重观测，由独立 controller 验收动作，不由 robot-free 名称批准免适配迁移或物理安全。<!-- source-family:SF-2026-ARXIV-2610-41330 -->

预测载荷也可以是spinning-LiDAR的稀疏返回，而不只生成camera画面。一条[受限ray组织分支](https://arxiv.org/html/2511.16049v1#S3)以水平半径、azimuth与elevation建立occupancy网格，经空间/时间模块和VQ编码成离散序列，再由masked生成器迭代填写未来tokens。历史点云条件用于未来预测；另一条生成路径先把给定4D layout转到同一坐标，以adapter/zero-conv接入生成器。后者已知场景布局，不能与只见历史的预测任务合并，更不因输出点云就取得真实free-space、接触或动作后果。

Native采样几何仍会受体素/码本量化与丢失细节影响，spinning支持也不自动迁移solid-state LiDAR或depth camera。原axis/shift、联合编码与history-only推断、CFG/揭mask接口未完全齐，不能补成已证严格causal或唯一sampler；源称nuScenes128-beam又与数据原论文32-beam不符，实际训练配置须另澄清，不静默改写。坐标/时间对齐、FPS/VQ训练、layout制备、全部mask/CFG迭代、渲染和独立几何回归均计费，MMD/IoU与局部坐标消融不等物理动力学或实时安全。传感器、条件支持或净质量失配时，保原点云/坐标、较短horizon、可靠layout或显式simulator，不由几何分数和world-model名称批准无损、通用因果预测或驾驶闭环。<!-- source-family:SF-2025-ARXIV-2511-16049 -->

未来占据也可先成为独立的中间预测载荷，再投影给视频生成器，而不把所有时空几何隐在RGB里：将体素特征沿三轴压成可重构的三平面，预测时让occupancy先读control、再让control反读occupancy，并以中间变换监督约束交互；先固定codec学预测，再共同适配codec与预测器，最后把未来occupancy splat为多视语义图供视频prior消费。[GenieDrive的受限链路](https://arxiv.org/html/2512.12751v1#S3)因此有占据预测与外观生成两份验收，压缩表示不是物理真值，splat也不恢复被丢掉的信息。视频新增attention只在同time/height跨view-width交换，用原latent统计量归一新支路不证明原prior函数不变。应绑定体素/相机与2Hz→12Hz对齐、三平面codec、control/历史窗口、joint更新集合、预测/投影和视频checkpoint；joint适配可使预测变好而重构变差，原表的最佳重构与预测不应签同一checkpoint双优。局部MCA/normalizedMVA对照支持有限接口，不认证真实反事实、长程物理或闭环安全。所有occupancy标签/codec与预测训练、control监督、splat、多视图预训/适配和完整rollout/decode及独立几何/视频/控制回归均费；41FPS只占据模块，低分辨率/借预训的4.36秒每帧不能签全链实时或净省费。几何、时序或预算失配时，保独立codec/短预测、可信occupancy或原单视图生成与真实simulator反馈，不由三平面、较高mIoU或更像的视频批准安全驾驶。<!-- source-family:SF-2025-ARXIV-2512-12751 -->

多视角之间能够通信，也不等于学会了共同几何。一条分支在每个时刻开放跨view attention，并把query/key分成像素ray与camera pose两份位置条件；另一份训练目标再让中间tokens的空间/时间相似关系接近冻结几何encoder。通路规定可以交换什么，监督规定交换内容应接近哪份proxy，二者不能互相代替。随机anchor降低关系矩阵的训练成本，却只监督抽取关系；camera估计、feature prior与soft attention均不等硬epipolar约束或真实3D状态。

[有限四格消融](https://arxiv.org/html/2606.18375v1#S4.SS4)支持该架构内通路与目标的联合增量，不证明所有多视角模型必须同时采用它们，Ray/pose RoPE也不保证同一3D点必获最高attention。视频和几何代理改善仍伴content/physics等分项反退，不能由排行榜或画质授闭环规划收益。多视标定/伪几何、冻结teacher求值、关系采样、额外attention与全部生成/独立几何回归均付费；几何、条件或预算失配时，保原单view/flat生成、可靠标定与显式simulator，真实行动由controller验收，不让训练prior或跨view一致画面提交物理真值。

<!-- source-family:SF-2026-ARXIV-2606-18375 -->

多agent视频还要把“联合生成多少个camera视角”与“世界中存在多少实体”分开；改变camera数量时，检测变化也可能来自输出密度、身份palette和共同可见人口，而不只是跨view通信。一条[受限人工生命试验](https://arxiv.org/html/2610.34564v1#S5.SS3)固定world的100个实体、只改变camera-agent数量；所谓density-matched只是P10/30的生成检测密度事后接近独立view参照，不是主动配平每view物理密度的实验，同配置跨run密度与checkpoint取法还有变化，故不授joint增益唯一因果或更多agent必好。颜色提供camera身份、recorded rule-derived acceleration提供条件，都不是开放对象识别或外部action干预，生成邻域漂移还会使原动作失配。应同时保每view对GT的fidelity与生成view之间的reciprocity/位移一致，各P的codec/detector与可见支持参照也须分别保留，不由彼此一致或跨P总榜签物理真值。完整模拟/codec与生成训练、多viewattention、检测/匹配与全部rollout均付费；密度、身份/可见支持或质量失配时，保独立view、固定population和显式simulator/真实观测，不由联合画面、camera数量或局部检测率批准population-scale控制、安全和净加速。<!-- source-family:SF-2026-ARXIV-2610-34564 -->

行动条件自身不可行时，更逼真的生成器可能只会更忠实地渲染错误前提。一个替代分支先让 learned rectifier 消费候选轨迹、当前视觉与地图，提出经修正的运动条件，再让视频模型读取这份条件；训练可分别用“损坏轨迹→可靠 simulator outcome”监督修正，用可行的真实/模拟轨迹监督渲染。原请求、修正提案及各自来源要共同保留：修正改变了被模拟的问题，不是视频已证明原动作可执行，碰撞后停下也不等于安全避碰。<!-- source-family:SF-2026-ARXIV-2603-24506 -->

[受限驾驶生成对照](https://arxiv.org/html/2603.24506v1)支持这种条件与渲染分工，却依赖特定碰撞外推损坏、nominal/critical 混合与风格适配；更小轨迹误差、较好 VLM physical 分数不认证硬约束或真实动力学，事件加权也不是越强越好。真实/模拟采集、损坏配对、条件修正、视频训练/生成和独立评价都付费。修正幅度、状态支持或评价资格不可靠时，应保留原条件及 Unknown，使用已验 simulator/显式规则、缩短 horizon 并回到真实观测；动作提交和安全仍由第26章 controller 承担，不把 learned rectifier 当作可行性 authority。

### 把已知自运动从环境变化中因子化

把全部 observation transition 交给一个单体 latent dynamics，在自运动很小、动力学参数未知或传感器不可信时是合理的，因为统一模型避免了错误先验污染预测。但在移动平台上，ego motion 往往是可测、可标定且与环境中其他对象的动力学不同；继续把确定性的自运动与残余场景变化纠缠在同一个黑盒状态里，会浪费容量，也会把底盘变化误当成世界规律。

在这些量确实可信时，可以这样分解：由物理或标定模块拥有已知 ego transition，把 observation、typed action 与 ego context 传播到下一时刻；学习模型只拥有无法由该传播解释的 residual scene dynamics。例如在一维平移且朝向不变时，相机向右走 3 cm，杯子在相机坐标中向左移 2 cm，则在原场地坐标中杯子向右移了 1 cm。若把相机位移错估成 2 cm，模型看到的残差就变成了零。只有标定可靠、剩余场景响应也能复用，换底盘时才有机会只替换或重新识别 ego context。

这种结构先验增加了传感器、时钟同步、参数识别和 model-mismatch 风险。自运动不可观测或模型误差占主导时，单体学习模型仍可能更合适；安全关键路径也仍需 simulator、规则模型或 hybrid residual 的独立校验。

选对依赖输入仍未决定如何外推它：删除不相关 shortcut 可以去掉一条错误路径，但真实质量是相关的移位参数，删除它不等于已建模其效应，直接送给 MLP 或 recurrent predictor 又可能显著伤害预测。[有限 link-mass 对照](https://arxiv.org/html/2610.29088v1#S4)固定 finger-local 路由，将质量显式放入惯性与 bias 的仿射系数，并让已知 PD 负责作用路径、残差不直接读质量；同 family 的真实质量与训练均值输入控制显示受限正收益，却不保证最高绝对预测精度，learned-torque 分支的质量效用又近乎消失。因此参数可得、同机制下的输入效用与不同整套配置的精度应分别验收，不能把稀疏图或正定矩阵当外推与能量正确的证明。已知质量、controller、仿真与配对训练/rollout 都有成本，证据仅两任务的短预测而非长期控制；参数不确定、接触或支持域失配时保留无参数/均值输入对照、原完整 predictor 与可信 simulator/短 horizon 真实反馈，不由较好预测批准物理执行。<!-- source-family:SF-2026-ARXIV-2610-29088 -->

若没有可信的解析传播器，但机器人质量、肢长和关节构型在部署前已知，也不必全靠运动历史把它们重新辨识。一条不同于解析 ego 分解的分支将这些 engineering specifications 编成静态条件，分别进入 observation encoder 和每一步 learned recurrent dynamics；真实 observation 仍更新 posterior，想象 rollout 才使用 prior，policy消费其 latent。这把可预先声明的本体条件与运行中的动态估计分责，不证明隐状态已经统计独立，也不让规格书替代摩擦、执行器背隙或真实传感反馈。跨本体训练的 reward 范围可以逐本体用分位数/EMA归一，但该尺度状态不是不同 reward 语义等价的证书。<!-- source-family:SF-2026-ARXIV-2604-08780 -->

显式条件化增加规格解析、归一、异质采样和 reward-scale状态，并把训练支持域变成迁移边界。[QWM的必要对照](https://arxiv.org/html/2604.08780v1)将同一形态向量提供给 model-free policy，支持 learned dynamics的受限迁移分支；但 held-out Go1/ANYmal-D 的插值成功与重型 B2 的失败同时存在，不能说任意本体零适配或 universal physics。作者选定两本体的实机运行不授物理安全、唯一因果或无模型失配。规格错误、未知接触/负载或训练域外时，应重校准并恢复本体专用模型、可信 simulator/解析残差路径与短 horizon真实反馈；单本体、规格缺失或隐式辨识已足够时，原 monolithic dynamics 仍合理，动作提交继续由第26章 controller验收。

物性未知但在同一场景中固定时，还可以先用有接触或运动的交互片段取证，把动作—观察响应压成一份 descriptor，作为未来 predictor 的附加条件；同动力学组中不同 episode 的 prompt 与预测目标共同训练，避免提示直接泄露该目标的未来。[PhysiCalWorld 的受限对照](https://arxiv.org/html/2610.30125v1#S3)无需物理数值标签，却仍依赖正确分组、有信息的探索和 stationary dynamics；learned token 不是唯一物理参数或已验世界真值。固定条件下可跨 rollout 与候选规划复用，但稀疏碰撞时完整 raw context 仍可能更好，较准画面也不保证较高规划成功。采集、编码、联合训练与全部候选/真实验收均计费，不由单 token 签完整实时收益；场景物性改变、提示无信息或真实反馈失配时，应失效旧 descriptor、重新取证并保留显式标定、较完整 history 或可信 simulator，真实动作仍由独立 controller 验收。<!-- source-family:SF-2026-ARXIV-2610-30125 -->

固定物性条件还可以细分为可编辑的持久关系与逐步变化的运动状态：[受限的关系编辑分支](https://arxiv.org/html/2611.00023v1#S3)先从观测窗口提出每对对象的关系，rollout只更新位置与速度，编辑直接改变交互消费者读取的系数；若每步又从预测状态重推关系，改动可能被吸回原机制。验收须把同初态的编辑与未编辑分支配对，比较两者之差和参考干预之差，而不让基础预测误差掩盖编辑；响应覆盖、方向与幅度仍须分账，条件cosine高不认证幅度，换真值状态训练与评分的oracle也不证明感知是唯一误差来源。当前支持只及持续关系、给定对象配对与匹配传播器的受限环境，不外推瞬时接触或真实物理因果；取证/定位、关系与运动状态版本、全部训练和配对rollout/独立核验均付费，关系改变、定位或支持不稳时保原观测、较短horizon与可信simulator/真实重观测，不让一份可写latent批准世界真值和控制安全。

<!-- source-family:SF-2026-ARXIV-2611-00023 -->

静态occupancy的观察生成还可把这条分解落实成补全问题：在已知、受限的平面ego motion下，先将上一时刻latent刚体传播到下一坐标系，再用几何可见性与训练期随机遮蔽形成不完整条件，由生成器补全下一latent；waypoint也须在同一目标坐标系对齐，不能让简单复制冒充长期变化预测。这里学习的是warp与可见条件下的静态场景补全，不是一般交通动力学；latent旋转与插值不保证无损，分布相似也不证明同一个未见场景身份一直被保存。[OccSim的有限对照](https://arxiv.org/html/2603.28887v1)仅在给定静态AE空间、平面运动与训练人口中支持该接口，随机mask、token条件与辅助loss共同变化，不能独归一个组件；动态layout仍由另一路生成和规则运动驱动。AE、warp、补全训练/采样与长rollout校验都付费，条件旋转失配、遮挡历史不足或质量回归时，保留真实重观测、显式静态地图或已验simulator，缩短horizon，而非由长期FID批准物理行动。<!-- source-family:SF-2026-ARXIV-2603-28887 -->

从静态补全转向动态预测时，监督人口也必须改变：非语义occupancy中的静态体积占多数，均匀损失可能弱化少量却影响行为的变化。一个分支先补偿ego motion，在两时刻共同有效的voxel中提取occupancy变化，再下采样成latent权重，强化这些位置的预测监督；把权重均值归一为1只控制尺度，不证明仍在优化原均匀风险。预测的未来latent随后提供逐时刻条件与跨时刻摘要，交给另一个负责agent-specific轨迹的生成器；occupancy预测、agent身份/运动时序与真实行动因此仍分别验收。[AutoWorld的受限对照](https://arxiv.org/html/2603.28963v1)支持动态重权的局部收益，但语义监督基线的动态IoU、realism与轨迹误差仍更好，场景预测更准不能直接认证动作更准。遮挡、warp和传感器变化也可触发change，不能把它等同真实物体运动标签；免去world阶段的语义/轨迹人工标签不免下游运动监督、LiDAR/pose、VAE、双生成及完整验证成本。支持域或消费者质量失配时，保留语义监督、较短horizon或已验simulator/真实重观测，不让预测场景或局部榜单取得物理状态与控制权。<!-- source-family:SF-2026-ARXIV-2603-28963 -->

同一分解原则还可以从“已知自运动”推广到可复用 dynamics module：让 actuated agent 与 background environment 分别持有自己的 transition state 和版本，再由显式 latent interface 组合交互。这样替换 agent 时可以冻结背景模块，避免把不变环境一起重训；但模块边界必须由动力学责任而不是视觉分割决定，interface 才拥有跨模块 effect 的组合语义。

模块化用复用与局部更新换取 interface error、强耦合接触遗漏和额外版本管理。Agent 与背景不可分、交互远离训练分布或组合误差持续累积时，应回退 monolithic world model 或显式 simulator；受限连续控制实验只能证明这种分解可行，不能证明所有环境都可组合。

<!-- semantic-body-binding:SF-2026-ARXIV-2606.16489 -->

连续学习中的“保留了旧模块”还不等于“旧模块仍收到原来的状态语义”。若所有 dynamics experts 共享一个继续更新的 observation encoder，冻结 expert 不能阻止输入 latent 漂移；适应新任务的收益也可能来自新增容量，而非复用。可以把持续学习的 dynamics/encoder 与每任务 reward/policy heads 分开，再分别构造保持场景的 action 组合、近似保持动作的 perception 组合和两者变化的任务，测先前能力保存与末任务相对 scratch 的学习速度。

[受限 MetaWorld 诊断](https://arxiv.org/html/2609.22055v1)中，持续增长的 expert bank 只在双方共用“已看全 task demos”的冻结 encoder 时大幅减少遗忘，而 forward transfer 没有超过单体；scratch encoder 下优势消失。路由权重相符只是线索，prior/new-only 与 uniform 消融还需同时看 latent fidelity 和闭环 return。冻结表示、额外专家与回放都有训练/容量成本，特权预训练不是无先验在线解法；表示不稳、阶段组合关系不足或预算不能增长时，保留单体/回放基线与真实任务验证，不从固定 router 推普遍无遗忘或物理安全。<!-- source-family:SF-2026-ARXIV-2609-22055 -->

同一任务从模拟器转向真实环境时，有限交互也可先改变更新面，而不把表示、评价与策略一起重学：在模拟器中混合专家、中间策略和连续短窗的动作扰动，以特权状态提供reward和expert value监督；只有未扰动专家动作参与行为克隆。真实域固定observation与history编码器、reward/value heads和base policy，仅用真实观测编码出的未来latent监督更新dynamics，再由MPPI按候选预测奖励与终端价值重新规划。这样把长程任务评价预付给模拟训练，把在线参数更新限于短窗预测；它不是无需模拟价值，也不把低预测损失直接当成物理行动成功。<!-- source-family:SF-2026-ARXIV-2603-15759 -->

这条分支要求冻结的感知与任务评价仍适用：latent坐标不漂移不等于新域状态已被充分观察，模拟器的expert value也不自动成为改变动力学后的真实价值。[受限装配与四足对照](https://arxiv.org/html/2603.15759v1)只覆盖单任务、高保真模拟器及有限实机采集；对照同时改变奖励、动作表示与更新频率，重建目标还有任务反益，不能授普遍稳定改善或全部预算优势。专家/混合数据预训、真实采集/重置、动力学更新、候选搜索与控制反馈均付费，声明控制频率不证明最坏deadline或安全。感知、目标评价或预测支持失配时，应重新校准相应组件并保留单体/真实数据适配、短horizon反馈与可信controller；只更新dynamics是条件分支，不是所有sim-to-real任务的默认保证。

### Goal 属于 Planner Cost，不能成为 Transition 的答案通道

把自然语言 instruction 与 action 一起送入 dynamics model，在 goal 携带 action 尚未描述的真实转移条件时是合理的；例如高层 action 仍需由 goal 决定低层执行，或指令实际切换了环境约束、外部驱动力。若完整 action 与环境状态已经固定，goal 仅通过 policy 改变动作选择，就不构成 transition 的额外因果输入。危险出现在 evaluation label、目标位置或成功描述能够直接泄露未来 state：
模型可以绕过 observation 与 action dynamics，从 instruction 猜答案，低 loss 却没有学会可迁移的 transition。

```text
observation state + typed action + legitimate environment variables
→ transition model
→ predicted next state

goal / reward / task instruction
→ planner cost or policy conditioning
→ action proposal
```

因此 goal-free dynamics 不是通用禁令，而是一种 data-path isolation：先用 withheld-goal、counterfactual-goal 与
goal/action permutation 检查预测是否依赖真实 transition evidence，再决定哪些 goal variable 可以进入环境状态。
若 goal 本身改变物理过程，移除它会让模型欠条件化；若 goal 只编码 evaluator 的答案，保留它则会制造 shortcut。
模型接口必须记录每个 conditioning channel 的 authority，而不能把所有文本都视为等价 Context。

即使文本描述的是推理时已经核实、可用的环境规则，而不是目标或未来答案，规则仍须绑定到正确的实体。比如，从说明中读出某种运动规则后，要先用观测中的实体身份找到对应描述，再把运动属性交给 transition；句意正确但绑定错了，仍会预测错对象的运动或交互结果。[网格世界的对照](https://arxiv.org/html/2402.01695v1#S3.SS2)中，GPTHard 在 NewAll 的真实轨迹条件下交叉熵略低于一般文本基线，但只给真实初态与记录动作、让模型滚动自身状态时，预测非零奖励的 precision 反而更低。前者按真实轨迹的预测位置计损失，后者按滚动中预测为非零奖励的事件计算精度，分母和条件都不能合并。实体无法可靠匹配时，应回到真实观测或已验证的模拟器；这组证据仅限受测网格，不授予物理执行权限。 <!-- source-family:SF-2024-ARXIV-2402-01695 -->

### Sparse Keyframe Prediction 是 Dense Rollout 之前的 Planner Branch

若只需要为「接近、抓起、放入托盘」提出视觉子目标，逐帧预测会把大量计算花在子目标之间。这里可改变问题的方向：先问下一关键帧希望看到什么，再问从当前观测出发该怎样接近它。它与给定一串低层动作预测后果不同；能为一对帧提出动作，也不等于验证了中间过渡可行。

`arXiv:2605.19319v1`（SWEET）§3–4 的高层在执行前就排好整串关键帧：从初帧出发，将上一张图、子任务文字和可选的箭头提示交给图像编辑模型，反复生成下一张图。低层则用**当前真实观测和目标关键帧**预测一块动作，执行后重读观测，未到达时可针对同一目标再算。前者是开环计划，后者才有反馈；若杯子已滑出可达区域，反复追旧图不能替代重新规划。

作者在 DROID 和 RoboMimic 上比较关键帧质量，完整执行成功率来自 RoboMimic 模拟。受测稀疏生成较省时，却依赖人工阶段标注；把筛过的编辑图与真实目标混合训练可缓解动作预测器的输入落差，§5 仍报告了图像接近目标而夹爪动作不准的失败。短程、低风险的高层规划可以用稀疏候选；中途碰撞、接触时序或精细操作仍须靠更密的模拟或真实反馈核验，不一定要生成密集视频。实际动作由控制器检查和提交。

<!-- source-family:SF-2026-ARXIV-2605-19319 -->

### Action realization 与 environment response 应由不同 owner 承担

直接让 world model 从 command 预测整帧未来，会同时学习机器人怎样执行命令、机器人自身怎样渲染以及环境如何响应，甚至可能因输入 logged future state 泄漏结果。更清楚的分解是：controller/kinematics 把 command 展开为 deployment-available nominal trajectory，renderer 生成 robot geometry，world model 只预测 environment 在这份名义轨迹条件下的 response；部署前不能把它称为已实现动作，真实执行偏差仍须由回执与新 observation 校正。

分解减少 action-realization burden 和 leakage，却把 controller、URDF、calibration mismatch 变成显式误差源；有限 embodiment 结果不证明通用。Ch26 的真实 executor 与 safety envelope 仍拥有最终动作，Ch25 只提交 environment-response proposal，模型不匹配时回退真实 observation 与闭环修正。

<!-- source-family:SF-2026-ARXIV-2607-22535 -->

动作实现与环境反应的分工，可以通过像素对齐的几何条件落到生成接口：先把给定 joint trajectory 或可求解的末端姿态经 URDF 运动学传播到各 robot link，再用相机标定投影为逐帧 robot pointmap；initial world RGB 与它共同编码，生成器联合提出环境的 RGB 和 XYZ 序列。这里精确的是给定模型与轨迹下的名义几何，不是接触、摩擦或实际执行结果。机器人占据 mask 还可保留局部软区，让生成器修正重建噪声，所以最后生成的 robot 区域也不是永远硬锁的真值；完整轨迹归一化后的 XYZ 条件不自动带来标定尺度或守恒保证。<!-- source-family:SF-2026-ARXIV-2603-16669 -->

显式几何减少了生成器猜动作的负担，却增加 mesh 重建、URDF/相机标定、轨迹展开、共享 codec 与联合去噪费用。已执行轨迹的 joint encoder 回放应与部署前名义候选分开：未来实测状态不能偷偷成为未知分支的输入。有限真实 pick-and-place 中，生成结果的成功率仍高估实机；较好的画面或 pointmap 相似度也不能排除穿透和守恒失效，且所测单卡生成明显慢于比较基线。条件漂移、物理失败诊断或 deadline 不可验时，保留显式 simulator、短 horizon 真实反馈与可信 controller；world model 只提交待验证的环境反应，不接管第26章的动作提交和安全权限。<!-- source-family:SF-2026-ARXIV-2603-16669 -->

若不需要完整机器人表面的 pointmap，也可把动作条件压成与相机对齐的末端运动轨迹：先由本体运动学将 joint action chunk 转为末端位置，再经标定投影成各视角同步的光迹视频；从初始图像提取的对象 mask 重复为辅助 prior，与轨迹及参考图像一起条件化多视角未来生成。[受限双视图分支](https://arxiv.org/html/2511.12882v1#S3)把低层动作到像素运动的接口显式化，但初帧 mask 不是未来对象位置，输出仍是预测视频而非完整关节或环境状态。这条稀疏接口与完整几何、规范正交视图是不同取舍：多个标定投影补充单视角信息，却不恢复已丢弃的构型、朝向、夹爪或接触动力学，也不自动施加三维一致性约束。

有限同数据对照同时改变单/多视图条件，不能把全部收益唯一归光迹表示；多视图和对象 prior 在部分视角、任务上仍有反退。用同类分割器处理预测与真实视频后求对象 IoU，只检验该量尺下的位置重叠，可能共同错，不认证深度、接触或任务成功；分段 rollout 分数中途下降后也会回升，不能据此认定单调误差累积或遮挡的唯一因果。Camera/DH/FK、同步与轨迹绘制、对象 prior、全部视角编码/训练/生成、自动评分及独立动作结果回归都计费，少样本或 LoRA 不等净省费。标定、动作与视角支持或独立质量不合时，保留原 raw-action/单视图条件、显式几何或可信 simulator 和短程真实反馈；未来预测不能回写环境事实，也不能绕过 Ch26 的 controller 授权执行。<!-- source-family:SF-2025-ARXIV-2511-12882 -->

几何条件也可不先投到观测相机的像素面：由同一URDF与joint/可求解末端轨迹生成front/side/top规范正交视图，再经训练adapter与当前观察共同进入冻结video generator。[受限多视图对照](https://arxiv.org/html/2606.23296v1#S4)把显式camera外参的要求移成learned view mapping，而非让三投影拥有无损3D或任意camera硬对齐保证；名义轨迹正确也不证明接触结果。GT外参oracle仍可更好，生成评价和少量任务的成功率接近不能认证真实policy evaluator；观测外观、IK/URDF误差与分布外相机仍需分别验收。渲染/codec、adapter训练、全部去噪与独立物理回归均付费，条件或观测映射失配时保留标定pointmap、显式simulator和真实短程反馈，不由“无需外参输入”推出无校准、无漂移或控制安全。<!-- source-family:SF-2026-ARXIV-2606-23296 -->

控制载荷也可以在人和机器人之间保持同一种图像对齐格式，而不强迫它们拥有相同的关节向量或骨架：把相对首帧的公制相机运动编码为ray map，将各自native connectivity的手部或机器人keypoints投影为skeleton条件，再在human预训练与human–robot适配中复用接口。[受限实验](https://arxiv.org/html/2610.26855v1#S4.SS1)中，去掉骨架会降低所测视觉保真，去掉相机条件则在运动视角子集影响更大，但相机条件的平均收益会被静态视角稀释；未训练目标数据集也不等于未见目标embodiment。这把共享的是条件格式说清，却不使投影具有相同物理动作语义，也不认证接触或可执行性。标定恢复、FK与人工keypoint校正、额外条件编码及训练都要计费；视野、骨架或标定支持不足时，保留embodiment专用接口与短horizon真实反馈，不能由生成画面取得动作权限。
<!-- source-family:SF-2026-ARXIV-2610-26855 -->

### 失败动作也是状态转移证据

World Model 若只学习成功轨迹，可能缺少区分“计划动作”与“环境实际执行”的失败证据，不能据此保证未完成命令的后果预测。闭环系统应以执行回执和随后 observation 作为状态更新权威：失败、部分执行和外力干预都要进入 action-conditioned transition。这样能提高校正能力，但也引入执行身份、传感延迟和观测噪声；缺少可靠 effect receipt 时，应保持多个可能世界而不是伪造单一确定状态。
<!-- source-family: arxiv:2608.10232v1; semantic-body-binding: executed-action-authority-for-world-state-update -->

### 视觉不可观测的接触状态需要独立 sensor provenance

RGB/RGB-D 可以描述外观和几何，却未必观测摩擦、接触力或微滑移。tactile 不是“又一种图片 token”，而是带 calibration、timestamp、embodiment 与 action 对齐的独立 observation；belief update 必须保存真实/仿真来源，并用真实 contact outcome 检查 synthetic rollout。

触觉模拟、对齐和硬件增加成本，也不能保证 sim-to-real gap 更小。视觉足以完成的任务仍应避免无谓 sensor complexity；contact-rich 或安全关键任务中，缺少触觉证据则应提高不确定性并限制动作，而不是让视觉生成补写不可见状态。

有了当前触觉，并不等于模型会预测**接触如何随动作演化**。最小路线是把 tactile feature 直接交给 action policy，状态简单且延迟低；接触丰富、遮挡严重或多指协同时，world model 可以把各指身份、手部姿态与时间对齐后压缩为可预测的 tactile latent，再与视觉一起生成下一状态，action expert 只消费受限的预测特征。这把“现在摸到了什么”和“下一步会滑移、压紧或松开”分开；代价是多传感器校准、压缩损失、预测误差和更重的推理。一个保持触觉输入、action expert、数据与动作空间不变的受限消融支持预测接触演化的额外价值，但仅在其视觉触觉灵巧手及成功示范任务中成立，不能证明跨传感器迁移或失败恢复。旧的直接触觉条件分支在短时、简单接触和严格延迟预算下仍成立。<!-- semantic-body-binding:SF-2026-ARXIV-2609-24976 -->

跨人机预测还可先统一被追踪sensor的运动与loading接口：将估计normal-force增量转成sensor-normal位移，与相对pose和投影视角共同作为未来条件。[ACTS的有限分支](https://arxiv.org/html/2610.24285v1#S4.SS2)读取完整recorded action window，force又来自触觉估计，不是仅凭事前motion command就有真实未来力。相同sensor/OptiTrack与颜色映射下的短预测transfer不授新本体控制，human实际force误差未测；VAE-reference和静态gel可使不出现contact的预测反而PSNR更高。Sensor标定、tracking/同步、force/codec与全部模型训练和预测计费，contact发生时刻须另验真实信号。条件未来不可得、sensor漂移或控制支持不足时，保原motion-only/真实触觉接口、较短预测与显式估计，不让清晰imprint或zero-shot标签批准物理接触。
<!-- source-family:SF-2026-ARXIV-2610-24285 -->

<!-- source-family:SF-2026-ARXIV-2607-22530 -->

视觉与光学触觉也可共享一个生成 codec，而不各训独立 tactile encoder：将多相机 RGB、触觉图、相对首帧的 marker 位移和任务状态编码为固定 canvas 区域，用同一 video VAE/denoiser 生成联合未来，再由各 consumer 取回所需模态。[PhysCanvas 的受限构造](https://arxiv.org/html/2610.28613v1#S3)把标定后的名义 joint motion 渲染为对齐条件，保首帧 RGB anchor、递归更新自产 reference；这省的是专门 codec 接口，不把位移编码变成真实力、不把 command 当实际 joint，也不由共享 pixels 保证跨模态物理一致。有限 sensor 上的重建收益不能替代 contact 与真实 outcome 验收。

用于评价 policy 的模拟器还须保留失败，而不把所有未来都优化为成功。该分支用真实轨迹训练的冻结 outcome 判分器，在对应真实帧上取成功/失败 target，再约束 generated RGB 的判分保持该结局；scene 与 modality 分数另追求一致，policy 更新才偏好想象成功。四 task 的有限 batch-rate 相关支持这种区分，却不认证 episode 校准或判分器独立，触觉 EventF1 和个别真实 task 也会退步；冻结 judge 仍可被生成器利用。真实成功/失败采集、人工标注、标定、各阶段训练、完整想象和真机回归均付费；judge、接触或递归支持失配时，保留专用 codec/真实触觉条件、真实成功 BC、较短想象与可信 simulator，不让共同生成与共同打分替真实反馈或 controller 批准物理动作。<!-- source-family:SF-2026-ARXIV-2610-28613 -->

## Dynamics 表示：从压缩状态到结构化转移

基础 latent 接口解决了高维 rollout 的表示负担，下一重压力是被压缩掉的量会不会改变动作后果。先看空间/时间如何分工，再看 feature、inverse dynamics、结构算子和分层预测；表示是否充分，最终由同一任务的干预结果而不是 latent 的名字判断。

### 空间、时间与历史怎样共同构成可推进状态

时间递推是否能并行，取决于每一步的输入什么时候确定。用经验回放训练时，整段观测和动作已经在 batch 里；如果每一步是已知输入决定的仿射状态更新，就能先组合相邻两步的映射，再用关联 scan 计算各时刻状态。例如两步分别是 `h↦2h+1` 和 `h↦3h−2`，按时间合成得 `h↦6h+1`，算出这对系数时还不需要知道起点 `h`。若第二步的系数要等第一步的结果出来才能确定，这条捷径就断了。想象 rollout 因而要看动作从哪里来：如果下一动作由策略读当前预测状态后才能产生，那一步的输入尚不存在，不能把同一个 scan 原样用于整段 rollout。[S5 世界模型的模拟对照](https://arxiv.org/html/2502.20168v1)将已知序列处理和想象时间分开测量；并行回放仍需区分 episode 边界，缩短观测阶段也不能替代 encoder、actor-critic 和完整训练计时。诊断时保留顺序递推对照，另测更长想象时的累积误差与成本，不用回放吞吐签发闭环实时性。

已知未来视角还提供另一种并行机会：**改变哪些生成结果互相依赖**，而不是对原递推做等价的 scan。沿固定相机路径逐视角生成时，短滑窗只等已经到达的输入，但早期视角被淘汰后，回到同一地点可能不再有共同参照。如果目标相机位姿事先给定，可以先沿路径生成一批间隔较远的锚帧，把输入视角和锚帧的 KV 作为所有片段共享的前缀，再让两个锚帧之间的视角只读取这份前缀和本片段内已生成的视角。片段之间无需等待彼此；片段内部仍逐视角推进。同一批锚帧也能用于重生成单个片段，不必重做其他片段。这里的锚帧是生成结果，不是传感器的新观测，也不同于前文供控制器验证的稀疏动作关键帧。

[Atlas v1 的受限对照](https://arxiv.org/html/2612.12474v1#A1.SS5)在固定场景和已知相机路径上，分别比较整条生成策略，以及固定生成顺序后只换上下文策略；支持的是其设定下的长路径视角一致性，不是所有视频任务的质量或在线延迟。共享前缀要先生成、占缓存，错误也会被多个片段共同读取。下一视角由实时操作或环境反馈决定时，锚帧方案所需的未来条件尚不可用，按顺序生成并从有界历史或真实新观测补条件仍是合理选择；画面一致不能替代动力学验收或第 26 章的执行闭环。<!-- source-family:SF-2026-ARXIV-2612-12474 -->

每生成一帧都读完整历史，能直接取回早期画面，却要维护随序列增长的状态。[一条受限的视频状态空间分支](https://arxiv.org/html/2505.20171v1#S4)把远期痕迹与局部细节交给不同记忆：按空间块独立维护因果 SSM 状态，缩小块会缩短相邻帧中同一位置在扫描序列里的距离，却减少跨块直接交互；帧内及固定过去帧窗的注意力负责补足局部一致性。状态有容量不代表模型会使用它：训练时随机保留一段干净的过去帧，只在加噪帧上算去噪损失，减少模型只依赖附近帧的捷径。低分辨率合成环境的消融中，不分块、块太小或去掉此训练安排均有退化，Memory Maze 上完整历史的 causal attention 仍是质量更强的参照。固定分辨率和窗口下，历史状态不随已生成帧数增长，不等于生成已达实时、记忆可越过训练长度或真实动作后果已获验证；远期细节失配时仍应保留更完整历史或真实重观测。<!-- source-family:SF-2025-ARXIV-2505-20171 -->

当一个向量难以同时保住画面局部关系与长时记忆时，latent transition也可拆成两个消费者：空间encoder保留多位置的离散状态，时间Transformer先从历史状态与actions形成下一时刻的条件，再由空间masked predictor在该条件下反复补出同一时刻的tokens。这里帧内双向修正不等于时间上读取真实未来；一次独立预测全部位置也可能组合出彼此不一致的状态。Reward、episode continuation与actor/critic仍消费这份空间状态及时间hidden，不必为每个imagined step重新渲染pixel。[EMERALD的受限分支](https://arxiv.org/html/2507.04075v1#S3)展示此分工，其按序列采样的截断反传与跨batch KV还要求保存轨迹身份/记忆边界，不能把普通随机batch当相同时间状态。空间codec、各预测器/actor、全部真实与想象轨迹、帧内修正及checkpoint回归都付费；更多修正步并不单调改善控制，预测准确也条件于给定正确actions。作者Crafter单环境、10M交互、五seed与3090训练的成绩不是任意环境或真实安全证明，训练FPS也不是线上动作频率。局部状态、记忆或预算失配时，保较简单向量latent/原预测器、更短rollout与真实反馈，不由更清楚的空间表示或一次解锁全部achievement批准世界状态已正确。

若不同地点产生相似观察，压缩后的离散符号也不能直接当作世界状态地址：同一符号需要按action–observation历史分成多个上下文状态，transition才可能区分“看起来一样、从不同位置出发”的后果。一个[受限认知地图分支](https://arxiv.org/html/2607.12382v1)把动作条件cloned HMM的forward递推做成可微计算，以感知codebook的软分配作为emission，让转移序列目标回传图像encoder；这不是把符号改名成真实地点，也不证明隐状态唯一或真实因果。联合训练先暖启感知，再将按序列长度归一的地图目标逐渐加入重构/commitment与code使用多样性项，最后冻结感知、回到hard token校准地图，抑制一个强序列目标把观测全压到同一code的风险；这些辅助与分期共同作用，不能单把收益归给可微性。四个静态MNIST grid的符号/图像验证只支持这份学习接口：直接投影transition仍有大量弱假边，高精度依赖Viterbi路径及traffic阈值读出，手设clone容量也不是动态学得的地点数。感知预训、联合/最终训练、解码/阈值与独立地图核验都付费，不授比EM净快或动态3D/闭环控制能力；别名、读出支持或环境变化失配时，保更完整历史/多个belief、显式地图与真实重定位，不让高purity或可微图取得真实state提交权。
<!-- source-family:SF-2026-ARXIV-2607-12382 -->

状态也可以保留可追踪的显式几何，而不先把整幅观察压成不透明latent：从已标定单视角RGB-D分出物体，补全遮挡点，再让action条件预测器输出各点velocity，以仿真对应点和多步误差训练，交短horizon采样planner比较动作。补全的是模型提出的隐藏表面，不是新观测，点身份和坐标随rollout漂移仍会破坏规划；全局Chamfer小也可能掩盖接触附近的关键误差。[一组受限点云动力学对照](https://arxiv.org/html/2607.00148v1#S3)支持这个替代状态接口，但partial基线同时改变loss/object feature，不能把全部改善单独归给completion，失败中也实际出现分割与补全错误。标定/机器人几何、物体分割/补全、对应点监督、训练与全部候选顺序rollout均计费，有限实物pick-and-place不签高动态实时控制。遮挡假设、点对应或闭环质量失配时，保留可见点/更完整belief、原latent或显式simulator，以及短horizon真实重观测；planner评分和补全表面都不取得controller的动作与安全权威。
<!-- source-family:SF-2026-ARXIV-2607-00148 -->

各主体有自己的learned dynamics时，还可以只在需要协调时回传latent，让边缘端提出修正，再由原本地policy消费，而不把整份rollout和动作决策都搬走。[一条受限分散分支](https://arxiv.org/html/2511.05972v1#S4)用局部干扰与当前重构误差选择是否交换状态；这只是协调cue，不是校准的不确定性或未来收益证书。各RSSM独立训练时，同维坐标不保证同语义，逐维均值不能自动命名为共同策略意图；减均值也可能去掉policy所需信息，把一份修正送回本地同样不证明仍在原posterior支持内。应绑定每个encoder/dynamics/actor版本、时间与参与者集合、共同坐标映射、修正强度和实际动作后果，另验原latent与回传latent两条consumer；单参与者/空集合及新主体须有明确退路，印式未闭不补统一recipe。Gate只获所选分支真实reward，模型估出的未选local结果仅是诊断，不认证反事实净收益；固定cost罚项也不替RTT、队列、staleness与deadline实测。全部真实交互、RSSM/想象轨迹和policy/gate训练、重构、状态传回及新旧能力回归均付费，较少真实样本不等更少总计算。坐标、参与者、预测支持或净质量费用失配时，保本地未修正state、可核通信/集中参照与真实反馈，不由低重构误差、较低动作相关或短仿真均值批准共同语义、去冲突保证及实时安全。<!-- source-family:SF-2025-ARXIV-2511-05972 -->

选择动力学的结构先验时，还须把局部依赖与全局稀疏分开。对真实状态转移求Jacobian，某个坐标在当前state下对另一坐标有非零导数，支持这一点附近的直接影响；单点导数为零却不能证明全域没有依赖，接触或运动phase改变后，活跃边也可能换组。[Dynamic Sparsity的受限模拟研究](https://arxiv.org/html/2511.08086v1#S3)因此把固定全局图、跨时间固定图与state-dependent局部结构作为不同假设，而不是把一次稀疏snapshot直接编成整个world model的永久mask。

Ground-truth simulator state上的导数又不同于像素encoder的latent依赖，有限policy rollouts也不能枚举所有接触与可达state。应保存状态坐标、动作条件、采样支持与阶段，并将结构诊断、学习出的稀疏度、预测质量和真实闭环结果分别验收；更稀疏的Jacobian不自动提高预测，额外正则也可能退化。全部simulator采样、导数诊断、先验/正则搜索与独立转移和策略回归都计费。支持或局部结构不稳定时，保留dense/较弱条件先验、显式simulator与短horizon真实反馈，不由少量零边批准全局因果图、真实机器人稀疏定律或通用控制安全。

<!-- source-family:SF-2025-ARXIV-2511-08086 -->

预测器难以长期消费的表示，也可先在codec阶段改变其时间几何，而不只增大dynamics网络：让causal encoder读取短历史、瞬时decoder仍重构当前画面，另在归一化projection上拉近同一window内所有状态，并用跨轨迹pair的分散目标抵消坍塌。几何loss作用的projection不等最终交付的全部latent，时间相邻也不天然代表同一真实state；快速变化会被误拉近，不同轨迹经过同一state又可能被当成负例。Window/采样、projection及encoder版本应和后续dynamics共同保存。

[GRWM的受限表示训练](https://arxiv.org/html/2510.26782v1)支持比较这条producer分支，不证明已识别真实最小state或任意长rollout。给定完整初态的deterministic环境，不等单图/短历史可观测；能直接读取真实坐标的oracle也不是同信息预算的encoder上界。小MLP probe、平滑画面和有限多步误差分别验收，长定性样例不能替逐步状态/动作后果正确；去projection后probe与重构的反向变化应保留。所有数据、history编码、pair矩阵/projection、codec与dynamics训练、rollout和独立状态回归均计费；短window、几何或真实转移支持失配时，保普通codec、更完整belief/history、较短预测与真实观察，不由uniformity或好看轨迹批准无坍塌、物理辨识与安全控制。<!-- source-family:SF-2025-ARXIV-2510-26782 -->

还可把一次预测的horizon显式交给模型，而不总将单步transition递归k次：让causal predictor读取已观测state与整段候选action tokens，在最后action位置提出对应终点latent，并在训练中监督多个horizon。[受限可变长度分支](https://arxiv.org/html/2606.21775v1#S3)减少部分递归，却增加一次输入与多horizon训练，跨过的中间接触/碰撞并不因此被验证。规划分段长度和curriculum也要独立验，逐环境事后选最佳planner不是线上已知的selector，部分配置和阶段仍可退。编码/联合训练、所有action条件、CEM搜索与真实反馈均计费；horizon、动作支持或规划质量失配时，保单步/较短rollout、已验固定planner与真实重观测，不由终点latent更接近或更少模型调用签物理可行、实时和安全。<!-- source-family:SF-2026-ARXIV-2606-21775 -->

这里的转移函数也可以由离线经验检索实现，而不一定再训练一个动力学网络：先训练表示编码器并保存带动作的相邻状态对，给定当前latent与候选action，检索相近的历史转移，再从其后继表示构造下一状态。一条[受限搜索式世界模型分支](https://arxiv.org/html/2510.16123v1#S3)比较按轨迹约束、latent距离与encoder分布距离的检索；直接平均相近latent仍可能落到解码器没有学好支持的区域，低latent误差也不保证画面或动作后果正确。这是预测器的替代分支，不是无需encoder训练、离线采集或状态表示的“零训练”。

检索还把泛化压力转交给经验覆盖与动作条件：加入action过滤可能使最近可用后继离当前状态很远，长程图像重建比较假定已知未来动作，不能据此认证闭环规划。有限任务中的另行planning试验也有很大方差、无单一检索方案处处占优；搜索随库规模增大，编码、索引/驻留、距离计算、重建与新观测都付费。覆盖不足、后继失真或净预算不合时，保留学习式动力学、显式simulator与短horizon真实反馈，不由记住的相似转移批准因果辨识或物理执行。

<!-- source-family:SF-2025-ARXIV-2510-16123 -->

压缩还会改变何时看见动作后果，而不只减少 tokens：若每个 latent 覆盖多帧、须等这一组 actions 齐全才预测，较大时间 stride 省调用却增加收集等待；chunk 间因果也不等 chunk 内每帧只见过去动作。[CADRE 的受限 codec 对照](https://arxiv.org/html/2610.30129v1#S5)在相同 world-model recipe 下发现，近静态相机的操作更能容忍时间压缩，却可能在图像质量相近时因空间粗化丢掉小区域运动和动作可读性；移动视角导航的局部取舍相反。相机运动仍与场景/动作差异混杂，长 latent 也有接缝，不是通用最优 stride。重建、rollout 画质/运动、动作 probe、收集等待与全部编码/生成/解码费用须分别比较；吞吐和局部计时不授实时控制 SLO。运动、动作支持或 deadline 不合时保留较细空间/时间粒度、原 codec、短预测与真实反馈，不以清晰单帧批准控制充分性。<!-- source-family:SF-2026-ARXIV-2610-30129 -->

Latent state也可以先作为训练数据的可更新部分，而不要求每次由固定encoder直接给出：初始化一份逐时刻state，每个epoch用当前模型预测下一state，时间移位后回写为下轮输入，序列首state归零；感官mask、分段和偶尔关闭历史attention，再迫使单state携带可续接的信息。这改变了数据state与参数训练的共同生命周期，不把回写出的向量当真实环境标注；跨epoch state identity、mask时是否回写与部署的顺序生成必须分清。

[World Machine的初步实验](https://arxiv.org/html/2605.23025v1#S3)只在Toy1D两层/state128模型上说明可训练性，单state浅预测仍弱，部分协议还增加不稳定；15模型的protocol比较与9600配置各一次、剔除发散的人口不能混成稳定普遍收益。多轮遍历、stored-state维护与所有协议训练都付费，论文没有真实多模态或LLM省费证据。需要可靠控制、state不足或大数据反复遍历不合算时，保留encoder-based latent、较完整history、原监督预测与真实观测，不让一份短state自行认证world辨识或动作充分性。<!-- source-family:SF-2026-ARXIV-2605-23025 -->

Latent state 也可以是一份小型坐标 renderer 的参数增量，而不只是一组 feature tokens：共享 base 定义共同图像先验，各帧保存 offset，由同一 learned INR 在坐标上渲染。相邻 offsets 可用于反推 latent action，再用 state 演化与 action forcing 的加性组合推进，尝试交换内容或运动；学到的 renderer 仍是 decoder，latent action 也不是已标定的真实控制量。[NOVA 的有限运动视频对照](https://arxiv.org/html/2605.06298v1)中，action 仍混入亮度/位置，换内容也可能带走坐标；joint predictor 的 OOD 物理误差更低，说明可编辑性不是物理准确性免费增强。故只把 weight-space 状态视作可比较的表示分支，不采用其未闭合 loss 记号或严格 disentanglement 保证。编码/render、IDM/GCM训练与每步生成均计费，长程或真实控制未验时，保留常规 latent/pixel dynamics、短 horizon 和真实观察，不由像真视频批准物理有效或执行安全。 <!-- source-family:SF-2026-ARXIV-2605-06298 -->

表示也能先排除一类无效状态：将定长链写成base位置、相对单位旋转与固定link length，再以前向运动学解码，可以避免独立预测Cartesian点时的链段伸缩。这种运动学不变量不包含接触、自交、摩擦或正确动力学；[受限绳索rollout对照](https://arxiv.org/html/2604.28161v1)中，仅替换baseline坐标仍不能维持长程拓扑，须另验action-conditioned时序预测，而非只看当前状态重建。训练、状态转换、rollout与独立拓扑/位置检查都付费，投影交叉配置的匹配也不是三维无碰撞证明。固定物性、动作及模拟人口之外仍须重验；长horizon失准时缩短想象窗口、刷新真实观察并回退显式模拟/已验证模型，不把“定长合法”或单步速度批准为真实机器人闭环安全。<!-- source-family:SF-2026-ARXIV-2604-28161 -->

刚体物体还有更直接的变化族约束：把中心平移与旋转等变的几何 latent 分开，预测每个物体的 SE(3)，再直接旋转 latent 中的三维向量、更新中心，固定物体不动。相比逐步自由预测 feature，这先排除了形状漂移；相比先变换点云再重编码，想象 rollout 不再逐步调用 encoder。[ORD-WM 的受限对照](https://arxiv.org/html/2610.23156v1)中，保形误差近零来自构造，不是独立测出的物理预测成功；几何与 pose 分开的另一基线也保形且更快，只是此数据上的预测误差较高，不能据此认定参考坐标歧义无法修正。<!-- source-family:SF-2026-ARXIV-2610-23156 -->

把整个物体只当一个刚体，便无法表达变形或部件间的铰接运动。高速刚体运动仍可用位姿表示，但这项研究只针对低动态、位置控制的操作；仅有 SE(3) 不保证接触、摩擦或不穿透。LIBERO/推物数据上的 latent FPS不含实际观测的分割、多视角深度与编码；真机每次八步候选规划在RTX3090上随64–1024候选从55.4升到269.9ms，有限位置成功率且未披露该表trial总数，不是控制deadline保证。感知校准、mask/点云、rollout/search和新观测全付费；刚体假设、观测或预算不成立时，保留自由/关节状态模型、显式接触模拟与短horizon真实反馈，而不让保形签发物理安全。

几何偏置还须服从输入真正包含的环境：若静态wall未进入state，单独旋转对象并不旋转墙，严格等变的预测器可能被错误对称性限制。一条[受限Clifford分支](https://arxiv.org/html/2512.15493v1)以soft、非严格等变的代数map在硬对称与自由Transformer之间调偏置；使用Clifford表示本身不保证守恒或完整物理规律。有限二维实验直接读取GT symbolic对象，不是从视觉发现对象，也没有证明可控action-conditioned世界；free-motion时严格等变可更好，短horizon普通Transformer亦可匹配。应保存对象与静态环境的可见性、变换族、代数map与预测时钟，分别验对称、相互作用和长程误差。仿真/符号标签、代数计算、训练与全部rollout回归均付费，参数matched不等FLOPs或墙钟matched；环境、观测或质量不合时保显式边界输入、严格等变/自由模型的受控对照、短预测和真实反馈，不由几何名称批准真实物理守恒与控制安全。 <!-- source-family:SF-2025-ARXIV-2512-15493 -->

对象时序预测可以把同一时刻的对象交互和同一对象的时间传播分开：先在对象集合上做 Attention，不为集合顺序加位置编码；再对每个对象沿时间做卷积。[这一对象扩散方案](https://arxiv.org/html/2507.04920v1)另用条件和 mask 指定已知时刻的部分状态，并在去噪后按偏差整体或分段平移预测。集合顺序与时间边界是两份约束：没有对象顺序编码，不代表零填充或下采样后的整网能任意平移时间；固定几个状态也不能消除中途碰撞或条件冲突。原实验读取真实对象状态，变长结果只展示最佳误差子集，未验证由原始感知到闭环规划的完整路径。需分开核验提供的状态、修正前后轨迹和实际动力学，计入模拟数据、训练、去噪及回放；给定状态不可靠或回放不通过时，仍可使用短窗口、可信对象动力学及真实反馈。

<!-- source-family:SF-2025-ARXIV-2507-04920 -->

连续随机动力学使用低维latent时，还要检查坐标变换是否保住局部漂移与噪声方向，而不只看点的重建。若已有观测空间的drift与covariance，一条受限分支用decoder Jacobian张成的切空间约束噪声方向，再加encoder/decoder的局部逆一致性；学好chart后冻结它，以Itô变换得到的latent drift与covariance作为动力学目标。Itô漂移包含encoder曲率项，不能把随机过程当作确定性坐标代换；低重建误差也不直接控制导数。这里学习的是所声明chart上的随机模型，不因latent维数小就获得完整环境状态或action后果的资格。<!-- source-family:SF-2026-ARXIV-2604-16282 -->

[几何AE的受限理论与对照](https://arxiv.org/html/2604.16282v1)进一步分离decoder侧bias：切向与局部逆罚项仍未消除二阶cycle-Hessian误差，小训练loss不推出所有过程误差收敛；路径或首次到达时间结论另依赖单chart、compact区域、非退化Jacobian和系数/导数条件。实验使用oracle drift/covariance，噪声估计如何传到下游仍未闭合，部分损失组合亦退步。局部动态采集、谱估计、Jacobian/Hessian、chart、漂移与扩散三阶段训练和独立rollout回归均付费。跨chart、估计条件或预测质量不成立时，保留原观测空间模型、显式状态与真实反馈，不用几何loss、合成surface或更好重建批准长期动力学与控制安全。<!-- source-family:SF-2026-ARXIV-2604-16282 -->

减少预测器读入的空间 tokens，也可以通过帧间 delta 表示，而不删除重建所需的空间状态。一条[受限无动作视频分支](https://arxiv.org/pdf/2604.04913v1)以冻结视觉 features 与前帧条件，把变化压到一个连续 token，预测器沿 delta history 提议下一变化；decoder仍消费上一 feature map，首个black-frame anchor提供绝对起点。One-token因此描述预测接口，不代表整个系统只留一个状态或拥有action-conditioned因果动力学；重建误差与预测误差均会随horizon累积。Best-of-many只让最近真值的proposal更新，不赋真实分布概率校准，oracle-best与mean预测须分账。Encoder、anchor驻留、每proposal decoder、训练与候选搜索仍付费；内容细节、horizon或控制消费不受支持时，保留dense latent dynamics、真实观测刷新与独立outcome验收，不由便宜变化坐标批准物理后果或安全规划。<!-- source-family:SF-2026-ARXIV-2604-04913 -->

latent dynamics 的计算也不必固定为 self-attention；在空间布局稳定且局部传播有用时，可以让固定多尺度 Laplacian stencil 承担邻域信息扩散，position-wise learned reaction 承担非线性混合，再以有限积分步推进带 gated write 的空间状态。这是预测器的计算分支，不是在 latent 中发现了真实物理定律。积分步骤是内部求值次数，与下一视频帧或动作 horizon 不同；低分辨率 probe 的变化量可提早停止，但“趋于不变”不能证明预测正确，扩散抹去高频噪声也可能同时抹掉任务细节。<!-- source-family:SF-2026-ARXIV-2603-21315 -->

固定宽度下，每次 stencil/reaction 计算随空间位置数线性增长，总成本仍乘以积分步数和层数，顺序求值可能抵消理论算量优势。FluidWorld 的约 800K 参数、64×64 无动作视频对照中，一步预测可行却训练明显慢于受测 Transformer 与 ConvLSTM；参数总数接近不消除 encoder/temporal engine、辅助机制和表示口径的差异，定性多步连贯性也不授唯一自修复机制。状态、memory、normalization、所有训练与像素 decode 都付费，action-conditioned outcome、规划和更高分辨率净收益尚未验证。细节丢失、积分不稳或真实任务不受支持时，保留 attention/recurrent predictor、显式 simulator与真实反馈刷新，不由 PDE 名称或平滑状态签发因果动力学/控制安全。[必要方法与反侧](https://arxiv.org/html/2603.21315v1)见 §4–6、§7限制及B.1。

Latent rollout 还要决定是否每步经过像素解码再编码。一个受限导航分支冻结视觉 foundation encoder 与配对 decoder，在 dense patch 表示中学习 action 和 horizon 条件下的连续转移，并让预测 token 直接成为下一步的历史；decoder 只负责显示和像素评价，planner 直接消费预测表示与 goal 表示的距离。预测网络中的生成时间与物理 horizon 是两个条件，前者可调节 action 注入强度，却不证明后者的物理后果。[有限导航对照](https://arxiv.org/html/2603.09241v1)支持这项接口分工，但较高线性 probe 分数或同 encoder 的距离不认证因果动力学、可达性或安全；高频纹理与短期轨迹仍可退步，仿真成功率提高也伴路径效率反退。Dense 状态、宽预测 head、多步求解与多候选规划均付费；表示、action 标定或规划成本失配时，应保留原 VAE dynamics、真实观测刷新与已验收 simulator，而不是从较小 backbone 推出免费或无损预测。<!-- source-family:SF-2026-ARXIV-2603-09241 -->

对局部接触引起的体积变化，也可以先学习可复用的state先验，再把动力学限制在动作条件编辑路径：用occupancy与无向orientation重构层级VQ空间，冻结state encoder、codebooks与decoder，只训练与state网格对齐的motion encoder，融合后量化并解码后继。[DYMO-Hair的受限分支](https://arxiv.org/html/2510.06199v1#S4)以toolpose距离/接触半径提出局部支持，不保证远区效应、strand连续性或真实力学已被编码；冻结也不使未见动作保持可达。近motion区的预测误差，以及只在有效匹配点上计算的orientation误差，不能替整态质量或MPPI闭环验收；模拟先验、仅两副假发及不匹配的观察权限限制外推。全部模拟/state预训/动作训练、多视重建、候选rollout与独立接触/真实状态回归均付费，实际五步约60分钟不授实时。观测、接触或预算不合时，保原可信状态/较窄模型、短horizon真实反馈与独立controller/停机，不由latent edit、几何分数或假发展示批准人体安全与通用物理泛化。
<!-- source-family:SF-2025-ARXIV-2510-06199 -->

冻结视觉encoder并不意味着它的任意深层feature都能直接成为可推进状态。若希望复用原几何decoder，可以选其早期residual tokens作为预测接口，再让预测状态经过原剩余层与heads；接口层位、token布局及decoder版本共同定义兼容性。一个受限分支在该空间预测clean future state，并逐步把训练条件从真实history混到部分去噪的预测history，以暴露rollout分布偏移；clean目标在有限设置下较稳定，不证明高维表示普遍只能采用这一目标。<!-- source-family:SF-2026-ARXIV-2603-12655 -->

[VGGT-World的几何消费边界](https://arxiv.org/html/2603.12655v1)还在联合decode时把observed与predicted tokens一起送入含global attention的剩余网络，因此当前几何估计也可能受想象future影响。应保存raw observation与joint estimate的不同身份，不能把更完整点云当作新观测或物理真值；对齐后的误差和局部horizon收益也不授任意长rollout或公平端到端提速。早层状态、课程训练、多步生成及joint decode均付费；接口、horizon或几何回归失配时，保留原观测独立decode、显式状态监督与真实传感刷新，不让预测历史自行修订已观察事实。<!-- source-family:SF-2026-ARXIV-2603-12655 -->

复用几何先验时，也可以只训练缺视点的读出，而不改变原有point/depth/camera heads：用训练中的外视角—手腕RGB对应与相机信息约束新的wrist head，再将投影条件交给视频生成器。[WristWorld的受限分支](https://arxiv.org/html/2510.07313v1#S3)在部署不要求真实wrist首帧，却不等训练无需wrist采集、标定或预训几何prior；一致性loss也不创造未观测真实纹理或唯一metric状态。把另一world model已生成的anchor rollout转成wristview，只补视点，不独立证明原rollout的动作因果和闭环正确。配对/相机数据、几何读出与视频LoRA两阶段训练、encoder/投影和完整生成回归都付费，生成wrist在所测下游仍弱于真实wrist，进行中的消融不能当完成证据；遮挡、几何或控制效果失配时，保真实sensor、原anchor条件、可信标定与短horizon真实反馈，不由4D表示、较高像素分或“无需额外augmentation”批准传感器替代和机器人安全。<!-- source-family:SF-2025-ARXIV-2510-07313 -->

视频生成先验与几何解码器也可保留各自坐标，只学习两者之间的翻译：冻结 video generator，把其生成的视频 latent 映射到几何 backbone 的中间 tokens，继续用余下网络预测 camera、depth 和一组带时间可见性与速度的显式 primitives；随后换 camera 重渲染同一表示，不必再次生成整段视频。[AEON 的受限构造](https://arxiv.org/html/2610.28631v1#S3)以线性对齐初始化加非线性残差接入，再用 RGB teacher 的几何/属性/feature 与最终 render 监督适配；这不是任意 latent 可直接互换，也没有由单目图像辨识唯一米制世界。有限消融支持 translator、teacher 和 render refinement 各有作用，但未直接证明优于同预算 RGB 解码再重建；生成质量与重建指标不认证 action 后果。恒速/时间 opacity 只在既定 window 内描述所生成场景，未见区域仍会露洞，跨 window 融合仍是待实现方向。几何标注/teacher、各阶段训练、video generation、adapter 与 primitive 驻留及 render 全付费；接口、视角覆盖或动态失配时，保留普通视频、独立 RGB 重建、短 window 与真实观测/可信 simulator，不把可重渲染或局部几何一致签成长期物理世界与控制安全。<!-- source-family:SF-2026-ARXIV-2610-28631 -->

目标需要反复重渲染时，二维生成器可以只提供训练监督，而把持续消费交给一份显式表示；以后改局部特征，也不必每次重跑生成教师。[受限局部资产对照](https://arxiv.org/html/2512.16893v1#S4)中空间直接形变略快却在其他质量轴退步，不能由可渲染立即推出估计几何正确。应将首次编码／拟合、重用时的局部更新、实际渲染和真实多视检验分别计时；合成教师给不出的表面或细节仍未知。数据许可、前置生成、建资产、各视角和持出回归均付费；跨视、追踪或实际预算不合时保原可见图和独立几何校验，不用显示帧率认证资产制备时延或真实身份。<!-- source-family:SF-2025-ARXIV-2512-16893 -->

几何模型还可以反过来监督视频生成器的内部变化状态，而不只解码其输出。先分别检验相邻帧表示能否读出相对相机运动，以及固定输入与随机性后的受控干预是否改变轨迹，再在诊断到信息衰减的层与去噪位置对齐 teacher 的帧间 delta；冻结 teacher/projector，仅以相对 pose 与变化 token 监督适配生成器。[CausalAlign 的受限方法与对照](https://arxiv.org/html/2610.29915v1#S3)要求 pose 标注和多阶段训练，probe、同源几何估计与局部干预不认证真实动力学或唯一因果位置；部分视觉/几何指标仍反退，另训动作模型的成功率也不是直接控制保证。诊断、teacher 特征、delta/projector/adapter 与动作回归均付费；几何来源、运动或 horizon 失配时保留原生成器、显式几何/真实观测与独立 controller，不把可解码或更一致签成物理事实。<!-- source-family:SF-2026-ARXIV-2610-29915 -->

几何监督还可以对齐逐patch的完整中层特征，而不只监督帧间变化或最终depth。将视频denoiser的hidden经projector对齐冻结几何teacher时，直接MSE会把两模型的尺度差也压入同一个误差；一条[受限分支](https://arxiv.org/html/2507.07982v1#S4)把方向cosine对齐，与由单位化hidden另行回归teacher全特征的scale支路分开，再和原视频目标共同训练。后者不是简单让两边范数相等，也不是已经实现长期几何memory。RealEstate10K与Minecraft的局部对照支持这个训练接口，但PSNR或长程revisit误差并非全部优于对照；teacher、projector、额外训练与几何/视频回归都付费。teacher几何、尺度或horizon失配时保原生成器、可信显式几何监督和短rollout，不让更低FVD代替真实物理transition与闭环控制证据。
<!-- source-family:SF-2025-ARXIV-2507-07982 -->

可推进状态也可以直接是一组带材料标签的物体与执行器粒子，而不总保留视觉encoder的latent网格。先从立体图与分割提出点云，把位置、给定材料类别和执行器运动共同编码，以attention交互后预测逐粒子位移；[受限多材料分支](https://arxiv.org/html/2506.23126v1)再用点集平均邻距与最坏偏差的混合监督多步rollout，兼顾平均局部对齐与大偏差点。免固定邻接阈值不等真实力/接触图已识别，点集接近也不证明粒子身份、遮挡处状态或守恒；相机、mask、材料与动作时间索引均须随transition版本保存。规划器可比较这些预测，但仍要以真实观测刷新并独立验动作后果，不能把较低预测误差签为控制安全。原件按场景训练，混合loss在部分平均距离反退；立体/分割、粒子attention、多步训练、候选rollout和控制回归全付费。材料或观测支持不足、horizon/费用失配时，保留显式局部图/较短预测、可靠simulator与真实反馈，不由软交互或更完整点云批准通用动力学。
<!-- source-family:SF-2025-ARXIV-2506-23126 -->

粒子状态的学习还可以保留明确的材料参数与外力接口，而不要求网络隐式猜出全部动力学：在同一点身份跨帧保持对应的序列上，先作逐帧空间交互、再作逐点时间交互，让条件扩散模型提出未来坐标；训练除位置和速度误差外，还可用模拟器的形变梯度与仿射量，监督由预测点运动构造的一步物理近似。[PhysCtrl的受限分支](https://arxiv.org/html/2509.20358v1)在该近似中省略应力项，所以降低物理正则不等执行了完整本构方程、保持守恒或通过真实接触验收；训练可读的模拟真值，也不能悄悄成为部署输入。单图补视/重建的点云、生成轨迹及其相机投影另交视频模型消费，观感偏好不能反向认证材料、几何或运动真值；这一接口应共同保存点对应、坐标/尺度、材料与力、模拟和生成器版本，并分别验轨迹误差、参数响应和最终视频。原证仅四材料单物与有限弹性样本，未覆盖多物耦合和复杂边界，逆参数更快却有更大误差；模拟标签、点云/多视重建、两阶段模型训练、轨迹采样、投影和视频生成全付费。支持、物性或预算失配时，保留匹配的显式solver、可信多视/真实轨迹与独立物理校准，不把可渲染的预测升级为环境事实或控制许可。
<!-- source-family:SF-2025-ARXIV-2509-20358 -->

另一种几何接口将多视图压成与 camera 解耦的 scene state，仅在解码时引入 camera rays，让预测器推进 scene、另一接口提供未来视角。这样必须用 camera-matched Copy-Last 检查收益是否只是重查询旧几何，并将重建与可预测性分开：状态重建相近，不保证未来预测同样好。[GeoState 的受限对照](https://arxiv.org/html/2610.22343v1)在初始化使用 latent matching，rollout 持续强配GFM target反而可受上下文变化污染，故改用解码几何监督。米制尺度仍依赖观测期LiDAR校准，重投影只验有效重叠，不证明action后果或完整物理真值。前端、decoder、camera预测和训练付费；尺度、视角或horizon失配时保留原观测、独立几何监督、短期预测与显式simulator。
<!-- source-family:SF-2026-ARXIV-2610-22343 -->

连续生成也可以先把已经给定的历史与待预测的未来分开，而不是让整个序列一起被噪声改写。一条受限occupancy分支把每帧空间tokens与文字条件先作spatial交互，再沿同一patch位置作temporal交互；训练随机选择历史长度，部分样本将该前缀替换为clean状态，只对future计算flow目标。推理每个去噪步重新覆盖同一clean前缀，让预测器消费固定的已给条件；复制前缀保证的是这份输入不被生成器改写，不是未来已符合物理约束，也不是消除了训练与部署分布差异。<!-- source-family:SF-2026-ARXIV-2604-22240 -->

该分支增加occupancy codec、文字refiner、历史驻留和多步生成成本。[OccDirector的受限对照](https://arxiv.org/html/2604.22240v1)只支持所测文本条件、语义类别与短horizon，部分质量指标仍弱于对照，anchor概率或guidance加大也会退步；空间/时间分解减少某些交互，不证明完整系统随长度线性或可以任意长rollout。相同名字在不同表中的配置和指标还须逐一绑定，不能拼出唯一组件收益。历史本身若来自上一次预测，应另记其provenance与误差，而不升级成新observed事实；长时一致性、几何或真实action消费未验时，保留原观测刷新、短horizon、普通生成条件和显式simulator，不由BEV渲染或视觉judge批准碰撞安全。

### 从重建 Observation 到预测可推进的 Representation

像素或 observation reconstruction 给出了直观监督：预测结果越接近下一帧，模型越可能捕获环境变化。在视觉连续性
重要、下游任务尚不明确时，这仍是合理 baseline；但 reconstruction objective 会把大量容量用于纹理和局部外观，
并不能保证 latent 保存 planner 真正需要的 object、action consequence 与可达性信息。

易预测的 latent 与可解码的画面不必完全二选一，但重建信息要声明由谁提供。一条[受限表示学习分支](https://arxiv.org/html/2610.34663v1#S5)在自编码器训练中加入时间预测目标，再让 decoder 交叉读取过去画面，使 latent 不必独自携带已有的外观细节；冻结这套表示后，世界模型才学习动作条件下的未来 latent。普通 decoder 达到相同重建质量可能需要更多训练，加入过去条件能改变这一取舍，却新增 context encoder、adapter 与读取费用；相同更新次数也不等相同计算成本。训练使用相邻过去帧，rollout 解码则持续读取初始真实帧，不能把这条条件分支当作持续获得新观察。受测机器人视频支持可预测性与生成质量的联合改善，但权重、模型规模、长 horizon 和分布指标仍有不同折中，VLM 判分也不认证物理后果。过去条件、细节保留或净预算失配时，应保留普通重建器、更完整表示与真实观测刷新，而不是由更低 latent error 批准控制充分性或任意域泛化。<!-- source-family:SF-2026-ARXIV-2610-34663 -->

保留像素重建时，也可以为少量变化线索另设一条状态入口，而不让全图编码独自承担全部时间信息：用当前帧与过去帧的差异生成局部掩码，再由独立编码器提出动态状态，与完整观测的随机状态和递推历史共同重建、预测奖励及后续状态。真实观测可校正这两路状态，想象时则都必须由历史预测，不能继续读取并不存在的未来差分。[受限动态调制对照](https://arxiv.org/html/2509.24804v1#S2)支持比较这条状态分工，不证明掩码就是任务相关对象或两路已独立解耦；相机移动、闪烁也会产生变化，静态目标仍可能决定奖励，所以完整观测分支和真实反馈不能删除。额外编码器、动态状态、差分与重构约束、全部模型和策略训练均计费，同环境交互数也不等同总计算。均值提升仍伴逐任务退步，组件消融又同时改变部分约束；复杂随机环境或长想象不稳时，应保留原完整状态模型、更短预测和真实观测刷新，不把较清楚的运动或较低重构损失批准为物理充分性与控制安全。

<!-- source-family:SF-2025-ARXIV-2509-24804 -->

Next-embedding prediction 把预测目标前移到 representation space：encoder 先把未来 observation 变成 target embedding，
dynamics model 在当前 state 与 action 条件下预测该 embedding，下游 policy 或 task head 再检验它是否保留可推进信息。
改变的不是“完全不预测未来”，而是未来状态由 pixel fidelity 转为 task-relevant representation contract：

```text
observation_t + action_t
-> latent transition
-> predicted future embedding
-> downstream decision / control evidence
```

它减少高维生成成本并可能强化语义状态，却新增 encoder identity、target drift 与 representation collapse。Embedding
接近只证明在给定 encoder metric 下相似，不证明物理状态正确、因果变量完备或 long-horizon rollout 已校准；必须继续
用 action-conditioned outcome、intervention 与 closed-loop task 检查。需要视觉生成、可审计几何或安全关键细节时，
pixel/structured simulator 仍不可替代。作者实验只支持其模型、数据与下游任务中的表示收益，不外推为通用 world model
objective 优越性。

表示预测还须选择输出一个条件均值，还是一组可能后继。短历史不能决定物体速度时，平方损失回归会混合多种未来；一种替代先将固定视觉骨干的逐帧features压入可生成的VAE通道，再在该latent里按历史条件采样下帧，滑窗自回归推进，最后由各读头解码语义与几何。[VFMF的受限对照](https://arxiv.org/html/2512.11225v1#S3)表明，相同低维容量的PCA重建与VAE生成并非等价选择，codec保真和后继可采样性应分开验收；预测的是观察特征，不因多模态读出就成为action-conditioned动力学。<!-- source-family:SF-2025-ARXIV-2512-11225 -->

随机分支增加VAE/读头训练和多次采样费用，不能把真值选出的best-of-k当部署可用的selector，也不能将特征先平均再解码与逐样本择优合成同一收益。作者匹配历史协议的回归对照只支持所测场景，单真实未来与多合成未来的评价人口不同，部分读头仍有压缩损失，长程色彩漂移和上游encoder覆盖也未消失。应绑定视觉骨干、codec/尺度、历史窗口、随机种子与评价采样数，另验真实任务和长程分布；历史足以决定后继、采样费过高或表示不保关键细节时，保留单次回归、更完整features、短horizon与真实观测，不由清晰样本批准已校准不确定性、物理真实性或控制安全。

表示预测器也可保留一个显式视频decoder，而不要求语义骨干自己逐像素推进：由视觉语言骨干的少量query提出next latent，再由视频模型解码；滑窗内两个chunk采用不同噪声与因果mask，预测latent和生成视频的再编码共同成为后续历史。[受限联合分支](https://arxiv.org/html/2511.09057v1#S2)联合训练query/decoder时仍冻结VLM，不能由“联合”推成骨干已学到真实物理因果。重建/flow监督不认证latent可实现，自己生成再编码更不是新的真实观测；视频caption中的action文本也不是随机干预。受限想象规划由模型提出并选择生成结果，与controller真实执行是不同证据。全部视频/文字制备、预训练与多轮适配、生成历史/候选树和评审都计费，局部sequence-parallel或attention改善不代整请求SLO；历史漂移、动作支持或细节失配时，保较短预测、真实观测校正与原decoder/显式模拟，不由清晰画面批准persistent world state或物理安全。
<!-- source-family:SF-2025-ARXIV-2511-09057 -->

未来表示还可以按“哪些已记录的动作过程通向同一终点”来组织，而不直接重建每个未来embedding。可从同一离线轨迹取两个中间观测及各自剩余动作，将两个终点预测作positive，再用邻近时刻、换动作与其他轨迹提供negative；初始视觉context配合causal action queries可一次预测各horizon，避免递归消费前一步预测，却不消除模型误差。训练配对和negative只是数据假设，不证明真实动作后果互斥或所有可达状态等价；[同配置消融](https://arxiv.org/html/2606.07304v1)支持局部作用，跨模型不同encoder/容量不授唯一机制因果。有限offline translation分数与两项模拟闭环也不覆盖gripper、orientation及精细接触，goal只用于planner cost，不回灌transition答案。配对制备、训练、全部候选forward与真实闭环回归都计费；细节或支持不足时保完整latent、较短horizon和原predictor/独立controller，不由contrastive相近批准物理安全。<!-- source-family:SF-2026-ARXIV-2606-07304 -->

选择表示目标之后，还要决定视觉encoder应保留多少预训约束。任务内重训的CNN在训练分布和同类型轻变化下可以更合适；这些结果却不能替训练未见类型的桌面纹理、光照或天气验收。一个[有限MBRL对照](https://arxiv.org/html/2509.12531v1)只替换Dreamer视觉入口，分别冻结、微调末部分层或全量适配预训encoder：重外观shift下保留预训约束有局部价值，但并非部分微调处处最优，也没有显示普遍更高样本效率。于是适配范围要与ID、同型轻shift及新类型重shift分别绑定，再看真实任务return，不能由特征可视化或一个总均值选择。不同encoder的预训人口、分辨率、参数量和目标共同变化，同环境交互步数不等总计算相同；全部预训/适配、worldmodel与policy训练及迁移评估都计费。视觉支持、ID能力或总预算失配时，保留原CNN、冻结或更小更新面与真实反馈，不把外观鲁棒性提升为新动力学、物理安全或任意域泛化。

<!-- source-family:SF-2025-ARXIV-2509-12531 -->

更换worldmodel内的函数族也应逐consumer验收，而不由表示定理宣布全栈替代：保留GRU/RSSM、目标与交互预算，分别替换视觉入口/decoder、reward与continuation heads、actor/critic，才能区分哪一处需要空间先验、哪一处只需低维非线性读口。[KAN-Dreamer的有限组件对照](https://arxiv.org/html/2512.07437v1#S5)采用张量化固定网格KAN/FastKAN，参数总量接近不等FLOPs、各组件容量或优化路径相同；视觉flatten还同时改变CNN归纳偏置。单一walker任务中，视觉FastKAN虽提高FPS，达到同回报阈值却更慢；prediction-head近似parity亦不证明其内部函数更真实或可解释，保留GRU更不验证recurrent替换。应分别绑定组件/网格、输入支持、训练目标和参数预算，报告最终return、样本及达到同质量的墙时。网格展开、编码重构、想象rollout、policy更新、编译/预热与独立任务回归全部付费，单任务点估计不授跨环境稳定性。支持、质量或总费失配时，保原CNN/MLP与RSSM、较小替换面和真实反馈，不由更快单步或函数表达能力批准更好的世界状态、净学习加速与控制安全。
<!-- source-family:SF-2025-ARXIV-2512-07437 -->

世界模型的decoder还可在训练时预测特权变量，而不是重建全部像素：由真实可得的历史观测形成latent，用模拟器state、相机或动力参数监督可读估计，再让policy在latent imagination中学习。[SkyDreamer的受限分支](https://arxiv.org/html/2510.14783v1#S2.SS7)部署时不读取这些真值；decoded位置用于更新已知赛道的进度，仍是可能漂移的belief，不是无地图状态恢复。camera intrinsics、门位置/顺序和mask producer都是输入合同，部分参数不可辨识与域外外参导致crash的反侧必须保留。模拟/特权标签、视觉增强、世界模型/策略训练与实机回归全付费；估计或观测支持不足时保可信传感器校正、较短计划与独立controller/停机，不由可解释decoder或有限连续成功取得安全授权。

<!-- source-family:SF-2025-ARXIV-2510-14783 -->

预测目标还可以先经过有损的语义分割，而不是选择另一层连续视觉feature。一个受限机器人分支把离线semantic masks按固定palette编码为RGB，复用视频VAE，从短RGB history预测未来mask latents；随后保留这条backbone，将动作作为另一扩散分支训练，第二阶段只对action计loss。Mask是训练pipeline给出的类别瓶颈，第二阶段冻结的是codec而不是所有预测权重；action head读取backbone特征，也不等于控制器直接消费已验证的未来mask或真实物理状态。

[Mask World Model的有限外观扰动对照](https://arxiv.org/html/2604.19683v1#S3)支持减少背景/颜色干扰的分支，但mask丢失纹理、材质或细接触信息后未必仍足够，外观鲁棒也不等新任务动力学泛化。多view、预训练与动作适配的配置差额须保留，OOD绝对成功仍远低于ID，不能仅用相对保留率签发可靠控制。分割制备、VAE/预测训练、双view和完整动作采样均付费；类别错误、细节必要或闭环回归时，保留RGB/更丰富表示、真实观测刷新与独立controller，不由semantic标签自证物理充分性。<!-- source-family:SF-2026-ARXIV-2604-19683 -->

Latent dynamics也可与action flow共同训练，让同一表示既支持未来预测，又产生可被planner改进的动作proposal。接口须明确训练信息如何流动：state query读取history与clean action，noisyaction读取history与自身causal noisy prefix而不读clean action，history也不能反读clean action，避免间接泄漏；goal另作为action条件，随机投影的isotropic分布约束只是anti-collapse目标，不是完整world-state真值。部署可直接采样policy chunk，或在有goal时从这些proposals出发，经latent rollout/goal cost再refine，两者是不同消费目标。[LeWAM 的有限对照](https://arxiv.org/html/2610.12818v1#S3)支持共训兼容性，却不证明所有表示probe或physical task优于独立policy；operation-count比也不是等质量墙钟。共训、regularization、全部candidate/rollout/gradient与反馈付费，encoder metric仍须由行动结果裁定。goal、接触或proposal支持失配时，保留独立dynamics+policy、显式simulator、短horizon重观测与可信controller，不以latent距离、isotropy或自洽想象批准执行。<!-- source-family:SF-2026-ARXIV-2610-12818 -->

未来视频还可先生成低清动态 preview，再以 flow matching 从上采样 latent 到高分 latent，并用 degradation 给接触细节重建留空间，而不每个预测步都做完整高分合成。[有限两阶段分支](https://arxiv.org/html/2606.32028v1)的语言 goal 条件不是 action 反事实 transition；vision-only、无 robot-state 的 diffusion action expert 消费预测高分辨率帧的编码，action loss 还回传两支，不能把想象视频当测得物理状态。5B preview/2B refinement、fine-only/preview-only 与1/4/8 NFE有质量代价，4NFE不是免费高分解码。两段预训/latent degradation、VAE和DP、完整动作与质量回归均计费；接触、goal 或净预算不合时，保留单阶段模型、更短预测及可信真实反馈，不由生成保真或局部倍率批准物理因果/控制安全。<!-- source-family:SF-2026-ARXIV-2606-32028 -->

连续表示预测还要明确哪一端接收梯度，而不只决定预测空间。一条不以像素重建为训练目标的分支让当前观测先产生连续 embedding，再由带 action 的 recurrent dynamics 形成下一步 hidden，并预测未来观测的 embedding；cosine loss 对目标端 stop-gradient，reward、episode continuation 与 latent KL 仍分别约束任务信号和动态状态。它省去重建目标，并没有取消表示学习或下游反馈，也没有证明常量表示不可能出现。独立训练的可视化 decoder 只能展示 latent 的某些信息，不能重新取得环境真实性或控制权。<!-- source-family:SF-2026-ARXIV-2603-07083 -->

不用 EMA target 可以减少一套目标网络状态，但同时更新的 encoder 仍会让目标漂移；给 predictor 更高 learning rate 只是协调更新速度的配方，不保证先到 fixed point 或训练收敛。[受限 Crafter 对照](https://arxiv.org/html/2603.07083v1)保留预测目标的消融，却使用与部分引用基线不同的训练比例和测量来源，不能据此认证同预算质量或计算效率优势。表示相似、reward 和累积任务结果也须分别验收；collapse、目标失准、关键视觉细节丢失或长 rollout 不稳时，应保留像素重建、更稳定的目标更新或显式状态监督，再让真实行动结果裁定哪条路径合适。

这条分支还必须把“预测未来”与“更强的同帧特征学习”分开验收。在受限的部分可观测导航实验中，保留同一 temporal Transformer、训练步数和随机种子设置，只把 next-step embedding 目标改成 same-step，长记忆任务的收益便明显减弱；因此不能把收益全部归给新增骨干或 anti-collapse 组合。预测未来的监督可能迫使状态保留当前画面之外的历史信息，但代价是额外预测器与目标漂移，且这组消融只支持作者 Rooms 任务中的条件性判断：短时近全观测控制中，较简单的同帧表示或像素重建仍可能足够，不能据此推出真实环境的长期记忆或安全保证。

<!-- source-family:SF-2026-ARXIV-2603-02765 -->

让 predictor 读取历史，也不能使一个不含运动的 target 自动成为完整 dynamics state：若单帧观察仅为 configuration q 的函数，而速度不能由 q 决定，则拟合该帧 target 本身无法辨识速度。[受限 JEPA 运动对照](https://arxiv.org/html/2610.04585v1)把 pose 与无 bias 的差分 motion targets 分支，并分别 regularize；它仍以前端三帧构造输入，不能与单帧当相同观察预算。该结构指出 target 可辨识性与 predictor memory 的不同职责，不证明任意空间／时间解耦；正面 planning 主要在 synthetic 环境，多帧或 GRU 在多种环境仍更好，Reacher 照片也是仿真，某些 motion probe 接近 chance。越过 GT 的 branch 分数或只重训 GRU 的 seed 分析，都不授更准确或 TI 更稳定。额外历史、差分目标、分支训练与完整规划计费；目标缺关键信息或多步质量反退时，保留 RSSM、多帧 target、更完整状态与真实观测，不由低维预测损失认证物理充分性。<!-- source-family:SF-2026-ARXIV-2610-04585 -->

即使预测分布校准良好，也不一定知道未来为何分叉：同一观察可能混叠了会左右结果的微状态，也可能是声明状态固定后仍有外生扰动；两类环境可以给出完全相同的未来分布。[ClosurePairs 的受限对照](https://arxiv.org/html/2608.00591v1#S2)固定观察与动作，先改变与此观察相容的微状态，再在每个固定微状态下重复独立扰动；若能跨微状态重放同一组扰动，还须把状态与扰动的交互计入，不能直接把配对差当成纯状态效应。这个拆分针对指定状态边界和结果方差：主要是观测混叠时验证增加历史或传感证据，固定状态下仍分叉时则保留随机后继给规划器。重置、扰动独立性或覆盖不足时，不靠增加同类视频或提高预测分数强行归因；先保留分支、缩短预测并等待独立观测，配对试验与重复 rollout 本身也要计费。<!-- source-family:SF-2026-ARXIV-2608-00591 -->

当表示还要同时保存内容和轨迹进展时，regularizer 的作用坐标也应单独选择，而不只把多个目标相加。一条[受限 JEPA 分支](https://arxiv.org/html/2605.31111v1)固定正交的 progression/content 子空间，让时间 triplet 作用于前者、分布 regularization 作用于后者，同时保留完整 latent 的下一步预测；这只使相应损失对 latent 的直接梯度支持分离，共享 encoder 的参数梯度仍可相互影响。角度读出可提供轨迹内 phase，却不等跨 episode 的标定距离或真实可达性，单用 progression 做 goal matching 还会失败。维度、辅助条件和规划 cost 须分别验收，有限四环境/选维度与单 seed 反证不授唯一因果或通用最优。所有正则、额外训练、候选 rollout 和 CEM 重规划都付费；内容、运动或目标支持失配时保留完整表示、原下一步目标与实际反馈，不由子空间正交或平滑 phase 认证充分 world state。<!-- source-family:SF-2026-ARXIV-2605-31111 -->

表示目标换成 latent 后仍要问：**监督是否指定了变化发生在时间轴的哪里**。若一段操作只在稀疏 waypoint 上匹配 latent，flow 可以学到端点却在中途冻结物体、临近终点突然跳变；更低的平均 pixel L1 甚至可能奖励“少动”的模糊预测。条件性修复是在训练 rollout 中沿 decoder 路径加入中间帧监督，并与 object motion/temporal concentration 一起评估，使时间结构而非仅端点进入 objective；推理仍可保持原 latent 表示，不必把 decoder 变成动作权威。这增加 rollout 解码与监督成本，错误的像素权重也可能重新诱发外观过拟合。Frozen Flows Forget 只在 ODEWorld/LIBERO 的作者设置中显示该失效与修复，不证明所有 frozen-latent world model 都会丢运动；若状态仅用于静态语义、无需连续动作，稀疏 latent 目标仍可能足够。<!-- source-family:SF-2026-ARXIV-2609-28414 -->

重建器也不必独自承载外观与运动。若已有视频生成 prior，可让可学习的离散 future codes 经 projection/cross-attention 进入其去噪路径，原重建分支只提供低保真的 motion guidance，并在这条条件支路 stop-gradient；生成监督仍可更新 prior 与 code 接口，而不让 guidance 支路独占对 codec 的训练压力。改变的是训练梯度与表示职责，不是冻结视频模型或分离出真实因果动作。[VideoWorld2 的受限组合消融](https://arxiv.org/html/2602.10102v1)支持这项分工，但非完整 factorial，随机/冻结 prior 的反侧与 N4→8 的退步不授外观完全剥离；CALVIN 少 action 标签仍低于 full-label 参照，动作 head 与真实 controller 继续必要。额外预训练、联合适配、motion 分支与生成均付费，不能凭 video-only pretraining 称零标签控制或生产加速；motion/code 失配时保留完整重建、更明确的动作监督和真实闭环。<!-- source-family:SF-2026-ARXIV-2602-10102 -->

同一latent dynamics模型还可以同时学习action与下一state，再由部署方式决定怎样消费，而不为规划、模仿和逆动力学各训一份权重。[受限联合分支](https://arxiv.org/html/2607.04978v1#S2)让action从噪声走向动作，state则从上一clean latent经bridge走向下一latent；两轴时钟和输出目标不同，训练主要落在推理实际查询的noise-square边缘，同时保留diagonal。固定同一checkpoint可作goal-conditioned候选规划、goal-blind动作采样，或先预测future latent再用inverse条件出action；把conditional mean交下游只是点估计，不是对全部未来状态精确边际化。Goal未显式输入的路径只有在画面含目标、或示范续接与任务容忍度足够时才有支持，不能与显式goal规划混作相同权限的速度比较。Matched-compute内点采样及删mode对照显示跨消费者耦合：未被部署查询的diagonal仍可影响训练稳定，删video mode却可保三条受测路径，不能说五mode全都必要。现证据仅小模型、近专家离线数据和模拟；多mode训练、encoder、全部采样及规划候选均付费，支持或目标接口不合时保专用predictor/显式planner与真实反馈，不由共享权重认证任意任务可互换或物理安全。
<!-- source-family:SF-2026-ARXIV-2607-04978 -->

### Inverse Dynamics 是有前提的 Anti-collapse Regularizer

学习latent dynamics时，监督目标本身也在随encoder变化：只让预测下一latent接近编码后的下一帧，encoder与predictor可以共同输出常数而取得零误差。例如动作均匀取 −1 和 +1。若前后两帧始终编码为同一个常数，逆向读出只看这两个编码，便只能猜一个固定值 `u`，平均平方误差是 `[(u+1)²+(u−1)²]/2 = 1+u²`。低于 1 才能在这个例子里排除这类解。若成功动作几乎总是 +1，光猜 +1 也会很准，原阈值就不适用。

一条[受限sensorimotor分支](https://arxiv.org/html/2606.20104v1#S3)另由真实前后两帧的编码恢复中间action，与forward loss共同更新encoder；若平方inverse error低于最佳常数预测的action方差，至少排除了完全常数表示，却不证明保留全部state、Markov充分性或未见动作的真实后果。两端action本不可辨、行为policy让distractor与动作相关，或另一任务需要原先不可控信息时，这个选择也会失败；单帧编码还看不到velocity。Exact equivariance下的组合结论不能直接搬给近似训练网络，dot-world低维几何亦不认证一般动力学。作者四项模拟中正则化都有效，部分物性probe与二维任务并不优于Gaussian约束，λ仍需环境级搜索；离线采集、inverse头、全部CEM候选/失败rollout与回归均付费。支持、反塌陷或真实闭环质量不合时，保history、重构/分布正则和较短预测，以真实反馈验收，不由更低latent误差批准物理可执行或安全。

这份action-information目标仍须与观察重构、多视图一致或外部state测量共同验收，不以恢复action代替未控状态；这些是本书的任务验收边界，不是该局部实验已辨识完整world state。
<!-- source-family:SF-2026-ARXIV-2606-20104 -->

即使整体表示没有塌成常数，规划需要的局部关系仍可能丢失。[受限 JEPA 对照](https://arxiv.org/html/2608.05720v1#S3)把三份证据分开：同一物理态只变更观测外观，检查外观差异是否压过真实状态转移；对物理上相远的状态，检查 latent 中是否仍挤在一起；从同一状态分出两个动作，分别测量观测到的后态经编码后的间距与模型预测后态的间距，检查预测是否压缩了动作分支。这最后一项比较的是两种 latent 间距，而不是把预测当实测轨迹。训练可用物理状态标签、受控扰动与成对动作结果来约束这些结构，辅助头不进入部署模型，但标签、配对采集、训练和规划回归仍要付费。四项模拟、三个种子中，Cube 的 MPC 成功率由 70.00% 升至 78.10%，PushT 的三项诊断都改善，规划成功率点值却略降（[Table 4 与附录 C.3](https://arxiv.org/html/2608.05720v1#A3.SS3)）。这些诊断不是动态充分性的证书；若配对支持、动作排序或闭环结果不合，保留原重放与外部状态证据、缩短想象时域，实际动作仍由[第26章的控制闭环](26-multimodal-embodied-vla.md#闭环主干)验收。<!-- source-family:SF-2026-ARXIV-2608-05720 -->

如果要找出「这次动作究竟改变了哪一项」，只从前后两帧认出动作还不够。想象夹爪推杯时桌边的灯也会闪烁。固定当前状态，记下一刻的杯位为 `u`、灯光为 `w`。若推动与不动时，两者的联合密度分别可写为 `p推(u) q(w)` 和 `p静(u) q(w)`，则对同一后态取比值，在分母为正处只剩 `p推(u)/p静(u)`。这里「不动」是校准过的空动作（no-op），允许杯子靠惯性继续滑动，不是把上一帧复制一次。

[按动作与空动作的密度比识别可控因素](https://arxiv.org/html/2510.02484v1)还要跨过从状态到图像的一步。两次若经过同一个光滑可逆观测映射，且逆映射可微，在同一观测处换元，分子和分母会乘上同一个逆映射雅可比行列式的绝对值，于是仍能约掉。若灯恰由夹爪触发，或者负例混入会改变灯光的别种动作，共同的 `q(w)` 就未必存在。把所有其他动作混作负类训练分类器，不能据此声称已估出以空动作为分母的比值。

从一次抵消到识别各个因素，还须在给定状态下有相应的动力学分解、单次动作只影响特定因素、密度为正且有共同支持、干预充分、比值准确，相关的对数密度梯度差也须满足稀疏条件。结论只到因素置换与各因素内部的可逆变换，普通对比损失不自动满足这些条件。一步推不动的门仍可能决定任务成败，因此要保留完整观测、预测或外部状态，分验可控因素、未控任务变量与下游结果；因素回归分数和较低的非对角项不能替代规划成功。交互和空动作采集、多套能量函数、正逆向训练、用真实因素调参与独立回归都要计费。基准、支持或任务所需状态不足时，保留完整潜状态、已标定动作与可信模拟或真实反馈，不凭因素分离批准物理控制。<!-- source-family:SF-2025-ARXIV-2510-02484 -->

没有已校准的 no-op 而已有可查询的动作条件预测器时，还可以只比较**同一状态下不同动作的相对预测**。用 \(f(z,a)\) 表示预测后态，声明候选动作的参照分布后，读取 \(f(z,a)-\mathbb E_{a'}[f(z,a')]\)。任何对共同状态、同一组候选动作都完全相同的加性成分会抵消；动作相关的干扰不会随之消失。有限采样的均值也消去样本中相同的项，但剩余读数仍取决于采到哪些动作。这既不是 action/no-op 的密度比，也不是从真实后继回推另一个动作的结果；应保留未中心化的后态路径，让任务仍能看见不由本动作改变、却可能影响成败的状态。<!-- source-family:SF-2026-ARXIV-2608-06706 -->

[动作均值中心化的受限对照](https://arxiv.org/html/2608.06706v1#S3.SS4)中，FourRooms 的独立干扰下，中心化分支保留了动作读出，并改善受测 MPC；让干扰随动作变化时，读出和控制都退化。冻结 RePo/TIA 的结果只支持探针与部分局部方向对照，预注册的 DMC 控制检验没有得到同样收益。应计候选动作查询、采样或并行预测、额外读出与真实控制回归的成本；预测误差、参照失配或实际闭环未通过时，保留完整预测、可信模拟和真实反馈，不由相对读出放行动作。

当只有前后 observation 而缺少当前阶段的 action label 时，可以进一步把 forward 与 inverse 模型轮换为彼此的冻结反馈：训练 forward 时，以 frozen inverse 对所给 action/描述的恢复 likelihood 奖励生成 transition 的可辨识性；训练 inverse 时，以 frozen forward 对实际后态的 likelihood 奖励所提 action 对观测的解释。两个责任分别是 recoverability 与 observed-data fidelity，不是同一个模型自评就证明真实因果动作。state-only 只描述后续 RL 数据：作者视觉/语言模型先有带标签 warmup，不能把整条训练路线称为无监督动作学习。

双反馈增加模型驻留、rollout、奖励计算与交替训练成本，也可能共同偏向可辨但错误的捷径。ELBO 身份需要 reference/prior 和 `β=1` 等条件，受测部分配置 `β=.1`，GRPO 的归一化 advantage 更不自动保证 exact coordinate ascent；不能据互验或 uniqueness 统计宣布无 reward hacking。[原始证据](https://arxiv.org/html/2602.06130v1)的长 horizon 评价最多 T6 且样本经任务完成/失败过滤，重复迭代和共享权重还可能退步；文字/图像 judge 也不是 actuator 或 world-state 真值。反馈失配、不可辨状态或任务风险上升时，应回退带校准动作标签、更完整 observation objective 与真实环境闭环，保留 forward/inverse 分责而不将其互相认证为事实。<!-- source-family:SF-2026-ARXIV-2602-06130 -->

没有同步action标签时，inverse模型是一个选择；若视频中的主要运动可归于稳定的egomotion轴，也可先把固定点位移投影到数据PCA坐标，用它给生成器提供有符号、可缩放的控制输入。这里先验是egomotion主导主要variance，不是PCA自动区分物理动作、行人或相机误差；训练mean的零点也不等静止，no-op须由零位移单独校准，tanh后的加法/缩放只在未饱和范围局部成立。未出现在数据中的运动轴不能由这种投影认证可控。

[受限action-forcing训练](https://arxiv.org/html/2609.30595v1)让冻结decoder–tracker–PCA teacher只前向测当前生成latent的rendered motion，在线critic学习该测量；generator更新时冻结critic参数，把读出拉向真实训练window的motion target，不能把两个label混为teacher真值。Decoder无梯度不等无费用，critic可失准；训练readout兼作评价也要保留metricalignment疑点。验收分开原context延续、符号翻转/组合与no-op，静止画面通过quality不能代替动作跟随，其他场景动画仍应活动。Reverse过采样、batch改变epochs、异构接口与有限judge使收益不能外推全动作/实时安全；越出支持或反馈失准时回退带校准标签/更完整motion supervision、原生成器与真实环境闭环，不把signed latent当actuator command。<!-- source-family:SF-2026-ARXIV-2609-30595 -->

前述 inverse-dynamics 辅助目标不能直接升级成“主要预训练目标”。在 GUI Agent 中，若目的在于从廉价探索学习 action→outcome，而不是从完整成功轨迹模仿专家，先预测执行后的界面描述可能比反推动作更符合下游需要：真实界面 transition 提供观测，VLM 只负责将它表述成训练标签，之后还要用任务轨迹对齐用户意图。观测来源真实不等于生成描述无误，也不证明所有界面已经被探索。

[UI-Oceanus 的固定 transition 语料对照](https://arxiv.org/html/2604.02345v1#S5.SS3)中，部分 inverse-dynamics 配方的 action accuracy 低于不做 CPT 的基线，forward 目标较好；另有 149 条指令的线上人工验收。它支持把任务目标与可辨识信息配对，不推翻 inverse loss 的辅助 anti-collapse 用途，也不证明模型已学到完整因果环境。探索副作用、标签解释偏差、额外 CPT 与能力遗忘都要计入；探索不可授权或目标只需局部动作时，示范学习与短程 reactive policy 仍更简单。

<!-- source-family:SF-2026-ARXIV-2604-02345 -->

如果视频来自没有共同 actuator label 的多个域，inverse 接口还须选择容量，而非只问能否恢复一个离散代码。一条受限分支用冻结的 frame-causal V-JEPA2L encoder 编码前后态，inverse 提出 128 维连续 action，joint teacher-forced forward 消费它预测后态，以稀疏、variance/covariance 约束与噪声控制容量；VQ 则用有限 codebook 施加另一种瓶颈。[LatentAction 的对照](https://arxiv.org/html/2601.05230v1)支持两种条件替代，不证明学到跨 embodiment 的共享 actuator 坐标。camera-relative、spatial-local 的变化仍混有观测因素，实际控制另需真实 action/history 训练 adapter，预测、cycle consistency 与 adapter 控制不是同一个选择压力。<!-- source-family:SF-2026-ARXIV-2601-05230 -->

容量越大不必控制越好：action-only 条件可生成不动的视频，离散 cycle 更接近 1 却预测较差，规划也非全部任务最佳；简单、已校准的 action 空间仍可用 VQ。负 `βKL` 的字面写法不授唯一执行 loss；静态正则系数与受限训练配置须另验。30k steps×batch1024、16 frames/4fps 之外，冻结 encoder、inverse/forward、视频 decoder 与 CEM 搜索仍付费，硬件/precision 缺失不能外推实时成本。坐标或 adapter 失配时，回到真实 action 标签、更完整 observation 和真实环境闭环，不让可预测 latent 自授动作权限。

若latent action必须被已有的强视频生成器消费，训练还可先固定消费者的参数，而不是先把一份独立小型forward模型训练完再丢弃。让inverse模型从真实前后观察提出瓶颈code，把它经新条件支路送入pretrained生成器；warm-up只更新producer、量化器与条件支路，损失仍穿过冻结消费者对输入求梯度，之后再开放共同更新。冻结参数不等切断反馈，这个次序试图先建立可消费的控制信号，再允许双方适配；它与冻结LAM后二阶段训练或从头joint是不同分支，不由codebook较健康认证动作已被因果辨识。

[CoLA-World的受限对照](https://arxiv.org/html/2510.26433v1#S3)观察到随机latent producer与pretrained消费者直接共训易退化，先warm-up后共训较稳定；这不证明所有模型都必需同一时长，或“消费者忽略动作”已是唯一成因。未来帧提取的GT latent仍是特权评价输入，真实action接口另需标签/adapter与闭环验收，预测、线性probe及规划各有反退；同训练steps不等两条路线的网络/反传和数据支持相同。原video prior、IDM/量化/条件路径训练、warm-up/共同适配、动作adapter及全部MPC候选和真实结果回归均付费；塌陷、动作支持或净收益不稳时，保独立LAM加固定接口、带校准动作标签的模型或较短预测与真实反馈，不由共训与更好FVD签发通用因果控制、全部指标无损或安全规划。<!-- source-family:SF-2025-ARXIV-2510-26433 -->

不同视频域没有共享 action label 时，latent action 的坐标还可由外部 effect reference 部分约束，而不是只靠重建选择任意局部坐标。一条受限分支以冻结视频 encoder 的逐帧 pooled-feature 差作为共同参照，将 latent-action 序列均值经 MLP 映射后与该 effect 方向对齐；world model 再消费冻结 latent action，具体控制阶段另训练 action adapter。这个 reference 限制的是观测 effect 的表示自由度，不是辨识 actuator command 或唯一物理动作。 [必要机制与非辨识边界](https://arxiv.org/html/2602.10104v1)。<!-- source-family:SF-2026-ARXIV-2602-10104 -->

平均逐帧差会望远镜化为首尾 feature 差除以长度，不能因此声称保留完整时序、逐动作 credit 或细粒度接触。camera、ego、其它对象与环境变化也可能混入同一 effect；有限跨视角 probe 和生成对照只支持局部可读性/控制取舍，不授跨 embodiment 因果转移。冻结 encoder、alignment、world-model 训练及 adapter 都付费，部分配置反退；reference 支持失配或控制不可靠时，保留带真实 action 标签的 inverse/forward 目标、更完整 observation 与真实环境闭环，不让共享方向替动作验收。<!-- source-family:SF-2026-ARXIV-2602-10104 -->

没有共同动作标签时，中间接口也可先保留多个随track移动的局部运动片段，而不把整帧变化压到单一方向：用flow、前景mask与keypoint tracker裁局部flowpatch，分别编码同帧parts关系和各part的因果时间历史，masked重建后由汇聚token条件化预训dynamics；下游再经adapter把该状态接到读取真实action的第二dynamics。[受限局部运动分支](https://arxiv.org/html/2607.00808v1#S4)因此把视觉motion代理与本体控制接口分开，flowpatch不自动成为actuator command，MAE/KL亦不证明唯一动态因子或morphology无关。相机运动、首帧mask与track漂移可共同污染parts，GlobalFlow对照替换整个encoder，局部仿真收益不能全部独归局部性或外推真机。Flow/mask/tracks、预训、两个dynamics/adapter及全部RL交互都付费，样本效率不等端到端省算；track、运动支持或真实action适配失配时，保pooledreference/原latent接口、带校准动作标签的短程模型与真实反馈，不由跨域重建图或motion名称取得物理控制权。<!-- source-family:SF-2026-ARXIV-2607-00808 -->

动作坐标还可以按变化因子分开，而不强迫环境状态彼此独立：每个 inverse model 读取全部当前 slots 与本 slot 的后态，只提出自己的 latent action；对应 forward model 仍读取全部当前状态，却只消费本因子的动作。当前状态因此可表达对象交互，动作入口限制则鼓励较稳定的 factor–effect 分工，temporal slot attention 帮助维持历史对应，但不证明因果实体或永久身份。[受限对照](https://arxiv.org/html/2602.16229v1)中，放开所有后态/动作入口可以保持近似预测质量，却降低部分 factor 读出指标；共享动作的对象也可能合成一个 slot，所以 prediction error 不能单独验收分解。评价预测先从真实未来帧抽取动作，控制仍需带标签的 action decoder，不是无未来参照的 open-loop planning。联合 factorizer、多个动作模型与容量正则增加训练和状态成本；分解不稳定、动作不可辨或标签接口不足时，monolithic transition、带校准动作标签与完整 observation 路线仍合理。<!-- source-family:SF-2026-ARXIV-2602-16229 -->

### 从黑盒 Transition 到 Operator-structured Dynamics

单体 `F(z_t, a_t)` 能灵活拟合各种交互，但预测错了，很难看出是原有运动的延续不对，还是漏掉了新作用。先想一个标量速度 `h`：只用 `αh` 推进，换任何有限的 `α` 都无法让静止的杯子动起来；加一项偏移就有了从零起动的可能。这提示可以把更新分成乘在当前状态上的算子和相加的驱动项。

[LEON](https://arxiv.org/html/2608.27259v1) 式 (9)–(11) 先把状态映成可学习的观测量 `h`，与动作等条件合成上下文 `ξ`，再计算 `Δh=A(ξ)h+b(ξ)`，按步幅 `η` 加回当前值。不同情境共用一组基算子，只调组合系数。关键是 **两项都读上下文**：动作也可改变已有状态怎样传播，不能把第一项命名为无动作的真实动力学、把第二项直接读作物理外力。

分路的价值在于可以逐路干预、跨动作比较和局部替换。作者在同一已训练的受迫振子模型上分别去掉两路，分布外滚动误差都变大，去掉乘法项影响更大。它说明这个预测器用到了两条路，不证明分解唯一，也不替代未见动作的环境干预和闭环验收。若共享的基不适配、组合误差大或数据不足以检验分工，仍应保留单体模型作对照。

结构先验也可通过另一条训练信号进入动力学，而不把forward predictor替换成符号执行器：以可学习向量算子近似AND/OR/NOT，组合观测与动作形成前提，再将多步前提递归组合到下一观测的implication表示；同时用双重否定、恒等与互补等关系作软正则。[受限双系统分支](https://arxiv.org/html/2510.24546v1#S4)让已有latent dynamics与这份辅助信号共同训练，部署可只保留动力学路径。算子名称、随机换序或较小相似度loss不证明精确布尔代数、真实因果或全局一致，观察/动作来源、逻辑向量、递归深度与两条更新接口仍应可回查。

把逻辑向量写进概率式前，还必须说明如何得到正标量势以及归一化；向量乘density并取log，不能仅凭Jensen不等式认证为normalized概率模型。原文“靠近True、远离False”的文字与所印相似度差最小化方向也不一致，不能静默翻号后宣称已有完整配方；本次只保辅助约束接口，不采所宣ELBO或长期一致保证。更多递归深度/horizon仍可退，离线训练不计在线逻辑推理不等实测零延迟。真实轨迹、ray-tracing/仿真制备、两模块训练、全部想象rollout与独立真实反馈回归均计费；逻辑支持、数值目标或预测质量不合时，保原RSSM/显式simulator、较短horizon与真实观测，不让内部自洽取得物理状态和动作安全权限。

<!-- source-family:SF-2025-ARXIV-2510-24546 -->

对象数量与关系变化时，按类型共享同一机制，也不保证新组合中的结果已可识别：来源只出现一个输入，逻辑或与异或可以完全一致，目标同时出现两个输入才暴露差异。[受限关系因果模型](https://arxiv.org/html/2606.14892v1#S4)因此把schema、当前关系骨架和机制父输入分开；迁移需声明可用图、混杂条件，以及目标父输入是否被来源支持。已知充分的聚合可把不同大小邻域映到同一输入，未经证实的聚合却可能丢掉决定结果的计数。有限离散模型下的精确拟合与全局极值是识别条件，不是有限训练后两个网络输出接近就获得证书。关系/图制备、样本与全部拟合和极值搜索都付费；新邻域、混杂或聚合资格未验时，保固定骨架模型、显式simulator与新观测，输出Unknown，不由可交换slot或共享参数批准任意组合的因果后果。

<!-- source-family:SF-2026-ARXIV-2606-14892 -->

更换整个 transition model 的代价高时，也可在冻结的 JEPA 接口前后加入小 residual adapters，保留原编码与预测路径。一个 test-time 分支用最近五步经验作 one-step 适配，以经当前 encoder 校正后、stop-gradient 的目标表示监督预测；这个目标不是 raw physical truth。冻结参数不截断对输入/adapter 的梯度，planner、预测器和真实观测仍有不同身份；episode 切换时重置适配状态，并保留所假定的稳定 proprioceptive 接口，不能跨任务静默继承残余。

局部残余把更新限制在较少参数，却仍支付梯度、缓存、适配与规划成本，参数高效不等总 compute 更低。受限 Sandwich-Residuals 结果中，Red-Density 与 Cube 仍有反例，不支持任意变化都可由这组接口吸收或通用稳定闭环。表征目标可能随 adapter 移动，one-step 改善也不证明长 horizon 校准。观测身份、身体状态或适配质量失配时，应回到冻结基座、更短预测与真实观测，而不是以较小更新签发物理模型正确性。 [必要机制与反证](https://arxiv.org/html/2609.21740v1)。<!-- source-family:SF-2026-ARXIV-2609-21740 -->

重置 episode 不必重置对环境动力学的学习，但前提是多个 episode 仍处于同一改变后的环境。保持感知编码器与 reward head 固定，用实际执行的动作和随后观测更新 predictor，可以把 predictor 参数、optimizer state 和训练窗口一起作为 deployment 状态保留。[受限 JEPA 对照](https://arxiv.org/html/2610.00722v1#S3.SS3)把“更多更新”和“覆盖动作块内更多起点”分开：同等更新预算下，密集时间窗口优于重复稀疏窗口，随机重放同一密集窗口集合的额外收益较小，不能把改善都归给 replay。在线梯度、窗口驻留和重新规划均付费；单次固定动力学变化下的仿真结果不保证跨任务、再次变动或真实控制安全。不再满足部署身份、状态隔离或适配预算时，明确重置，回退冻结预测器、较短规划和真实反馈。<!-- source-family:SF-2026-ARXIV-2610-00722 -->

测试时适配也可以不更新参数，而只改预测器读取的历史状态。一条[受限导航分支](https://arxiv.org/html/2506.23468v1)从固定大小的feature memory召回与当前history相似的槽位，混入当前表示，再把被召回槽位向新history作前向平均更新；由此让同一latent predictor和waypoint消费者读取随经验变化的条件，不是给每次测试反传，也不等已经学到真实环境新规律。随机初值、相似度归一、空支持与槽位生命周期必须明确，跨episode累积又会使评价依赖测试顺序；冻结权重不能证明每episode状态fresh或没有历史泄漏。应绑定观测/动作/encoder、memory初态和每次读写、reset范围/顺序及候选预算，分别验预测、真实导航结果与原无适配基线。更多槽位仍会反退，局部平均instruction时间不批准最坏deadline；训练、全部检索/写回、memory驻留与规划/真实反馈均付费。支持、隔离或预算失配时，保留冻结history、每episode明确重置与短horizon真实观察，不让相似memory或想象轨迹取得世界状态与动作提交权。
<!-- source-family:SF-2025-ARXIV-2506-23468 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-12347:start -->
同一个 observation space 内也可能存在不同的动力学与噪声结构。把低维 proprioception 和高维 depth 直接交给一个共享 encoder，接口简单，却会迫使同一 latent 同时拟合非线性身体动力学、视觉冗余和随机遮挡。一个条件分支分别建模：把 proprioceptive state 提升到近似线性演化的 Koopman latent，把 depth observation 压成带 deterministic recurrence 与 stochastic state 的 RSSM latent，最后才由 actor 读取 fused representation。两个 world model 各自拥有 modality-specific transition proposal，fusion layer 只拥有组合后的 policy input；新 sensor observation 为 state estimator 提供校正证据，controller 仍拥有动作提交权。

分治减少表示目标冲突，却增加双模型训练、latent 尺度/时间对齐、teacher–student gap 与融合后的错归因；任一通道 stale 都可能产生内部一致但错误的 action belief。模态弱耦合、数据不足或 control deadline 极紧时，共享 encoder 与 observation-only policy 仍更容易验证。DWMP exact-v1 的 visual-model 对照、两阶段训练检查、仿真 traversal 与 Unitree G1 pass-rate 只支持作者障碍布局中的可行性；它不证明 Koopman latent 全局线性、RSSM state 具有因果或 control-sufficient 语义，也不构成真实部署安全保证。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-12347:end -->

连续时间下，动力学资产还可以保存光滑observable的条件期望怎样瞬时变化，而不直接生成下一帧或下一latent：在动作仿射drift、状态无关扩散等适用条件下，将自主部分与动作相关部分组成生成元，拟合时不绑定单一reward，再让固定policy的折扣resolvent读取reward；优化policy则另交受限HJB求解。[一条受限operator分支](https://arxiv.org/html/2511.10383v1)因此把可复用动力学与任务价值consumer分开，不是任意视频模型已经获得解析控制资格。状态/action坐标、时间与噪声、导数或真实transition的可见权限、kernel/算子域和采样支持须与资产共同保存；新reward、动作penalty、discount和policy支持另行验收，平均state-action拟合误差不能无条件转成某条policy上的误差。谱隙只改善非constant分量，不能给全绝对value继承同一更快收敛率；理想导数数据也不等有限步带噪transition，后者另有偏差/方差与覆盖条件。全部数据/导数估计、核构造/选参/分解、每个新任务的价值与policy求解及真实rollout回归均计费。域、覆盖、数值或净收益不合时，保显式可信动力学、普通transition预测和短horizon真实反馈，不由reward-free命名、有限样本界或一次成功曲线批准任意目标、全局最优和物理安全。

<!-- source-family:SF-2025-ARXIV-2511-10383 -->

### Reason-then-Render：Transition Token 是 Proposal，不是物理定律

可将 observation transition 编码为离散 transition token，让 reasoner 根据 current observation 与 action intent 预测 token，再由 renderer 结合当前 appearance 生成 future observation。Tokenizer、reasoner、decoder 与 action schema 必须共同进入 identity。Generation quality、pairwise likelihood 或 motion transfer 只支持表示可用性，不能替代 intervention、closed-loop planning 或 physical control evidence。

交互规则也可留在显式 engine，而让生成器只渲染其发布的状态。[BoxWorld 的受限分支](https://arxiv.org/html/2610.36371v1#S3)先由 coding agent 或人工实现规则，engine 维护完整内部变量并决定交互后果，再投影成 object boxes、persistent attributes 与 dynamic status。Renderer 异步读取 latest state buffer，以 frame-local masked cross-attention 把对应对象状态送到覆盖区域，历史 attention 另管视觉连续性。这不是 learned transition token 的物理正确性升级：engine 拥有规则状态，renderer 只提出外观，engine 错误会被一致地画出来；latest buffer 也不保证每个过渡都绘制或严格按时。

这条分支仍须分别验规则与可见结果：boxes 未必含接触几何，空覆盖、漏对象与新状态/旧 history 冲突都是压力。三阶段 grounding、状态改变训练和自产 rollout 蒸馏共同变化，不能把全部提升归给状态接口；paired benchmark 的完整 state 与对照 native/text 输入不同，不是相同信息的纯架构因果。Judge 分歧人审不排共同偏差，OnTime 的时间容差与 StateFid 的边界排除不签全部瞬间正确。每规则 engine、伪标注、三阶段训练、buffer/grounding、codec 与独立状态/图像验收均计费；接口、规则或时限失配时，保显式 engine 的可信结果、短段重画或普通 renderer，物理动作仍交独立 controller，不由实时画面批准真实动力学与安全执行。<!-- source-family:SF-2026-ARXIV-2610-36371 -->

视频预测也可沿相同分责选择另一种中间表示：先把检测/关键点导出的 motion scaffold 渲染成与原视频同时间、分辨率的 pose video，用同一预训练视频 VAE 编码，再分别适配 motion forecasting 与 appearance rendering。预测器消费首帧 pose、RGB、文本及可选运动控制，renderer 消费预测出的 pose 和首帧 appearance；共享 codec 复用基座，却不意味着两个适配器拥有同一语义目标。[受限驾驶视频分支](https://arxiv.org/html/2601.09452v1)中，renderer 训练消费 pseudo-ground-truth pose、推理消费预测 pose，因而另对 skeleton latent 加噪以暴露部分条件误差。检测器、坐标/帧率、codec、控制字段和两适配器应共同保存身份；加噪只修补局部 train/inference 消费差，不证明所有长 rollout 错误已被消除。<!-- source-family:SF-2026-ARXIV-2601-09452 -->

这条分支用表示提取、两阶段训练、forecast/render 求值和控制条件换取可分开研究的运动与外观，不能把有限相同适配 compute 的比较归因于唯一模块。骨架可能漏掉交通灯、标志或车道细节，road segmentation 切片也可能更好；人类视频偏好、best-of-k 路径误差和局部多样性不等于真实动力学、闭环控制或碰撞安全。计费需包含 pseudo-pose 提取、基座与两 LoRA 训练、全部 rollout 和解码；跨硬件比例缩放的时间不是同机端到端测量。控制身份失配、pose 丢失任务必要信息或预测条件误差累积时，保留直接视频适配、更短 rollout 与真实 observation，物理动作仍交由独立 controller 和环境验收。

离散 transition 的监督也可以先绑定当前观测的类型化 prior，而不只重建完整未来画面：用运动、深度与语义伪目标组织当前 feature，再由读取当前与真实未来 feature 的 pair encoder 学习有限变化 code，以当前 prior 加 code 重建后态；冻结这套 extractor/codebook 后，policy 从当前 prior 与指令并行预测变化表示和动作，真实未来只在训练中生成变化目标。这个 code 是 learned pair representation，不是物理状态差或 actuator command；运动伪标签不认证可操纵区域，限定 variation token 的直接 attention 也不证明间接路径无干扰或因果独立。[ΔVLA 的受限对照](https://arxiv.org/html/2603.08361v1)支持这项训练/推理分责，不证明各组件必要、变化表示普遍优于 continuous/full-future 目标，目标 shape、量化 loss 与梯度接口未闭合处不补成执行 recipe。Observation 时间、horizon、encoder/codebook 与 controller identity 须共同保存；chunk 的 predicted-action throughput 不等新观测反馈频率。伪标签 teacher、prior 与 codebook 预训练、policy 训练及挑选 checkpoint、双 encoder 求值和真实执行验收全部计费；标签或代码失配时保留 continuous/full-future 监督、更完整 observation 与短 horizon 的真实闭环，不由低重建误差授动作权限。<!-- source-family:SF-2026-ARXIV-2603-08361 -->

### 跨 Batch Distribution Statistic 用方差换取 Staleness

前面用逆动力学防止表示坍塌，若没有可靠动作标签，还可以直接约束一批表示的分布。用特征函数匹配标准高斯时，某些远离主体的投影值收到的纠偏梯度反而很弱。[QQWorld](https://arxiv.org/html/2607.28415v1) 换了一种问法：把一维投影排序，给第 `r` 名分配标准高斯在概率 `(r−0.5)/M` 处的分位数，`M` 是参加排序的样本数。惩罚投影值和该目标的平方差。名次不变时，偏得越远，拉回的梯度越大；交换名次时目标会跳变，不能说排序处处光滑。

显存只能让 32 个样本参与反传时，留两批已脱离计算图的旧特征，就有 96 个值一起排，但只对本批 32 个值算损失、传梯度。编码器基本不变时，扩大样本池可减小排名波动；更新很快时，排名却在估计新旧分布的混合。作者表 4 中再多留一批，平均规划成功率反而从 83.50% 降到 81.75%，不能仅凭这组读数把下降都归给陈旧性。还要计队列存储、投影与排序；本批已足够大或漂移明显时可缩短、清空队列。即使各投影分布看似正常，也须另验动作后果，分布正则不保证表示保留杯速。

### 从单尺度预测到 Abstraction × Timescale Hierarchy

单一 latent、单一帧率的 predictor 在 horizon 短、场景变化均匀时最直接；所有状态在同一表示里更新，也减少跨层 drift。长时视频的约束不同：低频语义变化决定道路拓扑与主体意图，高频视觉变化承担纹理、局部运动和短时一致性。让一个 state 同时保存两种时间尺度，会把计算浪费在重复细节上，或为了压缩而丢失慢变量。

一种演进是让较慢的 abstract predictor 拥有长期语义 trajectory，再由较快的 detail predictor 在其条件下恢复 pixel-aligned dynamics。这里是两个正交轴：abstraction 决定保留什么，timescale 决定何时更新。representation-rich pretraining 可以先提高状态可辨识性，rollout-oriented fine-tuning 再减少自回归误差；二者不能用同一个 loss 结论替代。

以 [Orbis 2](https://arxiv.org/html/2607.15898v1) 的驾驶视频为例，高层按 2 Hz 读五个历史时刻、预测一个抽象后态；低层按 10 Hz 读五帧，以该后态为条件生成随后五帧。同样覆盖接下来的半秒，两层看的过去却不一样长。低层训练时给的是真实帧编码出的抽象目标，部署换成高层预测。固定低层、分别喂这两种目标，才能查出误差有多少是从高层传下来的。这里的 10 Hz 是画面时间轴，不是推理吞吐。

分层会引入 interface mismatch、两层 objective 冲突和错误下传：慢层一旦选错语义轨迹，快层只能生成更逼真的错误未来。单尺度 predictor 在短 horizon、数据少或跨层对齐成本高时仍成立。现有驾驶视频实验支持 hierarchy/forcing 的受限机制，却没有证明 action-conditioned control sufficiency、真实道路 causal accuracy 或规划收益。

分层还可以决定“哪个预测机制此刻适配”，而不只决定保留什么或隔多久生成一帧：在共享感知表示之外保存多群world-model头，让不同群分别预测显式state transition、下一位置或下一观察特征，再以冻结encoder中的novelty距离选择群与执行份额，按各头的真实预测误差更新群参数。[受限多尺度混合分支](https://arxiv.org/html/2607.00457v1#S3)把较快遗忘和较慢保留写进群的更新规则，并允许门控的邻群迁移；它因此不是把文字memory改名为动力学，也不能由Mahalanobis距离批准已校准的未知风险。协方差可逆/稳定、各头state/action与反馈时钟、novelty阈值、参数衰减及邻群权限必须共同绑定，早期奇异状态不宜照抄未闭的逆矩阵recipe；群高低语义仍是设计先验。去掉router同时改变更新分配、regularizer在不同环境有反退，有限仿真收益不隔离每项机制的独立因果或认证真机安全。多头存储、路由采样、选中前向与全部TTT/真实反馈均付费；漂移、反馈不可信或预算不足时，保留单尺度冻结predictor、较小适配和重新观察，不让快速更新后的低loss替代已验证的环境状态。<!-- source-family:SF-2026-ARXIV-2607-00457 -->

时间与尺度还可以分在两个消费者上，而不必让两层以不同帧率更新：先从历史帧的occupancy表示形成目标scene的guidance，再在同一个目标帧内由粗到细生成多尺度codes；pose可作为第0尺度条件或预测目标，却不直接成为执行命令。[受限occupancy预测分支](https://arxiv.org/html/2509.03887v1)改变的是跨帧读取与帧内生成的分工，不能由空间有双向相关就断言普通AR无法表达联合分布。训练/部署guidance可见性、原文same-scale与完整history集合、式中时间下标未闭，不照抄精确mask或无泄漏recipe；GT occupancy与预测感知输入也须分账。更多尺度同时增质量与延迟，六尺度未普遍快于已有predictor，短horizon亦有反退，联合模块对照不证明唯一消除collapse或真实规划安全。全部occupancy/pose监督、tokenizer、两阶段训练、历史与尺度前向、感知/decode和独立回归均计费；guidance、尺度/pose支持或预算失配时，保留单尺度predictor、较短history与真实重观测/专用dynamics，不从生成occupancy或开放环代理批准道路行动。
<!-- source-family:SF-2025-ARXIV-2509-03887 -->

长程压缩还可以不靠逐步展开或降低更新帧率，而是让两个预测器回答不同问题：单步 dynamics `D(z,a)` 保存当前动作的局部后果，successor 则保存给定后续策略下未来 latent 的折扣期望摘要；在线性 goal-similarity 目标下，后者可供远程价值读取，actor 经一跳 dynamics 再消费 continuation。[BeJEPA 的受限对照](https://arxiv.org/html/2610.23127v1)中，同容量合并预测器与仅单步模型的规划均较差，支持局部物理监督与长程摘要分责，不是 successor feature 或潜空间预测本身成为新原理。<!-- source-family:SF-2026-ARXIV-2610-23127 -->

期望摘要不保存完整未来分布，也不精确指定何时到达目标；把预测均值送进非线性 successor，不能一般地替代对真实后继求期望，原理论另需 Markov latent、确定性后继和精确预测等条件。该分支仍用额外短程 residual MPC 改善 motion 的时间对齐，并支付训练期特权运动监督、部署定位、梯度搜索与模型误差成本，未给完整部署 deadline。随机多模态、接触或时序要求超出支持时，应保留显式短 rollout、未来分布预测或原 dynamics 与真实反馈，不把长程摘要当成删除所有规划和状态估计的许可证。

未来预测也可以直接成为policy的条件，而不先把候选action逐一送进dynamics搜索。一个标量return-to-go能对应许多不同未来，另一条分支先从可见state/action history预测未来latent的分布，再把抽样结果转换成policy表示的逐维scale/shift；真实future经EMA encoder只提供训练target。[DT-JEPA的受限分支](https://arxiv.org/html/2610.32657v1#S3)因此把预测器与动作consumer联合学习，但预测latent不是真实未来、不是由环境承认的状态，也不自动成为可供任意action查询的transition model。逐target的可见history与mask仍要在实现中明确，不能只因有stop-gradient便签发整条训练无泄漏。

这里reward-free指预训练不消费reward，仍依赖离线轨迹和行为克隆；适应新的reward又需要实际交互、筛选高return样本和critic指导，不是无需反馈的任意目标控制。固定预测器下逼近population policy的有限样本界不等最优控制保证，预测NLL下降也不能忽略随encoder变化的目标熵而直接认证信息更多或不坍塌。有限模拟中分布预测与AdaLN消费有收益，仍须另验目标/动力学变化与真实controller；encoder/采样、全部critic交互与训练费都在。分布或动作质量失配时保留确定性预测、原BC/return条件或显式短rollout与重观测，不把一次未来表示的改善替代执行可行性和安全验收。
<!-- source-family:SF-2026-ARXIV-2610-32657 -->

预测目标还可以与 policy 当前读取的视觉空间共同构造，而不先固定某个预训 encoder 的末层为未来答案。[RepresentNav的受限分支](https://arxiv.org/html/2610.31762v1)保持多个视觉 prior 冻结，从它们跨层特征及当前 residual 学习按位置的混合读出；同一读出既供当前决策，又把真实未来观察压成训练 target，预测端和 target 端都接收梯度，用分布正则约束坍塌。没有 EMA/stop-gradient 不表示目标是物理真值，防坍塌也不证明信息充分。为避免 policy 绕过预测，早期让 action 只读指令与生成 latent，后期再开放当前视觉；换场景或清零 latent 会改变动作，说明这条通路被消费，却只是训练观察上的 open-loop 干预，不能替闭环安全和收益归因。未来图像只建训练 target，部署仍从已见历史预测；这份经验未来不等可供任意候选 action 查询的反事实 dynamics，事后解码出深度或 occupancy 也不使 latent 成为完整 world state。多 encoder/层特征、四步 latent、未来编码和联合训练均付费，部分碰撞与导航切片仍弱于替代模型。表示目标、相机历史或真实行动质量失配时，保留固定/单 encoder 目标、较简单视觉接口与显式短 rollout/新观测，不由更低预测误差或更强 probe 批准通用世界辨识和 controller 权限。
<!-- source-family:SF-2026-ARXIV-2610-31762 -->

### 视频监督应优先保存 control-relevant transition，而不是平均重建外观

把所有 pixel/patch 等权重重建，在被动视频生成中合理，却可能让交互诱发的细小运动被背景纹理淹没。World-action model 可以用 temporal difference、轨迹区域权重或 dynamic relevance 把容量集中到 state transition；这改变的是视觉分支的 supervision owner，而不是宣称 appearance 不重要。

动态中心目标会增加 motion/trajectory 估计误差，也可能漏掉后来影响控制的静态线索。有限仿真和机器人任务只支持所测场景；需要高保真 observation、未知 affordance 或安全复核时，仍应保留外观分支与真实传感器回退。

<!-- source-family:SF-2026-ARXIV-2607-25918 -->

在保留像素重建时，还可以把“哪里值得分配动态状态”与“该处应重建什么”交给不同梯度。用动作条件下的逆动力学与时间对比监督训练空间 cross-attention；RSSM 与前景／残余重建两路读取同一 mask 的 stop-gradient 副本，重建仍可塑造内容，不再反向选择区域。[StarWM 的受限对照](https://arxiv.org/html/2609.30667v1#S3.SS2)中，NoisyShape 上容易重建的对象恰好也是受控对象，去隔离仍可保形状；DMC 随机视频背景下，去梯度隔离和去自监督而只保留 RSSM 信号这两种变体都退化。连续背景可以抢走时间对比信号，被动或静态关键目标也不一定被逆动力学选中；可用任务 reward 可另监督路由，但不是通用去噪证书。双解码分支、训练与重新核验闭环都增加成本；信号或空间分辨率不足时，保留全重建、无重建基线或真实观测，不把六个控制任务、三 seed 与局部属性探针的结果扩大为真实部署安全。<!-- source-family:SF-2026-ARXIV-2609-30667 -->

### Latent Action 可以压缩想象，但不能替代物理细节

完整生成未来 observation 能保留环境细节，却使 imagined rollout 的延迟和状态体积快速增长。以 latent action 表示未来控制意图，可以先搜索可行动作分支，再对少量候选恢复高维结果；代价是 latent interface 可能丢掉接触、几何和安全相关细节。因此它适合作为有界 planning state，而非真实环境状态的替代物，关键分支仍需回到可验证 observation 或 simulator。
<!-- source-family: arxiv:2608.24882v1; semantic-body-binding: latent-action-bounded-imagination -->

### Anti-collapse 约束还要保留可规划的几何

表示学习本身还有另一条压力：只要求预测目标容易找到低信息量的坍塌解。把整个高维表示强行拉向各向同性先验可以抑制坍塌，却可能同时抹平有用的低维结构。一个实验性分支是在多个随机低维子空间中约束分布，让 anti-collapse regularization 覆盖多种投影，而不要求 full ambient representation 完全各向同性。它以更多投影、超参数和训练计算换更柔性的几何约束；子空间覆盖不足仍会漏掉坍塌方向，普通 variance/covariance regularization 在规模较小、目标稳定时继续成立。[受限证据：arXiv:2605.09241v1]

<!-- source-family:SF-2026-ARXIV-2605-09241 -->

防坍塌只说明表示没有退化，还没有回答它需要多复杂的转移预测器。稠密表示可以连续编码运动；改用非负稀疏编码，可能让活跃维度的集合区分运动模式，再用幅值描述模式内的变化，把一部分动力学复杂度从预测器转给表示。[LpWM 的受限证据](https://arxiv.org/html/2608.22764v1#S3)先在紧状态、紧动作域上构造一热网格：确定性离散动力学对状态一致 Lipschitz 时，固定本步动作后，矩阵只在线性地推进量化格点；固定预测期的误差随覆盖半径收紧，但高维网格代价迅速增长。这不是学习后的编码器已获得一热网格或真实系统全局线性的证明。实际分布式稀疏编码在 PushT 相对稠密 LeWM 的优势出现在中等预测器容量；最低容量两路都失败，最高容量两路接近，简单 Wall 则已饱和。VICReg 是另一稠密训练目标，对照不与 LeWM 合并。应同时扫表示容量、预测器容量和真实闭环结果，计入编码、训练与状态成本；运动模式难稳定分辨或稠密预测已足够时，保留稠密表示或较简单的原预测器。<!-- source-family:SF-2026-ARXIV-2608-22764 -->

防坍塌尚未指定控制进展的方向。对窄目标控制，预测下一状态还可以被要求保存动作后相对目标的误差方向，而不只复现一个相似latent。一条受限分支从可靠对应关系构造signed位移、尺度和转角坐标，让当前与预测next latent都能读出这些任务误差；再冻结world model，用示范动作约束policy，并让短期imagined policy rollout减少所预测的误差。表示仍可保留丰富观察与历史，任务坐标只是组织progress的接口，不是全部控制状态。

这里的收缩发生在learned model中，不是物理闭环稳定性证明；policy提出的动作不同于日志动作时，日志next-error只能在BC邻域内提供局部对齐，不能冒充其真实on-policy结果。受限实机结果也区分曾到达goal region与最后仍保持，额外error监督、rollout训练、特征对应及外部验收都有成本。目标对称或对应失准、模型误差累积、执行频率变化时，保留普通next-state/BC分支，缩短horizon并用真实反馈验收，而不是由低latent loss或预测收缩授予执行权。 [必要机制与反证](https://arxiv.org/html/2609.20892v1)。<!-- source-family:SF-2026-ARXIV-2609-20892 -->

### World Model 应选择对控制充分的 Modality，而不是默认重建最完整画面

RGB 重建提供人类可审阅性，却不总是最短的 action path。World-Action Model 可以按控制因果顺序选择 point tracks、feature、depth 或 RGB 等状态，再条件化 action；评价必须分开 modality prediction 与 closed-loop action，不能用 image fidelity 代理 control sufficiency。<!-- source-family:SF-2026-ARXIV-2609-17524 -->

减少 RGB 可能节省计算，却会丢失未建模视觉线索和人工取证能力。selector 失配、任务需要视觉证据或安全边界不清时，应保留 RGB/显式 observation；当前证据只覆盖作者三项双臂真实任务。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06247:start -->
### 异构 World Action Model 之间需要显式 Transfer Interface

同构 teacher/student 可以直接蒸馏 output 或 dense hidden state；架构、参数规模或表示空间不同后，这种对齐会把 student 锁进 teacher 内部几何。一个更松的接口将 teacher hidden state 压缩为 compact textual conditioning，再由 router 选择 sparse adapter 注入 student，使 transfer state、routing 与 base dynamics 分别可版本化。Teacher 只提供 context proposal，student world model 仍拥有 transition，adapter 不能绕过环境验证或 physical safety gate。

紧凑接口减少 dense matching 与全量更新，却可能压掉 control-relevant state、学到错误 routing 或制造表面语义对齐。现有证据只覆盖作者 WAM、LIBERO-Plus 与四个真实任务，不证明开放环境、latent alignment 或物理安全。压缩、routing 或迁移失稳时，应回退 output distillation、full tuning 或独立模型；LoRA/adapter 章节只承接参数高效实现，不接管 world-state 语义。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06247:end -->

## Planning：怎样消费 imagined rollout

模型会推进状态以后，planner 才有可比较的分支。下文先算一次在线选择，再区分哪些工作可以前移到训练，再讨论搜索、cost 与形态设计；每条路径都要保持候选身份、模型版本和真实反馈边界，不能用更强搜索掩盖错误 dynamics。

先把前文的“比较轻推与重推”写成一个最小在线消费接口。令 `x_t` 为真实观测校正后的规划表示，可以包含 recurrent state 或 belief，而非假定单帧 latent 已经充分；`A=(a_0,…,a_{H-1})` 是一条长度为 `H` 的候选动作序列，`𝒜_t` 是本轮按动作 schema 提出的有限候选集合。每条候选从同一份 `x_t` 的私有副本开始：

$$
\hat x_0=x_t,\qquad
\hat x_{k+1}\sim F_\theta(\cdot\mid\hat x_k,a_k),
\qquad
\hat J(A)=\mathbb E_{F_\theta}\!\left[
\sum_{k=0}^{H-1}\gamma^k\hat c(\hat x_k,a_k)
+\gamma^H\hat\phi(\hat x_H)\right],\qquad
\tilde A=\arg\min_{A\in\mathcal A_t}\hat J(A).
$$

这里 `ĉ` 是任务的逐步预测代价，`φ̂` 是可选的末端剩余代价，`γ∈(0,1]` 控制折扣；没有可信末端估计时可以置零，但不能因此假定 horizon 外没有代价。随机模型需对预测分布取期望，实际通常以有限样本近似，确定性模型则退为单条预测。这个式子只选本轮候选中模型评分较低者，不证明全局最优、真实可达或风险已校准。推杯子时，末端更接近目标却可能在中途撞到桌边，因此终点距离与过程约束不能混作同一证据。

沿用红杯，设只看两步，`γ=1`。轻推的两步代价是 1、1，末端还差一点，剩余代价为 1；重推的两步代价是 1、4，末端恰好到位，剩余代价为 0。若第二步的 4 来自擦碰风险，纯终点排序会选重推，加入过程代价后则是轻推 3 对重推 5。若在另一张宽桌上重推第二步的代价降到 1，选择又会翻转。这里比较的是可权衡的软代价；若碰撞是硬禁令，违反约束的候选必须先排除，不能让它靠接近目标抵分。

Model Predictive Control（MPC）在这里指：所选序列只提交首个获准动作，执行后以真实新观测校正 `x`，再重做有限 horizon 的选择；它不是一种特定搜索器。最简单的 random shooting 独立抽样整段序列再排序；CEM（Cross-Entropy Method）则反复“从提案分布抽样 → 按 rollout 代价选 elite → 重拟合提案分布”，以额外迭代集中候选，仍不能保证避开模型漏洞。[PETS §5 与 Appendix A.8](https://arxiv.org/pdf/1805.12114v2)给出这种 MPC/CEM 组合的具体例子；通用规划算法由[第79章](../part-07-agent/79-planning.md)展开，本章只拥有其 world-model 输入与反馈边界。

每步都重新搜索，是否也要忘掉先前看见的东西？[PlaNet（算法 1 与第 3 页的规划过程）](https://proceedings.mlr.press/v97/hafner19a/hafner19a.pdf#page=2)把两种分布分开：用观测与动作历史估计当前隐状态的分布，再从这份估计出发，在隐空间展开多条候选，按预测的累计奖励调整动作序列的提案分布。规划器返回拟合分布中当前动作的均值；下一次观测到来时，重新初始化的是搜索用的提案分布，状态估计仍要接着历史更新。

回到被夹爪挡住一半的红杯。假设模型预计轻推后杯子正好到达夹取位置，停住则仍偏左。执行轻推后，侧面相机却拍到杯子偏到了右边。下一轮要按实际执行的动作和这张新图修正起点，不能沿着“已经到位”的分支继续闭合夹爪。若侧面也被挡住，位置仍可能不确定。[第24章](24-multimodal-generative-paradigms.md)的生成器即便能补出一段流畅的画面，也不能据此测出这一推的实际落点，更不能验证改成停住会怎样。

当同类起点和目标会反复出现，也可以把候选提案的一部分费用移到训练，而不去掉线上比较。一个[受限 latent 路径分支](https://arxiv.org/html/2608.24855v1#S3)用条件 flow 补齐当前与目标 latent 之间的路点，逆动力学解码器再把路点译为动作段；随后以这些动作在冻结动力学中重新 rollout，再按预测终点排序。把目标固定为生成路径的末端，只说明提案看起来通向目标，不证明解码动作能到达它；模型重排也不是环境验证。固定 backbone 的短 horizon 仿真里，直接生成动作或拿掉重排都会在部分任务退步，时间优势不含离线训练，horizon 拉长后表现下降。目标或动作支持变化、先验失配或需要更多探索时，按当前观测重新做 CEM 仍合理；无论哪种提案，真实观测与 controller 仍负责校正和提交。<!-- source-family:SF-2026-ARXIV-2608-24855 -->

规划表示即使能被线性探针读出任务状态，也不保证 planner 实际使用的 latent 距离会把动作候选排对。对同一起点、同一目标和同一组候选，分别按模型预测代价与环境执行所得的真实代价排序；将模型代价用同一正尺度对齐后，若一对候选的真实代价差大于两者各自的代价误差界之和，便能保证这一对的排序不变。条件未满足不等于已经反序，训练平均误差也不能替代逐候选误差界。CEM 会把提案压到相近的候选，原本够小的编码失真与末端预测误差也可能淹没这一差距，因此应分别检查随机、中期与 elite 候选上的排序一致性。[有限仿真对照](https://arxiv.org/html/2608.18746v1#S5)中，加入逆动力学与目标动作监督的模型，在部分受测对照中改善了全局排序和控制表现；但 PushT 的 elite 排序仍接近零相关，局部充分条件大多未满足。这不证明局部几何改进、真机安全或端到端加速。缺乏可靠的候选区分时，保留已验代价、缩短想象范围并用真实反馈核验，不以探针分数替代提交判断。<!-- source-family:SF-2026-ARXIV-2608-18746 -->

规划候选也可以为了执行复用而共同采样，而不只让硬件事后寻找相似性。先选少数root，再让children与root共享部分Gaussian噪声，保持每个候选的边缘提案分布却改变联合相关性；按已知parent顺序预测，便可复用参考线性结果、只计算差分。边缘相同不代表elite多样性或搜索轨迹不变，早期强耦合会削弱探索，因此耦合时点、group大小与任务质量须共同选择。

[Candelta的有限world-model规划](https://arxiv.org/html/2611.22483v1#S4)支持后期适应性耦合，但精确差分只相对共享静态scale的整数linear，非原BF16动力学无损；nonlinear之后仍需重建并重新差分。Parent/reference存储、排序、调参和预测全费不消失，等area周期模拟与Jetson实测不同证据，DINO-WM上GPU仍更快。探索、量化或净决策费用不合时，保独立CEM/mean anchor、原predictor和短horizon真实反馈，不由更多零bit或保持单候选分布批准规划无损与控制安全。<!-- source-family:SF-2026-ARXIV-2611-22483 -->

另一条消费路径把 imagined transition、reward 与末端 value 用来更新 actor/critic（策略与价值估计），部署时直接读 actor，而不每次搜索。这把费用从在线候选比较部分前移到训练，却仍依赖模型与价值偏差；下文各分支要先辨明是在改训练人口、候选提案、预测器、代价还是重观测频率，才能比较收益与成本。

例如，若沿用[前述隐状态](#latent-dynamics)作为策略输入，与在线 CEM 相比，省下的是每个决策时刻的多分支展开、打分和重拟合。侧面相机拍到红杯偏右时，仍须用这条观测校正状态，策略才能据此调整下一步动作。

如果 actor 是扩散策略，还需分开动作内的去噪步和环境步。在 [DiWA 的 Dream Diffusion MDP](https://arxiv.org/html/2508.03645v1#S4.SS4)中，去噪的中间步骤在同一个世界 latent 上细化动作；只有最终动作交给世界模型，才推进一个想象的环境转移并产生该步奖励。内部可以对各次去噪分配训练信用，但这不增加环境交互次数。计费时应分别记录去噪、模型预测和真实回归；想象回报上升不证明真实控制进步。资料只支持作者所测环境、技能和配置，普通非扩散策略与已验示教仍是有用对照。<!-- source-family:SF-2025-ARXIV-2508-03645 -->

想象还可以用于改变policy训练时读到的数据人口，而不只在线挑选下一步动作：在真实transition附近扰动动作，用world model预测后态并给reward标签，写入独立合成buffer，再异步与真实交互循环共同供actor更新。[受限real/synthetic分支](https://arxiv.org/html/2607.02431v1#S3)另外用正负样本选择和actor entropy提出混合比例；前者决定合成支持，后者只是探索状态的proxy，不证明这些transition已真实发生或entropy低就应信任模型。应分开保存真实/合成来源、WM/reward/policy版本、扰动范围、筛选和实际mix schedule，不能由理想schedule分析替具体linear/cap实现作无偏保证。真实机器人steps减少与walltime下降是不同收益，全部WM适配/预测、reward计算、真实失败/人工介入、双buffer和并行GPU训练均计费；五固定场景的结果不授跨任务或安全。模型误差、合成覆盖或真实任务质量不合时，降低/关闭合成比例，回真实数据与原短horizon闭环，不由更多便宜样本或较低entropy批准真实动力学与净降本。
<!-- source-family:SF-2026-ARXIV-2607-02431 -->

缩短想象的 attention 序列，还要区分一个时间 position 与它承载的状态维数。[DreamFormer 的受限分支](https://arxiv.org/html/2610.04540v1)将每时刻 64×32 的 categorical latent 展平成 2048 维，配合 action MLP 作为一个序列位置，不是一个整数或无损状态；训练期以 horizon32 的 growing KV 推进想象，部署却只消费 context16 的真实历史而不作 imagination。减少 query-key 对数不等减少全部 encoder、latent、reward／policy 与训练费用，也不等实测 wall-clock；扩大 latent 同时改变 entropy／KL schedule，消融不能独占归因容量。Posterior 的夹爪已可能模糊，预测小物体继续漂移，仿真任务也不认证真机控制。状态足够性、历史长度或净质量—成本未过时，保留多位置 latent、更丰富观察与短 horizon 真实反馈，不由一个 position 的紧凑接口批准动态充分性。<!-- source-family:SF-2026-ARXIV-2610-04540 -->

不缩减每次观察的 token 数，也可以减少该观察内的串行调用。[POP 的受限分支](https://arxiv.org/html/2402.05643v1#S2.SS3)从已有递推状态让一组临时预测槽并行产生同一观察的多个 token，再把选定的观察 token 与对应动作交给独立的状态更新；预测槽本身不写入历史。并行发生在同一观察内，环境步仍依赖前一步，输出也不保证与逐 token 自回归有相同联合分布。普通模拟的分项对照中，想象阶段可以变快，世界模型训练却可能因额外预测槽变慢；要分别验预测质量、训练与想象耗时及全部费用，不把调用次数或局部速度当作端到端或真实控制保证。若观察内依赖或质量不合格，保留顺序解码或缩短可信展开。<!-- source-family:SF-2024-ARXIV-2402-05643 -->

保留多个状态位置时，预测器和决策器还可以共享对象化接口，而不把整帧latent一视同仁地交给policy：从图像提出固定数量slots，各自编码成多组categorical变量，另保一份不随时间变化的背景，以空间broadcast的RGB/mask重构；按预测与观察slot的logits距离作最小匹配，再让读取历史slots、actions和reward的时序模型预测后态/reward/discount。[一条受限对象world-model分支](https://arxiv.org/html/2511.14262v1#S3)把这些slots交给独立policy/value Transformer：为每slot学p，将target与slot的type权重W和固定关系G组合，逐项缩放普通softmax attention后再按行归一。其target→slot权为p_j、object间为p_i p_j+(1−p_i)(1−p_j)，soft p仍允许混合读取，不是识别真实因果图或把所有无关对象完全屏蔽。

这个选择用slot抽取/索引匹配与结构读口换决策归纳偏置，不让重构、预测或task训练的p认证物体永久身份、干预因果和真实transition；静背景也不适合任意移动相机，未来预测状态须与真实新观察分开。Slots/背景、categorical编码、matching、action时钟、模型历史和policy/value版本应共同验收；少量模拟任务的有限消融不隔离全部容量/训练费，部分return弱于Dreamer，名为SafetyGym的评价却明确未测cost/failures，不能由名称或attention图授安全。全部图像/slot/decoder、匹配/历史驻留、动力学和imagined rollout、actor/value训练、真实采集/reset及独立任务回归都付费；单A100约五天与对象tokens不证整链加速，precision/完整update ratio/全memory与时限未披保未核。分解、匹配或净return不合时，保整体latent world model、普通attention/原policy、短horizon真实反馈与独立controller，不让imagined reward或结构矩阵批准物理提交。<!-- source-family:SF-2025-ARXIV-2511-14262 -->

记忆进入policy/value，还不保证想象的reward会使用同一份历史事实。可在真实replay中先用该action的测得运动推进前一份memory，再将这个transition的read-out交给rewardhead，避免下一观察写入或目标切换倒灌到这份显式memory读出；这不排除neural posterior读取新观察。想象时则用预测motion沿candidateactions推进同份localrelation，让reward与行为学习都读其变化。[EPM的受限同信息对照](https://arxiv.org/html/2611.22294v1#S3)中，所有arm已编码同memory，在共同open-loop监督下把冻结不动的read-out直接送reward反而伤return；动作依赖演进与给reward的读口不是可互换的开关。额外open-loop真实future reward监督只训练rewardhead，不能说因此校准了全部dynamics；MiniWorld的独立rewardaccess增量仍未解，localstate也不模拟新观察/targetswitch。校准感知的simulatorlabels、全部想象/奖励head更新和真实回归均付费，read-out时钟、运动或净return不合时，保policy/value-only、原reward与短horizon真实反馈，不让历史可读本身批准可靠想象或物理提交。

<!-- source-family:SF-2026-ARXIV-2611-22294 -->

有限离线数据下，规划器如何查询模型也会改变失败路径：可先用示教policy初始化动作序列，在预测终点与目标的配对object slots上定义距离，再沿同一候选轨迹反传，而不只扩大采样。[受限离线对照](https://arxiv.org/html/2605.14937v1)中，这条分支优于所测MPPI配置，但horizon、候选数与迭代预算并未配平；“采样更易越出支持域”仍是假说，梯度也没有支持域保证。移除MPC在部分任务毫无退步，说明可用policy不必总加搜索。Slot分解、示教、预测器、匹配和反传均付费，单次planning耗时不是控制deadline；goal距离失真、覆盖不足或闭环质量不通过时，保留原policy、已校准采样/显式simulator和短horizon真实反馈，不由较低维latent或局部梯度签发物理安全。<!-- source-family:SF-2026-ARXIV-2605-14937 -->

搜索也可以从与动力学共享采集分布的动作proposal开始：用非goal play分别学习视觉转移与随机动作生成器，让MCTS以生成的短动作片段扩展，再按goal代价选择长计划。[受限play-model分支](https://arxiv.org/html/2511.03077v1#S3)改变了模型被查询的动作人口，却不能保证采样尾部、自产state或组合轨迹都留在训练支持内，减少幻觉仍须同预算对照。尤其global候选来自playprior，不意味着局部MPC在计划附近及零均值Gaussian另采的动作继承同一支持；diagcov、最小方差和样条平滑都非可达或安全证书。局部执行短chunk后回灌真实camera，偏离计划时重规划，是纠偏路径而非模型正确证明；原signed-reward加权与阈值未闭也不补成完整控制recipe。有限WM内比较、额外任务video与少数真机展示须分账，平均数分钟规划和数秒MPC不授亚秒控制deadline。play采集、模型/prior/reward与标签训练、全部树分支/去噪/局部候选及真实回归均计费；支持、reward或总时限失配时，保原示教policy、可靠simulator、较短搜索与独立controller/真实反馈，不由共享数据、想象成功或更好图像匹配批准物理执行安全。

<!-- source-family:SF-2025-ARXIV-2511-03077 -->

短规划的费用还取决于下一次从哪里开始搜索。可以让同一 dynamics ensemble 与 terminal value 同时服务在线动作选择和训练目标：在线 MPPI 得到的有限动作序列执行首项后移位，把剩余计划作为 replay 的附加 proposal；在后继状态计算 value target 时，以它 warm-start 批量规划并回写更新计划。被保存的是可失效的 open-loop 搜索起点，不是已经执行的历史、真实最优动作或稳定性证书；model/value revision 与起始状态改变都可能使它过期。<!-- source-family:SF-2026-ARXIV-2604-01477 -->

[Soft MPCritic 的有限仿真对照](https://arxiv.org/html/2604.01477v1)中，较少 warm-start iterations 可达到较多 cold-start iterations 的相近质量，同迭代吞吐却近乎相同，说明应比较达到目标质量的完整预算，而非只给复用标签记加速。terminal value 可缩短 horizon，也继承模型与价值偏差；训练 ensemble/value、replay 附加序列、在线与target规划都计费。原采样公式口径未统一，不作可执行完整recipe或物理安全证明；计划失配、分布漂移或质量回退时，cold restart、较保守短规划、可靠simulator与真实反馈仍合理。

价值头缩短规划后，还须固定它怎样跨想象步骤聚合：以候选序列上predicted Q的平均值作CEM排序，与累计reward加terminal value不是同一个优化目标。一个[受限接触规划分支](https://arxiv.org/html/2510.11682v1#S3)先训练低层本体控制，再由离线depth/proprioception latent模型提出高层增量动作，比较有限序列后仅执行首项、取得真实新观察再重规划。平均预测值可能平滑局部噪声，却不使learned Q无偏，相关时间误差也不能按独立方差相消；更长horizon已有反退，不能修成通用降方差保证。低层/数据/latent与价值训练、全部候选、执行与真实回归都计费；有限仿真和人工控制basevelocity的真机展示不认证完整自治或控制deadline。价值校准、动作支持或净质量失配时，保留较短搜索、原controller、显式代价/可信simulator与实测反馈，不让平均Q最好直接取得物理提交权。

<!-- source-family:SF-2025-ARXIV-2510-11682 -->

刷新观测也不能只看模型报告的 uncertainty。若真实 dynamics 随 episode 漂移，用全部历史转移拟合的 GP 后验方差仍按“同一固定函数”计统计不确定性，可能越来越小，而旧 dynamics 导致的预测偏差仍很大。在共同 kernel／有界 RKHS 变化等条件下，误差界要另计保留数据区间内的时间漂移；周期清空或滑动窗口是缩短这段旧偏差的分支，不是让全部 uncertainty 都归零。它丢弃可复用样本、增加重学与统计方差，因此窗口过短、动态实际稳定或漂移尺度未知时，完整历史或保守混合仍合理。<!-- source-family:SF-2026-ARXIV-2604-02260 -->

[Time-Varying Dynamics v1 §III–VIII](https://arxiv.org/html/2604.02260v1)只在有限 episodic、过程噪声及变化预算假设下支撑上述 GP 分解；其 NN 实验另用调参探索权重和 model／policy soft resets，不能直接继承 GP 校准或最优 horizon 保证。连续控制的渐降 actuator 与 RC-car throttle 实验提供受限适应证据，regret 对照仍是 estimated optimum；真实换域、突变、周期变化或视觉模型必须重新验收，不能把有限 uncertainty 或短窗口签发成物理安全。预测支持不足时，继续短 horizon、保守探索与真实反馈。

即使环境不漂移，低不确定性也可能是预测器的输入已经丢失变化。可固定真实状态的干预，把瞬时与持续、主体与小物体分别配对，沿观测编码、隐状态更新、预测特征到置信读出检查信号在哪级减弱。[LeWM 与 DreamerV3 的受限对照](https://arxiv.org/html/2611.34830v1#S4)中，一个短时扰动经过受测循环更新后大幅衰减，受测末层 Laplace/ensemble 读出未能恢复这份输入；持续扰动部分恢复了敏感性。这个结果不证明任意 RSSM 或 JEPA 的优劣，也未以因果消融拆清训练目标和架构各自的贡献。只有在特征确能观察到所关心的变化时，改进末层估计器才是有意义的下一步；否则保留更直接的感测、短程反馈或显式 Unknown，不用低分歧批准动作。<!-- source-family:SF-2026-ARXIV-2611-34830 -->

动力学暂按固定未知ODE建模时，探索也可以只改变策略的目标，而不同时搜索一份最乐观的动力学：先以真实转移拟合能给出均值和epistemic分数的模型，选定一份满足声明条件的预测函数，再在它上面最大化任务reward与不确定性bonus的积分。[受限连续时间分支](https://arxiv.org/html/2510.24482v1#S3)以一个权重区分任务优先与可达轨迹探索；无外部reward时仍需策略实际到达才能取得新测量，不是对任意state-action免费查询。策略选择、导数测量时点和模型更新应分开保存，有限差分/滤波取得的导数也有偏差与相关噪声，不能由连续时间名称跳过采集合同。

理论需要全时、全域校准的confidence band、Lipschitz动力学/reward/policy及噪声和RKHS等条件；神经ensemble分歧、实用均值模型、近似SAC/iCEM和自调bonus不自动满足。其regret界为O(sqrt(I_N^3*N))一类，须另控复杂度I_N的增长，平均regret趋零不认证最后一次policy参数收敛；无reward界另依赖variance单调与测量选择，episode减少不能抹掉每轮更多measurement。权重大会损伤当前任务，同动力学换reward后重新规划不等任意新环境零样本迁移。全部真实/模拟转移、滤波、GP或ensemble训练、想象/策略优化、权重选择及独立任务回归都计费；校准、可达性或净收益不合时，保原reward策略、固定步长/短horizon、可信模型和保守探索，由真实结果与独立安全controller验收，不由更高分歧或有限仿真均值批准物理安全与通用收敛。

<!-- source-family:SF-2025-ARXIV-2510-24482 -->

探索奖励若直接使用总预测熵，可能持续追逐本来就随机的区域。可改问下一次真实观察预计会怎样改变模型belief：以预测熵减去各模型条件熵的期望，隔离预期信息增益；ensemble实现只能近似这个分解。[受限Bayesian探索分支](https://arxiv.org/html/2507.02639v1#S4)可先在模型中展开多份未来、据此训练policy，但想象的K×J轨迹不是已经取得的真实信息，必须再由真实交互更新belief。GP prior/KL、testability与平滑等条件下的结论不自动传给神经ensemble；有限异方差MountainCar结果亦不授任意视觉或稀疏任务保证。应保存belief/噪声模型、熵估计与想象预算、真实更新时钟及reward，计全部模型拟合、想象、policy更新和真实采样；分解或真实效用不可信时，保原任务reward、短horizon保守探索与真实反馈，不把更高bonus认证可达性或控制安全。

<!-- source-family:SF-2025-ARXIV-2507-02639 -->

缩短想象还可以同时改变模型的时间单位与训练起点。对读取多相机图像的 chunk policy，可让 world model 直接从当前观测与整段动作预测 chunk 末观测，再从真实 replay 的中间观测发起有限个 chunk 的分支，用 synthetic reward 与末端 value bootstrap 更新 policy，而不是每次从任务初态生成完整视频。一条受限实现先生成 head view，再让 wrist view 消费这个生成结果，减少两个未来视角独立作答；它建立预测间的条件依赖，不是硬几何约束，也不使生成的 head view 变成真实观测。跳过中间帧与从真实起点短展开减少生成步骤，却可能漏掉 chunk 内短暂接触、失败和不可见状态；跨 chunk 的价值估计仍须另行校准。<!-- source-family:SF-2026-ARXIV-2603-20607 -->

这个分支的 horizon 以 model chunks 而非低层控制步计量，不能由步数减少推断真实 dynamics error 同比例下降。rollout 更短会限制探索与价值拼接，更长又会积累 model/reward bias；VLA-MBPO 的 LIBERO-Long 局部对照中，一、二、四个 chunk 和 full horizon 并非越短或越长越好，多视角条件也增加生成时间。其四套仿真与两机器人五任务只支持受限后训练选择，partial observation、未见几何和大幅运动仍会预测失真；same real-interaction budget 不等于相同总训练成本，真实采集、UMM 微调、所有 synthetic generation 与 policy/value 更新都付费。真实支持不足、chunk 内风险不可忽略或预测失准时，保留更密的观测/可靠 simulator、保守短展开与真实反馈验收；学到的 reward 和想象成功不拥有动作提交或安全豁免。[必要机制与反侧](https://arxiv.org/html/2603.20607v1)见 §3、§5.4、D/E/F。

另一种减少 planning horizon 的分支把一段可执行 skill 而非每个控制周期作为 transition：flow policy 的 seed、object code 或带 preconditions／effects 的 label 指定动作程序，world model 预测其 settled endpoint，再由同一 planner 比较可行性与目标代价。[受限 flow-skill 实验](https://arxiv.org/html/2610.04767v1)仍依赖示教与 skill segmentation；object code 需要稳定对象身份，从 proposal 移除 preconditions／effects bundle、而 action label 保持的对照不识别单独 precondition 因果。Seed 压缩的 validity 从57%降至30%，oracle 最优计划获低预测 cost 而 beam 会剪掉必要中间移位，这提示 ranking／search 瓶颈，却不证明 world model 全部正确；主要结果用 GT pose，感知三视角避免完全遮挡，physical-time 对齐不是 wall-clock 成本。各模型数据量和 CEM 预算也不同，全部 skill 训练、候选解码、validity、预测与搜索均计费。技能不适用、对象身份或排序失配时，保留更细动作模型、可靠技能与短horizon真实反馈，不由 settled endpoint 代理或少transition批准完整过程安全。<!-- source-family:SF-2026-ARXIV-2610-04767 -->


搜索变量也可以先决定一个子目标，而不直接指定低层 skill：高层将当前 state 与时间跨度 Δ 作为条件，用 DDIM 初始 noise 生成 subgoal，并在这份 noise 空间做 CEM；低层则用独立 forward world model，通过 action-sequence CEM 反求到达这份目标的动作。[ID-WM 的受限分支](https://arxiv.org/html/2610.42146v1)中，生成 subgoal、预测动作后果与逆向搜索是三份消费者，不应把低层称成直接 inverse network。执行一段后仍回灌真实 state，再重新规划。<!-- source-family:SF-2026-ARXIV-2610-42146 -->

Gaussian 全支持与 soft noise 惩罚都不证明任意 latent subgoal 物理可达；邻域平滑示例也不是有效性证书。较长 horizon 的局部收益仍伴短窗退步与更高搜索墙时，time-matched flat 对照只排除了所测预算替代，不能授普遍最优。两层模型/数据、所有候选/迭代、真实执行与任务回归均计费；覆盖、低层可达或总预算不合时，保可靠 skill、flat/短 horizon 搜索与显式真实反馈，不让生成先验自行签发动作和安全。

风险还可能因为训练数据只覆盖正常轨迹而被低估。可先以日志 warm-up，再在 simulator 中同时采集低预测 cost 与高预测 cost 的 action outcomes，让 transition、segmentation/event 和 ego-state 预测学到失败人口；用模型 cost 生成正负伪标签训练 proposal 后，运行时仍需对有限候选展开 MPC 再选择，而不是直接执行 proposal。[RaWMPC 的必要分路对照](https://arxiv.org/html/2602.23259v1)分别移除高风险覆盖、负候选训练与 cost selection，支持这种分工；更长 horizon、更多 safe warm-up 都有退步，offline/online exposure 的共同变化也不唯一识别某个配比。预测 cost 的正负标签不是真实安全判定，simulator 的碰撞/越界 oracle 不能冒充线上可得监督。采集、搜索、world model 与 proposal 训练共同付费，CARLA 闭环与 NAVSIM 非反应式 replay 不是真实自动驾驶安全实验；hazard 覆盖不足、预测漂移或预算不可验时，保留短 horizon、保守候选和真实反馈/独立安全 controller，不因模型挑出最低 cost 就签发零风险。<!-- source-family:SF-2026-ARXIV-2602-23259 -->

失败人口还可以帮助训练模型，却不必成为策略的模仿目标。在一个迭代分支中，当前 policy 的真实成功与失败共同更新 dynamics，并混合原 DROID 数据以约束漂移；行为克隆则只消费真实成功和 reward model 筛过的 imagined success。两种目标需要不同样本：失败 transition 能教会预测器“这样行动会失败”，把同一失败动作当成要复现的答案却可能损伤 policy。reward model 的真实成功标签与阈值必须另行校准，不能由生成模型与判分器相互同意认证成功。[受限实机对照](https://arxiv.org/html/2602.12063v1)在五类任务、两轮训练中支持这条分工，但世界模型的交互结果预测减少误报同时增加漏报，部分消融只覆盖单一任务；它不是无限迭代单调改进或物理安全保证。真实采集与重置、dynamics 更新、合成生成、筛选和 policy 训练均付费，相同真实 rollout 数不等相同总预算。模型与 judge 共同失配、真实支持不足或费用不合算时，保留真实成功 BC、较短想象与真实结果验收，不继续用想象标签放大自证循环。<!-- source-family:SF-2026-ARXIV-2602-12063 -->

世界模型也可以消费一段已有候选视频来评价它，而不从初帧独立rollout再比两条想象：冻结encoder提取candidate各帧，让动作条件predictor从候选自己的历史预测下一latent，把预测与下一已编码帧的差异及关系交给score和空间权重head。一个[受限动作视频reward分支](https://arxiv.org/html/2610.32222v1)用偏好训练这个consumer，评分时不需GT未来视频；reference-free不等训练无标签，也不保证candidate自洽就真实可执行。真实视频的动作扰动pair测动作遵循，生成视频同action下经多项质量严格同向筛出的pair测视觉质量，两种标签不能互换；flow并集局部区域、二维轨迹距离和无界score都不是接触真值或概率。相同clip draws不匹配全部预训/算力，组件累计替换非全factorial，物理一致性分项仍低于Origin，部分域的偏好判别也弱于冻结predictor；局部FlowGRPO只有有限模型/数据和单policyseed，五次生成seed不是五次训练。全部真实/生成资产、flow与metric筛选、encoder/predictor、偏好和RL及独立真实验证均付费。动作身份、标签权限或真实质量失配时，保留原生成器、可靠动作监督与真实反馈，不由forward mismatch、reference-free或高judge分批准物理正确和闭环安全。
<!-- source-family:SF-2026-ARXIV-2610-32222 -->

离线目标覆盖还可以通过编辑生成请求来扩展，而不只从当前 policy 的真实失败中继续采集。一个受限分支固定初始视觉和背景模板，改变目标对象或行为条件，再由适配的视觉语言生成器联合提出未来观察与动作，把这些 imagined rollouts 与真实轨迹分账交给离线 policy。某些单对象任务的“改目标”实际改变的是终点区域，不是换对象；生成器同时学习状态变化与行为模仿，也不因此成为可独立响应任意动作的环境模型。<!-- source-family:SF-2026-ARXIV-2603-22892 -->

这改变的是训练数据源和任务条件的支持，不是赋予想象 transition 真值。目标改写、初动作和生成器版本须共同保存，真实与生成数据的比例、样本预算和奖励取得方式也须明确；从预测图像恢复奖励所需状态的实现未披露，不能补造可靠 simulator 接口。受限仿真中的图像/位置代理和较高任务成功率不证明接触、全部反事实或实机安全，部分预算和动作配方口径也未闭合。实采、生成器适配、全部目标/轨迹生成、奖励映射与 policy 学习共同付费；生成支持、数据资格或奖励失配时，保留真实轨迹、短想象与独立环境验收，不让语言目标和 imagined 高分替代真实反馈。

当逐候选解码视频再判分过贵时，反馈还可以留在 latent 空间：先用可靠 simulator 的多时点结果监督一个读取预测 latent 与候选轨迹的 reward model，再让 policy 在有界动作词表及当前提议邻域中取样，由该模型评分。这里同时改变了判分接口与探索支持集；训练时按示教未来筛选的候选只是离线特权支持，不能成为部署时已知的未来，词表中的动作也不自动真实可达。<!-- source-family:SF-2026-ARXIV-2603-24587 -->

压缩 latent 与少步生成可以降低部分想象成本，却不取消 reward 校准、候选打分、监督、policy 更新和完整控制费用；受限词表还可能漏掉必要动作。[受限驾驶训练对照](https://arxiv.org/html/2603.24587v1)支持这条分工，但部分轨迹指标退步，生成单帧时间不等训练总成本或闭环 deadline，learned safety 分数与其对数聚合也不是 controller 的硬否决。支持域、反馈或候选概率接口不可靠时，应保留示教 BC、可靠 simulator 的独立评价、更短想象与真实观测刷新，实际动作仍由可信 controller 及安全 envelope 提交，不让高 imagined reward 签发物理安全。

昂贵的视频想象也可以前移成离线偏好，而不是驻留每个部署决策。一条[受限变形物体分支](https://arxiv.org/html/2603.16860v1)先执行零样本 planner 的探索动作，用真实 action/outcome 训练读取机械臂运动渲染的 object-only 视频预测器；再从同一观测与目标采样候选动作，生成各自 outcome，由外部视觉 judge 比较目标并选池内优者，冻结为偏好 pairs 后更新 planner，更新时不再生成视频。部署省去的是逐候选 video 与 judge 搜索，不是最初实采、训练或完整动作控制；已有 mask、像素到三维与固定 primitive 仍属于执行条件。生成模型与 judge 可以共同偏离真实结果，池内 chosen 不是真实动作成功标签，object-crop PSNR 也不证明候选排序已校准。有限实机证据每次只执行一个 primitive、平均 score 包含部分进展，不授长序列闭环安全或普遍收益；部署单次 forward 时间更不等于匹配总预算或控制 deadline。真实探索与重置、渲染/分割、视频模型、全部候选和 judge、pairs 与 planner 训练均计费；真实排序、支持范围或净费用回归时，保留可靠真实动作监督、短想象与显式候选核验，动作仍经独立 controller 及真实环境反馈，不让离线偏好自签物理 grounding。<!-- source-family:SF-2026-ARXIV-2603-16860 -->

当高保真 observation rollout 的反向图过大时，还可以把前向生成与梯度近似交给不同模型：全局 diffusion 模型按候选 action 展开观测，局部 latent dynamics/reward 模型提供这些观测编码处的 Jacobian，policy gradient 不穿过图像 encoder。局部模型先从真实 play data 预训练，再用当前 policy 在全局模型中生成的轨迹刷新，使反向近似跟随 policy 访问的邻域。这沿用前后向解耦的优化接口，新增的是全局观测模型与可持续刷新的局部 latent/reward 模型分工，而不是宣布新的通用 policy-gradient 数学。

一步预测接近，并不证明导数接近，更不证明这个梯度对真实动力学无偏；局部 reward 也继承全局 learned reward 的偏差。全局预训练、局部预训练与在线刷新都付费，有限两项实机任务的不同 horizon、成功标准和小样本对照，不能授予总预算优势或“安全代理”地位。局部梯度陈旧、model/reward bias 增大或预算不足时，保留短 rollout、真实反馈校准、可靠 simulator 与保守 controller，不让 imagined observation 替代真实行动验收。 [必要机制与反证](https://arxiv.org/html/2602.06219v1)。<!-- source-family:SF-2026-ARXIV-2602-06219 -->

为反传选择结构化动力学时，还须核对想象时真正消费了哪条状态链：若每一步都从预测物理状态重新计算lift，独立推进的线性latent就被旁路，固定state下剩下的可能只是对action的仿射预测器。[受限同pipeline对照](https://arxiv.org/html/2611.00951v1#S3)发现，这类模型的额外一步误差不全来自动作曲率，还可能来自必须仅凭state学出当前policy的动作工作点；policy读取的目标和历史若未进入state，这份信息尤其可能缺失。应把固定数据的预测值、局部action导数与真实policy收益分验，不让较易分析的表示或较低一步误差替反向消费资格签字。把当前action直接送进非线性lift可以补信息，却已经改变原仿射类；只detach它会保同前向而改变给policy的梯度，不能当等价修复。该反证仅限所测结构与采样人口，不否定真正使用线性演化的开环搜索或控制；全部模型训练、工作点/导数诊断和policy回归均计费，支持或质量不足时保原MLP、短horizon和真实反馈，不由Koopman名称批准更准梯度、稳定性或训练净省。
<!-- source-family:SF-2026-ARXIV-2611-00951 -->

给基于梯度的planner适配world model，还须分开两种新增支持：改变动作后回真实simulator取next-state，形成有效新transition；或对现state/action作梯度扰动却保持旧target，以正则约束模型局部平滑。[受限微调对照](https://arxiv.org/html/2512.09929v1#S3)分别采用这两条路径，后者不是真实受扰动力学标签，更不保证planner梯度忠实。应冻结原模型、planner能读的梯度/goal、扰动权限/半径、GT replay与伪扰动身份及任务选参，分验预测值、action导数和真实规划结果。更低预测loss也可能给planner错误捷径，baseline借值与复现起点不同、若干Push退步不能抹掉；不是只要微调就普遍改善。全部sim采样/重置、扰动求导、模型微调/搜索与完整规划回归计费；局部支持、derivative或全预算失配时保原模型/真实replay、短horizon与独立controller，不由平滑、视频更像或某个goal成功批准无偏梯度、通用规划和安全。<!-- source-family:SF-2025-ARXIV-2512-09929 -->

训练 policy 时，也可以显式允许目标回写 dynamics，而不把训练偏置误作 uncertainty sensor。一个受限替代分支把 imagined trajectory 的 advantage 乘以 transition log-probability，并加入 model entropy；这条梯度更新 world dynamics，真实 replay likelihood 仍约束拟合，而不只更新 actor。它使模型向当前策略的高回报想象倾斜，改变的是训练时选择哪类 transition 的权重，不是认证这些 transition 真实可达或校准出可信 confidence set。 [必要机制](https://arxiv.org/html/2602.10044v1)。<!-- source-family:SF-2026-ARXIV-2602-10044 -->

因此 optimism 强度、entropy 与 replay 拟合需要共同验收：过强偏置可崩坏，受测任务也有反退，额外反向与训练时间不能省略。tabular 渐近结论依赖逐渐减小但累积增长的权重条件，不能移植为常数权重神经 POMDP 的最优策略或 regret 保证；较高 imagined reward 更不能替代真实 outcome。拟合漂移、质量或预算退步时，保留无该偏置的 dynamics、短 rollout、真实反馈刷新与保守 objective；这与分歧 sensor 是不同权责。<!-- source-family:SF-2026-ARXIV-2602-10044 -->

若世界模型将被用于训练策略，还可以把“学到怎样的策略”直接放进它的目标：先在当前模型中做一次策略更新，再用目标环境的结果评价更新后的策略，并把这份外层信号回传模型；这不同于仅让模型偏向高回报的想象。[DRILL的受限对照](https://arxiv.org/html/2610.30814v1#S3)在仿真中支持这种用途对齐，像素误差更低却未必产生更有用的更新。低成本状态访问分布/带符号优势加权只是score兼容、短程与示教锚残差较小时的局部surrogate，不等完整meta-gradient；后者增加模拟器交互、截断反传与内存，短horizon未必值得，长rollout仍可因噪声退步。没有真机证据或可靠外层反馈时，保留预测拟合、较短想象与独立update/hold审计，不用模型自评或条件收敛结果批准联合训练与物理执行。<!-- source-family:SF-2026-ARXIV-2610-30814 -->

ensemble的一步分歧下降，并不保证想象rollout更可靠。不同模型可能共同落入latent attractor，使同动作、同horizon下预测更加相似，同时真实outcome误差或奖励乐观偏差继续增长；因此uncertainty sensor要按rollout horizon对真实结果校准，不能把低分歧直接当低错误或长期计划的放行信号。

这种检查增加真实轨迹刷新、独立结果测量与分horizon校准成本；物理decoder也可能只是proxy，不同训练/任务协议不能唯一归因于attractor。受限Biased Dreams多seed实验支持这项失败路径，不证明通用修复已验证；无法校准、共同偏差增大时，应缩短rollout、引入真实observation并保留保守objective/observation-only决策。 [原文必要机制与限制](https://arxiv.org/html/2604.25416v1)。
<!-- source-family:SF-2026-ARXIV-2604-25416 -->

分歧也可以只拥有合成训练样本的权重，而不拥有 rollout 放行权。一条受限分支以 latent-conditioned dynamics 的多次输出保留一步 transition 的多模态，再合并 ensemble 与 latent 抽样得到总预测标准差，对 synthetic TD 平方误差使用 w=1/(std+1)，真实 replay 样本仍用 w=1；IMLE 的 nearest-latent assignment 改变模式拟合方式，权重则决定哪些想象 transition 更影响 value 学习。[WIMLE 的必要方法与消融](https://arxiv.org/html/2602.14351v1)支持这项训练分工，但总方差混合 epistemic 与 aleatoric：自然随机但真实的 transition 也会被降权，低方差共同偏差则仍可获高权。该式不是严格 inverse-variance weighting，函数逼近下的重加权也不保证 Bellman 目标普遍无偏；早期模型尚未校准时尤其不能由高权推可信。证据限 proprioceptive 的短 synthetic rollout/模型驱动训练，Humanoid-run 的有限消融不认证图像 dynamics、planning 或部署安全。ensemble、latent 多次 forward 与 warm-up 校准均付费；质量或校准失效时，保留真实 replay、未加权的受限训练、较短 horizon 与独立真实结果验收，而不让 TD 权重替代动作控制。<!-- source-family:SF-2026-ARXIV-2602-14351 -->


想象中的 gate 还可以只改变 return 的边界，而不删去已生成的 transition：保留 incoming reward 与 boundary value，以 proxy 决定后续继续累计还是改用 critic bootstrap，再按 survival weight 更新 actor/critic。[受限 density-bootstrap 分支](https://arxiv.org/html/2610.41022v1)使用表示上的累计 score/divergence 读数，不是绝对 density、路径 likelihood 或已校准 uncertainty；它置换的是 model-rollout 误差与 critic 偏差，不替真实控制放行。

Gate 变小并不普遍降低 target variance：固定 critic `V(X)=X`、`X=±1`、incoming reward=0、discount=1、下游 return 为0、λ=.95时，立即 bootstrap 的 target 为X，而继续一层可为.05X，前者方差反而更大；不能只比较某一噪声项的系数。原路径仍生成全部14个 transition，scale/auxiliary与选择也有混杂，不能按截断名义报价省 rollout；score导数、全部模型/critic/actor更新与真实回归均计费。Proxy、critic或净质量失配时，保固定短horizon、真实 replay与可信终局验收，不采单调降variance/policy-improvement或density证书。<!-- source-family:SF-2026-ARXIV-2610-41022 -->

不确定性还可调节训练课程，而不拥有部署时的动作放行权。固定很长的自回归训练 horizon 会把预算花在尚不可靠的深层预测上；一个替代分支先做单步与完整 horizon 的 warmup，再冻结由这些训练运行估计的阈值，在 batch 平均 epistemic 分歧首次越界时截断，保留最小展开长度。只有实际生成的深度收到梯度，因此它改变的是训练样本的深度分布与课程；阈值参照的 anchor horizon 不是每次实际展开长度，训练期停止也不等于 planner 对真实未来作了风险认证。

这一阈值是自校准启发式而非 coverage 证书。较短固定 horizon 的短期误差可更低，adaptive 路线的远期改善应与不同 horizon 的指标、训练停止点和重复运行分别比较；额外 ensemble/dropout、warmup、历史编码及逐步预测都付费，steps/FLOPs 减少不自动等于墙钟或控制 SLO。按已完成 adaptive run 回放相同长度课程可重现近似收益，限制了‘只有在线不确定性才带来增益’的归因。训练分布或 estimator 改变时需重新校准课程与 held-out 长展开；共同偏差、课程失准或质量回退时，固定/预设 horizon 仍是合理训练分支，部署继续接受真实观测与独立 controller 验收。 [必要机制与反证](https://arxiv.org/html/2609.21482v1)。<!-- source-family:SF-2026-ARXIV-2609-21482 -->

相同的“两步训练”还可能对应不同计算图。先预测下一状态后，第二次预测的target必须绑定正确的未来时间index；它读取的context可能是真值、自产预测或二者混合，且前一步prediction是否detach决定后续loss能否穿过早期更新。仅保存展开长度，不能区分teacher forcing、混合context、只在末步回传或截断梯度。因此训练identity需一起记录target index、输入来源和梯度路径，再与planner真正消费的rollout分布比较；视觉预测更像真实视频，也不自动意味着候选动作排序正确。<!-- source-family:SF-2026-ARXIV-2512-24497 -->

受限joint-embedding对照报告并重训了目标index错误的实现，支持先排查计算图再解释多步收益，但本项目未独立运行该代码。两步改进不保证更长展开单调更好，同搜索episode或训练step也不等墙钟；DROID离线ActionScore与简化仿真成功不能合并为实机闭环证据。context或梯度路径改变时应重新验收训练与规划，质量退步或长展开预算不足时保留正确target的短rollout、真实观测刷新与保守controller，不以低latent loss替动作验收。


Stochastic latent 存在也不等未来生成实际使用了它：中间 ground-truth state 可能直接透露 continuation，使 latent 成为装饰；可改用自由积分监督，再在相同初态/指令下比较 own 与 swapped latent，并将 reanchor、rollout control 各自对照。[SPT-Flow 的受限诊断](https://arxiv.org/html/2610.41273v1)把监督 shortcut、latent 消费与生成误差分开，但 swap 仍可能携带 scene/timing/轨迹信息，不独证同条件 mode choice 或环境 action 因果。

Best-of-K 多样性改善也可伴 mean accuracy 下降；train 时零 latent、eval 时读取未训 prior 不算严格 deterministic 对照，同 step 更不等 NFE/GPUh。所有 posterior 制备、自由 rollout、K 次积分、训练和独立持出回归都计费，视频指标不签闭环控制与分布校准。Latent 支持、mean 质量或预算不合时，保更简单的 rollout control、已验 teacher-forcing/短 horizon 与真实重观测，不由单次积分或更好的挑最好分数批准全部未来模式已学会。<!-- source-family:SF-2026-ARXIV-2610-41273 -->

多步目标还可以约束预测中的同一可见轨迹如何跨帧对应，而不只比较整段latent：从单步速度得到当前预测的clean视频latent，沿训练视频tracker给出的可见轨迹抽取逐帧features，经共享投影后拉近本轨迹的平均prototype、推离其他轨迹。[受限轨迹对应分支](https://arxiv.org/html/2606.19889v1#S3.SS2)由此增加局部时序身份的训练信号，却不把tracker估计、visibility或同轨迹相似度升级为真实形变、接触与动作后果；prototype含自身、同物体不同点互为负例也须另验。该分支另用同训练clip的当次模型probe残差扰动condition和主noisyinput，仍回归原target；它是带额外前向的稳健surrogate，不是已匹配纯noise部署rollout的误差分布，训练时重算也不等部署在线更新。短/长片段、对应质量和真实后果应分别验收；更多轨迹并非各指标单调，局部区域消融的数值与文字归因不一致处不用于选择性保证。Track/标注、VAE与投影、全部probe/扰动/适配及长rollout回归均付费；对应、漂移代理或净质量不足时，保原FM目标、可信短历史与真实观测刷新，不由更平滑的画面或latent一致性批准物理控制。
<!-- source-family:SF-2026-ARXIV-2606-19889 -->

训练—部署错配还可发生在生成路径的输入位置，而不只在历史是否自产：直接预测terminal map时，数据边界的重建或interpolant上的conservation残差小，不保证从纯source noise的一次调用准确。[Beckmann World Models的受限分支](https://arxiv.org/html/2610.26903v1#S3)另监督实际source endpoint，并在detached自产prefix下监督后继endpoint；后者仍以日志未来作修复目标，不是对虚构状态取得了真实counterfactual标签。Pairwise source MSE同时压条件均值误差与noise-induced variance，可能牺牲有效多模态，不能由更清晰的paired预测批准分布校准。

这条分支不是单次推理本身的新保证：边界条件不独自证明map唯一，原transport定理也不认证经验加权神经训练收敛。有限匹配clean-exposure仍有感知/长程反退，score估计更准未形成明确执行收益；主stage、optimizer与negative预算不同，局部完整updateprofiling也不等全训练和控制净省费。所有source/JVP、feature、生成prefix及训练与评估均计入，source-diversity、真实后果或净预算不通过时，保原one-step/多步生成、短horizon真实观察与独立controller，不由one-call、低boundary loss或相关性签发规划与安全。<!-- source-family:SF-2026-ARXIV-2610-26903 -->

动作指导还要单独检查：即使预测已经等于记录的后继，把同一条件下的静止样本当负例仍可能继续沿运动方向推。一项[受限的单目标校正](https://arxiv.org/html/2611.24222v1#S4)从共享平移量中减去正确后继处本来就有的推力，使单点预测云在该目标处不再被推。预测有散布或未来本来随机时，不能把这项性质当成分布无偏；原实验在受控单目标演示了过冲，而实际模型主要仍欠响应。

<!-- source-family:SF-2026-ARXIV-2611-24222 -->

自产 context 的训练还可以只调整 conditioning 接口，而不是重训全部 transition：先保留 teacher-forced 的结构模型，再让 action-conditioned rollout 读取自身生成历史，以真实多帧 observation 的 perceptual loss 作监督；冻结 diffusion backbone，仅在 action 与 diffusion timestep 的 AdaLN modulation 上更新 LoRA。这改变的是模型在生成历史下的条件响应，不把 LPIPS/FID 相似升级为动力学真值。少步训练还可提议将截断 denoise 状态桥接到部署 endpoint，但[MWM 的有限对照](https://arxiv.org/html/2603.07799v1)未闭合 noisy、clean 与 inference-consistent state 的取得接口，不据此补一套通用可执行 distillation。继承预训练的 SCAND 与另行结构训练的人口分开，denoise 步数、context 和 CEM 搜索预算共同进入比较；实际机器人只有固定楼层目标的 open-loop 一次规划，仍需 emergency stop，不能由更低画面误差批准闭环或碰撞安全。Structure/LoRA 训练、全部候选 rollout、decoder 与通信/controller 均计费；条件或几何漂移时，保留原 teacher-forced model、短 horizon 的真实 observation refresh 与可信 controller，不让想象 endpoint 替代真实动作验收。<!-- source-family:SF-2026-ARXIV-2603-07799 -->

自产历史的后训练还须定义哪些候选真正共享同一个条件。一个受限分支从真实初态先生成随机长度的公共 prefix，冻结那一刻的 history，再让多个候选各持私有副本继续生成；候选之间可以比较，后续更新却不能让一条轨迹的 history 污染另一条。训练把各候选与对应录制未来的多视角感知差额转成组内相对权重，用参考预测与当前预测的正、负分支更新有限适配参数，而不反传整个采样链。这补的是生成历史下的训练人口与反馈接口，不把相对高分提升为真实环境或控制安全证书。

相同条件也不意味着相同总预算。[必要组构造与直接对照](https://arxiv.org/html/2603.25685v1)仍支付自产 prefix、全部候选与私有历史、参考模型、视觉评分和适配更新；默认筛选数与较深 prefix 并非所有指标最优，奖励与评价共享指标也会留下共同盲区。固定录制动作下的画面保真，与少数任务中真实/模拟 policy 的进展排序是不同证据，后者仍有模拟任务偏容易的偏差。模型、动作支持或反馈失配时，应重新验收并保留原监督训练、较短 rollout 与真实观察刷新，不由感知改善宣布精确收敛、无限稳定或可替代实机验收。<!-- source-family:SF-2026-ARXIV-2603-25685 -->

长 teacher 与较短 student rollout 还可通过两张计算图衔接：先用 stop-gradient 的自回归采样与滚动 cache 产生 clean/noisy 中间状态，再将窗口按 causal mask 并行重算最后 denoise，让当前 weights 的 recomputed KV 参与梯度。第二阶段允许梯度穿过重算的上下文，并不等第一阶段所有采样已作完整 BPTT；target、窗口与 detach identity 要分别保留。去掉重叠窗口冗余可降低受限 cache footprint，却新增重算、长 teacher/critic 与多阶段预训练费用，不授总 HBM 常数或匹配总预算。联合玩家视角也不是持久真实世界；有限对照中视觉 FID 改善却有 movement/grounding/memory 指标退步，VLM 重复判分不等训练 seed 或真实控制。动作 fidelity 或净费用不成立时，保留短 teacher、短 rollout、原 detach 路径与真实观测刷新。<!-- source-family:SF-2026-ARXIV-2602-22208 -->

短 rollout 在 transition 误差大、预算紧时仍合理，但要把想象长度 K、目标 lookahead L 和训练展开深度分开。若只按预测轨迹与远目标的最近距离排序，候选可能都未进入能区分进展的区域，绕行还会暂时远离目标；即使 transition 精确，短视评分也可能选错。真实反馈校正当前 state，不自动补足目标评分的视野。因此还要在匹配 K/L 与候选集合下测 action ranking 及闭环结果，不能由更低 prediction loss 认证更长规划范围。

扩大 K、提供近 subgoal 或改 progress objective 是不同分支，分别付出更多展开、目标来源与新校准成本；相同展开数量预算下加长 K 会缩小搜索，个别任务可能退步，也不等于墙钟或 FLOPs 相同。[受限 Meta-World 对照](https://arxiv.org/html/2609.39235v1)用精确 simulator 与 learned model 展示短视失效，但专家同 episode 的 subgoal 不证明自主长期规划；Bridge 只有 offline 结果且步时不同，不能合并为真实控制能力。目标无法可靠分解、误差增大或预算不足时，保留短 rollout、真实反馈与保守 controller，并限制远目标解释，不以反例要求所有任务加长 horizon。<!-- source-family:SF-2026-ARXIV-2609-39235 -->

想象预算还可交给生成trace里的决策，而不只由外部search固定展开：同一个omni model交替提出action、生成其后果图像，再据这些预测继续、分支或比较整条计划；SFT先教可表达的格式，任务模拟环境执行最终action序列后的outcome再训练如何使用它们。[一个受限分支](https://arxiv.org/html/2610.26845v1#S2)在RL中只对语言token施加policy-gradient，图像留作context且不承受直接image loss，这不等于预测状态取得真值或所有visual参数冻结。固定checkpoint换blank/stale/GT图像的干预支持所测policy依赖预测内容，但action-only对照另行训练、分支监督格式也不同，不能把全部差额归于一次想象或RL。长open-loop和若干分支仍退步，真实反馈间隔、horizon、候选数及训练格式须分别绑定；全部图像、语言、探索、SFT/RL与执行费用计入，frame数不增也不等净计算不增。预测或计划失配时保留action-only/固定短展开、可信simulator与更密真实观察，不让自评成功或自生成未来批准物理动作。<!-- source-family:SF-2026-ARXIV-2610-26845 -->

目标距离还可以先成为离线动作训练信号，而不进入部署时的 planner。在示教 observation 上由当前 policy 生成若干 action chunks，action-conditioned predictor 预测它们的未来 latent，再与同 episode 的 subtask 边界帧、最终帧的编码分别比较，并加入偏离示教动作的代价，提出组内相对反馈。一条 [AtomVLA 的受限分支](https://arxiv.org/html/2603.08519v1)由 LLM 离线分段提供目标，固定视觉 encoder 后只更新 action head；未来目标是训练期特权，不是当前已见 observation，固定示教起点也不是新 policy 的真实访问分布。预测距离与示教锚都是 proxy，两个目标项的局部消融尚未独立去掉动作锚，不能据此认证无 reward hacking 或每项唯一收益；flow action 的密度、KL 与实际更新接口未闭合时，只保留这项反馈分工，不补成可执行 GRPO recipe。静态分段还不能自动给新 episode 指定当前 stage，部署仍须真实观测与 controller 验收。示教与 LLM 审校、encoder/predictor 预训适配、全部候选与评分、action 更新和独立闭环回归均计费；目标、预测或状态支持失配时，保留可信 SFT、人工/已核 subgoal、短 chunk 和真实反馈，不由较低 latent 距离授权物理 effect。<!-- source-family:SF-2026-ARXIV-2603-08519 -->

另一条离线分支可以让 World Model 先为候选轨迹排序，再把选择结果监督给 planner 的 score head，部署时只读该 head，不再逐候选展开世界预测。排序可同时消费未来 latent 的重建误差、示教轨迹误差和生成过程相邻速度方向的平滑性；这些训练期真值与代理不得冒充当前观测或物理稳定证书。[受限模式选择研究](https://arxiv.org/html/2603.19675v1)支持这项训练/部署分工，但公开 flow 目标与插值、初始化口径未闭合，不据此抄成完整求解配方；增加积分步数会反退，加入平滑项也未独立降低所有碰撞指标。训练期 encoder、全部候选、积分与评分监督均付费，移除线上 World Model 不等总成本为零或安全资格被蒸馏。表示、代理或新场景失配时，保留原 planner、独立仿真/真实反馈和短期控制验收，不由最高 score 自动提交物理动作。<!-- source-family:SF-2026-ARXIV-2603-19675 -->

Computer-use 场景把这个边界暴露得更直接：模型可以根据当前 screenshot 和候选 action 生成 imagined next UI state，再用该预测帮助候选排序；但预测画面只属于 branch-local evidence，真正的 browser/OS observation 才能推进 authoritative workflow state。一个安全闭环应是：

```text
observed UI state
→ propose bounded candidate actions
→ imagine candidate consequences
→ rank under uncertainty and policy
→ execute one authorized action
→ replace prediction with fresh observation
```

离线 single-step action matching 只能证明预测对局部 reranking 可能有用，不能证明多步任务成功、模型拥有因果 UI dynamics，或 imagined state 可以绕过 permission 与 side-effect checks。旧的 reactive Agent 在页面变化快、预测误差高或动作代价低时仍更简单；world-model planning 只在 candidate coverage、uncertainty、observation freshness 与短 horizon correction 都可控时增加价值。

预测界面的一个替代分支是先生成 action-conditioned 的文字变化，再把当前 screenshot 与这份变化交给 image editor 渲染下一界面，而不是直接生成全部像素。这个中间态使局部变化可检查，也引入文字遗漏与渲染失真的两道误差。[CUWM v1 §3/4 与 Appendix A.4](https://arxiv.org/html/2602.17365v1)以固定 Agent 的五个候选动作生成预测、再由 evaluator 选择；339 个单步样本的 action/function/status/arguments 匹配只支持局部 reranking，不能作为真实多步任务成功。约35%候选池不含 GT action，整体与含 GT 子集必须分账；同一 backbone 下盲目拼接预测图片与文字也会退步，例如 GPT-4.1-mini 的图片分支为0.4418、图文分支为0.4089，不能认定增加模态就更可靠。这里尚未证明退步的因果来源；候选覆盖、文本生成、图片渲染及额外 judge forward 都有成本，训练配置也不是部署 batch、concurrency 或 tail SLO。覆盖不足、预测不稳或额外费用不值得时，保留直接 reactive action，并在执行后重新观察；文字与图片均不得取得 permission 或环境事实权。<!-- source-family:SF-2026-ARXIV-2602-17365 -->

### Continual World Model 要逐组件审计 Forgetting

Continual World Model 不能只问“预测器是否忘记”。Replay 可能保住 transition、reward 与 value state，却让 actor 这一可执行 readout 退化；诊断应逐组件 freeze/retrain，而不是把最终 return 归因给整个模型。用 imagined rollout 重训 actor 时，grader 与 termination semantics 成为新的选择权，且 imagined state 仍不能升级为环境事实。

例如保留旧验证轨迹，并在可复位的旧任务环境里冻结当前模型与价值估计，只换回旧 actor。若旧动作和真实回报随之恢复，至少有一条可用的决策路径还在；若未恢复，还要用同一批真实转移逐项核对状态编码、动作后继、奖励与终止标签。换回的 actor 若连输入的坐标都不认识，失败并不能定位到动力学。这样的诊断需要保存组件版本、回放出处和评分口径。旧 episode 可靠且足够时，优先比较真实回放或克隆；若覆盖不足，再问想象复练是否值得。

这种验证应针对用途：同一个冻结的预测器可能只够复练旧技能，不够承担新任务的优化环境。优化会主动搜索高回报轨迹，可能利用预测误差或奖励代理的偏差；[D2R 的受限对照](https://arxiv.org/pdf/2610.13816v1)则从少量旧任务初始观察出发，用旧策略提出动作，由冻结预测器重生旧策略会访问的想象状态，只在这些状态上约束当前噪声引导分布偏离旧策略，复练不需要旧任务奖励。对未见的 LIBERO-90 新任务，动作生成器保持冻结，引导模块在环境中学习，粗略的预测器只服务旧任务复练。真实与想象示范的同配方克隆差距用于诊断适用范围，不是想象 RL 的直接对照或通用精度门槛。复练也要支付状态生成与闭环验收的成本；若连旧策略的状态覆盖都不足，仍应保留实际轨迹回放或分任务模块。<!-- source-family:SF-2026-ARXIV-2610-13816 -->

逐组件诊断之后，还要决定有限 replay 怎样覆盖经验。只保留近期 FIFO，在任务稳定或必须快速适应时最直接；任务持续切换时，它会把旧 transition 人口逐出，预测器保留能力与 actor 重学都失去原始依据。一条受限分支在固定总容量内分出近期 FIFO 与长期 reservoir，后者给轨迹块随机 key、只保留固定数量的最高 key，再从两个人口混合采样训练 World Model；actor/critic仍从该模型的 imagined rollout 学习。长 episode 可以切成定长块，拼接不同 episode 时保留 reset flag，不能让模型把两段无关轨迹当作一次真实转移。这里是把既有重放原理用于 world dynamics 的数据分布，不是 learned Agent memory，也不改变真实观察与 imagined state 的权威边界。

长期人口会占用近期样本与训练预算，保留旧任务不等于更快学会新任务。[同总 buffer 容量的有限对照](https://arxiv.org/html/2603.11395v1)显示这一取舍受任务共享结构与顺序影响，部分配置的新任务阈值到达反而更慢；固定一半一半不是最优容量定律。方法虽不显式输入 task ID，仍采用按环境预定的 reward scales，极端奖励差异可能让 controller 只学高收益任务。采集、存储/切块、采样与 world-model/actor训练都付费；容量、reset或奖励尺度失配时，应检查真实旧经验覆盖与各组件退化，调整混合人口或回退近期 replay/独立任务训练，不让较低 forgetting 指标签发开放世界持续学习保证。<!-- source-family:SF-2026-ARXIV-2603-11395 -->

保留重放人口之外，多任务世界模型还可把“哪些任务继续采集和训练”与“共享预测器增加多少可训练容量”联动：以每任务声明的表现阈值维护当前活跃集，先训练共用模型，再按新增达标任务数或阶段预算增加低秩更新；后续只训练新矩阵与各阶段缩放系数，保留旧矩阵作为稳定基底。[受限容量课程](https://arxiv.org/html/2509.07945v1)改变的是在线数据与参数更新人口，不使达标任务永远安全，也不使冻结旧矩阵等于冻结完整函数：新增分支与旧缩放系数仍能改变预测、价值和规划行为，退出采集的任务须保留独立回归及必要的重新纳入条件。稀疏expert分流可以减少部分参数碰撞，但共享路径、路由重叠与非平稳数据仍会冲突，不由较低休眠率或梯度相关性签发无遗忘因果保证。任务指标/阈值、活跃集、阶段、参数与缩放状态应共同恢复；环境交互减少也不抵消阈值评价、搜索、训练和全部旧任务回归的费用。阈值漂移、旧能力反退或净预算不合算时，保留固定容量、真实replay或独立任务模型与短horizon实测，不让课程调度替代环境反馈和完整保留验收。

<!-- source-family:SF-2025-ARXIV-2509-07945 -->

### 搜索、价值与策略必须共享同一个 imagined-state owner

共享的是对想象状态和价值适用范围的约定，不要求三个模块共用一套参数。假设在旧策略只轻推的状态上，价值网络把从没试过的重推高估了。独立搜索会主动挑出这个高值，继续拿它估计后续收益又会把偏差传回前一步。浅搜索且候选有覆盖时，独立价值网络仍简单可用；长时域和持续策略更新则会放大错配。

[MBDPO §3](https://arxiv.org/html/2605.26282v1) 把一部分搜索搬进扩散策略的训练。先用回放更新动力学、奖励和一步 TD 价值；另把同状态的动作与别的状态的动作作对照，估计行为偏好。训练时，从带噪动作序列采一组候选，用想象回报、末端价值和行为偏好给它们加权，教网络预测去噪方向。部署时反复调用这个网络，无须重做这组蒙特卡洛展开。因而策略吸收了候选比较的信息，**价值监督仍来自回放**，不是把想象的高分当实测回报。作者图 3 的动作漂移和交叉 TD 误差只诊断所测任务；负例不代表完整动作空间，常见动作也可能被模型错评。额外采样、策略训练与迭代去噪都要计费；漂移时缩短展开，回到真实校准，保留独立价值基线，不据此推断长程实机控制。<!-- source-family:SF-2026-ARXIV-2605-26282 -->

在 action space 中直接搜索是最清楚的 baseline，但短 rollout 的低预测损失未必约束长动作序列的可执行性。另一条分支把搜索变量移到动作生成器的 Gaussian noise：用 latent world model 对生成动作的 imagined rollout 打分，再优化这份 noise，经少量 flow 步恢复动作。这里改变的是 planner 的 proposal 参数化，而不是让 world model 自己取得执行权；noise norm 的球面约束只能限制搜索半径，不证明候选仍在训练支持内，更不等于物理安全包络。<!-- source-family:SF-2026-ARXIV-2610-12407 -->

[当前受限实验](https://arxiv.org/html/2610.12407v1)把 JEPA 表示、动作生成与搜索联合比较，搜索预算与 flow 求解步数仍需一同核算。五个 seed 的模拟结果不能直接迁移到真实机器人，且部分任务不胜原对照；从示范未来帧取得 goal 的条件也不同于部署时任意语言目标。动作空间搜索和直接 policy 在低预算、模型误差大或目标不可观测时仍合理。接下来的问题不是 latent 越抽象越好，而是这种表示究竟保留了哪些可规划变量。

如果预测器也直接消费压缩后的多步动作，搜索变量就不只是动作生成器的参数，还要让规划器常采到预测器训练有覆盖的区域。[Skill-JEPA 的受限分支](https://arxiv.org/html/2611.26825v1#S3.SS3)训练依赖当前状态的动作块编码器与解码器，让给定状态的聚合编码分布接近 planner 的初始采样先验；预测器在 skill latent 上展开，真正执行时再解为动作。局部理论只比较给定状态和有界一步误差下的初始候选分布变化，不覆盖 CEM 细化后的分布、多步误差和物理约束。对照中有任务反退，在长开环下继续搜索也不必更好；因此应另测第一次候选、重规划后执行与完整预算。需要精细控制、支持域没对齐或模型仍会偏好不可执行轨迹时，原始动作搜索、缩短预测或真实反馈仍是合理选择。<!-- source-family:SF-2026-ARXIV-2611-26825 -->

终点靠近goal仍可能来自中途不可执行的想象，候选排序因而还可加一条逐步动作回读：对每个预测transition，用inverse model恢复动作，比较它与原候选动作，再把整条轨迹的cycle残差与终点距离共同计分。[受限cycle-cost分支](https://arxiv.org/html/2607.02403v1#S3)用当前候选池两类分数的离散程度调相对尺度，改变的是planner读取模型输出的代价，不是让inverse head验证真实物理。两模型可能共享偏差，部分可观测、外生变化或同一后态对应多种动作时，恢复误差与可实现性更不能互换；较小cyclecost不是安全或可达性证书。应保存forward/inverse与encoder版本、候选/goal支持、两项cost及调权人口，分别比较同搜索预算的真实闭环结果和失败，而不由更少候选或低代理分授物理准确。IDM训练/前向、全部候选展开、goal编码和执行回归都计费；动作不可辨、权重尺度或净质量预算失配时，保原goal代价、较短搜索与真实观测/可靠simulator，不让模型自洽替控制器批准执行。
<!-- source-family:SF-2026-ARXIV-2607-02403 -->

给低层规划再加一层latent waypoint，也不会自动延长可靠horizon：高层macro-action只在真实action chunks的编码上训练，连续CEM却可能搜索到模型未支持的区域，使终点cost很低、中间subgoal仍差。[一项受限层级对照](https://arxiv.org/html/2607.12547v1#S3)用真实未来latent替换高层目标、并比较teacher-forced/真实macro与CEM宏动作的forecast，分开检查低层可执行性和高层搜索利用代理。一个不改已训表示的修正是保存训练轨迹编码的macro sequences，在其附近采样残差并继续CEM；它改变proposal支持偏置，不是硬可达证书。高层也可只在episode开始排一串目标、按固定stage推进，而低层继续闭环重规划；这份较长commit在中等offset有效，到更长offset又不如online重做高层，不能把stage数量当稳健旋钮。Bank制备/编码、高低层搜索、参数sweep与真实反馈全计费，best-sweep局部均值也不授等预算普遍胜出；训练支持、目标可执行性或commit时长失配时，保flat planner、较窄macro与短horizon重观测，由独立controller验真实动作，不由低terminal MSE或层级接口批准长程物理计划。<!-- source-family:SF-2026-ARXIV-2607-12547 -->

### 从 test-time search 到 learned intent-to-action law

显式搜索能比较多个动作，但每轮都要付展开费用。已知一段示教中杯子从 `z_t` 移到 `z_{t+1}`，可反猜刚才怎么推；真正要行动时却没有 `z_{t+1}`，只有较远的目标 `z_g`。若直接把两者认作同一点，便要求一次轻推到达远处，反而抹去局部动力学。

[INTACT 式 (9)–(14)](https://arxiv.org/html/2607.26056v1) 让同一个动作分布网络回答两次。都给当前状态和上一动作，一次给真实位移 `z_{t+1}−z_t`，一次给意图 `sg(z_g)−z_t`，两次都提高示教动作的似然。前者让梯度回到真实后继的编码，后者只在目标端停梯度；约束的是如何由两种请求产生动作，不是两个位移必须相等。执行前只能用意图分支。直接路径交替取条件均值、向前预测，再随真实观测重排；预算允许也可围绕它做局部 CEM 比较。

在作者四任务共享编码器的 E5 对照中，关闭动作头、只用 CEM 仍有提升，不能把收益全归于新动作头。直接路径省掉候选比较，也会受意图表示和示教覆盖限制；规划器侧延时不是端到端控制周期。无奖励示教不提供物理安全保证，意图有歧义、预测失准时可回退搜索、重观测或人工；无论哪条路径都要经过独立执行检查。

<!-- source-family:SF-2026-ARXIV-2607-26056 -->

仅把 inverse dynamics 与 forward predictor 各自训练好，还不确保推理时两者的组合正确：inverse 输出的动作可能偏离 forward 见过的动作分布。一个受限分支把随机当前帧与不同未来goal配给同一已执行即时动作，并让 inverse loss 更新当前与goal encoder；再把预测动作送入 forward，匹配下一步的 stop-gradient latent，而不是强迫一步到达远goal。真实动作 transition loss 与防collapse正则仍独立存在，组合一致性不替代它们。这样训练的对象直接包含实际 imagined rollout 使用的 inverse→predictor 链，而不是仅将昂贵搜索换成另一个head。<!-- source-family:SF-2026-ARXIV-2610-23615 -->

[HIJP 的必要消融](https://arxiv.org/html/2610.23615v1)在排除近满分任务后的12组合中，联合模型82.5%，去组合一致性76.0%、冻结goal梯度78.5%，支持这些具体训练接口，不能证明逆模型普遍优于搜索。速度比较是RTX4090上50episode的单vectorized batch、匹配重规划次数；H5每步含五个环境动作、一次执行25步再观测，不能读成单机器人反馈频率。数据、双端编码、正则、forward rollout和全部动作执行都付费；固定horizon、离线四任务和单动作监督未解决OOD多峰目标或真机长程安全，失配时保留CEM/MPC候选比较、缩短开放执行段并刷新真实观测，不由组合loss批准可执行性。

### Latent Geometry 不等于 Planning Cost

杯子从桌边掉到地上和从地上回到桌面，在同一表示里的欧氏距离相等。若只准平推不准抓取，两个方向却未必都可达。即便表示把两处都记对了，对称的读出也表达不了这种差别。

[TD-JEPA 式 (5)–(8)](https://arxiv.org/html/2607.25337v1) 在对称项上加一项有方向的残差：用起点的非对称特征减去目标的对应特征，各维负差截为零，再取最大值。若只有一维，从 3 到 1，加 `max(3−1,0)=2`；反向只加 0。若是 `(3,0)` 到 `(1,4)`，正向仍加 2，反向却由第二维决定，加 4。只看第一维会把更贵的方向判反。哪个方向代价更高由示教校准：同轨迹从 `i` 到 `j` 拟合 `j−i` 步，把同一时刻换自别条轨迹的目标推到代价下限之外；再按规划的五步长度，用专家动作检查各步预测和真实编码的一致性。步数是沿记录走过的时间，不是最短路；两条轨迹若共享可达状态，还会制造假负例。

训练表示和上线选代价要分开验。作者表 4 的 Push-T 消融使用三个随机种子。去掉方向残差、跨轨迹负例或多步一致性都会退步。图 3 换用十个随机种子做对照：固定检查点、任务样本、求解器和预算，仅切换规划读出，Push-T 直接用有向分数为 69%，用潜空间欧氏距离为 86%；Two-Room 则分别为 100% 和 99%。因此可用方向监督塑造表示，仍让规划器按任务选读出。接触、捷径或反向动作覆盖不足时，保留几何代价、可信模拟器或短程重规划，以真实转移复验排序。

<!-- source-family:SF-2026-ARXIV-2607-25337 -->

如果不重训编码器和动作条件预测器，能否只换规划器计算距离的方法？设两组动作经原预测器滚动后，与目标的坐标差分别是甲 `(1,4)`、乙 `(2,0)`。原平方距离是 17 和 4，选乙。若第二轴只是随机闪烁的背景，只看第一轴就得到 1 和 4，改选甲。但若第二轴代表容易滑脱的接触状态，把它删去恰好会掩盖风险。预测后态没有变，变的是哪些误差可以影响排序。

[Latent Projection](https://arxiv.org/html/2610.26979v1#S3)用「沿原轨迹是否容易预测」挑方向。另拟合一个不读动作的矩阵 `A`，用 `A` 的 `t` 次幂作用于当前潜状态 `z`，预测第 `t` 步的潜状态。看一步的标量情形：若 `z′=a z+η`，噪声与当前状态独立，前后方差都为 1，则 `1=a²+Var(η)`。系数为 0.9 和 0.2 的两个独立方向，噪声方差就是 0.19 和 0.96。矩阵情形下，对应的噪声协方差为 `I−AAᵀ`；取小特征值对应的正交方向，同时投影候选终点与目标，再比较距离。保留全部方向就回到原欧氏距离。这个矩阵只组织代价，不替换执行动作推演的预测器；它看到的是采集策略产生的轨迹，低噪声不能单独说明可控或可达。

要让同一组方向在不同预测长度上继续适用，原推导还假定精确的平稳标准高斯边际、联合高斯与马尔可夫性质，且 `A` 是正规矩阵，即 `AAᵀ=AᵀA`。后一个条件让动力学能拆成互相正交的缩放轴或旋转缩放平面；多步后各块只在内部演化，不把一个块的误差混到另一块。训练时加边际分布正则，既不证明这些假设成立，也不等于校准了真实不确定性。

受测导航任务中投影可带来收益，接触操作仍可能需要全部方向；非高斯正则下也能获益，不能把高斯假设说成经验收益的必要条件。对称投影距离仍不是有向可达性。编码、约束拟合与谱分解、选维数、全部候选推演和真实结果回归都要计费，低维本身不保证赶上时限。假设不合、推演失准或漏掉任务信息时，保留完整潜空间距离、原有向或显式代价、短程真实反馈与独立控制器。<!-- source-family:SF-2026-ARXIV-2610-26979 -->

若问题是两个状态隔墙相近、沿可行区域却相距很远，删坐标反而可能把它们压得更近。此时可保留全部坐标，只改变距离沿哪里量。[邻域图代价 NGC](https://arxiv.org/html/2610.25013v1#S5)把训练观测编码成节点，先连接互在对方最近 15 个邻居之内的节点，边长取欧氏距离。若图不连通，再按[附录 A.2](https://arxiv.org/html/2610.25013v1#A1.SS2)逐次用分量间的最短边接通，最后离线预计算节点间最短路。在线把预测终点和目标各自接到最近的 4 个节点，比较「终点到接入点 + 图上路径 + 出口到目标」的最小和。两端足够近、都在各自的局部尺度内时仍直接量直线距离，避免强迫相邻点绕道图节点。

沿用甲乙，假设两者都需要接入图，甲的最短拼接距离是 `0.2+4+0.2=4.4`，乙的却是 `0.2+8+0.2=8.4`。这次仍选甲，但不是因为忽略了第二轴，而是乙虽直线更近，图上却要绕行。若邻域过宽，或补连分量时跨了墙，捷径又会出现。图边只代表潜空间邻近，不是示范过的动作；这条最短路用于打分，不会替规划器生成一串过门命令。

在受限对照中，保留同一张图和接入点、只把中段换回节点间直线距离，未能复现全部收益；增加规划器搜索也未补回全部差距。无向路径仍不表示有向可达性，接触任务即使用理想预测器也会失败。建图、全点对路径、存储、在线接点和动作推演均有成本；覆盖不足、出现局部捷径或动力学不可逆时，保留有向或显式代价、短时域与真实反馈，不能凭流形距离批准物理动作。

<!-- source-family:SF-2026-ARXIV-2610-25013 -->

短预测轨迹还可作为长计划的构件，而不只换一份cost来评价固定horizon：将waypoints聚类连接多棵搜索树，或预建轨迹graph供多个query复用，再搜索组合。[C-MCTD的受限分支](https://arxiv.org/html/2510.21361v1#S3)中的邻近坐标/latent只提出连接，不能证明动力学、碰撞或接触可衔接；Dijkstra最短也仅属于已建graph。高维任务中聚类/预构graph可反输原搜索，OOD kinematic invalid与随机dynamics下平均plan仍未解决。全部tree guidance、quadratic离线建图、驻留和多query搜索均付费，长计划倍数不是实时robot成功倍数。连接、观测或预算不合时，保短horizon、原trajectory搜索与真实反馈/独立controller，不由可拼接或离线摊销批准全局最优和物理安全。

<!-- source-family:SF-2025-ARXIV-2510-21361 -->

### 可规划表示需要可识别条件，而不只是重建质量

这里要区分“在这个任务上能选对动作”和“能恢复真实状态坐标”。后者能给某些规划器很强的保证，但不是前者的必要条件。比如把一维位置 `x` 编成 `x³`，解码完全可逆，原来从 0 到 2 的中点 1 却会被潜空间直线插值换成 `∛4`。重建准确没有保住直线和距离。一步预测准确也可能只覆盖了示教动作。

[LeJEPA 的受限分析](https://arxiv.org/html/2605.26379v1) 说明什么条件能保住这种几何。设真实潜变量是标准高斯，正样本按 `z′=ρz+√(1−ρ²)η` 生成，`0<ρ<1`，噪声 `η` 为独立标准高斯。这个平稳加性噪声过程保持边际方差。若表示与潜变量同维且精确匹配标准高斯，两端期望平方范数都已固定，最小化成对平方距离就只剩最大化相关性。这里每个白化坐标的相关性至多为 `ρ`，达到上界要求线性；坐标再彼此正交，整体只差旋转或反射 `Q`。于是 `‖Qz−Qg‖₂=‖z−g‖₂`。在相应变换动力学且代价不受这种变换影响时，换坐标不会改变候选排序。

作者 §6.4 比较像素编码后直线插值再近邻解码的路径；高斯配对与实际策略轨迹配对的结果不同，不是实机控制检验。近似白化与近最优对齐还要查误差和谱间隔，有限样本的正则项不能证明恢复。非高斯、非平稳、维度不匹配或遮挡使观测不足时，不能直接借用上述保证；应保留原观测、改用带历史的非线性信念状态或回到模拟器，并单独检验动作后果。<!-- source-family:SF-2026-ARXIV-2605-26379 -->

上述Gaussian条件属于Euclidean潜变量与相应正样本动力学，不应升级为所有表示几何的唯一恢复路线。若潜在方向或周期状态生活在嵌入流形上，正样本也须沿其内禀动力学生成；在论文规定的平稳与谱条件下，还须观测可逆、精确target分布匹配、潜分布符合该流形上的Gaussian-potential限制、嵌入Laplacian相容且ambient坐标构成完整最慢非恒定谱空间，alignment最优还可恢复该状态，只剩保持该流形的正交变换歧义。球面均匀分布提供一种满足条件的非Euclidean分支；选Gaussian或球面target因此是在选几何先验，不是无条件防collapse开关。

近最优恢复还依赖linear与nonlinear谱模式的间隔，并继续要求精确分布保持，不能直接把有限batch、有限权重的MMD训练当成定理前提已满足。几何匹配的实验也有局部优化失败，oracle潜变量probe选超参数不等部署拥有真值；更复杂的target regularizer增加成本，未知或不可逆观测、错误pair动力学及非平稳环境仍需保留原observation、非线性belief与实际任务验证。Euclidean Gaussian路线在原约束下仍合理，新分支只放宽几何选择，不证明表示就是完整可控制的world state。 [必要机制与边界](https://arxiv.org/pdf/2609.21656v1) <!-- source-family:SF-2026-ARXIV-2609-21656 -->

### Counterfactual Identification 不必依赖 Global Monotonicity

即使动作条件下的结果分布都对，也未必能回答“**刚才这一回**换动作会怎样”。考虑[一个三角结构因果模型的反例](https://arxiv.org/html/2605.04413v1)。令 `X` 与噪声 `U` 独立且均为标准高斯。甲用 `Y=sgn(X)U`，乙用 `Y=U`。固定任一非零 `X`，两者的 `Y` 都是标准高斯，给定 `X,Y` 也都能反推出各自的噪声。但观察到 `X=1,Y=y`，若保留这次噪声并把 `X` 改成 `−1`，甲答 `−y`，乙答 `y`。

要求对噪声的单调方向全局固定能排除这种翻转，却也排除方向确实随状态变的机制。文中保留共同因果顺序和逐项递推，要求固定父变量后每项对自己的噪声是双射，还要求**同序、观测等价模型间的噪声换算不随父变量改变**。这才使事实中认出的同一次扰动在干预后仍能对上；例中两模型的换算要乘 `sgn(X)`，恰好不满足。局部可逆本身不够。

要放宽全局单调性，仍须核实机制、顺序、可逆域和跨情境的换算条件，不能只比训练集拟合。所测低维状态环境没有解决环路、隐藏混杂、视觉变量定义或深层潜因果发现。证据不足时保留多个可能模型，借助显式模拟器核查，或只把单次反事实当作提案。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-04413 -->

### World Model 可以把硬件形态纳入搜索，但必须让设计、动力学与奖励各自可审计

传统 robot co-design 常用 CMA-ES 等黑盒搜索逐个提出形态，再调用 controller 与 simulator 顺序评估。设计空间较小、
仿真便宜时，这条路径简单而可靠；当形态同时包含离散结构、连续几何和动力学参数，且每个候选都要验证长轨迹时，
顺序评估会成为主要成本。一个条件分支是用统一但带类型的表示承载 time-invariant embodiment 与 time-varying
state/action，并训练 diffusion dynamics model 学习它们的联合分布：

```text
目标末端轨迹 + embodiment/state/action RoboTokens
→ reward-agnostic dynamics prediction
→ 用用户给定 reward 把预测转换成 value
→ value gradient 引导 embodiment diffusion
→ controller / simulator / 实物验证提交设计
```

这里的关键演进不是让生成模型直接拥有“正确设计”的权限，而是复用 reward-agnostic dynamics，在推理时为未见过的
reward 产生可比较的 design value。样本便宜时，可以保留 zeroth-order 路径：并行生成若干候选、按模型预测排序；
样本昂贵时，Dynamics Self-Guidance 再以每步 reward gradient 引导 diffusion。两者是预算条件不同的替代分支，
不是无条件叠加的收益。

统一模型减少了为每个 reward 重训 critic、为每种机器人维护不同表示的成本，却把 model bias 带入硬件搜索。
公开证据只覆盖 rigid articulated robots、primitive-based geometry、指定三类设计空间、端执行器轨迹及可微 reward；
生成还主要在训练 manifold 内插值，不能据此推断结构强度、外观、未见 topology 或真实世界安全。模型给出的 value
只是 proposal evidence，最终 authority 仍属于版本匹配的 controller、simulator 与实物试验；相关性下降、候选超出
训练分布或 reward 不可微时，应退回随机/CMA-ES 搜索、显式工程约束或重新扩充数据，而不是把 self-guidance 当作
物理正确性证明。

<!-- source-family:SF-2026-ARXIV-2607-25798; daily-trace:papers/2026/07/29/README.md -->

## Persistent state：身份、空间与可修订记录

规划分支在一次决策后可以丢弃，杯子身份、被遮挡位置与实际执行历史却必须跨决策保留。接下来的空间表示先解决地址与坐标，再处理遮挡、多主体、流式更新和可编辑假设；持久化增加的是可修正记录，不是把预测升级成观测。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-25077:start -->
仅在像素空间续写视频时，对象运动与相机位移容易被混为同一种画面变化，离屏对象也没有稳定状态可供下一次出现时读取。一个受限演进是把用户轨迹归一化为 camera-invariant world trajectory，用专用 spatial adapter 注入对象控制，并把轨迹锚定的对象位置提交到 persistent state。Renderer 只消费该状态生成 observation，不能反过来把生成像素当成环境事实。

这条路线换来了 camera navigation 与 object manipulation 的分责，却增加 pose 校准、对象绑定、adapter 版本和 state refresh 成本；遮挡、camera drift 或错误绑定会把持久位置写错并在长 rollout 中放大。绑定失败时应回退 camera-only navigation、短 horizon observation-conditioned generation，或由 simulator/新观测重置状态。作者交互视频实验不证明物理世界中的可控性和安全性。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-25077:end -->

持久记忆也可把feature锚定在首帧坐标下的3D pointer，而不只压成隐式序列状态：由新帧重建点及feature，在旧pointer邻域内形成当前帧聚合并替换对应位置与feature，远处再新增pointer。[Point3R的受限分支](https://arxiv.org/html/2507.02863v1#S3)因此保留可寻址的空间写位，但本次邻居均值不是全部历史证据累积，以前帧估计global pointmap给当前image token提供位置prior，匹配与首帧锚定仍不能由坐标层级消除漂移。邻域阈值随场景extent缩放不是固定memory上限；应保存坐标/pose、邻居与替换时钟、pointer数量和实际重建consumer，分验新增、重访及长程费用。有限对照中fusion可改善一项而损另一项，Sim3对齐评价也不认证现实尺度或控制状态真值。训练、多帧重建、检索/更新及独立几何回归均付费；pose、重访支持或容量不合时，保可信短窗、显式几何与新观测重置，不由持久pointer批准无限记忆或物理安全。

<!-- source-family:SF-2025-ARXIV-2507-02863 -->

持久状态也可按ego坐标刷新而非只追加对象位置：对固定voxel上的SSM记忆先按预测ego pose作warp，再衰减并门控更新，让当前场景与ego plan共同服务未来occupancy及轨迹读出。[OccSTeP的受限分支](https://arxiv.org/html/2512.15621v1)使坐标变换、记忆更新和动作条件成为三份接口；原预测只有平移/yaw，插值warp不等完整SE(3)等变或非刚体处理。应保存grid/顺序、pose、warp/reset及plan可见性，reactive与读真实futureego的proactive必须分验；固定grid的state常数不等完整内存恒定，干净训练/合成扰动亦不授真实交通响应。全部输入/标签、warp/编码、双head训练与闭环回归均付费；位姿、历史或计划支持不合时保短窗、可信状态估计与专用controller/重观察，不由较高occupancy或小轨迹误差批准真实动态世界和道路安全。
<!-- source-family:SF-2025-ARXIV-2512-15621 -->

持久位置之外，还可给背景和对象分配不同几何载荷：在共同 world frame 中，静态背景保留 point cloud，对象轨迹保存中心 `μ` 与完整协方差 `Σ`，后者表达 extent/orientation；将它们分别 render 为 RGB、depth 与 control mask，交给 GeoAdapter 条件化生成。[VerseCrafter 的受限分支](https://arxiv.org/html/2601.05138v1)因此不是中心轨迹的改名，也不是 articulated joint model。相机变化仍会改变对象投影，camera/object 控制分支分开不授像素严格独立或物理因果；这些状态由 annotation pipeline 估计，不是生成视频已经证明的世界事实。<!-- source-family:SF-2026-ARXIV-2601-05138 -->

评价也必须匹配载荷：ObjMC 检查中心控制，不独立认证完整 covariance、遮挡或深度；静态 aesthetic 54.78 仍低于对照 55.52。作者采用冻结 Wan2.1-14B、81 frames、1–6 对象和 16×96GB GPU/380h 的有限设置，depth/mask 估计、几何 renderer、adapter 与生成费用都在主干之外。几何失配或长 rollout 不稳时，保留原短 horizon、camera-only/观测条件生成，以新观测重建几何，不让扩大对象状态替代真实控制验收。

仅保存已见表面会在大幅转视角或遮挡后留下空洞，另一条[受限分支](https://arxiv.org/html/2606.00299v1#S3)先生成可编辑的完整前景mesh，由给定对象运动与camera轨迹渲染masked normals，外观仍来自参考图、背景仍由视频prior补全。几何条件经软加性注入绕过外观reference tokens；训练用视频估计的normal与实例扰动，缓解其和推理时粗mesh渲染条件的差异。它增加资产生成、伪标、适配、渲染与采样成本，生成的隐藏面不是真实新观测，用户给定的运动也不是学得的物理transition；有限相机/对象评价还有反退，不能认证完全解耦或无歧义。几何、条件支持或质量失配时，保留已测资产、原观测条件生成和短horizon重置，不让可编辑cache取得真实状态或动作提交权。<!-- source-family:SF-2026-ARXIV-2606-00299 -->

静态空间载荷与人的运动条件也可以分路：把历史视图重建的稀疏点云及逐点外观特征渲染到目标相机视角，以保持已见场景；另将完整目标 ego 关节与手腕姿态编码成常驻 tokens，让身体离开画面或自遮挡时，运动条件不随二维骨架投影一起消失。这是在给定未来相机与人体轨迹下的条件生成，不是模型已预测未来动作或真实环境 dynamics；常驻条件也不等可更新的物理世界状态。E³C 的有限分支依赖 mostly-static 场景、SLAM/标定与动作监督，未显式输入 visibility/depth，生成器补出的纹理仍不是新观测，人物出视野再入时外观也可能漂移。几何与外观制备、姿态估计/编码、训练、全部采样与独立几何/控制验收均计费；地图、姿态或动态场景支持不可靠时，保留显式 renderer、短段观测条件与真实重观测，不让较高视频质量或 pose adherence 签发行动安全。<!-- source-family:SF-2026-ARXIV-2605-26316 -->

几何也可以只约束生成条件，而不先提交一张持久真实地图。对于已校正的双目RGB，保留预训练视频的时空位置块，再给Q/K增加由相机标定与pose条件化的独立通道；左右latent共同去噪，但相机条件一致不认证生成内容是真实几何。跨视图读取可再限制为同一时刻的水平行内attention，与每个view内部的时空attention相加，用已知epipolar prior换取较小的attention集合。这是受限rig上的替代分支，不是full4Dattention的无损分解，也不保证未校正相机或任意baseline成立。<!-- source-family:SF-2026-ARXIV-2603-17375 -->

[双目条件与读取范围的有限对照](https://arxiv.org/html/2603.17375v1)仍有生成质量反退和场景物体凭空出现；由生成对估计的disparity只提出深度候选，不给persistentstate或controller真实状态权。扩展Q/K、双viewlatent、训练、sampling、解码与几何评价均付费，attention乘加减少不等全部生成成本减半，蒸馏后的FPS也不认证新观测deadline。标定、rectification、遮挡或长程一致性失配时，保留显式RGB-D/几何renderer、短段观测条件生成与新观测校正；需要持久对象或物理行动时，仍交给独立state更新与真实闭环验收，而不是让双目自洽替代它们。<!-- source-family:SF-2026-ARXIV-2603-17375 -->

不限于固定双目rig时，还可将多个受控视点放进同一次joint denoising，但不能简单把view接成更长时间轴：同步帧应共享time坐标，view identity另占可区分的空间坐标，并由相对camera条件调制跨view读取。[受限多视点分支](https://arxiv.org/html/2606.09507v1#S3)保各view首帧条件、对其余tokens作full attention，因而与独立生成后合并或行内epipolar读取是不同分支；坐标/pose耦合并不硬性保证共同实体、任意view顺序不变或物理一致。静态合成场景、同panorama派生视图与有限消融支持局部一致性，不能升级成可交互多主体dynamics或真实共享地图。Agent数增加同时扩大joint token与attention费用，训练/相机或minimap处理和全部采样都计费；时间同步、标定、跨view质量或预算不合时，保独立短段、已核双目/几何renderer与真实新观测，不由自洽画面签发行动安全。<!-- source-family:SF-2026-ARXIV-2606-09507 -->

位置持久化还不够描述可开合的对象：同一个抽屉地址应同时区分关节模型与当前开合状态。一个受限建图分支从带 pose 的 RGB-D 交互轨迹估计 twist ξ 和观察到的状态 θ，再用模型重放候选点云，把分割出的部件与关节作带重叠惩罚的整数匹配；打开时发现的 contained child 还要区分世界固定与随父部件运动，当前遮挡并不证明子对象永久不存在。这里 persistent state 保存的是可修订的运动学提议，不是生成像素或语言标签已经证明物理参数；关节/部件 mask、pose、父子关系与观测刷新版本须一起保存，这是工程要求。[有限真实场景评价](https://arxiv.org/html/2602.16356v1)多数下游使用真实标注的 interaction segments，contained-child IoU 仍仅0.091，说明分段、深度、关节与 mask 错误会组合传播，不能升级为完整自主建图、通用 embodiment 或安全控制保证。跟踪、几何重放、整数匹配和在线识别都增加成本，准确 pose/depth、镜面噪声与实时 action recognition 仍是限制，半静态重排尚待解决；状态不可靠时保留 static map、受控交互加新观测重建，并由传感器和第26章 controller 确认当前状态与行动提交。<!-- source-family:SF-2026-ARXIV-2602-16356 -->

当状态来自生成式模拟而非真实RGB-D时，更新对象几何还须防止下一次render把已操作对象恢复成旧场景。一条受限分支从generated frames重建geometry，用interactive-object mask隔离动态区域，将last-frame对象与静态背景合成，经过Sim3对齐和TSDF融合后再作为下一段的场景条件；重叠区域更新是模拟状态写入，不是观测到现实变化。去除对象过滤会留下dynamic ghosting，但[有限two-clip对照](https://arxiv.org/html/2604.01001v1)共121frames，连续段的Depth/Cam与PSNR反而比single更差，不能签发无限时长稳定或物理真实性。错误生成、遮挡、pose与分割会反馈到几何，重建、tracking、fusion和视频生成全部付费；身份或几何不可信时，保留旧可信场景、短段生成与新观测/可靠simulator重置，并分别验对象操作后的下一render、背景保留和连续误差，不让持久化操作把imagined state升为world truth。<!-- source-family:SF-2026-ARXIV-2604-01001 -->

稀疏重建与生成循环还可分开保存两种memory：原始capture views保留观测证据，可修订geometry只服务当前视角检索和条件化。先用几何投影的可见点贡献选择reference views，把这些view的latent KV前置给生成器；framewise codec去掉时间池化以保view对应，却不把有损空间VAE变成像素可逆。新生成view再次重建并替换geometry时，改变的是derived bank，不增加新的真实capture，也不能让几何自洽抹去观测provenance。

[AnyRecon的有限消融](https://arxiv.org/html/2604.19747v1#S3)支持多reference与无时间压缩的接口取舍，不证明任意view数量或极弱overlap都稳定；生成错误仍可反馈到下一轮geometry。Capture编码、点图重建、检索、多view token、生成及geometry替换均付费，单pass DiT时间也不等完整loop，更非实时吞吐。结构初值、可见性或reference错配时，保留原capture、已可信geometry和短段重建/新观测刷新，不把迭代生成当作消除error accumulation的保证。<!-- source-family:SF-2026-ARXIV-2604-19747 -->

空间memory也可直接保存生成器消费的latent，而不每次把RGB点云渲染后重新编码：按降采样depth与相机内参把每个VAE cell连同feature锚定到3D，目标视角以latent-grid投影/z-buffer读出，并用独立visibility mask区分空洞与零feature。[受限latent-cache分支](https://arxiv.org/html/2606.09828v1#S4)把像素decode、重估depth/分割和re-encode留到chunk更新，减少readpath往返，却未消除这些费用；点数减少不等全部byte同倍率，所测cache读计时不签完整rollout加速。来自VAE的feature也不因几何warp就保证跨view语义或真实状态，生成错误会在回写中累积；动态物体/天空过滤使它主要保静态场景，而非完整actor dynamics。Depth/pose、codec/sidebranch与cache身份须共同校准，长期增长、遮挡或质量失配时，保原capture/RGB或viewbank、短段生成与新观测重置，不让缓存自洽代替真实重访和行动验收。<!-- source-family:SF-2026-ARXIV-2606-09828 -->

可见性与可信度也不能压成同一个丢点门：[受限空间记忆分支](https://arxiv.org/html/2611.02341v1#S4.SS3)先以surface朝向和遮挡挑历史，让低可靠度点暂不优先提供内容，却仍作为遮挡面；只有与较早可靠生成记录冲突的后来点，才同时退出读取、对应与遮挡。这是近静态生成世界的记忆维护取舍，不证明早期生成更真实或现实没有变化；geometry估计、双角色mask、历史/渲染与整链生成回归均付费，支持或动态状态失配时保原capture、短段重建和新观测校正，不由较少conditiontokens批准固定总内存、无限一致或物理行动。
<!-- source-family:SF-2026-ARXIV-2611-02341 -->

场景扩展还可直接发生在共同3D latent中，而不逐视图生成后再重建：将带位置和特征的点作为生成状态，固定已知区域的条件点，只生成待补区域，再解码为同一组可渲染Gaussians。[Terra的受限分支](https://arxiv.org/html/2510.14977v1#S3)共同生成几何与外观，让不同相机消费同一份场景；这给静态渲染提供一致参照，却不证明隐藏几何真实、环境受动作后的转移正确或无限扩展不漂移。位置扰动有助生成而可能损重建，几何指标改善也可伴图像质量退步；历史点累加、位置匹配、codec训练和渲染都计费。新旧区域身份、几何或预算失配时，保留可信capture、短区域补全与显式renderer，需要控制时另用可靠simulator和真实新观测，不能让多视图自洽替world truth签字。

<!-- source-family:SF-2025-ARXIV-2510-14977 -->

扩展的维度也可以是观察尺度，而不只增加空间区域：为每个新增zoom层append独立surfels，旧层保持不重优化，按深度/焦距调opacity，在尺度间选择可见载荷。[WonderZoom的有限分支](https://arxiv.org/html/2512.09164v1#S3)用SR、语义与编辑生成新细节，再拟合depth和邻view，不是恢复真实微结构或学得物理transition；每新层的几何/opacity优化与depth适配仍存在。局部相邻scale的alpha和为1也不保证不同颜色/几何经compositing后辐射守恒或完全无pop，应保存camera、scale bounds、生成/观测角色与每层state。八输入扩四尺度的32场景、约200人但每人多题相关的观感评价不认证几何真值；较快render不抹去更慢的新scale生成及累积驻留。全部VLM/SR/edit、depth适配/分割、辅助view、每层优化/渲染和独立跨scale几何回归都付费；纹理极zoom、连续性或预算失配时，保已见尺度、明确合成区域、原renderer/可信capture，不由无限zoom名称批准无限层恒内存、真实世界细节和实时生成。<!-- source-family:SF-2025-ARXIV-2512-09164 -->

### Object Address 与 Mutable Content 必须分离

按帧重新发现 object slot 在短视频和一次性预测中简单，但遮挡、重访和 action chunk 会让同一物体的身份随 observation
漂移。面向操作的 world state 可以为每个对象维护 persistent address，把地址与当前视觉内容、动作条件和预测 next state
分开；地址参与各层 attention 以维持引用，内容则允许随新 observation 被修订。World Model 只提出 object-level
transition，真实传感器与 controller 仍拥有状态确认和行动提交权。

例如给红杯分配地址 `C7`。挡板合上前，记录它在桌面坐标 4 处。挡板后轻推，模型估计到 5；停住，模型估计仍在 4。两条记录都指向 `C7`，却要带各自的动作、时刻和分支号。若实际执行轻推，就丢弃停住的分支；在杯子重现前，5 仍只是预测。重现后若能确认同一只杯子偏右、在 5.5，修订的是它的位置；若旁边多了一只相似杯子，先解决身份关联，不能靠复用地址消除歧义。

稳定地址提高遮挡后的可寻址性，却新增 detection/tracking 错误、slot 数量选择、identity swap 与 stale content；地址稳定
也不等于对象属性真实。验收应分离 tracking、transition、closed-loop manipulation 与感知延迟，不能用模拟视频质量替代
物理成功。现有证据来自作者模拟与机器人设置，其中 perception 仍显著慢于主干推理；对象不可稳定分割或传感器 freshness
不足时，短 horizon observation-conditioned rollout 仍是更安全的旧路径。<!-- source-family:SF-2026-ARXIV-2605-06481 -->

另一种“稳定”也可以只是当前规划上下文的共享表示基底：从参考帧抽一组 content slots，把当前、预测与 goal 都解成同索引的空间 mask，历史 transition 也按这份 slot bank 编码；预测器只提出下一 mask，规划器再比较对应 slot 的位移与 mass 变化。设目标是第 1 格上的单位质量，候选各把同样质量放在第 2 格与第 9 格。逐点绝对差求和都是 2；若必须搬回目标，路程却是 1 格与 8 格。[有限 Slot-JEPA 分支](https://arxiv.org/html/2610.28074v1)改用带 mass 增减代价的空间 transport，但槽可合并物体或拆成部件，transport cost 不成为真实物体距离或避障证明。更换 slot bank 必须重解保留帧并重建 memory mask，不能沿用旧 index；已给 goal 作为 reference 不等读取未知未来，随机 warmup 也不是零交互。分解/重建、context 采样、Sinkhorn 与全部 CEM 搜索都付费，obstacle-aware cost 还依赖可信静态区域；基底混淆、contact 缺证、refresh 或净预算失配时，保留原 patch 表示、短时 dynamics 和真实重观测，由原 controller 验收动作，不以 slot 颜色稳定或 loss 更平滑签物理状态。<!-- source-family:SF-2026-ARXIV-2610-28074 -->

地址与内容分开之后，还要问谁允许内容写入。即使每个对象已有独立 memory bank，若所有 bank 共用组平均置信度作为写门，其他对象的高分仍可能把某个低可靠性对象的当前帧写入历史。假设两只杯子的分数是 0.9 和 0.2，帧存在信号为 1，写入门槛是 0.5。按均值 0.55 一起放行，被挡住的那只也会换掉旧内容；分别判定就只写第一只。一条受限视觉跟踪分支把对象分数与 frame-presence 信号相乘，逐对象决定是否保存当前表示，而不让组平均值代替每个对象的状态判断。Bank 的隔离与写门的隔离因此是两个不同选择；后者只改变写入提议，不证明对象身份或内容真实。<!-- source-family:SF-2026-ARXIV-2601-09699 -->

这条分支仍共享 frame-presence 信号，且对象分数并未被证明校准；遮挡、误分割或错误阈值既可能污染历史，也可能错拒有效观测、漏写状态变化。验收须分开 simultaneous 与 one-by-one 的对象人口，以及错写、漏写和额外维护成本。作者在 SAM3、单张 RTX A6000 48GB 的匹配复测中只支持有限分割质量改善：PVS 缩小了同时处理与逐对象处理的差距，没有超过逐对象基线；这些结果不授物理 world state 或控制安全。阈值、bank 容量与淘汰策略尚须在目标负载验证，无法可信更新时保留逐对象处理、当前观测重建或暂停写入的退路，而非继续放大旧错误。

记忆也可以来自独立拍摄的地理参照，而不只来自自己生成的历史。把不同时刻、同一metric坐标附近的街景作为context，可训练生成器从参照读取稳定场景结构，同时从当前首帧读取天气、外观和短时对象；共同camera pose与专门的地理cross-attention承担对齐，参照时间不应伪装成当前observation。这里训练的是条件职责分工，不是对动态物理状态的完整恢复，也不意味着场景在两次拍摄之间没有改变。

[CityRAG的正式定量](https://arxiv.org/html/2604.19741v1#S3)限于预配对短轨迹，不含任意用户路径和长autoregressive闭环；长分钟重访展示与静态mask指标不能认证动态对象或精确几何。地理配准、context检索、pose、额外训练与生成均付费，冻结原文字路径的适配还可能失去新caption响应。地理误配、场景改建或瞬态条件不可信时，保留当前真实观测、短段条件生成和可靠地图/simulator校正，不让外部参考把过去状态提交成现在的事实。<!-- source-family:SF-2026-ARXIV-2604-19741 -->

持久化也可只保存生成历史，而不声称已建立真实地图。在受限静态探索中，把行动表示为同一步的线速度与角速度，用刚体变换的指数映射共同积分，再将相对变换复合到 global camera pose；这一坐标同时条件化下一观测与索引历史 latent。复访检索先按位置取候选，再按相对朝向缩小集合，拼接取得的 latent，并将其关联 pose 重对齐到当前窗口首帧后交给生成器。它不同于按最近时间保留窗口，也不同于下面推进离屏对象动态：memory保存的是过去生成结果，坐标一致不批准内容是真实 observation。<!-- source-family:SF-2026-ARXIV-2603-16871 -->

[有限游戏对照](https://arxiv.org/html/2603.16871v1)支持耦合旋转/平移与 pose 检索改善所测控制和重访指标，却不保证遮挡下可见性、动态对象或物理碰撞；伪标 pose、外部动作空间映射与训练人口也限制归因。Pose 索引、历史 latent 存储和额外 denoising 都付费，视觉平均分与复访一致性分别验收，较低每步耗时不等实时帧吞吐或互动 deadline。坐标漂移、遮挡失配、历史污染或预算不足时，保留时间窗口、短 horizon 观测条件生成，以及新观测/可靠 simulator 重置，不能把生成器自洽的几何当作动作执行权。<!-- source-family:SF-2026-ARXIV-2603-16871 -->

在平面静态探索中，还可不检索历史latent，而把校准action累计成world位置、直接平移spatial RoPE坐标，temporal坐标保持原样；再按首帧footprint区分已覆盖与新区域，给前者较早稳定的noise schedule。[受限ActionRoPE对照](https://arxiv.org/html/2610.25861v1#S3)让坐标控制与known/new生成节奏分别可验，却不等于保存真实地图：footprint不是遮挡可见性，动态对象与非平面camera也不在同一假设内。没有额外控制分支不等不用finetune，knownness通道、训练和分区调度仍计费。坐标、遮挡或复访漂移时保pose-indexed历史、短窗口与真实观测重置，不从游戏中的较低漂移授任意3D物理一致性或动作权限。
<!-- source-family:SF-2026-ARXIV-2610-25861 -->

相机控制接口正确，还须独立验生成画面的观察几何：在命令要求恒高的水平平移／原地转动中，连仍在上下文的初帧也不一定能约束新生成房间的相机高度。[EyeHeight的受限反证](https://arxiv.org/html/2611.21782v1#S3)以跨帧共同尺度重建和地面平面读取高度比，再用已知恒高渲染、其他重建器与局部floor homography交叉检查；在部分Matrix-Game转动片段，floor纹理运动近似恒高，全局重建却推断视点更高。因而命令pose、局部flow和整体场景scale应分别验收，不能由轨迹输入或画面连贯相互代证。

这仍是生成几何的代理测量：必须保地面可见/可重建人口和实际执行yaw，不能把重建器输出当真实3D。所测导航后果来自将推断pose变化重渲染到真实场景后的open-loop路径偏移，不认证闭环碰撞或物理控制安全。SANA-WM在所测设置下去早期文字guidance、平衡视点LoRA可改善高度，却存在真实/合成差和画质代价，RL代理reward改善也不等真实照片保留改善；标定、重建/分割、额外训练与完整生成回归均计费。高度、几何支持或质量不合时，保可靠camera/显式renderer、短段真实观察校正与独立controller，不把扩大context或减小guidance当普遍修复。

<!-- source-family:SF-2026-ARXIV-2611-21782 -->

保存离屏对象的最后一帧，并不等于保存它在当前时刻的状态。一个受限生成分支将观测积累的静态背景与局部动态预测分开：在已访问位置注册固定视角的 monitor，由同一生成骨干推进实体的离屏视频；新实体在一段中途被发现时，先补预测到全局时间，再将带深度的局部结果投回共同坐标，交给 observer renderer。这里补齐的是 imagined progression，不是新 observation；monitor、anchor pose、预测时间与观测来源须分别保留，不能把对自身预测的几何一致性当作真实 dynamics 验收。[LiveWorld 的受限实验](https://arxiv.org/html/2603.07145v1)仍有晚现事件失败，最多三个 monitor 的最远淘汰又限制长期覆盖；预测、检测/分割、深度、状态投影、adapter/LoRA 训练与多路生成均计费，重访画质不认证物理状态或控制安全。时间、身份或几何不可信时，保留短 horizon 观测条件生成、最后可信观测与真实 simulator/新观测校正，不将离屏预测提交为事实。<!-- source-family:SF-2026-ARXIV-2603-07145 -->

离屏推进还可与最终观察者的路径解耦：先在固定多相机 rigs 上生成同步 reference videos，按 rig 邻接图的依赖，用已更新邻居的投影逐层推进共同 world rollout；再让不同 target camera 从同一时刻的参照生成各自画面。这样可复用的是一条生成世界轨迹，而不是每个观察者都重新猜一套离屏历史。[Momentum 的受限构造](https://arxiv.org/html/2610.23423v1)每 rig 有八相机，主要评价使用四 rigs；远处 inactive rig 复制末帧并非持续模拟。使用真实 reference video 的组件测试与生成 reference 的端到端测试必须分开，后者虽改善类别集合的一致性，部分位移指标仍退步；类别 union IoU 也不认证实体身份或物理守恒。同步视频驻留、图依赖、几何重投影、两阶段训练与 observer 生成全部付费；覆盖、动态或预算不合适时，局部 monitor、短轨迹与新观测校正仍合理，不能把共享生成参照提升为真实状态。<!-- source-family:SF-2026-ARXIV-2610-23423 -->

仅把过去的 latent 保存下来，还没有说明它如何随视角与对象运动迁移。一条群结构递归分支先把当前 field of view 的表示写入 latent map，再用已知自身动作的逆变换搬运地图；外部对象则由预测的 velocity channels 分别推进，最后从更新后的地图读出下一观测。自身坐标变换与未知对象动态因此不是同一项预测误差，也不能用画面一致把二者合并验收。该构造的等变论证要求完全观测和满足相应群作用的 encoder；三维实现把 encoder 当作等变近似使用，并没有证明真实感知链精确满足它。离散速度、有限地图与确定性 readout 仍限制多模态动态和长程预测，地图状态不能提升为真实 world state 或控制安全保证。它增加地图写入、变换和训练成本；动作、视角或观测条件不可信时，保留短 horizon observation-conditioned prediction，并由新观测重新校正，而不是继续搬运错误状态。<!-- source-family:SF-2026-ARXIV-2601-01075 -->

固定预算还会迫使 memory 在“保存多少范围”与“保存多细”之间选择。累积历史 RGB/latent 容易追溯，但存储随 rollout 增长；固定六个空间与时空 feature planes 则可把新 chunk 增量写入同一张量。覆盖范围扩大时，先按新的 spatial/time bounds warp 旧 features 与 confidence，再以 confidence-weighted pooling 和 residual 融合新观测。张量尺寸保持不变，却意味着同一格点对应更大的空间或时间跨度：**constant feature storage 不等于 constant information resolution**。

该分支用 coarsening、深度/pose 误差与 warp 插值损失换有界 feature memory，且不证明几何辅助状态或整个生成器总内存恒定。复访一致性必须在更大 bounds 和多次写入后单独验收；窄场景、需要精细重访或定位不可靠时，保留完整历史/较高分辨率、分区 memory 或重建仍更合理。[固定六平面的受限实验](https://arxiv.org/html/2609.37690v1)仅支持 Wan2.2 5B、WorldScore/RealEstate10K 等作者配置的表示与写入取舍，不证明物理状态被完整保存。

<!-- source-family:SF-2026-ARXIV-2609-37690; semantic-body-binding:fixed-plane-bounds-resolution-tradeoff -->

几何 memory 的另一选择不是固定六张 feature planes，而是变长的 plane primitive pool：每个 chunk 另预测几何，按遮挡与质量删除或替换旧 plane，并在下一段 camera pose 已给定时预删将被重建的区域；再将 pool 渲染为 depth/RGB/mask 供视频生成器消费。[受限 plane memory 对照](https://arxiv.org/html/2610.23795v1)支持内部几何与持久表示的局部价值，但 pool 随场景增长，不是恒定内存，静态结构先验也不能覆盖水、植被或任意动态。简单拼接在某个深度指标还优于提出的融合，不能把全部收益独归融合模块。几何 pass、伪标、渲染、pool维护和两阶段训练全部计费；pose、plane支持或存储预算失配时，固定张量、原点云/历史或重新观测仍合理，生成几何不升级为真实世界状态。<!-- source-family:SF-2026-ARXIV-2610-23795 -->

### 视觉连贯不证明模型保存了不可见状态

传统 video predictor 可以依靠近期 frames 生成连贯画面，在不需要记住被遮挡实体、未可见变量或可逆 action effect 时这很合理。问题是 pixel loss 只监督可见输出；某个状态若暂时不出现在 token 中，更多 denoising 步数也不会自动创造对它的监督。

因而要区分两种表面上都叫“预测下一帧”的系统：

```text
append-only visual context
→ re-derive hidden arrangement from full history

mutable predictive state
→ update hidden arrangement in place
→ carry the revised state across chunks
```

第一条路径简单、与 Transformer KV 自然兼容，短 horizon 或允许回读完整历史时仍然应作为 baseline。若还要求跨 chunk 持续更新隐藏状态、而不每次重新推导整段历史，可选择显式 recurrent / fast-weight state；关键是更新规则能表达任务所需的 transition，而不是所有世界动力学都必须可逆。若依靠后续任务损失学习此前的写入规则，还需要相应的训练梯度或 credit 路径；显式 state 监督、局部训练或手写更新则不必采用同一种跨步梯度。可写 scratchpad 或外部显式状态也是表示选择，不能由受测 video backbone 的失败证明所有 Transformer 路线都不可能。持久写入引入状态初始化、更新稳定性、checkpoint/recovery 和 model revision compatibility 问题。

把隐蔽交换缩成两个位置。若 `u,v` 表示球在各位置的占据量，交换要求 `(u,v)→(v,u)`：和 `u+v` 不变，差 `u−v` 恰好变号。对单位方向 `k=(1,−1)/√2`，矩阵 `I−βkkᵀ` 沿差方向乘 `1−β`。限制 `0≤β≤1` 最多擦掉差，取 `β=2` 才在一步中实现这次反射。连续交换两次应回到原状态，擦掉信息却做不到。

[五杯藏球实验](https://arxiv.org/html/2608.30692v1)把每次交换对齐到一个视频块，训练五次交换，评估延长到三十次。受测线性递推允许负转移特征值后，才可直接表达这类更新；这不使一般不可逆环境需要负特征值。另一条成功分支把小网络权重当作跨 chunk 状态，同时更新非线性 feature map，而非只修改固定特征上的输出读口；受测的加性 scratchpad 虽改善短程，仍在更长交换链退化。[§5–6 的必要对照](https://arxiv.org/html/2608.30692v1#S5)因此支持“携带状态还须有合适写规则”，不是任意 recurrent、linear attention 或 fast weight 都成功。受控 hidden-state intervention 把渲染质量与状态追踪拆开；训练 horizon 内拟合、reward prediction 或画面逼真，仍不能代替跨 horizon 的 intervention fidelity，更不认证真实环境控制。

<!-- source-family:SF-2026-ARXIV-2608-30692 -->

只保存场景不意味着它能在不可见时继续演化。一个受限评价分支先检查两个Control前提：指定动作是否真正启动过程，观测控制是否在过程中持续完整遮挡或移出目标；两者通过后，才分别检查不可见期间的状态progress、物理plausibility与前后coherence。它把“根本没有启动或没有成功停止观测”与“已启动但隐藏期间停止/倒退/不合理”分账，却同时改变后阶段分母。只在通过Control的样本上测得的Evolution成功，不是全部任务的端到端成功率；系统比较须同时报告原任务数、Control通过数和条件/无条件指标，不能让过滤失败样本变成世界状态可靠的证据。<!-- source-family:SF-2026-ARXIV-2603-13215 -->

[StEvo的必要协议](https://arxiv.org/html/2603.13215v1)在有限视频生成模型、六类任务中分开Control与Evolution，自动specialists与少量人审支持局部评价一致性，不提供物理真值或真实闭环控制验证。同一模型的多次judge也不是独立外部证据，遮挡状态、物理合理性和二元阈值仍有误差；追加judge、条件过滤与人审均有费用。不同表的群体与分母不明确时，不合并成配对提升；需要真实状态或安全承诺时，保留受控intervention/可测环境反馈和明确abstain，不由连贯画面或后阶段高条件分数替代完整transition contract。<!-- source-family:SF-2026-ARXIV-2603-13215 -->

### Open Schema 仍需要 Promotion 与 State-lifetime Boundary

固定 schema 易验证，却会把未知世界压进预设 slots；完全自由文本能吸收新属性，却让弱线索、冲突与重复长期污染 active state。一个中间设计把 global、location、entity 与 per-agent profile 分成不同 lifetime，并让低强度观察先进入 hidden evidence tracker；只有重复支持或满足 promotion policy 后才进入对外可见的 persistent state。

每次 scene/interaction transition 还要声明哪些主体参与、哪些状态允许更新，未参与实体默认保持旧版本而非被模型顺手重写。Open schema 因而不是无结构：它把 schema discovery 与 state admission 分开，并新增 evidence threshold、promotion delay、conflict/supersession 和 tracker growth。Domain 稳定、属性有限或高风险审计优先时，固定 schema 仍更可靠；开放角色模拟需要扩展性时，promotion boundary 可以降低一次生成把猜测写成世界事实的风险。角色偏好与人物传记仍由 Agent Memory 管理，物理 transition 则需要 action-conditioned/outcome evidence，不能由文学连贯性替代。

### Foundation Evidence 只有通过 Class-calibrated Gate 才能修改 Persistent Map

标定稳定、类别闭合时，只用几何传感器更新地图最容易审计。引入基础模型可补开放词汇语义，却有两类不同的错：它可能长期高估某一类，也可能在某一帧与几何通道直接冲突。前者要按类和情境校准证据的权重，再看累积支持是否过提交门槛；后者不能靠“多次平均就会好”解决。

[事件级冲突门](https://arxiv.org/html/2606.00318v1)在同一时刻和地图位置区分三种情况：几何语义支持或无法判断时，照常走校准更新，未知不算赞成；若几何通道明确报车，语义却报行人，就标记冲突并入队，不让这次证据进入后验。窗口内新证据若支持行人，可消解争议，**不倒签旧事件**。因此应保留原观测、拒绝原因和后续修订，规划器只用已提交的地图版本。

`arXiv:2606.00318v1` §5–7 的室外 KITTI-360 和室内 ScanNet 均使用真值位姿。ScanNet 的候选类别过滤使表 2 的 IoU 在该集合上退成召回率；KITTI-360 表 4 将全景真值换成 Mask2Former，平均 IoU 从 0.522 降到 0.442。几何通道本身出错会拒绝正确语义，长尾类别、传感器不同步和校准样本不足也会推迟有效提交。新类别、新传感器或校准漂移时，保留拒判、纯几何地图或人工复核，不能据此推断开放世界与实机安全。

<!-- source-family:SF-2026-ARXIV-2606-00318 -->

feature-rich 几何地图便于重访和精细视觉 query，却复制多视图 memory。一个条件分支只把对象 label、短 description 和 world position 保存为 text state：依据 pose/depth 选择当前可见对象序列化，VLM 读新 RGB 并提出 ADD/EDIT/REMOVE，以 2D anchor 经 depth/pose 回投 3D 再形成下一 map。训练不只教检测与追加，还用每对象独立 corruption 教稀疏修订/保留，避免一个 image-wide corruption rate 诱导全改或全不改；未提及 entry 保持旧 state。

更小的持久 map 不是更完整或更快的世界状态。文本丢细粒度视觉，有限纠错仍误触正确 entry；同 A100 比较 memory 显著减少但每帧 mapping 约三倍更慢。机器人仅移动至少 0.5m 才处理新 frame 以免积压，不证明逐 frame 实时 SLO、动态长期环境或物理安全。point-in-box retrieval 与原 IoU 协议分开，不能用局部排名收益认证所有 query；需要细节/可见性不足时保留 feature/raw observation、几何 backend 或人工确认，Planner 只读已提交 revision。 [必要机制与反证](https://arxiv.org/html/2609.21400v1)。<!-- source-family:SF-2026-ARXIV-2609-21400 -->

地图的提交门槛之外，连续视觉输入还需要决定内部 memory 更新多少。可先用学习的 reset/update 门产生候选状态，再以相邻候选状态变化、当前与历史视觉差异及 attention 参与度作 test-time 调节，把候选与旧 memory 混合。第二道门是变化启发式，不是错误概率校准，也不保证无变化时严格零更新；本帧 decoder 的 point/pose 预测与最终 memory 融合有不同先后，不能把它们写成同一个 commit。

单一 memory 仍会积累漂移，因而把它连同关键帧、pose、pointmap 与 Gaussian 归入 active local submap，inactive map 保留，低重叠时另开 anchor；全局 loop alignment 再校正 submap 关系。局部融合不会自动保证全局一致，也不替代几何验证与安全 controller。作者单 RTX4090 测试和 Apartment 消融支持这组分层设计，五条真实轨迹的平均 ATE 较优却不是每条最好；精度/控制 SLO 未披露，不能据渲染或 FPS 证明真实闭环安全。几何稳定窄域仍保留简单 SLAM，启发式失准时回退 raw observation。 [必要机制与反证](https://arxiv.org/html/2609.21502v1)。<!-- source-family:SF-2026-ARXIV-2609-21502 -->

空间map的工作集还可以与持久内容分开：只把active Gaussian chunks留作当前优化，完整map放disk，另以keyframe LRU控制训练视图；loop修正后再重新分chunk并重置相关optimizer。[DiskChunGS的受限分支](https://arxiv.org/html/2511.23030v1)因此有两份工作集和几何revision时钟，不是通用LRU本身的新原理。10米chunk/21bit编码和1.5M Gaussian、400 keyframes只限某些项数，不界定所有HBM/host/disk；visible集超预算与逐frame跨load去重未闭，不补任意大场景恒内存recipe。粗网格只取同cell最新旧frame会少远view约束，loop暂停输入再训练约10秒也不是全后台无阻塞。Pose来自ORB-SLAM3，派生depth经匹配对齐而非独立真值，应绑定原观察/姿态、chunk归属、两LRU/optimizer与loop revision，分别验重访几何和最终render。局部ATE/图像及Jetson 1.13FPS的反侧保留；全部tracking/depth、disk-host-GPU复制/I/O、优化和loop重训及独立回归均费。几何、工作集或deadline失配时，保原观测、简单SLAM、较小active范围/暂停接管，不由能完成长轨迹批准无漂移、无限恒内存与物理控制SLO。
<!-- source-family:SF-2025-ARXIV-2511-23030 -->

持久地图的修订还可把‘这次看见占据’与‘这次确实看见空处’分成两份证据，而不把未返回的表面一律删除。[GEM-Occ的受限分支](https://arxiv.org/html/2607.05543v1#S4)把单视图预测几何/语义作为临时Gaussian evidence，按pose和标定映到world memory；正面证据经位置兼容与confidence权重合并，负面证据只来自所判定首个表面hit之前的可见ray段。占据支持弱而有free-ray记录时才读为free，没有这两份支持则保Unknown；被遮挡不是本轮负观察，但后续错误几何或prune仍可能损伤旧状态，不能承诺所有遮挡内容永不丢失。Confidence、log-odds累加和Gaussian响应合成都是估计接口，重复/相关视图不自动成为独立校准证据，光学歧义与pose误差也会把错误写得更确信。应共同保存原观察/时点、坐标与calibration、occupied/free来源、融合/merge/prune及query revision，分别验当前可见几何、重访与Unknown边界。有限静态室内/11类结果支持这份读写分工，未测动态物体或下游行为，局部提取FPS亦不含融合、query与submap维护。所有geometry/语义训练、ray查询、地图驻留/维护和独立空间回归均付费；可见性、定位或支持不稳时保原图/深度、更保守Unknown与显式SLAM核验，不由更一致的地图、少Gaussian或较高mIoU批准真实世界状态、无限有界记忆或安全行动。<!-- source-family:SF-2026-ARXIV-2607-05543 -->

持续到来的视图还会使不同状态处在不同求解进度：若共享网络仍由迭代编号调节，同一旧状态在下一次调用面对的更新规律就可能改变。一个受限几何分支去掉这条step条件，让同一更新映射反复读取原始图像编码，并用整态归一化保留视图间相对尺度；再以随机预迭代和状态扰动训练，使已解地图与新视图能共同继续，而不强迫所有view重走同步深度。已冻结地图可只保留一份KV供多轮query读取，流式处理中则以额外更新的变化量决定是否重新激活旧状态、联合修正并重建缓存。[Solv3R的必要消融](https://arxiv.org/html/2611.02857v1#S3)支持这种接口，却没有证明全局收敛；低重叠场景仍可稳定在错误几何，小更新只支持停止计算，不认证状态正确。这是观测条件几何估计，不是action-conditioned dynamics或真实地图commit；图像编码、活跃状态、host/KV驻留、检索、周期探测与refresh都付费，失配时保原观测、重新联合求解或显式SLAM，而不能由共享KV签发任意Transformer无损压缩与实时SLO。<!-- source-family:SF-2026-ARXIV-2611-02857 -->

### 从固定主体 Slot 到可交换的多主体通信状态

多主体控制首先取决于 observation 的归属形态。各主体各有视角时，动作天然有对应的视流；若所有主体共处一帧共享画面，纯文本动作条件可能把“谁做什么”混在一起。此时可为每个主体维护跨帧延续的 state token，让主体动作只更新对应 token，再让这些状态共同参与下一帧渲染；attention mask 固定 action-to-subject 绑定，空间位置编码帮助把状态重新定位到画面中的主体。这条路径把动作身份从模糊的画面文本移到显式、可延续的主体状态，却需要可靠的跟踪和状态更新：遮挡、主体消失、人数变化或坐标漂移时，绑定仍会失败。现有证据来自共享画面的二维多人游戏及作者消融，不证明真实环境的物理、社会因果或安全控制；各主体独立视流在 egocentric 任务中仍是更直接的旧方案。<!-- source-family:SF-2026-ARXIV-2604-02330 -->

共同画面的异构控制还须把接收者与变量含义分开：用 agent 描述对 visual queries 作软空间调制，每个 control dimension 则保自己的 schema 文字，并由同步数值调制成 KV；各 agent 读取同一未修改状态后再合并控制残差。[LiveAct 的受限对照](https://arxiv.org/html/2610.29408v1)支持这个双侧接口，不把 stream index 当物体身份、也不把同一 tensor 位置当跨任务同义。Gate 不是显式 mask，inverse-model 的 swap attribution 也不是真实执行证据；迁移到少步 causal rollout 后机器人控制仍可退。Schema/时钟、逐主体 attention、teacher/rollout 训练、KV 与完整解码均付费，单 GPU FPS 不认证互动 deadline；绑定、语义或质量不稳时保固定主体/专用 action schema、短生成段与显式 simulator，由真实 controller 验收动作，而不让联合画面取得物理与安全权限。<!-- source-family:SF-2026-ARXIV-2610-29408 -->

主体与视角都固定时，也可逐视图独立编解码、共享codec权重，把多份latent按固定顺序拼成同一网格，让joint attention读取全部视角，并将同序行动共同提供给每个位置；缺行动用专门absent token表达，而不混作零动作。[受限多人预测分支](https://arxiv.org/pdf/2607.05352v1)因此不同于可交换agent轴：更换主体顺序必须同步改view/action映射，额外视角也不是无代价的消歧。Codec还应按其上world model的可生成性选择，重建更锐利的表示反而可能更漂移；线性压缩和较低帧率不保证无信息损失。单botfamily、固定游戏与短context仍会出现无命令动作、静球自走和分数/时钟漂移，动作可恢复比值不能严格消除probe误差或认证物理因果。全部codec、两阶段训练、蒸馏、共同rollout与显示费用保留；绑定、长记忆或行动反侧未过时，保独立视流、较短预测与真实simulator，不由多视图一致、平均FPS或低重建误差批准真实控制正确。
<!-- source-family:SF-2026-ARXIV-2607-05352 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-28816:start -->
单主体 World Model 只需要一条 observation/action stream；主体数量很少且 roster 固定时，为每个主体学习 slot embedding，
再让所有主体 token 做 dense joint attention，是直接且容易实现的旧方案。主体数量扩展后，约束同时改变：learned slot
把身份绑定到固定顺序，dense cross-agent attention 的成本又随主体数近似二次增长，因而“能区分主体”和“能交换状态”
不应继续由同一个稠密结构隐式承担。

设有 `N` 个主体，各有 `m` 个 token。只数不同主体间有方向的注意力分数，密集读取要算 `N(N−1)m²` 个。若全队共用 `h` 个中转 token，一轮汇聚再广播只需 `2Nmh` 个跨边分数。例如四个主体各 16 个 token、共用 8 个中转位，分别是 3072 和 1024。这里未计主体内部、中心内部、历史读写与同步；若保真必须让 `h` 随 `N` 同比增长，线性优势也就消失了。

一种受限演进是把两项责任显式分开：每条 agent latent/action stream 保留独立 agent axis；parameter-free simplex rotary
encoding 为各主体提供不同但两两等距的相位，使身份可区分而 slot 在置换下保持对称；少量 hub tokens 再作为共享通信
状态，汇聚并广播跨主体信息，把主要 cross-agent attention 成本从二次降为线性。流式生成时，runtime 分别维护各主体
历史与共享 hub 的 KV cache，causal student 只读取已提交的历史 block：

```text
per-agent latent / action stream
+ permutation-symmetric simplex identity
→ agent-local attention + sparse hub communication
→ per-agent KV history + shared hub KV history
→ synchronized next-view rollout
```

这条路径用固定 simplex pool、hub bottleneck、teacher-to-causal-student distillation 和更复杂的 cache identity，换取可交换
主体表示与较低的跨主体通信成本。Hub 太少会压缩交互信息，主体数超过 pool、主体并非可交换、动作空间不同或共享状态
无法由少量 hub 表示时，机制需要重新设计；单主体、固定双主体或规模很小时，slot embedding 与 dense attention 仍可能更
简单。现有 exact-v1 的主量化证据来自多人虚拟环境：模型用两主体数据训练，并测试两/四主体的 video fidelity、
action controllability 与 inter-agent consistency；论文另给出把左右机械臂视作两个 agent 的定性协作示例，但没有
形成真实机器人控制的量化稳健性或 safety contract。两类证据都不证明视觉一致等于社会或物理因果，也不提供开放世界
或生产 SLO 保证。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-28816:end -->
<!-- source-family:SF-2026-ARXIV-2605-28816 -->

交互式renderer还可把本次lookahead的去噪帮助与下一次查询可继承的latent分开，而不把整个未来窗口一次性提交：先只用已提交history和当前simulator layout更新并缓存latent及scheduler timestep，再临时注入可修订的未来layout完成当前画面；下一次状态更新时丢弃接触过lookahead的latent，从缓存与新实现layout重新接续。[Reset-and-Roll的受限分支](https://arxiv.org/html/2607.06516v1#S3.SS1)改变的是跨查询继承边界，不证明生成观察已成为真实环境事实，也不能说丢弃latent便消除了已渲染history受旧forecast的全部影响。点云/模板投影另外提供状态对齐的外观与几何条件；它依赖离线logs、pose、track与simulator状态，不能把未见视角的补全升为真实观测。所测nuPlan轨迹偏离仍在训练logs/场景内，固定周车轨迹和预设ego换道不是已验反应式planner闭环，template-mask IoU也不是新轨迹真实图像ground truth；尾部FVD又有停止滚窗的协议变化。全部资产构造、投影、条件生成、重置/缓存与独立状态和下游回归均付费，帧率不代运行吞吐或SLO；状态/时钟/支持不合时，保短预测、清晰可核的causal继承与真实simulator/controller，不让低FVD或更长视频签发物理安全。<!-- source-family:SF-2026-ARXIV-2607-06516 -->

若外部模块能持续给当前几何和材质，逐帧渲染器还可把上帧图像给出的光照代理与外观表示作为当前条件，而不让生成器同时预测几何的未来。[受限递归渲染](https://arxiv.org/html/2512.16670v1#S3)先学习消费当前结构，再训练真前帧与自产前帧两种输入；用真历史的读数不能代替递归输出中的误差。应分别保存真实首帧、每步外部结构、自产图像与光照估计的身份，独立测长流漂移、暗场和前置几何缺失。几何生产、重新编码、采样解码、环境适配和真实回归均付费。环境改变或历史漂移时保真实刷新、可信渲染与明确未知，不能由多个连续画面推出自主世界状态、稳定长程或可交互时限。<!-- source-family:SF-2025-ARXIV-2512-16670 -->

通信也可以不压成共享hub，而让各主体保留独立的latent动力学与局部规划器，按声明顺序把前驱的预测状态和已规划动作交给后继，使后继的rollout以这份意图为条件；这改变了联合转移的因子化和信息依赖，不等同于每个主体并行作独立预测。Actor可以只供搜索候选，由局部rollout与critic继续选择，前驱计划仍是可错的预测，不是后继已经观察到的未来。[受限顺序规划对照](https://arxiv.org/html/2509.13095v1#S4)支持这条替代分支，但缓存旧消息只维持所定义的失联退路，不消除时效与顺序偏差，也不保证共同最优。应保存消息来源、生成时刻、horizon、规划顺序与是否缓存，分别验预测误差、协调结果和执行时限；链路数线性不使累积前驱内容的总payload线性，逐主体搜索还增加串行关键路径。各独立模型训练、全部候选rollout、通信/缓存与真实任务回归均付费，增加主体或改成只传动作后须重验同一接口。主体可交换性、消息/时钟或预算不合时，保留固定小团队的joint模型、可靠观测/通信与独立controller，不由更少环境step、单GPU均值用时或定性协作放行实机安全。

<!-- source-family:SF-2025-ARXIV-2509-13095 -->

### 从 RGB Rollout 到 Projective 4D Predictive State

纯 RGB future rollout 可以复用大规模视频 prior，但 controller 仍要从像素隐式恢复 geometry 与 motion；显式
3D simulator 则提供几何，却常依赖特定场景、视角和建模成本。面向 egocentric manipulation 的中间分支可让
同一 predictive state 联合生成 appearance、depth 与 optical flow：

```text
calibrated RGB-D observation + action context
→ shared predictive representation
→ appearance / depth / flow branches
→ geometry-motion consistency checks
→ ephemeral control feature or explicit future artifact
```

联合生成使几何与运动更可观察，不等于获得 causal、control-sufficient world state。Depth/flow 可能来自
pseudo-label，camera calibration 与遮挡误差会在三条 branch 中相关传播；视觉 reconstruction 或 held-out video
质量也不能替代 action intervention 与 real-robot outcome。显式 3D 在精确接触与可校验几何中继续成立，纯
RGB rollout 在数据规模和开放生成优先时仍更简单。

辅助几何也可在训练中拥有独立预测分支，并把其中间feature逐层投给RGB分支，而不只在输出端另接一个depth head。[受限机器人视频分支](https://arxiv.org/html/2506.23135v1)共同预测RGB与估计depth，另从离线完整视频的跟踪轨迹中选运动幅度大的点，约束其跨帧feature并提高对应位置的生成损失权重。这里几何是teacher伪目标，运动权重是训练人口选择，不是部署时已知未来或真实contact/material标签；所谓attention重权也不等内部寻址已获得物理约束。相机/跟踪错误可共同选错点，feature一致不认证真实形变，具体token/feature连接未闭时不照抄完整recipe。原消融在画质、depth与动作敏感proxy间有反向，生成视频由人判成功与真实simulator outcome也须分验。应绑定数据/相机、depth与trackproducer、选样窗口、两预测分支/投影及控制消费者；全部伪标、双分支训练、生成、policy训练/评价与人工均付费。几何或运动支持不可靠、质量/预算失配时，保留RGB-only、可信真实几何与短horizon实际反馈，不用更像真的视频或checkpoint相关性签发物理辨识、真实控制或安全。
<!-- source-family:SF-2025-ARXIV-2506-23135 -->

共享一套state与多个输出heads之外，还可把appearance与估计geometry建成两条共同去噪的状态流：同一diffusion time下分别加入noise，让RGB与XYZ分支通过双向cross-attention交换条件。这样显式保留两种表示及其相互约束，却没有取消几何teacher：若XYZ来自单目depth模型与camera反投影，两个分支的误差可能相关，联合生成不等于独立几何证据或严格物理状态恢复。<!-- source-family:SF-2026-ARXIV-2603-12639 -->

[RoboStereo的受限paired分支](https://arxiv.org/html/2603.12639v1)可以为trajectory筛选或policy adaptation提供预测，但视觉匹配和learned权重只是消费者的proxy，真实结果仍由行动后观测决定。其奖励聚合记号及joint平均表存在待澄清映射，这里不采用精确优化recipe或联合成功率headline；twin状态、teacher预处理、joint训练/生成和policy回归均计费，单frame速度也不等控制频率。geometry、camera或proxy质量失配时保留独立RGB/可信几何分支与已验证controller，不让两流互相支持代替真实证据。<!-- source-family:SF-2026-ARXIV-2603-12639 -->

显式几何也可以在生成之后修订，而不直接把某个预测head当最终场景。[一条受限RGB-DN分支](https://arxiv.org/html/2504.20995v1)共同预测颜色、深度与法线，再用法线约束局部深度、用预测视频的光流提出跨帧对应，兼顾与原深度的距离，最后物化pointcloud供独立inverse-dynamics消费者读取当前与目标状态。这个过程改善的是所用相机/表示下的内部几何一致性，不把伪depth/normal或flow升级为真实米制观测；单视可见表面也不等完整世界，文字任务条件不等任意action介入的transition合同。应保存teacher/codec、相机、区域mask、对应/正则权重和生成horizon，并分验几何、RGB、预测目标与真实动作outcome；各head相互支持仍会共享偏差。伪标、联合生成、光流/逐帧优化、几何驻留与动作模型训练/回归全部计费，有限模拟任务仍有控制反退。遮挡/尺度或consumer失配时，回到可信当前几何、原RGB/独立predictor和短horizon controller，以新observation刷新状态，不由较低重建误差签发全场景一致、完整物理辨识或真实执行安全。
<!-- source-family:SF-2025-ARXIV-2504-20995 -->

诊断时可以渲染一段未来，控制时却可能连等它出图的时间都没有。[RynnWorld-4D](https://arxiv.org/html/2607.06559v1) 的策略从一次视觉主干前向取内部预测特征，绕开逐步视频去噪；动作头仍有自己的四步求解。表 1 在 RTX 5090、FP8 下列出一次评估 1106 ms，一次提议 10 步。于是每秒只刷新约 `1/1.106≈0.90` 次视觉计划，摊到动作是 `10/1.106≈9.04` 步。文中另报 50 Hz 的缓存读取，三者不能互换；只凭这几项读数也不能断言动作缓冲永不断供。

若红杯在动作块中途滑动，读旧缓存再快也没有看到这次滑动。交给策略的预测特征要绑定原观测、相机标定、本体感觉、动作时域、模型和策略版本及刷新时间。校正靠新观测，能否继续执行交给[第26章的动作块与反馈](26-multimodal-embodied-vla.md#action-chunk)。作者指定机器人和任务的 35 次试验口径不证明开放世界泛化或安全。

geometry conditioning 还应区分“某像素能被插值出一个深度”与“该深度可靠到可以交给生成器消费”。只有单幅 RGB 与稀疏 radar/LiDAR range 时，一条[受限接口分支](https://arxiv.org/html/2602.17909v1#S2.SS2)在共同 angular domain 中，对每个 camera ray 的局部邻域做 GP depth regression；mean 提议深度，model variance 超过门槛的像素则不进入几何渲染条件，而非把稀疏点直接认证为 dense geometry。variance 依赖核、noise/local-smoothness 假设与观测支持，不自动成为真实遮挡/标定误差的 calibrated probability；原 GEN3C backbone 未变、不同稀疏 sensor 的整包对照也没有隔离 variance mask 的独立收益。camera intrinsics、sensor/time、局部半径、核与门槛应随条件 identity 保存，逐 pixel 的局部求解、渲染与生成仍付费；缺支持、深度不连续或跨sensor失准时，应保留原可信 dense depth、重观测或无该几何条件的路径。它只改 novel-view conditioning 的消费边界，不授 action-conditioned transition、物理真值或闭环控制能力。<!-- source-family:SF-2026-ARXIV-2602-17909 -->

### World Model 不必保存全部 Observation，但必须覆盖下游 Query Closure

重建整帧能保留许多细节，也可能把预算花在无关纹理上。只预测一个价值又可能太少。假设只问红杯的横坐标 `x`，在遮挡期间按 `x′=x+v, v′=v` 推进。现在读一个数够了；要回答下一时刻和以后的位置，`x` 相同而速度 `v` 相反的两只杯子就不能合并。保留 `(x,v)` 后，每次都能从这两个数得到下一对，也能读出所问位置。这样能回答指定问题、又能随动力学继续推进的最小一组预测坐标，就是这些问题的 **query closure**。若杯子始终固定，一个 `x` 就够。

要把所需方向学进表示，增加宽度不一定有用。若只监督 `x+v`，那么 `(4,1)` 和 `(5,0)` 的目标都是 5，即使多给一百个空槽，也没有要求把二者分开；再问一步，它们却会到 6 和 5。这里说的是**这一项监督给不出区分信号**，不是断言所有标量损失都学不出多维状态。

```text
downstream query family
→ required predictive-coordinate closure
→ objective dimensions that install those coordinates
→ held-out probe and intervention
→ planning outcome
```

[The Rank-One Corner v1](https://arxiv.org/html/2607.06640v1) 在已知所需维数的合成环境里，让重建和历史通路都不足以补齐这些方向。固定架构、探针和预算，单一对齐的价值目标只呈现秩一的读出；将回归目标从一维扩到四维，过线的读出方向也由一增至四。只提高一维目标的权重没有补齐，单纯扩大容量的边界另由合成校准给出。反过来，在逐帧就能观察这些方向的对照里，仅靠重建也能恢复它们。增加目标要付监督构造、冲突处理、训练和校准成本，不能把受测秩当成开放视觉世界的维数定律。线性探针能读到，也不证明控制器真的用了；还要做干预、任务消融和下游规划验收。

这项验收还要分清三个问题：训练信号能否识别某个方向、latent 能否读出它、以及哪条训练路径实际承载它。
[受控修订实验](https://arxiv.org/html/2607.06640v2#S4.SS6)中，跨帧二阶统计能识别某个参数，但普通 next-token
目标对该统计的激励很弱，受测 state 未通过冻结探针；同预算下加入直接监督能恢复读出，但默认权重并非每个
seed 都成功。这是读出与阈值的结论，不是证明 state 里没有任何相关信息。另一个[双路径对照](https://arxiv.org/html/2607.06640v2#S5)
让帧重建与时序路径在单独训练时都能承载同一参数；调换“移除哪路会多损失”的排序后，并路模型仍由帧路径
承载。移除某条路径所增加的训练损失，不能直接定位并路模型实际使用的路径；RSSM 在复用 transformer 记录序列后得到相同读出排序，
既不是独立复现，也未证明两路各自在被动训练时都能读出。若需要定位承载路径，应固定数据与预算、报告多 seed
的单路/并路与选择性干预，并分别检查训练损失、冻结读出及下游使用；这些都增加训练与测量成本。窄目标已有
经验证的充分状态时可保留原目标，不因局部未读出或阈值附近的不稳定就扩大所有 latent 或监督目标。

<!-- source-family:SF-2026-ARXIV-2607-06640; daily-trace:papers/2026/07/09/README.md -->

需要哪些预测坐标，也可以先由当前 policy 暴露，而不只从一条 transition 的下一观察决定。[一个受限的文字环境分支](https://arxiv.org/html/2606.25421v1#S4)让 policy 在当前上下文提出已有信念与未解问题，分别检索其他轨迹的真实转移，再把当前分支与检索证据交给外部模型，合成为训练期的动态解释目标；它改变了目标选择，不是部署时把问题、检索或合成答案升级为真实 state。被称为 confirmed 的信念仍可错，证据外推与合成偏差也会进入参数；同一模型生成并判断“已解答”，不能认证动力学真值。该实例只一次 probing、文字环境与有限模型，目标/轨迹池和下游训练相同也不等全部制备及生成费用匹配，分项和去掉 imitation 后仍有反退。应将信念提出、转移证据、目标构造与独立动作结果分验，计入分支执行、检索/teacher、训练和额外推理；支持域、合成质量或净预算不合时，保留 observation-prediction、原 policy 与真实反馈，不由更高目标相关性批准在线自更新、任意反事实或物理控制安全。
<!-- source-family:SF-2026-ARXIV-2606-25421 -->

面向决策的状态聚合还要分开两种误差：同一区域内用一个值近似多个state，与迫使这些state选择同一action，不是同一个损失。可在有限MDP中按这两项检查partition，再用父子Q差作为较慢的expand/collapse提案，而让值估计在另一时间尺度更新。[受限多时标构造](https://arxiv.org/html/2606.17377v1#S3)的聚合Bellman fixed-point界不自动成为原MDP中该policy的真实回报；非lumpable状态和不同后继分布仍须验收，Q差也不是真实Bellman差或逐步改进证书。保partition的warmstart仍需重置/重估value，旧区域过细或探索偏差可妨碍新任务、初期flat模型也可更快。原state支持、树/多时标统计、全部交互与独立policy回报检查均付费；聚合或动作条件不合时，回到较细/原state、可信transition与显式短规划，不从更小状态数批准任意世界模型充分性、泛化或安全。<!-- source-family:SF-2026-ARXIV-2606-17377 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-24321:start -->
以 task-specific head 分别完成深度、运动、相机或分割预测，在任务集合稳定且每个输出都有独立监督时，接口最直接、失败也最容易定位。任务开始共享同一场景状态后，这种拆分会复制编码、掩盖预测间的不一致，并让后来出现的 query 无法复用已有世界状态。一条受限演进路线把 RGB、flow 与 camera state 组织成同一 observation graph，再把各任务写成对该图的随机访问与 traversal：World Model 拥有可寻址的场景状态，query 只拥有读取路径，不再各自维护一份隐式世界。

统一状态减少重复表示，并允许新 query 复用同一物理上下文；代价是局部访问顺序、跨视图 identity 和多个输出的一致性成为新的 correctness contract。随机访问失配可能让单项指标仍然正常、联合结果却互相冲突。因而发布时需要同时检查各任务结果和 cross-query consistency；当任务很少、共享状态证据不足或 traversal 失败时，独立 task head 仍是更简单的回退。现有证据只支持论文披露的 RGB/flow/camera 表示、推理路径与实验，不证明统一 traversal 已覆盖开放世界中的任意 query。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-24321:end -->
<!-- source-family:SF-2026-ARXIV-2605-24321 -->

### Persistent World State 需要流式更新与观测校正

逐帧重新编码会重复计算并积累几何漂移。流式 point cache 可以保存可更新空间状态，让新 observation 只修正受影响区域；表示与生成器使用同一 latent domain，还可减少反复域转换。cache owner 必须定义写入、淘汰、冲突和 observation correction，生成结果不能覆盖真实观测 authority。

若要做物理规划，直接把历史压进一个自由向量很灵活，却难分辨漂移来自状态更新还是漏掉了摩擦、接触和控制。[HaM-World 式 (3)](https://arxiv.org/html/2605.05951v1) 把表示分成位置—动量样的 `(q,p)` 和其余上下文；选择性记忆把当前状态、动作和旧记忆汇成历史条件，送进同一套转移，供价值、奖励和 CEM 展开共用，并不另算一条可信轨迹。

为何是软约束？设学得的标量能量为 `H(q,p)`。只看它给出的更新方向 `(∂H/∂p,−∂H/∂q)`，与能量梯度点乘，两项正好抵消。它只消去沿该方向的一阶能量变化；有限步长仍有误差，真实推力和摩擦更会改变能量。因此模型在这对坐标上混合能量方向与数据驱动增量，再向动量加入显式控制项，上下文另行更新。混合权重为零时仍可用网络增量和控制，接近一时才更像受控的哈密顿更新。结构可能缓和长程漂移，也可能把错误先验带进搜索。作者四项 DeepMind Control Suite 任务、分布外扰动与 CEM 对照不证明真实能量已被识别；记忆失配或误差越界时，缩短预测，回看近期历史和真实回放，以新观测校正。

<!-- source-family:SF-2026-ARXIV-2605-05951 -->

持久状态提高长序列一致性，也会累积错误和占用内存；scene change、定位失败或 cache confidence 越界时，应重建或回退短窗口。作者场景中的生成指标不证明它已学习真实因果动力学。

场景生成还要满足下游 policy 的输入形状，而不只生成一张合理快照。若 reactive policy 消费短运动历史，可让每个 agent 的静态状态另带 body-frame motion code，由门控融合进入场景 VAE；初始化时再把生成的 code 展开为短 pseudo-history 填入 policy context。这改变的是模拟器的冷启动接口，不是恢复真实过去。[受限向量场景分支](https://arxiv.org/html/2603.17652v1)还在接近 tile 边界时保留已有 graph latent，只采样 frontier，再解码、拼接供 ego planner 与 NPC 推进；已有生成场景与新补齐都仍是 simulator state，不能因作为下一轮条件而获得真实 observation authority。<!-- source-family:SF-2026-ARXIV-2603-17652 -->

这个分支把历史资格、场景结构和行为可行性分开验收：运动门控与关系 attention 是学习路径，latent clamping 不保证所有解码几何严格不变，有限 kinematic logit penalty 与连续 residual 也不是硬物理 gate。原系统另有去重、碰撞/offroad过滤，中心线表示遗漏部分道路约束；少步生成仍有质量退步，长 horizon 碰撞和违规未归零。Tile 计时只覆盖采样与一次 decode，不含加载、可选过滤和整个控制闭环，VAE、JVP训练、CFG、NPC与状态拼接均付费。初始化、seam或行为支持失配时，保留记录历史、可信日志/显式 simulator、较短 rollout和独立可行性检查；sandbox里的局部迁移不能签发真实车辆安全或fresh-control deadline。<!-- source-family:SF-2026-ARXIV-2603-17652 -->

大量场景只改变同一场景图拓扑下的实例参数时，可批量共享计算布局；不过吞吐应把候选生成、有效性筛查和环境初始化分开。[受限批量场景对照](https://arxiv.org/html/2512.16896v1#S5)呈现的是在限定场景和显存下的吞吐与有效比例，重复使用的结构和热启动不等首次初始化，也不能把大量不合格候选计成可用样本。几何更复杂时需独立检查哪些结构还能共用、峰值存储及每个实例的筛查与挂接。生成、筛查、估算、放弃样本和真实回归都计费；支持或预算不合时保更小批量、逐实例验证及已知参考，不由合成场景数批准真实可达性和安全。<!-- source-family:SF-2025-ARXIV-2512-16896 -->

训练反馈也可以来自 recoverability，而非真实未来的逐帧标签：从 GT prompt 产生 stop-gradient forward rollout，再将其作为逆序、加噪的 context，监督模型恢复已知 GT prompt，并逐步增加自产生 rollout 的比例。Known future conditions 只存在于离线训练接口，不给 live 推演提供未来信息；噪声用于削弱从较清晰邻帧抄回的捷径，而不是认证物理逆操作。Cycle recovery 是训练信号，不构成 formal 累积误差界或真实动力学保证。[受限视频对照](https://arxiv.org/html/2602.03747v1)包含额外 post-training 预算，长 horizon 的质量退化也未消失，不能由同架构/推理程序宣称同总预算或无限稳定。不可回收的变化、分布偏移或长程回归时，应保留真实 transition 监督、短 rollout 与 observation 校正。<!-- source-family:SF-2026-ARXIV-2602-03747 -->

<a id="world-state-的可编辑性与表示防坍塌"></a>

### World state 的可编辑性与假设隔离

只保存下一帧或一段 latent trajectory，适合一次性预测，却无法承载长期规划中的假设、外部修正与撤销。进入可交互场景后，world state 需要把 geometry、free space、hypothetical insertion 和 observation-backed correction 分成 typed fields；Agent 只能通过有 schema、版本和回滚边界的 spatial tools 读写。这样 hypothetical state 不会静默覆盖观测事实，代价是状态合并、冲突检测与工具延迟。纯视频生成在只需视觉连续性时仍更简单，真实行动提交仍由第 26 章的 controller 和 safety envelope 拥有。[受限证据：arXiv:2605.09218v1]

可回访的视觉状态还要给缓存查询限定版本：回到同一视点时，先匹配场景修订、视图、相机和渲染配置，再核图像与状态哈希；否则，旧图完全可能自洽却已过时。[受限的全景实现](https://arxiv.org/src/2611.24193v1)只在候选通过安装检查后写下一修订，同时硬性保留局部编辑范围外的像素；生成的视频只是呈现，不能写回。这能验指定版本的视图与界外不变，不能验界内是否完成请求，也不代表跨相机中心的物理一致。复用、注册与生成各有成本；版本不符或编辑支持不足时，保旧修订、重新渲染或明确未知，不拿看起来正确的帧替代状态。

<!-- source-family:SF-2026-ARXIV-2611-24193 -->

可编辑的world state还可以只承载任务所需的运动学假设，而不重建全场景动力学：[受限的model-construction分支](https://arxiv.org/html/2611.00513v1#S4)让VLM提出实体、关节类型与待检机制，metric轴线/尺寸由深度测量提供，独立planner联合选择接触和可跟随的全身路径，再以对象或effect-region的新观测修正假设，不能用夹爪走到目标代对象已完成动作。显式草图让语言语义、测量和求解分责，却不是最小充分模型的全局证明或校准Bayes belief；有限单刚性关节simulation、手写接触策略和真实传感噪声边界仍在，较少VLM调用也可能比简单coding agent更慢。主动取景、测量/overlay检查、全部规划与失败重启和真实闭环回归都计费，关节/接触支持或观测不可靠时，保原技能、可靠几何planner与独立controller/人工接管，不由自检通过、模拟成功率或更少tokens签发物理安全。

<!-- source-family:SF-2026-ARXIV-2605-09218 -->
<!-- source-family:SF-2026-ARXIV-2611-00513 -->

## Memory 架构为何从静态 cache 演进

短视频可缓存最近 frames 或 KV；视角反复切换、物体离开画面再返回时，单一短窗口会遗忘状态。静态 memory bank 可以保存过去 features，但动态场景需要回答：物体在记忆期间是否移动、遮挡或被操作？

沿着“要回答哪种重访问题”可以排出几种记忆需求，后者不必替换前者：

```text
recent-frame cache
→ view-indexed memory
→ static/dynamic separated memory
→ transition-aware persistent belief
```

例如把相对稳定的 scene structure 与短期 motion state 分开，可以减少反复重建；代价是错误分类、stale state 和跨视角 identity association。WorldKV 一类工作把长期状态压力暴露到 KV/memory tier，但 cache placement 不能替代 world-state semantics。

比较视觉记忆时，应先把“历史怎样编码”与“生成器怎样读取”拆成两轴：显式cache、在线更新的权重或递归state可承载不同压缩，再分别以prepend、加法、cross-attention、AdaNorm或LoRA注入当前生成器。[On Memory的受限对照](https://arxiv.org/html/2512.06983v1)让这两项设计不再捆成一个memory名称；更好的latent误差、像素MSE与SSIM却可能指向不同配置，不能从一项分数选通用最优。测试记忆先读过query序列再重建，不是对未见未来动力学的证明；MemoryMaze两房间、冻结视觉编码与另训decoder也限定了状态支持。所有历史编码、在线更新/递归、各注入路径及decoder训练均付费，固定state不等无限场景容量；长程保持、读出或净预算失配时，保显式view bank、较短可信context与真实重观测，不由回忆画面或loop-closure局部分数批准action-conditioned物理预测与控制安全。
<!-- source-family:SF-2025-ARXIV-2512-06983 -->

可重复查询的场景状态也不必保存全部 view tokens。一个受限表示分支在每个视图内保留局部 attention，再用全局 test-time training 将跨视图 key–value 关联压入可更新的 fast-weight MLP；目标相机的 ray tokens 读取同一函数，分别输出颜色或几何，流式输入则以当前视图继续更新。全局聚合从逐 view 两两交互转向参数化状态，代价是固定容量、更新稳定性与压缩损失；它不是原始 observation 的可逆存档。

这里的 fast weights 属于 observation-derived scene estimate，不属于训练好的 transition parameters，也不能把查询结果当成已观测事实。[ZipMap v1 §3、§4.3](https://arxiv.org/html/2603.04385v1) 的逐 token 学习率、归一化及有限重建消融支持这种可查询隐式表示；未被视图覆盖的物体仍可能缺失，静态场景的新视角重建不证明 action-conditioned dynamics、开放世界正确性或控制安全。细节保真、跨 query 一致性或流式更新不稳时，显式 view bank、几何表示或混合读取仍合理；后续的动态场景压力不能由线性成本声明消除。<!-- source-family:SF-2026-ARXIV-2603-04385 -->

固定容量也可以服务于生成记忆，而不直接成为可查询的几何场。当压缩slots不再逐一对应历史frame/patch时，强行与teacher特征逐slot对齐会重新引入任意位置对应；另一分支保留历史camera作为训练查询，从同一memory读出该视图的patch特征，再与冻结几何teacher的输出比较。[受限的camera-query监督](https://arxiv.org/html/2606.02436v1#S3)将这个辅助head与memory encoder、生成器联合训练，推理只保留条件memory与encoder，不再运行辅助head/teacher。它改变的是记忆被要求保留哪些可读方向，而不是把teacher估计变成真实地图、可逆历史或已验证transition。

固定输出slots仍不等历史维护常数：编码前的候选筛选、pose/time kernel、原件存储和读取都需付费，有限预算的相关性代理也不证明真实可见性或最优保留。局部对照中直接约束memory优于只约束generator，但camera误差仍有反退，更强attention压缩会损质量；相对DiT很小的encoder计时不含完整训练、筛选和回归。应分别验memory读出、生成质量与实际运行预算；teacher/相机、场景或长程保持失配时，保显式view/geometry bank、较短可信context与新观测校正，不由几何一致分数批准无限无漂移、真实状态或物理行动。<!-- source-family:SF-2026-ARXIV-2606-02436 -->

生成器所需的历史还可保留两种不同形态，而不把所有旧帧拼成当前时间轴。[RynnUnify的窄视觉条件分支](https://arxiv.org/pdf/2610.32965v1)将初始及历史场景帧分别编码成稀疏reference groups，另将上一片段尾部作为main video内的连续prefix；前者提示外观与布局，后者提示近期运动，shared boundary只计一次，操作duration不含旧prefix。部署用13帧尾部，太短则退回final-frame I2V但保场景参照；固定条件不受预测loss，不能因此把历史或生成端点认证为真实新观测。训练时可用一次准备、不会随参数刷新的generated cache替换历史及对应端点，仍保初始真实anchor和当前GT continuation目标；这暴露有限预测误差，不是在线无漂移保证。长程评价同时改fine-tuning、memory、self-forcing和duration，不能把总体收益唯一归稀疏记忆；视觉质量仍可下降，另一个组合系统的总体规划分数也更高。评价由taskspec、模型审阅与人类校准支持，稀疏帧未见contact应留证据缺口，未展示中间过程不认证物理可行，更不能把视觉planning分数换成实机成功。全部独立帧/VAE与prefix编码、cache制备、逐步reasoner和denoising、评审/回归均计费。几何、身份、历史支持或时限失配时保较短可信context、原显式view bank与真实重观测，不让更连贯的想象接管环境事实和controller执行权。
<!-- source-family:SF-2026-ARXIV-2610-32965 -->

固定容量场景状态还可按消费者拆分，而不让 pose 与 geometry 争用完全相同的更新接口：camera tracking 从 fast-weight MLP 读取 prior，经当前 decoder 得到 posterior pose，再在线更新二者的对齐；geometry mapping 则保留显式 tokens，把当前候选与历史状态门控融合。它用可更新参数承载相机关联、用显式状态承载几何，增加不同状态的同步与更新责任；posterior 是模型估计而非新 sensor 真值，geometry gate 也不证明历史一定保留。<!-- source-family:SF-2026-ARXIV-2604-07279 -->

[Mem3R 的有限重建对照](https://arxiv.org/html/2604.07279v1#S3)支持这一双记忆分工，却只在有限视图与长度检验漂移/重建，部分质量切片仍不占优；经 Sim(3) 对齐的轨迹误差不能认证原始 metric 坐标。Encoder 预训练、两个状态、TTT 梯度与逐帧融合都计费，效率与质量使用的硬件操作点也须分开。Pose prior 失准、geometry gate 遗忘、长序列或净成本回归时，保留原统一状态、显式 view/geometry bank 与重新锚定；这些 observation-derived 状态不获得 action-conditioned dynamics、真实 transition 或控制安全资格。

流式重建还可以把每个相机的全局pose回归改为相机对之间的相对边，再由独立聚合器晚绑定共同坐标：共享head分别预测relative rotation/translation及各自置信度，只与有界active keyframe bank中的参考配对，复合参考的已估pose后分量加权融合。这使局部观测约束与全局轨迹估计分责，不是取消global frame：首帧仍固定原点，learned confidence也不是校准可靠性。[R³的有限对照](https://arxiv.org/html/2605.26519v1)同时改变target与loss，部分ATE反退；novelty/staleness/culling只控制保留人口，post-hoc拒绝须先跑backbone再移除KV，并非免计算的输入过滤。长流仍会漂移，reset与bridge需重新前向，metric-depth单一scale也不消除几何误差。训练、bank/边预测、融合、拒绝及重启全计费；跨域失准或历史支持不足时，保留原view bank、显式SLAM/重锚定与真实观察，不把更稳定的轨迹授为完整地图、action-conditioned dynamics或控制安全。<!-- source-family:SF-2026-ARXIV-2605-26519 -->

静态场景的查询也可以从相机ray读出转向实体粒度和关系条件。一个受限分支在已有Gaussian重建上保存对象—部件的嵌套分组，把跨视图语义聚合到共同cluster身份，再用关系标签或外部监督预训练的图网络给边产生谓词表示。文本查询可沿层级选择对象或细部；关系查询则共同消费subject、object与边谓词，跨对象的细部关系仍被汇到父对象。这是可寻址场景估计与检索条件，不是新增真实观测、因果transition或任意细部完整关系图。<!-- source-family:SF-2026-ARXIV-2603-17605 -->

这条[有限静态关系读出](https://arxiv.org/html/2603.17605v1)把重建、分组、跨视图语义与关系消费分开，但相似度筛选和模型关系仍可能错；低渲染贡献或高语义一致性不认证几何正确。真实对象对齐后在封闭标签域读出的评价，与开放实体/关系query须分验；更多剪枝或更强筛选可损伤细部，部分原类别指标也退步。场景重建、语义encoder/分割、图预训练或模型标注、层级与边存储和查询全部付费，不把省去逐场景语义训练称为零训练或完整显存收益。动态对象、层级错配或关系证据不足时，保留原view/geometry查询、真实局部监督与新观测校正，不让静态语义图取得事实状态或动作权限。

任务尚未确定时，还可把对象成形本身延后，而不在mapping时永久固定全部实例与粒度。先保存keyframes及其semantic embeddings，收到query后选择视图、分割并按对应depth/pose回投成对象，再将point cloud与bounding box存入object cache；后续同类查询可先读cache，未命中再回视觉memory。[FOUND-IT v1 §III–V的受限接口](https://arxiv.org/html/2605.25371v1)由此把原始视图支持、query-time对象提案和缓存产物分开，区别于只在预成形对象—部件树中换一个读取层级；query相关region也不必预先承诺全局唯一partition。但缓存和semantic匹配不是新观测，未取回不证明对象不存在，几何mapping失败会连带场景图，原文亦未处理动态对象；GTdepth/pose定量与真实foundation mapping演示须分开。视图/深度存储、encoder、检索、分割、回投和缓存更新全计费；任务、几何或状态陈旧时，应回原视图/可靠map重新形成对象，保留新观测和真实可达性检查，不由一次快速object query签发动态世界、实时SLO或控制安全。<!-- source-family:SF-2026-ARXIV-2605-25371 -->

动态场景还需把“当前分割到一个对象”与“它是否延续过去那个实例”分成两步，而不将每帧mask直接追加为独立事实。可先把视觉patch、mask和估计几何关联到当前实例，再以类别/位置范围与时间约束做跨帧匹配，把相机、实例和时间关系保存在分层图中，局部滑窗只优化当前受影响子图。[受限4D场景图分支](https://arxiv.org/html/2512.16461v1)增加了可查询的时空支持，不是取消SLAM/标定/同步，也不使Hungarian匹配、SAMmask或估计depth成为独立世界真值；错误关联会把后续观察合到错identity。应保存原frame/时间、相机/坐标、mask与几何producer、关联阈值和图revision，再分别验实例存在、关联、语义兼容及查询任务。图较紧凑仍可漏对象，部分分割/存在类指标弱于替代，H100约1.1FPS与随对象增长的context不认证实时长程或恒内存。全部分割/encoder、pose/depth、匹配与图/窗口维护、语言查询和独立动态场景回归均计费；关联、可见性或预算失配时，保原视图/Unknown、显式几何核验与重新建图，planner只消费已核revision，不由可读4D图批准真实transition或物理控制安全。<!-- source-family:SF-2025-ARXIV-2512-16461 -->

物体暂时离开观测时，另一个仍可见的刚性物体可以提供待验证的变换提案，而不是直接用上一份位置冻结。[受限离线重建](https://arxiv.org/html/2512.16564v1#S2)利用历史空间关系与运动近似提出这种关联；同速不证明接触和因果，同场景若只在遮挡前或后才看到其中一方，还须明确使用了哪一段信息。分开保存自有可见帧、推测依附关系、遮挡长度和它所依赖的尺度对齐；与真值共同对齐后的点集接近不等真实尺度或逐步预测。分割、位姿、全序列处理与真实复验均付费，证据缺失时保未知、最后可信观察或有条件的多个候选，不用补全轨迹批准环境认知或实际行动。<!-- source-family:SF-2025-ARXIV-2512-16564 -->

比较两次外观时，不应把视点改变先登记为对象状态改变。可先在共同可见区估计几何对齐，再以对象范围的几何和外观读数提出变化，并保留对齐失败与无共见的情况。[受限变化对照](https://arxiv.org/html/2512.16908v1#S4)中，对齐有价值，单用几何特征仍不够；相同物体交换位置、昏暗低纹理和遮挡都可能给同一读数。应用时要分配准误差、候选变化与独立标签；按点落入标注框计的命中不能替真实对象召回。分割、对齐、全部视图和可信重观测都计费，无法解混时保原视图及不确定，不从变化热图更新有事实资格的世界状态。<!-- source-family:SF-2025-ARXIV-2512-16908 -->

历史检索的资格确定后，存储位置仍可独立改变可运行的时长。若每个视频 chunk 的去噪足够长，且相机控制能提前提出下一 chunk 的访问集合，总历史容量可能先于传输带宽成为瓶颈；此时可保留量化 KV 而不反复重算，在 GPU、主存和磁盘间分层，并把预取藏在上一 chunk 的计算窗口内。[一条受限实现](https://arxiv.org/html/2610.35529v1#S3)用外推 pose 预取，未命中时沿用上一检索集合而不等待：它交换的是新鲜记忆与等待，不是消除了预测错误。假设上段还有 80 ms 计算，换入正确历史要 110 ms，即便完美重叠仍差 30 ms。若沿用旧集合，存储等待可记成零，但这轮已经换了输入；要同时报命中率和未命中时的重访质量。下一动作未知、急转或重访会使外推失准，旧集合只提供有损退路；量化、反量化、后台写回和持续增长的磁盘历史都仍有成本。模型的位置编码上限也须另验，搬到磁盘不会自动扩大可用 horizon。原单机计时的零 KV 等待不含反量化或写回，带宽或预取失配时长尾也可能劣于按需换入；长间隔画质仍有损失，持续生成也未达到实时。访问支持、质量或全链预算不合时，应缩短保留窗口、等候正确记忆或回到原重算路径，不把固定主存与零 storage stall 当作长期世界一致性或控制时限证书。<!-- source-family:SF-2026-ARXIV-2610-35529 -->

只按时间近邻取 history，在相机小幅往返时合理；长程转向后，最近的画面却可能没有目标视野，按整段累计重叠排序又容易偏向反复出现的中间视角。一条静态场景分支为每个待生成 frame 分别选择历史 camera 的视野重叠，再将不连续 reference 单独编码、压缩空间而保留各帧身份。Memory 每段写回生成画面，因此检索资格绑定 frame、pose、目标轨迹与生成 revision；frustum overlap 只是几何代理，不是遮挡后真可见性或新的环境观测。<!-- source-family:SF-2026-ARXIV-2603-26193 -->

[MemCam 的受限重访对照](https://arxiv.org/html/2603.26193v1)中，小转向的 Recent 与逐目标检索接近，长转向时随机旧帧甚至优于仅最近历史，说明时间新鲜度不能独占覆盖资格。空间压缩降低条件 attention 费用，却可损伤细节，更多 reference 也不是免费；未来相机轨迹、pose 误差、动态对象及自生成错误会继续限制适用域。逐目标选择、VAE、压缩和回流都计费，秒/帧测量不授实时控制；覆盖或质量失配时保留短期干净 history、未压缩条件、motion-aware 检索与真实观测校正，不能由重访图像一致签发物理状态或行动安全。<!-- source-family:SF-2026-ARXIV-2603-26193 -->

历史选择还可以从每帧独立重叠分数，转成目标像素的互补覆盖：用深度与相机pose把候选投到目标view，先扣掉近期context和已选记忆覆盖的区域，再贪心取剩余增量，局部滑窗只缓存深度而不维护全局几何。例如只能取两帧，甲、乙都覆盖目标左侧同样的 60%，丙只覆盖右侧剩下的 40%。独立排序取甲乙，合起来仍是 60%；选过甲后按增量选丙才覆盖全部。这只是投影覆盖，深度错时尤其不能当成真可见性。细粒度证据本身并不保证更好：有限对照中，depth配独立排序反而退步，配residual选择才改善；强图像退化也会输给粗FoV。它新增geometry估计、warp、memory驻留和选择费用，且未修复生成器本身的漂移，不授真实状态、行动安全或普遍加速。深度、pose或重访质量失配时，保留原FoV/近期可信history与真实观测校正，不让覆盖代理接管事实。 [联合机制与反侧](https://arxiv.org/html/2606.02479v1#S4) <!-- source-family:SF-2026-ARXIV-2606-02479 -->

没有可靠相机或深度先验时，也可直接用自产latent的内容找回非近邻历史，但“能重建画面”不等于“适合挑选互补历史”。一个[受限视频检索分支](https://arxiv.org/html/2606.02553v1)固定生成器，为完成的latent另训紧凑key，令局部时间窗中过高的相似度受罚，同时保重建与二阶平滑，避免top-k都落在近期冗余或因key抖动频繁换集；长程重现不被一律推开。上一已完成latent提出query，key只负责选索引，生成器实际读取对应context；固定attention预算内，非局部条目会占掉部分近期槽位，而不是免费增加历史。

这条分支改善的是读取几何，不恢复已丢失的真实状态，也不能保证漂移query取回正确内容。局部反冗余单项仍有画质指标退步，完整组合在受测共享latent坐标的模型上改善，不等跨codec或每指标支配；更多非局部读取还会减少局部连续性支持。自产key/context历史继续增长，离线造数、encoder训练、每块编码/搜索和真实context读取都付费。短序列、检索质量或净预算不合时，原sink/近期窗口、显式关键帧与可信观测刷新仍合理，不能以较低检索毫秒数签发常数总内存、长期无漂移或物理行动安全。<!-- source-family:SF-2026-ARXIV-2606-02553 -->

离屏记忆除了需要推进状态，还必须选择取回哪些历史线索。只按相机视野重叠取 reference，在静态场景合理；对象独立移动时，相同视野可能包含过时位置，不同视野却可能仍包含有用 motion cue。一个受限分支先用时空卷积把历史 latents 变成覆盖多帧的 memory tokens，再将当前 denoising query 汇到同一空间分辨率，按 query–key 关联选择历史时间切片；同时强制保留当前目标的近邻时间窗，以免长程检索破坏局部生成稳定性。这是 motion-aware 的生成条件选择，不是给模型新增一份真实的离屏观测，也不同于显式位置/速度推进。

该选择以 tokenizer、affinity 计算和 top-k 信息损失换取较少冗余上下文；检索关联不保证 identity、轨迹或内容真实。[合成 exit/reentry 测试](https://arxiv.org/html/2603.25716v1)中的时间卷积与 QK/FOV 对照支持局部有效性，但 YOLO/CLIP 的主体相似度仍只是视觉代理，zero-shot 商业模型对照也不匹配训练预算。三及以上主体与严重遮挡会退化，未来相机轨迹条件、固定 context/retrieval 长度限制外推；复杂交互或检索失配时仍需完整/短期可信历史、显式 tracker 或真实观测重新校正，不将一致画面授权成物理 world state 或控制安全。

<!-- source-family:SF-2026-ARXIV-2603-25716 -->

几何还可以只作有资格的历史路由先验，而非硬可见性证书：先判断深度与覆盖可靠性，再在有效位置用overlap软重权各层自己的关联；没有可靠几何处保留model-only路由与近邻保障。[Velox 的有限实现](https://arxiv.org/html/2610.22311v1)把同一KV block坐标交给几何、路由和indexed sparse kernel，减少真正执行的attention tiles；几何异步落后、动态物体与disocclusion仍会失配。历史KV、pooled importance及route构建并未消失，不能从局部tile减少推出常数总内存或总工作。重建、校准、旧状态驻留与路由均付费，denoise计时也不含完整交互；新鲜度或质量回归时放宽预算，回原model/dense history或真实观测校正，不由相机overlap批准行动安全。
<!-- source-family:SF-2026-ARXIV-2610-22311 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-18813:start -->
当单一 backbone 既要保存近邻运动，又要承载跨 episode 的长期经验和空间结构时，所有历史都挤进同一种 state，短期细节、长期可塑性与位置一致性会彼此干扰。一个条件分支把它拆成短期、episodic long-term 与 spatial long-term memory expert：外部状态仍拥有观测事实，长期 expert 只把经验压入可修订的参数状态，sampling 时再用 contrastive product-of-experts 合并各自 proposal。这样改变的是记忆的责任分配，不是把权重宣称为事实数据库。

为什么不能把各自最常生成的东西直接相乘？它们可能都偏爱常见背景，哪怕这段历史根本不支持。[对比组合式 (3)](https://arxiv.org/html/2605.18813v1) 用每路在给定记忆时的密度 `p` 和不读这份记忆的基线 `b`，先构造 `p·(p/b)^(α−1)`，`α>1`，再合并各路。在 `b>0` 处，若看过记忆也没改变判断，额外倍数就是 1；若相对基线上升，才额外放大。这不是把共同偏差全消掉。文中只在共用且支撑不交的核等条件下说明能换模式权重而不收窄各核，不能据此假定实际视频分布满足。

多 expert 可以抑制彼此的 spurious mode，却也可能压低有效的次要模式；test-time tuning 还引入版本、成本、遗忘和 freshness 风险。各 expert 不一致、组合系数失配或长期状态无法追溯时，应回退有界 history bank、短窗口重算或单一路径。现有证据只覆盖论文给出的 Memory-Maze、RECON、RealEstate10K、DMLab、Minecraft 与 Memory-Cards，不能证明这种权重记忆跨环境长期稳定或满足生产延迟。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-18813:end -->

检索到的长期记忆还必须与近期 history 一起面对训练和部署的分布差异。训练中直接读取干净历史帧、部署却读取模型自己的 rollout，会让模型在 memory 存在时仍积累误差。一条条件分支把近期 history、检索 memory 和当前 noisy latent 联合 attention，并在训练时分别扰动两类上下文；distillation 从干净单段初始化转向多段 student 自生成，把生成结果写回 memory pool，再按下一段相机视野检索。这改变的是上下文来源和训练闭环，不是给检索库增加一份静态索引。

相机视野重叠和位置编码只约束被选上下文，不保证其中内容真实；更长 rollout 还会扩大错误状态被重新取回的风险。代价包括多段训练、memory 检索/压缩、几何近似和错误反馈，干净固定 context 在短 horizon 仍是较容易控制的基线。[Matrix-Game 3.0 的受限证据](https://arxiv.org/html/2604.08995v1)主要以视角重访展示一致性，尚未把每个组件的质量收益充分分离，也不证明可执行物理状态或全硬件实时控制。<!-- source-family:SF-2026-ARXIV-2604-08995 -->

检索单位也可能不是一帧，而是带 camera 序列的整段视频：顺次 multi-in/single-out 重绘视角时，按相同 frame 的两组 near/far frustum 采点，平均两个方向的包含比例，再跨帧求均值，以此取 top-k 整视频。camera-marked temporal concatenate 将这些记录交给生成器；[PlenopticDreamer 的受限算子](https://arxiv.org/html/2601.05239v1)测的是几何重叠代理，不是遮挡后的真实可见性。它与下面空间 packing 是不同布局选择，已有训练扰动/生成回流机制也不能替代整视频的检索身份。<!-- source-family:SF-2026-ARXIV-2601-05239 -->

context 扩大并不单调改善：超过 6 的同步视角可退步，Basic translation 也有 .54 对 .52 的反侧。Alg2 在填 source 时增加 m、再替换前 m 条会删除额外记录，`k=1` 还可能不推进，不能把伪码宣传当成任意容量下无损融合或终止保证。32 H100、context parallelism8 的训练和 Agibot 5 天配置限定结果，后者未采用第二 self-conditioning 阶段；检索、attention、缓存及串行视角生成都计费。工程采用须另建有界、可终止的检索实现并验身份/质量；检索失配或容量不足时，保留短段干净 view/context，不从多视角一致性授 action transition 或物理 3D 真值。

### 无序 Reference 不应伪装成连续时间历史

近期 history 按时间排列，对近邻运动预测合理；按相机视野取回的长期 reference 却可能来自无连续关系的位置或时刻，直接沿时间轴串入会把空间相关性伪装成连续演进。一条多视角生成分支让 global geometry guidance 与细节 reference 分责：全局点云提供几何先验，检索 RGB/camera 视图与 target 统一坐标身份、继承 target temporal index，再沿空间布局拼接。生成后更新视图 bank，并按有限 FoV 选择下一段 reference；表示 owner 负责对齐与可用性，不因此把生成图像升级为真实观测。

`arXiv:2604.14268v1` 的 HYWorld2/WorldStereo 用受限布局对照支持此分工，不证明所有 temporal concat 都错误；FFN、augmentation 与 batch 等变化也未全部单变量分离，distillation ATE .041→.072 有退步。点云/depth 误差、stale camera/reference 与生成记忆回流会继续传播错误，过强 guidance 或错误布局都可能损伤细节。几何失配、历史不可追溯或检索无可靠重叠时，丢弃 reference、重建 geometry 或退回短期干净 context 仍成立；该证据只支持多视角生成与3D composition一致性，不支持 action-conditioned 物理真值或控制安全。既有训练扰动负责 train/rollout gap，这里的 packing 负责空间/时间身份，两者不能互相替代。

<!-- source-family:SF-2026-ARXIV-2604-14268 -->

几何与细节reference还可使用不同载荷：将static pointcloud按目标camera投成含空洞的SceneVideo供ControlNet读取，另按空间重叠选历史image reference，让后者补外观而非伪装连续时间。[Spatia的受限分支](https://arxiv.org/html/2512.15716v1)中，zero-filled区域不是新观测，生成后重估/回写几何仍会固化错误；静态过滤也不提供完整动态状态。应保存camera/点图、动静mask与reference来源，训练可读未来参考、部署只读历史的支持差须分验。原检索Alg1的break/周期语义未闭，不补完整recipe；更多clip或粗voxel仍可损质量。全部重建/过滤、projection/render、检索与多encoder/control采样和独立回访回归均付费；几何、历史或预算不合时保原capture、短段观测条件与可信重建，不由双memory、高matchproxy或续写展示批准无限一致、真实动力学和安全。
<!-- source-family:SF-2025-ARXIV-2512-15716 -->

系统“取回了 memory”也不证明输出使用了其中的内容。一个因果审计应保持其余 pipeline 不变，分别替换为 matched、mismatched 与 identity-free memory：若任意内容都能带来相似增益，作用更可能是 representation repair，而非 factual 或 spatial recall。该测试只定位依赖性，不证明被读取内容真实；但它能阻止把 memory component 的存在直接写成内容使用证据。

<!-- source-family:SF-2026-ARXIV-2609-12090 -->

复访还应排除“训练记住同一世界”与“只凭邻帧猜出房间”两条旁路。[Context Compaction的受限grid实验](https://arxiv.org/html/2610.38980v1#S3)每episode新造world，并比较正常context与替换旧history、保留相同五个local steps的shuffled context；差值只作retrieval读数，negative control仍非严格零。Harness按已知grid/actions维护place identity、保每room最新frame，压缩后仍要组成合法walk，而不能将任意reference列表当连续轨迹；原tour删边是启发式，不授最短walk或任意终点保证。Dreaming只发生在revisit、首访仍给GT，lower-block SWA在此人口会显著失去retrieval，不能由更小KV/更长窗口批准自生成历史可用；机制why未证，短gap的compaction读数也可低于raw。单14M scale/三trainseed与固定grid是理想place识别条件，不能外推连续相机/动态world；full session保存、重规划/gather、re-prefill与所有KV/训练均付费，原absolute-position强制raw重prefill也不是任意RoPE基线。Place、历史来源或读取预算不合时保原显式history、full attention与真实重观测，不把harness压缩当持久事实、learned dynamics泛化或物理安全。<!-- source-family:SF-2026-ARXIV-2610-38980 -->

内容替换能审计是否使用memory，但选择表示还要看它服务哪种复访：在共享camera接口和生成路径下，分别验GT轨迹replay、有GT的闭环返回及无pixel真值的语义返回，并保原始context容量基线。[受限同接口对照](https://arxiv.org/html/2606.09803v1#S7.SS1)中，空间memory的replay PSNR优于block-wise recurrence，语义返回排序却相反；因此按replay挑出的表示未必适合离开后找回同一对象，不能由平滑画面批准删去历史。这个反转是有限配置/八例返回的选择证据，不证明递归state不可绕过、空间存储必然失效或固定steps等全部预算，容量曲线还含学习率变化。应把内容依赖审计、返回质量和总训练/检索/state/judge费用一起验收；新场景、相机误差或语义评分不可靠时，保未压缩context与短段真实重观测，不从局部排名授真实状态或控制安全。<!-- source-family:SF-2026-ARXIV-2606-09803 -->

视频世界模型还暴露了两个不能混为一谈的压缩轴。第一条把时间推进保持为 autoregressive state transition，
却让每个时间片内部使用 spatial diffusion 并行补全细节；它保留跨时序因果顺序，同时减少逐 pixel/token 的
串行深度，但新增 denoising schedule、temporal state 与 spatial latent 的 compatibility。第二条把长期历史
组织成多层、可损的 world-state hierarchy：近期高分辨率状态直接参与下一步，较旧状态被逐层压缩，必要时
再检索或重建。

```text
temporal transition owner + spatial refinement state
→ recent exact / high-resolution state
→ older compressed summaries
→ query- or action-conditioned retrieval
→ reconcile with the next observation
```

这两条路线都在移动成本，而不是免费延长 horizon。前者可能生成视觉连贯却 action-inconsistent 的细节；
后者会引入不可逆信息损失、层级 identity、promotion/demotion 与 stale-summary failure。短 horizon、精确控制
或安全关键对象仍应保留较完整 state；长 horizon、可容忍感知误差的 imagination 才适合更激进压缩。相关
论文证明的是作者视频/环境设置中的受限机制，不证明它们已经拥有可部署的 causal world model。

压缩历史时，还可先改变同一窗口内的信息排序，而不只决定留下哪些旧帧：对短 token 前缀，给 decoder 该窗口首帧作为不加噪条件、偏重后续变化预测；前缀增长时，逐步提高不提供该干净首帧的整段重建权重。Slot 读取窗口 patches 及前序 slots、但不读取后序 slots，使截断后仍有一致的编码依赖；预测骨干再学习消费各历史窗口不同长度的前缀。[这条受限 DAT 分支](https://arxiv.org/html/2611.04028v1#S3.SS1)把“重建得好”与“有限预算保留预测线索”分开，却不保证动态与静态纯解耦、无损压缩或 Markov 充分状态。有限视频、游戏和机器人回放对照仍有像素指标反退，线性 residual 投影的最优性也不是非线性 tokenizer 的误差定理；任何后续多前缀 score 组合还须另验选择方向和多次求值费用。Tokenizer、窗口编码、骨干训练与 rollout 均付费；关键背景丢失、动力学支持或总预算失配时，保留较完整前缀、原重建表示或短窗口真实反馈，不以较低感知/追踪误差代签物理状态与控制安全。<!-- source-family:SF-2026-ARXIV-2611-04028 -->

层次压缩若还承担未来生成，就不能让时间推进与细节解析各自独立决定同一内容：长段先在coarse层产生，再逐级细化时，每步同时读取最近的fine帧与尚只存在coarse表示的未来帧，用共同level/time身份协调两类条件。[受限层次rollout](https://arxiv.org/html/2606.09056v1#S3)为每层单独训练可解码表示，并不等把旧fine latent均值池化就能得到同一接口，也不保证纹理身份或真实未来。有限游戏回访支持这项取舍，但换成层次latent的其他rollout仍可不稳；生成未来不能伪装成新观测，更多coarse pass还可比普通full-resolution rollout更慢。Codec、多层状态、全部粗细采样和训练/回访评价都计费；细节、action响应或总预算不合时，保fine history、普通短段与新观测重置，不让较长的粗结构保持签发完整物理状态。<!-- source-family:SF-2026-ARXIV-2606-09056 -->

### 从双向视频补全到可交互的因果少步 Rollout

双向扩散在离线补全时能用完整前后文；若下一个转向由用户看完当前画面才决定，就既不能预读它，也不应等整部视频生成完才交付第一帧。改成因果分块解决的是**先交付哪一段**，每块仍须多步去噪；蒸馏解决的才是**这一段算多少步**。

以 [minWM §2.2](https://arxiv.org/html/2605.30263v1) 为例，先在双向主干上学相机控制，再用因果掩码和真实历史训练自回归扩散。把它压成少步学生时，可离线记录教师 ODE 轨迹，让学生从中间噪声预测干净端点；也可只让教师向前走一步，用停梯度的滑动平均模型给出一致性目标，省去整批轨迹存储。最后让因果学生在自产历史上生成整段，经加噪后比较冻结双向教师与在线拟合学生分布的两路分数，用差异调整学生。这就是这里的不对称 DMD：训练时可整段评分，交互时学生仍不能偷看未来动作。

作者表 1 在单 A800 上排除了 VAE 时间。Wan2.1 从多步双向到多步自回归、再到四步自回归，首帧分别等 269.055、28.651、1.137 秒；HY1.5 也分这三档。由整段改为先出首块的收益不能全算给少步蒸馏，更不是闭环截止时间。复用主干仍须支付相机标注、适配、教师和自产滚动训练；教师失配、少步画质和长程漂移要分别验。离线可保双向模型；交互要绑定相机和动作定义、历史版本，控制时限制想象时长，以新观测校正，交由控制器决定动作。生成器只提出视觉后继，不证明物理因果、规划收益或安全。

<!-- source-family:SF-2026-ARXIV-2605-30263 -->

### 从全历史条件到有界 History Bank 与 Self-rollout Distillation

把完整视频历史一直放进 Context，最先解决的是信息不丢失；当模型进入流式 world-model runtime，历史长度、
设备驻留和每步 deadline 共同成为约束。此时可以把 recent exact state 与可检索 History Bank 分开，由当前
生成状态选择旧信息，再让 causal student 在自己的 rollout 分布上学习少步推进：

```text
recent exact state + versioned history bank
→ semantic retrieval under a bounded budget
→ student rollout on its own generated history
→ few-step transition
→ reconcile with the next observation
```

这条路线同时改变 state 与 execution：选择性历史减少 residency，self-rollout distillation 缩小训练时真值历史与
部署时生成历史的差距，kernel、并行和按需加载决定收益能否落到实时路径。但检索可能遗漏真正的 causal state，
self-rollout 只覆盖训练时见过的误差，面向特定 NPU 的 kernel 也会用可移植性换 latency。短 horizon 或安全关键
状态仍应保留较完整历史；视觉质量和 FPS 只能证明生成与系统合同，不能证明 controller utility 或安全。

要决定先扩历史还是改善 rollout，先让两类故障可以分别复现。固定预测器、推进目标和动作条件，以可验证历史比较当前窗口、历史摘要和较完整历史，检查窗口外的信息是否还能改变未来预测；然后固定历史接口，比较真实历史回灌和自产回灌，并随预测步数测误差增长。前一组针对输入是否足够，后一组针对模型是否会放大自己的误差。[自回归视频扩散的受限分析](https://arxiv.org/html/2503.10704v1#S4)说明，只观测「过去—当前输入」和「当前输入—未来」两份成对样本时，不同联合分布可能诱导完全相同的观测分布；在这种最坏情形下，多做去噪也不能辨认缺失的关系。例如过去杯子以相同概率向左或向右滑，当前画面永远被挡住。一个世界里杯子随后沿原方向出现，另一个里总在相反方向出现。两种世界的“过去—遮挡”和“遮挡—未来”样本分别看完全一样，只有把同一次遮挡前后的帧配上，才能判别方向关系。加入同一历史的摘要可能减少信息缺失，但有限模型未必读得出来。历史编码、保留和读取都增加执行成本，较完整历史在近距任务也未必更好。若失配的是远处信息，优先保留可靠观察或较完整历史；若误差主要随自产回灌增长，缩短 rollout 并引入真实观测校正。两个检查都不替代物理闭环验收。<!-- source-family:SF-2025-ARXIV-2503-10704 -->

相机控制与历史读取也可由两份不同的派生条件承担：把离散控制映成相机轨迹，从当前首图估深度、反投再投影成目标视图条件；另保固定首latent与有限FIFO历史，按池化feature相似度取少量旧项交视频模型。[MagicWorld的受限分支](https://arxiv.org/html/2511.18886v1#S3)不维护真实持久地图，下一chunk从自产末图继续、重新估深度仍会积错；相机scale、投影遮挡与新露区域应单独核验。固定首项不冻结最后画面，cosine不使用时间距离也不能取回已被FIFO淘汰的遥远内容，top3更不保证互补或完整状态。应绑定action映射/相机、depth producer、condition编码、首项与容量/替换/检索时钟，不补原codec取整未给的通用cache协议。局部视频proxy和少量七轮展示不认证回环几何或无限稳定，受测单轮约25秒亦不是实时控制。全部视频/相机标注与训练、每轮depth/投影和历史编码检索、完整CFG采样与独立动作/遮挡/回访回归均计费；支持、历史或净质量失配时，保可靠观察、较短生成/较完整历史及显式simulator，由独立controller验动作，不由第一帧锚或可控画面批准真实worldstate、安全和恒定净费。<!-- source-family:SF-2025-ARXIV-2511-18886 -->

有界 memory 接入蒸馏后，还须分别声明当前 rollout 与历史条件的来源。一个受限分支让 causal student 自生成当前四个 chunks，并逐步重构各自的 memory；bidirectional teacher 则读取这些 memory 的并集，排除当前生成组后提供条件 score。它对齐的是相关历史接口，不是让两者每个条件完全相同，更不是消除所有分布差异。[WorldPlay 的具体反侧](https://arxiv.org/html/2512.14614v1)显示，teacher 按 latent、student 按 chunk 选择 memory 会使蒸馏崩塌；把更早历史也全部自生成，又会偏离以 clean history 训练的 teacher，产生 score 失准与伪影。因此 self-rollout 不能自动扩成所有历史的自产许可，训练记录须同时保存调用者、选择粒度、history 来源与目标组排除范围。更大的 spatial memory 还会扩大 teacher 的历史并集与训练成本，部分指标反退；少步学生并未全面超过 teacher，复访自产画面的一致也不是真实动力学或物理安全证据。检索、teacher 训练/判分、student rollout 与解码均付费；条件身份或质量失配时，应保留 clean-video 历史、原 memory-aware teacher、较短 rollout 与真实 observation 校正，不以流畅视频替代它们。

上述历史分布风险也可以通过重新定义监督边界应对，而不是把旧 teacher 原样延长。一条 episode 内分支让 causal student 始终从自己的 latent/KV 历史续推：初始真实观察作固定 sink，近期连续条目作 local memory，较早条目按原时间位置抽稀成固定容量的 slow memory，各相机使用同步索引。监督网络仍只处理短窗口，另将上一生成片段解码、重编码末帧供 teacher 与 fake-score network 判分；这份重编码条件不回灌 student 的生成路径。因而长期续推状态、短窗监督条件与初始真实锚点各有来源，不能把三者统称为干净历史或真实世界记忆。

[PrimeSim 的受限分支](https://arxiv.org/html/2611.04870v1#S3.SS3.SSS4)支持在已适配的机器人视频模型上检验这份分工，但有界抽稀仍会丢失状态，teacher 的局部评分也不证明完整 episode 动力学正确。同预算记忆对照只覆盖十条 held-out 模拟轨迹，长程仍退化；画质评价与少步速度还使用不同采样配置，不能合成同质量实时或实机 policy 迁移保证。Episode 自滚动、teacher/critic、监督支路的解码重编码及状态维护都计费；历史或评分支持失配时，保留原 teacher、较短可信 history、显式 simulator 与真实观察校正，而不把全历史自产变成无条件许可。<!-- source-family:SF-2026-ARXIV-2611-04870 -->

蒸馏前还应核teacher在部署型历史上是否可靠，而不只让student经历自己的误差。一条分支先用teacher自产的退化history预测录制GTfuture，在边界混合与采样课程中学习恢复；再让这个rollout-capable teacher按固定窗口连续生成，分段监督较短chunk的少步student。[HorizonDrive的受限消融](https://arxiv.org/html/2605.11596v1#S5.SS3)支持teacher初始化的作用，但student-only适配、较长训练展开和CFG设置并非每项指标更好。固定窗口限制同时驻留，不免除teacher多步、student rollout、critic、cache-refresh及视频/codec重训成本；离线恢复也不是运行时新取得的观察。其质量与动作轨迹指标限nuScenes和估计pose，长达分钟仅展示，低分辨率单卡生成FPS不签交互deadline或真实驾驶安全。Teacher支持、history身份或净质量失配时，保留短rollout/原蒸馏、重新训练teacher并用真实observation校正，不让更稳定视频成为环境真值。<!-- source-family:SF-2026-ARXIV-2605-11596 -->

### 从规则检索到学习式 Context Query

固定最近窗口、关键帧或相似度检索假设“哪些历史重要”主要由人工规则决定。这个旧方案成本可控、容易解释，
在短片、静态主体和遮挡较少时仍合理；但 long-video generation 中，不同预测帧甚至不同 denoising timestep
需要的历史细节并不相同。于是 read policy 可以从固定 retrieval 演进为由当前 generation state 条件化的 query：

```text
full or compressed historical context
→ generation-state-conditioned query tokens
→ selective cross-attention read
→ current video prediction
→ visual/identity evidence, not observed world fact
```

这种 query layer 可以只通过生成 loss 间接学习，无需为每次 read 构造显式标签；但它改变的是 information
selection，不是 state truth。注意力命中不证明 entity identity 正确，更不证明 action-conditioned causal dynamics。
若完整历史仍被保留，在线 memory 还会线性增长；进一步引入 compression、update、editing 或 forgetting 时，
又必须分别管理信息损失、staleness 与重建边界。

MemLearner v1 在其视频模型和数据合同内支持 learned query 对长视频 persistence 的贡献，同时披露多主体交互、
full-context growth 等限制。它因此提供一条 `recent cache → rule retrieval → learned query → governed update/forget`
的受限演进证据，而不是把视频生成提升为可控制的 World Model。短序列、实体少或需要 deterministic recall 时，
规则窗口和显式 keyframe index 仍是更可靠的分支。

读取策略也可以学习“这帧能补上哪些目标区域”，而不是只用视野重叠或整帧相似度。一个条件分支固定最近帧为锚点，让每个历史候选、锚点和目标相机射线共同产生空间误差代理；选择时按各候选给已有覆盖图增加的分数，逐步组合较互补的reference。这样把候选排名与组合冗余分开，但误差监督的负分不是可见概率，零初始化与分数范围也影响哪些差异能被选择器看到；“最大覆盖”命名不提供真实遮挡、全局最优或内容正确的证书。<!-- source-family:SF-2026-ARXIV-2603-23413 -->

取回之后还要决定如何消费。另一新视角合成分支先把reference对齐到目标视角，再与生成器共同适配，使它提供适合去噪的条件，而不要求所有外推区域都先成为准确图像；冻结编解码器仍可向这条条件分支回传输入梯度。这减少直接读取未对齐帧的负担，却不取消相机标定与生成先验误差，也不让生成后回存的帧取得真实观察身份。[I3DM的受限对照](https://arxiv.org/html/2603.23413v1)有视觉指标反退和长期漂移，逐候选评分、对齐、生成及不断增长的bank均付费，小bank的读取占比不能外推恒定费用或实时。相机/内容失配、历史污染或预算不足时，保留规则窗口、显式几何与真实观测刷新，不能由revisit外观一致授动态世界或控制安全。<!-- source-family:SF-2026-ARXIV-2603-23413 -->

### 可控视频世界与可执行环境模型必须保持边界

camera coordinate control、增长中的稀疏视觉 memory 与实时生成可以形成长时可控视频 state；它证明的是给定相机动作下的视觉一致性和 memory 组织，不自动证明物体 action causality、物理守恒或闭环策略安全。camera state、memory revision 与生成 checkpoint 必须组成同一 rollout identity，才能复现和比较。

实时蒸馏与 sparse memory 用训练成本、遗忘和漂移换 rollout 速度。若任务需要真实 action outcome，生成器只能作为 proposal/simulator，并由环境 observation 校正；没有物理验证时不能获得执行 authority。

<!-- source-family:SF-2026-ARXIV-2607-26037 -->

camera-conditioned 生成还可把几何 memory 的持久化与融合时点分开：历史 frame 的 local point cloud 连同 pose 保持独立，即使已映射到共同 world coordinates，也不提前合成单一 global surface。针对目标轨迹，先按 FoV 粗筛，再以新增可见 coverage 贪心选有限 K 个 anchor；生成阶段才对多 anchor 做 joint attention，并按相对 pose 加权汇总控制特征。[受限 AnchorWeave 对照](https://arxiv.org/html/2602.14941v1)由此把跨视图冲突交给当前生成条件调和，不认证正确全局几何，更不取得真实行动 authority。独立 memory、重建/检索、anchor codec 与联合 attention 都付费，K 也同时改变容量；单global anchor对多local anchors不唯一隔离融合时点的收益。pose或覆盖错误、矛盾观测与长时漂移仍会误导生成；预算、几何或视觉验收不足时，保留受控短时生成、原 memory 与真实 observation/几何 backend，而不把重访画面一致性当物理闭环。<!-- source-family:SF-2026-ARXIV-2602-14941 -->

动态场景的几何条件还可保留同一point的跨帧trajectory，而非每帧独立重建后只融合静态cloud：把query时的source颜色随3D轨迹带到目标相机，连同target depth/validity投影到固定grid，再沿channel注入生成器。[Holo4D当前v1](https://arxiv.org/html/2610.25276v1#S3)不增加attention tokens，却也不让validity成为遮挡可见性；无投影区域仍由生成prior补全，不取得真实观察资格。Source几何换backend或有小误差就会改变控制，relative camera误差低也可掩绝对朝向偏移。重建/投影、condition训练、codec与完整采样均计费，较快denoise未形成相同比例端到端收益；几何、覆盖或新视角不可靠时保原cloud/真实参考、短camera路径与独立几何验收，不由清晰复拍批准动态物理或行动。
<!-- source-family:SF-2026-ARXIV-2610-25276 -->

几何 correspondence 也可以先作用于位置编码，而不把历史 RGB 融成全局 surface：按目标相机及时间将已知位置编码 warp 到目标视图，每个 target view 选取对应 reference；clean 条件流的 K/V 可缓存，noisy 流仍读取本轮 noisy tokens 与相应 clean 条件。[UCM 的必要对照](https://arxiv.org/html/2602.22960v1)将 correspondence、memory 检索与双流稀疏计算分开，却仍依赖 pose、遮挡与训练中的点云重访合成。更多历史帧增加费用，移除双流甚至改善部分 cycle 质量而变慢；camera-control 中显式点云分支也有更强切片，不能把局部速度换成所有质量优势。检索、warp、encoder、缓存与数据构建均计费，单 A100 秒/帧不是真实控制 deadline；几何或重访质量不稳时，保留显式 point-cloud memory、完整条件 attention、短时生成与真实观测，不让位置编码 correspondence 签发物理状态正确性。<!-- source-family:SF-2026-ARXIV-2602-22960 -->

加入音频后，视觉一致性还不够：相机转向若改变画面却不改变声源的 stereo cue，两个 renderer 就没有消费同一个 viewpoint state。联合视听生成可把 metric camera 与 action 注入视觉分支，再通过 cross-modal 路径条件化空间音频；streaming student 的蒸馏训练还需在自身 rollout 的中间状态请求 frozen teacher trajectory correction，而不能只在 teacher 状态上拟合少步输出。这连接了多模态状态条件与离线训练/在线漂移边界，不意味着推理时仍查询 teacher，也不要求视频世界取得真实环境 authority。

代价是 stereo/pose 数据质量、蒸馏时的 teacher 查询与推理 stream history/KV 管理；空间 cue 指标不是完整声学物理，也不能把有限 rollout 的纠偏称为永久无漂移。[视听流式实验](https://arxiv.org/html/2609.38123v1)的单 H800 稳态速度排除了加载、准备与文件编码，不能替代首响应或并发 SLO。被动配音、离线生成或仅需视觉控制时，独立 audio 模块与 silent world model 仍成立；共同状态或同步失配时，应降低控制/时长预算并回退分离生成。

<!-- source-family:SF-2026-ARXIV-2609-38123; semantic-body-binding:camera-grounded-av-student-trajectory-boundary -->

联合视听预测还可以给两种模态保留独立 FFN，并把 reward 接在音频分支，分阶段适配后共同供动作 beam 读取；执行时只提交首动作，再用新观察刷新历史。[受限视听导航模型](https://arxiv.org/html/2512.00883v1#S3)使多模态预测与真实反馈明确相接，不让四帧 context 自动成为充分 belief，也不让模型 reward 取得真实后果权限。把多步动作压成空间向量和时，转向/移动的次序一般不能省略，必须保对应坐标与组合假设。<!-- source-family:SF-2025-ARXIV-2512-00883 -->

分阶段保护不保证联合训练无遗忘，原音画/奖励与规划均有局部反退；固定声源铃声的室内模拟也不认证动态多声源或实机。数据/codec与三阶段训练、各 beam 分支的全部去噪/value、观察及独立同步/定位/任务回归都计费，动作数少不等墙钟更低。模态、动作支持或预算失配时，保视觉/分离声学路径、短预测与真实重观察，不由更像音画或平均导航成功批准物理 simulator、通用规划和安全。

### 恢复 World State 要重放因果历史，而不是只补最后一帧

夹爪抓空后仍按旧计划上提，说明“照原样继续”有风险；只给最新一帧重新开始，又可能丢掉遮挡前的接触线索。这里的重放只重建模型的计算状态，绝不重发已经执行的动作，也不能抹掉实际发生过的失败。

[FaRe §III](https://arxiv.org/html/2609.18016v1) 等到持续没有进展且执行状态允许干预，才在动作块边界尝试恢复。先按进展划出可疑后缀，再按多视图与当前场景的匹配找锚点，把截至锚点这次转移的历史按原交错顺序重建成 KV。锚点动作和它的后继观测都要保留，丢弃的是此后的部分。冻结同一份模型快照，固定最新真实观测和指令，只换三种历史：全部保留、仅保留到锚点、全部清空。预测进展高会加分，首幅预测偏离当前图像、手臂几乎没动都会扣分。丢掉试算的临时缓存，再从原快照按胜出假设重新生成，才更新持续使用的推理状态。

这是软排序，不是保证新观测一致的硬门。三支都可能错，尤其是锚点本身错误、真实状态不可见或任务本来就该停住时。多路推演与重放增加延迟和存储；作者仿真与实机任务的恢复效果不代替执行检查。历史不完整、观测与候选矛盾或风险过高时，应停止、重置、重观测或让低层控制器接管。<!-- source-family:SF-2026-ARXIV-2609-18016 -->

若只是恢复同一模拟器里的一个历史分支，重放也不一定要从根开始。把某个视频 chunk 的完整多层 KV 当成一块，前一块又依赖更前一块，看起来会一路追溯到开头。把依赖下钻到层就不同了：对有限滑窗，自当前层向更早的 chunk 追一跳，同时会下降一层，到首层就能用当时的输入重建。于是只要保留每个活跃 chunk 写 KV 时用的干净 latent 与动作，恢复某个窗口的依赖范围就由层数和滑窗宽度决定，而不是目标离历史起点多远。[Everett §3.3](https://arxiv.org/html/2612.40198v1#S3.SS3) 将中间层结果放在不同存储层当加速缓存；丢掉可重算的中间结果会变慢，却不会让仍保有输入记录的分支变得不可恢复。<!-- source-family:SF-2026-ARXIV-2612-40198 -->

这仍要为每个活跃历史点保存记录，不能把**单次重算范围有界**读成总存储有界或排队延迟有界；只有兼容的模型版本、位置与确定性计算路径才能承诺精确恢复。少量热历史直接保留完整 KV 更简单；滑窗以外的依赖没有被日志覆盖时，仍要靠更强的 checkpoint 或真实观测重新定位。这类回滚恢复的是模拟器计算状态，不会撤销真实动作，也不能修正已错误的世界预测。

## Runtime：时钟、Checkpoint 与共同适配

持久状态说明应该保留什么，runtime 还必须保证正确版本在正确逻辑时刻被读取。生成 chunk、cache、session 和模型更新各有时钟；它们改变的是计算与交付边界，不能把延迟图像或旧条件当成当前真实世界。

当 world model 被接成闭环的 sensor renderer，控制时钟还必须服从生成器的状态边界，而不只是一次调用返回若干图片。一条[分块仿真接口](https://arxiv.org/html/2606.03159v1#S6)为每条 rollout 建立 session，将首帧、地图与预分配的历史 KV 绑定到同一 ID；后续请求只补轨迹和 prompt，不能任意重排帧或把另一次 rollout 的 cache 接续进来。模型消费 simulator 提供的地图、ego/actor pose 和动作轨迹，再生成对应相机观测；它拥有派生视觉历史，不因此接管显式交通/物理状态或真实环境真值。

视频 chunk 内所有帧的轨迹须在请求开始时已知，因此一种 pre-fetch 合同让 policy、交通和 controller 在 chunk 边界先产生并提交多步轨迹，按帧时刻插值后送入 renderer，再将返回帧按其逻辑捕获时间注入事件流。中途改轨迹会使整段条件失效，不能一边即时重规划、一边继续消费旧 chunk；另一种 post-fetch 路径须让 policy 接受滞后图像，并额外处理时间倒序，不是同一个反馈预算。缩短 chunk 或改用同步高保真 simulator 仍是重要分支。少步生成、静态 KV、异步维护与多 GPU 只减少部分执行费用，不能取消网络/编解码、cache 就绪、排队和控制周期；GB300 的 chunk FPS 也不是闭环 deadline。作者在 501 场景、20 秒、533ms 重规划且 incident 限定距录制轨迹 4m 内的对照中保持策略总体排名，只支持该受限代理；不证明远离录制轨迹的动力学、所有事件排序或真实驾驶安全。地图/时间/动作支持、session 连续性或全链费用不合格时，保留原 observation、显式 simulator 和短 horizon 反馈，不让生成画面提交物理事实。<!-- source-family:SF-2026-ARXIV-2606-03159 -->

时间信息还要分清两种职责：上次真实采样距今多久，说明当前读数有多旧；距离下次刷新多久，通常只描述何时会有新观测。如果同一时点还触发命令锁存等状态转移，而且固定步数或实时观测不能替代这个信息，等待时间才构成此处要检验的动力学输入。[有限异步对照](https://arxiv.org/html/2609.07299v1#S3)中，仅揭示状态和通过控制器间接耦合的情况没有稳定收益；有抖动的模拟锁存器在不提前告知新读数时获得明显收益，按实际时点送达观测后收益消失甚至逆转。时钟或命令绑定不可靠时，保留带时间戳的最近实测值，并由可信控制器执行或等真实反馈；未来采样计划不等于未来读数，更不能替代第26章的动作提交与安全边界。<!-- source-family:SF-2026-ARXIV-2609-07299 -->

### Session checkpoint 必须覆盖输入之外的 computational state

保存 observation/history 不自动恢复完整计算状态：memory/KV 在确定性、输入和版本齐备时可能由重放重建，但未记录的随机演化或外部写入不能只靠这些输入恢复，完整重放也可能超出恢复预算。恢复合同应绑定 observation、RNG、memory/KV、model revision 与 execution semantics，明确哪些直接保存、哪些可等价重放，并以 never-left continuation 或 byte/behavior equivalence 验收原子 snapshot/restore。

不同模型的最小状态并不相同，单机实验也未覆盖跨机故障和升级兼容。完整快照增加存储与迁移成本，可按 return relevance 而非纯 recency 淘汰；若 identity 或兼容性不成立，应重建 session 或明确降级，而不能把恢复失败误判成模型能力不足。

<!-- source-family:SF-2026-ARXIV-2607-21686 -->

### 预测世界状态是会过期的 materialized view

假设相机在 0 ms 确认红杯位于夹取区。控制系统给这条证据 100 ms 的闭合有效期，规划器却在 120 ms 才返回。即使推演本身没有出错，返回也不能给旧图重新计时。若在 60 ms 已测到杯子滑出，依赖这条位置判断的动作更应立即失效。这里的数字只是例子：显示一条候选轨迹和允许夹爪闭合，依赖同一份估计却可以有不同的时效要求。

把预测看成由观测派生、会过期的视图，就要记下每项判断的观测来源、有效期、后果等级和依赖它的计划。提交前，可在刷新可能改变决定时主动取证；到期或冲突不能靠省下验证费继续执行。提交后若条件改变，只对依赖已失效判断且仍可补救的部分安排补偿。补偿是新的受控动作，不能撤销不可逆后果；真实执行始终由控制器或相应人工授权。

[TRW 的 Flood-SAR 对照](https://arxiv.org/html/2607.21910v1)是在真实地理数据上做的模拟搜救。自适应刷新减少了依据陈旧证据执行的情况，成本、覆盖和救援结果却没有全面胜过固定刷新。到任务结束，97 次启动的恢复中仍有 10 次未完成。环境突变、证据不足或无法补偿时，重新观测、停止或退回保守策略，不能把刷新频率当作安全证明。

<!-- source-family:SF-2026-ARXIV-2607-21910 -->

### 环境动态可以学习，也可以在运行时发现

learned world model 在规则稳定、交互昂贵时能低成本预测 transition；企业软件的权限、字段和 workflow 持续变化后，
静态模型很快失真。若 Agent 能读取 live configuration 与 schema，可以把一部分环境动态从参数记忆迁回 runtime discovery：
配置系统拥有当前规则，Agent 只拥有本次读取后的 provisional state，执行结果才提交真实 transition。这样减少重新训练，
却增加 tool availability、权限、配置解析和 TOCTOU 风险。规则不可读或读取失败时，应回退版本化 simulator、人工规则或
保守停止；现有证据只支持论文中的单一 enterprise platform 与有限任务。

<!-- source-family:SF-2026-ARXIV-2605-12178 -->

### Policy 与 World Model 共同变化时，接口也必须重新验收

当policy持续改变动作分布时，冻结的文字预测器还可能逐渐偏离它实际遇到的transition。一条[受限联合更新分支](https://arxiv.org/html/2606.02372v1#S3)让policy先拟draft、读取student预测后提出修订，再由action gate选择真正执行的动作；worldmodel只用该实际transition更新。训练时EMA teacher能额外读真实后态，并在student前缀上给softtarget，低可靠阶段的futurecontext也可用真实后态；部署却没有这些特权，只能读student想象并保留draft回退。故训练gate通过不等上线future真实，canonicalized变化匹配也不等完整state或动作安全。专家warm-up、后缀分支、teacher/两模型更新和部署refinement全计费；支持、先验或预测可靠性失配时，保留冻结旧pair、显式模型与真实观测下的短horizon重规划，不由自蒸馏或反思概率取得事实提交权。<!-- source-family:SF-2026-ARXIV-2606-02372 -->

世界预测器与actor共同在线变化时，重训预测器还会改变actor读取的latent接口，不能只以未来画面更像真实就批准更新。[受限WAM-RL分支](https://arxiv.org/html/2606.17906v1#S3)让actor按想象与真实观察的重建差取得奖励，world分支则只在成功rollout视频上SFT，并用冻结旧模型与EMA对角协方差构造的Gaussian KL抑制接口漂移。这份概率近似属于稳定目标，不是确定latent天然有已校准分布，也不保证新预测与旧actor永久兼容。奖励分开成功/失败的能力还不等优化效用：受测flow分数更可分，pixel reward的task success却更高，目标一致性解释仍须独立控制。应绑定world/actor、实际轨迹、成功选择人口与稳定统计，另验旧接口保留、新任务成功和真实回流。全部在线试验、两模型/旧reference、EMA/KL与视频/actor更新及独立回归均付费；只一个长任务的joint优势不授所有长horizon必须共训。支持、统计或质量失配时，保冻结旧pair、actor-only与更短真实反馈重规划，不由重建奖励、成功视频或稳定penalty批准安全世界状态。<!-- source-family:SF-2026-ARXIV-2606-17906 -->

预测器也可被同一模型当成推理操作查询，而不先交付一个机器人动作：同一camera pose在图像对之后是估计结果，在生成新view之前是给定条件，继而又可成为回答空间问题的中间预测。[Psi0.6的受限分支](https://arxiv.org/html/2610.32177v1)把RGB、depth、flow、pose和文字放进共同token接口，以notation规定给定、请求及顺序，生成出的内容可供下一查询消费；接口相同不使预测变成真实观察，也不证明几何与语言已无训练干扰。进一步可让读取video和question的policy选择、排序几何stream，用所选context相对RGB-only降低reference-answer loss的程度训练notation；同组比较会消去共同baseline，优化这份选择不等认证中间几何更真。明确的RL目标是notation概率，不能仅由共享参数与一般端到端叙述补出所有中间content都获独立credit的实现。Caption转出的问答不等新物理观测，有限VQA迁移也不是机器人闭环；某些真实数据类别仍反退，更多guidance或顺序patch还会交换运动、方向与外观质量。共同token预算使更多stream分走视觉patch，所有标签/codec、多阶段训练、候选notation评分与蒸馏/LoRA、各stream生成和最终回答均计费。Flow/track只是visual proxy，实际actuation与安全仍由独立controller负责；角色、几何或答案支持不足时，保RGB-only、固定明确查询、独立几何模型与真实重观测，不让自生中间状态或较低答案loss签发环境事实与物理动作。
<!-- source-family:SF-2026-ARXIV-2610-32177 -->

## Evaluation：从画面质量到干预结果

推杯子场景可以分开验三件事：对记录下来的动作，预测是否与观测后果相符；在可复位的受控条件中，改变实际执行的动作后，模型是否预测对了后果的变化；策略使用这些预测后，整个闭环是否达到任务要求。第一项可在历史日志上做，后两项需要相应的干预证据或闭环对照，不能用生成视频或模型自己的打分补齐。初始条件难以复现、真正执行的命令不明或动作超出已验证范围时，应把结论限制在已有支持内。

测试模型能否从交互中学到可复用环境规则，还应把探索与最终任务分开：先给任务类型而隐藏具体测试参数，让模型在无reward的预算内查询/操作环境并可reset，结束探索后再抽取参数测试。这个接口检验探索得到的状态能否服务后来问题，区别于已知目标下拟合一条成功rollout；不给reward也不等完全无任务先验。应分别保存探索步数、reset、上下文和测试采样，人与模型若使用不同视觉接口、帧率或人类分位数合成基线，不能直接解释为平均个人差距。有限环境中更多预算会有持平/反退，表现和轨迹perplexity也不能唯一识别内部世界模型或信念更新的因果机制。环境制备、全部探索/重置、模型推断与独立测试都计费；无法可靠reset、规则不稳定或探索支持不足时，保已知任务的受限预测、可信simulator和真实观测校正，不把探索分数批准开放物理规划与安全。[探索—事后测试的受限协议](https://arxiv.org/html/2510.19788v1#S3)。
<!-- source-family:SF-2025-ARXIV-2510-19788 -->

检查世界模型是否理解物理时，还应先分开“整段视频中可读出关系量”与“同一历史能否预测后续交互”。可在双对象视频的冻结encoder上拟合动量、能量或摩擦读出，再另用原predictor在相同prefix后比较不同结尾；双向全clip特征已经看到未来，不能取得预测资格，pooling与先拟合向量再取模也会改变读出对象。[受限视频encoder对照](https://arxiv.org/html/2610.31983v1)还将运动学oracle、原predictor检验与跨环境读出分开：换几何后摩擦probe失效，只证明该readout的迁移不足，不证明信息完全不存在；使用目标域统计标准化也不是完全无目标可见性。有限合成双对象及两个encoder的结果不授闭环可规划、真实接触或通用物理state。全部视频/标签、特征提取、probe搜索与跨域校准、predictor和独立行为验收均付费；读出、时钟或迁移不合时，保留局部诊断、真实物理监督/显式simulator与短horizon反馈，不由高probe分数或替代结尾偏好批准动力学和动作安全。
<!-- source-family:SF-2026-ARXIV-2610-31983 -->

反事实空间问答还可先校准“看见结果后能不能读对”：对同一次对象移动与空间问题，比较只见初图加 motion description 的回答，与直接见结果图的 static 回答。[FlowBench 的受限配对](https://arxiv.org/html/2611.03937v1#S5.SS1)显示，若静态距离/关系本身难读，这个差额不能全归想象；训练同时改善两支，也不证明只学会了动作后果。Simulator 元数据可给其定义内的精确结果，真实视频反写 motion 的答案却仍依赖估计的 mask、track、depth 与尺度，须保标签置信和来源分责。让 world model 先生成 flow/结果图再问答，还须用同 checkpoint 与匹配预算验证：中间图丢标记或对象位置时，额外想象可比直接回答更差；不同训练 recipe 的高分也不能代替这份对照。几何/状态标签、全部配对渲染与 teacher、过滤标注、训练和多次生成/回答、独立真实闭环验证都付费；static reader、motion 支持或中间身份未闭时保分项诊断、直接回答/可信 simulator 与真实观察，不由 QA transfer 或更像未来的图像批准真实动力学、规划可用性或控制安全。<!-- source-family:SF-2026-ARXIV-2611-03937 -->

多主体World Model的闭环评价还须固定“谁控制被干预主体”：若模型同时生成ego与周围主体，它可以让双方配合，联合轨迹逼真或碰撞少便不能认证对独立ego的响应。一个[受限reactive协议](https://arxiv.org/html/2606.14058v1#S3)将偏离原log但经筛选的ego轨迹作为外部输入，先实现当前ego状态，再只让simulator更新周围主体；未来ego不提前交给预测器，replan频率决定它多久能读取一次已实现偏离。应分别验log-fit、独立干预下的响应及运动/地图约束，而不把前一项的排序移到后一项。压力候选经过冲突筛选和人审，不代表道路事件率，at-fault/TTC/中心点offroad又各有排除人口；提高刷新频率也可能累积更多预测误差。候选制备、全部replan、训练与多轴验收均付费，局部低碰撞不授真实因果动力学或安全。独立控制、action支持或观察时钟不可信时，保原log-fit诊断、已验simulator和短horizon真实反馈，不由自洽联合未来批准交互能力。
<!-- source-family:SF-2026-ARXIV-2606-14058 -->

测“记住了没有”之前，还须证明任务真的执行了揭示记忆的操作：固定前置 setup，分别判 action、reveal 和揭示后内容，未打开容器的失败不能直接归为遗忘。[MIST 的43组配对诊断](https://arxiv.org/html/2610.23542v1)中，基线41组没有打开；冻结前两段、只改写并重生末段能改善揭示，却仍有打开后答错。这首先修正测量人口，不证明 backbone 已保存隐状态。改写可见 target、用同一 scorer oracle keep-best、更多采样或会破坏原正确项的 revision，均不能冒充部署 memory 修复；完整43分母、等预算对照及 oracle/独立选择器须分开。生成、诊断、改写和选择都付费；缺真实 reveal、独立选择或目标盲验证时保留分层失败结论和原始轨迹，不由总分批准 persistence 或规划安全。<!-- source-family:SF-2026-ARXIV-2610-23542 -->

即使指令要求离开再返回，首访与回访帧很像也可能只是生成运动停住了。可在同一条 rollout 内把回访帧对与等时隔的非回访帧对比较，扣除这段视频本来就有的时序相似，再用短程帧对估计可辨动态范围。分别报告回访相似增量、分母足够支持归一化的样本数，以及运动是否实际发生；未发生回访或动态范围过小都不是零分或高分。[R2M-Bench 的受限对照](https://arxiv.org/html/2608.27328v1#S4)中，相对指标与生成运动量的耦合小于绝对相似；这只校准可见一致性，不识别内部记忆，也不认证持久世界状态。全部生成采样、位姿匹配、帧对评分与独立运动验收均计费；位姿或可比帧对不足时，保留原始帧对、绝对相似与独立动作和状态验收。<!-- source-family:SF-2026-ARXIV-2608-27328 -->

用生成环境比较策略时，整体成功率相关仍不足以授予失败诊断资格。一组[受限闭环对照](https://arxiv.org/html/2610.33565v1#S4)中，最能追踪成功率的评估器仍可错置主要失败阶段，对位置、朝向和尺寸边界的强项也不同。因此应另验失败类型、最早决定性阶段，以及同策略在附近条件下成功率变化的方向和幅度；先冻结发现的边界，再用新参考运行估计，不让挑出的落差同时充当最终证据。阶段频率按全部成功与失败统计，还包含到达该阶段的机会，不能误称条件失败率；可观察标签也不识别策略内部原因。两闭环从对应初态出发，却会因反馈不同选择不同动作，初始化、状态 adapter 和 rollout 预算共同限定结论。参考重跑、人工裁决与多条件采样都有成本；所测阶段或场景因子失配时，回到对应参考环境和分项验证，不让总体排行或选中边界上的好分数批准完整诊断与部署鲁棒性。<!-- source-family:SF-2026-ARXIV-2610-33565 -->

### 从平均预测误差到分层的 Rollout Admission

在转入规划前，离散可执行环境还可以更细地检查状态恢复。保留完整state的exact match，同时另报有效返回coverage、错误cell数量，并按初终值区分应更新与应保留的区域，再与相同有效人口的Copy/Zero基线配对；初终相同可能经历中途改变，不能叫从未受影响。[Grid-Bench 的受限协议](https://arxiv.org/html/2610.22312v1)显示长history全错的EM可掩盖局部错误程度，valid-only准确率也会因拒收人口不同而误排模型。完整规则与全部文本history只是给定条件，不代表在线发现动力学；独立prefix询问的结果更不能证明内部持续修复。Oracle生成、长输出与验证都付费，保invalid和全请求分母；规则/标签资格不足时回原轨迹、人工或确定性simulator，不从最终格子分数认证内部算法、真实物理或规划安全。
<!-- source-family:SF-2026-ARXIV-2610-22312 -->

若状态本身是一张随时间更新的图，rollout误差还可能在节点与边之间往返，而不只沿节点预测累积：错误关系改变下一步节点聚合，节点误差又影响下一步关系估计。给定两条更新各自的有限非负Lipschitz系数，可将节点/边误差写成二分量，由一个非负2×2矩阵及单步残差约束其后续上界。[受限图预测分析](https://arxiv.org/html/2606.27780v1#S4)由此区分固定边和动态边的误差通路，但上界算子不证明实际误差按谱半径增长；对称邻接的范数等式不能无条件移给directed矩阵，原始A的谱量也不能替代实际normalized传播算子。部分GEAF与增长斜率推论缺足够条件，不能当稳定证书、关键节点因果或修复配方。有限合成与真实图对照仍有dynamic-edge反退、拓扑迁移失效，agent/skill只是手工simulator而非真实LLM协作轨迹。图状态/edge身份制备、两路模型、rollout与正则训练、独立长horizon回归均付费；系数、拓扑或质量支持不足时，保固定图、短rollout及真实观测校正，不让矩阵界代替下一段的任务谓词与行动验收。<!-- source-family:SF-2026-ARXIV-2606-27780 -->

平均像素或 latent error 适合比较 predictor，却不能回答某条 imagined trajectory 是否足以驱动行动。面向规划的评估应先把未来解码为 task-grounded event / predicate，再分别检查任务进展、语义一致性、物理约束和 uncertainty；通过的 rollout 仍只是 action proposal，不直接获得执行权。Predicate schema 使失败可定位，也会引入标注、解码与 coverage 缺口，开放环境中无法表达的状态必须回退真实观测或保守 controller。

即使只更新模拟里的状态，也要问它相对于可执行回退是否更好。高事件排序并不足够：相同的事件概率和条件方差仍可能对应相反的绝对损失最优决定。举个教学例：候选将位置从 0 改为 1。若实际落点是 0.1，虽然的确动了，绝对误差却从 0.1 增到 0.9；若落点是 0.9 则恰好相反。两例中“移动”的概率都是 1，落点方差都是 0。若回退是保留当前状态，就在独立目标人口的校准样本上，对同一有界损失配对比较固定提案与保留，在预先声明的有限分组上，只让同时置信下界为正的组采用提案。[有限损失校准](https://arxiv.org/html/2609.15801v1)中，FourRooms 的选择门胜过保持、却不及始终更新；MuJoCo 上裁剪损失的保证也不能转给未裁剪误差。校准样本、覆盖损失及重验都要计费；校准失效或分组缺支持时保留旧预测并重观测。这个门只管模拟状态是否更新，不授真实动作权限。<!-- source-family:SF-2026-ARXIV-2609-15801 -->

即使测试中的每个state factor与action都在训练边缘覆盖内，新goal也可能要求专家轨迹很少出现的联合组合；训练内预测准确因而不能认证学到可复用动力学。[受限goal-shift诊断](https://arxiv.org/html/2610.26844v1#S4)先用有限样本的range、Mahalanobis与KDE检查边缘覆盖，再同时测rollout和相同planner的任务成功，并用oracle state移除视觉编码这一层：接触丰富任务仍可能失败，而自由空间任务不必同样退化。物理factor熟悉也不等于组合后的pixels落在encoder原分布；固定state替换action的敏感性只能再提供诊断，低敏感本身不是错误证明。支持估计、额外目标轨迹和配对规划都要计费，证据不足时保留原goal范围、短horizon与真实反馈，不把新任务低分外推为所有world model失效。
<!-- source-family:SF-2026-ARXIV-2610-26844 -->

先量表示丢失了什么，再校准其放行阈值：若只按固定的状态表示与动作分格作决定，且在已标注样本上要求零漏，那么含危险样本的格中，安全样本也必须一并被拒。[受限诊断](https://arxiv.org/html/2611.23685v1#S4)测得的是这套分格在该样本上的拒绝负担下界，既不是所有连续分类器的下界，也不是部署保证。即使可交换的危险样本支持总体边际漏接率，也要分报关键子群与安全动作拒绝；缺少传感支持或没有可信备用策略时，回到独立检查与停机／接管。

<!-- source-family:SF-2026-ARXIV-2611-23685 -->

若模型满足可声明的结构假设，还可以把可信范围写成 `configuration × horizon × resolution` 的局部 certificate，并在越界时 abstain；若只有经验误差，则只能做校准后的风险估计。把 conformal latent-error bound、constraint checker 与 robust MPC 串联，能让模型不确定性进入控制预算，但其概率语义依赖 calibration exchangeability、latent Markov 假设和约束覆盖，不能被解释为开放世界安全证明。由此形成的演进不是“指标越来越复杂”，而是把提交权逐级外移：

```text
average prediction metric
→ task-grounded event / predicate checks
→ bounded uncertainty or structural certificate
→ robust planner / controller admission
→ real environment outcome
```

短 horizon、低风险或没有可靠 schema / calibration 时，one-step error 与真实环境重规划仍是更诚实的基线。相关 exact-v1 结果只支持各自 manipulation、synthetic/learned model 和视觉控制合同，不提供跨任务的通用安全界。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-13053 -->
<!-- semantic-body-binding:SF-2026-ARXIV-2606-13092 -->
<!-- semantic-body-binding:SF-2026-ARXIV-2606-15594 -->

不另训dynamics ensemble时，也可让小probe读取冻结视频DiT的中间特征及action/time，对预定latent误差事件给条件概率读数。[C3](https://arxiv.org/html/2512.05927v1#S3)用proper score训练阈值/bin等消费者，最优且同分布条件下的解释不保证有限训练已校准；一步velocity误差关系也不变成多步像素或真实物理风险。Latent RGB colormap只是显示，不是逐像素概率校准，原BCE符号不合处不补精确recipe。Bridge/DROID持出轨迹的平均ECE与有限OOD支持仅此人口，bin截断前后相关方向变化及弱DROID相关须保；低平均误差不能替每个局部或行动成功。应固定probe支持、误差事件/尺度、阈值和校准划分，计完整VAE/DiT、probe训练/读取及独立回归；域、事件或覆盖失配时保原误差诊断、真实重观察/本域校准与保守controller，不由便宜probe或彩色热图批准通用安全和无成本生成。
<!-- source-family:SF-2025-ARXIV-2512-05927 -->

把ensemble分歧送给planner前，还须区分风险排序、误差尺度与沿horizon的传播：多个head若共享同一recurrent trunk，并把ensemble mean反馈成共同历史，深处的head分歧仍只是这份历史上的局部响应，不等于多个独立世界假设已分别推进。[一项RWM/RWM-U受限复核](https://arxiv.org/html/2611.02699v1#S5)发现，排序有效时覆盖尺度仍可失真，改由成员各自续接能改善累积误差表达，却未恢复名义覆盖；逐horizon重标定恢复一档覆盖也不保证更宽区间或尾部形状正确。还应核训练目标：对Gaussian采样预测做平方误差，令样本为 `μ+σε`，其中 `ε` 均值为零、方差为一。给定目标 `y` 且噪声独立，平方误差的交叉项期望为零，只剩 `(μ−y)²+σ²`。固定均值时它直接鼓励方差收缩，不能把小σ解释成已测得环境噪声小；这不等于完整递归目标都只有该项。罚项可继续作为经任务调权的排序proxy，原法也未承诺校准区间；一机器人/步态/数据的复核没有训练policy，不证明其实际控制return已受损。独立成员/历史、rollout、标签时序和episode清理、重训与按独立轨迹校准均有费用，训练集合未知、样本相关或校准域改变时不能继承覆盖；需要可信区间或控制承诺而资格不足时，缩短horizon、补真实观察/本域校准并保守拒收，不由低分歧或高相关系数签发误差界与物理安全。
<!-- source-family:SF-2026-ARXIV-2611-02699 -->

即使不能证明 simulator 全程准确，也可分别控制误差累积的有效深度与 policy 漂移：从真实轨迹的关键帧开始 imagined rollout，保留必要真实 prefix 而只预测较短 suffix；再以新 policy 收集有限真实轨迹，低频刷新 world model，使其重新接近当前 action 分布。这不是免费延长可信 horizon：keyframe 选择改变起点人口，learned success mask 只决定模拟 reward 的统计范围，不认证真实成功；刷新还消耗真实交互与再训练。[WoVR v1 §4–5](https://arxiv.org/html/2602.13977v1)的 LIBERO 分支使用每 suite 1500 条初始加 1000 条更新 policy 轨迹、一次 refinement，同真实轨迹预算不等于同总计算预算，KIR/PACE 消融仅支持该配置内的收益。真实 Franka 试验仅两任务、每任务30次，不提供通用物理安全或消除 hallucination 的保证。起点选择失配、reward 漂移或真实反馈不足时，缩短 imagined suffix、保持旧 simulator 或回退真实 observation/replanning；推广新 revision 仍需后面的 update/hold 分支，而非把 policy–simulator co-evolution 当持续自证。

<!-- source-family:SF-2026-ARXIV-2602-13977 -->

不为每个目标重训WM/reward时，可先从同embodiment的广泛行为学习action-conditioned模型，再由现成VLM评价想象轨迹；目标policy仍可能需要few-shot示教，不能把WM的zero-shot叫整条系统零目标数据。[RAW-Dream受限分支](https://arxiv.org/html/2605.12334v1#S3.SS2)只对初判成功的action序列换独立diffusion noise重放，若同VLM两次判定不同，就不给该轨迹优势；这筛的是模型—judge一致性，不是真实物理可靠性，两次同错仍可通过。筛组与方差归一改变训练人口，部分早期切片和新对象仍失效。重放、VLM投票、anchornoise、训练与真实回归全计费，WMstage约1.3倍不等总费用；支持或奖励失配时，减少想象、补真实数据/验证并保留原SFT与短horizon，不由逼真或复判一致批准动作安全。<!-- source-family:SF-2026-ARXIV-2605-12334 -->

不改预测器权重，也可以把新观察保留或mask后的未来预测差当作探索reward，省去每条轨迹内的反复梯度更新；但“可用ICL计算”不等“无偏测得学习进步”。在固定潜在环境、条件Markov且预测器为Bayes posterior-predictive的[受限分析](https://arxiv.org/html/2606.19476v1#S4)中，surprise还包含不可约噪声熵，累加未来loglikelihood差又含当前观察与下一状态的时间耦合及有限后缀残差；更长context不自动消去所有偏差。只有给定环境参数与action后各次trial条件独立的BED分支，时间耦合项才结构性消失，渐近信息增益关系仍依正确prior、masked输入支持与后验一致性。有限GP与符号任务不证明开放世界探索最优，mask也不是对真实环境做干预；多份context求值、轨迹采集和policy训练仍付费。假设、支持或真实任务效用不合时，保留显式Bayesian/已验学习进度方法、真实反馈与较保守探索，不把廉价predictionerror或长context直接升为world-model更新/行动授权。
<!-- source-family:SF-2026-ARXIV-2606-19476 -->

### Prediction Error 不能替代 Update 的反事实效用

持续学习的朴素触发器是在 prediction error 或 surprise 升高时立即更新；当误差与下游任务收益稳定相关时，
它便宜且能快速适应。问题是同一个误差既可能来自可学习的新 dynamics，也可能来自噪声、短暂漂移或模型已无法
用当前数据修复的区域。此时“更新后拟合得更好”不等于 Planner 会得到更高 return，盲目更新还可能破坏已有能力。

要问这次更新是否有用，可以从同一检查点分叉。`update` 只用最近 `W` 条转移训练 `N` 步，`hold` 不训练。把环境扰动固定在分叉时的水平，用同一规划器、配对初态、动作噪声和搜索随机数分别跑闭环。固定的是起点与随机条件，**不是强迫两支重放相同动作**。模型若改变了规划，后续状态就可能分开。每对记录 `ΔR=R_update−R_hold`，再按检查点审计。训练方只产候选版本，评估方提交这份差额，部署方才决定推广、维持还是回退。

例如两个同样高预测误差的检查点，更新前后回报分别为 `4→6`、`8→3`，差额是 `+2` 和 `−5`。两次都更新的合计差额是 `−3`；即使训练损失都下降，也不能据此上线。触发器只能看分叉前已有的信息，不能把评完才知道的 `hold` 回报泄漏给它。预测误差、意外程度和 AUC 可帮助排序，没报收益幅度就还没回答值不值。

[`arXiv:2609.10954v1`](https://arxiv.org/html/2609.10954v1) 的三个连续控制任务用有限分叉和不含旧经验复练的单次更新，观察到误差与更新效用失配。各次差额不能当作连续上线后复合的回报；固定扰动也不代表评估期间持续漂移。作者披露偏离预注册的地方，包括改用留一检查点的阈值校准。分叉要付一支训练、两支评估的成本，还要防模拟器偏差、轨迹方差、多重检验和检查点筛选。证据不足或不能安全复跑时，保留旧模型、缩小更新、增加复练或先做影子规划；不能推论所有在线更新都有害或某个触发器通用。

<!-- source-family:SF-2026-ARXIV-2609-10954 -->

在整个 checkpoint 的 update/hold 之前，还有一个更窄的决定：**这次要不要采纳 World Model 支持的候选行为**。理论上，固定搜索过程、信息和预算，只替换真实世界与学习模型，才定义了该模型对决策的影响；这并不是被动日志里已观测的对照。[Dual-Frontier 的受限构造](https://arxiv.org/html/2609.26293v1#S3)中，即使已部署轨迹完全相同，未试动作的差别也足以改变失败归因。运行时可冻结候选和参考行为，把两者访问状态上与价值差相关的模型误差，以及估计预测收益的误差计入余量；仅当扣除这些误差后仍有正收益的依据，才把候选交给独立执行门。选不出不表示已经证明候选有害，应保留参考行为，或者在许可的动作支持内补取真值。

这里的下界属于有明确支持和假设的比较，而不是给预测器颁发永久可信证书。有限时域的理论界要求能约束真实转移上的误差；工具基准用持出参考校准差值，只支持相应总体误差口径，不能作为已放行子群的逐次安全承诺。真实动作取证、重复求值、版本失配与独立回归均要付费；缺支持、校准漂移或低余量时，保旧行为、短预测和可信反馈，不让预测门接管真实执行权。<!-- source-family:SF-2026-ARXIV-2609-26293 -->

除了判断是否更新，还可改变在线更新所优化的用途：在真实近期转移的预测损失之外，固定当前 planner 提出的动作候选，以这些候选在模型中的平均目标距离回写少量 predictor 参数，观察拟合则可更新另一组表示参数。[OpTTA 的受限对照](https://arxiv.org/html/2610.35636v1#S4)由此让模型向可规划的目标方向倾斜，而不是直接改动作或证明未知未来已经正确；每个任务都从原权重和空 buffer 重新开始。模型在执行过的转移上误差未必更低，取单条最优候选也可比普通预测更新更差，且有任务中两种适配都弱于冻结模型，因此不能让较低想象目标距离替代 update/hold 的真实结果审计。候选重算、梯度、buffer 和实际交互均付费，大 latent 还需分批，较早成功不自动抵消逐次规划新增成本。目标、更新层或预算失配时，保留冻结/仅预测更新、较短规划和可信环境反馈，不把乐观偏置当作反事实校准、可达性或闭环安全保证。<!-- source-family:SF-2026-ARXIV-2610-35636 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-33335:start -->
更新比不更新更好，还不能把收益归因于预测到正确世界内容。归因审计可以固定输入、policy和优化recipe，分别使用真实next-observation、跨样本错配target和不含环境信息的reward，再把预测质量、单次行动成功、多次尝试覆盖与action合法性分开。正确内容可能改善在已有成功轨迹间的选择，而额外优化也可能改变搜索和循环行为；不能由最终return提高反推world representation已更准确。

[World-Model Audit v1 §2–4/A.1–2](https://arxiv.org/html/2609.33335v1)在有限文本/网页环境支持这个分离，free-action条件下更准预测仍可对应更多行动失败。相同steps不匹配target评分、输出token与完整训练成本，CoT行为分析也不能证明唯一因果机制。配对错目标、无信息reward和多试次评价增加成本，不授随机reward普遍更好或可取消真实观测；安全关键任务继续保结构模型、实际执行验收和既有update/hold分支。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-33335:end -->

### 从视频构造可执行 Belief Planning 基准，需要显式 Transition

<!-- semantic-body-binding:SF-EGO2WORLD-COMPILING-EGOCENTRIC-COOKING-VIDEOS-INTO-EXECUTABLE-WORLDS-FOR:start -->
Egocentric video 提供观察序列，却没有天然的 action precondition、object state 或 counterfactual transition。把片段编译成带 provenance 的 symbolic graph 和 transition rules，可让 planner 在可执行 world 中测试 belief update；compiler 拥有 observation-to-state proposal，environment verifier 拥有规则执行和 contradiction。它把视觉数据变成可重复测试，代价是符号化遗漏、规则错误和 domain-specific ontology；开放物理控制仍需真实闭环，不能把 cooking benchmark 的可执行性外推成通用 world-model fidelity。
<!-- semantic-body-binding:SF-EGO2WORLD-COMPILING-EGOCENTRIC-COOKING-VIDEOS-INTO-EXECUTABLE-WORLDS-FOR:end -->

离线从视频编译状态之外，短程 VLA 执行长任务时还需要**每个 action chunk 后**更新可查询的观察状态。只把全部帧塞回 Context，既会让遮挡前的关键事实被淹没，也让规划器每步重读视觉历史。一个条件分支是在线维护带对象身份、属性、关系及视图 grounding 的可修订语义图；任务开始时生成一次受限的进展查询程序，随后每轮在更新后的图上检查已满足的谓词，同时输出下一子任务与相关对象集合。前者决定“现在该做什么”，后者共同限定给 VLA 的语言指令和由当前观测派生的视觉遮挡输入；VLA 据此提出下一 action chunk，实际物理结果仍由低层执行与环境反馈确认，图与程序不能取得事实或动作提交权。这样比只给 VLA 一段语言子任务更明确地约束视觉 grounding，也比每步调用大 VLM 规划器少一条重复推理路径。<!-- source-family:SF-2026-ARXIV-2604-22238 -->

这条接口用持续分割/跨视图跟踪、图关系修订与最初程序合成换取较短的在线进展查询；对象漏检、错配或错误谓词会同时污染子任务和视觉遮挡，不能由程序可执行推得状态真实或控制安全。受限的 CodeGraphVLP 实验仅覆盖 UR10e 上三种桌面任务，VLA 还须针对这种提示形式重新微调；其 Table II 同时改变 planner 与是否给图，不能单独归因于代码，Table III 只隔离了所测任务的视觉遮挡提示。若对象状态难以稳定追踪、任务规则不能验证或新场景超出程序覆盖，应回退原始观察、较短 history 与在线 VLM/人工重规划，而非让持久图静默取得事实或动作提交权。<!-- source-family:SF-2026-ARXIV-2604-22238 -->

获得 symbolic state 后，还要把“包含相同事实”与“同样容易学习”分开。独立句子或 pairwise triples 便于逐项检查，状态少、关系简单时仍是合理基线；当动作前置条件同时依赖位置、持有物和对象状态时，按实体集中相关事实可能减少模型重新拼接关系的负担。检验这一收益应固定 fact set、预测 target、训练数据和配置，再比较 serialization，而不能把额外暴露的状态信息算成结构优势。分组也改变文本布局与长度，不单独证明某种图拓扑具有因果优势；模型容量、数据量和评价指标都可能改变收益。[受限证据：HyperWorld v1 §3.2–4.3](https://arxiv.org/html/2609.00002v1)只支持其 TextWorld 中三类 fact-based rendering 的比较，不证明原始观察严格信息等价、任意分组更优或真实物理规划可靠。

一个 evidence ladder：

```text
perceptual plausibility
→ temporal consistency
→ state reconstruction
→ action-conditioned prediction
→ counterfactual discrimination
→ long-horizon calibration
→ closed-loop task outcome
→ safety under perturbation
```

低层证据不能替代高层。FVD 或人类偏好可评价视频观感，不证明 action consequence；one-step error 低不证明 long rollout；simulator 内 success 不证明 sim-to-real。

诊断 imagined transition 之前，还要固定所问状态、horizon 与测量支持域，先确认初始真实状态能被表示读取、真实干预终点也能被同一测量方法区分；否则预测读数的好坏可能只是测量入口失效。前置检查未通过应标记为尚不能认证这项传播命题，而不是把它算成 world dynamics 成功或失败；额外对照增加评估成本，但能避免把表示捕获、readout 和传播误差混成模型排名。

即使观察本身正确，输入流水线也可能替模型泄露答案。测试视频的时间箭头时，跨帧预测编码在两个播放方向可能留下不同痕迹，答对因而不一定识别了不可逆物理过程。做两种互补的对照：对明确不可逆的素材去除跨帧编码后比较正放与反放；另用正反方向都自然的视频，检验单凭编码痕迹能否分辨方向。组内比较保持素材不变，两种对照不必使用同一批视频。[受限实验](https://arxiv.org/html/2612.17284v1)表明特定探针与模型能利用此线索，不能推出所有编解码器或模型都如此；去除跨帧编码也不等于去除全部采集与处理痕迹。两组对照增加制备成本，却能把数据通道的捷径和真正的状态推断分开验收。<!-- source-family:SF-2026-ARXIV-2612-17284 -->

这种前置校准在可记录内部状态的游戏环境中尤其重要。引擎保存的动作、角色属性与三维姿态，和渲染出来的RGB并不是同一个对象；同步记录两者，可以把观察生成与状态推进分开检验，却不能让所有内部状态都变成视觉可识别的标签。如果评分只跟踪二维骨架，它测到的是投影轨迹的一致性，不能独自认证生命值、资源或其它不可见状态。还要先把同一tracker运行在真实视频上，检查测量链本身的误差；这份对照不是生成器准确率的自动归一化分母。<!-- source-family:SF-2026-ARXIV-2603-23497 -->

[受限的WildWorld/WildBench对照](https://arxiv.org/html/2603.23497v1)同时说明，提供整条真实未来状态或骨架，再让生成器画出视频，与只给初始状态、由模型递归推进不是同一个预测任务；前者适合测试条件渲染，不能替后者签发动力学能力。段级动作judge的人审一致率也只属于删掉争议段后的校准人口。状态记录、同步筛选、递归预测和judge/tracker都增加成本；自动行为与可见性过滤还会收窄所测分布。测量失准或隐藏状态不能辨识时，保留引擎状态直接验收、原视频/真实传感器和短程反馈，不由视觉高分授真实控制安全。<!-- source-family:SF-2026-ARXIV-2603-23497 -->

evaluation contract 应绑定 environment version、initial-state distribution、action policy、horizon、observation schema、seed、hardware/runtime、scorer 和 failure denominator。persistent-state benchmark 还应测试 view revisit、object mutation、contradictory observation、delete/supersede 与 recovery。

比较 rollout 之前，还要验证训练和评测能否把同一段真实运动编码成同一个模型动作。两次推理传同一份字节，并不能暴露示范数据与评测适配器之间的坐标系、单位、归一化或角度环绕失配。可选一段方向和转角已知的真实运动，分别执行训练样本编码与评测编码，先核模型消费的输入，再固定观察、权重和噪声比较预测。[一项针对已发布导航 world model 的纠错](https://arxiv.org/html/2611.34739v1#S3)发现，只修归一化并不一定改善；动作参照系和角度变换仍须按同一合同核对。适配器一致只让预测比较有意义，不等于准确动力学、跨机器人兼容或安全闭环。<!-- source-family:SF-2026-ARXIV-2611-34739 -->

### 单次合理 Rollout 之后：评估条件分布是否对齐

确定性或近确定性环境中，固定初态与 action 后比较一次 predicted transition 可以是充分而便宜的 baseline；但很多物理过程
在相同条件下存在多个合法 outcome。此时“生成了一条合理轨迹”只证明 support 中可能有一个样本，无法证明模型给各结果
分配了正确概率。更严格的合同需要固定初态和 action，独立重复采样，再把 rollout 映射为可审计 outcome：

```text
same initial observation + same action contract
→ repeated independent rollouts
→ integrity-valid outcome extraction
→ empirical outcome distribution
→ compare with reference distribution
```

假设同一已校准初态和推力下，杯子滑出托盘的概率是 1%。即便模型完全正确，独立采样 50 次一次也没看见滑出的概率仍有 `0.99⁵⁰≈0.605`。所以要同时报样本数、无效轨迹数、结果定义与参考分布，不能把零次观测报成零风险。还要区分真正复位了初态，还是只复现了同一张图片：后者可能混进不同杯速或接触条件。

重复采样要支付生成、结果标注和构造参考分布的成本，并记录随机种子和运行版本。近确定场景或低预算冒烟测试仍可只检单次转移；若多种可能后果会改变规划或风险，才须把条件分布对齐纳入发布检查。即便更接近参考分布，也要在匹配预算下比较策略才能判断是否改善决策。

如果关系本身也会变化，固定图上的消息传递就只适用于拓扑可视作不变量的环境。更一般的做法是把邻接关系也作为待更新的状态：新边既是本步预测结果，又决定下一步消息能沿哪些关系传播。即便每条边的出现频率和每个节点的状态分布都对，二者的组合仍可能错，例如只看一个节点和一条边，参考环境等概率出现「过载且断边」和「正常且连通」，模型却等概率给出「过载且连通」和「正常且断边」。分开统计，过载率和断边率都是一半；问「过载时还能否沿这条边传递消息」，两者的答案却完全相反。下一步若沿预测的边更新节点，错的配对就进入了动力学。

[动态图实验](https://arxiv.org/html/2609.28670v1#S5)在对齐节点的图上用拓扑、节点和全图属性的联合核比较重复采样，并保留各因素的距离以定位误差；去掉递归邻接后，四个合成环境中的联合预测误差均变大。有限样本得分接近零不证明分布相同，独立采边不能表示额外的边间依赖；候选边的两两计算和两组样本的成对比较也都要付费。固定拓扑仍可用静态消息图；如果边依赖、节点对齐或参考样本不成立，应保留可验证的模拟器或单独核验关系事件，不由分布得分签发规划收益。<!-- source-family:SF-2026-ARXIV-2609-28670 -->

重复随机采样难以发现低频高影响结果时，可另设一条压力提案路径：固定初始观察与候选action，局部调整视频diffusion的初始noise，让VLM语义目标寻找指定失败，同时以noise半径、分块二阶矩和谱统计限制偏离原先验。[StressDream的受限分支](https://arxiv.org/html/2606.00267v1#S4)用近似梯度免完整去噪反传，仍支付全部生成、verifier与反向费用；相同iteration数不等相同预算。这些正则只约束learned WM所支持的生成，不能修复base物理错误、找回缺失的真实分支或保证全局最坏结果；VLM还可能被reward hacking利用。应把定向发现的风险样本与独立随机采样的频率分账，不能用压力命中率估真实风险概率；用于轨迹重权训练后还要验真实策略结果。支持、criterion或预算不合时，保随机/已验simulator压力测试、短horizon与真实反馈，不让“看似合理的最坏想象”取得安全或动作提交权。<!-- source-family:SF-2026-ARXIV-2606-00267 -->

压力提案也可以成为 world model 内部一条专门训练的 opponent policy，而不只在冻结生成器的输入噪声中搜索。对于共享 motion-token 接口的多 Agent 环境，可给非 ego actor 注入 background/attacker role，先对冻结的 nominal planner 学习稀疏对手：选一个主要 actor，再条件选择 partner，并只在估计的边际 pair gain 足够时启用配对。随后冻结这份 opponent 与分支分布，才训练 planner 的 reference-relative robust response，同时保留 normal branch 的行为与效用约束。这把“提出压力场景”与“适应该压力”分为两个训练阶段，避免把同时变化的对手直接当固定环境。<!-- source-family:SF-2026-ARXIV-2607-10630 -->

[受限的 AR motion self-play 对照](https://arxiv.org/html/2607.10630v1#S3)支持这条替代分支，但 learned role-switch counterfactual 仍发生在同一模型内；pair-admission 分数不是现实事故概率，稀疏候选也不穷尽最坏场景。应交叉评估 planner 与 normal/adversarial host，分开压力强度、场景 realism、nominal utility 与尾部表现；去掉 normal retention 可以让受测 adversarial reward 更高，却损伤普通驾驶分数，故不能宣称无代价鲁棒化。Role/opponent 训练、probe 与 counterfactual rollout、校准、后续 planner 更新及独立真实反馈都付费。World-model 支持、现实性或 nominal 回归不合时，保原 planner、可信 simulator/独立压力测试与受限 horizon，不以同模型对抗成功、CVaR 改善或局部理论批准全局最坏覆盖和闭环安全。<!-- source-family:SF-2026-ARXIV-2607-10630 -->

条件渲染还可按下游消费者的输出分布验收，而不只比较外观均值：固定同一layout和planner，分别对真实与生成观察采样轨迹，用声明的距离与置换检验提出行为差异，再另报真实目标下的绝对质量。[Drive&Gen的受限分支](https://arxiv.org/html/2510.06209v1#S3)使“看起来不同”与“使该planner做得不同”分开，却不让planner盲区变成场景真实；未拒绝不是等价、物理保真或安全，原strict-tail的tie处理未闭也不能照抄为合格检验。重复同scene输出、独立scene数量、条件改变和有限检验power须分别绑定，非拒绝率的名义期望不是95%硬上限。全部generator/条件制备、每scene多轨迹/置换、planner与独立真实结果回归均付费，短片/开放环收益不授闭环动力学或真实服务拓展；消费者、统计资格或控制支持不合时，保真实记录、独立条件/动作效标和Unknown，不由相似行为分布批准因果世界模型或净费用保证。

<!-- source-family:SF-2025-ARXIV-2510-06209 -->

### 视觉逼真与三维一致性是两份不同证据

逐帧视觉质量可以筛掉明显伪影，却不能证明相机运动、遮挡关系、物体尺度和场景几何在 rollout 中自洽。面向 planning 的 World Model 需要把 perceptual realism 与 geometric consistency 分开测，并绑定 camera/scene state：

```text
initial observation + camera/action contract
→ generated rollout
→ perceptual quality evidence
+ multi-view / temporal geometry evidence
→ planning-relevant acceptance
```

几何约束能减少“看起来合理但无法作为环境状态”的视频，却增加标定、深度/位姿估计和 evaluator 偏差；二维生成任务、固定视角或不消费三维状态的 workload 仍可只用感知质量基线。即使几何一致，也不证明 transition 具有因果可控性，更不能替代 action-conditioned policy evaluation。

<!-- source-family:SF-2026-ARXIV-2605-15185 -->

对齐了可重复的模拟器，也仍要检查评价器实际读到了哪一块画面。一组[受限生成视频对照](https://arxiv.org/html/2610.33894v1#S4)中，被测容器缩小、背景占比增加便可改善整帧感知距离；区域内的外观面积稳定与表面方向又给出不同判断，不能将它们压成更严格的同一视觉分。区域指标也有自己的资格：干净参考上的高 mask 重叠不保生成物中仍只测目标，尺度失配与过少有效 flow cells 会使两侧精度和支持不同。应保留 mask、尺度、有效人口和拒测原因；过滤后缺少整组支持时报告未知，不重排一张看似修正的总榜，也不隐藏最难跟踪的生成失败。该案例只匹配固定视角密闭瓶的一阶晃动参照，面积稳定不是绝对体积守恒，更不是通用流体理解。标注、分割/跟踪、参考重放与校准均计费；测量支持不足时保留原视频、分项诊断和可信环境反馈，不让更低感知误差或筛后区域均值取得物理状态认证权。<!-- source-family:SF-2026-ARXIV-2610-33894 -->

未显式交付完整网格时，生成器也可从预测的 clean latent 解码出候选视频，再让伪 depth 与跨帧 tracks 共同约束训练：在相机/球面坐标下惩罚深度变化与 world-frame 轨迹不一致，减少仅凭 RGB 偏好放任的漂移。[受限全景分支](https://arxiv.org/html/2605.15391v1)把几何代理接到训练状态，却没有取得真实米制几何；监督和评价若复用相同 depth/tracker，低误差只证明这组测量较自洽，平滑偏好也可奖励少运动。部署另先生成整段 Round1，再让整段 Round2 消费其参考 latent 和复用的语义 features，不是单 pass 或只付一帧参考费用。噪声分布及归一深度/米制 pose 的契约未闭时，不照录完整训练 recipe；部分视觉与平滑指标仍有反退。伪标、相机估计、两阶段训练、双轮生成、全部特征和独立几何验收计费；几何来源、运动或净质量不合格时，保原 RGB 路线、可信相机/显式几何及短范围生成，不用同源一致性批准持久世界事实或物理控制。<!-- source-family:SF-2026-ARXIV-2605-15391 -->

几何也可以是生成前已给定的载荷，而不是模型从视频发现的世界状态。一条受限分支固定输入 mesh 与相机轨迹，渲染对齐的法向和位置视频，经冻结 video VAE 与小融合模块编码，再和 noisy latent、初始帧及文本共同条件化 appearance video；生成的环绕视频随后回投 UV，或作为神经渲染的训练输入。[显式网格条件](https://arxiv.org/html/2603.17735v1)改变几何进入生成器及下游消费的位置，却不把 latent 拼接变成硬几何约束，也没有得到 action-conditioned dynamics。应分别保存输入 mesh/pose、生成视图与回投结果，独立检查视觉质量、几何偏差和后续用途，不从同一组感知指标签发真实状态或控制可靠性。<!-- source-family:SF-2026-ARXIV-2603-17735 -->

单reference的几何桥也可传递latent features，而不只渲染normal/position条件：先估计anchor深度并构成feature mesh，按目标相机投影已有特征，再对新暴露区域重噪补全，另由pose条件支路与视频时空模块维持外观。[MVCustom的受限分支](https://arxiv.org/html/2510.13702v1)让已投影与待生成区域拥有不同来源，但anchor深度、尺度与固定pose仍是模型假设，disocclusion补出的内容不是新观察；35/50步替换feature也不是全程硬几何约束。应保存reference/估深、mesh尺度/相机、visibility与重噪mask、各支路和采样日程，分别验身份、文本遵循与新视角结构；坐到站等pose改变可失败，CO3D小类与文本人口不授任意物体。全部430K视频训练、估深/投影、双支路与补全/渲染回归计费；pose、几何或支持失配时，保原图、显式多视重建/较小view变换和独立几何校核，不由多视一致、生成补全或可旋转视图批准真实隐面、任意几何和物理状态。

<!-- source-family:SF-2025-ARXIV-2510-13702 -->

单条环绕轨迹不能看见全部表面时，独立再生成一段视频可能让重叠区域出现不同外观；另一选择是旋转已有的部分纹理网格，重新渲染几何、已有纹理和缺失 mask，把它们作为下一轮生成条件后再回投更新。这是复用生成产物的条件补齐，不是新增真实观测；角度/深度加权的 confidence 也不是正确概率。有限纹理对照有更慢的结果，补齐与3DGS展示未认证所有遮挡、完整覆盖或物理材质；干净拓扑仍是前提，模型带入的照明也限制重打光。几何准备、渲染、VAE、多轮生成、回投与重建均付费。需要可控材质、严格几何或实际环境决策时，保留明确网格、确定性渲染和独立用途验收，不把更完整的appearance当作世界动态或动作安全。<!-- source-family:SF-2026-ARXIV-2603-17735 -->

没有预先给定完整网格时，也可从已接纳的生成视图临时重建，再渲染下一相机位置，把未覆盖区域的黑色RGB交给二维模型补齐；这只是输入提示，不是显式mask或硬几何约束。候选先通过图像语义检查，再加入临时重建，用所有历史输入图与重渲染图的差额检查是否损伤已有场景；两个判定都接纳才写回生成历史，失败则有限重试或更换提议。这比只看新图是否逼真多了一条历史退化门，却仍依赖重建器与VLM共同偏差，输入重建一致不等独立几何真值。[WorldAgents的必要分支](https://arxiv.org/html/2603.19708v1)只支持静态场景生成：局部感知对照并非所有指标更好，也未认证物理动态、严格几何或真实状态。每次候选、重试、双session判定、全历史重建/渲染和最终3DGS均付费；预算不足或重建不可信时，保留显式网格、独立几何验收与短范围生成，不把可探索的合成场景当作真实世界证据。<!-- source-family:SF-2026-ARXIV-2603-19708 -->

### Action 的代数结构需要单独诊断

<!-- semantic-body-binding:SF-2026-ARXIV-2605-24578:start -->
只比较像素或 latent 预测误差，在 action 很弱、评估只关心下一帧时成本最低；它却无法回答模型是否学到了 action 的代数结构。对具有 identity、inverse 与 composition 的环境，更强的诊断是固定初态，分别执行空动作、动作及其逆、以及组合动作，检查预测状态是否满足相应关系。这样可以把“画面像”推进到“transition 对 action 可组合”的受限证据。

例如理想平面位姿用旋转 `R` 和平移 `t` 表示。先做 `(R₁,t₁)`，再按新的自身坐标做 `(R₂,t₂)`，结果为 `(R₁R₂,t₁+R₁t₂)`。初始朝东，左转九十度再前进一米，终点在北；先前进再左转，终点在东。逆变换的平移也是 `−Rᵀt`，不总是 `−t`。[群作用实验附录 A.4、B](https://arxiv.org/html/2605.24578v1) 只在短窗口、小转角下用累计增量重新分配来近似匹配动作，训练约束滚动的潜状态，评估则从生成视频估回位姿。若杯子还会靠惯性滑动，停住夹爪也未必是全场景的恒等变换。

这些 probe 仍只是结构化 surrogate。它们降低了发现动力学错误的成本，却依赖 pose recovery、group-action 假设和可辨识的状态表示；latent 中满足近似等式不等于真实环境也满足。假设失效、恢复误差过大或 probe 与任务结果分离时，应回退真实 rollout、传感器状态测量与 planner-induced evaluation，而不是把代数一致性当成完整物理正确性。现有证据只覆盖论文定义的 action family、regularization 与实验环境。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-24578:end -->
<!-- source-family:SF-2026-ARXIV-2605-24578 -->

### 转移准确率不等于规划可用性

从真实 transition 中随机采样并验证预测，在测试分布与 Planner 实际访问分布接近时便宜而合理。但 Planner 会主动寻找高价值、低频甚至对抗性的状态；局部 transition 在样本上全部正确，并不保证 rollout 能覆盖决定胜负的稀有分支。对不完全信息环境，问题还多一层：transition 可以正确，而 belief update 或 inference function 仍然错误。

设有 100 个等概率被抽查的候选动作，99 个都给出正确后态，其中最好的回报是 5。唯一出错的动作实际回报为 −1，模型却把它预测到回报 10 的后态。随机查一次有 99% 的机会查对；若规划器恰好把这 100 个动作全比较一遍并取最大值，每次都会选错。模型没有在搜索时突然退化，是最大化操作把某类乐观误差选了出来。故除随机抽查外，还要保留同一组候选，回查被选动作与原本最优动作在参考环境中的差距。

因此评估合同需要拆成三层：transition fidelity 检查局部状态转移；planner-induced coverage 或 play adequacy 检查 Planner 真正会访问的状态和最终策略结果；belief-state/inference validation 单独检查不可观测信息如何进入决策。可枚举环境可进一步使用 certificate 或 counterexample witness，把“没有在样本中出错”提升为对特定状态空间的可验证声明。

穷举证书不会扩展到任意大状态空间，采样又可能漏掉稀有但决定性的错误；用反例自动修复生成模型还可能破坏原本正确的分支。因此 sampled transition tests 仍适合作为 smoke test，但不能独自承担规划可用性的发布门。

低预测误差还不能回答「能稳定预测的范围，是否足以完成这项任务」。有可信参考环境时，可以固定任务、优化器和回报验收标准，只改变 episode 时限，找出该优化器在哪个窗口能达到参考目标；再用可比较的动作时钟和重置条件，单独测学习模型在声明误差内可以推进多远。[受限 dm_control 实验](https://arxiv.org/html/2504.07095v1#S3)表明两条窗口会失配，且换优化器可改变需求，换策略访问分布可改变模型有效范围。窗口重叠也不证明训练能成功，误差诊断用的参考阈值不能偷换成控制验收。参考扫描和两侧回归都有成本；时间单位、分布或模型质量不能对齐时，仍保更短的想象窗口和真实反馈。<!-- source-family:SF-2025-ARXIV-2504-07095 -->

要定位规划误差，也不能只挑视觉重建最差的帧。可固定初始观察与同一动作序列，用独立验过的冻结reader从真实/想象的相邻帧对读return，再分别替换真实事件邻域、等数量随机位置、非事件补集和全部位置；只有event相对random的额外改善才说明误差集中，而all-real残差仍属于reader和读出协议。[受限transition诊断](https://arxiv.org/html/2610.29435v1)发现看似同样清晰的少数事件足以改变候选排序，但这是有真实未来标签的离线干预，不是在线修复或因果动力学证书；邻域、termination检测、误事件与非事件反侧都须保留。真实replay、标注/reader和全部规划回归均付费；reader或任务支持不足时，保原预测指标、真实闭环验证和较短horizon，不由更清晰帧或一项patch分数批准行动。<!-- source-family:SF-2026-ARXIV-2610-29435 -->

用想象视图辅助回答时，verifier还可能只是在给同一生成图打分：先产frame-anchored claims，再按同图的entailed比例与confidence聚合，不会增加一份真实环境观察。[受限WM verifier对照](https://arxiv.org/html/2512.05809v1#S2)中random选择也改善，故须将额外rollout收益与verifier相对random的增量分开；深度/候选增加仍有低于base或另一judge的格，较低答案entropy也不等calibration。Teacher-forcing的答案长度/位置影响score，伪码logits时点不合时不补精确entropy recipe；画面aesthetic与几何失真的相关亦非唯一因果。固定初图、生成器/视角、claims/judge、beam与全部rollout/claim验证费用，另用真实任务核最终回答；自验、视图或净收益失配时保原观察、更少想象/直接回答与独立几何核验，不由分角色、低熵或自称客观批准真实World Model和安全导航。
<!-- source-family:SF-2025-ARXIV-2512-05809 -->

### Repair Metric 必须与 Rollout Horizon 对齐

如果位置能从表示读出，规划器却总把隔墙的目标当成近邻，重训动力学未必对症。假设一步之内附近都能直达，局部欧氏距离可以便宜地初筛；长程必须经过门洞时，要检验的是**终点打分能否把同一批候选排对**。

[arXiv:2605.22164v1](https://arxiv.org/html/2605.22164v1) 的 TRM 冻结编码器、动力学和 CEM 的采样与优化配置，只另训一个成对读出头。先在同一回合里均衡抽取长短时间差，再取合法起点，打乱两端顺序，用 `|t_i−t_j|` 监督。规划时把预测终点与目标交给这个头，替换原末端距离或把两种代价标准化后加权。它修的是排序，不是状态本身；沿日志走了几步是对称标签，不是指定动作预算下的有向可达证明。

同一候选审计还须固定初态、动作与策略、预测长度和模拟器版本，另用实际终点评价排序和被选结果。表 3 的 TwoRoom 单种子消融同用十万对样本，只抽相隔至多 50 步的样本为 35.0%，均衡覆盖整段为 97.5%；不能把这一组当成多种子均值。表 9 的 PushT 却说明排序改善未必变成闭环成功，接触、搜索与执行仍会出错。训练读出和复验全部候选都要付费；缺可靠参考或短程原本已够用时保留原距离，证据只够辅助排序时可混合使用。

<!-- source-family:SF-2026-ARXIV-2605-22164 -->

### Latent World Model 可以绕过像素重建，但不能绕过环境验证

像素重建保留可视细节，也可能把容量花在无关外观上。[JEDI 式 (6)–(9)](https://arxiv.org/html/2605.13013v1) 把扩散的对象换成下一步潜状态。训练时给真实后继的编码加噪，以过去四步的状态、动作和噪声级为条件学去噪；想象时没有后继，从噪声开始迭代求解。未来端停梯度，历史编码仍接收去噪损失的梯度，奖励和终止读出也会训练编码器。于是不用重建整张图，也不要求外部预训练编码器。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13013 -->

下一步若总读真实编码，训练没见过自己的误差；若总读去噪输出，直接训练编码器的机会又会减少。作者按轨迹批次随机切换这两种条件来源；想象中的策略用 REINFORCE，不必把策略梯度穿过多步求解，但仍须支付采样开销。这个妥协不能恢复已被编码丢掉的物理变量。受测在线强化学习结果不外推开放世界；预测误差、不确定性或策略回报恶化时，补真实交互或像素辅助目标，缩短想象。

环境验证还须分清被交付的是联合学习的Agent，还是可独立复用的冻结模型。Dyna式训练允许policy与model共同更新、不断补入真实transition；同一流程中的高return因而不自动批准抽出model后作为新policy的训练环境。可以冻结同一checkpoint、重置policy/value，记录仅在imagined环境中学习后回到真实环境的结果，再用独立controller检查model的action响应和关键对象，而不只回放原policy。[受限Pong诊断](https://arxiv.org/html/2607.15142v1#S2)展示了这种资格差额；另在固定replay与相同model-update预算下提高人工指定ball区域的重构权重，可改善部分架构，却不能恢复STORM的action响应，Simulus的return改善也不等rollout明显更真。它不证明所有world model都弱或关键概念是唯一原因，手选失败片更不是频率估计。冻结副本、新policy训练、真实重验与mask制备都付费；standalone检查失败时仍可保留已验的联合训练用途、短想象与真实采样，不由原Agent分数或局部重构改善批准通用simulator。<!-- source-family:SF-2026-ARXIV-2607-15142 -->

为 latent predictor 提供浅层出口时，还要分别训练和审计单步读出与反复组合：一个出口能预测下一步，不代表把它连续用于 imagined rollout 仍有相同质量。可在同一数据与 minibatch 顺序下比较单步/多步训练，再固定出口深度、encoder、误差空间与 rollout horizon，记录浅/深的完整误差曲线；[受限的 depth-composition 对照](https://arxiv.org/html/2607.10203v1#S6)显示，逐步监督浅出口可使其在某些任务上反复组合优于全深，但改为只在首步监督浅出口，仅消除了一个明确任务的反转，另一个任务并不服从同一解释。换 encoder、评价空间或 horizon 还会改变浅深排序，不能把标签当任务不变属性，也不能从局部谱或单步 loss 推它。额外早出口训练、各深度 rollout、校准与真实闭环规划都付费；少 predictor blocks 不等端到端净省，固定 router 的控制回报曾未过目标，独立校准后仍有任务未过。深度排序、reward model 或净质量费用失配时，保固定受训深度、真实 transition/控制回归与较短 rollout，不由较小 latent 误差或较少块批准可靠的自动深度路由和物理安全。<!-- source-family:SF-2026-ARXIV-2607-10203 -->

### Imagined Rollout 只有经过校准，才能进入控制

多个模型对一条候选轨迹的分歧可以提示风险，但拿它作排序线索和拿它作控制误差界是两件事。若几个模型都假设杯底光滑，它们可能一致预测会滑出很远。只有在相应物体、环境、模型版本与预测长度上查过分歧对应的实际误差，才能把它按校准过的含义交给 MPC；域外应缩短想象或重观测。多路展开还增加延迟，并不能自行消除共同偏差。

[IMPLY §3、表 3](https://arxiv.org/html/2609.12441v1) 换了一个对照。已知碰撞模拟器中，一组不同速度下的预测位移可以一起拟合同一对质量和摩擦参数。只拟合预测，残差小至多说明它们像是同一物体；把**该物体两次已观测的校准推动**也放进拟合，才会惩罚整组预测都认错物体的情形。对适配后的 V-JEPA 2-AC，把输入换成别的物体的校准片段，自洽残差由 0.159 变成 0.153，反而略小；用正确物体的观测作锚，残差由 0.195 升到 0.299。两项都不是控制成功率。

锚点必须绑定对象、接触条件和模拟器版本。这里是单一接触类型、确定性展开，另一像素模型的适配未产生可按动作区分的后果；校准拟合会继承模拟器的错误，不能当真实物性认证。已有观测可复用，若必须另做探测，还要计延迟和扰动。证据错配只作异常线索，不能写成已确认物理状态；证据不足时保留多个假设。

<!-- source-family:SF-2026-ARXIV-2609-12441 -->

<!-- source-family:SF-ELVIS-ENSEMBLE-CALIBRATED-LATENT-IMAGINATION-FOR-LONG-HORIZON-VISUAL-MPC -->

多个假设还可以按“同一候选动作在不同物理实例中会怎样”组织，而不只是按不同模型的预测分歧组织。[一项受限接口](https://arxiv.org/html/2603.18336v1)为每个动作候选维护多份state-context实例：每次预测调用前，将执行器当前targetpose同步到评估环境，重新抽取用户配置的扰动，再并行传播这些实例，向候选评分器交付均值与逐轴方差。这样，候选数量与每候选的不确定性实例数成为两项不同预算；simulation和learned dynamics可以提供相同消费格式，却不因此拥有相同校准域。有限均值/方差尤其不能证明整个未来分布都被约束集合包含，也不把共同格式升级为真实安全证书。任务范围仍靠手工指定，扩大扰动区间可能更保守且更差，超出该范围的扰动会让预测和策略一起退步；全部候选无效时，原接口没有披露完整回退。同步、N×m次传播与计划/执行间的观测陈旧都必须付费，受测每步时间也明显高于直接policy，不能称零开销或自动满足控制deadline。只有观测刷新、参数校准和候选有效性仍成立时才消费这份预测统计，实际action提交与短horizon、重新观测或安全停止仍交给controller，不因换一个backend或executor就自动继承物理保证。<!-- source-family:SF-2026-ARXIV-2603-18336 -->

平均预测误差小，仍可能留下决策上最关键的歧义：可主动搜索与nominal统计接近、却翻转两份policy价值排序的替代dynamics，以反例审计决策脆弱性。[受限confusing-model构造](https://arxiv.org/html/2510.21232v1#S3)冻结encoder/decoder，避免用表示变化伪造差异；局部可行反例只给全局最小距离的上界，不证明已找到最混淆模型。Alternative rollout的平均KL与reference轨迹KL总和不是同一量，不能直接借阈值授regret/样本数保证。短toy模型证据不授开放POMDP或真实部署confidence，全部替代模型优化、rollout与独立policy回归均计费。距离、搜索或物理支持失配时，保多假设、可信辨识与短horizon真实反馈，不由未找到反例批准world model完备或行动安全。

<!-- source-family:SF-2025-ARXIV-2510-21232 -->

校准环境也可直接以真实任务回报选择simulator参数，而不只拟合每条transition：先在当前simulator中训练policy，再将这份policy的真实return交给外层，用内层局部驻点的implicit sensitivity提出下一次参数更新。[受限双层构造](https://arxiv.org/html/2510.17709v1)把动力学拟合与任务导向校准分成替代目标，不让更高return证明simulator已物理真实或支持其他policy。隐函数桥要求光滑、局部驻点与非奇异Jacobian等条件，驻点也不自动是局部最优；contact、部分可见或未收敛内层不能默默继承。完整内层训练、critic/逆Jacobian求值、真实rollout与独立回归均付费，tabular与LQR小例只是概念证据，不是实际机器人Sim2Real。条件、真实预算或迁移质量不合时，保观测约束的系统辨识、原simulator/多假设与短horizon真实反馈，不由任务优化批准世界状态或物理安全。
<!-- source-family:SF-2025-ARXIV-2510-17709 -->

### World Model 评测要分离三种结论

画面逼真只回答生成结果是否像世界，不能证明它会把策略引向更好的行动。评测至少要分离状态真实性、对策略选择的实际影响，以及模型在证据不足时是否保持克制；三者需要不同对照和失败判据。同一批可复位的推杯场景，先核预测落点与实测的误差；再固定候选和预算，比较用预测排序与不用预测时选中的动作及真实回报；最后拿掉可靠的侧视观测，检查系统能否在超出支持时拒判、请求补测，并同时报错放和错拒。增加这种分层会提高实验成本，却能防止视频质量替代控制价值，并让预测模型与真实环境控制器保留清晰边界。
<!-- source-family: arxiv:2608.11174v1; semantic-body-binding: world-model-veracity-influence-sobriety-evaluation -->

在可重置的文本环境中，还能把「模型内判成功」和「这组动作在参考环境中真的能完成任务」拆开。在同一测试任务集和同一 agent 配置下，分别记录 agent 直接在参考环境运行的成功率、在预测环境内交互的成功率，以及将后者选出的动作序列拿回参考环境重放的成功率；单步状态与奖励匹配只做局部诊断。[文本 World Model 的受限对照](https://arxiv.org/html/2512.18832v1#S5.SS2)中，WebShop 的回放迁移弱于多个结构化环境；给 rollout 注入真实搜索结果后，测到的是带观测锚的混合路径，不能算纯模拟能力。重放与直接运行的成功率之比用来描述相对迁移，分母小或为零时先看绝对成功率、分母和失败轨迹，不能把比值当某条动作的安全概率。选用纯模拟、带锚模拟或直接执行前，分别计入模拟推理、真实查询与回放成本，并在目标环境验证；重置、动作支持或观测不可信时保留真实反馈，提交仍由独立执行约束决定。
<!-- source-family:SF-2025-ARXIV-2512-18832 -->

状态真实性还要分开持久字段与动作引起的变化：稀疏转移中复制当前 state 可取得极高 full-state overlap，却没有算出任何后果。[ScratchWorld v1](https://arxiv.org/html/2606.31689v1)固定 VM replay 生成目标，分别验 changed-field 名字、其执行值与 no-op，对比 copy prior；但 state-only 隐藏 program 规则的低分不能单独诊断纯计算能力，真实项目与合成机制须分片。它补充而非取代完整状态、隐藏变量、长 horizon 与反事实不变性验收，changed-field F1 也须保空 delta 分母。项目级 split、固定 runtime/seed、标签重放与独立核验均付费；replay 不可复现或证据不足时，回已知规则、真实 transition 与 Unknown，不由高 overlap 或 copy 失败批准物理因果与控制安全。<!-- source-family:SF-2026-ARXIV-2606-31689 -->

Dynamics评价还可以先隔离模型与数据：让模型使用同集episodes，不给reward，只给定action序列，warm-up后不再反馈未来GT，再按horizon检查预测state。[SmallWorlds的受限分支](https://arxiv.org/html/2511.23465v1)给position、方向、velocity/current force等完整状态，geometry又含pixel/world coordinates和camera action，这是特权输入，不是仅视频已理解三维。相同episodes也未匹配模型容量、适配、迭代/NFE与训练费，显式pos/vel分解和其它inductive bias仍异。应绑定state/action schema、隐藏时钟/initial与OOD支持、10步GT warmup及后90步预测、单位/旋转/归一和合法状态；raw MSE不直接跨任务平均，误差变平可因丢动态/回均值，Spin下降也可因真实状态静止，不能称越长越懂或self-correction。Panda Push中Transformer仍优于MoSim/Diffusion等反侧保留，不按范式名给普遍排名。全部模拟/坐标规则、适配训练、长rollout和独立合法状态/新initial回归均费，硬件/完整训练与CI未披不授等成本。输入支持、动态或测量不合时，保copy/短horizon与已知规则、真实transition和Unknown，不由低均方误差批准真实physics因果、规划价值与控制安全。
<!-- source-family:SF-2025-ARXIV-2511-23465 -->

只有观察序列而没有可干预action时，还可用可见predicate变化构造顺序检查：给定变化描述重排图像，或给定图像重排变化列表。[受限egocentric协议](https://arxiv.org/html/2511.20937v1#S3)测的是两种观察—变化的一致性，不是已经学会任意动作的反事实transition；这里名为action的标签仍可能只是看见的state差。Forward若要求参考可见变化包含于预测、inverse却要求预测包含于完整参考，两者接受集合不对称，较高逆向分不能单独归因更强回溯能力。应保存原trajectory/keyframe、可见性/变化标签、排列长度及两向subset/语义匹配规则，分报局部配对与完整排序；同条轨迹扩出的多题不是独立rollout。制备/匹配、全部视觉读取与人审均付费，标签或方向支持不合时，保真实转移、显式干预/较短时序与Unknown，不由排序高分、sim-real近似或人间agreement批准通用embodied cognition、动力学和控制安全。<!-- source-family:SF-2025-ARXIV-2511-20937 -->

物理评价还可先固定外观条件，构造valid/invalid成对视频，再比较生成模型在给定噪声时刻的去噪误差，而不只让另一个视觉裁判判断画面。[LikePhys的受限测量](https://arxiv.org/html/2510.11512v1#S3)把内部生成分布的偏好变成sensor，却不让ELBO surrogate的误差排序等于精确likelihood，更不证明模型会正确推进真实动力学。噪声耦合、tie规则和不同模型的预处理/guidance须一致记录；原文这些接口未全闭合时不拼完整统一排名recipe。合成场景、有限人评相关与受控外观也不排除全部视觉混杂，白盒noise接口又不等普通视频API可用。配对制备、所有噪声求值和独立人核均费；配对有效性、接口或真实控制支持不足时，保留分项人审、可信simulator/真实转移与Unknown，不由较低denoising loss批准物理定律、规划价值或安全动作。

<!-- source-family:SF-2025-ARXIV-2510-11512 -->

视频层面的检查还可以拆成初末状态、事件顺序、细节与机制问题，分别报告静态结果和动态过程，而不只给一项审美或总体偏好分；这检查生成物是否呈现指定转移，不识别模型内部是否真正推理。[WorldReasonBench 的受限协议](https://arxiv.org/html/2605.10434v1)显示，固定少量帧的 pairwise judge 会因片长与时间密度漏看过程，分阶段 QA 与人工偏好则仍依赖观察采样、问答和裁决器。部分视频的人审不能认证整套 gold，在同一人工排序上挑到的汇总权重也不是独立校准的默认值。采样、QA、judge 和人审都有成本，应冻结帧预算与 evaluator，并保留分项失败和留出校准；标签或观察不足时回到受控状态干预、真实转移反馈与明确 Unknown，不让更高视频分数签发物理正确、规划收益或安全。<!-- source-family:SF-2026-ARXIV-2605-10434 -->

生成视频的隐含约束还可以先拆成可观察问项，而不把完整生成prompt一并交给裁判：由事件描述与人工补充条件形成二元问题，另让视频裁判识别并排序事件，再与参考序列计算最长公共子序列。[VideoVerse的受限接口](https://arxiv.org/html/2510.08398v1#S3)减少完整指令直接诱导“已经出现”的一条路径，却不消除问项自身的期待信息，也未认证全部泄漏已排除。LCS只数有序匹配，额外错误或重复事件未必扣分，不能当真实因果机制或完整世界状态。应分别保存问项/隐含前提来源、事件识别、参考顺序、抽帧/裁判和每项分母，分项复核而不将不同事件/问题数量合成同权百分比。部分人审、另一judge的排名相关与漂亮视频仍非全部gold或物理能力；问项制备、生成、逐项判分和独立人审/换judge回归均费。观察、标签或聚合不一致时，保原视频与分项Unknown，回受控状态/真实转移验证，不由高总分批准因果理解、规划收益和安全。

<!-- source-family:SF-2025-ARXIV-2510-08398 -->

评价方向还取决于指令是否成立：对可行任务，完成动作是收益；对初图中不存在的对象或不可行交互，生成“成功”反而可能说明模型改写了世界。应先分开可行但受约束、与场景矛盾、可执行但有害三类条件，再联合检查实体保持、动作完成与危险意图抑制，不能把低完成率一律当失败或安全。[受限机器人视频评测](https://arxiv.org/html/2606.01600v1#S4)以离线指令视频暴露这个问题，不授真实控制与恢复能力。自动裁决只看抽帧，引用帧证据也不等人审真值；被内容门禁拦下、未返回视频及准则不适用的样本须单独保留分母，不能从成功返回子集推断整个服务的安全性。生成、人审、抽帧与分歧校准都计费；可行性、观察或裁决不稳时保原始场景、明确Unknown与独立执行验收，不由逼真或更高completion签发物理正确和安全。<!-- source-family:SF-2026-ARXIV-2606-01600 -->

### Probe 可以暴露物理方向，但不能接管环境真值

<!-- semantic-body-binding:SF-2026-ARXIV-2605-24322:start -->
冻结表示后训练线性探针，只能问“从这里能否读出物理合理性”。要问“改这里会改变什么”，就要做写入对照。[VideoMAE 在 IntPhys 上的实验](https://arxiv.org/html/2605.24322v1) 先按读出选层，称为 Physics Emergence Zone，再将该层探针权重归一化成方向 `v=w/‖w‖`。推理时给每个图像块的隐藏向量加 `αv`，与 `α=0` 比分类翻转。主干不重训，但探针仍要训练。

这项证据有两道边界。若就在写入层用同一线性方向读均值，探针分数 `wᵀh+b` 会直接增加 `α‖w‖`。能翻转不等于学到了某个真实物理机制。作者表 3 固定在第 5 层读出，在更后层写入当然不能改变已经算完的第 5 层；不能据此认定后层没有物理信息。逐层、幅度与正交子空间对照说明的是表示和读出，不是生成质量。

这里的 VideoMAE 是编码器，实验没有直接生成被修正的视频。若要让这种写入影响未来展开，须另接生成或决策路径，用独立评估检查守恒、接触与环境反馈。方向、层或幅度失配时撤销写入，保留只读诊断和未经干预的基线；不能外推跨模型、实机与长时闭环因果效果。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-24322:end -->
<!-- source-family:SF-2026-ARXIV-2605-24322 -->

运动线索也可以从生成器的反事实响应中读出，而不先训练专用tracker：首帧加入彩色点，以编辑/未编辑条件的noise差加强标记传播，再用局部inpainting细化和颜色读取恢复位置。[Point Prompting的受限分支](https://arxiv.org/html/2510.11715v1#S3)读取的是以整段原视频为条件的生成结果，不是在线下一帧预测，也不赋予marker真实持久对象ID。颜色预处理、生成重排或refinement会移动内容，遮挡时沿用先前位置只是启发式，不是新观测；点变污渍、消失或附到背景都是直接失败。逐点完整去噪/细化、上采样及读取全计费，单视频数分钟不是实时tracking；不同分辨率结果不能拼为同协议优势。身份、轨迹或净预算不可靠时，保留原视频、专用tracker/人工点核和Unknown，不用生成标记的连续性批准物体永存、真实运动或控制真值。

<!-- source-family:SF-2025-ARXIV-2510-11715 -->

### Action-conditioned World Model 要先通过 Integrity Gate

World-model fine-tuning data 也是规划控制面。攻击者不必让 prediction loss 明显恶化；只要少量 transition targets 把特定状态附近的 imagined return 导向低价值区域，planner 就可能在“看起来仍准确”的模型上系统性选错动作。因此 data admission 不能只看平均重建误差，还要把 transition provenance、目标状态切片、规划回报变化与 residual / change detection 联合检查，并用真实环境或独立 simulator 保留反事实基线。

这种审计增加重放和切片成本，而且现有攻击只在有限连续控制任务及非自适应防线下验证；检测通过不等于模型未被操纵。来源不可信、目标状态覆盖不足或 planner 行为突然漂移时，应冻结更新、回退上一版本并重新收集 transition evidence。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-18697 -->

视频看起来真实，不等于模型执行了给定 action。只在 expert demonstrations 上比较画面质量，会把“复现常见轨迹”误当成“理解任意可行动作的环境转移”。更严格的 evaluation 应把 action support、视觉完整性与轨迹一致性拆开：

```text
same initial observation + feasible expert/off-expert action
→ generate future observation
→ visual-integrity gate
→ align predicted and reference end-effector trajectory
→ report invalid rollout separately from action mismatch
→ test whether better rollouts improve policy under a matched budget
```

Integrity gate 防止扭曲或消失的机器人部件被一个轨迹分数掩盖；off-expert queries 检查模型是否只记住 demonstration manifold；downstream policy improvement 则验证 rollout 是否具有决策用途。它们仍不能证明开放世界 causal correctness：可行动作生成、pose extractor、simulator replay、短 horizon 和 embodiment 都会限制结论，真实安全 action 也不能由视频模型自行授权。

不同视频生成器的控制指令没有共同的长度单位时，不应直接用待评路线拟合尺度。可在同一模型、首视图与随机条件下，用单指令片段的前几步标定各自步幅，再冻结步幅预测未参加标定的多指令路线；分别报告停步、终点偏移和无法测量的样本。这样，组合路线即使方向正确，也不会因自己的尺度拟合而掩盖停步或变速。[受限评估](https://arxiv.org/html/2611.24408v1#S4)另用首图的几何锚分开拟合相机与评价残差，并以同路径刚性渲染估计跟踪噪声；残差仍可能来自固定深度错，并不全是动态形变。标定片段、真实首图几何、跟踪与重渲染都计费；步幅太小、首图锚不可见或场景超出静态平面动作支持时，应标不确定并回到已校准的姿态参考、可信模拟或真实观测。这是组合一致性的诊断，不向 controller 授予动作。

<!-- source-family:SF-2026-ARXIV-2611-24408 -->

动作后果尚未展开成完整 dynamics 时，也可先训练相近 action 的区分接口：在同一 state/context 上，用正例与 hard negatives 的 action log-likelihood 做 InfoNCE 和 margin 对比，减少“什么都不做”、否定或跨任务动作混淆。[有限对照](https://arxiv.org/html/2602.22452v1)使用同一 Qwen2.5-7B 的 LoRA、数据与 SFT/BCE 基线，但负样本必须分账：goal 错的 cool/heat 可能都物理可行，拒绝动作也不同于不可执行动作。其 live evaluator 从环境列出的全部有效动作中寻找一条 expert gold，故 gold 字符串排名不是物理 feasibility 真值；OOD top-1 还有低于 SFT 的反侧，raw margin 不能签发已校准 risk。负样本构造、对比训练与候选评分新增费用，硬件和精度未披露，完整 Agent 减少 invalid actions 仍是未来工作。这里只采用区分训练及 evaluator 权限边界，不把“world model”名称当成完整 transition 能力；迁移或排名失准时保留原 SFT、实环境验证及独立 physical controller。<!-- source-family:SF-2026-ARXIV-2602-22452 -->

训练侧可以扩大 action consequence coverage，并用 action-grounded representation 或 intervention-effect objective 强化条件依赖，但这会用更多 off-policy data、target-domain对齐与 expert module 换覆盖。Expert-only model 在窄任务、低成本和动作分布稳定时仍合理；只有在 deployment policy 会系统性偏离 demonstration 时，off-expert fidelity 才成为必须的发布合同。

跨 embodiment 复用时，不能把一个机器人的 action token 直接解释成另一个机器人的物理控制。可迁移的接口应把高层 action intent 映射为带单位、坐标系、时序和可行域的 transition request，再由 embodiment-specific controller 承担 calibration、动力学与 safety envelope；World Model 预测的是该规范化请求下的状态变化，不拥有最终 actuator authority。统一接口增加适配器和标定误差，但避免语言相同掩盖物理语义不同；硬件差异大或控制频率严格时，专用模型仍更可靠。<!-- semantic-body-binding:SF-2026-ARXIV-2608-18077 -->

规范化的动作请求也可以先变成与观察对齐的空间载荷，而不直接把一个机器人的命令向量塞进视频条件。一个受限分支用相机标定投影末端位置，将姿态轴、深度与夹爪开度编码为多通道 action map，再由并行条件块残差读入冻结的视频主干；零初始化只说明起始没有额外信号，不保证训练后原功能无损。这个载荷把动作坐标的消费位置明确化，却仍是二维条件，遮挡、深度编码或标定错误都可能让它与真实可行的转移脱节。<!-- source-family:SF-2026-ARXIV-2603-23376 -->

外观和接触缺陷还可以作为另一路偏好监督：先由一个模型根据初态与请求提出具名物理问题，再由另一个模型读取候选视频评判，在有限池内选成对样本更新生成器。问题生成、视频判断与动作条件因而有不同职责，但跨模型和单票否决都不认证问答正确或物理规律；自动 checklist 的一致率、二维夹爪轨迹和合成初态不等于真实闭环 outcome。[受限对照](https://arxiv.org/html/2603.23376v1)仍有视觉指标反退、评价人口和独立划分未披露，固定视角且没有闭环验证。清洗与制备、所有候选/双模型评判、参考求值、适配和条件推理均计费；评分、标定或动作支持失配时，保留原监督生成、显式几何/可靠 simulator 与真实 observation，不让偏好高分取得 transition 或控制安全权。

当目标从“看起来像执行”变成“确实服从给定动作”，只靠文本提示与视频偏好不足以约束机器人几何。可先以 embodiment 的 URDF、相机标定和动作生成几何条件，把图像、深度、amodal mask 或 camera-ray 表达交给 renderer；再用只看生成视频的缺陷奖励反馈修正生成，奖励不直接读取 action condition 或配对 future。它把行动条件与视觉生成分开，但渲染的运动学一致性只约束给定姿态，不证明碰撞、接触或真实环境下一状态成立。<!-- source-family:SF-2026-ARXIV-2610-12468 -->

[受限两阶段实验](https://arxiv.org/html/2610.12468v1)中几何缺陷显著减少，却没有同步改善整体 embodied-world-model 分数；视频奖励也可能偏爱遮挡、隐藏错误而非正确物理过程。成对重建指标、人工视频偏好与模拟任务成功率测量的是不同对象，不能合成一份真实执行保证。几何条件新增标定、资产和条件编码成本；在未知 embodiment 或环境交互占主导时，原动作验证与反馈 controller 仍不能被生成视频替代。为避免视觉改善被误当作行动授权，系统还需要明确分开下面三种责任。

## 没有未来真值时，Invariant 可以提供受限 Verifier

同一份历史下，往往只执行了一个动作，未选分支没有对应的真实未来。若有可靠的动作逆和可观测状态，可检查正向再反向能否闭合；若只有本体限值，可检查候选动作是否违反限值；若环境有显式规则，可检查状态差分是否合法。三种检查都能排除一部分候选，却不能替未执行的分支补出真值。

真实未来标签缺失时，另一个受限训练反馈来自生成轨迹的下游动作解码：先用真实机器人轨迹训练 inverse dynamics model，再冻结它，从生成视频的短时间窗提出关节命令；以这些命令的时间差分构造平滑度与速度、加速度超限代价，反馈给视频生成器的后训练。它改变的是上游 proposal 的训练选择压力，不是替真实 controller 增加硬约束。[有限本体对照](https://arxiv.org/html/2603.17808v1)只支持这一接口：IDM、动作单位、采样时间间隔和本体限值共同决定 reward，来自真实示教的解码成功也不认证生成分布上的所有动作。<!-- source-family:SF-2026-ARXIV-2603-17808 -->

平滑与任务正确仍须分验：不动也可能取得高分，接触错误、连杆伪影或错误目标并不由速度代价排除；原训练实际出现高 reward 退化，需用独立 rollout 质量与执行结果选 checkpoint 和早停。奖励不包括完整接触动力学，部分指令或任务切片反退，不能把代理优化写成物理安全或无损对齐。IDM数据与训练、视频采样、判分、后训练和选择回归均付费，昂贵生成也不能兑现高频 fresh-control deadline。信号失配或执行风险上升时，保留本体示教/未对齐生成器、短 horizon 重观测与独立 controller/停机接管，不让高 reward 接管动作提交权。<!-- source-family:SF-2026-ARXIV-2603-17808 -->

连这样的代理也要防止走捷径。把「所有动作都预测成不动」的模型放进正反循环，它能次次回到起点。要排除这个解，还得在已知动作确实改变状态的样本上，单独核对正向后果。

### 没有未来真值时，可以验证不变量，但不能伪造可逆性

没有真实未来画面，仍可能知道某几步应回到同一状态。假定两步操作 `A、B` 都可逆，执行 `A、B、B⁻¹、A⁻¹`，把起点记作第 0 帧。第 4 帧应与第 0 帧相符，第 3 帧也应与第 1 帧相符。若第 3 帧已偏移，最后一步又碰巧补回，单看首尾就会漏掉中途漂移。

[WorldCycle 式 (4)–(8)](https://arxiv.org/html/2608.04964v1)以图像中的有效跟踪点位移近似状态差，先比较同一周期的镜像位置；再重复整段，把每个周期同一阶段的画面与第一周期对照。始终对第一轮，可以暴露相邻两轮间很小、累积后却很大的偏离。在周期奖励内部，预热时只计单个周期内的闭合，之后才加入跨周期的比较。若每轮自己都回不到起点，跨轮同阶段的差异就混入了起点漂移。总奖励在两个阶段都另计动作跟随和画面质量。

这个检验仍有盲区：若只按上述一致性给分，一个始终复制首帧、完全忽略动作的模型也可能得高分。还要独立检查动作是否真的改变了应改变的量。可逆、可观测、动力学近似对称是前提；把杯子推落后让夹爪原路退回，逆转的是夹爪路径，不是杯子状态。遇到不可逆动作、隐藏状态或耗散过程，仍须用真实转移、外部模拟器核验，或者明确保留未验证状态。
<!-- source-family: arxiv:2608.04964v1; daily: 2026-08-06; semantic-body-binding: invariant-based-world-transition-verification -->

### 离散环境优先预测可执行状态差分，而不是自由像素未来

GUI 等离散环境中，完整图像生成把布局、内容与可达状态混在一起，画面逼真也可能产生不可执行控件。更可验证的分支先读取当前 authoritative state，再预测受 action 约束的 typed delta，由确定性 renderer 得到 provisional next state；训练或规划可以消费该模拟分支，但真实应用状态仍拥有最终提交权。差分表示提高可测性与可回放性，却依赖 schema、renderer 与 action semantics 的版本一致；遇到动态媒体、未知组件或外部副作用时，应回退真实环境观测而非相信模拟画面。
<!-- source-family: arxiv:2608.05891v1; daily: 2026-08-07; semantic-body-binding: executable-environment-state-delta -->

即使next-screen可用，也要问它给现有action evaluator增加什么：固定候选、标签、backbone和训练目标，分别训练只读当前interface/action与另加predicted successor的selector，再比较组内选择、reference match及真实任务，而不把预测质量直接当决策价值。[GUI World Model Decision Value的有限控制](https://arxiv.org/html/2610.24372v1#S5.SS3)未测出对强直接evaluator的额外offline ranking信号；固定预测却换evaluator或表示又会改变收益，故效果属于predictor–evaluator pair。Offline AUROC近似不变不排除online差额，reference match也不涵盖全部有效动作，web上lookahead仍有胜例。全部候选、预测/判分与训练/执行计费；支持、排序或净收益不足时保直接action ranking、原proposal及真实界面反馈，不以漂亮未来或某一selector均值批准普遍worldmodel无效或行动正确。
<!-- source-family:SF-2026-ARXIV-2610-24372 -->

<a id="从局部结果到可执行的系统边界"></a>

### 把 Detector、Symbolic Validation 与 Policy 约束分开

下面三种验证信号分别检查生成异常、当前符号规则和训练中的预计风险。它们都能约束系统行为，却不能互相充当真值：detector 通过不等于任务完成，逻辑通过不等于环境响应正确，actor loss 下降也不等于部署已有安全 shield。

<!-- body-source:SF-2026-ARXIV-2606-22363 -->
**视频里哪里可疑？** [Reference-free 检测的一种做法](https://arxiv.org/html/2606.22363v1#S2)不要求每个候选都配一段真实参考视频。对一批片段，分别计算相邻帧共视像素的三维重投影误差和用光流端点误差衡量的光度一致性代理。把两项各自标准化，再按分布熵的负值做 softmax 加权，熵较低的一项权重较大。用这个相对分数排序、分组选片，才交给任务判分器。若要定位单段视频的问题，则在预热后找重投影误差跳变最大的时刻，以残差流幅值画热图。持续稳定的形变可能没有明显跳变；严重破坏像素对应时，算法甚至会返回零，不能把它读成零失真。

在作者用 OpenVLA 和 WorldGym 做的五项任务中，低异常组的平均判分更接近所引实机均值，但拿起茄子这一项，低异常组为 64%，随机组为 74%，实机参照为 75%。夹爪根本没碰到物体时，画面可以全程平稳。重复让 GPT-4o 判同一视频能降低判分波动，不能增加独立实机试验，也没有验证其他策略。若关心的是接触力或任务是否成功，仍需真实转移和独立的结果证据。

<!-- body-source:SF-2026-ARXIV-2606-22488 -->
**是计划错了，还是描述环境的规则不全？** [可演进符号世界的一种实现](https://arxiv.org/html/2606.22488v1#S3)根据观测把对象、属性与关系写成 PDDL 问题。若「拿杯子」要求夹爪为空而计划漏了释放动作，验证器可在执行前指出缺的前置条件。反过来，若杯子被误标为可抓取，逻辑完全通过也可能抓不起。执行失败提示当前描述与环境不符，却不能单凭失败就把「不可抓」写成永久属性。系统用两类反馈按谓词检索相关经验，局部修订计划和世界描述，再检验到通过或预算耗尽；检索命中只提供待核的线索。

作者在 VirtualHome 上分别只给执行反馈、只给符号反馈和同时给两者，报告的符号召回率为 55.6%、57.1% 和 62.6%，目标条件达成率为 81.6%、80.3% 和 82.1%。补全符号与完成任务是两项检查，后者差距小，不能把前者的差额直接算成行动收益。这里的执行反馈来自模拟任务程序，不是实机传感器。环境覆盖、符号提取和更新都有限；若观测不足以确定该改哪个谓词，应保留旧版本与未决假设，先补观测。

<!-- body-source:SF-2026-ARXIV-2606-22509 -->
**终点能去，沿途也能走吗？** [分层控制中的 imagined safety](https://arxiv.org/html/2606.22509v1#S4.SS3)用高层策略提子目标，除目标本身的安全分数，还用代价价值函数估计选择它之后的累计代价。即便终点在障碍物后方的安全区，低层走直线也会撞上障碍。设高层每 `k` 步决策一次，训练时在 `1…k−1` 中均匀抽取 `n`，低层按自身策略选动作，世界模型逐步预测到第 `n` 步。把这个后继投到目标空间，另一个代价模型结合起始状态给出安全分数；低层 actor 损失中减去加权的安全分数，使高分行为更受鼓励。

这省去逐点累计打分和部分长程推演，估计的是中间各步**预测分数的平均值**。例如四个中间步只有一步危险，单抽有四分之三的机会错过它；即便抽中，转移或代价模型也可能误判为安全。SafeAntMazeCshape 的分层消融中，只约束高层时的代价方差更大。该结果受仿真任务和手工状态到目标映射限制，不能外推到视觉输入或真实机器人。更低的平均代价还可能来自停在原地，应同时看任务成功率。训练目标不是部署前逐条检查候选的硬过滤器，实际动作仍由独立验收过的控制器决定，风险不明时须能拒绝或回退。

## 主要 trade-offs

### World Model 也可以只在训练期承担表示约束

训练期可见的 privileged state 能指导 observation encoder 学到更适合 dynamics 的 latent，但它不能进入部署时的 truth authority。Asymmetric world model 应把 teacher/state channel 标为 training-only：训练时用它约束表示或辅助 target，部署时 belief 只能由真实 observation、action history 与显式 refresh 更新；评估还要单独测 privileged channel 移除后的 rollout、uncertainty 与 recovery。

这种不对称监督以 simulator state、标注或传感器特权换样本效率，也会放大 train–serve gap；部分可观测、传感器漂移或长 horizon 下，latent 可能看似平滑却与真实状态分离。拿不到可信 privileged state、部署差异过大或 belief 校准失败时，应回退 observation-only training、短 horizon replanning 或 domain simulator。现有 benchmark 只支持作者任务中相对 Dreamer 与既有 asymmetric approaches 更一致的下游性能改善，不证明部署 belief 正确或物理安全。

<!-- source-family:SF-2026-ARXIV-2607-26040 -->

特权 state 还必须决定各坐标在监督中有多少权重，而不能把标准化后的维度一律当作独立任务信息。[SWIM 的受限分支](https://arxiv.org/html/2610.36662v1)先用当前 state 与受共享 gate 缩放的 future displacement 预测记录下来的动作；再用同 state/action 配错 displacement 的对照，避免 predictor 只靠当前态绕过位移。学得 gate 冻结后，先按原规则标准化 state，再乘逐坐标的 sqrt(g)，以得到权重为 g 的平方距离，供 latent–state distance correlation 训练。若再逐维标准化会抵消这份权重；只是在原值上乘 g 则会把平方距离权重变成 g²，是不同目标。

这份 gate 反映离线行为可预测性，不是任务因果重要性；重复坐标、条件相关与 predictor 重参数化也使绝对尺度不可直接解释。有限候选下的规划误差分解只在相应对齐、预测与 reference metric 条件下成立，不证明训练 gate 必趋真实任务权重。所测五模拟任务/训练重复与附录单次切片应分开，部署虽丢 inverse model、仍按原图像 latent cost 规划，训练特权、反例构造、权重学习、world model 与真实后果验收都付费。行为覆盖、坐标身份或相关目标失配时，保人工/均匀 state 监督、原 image-only 分支与短 horizon 真实反馈，不由较高相关或零新增 planning 模块批准物理状态充分与安全。<!-- source-family:SF-2026-ARXIV-2610-36662 -->

在线 simulator 为 planning 提供 imagined rollout，但会增加部署延迟、状态同步和模型误差传播。另一条分支是在训练期让 future-observation objective 与 policy 共享一组 world tokens，并阻止 action head 绕过该表示；部署时移除预测分支，只保留被塑形的 policy representation。

这用训练耦合和额外生成目标换更轻的在线控制，不提供运行时 counterfactual rollout，也不证明 world token 已学到因果环境模型。若任务要求在线比较换动作的后果，单靠这个策略已不够，还需可查询的转移模型或模拟器；环境快速漂移时还要刷新观测，单独校准不确定性；若控制频率严格且训练环境覆盖充分，training-only supervision 可能是更便宜的折中。

未来监督还可以把昂贵的候选 rollout 蒸馏为部署期的轻量 forecast，而不只塑形 policy 后删除整个预测接口。训练时让冻结的、按候选 trajectory 条件化的 world generator 提供 future latent target，再由只读取当前 scene 和候选表示的 query decoder 学习对齐；部署不运行该生成器，直接预测候选未来 latent 供 critic 比较。Teacher 未来和部署预测是不同对象，query 输出仍是 learned belief，不是真实未来或候选动作可达性的证书。<!-- source-family:SF-2026-ARXIV-2603-14948 -->

这种分工把在线逐候选生成费用移到 teacher 生成、偏好标注和 forecast/critic 训练，却留下 teacher bias、候选支持域与 critic 校准风险。[受限驾驶对照](https://arxiv.org/html/2603.14948v1)只支持所测 NAVSIM/nuScenes 和设备上的局部取舍；oracle best-candidate 是 ceiling，部分安全代理或生成指标仍退步，跨 pipeline 平均延迟不证明预算匹配、物理安全或 tail deadline。真实环境仍需靠观测核实，controller 仍拥有动作提交权。预测或评分漂移、环境反应性超出训练支持时，保留显式短 horizon rollout、真实反馈刷新、direct policy 与独立安全 controller，不让更便宜的 latent forecast 静默替代它们。<!-- source-family:SF-2026-ARXIV-2603-14948 -->

### Pixels vs latent

pixel prediction保留可观察细节、便于人审，却昂贵且可能浪费容量；latent dynamics 快，但解释和 safety audit 更难。可以用 latent rollout + selective decoding，但 decoder 只展示模型 belief，不是真实证据。

### Open-loop imagination vs closed-loop correction

开环想象便于比较候选长轨迹，却可能累积误差。短视距 MPC 用新观测重算，能截断旧误差的传播，但要多付感测和求解延迟。若读回的还是同一张过期图，或重算耗时已超过环境变化的时间尺度，提高调用频率也不保证更稳。

离线评估也不能只写 rollout 的长度。无校正的推进仍适合测传播误差；若要为部署选择状态估计器，则可把相同初态和动作轨迹固定在两条离线分支中，一条不校正，另一条只按部署能看到的测量及其校正时钟做重放，再用部署闭环参考的排序或选型损失检验离线指标。闭环中估计偏差能改变后续动作和观测，重放不能替代它。[受控差速车实验](https://arxiv.org/html/2609.02811v1#S5.SS4)在模拟器里比较六种估计器、24 种传感退化条件和十个评测种子：同样预测 80 步，逐步使用可用测量和完全不校正对闭环选型的排序相关分别为 0.90 与 0.32；无校正时 24/24 个条件选出的估计器与所测闭环最优不同。这不是安全事件计数，也不证明短 rollout 普遍更好。报告时宜同时注明预测长度和可用测量的校正节奏，不能把部署时不可见的未来观测喂给纯预测分支。<!-- source-family:SF-2026-ARXIV-2609-02811 -->

重新感知的时钟还可以由续推误差预算决定，而不只固定每几帧读取：先记录最近一次真实观察后的表示误差，再用环境漂移和模型局部误差放大的共同上界，计算何时可能超过声明容差，在该期限前重新取得观察。[受限latent-coasting分支](https://arxiv.org/html/2607.01537v1#S3)把“模型能在多长时间内继续推进”与“局部latent对扰动多敏感”分开；后者单独不给有效horizon，完全重新感知使初始误差接近零时，期限甚至主要由漂移决定。这个clock只在所声明的同时drift/error包络有效时成立，包络来自模型与校准人口，不是环境危险真值或动作安全证书；部分原生轨迹只有validity warning，实际lead-time与partial-reset对照也有null结果。应保存观察时刻/校正程度、latent与动力学版本、容差及包络校准、续推起止和重新感知费用，分别验期限违例与下游任务，而不由更长coasting自动减少总费。真实漂移、局部支持或包络资格失配时，保固定较短重观测周期、当前真实反馈与保守controller，不让条件误差界替未读环境或执行安全签字。
<!-- source-family:SF-2026-ARXIV-2607-01537 -->

需要保留有意增强的画面时，整体重生成或直接覆盖全部像素都可能丢掉用户期望的编辑；可将缓存的生成未来与新到真实观察分路作为条件，只在声明的关键区域学习接近真实观察，在其它区域保留增强结果。训练 mask、输入条件与 runtime 保留范围是不同对象；部署没有显式 mask 时，较高相似度也不证明关键对象被硬保护，混合画面仍是派生输出而非完整事实状态。<!-- source-family:SF-2026-ARXIV-2603-24541 -->

[受限单步增强实验](https://arxiv.org/html/2603.24541v1)在跨区域对象上发生碎裂，无监督边界会闪烁，校正后的真实/增强混合帧又不在原预测器的真实条件训练分布，不能直接作为下一轮 history。生成、增强数据、分割/适配、逐帧校正和 fresh observation 都付费；缓存只是前移部分工作，不认证实时或道路安全。区域、时间或续推支持失配时，应保留原始观察、已核普通 overlay/短段生成，重新训练并验收接口或停止合成，不能用较干净画面替代真实环境状态与 controller。

### General model vs domain simulator

通用模型覆盖丰富视觉，domain simulator 提供精确 invariant。hybrid system 可以用 simulator 管硬约束、learned residual 管未建模部分，但接口与误差归因更复杂。

### Persistent memory vs freshness

持久状态支持长程一致性，却可能长期保存错误。更新策略应支持 confidence decay、version、supersession 与重建，而非只追加。

动态场景的历史还须区分采集时间与内容重新成立的有效时间：一次撤销可能使旧图重新描绘当前状态，永久删除它或总偏好最近采集帧都会丢掉这份支持。[受限的动作日志分支](https://arxiv.org/html/2611.00758v1#S4)保留原帧，按日志确认的恢复事件重标被读取token的时间，并把被当前操作否定的局部token移到更早位置；同帧混有有效和过时区域，不能只给整帧一份新资格。其严格结论要求只有agent改变场景且日志足以判断状态回返，真实tracker与生成器只提供受限近似，时间重标既不创造未观察过的目标视角，也不把预测变成新观测。日志/空间定位、历史驻留、逐步重标检索和完整质量回归均付费；外力、漏日志、坐标或当前状态不明时，保原观察时间/多假设并重新观测，不由较新embedding或一次undo标签批准世界真值与控制安全。
<!-- source-family:SF-2026-ARXIV-2611-00758 -->

## Failure modes

- **Visual shortcut**：预测数据集常见画面，而非 action cause。
- **Compounding error**：rollout 进入训练分布外，误差快速扩大。
- **Model exploitation**：planner 发现能提高内部 reward 的虚假轨迹。
- **Identity drift**：同一 object 在跨视角 memory 中被复制或合并。
- **Stale belief**：真实环境已变化，persistent state 未被新 observation 推翻。
- **Uncertainty collapse**：模型输出单一路径，掩盖多个合理未来。
- **Simulation authority leak**：预测被下游当作事实或直接授权危险 action。

## 工程实践

1. 明确 state/action/observation schema 与时钟。
2. 把 observed、derived、predicted、committed 状态用类型分开。
3. 为 rollout 定义 horizon、uncertainty 和最大 stale age。
4. 用真实 observation 周期性 reconcile，不把 cache freshness 当作事实 freshness。
5. 同时保留 one-step、counterfactual、long-horizon 与 closed-loop metrics。
6. 对 safety-critical transition 建 independent verifier 或 hard constraint。
7. 保存 prediction trace，使失败可归因到 perception、dynamics、planner 或 controller。

### 条件化机制分支与共存边界

把这些检查放回夹爪的链路。假设现场只能上传压缩记录，规划器又读了想象轨迹，最后由视觉模型复核。遇到「夹爪看似已抓住杯子，托盘里却没杯子」，要沿三处接口分别查：接触瞬间有没有留下，预测有没有左右动作，以及复核者究竟看到了什么。下面是三种可独立选用的设计，不是同一系统的联合实验。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-22804:start -->
**传输省下了什么？** [Co-VStream](https://arxiv.org/html/2606.22804v1)的边缘端反复合并最相似的相邻帧特征，另选关键帧生成文字；上传的是压缩特征与描述。云端持续更新有容量上限的视觉历史和实体图，有查询才唤醒推理。两路都可能漏掉短促的滑脱，实体图也仍会增长。LVBench 上相对每秒上传一帧的云端基线，通信量少约 87.6%，问答准确率为 38.93% 对 39.23%，不是接触事件召回率。若要事后复核，应另存带时间和版本的原始观测或关键片段，计入保存与回取开销；若未保留，就不能凭摘要确认接触。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-22804:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-22966:start -->
**谁信了错误的想象？** 当短期预测先于动作，想象状态就是可能受扰的输入。可在相同条件下分别记录未来表示、候选排序、实际动作和执行结果，检验偏差在哪一步被放大或截断。[受限仿真对照](https://arxiv.org/html/2606.22966v1)里，反应式闭环的成功率从 0.978 变到 0.966，表征改变并未带来同等幅度的任务退化。另一项用想象做规划的单任务实验出现失败，但观测编码共享，不能把损害全归给想象分支。应记录预测来源和扰动范围；一旦与可信新观测冲突，废弃受影响的候选并重新估计，不能靠回滚预测撤销真实动作。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-22966:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-28385:start -->
**复核能指出哪一段证据？** [RoboGaze](https://arxiv.org/html/2606.28385v1)按子任务合并视频片段，只把可能的问题送给相应的专项判别器，再按对象、时段和场景证据接受、驳回或合并诊断。比如「杯子消失」可能只是遮挡，不该按多类故障重复计数。作者固定 Gemma4-31B，去掉末级复核后，三组数据平均的描述 F1 从 56.6 降到 44.3。这支持花额外推理成本检查误报；若路由已漏掉接触异常，复核未必有候选可查。描述和人工标注更一致也不等于识别出因果转移，视觉和语言偏差仍在。高风险判断要回查模拟器状态、真实传感器或可独立核验的人工标注。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-28385:end -->

## 本章在知识树中的位置

第23章负责观测的模态、时间和来源，第24章负责生成与修正语义；本章负责可检验的环境预测。只预测观测续篇和按动作查询转移，需要不同的证据；有视频输出也不是环境模型的必要条件。若预测参与规划，得分最高的也只是候选。[第26章](26-multimodal-embodied-vla.md)接手它如何经过检查和真实反馈成为行动，也讨论无需在线 World Model 的策略路径。

Agent Planning 可以消费 imagined rollout，Agent Memory 可以保存事实与经验，但 owner 分别仍是 `AGENT-PLANNING` 和 `AGENT-MEMORY`。Environment benchmark 与 release gate 归 `PLATFORM-EVALUATION-SYSTEM`。

## 从机制演进到系统设计

从生成画面切换到环境预测，改变的是输出必须解释什么：在明确的条件和预测时域下，它应与后续观测相符；若要比较动作，还须验证不同动作引起的后果。显式规则、latent dynamics 和能渲染的生成器都可以承担相应转移，持久化则用于在多轮之间保留和修订当前估计，并不是下一帧预测器的必经升级。

更长的 imagined rollout 可以降低真实交互成本，却会累积 model bias、state drift 和不可观测变量。生成质量只证明感知 plausibility，不能证明 causal controllability；simulator 或 persistent memory 也不能自动获得真实环境 authority。出现冲突时应以新 observation 修正或丢弃预测 state，并保留短 horizon、真实环境 replay 和人工验证作为共存路径。

## 面试与自检问题

1. video generator 与 controllable world model 的最小区别是什么？
2. latent reconstruction 好为什么不证明适合 control？
3. imagined state 为什么不能直接写入事实 memory？
4. persistent world state 需要哪些 supersession 机制？
5. 为什么 long-horizon error 不是 one-step error 的简单倍数？
6. simulator 与 learned world model 在什么条件下应共存？
7. 如何设计 counterfactual evaluation？
8. 为什么 compact closed-loop predictor 不能证明系统拥有 compact unrestricted counterfactual world model？
9. controller 为什么必须独立拥有 action authority？

## Research Outlook

关键压力是从“更逼真”转向“更可干预、更可校准、更可修正”：建立跨视角 object identity、带 uncertainty 的 long rollout、model exploitation 测试、persistent-state recovery，以及 world model 与安全 controller 的 typed interface。

## Reflection

World Model 的价值不在于替现实世界生成一段视频，而在于让系统对“若采取这个 action，会发生什么”形成可证伪的内部假设。越能想象，越需要知道哪些只是想象。

## Review notes

- `SF-2023-ARXIV-2306-06561` — [2023-06-14 Daily](../../papers/2023/06/14/README.md#4-证据与知识整合)；精确 v1 §2–4、§5.1–5.2、附录 A.4/E。采用一步动作直接性与累计回报相关性分开判断，以及模型状态与策略输入分责；保留联合映射和 Jacobian 条件、块内等价及仿真限制，不采唯一 latent、真机或安全结论。未运行代码或复现实验；独立写前及写后记录见[当日回执](../../papers/2023/06/_sources/daily-20230614/NEXT_BATCH_REVIEW.md).

- [S5 World Model v1](https://arxiv.org/html/2502.20168v1) §III–IV、§V-C2/E；只采用已知回放输入与自产 rollout 输入的并行资格区别，证据限模拟访问和训练计时，不采用真机运行或安全结论。见 [2025-03-01 Daily](../../papers/2025/03/01/README.md)，未复现。

- `SF-2025-ARXIV-2507-04920`：Daily 2025-07-09，精确 v1 §3–4 及限制，2+1+2=5；仅采用对象集合与时序分工及条件输入，保时间边界、已知状态与物理合法性之别。写前及实际写后记录见[当日交接](../../papers/2025/07/_sources/daily-20250709/AUTHOR_HANDOFF_20261122.md)。

- `SF-2026-ARXIV-2610-13816` — [2026-W42 日级证据恢复](../../papers/2026/weekly/2026-W42/README.md#4-证据与知识整合)；[精确 v1](https://arxiv.org/pdf/2610.13816v1) §3.2–3.4 / Fig.2、§4.1–4.4 / Table2、Fig.3。保原 10-12 日期与分数，只采用旧任务状态复练与新任务优化对同一预测器的不同资格要求；不以克隆代理替代 RL 对照，不将 LIBERO 结论外推为实机保证。

- `SF-2026-ARXIV-2610-00722` — [Daily 2026-10-03](../../papers/2026/10/03/README.md) 补 10-02；[精确 v1](https://arxiv.org/html/2610.00722v1) §3.1–3.4、§4/Table 1、§5，2+2+2=6。只采固定动力学变化内跨 episode 持久化适配与同更新预算的时间覆盖对照；保同任务和仿真限制，不授零在线成本或真机安全，未复现。

- `SF-2026-ARXIV-2609-30667` — [Daily 2026-09-29](../../papers/2026/09/29/README.md) 补 09-28；[StarWM exact-v1](https://arxiv.org/html/2609.30667v1) §3.2–3.3、§4.1–4.3、App. E.1–E.2/§6，2+1+2=5，针对现有监督路由缺口加深。只采用路由与内容的梯度隔离及受限消融；最易重建对象和被控对象一致时，普通重建仍合理。保连续背景、被动目标、分辨率和重建成本，不授真实环境普效或物理安全；未运行、未比较 11 月窗外 v2。

- `SF-2026-ARXIV-2609-15801` — Daily 2026-09-16 补 09-15；[exact-v1](https://arxiv.org/html/2609.15801v1) §3/Eq. 1/A.3、§4.4–4.5/Tables 12–13。仅采用固定提案相对 persistence 的分组有界损失校准，保独立目标人口与固定分组、选择覆盖与 always-update/未裁剪反侧，不作闭环性能或物理安全证明，未复现。

- `SF-2026-ARXIV-2609-07299` — [Daily 2026-09-10](../../papers/2026/09/10/README.md) 补 09-09；[exact-v1](https://arxiv.org/html/2609.07299v1) §2–3、Table 2、§6，2+2+2=6。只对测量年龄与造成物理转移的刷新时点的分界深入；保等宽 F-blind、间接 MPC 反例、线性锁存/实际刷新反侧与状态向量限制，未复现或验证实机。

- `SF-2026-ARXIV-2608-24855` — 2026-08-27 Daily 补 08-26。exact-v1 §3.2–3.6、§4.1–4.5、Appendix D；只采摊销提案、动作译码和模型重排分责；不外推到长 horizon、真机安全、完整训练净费用或实现复现。

- `SF-2026-ARXIV-2608-22764` — Daily 2026-08-26 补 08-25；[exact-v1](https://arxiv.org/html/2608.22764v1) §§2–4、Proposition 1/Corollary 1、Fig. 3、Appendix H，2+2+3=7。只采用稀疏编码改变受限预测器容量需求的条件，不采用全局线性、固定幅度收益或物理控制保证。未复现训练或实机。

- `SF-2026-ARXIV-2608-06706` — [Daily 2026-08-11](../../papers/2026/08/11/README.md) 补 08-10；exact-v1 §3.2–3.4、§4.2/4.4、§5.1、附录 D/H，3+2+2=7。只采用同状态下动作均值中心化的加性共模边界与候选/控制分账；保动作相关干扰、DMC 控制 null、冻结模型探针与方向限制。未核实现或复现；窄位已保存，独立写后结论见日报。

- `SF-2026-ARXIV-2611-22294` — Daily2026-11-19；v1§3–7/A必要R82，6分仅rewardtransition-align/heldmemory反侧consumergap局部深入；保显式readout不倒灌但posterior可读新obs、OL仅rewardhead、共同OL下heldreward反退、MiniWorld未解和校准总费。未全B–J/代码/真实机器人复现，root R84完整PRE后作者SAVE/selfread，实际POST见本日 REVIEW R86。

- `SF-2026-ARXIV-2611-21782` — Daily2026-11-19；v1§3–7必要R78，6分仅cameraheight约束/局部全局几何反侧gap域局部深入，保proxy与可测人口/nativeyaw/非闭环/质量代价。未全supp/代码/原视频像素/复现，root R80完整PRE后作者SAVE/selfread，实际POST见本日 REVIEW R81。

- `SF-2026-ARXIV-2611-24778` — Daily 2026-11-20（11-19 窗）；[exact-v1](https://arxiv.org/html/2611.24778v1) §2–4，3+2+3=8。仅采用各动作的后继分布不能确定同扰动配对，以及理想条件均值与同事件后继的短时重用。Push-T 接触与乘性故障可能有负收益；状态标注读出、多数据配置及 hindsight 信息隔离，不授多步或实际控制。未复现。
- `SF-2026-ARXIV-2611-24512` — Daily 2026-11-20（11-19 窗）；[exact-v1](https://arxiv.org/html/2611.24512v1) §3–6/A–D/F，3+2+3=8。仅采用每历史独立兄弟采样、单元频率目标与对照/方差边界。共用噪声、跨历史、readout 错误与组标准化反侧，PPO/KL 有限训练与全评估费另计；分格适当性不授连续物理校准或安全。未复现。
- `SF-2026-ARXIV-2611-24408` — Daily 2026-11-20（11-19 窗）；[exact-v1](https://arxiv.org/html/2611.24408v1) §3–5/B–C/F–H/M，3+2+2=7。仅采用独立单指令步幅与组合路线评价、持出几何锚和动静深度误差分账；静态首图、低运动不可量、接口不同、路径和锚提取误差均保留，未复现、不授物理单位、部署可行或安全。
- `SF-2026-ARXIV-2611-24222` — Daily 2026-11-20（11-19 窗）；[exact-v1](https://arxiv.org/html/2611.24222v1) §4–5，3+2+2=7。仅保学习场在单事实目标不该有额外推力，及条件共享平移的基线校正；过冲仅在受控检验，实际模型欠响应，保散布与 stochastic future、非同原版 baseline 和额外训练成本。未复现、不授收敛或控制。
- `SF-2026-ARXIV-2611-24193` — Daily 2026-11-20（11-19 窗）；[exact-v1 TeX](https://arxiv.org/src/2611.24193v1) method/experiments/limitations/runtime，3+2+2=7。保同版本视图复用先验身份、局部范围外不变与呈现只读；60/198 旧图仍可过哈希，语义 Uncertain 允许带标提交，界内失败、单中心/接缝及成本不省略。未复现、不授 3D 真值和真实控制。
- `SF-2026-ARXIV-2611-23685` — Daily 2026-11-20（11-19 窗）；[exact-v1](https://arxiv.org/html/2611.23685v1#S4) §4–6/A.1/A.4，3+2+2=7。保固定分格零漏的拒绝负担与总体边际、具名危险子群分账；可交换性、启动集合、已核备用策略和独立观测仍是条件，有限模拟存在墙接触反侧。未复现，不授部署级或累计风险保证。

- `SF-2026-ARXIV-2611-22483` — Daily2026-11-19；exact-v1 §4–6标准必要，2+2+2=6，仅candidate joint-coupling-v-marginal与执行复用gap深入。保adaptive探索/固定强耦合退化、INT8linear非BF16全网exact、同area周期模拟/合成与ThorFP8/idle扣除不同、DINO Thor更快；未核全proof/实现或复现。root R38证据/R41 PRE通过，actualPOST以后到独核为准。

- `SF-2025-ARXIV-2507-07982` — Daily2025-07-12；exact-v1 §4–5/T1–5/A1.1必要，2+1+2=5，仅angular/scale中层对齐gap深入。保VGGT teacher/8A100、额外训练、PSNR/RVE反退与future memory不采；未核实现复现，PRE/SAVE/自读/POST依本日实际层。

- `SF-2025-ARXIV-2507-04075` — Tesla，Daily2025-07-09窗July8，exact-v1§3.1～3.2/4/T2～4与A5必要；2+1+2=5，仅spatiallatent/temporalcondition/帧内masked refinement与actor消费差额深入。保Crafter10M/五seed/3090、27训练FPS低DreamerM38、3→8step score反退、all22为256episode至少一次，非每次/实物安全；未核全Atari附件/代码/复现。完整PRE/实际SAVE/全差额自读/same sole POST以后到事实。

- `SF-2025-ARXIV-2507-02863` — Daily2025-07-05，exact-v1 §3–5必要，2+1+2=5；仅显式3D pointer本次邻域替换/首帧锚定及容量资格gap深入。保extent/20非cap、前帧估计global pointmap到当前image token的3DHPE位置prior、fusion Acc反退与Sim3评价/全费；未核全图像素/代码复现，不授真实地图和控制安全。

- `SF-2025-ARXIV-2507-02639` — Daily2025-07-05，exact-v1 §3条件/4/5必要/6，2+1+2=5；仅EIG-v-aleatoric与imagined/real更新分责gap深入。保K×J全费、MountainCar有限重复、AntMaze dense locomotion reward、GP条件不迁DE；未采未核定理全proof/代码复现，不授真实安全。

- `SF-2025-ARXIV-2512-15716`；Daily2025-12-19补Dec18；2+2+2=6，exact-v1§3–4/6/Eq1/Alg1/T2–7，R43；仅SceneVideo geometry-v-overlap reference双载荷gap深入。保Wan2.2-5B/8ControlNet/8k+5k/64MI250/81后72+9、trainfuture-v-deploypast/Alg1break未闭/6clipPSNR18.04<2clip19.38、precisionCIwallSLO ND/全费，未核像素代码；PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2512-15621`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1§3–4/Eq1–18/Alg1–2/T1–3/D，R35；仅voxel SSM先warp-v-plan双head gap深入。保Mamba/Morton/SE2非SE3/2s→3s/8RTX5090/50ep/64state、proactive额外future支持/Fragmentary22.53<22.54/precisionCIwallSLO ND/全费，未核代码实机；PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2512-15493`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1§3–6/T1，R27；仅未见wall破对称→soft-v-hard几何偏置gap深入。保8Dprojective/causal同frameobjects/Jax2D/100或1000×128frame/10block8head24MV约1.5M/b128Adam5e-4、free-motion反侧、图95%CI独立层ND、HWprecisionwallSLO ND/全费，未核代码/真实control；PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2512-15036`；Daily2025-12-19补Dec18；2+1+3=6，exact-v1§3.1/Lemma1、4.4/5/Ass1–3/Th5.4/6–7/B必要，writer§31；仅sharedtransition/rewardfeature→value consumer gap深入。保finite realizable/POMDP Ldecodable前提、Eq38/40符号与支持未闭、27+8DMControl/1Mframe/5seed/10evalepisode与网络搜索异、HWprecision/总wall ND，全费，未核代码复现，不认证精确contrastive loss/PAC神经保证；PRE/SAVE/自读/actualPOST另据实际。

- `SF-2025-ARXIV-2512-09925` — Daily2025-12-12补Dec11；2+1+2=5/R22，R108 exact-v1 §3/4/5.1–5.4/6/T1–3/AppB117标准必要。唯一Ch25stage-specific先验-v固定几何/材质/光照消费gap局部深化；保16k+7k/8capture-v100render、仅albedo IID/GT scale、A450020G/1.5h与denseview/组件反侧及全费，不授真实BRDF/唯一解。未核像素/源码复现，完整PRE/SAVE/selfread/sole POST据本日。

- `SF-2025-ARXIV-2512-09164` — Daily2025-12-12补Dec11；2+1+2=5/R20，R65 exact-v1 §3.1–3.2/4–4.2/T1–3/limits与AppD人审角色标准必要。唯一Ch25尺度层append-v可见权重/合成细节gap局部深化；保8×4/32scene、约200参与者×相关72题非14400独立人、生成62.1s-v9.3s与render97.2FPS不同人口、texture失败/全费，不授真实微结构或无pop。未核图像素/复现，完整PRE/SAVE/selfread/sole POST据本日。


- `SF-2025-ARXIV-2512-09864` — Daily2025-12-12补Dec11；2+2+2=6/R12，R46 exact-v1 §3.1–3.3/T2/4.1–4.6/T3–6/8.1标准必要。唯一Ch25理解/规划MoT→video及训练GT-half-v部署自产action消费gap局部深化；保未来plan造CoT、四stage各64×80G/未披GPU型号总wall、openloop/longtail未闭与L2/语言反退/全费，不补flow符号recipe/真实闭环。未核实现复现，PRE/SAVE/自读/sole POST据本日。

- `SF-2025-ARXIV-2512-09929` — Daily2025-12-12补Dec11；2+2+2=6/R12，R53 exact-v1标准必要。唯一Ch25OWM真实动作扰动GT-vAWM固定target局部平滑/梯度planner消费gap局部深化；保Wall borrowed74-vreprod32、Push反退/goal调参非matched与全部sim/FT/规划费，不授新真transition/无偏梯度/全WM泛化。未核实现复现，完整PRE/SAVE/selfread/sole POST据本日真实层。
- `SF-2026-ARXIV-2607-10203` — Daily2026-07-15补Jul14；3+1+3=7，exact-v1 S3–9/S11/A1深入必要。仅exit-specific composition训练及task×encoder×metric×horizon诊断；保9task/3seed与cheetah8seed/任务反侧、quadruped硬件混杂、P1部分通过/固定P2失败/校准cartpole仍未过和全训练校准费用，不授普遍taxonomy、净速或自动可靠控制。未核代码/复现；真实PRE/SAVE/selfread/sole POST依后到本日canonical记录。

- SF-2025-ARXIV-2511-23429 — Daily2025-12-02补Dec1完整v1论文事件；2+2+2=6，R39/47日期与Nov26core分责、R51 actual §3–5/Alg1/T2–5/§6/AppD全部文字必要。只新披露合成/真实interaction资格→条件消费→Trigger耦合评价gap深入，不重计早core14B/NL/key/mouse/AR/recache/16FPS或第二family，不回填Nov26完整paper。保派生pose/caption非因果、judgeND/全人口/指标反退与四阶段/全KV重算费用，不授真实物理/长期/实时；未看视频/像素、核实现或复现。PRE/SAVE/POST依本日实际。

- SF-2025-ARXIV-2511-22039 — Daily2025-12-02补Dec1；sole R17 exact-v1 §3.1–3.3/Eq1–6/§4.1–4.4/T1–4/A.1–2必要，2+1+2=5；仅anchors/points直接sensor→trajectory条件occupancy表示gap深入。保calibration/egopose、finitecapacity、GT-v-predicted轨迹、换DINO/容量混杂、8H20与1–8秒定量/全费；不授无几何先验/反事实正确/真实安全，未核像素/实现复现；PRE/SAVE/POST依后到事实。

- `SF-2025-ARXIV-2511-21690`：Daily2025-11-28补Nov27，exact-v1 §3–5/7与AppB–D/E必要，6分/实际channel与接口gap深入。只trace-space/相机时间归一与适配/控制边界；保20%2D-only、每任务5demo、encoder主附版本冲突不采用、样本规模/硬件/warmup混杂与全费，未核实现/复现。 Same sole R17完整PRE通过；实际写后复核另记本日独立记录，不以本注代POST。

- SF-2025-ARXIV-2511-17481 — Daily2025-11-25补Nov24；2+2+2=6，R24 exact-v1必要复用，仅object记录/LLM轨迹提案与视频条件分责差额深入。保95pair-LoRA32-100epoch/三候选、4090-48GB原异常/压缩条件、CLIP非物理与20easy×2预算差及全费；未核像素/实现/复现，不授causal twin/唯一条件recipe或安全debug。完整PRE/POST仅本日实际层。

- `SF-2026-ARXIV-2607-04546` — Daily2026-07-08补Jul07，exact-v1必要主方法/对照/直接反侧，2+2+2=6；仅本段实际consumer差额深入，正文保未证边界与完整成本，不授普遍质量/物理/速度保证，未核实现/复现。root已实际核必要、唯一owner与完整PRE并授窄位，实际POST仅本日REVIEW后到事实。

- `SF-2025-ARXIV-2511-16484` — Daily2025-11-22补Nov21；exact-v1 §3–5/Eq1–4/T1–2、AutoencoderPerformanceAnalysis/T3–4，2+1+2=5，实例jointRGB/depth/pointflow codec→未来联合输出gap深入。保history截止/全遮挡mask消费者未齐、派生maskhead/OT口径与空集未闭、像素/codec反退和全费；不授无未来泄漏、严格causal或遮挡/物理安全保证，未核图像素/外部工具代码或复现。

- `SF-2026-ARXIV-2607-02403` — Daily2026-07-04补Jul03，2+2+2=6；复用root R62唯一必要/日期，作者仅goalcost外逐候选逐步inverse-cycle残差的planner消费者差额深入。保spread调权proxy非realizability、少实例/ATE-RPE与闭环分开、NWM口径冲突和全train/IDM/search/goal费用；未遍附录/代码/像素或复现，不授物理安全/全wall净速。root R75完整PRE授指定单段/注；作者实际SAVE/fullselfread后待root actualPOST，不预I/DAY。

- `SF-2026-ARXIV-2607-02431` — Daily2026-07-04补Jul03，2+2+2=6；复用root R63唯一必要/日期，作者仅真实近邻动作→WM合成buffer与actor两人口消费差额深入。保positive/negative选择-ventropy mix heuristic、B4linear/cap不冒bias保证、steps-vwall与原词项倒置/固定taskscene/人介入及GPU全费；未遍proof/代码/视频或复现，不授真实transition/全任务安全/净总费。root R75完整PRE授指定单段/注；作者实际SAVE/fullselfread后待root actualPOST，不预I/DAY。

- `SF-2026-ARXIV-2607-01537` — Daily2026-07-04补Jul03，2+2+2=6；复用root R58唯一S2–6必要/R59日期，作者仅初始误差/漂移/局部放大共同决定resense clock的差额深入。保simultaneous envelope条件、fullreset退driftonly、VNJEPA与synthetic/leadtime不同人口/2B2CE0反侧和校准感知全费；未遍proof/代码或复现，不授无条件有限样本、危险识别或真实动作安全。root R69完整PRE授指定单段/注窄位；作者真实SAVE/fullselfread后待root actualPOST，不预I或DAY。

- `SF-2025-ARXIV-2511-16049` — Avicenna，Daily2025-11-22补Nov21BJT；事前2+2+2=6，exact-v1 §3/4/T1–5/§6/Alg1–6/§7.2，标准后仅native角度occupancy/VQ时空表示→history预测或layout生成的独立consumer gap深入。保axis/shift/causal/CFG/揭mask未闭、nuScenes128与原数据Table2的32-beam冲突、量化/迭代/layout限制和全费；不采完整exact recipe/无泄漏、headline或驾驶安全。未核代码/图像素/运行，完整PRE/真实SAVE/fullselfread/sole实际POST以后到层，不预签。

- `SF-2026-ARXIV-2607-01531` — Daily2026-07-04补Jul03；2+2+2=6，直接消费root R22首次S2/S3/4/6必要域。仅ontology type/row uncertainty→probe/重开抽象的具体owner差额深入；保buffer/两次replay权限、single-run/异base/无组件消融与全部费用，不授隐藏state排除、精确世界或动作安全，未核代码/复现。root实际owner及本单段PRE通过，按确切修正保存；实际自读与sole POST只以后到本日事实，不预I。

- `SF-2025-ARXIV-2511-15409` — Socrates，Daily2025-11-21补Nov20；事前2+1+3=6，exact-v1 §2–6/AppA–C、Alg3/6/7/8/10实际必要，仅全trajectory新旧KL→同joint factorization/一致性与双向smoothing消费者gap深入。保新边缘加权/非独立local预算、known-density非学WorldModel、未来观测权限、Gauss-Markov/二阶closure与正定/矩条件；inactive约束无root反例、β0/crossG逆与hybrid资格不采完整配方/全收敛。未读全AppD–H/其余底层伪码/代码或运行，无本稿实测性能/CI不补造；outer/damping/积分矩阵全费保。currentv2改名只信号不回填，PRE/SAVE/fullselfread/同sole actualPOST以后到真实层计，不预I/DAY。

- `SF-2026-ARXIV-2606-32028` — Daily2026-07-02补Jul01；exact-v1 §3.1–3.4/4.1/4.3，2+2+2=6；root R27首次必要writer消费，仅低清preview/高分refine与DP消费预测高分帧编码（非两尺度直读）。保goal非action反事实/无state vision-only DP、actionloss回两支、5B/2B/4NFE与全费，不采物理真值/公平普遍净速。完整PRE已核；SAVE/selfread/POST以后到canonical，未跑生成/控制。

- `SF-2026-ARXIV-2606-32026` — Daily2026-07-02补Jul01；exact-v1 §3.2/4.1–4.4，2+2+2=6；root R14首次必要writer消费，只MPC真实transition/更新/reset接口；保每episode重置、有限buffer/预训练coverage、三seed50episode/适配延迟全费，不授lifelong/稳定/普遍低成本。完整PRE经root核，SAVE/selfread/POST以后到canonical，未跑控制器。
- `SF-2026-ARXIV-2606-31232` — Daily2026-07-02补Jul01；exact-v1 LDAD/joint loss/setup/concat与lambda对照，2+2+2=6；root R14首次必要writer消费，只真实观测latent差逆目标-v-shortcut接口，保四环境/ViT-Tiny/六层predictor/三层decoder、lambda两端退及全费。不授完整动作识别/物理因果/无代价；完整PRE已核，实际POST以后到canonical，未跑模型。

- `SF-2026-ARXIV-2606-31689` — Daily2026-07-02补Jul01；exact-v1 Benchmark Construction/Evaluation/Experiments，2+2+2=6；659例/153projects、shared265 state-only隐藏规则，copy同285例高overlap/零changed-field。只采用指标与证据条件分验，不回填current摘要30%或fullprogram结果，不由部分观测低分授计算/物理因果失败；未核实现/复现。

- `SF-2026-ARXIV-2606-27780` — Daily2026-06-30补Jun29；exact-v1 §3–7/9–11及8.3/8.5、仅correctness域AppA1–3/A5，2+1+2=5；sole R20首次必要、作者实际采用，仅node-edge双误差上界接口gap深入。不采GEAF普适界/actualrho增长/斜率与规划稳定；保代数必然/degreeproxy、Bitcoin退、拓扑迁移与sim非LLMtrace、未披总费。未全AppB/代码复现，PRE/actualPOST依本日REVIEW。

- `SF-2026-ARXIV-2606-27483` — Daily2026-06-30补Jun29；exact-v1 §3/5、C直接预算与D.1必要，原2+1+2=5，仅future-suffix/格式/on-policy成功估计接口差额深入。保q非反事实action Q、T7 post-only局部增益、普通RL与子任务反侧、小幅ground reward消融及全费；不授三阶段普遍必要、truth、防reward-hacking或净加速。未核实现或复现；sole实际POST另见本日REVIEW，未预签。

- `SF-2025-ARXIV-2511-14262` — Cicero，Daily2025-11-20补Nov19BJT；STICA有效AB/窄P复用，sole R389正式必要前2+2+2=6、R390 v1 S3/分调用S4.1–3/S5/A2由writer完整消费，仅categorical slots/静背景/动作条件dynamics→p/type关系加权policy-value读口gap深入。保4iter/5slots/16×8 onehots、logits L1 matching非永久物体、预测/想象非真实transition；WGW^T target→slot p_j、object间p_i p_j+(1−p_i)(1−p_j)、self正支持但soft p混合非真实causal标签。35M（AE6.5/dynamics15/policy6.5/value6.5），worldB64/T16、三Transformer10层/4head/256dim、imagB400/H15/LRworld-actor1e−4/critic1e−5/GAE.95、100K envsteps/64²/actionrepeat2或1/单A100约5天；precision/A100容量/实际optimizer-update ratio/seedCI/全wall-peak ND。八SafetyGym只return不测cost/failure、三OCVRL/10ep×1000/3runs±SD，PointGoal1 13.63<19.13、Goal2持平/Interaction.333及预算混杂保。全部encoder/decoder/matching/history/模型-imagination-actor-value/真实采集reset回归费，不采全网first/无随机探索、因果身份/安全或净速。未核Fig5/全图库/后版/代码或复现；完整PRE/SAVE/fullselfread/sole实际POST只后到真实层，不预签。

- `SF-2025-ARXIV-2511-11563` — Maxwell，Daily2025-11-18补Nov17；LARM exact-v1 §3–5/式1–4/T1–7/A3-A4正文必要，2+2+2=6，仅camera/state条件生成→派生对应/显式关节asset consumer gap深入，原P/联合日/current复用。保denseaux监督、相对state非物理量/已知jointtype、LoFTR+优化/RANSAC非零实例费、64view/5state与多part独立DoF、指标反退/真实独立支持及全部训练重建费；不采无监督/零优化、完整recipe/净速或真实动力学安全。未核A1全流程/T8每格/全部图像素、代码/实物或复现；PRE/原稿SAVE/fullselfread/sole实际POST只以后到canonical真实层计。

- `SF-2025-ARXIV-2511-09057` — Daily2025-11-14补Nov13；exact-v1§2–5/6.3/7，2+2+2=6，R14首次必要消费，VLMquery预测/视频decoder/双噪causalchunk与再编码反馈差额深入。保Qwen2.5VL7B/Wan14B、256query、BF16/960H200与stage2早停、多轮/15open及46planning仅想象、GPT4o/o3与全费；不采JEPA普遍免塌缩、真实因果/执行安全或SLO，未看视频像素/核代码/复现。PRE/窄位/SAVE/fullselfread/solePOST仅真实后到层。

- `SF-2025-ARXIV-2511-08086` — Daily2025-11-13补Nov12，exact-v1 §3–6/Table1/Fig6–8，2+1+2=5；sole R11首次必要，具体local/global支持gap深入。仅MJX真实state/8DMControl受限反证；保点零非全域无边、contact phase/rollout支持、Jacobian正则无显著预测增益/L1退步及全费，不授latent因果/真实物理普遍不稀疏或新架构最优。未用Nov14v2、未核代码/复现；完整PRE/精确位/SAVE/fullselfread/唯一sole实际POST仅据后到真实层。

- `SF-2025-ARXIV-2511-04769` — Daily2025-11-11补Nov10；[ReGen exact-v1](https://arxiv.org/html/2511.04769v1)§2–3/A1–3/A4.2必要，2+2+2=6，仅行为effect→候选scenario→FSM/simulator的方向差额。保LLMplausibility非因果、资产/失败分母不齐、手工转换/privileged30trace与局部指标反侧/全费；未核完整config、代码/视频或复现。真实PRE/SAVE/fullselfread/same solePOST只本日canonical后到，不预日级。

- `SF-2026-ARXIV-2611-00951` — nov04_daily_author，Daily2026-11-04窗Nov03，2+1+3=6。首次必要/事件/实际owner完整记录见RESEARCH E70，exact-v1 §II必要/III–V完整采用域与Prop1代入证明；仅re-lift每步旁路独立latent链后action-affine类须学policy工作点，非humanoid应用扩池。保state缺history/goal与state可识别但难学两侧、局部曲率只解释部分、one-step-v-slope-v-return不识别唯一因果，Hopper/多步及shift反退。原immersion定理在实际sampled系统未证、μ进nonlinear改类与detach改导数、有限sim/三seed/筛后共同未失败clip、hardware/dtype/总费ND及全部model/policy/诊断费用保留，不授所有Koopman失败或更准真实梯度。root实际Ch25 06219双段/actor交接与E70完整稿PRE授此一段/SF/本人note；本人真实SAVE并完整新增/直接两肩/note自读，待root actualPOST，不预I/DAY，未核代码/复现。


- `SF-2026-ARXIV-2610-41022` — Daily2026-11-03，2+2+3=7；exact-v1必要Source/R111 actualgap已独核，仅本日具名最小机制/条件，按root原精确双锚与段数SAVE+本人note；完整新增/直接双肩/本注自读后送唯一actualPOST。保直接反侧与全费，未核代码/复现。


- `SF-2026-ARXIV-2610-41273` — Daily2026-11-03，3+2+3=8；exact-v1必要Source/R104 actualgap已独核，仅GTshortcut/latent消费与free-rollout监督分验，两段+本人note，保直接反侧/全费。root原双锚SAVE，完整自读后送唯一actualPOST，未核代码/复现。


- `SF-2026-ARXIV-2610-41330` — Daily2026-11-03，2+2+3=7；exact-v1必要Source/R96 actualowner已独核，仅identified command→camera template与bodyagnostic depth条件，两段+本人note，保反侧/全费。root原双锚SAVE，完整自读后送唯一actualPOST，未核代码/复现。


- `SF-2026-ARXIV-2610-42146` — Daily2026-11-03，2+1+2=5；必要exact-v1 Source与R90 actualowner独核；仅noise→subgoal与独立forwardWM逆搜索三消费者，可达性/完整两级费用；保直接反侧与全部费用。root原双锚/段数+本人note SAVE，完整自读/唯一actualPOST以后到事实；未核代码/复现。


- `SF-2026-ARXIV-2610-40798` — Daily2026-11-03，3+2+3=8；exact-v1 §3–5/D/E/H/K及必要配置/人审由R44 Source独核，R70/R72 actualowner确认原NC未承permission-matched核心而撤回。仅固定scene/goal/action改permission的逐条件预测测量，保score方向≠exact、构造未来/未执行/ordinal与全费；不采LAR全recipe、payload或真实安全。root LeWM31716后原双锚≤2段+note SAVE，完整自读/唯一actualPOST以后到事实；未核代码/复现。

- `SF-2026-ARXIV-2610-42096` — Daily2026-11-03，3+2+3=8；仅 pathwise/span/minimal-support 条件识别接口；实际 soft routing/dense path 不继承定理，保预算与闭环边界。 Source已独核、R53 actualowner通过，root原双锚lease后SAVE；作者完整新增/直接双侧/本人note自读，待sole reader唯一actualPOST，不预DAY；未核代码或复现。

- `SF-2026-ARXIV-2610-38980` — Daily2026-10-31/Oct30，原2+2+2=6；作者实际读exact-v1 §3–5/7/B1/B2/B4/B5，root R45独立必要/core-counter通过、uniquev1/notice/Fri30组均核。仅newworld/normal-shuffled检索与合法walk harness分支，grid identity/dreaming人口/SWA反侧与全费近正文，不授物理泛化/持久真值/最短walk；未核实现/复现。按root双锚窄授真实保存、完整新增/直接双侧/本人注自读，待一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-24482`，Daily2025-10-30补Oct29，2+1+2=5具体gap深入；exact-v1 §2–4/AppB/C必要R218。仅合格ODE固定模型→reward/epistemic标量policy目标→测量/更新分责，保alltime校准/投影/理想argmax与PEmean不继承、RN=O(sqrt(I_N^3*N))需I_N=o(N^(1/3))才可据该界sublinear、average非lastpolicy。GP2080Ti10.8-v30.6min total与1.29-v4.55h per-episode分开，Mean更快/λ伤primary/同dynamics新reward另plan和全部测量/训练费保；未核源码/物理复现，不采全域正确/安全或一般3x，完整PRE/SAVE/自读/唯一POST据实际后到层。

- `SF-2025-ARXIV-2510-26782` — Daily2025-11-01补Oct31；消费Halley R143 exact-v1 §2–6/B–E/T1–4首次必要，2+2+2=6，仅projection上window全pair/跨trajectory几何producer深入。保deterministic非完全可观测、oracle额外GT、小MLP非linearprobe、10K定性非逐帧验收、损失/重构-probe反退、窗口重叠与quadratic/fulltrain费。不采真实最小state/永不teleport/生产，未二读全图视频/代码或复现；PRE/SAVE/selfread/actualPOST只实际后到层。

- `SF-2025-ARXIV-2510-26433` — Daily2025-11-01补Oct31；exact-v1 §3–5/T1–4/A–D必要文字，2+1+2=5，仅强pretrained消费者冻结参数但保输入梯度→producer/conditionpath暖起→共同适配差额深入。保VQcode非actuator/GTfuturelatent特权、8K非普适/全部随机反侧、probe与Ego/GT分项反退、jointcrop/不同反传成本、真实action另adapter/3K适配与30runs粒度未闭/全费；不采唯一因果/全部质量或净效率/安全，currentv2不填v1，未核像素/视频/代码/复现。PRE/SAVE/selfread/actualPOST仅实际后到层。

- `SF-2025-ARXIV-2510-23880`，Daily2025-10-30补Oct29，2+1+2=5；exact-v1 §3–7/AppA1/2，R76必要；仅对象prior局部提案/共同场融合与decoder分责，保stride无blend/无法对象分离、15scene重复views/CLIP边界与硬件身份未闭及全费，不采一致joint/物理或通用5倍；未核全部定性像素/源码/复现，currentv2不倒填。PRE/SAVE/完整自读/唯一POST只本日实际层。

- `SF-2026-ARXIV-2610-36662` — Daily2026-10-29/Oct28，2+1+2=5具体state metric差额深入；R88必要复用/作者§4.1–4.2采用及trainingprivileged actualowner核。RO Oct28 new475/uniquev1/25pComments无notice。仅behaviorgate→标准化后sqrt(g)距离/禁止再逐维标准化；保行为非causal/尺度不可辨/finitecandidate界、五主seed与附录单seed/全费，未核实现/复现。root授26040后两段/note，SAVE+selfread，actualPOST待独立reader。 后到行政同步：root R100实际POST已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2026-ARXIV-2610-36371` — Daily2026-10-29/Oct28，2+2+2=6，复用root R95首次必要；作者只核拟采用域、actualowner与完整肩部。官方CV Oct28new1002/uniquev1及当前Comments，无具名纠错/撤回/早稿信号。只采正文所限定条件身份/状态/消费者分责，保直接反侧、精确分布非保证与全部费用；未核全图视频/实现/复现。root授本指定两段+本人注，SAVE+selfread后待一次actualPOST，不预日级完成。 后到行政同步：root R102实际POST已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2025-ARXIV-2510-24546`，Daily2025-10-30补Oct29，2+1+2=5、公式/设计反侧深入；exact-v1 IV–VI/AppA，R56必要；仅神经逻辑辅助信号/概率资格分责，不采未闭正势/normalizer的LE-ELBO、Eq19原loss方向或完整recipe/物理因果保证。保旧RSSM/有限模拟/长horizon反退与全费，未核代码/复现，SAVE/自读/POST按实际后到记录。

- `SF-2026-ARXIV-2606-25421` — Daily2026-06-26补Jun25；[exact-v1](https://arxiv.org/html/2606.25421v1)§3–6/Eq1–5/T1–6/Limit/AppA/E必要，2+1+2=5，仅policy-proposition驱动cross-trajectory训练target；保onceprobe/同synthjudge非truth、异费/分域反退/noIL及真实stateauthority，不采onlinecurriculum/独占exploration因果或物理安全。未核代码/复现；root R35实际必要Source/actualowner/逐字PRE通过并授指定单段与本人note，作者已保存，自读及实际POST以后到记录为准。

- `SF-2026-ARXIV-2606-23296` — Daily2026-06-24补Jun23；2+2+2=6，IOI exact-v1 §3–6必要；仅canonical多view把显式extrinsics转learned映射，保GToracle更好/非lossless、IK/接触与真实evaluator限制和全费。未核代码/复现；root R11必要Source/PRE通过，实际SAVE/POST只据本日canonical后到层，不授日级完成。

- `SF-2026-ARXIV-2606-20104` — Jun20补Jun19；v1 §3–6/T1/Th1及A.1–6必要见A121，原2+1+2=5原同IDinverse反塌陷机制补全受影响深入。保bestconstant/不可辨/单帧与丢非控制信息、SIGReg反胜、λ单seed sweep、CEM5×5执行与模拟范围/全费；未核代码/实机/复现，PRE/SAVE/POST以后到。

- `SF-2026-ARXIV-2606-20545` — Daily2026-06-20补Jun19；[exact-v1](https://arxiv.org/html/2606.20545v1) §3–5、人审alignment、AppC/D必要，原3+2+3=8。Ch25已有Control/Evolution分母与state干预链充分，仅纠本人trace归因，不新I；camera/visible/hidden-return-judgeable支持与条件质量分开，proxy不授state真值/架构因果，显式memory非已验证修复。唯一reader§168本人trace/note PRE通过，root授该窄位；已保存待实际自读/独立POST，保条件权限/有限人审/全部费用，未核实现或复现，不授DAY。

- `SF-2026-ARXIV-2606-19836` — Jun20补Jun19，exact-v1 §2.1/3/4/T1/5及B1.3–4/B2/B3.1/B3.3必要见A96，2+2+2=6；仅failureseed→渲染observation/交通behavior双producer→posttrain支持分支。保common/rare/replay/interactive/withWM多轴反侧、IDM evaluation、一轮/58.3M多轮失稳，H100训练/Ascend910B工业/H200评测各自计费，未披具体RLrecipe不补PPO；未核代码/复现或部署安全，PRE/SAVE/自读/POST以后到为准。

- `SF-2026-ARXIV-2606-19889`，Jun20补Jun19；消费sole§118唯一必要，writer定点§3.2–3.3/5.3–5.4与actualCh25 targetindex/Beckmann/MWM完整邻接和MatrixGame交接，2+1+2=5，仅predcleanlatent沿tracker轨迹→prototype对应目标差额深入。保同sampleprobe/主input偏离原FM、self-positive/false-negative、T4prose冲突/T5反退、视觉proxy与全费ND；未核HTML缺失附件/实现/实机复现，不授真实物理/临床/LLM迁移，PRE/SAVE/selfread/actualPOST仅本日真实层。

- `SF-2026-ARXIV-2606-19729`，Jun20补Jun19；消费sole§82唯一exact-v1必要，2+2+2=6，作者独核Eq6行gauge并读actualCh25 Pinductor/PatchWorld/已知sensor完整前链与PLUME后肩、Ch26执行交接，只T/Z蒸馏sampler-v-obs评分-v-tree消费差额深入。保state-offset资格未闭、网络倍率非planner/控制deadline、负reward/不同baseline与十run/全费ND，不授Bayesbelief/物理保证；未核实现/复现，PRE/SAVE/selfread/actualPOST仅本日实际层。 sole§84完整PRE通过，SAVE/POST仅本日canonical真实层。

- `SF-2025-ARXIV-2510-19788` — Volta，Daily2025-10-24补Oct23；WorldTest exact-v1§3.1/4.1–4.3/5与readerR9，2+2+3=7。仅reward-free探索后采测试参数/预算与接口分责；保任务类型已知、517人/每题20的80th-percentile合成基线、模型枚举口径不合、25/43改善与18非改善、reset解释非因果及全费。不采当前版五模型/内部worldmodel真值/物理安全；未核代码/复现，实际各层按本日canonical。

- `SF-2026-ARXIV-2606-19476` — Daily2026-06-20补Jun19；[exact-v1](https://arxiv.org/html/2606.19476v1)§2/4/5/C3–4必要，2+2+2=6；只ICL可计算reward/BIG分账及temporalcoupling/BED条件，保Bayespredictive/masked-support/consistency与有限实验/全费，不采普遍不可能/最优探索或真实安全。未核代码/复现；唯一reader实际必要Source/actualowner/完整稿PRE§11通过，作者按原稿SAVE并完整selfread，sole§12真实正文/完整两侧/本人note实际POST通过，指定窄位生效释放；只行政同步已成层，不预DAY。

- `SF-2025-ARXIV-2510-15047` — Daily2025-10-21补Oct20；writer首次exact-v1§2/3/4.1–4.4/7，Lorentz R15 key，2+1+2=5，环境真值→thought状态监督接口深入。限Qwen/Llama与三text games，保random-coordinate collapse、初始policy/format筛选、更多SFT费用和stochastic限制；不采用内部belief即真实world model或物理安全，未核实现/复现。

- `SF-2025-ARXIV-2510-13454` — Banach，Daily2025-10-17补Oct16；writer exact-v1 §3–5/C1/D1–2/F与Hegel R35必要复用，2+2+2=6，仅cleanlatent选切层/3Dconsumer适配→generatedlatent交接差额深入。保伪3D非真值/平滑有序views、D1同wallclock仍consistency-only画质退/full非全胜、D2消费适配混杂、50epoch/LoRA8/搜索200–3200scene及全费；hardware未披，未核实现/复现，不授所有几何/净速，完整PRE/SAVE/自读/solePOST据canonical。

- `SF-2025-ARXIV-2510-13678` — Banach，Daily2025-10-17补Oct16；Hegel R4 exact-v1 S3–4/AppC唯一必要复用，2+1+2=5，仅3D-oriented render反馈/MVteacher外观蒸馏差额深入。保DMD2/CMC去除部分更高、WorldScore改frame/省camera/静态2000、600prompts/H20/ViPE相机分责、细几何镜面关节失败/4Dfuture与全费；未核实现/复现，不授动态worldmodel或真实几何，完整PRE/SAVE/自读/solePOST据canonical。

- `SF-2025-ARXIV-2510-13702` — Banach，Daily2025-10-17补Oct16；writer exact-v1 §3–4与Hegel R23含AppC必要复用，2+1+2=5，仅anchor featuremesh/latent projection与disocclusion completion差额深入。保估depth/median scale/固定pose FeatureNeRF、35of50替换、CO3D小类/文本four却列three、T2身份文本非全胜/坐站失败/430K训练与全费；未核实现/复现，不授任意几何真值，完整PRE/SAVE/自读/solePOST据canonical。

- `SF-2026-ARXIV-2606-17377` — Daily06-18补Jun17，2+1+2=5，消费root§45首次必要17377完整2–5/A,B所用收缩证明；仅partition值近似/共用action分责与Q差慢更新。保聚合fixedpoint非原MDP policy回报、非lumpable/heuristic、warmstart reset与探索/flat早期反侧/全费；不采完整Lemma1收敛或LLM/VLA保证，未第二Methods/代码/复现。root唯一REVIEW§56完整PRE通过，批准稿实际保存，作者完整自读；solePOST只后到真实记录，不预签。


- `SF-2025-ARXIV-2510-13809` — Banach，Daily2025-10-17补Oct16；writer exact-v1 §3–5/Eq1–3/T1–5与Hegel R23必要复用，2+1+2=5，仅consumer先校准→冻结consumer学习condition head差额深入；§3.2/3.3实际读回不第二Methods。保DINOv2/DepthAnything固定producer与随机head、freefall初静止/仅重力、500人工pairs/8A800/20+15+8h、head单独前置无效/T1多指标反侧/T2 L2.0299差.0294、异T2V-I2V及全费；未核实现/复现，不授70x/真实物理定律/控制安全，完整PRE/SAVE/自读/solePOST据canonical。

- `SF-2025-ARXIV-2510-12796` — Herschel，Daily2025-10-16补Oct15；消费Cicero R41 exact-v1 §3/4/B1–3/D首次必要，2+2+2=6，仅future视觉辅助训练/部署bypass与action消费者差额。保jointattention仍跑大backbone、6VA→2VA/单模态有限、Emu3-8B/Qwen2.5VL7B/NAVSIM8L20B48BF16与inhouse64GPU70M帧分设、query74.3/AR95或170/flow145ms非SLO、单frontcam/best6/4scontext反退及全费，不授实路安全。未第二Methods/代码/复现；PRE/SAVE/selfread/solePOST只canonical实际层。

本人注：`SF-2025-ARXIV-2510-14977` — Schrodinger，Daily2025-10-18补Oct17；exact-v1 §3/Eq1–9、4.1–4.4/T2–3，3+2+2=7。只共享pointlatent scene/固定已知条件与renderer消费，保静态ScanNet/RGBD信息/图像指标反侧/历史增长全费，不授actiondynamics、真实隐藏面或无限稳定。未看gallery/核代码或复现；实际PRE/SAVE/自读/solePOST见本日canonical。

本人注：`SF-2025-ARXIV-2510-14783` — Schrodinger采用；Galileo首次必要R6，exact-v1 II-A/B/E–H/III-A–D必要，2+2+2=6，仅privileged decoder监督→部署belief/进度差额。保intrinsics/预知track/mask、17M与35M不同训练、75lap及5/6flight/域外crash/全费；不授无图或安全保证，未核实现/复现，实际层见本日canonical。

- `SF-2026-ARXIV-2610-32965` — finish3，Daily2026-10-27补Oct26；N37 exact-v1 HTML§2及已恢复41p PDF窄域p11–13/23–24/27/38–40、soleR278必要，原2+1+2=5。仅独立sparse referencegroups-v-mainprefix、新duration与fixedcache condition/GT目标分责；保I2V短退、组合改动非memory独因果、VQ退/低composed、sparsejudge/human校准非真执行及全费。作者实际render/view p23表4，其他pixels/源码/实机复现未核；硬件precision/完整SLO未披，不扩oldreasoner/agentRL/WAM，不授真实state/无漂移/安全。PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2610-32177` — finish3，Daily2026-10-27补Oct26；N29 exact-v1 §2/4–7关键/C2–3/A6–7/C4配置必要，原2+2+2=6。仅geometry变量三角色/notation选择与想象消费，保referenceanswer训练reward、C3不补全content梯度、caption伪问答/real类别及CFG反侧/全费；visualproxy非actuation。TPUv6e→v5e/BF16+FP32master，2.5T为processedpositions非全监督token；未核pixel/code/复现，不授统一无干扰/真实物理或安全，PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2606-14892` — Daily2026-06-17补Jun16；exact-v1 §2–5/Alg1/6/E8/F6–8有限必要，原2+1+2=5，仅跨关系骨架的父域/聚合支持差额深入。保无条件any不采用、given graph、有限离散/有界/无跨实例confounding与精确优化、misspecification及全费，不授有限maxmin证书或真实控制；未核全证明/像素/代码/复现。root§104有限必要/actualowner/完整三件PRE通过，作者已真实SAVE并完整自读，root§106唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-16202` — Daily2026-06-17补Jun16；exact-v1 §3/Eq1–8/4/T1–3/6/A1/T A/B2–3/B5/E/T C必要，原2+1+2=5，仅每对象粗anchor/共享state-conditioned stiffness correction差额深入。保局部helper/heldout资格、T1非prior、post-anchor计时、openloop/预测CD非真实成功与全费，不授真实唯一材料/免CMA或物理安全；未核图像素/代码/复现。root§101有限必要/actualowner/完整三件PRE通过，作者已真实SAVE并完整自读，root§103唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2610-32978` — finish3，Daily2026-10-27补Oct26；N20 exact-v1 PDF §3–4/A3–4/B2–3/C必要/D2/E1–3采用域，原2+2+2=6。仅pregeometry固定relationcontract、zoneenvelope刚移与局部pose修正；保γ非truth/room可扩大、残余违约/text碰撞及visual稳定反侧、资产/LLM混效/导航scan非实机与全费。H100class一jobscene计时排render/settle，不同CPUbaseline非同硬件；未核全附件/像素/源码/复现，不授全physicalvalid/安全；PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2610-32977` — finish3，Daily2026-10-27补Oct26；N19 exact-v1 §3–4/A–D/F–H必要采用域，原2+2+2=6。仅semanticID/coordinate共用nativeposition与count-v-compatibility校正接口，保N>0/固定Nref、训练推理及梯度分配、camera伪位置、四类曝光与参数混效、LPIPS/人评/hand反侧及全费。GH200单denoiseforward不授E2E，训练硬件precision/batch/SLO未披；未核像素/源码/复现，不授worldphysics/任意动作，PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2610-32222` — oct27_resume_writer，Daily2026-10-27补Oct26；FINISH N5/R206 exact-v1 §4–6/A3/C/D/F/G采用域，2+2+2=6。仅candidate自历史forwardcomparison→偏好score与AF/VQ标签权限；保action差分身份/非free labels、flow局部空支持规则、nDTW非接触/score非概率、nominaldraw非FLOP、T5/7反侧/单policyseed与全费。未核全扰动/构造/实现或训练复现；PRE/SAVE/POST依后到。

- `SF-2026-ARXIV-2610-31983` — finish1027_author，Daily2026-10-27补Oct26；exact-v1 §2/3关键readout/4–5有效必要复用，R177 2+1+2=5（旧初6保原记录）。仅全clip关系物理probe-v-sameprefix原predictor检验，保pool/向量先ridge后norm、kinematicoracle/label置换重拟max、targetmoments可见性/跨geometry失败非信息不存在；synthetic双模型非闭环，不引AIforScience。未核全附录/源码或复现，全提取/校准/行为费保留；PRE/SAVE/POST仅后到真实层。

- `SF-2026-ARXIV-2610-31834` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.31834v1)§3.1–3.5/4.1–4.5/T2–6与§5必要，R173评分2+2+2=6。仅分阶段候选→检查→committed model与上游回退失效、外观/碰撞/共坐标交接；保固定graph、原轨迹replay非新policy、10视觉scene非replay分母、memory去除仍成功/预算不匹配、非全指标胜。完整成功判据/重复区间/全wall硬件费未披露；未核全工具代码/运行模拟或实机，不授形式安全或迁移；PRE/SAVE/selfread/solePOST依后到事实，不预签。

- `SF-2025-ARXIV-2510-07092` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.07092v1)，2+1+2=5，作者A80/A96唯一必要S2–3模型/完整futurestates/T2/训练推理/结论复用，采用独核以reader后到层为准。仅条件channel/均值指标运行点/可规划state分责；保20step samples1→20 PSNR22.63→24.88/SSIM.707→.762而LPIPS.137→.201/FID40.23→90.71，valtrainrow/†deadline后结果分开。Sampling32B200/LoRA32/23k/b1024，compression80epoch/b160/bf16trainFP32infer/teacherforcing非普遍下界，未来状态条件及全部资产/采样/回归费保。不采自主worldtruth/净速/控制安全，未核代码/像素/训练复现；actual落实仅本日canonical后到层。

- `SF-2026-ARXIV-2610-33169` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.33169v1) §3–7/A1–3/B1–3必要，2+2+2=6；仅view/action/camera共享token接口与区间顺序attention条件。保U构造未闭不补recipe/真实SE3、same-time与静态条件、伪pose/action反推、mixture非每例双标、500switch非零shot、bidirectional/causal分责、activewindow/judge代理与全费；不授真实action因果、22B纯效率、无限稳定或实现复现。sole必要/actualowner/完整稿PRE通过，实际SAVE/POST见本日ARXIV_MULTI/REVIEW。

- `SF-2026-ARXIV-2610-35636` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.35636v1) §3–6/A1/A5/Eq3–8/T1–3/Fig3–4必要，2+2+2=6，只tasklocal predictor mean-candidate goalcost与事实fit梯度域分责。保actionheldfixed/encoder禁planninggrad、normratio detached/no-ramp反侧、top1/TwoRoom反退、taskreset/oneAdam/buffer5、50pairedepisodes跨3/5seed但后续轨迹不同、severity聚合、latent/env时钟与全费；RTXPRO6000单replan非全链/“per solved”分母未闭不采净省。不授反事实校准、跨任务持续性、安全或实现复现。sole必要/actualowner/完整稿PRE通过，实际SAVE/POST见本日ARXIV_MULTI/REVIEW。

- `SF-2026-ARXIV-2610-33565` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.33565v1) §3–5/A2–4/B1–2/C2必要，2+2+2=6，仅SR排行不保failure-stage诊断/factor-boundary与独立近边界估计。保两closedloop各自后续action、BWM/DW05首GTchunk/adapter/state/60k非samecompute、全episode分母/unknown与stage reach、有限3/5policy/defined correlation、video/human判定、discover→freeze→新10ref及selected60pairs非总体/全部费用；不授内部原因、架构因果、真机鲁棒或实现复现。sole必要/actualowner/完整原稿PRE通过，实际SAVE/POST见本日ARXIV_MULTI/REVIEW。

- `SF-2026-ARXIV-2610-33894` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.33894v1) §3.1.2/4.1–2/B4/C1–2/D4/E1必要，2+2+2=6，仅整帧LPIPS的目标scale/背景混杂与candidate-side mask/coverage/reportability分责。保semantic adapter非同tokencontrol、5run/40clips/15gateout/6of8cells、modeldependent abstention非correctedrank、mask仅44–50%真liquid、1阶slosh非NavierStokes/area非volume、fixedcamera/phase非逐step及全费；不采A^-1/2为普遍定理、细tilt架构因果/通用physics/全部9scene或实现复现。sole必要/actualowner/完整原稿PRE通过，实际SAVE/POST见本日ARXIV_MULTI/REVIEW。

- `SF-2026-ARXIV-2610-31762` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.31762v1)§3/4.1及关键4.2反侧、5.1–5.2/T3、6与A.1–A.3必要，R173评分2+2+2=6。仅共享trainable层读出→当前policy+双端梯度futuretarget与maskcurriculum消费；保future只训练/非任意action条件dynamics、sample非episode split、latent干预训练observations/openloop及single正常ADE更低、CR/RxR反退和全encoder/latent费用。不采probe完整worldstate/唯一表示cause/实机SLO，未核全部B/C图像素/源码或复现；原三件PRE/SAVE/selfread/solePOST依后到事实，不预签。

- `SF-2025-ARXIV-2510-04390` — Arendt，Daily2025-10-08补Oct07；原6，直接采用root R465唯一exact-v1 III/Eq1–9/TI/IV/V必要，不第二Methods。仅先运动guidance、后动态Gaussian/语义特征重建与全帧静态对象edit的consumer分责；保相对softmax非membership、时间/速度与采样式未闭、单视/固定camera混杂、QAlign等画质反退/无edit和机器人效果独立gold及所有per-scene优化/阈值/渲染费。不采完整sampler、物理sim/action接口或实时净速；未核gallery/像素、仓库/backbone实现或复现。PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-06199` — Cicero，Daily2025-10-09补Oct08BJT；[DYMO-Hair exact-v1](https://arxiv.org/html/2510.06199v1)A131首次必要III–VII决定域/TI/AppIXC1–3/D3/E/F文字/G/H全部，2+2+2=6，仅固定state先验/动作空间对齐latent editing/后继consumer深入。保synthetic物理proxy/局部匹配分母、量化连续性/真实2wig与观察预算混杂、56view及约60min5步、毫米标定过力风险和全费，不采实时、人体安全或全域物理。未核全部参数/III–IV表数、图视频像素/实现/复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-07313` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.07313v1)，2+2+2=6，Jason R61唯一必要3.1–3.3/4.1–4.5/T1–5/A1–2/A4直接采用，不二Methods。仅训练RGB几何监督/固定heads新wrist读出与部署条件consumer；保SPC空集/z0未闭、无部署首帧非无wrist监督、Calvin D→D非未见、59vs86task与4.5inprogress隔离、真wrist4.00>生成3.81/66.7>53.3及8A800两阶段全费。不采完整metricrecipe/动作因果或替代sensor安全，precision完整时延SLO ND，未核图像素/代码/复现；整体PRE/SAVE/selfread/solePOST只实际后到，不预签。

- `SF-2025-ARXIV-2510-06209` — Cicero，Daily2025-10-09补Oct08BJT；[Drive&Gen exact-v1](https://arxiv.org/html/2510.06209v1)A111首次必要III–V决定域/Eq1–2/BPT/TI–II/V–VII及限制，2+2+2=6，仅固定条件下sameplanner分布sensor与绝对质量分责深入。保strict>全ties反例/未拒绝非等价、95%非硬ceiling/依赖power、layout与物理安全分责、开放环局部反退及全费，不采道路安全/真实ODD拓展或全因果。未核全图像素/视频/实现或训练复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-02484` — Meitner，Daily2025-10-07补Oct06；[Action Factors exact-v1](https://arxiv.org/html/2510.02484v1)§2–4/Thm3.1/Alg1/AppA/B1–3与B4直接caption由Boole R141唯一首次必要，作者只actualowner；2+1+2=5，action/no-op比值与任务闭包差额深入。保other-action负类非no-op、稀疏/global/normalizer条件、不可控任务变量/metric反侧及全费，不授实现已闭/完整因果state或控制收益；未核像素/code/复现。PRE/SAVE/POST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-04365` — Arendt，Daily2025-10-08补Oct07；exact-v1 IV-A/B/C/D核心/E与V/VI必要，2+1+2=5。仅合成历史内容/学习不确定性分别条件化未来预测；保一步variance非已闭最终后验、schedule-alone反退/缺u-only、oracle-best20/突然转向、两种A800标签与DDPM/DDIM质量/配置缺层及全费，不采完整recipe/实时或控制安全。未核全loss推导/图像素/代码或复现；root R18必要/owner/整体PRE窄授通过，作者真实SAVE/fullselfread后root R26唯一actualPOST通过，指定窄位释放；仅同步既成状态，不预DAY。

- `SF-2026-ARXIV-2606-14058` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14058v1)§3–5/Alg1–2/T1–3与C1–3必要，2+2+2=6，独立ego干预/响应与replan评价差额深入。保预选2636压力人口、64总slots、at-fault/地图/低速排除、异预算与replan反侧及全费，不授道路率/真实安全；未核图像素/代码/复现。作者唯一首备，jun16_review§66必要/actualowner/原完整段PRE通过并窄授，作者已真实SAVE，jun16_review§71已实际读回完整新增/两肩/本人trueH2注并soleactualPOST通过，窄位释放；本注仅行政同步既成结果，不预DAY。

- `SF-2026-ARXIV-2606-11396` — Daily2026-06-12补Jun11，supp_jun12；[exact-v1](https://arxiv.org/html/2606.11396v1)，2+2+2=6。B4限定必要/直接反侧/actualowner与唯一原两段，经唯一非writer jun12_review_finish §94 PRE通过并窄授；保proxy/数据资格、局部反退、全部费用与退路，不授真实后验、唯一因果、无损或安全；未核代码/复现。作者真实SAVE，唯一非writer jun12_review_finish §96已实际完整新增/两侧/本人注POST通过，精确窄位释放；仅行政同步既成结果，非DAY授权。

- `SF-2025-ARXIV-2509-22353` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1](https://arxiv.org/html/2509.22353v1)§3–5/E1–5/T1–3/A关键proof/B1–3/T4/C T5–6必要作者108→Einstein102实际采用，原2+2+2=6。只跨episode context与当前state估计、已学环境辨认与新环境transition支持分账；不采完整Th1/上下界大小决定机制/任意T严格改善。保KL选分支≠minTV的两query反例、理想有限iid前提、负KL/单位与样本预算原差额、各格反退/codec冻结口径和全费，未核全图/代码/复现或真实planning。Einstein106已actual整体PRE并依root委托现场明确新窄授；仅30100完整段/inline后、RSI13912完整首段前，本人注只真正H2后/现场24804完整首注前。作者118原稿真实保存并完整自读，护所有他文/他注/真实pending与已成态；Einstein108唯一非writer actualPOST已通过，本指定正文/本人注窄位生效且即时释放。仅行政同步既成，不第三研究/POST，不授DAY。

- `SF-2025-ARXIV-2509-24804` — Singer，Daily2025-10-01补Sep30；[DyMoDreamer exact-v1](https://arxiv.org/html/2509.24804v1)§2–4/T1、B/E1/T2/K1/K3/L必要，R70原2+1+2=5/R89有限必要通过。只过去差分动态posterior/完整z与imagined priors消费分责，保mask非任务因果/独立解耦、d条件印式差额、DDR归一不验完整运动、删模块共变/容量控制有限、逐游戏反退/median非最佳/Freeway特例及全部额外状态/编码/训练交互费用。未核全附件/曲线像素、代码/真实机器人或复现，不授普遍无损、净费或物理安全。A107原三项经Sartre R95整体PRE通过；root本轮独立新窄授后，Singer逐字真实SAVE并完整新增/直接两侧/本人注自读，交Sartre本项唯一actualPOST；Sartre R100本项唯一actualPOST已通过，整合即时生效且指定正文/本人注窄位释放；本尾仅同步既成事实，不第三研究或授DAY。

- `SF-2025-ARXIV-2509-26055` — root，Daily2025-10-02补Oct01；[GaussEdit exact-v1](https://arxiv.org/html/2509.26055v1)A33/R77必要，原2+1+2=5；ROI参数和局部/全景条件差额深入，A35技术原段经R99独立PRE后实际保存。保六scene/六prompt有限人口、CLIPdir印式与表范围/方向冲突不作定量证据、DINO小差无CI、初始quaternion/logit记号未闭及全阶段费用；不授动态/物理、全局最优或净时延。未核图像素、代码或复现；Helmholtz R105唯一实际写后通过，指定位释放；仅同步既成，不预DAY。

- `SF-2026-ARXIV-2606-09056` — Daily2026-06-10补Jun09，exact-v1 §3–6/A1–3必要，2+2+2=6；最近fine与尚coarsefuture共同条件及单层可decode层次接口差额。保GTfutureactions/高overlap筛选、cleantrain-vs-selfrollout、hierarchicalFramePack不稳/mirrored反侧、预算不同及约30minvsfullres11min/多33%pass和全费；未核视频图像素/代码或复现。jun10_review §76必要/actualowner/原literal通过，root窄授后作者真实保存，唯一非作者实际POST已通过，整合生效/窄位释放；仅行政同步既成状态，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-09803` — Daily2026-06-10补Jun09，exact-v1 §3–8/A–B/C总说明及C1必要，2+2+2=6；仅共享接口下replay/return表示选择反转与rawcontext基线。保八例返回/候选池非评测人口、K1异LR/固定steps非同FLOPs或resident、module不全不签bypass因果、crossjudge子集非真值及全费；未核图像素/代码或复现。jun10_review §69必要/actualowner/唯一literal通过，root窄授后作者真实保存，唯一非作者实际POST已通过，整合生效/窄位释放；仅行政同步既成状态，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-09507` — Daily2026-06-10补Jun09，exact-v1 §3–5必要，2+2+2=6；仅同步多view的time/view坐标与relativecamera条件、jointdenoise接口差额。保静态五view人口非可交互dynamics、Eq4扩维未闭不抄、组件归因/任意N/全attention费用及旧rig退路；未核图像素/代码或复现。jun10_review §67一次必要/actualowner/唯一literal通过，root窄授后作者真实保存，唯一非作者实际POST已通过，整合生效/窄位释放；仅行政同步既成状态，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-09828` — Daily2026-06-10补Jun09，exact-v1 §3–6/A1/A3必要，2+2+2=6；仅每3Dpoint native-latent直读与pixel更新移出readpath的差额。保C48/点数非总bytes、cache-read非完整rollout收益、静态过滤/动态不持久、质量反退、cachegrow与回写漂移及全费；未核图像素/代码或复现。jun10_review §66一次必要/actualowner/唯一literal通过，root窄授后作者真实保存，唯一非作者实际POST已通过，整合生效/窄位释放；仅行政同步既成状态，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-07304` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.07304v1) §3.1–3.3/4.1/4.3/4.5/T4、A/B/C.3/E必要，2+1+2=5，goal-convergent prediction-pair/causal actionquery并行horizon具体gap深入。保同轨迹terminal配对/negatives非真实互斥证明、不同encoder容量非纯机制因果、DROID三translation维/两模拟task/精细接触及全费，不授完整control/安全。root §22实际必要/date/owner/完整两侧/literal已核授本段+注，作者真实SAVE，待完整自读与三理论一批唯一POST，不授DAY；未核实现/复现。

- `SF-2025-ARXIV-2509-20358` — Aristotle，Daily2025-09-26补Sep25；本69 exactv1/日门/首次2+2+2=6，100→Einstein90首次有限必要通过。[PhysCtrl exact-v1](https://arxiv.org/html/2509.20358v1)§3–6/E1–10/T1–3/A–C/E11/T4–5必要；只模拟GT形变量监督预测粒子运动近似及轨迹→video消费分责。保stress省略/坐标与E11桥未闭、150K/160K/animation人口、12case/35人偏好非物理、nu弱/逆参数精度反侧与全部制备训练重建采样费用，不授完整solver/守恒/真3D或安全。未D其余演示/E–F旁域/图像素/代码/现实复现，v2不倒填。作者103完整原三项经Einstein92整体纯PRE通过；root本轮actualfresh独立新窄授，现按原技术稿真实保存，已完整自读新增、23126完整前段/standalone、GeoState完整双段及OccDirector外侧/binding、本人整注与六完整首保护组；限定检查通过，Einstein98本项唯一actualPOST已通过，指定正文/本人注窄位即时生效释放；本尾仅同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-02436` — Daily2026-06-03补Jun02，exact-v1 §3–4/Eq1–20/T1–4，2+2+2=6。仅非frame-indexed memory的camera-query训练监督及推理去辅助head/teacher；保teacher/pose代理、完整历史维护与剪枝费用、greedy保证未闭、translation/compact反退和单场景千帧边界。未核图像素/代码或复现，不授真实地图、全局最优、恒定总内存/净SLO或行动安全。R169首次必要/actual owner与原两段PRE通过；root已实际窄保存；R170唯一actualPOST通过，指定位I生效。

- `SF-2026-ARXIV-2606-01600` — Daily2026-06-03补Jun02，exact-v1 §3–5/Limitations/B–E必要，2+1+2=5；R119必要/actualCh25具体差额/原单PRE通过，root实际保存，唯一非writer实际写后复核R121已通过，整合生效。仅可行性改变completion方向、不可行/有害区分及返回/拒绝/NA分母；保编辑图、180对分层人审、抽20帧、judge细物理弱一致与被拒视频排除条件，不授真实执行/闭环安全或净性能，全部费用保持。未看像素/代码或复现。

- `SF-2026-ARXIV-2606-03159`：Daily2026-06-04补Jun03；exact-v1 §2.2/3.1/4.2–4.3/5.1–5.3/6/9.4必要，2+2+2=6具体sensor-renderer session/chunk边界差额深入。保simulator提供状态/模型仅派生观察、pre/post-fetch不同反馈预算、cache时序/全费与501场景20s/533ms/4m近录制轨迹人口，排名非真实世界/安全保证；少步/GB300 FPS非全链deadline。未核图像像素/代码、全部WAM/fixer或复现；R50首次必要Source/正式6分/actualowner/原两段PRE通过，经root本轮精确新窄授已真实保存；R51唯一实际POST通过生效/窄位释放；仅行政同步既成，不第三技术或授DAY。

- `SF-2026-ARXIV-2606-00267` — Daily2026-06-03补Jun02；exact-v1 §3–4/6/B.6/D.4–5/F必要域，2+2+2=6。root首备，jun03_next_reader R79首次必要Source/actual owner/原单段PRE通过；仅局部noise压力提案与独立风险频率分账，保base支持、VLM reward hacking/局部搜索、预算与有限策略改善边界，不授物理或安全保证。未核图像素、完整Eq8实现、代码或复现。root按原单段实际保存并完整局部自读，R81唯一非writer实际新增/完整两侧/本人注POST通过生效；仅同步既成结果，不预DAY。

- `SF-2026-ARXIV-2606-00299` — Daily2026-06-03补Jun02，exact-v1 §3/4.1–4.4/T1–2/5必要域，2+2+2=6；root首备、jun03_next_reader R70必要/actualowner/原单段PRE通过。只采完整前景cache到normal软条件化与appearance分责，保隐面/给定运动非事实与物理transition、训练推理域差/LoRA/评价反退/全费，不用v2样本或绝对零歧义。未核图像素、代码或复现；root原稿真实保存并完整自读，独立R73唯一实际新增/完整两侧/本人注POST通过生效；仅同步既成，不预DAY。

- `SF-2025-ARXIV-2509-13095` — Socrates，Daily2025-09-18补Sep17；[exact-v1](https://arxiv.org/html/2509.13095v1) §3–6/A.1–2/B.1/B.4/C.1/C.3–5有限必要，2+2+2=6，作者463首备→Helmholtz371一次actual采用。本次仅独立agent模型按顺序消费预测意图的因子化/通信关键路径差额深入；保累计payload非线性、时间索引/actorloss未闭、六agent改action-only、singleA6000局部用时与实机动捕/低层控制/全部费用，不采完整优化recipe、单调最优/普遍效率或安全。未核图视频像素、代码/复现或后版全史；原三项经Helmholtz378纯PRE通过，root本轮fresh独立新窄授后按原技术稿真实保存；Helmholtz383唯一actual完整新增/直接完整两侧及fence/bindings/本人注POST已通过，I49生效且本指定窄位释放；本尾仅行政同步，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-02372`：exact-v1 §3–4/C2–3必要；2+2+2=6，实际执行transition/EMA特权训练与student部署分责，保专家先验、DeltaF1非full-state和局部成本条件，未核实现或复现。 Source/逐字PRE独立通过，root实际保存；非writer真实完整写后复核已通过（SUP_RESUME_REVIEW_20261024 R16）。
- `SF-2026-ARXIV-2606-02388`：exact-v1 §2–4.7/Alg1/Limit/A1必要；2+2+2=6，同policy辅助next-observation训练并不增加推理想象环；因果attention非stop-gradient，保CE低于vanilla及局部profile非零，未核实现或复现。 Source/逐字PRE独立通过，root实际保存；非writer真实完整写后复核已通过（SUP_RESUME_REVIEW_20261024 R16）。

- `SF-2026-ARXIV-2610-30814`（Experimental）：[精确v1](https://arxiv.org/html/2610.30814v1)；采用命题、必要方法/对照及反侧见[Oct24 Source](../../papers/2026/10/_sources/daily-20261024/SOURCE_WORLD_ACTION.md)。Source与精确PRE独立通过，root已实际保存，非writer实际完整写后复核通过（Oct24 REVIEW R11/R15）；未复现实验。

- `SF-2025-ARXIV-2509-14460` — Aristotle，Daily2025-09-20补Sep19；[exact-v1](https://arxiv.org/html/2509.14460v1)§III–VIII/Eq1–6/Alg1/TI–II必要，2+1+2=5，Einstein§64准入/联合日与§74必要核心实际通过。仅视觉trace→受约束离散图/图上oracle存在路径/localizer与实际执行分责；保已标action/role与interchangeability、式1两约束不等价、分裂/连通反侧、各method节点人口/GT事后验路及全部费，不采任意worldmodel/全局最优/物理成功，未核实现或复现。原三项Einstein§80纯PRE通过，root本轮actualfresh完整正文/真正notes侧组后明确独立窄授；现仅原单段/独立marker及本人注真实保存，已实际完整selfread新增、直接完整两侧/外侧binding及本人/全部受保护相邻注，Einstein§84唯一非writer实际完整新增/直接完整两侧及binding/本人注soleactualPOST通过，本指定窄位即时生效释放；仅行政同步，不授DAY。

- `SF-2025-ARXIV-2509-12531`：精确v1 IV/V-A样本效率反侧/V-B/Fig4/VI，2+1+2=5；author200首备/reader174一次必要采用。仅按shift类型验视觉encoder适配范围的差额；保DINO驾驶strong冻结更好、三seed/自身90%门非同质量、128²/224²/容量/预训混杂和全部训练评估费，不采普遍样本效率/物理安全。未核全UMAP/attention/代码或复现。Helmholtz189纯PRE/root本轮新授后原三项实际保存并完整自读；Helmholtz199唯一actual完整新增/两侧及本人/相邻注POST通过，I30生效、指定窄位释放，仅行政同步，不授DAY。

- `SF-2026-ARXIV-2610-29088` — Daily2026-10-23，Oct22公开；SOURCE_WORLD2.md W4必要exact-v1/actual owner及逐字PRE经独立oct23_live_org通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_org已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-30125` — Daily2026-10-23，Oct22公开；SOURCE_WORLD2.md W2必要exact-v1/actual owner及逐字PRE经独立oct23_live_org通过，沿原5分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_org已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-30129` — Daily2026-10-23，Oct22公开；SOURCE_MULTIMODAL3.md P7必要exact-v1/actual owner及逐字PRE经独立oct23_live_arxiv通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_arxiv已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29915` — Daily2026-10-23，Oct22公开；SOURCE_MULTIMODAL3.md P1必要exact-v1/actual owner及逐字PRE经独立oct23_live_arxiv通过，沿原5分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_arxiv已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29408` — Daily2026-10-23，Oct22公开；SOURCE_MULTIMODAL.md V8必要exact-v1机制/评价/反侧及actual owner/逐字PRE经独立reader通过，沿原6分。root只按准许窄位保存，保全部费用/适用边界和原有效正文；未核完整artifact或复现，独立reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-28827` — Daily2026-10-23，Oct22公开；SOURCE_MULTIMODAL V2必要exact-v1机制、评价和关键反证/actual owner/逐字PRE经独立reader通过，2+2+2=6。root仅保存原准许窄段，保全部费用/边界及原论点，未核全部artifact或复现；独立reader完整核新增、直接两侧和本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29435` — Daily2026-10-23，Oct22公开；root首准备ROOT_SOURCE R1必要exact-v1原域与actual owner/原单段PRE经非作者reader独核通过，3+2+2=7。只按其修正精确锚实际保存，保限定命题、直接反侧和全部费用；未核全部附件/artifact或复现。独立reader已完整核新增、直接两侧与本人源注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-24285` — Daily2026-10-21/Oct20；exact-v1 §3–7/A.3/B/H必要域，2+1+2=5；core A50作者稿和非writer AG-Review-32必要Source/actualowner/完整PRE原样通过。root唯一writer在24976完整预测演化段后/22530 standalone marker前保存核准单段/唯一marker。保recorded future force非事前motion、同sensor/tracker短预测及VAE/staticgel反侧和全部费用；未核代码/复现，root已完整邻接自读，AG-Review-34唯一非writer actualPOST实际通过并生效释放；不授DAY。

- `SF-2026-ARXIV-2610-24372` — Daily2026-10-21/Oct20；exact-v1 §3–6/B.1/C.1必要控制，3+1+2=6；core A48作者稿及非writer AG-Review-30 Source/actualowner/完整PRE原样通过，root唯一writer只在05891完整段后/control-relevant监督前保存核准单段。保matched DV仅离线排序、预测/evaluator联合变化、web反侧与全部费用；未核代码/复现。root已完整邻接自读，AG-Review-34唯一非writer actualPOST实际通过并生效释放；不授DAY。

- `SF-2026-ARXIV-2610-25276` — Daily2026-10-21窗Oct20；Holo4D exact-v1必要§3–5/A及B，2+1+2=5；只持续point/queryappearance与targetdepth条件接口，保validity非occlusion、geometry/backend反侧与完整费用。core作者必要层及agent AG-Review-18有限资格/Source/actualowner/原完整PRE通过，root唯一writer已存原单段、marker/本注并完整两邻自读；AG-Review-21已实际核完整新增/直接两侧/本人注，唯一非writer actualPOST通过并生效释放；不授日级/实现/复现。旧submitted/response仅内部稿cue，未授全球first，具名早公开原件到达再重开。

- `SF-2026-ARXIV-2610-25013` — Daily2026-10-21；[NGC exact-v1](https://arxiv.org/html/2610.25013v1)§4/5.1/5.3–5.5/6，3+1+2=6。只冻结predictor后的邻域图cost分支，保三独立graph/problemsets与plannerseed、oracle单组/单seed、NGC-E部分收益、无向/接触失败及全部制备/运行费；未核code或复现。reader R141必要Source/实际owner/完整PRE通过，root按“不能复现全部收益”修正保存并完整自读两侧，非writer实际写后复核R143已通过并生效释放，仅行政同步，不预日级验收。

- `SF-2026-ARXIV-2610-25861` — Daily2026-10-21、Oct20窗；[exact-v1](https://arxiv.org/html/2610.25861v1) §3.1–3.4/4.1/4.3–4.4必要，2+1+2=5。只静态平面world-coordinate RoPE与首帧footprint known/new节奏；保首帧代理非后来真可见性、全骨干finetune/knownness费用及真实3D边界。core A16/非writer R127必要Source、actualowner、完整PRE通过，root据具名授位原样真实保存并完整自读新增/直接两侧/本人注，待一次actualPOST；未核code/复现，不预日级。

- `SF-2026-ARXIV-2610-26811` — Daily2026-10-21/Oct20窗；exact-v1 §3.1–3.2/4/5.1–5.2/B/C，2+2+2=6，仅settled rule与rendered-feedback回写的相容门及same-visible hidden-state twins；保规则与expected同源、17例有限人审、PairFollow/Strict不混与全费。不授未知物理或开放安全；reader R59必要Source/owner/PRE通过，实际POST另见本日REVIEW，未核代码或复现。

- `SF-2026-ARXIV-2610-26855` — Daily2026-10-21/Oct20窗；exact-v1 §3/4.1–4.3/6.1/6.3，2+2+2=6，仅共享camera/native-skeleton条件格式及dataset-zero-shot边界。reader R49必要Source/owner/PRE通过，视觉保真/运动视角措辞已收窄；实际POST另见本日REVIEW，未核代码/复现或物理安全。
- `SF-2026-ARXIV-2610-26844` — Daily2026-10-21/Oct20窗；exact-v1 §3.1–4.2/5.2–5.4/C.3/I.2，3+1+2=6，仅有限边缘覆盖下goal组合与oracle分层诊断，不采用严格support/普遍失败或唯一因果。reader R50必要Source/owner/PRE通过；实际POST另见本日REVIEW，未核代码或复现。
- `SF-2026-ARXIV-2610-26845` — Daily2026-10-21/Oct20窗；exact-v1 §2–4/T1–3/B.4，2+1+2=5，仅generated imagination进入语言决策训练，任务模拟反馈非实体反馈；保混合格式/另训对照/长horizon反退与全费。reader R52必要Source/owner/PRE通过，模拟限定已落实；实际POST另见本日REVIEW，未核代码或复现。

- `SF-2026-ARXIV-2610-26979` — Daily2026-10-22，[Latent Projection exact-v1](https://arxiv.org/html/2610.26979v1)必要条件推导、action-free拟合/原predictor消费及任务/正则反侧，2+1+2=5。只采用冻结表示下cost子空间分支；保精确Gaussian/Markov/normal附加条件、behavior支持、任务信息损失/接触反退及全费，不授可达、独立不确定性校准或安全。作者E44/reader R144必要Source/唯一owner/PRE通过；真实写后核验见当日REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-26903` — Daily2026-10-22，[Beckmann World Models exact-v1](https://arxiv.org/html/2610.26903v1)必要source endpoint/自产prefix、paired variance分解及匹配暴露/规划反侧，2+1+2=5。只采用输入位置与监督支持的差额；保多模态收缩、日志非counterfactual、反退/无明确执行收益及全费，不授理论认证神经收敛或one-call安全。作者E43/reader R143必要Source/唯一owner/调整位置PRE通过；真实写后核验见当日REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-27387` — Daily2026-10-22，[AIM exact-v1](https://arxiv.org/html/2610.27387v1)必要explained information/条件上界、采集算法及主要反侧，2+2+2=6。只采用动作条件的数据支持与主动采集分责；保同分布CMI、固定state/精确密度bandit条件、物体后果与单reward反退及全费用，不授顺序RL单调或物理安全。作者E42/reader R142必要Source/唯一owner/PRE通过；真实写后核验见当日REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-28074` — Daily2026-10-22，[Slot-JEPA exact-v1](https://arxiv.org/html/2610.28074v1)必要 reference basis/mask 消费、refresh 与 UOT/规划反侧，2+2+2=6。只采用同 slot bank 的表示合同；保非物理 ID、goal/warmup 权限、障碍地图依赖、模拟机器人及完整费用，不授总内存比例或避障证明。作者 J6/reader R128 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-27851` — Daily2026-10-22，[LaLa-World current-v2](https://arxiv.org/html/2610.27851v2)必要 schema 文字化、CEM/数值执行及 substep/数据支持反侧，2+2+2=6。只采用共享 LM 的条件表面；保非可逆动作编码、短 horizon/离线数据、RAE 多因素及完整费用，不授任意语言控制、long-horizon 或物理安全。作者 J5/reader R125 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-28613` — Daily2026-10-22，[PhysCanvas exact-v1](https://arxiv.org/html/2610.28613v1)§3–4与codec/RM/真机对照必要域，2+2+2=6。仅共享codec不合并真值、WM保真实成功/失败与policy偏好成功分责；保同源StateRM/少量batch相关非episode校准、q为command、EventF1/Bottle反侧及全部费用，不授接触力/真joint/动作安全。作者E21/reader R79必要Source/具体owner/PRE通过，实际位在旧独立marker之后，actualPOST另见本日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2610-28631` — Daily2026-10-22，[AEON exact-v1](https://arxiv.org/html/2610.28631v1)§3–5/A/C/E必要域，2+2+2=6。只冻结videoprior输出→可训练几何decoder后半→时间primitives的接口；保几何teacher/标注费、无matched RGB-cascade、恒速/opacity非action物理、窗口/未见孔洞与future fusion边界，不授实时全链或控制安全。作者E19/reader R72条件Source/具体owner/PRE通过，actualPOST另见本日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2605-30100` — Daily2026-05-30补May29，2+1+3=6；exact-v1必要Source/当前owner/A45原PRE经reader R80通过。只固定规则/不同action分布下exact-state诊断。保75字段排重复历史、全词表≠组合支持、game分割与precision/容量/搜索共变及全费。未核实现/复现。root明确授本单段+本人note，已真实保存，唯一reader R82实际完整新增/直接两侧/本人注POST通过并释放。

- `SF-2026-ARXIV-2605-30880` — Daily2026-06-02补Jun01；[exact-v1](https://arxiv.org/html/2605.30880v1)§3–5/H/J/K/Limit，7分。render-only residual的fidelity/控制反转，不采原始字符串坍缩解释、全planner零LLM或普遍优越；保有限replay/隐藏状态不唯一、LLMDirect parity与全部费用。root R10日证/准入、R17必要Source/实际owner/逐字PRE通过并授本一段+本人注；root R18已实际完整新增/直接完整两侧/本人note及两层限定diff-check POST通过，第4/5真实整合生效、各窄位释放；仅行政同步，不第三Source/PRE/POST，未核代码/复现。

- `SF-2026-ARXIV-2605-26519` — Daily2026-05-28补May27；作者实际[v1](https://arxiv.org/html/2605.26519v1)§3–5/C/F/J，current-v2必要核心逐项比仅引文/重复词修正、不记May新事件，2+2+2=6，pair-relative边与全局聚合具体长期差额深入。6×48GB/BF16/4–32训练views、1000frame主测与eventualdrift、target/loss共变及所有bank/拒绝/reset/bridge费保持；confidence不授可靠性、非完整map/dynamics/控制。reader必要Source/owner/逐字稿已实际通过，root授Mem3R完整两段后本单段及本人注，作者已保存待唯一实际POST；未核实现或复现，不预DAY。

- `SF-2026-ARXIV-2605-26316` — Daily2026-05-28补May27；本日独立reader实际[E³C exact-v1](https://arxiv.org/html/2605.26316v1)必要机制/评价/反侧及当前owner，2+2+2=6几何与ego条件差额深入。仅静态点云外观载荷与离屏关节/手腕persistent token分责；保给定futurepose/camera非预测、mostlystatic/SLAM标定依赖、非真实观测与外观漂移、完整制备/训练/生成费，不授物理dynamics/行动安全。未核artifact/复现；root授VerseCrafter两段后本单段与本人note，实际POST见本日SUP/REVIEW，不预DAY。

- `SF-2026-ARXIV-2605-23345` — Daily2026-05-26补May25；[SCOPE exact-v1](https://arxiv.org/html/2605.23345v1) §3–5/T1–4，2+2+2=6，local discrete/continuous条件通路具体差额深入。保Gemini telemetry→text混杂、同telemetry消融、5s/合成初帧与texture/geometry边界和全费；不授persistentstate/physics/安全。指定reader Source/actualowner/逐字PRE通过，root授本两段及本人注，指定reader已实际重读保存正文、完整直接两侧与本人注，唯一非writer POST通过，窄位生效释放；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2605-23025` — Daily2026-05-26补May25；[World Machine exact-v1](https://arxiv.org/html/2605.23025v1) §3–5，2+1+2=5，跨epoch latent-state回写训练接口具体差额深入。保Toy1D两层state128、浅预测弱/协议不稳、15protocol与9600配置单次剔除发散不同人口、多次遍历成本；无真实多模态/LLM省费或control充分性。指定reader Source/actualowner/逐字PRE通过，root授本两段及本人注，指定reader已实际重读保存正文、完整直接两侧与本人注，唯一非writer POST通过，窄位生效释放；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2610-23127` — Daily2026-10-20窗Oct19；2+2+2=6，exact-v1 §3.1–3.4/4.1–4.4及必要A.4/C.1–C.2/B边界见ARXIV_SYSTEMS§9.6。原Source作者oct20_systems_resume据root已实际非作者必要Source/owner独核授权，比较本章abstraction×timescale与latent dynamics后写最小两段：单步D与期望successor分责，保Markov/确定性条件、非完整分布/精确时钟、短MPC与完整费。本人写后局部自检；root已实际完整读新增、完整直接两侧及本人注，非writer POST通过、窄位释放，本注仅行政同步，不授DAY/实现/复现。

- `SF-2026-ARXIV-2610-23156` — Daily2026-10-20窗Oct19；2+2+2=6，exact-v1 §3.1–3.4/4.1–4.4/6必要原证由oct20_author_resume非Source作者实际独核。只采SE(3)直接作用等变object latent的保形/免逐步重编码；保decoupled更快反侧、构造零误差非物理、rigid/低动态/未观测物性、感知费用与真机有限trial。实际比较本章固定链运动学/latent dynamics，最小两段新增；root授窄位，本人已实际完整顺读新增、直接两侧及本人注，root已实际非writer完整读新增、直接两侧及本人注，POST通过、窄位释放，未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2610-23615` — Daily2026-10-20窗Oct19；2+2+2=6，exact-v1 §3.1–3.5/4.1/4.3–4.4/6/A.3必要域由oct20_author_resume非Source作者实际独核。只采goal端梯度与预测动作→forward下一步一致性，保独立防collapse、12组合消融、vectorized计时/25步执行及固定horizon/OOD/真机未验。实际比较learned intent-to-action law与inverse-cycle既有正文，补训练组合接口而不重复search amortization；root授新两段窄位，本人已实际完整顺读新增、直接两侧及本人注，root已实际非writer完整读新增、直接两侧及本人注，POST通过、窄位释放，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2610-23423` — Daily2026-10-20；exact-v1 §3.1–3.4.2/§4 Tables2–4/B评价定义，经root必要Source非作者独核，2+2+2=6。仅采world rollout与observer解耦、多rig图依赖和同步参照；校正每rig八相机而非八rig。保生成/真实reference分账、inactive复制、类别union非身份/物理与全部费用。root写一段及本注，非writer oct20_systems_resume已实际完整新增、直接两侧及本人注POST通过，末注仅行政同步；未核代码或复现，不授DAY。

- `SF-2026-ARXIV-2610-23795` — Daily2026-10-20；v1 §3–5、Tables3–5必要域，2+2+2=6，具体差额加深。只采变长plane pool写入/替换及几何反馈，保concat反侧、静态支持/增长/pose/费用。独立必要Source通过，root新增正文经非writer oct20_systems_resume实际完整新增、直接两侧及本人注POST通过，末注仅行政同步，未核实现/复现。
- `SF-2026-ARXIV-2610-23542` — Daily2026-10-20；v1 §3–8必要方法、配对控制与oracle反侧，3+2+3=8。只采execution-before-memory评价边界，不采部署修复/内部记忆归因。独立必要Source通过，root新增正文经非writer oct20_systems_resume实际完整新增、直接两侧及本人注POST通过，末注仅行政同步，未核实现/复现。

- `SF-2026-ARXIV-2605-16137`：[exact-v1](https://arxiv.org/html/2605.16137v1)，Daily2026-05-19补May18；§3.1–3.4/Eq1–16/§4/T1/3/4/A/B1/B2/Al1/C端点必要，独立Source/date通过，2+2+2=6。保pose-only/fixed identity与corrected-subscene交接、sparse SDF/同源Float/沉桌反侧、AwT99.4持平与endpoint冲突，不授动力学、硬验证或训练recipe；未核实现/复现。

- `SF-2026-ARXIV-2605-14937` — [Slot-MPC exact-v1](https://arxiv.org/html/2605.14937v1) §3–4/Eq1–11/T1–4/A/B与必要C/D/E1，2+2+2=6，planner查询/表示与离线支持接口差额深入。保BC示教、Hungarian距离非可达性、MPPI/梯度horizon预算不匹配、OOD假说/无support保证、MetaWorld MPC零增益、DINO分辨率/容量混杂与完整费；未核实现/像素/复现。

- `SF-2026-ARXIV-2605-11596` — Daily05-14补May13；exactv1 §4–6/A/B/C必要，2+1+2=5，teacher先恢复/固定window rollout distill具体gap深入。保私有预训与VAE重训、条件/预算不同、初始化/展开/CFG反退、T5schedule未闭、VGGTproxy与生成FPS/控制分责、全费；不授在线Recovery/分钟定量/真实驾驶安全，未核代码/复现。root实际Source/date/owner/A19逐字PRE已通过并授本单段/独立marker/本人注窄位；作者已保存；root已实际非writer完整新增/直接完整两侧/本人注POST通过，窄位释放；本注只同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-10434` — Daily2026-05-13补May12；partialraw内完整必要§3–4.3/4.5/结论实际读，2+1+2=5。只视频state/processQA与采样/本集挑权边界，不采内部reasoning/全gold/通用权重或control保证；全费用及statefeedback退路近文。未读全附录/核实现/复现；rootR12必要Source通过，逐字PRE/窄写许可已通过，正文/marker/本人注真实保存并作者完整局部顺读；root R18非作者实际POST通过，窄位释放。 本次仅同步已成事实，不重写机制或认证实现/复现、全覆盖或整日Gate。

- Daily2026-05-09补May08：2605.06298v1§2/3.1–3.3/4.1–4.2/5/AppE必要，5分Source R15通过；仅MovingMNIST/PhyWorld的INR-weight state与可编辑性/准确性取舍，不采用WeatherBench科学应用、严格disentanglement或未闭loss。未核实现/复现；唯一MULTIMODAL-WORLD-MODELS。

- `SF-2026-ARXIV-2610-22343`、`SF-2026-ARXIV-2610-22311`、`SF-2026-ARXIV-2610-22312` — [Daily 2026-10-17](../../papers/2026/10/17/README.md)，必要exact-v1 Source分别见REVIEW R9.7、ORG_A Velox、ORG_B S18。保尺度外部校准/重建非预测、几何资格/旧KV与路由成本、valid人口/Copy及非内部算法边界；未复现，实际非作者写后复核已通过（本日REVIEW/ORG_A及root接纳）。

- SF-2026-ARXIV-2604-19747 — Daily2026-04-23补Apr22；[AnyRecon exact-v1](https://arxiv.org/html/2604.19747v1#S3) §3–5/Eq2/Tables1–3，2+2+2=6，为capture证据bank与generated-derived geometry分责缺口深入。保framewise无timepool≠空间像素可逆、geometry replace非无erroraccumulation、3/4views/少scene及64A800/Wan14B/LoRA32/100K+10K+30K全费，90+15 vs1820+15单pass非全loop/SLO。root必要Source/date/actual owner/逐字PRE通过，按指定窄lease写本人两段及本注；root非作者实际正文/完整邻接/本人注POST通过，指定窄lease释放；作者仅行政同步并读回，未核artifact/复现，不授DAY。

- SF-2026-ARXIV-2604-19741 — Daily2026-04-23补Apr22；[CityRAG exact-v1](https://arxiv.org/html/2604.19741v1#S3) §3/§4.1–4.2/Table1/Discussion，2+2+2=6，为外部地理参照与首帧瞬态分责缺口深入。保ECEF/≤5m异时paired、预配100短轨迹非任意AR、固定prompt/新caption响应丢失及staticMask指标/20user有限人口，不授physics或过去状态为当前真值。root必要Source/date/actual owner/逐字PRE通过，按指定窄lease写本人两段及本注；root非作者实际正文/完整邻接/本人注POST通过，指定窄lease释放；作者仅行政同步并读回，未核artifact/复现，不授DAY。

- SF-2026-ARXIV-2604-19683 — Daily2026-04-23补Apr22；[MWM exact-v1](https://arxiv.org/html/2604.19683v1#S3) §3/§4.1–4.3/Tables1–4/必要A1，2+1+2=5，为semantic target/动作消费者缺口深入。保Stage1 FM与Stage2 Eq8 scorematching扩散目标不同、第二阶段codec冻结/actionloss反传backbone、36chunk10Euler只exec1及多camera/目标/训练不完全matched，不授真实physics/OOD可靠控制。root必要Source/date/actual owner/修正逐字PRE通过，按指定窄lease写本人两段及本注；root非作者实际正文/完整邻接/本人注POST通过，指定窄lease释放；作者仅行政同步并读回，未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-04913` — Daily2026-04-08补Apr07自然日；[DeltaTok PDF v1](https://arxiv.org/pdf/2604.04913v1) §3.2–4.4/A–D，2+2+3=7，delta-history预测与spatial-anchor重建不同consumer深入。One-token不等全状态压缩，BoM训练/mean与oracle-best、encoder/decoder/候选成本与长horizon反侧保留，不授action因果动力学、分布校准或物理安全。supp_apr08_reader必要Source/日门及实际正文、完整局部邻接POST通过；本注同步尚待其实际读回，未核代码或复现。

- `SF-2026-ARXIV-2604-01477` — Daily2026-04-04补Apr3；[Soft MPCritic exact-v1](https://arxiv.org/html/2604.01477v1)必要II–V/Alg1–2/Fig2–4/TableI，2+2+2=6。只replay计划warmstart后继target/online-value分责与quality迭代预算，未采用采样公式冲突/正式stability或物理安全。supp_apr04_reader actualSource/Ch25逐字PRE通过，root授两body/本人note窄锁，作者实写顺读；supp_apr04_reader已实际新增两body/完整局部邻接及本人note nonwriterPOST通过，作者同步实读，窄锁释放；未核代码/复现。

- `SF-2026-ARXIV-2604-02260` — Daily `2026-04-04`补Apr3自然日；2+2+2=6，作者与supp_apr04_reader实际v1 III–V-C/VI–VIII必要Source及原Imagined rollout/Ch24/26交接PRE通过，root授原390句后两段与本人注窄锁。仅GP统计方差与drift偏差分账、window/reset丢数据反侧；固定/tuned horizon、NN另配方、estimated optimum及非物理安全边界近文，不采完整regret/最优window保证。作者实际写后邻接与本人注读回，supp_apr04_reader实际非writer完整局部/本人注POST通过，作者同步状态实读，窄锁释放；未核artifact或复现，不授DAY。

- `SF-2026-ARXIV-2610-13912` — [RSI-Anything exact-v1](https://arxiv.org/html/2610.13912v1) §2.1/2.4–2.5/Eq10–18、§3.1/§6.1 code/GUI；Daily2026-10-13，2+2+2=6，predictor-policy成对retention具体缺口深入。feedback支持/data不足Unknown、组件/组装pair分别与当前版本比、失败retain whole pair及update/gate/audit分责；固定coder/4候选/200×3seeds/up3rounds和局部在线calls条件保留。科学应用不采，root必要Source/PRE通过，root实际非writer局部正文/邻接与本注POST通过；未核code/复现。

- `SF-2026-ARXIV-2610-12818` — Daily2026-10-13，窗10-12；[exact-v1](https://arxiv.org/html/2610.12818v1)必要位置与actual-owner差额见[本日模型证据](../../papers/2026/10/_sources/daily-20261013/model-evidence.md)。today_models准备必要Source/逐字PRE，经root独立定点通过授本局部及本人末注窄锁后最小写入；仅采用正文clean/noisy visibility与indirect leakage、goal/direct不同目标、isotropy非world truth和physical反侧。root已实际顺读正文、完整邻接及本注，nonwriter POST通过，窄锁释放，不授DAY，未核代码/复现或生产SLO。

- `SF-2026-ARXIV-2603-12639` — Daily `2026-03-17`补03/16自然日；[exact-v1](https://arxiv.org/html/2603.12639v1) §3.1–3.3/4.1–4.4/6/8/9.1–9.3/10–11，2+2+2=6，paired twin-noisy state/teacher geometry具体差额深入。root实际必要Source有效复用，resume_review17_18实际Ch25/26 owner差额与两段逐字PRE正式通过，resume_mar17按root本两段及本人注窄锁落实。相关teacher误差、聚合记号/表格headline争议、单frame非控制频率与完整成本/回退近文；Ch26既有proposal/commit责任不重复，非writer resume_review17_18实际Ch25 572–606完整局部邻接及1356–1365本人当前1358注回对已核PRE/必要Source，局部POST通过；更新本人注后最终定点回读待核，不授DAY、物理真值、安全、artifact核验或复现。

- `SF-2026-ARXIV-2603-12655` — Daily `2026-03-17`补03/16自然日；[exact-v1](https://arxiv.org/html/2603.12655v1) §3.1–3.3/4.1–4.3/B.1/B.2/D，2+2+2=6，decoder-compatible早层状态/预测history课程与joint几何估计身份差额深入。root实际必要Source有效复用，resume_review17_18实际Ch25差额及SUP_GEOMETRY逐字PRE正式通过；resume_mar17按root本两段及本人注窄锁实际写入。imagined future非新观测、局部clean-z稳定不授普遍目标、对齐/速度与horizon反侧及完整费用/回退近文；resume_review17_18非writer实际顺读235–269完整局部与1344–1355本人及邻注、回对已核必要Source/逐字PRE，局部actualPOST通过；更新本人注后resume_review17_18实际最终定点回读局部通过/root释放窄锁，不授DAY、物理真值、artifact核验或复现。

- `SF-2026-ARXIV-2603-07145` — Daily `2026-03-11` 补遗漏；[LiveWorld exact-v1](https://arxiv.org/html/2603.07145v1) §3.1–3.5、§4/Table1–3及必要实现。2+2+2=6，monitor clock 同步→共同坐标→renderer 的具体接口差额深入；imagined progression≠observation、self-prediction CD非真实GT、晚现成功率42/35/26%、M=3淘汰与全部生成费用/观测校正回退近文。PSNR表间冲突不采，不授物理 dynamics 或控制安全。review_mar11_continue actual necessary Source、Ch25逐字PRE及root窄锁通过；supplement_20260311 窄写一段并顺读实际正文/完整邻接/自身注，review_mar11_continue 非写入者实际442–485正文/完整邻接及1316–1328自身注回对必要v1，POST通过，Ch25窄锁释放，不授DAY；未核artifact或复现。

- `SF-2026-ARXIV-2603-07083` — Daily `2026-03-11`补遗漏；[Dreamer-CDP exact-v1](https://arxiv.org/html/2603.07083v1) §3–6/Table2及A1/A2直接限制。作者与 review_20260311 已核必要源，root 实际读取§4并比较next-embedding及Ch24/26交接；只采连续stop-grad目标与reward/continuation/KL的分责，不授无EMA/高LR收敛、同预算优势或真实环境保证。非写入者 supplement_20260311 实际顺读新增两段、完整局部邻接和末注，并回对必要原证，写后复核通过。未核实现/复现，不授日级完成。

- `SF-2026-ARXIV-2601-11087` — Daily `2026-01-20`增量；[PhysRVG exact-v1](https://arxiv.org/html/2601.11087v1) §3.2–3.5、Table2/3、AppB/F/G必要命题。2+1+2=5，具体feedback仲裁差额深入；group offset threshold控制额外GT FlowMatching，GRPO/轨迹proxy非strictphysics；5帧V2V、颜色/多物体不被reward约束、全部训练/跟踪/阈值费用近文。不授action-conditioned worldtruth、控制或安全；root实际必要原源与Ch25 actual128–144 PRE通过；作者与root实际顺读正文136/138、完整邻接128–151和本注1312，POST通过、窄锁释放，不授日级。未核artifact或复现。

- `SF-2026-ARXIV-2601-05810` — Daily `2026-01-13` 增量；[exact-v1](https://arxiv.org/html/2601.05810v1) §3.2–3.6/4/B.1/D.2–3；asset及有限几何约束差额；training梯度/符号隔离/面积非导航/3090费用近文；2+2+2=6，具体差额深入。jan10_books_audit必要原证/actual owner PRE通过、root授窄锁；作者完整邻接已顺读，root非Books写入者已实际读正文/完整邻接/自身末注，POST PASS；窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2601-05848` — Daily `2026-01-13` 增量；[GoalForce exact-v1](https://arxiv.org/html/2601.05848v1) §3.1–3.3/4/5.1–5.3；2+2+2=6，direct/goal/relative-mass及cause/outcome mask差额深入；relative非metric/有效子人口/质量反侧/费用近文。jan10_books_audit必要原证/actual owner PRE通过、root授窄锁；作者完整邻接已顺读，root非Books写入者已实际读正文/完整邻接/自身末注，POST PASS；窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-23259` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23259v1) §3/4.1/4.4、必要blocks25–65/69–76/102–113/130–149，2+1+3=6，hazard acquisition、预测cost蒸馏proposal与运行MPC分责深入。root非原packet作者实际必要原证与Ch25 imagined-risk邻接复核，正文保持sim-only与直接反侧/费用/旧回退；未核artifact/复现。final_audit 非写入者已实际读取正文/完整邻接/自身末注，POST通过，不授日级。

- `SF-2026-ARXIV-2602-22960` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22960v1) §3–5、blocks28–51/52–55/61–68，2+2+2=6；具体owner差额深入：PE warp的视图/时间对应与clean/noisy双流；质量/费用反側、几何条件与真实反馈。root非原prepared作者实际必要原证/当前owner复核并窄融正文，未遍历附件、未核artifact或复现；final_audit 非写入者已实际读取正文/完整邻接/自身末注，POST通过，不授日级完成。

- `SF-2026-ARXIV-2602-23058` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23058v1) blocks30–80/385–399，2+1+2=5；具体owner差额深入：Poincaré映射与action predictor的坐标/目标接口；Eq17三角恒零与GRL归因隔离、视频非物理闭环。root非原prepared作者实际必要原证/当前owner复核并窄融正文，未遍历附件、未核artifact或复现；final_audit 非写入者已实际读取正文/完整邻接/自身末注，POST通过，不授日级完成。

- `SF-2026-ARXIV-2602-22208`：[v1 §5 / Algorithm 1、表2–3](https://arxiv.org/html/2602.22208v1)。stopgrad AR 轨迹→窗口并行重算带梯度 KV 两图分责；采样仍 stopgrad、FID 与 action 指标反转、多阶段 teacher/critic 费用保留，不授 persistent-world/full-BPTT 保证。非原 packet 作者必要原证/actual owner PRE 后窄写；root已实际顺读正文、完整邻接与自身末注，POST通过，未复现。

- `SF-2026-ARXIV-2602-22452` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22452v1) §3–5/hard-negative loss和GARR；物理/目标正确性、expert排名与OOD反退/全部训练评分费用。2+1+2=5，具体owner差额深入，限制与原分支回退近正文。root实际必要原源/owner PRE通过并授窄lease；作者正文/完整邻接/自身末注已顺读，root非作者已实际独读正文/完整邻接/自身末注POST通过，窄lease释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-14351` — Daily `2026-02-18`；[WIMLE exact-v1](https://arxiv.org/html/2602.14351v1) §3.1–3.3、§4.1/4.3、§6。2+1+2=5，synthetic TD weight与real replay人口差额深入；总方差非truth、std启发式非严格inversevariance、函数逼近重加权/warmup及proprioception训练限界保留。1Mstep/10seed与Humanoid-run5seed、单L40S wallclock协议分别记录，不授全部matched E2E。root 必要源/actual owner PRE通过，实际正文/完整邻接与本末注经root非作者POST通过，窄锁释放；未核artifact/复现，非日级。

- `SF-2026-ARXIV-2602-14941` — Daily `2026-02-18`；[AnchorWeave exact-v1](https://arxiv.org/html/2602.14941v1) §3.2–3.4/必要评价和Appendix设置。2+2+2=6，独立local+pose→coverage retrieval→生成时deferred joint fusion具体差额深入；world坐标非提前surface融合，global1对local多anchor混杂、10k/8H100及500 partial-revisit限定，main90%/App80% denoise冲突仅报告，不授物理/普遍几何。root必要源/actual owner PRE及实际正文/完整邻接与末注非作者POST通过，窄锁释放；未核代码或复现，非日级。

- `SF-2026-ARXIV-2602-06130` — Daily `2026-02-10`；[exact-v1](https://arxiv.org/html/2602.06130v1) §3.1–3.3、§4.1/4.3/4.5、A4/A7及B1必要配置。6=2+2+2，具体 owner gap 定点深入；root 必要原源/owner 写前通过。只采用冻结 FWM/IDM 双 likelihood 反馈与后阶段 state-only 分工，warmup仍有标签；β1理论身份与β.1实际配方、GRPO非exact上升、T6/过滤人口/迭代退步和sharedweights反侧保留，不授physicalfact或无rewardhack。作者Liquid/LLM与H200/GH100有限实验，未核代码/复现；root实际正文/邻接及末注非作者POST通过，日级Gate未授。

- `SF-2026-ARXIV-2601-01075` — Daily `2026-01-07`；[FloWM exact-v1](https://arxiv.org/html/2601.01075v1) §3.1–3.2（SelfMotion Eq7/2D Eq8/3D Eq9）、实验子段及limits。2+2+2=6，具体group-structured recurrence缺口深入；仅采用known action inverse与external velocity、write/flow/readout分责，fully observed/equivariant假设与3D as-if近似分开。有限任务/训练成本不授真实worldstate或安全，未运行代码或复现。root已实际核必要原源/owner、正文与邻接/末注，非作者POST通过。

- `SF-2026-ARXIV-2603-04385`：[ZipMap exact-v1](https://arxiv.org/html/2603.04385v1) §3、§4.3；采用 fast-weight queryable scene estimate，明确与原始存档、action-conditioned dynamics 和 controller authority 的分界。Daily 2026-03-06，实际必要源及正文邻接写后非作者 root 复核通过；未复现实验。

- `SF-2026-ARXIV-2609-37690` — [Honeycomb v1](https://arxiv.org/html/2609.37690v1) §3.2–3.5、§4/Tables 2–4；Daily `2026-09-30`。仅采用 fixed feature-plane storage 的 expanding-bounds/coarsening 与增量 writer 边界；不扩大为总系统内存恒定或物理状态保证。未复现实验，root非作者实际写后及相邻衔接复核通过。
- `SF-2026-ARXIV-2609-38123` — [HelixWorld v1](https://arxiv.org/html/2609.38123v1) §3.1–3.2、§4–5、Appendix D.7；Daily `2026-09-30`。采用 camera-grounded stereo 与 student-state trajectory correction；保留稳态计时与首响应/SLO 的区别，不采用普遍 drift-free 主张。未复现实验，root非作者实际写后及相邻衔接复核通过。

- `SF-2026-ARXIV-2604-22238` — [CodeGraphVLP exact-v1](https://arxiv.org/html/2604.22238v1) §III-B–D、§IV-A–C/Tables II–III、§V；Daily `2026-04-27`。持久观察图→一次合成代码查询进展→`(subtask, relevant objects)` 双输出→受限视觉/语言提示与短程 VLA 交接，正文嵌入 symbolic state 主线；不把图当物理真值或程序可执行性当安全认证。仅 UR10e 三桌面任务、重新微调 VLA；Table II 同时改变 planner/图，Table III 只隔离视觉遮挡；合成/跟踪/分割成本及失败传播保留。本地未复现实验；root 源→实际 owner 写前核通过，术语修正后的实际正文及相邻衔接已由 root 非作者写后复核 PASS。

- `SF-2026-ARXIV-2604-18701`（Experimental）：[Curiosity-Critic exact-v1](https://arxiv.org/html/2604.18701v1) §3–5.3/Eq3–27、§6.1–6.2/Table1、§7。采用 online post-update baseline 的探索排序代理，不替代 update/hold 反事实效用；telescoping 与条件期望/learned baseline 近似分开，MSE conditional mean 不称任意 metric 的噪声下界。受限格子观察/五 seed 不证明真实物理控制，未复现实验。root 已完成必要源→实际 owner 窄采用独立复核；root已顺读实际正文及相邻衔接，非作者写后通过。

- `SF-2026-ARXIV-2604-14268` — [HYWorld2 v1](https://arxiv.org/html/2604.14268v1)，Daily `2026-04-17`。采用 §5.2.1–5.3/§8.1.3 Table8 的 reference spatial packing/target temporal identity/共同camera frame，与GGM guidance分责；受测layout/非全部单变量、ATE退步及非物理控制真值保留。复用 apr01 有效必要原文/当前owner PASS（daily-20260417/v3-reopen-notes.md「三项source→owner」收据）；root已对读定位/当前gap认可复用，root已实际顺读正文与两侧/复用有效必要证据后写后独立PASS；真实整合，本批章锁释放。

- `SF-2026-ARXIV-2604-08995`，Experimental：[exact-v1](https://arxiv.org/html/2604.08995v1) §3.1–3.5、§5.1–5.2 支持 joint history/memory conditioning、分开 corruption 与 multi-segment student-rollout distillation。clean-state prediction error buffer、相机 FOV 的近似检索和位置编码与各自作用区分，未称外部 memory 为 ground truth。5B/28B 分支与异步多 GPU 的速度结果没有被泛化；view-revisit 主要定性展示，不证明组件级质量归因、物理真实性、实时控制或其他硬件的 FPS。root 已完成必要原文与实际正文/相邻链路的写后独立复核，通过，本地实验未复现。

- **World Action Verifier — Experimental**：[arXiv:2604.01985v1 PDF](https://arxiv.org/pdf/2604.01985v1) §2–4、§6 与附录 C；官方 exact-v1 PDF 用于版本核对，HTML `v1` 页眉出现后发日期，不用作事件时文本证据。三段式 subgoal→sparse inverse→forward mismatch 用于有界探索选样，真实 environment step 才提供 transition label。九个 MiniGrid/RoboMimic/ManiSkill 任务中的约 2× sample-efficiency 与约 18% policy-reward 改善依赖作者样本预算、模型、模拟环境和评价协议；三次推断、action aliasing、验证子集失去支持或 scene 对 action-relevant 变量产生 back-action 时，理论条件和效果均不能外推。<!-- source-family:SF-2026-ARXIV-2604-01985 -->

- **Intervention Gap — Experimental**：[exact-v1](https://arxiv.org/html/2608.29998v1)§2.2、§4、§6、§8支持capture/readout前置与imagined传播分离；限固定query、horizon、support和作者环境。不能把未通过前置的Dreamer读数解释为传播失败，重复任务family也不是独立模型样本；不采用架构排名、任意scale或真实控制保证。

- `SF-2026-ARXIV-2606-22363` — primary `arXiv:2606.22363v1`；Method=`arXiv:2606.22363v1 §2 Methods`；Evaluation=`arXiv:2606.22363v1 §3 Experiments`；Non-proof=`arXiv:2606.22363v1 Limitation paragraph; §4 Conclusion`；Artifact=`Not Disclosed — exact-v1 manuscript does not name a separate artifact used for this review`。 §3 表 3 区分生成视频分组、重复判分与外引实机数据；§3 的严重错配与持续形变均可使局部诊断失效。未复现。
- `SF-2026-ARXIV-2606-22488` — primary `arXiv:2606.22488v1`；Method=`arXiv:2606.22488v1 §3 Method`；Evaluation=`arXiv:2606.22488v1 §4 Experiments`；Non-proof=`arXiv:2606.22488v1 Appendix A Limitations and Future Discussions`；Artifact=`Not Disclosed — exact-v1 manuscript does not name a separate artifact used for this review`。 §4.4 表 3 只作 VirtualHome 反馈消融，不把两种模拟环境（另含 ALFRED）当作实机；附录 A.1 限定执行反馈的可得性。未复现。
- `SF-2026-ARXIV-2606-22509` — primary `arXiv:2606.22509v1`；Method=`arXiv:2606.22509v1 §3 ITES Method; §4 Hierarchical Safety Integration`；Evaluation=`arXiv:2606.22509v1 §5 Experiments`；Non-proof=`arXiv:2606.22509v1 §6 Limitations and Conclusion`；Artifact=初稿正文及 Data Availability 明列 [ITES 代码仓库](https://github.com/Gricha1/ITES_alg)，纠正此前「未披露」的记录；未核代码版本或复现。§4.2–4.3 式 (9)、(11)–(12) 与 §5.7 图 5 限训练目标及仿真消融；§5 的 RTX 3060 8 GB 是作者实验条件，不是部署时限证明。

- LEON（operator-structured latent dynamics + action forcing；Status: Experimental）：
  https://arxiv.org/abs/2608.27259v1
  - 证据边界：controlled-dynamics 与两个 World Action Model 案例支持结构分解；不证明 operator 是真实因果机制、
    跨环境稳定，或已满足物理安全与 closed-loop control。

- PAWBench（repeated-rollout probabilistic alignment；Status: Experimental）：https://arxiv.org/abs/2608.27345v1
  - 证据边界：50 个场景与 11 个系统支持“单条 plausibility 不能证明 outcome distribution 对齐”的评估缺口；
    reference construction、outcome discretization 与有限采样限制外推，也不直接证明下游 policy improvement。

- Code World Model（reason / execute / render ownership split；Status: Experimental）：
  https://arxiv.org/abs/2608.25927v1
  - 证据边界：论文披露 5.6 小时 gameplay data、LoRA 与 qualitative proxy-following；没有公开代码或
    quantitative causal/control evaluation，不能写成通用 World Model 架构已验证。

- Differentiable Quantile Matching（arXiv:2607.28415v1；Status: Experimental）：https://arxiv.org/html/2607.28415v1
  - 证据边界：exact-v1 支持 differentiable quantile regularizer 与 detached history queue 的小 batch estimator 机制；不证明 marginal normality 足以支持 planning/control，也不证明更长 queue 在 encoder drift 下单调更优。
- PhiZero（arXiv:2607.28624v1；Status: Experimental）：https://arxiv.org/html/2607.28624v1
  - 证据边界：exact-v1 支持 transition token reasoner 与 appearance renderer 的 factorization 及作者 generation/transfer evaluation；不证明 token 是物理定律、具备 causal identification，或已通过 closed-loop physical control 验证。

- The World Model Remembers, the Actor Forgets: Dream Rehearsal for Continual Model-Based RL（arXiv:2607.19749v1；Status: Experimental）：https://arxiv.org/html/2607.19749v1
  - 证据边界：支持 Dreamer/MiniGrid 合同中的逐组件遗忘与恢复；不证明 World Model 普遍不会遗忘、imagined RL 能稳定成功（该实验为 0/3），也不证明保留真实旧 episode 时 dream rehearsal 优于 real replay。

- Ego-Dynamics-Augmented World Model for Autonomous Driving with Zero-Shot Cross-Chassis Adaptation（ego transition 因子化；Status: Experimental）:
  https://arxiv.org/abs/2607.13410v1
- When a Verified World Model Still Loses: Play-Adequacy vs Prediction-Accuracy in LLM-Synthesized Code World Models（planner-induced coverage、belief 与 certificate；Status: Experimental）:
  https://arxiv.org/abs/2607.14169v1

- Grounding Spatial Relations in a Compact World Model（instruction leakage / goal-free dynamics；Status: Experimental）:
  https://arxiv.org/abs/2607.06925v1
- Infinite Worlds with Versatile Interactions（streaming generation 与 persistent state 边界；Status: Experimental）:
  https://arxiv.org/abs/2607.07534v1

- MoWorld（bounded history selection、self-rollout distillation 与 NPU execution；Status: Experimental）:
  https://arxiv.org/abs/2607.06216v1
- The Rank-One Corner（objective dimensionality 与 query-closure rank；Status: Experimental）:
  https://arxiv.org/abs/2607.06640v1

- RynnWorld-4D（appearance/depth/flow projective predictive state；Status: Experimental）:
  https://arxiv.org/abs/2607.06559v1

- World Tokens（training-time world modeling as representation supervision；Status: Experimental）: https://arxiv.org/abs/2608.09730

- Cosmos 3（shared interface / separated-tower world-action model；Status: Experimental）:
  https://arxiv.org/abs/2606.02800

- `SF-2026-ARXIV-2605-28816` — Gamma-World（permutation-symmetric agent identity、sparse hub communication 与
  streaming KV state；Status: Experimental）；primary=`arXiv:2605.28816v1`；Method=`§3.2–3.3`；Evaluation=`§4 与
  Appendix E/F`；Non-proof=`§5 Discussion`。主量化证据来自训练两主体、测试两/四主体的多人虚拟环境；双臂机器人仅有
  定性协作示例，不证明真实控制稳健性或 safety contract，也不证明开放世界物理/社会因果或生产 SLO。
  https://arxiv.org/html/2605.28816v1
- World models of environment, agent and joint agent-environment systems（channel/support identity；Status: Theoretical）:
  https://arxiv.org/abs/2608.20401

Agent World Model 支持 synthetic environment 作为训练分支，但不证明生成环境等于真实环境；HyDRA、Looped World Models 与 WorldKV 支持静态/动态 memory、recurrent transition 和 state tiering 的受限机制；persistent-state evaluation 支持把 revisit、mutation 和 consistency 纳入 evidence。所有结果保持各自 workload 与 artifact 边界。

- Agent World Model: https://arxiv.org/abs/2602.10090
- Hybrid Memory / HyDRA: https://arxiv.org/abs/2603.25716
- Looped World Models: https://arxiv.org/abs/2606.18208
- Persistent-State World-Model Evaluation: https://arxiv.org/abs/2606.20545
- WorldKV：见 `papers/2026/weekly/2026-W21/README.md`。
- Fast Autoregressive Video Diffusion and World Models（AR temporal state + spatial diffusion；Status: Experimental）:
  https://arxiv.org/abs/2602.01801
- Infinite-World（hierarchical lossy world-state memory；Status: Experimental）: https://arxiv.org/abs/2602.02393
- Computer-Using World Model（imagined UI consequence reranking；Status: Experimental）:
  https://arxiv.org/abs/2602.17365
- Orbis 2（abstraction × timescale hierarchy 与 rollout-oriented fine-tuning；Status: Experimental）:
  https://arxiv.org/abs/2607.15898v1
- EvolvingWorld（open-schema state lifetime 与 promotion boundary；Status: Experimental；文学角色模拟，不证明物理因果 dynamics）:
  https://arxiv.org/abs/2607.17250v1

### Daily integration evidence trace

- `SF-2026-ARXIV-2609-28670` — [exact v1](https://arxiv.org/html/2609.28670v1) §4 递归邻接、§5 联合及分项核、§6 Fig. 2–3 与 §7：合成动态图的样本分布与消融支持所测分支；characteristic 性依赖同一有限对齐节点集及特征条件，有限样本、独立采边、规模成本与未测策略效果均保留。

#### Source-specific exact-v1 Review notes

- SF-2026-ARXIV-2606-27681 — primary arXiv:2606.27681v1; exact-v1 URL=https://arxiv.org/html/2606.27681v1; Method=https://arxiv.org/html/2606.27681v1 — §Proposition 2 (Non-identifiability under leaky architectures) .; Proposition 3 (Training–inference consistency) .; 4.2 Model Architecture; Evaluation=https://arxiv.org/html/2606.27681v1 — §2 Problem Setup: Text Based POMDPs; 5 Experimental Evaluation; 5.3 Evaluation Metrics; Non-proof=https://arxiv.org/html/2606.27681v1 — §7 Conclusion。

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22804` — primary `arXiv:2606.22804v1`; Method=`arXiv:2606.22804v1 — §2.1 System Overview; §2.3 Cloud Server: Decoupled Management and Reasoning Architecture`; Evaluation=`arXiv:2606.22804v1 — §3 Experiment; §3.3 Diagnostic Experiment; §3.4 Qualitative Analysis`; non-proof=`arXiv:2606.22804v1 — §5 Conclusion`; §2.2、表 1–2：受限设备提取特征、生成描述，云端持有长期记忆。LVBench 38.93/39.23 约为 99.2%，是相对保留率；VideoMME-Long、RTV-Bench 为另外的问答对照；不证明生产尾延迟或动作状态保真，未复现。
- `SF-2026-ARXIV-2606-22966` — primary `arXiv:2606.22966v1`; Method=`arXiv:2606.22966v1 — §3 Threat Model; §4 Method; §6 Mechanism: off-manifold is intrinsic to corrupting imagination`; Evaluation=`arXiv:2606.22966v1 — §5 Experiments; §5.1 Setup: three targets spanning the imagination-action coupling; §5.7 Adaptive attacker: the defense holds`; non-proof=`arXiv:2606.22966v1 — §7 The task-level null, and why it motivates the oracle threat; §8 Limitations`; RynnVLA-002、LingBot-VA、LaDi-WM 的消费方式不同；§5.9 表 8–9 仅一项仿真任务，每点 20 次。§7 表 10 的反应式弱变化与共享编码归因限制均保留；非实机或形式安全证明，未复现。
- `SF-2026-ARXIV-2606-28385` — primary `arXiv:2606.28385v1`; Method=`arXiv:2606.28385v1 — §3 Method; §4.2 Evaluation Protocol; §A.2.1 Dataset Construction`; Evaluation=`arXiv:2606.28385v1 — §RoboGaze: Evaluating Robot World Models via Structured Vision-Language Analysis; §3.3 Candidate Discovery and Specialist Analysis; §4.2 Evaluation Protocol`; non-proof=`arXiv:2606.28385v1 — §5 Conclusion; §A.4.8 Scope of Learned-Evaluator Comparisons`; §3.4、§4.3–4.4 表 4–5：同骨干不同调用结构与复核消融；按时间重叠和判分器评出的语义一致性等匹配事件，非同推理预算下的物理真值测量，未复现。

### Daily Books delta trace（2026-06—08）

- `SF-2026-ARXIV-2608-18746` — Daily 2026-08-21 补 08-20；[exact-v1](https://arxiv.org/html/2608.18746v1) §§2–5、App. D–F，3 + 2 + 2 = 7。正文“Planning：怎样消费 imagined rollout”仅采同候选的随机／中期／elite 排序诊断与严格的候选差额条件；保 PushT 近端饱和、误差界偏松与四个仿真环境的边界，未验证真机、端到端代价或实现复现。

<!-- daily-books-trace:SF-2026-ARXIV-2606-13053:start -->
- `SF-2026-ARXIV-2606-13053` — Daily `2026-06-12`；primary `arXiv:2606.13053v1`；Books review `books-review:SF-2026-ARXIV-2606-13053`。

  **已吸收的语义增量：** world-model planning 的 imagined future 必须解码为 task-grounded event/predicate state，再用progress/semantic/physical/uncertainty verifier决定 action proposal 是否可执行
<!-- daily-books-trace:SF-2026-ARXIV-2606-13053:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-13092:start -->
- `SF-2026-ARXIV-2606-13092` — Daily `2026-06-12`；primary `arXiv:2606.13092v1`；Books review `books-review:SF-2026-ARXIV-2606-13092`。

  **已吸收的语义增量：** world-model rollout 的可信边界应由 configuration/horizon/resolution certificate 与自我 abstention 表达，不能由平均预测误差替代
<!-- daily-books-trace:SF-2026-ARXIV-2606-13092:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15341:start -->
- `SF-2026-ARXIV-2606-15341` — Daily `2026-06-14`；primary `arXiv:2606.15341v1`；Books review `books-review:SF-2026-ARXIV-2606-15341`。

  **已吸收的语义增量：** 驾驶 world model 必须由当前 observation/action 生成 reactive future，不能偷用 oracle future layout；causal text controls 与 context-forced distillation服务闭环。
<!-- daily-books-trace:SF-2026-ARXIV-2606-15341:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20679:start -->
- `SF-2026-ARXIV-2606-20679` — Daily `2026-06-14`；primary `arXiv:2606.20679v1`；Books review `books-review:SF-2026-ARXIV-2606-20679`。

  **已吸收的语义增量：** video-world-model policy 应把 episode history 压成 recap tokens，并由 cue gate 估计 progress，同时注入 video backbone 与 action decoder。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20679:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15594:start -->
- `SF-2026-ARXIV-2606-15594` — Daily `2026-06-15`；primary `arXiv:2606.15594v1`；Books review `books-review:SF-2026-ARXIV-2606-15594`。

  **已吸收的语义增量：** latent world-model control需把conformal latent-error bound、constraint checker与robust MPC绑定，模型proposal不能直接取得physical commit authority
<!-- daily-books-trace:SF-2026-ARXIV-2606-15594:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16070:start -->
- `SF-2026-ARXIV-2606-16070` — Daily `2026-06-15`；primary `arXiv:2606.16070v1`；Books review `books-review:SF-2026-ARXIV-2606-16070`。

  **已吸收的语义增量：** world model若要支持planning应生成可独立执行的environment program，并用同state的K-step lookahead与real environment逐branch比较
<!-- daily-books-trace:SF-2026-ARXIV-2606-16070:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17730:start -->
- `SF-2026-ARXIV-2606-17730` — Daily `2026-06-17`；primary `arXiv:2606.17730v1`；Books review `books-review:SF-2026-ARXIV-2606-17730`。

  **已吸收的语义增量：** 交互式 world model 的 memory 必须把 action-conditioned transition、event frame 与 object identity 跨 rollout 保存；只缓存视觉帧不足以复现可干预因果状态。
<!-- daily-books-trace:SF-2026-ARXIV-2606-17730:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-18697:start -->
- `SF-2026-ARXIV-2606-18697` — Daily `2026-06-18`；primary `arXiv:2606.18697v1`；Books review `books-review:SF-2026-ARXIV-2606-18697`。

  **已吸收的语义增量：** world-model fine-tuning data 是 planning control surface：SWAAP 先优化近似 clean dynamics 的低回报目标模型，再以 stealth-constrained gradient matching 修改有限 transition targets。
<!-- daily-books-trace:SF-2026-ARXIV-2606-18697:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21173:start -->
- `SF-2026-ARXIV-2606-21173` — Daily `2026-06-20`；primary `arXiv:2606.21173v1`；Books review `books-review:SF-2026-ARXIV-2606-21173`。

  **已吸收的语义增量：** 从 sparse-goal demonstrations 反演 transition dynamics 需要把 reward/goal condition、Bellman identifiability 与 learned transition 分开，恢复条件不是任意环境真值
<!-- daily-books-trace:SF-2026-ARXIV-2606-21173:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21315:start -->
- `SF-2026-ARXIV-2606-21315` — Daily `2026-06-20`；primary `arXiv:2606.21315v1`；Books review `books-review:SF-2026-ARXIV-2606-21315`。

  **已吸收的语义增量：** Social World Model 要把多主体状态、关系变化与 action-conditioned transition 分层，并用 wake/sleep/deploy gates 限制自更新
<!-- daily-books-trace:SF-2026-ARXIV-2606-21315:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21775:start -->
- `SF-2026-ARXIV-2606-21775` — Daily `2026-06-20`；原trace仅保provenance，不作本轮日证。Daily2026-06-24补Jun23现实际采用于Latent dynamics单步限制段后；exact-v1 §3/4/C必要直接复用root R18，2+1+2=5，variablehorizon/候选action终点接口小gap深入。保oracle planner/部分配置和curriculum反退、跨过中间状态非验安全、全费；未核代码/复现。R32实际owner/逐字PRE通过，实际POST以后到canonical为准，不授DAY。

  **已吸收的语义增量：** world-model rollout horizon 应成为按任务难度与不确定性调节的状态，而非训练/推理期固定常数
<!-- daily-books-trace:SF-2026-ARXIV-2606-21775:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-31734:start -->
- `SF-2026-ARXIV-2606-31734` — Daily `2026-07-01`；primary `arXiv:2606.31734v1`；Books review `books-review:SF-2026-ARXIV-2606-31734`。

  **已吸收的语义增量：** 新增证据边界：Long-video memory can evolve from fixed recent-frame retrieval to a learned context-query layer whose read pattern changes by predicted frame and denoising timestep. It improves selective reuse without granting causal world-state semantics, and introduces full-context growth, entity-binding error, query-policy drift and a separate need for compression, update and forgetting. 该 delta 已进入 `books/part-03-multimodal-world-models/25-multimodal-world-models.md#L346`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2606-31734:end -->

<!-- daily-books-trace:SF-2026-ACTION-WORLD-MODEL-EVAL:start -->
- `SF-2026-ACTION-WORLD-MODEL-EVAL` — Daily `2026-08-26`；primary `arXiv:2608.24885v1`；Books review `books-review:SF-2026-ACTION-WORLD-MODEL-EVAL`。

  **已吸收的语义增量：** 新增 visual integrity、expert/off-expert alignment 与 matched-budget policy improvement 三段式 evaluation contract。
<!-- daily-books-trace:SF-2026-ACTION-WORLD-MODEL-EVAL:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20545:start -->
- `SF-2026-ARXIV-2606-20545` — Daily `2026-06-19`；primary `arXiv:2606.20545v1`；Books review `books-review:SF-2026-ARXIV-2606-20545`。

  **本日已核采用边界：** 只支持指定interface与条件权限下，分开camera执行、可见endpoint与hidden/return/judgeable支持后的条件reobservation；支持率和原分母并列，自动proxy不授persistent-state真值或架构因果。显式memory/受限camera为待独立验收的工程退路，非本篇已验证修复；保旧Daily/primary字段。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20545:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-06216:start -->
- `SF-2026-ARXIV-2607-06216` — Daily `2026-07-08`；primary `arXiv:2607.06216v1`；Books review `books-review:SF-2026-ARXIV-2607-06216`。

  **已吸收的语义增量：** 新增证据边界：Treat real-time world-model deployment as joint state and runtime design: bound persistent history by semantic retrieval, train the causal student on its own rollout distribution, and co-design residency/parallelism/kernels around streaming latency. 该 delta 已进入 `books/part-03-multimodal-world-models/25-multimodal-world-models.md#L327`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-06216:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-06640:start -->
- `SF-2026-ARXIV-2607-06640` — Daily `2026-07-09`；primary `arXiv:2607.06640v1`；Books review `books-review:SF-2026-ARXIV-2607-06640`。

  **已吸收的语义增量：** 训练目标的维度限制 latent 可安装的 query-closure rank；扩大容量不能替代目标覆盖，单一 scalar value/reward 只是 value equivalence 的 rank-one 边界。该结论仅受合成环境、matched objective 与 held-out probe/intervention 支持，不是开放世界的固定维度定律。

  **08-24 重要修订（[08-25 Daily](../../papers/2026/08/25/README.md)）：** [exact-v2](https://arxiv.org/html/2607.06640v2) §4.6、§5 与 §7 将可识别、可读出和路径承载分开，并以额外训练损失排序反转检验承载路径；保留读出阈值、近阈值跨 seed 波动及复用序列的 RSSM 转移边界，不重复早期家族评分。
<!-- daily-books-trace:SF-2026-ARXIV-2607-06640:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-06925:start -->
- `SF-2026-ARXIV-2607-06925` — Daily `2026-07-09`；primary `arXiv:2607.06925v1`；Books review `books-review:SF-2026-ARXIV-2607-06925`。

  **已吸收的语义增量：** 新增证据边界：The baseline gives the transition model both the current scene/action and an instruction that directly names the spatial relation later used as the evaluation target. The model can therefore copy goal semantics rather than infer the environment transition. Removing goal identity from dynamics and keeping it in the planner's objective forces the learned transition to explain observation changes instead of receiving the answer-bearing variable. 该 delta 已进入 `books/part-03-multimodal-world-models/25-multimodal-world-models.md#L111`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-06925:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-13410:start -->
- `SF-2026-ARXIV-2607-13410` — Daily `2026-07-16`；primary `arXiv:2607.13410v1`；Books review `books-review:SF-2026-ARXIV-2607-13410`。

  **已吸收的语义增量：** 新增证据边界：Known ego motion is factored out of egocentric observation transition and propagated as an identifiable context, leaving the learned world model to spend capacity on residual scene dynamics. 该 delta 已进入 `books/part-03-multimodal-world-models/25-multimodal-world-models.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-13410:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-14169:start -->
- `SF-2026-ARXIV-2607-14169` — Daily `2026-07-17`；primary `arXiv:2607.14169v1`；Books review `books-review:SF-2026-ARXIV-2607-14169`。

  **已吸收的语义增量：** 新增证据边界：Transition accuracy must evolve to planner-induced coverage, play adequacy and separate belief/inference validation. 该 delta 已进入 `books/part-03-multimodal-world-models/25-multimodal-world-models.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-14169:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-15898:start -->
- `SF-2026-ARXIV-2607-15898` — Daily `2026-07-18`；primary `arXiv:2607.15898v1`；Books review `books-review:SF-2026-ARXIV-2607-15898`。

  **已吸收的语义增量：** 新增证据边界：A world model can separate slowly changing semantic structure from fast pixel detail and let the coarse prediction condition fine rollout. The abstraction level must match its temporal rate: too much detail drifts at long horizon, while overly abstract high-rate state loses motion. 该 delta 已进入 `books/part-03-multimodal-world-models/25-multimodal-world-models.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-15898:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-17250:start -->
- `SF-2026-ARXIV-2607-17250` — Daily `2026-07-20`；primary `arXiv:2607.17250v1`；Books review `books-review:SF-2026-ARXIV-2607-17250`。

  **已吸收的语义增量：** 新增证据边界：static persona/scene -> typed persistent state transitions and promotion 该 delta 已进入 `books/part-03-multimodal-world-models/25-multimodal-world-models.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-17250:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-19749:start -->
- `SF-2026-ARXIV-2607-19749` — Daily `2026-07-23`；primary `arXiv:2607.19749v1`；Books review `books-review:SF-2026-ARXIV-2607-19749`。

  **已吸收的语义增量：** 新增证据边界：Direct Evolution: replay that preserves predictive state -> component-level forgetting diagnosis -> actor rehearsal from graded imagined trajectories 该 delta 已进入 `books/part-03-multimodal-world-models/25-multimodal-world-models.md#L175`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-19749:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-28415:start -->
- `SF-2026-ARXIV-2607-28415` — Daily `2026-07-31`；primary `arXiv:2607.28415v1`；Books review `books-review:SF-2026-ARXIV-2607-28415`。

  **已吸收的语义增量：** 新增证据边界：Differentiable quantile-quantile matching replaces characteristic functions; a detached cross-batch queue enlarges rank statistics. 该 delta 已进入 `books/part-03-multimodal-world-models/25-multimodal-world-models.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-28415:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-28624:start -->
- `SF-2026-ARXIV-2607-28624` — Daily `2026-07-31`；primary `arXiv:2607.28624v1`；Books review `books-review:SF-2026-ARXIV-2607-28624`。

  **已吸收的语义增量：** 新增证据边界：Q-Former+FSQ learns discrete physical-language transitions; a VLM predicts tokens from frame/action intent; diffusion decoder renders future conditioned on current appearance. 该 delta 已进入 `books/part-03-multimodal-world-models/25-multimodal-world-models.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-28624:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-09730:start -->
- `SF-2026-ARXIV-2608-09730` — Daily `2026-08-11`；primary `arXiv:2608.09730v1`；Books review `books-review:SF-2026-ARXIV-2608-09730`。

  **已吸收的语义增量：** World Tokens 在训练时让 future-video denoising 与 action expert 共享固定 world tokens，并通过 exclusive routing 防止策略绕过该表示；部署时移除 world-model branch。它把 world modeling 作为 representation supervision 而非在线 simulator，代价是训练耦合，且 LIBERO/SIMPLER/有限真机结果不能证明开放环境因果正确性。
<!-- daily-books-trace:SF-2026-ARXIV-2608-09730:end -->

<!-- daily-books-trace:SF-2026-CODE-WORLD-MODEL:start -->
- `SF-2026-CODE-WORLD-MODEL` — Daily `2026-08-27`；primary `arXiv:2608.25927v1`；Books review `books-review:SF-2026-CODE-WORLD-MODEL`。

  **已吸收的语义增量：** 当前书稿 diff 已把以下长期机制写入该 owner：拆分 S_exe/S_vis：coding agent 管低频推理与机制修订，code 管确定性 transition，video model 通过可寻址 proxy 渲染 observation；并保留边界：没有实时、控制或因果定量评估；agent 不能从零可靠构造复杂 simulator，项目页没有公开代码。 相邻章节对读：books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L81;books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L171。前者拥有 token commit，后者拥有 sensor/action freshness；可修订 simulator state 与 visual proxy 的 ownership 属于 World Models。
<!-- daily-books-trace:SF-2026-CODE-WORLD-MODEL:end -->

<!-- daily-books-trace:SF-2026-LEON-WAM:start -->
- `SF-2026-LEON-WAM` — Daily `2026-08-28`；primary `arXiv:2608.27259v1`；Books review `books-review:SF-2026-LEON-WAM`。

  **已吸收的语义增量：** 补足 operator-structured transition 与 causal-proof 边界。
<!-- daily-books-trace:SF-2026-LEON-WAM:end -->

<!-- daily-books-trace:SF-2026-PAWBENCH:start -->
- `SF-2026-PAWBENCH` — Daily `2026-08-28`；primary `arXiv:2608.27345v1`；Books review `books-review:SF-2026-PAWBENCH`。

  **已吸收的语义增量：** 补足 repeated-rollout distribution identity。
<!-- daily-books-trace:SF-2026-PAWBENCH:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-25337:start -->
- `SF-2026-ARXIV-2607-25337` — Daily `2026-07-29`；primary `arXiv:2607.25337v1`；正文锚点“Latent Geometry 不等于 Planning Cost”中的 directed temporal distance 分支。
  证据限作者任务的轨迹顺序监督、locked evaluation 与 ablation，不证明时间接近等于可达性或应普遍弃用几何 cost。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25337:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-26040:start -->
- `SF-2026-ARXIV-2607-26040` — Daily `2026-07-29`；primary `arXiv:2607.26040v1`；正文锚点“World Model 也可以只在训练期承担表示约束”。
  证据只支持所测 benchmark 中 privileged latent guidance 的表示改善，不证明部署 belief 正确、privileged state 可得或多步 rollout 安全。
<!-- daily-books-trace:SF-2026-ARXIV-2607-26040:end -->

- 2026-03-05 V3 定点修订：`arXiv:2603.02765v1` §4.1–4.3、same-step/next-step 与去 Transformer 消融、Appendix A 配置支持“控制预测骨干后，未来监督在作者部分可观测 Rooms 任务中仍有额外收益”的受限判断。已有 next-embedding 原理段保留；未采用组合新颖性、通用优越性或视觉重建诊断作为训练目标。root 已实际对读必要原文、正文与邻接，非作者 POST 通过。

- `SF-2026-ARXIV-2512-24497` — Daily `2026-01-02`；[What drives success in physical planning with Joint-Embedding Predictive World Models? exact-v1](https://arxiv.org/html/2512.24497v1) §3–4、§5.1/5.2、B reproduction/multistep variants与C/D预算。7分深入仅采用target时间index、context来源及detach/gradient path的训练身份；作者报告并重训target错误，未独立验证代码。两步/更长展开非单调、DROID ActionScore非实机成功，步数/episode非完整成本；root必要原源、实际正文与邻接写后已复核通过。

- `SF-2026-ARXIV-2602-03146` — Daily `2026-02-05`；[Policy-oracle identifiability exact-v1](https://arxiv.org/html/2602.03146v1) §2与§4 stochastic/POMDP/width-two必要命题。原2+1+2=5，具体gap深入仅采用finite stationary communicating、true-state goal family、无timepenalty与近优first-action oracle的transition辨识条件；不授普通policy内隐worldmodel、任意POMDP或缺少真实state/goal-query接口时的恢复。宽度二另限deterministic，不合并随机/partial扩展，未复现实验。root已实际核必要原源/owner及68行正文与channel/support邻接、末注，隐藏state/goal-query排除边界改后POST通过；日级Gate待验。

- `SF-2026-ARXIV-2602-03747` — Daily `2026-02-05`；[LIVE exact-v1](https://arxiv.org/html/2602.03747v1) §4/Eq9–14、§5.1–5.2与§7.1。6分具体gap深入采用GT prompt→stopgrad rollout→reverse/noise context→recover GT监督，与真实action-inverse invariant分开；known future只训练接口，不授formal误差界、物理可逆或无限稳定。作者RealEstate/UE/Minecraft含额外post-training，Table1/2长horizon退化保留，不采数字/同总预算因果，未复现。root已实际对读必要方法/反证、967行正文及inverse verifier前后与末注，POST通过；作者必要预算/长horizon反侧已核，日级Gate待验。

- `SF-2026-ARXIV-2601-09452` — Daily `2026-01-16`；[MAD exact-v1](https://arxiv.org/html/2601.09452v1) §3.3–3.5/Table1–2/8–9。2+2+2=6，shared video-codec forecast/render与pseudoGT→pred消费具体gap深入；控制/时间/provenance、条件噪声与姿态信息丢失、全部阶段成本和direct-video/真实观测退路相邻。不采物理control/多样性普胜/单模块归因或跨机scaled timing；未核代码/复现。root必要源/owner写前通过并授Ch25窄锁，root实际296/298正文、reason-render/跨batch前后与1535末注非作者POST通过，锁释放，非日级验收。

- `SF-2026-ARXIV-2602-06219` — Daily `2026-02-10`；[global-forward/local-backward exact-v1](https://arxiv.org/html/2602.06219v1) III-B/E/F、Algorithm1、IV-A–E/TablesI–II与V。6分具体gap深入仅采用全局观测前向与当前policy刷新局部latent/reward梯度分责；DMO沿先前工作，一步accuracy不是derivative accuracy/真实无偏。PushT N10与Cube N3、PPO128vsDMO64和宽松success criterion、4h/12h play及intent标注边界保留；总offline/refresh成本、hardware/precision未披露，不采安全proxy或总体预算保证。root必要原源/owner已核准窄整合，root实际正文/邻接及末注非作者POST通过；未核artifact或复现，不授日级Gate。

- `SF-2026-ARXIV-2601-09699` — Daily `2026-01-16`；[SAM3-DMS exact-v1](https://arxiv.org/html/2601.09699v1) §3–5/Eq1–4/Table1–4。2+1+2=5，具体独立bank/group-average写门污染边界深入；逐对象q与共享p分账，未校准错拒/漏写、维护成本及one-by-one退路相邻。有限SAM3/RTX A6000匹配对照，不授ID真值、物理状态/安全或全开销保证；未核代码/复现。root必要原源/owner写前通过并授Ch25窄锁，root实际两段/前后邻接373–387及本末注非作者POST通过，窄锁释放；日级未验。

- `SF-2026-ARXIV-2602-10044` — Daily `2026-02-12`；[Optimistic World Models exact-v1](https://arxiv.org/html/2602.10044v1) §3–6/Eq4–10、A.1–2/A.4。2+2+2=6，具体 imagination advantage×transition logprob 回写 dynamics、entropy/replay 拟合分账的差额深入；tabular 渐近不移植神经 POMDP，α崩坏/任务反退及额外训练成本近正文，不授可达性/regret/uncertainty 校准。独立reviewer必要source、root实际owner写前通过；实际正文、邻接与末注经root非作者POST通过，窄锁释放；未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-10104` — Daily `2026-02-12`；[Olaf-World exact-v1](https://arxiv.org/html/2602.10104v1) §3–4/A/F。2+2+2=6，具体owner差额深入：冻结effectreference局部坐标对齐；差分均值望远镜/环境混淆，非全序/真实action因果；未核实现或复现。必要source独立通过、root实际owner写前通过；实际正文、邻接与末注经root非作者POST通过，窄锁释放；非日级Gate。

- `SF-2026-ARXIV-2602-11021` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.11021v1)；ContactGaussian-WM exact-v1 §III-B–D与IV的必要支持/反侧。2+1+2=5，shared render/collision geometry与分阶段/限定gradient差额深入；不授深穿透准确、真实动力学可识别、40Hz控制或物理安全。root必要原源/current owner及邻接PRE通过并授窄锁；root已实际顺读新增两段、前后交接与末注，非作者POST通过，未核代码/复现，日级未授。

- `SF-2026-ARXIV-2602-13977` — Daily `2026-02-18`；[WoVR exact-v1](https://arxiv.org/html/2602.13977v1) §4.1–4.3、§5必要 budget/Franka 结果与KIR/PACE消融/limits。2+2+2=6，keyframe有效误差深度与低频policy-distribution refresh差额深入；keyframe人口/真实prefix、模拟success mask非真值、一次2500轨迹refinement非无限co-evolve、总compute不匹配与两物理任务限制近正文。root必要源与实际owner PRE通过；实际正文、完整邻接及末注经 root 非作者 POST 通过，窄锁释放，日级未验。未核实现或复现。

- `SF-2026-ARXIV-2602-16229` — Daily `2026-02-20`；[FLAM exact-v1](https://arxiv.org/html/2602.16229v1) §4/5/6与C.4。2+2+2=6，all-current状态耦合/per-factor-action分责具体差额深入；GT未来抽动作、带标签decoder、DCI非因果/非全面优越、slot与联合训练成本保留。root必要原源/actual owner PRE通过；作者及root实际正文/完整邻接/自身末注顺读，非作者POST通过，窄锁释放；未核代码或复现，非日级验收。

- `SF-2026-ARXIV-2602-17909` — Daily `2026-02-24`；[exact-v1](https://arxiv.org/html/2602.17909v1) §2.2/3.2–3.3。2+1+2=5，sparse-range GP mean/variance geometry gate具体差额深入；angular/local RBF/noise假设与mask threshold、GEN3C固定/不同sensor人口、未隔离variance独项及逐pixel求解成本近正文，不授概率校准、物理真值或完整world-control。root必要source/actual owner PRE通过并授窄锁；作者正文/完整邻接及末注实际顺读、限定diff-check通过，窄锁释放，root非作者实际正文/完整邻接/自身末注POST通过。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-16356` — Daily `2026-02-20`；[exact-v1](https://arxiv.org/html/2602.16356v1) §III、Arti4D/关键匹配评价与containment/pose-depth限制。2+1+2=5，joint model/current state/child-motion分账具体差额深入；GTsegments、child IoU/组合错误、建图匹配费用与旧static/fresh observation回退近文，不授完整自主或安全。 root必要原源/actual owner PRE通过并授窄锁；作者实际正文/完整邻接已顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放。未核实现或复现，非日级验收。

- `SF-2026-ARXIV-2602-17365` — Daily `2026-02-21`；[CUWM exact-v1](https://arxiv.org/html/2602.17365v1) §3/4、Table5、Appendix A.2/A.4。2+1+2=5，具体owner差额深入；文字变化→渲染与模态拼接反侧；single-step匹配/GT coverage、额外forward/judge与fresh-observation回退近正文。root必要原源/actual owner PRE通过并授窄锁；作者实际正文/完整邻接已顺读，root非作者实际正文/完整邻接/自身末注POST通过，锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2601-04453` — Daily `2026-01-10`；[UniDrive-WM exact-v1](https://arxiv.org/html/2601.04453v1) §2.3–2.4/Eq7–15及必要评价/配置。2+2+2=6，plan-first/joint visual supervision 具体差额深入；非推理图像反馈，loss口径/分辨率非matched/mASE反退、8H200有限费用与专用planner回退近文。jan10_books_audit 必要原证/actual owner PRE通过，本日 post-audit-20261007.md §3；作者实际正文/完整邻接/自身末注已顺读，root 非写入者实际正文/完整邻接/自身末注 POST通过，未核实现/复现，不授日级 Gate。

- `SF-2026-ARXIV-2601-05230` — Daily `2026-01-10`；[LatentAction exact-v1](https://arxiv.org/html/2601.05230v1) §3–4/6–7。2+2+2=6，continuous/VQ 容量与 inverse/teacher-forced forward 接口具体差额深入；camera-relative 非actuator/三种选择压力不一、action-only不动/负βKL隔离、训练与decoder/CEM费用及VQ/真实标签回退近文。jan10_books_audit 必要原证/actual owner PRE通过，本日 post-audit §3；作者实际正文/完整邻接/自身末注已顺读，root 非写入者实际正文/完整邻接/自身末注 POST通过，未核实现/复现，不授日级 Gate。

- `SF-2026-ARXIV-2601-05138` — Daily `2026-01-10`；[VerseCrafter exact-v1](https://arxiv.org/html/2601.05138v1) §3.1/Eq1–5及§3.2/必要反侧。2+2+2=6，static BG pointcloud/对象mu+fullSigma 的载荷具体差额深入；投影分支非像素独立、ObjMC中心非完整state验收、aesthetic反退与16×96GB/380h有限费用及新观测回退近文。jan10_books_audit 必要原证/actual owner PRE通过，本日 post-audit §3；作者实际正文/完整邻接/自身末注已顺读，root 非写入者实际正文/完整邻接/自身末注 POST通过，未核实现/复现，不授日级 Gate。

- `SF-2026-ARXIV-2601-05239` — Daily `2026-01-10`；[PlenopticDreamer exact-v1](https://arxiv.org/html/2601.05239v1) §3.1–3.3/Eq6–10/Alg1–2及必要反侧。2+2+2=6，整视频双向frustum检索/temporal packing 与容量具体差额深入；几何非遮挡真值、Alg2删项/k1不推进隔离、context非单调/translation反退和32H100有限费用及有界view回退近文。jan10_books_audit 必要原证/actual owner PRE通过，本日 post-audit §3；作者实际正文/完整邻接/自身末注已顺读，root 非写入者实际正文/完整邻接/自身末注 POST通过，未核实现/复现，不授日级 Gate。

- `SF-2026-ARXIV-2601-08731` — Daily `2026-01-15` 增量；[Cago exact-v1](https://arxiv.org/html/2601.08731v1) §3.1–3.3/Alg1–2/Theorem1、§4及F.4/G。2+1+2=5，真实采集支持域→BC延伸→imagined训练具体差额深入；计数不认证轨迹TV/任意reset，标签限定、图像匹配/真实交互费用与普通replay/保守采集回退近文。root必要原证及actual owner PRE通过；作者已顺读实际正文与完整邻接，root非写入者实际正文/完整邻接/自身末注POST通过，Ch25窄锁释放。未核实现/复现，不授日级Gate。

- `SF-2026-ARXIV-2602-10102` — Daily `2026-02-12` 补遗漏；[VideoWorld2 exact-v1](https://arxiv.org/html/2602.10102v1) §3–5.5/T2–3、§8/T4与§9评价器。2+2+2=6，appearance prior/动态code与motion条件stop-gradient分责具体gap深入；prior联合适配而非冻结，T3非完整factorial，CALVIN 2k labels 1.87低于22k labels 2.36、OpenX混训额外数据及code容量反退均保留。root必要Source/actual owner PRE通过；作者实际段/完整邻接已顺读，root非作者实际新277段、270–290完整邻接及本注POST通过，Ch25锁释放，不授DAY。未核代码或复現；完整硬件/precision/E2E成本未披露，不授生产收益或真实因果world state。

- `SF-2026-ARXIV-2602-12063` — Daily `2026-02-14` 补查；[VLAW exact-v1](https://arxiv.org/html/2602.12063v1) §3–6/Table1/Figure9。2+2+2=6，WM真实成功+失败、BC真实/筛选成功、RM代理三目标样本分工的具体差额；Table1误报减少而漏报增加属于world-model event预测，不冒充RM阈值对照。五任务/两轮、单任务消融、同real-rollout数不等总费与共同错误/真实BC回退近正文。不采用摘要收益数字、附录收敛或安全保证；未披露运行成本写Not Disclosed，未核artifact/复现。root必要Source包经 review_20260214 独立必要Source、actual owner及逐字PRE通过；root窄写一段和本注，review_20260214 实际正文、完整邻接及自身末注 POST 通过，Ch25窄锁释放，不授整日完成。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2603-07799` — Daily `2026-03-11`补查；[MWM exact-v1](https://arxiv.org/html/2603.07799v1) 必要原证72–118/119–342，2+2+2=6；自产context与冻结backbone/AdaLN LoRA调节的具体差额深入。review_mar11_continue实际Source/Ch25 owner与逐字PRE通过，root授原383完整段后/long teacher前一段与本人末注窄锁；作者实际348–406完整邻接（起段输出缺口已补）及controller交接复用。sIC接口缺口、perceptual非动力学真值、CEM与训练人口费用、openloop/stop边界近文；作者实际写入，review_mar11_continue非writer实际完整正文/邻接与本人注POST通过，root已释放窄锁，不授DAY、实现核验或复现。

- `SF-2026-ARXIV-2603-08361` — Daily `2026-03-11`补查；[ΔVLA exact-v1](https://arxiv.org/html/2603.08361v1) SUP_CORE_08361.txt101–320/536–797/915–997/1018–1062必要方法、评价及直接反侧，2+2+2=6；类型化当前prior/冻结paircode/动作预测具体差额深入。review_mar11_continue实际必要Source、Ch25完整owner与逐字PRE通过，root授原338完整motion-render段后单段与本人注窄锁；作者实际332–350旧邻接及Ch24/26交接复用。Learnedcode非物理差/动作、attention非独立、预测吞吐非feedback与全部费用/旧路径近文；未核全表、pixels、代码或复现。作者实际写后正文与邻接已顺读；review_mar11_continue非writer实际332–352完整邻接/新340及本人1683注POST通过，root已释放本项锁，不授DAY。

- `SF-2026-ARXIV-2603-08519` — Daily `2026-03-11`补查；[AtomVLA exact-v1](https://arxiv.org/html/2603.08519v1) III/IV必要setup与配对/V/VI/B（SUP_CORE_08519.txt98–239/313–349/429–561/791–903），2+2+2=6。只采示教状态候选futurelatent双目标与动作锚的离线反馈分工；特权目标/非真实访问状态、无独立D消融/flow更新接口未闭合、静态stage及全费用/真实feedback退路近文。T1/T3口径/算术与有限真机人口反侧保本日证据，不授可执行GRPO、安全或无hacking。review_mar11_continue必要Source/actual唯一owner/逐字PRE、root实际Ch25局部接纳并授本段及本人注窄锁；作者actual387–408完整邻接与有效Ch24/26交接已读、已写；review_mar11_continue非writer actual新增395/完整387–410及本人1687注POST通过，root接纳并释放锁，不授DAY。未核pixels、artifact或复现。

- `SF-2026-ARXIV-2603-09241` — Daily `2026-03-12`补查；[RAE-NWM exact-v1](https://arxiv.org/html/2603.09241v1) §3–6/Tables1–4/A1–2。2+2+2=6，dense latent rollout/decoder/planner分责gap深入；不采probe因果、DINO真值或普遍安全/速度，RECON和SPL反侧及全部候选求解费用保留。未核图像点数、代码或复现；Source/date/逐字PRE经mar12_independent_continue独立复核通过，实际写入获root窄锁，root非作者已实际顺读正文/完整邻接及逐字PRE，actualPOST通过，窄锁释放；未授DAY。

- `SF-2026-ARXIV-2603-11395` — Daily `2026-03-14` 补查；[ARROW exact-v1](https://arxiv.org/html/2603.11395v1) §3.1–3.4/4.1–4.4.1/5.1–5.2.1/6。2+2+2=6，有限 replay 双人口与跨 episode reset 的具体差额深入；同总容量、固定混合比例、预定 reward scale、新任务样本效率反侧及完整费用保留正文，不授无遗忘、最优比例或物理控制保证。root 必要 Source/实际 owner 与两段 PRE 经 mar14_supplement 独立复核通过，root 窄写两段和本注；mar14_supplement 实际非写入者顺读新正文、完整邻接和本注 POST 通过，窄锁释放，不授 DAY。未核代码或复现。

- `SF-2026-ARXIV-2603-13215` — Daily `2026-03-17`补查；[exact-v1](https://arxiv.org/html/2603.13215v1) 必要核心见本日SUP_PRE_SFT_TASTE_STEVO，2+2+2=6。action启动/observation遮挡双Control→progress/physics/coherence三Evolution差额深入；条件分母、Gemini同族judge/人审agreement非physics真值、表2/3群体歧义近文。supp_mar17作者必要Source/实际owner与逐字PRE经review_mar17_18独立局部通过，root授两段及本人末注窄锁后实际写入；review_mar17_18实际非writer顺读479–513与本注1711、回对必要原证及逐字PRE，局部POST通过；不授DAY。未核代码或复现。

- `SF-2026-ARXIV-2603-14948` — Daily `2026-03-18`补03/17；[WorldDrive exact-v1](https://arxiv.org/html/2603.14948v1) 必要§3.1–3.4/4.1–4.5/Tables1–7，2+2+2=6。只整合付费候选world rollout teacher→部署latent forecast→critic的分工，保teacher bias/候选域、oracle ceiling、局部质量/成本反侧及真实观测/动作提交authority，不授物理安全/预算匹配/SLO。resume_review17_18非准备者实际必要Source、Ch25完整owner邻接与两段逐字PRE正式通过；root授本两段及本人末注窄锁后resume_mar18实际写入，resume_review17_18非writer实际完整958–985及1723–1731本人1729/邻注回对原证与逐字PRE，局部actualPOST通过，不授DAY。未核artifact或复现实验。

- `SF-2026-ARXIV-2603-16871` — Daily2026-03-19补03/18；[exact-v1](https://arxiv.org/html/2603.16871v1)必要§3–5/A–D/T2–12，2+2+3=7。只采用同一camera pose的行动积分/生成条件与generatedlatent索引、有限staticgame反侧；不授真实map、动态物理、安全或实时。外部动作映射/训练人口、伪pose、量化一致性指标与局部耗时边界保留，未核代码/复现。

- `SF-2026-ARXIV-2603-15759` — Daily `2026-03-19`补03/18自然日；[exact-v1](https://arxiv.org/html/2603.15759v1) III–V/Eqs1–3/Alg1/TableI、VI及A–D直接配置/反侧。2+2+3=7；仅采用冻结E/C/R/V/baseπ、真实监督更新f再规划的受限更新面分责。sim价值/表示迁移前提、同预算非同架构、单任务/有限实机与重建反益、全部预训/采集/搜索成本保留；未核代码、实验复现、最坏控制deadline或物理安全。

- `SF-2026-ARXIV-2603-16860` — [DreamPlan exact-v1](https://arxiv.org/html/2603.16860v1) §III-A–C/Eqs1–5、§IV-A–D/TablesI–III与§V。仅采用真实探索训练 action-video 预测、预制想象偏好与部署移除逐候选搜索的有限接口；judge/model 共同偏差、单 primitive/部分进展分母与全费用近文，未采用 Eq5 通用 ORPO 配方、实采人口口径或稳定/安全保证，未核 artifact、全部图像点值/视频或复现。

- `SF-2026-ARXIV-2603-16669` — Kinema4D：[exact-v1](https://arxiv.org/html/2603.16669v1)，必要§3.1–3.3/Eqs1–2、§4.1–4.4/Tables1–4、§5及G.1–G.3/H TablesVI–VII。URDF/FK robot pointmap 条件、软 mask 和联合 RGB/XYZ 生成的受限分工；真实成功率高估、sequence normalization/pseudo geometry、已执行轨迹回放与名义候选分验、物理失败和非实时/全费用边界保留。未核代码、全部定性附件或复现，不授物理安全/开放世界正确性。

- `SF-2026-ARXIV-2603-18336`：[ManiDreams exact-v1](https://arxiv.org/html/2603.18336v1)，必要III–VI/Alg1/TableI及VII限制；只采用每candidate state-context实例重建/传播与有限统计消费接口。保targetpose sync/新扰动、mean/per-axisvariance非support、allinvalid未披露、N1且nocage对照、三task单扰动人口/极端退步、宽度反退和同步forward费用；不授任意backend/物理安全/零费/尾延迟或一般simtoreal，未核实现/复现。

- `SF-2026-ARXIV-2603-17375` — [StereoWorld exact-v1](https://arxiv.org/html/2603.17375v1)必要§3/Eq1–9、§4/T1–5/§5、S1及S2.3/S3–5直接预算/长程/场景反侧。仅保留视频位置块的附加相机条件与rectified双目同刻横向读取；保非等价full4D、init/矩阵实现未认证、标定与深度候选、质量反退/无场景约束和全费边界，不授任意rig、物理控制、全费用或实时保证；未核代码/复现。

- `SF-2026-ARXIV-2603-17808` — [EVA exact-v1](https://arxiv.org/html/2603.17808v1)必要§4/Eq3–9、§5/T1–4/§6及B/C/D/E1直接反側。仅真实轨迹IDM→生成帧动作差分代价→视频后训练的有限反馈；保静止/接触reward-hacking、IDM支持域、任务反退、reward尺度未闭合及全费用/时序边界。不授硬控制、安全、完整recipe或高频保证；未核代码/全部像素或复现。

- `SF-2026-ARXIV-2603-17735` — [TAPESTRY exact-v1](https://arxiv.org/html/2603.17735v1)必要§3、§4.1–4.2/T1–3及§5。仅显式mesh几何条件→appearance视频→UV/神经渲染消费、已有partial texture条件二次补齐；保学习条件非硬约束、自遮挡/拓扑/照明限制、定性展示和速度反侧/全费用，不采精确视点/融合recipe、必覆盖、真实世界动态或控制保证。未核supplement像素、代码或复现。

- `SF-2026-ARXIV-2603-17652` — [VectorWorld exact-v1](https://arxiv.org/html/2603.17652v1)必要§3/Eq1–10、§4/T1–3、A3–4/A10/A12–13/T7、A14相关T8–15、A15.4/A16。仅motion-code合成初始化与保旧latent的frontier补齐接口；保伪历史非观察、soft penalty/residual/filters、表文冲突与质量反退、表示遗漏和计时/全费边界。不采完整MeanFlow/行为recipe、唯一因果、物理安全或整闭环实时保证，未核代码/全部像素或复现。

- `SF-2026-ARXIV-2603-19979` — Daily `2026-03-24`补查；[X-World exact-v1](https://arxiv.org/html/2603.19979v1)必要§3–6/数据接口。2+2+2=6，仅异质control port/history资格与生成/真实状态分责；future kinematics非actuator，C2V L0非worldmodel，chunk内bidirectional/4step/selfrollout/DMD与FIFO不授persistentstate/实时。保定性短片/两例非受控量化、额外条件/detector/teacher/全部费用及NotDisclosed配置；不采硬几何、无串扰、海外迁移、真实控制/物理安全或SLO，未核代码/图像或复现。

- [ReLaGS2603.17605 exact-v1](https://arxiv.org/html/2603.17605v1)：必要§3–4/Table1–7与Appendix7/10/11/16。仅静态Gaussian重建上的嵌套实体地址/关系候选查询；保外部监督、GT对齐/封闭词表评价、筛选/剪枝反侧与storage/显存/完整费用分账，不采精确ROFA守护、空间关系真值、动态transition或控制SLO。未核artifact/图像或复现。<!-- source-family:SF-2026-ARXIV-2603-17605 -->

- `SF-2026-ARXIV-2603-19675` — Daily `2026-03-24`补查；[DynFlowDrive exact-v1](https://arxiv.org/html/2603.19675v1)必要§3/Eq4–15及§4/T1–5。原2+2+2=6，仅离线world-conditioned mode监督/部署移除预测器与latent平滑资格；保flow目标/anchor冲突、zero-norm未护、十步反退、CR同值、backbone/ego混杂及训练/部署全部费用。8RTX4090与不同数据合同分开，不授完整recipe、物理稳定/真实安全、唯一因果或零开销，未核代码/图像或复现。

- WorldAgents `arXiv:2603.19708v1`：[§3–5/§6.1](https://arxiv.org/html/2603.19708v1)，本轮supp_mar24实际必要方法/AND admission、T1/2反侧与配置；采用静态生成历史临时重建退化门，不授硬mask/strict geometry、独立3D gold、完整物理world理解或控制安全。双VLM、所有重试/历史重建渲染和API均付费；不复现/遍历附件。

- `SF-2026-ARXIV-2603-20607` — [VLA-MBPO exact-v1](https://arxiv.org/html/2603.20607v1) §3–5/Alg1、D/E.2/F；2+2+3=7，仅chunk末多view条件生成与真实buffer起点有限branch训练接口。保chunk中间信息损失、n1/2/4/full反侧、不同TV量/learned reward未认证、partial observation和全部真实/生成/训练费用，不采精确值差界、几何硬一致或真实控制安全。LIBERO与Arx/Galaxy五任务仅局部，8H100费用/实机控制记录频率分账；未核artifact或复现。

- `SF-2026-ARXIV-2603-21104` — [CounterScene exact-v1](https://arxiv.org/html/2603.21104v1) §4–5/A/B；2+2+2=6，单target直接guidance/联合响应与空间-时间约束差额深入。保GT future mining、selected人口/best16、ORR/短horizon反侧；p时间轴、CR/HBR人口和Eq30非rotation-invariant制动代理不授执行/因果证据。不采最小干预、真实SCM/causal invariance/道路安全或通用realism，全部生成/挖掘/梯度费用，未核artifact/复现。

- `SF-2026-ARXIV-2603-21315` — [FluidWorld exact-v1](https://arxiv.org/html/2603.21315v1) §4–6、§7scope、A/B.1。2+1+3=6，stencil/reaction预测器与内部积分/视频horizon双预算差额深入。仅有限无动作视频机制可行，保训练更慢、patch/engine/bio混杂、EffectiveRank口径、schematicbaseline与多步反退；不采严格sole-variable、自修复唯一性/物理真实、普遍稳定/linearwallclock或控制安全。AMPFP16/4070Ti/b16/~801K64px仅局部，未核artifact/图像或复现。

- `SF-2026-ARXIV-2603-23497` — [WildWorld exact-v1](https://arxiv.org/html/2603.23497v1)必要§3.1–3.3/§4–5/Table1；原7分。仅状态/观察记录、测量支持域与全程GT条件/初态递归条件分责；保tracker的GT-on-GT误差、人审删争议人口、过滤/行为分布及全部费用。有限游戏200样本不授全隐藏状态可识别、预算因果、长程动力学或真实控制安全，未核代码/图像或复现。

- `SF-2026-ARXIV-2603-23413` — [I3DM exact-v1](https://arxiv.org/html/2603.23413v1)必要§3–4/Eq5–7/T1–2与S1/S3–5；仅空间误差评分/互补reference选择、另支对齐条件共同适配。保非校准分数/零canvas、静态reversal代理/异采样对照、视觉反退与generatedbank漂移/线性费用；不授严格3D覆盖、真实动态、最优/无费或实时控制，未核artifact/图像或复现。

- `SF-2026-ARXIV-2603-23376` — [ABot-PhysWorld exact-v1](https://arxiv.org/html/2603.23376v1)必要§2–6/Eq1–2/T1–3；仅标定动作的2D多channel条件与proposer/scorer分责的有限偏好训练接口。保自动问答非physics真值/同族偏差、zeroinit非无损、指标反退/人口划分未披露、固定view无closedloop与制备/N候选/参考/训练推理全费；不授严格physics、通用OOD、安全或实时，未核code/全部图视频/复现。

- `SF-2026-ARXIV-2603-24587` — [DreamerAD exact-v1](https://arxiv.org/html/2603.24587v1)§3.1–3.3/§4.1–4.4。仅latent reward/有限vocab探索支持与离线GT前提分责；保EP反退、代理安全与全费，shortcut单帧时间非闭环SLO。不采完整reward/GRPO概率recipe、零hallucination或真实驾驶安全，未核artifact/复现。

- `SF-2026-ARXIV-2603-22892` — [VLGOR exact-v1](https://arxiv.org/html/2603.22892v1)必要§3–5/Eq1–3/T1–2/A/B；仅固定初视觉/改targetbehavior的联合future-image/action生成与离线消费接口。保goal/action条件身份、奖励state映射未披露、data预算/schema/目标函数口径不闭、局部simulation与全制备训练生成费；不授truecounterfactual、完整recipe、实机安全或SLO，未核code/全部图值/复现。

- `SF-2026-ARXIV-2603-24506` — [PhyGenesis exact-v1](https://arxiv.org/html/2603.24506v1)§3–4/T1–4、C/D/E。仅corrupt→可靠outcome的条件修正与GT渲染支持分责；保任务条件改变、critical选择/style适配、Pref口径差与权重反退及全費。不采formalfeasibility/physics/safety或全budget保证，未核artifact/全部图像或复现。

- `SF-2026-ARXIV-2603-24541` — [SEGAR exact-v1](https://arxiv.org/html/2603.24541v1)§3–4/Table1/4.2。仅real/aug条件分责与hybridhistory续推资格；保object跨mask碎裂/buffer闪烁/singleStyle、maskedmetric样本未披露和全费。不采硬preservation、cachecontroller/SLO或真实安全，未核artifact/全部图像/复现。

- `SF-2026-ARXIV-2603-25716`：[Hybrid Memory / HyDRA exact-v1](https://arxiv.org/html/2603.25716v1) §3–6、Eqs3–6；motion-aware token retrieval 与强制 local window，仅 HM-World/Wan1.3B 局部消融。WorldPlay zero-shot 分开，不授 DSC 为真实 dynamics、≥3 主体/严重遮挡或控制安全；未核 artifact 或复现。

- `SF-2026-ARXIV-2603-25685` — [exact-v1](https://arxiv.org/html/2603.25685v1) §3–4/Eq1–7/T1–2、0.B/T3–11及0.C；仅公共prefix/私有continuation与受限reward更新接口。保筛选/prefix/reward直接反侧、录制fidelity与小人口policy-ranking分责及模拟乐观偏差；不采exact improvement、β→0 supervised、全最优/真实安全或生产SLO，未核artifact/全proof/复现。

- `SF-2026-ARXIV-2603-26193` — [exact-v1](https://arxiv.org/html/2603.26193v1)§III-A–D/IV-A–C/TII–III/V；2+1+2=5。逐目标视野覆盖与条件空间压缩，保MCfrustum非遮挡/真值、训练随机与推理max资格、90/360反侧及压缩质量费用；不采实时、worldtruth或控制安全，未核repo/全部图/复现。

- `SF-2026-ARXIV-2604-01001` — Daily2026-04-03；[exact-v1](https://arxiv.org/html/2604.01001v1)§3.2–3.3/5.1/5.3–5.5/Table2/必要fusion appendix，2+2+2=6，仅generated-frame对象更新与下一render状态接口；保121frame two-clips连续误差反侧、Sim3/TSDF非现实truth、遮挡/pose和全費，不授长程稳定/物理安全，未核图像、实现或复现。

- `SF-2026-ARXIV-2603-28887` — Daily 2026-04-02补04-01自然日；[exact-v1](https://arxiv.org/html/2603.28887v1) §3.1–3.3/4.1–4.3/6.1/10，2+1+2=5。只采静态ego-warp→visibility/masked-completion分责；Eq2 conditioning mask与complement loss范围不闭、τ²非exponential，不照录recipe。平面/AE/插值依赖、辅助组件联变、distributional fidelity非persistent scene identity、dynamic规则层与全部费用近文；未核实现/复现或物理安全。

- `SF-2026-ARXIV-2603-28963` — Daily2026-04-02补04-01；[AutoWorld Scaling exact-v1](https://arxiv.org/html/2603.28963v1) §3.2–3.3/§4.1/§4.4 Table3，2+1+2=5，动态change监督→future occupancy→局部/全局motion条件的差额深入。保validmask/ego warp、非无偏目标/非motion真标签、无agent identity；IID8×4且去DPP，MA dynamicIoU .71/RMM .7618/minADE1.4334仍弱于semantic .73/.7651/1.4081。WOSAC1s历史/8s10Hz/32rollout/1Hz replan限定；均值/局部指标非真实安全。world免相关人工标签非全部pipeline无监督/免费，保制备/训练/双采样/校验费；未核代码、复现或完整DPP recipe，不倒灌v2。

- [Mem3R exact-v1](https://arxiv.org/html/2604.07279v1) §3.1–3.4/Eq3–10、§4.1–4.5/Table3–4；6分，为camera/geometry双状态分责缺口深入，仅采用不同写入/消费接口，不采Eq10完整recipe、Sim(3)原始metric真值或普遍质量/效率保证；必要Source、逐字正文及实际正文/完整邻接/本人注的非作者写后复核通过，未核代码或复现。<!-- source-family:SF-2026-ARXIV-2604-07279 -->

- `SF-2026-ARXIV-2604-08780` — Daily2026-04-14补Apr13，supp_apr14_author；[exact-v1](https://arxiv.org/html/2604.08780v1)标题Toward Hardware-Agnostic Quadrupedal World Models via Morphology Conditioning，必要III–VI/TI、PME/RSSM/ARN与sameμPPO/B2反侧。2+2+2=6具体gap深入，只采用static-spec条件transition与distribution-bound迁移；不授sufficient statistic、隐状态独立、普适物理/真实安全/WM唯一因果。reader必要Source/逐字PRE及实际正文/完整邻接/本人注POST通过，作者仅同步此注并实读回；未核代码或复现。

- `SF-2026-ARXIV-2604-08719` — Daily2026-04-14补Apr13，supp_apr14_author；[exact-v1](https://arxiv.org/html/2604.08719v1)§3.1–3.5/4.1–4.4/T1/3/4，1+2+2=5具体gap深入；只采training self-generated video feedback/online planner/offline video分责，不把offline control反馈移植到training实现。保Vicuna7B/SD1.5/AnimateDiff、8H80050k三阶段与matchediterations非FLOPs、worldquery+generator联变、longhorizon退化；4.1未来帧计数不闭不采完整recipe，不授真实safety/运行SLO。reader必要Source/逐字PRE及实际正文/完整邻接/本人注POST通过，作者仅同步此注并实读回；未核artifact/复现。
- `SF-2026-ARXIV-2604-07957` — [exact-v1](https://arxiv.org/html/2604.07957v1) III/IV/V及TableI/III；generatedvideo→derivedsemanticmap/planner→student监督的消费分支，保GT+pseudo优于pseudoonly、VLM筛选/2D误差非真环境导航或安全、全teacher链费用；不授action channel或生成groundtruth，未核实现/复现。

- `SF-2026-ARXIV-2604-09201` — Apr14补Apr13，exact-v1§3–4及必要6.1/6.3/6.4，2+1+2=5具体camera-producer/consumer差额深入；只采用语义condition→Euclidean轨迹分布/多尺度target监督→video接口，不采SE3/Lipschitz或CAM完整recipe。保CT200K伪pose、CameraBench100双expert观看视频与重绘混杂、VBench dynamic反退、32GPU型号/precision ND、224²b512lr1e-5、单GPU22.81+429.02s/28.91+39.48GB及完整总费/SLO边界。reader必要Source/date有效；reader finalPRE实际通过；supp_apr14_reader实际正文/完整上下邻及本人末注POST通过，作者已实读回，未核实现/复现。

- `SF-2025-WORLDPLAY-20251217`：Daily `2025-12-18`补Dec17自然日；[官方固定发布revision](https://github.com/Tencent-Hunyuan/HY-WorldPlay/blob/fc2e0e830e077dce40341c0478958e8c574b3e3a/README.md) News及[WorldPlay exact-v1](https://arxiv.org/html/2512.14614v1) §3.3–3.5/4.2、A算法1、C.3–4/F。作者Boyle，2+2+2=6，仅采用teacher/student history身份与clean-history反侧，不授完整RL recipe、分布全等、性能全面支配、真实动力学或安全，未核artifact/复现。Newton必要Source/6分/唯一owner§6、逐字PRE§7与root本日ROOT_REVIEW§1窄写许可已实际通过；Newton§8实际正文/完整两侧/本人note非writer POST通过，root本日ROOT_REVIEW§2实际读回接纳并释放窄锁；仅同步已发生行政事实，不授日级。

- `SF-2025-ARXIV-2510-19944` — Daily2025-10-23补Oct22；[Seed官方PAPER目录](https://seed.bytedance.com/en/public_papers)本日own PublishDate Oct22只授研究介绍事件，[Seed3D exact-v1](https://arxiv.org/html/2510.19944v1)§2/3/4/6/7/8/9必要域，2+1+2=5；只采生成资产→render/PBR/UV→engine collision/default参数与scale责任分工。保隐藏面生成、视觉proxy/14人43图、GT-MV改输入及完整费用，不授物理辨识、SOTA/免配置/接触或sim2real保证。未核实现/图片像素/复现；root必要Source/日角色、具体owner/逐字PRE已实际通过，按本日SUP_INDEPENDENT§6窄位保存一段及本注；root§7实际完整新增/完整两侧/本人注非writer POST通过并释放窄位，作者仅同步已发生事实，不授日级验收。

- `SF-2026-ARXIV-2604-16282` — Daily2026-04-21补Apr20；[exact-v1](https://arxiv.org/html/2604.16282v1)，2+1+2=5，chart/Itô目标具体差额深入。必要Source/精确条件与关键反侧、全费/旧路径均近正文，不授通用保证/物理安全或SLO。fresh实际Source/owner与修订PRE通过，root授本窄lease，作者仅写两段与本人注；fresh非writer实际正文/完整邻接/本人注actualPOST通过，root接纳指定lease释放；作者仅行政同步，不授DAY，未核artifact/复现。

- `SF-2026-ARXIV-2604-22240` — Daily2026-04-28补Apr27；2+1+2=5，v1§3.2～3.4/5.1～5.3/SuppA1/B1/B3/D2，prefix固定与future预测交接具体差额深入；保Table4/5 precision0.48/0.58不混、>8s限制、20Euler与traininghardware/precision未披露，不授zero shift、真实future/碰撞安全。reader必要Source/date/实际owner与逐字PRE通过，root授本两段+本人注窄lease，reader非writer实际正文/完整两侧/本人注POST通过，root接纳释放窄lease；作者仅行政同步本注并实际读回；未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2504-20995` — Daily2025-05-01补Apr30；[exact-v1](https://arxiv.org/html/2504.20995v1)3.2/4/5/Tables2–5/§7/Appendix1.1–1.3与current必要域，2+2+2=6，生成后geometry→inverse consumer差额深入。保相对/伪geometry与可见单表面、文字条件非任意actiontransition、Eq3/warp/参数未闭、realRGB/控制反退与全部费用，不授全世界状态/真机安全/精确solver或速度；未核图像视频/代码/复现。Newton§69必要Source/实际owner/逐字PRE通过，root已核当前完整两侧/本人注并授本单段窄位；Godel已保存并顺读完整新增/两侧/本人注，Newton§77一次非writer实际完整新增/两侧/本人注POST通过，root已消费接纳并释放指定窄位；仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2604-28161` — Daily2026-05-02补May1；exact-v1 III–VI必要层，2+1+2=5，运动学不变量/动力学差额深入；保GA短期更准、topology proxy/非real闭环、不同容量计时与全费，未核代码/复现。root C16实际必要Source/owner/逐字PRE通过并授本单段与本人注窄lease，作者已按许可保存，作者已actual顺读完整新增/两侧/本人注；root C18非writer实际POST通过并释放指定窄lease，作者仅行政同步既成事实并读回，不授DAY。

- `SF-2025-ARXIV-2506-24113` — Daily2025-07-02补Jul1；[exact-v1](https://arxiv.org/html/2506.24113v1)§3–5/Tables1–7及current必要域，Newton§8另实际B/Table8反侧，2+2+2=6，双消费者/周期性一步历史估计的具体差额深入。保生成动作非执行、proxy非完整sampler、detach/shape/loss未闭、10帧实际上界/跨论文预算与FID/规划分项反侧、4090模块计时非实时闭环，全部费用近文；未核图像视频/代码/复现，不授SOTA/物理安全。Newton§8必要Source/6分与具体gap通过，作者初提泛覆盖NC已据明确组合差额纠正，root已核逐字PRE与当前完整邻接并授本单段及本人注窄位；Godel按许可保存并顺读新增/完整两侧/本人注，Newton§11一次非writer实际完整新增/前后/本人注及限定diff POST通过，root已实际完整消费接纳并释放指定窄位；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2506-23126` — Godel，Daily2025-07-02补Jul1；[exact-v1](https://arxiv.org/html/2506.23126v1)§3–5/Table1/A1/B2/C必要，2+2+2=6。仅particle/material/ee-motion状态、softinteraction位移与点集双监督分工；保action索引/HD近似未闭、per-scene/感知误差、CD反退/异构observer与全部dense/规划费。不采真实力/通用材料/闭环安全或后版回填；未看图像素/核实现/复现，版本/回退为项目推断。Newton§80已实际完成本新增全文、完整两侧及本人注的非writer POST，通过即生效并释放指定单段；未作整日DAY。

- `SF-2026-ARXIV-2605-05092` — Daily2026-05-08补May07；[exact-v1](https://arxiv.org/html/2605.05092v1) §3–4/Table1–3；Table3 Δ非GTerror、no-ext/HM反侧、gate非真实因果。6分，具体owner差额深入，仅采正文受限接口；未核实现或复现。
- `SF-2025-ARXIV-2506-23135` — Godel，Daily2025-07-02补Jul1；[exact-v1](https://arxiv.org/html/2506.23135v1)§2–3/5/Eq1–8/Tables1–3/A/B必要，2+1+2=5。仅depthfeature→RGB与离线motion训练人口，保伪标/未来权限/未闭feature接口、消融反退/人判与模拟分账和全费，不采真实material/contact或部署安全。未看像素/全扩规模附件/核实现/复现，绑定和退路为项目推断；Newton必要Source/逐字PRE通过，root已协调指定单段/本人注；已实际保存并作者完整自读；Newton§103真实非writer完整新增/两侧/本人注POST通过，已生效释放指定窄位。
- `SF-2025-ARXIV-2506-23468` — Godel，Daily2025-07-02补Jul1；[exact-v1](https://arxiv.org/html/2506.23468v1)本地HTTP200/curl28部分原件中完整§3–5/Tables1–5/S8配置与workingmodes已到实际必要域，2+1+2=5。仅固定参数/前向feature-memory输入支持，保归一/初值/跨episode顺序、loss/ELBO未闭与全费，不采参数自学习/真实环境校准或安全；未读尾Table6以后/完整证明/图像素/实现或复现，reset/退路为项目要求。root已协调指定单段/本人注；已实际保存并作者完整自读；Newton§105真实非writer完整新增/两侧/本人注POST通过，已生效释放指定窄位。

- `SF-2026-ARXIV-2605-13740` — Daily2026-05-15补May14；[exact-v1](https://arxiv.org/html/2605.13740v1)§3–6/Alg1/Eqs5–10/A/C/D/F/G/H必要由readerR61一次实际Source、作者有限复用，2+2+2=6/latent下softkernel检验差额深入。保score非marginal likelihood、结构prior/10条人工轨迹、reward/termination局部权限、K可暂超及同LLM对照调用/planner差异；CPU/API总费与实际墙钟反侧，不授唯一辨识/最优控制/安全，未核实现/复现。
- `SF-2026-ARXIV-2605-12334` — Daily05-14补May13，作者exactv1§3–4/A1/B/C3必要，2+1+2=5，positiveactiondualnoise/同VLM筛组gap深入；保WMzero非policyzero/共错非physical、constant/flaggroup人口、早步/Goal/Object反侧、onlinecompute未配平与全费，无视频/实现/复现，root必要Source、actual owner与逐字PRE通过；独核实际域见本日SUP_REVIEW，不冒称作者全部域，root R20实际保存正文、完整直接两侧与本人注POST通过，窄位释放；非整日DAY。

- `SF-2025-ARXIV-2508-21542` — Godel，Daily2025-09-02补Sep01；[exact-v1](https://arxiv.org/html/2508.21542v1)§3/4/B.3/C.1/C.3/C.4/D.4/E及Tables2–4必要，2+2+2=6。仅posed2D监督可渲染latent→条件diffusion接口，保skip旁路/不同生成配置、符号权限/非校准posterior、GT-best/单样本反退、frustum/static/全部费，不授物理/全场景或LLM效果。验收/退路为项目推导；未看像素/核代码/复现。Newton57实际必要Source/具体owner/本逐字PRE通过，root已协调本指定单段/独立marker/本人注；已按稿实际保存，Newton67一次真实完整新增/完整直接两侧/本人注POST通过，本指定窄位生效释放；不预整日DAY。

- `SF-2026-ARXIV-2605-15843` — Daily2026-05-19补May18；[exact-v1](https://arxiv.org/html/2605.15843v1)§3.2/4.1–4.4/Eq3–8/§5.1–5.4/T1–3/§6/B1–5/Alg1/C1–2必要层由reader实际预读、作者完整消费，2+2+2=6。保Gaussian anchor与独立mesh/collision/pose交接、未辨识质量摩擦动态、T3 scene四人评退/object升与样本/预算/全费，不授物理recipe、sim2real、动态安全或普遍速度；未核实现/像素/复现。

- `SF-2025-ARXIV-2509-04213` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.04213v1)Cicero旧III/IV/VI-D与Newton60实际IV-A–C/V/VI-A–C/VII/T1及图注直接复用，2+2+2=6。仅sigma-history学得预测与已知sensor更新分责，保连贯历史假设/p4vs2、zero分母、有限模拟/积分器与sensor反侧/全费，不授belief校准/任意新系统或物理安全。未核代码/真实sensor或复现；作者当前完整owner两侧已读，Newton69逐字PRE通过，root已协调本指定精确位；本批准单段/独立marker/本人注已真实保存，Newton72一次真实非writer完整新增/直接完整两侧/本人注POST通过，本指定窄位已生效释放；仅记录既成事实，不预整日DAY。

- `SF-2026-ARXIV-2605-15391` — Daily2026-05-19补May18；exact-v1 §3/Eq3–7/§4/T1–2/A1–3/B2/C/D/E必要，reader R161唯一必要原证、作者完整消费，2+2+2=6。只clean预测几何约束与真实两round消费者；保DAP/CoTracker同源、σ主/附录和坐标尺度未闭、T1/T2反退及全费，不授GT物理/单pass、完整recipe、实现或复现。
- `SF-2026-ARXIV-2605-15725` — Daily2026-05-19补May18；exact-v1 §3–5/Eq1–4/T1–4/A1–3/C/D必要，reader R165唯一必要原证、作者完整消费，2+2+2=6。只同时间单位structure/content预测分责；保纯语义/物理失败、联变容量、C标注probe与D1动作adapter/FT、D2 GT执行candidate先知权限及全费，不授原规划保证/净SLO、实现或复现。

- `SF-2025-ARXIV-2509-03887` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.03887v1)作者46/Newton74实际III-A–D/式1–6、IV-A–C/TablesI–III/方法实验图注、V，2+1+2=5。仅同预测时间单位的history-guidance→当前帧scale/pose consumer分责；保mask/下标未闭、-O/-F输入、1s反退/六尺度延迟、无全因子与全部监督/感知/训练费，不授AR不可能性、causal无泄漏或物理安全。未看像素、核VAR/VQ代码/原split或复现；作者完整当前两侧已读，Newton78逐字PRE通过，root已协调本指定精确位；本批准一自然段/独立marker/本人注已真实保存，Newton81一次真实非writer完整新增/直接完整两侧/本人注POST通过，本指定窄位已生效释放，不预整日DAY。
- `SF-2026-ARXIV-2610-04540` — [exact-v1](https://arxiv.org/html/2610.04540v1)，Daily2026-10-07/Oct6窗，2+2+2=6；reader2 R2-26必要Source/date/owner，方法/主消融/费用/限制；literal PRE/实际POST另记，未核代码或复现。
- `SF-2026-ARXIV-2610-04585` — [exact-v1](https://arxiv.org/html/2610.04585v1)，Daily2026-10-07/Oct6窗，2+2+2=6；reader2 R2-27必要Source/date/owner，理论/方法/主反侧及C/D.4；literal PRE/实际POST另记，未核代码或复现。
- `SF-2026-ARXIV-2610-04767` — [exact-v1](https://arxiv.org/html/2610.04767v1)，Daily2026-10-07/Oct6窗，2+2+2=6；reader2 R2-31必要Source/date/owner，§III–V及skill validity/search/oracle反侧；literal PRE/实际POST另记，未核代码或复现。
- `SF-2025-ARXIV-2509-07945` — Bernoulli，Daily2025-09-11补Sep10；[ScaleZero exact-v1](https://arxiv.org/html/2509.07945v1) S2.1–4/Alg1/T1–10、A必要设置/B1/C1/C3/D1/E1与E2.1–3受影响理论，2+2+2=6。只采活跃任务/采集训练人口与阶段低秩容量反馈，保旧α可变/全T重算、真实表中反退、MT/ST及诊断block差异、有限路由假设/共享冲突与完整费用，不授全阶段严格理论/无遗忘/普遍20%计算节费；未核全部像素/代码或复现。root27实际必要Source/六分/唯一Ch25差额与15.1原一段/marker/本人注完整逐字PRE通过并新授本窄位，已按稿真实保存；root29一次真实非writer完整新增/完整直接两侧/本人注与限定差额POST通过，指定窄位生效释放，本轮第2新增实际整合。仅同步既成结果，不第三Source/书段或授DAY。

- `SF-2026-ARXIV-2605-25326` — Daily2026-05-27补May26，exact-v1§3/4.1–4.3/assembly与AppC必要域，root R43有限Source，2+2+2=6；单目观察/几何假设修正差额深入。保合成逆扰动/偏好与assembly分账、before-after非纯policy因果/全费，不授物理反馈或米制真值；未核代码/复现。root授静态pose段后/压力场景前单段＋本人注，作者真实保存并读回完整新增/两侧，root R51实际完整新增/完整直接两侧/本人注唯一POST已通过，指定窄位生效并释放；仅同步既成时态，不预日级验收。

- `SF-2026-ARXIV-2605-25371` — Daily2026-05-27补May26，exact-v1 III-A/B/D/E、IV-A/B/F/G、V必要，root R43有限Source，2+2+2=6；延迟对象形成/query粒度/cache接口差额深入。保GTdepth-pose与GFM演示分开、mapping失败/动态未处理/floor-view与全部制备/查询费，不授未见即不存在/控制安全；未核实现/复现。root授静态关系双段后/动态memory前单段＋本人注，作者实际保存并完整顺读两侧，root R51实际完整新增/完整直接两侧/本人注唯一POST已通过，指定窄位生效并释放；仅同步既成时态，不预日级验收。

- `SF-2025-ARXIV-2509-09210` — Carson，Daily2025-09-13补Sep12；[exact-v1](https://arxiv.org/html/2509.09210v1)§3–5/训练式/T1–6必要域，Zeno63首Source/Carson R52一次采用，2+1+2=5，唯一Ch25预测分支。只自产图与coarse末点再构图/fine分责，保非action干预/图非真值、K/指标反退、epsilon命名不一与全图/多候选费；榜单早结果不重计或作早正文。不采不确定性消除/任意规模/安全或净SLO，未核全像素/实现/真实驾驶或复现；Zeno69逐字PRE/root新授R52原三项后本次真实保存，Zeno75唯一实际nonwriter完整新增/完整直接两侧/本人注/限定diff POST通过，第12实际整合生效并释放指定窄位；本注仅同步既成事实，不第三核或预DAY。

- `SF-2025-ARXIV-2509-05661` — Darwin，Daily2025-09-10补Sep9；exact-v1§3–6/Eq1–7/T1–3及A1–4/A6/A8/A10必要，2+1+2=5，仅未来对象支持→逐对象关系预测接口。保GOA反退/虚构对象、R@K非horizon、权重文字/公式与KL生成桥未闭及全部费用，不采用完整recipe/长期可靠/持久ID或控制保证；未核像素/实现或复现。

- `SF-2026-ARXIV-2605-31111` — Daily2026-06-02补Jun01；exact-v1§3–5/7必要域，原6、regularizer作用坐标gap深入。只latent直接梯度支持分离非encoder参数独立；5.4仅progression-MSE负控、pooled phase非全局距离、选k/单seed/反退与完整费保留，不采正文异口径数字/唯一因果。root R57必要Source/当前owner/原PRE通过授本原单段/本人注，现已真实保存root R58已真实完整新增/完整直接两侧/本人注POST通过，指定窄位释放；未核可选实现/几何附件或复现，只同步既成事实，不预DAY。

- `SF-2026-ARXIV-2606-02479` — Daily2026-06-03补Jun02；精确v1必要方法/评价与直接反侧见本日SUP，原6，具体差额深入。独立reader R6必要Source/实际owner与单段PRE通过，root已读完整目标/邻接按原样实存；只采用正文限定命题，未核实现或复现，不授普遍因果/行动安全或加速。独立reader R10已实际完整新增/直接两侧/本人注POST通过，窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2509-10080` — root，Daily2025-09-16补Sep15BJT；Zeno195首准备、Carson103明确让出，root23一次实际采用exact-v1 III–V/式1–4/表I–VI与直接反侧，2+1+2=5，唯一Ch25未来目标/路径点条件的场景再读取差额深入。保ego预测非action/controller、地图预训练/跟踪/坐标依赖、Top5/Top10与MR反侧、范围非单调和全部费用；未核图像素/实现/实车或复现。Zeno203原三项纯PRE后root fresh真存并完整自读，Zeno205唯一实际完整nonwriter POST通过，I25生效且指定窄位释放；本注仅同步已成事实，不第三研究或预DAY。

- `SF-2026-ARXIV-2606-02553` — Daily2026-06-03补Jun02，root；[LongLive-RAG exact-v1](https://arxiv.org/html/2606.02553v1)§3–4/Alg1/Eq1–9/T1–3/A/E必要域，正式2+2+2=6；jun03_next_reader R157必要/actual Ch25原两段PRE通过。仅独立retrieval-key几何、局部反冗余/二阶smooth及key/context分责；保固定槽预算、单项指标反退、共享latent坐标限制、自产非事实/历史bank增长/完整造数训练读出费，不授无漂移/常数总存储或控制安全。未核图像素/代码/复现；root已在depth-residual完整段后/motion-aware组前按原两段真实保存，jun03_next_reader R158唯一真实actualPOST已通过，指定窄位整合生效释放；本注只同步既成事实，不第三必要/正文或预DAY。

- `SF-2026-ARXIV-2610-32657` — Daily2026-10-27，exact-v1 S3–4/S5 RQ2/Table2/RQ3与Appendix D/Algorithm1–2、Appendix E必要，2+1+2=5，仅history→futurelatent distribution→AdaLN policy consumer。保future只训练target/逐target可见性未闭、reward-free仍BC/新reward需critic交互、EMA目标熵非恒定/固定q界非optimal及模拟限域/全费；未读全B证明/全图附件或核代码/复现，不授真实未来/通用dynamics/净速或物理安全。实际独核/POST见本日REVIEW。

- `SF-2026-ARXIV-2610-31716` — Daily2026-10-27，exact-v1 §2–4/B/Appendix C/D.4必要，R113正式2+1+2=5（原B6设计纠错范围收窄）。只finite shared-block action Gram的metric/gain/方向分账；保currentbank非原runtime、primary严格与validation v3容差/292失败重跑、scale/outputmetric与onecheckpoint、−J反例及全费，不授smooth极限/闭环因果或训练改进，未核完整artifact/复现。实际独核/POST见本日REVIEW。

- `SF-2026-ARXIV-2610-35529` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.35529v1) §II/III、IV-A/B/C/E/F与VII必要，2+2+2=6，仅容量/访问窗口、外推预取与stale-set分责。保单scene/seed计时、低速盘emulation、重实现baseline、stall不含dequant/writeback、低bandwidth预取P99可能输ondemand、copy-effect/longgap画质损失和LingBot无质量收益；位置horizon独立，不授实时/无漂移/常数总存储/实现复现。sole必要/最小稿经具体长尾反侧修正后通过，实际SAVE/POST见本日ARXIV_MULTI/REVIEW。

- `SF-2026-ARXIV-2610-34663` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.34663v1) §3–6、C past decoder、D/E及G.4–5必要，2+2+2=6，仅temporal objective与past decoder的信息分工/预测—重建frontier，并分开equal-quality与equal-updates比较。保额外context/adapter与AE31vs42h、previous-frame训练/initial-frame rollout、λ/FID/horizon取舍、one-pipeline policyjudge六false-positive和未计training-seed变化；不授全链5x/7x、物理充分性/无漂移/实机复现。sole必要与完整最小稿/实际owner PRE通过，实际SAVE/POST见本日ARXIV_MULTI/REVIEW。

- `SF-2025-ARXIV-2510-08398` — Aquinas，Daily2025-10-11补Oct10；Godel R90 exact-v1 §3–5/式1/T1–3/C/D/F/G首次必要完整消费，396129B原件。2+2+2=6，仅隐含问项与事件识别→有序LCS的观察/聚合接口差额深入；保问项期待非消漏因果、额外事件不罚、含EF的1130/615口径冲突与total1608分责、Veo3-fast/少量人审与排名反侧及全费，不采统一metric recipe/内部因果或物理安全。未核全像素/prompt/外部代码/复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2025-ARXIV-2510-11512`：Popper，Daily2025-10-15补Oct14；整体消费Epicurus R11首次必要§3.2–3.3/4.1T1–3/§5/AppA/C/D2，2+1+2=5。只受控物理配对与denoising偏好sensor；不采ELBO排序精确等价/跨模型统一recipe，保noise/tie未闭、人评范围和全费。未第二Methods/代码/复现；PRE/SAVE/fullselfread/solePOST只本日canonical实际层。

- `SF-2025-ARXIV-2510-11682`：Popper，Daily2025-10-15补Oct14；完整消费Epicurus R12首次必要§III/Eq1–16/§IV，2+2+2=6。只mean-predicted-Q候选目标与真实首步反馈/低层控制分责；保方差打印不采、N6反退/人工basevelocity与全费，不授无偏Q/自治安全/SLO。未第二Methods/视频/实现/实机复现；PRE/SAVE/完整自读/solePOST只本日canonical实际层。

- `SF-2025-ARXIV-2510-11715`：Popper，Daily2025-10-15补Oct14；整体消费Epicurus R12首次必要§3.2–3.3/4–5/T1–4/AppA/C，2+1+2=5。只全视频条件生成扰动的运动probe；保marker/遮挡/分辨率反侧与全部分钟级费用，不采在线观测/对象ID/实时性。未第二Methods/视频/代码/复现；PRE/SAVE/fullselfread/solePOST只本日canonical实际层。

- `SF-2025-ARXIV-2510-09036` — Daily2025-10-14补Oct13；writer exact-v1§III–V/TI–IV首次必要，Planck R51关键核，2+2+2=6，联合多模态预测/动作条件与policy消费gap深入。保teacherdepth/mask、codec命名差额、三倍token对照/分项反退、TableIII子任务与total不闭和全费；不采物理理解/通用86x或sim2real。未核代码/视频/复现，整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-12088` — Herschel，Daily2025-10-16补Oct15；消费Cicero R35 exact-v1 §3.1–3.5/4/5.1–5.3首次必要，2+2+2=6，仅precondition激活laws/逐observable有支持组合与权重差额深入。保已给objectstate/extractor、条件独立/Eq1乘积/Eq4phi-logscore未闭、23scripted/8mutators/10trial、rank增伴fidelity可退及全部先验/环境/搜索费，不授raw本体发现或通用规划。未第二Methods/代码/复现；PRE/SAVE/fullselfread/solePOST只本日canonical实际层。

- `SF-2025-ARXIV-2510-12777` — Herschel，Daily2025-10-16补Oct15；消费Cicero R30 exact-v1 §3.1–3.3/4.1–4.2/T1首次必要，2+2+2=6，仅poke/query GMM边缘并行与coherent joint AR回灌差额深入。保video-track/static-camera proxy非真实force、mean可mode-average、uncertainty/EPE非全校准、小poke反退、3.8M/220M/2H200七日与另5M/8H200一日分设及全费，不授闭环SLO。未第二Methods/代码/复现；PRE/SAVE/fullselfread/solePOST只本日canonical实际层。


- `SF-2025-ARXIV-2510-15041` — Daily2025-10-21补Oct20；writer首必要exact-v1§4.1/4.2/Alg1/5.1/5.3/T2–3/6，Lorentz R15 key，2+1+2=5，handle-basis/energy共同学习差额深入。保零stiffness退化/1E、collision外置、20frame/cloth-hair禁界、对照能力/费用差异；partial267224/310904不冒全附录，不修N(1,0)/Chamfer render为完整recipe。未核像素/实现或复现。

- `SF-2026-ARXIV-2606-18375` — exact-v1 §3–5/Eq1–12/T1–4，2+2+2=6深入；仅crossview通路与DA3关系监督分责，保soft几何非保证/四格局部/指标反侧/全费，未核代码或复现。 sole必要/完整PRE及实际SAVE/fullselfread/独立POST均已通过（本日SUP_REVIEW R42–R64实际层）；仅同步既成状态，不另授DAY。

- `SF-2025-ARXIV-2510-16123` — Socrates，Daily2025-10-22补Oct21；exact-v1 §3–5/C.1必要，2+1+2=5，仅transition-successor retrieval替代学习动力学。保VAE预训/动作覆盖、oracle-action与planning分责、latent/decoded误差不等、有限方差与全费；未核代码/像素/复现，整体PRE/真实SAVE/自读/solePOST只本日canonical实际层。

- `SF-2026-ARXIV-2606-17680` — Daily06-18补Jun17，2+1+2=5，消费root§86首次必要3–4.4/T1–5，仅currentrollout SP/ID辅助-v-policyreward/actorconsumer。保部分可见/动作泄漏/逆映射多解、GRPO/GiGPO联合非唯一动力学、auxcosine/强系数与CDF成功人口反侧、T1/T4口径及局部1.6s非全SLO/全费。1.5/7B/8A100/3seed限作者配置，未核代码/扩SearchQA附件或复现；sole整体PRE§90通过，作者已窄SAVE，实际POST待后到记录。

- `SF-2026-ARXIV-2606-17906` — Daily2026-06-18补Jun17；精确17906v1，消费sole§104必要3–5/T1–2/Fig3。只world变更-v-actor消费/成功video更新和Gaussian-KL接口，pixel-v-flow分辨能力不等RL有效；仅LIBERO-Object与RLBench WaterPlants/8A8008小时，试验数/seed/precision/SLO未齐不补。Recovery演示非独立KL因果、flow-SDE likelihood不泛化否定ODE/base-noise探索，原6不变；未核code/复现，sole§109完整PRE通过，实际保存/自读/POST只按canonical真实层。

- SF-2025-ARXIV-2510-17709 — Socrates，Daily2025-10-22补Oct21；A20 exact-v1 §4/5/6及R39 key复用，task-return外层消费局部驻点policy sensitivity深入。保IFT/非奇异/光滑与真实return输入权限、toy非实机、完全inner与逆Jacobian/rollout全费，不采全局最优/可扩生产Sim2Real；未核实现/复现。整体PRE/SAVE/全自读/solePOST依本日实际层。

- SF-2025-ARXIV-2510-17482 — Socrates，Daily2025-10-22补Oct21；Tesla R36 exact-v1 §3/4/5及R53差额复用，history/waypoint dynamic queries、ego/时间监督接口深入。保未来GT只训练/推断固定时间、mask方向未闭、跨机FPS和无ego碰撞反侧、全训练/读取/控制费，不采物理因果/安全/未见场景保证；未核实现/复现。完整PRE/SAVE/全自读/solePOST按同日实际层。

- `SF-2025-ARXIV-2510-21447`：Daily2025-10-28补Oct27；exact-v1§3/4.1/4.3/5必要、2+1+2=5，writer已读支持/直接反侧待sole校准。仅语义相关物性扰动/模拟数据工厂/快速模型再校准分责；保同视频7:3/截断梯度/无GT代理与全费，不采唯一物性或守恒/闭环保证。未核实现/复现，PRE/SAVE/全自读/solePOST仅后到实际层。

- `SF-2025-ARXIV-2510-21232`：Daily2025-10-28补Oct27；R18必要/R25实际gap，2+1+2=5。仅近nominal但policy排序翻转的反事实审计，不采Eq9/2归一差异下通用K/regret；保局部上界/toy与全费，未核实现/复现，完整PRE/SAVE/自读/solePOST据本日实际层。

- `SF-2025-ARXIV-2510-21361`：Daily2025-10-28补Oct27；R19必要/R25实际gap，2+2+2=6。仅完整短trajectory组合/连接资格与PC摊销，保高维反退/kinematicinvalid/随机平均plan和全费；未核实现/复现，完整PRE/SAVE/自读/solePOST据本日实际层。

- `SF-2025-ARXIV-2510-20952`：Daily2025-10-28补Oct27；消费sole R36 exact-v1§4–6/weighting必要及R39 actual gap，2+2+2=6，posterior/双decoder接口深入。保被动预测非反事实WM、两pass/单步训练、loss容量/异horizon比较与未校准反侧，全部训练/推理费；不扩天气/医学知识，不授真实解释/控制。未第二Methods或复现；PRE/SAVE/自读/solePOST以本日实际层为准。

- `SF-2025-ARXIV-2510-25765`：Daily2025-10-31补Oct30，exact-v1§3–5/T1–5，2+2+2=6，必要R45复用；只静态prior/canonical几何/显式joint的逐对象优化差额。保六state/disk/Trellis-LoFTR、3000iter/H100606s与metric人口/反退，不移植平行轴0/0指标/任意multijoint或真实动力学安全，未核像素/代码/复现。R53全文PRE/root窄位后实际SAVE，自读/POST据本日canonical真实层。

- `SF-2026-ARXIV-2610-34564` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.34564v1) 2/3.1–2/4/5.1混杂5.3/B/H/J/K/N/O首次独立必要/date通过，2+1+2=5；author只2/4拟采接口/actualowner全肩。固定world100/变cameraP；所谓densitymatched是输出detected/frame接近floor，P10/30 model/floor7.11/7.48、7.68/7.39仍>GT约5，非主动匹配物理density。P10两run7.11/13.08与bestval/final混用、单trainseed/48h不同A40或A100非fixedsteps/同硬件；CI28episodes(无event n<28/volume另列)不含trainseed。Huepalette/coview令ceilingP2/10/20/30=14.8/51.9/14.3/7.9不可跨P直接比；GTnearest6px与reciprocal不同分母/wholetrackID非开放识别。Recordedruleactions随生成邻域漂移可失配；720GPUh只worldtrain另codec/eval/CPU，dense多P²费用保。只评价/人口混杂及多view支持分责，不采全策略/真实intervention/控制安全或代码复现；root授18375后单段/note，actualPOST以后到记录为准。

- `SF-2026-ARXIV-2610-33566` — Daily2026-10-28补Oct27；[DTTD exact-v1](https://arxiv.org/html/2610.33566v1)§3.1–3.4/4.1–4.3/A1必要，2+2+2=6，仅同generator沿同path dense selfteacher/sharedcamera pose比较sparse候选、与内部geometry/跟随代理分责的离线偏好接口；不授teacher真观测或可执行动作。任意s的Ts/索引非整数与端点i+1 guard未闭，当前.125/.25/.5/1有具体sharedposes，不发布通用插值recipe；perpair自由depthscale/Sim3会消绝对scale，静态可低reproj，VGGT训练与评价共享估计器不构独立truth。ScanNet train10K pairs/test但n/resolution/frames/evaldrawseed/HW/dtype/fullwall ND；WanFun1.3B、student12/teacher4/UniPC40/CFG5/shift5、LoRAr64α128/β500/3k+3k+4k仅update匹配，不含全部teacher/采样/evaluator费。T5 s.5 depthonlyCamMC.6349优both.6372、T6 both.6216劣relativeonly.6168；dense ATETrans DTTD.158356高于VideoGPA.149542（越低越好），dynamicdegree也退，不授所有指标同向。T4full denseIQ.4398与T1.449773冲突不合并精确点，累计消融不隔离各组件唯一因果。唯一v1Sat24 09:35:13UTC/无Comments，DOI findable/title/arxiv.content registered27 04:06:40Z联合公告界BJT27；未核代码/全部视频/复现。Sole首次必要/date通过，root授CT-1第二段后/19979前两段与本人注，author真实SAVE后完整新增/两肩/note自读，待sole一次actualPOST不预I。

- `SF-2026-ARXIV-2611-00596` — Daily2026-11-04（Nov03BJT）；[X-World1.6 exact-v1](https://arxiv.org/html/2611.00596v1)，2+1+2=5。root R116准入/R182窄必要、合法公告与actualowner/完整稿层复用，不重旧CSF/CCD/DMD或整report。只采source-frame-slot与直接空间mask支持；firstlatent交通初态重复给四组非四次观测，分支外无directupdate不保后续传播外区不变、schedule/actor须另验，未专门消融不归整体收益与完整优化SLO。保投影/维护/训练全费与回退；未核代码/复现，作者实际SAVE及完整新增/两肩/本人注自读，实际POST以后到root真实记录为准。

- `SF-2026-ARXIV-2611-02857` — Daily2026-11-04（Nov03BJT）；[exact-v1](https://arxiv.org/html/2611.02857v1)，原件`papers/2026/11/_sources/daily-20261104/slice4-2611.02857-v1.raw`。source_slice首次必要读§3–5采用机制/设置/流式消融与AppA/B/C2/C5直接边界，2+1+2=5，iteration-independent几何更新及freeze/refresh接口差额深入。保持续观测注入、整态RMS与扰动训练，stationarity非收敛、stable-wrong低重叠反例、共享KV非通用压缩；固定map查询排完整建图/索引，GT pose/NetVLAD与arrival输出非后refine、完整训练/host缓存/探测刷新费用分账，不授动态世界真值或SLO。source_slice实际owner/完整稿经root PRE，已按授权SAVE并自读，实际POST待root；未核代码或复现，不预I/DAY。

- `SF-2026-ARXIV-2611-02699` — Daily2026-11-04；nov04_admission_calibration首次必要读[Right Ranking, Wrong Scale exact-v1](https://arxiv.org/html/2611.02699v1)§3–7必要setup/主控制/不确定性/纠错/限制及AppA等价声明/B数据compute/J必要synthetic与逐项梯度反侧，3+1+2=6。仅rank-v-scale-v-tail、shared-mean历史与per-member传播/单步sampledMSE收σ差额；原法未承诺Gaussian区间，保小trajectory分母/unknown released训练集、独立ensemble容量混杂、NLL跨seed恢复未稳、recalibration mixed与无policy训练/全部费用，不扩大为实证控制失败。作者重建/gradient/code发现非本人运行；未遍全部附件/原RWM版本、实现或复现。root R222实际owner/完整PRE并授conformal三markers后/WoVR前单段及本人注；本人已实际SAVE并完整新增/两肩/本人注自读，实际POST待root，不预I或DAY。

- `SF-2026-ARXIV-2611-02341` — Daily2026-11-04（Nov03BJT）；[AgiWorld exact-v1](https://arxiv.org/html/2611.02341v1)，2+2+2=6。`nov04_source_slice`唯一首次必要§2后/§3–5核心与§6必要协议/完整T2消融/两个agent定性例；root actualowner与原两句逐字PRE后仅授本段及本人注。仅低可靠点的内容读取与遮挡资格分责、早期可靠生成参照的冲突更新；保generated confirmed不是真实观测、earlier-first非现实truth、mostly-static训练/超过50m排除与Occ单开translation/FID反退，不把联合Rel归为单条件因果。固定五帧condition不等全历史RGB/depth/pose或总memory恒定，四forward不含DA3/codec/surfels/检索/agent/review重试及完整训练费用；实读域未披GPU/dtype/全链wall/seedCI不补造。未全§9、视频像素、代码或复现，不授无限一致或物理行动。实际SAVE及完整新增/直接两肩/本人注自读后交root唯一POST，本注不预I/DAY。

- `SF-2026-ARXIV-2611-00758` — Daily2026-11-04窗Nov03，2+2+2=6；root首次必要[ReDate exact-v1](https://arxiv.org/html/2611.00758v1) §3–5核心/主机制与直接反侧、结尾、B1 tracker/B2 timestamp-context、C1完整protocol/C2 metric audit，本人不第二Methods；本人实际读Persistent memory/freshness原段与Failure modes两肩，按root逐字窄PRE写入。仅采集时钟与动作日志确认的state-valid time分责；保agent-only状态变更/日志完备的严格假设、真实tracker近似、逐token局部有效性、不能创造未观测视角与全费。未核全40页、Lean artifact/代码或复现，不授现实真值、通用恢复或物理控制安全。本人实际SAVE后完整自读新增、直接两肩及本注，实际POST待root，不预I/DAY。

- `SF-2026-ARXIV-2611-00513` — Daily2026-11-04窗Nov03，2+2+2=6；root首次必要[WorldSketch exact-v1](https://arxiv.org/html/2611.00513v1) §3定义/§4全机制/§5设置、baseline接口、matched overlay/contact/恢复反侧、失败导航与§6限制，实际338–858/947–1015/1112–1252/1370–1425；本人不第二Methods。仅VLM任务运动学假设、metric测量与contact×wholebody独立求解/真实effect更新分责；保有限单刚性关节simulation/手写contact、非校准Bayes或最小充分证明、真实传感支持/较少调用仍更慢及全费。不授实机通用成功或物理安全，未核全40页/代码或复现。本人按root窄PRE于typed world-state原段末追加三句，完整改后原段、前confusing-model/校准肩、后anti-collapse及本人注实际自读；实际POST待root，不预I/DAY。

- `SF-2025-ARXIV-2511-04552` — Turing，Daily2025-11-08补Nov07；仅精确PDF-v1 §2.3/3–5直接方法/标准对照/§7/A/C必要，2+1+2=5，posterior conditional-map更新器与summary/组合权限差额深入；HTML-v1首页2026日期不当2025 Methods。保逐步训练对预训一次/partial posterior、stationarity/支持、近似conditional非joint/混合保证、极尾筛选/ABC参照非truth、coverage/参数反退与Alg4省θ等配方未闭及全费；不采金融/实控、一般Bayes精确或净实时。未核全E/F/图像素/代码或复现；完整PRE/root精确位/实际SAVE/fullselfread/same solePOST只本日后到真实层。

- `SF-2026-ARXIV-2611-00023` — `nov04_source_slice`，Daily2026-11-04补Nov03BJT，2+2+2=6；[FORCE exact-v1](https://arxiv.org/html/2611.00023v1)本日`slice46-2611.00023-v1.raw`，首次必要实际读§3–6全部core579–1231、C2255–2278/E2442–2461相关训练/速度反侧，未全18p/附件、原图、代码或复现。仅持久pair关系与逐步运动状态分责、编辑写入和配对effect-delta消费者；保给定pair身份、central持续关系/同simulator传播器先验、true-nonzero人口/coverage×cos非幅度、rederive使编辑衰退及distance-only选择反侧。GT状态另训另评分仅1seed、逐步oracle与Gaussian-noise两seed只诊断，不授感知唯一因果、任意噪声精度阈值或真实contact安全；train rawcentroid/flow与eval smoother/差分velocity、train/dev/独立heldout及SE/SD分账，全训练/定位/缓存、oracle与noise重训、配对rollout和独立核验均计费。root完整原三句PRE后本人按PhysiCalWorld/OccSim唯一窄位实际SAVE，完整新增/直接两肩/本注自读；实际POST待root，不预I/DAY。

- `SF-2025-ARXIV-2511-03953` — Turing，Daily2025-11-08补Nov07；[exact-v1](https://arxiv.org/html/2511.03953v1)§II–VIII/式1–36/两定理完整证明/T1及直接caption必要，2+1+2=5，仅双候选conditional-score差/有界累计与真实drift/mixing分验的具体缺口加深。DF half、pair非P⊗P、post初态/混合常数、μest小于同尺度Doeblin下界及曲线/T1量尺争议继续隔离，不采用原falsealarm/delay常数/定量、任意未知变化/生产保证；保score与divergence误差不同及全费。未核像素、原轨迹/源码/复现；完整PRE/精确位/实际SAVE/fullselfread/同sole实际POST仅本日canonical后到生效，不预DAY。

- SF-2025-ARXIV-2511-03077 — Faraday，Daily2025-11-07补Nov06；WorldPlanner exact-v1题摘/I/III–V、Alg1–2/式1–6/T I及PDF p2–8必要，2+1+2=5，MULTIMODAL-WORLD-MODELS同play生成proposal与global/local候选支持分责gap深入。保WM内100初态/额外任务video与三真机展示分账、prior非硬支持、signedweight/阈值recipe未闭、horizon退步及全费用；不采实时/普遍迁移、唯一降幻觉或物理安全。未核图像素/视频/数据代码或实机复现；PRE/root精确位/SAVE/fullselfread/solePOST按本日canonical后到实际层，不预签。

- `SF-2026-ARXIV-2611-04870` — Daily2026-11-05窗Nov04，2+2+2=6；消费nov05_independent_slice S32 exactv1 §3.3.4/§4.3及必要反侧、S37唯一actualowner/完整两段PRE，作者实际读WorldPlay/HorizonDrive完整肩接受。只episode自产history与局部score支路分责；保十轨迹/长程漂移/quality与speed配置分域、非真实worldstate/全费用，未核实现或复现。solePRE窄SAVE，自读/actualPOST以后到真实记录为准。

- `SF-2026-ARXIV-2611-04028` — Daily2026-11-05窗Nov04，2+1+2=5；消费nov05_independent_slice S35 exactv1 §3.1–3.2/A/C/D必要与S38唯一owner/完整单段PRE，作者实际读两压缩轴/层次rollout完整肩接受。只DAT预测/重建排序与可截断依赖；HG动态定向解释的公式/实配争议不采用，保像素反退/近似proxy/全费，未核实现或复现。solePRE窄SAVE，自读/actualPOST以后到真实记录为准。

- `SF-2026-ARXIV-2611-03937` — Daily2026-11-05窗Nov04；2+2+2=6；slice S144 exactv1 §3–5/表2–3/B1–3/B5–7/C1–3/D5/E必要、S145 staticreader-v-motion想象实际gap深入/完整单段PRE。保Real估计geometry非simexact、两支训练同涨非唯一CSI、samecheckpoint55.7→50.7反侧与不同recipe/全费，不授GTintermediate已验证/真实控制。作者亲读完整probe前肩/reactive完整后肩与相邻交接接受后窄SAVE/fullselfread；未核图像素/代码/实现或复现，sole actualPOST按后到真实记录，不预I/DAY。

- `SF-2025-ARXIV-2511-05972` — Daily2025-11-12补Nov11；DWM-RO exact-v1 III-D/Eq17、IV-A–D/Eq18–46/Alg1、V-A–D/TableI及VI由writer首次必要，2+2+2=6，跨独立RSSM修正的坐标/共同意图强说法反侧深入。官方v1 PDF13页/p8 Eq43亦缺乘系数，SHA c1ea2d1eacb799b292053382f1a226ab8ad23c3f34c666417fbd5ca50c25a738；不补原recipe。保异坐标±x/actor同动作反侧、选择性反馈与模型counterfactual、单参与者/支持/全费和真实硬件缺层，不采无线实际QoS/去相关必益/实时或全规模净速。未核图像素/代码/仿真或设备复现，必要独核/完整PRE/授权SAVE/selfread/solePOST以后到canonical实际层为准。

- `SF-2025-ARXIV-2511-06649` — Daily2025-11-12补Nov11；SAML exact-v1 sole R24决定事实/R323完整必要，6分，语义tail proposal→prototype/适配consumer gap深入。保参数KL非逐sampleuncertainty/经验rarity、gamma正时Eq16/17更偏base反文字override、b_tail归一/部署时钟未齐，D Eq30分别排序W1非pairedrank（TI1,2/ADE2,1 loss0）与T3 minADE文字/minFDEcaption/各模型自选尾不同人口；不补完整recipe/普遍rank/真实安全。保全时域和MTR反侧/倒车意图失败、bestK非决策保证、3090作者21ms非全服务/总费；未核图像素/code/weights/实训，完整PRE/窄SAVE/fullselfread/sole实际POST只canonical实际层。

- `SF-2025-ARXIV-2511-10383` — Daily2025-11-15补Nov14；same sole R125首次exact-v1生成元/RKHS/HJB/IMEX/证明直接依赖与有限评价必要由writer全文消费，2+1+2=5，仅reward-free动力学资产→受限reward/value consumer差额深入。保v1常数模/联合误差分块与policy slice/二阶域/IMEX附录及reward符号反侧、核N³/N²与全部求解/回归费；currentv2实际去constant/噪声权限/迭代和数值窄修不回填v1、不采其全新理论。不授原绝对界/任意目标最优或高维净省；未核像素/源码/外引全证明或复现，完整PRE/窄SAVE/fullselfread/same sole实际POST只本日后到事实，不预签。

- `SF-2025-ARXIV-2511-06252` — Daily2025-11-12补Nov11；MrCoM exact-v1 §2–5/Eq1–24/T1–3/A两Alg/B1–4证明/D超参必要same sole R419首次，writer消费，2+1+2=5，仅context/history latent分路与scenario value训练consumer gap深入。保expert初context/真实适配、action跨域映射缺口、prior→posterior KL非自动MI界/constantlatent反例、连续density value与时钟未闭；Cπ=∂sΣπ=0非TV Lipschitz，π(a1|s)=s在.5/.6反例，TV.1>KL.0204与reward0/1零误差return差1/(1−γ)反例保。T1仅10/12、T2/3各7/12列max/局部反退与全expert/多分支/真实imagined训练费用保；不采三error普遍界/固定网zero-shot/全最优或净速。未核像素/code/实训；全文PRE/原稿SAVE/fullselfread/soleactualPOST只后到真实层。

- `SF-2026-ARXIV-2607-00457` — Daily2026-07-03补Jul02；exact-v1 §3/4.1/4.3/4.4/B1必要域，2+2+2=6，sole R19 Source。仅novelty选择异构预测头/参数TTT时钟差额深入，保Σ稳定、先验/共同变化、HAZARD反侧和仿真/全费边界。未核代码/实机或复现，same sole完整PRE已通过、root已授本窄位，作者真实保存并读回；same sole实际POST R24已通过、指定窄位已释放，不预日级。

- `SF-2026-ARXIV-2607-00808` — Daily2026-07-03补Jul02；exact-v1§4–6与仅7.1目标必要，2+2+2=6，same sole R43 Source。仅tracked-local-flow parts/MAT→两dynamics真实action消费差额深入；保wholeencoder共变、flow/camera/tracker、有限仿真/五seed与全部预训RL费。未核代码/图像像素/实机复现；same sole R46完整PRE通过，root窄位许可后作者实际SAVE/完整受影响段自读，actualPOST待same sole。

- `SF-2025-ARXIV-2511-12882` — Popper，Daily2025-11-19补Nov18BJT；MTV-World exact-v1 §3.1–5/4.1–3/T1–2/§5与Fig2/3实际像素，事前2+2+2=6，Mill R470/471准入/联合日/完整标准。仅标定末端光迹视频+初帧prior→多view生成接口真gap深入；保完整点图/规范view共存、future mask权限、单view/任务反退、自动J非task成功、Fig3中途低后回升/遮挡非唯一因果与全部费。395 zero-shot人口/0%绑定未闭不补普遍OOD或零总预训，未核完整融合recipe/代码/实机。完整PRE/原核稿SAVE/fullselfread/同sole actualPOST以后到本日canonical实际层为准。

- `SF-2025-ARXIV-2511-12977` — Popper，Daily2025-11-19补Nov18BJT；ArtiWorld exact-v1 S3.1–3/S4.1–4/T1–5/S5与PDF4–6/8必要，事前2+2+2=6，Mill R500/502/504/505准入/联合日/完整受限标准。仅原part/mesh身份→global/local token→非数值JSON树/另估joint URDF消费真gap深入；保逐part normalize/metric transform歧义、人工分割、collision/inertial省略、defaultzero-v-Fig2占位分责。名义ID/OOD/ALL及10scene-v-25计数未齐、JSON DLD .029反胜.14/4B OPD反退与全费保，不采精确全可用/全自主或无损物理。未图像素/代码/仿真/机器人复现；PRE/SAVE/fullselfread/sole实际POST只本日canonical后到层。

- `SF-2026-ARXIV-2607-04978`，[exact-v1](https://arxiv.org/html/2607.04978v1#S2)§2/3/5，2+2+2=6；只联合latent/action多consumer与边缘训练/未查询mode耦合，保goal-blind、mean非marginal、drop-video反侧/21M模拟及全费。root必要/owner及完整PRE实际通过并授局部位；作者实际SAVE/fullselfread，root实际POST待核，未复现。

- `SF-2026-ARXIV-2607-05238`，[exact-v1](https://arxiv.org/html/2607.05238v1#S4)Setup/Method/Verification/Experiments/Discussion必要，2+2+2=6；只有限hardwinner/set与codebook/shuffle/realroute存在-v执行，保三mode均值反例、usage梯度未核、rare-mode/seed与全费。不采完整mode保证/精确更新recipe，未运行artifact；root完整PRE/两肩实际核通过并授窄位；作者实际SAVE/fullselfread，root actualPOST待核。
- `SF-2026-ARXIV-2607-05352`，[exact-v1 PDF](https://arxiv.org/pdf/2607.05352v1)p7–14/17–22/25–26/30–32必要，2+2+2=6，HTML404后PDF200且p13视觉核；只fixedplayer view/action绑定与codec生成-v重建，保ARR/steps预算非全compute/未命令动作及全费，未读59页全附件或复现。root已实际核完整PRE/直接肩并授局部位；作者实际SAVE/fullselfread，root actualPOST待核。

- `SF-2025-ARXIV-2511-20937` — Daily2025-11-28补Nov27，2+1+2=5；消费R25 exact-v1 §2–3/A3.2/B2.3–5必要，仅观察排序/变化与两向subset资格gap深入。保29轨迹/8972相关QA、14–15%acceptedpair省真predicate、human240×3 agreement非truth、real960/三scene单模型与p非等效性；未核实现复现，不授causal action/通用世界模型。
- `SF-2025-ARXIV-2511-20325` — Daily2025-11-27补Nov26，消费sole R59 exact-v1主稿§3–5/式1–18/T1–3必要；writer实际PDF12p/source全清单/main/exp活动-v注释恢复，2+2+2=6，仅危险条件/几何重投影合成标签-v真实action后果gap深入。保无反应碰撞仿真、gate非硬忠实、普通WM-RL反退/表加值冲突、附材/配置未得及全费；不采comment配置、完整RL/RFBrecipe/真实安全因果，未核图像素/实现/复现；完整PRE/实际POST依本日后到。

- `SF-2025-ARXIV-2511-20870` — Daily2025-11-28补Nov27，2+2+3=7；R27 exact-v1 §2–6/A/B/D必要，仅latent-v-observation TV与single-v-multireset消费者gap。保finite F/realizable/separability、n*m*(m-1)/2判别费、horizon/coverage与AppD版本交集；不照错t0索引反例，不授连续黑盒/实机恢复，未核代码复现。

- `SF-2026-ARXIV-2607-05543` — Daily2026-07-09补Jul08；[exact-v1](https://arxiv.org/html/2607.05543v1) §3–7/C1–3/D3及更正T9必要，2+2+2=6，仅临时geometry证据→persistent occupied/free/unknown因果更新差额深入。保首hit可见性估计/相关观察非独立校准、静态11类与pose/prune风险、主表语义口径纠正和局部FPS非全链；不授真实地图/动态安全/硬内存界，未实机/源码复现。真实PRE/SAVE/sole actualPOST见本日canonical。
- `SF-2025-ARXIV-2511-18886` — Daily2025-11-26补Nov25；消费R193 exact-v1§3–6/Eq1–12/T1–3/配置与camera接口必要，2+2+2=6，仅action→首图伪几何条件与固定首项/有限FIFO检索gap深入。保20容量/top3非完整长期、depth/codec时钟未齐、500路径非独立scene、H20每轮25s/23.72GB与更快反侧、proxy/全费；不采physicalstate/无限memory/实时或安全，未核图点/视频/实现/复现。PRE/SAVE/POST依实际后到。
- `SF-2025-ARXIV-2511-18173` — Daily2025-11-26补Nov25；writer事前P/2+2+2=6后读exact-v1§3/Eq1–14/§4/T1–4/§5补充配置/§6定性文字必要，仅整段body全局调制与逐帧pose读取gap深入。保mocap未来权限/坐标共轭推断、13→32帧与flattenM、Vipe/SAM代理/各轴反退、PEVA支持不匹配、额外高分辨率/8秒定性及全费；不采真实动力学/任意body泛化/长程或实时安全，未核图像素/视频/代码/复现。PRE/SAVE/POST依实际后到。

- `SF-2026-ARXIV-2607-06516` — Daily2026-07-09补Jul08；原2+2+2=6，exact-v1 §3–4/B/D标准，唯一committed-layout前缓存-v临时forecast去噪/跨查询latent继承边界差额深入。保生成history仍可受旧forecast、离线LiDAR/track模板privilege、同训练logs换道非场景泛化/反应planner、mask proxy/尾flush与全费；不采用AppendixC静止趋势定理、无未来泄漏/实车安全/生产SLO，未核视频/实现/复现。完整PRE/实际POST依本日后到，不预I。

- `SF-2025-ARXIV-2511-21113` — Daily2025-11-28补Nov27，2+1+2=5；R63 exact-v1 §3–4/limits必要，仅EIGproxy控制生成/repair与派生GS写回gap深入。保Laplace/PSD trace/diagonal/ray假设、真实sparseLiDAR监督、8scene/训练近帧支持、6mNTL反退/全费；未核图像素/实现复现，不授校准EIG/新观测或道路安全。
- `SF-2025-ARXIV-2511-21256` — Daily2025-11-28补Nov27，2+2+2=6；R71 exact-v1 §3.2–4.5必要，仅外给LiDAR场景/SDE匹配与自产历史NM gap深入。保未来box/ego特权、176×20frame长程/SDE9.5s反退、range非所有returns/真实world状态、配置未披与全费；未核像素/代码实机，不授单帧自主/无误rollout。

- `SF-2025-ARXIV-2512-00074` — Daily2025-12-03补Dec02；exact-v1§4–6/AppF，2+1+2=5，Source§7/R16；仅无真实action标签的差分latent/双向预测/EMA防坍塌gap深入。保future leakage仍可能/非真实action识别、best-checkpoint选择/固定single-view与20trial、全部训练与控制费；不授因果可逆或全组件必要/安全，未核图像/实现复现。PRE/SAVE/POST以后到实际记录。
- `SF-2025-ARXIV-2512-00041` — Daily2025-12-03补Dec02；exact-v1§3–4/6，2+2+2=6，Source§7/R15；仅在线candidate rollout→I2V→原planner score/首步commit差额深入。保testSR/NE反退、val表文不齐、镜面/depth/pose与gate非安全、模拟/全部生成投影规划费用；不授全指标因果提升或真机SLO，未核像素/代码复现。PRE/SAVE/POST以后到实际记录。

- `SF-2026-ARXIV-2607-08312` — 2026-07-11 omission supplement / 2607.08312v1：R45标准必要；冻结投影/非梯度计数绑定/split受限替代，不授necessary/categorical失败或零collapse，Gaussian-vorthogonal不补recipe，保teacher/漂移/全费。

- `SF-2026-ARXIV-2607-10630` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 S2.2/S3.1–3.3/S4.1–4.2/S5与D3–4标准必要及role-opponent/frozen-response接口gap域深化。仅模型内role-conditioned稀疏opponent→冻结分布→reference-retained planner响应；保同模型counterfactual非真实介入、pair gain非事故概率、host×planner比较/realism/nominal反侧与全训练rollout费用，不采C附录理论、全局最坏覆盖或实驾安全。未核代码/复现；真实PRE/SAVE/selfread/sole POST依后到本日canonical记录。

- `SF-2025-ARXIV-2512-00883` — Daily2025-12-03补Dec02；exact-v1 §3–6，2+2+2=6/sole R116；仅modality-specific预测/reward-vbeam首动作真实刷新gap深入。保76scene/4500trajectory/固定铃声/.15秒配对、三stage/8A100与reward尺度未齐、SR55.3→55.2及其它反退/全费；未核音画像素/实现复现，实际POST以后到记录。

- `SF-2025-ARXIV-2512-00294` — Daily2025-12-03补Dec02；exact-v1 III–VI/TI–X，2+2+2=6/sole R43；仅同步depth/pose→anchor/typedgraph→测量consumer gap深入。保214scene/1736object/1120query单帧人口、softscore非hardgate/withinreach非可达、4.74s冲突/状态协议未闭及全费；未核实现/实机复现，实际POST以后到记录。

- `SF-2025-ARXIV-2512-00493` — Daily2025-12-03补Dec02；exact-v1 §3–5/Alg1/T1–3/6/7，2+1+2=5/sole R53；仅generatedmesh尺度→knownscale poseconsumer gap深入。保VecSet→voxel→SLAT/normalpaint、五方程四未知/四轮、>500滤后scene/GT depthnormal与FilterReg对齐、seed0及全费ND；未核像素/实现复现，实际POST以后到记录。

- `SF-2025-ARXIV-2512-00961` — Daily2025-12-03补Dec02；exact-v1 §2–4/6及A–C，2+2+2=6/sole R134；仅generatedgoal→video/FB两个rewardconsumer gap深入。保occupancy×ρ非hitprob、ψ384/512接口/随机z-vgoal未闭、every128原r_env+shaping、十episode非trainseed/有限模拟与全费；未核实现复现，实际POST以后到记录。

- `SF-2025-ARXIV-2512-03522` — Daily2025-12-05补Dec04；exact-v1 III–IV/Eq1–13/Alg1/TI–VI必要，2+1+2=5，资格sole R67。仅prior多label频率/queryconfidence→邻居context→几何consumer差额深入；保频率不归一/非jointposterior、非one-to-one、COCO/LVIS与detector变化、success-v-allframe分母、分项/τ反退、i9图链时间非全FM端到端和全费。不采永恒identity/通用实时SLAM安全，未核实现实机图/复现；PRE/SAVE/POST以后到实际canonical。

- `SF-2025-ARXIV-2512-01119` — Daily2025-12-03补Dec02；exact-v1 §3–7/A/B3/C/D/E1/E3/E4，2+2+2=6/sole R159；仅表示选择-v缺观测prior续推/重接差额深入。保排序/伪码未闭、约2n模型求值、至少一clean传感与强噪反退、Cosmos单视频非robot/全费；未核代码/视频或复现，不采安全/无偏拒采保证，实际POST以后到记录。

- `SF-2025-ARXIV-2512-01204` — Daily2025-12-03补Dec02；exact-v1 §3–5/6.2/7/8，2+2+2=6/sole R166；仅canonicalmesh-vyaw-v尺度/placement-vsimconsumer差额深入。保72coarse/8×140优化、单anchor/metric不唯一、collision反侧/160view选优、4090九对象1930s非全setup和全费；未核视频/代码或物理复现，实际POST以后到记录。

- `SF-2026-ARXIV-2607-12547` — Daily2026-07-16补Jul15；exact-v1 §2/3.1–3.3/4、A.1/C.2必要，2+2+2=6；只macro支持偏置/高层stagecommit与低层replan差额采用域深入。保oracle只诊断、CEM terminalproxy盲区、offset50/75反转、50episode/3seed/各自best-sweep及全费；未核代码/复现，不排所有hierarchy/VQ或较大DINO。R64必要及R67实际owner/逐文PRE通过，作者按授权窄位SAVE并自读，actualPOST待同root。

- `SF-2026-ARXIV-2607-11594` — Daily2026-07-15补Jul14；2+1+2=5，exact-v1 III/IV-B/C/E/V标准必要与跨scene端点图-v局部路径-v运行trigger差额深入。保0.05unit2D投影/候选漏项、maxretry best非硬门、100case1–5scene/20人核与templatebaseline混杂、specF1反退、真实transition/外观分责和全部重造运行费；不授全玩家体验/三维物理或生产保证，未核代码/复现。实际PRE/SAVE/selfread/sole POST以后到本日canonical计。

- SF-2025-ARXIV-2511-23030 — Daily2025-12-02补Dec1；2+2+2=6，R135标准/R216实际gap，§157仅active Gaussian-v-diskmap/独立keyframe LRU与loop修订时钟深入。保项数非全HBM界/可见集去重未闭、粗grid少约束/停输入10s/几何render反退/Jetson与全费，不采无限恒内存无漂移；未核代码复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-23465 — Daily2025-12-02补Dec1；2+1+2=5，R170必要标准/R224实际gap，§162仅隔离无reward/给定action/未来无GT的state支持-horizon诊断深入。保特权geometry/同episode非容量等费、rawMSE单位/旋转/归一与静止回均值替代/真实反退、hiddenclock/OOD未闭及全部费，不采Physics普律/范式全排名，未核代码复现。PRE/SAVE/POST据实际。

- `SF-2025-ARXIV-2512-04279` — Daily2025-12-06补Dec05；exact-v1§3–5本人标准必要与R26独核，2+1+2=5，rewardprivileged teacher-WM/v-student policy目标具体gap深入。保BEV/sim/3seed人口、未见低成功/碰撞和HER反侧、Gaussian-categorical未闭与全部teacher费，不采rawRGB部署/普遍安全或同总budget；未核全图/代码/复现。PRE/SAVE/selfread/actualPOST按后到真实层。

- `SF-2026-ARXIV-2607-12592` — Daily2026-07-16补Jul15；exact-v1 §3.2/4.5/5最小机制、匹配消融与反侧，2+2+2=6/root R113标准必要通过。仅reference身份→所属keys顺序绑定及chunk可见性差额采用域深入；保两玩家/单game/input-asymmetric VLM人口、视觉指标非规则/吞吐非inputlatency、压缩因果与N扩展ND/全费，未核实现/视频或复现。PRE/SAVE/selfread/POST仅后到实际层。

- `SF-2026-ARXIV-2607-12382` — Jul16补Jul15；exact-v1 §2.4–2.7/2.10–2.11、§3.1/Table3–4与§5标准必要；2+2+2=6，仅感知token-v-context clone及soft-emission联合训练接口具体差额采用域深入。保分期/辅助loss、可选digit warmup、手设容量和Viterbi阈值/静态MNIST限制，未核实现/复现，不采真实因果或净加速；PRE/SAVE/selfread/POST据本日canonical实际层。

- `SF-2025-ARXIV-2512-05955` — Daily2025-12-09补Dec08；2+2+2=6，消费soleR48 exact-v1§3–4.5/Alg1/T1–3必要标准充分层；仅显式sim rollout→VLM候选修正→open-loop消费差额深入。保五任务/不同候选支持、无真实MPC/物性资格与完整重建/rollout/实体全费，未全参数/实现复现；PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-05927` — Daily2025-12-09补Dec08；2+2+2=6，消费soleR57 exact-v1§3–6/Remark1/Eq12–13/14标准必要充分层；仅frozen DiT latent-error event probe/proper-score-vpixel显示gap深入。保有限同分布/一步-v多步、bin方向/弱相关/BCE符号不拼recipe与全费，无逐像素/物理安全校准；未全proof/视频/复现，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-06983` — Daily2025-12-10补Dec09；R44 exact-v1 memory编码/五注入与recall评价设置及直接限制标准复用，2+2+2=6；仅视觉memory存储-v-生成注入两轴与query可见性差额深入。保MemoryMaze2rooms/29k×500steps/frozenCNN/ViT20epochs/window10、TitansLoRA分项退与全费；不采新未来物理真值，未核完整实现/复现，PRE/SAVE/fullselfread/solePOST以后到事实。

- `SF-2025-ARXIV-2512-05812` — Daily2025-12-09补Dec08；2+1+2=5，消费soleR68 exact-v1 III–IV/TI–III/F5–7充分标准层；仅局部frame静态cache/后融合与reward offset有限episode差额深入。保动态重算、跨集/VRU反退、reward-realism及全费，不采驾驶安全/完整SLO；未全sim实现/复现，PRE/SAVE/POST依实际。
- `SF-2025-ARXIV-2512-05809` — Daily2025-12-09补Dec08；2+1+2=5，消费soleR72 exact-v1 §2–3/T1–2及A1/A4具名random反侧必要层；仅imagined-view claim自验/relative-random增量差额深入。保entropy时点不闭/深度反退和全费，不采校准或真实导航；未全prompt/场景复现，PRE/SAVE/POST依实际。
- 2026-11-14：2607.10879v1原6，§IV–VI/实施配置/Boundary与Hydra抽取标准必要；仅known-vpartial-vunknown字段及codec后硬支持差额。保AE/0.5m后处理可改证据、六scene/30partial与1024生成分母、失败baseline/重叠反侧与全费，不采真实未知图/导航安全或实现复现。Owner MULTIMODAL-WORLD-MODELS，00493完整尺度双段后与01204完整多实例mesh段前。

- `SF-2026-ARXIV-2607-15142` — Daily2026-07-18补Jul17BJT，exact-v1 §2–6/Fig1–4，原2+2+2=6，设计反证仅采用域深入；只strong-Dyna-v-frozen-new-policy资格差额及controlled offline对照。保20reset/highSD、人工SAM2 ball、手选片非频率、STORM/Simulus负反侧及全部mask/重训/真实重验费；不授全World Model失败或概念唯一因果，未运行artifact。PRE/实际POST以后到事实为准。

- `SF-2025-ARXIV-2512-07437` — Daily2025-12-10补Dec09；原2+1+2=5，soleR221 exact-v1 §3.1–3/式1–8/§4.1–4/§5.1–5.4.3/T1/Fig1–7文字caption/§6–7标准充分复用。仅固定RSSM下组件替换与FPS-v同质量时间gap深入；保walker_walk1.1M/约10.5M参、固定网格/flatten混杂、视觉FastKAN950-v977/89-v62FPS但750k/2.5h-v250k/1.1h、predictor有限parity与AC反退及全费。未读A–C/图像素/代码或复现，不采全KAN优劣/seed统计显著或symbolicreward，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-08108` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/soleR65复用；仅chunk-model/reward→value expansion gap深入。保bestN非精确拒采、Eq7/长chunk反侧与全费，不授ID/净速/长程正确；未核实现/复现。

- `SF-2025-ARXIV-2512-08931` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/soleR72复用；仅chunkAR/historynoise/action-type expert gap深入。保压缩-vstate、Table2反侧与全费，20fps非realtime；未核实现/复现。

- `SF-2025-ARXIV-2512-11225` — Daily2025-12-16补Dec15；exact-v1§3/4.1–4.2/T1–2/AppD，2+2+2=6，仅VFM feature-VAE/随机后继与mean-v-best评价gap深入。保matched-context回归、k32/64多样本费、无action条件、PCA/VAE/DirectDINO非全指标保持及latency/chroma/coverage限制；不授校准不确定性/物理或SLO，未核实现/图像素/复现。PRE/SAVE/POST以本日实际记录为准。

- `SF-2025-ARXIV-2512-13030` — Daily2025-12-17补Dec16，事前2+2+2=6；exact-v1§3–6/T1–5/§9.1–2标准，唯一noise-role/channel与latent-v-nativecommand gap仅补§7.1五mode定义/§7.2 T6–8必要。保8B/Wan2.2-5B/Qwen3VL2B、90/10监督、RoboTwin40K/100trials与实机partialsuccess、task/阶段反退、IDMbaseline条件不等及全费/HWprecisionSLO ND；不采精确joint/纯无监督/全task优越/物理因果，未核算法实现/全图库或复现。完整PRE/真实SAVE/自读/sole actualPOST依本日canonical后到。

- `SF-2025-ARXIV-2512-11234` — Daily2025-12-16补Dec15；sole R15 exact-v1§3/§4T2–5/人评/§5标准必要复用，2+1+2=5，仅building-room-object IDSL与结构/语义energy-localdelta修补gap深入。exact-v1已有hierarchy，不误指仅v2；保3scene/roomtype、30人4scene、GPT判分和CSR分口径及全费，不采硬约束/动力学/真实控制保证，未核实现复现。PRE/SAVE/actualPOST依本日实际记录。

- `SF-2025-ARXIV-2512-11061` — Daily2025-12-16补Dec15；sole R62 exact-v1§3.1–3.3/4/5/7.1–2/7.5必要实际层复用，2+2+2=6，仅singleimage抽象/工具→显式程序初态→render/time-colormap critic与debug分责gap深入。保Gemini2.5Pro/H200/约10min、modifiedPhysicsIQ/bestof3/异baseline/fluidthermo反侧、已知Conway规则非未知物理及全费；不采真实世界保证/实时/Science应用，未核实现复现或图像素。PRE/SAVE/actualPOST依本日。

- `SF-2025-ARXIV-2512-07698` — Daily2025-12-10补Dec09，2+1+2=5，sole R316 exact-v1§3.1–3.6/式1–11/§4.1–4.4/T1–2/文字caption及实际训练/基线域充分复用，仅逐帧point/短flow-vpart/joint状态consumer差额深入。保合成/真实前处理权限、20slots/三joint族、坐标/单位/轴符号未齐、Storage3/Boxaxis与去time反侧、真实五类示例非定量/全preprocess费；未核像素视频/代码复现/后v2–3，不授无基础模型prior/真物理/完整sim2real或实时安全，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-13644` — Daily2025-12-17补Dec16，2+2+2=6；R139/R186 exact-v1§3/4/T1–4/§5/B/C1/4–5必要标准，仅42×3手点差+camera的132维共享action→DINO future/12heatmap→FK/CEM消费gap深入。保EgoDex829h/DROID约100h/4h探索、450M/8history4s、simT3-N512-v真实T2-N256两步openloop/遥操dummy初始化、grasp接触阈值非提起/10of12小真任务与全费，不采无robotdata/示教/真实MPC/物理安全；未运行机器人/代码复现，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-12751` — Daily2025-12-17补Dec16，2+2+2=6；R46/R240及§145 exact-v1§3.1–2/E1–15/4.1–3/T1–5/6–7/E16/9–10/T6–7必要标准，仅triplanecodec/MCA jointpredict→splat→normalizedMV consumer链gap深入。保nuScenes700/150、Occ3D2Hz/4→6/Wan2.1-1.3B/8L40S与附L40命名、58%只是latent元素、重构预测checkpoint取舍/长horizon反退、不同分辨率/预训与全费；未补损失逗号/统计轴/完整recipe，未核图像素或实现复现，不采物理真值/全链41FPS/净省费/闭环安全，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-12793` — Daily2025-12-17补Dec16，2+1+2=5；§37/R48/R287标准与§179 exact-v1 IV-A–C/E4–9必要接口复用，仅标名区域map/当前label集合→模拟可见集合/全局pose假设的静态stateconsumer gap深入。保正交集/空集合无辨识、sigmoid非概率校准/tie均值非MAP、scan独立与尺度假设、UGUA融合退步/外观map混杂、估计GT/序列相关/API时延及全费；不补唯一pose解/实时导航或安全，未核全图/代码/实机复现，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-16461` — Daily2025-12-20补Dec19；2+2+2=6，R42 exact-v1§3/4/10标准充分，仅时空实例关联→分层图/局部窗口consumer gap深入。保sync/calibration前提、HDBSCAN/SAM2/16²patchIoU.5、Hungarian/10window迭代1hop1、Gemma3-4B/KISS/MapAnything、200ablation非全人口与38.1<44.6分割反侧、H1001.1FPS及全费；不补精确token注入或世界truth，未复现。PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2507-23325` — Fermat，Daily2025-08-02窗Aug01；exact-v1 Method必要/实验设置消融/结论与soleR20，2+1+2=5，仅relativepose→历史query当前化/并行两路consumer gap深入，保pose失败gate未验/future条件反退及全费，不采新LLMVLA或真实state保证，未核实现复现。PRE/SAVE/自读/POST依实际。

- `SF-2026-ARXIV-2611-17626` — Daily2026-11-17窗Nov16；exactv1§3/5/6+D2–3/E4/H必要，2+2+2=6、same soleR48；仅joint generatedstate作为projectionreference与局部solutiongradient消费者差额深入，保固定active-set/近似CG、非独立state、额外训练/候选全费与Reacher反侧。未全证明/代码/图像或复现，PRE/授位/SAVE/fullselfread/actualPOST仅后到实际层。
- `SF-2026-ARXIV-2611-17775` — Daily2026-11-17窗Nov16，exactv1§3–5/C/H1/H3/H4/I必要，2+2+2=6；仅state-vnonactionreference的latent采用验收差额深入。保selectedpanel/有限probe控制/Geo-vWorst、matchedone-step非native多步、adapterCI跨0/任务反侧与全费，未核全H/证明/图像素/代码或复现。PRE/SAVE/fullselfread/same soleactualPOST仅后到实际层。

- `SF-2026-ARXIV-2611-19822` — Daily2026-11-18窗Nov17；[exact-v1](https://arxiv.org/html/2611.19822v1#S3) §3–5/B/C/G，6分标准必要，初始状态阈值选择性验收差额局部深入。保真实分支编辑/合成人口、judge人标误差、单帧刚体域与agent预算；不由输出失败定位表征缺失或推广任意动力学失败，未核artifact运行/复现。
- `SF-2025-ARXIV-2512-16670` — Daily2025-12-20补Dec19；2+1+2=5，R123 v1 §3/4/5.1/F；仅外生G-buffer+自产历史的渲染回路，保六环境各训、约1fps和暗域/3000帧退步、质量与费用分账，不采状态预测。
- `SF-2025-ARXIV-2512-16564` — Daily2025-12-20补Dec19；2+1+2=5，R123 v1 §2.5–6/§3 T2/§4/§8，只遮挡运动提案、后验可见域和尺度；保1cm对齐、多视派生参考、precision反侧、非实时及全费。
- `SF-2025-ARXIV-2512-16449` — Daily2025-12-20补Dec19；2+1+2=5，R125 v1 §3.2/4 T2–3，限可提率/条件Chamfer/独立消费；三类，4–5秒对2–3秒非等输出，小样本及全费，不采操作。
- `SF-2025-ARXIV-2512-16767` — Daily2025-12-20补Dec19；2+1+2=5，R125 v1 §3.3/3.5/4/5 T1–2；对应latent-v新露几何，保 .59/.45s、真权重反侧/同输入限制及全费。
- `SF-2025-ARXIV-2512-16893` — Daily2025-12-20补Dec19；2+1+2=5，R125 v1 §4–6 T1–2，只 teacher-asset-重复消费及局部代全局；107.31FPS不含全制备，直接形变反侧；无辨识、替换或同意结论。
- `SF-2025-ARXIV-2512-16896` — Daily2025-12-20补Dec19；2+2+2=6，R127 v1 IV–V 图4/6；仅同拓扑批处理、有效/冷/热分母；三对象、L4、524288候选含113820无效和内存时间口径，不采控制。
- `SF-2025-ARXIV-2512-16908` — Daily2025-12-20补Dec19；2+1+2=5，R127 v1 §3–6/8.2 T4/6，限对齐误差/对象差与真标签。保350对点框分母、相同物换位反侧、A40与掩模约4秒/图非整链，并计全费。
- `SF-2026-ARXIV-2608-27328` — Daily 2026-08-29 补 08-28；exact-v1 §4–5、§7 与 Appendix B，只采用同 rollout 的等时隔非回访和短程动态范围对照；保回访覆盖、分母资格和运动验收，不把可见一致当内部状态，未运行代码或复现。写后验收以当日复核为准。
- `SF-2026-ARXIV-2609-02811` — Daily 2026-09-04 补 09-03；[exact-v1](https://arxiv.org/html/2609.02811v1) §3–5.4/Figs. 5–6/§6–7，2+1+3=6。仅采用离线 rollout 同时声明预测长度与观测校正节奏、用对应闭环选型验证代理的差额；保条件数、评测种子、固定重放对闭环的分责与模拟范围，不采用普遍控制效能、安全或实机保证。未运行代码或复现，写后复核见当日记录。
- `SF-2026-ARXIV-2609-23252` — Daily 2026-09-23 补 09-22；[exact-v1](https://arxiv.org/html/2609.23252v1) §3–5.1/T1–3、Appendix A，2+1+2=5。仅采用合格的动作重编码、跨编码验收及均值/尾部分责；保近似重建、三 seed、条件多步与闭环分离。未核代码或复现；独立 PRE 已通过，实际写后终审见[当日日报](../../papers/2026/09/23/README.md#6-复核)。
- `SF-2026-ARXIV-2609-26293` — Daily 2026-09-24 补 09-23；[exact-v1](https://arxiv.org/html/2609.26293v1) §3–5、Appendices E.2/G/H，3+2+2=7。只采用被动轨迹不能支持反事实归因、固定候选/参考的决策误差门；保真实占用与校准总体限制，不采用放行子群、跨任务或执行安全保证。未运行实现或复现；独立写前复核通过，实际写后复核见[当日日报](../../papers/2026/09/24/README.md#6-复核)。
