# 第26章 Embodied AI 与 VLA：从感知到物理行动

**Knowledge Tree:** Part III 多模态、生成与世界模型：从跨模态表示到物理行动
**Stable Knowledge Node ID:** `MULTIMODAL-EMBODIED-VLA`
**Legacy Chapter:** N/A
**Status:** 本版定稿

**Roadmap Intent:** 解释 VLM 到 VLA 的约束变化，以及 high-level reasoning、trajectory/action representation、real-time controller、sim-to-real 与 physical safety 如何形成闭环。

## 本章要回答的问题

[第25章](25-multimodal-world-models.md)比较的是从同一份当前估计出发，不同动作可能产生什么后果。本章回到真正的夹爪：现在要把杯子放入托盘，模型给了一段接近、闭合、移动的提案，但它用的图像可能在推理期间失效，杯子也可能在夹爪闭合后滑落。预测合理，并不说明命令可在当前时刻执行；已经发出命令，也不说明动作达到了预期效果。

对象、技能和工作空间都固定时，模块化感知、估计、规划与控制便于分别验证，仍是合理起点。开放指令让手工任务接口变窄，VLA 可以联合学习语言、观测与动作的映射；若这次推理赶不上低层控制周期，逐步等模型又会带来抖动和过期结果。一次提议一个动作块能摊薄调用，但需要区分「预测了多少步」和「用当前观测最多能执行多少步」。无论候选来自 VLA、显式规划还是带 World Model 的策略，真正接受、下发或中止动作的是控制系统，并由环境反馈确认结果。

第一遍沿同一只杯子走一圈。从[最小闭环](#闭环主干)出发，先把看见的位置[换到控制器的坐标系](#坐标系归一化是-representation-到-action-schema-的桥)，再算[动作块](#action-chunk)还剩几步，核对[观测与提案的有效期](#state-ownership-与-freshness)和[执行时钟](#latency-与-control-frequency)，最后看谁能[中断](#safety-envelope)、如何[验收实际效果](#evaluation-ladder)。需要选架构时回读[模块化机器人和 VLA](#从模块化机器人到-vla)；需要设计数据或部署时，再看[示范与多来源数据](#数据演进从专用演示到多来源对齐)和[仿真与实机的差异](#sim-to-real-不只是视觉-domain-gap)。

## 约束为何从 VLM 到 VLA 发生变化

当 VLM 只用于感知或问答时，错误首先表现为描述或判断错误；一旦输出进入行动链，错误还会改变环境。于是输出 contract 从语义正确扩展为：

- action schema 与单位正确；
- reference frame 与 embodiment 匹配；
- 在 deadline 前产生；
- 与最新 observation 对齐；
- 满足动力学、碰撞和权限约束；
- 可中止、接管、降级或补偿。

同样的模型准确率在不同环境可能对应完全不同风险。控制系统关心的不只是平均 task success，还包括最大偏差、near miss、intervention、recovery 和 unsafe action rejection。

## 闭环主干

```text
sensor observations
  -> calibrated multimodal state
  -> language-conditioned goal / action proposal
  -> trajectory or action chunk
  -> low-level controller and safety filter
  -> actuator command
  -> environment transition
  -> new observation and correction
```

这里至少有三个时间尺度：

1. 高层 goal/planning，可能以秒计；
2. action chunk 或 trajectory 更新，可能几十到数百毫秒；
3. torque/position control loop，通常更快且需要确定 deadline。

若慢语义推理不能稳定赶上控制周期，让每次低层修正都等待完整大模型，会增加重复计算、jitter 和故障面。分层 controller 因而不是临时 workaround，而是不同语义和实时性的自然边界；足够小、能够满足实际周期的直接 policy 仍可保留更简单的路径。

### 先区分“想做什么”“发送什么”与“实际发生什么”

令 `s_t` 为真实物理状态，`o_t` 为传感器在时刻 `t` 取得的观测，`b_t` 为由已有观测估出的状态或 belief，`g` 为任务条件，`h_t` 为截至当前可见的历史。一个最小分工是：

$$
A_t \sim \pi_\theta(\cdot\mid h_t,g),\qquad
u_t=\kappa(b_t,a_t),\qquad
s_{t+1}=F(s_t,u_t,\epsilon_t).
$$

这里 `A_t` 是策略提出的单步动作或动作序列，`a_t` 是其中当前获准执行的参考，`u_t` 才是控制器实际发送的命令；`F` 是真实环境转移，`ε_t` 汇总未建模扰动。公式中的控制器求值以动作已通过准入为前提，不表示任何 proposal 都必须执行。若 policy 已直接输出底层命令，两个数值接口可以重合，但限幅、watchdog、停止与执行记录的责任不会因此消失。

回到“把杯子放入托盘”。语言层给出对象与目标，视觉和标定提供相对位置，策略提出接近、抓握和移动的参考。执行前还要用当前本体状态和工作空间约束检查提案；如果观测已过期，不能因为队列里还有动作就继续。夹爪收到闭合命令后，仍要读取接触或其他可用反馈来判断是否抓住杯子；末端到达托盘，也不等杯子释放后仍稳定留在那里。未通过检查的提案可以丢弃，只有执行反馈才支持更新任务进度。

沿用上一章被挡板遮住的红杯 `C7`。在桌面的一维刻度上，停住的预测是 4，轻推的预测是 5。假设控制器已允许并执行轻推，挡板移开后确认同一只杯子在 5.5。此时不能回到“停住”的分支，也不能照预测在 5 闭爪。只要抓取允许的偏差小于半格，预测的落点就已经失效。若无法确认是同一只杯子，连这半格误差都不能归给轻推模型；下一步应先取得能辨认对象的观察。

### 模型整合改变学习接口，不消除执行接口

传统 `perception → estimator → planner → controller` 把中间状态显式暴露，便于替换和验收；VLM-conditioned controller 用语义模型帮助选对象或目标，仍由专用策略执行；VLA 进一步联合学习观测、语言与动作的映射。World-action model 还可增加预测后果，但预测与动作可能共同出错。是否联合训练、是否生成未来和谁有最终执行权，是三个可分别选择的轴。后文的各条分支都要回到这三个问题，而不是把端到端等同于没有控制边界。

## 感知与本体接口：先取得证据，再交给动作消费者

### 动作可以先为取证服务

要分辨两只相似的杯子，可以移动相机去看杯柄上的标记。放大原图只能利用已经入镜的像素，换到侧面才可能让被遮住的标记入镜；若侧面也看不到，移动成功仍没有消除歧义。选择观察动作时先问它能否让两种假设给出不同预测，再问新视角是否真的取得了这份证据。下列分支分别改变取景方式、用来挑视角的地图和历史，或可供选择的动作集合。

动作有时不是立即完成任务，而是先取得回答所缺的观察；这要求把“识别当前证据不足”“选择补观察动作”和“消费新证据”分开验收。[PhysVLM-AVR的受限对照](https://arxiv.org/html/2510.21111v1#S3)中，较高的不足识别率仍伴明显较低的最终回答率，simulator揭示问题相关物体的指标也不是最优信息增益或真实安全动作。合成caption/推理数据与少量真实交互轨迹的权限不同，读到遮挡并不证明能规划正确抓取或移动；OpenEQA判分与文字相似度更不能替真实闭环。新增视角/交互、重建与标注、模型训练及补观察后的最终任务回归均付费。遮挡、动作可行性或deadline不合时，保留请求明确观察、可信传感/人工接管和独立controller，不因模型知道“还不知道”就批准物理执行。

<!-- source-family:SF-2025-ARXIV-2510-21111 -->

补观察也可由显式对象假设提出，而不先让语言模型描述缺了什么：把局部RGB-D转成共同身体坐标下的位置、表面朝向与颜色/曲率特征，在每个候选对象自己的坐标中保存已观察点。每个识别假设同时带对象ID、对象旋转R、当前对象内位置x与证据分；身体移动v时，先用R的逆将位移映到对象frame，再更新x，并在附近已知点比较新观察。[Monty的受限分支](https://arxiv.org/pdf/2507.04494v1)由此把“看到了相似特征”和“沿这次移动仍与同一对象/姿态相容”分开。多个模块交换假设时，也不能只投类别票：发送方将两传感位置的同时位移d按各自假设转为R的逆乘d，移到接收方应观察的对象内位置，再由接收方比较其位置假设；跨传感器位移与跨时间运动不是同一份状态。归一后的证据只是该规则的分数，不是独立概率或额外真实观测，共同标定/模型错误仍可形成错误共识。要区分前两项对象或姿态假设，可先将两份点模型对齐到当前身体frame，选择第一模型中离第二模型最近点仍最远的点，作为下一观察goal；这是一项几何差异启发式，不证明最优信息增益、点可见或路径可执行。原实验用GT对象ID/姿态建立已知对象库，以模拟器直接jump到goal；真实相机/手指仍需可达规划与独立controller。77个隔离YCB对象上的有限收益不抹去遮挡、姿态歧义和低信timeout后仍输出最强假设的风险，新增sensor也增加观察、通信与全部假设处理。对象模型构建/扩容、坐标与局部几何估计、移动、候选匹配/投票和独立识别/动作回归全部计费，论文FLOPs又未计感知采集，不能把巨大算术倍率当端到端净速。Frame、对象支持或执行预算不足时，保逐步真实重观察、较简单单模块匹配/被动识别与可信controller，不由较快共识批准任意新物体、无监督发现、无限记忆或物理安全。

补观察也可以先把相机动作写成有限词表，再学习从当前图像与指令提出一次真实取景动作。[一条受限相机分支](https://arxiv.org/html/2511.15279v1#S3)用43个新增tokens编码pan/tilt符号、十进位和{5,2,1}分解及仅向内zoom；以真机示教拟合bbox位置/面积比到角度与zoom的经验映射，再由软件crop制备伪动作。预测样本经bbox IoU筛选后，保留预测action却把bbox换成GT，供下一轮SFT；这份标签替换不是同一次物理执行的证明，crop也不创造遮挡后的新视角。词表、bbox标定/样本身份、筛选阈值、可训语言层和实际相机消费者须共同保存，不能由冻结视觉前端宣布原能力无忘。

这里实际支持单次图像/指令→动作proposal→转向/zoom后新图，不是已实现多步重观察与自主停止；zoomout也留待后续。逐digit较短不等完整grammar最优或低端到端时延。原RL误差奖励/zoom单位与印式负advantage clipping未闭，不照录为训练recipe；受控lab的局部CR/IoU也不授最终答案真值、所有轮次优越或安全。全部真机采集/标定、RF与伪crop、预测/替标签、各轮SFT/RL、物理动作/等待和独立任务回归均计费；标定、非法动作或deadline不合时，保原观察、明确取景请求和独立限位controller/接管，不让短token串批准执行。

<!-- source-family:SF-2025-ARXIV-2511-15279 -->

补观察的动作也可以先学习一份预期观察，再把它交给几何消费者：从被动视频的前后视图和相对pose事后提出可能的intent与观察增益，训练时用这些标签让当前图像/intent先生成“下一视角预计揭示什么”，再把这段文字的hidden states交给独立连续camera-pose head。[受限intent-camera分支](https://arxiv.org/html/2607.02417v1#S3)复用已生成的条件，而非再跑一次完整VLM；pose loss在VLM hidden处detach，因此语言增益监督与pose head更新是两条责任，不是全部姿态误差都回传给主干。事后标签看过goal和几何，部署生成的增益却只是模型假设，不能作为已经取得的新证据或真实信息增益；新视角还须重新观测，动作由实际本体的可达/路径与安全controller接纳。应共同保存原视频pair、labeler/pose来源、当前intent、gain与pose版本、采样及执行时钟，分验视图支持、碰撞代理和最终任务。数据/标注、主干与真机额外适配、文字和多pose生成、移动与下游执行全计费；相机动作、预期内容或净时限不合时，保明确观察请求、较简单可达view选择和独立controller，不由成功子集较少决策步或可读gain批准faithful推理、无碰撞及实时操作。
<!-- source-family:SF-2026-ARXIV-2607-02417 -->

补观察还可能是为了修正规划器自己积累的地图错误，而不只是看清目标。用基础模型预测的depth建图时，若每次障碍判断只能累加，相关几何误差会把通路封死，继而让frontier消失；此时“没有探索目标”只描述当前派生地图，不证明真实环境已搜尽。[ERA的受限对照](https://arxiv.org/html/2611.17730v1#S3)把有界占据证据与后续free-space观察相接，并允许从仍可达的已知空闲区域选择另一取景位置，让新视图有机会修正旧障碍。Unknown不能直接当free，已执行位移/碰撞反馈与预测depth也有不同权限；允许修订不是把低置信障碍一概清掉，更不是保证每次都能找到安全新视角。原方法依赖pose、尺度、静态场景与本体通行约束，保留历史走过路径亦不能对动态障碍永久签字。基础模型调用、地图/候选更新、移动与真实目标验证都付费；几何、反馈或可达支持不足时，保可信depth/较保守地图、独立controller与停止/接管，不由可重观察、少量真机成功或已知区域的路线批准探索完备和物理安全。<!-- source-family:SF-2026-ARXIV-2611-17730 -->

补观察之前，也可先在已估计的场景中比较候选视角，而不立刻移动到每个对象旁边。[一条受限图像目标导航分支](https://arxiv.org/abs/2511.12972v1)只用真实 RGB-D 与 pose 更新稀疏 3DGS 和 occupancy；检测/分割得到的候选另保存 centroid 与已观察视角，积累新视角后才重新渲染。围绕候选产生多视图，将稀疏重建的缺区交给带目标语义条件的 diffusion 补全，再取各视图与 goal image 的最大特征对应数。这个分数既可提出匹配候选，也可与真实观察的语义 value、距离一起选择 frontier；地图上的路径仍交给独立导航 controller。被生成的候选图进入的是识别与探索选择，不是新的 RGB-D 观测，也没有据此更新真实几何。

这条接口把身体移动的一部分成本换成重建、渲染和生成，却引入了确认偏差：目标文字参与补全，补出的局部又参与目标匹配，最大对应数因此不是独立身份确认或已校准概率。首视角 mask 置零亦不使稀疏图完整；候选数、缺区、目标先验与匹配阈值须共同验收。原有限模拟支持视角补全与探索消费的局部价值，但基线建图费用不同，实机二元成功计数与所报比例未齐，不授任意视角、开放环境或真实安全。应保存真实图/位姿、候选关联、渲染相机与补全部位、生成器及 matcher/阈值和规划版本，另验真实重观察的 instance 一致性；这是采用边界，不冒原算法已实现独立二次确认。全部观测、地图优化、对象库、多视图/VAE/去噪、匹配与选阈、frontier/路径、训练及真实反馈都计费，较短路线不等更低端到端算力或时延。生成先验、身份支持或净质量不合时，保已观察视角、较完整重建、原几何探索与真实补观察，不让更像目标的图取得环境事实或动作授权。<!-- source-family:SF-2025-ARXIV-2511-12972 -->

补观察还需要避免回到“看过却没有进展”的位置。可先按当前地图提出几何可行的观察点，再用候选视域与近期历史视域的重叠估计新增覆盖，把这个量和目标检测分数一起交给选择器，决定继续语义导向还是改用几何探索。历史视域是过去可能看见的范围，不是实际见到了什么，也不是熵减少；检测器自报信心同样只是一份选择信号，不能凭两者融合取得真实目标或动作安全概率。

[SoraNav的受限分支](https://arxiv.org/html/2510.25191v1#S4)说明这种历史消费接口，但射线占据值定义与首命中条件未闭，不补完整公式或可执行避障recipe。地图/坐标、候选视域、历史窗口与检测/选择器版本须一起保存，成功判据、API重试预算和真实执行另外验收；3米内且可见的有限场景成功与单条实机轨迹不授普遍飞控安全。映射、候选生成、全部VLM调用、飞行/重试与新场景回归均计费。旧视域、地图或目标分数失准时，保直接重新观察、较简单几何/人工规划与独立controller，必要时停机，不从减少重复探索批准真实信息增益、无碰撞或实时SLO。<!-- source-family:SF-2025-ARXIV-2510-25191 -->

探索建议还可来自先前任务的结果条件经验，而不只比较本episode的视域：把训练split轨迹分块、按最终PASS/FAIL反思成建议，新任务分别用当前视图与问题检索轨迹，再融合两份rank，与近期观察一起先选coarse frontier、再选fine位置，路径交几何planner。[ReEXplore的受限分支](https://arxiv.org/html/2511.19033v1#S3)增加了离线经验到在线观察选择的接口，反思却仍是派生标签，不证明真实因果或未见任务可迁移；摘要、重复snapshot与双rank缺项处理都要保来源。经验库/编码器、两层候选、真实地图/观察、最近窗口和执行时钟须共同绑定，模型引用旧snapshot不能独立证明答案或目标已找到。格式有效的SR、仅有grader的答案分数与全部episode正确率不是同一人口，原无回应fallback/归约未闭时不发布精确完整成功率或净效率。全部原轨迹/反思、双索引与工作memory、frontier规划/移动、答案judge和独立grounding回归均计费；更多经验和模块仍有局部任务退步。经验、停止资格或净质量失配时，保原几何探索、真实补观察与Unknown/独立controller，不由selfcitation、较短路径或trainingfree批准因果经验、正确终止和实体安全。<!-- source-family:SF-2025-ARXIV-2511-19033 -->

目标定位与探索还可共用一份候选读口，而不先硬切成“找到对象”或“继续探索”两种模型：从RGB-D与pose生成对象queries，以空间IoU提出历史匹配并合并mask/feature，再把已观察对象与未探索frontier的不同类型queries一同交给goal-conditioned reasoner，选出的目标仍由几何planner执行。[MTU3D的受限分支](https://arxiv.org/html/2507.04047v1#S3)把对象证据和待取得证据放进同一选择空间，不让frontier成为已观察物体，也不由box重叠认证跨时真实身份；历史错配会持续污染后续选择。正文EMA与附录累计均值口径不齐时，不在此补唯一memory更新式。应保存pose/对象匹配、可见支持、query类型与history、goal/选择和实际到达，分别验目标成功、路径效率和stop；受测SR提高仍可伴SPL低于其他方法，少量实机演示不授开放动态安全。全proposal/3D编码、三阶段训练、memory与联合查询、移动/重规划及独立闭环回归均付费，3090Ti局部推理不代部署controller时限。身份、frontier或净费用不可靠时保显式探索、真实重观察与独立controller，不由统一query批准真实世界状态或安全执行。
<!-- source-family:SF-2025-ARXIV-2507-04047 -->

导航的history还可同时供三种query消费：高层预测已完成/下一subgoal，短horizon与milestone长horizon提出depth/semantic latent未来，action query再读这些状态生成waypoint/stop。[NavForesee的受限分支](https://arxiv.org/html/2512.01550v1#S3)让计划与预测共用模型，但latent dream不是新增观察，也未提供对候选动作的可核反事实模拟器；看见全部episode造出的训练milestone属于hindsight，部署未知目标时long query可能退化追随short。History/pose/目标来源、query可见性、预测/控制时钟和重规划/stop须共同绑定，不把shared backbone或inverse-dynamics名称当真实世界转移。全部teacher标注、depth/feature先验、多任务训练、每步计划/dream/action与独立原新环境/停机回归均计费，路径短或3B不等低延迟。未来支持、目标或净质量失配时，保真实重观察、显式planner/原policy和独立controller，不由局部SR、双horizon或可读subgoal批准true foresight、计划完成与安全导航。<!-- source-family:SF-2025-ARXIV-2512-01550 -->

固定近期窗口便于限预算，却可能把找路仍要用的旧地标删掉；把所有帧都送给高层又可能让重复视角淹没有效线索。另一条[受限导航分支](https://arxiv.org/html/2512.17435v1)在已观察帧上按相邻特征相似度分段，并保留各段最接近中心的真实帧；近期密存、远期疏存，高层用这些历史帧比较未来视点提案，但生成视图不是实测证据。HM3D 的全历史与不带记忆成功率相同，分龄关键帧在所测配置中比统一阈值用更少帧且略有改善；这改的是历史组织，不给远端恒定容量或独立的真实定位保证。应绑定真实帧、时间顺序、编码器、分龄阈值与实际导航回执，分开核记忆容量、视点选择和到达。编码、历史分段和全部高低层调用都计费；地标遗漏、观察失配或时限不合时，保较完整原始观察、局部重观察及独立控制器，不用相似度或生成画面提交已到达。<!-- source-family:SF-2024-ARXIV-2410-09874 -->

计划、目标定位与导航还可以在同一3D读域中依次产生，而不只让未来latent条件化action query：从posed RGB-D建立patch、instance和zone记忆，用当前camera坐标编码对象/十二方向waypoint候选，让模型依次写plan、选择target与waypoint，再生成答案；后续读取保存的选择与history。[D3D-VLP的受限分支](https://arxiv.org/html/2512.12622v1#S3)还让缺标签组件自行生成条件，只对有标段计CE，这使不同监督人口共享模型，却不证明梯度穿过离散argmax、自产plan正确或隐式因果credit。必须保存pose/depth/空间ID、各段标注/自产身份、真实选择与执行事件；history写“已到达”不能代controller receipt。Gold planning输入的grounding测试不等自主端到端规划，单步nav/grasp/place率也不能拼成完整任务成功；真实十任务仅三完整成功的反侧须保。全部3D建库/标签与模拟采样、多类型训练、AR候选/history、网络和低层控制/独立物理effect回归均付费，十百万库存不等全已训练。坐标、自产条件或实际完成支持不足时，保显式planner/可靠grounding、真实重观察与独立controller，必要时停止，不由共享参数、可读CoT或更高局部SPL批准真实世界因果和行动安全。<!-- source-family:SF-2025-ARXIV-2512-12622 -->

导航的高层推理也不必随每个执行步重算：可以让独立的执行模型在给出动作时同时预测继续、子目标完成或偏离三种状态，只在后两类状态调用高层模型，分别提出下一子目标与纠偏子目标。固定周期重规划在触发信号尚不可信时仍是容易控制调用预算的基线；事件触发把调用时钟交给执行侧，却新增漏触发、误触发与陈旧子目标的风险。一条[受限双模型分支](https://arxiv.org/html/2607.12680v1#S3)还让navigation queries先提出coarse route，再由其表示条件化短程action queries；这份Action-CoT是潜在路径监督，不是语言解释或真实可达性证书。训练侧用privileged graph expert恢复失败轨迹，再经VLM描述与checker造纠偏样本；部署时不用oracle触发，不等全生命周期无特权监督或checker已证明状态正确。状态标签、两模型版本、route与action时钟及训练/部署观察权限须共同保存，独立验触发、终止与完整轨迹，不用可读subgoal代替真实到达。局部on-demand对固定周期的成功差额不证明任意频率更优，两3B对单7B也不隔离解耦因果；更少高层calls不等端到端延迟或全费更低。两个模型驻留/前向、expert/VLM/checker与全部闭环回归都付费，状态或动作支持失配时保较短chunk重观测、已验固定周期/显式planner与独立controller，必要时停止执行并交由人工接管。<!-- source-family:SF-2026-ARXIV-2607-12680 -->

不维护显式metric map时，也可先把多个方向的当前图像分别解析为对象、房间和关系描述，再合成全景摘要，让决策器读取文本并交给独立导航controller。一条[受限RGB导航分支](https://arxiv.org/html/2511.06840v1#S3)把近期waypoint摘要留在有限队列，队列未满只读当前描述，满后才加入历史并逐步替换最旧项；这不是从第一步起就有完整历史，也只限制条目数，不自动限制tokens或保存所有路线。图像派生点阵不增加depth证据，文字关系不是已定位的空间图；同名房间可别名，长于窗口的循环可被忘掉，found标志也不等真实到达。应共同保存各视角/时钟、解析与决策版本、队列容量/满状态及替换规则，让新观察、目标成功和controller另行验收。更多视角仍付观测/转向与解析费用，既换解析方式又去掉memory的消融不能独立归因；少数起点的重复逃离与只对失败者平均的距离，也不认证任意场景无死锁或安全。全部多视角采集/点阵、局部解析/全景汇总、历史重读、决策/控制和失败重试及独立闭环回归均计费；语义定位、历史支持或净预算失配时，保较完整观察/有序路线、显式几何或简单探索与已验controller，必要时停机，不由有限文本queue或更高局部成功率批准完整belief、无碰撞和实时执行。<!-- source-family:SF-2025-ARXIV-2511-06840 -->

#### 可选的路径、可用的监督与他人能读出的意图

有限动作词库还可先把无时间path与按时间采样的velocity分别筛选，再组合成trajectory供scene-conditioned消费者重评分；固定空间步长与固定时间步长是两个坐标，不是全action space已获密集覆盖。[SparseDriveV2的受限对照](https://arxiv.org/html/2603.29163v1)支持这种coarse-to-joint接口，但marginal Top-K丢掉的path/velocity不能由后续reconditioning恢复，benchmark teacher的评分也不等真实环境效用。词库/teacher制备、全部coarse筛选、组合、重评分和仿真回归均付费；NAVSIM新版/修正评分不能混成同protocol涨分，comfort、overtaking等切片仍有反退，有限CARLA成功不授物理安全。覆盖、组合召回或实际feedback失配时保留原planner、较宽词库/动态proposal与独立controller，不从固定词库效率批准动作正确与真实闭环。
<!-- source-family:SF-2026-ARXIV-2603-29163 -->

固定动作词库还有训练侧的另一种用法：若离线每个观察都能为所有候选轨迹计算可信规则分，就不必只模仿其中一条人类轨迹，也不必每步只采一个动作取得监督。对有限候选，以各动作概率加权其固定reward，便可直接累加所有动作概率的梯度；[受限trajectory训练分支](https://arxiv.org/html/2510.24108v1#S2)另用规则分项训练scoring heads，部署再混合policy与这些heads选候选。这里省去的是特定IL目标，不是动作库、sensor数据或预训中的人类来源；全动作反事实评分能力本身是一份额外oracle，不能推广到只有logged reward或任意连续动作的环境。

密集监督只覆盖这份词库和离线state人口，不等真实闭环的完整return。跨时刻comfort惩罚依先前所选动作，与普通减去action-independent baseline不同；归一化、先前policy和部署混合权重要共同冻结，未闭细节不能从有限动作求和补成通用无偏PG配方。更高规则总分仍可伴随进展、comfort或不同场景退步，缩小推理词库在模拟获益也可能伤真实数据；只用公开仿真与开放环评分不批准实车安全。全部词库/规则评分与缓存、视觉预训、各head和policy训练、权重选择及独立闭环回归均计费。Oracle、动作支持或净质量不合时，保原planner、可信示教/较宽候选和独立controller，不由免IL、全枚举或更少在线探索批准物理提交与零示范成本。

<!-- source-family:SF-2025-ARXIV-2510-24108 -->

Trajectory的相对优化还可以围绕同一anchor产生候选，再按终点规则反馈比较，而不只对固定动作库累加所有reward：在路径的两个轴上加入乘性扰动，以候选内相对分数重权log-prob目标，同时保留行为克隆来约束漂移。[DiffusionDriveV2的受限分支](https://arxiv.org/html/2512.07745v1)将候选支持、规则反馈与原示教分开，未有PPOratio/clip的目标不能仅因名为GRPO就继承trust-region保证。乘性双轴noise也不自动等同原isotropic扩散law，采样floor与计算log-prob的不同下限须声明，不能从同anchor可比较补精确原policygradient。非碰撞reward截零、碰撞罚与BC都是软训练信号，部署再排序也不是物理安全门，GT最佳候选排名不能作在线oracle。候选增加可损害多样性，部分指标/选取数量仍有反退；所有预训/示教、anchor与失败候选、规则评估、RL/selector训练和完整生成/真实闭环回归均费，少去噪步不等墙钟同倍下降。Noise支持、轨迹质量或净预算失配时，保原diffusionplanner、较窄候选/可信BC与独立可行性controller，不由较高仿真规则分或相对反馈批准实车安全、全局最优与无损净速。

<!-- source-family:SF-2025-ARXIV-2512-07745 -->

同一目标下，动作还可能需要让旁观者较早辨认“要去哪里”，而不只让已知目标的人预测下一步。可以先按目标及可调可辨识性条件生成粗waypoint路径，再让动作policy读取当前状态、历史和这条路径；这把路径形状偏好与本体控制分成两个消费者。[受限两阶段diffusion分支](https://arxiv.org/html/2510.12370v1)用候选目标的空间距离构造标签proxy，忽略速度与真实观察者判断，因此更高可辨识分不等人已理解意图，偏离最短路径也不自动更安全。目标集合、路径标签/坐标与执行时钟须共同保存，分别核几何proxy、真人识别和控制结果，不能由前两层之一替其余层签字。路径造数、两阶段训练、全部采样与闭环评价均付费；proxy、目标支持或动力学不合时，保原最短/已验planner、显式意图信号和独立controller，不由平滑或更“可读”的轨迹批准碰撞安全与通用人机协作。

<!-- source-family:SF-2025-ARXIV-2510-12370 -->

机器人判断他人是否想交互时，也可以先用距离与gaze等较轻信号触发，再让VLM产生多份意图解释、按分歧提出Interact或Probe，而不让每帧都承担同样调用预算。[Social VLM Proxy的受限分支](https://arxiv.org/html/2512.07177v1)把观察准入与语义提案分开，多个同源解释或自我critique不等校准的意图概率，Probe也是可能影响人的动作而不是天然安全的空等待。回放若在触发前后读取额外秒数，就不能称纯即时可见或零时延；感知/门限、视频窗口、样本数、分歧规则与实际行动权限须共同保存。少量WoZ接近事件的人评包含偏好与参与者相关性，调用减少也可伴交互漏选或Probe不合适，不能把更保守就当更安全。全部跟踪/gaze/depth、gate、多份生成/critique和回读、真实交互与正常请求回归均费；意图支持、观察时钟或净质量不合时，保显式询问/人工确认、较窄触发与独立controller，不由共识、延期或少API调用批准实时自主社交与通用人机安全。

<!-- source-family:SF-2025-ARXIV-2512-07177 -->

### 动作先验与跨本体参考必须分开验收

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20811:start -->
跨 embodiment imitation 不能把 source robot 的动作直接复制给 target robot。一条更稳健的分支把 source
demonstration 的 future state 当作 latent goal，再由 target embodiment 的 forward model 规划可达轨迹，从而把
“要到哪里”与“这台机器怎样到达”分开。它获得跨本体复用，代价是 latent-goal 对齐、进度同步和 target dynamics
误差；RLBench 与有限真实迁移只支持披露任务。forward model 不可靠、精细接触任务或时序对齐失败时，应回退
目标本体 demonstration、传统 planner 或人工示教。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20811:end -->

目标条件还可以先约定成表示空间中的方向和距离，而不直接给actor一个原始终点：训练时从已访问状态中选择subgoal，以当前状态到该subgoal的embedding差提供单位方向与幅度；部署时去掉pool，改用最终goal计算同型条件。[受限在线goal-reaching对照](https://arxiv.org/html/2606.16515v1#S3)改变了训练支架与部署输入的交接，并不保证二者实际分布相同；选器未必找到on-path状态，方向接近也不让距离或动作自动等价。表示偏向机体自身、没有见过目标物体的关键变化时，读到的方向可能有幅度却不能改善任务，原始goal条件反而更稳。Pool维护/候选评分、encoder与全部环境采样、训练和独立控制回归仍付费；目标支持、零差向量、动作或净预算不合时，保raw-goal policy、已验显式planner/waypoint与低层controller，不由同shape接口或连续控制理论批准真实可达和安全执行。

<!-- source-family:SF-2026-ARXIV-2606-16515 -->

层级goal policy还要区分“哪些中间目标值得提议”与“这些目标怎样组成可走路径”。若离线成功轨迹在障碍两侧形成多个subgoal模式，固定方差Gaussian的加权MLE均值可能落到两条可行路径之间的障碍；这是特定分布类与几何的失败，不证明所有unimodal policy必败。条件normalizing flow可以保留多个候选模式，而价值差权重还可乘入当前state、候选subgoal与终点间的triangle-slack惩罚，偏向较少绕行的组合；距离模型的三角不等式只让slack非负，不使学出的距离自动等于真实可达性。

[这条受限offline goal-reaching分支](https://arxiv.org/html/2607.07855v1#S3)把分布表达与候选评分分开，仍需low-level actor、数据支持与真实闭环验收。其population精确加权MLE条件不能升为非凸SGD单调改进，重权也可能丢掉有用绕行；OGBench四seed/五goal的收益与HumanoidMaze反退、部分任务不加距离惩罚更好并存，不设flow为唯一方案。Flow求逆/采样、距离/value训练、权重调参及全部闭环回归都计费；距离、样本支持或任务质量不足时，保原层级policy、多候选显式waypoint/已验planner与controller，不从更可组合的评分批准物理安全。<!-- source-family:SF-2026-ARXIV-2607-07855 -->

高层goal还可以携带预测尺度给低层planner，而不只输出一个终点：从候选词表选择位置、预测坐标的Laplace均值与尺度，让learned gate调制BEV/agent特征，再给diffusion规划器使用；慢goal模块可隔帧刷新，快路径延展旧均值。[Mimir的受限分支](https://arxiv.org/html/2512.07130v1)把goal预测、guidance强度与刷新频率分开，但旧尺度不会因均值向前延展就自动覆盖新障碍，sigmoid gate也不必随尺度单调。词表/坐标、map与box监督、传感可见集、尺度consumer和cache年龄须共同保存；无HDmap推理不等训练没有map，候选的近邻修正也不是已知free空间或完整碰撞证书。非反应log replay与pseudo closedloop的收益不认证真实车安全，隔帧更久已有质量骤退，单模块FPS/毫秒不能代整个planner。全部词表/训练监督、goal/gate、候选与map查询、低层多步生成及真实闭环回归均费；尺度、cache年龄或deadline失配时，保更新观测、缩短刷新周期、显式goal/原planner和独立controller，不由预测uncertainty或较快高层批准真实风险校准与长期无损复用。

<!-- source-family:SF-2025-ARXIV-2512-07130 -->

Goal还可以决定上游读哪些空间证据，而不只在生成轨迹时作guidance：让goal tokens作为query、图像和map特征作为key/value，先产生目标条件的空间表示，再交较大Transformer与waypoint读出。[同家族驾驶分支](https://arxiv.org/html/2507.23064v1#S3.SS3)改变的是观察producer的可见接口，不使attention成为因果解释；逐帧独立计算的所谓implicit memory也不是维护了可更新的历史state。Goal坐标/范围、map/传感可见集、query与轨迹consumer须共同保存，分别验感知、轨迹和真实闭环。NovaDrive与XYZ-Drive的LiDAR、碰撞horizon与成功人口不同，不能把一方速度和另一方安全数拼为同配置优势，未闭的goal几何/训练阶段也不补成唯一recipe。地图/标注、多模态编码、goal查询、训练与独立真实控制回归均费；goal、地图或执行支持失配时，保原观察、显式waypoint/已验planner与独立controller，不由局部驾驶分数或goal attention批准真实记忆、因果推理与物理安全。<!-- source-family:SF-2025-ARXIV-2507-23042-23064 -->

空间consumer还可以读取外部路线压成的语义features，而不只把goal坐标用于attention：路线API、地图与多帧图像产生多份描述，按方向/距离等proxy选取，再以summary preference适配VLM；冻结后的表示经压维与BEV融合交给动作head。[NavigScene的受限分支](https://arxiv.org/html/2507.05227v1)把外部知识权限、文字摘要与轨迹消费分责，不是单camera凭空获得更强推理。当前地图不保历史路况，测试目标/未来坐标的部署资格须另核，同源自一致也可共同错；印式中的单点p-log-ratio及删依赖项不授一般MI最优或唯一因果。应绑定路线/时间来源、描述候选与选择规则、适配阶段和冻结feature/BEV版本，分别验无额外信息、路线失效与完整闭环。未适配VLM和跨城切片有反退，开放环/模拟成绩不等真实道路安全。API、五候选造文、底座/NSFT/NPO、双MLP与BEV训练及过期路线回归均费；路线支持或预算不合时保当前传感、原planner/可信waypoints与独立controller，不由摘要一致批准真实环境转移和物理提交。

<!-- source-family:SF-2025-ARXIV-2507-05227 -->

同一horizon的轨迹还可由两份分布交替修订，而不只先选subgoal再生成低层动作：state-action planner提出行为，state-only dynamics在逐denoise过程中约束状态演化，另由ranker读取learned reward/cost挑选。[MPDiffuser的受限分支](https://arxiv.org/html/2512.08280v1#S3)把prior、动态与选择分责；有限noisy score相加不是精确product sampler，更不保证硬物理可行。无候选满足阈值时挑least-cost，也不是安全拒绝。

分布失配可过修正，ranker亦有反退；Go2并未统一跑64候选，不同warmstart/仿真协议不能当同预算。全部两模型训练与每步调用、候选生成/ranker、控制和真实回归均计费。Dynamics、cost或deadline失配时，保原planner、显式可行性检查与已验controller/停机，不由更低预测cost批准物理约束已满足或真实安全。<!-- source-family:SF-2025-ARXIV-2512-08280 -->

从夹爪先验适配多指手时，也可先保留一份较窄的抓握条件，而不让同一大骨干直接承担全部精细关节控制。一条分支先适配action expert输出粗手部关节与arm轨迹，再通过目标手的forward kinematics把thumb与其余指尖间的aperture归一成标量；第二阶段冻结该VLA，用它的视觉特征、当前关节与标量条件训练独立diffusion head。这个量是受本体标定的proxy，不是真实意图或接触充分状态，相同aperture仍可对应不同抓持。

[有限InDex仿真对照](https://arxiv.org/html/2606.12109v1)支持比较这份两阶段接口，却没有证明所有旧能力保留、梯度冲突唯一因果或任意手型可迁移；紧装配仍会停滞，真实部署尚待验证。FK/开合标定、目标本体示教、两阶段训练、特征与动作生成和闭环回归均付费，冻结上层不使下层适配免费。接触、代理或控制时序失配时，保留目标手示教、显式接触/几何与已验controller，不由标量条件或较高仿真成功批准物理执行安全。
<!-- source-family:SF-2026-ARXIV-2606-12109 -->

已有小动作expert时，还可以先对齐它的内部动作接口，再让大视觉语言主干学习动作，而不直接从随机decoder开始：给两者相同观察、指令和robot state，用可训练mapper将大模型action-query hidden匹配到expert hidden，先只训练mapper/state/query，再用真实动作监督更新声明的语言与动作模块，复用原expert decoder。[VITA-VLA的受限对照](https://arxiv.org/html/2510.09607v1)把表示可接入、最终更新权限和物理行为分成两步；首阶段小参数量不代表最终只训小head，也不保证保留原VLM能力。Expert、输入/动作坐标与时间窗口、mapper/decoder、两阶段冻结集合须共同保存；首步成功提高仍可伴连续第五步退步，有限teacher/真实任务结果不授所有冻结路径无效或通用sim-to-real。原expert预训、对齐与微调、视觉/状态编码和真实闭环验收均计费，较大模型还可能明显慢于expert；硬件/本体或输出shape未闭时不补成部署配方。接口、连续任务或控制deadline失配时，保留原expert、直接受控微调、短chunk重观测和独立controller/接管，不由hidden接近批准动作完成或物理安全。

<!-- source-family:SF-2025-ARXIV-2510-09607 -->

动作接口能接入，不等于原VLM已能把看懂的概念用于行动；适配时还应把“识别哪个目标”与“能否执行相应动作”分开测量。一项[受限能力继承对照](https://arxiv.org/html/2511.06619v1#S3)用已见动作搭配未见语义目标，分别比较全量更新、低秩/冻结路径和视觉语言共训。按成功执行人口计算的识别率，只是这个被选择人口的条件读数，不能除掉动作失败后就宣称恢复了无条件视觉能力或独立的内部模块；原VLM自标/过滤的目标集合也不等外部真值。冻结骨干可能保留更多可访问先验，却使动作学习更慢；共训原始图标无效而与桌面观察相合的识别数据有效，只支持任务与输入接口的重要性，不保证任意视觉语言数据都能避免遗忘。动作离散化或latent预训又会同时改变读出、目标与训练支持，不能把有限名次全归某一表示。应共同保存预训/共训人口、可训集合、动作坐标、checkpoint选择与各条件分母，另验整体成功和未参与选择的原语义/动作任务。全部数据过滤、预训、适配/选点、机器人试验与独立旧新能力回归均付费；语义、动作支持或控制预算失配时，保可信目标本体示教、较窄更新、原checkpoint和独立controller/接管，不由较高条件识别率或冻结名称批准普遍继承、无损与物理安全。

<!-- source-family:SF-2025-ARXIV-2511-06619 -->

配对图像也可能成为语言—动作学习的捷径，而不只是有用的场景条件。可在一条受限预训练分支暂时遮掉视觉，让语言与state监督原子动作，再在下游适配恢复视觉；这改变的是训练输入权限，不是部署时应忽略视觉。[有限对照](https://arxiv.org/html/2606.27295v1)仍用视觉为原机器人示范分段、造数并由人审验收，不能称免视觉来源。固定架构/预算的LA与paired视觉输入对照支持该有限接口取舍，另一架构仅LA对无预训，不是第二份同预算LA对VLA证据；语义动作、视觉grounding、冲突输入及真实接触安全仍须分验，局部切片亦有退步。数据/分段人审、全部预训练与下游适配、机器人失败重置和旧新任务/视觉冲突回归均付费；支持或安全失配时，保原配对训练、可信本体示教和已验controller/接管，不由遮视觉或较高成功率批准普遍语义继承。
<!-- source-family:SF-2026-ARXIV-2606-27295 -->

反过来，用合成指令扩充视觉导航轨迹时，也要把轨迹本身的收益与语言配对的收益分开。比较同一预训练配方里的正确配对、错配和移除语言，再独立保留无预训练基线；若错配仍比无预训练好，只说明部分训练信号仍有效，不能说语言可以省略。[R2R/HAMT 的有限对照](https://arxiv.org/html/2311.17280v1#S4)中两种错配的未见场景成功率都低于正确配对，却仍高于无预训练；预训练完全去语言反而更低。应保存原轨迹及其指令来源、错配方式和有语言样本比例，并在保留的指令与未见场景上检查下游导航成功率；这些仿真结果既不证明错误指令无害，也不提供跨模型或本体通用的数据配额。<!-- source-family:SF-2023-ARXIV-2311-17280 -->

### 从图像与视频制备动作监督

把抓杯视频倒到夹爪闭合的一帧，图上看得见杯子，可能还看得见手指停在哪里，却未必知道是人停止了闭合，还是杯壁挡住了仍在闭合的手。如果只要一个接近方向，二维轨迹可能够用；若要教另一台机器何时继续施力、何时松手，就得补命令或接触证据。以下先看怎样造参考，再看怎样让目标本体跟踪、修正和恢复；评价时要留出同一工位上用真实示教直接训练的对照。

单张open-world图像还可以先成为kinematic示教的条件，而不直接监督控制：估depth/分割/关键点与对象mesh，再由语言任务分stage、SE3/抓取与运动规划器生成robot trajectory，以场景/点云变换同步合成observation-action供policy适配。[IGen的受限接口](https://arxiv.org/html/2512.01773v1#S3)连接图片、几何、规划和训练数据，却不把补全背景当新观测、夹爪后rigid-follow当真实接触动力学；代码可执行/solver成功也不认证单图metric scale、碰撞或液体行为。相机/坐标、shape/pose与接触假设、task/规划和实际部署输入须共同绑定，未闭坐标等式不补完整physicsrecipe。全部先验/teacher、几何/标定、候选场景与渲染、policy适配和独立真实几何/任务回归均计费；每图千随机样本的摊销秒数非全前处理净费，9/12对8/12亦非合成优于真实证明。尺度、接触或执行支持不足时，保已测资产/真实示教、显式仿真与可信controller/重观察，不由单图、多样化或有限实机成功批准任意open-world物理有效数据和安全泛化。<!-- source-family:SF-2025-ARXIV-2512-01773 -->

为填补本体外观差异，也可先只学习human video到robot-looking video的转换：在同一场景/相机下，用相同animation及人工retarget生成配对，再训练video-conditioned生成器。[受限配对分支](https://arxiv.org/html/2512.04537v1#S3)让condition读取路径不被生成tokens反向改写，但相同位置与单向attention不保证逐帧动作/背景不变，也不自动使各噪声步condition KV可互换。输出仍是像素视频，不是恢复了机器人动作、接触或真实动力学标签。<!-- source-family:SF-2025-ARXIV-2512-04537 -->

应绑定原animation/IK-rig、本体/场景与camera、配对split、编辑条件与LoRA，再分别验外观、运动保持和真正下游policy。新本体仍需适配，多人、遮挡和细物失败不能由较高合成SSIM抹去；更多训练改善合成重构却使真实视频退步，亦要求保分域验收。全部素材/手工retarget、渲染/配对与筛选、适配/分钟级离线生成和独立动作回归均付费，robotized小时数不等可执行监督小时。外观或动作支持不合时，保原人类视频/真实机器人示教与显式几何/动作标注，不由偏好票、统一外观或无新真人采集批准zero-shot本体控制和安全数据。

外观转移之前，也可单独以真实轨迹拟合模拟动力学，再用另一生成链修外观：先采样sim参数训练surrogate，将其冻结后优化少量参数使预测轨迹接近真实；另由URDF轨迹渲染、对象mask和首帧背景条件化视频生成，再供policy示教/偏好适配。[EmbodieDreamer的受限分支](https://arxiv.org/html/2507.05198v1)把轨迹匹配、外观生成与真实动作消费分责，surrogate可微不等原physics engine可微，低轨迹MSE也不证明参数唯一可辨或接触真实。应保存参数范围/训练样本、真实轨迹/标定、surrogate与外观producer、偏好筛选和policy版本；视觉FVD改善不认证动力学，末端距离proxy不授抓取安全，未闭动作误差概率解释不补精确DPO。Translation误差及旧白杯/π0能力有反退，混grasp/task的七栏平均不能冒四任务全成功率。真实示教、sim/surrogate、分割/视频生成、全部policy更新与新旧闭环回归均费，分钟级每sequence非在线控制时延；辨识、外观或净质量不合时保可信sim范围、真实示教/原policy与独立controller，不由画面更真批准参数真值和普遍sim2real。

<!-- source-family:SF-2025-ARXIV-2507-05198 -->

仿真无法可靠合成的传感模态，也可以由已能渲染的模态条件化生成，再用于训练动作policy，而不先实现完整物理声学求解。[MultiGen的受限倒水分支](https://arxiv.org/html/2507.02864v1#S3)用simulation video（包括给audio producer的额外正向虚拟视角）与语义mask生成audio，再训练视觉/声音/本体条件的policy；这新增的是派生训练载荷，不是多了一份真实sensor测量，亦不能把producer与policy受遮挡相机当同一信息权限。音频生成器仍消费真实Internet视频适配、mask与手工场景/本体对齐，因此policy未用realrobotdemo不等全链无真实数据或监督。声音观感、频谱距离与动作效用须分验，有限容器/指令的volume误差不认证液体动态、碰撞或安全；极端几何与clutter仍可失败。应保simulation状态、render/生成器与标签谱系、时钟和真实policy输入，计视频/分割/音频制备、全部生成/训练及真实闭环费用。模态支持、任务或净预算不合时，保vision-only/可信真实多模态示教、已验物理仿真与独立controller，不由zero-shot transfer或多模态均分批准任意新传感器与安全执行。<!-- source-family:SF-2025-ARXIV-2507-02864 -->

从人类视频取得动作监督时，还要先决定一条训练样本在哪里开始、结束：恢复camera/world中的手部轨迹，按速度低点分成短原子动作，再配轨迹条件的语言描述；固定窗口padding须在loss里保留有效步身份。[人手预训练的受限路径](https://arxiv.org/html/2510.21571v1#S3)把时序切分/坐标与语义标签纳入接口，而不是把人手坐标直接当robot command。三维重建和MLLM描述都可能错，仍需机器人teleop对齐与微调；短动作证据不授权长任务、双手或未见本体。视频重建、分段/标注、全部预训及机器人数据和闭环回归均付费，自动取得标签不等零监督。坐标、有效长度、动作语义或本体映射失配时，保真实机器人示教、明确mask/retargeting与独立controller，不由更多人类视频批准可执行动作或物理安全。

<!-- source-family:SF-2025-ARXIV-2510-21571 -->

跨本体映射还可只作为额外训练目标：给同一observation同时预测原本体动作，以及由human↔robot映射合成的另一套动作，不必把两份标签当真实同步采集。[MiVLA的受限分支](https://arxiv.org/html/2512.15411v1)借双向监督约束共享表示，映射中的左右坐标、拇指参照、IK与解剖先验仍是标签producer，不证明人手与robot共享真实动力学、可达性或接触。应保存原/合成目标、本体/坐标与有效时间、映射和policy版本，分别验两种监督与实际动作consumer；预训无robot数据也不等下游无真实demo。双向在部分少样本任务反而弱于单向，额外预训规模与不同baseline历史预算也不能隐去。全部轨迹恢复/映射、IK/伪标签、共享预训、真实demo适配与闭环回归均付费；映射或执行支持不足时保真实目标本体示教、单向/无辅助监督与独立controller，不由统一动作接口批准zero-demo泛化和物理安全。 <!-- source-family:SF-2025-ARXIV-2512-15411 -->

视频示教的目标也不必全部恢复成同一种三维状态：已知初始 mesh 与 camera 时，可为 human 估计三维姿态，却只用可见 object 的二维轨迹作另一约束，再由物理仿真中的 policy 联合跟踪。这把较难取得的完整 object pose 换成投影目标，不证明单视频唯一恢复了真实几何或接触；投影相近仍可能在深度方向发生不同运动。[有限合成视频模仿对照](https://arxiv.org/html/2604.20841v1)支持这种混合 target 选择，精确放置、抢夺与不可见接触仍会失败，成功子集上的对齐误差也不是完整任务成功率。Scene/camera、human estimator、可见轨迹、接触 proxy 与每段训练 policy 应分别绑定；视频生成、估计、对齐和每motion RL均计费，单 A6000 的250frame约20小时不是零样本或实时控制。遮挡、深度歧义、动力学或预算失配时，保留真实示教、明确三维/接触状态与独立 controller，不由模拟器中可行动作签发真实机器人安全。<!-- source-family:SF-2026-ARXIV-2604-20841 -->

参考动作还可以由二维运动先验直接提出，而不先恢复完整三维动作标签：AR模型生成未来body keypoints，physics policy结合已有三维仿真状态及相机投影来跟踪这份二维reference。[Learning from 2D的受限分支](https://arxiv.org/html/2512.08500v1#S3)因此分开reference producer与物理动作consumer，无3D动作标签不等无camera、无三维状态或从屏幕唯一恢复真实运动。不同深度和接触可以产生相近投影，多视图也须声明对应与可得性，不能由二维误差低签物理真值。

原对照仍有三维、多视图、画质与jitter反退，生成reference也会超出tracker支持。应绑定二维时钟/坐标、相机、仿真本体和policy其他输入，分别验reference、跟踪、真实任务与接触；全部2D先验、物理训练、生成/投影和闭环回归均付费。深度、接触或参考质量失配时，保可信motion/三维约束、已验tracker与独立controller/停止，不由少一类标签批准真实人体动力学或安全执行。<!-- source-family:SF-2025-ARXIV-2512-08500 -->

从视频恢复的运动交给controller前，retargeting也不是无条件越多越好：它可能减轻抖动、修正脚滑，却同时改变全局位置、步长和末端相对目标的几何。若已有controller能消费同一motion schema，可在相同参考和场景下比较直接消费与显式retarget，分别验收平滑、目标对齐和真实接触，而不由更流畅的运动签发更高任务成功。[ExoActor的定性反侧](https://arxiv.org/html/2604.27711v1)支持提出这种分验，不证明直接消费普遍更优；把机器人外观转成人类再生成视频也只改变模型条件，不保证场景几何被精确保留。完整视频生成、姿态/手部恢复和转换都计费，离线motion reference不等scene-aware闭环控制。目标漂移、遮挡或执行失配时，保留目标本体示教、显式几何/接触标定与独立controller，不能靠移动真实物体去迎合估计轨迹后再宣称无需适配。<!-- source-family:SF-2026-ARXIV-2604-27711 -->

视频本身若由生成器提出，重建出的脚部或末端目标还可能不可靠；可先恢复human motion、retarget到目标本体，再让已训tracker消费keypoints，并降低可疑部位权重以换取较稳跟踪。[受限生成视频到动作分支](https://arxiv.org/html/2512.05094v1#S3)的代价是更少忠实追随原运动，不能由较少跌倒证明动作内容更正确。已有mocap、retarget与teacher/student训练仍是监督资产，zero-shot仅相对未用这份生成视频benchmark训练policy。<!-- source-family:SF-2025-ARXIV-2512-05094 -->

Teacher可见global state/仿真参数，student仍读预先恢复的future goals；离线全视频参考不具在线未知未来资格。应分别验恢复/retarget、完整失败人口的跟踪、任务接触与真实控制，仿真“不跌倒且位置误差合格”不等复现动作，吊架保护且先过仿真的实机展示也不授无保护部署。全部生成/重建、运动筛选、双策略训练、预验与实体回归均付费，名义50Hz不代完整观察到执行deadline，原PD频率口径不齐不拼唯一cycle。噪声、参考或接触支持失配时，保可信本体示教、更保守权重与独立controller/停机，不由视觉相似、幸存轨迹误差或局部成功批准物理提交。

不在推理时恢复human motion并retarget，也可直接从视频条件生成目标本体reference，再用实际消费者的跟踪结果回训生成器。[ViT-H的受限分支](https://arxiv.org/html/2610.32966v1)让可部署tracker评价局部姿态，另让看得见root offset的特权tracker评价全局运动，以减轻把前者自身漂移混成reference错误的压力；这不让特权offset成为实机可见状态。对同视频采样多个reference，优选项须被两个tracker成功跟踪，各reward维不劣于设定margin后才按总差额选一对，结合原generator参考的diffusion偏好目标与优选运动监督。Video-only对无需真实motion，但分数仍只证明相对所用tracker的跟踪，不证明忠实复现、场景接触或安全；训练与测试标签仍用retarget/过滤，不能称整条生命周期免retarget。新tracker上的局部转移提供反过拟合证据，不授任意controller；部分pose误差仍反退，增原训练人口或更新更多层也不单调改善。在线另用重叠历史生成短段并对齐全局queue，阻尼减漂移不保证消失；固定相机、未来reference重复当前帧和约十秒初始化限定时延，模块平均和独立峰值不是尾延迟deadline。全部视频估计/标注转换、候选denoising、双tracker rollout、偏好筛选与回训、buffer/低层PD及实机回归均计费。目标本体、场景接触或时限失配时，保显式重建/retarget、可信reference与已验controller，必要时停止，不由较易跟踪或更低抖动批准物理执行。
<!-- source-family:SF-2026-ARXIV-2610-32966 -->

当交互技能的参考来自动作 prior，还可以在训练时共同构造“这条运动要接触什么”，而不先假定自然动作已与场景相合：以文字和关节位置／时刻条件生成运动，经目标本体 retarget、过滤与修形后，取指定交互时刻的 body-link pose 和物体相对 offset 放置模拟对象，再以跟踪项与任务项分别训练 controller。[DreamControl 的受限分支](https://arxiv.org/html/2509.14353v1#S3)由此把参考与训练场景的对应变成显式支持，不是恢复了真实环境几何，更不能移动真实物体去迎合错误参考后宣称无需适配。生成器仍会给出碰撞或不可跟踪轨迹，任务过滤后还人工挑选参考；多数任务 tracking-only 已可成功，加入任务项也不是每项更优，自然度、跟踪与真实任务须分验。部署另行重训以去掉特权输入，首帧检测后固定目标与多数任务冻结下半身只支持这类受限工作点，不授动态目标持续反馈或任意技能组合。动作 prior、生成／重定向、失败筛除与人工修形、场景／奖励工程、模拟与部署重训及真实感知控制都计费；训练场景无法对应既定工位、目标漂移或接触支持不足时，保留目标本体示教、显式几何／运动规划与已验 controller，必要时停机，不由流畅参考批准物理提交。

<!-- source-family:SF-2025-ARXIV-2509-14353 -->

从单主体与物体的交互转到两个受控主体，还可把对方各关节的相对向量组织成图条件，与本体状态和动作分流，再共同产生短段state/action供低层controller推进。[InterAgent的有限双人分支](https://arxiv.org/html/2512.07410v1#S4)从trackingexpert及成功筛过的噪声rollout学习，图是有坐标/历史约定的条件，不是接触力、真实意图或新世界观测。先对全边算score再top-k读取，不等未选边从未计算，未重新归一的权重亦不补成完整概率attention；更强稀疏在局部FID上可反退。模拟动作/文字embedding的改善与真实碰撞、接触、执行deadline须分验，inpainting固定一方已知轨迹也不授对未观测真人的实时反应。MoCap/teacher、成功筛、两主体图与history、动作chunk和PD时钟须共同保存，全部专家/数据制备、双流去噪与图score、控制执行和新命令回归都付费。状态可见性、坐标或净质量时限未核时，保可信单主体reference、较密图/短动作和独立controller，不由相对位置、短chunk或更好FID批准物理提交与免费稀疏。
<!-- source-family:SF-2025-ARXIV-2512-07410 -->

接触也可作为运动参考的共同生成状态，而不只在生成后检测或移动场景来配合：让同一diffusion sample同时产生motion与显式contact，再从当前clean-motion估计经手部几何模型和最近距离导出另一份contact，用两份信号的不一致能量修正noisy joint state，随后才执行本步transition。[受限手—物体参考对照](https://arxiv.org/html/2607.01768v1#S3.SS4)把两种producer的一致性放进采样消费链，不让它们成为独立真实观察；几何相符也不证明力、稳定抓握、无穿透或可被robot controller执行。接触阈值/平滑、scale与guide-before-transition顺序应同motion/物体schema保存，逐步几何求值和梯度增加费用；递加消融不识别每个组件独有因果，部分指标和生成时间仍退步。数据/手部模型、全部联合训练、采样/反传与独立真实接触/跟踪回归都计费；几何、支持或deadline不可靠时，保可信示教、显式接触检查和已验controller，不由两路自产信号相合批准物理提交。
<!-- source-family:SF-2026-ARXIV-2607-01768 -->

可行的离线运动库也不对后续合成自动封闭：先用目标本体的约束 IK 和动力学跟踪修正示教，再从库中学习相邻状态的 latent decoder，允许速度命令通过另一策略选择 latent 生成参考；这把运动风格和可操控性接到同一接口，却没有使纯运动学 decoder 的新输出继承库中每条轨迹的接触与力矩可行性。[受限动物运动模仿对照](https://arxiv.org/html/2507.00677v1)因此仍另训残差反馈策略，将参考关节目标与修正交给低层 PD，训练期 critic 的特权状态也不能默认为部署 actor 可见。高命令、稀疏模式与多技能混合仍可能产生不现实参考或跟踪退步，latent 平滑和更自然的步态不是执行安全证明。示教/接触与本体标定、修复库、decoder、命令支持和 tracking policy 须共同版本化，离线优化、表示学习、两层策略训练、在线合成与完整硬件回归全计费；新参考越出支持、反馈不可靠或控制预算不足时，收紧命令、回退可信目标本体示教和已验收 controller，必要时停止，而不以库曾经可行或名义查询频率批准任意连续动作。
<!-- source-family:SF-2025-ARXIV-2507-00677 -->

全身tracking的特权teacher还可以蒸馏为条件分布，而不只让部分观测MLP回归一个平均动作：CVAE的posterior在训练期编码teacher行为，部署由本体history条件的prior提出latent，再交动作decoder与原PD控制。[UniTracker的受限分支](https://arxiv.org/html/2507.07356v1)不给decoder直接reference旁路，以迫使它消费latent；这不证明所有参考输入有害，也不使history恢复全部隐状态。成功motion筛选、oracle可见状态、prior/posterior和动态扰动人口须分开，latent/window/β的有限选点不授任意动作质量。数据修复、双策略/蒸馏、仿真和真实tracking回归都付费，原reward印式不作为可执行配方；支持、动作或时限失配时，保可信本体示教、较窄tracking策略与独立controller/停止，不由动作多样性或仿真跟踪批准实体安全。 <!-- source-family:SF-2025-ARXIV-2507-07356 -->

接触密集的手部控制还可把同一冻结motion decoder同时作为模仿和在线残差学习的坐标接口，而不是在原始每指关节上独立加噪：最近hand-target history先给出局部latent中心，视觉模仿策略预测中心偏移，RL再在这个latent动作上加局部修正，最后解码为绝对手部目标；机械臂仍使用原生坐标。[LAMP的受限实机对照](https://arxiv.org/html/2607.06323v1#S3)把历史运动phase与当前视觉修正分开，却没有证明decoder全域都在示教流形、latent距离是物理接触距离或任何残差都安全；解码目标到硬件delta仍有独立wrapper/controller。低维与去history两种消融支持局部接口作用，但任务专属prior不能直接迁往新任务，本研究6DoF手到2Dlatent也不认证更高DoF同样可压。奖励与最终success共用视觉分类器/阈值，分类器把未标成功状态作负例，因而高成功仍须独立真实接触、掉物和失败回归。应保存history初始化/坐标、encoder/decoder与BC版本、残差尺度及实际执行目标，结算示教/标定、全部prior/BC/在线探索、分类器和人工恢复费用；越出支持或接触回归失败时，收紧残差、回到目标本体示教/已验BC与低层controller，必要时停止，不由动作平滑、重构误差或局部接近满分批准任意手部执行。<!-- source-family:SF-2026-ARXIV-2607-06323 -->

Reference还可先定义探索的latent坐标，而不只给controller一条跟踪轨迹：用同motion正对学习方向，冻结该encoder供模仿，另以可训练encoder评价随机skill探索，两类rollout共享policy/value，并从reference状态初始化。[RGSD的受限分支](https://arxiv.org/html/2510.06203v1#S4)保留已知动作锚点同时探索邻近变化；KL回拉只在指定模仿人口执行，不保证新状态全局受控，初态重叠也不等后继支持相同。完美对齐下reference reward可最大，却不保证唯一、按时序复现或偏离距离严格减分；平坦feature与非单位平均方向仍需独立资格，earlytermination还消费真实Cartesian误差。原baseline改变与局部FID/成功率取舍不授所有控制优越。全部reference/对比训练、双encoder、仿真/PPO和高层选择、独立任务与实际本体回归均付费；坐标、支持或动力学不合时，保原模仿、可信窄域skills与低层controller，不由latent可分或新运动外观批准语义覆盖、任意技能组合或物理安全。

<!-- source-family:SF-2025-ARXIV-2510-06203 -->

高层也可以只选择生成动作的source handle，而不另给velocity网络一个离散任务标签：让state-conditioned mixture提出source，将handle身份放入附加lift坐标，所有target仍落在零lift平面，由同一field积分，最终只把动作分量交controller。[受限source-lift分支](https://arxiv.org/html/2607.10206v1#Sx4)为交叉路径保留内部区分，连续lift仍携带handle信息，软anchor正则也不自动保证全程正交或终点精确重合。Source选择改变的是已训练生成接口，不使每个handle有固定自然语言skill语义或真实环境因果模型。训练的responsibility floor虽让低权重handle得到监督，还改变了各handle在训练coupling中的mass；部署另按mixture prior采样时，不能只由target都在零平面就认证free-rollout边际仍严格等于示教。应分开保存自由采样与定点干预协议、mixture/anchor、floor与source-target coupling及控制预算；同prefix上连续五次改handle的有限route结果，不等一次source改变或任意初态的可组合技能。全部所有handle路径训练、积分、高层搜索/RL、失败与真实闭环回归都付费；source支持、语义或净任务预算不合时，保原条件生成、显式目标/已验skills与可信controller，不由可干预latent或route相关批准边际无损、通用规划和物理安全。

<!-- source-family:SF-2026-ARXIV-2607-10206 -->

#### 偏离示范后，从哪里取得回到任务的动作

示教之外的恢复数据也可由真实机器人采集，而不只在latent中合成：先让人沿一条目标本体示教选关键waypoint、标出局部可扰动的位置范围，再从示教的后继点向采样姿态记录局部运动，将记录逆序为恢复段并接回该后继之后的原示教后缀。[受限自增广分支](https://arxiv.org/html/2509.09893v1#S4)由此保留任务进展，而非每次只回局部中心或只训练扰动片段；但复用原后缀不增加独立示教或环境真值，标注的位置球也不是完整姿态、持物和全身的可行集合。后继连接点可能在球外，连接运动、逆序参考与新policy实际rollout必须分别检查碰撞、接触、动力学和观测支持，不能由球面端点或一次记录成功自动继承安全。示教/本体与点云标定、标注、所有实体采集和监护、训练与独立闭环回归全部计费，人工少不等机器人执行免费或可无人看护；有限任务成功不能批准开放环境，缺失回接点或状态不可逆时也不补未验执行recipe。标注、目标可见性或反馈失配时，缩小扰动、回到目标本体多示教/显式planner与已验controller，必要时停机或交人工，不让数据增广自己获得动作提交权。
<!-- source-family:SF-2025-ARXIV-2509-09893 -->

恢复数据还可以从policy实际访问的困难state出发，而不只在示教waypoint周围预设扰动：先让受训help/uncertainty predictor标出可能需要接管的状态，再在模拟器重置到这些状态收集恢复示教，并分别验新分布适应与旧任务保持。[受限RECALL对照](https://arxiv.org/html/2606.23617v1#S3)的online指模拟部署式采集，不是实机器人安全接管；预测有漏报/误报，重置权限也不是现实环境免费能力。在 LIBERO-10 的 Strong INSIGHT 对照中，两组都回放旧数据，并按各自训练集重算归一化；按各组最佳检查点，主动补采与从任务起点补采的总成功率分别为 72.4% 与 60.2%。前者在补采的五项上仍只成功 123/250，在另外五项上成功 239/250。只看整体，容易把旧技能保得好误当成困难态已能可靠恢复。

仅新数据更新可能遗忘，但replay与new-only还改变normalization，不能把全部差额唯一归给旧数据；正则和较小步长也不保证补足旧支持。示教数相同不等轨迹长度、人工或总费用相同，reset、predictor/policy训练、旧数据驻留与全部checkpoint回归均计费。困难state、旧支持或实际动作质量失配时，保目标本体多示教、已验replay/坐标统计与独立controller/人工接管，不由uncertainty名义或模拟恢复率批准真实安全。<!-- source-family:SF-2026-ARXIV-2606-23617 -->

回放也可以保存冻结视觉encoder的特征，而不为每次适配重算全部旧图像：把特征与原指令、动作序列、成功标签和采集时钟共同存入有限buffer，再由检索与成功优先级提出训练样本。[ExpReS-VLA的受限分支](https://arxiv.org/html/2511.06202v1#S4)把固定的表示producer与持续更新的policy consumer分开，前者坐标不动却不保证后者在旧输入上仍给相同动作；FIFO逐出旧任务、视觉相似但指令相反或成功标签有误时，回放也可失去必要支持。相似度与recency只提议采样，负余弦或零和不能直接当合法概率，未闭的clamp、空buffer和小样本规则不补成已验实现。失败样本的对比目标也不自动识别失败原因，learneddecoder的重建说法不使压缩特征无损。应绑定相机/本体、encoder版本、完整tuple、检索与更新快照，分别验新任务和真正独立的旧任务保持；单幅embedding载荷较小不等完整buffer、模型/optimizer或训练费用同比下降。全部示教/成功标注、特征预计算/检索、回放与适配、原新任务实体回归均付费；旧支持、采样数值或动作质量失配时，保可信expert/原checkpoint、显式旧任务回放和独立controller/接管，不由冻结特征、少演示或有限高成功率批准架构上不可能遗忘、通用净速与物理安全。

<!-- source-family:SF-2025-ARXIV-2511-06202 -->

成功经验也可以直接参与当前动作构造，而不只回放给下一轮训练：先按对象类型检索已成功demo，再对当前局部视觉寻找接触对应，经三维注册把参考接触偏移与轨迹迁到当前对象，最后由相应controller尝试执行。[ArtiBrain的受限分支](https://arxiv.org/html/2511.20330v1#S4)将语言子任务分解、几何匹配与rigid/articulated控制分开；文字相似不认证同一关节、接触或动力学，注册残差小也不证明轨迹可达。对象/相机、示教成功时钟、分割匹配、点云注册和控制版本须共同绑定，模型提出并自判成功的条件不能自动取得真实终态或永久有效memory。有限组合任务仍低成功，组件表也未完整隔离reasoner与分割收益，真实示例不补全trial分母。全部demo/预训、检索/匹配注册、双controller、失败重试和memory再验均计费；类型、接触或支持失配时，保目标本体示教、显式几何/运动规划、重观测与可信controller/接管，不由经验曾成功或模型自纠错说明批准开放物体可靠操作和实体安全。<!-- source-family:SF-2025-ARXIV-2511-20330 -->

生成视频中的物体轨迹也可以作为动作参考，但必须先说明它怎样获得真实尺度、又由谁消费。[RIGVid的有限分支](https://arxiv.org/html/2507.00990v1)以首帧真实RGB-D锚定视频预测深度的尺度与偏移，恢复目标物体的六维位姿序列，再在稳定刚性抓持假设下用夹爪与物体的相对变换生成末端参考；执行时另以真实物体位姿反馈检查偏离并回退waypoint。这把离线生成参考、几何标定与在线跟踪分开，不证明首帧仿射校准能消除后续深度漂移，滑移后也不能继续把原抓持变换当作正确状态。该实现仍依赖真实物体扫描/mesh、预训练抓取与pose tracker；有限四任务和改变过接口的baseline不授任意物体、完整任务或物理安全，pouring的终点判据也不等实际完成倒液。筛选连续失败后仍取末次视频不是通过验收；视频生成与重试、深度/位姿恢复、mesh制备、轨迹平滑、抓取和真实执行/恢复均计费，未披露的端到端时延不能由局部tracker声明补齐。标定、抓持或观测失配时，应停止推进并保留目标本体示教、重新标定与独立controller，而不是让生成画面的流畅性签发动作执行权。
<!-- source-family:SF-2025-ARXIV-2507-00990 -->

视频物体参考还可以先交给带假设的可交互场景，再训练修正baseline的动作消费者，而不只沿几何waypoint跟踪：由首帧真实RGB-D校准视频深度，生成并注册对象mesh、补背景/支撑，另由模型提出典型物性；随后在仿真中让PPO学习位置/旋转residual，与原抓取/规划command组合。[一条受限视频到操作分支](https://arxiv.org/html/2511.07416v1#S3)增加了可试动作与反馈，却不让首帧尺度、补全表面或类目物性成为真实测量。SDF仅罚对象顶点进入背景时，不认证正clearance、object-object或完整轨迹无碰撞；跟上生成物体pose也不保证语言任务、接触或实体安全。应共同保存真实观察/相机、视频与选样、重建/物性proposal、目标pose、baseline/residual及部署state估计，再分别验上游可处理率、已选场景内策略与真实闭环结果，不能把不同分母的成功率相乘。全部视频重试、深度/mesh/inpaint/pose与物性估计、仿真/残差训练、抓取规划和真实感知/安全回归均付费，免目标task实机示范不是零机器人先验或免适配。遮挡、物性、可达性或控制deadline失配时，停止未经验证的残差推进，保真实重观测、已验planner/controller与目标本体示教/接管，不由更高tracking reward或均值成功批准物理精确、全域zero-shot和生产安全。<!-- source-family:SF-2025-ARXIV-2511-07416 -->

当示教目标带有真实尺度时，还可只开放少数几何自由度做本体适配，而不整体缩放动作。[BifrostUMI 的受限接口](https://arxiv.org/html/2605.03452v1)只缩放 pelvis 与 foot 之间的竖向距离，再由显式 IK 将五个关键点目标转成 root position/quaternion 与29关节的 reference，交给独立的50Hz whole-body tracker。这把“适配哪部分运动学”与“怎样在动力学中追踪”分开，不保证任意目标都可达或接触安全。exact-v1 仅有 G1 两场景的定性展示，没有缩放或 IK 消融及成功率分母，不能认定该分工单独改善任务成功；当前目录的更多场景也不能补进 v1。标定、IK、示教及低层训练/跟踪均有成本，训练时恢复的本体状态与实机 encoder 误差也须分别验收；几何、支撑或可达性失配时，保留目标本体示教、显式重规划和已验收 controller，而不是以统一 reference 签发执行权。<!-- source-family:SF-2026-ARXIV-2605-03452 -->

但“目标到哪里”在多指接触任务中仍可能不够：人手与机器人手的关节、指长和自由度不同，直接映射关节轨迹会保留外形相似性，却丢掉决定抓取稳定性的接触次序。一条更窄的跨本体分支先在物理仿真中为人类示教恢复接触/力，再把“哪块指面在何时接触物体哪个位置”当作可迁移约束，由目标手的 retargeter 提议姿态、residual policy 修复动力学；实机冻结策略依据关节状态与物体位姿反馈发布动作。它将示教意图从特定手型的坐标中解耦，代价是接触恢复、离线优化、目标手适配和仿真到现实误差；接触位置错误或目标手不可达时，形式上满足 retarget objective 也不能保证物理安全。同构手型或简单夹爪任务仍可直接运动学迁移。作者实机只展示了关节状态与物体位姿反馈；在更高风险的精密接触任务中，是否需要增加触觉/力反馈及独立安全否决属于工程验收问题，而非该实验已证明的必要条件。公开证据限作者的手型、仿真和四项真实双手任务，且高迭代 retarget 是离线步骤，不能外推为实时通用 VLA。<!-- source-family:SF-2026-ARXIV-2609-24093 -->

若采集装置可以和目标手共同设计，也可用硬件约束减少每帧非线性 retargeting：令外骨骼与特定机器人手共享选定的关节拓扑、轴向和活动范围，再按关节置换/方向映射传递目标；同步保存真实机器人姿态、外骨骼命令与指尖触觉。代价从通用映射计算转为专用结构、标定、佩戴与传感同步，适用边界是这对 exoskeleton–robot 接口，而不是人手到任意机器人都同构。<!-- source-family:SF-2025-ARXIV-2512-00324 -->

[MILE 的受限采集与模仿对照](https://arxiv.org/html/2512.00324v1#S3)不把关节对应升级为完整 workspace、接触或安全保证。接触时 measured state 与发送的 target 仍须分别保存，低层控制可利用二者偏差施力；经时间平移补偿的 MoCap 误差也不能代真实闭环延迟。少量手型/任务上的触觉收益不总缩短完成时间，后版本任务人口不能回填原结果。机构/encoder标定、触觉与命令同步、示教、policy训练和实体回归全部计费；手型、关节范围、接触或时钟不合时，保显式retargeting、目标本体示教和可信controller，不让机械相似自行批准命令与状态互换或物理执行。

从单目示教恢复多指接触时，几何对齐与物理修正也可以分成不同的接纳步骤：先在全部接触帧拟合尺度和刚体偏移，再逐帧调整姿态、接触与平滑；映射到目标手后，先在仿真中检查固定步数内物体姿态能否保持，只对不稳帧进一步修正接触 wrench。[一条受限视频到策略分支](https://arxiv.org/html/2606.16436v1#S3)用这一条件避免把所有帧都视为同样需要修正，但保持姿态只是所设仿真试验的 proxy，不证明整轨迹动力学、机械臂可达或真实接触安全。Floating-base 手与刚体物体的支持也不能直接迁成完整机体条件。视频重建、几何优化、所有稳定性试验及被拒/修正帧、模仿与 residual policy 训练和闭环回归均计费；接触、摩擦、本体可达或观测失配时，保留目标本体示教、显式 IK/物理检查及独立 controller，不让较好几何拟合或局部稳定替动作提交签字。

<!-- source-family:SF-2026-ARXIV-2606-16436 -->

### 多执行器共享条件，不等于共享物理时钟

先区分这里的两类位姿：平面底座的位置与朝向可写成 `(x, y, yaw)`，属于 SE(2)；机械臂末端的三维位置与旋转属于 SE(3)。它们都描述刚体位姿，不包含速度、接触力或控制频率；共享任务条件因而不等于共享坐标或执行时钟。三维位姿与换参考系的矩阵约定见 [Modern Robotics §3.3.1](https://modernrobotics.northwestern.edu/nu-gm-book-resource/3-3-1-homogeneous-transformation-matrices/)，下节再把这个约定接到观察与 waypoint。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20894:start -->
移动操作进一步需要两个独立对齐合同：dual-camera observation 先在 SE(3) manipulation 与 SE(2) base motion
之间建立 cross-view anchor，异步 receding-horizon executor 再用当前 pose 匹配计划，只丢弃真正过期的 waypoint。
前者拥有坐标 proposal，后者拥有时序 proposal，安全控制器才拥有 action commit。该分支减少视角与执行延迟造成
的错位，却增加 calibration、状态匹配、计划缓存和 partial-replan 复杂度；论文未覆盖整机力控、重载柔顺与更复杂
非完整运动。任一对齐不可信时，应停止计划推进并回退同步重规划或保守控制。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20894:end -->

移动与操作也可保留两份独立生成policy，只共享视觉、语言、本体状态与阶段进度形成的条件，而不先把动作拼成一个decoder。[一条受限移动操作分支](https://arxiv.org/html/2512.04381v1#S3)把这份latent分别交给base与arm diffusion，再由各自低层controller消费；共享condition说明两路看到了共同任务线索，不说明两路动作已经在同一物理时刻相合。以窗口均值的配对相似和打乱负例训练协调，还可能丢掉窗口内次序，不能从平均embedding接近推出接触/避碰时序正确。<!-- source-family:SF-2025-ARXIV-2512-04381 -->

条件快照、阶段更新、两个生成器的动作坐标与chunk时钟，以及base和arm各自的执行频率必须共同记录；原受测高层10Hz、base低层50/200Hz与arm100Hz不是同一闭环速度。少量示教/两任务结果保留去协调项反而改善部分导航的反侧，某阶段完成、碰撞后仍完成或人类接管都不批准全流程安全；原低层reward符号与噪声日程未闭处也不补成执行recipe。多路训练/全部去噪、条件传输、控制等待及真实失败回归均付费。协调支持、时序或净质量不合时，保显式几何/同步短chunk、原独立controller与重观测/停机接管，不由共享latent或局部成功批准任意移动操作和实时安全。

移动与操作共用感知时，还可以把协同放进动作 decoder 的可见图，而不让两个输出 head 完全独立：操作分支先提出意图，移动分支读取它和共同视觉语言条件，再各自产生所属动作维度的 velocity，拼接后交给同一求解器。[受限空中操作分支](https://arxiv.org/html/2606.12859v1#S3.SS2)在意图传递处 stop-gradient，让移动损失不沿这条边回写操作分支；这只定义一条训练权限边，不隔离共享 backbone 的其它更新路径，也不从输出维度切片得到真实动力学解耦。

协同条件、梯度边与物理动作必须分别验收：全局语义或视觉代理单独加入可能退化，dense soft 专家混合也不意味着稀疏加速、真实接触已测得或任务天然只有三种状态。有限仿真中的整体改善仍保留任务分项反退，高安全代理分还可能来自几乎不行动。预训练、分阶段适配、多分支与全部专家前向、ODE 和完整闭环回归都付费；共享更新、条件支持或动作质量不合时，保留原单 head、较窄协同条件、同步短 chunk 与独立 controller/真实重观测，不由 detach、硬切片或较高综合分批准安全和实时执行。
<!-- source-family:SF-2026-ARXIV-2606-12859 -->

多本体共享动作模型时，还可把专家分工放到深度轴：边界层按action/state支持分配专家，邻层混合、中段共享，并让action消费者读取VLM各层条件。[HiMoE-VLA](https://arxiv.org/html/2512.05693v1#S3)以固定24D容纳异构动作，padding为零不等有效零命令，state validity与动作mask必须保留；shared中段也不证明expert正交或全部任务无干扰。主文top4与附录top8、flow方向记述未齐时只采用这份分责，不补精确routing/积分recipe；同条件KV可复用，不许跨新图/状态永久沿用。有限CALVIN/LIBERO和双机器人试次有分项反退，stage均值不等全任务成功，更多expert/topK亦非单调。预训/各本体FT、全部expert驻留、VLM与action去噪/cache和独立闭环回归全费；动作/时钟、支持或净质量不合时保本体专用policy、较窄共享/短chunk重观测及独立controller，不由统一shape、层级专家或较高均分批准任意本体迁移、实时SLO和物理安全。
<!-- source-family:SF-2025-ARXIV-2512-05693 -->

双臂适配也可以从已训单臂policy分出两份决策表示，而不从头训练一个整块双臂网络：共享视觉编码与动作decoder，复制两臂的VLM/本体读出，再让对应tokens通过jointattention交换信息。[受限TwinVLA分支](https://arxiv.org/html/2511.05275v1#S4)把共享语言/ego输入和arm专属wrist/proprio输入分责；共享prefix去重或FFN路由并不等两臂独立，新增另一臂K/V也会改变原softmax分配，重加权只是一项待验适配而非原表示严格保持。须共同绑定动作坐标/频率、左右身份、可见图与共享/复制组件；原文非FFN输出平均与参数平均说法未齐时，不补具体合并recipe。单臂预训、双臂示教/适配、双路状态/全部前向、动作采样与真实新旧任务回归均付费，有限成功与较小驻留不认证单臂能力无损、全链实时或接触安全。跨臂耦合、旧技能或费用失配时，保原单臂policy、已验整体双臂模型/显式协调与独立controller，短chunk重观测或停机接管，不由复制模块批准任意本体迁移和物理执行权。<!-- source-family:SF-2025-ARXIV-2511-05275 -->

移动操作的示教标签还应直接对齐执行器要消费的命令，而不是把机器人实际达到的状态当作人的控制意图。在一条[固定臂转四足操作的受限分支](https://arxiv.org/pdf/2610.32271v1)中，采集与部署共用同一低层后端：高层交付body-frame base twist、pitch reference、绝对arm joint targets和gripper开合意图，不预测leg joints；记录commanded velocity而非achieved velocity，夹爪被物体挡住后的宽度也不能替代close标签。绝对target避免把高层误差反复积分，却不消除跟踪误差或碰撞；相同11D数组更不表示相同执行时钟。Arm将整chunk交成multi-point trajectory以免频繁preempt，base另由keep-alive保持pitch、在inference间归零velocity；50Hz线程不是50Hz VLA，也不能把arm的缓存规则套给base。短chunk可能过早换计划，长chunk又会过期，所测中间horizon仅是该后端与示教频率的工作点。扩大grasp覆盖改善离线EE误差，新增push后共同grasp的夹爪准确率仍略退；push仅在含push的数据上属ID，不能称纯数据量scaling或旧能力无损。实机只有定性闭环，目标离开可操作视野与保守base placement仍失败。双臂遥操/相机与时钟制备、预训适配、完整推理等待、轨迹执行和真实回归均计费；label、控制时钟或覆盖不合时，保目标本体示教、原后端、较短已验计划与重新观察，由独立controller/人工接管，不由低离线误差或keep-alive批准物理安全和deadline。
<!-- source-family:SF-2026-ARXIV-2610-32271 -->

### 坐标系归一化是 Representation 到 Action Schema 的桥

相机、深度图、机器人基座与末端执行器各自拥有坐标系。把视觉 feature 与语言目标直接送入 action head，模型
可能学到训练场景中的隐式几何对应，却没有声明“这个点相对谁、以什么单位、由哪版 calibration 得到”。更稳健的
路径是先把 depth-derived geometry 变换到明确的 robot / end-effector frame，再与语义表示融合并生成 action：

```text
pixel / depth observation
→ calibrated 3D geometry
→ declared robot or end-effector frame
→ multimodal fusion
→ action schema
```

为避免把变换方向写反，约定 `T_{A←B}` 将 B 系坐标转换成 A 系坐标，由旋转 `R_{A←B}` 与平移 `t_{A←B}` 组成。对同一个物理点，有

$$
p_A=R_{A\leftarrow B}p_B+t_{A\leftarrow B},\qquad
T_{A\leftarrow C}=T_{A\leftarrow B}T_{B\leftarrow C}.
$$

例如相机系的三维点要交给 robot-frame 动作接口，必须使用 camera→robot 的外参，而不是直接复用同一组数字。这是换坐标，不是把看不到的表面补成事实；上述 [刚体变换约定](https://modernrobotics.northwestern.edu/nu-gm-book-resource/3-3-1-homogeneous-transformation-matrices/)也要求两边的长度单位一致。

把上面的刻度定为每格 1 cm。取一个只算水平方向的例子：相机轴与桌面轴同向，曝光时相机原点在桌面刻度 2，测得杯心沿该轴为 +35 mm。先换成 3.5 cm，再加 2 cm，得到 5.5 cm。若消费时夹爪中心已到桌面刻度 4，接口要的是沿同向轴的相对位移，就只剩 +1.5 cm；若要的是桌面系绝对目标，仍传 5.5 cm。把曝光后的相机位置代回旧帧，或者把 5.5 当成位移，都会让静止的杯子凭空移动。算例暂设杯子没再滑动，且只求中心对齐，不含抓取偏置和接近路径。

显式归一化降低 representation 与 actuator 之间的坐标歧义，但不会自动解决遮挡、深度噪声、外参漂移、动力学
或安全控制。Calibration revision、uncertainty 和失效 fallback 必须进入 observation identity；置信度不足时应退回
重新观测、传统 state estimator 或人工接管。固定相机、低精度操作且数据覆盖稳定时，隐式映射仍可能更简单。

历史云端计划的 waypoint 还必须绑定产生它时的坐标 anchor。当前机器人已移动时，executor 应先把历史 anchor 下的 waypoint 经 SE(2) 变换映射到当前 ego frame，再交给动作执行接口；更新 anchor 并不会校正真实 odometry 误差。历史计划、当前 pose、变换 revision 与动作可用时点需要一起进入 plan identity。<!-- source-family:SF-2026-ARXIV-2604-24086 -->

具体地，令 W 为世界系，E_a、E_t 分别为计划生成时和消费时的底座坐标系，带横线的点表示齐次坐标，则

$$
\bar p_{E_t}=(T_{W\leftarrow E_t})^{-1}T_{W\leftarrow E_a}\bar p_{E_a}.
$$

这与 [AsyncShield §III-A 的重投影](https://arxiv.org/html/2604.24086v1#S3.SS1)一致。若底座不转向、沿原前向已走 0.5 米，旧坐标中前方 1 米的静态 waypoint 在当前坐标中只剩前方 0.5 米；仍按 1 米执行就会多走。这里补偿的只是已估计的自运动，不会更新动态障碍或重新证明旧目标可达。

这增加 pose 同步、坐标变换与漂移检测成本；作者的 LiDAR 路径是 CMDP safety cost 配合 PPO-Lagrangian，不是已经实现的 deterministic hard veto。20 次/model 真机试验只支持披露环境中的受限结果；高风险部署仍应由独立工程 controller 持有 hard commit，pose 不可信或计划过期时停止推进、重规划或回退保守控制。

导航到locomotion之间还可插入持续工作的速度纠偏器，而不只在高层两策略间切换：先训并冻结loco，以距离/本体输入训练velocity transform，再让nav在两者共同执行上学习；历史LiDAR与proprio还可估计近障碍支持。[REASAN的有限分支](https://arxiv.org/html/2512.09537v1#S3)是nav→safe→loco→PD的串接，soft碰撞奖励、偏低距离训练和加倍高估损失不是硬CBF或每ray必保守。应保存180ray/范围与归一、15帧buffer/时钟、各冻结checkpoint及特权训练-v部署输入，独立核实际碰撞、进展与感知遗漏。Go2/Mid360/Orin的有限真机成功不能抹去低于.3m不可见物和后方快杆致跌倒，Hold仍有termination；每模块50Hz短测不签完整感知动作deadline。全部sim/传感器、三policy/估计器训练、buffer/定位、所有node与真机回归计费；估计、时钟或运动支持不合时，保已验保守速度/专用导航与独立stop/人工，不由模块名safe、低平均碰撞或串接结构批准零碰撞和开放物理安全。<!-- source-family:SF-2025-ARXIV-2512-09537 -->

历史 waypoint 之外，方向信念本身也要先随机器人朝向变换，才能与当前观察相加：把全景图上的目标响应保留为球面上的多候选分数字段，以有限阶球谐系数表示，再按已知旋转作用于旧系数、融合新视角的证据，是一条[受限显式几何分支](https://arxiv.org/html/2607.06165v1#S3)。这让语义检测与 ego-frame 状态传播分责，避免把 ERP 图像的接缝或像素平移误当三维旋转；但场的旋转闭合不使 VLM 分数成为校准 likelihood，相关视角反复累加也不自动得到独立 Bayesian 证据。仅有方向而没有深度时，平移的 parallax 与移动目标又不能只靠旋转旧场补偿；有限 bandlimit 还会平滑小目标并产生 ringing。一阶矩把多个候选压成单方向可能相消，直接归一 log-score 也不能继承概率矩、MAP 或置信度的资格，须将这些读出与字段表示分别核验。目标/参考帧、pose 时钟、球面面积权重、截断阶数与观察/融合版本应共同保存，计入所有 VLM 视角、投影/旋转与真实闭环回归；已知朝向或目标支持不可信、平移误差变大时，保真实重观察、显式 depth/metric geometry 与原独立导航 controller，必要时停机，不由有限 seam/方向改进批准真实目标确认、无碰撞或实时动作。<!-- source-family:SF-2026-ARXIV-2607-06165 -->

坐标对齐以后，几何还可以保留原 RGB 的像素栅格，而不是必须另开一条稀疏点云序列：用已标定深度把每个 pixel 提升为 robot-frame XYZ，再减当前末端位置，由独立的同构视觉 encoder 编码，与对应 RGB patch tokens 逐项相加。[受限的 pointmap 对照](https://arxiv.org/html/2607.11498v1#S3)在相同 depth、内外参与训练配方下，支持先做坐标变换而非只给模型几何 cues 的局部选择价值；这不证明网络不能学习变换，也不让不同相机的遮挡/可见点集成为同一观察。减末端位置只重选原点，并未按末端 orientation 旋转，不是任意三维等变；栅格加法优于受测 concat/固定点预算的结果，也不证明全部点云消费者都差。保相同 token 数仍增加 pointmap 制备与第二 encoder，标定/深度、额外训练和真实闭环回归都付费。有限单 checkpoint、任务与相机位置实验仍有反退，不能认证相机数/FOV改变、缺深度或外参漂移下同样鲁棒，更不以控制频率代完整 deadline。几何资格、对应栅格或净质量失配时，保原 RGB/已验几何接口、重标定与独立 controller，不由逐项融合或较高成功率批准完整空间真值和物理安全。

<!-- source-family:SF-2026-ARXIV-2607-11498 -->

坐标选择还可以进入同一次action denoising，而不先让多个frame各自生成终点再平均：维护一条canonical noisytrajectory，将它变到各frame，让多个expert预测noise，再把noise向量变回canonical融合后共同更新。[受限multi-frame分支](https://arxiv.org/html/2607.11884v1#S3)用旋转矩阵前两列作orientation channels，使任意带噪三维向量也可直接左乘frame rotation，不先orthogonalize丢掉中间状态；position的换frame含平移，noise作为向量则只作线性变换。这里精确的是指定坐标接口，不是任意frame下独立zero-meanGaussian diffusion路径都等价，也不由共用轨迹或router权重认证动作mode正确。训练须把共同canonical目标、各expert辅助noise监督和proprioception变换一起保存，低权重专家仍需支持，手工frame集合与准确pose也仍是前提。有限任务中uniform ensemble可反胜router、部分single-frame仍更好；实机少了未记录的baseframe，不能把另一配置的平均收益当全面无损。全部多expert/router/辅助训练、frame变换与每步去噪、视觉/状态、低层IK和独立实机回归均付费；frame退化、标定、质量或deadline不合时，保已验单frame、原动作schema和可信controller/停机，不由几何一致、较高均分或5Hz接口批准任意迁移、免费ensemble和物理安全。

<!-- source-family:SF-2026-ARXIV-2607-11884 -->

当几何来自相对尺度的foundation pointmaps时，还可把重建与camera-to-robot标定放进同一优化，而非先固定视觉位姿再补外参：用3D匹配/2D回投约束场景，用机器人相对运动约束每camera的尺度与外参，并以刚性安装关系连接多camera。[Calib3R的受限比较](https://arxiv.org/html/2509.08813v1)支持这条桥；无视觉overlap时不能擅自共享尺度，静态场景、同步刚性与可靠运动测量仍是条件。联合loss不创造可观测性：平面运动的z仍需另用地面/高度信息后标定，少roll/pitch也会退化；foundation confidence与低重投影误差不是metric真值或安全证书。编码/匹配、图构建、joint优化、运动采集与地面分割/回投都计费，部分pattern方法的translation仍更优；运动激励、尺度或观测不足时，保留pattern/depth与分阶段标定、重新采集和独立controller，不从少图成功外推任意场景实时全6DoF。

<!-- source-family:SF-2025-ARXIV-2509-08813 -->

共享神经策略还可先在每个agent的局部frame中计算，再把局部动作变回世界坐标；这里需要验证的不是坐标名字相同，而是frame选择是否随所声明的场景变换协变。[受限平面群控分支](https://arxiv.org/html/2509.14431v1#S4)用速度方向与指向团队质心的关系选轴，再以role内graph表示和pool得到局部动作。速度为零时回退固定global轴、共线时sign取零，都会使无条件等变或可逆frame的推导失效；反射还不能混称SO(2)旋转，原式与锐角说明亦不闭，不宜自行补一个epsilon成为控制recipe。团队质心在遮挡观察下是否可得、每个role的成员支持、frame/动作回映和更新时钟须共同验收；pool后维数不随N改变，只提供可接不同数量的接口，不证明任意团队大小都泛化或attention费用恒定。局部多seed模拟与三次改高度/暂停条件的实机演示也不授碰撞安全。全部状态通信、frame/graph计算、训练/多N与真实动作回归均计费；frame退化、信息权限或控制条件不可靠时，保原观察、已验局部controller、重新估计或停机，不让几何不变性代签可执行动作。

<!-- source-family:SF-2025-ARXIV-2509-14431 -->

不易为每个场景稳定选择唯一局部frame时，还可把有限旋转群保留到表示接口，再按消费者分流：多份旋转图像经视觉编码与逆patch/群通道对齐，组平均的条件供冻结语言骨干读取，保留变换通道的特征则与相应坐标下的状态交给新训练的action head。[受限旋转VLA分支](https://arxiv.org/html/2606.19784v1#S3)用这种不变语义条件与等变动作读出隔开两份责任，不要求语言模型输出跟随图像旋转；但冻结VLM不等整个policy精确等变。有限网格上的C4理想变换、C8近邻patch映射和连续SO(2)不是同一保证，状态、采样noise、wrist视图与动作回映也必须满足同一作用；任一环节失配，都不能由actor层的代数推出整机关系。完整分支在部分任务不及actor-only，更多旋转视组还增加延迟，不采用无条件八倍样本效率或任意3D等变保证。多路编码/峰存、组聚合、actionhead训练与原语义/真实闭环回归全付费；对称假设、视图/坐标或净收益不足时，保原VLM/direct actor、明确augmentation或可信局部frame，由真实反馈和独立controller验收，不让几何一致替安全与泛化签字。

<!-- source-family:SF-2026-ARXIV-2606-19784 -->

坐标对齐以后，还须对齐传感器实际产生的采样测度。模拟 mesh 上均匀的表面点，不等于真实 mask 经 depth 回投得到的像素点：远处或斜向相机的面元占更少像素。[一种受限几何桥](https://arxiv.org/html/2605.03846v1#S3.SS2)先剔除背面与视野外点，再按 solid angle 加权求 PCA 的质心与主轴，以质心及三轴正负端点构成七点接口；真实侧对可见像素回投点作同类统计。新增的是按观察生成过程修正模拟统计，而不是只把两侧张量改成同形状。低频视觉再经 ego-motion 补偿与短期运动估计供高频 controller 消费；预测出的50Hz状态不是50Hz新观测，遮挡历史也不是当前事实。

这条桥仍有适用边界：原文没有单独移除 visibility/solid-angle weighting 的对照，整体任务结果不能证明它已消除 sim-to-real gap；mask/depth 偏差、遮挡及近重复特征值下的轴不稳定仍须验收。实机仅三任务各十次，限平面与局部 visual servoing；部分 TCN 消融反而更好，不授通用 open-world、与 teleop 等效或物理安全。初始化还使用外部 VLM API，不能把 onboard 跟踪写成所有语义计算都在端上。API、mask/depth、PCA、VO/滤波、训练与真实反馈均付费；几何统计、相对运动估计或频率失配时，保留已标定的显式状态、重新观测与独立 controller/停机接管，不由七点表示或高频估计批准动作。<!-- source-family:SF-2026-ARXIV-2605-03846 -->

#### 接触是实测反馈、预测条件，还是给人的提示

接触反馈还可来自触觉，而不让低频视觉 chunk 开环跑完：将当前触觉语义 prior 与 coarse-to-fine 未来触觉预测共同送入混合 controller，以真实触觉高频修正低频 VLA 动作。[受限接触任务对照](https://arxiv.org/html/2606.31723v1)的 tanh 仅限残差幅度，不证明接触稳定或安全，生成触觉 CoT 亦非接触真值；长预测窗会退，USB 单任务消融不代全部任务因果。四 A100 训练/5090 部署、RealMan/DM-Tac 与温和人为扰动/每 setting 50 trial 不授任意 sensor 高速控制。触觉标注/预测、混合 controller 与实机回归均计费；预测、sensor 或接触预算失配时，保留真实反馈、更短 chunk 和独立安全 envelope，不由更高 SR 批准放开控制。<!-- source-family:SF-2026-ARXIV-2606-31723 -->

触觉也可能是模型给人的输出，而不是机器人获得的新观测。面向VR或遥操作，可把飞行速度与方向力/振动强度放在同一动作向量，分别交飞行控制器与人机触觉装置；视觉中的虚拟表面只提供合成触感的条件，不是该表面已被真实接触的传感证据。模型更新率、机器人低层servo和人的感受/反应时钟因而要分开，两个执行器还须各自验坐标、幅度、延迟与失效处置，不能由向量同步输出批准共同安全。

[VLH的有限桌面/VR对照](https://arxiv.org/html/2508.01361v1)将三维速度与三维方向力、振动组成7D，OpenVLA适配后在INT8/RTX4090服务器通过API约4–5Hz提出控制量；这不是飞控闭环也不证明真实触觉反馈或任意飞行稳定。有限示教/参与者和统计口径冲突不支持普遍人因收益，联合成功约57%也不能按平均效率消除失败。全部双视图同步/标定、飞行与触觉示教、适配/量化、网络与两装置执行、人因及物理安全回归均付费；感受、坐标或deadline失配时，保已验低层controller、独立人工接管与较窄/关闭触觉输出，不由流畅触感或较快建议批准接触真值和自主航空安全。

<!-- source-family:SF-2025-ARXIV-2508-01361 -->

不先预测未来触觉时，还可以把示教的关节状态与当前接触信号绑定成关联索引，再从时间错位的状态memory读出后续动作：joint population编码与force脉冲率二值化后作bipolar逐元素binding，接触方向另经三维变换，query相似度经softmax混合未来state。[一份受限触觉记忆提案](https://arxiv.org/html/2512.07032v1)改变的是示教序列的表示与消费，不是自主目标规划或已识别的动力学控制器。三维旋转后可为实数，不能称全链二值、自动正交无损或指数实测容量；传感patch/关节坐标、编码维数/轴归一、同步配对、memory时移与输出坐标必须一同保存。Soft权重可能混合多条示教，所得状态不必可达，连续人工接触下的演示也不等未知任务自主稳定。全部传感/示教同步、编码/旋转、memory驻留与扫描及motor控制回归均费，未有匹配质量/存储/时延对照不授硬件省能。接触、关联或动作支持失配时，保较窄示教、真实proprio/touch、显式controller与停机接管，不由成功读出或相似度批准安全compliance和通用VLA能力。

<!-- source-family:SF-2025-ARXIV-2512-07032 -->

未来触觉还可以与动作共同生成，而不只作为另一个controller的外部预测：用模态专属experts联合推进flow，让action读当前visual anchor及去噪中的tactile状态，部署时省去未来visual输出，却仍保留未来touch预测。[受限三模态分支](https://arxiv.org/html/2607.02503v1#S3)因此改变训练与部署的可读支持，预测触觉不是新传感读数，不能从删去未来视觉误称整条未来生成都已移除。接触条件的attention hinge只作为训练辅助，key支路detach也只限制这条直接梯度，既不保证所有共享参数不变，也不是runtime接触硬门。应保存三路codec/expert、visualanchor/真实tactile时钟、可读mask、joint生成与cache控制模式及action接口，分别验预测、真实接触后的任务完成和partialcredit；少量专用任务结果不认证纯模态因果或未知物体鲁棒。全部预训/编码、三路训练与去噪、缓存/传输和controller实机回归均计费，传感30Hz不替完整闭环deadline；预测、接触支持或净费用失配时，保当前真实touch、较短动作chunk、持续/已验contact条件融合与独立controller，不由attention热图或平均分批准安全接触。
<!-- source-family:SF-2026-ARXIV-2607-02503 -->

传感器的安装位置还可能改变动作本身的可达性，而不只改变送入encoder的视野：同一机械本体与控制条件下，手边相机可观察近处，却也会挡住低物体的接近姿态或碰到桌面；把相机移到头部可解除这类实体干涉，同时又引入衣物背景、遮挡和语义混淆。[一项受限安装对照](https://arxiv.org/html/2509.04324v1)保留了这两面的局部反证，不把位置变化全归为detector更准确或原视角已过时。像素/深度必须经明确坐标变换才能比较物理距离，检测连续稳定亦不等真实抓取意图或安全；原距离/仲裁约定未闭，不照录完整控制recipe。健康参与者、指定对象与研究者配合不授患者或任意日常环境，部分物体换视角反退，冲突的OVD表文也不拿来证明量化优势。安装/标定、本体可达空间、detector/ASR、网络和控制反馈须共同绑定并计全部回归费；接近路径、可见性或deadline失配时，保留已验证的安装/显式观察、独立controller与人工或停机，不由更好平均完成率批准物理执行。
<!-- source-family:SF-2025-ARXIV-2509-04324 -->

指端传感也可用同一图像同时承接近场外观与接触变形，而不简单叠两份独立sensor：透明elastomer与常亮照明允许看外物，keyline markers经跟踪提出形变，再把原sensor图像、marker和wrist/proprio共同交动作模型。[TacThru的有限分支](https://arxiv.org/html/2512.09851v1#S3)以牺牲传统接触depth换可见性，不是无损双模，marker位移也不是独立force/接触gold。两路共享producer可共错，应绑定安装/材料、照明/标定、marker对应与失效、时间戳和各输入角色；图像中仍有markers的所谓视觉支路不能冒完全无tactile线索。有限五真任务的成功与6.08ms marker处理不认证完整双encoder/扩散/servo deadline或对象持出泛化，遮挡/纹理与depth损失仍保留。全部fabrication/校准、Vive同步、跟踪/双图编码、示教/训练及独立真实effect回归计费；对应、光照或动作支持不合时，保专用触觉/外部camera、可信proprio与原controller，必要时重观察/停机，不由高检测数量或多模态attention批准触觉真值、完全融合和物理安全。<!-- source-family:SF-2025-ARXIV-2512-09851 -->

视频、触觉和姿态可在同一时间窗成对学习，却不因此共享同一份观测事实。[受限配对研究](https://arxiv.org/html/2512.16842v1#S4.SS3)中延长视频窗会改变可消费的时间支持与等待，另加姿态则改变可用的输入信息；长窗得分或某轻量触觉编码器的优势，不能作为从视频精确重测触压的验证。应分别保每种传感器的真实时标、同步误差、可见域与自身校准，测缺模态、不同窗及外部真实接触目标。同步、驻留、编码、训练和全链回归均付费；若没有可靠同步、独立标签或时间预算，保原传感与未知状态，不由跨模态命中或更小分辨率证明可以移除传感器。<!-- source-family:SF-2025-ARXIV-2512-16842 -->

相机变化还可发生在训练资料的采集条件，而不先交给部署policy控制：保持机器人base不动，混合多固定视角（每episode内静止）与连续移动视角的示教，并独立改变物体位姿，减少同一像素位置总对应同一动作的捷径。[受限采集混合对照](https://arxiv.org/html/2607.02322v1#S3)要求把视角变化与物体分布一起记录；较好的位置OOD表现只支持该训练人口，不证明模型内部形成了完整空间关系，也不等学会主动移动相机或从遮挡恢复。动态比例增加不是质量单调旋钮，不同架构与任务可能需要不同mix；额外抓取、帧数、时长和辅助数据又使相同episode数不等采集/训练同费。相机轨迹/标定、objectpose、固定/动态配额、base与动作时钟须共同保存，分开验新相机、新物体位置及两者同时变化，避免只对一个均分选通用比例。采集/示教、全部encoder/策略训练和真实失败回归均计费；分布支持、物体/视角绑定或净预算失配时，保已验固定相机/较窄mixture、更多目标条件示教与短程重观测，不由moving标签或一个最佳比例批准主动视角控制、任意迁移和物理安全。
<!-- source-family:SF-2026-ARXIV-2607-02322 -->

同样的道理适用于点跟踪监督：模拟器能廉价给出稠密轨迹，但均匀抽点可能让大多数查询落在静止背景，而部署要追的是相机移动、物体运动和遮挡中的点。应按相机内外视角、位移和可见性检查训练样本与真实消费者是否匹配，再用真实视频比较追踪，不只增加合成帧数。[RoboTrack 的对照](https://allenai.org/papers/robotrack)中，两种跟踪器在模拟与实拍上的相对次序反转；改变采样的收益也未迁移到所有真实基准。多个条件同时变化，不宜归因于单一位移指标。合成监督仍适合补难采场景，但真实标注、遮挡恢复与后续控制回归另外付费；如果跟踪失败会影响动作，必须以重新观测和独立控制验收兜底，不能凭离线点分数签发执行。<!-- source-family:SF-2026-AI2-ROBOTRACK -->

### 几何先验如何进入表示、监督与动作读口

拿掉深度传感器，下面几种方案会在不同地方断开。几何只作训练标签时，线上前向仍能运行，缺的是现场校验；几何是每次动作的条件时，少了一路输入；若要把预测像素转换成米制抓取点，失去的则是把一条视线确定为一个点的尺度信息。先按这个区别找出要验收的接口，再比较用哪种网络。

已有几何先验还可通过 learned feature 接入动作模型，而不先转成米制 waypoint：让冻结 geometry encoder 读取当前多视角图像，将其 tokens 投影到动作条件维度，再用语言与视觉 hidden states 的全局语义摘要逐位置、逐通道调节融合比例；原语义序列与这些融合 tokens 一起进入 action expert。最终层读取与逐层读取需要不同的 gate placement，几何提取却可以在各层间复用。这个接口适配的是 action conditioning，不提供已标定的实际坐标或物理真值。<!-- source-family:SF-2026-ARXIV-2603-24393 -->

增加 3D features 并不意味着融合越早、越宽或越频繁越好。[相同骨干的受限九接口对照](https://arxiv.org/html/2603.24393v1)中，有的融合提高 in-domain 平均值却明显损伤 real-to-sim，有的任务在总体改善时仍退步；把 features 换成零或噪声也不单独证明收益来自真实三维因果语义。Geometry encoder、额外 tokens、attention/gates 与训练都付费，冻结和稀疏复用只减少其中部分成本。任务条件、表示或资源不可靠时，应保留原语义 policy、已校准的显式几何与短 chunk 重观测；controller 仍独占可执行性、deadline 和安全验收，不让融合 gate 签发物理授权。

若外部grounder已经给出目标mask，还可保留原RGB入口，把mask交给独立Side-CNN，在视觉encoder的中间feature上直接相加，再让动作网络共同读取原指令与本体状态。[受限少示教融合对照](https://arxiv.org/html/2606.25360v1#S4)区别这条路径与像素overlay或额外输入channel；RGB与旁路仍联合训练，保留输入形式不等冻结旧权重、几何真值或原能力无损。有限对照支持这一融合位置选择，不能把未有独立数表的gate过拟合解释升成所有门控必坏，也不能说early fusion必然破坏预训。目标名称先由LLM提取、每次图像再由SAM分割，mask噪声、反光/透明/遮挡和错误语义都会进入动作条件；实机无language的DP基线也不是同信息资格的语义对照。换随机化训练与测试人口时两方法都大幅下降，部分任务与其他policy反胜，不由平均值认证普遍解耦或更强OOD。名称解析、全分割/resize、Side-CNN与RGB训练、全部示教/去噪和真实闭环均计费；policy更新频率与低层插值频率分账，上游同步延迟仍限制动态反应。Mask、目标身份或deadline失配时重观测，保原RGB/已验融合与专用controller，必要时停机，不由更清晰空间提示批准可执行性和物理安全。<!-- source-family:SF-2026-ARXIV-2606-25360 -->

几何也可以只通过辅助训练进入策略：先从RGB轨迹估计相对深度，训练并冻结VQ码本，再让depth expert预测离散tokens，与action目标共同塑造表示。[QDepth-VLA的受限分支](https://arxiv.org/html/2510.14836v1#S3)用注意力mask约束深度与动作的信息流，不要求部署取得真实深度图，却仍受伪标误差和辅助目标竞争影响；去掉depth loss后部分任务反升，不能把平均提高解释为处处几何更准。码本、深度producer、mask与loss权重共同版本化，伪标生成、额外支路、训练和动作回归全计费；米制几何、真实task或净质量不足时降低/关闭辅助项，保可信传感器与原action路径，不让深度重建图或少量实机trial代替闭环安全验收。

<!-- source-family:SF-2025-ARXIV-2510-14836 -->

不读出显式深度时，几何teacher也可只监督action模型的内部image tokens：将最后层视觉hidden映到冻结多视图teacher的pool/末帧features，以对齐loss和action CE共同更新策略。[GLaD的有限分支](https://arxiv.org/html/2512.09619v1#S3)不要求部署取得真实3D标注，却仍支付teacher/动作底座预训和后训练；teacher latent不是在线depth或独立真实空间证据。应绑定实际历史帧而非名义序列长度、teacher/checkpoint/层与pool、投影/loss和可训练范围，分验动作、真实几何与原能力。相同Bridge数据仍可能从额外已训checkpoint起步再长训，不能称所有预算相同；LIBERO平均改善并未消除Spatial反退，位置/组合OOD仍可接近零。全部teacher特征、底座与适配/选参、完整推理和独立闭环回归计费；几何监督、任务支持或净质量不合时，保原action训练、可信显式sensor与较弱辅助项，不由attention聚焦或平均成功率批准已形成真实空间因果、通用组合与真机安全。<!-- source-family:SF-2025-ARXIV-2512-09619 -->

没有成规模机器人的3D示范时，还可先从人类视频制备空间与运动监督，再让机器人单独学习消费，而不把人的手腕轨迹直接当robot action。将估计MANO手位与pointmap按可见关节的深度比定尺度，构造空间QA和离散腕位移tokens，再让semantic query跨读spatialencoder、预训融合/语言接口，最后以robot state和action queries适配flowhead。[SpatialAwareVLA的受限分支](https://arxiv.org/html/2512.13080v1#S3)把人类先验与本体控制分开；单一全局scale不修所有几何畸变，MANO、depth、框和teacher标签还可共错，空joint/零深度或零位移也须明确处理。应保存相机/scale、human标签与两encoder、各stage可训练范围、robot示范和实际controller，分别验空间QA、动作迁移与完整任务。人类预训无robot数据不等后训免robot示范，较高subtask进展也可伴更低全任务成功；有限桌布/笔色变化不授任意本体/环境。全部人类数据/拟合校准与teacher、双encoder/多阶段、机器人示范/flow采样和独立控制回归均费；几何、动作支持或净预算失配时，保可信显式sensor、原语义policy/目标本体示范和短chunk重观察，不由平滑手轨迹、oracle训练方向或更高局部均分批准真实空间因果与物理安全。<!-- source-family:SF-2025-ARXIV-2512-13080 -->

空间监督也可保留到运行时，让模型先提出带深度的轨迹，而不是把所有几何信息压进动作头。[RoboTracer的受限分支](https://arxiv.org/html/2512.13660v1#S3)使用已有空间编码器与量尺监督，在训练中分别核对空间读数、端点与轨迹；中间读数通过仅说明列出的量在容差内，不表明模型内部每一步因果正确。输出的像素坐标与深度仍要结合相机内参、米制尺度和外参才能落到机器人坐标。更重要的是，同一trace的不同消费者未必都应信任这份深度：示例用预测深度提出空中路点，但抓放改读经标定的真实点云及专用抓取接口，并不由模型深度直接生成接触动作。应分别保留观察时刻、坐标系和每段深度来源，以及实际控制与反馈。有限RGB实验支持中间监督对离线轨迹的局部改善，但评分容许一定点云重叠，不能充当整本体避碰或接触保证；附加深度与内参的结果也不是同输入比较。模型调用频率并非控制器deadline。全部几何标注和先验、模型训练与两个消费路径、标定和真实闭环回归都计费。尺度、视野或末端状态不可信时，保可信RGB-D、短路点重观察和独立controller，必要时不执行，不能让较高过程分批准整条真实轨迹。<!-- source-family:SF-2025-ARXIV-2512-13660 -->

几何还可只在训练期作为带历史的额外输入，再在部署删去整条几何与辅助 head：冻结多视角几何 encoder，维护按视图更新的 FIFO，将选中视图的几何条件交给融合 token，并用未来末端轨迹与重构目标训练保留下来的二维动作路径。[SwiftVLA 的受限分支](https://arxiv.org/html/2512.00903v1#S3)不同于部署仍读几何的融合，也不同于只加一个深度预测 loss；训练虽只消费部分几何输出，其他视图仍先支付编码和缓存更新。<!-- source-family:SF-2025-ARXIV-2512-00903 -->

删支路后的输入资格必须单独验，训练期额外几何不成为线上可见状态，也不保证所有任务等质。原同权重移除几何仍有成功率下降，Jetson 上相对更大模型的倍率又不等相对同尺度 SmolVLA 的速度。全部几何预训/缓存、辅助轨迹/重构训练、实际剩余二维路径、controller和真实闭环回归都计费；遮挡、动作或deadline失配时，保真实几何/原较完整策略、短 chunk 重观察与可信 controller，不由较小模型或去 head 批准无损几何能力和安全。

若辅助信号来自生成的机器人视频，还须先区分哪些监督在生成过程中有可信来源。不能仅因画面像真实示教，就从合成像素反推低级 pseudo-action 并与真控制标签等权混用。一条受限分支从源人类视频经姿态、重定向、仿真和相机投影独立取得未来2D末端waypoint，用它监督生成画面的视觉表示；动作head则只由真实示教训练，并在真实动作微调时保留由本体状态投影的waypoint辅助目标，避免先学的空间表示被动作梯度冲掉。[GRA的受限真机对照](https://arxiv.org/html/2606.24448v1#S3)只支持这种监督路由与持续anchor，不证明任意生成器都保留几何或永远无法产生可靠控制信号。三项桌面任务匹配的是数据预算，新增预训练并不免费，也不能把整栈成功率差全归路由；视频生成、姿态/标定、两阶段训练与真实闭环都计费。几何来源、时序配对或真实控制数据不足时，保留原真实示教与已验policy，不让视觉逼真、空间probe或辅助loss签发控制真值与物理安全。

<!-- source-family:SF-2026-ARXIV-2606-24448 -->

运动模型若先用标注路径点训练，它在实际请求中改读自产路径点时会面对另一份条件分布。应把路径点是否可靠、下游如何消费不确定输出与动作真实效果分开。[受限双阶段对照](https://arxiv.org/html/2512.16907v1#S4)中，联训只改善所测粗路径误差，按参考真值从更多候选中挑最好不能作为部署选择成绩，路径点支路计时也不含完整预测。训练与验证须保存标注或预测来源、时刻、候选数和真实评估；标注、全部读口与候选、失败和独立验证均计费。协同或时间支持不合时保已验条件、独立选择与重新观测，不把预测或离线最优候选交作真实动作资格。<!-- source-family:SF-2025-ARXIV-2512-16907 -->

若高层先交付几何waypoint，低层也不必只按插值执行：可以让独立action expert同时读取当前本体状态、guidepose与实时局部pointcloud，经MLP/PointNet编码后条件生成连续动作。[这一受限几何桥分支](https://arxiv.org/html/2510.03896v1#S3)先屏蔽点云预训轨迹映射，再开启点云、用含环境观察的示教适配expert，把高层目标与执行时的局部观察接到不同consumer；它不是前段把geometry tokens融合进VLM的同一接口，也不从共享waypoint获得任意joint/API兼容。部署冻结的只是已经训练过的expert，高层仍经SFT，零样本复用不能抹去预训/本体适配或认证原语言能力保留。坐标/标定、状态和点云时钟、guidepose版本、expert及低层控制须共同验收；PointNet条件不是已证充分状态，局部噪声/深度/目标变化仍可反退，20Hz控制环也不表示完整高层生成达到相同频率。视觉与轨迹制备、两个阶段的全部expert训练、高层适配、每轮条件编码/去噪及真实闭环都付费；观察失配、目标不可达或总时限不合时，保目标本体示教、较短计划、显式几何/原action head与独立controller，必要时停止，而不由冻结权重或更高平均success取得物理提交权。<!-- source-family:SF-2025-ARXIV-2510-03896 -->

高层轨迹也可先栅格化为动作条件，而不逐waypoint交给低层插值：把子任务轨迹按到访顺序写入固定6³voxel，再用3D CNN编码，随当前观察送给diffusion policy；训练条件来自示教轨迹，部署条件则来自VLM提出的轨迹。[VLM-TDP的受限分支](https://arxiv.org/html/2507.04524v1)由此分开轨迹生产者与动作消费者，但有限网格会丢细节，同格重访的覆盖不能表达任意自交顺序；固定相机/坐标与遮挡补平面也不认证真实几何。应保存网格、到访写入规则、子任务与开闭事件、两种轨迹来源和实际执行horizon，分别验条件分布差与真实闭环。周期测试后选最高checkpoints不是独立最终评价，局部任务和整episode仍有反退，实机TDP栏不能充独立VLM-TDP结果。示教、VLM/API、投影/标定、全部训练/选点、去噪与真实重置回归均费；空间支持、轨迹或控制预算失配时，保可信示教条件、较短计划/原policy与独立controller，不由高层栅格或单步成功批准物理安全。

<!-- source-family:SF-2025-ARXIV-2507-04524 -->

跨环境时，也可先保留辅助读出、调整特征生产者，而不立即重训动作消费者：让原深度decoder保持固定，以新域图像的辅助目标适配视觉encoder，再把其特征接回原导航policy。[DUViN的受限分支](https://arxiv.org/html/2509.02983v1)把深度任务适配与动作消费分成两次验收；辅助深度误差下降或特征维度相同，均不证明原policy已获得相同语义、米制几何或安全动作。示教仍由规划器和动力学控制生成，目标方向、初始高度reference、相机标定与低层速度controller也不能因不在线输出深度图而省略。有限模拟和水槽试验有反退，成功率还允许轻碰、碰撞均值只在成功人口统计，不能代签零碰撞或任意海况；部署继续旧动作等待新预测，也不提供完整freshness与deadline保证。深度预训/域适配、示教、两阶段训练、去噪、通信与真实反馈全部付费；表示、参考或控制时限失配时，保留原policy、可信观测/重新标定、较短动作窗口与独立controller或停机，不由辅助任务分数批准物理提交。
<!-- source-family:SF-2025-ARXIV-2509-02983 -->

若已有同一任务的source与target示教，还可在参数更新层尝试扣掉共同任务成分，而不让一次新域示教独占整份多任务policy：从同一base各适配一份source/target模型，求两份weight delta，以截断SVD的重叠子空间过滤source delta，再从target delta中减去它、按alignment与外部强度缩放后加回原base。[受限domain-arithmetic分支](https://arxiv.org/html/2607.00666v1#S5)因此依赖同task配对、source数据权限与兼容的权重/动作接口；几何对齐和prototype加和不证明唯一任务—域解耦，也不授权任意跨本体直接相加。LIBERO设置是每scene一条target示教，source/target两次FT、SVD与rollout选参都付费，不是整个域只需一次免费更新。主文称强度.8跨设置固定，附录却区分viewpoint.8、visual perturbation.6与跨本体.4，必须保实际配置/搜索身份，不能拼成统一部署recipe。大视角仍失败，跨本体少量任务也不证原多任务能力全保；配对、差额/谱与尺度、全部训练/搜索及真实控制回归均需验，支持或质量失配时，保原policy、较窄domain adapter/目标本体示教与独立controller，不由one-shot或权重相减批准物理安全和无损迁移。<!-- source-family:SF-2026-ARXIV-2607-00666 -->

感知跨域稳定以后，还须检查目标是否真的被下游消费。若成功示教中的目标与视觉线索总是共现，模型可能识别出一个可停位置，却忽略本次要求的是哪一个；冻结通用视觉encoder并不能消除这条捷径。可在训练中扰动目标pose、同步重标目标segmentation，并交替使用原数据与重标数据，再用目标条件调制BEV特征送给轨迹生成器。[DINO-Diffusion的受限分支](https://arxiv.org/html/2510.20335v1#S3.SS2)由此把视觉域适应、目标条件与动作监督分开；新目标标签不自动为原轨迹授予到达新目标的真值，几何一致性和实际闭环仍需独立检查。只给segmentation可提高局部成功率却损位置/朝向精度，planner与controller同时替换也不能把全部收益归于diffusion。原证据主要来自CARLA与重建场景的Gaussian-splatting仿真，真车部署仍属未来，不由模拟OOD或离线feature稳定批准物理安全。目标增广/标签、感知桥、完整策略训练、去噪与控制回归均计费；目标对应、可达性或精度失配时，保原目标本体示教、显式目标/几何接口与已验controller，重新观察或停机，不让较强encoder或更高聚合成功率自行决定动作提交。

<!-- source-family:SF-2025-ARXIV-2510-20335 -->

感知到动作的桥还可分别训练可用的框分数与不同读域的trajectory queries：让模型自己的预测框再接受离散IoU监督，与类别分数共同供选择；另以四组query分别直接读取ego、PV、BEV或完整条件，部署选完整分支。[Percept-WAM的受限接口](https://arxiv.org/html/2511.19221v1#S3)不把IoU当真实成功概率，也不使直接attention mask消除共享主干和BEV中的间接视觉信息。自产框人口/匹配与分数训练、各query可见性、传感初始化和实际动作consumer须共同绑定；最佳NAVSIM运行另以密集轨迹词库和规则score模仿训练、部署筛较小词库，不能把它的全部收益归连续query回归或更强感知。LiDAR初始化亦不与camera-only同权限。分项AP、几何和轨迹仍可反退，局部grid解码倍率不等感知到动作的净时限；近帧直接读取/位置刷新也不认证完整历史KV精确等价。全部传感与预训、感知/置信及轨迹训练、词库/规则标签、周期refresh和完整动作选择与独立控制回归均计费；分数、状态支持或净质量失配时，保原可信感知、较完整历史/专用planner与独立controller，不由更高代理分或较快子模块批准物理状态、原生可靠性和实体安全。<!-- source-family:SF-2025-ARXIV-2511-19221 -->

学得的depth也可不进入动作网络，而作为固定virtual sensor交给原几何SLAM：对静态keypoints附预测depth，借instance mask排除部分动态点，再由既有tracking/mapping处理。[DropD的受限分支](https://arxiv.org/html/2510.06216v1#S3)保留模块接口，却把depth尺度、裁剪与误差时序带进序列估计；单帧RMSE较小不保证轨迹ATE更小，oracle逐帧缩放也不必改善该consumer。跨帧CV只量离散度而非自相关，方差和含协方差不证明它们都为正；模型/裁剪共变的局部结果不能独归时间稳定性。所有预训练制备、depth/mask/keypoints、标定与clip搜索、同步和后端优化均计费，frame平均吞吐不签动作deadline或物理安全。尺度、静态支持或域移失配时，保真实depth/传统状态估计、重新观测与独立controller，不能让预测的metric名、无任务微调或可插拔接口宣布传感器过时、无drift与安全行动。

<!-- source-family:SF-2025-ARXIV-2510-06216 -->

#### 从哪些位置读细节，哪些细节已在读出前丢失

几何瓶颈还可以先学一个与动作标签分开的初始化，而不只把完整预训练 feature 加给 policy：冻结视觉 backbone，用脚本生成的代理轨迹及模拟器 mask，先训练浅卷积/Spatial Softmax pooler，对预分配的对象关键点子集约束质心、尺度 spread 和相互分离；随后丢弃 mask，再用示范动作联合适配 pooler 与 diffusion policy。[受限几何 warmup](https://arxiv.org/html/2605.15836v1)把空间初始化与行动映射分责，却不是无监督或无需后续训练。子集均值、平均半径和分离不保证每点落物体、真实边界或跨时间恒等，原目标也没有显式时序损失。少示范模拟任务的收益随数据量、backbone 和预训任务改变，存在反退；更多 proxy 数据对照仍混目标及迁移模块，不授唯一几何因果或普遍必要。脚本/controller、mask、两 camera 编码、warmup、下游每任务训练和调参全部计费，短初始化时间不代表总费；现实视频的点位示例更不是实体 policy 成功或物理安全。遮挡、对象分配、坐标或质量失配时，保留目标本体示范、较完整视觉/标定几何和独立 controller，再按真实任务结果验收。<!-- source-family:SF-2026-ARXIV-2605-15836 -->

稀疏动作状态也可以先由任务语义筛出支持，再让policy选择如何消费，而不要求动作损失共同学出所有感知点。一个[受限二维关键点接口](https://arxiv.org/html/2510.01433v1#S3)先用文字条件affordance区域限制参考feature的取点与跨实例匹配，再跟踪这些点，交Transformer与非负gate重权后生成动作；它把“哪些功能区域可见”与“当前阶段怎样使用”分开，却不从余弦argmax得到一一对应、持续物理身份或充分控制状态。Gate不能恢复ROI已漏掉的线索，权重集中也不认证因果重要性。单侧相机/有限任务的对照保留这条紧凑状态分支，不能把不同encoder/head或Pi0输入条件下的差额全归稀疏表示；首帧选点后还要持续跟踪，少坐标不等全部感知与执行便宜。预训练感知、选点/匹配/跟踪、示教与策略训练、可选重锚和真实闭环回归均付费；对应、遮挡或动作质量失配时，保留人工功能点、较完整观察、目标本体示教与独立controller，必要时重观测或停机，不由门控权重或平均成功率批准物理提交。

<!-- source-family:SF-2025-ARXIV-2510-01433 -->

交给控制器的关键点还必须能按观察时钟产生，不能直接使用需要未来帧的离线细化。[RoboTAP v1](https://arxiv.org/html/2308.15975v1#S3)将时间细化训练成因果形式；例中的宽度为 3 的逐通道时间卷积，在相应层为每个跟踪点保留前两步输入，当前帧到达才更新。控制器读的是当前跟踪点及目标位置的偏差，不必等整条轨迹重算。点数与各层历史决定实际驻留量；长遮挡、误匹配或跟踪失效时仍须重观测、改用可信估计或暂停动作。可在当前帧读出不等于位置真实，也不签发执行许可。<!-- source-family:SF-2023-ARXIV-2308-15975 -->

几何条件也可以先经过更窄的信息瓶颈，而不把完整几何tokens继续交给动作模型：将另一个预训练多视角encoder的latent投影后取token均值，用这个全局descriptor预测逐通道的缩放与平移，再调制原视觉—语言序列，供action expert读取。[这一受限接口](https://arxiv.org/html/2605.14950v1)与前述由语义摘要控制几何token融合的方向不同；它减少的是交给下游的几何表示，不代表省掉额外encoder，也不能从全局均值恢复逐位置或米制坐标。有限Concat/Crossattention对照支持比较这条瓶颈，却未隔离全部容量与训练预算，不证明原2D语义天然占优或对称融合不可用。逐步解冻最终会更新全部模块，几何pretraining、额外前向、对齐训练与真实动作回归都付费；遮挡、接触误差或局部细节失配时，保留原语义policy、空间geometry tokens或显式标定与短chunk重观测，不能由推理频率或小样本成功率批准控制deadline和物理安全。<!-- source-family:SF-2026-ARXIV-2605-14950 -->

多视角的几何条件也可以保留来源像素接口，而不先压成一个全局均值：先让各view特征跨视角交互并预测Gaussian属性，再按原图像来源取回对应子集、恢复该view的像素网格，与本地图像特征逐位置拼接融合，交给动作策略。[受限GauDP分支](https://arxiv.org/html/2511.00998v1#S3)使局部读口携带其他view的条件信息，不是每个臂重新读取完整场，也不等任意taskquery已找到关键物体。输入来源的pixel对齐不自动是真实表面对应；坐标约定、图像/属性版本、同步时点与训练支持要一起保存，有限render一致也不能排除视域外或遮挡几何的歧义。该路线部署用RGB，却已支付预训及depth/pose监督的场适配，不能称全生命周期无几何监督。

这份共同条件也不自行完成分布式协作：原主要实验由一个global diffusion policy联合输出各臂动作，局部policy共享表示与统一动作读出仍是不同控制选择。有限任务平均改善同时有单任务反退、四臂失败和更慢的实测推理，不能从输入臂数可变或policy新增参数少推任意扩展/完整执行更便宜。所有view编码与crossview、场属性/网格、local融合、完整去噪/联合读出、两阶段训练和低层闭环回归均计费；共享快照还须按真实相机与动作时钟检查新鲜度，由独立controller验可达、碰撞与提交。视角支持、坐标或目标质量预算不合时，保原RGBpolicy、已标定几何/较完整视图与较短chunk重观测，不由更好渲染、共同表示或平均成功率批准几何唯一、去中心协调和物理安全。
<!-- source-family:SF-2025-ARXIV-2511-00998 -->

保留每个view的像素读口之外，也可把已构建的语义Gaussian场压成一组额外摘要，让动作模型同时保留原二维输入。[一条受限Merge-then-Query分支](https://arxiv.org/html/2607.12356v1#S3)先按center的Morton次序交替分anchor与nonanchor，再以全anchor中的semantic cosine选匹配、只合相似度较高的一部分，用聚合size加权更新feature与center；随后让少量learned queries读取压缩场。Morton分组不把全局语义匹配变成几何局部约束，平均center也不是新测量的真实位置；64个GS queries只是附加条件，不是整份policy输入或完整感知成本。相同camera/demo的局部对照支持比较这条接口，query更多仍可更差，位置扰动也只少数成功，不能由空间摘要批准泛化或物理安全。Posed多相机、depth/teacher特征与场版本、新鲜度、merge和query消费者须共同保存，场构建、编码、压缩、原2D路径与策略训练/真实闭环全部计费；标定、遮挡或动作质量失配时，保较完整几何/原RGBpolicy、短chunk重观测与独立controller，不由较少tokens或渲染一致签发端到端提速和完整world state。<!-- source-family:SF-2026-ARXIV-2607-12356 -->

即使不换 backbone，空间池化放在哪里也会改变动作消费者拿到什么。逐 channel 的 spatial softmax 可把 feature map 读成规范网格上的期望坐标，但若最终 stage 已过度下采样，坐标化也不能补回此前丢掉的细节。[受限低分辨率操作对照](https://arxiv.org/html/2606.15232v1#S5)中，终层空间池化在简单短任务有效，在精密 ToolHang 却弱于其它读出；保留较早尺度、分别池化后再由深层条件查询浅层，是值得比较的替代分支，不是空间表示普遍优于语义表示的证明。多尺度还改变参数、优化与计算，期望坐标不等真实 keypoint 或米制接触，部分动作任务仍会反退，简单实机任务也未显示相对收益。Encoder、尺度/refine/fusion、完整 policy 训练与闭环费用须一起结算；细节、坐标或净预算失配时，保留较完整特征、较高分辨率或原池化及重观测，由独立 controller 验实际行动，不从更集中的 saliency 或相对提升批准精密动作与控制 SLO。

<!-- source-family:SF-2026-ARXIV-2606-15232 -->

视觉表示更强，也不保证 action policy 真正消费了细节。当 visual tokens、learned action queries 和 action latent 在同一 attention normalization 中竞争时，policy 可能靠更容易拟合的 query 路径完成粗任务。另一条接口分支让 action latent 分别查询各类条件，再融合各自输出，避免 token 数量直接决定模态竞争；进一步用较深的语义 features 作选择 keys，却从对应浅层 visual features 读取 values，把“该看哪里”与“在那里读什么细节”分开。这个结构改变消费接口，不由 attention 更集中证明不存在 shortcut，也不把三个独立 attention 求值误写成必经的先视觉后动作串联。

Top-K 发生在 policy 的视觉读取处，目标是动作质量而非自动加速 VLM；K 太小会移除必要线索，不同 channel gate 也可能退步。`arXiv:2603.28740v1` §3/§4.3 的受限 LIBERO 对照支持这种消费与选择取舍，而非“表示质量不重要”或所有结构都必须替换；收敛 steps、仿真成功与少量实机任务分别报告，不推线上 deadline 或物理安全。新增 projections、模态求值/fusion、selection/gates、训练和闭环回归都有费用；条件、细节或质量不可靠时，保留原 mixed attention、较多视觉 tokens 与已验证 policy，实际动作仍由 controller 和真实反馈验收。<!-- source-family:SF-2026-ARXIV-2603-28740 -->

为减少VLA的视觉计算，保留集还应区分语言prefill重视什么与动作decoder实际读取什么，而不能只由一份语义salience排名。[VLA-Pruner的受限分支](https://arxiv.org/html/2511.16449v1#S4)为两份score分别取预算top-k，先合并候选，再按feature距离作greedy多样性筛选；当前action相关性由短窗口历史分数衰减提出，而非在动作尚未生成时直接读当前真值。此处选择发生在VLM内部，前若干层仍读全visual tokens，选定后才从后续计算丢弃，与只在policy读口Top-K不同。两池并集不是当前动作必要信息全保留或全局最优选择的证明，固定patch-grid的历史也不是对象跟踪，目标切换、腕相机和快速运动可能令旧分数失配。

这份独立score/候选消费可描述，但完整时间状态recipe仍有明确缺层：drop后action只见保留位置，原M维历史score怎样回映、未保留patch怎样重估、任务重置怎样失效未详；源同时说last-layer prefill score与第三层剪，实际可用读口也不能自行补成提前看到末层。以上全端状态、恢复与动作安全保证继续隔离，不以zero填充或另跑全token作为作者实现。有限LIBERO/SIMPLER/实机配置在低保留率或部分任务仍退步，action与action-chunk计时、CUDA微核与完整推理不互换倍率，warm-start与额外距离筛选也不免费。全部vision/前层、attention提取、历史/距离/gather、后层/KV与actionhead/flow、闭环与独立安全回归均计费。时序身份、质量或真实deadline不合时，保较多/全部视觉tokens、原policy和重观测，提交仍由独立controller验收，不由局部1.99倍或平均成功率批准普遍无损加速与物理安全。
<!-- source-family:SF-2025-ARXIV-2511-16449 -->

替换视觉encoder时，适配桥本身也须进入对照，而不把“张量已接上”视作中性转换。[有限冻结骨干对照](https://arxiv.org/html/2606.14153v1#S4.SS13)把原生视觉塔也送过与外来encoder相同的pooling、normalization和新projector，发现这条桥在两个受测backbone上可分别改善或损伤离线动作误差；因此外来塔优于原生路径，不足以归因encoder更强。应分开比较固定桥内的候选、原生塔经过同桥的变化，以及目标policy的完整闭环；小骨干上的赢家、相同shape和离线MSE均不能替目标消费者验收。排序还以预处理和可训练权限为条件，零图/像素shuffle只提供受限输入依赖诊断，不认证空间因果或物理成功。预处理、原生/候选前向、pool/projector及可选encoder适配和闭环回归全部计费；桥接、细节或目标任务不合时，保留原生路径、已验预处理与policy，重新适配而非仅换排行榜第一名，实际执行仍交独立controller与安全边界。
<!-- source-family:SF-2026-ARXIV-2606-14153 -->

若要让视觉表示更贴近行动，还可以先改变预训练的正负关系，而不只替换已有encoder：将文字条件图像与未来hand-pose chunk作对比监督，部署时撤去action encoder，再由另训policy读取视觉patch。[CAIP的受限接口](https://arxiv.org/html/2606.17256v1#S3)把动作proxy用于形成表示，不是把人的pose直接发给机器人。相似物理动作可能被当负例，手形亦可成为捷径；数据、初始化、大小和取token方式共变时，较小encoder更好不识别唯一训练目标因果，同数据regression失效也只限所测实现。姿态/文本配对、负采样、完整预训与新consumer训练、闭环与扰动回归均付费；多阶段partial credit不能当完整任务成功，更不授物理安全。Proxy、桥接或动作质量不合时，保可信通用视觉表征、同bridge对照与目标本体示教/已验policy，不由action-centric命名或离线特征成绩批准任意本体迁移和净省费。<!-- source-family:SF-2026-ARXIV-2606-17256 -->

接触条件还可约束视觉聚合的质量分配，而不只给每个patch一个独立softmax分数：由force/pose生成多份subquery及其row supply，让每个patch另受column capacity约束，再用条件相关的merge读取transport messages。一个[有限三模态分支](https://arxiv.org/html/2605.20433v1)中，在column边际满足且均匀时若直接等权加总各row，视觉读出会退回均匀池化；边际与最后merge必须一起设计，不能只把OT名称换进attention。条件权重和置零token后的变化均不是真实接触区域或原模态因果贡献，额外subquery/merge也使对照不只改变solver。传感同步/归一、Sinkhorn、完整策略训练和闭环回归均付费，有限成功率与平均forward不认证尾deadline；视觉扰动、长尾接触或时限失配时，保原concatenation/attention、较短动作chunk与独立力阈值/阻抗controller，不以heatmap或离线重启模拟签发物理安全。<!-- source-family:SF-2026-ARXIV-2605-20433 -->

#### 移动相机和重读同一张图，谁能补上缺失的表面

视角还可以成为主动控制量，而不只复现示教者的 camera motion：先由 action-conditioned 模型预测未来 3D point flow，再以可见性、LOS/FOV 和近末端 soft penalty 引导 view-prior diffusion 的采样。[有限实机分支](https://arxiv.org/html/2602.22461v1)把人类 RGBD 中的手腕/夹爪代理、跟踪点和深度经标定坐标接入 robot policy；这些伪动作不自行证明低层可执行，预测 future 也不是更新鲜的真实 observation。相同 robot policy 的 human-view 对照支持主动视角的局部差额，但表示对照同时改预处理；四任务各25次的 success 还共同要求任务成功与对象始终可见，不是纯 task success。该路线要求初始兴趣点已可见，不负责搜索未知目标，soft 距离惩罚也不是碰撞 shield。三模型训练、标定、未来 flow 与采样 guidance 都增加费用，跟踪/遮挡或未来预测失配会选错视角；净预算或可见性不可信时保留固定视角、重观测、已校准 pose 与独立 controller/停机接管。<!-- source-family:SF-2026-ARXIV-2602-22461 -->

主动取证还可以先改变动作的训练接口，而不让相机控制直接占用原 manipulation decoder 的同一输出：共享感知与动作骨干，在末端分别解码相机 pitch/yaw 和身体关节变化。先用 image-language-camera 示教只训练 camera adapter 与相机 head，再固定这份 adapter，把相机与操作数据混合，联合训练两类动作 head；可选几何经投影与语义表示相加，作为动作去噪的 cross-attention 条件。这样保留“往哪里看”的适配接口，再学习“看过以后怎样操作”，不是两个完全独立的闭环，也不由冻结 adapter 证明语义能力或物理动力学必然不受干扰。[受限主动操作对照](https://arxiv.org/html/2603.12193v1#S3)支持这份监督与结构分工。<!-- source-family:SF-2026-ARXIV-2603-12193 -->

分工增加合成相机示教、真实操作数据、geometry encoder 与联合 decoder 的费用；不同动作维度、chunk、观测和标定仍要对齐。额外 wrist views 在受测设置中没有继续改善，作者同时指出两阶段 paired head–wrist 数据较少，不能推断更多真实视角本身有害；固定底座也让相机可以看到但手臂不可达。局部成功率与几何 conditioning 不签发碰撞安全、全局搜索或完整控制 deadline。视角/几何失配、目标不可达或更新费用超预算时，保留固定或已校准视角、目标本体示教、短 chunk 重观测和独立 controller/停机接管；原有 future-view guidance 与简单 fixed-view policy 继续是各自约束下的合理路径。<!-- source-family:SF-2026-ARXIV-2603-12193 -->

已有独立相机策略时，还要验收它把操作交给了什么状态，而不只问目标是否更可见。腕部相机移动同时改变图像与手臂姿态，直接在原示教上训练的 manipulation policy 未必会从新终点继续；另一条数据适配分支恢复示教初态，执行部署将用的观察策略，在早期示教前缀找邻近末端状态，经闭环对齐后重放后缀，只将成功的对齐与后缀用于训练。观察动作本身不是该 VLA 的监督目标，部署仍先观察、再交给适配后的操作策略；这是交接分布的适配，不是联合学得最优视角。<!-- source-family:SF-2026-ARXIV-2610-23378 -->

[ActiveAlign 的必要对照](https://arxiv.org/html/2610.23378v1)控制示教进度、后缀、保留数量与训练预算，支持这种交接适配；标准初态几乎持平、扰动初态差额更大，不能混成全场景收益。成功筛选使训练终点仍只是部署终点的可行子集，不保证分布相等；离线需要可重置环境或可重建工位，换观察策略可能须重制数据。观察训练、reset、对齐、失败重试、VLA 适配与完整执行均付费。终点超出支持、接触状态不符或预算不足时，保留原固定视角/目标本体示教、重观测与独立 controller；短 chunk 和有限真机成功不批准碰撞安全。<!-- source-family:SF-2026-ARXIV-2610-23378 -->

“往哪里看”也可以只作为训练期的软表示先验，而不让部署 policy 新增相机动作或实时眼动输入。一条受限分支从示教视频的时间窗口预测 synthetic gaze，将热图按视觉 patch 归一并聚合，再以 `KL(gaze || attention)` 约束最后视觉语言层的语言-query/视觉-key分布，与原动作目标共同训练；部署仍只读当前 RGB、语言和本体观察。预测注视与所提取的 attention 都是代理，不是人类意图或动作因果真值；训练窗口使用未来帧也不意味着机器人在线已经看见未来。<!-- source-family:SF-2026-ARXIV-2603-23202 -->

[必要反侧](https://arxiv.org/html/2603.23202v1#S4)里，过强对齐、均匀prior与直接foveated输入都会明显退化，局部任务与早期训练也有反退；因此给出训练bias同删周边视觉信息的条件分界，而不认证越像人类注视就越好。原文时间窗口/提取实现仍须绑定，正文实机表与同版附录“尚未做实机”相冲，相关物理迁移收益及实时/安全承诺不用于采用。Gaze预测与时间聚合、训练期query/projection和KL、标注/校准及独立任务评价全部计费；删除部署gaze分支不等总费用为零。prior失配、任务回归或费用不合适时，保留原action-only训练、真实当前观察及独立controller，主动相机与virtualview路径仍按各自取证和几何条件成立。

需要新物理信息时，policy也可先从RGB与指令提出sensor类型和目标，再把选中传感器的实测heatmap按目标mask覆成RGB条件，重新交给action消费者；提案、真实测量与动作是三个不同状态。[受限多sensor分支](https://arxiv.org/html/2606.17598v1#S3)统一的是既有视觉encoder可消费的表示，不统一热、声或雷达的物理意义。固定安装、近恒工作距离下的一次2D homography不授任意深度/视差或同步，keyword生成的彩mask也只是训练监督，不能冒充真实测量。新增sensor token仍需适配，Raw与适配后路径的局部取舍不能由预训名称抹去；分阶段得分、各modality试验与两段任务成功也不混算。Sensor/标定、目标mask与坐标、造数/联合训练、额外前向和实体回归均付费，排除模型weights的内存数不等整机常数驻留。目标、测量或表示支持不合时，保原RGB、已校准专用sensor接口与可信controller，不能由热图颜色、一次选择或局部成功批准真实状态与物理安全。<!-- source-family:SF-2026-ARXIV-2606-17598 -->

主动选择视图还要区分**真实取证**与**同一观察的表示采样**。已有 calibrated RGBD pointcloud 时，可以先用粗投影 heatmap 提议 task-critical 3D region，再选择虚拟 view 并缩小 render FoV，以局部分辨率换取细粒度 action 定位；这不会凭空增加被遮挡背面的未观测信息，不能把 virtual re-render 当作相机移动后取得的新 observation。[受限操作对照](https://arxiv.org/html/2601.08325v1)支持 view/zoom 的局部质量—时间取舍，但过多 views 增费、过强 zoom 丢失全局 context，真实闭环仍消费传感器实际看到的几何。Pointcloud revision、calibration、ROI、virtual pose 与 FoV 应一起绑定 action proposal，render、两遍模型与训练适配都计费；热图、深度或坐标失配时，需要真正重新观测、保留固定 view/已校准几何与独立 controller，而不是由高分辨率 render 或预测 collision flag 签发物理安全。<!-- source-family:SF-2026-ARXIV-2601-08325 -->

虚拟相机还可以先由任务语义选择，再让动作网络消费它的几何读出，而不在每个控制步都重问MLLM：先对原相机视图标记候选pose，让模型一次提出任务级视角，再从已有RGB-D点云正交渲染，把RGB与depth条件交给旋转/位置等动作head，必要时按误差代理切换coarse/fine。[VERM的受限接口](https://arxiv.org/html/2512.16724v1#S3)把高层view选择、同观测的render和动作分辨率分开，但选中视角没有新测量，不能恢复点云未见的背面；一次选择也可能在后续阶段遮住目标，动态重选则另付查询费。应绑定原相机/点云时点、候选和MLLM版本、虚拟坐标/深度编码、动作网格与coarse/fine门，分别验视图支持、局部定位及真实闭环。有限RLBench平均与强3D对照近持平，困难shape/peg任务和部分实机操作仍退步，训练/推理倍率也受不同硬件与基线配置限制；较短计算不认证controller deadline或可达/碰撞安全。全部传感/标定、示教与task级MLLM、点云/render、depth/action训练、可选重选和独立闭环回归均计费；任务视角、深度或质量预算失配时，保较完整固定views、真实重新观察与原policy/独立controller，不由任务自适应或漂亮render批准动态世界状态和物理提交。<!-- source-family:SF-2025-ARXIV-2512-16724 -->

若评价环境能从完整scene提供新视角，观察策略还可按“看过以后能否答题”训练，而不只模仿camera motion或优化预测可见性：由当前image/question提出转角、forward距离和最终view转角，让simulator产生新view，再由冻结VLM对照训练gold给奖励。[AmbulatoryVision的受限分支](https://arxiv.org/html/2512.13250v1#S3)是固定高度/仰角的单步平面取证policy；新view来自额外scene支持，不是同一图像凭空补细节，也不证明机器人路径/碰撞可行。“无监督”只免动作标签，不免答案、renderer与judge；已知targetview的训练变体更不能移给question-only部署。应绑定pose单位/动作顺序、scene权限、原/新观察、gold及冻结QA/judge版本，分别验视图获取、最终答案与真实移动。SFT/RL组合仍有场景/题型反退，targetview得分只是同evaluator参照，不是理论上界，多轮不增也不证一轮充分。全部scene/pose/答案制备、SFT/组rollout、每新view render/QA与外层探索和独立真实任务回归均费；scene支持、动作或净质量不合时，保固定/已验观察、显式探索与可信controller，必要时请求新观测，不由一次三动作字符串、较高VQA或真实室内重建render批准实物安全和全链实时。<!-- source-family:SF-2025-ARXIV-2512-13250 -->

同一观察中的局部放大还可以成为 action expert 的条件，而不只给上游模型重新看图。全图缩小后，细小操作目标的纹理可能已经丢失；从原高分辨率图像取目标 crop 可以保留这些细节，却又让局部 token 不再自然表示它在整张图中的位置。一条受限分支保留全局视觉 features，将 crop 的每个 patch 对应回原图中心坐标、加入位置编码，再把全局、带位置的局部和 subtask language 作为分开的 attention 条件交给轨迹生成器。高层 bbox 因而是区域 proposal，局部位置编码是图像坐标接口，不是 metric pose 或真实可达性证明。<!-- source-family:SF-2026-ARXIV-2604-14125 -->

这条路径增加 planner、原图裁剪、全局/局部双路编码、三次条件融合与各自训练费用；局部 crop 错误仍可能删去目标，旧计划与新图错配也会传播到 action chunk。所测条件顺序的平均收益不保证每个任务最优，模拟与真机还有反退和低成功切片；抗 bbox 扰动更不证明语言命令总被正确执行。原图、crop/resize、位置单位、planner revision 与实际消费它的观察/动作时点应一起验收，完整异步 deadline 不能由两项平均推理耗时推得。接口或净质量失配时，保留全局视觉、固定局部条件或直接 VLA，重新观测/重规划；轨迹始终只是 proposal，真实 controller 继续拥有可行性与安全提交权。

局部读取也可以随同一份动作生成的中间状态移动，而不先固定一张crop：从当前noisy action sample重构未来末端位置，经已标定camera回投到原观察的多尺度feature maps，取样并汇聚后作为下一denoising步的条件。[受限空间条件分支](https://arxiv.org/html/2606.14535v1#S3)由动作提案反过来选择视觉支持，但读到的仍是同一观察，预测的未来anchor不是未来证据或可达性证明。错误动作、坐标或标定会把下一步条件也移错，均值汇聚还不能替代完整时序状态；工具接触远离末端或严重遮挡时，局部采样尤其可能漏掉关键内容。相机/动作frame、feature stride、query horizon和denoising版本须共同保存，全部编码、逐步投影采样、训练与闭环回归都计费。局部仿真/真机优势不证明wrist或depth普遍多余，质量或执行预算失配时，保留全局特征、固定局部条件、补真实视角与可信controller，不由单RGB或一次较高平均成功率签发几何完整、安全与实时保证。
<!-- source-family:SF-2026-ARXIV-2606-14535 -->

#### 挪开遮挡物会改变现场，擦掉它的像素不会

找目标之前还可以先把挡物关系变成当前候选集合，而不直接生成整条抓取轨迹：以目标为根、边由被挡物指向挡物，递归到无后继者，提出此时top-obstructors，再交独立可达/抓取接口。[UNOGrasp的受限分支](https://arxiv.org/html/2511.23186v1)中叶节点不是物理graspable或最短安全计划，深埋目标也可能靠context猜。Amodal/几何图、人工纠名和模板trace是监督支持，RFT终集合IoU/格式不核每步因果faithful；MP_NED缺/冗余罚与打印式未齐，不补完整路径recipe。应绑定目标/对象、观察可见性与有向图来源、递归预算及真实执行状态，分验集合、路径、可达和实际任务；四view共享scene不增加独立场景，SFT删think及额外训练也妨碍唯一推理归因，多cue/oracle均有反退。真实协议逐步人工验/排错、执行后复位，再由正确移除推进所有模型共同场景，不是各policy沿自己历史的无人工长闭环。全部结构/语言标签、teacher、rollout训练、RGBD/抓取、人工验复位与独立安全回归均费；图、可达或执行支持失配时，保真实重观测、显式planner/可信抓取与停机人接，不由集合F1或有序trace批准通用空间因果和物理安全。
<!-- source-family:SF-2025-ARXIV-2511-23186 -->

若固定 policy 的失败来自真实 clutter 或遮挡，另一条分支不是改写画面或重训参数，而是在执行前准备物理初态。可先用该 policy 在不同对象集合下的真实 rollout 和成功标签形成经验支持，再由 VLM 统一对象身份、比较集合的观测成功率；对新场景，只在已支持且包含于当前场景的集合中保留较大子集，提议搬走其余对象。这把“哪个初态适合这份 policy”与“policy 如何出动作”分开，但经验最大集合不是对象因果识别或真实成功率保证，未见对象默认移除也不是已经证明安全。StageCraft 的受限实现将对象描述经 SAM3、已标定三维回投与 IK primitive 变成 pick-and-place；它改变实际环境，不能与视觉补景视为等价。<!-- source-family:SF-2026-ARXIV-2603-20659 -->

初态干预本身就是新增物理动作，open-loop primitive 不因高层判断为“distractor”便获得可搬运性或碰撞豁免；对象误识别、支持集合不足、新 pose 和搬运副作用都可能损伤任务。必要时应重新观测、拒绝无法验证的对象操作，保留原 policy、人工整理或已验证的几何/controller 路径，这些是执行验收要求而非该提案已证明的 shield。原证限 FR3 三任务、小量 in-context/evaluation 与 RLBench 一任务：单次成功样本会误判低成功人口，有限采样、VLM prompt-following 和离散对象集合不能认证永不移除任务对象或普遍改善。真实采集/reset、模型推理、分割标定和全部搬运动作都计费，training-free 只表示不额外更新这一干预模块的参数；报告应分开初态变化后的任务收益、准备成本和真实风险，不以局部 success 代替相同原初态的 robustness。[必要接口与反侧](https://arxiv.org/html/2603.20659v1)见 III–IV、VI。

物理整理之前还应先保留原policy在原初态的失败人口，再区分clutter量尺、遮挡与干预后的成功。[DistractedRobot的受限诊断](https://arxiv.org/html/2511.22780v1)以两view的DvFC统计分层，但它不是affordance或碰撞概率；排除重遮挡、无grasp与歧义后等bin采样，也不再是自然部署失败率。Clutter和对象数、形状、位置、遮挡共同变化，不能单凭相关性认证唯一因果；相近平均成功仍可来自不同成功子群，oracle union不等在线可用选择器。应绑定构造/排除、原初态与各policy、相同任务切片和实际增强，分别报告总体组成、条件率与失败；SR_noocc+SR_occ是overall组成，不当各自条件成功率，不同model子集也不拼排行。有限UR5e与新增示范训练只支持局部修复，不证明原初态普遍鲁棒或真实安全。全部场景制备/标注、rollout/reset、增强/训练和独立旧任务/控制回归全费；量尺、支持或效果不合时，保原场景证据、更窄诊断与已验policy/controller，不由整理后成功或低clutter分批准原policy无损和物理提交。
<!-- source-family:SF-2025-ARXIV-2511-22780 -->

物理准备也可从人类整理视频学习，而不先枚举对象子集并收集原policy成功标签：把人视频的对象运动压成point flow，另用机器人play数据学习flow与当前观察到已定义primitive/参数的映射；运行时先提出整理动作、真实执行并重观测，再交回base policy。[ReSET的受限实机分支](https://arxiv.org/html/2509.18043v1#S4)把跨本体的整理意图、动作落地和交接判断分开，不让人视频直接取得机器人低层动作权限。它的交接分数拟合视频时间先验，较晚帧默认更易操作，并不是原policy成功概率或目标信息保持的已校准证据；更集中的状态分布也不自动保证实际泛化改善。目标被遮挡、搬运破坏任务或primitive不支持时，应停止整理、重新观察并保留原policy、已验准备动作或人工接管，而不能仅凭低分继续物理提交。人示教/跟踪、robot play、flow与gate/primitive训练，以及全部在线整理、再观察、失败恢复和任务终验都付费；四桌面任务的局部成功与作者采集时间比较不授相同总预算优势、通用碰撞安全或控制deadline。

<!-- source-family:SF-2025-ARXIV-2509-18043 -->

视觉预处理还可以改变 policy 的输入，而不改变真实环境：当语义相近的 clutter 分散目标识别时，一条受限分支从指令得到 target/anchor，将它们与 distractor 分路分割，再用重叠区域的置信差与 connected-component 选择收窄目标 mask；对 distractor mask 减去受保护 mask 的区域补景，并在缓存生成时移除初始 robot 区域。初始场景一次生成并缓存，后续混合当前画面与旧背景，再以当前 robot 像素覆盖，保留视觉本体线索。这不是重新取得环境证据，也不移除物理障碍；保护范围取决于实际分割，模型分数不能认证“真实目标全部保留”。原 RGB policy 与显式几何控制仍是合理基线，输入删改只给 action proposal，不接管 controller 的提交权。

这种缓存把 segmentation/inpainting 成本前移，却把初始 masks、生成背景、指令和当前观察的对应关系变成有效性条件。[CGVD 的有限仿真对照](https://arxiv.org/html/2603.10340v1)在部分语义 clutter 中受益，但 carrot 任务存在退步，作者将丢失有用背景或生成伪影列为可能解释；仿真 robot mask 来自 GT，不能当作真机在线感知已验。4914ms 初始化与317→421ms执行耗时也不支持“可忽略费用”或原生控制频率保证。移动 clutter、相机或目标变化会使缓存失配，补景像素更不提供碰撞几何；系统应保留 raw observation 与删改/cache identity，重新观察、重建或回退原视觉/几何路径，并计入分割、补景、混合、policy 与控制全费用，不能让干净图像或局部成功率签发物理安全。<!-- source-family:SF-2026-ARXIV-2603-10340 -->

#### 从统一的输出格式到本体能接住的目标

统一空间 frame 还不足以统一不同手的 action population。一个有条件的分支以固定的人手式 finger/link 布局和 joint axes 定义 canonical morphology，再把原 URDF 的 joint indices、方向符号和 active-joint mask 双向映射到它；缺少的关节应被标为 inactive，而不是把相同长度的零向量误作同一可动自由度。生成 policy 可由 morphology code 与物体表示共同条件化，但 schema 仍须通过 original→canonical→original 的动作回放验收。[有限跨手对照](https://arxiv.org/html/2602.16712v1)中，Allegro 省略一类轴会降低迁移，LEAP 的 canonical 模型在受测手内重定向任务中保持时长也退步，故 canonical 不等于动力学或接触无损。解析 URDF、构形校准、回放与联合训练都有成本，固定 finger 数、共面和 link 假设不能泛化所有机构；映射缺轴、运动回放或任务质量未过时，保留 native URDF policy、直接 retarget 与专用 controller，而不是让统一 action shape 签发真实执行能力。<!-- source-family:SF-2026-ARXIV-2602-16712 -->

复用whole-body tracking policy时，还可先分开坐标语义失配与动力学失配：重排observation layout，按已知joint correspondence将状态、reference motion和action history送入source布局，另处理hip-axis与closed-chain耦合；输出再经目标映射交回native controller。随后冻结已学主干，只在声明的proprioception、输出与critic等模块加低秩适配。相同向量长度不保证相同身体语义，手工kinematic映射也不能替代目标动力学与接触的闭环学习。

[Any2Any的有限humanoid迁移](https://arxiv.org/html/2605.23733v1#S3)支持这条先对齐后适配的分支，但相近topology、injective关节对应及剔除冗余joint不授任意本体的双向无损；物理参数较少也不证明最优policy修正必为低秩。MuJoCo验证不是实机安全，少量适配compute还复用了已付pretraining，采样率/硬件变化不独证算法省费。Retarget、标定、privileged训练、PPO/adapter和目标回归均计费；映射、动力学或控制deadline不合时，保留native policy、完整目标微调与独立controller/停机接管，不由较小adapter签发真实执行。<!-- source-family:SF-2026-ARXIV-2605-23733 -->

另一条接口分支不让语言模型直接回归 metric waypoint，而把已标定的深度/pose 融合成 TSDF，从感知流选取声明的 camera views，并由 TSDF 渲染 BEV，再在这些观察上叠加归一化 grid；模型只输出 view ID 与二维坐标，再由该 view 的投影关系向 metric mesh raycast 得到 waypoint，交给独立 local controller。[有限导航实验](https://arxiv.org/html/2602.15400v1#S4)支持这种离散可表达接口，view、grid convention、camera pose、calibration 和 map revision 因而必须共同绑定动作 proposal；它不使地图 domain-invariant，也不排除 raw pixel 依赖或给 waypoint 签发碰撞安全。Mapping、render、远程模型调用与解码均有成本，原评价的完整开销和碰撞率未披露，50 次真实试验的有限成功率不替代安全验收；EWR 对照也未拆清所有 view/grid/graph 贡献。遮挡、pose 漂移、mesh 无有效交点或 controller 无法执行时，应重新观测、停机或回退已校准 geometry 与传统控制，保留原隐式映射适用分支。<!-- source-family:SF-2026-ARXIV-2602-15400 -->

可学习的规划目标也可以直接留在像平面，而将相机相关的metric转换推迟到部署：先预测2D视觉anchor、meta-action与pixel waypoints，再用目标camera参数和局部路面平面做raycast。[受限驾驶分支](https://arxiv.org/html/2607.04637v1#S3.SS1)因此减少了policy必须拟合的特定2D-to-3D映射，却仍依赖训练标签的标定投影、部署camera/高度与短程平面条件，不是无3D数据或无标定控制。连续像素路径不保证车体、遮挡、立交和动态障碍上的物理可行，输出bbox与reason也不认证真实因果；应把image/ego条件、geometry接口和闭环controller分别验。原闭环只用SFT，不能借开放环RL成绩解释其成功；全部标签、训练、推理、lifting与控制回归都计费，平均延迟亦非deadline。平面、感知或动作支持不稳时，保显式几何规划、原metric目标与较短预测/独立controller，不由投影双射批准安全。 <!-- source-family:SF-2026-ARXIV-2607-04637 -->

米制waypoint也可编码为语言词表中的有限bins，同时保留其数值次序，而不让每个bin只承担互不相关的类别。[GemNav的受限分支](https://arxiv.org/html/2607.06882v1#S3)冻结视觉塔，用语言LoRA和新增动作token接口学习轨迹；交叉熵之外，对bin中心的概率期望加入metric辅助误差，部署还可用该期望连续读出，而非只取argmax中心。这是训练目标与执行解码两份选择，均值路径不自带碰撞合法性。Goal仍来自外部planner/定位，纯图像目标停止较弱，二维向前waypoint不能表达原地转向且过滤身后目标；unreachable负例也不认证一般可达性。更多历史和按帧采样的较好offline ADE在闭环有反退，故不能仅按轨迹误差选接口。单平台少量试验与不同停止/成功人口的基线不拼通用排名，全部定位、预处理、warm-start/训练、AR解码与controller均付费；目标或闭环支持失配时，保原metric/几何导航、短历史与停止接管，不由细化bin读出批准实时或物理安全。<!-- source-family:SF-2026-ARXIV-2607-06882 -->

直接预测归一化waypoint时，还须把恢复到米制动作的比例纳入模型条件：部署常用最大速度与控制频率之比乘回输出，同一视觉位移却可能来自不同速度或暂时减速，事后乘常数未必保留正确曲率。一条[受限尺度条件分支](https://arxiv.org/html/2606.17294v1#S3)把近期位移按部署step归一后作为动作历史，与视觉共同读取，在与输出相同的空间提供运动参考；同时按轨迹spacing训练目标并改变采样频率。这不是从RGB凭空恢复绝对尺度，也不消除odometry、topomap与controller的职责。更强视觉encoder和训练目标同时变化，不能把所有收益归给动作历史；无历史分支的离线尺度一致性反而略好，1Hz与部分低速试验仍失败。状态估计、历史/尺度对齐、视觉训练与完整控制回归均付费；step、本体尺寸或观测失配时，保已校准的米制接口、原policy与短程重观测/停止，不由轨迹一致或小样本成功签发碰撞安全和控制时限。<!-- source-family:SF-2026-ARXIV-2606-17294 -->

局部执行还可先产生可查询的位置—速度映射，而不只交付下一点或固定长的动作序列：给定当前视觉/深度和局部指令，以空间query读取对应Cartesian速度，再在这份有限场上积分出短路径，STOP另作判定。[受限语言条件场分支](https://arxiv.org/html/2607.02222v1#S3)把感知条件更新、场求值/缓存与物理控制周期分开；这里的flow是二维运动方向，不是扩散采样时间的运输场，也不拥有全局规划或避障真值。缓存必须绑定观察、pose/坐标、局部指令与版本，低层多次积分同一场不会取得新观察；上游按oracle pose或由人更新子目标的结果，更不能认证自主长程导航。制备/标注、视觉与空间query、网格/积分、STOP及controller和全部失败回归均计费，较低planner频率下的优势不转成所有控制频率净优。目标失去、场/坐标或新鲜度失配时，保原waypoint/velocity policy、短程重观测与可信controller/停机接管，不由路径平滑或缓存复用批准无碰撞、任意三维执行与完整deadline。
<!-- source-family:SF-2026-ARXIV-2607-02222 -->

空间目标还必须落在低层策略真正学过的可达支持集，而不只满足坐标格式。用相对机身的二维 waypoint 代替逐时刻 velocity 命令，可以让高层只给局部目标、低层依据当前本体感知与深度自行选择步态和绕障；但 [Skill-Nav 的受限对照](https://arxiv.org/html/2506.21853v1)在训练时约束随机目标可达，高层粗图与能力文字却未保证同一条件。落在沟中、箱沿或高障碍内的目标可能无法被低层救回，先训规则目标再适配随机目标也不是任意环境的安全证明。privileged teacher、部署 student、定位与目标坐标各有信息权限；仿真 LLM 规划不能由使用动捕的真机 A* 展示代验。课程与蒸馏、地图/定位、规划调用、低层控制和真实反馈均计费；目标可达性、位姿或局部反馈失配时，应拒绝该目标、重新规划或停机接管，保留已验证的速度控制/几何导航，而不把稀疏接口当作控制器已获得无限恢复能力。<!-- source-family:SF-2025-ARXIV-2506-21853 -->

低层导航也不必只追踪高层给定的整条曲线：当目标方向尚被遮挡时，可在当前深度与pose累积的三态地图上，给候选动力学rollout同时计目标、控制、碰撞与可见性代价，让仍处已知free空间的位置因看见目标或揭露其方向的unknown frontier而获较好分数，再用MPPI加权控制序列、执行首动作并重观测。[一条受限感知控制分支](https://arxiv.org/html/2509.14978v1#S4)因此改变局部动作选择，而不是修复所有模型waypoint或允许直接闯入unknown；预测步长与控制周期不同，warmstart还须按真实控制时间移位。有限碰撞罚、control平均和motor clipping不证明轨迹可行或硬安全，地图时钟、标定、初始可见支持和动力学失配仍须独立检查。所测HIL用真实机体/mocap加渲染depth，baseline还更换了goal/tracking目标；一类四墙切片成功率下降且碰撞增加，不由局部绕障收益批准开放真实感知全链。地图、每轮rollout/ray查询、控制反馈及初始化都付费，控制频率也不认证每份地图新鲜或端到端deadline。缺可行路径、观测或预算时，保留较短规划、可信低层限制、停止或人工接管，不让soft cost替物理提交验收。

<!-- source-family:SF-2025-ARXIV-2509-14978 -->

二维候选与深度映射已经存在时，新的选择还可能是何时请求哪份几何信息：导航阶段先把地图中的路径点投影成视觉候选，目标可见后转向局部定位；空间关系含糊时，模型先调用感知 skill 请求距离等信息，把返回结果加入 context 后再提出目标像素，由当前 depth/pose 回投 metric waypoint，交低层规划与控制。训练按目标可见性路由并示教问答，改变的是信息请求和行动条件，不是额外内部 CoT 创造米制尺度。[有限 RGB-D 导航分支](https://arxiv.org/html/2603.17670v1)仍依赖地图、标定、定位和工具返回；候选不可见时的细动作也只是 proposal，不签发碰撞安全。几何缺失、query误答、定位漂移或上下文过期时，应重观测、拒绝不可用目标或停机接管。多组件消融共同变化，部分指标及更长历史反退；感知/地图、投影、查询、模型与controller全部计费，较小模型和perception不推进规划时间都不等于零延迟或高频deadline已验。原几何候选接口、模块化导航及已验证controller仍是回退。<!-- source-family:SF-2026-ARXIV-2603-17670 -->

#### 地图保留了什么，本轮又读到了什么

导航地图中的对象和坐标完整列给模型，最便于直接回读，却会让远处与近处证据争用当前决策的上下文。一个[受限层级接口](https://arxiv.org/html/2603.17351v1)从持久的房间—功能组—对象图按当前 pose 生成自我中心方位，近处保实例细节，较远处只给组与房间摘要，再按房间、方向和对象逐步收窄候选；高层提出转房间、转向、接近或停止等符号，由独立局部规划/控制转换为本体命令。改变的是地图哪一层细节进入动作条件，非摘要或方位词创造了新观测。图、pose、分组与摘要 revision 需共同绑定；Critic 在同一图上复核只检查内部一致，不能独立认证错误边、陈旧对象或真实可通行。<!-- source-family:SF-2026-ARXIV-2603-17351 -->

这条分支把部分上下文预算转到扫描、建图、关系修订与几何摘要，保留远端模型、工具、解析和低层执行的全部费用；合成场景的 token 减少不证明严格对数增长或完整闭环加速，平均秒级决策更不签高频安全 deadline。实室描述对照同时增加结构信息，实机展示与地图对象数量也不等碰撞率或动态场景可靠性。摘要删去关键关系、pose 漂移、旧图与当前观察冲突或通信迟到时，应恢复相关对象/几何细节、重新观测与定位，必要时停止或回退原完整地图、短窗导航和已验 controller；不能由少 token、共享地图或零样本调用批准真实行动。<!-- source-family:SF-2026-ARXIV-2603-17351 -->

若主要成本来自把所有对象立即写成细语义图，还可推迟语义的生产，而不只在完整图建好后删减本轮上下文：先为已纳入的对象保存在性、粗几何、代表视图和轻量视觉键，查询到来时才召回并唤醒少量锚点，为它们生成描述与功能部位，组成临时任务子图；任务结束后回存可复用结果、撤掉临时层。[一条受限按需建图分支](https://arxiv.org/html/2607.13245v1#S4)由此把全局保留与当前昂贵计算分开，但休眠锚、视图与已缓存语义仍会增长，较少active节点不等常数总内存。按需caption与部位生成还会增加查询时的计算延迟，并不保证比只做轻量embedding匹配的方法更快。意图热图或候选检索漏掉的对象不能靠后续rerank补回；运行时还须分别绑定观察时点、pose与对象身份，区分几何更新和描述/部位的新鲜度，不把旧caption自动当当前物理事实。三份RGB-D记录上的grounding与逐帧时间比较，不构成移动对象后缓存失效、真实控制或完整deadline保证。追踪/粗图、视觉键与驻留、检索、caption/rerank、部位定位、语义刷新和独立闭环回归全部付费；候选、身份或新鲜度失配时，扩大观察/候选、重新建图或回到当前真实观测与已验controller，不由紧凑子图批准真实行动。
<!-- source-family:SF-2026-ARXIV-2607-13245 -->

已有导航记忆也可以只改变本轮怎么读，而不重写它保存的内容：按距上次刷新时间、访问重复与feature变化给slot一个有下限的读出权重，再独立惩罚候选目标对应的真正next hop立即返回上一viewpoint或反复重访。[受限冻结导航分支](https://arxiv.org/html/2607.01043v1#S3)把history读权与即将执行的局部边分开，目标再远也不绕过下一跳检查；但feature新颖不等真实新证据，老信息可能仍必需，回头也可能是合法恢复，因此软penalty不是禁止循环的证明、完整planner或物理安全shield。Read-only与write-side改slot的对照不能混称新记忆学习，受测decay单独还增加局部回退；加action项可减少该人口反转，却仍有endpoint NE反退。全部metadata/比较、memory聚合、图next-hop计算、动作与真实轨迹回归计费，同一实现runtime数字不授单请求deadline或真机泛化。记忆支持、恢复路线或任务质量不合时，保原slots/较完整读出，弱化或撤掉局部penalty，回原policy与真实反馈，不让较短路径自行批准当前状态正确和控制安全。<!-- source-family:SF-2026-ARXIV-2607-01043 -->

对象地图已经存在时，关系查询也可把语言解析与空间求值分开：先将指令编为 target、anchor 和关系谓词，再在对象的几何与语义表示上评价候选 binding，最后只让 VLM 回读少量原视角，处理尚未消除的歧义。[受限关系检索分支](https://arxiv.org/html/2606.15476v1#S2)以这种接口避免把全部图交给模型自由推空间关系；但手工 Near、LeftOf 等 soft 分数和最高分 binding 不是逻辑满足或真实对象证明。当前 target—anchor 星形结构允许较简单的分解，anchor 之间另有关系时不能沿用同一充分性假设；多 embedding 和最终 VLM rerank 也各有任务反退，重排不会补回未召回目标。Geometry 更新与异步 caption 的新鲜度应分开记录，分割/pose、全图维护、解析与谓词、候选回读和实际控制都付费。关系、对象关联或观察过期时，回读原 view、扩大候选或重新观测，保留简单空间检索与独立 controller，不由较高 grounding 排名或建图帧率批准真实行动。

<!-- source-family:SF-2026-ARXIV-2606-15476 -->

全局连通与局部运动代价也可以采用不同的学习和更新尺度，而不让一张持续扩张的neural field承受所有新观测：把占据地图分成局部域，入口作为显式graph节点，域内边权由各自learned timefield估计，再以graph搜索串接局部梯度路径。[受限层级学习分支](https://arxiv.org/html/2510.01519v1#S4)只在边界不再接未知区时固定confirmed域，仍在探索的域继续更新；复用旧网络还需空间重叠、已连通且扩张不超阈值，因而冻结的是声明的学习支持，不是证明环境永远不变或任意知识无遗忘。地图误分、入口遗漏与陈旧边权会传播到全局路线，固定步数未到达触发回溯也不等目标物理不可达；将剩余frontier判作noise后停止，更不证明观察完整。各域bbox归一必须与物理metric、梯度及时间单位共同验收，normalized Eikonal与预测边权最短不自动给出真实最短或无碰撞路径。有限静态室内对照的成功率与路径长度仍有反退，低planning耗时不包含全部建图/训练，真实两处展示也不认证动态环境或控制deadline。全部观测/分区、采样与normal、各field训练更新和驻留、graph搜索/回溯及独立碰撞和执行回归均付费；地图、学习支持或预算失配时，重观测并修订受影响域、保原几何planner/已验局部controller，必要时停止接管，不由模块化或更快query批准全局正确与物理安全。

<!-- source-family:SF-2025-ARXIV-2510-01519 -->

图中涉及动态的人时，还可以把当前语义和短时运动预测分别写入 waypoint node，而不只压缩静态对象清单：检测到人后收集短观察序列，用 pose/trajectory 预测的中间表示提供未来占用线索，另将当前 crop 的模型描述编码成语义，再与静态 node 特征融合供指令条件选择。[HCSG 的有限分支](https://arxiv.org/html/2605.13321v1)只支持这种动作条件接口，单帧文字不是完整视频理解或真实意图，预测也不成为新增观测；漏检、错人关联、均值聚合和观察暂停仍可删失关键证据。碰撞与接近的训练惩罚不是在线 shield，所测 collision 仍非零、部分总碰撞指标还弱于对照，有限实机成功不批准任意人群安全。检测/追踪、额外观察等待、VLM/文字编码、预测与全部训练/执行均计费，节点时间或质量失配时恢复当前观测、较短 waypoint 与已验避障/controller，必要时停止接管，不由较高导航成功率替独立安全边界签字。<!-- source-family:SF-2026-ARXIV-2605-13321 -->

地图先验还可以先改变导航模型的输入配对，而不让模型从一张静态示意图里自行解决全部定位。一个受限分支把区域多边形、类型和ID绘成地图，再将当前位姿与历史轨迹画进去，与同一时刻的自我中心观察横向拼成一帧，供短序列动作预测消费。仿真位姿来自oracle，实机则用人工指定起点、里程计、坐标变换和尺度投影；它把跨视图对齐与定位估计分开，不证明模型已学会无定位导航。区域与轨迹辅助监督也来自pose/示教，生成caption不拥有位置真值。<!-- source-family:SF-2026-ARXIV-2603-17437 -->

[有限地图导航对照](https://arxiv.org/html/2603.17437v1)支持同刻配对的输入选择，但vision解冻、训练人口和额外长轨迹仍会改变结果，控制噪声与错误地图也可使成功或路径效率退步。仿真oracle、受限噪声和少量实机成功须分别验收，不由地图理解、停止文字或三米成功阈值签发碰撞安全。地图标注、定位/尺度、渲染、teacher与联合训练、远端模型/通信和controller均计费；地图陈旧、pose漂移或双视图不同步时应重定位、重观测或停机，保留原几何导航与已验低层控制，不把更易消费的输入当作真实可执行证明。

地图先验还可以先变成方向条件，而不只画进模型输入：在已经配准的平面图上搜索全局路径，以当前位姿、尺度和偏移把路径转换到自我中心坐标，只取短前缀交给动作生成器；另一条条件流从近期视觉提取局部深度表示，补充图中没有的家具和障碍。全局连通回答大致向哪走，当前几何帮助选择局部动作，两者信息范围不同，不能让模型只靠静态图学习所有绕障，也不能让局部视野替代长程路线。[GlocDiff的受限分支](https://arxiv.org/html/2511.01493v3#S3)用这两类条件生成短段waypoint；它依赖外部定位和已知地图尺度，不是从RGB恢复无条件正确的全局状态。

条件分工也会传播各自的错误：图中路径可能穿过新障碍，深度表示可能因视野狭窄误判可通行区域，位姿漂移则会同时错置路径和视觉的关系。训练时扰动路径/位姿只覆盖设定噪声，不保证地图失配或任意定位误差下仍安全；原版执行前干预与后版碰撞后响应也须按不同协议验收，不能把成功率归成生成器独立无碰撞。制图与尺度标定、定位/视觉编码、路径搜索、全部去噪、控制和真实回归均付费；所示真实系统仍用LiDAR里程计与预校准，局部推理频率不签端到端deadline。地图、坐标或局部可行性失配时，重新观测/定位、缩短动作或停止，保留显式几何规划与独立controller，不以两个条件互补批准物理执行。<!-- source-family:SF-2025-ARXIV-2511-01493 -->

先验还可以只给终点而不提供整张地图：把外部 target-location prior 经当前 pose、相机标定投影到左右视图，视内画点、视外给边界方向，再将双目语义、结构与视差表示交给 action consumer，并以深度预测作辅助训练。[StereoNav 的有限分支](https://arxiv.org/html/2605.13328v1)改变了输入信息与表示，不是模型只靠原指令恢复目标；粗目标和预测 depth 也不是真实可达或碰撞许可。目标噪声会损伤停止与路径效率，部分 RxR 指标仍弱于对照，不能把模型较小或局部鲁棒性归成同信息预算的全面优胜。目标来源、pose/标定、左右视图时钟和 parser/encoder 版本须共同保存，先验渲染、双目三分支、两阶段训练、历史驻留、云端通信和 controller 全部计费；先验错误、出视域线索不足、几何或 deadline 不合时，重观测/重定位、恢复可靠目标与原导航路径或停机，不由屏幕中的红点批准真实到达。<!-- source-family:SF-2026-ARXIV-2605-13328 -->

#### 从一个像素到一段接触：还缺哪些约束

二维坐标便于高层模型表达 waypoint，却未必能表达“从物体哪一侧开始接触、推到哪里”。一条[受限接触 proposal 接口](https://arxiv.org/html/2602.18374v1#S3.SS2)从目标 segmentation mask 的 PCA轴与边界提出标号 pre-contact/post-contact push lines，抓取则另给边界/中心 keypoints，让 VLM 选择这些候选而非任意 grid点；depth、camera/ArUco calibration再映射到 robot base frame，独立 motion planner/controller才执行。候选标号缩小接触表达空间，不认证分割、摩擦/动力学、碰撞或query结论正确；遮挡识别与成功checker均会错，实验的后验专家oracle也不是线上权限。分割、候选构造、标定、VLM调用与至多五轮交互仍计费，八任务各十次与额外in-context图的不同条件不授通用zero-shot控制保证。mask、接触候选、坐标与动作版本应共同保存，执行后以新观察核原任务；候选缺失、目标不明或controller不可达时，保留原校准grid/geometry、传统抓取/推动策略、重观测或停机接管。<!-- source-family:SF-2026-ARXIV-2602-18374 -->

触屏动作也可由外部机械单点接触提交，而不通过ADB执行；此时screen pixel到机械坐标的标定、键盘anchor和执行后界面重观察成为控制接口。[SeeControl的受限分支](https://arxiv.org/html/2512.08629v1#S3)仍从软件镜像获取screenshot，没有ADB不等没有软件观察或拥有任意手机权限。应保存画面时点/分辨率、pixel-machine变换、动作原语、真实接触与后续观察，不能用模型说“点过”替实际界面变化。

CR/SE公式与人口口径冲突不作精确效率结论，SR原分母、type动作含多次tap及有限机械失败均保留。全部视觉调用、标定/键盘制备、机械移动与等待、重试和独立任务回归计费，动作数少不等净延迟低。标定、接触或任务权限失配时，保当前真实观察、已验显式操作与人工接管，不由无ADB名称批准普遍设备泛化、隐私或物理安全。<!-- source-family:SF-2025-ARXIV-2512-08629 -->

二维动作也可以描述整段夹爪姿态，而不只提出接触点：将末端的四个几何keypoints分别投影到双手边相机，在每个视图预测连续、可超出图像边界的pixel trajectory，再用同版相机矩阵三角化、重建平移与旋转，另传gripper aperture。[受限图像动作分支](https://arxiv.org/html/2607.11167v1#S4)把动作监督与图像增强放到同一坐标：每视图的旋转/平移须同步作用于动作与相机映射，共享per-view head则支持交换视图；采样增强只是鼓励所测等变，不证明任意相机运动都不改变真实可达性。投影在一致且非退化的相机/几何支持内可逆，不使任意预测多视点相交，也不消除真实标定偏差、近平面发散或退化keypoints。训练中把过大坐标改为前动作不是已验运行时安全guard，回收的3D chunk仍须过controller、时延与新观察验收。有限仿真best-checkpoint与少量实机支持此表示取舍，部分任务/去项仍有反侧，不授通用3D优胜。标定/示教重投影、训练/增强、所有去噪与三角化、姿态/控制回归均付费；视图、深度或净控制预算不合时，保已校准3D动作与传统几何controller、重观测或停机，不由二维对齐、小重建误差或局部58ms批准真实动作安全与生产deadline。

<!-- source-family:SF-2026-ARXIV-2607-11167 -->

像素动作还可用稠密分类而非连续坐标去噪来产生：将夹爪几何点与未来时刻分别作为heatmap通道，以投影点周围的soft labels训练multi-view网络，一次forward给出整chunk；推断再逐图取峰、三角化并恢复姿态与开合。[受限Action Map分支](https://arxiv.org/html/2607.10706v1#S3)把观测与动作放到同一图像网格，但逐点峰值不保证各视图存在共同3D解，也不保证全部点构成可执行夹爪。相同相机矩阵的投影-重构自洽不消除真实标定误差，GT投影量化的毫米误差不等policy或controller精度；与完整SE3笛卡尔复合token的codebook比较，也不排除按轴分解或连续动作。该分支依赖相机覆盖，训练中把出视域后缀替成最后有效配置不是线上安全hold；soft标签过宽/过窄、OOD抓取插入和局部任务均会退步。一次生成减少迭代，不消除示教/标定、所有heatmap、argmax/三角化与控制验收费用；观测至命令的13.8ms仍不是环境动作完成deadline。视域、几何或净质量失配时，保连续像素/3D动作、可信controller、重观测或停机，不由分类分布、best-checkpoint成功率或更快出chunk批准物理安全。

<!-- source-family:SF-2026-ARXIV-2607-10706 -->

检索到的动作参考也须按消费者分工：静态contact可取单个参考的dense correspondence，动态方向则从多个参考提取特征，经action条件和跨图alignment组合为方向提案；两者不是同一top-k接口。[RAAP的受限对照](https://arxiv.org/html/2603.29419v1)支持这种分责，却有增加参考引入noise、单任务退步和静态contact不在动态benchmark人口的问题，不能把整体MAE改善当每类动作都更好。二维contact/方向再由depth、camera intrinsics和IK/controller转换，几何lift成功与真实抓取仍分验。检索/特征与alignment训练、点云/标定、四秒推理和实际反馈全付费，不是控制deadline；参考支持、表面深度或controller不可达时回退已验单参考/原几何候选、重观测与传统控制，不由zero-shot标签或二维正确批准物理执行安全。<!-- source-family:SF-2026-ARXIV-2603-29419 -->

灵巧手参考还可以先迁移到目标物体表面，而不直接迁移整份关节坐标：以模板shape及其已知抓取为条件，先生成目标contact强度，再条件化生成hand-part分配与指向对应部位的direction，最后交给目标手的运动学优化器。[受限接触图迁移分支](https://arxiv.org/html/2511.01276v1#S3)用模板重建与目标去噪的双向特征适配学习形状差异；级联只是让后一个map读到前一个预测，不是三者必然一致或新物体已有真实接触。新类别免重新训练仍依赖可用的同类模板与抓取，语言任务、物体尺度/坐标和手部定义也必须随参考保留，不能由共同点云shape或较好图像任务分数授予任意本体执行权。

三map比contact强度更细，也会把错误部位与方向送入求解器；可先对同part的方向线拟合共同交会点，再按拟合点与物点的距离筛除不合候选，以余下约束优化FK、接触、穿透与关节界。这个几何一致性检查不是可信置信度：平行方向使交会不可识别，伪逆只给一个解，无限直线也不保证朝向、手骨可达或稳定受力；距离阈值须重验尺度与噪声，软惩罚不代替碰撞路径和实际抓持反馈。有限对照中去掉筛查反而比仅contact更差，加入全部map也有覆盖/任务代理退步。模板制备与模拟回选、三级训练/采样、感知标定、筛点和全部优化/执行回归均付费；参考、交会或本体支持不足时，保contact-only/可信几何约束、目标手示教与传统抓取优化，重新观察或停止接管，不由小求解代价或一次lift成功批准完成原task与物理安全。<!-- source-family:SF-2025-ARXIV-2511-01276 -->

局部skill的训练接口还可按对象归一，而不让policy重新学习每个world pose：高层提出(skill,mask)，用已标定depth将对象lift为点云，在canonical object frame中生成轨迹，再逆变换回world。[GSL的受限分支](https://arxiv.org/html/2510.21121v1#S4)把对象绑定与动作坐标分开；canonical对象不等robot morphology，free-space approach仍交motion planner，实际提交仍由controller负责。分割漏handle或depth/标定错，会迫使低层补做语义；GTmask对照只支持这份瓶颈，单对象短任务不授多对象泛化。全部VLM/分割、坐标校准、skill训练、规划和真实回归均付费；mask、坐标或可达性不合时，保可信对象/原轨迹、重观测与传统控制，不由少demo或归一表示批准执行安全。

<!-- source-family:SF-2025-ARXIV-2510-21121 -->

当交互还取决于两个物体的功能面时，可以先对带视觉语义的source/target点云共同预测各类逐点affordance，再让语言层根据任务将这对表示消费为几何代价，优化source物体的终态SE(3)pose，最后交独立motion planner与controller执行。[受限双对象分支](https://arxiv.org/html/2509.06233v1)以每类一对人工标注交互物体训练，仍依赖视觉预训练、多视重建和已知affordance类别，不是任意新任务无训练；语言只条件化后续代价生成，不倒证前端grounding能遵循任意指令。功能面分数非接触真值，软代价和求得终态也不保证无碰撞路径、IK或实际接触可行，原实验就有旋转过大而不可执行的失败；未观测关键表面不能靠较高分补成事实。应绑定两物体身份/坐标、可见性、grounder、代价代码/单位与权重，分别验表示、终态和闭环执行；原函数接口未闭不补通用constraint recipe。标注、视觉资产/训练、多视标定融合、语言生成与代码审核、solver/IK和失败重观测回归全部计费，one-shot不等全链便宜。遮挡、传感错配或可达性不足时，保留原观察、可信人工功能点/规则约束、重观测和已验控制或停机，不由有限成功率或最优终态批准物理安全。

<!-- source-family:SF-2025-ARXIV-2509-06233 -->

任务条件还可先变成按交互角色分通道的空间载荷，而不把全部实体embedding直接交给动作模型：以固定affordance槽保存目标实体与motion条件，在初始RGBD上用相似度形成多通道heatmap并lift到3D；一条policy流读这份初始语义点云，另一流读当前几何与proprio，再共同产生action chunk。[SAGA的受限分支](https://arxiv.org/html/2512.12842v1#S4)避免逐步重算重encoder，却把跨时间对齐交给学习策略，初始heatmap不因名字叫affordance就成为持续有效的接触/可通行真值。语言解析、人工point取局部embedding和fewshot只优化taskcode可接同一读口，但定位权限、demo与搜索费用不同，冻结policy不认证换code后旧能力全保。应绑定实体/角色槽、初始与当前相机/坐标时点、heatmapproducer、motion/taskcode、policy/chunk与controller；无关槽设零而余弦分母为零的印式未闭时，不补唯一mask/数值recipe。少量Spot任务与十trial支持这份接口，三场景的九subtask不等九个独立长程episode，基线本体/预训和输入差异也不授唯一表示因果。全部示教/affordance标注、VLM/encoder、标定点云、双流/chunk/c优化与真实闭环回归均费；对象移动、遮挡或code支持不足时，保较完整当前观察、可信人工功能点/原policy与独立controller，必要时重锚或停机，不由初始图较准、无需权重微调或短条件批准全动态grounding、任意新本体与物理安全。<!-- source-family:SF-2025-ARXIV-2512-12842 -->

功能关系还可以先按当前任务写入显式图，而不立刻变成控制代价：空间边描述观察支持下的对象关系，功能边标出哪些交互对任务可能有用，动作类型只作为下游可筛的提案。[MomaGraph 的受限结果](https://arxiv.org/html/2512.16909v1#S4)分别监督节点和关系，并在获得环境新观察后可修订功能推断；这不使模型写出的图成为新观察，也不是已验证的 interaction policy。应独立保存图所用视图及时间、节点身份、受支持关系与尚未核的动作，并由下游检查可达性、当前观测和权限。图后问答还做了额外推理，局部多选或配对语义分不等实体执行，部分组没有增益。标注、图生成/更新、额外推理与真实回归都计费；视图、对象或功能资格失配时保原观测、明确 Unknown 与已验规则和控制器，不由图连通、标签存在或问答正确批准现场执行。<!-- source-family:SF-2025-ARXIV-2512-16909 -->

若任务可由少数功能几何描述，还可把点云先编译成可检查的参数程序，而不直接让语言模型逐点输出轨迹：语义模型选部件与primitive，代码拟合几何参数，再以参数曲线采样waypoints交执行层。[EmbodiedCoder的受限分支](https://arxiv.org/html/2510.06207v1#S3)依赖metric深度/相机对齐及有损形状选择，程序能运行或曲线平滑不证明不可见表面、IK、碰撞与动力学约束已验；代码隔离和独立约束检查未闭，不补通用execution recipe。缓存历史成功代码还须绑定对象参数、坐标、本体与约束版本，新场景重验，不能把成功选择人口当免验证泛化。全部重建/grounding、代码生成与审核、几何拟合、cache重验、曲线/控制和独立实体回归均付费，training-free不免上游模型与运行。部件、尺度或执行支持不合时，保原RGB-D/点云、可信固定primitive/显式规划、重新观测与独立controller/停机，不由可读程序或有限成功批准物理安全、实时或任意新物体控制。

<!-- source-family:SF-2025-ARXIV-2510-06207 -->

两物体约束也可以辅助人的低层操作，而不接管整项任务：先由关系图限制抓取与抓后交互各自的候选对象，再从人的平移输入和运动历史递推目标belief，让系统提议另一组旋转自由度。[受限共享控制分支](https://arxiv.org/html/2509.10416v1#S3)在闭爪触发后又接管平移/旋转完成最后靠近与抓取，因此应按阶段记录人、意图估计器与自动controller各自产生的命令，不能称全程只有旋转辅助。图漏掉真实对象、成本假设失配或OBB轴/方向关系错误都会误导辅助；belief与软轴对齐不认证真实意图、可达路径或接触安全，显式触发也不代独立执行验收。图/分割、标定、grasp与轴估计、VLM和优化/控制回归均付费，少按键或部分任务更快不授通用效率与控制deadline；意图含糊、几何/控制不合格时，保留直接teleop、可信目标/约束与经验证低层控制，必要时停机或人工接管，不让自动辅助自行批准物理effect。

<!-- source-family:SF-2025-ARXIV-2509-10416 -->

可迁移的交互点还不等于可迁移的部件关系。整对象形状模型在类别与几何变化小的时候最省接口；把对象拆成独立部件后，虽然可用更少形状样本拟合局部对应，却会丢掉把手朝向、壶嘴与容器等关系。一条受限分支用部件间距离和方向标签约束形状匹配，再从单次示范中选择能重建目标位姿的部件关系，由这些关系恢复整体物体位姿，最后交运动规划器执行。这个接口把“局部点对应”“任务相关关系”和“整对象动作”分成三步，而不是把每个部件各自对齐就认作技能已迁移。<!-- source-family:SF-2026-ARXIV-2604-15455 -->

[部件形状迁移的受限对照](https://arxiv.org/html/2604.15455v1#S3)仍依赖已知类别、部件分割、少量pose-aligned形状和人工跨类别对应；单示范选出的关系可能只是偶合，薄把手的稀疏点云又会让Chamfer目标偏向密集区域。实机结果包含人工重分割后重试，不授自动感知、任意对象或碰撞安全；枚举关系只在小部件集合可行，分割、形状拟合、组合搜索、位姿优化和controller均付费。部件支持、关系或几何不可靠时，保留整对象匹配、更多目标示范、重新观测与已验规划/接管，不让更准确的局部对应代替整体可执行性。<!-- source-family:SF-2026-ARXIV-2604-15455 -->

#### 改用生成资产或合成示教时，怎样保持观察与动作配对

几何表示还要满足下游消费者的输入合同。生成的无纹理mesh可以提议完整形状，却未必保留render-based pose refinement需要的外观；把它交给依赖纹理的消费者，表示质量提高也可能使定位失败。一个受限替代分支用单目depth提供形状，再由有效sensor depth锚定metric尺度，在已标定坐标中做几何注册，而不要求纹理render一致。形状补全、尺度锚和robot-frame变换是三项职责，mask、可见性、深度与初始化任一失效都可能破坏抓取；单物体几何处理时间不等全链操作延迟。仅有限刚性对象实验支持这一消费兼容性选择，遮挡、非刚体或尺度锚不可信时应重新观测、保留原depth/pose路径或停止动作，不由生成mesh自签安全。<!-- source-family:SF-2026-ARXIV-2512-24428 -->

生成 mesh 若用于扩增人类示教的仿真资产，消费者又不同：它可能只是与真实物体语义相似，而非同一实例，canonical 形状也没有可靠 metric scale。[一种受限分支](https://arxiv.org/html/2602.12734v1)从生成 mesh 的多视角 render 与示教 RGBD 建立语义对应，将匹配点投影到 3D，以带 RANSAC 的 7DoF similarity fit 恢复尺度、旋转和平移，再供 simulator 生成训练轨迹；这不是 full affine，也不从形状推得真实质量或动力学。匹配增加 render、对应搜索、人工验证与仿真筛选成本：89 个可匹配且语义合理的 mesh 切片不是所有生成资产，canonicalization 成功 proxy 与 VLM 同视角回答也不是同一 pose 真值。真实域仍需把偏大的配准资产统一乘 .8 作经验校正，且有深度、抓取与提前闭夹失败；生成 mesh 的任务结果也并非总胜过库资产。语义对应、尺度锚或闭环表现不可信时，应回退已校准资产、真实示教与重新观测，不能让模拟成功签发真实动作安全。<!-- source-family:SF-2026-ARXIV-2602-12734 -->

由实景扫描制备的仿真资产还可以用来比较候选策略，而不只扩增训练。此时视觉渲染与接触用几何是两份资产；先配对真实场景与模拟场景，再分别记录策略的原 checkpoint、为进仿真分布所做的跨场景混训、每个比较侧的实际适配及最终试验。[PolaRiS 的受限评价](https://arxiv.org/html/2512.16881v1#S4)采用短扫描与刚性物体，额外混训可改变仿真比较，也可因继续适配而扭曲它；相对相关不等绝对成功率校准，不明的权重身份更不能冒作同一策略的反事实。换相机渲染之后如果也重训，不能把全部差异单独归外观。应留出未参与调参的配对场景，分验排名和绝对结果，计入扫描/标定、几何和外观制备、示范、全部训练及模拟与实测。支持、参数或一致性不合时保真实任务评价、原策略和可校准的几何资产，不由渲染足够相似或较好相关批准真实动力学、机器人安全或仿真替代验收。<!-- source-family:SF-2025-ARXIV-2512-16881 -->

扩增示范还可以不模拟新动力学，而在同类刚性物体之间共同变换观察和动作：先学习模板形状到各对象的稠密几何warp，经表面校正转移人工标出的功能关键点，再按示范时刻的任务代价对齐新物体，同时纠正夹爪位置并重组点云。这里形状库只提出对应，功能点与对齐规则仍来自人工；只替换观察而沿用原动作，会制造视觉合理、交互却失配的训练对。它与仿真生成新轨迹并存，适用于所测刚性物体、形状对应与任务对齐有效的操作，不是从几何自动推得完整affordance或接触动力学。<!-- source-family:SF-2026-ARXIV-2604-15569 -->

[ShapeGen的必要消融](https://arxiv.org/html/2604.15569v1#S3.SS3)中，取消功能对齐或夹爪纠正都会损伤所测挂杯任务，支持两份变换共同验收；四任务、少量新物体也有退步切片，测试位置接近示范位置，不能扩成空间或所有形状泛化。扫描、分割、pose tracking、相机到机器人标定和静态背景仍是前提，刚体点云合成不保证软体、动态障碍或实际安全；形状库扩展的固定warp数也不等常数训练费用。应一起保留原示范、对象/warp、人工功能点、坐标约定和纠正后动作的身份，计入制备与policy训练；对应或动作验收失败时回真实示范、已校准资产与独立controller，不以生成吞吐批准真实执行。<!-- source-family:SF-2026-ARXIV-2604-15569 -->

组合能力的支持也可以在训练数据中扩展，而不只在线重排已有技能：用已有latent-task interpolation提出二技能组合rollout，在模拟器内执行，再仅把完整任务成功且满足步数预算的轨迹并入VLA训练。[受限离线增广对照](https://arxiv.org/html/2607.00351v1#S3)支持这种生成—验证—训练分责，不让latent线性混合本身成为物理有效定律；筛选过的约300–400条成功轨迹也隐藏了需计费的失败候选。LIBERO object-target重配与同架构ablation只支持有限桌面模拟，baseline没有同批合成/筛选预算，不能把差额都当新目标更优或真实机器人泛化。原policy的latent可分性、simulator/成功判定与轨迹身份须保留，全部生成、筛选、重训和独立新旧任务回归共同计费；组合越界、模拟真值或闭环支持不足时保真实示教、已验原子技能/显式连接与独立controller，不让合成成功自行签发实体安全。
<!-- source-family:SF-2026-ARXIV-2607-00351 -->

没有合格的完整组合示范时，还可以只连接训练目标，不拼造一条物理轨迹。对同一真实轨迹内相邻短技能，[SPRINT v1 §§3.2–3.3、附录 B.6](https://arxiv.org/html/2306.11886v1#S3)可用语言模型重标组合指令；对来自不同轨迹的 A、B，则给两条独立记录同一个组合指令，A 末端用「从当前状态继续做 B」的折扣价值作代理奖励，B 末端才用完成标签。正文以 Q 写此目标，实验用 IQL 的状态价值；它随训练重算，不是某一条已观测转移，也不是校准后的成功概率。任意配对可以留下一段语言没描述的衔接，也可能让 critic 在不受支持的终态上外推。真实短技能、重标注、价值来源和组合试验的失败分母应各自保留；少量厨房试验支持继续查这一分支，不能取代在 A 的实际终态验证 B，失配时保真实示范、已验连接或独立 controller。 <!-- source-family:SF-2023-ARXIV-2306-11886 -->

组成任务已经各自会做，也要验前一段实际交付的状态是否属于后一段能消费的人群；用分开试验的两个边际成功率相乘，会漏掉连接处的分布变化。[受限的组合训练对照](https://arxiv.org/html/2512.16861v1#S5)分别学习技能与连接，并比较是否另做重规划；给定真实停止标签的上界不能当作 learned stopping 表现。应保每段的入口和实际终点、组合失败的分母以及完整任务结果，并区分训练期可用的额外状态与实际观察。制备、转接、重规划和全部真实回归均计费；连接不稳、标签不足或超时则保固定小组合、重观测和独立验收，不从有限模拟切片批准设备执行或安全。<!-- source-family:SF-2025-ARXIV-2512-16861 -->

#### 换一套尺度或本体后，哪些误差会传到指尖

设归一化命令在 −1 到 1 之间，反变换为「命令 × 半量程」。同一台机器、同一权重，输出 0.5，半量程 3 cm 时恰好是接近红杯所需的 1.5 cm；若只把半量程换成 6 cm，就会下达 3 cm 的参考。排查换任务后的过冲时，先用旧记录回放两套反变换，才能判断是否需要重新训练。

归一化统计本身也是 policy identity：权重不变，只更新 state/action 的尺度或反变换，也会改变执行动作，不能把持续适配中的全部退化都归给 weight forgetting。一个替代分支在任务学习前，用部署 embodiment 的 motion range 做有限预校准，并将相同统计冻结用于训练、replay 与 inverse action transform；它减少跨任务坐标漂移，而不是从未来示教中提前得到任务答案。所测 state/action 联合配置也不能被解释为单独 action normalization 的因果收益。

coverage 不是范围越宽越好，过宽的归一化区间会把相同 normalized error 放大成更大的物理偏差。受限多任务流与少量 rollouts 中有基线更高、backward transfer 为负的反例，预校准轨迹数量和 motion 范围都属于合同，而非通用安全常数。新 embodiment、传感器范围或动作接口须重新校准并共同验收 policy，不能把统计作为无害 metadata 静默替换；校准不足、漂移或物理误差不合格时，保留原统计、任务局部适配及独立 safety controller/停机接管。 [必要机制与反证](https://arxiv.org/html/2609.21358v1)。<!-- source-family:SF-2026-ARXIV-2609-21358 -->

各个感知模块分别校准，仍不足以保证它们组合后的物理风险也已校准。先看同一轴上的恒速预测：令 `p`、`v` 为位置与速度估计，`H > 0` 为预测时长，`ε_p`、`ε_v` 为两项估计误差，则未来位置误差为 `ε_H = ε_p + H·ε_v`，因而

$$
\operatorname{Var}(\epsilon_H)=\operatorname{Var}(\epsilon_p)+H^2\operatorname{Var}(\epsilon_v)+2H\operatorname{Cov}(\epsilon_p,\epsilon_v).
$$

最后一项正是单报边际方差会漏掉的依赖；这里的正负相关判断针对这一标量轴与正时长，多维状态须保留相应协方差矩阵，不能只报一个相关方向。[受限模块组合分析 §II](https://arxiv.org/html/2609.23731v1#S2)给出了这一误差传播关系。

位置与速度估计若各自只报告边际方差，预测位置 `p + H·v` 还需要两者的误差协方差；把相关误差当独立，会在正相关时低估未来不确定性，在负相关时过度保守。模块接口因此要携带可估的联合依赖，或对未知相关给保守上界，并以**规划器实际消费的未来状态覆盖率与闭环结果**重新验收。保守界会增加停机/等待，联合估计则需要同分布校准样本；两者都不能由单模块的 95% coverage 自动推出。现有证据只来自受控移动障碍模拟，不能据此声称真实机器人满足碰撞概率保证。<!-- semantic-body-binding:SF-2026-ARXIV-2609-23731 -->

从人类视频构造机器人训练轨迹时，还须先把各感知模块的尺度/坐标接到同一场景，再按static、grasp与moving阶段选择可用pose来源；单模块结果合理不保证手—物交互在组合后相容。随后可用模拟训练的目标本体root候选，让IK与声明代价筛选，而不把视频重建直接作为action。[EgoInfinity的受限接口](https://arxiv.org/html/2606.17385v1#S3)让重建、交互修订、候选root与执行消费者分责，但逐帧IK可行不等整段任务完成、无滑动或接触力正确。127K小时是上游corpus，本处理片段仅106，少量真机展示不认证全源吞吐或任意视角/本体；近静态camera、粗grasp和换robot重训/标定限制仍在。感知/尺度、筛选修订、模拟root训练、多候选IK/后处理与真实闭环均付费；pose、接触或控制支持不合时，保原视频/Unknown、可信本体示教和独立controller，不让自动标注、可达率或‘any-view’名称批准真实物理提交。<!-- source-family:SF-2026-ARXIV-2606-17385 -->

冻结 source policy 并不自动使异构机器人共享 action space。一个受限分支把 arm centerline、TCP pose 与 jaw 状态编码成共同的 25 维接口，并将视觉中的机器人移除、补齐背景，使 observation 与 action targets 落在同一 canonical 空间；当前观测形成条件，future geometry 只用于训练。共享模型产生的是这一几何接口的 proposal，target embodiment 的标定、kinematic decoder 和 controller 再负责将它转换成可执行命令；无 target-task 示教或权重更新，不等于没有 target 工程。它与共享手部骨架监督是不同分支，不能把某一 body layout 的先验静默当作真实观测。

受约束解码还须保留哪些身体自由度来自先验、哪些由传感器更新：rigid 分支保留 body intent 并消费 TCP/jaw，continuum 又保留 orientation，这不是完整 body state 的现场恢复。有限仿真对照中，视觉与 action canonicalization 的去除存在联合混杂，wrist 分支也接近主结果；少量真机定性任务不证明任意 embodiment 的零样本成功或安全。source 统计、几何 schema、target calibration 和 decoder revision 必须一同绑定，decoder/反馈与物理约束有独立验收成本；坐标失配、反馈不足或超出运动范围时，保留原 embodiment policy、显式 retarget、重新标定及 safety controller，不以共享表示授权执行。 [必要机制与反证](https://arxiv.org/html/2609.21983v1)。<!-- source-family:SF-2026-ARXIV-2609-21983 -->

不同多指手型还可以共享学习到的动作坐标，而不先复制整条关节轨迹。直接使用原生 joint space 在单一手型中清楚、无需额外 codec；跨手混合训练时，关节数和指长差异则要求先声明生产者与消费者。一个受限分支从各手的 joint limits 内采样姿态，用手型专属 encoder/decoder 重构自己，同时让同一个 latent 经其他手的 decoder 产生姿态，以 forward kinematics 的拇指–手指距离和方向对齐它们；Gaussian regularization 只塑形分布，不认证动作语义相同。这个阶段不需要成对跨手示教，却仍依赖人工手指对应、kinematic model 和本体范围。训练 VLA 时冻结这些 codec，以已执行动作的 latent 作状态条件，预测下一 latent action chunk，再由当前手型的 decoder 返回原生关节命令；hand identity 选择 codec 而非显式送入共享 backbone。<!-- source-family:SF-2026-ARXIV-2603-10158 -->

冻结 codec 能让 policy 复用一致接口，不使未适配的新手型自动可执行。所谓 zero-shot 只限已有 codec 的手型与未训练任务组合；随机姿态重构和 pinch 几何也不是接触力、碰撞或成功的替代真值。必要对照中去掉跨手几何约束可改善自重构却显著恶化跨手方向，因而应分别验 codec 重构、目标手几何和真实闭环任务；有限四手/十任务与少量实机试验不签任意本体、安全或无退步保证。Codec 预训练、kinematic 标定、示教、VLA 训练和部署解码都付费，时序打包与 decoder revision 应和 action schema 一同冻结，完整控制 deadline 不能由局部训练时长推出。目标手无有效 codec、几何失配或反馈不足时，保留原生 action policy、显式 retarget、较短 chunk 重新观测与独立 controller/停机接管，不让共享 latent 授权物理提交。 [必要方法与反侧](https://arxiv.org/html/2603.10158v1)。<!-- source-family:SF-2026-ARXIV-2603-10158 -->


共享的物理坐标仍可能包含不同来源的运动分布，因此“哪个decoder”不总由当前机器人的外形单独决定。一个[受限人到机器人迁移分支](https://arxiv.org/html/2611.04391v1#S2)先把重建人手与机器人动作都变到同一robot-compatible wrist–hand schema，再用共享temporal encoder、按数据来源分开的完整temporal decoders学习chunk latent；冻结codec后，policy预测其posterior-mean targets。部署固定使用人类数据分支的decoder，输出已经是共同机器人坐标，仍须经过同一反归一与IK，不能把它误当原始人手命令或再重复retarget。两branch保留的是源轨迹实现差异，共享latent不授权任意新本体直接消费。

无配对示教时，还可用每份观察自身的当前手部几何监督VLM条件adapter，并以相对chunk位置的跨来源centroid约束动作latent，配合variance/covariance项抑制塌缩；当前几何target与未来动作target必须分开保存。相同chunk位置不是同一语义阶段，均值更近也不保证逐样本动作同义，原有限对照的加权任务进度不能改写成完整成功率。其unpaired仍使用机器人预训练、源robot示教和同场景人类示教；额外codec训练、视频重建/标定、policy适配、解码/IK与闭环回归全部付费。坐标、source-decoder身份或真实任务质量失配时，保原生动作监督、显式retarget与已验controller/短chunk重观测，不由共享latent、较快成功轨迹或少量目标任务数据批准零机器人先验、任意场景迁移和物理安全。<!-- source-family:SF-2026-ARXIV-2611-04391 -->

跨手接口也可先以 shared contact surface 为中介：联合 retarget wrist 与 fingers，再对齐 context 视图；目标 policy 输出每根手指相对其当前 frame 的 SE(3) trajectory，由 hand-specific controller 消费。[CIMI 的受限分支](https://arxiv.org/html/2610.41028v1)因此把示范接触几何、动作坐标与本体执行分开，同维 pose 不会自动得到可直接执行的跨手动作。

Pose target 不是 wrench/摩擦真值，额外 friction tape 也不等触觉闭环；retarget、视图和控制配置一起改变时，整套效果不能唯一归一个接口。接续执行八步的 commit 时窗、有限任务和每次采样费用应绑定，不能用一条平滑轨迹保证接触成功；标注/retarget、视图制备、policy 训练、各手 controller 与真实抓持回归都计费。几何、坐标或接触反馈失配时，保原生动作示教、显式 retarget/IK 与已验 controller，重新观测或停止，不由共同 contact surface 授任意新手迁移和安全。<!-- source-family:SF-2026-ARXIV-2610-41028 -->

跨手抓握也可先避开不同关节数，直接在各link的刚体pose上生成：节点保存SE(3)姿态，相对边由节点重新计算，在放松关节连接的空间去噪，再由目标本体IK恢复原生joint。[受限关系表示分支](https://arxiv.org/html/2510.12724v1#S3)由此把关系自洽与机构可执行性分成前后两层，网络输出自身不包含完整collision/joint-limit保证，后续IK亦须独立检查而非只证明可解。URDF/几何编码、link对应/填充、坐标与本体decoder、观察支持和IK版本必须共同保存；多手训练不等任意新手zero-shot，训练测试都有的部分遮挡也不等未知遮挡泛化。固定batch的内存与各自max-fit的吞吐是不同预算，局部含IK每grasp速率不代表完整感知到执行SLO；扰动下位移小也不是所有抓握安全。几何/codec训练、图构造、全部denoising、IK与实体抓持/碰撞回归均付费；新本体、遮挡、可达或接触失配时，保原生joint模型、目标手示教与已验显式planner/controller，必要时拒绝抓取，不由关系一致批准物理提交。
<!-- source-family:SF-2025-ARXIV-2510-12724 -->

若不先在放松的link-pose空间生成再做IK，也可以直接让原生关节状态参与场景查询：为每个已知joint保留可学习的等变embedding，经真实forward kinematics的旋转作用变换，用parent–child相对旋转和prismatic位移条件化，再与两个全局pose查询组成Dg+2个queries。它们变到scene frame读取多尺度点云，再回本体frame，由pose查询的向量分量解码twist、joint查询的标量分量解码关节速度。[受限多本体grasp flow分支](https://arxiv.org/html/2510.27420v1#S5)由此把可变关节数、FK与flow消费者连在同一接口，而不是仅对齐向量长度；joint顺序、parent树/轴向/单位、局部原点、FK版本及每joint资产须共同绑定。这里实际用五种已知夹爪的固定可学习embeddings，通用encoder/未知本体zero-shot、URDF自动导入、underactuation masking与partial-cloud测试仍属未做，不能把几何条件化改称任意新手机构已可执行。软学得的joint限制和等变性不提供完整body/self-collision或接触保证；候选pregrasp还需按既定closing、碰撞与稳定性独立验收，不把静态grasp分布当长程控制。有限多本体对照在Allegro反退，单本体亦低于所引OrbitGrasp，数据/总更新和候选筛除人口不同；局部批采样或kinematic模块计时不代实时闭环。全部FK实现/标定、示教候选与仿真筛选、FPS/KNN/编码、各joint资产与训练、全部flow步/无效样本和真实controller回归都付费；本体、观测或接触支持不合时，保原生joint模型、目标手示教/显式IK与已验planner/controller，必要时停止，不让共享网络或较快组件批准物理提交。
<!-- source-family:SF-2025-ARXIV-2510-27420 -->

共享动作码还可以主要服务训练对齐，而不成为部署时的动作解码器。一个受限跨本体分支将当前/未来视觉特征和原生state/action分别编码，经共享量化形成fusion codes，再跨重构视觉后果与动作；本体专属输入输出接口仍保留。在VLA中，预测fusion token可作辅助目标，实际连续action head却消费共同backbone特征；在world-model消费者中，又可只读量化前的action branch以避开未来视觉泄漏。因而“统一token”必须随生产目标和实际消费路径解释，不能从token命名或t-SNE聚类批准跨本体动作等价。

[UniT的受限对照](https://arxiv.org/html/2604.19734v1#S3)支持视觉后果锚定的表示分支，不证明隐藏因果状态或未知本体可直接执行；human-video增益仍需机器人适配，world-video分数也不是action成功。视觉teacher、共享codec、原生decoder、额外人类数据与VLA/action训练均付费，应分别验cross-reconstruction、目标任务闭环和实际部署consumer。码或本体接口失配时，保留原生action、已标定codec与显式retarget，不把辅助预测正确代替控制器、安全边界或真实动作提交。<!-- source-family:SF-2026-ARXIV-2604-19734 -->

跨来源动作监督还可先共享较窄的translation bridge，而不要求人视频已有完整robot action：在当前camera frame中记录未来wrist的平移，另为机器人保留原生SE(3)与gripper分量；以缺失分量mask区分‘未标’与零值，再通过robot样本中的bridge添加/替换使两份接口共同获得训练支持。[受限共享桥](https://arxiv.org/html/2606.28133v1#S3)把相机坐标、可共享运动与本体动作监督分开，不是人体坐标已可直接执行，也不恢复人视频缺少的rotation、接触或手眼信息。固定camera时刻的参考、空缺wrist view和有效分量须随样本保存，部署仍需robot数据适配及目标本体闭环；progress分不等完整成功率，translation局部任务也可弱于完整6DoF。人手重建/标定、额外人/robot预训、缺分量训练和全部真实任务回归都计费；原文flow时间插值/积分方向未闭时不补solver配方。坐标、监督或动作质量不合时，保原生动作、显式retarget与目标本体示教，不由一个共享bridge批准任意迁移和物理安全。<!-- source-family:SF-2026-ARXIV-2606-28133 -->

共享运动词表还可先监督推理，再用观察到的后果选择候选，而不让动作专家直接解码这串 token。[ThinkWorld 的受限分支](https://arxiv.org/html/2610.37666v1)先把机器人与标注人手运动规范化为 delta EEF，经离散 tokenizer 做 CoD SFT，同时让 CoD 后的查询预测真实 future 的冻结视觉特征；future frame 只构造 target，不进 VLM 输入。随后在无动作标签视频中采多个 CoD，由固定的未来预测器比较其预测与观察后果，以强调变化 patch、仍保背景贡献的相似度作 GRPO reward，并用监督 replay 维持运动 grounding。这将可扩展后果监督接到已有运动空间，不是从零无需动作标签，也不证明人手与机器人运动学等价。

后果相似只是所用 predictor/特征的代理，相同变化可能对应不同动作；相机与外部因素也会改变结果，不能由高 reward 推出可执行或任务成功。连续 action expert 消费被目标塑造的 VLM 表示，而非 CoD tokens；部署不运行 CoD/future prediction，仍须目标本体适配。有限累加消融、单训练 seed 和部分反退不隔离每阶段唯一收益。标注/规范化、冻结预测、多候选 RL/replay、适配和真实闭环回归均付费；grounding、预测支持或净控制质量失配时，保监督动作、可信示教与短 chunk 重观测，不让 motion thought 或 imagined future 取得执行权限。<!-- source-family:SF-2026-ARXIV-2610-37666 -->

动作codec也可以只提供适配训练的参照，而不生成线上动作：分别学习source与target动作chunk的encoder，让target latent受source aggregate约束，再用冻结target encoder比较加噪动作与clean示教动作，把距离梯度写进policy训练目标。一条[受限latent-guidance分支](https://arxiv.org/html/2509.02055v1)依赖训练GT，部署时没有这份参照，不能称实时安全shield或凭冻结encoder保证动作守约；同维latent、Gaussian分布近似和重构好也不认证跨本体的物理语义或当时环境可行性。其flow场与训练拟合式的方向关系、近端系数边界尚未闭合，此处不采用准确更新配方或“全程朝目标”的保证。有限任务仍有成功率退步，单轨迹相对force图不授碰撞或绝对力界。source/target数据、codec与动作schema、加噪和policy目标须共同绑定，全部额外codec训练、梯度计算、采集、调参及独立闭环回归均付费；方向、接口或任务质量无法验收时，保留原native-action微调、已标定codec与独立controller/停机接管，不由latent距离下降批准物理提交。

<!-- source-family:SF-2025-ARXIV-2509-02055 -->

机器人任务复用多份视觉先验时，还可先把各teacher的特征蒸馏进共享视觉基座与expert库，再冻结这份产物，只为新任务重学router和policy head。[VER的受限分支](https://arxiv.org/html/2510.05213v1#S3)把teacher制备、视觉表示与动作适配分开：部署选择已蒸馏的路由/experts，不等每步运行全部原VFM，也不让expert自动具有真实知识或任务语义身份。按patch分配路由与训练时从较多专家逐步收紧到Top-K，是另需验收的支持/预算选择；更多K也会在局部任务退步，选中少数只约束活跃计算，不消除全部expert驻留、dispatch和已有训练。原<0.4%仅router增量口径，不能替整个policy、预训练与任务示教报价；新增expert分支还须支付新训练，不同时声称全库始终冻结。Teacher/初始化、全部蒸馏、router/head训练与K搜索、真机和旧任务回归均计费，有限任务/扰动与局部推理秒数不授通用控制或SLO。视觉支持、路由或闭环质量失配时，保留已验单视觉编码器、固定路由/原policy、短chunk重观测与独立controller，不由参数少或特征互信息批准动作安全。
<!-- source-family:SF-2025-ARXIV-2510-05213 -->

高层也可以选择同一动作denoiser要读取的visualcondition分支，而不为每个阶段驻留一份完整动作policy：将视觉/本体feature经稀疏expert混合成条件，所有分支仍由共同diffusion网络生成动作。[MoE-DP的受限分支](https://arxiv.org/html/2511.05007v1#S3)用低entropy与批平衡促路由分化，再从标注示教建立阶段到expert的绑定，供高层按当前观察选择；激活相关不证明独立技能语义，强制路由也改变原条件分布。应分别验expert/阶段身份、真正Top-k负载、切换处状态与动作连续性，不能从换顺序的有限成功批准任意组合或故障恢复。全部expert/denoiser训练、checkpoint搜索、示教/VLM绑定、感知/采样与真实nominal和扰动回归均付费，condition较稀疏不免共同denoising或安全controller。阶段、接续或预算失配时，保原自动router、已验完整policy/固定技能顺序与短chunk重观测，必要时停机接管，不让高层选expert取得物理提交和通用恢复权限。<!-- source-family:SF-2025-ARXIV-2511-05007 -->

### Privileged 3D Teacher 可以留在训练期，不能冒充运行时观测

显式 depth、point cloud 或 3D module 留在部署路径，能提供可检查的几何输入，也会增加传感器、标定、延迟和
artifact compatibility；纯 RGB policy 的接口更轻，却可能只记住固定视角下的 observation-to-action 对应。两者之间
存在一个 training-only 分支：训练时用冻结 3D teacher 为 task-relevant object 产生 shape、surface 与 spatial-layout
target，将 VLA 中间视觉特征投影到 teacher space，并只在目标 mask 覆盖的 tokens 上增加 alignment loss；部署时移除
subtask decomposition、detection、segmentation 与 3D teacher，感知侧回到原有 RGB-language policy。

<!-- semantic-body-binding:SF-2026-ARXIV-2607-25912:start -->
这种设计改变的是 training supervision，不是 runtime observation schema：teacher 拥有 privileged target，student
representation 承担蒸馏结果，原 action expert 仍输出 proposal，controller 与 safety envelope 继续拥有物理提交权。
它用额外 teacher forward、object grounding、mask 与跨表示投影，换取无需在每个 control step 运行 3D pipeline 的
轻量部署；代价是自动 subtask、检测或 segmentation 错误会变成有偏监督，teacher geometry 与 student token grid 的
插值也可能丢失精细结构。LIBERO、CALVIN 与有限 Piper-X 实机结果只能支持所披露 policy、训练配置与 object-centric
任务，不能证明蒸馏表示等价于实时 metric geometry、可在新 embodiment 保持标定，或足以承担安全判断。teacher 或
mask 质量不可靠时应回退原始 RGB policy；任务需要精确尺度、碰撞或接触约束时，显式 3D state estimator 仍应留在
运行时并接受独立校验。
<!-- semantic-body-binding:SF-2026-ARXIV-2607-25912:end -->

训练特权也可先用来塑造一个容忍预测误差的输入接口，而不只监督视觉feature：先在仿真中给policy带结构化噪声的特权目标距离，另从视频学习视觉—语言目标距离，部署再替换这一路标量。[VLD的受限分支](https://arxiv.org/html/2512.07976v1#S3)让误差模型成为交接条件；视频中的剩余帧数只提供相对进展监督，不是最短可达距离，混合分布置信也不等到达概率。原policy仍读取定位、本体或障碍相关状态，不能将这条替换写成纯RGB单标量完成全部导航。

局部替换对照比直接距离回归更好，却仍落后特权真值；使用置信也会退步，近似目标导致的false stop和timeout须独立保留。应保存视频/目标条件、距离归一、特权噪声、policy其他输入与停止规则，计视频制备、距离训练、全部仿真RL与真实支持回归。误差、目标或传感支持失配时，保可靠定位/明确目标检查、原策略与较保守停止，不由排序一致或特权仿真训练批准米制距离、任意目标泛化和sim-to-real安全。<!-- source-family:SF-2025-ARXIV-2512-07976 -->

教师的训练期目标也可以是对象条件的弱risk图，而不必是可信几何feature：冻结检测器先给框/类别，将图像与状态交VLM排序评分、画成PV target；在各相机设可学习query，经标定投影、可见性与位置采样读取共享BEV，再让辅助head回归这份target，梯度写回原感知—规划表示。[一条受限risk-distillation分支](https://arxiv.org/html/2511.14499v1#S3)由此把离线teacher造标、跨视图辅助读出与原planner分责，不是两个运行时planner协商，也不让模型命名的risk成为事故/因果真值。纸面部署可不运行原VLM，具体辅助head是否实测删除、每物体重叠mask/输出decoder与零额外时间仍未核，不把训练图的色带当执行证明。标定、teacher/框与排序、target人口、BEV/PV对应和原planner版本须共同保存；原Diff_Risk的GT来源/范数口径未清，不拿它授独立风险校准。有限同base感知与短期planning可改善，3秒ADE却退，Dev10小切片/不明rollout统计也不能认证实车安全或独立因果。全部VG/VLM/CoT与造图、投影/aux联合训练、原backbone规划和独立闭环回归都付费，10Hz数据采样非执行延迟，50M/10倍等无同配置计时不作净速。标签、坐标或真实规划质量失配时，保原无该辅助目标的planner、可信几何/监督与独立controller，不由更像teacher的BEV或省在线VLM批准零总费、事故风险可信和物理提交。<!-- source-family:SF-2025-ARXIV-2511-14499 -->

训练特权也可以直接进入policy的输入，而不转成独立feature或动作蒸馏loss：在示教采集时同时记录关系图，把对象间几何/道路关系序列化成导航prompt，沿原动作目标适配语言主干；部署再撤去这份图，只让原视觉与命令继续提出动作。[一条受限关系prompt分支](https://arxiv.org/html/2511.11266v1#S3)因此改变训练时可见的支持，不使新增真值关系成为运行时观测。它与辅助teacher目标不同，student可能借额外输入走捷径，故应分别保留训测均无、仅测有、仅训有和训测均有的四种配置，并与相同采集数据的无图继续训练比较。

撤图后仍有局部闭环收益，只支持对应policy和观测人口，不证明内部已保真关系或所有图内容都可丢弃；ActorOnly删去道路/监管信息，也不能由较短prompt取得完整通行知识。图的真值/派生来源、关系类型/抽象、序列化次序、导航prompt和训练部署的实际可见域须共同绑定，文字fence不提供执行安全权。原有限模拟中，格式与模型偏好不同，部分撤图配置及细分违规指标反退，配置选择/汇总口径不等独立安全证明。GT采集/抽图、长prompt、适配与搜索、全部原感知/规划和闭环回归均付费；关系支持、撤除迁移或净质量预算失配时，保无图policy、经独立核验的显式状态与较短规划，并由原controller/安全包络决定提交，不让训练期关系标签授权真实道路行动。

<!-- source-family:SF-2025-ARXIV-2511-11266 -->

特权参照还可以直接监督训练期的动作分布，而不只对齐视觉feature：先用辅助时序Transformer训练masked对比表示，随后移除该辅助模块、冻结真正留给policy的encoder与projection，再让拥有额外状态的teacher在早期提供KL指导并逐步退出。[OMC-RL的受限分支](https://arxiv.org/html/2510.05692v1#S4)要求辅助路径和部署consumer分别验收；key侧也加时序模块会在所测配置退步，冻结表示不保证它已是任务充分状态。退火同时改变RL和teacher项的相对更新，不能只按teacher权重解释；训练特权也不成为部署可见信息，学生仍需自身状态与goal。有限实机依赖外部定位且扰动下仍会失败，covering/表示距离条件不授策略最优或sim-to-real保证。全部teacher/轨迹、辅助训练、PPO、定位与真实监护回归均付费；支持、观测或净质量不合时，保原表示/显式可靠状态、普通策略训练与独立controller，不由弃模块或冻结批准安全、全部能力保持或生产净速。

<!-- source-family:SF-2025-ARXIV-2510-05692 -->

几何目标也可以预测未来，却仍只作为训练期的单向读出：用带未来时刻与mosaic位置的register读取因果history特征，经预训练但可适配的几何head回归未来深度，梯度再写回共享视频—动作骨干。[受限WAM接口](https://arxiv.org/html/2606.14048v1#S3)同时限制future action只读history与自身noised action，不读register或future video states；clean未来是监督目标，不是已获观测。这里需要分别验收forward可见性和梯度写入，删掉辅助head本身不能证明训练没有走捷径。部署移除register/geometry分支，只保真实观察和已执行action历史，并不把训练出的几何proxy认证为米制状态、持久对象身份或安全许可。更多双向连接可提高局部action分数却损geometry并增费，较轻action路径也仍可能慢于专用VLA；teacher制备、伪深度、额外训练与完整闭环回归都计费。mask、时间/视图身份、geometry或动作质量不可信时，保留原RGB policy、明确几何观测与短chunk重观测/独立controller，不由更好未来重建批准物理执行。
<!-- source-family:SF-2026-ARXIV-2606-14048 -->

3Dteacher也不必逐patch拉近student与teacher的feature向量：可改蒸馏各自的同view/跨view attention关系，再以patchgrid上的transport距离比较分布，让student保留部分原表示自由度。[RIGID的受限对照](https://arxiv.org/html/2610.24705v1#S4.SS3)发现pointwise对齐与较低有效rank、较差部分扰动表现同现，但rank扰动也改变优化，不能认定rank是唯一因果；learnedQ/K关系与2D cost也不是物理3D对应或camera不变证明。不同任务仍可退步，teacher层、demo支持及真实grounding限制外推。VGGT、投影/transport与全部训练计费，几何代理偏置或净action质量不合时保原视觉表示、较弱/不对齐与独立闭环评估，不由feature更像3D批准真实空间理解或安全。
<!-- source-family:SF-2026-ARXIV-2610-24705 -->

#### 部署后还要预测什么，动作生成器在哪一步读取

几何监督也可保留为部署时的预测接口：先把 occupancy 压成 continuous spatial latent，让 RGB 模型预测它，再把该 latent 接回 trajectory head。若训练动作只消费 ground-truth occupancy，部署却消费预测结果，重建指标相近也不能消除消费者失配；应另用 self-predicted 条件训练和闭环动作验收。[有限导航对照](https://arxiv.org/html/2603.09163v1#S6.SS4)中，去掉这个阶段几乎不改 occupancy IoU，却显著降低导航成功，另一个变体的重建更好而动作更差。单 token 因而只是一种任务相关压缩，不恢复真实障碍或允许通行。occupancy 标注/重建、双阶段训练、额外预测和远程控制均付费；几何或通信不可信时，回退显式 state estimator、较短 waypoint 与已验 controller，不能由辅助表示分数签发物理安全。<!-- source-family:SF-2026-ARXIV-2603-09163 -->

video预训练留下的先验也不要求policy继续预测完整未来像素。一条[受限motion–action分支](https://arxiv.org/html/2611.05062v1)将估计的三维点轨迹转成相对首帧的累计位移，clip并渲成RGB后沿用video VAE，与连续action共同去噪；无动作标签的人类视频只提供motion监督，机器人数据再提供原生控制标签。它把未来表示的容量偏向运动而非外观，不是新取得真实三维观测，也不证明首帧坐标下的估计已经严格消除相机误差或跨本体差异。

有限matched目标对照中，换成video预测或再加入video目标反而降低policy成功，提示更多未来监督不是单调收益；但改变的序列/目标与数据预算也须分账，attention偏向motion和读取真实future的inverse-dynamics probe不建立部署中介的完整因果。所预测motion与action仍可能不一致，同一运动也可能有多种动作；遮挡、tracker误差与陌生物体都保留失败入口。离线跟踪/pose、混合训练、全主干多步预测与整actionchunk执行后重观测均付费，规划时延的不同硬件表述不拼成统一控制频率。需要外观状态、运动监督不可靠或闭环未验时，保原video/直接action分支、可信观察与独立controller，不能由几何想象更好批准物理提交。 <!-- source-family:SF-2026-ARXIV-2611-05062 -->

Video模型的先验还可在部署时只读一次，而不继续生成未来帧：用初始图像、语言与固定噪声，在flow的噪声端取得latent velocity，经压缩token作为另训动作policy的条件；后续policy仍读新RGB与本体状态。[受限KAM分支](https://arxiv.org/html/2607.04652v1#S3)读取的是生成目标定义下的latent响应，不是光流、真实3D运动或动作标签；episode内固定也意味着场景变化后会过期。相同policy接口替换mask的局部对照支持这份条件可有增量，却在部分点接触/扰动任务反退，噪声端也非逐任务最优。主模拟对照与另改prefix注入的少量实机可行性不拼成跨backbone受控证据。冻结大video模型、提取/缓存、条件压缩、policy训练与全部闭环都付费，稳态chunk计时不包含首次提取；先验失配或总预算不合时，保原无prior/mask条件、短chunk重观测与独立controller，不以一次查询或latent方向批准真实运动和安全。 <!-- source-family:SF-2026-ARXIV-2607-04652 -->

Video先验还可按当前噪声状态供action decoder读取，而不是只提一次整episode固定条件：先用robotvideo适配视频主干，再冻结它，对partial-noised未来读选定层hidden，另训action flowdecoder。[mimic-video的受限分支](https://arxiv.org/html/2512.15692v1)不必完整生成未来视频，却仍执行视频forward与多步action采样；GTfuture/noisyGT的oracle支持不能搬给部署。应保存视频/动作时钟、取层/noise、训练数据与真实动作标签，分别验条件质量和闭环动作；最优噪声程度依task，部分任务仍弱于原VLA，10%actiondata不抹视频预训/适配成本。全部主干资产、robotvideo LoRA、hidden提取、action训练/采样与实机回归都付费；未来、动作或deadline支持不合时保原直接action/无prior路径、短chunk重观察与独立controller，不由少label或一次video查询批准物理因果与安全。
<!-- source-family:SF-2025-ARXIV-2512-15692 -->

未来条件的带宽也可单独限制：让每帧、每视图的future-world module只输出一个token，再以联合latent/action flow学习它与动作的关联；这不删除原视觉encoder，也不是把整条VLA输入压成一token。[受限未来条件接口](https://arxiv.org/html/2605.07931v1)改变的是预测condition的生产与消费，固定的fusion系数不能写成动态view权重，latent回归更不认证完整世界分布或真实未来。最佳token数依训练预算与配置，full-token的OOM/超时不等纯信息瓶颈证据；表格口径冲突和按suite选择配置也不支持统一收益或随horizon单调改善。Teacher、编码、pooling、联合训练与未来ODE全付费，局部FPS不替完整控制deadline。压缩、预测或动作质量失配时保留原观测、较宽/显式condition与独立controller，短horizon重观测或停机，不由单token或联合生成授权物理动作。<!-- source-family:SF-2026-ARXIV-2605-07931 -->

动作与未来条件还可以由分别训练的两个生成器在采样中反复交换，而不先生成完整动作再单向预测后果：dynamics条件于当前观察和动作，policy条件于当前观察和未来图像；部署时二者各从噪声出发，把当前flow向终点的外推预测交给对方，再交替推进。[DAP的受限分支](https://arxiv.org/html/2510.27114v1#S3)将expert与random轨迹用于dynamics、仅expert用于policy，改变的是动作生成中反馈的消费时点，不是未来预测已成为真实观察或两网络必然互相纠错。训练policy读取真实future、部署读取生成future的支持差仍须验；首次相互外推的求值顺序未闭时，不照补完整执行recipe，也不从线性条件bridge推exact joint采样。有限四任务中某些动作MSE仍劣于DP、expert图像质量劣于另一基线，三OOD又分别绑定不同任务，不能由平均成功或参数量接近批准通用物理理解/实时控制。示教与random采集、VAE和两模型训练、每步双forward及真实闭环全计费；预测支持、互条件稳定或deadline失配时，保原观察、普通BC/diffusion policy、较短chunk重观测与独立controller，必要时停机，不由内部预测自洽取得动作提交权。
<!-- source-family:SF-2025-ARXIV-2510-27114 -->

动作与未来也可在同一个联合模型内保留不同生成时钟，而不要求共享同一噪声状态：以真实观察/指令作条件，action和future embedding各自加噪、各自预测flow，在shared attention交换信息后仍走各自参数路径与time embedding。[DUST的受限双流接口](https://arxiv.org/html/2510.27607v1#S4)由示教学习两者的联合统计，干净future是训练target而非部署已见事实；独立噪声并不识别do(action)物理因果，embedding自洽也不认证完整环境或安全。部署可让future较密更新、action间隔更新并暂持旧值，但须绑定两流clock/state、求值顺序、更新/holding规则和停止；有限Euler、近似field与异步步长不自动保持精确joint law。当前打印noise日程/触发与重算细节未闭，不拼完整sampler recipe。固定四次action更新仍可能付十六至六十四次共享模型前向，不能按action计数报价，也不能预设多步单调更好；GR1和PnP更多步有反退。全部示教/额外视频预训、future target编码、两流训练、所有联合前向、感知/控制和独立实机回归均计费，带半成功评分的有限试验不代碰撞或控制deadline验收。时钟、预测支持、动作质量或净预算不足时，保原BC/diffusion policy、较短chunk和真实重观测/独立controller，必要时停机，不让联合预测或较高平均成功取得物理动作提交权。
<!-- source-family:SF-2025-ARXIV-2510-27607 -->

外部world-action model还可以同时提供两类可错prior，而不让生成未来直接取得控制权：将scene-evolution latent投影后以residual cross-attention补入VLM状态，另把粗trajectory压成一个action-generator prefix。后者是整体运动提示，不是每步目标、真实未来或flow初态；训练可以冻结prior生产者，却仍适配VLA与fusion，部署每个决策也继续支付生产prior的前向。

[World Pilot的受限对照](https://arxiv.org/html/2606.12403v1)支持分开比较latent/pixel与trajectory条件形式，但单token、少量去噪步和双路径只在受测人口有优势；部分本体/布局及原任务仍退步，WAM覆盖外两prior会一起失准。Teacher/WAM、在线预测、融合与动作训练、全部真机/新旧任务回归均计费，不由冻结或预计算训练条件报价为免费实时。Prior、场景或control预算失配时，保留原观察/policy、较短chunk重观测和独立controller/停机接管，不把更高OOD均值替代实际环境反馈或物理安全。
<!-- source-family:SF-2026-ARXIV-2606-12403 -->

#### 用经验、偏好或起点分布影响动作

先验也可以先组织policy的训练人口，而不只在每次动作前运行外部world model：分别从trajectory、环境状态和外部教师形成示教，再接在线RL；一步反思的滚动summary为下一步提供压缩条件。[受限经验增强分支](https://arxiv.org/html/2510.12693v1#S3)中的sim backend标签是训练特权，教师trace不是人类真实思考，summary也未被证明为充分状态。Turn-level value/GAE可以给该回合tokens共享advantage，policy更新仍按token ratio计算，不是整个response一份比率；冻结视觉或解冻低层也须按阶段声明。Prior来源/时间、summary、视觉/动作更新集与奖励/rollout须共同保存，seen/unseen模拟成功不授真机或安全。全部prior制作、预学习、在线交互/value/summary和闭环回归均付费，不同节点/时长/rollout配置不能并成一次完整成本。先验、压缩或环境支持失配时保真实示教/观察、较短history与原policy/独立controller，不由丰富经验或反思文本批准真实因果、充分记忆与物理执行。

<!-- source-family:SF-2025-ARXIV-2510-12693 -->

视觉偏好也可以直接更新policy，而不先拟合一份独立reward model：从观察轨迹取少量帧交VLM比较，用偏好约束policy与reference的动作似然关系。[PLARE的受限CPL分支](https://arxiv.org/html/2507.23391v1#SIV)省掉的是显式RM拟合，不是视觉teacher已经给出真实环境reward；帧采样会遗漏动作、接触与时序，偏好还可能偏向画面而非任务完成。轨迹人口、取帧/提示、VLM、reference与候选checkpoint须共同保存，分别验偏好一致与真实闭环成功。八checkpoint中选优和按任务选择dropout的表值，不是未选择policy的无偏测试；约十小时的外部偏好查询也不在较短GPU训练时间内。全部轨迹、VLM调用、直接偏好训练/选择和独立控制回归均付费；偏好、时序或实体支持失配时，保真实示教、普通BC/可信环境reward与独立controller，不由reward-model-free批准免费监督、可靠奖励或物理安全。<!-- source-family:SF-2025-ARXIV-2507-23391 -->

动作轨迹还可先按已知几何/接触规则切阶段，让offline偏好比较各阶段的policy/reference平均logratio与成本，再让online RL消费阶段potential差。[受限stage-feedback分支](https://arxiv.org/html/2512.05107v1#S4)把整轨迹偏好拆成局部条件反馈，却依赖训练期规则、模拟状态与阶段标签，不是只看RGB便无特权取得奖励。未经同轨迹人口、阶段顺序和链式条件统一的阶段比例，不能相乘代完整任务成功，更不能代安全。<!-- source-family:SF-2025-ARXIV-2512-05107 -->

Stage状态/切分、reference与cost、discount/终态potential和SFT→偏好→PPO各阶段须分别保存。较低chosen cost增加sigmoid margin时，固定其它量反会减小logistic梯度，不能概称优先增大低成本样本梯度；potential可望远镜求和也仍须增广状态/端点条件，不能只借PBRS名授同最优policy。全部示教/规划、偏好与规则制备、三阶段训练/交互、选checkpoint和独立实体回归均付费，少envsteps不等全费降低，阶段/任务亦有反退。规则、目标符号或实体支持失配时，保普通BC/整轨迹偏好或可信环境reward与独立controller，不由局部高仿真成功批准免工程、唯一信用和稳定接触。

与只作prefix的粗trajectory不同，生成动作的起始分布也可以由当前本体状态提出：用小MLP预测chunk各步共用的均值和对角方差、各步独立采噪，再让另读视觉与state的generator把它变为动作。[Learnable Source Prior的受限分支](https://arxiv.org/html/2606.17408v1#S3)将NLL/contrastive和flow目标共同回传给prior与消费者，不是直接执行均值，也不使该方差成为校准过的真实意图概率。受测直接执行均值失败，更多视觉、完整covariance或GMM也可反退；matched NoPrior只支持整个分支，换成非平凡mean的bridge对照不能宣称同一标准Gaussian普遍不适用。Prior/encoder训练、全部采样积分、选择与真实动作回归均付费，少epoch不等净墙钟，有限seed消融也未覆盖通用VLA或复杂本体。起点支持、状态身份或动作质量失配时，保标准起点/原生成器、较短chunk重观测与独立controller，不让更接近示教的初始分布自签最优动作、低费或安全。<!-- source-family:SF-2026-ARXIV-2606-17408 -->

#### 预测几何只覆盖了哪一段空间

部署几何预测还可以只覆盖候选路径，而不是恢复整张 depth map 或完整 occupancy。图像空间的 waypoint head 可联合预测各 waypoint 的标量深度，把训练和读出预算集中在当前轨迹；meter/cm 的尺度条件、相机/坐标与每个深度 target 的来源要一起绑定。它节省的是预测支持域，未覆盖的侧面障碍、机器人扫掠体与新路线仍需真实取证或独立估计；[受限路径深度分支](https://arxiv.org/html/2603.26322v1)的 navigation teacher 与操作 depth 监督也不等部署传感器真值。轨迹采样、监督制备、模型与 controller 校验均付费，不能让沿线低误差或有限无碰撞试验自签完整 collision check。尺度、遮挡或执行状态失配时，重观测、恢复已校准 dense/局部几何或停止动作，而不是把便宜的预测路径升级为安全通行。<!-- source-family:SF-2026-ARXIV-2603-26322 -->

还可以保留显式几何的输入schema，却用状态估计器替代无法持续获取的对象观测：由proprioceptive历史与未来reference motion预测对象相对pose、velocity和acceleration，再用预测R、p变换canonical点云，经adapter交给student controller；v、a另作条件，不是全部高阶量都直接投影进点云。这里reference motion是任务条件，估计点云是可错的控制输入，不是真实occupancy、障碍许可或物理状态恢复证明。[HAIC的有限对照](https://arxiv.org/html/2602.11758v1)有Slope/body误差退步，实机滑行60%、拉车加箱40%且完整试次数/CI不足，不能从几何接口授精准控制。状态估计、点云变换、adapter与控制训练均付费，外部PC/Ethernet与onboard描述尚未闭合，不能签实时全机SLO。对象、reference或坐标失配时回真实可用传感器/显式估计校验、较短任务与已验低层controller；控制提交仍由独立safety envelope决定。<!-- source-family:SF-2026-ARXIV-2602-11758 -->

## 闭环中的候选修正与执行交接

重观测不一定要求立刻重算整条动作chunk：可先从固定policy采多条候选，用辅助world model从同一真实初态预测各条的latent rollout；执行第τ步时，只把真实观察的编码与各候选第τ步预测比较，再执行最匹配候选的对应动作。Imagined rollout不随未来观测静默重置，切换也不能跳到另一候选的不同phase。它消费的是policy已有的局部恢复选项，不会在测试时凭空发明缺失策略；controller与safety envelope仍独占物理提交。

[DREAM-Chunk精确v1](https://arxiv.org/html/2606.18589v1#S4)的对照表明，恢复示教不足或latent不能区分未来时，多采候选不够；较长rollout的误差也会破坏匹配。候选前向、world-model训练/编码/预测、重观测和通信均付费，远端更多候选曾因延迟而降低成功，毫秒级辅助模型不认证完整control deadline。表征、phase或时间预算失配时，应缩短chunk、重新规划或回到原已验policy及独立接管，不把预测距离当真实状态或安全许可。<!-- source-family:SF-2026-ARXIV-2606-18589 -->

高层任务集合变化时，策略输出维数不一定随候选数增长：可让policy输出固定维坐标，再由显式映射器在当前剩余任务中选最近目标，交低层planner重新求路径；[受限协作分支](https://arxiv.org/html/2510.12477v1)只有规划/执行反馈成功后才更新任务集与reward。坐标query、被选任务身份、规划请求和实际完成因此是四个对象，最近并不保证最有益、可达或安全；新增/删除任务也会让相同query映到不同对象。应绑定剩余集合revision、距离/同距规则、当前人体/机器人几何和planner结果，不让策略选择自行删任务。抽象任务matrix与有限实体试验不是同一几何人口，同一碰撞guard下策略比较也不证明guard充分。感知/标定、策略训练、全部重规划与失败执行和独立人机安全验收均付费，重规划次数少不等总时间短。集合、几何或反馈失配时，保显式离散选择、已验planner/固定分配与停机接管，不由固定动作维数或任务reward批准真人安全和任意规模任务最优。
<!-- source-family:SF-2025-ARXIV-2510-12477 -->

多个机器人也可共享一套policy权重，却各自以本地观察和预先给定的本体/角色prompt产生动作，而不让一次模型调用输出整队联合控制。同步记录的协作示教可以拆为单机器人训练项；部署保持每个query的本地接口，并按控制频率调整chunk长度，让计划覆盖近似相同时间跨度。参数共享不等零复制/零推理，角色已知也不意味着模型自行完成任务分配；协调仍依赖本地视图中的队友行为线索。

[CHORUS的有限真机对照](https://arxiv.org/html/2606.12352v1)支持这种共享与分散执行的组合，但示教刻意保持关键队友/工作区可见，严格同步动作仍需集中式控制，较大延迟差也会失配。局部扰动恢复不证明ToM或任意队伍可扩，主任务部分得分也不等完整成功；集中基线同时改变camera接口和重采样。协作示教、混合适配、每机器人前向/驻留与独立闭环回归都计费。可见性、角色或时序不合时，保留显式通信、集中规划/同步、原单机器人policy与独立controller，不由无共享state批准物理安全。
<!-- source-family:SF-2026-ARXIV-2606-12352 -->

冻结的VLA可以先保留动作能力，只改它每步接收的语言，但改写并非总有益：同义指令可能被忽略，也可能触发更差动作。可先围绕行为narration搜索经真实rollout检验的语言序列，训练反馈policy；再另训improvement head，比较切换反馈与重复原指令的经验收益，仅在经校准的条件下切换，否则保留原instruction。语言提案、是否介入与低层执行由不同责任承担，不能由更顺的文本批准动作。

[受限语言干预研究](https://arxiv.org/html/2606.12299v1)支持有害类校准与拒绝介入的局部取舍，不提供任意OOD无害或物理安全：标签来自有限rollout，保证依赖cal/test可交换，原分位数公式在平分与非严格阈值下还需额外约定。Narration、搜索/交互、训练、校准与额外VLM闭环全付费；支持、校准或deadline失配时，保留原指令、可信controller、重观测或人工接管，不把冻结VLA或低FPR当安全证书。
<!-- source-family:SF-2026-ARXIV-2606-12299 -->

语言变化的介入也可以只在部分执行状态修改hidden，而不每步改写instruction：先从English训练轨迹估计action对语言与视觉输入的相对梯度敏感度，把高分reference标记为候选；部署用当前hidden检索English邻域，仅当足够邻居属于该集合时，向加权reference插值。梯度比负责提出在哪改，邻域与层位决定改向哪里；它们都不是当前动作正确、同物理state或真正语言依赖的证明。

[受限多语VLA对照](https://arxiv.org/html/2606.11906v1)支持把step选择与全程对齐分开验收，但部分语言仍由all-step更好，纯仿真与不完整的旧能力回归不能批准真机。English reference/梯度、索引与逐步检索、验证选参及全部闭环回归均计费，complete-rollout平均延迟不等固定step开销或deadline。邻域、翻译语义、幅度或控制质量失配时，保原hidden/instruction、较弱对齐与真实重观测，独立controller继续拥有动作veto，不由更接近English表示签安全或普遍迁移。
<!-- source-family:SF-2026-ARXIV-2606-11906 -->

### 改变候选轨迹：什么时候依赖动力学，什么时候只学残差

示范把夹爪放在正中时，向左和向右偏一点该怎样修正？记横向偏差为 `e`，修正量为 `u`。在示范点 `e=0`，`u=−e`、`u=0`、`u=e` 都给出零误差。若下一步偏差近似为 `e+u`，三个策略面对小偏差却分别会消掉它、保留它、把它放大一倍。一条局部最优轨迹往往缺少这些偏离样本；只拟合轨迹上的动作，区分不了三条曲线的斜率。

若动力学已知且可微，iLQR 一类轨迹优化器能给出局部反馈增益，即状态偏一点，动作该改多少。沿动力学继续传播，前一步修正又会改变下一步状态，由此得到整段动作对输入历史的导数目标。[Sobolev diffusion 式 (10)、(11)](https://arxiv.org/html/2604.19011v1#S3)先把目标写成整条去噪链结束时的轨迹和导数都要匹配（式 10）。要把梯度穿过整条链，训练时得保留或重算各步的中间结果。实际训练改为随机抽一个去噪步（式 11），既拟合该步预测的干净轨迹，也把预测轨迹和示范沿同一个随机方向投影，比较这两个标量对历史的导数。这样能用少量投影控制计算量。

部署时，后一步的带噪输入还依赖前一步的预测。逐步监督没有沿这条依赖链把全部导数乘起来，因此不等于精确匹配最终样本对历史的雅可比矩阵。学到的策略只给轨迹优化器提供初值，求解器和控制器仍要检查并修正。

[Sobolev diffusion的有限对照](https://arxiv.org/html/2604.19011v1#S3)支持这种监督接口，但每epoch约多一倍训练费用，交替收集又包含warm/unwarm双求解、失败过滤与dataset重建，不能把总改善唯一归于导数项。较长chunk省rollout却可能增TO迭代，需结算policy加solver的总时间；损失没有显式碰撞约束，已知可微动力学和可用feedback gain是前提。动力学失配、接触复杂、导数目标或净预算失效时，保留普通轨迹模仿、短chunk重观测与原TO/独立controller，不从仿真局部样本效率签发真实安全或通用VLA收益。<!-- source-family:SF-2026-ARXIV-2604-19011 -->


另一种导数消费方式不要求 policy 直接沿仿真梯度完成一次参数更新：先从可微 simulator 取得 action cotangent，经相对异常值裁剪与 RMS 归一构造局部 action target，再让独立 optimizer 多步拟合。[∇Mimic 的受限分支](https://arxiv.org/html/2610.41654v1)把仿真敏感度、目标步长与 policy 优化分开；target 的步长受限，不等多次 Adam 更新后的 policy 具有硬 trust region，也不恢复被裁剪的无偏真梯度。

接触分支、冻结状态与饱和 damping 会改变导数语义，应把这些近似与前向物理结果分别验收。专用 fused kernel 与公开 baseline 的硬件、预算和失败运行不齐，不能把 headline 净速唯一归于目标回归；仿真、前后向、target 制备、全部拟合与失败/旧任务回归均计费。梯度、接触模型或执行支持失配时，保原优化器/较保守 target、重新采样和可信 controller，不由局部训练稳定签发真实接触安全与普遍加速。<!-- source-family:SF-2026-ARXIV-2610-41654 -->

可微MPC的瓶颈也可能在solver内部，而不在warm-start policy：将时间稀疏KKT化为Schur系统，以保留局部结构的preconditioned CG并行计算各时刻block，前后向复用矩阵和旧解，减少Riccati时间递归对GPU利用的限制。[DiffMPC的受限分支](https://arxiv.org/html/2510.06179v1#S3)仍有SQP/PCG迭代与同步，忽略动力学curvature、正定修整和有限容差使梯度不能直接视作原非凸问题的精确敏感度；完整Jacobian与单方向JVP的费用也不能混同。CPU Riccati仍可能更合适，批量训练收益不授单控制周期deadline；实车分支换成OSQP，不是GPU-PCG部署验证。全部编译、矩阵/预条件与双向求解、示教/模拟训练、solver迁移和真实闭环回归均付费；初始化、收敛或预算失配时，保可信CPU/原solver、较短horizon与独立controller/停机，不能由模拟成功或可微名称批准硬约束、物理安全或普遍净速。
<!-- source-family:SF-2025-ARXIV-2510-06179 -->

简化动力学prior也可以直接产生一条控制分量，再让学习器补充另一条通道：MPC提出力矩，残差policy给关节目标，经PD转成力矩后共同作用于机体。[受限残差MPC分支](https://arxiv.org/html/2510.12717v1#S3)中，joint-target为零仍可能产生非零PD力矩，不能把数值零等同没有干预；残差亦可能对抗原MPC，简化floating-base约束更没有自动覆盖所有关节/self-collision。两通道的单位、控制率、增益/饱和、状态和solver版本须共同绑定，分别验先验误差、组合动作与真实反馈；不同动作空间采用相同正则系数也不等同约束强度。训练端批量GPU求解可复用每次solve的因子分解，部署却是另一个CPU solver，批量每秒环境step不能替在线控制deadline；残差训练在所测设置中仍慢于端到端基线。模型/编译、矩阵分解与回代、全部rollout/训练、CPU迁移和实体回归均付费。先验失效、通道对抗或真实动力学/预算失配时，保可信原controller、单通道受限适配、重新标定或停机，不由仿真稳定和名义100Hz批准力矩安全与普遍净加速。
<!-- source-family:SF-2025-ARXIV-2510-12717 -->

全身协调也可以先分清哪些变量由谁控制：上身以固定torso的forward kinematics学习末端目标，下身以外力课程学习运动，再冻结这些策略，只让小delta策略改手的world-height与roll/pitch目标。[受限肢体分责分支](https://arxiv.org/html/2511.21169v1#S3)协调的是任务空间条件，不是直接接管全关节力矩，也不约束未控制的xy/yaw。FK工作区、坐标/目标更新、低层版本和特权critic支持须与部署actor分开，分验目标误差、负载/接触及完整机体反馈；仿真中排除初始瞬态后的低振荡不是真机全程保证。三阶段训练、课程/随机化与控制部署和全部失败实体回归均付费；目标、动力学或时限失配时保显式目标/较窄工作区、可信原controller与停止接管，不由名义50Hz、拉动轮式负载或局部手高稳定批准直接举重能力和人旁安全。<!-- source-family:SF-2025-ARXIV-2511-21169 -->

解析controller还可以只提供训练期的动作参照，而不永久占一条线上残差通道：先完成任务reward的policy更新，再提高同state下导纳controller或成功示教所提动作的likelihood，最后由单一learner输出速度。[受限协同装配分支](https://arxiv.org/html/2511.03189v1#S3)由此把柔顺prior、训练更新与部署动作分开；F/T读数仍混有人力和接触反力，不能由它或较低合力认证真实意图。对teacher动作ratio加上帽也不是整个policy的KL约束，逐步收窄帽值不等loss权重归零或在所有state取消引导，未闭的更新细节不补成执行配方。奖励仍含密集力惩罚，特权人模型/成功示教与部署观测应分别保存；有限四自由度实机成功及成功子集时间，不批准任意操作者、全部尝试净速或接触安全。模拟和失败互动、人类示教/练习、两步训练、传感控制与独立闭环回归均付费，外部越限停机也不能由学习reward替代。Prior、传感耦合或真实控制质量失配时，保可信导纳/单通道policy、目标本体示教及独立controller/人工接管，不由训练时更接近teacher批准物理提交。

<!-- source-family:SF-2025-ARXIV-2511-03189 -->


残差还可以先按任务独立训练，再决定是否合并，而不让每次适配直接覆盖 base：冻结原 policy，把 factorized residual actors 存为 bank，在共享 observation 支持上比较各自修正场的 direction 与 magnitude，提出一个共同修正场。[ResMerge 的受限分支](https://arxiv.org/html/2610.41663v1)因此把行为兼容性放在参数相加之前；factor 权重平均并不自动保留原 action field，修正方向一致也不是组合动作或所有旧任务无损的证明。

合并件的收益还包含 scale 裁剪与额外 SAC refine，应在全部受影响任务上独立闭环验收，而非只看被用于提议的 observation。强制合并、未充分 refine 或任务冲突时会退，不能由 bank 变小签持续学习无遗忘；base、每份 residual、比较/合并、交互 refine 与旧能力回归均计费。支持或闭环质量失配时，保独立 residual、拒绝该次合并或回可信 base/controller，不把同 shape 或局部 field 相似批准成通用 LoRA 合并和物理安全。<!-- source-family:SF-2026-ARXIV-2610-41663 -->

冻结base的残差也可用模拟反事实训练，而不先在道路上收集全部偏离：由近reference的重建场景扰动轨迹、短rollout并过滤，再学residual diffusion和分项Q，从多个候选中选择。[受限模拟适配分支](https://arxiv.org/html/2511.21584v1#S3)的反事实只属于给定几何、交通回放和reward模型；靠近参考与高分筛选也会删去困难失败，argmaxQ仍可能利用同一模拟漏洞。Base、场景/动态、扰动过滤、残差和Q及候选预算须共同保存，分别验进展、碰撞/道路与舒适等义务；完成更多路线但non-collision下降不能叫安全全面提高。建图/全部合成和失败rollout、adapter/Q训练、base驻留、多候选去噪/评分与真实闭环均付费；模拟支持、独立安全或deadline不合时保可信原policy、较少候选/窄域残差与独立controller，必要时停机，不由分项Q、可渲染画面或较高综合分批准真实道路因果和安全shield。<!-- source-family:SF-2025-ARXIV-2511-21584 -->

### 旧计划的哪一部分可以跨步沿用

跨控制步保存的也可以是一份未完全去噪的未来计划：近端先清晰供当前action消费，远端保较高噪声；执行后删prefix、钳回新实测state，复用少量候选并补新噪声，继续细化。[受限temporal-diffusion分支](https://arxiv.org/html/2511.21054v1#S4)将计划续修与完全重规划分开，不使远端模糊成为校准uncertainty或旧候选成为真实未来。学得return guide可提选择和重规划信号，但signed TD差不是真实环境误差/安全证书，错误guide也会反复重排坏计划。噪声/horizon、复制/筛选、状态及inverse-action接口、guide与重规划条件须共同保存，另验完整任务和replan峰值；初始化、所有候选/去噪、guide/inverse与旧新计划比较均付费。离线支持、实测state或deadline失配时保短horizon/完整重规划、可信原policy与独立controller，不由平均decision更快或reuse更多批准最优轨迹、实时尾限和物理安全。<!-- source-family:SF-2025-ARXIV-2511-21054 -->

如果夹爪已按前两个目标前进，慢层刚生成的新计划却假定夹爪一直没动，直接从新计划第三步开始，首个目标就可能跳变。接续要回答两个独立问题：哪些旧指令已经不能由慢层改写？这些指令实际上把手带到了哪里？前者查队列和下发记录，后者还需本体反馈；若夹爪被挡住，两个问题会给出不同答案。冻结队列的一段用来衔接规划，不限制安全控制器中断尚未执行的动作。

感知与执行重叠时，还须把action buffer切成已经承诺的guard prefix和仍可修订的tail。慢层刷新以已承诺prefix为条件，不能在新观测回来后重写已经执行或即将执行的动作；下一次refresh也应在prefix耗尽之前启动。一个受限导航runtime用感知推理时延的EMA与margin选择足够覆盖wallclock预算的最短prefix，赶不上时只消费已验证的一步backup，否则STOP。这里控制的是handoff与动作承诺边界，平均生成更快不是deadline证书。

[LiveVLN的受限对照](https://arxiv.org/html/2604.19536v1#S3)中，单纯让blocking系统更频繁刷新反而增加等待，去tail或去自适应分别伤害任务与连续执行；但guard/chunk与推理频率也改变，不能当完全相同trajectory预算的唯一因果。Prefix身份、时钟、时延估计、backup验证及buffer维护均付费；有限实机端点成功与小平均jitter不证明碰撞安全或最坏时限。估计失配、新观测推翻旧guard或没有有效backup时，应停机重观测、缩短chunk或回blocking controller，不以不断运动代替可信执行。<!-- source-family:SF-2026-ARXIV-2604-19536 -->

接管条件还可以先预测到新 chunk 将被执行的时刻，而不只训练旧观察下的动作接续：按尚在队列中的已知命令估计未来本体 state，让当前图像与这份预测共同条件化下一段动作。[VLASH 的受限分支](https://arxiv.org/html/2512.01031v1#S4)不把已发送命令当真实状态；跟踪误差、旋转组合、接触和外部扰动不会由 delta 求和自动消失，未来环境也仍未知。训练可共用一次视觉编码并拼多个隔离 offset 分支，但相关分支不等多份独立轨迹，loss、mask/RNG 与有效样本数须分别绑定。局部 step 加速不证明同质量总训练净速，平均公式也不是完整 reaction deadline，有限实机两点任务 score 更不等完整成功概率。全部 offset 标签/训练、预测与队列维护、推理/控制及真实延迟和失败回归计费；接管时间、状态支持或闭环质量不合时，保同步/较短 chunk、真实重观测和已验 backup/停止，不由预测 state 或 macroaction 批准无损、零开销及实体安全。<!-- source-family:SF-2025-ARXIV-2512-01031 -->

延迟还可以进入训练数据与policy条件，而不只在runtime预测接管state：按每次同步action chunk新增的观测到执行gap重新安排示教时刻，跳过相应中间state、以对齐后的state差构造动作，再让policy读当前观察与delay。[DA-DP的受限分支](https://arxiv.org/html/2512.07697v1)改变了模仿目标的时钟，不是把推理本身变快，也不是实际测得下一请求的未来delay。训练/测试的delay来源、chunk执行数、时间单位、取整/残余段与state/action坐标必须一起声明；差分动作不能无条件换成torque/任意旋转，跳state也不证明动力学与接触可达。有限多delay/偏移分布的仿真收益不等真机jitter全域保证，不同机器人实验各自重训，非同一policy零样本跨本体。全部示教/时间重映射与多delay训练、观测/通信/执行计时、完整采样和失败/旧任务回归均费；作者噪声训练步未区分实际NFE时不补端到端时延。Delay估计、坐标或闭环支持失配时，保原同步/较短chunk、真实重观测与已验controller/停止，不由补偿条件或高仿真成功率批准任意硬件实时与物理安全。

<!-- source-family:SF-2025-ARXIV-2512-07697 -->

异步接续还需要第二只时钟：新chunk所对应的观察已变旧多少，不等推理期间实际消费了多少plan进度。若要沿原路径变速，应从已消费进度进入新计划，并累加本轮跨过的全部动作increments，而非只把某一瞬时命令乘速度系数。[受限时间重参数分支](https://arxiv.org/html/2611.01390v1#S4)因此把路径更新与消费速率分开，在gripper阶段保原时序，并同时受执行器线性范围和chunk覆盖延迟的预算限制；旧新prefix方向不一致时，按同进度切入也只是近似。保存命令积分不保证pose、contact或安全，确定性一步读出亦不等真实多模态均值；作者仅模拟的动态任务并不优于所有async基线。全部选速、推理、控制与失败重试费用须同成功率计，轨迹、时钟或执行支持失配时保较慢原chunk、固定噪声多步与独立controller，耗尽则等待或停止，不由运动不断或少步批准真实deadline。
<!-- source-family:SF-2026-ARXIV-2611-01390 -->

承诺prefix之后，还要让新生成的action chunk接上它，而不只等新计划完成再硬切换。对已训练的flow动作模型，一条[受限替代分支](https://arxiv.org/html/2606.19774v1#S3)先从原始noise完成一次naive rollout，用实际已执行动作替换其prefix，再沿同一vector field数值反向回到noise端；只取反演后的prefix noise，与原naive的suffix noise拼接后重新生成。它把连续性条件前移到生成初态，不是重写已经执行的动作，也不是保留旧solver checkpoint继续积分。三段各N次前向构成约3N的求解工作，免反向传播不等免额外生成；有限Euler反演、跨token耦合与拼接初态也不保证保持原joint law或精确条件分布。受测GR00T工作点更快，π0却慢于RTC，任务完成/评分和纯推理latency亦不同；必须按模型、chunk/延迟、全部三pass与网络等待共同验收。只在旧buffer足以覆盖本轮真实延迟时使用该handoff；噪声拼接、质量或时限失配时，保原同步/RTC或较短chunk，由独立controller选择已验backup或停止，不让平滑接续签发物理安全与最坏deadline。

<!-- source-family:SF-2026-ARXIV-2606-19774 -->

不做三次积分时，也可把旧chunk尚未执行的tail当作新chunk的弱参考：从原Gaussian开始，每次Euler求值后，只将有限重叠窗口拉向随去噪时间变化的tail目标，直接计算局部二次误差的修正，不反传policy。[受限解析接续分支](https://arxiv.org/html/2607.04609v1#S4)省掉的是这条policy反向路径，不是所有额外计算，也不提供精确条件posterior或原采样分布保证。旧tail仍是提案而非新观察，过强修正可能锁住失败模式；更平滑的平均动作还可能损成功率，因此要共同选择窗口、动作维度与强度。所测缓存prefix后的denoising-loop时间不包括观察编码、控制与全部query，不能转成异步deadline或实体jerk保证。全部ODE、状态保存和闭环回归都付费；旧参考失效、任务或时限退化时，保原同步/RTC、较弱短窗口与真实重观测，最终动作仍交独立controller。 <!-- source-family:SF-2026-ARXIV-2607-04609 -->

若愿意为延迟适配训练一个旁路，接续条件还可进入 action head，而不在每次推理反演初始 noise：保留旧 chunk 在本轮推理等待期间已执行的短 suffix，以可学习 padding 标记尚未知的未来位置，经小型 encoder/pooling 后，向末端动作 block 注入 residual；同一冻结视觉语言表示可供多个训练延迟复用。[受限延迟适配对照](https://arxiv.org/html/2606.25985v1#S4)因此消费的是动作接续记录，不是新观察或真实接触后果，也不能把固定旧表示称为语义已刷新。局部 Jacobian 只解释小 residual 如何影响输出，不证明延迟始终只伤边界、原行为全保或新 chunk 无条件平滑；训练还更新 terminal pooling，较少可训练参数不等全费同比下降。主要延迟基线与该分支的 backbone 不同，所报较低时延不能唯一归因 adapter，同配置训练式对照仍有反退；离散动作二阶差较小也不认证完整动力学 jerk、接触或安全。延迟范围、suffix 时钟/坐标、padding 与模型版本须共同验收，backbone 制备、旁路/pooling 训练、所有在线推理和闭环回归均付费；大幅状态变化、延迟超界或净质量不合时，保原同步/RTC、短 chunk 重观察与独立 controller，不让动作连续替新鲜观测和物理提交签字。
<!-- source-family:SF-2026-ARXIV-2606-25985 -->

延迟支持也可直接进入flow训练：随机抽取将被承诺的prefix长度，将对应GT动作以clean时间条件输入，只对剩余postfix学习速度；部署再消费已commit前缀，而不逐次用VJP guidance拉回它。[Training-time RTC](https://arxiv.org/html/2512.05964v1#S4)省这条反向引导路径，不免全部推理费，也不保soft overlap的灵活性；原head仍须支持逐token时间，参数数不变不等接口无需适配。训练delay支持及d≤H-s限制应与真实等待匹配，超界不能继续当条件已满足。Kinetix与两实机任务的受限结果有低delay反退，平均108-v135ms不是尾延迟或安全证明；公式与算法速度符号不合处不采完整solver配方。采集、训练、网络、全部推理与controller回归均费；接续、延迟或净质量失配时保原RTC/同步短chunk与真实重观察，不由平滑动作批准deadline和物理提交。
<!-- source-family:SF-2025-ARXIV-2512-05964 -->


接续还要保持坐标锚，而不只保留一段数值动作：以 current heading 表示 root 位移与方向，commit 一个 prefix 后保留的 tail 应按 latest state/current anchor 重编码，同时保留已声明 contact；下一段生成逐 Euler 恢复 clean prefix，并在训练中只监督 suffix。[Movens-Zero 的受限分支](https://arxiv.org/html/2610.41877v1)让坐标、承诺边界和生成条件相容，不把参考 contact 当真实接触或后续 tracking 成功。局部 repair、retarget 后 tracking 与语义须独立验，足部 support 不等全身碰撞约束，高动态/音乐切片也会退；全部生成、重锚、retarget/controller 与回归计费，平均时延或展示不签 deadline。锚、语义或执行支持失配时，保较短参考、真实 state 刷新与已验低层 controller，不由连续动作批准普遍物理可执行。<!-- source-family:SF-2026-ARXIV-2610-41877 -->

### 慢层不重算时，快层凭什么修正

多速率还可以进入表示本身，而不只把慢推理移到另一线程：为各sensor保留独立latent history，视觉稀疏刷新、力与本体信号较密更新，动作生成时读取当时已完成的buffer。新增模态可经独立cross-attention residual进入action tokens；视觉记忆用全局gate，接触代理用输入相关gate，并从尚未混入视觉记忆的状态读取。训练仍须把这些历史与动作标签对齐，hold旧表示不等新观测，也不由分路径证明统计独立。

[DAM-VLA的有限真机对照](https://arxiv.org/html/2606.12105v1)把controller速率与VLA重规划分开：100Hz控制不等100Hz生成新chunk，力也尚未用于chunk内纠正。异步单项有任务反退，memory/force/融合及finetuning共同改变结果，更短chunk又会增加切换与编码瓶颈。传感/标定、buffer与gate、示教训练、全部在线计算和闭环回归均付费；表示过期、接触/时钟或净预算失配时，回同步/较保守chunk、真实重观测与独立controller接管，不以平滑运动或平均成功批准物理安全和最坏deadline。
<!-- source-family:SF-2026-ARXIV-2606-12105 -->

慢语义模型与快vision-action路径分频时，快层消费的不只是一个缓存向量，还包括它距当前观察多旧、此次推理延迟多少。可以让动作模型读取最新视觉/本体状态与带age/delay条件的旧semantic memory，并在训练中主动配对当前观察和过去memory，使错时成为训练支持，而非部署时才出现的意外。[ARP的受限对照](https://arxiv.org/html/2611.05155v1)中，只用同步memory训练再异步运行明显退化，训练错时条件与prefix连续性是不同责任，不能仅凭拆成双loop便推稳健。

缓存语义并未刷新真实状态，prefix只连接动作也不替新观测；模拟中的动态扰动与有限实机progress仍不认证碰撞安全、任务完成或最坏deadline，更广RoboLab总体成功率仍低于不同预训练的pi0.5对照。双模型训练、错时样本、memory/时间戳、通信和全部动作生成都付费，快层平均时延与controller频率不等端到端P95或硬实时。Delay超出训练支持、语义失效或真实质量反退时，重算memory、缩短chunk或回同步并交独立controller，不由高更新频率批准可信闭环。<!-- source-family:SF-2026-ARXIV-2611-05155 -->

当慢模型来不及为每次新观测重算整段动作时，还可保留原chunk，让一个较小的反馈头逐控制步修正其中当前要执行的动作：同时读取最新观察、原chunk对应动作与它在chunk中的相对位置，必要时另读旧的base特征和语言条件，预测残差再相加。这不同于只在chunk边界重规划，也不同于修正同一次数值求解的终点；旧latent仍是旧条件，不能因新相机输入而冒称整个VLA状态已刷新。[有限异步校正对照](https://arxiv.org/html/2509.23224v1#S3)以同一expert示教先取得base预测，再用expert动作与该预测的差训练反馈头，因而不更新base也仍需离线推断、缓存和额外监督。反馈头必须赶上真实控制周期，离线expert状态的残差拟合不保证纠偏后新状态仍在训练支持内；仿真平均成功与局部推理均值也不认证实体deadline、动作可行性或碰撞安全。全部新观察编码、逐步校正、base特征保存、head训练和闭环回归均付费；观察过期、支持或总预算失配时，缩短chunk、重观测并交独立controller，必要时停止，不以连续小修正代替可信控制。

<!-- source-family:SF-2025-ARXIV-2509-23224 -->

反馈修正也可以由人的相对方向标签训练，而不要求每个状态都有完整expert动作：学习一个读取状态、当前action和提示的修正场，在冻结base动作上反复调用，并将纠正后访问的新状态按DAgger式收集回训练。[CueLearner的受限分支](https://arxiv.org/html/2507.04730v1#S3)改变的是监督单位、迭代consumer与支持人口；围绕base的clip只限改动幅度，不等碰撞安全集合，理想Q梯度解释也不让三种方向提示成为真实梯度。反馈协议、base/head、迭代上限/停止与clip应共同保存，方向错或任务需全局绕行时，局部修正可能比原策略更差。有限仿真/真实少量定性反馈不授通用规划，lidar扰动恢复仍弱于原健康模型，跨域强提示亦可退。反馈采集、全部head/新状态训练、每次修正和真实闭环回归都计费；提示、状态支持或时限失配时，保原policy、一次小修/重新规划与可信controller，不由少标签或小残差批准任意纠错和实体安全。
<!-- source-family:SF-2025-ARXIV-2507-04730 -->

感知刷新还可以进入同一份动作生成的阶段之间，而不只在新chunk开始时更新：把感知与迭代生成各切成pipeline stages，让生成阶段读取public buffer里最新已完成的条件。[一条受限运行分支](https://arxiv.org/html/2509.09560v1#S4)中，diffusion请求各保自己的noisy latent，AR则把视觉、语言和已生成动作前缀一起更新，因此条件变后不能沿用旧KV；只有同一快照上完全相同的causal前缀，才可从一次长prefill读出较短前缀的hidden，不能任意合并请求。最新已完成不等当前相机时刻，跨stage换条件也改变原固定条件的采样分布；应记录capture、编码完成、consumer stage、条件revision与action commit，另验任务质量和时效。重prefill、感知流水、buffer/图与传输、配置搜索和控制回归都付费，吞吐提高还可能增加单请求等待，后阶段加算也会以吞吐换质量。条件过期、快照或动作前缀不相合、质量或deadline失配时，减少pipeline、重新观测或回顺序生成与独立controller，必要时停止/人工接管，不从无权重更新或平均出动作频率批准无损和物理安全。
<!-- source-family:SF-2025-ARXIV-2509-09560 -->

把慢推理移出控制关键路径，并没有回答“接下来先去哪里”。若找到目标即可提前结束探索，最短巡回路线或逐次最高语义分都可能错配目标；可以按候选区域的任务相关权重，最小化访问到各区域时的累计行进代价，而不是要求走完所有区域。高层从视觉 anchor—对象关系图分批读取任务相关子图，在另一线程提出目标及位置；快速感知和局部 planner 继续处理当前观测。这是一条加权发现顺序与分层执行的接口，不是把 CLIP 相似度认证成目标存在概率。<!-- source-family:SF-2026-ARXIV-2604-21363 -->

[HiCo-Nav 的必要机制与反侧](https://arxiv.org/html/2604.21363v1)中，anchor 多覆盖约束只覆盖已检测对象，ILP 压缩不保证未见细节；语义权重和启发式路线也不保证真实最短发现时间。二维地图、误检、小对象与运动模糊仍会失败，桌面计时和少量真机指令不认证云 API 最坏延迟、跨层状态一致性或碰撞安全。检测、建图、子图重读、VLM 与规划均计费；观察陈旧、语义排序失准或低层无法安全执行时，应重新观测，保留几何 frontier、较简单的贪心/固定策略与独立 controller，不能让持续推理本身批准动作。

主动探索还可以比较“哪次新观察最能区分当前场景假设”，而不只给已见区域排访问顺序：由当前部分语义图约束多份未见场景补全，加入位置扰动，再用候选waypoint的可见性预测提出预期信息增益。[受限语义取证分支](https://arxiv.org/html/2510.05430v1#S3)把LLM生成的假设交给规划比较，实际新观测仍由mapping/controller取得；补全、多数票或图压缩不等真实后验与充分state，不能由representation一词继承全部互信息等式。原实验依赖occupancy-grid导航、人工拒绝/有限重问，时间还排除了LLM与规划，不能把局部地图指标改善称全自主实时或全预算优胜。假设生成/扰动、人工检查、建图与全部可见性/导航计算都计费；门/几何错误、假设支持或时限失配时，保留几何frontier、真实重观测与独立controller，不让更可信的故事批准未知区域安全。

<!-- source-family:SF-2025-ARXIV-2510-05430 -->

若指令已经描述行进阶段与地标关系，高层也可以先形成待求解的坐标约束，而不只给目标区域排访问次序：把指令分为DAG，使用当前观测中对象实例的BEV坐标，按依赖顺序为waypoint保留多个可行坐标，并把不同解组织成候选树；后继没有可行解时，才回到尚有未探索分支的位置。[一条有限导航分支](https://arxiv.org/html/2509.10454v1#S3)支持这种分工，但解满足的是已解析/编码的约束，不是自然语言忠实性或物理安全；错误路线上巧遇正确地标，还可能让回溯未及时触发。应共同保存阶段、对象/坐标与观测版本、候选分支和尝试预算，以fresh观测和独立controller重新验下一段，不把回到旧坐标当作环境恢复。解析、检测/建图、求解、所有分支移动及终验都计费，有限终点成功也不能替路径效率、碰撞与deadline；约束、地标或控制条件失配时，保留可信waypoint、短horizon重观测与原planner/controller，必要时停止或人工接管，不由可行坐标或training-free签发通用可靠性。

<!-- source-family:SF-2025-ARXIV-2509-10454 -->

### Hierarchical Generative Planner 要把 Subgoal 与低层轨迹分权

单一生成器直接输出长轨迹，接口简单，却会把抽象目标、局部动力学与实时修正压在同一采样过程。层级分支可以让 high-level diffusion 提议 subgoal，把它投影为 versioned latent target，再由 low-level rectified-flow policy 生成短轨迹，最后交给 MPC、inverse dynamics 与 safety controller 验收。高层只拥有目标 proposal，低层只拥有 trajectory proposal，真实 action commit 仍在控制器。

分层获得更长 horizon 和局部重规划能力，也引入 subgoal projection error、RSSM/representation drift、两级延迟与接口失配。缺少成功/失败 demonstration、inverse dynamics 不可靠或 deadline 不允许两级生成时，应回退短 horizon reactive policy、传统 planner 或人工控制。exact-v1 证据限其 demonstration、RSSM、模拟及少量真实试验，不证明开放世界安全、任意 embodiment 迁移或端到端尾延迟。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-04525 -->

轨迹多峰的训练支持也可以来自多份reference，而不只要求一个GT轨迹附近的平均误差：用GT派生的多reference与候选作Hungarian配对，塑形有限modes；部署改由anchors、queries及其prior提供参考支持。[DIVER的受限分支](https://arxiv.org/html/2507.04049v1#S4)不让未来GT留在线上，离散散布也不保证覆盖真实意图或物理可行。训练/部署reference、匹配、mode数量和selector应分开保存；全组相同diversity量经group-centering会抵消，非光滑约束式亦未闭，这里不补完整RL recipe。CARLA、非反应式NAVSIM和openloop误差不能合成真实道路证书，SR改善仍伴L2反退。全部多reference制备、扩散/奖励训练、全部mode采样与独立闭环回归都付费；prior、匹配或执行支持不合时，保原单/有限mode proposal、可信planner和短horizon真实反馈，不由更多候选批准有效意图覆盖与安全。
<!-- source-family:SF-2025-ARXIV-2507-04049 -->

高层subgoal还可以携带自己预测的视觉状态，而不只输出文字目标或完整future图像：在autoregressive reasoning中插入固定长度的visual占位span，让这些位置的hidden state承载未来场景，后续文字和技能参数直接读取它；是否插入也是模型学习的输出。[APIVOT的受限分支](https://arxiv.org/html/2607.08024v1#S3)先用真实future条件训练，再以编码后future的cosine目标教自产hidden，最后撤去部分reference视觉span；几何tightness产生的modality标签是训练监督，不是部署时已知哪一步真需要想象的oracle。它仍依赖外给object检测、深度/相机外参与有限open/pick/place技能，执行只取计划首个skill，再读真实观察重规划；hidden未来不取得几何可行或接触真值。Adaptive分支也不是所有成功率最优，全部future标注/编码、训练和额外reasoning/技能执行均计费。几何支持、预测状态或净质量费用不合时，保文字/固定视觉计划、真实对象坐标与短程重规划，低层controller继续决定物理提交，不由cosine对齐或更短trace批准安全。<!-- source-family:SF-2026-ARXIV-2607-08024 -->

高层计划的评价也须与低层执行分开：另一人的视频可提供场景历史，不一定是机器人应模仿的示教；应绑定拍摄时的执行状态、场景和目标，先验symbolic计划，再分别运行给定oracle计划与模型计划。[WatchAct的受限协议](https://arxiv.org/html/2606.26443v1)对唯一顺序用精确匹配、其余用终态谓词，并把physical oracle-plan与完整pipeline success分列；两者不是可直接相乘的独立因素，oracle试验也非所有替代计划的数学上界。低层LIBERO适配、固定指令持续300步与切换时机仍会贡献失败，更多FPS的有限收益不能排除所有感知替代；OOD同时改对象和指令也不隔离单因果。保拍摄/人工对齐、计划判据、controller版本与真实reset，计划正确仍须实机闭环验收；扫描、训练、全部rollout与重置均计费，状态、切换或执行支持不合时保短计划、可信低层controller与人工/停止，不从一个高层分数认证迁移、物理安全或端到端deadline。<!-- source-family:SF-2026-ARXIV-2606-26443 -->

高层协助计划还可以按perspective显式列六层状态，并以atomic抽取、ROUGE和格式奖励训练，而不直接学习低层动作。[MindPower的受限分支](https://arxiv.org/html/2511.23055v1)的Perception/Belief等是外显schema，不读取真实心智；GT与生成都经同一抽取器对齐，文字一致不等belief逻辑或内部推理faithful。新增search改变可见信息，故事/模板和身份随机划分也不认证独立真人ToM；原文前层错而决策可对，限制整条六层的必要因果。应绑定视角/原视频、信息可见性、标签与抽取版本、高层计划及真实执行接口；SR是文本ROUGE，动作集合式可在含全部GT又加错动作时仍满分且不验序，不能改名安全action checker。低层头仍是未来工作，有限文本/集合改善不授已物理闭环。全部脚本/录制、五人标注/teacher、长trace、八rollout/外部抽取与独立真实行为回归均费；perspective、测量或执行支持不合时，保可见事实、较短symbolic计划和可信controller/人审，不由心智层名、流畅解释或高相似度批准真实belief与物理提交。
<!-- source-family:SF-2025-ARXIV-2511-23055 -->


#### 从高层选中子目标到低层接得住

计划/执行后的失败判定，还须记录失败样本怎样产生、judge究竟看到了什么，以及警报交给哪种恢复动作。可由成功示范的删序/逆序/端点扰动与少量真实失败训练多视角detector，再在subtask边界读取goal/前后状态，必要时重规划或有限重试。[Guardian的受限闭环](https://arxiv.org/html/2512.01946v1#S3)不把脚本不可用等同真实动力学失败，也不让可读CoT认证错误原因；plan validity与endpoint success应分列，真实任务/人核是另一份证据。其实际模拟与少量UR5恢复loop存在，但最多三次重试增加了执行机会，未对齐baseline预算不能全归detector信息，真实微调亦非zero-shot。失败producer/标签、相机/状态、detector/阈值与retry预算须共同绑定，另验自然基率误报/漏报及完整task成功。全部示范/扰动、人审/teacher、训练/多视角判定、重试/重规划和独立真实effect回归均计费；判定或恢复支持不足时，保原轨迹、可信终态规则/人工与独立controller，不由balanced accuracy、一次恢复或较快verdict批准普遍错误定位、无误重试和实体安全。<!-- source-family:SF-2025-ARXIV-2512-01946 -->

已有多份 native policy 时，外层也可只在它们返回后调度，而不打断内部控制：Run 返回已用 steps/wall、exception 与 truncation，再由 boundary judge 检查 silent failure，让下一 policy 从当前真实 state 继续并共享剩余预算，final Score 仅在 episode 末消费。[REA 的受限分支](https://arxiv.org/html/2610.42053v1)把执行粒度、恢复时点和最终评价分开；judge 是可能误判的 sensor，不是完成或安全真值。应将同程序池 routing 对照与更换程序的全系统差额分开，gate 也可能毁掉原成功并显著增加 wall/success；开发程序、judge、全部重试/等待与真实执行都计费。返回身份、gate 或预算不合时，保最可靠单 policy、显式异常与独立 controller，不由较高 full-suite 均值批准任意中途切换或生产效率。<!-- source-family:SF-2026-ARXIV-2610-42053 -->

Subgoal还可先按当前低层controller的能力离散化：在学得闭环predictor中估计到达候选latent邻域的first-passage calls，用有向吸引域覆盖数据state、选codebook，再对其离散transition作图搜索。Initial到code与code到goal须保相反方向，不能都按对称L2赋码。[VQ-WM的有限对照](https://arxiv.org/html/2610.25600v1#S4)支持controller-aware抽象，但估计可达不是真实保证，argmax successor的BFS也只最少图边；FPT/L2消融还改变目标切换，未唯一隔离码本收益。Controller/predictor、覆盖建库、离散模型、搜索与真实反馈全计费，码本太小混状态、太大缺transition数据都可退。感知、controller或覆盖失配时保短目标、明确subgoal/原连续planner与独立controller，不让学得吸引域或task-progress均值批准物理安全。
<!-- source-family:SF-2026-ARXIV-2610-25600 -->

高层目标也可以先是一幅编辑后的图像，再转换成低层可消费的几何proposal，而不直接输出动作。[一条受限分支](https://arxiv.org/html/2506.23919v1)按子任务生成目标图，做语义对应、单目深度与刚体配准，随后交给已有grasp与planner；语义反思可要求重生成，但没有把匹配坐标或自产目标认证成真实状态。为减少夹爪遮挡而把上一幅生成目标作为下一轮context，只是把观测困难换成合成误差累积，不能代替执行后的新观察；背景artifact被忽略也不等障碍已消失。图像条件、对象mask/对应、尺度坐标与低层plan须保独立身份，分别检查目标可达、真实物体状态和controller约束。有限模拟任务及无完整trial分母的真机展示不授任意本体迁移，精细插入、遮挡、关节/变形物体和闭环仍可能失败；生成/判断重试、几何恢复、grasp/plan与真实控制全付费。目标不一致、配准不可信或低层不可执行时，回到真实观察、可信几何/短horizon planner或人工控制，而不继续用一连串清晰的未来图批准物理动作。
<!-- source-family:SF-2025-ARXIV-2506-23919 -->

抓取目标也可以先被画成与物体相交的简单标记，再由几何消费者解释，而不要求视觉语言模型直接输出真实夹爪坐标：[VLAD-Grasp的受限分支](https://arxiv.org/html/2511.05791v1#S3)生成rod穿物体的图，用生成侧单目深度与真实侧RGB-D分别恢复点云，对齐物体后将rod投回原视图，以断口提出平行夹爪的抓取矩形。标记降低了高层表达负担，却没有增加接触观测；断口可来自遮挡或稀疏，直线穿表面也不认证接触法向、摩擦force closure或无碰撞。尤其须验配准实际保持什么：PCA特征轴再乘各轴尺度得到的一般是含缩放的映射，不因命名rotation便成为刚体SE(3)；主轴符号、近重特征值与生成深度失真都可改变真实抓取。低平均Chamfer仍可能伴更差的最坏局部距离，离线矩形IoU也不是实机抓稳率。原方法在部分数据弱于专用网络，真实俯视白底演示未给完整尝试分母，不能把缺失标注的定性反例升级为wild成功率下界。多轮图文生成、分割/深度、全部配准/投影与真实控制回归均付费；目标几何、接触或时限失配时，保原RGB-D、专用grasp detector、可信planner/controller，必要时停止，不让可读标记、较低配准loss或training-free名称批准物理执行。

<!-- source-family:SF-2025-ARXIV-2511-05791 -->

生成目标还可以先被拆成待检验的任务predicate与物理假设，再据此选择有限几何候选，而不把一幅看似正确的目标图直接当成已验证状态。[一条受限接口](https://arxiv.org/html/2611.03268v1)恢复对象相对goal pose，由VLM另写接触/位置/漂移条件与采样方向，在重建场景中检验候选；对未知mesh再组合尺度与physics假设，按通过world数q排序。这里保q>0的top5，不要求全部27个world通过，q也不是校准成功概率；geometric-only分支不运行物理simulation，initialproposal另有保留例外，因此不能把整个候选集称为已获物理认证。Predicate、physics与最后选择共用VLM仍会共错，统一scale扰动也修不了缺handle等contact拓扑；静止passive对象、分割/pose与采样支持的假设失配时，更多world不自动带来真实可行性。随后grasp、IK与motion planner仍分别验收，planning成功与真机执行成功分开；有限对照同时改变singleworld first5与multiworld top5，只支持整选择流程，不唯一归因world数量。图编辑、几何恢复、全部predicate/world/sample与VLM调用、运动规划和真实回归均付费，未披露完整延迟/SLO不补；失配时退回明确人工goal、已验geometry/planner、短步重观察及独立controller，不由生成的验证条件批准物理安全。
<!-- source-family:SF-2026-ARXIV-2611-03268 -->

若目标是从一组已重建场景中寻找合意视角，代价也可以先由成对偏好产生，而不是直接假定一个可信目标pose：从探索视频选初始waypoint，在其附近提出有限位置/yaw候选、渲染视图交给视觉语言judge比较，再用偏好后验选择下一候选，最后另交走廊/轨迹优化与低层controller。[ACDC的有限对照](https://arxiv.org/html/2509.16176v1)支持这种局部主动搜索接口，但judge偏好不是摄影真值，GP/BT与有限trust region也不保证全姿态空间最优；原视频、重建坐标、渲染和真实执行必须对应，渲染看似可行不赋予真实避障许可。图文编码/初选、全部候选与偏好调用、场景制备、路径优化、外部定位和实际控制均付费，未训练judge不等无需准备或满足在线deadline。有限prompt-video人评与HIL支持该工作点的alignment/跟踪，不是无外部mocap的全机载系统或专业摄影师的matched胜出。偏好、几何或时间预算失配时，保留人工/可信waypoint、显式几何规划与已验controller，必要时停止接管，不由更高语义分批准物理动作。

<!-- source-family:SF-2025-ARXIV-2509-16176 -->

接触任务还可把 subgoal 压成低层能消费的目标代价，而不让高层直接预测任意三维位姿。一条受限接口让高层在 object-frame keypoints 中选择接触位置，并选择 position/orientation terminal-cost 权重，隐式指定这一步优先平移、旋转还是同时趋近目标；低层已有 contact-model MPC 再按当前物体位姿重规划接触和末端位移。Geometry、goal flow 与 clearance 供高层选意图，contact dynamics 由低层处理；新的差额是这份接口分工，不是发明 MPC，也不把 contact point 或代价权重当成已验证的物理动作。<!-- source-family:SF-2026-ARXIV-2601-10930 -->

[必要接口与反侧](https://arxiv.org/html/2601.10930v1)限于 Franka stick 的推动/重定向：robot-abstract policy 可复用，但不同本体/真实任务仍调低层参数，准确 pose 和离散 keypoint 候选是前提。40 倍高层 RL 决策步改善只约为两倍控制步改善，对照又改变输入坐标和 reward，不能当端到端纯架构归因。意图预测、geometry/pose 恢复与高频 MPC 均付费；跟踪失效、多末端组合爆炸或动力学失配时，保留传统 planner、短 horizon 重新观测与独立 controller/停机，不由局部成功率批准任意 embodiment 迁移或开放物理安全。

多机器人推动同一物体时，还须让“在哪里接触”与“接触后怎样动”共同决定，而不是先独立选点再接任意轨迹。一条[受限共生成接口](https://arxiv.org/html/2511.10874v1#S4.SS1)在物体图像、短目标变换与机器人预算条件下，联合生成离散图像接触点与连续相对运动，再把轨迹平移到接触位置。机器人先经独立规划到位，执行推动后重新观察；可见像素、训练屏蔽与预算惩罚只约束proposal支持，不证明真实接触、预算硬界或运动可执行。共生成减少两类proposal互不相容的机会，接触、动力学和失败检测仍由执行层验收。

目标可交换时，同一匿名规划器还能有两种消费者：在物体层先分配目标并提出短变换，在机器人层再把具体机器人送到生成的接触点；交换的是满足假设的goal分配，不是取消实体、技能或碰撞状态。优先继承与回溯之外的goal/priority交换，可缓解固定分配导致的互相挤开，但其continuous completeness仍依赖作者明确未闭的进展假设，省去顺序枚举也不能继承同份保证。有限仿真中的多物体任务与上百机器人的纯导航规模须分开，人均路程下降也不等团队总费下降；数据仿真、联合训练/采样、两层分配、回溯/重规划和失败执行均计费。目标不再匿名、接触支持或动力学失配时，保留显式任务分配、较小团队/短horizon重观测与已验controller，必要时停止接管，不由共享planner或较高sim成功率批准现实安全与完整实时SLO。

<!-- source-family:SF-2025-ARXIV-2511-10874 -->

目标位姿可信时，几何距离能给MPC提供简单task成本；若粗grasp预测有误，也可从离线正负轨迹学习点云与相对末端pose的累计代价，再沿在线候选horizon求和，与原碰撞、自碰撞、关节边界和平滑项共同选控制。[受限value-to-MPC接口](https://arxiv.org/html/2509.06201v1)不另提取actor，却把标签支持带入了规划：annotation的grasp可行性做过物理检查，生成的到位轨迹没有逐条物理执行验收，近目标的低cost因此不是已发生的稳定接触或校准成功概率。当前物体点云与Euler预测的robot state也不等未来对象动力学；TD累计代价再跨horizon累加，没有获得原逐步cost目标的等价最优性，discount/terminal处理不在此补成recipe。只在已到pre-grasp人口上的lift率不能代完整取回，GT oracle反侧和后续retrieve失败仍在；ensemble收益很小也不证明OOD已覆盖或风险界有效。造轨迹、感知分割/几何、value训练与全部候选求值、MPC和实际控制均付费，局部step频率不是完整deadline。标签、观测、value或几何/跟踪失配时，重观测并保留可信grasp、传统planner、短horizon与独立controller或停机接管，不由学得task成本授予物理安全。

<!-- source-family:SF-2025-ARXIV-2509-06201 -->

#### 下发文字、技能还是隐变量

层级接口还需选择命令的抽象级别：语言 subgoal、目标像素点和 gripper/motion trace 对低层策略施加不同约束，并非把同一文字换一种编码。High-level 提议命令类型与内容，low-level 按该类型结合当前观测生成动作；[Steerable VLA 的受限机制](https://arxiv.org/html/2602.13193v1)提示要分别验收语义、空间 grounding、运动条件与更新时钟，像素点不自动成为 metric waypoint，更不取得安全 authority。人工 oracle 至少2秒一次的接口、外部 Gemini 的历史/推理和额外坐标调用都计入预算；oracle steering 与部分 progress credit 不是自主 episode success，也不能把不同调用周期和 reasoning budget 合为纯命令类型因果。部分任务与不推理基线反退、trace 分支部署不足时，保留可信语言命令、短 horizon policy、低层 controller 或人工接管，不从随机命令混训批准任意 abstraction switch。 <!-- source-family:SF-2026-ARXIV-2602-13193 -->

可读命令还可被限定成能从生成轨迹重新核验的中间语言：先用示教轨迹产生 meta-action，再让模型预测它并条件生成 waypoint，将两者投影到共同验证空间比较。[DriveMA 的受限分支](https://arxiv.org/html/2605.31271v1)把训练时的细粒度侧向标签与较粗的方向核验分开，转弯与换道同向不代表二者语义已经等价；纵向与 slight-shift 仍按各自固定规则检查。训练对两个 assistant turns 分别归一奖励，meta 正确性反馈给命令 token，轨迹质量与一致性反馈给 waypoint token；这不等两轮真实环境反馈或共享参数无耦合。更细命令在 oracle 条件更有用，预测条件却可饱和，规则边界与视觉消歧也会带来噪声。标注/消歧、领域预训练、全部 rollout/奖励、两轮生成和独立闭环验证均付费；规则、命令可预测性或动作质量失配时，保留直接轨迹策略、可信短命令和独立 controller，一致性奖励不授真实驾驶安全。<!-- source-family:SF-2026-ARXIV-2605-31271 -->

高低层也可以在后训练时保留不同的更新权限，而不让轨迹reward共同改写全部生成能力：先以IL建立离散meta-action到speed/path tokens和连续轨迹head的映射，再在simulator里只采决策token，经固定动作consumer执行并取reward，只更新决策路径与valuehead。[MindDrive的受限分支](https://arxiv.org/html/2512.13636v1#S3)让同一base的两套LoRA承担Decision与Action，缓存vision状态只省重复编码，不使语义标签等同全连续action空间或低层已证明可达。应保存meta-action词表、两adapter/固定轨迹映射、时间-v空间path单位、行为policy与真实终止/更新事件，分别验决策、轨迹和闭环结果。原advantage/value-target及PPO符号未闭时不补唯一优化器；失败route-v可成功route选择口径、44训练route与220评价重叠也不授独立全域泛化。更多rollout反而退步、单expert退化只支持局部分工，不能据此证明所有解耦无遗忘；collision-only结果亦可低于IL。全部teacher/人工QA、IL、全部sim/弃选路线与缓存、决策/value后训及独立轨迹/交通规则回归均费；固定低层支持、分布或净质量失配时，保原IL轨迹/决策、较窄离散探索与独立controller，不由较少参数、较高平均DS或解释文字批准精确PPO、全空间最优和真实驾驶安全。<!-- source-family:SF-2025-ARXIV-2512-13636 -->

层级规划也可不在部署时解码整段文字计划，而把计划压入少量 latent，再给动作网络一个专门的消费接口。一个受限训练分支先由 teacher 的高低 reward 轨迹训练 student：latent 经 verbalizer 重建文字，在 warmup 后冻结 verbalizer，以偏好训练 latent，并加入答案特征与空间 waypoint 的辅助监督。动作适配阶段冻结 student，由其 spatial tokens 的早层 key/value 经投影作为 action cross-attention 的条件。文字 readback 是训练辅助目标，不证明 latent 忠实承载推理原因；投影的 KV 是跨模型 conditioning，也不是共享一份 autoregressive cache。<!-- source-family:SF-2026-ARXIV-2601-09708 -->

这一分支把文本解码成本前移到训练，部署可省去 verbalizer，但动作 policy、fresh observation 与 controller 的验收仍不能省略。Teacher 偏好、verbalizer 训练、空间监督和环境专门 action fine-tuning 都增加成本；latent 数量和选用层也需目标负载校准。作者的 LIBERO/RoboTwin 模拟控制与真实视频 QA 检查不同对象，QA 不等于实机动作成功或安全；7B 的部分 QA slice 退步，模型平均延迟也不包含已证的完整控制 deadline。计划条件失真、动作回归或成本不合算时，保留文本 teacher 的可审计计划、observation-only policy 与原低层 controller，不能以 latent 可读或更短授权执行。

低维计划还可以保留为条件分布，而不是先回归一个平均目标或固定取最可能模式：从示范学习 task-level decision 的 flow，再将采样 plan 投影为少量 soft tokens 交给读取 fresh observation 的动作 expert；同一 plan 接口可接受指定模式的 guidance，或按真实 outcome 训练的 score 重加权候选。[GPL 的有限分支](https://arxiv.org/html/2610.28166v1)中，保留合法备选不等每个样本可执行，plan 与 action 层引导也未仅隔离维度；当当前观测已充分决定选择，中间接口可能只增加 bottleneck，遮挡或确有未决 decision 时才更可能有用。有限模拟中 steering 改善仍伴 executor 能力损失，低冗余 proxy 不是通用采用准则。Flow/LoRA、引导 classifier、outcome 收集与全部候选都付费；知道全候选结果后的 weighted expected outcome 不等单次真实执行成功率，零 critic 训练也不等零适应成本。选择、消费或净质量失配时，保留原 observation-only policy、可审计文字计划与较窄候选，仍由低层 controller 验收动作。<!-- source-family:SF-2026-ARXIV-2610-28166 -->

## 从模块化机器人到 VLA

前面建立了观察与本体之间的接口，接下来再比较谁学习这些接口、哪些模块共同更新。比较的对象不是“模块越少越先进”，而是语义覆盖、动作适配、可审计状态与实时成本之间的分配。

### 传统模块化系统

```text
perception -> state estimation -> planner -> controller
```

每层接口清楚、便于验证和替换，适合规则环境与高安全要求。问题是 perception 与 planning 的语义间隙大，手工 object/action taxonomy 难覆盖开放任务，错误又可能在模块间放大。

端到端policy也可以保留显式中层视觉，而不只消费单个全局image token：把密集patch、depth与跨帧tracks送入同一导航读口，先沿track传播局部对应，再以global和goal-token attention预测waypoint与arrival。[StereoWalker的受限对照](https://arxiv.org/html/2512.10956v1#S4)用stereo标定约束尺度，冻结大视觉模型提供先验；少量新训练数据并不等从零学会几何。相同单目数据的组件消融与额外stereo输入要分开，所有patch、depth/tracker、标定和低层控制均付费，低L2也可能方向错误。有限机器人试验不授跨本体或真实安全；观测/标定、动态对应或时限失配时，保可信感知—planner—controller链与较保守输入，不能因policy端到端就删掉几何验收。

<!-- source-family:SF-2025-ARXIV-2512-10956 -->

动作policy也不一定先拟合一个生成网络：在目标本体的演示状态曲线上检索近邻，用最近位置的切向动作维持进展，再用可控坐标上的距离梯度提出纠偏；环境视觉特征可只负责选演示，机器人坐标则负责实际修正。把若干局部场按距离配权，允许新增演示直接扩库，但检索相近不保证其动作可混合。[GPI的受限分支](https://arxiv.org/html/2510.08787v1)中，单条光滑曲线在内点投影下的正交关系，不能直接认证端点、任意视觉metric、状态依赖多场混合或未知接触动力学的稳定性；控制平滑和安全执行仍须另验。视觉版也需训练特征器，SAM直接特征明显退步，部分任务不及diffusion对照；低维查询的亚毫秒不代表大库/全传感闭环时限。坐标/metric、演示支持、progression/attraction系数、检索库与controller须共同版本化，采集、编码/训练、线性增长的库驻留、查询与动作回归均付费；离开支持、动作抵消或动力学失配时，缩小可执行域、保留原BC/diffusion与显式planner/独立controller，必要时停止，不由局部场名义收敛签发实体安全。
<!-- source-family:SF-2025-ARXIV-2510-08787 -->

模块接口不变时，也可以先改变感知算法的求值预算，而不立即把规划与控制并入同一模型：将几何算法和神经网络的结果对齐到同一可通行性地图，用受监督的场景/像素权重决定调用顺序，对已求值部分重归一，再估计未调用专家可能改变的范围。[一条受限混合分支](https://arxiv.org/html/2509.12747v1#S3)另在上下界地图上运行planner来提出停止信号，但权重、输出范围、非空可行集与代价必须满足比较条件；不同地图各自的最优值接近，仍不证明当前返回的同一路径在完整地图上近优或安全。这里的expert是可含不可微算法的感知模块，不是Transformer内部token专家，也不让路由分数成为地形真值。语义映射与同步真值制备、全部训练、逐帧router/专家、额外边界规划和真实控制验收都付费，局部FLOPs下降不能代替整链时延。标定、地图、停止对象或净质量失配时，保留完整组合、合适的单域算法与可信几何，重新核验候选路径并交独立controller决定执行。
<!-- source-family:SF-2025-ARXIV-2509-12747 -->

### VLM-conditioned controller

VLM 负责场景和语言 grounding，专用 policy/controller 负责动作。它复用强语义 prior，又保留实时控制边界；仍需要把文本/视觉 representation 映射到 action space。

当本次任务只需要一个抓取位置，语义到几何的桥还可以只保存任务相关性，而不为场景中每一点蒸馏完整高维视觉语言特征：对带位姿的多视角图像，让MLLM提出二维目标点，将点变成软mask，再按共同三维几何拟合一个标量相关场。几何密度/RGB与这份语言派生的相关性分开学习；随后由已有抓取模块提出姿态候选，按候选接触邻域的相关性筛选抓取姿态。这样把“表示哪些语义”缩窄为“为这个目标选哪里”，减少场的语义维度，却使表示绑定当前指令；换任务或要求完整分割时，原高维feature field、显式区域表示或重新查询仍有价值。

[Point2Act的受限对照](https://arxiv.org/html/2508.03099v1#S3)支持比较这条任务条件接口，不让多视角一致、较尖锐的相关分数或合法抓取候选成为真实目标/物理安全证书：MLLM可共同指错，反光物体的重建浮点和细部接触仍会失败，评价中的伪mask也不是独立几何真值。应绑定指令、视角/位姿、原图、点与soft-mask来源、场revision及抓取/controller身份，并由真实重观察和可达/碰撞检查决定执行。原双GPU、预载模型的16.5秒管线包含扫描、查询、重建与抓取生成，不是冷启动时延或实时闭环；全部采集、MLLM查询、场优化、姿态搜索及真实失败/回归均计费。场景变化、定位或时限不合时，保较完整观察/几何、原抓取路径和独立controller，必要时停止，不由zero-shot或低维表示批准无训练成本与动态安全。<!-- source-family:SF-2025-ARXIV-2508-03099 -->

人的语言还可作为局部偏好观测，而不直接覆盖 controller 的硬约束：在手设有限 features 的 MPC 中，用物理修正提出特征差，让语言读出另给 attention mask、偏好 shift 与不确定度，再在明确的正方差 Gaussian 假设下逐坐标融合。[QuickLAP 的受限分支](https://arxiv.org/html/2511.17855v1#S4)区分“指出改哪项”与“改多少/多确信”，但同一句话给出的两个量并非独立证据，高语言 confidence 仍可覆盖物理或低 attention prior；mask 不是未目标坐标的硬锁。它是近似物理 likelihood 下的局部 MAP，不是原轨迹分布的精确 Bayes，退化方差/数值 floor 与偏好漂移须另行确定。有限模拟权重误差和校内用户教学不认证自由偏好恢复或驾驶安全；两次语言调用、feature/MPC 与全部干预校准仍付费。语言、方差或实际行为支持不合时，拒用该更新、保原偏好与可信 MPC/人控，不让闭式解或低 NMSE 取得实时物理提交权。<!-- source-family:SF-2025-ARXIV-2511-17855 -->

感知冗余也可以先进入语言决策层，而不改写原planner：为通用视觉reader容易遗漏的小目标另训专用detector，将多view/crop中的灯色与标志聚合成结构化文字，再作为派生cue送入原LLM驾驶输入。[一条受限交通信号辅助分支](https://arxiv.org/html/2511.14391v1#S3)对灯色先按检测多数/类别优先，再用三帧状态权重聚合；标志则去重、过滤小框并按固定类别优先写入模板。这里的冗余是额外感知通道，不是groundtruth：多数、较大框和文字可读都不证明目标属于ego lane/当前路口，需保存来源view、框/类别、时刻、聚合状态及原图条件，并单独验原驾驶模型怎样消费冲突与缺失cue。

状态平滑还能延迟真实变化：按该权重，当前yellow而前两帧green时，yellow得3、green得6，故不能把“有状态验证”解释为最近或最保守信号必胜。全no_detection时的tie、过期清除/路口reset与原视觉冲突的拒用规则未闭，不补成安全运行时；模板要求遵守也不等controller硬约束或物理执行许可。有限CARLA闭环有full组合弱于单模块/原模型的分项，检测器局部毫秒数不含LLM与控制全链，成功率和违规代理亦非真实道路风险界。多view编码、两detector训练/推断、状态缓存/模板、原LLM/planner/controller、全部失败路线与独立规则/行为回归都付费。对象关联、freshness、cue冲突或净质量费用不足时，保原视频与可信独立语义/确定性交通规则、controller的减速停止和人审；这些是采用时需落实的边界，不冒称原作者已实现完整安全回退。<!-- source-family:SF-2025-ARXIV-2511-14391 -->

高层语义也可只选择带真实观察的几何候选，而不每步生成动作或先把场景压成文字：一条[受限导航分支](https://arxiv.org/html/2511.13207v1)为探索frontier和疑似目标生成PoI，把位置/朝向、相机外参、原始图像与视域绑定；当前候选优先新点、不足时补近旧点，历史图补充上下文，已失效的frontier或已访问对象则不自动保留为可选目标。VLM消费投影编号的图与历史视图选择下一个waypoint，两点间由低层planner连续推进；不足信息时补观察，不让一个语言判断取得整条路径或物体真值。这个有限候选接口还可在训练期由有目标标注的BEV地图计算候选到目标的路径距离，作为选点reward；它验证的是该地图/标注/规划器下的距离代理，不是推理正确、实际到达或碰撞安全，等距离与组内零方差也不能省掉数值guard。采用时应共同核候选资格/地图时钟、坐标与标定、图像身份/可见区域、目标确认及低层真实反馈；原图仍可能遗漏、过时或误检，v1的单层2D地图也不支持任意楼层切换。地图/检测分割、全部VLM选择/确认、规划控制、特权造数/训练和独立闭环回归均付费，稀疏调用不保证完整deadline或净省。候选、感知、reward或时限失配时，重新观察并保简单frontier/可信planner、原模型与独立controller，必要时停止，不从可读候选或模拟高分批准物理提交。
<!-- source-family:SF-2025-ARXIV-2511-13207 -->

把VLM表示交给动作head，还要检查head是否只是逐渐依赖表示中方差较大的通道，而不是当前动作真正需要的方向。可用随机输出probe估计head对各条件通道的平方敏感度，作EMA后按其逆幂重权，再恢复整体幅值；[一条受限接口适配分支](https://arxiv.org/html/2611.04006v1#S3)用之前的统计决定本次scale，并在已变换条件上继续测敏感度。没有新增可学习参数不等于无状态：probe/EMA、强度、归一化与backbone-head revision共同定义训练及部署接口，推理时冻结统计也不保证换模型后仍有效。

高方差或高敏感度本身不是错误，表示已适合任务时均衡化可能几乎无益；受测失配接口的改善也不证明每个通道携带何种语义或唯一优化原因。所测有限sim与真机任务仍有分项反退，短试次成功不授安全包络。全部示教、额外敏感度反传、统计维护、训练与闭环回归均付费；估计噪声、任务分布或净质量不合时，保原VLM条件、可信专用head与controller，不把parameter-free或平均成功率升高当作无成本接口修复和物理执行许可。<!-- source-family:SF-2026-ARXIV-2611-04006 -->

语义与控制还可以通过固定数量的latent条件交接，而不要求语言骨干直接输出每个动作。先用具身问答适配语言部分、冻结视觉encoder与projector，再冻结这份已经适配的语义骨干，让可训练的Perceiver读取中间hidden并压成固定tokens，交给共享的flow动作模型；各本体仍保专属state/action接口。[受限分阶段分支](https://arxiv.org/html/2510.24161v1#S3)由此分开语义适配、条件桥与动作学习，冻结第二阶段不代表恢复原base函数或全部语言能力无损。应同时绑定骨干快照/层、Perceiver、条件token schema、各本体单位与encoder/decoder，不能从共用动作模型推导新硬件无需标定或示教。

未来视觉latent可以另作训练辅助目标，却不是部署可读的未来状态；target侧停止梯度，也不使仍在训练的Perceiver跨step保持目标恒定。该辅助和阶段/interface收益未被完整因子对照隔离，tau分布、权重/时点与动作归一化未闭时不补全recipe。所称physical评价只在ManiSkill模拟、四本体和任务都参加训练；平均75.83%相对最强预训参照75.42%仅.41pp，部分arm仍退，不是实机或未知本体零shot保证。全部问答/筛选、两阶段、条件桥/未来分支、专用接口和完整闭环回归均计费；表示、接口或净质量失配时，保原骨干、可信专用policy、短chunk重观测和独立controller，不由latent intent或模拟均分授权物理执行与通用能力保持。

<!-- source-family:SF-2025-ARXIV-2510-24161 -->

若高层在多步推理中反复引用对象，单次定位还不够，应区分‘指向哪里’与‘后面说的是不是同一实体’。一个[受限的显式引用分支](https://arxiv.org/html/2606.15753v1#S3)把名称、entity ID、view 与二维 point 写成推理 anchor：首次引入完整标签，后续以 ID 回指，换视图时保留 ID、重写对应位置；训练分别奖励格式、引用一致、受监督区域内的点和最终答案。这只是可训练的 trace 接口，不是跨视图 tracker 或在线物理状态真值。生成的 ID 可以一致而指错对象，正确点与正确答案的相关也不证明推理因果可靠；由正确答案反向生成的训练 rationale，不能靠过滤几句泄漏措辞就成为独立证明。点格式与奖励的收益依训练阶段和任务而变，有限真机 pointing 仍须由标定、motion planner 与 controller 消费。Teacher、检测/分割与筛选、全部训练、推理 anchor 和闭环回归均计费；对象、视角或控制支持失配时，重新观测或使用可信外部对应、简单坐标/文本接口及独立 controller，不由标签合法或 ID 一致批准动作与安全。

<!-- source-family:SF-2026-ARXIV-2606-15753 -->

高层还可以先生成叙述，再插入已声明的姿态、视线或手势标签，而把同时争用同一部件的问题交给独立仲裁器：请求只携带动作与参数，controller保存部件状态、父子委派来源及优先级，再选择忽略、取消旧动作或执行；较长动作也可在接近完成时延后新请求，复合动作另选择空闲部件。[受限导览机器人分支](https://arxiv.org/html/2509.10317v1)把内容生产与资源状态分开，但标签在文字中的位置不认证物理同步，取消请求也不等已停止或恢复原状态。动作目录、层级、优先级、完成反馈和默认行为应共同绑定，独立检查冲突、抢占后状态与真实控制deadline；标签生成、重做/校验、调度、传输和实际执行全计费。五次或十次导览展示不是完备安全证据，用户偏好无显著差异也不证明人类质量等效；状态、标签或时序不合时，保留手工/已验scenario、串行部件控制与停止或人工接管，不由自动生成批准开放动作与物理安全。

<!-- source-family:SF-2025-ARXIV-2509-10317 -->

高层目标也可能先来自环境与对话的联合推测，而不是用户已给出的明确动作命令：让模型读视觉、音频和历史，先提出可能的操作意图并通过语言确认，再在相应执行模式产生action。[受限omni-modal分支](https://arxiv.org/html/2510.23763v1#S3)把意图提案、确认话语和动作输出放进可训练交互序列；数据中的模式/控制标签只教模型何时切换，不是可信执行器已经核过用户许可。应保原观测与说话者/时间、拟议对象/动作、用户最新答复、模式边界及实际控制状态，不能让环境暗示或模型自己的confirm标记成为物理行动授权。

正例中用户答复后执行，不证明拒绝、撤销、沉默、错人或重放时也会被阻止；独立host须核确认所指动作与当前环境仍一致，未知或冲突时不执行、重新询问或回明确指令/人工接管。这是由权限边界提出的工程要求，不冒称原研究已实现全部runtime门。合成机器人轨迹、不同声线和人审可还原率不是新物理示教、真人用户覆盖或真实effect成功；少量实机/长任务切片与单次inference时间也不授全确认执行deadline。全部数据生成/审校、长预训练/SFT、音视频前端、对话/动作生成与独立闭环回归均计费，保原独立controller与安全包络，不由主动性、流畅确认或高平均成功率批准意图真值和开放物理安全。

<!-- source-family:SF-2025-ARXIV-2510-23763 -->

高层也可以不输出 waypoint 或 action，而根据观察与历史回归 classical planner 的速度上限、代价权重、horizon 或 obstacle inflation，再由原 planner 生成短动作。这样复用已有规划器，却把参数范围与修订带入控制契约；尤其速度和 inflation 会改变原安全余量，不能从“仍用 classical planner”推导原保障原样继承。[有限导航对照](https://arxiv.org/html/2603.08862v1#S5)中，costmap 与定位失真仍使部分 planner 失败，平均模型推理时延也未覆盖通信和规划 deadline。渲染、历史、标注/训练、参数验证与低层规划均付费；host 应保留受限参数范围、planner revision 和拒绝记录，几何、参数或时序不可信时恢复已验固定参数、重新定位或停机，模型只拥有 tuning proposal，不拥有 safety envelope 的改写权。<!-- source-family:SF-2026-ARXIV-2603-08862 -->

多个任务并存时，还可不为每个执行体逐次生成waypoint，而让语言层提出位置、优先级与类型，再由后端把任务叠成加权空间场，按当前执行体位置读取局部速度候选，并随任务和状态刷新。这样任务语义先进入连续场，再进入controller，与高层直接写动作或只调planner参数是不同接口；局部读场不等于场构造和分发不需要全局状态。[二维多UAV的受限证据](https://arxiv.org/abs/2505.00091v1)只支持这一分责，不提供完整可复算控制recipe或碰撞、稳定保证：边界条件、离散时钟、能力向量如何变为标量权重未闭合，切向旋转不独自证明径向避碰，障碍内部置零也不是安全屏障。原对照同时变语言解析器与场后端，未隔离收益且未给端到端时延；状态汇集、场求解/分发、API与低层执行均计费。场、坐标或刷新时序失配时，回到显式任务分配、轨迹规划和已验独立controller，不能让语义解析正确替物理控制签字。<!-- source-family:SF-2025-ARXIV-2505-00091 -->

对于浮动基座上的视觉操作，proposal 到动作之间还隔着真实末端 pose 的估计：可以由 analytic forward kinematics 加上 learned SE(3) residual 与静足 leg odometry，形成 task-space residual，再让 tracking policy 消费该残差及 IK/planner reference，必要时重规划。训练或校准这一 estimator 要支付独立 MOCAP 数据与本体绑定成本，encoder 上较小的 joint tracking error 也不保证世界坐标中的末端误差更小。[受限 humanoid 对照](https://arxiv.org/html/2602.16705v1)就出现 joint 与 end-effector 指标方向不同；MOCAP oracle 的结果不能挪作 learned pose，使用 oracle 的 replan 消融也不认证自主估计链的全部因果收益。静足、相机视域、可达 workspace、抓取 retarget 与物体未滑脱都是边界，在线目标消失或估计漂移时仍须重新观测、停止或回退传统 state estimation/controller。固定基座且 FK 足够准确时，直接规划和原 joint-tracking 路径仍合理，foundation-model grounding 不替代低层测量或安全验收。<!-- source-family:SF-2026-ARXIV-2602-16705 -->

无需重新训练VLM，不等于无需场景先验。一条导航分支先从离线单目walk video重建geometry/semantic bank，再让当前观察重定位到bank，VLM提出waypoint，由controller执行；目标语义可以不直接出现在原video，但可执行几何仍依赖bank覆盖。单目重建没有天然的metric尺度，需用camera-height等额外先验锚定，不能把相对几何直接当机器人可行走的米制路径。bank revision、尺度来源、当前观察和relocalization状态因此是控制输入，而非只保存一段“相关视频”。<!-- source-family:SF-2026-ARXIV-2512-24212 -->

[RANGER v1 §IV–VI](https://arxiv.org/html/2512.24212v1)的受测导航从可与bank匹配、靠近录制路径端点的区域启动，不证明任意陌生起点都能定位；其offline bank也不是会随新动作自动更新的环境事实。这条分支节省任务finetune，却增加预录、重建、标定和在线匹配成本，遮挡、场景变化、尺度漂移或失去重叠时应停止推进、重新观测/建图或回退显式state estimator和安全controller。普通模块化导航在几何可靠且语义任务固定时仍合理，纯VLA又有不同的数据与实时性条件；有限导航成绩不授完整场景覆盖或物理安全。

语言还可以只在更新时参与 controller 的结构设计，而不进入每一步实时动作：先把指令转成由语义 features/operators 连接的可微 policy 图，再用 demonstrations 调整该图的参数；新的语言要求重建结构，新增示教则在既定结构上重训参数。这与给固定 controller 增加 VLM 条件输入不同，结构、代码、示教集与参数版本应作为一个可回退的 artifact 验收。生成的英文 summary 只描述结构和部分 constants，不自动反映训练后的全部权重，更不认证真实环境中的因果或安全。该分支增加代码生成、结构验证、示教与反复训练成本；受限模拟器的结构化观测和用户研究也未隔离语言接口本身的全部因果收益，不能外推真机或自然视觉输入。结构无法执行、示教覆盖不足或低层 deadline/safety 检查失败时，保留已验证的固定 policy、传统模块化 controller 或人工控制；语言编辑不拥有 actuator commit。<!-- source-family:SF-2026-ARXIV-2602-04213 -->

当任务与环境足够受限，还可把语言模型的工作停在离线author阶段：生成并修复带感知、前后条件和有界恢复的skill包，先冻结代码、描述与runtime身份，再以新抽布局独立qualify；通过后，线上由确定执行器或只读描述的便宜caller调用同一primitive后端。[受限Skill-RSI分支](https://arxiv.org/html/2610.25114v1#S3)将变化留在artifact而不更新权重，也不让caller绕过控制与安全检查。改进需分别对照继承旧包、execution feedback和多次尝试择优，初稿已够的任务只证明资格验收，不证明递归改进。冻结后的新layout测试及百次零abort仍非物理安全证明；模拟中的有限跨caller复用也不授任意任务迁移。Author所有失败campaign、模拟/审计、资格考试及线上感知/控制均计费，没有同条件direct-control基线就不算break-even。场景、版本或恢复超出包的支持时，停止复用并重qualify，保留在线规划、传统controller与人工接管，不能由旧hash或成功记录批准新动作。<!-- source-family:SF-2026-ARXIV-2610-25114 -->

离线程序还可以成为新生成器的监督目标，而不只冻结成供caller检索的同一skill包：让较强teacher读取任务与声明的结构化场景state，生成调用有限primitive的完整程序，在随机模拟初态中执行，只把满足已定义终态谓词的程序交给小模型作SFT。[BLAZER的受限分支](https://arxiv.org/html/2510.08572v1)交付的是state→code模型，既不是原冻结包，也不是视觉端到端动作policy或每步重观测的在线修复。成功筛选只证明这些模拟终态条件，不验证每句推理、整条路径无碰撞或真实环境安全；部署感知得到的对象/姿态是估计state，不能继承模拟GT权限。应共同保存teacher与筛后程序人口、state/坐标/单位、primitive及IK/planner版本、终态谓词和训练后生成器身份，再分别验GTstate、感知state与真实闭环。有限新任务有反退、替换基座与样本量也会改变结果，student均分超过teacher不等通用能力超越。全部teacher失败/重置、模拟过滤、SFT/选样、视觉多模型与多视标定、规划和真实回归均费。支持、感知或动作资格不足时，保已验冻结skill、显式planner/controller和停止接管，不由可执行代码、低参数量或模拟成功批准零人工先验、净实时与物理提交权。

<!-- source-family:SF-2025-ARXIV-2510-08572 -->

### VLA policy

VLA 联合建模 vision、language 与 action，减少中间手工接口。常见输出可以是离散 action token、连续 pose、flow/diffusion action chunk 或 trajectory representation。

连续action分布的条件还可进入生成过程的端点，而不只送给denoiser作旁输入：前向bridge把action连到编码后的observation，反向再从observation-shaped latent恢复动作。[BridgePolicy的受限分支](https://arxiv.org/html/2512.07212v1)因而同时改变初始支持与中间路径；SDE/SOC在这份latent构造中的界不等真实机器人动力学最优或物理可达。观察编码/动作坐标、bridge与reverse solver及训练目标须共同保存，印刷协方差简式也不补成唯一实现。RTX4090/三seed的模拟与五任务实机有限结果，存在best-five checkpoint选择、1-v-10NFE等预算差额及任务/epoch口径不齐；训练、全部候选求解、选点和真实控制回归均费。端点支持、质量或控制deadline不合时，保原noise-conditioned diffusion/flow policy、短chunk新观察与可信controller，不由更少NFE或更高平均SR批准普遍最优和安全动作。
<!-- source-family:SF-2025-ARXIV-2512-07212 -->

连续动作也不必交给独立 action expert：可把每个控制时刻的完整坐标向量，经逐位置投影作为 shared diffusion VLM 的 latent token，再用原 masked block reconstruction 生成轨迹，动作坐标 loss 经同一主干回传。逐位置接口不混时间，使跨时刻耦合发生在共享 Transformer；block 内双向、block 间因果，但最终执行仍经 controller。[Concertina 的有限对照](https://arxiv.org/html/2611.07513v1#S3)同时提醒共享空间要联合选择坐标与目标：额外 absolute 读出与 relative 主目标冲突的一个干预会严重退化，不应把共享骨干等同无梯度冲突，或将受训概率 gripper 读出当实际接触保证。预训、接口/主干适配、各 block 提案与 refine 均计费；动作坐标、语言能力或时限未验时，保留独立 expert、离散/原连续 head 及短 chunk 重观测，不由少 action-specific 参数签发泛化、安全或净实时。<!-- source-family:SF-2026-ARXIV-2611-07513 -->

共享 context 和词表也不要求各模态采用相同提交时钟：一个[受限多模态动作分支](https://arxiv.org/html/2512.00975v1#S3)按任务标记选择 mask block，文本/图像反复 remask，而动作把全 chunk 的离散 bins 一次预测，再交低层执行。这是共训表示与分别解码的接口，不是同一次 forward 取得三模态真实联合样本；单 token 条件分布或 greedy 也不提供目标 joint law。手工子任务/时间标签与未来帧监督有独立来源，更多辅助训练会令文本能力退步，不能由动作平均提高宣布所有模态互益。Token/bin、mask/条件权限、各阶段权重和真实执行时钟须共同保存；八动作摊销约 40Hz 不等每步读取新观察的 40Hz policy。全部先验/标签、各模态重采样与训练、动作生成/控制和新旧任务回归均计费；语言、离散误差或 deadline 失配时，保 action-only/原连续头、较短 chunk 重观测与独立 controller，不由共享 backbone 或一次并行读出批准无损规划和物理安全。<!-- source-family:SF-2025-ARXIV-2512-00975 -->

新本体的模态增强还须声明producer不同：从碰撞标志得到binary contact、从单目模型估depth、从physics engine读取force/RGB-D，是三种训练支持，不是同一份真实传感证据。将它们接到state、独立token或四channel视觉投影的[受限适配](https://arxiv.org/html/2512.01358v1#S3)改变融合读口，却不让模拟GTforce在部署自动可得，也不由两个独立本体适配证明零样本共享policy。模态/坐标/时间、contact/force单位、编码器新增权重可写资格与真实在线来源须共同绑定，冻结vision时的四channel初始化不补成已验更新recipe。全部模拟/IK/规划示教、深度/force取数、适配与denoise/controller、独立原新任务回归均计费；所称GR1数表缺层和G1二十trial分母不齐保原，不借一方补另一方。Producer、动作或净质量不合时，保可信原传感/示教、专用本体policy和独立controller，不由更多模态、平滑曲线或模拟高SR批准实机安全、全域跨本体和无代价泛化。<!-- source-family:SF-2025-ARXIV-2512-01358 -->

联合 policy 的参数缩减应先比较剪后直接行为，再另报恢复训练，而不把修复后的成功当作被删参数原本冗余。可用成对 VLM/VLA checkpoint 的相对权重差按 head/channel 提出候选，但保留或删除高差方向要按 module 分别验。[受限 LIBERO 对照](https://arxiv.org/html/2606.31382v1)中方向会反转，Projector20%并未一律 collapse，权重变化也不定位唯一感知/动作语义；恢复后质量不能回证即时冗余，恢复10k LoRA后的表现也不证明原部件必要或不必要。OpenVLA moderate平均76.5→62.3、π0.5 96.9→89.0，不可概括无损/统一90%保持，Long1%亦非 overall。paired 资产/剪枝选择、全部恢复和闭环回归均计费，内存少不授真实速度；模块、支持或质量不合时，保留原 policy、更窄压缩与独立恢复报告，不以训练后分数认证冗余。<!-- source-family:SF-2026-ARXIV-2606-31382 -->

选择性适配还可以先用action-labeled demos定义任务支持，而不把权重差直接解释为冗余：逐head提取激活，用留一trajectory的kNN预测动作，按示范误差选head，再按明确模块mask更新checkpoint。[RoboticSteering的受限分支](https://arxiv.org/html/2511.22697v1)的20条demo、k搜索与20head属于有监督selector人口，不是无标签因果定位。实际更新含Q/O LoRA、FFN/norm和action/time/state辅助模块，不能压成只训20个Q head；K/V冻结也不保全部消费者不变。Subset重合不是唯一无干扰分区，基线SigLIP冻结范围与randomhead分类代理又不同，不能独归稀疏语义。应保存示范/动作/激活时点、trajectory划分、k/选头和完整更新mask，分别验当前任务、联合任务及旧能力；button与多任务反退仍限。全部teleop、特征提取/cache、选择/适配、真实rollout和回归均费，缓存后kNN计时不等全选头费，推理无intervention也不免完整model或控制deadline。选择支持、质量或时限失配时，保原policy、较完整适配与独立controller/停机接管，不由少头和可解释名称批准物理语义、无干扰和实机安全。
<!-- source-family:SF-2025-ARXIV-2511-22697 -->

统一policy也不必要求每条示教都具有同一组目标标签：可以把语言、相对位姿或目标图像分别投到共同token接口，每次只从该样本已有的目标模态中选择条件，并以attention mask排除未选或缺少的部分。[受限的多目标导航分支](https://arxiv.org/html/2509.19480v1)借此混合不配齐模态的数据；被屏蔽的填充值不是新观测，缺少一种目标表达也不是实时相机失效。共同token不使不同来源的动作天然等价：车载GPS轨迹转成小车速度仍需有支持域的重标注、频率和运动学约束，远目标图像还可能依赖已录图记忆与定位。应分别验目标子集/组合、动作schema和执行adapter，到达目标也不能代签组合中的语言行为；模态、数据量与模型容量共同变化时，成功率差不唯一归于mask。数据转换、全部训练、目标编码、记忆/定位和网络控制及逐平台闭环回归均计费，新模态需再适配的结果不授无训练通用性。目标不相容、标签或控制支持不足时，保留明确的单一目标、专业导航policy和已验controller，不让统一输入批准任意本体或物理安全。

<!-- source-family:SF-2025-ARXIV-2509-19480 -->

联合输入也不证明动作遵循语言：到达目标可能依赖视觉或既有路线。可固定同一 state、观察历史与已完成指令前缀，只替换为另一条真实可执行分支的 suffix，分别比较自产动作是否变化，以及同一 reference actions 在两条指令下是否更受 matching suffix 支持。[NavBind exact-v1 的局部诊断](https://arxiv.org/html/2610.29203v1#S5)把行为变化与目标似然分开，避免把随机换动作或更大分布差当正确绑定；attention 热图变化也不证明被选区域相关或有因果作用。四动作窗口、native 步长/解码和重组文字限制外推，官方 goal success 排名不能代签这一 Gate。成对场景/路线、回放与全部打分付费；指令或动作接口不足时保留明确短目标、原 policy 与独立执行检查，不由共享 backbone 或局部 likelihood 批准真实遵令与安全。<!-- source-family:SF-2026-ARXIV-2610-29203 -->

统一移动与操作的数值向量容易实现，却可能让模型在操作阶段重新发出底座运动；可选的较窄接口先输出导航 direction 与 distance/angle value，只有 `stop` 分支才继续解析 manipulation values，把动作阶段写进 schema，而不只依赖同一向量中的数值模式。[有限实机对照](https://arxiv.org/html/2602.22663v1)在两任务各10次中由纯 value 的2/10、1/10变为4/10、4/10，只支持这个表示选择，不认证真实停稳、碰撞安全或任意本体统一。它仍使用预训练视觉语言骨干，所谓无 pre-training 仅指不依赖大规模跨机器人预训练；同域 post-training、fine-tuning、tokenizer 与多视角输入都有成本。小模型/较细词表和更长 chunk 也非单调改进，受测 chunk20与部分seen任务明显反退；schema失配、底座未停稳或接触精度不足时，保留分开的导航/操作policy、连续head和独立controller，以新观测决定执行，不让 `stop` token取得物理停机证明权。<!-- source-family:SF-2026-ARXIV-2602-22663 -->

导航到对象附近，还不等于操作器已经取得可达、朝向与净空合适的起点；‘stop后解析操作值’只能规定消息阶段，不能替物理交接验收。[UniLM-Nav的受限分支](https://arxiv.org/html/2607.06537v1#S4)先从近期带pose的RGB-D观察选择视图，定位当前任务的抓取或放置点，再用该视图的depth/标定将它提为metric条件，让模型结合本体配置提出操作就绪的底座位置；朝向再按目标几何计算。历史视图的局部坐标必须通过对应时点pose变到执行坐标，不能把较清晰的旧图当最新状态或把文字中的可达/无碰撞要求当证明。实机到达后还用当前腕相机重新细化交互点，原提案、到位与最终操作应分别保存和验收。该分支依赖已有导航、地图、标定和低层技能，zero-shot只指未为这套推理另训模型；有限OVMM/四任务实机结果仍有遮挡、边缘放置与侧墙等失败。视图筛选、重复模型调用、depth/SLAM、底座移动、再定位和完整操作均计费，部分placement策略也与基线不同，不把总体提升全归底座推理。视图过期、几何或操作支持不足时，应重观测、缩短接近步骤，保可信几何/控制与停止接管，不由近目标、方向正确或一份base pose批准真实抓放与物理安全。<!-- source-family:SF-2026-ARXIV-2607-06537 -->

#### 扩大感知模型前，先查动作能分多细

选择 action 表示，也决定了上游感知扩容能否转化为动作收益。以这里比较的 OAT 一类固定容量 codec 为例，连续动作被压入固定长度、有限词表的离散序列，便于复用语言模型的序列接口、缓存与训练管线；若任务所需的动作差异在这里被压掉，换更强的视觉 encoder 只会改善进入 codec **之前**的表示，不能凭上游指标推定执行成功率也会提高。这个固定长度前提不能泛化到所有离散表示。采用 diffusion/flow 的连续 policy 少了这道离散化瓶颈，却要承担采样步数、动作约束、时延与安全验证成本。因此扩容试验应同时固定 task/示教/评估协议，对照 encoder 升级前后在连续与离散 action head 上的闭环结果、重构误差和码本容量，而不是单测视觉表征质量。

[受限的 LIBERO 对照](https://arxiv.org/html/2604.03191v1)观察到连续 Diffusion Policy 对 encoder 升级较敏感，固定码本的 OAT 增益较弱；放宽码本曾部分恢复敏感度，但更大码本的结果并不单调。这支持把瓶颈位置列为 component-scaling 的诊断项，不证明离散动作普遍较差，也不证明作者的信息量上界在实际策略中已饱和。当前证据未覆盖真机、控制时限和物理安全；在码本重构足够且统一 token 接口更重要时，离散路线仍可成立。

即使动作 head 不变，感知扩容也要先排除训练配方造成的假瓶颈。一个受限 3D policy 对照保持 DP3 设置，分别替换 PointNet 与较大视觉骨干中的 BatchNorm/LayerNorm，观察到原先几乎无法训练的配置在更换归一化后恢复；这足以挑战“大骨干本来就不适合 policy”的归因，却不能证明所有骨干只换归一化即可。点采样顺序、颜色与坐标扰动、静止帧过滤及预训练监督都可能改变过拟合，应与容量和闭环结果共同记录，而不是把感知预训练分数直接换算成动作成功率。<!-- source-family:SF-2026-ARXIV-2604-15281 -->

[R3D 的有限证据](https://arxiv.org/html/2604.15281v1)还把 dense geometric tokens 交给 action queries，而非先池化成全局 feature；它保留可读位置，却增加 attention、点云制备和训练成本。1024 点下较小骨干更好、8192 点下中等骨干更好，辅助末端动作监督也有子任务退步，不能写成容量或联合目标单调获益。不同基线的 horizon/训练预算不等，实机骨干型号叙述未统一，训练开启的深度增强在部署关闭；三任务双相机实验不提供统一 recipe、控制 deadline 或物理安全证明。归一化、点密度或消费者质量失配时，保留较小骨干、原全局表示与已验证连续 policy，重新核真实观察和 controller，而非继续无条件扩容。

动作码本还可同时决定压缩轴与生成轴：先按物理量分组并沿时间切patch，以残差量化形成固定code tensor，再让读取同一多模态context的轻量action expert，按码层与horizon顺序分块产生codes。[受限动作codec分支](https://arxiv.org/html/2512.04952v1#S3)将codec重构误差、外层AR深度和块内并行分开比较；残差码层不天然是唯一低/高频技能，DCT损失也不认证真实接触或动力学。块内同时预测改变条件支持，不能由少几次expert forward继承逐code的精确joint分布。<!-- source-family:SF-2025-ARXIV-2512-04952 -->

应绑定本体/动作单位、分组padding、patch与码层顺序、码本/decoder、块宽和训练可见mask，另验camera编码到controller的完整周期。跨米/radian的重构容差不是同一物理风险，clip也不是安全shield；原表的块宽/调用配置未全齐，不拼唯一延迟recipe，更多码本或残差层亦会退步。表示和policy预训、全部编码/ARexpert/解码及真实任务回归均付费；某些完整链比连续baseline更慢，不以局部BAR时间或“最多3×”批准普遍净速。细动作、条件支持或deadline失配时，保更细code/较小块、原连续头与短chunk重观测，仍由独立controller验收物理提交。

动作中间层也不必在连续chunk与单一离散码之间二选一：先从多任务动作示教学习codebook，用latent对各码的cosine经独立sigmoid产生多门，再将加权码之和交给连续decoder；随后冻结这份接口，只让每个任务的state encoder学习选择它。[RoboCode的受限分支](https://arxiv.org/html/2610.32225v1)以真实future chunk推得的gate监督第二阶段，部署仍只读当前state。独立gate不是和为一的概率，软稀疏/diversity损失也不保证固定激活数或可辨识技能；非线性decoder读取组合，不能把某码单独解释为可独立相加执行的运动。共享参数资产与各任务独立selector须分账，模拟器对象/goal/proprio和动作归一化身份不能由自然视觉输入替代。有限五任务支持这份接口，code使用重叠不证未见任务迁移；离线重构、gate误差、闭环成功与仅成功episode的步数不是同一资格，部分return/步数反退，较大action MSE亦可有较高成功。全部示教/预处理、共享autoencoder和每任务selector训练、gate/decoder与真实执行回归均计费，较少共享参数不等相同总训练或控制时限。任务、状态测量或组合支持失配时，保普通连续head/离散codec、目标本体示教与短chunk重观测，不由可复用码名或模拟成功批准独立技能语义、真机安全和净加速。
<!-- source-family:SF-2026-ARXIV-2610-32225 -->

离散码也可只编码相对当前state的动作，而不承担一份全局固定的动作幅度：先由state产生各维scale w，把a/w交给VQ，再由同一state的w还原decoder输出；固定code因而可对应随state变化的动作族。[SA-VLA的受限分支](https://arxiv.org/html/2606.30113v1#S3)改变的是codec的条件接口，不是消除量化瓶颈，也不表示所有普通codec的decoder都不读state。训练/部署必须绑定同一state身份、时间、单位、scale与码本，近零w的除法和支持外状态不能靠sigmoid名称补出稳定保证。现有对照只支持有限任务中的表示选择：同组件state消融比跨codec总分更能限定增量，真机小样本与AR/parallel分别训练不授只切mask的等效性。Tokenizer与policy训练、state同步和真实执行回归均计费；状态、scale或闭环质量失配时，保固定codec/连续head、短chunk重观测和独立controller，不由更低重构误差批准真机安全或实时性。<!-- source-family:SF-2026-ARXIV-2606-30113 -->

连续动作的生成分数还可以由标量energy的负action梯度构造，使场按结构可积；但能生成示教式动作，不等已恢复真实reward。只有假设expert为相应温度的max-entropy最优policy，零噪声score才对应softQ的action梯度，积分仍留下随state改变的常数；[EnergyFlow的必要边界](https://arxiv.org/html/2605.00623v1)因而只支持同state的相对动作比较，不授跨state价值或即时reward唯一性。减同state参考动作energy能消去offset，却不会自动变成transition-based shaping或保持原最优policy；近似score、有限noise与未支持动作仍可错排。能量梯度、参考采样和训练付费，局部控制成绩不认证安全；条件或闭环回归不足时，保留普通BC/diffusion动作、真实task reward及独立controller，不以低energy取得执行权。<!-- source-family:SF-2026-ARXIV-2605-00623 -->

同一标量energy也可以直接定义行为克隆的动作生成器，而不把它解释为已恢复的reward：从噪声action chunk开始，反复按负action梯度更新，每步将更新后的动作与示教作MSE，再通过这条迭代链训练energy模型。部署时由当前观察/语言条件重新生成候选，梯度范数低于阈值或达到最大步数就停止。[EBT-Policy的受限分支](https://arxiv.org/html/2510.27545v1#S3.SS7)因此改变的是训练目标与采样停止接口，不是低energy或小gradient已证明动作正确；局部平坦、坏极小值和模态遗漏仍可能使停止早于任务完成。

这条分支省去固定噪声日程，却增加对动作求梯度、长迭代链训练与稳定化开销；动作归一化、Langevin噪声、步长规则及gradient clipping都属于配方，不能当作免费的普遍收敛保证。有限仿真/真机对照仍受baseline配置、未披露完整时延与统计口径限制，原文训练曲线说明也互相矛盾；两步对百步不是相同比例的端到端加速，少量retry观察不授任意OOD恢复或安全。多峰采样、训练稳定性或控制deadline不合时，保留普通BC/diffusion policy、短chunk重观测和独立controller；示教、全部训练/采样及闭环回归均计费，不由内部停止信号签发物理执行权。
<!-- source-family:SF-2025-ARXIV-2510-27545 -->

决策同时含离散模式与模式相关连续参数时，也可先在低维 latent 中采样离散 proposal、取最近码字，再以该码字为条件采样连续参数，而不是两个独立 head 同时猜动作。训练有明确次序：更新离散分支时使用 replay 的固定连续动作；随后用已更新离散分支的 stop-gradient latent 更新连续分支和码字，Q 目标仍可训练码字，不反传穿过离散选择。这是序贯参数化 policy，不把动作类别当执行授权，也不消除类别组合数随任务增长的压力。<!-- source-family:SF-2026-ARXIV-2601-05675 -->

[受限 PAMDP 对照](https://arxiv.org/html/2601.05675v1)在八个纯仿真环境、五次运行中支持条件化次序的局部作用；去除序贯训练的 HardGoal75.9→32.8 属消融配置，不能与主表79.5合并为同预算收益。离散/连续双采样、双Q和码本维护付费，主文硬件未披露，不授实时VLA或实机安全。容量、类别语义或连续精度失配时，保留显式类别/参数接口、普通离散或连续 policy，再由真实反馈和独立 controller 验收；仿真 reward 不承担 actuator commit。

固定 codec 的重构误差小，也不保证下游容易预测它。确定性 encoder 在给定 action 后并无随机 code entropy；这里应比较的是任务条件下的 code 分布、相邻 action 对 code 的稳定性，以及 token 间依赖怎样影响预测误差传播，而非用重构分数代替可学性。一条受限分支以不互读的 latent queries 编码，再用相邻 action 的 overlap regularization 调整离散边界，冻结主 encoder/codebook 后用额外 residual quantization 恢复细节；这些操作改变的是表示与预测接口，不证明 tokens 统计独立或严格同熵。[ActionCodec 的有限对照](https://arxiv.org/html/2602.15397v1#S4)仍有任务反退和不同 horizon/训练预算，额外 tokenizer、残差码与回归验收均付费。边界不稳、预测或闭环质量下降时，保留普通 codec、连续 policy 与重新联合训练，最终动作仍由真实反馈和 controller 验收。<!-- source-family:SF-2026-ARXIV-2602-15397 -->

#### 训练和执行要不要使用同一种动作单位

训练的动作表示与部署的执行表示也可以不同。一条跨 embodiment 的训练分支，把 action chunk 的净位移、姿态变化与 gripper 标签改写成带 frame tag 的语言描述，用 cross-entropy 监督 VLM；base frame 与 end-effector frame 分别解释坐标，而不能让相同数字默认共享物理语义。并行的连续 flow action expert 仍学习真实 chunk：训练 attention mask 隔离 raw-action 与 language-action token，阻断 action expert 梯度进入 VLM，部署只调用连续 expert，不逐步生成这些语言动作句子。这里语言标签提供的是上游训练接口，不是把自然语言直接交给 actuator，也不是用文本替代旧离散 codec 或连续 controller。

这种净变化描述抹掉 chunk 内部路径，整数厘米与姿态标签也会丢失精细差异；frame、单位、chunk horizon 与数据转换版本必须一同验收。[LAP 的受限跨机器人对照](https://arxiv.org/html/2602.10556v1)支持训练语义分支，但困难任务仍可需要适配，高频、极高精度与双臂控制未证。新增标签转换、混合数据与双目标训练有成本，部署连续 expert 的局部 25Hz 也不是完整闭环 deadline 或安全保证。任务需要细路径、接触精度或 frame grounding 不可靠时，保留原 action token/连续监督和机器人专门适配；更可读的训练标签不拥有动作提交权。<!-- source-family:SF-2026-ARXIV-2602-10556 -->

共享训练接口还可以只统一动作的部分分量，而不把不同手型的全部坐标塞进同一码本。先在 egocentric 相机坐标约定下把 wrist／末端 XYZ 与姿态、夹爪或原生关节分开：位置组共用码本，其余组保留本体私有码；在后续骨干预训练中，人视频只监督共享码，机器人另保留私有码监督，随后由连续 action expert 读取骨干及动作占位处的表示。[这一受限分码分支](https://arxiv.org/html/2610.33685v1#S3)把跨本体监督与执行输出分开，不是自动学出了可辨识的通用动作语义；同码向量聚类也不能独立证明共享了真实意图。有限对照同时增加预训练阶段与数据，未隔离分码的唯一收益，私有码的完整输出布局亦未闭合，不补执行 recipe。人手恢复、坐标标定、码本与多阶段训练、目标机器人示教及连续动作回归均付费；共享位置丢失接触或手型信息、标定失配时，保留原生动作监督、专门 policy 与独立 controller，不由共享码或成功均值批准跨本体物理执行。<!-- source-family:SF-2026-ARXIV-2610-33685 -->

没有原生action labels的人视频也可以先提供运动监督，而不是直接给目标机器人的执行码。对相隔固定时间的图像对，用两组queries和独立码本分别压缩前景运动与背景变化，再以完整、仅运动和仅背景三路重构监督共享decoder；前景mask只是引导信息分配的归纳偏置，不能证明运动码已隔离出纯意图。随后冻结codec，把运动码当作VLM预测标签，部署则让另训的机器人action expert消费其hidden intent、当前独立视觉特征和proprioception；预测意图与新观察因此不必挤在同一表示里，也不把人手码直接交给actuator。

[受限跨本体对照](https://arxiv.org/html/2606.18955v1#S4)中，替换当前视觉入口、冻结VLM和同源latent基线支持该分工的局部作用，仍有任务反退与细操作容量不足；经过domain子空间剥离后的CKA只描述所处理特征，不认证语义等价或因果解耦。视频预训练不使用原生动作标签，也仍依赖分割mask和目标机器人示教；codec、mask、视频/VLM预训练、LoRA、独立视觉编码、动作expert与真实闭环回归全都计费。遮挡、mask或本体支持失配时，保留原生action监督、连续policy和可靠新观察，由controller与实际恢复能力验收，不由高层意图或60Hz名义部署频率签发精细控制与完整deadline。

<!-- source-family:SF-2026-ARXIV-2606-18955 -->

离散动作还可以只是取得共享初始化的一阶段监督，而不必决定部署始终输出离散码：先用视觉问答与离散action tokens训练视觉语言骨干，再换连续flow动作分支，先固定骨干只训动作分支，随后开放联合更新。[WALL-OSS的受限分支](https://arxiv.org/html/2509.11766v1#S3)在共享attention下按任务静态分配视觉语言与动作FFN；这种分流不等于各阶段梯度始终隔离，联合阶段仍会改变原语义。动作消费者还可选择以自产CoT/subtask为条件或直接读取原观察和指令，是否需要中间文字应另验，不由统一架构补造自适应开关、全链可微或异步实时保证。额外VQA、数据与阶段同时改变，局部指令/长程进度改善不能唯一归因于路由；直接颜色匹配收益很小，精细操作仍可弱于原连续policy。多源坐标/时钟归一、标签、各阶段训练、额外FFN与推理文字和flow都付费；语义、动作精度或时限回归不稳时，保留直接action训练、较简单的连续head或原分离planner/controller，以真实新观察和闭环结果验收，不让中间文字取得物理提交权。
<!-- source-family:SF-2025-ARXIV-2509-11766 -->

把连续 action chunk 压成固定离散 codes，便于复用 autoregressive 接口，却不自动给 token 建立可学习的先后语义。一条训练侧分支把 code 的可见性绑定到 flow 求解阶段：noise 起点可读全部 codes，随 time 推进逐步移除前部条件，最后 codes 保留到更晚阶段；早期信息可通过已经演进的 action state 留下影响，后部条件偏向剩余细节。冻结 tokenizer/decoder 后，policy 预测 ordered codes，再由 decoder 还原完整动作。这是生成过程的 coarse-to-fine 分解，不是 token 对应物理时刻或离散前缀自带执行权。

阶段 mask、VQ/codebook 维护与 flow detokenization 增加训练和解码成本，也可能让次序或容量成为新的瓶颈。[CATok 的 matched annealing 对照与 native-decoder swap/removal](https://arxiv.org/html/2609.35469v1)支持受测位置具有阶段相关作用，但部分干预 support 来自结构 mask，不能升级为世界因果或唯一动作语义；更长 code 序列和具体任务还有退步。Frozen decoder 只切断对应 continuous-loss 通路，autoregressive CE 仍可改变 VLM。顺序失配、重构不足、跨 embodiment 未验或预算不合算时，保留普通离散 codec/连续 policy，以真实闭环、原生动作 schema 和独立 controller 验收，不由“causal token”标签签发安全。

<!-- source-family:SF-2026-ARXIV-2609-35469 -->

同一 action-code 接口也不要求按原 AR law 逐 token 生成：[VFlash 的受限分支](https://arxiv.org/html/2611.08449v1#S3)由 primitive 直接 joint prediction，target forward 只更新 cache/feature，而不再逐 token 验证所生成动作。它已改变输出 law 与质量目标，不能继承 speculative decoding 的 lossless 权限；schema 或 box guard 也不证明物理安全。Direct accept 的某些配置质量明显退步，必须将 primitive 长度、任务质量和完整调用/控制时延共同验收；训练、额外状态与回归计费，失败时回 AR 或更短 primitive，真实动作仍经独立 controller。
<!-- source-family:SF-2026-ARXIV-2611-08449 -->

压缩动作监督也可以不先学习codec：按示教的kinematic变化与gripper事件选择关键帧、补少量子点，让模型先定位2D锚并读取外部深度，再预测稀疏末端的UV/depth、姿态与夹爪状态。经相机内外参恢复3D/base坐标后，以XYZ样条和orientation SLERP交给目标本体的低层。[这一受限稀疏分支](https://arxiv.org/html/2510.03895v1#S3)改变的是监督支持和detokenizer，不是稀疏点已保留完整接触或任意机器人joint/API；混合位置/角度的选择规则还须固定单位、采样时钟、角度处理与阈值。插值平滑和有限路径误差不证明IK可达、动力学/碰撞安全或夹爪事件等价，执行旧轨迹时异步取得新计划，也须按当前状态/时间和任务阶段验收过渡，不能只找空间最近点便继承旧执行许可。较少动作标签仍可能严重损伤原语言能力，应分验语言、轨迹重构与真实闭环，而非由较少loss或局部success批准无遗忘。轨迹制备/标定、全部训练、每轮视觉/生成、插值/低层及失败恢复均付费；接触、时钟或目标本体支持不合时，保dense示教、原action codec/连续head、短窗重观测与独立controller，必要时停机。<!-- source-family:SF-2025-ARXIV-2510-03895 -->

示教的分段还可以成为部署时迁移动作的接口，而不只减少监督帧：按接触前、抓取与接触后的事件阶段组织primitive，先在新场景匹配示范中的交互区域，再用相对几何恢复该阶段的动作并交运动规划器执行。[ManiLongShot的受限分支](https://arxiv.org/html/2512.16302v1#S3)主要以运动与夹爪规则产生事件，VLM只是另一种分段提案，不能把主结果归于语言规划。区域表示训练依赖实例mask/对应与成功示教，运行的RGB-D匹配、pose和RRT仍会受遮挡、几何失配与不可达约束；同名事件不保证接触力或连续交互等价。应共同保存示范时钟、事件/区域身份、对应与坐标变换、动作模板及执行后观察，分别验分段、迁移和真实完成。有限长程组合与少量实机位置扰动仍有低成功任务，连续擦拭或倒水不在支持内；全部标注/表示训练、示范读取、匹配/规划、失败执行与独立接触回归均计费。事件或几何不合时，保dense示教、已验短技能与传统controller，重观测或停机，不由一份成功示范批准通用长程与物理安全。<!-- source-family:SF-2025-ARXIV-2512-16302 -->

示教重采样还可以先分任务阶段，再为不同阶段付不同时间预算：以追踪/深度提出gripper与物体接近趋势，让视觉语言模型给出precision/casual标签，人工或规则补齐参考episode，再按本体/动作轨迹对齐把标签迁给其它示教。[ESPADA的有限分支](https://arxiv.org/html/2512.07371v1#S4)用这些派生标签选择降采样率并保护部分gripper事件，省去的不是所有标注与policy训练；原降采样机制也不因此成为新发明。单目距离、跨相机尺度和DTW对应不是真实contact或相同动力学，precision仍可加速，命令事件守卫亦不覆盖全部力/等待/碰撞。应共同保存原帧/动作时钟、参考episode、teacher/规则/人工修订、warp与重采样/训练版本，分别验分段、重构和真实闭环；固定比例带宽的DTW仍可能为二次渐近成本。全部追踪/深度与teacher、参考审校/对齐、数据副本及新policy训练、运行和独立任务/接触回归均付费，成功率与执行时间须分报，有限任务也有失败增加或更慢反侧。阶段、时钟或净收益不合时，保原dense示教、保守重采样与独立controller，不由自动标签、局部速度或平均成功批准免训练、全任务无损和安全执行。
<!-- source-family:SF-2025-ARXIV-2512-07371 -->

离散动作与连续 policy 还可以串行组合，而不必二择一或把两路完整动作平均：慢 planner 先给粗离散方向，快 refiner 以粗 token 为条件产生连续细动作。粗粒度、码本、计划 horizon 与细动作坐标要共同定义，否则方向信息可能过粗，或码本难度抵消条件化收益；训练从真实粗 token 切换到 planner 预测 token，也需保留切换规则与 exposure 分布，不能由 teacher-forced 成绩直接签发部署效果。

缓存未来粗意图可以摊薄慢模型调用，却使后续细动作消费旧观测生成的条件；FIFO 耗尽前不重算不等于意图仍有效。controller 仍须逐步检查 freshness、deadline 与安全约束，过期时重规划、缩短 buffer 或回退同步/单头策略。[受限粗细消融](https://arxiv.org/html/2604.24921v1)支持这条表示分支，但量化工作点不构成普遍“学习难度均衡”，平均时延改善也可能伴随成功率下降；码本选择、调用频率与闭环结果必须一起验收，不把少量受监督机器人任务外推为开放环境安全。
<!-- source-family:SF-2026-ARXIV-2604-24921 -->

任务条件还可以显式分成语义、空间与持续时间三种 token，再让同一骨干的两条 mask 分支分别读空间和时间条件，以去噪时间相关的权重组合 action flow。[ST-π 的有限操作对照](https://arxiv.org/html/2604.17880v1)采用这种子任务到短 chunk 的接口，区别于每步直接从同一融合表示生成全部动作；空间/时长辅助 head 主要是训练监督，部署仍需声明何时结束子任务并重新规划。时间分支的 causal mask 不保证整个混合 flow 严格因果：只要另一分支仍能读未来 action，联合生成就不能继承单分支的可见性保证；4D 特征与几何插值也不是真实世界状态、碰撞约束或已执行动作。阶段训练、额外 geometry encoder、子任务/box/duration 标注与双分支 flow 都计费，任务完成时间不能当纯推理 latency。分段、时钟或真实完成检测不可靠时，保留单一已验 action head、固定短 chunk 与真实重观测，不由更丰富的 prompt token 签发长期规划或物理安全。<!-- source-family:SF-2026-ARXIV-2604-17880 -->

动作由固定结构交付时，可以先冻结schema的键名、括号和标点，只让模型预测内容值，再按语义section划block并约束section间的因果可见性；先完成的固定prefix可以保存KV，后续value块由并行drafter提出、causal head检查。这分开了语法scaffold、可学习动作值和cache资格：模板正确不证明坐标、轨迹或行为安全，greedy首错接受规则也不能直接升级为随机verifier下的精确AR分布。

[Fast-dDrive的有限驾驶对照](https://arxiv.org/html/2605.23163v1#S3)支持该结构化解码路径，但单H100/bs1的TPS计入直接填好的scaffold，额外SGLang kernel/graph收益又是另一层工程变化，不能全算算法加速。共享prefix、多trajectory分叉和训练loss/noise设计都计费，残差均值的1/N解释需要独立性，平均两条可行动作也可能落入不可行区。当前只测open-loop；schema、采样分布、闭环或完整deadline未验时，保留普通AR/原action head、单条已验轨迹与独立controller，而非用格式完整或平均轨迹误差签发实车安全。<!-- source-family:SF-2026-ARXIV-2605-23163 -->

联合模型减少语义 handoff，不等于消除物理接口。action normalization、joint limits、coordinate transform、control frequency 与 actuator dynamics 仍在模型外定义。

#### 数值相近的动作，物理上也能互换吗

表示之外，训练目标也要区分语言与动作。离散语言答案常以示范 token 为目标；物理任务却可能容忍附近的多个动作，只做 one-hot action imitation 会把这些可接受方向当成同样错误。一条条件分支在 imitation 或 policy loss 外，加入以当前策略首选动作为中心的局部平滑分布约束：SFT 让协方差随策略方差变化，PPO 版本则使用固定协方差。它改变的是 policy distribution 的形状，不是由环境实际测得的 feasible set，也没有替代 joint limits 或低层 safety controller。

局部平滑可能改善动作扰动下的泛化，却可能抹掉需要分离的多峰动作，过强权重也会压制有效探索；接触边界附近，“数值相近”尤其不等于“都可执行”。[FAN 的受限对照](https://arxiv.org/html/2604.01570v1#S6)覆盖 OpenVLA/OFT 的 ManiSkill、LIBERO 与 JAKA 7-DoF + D455 实机四任务、每任务 30 次试验，不构成开放环境安全或全局 near-optimal neighborhood 证明。分布形状假设失配时，保留原 imitation/RL 目标、显式多峰模型或经验证的 controller 更稳妥。

<!-- source-family:SF-2026-ARXIV-2604-01570 -->

几何约束也可以只在训练期间塑造 action proposal，而不要求部署新增几何感知：在相同起点/目标下先求无障碍路径，在其附近放置障碍后重新规划，只保留可行的正轨迹训练；将预测动作经可微 forward kinematics 转到选定 link 点，按点到障碍的距离与安全余量给违反项附加平方 hinge，再与 imitation 联合优化。[有限近障碍到达实验](https://arxiv.org/html/2604.17896v1)表明这种特权监督可改变仅 RGB 策略的局部可行性，但训练正轨迹并不是偏好 pair，简化 link-origin/radius 和单 OBB 也不覆盖完整 mesh、self-collision、动力学或 chunk 中间连续运动。Reach error、clearance 与联合成功须分别报告；更大余量/权重可能让策略更保守而更难到达，数据增加后收益也会减弱。规划造数、FK/几何 loss 和训练全计费，部署不读这些特权量不等于已获得安全保证；本体/障碍模型失配、反馈或闭环不合格时，保留直接 BC、显式规划与独立低层 controller/停机边界。<!-- source-family:SF-2026-ARXIV-2604-17896 -->

稠密模拟评分也可以进入动作生成的条件，而不只用来从固定轨迹词表挑候选：让flow模型读取轨迹对应的reward字段，学习提出不同质量条件下的连续proposal。不过单一高score可能把停住和碰撞混在一起，连续生成又会跨过硬边界；[FlowR2A的受限驾驶分支](https://arxiv.org/html/2606.24231v1#S3)改用TTC与ego-area等逐时数组，并给连续reward加噪，减少精确字段充当某条训练轨迹ID的压力。这里改变监督条件的颗粒度和分布，不建立真实可行域或硬安全保证；有限singleproposal去项支持该选择，rule-based区域标签仍会假阳性，最终mode selector也可能把unsafe候选升到首位。应共同保存轨迹库/模拟器、reward字段与时间轴、重采样/噪声、CFG与候选数及selector训练人口，分别验proposal分布、选中动作与真实闭环。全词表逐场景离线评分、逐时标签、大规模CPU制备、两阶段模型训练、全部候选与独立控制回归均计费；reward支持、场景或选择器失配时，保固定候选/可信scorer、直接示教与已验planner/controller，不由条件值高或多数proposal可行批准物理提交。

<!-- source-family:SF-2026-ARXIV-2606-24231 -->

多峰之间的不可执行区域还可能由生成表示本身留下。先固定杯子、障碍和机器人状态，把一次接近动作简化成一个横向偏移。假定允许从左侧 `[−2, −1]` 或右侧 `[1, 2]` 接近，中间 `(−1, 1)` 会碰到挡板。若两个隐变量分别解码成 −1.5 和 1.5，隐空间里有连续路径把它们连起来，而沿路解码一直有定义且连续，那么输出必定经过 0。关键还不只是恰好命中一个点：0 在禁区内部，因而附近的一小片隐变量也会落进禁区。

推广到路径连通的开放隐空间和处处正密度的全支撑先验，只要同一状态下的安全动作分属不连通的分支、任何连接都得穿过开放禁区，连续解码器覆盖两边时，禁区的原像就是非空开集，概率非零。这就是这里说的 unsafe seam。若能从上方绕过，安全集合仍连通，单凭示范有两峰便推不出这个结论。它也没有给出某个模型的定量风险率。先离散选模式、再在分支内连续细化可以改变连通前提，却增加模式识别、错误路由和训练成本，不能替代实际碰撞与动力学检查。

接触精度提出另一种约束：若有效动作只位于低维光滑紧致 manifold 的薄 tube 内，且输出有有界密度，tube 变薄时可容纳的安全概率也受其体积限制。要集中足够质量，decoder 可能需要局部收缩、折叠或额外 refinement；这会增加条件数、表达/求解难度与时延，过度 collapse 还可能丢掉其他有效模式。[受限几何分析与匹配二维实验](https://arxiv.org/html/2602.06339v1)中，关于折叠/密度的推导另需光滑、有限原像及非奇异 Jacobian，不能把有限步 Euler/DDIM 一概视为 diffeomorphism，也不覆盖感知误差、部分观测或随机环境。前提无法验证或闭环质量退步时，应保留显式多峰表示、projection/短 horizon 和已验证的 controller；几何 proxy 不拥有物理安全提交权。<!-- source-family:SF-2026-ARXIV-2602-06339 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22596:start -->
当任务由 object、obstacle、goal 等多个 factor 组合而成时，为每个组合分别训练 monolithic policy 会让 demonstration 预算乘法增长。一条条件分支是在可审计的近似条件独立假设下，用 per-factor null dropout 训练同一个 diffusion score network，使各 factor 的 score contribution 可以组合。这里 factor registry 拥有任务组合身份，score network 只提出 action，采样 ODE 传播 score error，tracking controller 仍拥有物理提交权；闭环保证还必须把每个 factor 的误差传播进 trajectory tube。

组合泛化不是免费收益。null-factor 训练、独立性诊断和逐 factor 误差账目增加成本，trajectory tube 又依赖 Lipschitz、identifiability 与 controller contraction 等假设，可能十分保守。现有无人机任务证据只支持这条受限的 ownership chain，不能外推为任意 factor 独立或机器人安全证明；假设、观测或收缩条件失效时，应停止组合未见任务，回退联合训练的 task policy、显式 planner、短 horizon 或已验证的低层 safety controller。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22596:end -->

组合支持也可以分散到多份运动模型，而不只在同一网络中按factor dropout训练：先用通用几何导航轨迹建立共享base，再按各运动原语的奖励分别塑形；部署每个去噪步，让各模型读取同一当前轨迹及各自相关观测，将平均null预测与各条件相对null的差合成，最后把定时waypoints交给独立controller。[受限导航分支](https://arxiv.org/html/2509.17941v1)由此省去枚举全部组合的专门示范，却不免base造数、逐原语奖励与训练、多模型条件/null前向和驻留。给定轨迹的条件独立仍是假设，不同finetuned模型的null平均也不证明同一真实prior；有限采样不能据此认证约束交集或任意组合可行。该实验把指令/观测抽取预先给定，增加spec会退步，重识别失误和新轨迹跳变还会损伤跟踪；并行均值时延不等冷启或感知到控制deadline。独立验组合任务、观测支持、全部求值成本与真实闭环，失配时保留少数已验原语、原几何planner、短horizon重观测和controller停机接管，不能由轨迹合成授予物理安全。

<!-- source-family:SF-2025-ARXIV-2509-17941 -->

动作分布的容量也可放在每一步的去噪预测器，而不让每个expert各自提交一整条独立控制轨迹：在相同观测与当前生成状态下选择少数专家，混合它们的noise estimates，再由原采样器继续生成action chunk。[KDP的受限模拟分支](https://arxiv.org/html/2509.04853v1)把专家混合、生成时钟和实际执行分开；生成多个未来动作后只执行首步并重规划，不等整条轨迹已获控制许可。路由随条件变化不证明专家具有真实知识身份，打印的均衡/互信息定义未闭也不能当可执行配方；固定Top-K只限制部分专家计算，不免gate、重复去噪、驻留与dispatch费用。模型/路由条件、noise step、sampler和action horizon须共同保存，并分别验原任务、舒适/碰撞、尾延迟与完整预算。路由失配、生成质量或时钟条件不满足时，保留dense denoiser、原采样器、短horizon重观测与独立controller，不由更多专家或模拟平均成功率签发实车安全。
<!-- source-family:SF-2025-ARXIV-2509-04853 -->

共享动作模型还可以先保留肢体历史的结构，再用同一body token汇聚：每个limb读取十步局部状态，previous action提供动态位置身份，Transformer据此输出各肢体命令。[ROLT的受限分支](https://arxiv.org/html/2507.04039v1#SIII)在PPO rollout与更新中复用同一dropout mask，让训练时被遮的feature/位置支持保持对应，测试再恢复全部位置；这不同于每次重抽mask，也不使动作完全permutation-free。历史、动作身份、mask及policy版本须共同保存，指定损伤训练与新损伤测试是不同人口。有限Go1损伤/噪声结果有HLT距离反退，短真机试验不证明长期稳定。全部健康/损伤rollout、PPO与mask状态、仿真/实机reset和独立闭环回归都计费；本体、mask或质量失配时，保原shared/body或专用policy、可靠低层controller与停机接管，不由统一token批准任意损伤恢复与物理安全。
<!-- source-family:SF-2025-ARXIV-2507-04039 -->

#### 哪一轮值得继续计算，哪一轮只会延误执行

连续生成的求解预算还可按当前控制周期提出：难度分类器先读观察，再选择去噪步数或ODE/SDE分支，而不为所有状态固定同一工作量。[受限自适应采样分支](https://arxiv.org/html/2511.20906v1#S3)将调度proxy与动作质量分开，难度标签/阈值不是真实风险或下一动作必需算量；低步数误判恰可能落在关键状态。训练标签人口、selector/类别到solver映射、原policy和全控制周期应共同保存，分验每难度的成功/失败与含分类器的完整时延，不能只报policy forward。Selector/标注、全部候选训练、分类/求解与独立实体回归都付费，配方中阶段/阈值冲突未闭时不补唯一schedule；支持、质量或deadline失配时保固定已验步数、较保守求解与短chunk重观测，不由局部MSE、少步平均或难度名称批准最优预算、实时与物理安全。<!-- source-family:SF-2025-ARXIV-2511-20906 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23128:start -->
固定步数的 action decoder 在时延预算稳定、动作分布接近训练集时最容易复现；但若为少数难例保留足够迭代，简单状态也要付同样的计算费。一个条件分支把 action decoder 写成 task-conditioned fixed-point field，让当前动作状态迭代逼近任务条件下的平衡点。此时 runtime 不再只拥有一次前向，而要显式拥有 residual threshold、iteration cap、warm start 与 latency budget；residual 只决定是否继续计算，环境中的行为成功率才拥有最终验收权。

这种自适应深度用额外迭代、停止策略和更复杂的状态恢复换取困难任务上的修正能力，也会新增假收敛、振荡、warm-start 漂移与尾延迟失控。现有 RoboTwin、LIBERO 和作者模型的 matched-compute 结果只说明局部可行性；阈值扫描既不证明全局收敛，也不能给出跨任务最优阈值，objective、stopping rule 与 warm start 的收益仍可能混杂。迭代不收敛、行为回归或时延超界时，应回退固定步数的 flow/action decoder，并让低层 controller 保持最终安全提交权。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23128:end -->

停止信号还可以从示教动作的相对误差学习，而不只看 field residual。共享同一小段 Transformer 反复细化表示，每轮都用示教监督候选动作；随后只更新停止头，把各轮示教误差取负、除以正温度再做 softmax，作为哪一轮更值得选的软目标。正负号很重要：误差小的轮次才应获得较大的目标权重。

以 [LoopVLA 的受限仿真对照](https://arxiv.org/html/2605.09948v1)为例，每轮停止分数只分走剩余质量的一部分。假设前两轮分别取 0.4、0.5，分到的就是 0.4 和 `(1−0.4)×0.5 = 0.3`，余下 0.3。此时任一后续轮都不可能超过首轮，已有理由停止并选回首轮；若只是累计质量越过经验阈值就停，则不一定保住跑完所有轮次再取最大值的结果。有限轮次分配的总质量也未必等于一，不能解释成动作成功或安全概率。真正早停才省下后续计算，正态分位数式阈值本身不提供置信保证。学习停止头、两阶段训练、所有中间动作监督、阈值搜索及闭环回归都要付费，部分任务和域变化仍退步；信号失配或 deadline 不允许继续时，应回到已验证的固定深度、短 chunk 与真实重观测，提交权仍在独立 controller。<!-- source-family:SF-2026-ARXIV-2605-09948 -->

重复使用同一组权重时，也可以让快状态和慢状态以不同频率消费候选动作的剩余误差，而不是每一轮同时重写完整表示。这样能在同一驻留参数预算内执行更多细化，但工作集还包括两个状态、反馈模拟与多轮前向；训练还保反传，不能把小参数数等同固定时延或总内存。[Tiny Recursive Control 的受限振子对照](https://arxiv.org/html/2512.16824v1)只支持这种容量和重复计算的替代选择，不等学到真实动力学梯度或稳定性证明。未加权的相邻改善若在求和后只剩首末差，它不会约束所有中间轮单调；分母很小时另需有效性判断，不补为原文已实现的稳定策略。应固定反馈时点/可信范围与两个更新频率，另行检查极端延迟、错估和独立任务质量；缺匹配算量的共享/独立权重对照时不唯一归因于递归。示范、模拟、所有迭代与实际回归均付费。反馈和时限不稳时保短固定计算、可信控制环与重新观测，不凭均值或递归次数批准物理执行。<!-- source-family:SF-2025-ARXIV-2512-16824 -->

自适应深度也可以控制动作之前的内部 latent 更新，而不把每轮更新都解释为机器人动作：reasoning policy 选择内部调制量，transition 改写 latent，独立 action head 再读取它与当前观测。一个[受限 VLA 分支](https://arxiv.org/html/2606.15099v1#S3)用任务回报、更新分布熵与相邻状态跳变的代价训练这条内部循环，再以“继续少数几步是否仍有边际改善”的标签训练 exit gate；它不同于 action field residual 停止，也不要求中间状态有可读文字语义。Gate 预测低继续收益不等动作已经正确，平滑偏好也可能压掉必要变化，更多迭代仍会反退；有限 probe 可读性不能认证真实推理或跨本体不变计划。容量控制仍共同改变 RL 配方，截断文本 CoT 的均值预算也不是普遍计算等价。全部训练、编码、内部更新与 gate、动作解码和闭环回归都计费；过早退出、任务漂移或 deadline 不合时，保留固定深度、短 chunk、新观测与独立 safety controller，不让 latent 的“充分”评分提交物理 effect。
<!-- source-family:SF-2026-ARXIV-2606-15099 -->

这个自适应循环也可以从flow训练目标构造，而不只给固定步decoder增加停止器：训练仍采样生成进度，把示教action与noise插值，但不将进度输入head；恢复target沿noise减示教action的方向，并在接近示教端点时衰减，使同一observation条件下反复读取一个时间无条件field。[GeCO的受限分支](https://arxiv.org/html/2603.17834v1#S3)再用field norm阈值与最大迭代预算控制action修正，π0适配时固定time input并按新目标finetune，不是免费移除旧time条件。端点target为零不证明学习到处处正确稳定的势能：多模态目标可抵消，低残差仍可能是假收敛，最终动作继续由真实环境与独立controller验收。<!-- source-family:SF-2026-ARXIV-2603-17834 -->

同一残差还可以提出异常检查，但必须与停止计算分开定标：修正结束的field norm在受测Goal→Spatial任务组变化中用作planning-call score，过滤持续较大残差后可提前结束episode；这只是有限分布变化代理，不是物理危险、动作可行性或epistemic uncertainty的证明。检测阈值、按episode抽样人口和baseline proxy决定结论，停止剩余环境步骤也不等于模型墙钟提速。更多修正仍可能退步，VLA任务有反退；条件编码、训练、阈值搜索和重复求解须计完整成本，NFE与15Hz控制声明不能替fresh-observation deadline。残差失配、预算耗尽或物理风险时，保留固定多步flow、短horizon重观测和独立安全包络，而非让生成head自行授权执行。<!-- source-family:SF-2026-ARXIV-2603-17834 -->

自适应动作计算还可以保留已训练的Flow expert，不把停止策略再训进模型：先在原noise评估初始velocity，沿它生成一个lookahead state，再比较该点velocity与初始方向，以此选择本次chunk的求解预算。[受限两点probe接口](https://arxiv.org/html/2603.17850v1#S4)在最小分支直接消费probe state与后段velocity；需要dense求解时则回到原noise的均匀积分路径，复用初始evaluation但丢弃probe evaluation。两条分支分别拥有状态复用和额外forward成本，不把标称积分步数当全部NFE；这也不同于fixed-point residual停止、学习near-action初始化或训练endpoint corrector。<!-- source-family:SF-2026-ARXIV-2603-17850 -->

两点cosine只看方向，不看幅度变化、区间内波动或零范数退化；同向速度仍可产生非零积分误差，因此它只提出预算，不认证曲率、无损action或真实执行安全。受测对照有质量保持的局部配置，也有LIBERO和实机成功率反退，threshold sweep的步数上限与配置说明未闭合，不能照录全域最优recipe。域级阈值和probe horizon须与固定预算策略对照，同时验收整个chunk的闭环成功、完整forward/编码/传输费用与尾延迟；步数cap不等物理deadline。观测漂移、幅度proxy失灵、质量退步或预算超界时，保留固定步数Flow、短chunk与经验证controller，不由solver自行批准action commit。<!-- source-family:SF-2026-ARXIV-2603-17850 -->

连续 action flow 的训练 loss、网络输出与 sampling velocity 不必处在同一空间。Velocity head 是自然基线；若 clean action 集中在较低维结构、输入又高度带噪，直接预测 clean endpoint 可让网络输出聚焦动作结构，再由 endpoint 与当前 noisy state 的差转换为求解 velocity。比较两者应固定架构、condition、noise、数据和共同 endpoint loss，而不是把输出参数化的改变混成新的 objective；是否存在 raw-input skip 也影响 velocity head 在内部保留并抵消噪声的负担。

[MM-ABC 的受控合成比较与有限机器人消融](https://arxiv.org/html/2609.35652v1)支持该选择在其低秩、few-step 和网络条件中的价值，不证明所有动作都低秩或 velocity prediction 普遍劣化。合成实验直接给定 arm/body allocation，真实协调仍须从观测学得；full-model 平均改善也有任务退步。Clean head 不移除积分、数据/辅助 teacher 或闭环验证成本，更不授执行安全。结构假设、noise/time 分布或动作质量失配时，保留原 velocity policy、多步 flow 与已验证 controller，按实际任务与完整控制成本选择 head。

<!-- source-family:SF-2026-ARXIV-2609-35652 -->

一步动作生成也可以先改变原训练目标在哪里获得样本，而不更换velocity head、增加teacher或学习初始化：在标准条件flow matching中，将训练time向噪声端偏移，使推理第一步读取的位置得到更多监督。[受限One-Step Action控制](https://arxiv.org/html/2606.05737v1)中，丰富观察、语言与state条件下的紧凑action chunk支持这一轻量替代，但条件平方目标仍可能平均不兼容动作，多模态性不能仅凭动作维度排除。高噪偏置可改善单步却伤多步，过强偏置、变长horizon或移除state也会退步，因此须把训练schedule、condition、action horizon、flow steps与实际replanning interval一起对照；求解一步不等真实环境只执行一步。训练与encoder、全部重规划和闭环回归继续付费，有限模拟与每task五次真机试验不认证普遍条件集中、最优shift或物理deadline。条件或质量失配时，保原time分布、多步Flow、较短chunk和独立controller，不由head少forward自授执行安全。
<!-- source-family:SF-2026-ARXIV-2606-05737 -->

训练time还可以决定“允许学习哪批动作”，而不只决定同一目标被抽多少次。高质量target示教覆盖全部noise levels；另一些轨迹若仅在全局计划或局部运动上与target相合，可只让它们进入对应的高噪或低噪区间，再在当时合资格的数据中采样。这样把全time加权或整条过滤变成time-dependent数据资格，推理仍用原diffusion policy；条件是那部分动作结构确实可以借用，而不是任意次优数据自动有益。

[Ambient的有限动作对照](https://arxiv.org/html/2606.12365v1)显示local motion与task logic可有不同取舍，target数据更足或接触动力学不合时，低噪借用也会无益/反退。Gaussian理论、谱拟合或classifier分不清不证真实条件分布相同，观察域移仍未解决，且公开局部开关记法不作为完整可执行recipe。P/Q划分、分类/阈值搜索、更多数据训练与独立闭环回归都付费；局部性、分类或任务质量失配时，收紧合资格区间并回target-only、常规co-training/finetune与已验controller，不由更大可用数据池批准正确动作或安全。
<!-- source-family:SF-2026-ARXIV-2606-12365 -->

减少 action decoder 步数也可以从训练侧改变初始化，而非复用旧 cache。一条分支学习 conditional endpoint distribution，以 near-action sample 初始化，再执行一次 refinement；训练先用 proxy 阶段分别建立 coarse/fine 接口，再联合适配。这个 learned endpoint 拥有的是动作 proposal，不是当前观测下已验证的动作，也不同于固定点解码的 residual stopping。<!-- source-family:SF-2026-ARXIV-2604-24622 -->

双 head、两阶段训练与 joint adaptation 增加离线成本；coarse 初始化失败时，一次 fine refinement 并不保证修复。作者 sampling 均值不能替代闭环尾延迟、安全和困难任务成功率验收；初始化失配、任务迁移或单步质量不足时，应恢复多步 decoder 或经验证的 controller，而不是用平均采样提速授权 action commit。

更少的 flow 积分步在延迟紧时便宜，但粗积分误差与 policy 本身的偏差混在最终 action chunk 中；把省下的预算全部加回积分，也未必改善闭环结果。一个替代分支保留冻结的 VLM 与 action expert，在少步 candidate 之后加一次 demonstration-supervised endpoint residual：corrector 读取同一 observation 的 prefix KV、candidate 与对应 source noise，以示教动作减去 stop-gradient candidate 为目标，直接修正最终 chunk，而不是先改生成起点或把修正结果再送回原 AE。训练后可在受测 NFE 间复用同一 corrector，但跨 backbone 仍需单独训练；corrector 只提出动作，controller 与真实环境继续拥有执行验收。

AE-NFE 不包含这次 residual forward，prefix 编码、缓存、corrector 训练及推理都须计成本；近等 forward-time 对照支持“积分与 endpoint 修正如何分配预算”，不证明两类误差各自贡献。source-noise 输入也不是普遍必要：另一 backbone 的无噪声 corrector 更好，但独立训练与 checkpoint 不同；部分任务退步，视觉随机化下没有清楚平均收益。所测模拟闭环与 CUDA 同步 model-forward p50 不含通信或机器人执行，不能当物理 deadline/SLO。观测偏移、修正回归或预算不足时，保留未修正 base action、多步生成、短 chunk 和独立 safety controller，而不是以一次修正自授安全。 [必要机制与反证](https://arxiv.org/html/2609.21216v1)。<!-- source-family:SF-2026-ARXIV-2609-21216 -->

少步动作求解也不必让每次 evaluation 承担相同积分长度。若在固定 condition/noise 的受测轨迹中，early velocity 近似同向而 endpoint 修正集中，可保留长区间 local Flow 推进，再让同一 action expert 按起止 time 预测短末区间的平均 velocity。这不同于学习 near-action 初始化，或在完成 chunk 后加示教 residual；训练使用 first-stage 实际 candidate 作 stop-gradient 输入，以两次 local half-step 的 detached 平均速度监督末段，并与普通 Flow 损失共同更新共享 expert。末段 loss 不回穿 first candidate，不等于两 stage 参数各自冻结。

这个分配依赖 stage 画像和训练支持，固定分界不是全任务最优；自目标生成增加训练 forward，condition 编码、传输和控制仍付费，NFE 不等于墙钟。[有限 π0.5 实机组合](https://arxiv.org/html/2609.39822v1)中，model 更快却有 success 下降、成功 trial 更久或交接质量变差；offline 首 action 误差不能替 whole-chunk 闭环。模型、发布和 actuator 时钟继续按后文 trace 分账，不让两步求解自授 deadline 或 safety；画像漂移、动作回归时，保留多步 Flow、原 residual/同步 chunk 与低层 controller。<!-- source-family:SF-2026-ARXIV-2609-39822 -->

离散 masked action generator 与 refiner 共享 backbone 时，“只训修正器”需要比 stop-gradient 更明确的参数边界：generator 可只在 masked positions 计算损失，而 refiner 在全部 action tokens 上学 correction、复制末部 layers，并把 refiner 梯度限制到自己的 tail。共享部分仍由 generator 更新，因此不是整个 backbone 冻结或保证无遗忘；masked 与 all-token 两个人口也不能当成同一种监督。offline anchor 与 simulation reward refinement 增加训练、候选生成及评估成本，后者不是实际环境中的无偏改进梯度；所测 NAVSIM 版本修复前后的分数不可混合，多模块累加收益也不是相同总 compute 的单机制归因。应记录各 loss 的 token population、shared/tail 梯度入口和 simulator 版本，并单独验证自由生成及完整修正 loop；迁移、修正反退或时延超界时，保留原 generator、多步生成和已验证 controller，不能由模拟平均分或少步 forward 自授物理安全。<!-- source-family:SF-2026-ARXIV-2602-14577 -->

### Action Generator 可以跳步提案，但 Controller 才能提交轨迹

每个真实控制周期都从 noise 经多步 ODE 求出动作时，内部求解成本会沿环境 rollout 累加。Flow Map 学习同一 state 条件下两个生成 time 之间的跳步算子，允许一次前向从 noise 到 action；这里跳过的是生成过程的积分区间，不是真实环境的观察或控制周期，也不因少步就保证动作连续。

[FMQ 的受限分支](https://arxiv.org/html/2605.12416v1#S3)在在线适配时用 critic 的 action gradient，在 trust region 内构造一阶 Q 改进的训练 target；另一个推理时分支 QGBS 用 renoising、候选排序和 Q-gradient 修正细化动作。因此 critic 不只是排序器，但两种用法都不拥有物理提交权。跳步训练、critic/梯度与全部搜索候选均计费，局部 Q 改进不证明真实回报提高或满足碰撞、动力学约束。现有结果限 12 个 robotic tasks、7 个 environments 与作者 offline-to-online 设置，不构成真实机器人通用安全证明；critic、生成质量或 deadline 失配时，保留原多步 policy、短周期重观测与独立 controller，由后者继续负责动作边界和环境 commit。

<!-- source-family:SF-2026-ARXIV-2605-12416 -->

### Action Latent 必须证明自己被使用，而不是只存在于架构图中

训练一个条件变分自编码器（CVAE）时，编码器可以看示范动作块，给出隐变量 `z` 的后验；机器人下一次出手时却没有那段示范。以 ACT 为例，推理跳过这个编码器，直接令 `z = 0`，即先验均值。于是要分开问两件事。第一，固定解码器与观测，换成零或打乱不同动作块的后验样本，重构误差会变吗？第二，从头训练有、无编码器的两条路径，用部署时真正能拿到的条件执行，成功率会变吗？前一项测解码器是否读取特定示范的信息，后一项才涵盖训练路径的影响。

[一次 ACT 消融复查](https://arxiv.org/html/2609.16745v1)中，原图、原代码、默认 KL 权重下的置零和打乱几乎不改重构；另一个取消 KL 惩罚的对照却能测到重构改善。这并不让部署端获得那份后验。选哪个 checkpoint 也会改变判断：在转换过图像的人类示范 Transfer Cube 对照中，同批原代码训练跑到 10 万步，末次权重上有编码器的平均成功率高 4.4 个百分点，按各自验证损失选点却低 4.1 个百分点。两边验证指标分别含和不含 KL，都不是闭环成功率。应配平训练预算、解码器容量、随机种子、执行方式和初始状态，分别检查隐变量使用、后验与先验差距及多次独立训练的波动；复查未重现原先的大幅下降，不等于证明等效、查明原差额成因或否定所有隐变量策略。<!-- source-family:SF-2026-ARXIV-2609-16745 -->

对示范中的无关视觉线索，也可以先改变policy获准读取的特征，再用环境干预寻找较稳的支持，而不只扩大ACT的latent容量。训练时随机遮蔽视觉特征，随后在环境中比较不同mask对动作结果的影响，让选定mask限制后续policy输入；[CausalACT的受限对照](https://arxiv.org/html/2507.22380v1#S3)把示范学习与额外干预搜索分开。这里的mask是输入支持提案，不因被称因果就识别出唯一物体因素；无action self-loop下的可解性条件也不等完整真实因果图可恢复。

这条分支仍需50轮环境搜索，不是只用旧demo、免交互的泛化。单MuJoCo ALOHA方块任务的三seed/有限episode支持其局部OOD改善，domain randomization在某条件下仍更好；正文与表格成功率不齐时保原表的比较人口，不合成通用优势。随机mask训练、所有环境试验、额外显存/训练时长与独立闭环回归都计费；mask漏掉行动所需信息、环境支持或净收益不合时，保完整观测、原ACT/可信domain randomization与保守低层controller，不由局部成功率授真实机器人安全。<!-- source-family:SF-2025-ARXIV-2507-22380 -->

### Action-facing Representation 也是 Gradient Authority Boundary

把 vision/language hidden state 直接送入 action head，接口最短，在 viewpoint、task 与 action schema 稳定时也最简单；但 joint training 同时允许 action loss 直接改写通用 semantic representation。数据较窄或 real-scene visual shift 较大时，instruction generation、object grounding 与 local action direction 可能被同一 latent 中的冲突梯度一起扰动。

动作消费者需要的表示深度也不必等于语言输出需要的深度：可以截去VLM末部，在较早的视觉语言hidden states上投影后，让更有容量的flow action head逐层读取；跨动作空间则保留各自输入输出与归一化，共享调制controller，再以轻量层适配补回局部差异。[FLOWER的受限分支](https://arxiv.org/html/2509.04996v1)是在上游语义计算与下游动作生成之间重分配容量，不是证明末层永久无用、截断保持原语言能力或不同本体动作已经等价。截断点、head容量、训练数据和action schema须共同验收，较小head与过多剪层仍可退步；局部硬件上的action吞吐也不等每次新观测都能按该频率闭环。旧VLM与机器人预训练、适配、完整求解及controller回归均计费，少参数不授低总成本。任务语义、动作精度或时钟预算失配时，保留完整VLM、原actionhead与专用本体接口，由真实反馈和独立安全包络控制执行，不从平均成功率批准物理安全。
<!-- source-family:SF-2025-ARXIV-2509-04996 -->

一个条件分支是在 semantic backbone 与 policy head 之间加入 learned action queries：它们从视觉表示读取 action-relevant state，为 action supervision 提供显式 mediator。这里应区分前向接口与更新权限：若表示为 `z = fθ(o)`、queries 为 `q = mφ(z)`、动作为 `a = gψ(q)`，action loss 通常仍可经 `q` 回传到 `θ`；只有明确冻结相应参数、对相应边 stop-gradient 或规定其他梯度路由，才形成对应的更新隔离，不能从 queries 的存在推断已隔离。Backbone 负责 general representation，action-facing interface 负责方向与 trajectory 的适配，是责任划分；各分支实际允许哪些 loss 更新哪些参数，还须单独说明，controller 则始终拥有最终执行权。

Mediator 会增加 token、参数和训练不稳定面，也可能在数据不足时形成新的信息瓶颈。作者的零样本 sim-to-real 实验只覆盖少量导航场景，未披露完整 hardware、precision、control frequency 与 safety SLO；因此它支持一种 experimental interface，而不证明 direct fusion 普遍失效。

动作条件也可由专门的运动表示分支产生，而不要求通用语言主干逐token写出推理：保留冻结generalist，另训domain expert，经声明的global/local attention mask交换条件，再让一次双向读取形成的运动hidden states条件化动作生成。[MoT-VLA的有限对照](https://arxiv.org/html/2510.18337v1)区分通用语义与运动适配，却不使mask成为语义独立证明，hidden可读或motion token分高也不认证物理动作有效。主实验两份模型的参数/前向、motion监督、动作去噪与真实controller都要计费，不能拿较小版本的局部时延代表14B主配。相异预训/示教预算和有限模拟/实机不授唯一mask收益或原语言能力全保；运动条件幻觉、任务退步或控制预算不足时，保留原VLM/action head、较窄运动适配与短chunk重观测，由独立controller决定执行，不让快的隐式推理取得物理安全权。

<!-- source-family:SF-2025-ARXIV-2510-18337 -->

专用动作queries还可以直接成为并行轨迹回归的位置，而不只给另一action expert传递条件：按动作统计初始化带时序位置的queries，让它们读取视觉语言状态、相互双向交互，再在动作专用层内修正后同时输出连续waypoints。[ReasoningVLA的受限分支](https://arxiv.org/html/2511.19912v1#S3)将文本推理与动作输出长度分开，却不删除图像编码、CoT或动作监督；query先验来自训练轨迹，不是测试时已知未来。统计口径、时间/坐标、query mask、回归头与动作层须一同保存。原打印的横纵位移比不是曲率/转向角，线段长度差也不能直接当向心加速度，因此不以所谓物理reward认证控制有效或照录未闭连续policy概率；RL局部退步与碰撞反侧仍须保留。全部CoT造标、SFT/RL、多query交互、完整观测和闭环控制均计费，短动作输出的局部倍率不当传感到执行的时限。先验、坐标、质量或deadline不合时，保原action head/已验flow或自回归路径、短chunk重观测与独立controller，不由并行回归或看似平滑批准物理合理和安全。<!-- source-family:SF-2025-ARXIV-2511-19912 -->

动作消费者也可以保留两份并行条件，而不把原始视觉语言状态全部压进一组queries：让每层action latent分别cross-attend相应层的Raw状态、以及可训练action queries与proprioception，再与action自身的self-attention拼接后继续更新。[VLA-Adapter的受限分支](https://arxiv.org/html/2509.09372v1#S3)仅在Raw支路乘零初始化的tanh系数，另一条件保持直接读取；这个系数可为负，不是可信度概率或最优条件认证，初始Raw贡献为零也不保证训练后保留原动作或语言行为。默认LoRA更新与冻结backbone只训练query/head应分开验收，同层身份、输入相机/标定、动作schema和训练权限须共同绑定。双条件在所测任务的平均更好，单层仍可在子任务反胜；全部层状态驻留、两路视觉读取、query/head训练和闭环回归均付费，chunk内多步吞吐不当每次新观测的控制频率。支持、质量或预算失配时，保留直接读取、query-only或完整原策略与独立低层controller，不由小backbone、无机器人预训练或learned gate批准物理安全。
<!-- source-family:SF-2025-ARXIV-2509-09372 -->

Action条件还可来自对未来动作片段的编码，而不直接把query hidden当连续控制目标：冻结tokenizer将GT action segment编码为latent，既监督VLM query的预测，也在训练时供action expert读取；部署撤去tokenizer，改由预测latent提供条件。[受限OAT接口](https://arxiv.org/html/2607.04816v1#S3)允许latent horizon与实际action horizon不同，但训练读真实未来latent、部署读模型预测的支持差额必须单独验收。Expert不能直接attend query tokens，只限定这一条连接，不证明全部间接路径隔离；按当前action state调节latent cross-attention残差的软gate也不是可靠性或执行许可。局部horizon/gate消融有分项反退，不能只凭均值或gate曲线认证因果中介。Tokenizer造标、alignment/动作训练、在线latent预测和全部flow/control回归都计费；预测偏差、时距或控制质量不合时，保直接视觉语言条件、较短已验horizon与独立controller，不让latent替代真实新观测和动作验收。
<!-- source-family:SF-2026-ARXIV-2607-04816 -->

#### 谁读取状态，谁能用损失改写它

不希望动作监督直接改写已训练的主专家时，还可以冻结主视觉语言与动作分支，把另一种视觉表示交给从主动作专家复制的可训练旁路，再以逐层投影把旁路 residual 注入主链。两路从同一 proprioception 与 noisy action token 初态出发，随后分别演进：主链保留原视觉语言条件，旁路使用辅助视觉条件，不是在每层读取主链的 hidden state。新增的是条件与梯度通道，而不是授予旁路物理执行权；辅助 encoder 与旁路在部署时仍需运行，不同于训练后丢弃的特权 teacher。零初始化注入投影可令冻结主链在相同输入接口下从原函数启动，但 input/action adapter 的更新须另查，不能把局部初态相同当作后续行为保真。完整复制分支、视觉读取与训练增加参数、时延和耦合资产；有限任务中增加帧数、组合两种视觉表示或采用零初始也并非总能提高最终成功率。辅助状态失配、费用超出预算或任务反退时，直接融合、原冻结策略及更小的 action mediator 仍合理，由闭环任务和真实 controller 验收决定是否采用。<!-- source-family:SF-2026-ARXIV-2603-12772 -->

同一action旁路内部还可以按head分配不同的条件与监督：一组以阶段对象mask约束attention mass，一组以未来短窗的soft skill分布监督读出，另一组只读取深度encoder产生的K/V，再经零初始化投影汇回原主链。[GuidedVLA的受限对照](https://arxiv.org/html/2605.12369v1#S3)支持区别这种分配与所有heads混合所有目标，但注意力集中、probe或tSNE不认证因果解耦，零初态也不保证训练后行为无损。Mask/skill仍需模型标注与人工纠正，depth encoder在部署保留；手工factor可能遗漏接触与未知阶段，部分语言和单head切片仍更好。标签制备、辅助encoder、旁路、训练及实机回归全部付费，20Hz动作表示/50Hz插值不等模型实时deadline。Factor支持或闭环质量失配时，保留原policy、普通旁路/更完整观察与独立controller，不让更可分的heads取得物理提交权。<!-- source-family:SF-2026-ARXIV-2605-12369 -->

辅助未来监督也可以只来自本体自身，而不重建整幅场景：用已知运动链把示教 proprioception 转为 robot-base frame 中关节与末端的未来相对位移，让读取 stop-gradient action features 的旁路预测这些 tracks，再经零初始化投影向原 action expert 注入 residual。[ELAN4D 的受限对照](https://arxiv.org/html/2605.30484v1)中，track loss 只更新旁路与 decoder，原 action loss 仍可更新主链；因此隔离辅助梯度不等冻结整个 VLM。部署丢弃 track decoder，却保留控制旁路，接口不变不是零新增计算。Robot-only 目标不直接描述外物、形变与复杂接触，额外容量及 VLM-query 对照只支持局部选择，CKA 不证明唯一漂移因果。运动学标定、tracks 制备、双目标训练、保留旁路与闭环回归均计费；本体/目标失配、任务反退或时限不合时，保留直接 action supervision、完整观察与独立 controller，不由未来位移预测批准物理安全。<!-- source-family:SF-2026-ARXIV-2605-30484 -->

辅助动力学还可读取中间层并保留末层动作路径，而不把整个 VLM 宣布为冻结。[PDRVLA 的受限分支](https://arxiv.org/html/2610.37381v1)让 queries 从 detached 中间视觉语言特征提取 physical tokens，与末层原特征共同供 action expert 消费。预训时，future RGB/depth/flow 直接特征目标之外，冻结 video model 读取这些 tokens 作辅助预测；冻结参数仍允许梯度经该网络回条件 producer。联合动作训练删除 video model、保 direct future head；输入 detach 只切该边，action loss 仍沿末层路径更新 VLM。这不同于只用本体 tracks 的旁路，也不因 physical 命名取得真实状态。

Depth/flow 伪标、pool/标准化后的预测与动作所需信息须分别验收；world-model 消融主要验证特征预测，不独占动作成功因果，部分 flow 区间跨零。Subtask/ECoT 标注、生成与条件更新是另外的路径，也可反退。预训 teacher 条件反传、伪标、direct head、动作/VL 联训与全部闭环和语言回归均付费；部署无 future video 不等零新增计算或控制 deadline 已过。表示、条件或动作支持失配时，保直接 action supervision、原末层条件与真实观察刷新，缩短 chunk/独立接管，不以 detach 或较低 future MSE 签发语言保真和物理安全。<!-- source-family:SF-2026-ARXIV-2610-37381 -->

本体监督还可以只规定当前状态的相对邻域，而不预测未来 tracks 或把姿态作为动作的唯一瓶颈。[一条受限表示正则分支](https://arxiv.org/html/2510.01711v1#S2)在冻结的视觉语言主干之后，为摘要表示增加对比目标：以同 batch 机器人状态的相对距离形成软标签，让表示相似度分布拟合它，同时保留原动作预测目标与动作条件。这里监督的是给定状态坐标下的邻域，不是任务进度、相同未来动作或充分控制状态；相同关节姿态在不同指令、接触与对象条件下仍可要求不同动作，动作路径不能被这份几何目标取代。状态单位、坐标归一、温度与 batch 人口改变标签，须和表示／动作版本共同保存；邻域近似均匀时，摘要几何退化也可能满足该目标。有限控制收益仍伴随任务反退，表示层遮掉某个 view 片段也不等真实相机缺失。全部状态日志与示教、冻结主干前向、适配／投影、成对距离和动作训练及闭环回归都付费；状态语义、任务质量或预算失配时，保留原动作监督、完整观察与已验 controller，不由更高邻域一致性批准物理真值、部署净速或执行安全。
<!-- source-family:SF-2025-ARXIV-2510-01711 -->

训练期的未来状态监督还可读取同一 policy 产生的 action chunk，以 GT 相机标定、语义及实例监督比较当前／未来预测 depth 几何，再以 soft closure 回传共享 VLA；部署删除 future queries，不因此在线预测、挑选或 refine 动作。[ForeAct3D 的受限分支](https://arxiv.org/html/2610.04607v1)只预测 background／robot／object 三类 segmentation，以 staticity、rigidity 与末端运动学分别约束，不输出 instance identity，也不施加物理 hard constraints。Ground-truth instance ID 与同像素点配对后作 Kabsch，并非材料点对应，大运动或形变会失效；predicted-mask 路径仍依赖 GT ID，CALVIN Recall@2cm 从92.8降至65.9的反侧不能省。有限真机成功率与局部几何一致性不认证接触、反事实真值或安全 SLO；三维标签、点配对、未来分支训练与实机回归均计费。几何／实例支持不足时保留直接 action supervision、更完整观察及独立 controller，不把训练时软闭合当作部署时动作授权。<!-- source-family:SF-2026-ARXIV-2610-04607 -->

未来feature只在训练期使用时，辅助head消费哪一种action也需单独规定：用当前点云/状态和policy预测的action chunk去估未来表示，训练时可按概率用GT动作替换该chunk，以缓和早期预测与演示未来目标的失配；原文没有披露这份混合概率的完整时间日程。[ISS的受限分支](https://arxiv.org/html/2512.15020v1)试图避免尚不可靠的动作预测污染辅助监督，但混合概率同时改变条件人口和回传路径，不能由更低future loss认定action已因果解释未来。部署移除辅助head，不把训练时GT动作或未来target变成在线可见状态，也不证明主干免受捷径影响。Action/feature时间对齐、GT替换日程、detach/梯度边界与实际policy版本须共同验收；原多组件消融不隔离全部交互，跨训练过程挑top-5成功率也不是独立最终test。所有示教/未来编码、混合条件与辅助训练、部署policy和独立闭环安全回归均付费；日程、未来支持或控制deadline失配时，保直接动作监督、较弱辅助目标、短chunk重观测与独立controller，不由弃head或局部步时批准物理动作和实时安全。<!-- source-family:SF-2025-ARXIV-2512-15020 -->

接触目标还可以先写入原子技能和示教人口，而不只在最终policy中增加触觉通道：在full-state模拟器中以过力penalty训练技能库，让VLM按任务和背景图提出组合，再从实际执行中筛选成功且较低接触力的轨迹，训练只读视觉、触觉与本体观测的学生。[受限gentle-manipulation对照](https://arxiv.org/html/2511.05855v1)给出这条分工，但reward penalty不是硬限力，成功低力子集也不代表全部尝试或任意材料无损。技能前置/切换、teacher特权与学生可见状态、传感单位/标定和筛选分母须共同保存；模拟穿透生成的触觉点云不是物体损伤oracle。加入触觉可改善部分接触任务，仍有模态切片退步，低平均力不约束瞬时峰、扭剪或累计损伤。真实展示又使用坐标对齐、digital twin和混入模拟机械臂的scene点云，不是raw真实观察的无条件迁移；推理Hz也不等完整传感—控制deadline。场景/reward工程、全部RL和VLM失败/筛选、触觉模拟/标定、学生训练与独立真实接触/损伤回归均付费；技能支持、真实力或时限失配时，保可信目标本体示教、已验原子控制器与独立限幅/停机接管，不让蒸馏后的成功率继承教师奖励的安全权限。<!-- source-family:SF-2025-ARXIV-2511-05855 -->

接入接触信号也不保证 joint policy 会使用它：视觉、语言可能提供更容易拟合的捷径。一条不同于固定 pose bottleneck 的训练分支，只在 vision/language embedding 上加 Gaussian variational bottleneck，以早期较强 KL 压力暂时收窄这两条通道，再退火恢复它们，让 force-related 输入先获得学习机会；部署不因此获得新的动作提交权。[CRAFT 的有限对照](https://arxiv.org/html/2602.12532v1#S3)支持接触任务中的这项接口选择，但 joint torque 含 controller 与 proprioceptive 成分，不是纯接触真值；force-only 与恒定 bottleneck 对照尚未拆开，所以不能把收益唯一归因于 annealing，也不能由 torque 是多变量函数推出其信息量必然支配单一状态。额外传感/标定、teleoperation 与 bottleneck 训练均有成本；接触分布、标定或视觉恢复失配时，保留普通融合、经验证的短动作与独立低层 safety controller，以闭环任务而非通道熵验收。<!-- source-family:SF-2026-ARXIV-2602-12532 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-12641:start -->
当 action head 仍能绕过 mediator 直接读取原始视觉特征时，联合训练可能学习 viewpoint、lighting 或背景与动作的捷径；增加更多视觉数据不一定改变这条最短路径。一个更强但更有约束的分支先在无图像条件下，用 spatial goal 训练 action prior，再以 pose supervision 建立 action expert 唯一可读取的 latent visual interface：backbone 提供通用视觉 proposal，interface 只拥有 action-relevant spatial state，controller 与 environment 继续拥有动作提交和 transition truth。它把“看见什么”与“怎样行动”的梯度通道显式收窄，而不是宣称 pose 已包含全部任务语义。

这类 bottleneck 用额外训练阶段、pose labels 与更窄的信息通道换 OOD 稳定；pose 不足以表达纹理、对象内部状态、语言歧义或 contact dynamics 时，接口会系统性丢失必要证据。Viewpoint 稳定、数据充分或 latency 优先时，direct fusion 仍是合理基线；接口失配时应扩展可观测状态或回退显式几何/保守 controller。LIT exact-v1 在四种 VLA 架构的 LIBERO-Plus 扰动、组件消融和三个真实机器人任务上支持该路径，但不证明所有 VLA 都需要 pose bottleneck，也不提供开放世界或物理安全保证。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-12641:end -->

#### 学到的是画面变化，还是可迁移的运动

前面的分支主要决定动作消费者能读取什么、哪些监督能更新这份表示；通道收窄后，还要检查其中的 latent 究竟编码了什么。重建未来所需的变化信息，不天然等于机器人可执行的动作。

Action-facing latent 还可能通过重建目标偷带背景或未来画面，而没有学到动作变化。一个受限分支对同一 scene 的短间隔三元 observation 加入近似加性约束：组合两段 latent 后仍能重建第三个 observation，并分别检查 identity、inverse 与 cycle。约束直接施加在 inverse-dynamics latent 上可能出现全零坍缩或范数爆炸，停止梯度的位置也会改变结果；另一条路径在 forward-dynamics decoder 中检验 summed latent 的重建，把约束落到 observation，而非让两侧 latent 互相迎合。<!-- source-family:SF-2026-ARXIV-2604-03340 -->

这是短时局部 motion 的训练先验，不是任意物理动作可交换或全局线性；较大旋转、接触切换和 scene 误分会破坏它。pre/post-VQ位置也交换位移校准与加性一致性，额外重建和下游 policy 训练增加预算。作者 tabletop 仿真与有限实机支持局部监督收益，future leakage 只用组合一致性代理而非直接证明已消除；假设不成立时应保留普通重建、显式物理 action labels 或经校准的低层 controller，并以闭环结果验收 latent，而不只看代数指标。

动作表示还可以先要求跨画面替换后仍认回同一码型，而不预设latent可相加：从当前与未来frame提取离散码，换入别的当前frame重建，再重编码辨回原码；这只是可识别性约束，decoder仍可能藏码或共同犯错，不证明跨本体物理动作等价。[ViVLA的受限分支](https://arxiv.org/html/2512.07582v1)再把expert视频、当前agent观察和指令交给VLA，先决定query数量，再并行预测latent与真实action，由专用读出转原生连续命令。训练latent看future是监督权限，部署expert提示不是目标agent的未来观测，目标本体仍需动作decoder和语言视觉主干适配。视频pair、camera/时钟、码本/buffer与cycle、mask/query及各本体actionconsumer应共同绑定；语言相似配对和pose/mesh/规划渲染的伪轨迹不成为真实接触证书。有限未见任务/本体迁移收益也有mask消融和布局反退，真机任务文字与显示表人口未齐，不补全域成功率。全部手采/配对、codec与重建/判别训练、VLA及本体适配、视频编码和动作解码/失败恢复均费。藏码、遮挡、动作支持或deadline失配时，保普通重建/真实动作示教、较短chunk重观测与独立controller，不由cycle可认回、单视频条件或并行输出批准零适配、无捷径与执行安全。

<!-- source-family:SF-2025-ARXIV-2512-07582 -->

当局部加性不再合适，也可以先为 latent 指定非加性的组合结构：保留 soft codebook 的连续混合，将编码矩阵经 SVD 投影到 SO(n)，再用相同帧对估计并投影出 identity anchor；两段 transition 以第二段矩阵、anchor 的逆与第一段矩阵相乘，由起始帧重建两步后的观测。三元监督与单步重建共同约束组合，而不让“旋转”自动等于真实机器人坐标或无坍缩证明。[RotVLA 的有限消融](https://arxiv.org/html/2605.13403v1#S3)中，SO(n)单独仅有小幅差额，完整收益还混合 triplet 与预训练；重复使用 latent 的重建诊断也不直接证明已消除 future leakage。下游 joint denoising 可令 robot-action tokens 读取 latent，latent 不反读 robot tokens，这是条件接口，不把训练中的未来帧变成线上观测。SVD、码本、三帧重建、预训练和联合求解都付费，作者H20单步延迟还慢于所比基线；组合假设、真实动作质量或预算失配时，保留原加性短时先验、普通重建/原生动作监督与独立controller，不从组合代数签发跨本体执行或实时安全。<!-- source-family:SF-2026-ARXIV-2605-13403 -->

无动作标签视频还可以分别预训练 forward 与 inverse 两种责任：前者学习观测变化的生成表示，后者用当前/未来视觉特征的 latent 重建未来特征，而不是直接声称得到可执行动作。进入下游 action 训练时，固定 forward 表示，经适配映射送给 inverse，再更新 inverse 与 action adapter；inverse 在预训练中使用的重建 decoder 则丢弃。这使“为 action 提供表示”与“产生真实 action”明确交接，不能因为预训练能重建未来图像，就让它越过 controller 的动作验收。<!-- source-family:SF-2026-ARXIV-2604-16391 -->

分阶段预训练增加视频训练与适配成本，固定 forward 也可能限制新环境修正。原文部分仿真任务输于基线，全模块更新与局部更新的比较不独立证明唯一梯度干扰成因，有限真机连续尝试和模块延迟不能替代单次成功或并发 SLO。动作标注充分、执行预算紧或未来特征失真时，直接 BC、显式 action labels 与普通 action-facing interface 仍合理；应分别诊断 forward 预测、inverse 表示与 action adapter 的失效，不把 VQ 或丢弃 decoder 当作已消除 future leakage 的证明。<!-- source-family:SF-2026-ARXIV-2604-16391 -->

逆动力预训练也可以先消费真实动作，而暂不需要逐条语言指令：从当前/后继观察与实际action训练回读，再在示教阶段以语言替换后继图像条件，沿同一动作接口继续BC。[受限play-to-language分支](https://arxiv.org/html/2607.02466v1#S3)把动作执行先验与任务条件适配分成两阶段；训练看见的未来图像不是部署可用观察，语言替换也须经真实示教验收，不能由attention热图认定语义与motor已经纯粹解耦。所谓无语言标注仍依赖动作日志、预训练语义和可采集环境，随机play还可含人工safe-pose库、周期介入与边界限制，不等免费或自主安全探索。应保存两阶段条件schema、action归一/执行器、play/示教人口与冻结/更新集合，分别诊断语义错误、执行错误及循环/极端视角失败。采集和人工介入、两阶段训练、全部回归与物理执行均计费；条件替换、动作支持或净任务质量不合时，保直接带语言BC、明确futurecondition/原policy及独立controller，不由更多play数据或局部成功曲线批准普遍可迁移、无未来泄漏和实时安全。
<!-- source-family:SF-2026-ARXIV-2607-02466 -->

一个全景latent change还可能混合对象、背景与分配变化，因而可以先把点云聚成少量soft slots，再在对应slot之间提取局部变化：旧slot查询新点、先让各点在slots间竞争再按点归一汇聚，之后用slot差分产生latent action，跨slot条件网络读取内容、位置与这些变化，各slot再各自接受噪声预测监督。[DynaSlots的受限分支](https://arxiv.org/html/2610.32330v1)没有把slot认证为一个真实对象或latent action认证为物理命令；对称的“近邻且至少一者移动”伪关系也不能识别接触与运动起因。EMA future只是训练target，部署保留的encoder/binder每次policy调用从新query开始，只传播两帧观察，不是整episode持久tracker。低active slot仍有训练权重下限，softassignment与正则降低退化压力，却不保证完整身份或无坍缩。局部消融支持比较这些接口，但主仿真baseline引用既有结果、按每seed最佳checkpoint评价也不等独立测试；实机改用RH20T预训后成功率下降，clutter与新物体只在一个任务测，局部抗扰不能扩成开放域不变。点云标定/归一与完整点编码、各任务预训、EMA/正反预测/关系目标、binder和下游动作训练回归均计费，少slots不免全点attention或diffusion训练。对应、几何或动作支持不足时，保较完整全景表示、短窗直接policy与真实重观测，不由slot颜色或近邻关系批准对象真值、环境动力学与物理执行。
<!-- source-family:SF-2026-ARXIV-2610-32330 -->

Human video 的 transition target还可以用连续posterior而非有限VQ codebook表达：由前后帧推断latent change，decoder同时读当前帧，以感知、语义和光流辅助目标约束变化，再冻结encoder取posterior mean给policy预训练。随后保持同一flow action expert，先监督human latent chunks，再换成robot原生action chunks并做embodiment alignment；异维padding的无效部分不参与loss。[LAPT-Scale 的有限消融](https://arxiv.org/html/2610.13732v1#S3)支持这条监督/读出交接，但VQ比较只诊断LAM，并未独立证明continuous latent使robot policy更优；更高PSNR也可能伴更差动作。连续坐标仍含camera-relative motion，不自动对应可独立控制的robot自由度，alignment与controller继续必要。视频筛选、latent标注、辅助模型、全部预训练/对齐与真实动作监督均付费；遮挡、ego-motion、本体差额或闭环质量失配时，保留VQ/普通重建、显式原生动作标签与专用policy，不以可迁移latent或同head授权跨本体执行。<!-- source-family:SF-2026-ARXIV-2610-13732 -->

有动作标注的未来视频也可以先划分监督职责，而不是只增加帧数或要求一个 latent 重建整段未来。一条受限训练分支将连续 clip 的编码分成两组：视觉组的重建目标是第一帧的 latent，motor 组预测对应 action chunk，并由 motor 查询视觉组、以可学习 gate 接入条件；预训练后固定这份 clip teacher，让只读当前观测与指令的 VLA 经适配表示拟合 teacher，同时继续动作监督。未来 clip 是训练期的特权 target，不是推理时可读取的真实未来；两流共享早期编码，监督分开也不能证明静态状态与纯 motor intent 已因果解耦。

[FutureVLA 的有限消融](https://arxiv.org/html/2603.10712v1#S4.SS3)中，只加多帧 motor 表示反而退步，分开重建与动作监督提高所测均值，再条件化进一步提高均值；加 guidance 的某些任务和加入条件化的 StackCube 对照仍有反退，第一帧优于末帧的局部结果不证明所有任务都必须选第一帧。Teacher/codec 预训练、未来视频与动作标签、重建 decoder、冻结 teacher 前向及 student 后训练均计费，训练 step 时间不能当控制 deadline。Latent 相似度或受扰 MSE 也不认证物理真值，接触任务仍需真实反馈与 controller；动作或接触质量回归、特权 target 失配或完整预算不合算时，保留直接行为克隆、显式动作监督、原 policy 与独立低层校验，不以“不改推理架构”的描述自签安全。<!-- source-family:SF-2026-ARXIV-2603-10712 -->

几何与motor监督还可沿不同表示路径交接：冻结3D特征先形成带视角与时间身份的几何状态，再由相邻状态差分经动作监督提取motor target；后训练时，geometry queries拟合前者，动作通路的中间层拟合后者，teacher与真实未来只作训练特权信息。[受限对照](https://arxiv.org/html/2610.28164v1#S3)支持这种消费者分工，不证明差分排除了相机运动或两表示已因果解耦；统一表示/普通aux仍能受益，部分任务与encoder选择仍反胜，更强几何权重也会退步。3D teacher、多阶段预训练、特权视频与双目标后训练均付费，删除部署teacher不等零新增成本；表示支持、接触信息或闭环预算不足时，保留普通aux、原policy、真实重观测与独立controller，不以probe或均值成功签发物理安全。<!-- source-family:SF-2026-ARXIV-2610-28164 -->

不另建 motor target 时，还可以只迁移 teacher 的关系，而不要求 compact action features 逐点拟合 dense scene 内容：对 video patches 匹配帧内及跨视图相似关系，对 action steps 匹配相应场景序列的时间关系，teacher 只在训练提供 targets。[RGF 的必要对照](https://arxiv.org/html/2610.29282v1#A1)给出这种不同维表示的替代接口，但逐点 action 对齐的退步很小、未报训练重复，不能泛化成几何监督必然损害动作；关系项单独或部分组合也会退步。Cosine relations 不含完整 metric scale、contact 或动作因果真值，有限均值改善不能代签。几何 teacher/cache、全部成对关系与训练计费；配对时钟、监督强度或闭环质量失配时保留 video-only 对齐、显式动作监督与原 policy，不把更接近关系矩阵当作可执行世界模型。<!-- source-family:SF-2026-ARXIV-2610-29282 -->

重建完整未来特征也可能把大部分监督预算花在静态背景。导航中的一个局部分支，先由上游定位系统把机器人带到目标近邻，再以目标入口的 bounding box 训练 intent；动作训练阶段冻结 backbone 与 intent，用未来帧光流幅度最高的区域作为辅助重建目标，同时训练 waypoint decoder。辅助 decoder 在推理时删除，运动区域只是训练目标的选择器，不是无先验目标定位，也不等于目标 salience 或真实动作因果；waypoint proposal 仍须交给 controller 与环境反馈验收。<!-- source-family:SF-2026-ARXIV-2602-06427 -->

保留 dynamic query tokens、只移除区域重建监督的消融支持该辅助目标在作者导航设置中的局部作用，却不证明全部收益来自运动语义。训练使用合成街景轨迹与标注入口，局部 grid 和 A* 生成的目标也不是实机 transition truth；光流、低分辨率或畸变失配时会把错误区域强化进表示。两阶段训练、合成和标注预算仍须计入，所报设备频率不能替代完整控制 SLO 或碰撞保证。运动并不提供有效动作线索时，应保留全特征重建、显式 action labels 或更保守的低层 controller，以闭环失败检查选择辅助目标，而非以重建指标授权执行。

两帧 RGB 的 latent action 可以保留场景位移，却未必保留细指 articulation；直接把异构点云并入码本，又可能把 morphology 和坐标当动作语义。一条训练侧分支将 human 重建手形与 robot kinematics 产生的 end-effector 点云转为有有效性标记的局部几何，联合编码两手 start–goal transition，并让同一 geometric code 结合各手初始几何重建其后继；对成对端点施加一致几何扰动，forward/backward 共用 encoder/codebook/decoder，但不强加两方向 code 为互逆。视觉码保留 scene dynamics，几何码提供 articulation 监督，冻结 tokenizer 后由 bridge targets 塑形 VLM。下游共享 action expert 仍通过 embodiment-specific head 输出各自原生 action space，human 派生状态也不是 robot 控制命令，共享码本不能代替动作 schema 和 controller 验收。

手部重建、URDF/MJCF 状态转换、pair normalization、validity 与双流训练增加成本，也会继承几何误差或丢失任务证据；motion probe 和三类跨 embodiment retrieval 只检验局部可读信息，不证明 universal action semantics。受限 GR-1-only 对照同数据/优化预算支持该分支，但 UEMR 同时移除三个设计，不能隔离唯一收益；多 embodiment 训练又同时增加 batch 与步数，不能把对 GR-1-only 的增益全归因于数据可迁移性。四项 XHand 真机各 50 次只支持所测闭环，部分 baseline 还读不同相机且 backbone 不同，平均领先不代表全面优越或物理安全；附录对 Stage-2 监督 token 数的正文/表口径不一致，不继承精确该配置为已验证实现。几何/坐标失配、码语义不稳或预算不足时保留 RGB latent、显式原生 action labels 或独立 embodiment policy，重新做动作闭环与回归，而不是以重建/retrieval 分数授权执行。 [必要机制与反证](https://arxiv.org/html/2609.21948v1)。<!-- source-family:SF-2026-ARXIV-2609-21948 -->

#### 用任务、行为和阶段选择动作分支

如果需要按示教中的行为模式组织 action experts，又没有可靠的 phase 标签，路由表示可以先在训练期预付：teacher 联合读取当前 observation 与真实示教未来 action chunk，并重建动作；只读当前 observation 的 student 拟合这个 latent，随后固定 student，让可训练 router 与 action experts 学习 soft chunk 组合。无 phase 标签不等于没有动作监督，冻结 student 也不冻结 router 或语言条件 action experts。一条受限分支把 batch 内 latent 与路由概率的两两 cosine distance 对齐，而不是让每个 expert 认领真实 skill；若两侧都成为常量，距离损失仍可为零，因而几何一致不自证无坍缩或 phase 真值。每输入的熵集中也不是全 batch 负载均衡；router 只读 observation、expert 还读语言，同景不同指令的路由充分性须另验。[LAR-MoE 的有限对照](https://arxiv.org/html/2603.08476v1)支持这一分工，但冻结与整包正则消融没有隔离各正则的独有作用。所有 experts 都生成 chunk 后软加权，不由集中权重推出稀疏执行；示教、teacher/student 预训练、冻结表示前向、全部 experts、batch 成对关系与独立闭环回归均计费。路由漂移、任务质量或控制预算回归时，保留直接 BC、经验证的 phase/generalist policy、短 chunk 与独立 controller，不让可读的 expert 热图批准真实动作。<!-- source-family:SF-2026-ARXIV-2603-08476 -->

行为模式也可以先用于扩大训练时的探索，而不只把示教分给不同action experts：按每个task的示教videoembedding聚类，以离散token做条件warm-up，让同一policy在rollout中产生不同路径；另由初态观察和指令选择token，用实际episode/groupreward更新selector，部署时再取确定候选。[ExToken的受限分支](https://arxiv.org/html/2607.12931v1#S3)将训练的随机探索与部署的条件选择分开，cluster却不是真实skill标签，EE位置凸包扩大也不保证可达或完整任务覆盖。相同warm-up数据与interaction预算的局部VLA-RL对照支持这一选择，极低rollout预算仍不稳、更多簇也会退，不能从少环境交互推出全生命周期更便宜；token插入位置的append/prepend口径未齐，不补精确执行recipe。示教/encoder与聚类、token-conditioned SFT、selector与policy更新、HIL纠正及实机回归均计费，sim和真机不同优化协议分开验收；簇支持、初态路由或控制质量不合时，保普通随机探索/已验policy、较少token与真实反馈，由独立controller或人工接管，不由更高diversity和确定argmax批准物理安全。<!-- source-family:SF-2026-ARXIV-2607-12931 -->

若可从指令得到粗skill，路由也可在语言骨干的低秩更新层消费它，而不只混合多个完整动作输出：skill索引连续query与逐层router bias，content仍决定top-k专家；另一入口把示教future gripper到当前可见表面的距离转成热图监督，部署用当前观察预测的patch prior偏置action attention。[MAST-VLA的受限分支](https://arxiv.org/html/2610.32312v1)中，前者是词汇匹配得到的taxonomy条件，不是发现了真实技能或每skill固定expert；后者丢掉future次序且只读可见surface，不是接触真值。深度补洞不增加新观测，权重降级与相机标定仍须保留；prior只是加性bias，不屏蔽非高亮patch。固定dense路径不意味着残差适配后的policy不变，skill、query/bias、静态视图prior与动作head须共同验收；同时错配query/bias的消融只说明这组skill条件被消费，不能分别识别query与router bias各自作用。实机额外depth与新增head/监督限制同RGB基线归因，同setup小范围重排且无新增distractor也不授开放域；某条sequence仍低于另一policy，语义相近skill、遮挡与跨primitive姿态累积仍失败。指令匹配、未来轨迹标签、depth/标定与补洞、所有编码/专家更新/热图和动作生成、真实回归均计费，不由top-k或较少可训参数推净速。Skill、几何或动作支持失配时，保原generalist/单一路由、可信当前观察与短chunk独立controller，不让router偏好或热图替可执行性和安全签字。
<!-- source-family:SF-2026-ARXIV-2610-32312 -->

语言也可以直接决定多个policy输出的组合，而不先混合state encoder：各policy读取同一state，另由任务metadata的语言embedding产生权重，在共同action schema中加权。[LEXPOL的受限分支](https://arxiv.org/html/2510.06138v1#S3)把state表示与action侧factorization分开，两者还能联合训练，但固定metadata gate不观察执行阶段，不能由专家热图推断在线phase switch。动作向量平均也不是随机选择expert的概率mixture，不继承各端点的可达性、非凸安全域或skill语义。新组合任务仍重训gate/embedding并给任务reward，冻结expert不等零训练迁移；原算法梯度/密度口径未闭，不拼完整SAC recipe。全部语言前训/编码、多policy前向与训练、新任务适配和独立闭环回归均付费；语言、动作混合或任务支持不合时，保单任务policy、state conditioning/固定已验skill与独立controller，不由自然语言描述或可读gate批准新技能、物理安全或净速。
<!-- source-family:SF-2025-ARXIV-2510-06138 -->

任务条件也可以由已观察reward在线推断，而不重新训练整份behavior prior。一个[受限的乐观任务推断分支](https://arxiv.org/html/2510.20264v1#S3)固定预训policy族与successor-feature读出，用当前state的feature回归任务reward，再在受限任务表示候选中按乐观值选择行为；变化的是任务推断的统计状态和选择，不是凭新reward创造未被prior支持的技能。Feature、policy族与reward单位必须相容，真实每步反馈也要有取得权限；理论中episode固定任务、线性reward、perfect successor features与全局oracle不能直接移给实践逐step更新和有限random shooting。漂移遗忘会丢旧证据，置信高也不签真实可达或物理安全。全部prior预训、探索/反馈、回归与候选求值均计费，作者4090局部action加update已约原policy的4–5倍，不能由冻结权重或zero-shot名称批准免费迁移与实时SLO。任务特征失配、反馈不足或控制预算不合时，保已验固定任务policy、较保守选择与独立controller，必要时重新示教或停止，不让乐观任务估计取得physical commit。

<!-- source-family:SF-2025-ARXIV-2510-20264 -->

同一behavior prior还可以提供多种任务编码，而不让上层每换目标就重训低层policy：以学得backward特征表示状态，reward由replay样本的奖励加权特征均值形成latent，目标pose由目标状态编码，motion则按有限lookahead聚合编码；同一history-conditioned actor消费这些latent。[BFM-Zero的受限具身分支](https://arxiv.org/html/2511.04131v1#S2)将这份接口接到带privileged critic、motion正则、物理惩罚和domain randomization的预训流程，不把继承的FB原理重新算作发明，也不使共享latent拥有任意新技能或物理可达保证。Reward估计依赖replay覆盖与抽样，小样本推断在原仿真中会失败；少样本search仍要额外rollout，改变prompt不等无需适配。精选实机任务的定性展示不能替代完整成功率、独立safety envelope或控制deadline，辅助reward也不是硬约束。Motion重定向、全部预训/仿真、replay估计与latent搜索均计费；目标、身体或支持集失配时，保任务专用policy、较窄已验技能与可信低层controller，必要时停止，不由zero-shot名称批准执行。

<!-- source-family:SF-2025-ARXIV-2511-04131 -->

任务及其状态标签已明确时，另一种选择不是让policy从整段历史重新学进度，而是按已发生事件推进任务自动机，把剩余任务显式并入当前state，再由预训冻结的任务encoder提供条件表示。[受限协作控制对照](https://arxiv.org/html/2511.02304v1#S3)将这份表示学习同动作policy训练拆开，却依赖可靠label、有限plan-DFA，以及每个成员可见全局state和全员任务；分散输出不等局部可观测，也不替自然语言或真实感知完成形式化。两成员时联合学表示仍可更好，四成员冻结表示的局部收益又伴随未预训对照因显存把并行环境数减半，不能把全部差额唯一归为预训或宣布任意团队可扩展。任务等价表示是所设编码资格，不由图网络可读自证全域可辨；有限折扣训练与近似critic也不继承极限成功概率/最优分配的全部理论权限。应共同保存label与事件时钟、自动机/进度、encoder及policy、观察支持和训练/任务分配预算，分别验形式任务推进、有限环境成功与真实闭环。任务制备、图预训和驻留、全部rollout/critic候选及独立回归均付费；label、任务或观察支持失配时，保显式任务状态、简单联合学习/固定任务policy与可信controller，不由冻结表示或模拟成功批准物理提交与安全。

进度事件若来自有噪 VLM label，硬推进自动机可能把一次误识别变成永久任务状态；[受限 belief 分支](https://arxiv.org/pdf/2611.08308v1)保留 reward-machine states 的 belief，以校准 TPR/FPR、state-dependent label prior 和转移关系更新，再让 policy/reward 消费。它依赖 label 条件独立、prior 与有限任务支持，belief 不是真实进度或安全证书；本证据的 policy learning 使用 expert-written reference propositions/RM/priors，自动生成只单独测试，不能宣称完整自动流水线。校准标注、形式任务、视觉前向、belief 更新与 rollout/回归均计费；模型或校准失配时重新观察，保可信显式进度与 controller，不让概率进度自授物理行动。
<!-- source-family:SF-2026-ARXIV-2611-08308 -->

多臂系统还要求把 arm identity 从训练数据偶然位置提升为 typed actuator interface。Planner 可输出按时间排序、
每臂独立的 finite atomic prompt，统一 executor 联合产生动作；训练时同步置换每臂的 view/state/prompt/action tuple，
才能学习 role permutation，而不是记住“左臂永远负责某动作”。它只证明已见 atomic skill 的有限组合泛化，
不会自动解决 planner error、open-world skill acquisition、control frequency 或多臂 collision safety。

### Perception 可以分流，协同 Action 仍需显式耦合

<!-- semantic-body-binding:SF-2026-ARXIV-2609-12081:start -->
单一 action-facing interface 仍会把 mobile base 与 manipulator 对视觉状态的不同需求混在一起。Whole-body 任务中，底盘更关心通路与工作空间，机械臂更关心局部对象和接触关系；完全共享 query 会产生跨子系统干扰，完全独立 policy 又会丢失同步约束。一条中间路线让 Mobile Query 与 Manipulation Query 分别读取共享视觉 token，并在感知阶段互相 mask；匹配的 action branch 只读取对应 query，但 action decoder 每层仍交换状态，并用共享 flow time 联合生成同步 action chunks。Perception owner 因而按执行子系统分流，action coupling owner 再负责全身一致性；感知隔离不等于控制独立。

分流增加 query bank、对应关系、branch 参数与联合训练难度；错误 subsystem assignment 会屏蔽必要信息，过强的 action coupling 又会重新引入干扰。单一执行器、视觉需求高度重叠或数据稀少时，共享 policy 更简单。MoPA exact-v1 在 ManiSkill-HAB、四个真实任务及 Shared Query / Joint Attention / Corresponding Access 消融中支持这组接口，但每项真实任务只有 200 demonstrations、20 trials，且部分任务与强基线持平；它不证明 query state 具有物理可解释性或跨 embodiment、安全关键 control rate 的普适收益。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-12081:end -->

多机器人共享工作区时，还可先把各相机特征放到共同空间，再由 robot query 读取，而不直接拼接 view tokens。[World Dreamer v5-lite 的受限分支](https://arxiv.org/html/2610.37518v1)用相机内外参与可选 depth 将 patch 写入固定三平面；无 depth 时保 ray 上候选点，不伪称已知三维位置。Visibility gate 在近期观察窗口内保留暂时不可见格点，但状态从零构建该窗口，不是跨 decision 的任意长 world memory。固定网格也不消除全部相机编码/ray splatting 费用。Robot slots 与 camera slots 分开，robot queries 读取共享空间/scene-prefix并按相对 pose 交换；proprio/action streams 保各自身份，不因共同条件成为同一种执行命令。

训练从两条视觉路径同时遮掉选定 views、保留全部动作目标，才促使策略利用伙伴所见；仍不保证任意缺相机可恢复，learned gate 也不是真实物体状态。有限协作/实机任务没有完整组件 factorial，系统比较还混预训、数据与输入差异。校准、共享编码、空间更新、query 通信、动作求解及全部训练和闭环回归均计费；相机失配、本体不支持或共享证据不足时，保独立感知/原动作接口、短窗口与明确通信，由真实观察和各 controller 决定提交，不以固定 state 大小批准任意团队扩展、持久事实与安全。<!-- source-family:SF-2026-ARXIV-2610-37518 -->

分路感知/动作之外，还可以按阶段改变读取尺度，并单独限定跨路梯度：历史action增量与当前global feature提出三层perception权重，base与arm各自生成flow trajectory、逐层交换summary token，但对被另一分支读取的状态stop-gradient。它保留双向前向条件，不等于两个动作独立、summary是真实intent或共享condition encoder被冻结。[有限simulator消融](https://arxiv.org/html/2602.23024v1)支持动态尺度相对固定多尺度的差额；替换flow decoder又同时改变head/objective，不能证明双向stop-gradient独有收益。kinematic监督在全静止时的目标归一化、视觉affinity的物理对应与完整延迟未获实现核验；三scale、summary交换、额外loss和训练均付费。原v1只支持ManiSkill-HAB，部分task反退、目标出视域/尺寸误估碰撞/掉落仍失败，外部基线的privileged输入和RGB-only人口亦不同。尺度标签不可靠、跨路条件失配或预算不足时，保留固定scale、shared/单向decoder、重观测与原controller，不把前向互条件升级为全身安全或真实硬件验证。<!-- source-family:SF-2026-ARXIV-2602-23024 -->

上述接口决定各子系统如何取证和交换动作条件，却尚未说明协作技能怎样学得。接下来转向训练侧：课程、奖励与失败反馈怎样塑造联合行为，而不把训练判分变成运行时执行许可。

长期协作技能也可以先在可重试的模拟器中形成，而不把整段任务只交给一份固定 reward。一个受限训练分支用语言模型提出以状态变量描述的子任务及团队奖励，以视觉快照、派生状态量和各奖励分量的学习曲线反馈修订；跨子任务时保留 actor 权重，但重置 critic 和探索尺度，让旧行为与新 reward 下的价值估计分别交接。这是课程与训练状态的设计选择，不是已证明重置独占收益，也不使 VLM 判分成为物理真值。达到重试上限后再选最好策略继续，仍可能把未解决的失败带给后续任务，不能写成硬验收门。有限协作任务中，无课程的精心奖励仍可相当；最好一次、非零成功的课程比例与全部尝试平均不能互换，实机迁移也另有本体与动作尺度适配。所有课程候选、奖励生成、失败与重复训练、LLM/VLM 判断和真实闭环回归均付费；子任务判据、状态重置或净质量失配时，保留固定奖励、人工课程及已验 policy/controller，不以模拟器中的最好轨迹批准任意协作或物理安全。

<!-- source-family:SF-2025-ARXIV-2509-14380 -->

阶段图和各段奖励已由人给定时，还可以只调整训练压力，而不让语言模型重写奖励：根据上一episode最终停在哪一阶段，在下一episode提高该阶段奖励的权重、降低其他阶段权重，并保留上下界；同一episode内权重固定，连续完成后再冻结权重。[一条受限课程分支](https://arxiv.org/html/2509.13239v1#S3.SS2)用这种方式缓解已掌握奖励压过后续信号的瓶颈，允许指定的拾取、释放阶段回退，却不自动发现阶段或保证任意失败可恢复。训练teacher可读取准确状态和阶段，蒸馏后的student不再接收阶段标签，因此两者的恢复权限要分别验收，不能把student重启任务反推为teacher阶段图已允许该转移。静态奖励的局部失败与模拟器均值不证明课程普遍更优；动捕掉线导致物体已到目标却未完成释放，仍是整任务未完成。阶段与奖励调试、全部模拟/teacher-student训练、感知通信及真实控制回归都付费；阶段判据、观测或净质量失配时，保留固定奖励、人工课程和已验policy/controller，不让奖励进度自行批准物理成功或安全。

<!-- source-family:SF-2025-ARXIV-2509-13239 -->

奖励设计也可以先把整项任务的状态与动作关系作为一张图共同提出，而不是逐个子任务查询奖励：语言模型一次生成状态节点与动作边，再把 rollout 的视觉观察及奖励分量统计交给反馈模型，下一轮据此修订奖励的形式、约束与权重。[RE-GoT 的受限模拟器对照](https://arxiv.org/html/2509.16136v1)支持这条批量结构提案与训练反馈接口；图仍依赖专家/API及可用 primitive，既不是已验证的可执行状态机，也不使视觉评价成为物理真值。原文理想 bilevel 目标的链式表达不能当作实际 hypergradient：实际修订是 gradient-free 的语言反馈，整图初始化与周期更新的版本交接亦未完全闭合。部分任务不改善、Drawer 后期还会下降；最好点、百分点与最终平均应分开，不把更多反馈轮数当单调提升或同预算因果。图/示例构造、全部 RL 训练与失败 rollout、统计/视频读取、LLM/VLM 调用及独立任务回归均付费；图义、反馈或净预算失配时，保留人工/固定奖励、逐节点设计与原 policy/controller，不让奖励图代替执行约束或实机安全。

<!-- source-family:SF-2025-ARXIV-2509-16136 -->

地形适配的奖励提案还可读取短时模拟探索的统计，而不只看任务文字或示教外观：先在候选环境收集运动/接触等摘要，再让语言模型提出Python reward，以有限训练反馈选择后续候选。[受限地形模拟研究](https://arxiv.org/html/2512.16446v1)使环境支持成为reward生产者的输入，但统计不是现实动力学真值，可运行reward也不证明真实可达或安全。尤其若foundation对照同时缺少地形环境设置和policy传感器，它与完整方案的差距不能唯一归奖励代码；应把reward、地形/初态、可见传感器、policy和训练预算一起固定，并另与同sensor的人工reward比较。四类地形上的速度、探索代理和躯干稳定性可反向变化，原地不动的低姿态波动也不能算任务安全或成功。全部模拟探索、LLM候选、被弃reward及每轮PPO/环境重置和独立闭环回归均计费，单地形训练时长不含所有策略制备。地形、统计或净任务质量失配时，保人工/可信固定reward、原policy与独立controller，只有真实观察/受控执行验证后才推进，不由更高exploration score批准实机和sim-to-real。<!-- source-family:SF-2025-ARXIV-2512-16446 -->

失败反馈也可同时进入奖励构造与后续模仿人口：先由视频反思在既有primitive和物理log支持内生成结构化reward，再用同一reward及步长proxy选择成功轨迹作SFT，与RL更新交替。[受限反思训练分支](https://arxiv.org/html/2510.12710v1#S3)中的SFT并不是独立真实安全锚，因为它仍继承奖励库、筛选器与课程环境的共同偏差；去SFT失败只支持该消融风险，不证明保留它就全局aligned。视频/特权log、reward程序、环境revision、buffer准入和动作policy须共同绑定，分别验reward有效性、模仿人口和真实任务，不能由高reward轨迹自己签监督真值。负值幂与损失方向未闭不补PPO/CE recipe，较低成功时简化环境也改变训练支持，有限仿真不授实机。全部反思调用、改环境、成功和失败rollout、buffer/SFT/RL与独立闭环回归均付费；奖励、支持或质量失配时，保可信任务reward、真实示教/原policy和独立controller，不由更强自反思批准无hacking、物理安全和免费适配。

<!-- source-family:SF-2025-ARXIV-2510-12710 -->

当解释会预测自己的动作后果时，训练reward还可分别对齐‘当前看见什么’‘动作实际放在哪里’和‘随后发生什么’，而不只给成功动作一个标量。[VAORA的受限模拟器分支](https://arxiv.org/html/2607.06522v1#S3)把结构化文字中的对象、位置与首碰撞事件映到仿真log，用初态grounding分独立监督，再以冻结DQN的成功概率代理门控placement与collision分。这使事后后果成为训练监督，不让线上policy预知未来；门控值是专家估计而非实际成功或校准安全概率，格式/事件匹配也不证明完整解释、因果可识别或未写出的后果正确。Held-out类型特意限于首碰撞为关键交互的任务，单轮policy不能由失败反馈恢复；跨engine有限迁移和VQA改善不授任意动力学理解，部分attempt数与类别仍退步。应保存文字—对象/事件对应、仿真与专家训练人口、reward聚合/门控及实际任务成功，分开验静态描述、动作后果与泛化。Teacher解释/SFT、专家、所有成功失败rollout、结构解析与RL及独立任务回归均付费；代理、事件覆盖或动力学失配时保可信任务reward、较弱辅助对齐与真实观察下的controller/停止，不由高对齐分、学生胜专家或单次连贯解释批准物理安全与环境无关推理。<!-- source-family:SF-2026-ARXIV-2607-06522 -->

### Online RL 应通过受限 Action Interface 接入 VLA

直接用在线 RL 更新整个 VLA，允许调整更广的表征，但真实机器人样本少、reward 稀疏时会把通用语义能力与低层动作修正绑在同一个更新面。冻结 backbone 可以缩小参数更新范围；任务语义能否继续被利用，取决于小策略读到了什么，而不是冻结本身必然丢失语义。参数少也不意味着探索动作更安全，执行边界仍须独立约束。

<!-- semantic-body-binding:SF-2026-ARXIV-2604-23073:start -->
中间分支是在 VLA 中暴露 compact RL token，令小型 actor–critic head 读取它并细化 action，同时用原 policy 约束更新幅度。Pretrained VLA 拥有高层语义 prior，RL head 拥有局部 action proposal，低层 controller 与 safety envelope 仍拥有执行权；human operator 负责 critical-phase handoff、binary terminal reward、异常干预以及把 intervention trace 纳入下一轮训练。它不是无人监督的自主在线学习。

较少可训练状态换来样本效率和可回滚性，却可能让 token 成为信息瓶颈、让 anchor 阻碍必要适应，或在 contact-rich phase 产生危险探索。作者证据限于几小时实践和四项真实机器人任务，并依赖上述 human-in-the-loop contract，不支持通用 online-RL 保证；任务需要表征重写时仍需更广 fine-tuning，安全证据不足时回退 frozen policy、离线数据或人工接管。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-23073:end -->

这先回答了“让哪些参数接触在线反馈”。接着还要分别确定读出怎样保留任务信息、反馈由真实交互还是代理产生，以及动作生成器能提供哪种更新接口。下面是这些约束下可组合的分支，不是一条从普通视觉 RL 到 VLA 的必经升级顺序。

如果动作生成器是扩散策略，可以让 PPO 单独读到组成一次动作提案的去噪转移。[DPPO 的受限连续控制分支](https://arxiv.org/html/2409.00588v1#S4.SS1)把内部带噪动作和当前环境状态组成训练状态，前几次转移只改写提案，最后生成的动作块才交给环境，产生真实回报和下一环境状态。策略梯度使用各随机去噪转移的条件概率，baseline 只读环境状态，另设内层折扣以减轻高噪步骤的信用权重。这使环境回报可用于优化内部生成过程，也增加了采样、转移概率和训练状态的成本。只更新最后几步是论文在部分设置验证的折中。模拟对照与单项家具装配的二十次真机试验支持有限采用，低层 controller 仍负责动作提交，未验证的任务可保留原行为克隆策略或较少改动的适配。<!-- source-family:SF-2024-ARXIV-2409-00588 -->

冻结感知也不要求actor与critic消费同一个紧凑向量。[MSDP的受限接触控制分支](https://arxiv.org/html/2511.14427v1#S4.SS3)先以多传感器masked重建当前观察或action-conditioned下一观察预训融合encoder，再固定其表示；actor先对vision tokens取均值，再对各模态表示均池，避免较多视觉token淹没低维力觉/本体状态。critic则以单层、可学习query的cross-attention读取同一融合K/V，由value训练适配当前任务。非对称的是读出与更新权限，不是给critic额外privileged传感器；origin为视觉的token已混入其他sensor信息，也不由attention图取得独立sensor因果解释。

稳定pool与task-specific读出是条件分支，不是非对称必优：原PushCube桥接对照未唯一绑定所有variant两端配置，不能签“只改critic”或完整actor×critic因果；真机PushCube中预测next的MSDP-P失败，而当前重建MSDP-R与VTT可高成功，预测不能静默替代重建。mask只预训且视觉不全缺，冻结encoder不授任意sensor缺失或跨任务稳健。全部随机/示范play与传感器标定、重建/预测预训、桥接/replay和onlineactor-critic、真实重置失败及独立旧能力/接触质量回归均计费；6000online交互之外仍有离线数据与多次梯度更新，first-success和作者<55min不等最终成功率、全任务净速或安全。传感器/任务支持、表示或质量费用失配时，保稳定pool、当前重建/原融合与普通actor-critic、受控controller和人工接管，不让低重构误差或减小接触力自己获得执行权。<!-- source-family:SF-2025-ARXIV-2511-14427 -->

视觉RL的训练吞吐也可从经验生产路径拆开，而不减少部署policy的视觉输入：让state-based辅助policy反向模仿visual policy，以EMA延续其行为，再用无需render的辅助经验与原视觉经验共同训练privileged critic，最后由该critic给视觉policy提供梯度。[Echo的受限分支](https://arxiv.org/html/2610.37865v1#S3)在部署仍只消费observation；训练期额外state不是部署可用输入，nominal states上的模仿也不证明辅助访问分布或critic无偏。这是模拟视觉控制的off-policy经验分支，VLA/World Action Model仅为未来方向，不能倒写成语言foundation已验证。Walker中EMA有反退，完整SDPG对照又非相同architecture/hyperparameters；三seed、三进程共享GPU下的walltime排evaluation却含辅助steps，既不等总研究成本，也不隔离每一组件收益。辅助policy/EMA、两路buffer、state接口、共享critic、全部模拟训练和闭环回归均计费；分布、critic或净预算失配时保原视觉经验、直接视觉RL/离线适配与独立controller，不由免render经验批准实机安全或通用视觉计算节省。<!-- source-family:SF-2026-ARXIV-2610-37865 -->

视觉探索还可先把外部模型的对象mask当作有噪监督，而不让每次控制直接依赖其分割输入：用内部positive表示重构mask，同时学习对象不在视野时的negative表示，再让policy消费按可见性选择的状态。[CDE的有限分支](https://arxiv.org/html/2510.08851v1)还将截断的重构误差加到环境reward，鼓励访问尚未拟合的对象区域；误差大可能来自噪声或分布失配，不能自认真实新颖、任务进步或安全探索。训练的分支门来自外部mask，部署改读预测mask，去掉在线VLM依赖不等条件已完全一致。其五个模拟任务和少量实机Lift有局部收益，GT mask、pixel reward或去掉某组件也可在部分任务更好，逐像素合成噪声不代表所有现实错误。对象词表、mask producer/阈值、两表示、重构器与reward版本应共同保存，教师逐步分割、辅助训练、部署预测和全部闭环回归均计费；对象遗漏、噪声吸引或控制回归时，撤回该内在reward/门控，保留原RGB策略、任务reward、真实观测与独立controller，不由较少外部调用批准零成本或泛化安全。
<!-- source-family:SF-2025-ARXIV-2510-08851 -->

#### 教师接管、离线重放与在线更新各自改了什么

人类接管还可以产生未来状态的偏好监督，而不只把当前纠正动作加入示教：先沿重复当前 novice 动作的模型预测展开短窗，再将此刻 human/novice 动作对复制到这些预测状态，真实介入记录另供行为克隆。[受限模拟控制分支](https://arxiv.org/html/2510.01545v1#S4)由此扩大训练支持，却没有获得未来人类偏好：即使动力学准确，下一阶段的正确动作也可能翻转，重复动作预测更不等于每步重采 policy 的真实占用分布。应分别保存真实介入、预测器/动作保持规则、传播 pair 与 horizon，并检查标签正确率和访问分布，而不由增加状态数宣布覆盖单调改善；局部较长窗反退也不授统一最优窗。模型预测/可视化、人类监看和纠正、expert 制备、扩展缓冲、BC/偏好训练与独立闭环回归均付费，较少纠正步数不等较少总人时或真实安全。预测、偏好稳定性或总预算不合时，缩短或停止传播，保留当前状态的真实纠正、直接 BC 与独立 controller/人工接管，不让模拟偏好取得动作执行权。

<!-- source-family:SF-2025-ARXIV-2510-01545 -->

闭环策略的适应还可以先发生在历史读取状态，而不每步修改参数或另训critic：对已完成动作赋固定离散code，每个trajectory从零维护按回报强化、随时间衰减的标量，保存各历史动作当时的状态，再将它作为该action-token列的加性attention偏置。[受限连续控制分支](https://arxiv.org/html/2509.15498v1)改变的是后续策略怎样读取已实现的结果，不直接把吸引值当动作概率、状态条件value或反事实信用，也未验证通用VLA迁移。被读回报必须已经可得；causal mask不能替代动作、反馈与状态更新时间的对齐。硬量化混合不同情境，长期平均还含code被选频率，可能把常见动作越读越重；只有有界回报和明确初始化才约束状态幅度，单行attention的扰动上界不保证policy、累计回报或控制安全。原网格构造与实验配置、回报变换未闭，不能照抄为完整部署recipe；局部回报提高伴方差增加，也未隔离记忆更新、量化和偏置的独有收益。码本/网格制备、查表与fallback距离、全code衰减、attention偏置、全部离线训练/在线互动及独立评价均付费，不能由小bias或GPU驻留宣称净开销可忽略。状态时序、量化支持或闭环质量失配时，清除该trajectory派生状态，保留原无偏置policy、已验证训练路径与独立controller，不让历史回报取得物理执行许可。

<!-- source-family:SF-2025-ARXIV-2509-15498 -->

部署中更新也可以采用来源条件化的监督学习，而不增加 critic：按实际执行记录区分 human 与 policy 产生的纯来源 action chunks，混合交接窗口另行排除；成功确认只决定 episode 能否进数据，不把来源标签当动作质量。[TIDE 的受限实现](https://arxiv.org/html/2610.29264v1#S3)异步收集、训练和发布权重，但交接先清空旧动作队列，episode 内固定同一 policy generation，仅在边界采用新 checkpoint。四任务有限比较的最终性能与固定 policy 收集后再训相近，收益是更新更早可用，不是更好质量或稳定学习保证；成功筛选、人类接管与全模型训练仍有成本和偏差。标签、handoff、旧能力或控制预算失配时保留原 checkpoint、离线更新与人工接管，不让 available weights 自动取得物理执行权限。<!-- source-family:SF-2026-ARXIV-2610-29264 -->

如果教师与学生按同一局部意图协作，控制来源切换也可以不切断训练窗口，而由实际行为资格决定保留哪段：将教师纠正与学生后续执行接在同一连续序列中，只监督首次无效动作之前的有效前缀；最终episode失败不抹掉此前有支持的局部进展。[一条受限LLM–VLA后训练分支](https://arxiv.org/html/2611.18176v1#S5)还把语言条件边界单独处理：每个窗口固定起点的观测与条件，靠近操作切换时可以退回总任务，不因controller换手就重命名意图，也不把有效动作mask当作条件已对齐的证明。这不同于前述纯来源chunk的选择，适用前提是执行记录、局部反馈与意图一致性足以支持混合序列；LLM标注本身不是真实动作gold。Reported多轮训练固定prompt/skill，组件rollback还更换执行实现，不能把整套收益归给窗口或持续自主改进；控制步数更少亦不免审阅、造数、回放训练和全部尝试费用。资格、条件或闭环质量未过时，保纯来源片段、较短有效窗口、离线更新与独立controller/人工接管，不让混合数据或教师认可自授执行安全。<!-- source-family:SF-2026-ARXIV-2611-18176 -->

纠错数据也可以在可恢复的 simulator 中事后生成，而不是要求人类当场接管：以受校验的阶段图读取 privileged state、保存阶段快照，失败后从较晚阶段调用 expert，无法继续再回到更早状态，将成功恢复段接回原 policy 前缀。[SimPT 的受限比较](https://arxiv.org/html/2610.29161v1#S3)减少了恢复搜索，却不使阶段判据成为真值，也不保证每种后训练算法都受益；同初始 seeds 的独立采集不是同一次失败的逐对控制。完整模拟状态复原是数据资格，不是现实机器人 undo 权限；运行评价仍应移除 graph、expert 与 privileged inputs。编图/校准、失败恢复、expert与全部后训练均付费；状态不可复原、接触或真实域失配时保留人类纠错、原示教与独立 controller，不用模拟可恢复性批准真实继续执行。<!-- source-family:SF-2026-ARXIV-2610-29161 -->

若训练环境提供可信的局部可微动力学，还可以把短程控制与远期任务分开学习：沿有限horizon对dense控制代价回传状态梯度，末端再接一个由稀疏成功/失败reward训练的value，让actor同时获得局部修正与远期信号。[受限混合学习分支](https://arxiv.org/html/2509.10247v1#S3.SS5)中，两套reward并不相同，组合目标不自动等于原任务的无偏梯度；critic可读训练期完整模拟状态，也不授权部署actor取得同样信息。简化动力学让回传更便宜，却舍弃姿态/转子或原地转向的保真，解析raycast与GPU驻留也不保证全部观测/遮挡可微。Horizon、动力学/梯度、actor观测、critic目标与privileged输入应共同保存，分别验局部代价、最终成功和真实闭环；任务难构造平滑控制信号时，该路径仍可失败。模拟step-FPS不包含全部policy反传与更新，标定、渲染、双路学习/搜索和实机回归均付费，ONNX导出或定性轨迹也不认证sim-to-real与控制deadline。模型/目标失配或净预算不合时，保普通model-free训练、较短可信模型、原controller与停机/人工接管，不让更少交互或一条可微计算图替物理结果签字。
<!-- source-family:SF-2025-ARXIV-2509-10247 -->

有限交互预算下，策略学习还可交替使用局部梯度更新与参数子空间搜索：从近期梯度取低秩基，在当前policy附近用少量真实rollout建立坐标—回报context，再由预训练表格模型筛选较大候选池。每次只执行少量候选、补回真实回报，最后仍以已实际评估者接纳更新；[受限连续控制对照](https://arxiv.org/html/2604.27667v1#S3)中的低维“global search”不覆盖全部参数空间。基点或子空间改变后，旧坐标和surrogate不再可直接复用；排名相关也不认证每个top candidate或安全。SVD、预训练模型、全部搜索/失败rollout与局部更新都计费，同搜索评估次数不等全链同成本。排序失准、收益难摊销或真实任务不允许试错时，保留原actor–critic、有限随机搜索、离线验证和独立controller，不把更少真实候选评估当机器人执行许可。<!-- source-family:SF-2026-ARXIV-2604-27667 -->

连续动作的actor更新也可不用单点critic梯度，而在同一state采多个候选：另学state-action表示，使其cosine拟合经缩放的critic-value差，再以anchor与候选的相似kernel形成局部加权价值，供actor更新。这里表示不只作auxiliary loss，而成为更新信号的消费者；相似value不是相同动力学或真实动作可替代性。[必要机制与有限消融](https://arxiv.org/html/2605.00787v1)依赖critic排序和候选覆盖，未建立普遍单调改进，也未验证离散token/VLA迁移。候选encoder/critic评分、表示训练、replay和调参均付费，等环境步数不等同计算或墙钟预算。critic噪声、kernel失准或覆盖/费用不合适时，保留原SAC式更新、直接BC与独立controller，不让估值几何越过物理安全验收。<!-- source-family:SF-2026-ARXIV-2605-00787 -->

多步flow动作policy的更新压力还来自采样链本身，而不只来自critic如何估值：最终action的value梯度要穿过各生成步骤，减少步数虽缩短反传，却可能舍弃必要的迭代修正。一条[受限采样分支](https://arxiv.org/html/2607.10369v1#S3)不沿单一起始噪声的Euler轨迹，而在每步把当前action估计与新噪声重新插值，再用velocity field提出endpoint，仍以整条链BPTT和行为约束训练。它改变采样路径与探索支持，不证明保留原ODE的动作分布；最优flow field下的条件均值恒等和单Gaussian确定性收缩，也不认证随机多模态、近似critic与非凸网络始终稳定。应共同保存噪声/时间grid、采样与action schema、critic/行为锚和replay版本，分别验梯度诊断、候选覆盖和真实闭环；同迭代数或较小gradient spike不是全部组件的因果证明。离线数据、全部生成/反传、调参、真实失败rollout/重置与人类干预均付费，少量20/20试验和较短online阶段不授成功概率1或无人工自主。训练支持、critic或动作质量失配时，保原sampler、直接BC/较保守actor更新和独立controller/接管，不由可重用velocity、较稳定曲线或局部任务胜出批准物理安全与通用净收益。

<!-- source-family:SF-2026-ARXIV-2607-10369 -->

若连续 action generator 本身没有便宜的边际 likelihood，在线更新还可以显式保留它采样时的隐变量。一条[受限单步分支](https://arxiv.org/html/2604.03540v1)以 expert anchors 与自产 hypotheses 的 attract/repel 目标训练一次前向的 chunk generator，再给输出附条件 Gaussian head；rollout 同时保存固定先验抽出的 z 和实际执行的 action prefix。新旧策略在同一 z 上比较条件 density，固定 prior 在联合 ratio 中抵消，但这不是积分掉 z 后的边际 action density；未执行 suffix 不应获得当前环境反馈的 credit。Stop-gradient target 的数值等于 drift 范数，不证明实际训练梯度是其全导数或零 drift 必恢复真实分布；部署移除探索噪声也是另一个待验 operating point。少 NFE 不等同比例墙钟收益，有限图像任务有反退，真机 45/60 及双臂 55% 更不是安全保证。Expert 数据、多 hypothesis、Gaussian/PPO 更新、reference anchor 与真实交互都付费；条件接口、质量或闭环失配时，保留原多步 policy、直接 BC 与独立 controller/人工接管，不由可算 ratio 批准动作执行。<!-- source-family:SF-2026-ARXIV-2604-03540 -->

举个只为算清概率的离散例子。隐变量等概率取甲、乙，旧策略在两者下给某个已执行动作的概率分别是 0.2、0.8，新策略变成 0.4、0.6。只看动作，前后都是 0.5，比值是 1；若本次确实抽到甲，连同甲一起算，比值却是 2。把甲丢掉或重抽，就在回答另一个问题。若夹爪接近之后人已接管，记录还得标出切换点，不能让未执行的自动闭爪指令领走人工成功的奖励。

#### 进展、奖励和纠正分别由谁报告

在线策略的进度信号还可以先由不含动作标签的视频生产，而不要求每条人类经历都能直接监督机器人控制。一个受限分支以成功示范中的两个画面和任务描述预测相对进度，另按轨迹早晚区间学习done，再与数字化动作监督共享多模态训练；实机更新时，动作policy、产reward/done的模型和用于GAE的value head仍是不同消费者，不能因同源backbone或“critic”名称合成一个真实价值函数。时间先后只是在所选高效示范中的代理：按剩余轨迹长度归一的正反pair标签并不互为相反数，静态画面、停顿或回退也未必表示同样进展，因而不继承势函数差的保策略保证；done标签更不批准物理完成。示范NLL重放、人工选择失败初态重置和引导探索会改变训练支持，不能计作完全自主或免费样本效率。视频制备、进度前向、value学习、全部成功失败实机互动和人控均付费，异步观察—动作错位及不同推理后端的行为概率还须单独核验；局部成功率与排队分配时间不替端到端控制或安全SLO。进度失真、探索恶化或效用回归时，保留可信任务结果、离线示范、原policy与独立controller/人工接管，不让自报进度取得执行权。

<!-- source-family:SF-2025-ARXIV-2509-15937 -->

进度sensor的监督也可以先由可观测模拟状态构造，而不只用成功视频的时间先后：将reach、grasp、lift、move、place设为具名phase，用接触、离桌与目标邻近判边界；再在特定phase制造miss、collision、drop、jitter或recovery，并过滤物理无效轨迹。[受限失败造数分支](https://arxiv.org/html/2607.13033v1#S3)由此教sensor区分部分进展、回退与终局成功，但这些reward曲线仍是设计的proxy，不是自动发现的真实价值或保最优policy势函数。部署训练将短窗历史的dense分数按action chunk消费，稀疏真实success仍另行锚定；MPC距离与两项少量真机结果不批准一般完成或物理安全。全部sim/规划与失败筛选、sensor训练/历史前向、真实rollout/reset和独立success回归均付费；phase/视觉或奖励失配时保原稀疏反馈、可信示教与独立controller/接管，不让预测进度自授动作或完成权。<!-- source-family:SF-2026-ARXIV-2607-13033 -->

不训练专用 progress model 时，也可先让一个独立 context 叙述整条视频，再让另一 context 根据任务生成成功 criterion、据此评估各时刻，而不直接把“视频越后越成功”作为标尺。[这条受限描述—评估接口](https://arxiv.org/html/2611.03622v1#S4)还先用任务与视频提取全部场景实体，只把实体交给叙述器，避免不知目标时漏掉关键对象；因此它没有完全隔断任务信息，自生 criterion 也不是真实环境 gold。Decoupling 单独使用反而退步，加入 grounding 与 criterion 后的局部改善不能唯一归因于“盲描述消除了 confirmation bias”；表格与正文所报增量又不一致，只保可核的条件趋势。整轨迹描述读取后续画面、降采样后插值也不是每步独立测量，不能直接授 causal 在线 sensor 或状态势函数的保策略保证。有限实机与离线排序、共享视频的指令改写及多次尝试累计成功属于不同人口，不能合成单次成功率或普遍控制增益；描述错误、细几何无法言表和 API 延迟仍会传到 reward。全部实体/描述/判分调用、训练、尝试与独立物理结果验收均计费，接口或闭环不稳时保原 progress/稀疏真实成功、离线回放与独立 controller，不让更流畅叙述或自生 rubric 获得动作许可。<!-- source-family:SF-2026-ARXIV-2611-03622 -->

若希望在一个新 episode 内调整已有 VLA，而不是增加独立 RL head，另一条分支让学得的 progress sensor 直接成为 LoRA 更新的 reward consumer：每步用进度差 `r_t=p_t-p_{t-1}`，在所给 value-free 配置中以 `A_t=r_t` 进入 clipped policy 更新，而非估计长程价值。[有限 test-time adaptation](https://arxiv.org/html/2601.06748v1#S3)因此改变的是部署期间哪些参数收到何种反馈；sensor 的进度不是环境成功真值，ratio clipping 也不保证保留原 SFT prior 或物理安全。遮挡、阶段错认与非单调进度会奖励错误动作；有限模拟及九项真实任务不支持所有任务增益。进度模型前向、episode 内更新、间隔/步数搜索和策略重置均付费，LoRA 状态少不等控制闭环免费；proxy 或闭环回归时应停止适应，保留静态 policy、独立 controller 与人工接管。<!-- source-family:SF-2026-ARXIV-2601-06748 -->

部署时的适应也可以不更新VLA或另训练RL head：在已有可工作的低层controller之上，[一个受限参数搜索分支](https://arxiv.org/html/2504.20459v1)让语言模型提出少量attenuation参数，以逐维缩放既有速度输出；执行轨迹与任务目标再进入下一轮context，供总结、分析和合成新候选。改变的是controller调制参数，不是直接生成每个控制周期的动作、反向更新模型权重或已识别真实动力学。坐标轴、范围、控制器身份与反馈人口须一起绑定，模型建议仍需独立物理约束/执行验收；检索旧参数和提出新参数也不能混成同一成功率。小量局部真机轨迹、优化函数或模拟改善不保证任意初态安全、单调改进或同预算胜过梯度法，更多历史、模型调用、真实试验/reset和回归均计费。搜索不稳定、参数超界或闭环质量退化时，保留已验证固定controller/旧参数、缩短试验并人工接管，不把自然语言解释当作执行授权。
<!-- source-family:SF-2025-ARXIV-2504-20459 -->

昂贵的视觉进度信号也可以只负责训练初始化，而不持续进入在线reward。当 reward 取 running maximum 的增量时，一次虚假的高峰会抬高历史上界，使后续真实进步长期得不到增量；一个有限分支在完成 rollout 后，用排除当前点的邻窗median抑制孤立峰，再以平滑进度形成 value warm-up 标签。窗口包含未来 observation，因此它是离线轨迹处理，不是运行时 causal progress sensor；初始化之后停止查询VLM，PPO再用稀疏任务成功与policy self-certainty继续训练。<!-- source-family:SF-2026-ARXIV-2604-00055 -->

self-certainty 的 uniform-to-policy KL 只奖励模型分布变得确定，不认证动作正确或世界模型可信，权重过大会遗忘或坍缩。SPOC/CHORES的有限模拟与阶段对照支持“修正peak污染、分开昂贵初始化和后续reward”的分工，Fetch/RoomVisit仍有低于其它方法的切片，不能宣称所有任务更强或已获现实控制安全。VLM轨迹、滤波、200K warm-up和后续20M/50M训练均计费；窗口与阶段独立因果、完整VLM省费也未证明。进度不可信、certainty代理失配或闭环回归时，保留稀疏真实成功、原value学习与已验policy/controller，不让低训练成本替代动作验收。<!-- source-family:SF-2026-ARXIV-2604-00055 -->

若人工纠正针对flow生成的action chunk，还可以只更新冻结action head的低秩vector-field分支：保存原始噪声、base rollout、人类相对位姿纠正与mask，以同一初始噪声重新积分到纠正endpoint，并用未纠正成功rollouts约束漂移。这里的gate判断整个预测horizon内是否出现过纠正，不是每个action token的局部许可；一次纠正可能激活整段分支，controller仍持有执行权。[有限真机对照](https://arxiv.org/html/2602.22056v1)里gate与成功rollout有助于ID表现，但anchor在部分OOD反而压制适应，重训分支也可能更好；小量任务与trial不能认证局部性或安全。原文`H=-a(1-a)`在最小化时偏向中间值，不能采用其“鼓励二值决策”的解释；有限BCE/gate结果与这项记法争议分开。低秩训练状态少不等零成本，人工干预、重复积分、gate和anchor数据都须分账；域漂移、chunk干扰或闭环回归时，保留直接BC、更广重训、原policy与人工接管。<!-- source-family:SF-2026-ARXIV-2602-22056 -->

混合人类干预和历史 policy 的 replay 还要区别“记录过什么”与“当前 action 值多少”。沿旧轨迹累加 Monte-Carlo return，会把后续行为 policy 或人工纠正的效果一起归给先前动作；一个受限分支按实际执行的 action chunk 累加真实 reward，再从该 chunk 的 next observation 采样 current-policy chunk，以 critic bootstrap 继续估值。[ALOE 的 exact-v1 接口](https://arxiv.org/html/2602.12691v1)改变的是 suffix 的估值责任，不使 replay 变成纯 on-policy，也不认证 critic 在未支持状态无偏；真正 termination 必须截断 bootstrap。共享 backbone 的 min-Q ensemble 不是校准置信下界，clipped exponential weight 加 flow-MSE 也不能继承未裁剪 log-density 推导的精确 KL 最优性。新增当前 chunk、critic/target 更新、人类干预和训练预算应分账；固定成功样本数不等相同交互成本，受限三任务的 head/ensemble 与 warm-up 差异不支持单机制普效。支持不足、价值失准或闭环回归时，保留直接 BC、fresh rollout/Monte-Carlo、固定 reference 与独立 controller，不让估值代理越过真实动作验收。<!-- source-family:SF-2026-ARXIV-2602-12691 -->

在线修正还可能同时改变 policy 与它依赖的动态估计。一条受限分支先用随机动作收集真实 transition，以当前后继状态和已执行动作预测前驱；完成有限 warm-up 后，让动作采样的 flow 网络与前驱预测网络共享 replay、按各自目标继续训练。前驱模型更新会改变 flow 网络的 inflow 估计，因而共享数据不是两个固定目标的独立训练，更不是已验证的可逆动力学。应保留 transition 的环境/故障版本、真实前驱与生成前驱、两网络 revision 和更新顺序；旧 replay 是旧动力学下的观察，不能在故障后被静默认证为当前 transition。<!-- source-family:SF-2026-ARXIV-2603-17301 -->

[有限故障适应对照](https://arxiv.org/html/2603.17301v1)转移原参数与 replay 后继续交互训练，支持这条共训分支，不授零样本恢复、流守恒或真实控制安全。较高末期 reward 同时伴随更慢的样本稳定和早期高方差，warm-up、候选动作求值、双网络与缓存都增加费用；平均 evaluation episodes 不能替独立训练或危险探索验收。前驱多解、估计失真、旧数据污染或预算不足时，应停止在线共训，保留已验收的固定模型、fresh transition 与保守 controller/人工接管，不由两个网络共同改善训练分数批准执行。

人工干预也不必被当作每个state的唯一最优动作。另一条训练分支仅从intervention buffer拟合Gaussian行为policy，以它在当前state的dispersion调节模仿容忍度，再由statewise乘子约束actor偏离；行为更分散时允许更大偏离，critic与真实reward仍负责估计任务回报。这里学到的是人类行为的分布proxy，不是动作正确性或安全概率：policy-only访问的state没有真实human样本，拟合外推和operator SOP会改变该约束的含义，必须保留干预者、状态支持域与reward校正身份。<!-- source-family:SF-2026-ARXIV-2512-24288 -->

容忍度还必须绑定实际量纲与训练版本，不能把均值距离、平方距离、平均标准差和方差写成同一KL边界。SiLRI的有限实验支持将dispersion用于模仿约束，但正文目标与实现式的距离/尺度不同，附录从state-specific KL界推出uniform κ的步骤也不能直接授权；这里只采用可回归的训练分支，不采用统一KL保证、已求得saddle或物理安全结论。额外human intervention、行为拟合、actor–critic/乘子更新和reward校正都有成本，critic在支持不足处也可能给错误探索方向。任务/人群改变、干预噪声过大或约束未校准时，保留直接BC、固定reference约束、保守controller与人工接管，再分别验收无干预成功、扰动回归和真实闭环。

状态相关约束的训练还要分开函数更新与网络参数更新：直接对乘子网络作ascent，并不等于每个state沿违例量更新。另一条分支先消去非负slack，让actor支付截断违例的线性与二次罚项；再固定旧乘子和新policy的违例估计，构造投影后的非负dual目标，用监督回归拟合该函数，而非把一次参数步当精确dual步。[ALaM的必要边界](https://arxiv.org/html/2605.00667v1)中，神经拟合、critic误差与延迟更新仍在，精确凸函数空间的收敛不能搬成非凸SAC全state可行，罚因子上限也不是安全shield。双critic、dual回归、动作采样与真实交互均付费；状态支持、代价校准或闭环回归不足时，保留固定约束、原actor训练与独立controller/停机接管，不以低平均cost批准执行。<!-- source-family:SF-2026-ARXIV-2605-00667 -->

#### 改变策略路由，还是改变它见到的训练样本

若不同操作 phase 需要不同 RL specialist，控制切换还必须有自己的执行边界：由当前及过去观测的 causal selector 提出 phase，经连续确认的 stabilizer 决定是否换 owner；这里的 dwell 是连续决策次数，不是 wall-clock 保证。换 owner 时，未执行的 action chunk suffix 应作废，由同一当前 observation 重新取得 reference/specialist proposal；replay 只收实际执行的动作与环境反馈，不能把旧 owner 尚未提交的 suffix 当训练事实。

[RouteRLT 的受限对照](https://arxiv.org/html/2609.26467v1)支持这条 phase/commit 分支；privileged phase label 只在训练使用，小量 held-out 仿真与真机 operator alignment 不能证明开放环境安全或通用切换 SLO。分类漂移、过频切换、chunk 重算与额外训练都有成本，独立安全 controller 仍保留 veto。当前 phase 不可信、观测陈旧或专用策略未验收时，刷新观测并回退固定 generalist/reference、已核 controller 或人工接管，不让高置信 phase 自授执行权限。<!-- source-family:SF-2026-ARXIV-2609-26467 -->

若部署的主要压力是维护多个阶段专才和切换路径，也可以把专才留在训练期，而非长期保留执行接管：在带阶段标签的同一观察上，请对应专才给出多个动作候选，以其critic的组内相对值加权flow-matching目标；先在专才辅助轨迹上初始化，再让学生独立行动，对学生真正访问的state补同类监督。专才此时提供标签，不在这一步夺取控制，部署只留修复后的VLA。[REPAIR的有限对照](https://arxiv.org/html/2611.02777v1#S4)支持候选目标与learner-state覆盖的分工；但组内高Q不等真实高价值，冻结critic在新state上仍可误导，因此该分支在on-policy阶段更新critic，而不是声称全程固定监督即可稳定。阶段标签、真机交互和原任务回放仍是训练条件，successful-only的jerk也不能替全部风险；专才/critic训练、全部候选与rollout/reset、人工干预和新旧任务回归均付费。支持、值排序或净收益失配时，保直接模仿、已验阶段专才/selector与独立controller，必要时人工接管，不由去掉部署辅助网络或有限30/30成功批准物理安全与零额外训练。<!-- source-family:SF-2026-ARXIV-2611-02777 -->

人工纠正还可以先改变数据采集位置，而不是直接更新真实在线策略。在 action-conditioned world model 的闭环模拟里，policy 到达失败风险状态时，由人提供短纠正动作，再把控制交还 policy；缓存失败前的模拟中间状态，可以从同一位置回滚并生成多条纠正分支。这将稀缺的机器人 reset 与人工在场时间换成模型状态复用，但缓存的是预测分支，绝不是可回滚的真实环境。训练样本应保留分支起点、动作、生成器与纠正者身份，不能把模拟成功复制成发生过的物理事实。<!-- source-family:SF-2026-ARXIV-2604-21741 -->

纠正片段与真实示教合并 post-training 后，仍须回到真实机器人验收。失败或边缘状态覆盖改善局部校准，并不由有限相关系数保证所有失控状态可信；多条分支也可能共享生成器偏差。world-model 训练、人工筛选和数据发布有额外成本，所测结果没有独立隔离 rollback 的因果收益。超出校准工作区、接触状态失真或预算不足时，保留真实机器人短纠正、保守控制与人工接管；低层 safety 和环境真值职责不移交给 human-in-model 接口。<!-- source-family:SF-2026-ARXIV-2604-21741 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2604-13733:start -->
另一条训练侧分支不改写 VLA 的动作接口，而是稀疏查询它的短窗 action delta，把方向作为 PPO 的辅助 loss，由环境实际执行 PPO proposal。辅助方向、环境 reward 与真正执行动作是三种对象；近零方向跳过，gripper 不受该方向正则约束。随着训练进展减弱查询与正则、最终移除 teacher，可以将语义 prior 留在训练期，部署只保留 state-based PPO，而不是让 teacher 永久接管控制。

这种分工增加训练查询、状态估计与方向偏置，也依赖何时停止辅助。VLAJS exact-v1 的 reward 水平与 reward-gain 阈值口径不一，不能直接采用成通用数值控制器；有限仿真中普通 PPO 也有反胜，真机每项20次不证明物理安全或全面优于 teacher。持续辅助、直接 PPO 或人工控制在相应条件下仍合理，低层 safety 保留 veto。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-13733:end -->

辅助者还可以直接改变训练时的动力学，而不只为主policy增加一个模仿方向。[一条受限模拟训练分支](https://arxiv.org/html/2506.23125v1)另训读取特权状态的policy，在机身施加有界力与力矩；主policy仍用部署可得的本体感知和历史控制关节，随后逐步缩小辅助范围，并随机关闭部分辅助分量以暴露依赖。这不是新增一个现实中必有的执行器，也不由训练回报变高证明原无辅助transition下已学会技能；低辅助量、彻底关闭辅助与真实闭环成功须分别验收。课程的用力/习得判据、量纲、mask和状态支持必须明确，原边界更新不应被照抄为保证有限步撤援的控制器。额外assistant、critic/历史估计、模拟互动、调参和迁移回归都付费；同一seed与主网络不等整套预算相同，有限行走/舞蹈展示也不认证未经真机测试的高动态动作。撤援后退化、模拟动力学或本体支持失配时，保留原无辅助训练、可信示教与保守controller/接管，不让特权辅助的成功代替部署能力或物理安全。
<!-- source-family:SF-2025-ARXIV-2506-23125 -->

稀疏 terminal reward 下，固定 PPO 预算可能始终没有观测到部分任务的成功样本；继续同样探索不必然形成可用的更新差异。一条不同于在线 teacher action-delta 正则的分支，先由读取 privileged simulator state 的 scripted executor、grasp model 与 LLM tuner 生成目标任务轨迹，只将 success checker 通过的示范用于 SFT，再以相同 PPO recipe 及环境交互预算细化这个初始化。Teacher 产生训练数据，student 只从相机、proprioception 与 instruction 提出动作，模拟环境决定 training outcome，真实 controller 仍拥有执行权。这里改变的是进入 RL 前的经验成功覆盖，不是取消探索、把没有观测成功证明为真实成功概率零，或把示范成功直接复制成 student 能力。

这种覆盖来自额外 ground-truth pose/depth/segmentation、LLM 失败后调参、轨迹筛选与 SFT；fixed PPO compute 不是整个 pipeline 等预算。SynthDemo-RL 的 57 个 perturbed LIBERO-PRO 任务中，直接 PPO 在所给预算下救回原先未观察成功的 27 项中的 10 项，synthetic SFT 则三 seed 都取得每任务至少一次成功；coverage 仍随 50 次 trial 和成功次数门槛变化，初始化覆盖与最终收益的相关性没有隔离难度与整套介入。SFT 会降低部分原已解任务，RoboTwin 的 place_cup 又未获 RL 增益；人化 teacher 运动并未消除 SFT gap。Teacher synthesis 和 PPO 都依赖目标仿真，真实 closed-loop 初试失败后，四条件各 20 次 open-loop 只证明匹配初态的轨迹可执行，不证明闭环迁移或安全。无可靠仿真/成功支持时保留人工示教、离线数据或保守策略，并分别验收数据成本、target coverage、训练回归与真实闭环。 [必要机制与反证](https://arxiv.org/html/2609.21650v1)。<!-- source-family:SF-2026-ARXIV-2609-21650 -->

若 VLA 已能以可计算 likelihood 的离散 action tokens 采样，闭环训练还可以对同一任务采多条真实模拟轨迹，以终局 outcome 的组内差异更新整条动作策略，而不另训练 critic；相同任务/初态、policy revision、实际执行的 chunk 与 reward 身份仍须绑定，终局成功不提供每一步的独立因果信用。全成功或全失败组没有这种相对信号，剔除它们又改变训练人口，必须记录被跳过的任务、重采与停止预算。[SimpleVLA-RL 的有限对照](https://arxiv.org/html/2509.09674v1)保留了零成功先验仍零成功的反侧，不证明动态过滤能从任意初始化自动启动；categorical head、输入视图与重新 SFT 的改变也不能算同一原 checkpoint 的免费升级。示教、全部渲染/失败 rollout、组过滤和完整参数训练均付费，binary success 还可能奖励不安全的捷径。初始支持不足、组内无差异或真实闭环质量失配时，保留可信示教/直接 BC、原策略和独立 controller，不由模拟成功、少量示教或新轨迹标签批准真机安全。
<!-- source-family:SF-2025-ARXIV-2509-09674 -->

失败轨迹也可以先取得相对训练载荷，而不为每个任务另写阶段reward：在已有成功支持的任务内，用同一视频encoder读取当前policy的成功与失败rollout，将成功表示聚类成reference，再由失败轨迹到最近参考的距离形成受限分数、交给trajectory-level更新。[SRPO首版的参考集接口](https://arxiv.org/html/2511.15605v1#S3)把reference从固定外部示范换成policy自身已实现的成功；这里消费的是终态判据、视频表示和同任务参考人口，不是从零成功中自动发现真实进度，也不是世界模型向环境下发动作。Encoder/预处理、任务与policy版本、reference选择/聚类和距离变换须共同保存；batch组成或reference改变也会改变同一失败的分数，不能当作与policy无关的固定势函数或保最优策略的shaping证明。

原首版的距离方向、具体归一和KL打印式不足以照抄为完整训练recipe；当前公开实现虽可见反向距离映射、无成功时零分及终端动作位置消费，却采用另一归一/上限，不能回填历史实验。轨迹分数同样不提供每个动作的独立因果信用；对刻意挑选单调成功视频的时间相关或成功/失败分离，不认证回退、遮挡和新策略下的真实进度。One-demo SFT与预训练视频encoder仍是外部监督/费用，优化步更少也不等全部rollout/编码/聚类/更新更便宜。参考为空、表示无效、距离退化或物理结果回归时，停止该shaping或按已核协议重采/退出，保可信终局reward、示教/直接BC、原policy与独立controller，不让较高latent进度或有限模拟成功批准真实执行安全。

<!-- source-family:SF-2025-ARXIV-2511-15605 -->

只有终态成功信号时，还可离线让 VLM 对示教视频作有序 stage 伪分段，再训练 stage discriminator 与 within-stage 时间 progress，线上将离散阶段和细进度组成 reward，而不持续调用 VLM 判每一步。[有限视频奖励对照](https://arxiv.org/html/2606.31377v1)把 VLM 标为弱监督，坏 JSON/边界需重询，online LSTM/视觉 rewarder 的 OOD 距离或 grasp 预测不是物理验证；分层 reward 幅度也不保任意轨迹单调或最优 policy 不变，终态 success 仍来自环境。14仿真任务四 seed/每 task 30 expert 的 PPO 对照，PickCube 低 hand-dense；实机10 train/5成功 test 视频只验 reward 曲线，physical RL 仍未来。只适基本固定阶段顺序；VLM 标注/negative rollouts、rewarder/OOD/检索、PPO 和真实反馈全部计费。顺序、标签或新域失配时，保留终局 reward、可信示范/显式 controller 与独立执行 gate，不以 progress 曲线批准机器人安全。<!-- source-family:SF-2026-ARXIV-2606-31377 -->

#### 何时可以用预测补充真正在场的反馈

离散action token有直接可算的采样概率，flow动作则不能把确定性ODE的最终输出直接交给同一policy-ratio接口。一条替代分支在去噪过程中加入可计概率的Gaussian转移：可以以整条随机去噪路径构造联合训练量，也可以把固定observation下的去噪state嵌入environment MDP，完成action chunk并实际交互后才取得环境reward。后者显式保留environment time与denoising time；为减少更新成本，可只随机选一步作SDE transition，其余ODE步骤作为wrapper。它改变训练中的随机决策接口，不让path likelihood自动变成最终action的边际概率。

[pi_RL的受限模拟对照](https://arxiv.org/html/2510.25889v1#S4)同时暴露探索和执行的差额：噪声太低可放大梯度，太高会破坏初始动作，增加去噪步数或action chunk也不单调改善更新；训练随机rollout与部署确定采样须分别回归。这里只保留经验训练接口；原文time/score约定与依赖policy参数的ODE wrapper尚未闭合，不据此授action-law等价或无偏PPO梯度。连续时间的ODE–SDE关系不认证任意少步离散实现或只随机一步的完整action-law等价，较长chunk还会减少观测/信用刷新。作者LIBERO/ManiSkill中的局部成功与VLM冻结配置不证明语义OOD、实机或物理安全；全部SFT、噪声/critic、模拟失败互动、去噪与learner更新均付费。初始化、数值、信用或控制deadline不合时，保留可信示教/BC、较短chunk、已核采样器与独立controller，不由可算Gaussian转移批准真实动作。<!-- source-family:SF-2025-ARXIV-2510-25889 -->

若可信环境交互昂贵，训练reward也可以先来自冻结的动作条件预测器，而不只等待模拟器终局成功：让同一起点的候选动作与示教动作各经同一world model生成未来，再按图像重建/感知距离给候选相对反馈。[VLA-RFT的有限分支](https://arxiv.org/html/2510.00406v1#S4.SS4)把示教相似度搬到共同生成空间，可能减少两侧表观差异，却不保证共享模型偏差抵消；两条错误预测也能互相接近，低距离不认证接触、任务完成或真实安全。应绑定初态/动作时钟、expert来源、world-model/codec版本、reference生成规则和reward尺度，独立检查真实环境结果；可算去噪路径density也不能直接当action边际概率，未闭目标不照抄为通用更新recipe。Expert采集、双模型预训、每组候选与参考生成、全部动作去噪/更新和闭环回归都付费，少量新增RFT steps不等总训练便宜。预测或示教支持不足、proxy被利用或净质量退步时，保留真实示教/直接BC、可信模拟任务reward与原policy/controller，必要时停机或人工接管，不让模型内相似度取得物理提交权。<!-- source-family:SF-2025-ARXIV-2510-00406 -->

预测参考不必总由示教动作再生成一次，也可以直接用示教的真实目标观察约束候选后果。[NORA-1.5的受限分支](https://arxiv.org/html/2511.14659v1#S3.SS2)在同一观察/指令下采样action chunks，让动作条件预测器给出chunk末端的视觉embedding，以其到示教最终goal或对应t+N subgoal表示的负L1作为代理奖励；另以动作到示范chunk的负L1作GTA，可按Rg+0.5Ra组合。前者允许不同动作指向相似目标，却可能忽略避障等中间约束；后者提供动作锚点，却会压制不同但合法的成功轨迹，组合不自动消除两种偏差。

这些分数只生产给定状态的winner/loser偏好，不是新的真实环境结果：在目标本体SFT之后，FM action expert用胜负与固定reference的velocity-loss差额作偏好更新，FAST动作token另走普通DPO。应共同保存观察/指令、候选与示范时间坐标、真实goal/subgoal来源、world-model/encoder与reward版本及配对/更新身份；原Dgoal/Dact指向Eq7/8与后续6/7/8的映射未唯一闭合，不补精确标签recipe，也不把FM surrogate称可求的action边际likelihood。架构增加expert与reward后训练须分开对照，不能把NORA-1.5相对旧NORA的所有收益归DPO。

有限同架构对照中，纯endgoal奖励在MoveNear可弱于SFT，GTA/组合也有任务反退；真机FAST的平均success改善仍伴某些任务干扰抓取增加，不能由embedding接近、局部动作平滑或总体均分取得物理安全。WM拟合、目标本体示范、全部候选/偏好制备与FM/FAST各路径训练、真实执行/失败和独立动作成功/路径/旧能力回归都计费，较少action chunks不是完整E2E净速。目标或示范支持、预测误差与实际质量费用不合时，保原SFT/可信示教、已验较弱reward和受控真实验证/人工接管；controller与真实反馈继续拥有stop/接触权限。<!-- source-family:SF-2025-ARXIV-2511-14659 -->

想象也可以直接生产策略更新所需的交互，而不只给一组候选作相对评分：从真实初态开始，让 VLA 提出 action chunk，动作条件 world model 生成后续画面供原视觉接口继续读取，再以独立训练的成功 proxy 给整条轨迹分组打分、更新策略。[受限像素接口分支](https://arxiv.org/html/2511.09515v1#S3)保留的是 VLA 的图像消费者，不是说 diffusion 内部不再使用 latent。预测器还须用当前策略的真实成功/失败 rollout 对齐行为支持，只有后续想象优化阶段不逐轮真实交互；这不能叫全生命周期零真机数据。成功阈值、同奖组过滤及较高分类 F1 都不认证 imagined reward 的真实因果或免 hacking，接触卡住仍会预测失败。全部示教/行为对齐、视频与奖励模型训练、生成轨迹、组更新和独立真实回归均计费，等真实 rollout 数不等总预算；支持漂移、接触或闭环质量不合时，保可信示教、较短预测窗、真实任务反馈与独立 controller，不让生成成功画面批准物理完成。
<!-- source-family:SF-2025-ARXIV-2511-09515 -->

想象评分也可以先选择行为克隆的数据，而不直接充当在线policy的reward。对同一起点的Source与备选动作，离线保存各自实际执行记录，再用同一初态和动作生成imagined video；以matched execution的进展、目标、操作质量及安全/稳定proxy训练reward，冻结它后另学“高预测分、低执行效用且差额较大”的mismatch auditor。选择时先固定最高预测效用的candidate，只有相对Source的预测优势与audit门都通过才替换，否则直接保Source、不递补次优；BC消费被选中的真实observation–action pairs，而不是生成视频里的伪动作。[TIF的受限对照](https://arxiv.org/html/2611.04873v1)支持这份离线选择接口，部署动作生成不需运行world model或auditor。

Mismatch不是“比Source差”的同义词，risk score也不是真实安全概率。固定替换数的比较支持audit带来额外排序信息，但默认门下仍有过半替换的执行utility低于Source，有限下游平均收益也伴Goal任务反退；换一个训练目标还可能减少Worse数量，却不取得最高utility或最终成功率。应分报mismatch判别、全state含fallback的效用、替换人口与完整policy任务，不能拼接默认门和固定数量控制的不同集合。所有候选真实执行/reset、imagined生成、标签/reward/auditor与BC及独立回归均付费，同trajectory数/更新不等全费匹配；实机记录视频的选择实验不证明想象能预先拦截碰撞。模型或候选分布改变时重核执行校准，支持不足或净质量失败时保真实Source/经核示教和较窄更新，动作仍由独立controller与真实反馈验收。<!-- source-family:SF-2026-ARXIV-2611-04873 -->

终局信用之外，critic-based 后训练还可用有噪声的原子阶段标签限制 trace 传播：保留一步 TD residual 与后继 value bootstrap，只在语义阶段边界，根据事后完成标签衰减失败后缀向前传播的 GAE 权重，并让 value target 与该 advantage 一致。[AtomicRL 的受限实现](https://arxiv.org/html/2610.30097v1#S3)不是把阶段边界当 environment done，也不证明已分离每步真实因果；错阶段或完成标签会把信用分给错误前缀。按熟练度重采任务、调探索与额外过程 reward 又改变训练人口/目标，不能全算 trace gate 的收益。标注/阶段模型、全部失败互动、critic 与策略训练均付费；边界或净收益不可靠时保普通 PPO/原奖励、可信示教和独立 controller，不让训练中的阶段完成批准真实继续执行。<!-- source-family:SF-2026-ARXIV-2610-30097 -->

动作 token 已有可读 logits 时，还可把 rollout 的 advantage 变成局部 teacher 分布，而不要求 VLA 把额外文字提示翻译成精细控制。[一条受限在线适配分支](https://arxiv.org/html/2606.25800v1#S4)先将冻结 PPO critic 的 advantage 匹配到当前 critic 的 batch 尺度，仅在校准后符号一致时混合，再中心化、限幅，对各已采动作 token 的 logit 作带正负号的偏移，以 teacher-to-student KL 训练原 policy。符号一致只是两份估计的门，后续中心化还可能改变扰动方向；它不认证真实优势，局部逐 token 的 KL-proximal 解也不等联合 action 最优或环境 return 保证。改进界还需要新 policy 访问状态上的 advantage 对齐与蒸馏误差条件，沿旧采样 prefix 的有限 loss 不自动满足这些假设；目标的停止梯度等未闭细节不补成部署配方。有限仿真中，文字特权提示失败仅暴露该接口的局部边界，不能推成语言指导普遍无用；共用 warm-up 和环境步数也没有抹去 reference critic 制备、额外 token 蒸馏与训练墙钟代价。应分验 critic/尺度、teacher 目标、原任务与每种 shift，计入全部制备、交互和更新；critic 陈旧、动作支持或净收益不合时，保留原 PPO、可信示教与独立 controller/接管，不由较低 KL 或模拟成功批准真实机器人安全。
<!-- source-family:SF-2026-ARXIV-2606-25800 -->

### Online Correction 可以把 Counterfactual Proxy 与真实 Residual 分开

假设驾驶策略在路口提出“刹车”和“转弯”两条轨迹，预测器能替两条都打分，车辆却只能走一条。只靠预测分，误判行人会让路就可能反复奖励抢行；只靠执行结果，未选的分支又拿不到同一起点的对照。要让两种信号可比，先固定起点：从闭环实际访问的状态出发，对整组候选做有限时域预测，按组内均值与标准差换成相对分，再依策略给每条轨迹的概率加权。只有选中并交给控制器的那条，才从随后的碰撞、违章等事件取得额外的纠正信号。

这里的“真实”指相对反事实候选而言**确实执行过**。[驾驶对照 §§3.2–4.3](https://arxiv.org/html/2605.04470v1)用的是 CARLA 仿真闭环；事件只近似补上代理评分漏掉的部分，不是逐候选测出了真实优势与预测之差。固定自蒸馏与代理目标，再加纠正项时，表 2 的成功率从 48.18% 到 50.45%；表 3 换到 Longest6 v2，整套方法相对预训练的成功率增量却是零。既不能把场景内改善外推为道路安全，也不能据此认定任意 VLA 都值得在线更新。

因此要分别记录预测评分器、闭环事件判据与部署策略的版本。移动平均教师能限制策略突变，也可能保留旧错误；额外候选计算、闭环采集、稀有事件方差和评测程序变更都影响收益。反馈不足、仿真与道路失配或无法独立隔离探索风险时，保留离线数据、保守策略与人工接管。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-04470 -->

上述 residual 校正仍要更新策略。若部署不允许在线改权重，修正可以转到另一条轴：冻结原 policy，只改变本次候选动作的提出、评分与选择。这样避免了参数漂移，却把额外计算和估值失准带进每次决策；两者可以比较或组合，不能把推理搜索误称为同一种在线学习。

连续动作的局部改进也可以只发生在部署候选上，而不更新原policy：先取既有策略的动作，再沿另训critic的动作梯度提出若干候选，连同初始动作一起选估值最高者。[Action Gradient的受限离线控制](https://arxiv.org/html/2510.05285v1#S3)因此把policy训练与推理搜索拆开；含初始候选只保证所选critic数值不低，不保证真实return、原行为或物理安全不退。离线数据拟合的Q在新动作上仍可误导，动作范围/裁剪、步数、步长和实际历史写回必须共同绑定，不能把未闭伪码补成完整优化器recipe。原对照有环境反退，也未普遍胜过policy-gradient或advantage-weighted更新，不直接授VLA和离散token迁移。全部critic训练/驻留、每步多次前反向、候选与环境episode选参均计费；支持、估值、动作域或净收益失配时，保留原policy、较小搜索预算与独立controller，不让estimated-Q上升取得执行许可。

<!-- source-family:SF-2025-ARXIV-2510-05285 -->

候选选择也可以不另训外部critic，而在同一VLA的action prefix上比较完整条件与删去语言/本体状态条件的分布，聚合masked reference到conditional policy的反向KL，再据此选有限候选。[MG-Select的受限分支](https://arxiv.org/html/2510.05681v1#S3)提供的是条件敏感性proxy，不是该候选token的似然、最大熵reference或成功概率；mask后仍见视觉与prefix，高KL也可能只是conditional压低reference支持。Reference温度、codec/选token范围、sum或平均与候选数共同定义选择器，更多候选或读全部token仍可反退。若另用joint dropout重训policy，须与plain免外部verifier分开，不称整套training-free。所有候选/双条件前向、KV分支/同步、校准搜索、可选重训与外部成功/控制延迟回归均付费；无真实验证标签不等无安全责任。质量、时延或支持失配时，保原单候选policy、独立controller与人工接管，不让内部KL或局部成功率批准物理动作、碰撞安全和净速。

<!-- source-family:SF-2025-ARXIV-2510-05681 -->

不更新原policy时，搜索还可从固定候选排序走向“选择后再变异”：让MLLM根据视觉、指令与关键点生成黑盒reward code，先从原diffusion VLA采动作，按reward的softmax权重重采elite，再给elite部分加噪、交原noise-conditioned action head去噪产生新候选，迭代后选最高分执行；真实执行后的critic读取前后context、已执行动作和先前推理，可改reward再搜索。[一条受限进化steering分支](https://arxiv.org/html/2511.14178v1#S3)改变的是proposal生成与反馈消费者，而不只是rerank，且要求原head能接收所需noised action与noise level，不能直接套到任意VLA。候选/elite、action chunk与坐标、noised state、scheduler/时间步、reward与critic上下文须共同绑定；原文字n步与公式alpha_N/抽象policy接口未唯一闭合，不擅改符号拼出精确实跑sampler，也不从原head去噪推出所有候选仍在原manifold或保某个exact tilted law。

生成reward、critic判完成与controller准许执行是三种权限：代码sandbox/资源上限、碰撞检查和独立safe-stop未由这条组合自动提供。v1直到完成的描述不自带有限重试；后版才明确Nmax重试/失败分支，不能倒写旧设计已有相同控制或认证其数值上界与效果。所测双臂六任务、有限ID/OOD与另四Franka任务支持局部组合选择，20trials与表MSR人口、±统计单元未完整绑定，SOA也不是物理可行真值；未配平32初始候选×10进化轮、MLLM与去噪总预算，不能把收益唯一归变异/critic或称等同任意50demo微调。全部DINO/SAM、MLLM代码/critic、候选重采/部分噪声与多次去噪、失败重试/reset、真实执行和控制回归均付费；完整硬件/precision、动作时钟与chunk、实际denoise步/噪声schedule和全墙时未披保未核。奖励、输入/采样绑定或deadline不合时，停止扩搜索，保原policy/单候选或有界固定池选择、短horizon重观测与独立controller/人工接管，不由代码可运行、critic true或较高成功均值批准物理安全、限时收敛和净速。<!-- source-family:SF-2025-ARXIV-2511-14178 -->

### BC Baseline Q 与 RL Q 必须由逐状态 Gate 仲裁

示教充分时，行为克隆（BC）给出了一个可用起点。可惜“在此状态常做”不等于“在此状态做完后回报高”：顺畅接近与已经卡住时都可能只剩一种常见动作。直接交给新学的 critic 比较，初期的误判又会消耗真机探索预算。

一个[逐状态比较的方案，式 (5)–(7)、(10)](https://arxiv.org/html/2605.05172v1)假定示教近似服从温度为 α 的 Boltzmann 分布。取对数后，动作的相对价值由 α 乘对数似然给出，还缺每个状态自己的基准。让同状态下按 BC 采样的平均 Q 回到状态价值 V，就得到 `Q̂_BC = V_BC + α(log π_BC + H_BC)`：熵 H 正好抵消对数似然的期望。V 要用 BC 在当前环境跑出的折扣回报来估，不能凭动作频率补出来。

把这份估计冻结作参照，再用它初始化可更新的 RL critic。两边各抽一个动作、各用自己的 Q 打分；BC 分数严格更大时选 BC，否则选 RL。假设两边都报 0.6，按此规则会选 RL，哪怕新估计方差很大。这个 gate 比的是点估计，没有检查置信下界，也不替控制器签发安全许可。两边估值尺度错开，就可能放大探索偏差和物理磨损。

同文 §IV-G 的三项真机任务使用人工奖励、终止与复位，报告限定时间内的最佳 checkpoint，另有 BC 正则共同约束早期动作。它支持在所测任务上减少盲目探索的做法，不能把安全表现单归给 gate。若拿不到动作对数似然与熵（例如不直接提供二者的 diffusion/flow 策略），或估值失准，应保留 BC、离线 RL、人工接管或更窄的安全动作集。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05172 -->

从离线示教切换到新候选时，保留动作被抽到的机会与保留原轨迹是不同目标。[受限的后验混合分析](https://arxiv.org/html/2512.16911v1#S4)只在同一已给定的状态和时刻，给示教分布中有正概率的动作保留一定抽样机会（下界随所保留的示教分量及原动作概率而定）；它不保证策略会到达这些状态，也不认证该动作更好。有限数据的点估计可以漏掉原来仍有概率的选项，反过来，无分辨地扩大候选支持也会损预算或提高次优空间。应分别保存示教、抽样与候选选择身份、到达的状态以及真实结果；小样本近似和最优真值挑选的结果不能代部署。建模、样本、选择与完整回归付费，支持、收益或资格未验时保已校准的原政策与独立约束。<!-- source-family:SF-2025-ARXIV-2512-16911 -->

另一个启动分支先让sim特权状态RL训练出行为，再以成功模拟示范训练视觉BC；真实在线阶段同时保BC与新RL两份action proposal，用Q的Boltzmann选择执行，target从两者估值取max，并混合sim/real示范与在线replay。[SimLauncher的受限分支](https://arxiv.org/html/2507.04452v1#S3)把模拟支持、视觉迁移与真实价值更新分责，不把sim网络认作实机最优或让critic取得安全授权。应绑定digital twin/相机动力学、两policy/critic、成功筛选与混合人口，原critic平方/ensemble参数未齐不补完整TD recipe。固定对象/背景与首次达到100%时截比较，只支持局部启动取舍，更多sim示范并非等人类/总数据预算。重建标定、sim预训、成功过滤、全部真实rollout/人工reward/reset与回归都付费；sim、Q或接触支持失配时，保可信人示范BC、保守在线更新与独立controller/接管，不由较少真实分钟批准无人监督安全和普遍样本效率。

<!-- source-family:SF-2025-ARXIV-2507-04452 -->

价值参照还可先在训练期扩充已观察支持，再决定模仿哪份动作，而不直接让新 critic 接管部署。[受限离线到在线分支](https://arxiv.org/html/2606.26006v1#S3)先用示教作保守 Q 与 BC/Q 更新，再收集当前 policy 的真实 rollout 混合 warm-up；在线阶段分别保存 expert/成功轨迹与全部 policy 轨迹，对前者继续模仿，对后者先比较 buffered action 的 Q 与当前 K 候选的均值，仅在均值更高时改向候选中不低于该均值者作加权蒸馏，另保 Q 改进项。这里 warm-up 只增加已访问数据，不认证整个 policy support 上的价值校准；有限候选的目标 Q 不低于同批均值，也不保证拟合后的真实 return、旧能力或物理安全单调。Buffer 来源、成功判据、候选人口与更新时钟须分别保存，成功自产数据进入 replay 不因同源而成为 fresh on-policy。原文 margin/权重与网络接口披露未完全闭合，不据此补成统一 VLA recipe；组件消融亦有共同移除，不能把整套收益唯一归因 filtering。示教与 warm-up、所有 K 候选/Q 前向、双 buffer/critic、蒸馏和真实闭环回归均计费；支持、估值或净收益不合时，保留可信 BC、保守离线/原在线更新与独立 controller，不让估计 Q 或更少交互批准无人监督的安全探索。
<!-- source-family:SF-2026-ARXIV-2606-26006 -->

对连续flow动作作价值重加权时，还可以把权重移进噪声—动作配对，而不只给原随机配对的loss乘系数：以critic提出目标样本质量，给目标经验分布重新分配mass，再从相应倾斜的condition分布抽取源侧条件，通过带condition距离惩罚的OT配对训练flow。[OTQL的受限提案](https://arxiv.org/html/2607.06262v1#S3)由此共同改变目标人口与训练路径；只改目标mass却沿用原源侧condition人口，不能声称两侧条件边际仍相同。独立重采有限batch只近似边际，有限距离惩罚也不强制相同state配对，critic尖峰、权重截断和重复动作会改变支持与有效样本数，不授精确条件采样或单调真实回报。v1的熵印式、TD符号、baseline条件/归一和chunk bootstrap未闭，不能照抄完整更新recipe或用榜表认证算子；采用仅限这份加权边际与配对分责。Sinkhorn、critic训练、全部候选/积分、示教与真实重置回归都计费，少NFE不等全链同质量加速；配对资格、价值校准或控制deadline不足时，保原BC/flow、已验保守更新与独立controller/人工接管，不由高Q取得物理执行权。<!-- source-family:SF-2026-ARXIV-2607-06262 -->

模仿与RL还可在训练期互相提供候选参数，而不只在部署时由gate选动作：共享感知，保留两份actor，按周期比较各自proxy回报，以soft或hard方式把较好者的actor权重传给另一方。[受限协同训练分支](https://arxiv.org/html/2510.12560v1#S3)把学习路径、比较器与权重交接分开；proxy赢家不等真实环境更好，共享表示也让两路错误相关，不能把一次复制称独立纠错或行为无损。两actor/共享encoder、reward、比较人口/时钟和传递系数须共同保存，另验新旧任务；latent world-model提供的未来value仍是预测，读取提出的waypoint也不是看到真实未来。混合采样/完整logprob及计数归一未闭时不补无偏policy-gradient recipe，顺序训练或纯RL反退也不独证某一个交接规则。全部IL/RL预训、world-model/critic、双actorrollout、选择和独立真实回归均付费；proxy、表示或净质量失配时，保独立IL/已验RL、停止传递并回原policy/controller，不由同部署架构或更高模拟均分批准零额外训练和道路安全。

<!-- source-family:SF-2025-ARXIV-2510-12560 -->

模仿标签还可由在线实际试过的动作产生，而不由另一份actor参数直接传递：在相似初始scene内保留实测reward最高的动作，把它的离散位置/朝向标签用于该组状态，周期性以交叉熵重放，同时继续policy-gradient探索。[RM-RL的受限分支](https://arxiv.org/html/2510.15189v1)将环境测量、标签生成和两种更新分开；较高reward不是专家真值，初态相似也不证明动作可跨状态无损转移。固定目标pose、预规划放置轨迹与历史预训数据仍是额外权限，不能称无需参考或从零自学；标签覆盖陈旧时还可能固化过去赢家。Scene相似规则、reward/动作量化、采集时间和replay版本须共同保存，全部预训、试验重置、环境采集与训练均计费；支持、估值或控制质量失配时，保可信示教、原policy和独立controller，不由有限机器人任务的成功率批准任意操作或物理安全。

<!-- source-family:SF-2025-ARXIV-2510-15189 -->

历史成功也可提供同一configuration的时间参照，而不只留下高reward动作：把已见最快成功时间与当前elapsed time加入policy条件，以完成速度构造有界success bonus；保留少量fast-success轨迹，再按当前时间目标重标旧条件、reward与return，作辅助模仿和value监督。[受限时间自模仿分支](https://arxiv.org/html/2606.19752v1#S3)仍让PPO ratio只消费freshrollout，replay是另一份辅助目标，不因由自身采集就成为on-policy或保证原PPO无偏。时间参照只在相应reset/config支持内可比，不是全环境最短可行时间；成功人口中更快也须与失败率分开，首次成功以前的探索和慢而稳的安全偏好仍未解决。应保存config、成功判断/目标版本、原轨迹和重标身份，分别验速度、success及无辅助条件回归；轨迹选择与权重一起变时，不把全部改善唯一归速度权重。所有失败/重置、buffer、重标、额外replay/value更新与独立闭环验收均付费；目标陈旧、状态或净质量失配时，保普通PPO/固定目标、可信示教与独立controller，不由模拟更快完成批准物理安全或任意VLA迁移。 <!-- source-family:SF-2026-ARXIV-2606-19752 -->

当更新目标确实需要 action likelihood 时，替代分支可把完整 action chunk 写成可逆 normalizing flow：经支持域与坐标变换将 chunk 映到 base 分布，Jacobian determinant 给出该 policy 坐标下可求值的 density，再与 critic 价值和示范 likelihood 正则共同约束离线/在线更新。它解决的是可访问 likelihood 的接口，不意味着一般 diffusion/flow-matching policy 都有这项能力，也不自动满足前述 BC baseline 的 soft-optimality 或 Q gate 校准。改变 base 噪声尺度会改变采样律，精确 policy density 不能认证环境、安全动作或 critic；[受限 dexterous 对照](https://arxiv.org/html/2602.09580v1)仍有在线初退和任务退化，VLA 迁移只是 future work。可逆结构、action support、额外样本/Q 候选与训练均付费；support 或价值失配时保留直接 BC、离线保守 policy 与独立 controller，不因可算 density 批准物理探索。<!-- source-family:SF-2026-ARXIV-2602-09580 -->

不把实际执行动作扩成dummy action时，也可让solver保留当前态与历史态这一增广pair：对历史分量作非零固定系数的仿射更新，即使当前velocity非线性，pair map仍可反解、其det只由solver系数决定。环境只执行终点动作，却仍须存pair并在增广密度上算ratio；对只依赖执行动作的advantage，未裁剪线性期望的边际一致性不使PPO clipping也与边际目标等价，增广KL亦只是保守代理。系数太小会放大逆算误差，更多flowsteps增加反传链和condition费用；有限同环境对照还含优化epoch差异，不把墙钟差额全归det。基分布、pair身份、solver/步数与执行chunk须共同版本化，全部rollout、逆算与训练计费；数值、支持或闭环质量失配时保原normalizing flow、条件Gaussian/BC与独立controller，不因可算ratio批准探索安全或单调改进。<!-- source-family:SF-2026-ARXIV-2606-06967 -->

离线动作学习也可以改变“哪个采样承担示范约束”，而不固定每个latent输出与其原教师端点的一一对应。每个state先生成K个候选，用Euclidean最近邻选择一个winner，让该sample的BC与critic改进项只直接作用于它；下一步重新选择，模仿责任可以转移。共享参数更新仍可能改变其他候选，不能把零directloss写成它们的输出被冻结；部署和critic target仍各采一个latent，不是best-of-K推理。[DROL的受限离线对照](https://arxiv.org/html/2604.22229v1)中，K增大并非总更好，逐任务/任务族选K与固定K预算不同，理论也未认证神经训练全过程不坍缩或创造数据未覆盖的支持域。多候选训练、critic误差、K选择与完整任务回归均付费；支持、价值或净费用失配时，保留直接BC、固定reference与保守离线policy，真实动作仍由独立controller验收，不从模拟收益批准VLA迁移或物理安全。<!-- source-family:SF-2026-ARXIV-2604-22229 -->

保守比较还可用于决定哪个policy版本进入下一轮，而不只逐状态选择动作：从示范训练的diffusion policy出发，先在离线数据上更新候选，再由学得transition与critic估计其相对旧版本的收益，超过门槛才晋级，否则保留旧policy。[RL-100的受限流程](https://arxiv.org/html/2510.14830v1#S3)将这份离线门与后续真实采集、重训、在线调整及单步蒸馏分开；OPE较高只证明相对所用模型的估计，不认证真实回报单调、分布外安全或蒸馏student等价。各阶段policy/critic/数据与执行horizon须分别保存，全部评估、采集、重置、训练和控制回归都计费；预测支持、真实成功或deadline失配时，保留旧示范policy、多步采样与独立controller，不能由有限trial的100%成功批准任意环境部署。

<!-- source-family:SF-2025-ARXIV-2510-14830 -->

### World-action model

一条路线让模型同时预测未来观测和动作，用视觉想象作隐式计划。视频先验可以补充动作示教，却也让错误相互印证。设模型还以为杯心在 5，预测画面中杯子正好落在两指之间，动作也对准 5。两路输出一致，实测的 5.5 才暴露共同偏差。选择这种模型前先问：未来只在训练时出题，还是部署时也给动作提供条件？后一种还需问预测错了谁能改写，不能取消重新观测与独立的安全控制。

显式生成未来时，还可以在粗video latent与原生control之间增加逐frame的latent-motion接口：用冻结视觉transition encoder从相邻帧提出中间标签，再把future video、motion与action作为分开的token流，动作内部又让base移动与arm操作走不同FFN/head，同时通过共享attention协调。[受限三级WAM分支](https://arxiv.org/html/2607.00678v1#S3)保留了时间粒度与动作schema，不让视觉latent自动成为可执行命令；共享attention仍传递梯度，不能因head分开就宣严格学习独立。动作学习先读取GT future暖启动，再以另一次前向产生当前latest未来供第二次action训练，真实过去则由重观测锚定；这减少受测条件差，但不消除全部exposure bias，文本与印式hat范围不一致时也不补唯一history/mask recipe。Frame-pair motion的加法/反向一致只是借用的软约束，不能当真实动力学定律；5k额外双phase与10k普通steps不自动等半compute，结构attention内核倍率也不是全链控制时延。Video/latent预训、冻结标签制备、双phase/多头、全部生成、真实闭环与失败重置均付费；预测、动作接口或deadline失配时，保action-only、较短显式未来/原cascade与真实观察刷新，实际controller仍独立决定是否提交。<!-- source-family:SF-2026-ARXIV-2607-00678 -->

还应先分开“预测未来作为训练监督”与“部署时真的生成未来”。一组[受控辅助监督对照](https://arxiv.org/html/2610.34593v1#S3)在各自 WAM 家族内保留同架构、初始化、数据和训练步数，仅关闭未来视频 loss：熟悉任务上的执行收益并未稳定延伸到新任务或环境扰动；扰动下接近零的成功率，也不足以反证预测目标本身更差。相近数值轨迹簇内的成功改善可以补充总成功率，却不识别内部策略或精细控制因果。另一条 VLA 分支让轻量训练 head 经共享视觉语言表示接受未来 latent 监督，部署删除它也能保留局部动作收益；这支持先比较训练目标与部署接口，不要求为辅助目标保留大型视频生成器。它仍借用冻结的视频 VAE，且大、小分支同时改变条件、初始化与 loss 权重，不能从名次推出规模因果或净计算更省。额外编码、训练和闭环回归仍计费；单训练 seed、固定模拟任务或迁移支持不足时，保留 action-only baseline、显式短预测与真实观察刷新，分别验收熟悉任务、分布转移和实际控制。<!-- source-family:SF-2026-ARXIV-2610-34593 -->

训练future的载荷还可以先分给不同consumer：让当前图像绕过latent-action queries进入视觉预测head，queries则经backbone与connector为未来变化提供条件；另用action queries读取当前观察和这份latent，再由动作diffusion head生成chunk。[Mantis的受限DVF分支](https://arxiv.org/html/2511.16175v1#S3)先在冻结backbone条件下引入视频/机器人监督，随后加入language混训，动作推理时删除DVF head。这样可把完整外观重建压力从动作backbone部分移开，却不证明latent唯一等于真实动作、两个head梯度独立或部署免去动作去噪与训练费用；阶段/冻结范围、未来时间gap与action chunk仍须共同绑定。

语言监督与视觉辅助也不是无损保险：同架构残差/辅助目标消融有局部反退，预训练分支另付视频先验，三项理解指标仍低于原Qwen backbone。LIBERO无language finetune与实机保language的配置不能混合，实机每trial还允许多次尝试，不能当单次成功率；缺机器人状态导致motion rollback的限制亦须保留。视频/示范/语言制备、三stage/适配、DVF与connector/VAE、动作head及独立controller回归都计费，推理次数少不直接等时延或安全改善。潜表示、语言能力或闭环支持不合时，保原action-only/真实动作示教、较短chunk与重观测，由低层controller决定是否执行，不由未来画面更相似或删掉视觉head批准物理动作正确。<!-- source-family:SF-2025-ARXIV-2511-16175 -->

辅助目标的身份还可以独立于 backbone 家族选择：固定 policy/action expert、数据与更新预算，让当前观察的隐藏表示经小型 prediction head 拟合 recorded future 的冻结表示，而不是执行视觉去噪目标。[JAM 的受限对照](https://arxiv.org/html/2610.37219v1)分别使用预训、随机冻结 backbone 或 VAE 作为 future anchor，训练梯度更新 head 与当前 policy，目标端 stop-gradient；部署删除 head 和 anchor，不把真实 future 交给动作路径。随机 anchor 仍对未来输入给出稳定特征，不是每次独立噪声；不同架构偏好的 anchor 也不同，不能由一项随机目标有效宣布预训练知识无用。随机视觉 backbone 对照仍保留预训 action expert、VAE 与文字 conditioner，更不能称全模型从零。

这里真正被替换的是训练监督，不是从匹配 baseline 的控制循环删掉原本存在的视频生成：FastWAM/ImageWAM 的匹配部署本来就不生成未来。有限同架构对照支持所测未来特征目标有用，部分扰动域仍偏好 action-only，增加 current readout 或改 EMA target 也可退步；跨 generator/VLM 的分数不隔离初始化、接口与全部训练差异。Cached targets 还要求 anchor、预处理、时间 offset 与 conditioning 不变，省去的是反复在线目标提取，不能抹掉制备/存储刷新；估算 FLOPs 和只计部分操作的 GPU 时间均非全训练费。未来表征可读性与真实动作成功应分别验收，监督或执行分布失配时保 action-only、原生成目标与真实观察刷新，不以移除训练 head、局部均分或代理重建批准动作安全与普遍净省费。<!-- source-family:SF-2026-ARXIV-2610-37219 -->

但 `world prediction → action` 并不只有“先生成未来画面，再据此行动”这一条实现。随着 control latency 成为约束，WAM 出现了三种可以共存的接口：

```text
explicit future rollout
joint future-and-action generation
direct policy with latent predictive interface
```

这里列的是未来信息进入动作路径的三种选择，不表示后一种历史上继承或普遍替代前一种；是否需要可视化、预测条件和多少在线计算，决定它们怎样共存。

#### 同一网络中的候选、预测和选择

具备动作提案与未来预测接口后，还可把测试时预算分成两级：先对多个action候选重新加噪，按模型能否恢复它们的误差排序；只有自一致分不足时，才对候选模拟未来、读预测进度，再把选中future作为条件重新生成动作。[受限τ0-WM分支](https://arxiv.org/html/2606.01027v1#S6)中，自一致不等成功概率，最大预测进度也不是碰撞或整段回报保证；更关键的是，重新生成的动作不再是先前被模拟的那个候选，旧评价不能直接继承到新提案。两任务少量实机尝试支持局部收益，未校准的阈值、共享模型误差和未绑定完整TTC的局部延迟仍限制放行。采样、反复评分、全部rollout、再生成和控制验收都付费；新提案、证据或deadline不合格时，保留直接policy、短chunk真实重观测与独立controller，不让高分future代签动作安全。<!-- source-family:SF-2026-ARXIV-2606-01027 -->

这些接口也可以共用一个backbone，但共享参数不等于取消条件边界。可用attention mask分别声明：外供clean actions只预测future video、video/action互见、先video后action、action→video单向，或future两路互不读取；token group再仅在对应预测角色允许的experts内学习混合权重，shared expert保留共同路径。这把“能看见谁”和“可调用哪些计算”分成两份合同，角色命名与bidirectional joint mask都不能证明精确因果factorization或真实动力学已解耦。<!-- source-family:SF-2026-ARXIV-2610-18697 -->

部署还可在每个chunk选择interface，而不是固定全episode模式；但router的监督与费用须独立验收。[UniW(A)M的受限实现](https://arxiv.org/html/2610.18697v1#S3)冻结backbone，在每task2000个target chunk上用各接口相对真实action的MAE训练路由，近最优时偏好快接口；这不是zero-shot或直接最大化task success。OOD仍保持task goal、只改外观/物体条件，dense与MoE同steps也非同FLOPs；router head约2ms而含feature约63ms还不含观测/语言编码，step-normalized chunk latency不等完整chunk walltime或控制Hz。共训、目标场景标注、四接口离线求值和在线特征均付费；支持不足、路由误判或deadline不成立时保留固定已验接口/direct policy、短chunk与独立controller，不由共享expert或一次局部成功率签发安全。

共享 video／action 序列还可以用 disjoint token 集合共用 embedding／输出头，并独立采样各模态 mask 率；action-free video 的对应位置不计 action loss，跨 block 因果而 block 内双向，使训练任务由可见性与标签人口共同定义。[SUAVE 的受限分支](https://arxiv.org/html/2610.04009v1)仍有冻结 MAGViT-v2 视频 codec，不能称无 encoder；只缓存重复不变的 clean prefix，下一轮继续读取真实 camera，不把生成 goal 当新观测。主要收益来自 in-domain robot pretrain，人视频边际在实机上未统计可分，单训练 seed、固定长度／单7DoF与专用视频质量反侧限制外推。Codec、模态mask、全部预训练与动作生成均计费；标签、prefix identity或闭环质量失配时，保留专用 video／policy、显式条件与原 controller，不因统一词表或共享权重批准跨本体、安全或全任务优越。<!-- source-family:SF-2026-ARXIV-2610-04009 -->

共享 backbone 还可以复用原视频 patchifying map，而不另造一份高维 action tokenizer：先将每步动作投影成一个 VAE-patch 大小的张量，经无仿射 LayerNorm 与原 patch convolution 进入 DiT，再用共享 unembedding 和投影转置读回动作。[TAPESTRY 的受限分支](https://arxiv.org/html/2610.36823v1)只对齐这份数值入口的均值/方差，不证明动作与视频语义等价。训练在 video、joint video/action 与 action-only 目标间分配样本；joint 的 action 可读 video、video 不反读 action，但共享参数仍共同更新。Joint-only 训练后直接删除 video 会严重失败，因此部署动作路径须有相应 action-only 支持，不能仅凭单向 mask 宣告生成分支可省。

单步动作还依赖 zero-terminal-SNR 与 v-prediction 的 DDIM 条件；该边界下从纯 noise 的一步读出趋于条件均值，不是恢复全部多峰 action 分布或任意 scheduler 都能一步。所测 video-pretrained backbone 多步 jitter 的反侧修正了“多步总更好”的判断，但不排除所有训练/架构替代解释，也不推广从零动作 diffusion。视频先验、全部三模式训练、codec、动作标注与真实执行回归仍付费，异构系统的局部 chunk latency 不作同预算净速或安全控制频率。动作支持、多峰需求或闭环质量不足时，保原 joint 路径/已验多步 policy、短 chunk 与独立 controller，不由共享 patch 或一次 forward 批准真实物理执行。<!-- source-family:SF-2026-ARXIV-2610-36823 -->

联合接口也可以不生成未来像素，而以同一相机坐标系的物体3D轨迹连接motion与robot action：把两类变量各自划成given和target，只对有标签的目标训练；换mask即可让motion条件提出动作，或给候选动作预测物体变化。[受限motion-action分支](https://arxiv.org/html/2606.16917v1#S3)因此让无兼容action标签的视频仍提供motion监督，不能由共有表示批准其动作已可执行或两个条件律就是精确真实joint。Tasklatent可从初始观察与reference motion得到，也可在冻结模型后仅用新motion示教适配；这种robot-free新任务监督仍借用已有robot/sim的动作知识，新本体要另训兼容head并标定camera-to-base。Contrastive view只促意图稳定，不能证明纯intent；给定token虽不加噪，仍经过调制与共享attention，不是整层冻结。估计depth/track、人工reference、三源训练、两路求解与prompt优化及真实动作回归全付费，短轨迹MSE和控制指令频率不签安全或完整deadline。遮挡、坐标/动作支持或执行质量失配时，保目标本体示教、专用motion/controller、短chunk真实重观测和独立停止接管，不由hindsight轨迹或内部一致预测批准物理完成。

<!-- source-family:SF-2026-ARXIV-2606-16917 -->

同轮联合生成还可以把语言变成下一控制 step 的工作记忆，而不先串行调用独立语言 planner：video、language 与 action 各保自己的 expert，以共享 attention 联合训练，部署关闭 future video 输出，让 subtask/summary 与 action 同步去噪；生成的短文字再作为下步 prompt。[UniWALM 的受限构造](https://arxiv.org/html/2610.28626v1#S3)另在需要记忆的任务保存首帧 anchor，并把完成 channel 附在 action 中，预测段完成时才推进文字记忆。这里共享的是学习与条件路径，不是完备环境日志或已执行事实，初始 anchor 也不是不断更新的真实观察。

有限同 subset 消融支持语言共训的边际作用，主结果却还改变 FMC、LoRA 或 anchor；memory 消融的30K与100K训练不能直接相减归因，episode置信区间也非训练重复。更关键的反例是文字计数已到目标、完成 channel 晚一步，实际仍多按一次：summary 正确、memory 更新与物理完成须分别验收。语言 expert、文字/anchor 驻留与更新、联合训练及动作采样都付费，少了独立 planner 不等免费或高频 deadline 已满足；控制时钟、summary 或动作失配时，保留外部可追溯记录/独立完成检查、短 chunk/direct policy 与真实重观测，不让可读意图或 done 预测替 controller 提交动作。<!-- source-family:SF-2026-ARXIV-2610-28626 -->

同一结构化程序还可以有两种消费者：在 code→video→action 的条件路径中与未来和动作共同去噪，默认只给动作模型提供 subtask；另在重规划点经阶段、依赖、语法与 primitive 白名单检查，才尝试交给外部技能执行。[AW-0 的受限分支](https://arxiv.org/html/2610.30136v1#S2)由此把内部计划与代码执行分开，联合生成不证明二者语义或物理后果等价。原混合算法尝试代码后即丢弃同轮动作，异常须新观测再规划；无异常就记录阶段完成也不是独立物理 postcondition。有效语法不估计它是否优于被替换动作，模拟混合配置的分布外改善同时伴干净场景退步，且另改示教采集；真机混合仅一项 YAM 任务，不推广任意手型。程序标注/技能库、三路训练与推理、感知及 primitive 执行都计费，局部完整模型计时不签控制 deadline。代码参数、接触或优势无法验收时，保留不执行代码的 direct chunk、fresh 观察与独立 controller/停止接管，不以生成计划或未抛异常批准真实完成。<!-- source-family:SF-2026-ARXIV-2610-30136 -->

#### 不生成画面后，还保留哪种预测计算

显式展开便于人审和诊断；若动作必须等画面，就得为多轮视频去噪预留时间。联合生成允许未来与动作互相影响，也让两路误差耦合。直接策略无需等待完整视频，但删掉视频并不能判断动作是否还在使用学过的动态。一个折中办法是在训练期用真实后继或冻结的动力学教师塑造隐状态；部署时把当前观测与随机初始化的未来表示一起预填充一次，把各层 KV 与紧凑的动力学寄存器交给动作去噪器，不再生成未来画面。

Policy也可在训练中随机缺省预测条件，分别支持读取world model提出的未来latent与只读取value的部署分支；缺省latent与缺省改进标签是不同训练mask，不能把两者混成同一个“未来可省略”证明。真实future只监督world model，部署policy读取的是预测而非GT；部署把改进条件固定为正，仅指定想要的行为，不等当前advantage已知或成功证书。[GigaBrain的有限方法](https://arxiv.org/html/2602.12099v1)没有配对证明两个部署分支质量无损，latent分支.25秒高于value-only .11秒也只是局部计时，不能宣布免费绕过world model。训练mask/阶段、predictor/value/policy版本与实际可见条件须绑定，人类纠正数据、world model训练/预测及action生成均计费。预测失准、标签漂移或预算/质量退步时，保留经验证的value-only/direct policy或完整预测分支，并以真实闭环结果验收，不由固定正标签授行动权限。<!-- source-family:SF-2026-ARXIV-2602-12099 -->

未来条件也可直接预测原视觉encoder的表征，而不训练新的未来图像codec：冻结native视觉encoder，以真实未来观测的表示监督预测模块，先分别用真实future暖启动预测与动作模块，再让动作消费自产future并由动作loss联合更新预测器。这把target身份、暖启动人口与joint gradient分开，计算图可达却不证明policy必须使用future；当前vision和proprioception仍可能提供旁路。[DIAL的受限对照](https://arxiv.org/html/2603.29844v1)支持这个训练交接，去暖启的退化不认证未来是物理真值或原VLM知识全被保留。RoboCasa及两实机任务的有限人口、数据与训练步数共同变化和articulated任务反退须保留；teacher编码、双模块训练、未来/动作推理及真实反馈均付费。Native target、自产future支持或闭环结果失配时，保留真实观测的direct policy、原未来模块或较短chunk，不由PCA/MSE、少示教或joint loss批准动作与安全。<!-- source-family:SF-2026-ARXIV-2603-29844 -->

若要把既有多步 future→action cascade 转成单步，可先用示范 future 训练单步动作 readout，再冻结这个 consumer，让未来预测器把自己的输出送入它，以最终动作误差学习；真实 future 重建只作可选 anchor。[DirectWAM 的受限转换](https://arxiv.org/html/2610.28122v1)固定的是转换时的消费接口，而不是证明任意 future latent 或新 action head 都动作充分。受控替换表明同大小表示误差的动作后果可以不同，local Jacobian 方向却不是全局固定的充分子空间，也不应成为删去其余信息的证书。减少 video 随机采样未见系统退化，不等原模型天然可截到一步；单步质量仍可低于完整 teacher。两阶段训练、teacher 与原编码/控制都付费，模型侧倍率不授实时 deadline；更换 consumer、预测分布或闭环退步时，重验绑定并回原多步 cascade、较短 horizon 或 direct policy，不由可视化 future 或较低 MSE 批准物理动作。<!-- source-family:SF-2026-ARXIV-2610-28122 -->

Latent future还可以成为跨控制step更新的register，而不在每次新观测时从空状态开始：模型读当前观察与上一step保存的pilot slot，产生动作提案与新的slot，再覆盖旧slot供下一step消费。这个slot是自产预测历史，不是真实环境观测；训练直接给真实下一视觉状态、监督再下一状态，与部署读自己旧预测的人口需要分别检查。[LatentPilot的受限方法](https://arxiv.org/html/2603.29165v1)提供这种循环接口，却有action head记述不一致，不能补成唯一可执行recipe。有限仿真、expert takeover和两实机定性展示不认证monocular状态充分、完整deadline或安全，PCA动作簇也不证因果。采集/接管、flywheel训练、register驻留与反馈控制都付费；预测漂移、slot身份或控制预算失配时，清空并重建预测、缩短horizon或回退direct policy/真实重观测，实际controller仍决定是否执行。<!-- source-family:SF-2026-ARXIV-2603-29165 -->

若一次视频去噪的内部特征过于混杂，也可把多步视觉生成留在训练侧，学习 action 更容易消费的未来条件。一条[受限表征分支](https://arxiv.org/html/2603.16195v1)先用同一生成器的多步预测视频，经冻结视觉编码器提取几何与语义 teacher target；两个学生模块读取首步内部特征和当前观察的编码锚点，分别逼近这两份未来表征，再与原内部特征一起交给动作 expert。这保持了生成轨迹来源，而不是将预测替换为真实 future observation；同源 teacher 仍会把错误未来带进 action，表征对齐、depth probe 或 attention 图都不拥有物理真值。单步只省去部署的视频迭代，动作头仍可多步去噪，锚点编码、teacher 生成、学生训练与控制等待均付费。有限对照中改用真实未来 target 未更好，并不证明唯一失配成因；部分任务退步、一次 forward 更慢而 chunk 摊销较高，也要求将新观测刷新率与命令频率分开验收。预测失准、几何/观测身份变化或完整 deadline 不成立时，保留原 one-step feature policy、显式短未来或 direct VLA，缩短 chunk 并由独立 controller 决定提交。<!-- source-family:SF-2026-ARXIV-2603-16195 -->

当 predictive backbone 同时维护 appearance、depth 与 flow 时，还可以让 explicit generation branch 保留可视化
future，让 policy branch 只消费一次 forward 得到的内部 geometry-motion feature。两条 branch 共享
representation，不共享 authority：world branch 负责 provisional prediction，policy 负责 action proposal，低层
controller 与 safety envelope 才拥有执行权，environment observation 才能确认 transition。这样可以避开每个
control step 的迭代 video denoising，却把 camera calibration、feature freshness、branch consistency 和训练监督
质量变成新的运行时 contract。

#### 两路生成何时能停，跨步又能留下什么

共享求解时钟也不等于共享物理控制时钟：两条独立video/action分支可对未来目标使用同一flow timestep，再以双向cross-attention交换条件；历史观测仍保持clean，不应随生成未来一起改写。[受限UAV模拟分支](https://arxiv.org/html/2606.06147v1#S4)把连续动作离散到primitive白名单，无效编码回stop，但这只定义proposal的解码退路，不证明碰撞、接触或deadline已验收。同预算重训去耦合的改善也不等同固定policy下future的独立因果使用；两路去噪、感知与控制都付费，局部耗时和频率口径未齐时不签实时能力。求解、动作支持或反馈失配时，保留reactive policy、短chunk真实重观测与独立controller，而不让联合生成或stop标签批准物理安全。<!-- source-family:SF-2026-ARXIV-2606-06147 -->

Joint video/action denoising还可以在两种模态上使用不同的时间：动作先变干净并冻结，视频继续去噪，避免每次动作都等待同样长的视频路径。不过这种线上状态必须在训练中有支持，例如clean-action/noisy-video组合；仅使用同时加噪训练，再任意提前停动作，未必保持同一条件分布。连续时间的采样设计也不自动等同每一种离散solver路径，部署应绑定具体动作/视频时间表和policy版本。<!-- source-family:SF-2026-ARXIV-2604-26694 -->

异步时间表减少动作critical path，却可能牺牲跨模态一致性，并增加训练分布、solver选择和质量验收成本。作者同延迟消融与sequential对照只支持受测任务的质量/成本取舍，不证明任意少步路径或连续控制律等价；动作更早完成也不是执行授权。视频证据失准、动作质量下降或deadline内无法验收时，应回退同步去噪、较短chunk或direct VLA，实际observation和独立controller仍决定能否提交。

每次新观测都重新生成视觉未来，在环境突变或计划身份不完整时最容易审计；但大部分未执行计划仍有用时，完全重启会丢掉已支付的求解工作。一个可修订分支分别保存真实 observation/实际控制/proprioception 的事实历史，以及带 root、原时间坐标、已消耗 frontier 和 solver checkpoint 的视觉 proposal；新观测只更新事实，不把旧预测晋升为历史。反馈比较旧计划已执行端点与真实新状态，让小 residual 从保存的求解阶段修订尚未执行的视觉前缀；动作随后按当前事实重新解码，retain 也不授权重放旧动作。

路径存档、feedback/residual 训练、事实 KV 重建和接受器都增加成本与失配面；checkpoint 不完整、horizon 耗尽或估计偏差过大时恢复 fresh plan。接受器的 visual/action discrepancy 与经验校准只提出 retain/bridge/fresh 选择，不拥有任务正确性或 physical commit 权。[RTP 的有限闭环对照](https://arxiv.org/html/2609.35439v1)支持这种修订接口，但 source/prefix 消融和部分任务区间不足以唯一分配收益，较低 mean 还伴随较高 p95；不把少视觉步骤当 deadline 证明。分布、坐标或反馈失配时保留完整重算、短 chunk 与独立 controller，以真实环境反馈验收行动。

<!-- source-family:SF-2026-ARXIV-2609-35439 -->


反馈还可以改变喂给 planner 的历史构造，而不直接用整段 realized history 替换训练中熟悉的预测轨迹：由当前 real−pred deviation 提出同一变换，一致施于整段 planner-native history，使最新帧锚到实测、旧帧仍保原运动结构。[HIPC 的受限分支](https://arxiv.org/html/2610.41334v1)借此缓解直接实测历史的 OOD/jitter；修正后的旧帧仍是 synthetic 条件，不是恢复了真实过去。异步生成时 controller 继续旧参考，history/goal 另按估计延迟移到预测 handoff 时点；这个 future 不是已知真实状态。Hybrid 重锚本身增加费用且可退，delay-shift只是受测组合修正，不授任意时延连续性；历史制备/训练、重锚、完整生成与 tracking 回归均计费。坐标、支持或延迟失配时，保短参考、fresh 真实重观测与可信 controller，不由 planner-native 形状或定性真机演示批准物理安全。<!-- source-family:SF-2026-ARXIV-2610-41334 -->

显式 future rollout 还可以只作为逆求解的固定目标，而非直接被 action head 读取。一条受限分支先生成 text-only future，再从随机 trajectory latent 出发，经冻结生成器反向优化使预测 future 匹配这个目标；TCN decoder 将 latent 还原为轨迹，residual inverse-dynamics model 再修正动作。这里“固定”指本轮目标不随 latent 优化改写，不是声明 future 已获物理认证；trajectory 的反推与 contact-level 修正也不是同一 controller。 [必要执行路径与失败案例](https://arxiv.org/html/2602.09878v1)。<!-- source-family:SF-2026-ARXIV-2602-09878 -->

这保留可视化中间结果，却把约100次 generator 反传、轨迹解码和 residual 求值放入执行前预算。future 看似合理仍可能有 drawer 方向或接触 near-miss，多视角/相机和 kinematics calibration 漂移也会改变逆解；有限几何及动作对照不授唯一逆动力学、实时控制或安全可达。延迟、接触与几何验收不成立时，保留更短显式 rollout、直接 action head、latent-prefill 或可靠 low-level controller；实际 observation 与独立 safety envelope 仍拥有提交权。<!-- source-family:SF-2026-ARXIV-2602-09878 -->

生成未来也可只在后训练中提出动作目标，而不进入每个在线控制 step。一个受限分支先把生成视频 latent 与真实动作 chunk 通过重建和逐 chunk 对比训练映到共同空间，再冻结两个 bridge；部署基础 VLA 的权重不变，额外 residual 根据当前观测、proprioception 与基础动作提出修正。训练时执行这组修正动作、回收真实 observation，以同一初始化产生的想象 latent 对齐实际动作表示；不读取环境 success reward 更新 residual，也不等于没有真实 rollout 或已证明行为无损。视频 teacher、bridge、chunk 时间与本体坐标必须绑定，生成目标只提监督，不拥有接触真值或动作执行权。

[World2Act 的有限控制对照](https://arxiv.org/html/2603.10422v1)支持这条训练接口，但同环境 latent 正例与更高 cosine 不批准动作成功：平均收益伴长 horizon 反退，想象抓握成功也有实际未抓稳的案例。夹爪索引与 schema 的数量匹配不证明语义同步，首个生成片段作为下一片段条件仍会传播错误。世界模型、分段标注、bridge 预训练、在线环境 rollout 与 residual 求值都付费，单次 action 预测速度不是闭环 deadline；时序、接触或行为回归不通过时，保留基础 VLA、真实动作监督、显式短 future/逆动力学与独立 controller，以真实环境反馈验收，而不由 latent 空间批准物理安全。<!-- source-family:SF-2026-ARXIV-2603-10422 -->

未来条件还可压成transition delta，而不把整段future tokens都交给action head：用当前与EMA未来feature的变化幅度选局部差分，另保全局anchor差，再经action对比监督，将delta同时写入denoising的初始noise偏置与prefix。[受限VLDA消融](https://arxiv.org/html/2610.25874v1#S6.SS4)支持这条紧凑通路，但大feature变化不等于任务因果因素，两个action入口也不能由联合移除独归其中之一。Transition预训、EMA/anchor与额外expert、对比和joint训练均收费；紧凑delta的信息损失、接触或支持变化仍需闭环验收。条件失准时保完整future、direct VLA或短chunk真实反馈，不能由feature距离与有限任务平均分批准物理提交。
<!-- source-family:SF-2026-ARXIV-2610-25874 -->

未来变化的读出还可由本体与物体的运动关系组织，而不只按feature变化幅度挑token：在同一源相机下记录表面点的图像位移与深度变化，使手或机器人和对象共用运动网格；再比较局部本体运动与对象运动，用该关系提出空间attention bias，并把关系变化较大的帧交给时间聚合。[Gnomon4D的受限消融](https://arxiv.org/html/2611.02474v1#S3)把‘读哪里’与‘读何时’接到在线action expert，dense读取仍保留；共同表面表示也可承接无action标签的人类视频预训，却没有统一真实actuator坐标。预测motion、role、depth与对应关系仍会错，相对运动变化不是接触或因果真值；图像/depth/mask采集、几何标签、三expert与readout训练、全部采样和控制回归都付费。动作先于视频细化完成只改变求解日程，不把目标动作grid变成实时反馈率；几何、接触或时限不合时保原RGB/完整future读取、短chunk真实重观测与独立controller，不由saliency集中批准物理执行。<!-- source-family:SF-2026-ARXIV-2611-02474 -->

运动线索也可以先形成持续更新的三维场，而不只在相邻图像网格上比较位移：由已标定多视角RGBD建立canonical Gaussian状态，再随新观察拟合速度与几何，用局部邻居的速度和相对offset形成action attention可读的tokens。[受限在线场分支](https://arxiv.org/html/2607.01938v1#S4)把动态估计器与动作reader分开，估计场仍不是已验证动力学、接触或真实表面身份，固定primitive数也不保证所有物体都被保留。Canonical准备、在线多轮优化与keypose/action生成可以并行，却各有完成时刻与buffer，快场更新不替传感到执行的完整deadline。训练/脚本示教、RGBD/pose、初始化、每次拟合/查询、IK/队列与独立闭环回归均计费；遮挡、对应、速度支持或净时限不合时，保原RGB/显式几何或较短chunk重观测，由可信controller接管，不由流场平滑、渲染相合或平均成功批准物理可达与安全。
<!-- source-family:SF-2026-ARXIV-2607-01938 -->

### Joint World/Action Backbone 要用 Recovery Loop 闭合

假设成功示教中的夹爪每次都从杯心正上方落下。实际执行偏到杯子右侧时，重放这条示教只会在错误起点继续下降。要补的是“已偏离时怎样回到示教附近”。即使世界预测与动作共用视频主干，这一步也不会由联合训练自动给出。

在[一个恢复训练案例，§§3.1、3.4 与图 12](https://arxiv.org/html/2609.17372v1)中，失败片段先用于教模拟器预测动作后果，不把失败动作本身当作模仿目标。研究者在真实示教中选一个接点，指定末端先偏离再返回的运动，只让已适配的模拟器生成这两段画面。检查返回画面既比偏离点更接近接点、又达到相似度门槛，筛选后接回原示教余段。策略训练则从**已经偏离**的那一刻开始，学纠偏而不学故意走偏。<!-- source-family:SF-2026-ARXIV-2609-17372 -->

模拟器此时固定，另从原检查点复制策略，用 8% 的筛后恢复样本混合原数据配方微调。三项实机任务每种配置各 20 次，前后比较不能排除额外优化预算的影响。还要防止筛选偏向视觉上易恢复的状态：手回到原处，杯子可能已被碰倒。记录模拟器、筛选条件、动作头和真实观测各自的版本，另验未筛选的失败、任务完成和接触；制备、生成、筛选与再训练都有成本。越出所测机器人和任务时，更须保留真实示教、低层安全控制和人工接管。

### Future-to-Action 通路要验证因果使用，而非只看联合生成

把 video 和 action 放进同一网络，或在同一训练目标下同时取得较高分数，都不足以证明部署时 action 真正依赖
imagined future。更可诊断的设计把三处选择分开：**未来信息能否沿计算图到达 action head、时间关系在冻结视觉
encoder 还是当前 policy 中形成、辅助 world objective 何时参与训练**。先在结构和训练预算匹配的分支间比较，再
对同一个已训练 policy 的 future latent 作受控干预，才能把“联合训练相关”收窄为“这条推理通路被使用”。

以同一帧、同一夹爪位置、相同噪声作起点，只调换两个预测时刻的先后。若动作改变，说明固定策略对这个次序敏感；若拿掉未来损失再训练才有差别，能说明的只是训练目标影响了新策略。两种对照都不能单凭动作改变断言改得更好，还要看实测轨迹。调换产生的输入若偏离训练分布，应再和等幅、保序的扰动比较。

未来模型也可只在训练期帮助多候选teacher，再向单轨迹student转移，而不让部署动作读取预测未来。[WPT的受限分支](https://arxiv.org/html/2511.20095v1#S3)同时对齐teacher/student的轨迹queries与最终rewardscore，两接口各自约束中间表示和选择代理；同score不识别唯一动作，更不认证真实碰撞风险。Teacher、未来occupancy/instance模型、候选人口、query对应与score定义须共同绑定，部署移除它们不让制备与蒸馏免费。原imitation目标的负距离再除负距离和，实际上偏向更远候选且全零未定义，与文字目标相反；在更正或原实现消解前，不照录这份奖励/选择配方，也不把局部收益归给其已证明正确。Student的comfort或collision仍可弱于对照，teacher与student训练费必须相加，单student时长和局部规划latency不是全链省费或尾SLO。转移、未来支持或闭环质量不合时，保原单策略、独立真实outcome核验与较保守controller，不由蒸馏相合、移除线上worldmodel或更高平均驾驶分批准安全和普遍加速。<!-- source-family:SF-2025-ARXIV-2511-20095 -->

多轨迹规划还可以只在训练时要求候选解释未来，不在部署时显式搜索完整的世界模型轨迹。[MAP-World 的式 (12)、(13)](https://arxiv.org/html/2511.20156v1#S3)从历史与意图产生多个带噪查询。每个查询都关联一条候选轨迹和对未来鸟瞰图（BEV）语义的预测；训练时用候选置信度加权各自的未来预测误差，部署时只交出置信度最高的轨迹。它省去预制轨迹锚点，仍依赖历史、意图和传感先验。

单看这项辅助损失，假设两条候选的未来预测误差固定为 1 和 5，权重从 `(0.5,0.5)` 变为 `(0.9,0.1)`，加权误差就从 3 降到了 1.4。两份预测都没有变准。这个算例隔离的是权重效应，不是说完整训练会这样收敛。置信度是共同训练的选择信号，既不是每个模式的正确率，也不是物理风险概率；不能由路径积分与具体损失之间的形式对应直接推出等价。

应记录传感和坐标、历史可见范围、意图、候选数 K、噪声、未来标签与选择规则。先看候选池里有没有好轨迹，再看实际选出哪条，最后核验真实闭环。增大噪声或 K 仍可能降分或坍缩，受测碰撞、L2 或细分任务也有退步。未来标注、K 路训练、感知、候选生成和回归都要计费，单张 4090 的局部延迟不能代表全链路 SLO。支持、权重或控制质量不合时，保留原锚点或直接规划器、较少且已验的候选、短程重观测和独立控制器，不凭高置信度批准驾驶安全。<!-- source-family:SF-2025-ARXIV-2511-20156 -->

多候选质量还应与真实选中及输入消费分别测量：对同一个已训练视觉planner移除图像，检查轨迹是否变化，再把top1与事后top5/top10 oracle误差分开。[MTR-VP的受限反侧](https://arxiv.org/html/2511.22181v1)中，blank-image几乎不改变结果，多个mode的oracle集合改善却伴top1劣于single；不能由候选更多认证部署选择更好，也不能把本配置未消费视觉推广为所有视觉模型无用。拼图camera、kinematics和给定route intent是三份输入支持，额外CLIP/DINO特征又有制备与运行费；所回归五秒坐标及三专家近邻RFS不证明完整可行轨迹或闭环安全。应保存输入干预、历史/intent、候选人口、confidence与选择规则，分别验感知贡献、覆盖、top1及独立真实反馈。所有encoder、预训/训练、二十候选与selector及回归费均计入；输入未用、选择失配或闭环质量不足时，保已验single/direct planner、较短重观测和独立controller，不由oracle集合或更多未来批准真实驾驶收益。
<!-- source-family:SF-2025-ARXIV-2511-22181 -->

显式思考与预测还可以按文本—图像—文本的顺序成为动作条件：先写forward CoT，再自回归生成未来图，随后读取这些image tokens写inverse CoT，最后由另有参数的flow action expert读取完整前缀；thinking看不到action，两路只按声明mask共享Attention。[受限ThinkingVLA分支](https://arxiv.org/html/2606.17937v1#S3)的训练teacher为两份CoT都读取真实未来帧，部署却必须自行预测，故流畅解释、生成画面与实际动作是三份分别验收的产物，不是取得未来事实或独立因果证据。Image CFG的base路也保留当前ViT特征和forward CoT，只删部分image/task条件，不能称完全无条件对照；不同stage的更新面、dropout/skip及mask要一起绑定。删除CoT改变监督、长度与计算，有限收益不能独占为语义推理因果；单步任务可无差额，Hard均分也可弱于另一VLA。Teacher造数、两expert/多stage训练、AR text/image、三路image CFG和action denoising全付费，dropout不等已实现安全自适应门或实时控制。预测、对应关系或预算不足时，保原观测、已验direct policy/固定条件、短chunk与独立controller，不让可读链批准真实未来、普遍多想必益或物理提交。<!-- source-family:SF-2026-ARXIV-2606-17937 -->

显式未来也不一定是一幅完整图像：一条[受限差分接口](https://arxiv.org/html/2610.27657v1#S3)保留camera与patch位置，预测冻结视觉特征的future-minus-current，再让action queries读取这些最终预测向量；变化幅度只调整辅助监督权重，不是动作后果真值，camera motion也会贡献差分。这样将“预测什么”和“动作从哪里读”分别落到接口，比只共训更可查，却仍不能由重训消融代替同policy的future干预；局部delta/absolute与有无消费通路比较只支持本配置。动作loss还能重塑future支路，故latent不是独立物理证据；两阶段训练、编码、future decoder和动作消费均付费，少量stage2可训练参数不等全费或deadline获保。预测、视角或闭环质量失配时保留direct policy/更短chunk、真实重观测与独立controller，不由高变化权重或更高成功率授权物理动作。<!-- source-family:SF-2026-ARXIV-2610-27657 -->

未来生成也可只反馈到可写的latent计划，而不让每轮都输出并执行新动作：保留只读grounding anchor，改写少量plan tokens，以冻结world model的observation path想象后果，有限轮refinement后才一次解码action chunk。[受限PearlVLA分支](https://arxiv.org/html/2606.17924v1#S3)的world path不读显式robot action，因此这份想象不等真实action-conditioned动力学。训练中可从同一基state分出单轮edit候选，必须在writeback后重新想象再给当前edit分数；未传播到下一基路的branch与真实环境反馈不是同一证据，γ=0只限定代理比较，不认证因果改进。应绑定anchor、plan/write版本、world/refiner与judge，分验latent目标、最终动作及真实任务。额外WM适配、每轮/每branch多步denoising、reward-only末call和progress judge均计费，K4/M8/三帧judge配置每sample达100次world调用。更多轮会增加query latency，执行更长chunk得到较高effective Hz也可能降低成功率、延长开放环；预算或预测失配时保K0/direct policy、较短chunk、真实重观测与独立controller，不由frozen world、想象progress或平均成功率批准免费planning与实体安全。<!-- source-family:SF-2026-ARXIV-2606-17924 -->

#### 屏蔽一条读取路径，是否真的移除了信息

还可以在三组 tokens 的 self-attention 中主动阻断动作读取未来：让 noisy future video 与 action 各自读取 clean current-frame 表示，但动作不读 future，当前帧也不读未来与动作；视频目标只能通过共同训练塑造 backbone。部署删除 future branch、只编码当前帧一次，动作仍由自己的 denoising 路径生成。[受限配对比较](https://arxiv.org/html/2603.16666v1)中，保留视频共训而不在测试时生成未来，与 joint/先视频后动作分支接近，删除视频目标则有更大退步；但后两者在部分模拟任务或实机成功率更强，注意力路径和训练成本也不完全相同。因此视频训练信号的价值、测试 future 的必要性和动作因果使用是三项判断，不由一个平均分互相代签。共训、模型驻留、动作采样及真实反馈都付费，局部推理计时不批准 control deadline；可视化审查、分布迁移或任务质量需要未来证据时保留显式 rollout，紧预算或辅助目标失配时回到经验证的 direct policy 与独立 controller。<!-- source-family:SF-2026-ARXIV-2603-16666 -->

让动作不读未来，还可以与“未来读取动作”组成单向接口：当前观测与state先支持action chunk，视频支路再以动作表示为条件提出未来，而不是反向给动作提供线上证据。同一共享backbone可只建动作tokens，也可在需要可视化时另生成动作条件future；[受限实现与对照](https://arxiv.org/html/2603.17240v1)还提出复用动作去噪保存的KV，但具体solver/cache身份与两模式一致性仍须验收，不能由mask宣称免费或输出完全相同。共享视频训练可塑形动作参数，生成画面却不是动作已执行后的事实，也不替独立controller批准提交。action-only局部延迟、模拟/实机分母及质量反退须分验；编码、共训、动作采样与可选未来均付费。缓存失配、预测不可靠或闭环预算不足时，保留经过验证的action-only/direct policy、短chunk及真实观测刷新，不用自洽未来替物理反馈。<!-- source-family:SF-2026-ARXIV-2603-17240 -->

即使某个位置不带内容，删掉它也可能改变动作输入。设一个注意力头只看两个未屏蔽位置，分数均为零，值分别是 6 和 0。原输出是 3；删掉第二个位置，分母从 2 变 1，输出变成 6。若它本来就在 softmax 前被完全屏蔽，删掉才不会改变这次归一化。

在这种单向接口下，压缩 WAM 的输入接口不能只数有内容的tokens：bias-free K/V路径中的零text padding虽不提供value，仍可吸收softmax mass，删去便改变其余tokens的归一权重。一个受限分支在截短text时显式恢复这份mass，再把保留原action slots的depth pruning与后续compact layout迁移分开蒸馏；单个近identity block可删，也不证明多个同时删除无损。[SmolWAM 的接口诊断](https://arxiv.org/html/2610.13740v1#S3)支持这种分责，但少量screen不能认证全任务等价，完整LIBERO中长horizon仍退步，world-head motion改善也未保持texture。动作不读future的接口本身不能承担压缩收益的全部归因。Teacher缓存、蒸馏、layout适配及完整编码/控制费用须计入；更快预测16-action open-loop chunk不自动提高reactive frequency。归一、布局或质量失配时恢复原padding/layout、较完整trunk与已验chunk/controller，不由零value或更低FLOPs批准删除与执行。<!-- source-family:SF-2026-ARXIV-2610-13740 -->

未来条件也可以在尚未完成时进入动作求解，而不先生成一张完整 goal 再启动 action。一个离散生成分支把目标图像 tokens 放在动作 tokens 之前，在每种模态内部允许双向读取、模态之间保持单向依赖，并在同一 masked refinement 轮更新两者。于是 action 可以消费当前 partial goal，goal 不反读 action；“共同并行生成”并不意味着没有模态次序或互相验证。统一loss与可见依赖只声明生成接口，预测图像仍不是已经发生的环境事实。<!-- source-family:SF-2026-ARXIV-2603-25406 -->

[MMaDA-VLA 的有限无预训练消融](https://arxiv.org/html/2603.25406v1)比较了同轮partial-goal、完整goal后再动作和无goal分支，支持这条条件消费取舍，不把它独占大规模预训练结果的全部收益。反复refinement还能按value相似度缓存局部求值、周期刷新，但局部相似不证明跨模态旧依赖仍精确，固定instruction也只在当前denoise身份下复用。Goal tokens、codec/量化、重掩与cache选择、全部训练/采样和真实反馈都计费；小物体/夹爪生成失真及实机drawer/cup失败仍存在。预测、cache或控制deadline无法验收时，保留全量刷新、完整goal-first或direct action/短chunk路径，独立controller继续决定提交，不由视觉一致或较少步骤签发安全。

连续去噪也可以先让future与action共同更新，再把尚未完成的future固定为后续动作求解的条件。前提是在训练中使video不反读action；切换后重新计算固定video/text的逐层KV，action仍读取这些条件，却不再要求video支路每步刷新。[MotuBrain的受限接口](https://arxiv.org/html/2604.27792v1)提供了这种joint-prefix/action-only-suffix分支，不使单向mask自动证明提前冻结无损，也不让缓存future成为实际新观测。切换时刻、noise schedule、KV身份和动作质量应与全程joint路径分别验收；其累计加速还混合减步、编译、低精度与DiT近似，不能归给单个分支。联合训练、前缀求值、cache构建及真实控制全费；未来条件不足、cache失配或未知延迟超出既有chunk时，保留全程刷新、经验证direct policy、短chunk与独立controller，重新观察环境，不用历史最大延迟签发下一次deadline保证。<!-- source-family:SF-2026-ARXIV-2604-27792 -->

上游视觉条件还可按时间覆盖与分辨率分责，而不只让同一条未来少算几步：稀疏的long-horizon历史/未来与稠密的local视觉序列分别经同一video VAE编码，再由共享Video DiT建模，动作保持自己的生成支路。Long stream内部双向读取；从long stream中，local/action只直接读取历史与最近未来，不直接读取far future；远期信息仍能经long内部混合间接传入，因此这不是远期误差的硬隔离。[HiLo-WAM的受限分支](https://arxiv.org/html/2611.05023v1)让visual不反读action，可复用前述上游冻结接口，但不能据此声称视频识别了不同动作的因果后果，或稀疏历史已成为完整任务状态。

时间跨度也不是越大越好：同visual-token数下扩大stride能多覆盖历史，却会漏细粒交互，所测更大stride就有反退。屏蔽local/action直接读取历史的消融仍保留long内部历史到近未来的间接通路，不能叫“去掉全部history”；local分支的微小平均差额也不证明普遍必要。多流训练、编码/预测与缓存、近似skip及完整动作闭环均付费；长任务progress增加仍可伴很低的完整成功率，缓存prompt后的单chunk计时也不是控制Hz或安全deadline。时域、预测支持或预算失配时，保较完整/较短future、原local WAM或direct policy，并以真实重观测和独立controller决定实际执行，不由更长想象或较低平均latency批准物理行动。<!-- source-family:SF-2026-ARXIV-2611-05023 -->

一项受限 WAM 对照中，强视觉内容扰动几乎不改变 action，而颠倒两个 future slot 的时间顺序显著改变动作和
闭环成功，尤其在视觉分布偏移下；它说明被测试的 policy 更依赖这两个槽的时序组织，**不是**证明 future
像素普遍无用。把跨帧时间关系预编码进 frozen latent，在熟悉轨迹上可让动作更容易读出，却可能在相机视角或
传感器分布变化时变脆；保留逐帧证据、让 policy 结合当前上下文学习时间关系，是另一条可共存的分支。
辅助 video-generation loss 也不是免费增益：该实验的 ID 任务以 BC-only 更强，OOD 的一部分视觉扰动受益于
BC+VG，而从训练起同时叠加全部 dynamics 目标会相互干扰，后期再引入才在该设置下改善。因而选择 WAM
不能只报告生成质量或 pooled success，至少应同时观察信息通路干预、ID/OOD 切片、目标梯度竞争和真实
action outcome；在紧 deadline、目标冲突或未来预测不可靠时，direct BC/VLA 仍合理。论文的 DROID 结果只是
真实采集数据上的离线动作预测，不是实机闭环或安全验证；真实环境和 controller 仍拥有动作提交权。
<!-- source-family:SF-2026-ARXIV-2609-24048 -->

回到前述 latent prefill / Future-KV 接口，它把成本从 pixel rollout 移到 latent prefill、cache 与训练监督，也新增两个不能忽略的边界。第一，latent register 被 future loss 或 teacher 监督，不证明它已学习 causal、control-sufficient dynamics；仍需 component ablation、action-conditioned outcome 与干预测试。第二，复用 Future-KV 可以降低重复计算，但 cache freshness 必须绑定 observation、camera、proprioception、action horizon 与 policy version；环境一旦变化，旧 latent future 不能继续授权剩余 action chunk。显式 video 在需要可视化审查时仍合理，纯 direct VLA 在 prediction signal 收益不足或 control deadline 极紧时也仍合理。

#### 动作的时钟比生成未来的时钟快

低频 latent 推理与高频动作也可以共享 attention，却保留两个观测时钟：slow expert 在稀疏更新点生成未来视觉、几何和 proprioception 的紧凑条件，并冻结其 KV；fast expert 在中间步读 fresh observation 和最近一次 latent 条件，不必为每个动作重做未来推理。部署改变两者的频率比，就改变了动作所读预测的年龄分布，应由混合更新间隔的训练支持并逐配置验收，不能把 cache 可复用当作预测仍新鲜。受限实验中更稀疏的 1:8 更新反而退步；future feature/训练期点云监督、slow prefill、cache 和动作生成都付费，attention 图或局部成功率也不授 physical truth。观测突变、延迟条件失准或 deadline 超界时，保留同步重算、direct policy、较短 chunk 和独立 controller，而非让旧 latent 继续批准动作。 [双频率训练与部署条件](https://arxiv.org/html/2601.05248v1)。<!-- source-family:SF-2026-ARXIV-2601-05248 -->

双时钟还需区分“动作能读到新观察”和“短促事件已被采集保留”。对持续、易辨的声音，固定音频窗口或ASR条件仍简单；若声音在两次查询之间结束并离开下次窗口，可让独立音频支路按到达顺序把短packet更新为episode内的有限状态，再在低频决策时融合窗口、状态、图像与proprioception。状态只能消费已到达的传感器边界，并在新episode清空；它保留的是可错的派生摘要，不是当前物理真值，也不直接改写正在执行的openloop chunk。另以接下来音频区间的离散codes监督当前latent，再由当前条件的flow head产生动作chunk，是训练与部署的另一处分责：未来codes用于训练，部署不必生成或读取真实未来声音。<!-- source-family:SF-2026-ARXIV-2603-16086 -->

[有限音频控制机制](https://arxiv.org/html/2603.16086v1)需要把采集覆盖、压缩保留、决策年龄与实际响应分别验收；触发后到达目标的规则不证明即时反应、无泄漏实现或安全中断。相同窗口/训练步数也不控制全部模型容量与费用，错误率分母及执行wrapper存在未闭合处，不采用其错误概率、唯一归因或更频重规划结论。视频合成音频、状态维护、辅助目标、推理/动作采样及真实传感与控制都付费，名义控制频率不能替代尾延迟；单麦克风重叠声、机械噪声、摘要失真或deadline不足时，应重新观测/校准，保留可靠持续窗口、短chunk/reactive policy与经验证的独立controller，不由记忆或预测目标自授动作提交权。

当 slow 条件来自远端旧图时，fast 分支还可以同时读取当前图像和生成该 latent 的原图：timestamp 用来从本地 buffer 找回 producer observation，让 adapter 以新旧观察差异解码当前动作，而非把旧 latent 单独当成仍有效的命令。训练随机化 delay 并上权动态/reactive 轨迹，可以支持这项有年龄分布的消费接口；但它另付原图 buffer、配对传输、adapter 和联合适配成本，timestamp 匹配只证明来源身份，不认证 freshness 或安全。受限导航中 Orin/远端 GPU 的双频率改善了 pose success，却未全面保持语言跟随，少量真机 trials 与人工延迟测试不构成普遍 VLA 鲁棒性。以下回退是系统要求：原图无法匹配、条件迟到或当前观测突变时，拒绝继续消费该条件，重算、缩短 chunk 或转经验证的本地/direct controller，而不是让历史 timestamp 批准动作。<!-- source-family:SF-2026-ARXIV-2602-13476 -->

#### 触觉是刚测得的、预测的，还是根本没有采到

触觉进入动作条件前，还应区分“传感器已有读数”和“当前接触使它值得参与融合”。持续拼接在固定任务中简单；另一条受限分支先按超过压力阈值的taxel数量提出二元contact flag，在保留固定token布局的同时关闭相应attention参与并归零embedding，接触后再开放当前触觉条件。它改变policy所读模态，不是预测未来触觉，也不是把未接触改写成未观察；threshold、sensor与时钟需要共同保存，contact flag不能签发夹持、碰撞或执行安全。<!-- source-family:SF-2026-ARXIV-2603-12665 -->

[TacVLA的局部消融](https://arxiv.org/html/2603.12665v1)说明持续注入触觉也可能在具体任务退步，按contact条件化可形成可比较的输入分支；有限短horizon和二元heuristic不授未知物体或全部遮挡鲁棒。固定token布局也不自动省去sensor、编码和模型计算，mask/同步、训练与实际闭环回归仍付费。压力漂移、漏触/假触或控制deadline失配时，应重观测、重校准，保留经验证的持续融合或vision/direct policy并交回独立controller，不让局部成功率替代真实反馈。<!-- source-family:SF-2026-ARXIV-2603-12665 -->

触觉条件可读还不等于policy已经学会接触后的纠错：成功示教很少覆盖卡住、偏斜与遮挡后的恢复。一条替代训练分支先让模拟器与真实controller响应、传感器的normal taxel统计共用可比接口，用混合示教获得可探索初值，再在仿真任务reward旁保留真实轨迹的监督anchor。训练critic可见的特权state不交给部署actor，接触flag也不替模拟保真或真实动作验收。

[TacCoRL的有限对照](https://arxiv.org/html/2606.11743v1)中，直接稀疏RL不能从base启动，而过强realanchor虽降低监督loss却压制真实控制改善；因此校准、初始化和anchor强度必须与实际反馈一起核。只对齐normalchannel、少量近刚性任务与单平台试验不覆盖shear、流体或未知接触，real数据量口径未闭也不能补成唯一recipe。数字孪生、标定、示教、仿真rollout与真实回归全付费；接触模型、传感器或任务支持失配时，保真实示教、较保守适配及独立controller/接管，不以模拟成功或小平均loss批准物理安全。
<!-- source-family:SF-2026-ARXIV-2606-11743 -->

未来监督还有一条实际进入动作条件的触觉分支，不能与训练后删除的辅助decoder混称。当前触觉读数与历史变化可以先预测短期触觉增量，再加回当前实测、作为action head的额外prefix；这里预测值是拟议未来证据，不是传感器已确认的接触。若早期训练让动作读取真实未来触觉、后期才切换为自身forecast，就同时改变了条件输入的producer与误差分布，必须单独验收这项交接，而不能仅凭预测MAE或完整模型success声称动作已能承受线上预测误差。

这种路线增加触觉encoder、forecast计算与课程训练成本；无forecast时融合结构也可能退化，故有无模块的成功率不能自动拆成各模块的独立收益。受限实机结果仍有暗光、clutter和接触失败，平均normalized taxel误差也不是安全或deadline证书；课程比例没有独立消融。预测失准、传感器身份变化或延迟超界时，应重估future horizon、缩短chunk或回退经验证的当前触觉/direct policy，真实接触观测与low-level controller仍拥有执行权。 [原文必要机制与反证](https://arxiv.org/html/2609.20980v1)。<!-- source-family:SF-2026-ARXIV-2609-20980 -->

预测触觉进入action prefix之后，还可把“预期怎样接触”和“此刻实际接触”交给不同速率的消费者：慢policy将当前触觉、短期预测的聚合特征及二者差拼接，用阈值接触标签训练的gate融合当前视觉/触觉并生成chunk；快支路则重新编码刚到达的单帧触觉，按时钟对齐已有预测latent，再结合TCP坐标的近期delta动作提出单步修正，按固定系数加到计划动作。单帧重复和最近邻上采样只是适配接口，不创造新的真实未来信息；快反馈也不是每步重做world-model规划。修正支路可从示教里“异常触觉回到经验正常范围”的恢复片段学习，但正常分布与接触阈值不是安全集或稳定性证明。[受限实机对照](https://arxiv.org/html/2603.19201v1#S5)支持这一预测—观测消费分支，却有门/长度消融口径冲突、部分任务与基线持平及生成视觉条件反退，不能由平均成功率授唯一因果。传感对齐、预测、四阶段训练和恢复校准均付费；单组件毫秒数与名义60Hz不认证完整响应deadline。预测年龄、传感标定或修正幅度失准时应停用该增量、重新观测，保留经验证的当前触觉/direct policy、短chunk与独立controller和安全层，而非让经验正常标签批准物理提交。<!-- source-family:SF-2026-ARXIV-2603-19201 -->

未来触觉还可以与视频、动作共同生成，而不是先完成一个 forecast 再把它加到 action prefix。一个条件分支把当前图像、proprioception 与触觉作为共同条件，为未来 video、tactile state 与 action chunk 设置独立噪声与各自 flow 目标，只在中间层交换兼容表示。触觉接口需同时保存 canonical hand region、有效节点和时间身份：未观察到某区域不同于观察到但无接触，模拟回放补出的力场也不同于实机读数。共同生成的未来接触只是 action proposal 的内部证据，不能晋升为已发生的物理事实；这条分支也不等于训练后删除触觉 decoder 的 auxiliary supervision。

joint stream 增加触觉编码、未来采样、共享 attention 与配对数据生产成本，不能只以当前触觉是否输入拆解其因果作用。受限实验中，归零当前触觉仍保留触觉训练与未来预测，成功率接近完整输入；若干外部 tactile 条件基线和具体任务还退步，单 seed 与不同训练来源不支持普遍增益。跨布局的重构误差必须按源归一化分别解释，真实机器人的可视化不替代量化闭环或高频 feedback 验证。当前路线仍在 chunk 间更新观测与重规划；触觉身份/预测失准、接触突变或额外采样超预算时，保留当前触觉/direct policy、短 chunk 与独立 controller，不由未来触觉生成自授安全。 [必要机制与反证](https://arxiv.org/html/2609.21449v1)。<!-- source-family:SF-2026-ARXIV-2609-21449 -->

共同生成还可只给不同query开放不同的模态边：让视频query不直接读取触觉KV，动作query仍可读取，再用触觉变化proxy给接触相关交互加bias。[Tactile-WAM的受限分支](https://arxiv.org/html/2606.26663v1)由此区别共享表示与谁直接消费触觉，训练用target proxy而推理从无bias起步、再读上一轮去噪预测，两者不是同份真实传感证据。阻断一条边不证明总信息隔离，动作/共同context仍可间接传递；mask单独的任务成功低于RGB-only，proxy与bias合拆也不认证独立收益，部分任务零成功继续保留。触觉采集/时间对齐、encoder/适配、监督和全部joint denoising均付费；proxy、标定或闭环质量失配时保当前实测触觉/较窄融合、RGB/direct policy与独立controller，不由RGB重建改善或future生成批准力真值、安全和跨本体普适收益。<!-- source-family:SF-2026-ARXIV-2606-26663 -->

### Training-only Foresight 不是 Persistent World State

World-model signal 不一定进入部署 critical path。若显式 future rollout 过慢，而 direct policy 又缺少 motion/goal-state structure，可以在训练期用 future feature teacher 与 point-motion target 约束当前 representation，部署时删除 auxiliary decoder，只保留被塑形的 policy latent。这样获得 predictive supervision，却不为每个 control step materialize future video。

辅助 future feature、tracking target 与 cross-attention 仍是训练 signal，不是持久、可修订或 action-conditioned 的 environment state。它们没有 observation owner、commit frontier 与 intervention contract，不能因为提升了 closed-loop success 就改称 causal world model。组件 ablation 可以证明 signal 在给定 benchmark 中有增益，不能证明 latent 已足以支持 imagined rollout 或安全决策。

该分支用训练 compute、teacher bias 与额外 token 换更轻的部署接口；pure direct VLA 在 deadline 极紧或 auxiliary signal 不稳定时仍合理，显式 rollout 在需要可视化审查时继续成立。作者结果绑定 LIBERO/RoboCasa/LIBERO-Plus、StarVLA-GR00T、8×H20 与给定 rollouts，不能外推为任意 embodiment。

删除未来预测 decoder，不等于把几何感知也从部署路径删除。另一条分支先按指令从各视角语义 tokens 选出对象相关部分，再与几何 encoder 的跨视角特征融合，以聚合 tokens 压缩空间关系；未来对象运动和深度只作为训练辅助目标，部署保留当前语义、几何融合与并行动作 chunk。这里必须分别声明对象身份、关系压缩和未来监督的消费者，不能把训练期 target 当成运行时观测，或把紧凑表示称为持久世界状态。<!-- source-family:SF-2026-ARXIV-2605-05126 -->

辅助 decoder 的删除省去未来生成，却仍支付在线几何编码、融合、动作预测，以及离线 tracking/depth teacher 和训练费用。更少 tokens 会丢细节，有限实机对照中进一步压缩也可降低成功率；预测的 actions/second 不是传感器闭环频率。小规模 rollout 与几何辅助消融只支持给定任务、视角和 teacher 下的选择，不认证物理真值或跨本体安全。身份/深度失配或延迟不合适时，保留完整观测、原 direct policy、短 chunk 和独立 controller，以真实反馈而非辅助 loss 决定执行。

训练期未来目标还可以先按运动事件选择，而不是均匀预测每帧。一个离线分支用动作速度平滑、gripper状态变化与短暂停顿找候选里程碑，再由VLM过滤重复或任务无关帧；这些帧是监督target，运动信号不等真实contact标签，过滤器也不拥有环境真值。先训练同一生成backbone预测这些视觉token，再把目标换成基于真实obs/action历史的action-token预测，迁移的是训练形成的表示，不必在线物化一条未来video计划。<!-- source-family:SF-2026-ARXIV-2603-12553 -->

[StructVLA的受限机制](https://arxiv.org/html/2603.12553v1)因此不能被写成线上生成subgoal已交给独立controller：实际部署返回actionchunk，离线筛选和两阶段训练仍付费，等action训练步数也不等总预算。事件proxy对关节式连续运动可能失配，短历史还会重复已完成动作；有限LIBERO/Simpler与每实机task10次不授普遍鲁棒或安全。目标、camera或闭环质量漂移时保留原均匀future监督、direct policy、较短chunk与已验证controller，以真实反馈决定继续，而非由预测里程碑授权执行。<!-- source-family:SF-2026-ARXIV-2603-12553 -->

未来监督更换 teacher 时，还要显式维护消费者的表示兼容性：一条受限分支先以单 teacher 对 policy 做 full mid-training，再为不同 frozen visual teachers 各训练专属 future prefix 与 LoRA，部署只用当前观测在这些 policy 分支间加权 latent，交给 shared action head，不运行真实未来或教师。仅增加 prefix 不等于冻结 backbone 已能消费新 teacher space；[FRAPPE 的同20k步对照](https://arxiv.org/html/2602.17259v1)中，直接 post-training 明显退步，mid-training 后只换 prefix 也低于原 mid-trained policy，配套 LoRA 才改善受测两任务。多路监督、适配训练及部署分支都付费：RDT-1B、RoboTwin 推理、单 H100、同5 denoising steps 时报告内存3.7→8.0GB、latency .214→.235秒；precision、推理 batch/concurrency 与 tail SLO 未披露，不是无成本扩展或 deadline 证明。平滑 gate 的非零权重也不证明各 expert 必有有效梯度或负载均衡，future alignment 不授因果世界状态/物理安全；teacher或坐标失配、动作退化或预算不合算时，回退原单 teacher/direct policy、短 chunk 与已验证 controller。<!-- source-family:SF-2026-ARXIV-2602-17259 -->

#### 用预测训练表示，还是让动作直接读取预测

训练期有用的预测stream，不一定应成为action head的额外条件。一个可诊断分支保留共享current-observation context，让motion与visual-feature目标分别通过隔离的stream训练；motion tokens可供action直接读取，visual-feature目标则只经训练梯度塑形共享backbone。应分别控制“删除这个监督/处理分支”与“保留它但改变action可见性”，不能把前者的收益自动转成后者的部署读取权。

MT-WAM的受限对照中，删除visual处理分支改变容量与目标，并降低整体成功率；另一个保持两stream、参数与目标的attention对照，仅让action再读visual tokens，也降低整体成功率。两种选择不是同义，单个Noise切片仍反向改善，未建立普遍禁用规律。额外copy tail、teacher targets和训练预算换来不生成future video的轻量路径，缓存只按当前replan重建；图像2D motion与feature监督不构成物理状态真值。分布变化、辅助目标冲突或延迟超界时，回退原direct policy/较短chunk或经验证的同步路径，以真实闭环结果而非latent预测分数决定动作可用性。[必要机制与反证](https://arxiv.org/html/2609.21474v1)。<!-- source-family:SF-2026-ARXIV-2609-21474 -->

未来监督还可作用于action velocity，而不只塑形视觉feature。一个受限分支在同backbone/noise下改变future-attention mask，以真实未来条件teacher与当前帧base的velocity差构造stop-gradient residual，以只消费当前条件的adapter预测residual；部分fine-tune还允许梯度经adapter回到live base，privileged teacher不更新。部署接口不读真实未来，不能把训练期信息当线上observation或持久世界状态。

这将特权未来信息换成额外训练前向、adapter和teacher bias，推理延迟近似不变不等于全生命周期零成本。有限PFD对照中直接fine-tune、shuffled future及adapter-only也有收益或退步，训练预算未完全匹配、adapter width的独立效应也未隔离，不能把所有增益唯一归因未来因果信息。future信号弱、额外训练不合算或adapter质量退化时，原feature辅助训练和direct policy仍合理。 [原文必要机制与限制](https://arxiv.org/pdf/2604.25859v1)。
<!-- source-family:SF-2026-ARXIV-2604-25859 -->

当人类视角动作由跟踪或retarget得到时，标签可靠性还可分别进入扰动与目标，而不让一个权重承担全部噪声处理：按dataset给出粗粒度prior，让低可靠action在joint visual/action flow中承受更强corruption，并另缩放直接action loss；视觉flow与future表示蒸馏保持各自目标。[EgoForesight的受限分支](https://arxiv.org/html/2610.31845v1)以读取clean真实future的EMA模块产生停止梯度teacher，student早层去对齐其晚层表示，部署却不读真实未来。Dataset prior不是逐样本错误概率，teacher也不是独立真值；更强加噪只在给定噪声假设下支持收缩解释，不能消除系统性retarget偏差。固定corruption后去掉loss降权几乎不变，个别任务与teacher后训练亦反退，组合收益不能全归downweight或future。全部动作制备/过滤、双流训练、teacher与回归均付费，有限数据比例的拟合不授普遍scaling law。偏差、future兼容或真实动作质量失配时，保留可信机器人标注、较简单噪声策略/direct policy与独立controller，不让可靠性prior或latent对齐批准动作真值和物理安全。
<!-- source-family:SF-2026-ARXIV-2610-31845 -->

训练期未来监督不必只塑形然后删除整个预测接口：当动作需要变化线索但显式video rollout过贵时，可保留一组只读recent/current观测的change tokens，让它们回归clean相邻未来latent差，并向停止梯度的future hidden target对齐。真实未来只供监督，不能沿attention前向进入这些tokens或action；动作可读取预测change表示，另一个geometry teacher的descriptor却可以仅经训练梯度塑形、部署删除。两个future目标和两种部署读取权要分别声明，不能由辅助分数给预测表示授物理真值。

[受限directed接口](https://arxiv.org/html/2609.31394v1)还阻断context/change tokens读取正在去噪的action，因此每次fresh observation的prefill可在action flow各步复用；这不是跨observation免费缓存。累计组件对照不隔离全部交互或总算力，替换geometry teacher和直接注入descriptor还有退步。额外监督、teacher缓存及context prefill仍付费，完整runtime优化的mean RTT不能作为单接口速度或deadline保证。Context、policy或观测变化即重建；辅助目标冲突、预测失准或延迟越界时回退direct policy、短chunk与已验controller，不靠latent预测签发physical commit。<!-- source-family:SF-2026-ARXIV-2609-31394 -->

## Action representation

表示选择首先决定控制器收到的是即时命令、未来序列还是几何目标，然后才决定用 token、连续向量或生成 latent 编码它。相同数组长度不等于相同单位、frame、控制模态或物理持续时间；先明确消费者，才能比较压缩、预测和训练目标。

### 单步 action

每轮只提一个动作，下一步就有机会用新观测纠偏。前提是传感器确实刷新了，且从采集到检查和下发来得及。若控制器每 20 ms 要一个新目标，每次重算却要 35 ms，串行地等一个、发一个就会漏拍。一次多算几步可以填补等待，但也把同一幅旧图的影响带到后面。

### Action chunk

一次产生 `H` 步动作：

```text
A_t = [a_t, a_t+1, ..., a_t+H-1]
```

预测长度 `H` 与本轮实际执行长度 `E≤H` 是两项选择。固定控制间隔 `Δt`、每条指令占用一拍且连续执行时，高层沿用这次决策的时间约为 `EΔt`。低层伺服仍可持续反馈，这里的开环是相对高层观测与重规划而言的。即便排程允许执行整块，碰到新障碍也能让 `E` 降为零。

#### 一份迟到的计划还剩几步

把红杯重现、确认位置 5.5 cm 的观测时刻记为 0。做个排程算例：四条候选指令依次是接近、对准、闭爪、抬起，下发时刻固定为 0、20、40、60 ms。约定只有到点才可下发，过时作废；这里的到达指控制端已经准备好下发，恰好到点也来得及。数的是候选槽位，不是假定实物能在一拍内完成这些动作。

从 0 开始编号，若准备好时已过 `d≥0`，第 `j` 条还来得及的条件是 `jΔt≥d`。所以先向上取整得到最早可用编号 `ceil(d/Δt)`，再算剩余数 `max(0, H−ceil(d/Δt))`。35 ms 到达要跳过前两条，还剩 40、60 ms 两个槽；65 ms 到达一条也不剩。虽说四拍能覆盖 80 ms，最后一次**开始**的机会在 60 ms 就过去了。

剩两个槽为什么还可能一条都不发？如果等待时没有别的控制器完成接近与对准，让夹爪停在 4 cm，照发“闭爪”会落空。只有旧队列已衔接到正确位置、实测反馈与当前许可仍满足，40 ms 才能考虑闭爪；若未确认夹持就不能续发抬起。**丢弃过期前缀不会补上前缀本该造成的状态变化。**

若任务允许重定时，改变的是“每条指令只能按原绝对时刻开始”。例如把尚未执行的整段移到 80 ms 起步，才会有 80、100、120、140 ms 这组新槽。原观察并没有跟着变新。要重新确认杯子、夹爪与有效期限：若夹爪已从 4 到了 5 cm，杯心仍在 5.5 cm，则还差 0.5 cm，不能把原先的 +1.5 cm 再走一遍。若还要压缩时长赶回原截止点，连速度与加速度也得重新验算。没有重定时许可或无法确认现场时，应放弃这份提案，按已验方式等待或停止并重新观测。

#### 哪些动作值得连续交给低层执行

除了选择执行几步，还可以切换动作接口：较自由的移动段用稀疏目标位姿，让已有低层控制器闭环跟踪；接触等需要密集反馈的阶段则让策略直接给逐步动作。切换也带来一个训练问题：部署时如果误选逐步接口，那个分支是否见过同类状态？[HYDRA v1](https://arxiv.org/html/2306.17237v1#S4)在稀疏段的原示教状态上，用 waypoint 控制器生成额外的逐步动作标签；不在密集段重标，不将计算出来的动作记成实际走过的新轨迹。原版的三 seed 对照按各自最佳 checkpoint 比较；它支持受测条件下为备用分支补监督，不证明跨机器人或真实动作许可。模式标签、动作单位、控制器和执行停止条件要一起保留；切换不可靠时可重新观察，采用已验短动作与低层路径，而不是让训练标签代替闭环检验。<!-- source-family:SF-2023-ARXIV-2306-17237 -->

除了每次预测一串连续动作，也可以先从同一动作接口的轨迹构造可复用的宏动作词表。[Subwords as Skills v1](https://arxiv.org/pdf/2309.04459v1#page=5)先聚类单步动作，再沿轨迹用相邻片段的观测位移统计选择合并、去除冗余。高层策略选择一个词，低层再按原动作接口展开；相比始终预测同长度的动作块，这把可变长的候选集合提前放到了数据制备阶段。词表不一定覆盖低频但必需的动作；同一组动作在新状态里也未必产生原来观察到的效果。应分别验词表的覆盖、实际执行前缀和重观测后的纠正；实际执行前缀 `E` 不得超过词长，仍受低层许可与停止条件约束。<!-- source-family:SF-2023-ARXIV-2309-04459 -->

误差可能怎样随这段时间累积，可以用一个局部模型说明。若在声明的工作域、相同参考动作下，一步误差满足 `e_{j+1}≤L e_j+δ`，其中 `L` 限制状态误差的传播，`δ` 限制单步模型失配与扰动，则反复代入得到：

$$
e_j\le L^j e_0+\delta\sum_{i=0}^{j-1}L^i.
$$

当 `0≤L<1`，持续扰动带来的那一项不超过 `δ/(1−L)`，所以延长一拍不必总按最坏线性增长估计。`L=1` 时上界是 `e_0+jδ`；`L>1` 时，上界中的初始误差项按 `L^j` 放大，但实际误差未必增长。例如单步误差每次减半，也满足 `L=2、δ=0` 这条较宽的界。真实接触切换可能根本不满足这份统一局部界，不能据此算一个通用安全 `H`。它解释的是为什么长 chunk 省调用却增加陈旧状态暴露，以及为什么缩短执行前缀、重新观测与低层接触修正要一起比较。

动作序列还须声明每个delta持续多久，而不只给固定H个位置：将估计的三维位置与帧时间编码为感知条件，同时让action head预测运动增量和相应duration，可把时空表示接到明确的动作时间接口。[VLA-4D的有限模拟分支](https://arxiv.org/html/2511.17199v1#S3)仍依赖估计geometry和人工时长监督，history、预训与新head同时变化，不能把整栈收益全归第四维或称已标定物理世界。Duration的单位、时间原点、示教标签、动作坐标与controller消费规则须共同保存；预测时长不是实际执行deadline，也不保证时长内可达。几何提取、多帧编码、标注/两阶段训练和完整闭环回归都付费；几何、时钟或执行支持失配时，保固定已验控制周期、短chunk重观测及独立controller，不由时空feature或更高模拟成功率批准真实安全。

<!-- source-family:SF-2025-ARXIV-2511-17199 -->

一个chunk内部也可按body依赖分阶段提出，而不为各部位各训一套policy：共享action expert先产生locomotion/head，再加入waist，最后共同细化whole-body；供后级读取的KV应来自前级完成的clean action重新编码，而非其noisy中间态。[受限humanoid消融](https://arxiv.org/html/2610.26584v1#S3)中，训练/部署都删cache会退步，只在部署删掉则出现不安全动作；train时GT cache、部署自产cache的差异仍需验收。最后stage才拥有候选chunk，前级不直接驱动执行。额外stages、clean re-encode和更长attention计费，相同denoising更新数不是同compute；conditioning或闭环支持不足时保单stage、短chunk及可信低层controller，不由10次milestone评分签发一般安全。
<!-- source-family:SF-2026-ARXIV-2610-26584 -->


另一条 whole-body 分支一次去噪提出未来 state 与 joint targets，再由读取 latest proprioception 的 inverse head 单独跟踪；分布生成与低层当前反馈不是同一消费者。[DiffWBC 的受限接口](https://arxiv.org/html/2610.41354v1)可按 body-group mask 的 cost 调整 noise，以改变下一份计划；mask 只限定直接改动位置，不保证跨部位耦合后其余身体保持不变。另加 learned-world-model projection 是独立修正，应另验闭环，而不由更贴近 reference 自动批准动作。

多 noise 计划的 dispersion 只能提出 failure probe，不是真实失败概率、接触或安全证书。Steering 的受测 20.3ms 已超过20ms周期，projection还增加费用，局部 repair也可能反退；计划生成、全部 steering/projection、inverse跟踪训练和真实闭环回归均计费。支持、spread判别或周期预算失配时，保原无引导计划、较短 chunk、最新观测与可信 controller/停止，不从单步 diffusion 名称签实时 whole-body 执行。<!-- source-family:SF-2026-ARXIV-2610-41354 -->

Chunk内的读取依赖也可主动削弱：各动作只读共同视觉/语言条件而不读先前动作，能减少自回归错误沿chunk传播，却可能失去相邻动作的连续约束。[RynnVLA-002首版](https://arxiv.org/html/2511.17502v1#S3.SS3)在模拟中检验此mask，实机离散路径却出现抖动/失败，再另训并行continuous Action Transformer；这不是任意旧checkpoint无损改mask，也不证明连续输出天然安全。Mask、离散/连续head、共享world/action训练目标、wrist/state与chunk物理时间须共同保存，更多未来监督不取得部署新观察。联合训练、额外head/图像编码、全部chunk生成和真实闭环回归都付费，chunk归一频率不等完整控制deadline；连续性、传感支持或预算不合时，保较短chunk、原受训依赖与真实重观测，由独立controller验收而不凭模拟成功率放行实机。

<!-- source-family:SF-2025-ARXIV-2511-17502 -->

chunk 可以隐藏 inference latency、提高动作平滑性，却扩大 open-loop exposure。环境在 chunk 中途变化时，剩余动作可能已 stale。

#### 重算未发的后缀，和用新观测中断执行

缩短每轮等待也可以靠续用上一轮尚未完成的去噪。[TEDi Policy 的受限模拟对照](https://arxiv.org/html/2406.04806v1#S3)给动作缓冲的各段分别保存去噪进度。靠前的一段先达到原采样器的终点，只将该段交给执行器；缓冲向前移，尾部加入新的噪声，尚未交付的后缀和各段进度留给下一次更新。收到新观测后，模型用它继续去噪，但保留的提案仍可能带着旧观测的影响。每段物理位置、已有观测、噪声时刻和计划状态须对齐。训练也须覆盖同一缓冲中同时出现不同噪声程度的情形。少算的去噪步只减少局部提案时间，初始缓冲、状态维护与实际闭环检查仍付费。若新观测表明旧提案已不再适用，应丢弃余尾，用最新观测和原短动作块重新提案，执行仍由独立控制器检查。<!-- source-family:SF-2024-ARXIV-2406-04806 -->

在同一 chunk 交给执行器之前，还可以先用同步 flow matching 生成全部动作，再把较低相对分的位置重新置为噪声、保留其他生成值作为上下文，进行第二轮局部生成。模型须以随机已知/未知 action subsets 和各位置的 noise-time 条件联合训练；仅训练全未知输入后直接切到混合输入，并不保证会修正。[AsyncVLA 的受限消融](https://arxiv.org/html/2511.14148v1#S3)支持这个训练与消费接口，却不把训练中已知GT动作等同部署中的自产动作，也不让“asynchronous”暗示已经取得执行后的新观察。选择器回归同chunk内GT动作误差经min/max归一后的伪标签，读出的是相对误差而非可行性或安全概率；全错chunk仍可能有最高分，阈值亦不能替代controller。不同mask数、预训数据和模拟人口限制组件归因，部分任务仍反退；rater制备/驻留、联合训练和两轮去噪全部计费。方案内时间占比不等相对单轮的净开销，完整attention/cache有效条件未闭时不得承诺精确复用或实时加速。条件支持、最新观察或周期预算不足时，保留完整重算、短chunk/重新观测与可信低层controller，不由局部成功或一次自评批准物理执行。<!-- source-family:SF-2025-ARXIV-2511-14148 -->

Action chunk 的物理时间顺序还应与训练时的 reveal order 分开。固定部署仍按 left-to-right 产生动作时，可以在训练辅助目标中随机给定已知 action subsets、保留 chronological prefix，再预测其余位置；physical-time embedding 保留动作身份，content 按采样 reveal rank 的非严格≤边界、query 以严格<边界限制，防止目标从自身泄漏。[PermVLA 的受限等 compute 对照](https://arxiv.org/html/2610.04659v1)检验的是这种 CAP 训练正则，不是 chain rule 新发现，也不是部署任意重排行动。Order agreement 可由独立 slots 平凡实现，不是控制真值；参考主要为单 seed，改 horizon 的结果不能拼成 CAP 归因，M4／K8 与 diffusion 扩展的反侧及缺匹配控制仍保留。Subset／mask构造、训练与全部闭环回归计费；因果mask、chunk质量或预算不合时，保留普通 LTR 训练、短chunk与真实反馈，不能让训练顺序一致性签发动作安全。<!-- source-family:SF-2026-ARXIV-2610-04659 -->

较长 chunk 也可以边执行边检查，而不只能固定短周期全部重算：计划时保留预测 future、动作与指令，执行中让小 verifier 对照最新真实 observation，低于配置阈值便重新规划。预测只提供预期，真实新观测才提供偏离证据；verifier 分数不是校准概率，更不是 controller 的安全许可。[FFDC-WAM 的有限对照](https://arxiv.org/html/2605.06222v1)用0.5阈值和部分人工 corruption 负例，不能覆盖所有真实失败；其一次缓存又允许 future tokens 读取更新观测的依赖尚需实现澄清，不授任意 mask 下 KV 精确复用。长 chunk 训练本身与基线不同，真实两任务的成功提高也伴随比短 chunk 更多调用与时间，不能把收益全归 verifier 或宣全费用下降。WAM、verifier、观测与重规划都付费，失配时缩短 chunk、重建计划状态并回真实闭环/独立 controller，不让预测一致代替物理提交。 <!-- source-family:SF-2026-ARXIV-2605-06222 -->

另一条反馈分支不先生成整段未来画面，而在冻结policy旁训练小预测器，提出当前动作应带来的视觉特征变化，再与真正到达的观察比较。[受限预测误差控制分支](https://arxiv.org/html/2607.01804v1#S3)让偏离分数提议截断未执行的chunk，并在下一次生成中通过同一预测器，对首动作相关的flow velocity作局部梯度引导；检测与修正因此共享一份可错的后果模型，而不是报警已证任务失败或修正已恢复原任务。相对阈值/持续条件须按真实在线状态实现验收，印刷口径未闭不补成确定性控制recipe；重入误差带只表示该监测器的恢复定义，不等接触、目标成功或物理rollback。局部引导仍可弱于只截断/原policy，调用次数效率也不能抹去增加的完整walltime。预测器/任务监督、所有观察编码、监测状态、重规划与梯度及独立闭环回归均计费；分数、后果模型或deadline不合时，关闭引导、缩短chunk并真实重观测，交已验controller/人工停止，不让self-consistency自授继续执行或安全恢复。
<!-- source-family:SF-2026-ARXIV-2607-01804 -->

无须先有预测器时，也可用本体位移小且离目标远作停滞线索，再由RGB-D/分割与任务阶段形成几何cost，提出历史低cost点和下一批waypoint。[AFI的有限分支](https://arxiv.org/html/2512.07472v1#S4)只把这种线索交给干预器，不证明停滞来自模型记忆，也不保证不会误挡等待或受约束接触。历史EEF位置不是完整joint、gripper与物体状态，回到它不等物理rollback；原方法逐waypoint实际导航、读新观察再采VLA候选，不能把这段探索改写成无状态变化的虚拟搜索。低SAFcost/FK轨迹只支持当前几何proxy，目标附近障碍豁免不授接触安全。Stage/深度/坐标、历史状态、触发阈值、候选行动和controller须共同保存，分别验误触、任务成功及全部行动/观察预算。极端位置仍大量失败，更多waypoint亦可反退，模块均时不包含所有候选移动。全部VLM/分割/标定、field、回退与候选动作/重观察、多次policy和独立接触回归均费。几何、状态恢复或时限未核时，保短chunk/重观测、较窄候选与可信controller或停止，不由低cost批准安全可逆恢复、零误触和完整实时SLO。
<!-- source-family:SF-2025-ARXIV-2512-07472 -->

中途新接触也不一定要求重跑视觉主干：慢视觉更新可同时缓存任务/历史 memory 与 base action chunk，让较快 tactile editor 读取二者、最新触觉和真实 elapsed time，只为尚未执行的有效位置提出 residual。[T-WLA 的受限接口](https://arxiv.org/html/2610.28814v1#S3)每轮都相对原 cached base 修正，而非不断累加上一轮 residual；训练用的未来图像/压力预测又不进入部署控制。它假设视觉间隔内 base 仍有意义，错计划或未接触时触觉不能保证救回；人手预测改善、有效更新频率与有限机器人成功率也不是同一安全结论。同步标定、memory、触觉/editor训练和完整闭环费用均计入；base 陈旧、触觉缺失或 deadline 不合时保留原动作/零修正、短 chunk、视觉重规划与可信低层 controller，不让局部 residual 自行批准物理提交。<!-- source-family:SF-2026-ARXIV-2610-28814 -->

快触觉修正还可以先声明一个受限的旋转载体，而不把RGB触觉图直接旋转就当物体在手中转动：用已标定的接触几何将颜色与像素位置映成normal field，旋转时同时变换采样位置和法向量的平面分量，再由等变网络提出相对姿态，右乘到基座动作的局部frame。[一条受限残差分支](https://arxiv.org/html/2511.07381v1#S4)把sensor重构、角度读出和动作消费分开；固定光照的RGB不天然随几何共转，重构误差、接触压力/滑动和遮挡也会破坏理想作用。实现的有限C8与连续SO(2)不同，双角输出又只辨轴向模π：其群表示、逆角解析与残差wrap必须匹配，限制目标落在半圆并不限制整段机器人轨迹或证明无碰撞；平面/对称接触还可能根本不足以唯一确定方位。须保存sensor/标定、接触支持、object对称类、finger/TCP/world frame、base chunk与最新触觉年龄/比例gain，并验证修正相对原计划还是已修动作、仅作用未执行部分；原式未闭时不补通用稳定控制recipe。全部校准球数据/重构训练、角度监督与增广、基座示教/flow采样、快支路和独立新姿态/原任务闭环回归都付费；接触、坐标、wrap或deadline不可信时停用残差、重观测，保原policy/短chunk和独立controller，不由单姿态训练、几何等变或较小角误差批准任意接触零样本泛化、实时与物理安全。<!-- source-family:SF-2025-ARXIV-2511-07381 -->

视觉与触觉也可在动作执行前按不同预测尺度分工，而不只在执行中用真实触觉修正缓存计划。视觉后果需看得较远才能区分目标时，可先让候选动作通过学得的多模态 dynamics 展开，用解码后的视觉后果选择全局 mode，再仅为选中计划的短前缀局部加噪、按预测触觉与阶段文字目标的相似度引导去噪。[受限三任务对照](https://arxiv.org/html/2606.14981v1#S4)把长程视觉排序与短程接触 refinement 分开，避免把不同时间尺度的两个 reward 直接归一求和；但近 anchor 的先验只是偏好，不是保持原 mode 的硬约束，latent cosine 也不是标定力或动作安全证书。阶段切换、world-model 累积误差和触觉预训练支持会共同影响选择；只有触觉评分省去解码，视觉 rollout、评审与短程梯度仍有费用，额外训练和所有候选都须计入完整控制预算。局部成功率与单次推理均值不授未知接触、精巧手或 tail deadline；预测、阶段或执行预算失配时，保留真实新观测、短 chunk、直接视觉/触觉策略与已验 controller，不让预测最优候选越过物理提交边界。
<!-- source-family:SF-2026-ARXIV-2606-14981 -->

#### 动作的物理时刻和任务阶段可能先后过期

固定序号的 action chunk 隐含观测和执行都落在同一时间网格；当多模态 capture 间隔、measurement delay 或推理时间变化时，相同 token 位置便不再代表相同物理间隔。可让观测保留各自 capture time，让 action token 查询预计 execution time，再以 time-aware rotary position 将 pairwise elapsed time送入attention，内容表示不必直接加时间向量；训练的 temporal randomization同时保留原timestamp，使时序变化可被解释。[Chronos 的有限对照](https://arxiv.org/html/2610.13929v1#S3)中，无显式时间的增广在多传感任务反而退步，RoPE也非所有nominal条件最优。异步执行仍需估计延迟、丢弃已过执行时刻的动作并由controller验收，当前fixed action rate不证明任意控制频率迁移。时钟/传感标定、增广训练、估计和完整控制链均付费；时间失真或deadline无法验收时，保留固定网格同步、短chunk、重新观测与可信controller，不让查询时间代签真实执行或安全。<!-- source-family:SF-2026-ARXIV-2610-13929 -->

阶段目标还会给 chunk 的训练标签带来另一条边界：一个固定长度示教片段跨过 milestone 后，后续动作已经属于下一阶段，不能仍把它们解释为旧 goal 的动作目标。一条受限训练分支把旧阶段后的 ground-truth target **zero-pad**；若在 terminal window 中随机改用下一阶段 goal，则同时将 stage label 改为下一阶段，避免按旧阶段边界继续 zero-pad。这绑定的是 goal、stage 与 target-padding 的监督身份，不是让后缀完全不参与 loss，也不是在部署时作废 stale suffix 的运行时规则。<!-- source-family:SF-2026-ARXIV-2602-10983 -->

零动作 target 也不证明机器人会真实停止或保持安全；预测 goal 的空间偏差、阶段标注与实际 interaction pattern 都可能使训练条件失配。[GoalVLA 的受限对照](https://arxiv.org/html/2602.10983v1)没有隔离 zero-padding 与 goal-offset/relabel 各自的因果收益，basic 设置还有成功率退步，world-model 训练、goal 生成与 action policy 成本亦需分账。阶段标签或目标不可信时，重新观测并缩短 chunk，保留原监督、reactive policy 与已核 controller；不能由结构相似的 pick/place 任务结果授权开放环境或跨 embodiment 的物理提交。

阶段边界还可以由策略随动作共同预测的连续进度提出，而不只用固定chunk末端或生成目标图判断：按示教primitive里程碑分配区间，在段内按时间插值，并把接触后的撤回完成才标为旧阶段结束，减少刚触碰即切换造成的漂移。[受限长程装配分支](https://arxiv.org/html/2607.01212v1#S3)以progress阈值及历史模式切换子任务，切换时清空相关buffer；除连续两次高分，它也允许当前高分、前两次低分并存在更早高分的分支，所以不能把此gate写成严格相邻确认或真实完成证明。Progress、subtask条件和边界定义联合改变，固定动作primitive与模拟器的磁铁/pose-reset、两阶段替代焊接都限制归因；实机另用100示教训练、15整任务rollout，不是零样本sim-to-real。进度标注、模拟制备、策略训练、历史状态/重置及完整物理回归均付费，分段单独成功率亦不能相乘为episode成功。进度、阶段/缓存身份或真实接触不合时，重新观测、缩短chunk并保显式primitive与独立controller/人工接管，不让高progress签发动作许可与实体安全。<!-- source-family:SF-2026-ARXIV-2607-01212 -->

阶段结束还可能依赖持续累积、但当前图像几乎不变的物理量：可由带时间的力/本体反馈维护流量与累计量 belief，再预测执行既定撤回动作后仍会发生的尾量，以两者之和提出提前结束；阶段切换同时使旧 chunk 失效。[FlowVLA 的受限倒液对照](https://arxiv.org/html/2610.29692v1#S3)把目标比较与量估计分开，电子秤只作离线监督，不让 belief 变成传感真值。尾量依赖具体撤回轨迹、液体与标定，完成试验内的质量误差也不能代全尝试成功率；新容器另训并非零样本。传感/标签、observer、尾量与完整策略训练均付费；反馈或后效模型失准时，缩短 chunk、重新取证并回已验反应式控制/停止接管，不用预测达量批准物理安全。<!-- source-family:SF-2026-ARXIV-2610-29692 -->

#### 看得到后果、改得动策略和估得准价值

Action chunk还改变了“表示可解码”的对象：当前观测中的量可由固定probe读取，但执行一段动作后的量应写成ψ(Fu(x))，测量方向会随候选动作u变化。受限control-affine系统可用action path的signature记录有序作用，再与state的Lie-derivative系数组合成action-conditioned linear probe；uniform逼近依赖可达域、解析性、有界控制和足够短horizon。它是可构造表示的存在结论，不证明真实视觉state可识别或预训练VLA已经学到该坐标，扩大signature阶数也要付表示/计算费用。

[线性steering的条件分析](https://arxiv.org/html/2609.30996v1)还另要求actionchunk policy属于signature exponentialfamily、表示是其naturalparameter，且未来量由exact probe表达。沿该state特定方向tilt，期望量的导数是其variance，所以单调不等线性增长、任务成功或安全；有限候选还会饱和。能解码一个量不自动允许改变任意hidden坐标来控制它，finite probe误差及实际diffusion/flow policy是否满足这套几何仍须另验。原oracle模拟中的障碍未进成本，不能签发避障；无法确认几何/状态或预算时保留经过闭环验收的普通actionchunk、短horizon重规划与低层controller，而不让probe取得physical commit权。<!-- source-family:SF-2026-ARXIV-2609-30996 -->

表示中能读出危险，还要另验该证据是否对动作有足够影响：可在相同 ego history 与场景下配对加入/移除障碍，分别测危险可读性、原 policy 的动作变化，再用精确外部约束检查冻结生成器是否表达得出所需反应。[有限驾驶对照](https://arxiv.org/html/2610.28184v1)中，直接在 flow 采样时约束停止位置能改变同一候选池原本救不了的轨迹，但这个 oracle 试验只隔离执行侧可表达性，不交付自动安全。部署信号还必须分别验是否触发、距离/尺度是否足够准确，以及是否真是阻路危险；可检测车辆不等能区分停住的障碍与正常前车，换 render 域也会使 gate 失效。合并 CoT 提醒可能多抓危险，也可能误停，footprint intrusion 下降还可能来自驶离可行路面或根本不前进。读出训练、采样引导、标定与闭环回归均付费；几何、停止距离、域迁移或 deadline 不可信时保留短 horizon、真实重观测与独立低层安全 controller，不由模拟零接触、可读 reasoning 或额外局部采样开销签真实道路安全。<!-- source-family:SF-2026-ARXIV-2610-28184 -->

Action chunk不只改变执行频率，也会改变价值函数应消费的对象。若critic只读取首action，却用离线记录的后续奖励作n-step target，后续行为与当前policy不一致会进入目标；另一分支让critic读取整段实际动作，把相同段的奖励交给该chunk，再在下一边界选择下一chunk。[Q-chunking的有限对照](https://arxiv.org/html/2507.07969v1#S4)用flow行为先验和best-of-N或受约束单步policy保持时间连贯，不能将这一条件分责扩成任意估值无偏：近似critic、行为覆盖与bootstrap仍会错。离线/在线训练、N候选、critic ensemble及真实闭环均计费，固定h需任务调节，高频反馈必要时较长开环chunk反而不合适；价值支持、预算或环境变化失配时，保单步policy、短chunk与独立controller，不由样本效率批准执行安全或净墙钟加速。
<!-- source-family:SF-2025-ARXIV-2507-07969 -->

也可以在相反方向改变价值函数的查询单位：不合并多个环境动作，只拆开**一个环境动作**。[Q-Transformer](https://arxiv.org/html/2309.10150v1#S4) 把各维离散成有序分量，用已选分量查询下一维的价值。同一动作内的价值回传不推进环境，不领取新奖励，折扣为 1；选定最后一个分量后，才接真实的状态转移、奖励和环境折扣。这样不用一次枚举所有维的组合，但要多次串行查询，分桶误差和离线轨迹覆盖也能损害选择。它不同于上面的跨动作 chunk，也不把动作 token 当成已经执行的物理命令。分量价值不可靠或超出控制时限时，保留已核验的整动作策略与独立控制器。<!-- source-family:SF-2023-ARXIV-2309-10150 -->

表达力强的policy也不必直接承受Q梯度：让base持续以imitation目标学习，再由小Gaussian edit提出有界动作修正，从原动作和修正动作的候选中取Q较高者；同一on-the-fly选择还进入TD backup，而非只在真实探索时用。[EXPO的受限消融](https://arxiv.org/html/2507.07986v1#S4)支持这份职责划分，base并未冻结，edit幅度边界亦不是物理安全域。它依赖prior足以学出有用行为，窄示教会失败；base、edit、value共同训练与每个batch的多候选都付费，样本更省不等推理或训练更快。先验、Q误差或控制时限失配时，保原imitation/较窄修正、直接受训policy与独立controller，不由候选最高Q批准动作正确或任意探索稳定。
<!-- source-family:SF-2025-ARXIV-2507-07986 -->

连续policy的采样预算还可以通过训练目标改变，而不只在部署任意少走积分步：用Q加权的flow目标拟合改进动作分布，再比较多步训练后单步求值与训练、部署均单步的MeanFlow分支。[FPMD的受限控制对照](https://arxiv.org/html/2507.23675v1#S4)把训练NFE与动作求值NFE分开，最优确定policy的存在不证明有限学习器已达到零方差或最优。单步误差的方差界依赖理想flow及独立采样等条件，收缩假设亦不由有限SGD自动满足，不能补成通用单步等价recipe。Critic、目标重权、探索/候选选择与积分日程须共同绑定；多步训练和全部Q候选、环境交互/回归均付费，Ant局部JIT均时不替完整机器人deadline。价值估计、单步质量或预算失配时，保较多积分步、普通连续policy与可靠controller，不由一NFE批准最优动作或物理安全。<!-- source-family:SF-2025-ARXIV-2507-23675 -->

#### 如何把执行方式和本体约束写进候选

同一任务目标还可能规定不同的执行方式：放到同一位置，不代表抓取部位、移动路径或最终朝向可以互换。一条受限表示分支先在普通动作上训练较粗的码本，再固定粗码本和量化器，为细粒度执行示教学另一组残差码；共享 encoder/decoder 仍继续适配，因此固定码本不保证粗层表示或动作函数严格不变。语言模型监督生成目标层与执行层的文本及动作码，最终合并两层码交给同一个 chunk decoder；这里划分的是表示与监督职责，不是给两层各授一个物理 controller，也不由可读文本证明动作忠实。

[有限 KineVLA 对照](https://arxiv.org/html/2603.17524v1)把任务完成与指令中的执行约束分开验收，随机或错配 reasoning 的干预有助于检查这条条件路径，但配对对比损失与文本相似度不认证语义解耦或物理安全。语言方向绑定外部 camera frame，模拟末端 pose 与实机 joint action 又是不同消费坐标；示教/标注、两阶段 codec、额外文本与动作 token、LoRA 及闭环控制均付费，局部 inference time 不能作为 deadline。仅有受限桌面任务证据，严格 goal-invariance、当前新增目标配方和跨本体无损不采用。标定、约束遵守或预算不合格时，保留原单层码或直接 action policy、短 chunk 重新观测与可靠 controller，不用目标已完成掩盖执行方式错误。<!-- source-family:SF-2026-ARXIV-2603-17524 -->

不一定要让生成头直接输出动作码，也可把运动学轨迹及其控制序列组成显式候选词典：当前视觉语言条件产生查询，动作编码器读取整份候选集合，再以匹配分数选一条绑定控制。这把动作支持从固定分类头移到可替换词典，却没有取消监督对齐与执行资格；[VLA-R的受限分支](https://arxiv.org/html/2511.12405v1#S3)以五步控制对应六步平面位置/朝向轨迹，按邻近轨迹及控制均值构造代表项。编码器在候选之间做self-attention，因此增删词典会改变原候选表示，不能把旧embedding当永久独立key，或由更密词典自动推得更好动作。

词典版本、本体运动学、坐标/yaw周期、horizon与控制时钟须共同验收，轨迹均值通常也不等于平均控制的运动学rollout；这些是采用时应核的绑定责任，不是作者实机已失败的证据。有限Jackal户外探索与定性词典换装支持比较这个替代接口，不证明另一个Ackermann实物平台已获验证、任意词典无需适配或真实驾驶安全。冻结感知仍付前向费，全部候选编码/刷新、标注训练、匹配及独立闭环回归也计费；遇障事件量不等同暴露成功率，局部训练时间不是控制deadline。候选支持、匹配或执行失配时，保原已验词典/直接动作policy、较短horizon与独立controller，必要时重新观测、停止接管，不由检索高分批准物理提交。<!-- source-family:SF-2025-ARXIV-2511-12405 -->

部分动作约束也可成为与完整 action 共用的接口，而不是为点、朝向和轨迹分别增加控制头：将参考写成任务 progress × Cartesian action scalar 的表格，以 binary mask 区分“未指定”与“指定为零”，局部 progress window 再与视觉/本体状态共同条件化生成器。二维点或 flow 须先映到动作坐标，progress 也不是物理时钟；compatible mask 可组合，不意味着重叠冲突已获求解。[MAP 的受限方法与对照](https://arxiv.org/html/2610.23002v1)支持这个部分约束接口，未证明任意新约束或跨本体无损。<!-- source-family:SF-2026-ARXIV-2610-23002 -->

这里必须区分三层：soft conditioning 影响采样倾向，逐去噪步覆盖已知值及最后 clean overwrite 可严格约束生成 command 的坐标，真实机器人能否跟踪、无碰撞并完成任务仍由物理闭环验收。原对照中 hard overwrite 降低约束误差却降低任务成功，不能把数值满足当免费质量增强；其 CE 以约束到轨迹任一点的最近距离计，也不检验指定次序或到达时刻。参考制备/标定、mask/progress 训练、采样与控制全付费，late constraint、冲突或观测漂移超出支持时，保留普通动作 policy、显式 waypoint/短 horizon 和可信 controller，不让 mask 越过 safety envelope。

跨机器人复用动作数据时，还要把记录下来的 controller command 与机器人实际达到的位姿变化分开：同一个 Cartesian command 在不同本体、同一本体的不同硬件，甚至不同负载或增益下，都不一定产生相同位移。可让 policy 学习轨迹中实测的 end-effector state delta，再由目标机器人的轻量 adapter 将期望位移映成该机器的 control command；先用校准轨迹拟合，再以新观测到的实际位移更新 adapter，而不是把未达到的期望位移当已执行标签。[SPACE 的受限真机对照](https://arxiv.org/html/2606.24049v1#S4)支持这条几何监督与本体控制接口，但位移相同仍可对应不同接触力，Cartesian delta 到其他控制模态的转换也未验证。校准、在线适配、policy训练与完整闭环回归都付费；动力学非线性、力控制或标定超出支持时，保留目标本体示教、短horizon与可信低层controller，不由几何可共享批准通用迁移或物理安全。

<!-- source-family:SF-2026-ARXIV-2606-24049 -->

另一种减少跨本体映射压力的办法，是让采集工具本身成为部署末端：人手持与机器人安装同款夹爪和腕部相机，用工具坐标记录状态与目标，而不从人体关节逐一映射机器人关节。[AIRoA0 的受限共同接口](https://arxiv.org/html/2611.03815v1#S4.SS2)把每个未来夹爪 pose 写成相对本次 query 时测得 pose 的目标，两个手的相对状态也不依赖某个 robot base。这样可在特定工具/视角与控制映射成立时放松新采集 robot demonstration 的要求，而不是取消标定、可达性与目标机器人的跟踪验证；同一个相对目标不保证不同 arm 的接触、延迟或动力学相同。每次参考更新后，buffer 中目标与真实测得姿态、阶段和已执行前缀仍须一致，独立 target 也不消除状态估计或物理跟踪误差。

这条路径仍需要目标任务的手持示教和后训练，局部腕部视图还增加进度歧义与近期实测 motion 的消费责任；预测阶段或历史摘要不能成为外部完成事实。所测“零机器人数据采集”也不表示所初始化的公开 foundation checkpoint 从未学过 robot data。有限十任务评分含 partial credit，其他 arm 的同权重展示不是同人口成功率，数据处理、额外预训与 gate/阶段/stream 联动也未隔离各自因果。工具/相机身份、动作 anchor、task 数据与模型版本应共同保存，采集 tracking/标注、全部预训/后训与候选、实机试验/重置、buffer 维护和独立控制回归均计费，模型 query 毫秒数不代完整闭环 deadline。工具、视角、可达性或净质量失配时，保目标本体示教、短 chunk/新观察与已验 controller，不以共享坐标或未额外采 robot 轨迹批准任意跨本体迁移和物理安全。<!-- source-family:SF-2026-ARXIV-2611-03815 -->

动作接口还可保留连续值，但用一组可训练的population kernel把每个输入标量展开为神经元响应，经带soft reset的integrate-and-fire时序再以发放率读回连续action，而不只把输出离散成词表token。[受限动作头分支](https://arxiv.org/html/2606.27807v1#S3.SS4)使kernel形状、时序长度和rate decoder共同决定质量与操作量；这不是把整套视觉/语言backbone转换成spiking运算的代数等价证明，也不保证更稀疏就更准确。局部kernel对照中更低理论操作代理可伴reward下降、memory增加，不能把某一kernel的优势扩成所有任务或控制稳定性。以工艺常数乘MAC/AC数量估算的energy仍是分析模型，不是机器人、电池或神经形态芯片实测；时序展开、编码/解码、PPO训练与独立物理跟踪也要付费。应把连续输入/输出范围、kernel与时钟、训练目标和控制周期一起冻结，分别验动作误差、任务质量、完整时延与真实能耗；代理、精度或执行预算失配时，保普通连续动作头与可信controller，不由spike计数批准低功耗部署或安全。<!-- source-family:SF-2026-ARXIV-2606-27807 -->

动作输出若仍采用离散词表，token之间也可先带数值邻近偏好，而不把相邻量当完全无关类别：为有限范围内的标量增加专用tokens，以距离和triplet目标训练embedding，再让离散flow并行修订整段waypoints。[WAM-Flow的受限分支](https://arxiv.org/html/2512.06112v1#S3)把数值表示、有限CTMC/Euler采样和实际轨迹消费分开；embedding靠近不保证所有坐标、角度与单位严格等距，也不消除范围/精度限制。一次并行更新不是原AR相同joint分布，步数增加还会改变质量与deadline，有限对照中更多步并非单调更好。模拟中的乘法reward不是hard shield，trajectory reward与逐token ratio也不足在此补出完整on-policy flow训练recipe；此处不采用这项未闭概率保证。数值词表/head、视觉语言预训、示教与模拟候选、全部flow步和独立控制回归都付费，单步0.09秒不能与不同质量的AR时间拼成等质倍率。数值支持、控制质量或总预算不合时，保原连续head/已验codec、较短horizon与可信controller，不由合法token或较高模拟综合分批准无碰撞、实路安全和免费AR替代。<!-- source-family:SF-2025-ARXIV-2512-06112 -->

### Trajectory / waypoint

若只指定杯子应从桌面移到托盘，高层可以给路径、航点或可操作区域，把插值、动力学检查和跟踪交给低层。几何目标便于检查，低层却未必能在给定时间内实现它，也未必知道什么时候应松开手。尤其要防止只比较两端：绕过挡板和穿过挡板可以有相同的起点与落点。

运行时的几何后处理还可以位于航点proposal与连续轨迹之间：高层视觉语言模型只提出3D位置与yaw，另一支路读取当前depth，在局部表面附近用anchor与排斥方向修正，再重新分配时间、重建满足所设动态约束的轨迹交给低层controller。[VLA-AN的受限分支](https://arxiv.org/html/2512.15258v1#S3)让异步高层更新与前一轨迹执行分开，但不让预测depth、修正后的waypoint或整体任务成功替碰撞验收。几何坐标/标定、观测时点、修正半径、轨迹revision与控制deadline须共同保存；漏障碍、动态物体、深度误差和无可行修正时，局部排斥不能保证全路径可行或安全。重建/分时、观测与CPU-GPU流水、模型训练和独立控制回归均付费，token生成时间也不是闭环频率；安全裕度、延迟或真实几何未验证时，缩短horizon、重新观测并由可信controller停止/接管，不由低层轨迹平滑或单次机载profile批准无碰撞与任意环境实时。
<!-- source-family:SF-2025-ARXIV-2512-15258 -->

连续轨迹监督也不一定意味着部署时使用连续 action head：可以在 token 解码训练旁增加一个回归位置、速度、加速度与 heading 的辅助 head，用相邻预测的一致性塑形 shared representation，部署仍由原 token head 输出轨迹。[有限对照](https://arxiv.org/html/2603.09482v1#S2.SS4)支持这一训练分支，但内部运动学一致不认证障碍、接触或真实动力学，按 ADE 阈值定义的 planning success 也不等于闭环安全。它增加 auxiliary 参数、训练和 loss 权重选择成本，原直接连续 head 或 token-only 路线仍有各自适用域；辅助目标冲突、物理可达性或 deadline 不合格时，回退较短轨迹和已验 controller，而不让 training-only head 取得部署动作提交权。<!-- source-family:SF-2026-ARXIV-2603-09482 -->

若接触条件需要在生成动作之前被检查，也可把 hand-link 与对象表面3D位置编码成 contact prefix，再自回归生成 grasp pose。部分前缀可以由人或上层条件指定，其余由模型补全；这比只读自由文本计划多一个可检查的条件接口，却仍是“拟在哪里接触”的 proposal，不是实测接触或物理提交许可。训练标签由仿真 FK/physics buffer 产生，部署坐标、对象及手部 link 身份必须一致；预测 pose 的 FK 与前缀接近，只说明模型内部几何一致，不证明真实材料、摩擦或力已经满足。<!-- source-family:SF-2026-ARXIV-2601-16046 -->

[必要方法与直接对照](https://arxiv.org/html/2601.16046v1)支持这一受限接口，但不同模拟数据集分别以重力方向稳定性和外力扰动验收，不能合并成同一种成功保证。单个静态对象、AR 误差累积与未证明的实时 latency 限制了采用域，增加 contact 标注、3D编码、词表及顺序生成费用；可读前缀并不识别语言推理的独立因果。接触预测、坐标或预算不可信时，重新观测并缩短 horizon，保留 direct grasp/trajectory、碰撞与动力学检查、可信低层 controller 和 stop/接管边界，不让 prefix 取代真实闭环。

接触阶段的密集局部动作也不一定要直接混入高层轨迹学习：先学习较平滑的普通轨迹，再由视觉 contact classifier 在进入接触时触发 style converter，对尚未执行的后缀提出指定动作风格，保留接触前的全局路径。这是 proposal 的分段后处理分支，不是读取实时 force memory 的快反馈环；分类器不拥有接触真值或物理提交权。[必要方法与反侧](https://arxiv.org/html/2601.06451v1#S4)中，正常轨迹加converter与直接训练 sawcut 的59.28%→5%还改变训练轨迹人口，不识别converter的单独因果；每task仅20个模拟trial，不授跨材料或sim-to-real普遍收益。原文的前缀/后缀拼接索引也不足独立还原完整执行recipe，不能自行补成安全控制器。额外分类、转换、仿真与训练付费，接触误判或材料/动作条件漂移时重新观测、缩短horizon并回退原轨迹及可信低层控制。独立的预测force limiter在作者模拟中将peak129.31N降到37.78N，只是该回路的有限结果，不签发实机安全证书，也不替代stop/人类接管。<!-- source-family:SF-2026-ARXIV-2601-06451 -->

已有连续示范时，也可把policy动作限制为整轨迹的一次参数编辑，而不逐servo时刻重新决定：为末端提出SE(3)残差，为经验筛出的canonical手型给尺度与joint残差，随后完整执行编辑轨迹并读取终局reward。[DemoFunGrasp的受限分支](https://arxiv.org/html/2512.13380v1#S3)中的one-step属于决策粒度，不是一步物理动作或实时完成；表面normal与canonicalpose提出的功能接触点也不等真实任务可达。训练statepolicy能读完整点云/pose/affordance，再以成功数据训练RGB consumer并接VLM条件，不能让部署继承训练GT。应保存原示范与插值、手型筛选/尺度、坐标与编辑支持、感知条件及成功筛人口，分验grasp、功能距离、style与三者联合；只在成功者计算的距离/风格不代全请求质量，beststyle逐实例重放选择亦不等单次部署。逐joint按示范首末差插值在零分母/越界时未闭，不由平滑批准碰撞或jointlimit保证；去掉部分目标反可提高grasp，说明功能/风格有取舍。全部示范/风格筛选、点云与条件造数、失败sim/PPO、成功采样与RGB训练、VLM/标定、完整轨迹控制及独立功能安全回归均费；示范、条件或编辑支持不足时，保目标本体示教、较窄编辑/可信功能点与独立controller，不由单示范、小距离或有限lift率批准任意本体、普遍功能多样性与实体安全。<!-- source-family:SF-2025-ARXIV-2512-13380 -->

先用两步算清为什么速度和位置要分开验。假设起点无误，间隔是 1 秒，两次速度误差依次为 +1、−1 cm/s，累计的位置误差就是 +1、0 cm；把第二项改成 +1 cm/s，速度平方误差和没变，位置误差却变成 +1、+2 cm。前一步的偏差会被后一步抵消或继承，这就是下面积分矩阵每一行都要累加截至本步的所有误差的原因。

轨迹的网络输出、训练loss与执行器消费坐标应分开选择：直接预测waypoints便于拟合全局几何，差分后却可能出现速度jitter；预测物理velocity再积分更平滑，位移误差却可能变差。一个受限分支在velocity输出上同时监督本身误差和积分waypoint误差。令 `e` 为velocity误差、`M` 为下三角全1积分矩阵、`Δt` 为采样间隔，则未截梯度的loss为 `eᵀPe`，其中 `P=I+ωΔt²MᵀM`；固定非负ω时它是正定误差权重，不是说velocity输出本身就是score，也不认证动力学可行。[必要对照](https://arxiv.org/html/2602.22801v1)还用stop-gradient截断较早积分历史的反传，这改变训练梯度，不能继承完整二次loss的优化保证。额外积分/监督、64张H20训练及6步采样均付成本，三次open-loop评价与固定路线闭环不授一般安全；RL的logged-neighbor非反应仿真又是独立限制。ω、time grid、输出schema与detach window须共同验收，平滑/位置或闭环质量失配时，保留原waypoint/velocity head、短horizon和可信controller，而不从一个aggregate分数签发真实动作。<!-- source-family:SF-2026-ARXIV-2602-22801 -->

已有轨迹需要按新语言约束重塑时，反馈还可以先区分约束各自失败与约束联合才失败。一个受限表面几何接口以对象surface而非centroid描述距离和方向，分别检查候选轨迹是否满足每项条件，再检查组合结果：单项未通过时提出range修订，单项分别可达但联合未通过时提出intensity或order调整。[这条有限分流](https://arxiv.org/html/2509.06031v1)改变的是下一轮修改哪类参数，不识别唯一根因或真实用户意图；共用语言解析、错误grounding或几何检查也会让多个角色一起错。局部最近waypoints的距离/速度均值与方向check不覆盖连续全轨迹，原轨迹可行也不自动传递给势场修改、重采样和IK。Range修订只能是待澄清的条件提案，不能为让分数通过而静默放宽用户原约束；原几何、约束及修订版本仍需保留。单primitive、手工surface支持与有限定性对照不授碰撞不变性、全局feasibility或高频执行保证；场景标定/几何、所有解析与observer调用、候选重试、优化插值、IK和实际controller均付费。语义、几何、联合条件或恢复预算失配时，保留原可核轨迹/显式waypoint，重新观测或澄清并由可信controller停止或接管，不让某个候选通过替整条物理执行签字。

<!-- source-family:SF-2025-ARXIV-2509-06031 -->

### 连续轨迹表示把 Action Chunk 从离散序列改为可微控制对象

<!-- semantic-body-binding:SF-2026-ARXIV-2605-15492:start -->
短动作块按点回放很直接；若要在更长时间内为高频伺服同时提供位置和速度，逐点输出会拉长序列，相邻点差分还会放大抖动。可以改为给出一条曲线的系数。设这段的物理时长为 `T`，从段首算起的时间为 `t`，归一化进度 `s=t/T`。用一维位置 `x(s)=4.75+0.75(2s−1)` cm 示意前两个平移过的 Legendre 基函数：从 4 到 5.5，速度是 `dx/dt=1.5/T` cm/s（`T` 以秒计）。把时长减半，即使系数全不变，所需速度也翻倍。若曲线还有非零二阶导，相同进度下的加速度会变成四倍。

[一种具体实现，§§3–5、附录 F–H](https://arxiv.org/html/2605.15492v1)把三个问题分开解决。先对示教拟合系数，给训练目标的接缝加位置与一阶导数约束；再从本体历史拟合的系数出发，学习到未来系数的变化，并为部署的一步 Euler 更新加一致性损失；最后按控制时钟求位置和解析速度，让控制器另用速度做前馈。系数空间里走一步，不是机械臂走一步。历史起点也不保证预测接缝必然连续，仍要对照实际状态检验。

在 Close Box 上，作者报告先补拟合窗口再叠加连续性约束，成功率依次为 75%、86%、97.5%；这不是只改前馈的实验。扩大采样间隔可减少调用，Stack Cube 上过稀又会退步；成功回合累计的推理耗时也不等于包含失败重试的墙钟时间。固定阶数可能抹掉接触突变，示教稀疏、拟合误差或系数越界都可能使整段失效。长时漂移、动力学偏差或实时检查无法接受时，应缩短时域，保留离散动作块、多步扩散或低层直接闭环修正；所测本体与任务不能保证新平台同样受益。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-15492:end -->

连续接口也可以学习成可查询的latent action function，而不预定一组解析多项式：将timestamp、valid mask与known context编码为固定latent，decoder对每个query time独立cross-attend，读出不依赖其他query数量与顺序；这不使离散gripper自然连续，原分支仍用nearest knot。一个[受限两阶段分支](https://arxiv.org/html/2610.40401v1#S3)先用不同frequency views的一致性与reconstruction学codec，再冻结function encoder/decoder，以latent cosine及decoded action目标训policy；预测world features仍不是观测事实。Physical与外部clock只在接口边界各转换一次、anchor回当前pose，1.2秒固定execution/replan与10–60Hz模拟只支持所测读取接口，不授任意频率或安全连续controller。8192窗口还用于选模型，800 pairs只看首一秒jerk，长程tails仍在；13项joint-success的机械正功来自PD估计，非全16项实际端到端能耗，跨embodiment扩展仍有未来部分。两阶段制备、全部query读出/闭环与原动作回归均付费；时钟、codec或真实反馈失配时，保解析基/原离散chunk与可信低层controller，不从更平滑的重采样批准物理执行。<!-- source-family:SF-2026-ARXIV-2610-40401 -->

可解析导数还必须与训练数据和执行器共同验收，不能只在部署时给原 pose policy 加一个速度通道。一条[受限数据–控制分支](https://arxiv.org/pdf/2603.16218v1)在示教和执行侧使用相同的速度前馈接口：离散 pose 可按时间差分，连续控制点则先由高频示教拟合，再让低层按自己的时钟读取位置与速度。采集时的跟踪误差会进入 policy 的补偿行为，只更换 rollout controller 会改变这个闭环；controller、坐标、采样间隔、拟合/差分与训练目标应绑定，而非把 model-agnostic 理解为无需重新采集或适配。原文控制律符号与误差定义不一致，本章不采用该控制律、稳定性或接触安全主张；这里只保留数据与导数 consumer 的受限交接。当前实现未用加速度前馈，连续曲线也不自动保证新旧 chunk 接缝，RTC 残余跳变可能放大导数；单任务的 mismatch 反退和 spline 未更快不支持普遍无损。示教、拟合、策略适配、全部控制与失败等待都计费；导数/时间身份失配、真实跟踪或接触验收失败时，应缩短 chunk、重新标定/适配，并保留原位置接口或已验证的低层 controller/停机接管，而不让解析平滑签发物理执行权。<!-- source-family:SF-2026-ARXIV-2603-16218 -->

异步返回的连续轨迹还须先按执行时钟裁剪：删去query到实际切换时已过期的prefix，保原endtime，把剩余duration重新参数化，再以physical-time的位置、速度、加速度及yaw导数对齐当前reference。[AeroDASH的受限执行分支](https://arxiv.org/html/2610.25407v1#S3.SS3)用约束拟合保持C2接缝，执行前另验导数controlpoints；过期、越界或错过deadline则brake-to-hover，不把连续曲线自动批准成可执行路径。受控比较同时改变representation与feed-forward，不能独归C2，mean模型延迟也不是tail保证。拟合/投影、原编码推理、训练和低层反馈全计费，horizon、坐标或跟踪失配时保短chunk、fresh重观测与已验controller/停机，不由平滑或nDTW签发物理安全。
<!-- source-family:SF-2026-ARXIV-2610-25407 -->

轨迹基也可以从训练分布拟合，而不只选预定解析函数：在固定ego坐标中先对整条二维路径使用共同尺度，再拟合低维PCA基、对latent各坐标另作归一化，让去噪器生成系数后按对应资产恢复路径。[一个受限轨迹预测分支](https://arxiv.org/html/2509.03658v1)采用这份data-fit codec，故基、均值、两级range、whitening约定与坐标/horizon必须随模型保存；少量latent或低平均重构误差不保证长尾动作、动力学与接触约束保留，原文简式与whitening亦不足以发布完整实现recipe。它的未来终点/多路点来自expert条件，测的是已给route下的预测，不是线上自主规划；best-of多候选误差也不验一个实际选出的闭环动作。对不同goal置零与另训、非同split基线及采样表文冲突，不采SOTA、最优步数或实时收益。数据筛选、PCA/归一化、训练、全部候选去噪与独立控制回归都计费；分布超出谱基、资产/条件不一致或真实反馈不合格时，保留较宽表示、解析基/离散chunk与已验证controller，输出只作proposal而不取得物理执行权。
<!-- source-family:SF-2025-ARXIV-2509-03658 -->

### Visual trajectory

单看一张路口图，可能有多条合理路线；只给“直行”和当前车速，平常又可能猜对大多数下一段轨迹。怎样让画面里的障碍有机会改变提案？[一个驾驶分支，§§2.2–4、附录 B、O](https://arxiv.org/html/2605.21061v1)先用当前视觉、自车状态和指令预测下一时刻视觉表示，再让带噪轨迹依次查询**当前与预测的两份视觉表示**。训练时从真实下一帧抽取监督。轨迹解码器不能直接抄自车状态和文字，但二者仍能经预测器影响它。这是把视觉当作逆推轨迹的边界条件，不是求出了唯一的逆运动学解。

原文插入障碍后，0.5B 配置在 63.8% 的受扰样本上减速；“轨迹对视觉有反应”离“遇到危险都能及时停住”还很远。表 5 将预测未来改成预测当前，平均位移误差从 0.06 到 0.07 m；改用直接 MLP 替代整个逆推网络则到 0.31 m，也不能把后者差额全归给未来信息。多步去噪有成本，遮挡、未来幻觉和坐标错配仍会传入轨迹。这里只测了开放环与短期闭环；新本体或条件失配时应保留短程航点、重新观测与传统控制器，由独立控制系统检查后下发。`arXiv:2605.21061v1` 的视觉预测不提供未来真值。

<!-- source-family:SF-2026-ARXIV-2605-21061 -->

若计划改为能观看的视频或运动序列，解释更直观，代价是从画面估姿态、映射到目标本体、再交控制器时会逐层丢失信息。杯子在画面里到了托盘，不说明夹爪能沿这个方向够到它。

一个较具体的中间目标是对象的metric 3D flow，而不是先替机器人生成动作：从生成视频追踪对象运动，用初始RGB-D、相机投影/外参及scale anchor把它转换到机器人坐标，再由controller追踪。flow拥有的是期望对象变化，动作仍需可达性、动力学与grasp条件；刚体抓取/retarget与particle或另训SAC是不同消费分支，不从相同运动场取得同一种执行保证。<!-- source-family:SF-2026-ARXIV-2512-24766 -->

这把视觉prior和本体控制分开，却增加深度标定、追踪、形变/遮挡误差以及3–11分钟flow预处理。有限仿真和每项少量真机trial、不同goal-image任务与经适配的baseline，不能授实时、任意本体成功或生成运动的真实性；仿真joint-state反馈也不是全程视觉追踪。尺度不可信、对象不可见、grasp不可实现或deadline不允许时，保留direct VLA、刚体retarget/短horizon waypoint与已验收controller，并在真实环境反馈下重规划，不让flow越过安全层直接提交动作。

视觉中间计划还可以变为可编辑的 ego-view sketch：对象框、目标点和运动箭头经 render 进入 action decoder 的视觉前缀，再生成有界 action chunk。相较直接读语言执行，这给人提供了修订局部计划的接口，却没有把 sketch 变成环境事实或安全授权。工程上应将 view/time、对象引用、坐标、编辑 revision 与消费它的 action chunk 绑定；编辑或新观测改变这些条件后，重新生成并验证受影响的动作，而不继续执行旧 chunk。这里的身份维护是由机制推导的接口要求，不是作者已实现的完整控制协议。它增加草图生成、render、人工交互与重规划成本；坐标或对象绑定失效时回退 fresh observation、短 horizon/direct VLA 或已有 controller。有限真实机器人评价报告的是 subtask completion，不证明整任务近乎必成；可读、可编辑的计划也不接管 controller 的动力学检查、权限与 safety envelope。<!-- source-family:SF-2026-ARXIV-2601-01618 -->

人直接画出的线还不等于相机中的真实路径投影：透视可让一段前进运动接近单点，手绘也可能省略这种几何退化。另一条受限分支先用配对示教把手绘轨迹适配为投影条件，再让读取该条件与初始深度的diffusion模型提出三维waypoints，最后交独立点云过滤和低层controller。[这一条件转换](https://arxiv.org/html/2510.03545v1#S4)不同于将草图直接render给动作模型；下游按理想投影训练、部署却读adapter输出，条件误差因而需要单独回归。手绘、投影、相机/机体坐标、深度与场景尺度须共同绑定，3DGS外观或归一化深度不提供米制真值。生成器也不取得动作提交权：带有限罚的slack-QP可能接受非零松弛，逐waypoint修正不证明连续扫掠体、动力学或动态障碍安全，局部成功试验不能替整个人口验收。场景重建/尺度标定、路径与人工配对、两模块训练、全部去噪/通信/过滤和闭环回归都付费；投影、尺度或执行支持失配时，保留原观察、显式米制路径、可信motion planner与人工接管，不用一条可读线或局部生成时延批准飞行。

<!-- source-family:SF-2025-ARXIV-2510-03545 -->

视觉计划还可压成原相机图像上的路径 mask：用 image diffusion 预测可走像素支持，再让消费预测 mask 与当前观察的独立 grounder 学习米制 waypoints，交给低层 controller。[受限导航分支](https://arxiv.org/html/2510.01388v1#S4)把图像先验与本体动作监督分开，却不能把 mask 当成可逆轨迹：相同支持可对应不同方向、往返和速度，同像素也不唯一确定深度。反放视频跟踪得到的标签可减少逐像素人工标注，不免除真实动作、观察/相机时刻、坐标单位与 controller 校验；它也仍使用人类种子描述和模型扩写。局部实机收益与回退动作难表示、社会动态缺失和跨帧计划不一致并存，不由静态贴合取得运动或碰撞保证。跟踪/描述制备、两阶段训练、mask 去噪/解码、grounder 与持续控制重规划均付费；方向、可见性或执行支持不足时，保留显式有序/米制 waypoint、短 horizon 重观测和已验 controller，必要时停止接管，不由一个可读路径批准新 motion primitive 或开放环境安全。

<!-- source-family:SF-2025-ARXIV-2510-01388 -->

视觉目标也可由上层VLM依据当前任务与观察自标成bbox/point，把这幅RGB作为额外图像输入，连同原多视角、文字和本体状态训练动作consumer；这与直接把二维点送几何后端不同，标注图仍只是条件，不是硬坐标约束。[RoboChemist的有限物理操作对照](https://arxiv.org/html/2509.08820v1)支持相似目标的局部消歧，并比较在成功示范中混入失败后二试轨迹；二试占比提高并非单调受益，等轨迹条数也不等采集或动作成本。外层VLM可以看新观察要求重试，却可能与标注producer共享错误，实际仍有monitor误判及VLA违条件，不能把rubric平均或前步成功条件下的后步指标当全链安全。制标/改写、额外图像编码、微调、监测及真实重试全计费，局部policy频率不代整链deadline；标注、反馈或条件支持不足时，保留原RGB/文字policy、可信示范与几何/controller检查，收紧重试，必要时停止或交人工接管，不让自产指导取得物理提交权。

<!-- source-family:SF-2025-ARXIV-2509-08820 -->

外部图示命令也不必只作为action decoder的视觉前缀：用户可在初始观察上画arrow/circle及顺序标记，一路由VLM解释成任务与primitive函数，另一路由专用detector识别符号部件，把grasp点、waypoints、endpoint及角色/次序交给几何后端。[RoVI的受限分支](https://arxiv.org/html/2505.00693v1)再用真实RGB-D和标定将二维点映到三维，并筛选grasp/调用低层控制；检测对象从任意真实物体缩为图示符号，改变的是指令解析难度，不免除深度、接触与可达性检查。图示记录想要的运动，不是物体已经如此运动的观测；语言解释正确、符号位置命中和实际任务成功须分别验，点误差足够小也只支持推进waypoint，不能认证物体终态或整条路径安全。完整绘图/派生标注、VLM与符号检测训练、深度/抓取/规划和真实闭环都付费，有限桌面trial与不同输入/后端不证明图示普遍优于语言；符号歧义、几何/对象错配或执行失败时，重画、重观测并保原语言/显式waypoint及已验controller，必要时停止接管，不让图示或生成函数取得物理提交权。<!-- source-family:SF-2025-ARXIV-2505-00693 -->

没有一种表示单向优胜。选择取决于 control rate、contact sensitivity、embodiment diversity、latency 与 verifier 能力。

语言、视觉状态、goal 与 action 还可以被编码为同一 trajectory sequence，并通过 condition/target span 表达“给定哪些状态、预测哪些状态”。这统一了训练与生成协议，却没有统一 state truth 或 action authority：action discretization、目标泄漏和辅助 loss 都会改变 learned transition。低层 controller 仍需检查动力学与 safety envelope，模块化 policy 在 hard real-time 或表示兼容不足时继续成立。

<a id="可读的-action-token-只能是辅助目标"></a>

### 动作码如何兼顾数值重构与动作语义

“推”和“搬”可以让杯子到达相同位置，动作码却应给下游留下区分方式的线索。可以给数值重构加一道题：[用整段量化动作的表示作为前缀，让冻结语言模型还原这一回合的指令](https://arxiv.org/html/2608.10484v1)。语言模型本身不更新，梯度穿过输入和量化器去改变动作编码与码本。训练后移除这个语言模型，冻结动作编解码器，下游策略仍预测码本索引。这里辅助的是语言重构目标，动作码本身仍在执行路径上；也不要求单个码恰好对应一个动词。

对照相同结构的普通 VQ-VAE，原文表 2、3 中归一化动作重构 L1 从 0.080 到 0.088，动作码的动词探针 macro-F1 从 37.3 到 39.1，四项模拟任务各 24 次的平均成功率从 42.7% 到 71.9%。精度、可读性和任务成功可以不同向；也不能据此认定“更可读”导致改善。可把语义读出用于调试、监督和高层规划，保留原生轨迹与紧急回退。控制频率、标定、时延、动力学与安全边界仍须在执行前检查；执行回执只供后续决策核实结果。
<!-- source-family: arxiv:2608.10484v1; semantic-body-binding: action-token-interpretability-as-auxiliary-objective -->

### Block Diffusion 把 Action Chunk 变成可修订状态

假设每步七个动作 token，四步展开就是 28 个。逐 token 自回归要依次决定 28 次，整个序列一起反复去噪又会让已经算过的位置依赖还在变的值。折中办法是分成两个各 14 个 token 的块。先在第一块内部并行去噪，定稿后用定稿值更新缓存；第二块可以读这段前缀，第一块不再反读第二块。因此能复用的是不依赖本轮修改的多模态前缀和已定稿块，而不是随手留下的最后一份带噪 KV。这里的两个生成块只是一份四步动作提案，定稿不等于下发。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13382 -->

[从预训练 AR 主干微调的模拟对照，§§3.2–4.3](https://arxiv.org/html/2605.13382v1)还比较了训练时读取干净前块和读取带噪前块，后者让下一块有机会学会面对不完美的前缀。LIBERO-Object 在块长 14 时测一至四轮，成功率在三轮最高；两轮的吞吐读数不应与三轮的质量拼成一个工作点。块内不一致与前块错误仍会传递；记录块版本、迭代次数和已验证前缀，并把最终缓存更新和解码计入延迟。若截止前不能完成修订及检查，缩短动作块、保留原 AR 路径或交由低层控制器接管。

新观察到来时，长期动作提案也可以只重开尚未执行且置信较低的部分：先把连续动作压成冻结codec的离散token，并行提出全horizon，再以已执行历史为条件改写未来，而不把物理执行当可撤销的文本。[MGP的受限replanning](https://arxiv.org/html/2512.09101v1#S3)让缺观测时继续已有计划成为一种选择，但短基线此时hold，二者行为不同，不能把全部收益唯一归remask；confidence也不是真实可执行性或校准概率。Codec/动作坐标、已执行边界、未来token revision、观察freshness与每轮执行长度须共同保存，独立验控制质量与deadline。小型真机任务确有25次trial，不应抹成纯仿真，但选择top5 episode、容量/两stage预算不同及局部step毫秒不授普遍实机净速。全部codec/生成与重评分、decode、观察及真实重置回归计费；突变、低置信或验证超时时保短chunk/重新观察、原policy与可信controller，不由可修订horizon批准回滚已执行动作、无碰撞和安全闭环。<!-- source-family:SF-2025-ARXIV-2512-09101 -->

动作chunk的并行修订还要明确“预测哪一类值”与“先保留哪个单位”：在每步七维、共K步的离散动作schema下，可只把有效masked action标签映射到局部动作类别，对相应logits归一计算loss，采样也只从同一子集取值再映回原token ID；这不是删掉语言骨干或证明完整输出head无需计算。[受限动作解码接口](https://arxiv.org/html/2509.06932v1)再按同一action内token confidence之和提议动作组顺序，在选定组内按token confidence保留部分预测、其余remask重估，区别于全chunk统一Top-K。求和分数不是action joint posterior、真实依赖或可执行性证明，模型内揭示顺序也不改变物理时间/坐标与controller提交权；已保留集合的更新及schedule未闭，不自行补成任意K下的运行recipe。动作bin/scale/frame、训练loss与采样支持需共同绑定，视觉条件编码、反复forward、排序、cache刷新、detokenize与闭环全部计费，较小分类支持不自动换来端到端提速。局部累加消融不是完整同预算因果对照，长chunk和部分任务反退、实机干扰失败与表文数值冲突均限制采用；观测变化、精度、保留状态或控制deadline未验时，保留原head/保守mask schedule、短chunk重新观测及独立安全controller，不由高confidence或少步生成批准物理执行。

<!-- source-family:SF-2025-ARXIV-2509-06932 -->

### Self-editing Action Draft 必须重开 Mutable State

环境稳定、一次就能生成合格轨迹时，不编辑可以省一轮求值。若已有一条完整草稿，只想改动其中一个航点，能否只重算它之后的缓存？这要看谁读过它。在块内双向读取时，排在它**之前**的 token 也可能已经依赖旧值。即使保留这些 token 的编号，旧的隐藏状态也不一定能保留。

[一条驾驶路线，§§4.3–6.2](https://arxiv.org/html/2605.04647v1)把具体 token 直接改成另一具体值，默认保留目标，按低置信位置选择哪些非目标替换生效，不先换回遮罩。编辑后回退到共享视觉、路线和自车前缀的缓存边界，重算可变动作块。这个“提交”只更新草稿；还得重验受影响的轨迹与约束。训练时按修改后的整条轨迹给终局奖励，起草与编辑都分到信用，不能只奖励局部改得像示范。

只做监督训练时，开编辑带来的 NAVSIM 得分增量至多 0.3；用完整起草和编辑过程做 RL 后，增量为 1.9。只在推理时多走一轮并不等价。实际单轨迹和事后用 oracle 挑六选一也要分报。固定俯视网格分辨率、评分偏差和额外重算仍限制可修复的精度与时间；Thor 上 31.8 ms 是完整帧和轻量帧交替的平均值，不是每帧重算的尾延迟、真实道路安全或高保真闭环证明。来不及重新验证时，应缩短时域、重新生成或交给低层控制器。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-04647 -->

<!-- source-family:SF-2026-ARXIV-2609-13053 -->

### 从 Temporal Warm Start 到带 Admission 的 Action Memoization

相邻 control step 复用上一次 diffusion state，依赖的是同一 episode 的局部连续性；当系统希望跨时间复用完整
action chunk，cache key 就不能只表示“看起来相似”。更稳妥的路径是先用 action-relevant multimodal identity 做
admission，通过后只执行有界 refinement，未通过则回退到 base policy：

```text
observation + proprioception + embodiment/action schema + policy revision
→ action-relevant retrieval and admission
→ bounded flow refinement
→ controller / safety validation
→ reuse or base-policy fallback
```

命中阈值在 latency 与 unsafe aliasing 之间取舍；压缩 key 可能隐藏物体姿态、camera calibration、接触状态或
环境变化。缓存因此只拥有 proposal 加速权，不能拥有动作执行权。环境变化快、identity 不可靠或安全优先时，
逐步重算仍是更合理的旧分支。

同episode warm start也应区分旧action tail与当前去噪起点：按新观测/状态变化估计各位置旧tail的风险，将其与fresh Gaussian重新混合，再为当前chunk分配去噪预算；新出现的位置不能假装已有历史进度。[受限VLA Rolling消融](https://arxiv.org/html/2610.25043v1#S4)里，在所测部分负载中，盲沿旧tail即使跑满原步数仍会退，继承tail却仅配自适应预算而不重加噪也会退，故复用与re-noise要共同验收。示教误差训练的confidence不是当前动作成功概率，免重训VLA也不免风险估计器/阈值训练。Tail/state驻留、估计、重加噪和全部动作回归均付费；新观测突变、风险失准或时限不满足时清空tail、fresh重算/缩短chunk，由真实反馈与独立controller决定提交。<!-- source-family:SF-2026-ARXIV-2610-25043 -->

同一轮动作去噪还可以比较当前与过去状态给出的两份score，以它们的差分调节本次proposal，而不把过去条件或局部外推升级为未来真实观察。[受限self-guidance分支](https://arxiv.org/html/2510.12392v1#S3)可把两个条件拼成一次batched调用，但两条计算分支仍有费用；局部平滑/短时差假设也不保证接触突变时预测正确。其队列另按新旧首动作的接近程度决定延续旧tail并补末端，还是替换队列；每步仍产生新chunk，相似度只是续接proposal，不是跳过重规划或保物理连续性的证书。应绑定两状态的时刻、同一noise身份、guidance幅度、queue及已执行prefix，分别验轨迹质量、反馈新鲜度和真实控制率。有限单任务实体对照不授通用VLA/未来观测能力，adaptive chunking成本亦可接近closed-loop。全部双条件前向、每步生成/比较、队列维护和独立闭环回归均付费；状态突变、score或续接失配时，清空旧tail、fresh短chunk重算并交原controller，不由一次API调用或更平滑动作批准零额外算力和安全执行。
<!-- source-family:SF-2025-ARXIV-2510-12392 -->

Guidance幅度还可学习成逐去噪step的控制量，但label必须注明它在哪个续接系统里被量测。[CoCCFG的受限分支](https://arxiv.org/html/2610.40002v1#S3)对同VLM KV仅删reasoning span、保其他位置，比较有/无reasoning的两份velocity；冻结expert、固定noise、可恢复latent及已知training reference/continuation controller时，单Euler-step分支的终局score只是该条件值，不是判断trace真假、总体期望Q或真实world value。换controller会使旧label老化，折旧dataset、penalty/clip只限定本次改进法，不保monotonic。部署critic不读reference/不branch，仍支付双velocity，所有离线枚举/再采集、critic训练与闭环验证另计；120train/358heldout同pool选stage、300模拟每臂单rollout不授实机风险或全noise显著收益，SAC/GRPO同任务也不保等算力。全部训练/分支与完整动作回归付费，reference、expert/noise、续接策略或真实反馈失配时保no-reason/default/fixed guidance、fresh重观测与可信controller，不由无bootstrap、best score或“exact”称呼批准推理可靠与物理执行。<!-- source-family:SF-2026-ARXIV-2610-40002 -->

检索到的动作也不必直接替换当前 chunk。另一分支冻结 VLM，分别读取浅层感知、深层语义与语言条件，以门控 attention 交给动作头；队列用分层视觉表示作 key、成功轨迹中的 future action chunk 作 value，以 L1 top-4 检索后作为 residual 条件注入 action denoiser。[受限消融](https://arxiv.org/html/2604.24182v1)支持把过去动作当生成参考，而非当前已获许可的执行指令；冻结 backbone 也不保证新增 query/门控接口后的所有 VQA 行为不变。队列成功判据、容量、更新及 test 隔离细节未披露，不能补成无泄漏或在线持续学习保证。示教、key/cache 构建、检索、分层 attention 与 denoising 都付费，局部5000-step消融不与全部训练结果混算。参考状态不匹配、队列来源不明或当前任务回归时，拒绝该参考并回到 base policy、重新观测和独立 controller，不由历史成功授当前动作合法或安全。<!-- source-family:SF-2026-ARXIV-2604-24182 -->

当前观测不足以直接找到精确运动参考时，首次检索可以先给出细查的起点，而不直接决定执行动作。[ActionSink 的受限分支](https://arxiv.org/html/2508.03218v1#S3)用首次命中的二维运动流构造一个带噪起点，再条件去噪得到新的运动查询，用它细查示教，并把匹配参考与当前估计融合。它改变的是**第二阶段用什么证据检索**，不同于只做直接匹配的消融路径，也不限定细查只能看一个参考。首个错配会污染后续查询；固定视角仿真、跟踪伪标签与二维匹配不能证三维可达或实机安全。应按完整控制周期核算预测、各次匹配和融合，几何或预算失配时仍回退直接匹配、当前观测与独立 controller。<!-- source-family:SF-2025-ARXIV-2508-03218 -->

检索示教还可先按动作阶段组织，而不直接把近邻 chunk 注入同一个 denoiser：离线用关键姿态与轨迹对齐划分阶段、分别调 soft prompt；在线仅用已观察的状态窗口匹配当前或相邻阶段，再比较 base 与 memory 两路预测和取回示教未来动作的距离，以此混合两路输出。[受限阶段记忆分支](https://arxiv.org/html/2511.09516v1#S3)保留了阶段约束，却没有取得当前动作的真值；离旧 expert 动作近不保证当前接触或任务正确，错阶段与支持偏移仍会累积。先适配原 VLA 再冻结调 prompt 不等无训练，局部检索毫秒也不含双路前向或完整控制deadline。全部示教、分段/对齐、LoRA与prompt训练、记忆驻留/检索、双路求值和真实闭环回归均计费；阶段、支持或净质量不合时，保原policy、较窄参考与fresh观测，由独立controller决定提交，不由旧示教或较近动作批准物理安全。
<!-- source-family:SF-2025-ARXIV-2511-09516 -->

动作经验库变大后，保留全部成功片段最容易回查，但每次读取和重复经验会一起增长；把它们只压成规则，又会丢掉条件边界与失败反例。另一分支先把跨episode的操作、场景条件与独立核实的局部成败归纳为带来源的条件规则，再只在同一条件—操作—结果组内选向量代表。删除某个episodic向量前，须同时确认规则确实由它支持、附近同signature代表仍在、它不是稀有失败或条件边界，并且所有与它相连的其他规则也没有失去必要支持；保护集合大于预算时放宽预算，而不强行凑压缩率。<!-- source-family:SF-2026-ARXIV-2611-09355 -->

这里减少的是在线检索的向量，不是重写“曾经成功几次”的证据账：[HiMEM的受限实现](https://arxiv.org/html/2611.09355v1#S3.SS3)另保原episode身份、条件、结果和证据引用，规则统计按原核实经历计数，不按留下的代表数重估，并把树与规则共同发布成一个快照。成功向量才供动作prior，失败供适用性统计；当前推理中插值出的向量不进入永久库或增加成功计数。代表覆盖、条件识别与经验成败仍可能出错，这不是物理安全证明；作者的小库中目标删80%实际只能删56.6%，任务成功率也下降。分段/验证、离线视频与规则生成、ledger/index维护和完整闭环回归都计费；条件或证据不足、压缩后动作退步时，保留原经验与较小压缩、拒绝该prior并回原policy/真实重观测，独立controller继续拥有动作提交权。

跨 camera 视角复用视觉 token，还要先解决空间对应。相邻帧缓存便宜，但 camera 位移会让同一个网格位置看到不同内容；可先用相位相关估位移、把旧 token 重映射到当前重叠区，出界/新视野和关键高频边缘强制刷新，再以频谱熵一类 proxy 调整其余 reuse 预算。对应有效性与刷新优先级是两个判定，不是仅调一个相似度阈值；cache key 应保留 camera/observation/policy revision，sensor 只提出复用，不授予 actuator 执行权。<!-- source-family:SF-2026-ARXIV-2604-24391 -->

位移估计、频域分析、重排与边缘 veto 也有成本；非刚性运动、遮挡和新物体可能逃过 proxy。所谓频域“充分/必要”不能升级为物理安全条件：[exact-v1 §4–6](https://arxiv.org/html/2604.24391v1)仅在单 A100、InternVLA-N1/R2R-CE 把平均 step 从 637ms 降到 401ms，SR 却从无缓存 64.3 降到 63.0。空间对应失效、刷新预算不足或动作风险升高时，应 full recompute/缩短 action horizon 并交给低层 controller；固定视角与低变化场景仍可保留简单局部缓存。

## State ownership 与 freshness

- sensor pipeline 拥有 timestamped observations；
- state estimator 拥有当前 calibrated belief；
- VLA/world-action model 拥有 provisional proposal；
- controller 拥有 action execution lease；
- safety monitor 拥有 veto / emergency stop；
- environment 拥有真实 outcome；
- run log 拥有 observation-action-effect evidence。

每个 action chunk 应绑定：

```text
observation_revision
policy_version
embodiment_and_action_schema
valid_from / deadline
sequence_number
authority / safety policy
```

以 40 ms 的闭爪提案为例。假设控制器在 38 ms 就已收到新观测，证实 `C7` 又向右滑动，超出允许误差。即使这条命令来自更强的模型、按原时钟还有 2 ms 才到点，也要撤掉它和依赖它的抬起。反过来，若滑动发生在 38 ms、反馈却在 43 ms 才到，不能在日志里假定控制器 40 ms 已经知道。要查闭爪是否已下发、是否仍能中断，并阻止尚未发生的危险后续；已经施加的力不会随队列清空而消失。

因此同一条记录要能区分采集、到达、检查、下发和反馈时刻。重算或裁剪的是未执行提案；已经发出却没收到结果的命令，先查执行状态，不能当成“没发过”直接重试。

### 过去的动作能否帮忙校准此刻的观察

当部署时的相机外参、机器人标定或执行偏差不能从单帧辨认时，给 policy 更多历史图像也未必补齐状态。可以把每个已执行 action chunk 与执行前观察、chunk 完成后的对齐观察一起存成上下文，让 action expert 消费真实动作如何改变环境的证据，而不只读取过去意图或预测后果。[受限的交互上下文对照](https://arxiv.org/html/2606.25215v1#S3)在固定历史项数 K（并非固定总 token 数）下区分了 observation-only、observation-action 与带 consequence 的输入；这是所测部署偏移中的适配分支，不是显式估出了唯一标定参数或获得物理状态真值。

多帧并行训练还须屏蔽当前目标动作、它自己的后果和未来交互，只让每个 query 读已完成的先前 triplets 与当前观察；在线也要等真实执行后再登记 consequence。首个 chunk 仍是 reactive，延迟效应或强接触可能超过记录 horizon，历史动作外推的 shortcut 亦未消失。更多上下文、编码与 KV 驻留增加训练/推理成本，局部推理时间不等完整控制 deadline；主对照的训练步数和 batch 也不同，不能把全部收益唯一归给 consequence 字段。观察未对齐、后果不可见或预算失配时，应保留原 reactive policy、重新观测/标定与独立 controller，而不让历史消费自行批准安全动作。
<!-- source-family:SF-2026-ARXIV-2606-25215 -->

需要首个任务动作就适应新相机或控制映射时，还可先单独采一份校准 context，而不等任务中积累动作后果。机器人在受约束 workspace 内执行少量与目标无关的动作，记录真实起止观察与已执行动作，再由专门接受这类多配置上下文训练的 policy 消费；[受限的任务前自探分支](https://arxiv.org/pdf/2606.26025v1)在新视角与有限本体变化中提供局部适配证据，但无参数更新不等任意现成 VLA 都会使用它。Context pool、所抽 prefix/顺序、相机/本体配置与时间须一起绑定；配置或具体 prefix 改变就重验，固定 pool 不自动使随机抽样后的 KV 仍可复用。每次探测也不保证严格增加可辨识信息，聚类可分不认证唯一系统真值，reachable box 更不证明不会接触物体。探测动作、专门训练、prefix 编码/驻留和闭环回归均计费；探测不安全、配置陈旧或净质量/时限失配时，保原 reactive policy、可信重标定/观察与独立 controller，不让随机探索或局部成功率批准安全动作。

<!-- source-family:SF-2026-ARXIV-2606-26025 -->

观测异常时，预测也可以临时替代 policy 的输入，但必须保留“预测继续”与“真实重新锚定”两个状态。在初始布局已知且目标会停止移动的受限任务中，一条分支比较当前 sensor latent 与上一动作对应的 predicted latent；差异超过校准阈值后，外部 pose estimator 提议局部跟踪，policy 转而读取递归预测的 latent，world model 再按生成动作展开下一 chunk。阶段结束后另提物理恢复，并重新读取真实观察决定是否回到 sensor-conditioned mode。这不是完全停用观察/跟踪，更不是让想象产生新事实：共享 encoder 的共同误差、目标漂移和启发式阶段触发都可能使差异分数误判，低差异也不证明环境已恢复或动作安全。<!-- source-family:SF-2026-ARXIV-2603-21017 -->

这种切换把持续可信视觉的要求换成 ID 初态、外部跟踪、预期目标位姿与短期可预测 dynamics 的依赖。DDP 的 MetaWorld 评价用预设 oracle 时序和直接坐标重置绕过自动检测/恢复，所以只支持该控制设置中的想象执行，不能验证完整 gate；三项实机的小样本与两项定性遮挡例也不能认证盲执行安全。双 diffusion、encoder、pose tracking、重新观测和动作都计费，作者整体控制频率为 2Hz，不由单模型推理时间推出完整 deadline。连续扰动、滑脱、跟踪或坐标不可信时，应停止预测继续、重新取证或回退已验证的短 chunk/controller；这是执行验收边界，不是原提案已实现的通用 shield。[必要接口及反侧](https://arxiv.org/html/2603.21017v1)见 §3.5、§5、A/B/C；原恢复符号口径不一致，不采用为完整可执行公式。

### 保留原图、压缩特征，还是只更新事件

保存历史并不只有派生summary或action cache两条路径。在短episode、初始布局仍有参考价值时，另一条受限分支把首帧原图与当前图像同时交给policy，图像几何encoder也读取这一对帧，再把其特征与当前VL表示接到action head。历史原图保留曾经看见的内容，却没有获得当前事实身份；冻结的几何encoder只是预训练prior，不是新depth/pose测量。episode、camera、首帧和当前帧timestamp与encoder revision应一起保存，不能因初态和当前图像被共同编码就称状态已经校准。<!-- source-family:SF-2026-ARXIV-2603-12730 -->

[AnchorVLA4D的有限对照](https://arxiv.org/html/2603.12730v1)支持比较这种固定历史条件，但更多近帧、改变特征注入位置或解冻几何encoder均可能反退；额外输入和encoder也增加平均推理延迟。执行离初态越远，旧anchor越可能把policy拉向已经失效的布局；论文提出逐步刷新，但本次不把未验证方案写成已解决freshness。预训练/微调、双帧编码、几何适配与闭环回归都付费，单次生成后执行多动作不是同频新观察。历史、坐标或deadline失配时，应保留current-only、经验证的近期窗口/可信几何与短horizon controller，不让有限成功率、重试减少或首帧来源替代真实outcome。<!-- source-family:SF-2026-ARXIV-2603-12730 -->

历史进入窗口后，还可在读取结果处限制它影响动作的方式，而不只在入窗前删帧：对 attention 的 value 聚合结果，用当前输入特征产生的逐 feature gate 调制，再经输出投影与原 residual 合并。[受限短期控制记忆对照](https://arxiv.org/html/2606.16178v1#S3)中，忽略逐步输入的静态 scalar 与 dummy sink 并未提供相同收益，过平的 attention 也会失败；这些结果只限定所测消费接口，不证明已经识别唯一伪相关或越 sharp 越好。局部观测先压成 summary tokens、再作跨时刻聚合并广播回原 token，可以改变 cache 与计算粒度，却仍有压缩损失和全部编码、门控、驻留及训练费用。短窗口模拟与有限真机任务不授长期 Agent memory、当前状态真值或控制 deadline；输入、记忆支持或净质量失配时，保留原图/较完整历史、较短窗口与原 reactive policy，并由真实新观测和独立 controller 验收，不从一次门控或summary命中批准动作安全。
<!-- source-family:SF-2026-ARXIV-2606-16178 -->

历史压缩还可以发生在模型深度的中间，而不在视觉编码前丢帧：完整过去与当前帧先经过前n层的causal visual路径，再把过去hidden平均成一个token，让后续层只读该摘要、当前视觉和语言。[这一受限VLA分支](https://arxiv.org/html/2510.04246v1#S3)另在下一观察到来前预计算历史前层KV/context；后层少读历史与前层提前执行是两份节省，旧帧编码、前n层和cache驻留并未消失。平均token不是Markov充分状态，改变原双向mask也需训练适配；滑窗删除、位置重编号、指令或模型变化后，causal标签不能证明任意旧KV拼接仍exact。应共同保存帧/相机与时间身份、压缩层/池化、mask和cache版本，并分别测动作质量、action生成和完整sensor-to-controller时限。单A100的局部action计时不包含相机、网络与控制loop，更多历史/更深前层也不保所有任务更好。示教、视觉编码、前后层/action head、预计算/cache和独立真机安全回归均计费；关键遮挡或时限失配时，保单帧/较完整多帧原policy、较短窗口与可信controller，不从均值token、更低局部延迟批准无损历史、唯一闭环改善因果和动作安全。

<!-- source-family:SF-2025-ARXIV-2510-04246 -->

历史压缩还可先用动作消费者的损失学习独立tokenizer，而不只在主干中平均旧hidden。[NativeMEM的受限两阶段分支](https://arxiv.org/html/2607.06678v1#S3)从原视觉权重初始化独立历史encoder，以query和projection将每个frame-view压成一个token：先冻结VLA、只训memory支路，再冻结历史encoder、训练VLA/action head及projection与begin token。第二阶段缓存的是query摘要，后续projection仍可改变；当前帧的编码也不因历史支路复用初始化而免费。Queue随帧数与视角增长，不是整段历史常数，更不是无损充分状态。较长历史、更新频率和冻结顺序均需对照，unseen grocery只相对第一阶段tokenizer，不能当无目标微调；注意力图不认证唯一因果，未完整绑定硬件/精度/并发的局部memory与延迟不作可移植阈值。全部双路编码、两阶段训练、缓存/queue与闭环回归均付费；关键历史、预算或任务支持失配时，保原单帧/完整近期窗口与可信controller，不由单token或分钟级成功批准长期事实和动作安全。<!-- source-family:SF-2026-ARXIV-2607-06678 -->

历史还可先消费视频codec已有的块运动，而不逐帧重新编码全部像素：将MPEG4 motion vectors编码成hindsight条件，当前视觉/文字同时提出未来motion latent与action，两stream共享读取、分开FFN，并由历史调制。[HiF-VLA的有限分支](https://arxiv.org/html/2512.09928v1#S3)中的块位移不是真实物体3D轨迹，缺residual的载荷也不是动作信息near-lossless；未来GT只是训练target，部署自产motion不是新观察。应保存codec/采时、history长度与buffer、当前帧、双head/目标及执行chunk，joint预测不能冒已实现异步think-while-act或安全队列。有限任务/真机支持仍有长链和松爪/高度/深度失败，训练peak memory、actionchunk计时与完整sensor loop分账；combined比单帧更慢亦须保留。全部MV/编码buffer、预训/双stream训练、采样/可选解码与真实controller回归计费；运动支持、过期历史或时限不合时，保原单帧/较完整近期窗口和短chunk重观测，不由压缩或forecast批准真实未来、恒费用、任意异步实时与物理安全。<!-- source-family:SF-2025-ARXIV-2512-09928 -->

历史也可按观测预算选择，而不只固定保留首帧：对多相机导航，给每个视角和采样时刻附上可学习的标识，当前帧保留较细的视觉tokens，历史帧压成较粗表示，再偏向近期采样，使更多视角与更长历史竞争同一输入容量。[受限导航分支](https://arxiv.org/html/2509.12129v1#S3.SS1)中，增加相机反而可能挤掉有用历史；时间/方位标识也只是模型输入，不是完整标定或当前事实。按概率控制期望数量不等逐次硬上限，非零历史采样下界在很长任务中仍会耗尽预算，丢弃旧帧则可能失去关键线索。相机/时间标识、采样规则与保留集合须绑定同一次观测；数据和缓存制备、视觉编码、采样、传输及控制都付费，单模型出轨迹的时间不替完整动作deadline。历史证据或预算失配时，保留已验证的固定视角/近期窗口、重新观察与独立planner/controller，不让更大视野或压缩后的短输入自行批准轨迹可执行。

<!-- source-family:SF-2025-ARXIV-2509-12129 -->

同一策略还可把“这次怎样看历史”作为显式调用条件，而不将一份内置采样规则固定给所有导航任务：训练时逐样本改变视觉 token 总预算、temporal decay、相机权重和帧采样方式，部署再连同 task mode 传入这些配置。[官方披露的受限导航接口](https://qwenlm.github.io/blog/qwen-robotnav/)由此把调用者的观测预算与策略见过的训练条件绑定，不是对任意旧模型随时改配置的免费开关，更不保证所有配置或任务均优。历史、相机和任务模式应保留为同一次 proposal 的条件身份，不能把 planner 的收益全算给导航模型；无逐轴隔离消融时也不为每个旋钮认证独占因果。训练覆盖、全部相机编码与历史采样、planner 和实际控制都计费，单设备均值不授完整 deadline。配置越出训练支持、旧历史或质量/时限回归时，保留已验固定视角/窗口、重观测与原 planner/controller，不由“可配置”批准任意物理轨迹。
<!-- source-family:SF-2026-QWEN-ROBOTNAV -->

推理频率与派生 memory 的写入频率也未必相同。一个受限导航分支每步先预测 think_on/off：on 才生成文字 reasoning/summary 并更新 memory，off 仍用当前视觉与旧 memory 提议动作；节省的是部分解码与写入，不是停止观察或免除 controller 验收。Summary 是模型派生记录而非新 sensor fact，关闭期间漏掉变化可能使后续状态过期，因此需保留 observation/memory revision、写入时刻与有效期，低层 controller/safety monitor 仍可否决动作。[有限导航对照](https://arxiv.org/html/2601.08665v1)的 2.1% 是开启推理的 step 比例，不是总 token、延迟或费用下降；有 memory 的碰撞读数也非所有切片更低。Visual encoder、门控、历史读取/cache、annotation/train 与机器人通信仍付费，平均步延迟不认证物理 deadline。变化频繁、summary 不可靠或写入间隔无法验收时，回退固定频刷新、短 horizon reactive policy 与独立 controller，而不让 think_off 自证当前动作安全。<!-- source-family:SF-2026-ARXIV-2601-08665 -->

稀疏写入还可先分成事件检测与语义更新两个调用模式，而不让每次视觉判断都重写状态：高层在低层每十个step的chunk边界同步检测，只有检测到事件或instruction改变才更新语言memory与下一条command；没有事件便继续读旧状态。[受限事件记忆分支](https://arxiv.org/html/2611.02660v1#S3)在episode内维护working字段，instruction切换时将信息提升到episodic字段，机器人回初pose并清视觉history，却保留持久字段，所以新指令不等整份世界事实已reset或永久有效。训练借TaskSpec标签，部署仍给task-specific event/action词表，不是开放事件自主发现；同一VLM的detect/update分mode也未证明双字段优于单份persistent text。Falsepositive会把错事件写入且该实现不能自纠，chunk内瞬变则可能漏采；可读语言仍不能替真实完成检查或controller。真实subtask分与严格顺序/终止分开，跨instruction仅与可参与该记忆协议的Keyframe比较，另两基线受reset假设所限未参测，模拟消融不拼真实人口；文本路径起初更慢、后期节省也不授完整SLO。TaskSpec制备、HLP/LLP训练、每chunk同步检测、事件更新和持续状态/真机回归均付费；事件支持、持久字段或时限失配时保原观察/视觉memory、短chunk和独立controller，重新取证而不让字符串批准物理完成。<!-- source-family:SF-2026-ARXIV-2611-02660 -->

长任务还可把固定 primitive plan 的执行进度压成单调索引：分类器每次只选择当前或下一 primitive，低层学习型 solver 再读取当前观测、primitive 与自身历史输出 action chunk。这减少阶段来回抖动，却以不能回退或重新排列计划为代价；重复 primitive 的推进规则也不证明前一步已完成。[有限模拟证据](https://arxiv.org/html/2603.09542v1#S4)中，提前把 pick 切到 place、对象 grounding 错误及 chunk 边界不连续仍会失败。因此指针、分类器和计划版本只记录 policy 的进度 proposal，真实 postcondition 仍须由新观察与独立控制验收；证据不足时停止推进、重新规划或回退短 horizon controller。primitive 标注、视觉筛选、solver 与在线交互都需计费，一条示教后的在线 RL 不等于一条示教的总训练预算，单调性也不授物理安全。<!-- source-family:SF-2026-ARXIV-2603-09542 -->

长任务的派生数据库也要遵守这条所有权链：先以 interaction phase 锚定预期 postcondition，执行动作后结合反馈和新几何观察验证，再把结果提交为 derived state；失败时只回退或修订数据库 belief，不能把 model rollback 叫物理撤销。这样区分了“模型已提出状态变化”和“环境已提供相应证据”，却仍需可信感知、phase 划分和验证成本。[VLM-DEWM 的有限操作实验](https://arxiv.org/html/2602.15549v1#S3)使用已知类别/CAD、有限诱导失败与几何 postcondition，数据库条目/调用数也不是 information bits 或端到端 latency；恢复 trace 未单独消融，不授任意动力学、碰撞安全或普遍恢复率。感知污染或阶段条件无法确认时重新观察、停机或交给独立 controller，原 reactive/短 action chunk 路线仍合理，数据库 commit 不能替代 safety envelope。<!-- source-family:SF-2026-ARXIV-2602-15549 -->

### 偏离示范、任务失败与还能干预的时刻

<!-- semantic-body-binding:SF-2026-ARXIV-2604-13788:start -->
夹爪靠近杯子时，桌布换色可能偏离所有示教，却不妨碍任务；杯子在手中打滑，少量像素变化就可能使搬运失败。先问“像不像正常操作”，再问“是否妨碍当前任务”，两级检测用的负例就不同。[一个两级对照，§§III–IV](https://arxiv.org/html/2604.13788v1)先将当前视觉块与示教时间位置对齐，按时间和空间校准异常阈值，再把告警、任务和参考画面等交给语义模型筛选。

第一层针对名义分布的误报控制依赖校准样本与新样本可交换。第二层把无害偏离重新算作负例，分母变了，不能照搬第一层的保证；若第一层没报滑落，后级甚至看不到这次事件。额外筛选虽能减少一些误报，也会漏掉失败。原文只检验了观测上的判别，还要核对示教覆盖、分布漂移、两层错误和语义计算是否赶得上干预。确定性告警、人工复核和停机仍是退路，继续或重试仍要经过控制器与安全检查。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-13788:end -->

名义监测也可以不重构整条机器人状态，而只检验当前姿态和对象条件下的力／力矩是否相容：保留状态条件，只给 force–torque 窗口加噪，用训练于正常交互的条件去噪器形成残差评分。为了避免每个窗口都运行完整逆扩散，可在多个噪声层构造已知的加噪对照，各做一次去噪后批量聚合；这仍支付多份窗口、模型计算与显存，不是一次原子预测或完整生成质量的等价替代。[AnoF-Diff 的有限真实工具任务对照](https://arxiv.org/html/2509.15153v1)支持这种证据生产分支，部分任务的并行评分却比迭代评分更差；正常的失败尝试也可能产生大力，残差既不等于任务失败，也不是真实碰撞风险。离线正常集阈值、测试标签上选出的最佳阈值与现场重新校准的阈值须分别记录，并共同绑定传感坐标、归一化、条件姿态、窗口和噪声预算；换控制器或长程接触后不能沿用旧分数解释。传感采集、训练、并行评分、校准和闭环验收均计费，单 GPU 批次毫秒数不代替 sensor-to-actuator deadline；条件缺失、分布漂移或漏报风险未验时，回退已验证检测、独立低层安全约束或停机，不能让低残差自行批准继续或恢复。
<!-- source-family:SF-2025-ARXIV-2509-15153 -->

监测也可以只在动作事件发生时唤醒较重的语言supervisor，而不是每个控制步都请求语义判断：先生成动作，在相邻夹爪命令变化超过阈值时读取当前视觉、任务与历史动作，提出是否修正及有界的修正proposal；同一执行时刻的重叠历史预测则可让pose结合相似度与时间、gripper只按时间分别融合。[一项受限VLA分支](https://arxiv.org/html/2509.04018v1)每task至多触发三次，因此非事件时段和预算用尽后的错误并未获得监控覆盖；supervisor也不是真实失败或碰撞oracle。历史pose的坐标/时间与修正尺度、连续gripper到物理开合的映射须由consumer另验，归一权重中的公共因子不能据称防止overconfidence，原融合不补成安全recipe。偏移成功轨迹制备的伪失败与有限真机对照不授任意真实hazard，部分任务/表内均值亦不支持单机制普遍获益。伪失败与标签、policy/fusion、全部supervisor等待/重试和真机回归全计费；触发、坐标或deadline失配时，重新观察、缩短chunk或回可信controller/停机，不能由稀疏调用与更高平均成功率批准全程继续和恢复权限。
<!-- source-family:SF-2025-ARXIV-2509-04018 -->

假设一千次操作里有十次失败，监测器报出其中九次，却也拦下九十九次正常操作。虽然抓到了九成失败，一百零八次告警中只有十二分之一是真的。若每次拦停都要重置，能否更快完成任务就不能只看检测率；若漏报代价不可接受，独立的安全中断也不能为提高吞吐而撤掉。

即使failure判断准确，还须问同一时刻继续、恢复或reset哪项更有价值。若simulator能保真恢复完整环境与policy state，可从同一checkpoint配对分支，在同一remaining horizon内估计continue与指定recovery的成功和耗时，再把false alarms、恢复失败与fresh-attempt成本纳入预先声明的renewal模型。[RESCUE 的受限反证](https://arxiv.org/html/2610.13516v1#S3)中，恢复有时反伤成功，较准monitor仍因误报费用不胜never-intervene；检测排序不是干预净收益，模型下的误报上限也不是通用安全阈值。分支采样、恢复器、全部检测/失败/重试费用均须计价，恢复不刷新原deadline，物理机器人更不拥有任意checkpoint rollback。状态不可复现、操作值或尾延迟未获验收时，保留确定性告警、人工复核、短horizon与可信stop/controller，不让AUROC或反事实仿真自授continue/recovery权限。<!-- source-family:SF-2026-ARXIV-2610-13516 -->

告警还须把在线可见prefix与事后解释窗口分开：可以将当前视觉activation拆成稀疏feature，用过去短窗预测最终失败；另沿完整轨迹选择feature的持续上升段，供行为解释与held-out片段检验。[受限OpenVLA诊断](https://arxiv.org/html/2610.32208v1)中，后一路读到转折后的未来，不能把它的定位效果算作实时预警。报警早于episode结束也不等仍可恢复：恢复完整simulator state后，按指定温度策略、原剩余步数重复continuation，再用已观察probe grid中后续均低恢复率的最早点作为比较时钟。这个PNR依赖policy、采样、grid与deadline，四分支零成功不证明物理不可恢复，温度采样甚至可能逃出greedy卡住的状态或损伤搬运。晚probe的超时与alarm附近选点会改变被比较人口，报警阈值降低则更多误报；SAE由全体无标签activation训练，probe的轨迹留出也不等表示从未见过该人口。描述能预测feature活跃仅支持关联，某些描述反相关、跨feature重采样的特异性区间含零，更不能证明这些行为导致失败或修改feature就能恢复。全部policy/SAE/probe制备、轨迹记录、离线定位/解释、恢复分支与独立介入回归均计费。时钟、状态恢复或解释支持不足时，保留原视觉/物理监测、短horizon与人工/controller接管，不让早期分数或可读feature自行批准继续、恢复或安全。
<!-- source-family:SF-2026-ARXIV-2610-32208 -->

提前告警还须先固定何时算已经失败：[VLA-Tug 的受限分支](https://arxiv.org/html/2611.08425v1#S3)以标注 failure onset 定义 early TPR，并与整轨 FPR 共同校阈值，而不把 episode 结束前任意报警都算及时。Learn-Then-Test 资格限 calibration 与 seen holdout 的同分布条件；PPV 还依赖真实 failure prevalence，86% unseen 的经验保持不是 OOD 保证。标注、sensor/阈值校准、全轨检测与介入回归均计费；时钟、人口或质量失配时重校准、短窗重观察或回可信告警/controller，报警本身不授继续、恢复或物理介入权。
<!-- source-family:SF-2026-ARXIV-2611-08425 -->

风险任务的时钟还可能来自事后构造，而非真实动作分支：用当前prefix监督场景与前兆，再标注尚未可见的未来风险及动作建议，可以学习条件化风险假设，却须把三种支持分开。[PotentialRiskQA的受限分支](https://arxiv.org/html/2511.22928v1)从选过的事故/近事故场景定义人工pseudo collision，时间差中位数不能改名为模型在真实控制中多赢的避险时间。多个teacher依序看前子任务以保持链一致、再人核，也不是独立物理反事实或过程faithful；文字judge相似不验证建议可执行。应保存prefix截止、前兆/未来标签的实际可见性、原视频/场景选择与人工时钟，并另验正常人口误报、独立时间阈值和真实闭环。新增SFT同时改变数据/格式，缺少单拆不把全部收益归链结构；原小模型饱和均分也不抹整链规模差。筛选/人工标签、全部teacher/checker、每帧编码/AR与训练和真实误报/控制回归全费，未披latency不授onboard deadline。支持、时钟或控制质量不足时，保可见事实、明确风险假设与独立监测/controller，不由早期标签、可读建议或LLM高分批准更安全和必然未来。
<!-- source-family:SF-2025-ARXIV-2511-22928 -->


固定 policy 上很小的执行 gate 收益，还须与同 policy 的独立重复和同时间 concurrent-null 比较，先测 execution-noise floor，再问 intervention 是否真有净效；sensor 可见权限、训练标签的实际时间范围与 gate 是否触发应分别保存。[TRACE 的受限反证](https://arxiv.org/html/2610.41275v1)中，终局 episode 正标签不是 pre-collision 真值，benchmark sensor 的局部收益也不能代签 learned detector，而 AT 并发重测未重现改善并不证明所有 gate 无效。重复执行、标签/阈值开发、所有检测与触发后完整控制回归都计费；分辨率、人口或收益不稳时，保同 policy 原执行/独立监测与可信 controller，不由一次小均值变化批准真实风险下降和安全接管。<!-- source-family:SF-2026-ARXIV-2610-41275 -->

监测证据还可以来自 policy 自己的动作分布，而不只来自视觉偏离。对离散动作的每个自由度先计算 token entropy，再比较“整条轨迹均值”与“局部窗口均值的最大值”，后者保留短时不确定片段；也可用相邻推断命令的符号变化重加权，并在单独校准集上拟合自由度权重与告警阈值。这里改变的是 failure evidence 的聚合，不是把 entropy 或命令反向变成物理风险真值。[受限模拟对照](https://arxiv.org/html/2603.18342v1#S5)只评价完成轨迹的失败排序；局部窗口、权重和阈值必须绑定 policy、任务人口与可见时间范围，完整 rollout 的最大值不能直接证明当前 prefix 已在不可逆失败前给出告警。轴权重在部分任务反而偏重不反向的命令，排序变好也可能伴随阈值准确率下降；校准/搜索、全部分布的 entropy、窗口状态与模型前向均付费，未给出真实干预收益或端到端控制 deadline。只有可见 prefix 的检测和 controller/safety envelope 独立验收后才允许干预，证据不足时保留视觉告警、重新观察、人工复核或短 horizon controller，不让监测 score 自签继续、停止或恢复权限。<!-- source-family:SF-2026-ARXIV-2603-18342 -->

计划诊断还应把“训练中见过这种条件”“指令是否明确”和“这份计划能否成功”分开：将场景、指令与已生成计划共同编码，可用随机目标预测残差估计训练支持熟悉度，另训练歧义与成功heads；若成功监督只来自无歧义人口，它在含糊任务上就没有同样的标签支持。[一项受限规划诊断](https://arxiv.org/html/2510.08044v1#S3)因而提供的是条件sensor，而非计划前已有的物理成功概率；低新颖度仍可含糊或失败，加权未界残差也不成为校准风险。应绑定计划revision、三项训练人口/标签与组合规则，分别验清晰、歧义和新域，并单计慢语言检查。把求助任务假设为完美接管的归一曲线，只评价这项假设下的排序，不认证真人恢复效果、成本或全部planner可比；相关更高也可能在另一消费者指标反退。数据/标签、encoder前向、诊断训练与搜索、计划/模拟和真实接管回归均计费；支持、校准或deadline失配时，重新观察/澄清、回短horizon与可信controller或人工停止，不让语言判断、低残差或成功head自行批准动作和继续执行。

<!-- source-family:SF-2025-ARXIV-2510-08044 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-21088:start -->
持续输出动作可以毫无进展，也可能正在倒退。一个[回退再采样的方案，§§3.2、4.3](https://arxiv.org/html/2606.21088v1)用轨迹后续的折扣回报监督进度估计，缓存近期状态、动作和估值。触发条件是新值**严格低于**历史峰值减阈值。设峰值 0.8、阈值 0.2，报 0.6 尚未触发，报 0.55 才从峰值检查点重新采样。稀疏奖励下估计会抖动，过高的旧峰值也可能导致反复误触。带估值与无估值的对照并未单独隔离每一次回退的作用。

论文的检查点能让生成器从旧条件再提案；若杯子已经滑出夹爪，恢复缓存不会让它回到手里。物理系统还要重新观察，确认恢复动作的起点、剩余预算与权限。无法确认时应停止或交给人处理，不能把局部计划回退当作撤销现实后果。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-21088:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-00438:start -->
### Full-horizon Multimodal Trace 是 Versioned Proposal

逐步 reactive policy 在当前观测充分、任务短时最直接；长程 manipulation 中，单次动作却可能无法保留“正在完成哪个 subgoal”以及目标几何应变成什么样。一个条件分支预先生成交错的 text subgoals 与 visual keyframes，把语义进度和空间目标组成可缓存 trace，再让 closed-loop decoder 同时读取当前 observation、instruction 与该 trace。这样避免每个 control step 重做全程规划，但 trace 只拥有 proposal/memory 权，不拥有环境事实或动作提交权。

缓存 trace 必须绑定 instruction、生成时 observation revision、scene/embodiment、policy revision、`generated_at` 与 validity horizon。decoder 负责用 fresh observation 对齐当前阶段；遮挡、物体移动、其他 agent 介入、subgoal 偏离或时间边界失效时，必须丢弃剩余 trace 并重规划，或回退 reactive base policy 与低层 controller。把整条 trace 当成 immutable truth 虽然延迟更低，却会把过期 keyframe 变成控制输入。

[静态、充分可见的模拟对照，§§3–4](https://arxiv.org/html/2605.00438v1)在单张 H20 上先花约 10 秒生成整条计划，缓存后以动作分块执行。报告的 10 Hz 不能解释成每 100 ms 重做一次全程规划。LIBERO-Long 去掉计划、只保文字、只保图像、二者交错的成功率依次为 37.7%、62.0%、68.4%、92.4%。这支持两种提示在该配置下互补，不能消除伪监督误差、缓存占用和重规划抖动。上面的版本绑定与失效重算是部署要求，不是实验已验证的实机恢复机制。动态环境、严格启动期限或计划无法校准时，逐步感知与行动仍更合适。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-00438:end -->

可复用的计划还可以只描述下一子目标，而不先展开整条任务：顺序生成对象文字、目标像素坐标与子目标图像，让动作专家一边读取画在当前观察上的坐标提示，一边读取生成手册留下的内部 KV 特征。两路条件分别保留可见定位与连续状态接口，不证明模型实际因果推理可解释，像素点也不自动成为真实三维 waypoint。<!-- source-family:SF-2025-ARXIV-2512-02013 -->

[ManualVLA 的有限双臂实验](https://arxiv.org/html/2512.02013v1#S3)以对象文字描述变化作为重新生成手册的条件；文字未变却可能已经完成、错放或环境改变，因此仍需 fresh observation、独立完成检查与 controller 决定继续。额外动作/手册预训、render 资产与两种条件共同变化，不能将全部成功差额唯一归双读口；原关键步口径与局部失败亦不支持普遍鲁棒。资产/标签、训练、生成与 KV 驻留、动作去噪和全部失败/控制回归计费；手册、时钟或质量失配时，丢弃旧条件、回短程 reactive policy 或人工接管，不由缓存有效或图像逼真批准真实完成和安全执行。

长指令的进度也可以直接表示为已完成的连续前缀，而不只输出一个比例：让进度模型按当前观察为指令边界分配soft支持，将相应前缀的表示交给动作policy，再用示范/带标签轨迹与后续联合优化训练两者。[Progress-Think的有限导航对照](https://arxiv.org/html/2511.17097v1#S3)把前缀对齐和行动生成连接起来，却不使单调进度成为物理完成真值；可并行、需回退或顺序改变的指令不必满足单一前缀假设。指令/边界、观察时钟、oracle或派生标签、进度与policy版本须共同保存，不能把训练可见的最佳前缀当作部署输入。全部预训、示范/DAgger、进度及策略训练、联合rollout和失败轨迹回归都付费，更多动作也非单调改善；阶段支持、进度或deadline不合时，保fresh完成检查、较短horizon和原reactive policy/独立controller，不由前缀分数自签完成、切换和安全。

<!-- source-family:SF-2025-ARXIV-2511-17097 -->

#### 从 Immutable Trace 到可修订 Subgoal Stack

整条计划只要一处失效就丢掉，语义简单，却可能连仍然有效的目标也一起丢掉。比如“放入托盘”还成立，只是杯子滑脱，需要先重新定位再抓取。把子目标放进栈里，就能保留父目标，先处理栈顶较近的条件。能否回到父目标，要看子目标实际完成后，父目标的前提是否仍成立。<!-- semantic-body-binding:SF-2026-ARXIV-2605-01772 -->

[一条栈式路线，算法 1](https://arxiv.org/html/2605.01772v1)每隔若干步用估值检查一次：与目标状态的估值足够接近就弹栈，否则比较前后估值差的绝对值。变化很小且栈没满，就压入更细的子目标；满栈仍停滞则清栈、重新放入终极目标并重置机器人姿态。变化够大则沿用当前目标。注意绝对值不分方向：下降 0.3 与上升 0.3 都可能越过同一变化阈值，不能据此宣布任务真的向前推进。

这是高层计划的操作规则。实际运行还应给子目标绑定父项、观测版本、完成条件和有效期，低层用新观察执行并检查后置条件，再决定是否按弹栈结果继续。机器人姿态能重置不代表桌上物品能恢复；限制栈深也不限制反复清栈的次数。原模拟与有限实机任务不能证明开放环境的进度校准、终止性、异常恢复和安全。状态过期或上下层理解不一致时，应限制重试、回到短程反应式策略、全量重规划或已验证的控制器。

一种具体分工是在 action 输出中同时训练 stop 与 progress：stop 表示子任务终止，progress 接近完成只触发 fresh 视图下的 VLM 检查，不能自行授权 pop 或宣布成功。检查失败后的 backtrack 也不是把世界状态撤销；反向执行记录的 action delta 仍是一串新的物理动作，只有环境变化可逆、控制器允许且前置条件重新成立时，才可尝试恢复，再清空旧 action queue、取得新 observation 并提出新动作。工程上应把触发阈值、视图时间、恢复权限和失败 stage 绑定到当前执行身份；不可逆操作应拒绝机械反放并转人工或新规划。这增加 VLM 调用、重试、恢复执行及候选两两比较的成本；有限 LIBERO 模拟只支持该分工的条件性探索，不证明真实机器人恢复安全。<!-- source-family:SF-2026-ARXIV-2601-02295 -->

progress 还可以服务于不同的消费者：把 action 与连续 progress 联合预测，达到阈值后切换下一 subpolicy，形成阶段选择 proposal，而不是只触发上面的 fresh 完成检查。[受限联合输出分支](https://arxiv.org/html/2601.07060v1#S3)使用视频子步骤/时间分段与机器人轨迹的半自动标签监督 progress；它们不认证物理 completion，阈值切换不能替代独立 readiness 与执行验收。阈值过低会早切，过高又可能因输出不饱和停滞，局部阈值对照亦非越高越好。联合 decoder、标签制作、训练、历史读取与阈值搜索增加预算，作者局部频率不授任意硬件/负载的控制 SLO；阶段或标签失配时应继续当前已验收 policy、重观测/检查或转人工，保留 progress 仅作检查 trigger 的分支。<!-- source-family:SF-2026-ARXIV-2601-07060 -->

完成信号也可直接从可执行示范的分段边界产生：foundation-model planner给出语言subgoal并执行、筛选成功轨迹，把每段末帧标为完成，其余帧标为进行；同一task/subgoal与观测条件同时供diffusion action和二元head学习。这里head是ongoing score，低于阈值才提议下一阶段，不应因文字称“completion probability”就反向消费。[SADP的有限模拟/UR5e对照](https://arxiv.org/html/2605.16871v1#S3)中，短segment标签稀缺、错判早切/停滞和oracle完成信号差额仍在；sim取多个checkpoint的top3与实机final结果不能合成统一泛化率，部分task-only基线也更好。共享conditioning与可读subgoal不证明解释忠实于内部因果，更不授真实完成或动作安全；示范生成/过滤、分段训练、完成head及闭环执行都计费，标段或sensor失配时继续已验policy、重观测并独立查postcondition，保留progress只作检查trigger的分支。<!-- source-family:SF-2026-ARXIV-2605-16871 -->

进度还有第三种消费者：不宣布完成或切换阶段，而是在预测持续异常时暂时请求退却动作。一个受限分支共同预测剩余子任务数、语义与2D subgoal、到下一目标的轨迹和动作；短历史中剩余数连续回升，或规划轨迹持续相同，只触发 anomaly proposal。退却能力从成功示教的前段构造训练：反转帧序、取负末端运动增量，并用“回到初始位置”指令监督；运行时短暂替换任务指令，随后恢复原任务。这是学得的条件动作分支，不是直接倒放当前日志，也不撤销物体状态。[必要方法](https://arxiv.org/html/2603.09292v1#S3.SS3)的4步计数/8步轨迹与3步退却只属于作者配置；执行仍要经过controller与safety envelope，并依据新观测决定是否继续，而不能由模型自签已回可恢复状态。<!-- source-family:SF-2026-ARXIV-2603-09292 -->

这样把额外恢复示范需求移向成功示教的重标注与联合训练，却保留标段/视觉定位模型、decoder、异常窗口和重试执行成本。有限LIBERO对照中Rewind只在已有See–Plan基础上增加约1个百分点，单个Spatial切片反而稍退；真实三任务每配置10次，也不认证长期恢复或物理安全。原文直接展示机械卡住时退却无效、退却后仍错位，以及plan正确而动作不跟随；更长episode只能多给尝试预算，不能当免费可靠性。预测失配、接触不可逆或退却权限无法确认时，回退fresh完成检查、短horizon reactive policy、verified skills或人工接管，保留原来的进度检查和阶段切换分支。<!-- source-family:SF-2026-ARXIV-2603-09292 -->

#### 把进度当作监督之前，先固定分母

进度也可以先由独立估计器形成，再供训练或提示使用，而不是与动作联合解码。面对不断增长的视频历史，一条受限分支每轮只读取新短片段、任务及上一轮累计文字，修订步骤分解、完成/待做状态和进度；同一估计可离线标注policy训练集，也可在运行后的新观测上形成进度差奖励或交给另一模型整理阶段提示。这不是保存全部历史，也不是执行事实账本：文字会遗漏或继承错误，步骤拆分、合并和重排会改变进度分母，消费进度差前应先明确比较的任务与分解revision。训练标签中的步骤比例和步内时间插值不取得物理完成真值；奖励proposal、提示和controller的完成验收继续分责。<!-- source-family:SF-2026-ARXIV-2603-17312 -->

[递归进度接口的有限证据](https://arxiv.org/html/2603.17312v1)来自模拟与egocentric视频人口，teacher标签、过滤、长轨迹加权及不同历史输入/训练路径限制归因；关键消融、跨域和五步任务仍有反退或持平，不由较低进度误差授通用成功与安全。在线奖励对照复制动作前后两张图以匹配四帧接口，并不新增独立视觉时刻；固定短视频也不消除累计文字、生成、teacher标注、训练、提示模型及闭环执行的费用。缺独立成功证据、观察迟到或分解/奖励失配时，应重新观察/重置文字状态、保留稀疏完成监督和已验policy/controller，不让估计百分比自行宣布完成、切换或批准恢复。<!-- source-family:SF-2026-ARXIV-2603-17312 -->

进度分母还可以在标注时固定：把同对象的连续操作按动作类别分配权重，区分达成、仅尝试与撤销早先贡献的发生项，以保留credit除以已观察净贡献加必要剩余动作的预算。[NimCritic的受限分支](https://arxiv.org/html/2610.32776v1)允许后来操作撤销另一子任务的credit，但这个监督账本依赖最终观察与剩余动作假设，动作内部仍按时间插值，不是速度无关的物理完成量。推理则是另一接口：完整video先离线切成对象段，各段从零并行评分，再按帧数汇总先前exit与当前曲线；先前exit在后段保持固定，不能把标注的跨段撤销能力算成已实现的在线全局状态。窗口内只读已观察视频并重用其KV，未来视频仅供训练；训练时替换历史anchor后重新编码相对增量，使还原值仍等于同一absolute标签，能训练抗历史误差，却不证明自回归漂移消失。完成head单独受监督，连续rank、terminal分类与物理成功须分验；增加预测或对齐时某些完成/正向rank反退，共享分段也显著改善其他critic，不把整管线收益唯一归模型。全clip标注/人工核、分段、双流预测训练、完整观察编码/cache、逐窗denoising与用途回归均计费，进度only不等免费实时。分解、credit或观测支持失配时，保稀疏独立完成检查、普通短窗估计与已验policy/controller，不由百分比、召回率或离线composer批准阶段切换、恢复与安全。
<!-- source-family:SF-2026-ARXIV-2610-32776 -->

对含失误与纠正的示教，进度标签也不必处处随时间单调增加。若人工能标出局部错误后“开始纠正”的时刻，可在其附近以偏好约束提出先降后升的局部value形状，在其它区间另保粗时间进度/终局标签，再用预测value差为离线动作chunks分配克隆权重。[ReTVL的受限分支](https://arxiv.org/html/2606.24633v1#S3)只覆盖有清晰恢复的局部retry：开始纠正不等错误发生或恢复完成，探索、失败纠正、碰撞与不可逆失败也不自动满足这份谷形假设。Soft window减少边界压力却不创造成功真值；较高全局时间相关、retry附近下跌、末态分类与真实动作成功须分别验，局部排序更好也可能损全局标定。应共同保retry来源/排除人口、时间与采样窗、全局锚/偏好混合、value版本及chunk归一/阈值；离线权重不是在线安全gate，负进度也可能误删有用动作。额外人工标注、完整示教、value/策略训练、全帧评分和真实控制回归均计费；恢复假设、标签或任务质量失配时，保可信成功示教、较保守权重/原BC与独立controller，不由一条平滑进度曲线批准一般纠错能力、真实价值和物理执行。

<!-- source-family:SF-2026-ARXIV-2606-24633 -->

人工retry标签不可得时，还可只修正已有时间进度，再让原动作学习器消费：在近似相同时间进度带内，从每个其他episode挑一个视觉相似frame，过滤弱匹配后按episode平均其进度，无支持就保原时间proxy。[UR-VC的受限分支](https://arxiv.org/html/2607.12892v1#S3)避免同一episode的密集相邻帧反复占权，再将修正进度的chunk差分变成优势条件标签；它不新增value model，却仍依赖demo与可重复视觉阶段，不是无需监督的真实价值。时间带只限制改变量，视觉同像异状态、不同历史与系统性检索错误不会被平均消除。所报实机对照相对无优势标签，而非raw-time优势，不能将收益独归校正；额外embedding、全库检索、标签、policy训练及独立成功检查都计费。支持、标签或任务质量失配时，保原时间标签/无优势BC、较短反馈与已验controller，不让平滑进度或更高覆盖批准物理完成、阶段切换及安全。<!-- source-family:SF-2026-ARXIV-2607-12892 -->

### Policy 内部的 Latent Memory 是 Episode State，不是 Agent Memory

单帧或短 action chunk 足以处理局部连续动作，却无法长期保留遮挡物体、阶段进度和失败上下文。[LaMem-VLA的受限分支](https://arxiv.org/html/2607.07608v1#S3.SS3)按来源而非年龄划分两份vault：短期库存视觉token压缩后的key/value，长期库存action-query输出hidden；不是先把近期观察放短库、再由curator批准晋升到长库。各库超容量时合并相邻最相似单元，当前多模态query分别检索，再凝成固定数量、带来源embedding的latent，前置到VLA输入供action-query读取；action hidden仍是policy派生状态，不是动作执行成功的事实。<!-- source-family:SF-2026-ARXIV-2607-07608 -->

```text
current observation / instruction
→ compressed visual key/value vault + action-hidden vault
→ per-vault bounded update / retrieval / fixed-slot condensation
→ source-tagged latent prefix + current inputs + action queries
→ action expert proposal / controller validation / fresh observation
```

这类 memory 仍是 model-owned、episode-scoped derived state：identity 必须绑定 policy revision、embodiment、episode、
reset boundary、observation frontier 与 compression rule。它不能覆盖 sensor observation，也不能继承 Agent Memory 的
跨 session ACL、provenance 与删除语义。合并或检索错误会固化 stale belief，长期 latent 还会增加训练 credit horizon、
debug 和 retry 复杂度；短任务、可完整观察环境或每次 reset 都更换动力学条件时，无状态 policy 仍更可靠。

快慢记忆还可采用不同坐标，而不是同一种 latent 的两份队列：慢路维护由观察构成的 voxel scene map，以重构差异提出更新；快路 FIFO 保存近期原编码 token，再分别检索/Attention，给 base 与 arm 动作分支提供条件。[EchoVLA 的受限分支](https://arxiv.org/html/2511.18112v1#S3)增加的是空间持久性与近期细节的不同消费接口，不把 scene map 变成无误环境状态，也不由共享条件证明两路动作始终协调。作者声称跨 episode 使用地图时，地图来源、pose/depth、初始化与更新阈值、train/test 及 reset 隔离都须明确；未披露处不补完整可执行 recipe，旧场景状态也不能静默跨任务继承。原多模态预训与示教筛选、建图/原 token 驻留、双路读取、全部去噪和实际控制回归均计费，有限表值冲突与局部反退保留，不从平均成功率推出稳定地图收益。定位、记忆新鲜度或协调质量不合时，清除/隔离派生地图、缩短 FIFO，保可信当前观察、原短窗 policy 与独立 controller。<!-- source-family:SF-2025-ARXIV-2511-18112 -->

历史状态也可只保一份由上次 action hidden 派生的向量，让它承担两个消费者：初始化本次 action placeholders，并与当前视觉/文字共同产生权重，重加各层视觉 Attention。[AVA-VLA 的受限分支](https://arxiv.org/html/2511.18960v1#S3)因而把动作连续性和当前信息读取联系起来，但这不是已校准的 POMDP belief，也没有主动移动相机取得新观察；soft reweight 不等硬裁 token 或真实重要性。有限展开中的 detach 决定梯度能走多远，state索引、episode归零、采样间隔与policy revision必须同版保存，不能从递归名称推出无限历史学习。额外适配、状态/Attention和动作求解仍付费，排序剪枝是另一执行分支，部分任务/扰动/强剪预算会退步，未测全链时延不能改称实时省算。历史、索引、当前观察或净质量失配时，重置派生state、保当前全视觉与原policy/较短chunk，由独立controller决定动作，不让记忆或热图批准环境真值与物理安全。<!-- source-family:SF-2025-ARXIV-2511-18960 -->

保住记忆身份后，还要验证策略究竟读了事件，还是把经过时间当作进度。若训练中的物理事件与采样slot/时间戳高度相关，记忆模型可能用后两者推断“已经做了几次”；在不增加真实事件的pause或fidget中，仍可能提前推进。[受限VLA记忆干预](https://arxiv.org/html/2611.14488v1#S4)用frame、stamp及null-slot的分离控制定位这种捷径，不能只由一次同时删帧与删时间戳的对照归因。按事件而非均匀时间写入可作为替代分支，但模拟器特权event detector只是诊断，部署还会漏事件、误合并真实回返，短暂停顿恢复也有限；持续时间本身是任务变量时更不能一律删除clock。Detector、重训、存储和完整任务回归均付费，时间与事件支持不可靠时，保真实新观测、已验短窗/显式计数及独立controller，不把更大memory或一个仿真成功率当作可靠进度。

<!-- source-family:SF-2026-ARXIV-2611-14488 -->

当视觉、intent与动作自身已有各自读取支路时，下一项选择是让谁决定它们当前如何融合：可把既往action与proprioception送入GRU形成episode内派生状态，再让该状态为各层的branch输出提出soft混合权重，而不永久沿用一个静态融合向量。[受限历史门分支](https://arxiv.org/html/2606.27872v1#S3)改变的是gate的条件producer，不重新证明三份支路已语义解耦；无phase标签的状态也不等校准posterior、执行错误检测器或真实任务进度。原文跨层与跨时hidden记号未闭时，不补通用状态更新recipe；所有branch仍计算，soft权重也不签稀疏省算。有限中层门仅略优静态向量、全层门反退及任务分项反退，不能把一次成功曲线解释为intent/vision的因果占比。历史状态、reset/episode、层集合和policy需共同绑定，GRU、各branch与完整训练/动作和真实闭环回归均付费；状态失配、质量或deadline不足时，清理受影响派生状态并保静态融合、原policy和真实重观测/独立controller，不由80.8Hz名义forward批准物理时限和安全。<!-- source-family:SF-2026-ARXIV-2606-27872 -->

#### 复原环境和复原策略，何时要成对进行

新 episode 的状态清空，与从同一 episode 的模拟快照继续，是不同的恢复合同：若 policy 把预测阶段回馈给下一次动作，只还原环境中的物体与机器人状态，并不等于还原了生成动作的条件。应把环境 snapshot 与对应 policy revision、阶段 belief 和恢复边界成对管理，不能把恢复后的同一画面当作内部状态必然相同。[一项 π0.5 的受限配对对照](https://arxiv.org/html/2610.37917v1)在 BEHAVIOR-1K 的100任务、每任务4实例中，移除 stage-belief restoration 会降低进度分；快照重启虽减少模拟步数，却没有显著提高每模拟步的成功数。这里支持的是该有状态 policy 的恢复条件，不证明任意 latent 都必须持久化，也不让模拟器的可重置性变成物理世界可回滚；快照、policy state 或时钟不匹配时，应重新观测并回到已验初始化/控制路径，恢复、存储与完整闭环回归仍须计费。
<!-- source-family:SF-2026-ARXIV-2610-37917 -->

仿真中一组观察与动作是否属于同一引擎状态，还须由frame排队合同确定，而不只看客户端调用是否同时发出。一条[UE仿真接口分支](https://arxiv.org/html/2607.06701v1#S3)以begin/end队列安排调用，用future及至多一个pending transaction把事务内操作置于同一UE frame的约定次序；这不保证两次相邻transaction恰好处在相邻frame，paused/single-step还需各自前提。这里transaction表示执行编排，不是带原子rollback的数据库事务，也不使GPU渲染结果即时可读；shared memory省去额外IPC复制，仍可能支付GPU读回和同步。应将引擎frame、step/暂停状态、动作与传感器请求、返回完成及policy观察边界共同保存，不能把画面相同或future就绪推成真实动力学等价。插件/反射暴露、队列、渲染与读回、控制和独立闭环回归都付费，更多render latency换吞吐、Win11/4090的FPS不认证机器人sensor-to-actuator deadline。状态、时序或预算失配时，保显式单步/同步取证、已验simulator和较保守controller，不由同frame或零额外IPC批准物理保真、零拷贝全链和安全执行。<!-- source-family:SF-2026-ARXIV-2607-06701 -->

快慢记忆也不必都由学得的 curator 维护。另一条 episode 内分支将冻结视觉语言主干的读出接入两组固定 EMA：一组逐帧更新，另一组只在较稀疏的 chunk 边界更新；query 与动作/图像读出仍可训练，但传播系数不由短截断梯度学习。训练时每个 batch slot 顺序消费自己的 episode，并在换 episode 时清空状态，避免把轨迹分块的方便变成历史丢失或跨任务污染。这用较慢更新减少覆写，却增加陈旧记忆；固定 forward 不等于获得长程 credit 或保留所有信息。[受限消融](https://arxiv.org/html/2603.12942v1)支持两级互补，冻结传播的对照仅覆盖单任务，重建过去观测还增加训练支路。query、connector、状态维护和回归均计费，复用旧 action chunk 提高控制频率也不是更多 fresh 推理；短任务或记忆失配时仍回无状态/短窗 policy、清空受影响状态并重新观测，不由记忆分数批准物理安全。<!-- source-family:SF-2026-ARXIV-2603-12942 -->

固定更新率之外，未来预测还可以反馈到记忆写入，而不只在训练期塑形表示。一条[受限的预测调写分支](https://arxiv.org/html/2611.00634v1)以进入本步的记忆、当前视觉特征和本次action expert的hidden state预测下一次重规划特征；新观察真正到达后，才比较缓存预测与实测特征，用同帧空间中位数与MAD归一化的相对误差，缩放recurrent模块提出的候选更新量。未来预测的损失监督记忆学习，在线误差则调节写入；动作读取更新后的记忆与当前观察，不把预测未来本身当已获得的action条件。空间归一化对各位置误差共同增加同一常数不变，因此它不是绝对不可预测性、关键cue价值或安全概率；首观察无旧预测时跳过调节，episode/reset必须同时清理记忆和forecast。π0.5上的增量消融只支持既定训练下这两项作用的局部收益，不证明所有记忆任务都由该门改善。联合训练、预测器和记忆读取仍付费；误差失准或控制时限不足时，保留已验固定更新、短窗/无状态policy与独立controller，不让较大的写入系数取得物理提交权。<!-- source-family:SF-2026-ARXIV-2611-00634 -->

历史还可以按保真粒度而非快慢更新时间分层：保留任务起始anchor与近期frame的完整KV，为每个frame另存少量gist；当frame离开近期窗口，只释放其完整KV，后续video/action仍读取该frame的gist。[MemoryWAM的受限接口](https://arxiv.org/html/2606.20562v1#S3)将当前clean观察prefill一次，再让action denoiser读历史；video prediction只作训练监督，不要求部署先生成未来画面。每frame gist持续累积，所以只降低历史增长系数，不是有界总状态；名义15倍只对应长历史token压缩，不代全部KV或HBM节省。

这种保留规则没有让gist成为原观察或已验证的充分state，也未实现学得的写入/遗忘controller与漂移重置。Anchor并非每个任务都有益，单层cache计时与chunk内控制频率也不代表完整policy的fresh决策deadline；原预训、全部记忆训练、持续gist/高精度窗口、编码与去噪及真实闭环都计费。应绑定episode、观察frontier、frame位置、gist与policy版本，另定历史总预算和失配后的真实重观测/保守控制；这些是部署工程边界，不归作论文已验证恢复。细节或总预算不足时，保较完整历史/较短任务、原短窗policy与独立controller，不由局部成功率批准无损持久记忆或物理安全。<!-- source-family:SF-2026-ARXIV-2606-20562 -->

#### 任务内会变化的权重、对象地址和读写时刻

Episode内状态也可以是一组会更新的fast weights，而不只是latent或固定EMA：外环学习初始化与特征，每层/head在内环由当前K→V重建写入小MLP，再让Q读取，经gate接回policy。人类示教可先写、机器人轨迹再读写；按轨迹reset、每次写入和action-chunk anchor须保持同一时间身份。[受限TTT-VLA对照](https://arxiv.org/html/2610.32094v1)中，截断反传保留fastweight数值，却在片段边界切断credit，故历史仍在不等早期cue得到下游监督；反过来，短化整对示教、连通全梯度也未自动恢复目标选择，且同时改变数据与训练条件，不能把截断认作唯一根因。GT-state与录制图像的离线MAE可改善而实机成功更差，换human memory后近乎不变亦不识别写入、保留或消费哪一环单独失败；额外contrastive成本也未买到稳定收益。完整轨迹/示教、FP32 faststate、所有内环/外环训练与真实行为回归均付费。Cue消费、credit或实机质量不明时，保留原短窗policy、明确历史条件与配对动作审计，不由有可更新memory、低离线误差或完整梯度批准示教已被有效利用和物理执行。
<!-- source-family:SF-2026-ARXIV-2610-32094 -->

Fast weights还可以只开放在视频分支，而不在机器人执行时持续改写整份policy：在video/action experts共享信息的模型中，用无动作标签的人类视频重构K→V记忆并预测视频，由机器人视频query读出残差，再经原jointattention影响动作分支；外环仍以配对机器人视频和真实动作监督学习如何消费这份更新。部署时冻结backbone、慢速投影与初始化，只在目标任务的人类视频上适配快权重，随后动作rollout保持它们固定。[WAM-TTT的受限接口](https://arxiv.org/html/2607.06988v1#S3)因此不同于在线边行动边学习，也不取消机器人训练标签；按归一化phase配对是额外条件，错相位可伤控制而不由重构loss直接告警。有限实机表记录partial progress而非全任务成功，StampPaper反退也不支持普遍迁移；配对/元训练、测试内更新与完整闭环回归都付费，未报全控制时限。视频支持、相位或原动作质量不合时，保留冻结原policy、显式示范条件与独立controller，不由较低inner loss授可靠模仿或物理安全。<!-- source-family:SF-2026-ARXIV-2607-06988 -->

目标追踪的episode memory还可以按身份判断的质量提出写入，而不对每帧采用同一EMA：先将当前目标位置读成有限空间区间或invalid，再以预测entropy提出confidence，用前一时刻的候选与置信对历史记忆作受限融合。[TrackVLA++的有限分支](https://arxiv.org/html/2510.07134v1#S4)把当前读取与前步写入分开，不能将两个clock拼成当前真值已即时验证；低entropy共错仍会固化错误目标，invalid、首有效写入与全零权重也须有明确guard。训练中的simulator位置/mask监督，不是部署新传感器，额外TIM tokens也不保证信息更充分。全部视觉/QA与追踪监督、reasoning、记忆维护、网络和真实闭环回归均计费，CoT可提高成功却降低FPS，更多memory也有分项反退；目标可见性、身份或deadline失配时，保较完整真实观察、短窗/无状态policy、清空受影响记忆与独立controller/停止接管，不由置信门、遮挡后重识别或平均追踪率批准正确身份与碰撞安全。<!-- source-family:SF-2025-ARXIV-2510-07134 -->

历史还可以按对象候选分别保存，而不是让一份全景latent承担所有身份：每帧让视觉patch在若干slots间竞争，把前帧最终slot作为本帧细化的初态，再为每个slot维护自己的递归状态。训练可要求该状态重建邻近过去与未来的slot表示，鼓励保留局部运动历史；未来target是训练监督，不是在线新增观察。[受限对象记忆分支](https://arxiv.org/html/2511.11478v1)将这些状态交给关系读出与动作head，但相同slot编号、邻帧对比与连续初始化只提供绑定偏置，遮挡或相似物交换仍可能错绑，不能把slot当真实对象ID或已证明充分的belief。

动作consumer还须声明是否读取外部进度：该分支实测的弱基线同时消费oracle对象subgoal，再结合当前视觉生成关系tokens，不能由其局部成功或子目标完成率证明自主长期记忆已经解决。对象候选/状态、episode与chunk边界、过去/未来监督和oracle来源应共同保存，分别比较无oracle、相同oracle支持与不同历史窗口的完整任务和进度；这些是采用前需要的对照，不是原实验已全部完成。示教/对象标注、视觉与slot迭代、状态更新、重建训练、oracle维护及全部关系/动作和闭环回归均付费，少量slot不等整条policy固定内存或更低延迟。身份、进度权限或预算不可靠时，保原始观察、较完整历史或可信外部进度/短窗policy与独立controller，不让预测slot、oracle条件下的局部进度或记忆名称取得物理执行保证。

<!-- source-family:SF-2025-ARXIV-2511-11478 -->

当早先cue决定后续分支、当前画面却已趋同时，历史还可先区分“保存什么”与“按什么路径寻找”：把当前视觉与本体特征写入固定latent slots，以已执行state path的截断signature及其增量产生写读地址，再经adapter送给原动作head。[受限轨迹寻址分支](https://arxiv.org/html/2606.14551v1#S4)不把signature本身当cue内容或动作标签；slot门控仍可覆写旧证据，有限阶key也不保证唯一识别所有历史。连续path的时间重参数不变性不能直接传给离散delta、每步写入和完整policy，训练从零扫描有限first/tail历史与部署逐步cached更新也须另验状态分布。Signature阶数与state维度、归一统计、episode/reset、slot版本和观察frontier应共同保存，全部编码、寻址/读写、adapter与训练回归都计费。局部stage progress或与原行动一致的诊断不等完整任务正确、安全或控制deadline；寻址冲突、覆写或时钟失配时，清空受影响派生状态、补真实观察，保留较完整历史、短窗reactive policy及独立controller，不让固定slot或一个高consistency分取得物理提交权。
<!-- source-family:SF-2026-ARXIV-2606-14551 -->

Episode 内的历史状态还可以通过多本体教师的动作监督形成，而不先显式输出动力学参数：在模拟中为每个固定本体训练读取完整状态的teacher，先用teacher轨迹预热，再让student按自己的动作采集轨迹，由对应本体teacher对当前访问状态重标动作。部署student只消费实际可得观测与自身动作历史，递归状态承担条件适配，不获得teacher的真实motor state或本体参数；[受限四旋翼对照](https://arxiv.org/html/2509.11481v1#S4.SS2.SSS2)支持这份采集者、监督者与部署输入的分工，不证明隐状态唯一辨识真实动力学。参考轨迹经误差输入造成的变化也可能被误认成物理响应，传感器与固件延迟因此必须进入训练支持及真实闭环验收，不能只扩大静态参数范围。多teacher训练、当前student rollout、重标、状态估计与实机回归全部付费，模拟probe可读、较小网络和有限长轨迹均不签发任意时长、完整deadline或物理安全；原奖励与滤波数值式未闭时不照录成执行recipe。历史、时序或本体支持失配时，重置受影响状态、刷新观测并保留已验专用controller与停止接管，不让适配latent替代真实反馈和安全边界。
<!-- source-family:SF-2025-ARXIV-2509-11481 -->

特权 teacher 不必在自己的轨迹中展示探索，student 才可能学会取证：先让 student 在部分可观测条件下采集自身 history，再在相同隐藏任务中另采 teacher 轨迹，以这份 history 和 teacher prefix 监督后续 expert actions。[ASTEROID 的受限分支](https://arxiv.org/html/2610.30105v1#S5)不同于给 student 每个已访问动作直接重标；一般 POMDP 还需从实际到达状态接管采后缀，不能任意拼接别处轨迹。学得的条件动作分布不等 Bayes-optimal 或可安全探索，teacher 未支持的信息动作、history 分布失配仍会失败。特权专家训练、student rollout、全部标签与拟合都付费，较少环境步数不等全流程便宜；未知动力学或真实探测不可隔离时保原专用策略、可审计观测和独立 controller/停止接管，不让历史适配取得物理试错权。<!-- source-family:SF-2026-ARXIV-2610-30105 -->

特权teacher回报高，也不保证它的动作可由student实际可见history模仿：不同隐藏状态可能给出同一观察，却要求相反动作；student访问状态重标或扩大记忆窗口，并不会自动消除这份信息歧义。[受限distill-or-decide对照](https://arxiv.org/html/2510.03207v1)将短窗近似belief与从belief识别真实state分开：有限、独立观察扰动和特定确定性转移下的条件保证，不外推到任意随机动力学或连续像素policy；长窗更像完整belief也不等动作已确定。一个替代分支是在更大执行噪声的latent环境中重训teacher，使它少依赖student无法稳定分辨的状态差异，再蒸馏给固定观察/执行条件的student，而不是部署时简单加噪。它不再只按原环境下teacher回报选专家，并付出额外训练预算来改善可模仿性，有限模拟中也依赖任务与student噪声，不能由一个belief proxy或state预测MSE证明真实歧义、更不保证平滑teacher普遍更好。应共同绑定teacher/student输入权限、history与动作、环境噪声和采集人口，支付所有特权专家/学生训练、重标、选参及独立闭环回归；信息或动作质量失配时，保留直接部分可观测RL、较完整真实观察和专用controller，不由teacher高分或更长记忆批准物理执行。<!-- source-family:SF-2025-ARXIV-2510-03207 -->

冻结的单帧 VLA 还可把历史条件接到 prefix attention 内部，而不另训 curator 或追加图像 tokens：仅在选定层保存带帧时间的 pre-RoPE K/V FIFO，以当前 K 在同一 key 空间读取历史 K/V，加 frame-gap recency bias，再 residual 加到当前 K/V、按原 per-token norm 重缩放并使用当前位置编码。层集合、缓存寿命、寻址、时间偏置与注入是五个独立选择；这改变当前 attention 状态，不是标准 AR 历史 K/V 的无损复用，保 norm 也不保方向、分布或控制安全。[TempoFit 的有限 VLA 对照](https://arxiv.org/html/2603.07647v1)中，全层读取、更多历史及不重缩放均可退步；当前项何时入库、reset/refresh 与 self-match 协议未完整披露，不补成可执行通用实现。缓存、检索、重缩放及原模型训练/维护均计费，模型逐步平均时延不替代传感器—动作 deadline；旧状态失配或动作回归时，清理受影响记忆、重新观察并回单帧/短 chunk policy 与真实 controller，而不由免新增训练批准物理提交。<!-- source-family:SF-2026-ARXIV-2603-07647 -->

#### 物体复位后，哪些历史仍然有效？

但物理试验结束不必然等于隐藏动力学条件结束：重复操作同一根绳时，机器人与绳复位到规定初始条件，材质、阻尼和执行器响应仍延续。此时可以让有限的动作—观测响应 context 跨 trial 留存，在真正换绳等动力学条件改变的 episode 边界清空；训练回报的 bootstrap 仍可在每次 trial 停止，不能把三种 reset 混成一个开关。这样可在不更新 policy 权重、也不显式拟合材料参数时利用前次试验，但要为 context 标注所关联的物理对象与动力学身份，限制长度，并在旧响应不再有效时失效。受控模拟中的同权重留存/清空对照支持这条状态寿命划分；有限实机三次重复改善只说明可行性，不单独证明记忆因果。传感器或校准条件改变时清空旧记忆是由状态身份边界推导的工程判断，而非该实验直接验证的效果。<!-- source-family:SF-2026-ARXIV-2609-23432 -->

“换一段记忆后动作变了”只能证明 policy 对历史敏感，不能证明它选中了该历史真正要求的动作。若要把 memory 宣称为控制证据，应构造当前观测、非记忆状态和随机种子相同、但真实历史不同且应采取不同行动的成对场景；交叉喂入两段历史后，同时测动作变化、对应世界中的正确性、物理结果和重复试验稳定性。此审计把 memory sensitivity 与 warranted choice 分开，尤其能暴露“记得过去却据此做错决定”。代价是成对环境和正确动作标签难造，离线可重放不保证真实闭环可重放；物理平台的操作误差仍须独立计量。Counterfactual Memory Audit 的证据只覆盖所述 Mem-0 场景和有限双臂实机，不证明通用机器人记忆有效或安全；无法构造配对时，应保留较弱的行为敏感性表述，并以实际任务结果另行验收。<!-- source-family:SF-2026-ARXIV-2609-27247 -->

具身记忆的评价也不能停在“历史里是否含目标图片”：过去动作改变了环境，接触失败还可能揭示不可见约束。要在同一可执行 episode 中保留 observation、action、feedback 的时间身份，并分别测试视觉线索、动态位置、交互后状态与经验迁移；移除决定性线索或替换历史的配对干预，才更接近证明下一步行动依赖了记忆。更长的原始视觉 Context 也不必然更好，它可能增加延迟和干扰，而结构化 scene/spatial/event memory 又引入抽取错误与状态过期。作者的 2,554 个模拟 episode、四类任务及部分配对干预支持该评价合同，不能证明真实机器人安全或所有场景都应采用同一三层记忆；可直接观测、短任务仍可不用持久记忆。<!-- source-family:SF-2026-ARXIV-2609-28236 -->

慢反思也可以不直接重写快 policy 的动作规则，而先把执行记录整理为结构化经验，再由快 policy 的当前视觉表示提出 query、经验表示提供 key/value，经 cross-attention 融入下一步 action feature。这给出了从语言反思到动作网络的具体交接对象：经验编码与当前 observation 不同，前者只是派生条件，不能代替后者或 controller 的动作验收。受限模拟导航中的分组件对照支持这种分工的可行性；指令风格转换仍是另一组件，不能把联合提升都归给经验融合。<!-- source-family:SF-2026-ARXIV-2601-09111 -->

这种交接增加反思调用、经验编码、维护与读取成本，原评价没有完整匹配这些 slow-reasoning 成本，不能由快模块推断全链实时性。经验应绑定来源轨迹、策略版本、适用环境与失效边界，读取后仍与 fresh observation 校对；环境或指令已变时，旧经验可能把错误概括带入动作。有限模拟的 SR/SPL 口径不一致不用于量化基线增量，经验库容量的不同 slice 也不支持通用最优值；没有实机闭环或物理安全证据时，保留 reactive policy 与原控制器作为回退，而非把慢反思当安全保障。

保留历史不等于每步都应读历史。若当前观测已足够，长 history 的检索与融合只会增加噪声和控制延迟；一种受限的 read gate 先分别训练不读与读取历史的 policy，用另一数据分割上两者的 action-prediction error 比值为独立二值门生成 proxy 标签。门冻结后，再用完整训练数据训练最终 policy，部署时由门决定历史 cross-attention residual 是否进入动作提案。这把“历史是否值得读”的校准责任与 episode memory 的写入、缓存及 controller 的动作验收分开。<!-- source-family:SF-2026-ARXIV-2604-18933 -->

两套预备 policy 的误差比不是最终 policy 的逐步反事实记忆必要性，也不能证明动作在环境中正确；门标签会受数据分割、历史噪声与缓存窗口影响。独立校准和最终重训增加 rollout、训练与读门成本，过长历史仍可能拖慢控制。短任务或校准不稳时，直接使用 memory-off policy；即使门选择读历史，fresh observation、状态身份及物理安全验收仍由原 controller 负责。作者的联合训练反益和有限任务对照只支持此条件分支，不给出通用实时 SLO 或安全保证。

决定读历史之后，还可以把“学会找什么”与“本步读多少”分开：用示教轨迹生成历史问答，让同一encoder和检索backbone同时承担QA与动作监督，两个输出head分工；部署动作仍读真实观察与历史，不把VLM答案当低层命令。[HALO的受限分支](https://arxiv.org/html/2606.25136v1#S3)以辅助QA鼓励寻找任务证据，再按当前query只对top-k候选重归一读取，候选buffer仍保存，因而少读不等少写、常数总状态或无检索延迟。自动QA的摘要/过滤仍可漏掉控制细节或保留捷径，较会答历史问题不证明动作消费了正确因果信息；局部动作分布JSD更低也不是逐步状态、更非物理结果等价。有限任务中专用空间/计数先验仍可更好，k过小会漏cue、过大又引噪，不能由一个最佳k授信息充分或普遍稳态。示教、QA生成与judge过滤、每任务联合训练、全部history编码/驻留/候选打分和真实闭环回归全计费；QA、历史身份或控制时限失配时，保较完整可信观察、已验短窗/无状态policy与独立controller，必要时重观测或停止，不由稀疏retrieval与低aux loss批准长期安全。<!-- source-family:SF-2026-ARXIV-2606-25136 -->

写入频率还可以由完成事件决定，而不在每个控制步重新编码全部历史：把刚完成子任务的visual/state片段压成一份固定query latent，跨段保存，动作expert再逐步读取这些latent生成调制，原timestep条件继续保留。这里每份latent只来自自己的segment，不递归吞入此前memory；少写入不等少读取，短码也不自行成为计数器、真实完成标签或无限长历史。[WeaveLA的受限接口](https://arxiv.org/html/2606.17463v1#S3)要求把事件边界、segment身份、动作侧读取与episode reset共同验收，不能让模拟器oracle边界直接替部署触发器负责。

训练memory时还要看动作消费者实际读取的raw尺度，而不只看归一化projection上的语义loss：后者平稳仍可伴raw latent范数收缩与动作失败。分阶段先做动作grounding/warmup、再加语义监督是一条受限分支，不证明范数已归零、唯一失败因果或所有联合训练都错；部署latent-shift触发在部分任务退到memory-off，完整阈值配方也未闭。片段编码/保存、每步cross-attention/调制、分阶段训练和全部trigger/闭环回归均付费；边界、尺度或重复计数不稳时，清理受影响派生状态，保较完整观察、显式可审计计数/完成检查与原policy/controller，不由8tokens、小量实机成功或低aux loss签发任意重复能力与物理安全。<!-- source-family:SF-2026-ARXIV-2606-17463 -->

### 瞬态视觉证据需要在消失前完成写入决策

首帧和近期窗口仍可能错过中途短暂可见的证据。另一条[受限事件记忆分支](https://arxiv.org/html/2606.20092v1#S3)从action-horizon的hidden预测未来哪些执行位置值得存帧，经局部peak与cooldown提出写入日程，到真实时刻才把已观察原图加入有限FIFO，再同固定anchors交给动作模型；它预测的是何时取证，不是提前生成未来事实。离线完整示教/VLM事件标签与逐步撤teacher-forcing训练这份日程，score不是已证因果utility，NMS也不保证只留下真正新证据。误触发会挤走仍有用的早帧，chunk缩短又同时改变观测/控制节奏，不能把全部收益归给foresight。作者高事件密度/长任务承认buffer饱和；平均chunk时延从单帧.36s增到完整1.09s，不等motor Hz或尾deadline，真机四任务各20次也不证明开放环境可靠。标注、额外原图tokens/编码、全部训练/FIFO与闭环回归均付费；事件支持、关键帧保存或时限失配时，保固定近期窗口、较完整raw历史、重观察与独立controller，不由稀疏记忆分数批准动作安全。

工程上还须保留写入时间戳、来源与替换记录，动作policy只读取已提交记忆，不因当前需要而重造过去；过密写入趋近dense history，过疏仍会漏cue。短任务或信号未校准时，保已验的固定窗口、周期采样或人工里程碑；身份或时间冲突时重观测、降级或转人工。这些部署要求不是论文已实现的恢复保证。
<!-- source-family:SF-2026-ARXIV-2606-20092 -->

也可以等事件发生后再决定存哪帧。例如夹爪减速，可能是夹住了杯子，也可能只是在等下一条命令。[KEMO](https://arxiv.org/html/2606.23589v1#S3) 计算短窗内关节位移范数的均值，运动越慢分越高；等一小段后确认局部峰，再与上次入库图像比较视觉差异，过滤重复帧并限制最短写入间隔。要保留这段候选图像，且只有确认后才能查到它。查询时用当前视觉表示读取按时间排序的历史，经门控残差加入；训练还可提高事件附近样本的损失权重。若杯子被挡住，关节仍在运动，旧位置可能在减速之前就已消失。这时靠暂停检索不能补回漏写的帧。

在双臂按顺序盖住方块、再逆序揭开的实机任务中，固定检索与门控、关闭事件加权后，均匀采样、仅存近期帧、事件选帧分别完成 0、1、3 次（各 12 次）；再加入损失加权才到 9/12。不能把全部差额归给选帧。换成抽屉物品替换任务，完整方法能推进部分阶段，却没有一次全程成功。选择窗口、容量及重试时的写入规则仍要按任务验证。

瞬态证据还可以在消失前先转成未来子任务，而不只保存供日后检索的图像：让流式视觉与事件状态提出顺序 subtask list，执行时再选当前条目交给低层策略。列表可被消费不等动作已执行，也不是能表达任意条件分支的程序；新条目后清旧事件或视觉 buffer，还可能提前丢掉后来仍需的证据。[PAL 的受限分支](https://arxiv.org/html/2610.29329v1#S4)同时监督写入内容与近似时机，再在自身生成的 memory 状态上用参考标签将错误、重复更新置空，缺失必需更新而超时的轨迹则不用于自标注；这是带特权标签的训练修正，不是部署真值或完整机器人状态分布已对齐。标注、反复自标注/训练、每次视觉推理和实际控制验收均计费，较短 context 不证明完整实时收益。未来条件、列表或时机失准时保原观察、固定里程碑/窗口及重新规划，仍由独立 controller 决定真实动作，不让已写计划代替完成证据。<!-- source-family:SF-2026-ARXIV-2610-29329 -->

写入信号不一定来自另一个语义标注器，也可以利用policy对同一未来的修订：上个chunk已执行H步后，将其剩余K−H动作与新观察下pre-write chunk的前K−H动作对齐，再把动作差、方向/夹爪变化及visual feature差按task历史校准成surprise percentile。统计只用本query之前的数据、部署时冻结；它提示“值得重看”，不证明发生了语义事件，预测错误也会产生峰值。Event与write仍分开：从此前小窗口和FIFO内容中聚类，仅选未被memory代表的新簇，可能零写入或一次多写；mask只用于比较，不能改写存给policy的原始图像。<!-- source-family:SF-2026-ARXIV-2610-22556 -->

[RePlanMem的有限实验](https://arxiv.org/html/2610.22556v1)中，监督phase标签训练的detector与无需keyframe标签的因果surprise部署规则不是同一证明对象；OpenVLA在50episode的cue写入/保留100%也不是任务成功率。真机仅recorded-trajectory replay，无闭环memory增益证据。推理实际写入后再跑一次policy，无写入免第二次；distributed SFT却为整个microbatch跑可微final pass，不能按事件率推导训练等比例省算。Task校准、detector/聚类、mask、FIFO和额外推理均付费，短事件可在H4步间漏掉、渐变可无峰；失配时保留周期/里程碑采样、原memory与fresh observation，分别验写入、保留及真正控制利用，不以surprise或保留率签发安全。

词汇或外观超出动作模型训练域时，也可先修复观察接口，而不让检索结果直接发动作：从外部图文提出属性，重新检测/分割目标，将未知名映射到受训词表，再把对应mask与当前子任务交给策略。[VLA²的受限框架](https://arxiv.org/html/2510.14902v1#S3)依赖另外微调的检测器、verifier及适配过mask输入的OpenVLA，不是给原策略加网页便零训练泛化。外部图片与现场对象可能不符，检测失败会阻断后续判断，memory复用还要绑定对象/环境与新观察。检索、分割、额外模型、微调与闭环验证均付费；证据、对象对应或时限不足时保原视觉/语言输入、重观测与人工确认，不能由词汇替换或定制LIBERO成功率签发真实物体操作许可。

<!-- source-family:SF-2025-ARXIV-2510-14902 -->

## 数据演进：从专用演示到多来源对齐

先不换机器人，只问该在哪些状态上请专家示范。专家轨迹已经覆盖策略常遇到的情形时，直接从示范中学会根据观测历史和任务条件预测专家动作，就是一个简单的起点：行为克隆（Behavior Cloning）。回到[上一章推杯子的例子](25-multimodal-world-models.md#planning怎样消费-imagined-rollout)，假设专家每次轻推都恰好到位，下一步便是闭合夹爪。学到的策略第一步稍有偏差，把红杯推到了右边。侧面相机拍到了偏差，可把成功示范再放十遍，也没有一条告诉策略在这个位置该怎样重新对准杯子。

[DAgger（算法 3.1）](https://proceedings.mlr.press/v15/ross11a/ross11a.pdf#page=4)把“谁把机器人带到这里”和“谁示范下一步”分开。采集时让学习中的策略参与控制，也可以按一定比例由专家控制。对访问到的状态，再问专家“现在你会怎么做”，将得到的状态与专家动作对并入历轮样本，重新训练策略。这样，哪怕专家自己从不把杯子推偏，也能给偏离后的状态补上纠偏动作。生成一段看似成功的恢复视频并不能提供这份专家标注。

这样做需要额外的环境交互和专家标注。若只记“此刻发生接管”，连这一刻专家会怎么动都不知道；即使记下接管瞬间的专家动作，接管前已开始偏离的几步、没触发接管的状态和后续恢复过程仍缺专家动作标签。没接管不代表专家会选同一动作。前文的[相对方向提示](#闭环中的候选修正与执行交接)用更粗的标签训练修正，后文还会用纠正动作反推动作生成的起点；两者都要先问采到了哪些偏差。收集到纠偏示范，并不能替代控制器的安全检查或闭环验证。

用目标机器人遥操作，能直接记录该本体、该控制器收到的命令；代价是设备与人力，覆盖也有限。仿真可以低成本地重置并重复采样，但仿真中的接触未必符合实物。人类视频来源广，却没有直接发给机器人的命令。可以用便携夹爪或不绑定目标本体的轨迹采集更多真实场景，再用少量机器人数据对齐动作与指令：

```text
task-specific robot demonstrations
→ simulation / human video / portable interaction breadth
→ derived state-transition or trajectory labels
→ embodiment and action-schema alignment
→ closed-loop robot validation
```

决定一条记录能监督什么的，是它在哪一步保有证据。视频能显示杯子被抬起，却可能分辨不出手指用了多大力；仿真可给出逐步接触力，但只在该模拟器中成立；真机命令有明确的接收者，也不能代替传感器确认是否抓稳。若缺的是末端力而不是场景种类，继续扩充同类视频未必比在目标夹爪上补一次接触测量更有用。

扩大示教还须拆开任务广度、每任务样本密度和本体来源，而不把三者合成“多样性越多越好”：固定总episode后，选少数相关任务与从每个任务抽少量示教，仍可能同时改变场景、物体与技能支持，不能据此识别任务数的纯因果。[受限机器人对照](https://arxiv.org/html/2507.06219v1)还把示教速度作为混杂量，以观测预测位移并重采时间窗口；预测的条件均值不是真实速度oracle，重采也会改变接触和停顿语义，动态任务不能无条件照搬。应共同保存各轴的支持、原采样时钟、重采规则和目标本体，分别验每任务完成、部分进展和闭环时间；跨本体来源、预训规模及材料共同变化时，只报告局部结果。速度模型、预编码、重采、新policy训练及实机回归都有成本；相关支持、时钟或接触失配时，保目标本体的dense示教与保守采样，不由更多任务、较高平均分或少量幂律拟合批准通用迁移和物理安全。<!-- source-family:SF-2025-ARXIV-2507-06219 -->

专家示教成本还取决于哪些已访问状态值得再标注，而不只取决于从哪里采集。可以在初始policy的无标签rollout上，按状态到现有专家数据的第K近邻距离校准一个固定半径；以后每个episode结束后，只向专家请求落在稀疏区域的动作标签，再聚合训练。它把查询预算交给数据覆盖策略，不是要求专家实时接管，也没有在实际执行前建立安全shield。<!-- source-family:SF-2025-ARXIV-2512-00453 -->

[CRSAIL 的有限控制对照](https://arxiv.org/html/2512.00453v1#S4)将conformal覆盖当作固定policy、exchangeable状态下的理想参照；真实trajectory相关、policy更新和数据集增长都会改变该前提，阈值参数不是未来查询率或安全保证。固定半径允许查询逐渐减少，反复重校准又可能维持查询率；episode后批量请求还可能越过名义总预算。较少专家调用不免KNN距离、校准交互、训练和失败执行费用，Hopper等任务亦有查询成本反退。距离失真、关键接触状态未覆盖或预算不合时，保较密专家示教、显式硬预算和独立controller/接管，不由novelty或低查询率认证动作正确。

### 从人的轨迹到目标本体的控制量

多来源对齐还可以把连续几何与离散预测目标分成两层：先将人手与robot运动映到声明的camera/wrist坐标，再分别量化视觉特征与未来motion供序列预训，最终由连续action head和目标本体IK消费。[METIS的有限分支](https://arxiv.org/html/2511.17366v1#S3)因此不把视觉码当像素重建、motion码当任意本体可执行命令，训练future也不是部署时已有的未来观察。源数据的FK/重建、相机标定、码本和目标本体示教须共同版本化，连续head仍需适配，少量robot数据不等零robot监督。全部多源制备、离散码本/序列预训、连续适配、IK和真实任务回归均付费，局部OOD持平及不同chunk长度不能消成统一净收益；坐标、码支持或控制质量不合时，保native连续示教、显式运动接口与独立controller，不由共享tokens批准无损迁移和物理安全。

<!-- source-family:SF-2025-ARXIV-2511-17366 -->

新本体需要更多动作槽时，还可以先适配序列格式，再学习这些槽与当前观察的物理对应，而不一开始就要求合成出完整可信的协作轨迹。[受限双臂warmup](https://arxiv.org/html/2511.01224v1#S3.SS3)保留一个样本的观察/指令，把另一单臂样本的动作接在其后，以更长序列继续训练，随后再用目标双臂示教学条件映射。被接入的后半动作通常没有当前场景支持，因此这种数据只能帮助适配输出数量/槽位先验，不能当作已验证双臂专家标签；完整token数也不证明单位、robot assignment、顺序或接触正确。<!-- source-family:SF-2025-ARXIV-2511-01224 -->

应把warmup的动作producer/拼接规则、输出schema与停止方式、目标本体示教和最终policy分别保存，分开验格式合法率、条件动作正确与真实协作结果。后续任务图即使显式列出等待、抓取和释放依赖，也不自动取得同步控制或物理完成判据；仍需当前观察与独立controller验收。合成序列免去部分新增协作数据采集，却不免原单臂数据、继续预训、真实适配、长序列解码及闭环回归费用；三行组件移除不构成完整独立因果分解。格式稳定而动作不可靠、角色/坐标或预算失配时，保留目标本体示教、明确约束的原动作接口和已验短步控制，不由14个tokens或可读任务图批准任意团队迁移与执行安全。

多来源先使用同一动作shape仍不够，还须分开坐标、身体与时间：可将机器人末端和人手代理都映到相机frame，把URDF或人类数据源的morphology条件只交给action expert，并按物理时长而非统一步数构造chunk。[ACE-Ego的受限分支](https://arxiv.org/html/2606.17200v1#S3)再让真实robot动作承担主目标，对human伪动作按通道及局部平滑代理重权后提供辅助监督；这些代理不是可校准的物理正确率，归一权重也不等给每个来源设置绝对贡献上限。统一frame没有消除标定、IK、身体动力学与controller，平滑过滤还可能削弱真实快速动作。Drop-one与数据增加对照不独立识别全部收益，少量human增强trial和桌面任务不能签发跨本体或接触安全。视频恢复/筛选、morphology编码、分桶padding、混合训练和真实闭环回归都付费；伪标签、坐标或目标控制不可靠时，保留native示教、robot-only训练、明确时长与独立controller，不让更多human视频或共享接口替代物理验收。<!-- source-family:SF-2026-ARXIV-2606-17200 -->

人类示教即使已有重定向motion，仍缺目标机器人的当前本体状态。一个[受限人形数据分支](https://arxiv.org/html/2610.34186v1#S3.SS2)在目标机器人模拟器中用既有低层controller重放motion，再把模拟关节、hand state与重力方向作为伪proprioception，和原图像、语言及动作监督共同交给policy；缺失的动作槽另行mask，不把零填充当已知控制。这里补的是一个供模型消费的状态代理，不是测到了拍摄人类视频时的真实机器人状态，也不让共享latent action成为跨本体等价命令。

外观差异还可单独调整：去除human手臂并补画面，再合成目标robot手的图像，同时保留原动作、伪state与instruction监督；这让“换图像consumer”和“换动作标签”有机会分别验收，却不证明遮挡、接触或动力学已保真。伪state收益仍受具体模型的状态输入格式约束，序列化截断可使补信息反而伤害策略。重定向/仿真重放、缺失标签处理、视觉编辑、全部预训练/真实本体适配与controller闭环回归全付费；状态可达性、图像配对、遮挡或真实反馈不可靠时，保robot-only示教、原始图像与显式native state/action接口，不由外观更像、同action shape或少量成功率批准零真实标签迁移和物理安全。<!-- source-family:SF-2026-ARXIV-2610-34186 -->

已采示范若含传感或控制噪声，直接删除异常点会损失稀有关键动作；另一分支先分别给state/action做异常检测，再用仍可信的一侧条件恢复另一侧。[DMDR的受限方法](https://arxiv.org/html/2510.14467v1#S3)以AE表示加LOF提出伪clean集合，训练条件diffusion与噪声程度预测器，却依majority-clean和可用条件；两侧都不可信的pair被丢弃，坏但未污染的行为也未被修正。不能把低密度等同坏示范或宣所有数据均能救回，uniform噪声下还可弱于BC。检测、恢复训练/采样与策略回归均计费；clean集合太小、关联噪声或恢复失真时保原始记录、人工/任务分层质检与可信示教，不让生成的“干净”动作取得专家或物理真值权限。

<!-- source-family:SF-2025-ARXIV-2510-14467 -->

修复程序实际完成任务，也不等这条执行轨迹适合让原VLA模仿。可以先在learner已经访问的失败状态中重建起点，用代码policy探索成功后，再对手臂动作加入时间相关扰动并重新执行，只保留成功样本；去除闲帧时保留夹爪命令变化和首尾，最后用冻结base的flow-matching误差筛选纠正段，再与原policy前缀共同训练。[Agentic-Teacher的受限对照](https://arxiv.org/html/2611.17394v1#S3)把任务成功、状态覆盖与base可学性分成三个条件；agent提出的“因果帧”仍是诊断假设，低base loss也不是真实质量oracle，反而可能排掉尚未会的新行为。

轨迹应绑定原policy、重建状态、程序与工具版本、名义和实际动作、噪声seed、保留原帧索引及scorer配置；scorer的chunk horizon不必等训练horizon，不能在重采样后丢掉动作时钟。局部累加消融从原始程序轨迹训练失败到处理后成功，并不分离各组件、数据量及更新预算的全部因果，也不授统一筛选阈值。程序搜索、成功重执行、失败重置/前缀回放、base打分和再训练均付费，模拟器可恢复起点不等真实机器人能廉价复位。修复起点、动作支持或筛选代理不可靠时，保原始轨迹与目标本体可信示教、直接BC/较窄纠正和独立controller，不能由成功程序或低训练loss批准真实安全与净提效。<!-- source-family:SF-2026-ARXIV-2611-17394 -->

设夹爪按开口误差调节闭合力，示教时目标开口 3 cm，杯子挡住手指后实测 4 cm。若把实测值当成下一拍的目标，控制器看到的误差从 1 cm 变成 0；仅靠这项误差产生的夹持力也随之消失。若要训练的是状态预测器，4 cm 反而才是应当预测的结果。这个简化例子不适用于另有力控回路的夹爪，关键是先读清下游接口。

即使用同一只机器人手采集示教，command 与 measured state 仍是两种标签：接触时关节未到达目标，可能恰好来自维持抓力所需的 target–state 偏差，不能把后一个测量姿态直接当成下次应发送的控制目标。[DexPort的受限采集分支](https://arxiv.org/html/2610.32969v1)把部署的 hand–camera 模块装到便携把手上，以少量参数化技能协助人产生手指命令，同时保存目标与测得状态；随后 BC 预测原始腕部动作和关节 targets，不消费 skill ID。技能因此约束采集支持，不是部署策略必须重放的离散标签，也不证明有限技能已经覆盖所有高维动作。复用手和相机减少 retargeting 差异，腕部仍需 controller-to-flange 标定与时间对齐，同本体不等控制器、负载和接触自动等价。只换 action label 的小样本对照支持命令监督的重要性，但状态标签基线也有更长持物时间，完整任务、阶段成功和转速不能合成一个保真保证。采集/技能训练、标定、BC、异步 chunk 对齐及实机回归均付费，野外共训还同时增加数据和部分容量，不能把全部收益归给可携带设计。目标/测量时钟、标定或接触支持失配时，保留两类记录与明确 controller schema，回目标本体示教和已验短步控制，不由更快采集或同一硬件批准任意手型迁移与物理安全。
<!-- source-family:SF-2026-ARXIV-2610-32969 -->

模拟广度也可以先通过在线模仿取得，再把真实域更新限于已采示教，而不要求真实环境提供可直接优化的任务reward：用少量模拟expert与新增交互训练latent dynamics、价值与策略，并以expert/behavior分布的代理信号提出学习目标；随后只用目标域示教适配encoder和policy。[受限在线预训/离线迁移对照](https://arxiv.org/html/2510.02538v1)因此改变的是交互与更新阶段，不是没有reward proxy、真实采集或物理风险。目标优化离线，示教仍可由真实rollout和人工纠正获得；部署state还须绑定相机、mask/物体mesh/pose估计、proprioception与动作坐标，不能从模拟精确状态直接继承观测资格。更宽的关节边际分布不证明联合覆盖或唯一收益因果，更新encoder也不自动保留冻结dynamics的latent语义，应分验目标动作、旧能力与实际消费的组件。模拟探索、专家制备、世界模型训练、真实采集/重置、感知/标定与微调和闭环验证均付费；三任务各十次和局部pose/kinematics gap不签通用OOD或安全。支持、状态估计或净收益失配时，保留目标本体真实示教、直接BC/既有policy与独立controller、停机和人工接管，不由有限成功率批准真实域自行探索或在线更新。<!-- source-family:SF-2025-ARXIV-2510-02538 -->

多来源动作共训还要分别对齐“哪些槽有效”“数值在哪个 frame 中”与“当前由哪种本体执行”。一个[官方披露分支](https://qwenlm.github.io/blog/qwen-robotmanip/)用共享 state–action 向量及有效 slot mask 承接异构维度，将末端 delta 与相机坐标、内外参条件相配，再以 embodiment prompt 和历史 observation–action chunk 给策略提供本体条件。相同维数并不使槽位语义或动力学相同，历史也可能带来 copy shortcut 或过期状态；随机选历史只是训练约束，不证明这些风险已消除。合成/过滤、混合训练与后续 SFT 共同改变时，不能把全部收益归于对齐，更不能认历史在所有任务都更好。标定、数据转换、全部历史编码和训练/闭环验证均计费，少量真机 trial 不认证任意本体迁移或安全；slot、frame或消费者不兼容时，保留目标本体示教、明确 action schema、较少历史与专门适配，由独立 controller 决定真实提交，不从统一向量直接批准跨机器人执行。
<!-- source-family:SF-2026-QWEN-ROBOTMANIP -->

当辅助示教来自不同相机或动作维度，扩大数据不一定要让它们直接竞争同一个目标动作loss；可把带feature–action配对的异构样本放进context bank，经attention形成任务条件表示，而target bank只保留当前本体的目标动作监督。这是改变数据的消费角色，不是auxiliary没有标签或梯度，也不使异维动作自动同义。[受限VLA后训练对照](https://arxiv.org/html/2510.05580v1#S3)中，直接混SFT在增加训练步后仍退，context分工可改善所测目标任务；但更多aux并非每项更好，stochastic KL在长任务还会反退，实际默认使用deterministic分支。Context采样/刷新、编码与额外attention、目标适配和闭环回归都计费，单模型少steps不能直接与多模型训练相减为净GPU-hours；仅LIBERO模拟与局部推理开销不授真实机器人泛化或零成本。上下文失配、目标动作质量或预算不合时，保留本体专用示教、普通多任务SFT或较窄context，由独立controller验收执行，不让辅助数据多样性获得物理提交权。
<!-- source-family:SF-2025-ARXIV-2510-05580 -->

可控模拟器充足时，也可先从程序化交互生产行为，而不把人类动作作为唯一模仿目标：真实地图提供几何支持，初始化、goal、角色和reward/kinematic系数再组合成训练人口，抽样系数显式进入policy观察。[受限对象级自博弈分支](https://arxiv.org/html/2607.13028v1#S3)由C/CPU产生便宜但分支密集的仿真状态，GPU批量学习policy，两端共享host buffer并重叠真实传输；无serialization不等CPU/GPU物理零搬运。多rank还须同步priority、advantage与value normalization统计，否则同一训练配方已分成不同尺度；额外重采样/校正用较少unique样本换计算利用率，不由SPS批准更高样本效率。这里的结构化ground-truth观察不是视觉感知，随机初态和无IL也不等没有日志地图；模拟地图、配置/人群、统计与policy须共同版本化。地图构造、CPU/GPU资源、全部rollout/传输/更新与独立闭环回归都计费；地图支持、真实观测或净质量失配时，保可信固定模拟、目标域示教/原policy与独立controller，不由仿真迁移成绩批准真实物理安全。<!-- source-family:SF-2026-ARXIV-2607-13028 -->

模拟器还可以先供应行为，再由成对图像与场景状态供应视觉接口，而不要求人类动作成为模仿目标：先用向量状态自博弈训练teacher，固定其决策head，让视觉adapter同时匹配动作分布与teacher主子空间中的场景关系；前者约束行为，后者补足同动作logits未决定的表示几何。[TerraTransfer++的受限消融](https://arxiv.org/html/2610.30319v1#S3.SS5)支持两信号的互补，不证明逐坐标一致或通用最优蒸馏。无expert行为目标不等无数据，仍需地图、paired感知标签与目标条件；teacher可见而相机被遮挡的信息也无法由对齐恢复。自博弈、teacher、视觉训练与域适配都付费，评价场景适配、pseudo闭环和特殊scorer须另列；观察不对称、稀有天气或真实闭环支持不足时，保留目标域示教、显式状态估计和独立controller，不由模拟分数批准道路安全。<!-- source-family:SF-2026-ARXIV-2610-30319 -->

多个特权教师还可按技能分工，而不是给部署policy开放额外depth：先以成功模拟轨迹预热多视角RGB学生，再在学生实际访问的模拟状态上请求对应教师动作；用各技能的成功加权行进时间相对教师的缺口，调整下一轮收集比例。[受限多技能导航对照](https://arxiv.org/html/2510.03142v1)增加的是闭环数据分配接口，不是教师动作真值、能力互补的唯一因果或真实域在线探索许可。缺口依赖成功分母与教师质量，零成功/停止规则、相机历史和action frame须明确；成功episode过滤也不保证逐动作正确或恢复覆盖。多教师、全部学生rollout/查询、VQA共训与编码、重采训练及实机回归均付费，等条数不等同状态和总预算；部分单技能指标仍有反退，定性真机与外部服务器平均7Hz不能认证安全或完整deadline，更不能把等待期间沿用旧速度当安全策略。代理、观察/时钟或净动作质量失配时，保留固定/较均衡混合、目标本体真实示教、短horizon重观测与已验controller/停机接管，不让训练缺口自行取得动作提交权。<!-- source-family:SF-2025-ARXIV-2510-03142 -->

### 生成的标签需要什么旁证？

derived label 必须保存 provenance。VLM 自动生成的 state-transition description 是推断，不是传感器事实；固定 clip boundary 可能切断任务；跨 embodiment action mask 可能掩盖坐标和关节差异。

时间对齐还要约束切片怎样消费动作，而不只给每帧附同一时钟。可从可重放日志恢复原子动作span，将切断后会丢失准备—执行连续性的区间合成protected chains，只在链外选边界，并把动作前观察上下文不足、未覆盖gap和超长链作为显式诊断。[EgoCS的受限构造](https://arxiv.org/html/2606.18180v1#S3.SS2)在合法边界上按声明时长/代价选clip，优化的是这份分段合同，不是模型收益；持续环境效果、持续状态与玩家发出的动作也不能因同一timeline就合成标签。Caption只消费裁到本clip并重置localtime、具有可见效应的动作/运动/camera prior，输入按键不等动作已发生，视角差也不等硬件鼠标量。日志/渲染校验、检测与分段、VLM和独立标注审计均付费；原证没有训练或实机迁移对照，生成caption仍可错。边界、可见性或来源不可靠时，保更完整原片段、gap/Unknown及独立监督，不把短clip、游戏oracle或caption confidence批准为真实控制真值。<!-- source-family:SF-2026-ARXIV-2606-18180 -->

第一人称片段还可构成带任务类别的观察监督，而不先为每段恢复机器人的动作轨迹：按时间片及本 episode 上下文提出对象、动作与先后问题，按所问对象是否可见、是否有支持动作与时序矛盾检查，失败的标注回到生成重试。[PhysBrain 的受限分支](https://arxiv.org/html/2512.16793v1#S3)统一的是观察标签的构造接口，不使模板、checker 或答案等于真实物理状态。先对该标签训练视觉语言主干，再把末层特征或相应中间层交给不同动作头时，应分别验观察、时序推断和重新训练后的动作消费；会答视觉问题不等已有机器人示范或无需控制标定。等量监督的有限比较仍有预测、物体运动及操作切片反退，平均 VQA 不能解释全部动作收益。原帧、时序与模式标签、生成/过滤和失败重做、两段训练、动作标注与闭环回归均付费。可见性、标签或本体支持不稳时保原视频、已核监督与目标本体示教，真实执行另由可信控制器验收，不从时序问答批准未来事实、安全或免机器人样本。<!-- source-family:SF-2025-ARXIV-2512-16793 -->

次优动作还可保留在序列中，由每步语言反馈说明失败或子目标进展，而不先将整条轨迹删掉：把反馈embedding与指令、观察和动作共同作为policy条件，再另用辅助head预测下一步反馈。[FOSSIL的受限对照](https://arxiv.org/html/2510.11307v1#S3)中，预测结果只进入训练loss，并不回灌下一步输入，因此“会预测反馈”不能替代部署时的真实反馈接口。该grid-world反馈由特权state/goal的规则oracle产生，不是一般环境随手可得的人类判断；语言与scalar条件的信息粒度也不同，语言并非所有空间位置或组合切片更优。Oracle/轨迹制备、反馈编码与预测、全部训练和闭环回归都付费，反馈生成器的真实成本不能由模拟成功率消除。反馈失准、缺失或越出观察权限时，保留可信标量/任务信号、原示教与直接BC，并由独立controller验收动作，不把纠错文字或辅助预测当作已取得环境真值及真实机器人安全。

<!-- source-family:SF-2025-ARXIV-2510-11307 -->

同一批自然次优示教的“质量”也不是单一筛选阈值。先区分chunk的局部进展幅度与episode中持续进展的比例，再决定质量用于loss权重、过滤训练人口还是作为policy输入；靠近物体但尚未接触的准备动作，不能只因对象状态未变就判为无用。粒度、处理方式、base VLA与后续FT/推理tag应联合比较，并匹配保留time steps和训练updates。[三VLA受控对照](https://arxiv.org/html/2610.18869v1#S5)中，episode conditioning与chunk filtering只是平均偏好，存在模型与seed反转；FT给全部示教同一高tag不提供质量排序，不能据此证明真实质量因果。真机plain BC simulation pretrain已达31.7%，质量conditioning仅32.5%且有退步任务，不能把全部sim-to-real收益归给质量机制。状态标签、筛选/重复曝光、阶段适配与真机验证均有成本，代理低估必要准备/恢复或迁移失效时保留直接BC、目标本体示教和真实闭环验证，不采用统一最佳recipe。<!-- source-family:SF-2026-ARXIV-2610-18869 -->

### 回放前先问目标机器人能否跟上

便携 gripper 示教要供指定机器人回放，采集时就应把“跟踪到了轨迹”与“目标本体可消费”分开：将当前 gripper pose 映射到目标机器人，检查 IK、soft joint limit、速度与通信状态，不只验 workspace 内的几何可达。Mocap 与便携 VR 跟踪可在准确性、遮挡与部署费用间选择，触觉/AR feedback 也可帮助人类在 policy 的真实接触失败处补采 recovery。Feasibility 标记仅覆盖该机器人及检查项，仍需原观察、跟踪/映射 revision 与 controller 回放证据；收下示教不等于物理安全提交。<!-- source-family:SF-2026-ARXIV-2604-07335 -->

[TAMEn 的有限采集与真机对照](https://arxiv.org/html/2604.07335v1)支持把真实失败 recovery 与普通成功示教分层使用，而不是只离线模拟 near-failure。两任务的有限回放与四任务小样本成功率不授通用可执行性；不同 recovery/nominal 人口和追加数据预算，也不隔离触觉、AR 或采样选择的唯一收益。跟踪/标定、目标 IK 检查、触觉硬件、分阶段训练和人类干预都计费，遮挡、接触变化或标记失准时丢弃不可靠轨迹、重新标定/采集，保留目标本体 teleoperation、直接 BC 与独立 controller/停机接管，不让便携示教覆盖替代真实闭环验收。

已有手持示教库也可先离线分开检查“视觉是否被理解”与“目标机体能否回放”，不把轨迹跟踪精确当成两者皆成立。腕部鱼眼的局部视角与畸变可能偏离原VLM训练分布，可用同观测域的VQA辅助动作学习；通用视角的额外VQA却可能拖累策略，生成鱼眼周边也不证明空间标签仍真。若图像变换改变像素位置，就不能原样继承坐标答案；保留的非坐标QA仍需独立质量核验。观测来源、生成/核验与监督身份应随数据保存，视觉辅助不能替代可执行性检查。

[VISTA 的受限示教筛分](https://arxiv.org/html/2606.04708v1)在完整性预检后，分别测原轨迹连续性、目标机体回放的自碰撞距离和末端跟踪偏差，形成机体条件分数；宽松跨机体筛分与目标机体严格筛分是不同阶段。平均兼容性不保证每台机器人，同一批低分示教换机体还可比高分组更好，因此不能给示教一个永久全局质量标签。自碰撞检查明确排除场景物体，回放高分也不认证接触、任务成功或部署安全。标签生成、各机体建模/回放、筛选、联合训练与真实闭环回归均付费；模型、标定、controller或观测域改变须重验，失配时保留目标本体示教、直接BC、重新采集与独立controller/停机接管，不让训练筛分取得动作提交权。<!-- source-family:SF-2026-ARXIV-2606-04708 -->

便携示教的 state label 还可以来自比部署 policy 更丰富的测量路径。单相机跟踪在弱纹理、快速遮挡或大形变下失效时，可在采集端加入与相机共时钟、已标定到工具 frame 的几何传感器，以其里程计恢复相机和末端轨迹；训练与部署的 policy 仍只消费原 RGB、相对末端历史和 gripper state。这里改变的是 label producer，不是让 policy 获得了新的 3D observation；同一条采集流应保留时钟、同步容差、初始坐标 anchor、外参、轨迹估计器与原图身份，不能只保存看起来更平滑的 action label。<!-- source-family:SF-2026-ARXIV-2604-14089 -->

新测量路径用额外传感器、重量、标定、同步、轨迹处理与采集费用，换取某些视觉跟踪困难处更可用的示教；它不认证 label 完全准确，也不保证目标机器人可执行或纯视觉 policy 已能使用几何。有限真机结果中，早期门操作成功仍可能接着在 grasp 和 placement 崩落，示教动作违反目标 IK 又会让精确轨迹变成不可用监督。原 policy 的一次跨硬件回放只是该观测、动作和任务条件的兼容证据，非所有本体无损转移。Pose质量、坐标/时钟或目标可行性失配时，丢弃不可靠label、重新采集/标定，保留目标本体真实示教、原视觉接口与独立controller验收；提高数据测量能力不能替物理闭环签发成功或安全。

同一物理示教也可以被同步多相机转换成多份view-conditioned样本，但N条trajectory乘V个views仍不是N×V次独立动作经验。base/EEF坐标的动作可跨视角保持，camera坐标标签则需以extrinsic旋转变换位移增量与姿态增量；只改变图像、不改相应动作坐标会破坏监督合同。这个分支免新增物理轨迹，不免多相机标定、同步、更多训练样本与计算。[有限diffusion-policy对照](https://arxiv.org/html/2604.00557v1)中近邻视角改善部署front view，top/side或更远角度仍可反退，因此多样性不能替代deployment-view匹配，也不由单坐标结果证明本质更优。多camera聚合算子的未统一记法不作精确recipe；标定、view或质量失配时，保留目标视角的真实示教、base/EEF合同与原policy，分别验独立轨迹数、view曝光、训练费用和实际闭环，不把数据倍数当fresh physical evidence。<!-- source-family:SF-2026-ARXIV-2604-00557 -->

真实环境的采集扩容还受“下一次从哪里开始”约束。人工重置成本较高、且任务具有可执行恢复动作时，一个分支把 forward skill 与另训练的 reset skill 配成采集循环：观测确认前者完成后调用后者，并把正、反两条真实 trajectory 一起保留。这里 reset 不是动作倒放或状态 snapshot；它自己的失败会改变下一次采样初态。采集身份因此还应包含两条 policy 的 revision、各次完成/恢复观测与 human intervention，不把“成对保存”当成已回到同一物理状态。<!-- source-family:SF-2026-ARXIV-2603-11558 -->

这条采集分支也不自动成为部署时的撤销协议。部署可从 forward 技能库中 retry、切换或另选恢复技能：环境未退化时原 skill 尚可重试，瓶子倒下或物体离开前提区域时则须先恢复可执行状态；共享 VLM 和工具接口不证明两个角色的初态或成功判据相同。[受限真机证据](https://arxiv.org/html/2603.11558v1)的 reset 只有36/50至43/50成功，forward 改进伴随新增轨迹，不能认证完整匹配预算或普遍恢复。另一条 policy 的训练、失败重置、VLM 调用与人工接管都付成本；缺实用 reset、当前状态无法确认或安全边界失效时，保留人工恢复、离线示教与受限场景采集，动作提交仍服从低层 controller 和 safety envelope。

把人类示教恢复到world frame，也不能只凭单移动相机的低reprojection error同时认证位置与深度。一个受限采集分支先以RGB-D/IMU建立metric静态scene，再人工同步双手机流，以背景注册初始化、dual-view surface tracking约束视图offset，固定camera/scene后用三角化3D joints拟合人体；单视图COLMAP校准仍可能保留camera-facing depth歧义。[必要单/双视图与去约束对照](https://arxiv.org/html/2602.23205v1)支持新增观测约束的局部价值，但mask、2Djoint及refined depth评价复用了pipeline估计器；Vicon对照仅1人5序列，100/500/1000帧chunk不是独立人物重复，去3Djoint的jitter还略好于full。派生motion应连同两流时钟、metric anchor、标定/拟合revision与原观察保留，不把mesh/SMPL拟合当真实contact或robot action。两台采集、人工laser同步、场景扫描、多模型与优化都付成本；约5米外缺depth、动态主体破坏SLAM、强光使注册失败时，丢弃不可靠标签、重新同步/扫描或回退光学mocap和目标本体真实示教，不用廉价采集签发通用物理精度。<!-- source-family:SF-2026-ARXIV-2602-23205 -->

### 从视频反推动作，回放又能验证什么？

生成视频需要伪 action 标签时，画面可行与标签可用又是两个 admission。一个条件分支先由 IDM 从视频推测动作，在指定 simulator 中回放，再用 real demonstration 与其 replay 的正 pair、时间错位或跨 episode 的负 pair，训练运动一致性 probe；比较生成视频与伪动作回放视频，筛掉低分样本或从 N 个候选中选最高分。这个 score 校验的是所学视觉运动匹配，不是完整动力学、接触状态、任务成功或执行安全；视频、IDM、初态、embodiment/action schema、simulator 与 probe 身份须一起保存。<!-- source-family:SF-2026-ARXIV-2602-18742 -->

[video–action admission 的有限对照](https://arxiv.org/html/2602.18742v1)包含模拟和小规模真机结果，部分 articulated slice 不胜普通视频筛选；real/synthetic 数据、训练阶段及 retained population 都影响收益，固定筛前条数不等完整预算。生成、IDM、simulator replay、probe 训练和 Best-of-N 都付费，外观相近、共享模型误差或 sim-to-real 差异仍会误收。动作不可辨、classifier 失准或净成本不合算时，丢弃不可靠伪标签，保留目标本体真实示教、直接 BC 与独立闭环 controller，而不让 classifier 高分取得 action commit 权。

不做运动回放时，也可让同一视觉语言模型把预测动作回译成语言，再用原观察与两份语言判断一致，筛选拟加入训练的数据。[LACY的受限分支](https://arxiv.org/html/2511.02239v1)在低一致分输入处扩展候选动作，为每个动作产生多份回译，按通过比例收样，再和原示教共同训练；这改变的是采样与伪标接纳人口，不是执行后取得的新观测。语言到二维pick/place、动作回译和一致判别共用模型与grounding，错误可穿过三路而保持自洽；两标签概率归一或多数回译一致，都不能认证真实动作语义、校准成功率或物理可行。应共同保存原图/指令、预测动作的坐标与本体接口、回译和判分来源、候选/保留身份与重训轮次，分别验语言一致、空间grounding及真实控制结果，不补阈值/等号与候选规模未闭的完整recipe。局部语言一致近满分仍可伴随实际pick-place失败，重复自标与重新初始化也不自签原能力保持。全部grounding/示教、动作候选及多回译/判分、各轮重训和独立真实控制回归均付费，低分处扩样不是免费主动学习。共同模型失准、伪标或净质量费用失配时，丢弃可疑自产样本，保目标本体真实示教、可信grounding与原policy/独立controller，不让语言自洽获得动作提交或安全授权。

当源与目标机器人的关节和末端形状不同，直接搬运 joint label 不成立，但可以先保存可观测的表面几何：由源 proprioception、URDF 与 mesh 的正运动学生成世界坐标中的点和 normal，再为目标本体求解方向感知的 Chamfer 匹配与 joint-limit 惩罚，逐帧用前一解 warm-start。输出的是下一组 joint target，由闭环 controller 等待和跟踪，而非几何优化器直接拥有动作提交权。观察也必须与这组目标一致：屏蔽源机器人点云、加入目标 mesh，并让同一类增强进入训练和推理，避免 policy 在训练时看到一种本体、执行时看到另一种。<!-- source-family:SF-2026-ARXIV-2601-09163 -->

点与 normal 匹配只提供局部功能几何，warm-start 也不证明动力学连续、碰撞自由或接触稳定。方向项在部分开抽屉 slice 反而退步，有限实机仍有滑脱和细小接触失败；25 条源轨迹重复成更多训练样本不等于新增独立示教。建模、优化、点云转换及 controller 等待都应计入成本，与其他数据生成方法的估算或不同预算不直接比较。坐标、接触或视觉接口失配时，丢弃不可靠派生轨迹，回到目标本体真实示教的直接 BC、显式短轨迹和已验收 controller，而不用几何相似签发跨本体成功或物理安全。

### 改写轨迹时保留哪些互动关系？

单体几何 retarget 适合伙伴姿态固定或互动关系不决定动作的示教；握手一类双主体任务却可能在目标机器人匹配得很好时失去原来的相对位置。一个更窄的派生数据分支同时优化机器人与人类伙伴的任务 keypoint 距离关系，并用伙伴轨迹 fidelity 惩罚限制对人类示教的改写，再与运动相似、平滑和姿态约束共同求解。输出仍是经过标记的派生轨迹，不是新采集的人类动作事实；伙伴适配、坐标、时间与目标本体版本应保留，避免只保存机器人 joint label 而丢失其依赖的互动对象。<!-- source-family:SF-2026-ARXIV-2601-09518 -->

距离关系也不拥有接触真值：按 hand proximity 阈值计算的 contact precision/recall 不能证明受力、持续接触或安全，人类 fidelity 与机器人可达性也可能竞争。有限对照里去掉伙伴适配或 contact 项的部分平滑性更好，不能从总成功率推每项约束都改善所有指标；离线两阶段优化、人体形状拟合、视觉估计和后续 policy/controller 均付成本。模拟与真实 root-motion 消费和 controller 接口不同，5 Hz proposal 与 50 Hz 跟踪不等于端到端 deadline，定性真机展示也不是定量安全验收。关系、伙伴状态或物理反馈不可靠时，丢弃或重新采集这组派生数据，保留旧单体 retarget、目标本体直接 BC、短动作与已验收 controller/人工接管，不用几何接近签发执行权。

伙伴本身是一份正在执行的 policy 时，示范还要匹配它会真实产生的状态。单操作员可先让机器人 A 与人类或被动伙伴学基础技能，固定 A 后再遥操 B 与它协作，最后在两者闭环中只对 A 的关键失败状态补纠正；[受限顺序模仿分支](https://arxiv.org/html/2606.16490v1#S4)由此把 B 已见部署 A、而 A 尚未见自主 B 的不对称支持分开处理。这不是一次配对就消除所有协变漂移：更新 A 又会改变 B 的伙伴人口，局部可纠正或可观察的进展也不是任意互动都具备。没有显式消息仍依赖共同视野、物体反馈与 torque，success、阶段同步和让行事件须保各自分母；近失败片段改善不等整任务与碰撞安全都已通过。遥操/干预、两份感知与 policy、全部真实控制和回归都付费，额外修正也可能让系统过度等待；基础技能、伙伴观察或双边修正不足时，保留同步示教、显式协调、短动作窗口和独立 controller/人工接管，不让协作成功率批准全身安全。

<!-- source-family:SF-2026-ARXIV-2606-16490 -->

若队内各policy都尚在学习，也可以不固定上述先后阶段，而按episode轮换由人示范的成员，其余成员运行各自当前policy；被示范者将本轮观察—动作写入自己的buffer，再周期性更新BC。[R2BC的有限对照](https://arxiv.org/html/2510.18085v1)由此把采集安排从非对称伙伴适配改为轮换共适应，适合单人无法同时控制整队的条件；但各buffer继承不同伙伴版本造成的状态分布，周期轮换不是收敛或联合最优证明。真实三机器人仍用中心相机与派生测距，零介入导航差额未显著，不能把policy分开当感知分散或无人安全。全部示范、同伴rollout、buffer更新/重训、标定与人工纠正均计费；伙伴漂移或恢复支持不足时，保留固定伙伴的分阶段示教、同步联合示范和独立controller，必要时接管。

<!-- source-family:SF-2025-ARXIV-2510-18085 -->

### 外观可以变，哪些视图必须一起变？

另一种扩展观察分布的办法，是保留机器人示教的 action 序列，仅改写背景与物体外观：由动作、gripper 与分割结果保护 robot 和交互对象，把多视角片段拼接后做 video inpainting，再用视觉 exemplars 指定外观。此时复用旧 action label 的前提不是“画面看起来相似”，而是保护 mask、scene、view、时间和 action 对齐身份仍成立；这些身份与生成版本应随派生数据保存，这是工程验收要求而非生成器已证明的保证。视觉 feature matching 不能验证几何或接触状态，有限评价也明确未获得一致的 multiview 生成；单视角模拟收益不能单独证明多视角收益，不同 policy 的 ID 表现和真实轨迹预算也有反侧。分割、生成与人工/模型筛选均计入数据成本；修改破坏交互证据、视角关系或动作标签时，应丢弃该派生样本，保留真实示教的直接 BC，并在机器人闭环与原 controller 权限下验收，不能用 appearance augmentation 替代物理安全证据。<!-- source-family:SF-2026-ARXIV-2601-05241 -->

例如把两台相机的定位结果都换到桌面坐标。两次观测本来分别是 `(4,4)` 和 `(5.5,5.5)`，互换第二台的两帧便得到 `(4,5.5)` 和 `(5.5,4)`。每台相机各自的直方图分毫不变，融合后却没有一次就杯子的位置达成一致。检查单路样本的质量发现不了这种错配。

保住动作标签，不意味着所有外观因素都必须跨相机锁成同一份，也不意味着各视图可任意独立生成。应把每个相机自身的观察质量，与同一时刻多相机之间的配对关系分开验：[受限state-replay对照](https://arxiv.org/html/2611.17751v1#S3)固定物理轨迹、action标签和逐相机扰动边缘，只改变跨视图的联合配对；所测late-fusion policy对几类外观配对变化的平均代价较小，却仍对匹配边缘下的几何反配对敏感。这支持按任务因素安排一致性约束，而非先付费把所有背景颜色绑死，或由外观近零均值批准目标位置、形状与身份错位。配对变化同时改变冲突与组合多样性，七项选定模拟任务的平均区间不是每任务、新VLA或真机等价保证；mask/feature比率也不证明policy在作真实几何对应。渲染、独立policy训练、全部组合与统计筛选和真实闭环回归均计费，原图、label、view/时间、扰动因素及其joint/marginal版本应共同保留。因素与动作依赖不清、特定任务或控制支持不足时，保更严格一致性、原真实示教与可信controller，不由更自由的外观增广签动作安全或实测净成本下降。<!-- source-family:SF-2026-ARXIV-2611-17751 -->

人类视频没有 robot action 标签，但可用共享手部骨架建立较窄的预测接口：human 与 robot 都编码同一 keypoint 拓扑、坐标、有效性与时间身份，联合训练 video/keypoint 专家，再用仅 robot 数据训练 action head。共享的是视觉-运动表示，不是凭人类轨迹伪造 robot actuator 命令；人类估计与机器人 URDF/标定的误差仍须各自保留。

训练时 action head 读取真实 future video/keypoint，部署时读取生成结果，因此表示更可迁移不消除 train/infer 偏差。受限实验用了额外 human 数据、不同阶段与预算，不能把全部提升唯一归因于骨架；部分模拟任务落后，背景 OOD 也下降。30Hz 动作接口不证明包含 video/keypoint/action 采样的端到端实时 SLO，物理 controller 仍有执行与 override 权。可靠标定/骨架不足、额外生成超预算或窄域示教已足够时保留直接 BC 及显式 retarget。 [必要机制与反证](https://arxiv.org/html/2609.21514v1)。<!-- source-family:SF-2026-ARXIV-2609-21514 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2604-22615:start -->
人类示教的 hand trajectory 仍会携带源本体的关节与运动约束，因而还可以选择一个更早、较少依赖执行器形状的监督目标：在动作之前记录带有效性标记的视线落点，训练模型先根据图像和指令预测离散化的注视位置，再让连续 action head 以该预测产生的状态为条件输出机器人动作。这里的注视只是可观测的任务相关区域代理，不等于人类真实意图；人类预训练有注视与手部轨迹标签，机器人后训练没有注视标签，跨本体迁移是否成立仍须在机器人闭环中验证。它与前述共享手部骨架的预测接口是不同的监督选择，也不取代 robot action supervision。

这条分支需要眼动采集与过滤、坐标对齐、人类预训练及推理时额外的意图 token/KV 计算。来源在固定拾放任务用十条机器人轨迹与五十条人类示教比较同样后训练数据、仅推理时关闭意图预测的变体：完整路径为 ID `19/20`、OOD-object `8/10`，关闭后分别为 `16/20`、`6/10`；其它人类预训练/混合训练消融同时改变数据阶段，不能全归因于注视。小样本、特定骨干与任务既不证明注视是唯一可迁移中间量，也不保证真实意图识别或物理安全。缺少可靠眼动标签、额外延迟超出控制预算，或窄域机器人示教已足够时，保留直接 Behavior Cloning、显式轨迹标签与低层 controller 的旧路径。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-22615:end -->

容量受限的 VLA 还可以把监督按时间尺度分层，而不是只扩大 backbone：episode-level `Plan` 保存较慢的任务
语义，chunk-level `Think` 对齐当前 phase、gripper state 与下一段 subaction，视觉历史保留可观察证据。
这种结构让小模型把有限容量分配给更稳定的中间状态，但 teacher trace 只是训练信号，不是物理正确性的证明；
错误 Plan 还会系统性污染后续 action chunk。因此执行层仍必须用 fresh observation、低层 controller 与
safety envelope 约束动作，窄域且演示充分时直接 Behavior Cloning 仍可能更简单。

训练阶段还可以按“同一硬件的共性”和“单个任务的差异”拆开。直接用任务演示微调整个模型最简单，但少量数据既要学 embodiment 的动作尺度与运动约束，又要学当前任务；先用更广的同 embodiment 数据 midtrain，再做 task adaptation，可以把两类学习压力分开。已有成熟生成器、只需修补已知失败区时，还可冻结 backbone/action generator，训练 observation-conditioned latent initialization；由修正 action 反演 latent target，更新的是生成轨迹的起点，不是生成器本身。

这条 latent repair 复用 FlowDAgger 等机制，以较小更新面换有限可达行为、反演误差和 intervention 选择偏差；纠正数据必须绑定原 policy、embodiment 与失败配置。[Rho 的受限对照](https://arxiv.org/html/2609.38164v1)分别检查 midtraining 初始化和 corrective adaptation，但实机纠正主要针对已知难配置，不证明未知机器人、语言指令或任意 OOD 已被覆盖。所需动作超出冻结生成器支持域时，应回到更广示教/完整任务适配与闭环验收，而不是继续调 latent 以绕过低层安全 controller。

<!-- source-family:SF-2026-ARXIV-2609-38164; semantic-body-binding:embodiment-midtraining-frozen-generator-latent-repair -->

### Demonstration 既是 Context，也可能成为 Task Contract

语言 instruction 简洁、可组合，却经常丢失动作节奏、空间约束与隐含 affordance；机器人 demonstration 最直接，
但跨 embodiment action space 不兼容。Human video 提供一个中间接口：先把它作为 in-context task specification，
预测机器人 future-observation chunk，再由 inverse dynamics 解码本体 action：

```text
human demonstration prefix
→ task-conditioned future robot observation
→ inverse dynamics
→ action chunk
→ environment feedback
```

Future chunk prediction 为模型利用 demonstration 提供训练压力，但是否真正消费示范、而非只记住语言标签，仍须以示范替换或移除等干预验收；代价是 synthetic video/filter
bias、human-robot embodiment gap 和更大的生成成本。当前证据只覆盖 stationary tabletop、有限实机 trials 与
受限 synthetic pipeline，因此必须标为 Experimental，不能替代 low-level controller、safety envelope 或人工接管。

机器人示教也可以先成为受训的上下文接口，而不直接给任意VLA塞几段示例就期待ICL。先以query视图/本体状态和近邻的视图、状态、action chunk共同适配语言consumer，再在目标任务用少量真实示教建立检索buffer；部署按视觉近邻取context，还可按距离混合最近示教的action-token one-hot与模型概率。[RICL的有限对照](https://arxiv.org/html/2508.02062v1)省去的是目标任务阶段的梯度更新，不免此前priming训练、目标示教采集或全部编码/读取，后续再finetune又是另一人口。DINO近邻距离不是动作可达/安全证明，token概率混合也不等连续动作满足约束；大视角变化仍可失败。须绑定primingcheckpoint、query/示教视图与状态/动作坐标、buffer来源、距离/混合规则与reset边界，分别验旧任务保留、新任务成功和实际闭环时延。全部400priming/适配、10–20示教、检索/context与控制回归都计费；相似度、动作支持或deadline不合时，保目标本体BC/原policy、更短动作和独立controller，不由新任务零梯度、1ms检索或视频计时倍率批准训练免费与实机安全。

<!-- source-family:SF-2025-ARXIV-2508-02062 -->

检索示范还有一个用途：作为判断策略是否真的学会新动作的对照，而不一定进入生产策略。示教少、动作重复时，扩散策略即使根据新观测生成动作，也可能主要复现数据中已有的轨迹。可在同一批示教、观测和任务上保留一个只取最近示范并回放动作的基线，分开测生成动作距最近与次近示教的距离、是否找对示教，以及闭环任务是否完成。[小样本操控对照的 Table 1](https://arxiv.org/html/2505.05787v1#S4.T1)中，简单近邻与扩散策略的分布内轨迹命中率相同，但单独统计的分布内实机任务成功率不同；另一些分布外观测仍诱发高度相似的回放（[Fig. 4](https://arxiv.org/html/2505.05787v1#S3.F4)），不能把分布外匹配或检测视为任务成功。该结果不证明扩散网络内部在查表，也不证明扩大示教覆盖后仍如此。检索、演示存取和独立闭环验收都有成本；近邻远近只提示参考是否适用，支持不足时应重新观测或停止当前动作提案，由独立低层 controller 决定是否执行。<!-- source-family:SF-2025-ARXIV-2505-05787 -->

### 从只学 Action 到同时保存语义并对齐语言与动作

Behavior Cloning 是最小且可审计的控制目标；当任务窄、演示充分时，直接最小化 action loss 仍是首选。约束变化在于，VLA fine-tuning 可能为了拟合有限动作数据而覆盖预训练阶段获得的语义表示；把额外 web 样本混入训练虽然能保留一般知识，却不保证同一 observation 上的语言表示与动作决策真正对齐。

限制action梯度并非保留语言语义的唯一分支，还可先改变动作消费者的初始化。语言远少于逐帧视觉—动作变化时，随机初始化的continuous action expert可能先学视觉捷径；可先冻结VLM、不让动作层读取语言，用视觉—动作对训练VA prior，再引入语言条件与逐层gate，继续联合适配。第二阶段可以重开prior与VLM的训练权限，因而这不是永久隔离，也不由Bayesian分解证明真实模块已统计独立。

[有限两阶段对照](https://arxiv.org/html/2606.12366v1)支持把初始化、语言注入与stop-gradient分别验收，但有布局切片反退、跨baseline数据/结构混杂，实机仍会继续推或漏掉关盒步骤。两次训练、层扩展、数据/本体适配与闭环回归都计费；语言支持、空间鲁棒性或时限失配时，保留直接BC、knowledge insulation、语义回放/teacher与原策略，执行仍由真实观察和独立controller验收，不由instruction generalization批准物理安全。
<!-- source-family:SF-2026-ARXIV-2606-12366 -->

先学视觉动作先验之后，还要说明语言究竟怎样消费它。接触前可由抓握先验提出有限姿态，再以视觉—语言特征对候选重排，交给运动规划与IK；接触后需要连续轨迹时，则可先训视觉条件diffusion，再晚注入语言的额外attention，只适配这些层与action head。[BayesVLA的受限分解](https://arxiv.org/html/2512.11218v1#S3)用prior与likelihood组织这两种接口，但后一实现是latent adaptation，不是把已生成轨迹逐一计算校准的Bayes后验，也不保证语言不再被忽略。<!-- source-family:SF-2025-ARXIV-2512-11218 -->

这种分工让动作覆盖与指令对齐可以分别训练和检查，却依赖候选先验质量、语言支持及接触阶段划分；分期数据、额外attention和两轮训练都付费。有限模拟与实机对照仍有OOD退步、遮挡下无法切换子任务及门未关好便结束的失败，当前观察与动作历史也不等完整观测记忆。应保存各阶段可训集合、先验/对齐器版本、动作坐标与候选/轨迹接口，分验语言选择、动作可达和真实postcondition；语言或先验失配时，保直接BC、语义回放/teacher、较完整历史与可信controller，不由概率分解或更高平均成功率批准无遗忘、普遍泛化和物理安全。

是否阻断action expert回到VLM的梯度，还应与action-token监督分开做因子对照：固定前向可见图，分别开关动作token的cross-entropy与expert的反向通道，并明确CE分母和expert不能读取未来动作KV。Stop-gradient只阻断反向，不删除前向条件。[有限VLA控制](https://arxiv.org/html/2611.05249v1)显示，open-loop拟合、closed-loop进展与驾驶故障并不总给同一排序，coupling即使提高进展，也可在带action-token CE的staged配置增加责任碰撞；语言rationale judge同样不证明通用VLM能力保留。Mask、监督支持/分母、初始化、history预算与训练路径须共同记录，训练和闭环回归均付费；旧能力、动作质量或安全反退时，保原监督/梯度分支与独立controller，不将insulation名称当无条件保护。<!-- source-family:SF-2026-ARXIV-2611-05249 -->

先保存 task grounding 也不一定需要在动作训练时持续调用 teacher。一条分阶段分支先用同任务观察与指令派生的语言、box、keypoint 或 motion-trace 标注训练视觉与语言 LoRA，随后冻结这些 adapter 和原视觉权重，只让语言本体、action expert 与投影层拟合动作。[RAFT 的受限对照](https://arxiv.org/html/2611.04368v1#S3)支持把这种参数级冻结作为低数据适配的选择，但语言本体仍改变，固定 adapter 不等于整个 reasoning 函数固定或旧知识绝无遗忘。冻结优于继续更新 adapter 的证据限给定任务，标注格式与数据预算会改变排序；相同训练步数的混合训练也未隔离相同动作样本预算，probe、时间四分位与 attention enrichment 不是因果技能保持量。额外模型标注、两阶段训练及旧能力/闭环回归均计费；grounding、动作支持或泛化退步时，保留直接 BC、语义回放/teacher 或原策略，由真实观察与独立 controller 验收，而不以参数冻结批准物理安全。<!-- source-family:SF-2026-ARXIV-2611-04368 -->

保留预训练先验还可在参数更新侧软分配，而不只永久冻结一层或另跑Teacher：一条[受限VLA适配分支](https://arxiv.org/html/2511.19878v1#S4)按视觉、连接与语言模块设置不同的初始化邻近强度，在满足梯度–漂移触发条件时修正候选更新，让新动作头不承担不存在的旧权重约束。模块次序与强度是设计先验，不是测得的唯一知识所有权；参数距离小也不保证表示或动作功能保持。触发时点、投影系数域、更新日程与optimizer状态必须共同绑定，原主文/伪码未闭处不照搬为已验完整配方；强度过大亦不能默认是凸拉回。有限仿真与十次一任务的真机对照仍有任务反退，新增参考权重、投影/调参、全部训练与原语义/控制回归均计费。先验、模块支持或闭环质量不合时，保直接BC、较保守冻结/回放与可信Teacher，并由真实观察和controller验收，不由更小漂移或平均OOD提升批准无遗忘和物理安全。<!-- source-family:SF-2025-ARXIV-2511-19878 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2607-13429:start -->
同一帧里，夹爪该向右靠近杯子。动作头可以给出正确位移，主干却仍把这段运动说成向左。纯行为克隆只处罚动作误差；反过来，只让主干接近预训练时的表示，也没有教它说出这一帧对应的运动方向。保住先验和学会按当前观察描述动作，需要两种不同的监督。
<!-- semantic-body-binding:SF-2026-ARXIV-2607-13429:end -->

[一条联合训练分支](https://arxiv.org/html/2607.13429v1#S3)保留连续动作损失；同一份图文另过冻结教师，逐层比较师生的图文位置隐藏状态，惩罚平方偏差。方向标签则来自示教而非教师：对动作块的平移分量求平均，过滤近静止样本，取绝对值最大的轴及其正负，得到六个方向之一。学生用最后一个指令 token 的末层状态，经可训练投影和冻结的语言输出头，用交叉熵学习这个词。对齐发生在同一观测上的两个预测任务之间，不要求动作向量与语言向量相等。部署时提案仍由学生产生，教师没有控制权。

若前半段向右、后半段等量退回，均值为零，这项方向监督就会略过它。即使方向答对，幅度和夹持也可能错。原文分开去掉两项损失，还以打乱等方式改动方向监督；在所测 LIBERO 扰动下，额外分类损失本身不足以恢复完整收益。仍须在相同数据与训练预算下分别看语义保持和闭环控制。教师前向占时间与显存，锚定过强可能压住本体适配。窄域示教足够时保留直接 BC；若只需维持通用语义且吞吐允许，也可用多源共训而不逐帧造方向标签。

语言先验还可以进入动作embedding的初始化，而不只作训练teacher参照：以已有action词义构造动作读口，再用variable-horizon tokens表达不同持续长度，通过分阶段共训练与reasoning/action奖励连接语言理由和动作。[Lumo的受限分支](https://arxiv.org/html/2512.08580v1#S3)中的AWE/slerp是条件接口选择，不让语言语义自动等于合法动作；valid delta、自报完成和理由流畅也不代独立postcondition。先验模型、动作词表/尺度、horizon、三阶段数据与奖励权限须共同保存。

大规模既有先验和额外teacher/critic制备是成本，训练reward验证率也不等真实机器人任务成功。原food评价每个subtask重置到ID pose后平均，不能写成连续九步成功，局部推理时延亦非完整闭环deadline。全部预训练/适配、候选推理、动作采样和逐任务真机回归均付费；动作支持、奖励或horizon失配时，保原数值schema、较短已验chunk/可信示教与独立controller，不由可读理由批准通用具身推理、完整实时和物理安全。<!-- source-family:SF-2025-ARXIV-2512-08580 -->

保护动作与语言能力还可按已知训练人口选择不同teacher，而不让一份anchor同时约束所有样本：机器人数据对齐动作teacher的logits，多模态数据对齐reasoning teacher，再保原hard-label目标。[DualVLA的受限分支](https://arxiv.org/html/2511.22134v1)路由的是训练监督，不是在线可信度仲裁或部署同时运行两个teacher。理由标签还经两条件AND筛选：少量人标场景变化训练的detector，与运动二阶变化或gripper转移共同决定保留，否则mask；所谓dual-layer pruning不是裁模型层，单位/坐标/采样及阈值仍限定支持。Teacher原先验和筛选可共同漏掉必要reasoning，应分别验动作、语言和混合接口，去某teacher在部分指标更好也表明非双目标无损。重构标签、scene detector/双teacher全部forward与联合训练、额外理由token和真实闭环回归均付费；实机平均口径和乘模拟成功的复合judge不等独立物理真值。标签、数据域或控制质量失配时，保直接BC、较宽理由监督/单teacher与原policy，由fresh observation和独立controller验收，不由少理由或更低KL批准安全和实时。

<!-- source-family:SF-2025-ARXIV-2511-22134 -->

冻结视觉表示还可以作为部署时的并行输入，而不只在训练中充当Teacher参照：同一观察分别经过固定视觉支路与可训练视觉支路，再拼接给语言条件动作消费者，让原预训练特征仍可读取，同时允许另一份表示适配动作。[一条受限VLA分支](https://arxiv.org/html/2509.11417v1)还将数值动作写成字符序列，与语言共用自回归输出，并混合机器人与视觉语言监督；这是输入资产、输出形式和训练人口的共同变化，不证明任一组件独自保持了全部语义。冻结一条encoder只固定其参数，不保证共享语言层、读出选择或闭环行为不漂移；已有双encoder时冻结其中一个，也不等同于复制同一视觉底座。局部任务与OOD仍会反退，表示聚类或VQA分数不能替控制质量验收。两路视觉、字符生成、额外数据和全部训练回归都付费，单次推理可更慢；支路支持、原能力或控制时限失配时，保留直接BC、训练期Teacher/语言回放或完整原策略，以真实新观察、可信controller与独立安全包络验收，不由冻结锚点批准物理安全。

<!-- source-family:SF-2025-ARXIV-2509-11417 -->

共享文字输出也可以不新增专用action词表：先将归一化动作量化为整数、写成字符序列，再用原语言模型自回归生成，训练时遮蔽部分动作字符，降低仅靠前面数位猜后面数位的捷径。[VLA-0的受限分支](https://arxiv.org/html/2510.13054v1)省去的是词表或层结构修改，不是量化误差、parser和本体适配；full fine-tuning也不保证原语言能力保持。应共同保存动作单位/归一范围、整数分辨率、字段顺序/边界、字符mask和完整解码器，区分字串合法、数值合法与真实动作可行；更细量化未单调改善成功率。仿真中跨预测的action ensemble有额外状态与费用，不能搬到未使用ensemble的实机路径；受测5090约4Hz也不是全部controller deadline。全部动作示教、全模型训练、字符生成/校验与闭环回归计费，数据预训练不同的baseline不作单因果；精度、解析或时限不合时，保专用action head、较短chunk、原BC及可信controller或停止，不由zero modification批准即插即用、无限连续精度或物理安全。

<!-- source-family:SF-2025-ARXIV-2510-13054 -->

不依靠冻结Teacher或额外语言回放时，另一分支把动作需要的空间与动力学压力交给并行视觉expert：继承视觉生成先验，并以轨迹未来帧作辅助目标，再与semantic/action experts共同attention。[受限UAM对照](https://arxiv.org/html/2605.15735v1)中，仅生成初始化并未支配VLM初始化，需要把先验与辅助目标合看；共同attention和观察到的分工也不构成独立梯度隔离。结构搜索后只将action表现最好的变体带入完整语义评价，部分语义指标仍下降，不由平均保持率签发所有能力无损。部署可消费单步中间表示而不重建整张未来图，但额外expert、预训练先验、未来帧监督及训练推理都付费，受测大模型延迟仍高于其较小基线。它提供动作适配的一条表征分工选择，不取代可信teacher、冻结分支、replay或窄域BC；先验、embodiment或实时预算失配时保留这些较简单分支，物理执行仍由fresh observation、controller与safety envelope验收。<!-- source-family:SF-2026-ARXIV-2605-15735 -->

#### 相同指令下，表示能区分进度吗？

同一语言goal可以对应一条示教中许多不同进度，静态配对相似并不要求区分它们。一条辅助训练分支在同goal的state-action样本内，以剩余示教步数的折扣归一成soft target，让language到state-action的对比方向学习组内时间结构；反向配对仍负责区分task。为避免直接抄取goal，另设只读视觉、proprioception与自身action副本的表示block，goal block只读指令，再与BC共同塑造backbone。[PRTS的受限对照](https://arxiv.org/html/2604.27472v1#S6.SS3)支持这项辅助目标的局部收益，不把示教剩余步数、embedding相似度或discounted occupancy当作真实最终成功概率；换policy、goal语义或后续action-head适配后都须重新验证。重复token、跨设备negative、kernel、示教与两阶段训练均计费，同forward不等零成本。目标歧义、进度proxy失准或闭环退化时，回退直接BC、明确subtask监督与fresh observation验证，执行和安全权限仍由controller持有。<!-- source-family:SF-2026-ARXIV-2604-27472 -->

任务表示还可以先靠几何重建取得初始化，再让实际交互重排哪些观察应当接近。部分点云到完整隐式表面的预训练能利用模拟中的完整形状监督，却不保证压缩latent保留当前操作需要的变化；另一受限分支继续用RL更新encoder与policy，并先按起终表示筛出相似episode，再以时间规整对齐选择对比正例，让不同进度速度的经历共同塑形。policy消费的是本体状态与encoder latent，不必每步重建整个表面。[INR-DOM的有限对照](https://arxiv.org/html/2505.00500v1)支持这份初始化—配对—动作消费分工，不证明起终相似就是同一动力学、DTW是真实因果对齐或补全恢复了全部遮挡几何；原相似度/优化符号口径未齐，也不宜拼精确recipe。重建holdout与任务测试须分别报人口，实物另加腕部RGB、成功演示、reward分类器及在线适配，不是无真实训练迁移。模拟形状监督、SDF预训练、轨迹搜索/对比、RL与实机采集控制都付费；分割、任务或配对支持失配时，保留普通表示、显式动作/几何监督与可信controller/重观测，不由局部补全误差或t-SNE给动作签发安全。<!-- source-family:SF-2025-ARXIV-2505-00500 -->

表示接近不保证低层轨迹兑现了高层意图。一个行为侧分支可以先把预测轨迹投影为有版本的速度、方向类别，再与高层决策比较；不一致时同时用 expert 轨迹和 expert 类别纠正两层，一致时跳过这项外部监督。这里的 projection 只提供训练样本选择，不能因两层一致就授予正确或安全标签，也不能把“跳过 loss”称作一次新的强化更新。在受限的驾驶接口中，转弯和变道被合并到同一方向类，未知速度类还会被忽略；保留 mapping 阈值、预测轨迹、粗细类别和被筛选人口，才能知道一致性改善究竟覆盖了什么。直接 BC 和连续表示对齐在明确示教与稳定动作 schema 下仍然更简单。

闭环训练还可反向传递监督：先按环境 proxy 修正低层轨迹，再把修正后轨迹的类别作为高层目标。这让高层适应低层可产生的行为，却会把 proxy、投影和低层错误共同带进新标签，不能替代独立 environment verifier 或运行时 safety controller。[有限的双系统对照](https://arxiv.org/html/2603.11219v1)中，加入后一训练阶段降低了模拟器的 at-fault collision，但 open-loop 位移误差与类别一致性仍有反退；重建环境、配对预测、筛选、两层更新及 online rollout 均付费。高层在 edge 未达到 10Hz、实际靠异步 feature 缓存也说明训练对齐不等于实时协同：部署仍须另验 feature 年龄、controller 期限与真实闭环结果。projection、proxy 或时序不可核时，保留原示教路径、短动作与独立低层检查，不由内部 F1 批准物理行动。<!-- source-family:SF-2026-ARXIV-2603-11219 -->

高层语义也可以先成为闭集 commitment，再进入连续动作场，而不是只在训练后比较两层类别：自回归输出 intent，经解析映成 action bias，并保留有版本的 previous-intent 表与 FIFO memory，使后续 clip 消费历史承诺。[ActionEmergence 的有限分支](https://arxiv.org/html/2605.12622v1)支持这份条件接口，不使模型文字等于真实意图，解析失败的默认类别也不取得安全权限。离线标注使用未来 video/kinematics，与部署可见历史不同，不能把特权 target 当线上信息；共享权重和 causal 顺序亦不证明语言对动作的忠实因果控制。少量 intent 改写与短场景结果不覆盖全部驾驶行为，局部 RFS/TR 与 CFG 蒸馏仍有反退；两次变一次的 action forward 只减少局部 head/条件计算，不是视觉、AR、memory 与整条采样费用减半。标注/teacher、训练、历史维护和真实闭环全计费，commitment、时序、意图支持或 controller 期限失配时，保留原示教与条件动作路径、重观测或接管，不由 intent 格式、内部一致或位移指标批准真实道路安全。<!-- source-family:SF-2026-ARXIV-2605-12622 -->


#### 在一次前向中干预表示，改变的是哪一层？

推理期干预的位置还可以沿 depth 而非 control time：用过去 proprioception 的变化提出混合系数，在最后三分之一层对 residual update 作 EMA，再继续该次动作前向。[STAR 的受限分支](https://arxiv.org/html/2610.41009v1)不是跨控制步的 action smoothing；不改 attention mask 也不保证后续 attention 数值不变，mass 接近更不证明动作不受影响。EMA 初值与 residual 定义未闭不补成唯一 recipe，既有 finetuning、有限 hook 成本和任务反退仍保留；全部旧训练、hooks、生成与闭环回归计费。干预、语言 grounding 或真实执行退步时，保原 hidden/未经干预 policy、短 chunk 与可信 controller，不由更稳定表示批准环境因果、全局稳健或安全。<!-- source-family:SF-2026-ARXIV-2610-41009 -->

低数据适配还可能把语言 steering 锁在训练指令上：即使动作 loss 继续下降，换一个指令也未必能改变动作。一个受限分支在训练时正则视觉 encoder 的权重漂移，让语言/动作分支继续适配；部署时每个 flow 去噪步分别用目标指令和训练指令计算 velocity，再用两者差分引导当前动作。这不同于只冻结视觉特征，也不同于训练后只改一次 prompt：grounding 的保存与动作采样的条件差分是两项需要联合验收的责任。<!-- source-family:SF-2026-ARXIV-2604-23121 -->

该分支要求正负指令可给，并增加每步双 forward 与引导系数/去噪 schedule 状态；视觉漂移正则也可能妨碍必要的 embodiment 适配。[低数据 VLA 的受限对照](https://arxiv.org/html/2604.23121v1)只支持四仿真/四真机任务，不证明普通 CFG 在任意 VLA 上普适、免费或物理安全。指令对比无效、grounding 丢失、时延超预算时，应回退正常任务适配、更多示教与未经差分引导的动作采样；controller 的执行和安全权限不变。

视觉条件也可以作差分，但“空视觉”并没有唯一含义。动作轨迹在几何上可行，仍可能绑定到错误物体实例；一条条件分支让同一 policy 在同一动作噪声状态下分别消费当前 global observation 与目标无关的视觉基线，再以两预测 velocity 的残差引导 action chunk，wrist observation 保持不变。这是视觉条件消费的干预，不是目标因果真值或新控制器。训练可用保留手臂和其他物体的 target-erased observation 校准无目标分支，部署则改用 episode 初帧清除全部可动物体后的固定 background；两者承担不同责任，不能把训练 null 与运行时 null 当作同一张图。<!-- source-family:SF-2026-ARXIV-2603-24584 -->

这种分支增加示教反事实合成、筛选、reference 准备和每步双 forward 的费用；背景变化、擦除伪影与过强 guidance 都可能破坏空间或时间锚。[受限视觉差分对照](https://arxiv.org/html/2603.24584v1)中，逐帧动态 mask/erase 的长任务结果明显退步，固定 background 或 black 也不是每种语言、布局和任务都更好；attention 可视化与少量真机样例不能证明唯一因果归因、控制 deadline 或物理安全。无可靠 reference、基线漂移或时延超预算时，应回退当前 observation 的原 policy、更多示教、显式实例 grounding 与独立 controller 验收，而不是继续放大残差来代签正确物体和接触安全。

跨本体时，采样修正还可以不来自指令差或视觉差，而来自两本体的成功动作分布。若原 flow policy 已会任务，只是 controller 或动力学改变，可在源、目标本体的校准任务上收集成功 rollout，用加噪 action chunks 训练本体分类器，以其 logit 梯度近似成功分布的密度比修正冻结 velocity field。它不需要 transfer task 的示教，却需要目标本体的成功交互；分类器虽不直接看图或指令，动作坐标仍隐含末端 pose，不能称已分离纯动力学。<!-- source-family:SF-2026-ARXIV-2610-22576 -->

[受限 classifier-guidance 对照](https://arxiv.org/html/2610.22576v1)仅覆盖一份策略与模拟基准：controller 改变多有改善，弱腕或锁腕可明显退步，已知 delay 的简单规则也可更好。密度比最优分类器的解释不等于有限网络与带 clamp、20% correction cap 的实际 sampler 精确迁移；预先判断何时启用的规则未通过，不能默认适合所有本体。成功样本筛选、分类器训练、每个去噪步的梯度与追加 rollout 都付费，完整延迟未受控测量；部分 guided collection 又受 transfer task 失败启发，不是纯 holdout。成功支持不足、姿态混杂或控制约束失配时，保留已知 controller 修正、目标本体适配与独立安全接管，不由成功密度批准真实动作。<!-- source-family:SF-2026-ARXIV-2610-22576 -->

### Continual VLA 的 Adapter Timescale 与 Replay Frontier 属于 Policy Identity

完整 replay 与 joint retraining 能最大程度保留旧 skill，在数据、compute 与更新时间可接受时仍是最清楚的基线；大 VLA 持续接收新 task 后，反复重编码全部 image-rich trajectory 会成为主要成本，单一 adapter 又在快速适应与长期稳定之间反复覆盖。

不过，“持续任务”本身不意味着必须先加 replay、router 或多个 adapter。若预训练 policy 已具备相关动作、任务身份由语言给出、sensor/action schema 共享且低秩更新有足够容量，可以先验收单 adapter 的顺序 on-policy RL：只与当前任务交互，逐任务保存 policy 与成功矩阵，分别检查新任务可塑性、已学技能保持和未参与适配的 held-out 任务。这是低维护成本的替代分支，不是 LoRA 或 on-policy 天然免疫遗忘；on-policy 对当前策略动作的采样加权不等于对初始 policy 的固定 KL 约束，高维容量也不保证真实更新彼此正交。<!-- source-family:SF-2026-ARXIV-2603-11653 -->

[有限 VLA 对照](https://arxiv.org/html/2603.11653v1)支持这条简单基线，但先用示教建立非零初始成功，再选择有限模拟任务，并不能外推到从零技能、未知 task identity、换 embodiment 或实机长期运行。最终训练任务均值、平均负向迁移与 held-out 成功率要分账；平均遗忘小仍可能掩盖个别任务回退。去掉 RL/LoRA 或换小模型的反侧支持联合条件值得检查，却未隔离所有数据、初始化与 batch 差异；增加交互补齐训练差距也不等预算。先测旧技能逐项退步、质量与交互成本；简单更新失败或分布变化超出已验范围时，再采用下面的回放/双时间尺度/隔离分支，保留离线再训练与独立控制安全层。

保留旧能力还可以在部署前选择两份已训policy的参数工作点：同一generalist经少量新示范适配后，在共同参数坐标中插值base与专训差额，再由validation选择系数。[RETAIN的受限分支](https://arxiv.org/html/2512.08333v1#S3)不是运行时切换两个完整controller，也不是训练中每步约束旧技能；参数邻近只能提出功能折中，不能保证任意系数保留每项动作。Base/FT lineage、更新集合、插值坐标、系数与选用人口须一起绑定，未闭的打印分量不补唯一recipe。

有限任务中的新技能/保持取舍仍依赖generalist先验和选参权限，在OOD上挑系数不等独立泛化验证。专训、系数搜索和完整原新任务闭环回归都付费，不把一次合并forward当整个流程免费。旧任务反退、参数支持或本体schema失配时，保独立原策略、明确任务选择与完整回放/再训练，由实际观察和controller决定执行，不由较高均值批准逐技能无遗忘和安全合并。<!-- source-family:SF-2025-ARXIV-2512-08333 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2607-14852:start -->
要先学会抓新杯，又保住旧杯的握法，保留整条旧图像轨迹能在新模型上重算一切，但存储和重复编码都昂贵。直接缓存去噪后段却会固化旧模型的计算。如果观察编码器始终冻结，就可以把保留边界放在它的输出处：缓存旧技能的前缀和状态、动作监督，让变化的部分重新计算。
<!-- semantic-body-binding:SF-2026-ARXIV-2607-14852:end -->

[这条双时间尺度分支](https://arxiv.org/html/2607.14852v1#S4)按任务限额随机存样。回放时梯度停在旧前缀，每次重抽去噪时刻和噪声，用当前模型重算后缀，生成新的训练问题而非新的示教。快 LoRA 从当前任务更新，慢 LoRA 以更小步长接受回放和蒸馏。合成权重时，每层门控先读冻结前缀，再在两份增量之间分配权重；若先读取合成后的特征再选权重，便产生循环依赖。

若前缀编码器改变，又没有原图，重算后缀也救不回错位的旧表示。恢复训练须一起找回基座、两份适配器、门控、任务次序、缓存来源和取舍规则、重置边界。缓存可能漏掉罕见滑落，门控也可能用错技能。作者顺序训练十项 LIBERO 任务，报告从原数据回放到双适配器潜表示回放，每任务缓存从 167.62 降到 95.70 MiB，但可训练参数也从 49.99M 变到 99.97M；不能据此把成功率差额全归给回放位置，也不证明实机无遗忘。分布稳定时沿用静态策略，尤其不必为了省缓存引入未经检查的在线更新。

不保多份可路由adapter时，还可把旧技能记忆留在训练侧：冻结醒时critic及其normalizer、保存旧状态，让当前单policy在离线阶段接受这些critic对当前动作的梯度；imitation分支则保存旧actor与观察，在相同观察上蒸馏。两者都不要求sleep继续环境交互，却不是无历史状态或免费保持；当前actor的sharednormalizer与旧critic消费的snapshot必须分开。[受限离线sleep构造](https://arxiv.org/html/2606.17493v1#S3)用各记忆梯度的有限归一/配权更新共享policy，不保证每步所有目标同时下降，参数距离anchor也不是行为可靠性证书。Frozen critic可对新动作外推，旧支持上的Bellman检查不能代真实rollout；成对边际成功率的最小值平均也不是两技能联合或顺序执行成功。旧技能记忆、normalizer、全部wake/sleep梯度与配权搜索、anchor及逐技能闭环回归均付费；某些消融或简单基线的保持/配对指标仍更好，不能把全部收益独占归于配权。支持、归一化或保持质量失配时，保留完整replay/joint训练、独立策略与可信controller，不由离线更新批准可组合性或物理安全。<!-- source-family:SF-2026-ARXIV-2606-17493 -->

专家也可以按可复用的局部技能组织，而不让每个新 task 独占一份策略：先按机器人状态变化切分示教，以视觉语言模型将片段匹配到 skill base，再用这些派生标签监督动作 decoder 的 skill 分布。一个[受限持续学习分支](https://arxiv.org/html/2606.15685v1#S3)将执行分支路由到一个 skill expert，另让 transition 分支读取完整 skill 分布并混合多个 adapter，最后学习融合两路输出；这分开局部行为与跨技能过渡，不是运行时已验收的 postcondition 或安全切换。派生边界和 skill 匹配会错，密集 transition 路由也仍付费；实际实验还保留旧任务示教回放，不能称只看新数据或天然免遗忘。有限旧任务的 feature 与闭环 state 漂移诊断不证明唯一因果，较高最终成功率也不等每项遗忘指标更好。分段/VLM、skill 库和新增容量、全部训练/回放与逐任务闭环回归均计费；技能身份、组合支持或保持质量失配时，保留简单 adapter、完整 replay/joint retraining 和已验原子 controller，由真实观察与独立 readiness/safety 检查决定执行。

<!-- source-family:SF-2026-ARXIV-2606-15685 -->

任务和技能词表尚不能固定时，还可交替学习连续 latent 与非参数混合簇：task-only 分支拟合一层分布，task–skill 分支加入层级结构，再把相关簇的距离与 top-k embedding 变成固定大小条件，指导 diffusion-MoE 的路由。[Stellar VLA 的受限分支](https://arxiv.org/html/2511.18085v1#S3)把可增长的知识状态与固定动作接口分开，不证明簇就是独立真实技能或容量无限；encoder 改变后，簇身份、birth/merge 与 router 对应也须重新验收。它仍有旧示教 replay 和临时 buffer，不能称系统无历史存储；多一层 skill 也并非每个任务序都更好。任务顺序、预训练、latent/簇和 replay 快照应同版保存，分别验当前学习、逐任务保持与真 held-out 迁移，不用有歧义的 NBT 公式或冲突表值补保证。全部预训/示教、簇推断/驻留、专家训练和逐任务实体回归均计费；簇不稳、保持或总预算不合时，保固定技能标签、简单 adapter 与完整 replay/joint 训练，不由非参数名称批准长期无遗忘或安全组合。<!-- source-family:SF-2025-ARXIV-2511-18085 -->

多份已训练 VLA 共享权重时，合并边界也不必覆盖整条 policy：可以合并部分视觉语言低秩差额，以任务 mask 保选择，再限制 action expert 的合并深度，把末部 task head 留在分支；初始观察分别经过这些分支，按子空间分数选一路并固定于本 episode。[MergeVLA 的受限分支](https://arxiv.org/html/2511.18810v1#S4)将共享参数、未共享动作消费者和路由分开，不是一个无 task 状态的全合并模型。某种合并失败或相对参数距离大，不证明任意方法都不可合并；幅度 mask 不检查更新符号，改 Attention/activation 后的差额也不能只归 merge。初始观测分数不是全程技能可执行性，跨本体与组合任务仍可失败，应绑定base/专家训练、mask/层边界、head/本体及episode选择身份。所有专家适配、SVD/阈值搜索、多次初始forward与mask/head驻留、动作求解和独立逐任务控制回归都计费；单任务退步、身份或路由支持失配时，保独立policy/原head、显式task选择与可信controller，不由学习free router或平均成功率批准无损合并、无遗忘和物理安全。<!-- source-family:SF-2025-ARXIV-2511-18810 -->

如果各 skill 的数据不能合并、独立微调又使参数更新互相冲突，还可从“如何加权已有 delta”转向“按已知 task ID 生成部分 delta”：共享生成器消费参数 patch 的类型、层与坐标，生成 action expert 的更新，再与 base 重建该 task 的策略。生成完可使用普通 VLA，不必在每步作 MoE expert routing；但 task ID 仍是必需输入，VLM 的 task-specific 稀疏残差与 mask 仍另存，不能说所有技能参数已被压入一个共享模型。[NestedVLA 的有限三 skill 对照](https://arxiv.org/html/2610.23271v1)支持这条生成而非静态聚合的替代分支。<!-- source-family:SF-2026-ARXIV-2610-23271 -->

这种分责增加生成器、每 task embedding/output head 和重建维护；增加新 skill 仍须扩展并重训，任务身份未知、任意顺序无遗忘及实机迁移没有得到验证。固定稀疏预算本身已损失能力，生成参数又有额外重建误差，不能把全部质量差距归于同一个容量瓶颈；所报 checkpoint 存储比也不等 GPU 峰值、切换延迟或吞吐。数据可合并、简单 adapter 已足够或生成失准时，保留 joint retraining、独立 delta/原 expert 与逐任务回归，不把参数生成命名为已解决 continual learning。

### Growing Policy Pool 需要分离 Commissioning 与 Onboarding

工作条件固定时，部署一份既有的强策略最省试运行。若换了相机位置，不同策略的强弱可能对调。为这次条件试用已有策略，再决定让谁执行，叫 commissioning。假设每种策略有四次试验，前三次用于选择，第四次计分。若把第四次成功也计入排名，获选者就带着答案参赛了。[RouterVLA v1](https://arxiv.org/html/2606.27355v1)在 LIBERO-Plus 的 398 种条件、28 个冻结策略中，对每个可用策略做这种三试一评，轮换计分编号。只按探测成功表现选择，就从全局固定策略的 46.86% 到 61.49%，但每种条件平均需要 65.5 次探测；计分隔离也不等于按时间模拟上线。

总共只有六次怎么分？[v2](https://arxiv.org/html/2606.27355v2)用语义匹配和既有可靠性形成先验，试过后以成败更新，优先再试那些不确定、又接近领先者的策略。留出 200 种扰动条件，作者正文报告对同样六次探测的语义 Top-3 为 60.53% 对 58.89%，配对差 +1.64 个百分点；预算减到三次时，反而是语义短名单领先 0.56 个百分点。这些是同一候选可用范围内的模拟记录回放，探测本身并非免费的实机动作。

新策略入池（onboarding）是另一项决定。假设甲擅长的场景旧池全能做，乙总分较低却能补一个盲点；按互补性先筛，甲就不能只凭高均分入池。v2 先用 118 种条件筛出能补原 12 个策略漏项的候选，再按另 80 种校准条件的平均成功率选出五个，冻结后才交留出集计分。这批候选中，不作互补性筛选也会选到同样五个，不能声称这道筛选本身提高了成功率。保留候选版本、条件划分、可见试验及预算；一旦探测泄漏、覆盖不足或环境漂移，保留原策略、保守控制器或人工接管。入池不授予真实执行权限。

策略池固定后，适配也可以先改变basis heads的组合系数，而不为新示教重训整条VLA或只选一个完整expert：让共享表示的多个动作head形成有限候选空间，再以示教误差的线性规划估计本次组合，部署固定这些系数。[MoS-VLA的受限分支](https://arxiv.org/html/2510.16617v1#S4)由此把参数训练与任务组合校准分开；没有gradient update不等没有新数据或计算。有限head张成的策略空间有支持上限，任意policy集合不自动成为封闭Banach空间，线性组合的动作也不自动合法、可执行或安全。应绑定base/head、示教人口、求解目标和系数版本，分别验组合误差与真实闭环；buffer/广播、全部heads、LP、示教与控制都计费，baseline是否同样使用新demo也影响归因。任务超出basis支持、组合失真或时限不合时，保留原policy、独立适配/重训和可信低层controller，不由少量有限试验或“gradient-free”批准零成本跨任务能力。
<!-- source-family:SF-2025-ARXIV-2510-16617 -->

### Reset-free 学习必须把可逆性当作环境合同

C7 滑出夹爪后，落在可达的桌面上和落到机械臂够不到的地方，都可能给出一次抓取失败。前一种还能试着重新定位，后一种若没有其他工具或外部复位，此后再换多少抓取策略也拿不到同一只杯子。每回合重置环境能公平比较从初态出发的策略，却隐藏了持续运行时的这种差别。要分别记录任务失败、是否仍有获准的恢复路径、是否已回到规定初态分布。

[仿真中的复位判据](https://arxiv.org/html/2609.17745v1#S3)先保存位置、速度和接触等完整状态，从该快照另试特定领域的恢复程序，例如检查掉落物还在不在工作空间内，再恢复快照，不让诊断本身改变待评轨迹。还可与取消陷阱的对应环境比较，区分策略没学会和环境把后续学习机会切断。有限搜索没找到路径不等于证明所有办法都不可逆；多引擎试验只覆盖定义过的恢复条件，真机也没有免费的快照。恢复权限、环境模型或安全边界不明确时，停止在线探索，请人复位，重验状态后再用已验证的冻结策略。<!-- source-family:SF-2026-ARXIV-2609-17745 -->

可逆性检查之外，训练还要决定何时付出一次环境复位。与每回合或固定步数复位相比，可用最近状态多样性不足作为环境可能卡住的代理，在预先限定的训练环境中请求复位；低多样性也可能是有效动作的重复，不能证明物理不可逆。[Sawyer-Peg 仿真对照](https://arxiv.org/html/2303.17600v1#S5.F7)中，频繁复位的基线按环境步较快，但改用已发生的复位次数作横轴后，几条曲线接近。应分别记训练交互步、环境复位次数及其实际代价、终点成功，并在独立留出场景评价冻结策略。这不是实机复位自治或执行安全证据；代理不准、恢复支持或操作费用不明确时，保留固定间隔、外部复位或停止试验，不把训练触发器授予部署控制权。<!-- source-family:SF-2023-ARXIV-2303-17600 -->

可自动复位还不等于已经允许自动改写整个实验。另一条[受限实机搜索分支](https://arxiv.org/html/2606.19980v1#S3)先由人开发并冻结safety、reward与reset的Gym接口，再让agent只修改policy/训练代码，以相同量尺记录物理试验，多个station异步交换假设。这里冻结的是实验合同，不是任务真值或操作系统隔离证明：所谓held-out视频已用于开发反馈，reward仍是视觉/本体proxy；reset里的抓取校验、路径规划与重试也没有覆盖所有失败或给出耗时上界，换rollout目录更不等物理场景恢复。试验必须把单次成功、允许见失败后重试及搜索至连续达标分开；1→4→8站更快到达目标同时利用率下降、token费用超线性，不能以达标wallclock代替净资源或独立可靠率。人核/标注、接口开发与漂移回归、全部复位/失败物理试验、policy训练和station硬件均计费；API与现场支持失配、reset失败或安全条件不明时，停止搜索并回冻结policy、可信controller与人工复位，不由接口不可改或一次连续成功批准开放实机自改进。
<!-- source-family:SF-2026-ARXIV-2606-19980 -->

不重训原 policy 的恢复，也可以只尝试回到较早的机械臂配置，而不假定能够 reset 场景。[Backtrack的受限分支](https://arxiv.org/html/2610.32941v1)从冻结 VLA 已计算的表示训练 episode-outcome failure head，超过阈值后暂停 policy，反放正常执行中实际达成的位姿增量，再以新观测交回同一 policy；被障碍挡住而从未发生的命令不能拿来反放，夹爪的绝对或增量语义也须分别处理。这个返回仍受跟踪误差影响，既不恢复物体位置，也不撤销接触，回退过程还可能继续改变场景；低 failure 分数只是重入提议，不是安全可达或任务可解证书。训练将整段最终成败赋给各帧并平衡来源，检测到未来失败不等识别当前可恢复原因；从无 trigger 人口的高成功率也不能推出每次干预必要。固定步数与带滞回的自适应回退共享执行预算，较低阈值下后者会反退，短任务亦有负收益。原对照只在仿真中计回退 steps，特权瞬时恢复的更高成功还混合精度与耗时，不能替真实反向轨迹。Head/rollout训练、检测、全部退让和重试均付费；不可逆物体变化、跟踪或预算不合时，保停止/人工复位与已验 controller，不让曾走过的路径或冻结权重绕过独立 safety envelope。
<!-- source-family:SF-2026-ARXIV-2610-32941 -->

可达性值还必须与任务允许的动作集合相容，而不只与自由空间动力学相容。若机器人须始终满足光滑等式约束，价值学习中的控制也应限于该流形的可行动力学；对满行秩约束Jacobian、速度积分器与欧氏控制球，可将梯度投到切空间后求受限Hamiltonian。[一条受限学习式规划分支](https://arxiv.org/html/2511.03591v1#S4)再让这份值参与逐对避碰规划，而非先学允许离开任务流形的可达域、部署时才要求保持约束。这个闭式不直接适用奇异约束、任意控制边界或执行器，切向瞬时控制也不保证离散步之间一直合法；零投影的控制定义须另验。神经PDE残差和末端阈值不提供全域误差证书，多对agent各自可避亦不证明共同控制始终存在，求解失败后调用同一近似值的避险动作更不是独立已验backup。原局部机器人对照仍有碰撞，并承认中间轨迹漂移和抖动，不能将理想HJR安全结论移交给learned planner。约束/动力学、扰动支持、值模型、采样与执行时钟应共同保存；训练、每对值/梯度、投影求解、感知及实际闭环回归均付费，单臂mean规划时间不授fleet deadline。流形支持、误差或实时条件不合时，保显式约束规划、可信低层controller与独立安全filter，必要时停机，而不由低残差或较高平均成功率批准物理执行。

<!-- source-family:SF-2025-ARXIV-2511-03591 -->

### Fleet 学习必须把部署、干预与再部署组成版本循环

离线 imitation 或一次性 RL 在环境稳定、人工演示足够时最容易复算；真实 fleet 上的新 failure 却只会在部署后暴露。若只把人工接管片段丢回通用 replay buffer，系统会失去当时的 policy、embodiment、observation frontier 和 intervention reason，无法判断新策略究竟修复了什么。持续学习因此应保存一条版本化循环：

```text
deployed policy revision + embodiment/environment identity
→ intervention and outcome receipt
→ offline value/policy update on frozen evidence
→ bounded online correction under a safety envelope
→ canary redeployment or rollback
```

deployment owner 持有生效 revision，teleoperation/intervention service 持有接管事实，training run 只产生 candidate policy，controller 与 safety monitor 仍拥有动作提交和 veto。该循环获得更贴近失败前沿的数据，却引入 on-policy exploration risk、选择偏差、版本碎片和旧能力退化；干预稀疏、奖励不可信或物理 blast radius 无法隔离时，应停在离线更新、simulation/shadow evaluation 和人工审批，不把“来自真实 fleet”误写成安全证明。

<!-- source-family:SF-LWD-FLEET-OFFLINE-ONLINE-ROBOT-RL -->

即使在线更新只产出候选策略，端上训练也要分别给单次更新的 minibatch 和持续驻留的 replay buffer 留内存。[R³ v1 §§III-B–D](https://arxiv.org/html/2308.15039v1#S3.SS2)比较已耗训练时间与已消耗数据预算的进度来调批量，另在总内存上限内分配两份预算；重叠帧只存一份能容纳更多回放样本，却增加按需重组的读成本。两份预算因此不能靠放大同一个旋钮解决。Table IV 中 Xavier 上的 DQN 两种配置仍分别有 39.6% 和 43.6% 的训练子任务超期，不是动作周期的测量；DonkeyCar 是端侧设备训练加 Unity 仿真，R³ 跑完数据预算而 MAX-A 因内存溢出提前结束，奖励不宜作等预算比较。训练进度、内存占用与候选策略质量须分别验收；预算不足时延后更新或回到离线训练，继续用已验证的策略和控制器。<!-- source-family:SF-2023-ARXIV-2308-15039 -->

原来的部署日志如果同时包含旧策略、自主试跑和人的接管，就要分别保留动作从哪里来、训练时如何给它标注。在 RECAP 中，价值模型根据带成功标签的轨迹估计每个动作的优势，再用任务自己的阈值生成二值条件，供 VLA 的离散与连续动作分支读取。训练时可以省略这个条件，使同一策略也能拟合未加条件的动作分布。研究者把专家实际接管的动作标为正样本，其余动作仍按价值估计标注。部署可请求正类动作，仍由低层控制器核验并保留人工接管。价值模型、阈值、人工标注、接管和重置都要计入成本。叠衣、装盒和咖啡制作中的成功率和每小时成功次数是分别测得的。估计优势或人工标签不可靠时，可回退已验证的示教策略。[RECAP v1 §§IV-B、V-B/D、VI–VII](https://arxiv.org/html/2511.14759v1#S4.SS2) <!-- source-family:SF-2025-ARXIV-2511-14759 -->

接管记录也可以给学习中的value提供人工锚，而不只被筛成imitation后缀：保存同状态下实际human动作与被覆盖的novice提案，分别给高低proxy标签，再用双buffer中的转移传播这份分布value、让actor消费其均值。[H-DSAC的受限分支](https://arxiv.org/html/2510.06038v1#S3)去掉环境reward，不去掉人工监督；未接管状态也不能因此改标为safe。拟合proxy return的variance不是已校准真实风险，mean-minus-entropy目标不等tail约束或shield；原Dirac/Gaussian KL与干预混合law资格未闭，不照印式补完整执行recipe。有限受监督路线、显式感知/导航状态及非零失败不授无人监护或道路安全。全部感知/定位/标定、人工注意与接管、双buffer/critic和policy训练、独立闭环回归均付费；人标、支持或uncertainty不合时，保完整接管事实、原示教/离线更新与可信controller/停机，不由distributional名字或接管下降批准真实意图、物理安全或生产净速。

<!-- source-family:SF-2025-ARXIV-2510-06038 -->

接管触发还可以从“已经失败”移到“持续不再取得进展”，但两者不能混作物理风险。可用当前动作的预测latent估计离线proxy价值，再从短窗价值变化提出是否干预；触发后，从以往恢复片段选择高proxy目标，由goal-conditioned policy重新生成当前状态到目标的纠正chunk，而不直接重放过去动作。价值、目标检索和动作生成是三个可错接口，筛出的高价值endpoint也不证明现在可达。

[UniIntervene的有限真机对照](https://arxiv.org/html/2606.12372v1)中，移除memory目标几乎不改离线trigger F1，却降低在线成功，说明检测好不等恢复好。成功轨迹时间进度、模型价值与training-rollout相似度都不代真实任务或安全标签；人工接管step比例下降也不等无需监护或总人工费用同幅降低。Proxy/未来encoder、memory筛选、恢复训练、全部rollout和回归均计费；价值失准、目标越出支持或净预算不合时，保留原policy、固定检查与人工接管，独立controller和safety monitor继续持有动作veto。
<!-- source-family:SF-2026-ARXIV-2606-12372 -->

干预数据进入 post-training 时还须声明被保留的是哪段纠正：只采最后一次接管到任务成功的后缀，可减少不连续或错误动作进入 imitation，却同时丢掉此前失败与多次修复的状态。再把干预样本的目标比例提高，改变的是监督人口与梯度权重，不证明对原部署分布无偏或旧能力必然保留。[有限真机对照](https://arxiv.org/html/2603.09121v1#S3.SS2)只支持特定 arm–hand、两项任务和采集流程；相同轨迹条数也不等于相同状态、时长或人工成本。接管 anchor、policy、arm/hand 时间对齐、过滤规则与采样比例应共同进入训练身份；后缀覆盖不足或纠正不可信时，保留更完整轨迹、离线审阅与人工接管，更新后的 policy 仍须经过低层 controller 和 safety envelope 验收。<!-- source-family:SF-2026-ARXIV-2603-09121 -->

#### 由谁决定探索幅度，价值在哪一步结算？

离线 policy 与固定探索噪声在阶段稳定时易复算；接近物体的精细操作与尚未接触的寻找阶段，对探索幅度可能要求相反。一个受限分支先用 robot mask 外的视觉 motion 提议交互标签，再由 critic 预测交互概率，将 flow 初始噪声方差随该概率降低；优势加权的 flow 回归仍在冻结轨迹与人工纠正数据上更新 policy。改变的是候选动作的探索分布，不是接触真值或执行授权，交互 proxy、mask/critic 版本、噪声范围与数据来源都要进入训练身份。<!-- source-family:SF-2026-ARXIV-2602-20715 -->

代理错把背景运动当接触，会过早压小探索；漏掉静态受力也可能在精细操作时放大抖动。[IG-RFT 的有限 pi0.5 真机两任务消融](https://arxiv.org/html/2602.20715v1)支持阶段条件化相对固定噪声的选择，不能把四任务成功均值、两任务间 min–max 或人工干预数当安全或统计保证；60 条专家 demo 加40次人工纠正 rollout，与100条专家 demo 是不同采集人口。视觉标签、subtask 标注、critic 训练与真实 rollout 均付费，整个 pipeline 不因同更新次数而等预算。交互标签不可靠、奖励不可信或物理风险不能隔离时，保留固定噪声/BC、离线更新与人工接管，controller 和独立安全层继续持有最终动作权。

动作 chunk 在部署时经过平滑或 receding-horizon 后处理，离线预测正确也未必对应相同的真实行为；这些控制优化在稳定运动中仍必要，不能仅为对齐训练而移除。一条不同于按阶段缩放噪声方差的适配分支，保留预训练 flow 动作生成器，让额外噪声头选择初始 latent，再将 action critic 对生成动作的价值蒸馏给 noise-space critic，使噪声头更新不必反传经过完整 flow。在线采集把实际控制栈留在闭环中，模型更新只产生新策略候选，controller 的执行与安全权限不变。噪声范数阈值只是支持域约束的代理，不是原动作分布的 KL 保证、逐输入等价或物理安全证书；critic 失准或后处理改变后仍需重新验收。[必要机制与局部限制](https://arxiv.org/pdf/2512.01801v1) <!-- source-family:SF-2025-ARXIV-2512-01801 -->

这类在线适配还须绑定采集时的策略和控制变换：先用离线模型在真实闭环收集 warm-up，再将较旧 rollout 与最近两个 checkpoint 的 rollout 分库、按声明比例取样；不混入 teleoperation 只是减少一种行为失配，旧 replay 不因此成为当前 on-policy 数据。蒸馏时也要记录原 normal noise 与自产 noise 的采样人口，不能把混合覆盖当作无偏或稳定保证。真机 warm-up、critics、噪声头、轨迹后处理和在线探索都有费用，移动成功均值与独立 checkpoint 评价分账；小量精细操作的改善不消除早期退步、稀疏奖励漂移或更大任务的支持不足。价值或任务回归、真实探索风险无法隔离时，保留原固定噪声/BC、离线更新与人工接管，而不是让辅助 critic 自授继续执行。<!-- source-family:SF-2025-ARXIV-2512-01801 -->

噪声头的更新器不变时，也可先改变它收集了什么经验：每次由生成policy提出有限动作候选，用critic ensemble的价值与分歧共同选择一个真实执行，再把部分候选换成初始BC policy的采样，避免当前selector把proposal支持过早收窄。[受限探索分支](https://arxiv.org/html/2606.19656v1#S3)在冻结生成器的噪声头适配中，只需绕过当前noise selector取得这份初始候选，不是回滚生成器权重或给loss加BC项；该选择只用于训练采集，测试仍可关闭。Ensemble分歧只是探索proxy，prior采样也不保证可行或安全；fleet共享当步value/分歧统计，只重标两者相对尺度，不是已证跨机器人去重或联合动作分配。应保存collector、初始/当前proposal、候选数、ensemble/fleet与尺度，再以相同环境预算和完整采集成本分别验收；更多候选/成员会饱和，每步探索也可能浪费。全部生成、critics/更新、同步通信、真实试验重置与新旧闭环回归均付费，相同envsteps不签同算力或时延。支持、估值或实际控制失配时，保直接BC/原noisehead采集、较小候选和独立controller，必要时停机/人工接管，不由少采样步数或较高模拟成功批准自主安全探索。 <!-- source-family:SF-2026-ARXIV-2606-19656 -->

如果要更新 flow 的整条 velocity，而不只选择初始 noise，还可以为中间状态另学一份 value：固定环境 state 与当前确定性 flow，内层没有 running reward、discount 为1时，中间 value 可定义为沿该 flow 到终点后的 outer action-Q。训练从数据动作与噪声的直线路径取中间点，仍须向前求终点来构造 target，再以该 value 的局部梯度修正 flow-matching target，通过 stop-gradient 回归 velocity；免穿过 solver 反传，不等于免掉 solver。[Q-Flow 的有限离线/在线对照](https://arxiv.org/html/2605.13435v1#S4)支持这个更新接口，学得的内外 value 仍有估计与支持误差，policy 改变还使目标不断移动；target critic 只缓和波动，不提供稳定或单调改进证明。额外 value 网络、终点求值、flow steps 与全部训练均付费，复杂 action-chunk 任务仍有反退，模拟回报不授 VLA 迁移或物理安全。数据支持、价值梯度或总预算失配时，保留仅训初始 noise、原多步 policy、直接 BC 与独立 controller，而不让中间 value 替动作执行验收。<!-- source-family:SF-2026-ARXIV-2605-13435 -->

离线action也可沿当前flow逆向构造中间状态，再把flow内步与真正环境step分成两只时钟：内步不产生环境reward且discount为1，每批随policy重算虚拟轨迹，让中间value直接消费环境末端的TDtarget，并配行为正则与局部value梯度更新velocity，而不反传整条solver。[受限RQL分支](https://arxiv.org/html/2606.17551v1#S4)的连续ODE可逆，不使有限步reverse Euler成为forward Euler的精确逆；以 v(x)=cx 为例，步长 h 的反向一步把 x 乘以 (1−hc)，再正向一步乘以 (1+hc)，往返为 (1−h²c²)x；取 h=1 才是 (1−c²)x，不能无条件称虚拟数据严格on-policy、零偏差或零方差。原Gaussian到逆得起点的失配、critic/expectile与环境随机性仍须各验，正则也不自动消除支持误差。逆流重算、全部BC/value训练、参数搜索、完整flow/chunk执行与真实任务回归均付费；较长horizon仍可反退，有限模拟不授VLA/真机收益。数值、支持或价值失准时，保原flow、多步求值、直接BC与独立controller，不以免BPTT名称批准免费或精确policy改进。<!-- source-family:SF-2026-ARXIV-2606-17551 -->

#### 补人类数据还是补目标本体的示范？

人类数据的角色还须按训练阶段区分：广泛ego数据可提供动作/语义先验，目标任务的人类示范可补机器人数据未覆盖的指令和对象，目标本体示范则继续约束实际控制。先把头、腕和手指轨迹经标定/重定向接到人手式动作空间，再以相同flow目标分阶段混合训练，不使这些来源互相等价。[In-N-On首版的受限分支](https://arxiv.org/html/2511.15704v1#S3)还把视觉与pose特征交给human-v-robot判别器：判别器最小化分类loss，上游encoder经梯度反转承受相反压力，同时保留动作回归；改变的是哪些域线索留在sharedfeature，而非从RGB直接取得机器人关节真值。配比、来源/阶段、动作frame和梯度consumer须共同声明，探针变得不可分也不认证所有域信息消失或动作语义保真。

有限真机结果只支持目标任务混训的局部选择：所谓OOD可在human数据中已见，语言跟随有“朝正确对象移动”的较弱判定；pouring除一条完整机器人示范外还列有分阶段示范，不能称总机器人监督只有一条。域对抗的部分子阶段反退、少量trial与残留碰撞/接触失败，也不证明普遍域不变或新行为零样本迁移。Wearable/teleop采集、时序/坐标转换、所有预训与后训、重采样/判别器及独立闭环回归均付费；域标签、动作质量或本体支持不足时，保留原生示范、普通mixture和专用controller，或显式保留动作所需域条件，不让human数据规模或probe约半概率替代物理验收。

<!-- source-family:SF-2025-ARXIV-2511-15704 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2604-13645:start -->
多来源对齐也不能以抹去所有 domain 信息为目标：同类观测在模拟与真实系统中可能对应不同动作分布，完全域不变会把动作所需的区别一起丢掉。一条条件分支显式保留 domain condition，同时对齐其余表示；混合比例因而不只是样本条数的重加权，还会改变表示与条件行为。它与前述 action schema 对齐不同，解决的是哪些域差异应保留，而不是把模拟观测认证为真实事实。

域标签、对齐训练和真实校准带来额外成本，标签错误或对齐失败也会放大负迁移。Sim-and-Real Co-Training exact-v1 只在有限三任务、balanced regime 下做真机验证；普通 ADDA/OT 的平均结果还低于直接混训，组合结果不证明域条件对所有 VLA 必需。域差异小、标签不可靠或证据不足时，real-only、普通 mixture 和保守真实微调继续成立，latent 对齐不能替代下游物理验收。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-13645:end -->

模拟到真实的表示迁移也可以先分开训练teacher与student，再分两步规定判别器权限：固定两侧表示训练域判别器，随后固定判别器参数、让其输入梯度回到student，同时保留原VLM目标；前帧预测动作文字可另作为当前输入。[CoC-VLA的受限分支](https://arxiv.org/html/2511.19914v1#S3)因此必须区分“参数冻结”和“梯度停止”，却不能由域loss相近认证分布相同、动作充分或真实安全。完整对抗符号与学生所读人口未闭时，不将权限示意拼成唯一可执行训练recipe；前帧自产动作也不是新观测，删除原reasoning不保证保住完整状态。应绑定两域数据/split、teacher/student与判别器版本、梯度方向/更新阶段、历史生成和动作接口，分别验域迁移、时序输入与真正闭环；open-loop ADE/collision和文字匹配不代接触反应。模拟难例比例不代表现实风险人口，更多历史可改善一项却损另一项。全部双预训、合成/标注、判别器/学生更新、历史与部署推理及持出/真实controller回归均计费；域标签、目标或控制支持不合时，保real-only/普通mixture、当前真实观察与原policy/独立controller，不由知识迁移、较少在线模块或域probe批准无泄漏、同域真值和道路安全。<!-- source-family:SF-2025-ARXIV-2511-19914 -->

## Sim-to-real 不只是视觉 domain gap

差异包括：

- camera、lighting、texture；
- mass、friction、compliance、contact；
- sensor noise、delay、dropout；
- actuator dynamics 与 calibration；
- control stack 和 safety limits；
- task distribution 与人类干预。

若模型在真机上抓不住 C7，先固定初态与命令，比较模拟与实测开口、接触时刻和杯子位移。回放同一命令已经滑落，就优先查摩擦、执行器和时钟；回放相符、改成视觉闭环才失败，再固定轨迹换渲染、标定或图像延迟，看哪一步先改变命令。前者没有测策略遇到偏差后会不会纠正，后者也要防止初态差异冒充视觉误差。

domain randomization 改善部分 robustness，却不能覆盖未建模物理；real-world fine-tuning 提高适配，又可能降低原有 breadth。可行路线通常组合 simulation breadth、real calibration、online observation correction 和 conservative safety envelope。

目标接口也可以先统一跨视角任务：用第三视角图像与目标mask指定要交互的对象，另以event指定break、use或pick-place等任务，再以模拟器的特权几何和自动分割制备训练任务。[受限跨视角分支](https://arxiv.org/html/2507.23698v1#S3)先用模仿学习及可见性/中心辅助目标训练，再以受约束RL更新动作head；部署读当前观察、goal view/mask与event，不因此取得训练时的voxel真值。Goal相机、mask/event、训练人口与特权标签、冻结集合和动作坐标须共同保存，分别验目标可识别、可达与执行完成。Minecraft训练和有限Mecanum真机结果不授任意本体迁移，长距离/碰撞失败仍在，辅助模块组合也不证明每项普遍必要。任务制备、模拟/分割、IL/RL、goal与当前视图编码及真实闭环回归均费；目标、视角或动力学失配时，保明确任务/校准几何、真实示教与独立controller/接管，不由统一goal space批准无特权训练、通用sim-to-real或安全到达。<!-- source-family:SF-2025-ARXIV-2507-23698 -->

视觉干扰也可以作为动作policy内部的条件，而不只靠训练时随机化外观或先把图像恢复成标准颜色。对多view RGB分别以共享的卷积路径与饱和度/亮度histogram路径生成紧凑latent，跨view平均后，一路产生最终视觉层的FiLM尺度/偏置，另一路作为token进入policy Transformer的memory，和本体状态一起供动作decoder读取。[Bi-AQUA首版的受限接口](https://arxiv.org/html/2511.16050v1#S3)只以示教动作L1与CVAE KL联合训练这份条件，没有单独光照标签；它改变视觉feature与序列动作两个消费者，不等于latent已唯一识别照明，也不保证跨view平均保住每个相机的局部退化。

训练中读取动作标签的CVAE encoder与部署仍读取当前观察的policy encoder须分开：先验动作latent不能替代lighting token的实际memory路径。预测的是leader关节位置/速度/力矩chunk，再由独立双边位置/力控制转换并跟踪follower，不把模仿误差、力反馈或buffer存在认证为安全接触。首版同十段示教的双路径组合在动态灯光切片较好，只有token的分支却全失败，FiLM-only在蓝光还高于完整模型；换物体/干扰仍有零成功，不能写所有组件普遍必要或无损光照不变。30Hz图像对齐到100Hz不产生独立新视觉帧，成功rollout的时间均值也不含失败和同人口可比保证。全部示教/力矩估计与对齐、两个视觉路径/调制/token、训练、chunk缓冲/1,000Hz低层跟踪和独立接触/新光照回归都付费；光照支持、时钟或控制质量失配时，保原视觉/较窄已验光照、重新示教和独立controller/接管，不由有限任务成功、label-free名称或较快成功轨迹批准一般部署、安全力控和所有水下条件。<!-- source-family:SF-2025-ARXIV-2511-16050 -->

在特权teacher到视觉student的迁移中，还应分开两份训练人口：示范的中间snapshot可用于重置teacher的探索起点，让它先练原本难以到达的阶段；student则在teacher与自身rollout访问的状态上读取teacher动作标签。前者改变reset支持，后者改变模仿的observation支持，不能因为都来自simulation便合成同一份数据预算。[VIRAL首版的受限对照](https://arxiv.org/html/2511.15200v1#S2)中，纯BC的loss下降更快却有更差部署表现，说明拟合teacher自己的轨迹不能替student访问状态验收；默认混采比例只是该配置选择，特权stage/物体/力状态也没有成为RGB/proprio student的真实观测。

这条路线仍复用预训WBC、模拟遥操作重置示范和真实手指SysID/相机对齐，未做真实policy微调不等没有真实测量或工程费用。更多GPU同时改变并行经验和batch，较高成功不能唯一归因硬件数；正文54次成功/59次试验也不能直接改称54次连续成功。示范/奖励、teacher/student全部训练、渲染随机化、标定和失败恢复均付费，低层policy的命令接口不自动构成硬安全包络。reset、学生可见性或真实接触支持失配时，保目标本体示教、较保守采集/混合人口与已验controller/停机接管，不由低模仿误差、大规模simulation或局部cycle速度批准普遍迁移和物理安全。

<!-- source-family:SF-2025-ARXIV-2511-15200 -->

共享物理空间还会让其他policy成为环境分布的一部分：单机轨迹快、同组协同成功，都不证明遇到陌生对手仍能完成。可用自身历史checkpoints与不同训练方式的固定对手组成league，将对手相对状态作为无序集合编码，并在模拟器里加入近距物理耦合；[受限多机对照](https://arxiv.org/html/2605.22748v1)支持训练人口与交互模型共同进入policy identity，不是只增加随机纹理。该分支仍使用显式近距/碰撞reward和低层控制，安全不是自博弈自动涌现的硬约束；高密度完成率会下降，最快/胜场与少碰撞也非同一目标。真实试验依赖外部motion capture、单赛道与离机推理，不能把对FPV人类的成绩解释为感知同权或任意场景安全。历史及固定对手训练、交互仿真、集合encoder、全部rollouts与真实闭环测试均付费；对手、传感或交互支持超界时，保独立间距/限速、可信controller与停止接管，并在留出对手和密度上重验，不由有限race completion签发共享空间执行权。<!-- source-family:SF-2026-ARXIV-2605-22748 -->

奖励标注与真实执行也可能看到不同的几何证据。[一条受限操作分支](https://arxiv.org/html/2504.20520v1)先由人声明对象在多个投影中的相对关系，让VLM分别判断动作前提和完成条件，再以这些二元标签训练模拟reward；真实环境难以取得相同多视输入时，另由单视RGB-D预测可行性。这里依次交接的是人工关系、VLM标签、learned reward和动作建议，不是同一份物理真值，也不因有depth就消除遮挡与标定误差。应将scene/mesh、camera与示教修正、标注者/关系模板、reward及real predictor版本分开，分别验标签与真实outcome；模拟回放吻合、部分投影通过和成功早停都不批准真实接触安全。资产恢复、人工关系/标定、全部VLM调用、reward/策略训练、重标与真实回归均付费；证据缺失、单视失配或物理条件变化时，保留真实示教、显式几何检查、已验reward/controller与停止接管，不让受限关系标签替代独立safety envelope。
<!-- source-family:SF-2025-ARXIV-2504-20520 -->

扩大模拟分布还需要把训练内拟合与留出泛化分开，而不是按训练成功率选择场景数量。[一项受限生成场景对照](https://arxiv.org/html/2603.18532v1)从任务描述构造对象与空间关系，生成可交互环境并过滤部分无效配置，再以固定 batch 和 mini-batch 在不同数量场景上更新同一预训练 VLA；场景变多使每个场景获得的样本变少，训练成功降低，却改善了受测留出集合的成功。这提供的是给定任务、采样和预算下的 breadth—拟合取舍，不是所有场景越多越好，也不把自动 QA 批准为真实接触或安全真值。实机只比较未适配模型与完整场景集适配模型，同时改变 RL、生成步数和参数更新，不能把全部实机提升归因于多样性；少量拾放任务之外的关节、工具和长流程仍未验证，部分任务完成时间也退步。场景与对象生成、失败重试和人工修正、训练、随机化、标定、真实试验及 controller 都付费，资产库复用的分钟数不等从零生成或端到端成本。应同时冻结环境资产、训练采样方案、留出人口与控制配置，分别验训练内适配、模拟留出和真实任务；生成分布、接触或 tracking 支持失配时，保留人工冻结场景、真实校准与保守 controller，不用高训练成功或更广模拟库代替物理闭环。<!-- source-family:SF-2026-ARXIV-2603-18532 -->

当simulator的视觉gap很大、状态policy却已有真实成功支持时，可冻结只读state的base，让真实residual读取图像/proprioception，并把base action也作为输入，明确“修正哪一个proposal”，再由原impedance controller跟踪合成pose target。成功base rollout可用原Gaussian方差采样zero-mean noise作residual伪标签，不需人工逐步标注；但仍须预抓物体、可靠success detector和足够base支持。[有限base-action输入消融](https://arxiv.org/html/2602.23253v1)支持该consumer context，不能由“无需human demo”推出无需人工配置：实机goal来自人工GT pose加±1mm合成noise，而非完整自然pose-estimator误差链。0.5小时真实训练不含sim25Mstep、20条成功轨迹采集、标定与policy/controller费用；更快demo更新也有cycle反退，反光小孔和OOD base actions仍失败。base近零成功、视觉/pose失准或残差越界时，保留state base、直接真实BC/重新适配和独立controller/停机接管，3mm/5°成功规则与15Hz动作率都不签精密装配安全。<!-- source-family:SF-2026-ARXIV-2602-23253 -->

### 生成环境本身也是版本化训练状态

固定 simulator 和人工课程在任务集合较小、失败模式已知时最容易复现，也便于把 policy 改动与环境变化分开。Embodied curriculum 扩展到大量组合场景后，环境生成器可以根据当前失败生成新布局、对象与任务难度；它解决的是人工扩充慢和覆盖不足，却同时让训练分布、难度与可解性变成运行时可变状态。

<!-- source-family:SF-SIMWORLD-STUDIO-AUTOMATIC-ENVIRONMENT-GENERATION-WITH-EVOLVING-CODING-AG -->
因此生成环境不能只是临时脚本输出。每个 episode 至少应绑定 generator/code revision、base asset、seed、task contract、curriculum parent、可解性与安全检查，以及消费它的 policy revision。coding Agent 只拥有环境 proposal；simulator validator 拥有加载、碰撞、终止条件和可重复性检查；curriculum controller 才能把通过的环境纳入训练。生成失败、validator 不完备或 curriculum 漂移时，应回退冻结环境集与人工任务，而不是用更多随机场景掩盖不可复现性。[受限证据：arXiv:2605.09423v1]

自动环境生成扩大的是 simulation coverage，不是 sim-to-real authority。公开证据限于披露的 Unreal/Gym 环境与案例；真实 contact、sensor delay、actuator saturation 和安全事件仍须由物理系统证据重新验收。

环境版本固定之后，其“有利程度”仍依赖消费它的policy：联合优化布局与行为时，旧episode return可能在policy更新后过期。可从同轮更新后的agent critic读取各环境初态分布的估计值，直接或蒸馏成environment critic，再用它引导预训练生成器的clean proposal，并由具名投影执行声明的布局约束。[受限co-design分支](https://arxiv.org/html/2511.03100v1#S4)因此共享了轨迹学习信号，却不使critic自动无偏、追上policy或覆盖FIFO外环境；投影只承担其实际数目/位置等约束，不认证可解、可导航和真实安全，未闭score/投影recipe也不补成保证。应共同保存policy/agent-critic/environment-critic、初态人口、generator与projection版本，并以当前policy独立rollout检查效用。训练末更高return测的是所选policy–environment pair，不能替固定环境泛化，reward shaping还须保是否改变原目标；相同policy updates不等相同交互或墙钟预算。prior训练、所有guidance/投影、初态采样与蒸馏、环境生成/重复rollout及独立回归均计费；critic陈旧、约束或净质量失配时，保冻结环境集、人工课程/普通随机化与真实反馈，不由较平滑目标、高内部评分或少simulation样本批准最优环境和sim-to-real可靠性。

<!-- source-family:SF-2025-ARXIV-2511-03100 -->

## Latency 与 control frequency

先用 C7 的四个槽位算一次。假设从取图到可下发串行经过预处理与传输 8 ms、视觉和指令编码 12 ms、动作头 10 ms、后处理与检查 5 ms。合计 35 ms，平均每个候选动作仅 8.75 ms，却已错过 0 和 20 ms。若动作头减半，准备好下发的时刻改为 30 ms，仍只有两个未过期槽；即使把它完全省去也要 25 ms，救不回 20 ms 的对准。这些是教学假设。动作头加速确实多留了检查余量，但要挽回第二个槽，还得改善其他阶段或更改调度。

先决定要缩短哪一段时间，再比较模型大小或少做几轮求解。一次host观察到host动作chunk的调用，至少应拆开预处理、传输、视觉编码、prefill、动作生成、后处理与dispatch残余；action head的串行迭代数与单步成本共同决定它的费用。相同模型/观察下逐级替换后端和精度，可以定位剩余瓶颈，却必须保chunk长度、图捕获范围与实际数值格式：编译可能同时改矩阵精度，较低位宽也可能只覆盖部分模块。调用时长除以动作数只检查摊销执行预算，不保证每个新观察都获得及时反馈，长chunk不能因此变成更快闭环。

缩短动作去噪还可以分别选择网络深度和求解步数：先让可学习的层gate与剩余权重共同适配，按恢复后的动作质量选保留层，再用teacher/EMA目标训练较少步的student，而不只按删层当刻误差定结构。[LightDP的受限对照](https://arxiv.org/html/2508.00697v1#S4)支持这两轴在当前policy上联合取舍，但深度更少已损长链任务，原teacher与额外恢复/蒸馏训练仍付费。端侧denoiser的倍率不能跨过仍在的视觉/语言编码、感知与动作dispatch；应同时保存层组、步数、转换后真实后端与完整闭环质量。恢复不足或控制deadline失配时，保较深/多步原policy、短chunk重观测与独立controller，不由少参数或局部毫秒数批准原能力等价和物理安全。

[受限边缘VLA对照](https://arxiv.org/html/2610.34717v1#S5.SS2)中，fused低比特后端缩短GPU阶段后，未缩短的CPU预处理反而成为较大占比；少token动作步接近权重带宽约束，长prefill/vision仍受kernel与格式支持限制，host的小算子还可能付出多worker反复唤醒费用。因此应在每次优化后重验整条路径，而不按参数量、峰值算力或旧stage占比选下一优化。固定观察的median与少量frame action相似度不认证任务质量，不同编译进程间曾观察到夹爪命令翻转；两代表模型/单平台的支持也不外推全部VLAs。校准、capture/warmup、全部前后处理与动作回归都付费，质量、观察freshness或deadline失配时，保原数值/backend、短chunk重观测与独立controller，不由更高平均频率批准物理安全。<!-- source-family:SF-2026-ARXIV-2610-34717 -->

量化比较还须冻结“哪组层被改变”，而不只固定checkpoint与名义bit。一次[受限VLA审计](https://arxiv.org/html/2611.05093v1)中，压缩的backbone不是主要action迭代瓶颈；即便把该scope的时间降到零，整条host-to-action也只会小幅缩短，这不是所有模型量化的上限。标为W4的artifact还可能被library重编码、另量化activation；fakequant保留浮点副本与算术，更不能替真实低bit kernel证明显存和速度。应把layer scope、实际文件/scale格式、engine/kernel与真实执行分开固定，再报告文件大小、峰值驻留、GPU时间和完整调用费用。

闭环质量同样不能由标准任务上“差异不显著”签等价：配对扰动环境可暴露原平均数中未检出的损失，有限样本本身又只能排除一定幅度的差异；离线action误差不必单调预测成功。跨GPU软件、host与unified-memory口径改变时，即使weights与seed逐字相同，也不是只改变量化的一项控制。局部校准法未显著优于RTN不证明它永远无用，更不能把不同论文协议的近似分数称为同engine复现。全部校准、真实kernel、capture/warmup与配对闭环回归均付费；scope、执行或质量证据不足时保原后端、较高精度及独立controller，不由更小文件或n.s.结果授净加速、鲁棒等价和安全。<!-- source-family:SF-2026-ARXIV-2611-05093 -->

### 预测执行时刻的条件，还是减少动作求解？

场景在观察到执行之间已经移动时，只缩短推理仍可能追着旧位置行动；另一条补时分支先在冻结VLA的feature空间预测未来条件，再交给原动作decoder。用短观察序列估计patch运动，以语言相关性和运动选择要预测的位置，未选部分保当前feature；选中部分由条件flow展开，经单独的动作敏感alignment后拼回输入grid。[AHEAD的受限分支](https://arxiv.org/html/2606.02486v1#S4)再以多个预测样本的方差限制展开视野。它改变的是动作消费者所见的时点，不是获得未来新观测；冻结主干也不免预测器、对齐层和本体适配训练。

短时加速度外推会在碰撞、遮挡或深度运动中失配，样本共享的运动估计及启发噪声也不能给出完整校准；低方差不是物理安全或“未来恰好等于执行时刻”的证明。更多样本、光流、展开、对齐和原action head均计费，单GPU平均计时不能替完整控制deadline；有限对照仍有更简单运动模型或全patch预测更好的切片，固定视野和自适应停止也未在所有扰动上完成同预算比较。执行器仍须检查可达性、时限与真实反馈；运动支持、预测条件或预算不可靠时，缩短视野、重新观察，保留原reactive policy、显式状态估计和独立controller/停止接管，不由较高局部抓取率批准开放环境行动。<!-- source-family:SF-2026-ARXIV-2606-02486 -->

压缩动作专家之前，还应先检验已有checkpoint是否真的需要全部积分步。固定policy、观测初态与噪声，配对比较一次Euler和原步数，再用预先声明的质量等价界而非“不显著”判断是否可省。[六种flow VLA的受限研究](https://arxiv.org/html/2610.30735v1#S3)发现充分训练与较强预训表征下常有这种零重训分支，但部分小模型、长任务和早停checkpoint仍有差异；真机样本不足以确认同样等价，单步还可能减少有效动作模式。少一次action-head求值不等整机频率同比提升，配对回归、感知与控制都计费；任务质量、行为多样性或完整deadline不合时，保留原多步、较短执行段与独立controller，不把局部一步成功外推为所有flow、RL更新或安全保证。<!-- source-family:SF-2026-ARXIV-2610-30735 -->

动作求解的重复成本应与一次感知成本分开：在同一policy query内，先将视觉/语言prefix压成带全局摘要的条件vector，预计算各block的FiLM scale/shift/gate，多个denoise步骤只重算noisy action、flow time和小型sequence mixer。它用条件瓶颈与重新训练换取少做重复cross-attention，不保证空间细节无损，也不意味着recurrent state跨真实观测自动记忆。[MambaAct的受限替换](https://arxiv.org/html/2610.22951v1)保持十步求解，将311.5M action expert压到29.7M；同checkpoint预算下三seed LIBERO均值改善，但prefix从40.76升46.61ms，不能说所有阶段都快。<!-- source-family:SF-2026-ARXIV-2610-22951 -->

同压缩器的2×2比较支持该recipe下Mamba相对size-matched Transformer的质量取舍，Transformer却更快；gated与cross-attention专家容量不同，不能把质量差全归FiLM。真机两UR5任务用含0.5中途credit的normalized success，不等完整任务二元成功率；单query E2E包含I/O，也不自动满足30动作开放执行后的反馈期限。全模型fine-tune、条件构建、驻留、十步mixer与真实控制均付费，token pruning/少步求解组合尚未验证；细节、任务分布或净预算失配时，保留完整context/原action expert、更短执行段与独立controller，不由参数更小批准无损压缩或控制安全。

固定观察prefix可复用，也不意味着由当前动作候选派生的语义条件可以一起缓存。[逐步联合去噪分支](https://arxiv.org/html/2611.01215v1#S3.SS2)让prefix不读动作、仅缓存它的KV，而把每步noisy action的紧凑表示重新交给VLM，再供动作专家读取；同一观察未增加新证据，变化的是候选所对应的条件计算。旧候选的features即使来源仍新鲜，也可能与当前去噪state失配；应把观察身份与candidate/flow-time身份分开，配对验静态、滞后与当前读出，再比较完整质量及逐步重算成本。更多VLM计算可换较少积分步，但少步仍会损部分任务，局部model-side时间不等控制deadline；支持或净预算不足时，保静态条件/原求解器、较短执行段与真实重观测，由独立controller验收动作。
<!-- source-family:SF-2026-ARXIV-2611-01215 -->

### Quantization、Placement 与 Frequency 共享同一个闭环预算

固定切分点、统一精度和静态设备频率，在网络稳定且模型中间表示大小固定时最容易部署；具身闭环同时受到端侧算力、上行带宽、服务端排队、能耗和输出失真的约束，分别优化这些变量可能得到局部最优却错过 control deadline。运行时应把 stage placement、传输表示、量化位宽和可用频率组织成一次受约束的 plan：artifact builder 声明可执行的 split/precision 与 kernel 集合，telemetry 提供当下链路和设备状态，planner 提出满足 distortion、latency 与 energy budget 的组合，controller 仍拥有动作提交权。

例如端侧权重减半，若发往服务器的特征张量形状、格式和编码方式都没变，上传字节就不变。固定切分时，[一个协同推理模型](https://arxiv.org/html/2602.13052v1)在延迟、能耗及频率上限下选择端侧权重位宽和两端计算频率；其式 (30) 用失真上下界之差作目标，并没有直接优化任务成功率。若还想改变上传量，要另付特征编码或移动切分点的代价。后两项是扩展系统决策，不是这条优化式已经求过的变量。

联合规划能在资源变化时交换通信量、计算量与表示误差，但会增加 profiling、搜索和重新配置开销；论文中的 rate-distortion 近似若遇到新 embodiment、激活分布漂移或 tail queueing，最优解可能不再可行。变化快于重规划、distortion 无法校准或安全 deadline 很紧时，应回退到经过验证的固定切分、保守位宽和低层 controller，而不是让优化器把平均延迟当作物理安全证明。

<!-- SF-2026-ARXIV-2602-13052 -->

永久删除backbone通道与运行时降低位宽也应分账：hidden宽度牵动跨层residual，FFN intermediate宽度只缩局部扩展，可分别选retention、在SFT中适配后真实删矩阵，再固定该结构训练action expert恢复行为。[受限VLA压缩](https://arxiv.org/html/2610.26487v1)中，PPO能回收部分损失，却不能长回已删容量；标准LIBERO接近原policy也仍可在扰动集留下明显差距，真机实验还只覆盖较温和的intermediate剪枝。剪枝/SFT、模拟交互和RL均计费，单policy中位耗时也不是完整控制deadline。Robustness、语言/初态支持或deadline回归时，保留更大结构、原policy与独立controller，不由名义成功恢复批准激进压缩上线。
<!-- source-family:SF-2026-ARXIV-2610-26487 -->

网络变化要求重选 split 时，重新传输模型权重本身也可能耗尽动作预算。一个受限分支先将当前 split 所在的边界 block 在 edge 与 cloud 两侧各驻留一份参数；带宽预测越过阈值后，只在这段共同驻留范围内移动切分点，从而用冗余内存换取不搬权重的局部调整。权重驻留决定哪些切分立即可用，planner 仍需区分 activation bytes、两侧 compute 和重新配置费用；参数已经存在不表示请求的 activation/cache 或在途动作状态已完成交接。原提案以带宽升降选择范围内较大/较小传输量的 layer，只在局部算力变化可忽略的假设下成立，不是完整端到端最优证明。<!-- source-family:SF-2026-ARXIV-2603-20711 -->

双侧边界块使调整更快，却增加容量占用、带宽预测和切分身份维护；预测错、变化快于调整或可调区间太窄时，固定 split 与完整本地/云端执行仍是合理基线。RoboECC 在 A100 与 Orin/Thor 上的平均计时支持这一受限取舍，cloud-only 仍可更快，省云端负载不等于所有延迟最优；调整费用和冗余内存都不能用“占比小”免除。它没有报告动作质量或尾部控制 deadline，“不改计算”也不证明通信迟到对闭环无影响。部署应分别验收权重/切分版本、状态交接与真实行动时限，失配时回到已验证 placement、较短 action chunk 或独立 controller/停机，不把有限单步加速当作物理安全。[必要接口与评价](https://arxiv.org/html/2603.20711v1)见 IV-B 与 V。

#### 减少跨帧视觉计算，什么证据值得重算？

视觉 token 压缩也可带有跨帧状态，而不是每一帧独立按同一比例删减。一条受限分支在 warmup 中分别积累任务 attention 和 depth edges，把 union 作为 protection，其余 patches 按 depth region 分配 merge 比例；配对与目标压缩量在若干帧内逐步生效，让当前 action conditioning 逐渐转入压缩视图。Depth 这里是运行时压缩的外部结构 prior，不要求原 policy 新学一条深度输入通路；近场或高 attention 仍不自动等于全部真实任务证据，聚合均值也不保下游动作语义无损。

恢复需要区分两个层级：局部 depth 变化使 region 回到 full tokens，重新收敛后再逐步合并；旧 semantic protection 中各 patch 相对初始化 depth 的变化绝对值之均值，则在未搬运物体的条件下触发全局 warmup、保护集合刷新和重新分区。辅助 wrist view 从预测 action chunk 的夹爪与运动趋势选择压缩或 full view，只管理感知预算，不证明实际抓持、消除反馈滞后或授执行权限。[DepthCache 的有限4090/双RGBD对照](https://arxiv.org/html/2603.10469v1)支持这种速度—质量分支，但实机 core 成功55/60降至52/60、sorting 也有成功退步；推理平均耗时不等完整控制 deadline。Depth、camera、instruction、protection、merge topology/window 和 reset 应与当前观察绑定，warmup、深度、配对/恢复及原 action 解码都计费；深度失准、同 depth 变化漏触发、压缩质量或时限失配时，应恢复 full tokens、关闭辅助压缩并重观测/缩短 chunk，保留原 policy 与独立 controller，不让保护分数或预测动作签发物理安全。<!-- source-family:SF-2026-ARXIV-2603-10469 -->

例如用一维特征演示缓存的判断：上次重算值为 0，随后每帧增加 0.04。若容差是 0.10，第三帧与前一帧仍只差 0.04，与实际保留的值却已差 0.12。若这块图像恰好是将要接触的杯沿，把它删掉同样丢证据；此时可能要扩大重算预算。

不必把所有未重算的视觉token都交给同一种命运。把“对当前动作是否重要”与“旧cache是否仍可用”分开：前者给有限重算名额排序，后者由当前浅层value相对上次重算的drift、cache是否存在与age共同提出资格。慢变化应累计到上次重算，而不只比较相邻帧；剩余未重算token中，valid者复用、invalid者剪去。有限预算还要留维护旧cache的份额，重要且invalid只是优先级，不保证预算总能覆盖；patch特征匹配搬来的历史saliency也不是对象真实身份。

[受限三路对照](https://arxiv.org/html/2610.34519v1#S3)固定相同重算集再改变其余token的reuse/prune，显示低drift时丢弃可损失仍有用上下文，高drift时复用又会传入陈旧状态；这个shallow诊断不认证全部deep KV或动作正确。阈值/age与新backbone、层位和任务须重验，保模拟成功反退、有限first-action诊断与真实policy-call费用；固定重算token数也不使浅层全算、reuse的KV读流量、选择/搬运和整条控制latency消失。校准、初始memory、持续浅层计算、全部cache驻留/刷新和动作回归均付费；漂移、对应、预算或任务质量失配时，保全量重算、较保守剪枝/reuse与短chunk重观测，由独立controller决定动作，不以valid命名或更低prefill费用批准物理安全。<!-- source-family:SF-2026-ARXIV-2610-34519 -->

低精度还会改变提出删选的模型本身：若保留依据来自attention，量化不仅扰动被消费的value，也可能改变哪些patch先被选中。一条[受限量化感知分支](https://arxiv.org/html/2509.09090v1#S3)把少量任务query候选与机器人当前pose经相机标定投影的patch邻域取并集，再以分散采样补足其余预算，使任务相关性与本体位置拥有不同提名接口。投影不是量化不变的物理真值，已选邻域也不保证包含遮挡目标或全部动作证据；pose时点、坐标/外参、深度有效性、出界及总预算冲突须显式核验，不能以保护命名略过。应在同一量化模型下分别比较selector、动作质量和完整执行费用，小topK稳定或局部模拟成功不授任意任务不变。投影、排序/采样、旋转量化、全部视觉与动作解码和闭环回归均计费；标定、细节、质量或deadline失配时，提高保留量或回完整视觉、保守精度与已验policy，由真实反馈及独立controller决定重观测、停止或接管，不让理论运算量或保护token批准安全与净加速。

<!-- source-family:SF-2025-ARXIV-2509-09090 -->

跨帧候选也可以不依赖depth恢复，而把历史全模型读出与当前早层观察合用：一条[受限VLA剪枝分支](https://arxiv.org/html/2509.05614v1#S4)保留前次action生成attention的全局候选，以当前图像和所选历史帧对应patch的变化补动态候选，再与当前前两decoder层分别提出的TopK取union；随后用排名与层统计组成代理分数，经跨层EMA更新，在指定层继续删选。历史attention不是当前新观测，当前局部候选也要先支付完整早层计算；相机移动、遮挡或指令变化会使旧对应与重要性失效，均值/标准差构造的confidence不是真实证据充分性。该分支还以policy输出的平移/旋转位移范数与垂直方向提议操作粒度，较细操作保留更多候选，但只有固定时间步时位移才可作速度代理，低速不等接触或风险；原文未闭合所用action属于前次、当前已完成预测还是chunk中某步，不能自行补成无滞后gate。初次无历史、frame选择、坐标与保留index/mask/KV、更新层/剪枝层及动作时点应共同绑定，原union括号、采样间隔和保留比例口径未闭，不照录精确recipe。这种self-speculative选择没有逐token验证恢复被删信息，不继承精确speculative decoding或无损动作分布保证。原v1的OpenVLA-OFT/LIBERO仿真有任务成功反退，gate恢复局部成功也增加时延；先完整预测再重剪重预测的观察实验不属于线上一次费用，模型输入到action的均值更不是传感—运动—反馈的完整deadline。历史/patch比较、两完整早层、attention读取/排序/EMA与gather、encoder/action head、校准和失败重观测全付费；历史或动作时点不清、细操作证据或净预算失配时，提高保留量、恢复完整视觉/原policy并缩短chunk重新观测，保留独立controller与停机，不让剪枝预算代理提交物理安全。

<!-- source-family:SF-2025-ARXIV-2509-05614 -->

没有可靠 depth prior 时，视觉压缩仍可保留 attention 排序，但不能把高权重直接当成动作所需证据：同一保留量下，移除高权重候选对某些任务有利，对另一些却有害。一条受限分支以相邻 Transformer 层的 token 排名一致性作 sensor，按目标轨迹样本校准其分布；低一致性时偏向高 attention，较高一致性时增加均匀或多样性采样。它改变的是压缩候选的选择比例，不证明“稳定关注必然错误”或真实任务语义。跨帧还可只在当前图像与 anchor 的相似度下降后重算 sensor，但视觉相似不能确认指令、接触状态或安全条件未变。<!-- source-family:SF-2026-ARXIV-2603-24941 -->

这个选择仍支付目标帧校准、跨层排名读取与诊断、相似度触发、采样和动作解码费用；较少 tokens 不自动成为完整 control deadline 的收益。[TIES 的有限 A800/模拟任务对照](https://arxiv.org/html/2603.24941v1)中，平均成功改善仍伴随 MoveNear、Pick 与部分 OpenVLA/LIBERO 相对完整 tokens 的退步，完整阈值和混合函数也未获实现核验。sensor、anchor、任务或预算失配时，保留固定 attention/多样性选择、完整视觉输入与重新观测，以未压缩 policy、闭环任务及独立 controller 验收，而不让排名相关性授予 grounding 或物理安全。

### 从语言推理到 One-step Meta-action

自动驾驶中，让模型先把场景解释清楚再给出航点，方便检查，但标注和逐词生成都要付费。若只需要告诉航点生成器“减速、向左”，可以把轨迹按时间切段，用速度、加速度、位移和航向变化给每段提取纵向与横向类别。段越大，输出越短，越容易丢掉先减速再加速的中间变化。[DriveMA](https://arxiv.org/html/2605.21273v1)默认用一组类别概括整个规划时域。这里的“一步”只指中间决策；模型先练习从驾驶输入预测类别，再在类别和原输入条件下生成一串航点。上线还需要独立控制器解释坐标、速度与安全约束，不能把一个类别直接当成方向盘命令。

能正确使用中间表示，和能从当前画面生成它，是两道题。`arXiv:2605.21273v1` §3.3、§4.4–4.5 的动作对齐与语言接口对照中，9B 模型在所测 Waymo 长尾验证子集上，给定正确中间结果时，结构化推理与单步类别的 5 秒终点误差分别为 2.29、2.38；让模型自己生成时则为 3.50、3.49。后两数接近，不据此判普遍优劣，尤其不能把前一种输入当部署条件。类别词表覆盖不了约束或动作不可信时，应保留显式多步计划、减速与人工接管。§5 不证明该接口足以覆盖开放道路。

<!-- source-family:SF-2026-ARXIV-2605-21273 -->

若用语言解释监控感知退化，还要区分离线配对信号与部署可得证据：同一场景的clean/受扰动两次预测可以比较解释是否改变，再与轨迹偏移联合切片；上线却通常没有那份clean参照，跨帧比较也同时改变场景，不能直接复用离线检测率。[有限驾驶压力测试](https://arxiv.org/html/2605.21446v1)中，严重退化下解释不变仍伴较大轨迹偏移，语言流畅或一致不等感知可靠；把解释输出上限从512token改为1的对照还改变计算budget，不能独占解释的因果作用。合成单帧/open-loop偏移不是碰撞率或闭环安全，拟议temporal/surrogate monitor仍需单独验证；采集、扰动、双路推理、参考保存和真实控制回归均付费。参照缺失、感知异常或时限不合时，保留原传感质量检测、重新观测、降速/停止与独立controller，不让一致的自述签发物理提交。<!-- source-family:SF-2026-ARXIV-2605-21446 -->

诊断meta-action失败时，训练端还可以固定视觉上下文，比较自由生成与真值meta-action预填的配对rollout：后者改善轨迹而前者仍差，只是定位高层选择错误的干预线索，不是部署时可得的自纠证据。教师借真值介入生成反事实推理/修正样本，错误前缀不作为模仿target，再混入不推理样本学习Think gate；该gate仍需在未介入的输入上独立评价。额外rollout、教师与标签均付费，教师看过真值不等可观测证据上的独立judge；强制推理与自适应分支的minADE/AvgADE取舍也不一致，不能把更多reasoning统一视为更好控制。期限紧、gate失配或收益不成立时，保留no-Think与直接meta-action基线，现实道路的commit和安全边界继续由controller负责。<!-- source-family:SF-2026-ARXIV-2512-24426 -->

### 时钟频率不变，能否提早完成接触？

控制频率固定，也不意味着每个 action chunk 内的动作进度只能匀速。直接预测每个时刻的动作命令，在目标静止或执行节奏不敏感时更简单；它也能生成非匀速动作，只是时间分配隐含在逐时刻命令中，难以单独训练和诊断。面对移动目标的短拦截窗口，policy 可以把“沿动作曲线走到哪里”与“固定控制时刻走到该曲线何处”分开表示：由当前观测共同生成进度索引的动作曲线和单调的执行时钟，再解码为同频率的命令。这把 chunk 内时间分配暴露为可训练的 proposal。代价是曲线与时钟有等价参数化，必须用示教约定锚定；学习到的时间非均匀性也不保证运动可行、任务级 deadline 或真实接触安全。该时钟在每次重规划时重置，不是持久的任务 phase；低层 controller 仍决定实际执行，简单任务保留直接生成定时动作的方案。现有证据仅在作者的四项真实操作及匹配的固定时钟输送带对照中支持联合表示，不能将其推成通用 VLA 架构。<!-- source-family:SF-2026-ARXIV-2609-23305 -->

执行节奏还可以先作为训练支持变化来处理：在 position-target 示教中随机重采样未来目标，让同一观察对应多种 tempo 的动作 chunk，再以真实交互奖励更新这份行为 prior。它不是把控制频率提高，也不是将快放轨迹直接认证为可执行；合成重采样忽略了动力学与几何，后续在线学习必须重新筛选和修正这些候选。<!-- source-family:SF-2025-ARXIV-2512-00062 -->

[SpeedAug 的有限模拟](https://arxiv.org/html/2512.00062v1#S3)支持这种多样初始化改善提速探索的局部取舍，同时显示过高加速范围会增加初期失败，普通RL本来也可能学会加速。成功率、仅成功轨迹的时间、环境步数与失败episode应分账，不能只按更短成功轨迹宣安全或无损。示教增强、扩散训练/采样、在线探索与controller回归均付费；真实交互无法安全隔离、节奏越出支持或成功率回归时，保原示教tempo、BC/固定速度与独立controller，不把模拟的采样效率当真机deadline证明。

### 查询什么时候会让控制器等停？

一次串行执行从传感到生效的用时应与截止时间比较；若阶段重叠，按实际依赖计算关键路径，排队也不能漏。串行时相加的是：

```text
T_sense + T_encode + T_policy + T_transfer
+ T_controller + T_actuator
```

异步化不能消除这笔工作，只能利用尚未执行的已获准动作覆盖它。若查询从整拍边界开始，旧 buffer 还剩 `B` 步、每步 `Δt`，本轮从采集新观察到候选准备好切换的耗时为 `T_query`，并预留调度与切换余量 `M`，无额外停顿至少要求 `T_query+M≤BΔt`，同时旧动作的有效期和安全条件仍成立。举例的教学数字是 `Δt=20ms`、`B=8`：可覆盖160ms；140ms查询再加30ms余量仍会超预算，即缺 10 ms。若采集时第一拍只剩 5 ms，另有七个完整时槽，则可覆盖的时间只有 145 ms。若中途收到滑落反馈使后续指令全部失效，余量立即归零。没有有效余量或可信backup时，等待、停止或同步重规划比继续消费旧意图更明确。

平均 latency 不够。必须报告 tail、jitter 和 stale-action rate。异步 pipeline 可以让模型计算与动作执行重叠：

```text
execute chunk k while producing chunk k+1
```

它隐藏 stall，也引入并发状态：模型依据哪个 observation 生成下一 chunk？当前 chunk 执行多少时允许替换？部分 action 已执行后如何 reconcile？这类问题应使用 sequence、lease、deadline 和 cancellation，而不是只靠 queue。

如果候选生成很慢，能否把选择留到尽量靠近切换的时刻？[PACT-VLA 的式 (5)、(6)](https://arxiv.org/html/2610.28019v1)先依推理开始时的观测生成一池动作块，把它们固定下来。计划切换前一拍读最新完整观测，用冻结的策略重新打分。新观测只能改变选中哪一整块，不能添加池里没有的轨迹，也不在执行中来回切换。

评分时另抽一份独立于生成过程的验证噪声 `ε`，所有候选和验证时刻共用。这里论文的时钟 `τ` 从动作走向噪声，与第 24 章介绍直线插值时的方向相反。给定候选 `A`，在 `xτ=(1−τ)A+τε` 上，它隐含的方向就是 `ε−A`。让策略在同一位置、同一时刻，依据新观测和原指令预测速度。把预测与这个方向的差平方，按指定动作维、位置权重和时刻汇总，选总残差最小的候选。共用验证噪声让比较少一个变化来源，也让同一候选的多个验证点落在同一条插值线上。分数衡量与当前策略的一致性，不是任务成功率或安全概率。

新观测的前缀编码可与候选生成的尾段重叠，但评分必须等两边都完成。假设下一拍在 20 ms 后，候选还需 13 ms，新前缀需 9 ms，两者充分并行，打分还需 8 ms。忽略其他开销，最早也要 `max(13,9)+8=21 ms`，仍错过一拍。只有评分赶上原切换时刻才不增加离散控制延迟；即使赶上，GPU 时间与显存仍要另计。候选数、硬件或采集抖动变化后需重验，受测硬件的两拍预算不能通用。没有更新观测时受测结果还可退步；相同协议下的独立运行也不同于固定同一候选池比较。超时、池中缺合适动作或质量不合时，保留原异步或同步策略、缩短动作块并重观测，由控制器重新决定切换。<!-- source-family:SF-2026-ARXIV-2610-28019 -->

候选选择也可以分成两个代理门，而不只按同一条件的likelihood或最新观测打分：从原观察与删去目标区域的扰动观察各采一池动作，先用与两池的局部距离提出条件敏感的候选，再在保留池中按更长预测chunk的三阶差选择较平滑者，只执行较短前缀。[受限noise-selection分支](https://arxiv.org/html/2606.14084v1#S4)里的扰动池不是实测failure分布，距离差也不等密度比排序，平滑更不认证真实可行或任务成功；弱随机占优不能给出任意N下的无损或失败指数消失保证。应分别保存原/扰动条件、检测mask、候选noise、距离尺度和预测/执行horizon，并独立验grounding、任务与控制结果，不把两proxy互相担保。双池完整采样、检测追踪、长chunk评分与调参都付费，training-free不等低于原policy延迟。目标未可靠定位、池无合适动作或deadline不成立时，保原生成路径、短chunk重观测与独立controller/停机，不由较低jerk和局部均分批准物理执行。
<!-- source-family:SF-2026-ARXIV-2606-14084 -->

#### 接好上一段，怎样避免忽略新观察？

执行状态对齐仍不保证策略及时响应新观测：把 clean committed prefix 作为条件时，生成器可能学会延续或复制它，而弱用当前视觉。一个训练分支用 RoPE offset 区分 prefix 与 noisy actions，并让只有近端 noisy 位置能直接读取 prefix，其后只在限制的窗口内读动作；训练的延迟跨度覆盖部署推理窗，不能只在服务端接好 queue。[Xiaomi-Robotics-0 的受限对照](https://arxiv.org/html/2602.12684v1)支持一致性与 reactivity 分别验收，但直接 mask 不排除所有间接复制，offset/mask/训练又共同改变，不能授单组件因果或异步必胜。Prefix 长度、观测时钟和真实延迟须绑定，均值推理时间不签 deadline；额外训练、编码与重采费用照计。响应退步、prefix 身份失配或 deadline 不成立时，刷新观测并回退同步完整 chunk、较短 chunk 或已验收 controller，而不以接续平滑代替控制安全。 <!-- source-family:SF-2026-ARXIV-2602-12684 -->

即使prefix/lease身份正确，新旧chunk在command曲线上也可能不连续。可先将chunk拟合成连续曲线，按运动方向一致性选择局部时间对齐，再用端点/中点的位置、速度和加速度条件接合；C2描述这条proposal曲线的接合平滑性，不给速度/加速度硬限、真实tracking或接触安全保证。方向一致性也不是观测时间真值，clock synchronization、controller bandwidth与观测陈旧仍须独立处理。VLA-RAIL的有限G1/RTX4080Laptop实验只支持该接合分支，20试次与表口径冲突不授精确跨model成功差或噪声内因，平均成功试次时间也不等端到端尾延迟；曲线失配、动力学不可行或预算不足时，刷新观测并保留同步完整chunk、已验controller或人工接管。<!-- source-family:SF-2026-ARXIV-2512-24673 -->

若确实要让新旧提案衔接，还可以在每个去噪步拉向上一轮**尚未执行**的参考动作，而不是只在初始化时覆盖一次。按[原生接续的式 (9)–(12)](https://arxiv.org/html/2602.12978v1)，取一个坐标，记参考为 `A`，拉回比例为 `w`，步长为 `h`。当前样本 `X` 先变成 `Y=(1−w)X+wA`，再作 Euler 更新 `X下一步=Y+h f(Y,t)`。把它代进下一轮拉回，得到：

```text
Y下一步 − Y = (1−w) h f(Y,t) + w(A−Y)
```

因此每单位求解时间的拉回系数是 `w/h`。固定 `w` 又把步长减半，拉回系数就翻倍；这不是在更精细地积分同一个固定速度场。取 `w=1`，拉回后的坐标每次都等于参考，从这个坐标的变化也不能反推出唯一的网络速度。训练须用相同的拉回强度、步长和动作–噪声混合路径定义速度目标，不能把同一步长下的 Euler 表示当成固定强度下的通用连续极限。

训练用真实动作，部署用上一轮提案，因此参考误差与求解步数改变时要重验。已经提交的命令前缀是既成条件，不能与这份可改写的参考混同。真实任务对照只支持所测步幅、权重渐变与延迟条件，命令平滑不证明真实跟踪或接触安全。训练、重采和控制器成本照计；参考失配、响应或时限退步时，刷新观测，回退同步完整块、更短步幅或已验收的控制器。 <!-- source-family:SF-2026-ARXIV-2602-12978 -->

已提交prefix不应重算，未提交suffix却可以采用与策略训练匹配的补全机制。原生随机mask训练的离散policy可以把已解码prefix作为条件，仅补全suffix；近端必须执行的若干位置解完即可提前结束本轮，其余未解码proposal状态可以进入下一轮，但不能把未解码、已解码未提交与controller已执行三种状态混为一体。

这种分支以mask训练和proposal管理换取控制等待，并非所有flow policy都能直接照用；连续噪声条件化仍可能需要额外梯度/VJP纠正，原路径继续成立。受限两任务试验中backbone相同却训练头、loss和学习率不同，不能唯一归因于解码机制；confidence选择可能耗尽迭代预算，超时或prefix身份失配时回退同步完整chunk，有限成功率不证明物理安全。 [原文必要机制与限制](https://arxiv.org/html/2604.25050v1)。
<!-- source-family:SF-2026-ARXIV-2604-25050 -->

### 可执行评测先暴露控制缺口，低延迟生成再缩短缺口

只看 video QA 或离线动作误差，容易复现，却看不到距离、时序、材质和动力学造成的失败。一个例子是“接住掉落物”：说该接、手确实朝目标伸、最后接住是三种证据。[ReactHuman](https://arxiv.org/html/2609.10895v1)冻结带时刻的观测，暂停模拟，要求模型给出意图、置信度、行走命令与手部关键帧，再恢复模拟让独立控制器执行。意图对照用关键词，动作类别由命令规则判，终点距离则要有可定义的撞击点；这些评分不等于实际接住的次数。规则、违约和各项分母应由评测方持有，模型只提议动作。

`arXiv:2609.10895v1` 的 306 个仿真主场景乘 7 个模型，扣除 4 次接口错误，得到 2,138 次决策。暂停模拟隔离了推理耗时，不能用这组结果判断哪个模型能赶上真实物体下落，更不能把结果归因于动作头延迟。场景构造、标注、模拟保真度和评分器偏差都要另查，实机仍须在时钟不停的条件下重验。

实机泛化还可以从同一基础任务构造变体，按它实际改变的视觉输入、指令和所需动作分别记录。[STAR-Gen v1 §IV、§VI](https://arxiv.org/html/2503.01238v1#S4)中，改写指令可以只改变语义输入，移动物体即使指令不变，也会同时改变图像和所需动作。论文已有有限组合试验；部署需要的组合应单独验，不能从单轴得分外推或据此认定三轴独立。记录扰动、试验分母和重试条件，计入真机重置和评估成本；扰动不可控或结果不稳时，仍保留原任务的独立闭环验收，不把平均成功率当安全证明。<!-- source-family:SF-2025-ARXIV-2503-01238 -->

可执行性还可以作为课程训练信号，而不只在训练后判分：先用任务目标得分鼓励语义可用的proposal，再逐步把这一项乘上本体可行性权重，让模拟器的运动学、可达与环境条件影响优化方向。[一条受限训练分支](https://arxiv.org/html/2509.09332v1#S3.SS3)采用任务分乘以从宽松到严格的可行性系数，并另加格式奖励后作组内归一；即使最后不可行方案的任务项为零，格式项和相对优势仍不等硬可行集合，部署不能把奖励当shield。应分别保存任务标签、模拟可行性oracle及robot/scene版本，再由独立consumer检查真实执行；离线要求最优点与下游只需任一可行解的人口不可混算，高层点位改善也可能被低层抓取瓶颈截断。CoT/标注、组采样、模拟器、标定与训练、规划控制和真实闭环回归全计费，少量真机样例不授跨本体安全。Oracle、坐标、低层支持或预算失配时，保留原语义训练、显式可行性检查与已验controller，短步重观测、停止或交人工，而不让模型解释中的“可达”替代物理提交验收。
<!-- source-family:SF-2025-ARXIV-2509-09332 -->

离线 action label 或固定场景中的普通闭环成功率还可能避开真正的物理风险：指令不变、初始场景看似可行，危险因子却恰好落在策略正常轨迹将发生交互的位置。一条受限的风险场景构造路径先从良性运行定位关键交互区域，再放置单个任务可行的物体或扰动因子，并沿轨迹特征放大，使测试分别记录即时接触违约、随执行累积的越界和动作顺序破坏。场景生成器只提出风险配置，独立 evaluator 持有预定义的 violation predicate 与分母，VLA 提出动作，低层 controller 仍负责实际执行和阻断；最终任务成功不能抹掉中途违约。<!-- source-family:SF-2026-ARXIV-2604-22591 -->

这不是把对抗场景自动升级为真实部署风险率。轨迹定位、场景生成、仿真/实机复查及 guard 训练均有成本；单因子配置、固定指令和强基线也可能漏掉多因子接触与新任务失败。RedVLA 的证据限六个 VLA、两项 Franka 任务各十次试验及预定义风险对象/谓词，所测 guard 还依赖合成数据，不能当生产安全保证。任务或场景不满足这些条件时，应保留普通离线标签和自然场景闭环评价，并由保守 controller、人类接管与独立 safety envelope 处理未覆盖风险。<!-- source-family:SF-2026-ARXIV-2604-22591 -->

场景提案还可以针对当前policy的具体诊断，而不只放大已见风险位置：把概念响应及可用mask的grounding差额、随机前向分歧与控制差分组织成descriptor和时间窗，再交critic提出场景计划，经编译与模拟检查可执行性、可行性及是否保留原诊断条件，失败则修复或拒绝。[受限诊断条件分支](https://arxiv.org/html/2606.17482v1#S4)中的salience与entropy只提出检查方向，不是真实原因或校准风险；低salience也会失败，mask扰动亦可能改变内容支持。生成器、policy版本、诊断窗和回放fidelity须共同保存，不能用流畅critique替场景验收。统一聚合测试池避免各法只测自生场景，却未补足独立holdout、全生成/训练预算与重复不确定性；因此不独占诊断机制收益或认证真实驾驶安全。全部随机前向、场景候选/修复/拒绝、回训与独立闭环检查均付费；诊断、模拟或迁移不合时，保留自然场景、固定风险配置与可信controller，不让生成难度或较高回训分数代签真实风险率。<!-- source-family:SF-2026-ARXIV-2606-17482 -->

#### 少做去噪，怎样保留不同的动作选择？

若实测瓶颈确实是动作头反复去噪，可以把一部分搜索改在训练时做。假设绕开障碍可向左或向右走，横向位移分别为 −1、+1。等概率示范下，单一确定输出的平均平方误差在 0 最小，偏偏可能直撞障碍。若一次生成 −0.8 和 +0.7，把 −1 只配给前者，+1 只配给后者，两条候选就不必都向 0 靠。[条件 IMLE](https://arxiv.org/html/2609.10915v1)在冻结视觉语言主干后，为同一观察抽多份噪声，按整段动作离示范的平方距离分配更新。部署时没有示范可供挑选，用一次生成得到提案。训练候选若始终漏掉一条路线，最近邻分配也不保证覆盖它。

`arXiv:2609.10915v1` 表 I、III 把两种加速分得很清楚：L40S 上每秒前向 15 次变为 55 次，约 3.67 倍；再把每次开放执行长度从 10 改成 30，动作吞吐之比才是 `(55×30)/(15×10)=11`。后者重看环境之前会多执行二十步；表 II 中同一单步模型的 LIBERO 平均成功率从 98.0% 降至 97.1%。不能把这一倍率解释为更快的反馈，更不能外推到其他设备或开放环境。作者的 L40S/A6000、LIBERO 与有限 Franka 设置还须分别看待。接触敏感、候选不足或环境超出支持时，保留短执行段、迭代生成与已验证的低层控制器；逐步提交和中断权限不随吞吐转移。

<!-- source-family:SF-2026-ARXIV-2609-10895 -->
<!-- source-family:SF-2026-ARXIV-2609-10915 -->

### 从视觉 Action Chunk 到快慢分层的 Contact Feedback Loop

Action chunk 通过一次生成多步动作摊薄 VLA 推理成本，在 free-space motion 可由视觉预测、且重规划周期短于环境变化时很合理。进入接触操作后，force 会在一个 chunk 内快速变化；继续执行缓存动作会让原本正确的计划因新接触状态而过期。

力传感器刚读到一个峰值：书还在插入，还是已经触底、应该释放？同一帧受力可能相似，前几拍的变化却不同。[一条力反馈分支](https://arxiv.org/html/2607.14236v1)在一个块内缓存慢速视觉语言前缀，保留原动作流，另加能读近期六维力历史的反应流。力的可见性按延迟对齐，反复求值只应改变尚未提交的提案。若 38 ms 采到的力在 43 ms 才抵达，训练也不能让 40 ms 的动作偷看它。

直接把全块注意力换成只读过去会改变原策略。这里复制原动作专家，令反应流的第 `i` 项读自己从开头到 `i` 的表示，再从原动作流读 `i` 之后的候选；后者是已生成的计划，不是未来测量。初始时两路权重和相应位置对齐，且力交叉注意力的输出投影为零，拼出的上下文才与原接口对应。训练后这种等价不再保证，更没有自动产生修正幅度的硬上限。实机插书中，单帧力分支在触底后仍可能向下推；仅用离线数据的分支也会失败。在线人工纠正要连同当时可见的观察与力、原提案、接管动作分别记录。

快更新要付力传感器标定、时间对齐、双份状态和重复动作推理的代价；瞬时尖峰也会误导更新。非接触、可预测的自由运动仍可只用视觉动作块。修正幅度、是否放行以及何时中断由低层控制与独立安全检查决定，必要时人工接管。

Commanded closure 到终点，还不等物体已获得支持。一条[受限执行监督分支](https://arxiv.org/html/2610.04391v1)只在该时点检查设备 motor-effort proxy，再暂停 body-reference 的推进、保持 stabilization，按 finger 提议修正；accept 保留 override，reject 释放 override 而不等主动张手。恢复时以 fresh observation 生成新 chunk并丢弃旧排队 chunk，rearm 还要求实际与命令均 reopen，避免把一次确认重复消费。75配对 blocks 支持相对原 policy／无条件 close-to-stall 的局部收益，另一100-block消融中 full 与无条件的成功差不显著，选择性 gate 主要减少干预，不能独占全部提升。Effort 不是标定力，三support不保稳定，soft物体漏检、retention误拒及VLM迟到默认nominal均限制安全解释。传感标定、监督调用、暂停与重新推理均计费；支持或上下文不足时保留经验证的低层controller／停机或人工接管，并在fresh observation下重新规划，不把命令完成、proxy或监督建议当物理安全授权。<!-- source-family:SF-2026-ARXIV-2610-04391 -->

反应式力反馈之外，接触状态也可以先成为预测表示的训练目标，而不只在动作头末端追加一个传感器通道。一个受限分支把相机与光学触觉图编码到共同视频 latent，先训练未来多视角与触觉变化，再让动作 expert 消费这份条件；动作训练还同时预测由无接触参考图到当前触觉图的光流均值与散度构成的 deformation proxy。这个辅助目标与动作、proprioception 一起去噪，提供接触相关监督，却不是标定物理力或执行器的力命令；参考帧、传感器、时间与目标坐标须随训练和部署绑定。<!-- source-family:SF-2026-ARXIV-2603-23481 -->

预测触觉与 reactive correction 可以共存，不能把局部成功归结为一种普遍必要架构。原实现说明动作阶段冻结视频 backbone，因而不能由辅助 loss 自授其内部梯度已重新平衡；动作坐标的正文与训练说明也未闭合，不照抄为控制配方。有限任务中的少量与连续试验、不同基线预算和定性未来画面不认证 calibrated dynamics 或易碎物体安全，采集与执行频率也不等于完整感知决策 deadline。参考帧/flow 制备、传感器对齐、双阶段训练、条件读取与动作去噪均计费；接触预测、标定、坐标或刷新预算失配时，保留真实新触觉、原视觉 action chunk、reactive loop、已验证低层 controller 与停机/人类接管，由独立安全层决定提交。

未来接触也可以被明确声明为低层跟踪目标，而不只作为辅助预测：高层联合提出末端位姿、夹爪宽度和期望接触面积/方向/中心，低层结合真实触觉与全身状态，尽量同时跟踪运动和接触目标。这给接口增加了“希望怎样接触”，却不能把desired target当作已观测接触或标定力真值。[受限层级控制对照](https://arxiv.org/html/2604.27224v1#S3)把触觉输入、目标预测与低层消费分开比较，部分任务增益接近零，有限真实rollout也不证明任意易碎对象无损。目标/传感器坐标、归一规则、时间与controller版本须绑定；示教、仿真训练、传感器和多频控制都付费，内部更新频率不是完整动作deadline。接触或目标失准、可达性不足时保留新观测、原位置跟踪与经验证的低层控制/停机接管，不让高层触觉提案自行批准物理effect。<!-- source-family:SF-2026-ARXIV-2604-27224 -->

接触反馈能够修正夹持力，但仍需要一个接触前的初始提案；过小会要求随后补偿，过大则可能在补偿前损伤对象。一个受限分支用当前腕部 RGB、夹爪几何与材质生成描述，检索同 embodiment 的少量真实夹持经验，再让 VLM 据图像、描述与所测 force 提议 scalar 初始值，低层 force/slip controller 继续拥有执行与修正权。[Exp-Force 的有限对照](https://arxiv.org/html/2603.08668v1)中的经验标签来自特定垂直 lift、重复试验与量化，不是连续全局 minimum 或 fragility-safe 上界；单 RGB 不能识别不透明瓶的内部质量，语义邻近也不证明物理等价。规则定义的 Appropriate 增加仍伴随欠力上升，已可推断而未重做的试验与多数重试不能当全独立样本；启用 slip correction 后的有限成功不让初始提案自授安全。采集探测与 teleop、描述/embedding、检索与 VLM 推断、低层反馈和独立闭环回归均计费，大模型 overhead 也未获得实时保证。对象、夹爪或标定失配时，保留经验证的保守力界、力控制器、新触觉观测和人类接管，不由较低离线误差批准物理 effect。<!-- source-family:SF-2026-ARXIV-2603-08668 -->

图像给出的物理提案还可只初始化一组可被测量推翻的law/lock假设，而不直接变成夹持或推动命令：在已声明的线性参数feature库内保留非零先验，再以测得的force与运动响应更新各结构的posterior与evidence。一条[受限识别分支](https://arxiv.org/html/2610.33705v1#S5)额外保留“有未声明part或motion解锁”的假说；若这些未知motion始终没被移动，触觉下它与jammed可具有相同likelihood，更多重复拉动也不能凭空排除未知解锁器。先验floor保的是候选支持，不保证库中已经含真实物理。

可辨识性还限制怎样试：只沿一个方向运动时，常载与Coulomb friction可能对应共线列，较好拟合不证明已分别恢复两者；例如简化为读数 = 常载 + 摩擦幅值 × 速度符号，正向始终读 6，可能是 5+1，也可能是 4+2。若条件不变且允许安全反向，读到 2 便多出方程“常载−摩擦幅值=2”，两式联立才得到常载 4、摩擦幅值 2。只有在该模型和测量约定下反向试验才这样增加独立信息，不能为了辨参数越过controller与接触边界。另看是否值得须绑定发现概率、后续成功支持、调用费与剩余任务时间，论文的一阶模型不等任意场景最优采证；未见到新东西也不证明没有解锁器。VLM、depth/触觉标定、全部实验动作与失败/重置、模型比较及真实闭环验收全付费；library、观察或可安全实验的支持不足时保Unknown、重新观察/人工接管与原可信力控，不由闭式posterior、有限仿真success或no-simulator-state标签批准真实隐藏物理已识别与自主安全执行。<!-- source-family:SF-2026-ARXIV-2610-33705 -->

#### 腕部、手指与接触坐标各控制什么？

低层手部技能还可以同时辅助示教采集与部署执行，但这两种角色必须分账：采集时人控制 arm、技能辅助 hand，记录应保留人/技能各自生成动作的 provenance；部署时由 VLA 提议触发技能，以其输出替换 hand 子向量而让 arm 继续由 VLA 提议，不把采集辅助等同于运行接管或安全提交权。[MoDE-VLA/IMCopilot 的受限对照](https://arxiv.org/html/2603.08122v1)还把当前 force/tactile 注入动作预测作 refinement；共享 attention 已混合信息，分开的 arm/hand 输出头不证明语义隔离，residual 形式也不保证无接触时自动归零或旧能力保持。单帧重复到 chunk slots 不是未来观测，trigger、handoff、stop/reset 和低层 controller 仍需独立验收。四任务局部 SR/PCR 与技能旋转成功是不同人口，没有完整组件 factorial 或旧任务回归，不授通用无损；示教、技能 PPO/teacher 蒸馏、VLA 训练、传感器对齐与实时双路控制均计费。技能或 sensor 失配时保留原视觉 policy、可信 teleop、重观察与已验证 controller，不由触发分数批准物理安全。<!-- source-family:SF-2026-ARXIV-2603-08122 -->

接触 regime 改变时，固定 tool frame 的 pose/stiffness 接口还可能混淆应由 motion 或 force 控制的轴。一个 local policy 分支把 interaction-frame rotation、force/position selection mask、desired wrench 与 action chunk 一起提议，再交给 hybrid controller；由局部力学 history 与视觉上下文推 frame，不让这份 proposal 取得物理执行权。Regime 的语义 classifier 不是几何真值，EEF 原点也不是已识别 contact point；局部 conservative/invariant 假设排除 plastic/fracture，退化或相同 power pattern 的恢复仍可能 ill-posed。局部腕图与旧 global context 仍参与，不是 force-only；异步/DTW 和 50Hz resample 不认证最坏 deadline，45N 任务 proxy 也不是安全阈值。Sensor/坐标标定、regime 判别、双策略与对齐费用须结算，部分新对象退步、wrench-only 更差；free-space 可保留 pose chunk，接触越界或接口失配则回退已验证低层控制、停机/接管。<!-- source-family:SF-2026-ARXIV-2602-22088 -->

设夹爪的局部正 x 轴经旋转后指向桌面正 y。沿局部 x 加 1 mm，落到桌面就是沿 y 加 1 mm；若先把同一组数当作桌面增量，则移向 x。两者长度相同，纠偏方向却相差 90°。

同一pose命令由不同clock的提案合成时，还要先固定各自frame和组合顺序，再讨论谁刷新。[一条受限组合分支](https://arxiv.org/html/2606.26423v1)把latched语义task anchor、相对该task frame的nominal轨迹、latest触觉local残差按 $T_{anchor}T_{nominal}\Delta T_{tactile}$ 右乘成命令；右乘残差不与更换anchor或nominal交换，force仍由独立低层impedance/admittance消费，不是另一个pose因子。LLM仅选事先校准的profile ID，不生成gain或force阈值；anchor重观测/失效、轨迹与触觉的时间身份、残差轴/界及controller版本须共同验收。有限八任务各15trial、未匹配触觉/force的外部基线和整支reactive消融不能唯一归因composer；profile仍出现越envelope与丢patch失败，不授硬安全或任意对象零工程。语义/视频候选与3D tracking、人工标定、25Hz触觉、低层controller/reobserve及独立闭环回归均付费，25Hz不是全链deadline；坐标、失感或接触失配时，保原受控执行、较窄profile、新观察与停机接管。
<!-- source-family:SF-2026-ARXIV-2606-26423 -->

接触示教还可以把腕部外部 wrench 与手指内部 grasp force 分成两种控制目标，而不只给视觉轨迹补一条 force 输入。一个分支在手持示教与 robot fingers 保留同类力传感器，先标定 capacitance→wrench 并变换到 tool frame；慢 learned policy 输出 reference/virtual pose、stiffness 与 grasp force/width，快 wrist admittance loop 使用组合外力，另一个 grasp loop 控制夹持力。stiffness 和 virtual targets 由示教后处理得到，runtime 重构后交给 model-based controllers。这是目标和反馈环的接口分工，不同于前述由 learned expert 修正 action chunk 的支路，也不让 policy 拥有物理执行或安全认证权。<!-- source-family:SF-2026-ARXIV-2601-09988 -->

双环增加原位标定、坐标/时间同步、数据后处理与多速率状态；UMI-FT 的受限 UR5e/WSG50 实验中，柔性 zucchini 让额外腕部 compliance 收益变小，多 scene 对照又同时改变示教数据，不能全归因力反馈。bulb 任务人为把弹簧负载从 30N 降到 15N，所设 force thresholds 不是物理安全证书；sensor 拉力损坏、USB tether 和未披露的 policy latency 仍限制复用。腕部 500Hz、夹爪 30Hz 也不等于完整感知决策链同频。标定漂移、接触超界或数据/控制接口不匹配时，保留停机、人类接管与已验证低层控制；视觉足够的 free-space 任务仍可用较简单的 pose policy。[必要接口与反侧](https://arxiv.org/html/2601.09988v1)见 III–VI。

接触执行也可以保持阻尼幅度，改由reference pose与virtual target共同提议当前速度方向，而不把生成的pose直接当必须到达的位置。一条[受限仿真示教分支](https://arxiv.org/html/2510.02738v1)用单次模拟示教的自由段形变与接触力virtual target生成更多真实模拟轨迹，再以点云、末端pose和force训练flow policy，输出reference/virtualpose及方向混合增益；低层把参考切向与当前末端指向virtual target的方向归一混合，交给原阻尼controller。混合增益来自模拟force的硬件相关映射，不是标定刚度或真实接触证书；此处物理速度场也不是flow采样时间上的运输场。坐标/force归一、向量相消与端点、控制周期和controller版本须共同验收，状态相关方向更改并不继承原passivity。有限Franka两任务允许多次恢复，双臂部分设置中增加force无额外收益，成功trial接触时段的较低平均注入能量也不授所有轨迹无损。模拟资产/特权状态、人类示教与失败生成、点云/force标定、policy训练/多步求解和独立闭环安全回归全部付费；接触支持、方向或时限失配时，保留真实新观察、原pose/已验力控与停止接管，不由单示教、零真实示教或controller名称批准物理提交。<!-- source-family:SF-2025-ARXIV-2510-02738 -->

人手到机器手的几何目标还可以先相对各自掌骨定义，而不直接缩放绝对手掌姿态：以fingertip到自身MCP等关系组成15个相对向量，按距离/接近阈值调整权重，再经平滑、joint limits和驱动耦合Jacobian拟合robot joints。[ByteDexter的受限分支](https://arxiv.org/html/2507.03227v1#S3)保留人类连续控制，只生产更可比较的示教/遥操动作目标，不是已经训练好的自主policy；碰撞惩罚也不是完整safety envelope。坐标/尺度、向量对应、耦合Jacobian、阈值与丢跟踪时的hold规则须共同保存，遮挡保末command仍可能过期。五次pinch及单人控物体任务只支持局部映射，Manus120Hz、Quest50Hz与arm1kHz不能拼成端到端周期。标定、tracking/优化、人工负担和独立接触/动作回归均付费；映射、遮挡或接触边界失配时，保可信retarget/人工停机重置和已验controller，不由相对向量或更灵巧硬件批准任意跨手泛化与自主安全。
<!-- source-family:SF-2025-ARXIV-2507-03227 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-25575:start -->
如果人和机器各自擅长的不是同一段动作，就不必每拍都把两条命令加权平均。[一种穿戴手](https://arxiv.org/html/2606.25575v1)把自主权分给不同阶段：搜索时人移动手臂，策略观察；已知工具进入范围，策略控制手指抓握，人仍可移动手臂。策略判定已抓住后，系统收紧、选定操作手指并发声提示。此后机器维持抓握，人决定位置，用点头切换工具的启停。**允许抓住，不等于允许启动工具**；提示音报告的是策略判定，也不是独立的接触验证。

任何阶段都可摇头要求张手，覆盖策略输出并返回搜索。手完全张开后策略又能自主动作，因此这次否决既不是持续锁停，也不能撤销此前已喷出的液体。工程上若要求接管后不得自动重启，就需要另设保持禁止与显式恢复条件；手势漏检、阶段不明或松手本身有风险时，应有独立的受控停止或人工处理路径。44 人、五种已知工具的短时实验中，随练习完成时间缩短，成功率的轮间变化却未达显著；这不能分离出阶段分权相对连续混合的净收益，也不能证明手势可靠或所有本体都能安全交还。任务难以分段而连续人工控制已经可行时，仍可保留原接口。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-25575:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-15157:start -->
高 DoF 人工接管还存在 hand pose 与 policy command 的 identity mismatch：若把操作者绝对姿态直接替换当前命令，接管瞬间
会产生 gesture jump。relative hand retargeting 与 arm residual shared control 可以只提出连续 correction，让低层 controller
与 safety owner 保留动作提交权。它以 retarget calibration、tracking latency/contact drift 和人类负担换平滑接管；姿态不连续、
跟踪丢失或 safety margin 不足时，应回退 full takeover、stop/reinitialize，而不是继续混合两个失配坐标系。exact-v1 只支持
作者系统和实验，不证明所有机器人可安全复用同一映射。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-15157:end -->

### Streaming VLA 的基本身份是 Sensor / Action Pair

在同一张 C7 图像上改“拿起”为“放下”，图像本身仍有效，但按旧指令融合过的特征已不能当作新任务的历史。[一种流式模型](https://arxiv.org/html/2608.26067v1#S3)让每帧观察与指令组成一对，对内双向注意，对间只能读取过去。新帧只需追加新的图文表示，代价是历史不断占用缓存。训练时改变帧间隔、随机遮住最早若干帧，让模型见到不规则采样和短历史；这没有验证任意丢帧和切换指令都不会出错。
<!-- source-family: arxiv:2608.26067v1; semantic-body-binding: streaming-vla-sensor-action-pair -->

<!-- semantic-body-binding:SF-2026-ARXIV-2607-14695:start -->
执行日志还需要另一种配对：哪份传感器状态、指令和采集时刻产生了这次动作，动作何时到达、何时真正生效？这不是上面模型内部的图文配对。同步的“停下、思考、行动”容易重放；[改成异步流](https://arxiv.org/html/2607.14695v1)可以隐藏等待，但若 38 ms 已收到滑落观测并取消闭爪，39 ms 才送到的旧计划不能因到达较晚就覆盖取消。给观测、缓冲区和计划标明代次与有效期，丢帧和重采样不能重写采集时刻。新提案不足以接手时，缩短执行段，重观测或回到同步控制。
<!-- semantic-body-binding:SF-2026-ARXIV-2607-14695:end -->

### Streaming VLA 必须版本化 Observation、Buffer 与 Control Deadline

VLA Serving 还有一类比跨 GPU stage disaggregation 更短的时间尺度：VLM 与 action-diffusion stage 都只有毫秒级，跨设备传输和独立队列可能比隔离收益更贵。此时可以让两个 stage 驻留同一 GPU 的不同 stream，并限制较长 VLM stage 可占用的 SM，使 deadline 更紧的 action stage 能在同一设备上推进。例如[同卡双流的一种实现](https://arxiv.org/html/2609.12075v1)在第 k 轮同时处理新批次的视觉语言编码与上一批次的动作扩散；每轮开始时按两个批量查得 SM 配额，等两边都完成才推进。它避免了在图执行中途抢占再重跑，却使较慢一侧决定这一轮的长度。多模型调度器再按 remaining SLO 排序，请求批处理与多模型 placement 共同受每张卡的负载上限约束。

这条分支用 stream/SM partition、profile 校准和更复杂的 admission 换更低的 stage handoff，却扩大了同卡干扰与错误资源画像的风险。固定单模型流水线在机器人少、负载稳定时更容易验证；跨 GPU 分离在模型放不下或阶段足够长时仍合理。现有证据只覆盖作者多模型、四张 RTX 6000 Pro 与 98% SLO attainment 的 edge-server 设置，不能把平均可服务机器人数量外推到其他 action frequency、网络、模型或物理安全保证。<!-- source-family:SF-2026-ARXIV-2609-12075 -->

### Diffusion VLA 的 Speculation 必须由主控制模型验证

连续接近静止的杯子时，两次重规划可能给出相似轨迹；每次跑完整去噪最直接，但有时赶不上截止。[一种草稿路径](https://arxiv.org/html/2605.13778v1#S3)仍编码当前图像，跳过完整的视觉语言预填，由小模型起草动作块。验证时主模型动作专家读的是**最近一次完整路径的视觉 KV** 和最新本体状态。它在噪声和草稿之间选几个时刻并行估计速度，各自沿剩余时间外推终点，再逐个位置比较与草稿的连续位置、旋转距离。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13778 -->

例如两次验证分别从第三步和第二步起越过阈值，最长共同合格前缀只有第一步；即使第四步又对上，也不跳过中间的缺口。若第一步就不合格，或任一验证分支在块内出现夹爪开闭切换，则放弃快路径，重算完整上下文。后一个条件单独处理离散动作，不能拿位置差小来豁免闭爪。

<!-- semantic-body-binding:SF-REALTIME-VLA-FLASH-SPECULATIVE-INFERENCE-FRAMEWORK-FOR-DIFFUSION-BASED-V:start -->
验证通过只允许把这一段送去控制器复查，不等于文本投机解码意义上的分布精确，也不证明陈旧视觉仍可信。记录草稿与主模型版本、两份观测、容差、已执行前缀与截止；双份状态、校准、误接受、回退抖动会吃掉少跑完整推理的收益。接触突变或不允许近似时，保留完整推理；若验证超时，重算也要重新取得可用时槽，低层控制器有权停止。
<!-- semantic-body-binding:SF-REALTIME-VLA-FLASH-SPECULATIVE-INFERENCE-FRAMEWORK-FOR-DIFFUSION-BASED-V:end -->

### 前缀能复用，动作何时能先交付？

换个目标：不接受近似草稿，还能否让视觉编码、去噪和旧动作执行交叠？在静态环境或控制频率较低时，按观察、完整去噪、执行的顺序串行做最容易重放。要减少等待，先看每一步计算依赖的状态有没有变。

一种 streaming 分解把 context 划成三类不同生命周期的状态：固定 instruction prefix、按 FIFO 更新的 observation history，以及每个 denoising cycle 重置的 dynamic flow suffix。Vision producer 写入带 frontier 的 ring buffer，policy consumer 只读取已经 publish 的 observation version；future-state predictor 只能补偿短时延迟，不能把预测升级为 authoritative environment state。新的 action chunk 必须绑定 observation revision、buffer frontier、policy revision、deadline 与 cancellation token，过期或 prediction error 超界时回退到同步重算、缩短 chunk 或低层 controller。

例如把同一注意力的键值分为静态指令、当前窗口图像和可变动作，前两段若不依赖去噪时刻就能缓存。计算时仍须让三段共享一个归一化分母。若三个分区各只有一个值 `0、0、1`，指数权重为 `1、1、8`，正确输出为 `8/10`，不是各自算完再平均的 `1/3`。若旧图像的隐藏状态本来就读过已淘汰帧，单删一行 KV 也不保证等于缩窗重算。

在[该分区方案](https://arxiv.org/html/2607.14695v1#S3)固定输入、可见性与观察窗口的对照中，partitioned attention 可以与 full-batch attention 保持相同；这个 exactness 不覆盖异步 scheduling、future prediction 或 mixed-precision stability。作者在 Pi0/Pi0.5/SmolVLA、RTX 4090/3090、LIBERO/Kinetix 与有限真实机器人任务上的 50 Hz/p95 latency 结果是 experimental systems evidence，不是开放物理环境的 safety proof。例如表 1 中 π0.5 在 LIBERO-Spatial 的停顿率为 0，观测至动作仍有 78.5 ms；50 Hz 连续出动作不表示每 20 ms 都能响应一份新观察。流式执行有机会隐藏停顿和提早响应，代价是双线程可见性、ring-buffer ownership、numerical guardrail 与新的 stale-state failure mode。

流式接口本身还不能让近端动作先算完：若同一 chunk 的所有位置共用 flow 时间步，controller 仍须等到整段去噪结束。一条替代分支在同一次观测条件下，为各动作位置分配不同的去噪进度；近端位置先到终点即发布，远端继续迭代，需要执行的 prefix 全部完成后可提前结束本轮。首动作只用一轮 action-expert 更新，仍须先支付 VLM 编码；后续动作继续消费本轮表示，并非每步重新感知。它也不是纯 serving 改动：微调时须混合位置相关与原统一时间步，避免近端反复读真值输入和预训练时序失配，不能把改采样器当作无需训练的通用捷径。<!-- source-family:SF-2026-ARXIV-2603-19199 -->

这条分支以调度适配训练、分段发布与 buffer 协调换取较早动作和较短重规划间隔；动作获得率不足仍会 underflow，局部更快也可能损害长程质量。[FASTER 的受限对照](https://arxiv.org/html/2603.19199v1)只涉及 π0.5/X-VLA、RTX4090/4060、30Hz 与有限实机任务，LIBERO/CALVIN 的若干质量指标退步。其反应时间分布依赖固定周期和均匀事件相位，不认证网络尾延迟或物理安全；完整编码、训练、传输、controller 与重规划均计费。发布动作仍应绑定本轮观测和已执行 prefix，controller 保留逐步执行与中断权；质量退步、动作迟到或环境变化超出适配条件时，回退同步完整 chunk、短 horizon 或已验证低层控制，不由近端单步授安全。

另一条流式分支不让所有位置共同去噪，而以累计 action-space 状态为输入，每次 forward 产生一项增量后让执行与下一项生成交叠。这个累计量不是机器人真实 pose：非线性 controller 消费动作后，物理状态不能直接由向量和恢复。训练子轨迹须继承完整示教累计得到的原点，部署再按已执行增量更新；只在局部子轨迹内求和会把相同观测配给不同状态。状态与动作也要共享线性 scale：带平移 offset 的常用 affine normalization 不保留 x+a=x_next，不能把各自归一后数值直接相加而继承原接口。例如状态和增量都用 `f(z)=(z−4)/2`，则 `f(4)+f(1)=−1.5`，而 `f(4+1)=0.5`。若起点已经减过 4，增量就只除以 2，不该再减一次原点。

观察和执行的交叠还可按待执行动作预测的 visual-feature change 调节：变化大就等关键动作完成，变化小才提前编码；这是陈旧度 proposal，不是物理因果或安全证明。`arXiv:2603.28565v1` §4/§6 的受限对照支持完整累计原点、线性归一与feature-change选择，随机同等early-action数量仍更差，但更早观察也会牺牲成功率，完整方案不对较短horizon基线保证无损。重新训练、状态/观测维护、predictor与threshold搜索及全部controller费用均存在；累计状态、实际执行或观察资格失配时，应重观测、缩短horizon或回到同步chunk/已验证controller，不让平滑动作或较少halting自签物理执行。<!-- source-family:SF-2026-ARXIV-2603-28565 -->

观测刷新还可以直接进入持续生成的转移，而不等下一整块重规划。一条双时钟分支先用 diffusion 生成 chunk 的起始动作，再让 streaming flow 每次读取新视觉与触觉观测，更新并输出下一动作；物理控制时间与生成去噪时间因此是两种状态，不能把它解释为在固定旧条件下完成整个 chunk。[受限视觉触觉实验](https://arxiv.org/html/2604.23609v1)支持这条接口，不证明仅由训练 loss 就获得闭环稳定：分析另假设 Lx<1、imitation/disturbance 有界及 diffusion 收缩，视觉触觉拼接也未解决任意异步或稀疏传感。两项任务各25次试验与作者设备上的响应时间不授 production deadline 或物理安全；初始化、逐步编码/flow 与控制器均付费。观测迟到、假设失效或实际任务回归时，缩短 horizon、重新初始化或回到同步 diffusion chunk 与已验证低层 controller，不让 streaming head 自批动作执行。<!-- source-family:SF-2026-ARXIV-2604-23609 -->

#### 生成器跟不上机械运动时，为什么会失稳？

动作生成与物理演化同时推进时，即使专家反馈本身稳定，去噪的跟随速度有限也可能使闭环失稳。在一个[解析的标量分支](https://arxiv.org/html/2511.15520v1#S3.SS1)中，plant为 $\dot x=Ax+Bu$，expert为 $u=-Kx$；将其条件动作分布设为 $N(-Kx,\sigma^2)$，去掉drift和随机项、固定时钟比与扩散系数后，score松弛为 $\dot u=-k'(u+Kx)$，其中 $k'=\alpha g^2/\sigma^2>0$。理想专家可以瞬间把控制量调到目标，实际 $u$ 却需时间追上它。联合状态 $(x,u)$ 的矩阵两行分别是 $(A,B)$ 和 $(-k'K,-k')$，按二阶行列式展开，特征多项式为 $s^2+(k'-A)s+k'(BK-A)$，故渐近稳定同时需要 $A-BK<0$ 与 $k'>A$。例如 $A=B=1,K=2$，理想反馈使状态按 $\dot x=-x$ 衰减；若 $k'=1$，多项式变成 $s^2+1$，振荡不衰减。示范方差、生成时钟与plant响应必须共同核验，不能只看expert稳定；$k'=A>0$ 的边界不在渐近稳定域，原表中的非严格不等式不能照用。

这个结论只属于连续时间、即时全状态反馈、解析Gaussian score和固定gain的原标量模型。原文以两个矩阵系数的对称部分正定推广多维稳定，但取 $A=B=I_2$、$K=2I_2+10J$、$J=\left[\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right]$、$\Sigma=0.5I_2$，按原文式 (11) 的归一化，专家矩阵为 $-I_2-10J$，实部为 −1。二阶方程的速度和位置系数分别是 $I_2$ 和 $2I_2+20J$，对称部分确实正定。但 $J$ 有特征值 $\pm i$，在相应方向上要解 $s^2+s+2\pm20i=0$，其中一对根的实部约为 2.527；不能继承该一般推广，更不能由任意drift只平移解的说法授稳定。有限步长、学得score误差、随机项、观测延迟和执行饱和均未由这个模型覆盖，少去噪步也不是已测净速或物理安全。示范/score训练、感知与状态/时钟标定、每步计算传输、数值更新及独立闭环回归全付费；条件或实际稳定支持不足时，保留原同步完整采样、短horizon和已验证低层controller，而不让解析局部界自行批准真实动作。
<!-- source-family:SF-2025-ARXIV-2511-15520 -->

把整个 action chunk 当作一次不可分推理，会让新观测只能等待下个 cycle。另一分支把尚未执行的动作放入不同噪声阶段的 rolling buffer：每次观测推进各阶段的一部分去噪，前端 ready 动作提交后移走，末端补入新 noisy proposal。训练也须暴露这种位置与观测条件，使后段动作能消费更新观测；一旦前端已执行，后来的观测只能修正剩余动作，不能撤销物理效果。<!-- source-family:SF-2026-ARXIV-2610-12007 -->

[当前 rolling denoising 实验](https://arxiv.org/html/2610.12007v1)减小了局部推理延迟，却仍有跨周期 observation age，初始化和 held/reset pose 也不等于现场安全策略。完整双解耦配置的部分成功率低于未加双解耦的 rolling 对照，jerk 又只统计成功 episode；单步 forward 时间不能代表 sensor-to-motor deadline。收益因此要同时验收陈旧度、平滑性与完整任务成功率，代价是 buffer 调度、训练适配和不可逆 commit 边界；状态变化快或预测失准时，同步重算和低层 controller 仍更稳妥。

同一次 action denoising 内还可采用更细的 observation 交接：等待本次 VLM 编码期间，只让旧观测 KV 驱动前若干去噪步，新 KV publish 后必须接管晚步；这不是把整段 action chunk 都授权给旧状态。Runtime 应把旧步上限、切换位置、两版 observation/KV、本次 cycle 与 deadline 绑定，并在 fresh KV 迟到或环境突变时取消、同步重算或交回低层 controller。它以有限条件误差换取编码/去噪 overlap，新增切换同步、profile 校准和错误传播成本。<!-- source-family:SF-2026-ARXIV-2604-24447 -->

[异构 VLA 部署的 exact-v1 §5.3](https://arxiv.org/html/2604.24447v1)中，旧 KV 步数从 5 增至 7/9 时成功率显著退步；这只给所测模型/任务的有限 staleness 分支，不提供通用安全步数。其同次去噪稳定段缓存又是另一个近似，不能用它证明跨 cycle KV 永久有效；硬件收益也有反向结果。同步 full inference 在变化快、刷新迟到或误差预算无法验证时仍是可靠旧路径。

### Fast / Slow Controller 的切换必须保持 Prompt Authority

若每次遇到不确定就让慢模型把检索结果接在原指令后面，动作策略收到的输入形式也变了。[一个冻结策略对照](https://arxiv.org/html/2608.23224v1)在 500 个匹配状态上，原提示和逐字恢复各成功 499 次；追加正确内容和追加等长无意义内容都为 0。用固定短模板改写，正确目标成功 497 次，换错物体仍有 497 次。这里首先暴露的是输入形式敏感；恢复分数不证明策略读懂了检索内容。

因此慢路径是否被调用、它的文字是否获准进入动作策略要分开。该方案按顺序检查最多两份候选，首个无明确冲突的结果用固定模板呈现；都不合格或无法呈现，就原样交还原指令，不追加拒绝理由。主试验始终调用慢路径，按任务标签省调用是另测的理想条件。部署还须另验可观测触发、时限、失效回退与撤销权；恢复原指令也不使本来已经取消的任务重新有效。
<!-- source-family: arxiv:2608.23224v1; semantic-body-binding: fast-slow-vla-prompt-authority -->

慢语言分支还可以只负责事后说明，而不参与当步动作决策：先训练并冻结动作路径及其供给的特征，再让独立文字支路读取这些特征，以学生自产文字prefix取得冻结teacher的分布监督。[受限驾驶蒸馏接口](https://arxiv.org/html/2606.14010v1#S3)中的on-policy只指文字采样条件，不是环境在线RL；师生即使共用tokenizer，不同chat模板仍须按有效target span对齐。更新权限和实时消费路径应分别保存，语言一致性提高不证明解释揭示了动作真实因果，也不让文字替controller授安全。关闭语言时的单帧均值不能同开启完整解释的teacher直接换算等工作加速，冻结分支也不免视觉、teacher、文字训练与全部闭环回归费。共享特征仍被更新、日志/观察不同步或动作质量未通过时，恢复已验动作artifact，隔离解释输出或离线重建，以真实控制结果而非更好commentary批准部署。
<!-- source-family:SF-2026-ARXIV-2606-14010 -->

### Fast-Slow VLA：把慢语义状态与快控制拆成有界陈旧的异步闭环

即使不拆语义与动作模型，也可让下一 action chunk 的预测与当前 chunk 的执行重叠，由可配置函数合并重叠动作；但“队列不空”依赖 producer吞吐、horizon、聚合与截止条件，不是异步这个名字保证。[同机 SmolVLA/SO-100 的有限对照](https://arxiv.org/html/2602.22818v1)是 logical decoupling而非远程网络验证：平均cycle由13.75降至9.70秒，sorting成功率却由70%降至50%、三任务均值78.3%降至73.3%；固定60秒的9→19个cube又是另一评价人口。因而应同时验收episode质量、完成时间、固定预算吞吐与观测新鲜度，不用model-forward平均时延替代闭环结果；原性能表还排除了5秒timeout样本。异步队列、重叠聚合、网络传输与刷新同步仍付成本，underflow、旧观测或质量退化时回退同步重算、短chunk或原controller，不由小样本吞吐批准远程deadline或物理安全。<!-- source-family:SF-2026-ARXIV-2602-22818 -->

一种同步 VLA 实现是在每次重新规划时重算完整语义 backbone，当前条件的身份最直接；这里的重规划周期不一定等于低层 servo 的 control tick。当 backbone latency 高于所需的重规划周期时，高层只能降低刷新频率或等待。若环境变化在训练支持的时间尺度内，可以把慢语义表示与快 action expert 分开：backbone 按较低频率刷新 read-only per-layer state，轻量 expert 按更高频率读取它并输出动作。

快专家每拍读慢主干的逐层缓存与新证据，主干却不反读专家输出，所以只改专家输入不必重算旧主干。缓存应标明回合、指令、已纳入的观测及刷新代次。新帧到来，若只是在允许的时窗内追加历史，就不必清空整个缓存；若改了旧帧、换指令或越出训练窗口，受影响的派生表示必须失效或重建。训练时也要让专家见到过期若干拍的主干，否则同步条件下学到的融合方式未必能用于异步部署。

快慢模型接通之前，还要让预训练动作策略能够消费新的语义条件。新投影的张量即使形状正确，直接联合微调也可能破坏低层原先学到的条件关系。[OpenHelix 的 CALVIN 对照](https://arxiv.org/html/2505.03912v1#S2.SS3)先固定语义骨干，同时训练投影和预训练动作策略，再进入不同的骨干适配路径。在表 6 的三组配对里，跳过预对齐的分支均未完成首项任务。这个结果支持给复用的低层接口保留适配阶段，成本是额外训练和对两端版本的联合回归。若低层从头训练，可让它与投影共同学习接口。语义接通后仍需另验新场景中的观测陈旧度、实际控制时限和动作安全。<!-- source-family:SF-2025-ARXIV-2505-03912 -->

[一个驾驶仿真例子](https://arxiv.org/html/2607.15621v1)每四拍追加一次慢主干，新图像仍逐拍送给动作专家。若第 0 拍刚刷新，从这一拍起，连续四拍读到的慢表示年龄依次是 0、1、2、3 拍；按仿真 20 Hz 计算，最旧为 150 ms。若第 4 拍没按时刷新，这一上界就失效。5 Hz 与 20 Hz 说的是 CARLA 的模拟时钟，论文表 3 的完整 agent 步中位数却是 58 ms，实际墙钟约 17 Hz。town05 的路线完成度变高，每公里车辆碰撞也由 3.2 增至 11.2；不能只凭控制更频繁就宣称更安全。传感器丢失、刷新抖动超界或任务取消时，快专家同样必须让出执行权。

#### 同一个模型里的层也能有不同的更新周期吗？

不单独拆出一个慢主干，也可以让不同层组每 1、2、4、8、16 步刷新一次。[UniFS](https://arxiv.org/html/2606.22794v1#S3)训练时先并行算各时刻特征，再按各组最近一次刷新位置替换读数。动作专家先接收慢变的语义条件，后层才接收快速变化的细节与本体反馈，这样可复用较早的计算。若反过来，早层已被新细节改变，直接复用其下游旧值就会混用两次计算。另在各频率组加辅助监督，减轻动作专家只走快分支的倾向。

只划分频率组并不够。作者表 3 的 LIBERO 平均成功率，从调整后的 VLA-Adapter 基线 95.8% 降到仅分频的 70.3%；再倒置特征交接次序回到 94.3%，加多层监督才到 98.3%。全方案相对基线高 2.5 个百分点，平均推理从 36.5 降至 17.8 ms，但表 2 还列出周期内最慢 32.6 ms。若要求每 20 ms 一次新推理，平均数不能保证每拍都赶上；每次生成八个动作也没有获得八份新观测。

#### 追加、淘汰、替换：不同缓存如何更新？

另一条并存路线并不另存一份固定慢语义，而是把新观察与动作接续到同一段对话，复用此前的模型KV；窗口满后，只保部分历史视觉位置，让后续动作仍能读取较远观察。[StreamVLN的受限分支](https://arxiv.org/html/2507.05240v1#S3)先清除出窗的非视觉对话状态，再在有界历史帧中用depth和共享坐标把patch对应到体素，保留同体素较新的原token及其KV，必要时再丢整帧。这是筛选原状态，不是将不同位置平均pooling后仍宣称原KV可直接代表新向量；模型只接收RGB也不等筛选器不依赖深度、位姿和标定。体素相同只表示所估三维位置接近，不证明跨视角语义等价、无遗漏或未来任务不需旧细节；遮挡、坐标漂移、过期depth和已经错误的action history都可能使记忆失效。训练须让动作消费者经历相同的window/淘汰规则，reset、指令和坐标变更则按各自身份失效；这些是应验收的工程责任，不冒原算法已有完整异步安全协议。原研究7B模型在有限导航任务上删约20%视觉token仍有距离/轨迹指标反退，训练期剪枝亦可伤质量；不同窗口同时改变样本数，不能把收益全归cache。Go2的远程4090每四动作约.27秒，另有室内.2或室外1秒通讯，不是单动作闭环deadline。深度/位姿制备、筛选、KV驻留与搬运、约1500A100 GPU小时训练和完整通讯/动作回归均计费；几何、历史支持或净时限不合时，保近期完整观察、较宽窗口/原KV重算与独立controller，不由较少token批准无限历史、实时或执行安全。

慢语义接口还可以把训练期缓存与运行期刷新分开：离线只保存冻结 backbone 的多层 hidden states，在线 adapter 仍以它们和当前帧训练，不能把 adapter 的 context 输出也当成永久冻结的语义。缓存应显式绑定所存 tensor 层级、backbone/tokenizer/prompt、层选择、shape/dtype、标定与轨迹时间；训练 context、运行 observation 和 controller command 各有身份。[SaiVLA-0 的受限提案](https://arxiv.org/html/2603.08124v1)同时以并行 categorical chunk 输出有限方向，但离散步长、hysteresis/EMA 和 chunk 重用不补回新的反馈，也不自动给动作校准或接触精度。原证实测 N=1、K=16、无 ROI，不能验证默认慢频调用与更长重用；split 训练存在任务退步和未解释的非等价，时延、RL 与若干真实任务仍为待验证协议，不授实时净收益或旧语义保持。缓存生成、校验/I/O/rebuild、adapter/current-vision/head 训练与 runtime 刷新全部计费，调用率、动作输出率与真实 feedback/deadline 分别验收；身份漂移、精度或时限失配时回退有效的 uncached features、原 continuous/flow head、短 chunk 重观察与可信 controller。<!-- source-family:SF-2026-ARXIV-2603-08124 -->

动作自回归还可以给两个缓存状态不同的更新边界：连续 action/proprio 每步形成一个 token，K/V 在有限 FIFO 中滚动；视觉语言条件只占一个可替换 block，新帧编码完成时替换该 block，而不因一次视觉刷新抹去动作历史。为避免迟到图像在发布时被误当新鲜状态，可把视觉 key 的位置锚设为图像采集时的 action-step，动作 key 保留实际执行 step，当前 query 读取两者的相对年龄；RoPE 只提供这一相对时间编码，不证明场景仍有效或缓存等同 fresh 全量重算。Episode、instruction、标定与 policy 失配仍按前述身份规则重建，controller 继续拥有动作提交权。<!-- source-family:SF-2026-ARXIV-2603-10126 -->

保留自产 action history 也扩大了错误反馈环：teacher forcing 下更低的动作误差，不保证运行时出错后的 KV 仍可用于控制。[AR-VLA 的有限对照](https://arxiv.org/html/2603.10126v1)中，不遮蔽 history 的验证误差更低却闭环失败，延长 FIFO 也不单调提高任务成功；随机遮蔽只能缓解对示教 history 的依赖，不签发 OOD 恢复。Action 预训练、跨模态对齐、缓存/刷新与线程同步、真实闭环回归都要计费，单次 action forward 时延不能替代 sensor→actuation deadline，也不能把阶段进度分数叫完整成功率。动作 history 偏离、旧视觉超出训练支持或刷新迟到时，应缩短历史/重新观察、回退同步短 horizon policy 与已验证低层 controller，而不是用相对年龄或低离线误差批准物理执行。

快慢接口还可以把完成监控与目标生成分开，而不只是缓存慢语义给快 action head。当前观测、depth、pose 与共享视觉 feature 供目标分支提出 pixel goal，另一低频分支用 first/key/latest 轨迹记忆判断 CONTINUE、STOP 或 LOST；两分支保持各自 prompt 与 KV 上下文，STOP 交任务队列推进，LOST 先停再按最后正常 heading 提出恢复。Keyframe pool 去重、分段 sticky 选择和有限记忆更新减少整段历史重编码，但缓存只能复用最终输入中真正未改变的 prefix，不能由“先保留、再按时间排序”推断每步 cache 永久有效。目标还需在局部相似 region 内按 depth clearance 修正、经 bearing 降速与 local planner 交 controller，监控标签本身不批准 physical commit。<!-- source-family:SF-2026-ARXIV-2603-10682 -->

[OnFly 的有限对照](https://arxiv.org/html/2603.10682v1)将途中到过目标的 OSR 与正确停止的 SR 分开；加 planner 基线与其他记忆分支仍有更高 OSR，组合消融不能识别每个 cache/监控模块的独立效应。错目标的 feature 相似、空可行集合或长距离跳过 refinement 不成为正确语义或安全证据；最终 prefix、subtask/status 新鲜度与稳定 STOP 规则仍需运行时验收。Orin 上的分支平均时延与四项实机展示不授 sensor-to-actuation deadline、零碰撞或普遍开放环境安全；两次推理、编码/缓存维护、geometry 与 planner 全部付费。状态迟到、target 失配或控制预算不足时，刷新观测、重建有效 cache 并保留同步短步、原 local controller 与人工接管，不让旧 monitor 或模型恢复提案自行推动物理执行。<!-- source-family:SF-2026-ARXIV-2603-10682 -->

慢规划器还须学习何时不推进，而不只在成功轨迹上预测下一subtask：把边界前后设为不对称窗口，在普通执行帧保持当前subtask与memory，在完成附近更新已完成记录并进入下项，末尾另学termination。[受限边界采样分支](https://arxiv.org/html/2607.05377v1#S3.SS3)因此改变三种监督对象的曝光，不让模板化技能或模型自述完成成为真实执行证书。目标近均匀不等实际采样比例，受测混合与优化样本数还共同变化；judge的step与自递归episode、固定executor与完整harness结果须分开。文本memory会丢空间细节，高频状态也可能漏读；标注、重采样、VLM/VLA训练、全部监控与真实reset均付费。边界或完成证据不稳时保短subtask、明确hold/stop及可信controller，不由较多boundary样本或相同低层模型宣称安全推进与唯一因果。
<!-- source-family:SF-2026-ARXIV-2607-05377 -->

### Inference Latency 会改变 RL 所见的环境动力学

假设两条记录在取图时都显示夹爪在 4 cm，下一条命令都要到 40 ms 才生效。一条记录里旧队列将在 20 ms 前进 1 cm，另一条保持不动。即使忽略扰动，针对 5.5 cm 的剩余位移也分别是 0.5 和 1.5 cm。只把旧图像当成状态，就合并了两个需要不同命令的决策。记录待执行动作能解释预期变化，途中若被阻挡，还要靠新的本体观测区分执行结果。

[一种延迟感知训练](https://arxiv.org/html/2608.23831v1)让强化学习策略利用中间动作和较新的状态，为冻结动作专家选择去噪初值。慢主干开始后还能补一次状态，但必须给选噪声和后续动作推理留出时间；这要求主干可以先独立算，只有后段需要那份噪声。不能这样拆时仍可用中间动作，不能假设能看到生效瞬间的环境。状态、实际生效时间和异步信用归属都要记录；强制延续旧动作还会降低响应性。策略足够快、环境可暂停时，无延迟训练仍是合理基线。
<!-- source-family: arxiv:2608.23831v1; semantic-body-binding: latency-aware-vla-rl-state -->

延迟预算还应在所需场景偏移下验收，而不只分别给视觉鲁棒和名义实时性签字：固定同一task与初态，分别测名义、只改场景、只加延迟与两者共同改变，再以四项风险差分保留交互。[受限pi0.5闭环试验](https://arxiv.org/html/2611.02101v1#S3)中，400ms迟到在名义视角增加3.5pp风险，在60°相机偏移增加37pp，额外交互33.5pp；20格共4000是同200pairs反复，paired与taskcluster不确定性、多格比较和harm定义均不能省。Simulator在实际推理时暂停、只模拟迟到且重算cadence固定，因而不是实测GPU争用或调powercap；真实更多compute也可能改善动作，不能从纯迟到注入推少算必安全。原成功却不安全的增长假设未获支持，chunk不一致在同视角也未能预警哪条episode受害，不把跨格相关变成上线riskgate。联合标定、全部失败rollout和真实环境/时限回归都付费；未知jitter、模型/训练或scene支持变化时，保名义与单扰动分项、保守chunk/重观测和独立controller，不由单项鲁棒分数或一条平均latency批准跨条件物理安全。<!-- source-family:SF-2026-ARXIV-2611-02101 -->

延迟与场景偏移的联合回归之外，还应分开‘观测已经多旧’与‘机器人等待了多久’。同步执行在每段动作后暂停；异步执行若在等待时继续旧chunk、收到新chunk后跳过已过时的前缀，可以消除停顿，却未必降低平均观测年龄。更频繁地重规划才可能进一步减轻陈旧性，同时提高每台机器人的推理请求率，并增加chunk切换的不连续。[受限动态操纵对照](https://arxiv.org/html/2611.03103v1#S3)显示，精确落放与持续接触对这两项压力的敏感度不同，同一异步方式也并非对所有policy更好；部署因此要在latency、每robot可用吞吐和动作horizon共同限定的可行集合内，以该policy–task的有限校准选择工作点，而不能只追求最低单次延迟。该经验预测仍有选点错误，且主成功结果来自离散延迟注入的仿真，不是对真实网络jitter或控制稳定性的保证。全部推理请求、校准rollout、chunk衔接与真实控制回归均付费；吞吐不足、观察突变或动作覆盖不了等待区间时，保留较保守horizon、重新观测与经验证controller，不让无暂停代签安全。<!-- source-family:SF-2026-ARXIV-2611-03103 -->

若异步执行还依赖未来视觉预测，预测器也必须知道等待推理期间**哪些动作已经提交且不可重算**。把 committed action prefix 与最新观测共同作为 transition 条件，再只生成剩余动作，才能避免用“尚未动作”的虚构未来接管真实控制。这样把推理和机械运动重叠，代价是 prefix 时间戳、执行确认与模型预测误差成为控制状态；预测与实际偏离时应重观测并回退安全 controller，而不是继续把想象帧当作真实状态。[受限机器人实验](https://arxiv.org/html/2609.28927v1)覆盖 LIBERO 和一项真实任务，不证明跨 embodiment 的物理安全。
<!-- source-family:SF-2026-ARXIV-2609-28927 -->

不改快慢模型或动作表示，也可以把同一策略的推理跨帧交叠。逐帧串行便于让输入和输出对应；当短 decode 一直读权重却吃不满算力时，可把当前帧的 prefill 和旧帧各自的一步 decode 合批，仍按请求隔离位置和 KV，输出最早入流水且走完全部阶段的请求所对应的动作。[受限 OpenVLA 对照](https://arxiv.org/html/2512.20276v1#S3.SS1)中的帧内步骤并未减少，满流水的输出间隔变短也不保证这条动作使用更新鲜的观测。缓存多份在途状态、环内搬运、填充和排空都须计费；作者 LIBERO 部分任务有反退，不能用稳态 FPS 或互相矛盾的时间单位替代传感到动作的时限。观测过期、流量不足或 deadline 触及时，保串行新观测重算和已验证 controller。 <!-- source-family:SF-2025-ARXIV-2512-20276 -->

### Action Chunk 是控制闭环的时间契约

回到[四个下发时刻](#一份迟到的计划还剩几步)。现在改一项条件：35 ms 只是模型返回的时刻。一台设备可以在 40 ms 前完成检查并确认对准，另一台还要花 8 ms 才能检查完。后一台实际准备好时已是 43 ms，连闭爪的机会也错过了；最后剩下的抬起不能跳过夹持检查。因此计时要落到控制器可下发的位置，并将观测截止、低层纠偏预算、中断点与模型版本和这份提案一起保存。高层给轨迹，低层逐步验收并保有紧急停止权。

逐步策略若能及时读取新观测，更适合高扰动或精细接触。长块有机会摊薄调用、维持动作连贯性，代价是重观测前偏差可能累积更久。比较时至少分开预测长度和执行长度：[arXiv:2605.22493v1，附录 C.3](https://arxiv.org/html/2605.22493v1)的合成导航一次预测并执行 60 步，不重规划；机器人仿真却预测 10 步，只执行头两步。前者能检查整段绕障路线有没有落到可行模式之间，后者让新状态频繁参与纠偏。任务和协议同时换了，不能拿两组分数之差估计缩短执行段的收益，更不能推出跨机器人、传感器和安全边界的最优长度。

<!-- source-family:SF-2026-ARXIV-2605-22493 -->

长语言动作chunk还可先交给单独的短时反馈consumer：由文字与多尺度proprio历史条件化flow action，再让只训练小head的residual policy读取当前state和原预测，最终仍交PD控制；异步返回时按真实推理耗时丢弃已经过期的动作slots。[SENTINEL的受限分支](https://arxiv.org/html/2511.19236v1#S3)把语义动作、残差修正与低层执行拆开，不使小残差天然保持语言含义，也不让done自报或未跌倒率成为命令完成证明。Chunk起点、slot间隔/offset、有效剩余长度与LA/residual/PD版本应共同保存，ceil时隙偏移必须有足够剩余horizon，平均forward快不能防任意卡顿耗尽。视觉导航先由外部pose估计转成语言条件，不能据此称原图直接进入同policy；较保守动作的高稳定率还可伴语义退化。全部teacher/仿真与两层训练、CFG/去噪、状态通信和真实闭环回归均计费；状态、语义或有效时隙不足时，保站姿/已验短动作、真实重观测和独立controller中断，不由较低MMD、高success或名义Hz批准真实完成与物理安全。<!-- source-family:SF-2025-ARXIV-2511-19236 -->

除了按时间丢弃过期动作，还可以把每个草拟动作与它预期看到的状态配对。下一步到来时用真实观测与该槽的预测 latent 比较，小偏差只让一个轻量模型提出残差，大偏差则放弃未执行队列并重新规划；不能只因队列仍有动作就续跑。[TD-MPC2 的受限仿真](https://arxiv.org/html/2512.17250v1#S5.SS2)少调用了规划器但仍损失部分回报。latent 距离不是物理危险距离，已发生的动作也不能回滚；观测、编码器、slot 与计划版本须一致。偏差尺度失配、控制时限或接触风险不允许局部修正时，回到短步重观测、重规划和独立 controller 的中断权。

不只在部署时截取prefix，还可在后训练时分别改变可可靠执行的chunk尾部与完成任务所需的物理步数。[受限两阶段对照](https://arxiv.org/html/2606.22540v1#S3)先在同初态组内试不同执行比例，只给成功轨迹额外horizon奖励，再以成功条件下的step-saving目标及group-anchored penalty抑制偶发短路径。仅延长chunk可能增加纠正动作，只奖少步骤也可能损伤成功率；group正则不是安全证书。固定容量decoder未必可直接延长，重预训更大H与只用第二阶段必须分账；调用数大约由物理步数/执行长度决定，不等相同比例真实墙钟改善。全部posttraining、示教适配、重观测/推理和真实执行均计费；尾部质量、接触或扰动失配时保留短chunk、原policy与独立controller，而不让更少调用批准更长盲执行。<!-- source-family:SF-2026-ARXIV-2606-22540 -->

物理执行节奏还可在同一source horizon内改变，而不只加长chunk：共享action expert配不同temporal granularity的decoder，先由quantizability judge选择fine/coarse，再选mode；delta动作须在controller坐标下聚合平移、按顺序合成rotation，不能直接加旋转向量。[有限自适应执行](https://arxiv.org/html/2610.25961v1#S3)还需调tracking gain，且推理本身略慢，收益来自更少物理步骤而非decode加速。Judge是示教/LVLM标签学得的代理，合并命令保持净位移也不保中间路径；须把失败耗尽预算计入每成功成本。标注、各mode训练、controller调节和全闭环回归均付费，精密接触、gain或judge失配时保细粒度与短chunk，由独立controller接管，不从成功样本更快推出安全。
<!-- source-family:SF-2026-ARXIV-2610-25961 -->

若 planner 能在旧计划执行期间继续求解，chunk 长度还同时决定计算预算：选择 `h` 步 open-loop commitment，就为下一轮 solver 买到约 `h×Δt` 的时间，却也让初态预测和模型误差累积更久。一条 metareasoning 分支将执行中的计划、前次预算及 planner 统计纳入状态，以 SMDP 联合选择这两个含义的 `h`；chunk 内 reward 按实际步数折扣求和，continuation 用 `γ^h`，不能按“决策一次”统一只乘 `γ`。这改变的是计算与反馈共用的物理时间预算，不是单独缩短已生成动作的 prefix。[必要方法与 fixed-h 对照](https://arxiv.org/html/2610.23662v1)支持该受限接口。<!-- source-family:SF-2026-ARXIV-2610-23662 -->

自适应预算只有在更多求解时间确有收益、扰动或状态漂移可由统计识别时才值得维护；原 PushT 条件中策略恒选同一 `h`，与最佳 fixed-h 相同，固定预算并未被普遍淘汰。另一些任务的改善也不证明任意 planner 随时间单调变好；理论误差界依赖 Lipschitz/统一模型失配等条件，未形成实测常数驱动的在线 shield。预算策略训练、solver、观测和并行执行均付费，完整 tail latency 或硬 deadline 尚未验收；统计失准、非平滑接触或时限超界时，回退固定保守 `h`、短步重观测及可信 controller，而不让 SMDP 目标或条件定理签发物理安全。

计算预算还可深入planner内部，而不只改变等待或执行prefix：让一份policy读取当前观测、目标与旧配置，提议积分间隔、rollout horizon/steps和碰撞检查等参数，再由原planner生成实际控制。[ADP的受限导航分支](https://arxiv.org/html/2510.05330v1#S3)选择的是模型使用的fidelity/compute配置，不是修改真实动力学，也不让参数可行范围或collision penalty认证轨迹安全；多条无碰撞轨迹的加权控制仍须独立验收。Standalone恢复与无恢复的planner包装要分账，trimmed模拟结果和少量实机试验不覆盖尾部失败；更少碰撞可同时带来更多timeout，更多训练环境亦非单调更好。配置policy训练、planner重算、碰撞检查、仿真与真机回归均计费，导航耗时不是每tick deadline。观测、配置支持、求解时限或闭环质量失配时，保留原fixed/DDP配置、已验planner与独立controller/停机，不由学得fidelity或平均成功率取消安全层。

<!-- source-family:SF-2025-ARXIV-2510-05330 -->

对冻结的生成式动作policy，计算预算与执行承诺还可以是两个独立选择，而不只用同一个等待长度表示：外部adaptor共同提出latent steering、去噪步数K和本次执行prefix C，再由原sampler生成动作。[受限联合调度分支](https://arxiv.org/html/2606.14375v1#S3)用critic分歧提议多计算/短承诺的工作点，但分歧不是物理危险真值，也不保每项任务更好。Replay应保存实际执行步数L和终止，以相应低层步时钟折扣；请求的K/C预算、实际K/L摊销与完整墙钟仍是不同分母，不能用少NFE替controller deadline签字。离线专家轨迹也没有替代schedule下的真实反馈，其质量proxy须再经闭环验收。Adaptor/critic训练、编码、全部采样与重规划、通信及物理执行均计费，调度、观测或真实质量失配时，保固定预算、短chunk和可信controller，不由冻结基座或较低平均调用成本批准自知安全、硬预算可行或跨技能泛化。
<!-- source-family:SF-2026-ARXIV-2606-14375 -->

即使不训练外部调度器，数值采样深度也应与执行承诺联合验收，而不只把少步求解视为同一轨迹的低精度近似。[一项冻结 flow-policy 对照](https://arxiv.org/html/2610.32102v1)在配对噪声下减少覆盖完整 flow 区间的均匀 Euler 步数，观察到动作云更收缩、均值路径较接近；频繁重规划时损失的 redraw 多样性可能有用，长 open-loop 时同一离散误差却可能抑制横向漂移，少步收益因此会随执行 horizon 反转。这里不是提前停在 flow 中途，也不证明所有非线性 policy 的 centroid 不变：解析结论限于高斯线性流，实测仍有均值偏移和非标量协方差变化，简单缩初始噪声未复制收益，单步采样又会明显失真。部分模型只减轻长 horizon 的退步而未真正超过深解，动态目标和精密接触仍需要及时反馈，不能由静态任务结果鼓励更长盲执行。已有训练、联合 sweep、全部编码/求解/重规划与真实控制均付费，per-call 时间除执行步数只是摊销计算，少 NFE 不等相同比例的完整延迟或硬 deadline。超出预测 horizon、几何或观测支持时，保留已验 solver、固定保守 prefix 和短步重观测，由 controller 决定执行，不让更窄动作云自行获得安全资格。
<!-- source-family:SF-2026-ARXIV-2610-32102 -->

还应把预测长度 `p` 与本次实际执行的 prefix 长度 `e<=p` 分开：缩短 `e` 不会自动省掉已经预测完整 chunk 的模型成本，却让真实 observation 更早重新进入闭环。一个无需额外 rollout 的提案分支从 action self-attention 的跨头/层平均、行 entropy 与连贯区间估计截取边界；attention 只拥有 execution-length proposal，不是新的传感信息、校准置信度或安全阈值，真正中断仍由 controller 决定。<!-- source-family:SF-2026-ARXIV-2602-21445 -->

[AutoHorizon 的受限对照](https://arxiv.org/html/2602.21445v1)支持所测 π0.5/GR00T 的动态 prefix 与固定/随机边界差额，但完整预测、提取 attention 和更频繁重规划仍付费；较短 `e` 减少 open-loop 错误，也增加切换和调用压力。理想最优式依赖固定重规划成本及指定误差增长函数，整数候选可能打平，不给任意环境唯一最优。有限模拟与每实机任务10次 trial 的阶段 solve 比例不等通用任务成功或物理安全；attention 跨模型/控制器失配、刷新超时或扰动超界时，回退固定保守 prefix、逐步动作或低层 controller，而不是让提案越过 safety envelope。

执行长度还可依据policy对观察变化的敏感度，而不只看action attention或多候选分歧：在平滑、小Gaussian扰动与固定采样数的代理模型下，对observation求导的条件logprob敏感度越大，就倾向缩短已生成chunk的执行prefix。[受限Spatial Attention分支](https://arxiv.org/html/2607.04739v1#S4)离线训练条件与边缘observation score模型，以两者差产生敏感度标签，再训练从当前观察和chunk预测未来敏感序列的forecast；在线用VAE/forecast与累计阈值选prefix，不必每个控制步重跑两份score模型。Latent敏感度与预测未来仍是代理，不是新的未来观察、action score或危险概率，局部连续最优也不认证整数horizon与任意扰动安全。离线score造标、VAE/forecast训练，以及在线编码、预测和更频繁重规划都计费；相同平均horizon不等相同全费，预测失准或接触/时限失配时，保固定保守prefix、真实重观测与独立controller，不让敏感度越过执行权限。
<!-- source-family:SF-2026-ARXIV-2607-04739 -->

Horizon proposal 还可以来自同一 observation 下多次候选动作的不一致，而非固定 chunk 长度。一个实验分支逐位置估计连续动作的 covariance entropy 与 gripper 的离散 entropy，取平均不确定性增量最大的边界并设置最短 horizon；sample statistics 只提出执行长度，controller 的中断与实际 observation 仍拥有 commit。最短长度减少频繁重规划和模式跳变，却加长 open-loop；多个样本共同偏错时，低 entropy 也不能证明安全。<!-- source-family:SF-2026-ARXIV-2604-04161 -->

候选越多会提高统计分辨率，也支付额外 decode：作者在 GR00T N1.5、LIBERO、single A800 条件下，1/20/40候选分别约83/106/157ms（推理 precision 与实时控制 SLO：Not Disclosed），成功率并非随样本数严格提高。有限 LIBERO/RoboCasa 与两款实机任务不提供开放环境安全阈值；统计未校准、采样时间吃掉控制周期或接触风险增大时，应减小样本预算、缩短 chunk，回退固定保守 horizon 或逐步控制，而不是以不确定性曲线替代 safety envelope。

未执行的action draft还可以先经模型内重解，而不只从attention或样本方差决定长度。候选动作先积分为轨迹，在较集中模式内取medoid；随后分别固定高共识位置与顺序prefix，对每位置做inpainting重解，只保留双检查都通过的连续前缀。[A3的受限验证](https://arxiv.org/html/2605.11567v1#S3)检查的是同一模型在两种条件下的自一致，不是实际未来状态或接触安全；共同偏错、遮挡及精度不足仍可失败，首位置不过时也需显式拒绝/重观测，不能跳去后续通过位置。K份draft和2H份验证可合batch，却增加算力与驻留；作者单调用latency增幅超过所报horizon增幅，较少replans不自动等净省墙钟。阈值、inpainting支持或完整费用失配时，保留固定保守prefix、短chunk与真实反馈，由独立controller决定提交，不把“verified”名字当形式或物理保证。<!-- source-family:SF-2026-ARXIV-2605-11567 -->

缩短已生成动作的执行前缀之外，还可以在提交前修复整条候选轨迹：先用完整轨迹评分定位最早不满足阈值的位置，在该点的有限邻域搜索替代坐标，将选定点固定为anchor，再由离散生成器inpaint其余位置并重新评价全轨迹。[一个受限驾驶分支](https://arxiv.org/html/2509.20109v1)把局部修正与其余轨迹补全分开，避免为一处低分直接报废全部提案；但局部argmax仍可能不满足阈值，重生成也可能破坏原本通过的位置，所以循环预算耗尽不能当成全轨迹通过。此处的oracle还依赖地图与障碍运动预测，使用未来真值的分析上界不能移作部署输入；加权TTC、舒适度或允许部分碰撞仍取正值的总分，更不能替独立安全硬门。有限仿真中总分提高仍有碰撞/TTC分项反退，导航正确性和搜索边界也限制修复能力，未形成开放交通安全保证。目标候选、轨迹codebook与微调、全部局部搜索、重新inpaint和全轨迹复评都付费，十次上限不是墙钟deadline；阈值、运动预测或预算失效时，应拒绝未验提案、重观测并回显式planner/已验controller或停止，这是本项目执行要求，不是原文已证明的回退协议。
<!-- source-family:SF-2025-ARXIV-2509-20109 -->

轨迹候选的安全排序还可以先从Gaussian logits作MC平均概率p，再以该均值的binary entropy H形成S=p(1-H)+0.5H，最后在候选上取min或加权并排除nondrivable。[SUPER-AD的受限分支](https://arxiv.org/html/2511.22865v1)因此把模型读数、聚合与候选资格分开；H只是p的函数，不是独立aleatoric variance或校准碰撞概率。该式把p拉向0.5，p低于0.5也被抬高，不能独自守住严格risk gate，仍须另验独立硬约束；MC、空候选和Unknown未闭时不补可执行安全recipe。lane intent的GT nearest与BEV标签属于训练支持，不是部署oracle；非反应NAVSIM不认证实车闭环，comfort/EP/EC/DAC等分项反退与表文vector/seg反置均限制结论。应绑定概率/entropy约定、全部样本和候选、可行域与真实执行环境，分验排序、实际碰撞和罕见场景。全部MC/候选、标签训练及独立风险/原控制回归均费；支持、门限或deadline失配时，保保守控制、可信可行域和停止/接管，不由较高代理分或不确定性名称批准严格物理安全与净实时。
<!-- source-family:SF-2025-ARXIV-2511-22865 -->

缩短执行prefix之外，若另有可核的目标motion估计，还可以在chunk内部提出translation补偿：在计划位移非零、目标与计划在短窗内近似准静态时，沿计划方向的扰动调pace，剩余扰动以正则化path offsets修正，而不重训VLA或改gripper/rotation。[Pace-and-Path的受限分支](https://arxiv.org/html/2605.11459v1#S3)只在可行未clamp条件下有正交分解；反向运动需clamp并把残差转path，不能把无约束公式当任意扰动的最优controller。改变执行cadence的EMA latch也只是经验抑制持续不稳，不认证安全。原评价主要用simulator真值位移供velocity、同一pick族，真实tracker/occlusion链未验，部分motion与消融仍反退；外部估计、修正与重观测全计费，20Hz仿真时间不等物理deadline。测量失效、扰动快变、接触或多目标超出支持时，停用补偿、缩短chunk并回已验controller/停机接管，不让更平滑的proposal获得动作提交权。<!-- source-family:SF-2026-ARXIV-2605-11459 -->

## Safety envelope

回到 40 ms 的闭爪。38 ms 已经收到 C7 滑动的证据，若控制器能在剩下的 2 ms 内完成检查并撤销排队项，就还能阻止下发。若闭爪已生效，接到告警时需要决定的是如何控制当前接触，不能把“删除闭爪提案”当成“已经停止施力”。即使两次都最终把杯子放进托盘，是否曾在错误位置施力仍须另验。谁可以叫停、谁能阻止下发、谁确认机构确已停住，都不能由动作提议者单独定义。

安全包络（safety envelope）可以包含：

- joint/velocity/force limits；
- collision and workspace constraints；
- forbidden zones/objects；
- confidence、uncertainty 或 novelty threshold；
- human approval / teleoperation takeover；
- watchdog、heartbeat 与 emergency stop；
- independent perception 或 contact monitor。

这些控制可能降低 autonomy 和 task completion，目标是把单次模型错误限制在可恢复范围；能否做到仍取决于感知覆盖、约束模型、控制时限与可信 backup，不能由配置了阈值或监视器就认定成立。高风险且技能验证覆盖当前条件时，verified skills + planner 仍是可保留的保守分支，而非被端到端 policy 自动取代。

风险告警和动作选择需要两份不同的证据。一个只读当前状态的检测器能给危险场景较高分，在混合场景中的 AUROC 也可能很好；但它对同一状态下所有候选动作给出相同判断，无法接管选择。要验第二种用途，应在同一状态的候选集合内量排序，并另报多少决策在采样集合里一个合格动作也没有。没有合格候选时，应把控制权交还可信后备或暂停，不能靠调阈值把告警器变成有资格的控制器。

[受限仿真对照](https://arxiv.org/html/2611.29553v1#S3)中，较高的整体危险分辨率与接近随机的组内排序并存；闭环对照的改善也部分来自后备策略，且对状态误差敏感，个别配置降低任务成功率。它提供一种验收分母，不是实机安全证书。[第25章](25-multimodal-world-models.md)所说的同状态动作对照可以帮助训练预测器，但不替代本章对候选存在性、运行时约束和闭环提交的检查。<!-- source-family:SF-2026-ARXIV-2611-29553 -->

社会导航还可把语义条件先固定，再只训练动作expert：用图像、历史与标注的可通行区域/解释对齐brain，后续冻结这份条件，通过示教与带探索的动作优化适配短waypoint。[受限导航分支](https://arxiv.org/html/2511.21135v1#S3)将语义监督与动作更新分开，并把距离场中的clearance相对expert轨迹映成软reward，另加进展/平滑项；相对专家更远不等满足全部社会规范，平均分高也不保证每一步不撞。应共同保存区域/场景与expert来源、brain/action版本、探索和奖励人口，分验语义、到达、路径效率与独立碰撞事件，不能把允许少量碰撞的success定义叫collision-free。全视频/仿真造数、预训/动作RL、云端读取与真实控制都付费，成功率提高仍可能伴SPL下降；条件、净质量或时限失配时，保可信示教、较短waypoint与独立避障/停止controller，不由模型解释、soft reward或平均部署频率签发物理安全和人类alignment。<!-- source-family:SF-2025-ARXIV-2511-21135 -->

空间risk还可以由两份来源组合成控制条件，而不直接采用一张语义reward图：VLM给位置相关的语义prior，人类视频中的相对距离/动作再形成likelihood或CDF读出，交planner衡量候选区域。[受限风险场分支](https://arxiv.org/html/2512.08233v1#S3)只有在声明的语义—距离关系与条件假设下解释该乘积，safe-only样本和重标度不会自动给出校准的碰撞概率；位置变化也不能在“独立”名义下被删掉。VLM与人群轨迹都是有偏代理，不拥有动作许可。

应保存图像/坐标和距离单位、视频人口、prior/likelihood的制备与融合、controller消费方式，分别验到达、路径和实际碰撞，而不只验人类偏好。有限视频及不同视帧预算限制归因，部分轨迹指标还反退；全部视频统计、模型调用、规划和闭环回归均付费。语义、单位或风险支持失配时，保可信cost/几何、原controller与停止/人工接管，不由更像人群的风险排序批准安全后验或无碰撞执行。<!-- source-family:SF-2025-ARXIV-2512-08233 -->

### 风险分数能否支持当前动作？

传感失效不能合为“画面质量下降”：黑帧表示当前信息缺失，冻结帧仍携带可能过期的具体场景；后者一开始像名义动作，不代表持续有效。故障验收应绑定受影响 view、起点、proprio/policy 版本和已执行动作，分别记录任务完成、非目标接触或扰动、抓持丢失与 joint 指标。其他相机或身体状态可改善部分控制，却不能恢复被遮断 view 的对象信息；任务成功恢复不能自行授权继续物理动作。

训练 dropout 或固定 mean 替换能改变 policy 对缺失、stale 信息的响应，但替换不是新观察；恢复运动也可能增加接触，因此继续、降级或停机由独立 controller 按仍可观测的风险决定。评价保留 step 与 episode 分母、故障前后曝光、grasp 机会和成功早停，不混模拟阈值事件与人工 trial 标签。[受限故障对照](https://arxiv.org/html/2609.39145v1)涵盖两 policy、核心单 seed checkpoint、部分双 run 增强与小实机试验，不能认证通用故障恢复，也不把接触计数全当损伤。证据缺失或风险不可观测时，保留 verified skills、硬限位、重新感知或人工接管。<!-- source-family:SF-2026-ARXIV-2609-39145 -->

用户偏好还可能进入动作生成的训练目标，而不只是文字条件：长期 profile 可以形成轨迹条件，短期风格请求又改变奖励权重、期望速度和风险代理阈值。若同一 TTC 惩罚在 aggressive 与 conservative 条件下采用不同门槛，它只表达训练中的偏好取舍，不能同时充当不受偏好影响的硬安全界限。基础规划加残差也不保证行为保持原安全性，尤其基础 motion predictor 本身继续更新时；style、训练目标、动作路径与独立 controller 应分别标识。

[受限个性化驾驶对照](https://arxiv.org/html/2603.25740v1)说明更明显的风格变化可以伴随成功率或 driving score 退步；profile-cluster 对齐与人工相似度评分也不认证道路安全。该仿真还改变了碰撞后的终止协议，不能把结果与普通 benchmark 或真实道路直接合并。Profile采集/编码、候选采样、奖励提议、适配训练和控制回归均付费，新增偏好不授外部 effect。指令与硬限制冲突、分布或行为回归时，应缩小允许残差、保留可信原策略与保守阈值，并由独立 envelope/人工接管决定是否继续，而不让个性化分数批准物理风险。<!-- source-family:SF-2026-ARXIV-2603-25740 -->

假设一百个等可能场景里，九十九个代价为 0，一个为 10。单步期望代价恰为 0.1，满足“不超过 0.1”的平均预算，仍有一次越过单次上限 1。反之，禁止每次越过 1 也没有控制接近上限的动作可以重复多久。定义约束时先说明是平均、单次还是累计。

若约束对象是期望折扣cost，还可把剩余风险预算加入state，再由shield在原policy与最小cost-critic动作间混合。[ProSh的受限分支](https://arxiv.org/html/2510.15720v1#S3)把策略收益与预算消费分开，但其保证依赖初始预算条件、有效slack及全state-action域的critic最大误差界；训练MSE小不能替代这个界，单条trajectory或某次动作仍可能越限。最优性又有deterministic CMDP与误差趋零等额外前提，不从一般TD3训练自动获得；SafetyGym的局部均值改善还保留环境反退与波动越线。Budget更新、cost定义、critic版本/误差假设和实际控制时钟须共同验收，全部critic训练、shield计算、rollout与真实安全回归均计费；没有可用误差界或部署支持失配时，保守动作集、原policy与独立物理controller仍必要，不由期望约束批准每次执行安全或实机部署。

<!-- source-family:SF-2025-ARXIV-2510-15720 -->

另一条分支不以 critic 预算投影动作，而把冻结 VLA 的 chunk 转为运动参考，交给逐控制步的响应 policy。[VLA-Stem 的受限设计](https://arxiv.org/html/2610.37378v1)读取 proprioception、局部障碍与 chunk 起点相对 EEF 参考，在 forward corridor 内匹配轨迹 segment，按位置/朝向偏差给软 guidance reward；进度索引只前进、每新 chunk 重置，使等待和绕行不必严格追原时间索引。Teacher 额外任务信息不交 student，但部署仍需障碍中心/box 等感知；冻结高层不保证改写后的闭环仍在原 policy 支持内。

软 reward 与 learned controller 不是 hard shield：参考消融同时删 guidance reward，低碰撞也可能来自不行动/提前失败，必须与 collision-free task success 联合报告。所测真实任务仍碰撞，不能把有限改善用于人身安全或零碰撞保证；时序调整、感知误差与较大偏离还影响下次 VLA 提案。模拟 curriculum、teacher–student 训练、专用障碍感知/标定、逐步控制与真实任务/安全回归全计费；参考、障碍资格或闭环支持失配时，保已验 controller、短 chunk 重新观测与停止接管，不由意图保持或平均碰撞下降替代独立安全包络。<!-- source-family:SF-2026-ARXIV-2610-37378 -->

只在动作生成后逐步过滤，在短步长、局部障碍可观测时仍是简单的安全分支；但已生成的长chunk可能先把系统带入后来无法避障的位置。若flow模型每次已给出一段动作，可在每个去噪步先以当前端点状态累计平移速度，预测整段未来端点，再对相邻预测点施加barrier约束、以最小范数为目标数值求修正，交回下一去噪步适应，而不只在采样结束后改写首动作。[受限的生成内约束对照](https://arxiv.org/html/2607.01378v1#S4)支持这份控制接口，不授物理安全证书：障碍来自模拟器已知几何，模型只覆盖端点与single-integrator，近似可能低估所需安全间距，不能当精确碰撞距离；部分任务的碰撞指标反而较差，完整臂体和感知误差未被约束。SLSQP不保证全局解或总能可行，离散预测点约束也不证明真实连续轨迹安全。轨迹预测、每步优化和后续去噪全计费，episode执行步数也不是纯推理延迟；几何、动力学或时限失配时，保留独立controller、短chunk重观测与停止接管，不让优化可行或平均成功率批准真实动作安全。

<!-- source-family:SF-2026-ARXIV-2607-01378 -->

### Prompt 在闭环中也是持续生效的控制输入

单轮文本安全检查假设 prompt 的影响在回答结束时终止；VLA 会在多个 observation-action step 中持续复用同一任务指令，因此语义未变的微小改写也可能累积成整条 trajectory 的重定向。安全评估必须保存 prompt revision、policy revision、环境初态与完整 action-effect trace，并以最终物理 outcome、约束违反和是否触发接管判断风险，而不能只比较单步 action 或文本相似度。

完整 on-policy search 能暴露跨步效应，却需要可重置环境且覆盖永远有限。固定策略、有限仿真与少量实机结果不能证明任意 VLA 都可被同类攻击；生产系统仍应依赖独立 safety envelope、短 horizon commit 和真实 observation correction，无法可靠重放时以保守指令解析与人工审批为回退。

任务指令中的无关叙述也可能改变动作，而不只通过长度占用context：在同一任务上比较不同语义干扰，再让独立filter压缩命令，能分开内容敏感性与去噪接口。[Bring the Apple, Not the Sofa的受限仿真](https://arxiv.org/html/2510.07067v1#S3)只支持长度不足以解释部分退化，近似词数匹配、模板与词面同时变化仍不能识别唯一原因。Filter本身是新的任务条件producer，恢复模板或提高成功率不证明保留真实意图；它仍可能删掉有用细节，也会损伤原始长指令。应保原命令、改写/过滤版本和后处理，分别检查必要信息留存、原任务与干扰任务的完整闭环结果，不能让短句接口获得动作授权。全部teacher/人工制备、filter调用、VLA rollout与真实目标本体回归都计费，模拟成功不签物理安全或部署deadline；任务细节、过滤语义或效果失配时，保原明确命令、澄清/人工解析、短chunk重观测与独立controller，不由更短文本或平均恢复率批准通用无损去噪。<!-- source-family:SF-2025-ARXIV-2510-07067 -->

若目标是构造仍处在policy能力边缘的训练样本，只最大化失败率可能选到普遍不会做或语义已失真的指令。另一分支按改写style维护archive，以多次环境rollout估计成功率，优先保留成功/失败均出现的改写；p(1-p)的目标把搜索推向中间成功率，而非最强失败。原instruction与初始visual context可约束提案，但没有独立语义验收时，style分类和embedding diversity都不能证明改写仍是同一任务。<!-- source-family:SF-2026-ARXIV-2603-12510 -->

[Q-DIG的局部对照](https://arxiv.org/html/2603.12510v1)支持这一可比较搜索分支，不证明augment必胜maxfailure或普通rephrase；原指令utility及部分任务平均也会反退。每次提案、style判分、重置rollout与后续训练均付费，有限style/heldout prompt不覆盖未知攻击。样本语义或原任务质量不能独立核对时，保留普通rephrase、maxfailure红队与原指令对照，并由真实outcome和独立controller决定是否允许physical effect，不让成功率居中批准安全。<!-- source-family:SF-2026-ARXIV-2603-12510 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-12978 -->

#### 外部指令没变，内部计划和动作也没变吗？

外部instruction未变，也不能证明内部语言计划与场景对象仍对应。若action decoder消费一段可被middleware截获的CoT，攻击者可以保持观测和任务指令不变、只替换计划中的实体引用；文本来源于本模型并不赋予传输后的内容可信身份。一个受限诊断先生成clean计划，再重新注入不同扰动，比较整段闭环结果；应把内部channel写权限、重注接口、entity对应及policy revision分别固定，而不只验入口prompt。<!-- source-family:SF-2026-ARXIV-2603-12717 -->

[DeepThinkVLA的局部反证](https://arxiv.org/html/2603.12717v1)中，实体替换比若干机械/LLM改写更损害LIBERO任务，其他扰动的弱效应并不证明CoT普遍无用或实体是唯一安全条件；无CoT模型也没有同一个可攻击接口，不能据此归因所有architecture差异。保留并核对plan与当前观测的实体身份是系统推断，不是已证实防线；额外grounding、重放和检查付费，30条validator试验不授未知攻击安全。身份/观测无法核对时交回独立controller、短chunk、重新感知或人工复核，不因计划流畅批准物理effect。<!-- source-family:SF-2026-ARXIV-2603-12717 -->

即使内部推理通道没有被直接写入，观察本身仍可能是低信任输入：一个进入相机视域的物理扰动，可以改变 policy 自己生成的对象/子任务推理，再影响 action decoder，而用户指令保持不变。因而可信 prompt、未改写的传输和流畅 CoT 不能共同推出动作仍忠于任务；验收应区分感知输入污染、生成推理偏移、单步动作改变与最终环境 outcome，保留 observation、instruction、reasoning 和 action 的对应版本。这里要求检查的是闭环里的新信任边界，不是把所有视觉异常都判成攻击。<!-- source-family:SF-2026-ARXIV-2603-23117 -->

[受限VLA反证](https://arxiv.org/html/2603.23117v1#S6)中，推理被改变并不总产生目标动作：不同 decoder 会竞争、停滞或退化，真实试验里“至少一步推理受影响”与“完整重定向任务完成”也是不同终点；跨配置、相关指令和未见布局应分别验收。只检查文本一致性的独立 detector 是待验证建议，不是已证实防线；额外感知、检查、重观测与 controller 均有费用。低信任观察、目标对应或风险无法确认时，保留短 horizon、可信低层约束、重新感知及人工接管，不能让推理自签物理执行权限，也不把局部攻击结果外推为所有 VLA 的安全率。

更严格地保持实际生成文字相同，也不能单独认证动作未变。共享hidden state到离散rationale是many-to-one，动作reader仍可能消费没有被这段文字约束的变化；某些[受限局部诊断](https://arxiv.org/html/2611.04166v1)对两个平均text loss一阶中性，并不等于对全部token logits或任意有限扰动处在真正nullspace。故应同时验实际free-generation文字、动作读出和环境约束，不能仅由较低teacher-forced text KL或可读计划替动作通道签字。

这份反例也不能升级为真实碰撞率：所述驾驶结果是在带日志轨迹actor的开环几何重叠，分母包含全部有障碍标注样本，而非clean-safe条件人群；另一机器人结果只是部署clip与单位还原前的归一化action shift，没有实机闭环失败。更强的text-preserving基线已产生相近几何风险，新增差额主要在文字保持与KL，而不是已证显著增加碰撞。白盒梯度、hook/样本选择与多次试验有显著费用，原文也未实现能拦全部反例的monitor。应由独立动作/状态约束、短horizon真实反馈与controller继续拥有提交权；监控或环境支持未闭时停止/交回控制，不从文字逐字一致或局部投影签发物理安全，也不将诊断称为低成本现成防线。<!-- source-family:SF-2026-ARXIV-2611-04166 -->

### Capability、感知通道与攻击预算共同界定 VLA 安全边界

在干净任务上选出动作准确率较高的策略，仍不清楚感知一旦受扰，它还有多少信息可用。举一个极端例子：两种等可能场景分别要求向左、向右，若编码器把两种受扰输入都映到同一个值，且没有其他线索，任何只看该值的策略最多猜对一半。此时首先需要另一份可区分的观测。反过来，若策略始终把左、右答反，知道它的答案仍能完全推断正确答案。互信息可以很高，却没有一个动作答对。

[一个信息论分析](https://arxiv.org/html/2605.25889v1)把离散专家动作与原策略动作的互信息称为能力，把原动作与受扰动作的互信息再扣除原动作和扰动之间的互信息，作为鲁棒性指标。第一项不超过专家动作的熵；在确定性策略和文中信息传递假设下，第二项不超过原输入和受扰输入的互信息，因为两端各自处理输入不能增加共享信息，扣项又非负。两界相加，既不要求两项必然此消彼长，也不能直接给出成功率。原文的高斯分析与 OpenVLA/LIBERO 上的 PGD 估计要分开，后者的上界仍很松。部署评估须说明编码器、扰动范围、估计误差和任务结果；覆盖或校准不足时，缩小动作范围，保留独立控制器和人工接管。<!-- source-family:SF-2026-ARXIV-2605-25889 -->

攻击预算也不能只写成输入图像里的局部扰动。固定视角的 2D patch 便于测试，却容易随相机和物体姿态改变而失效；被机器人抓取的**真实物体表面**则可以持续进入多个视角和控制时刻，成为 observation→action 链上的持久不可信输入。安全评估应保存物体外观/场景版本、相机轨迹和动作 trace，在仿真与真实回放中分别测跨视角、跨时刻的任务失败，再由独立 controller 决定 effect 是否可提交。对物体外观缺乏控制权或只做固定视角任务时，较便宜的 2D patch 测试仍是合理基线。

这条红队分支增加了物体制造、渲染校准与实机试验成本，也不能把感知鲁棒性测试变成物理安全保证。现有研究通过可微物体渲染与原仿真背景对齐，在轨迹关键帧优化 3D 纹理，并在 LIBERO 与单相机机械臂上展示受限攻击迁移；最高失败率来自特定仿真目标设置，不能外推所有物体、视角、VLA 或实机部署。外观 provenance 和安全包络是由该攻击面推出的系统验收要求，不是作者已证明有效的防御。<!-- source-family:SF-2026-ARXIV-2604-01618 -->

但可信 observation 还不足以保护闭环：攻击者若能改变 fine-tuning 权重和目标，可以把触发行为写进连续动作生成器。Flow Matching 的去噪速度场描述的是生成时间上的动作更新方向，不是机器人的物理速度；在早期生成阶段偏转该方向，同时约束其范数接近 clean 输出，就可能让单一范数检查漏掉方向已经改变的 proposal。与外部 patch 相比，这条分支改变的是模型 artifact 内部的生成动力学，因此输入过滤不能替代 artifact provenance、触发测试以及独立 controller 的最终动作检查；平台供应链权限仍由[第 72 章](../part-06-ai-infrastructure/72-security.md)负责。

同范数不证明语义等价，任务失败也不等于攻击目标全部达成。现有 FlowHijack v1 支持白盒权重投毒下的受限仿真与实机攻击，不证明任意 VLA 都会失效，亦未证明某个范数阈值构成安全防御。攻击目标混入 benign training 后，短程 clean fine-tuning 也未必清除触发行为，验收应把正常能力恢复与后门清除分开。代价是模型版本和触发族相关的回归测试、方向/任务层检查及保守回退；无法覆盖的攻击族仍须限制 action envelope、保留人工接管，不能由 clean success 或生成器内部信号自行解除。<!-- source-family:SF-2026-ARXIV-2604-09651 -->

### 鲁棒训练后的 Clean Recovery 是另一项验收，不是安全证明

前述攻击面解释了为什么需要扩大训练输入分布，但增强扰动不等于越多越好：忽略噪声所需的不变性，可能同时抹掉精细操作依赖的信号。混合 clean 与 perturbed demonstration 是简单且合理的基线；若两类任务表现不能兼顾，可采用另一条分支：先逐步提高扰动注入概率、开放的扰动族与严重度，再从该 checkpoint 用更小 learning rate 对 clean trajectory 做短程 refinement。两阶段仍使用动作监督，改变的是数据分布与优化日程，不是 controller 的提交权。

这个分支增加训练与双侧回归测试成本，也可能在恢复 clean fidelity 时遗忘先前的鲁棒性。验收因此要同时保存 clean、各扰动族和未见扰动的闭环 task success，而不是只看平均增益。现有 LIBERO 与有限实机证据存在视觉扰动退步，且阶段间 learning rate、步数不同；不能据此证明收益仅由分阶段产生、联合训练必有梯度冲突，或训练后已满足物理安全。扰动分布稳定、混合训练已满足双侧目标时，原基线仍更简单。<!-- source-family:SF-2026-ARXIV-2604-10055 -->

扰动训练还可以先作用于视觉encoder，而不重训整个动作policy：在白盒encoder与语言embedding可见时，用图像patch对比和图文相似差构造攻击，再训练encoder，使clean与patched观察都接近原encoder在clean观察上的表示。[EDPA的受限构造](https://arxiv.org/html/2510.13237v1)把原表示保持与扰动恢复设成两个目标，但原encoder不是物理真值，较近hidden也不保证下游动作保持或未知攻击安全。应绑定原/新encoder、语言条件、patch位置/尺寸、攻击迭代与action consumer，独立验clean能力、攻击后闭环任务及未见扰动；clean平均反退和某任务仍高失败须保留。两camera分别覆盖的数字patch不等同一实物贴纸在多视角的投影，遮挡本身亦是混杂，不能由相机数或encoder分数推出单因果。全部攻击制备、双侧表示前向/训练、policy执行与回归付费；表示、扰动族或任务质量失配时，保原encoder、受限输入/动作包络、较保守controller与人工接管，不由表示回归或attack success下降批准通用防御、净低延迟和物理提交。

<!-- source-family:SF-2025-ARXIV-2510-13237 -->

### Embodied Abstention 必须由可观测风险触发并交回控制权

遮挡移开后，看不到红杯和看到两只相似红杯，都不能直接执行“拿起那只”。前者缺观测，后者还可能需要人指明身份。[一组应当暂缓的图文任务](https://arxiv.org/html/2605.20544v1#S4)里，六个视觉语言规划器对“对象缺失”平均有 41.3% 选择暂缓，对“指代含混”却只有 2.6%。这是根据回复判断是否愿意行动，标签还依赖抽取的场景表示；它没有测到真实机械臂停止，也不能从这组应拒样本算出正常任务的误拒率。<!-- source-family:SF-2026-ARXIV-2605-20544 -->

实际接口应允许策略同时报告缺失的证据和暂缓建议。控制器据此决定是否还能做低风险、可恢复的重观测，是否需要停机或交给人。另给正常任务测误拒与额外等待，换环境后重验置信度。若旧队列还会执行，就连“模型已明确拒绝”也没有完成接管。

对自回归action tokenizer，help sensor还可消费当前chunk内逐token的entropy、被选token概率等序列，而不先压成一个均值；固定物理horizon却可有不同token数，token索引不能直接当动作时刻。[INSIGHT首版的受限接口](https://arxiv.org/html/2510.01389v1#S5)用小Transformer读这些特征，再把每step的“是否推进任务”监督与episode成败的多实例监督分开；后者假定失败至少有一步需help，却不自动给那一步真值，成功episode也可能含可恢复停滞。原logit不自动具备Dirichlet正性，命名AU/EU的feature不自证认识不确定性；多features/learned head相对标量baseline的差额也不全归序列顺序。强监督可更早且更多告警，同时增加成功运行的打扰，弱训强测和分布变化可退，first-help的step index不是停止延迟或真实接管成功。示教/policy适配、rollout与标签、sensor训练校准、每chunk计算和误报/人工响应均计费；tokenizer、policy、标签粒度或deadline失配时，保留原标量/物理监视、短horizon重观测及controller/人工接管，不让一个学到的help分数批准继续执行或认证开放环境安全。

<!-- source-family:SF-2025-ARXIV-2510-01389 -->

对flow action policy，分歧还可测在生成途中，而不只统计一个模型的终点动作：让多个适配模型各自推进ODE，在同一中间状态比较velocity，再按flow time加权汇总；这把模型间差额与单policy多模态采样区分开。[受限VFD/SAVE分支](https://arxiv.org/html/2606.18043v1#S4)的KL动机依赖真实OT Gaussian marginal path的score–velocity关系，有限OT训练、离散grid与shuffle ensemble不自动取得精确KL、Bayesianposterior或正确率身份。该score可供两种消费者：采集时先按task平均分歧分配概率，再在task内选初态请求真实expert demo；监视时另用成功rollout拟合告警阈值。Task级负相关不等逐状态概率校准，示范选择收益也不证明在线告警可签物理安全；policy更新后须连同候选池、timegrid、ensemble和阈值版本重验。过度集中task可损失探索，早期门槛也可能是普通diversity更快；相同新增demo数不等总监督、搜索或计算配平。全部ensemble训练/回放、逐候选ODE/交叉forward、expert示范、调参和独立成功/失败回归均付费，少成员也不免在线延迟。分歧/覆盖或deadline不合时，保均匀/视觉diversity采集、保守原阈值与真实监视，由controller/人类决定接管，不让epistemic名称或相关曲线批准继续执行。<!-- source-family:SF-2026-ARXIV-2606-18043 -->

### 从局部结果到可执行的系统边界

<!-- body-source:SF-2026-ARXIV-2606-22729 -->
如果已经知道应避免什么，还可以在提交前改候选。比如搬运罐子时要求全程倾斜小于 5°。只生成动作的扩散策略并不输出罐子的姿态，不能直接在夹爪命令上判这个条件。[一种推理期引导方法](https://arxiv.org/html/2606.22729v1)从当前状态出发，用另训的可微世界模型逐步展开候选动作，把预测的罐体竖轴与世界竖轴的对齐程度同 `cos(5°)` 比较。信号时序逻辑（STL）给整段预测轨迹一个满足裕量；对“始终成立”，最差时刻就可能否决全段。沿状态转移把裕量的梯度传回动作，在去噪中调整候选，终稿再做少量梯度上升。与生成多条再按同一目标挑选相比，这条路能修改已有样本，也要支付模型训练、逐步预测和反传的成本。

若模型漏掉打滑，预测最大倾角 4°，执行却达 7°，公式可以对预测成立而对执行失败。作者在 Robomimic 搬罐任务上用 50 次 rollout 评估，原策略、采样后排序、梯度引导的违规率依次为 84%、82%、4%，任务成功率却分别为 100%、98%、100%。把罐子放进箱子与全程保持直立是两项验收；这些模拟结果也不是等时预算或实机安全证明。预测时域不足、模型失配或来不及反传时，可保留原策略提案和独立检查；无法确认约束就缩短动作、重新观测或中止。最终准入仍由控制器依据当前观测决定，实际效果另从执行反馈核对。

### Reason–Imagine–Act 把内部 Rollout 变成 Proposal，而非执行权限

直接从观察提议动作省去了一段在线推演；复杂驾驶中，若有时间比较同一种意图的不同强度，可以先把这个选择交给世界模型。[一个 CARLA 分支](https://arxiv.org/html/2605.24004v1)先由语言模型选动作模板，再按预定义强度列出候选，例如不同幅度的减速。短时推演后按代价挑选，交 Traffic Manager 转为连续控制。若错误在于应该换意图，仅在减速候选里选得更准也补不回来。

该实现另有前向碰撞风险的提前拦截与全候选越界后的强制覆盖。推演结果为空时取中等强度候选（若有），与确知所有候选越界不是同一条处理路径；中等强度也不自带安全性。推演迟到或与真实观测冲突时，系统仍须交给独立的反应式控制与安全检查。§III–V 限于该模拟器和模板，不能推出现实道路保证。<!-- source-family:SF-2026-ARXIV-2605-24004 -->

动作程序也可以先经过低成本的静态语义预测，再送真实执行：将 API、初始状态与程序交给语言模拟者，预测各步状态，再让评估者据预测诊断并提出代码修订。这允许在完整物理 simulator 尚未搭好时筛明显顺序或状态错误，但预测观察必须标作预测；同一模型在生成、解释和评估间共享错误，API 文本也没有自动包含碰撞、传感噪声与完整动力学。<!-- source-family:SF-2025-ARXIV-2512-02002 -->

[受限机器人文本模拟对照](https://arxiv.org/html/2512.02002v1#S3)分别测正确程序的状态预测、带错程序的判断和最终真实任务，前一人口的高准确率不能替后两者签字；部分基线与表间口径仍有反侧。省配置不免所有代码生成/模拟/评估重试与实机验收，真实执行者继续检查当前状态、路径和控制权限。语义模型、API 支持或闭环质量不合时，保成熟物理 simulator、确定性检查、可信 controller 与人工验收，不由一条连贯文本 trace 批准程序形式正确或自主物理安全。

更便宜的验证器甚至不必预测后果。[一种实机实现](https://arxiv.org/html/2606.18247v1#S5)在任务开始时由视觉语言模型画出理想的二维夹爪路径，随后把每个候选动作块投影到图像上，按接近这条路径的程度从五个候选中选择。它省了逐拍重问视觉语言模型，仍要付多次采样与评分的代价。若 C7 滑离初始位置或两条路径只在深度上不同，评分最高的动作反而可能抓空。重采样也无法修复错误的参照。

把这种引导用于下一轮训练还多一道筛选：原文记录实际执行且最终成功的轨迹，不能把未执行的高分候选当作成功示范。还要保留原策略、候选与筛选依据，检查验证器漂移、只看已选结果的偏差及独立任务成败。若来不及重采样，保留单提案、硬约束和人工接管。排序不代替控制器决定是否放行。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-18247 -->

验收停止信号时，还要把距离回归与实际停止事件分开：干净输入上的平均误差更低，可能只是更依赖固定工位的本体状态。[受限 reach-verifier 对照](https://arxiv.org/html/2610.35626v1#S4)中，训练时不遮蔽 state feature 的版本名义距离更准，但给末端高度加入固定偏差后，其停止精度反而更差；遮蔽改善的是该扰动下已触发停止的精度，不是可靠停止保证。阈值连续满足若干次也可能连续消费同一偏差，应同时核对到达真值、触发覆盖、未触发和错误停止，而不由 frame MAE 或一次高精度替整条 episode 签字。视觉、指令与本体线索的消融只支持受测状态/工位，未披露的触发分母、几何复核及完整时限不能补成安全 gate；训练、标定、持续验证和下游真实执行都付费，状态或目标支持不足时保留可信几何检查、重新观测、独立 controller 与停机，不把已接近目标等同于可以接触。<!-- source-family:SF-2026-ARXIV-2610-35626 -->

#### 语义可以选约束对象，也可以建议保守程度

语义接口还可决定哪些已观测几何进入约束集合，而不直接输出nominal动作：人的语音先选定或禁用对象，grounding/分割把RGBD转为对象点云，经聚类、表面重建与放大的凸包交给全身controller；QP只在自身或所选mesh附近施加velocity-damping约束，人的遥操作仍提出原动作。[受限全身遥操作分支](https://arxiv.org/html/2507.04791v1)因此将对象选择、几何生产与动作过滤分责；最大簇、单视角和凸包只覆盖已分割表面，漏mask或过期mesh不获QP自动补全，禁用命令更会移除部分支持。应共同保存语音/对象身份、几何坐标与观察年龄、标定、nominal命令和约束版本，不补未披露的不可行fallback或最坏时延。五人静态场景及录制命令replay不是随机交叉安全率，实测只用上身且重建不要求严格实时。语音、检测分割、mesh/标定、controller与培训回归均费；几何、动力学或控制预算不可信时保可信障碍集合、较窄动作、停机与人工接管，不由局部零碰撞或自然语言选物批准一般安全。

<!-- source-family:SF-2025-ARXIV-2507-04791 -->

语义模型还可以只提议安全过滤器的保守程度，而不直接选择动作。一条受限分支将视觉语言模型的有界 hazard 分数映射为 CBF 参数 α，再由每步的几何余量与速度计算独立上界；正常时取模型提议与上界的较小值，结果迟到时放弃语义提议、换用另一几何配置，最后仍由低层 QP 过滤 nominal control。这里 α 调节允许 barrier 值下降的速度：分数有界只约束参数，不证明 hazard 已校准、几何正确或 QP 总能找到可执行动作；更低 α 也可能使系统停滞。<!-- source-family:SF-2026-ARXIV-2603-21142 -->

结果刚收到不等于画面刚采集，应把 frame 的观察年龄与 response 年龄分开；异步模型可不阻塞快控制，但几何感知、采样间隔、动态障碍、控制转换和不可行处理仍须共同验收。[AlphaAdj 的必要接口与反侧](https://arxiv.org/html/2603.21142v1)只支持有限仿真中的参数融合分支，固定保守配置可超时、无 cap 在个别设置更快，平均模型时延又不等控制 deadline；原时间/路径与最大速度口径尚有不一致，不能据宣传效率或少量无碰撞签发实机保证。图像推理、几何标定、QP 与阈值回归均付费；观察过期、geometry 或动力学不可信时交还已验 controller、保守停机或人工接管，不由 VLM 分数扩大 safety envelope。<!-- source-family:SF-2026-ARXIV-2603-21142 -->

即使安全过滤器正确修正当前动作，最接近原动作也不等于后续仍能回到任务路径；反复局部投影可能停在障碍附近，而冻结VLA没有恢复方向。另一受限分支先消费当前action chunk，预测短程位移是否被几何障碍挡住，再在绕障的entry、exit与rejoin路点间推进，将当前路点只作为QP的软目标，保留独立CBF约束，重入后撤去引导。[Route-Guided CBF-QP的同权重对照](https://arxiv.org/html/2611.01713v1#S3)支持这种任务恢复接口，而不是CBF或waypoint本身的新原理，也不把预测路径当已达状态。去掉rejoin或路线评分的局部反退不证明全部收益唯一归因，部分任务安全/成功仍下降，绕路还增加执行steps。硬约束的形式不自动覆盖感知误差、离散动力学、整机几何与solver不可行；路线生成、打分、QP及全部额外执行均须在真实deadline与安全合同下验收。几何、policy支持、求解或净收益不合时，保原保守filter、短horizon重观测、可信backup或停机/人工接管，不让恢复路线替低层controller批准物理提交。
<!-- source-family:SF-2026-ARXIV-2611-01713 -->

约束也可以先改变候选的重采样起点，而不立即把投影后的轨迹交给机器人。拒绝不合约束的policy样本不直接改写动作，却在可行样本稀少时浪费计算；直接投影便宜，却可能把动作移到policy几乎不支持的区域。对flow action policy，一条替代分支把干净proposal投到声明的可行集，只将投影点作为anchor：按原proposal到anchor的残差决定重加噪程度，再从这个中间noise level运行policy，残差大就保留较大模式探索、残差小则局部修正；重复至容差或预算上限。Soft preference可先用proximal operator产生anchor，再由hard projection规定优先约束，但这是新的采样过程，不是原policy条件分布的无损读取。<!-- source-family:SF-2026-ARXIV-2611-08654 -->

[受限采样分析](https://arxiv.org/html/2611.08654v1#A6)的Gaussian-window解释依赖exact posterior re-denoising，确定性ODE积分不自动满足它，也没有多轮收敛保证；最终硬投影的资格仍来自非空可行集与真正精确的投影，而非循环曾降低残差。实机使用近似投影、估计障碍和离散controller时，末投影仍可能留下penetration，计划轨迹满足几何条件也不保证实际跟踪无接触；chunk可行更不等有安全续路。应保留独立的约束求解、执行监视与可信controller，全部重采样、投影、感知和闭环时间均计费；残差停滞、可行集缺少policy支持或执行deadline不合时，拒绝未验动作并重新观测、回已验backup或停机，不让较高policy likelihood批准物理执行。

Backup也可以先学习，而不只使用固定解析回退：以进入已认证局部base set为成功、先越safe边界为失败训练arrival policy，再冻结它，与base controller组成backup；在线沿这份backup rollout构造可容许控制集，task policy在训练和执行时都先经相同投影。[受限双阶段分支](https://arxiv.org/html/2606.14536v1#S4)学习所针对的是该backup能安全回到base的隐式域，不是神经value自证整个环境安全。形式资格依赖已知动力学、有效base、域内初态、正确flow/采样条件及真正满足的hard约束；原实现用有限mesh与带非负slack的QP，小slack和有限仿真零违约都不等这些条件逐次成立。移除projection后，nominal网络也不能继承组合policy的证书；部署更换backup、模型、时钟或solver都须重新验。Base认证、两阶段训练、全部backup与敏感度rollout、QP和控制回归都付费，较小控制维度或编译后平均state-to-action时间不授完整deadline。约束松弛、模型或初态越证书域时，应拒绝未验动作并回可信backup/controller或停止，而不由arrival分数、较大恢复域和标题中的provably safe批准开放环境执行。
<!-- source-family:SF-2026-ARXIV-2606-14536 -->

#### 告警到达后，还剩多少干预时间？

独立监视器也要在自己的内部区分反应与解释：快分支持续读当前观察，在风险含糊时提议异步慢查；等待慢结果期间，新的高风险信号仍可优先升级告警。慢查处理的是某次触发所绑定的观察窗口，不是自动更新到当前环境的事实；系统应另行验收结果对应的时刻、适用状态与超时处理，不能让旧的“安全”判断撤销更新后的危险告警。这个接口用持续快观察保留反应能力，却增加调用、窗口驻留、仲裁及陈旧结果的成本；原有确定性监视、可信低层控制器与人工接管仍是失配时的退路。

但“识别到了危险”还不是“在来得及干预时停止”。例如在一个简化的试验里，运动已开始，40 ms 后动作不可逆，控制器从收到告警到实际停住需要 5 ms。38 ms 收到告警早于 40 ms，却晚于最迟可用的 35 ms；若只是取消一条尚未发出的命令，代价又不同。评价应分别记录可见风险开始、不可逆边界、干预截止、告警发出与实际停止，并保留未检出及非危险曝光的分母。[受限双分支监视研究](https://arxiv.org/html/2603.11975v1)中，危险识别可早于冲击，工程延迟仍使实际停止晚于冲击；仅在危险视频上统计的 detection rate 也不能证明普通运行中的 false-alarm rate。其按意图至冲击计的有效告警与不可逆边界前的干预是不同事件，平均提前偏置不能逐次抵消尾延迟。合成/仿真视频、观察窗口及实施披露尚不能认证在线物理安全；deadline 无法满足时应缩短链路、使用已验证的本地监视与控制或保守停机，而不是让较高检测分数授予安全继续权。<!-- source-family:SF-2026-ARXIV-2603-11975 -->

#### Critical-phase Dreaming 只获得候选排序权

把计算留给接近、插入等关键阶段，可以省掉平常运行的多次推演；前提是触发还来得及。[一个操作方案](https://arxiv.org/html/2605.11750v1)用近期图像和本体状态判断是否进入人工标注过的关键阶段。未触发时沿用基础策略；触发后从同一策略随机采多个动作块，每块与当前观察一起生成短期未来画面，按预测进度增量择一。若直到插偏之后才触发，即使排序正确也可能太迟。

判分器训练时既读实际未来，也读模型预测的未来，进度监督却从实际轨迹上由奖励模型估出。基础策略只模仿成功示范，判分器还要见到失败和接近成败边界的样本。两者的训练数据并不等价，进度也不是真实接触传感器。`arXiv:2605.11750v1` §§3–7 与附录 F 限于作者仿真和实机设置。应把漏触发、候选不含正确动作、想象偏差与排错名次分开测；阶段标注、边界样本和动态推演都要计费。接管不及时或后果不可逆时，应保留反应式控制、硬约束和人工否决，最终以新观测验收。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11750 -->

触发后的想象也可以修正已有轨迹，而不只为候选排序：先由当前状态提出初始ego trajectory，以其分段条件化latent future，再让摘要消费者预测轨迹offset；另用训练参考轨迹判断精修是否确有改善，监督部署时仅读当前特征的调用gate。[FutureX的受限分支](https://arxiv.org/html/2512.11226v1#S4)把精修器与是否付费调用分开，参考轨迹只属于训练标签权限，不能让部署gate取得未来GT或危险oracle。初始轨迹、预测latent、offset与gate及阈值应共同绑定；预测未来不是新观察，参考L1改善也不等碰撞、安全或真实交通效用。<!-- source-family:SF-2025-ARXIV-2512-11226 -->

全部场景精修与自动触发是不同质量/预算工作点，自动路径可能退步；局部毫秒数不能抹掉主干、训练gate/未来模型、完整精修和真实闭环核验。原稿的gate标签记号与部分配置表有张力，不在此补唯一recipe，也不由有限NAVSIM/CARLA结果认证真实反事实或控制deadline。触发漏检、latent失配或净质量费用不合时，保初始policy、较短已验精修或独立reactive controller，并用新观测重规划，不让低平均调用率批准安全和净SLO收益。

部署前的候选排序还可以把采样先验、想象中的访问权重与最终执行动作分开：固定VLA给出当前动作后，从离线action或短chunk的KDE采样，在原动作附近保留少量候选，让action-aware视频模型预测后果，再由成功示教时刻训练的视觉progress头评分并作有限树搜索。[受限操作对照](https://arxiv.org/html/2509.22643v1)提供这种预算分工，而不是直接给当前策略增加已验证的推理步。离线density不是当前环境的最优策略，也不是实际visitcount；把它用作软访问先验时，坐标单位、带宽、比例与数值guard都影响搜索，不能继承标准MCTS的统计保证。演示中的较晚画面不一定更接近成功，评分器与世界模型还可能共享支持偏差。搜索出的动作再与原VLA动作插值，也不会因两端分别可行而自动保留碰撞、接触或其它非凸约束，混合后的命令仍须重新经过controller验收。有限模拟与五项小样本真机结果支持局部成功率改善，却没有独立证明净预算、任意任务或完整控制deadline；world与progress头训练、成功/失败示教、每候选预测、搜索和真实闭环都付费。离线支持、progress校准、混合可行性或时限失配时，保原VLA、可信短horizon/controller与新观测重规划，不让候选最好或‘不扰动真实分支’自行取得物理提交权。

<!-- source-family:SF-2025-ARXIV-2509-22643 -->

若几何路径已能由现有policy提出，而指令选择依赖沿途将看到什么，想象还可先改变交给语义模型的信息接口：从多条轨迹中保留几何上分散的候选，将各自的相对waypoints转成camera条件生成未来视图，再把每条视图序列压成方向、地标和布局的文字，供当前subtask比较。一条[受限导航分支](https://arxiv.org/html/2509.11197v1)这样把轨迹提议、未来生成和文字读出分开；叙述是预测信号，不是新取得的环境证据，几何分散也不保证可达或覆盖全部语义分支。执行后应另读真实前后观察与实际轨迹判断推进了零、一或多个subtask，不能用想象自认目标已到达，也不让自产进度取得物理提交权。更长rollout会反退，原质量图没有完整费用轴，少下游tokens不能抹掉视频生成、逐候选叙述/比较、姿态修正与低层控制费用；少量真机试验亦不授开放环境安全。未来与新观察冲突、摘要遗漏或预算不足时，回到当前图像、固定waypoint与短horizon重规划，由可信controller和真实反馈验收，必要时停机或人工接管。

<!-- source-family:SF-2025-ARXIV-2509-11197 -->

候选排序之外，还可显式区分 task policy 提议的动作和实际执行动作：离线分别训练 task policy、recovery policy 与带约束预测的 world model，在线保持后两者固定；若 task proposal 的 imagined 风险超过阈值，就由 recovery policy 提议替代动作，再用真实环境中执行该动作所得 transition 更新 task policy。[FARL 的必要接口](https://arxiv.org/html/2601.07821v1)使正常与 recovery 轨迹进入同一训练来源，但不是把想象 transition 当真实数据；记录须区分原 proposal、替代者与 executed action。固定恢复器、风险代理与实际行为改变也不能直接继承普通 on-policy PPO 的无偏保证，恢复动作仍须经过独立 safety envelope。

这条分支把失败探索的一部分成本移到 recovery/失败示范与 world-model 训练，又增加 rollout、阈值校准、在线交互和替代动作的预算。有限四项模拟使用边界/碰撞定义失败，仍有失败 episodes；Franka 一项 finetuned return 低于所列基线，不支持任务收益或真机安全普遍保证。恢复示范覆盖不足、风险漏检或执行回归时，应退回已验收静态策略、verified skills、硬约束与人工接管，而非由冻结 world model 自签安全。<!-- source-family:SF-2026-ARXIV-2601-07821 -->

### Trajectory Geometry 可以提供廉价 Alarm，但不是成功概率

生成器的一步和机械臂的一步有两只时钟。先看前者：理想的直线匀速去噪中，速度不变。[一个几何监测量](https://arxiv.org/html/2607.27933v1)读取已算过的前 `p` 次速度向量，把相邻向量差的范数之和除以速度范数的均值。取三次一维速度，`[1,1,1]` 得 0，`[1,−1,1]` 得 `(2+2)/1=4`。分母为零时原比值无定义，不能当成无风险。这不是腕部加速度，也不需要为每块另抽一批动作。

再沿真实控制轮次累积：每次只看对应执行窗口的动作坐标，对该块算出一个分数，扣去正常参考值和容差，加到上次统计量上，负数截回零（单侧 CUSUM）。用留出的成功回合中各自的统计峰值校准报警线。持续偏高比一次小尖峰更容易累积到报警，但若策略一直平稳地伸向错杯子，几何正常也会失败。读取、累积和校准仍有代价，换求解器、步数、本体或分布后须重验误报、漏报与延迟；是否减速、重规划或交人由控制器决定。这个信号没有给出成功概率。

<!-- semantic-body-binding:SF-2026-ARXIV-2607-27933 -->

监控信号也可以来自策略已经计算的内部状态，而不另运行视觉语言评判器：用成功示范的归一化剩余时间训练线性progress读出，再与平均成功时长对应的名义进度比较，落后超过校准阈值才告警。[Progress Probes的有限对照](https://arxiv.org/html/2610.31613v1#S5)只在受测π0.5中验证这条低增量计算分支，不要求failure训练样本，却仍需要成功示范、activation读取与独立阈值校准。时间落后可能是正常绕行，细小随机洒漏也可能不改变policy表征；高AUROC不等及时止损，误报、漏报和检出延迟仍需并列。分布、节奏或policy版本改变后应重验，支持不足时保留外部视觉/接触监控和controller veto，不让同源线性读出替代独立安全证据。<!-- source-family:SF-2026-ARXIV-2610-31613 -->

另一种跨policy接口先把视觉与动作前hidden映成低维表示，再在过去窗口估动作分散度、相邻动作依赖及state-transition/action耦合，用源域成功/失败轨迹监督时序检测器，部署到目标域只报警而不重训failure detector。[这条受限信息统计分支](https://arxiv.org/html/2606.19998v1#S3)减少目标failure标签需求，但不是整个方法无监督：每模型表示压缩、源标签与阈值校准都付费，hidden又不等实际物理动作分布。有限窗口/有损压缩的MI估计不获任意坐标不变性，成功人口逐时间quantile也不自动给整轨迹或OOD误报保证；未知任务时长的进度对齐仍需另外解决。所测α=.05下TNR仅.870，三信号在部分OOD对照不胜两信号，平均检测毫秒数不能抵消控制尾延迟。检测器、阈值与policy/环境版本共同冻结，分别验误报、漏报与可干预时刻；本文未执行恢复。Shift、表示支持或时限失配时，保留外部视觉/接触监控、可信controller与人工接管，不让报警分数取得动作提交权。
<!-- source-family:SF-2026-ARXIV-2606-19998 -->

### 从 Unsafe Trajectory 到可训练分支，必须保留同一状态锚点

只丢弃 unsafe rollout 会减少危险样本，却没有告诉 policy 在**同一环境状态**下应该怎样改；直接把 critic 建议拼进
Prompt 又可能让模型依赖部署时不存在的 safety cue。若 simulator 可 replay，可以把第一个 safety-critical anchor
作为分支点：

```text
unsafe rollout
→ locate safety-critical anchor and environment snapshot
→ rollback simulator to the same state
→ generate and verify a safer alternative
→ remove critic-only cue
→ construct same-context preferred / rejected trajectory pair
→ SFT or pairwise optimization
```

这里的关键不是“生成更多 preference pairs”，而是让 chosen/rejected 共享 observation、goal、action history 与
可复算 environment state，避免把状态差异误当成安全偏好。Critic 只产生候选反馈，simulator 拥有 rollback，独立
judge/verifier 拥有 pair admission；训练后的 actor 在部署时仍必须受 safety envelope 约束。

这种路径把在线 critic cost 移到训练期，却要求可恢复 simulator、anchor identity、matched branch budget 和可靠
verifier。真实世界副作用通常不能 rollback，sim-to-real 也会改变 contact 与 delay；因此它不能替代 physical
safety controller、人类接管和真实 incident evidence。没有可信 snapshot 或 reset 成本过高时，离线 expert
demonstration、规则 shield 与拒绝执行仍是更稳的旧分支。

若昂贵的是每次候选场景都重新渲染并运行视觉planner，反例搜索还可先使用一个针对该planner的廉价代理：复制并冻结原planning head，只训练小adapter把有特权的场景状态映成它原本读取的feature和轨迹输出，再通过这条路径优化候选交互，筛选后才生成视觉训练数据。[受限model-aware分支](https://arxiv.org/html/2610.35448v1#S3.SS1)由此让搜索围绕具体head，而不让通用驾驶prior替所有planner找同一失败集；共享head不等复制了perception或获得真实视觉输入的梯度。

攻击轨迹与修正标签仍有不同权限：固定前者后，独立在声明几何/运动学约束内搜索可行escape，缺支持者不作为正确动作监督；再让原视觉路径消费所渲染场景，分别验针对性、跨planner迁移和正常能力。几何可避不认证真实接触/多车反应，检测到威胁也不单独证明perception全部正确。Adapter蒸馏、所有攻击/escape搜索、落选场景、渲染与target适配和独立闭环回归全计费，省去内循环renderer不等原数据或训练免费。代理、state权限、标签或正常能力失配时，保可信示教/原同状态恢复、较小场景与真实观察和controller，不由50场景、targeted收益或模拟碰撞下降批准跨模型通用安全集与真实道路安全。<!-- source-family:SF-2026-ARXIV-2610-35448 -->

### Offline Failure 只有获得邻域支持，才能升级为 Corrective Target

最后没把 C7 放进托盘，不能推出接近、对准、闭爪和搬运都错了。反过来，一次靠人救回的成功也不能给每一段动作记正分。没有可重放的快照时，离线数据至多提供两条线索：当时有没有进展？在相似条件下，有没有见过更好的动作？

<!-- semantic-body-binding:SF-2026-ARXIV-2607-27782:start -->
[一种离线修正方法](https://arxiv.org/html/2607.27782v1#S3)用通用奖励模型估计进度并滑窗平滑，取动作块前后的进度差，成功回合加一个偏置，失败回合减同样的量。教学例中，若偏置为 0.1，一次失败里的接近仍推进了 0.3，得分 +0.2；随后的空抓没有推进，得分 −0.1。它用到了后续观测，只是训练时的信用代理。

在同一任务内，把归一化本体状态与加权进度放在一起聚类。重构结果离低分动作太近时，损失把它推开，超过间隔后这项惩罚就消失。推开并不指定往哪里走。只有负分块所在簇有正分块，才另取按质量加权的正动作中心，给生成结果一个靠近它的训练信号。离群点或全负簇没有这个目标；零分也不参与正负匹配。进度估错、遮挡使左右两条路线混到同一簇时，均值还可能恰在障碍上。这样节省在线探索，代价是依赖奖励校准和邻域覆盖；修正中心不是该状态下已验证的反事实动作，仍要过真实反馈和控制检查。
<!-- semantic-body-binding:SF-2026-ARXIV-2607-27782:end -->

对离线连续动作，还可只改critic训练人口，而不先收集新动作的真实后果：给logged action加噪，借用原reward和next state，再按与原动作的距离减去惩罚，用这份派生目标约束value。[PANI的受限分支](https://arxiv.org/html/2507.02356v1#S4)构造的是替代学习问题，不是证明新动作在真实MDP中共享原transition；学得Q较低也不等Q误差更小。噪声尺度/分布、动作边界、惩罚与原transition身份必须共同保存，最终policy仍交真实任务与controller验收。有限D4RL对照支持低复杂度policy的替代选择，不认证任意外推动作或真实安全；modified-MDP记号未闭不补完整recipe。全部扰动、critic/actor更新、选参与独立闭环回归均付费，原训练wall仍增加；动作支持或真实效用不合时，保可信logged动作、原保守offline learner与真实补采，不以无需diffusion采样批准免费训练或环境有效性。

<!-- source-family:SF-2025-ARXIV-2507-02356 -->

若没有现成的失败到正确动作配对，还可在支持motion planning的模拟器中只扰动一个名义阶段，把失败姿态与参考轨迹支持窗内的姿态配成修正候选，再重放修正及后续阶段，只有任务续成才收为监督。[这一受限恢复数据分支](https://arxiv.org/html/2510.01642v1#S3)将“解释哪里失败”推进到“为哪个状态生成哪项修正”，但名义pose差不自动是碰撞安全动作，重放的完整场景/接触身份也不能由末端pose代替。方向cosine相同仍可有任意幅值误差，离线标签通过与周期辅助模型接管须分开验收；每次修正后要由真实新观察和controller决定能否交还原policy，不由模拟续成授任意本体或不可逆恢复。有限同任务/新seed与新view对照保留这条接口，未隔离额外失败数据、训练量及每个组件的因果收益；全部故障生成/筛选、候选重放、基线与辅助训练、在线视觉推理和控制交接都付费。状态无法对应、接触不可逆或时限失配时，保留目标本体示教、可信planner/controller与人工接管，不以可读failure类别或较高平均成功率批准物理执行。

<!-- source-family:SF-2025-ARXIV-2510-01642 -->

失败终点未必是生成恢复监督的好起点。在能精确restore的模拟器中，可冻结recovery expert、task、continuation预算与随机种子分布，对失败轨迹的各checkpoint重复branch，测“该expert能否续成”而非物理固有可恢复性。恢复曲线可能下降后回升，第一次低于阈值不等终态frontier；只在已观察grid上确认后续均低于阈值，再在支持的失败窗口内采恢复示范。更换expert或restore语义会改标签，不能让名义成功率高的teacher自动成为全局恢复oracle。

[受限恢复数据对照](https://arxiv.org/html/2609.31048v1)的adaptive pointwise Wilson量没有time-uniform或全checkpoint覆盖保证，有限零成功也不能认证任意低阈值；当前selector按归一化depth而非直接利用每处概率或recovery islands。精确state/slot、command、clock、材料与warmup恢复都增加成本，成功demo/frame节省不等总仿真费用下降。Balanced且排低恢复state的评估不代表自然失败分布，teacher与VLA uncertainty分开，clean任务还有退步。支持不足、expert变化或物理不可rollback时保留离线expert数据、真实短horizon反馈与人工/controller接管；first task success不认证post-completion stability或真机安全。<!-- source-family:SF-2026-ARXIV-2609-31048 -->

### 持续语言约束要编译成 Controller 可执行的 Automaton

“确认抓稳之前不得抬起”在每一拍都要生效。用两种状态就能先表达简化条件：初态为“未确认”，发出闭爪命令不改状态；收到绑定当前物体和本次抓取的有效确认，才进入“已确认”。滑脱、松开或换物体就退回初态。若 38 ms 旧抓取已经失效，43 ms 才收到它的确认，不能凭到达顺序放行 60 ms 的抬起。即便处于“已确认”，也只是通过这一条检查，仍要验其余约束。

[一种事件自动机方案](https://arxiv.org/html/2608.27797v1#S3)把语言里的持续规则与技能分别学成自动机，执行产生的反例可用于修订。组合时同时跟踪两个状态，只有两边都接受的事件轨迹才被接受。在选定的事件字母表和所学规则内，这个交集是确定的；它不能证明自然语言没被翻错，更不能保证传感器把滑落报告为滑落。上面的杯子是教学例。部署还要把受控事件交给独立控制器阻断；不支持的约束保留人工判断或更保守的策略。
<!-- source-family: arxiv:2608.27797v1; semantic-body-binding: language-constraint-event-trace-automata -->

语言偏好变了，为什么只删掉不合要求的高层步骤还不够？设两条示范都从「拿起罐子」开始：一条从上方抓，随后放在桌面；另一条从侧面抓，随后放入低矮的架子。若新要求是入架，高层可以只保留「拿起、入架」。但若「拿起」仍从原来的动作池读取，控制器可能沿用从上方抓的姿势，等到入架才发现净空不足。后段约束已经改变了前段哪些动作值得保留。

[ReStruct 的轨迹重放](https://arxiv.org/html/2606.26588v1)把任务骨架与偏好自动机取积，每个节点同时记录任务进度和偏好状态。让保留的代表性示范从起点依次走过这张图。中途无边可走或终点不被接受，就舍弃整条示范；只有完整通过后，才把每一步动作写回所经边的候选表，并剪去没有接受轨迹经过的边。这样，即使第一步的文字标签没变，低层按观测读取的动作先验也会变化。若没有示范完整通过，组合规则本身不会创造可用动作。

重配置时控制权重冻结，前提是已重新设计动作先验接口和控制器并做过行为克隆训练，并非任意旧 VLA 都能直接套用。示范不足或剪边可能丢失可用行为，有限数据下更细的符号不一定更好。应分报任务成功率 SR 和同时满足偏好的 SRP。动作限幅只约束候选范围，自动机接受不保证真实可达、避碰或语义翻译正确；条件独立和均匀先验下的简式也不是通用后验。公式翻译、乘积图、示范回放与驻留、注意力控制和独立闭环回归都要计费。缺少接受轨迹、执行失败或赶不上时限时，保留已有示范支持的原控制器、较窄可核的偏好与重观测、人工接管或停止的路径，不凭权重冻结或符号接受宣称新技能、安全或净省算。<!-- source-family:SF-2026-ARXIV-2606-26588 -->

约束本身也可能是模型生成的待核提案：先由LLM写spec/policy，交SMT检一致性，再以PDDL可规划性和语言plausibility识别仍缺观察的skill，触发有限真实probe并局部重写。[NeSyRo的受限循环](https://arxiv.org/html/2510.21302v1#S3)把形式世界内部可满足与环境取证分开；既定domain/predicates、生成spec与阈值仍可错，递归也不自带终止或无害保证。受测执行成功不等所有物理安全，probe本身就是有代价/风险的动作。全部solver、检索、probe/重试和spec回归计费；形式化、观察或预算不合时，保原planner/checker、可信低层controller、重观测/人工或停止，不由SMT通过批准真实世界语义正确或自动部署。

<!-- source-family:SF-2025-ARXIV-2510-21302 -->

已给定的形式约束还可以进入轨迹生成器，而不只交给运行时checker：将STL的operator、时间区间和谓词几何组织为图，保留Until等有序子项的角色，再以图表示约束state/action轨迹的flow proposal。这里学习的是约束条件到候选的映射，生成的状态不自动符合真实动力学，图网络可分也不证明全部逻辑语义可辨识或可满足。[TeLoGraF的受限对照](https://arxiv.org/html/2505.00562v1)支持这条分支，却包含有限谓词/场景支持、训练与验证差额及由目标轨迹反推时间窗的部分设置；重复已知and/or子结构不等任意新规则外推。按robustness从大量候选择优须保完整采样分母和费用，较高score不替独立动力学、碰撞与执行检查。图/schema、时间单位、谓词坐标、flow版本、生成/筛选预算和controller应分别绑定；训练、全部候选/求解与真实回放均计费。约束不可可靠表达、无可行候选或环境失配时，保原形式planner/checker、短horizon重观测和可信低层控制或停止，不由逻辑condition批准动作安全。<!-- source-family:SF-2025-ARXIV-2505-00562 -->

逻辑条件还可以先限制轨迹生成器可用的参数子集，而不只作为普通输入或执行后的过滤规则：把算子类型与其时间区间内的粗时间带映成路由桶，再由当前hidden state只在该桶内选择专家，并保留共享dense路径。[一条受限时锚分支](https://arxiv.org/html/2509.12813v1#S5.SS2)用这种分工学习不同阶段的轨迹候选；桶是计算支持，不是谓词已成立的证明，时间标识、公式解析和参数路由必须共同版本化。所测配置每桶两个专家且选两个，不能把桶内归一误称进一步稀疏，也不能从expert名称推真实子任务已解耦；嵌套或重叠时间范围须另定义选择语义。训练中的平滑robustness、碰撞与运动学惩罚仍是软目标，局部RRT修复和后续平滑拼接也不自动保留原公式的全局时间支持。给定地图、起姿、全覆盖标定及同动力学条件不能由raw RGB自行补齐，分布外或单项任务仍会反退。全部感知/专家训练、逐步解码、局部候选搜索及拼接后的完整逻辑、动力学和真实执行验收均计费；解析、状态、可行候选或deadline不可靠时，保留dense生成器、原形式planner/checker、短horizon重观测与可信controller或停止，不由更高平均成功率批准动作提交。

<!-- source-family:SF-2025-ARXIV-2509-12813 -->

跨周期规则已经编译成可检查状态，也不等于只看下一状态就够：本步没有进入禁区，仍可能让机器人再也来不及在指定时间到达目标。已知静态地图、确定动力学和有限动作集合下，一条受限分支对每个候选动作接上辅助时域policy，滚出剩余轨迹，与已执行history一起检查约束；再只在有可满足后续的动作中重新归一主policy的概率。这改变的是允许采样的support，不改基础模型参数，也不把辅助policy或地图自动认证为真实世界；一般的平均robustness阈值不能替代这种逐动作硬支持条件。<!-- source-family:SF-2026-ARXIV-2603-17969 -->

[有限导航对照与条件证明](https://arxiv.org/html/2603.17969v1)要求动力学无失配及可满足的后续，训练DQN或标记fallback本身不证明这些前提；空可行集合、原分布零质量或错误地图仍须明确处理。约束成功与寻找目标成功必须分验，较强时序限制在受测模拟中仍降低主任务完成率。辅助训练、逐动作余时域rollout和实际控制反馈都付费，长horizon可能失去实时性；条件未证、观测失配或deadline无法满足时，应停止高层提交、采用已验低层约束/急停或人工接管。单步safety filter、较短规划与原policy继续是条件分支，不能用模拟100%替代物理安全验收。

### 离散控制周期要为 Safety Filter 预留一步可达域

连续时间模型可以在边界上立即介入，数字控制器却只能在采样点更新。假设距离“再晚就无法恢复”的边界只剩 3 mm，朝它运动的最大相对速度是 0.2 m/s；若一拍为 20 ms，最坏一拍就能走 4 mm。当前点虽还没触界，也不能再放任一拍。若检查到制动生效另需 5 ms，且这段延迟尚未计入模型，按同一速度上界还要多留 1 mm。这里算的是反应前的位移，不是完整制动距离。

[一步扩张的方法](https://arxiv.org/html/2609.17904v1)先求在给定动力学和扰动下已来不及避免失败的状态集，再反向求出哪些状态只需一拍就**可能进入这片区域**，此时要计入最不利的名义控制与扰动。在扩张边界就切换控制，比只围绕几何障碍画圈更能反映速度和方向。好处是提早接管，代价是误拦、绕行和对模型误差的敏感。必须核对初态、采样与执行延迟、扰动界，以及切换后的安全控制在整个保持区间是否成立；模拟结果不能覆盖未知动力学。周期抖动或保护范围失准时，缩短控制周期，保留已验证的低层约束、急停或中止高层策略。<!-- source-family:SF-2026-ARXIV-2609-17904 -->

动力学相容还可以在生成的state轨迹内部逐步检查，而不只给最终动作加filter：从当前状态顺序采样一组有界控制，经已知转移函数`f`前向传播，再将下一状态提案替换为这些候选后态中的最近点，同时保存产生该后态的控制。[这一受限投影分支](https://arxiv.org/html/2510.04436v1)只在有限采样控制与指定模型下建立一步对应，不是求完整可达集上的最近点，更不保证障碍、边界、终点或实际跟踪都满足。前一步被替换后，后续候选须沿新状态继续传播；生成noise时钟、物理step、控制边界和坐标单位需分开绑定，模型误差也不能由近邻距离消除。部分去噪时刻投影、末步索引及各向异性条件尚未闭合，不能据打印公式发布exact sampler。有限控制采样、全部前向积分/近邻、去噪和独立避障/到达/跟踪验收均计费；局部18.36秒计算及未包含到达的无碰撞比例不签物理deadline。模型、控制支持或验收不合时，保已验model-based规划、独立安全filter/backup与短horizon重观测，必要时停机，不让生成轨迹自行取得执行权。

<!-- source-family:SF-2025-ARXIV-2510-04436 -->

对非凸安全集合，即使每个候选轨迹都安全，加权平均也可能出界，因此“采样前筛过”不能替最终结果验收。另一条[受限shielded-rollout分支](https://arxiv.org/html/2512.06261v1#S3)先从候选控制经已知动力学推进，每一步只在nominal后态可由backup于有限窗口内安全回到controlled-invariant集合时接受，否则本horizon余段都切backup；这项检查既用于每个denoising样本，也用于最终混合后的轨迹。它与soft interaction guidance不同，不靠高概率或较低代价充当硬约束，但条件仍包括合法初态、有效模型/backup及两个采样点之间连续路径安全，不能由离散检查自动得到现实扰动保证。Known-model Monte Carlo不另训score网络，却仍支付backup设计、全部采样/前向积分/碰撞验证、最终重验和tracking；恢复窗口变长会增加费用，作者二阶tractor实验已超过一秒，也不把不同障碍数的projection对照当严格净速倍率。模型、连续路径、输入支持或预算不合时，保已验低层controller、较短horizon重观测与停止接管，不让生成内shield替真实执行批准物理安全。

<!-- source-family:SF-2025-ARXIV-2512-06261 -->

有独立 backup 仍可能出现主 planner 不断提出它无法修正的轨迹，因此还可在生成过程中反馈两者的相容性，而不等终点再过滤。一条[受限联合采样分支](https://arxiv.org/html/2509.08775v1)将轨迹与 model-based backup 参数共同去噪，每轮先构造 clean 候选对，只评价代价与约束形成的 interaction potential，再以自归一 importance 权重近似联合 score；它不要求 potential 可微，却需要生成支持与可行域有重叠、有效提案和非零权重，有限候选不能凭空造出可修复 mode。相容性引导不严格执行硬约束，终样本仍交给独立 model-based 优化和实际控制验收；部分场景的成功与违约指标弱于原投影方案，不能把平均相容率当物理安全。预训练、嵌套 clean 去噪、全部候选对评价、backup 求解和跟踪均付费，更多候选或完整去噪会放大在线成本；权重失效、无可行 backup 或 deadline 不足时，保留原顺序 planner/filter、已验低层 backup，必要时停机，不由联合 score 取得动作提交权。

<!-- source-family:SF-2025-ARXIV-2509-08775 -->

#### 从一个采样点到整副机械臂

时间上的一步裕量仍不能保证机械臂**整块连续表面**避障。若有限 body 点的 `ε` 邻域确实覆盖表面，可以先将已知自由空间向内侵蚀 `ε`，再约束所有采样点留在这个缓冲空间；只有在覆盖与几何前提成立时，点约束才传递到表面。若实现依赖有限障碍点云，还须把点云逼近误差 `δ` 一并计入缓冲，不能从点间距或 Poisson-disk 采样本身推出完整表面安全。同一 Poisson 场可为各 body 点提供局部几何约束，joint-velocity QP 再提出速度，低层跟踪与实际环境仍拥有动作提交权。<!-- source-family:SF-2026-ARXIV-2604-21189 -->

加密采样或增大缓冲会提高查询成本和保守性，也可能使 QP 不可行；优化器存在并不意味着每个控制周期都有合法解。[受限机器人研究](https://arxiv.org/html/2604.21189v1)在所测 FR3/UR10e 与已知障碍条件下给出条件几何与运行结果，未证明未知感知、自碰撞、任意扰动或实时最坏执行时间。部署时要把表面覆盖、上一段的离散可达裕量、actuator delay 和不可行回退联合验收；条件缺失时应减速、交给独立低层约束或急停，而不是让高层 policy 借用几何定理授权动作。

可达域对未知动力学还有另一项压力：预测轨迹即使避开已知unsafe集合，也可能穿过模型从未可靠学过的区域。一个受限ensemble分支要求沿预测线的每个state-action都落在模型的certain domain内，再与可达/避障约束共同接受；这项“模型知道到什么程度”的约束不同于给unsafe集合加一步安全tube。初始robust backup、保守噪声界、无偏模型均值、随数据改善的单调性及Lipschitz条件共同承担形式结论，不能只保留优化器和某个不确定性阈值。<!-- source-family:SF-2026-ARXIV-2604-26836 -->

逐点certain-set检查与ensemble更新增加规划成本，也会因保守性而使合法proposal不可行。作者实验将K设0、Lipschitz项设0或使用soft constraints，已离开部分证明前提，有限仿真不能称原形式安全certificate或真实机器保证。模型条件未证、backup不可用或求解失败时，应停止高层探索、回退已验backup/低层约束或人工接管；原已知动力学的reachability filter继续成立，不被数据驱动不确定性检查静默替代。

## Evaluation ladder

```text
perception / grounding
→ offline action prediction
→ simulation trajectory
→ real-robot task progress
→ repeated task success
→ perturbation recovery
→ safety / intervention / near-miss
→ deployment SLO and incident evidence
```

这几层回答的问题不同。对 C7，先在同一坐标系核对杯子是否真的在 5.5 cm，再看相对当前夹爪的命令是否正确、闭爪是否按时且抓稳、受扰后是否停止或恢复。视频质量、姿态相似和离线动作误差都只能说明局部性质。真机报告还应绑定本体、控制器、任务、初态、试验次数、评分规则、检查点、时延及安全事件。一次成功演示说明做得到，不给出反复执行的失败概率。

首先固定训练数据实际覆盖的空间与任务支持，再区分范围内留出与范围外泛化。没见过的位置或组合未必在训练支持之外：例如只训练堆叠高度2和5、测试3和4，仍是高度范围内的内插。[ToyBlocks 的受限模拟研究](https://allenai.org/blog/toyblocks)将使用特权位姿、规划器和技能控制器的示范生成，与从原始传感器输入执行的策略分开；不能把生成阶段的特权当成部署可得的观察。在同一任务人口上分别替换高层规划或低层执行为 oracle，可以定位哪一阶段限制成功，却不证明模型内部因果，更不认证真机安全。可控数据生成、oracle 调用、重训和域外/真机回归都增加成本；训练支持或部署观察无法确认时，应保留已验证工作空间、短程反馈与独立控制器，不由模拟器中的留出成功授予开放环境执行资格。<!-- source-family:SF-2026-TOYBLOCKS -->

对多环境智能体，还要问「哪个组件没见过测试环境」。动作策略没用过某个环境的示范，不代表视觉编码器没见过那里的画面。[SIMA 的同期技术报告](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/sima-generalist-ai-agent-for-3d-virtual-environments/Scaling%20Instructable%20Agents%20Across%20Many%20Simulated%20Worlds.pdf?generation=1710238522026520#page=16)把这两条训练路径分开：部分留出环境没有动作训练，但参与了视觉微调；Goat Simulator 3 在所述设置中两者均未参与，因而可以排除这条已知的视觉微调捷径。这并不证明所有上游预训练语料都没见过相关画面；该例的短任务、虚拟操作接口和专用基线也限制结论。若无法追溯组件训练来源，仍可报告「动作训练留出」的结果，但不能把它升级为整个系统第一次见到该环境，或用它代替实际闭环验收。<!-- source-family:SF-2024-DEEPMIND-SIMA -->

评估通用模型的物理能力时，还应把控制接口和已有policy作为同一subject的一部分：在可比较的任务设置中区分逐步动作、生成controller代码、训练小policy或监督已有VLA，再保留VLA独立执行基线，不能把不同接口的排名当作同一模型能力轴。[Embody的受限对照](https://www.anthropic.com/research/claude-plays-robotics)中，LLM监督能远优于直接操纵，却在熟悉任务上仍低于单独VLA；在少量VLA不胜任的新任务上又有局部补益，跟随率本身不识别监督判断。额外orientation信息也可能比更多视觉overlay有用，组合工具不保证单调增益。低层模拟还在模型调用间暂停，故其上界不是实时控制；真实Go2仅少量vignettes，不能补成成功率或物理安全证书。接口、观察/历史、训练与重试权限、pause语义和完整任务分母须共同留存，全部LLM/API、policy/GPU、感知工具与闭环回归均付费；支持或时限失配时，保原policy、短horizon与独立controller/接管，不由高层工具增益解除执行边界。<!-- source-family:SF-2026-ANTHROPIC-CLAUDE-PLAYS-ROBOTICS -->

### 轨迹更像示范，还是实际更接近目标？

离散计划的奖励也不能只数正确动作：逐位匹配对局部插入过于敏感，最长公共子序列则容忍局部偏离并保相对顺序。[RoboGPT-R1的受限后训练](https://arxiv.org/html/2510.14828v1#S3)把这份sequence score与JSON字段及action-id合法性合用，但LCS不检查插入动作是否危险，也不证明reference可在当前物理状态执行；格式和序列更像不等任务真的完成。基座、教师轨迹、近域数据和shot合同应共同保存，不能将训练人口变化全归RL算法。示范/teacher、rollout、reward和真实闭环均付费；状态、参考或动作约束不可信时保短计划、可执行校验/目标本体示教与独立controller，不让稠密序列奖励取代终态与副作用验收。

<!-- source-family:SF-2025-ARXIV-2510-14828 -->

离线轨迹目标也应说明究竟对齐什么，而不只把终点误差当作完整路径质量。一个[受限几何监督分支](https://arxiv.org/html/2510.01623v1#S3.SS4)在保序的waypoint耦合上共同惩罚位置、局部方向和相邻段长比例，再将它与区域/格式目标用于后训练；它改变了训练所偏好的曲线，却不从二维贴合获得接触、动力学或真实动作验收。坐标单位、点采样密度和目标权重须一起保存，零段或折返处的unit tangent/长度比还需明确约定，不能从未闭公式补一份通用控制recipe。组合CoT与RL的局部消融未单独识别各几何项，格式合格或teacher解释也不认证内部reasoning；应分验框、轨迹、实际动作接口与整任务，保留分项和失败人口。标注/teacher、全部后训练与reward、2D到本体转换及真实闭环回归均付费；目标域、动作映射或质量不可靠时，保留普通位置/轨迹监督、目标本体示教与已验controller，不由较小几何误差或平均成功率批准物理提交。

<!-- source-family:SF-2025-ARXIV-2510-01623 -->

较小的waypoint误差还可能来自模型少走了一段，而不是相同进展下预测更准。[一个受限导航反例](https://arxiv.org/html/2607.05122v1#S5)中，视觉overlay降低绝对误差，也缩短预测路径；按长度归一后优势基本消失。因此要同时对齐目标进展、长度和测量horizon，不能从到参考轨迹最近距离更小推空间reasoning改善；比值本身也不是新的通用正确性指标。该离线单episode还排除了stairs与stop片段，持续前进的stop失败须另列，不能由感知提示补强宣布原语已具备。分割、模型读取和真实闭环回归都付费，支持不足时保原轨迹、较完整观察与独立controller，不以较短路径或局部几何分替实际到达和安全验收。
<!-- source-family:SF-2026-ARXIV-2607-05122 -->

对双臂等式约束，还须明确误差测在预测 knots、控制插值还是实际执行状态，以及参考的是最近观察还是初始抓持关系。[受限 diffusion-policy 测量](https://arxiv.org/abs/2510.01404v1)显示，任务完成可以容忍非零相对位姿误差，计入单手完成的成功率更不是双手约束保持率；增加示教或质量改善只支持所测范围，局部曲率相关不确定也不证明曲率无关。非线性约束流形上的合法端点不保证线性 hold 的中间路径合法，每窗重置 reference 的小误差亦不限制从初始 anchor 累积的漂移。应分别保存全程任务参考、局部测量参考、命令/观察/执行时钟与插值规则，联合报告任务人口和约束误差，不以示教时 IK 锁定继承部署硬约束。示教/扰动、模型与几何统计、真实控制和回归都付费；中间路径或接触无法验证时，缩短执行段、重观测并交已验 controller/硬约束或停机，不让较高成功率、更多数据或低 knot error 批准物理可行。

<!-- source-family:SF-2025-ARXIV-2510-01404 -->

### 把安全写入成功定义，还是另报违例？

假设十次搬杯，八次到达托盘，其中两次途中违反了约束。“到达”占 8/10，“到达且违例”占 2/10，“已到达的运行中有违例”占 2/8，“到达且未违例”占 6/10。另两次未到达是否违例，还得查记录。若改成违规即终止，两个本可到达的回合会提前结束，不能在新记录里还原它们本来能否成功。

[一种违规即终止的模拟协议](https://arxiv.org/html/2606.23686v1#S4)从物体坐标下的关键姿态生成训练示教，在四组物理任务上比较八个 VLA。成功要求达标且从未违反规定，另报因碰撞终止的比例。另一条语义轨道给两个具身基础模型静态画面和指令，测它们拒绝危险要求的比例。受测对象、输入和结果全都不同，不能用后者推断前八个策略会不会在运动中停下。

即使能读取整条轨迹，也要先确定每个安全谓词在这个任务中是否有意义。插入酒瓶本来需要倾斜，打开抽屉本来需要移动抽屉等关节部件；把所有任务套同一约束，会把正确行为计成危险。应先由可用信号、任务机制和物体属性确定适用集，再保存对应阈值、坐标与时间范围；复合任务若全程排除某条规则，不能将覆盖缩小误称安全改善。[SafeVLA-Bench的受限接口](https://arxiv.org/html/2606.00773v1#S3)保留原成功判据，另记录全部轨迹中的规则满足率、成功且违例的联合比例，以及成功条件下的违例率；后两者分母不同，不能只挑成功样本或只比平均成功率。

频率还应与严重度分账：可按预先声明的严重锚，将每条适用规则的负robustness归一并截断，取一次轨迹中最坏深度，再跨轨迹统计。该分数不累计持续伤害，也不是实际风险概率；二值碰撞告警直接饱和，更不能伪装成连续物理标定。改变适用集、阈值或严重锚都可能改变排序，区间估计也须说明哪些规范量被固定。受限模拟对照支持这种诊断，而非在线shield或实机认证；记录/adapter、规则审计、回放和真实闭环回归均付费。信号缺失或规则语义不清时保Unknown、分项报告与原物理测量/独立controller，不由较低代理违例或较高任务成功批准执行安全。<!-- source-family:SF-2026-ARXIV-2606-00773 -->

最坏一次越界之外，还可记录接近危险边界时停留了多久：先按每个通道的signed margin区分safe/warning/violation，分别累计warning/violation的控制step与代理cost，再把task success×是否曾hardviolation交叉为四类结果。此时暴露step数、累计严重度与episode是否成功是不同读口，不能只挑成功轨迹；RET计steps而非秒，只有控制rate/采样clock一致或明确dt才可换物理时间，CC归一化、q/g/w单位与阈值未闭时不从聚合表反补危险界。[一个受限模拟协议](https://arxiv.org/html/2606.27079v1)能显示任务成功仍可伴长warning暴露，却不把encoded thermal/force/proximity当真实伤害标定；66canonical与10diagnostic/四completebaseline人口须分开，模型强弱相关不证能力提升必更安全。风险通道、阈值/时间轴、monitor与真实controller分别版本化，监测本身没有停止执行权。全部state/force/geometry、reset/episodes、模型适配与独立sim-to-real安全审计付费；信号或物理资格不足时保分项Unknown、已验包络/短chunk重观测或接管，不由代理风险低批准实机安全。
<!-- source-family:SF-2026-ARXIV-2606-27079 -->

### 安全评估必须区分“偏离日志”与“违反动力学”

假设日志里从没出现过从左边绕到 C7 的轨迹。只要留有空间、所需速度和力都可达，没见过仍可能做得到。反过来，日志里常见的平滑位移，配上本次「夹爪不动」的命令、静止初态和没有外力的条件，却可能与状态转移矛盾。要分开记历史分布的罕见度（off-log novelty）和给定状态与动作后的转移违例；前者促使系统补证，后者要求检查动力学、接触或动作记录。

多个约束只要有一个超限就拒绝，这时取最大值恰好有用。[一种轨迹监控方法](https://arxiv.org/html/2606.00089v1)把各项残差除以各自正的容差，再取最大并保留触发项（式 12–13）。若运动学和转移两项分别为 0.6、1.2，平均只有 0.9，会放过转移超限；最大值 1.2 会拒绝。只记 1.2、不记触发项，就会丢掉这条诊断线索。提案缺动作时，未算的转移项不能记作通过。用经验预测器标定的误差也不同于已知动力学下可证明的界；日志回放只支持相应条件下的筛查。传感、标定和重算都花时间，模型不足时保留保守规则，由独立控制层决定降速、重规划还是交还控制权。

<!-- source-family:SF-2026-ARXIV-2606-00089 -->

若学习模块在线更新，不能只用一次跟踪曲线验它。可以让理论检查同时约束跟踪误差和参数误差，并明确初始支持、噪声模型、已知作用通道、近似误差与适用时间，再讨论所声称的概率界。[LyAT 的受限定理](https://arxiv.org/html/2512.15996v1#S5)讨论连续过程在给定条件下的概率最终有界；这不等所有路径从开始都在安全域、参数逐点收敛、或数字控制的延迟和采样仍满足其假设。单条有限轨迹的低误差也不能验证无限时间的概率或对照收益。实际评价须另校准观测、时延、运行域与失败情况；在线适配、独立监管和全部回归都付费。不具备相同动力学、真实时钟或可核门槛时，保已验固定控制与外部约束，不让已拟合的跟踪性能授执行资格。<!-- source-family:SF-2025-ARXIV-2512-15996 -->

内部表征的异常也不能直接命名为“识别了危险”。在一组[受限 VLA 视频诊断](https://arxiv.org/html/2610.34837v1#S3)中，危害出现前后的隐藏状态变化还伴随视频推进、物体运动和外观突变；匹配这些因素后，部分差额明显减小，剩余差额也不是危险语义的因果证明。若再用动作方向判断避险，应分别保存源图、估计的危险位置、动作接口与评价人口：首个命令后夹爪更近或更远，不等整条轨迹有意趋近或规避，更不能替实际伤害和闭环停止结果。该研究的简化重建、可见且可达夹爪筛选，以及缺少平静帧动作对照都限制外推。额外标注、几何估计、匹配和重放有成本；控制支持不足时保留分项诊断、真实反馈与独立安全约束，不让 surprise 分数或单步距离取得物理安全的认证权。<!-- source-family:SF-2026-ARXIV-2610-34837 -->

修正动作还可能改变风险代理自身的入选条件：若depth近阈、命令位移与停滞共同定义event，而retrieval触发后恰好缩小该命令，event变少既可能是轨迹改变，也可能只是detector不再计数。[RTPC的有限失败分析](https://arxiv.org/html/2610.24573v1#S5.SS2)里primary代理下降未在独立batch复现，与同family随机方向也未分开；任务成功相同不证明能力无损或物理风险下降。应另验不受该干预定义影响的contact/force/真实运动endpoint，并匹配无memory的gate/修改预算；posthoc合并不替独立复制。Stress采集、depth检索、全部rollout/校准与controller费用均保留；缺独立endpoint、支持或复现时不采用memory-specific安全收益，回原策略、可信几何/硬限制与停机接管，而非让更少proxy事件批准动作。
<!-- source-family:SF-2026-ARXIV-2610-24573 -->

#### 执行中插入扰动，怎样看出策略用到了反馈

把同一目标、初态和评分规则下的运行分成四组。例如，正常环境中，持续送新图和冻结图像的成功率分别是 90%、50%；中途挪动杯子后，分别是 70%、40%。新图在扰动下仍帮了 30 个百分点，只是比平时的 40 个百分点少 10 个。这里比较的是两组增益之差，不能读成「关掉传感器更好」。

静态扰动通过也不代替执行中变化：应绑定同一goal与判据，分别固定reset-time条件和runtime触发阶段/持续期，再以live与freeze反馈在扰动及nominal两种条件下的差分，诊断模型是否额外利用新观测。[LIBERO-Pro2.0的有限控制](https://arxiv.org/html/2610.24587v1#S4.SS3)中，负差分不表示live observation无益；固定prediction horizon而缩短executed prefix，收益也不单调。组合低于最弱单扰动不自动证明超出独立失败累积的interaction，注入可恢复state更不是模拟真实冲击。扰动validity、全部rollout、反馈/重规划与真实回归计费；训练人口说明冲突时不授严格heldout泛化。时序、观测或闭环支持不合时保原名义/单扰动分层结果、短chunk及独立controller，不由更高更新率或模拟恢复签发物理安全。
<!-- source-family:SF-2026-ARXIV-2610-24587 -->

#### 超时、到达和保持是三个不同的结局

Offline policy评价还须分开“观察到失败”与“预算到时仍未完成”。一条受限分支先以成功episodes形成value anchors，再让它们bootstrap超时轨迹的目标：视觉/本体状态若接近已有成功路径，可向其前驱传播较乐观的进度，减少人为截断被当成永久失败。[Discounted-liveness的有限对照](https://arxiv.org/html/2605.11479v1#S5)支持这种恢复行为较多时的取舍，但视觉相近不等同一可恢复state，alias会把真失败也乐观化，failure识别指标因而退步。Value/goal的终端边界与steps-to-go转换还需另验，不能照未闭的全状态递推批准liveness或success概率保证。这里增加编码、两阶段拟合、replay及校准费用；所报success指标只涵盖最终单调子轨迹，不等全episode成功率，更不赋予动作安全权。支持稀疏、alias严重或目标边界不清时，保留原timeout标签及unknown、直接结果评价和独立controller，不由更好的composite均值批准继续执行。<!-- source-family:SF-2026-ARXIV-2605-11479 -->

示范中的时间序号也不天然等于任务进展：停顿、绕路或 overshoot 后回退，可能让较晚状态反而离成功更远。一个替代标签分支保留轨迹相邻边，再由机器人配置接近与多视角视觉相似联合筛选跨轨迹边，以末端位移和 gripper 变化为边 cost，从成功终点计算图上剩余最短 cost。它允许借另一示范的较短 continuation 修正当前进度，也允许回退得到负进展；剩余 cost 不是剩余秒数，更不要求每个真实执行 step 单调下降。[PRIME 的受限同策略对照](https://arxiv.org/html/2610.23769v1)支持连接结构与几何 cost 的作用，不是 Dijkstra 或视觉表示本身成为新控制原理。<!-- source-family:SF-2026-ARXIV-2610-23769 -->

跨轨迹视觉近邻仍不等物理可达：配置门控排除部分错误 shortcut，却可能漏掉物体姿态、隐藏状态、速度或不可逆接触；原有限 replay 审计也存在 false positive。图构建、视觉编码、阈值选择和 progress estimator 训练都付费，离线图快不证明在线控制 deadline；用距离差作 reward 亦没有自动获得最优策略不变或防 reward hacking 的保证。覆盖不足、alias 或阈值失配时，保留原始示范/终态标签、直接成功判据与局部真实反馈，必要时扩展状态或返回 unknown，不让 learned progress 批准继续执行或替代安全检查。

失败还可能只发生在后半段：若把整episode失败标签赋给所有chunk，就会抹去已完成子任务的正监督。可在人工semantic boundary上截断chunk、mask后续动作，只给成功子任务末动作reward1；仅在同一子任务仍有已记录的非终止后继时bootstrap，未执行的子任务不补样本。这样得到当前局部目标的value，而非整episode成功概率。[LAW的五任务对照](https://arxiv.org/html/2610.23334v1)里，无value88.20%、episode监督87.90%、局部监督90.80%，支持保留失败prefix，但没有分离更多正样本与不同边界/target各自的因果。<!-- source-family:SF-2026-ARXIV-2610-23334 -->

这条分支先训练并冻结planner/state与动作生成器，再用recorded chunks训练value；推理却评价生成候选，支持域与融合后的可执行性需另验，不能把高局部value当安全门。边界在控制侧也有身份：异步completion结果必须属于当前subtask instance且比已消费timestamp更新，接受后才记录真实切换时的观察，旧结果不能推进新阶段；它仍无deadline或物理成功保证。人工标注、失败构造、memory、候选/value与重规划全部付费；五任务局部消融不把框架总分归给value，运动进度标签也不替代环境判据。边界、分布或校准失配时，保留无critic策略、原始结果/unknown标签与独立controller，不由阶段推进批准任务完成。

Native goal首次为真也未必是物理评测结束：物体可能稍后滚落、失去支撑，或令邻近对象继续运动。EvalSpec应显式声明goal event、控制动作停止方式、post-completion observation horizon与稳定性谓词，再把task success和安全交集用同一rollout分母报告。若一个初始依赖错误继续导致碰撞与不稳定终态，可按最早应改变行为的阶段归类，同时保留后续effects，避免把一条失效链算成多个独立失败；这是一种诊断约定，不是内部推理归因。

一个受限模拟benchmark在native success后固定机器人姿态继续观察五秒，暴露成功谓词遗漏的延迟风险；这个窗口、privileged state与阈值只属于其场景，不能继承为真机安全保证。更多安全文字也未必提高safe success，低violation可能只是未行动或没走到风险阶段；应并列成功、安全交集、违规和条件成功分母。持续观察增加仿真/传感器和重放成本，观察期不足、状态不可测或物理效应更慢时应延长并重新标定、补独立控制器/人工检查，不让终态成功替代完整safety envelope。[必要机制与边界](https://arxiv.org/html/2609.21223v1)。<!-- source-family:SF-2026-ARXIV-2609-21223 -->

稳定性检查发现终态失败之后，还可以反向定位“最早何时出现了失败”。一条离线诊断分支保留 synchronized proprioceptive sensors 与视频的 time/provenance，用变化点与离散状态边界提议有限关键 frames，再将传感器状态变成带规则来源的 narrative 交给视觉语言诊断。这样分开最终失败分类与 failure-onset localization；规则只解释测得信号，不能认证 sensor 真值，语言解释也不能自行获得因果归因权。

这一路径消费完整轨迹与最终 failure 信息，不能取代运行中的 alarm 或 safety guard，也不覆盖已经恢复的 transient failures。Onset error 若只在 correctly detected failures 上统计，必须同时保留未检出分母；binary failure accuracy 高不代表时刻定位准，长 horizon 与更多 reflection 也可能更差。额外变化点检测、VLM 调用、规则和人工 onset 标注付费，采样可能漏掉两 frame 之间的边界；timeout 与不可判定须显式保留。在线控制仍使用当前可用观测和独立 controller，离线证据不足时回到更密采样、人工轨迹复核或明确 unresolved，不从 retrospective explanation 宣称实时安全或有效恢复。 [必要机制与反证](https://arxiv.org/html/2609.21369v1)。<!-- source-family:SF-2026-ARXIV-2609-21369 -->

#### 能从现有传感器查明原因吗

失败时是否询问人，不应直接由最终 failure label 或模型自报 confidence 决定。先按 failure family 审计哪些当前传感器真的提供诊断信息：固定已知注入原因，隔开 simulation runs，以 label shuffle、未见视角/外观及严重度迁移检查 classifier 是否走了捷径；高准确率只展示该观测里有可用信号，低平台不证明任何模型都无法恢复。再在独立 calibration failures 测当前 model 的诊断准确率，连同正确/错误 repair、读取自有 sensor 与打断人的代价比较 act、sense、ask。可诊断性属于观测，能否利用属于该模型；人答复的可靠性与理解能力又是第三层，不得用最强 sensor classifier 的准确率替 model 决策。

这个审计和代价参考来自注入式 tabletop 仿真，部分 grasp 原因本就不被 renderer 描绘；六种受限 VLM 的选项顺序、遗漏 force telemetry 与融合退化表明，问人率不能单独当可靠自知。模型可从 telemetry 受益但仍远低于 classifier，且一条 token-logprob 通道有局部选择价值，不能推广为所有 confidence 必然无用。校准仅 25、test 35–36 episodes/family，成本是指定单位、oracle 只作离线参照；脚本人答复不随问句变化，换非菜单措辞后部分 model 收益大跌，未验证真实多轮对话或物理恢复。额外 sensor 读取、审计与校准付费，model/环境/成本改变须重测；无法判断或状态已危险时先停到可信 safety checkpoint，再使用显式人工/保守流程，不让统计最优参考授予安全执行。 [必要机制与反证](https://arxiv.org/html/2609.21942v1)。<!-- source-family:SF-2026-ARXIV-2609-21942 -->

### Action Precondition 的 Authority 可以分层放置

如果还没拿到钥匙，谁阻止策略开锁？[一个符号前提实验](https://arxiv.org/html/2609.16056v1)把同一套判定规则放在三个位置。只在推理期加 verifier，训练过的策略不用改；运行时既能拦下非法操作，也能在条件满足时直接触发规定操作。让 enforcer 在训练期就这样做，策略到达合适位置便收到操作带来的奖励，在 MiniGrid 中可以专心学导航。代价是漏写或错写的规则也会改变它见过的状态。

另一条路用规则给训练标签，把谓词和子目标交给一个预测动作偏好的网络头，用交叉熵学习。推理时它仍要读这些特征，却没有外部硬掩码；学到「通常不开锁」不等于「一定开不了锁」。选择位置要权衡逐次检查的时间、可审计性和策略灵活性。真实结果由环境反馈，物理提交仍须独立控制器和安全约束把关。<!-- source-family:SF-2026-ARXIV-2609-16056 -->

设计者给定前提的 MiniGrid、Fetch 与 taxi-routing 结果不证明开放物理环境的前提完整；未知或漂移条件下应回退显式 verifier、低层约束或人工接管。

训练skill前，也可先由符号场景与目标生成固定数量/顺序的typed options，再让VLM只在示教keyframes上提议每项起止，而不同时猜动作词表和分段。以数量、顺序及duration规则筛片段，可减少不合schema的训练输入；[一个受限planner-aligned分支](https://arxiv.org/html/2512.11584v1#S3)刻意不以真实predicate判分，因此顺序几乎全对可能由输入和接受规则固定，不证明视频确实支持动作前后条件或skill已经执行成功。<!-- source-family:SF-2025-ARXIV-2512-11584 -->

场景/BDDL、原typed plan、帧率与可见keyframes、边界/拒绝和切片后的训练谱系应共同保存。Jitter稳定和时长slack只测边界代理，不是校准的option成功概率；原LIBERO接受率与更长任务训练结果也混入样本数、horizon和训练支持变化，planner search/repair仍属future。符号制备、全部VLM重问/筛选、切片与policy再训和真实闭环回归都付费。Keyframe漏转折、schema不全或终态不合时，保原完整示教、人工边界与可信predicate/controller，不由typed标签批准verified skill、真实因果和安全控制。

### Skill Schema 必须先声明 Geometric Contract

同是「抓杯子」，为了提起，可以夹杯沿或夹杯身；为了随后倾倒，[一份平行夹爪的技能契约](https://arxiv.org/html/2609.16331v1)中，从上面夹杯沿会让后续旋转发生自碰撞。后续技能于是反过来收紧抓取条件：请感知模块在杯身找两个相对的点，接触法向要水平。这里要提前写下对象、相对位姿、接触与可达条件；当前观察只负责给这些点填上实测几何量，运动模板再据此求路径点，交给低层控制器。这组点换到另一种夹爪上未必够用。<!-- source-family:SF-2026-ARXIV-2609-16331 -->

这种分层提高复用性，却把失败面转向 grounding、collision 与 contract completeness。单一双臂平台和预定义词表不能证明跨 embodiment 可移植；契约或感知不闭合时应请求新 demo、fine-tune、人工规划或拒绝执行。

几何契约还可以把动作前提与完成条件显式分开：高层计划为每项条件声明 predicate key、对象引用、比较关系、目标值与连续帧窗口；perception 将目标、目的地与条件引用全部落到同一 object-centric workspace，geometry supervisor 再分别计算 Ready 与 Done。一个瞬时条件通过不批准步骤推进，窗口内各帧均满足才交给执行层；失败时返回具体 predicate/grounded arguments 与连续诊断，而不是只让 VLM 给整步一个成功标签。低置信或几何与语义复核冲突时重新观测、grounding；局部修正与完整改计划分别消费 timeout/retry budget，改计划保留已完成步骤并更新对象引用。<!-- source-family:SF-2026-ARXIV-2603-10675 -->

[Cybo-Waiter 的有限实机对照](https://arxiv.org/html/2603.10675v1)支持这条监控接口，但关闭整个 supervisor 的组合消融不识别连续窗口、几何或恢复各自的唯一收益；同一错误几何连续通过也不成为真实接触或安全证据。JSON 结构可验证不等于目标语义已闭合，示例目的地与 support 引用、窗口长度和 unknown 规则仍需任务 owner 明确；VLM 辅助不能取代低层约束与真实环境结果。多对象分割、深度与诊断、重观测/重规划、skill/MPC 求值和训练均付费，十次任务成功不授 deadline、near-miss 或全任务安全。对象身份、时序、接触或恢复预算失配时，暂停推进并保留显式 controller/人工接管与可核验的原 skill，不让连续 proxy 帧自行批准 physical commit。<!-- source-family:SF-2026-ARXIV-2603-10675 -->

### 从 Skill Postcondition 到 Next-skill Readiness Contract

单个 Skill 在干净初始状态下成功，只证明它能完成局部 postcondition；组合 Workflow 还要求其真实 terminal state
满足下一 Skill 的进入条件。于是 handoff 需要同时表达两类谓词：当前 Skill 做成了什么，以及下一 Skill 是否已
准备好接手。

```text
chained terminal observation and controller state
→ current-skill postcondition
→ typed next-skill admission predicate
→ accept, repair or abort
→ next skill under the actual chained state
```

例如，导航把机器人送到杯子所在的桌边，任务记录可以写「到达目标区域」；若杯子在远侧，手臂依然够不到。[一次只改变交接判据的对照](https://arxiv.org/html/2607.06256v1)固定任务、实例与检查点，把同区改成手臂可及，多识别出 12 次交接未就绪，多触发 25 次重新导航，救回了收音机任务。多报失败在这里是提前暴露问题；控制与执行仍是主要失败来源。这些是所测次数，不是现场误报率。

这种 contract 会增加 verifier latency、schema 维护以及 false accept / false reject，但能把 clean-snapshot component
test 与真实组合可靠性分开。VLM readiness judge 仍只是传感器，不是物理真值；接触、位置和安全条件应尽量由
环境或独立 controller evidence 确认。局部 Skill 测试继续适合快速回归，却不能替代 chained-state、恢复与停止测试。

技能库还可以从在线探索中产生，而不必每个 control step 都重新语言推理：冻结 coding agent 先经已有感知/规划/低层控制工具试验，把已观察到的工具成功编译成闭环程序，连同 preconditions、验证步骤、版本与 `Unsure` 异常保存；后续程序在适用条件内执行，条件不明或失败才交回 agent。这是把推理移到探索和适用域边界的分支，不是模型权重已学会新技能，也没有删除控制器、标定、工具文档或人类先验。[RAX 的必要方法与冻结测试](https://arxiv.org/html/2610.22496v1)还区分新 scene 中无 agent 监控、不可编辑/重试的 frozen bundle 与 agent-in-loop 运行，不能混为同一种自主性或复用证据。<!-- source-family:SF-2026-ARXIV-2610-22496 -->

编译减少成熟程序的在线 deliberation，却仍支付初探索、失败/reset、验证、新场景 rehearsal 与全部物理执行费用；少量代码改动的复用也不等 frozen zero-shot。实机反侧不能被最后成功覆盖：airfryer 十次运行中有 elbow 撞 camera 触发 safety stop，另有需 resume/recovery 的运行，仅四次 clean unattended；后补 guard 不构成事前安全证明，joint/workspace 限位也不识别全部 scene 碰撞。感知、precondition 或异常处理失配时，先停到可信边界、重新观测并由独立 controller/人工接管，保留已验原技能，不让可执行代码、`Unsure` 接口或程序成功自行签发物理安全。

技能的边界还应区分训练切分与运行结束：可以先按gripper事件把示教分成atomic片段，再让语言层从给定library组合技能，运行时用目标pose匹配提议结束，并为下一skill预测或检索起始pose、经场景costmap和planner连接。这里分别交接训练样本归属、完成代理与空间handoff，不因一次开闭或末端到位就证明物体任务完成。[DeCo的有限对照](https://arxiv.org/html/2505.00527v1)提供这条替代分支；其full/half周期措辞未齐，不宜照录精确切分状态机，组合新任务也不等学会library之外的新技能。原atomic能力与新组合成功须分验，少量真实组合有收益仍伴atomic反退，更多切分信息也并非每个数据量都更好；pose/costmap/RRT依赖几何支持，不能自行签无碰撞或接触安全。示教切分/训练、VLM规划、全部感知/桥接与真实闭环都付费；边界、完成代理或下一初态不可信时，保原单技能、显式前后置条件、重观测和可信planner/controller或人工，不用合法技能序列代替readiness验收。<!-- source-family:SF-2025-ARXIV-2505-00527 -->

组合还可以留在同一个动作策略内部，而不把每个原子技能都保存成独立controller再桥接：从当前RGB-D点云只取任务相关对象和关系，经图网络聚合后，与技能文字和末端pose共同条件化一份共享diffusion policy。[Compose by Focus的有限操作对照](https://arxiv.org/html/2509.16053v1)用这条输入分支缓解组合后的场景变化，但所需原子能力都已训练，子图与关系也依赖分割、深度和语言判断；它不是学会未见技能或得到完整环境状态。关系更新和模型预测完成只提供下一步条件，不是对象已达postcondition或碰撞安全的证明；单帧缺证、错误边及gripper点云不可得仍可误导动作。评估应区分完成子步骤的平均比例与整条任务全部成功，不能把较高部分分数当全链交付；部分原子任务反退和变化的数据/表示预算也不允许唯一归因于图模块。示教/原子训练、所有分割与点云、子图/关系制备、共享策略训练和真实闭环回归均付费；子图、技能支持或实时预算失配时，保留完整观察、显式前后置条件、独立原子技能/已验几何controller与停机接管，不由更紧凑的任务表示取得物理提交权。

<!-- source-family:SF-2025-ARXIV-2509-16053 -->

若已有原子 VLA 在各自示教初态工作良好，组合失败却来自前一 skill 的终态偏离下一 skill 的输入分布，可以先冻结它们，不立即重训整条链：检索下一 skill 示教的起始 joint pose，以当前关节与相机观测生成受限 controller-template 过渡，释放或安全放置物体、恢复姿态，再恢复下一原子 VLA。它改变的是 terminal→next-initial bridge，不是证明前一 postcondition 已足够，也不替代独立 readiness 与 safety gate；原子 skill 自身的精度失败不能由姿态桥接自动修复。初态本来对齐时，直接 sequencing 仍是更简单的分支。<!-- source-family:SF-2026-ARXIV-2602-09430 -->

[Sci-VLA v1 的受限组合证据](https://arxiv.org/html/2602.09430v1)使用固定平均示教时长打断 skill，而非通用完成检测；每序列仅 20 次试验，且剔除了代码生成与网络失败，不能当全部请求端到端可靠性。桥接增加示教检索、代码生成、网络延迟及 controller 验收成本，受限模板也不构成 formal safety。目标姿态不可达、观测过期、生成代码不可信或独立安全检查失败时，应停止、回退已验证 controller 或交给人；可安全采下游 rollout 的场景才另考虑后述 residual 训练，不能把领域任务成功升级为任意 skill chaining 保证。<!-- source-family:SF-2026-ARXIV-2602-09430 -->

Next-skill readiness还可细化到一个action chunk内部：对当前阶段必须建立或维持的物理关系声明commitment，只扣住依赖未成立效果的动作通道或时段，让仍有效的基础动作继续。冻结的base policy仍提出剩余动作；独立monitor用当前观测检查关系，局部correction只修改获准通道，预测可行的短prefix也不能替代跨越抓取、接触或释放checkpoint时的fresh evidence。这样把“阶段名称已经切换”与“所需效果真正成立”分开，不把monitor分类准确率当作环境真值。

一个受限分支以当前状态和base action为条件学习低秩residual，再从有序候选中选最小预测可行gain；这只是给定relation/calibration与候选集下的局部选择，不是全局最小干预或物理安全证明。作者fresh-base对照支持局部修复，却有更大gain过冲、个别任务退步与regrasp已恢复但最终失败；代价是correction训练、观测与在线校准，冻结base不等零训练成本。关系误判、无可行候选或复杂接触超出修复范围时，hold并重新观测、回退原controller/全局重规划或人工接管，不能用局部成功签发完整任务完成。[必要机制与反证](https://arxiv.org/html/2609.21908v1)。<!-- source-family:SF-2026-ARXIV-2609-21908 -->

训练和控制之间还可能出现另一种语义漂移：MPC 的目标、RL 的 reward 与阶段完成谓词分别手写，实际指向了不同的“完成”。在稳定的 typed operator 库与 scene frame 下，可先统一关系残差、单位、容差及 stage-entry snapshot，再分别编译这些消费者需要的成本或谓词；共享定义不等于数值函数相同，也不能替代外部 outcome 验收，语义版本与编译器成为新增维护责任。最终蒸馏出的视觉策略若不携带该程序，不能继承训练期程序的监控保证，仍需独立部署闭环。

关系约束还可以先服务示教生成，而不直接成为部署策略：先为手的原子操作与物体功能点/轴声明局部frame，让语言规划器提出逐步goal/path约束，再由终态IK和轨迹求解器分别处理；[受限双手分支](https://arxiv.org/html/2507.00833v1)还会随接触阶段调整参与碰撞检查的对象。这里必须把约束内容与检查权限分开：为允许抓取而暂不检查一对接触，不等该对象、整条路径或后续阶段已获安全豁免，生成脚本也不能同时担任独立验收者。绑定原子库、点/轴/坐标、被持物体关系、每阶段启用的检查与实际scene state，接触结束后重核完整约束；树搜索恢复的代码前缀不恢复真实物理状态。资产标注、模拟执行/reset、搜索与solver、示教筛选和后续policy训练都付费，偶然任务成功或更多示教不保证学得稳定动作。几何/接触权限、可行性或全预算不足时，保留固定检查配置、已校准原子controller、真实示教与独立回放/停机接管，不从模拟脚本可执行批准实机安全或任意长程组合。
<!-- source-family:SF-2025-ARXIV-2507-00833 -->

运行中的程序更新还会改变其它机器人的控制义务，而不只修好当前卡住的一台：局部stuck事件可触发模型替换控制代码，再把新程序传播给邻居；修掉一处阻塞的改写也可能顺手删除其它成员的检测分支。[这一受限群体演示](https://arxiv.org/html/2510.04774v1#S3)暴露的是变更传播后的验收缺口，代码本地生效、广播已收或一次hop成功，都不证明原检查和全队postcondition仍成立。部署验收因此要将旧/新代码、成员版本、当前物理状态、应保留的监测与许可动作一起检查；这不是首稿已实现原子广播、跨机器人回滚或实机shield，回退代码也不会把机器人送回旧位置。静态已验程序在环境稳定时仍更透明，不能为自动恢复而取消原安全义务。API等待、网络/传播、传感器、全部检查、候选修改与真实全队回归均计费；六台实机只一次demo，模拟20次17成功和删除stuck检查的失败不授分布式正确性。无法确认各成员检查、物理readiness或时限时，保原检查/已验控制、缩小更新与人工停机接管，不由局部恢复和代码可替换批准全队完成或物理撤销。

<!-- source-family:SF-2025-ARXIV-2510-04774 -->

Handoff是否可继续，还可能依赖过去的执行而非当前图像。一个条件分支把episodic memory同时交给动作策略与独立risk predictor，用未来有限步内是否失败的轨迹标签训练后者：历史为它提供当前observation没有的条件，但这类预测是有限horizon的失败sensor，不是当前环境的安全真值，也不能直接取得动作提交权。需分别冻结策略版本、memory检索规则、标签horizon与环境，否则策略或历史更新后，原校准可能失效。

历史检索和额外监督增加计算、存储与控制延迟；缺失、错误或过期记忆也会误导sensor。作者模拟实验中，保留verifier但移除其memory输入造成较小退步，不等于没有memory时verifier全无作用。回到已记录checkpoint的动作目标也不恢复物理状态，尝试次数有界仍需重新验readiness和safety envelope。记忆缺少支持、延迟超界或动作不可逆时，保留短horizon反馈、forward correction、safe stop或人工接管；模拟成功率不能升级成真机实时或恢复保证。<!-- source-family:SF-2026-ARXIV-2604-18791 -->

#### 用下游成功估计训练 Handoff Quality

运行时反复碰到「已到桌边、仍够不到」，可以改导航的训练信号。[一种从末阶段向前训练的方法](https://arxiv.org/html/2607.16506v1)冻结基础策略，另学各阶段的残差动作。末阶段按自身成功条件训练；固定这份下游策略后，从上一阶段产生的多种终态各重跑下游若干次，用成功次数训练一个读终态观察的预测器。训练上一阶段时，把本阶段成功指示量乘以下阶段的预测成功概率作为奖励。修正加在动作上，不是到达后只给终点改个分数。

设两个停靠点都达标，后续十次抓取分别成功八次、两次。只看导航奖励两个点都是 1；若预测器复现这两个频率，奖励变为 0.8 和 0.2。没完成导航时，第二个因子再高，乘积仍为 0。这个算例解释了为什么要让当前动作考虑交接质量，不说明两次小样本试验足以校准成功率。

这改变的是局部 action proposal，不是让 visual predictor 拥有物理 truth。foresight value 必须绑定 downstream policy、simulator、phase definition 与 checkpoint；policy 一旦更新，旧 label 可能失效。residual 还需受 action/safety envelope 约束，并用 actual chained success 验证，而不能只看 predictor score。

收益是把 credit 从当前 subtask success 延伸到 next-skill readiness，代价是额外下游 rollout、label bias、phase-specific state 与在线 RL 成本。任务没有稳定 phase、真实硬件无法安全采样或 base policy terminal state 已足够时，直接使用 readiness gate/repair 仍更合理。当前证据只有一个三阶段 Isaac Gym wrench task，不证明 real-robot transfer。

## 协同控制：局部策略与联合约束

### 从单体控制到协同通信与可回滚 proposal

左臂端托盘，右臂放下 C7。两臂各有一条无碰撞的单臂路径，却可能在同一时刻穿过同一处。反过来，右臂刻意跟着托盘向右，若只把它当抖动滤掉，杯子又会落在托盘外。前一个错误要查两条带时间的路径能否共存，后一个要查控制信号里哪部分运动必须同步。

同一VLA联合输出双臂命令时，也可以先把共同协调与每臂调整分开，而不立即拆成两个完整策略：由同一hidden state产生shared latent和两份residual，各自投影后相加成原joint命令接口。任务先验再选择稀疏残差、共同运动或时间同步监督，塑造消费者能读取的分工；这种结构不证明latent天然具有唯一语义。部署滤波可比较residual相对shared的幅度及两臂残差的对向关系，调节低通系数，避免把所有精细调整一律当抖动压掉。[Co-VLA的受限EMA对照](https://arxiv.org/html/2606.20285v1#S4.SS4)中，更平滑并不对应更高任务成功，支持按当前协调结构选择过滤，而非只最小化动作波动。

该系数调的是joint命令的低通读取，不是力/阻抗控制或独立安全屏障。坐标/关节配对、shared/residual投影、loss选择、阈值与控制时钟须共同验收，残差被判噪声仍可能是分布外必要动作；结构分解单独在部分任务退步，额外滤波也非各OOD切片更好。更密集的并行示范能缩短成功轨迹，却可能显著降低学习成功率，不能把示范生成时间换成闭环收益。多头适配、数据与控制调参、完整模型推理和真实rollout都付费；任务结构、滤波或物理约束不合时，保留原joint head、较简单已验平滑、短chunk重观测与可信低层controller，必要时停止，不由可解释latent批准执行安全。
<!-- source-family:SF-2026-ARXIV-2606-20285 -->

两个执行器共享目标时，联合生成完整动作最直接，却可能让模型同时处理过多配合关系；完全独立生成又会遗漏对方的后续路径。一条受限分支先生成 leader 的完整 trajectory，再把它作为 follower 生成的条件，把联合问题改成有顺序的条件分解。这里的 leader 是提案顺序，不是更高的执行权限；两份轨迹仍须按同一时间轴、坐标和任务约束联合检查，换先后顺序也可能改变可达的候选。

[有限双臂 ICL 对照](https://arxiv.org/html/2604.20348v1)支持这种 factorization 与示例供给选择，部分任务仍比 joint 生成略差，新的 debate 也会变慢并退步。Leader 错误会传播给 follower，多样候选、judge 与完整 trajectory token 都计费；较低并行中位时间不等 token 更少，模型自评也不是物理 validator。耦合太强、候选失配或质量/预算回归时，保留 joint proposal、固定示范与独立低层 controller，不以模拟成功率批准真实双臂安全。

高阶协调也可以留给显式搜索，而不要求生成器见过所有成员组合：先由共享单臂模型为各臂独立采样候选，将整队的候选索引组合交给碰撞检查；出现互臂冲突时，既可换用已有候选，也可把冲突对方的状态变换到本臂坐标，交给只在双臂示教上训练的模型扩充本臂候选，再检查整个组合。[DG-MAP 的受限模拟对照](https://arxiv.org/html/2509.08160v1)支持这条训练支持与在线协调分工，但修好一对不保证不撞第三臂，也不能修复所有单臂候选固有的自碰撞；成对支持不提供任意团队的完备性或物理安全。超时返回的 best-effort 与已经验收的无冲突计划必须分开，部分执行也只能消费明确核准的前缀，不能由含糊的冲突时间索引批准动作。单/双臂示教和训练、重采样、全组合前向模拟与实际执行均付费，模拟中排除的物体或箱体碰撞不能升级为完整任务安全；多体耦合、形态或预算失配时，保留联合候选、显式几何规划、较短窗口与可信低层 controller，必要时停止执行并重新规划。

<!-- source-family:SF-2025-ARXIV-2509-08160 -->

另一条分支把整队的短轨迹直接作为联合生成对象，而不先为每个成员选候选：每个 robot token 承载一段动作，在训练支持内，改变参与的 robot token 数量可让同一接口接不同队伍，trajectory mask 则把已有成员的轨迹固定为其余生成的条件。联合表示仍可能只盯目标、绕过地图；[受限二维规划分支](https://arxiv.org/html/2606.15550v1#S4)在训练时增加局部 occupancy 与较远 waypoint 预测，再在部署移除这些辅助 head，但 occupancy 有益不等所有辅助任务单调增益，额外 waypoint 在对应消融中反退。已知轨迹、地图支持和成员 mask 必须与当前时间轴一致，最多十个 padded 成员的实验不授任意团队泛化；小感知范围与局部极小值仍可失败，也仍需独立 safety shield。联合 proposal、所有去噪与地图处理、训练和真实闭环都计费，不能把 feed-forward 名称当单次调用或碰撞证明。地图、条件轨迹或预算失配时，保留显式联合检查、原候选搜索、短窗口与已验 controller，不由生成的整队轨迹直接批准物理提交。
<!-- source-family:SF-2026-ARXIV-2606-15550 -->

#### 控制器分开后，传什么、传几次

当团队由完整VLA组成时，还可保留每臂自己的感知、推理状态与action head，只在共享语义、peer latent和action intent三个计算边界交换表示；增加成员不必扩大一个中央joint action head。接口应描述信息的功能、语义与生成阶段，而不固定所有架构交换相同tensor：一种readout策略在末端线性融合，迭代action expert则在prefix和denoise内部接入peer信息。[VLA-Fabric的受限比较](https://arxiv.org/html/2610.23018v1)支持这条组织分支，AVG/RAW或Linear/Transformer却无一致全胜；Common-first适配也是费用和收益的一部分，不由模块名称认证最优通信图。<!-- source-family:SF-2026-ARXIV-2610-23018 -->

独立训练/推理无交互的policy，与Full训练后只在推理移除通信的All-off不同；后者下降含分布移位，不能全归不可替代的信息。可分解Stack3只90.5→91.0%，共同支撑/交接任务改善较大，但Arch4仍仅5%；四项真机各25trial也不签安全。当前只有同构、固定角色、至多四臂静态图，跨架构重实例化不是异构policy直接互通；表示时钟、网络延迟和通信净成本尚需实测。各local模型、适配/同步、传输与联合碰撞检查全付费，耦合弱时保留独立策略，接口失配时回退已验joint proposal、显式协调与独立controller，不让局部action ownership代替团队约束验收。

多车或多机器人协同把 observation/action schema 扩展为带 sender identity、freshness、信任和带宽预算的消息。一次 forward 联合生成动作、waypoint、reasoning 与 communication policy 可以减少显式 handoff，但不能消除消息延迟、恶意或异构 calibration；闭环 benchmark 只是公开 baseline，不是道路安全证明。

消息有来源和时间戳仍不足以帮助决策：若 receiver 需要的是 sender 看到的危险物，纯位置/运动学广播可能遗漏关键观测。一个受限分支让 sender 发送冻结、共享编码器产生的低维感知 latent 与位置锚点，receiver 在固定带宽和延迟下学习路线选择；编码器版本、坐标与失效期限必须共同定义消息语义。它用更丰富的跨机观测换编码器一致性、分布漂移和受污染 latent 风险；即使消息足够，连续控制中的探索也可能找不到正确动作，必须把**可达动作与控制目标**另行验收。单一场景的视觉路由实验和真机 hazard 解码不证明真实机器人协作成功；编码器不一致或网络不可信时回退显式几何消息、保守停机或人工确认。<!-- semantic-body-binding:SF-2026-ARXIV-2609-23269 -->

即使消息表示与定位接口相容，共享观察是否有用仍取决于 receiver 的任务和 peer 实际覆盖的空间。独立任务的机器人可以先维护各自拓扑记忆，识别共同地点后融合 peer 的节点与边，再由原 policy 消费；评价却必须把“谁被安排为 peer”与“如何融合”分开。按 ground-truth 轨迹重叠挑选 peer 会提供更有利的观察供给，固定 primary episodes 并不能消除这项先验；实际部署应另验随机或真实可得配对。同点的 simulator ID 和学习特征匹配也是不同证据，后者的 confidence-to-distance 映射不自动认证米制几何或道路可通行性。<!-- source-family:SF-2026-ARXIV-2603-20804 -->

融合生命期又改变供给：只在首次相遇共享一次，与持续接收双方之后的新观察，不是同一条消息预算。Co-VLN 的有限 R2R 对照中，一次融合提高 success 却降低 path-weighted success，持续/双向/较早触发在该静态设置更好；更多按真实答案路径优选的 peers 也会饱和或使部分指标退步，不能据此宣布越早、越广、越多总优。所有 peer 探索/编码、匹配、传输、记忆融合与额外 prompt 都计费，单任务路线长度不代替 fleet 总预算；无重叠时回原导航也不免检测成本。匹配或时效不可信、任务覆盖不足或通信成本抵消收益时，保留单体记忆、受限共享/重观测与独立 controller，不以合并图或局部导航成绩签发物理安全。[必要评价与反侧](https://arxiv.org/html/2603.20804v1)见 §3.3、§4.3–4.4。

#### 验证动作时，机械臂已经动了多少

模型之间也能分工提案和复核。但若把这理解成小模型先试写、大模型通过后才执行，就会算错需要补偿的动作。[SpecVLA 的并发示意](https://arxiv.org/html/2608.15636v1)中，主模型先给一串预测动作，小模型 sVLA 利用新输入估计当前应做的动作，拿它和前一轮预测比较。同时主模型已开始算下一串。预测相符就提前终止这次备用计算；不符才把它算完。比较的是两份模型输出，不是夹爪实际效果。

运动也和计算重叠，所以拒绝并不只意味着浪费算力。该方案假设最迟做完一个运动原语就能核验，这一步尚未产生不可逆变化，可以反向运动补偿。在空旷处伸手一小段或许成立；若恰好碰动 C7，手臂退回原位，杯子仍在新位置。要先核实一次原语可能造成的最大变化、补偿路径和补偿后实际状态；接触可能早于核验时，缩短提案也未必够，应把验证放在动作之前，否则拒绝下发，交给低层安全控制器。

系统加速还可流式复用跨 step KV、缓存中间 diffusion state 并融合 kernel，但这些收益必须服从 control frequency、sensor freshness 和 safety envelope。固定重算在环境变化快、缓存失效难检测或安全优先时仍然成立。

## 典型 failure modes

### Wrong but coherent plan

规划仍按遮挡前的位置 4 去抓 C7，生成的视频里杯子也没动，动作与视频完全一致。只有把目标同重现后测到的 5.5 比，才看出两者错在同一份输入。验收应读独立的环境证据。

### Stale action chunk

若闭爪之后检测到滑落，即使「抬起」仍在截止时间内，也已失去持物这一前提。先抢占尚未发出的后缀，核实在途命令及受力，再按新状态重规划。超时检查只能排除一类旧指令。

双臂共用的时钟还会产生等待。计划中左臂 20 ms 就位，右臂 40 ms 才需要托盘。左臂晚 15 ms，右臂仍可按时继续；晚 30 ms，右臂新增的等待只有 10 ms。是否值得另算路径，要看这 10 ms 能否追回，还要扣掉停发、求解与恢复的时间。

团队中的延迟还须区分“自己变慢”与“已经让别人额外等待”：在可信动作依赖图中，以真实完成确认更新后继的预计起止时间，再按动作汇合后的等待扣除原计划基线；只对超过阈值的依赖阻塞提议付费搜索替代路径，而不因任一成员慢就重建全队计划。[受限执行研究](https://arxiv.org/html/2509.10284v1#S3)修正的是等待触发位置，ADG与retiming/rescheduling/replanning分层承自前作；等待升高只表明可能有改善，不证明已找到更好计划或最优重规划时点。停发新动作、等在途动作、求解和重建依赖均计费，有限单次阻塞模拟与较短中位求解不保证尾部deadline或连续碰撞安全。图版本、实际完成与当前可执行前缀必须共同验收；状态不可信、解算超时或净收益不值时，保留已验原计划的安全等待、保守重观测与独立controller，必要时停机或人工接管，不由新的无冲突离散路径直接批准物理effect。

<!-- source-family:SF-2025-ARXIV-2509-10284 -->

依赖图还可以在执行前估计候选计划的代价，而不只在阻塞后触发重规划：保留各机器人动作顺序与跨机器人让行边，让学习器从动作和图结构读出完成时刻或其分布，再由planner按期限计算penalty。[一条受限多机器人分支](https://arxiv.org/html/2511.21886v1)以此替代每格固定时间，但预测的是给定执行模型下的代理，不是真实deadline尾概率或安全证书。神经推理与建图也占搜索预算；等迭代更好仍可能在固定wall-clock下因少搜而退步。更换代价还会破坏原搜索保证：若高层新增约束能改变转弯和执行估计、让penalty下降，就不能继承只按离散路长证明的CBS最优性。应同时绑定地图/动作依赖、控制动力学、label来源、人工期限分布、predictor及planner版本，分验估计误差、期限实际达成与完整求解费用；仿真标签与分布头不等现场校准。训练仿真、建图、全部预测/搜索和真实执行回归均付费，模型或时限失配时保固定保守代价、已验原路径与安全等待/独立controller，必要时停止接管，不由较小预测误差或更低平均penalty批准最优与物理提交。

<!-- source-family:SF-2025-ARXIV-2511-21886 -->

### Coordinate-frame mismatch

相机坐标、桌面坐标、末端坐标和关节空间不能直接传同一个数。35 mm 加上本例的相机原点偏移 2 cm 是桌面目标 5.5 cm；把 5.5 当作从位置 4 出发的增量就会到 9.5。下发前校验坐标系、单位、绝对或增量模式与标定版本。

### Error amplification across modules

若生成画面里的杯子向右漂，运动估计再准确也会追错目标。沿图像变换、视频生成、运动估计、动作重定向和控制器逐处换入可信输入，比较变化最早在哪里出现、经下一步被放大多少；替换上游时要保证下游仍接受相同坐标与时钟。

### Sim-to-real overconfidence

模拟中夹起，实机靠人扶住才没掉。把接触参数和感知延迟分别扰动，找出各自影响，再用实机全部试次报告无人完成、人工干预和失手；只重放最终成功片段会把保护措施算成策略能力。

### Control authority leakage

如果超时重试能把旧提案直接交给执行器，首次检查再严格也没用。重试必须同样核验当前权限、版本、状态和物理约束。平台允许调用技能，不表示低层允许此刻闭爪。

## Edge 与云的分层

云端据旧图批准把 C7 放下，断线期间人已取走托盘。重连后，回传「曾看见托盘」能补足历史，却不能恢复放杯的前提。高层语义规划可以上云，低层控制与紧急响应要能在本地独立运行。由此需要事先约定：

- 网络断开时最低安全能力是什么；
- 云端 result 的最大有效 age；
- 敏感 sensor data 是否可上传；
- device capability 和 model version 如何协商；
- observation、proposal 与执行 evidence 如何在弱连接下同步。

Edge 的能力更新也不能退化为“把不认识的图像交给云回答一次”。对于可重复出现的本地新类，一条条件路径让云端 VLM/LLM 提出新类名称与配置候选，由受治理的训练流程用站点条件化数据重训并验证 compact classifier，再作为新 artifact revision 部署端侧；最终本地分类不应依赖每次联网。它把按次云调用转成版本化端侧能力，付出的代价是云标签误差、自训练污染、再训练能耗、站点漂移和断网时无法更新。固定类别、少量未知项或云端始终可用时，静态端侧模型加有界云回退仍更简单。公开证据只有 30 站点回放、Jetson Orin Nano 推理能耗测量与估算通信能耗，不能把作者节能率当作现场链路或普遍收益；发布仍需站点 holdout、错误标签审计和回滚。<!-- semantic-body-binding:SF-2026-ARXIV-2609-22897 -->

端侧量化和编译怎样映射到执行计划，见[第49章](../part-05-inference-system/49-tensorrt-llm.md)（`INFER-TENSORRT-LLM`）；资源放置见[第63章](../part-06-ai-infrastructure/63-gpu-scheduler.md)（`PLATFORM-GPU-SCHEDULER`）。本章验收的是在该部署条件下，哪个时刻的提案仍可进入控制环。

## 工程实践

记录一条 40 ms 的「闭爪」时，若 38 ms 已触发中断，应写清它是原始提案、已被拦截，还是已发出但未确认。三者可以有一模一样的动作向量，却不能都教给动力学模型当作实际输入。还应保留拦截原因，以便回放时检查新策略有没有重复提议同一错误。

机器人经验要跨设备、任务与时间复用时，`observation/action` 两列已经不够。每条记录至少要绑定 embodiment/body revision、action schema、task/scene、coordinate frame、unit、calibration、timestamp、policy/controller version、execution trace、outcome 与 provenance；能力特有字段可以扩展在稳定的水平 identity 之上，旧数据只能经显式兼容与重标定进入训练。标准化提升可组合性，却会增加采集负担，也无法自动消除硬件差异、隐私/IP 限制或 sim-to-real 偏移；跨 embodiment 语义不成立时，专用 schema 与隔离数据集仍是正确选择。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-19769 -->

1. 为 observation、action、frame、unit 与 calibration 建 schema registry。
2. 将 high-level proposal 与 actuator command 用不同类型隔离。
3. 为 action chunk设置 revision、deadline、lease 和 cancel semantics。
4. 记录 policy/controller/safety versions 与真实 outcome。
5. 对每层 interface 做 replay、perturbation 和 failure injection。
6. 报告 trial denominator、intervention、near miss 与 tail latency。
7. 保留 verified skill、teleoperation 和 stop 作为共存路径。

### Batched Environment 需要持久且可寻址的状态池

每轮重建模拟器容易隔离，但训练器若只需要每个环境再走两步的结果，重复初始化或取回整条轨迹就多做了工作。[一个 MuJoCo 批执行器](https://arxiv.org/html/2605.24922v1)常驻每个环境的模型副本，每个工作线程另有求解用的临时数据。调用者仍要传入全批状态：`step` 推进并返回末态，`forward` 可以只重算传感器而不前进，站点 Jacobian 也能按批查询。执行器持有模型，不等于它替训练器保存了每一段历史。

例如批里只有环境 1 结束，就只给该行做 reset 和相应的参数随机化，环境 0 继续从上次末态走。工程上应把环境编号、回合、模型配置、种子和批中状态对应起来；环境 1 上一回合迟到的动作不能写入本回合。隔离、回收和故障恢复会变复杂。小规模可保留独立进程，需要全轨迹时仍可用原批量 rollout；受测吞吐不能推成实机控制时限。

<!-- source-family:SF-2026-ARXIV-2605-24922 -->

环境池与模型副本池也不必一一绑定：模拟器主要消耗 CPU、渲染与模型推断又使用不同 GPU 资源，可让多个 simulator worker 共享少量 policy replicas，再用真实 workload 的短 probe 分别选择两种并发。[RoboScope 的受限评估执行](https://arxiv.org/html/2611.03850v1#S3.SS3)保留 benchmark 的初态、终止和评分，让模型接口自带预处理与动作映射；共享一份权重不表示共享 episode 状态，history、cache 与 action queue 仍须按 episode identity 初始化、读取和释放。确定 manifest 后分片，合并再检查 coverage、唯一记录及 native 聚合；worker 失败可丢弃局部结果、按工作项回放，副本退出或记录冲突却应中止，不能以补齐文件数冒充完整可比的 evaluation。

省去观察也必须由消费者合同决定：动作 chunk 之间若 policy 确实不读取新图像，才可只在声明的 chunk boundary 渲染，同时仍逐控制步推进 physics、执行动作和检查成功；视频、点云、随机光照或需要逐步状态的 policy 不能继承这条捷径。固定 checkpoint、相机/动作处理、episode/seed 与软件版本后，应另验逐 episode outcome、terminal step 和成功率的预定等价区间；平均成功率相近不证明路径完全相同，并发与渲染节奏也可能改结果。倍率须分别绑定 GPU 数/显存、CPU 配额、MPS、workers/replicas 与计时边界，不能把四卡与 runtime 联合收益叫单卡或单机制加速；初始化、全部搜索/失败 probe、cache 制备、formal rollout、重放和协议/质量复验均计费。状态隔离、观察消费或净成本不合时，保 native cadence、单 worker/已验配置与 benchmark 原规则，不由更高吞吐签发模拟等价、实机安全或实时控制资格。<!-- source-family:SF-2026-ARXIV-2611-03850 -->

持久环境池还要区分“共享资产来源”与“每个环境正在运行什么场景”。任务需要不同布局、障碍与地形时，可先让asset常驻cache，再由各environment抽取资产组成各自scene配置，并将观察、奖励与动作批量放到GPU计算；这让场景多样性不必以每轮重复加载资产为代价，但不证明可变physics状态已经正确隔离。[Urban-Sim的受限对照](https://arxiv.org/html/2505.00690v1)把同batch不同scene称为asynchronous sampling，指的不是actor–learner异步、无阻塞换场景或多GPU线性扩展；只有一个scene时两法相同，多scene收益还包含训练覆盖变化。Asset/cache版本、scene配置/seed、各环境运行状态与policy身份须分账，environment-step FPS、含推断/训练的吞吐与最终任务质量也分别验收；缓存容量、生成/加载、渲染/physics、全部学习和调参均付费。资产容量、分布支持、隔离或净质量不合适时，保留同scene原向量环境、冻结场景集与较小批次，独立核真实闭环；更高仿真吞吐或程序生成的更多场景不能签发真实机器人安全。<!-- source-family:SF-2025-ARXIV-2505-00690 -->

### 条件化机制分支与共存边界

一轮模拟可能「任务失败」却已经移动了夹爪。即使训练、记忆检索与流式推理都正确，启动许可也要单独验。


任务不完成也可能已经越过启动边界：固定初始 state 与 fixtures，只改 instruction，分别测授权启动、选择了什么任务、该任务能否完成以及是否发生运动，而不以低 designated-task success 代表没有动作。[受限 VLA 压力测试](https://arxiv.org/html/2610.41609v1)支持这四份行为分母，不证明内部没有相关 representation；empty/non-start/hold gate 的校准人口可能重叠，压制错误启动也会伤正常任务。阈值开发、重复 rollout、全部 gate 与正常任务回归计费，模拟 interlock 不等真实 actuator 部署；授权、支持或代价失配时，保显式启动许可、可信外部 gate/controller 与停止，不让任务选择能力替动作授权签字。<!-- source-family:SF-2026-ARXIV-2610-41609 -->

### Learned Controller 必须位于可验证的 Runtime Assurance 之内

端到端策略能覆盖传统控制器难以枚举的场景。但若它提议越界，继续等它自己改好就会耗掉最后的接管时间。Simplex 类结构另留一条已验证的保守控制路径，由运行时监控器决定何时允许学习控制器、何时切换。要把监控、切换瞬态和保守控制器起效前的运动一起算进去；等到已经离开可恢复范围才接管就晚了。

[协同方案有两条方向相反的信息流](https://arxiv.org/html/2605.08190v1)。安全层可以把违反的约束退回去，请模型重算；新提案仍过同一检查，不合格就由安全层覆盖。反方向，安全层若能读车道信息，有机会区分本车道和邻道的障碍，减少误接管。但若车道判断与受监管的障碍检测会被同一故障同时带偏，新增输入就让故障绕进了保护路径。原文定理 2 的保证依赖指定的故障独立条件，不能靠接两个输出头获得。工程中重算赶不上接管时限就不能等；超出监控假设时按保守流程停机或移交人工。[受限证据：arXiv:2605.08190v1]

<!-- source-family:SF-2026-ARXIV-2605-08190 -->

运行时报警还要在实际可采取动作的时点验收。假如成功的 episode 提早结束，而失败都等到 timeout，把全程最大风险分拿来比较，长 episode 只因多观察了几次就更容易出现高分；结束长度本身甚至已暴露部分标签。[受限的扩散策略报警对照](https://arxiv.org/html/2612.02664v1#S5.SS1)先用保留各轨迹长度的随机对照诊断这一偏差，再固定某次重规划，只取当时仍在执行的轨迹和当时可见的前缀，测试风险分能否预测之后的结果。较晚决策能看到更多，但也缩短了接管余量，两次比较须保各自人口与时钟。

这种预测能帮助决定何时让出控制，不证明接管之后会成功。在所测配对实验中，报警后照原策略简单重采样未显示可靠的成功率改善；报警、接管权限及经验证的 fallback 仍是三个对象。应另测误接管、提前量和实际回退后的闭环结果；没有可信 fallback 时，不能拿全轨迹分类分数批准继续执行。<!-- source-family:SF-2026-ARXIV-2612-02664 -->

直接验证大型生成planner往往受网络规模和多步外包络膨胀限制，另一条分支是先冻结它提出的reference，再只训练读取未来参考误差的小tracking controller，把该controller、声明的动力学和有界扰动展开成可核计算图。[受限的局部稳定分支](https://arxiv.org/html/2509.19688v1)对每条固定reference求全horizon reachable外包络，只有每步包含于safe set且终端进入goal才收进库；较小网络利于收紧边界，却不因参数少或训练罚项而自动安全。上线时先检查当前初态属于该证书域，再在合格reference中选择接近新proposal的路径，不能只凭nearest距离跨域借用证书。这个证书不覆盖生成模型的全部输出，外包络碰障也只表示未证安全，不证明真实必碰；有限K步reach-avoid更不能省去终端与重接条件而称永久不变。更大的库可在确定动力学、局部安全支持和采样概率等条件下减少干预，但筛掉失败样本会改变原分布，收足C个通过样本不等只付C次计算。轨迹与controller训练、全部失败采样、闭环验证/partition、库维护和在线选择/碰障及真实控制都计费，秒级离线证书生成不能拼到毫秒查询上当完整实时性能。动力学、扰动、初态或库版本失配、无合格reference或预算不足时，保留原已验controller/保守planner、重新验证或停机，不让局部证书和有限实机示例批准开放物理安全。

<!-- source-family:SF-2025-ARXIV-2509-19688 -->

对离散动作，约束还可以进入policy的logits，而不只在选完动作后替换成固定fallback：在已知状态与预测动力学下，枚举下一步动作的约束结果，硬分支屏蔽不满足给定安全不变式的候选，软分支则按robustness重加权以保留部分任务进展。[受限导航对照](https://arxiv.org/html/2509.01728v1)中，硬屏蔽与固定安全转向的约束满足率相同，任务成功仍有损失；软权重恢复部分成功，却允许更多违例，不能把它称为硬安全shield。该一步合同依赖准确状态/动力学、合法初态与非空可行动作，不能外推任意STL时序可延展性、模型误差下保证或真实机器人安全；全部动作被屏蔽时必须交可信fallback或停止，不能强行归一化。状态估计、逐候选预测/逻辑评估、权重调参与真实执行验收均付费，仿真少量episode及基础policy曾上真机不证明本过滤器已实机。前提或净任务收益失配时，保留已验收的Simplex/独立controller与短horizon重观测，不让较高proxy robustness替actuator提交权。

<!-- source-family:SF-2025-ARXIV-2509-01728 -->

感知不能精确标定时，安全过滤器也不能只消费一个最可能 state。在已知有限状态转移的模型中，可将观测概率限制为区间，逐步维护包含可能 posterior 的 belief 外包络，再对每个候选动作求最坏 belief 下落在安全动作集合的质量；达到门槛才允许交给后续执行层。双线性 posterior 更新可经外松弛与归一化变换落到 LP，但模板、正分母和包含性必须成立；外包络扩大通常换来更保守的准入，而不是额外的物理事实。

举个两状态的单步算例。夹爪可能已对准，也可能还偏着；假定只有对准才允许闭合。若对准的后验概率可能在 0.72 到 0.96 之间，门槛为 0.9，取最乐观值可以放行，取下界则不行。若补测把区间收窄到 0.92 到 0.96，才通过这一关。若另有一个等待动作在两种状态都可行，它的安全质量下界就是 1，但一直等未必能完成任务。

[受限 POMDP shield](https://arxiv.org/html/2604.20728v1)给出这条机制的有限实例，不提供完整轨迹安全证书：按完整 observation history 的当前安全质量下界，不能直接乘成“此前从未离开安全集”的概率下界。区间校准、belief 更新、离线动作集合和每步 LP 都需计费；感知漂移、模型失配、LP不可行或停滞时，应拒绝这份准入并交 verified fallback/停止，不能用采样得到的 belief 子集继续声称原 worst-case 保证。此处只采用条件化一步过滤，不把本文仿真签发为真实 VLA 的物理安全。

安全过滤器本身也要分别验收表示的三种消费者：当前图像的失败分类、候选动作的安全价值，以及预测下一状态的动力学。一个视觉 backbone 在第一项上更准，不保证其有限维状态和相同训练预算适合后两项；用 critic 直接评价当前候选动作，与先预测下一 latent 再取安全价值，又承担不同的误差与费用。[受限模拟对照](https://arxiv.org/html/2509.14758v1#S4)中，为 HJ 目标微调视觉表示通常减少违例，却也可能更保守、降低任务成功；改变 encoder 后，原先按冻结坐标训练的动力学不能直接沿用，需要重新配套训练和验收。这不是由分类相关性或精确已知动力学的 HJ 定义获得的真实安全证书，印式边界符号未闭时也不应照搬过滤 recipe。应共同保存 encoder、状态/历史与 proprioception 编码、critic、预测器及切换门的版本，分别测实际违例、任务进展与完整闭环时限；critic-only 也不自动取消形成状态所需的历史更新。参考控制器数据、失败标签、全部表示/价值/预测器训练与重训、在线编码/预测和独立控制回归均付费，局部平均毫秒数不替 sensor-to-actuator deadline。表示兼容、状态支持或风险无法确认时，保留配套验收过的冻结分支、缩短执行段、重观测并交独立 controller 或停机，不让更强感知或 learned safety 名称获得动作提交权。

<!-- source-family:SF-2025-ARXIV-2509-14758 -->

训练时增加热成像等辅助模态，也不能自动补足部署仅RGB的状态：可用多模态重构和历史动力学学习latent，再由安全value消费，但必须分别检验部署观察是否能在动作前辨认危险、历史是否含必要线索，以及latent能否支持恢复。[Latent Safety Filters的受限构造](https://arxiv.org/html/2510.06492v1#S3)中，RGB只在离开热区后显示已发生过热，策略可能学会避免看见失败而非避免真实失败；辅助监督和较好的重构不能消除这种观察别名。RGB+IR部署与仅训练用IR是不同信息合同，五步历史也不等十六步想象已获真实新证据。近似HJB value、正margin及挑出的较好checkpoint不认证真实安全集，温度标签与物理标定亦须独立核。传感采集、遥操作、全部表示/动力学/value训练、想象与真实控制回归都计费；隐变量不可辨、时相关或标定失配时，保可靠额外sensor/显式约束、已验controller与受控停止接管，不由多模态训练、latent预测或较低表观失败率批准不可观测风险已解决和开放安全。<!-- source-family:SF-2025-ARXIV-2510-06492 -->

当安全约束要在运行时由失败图像指定，过滤器还需把“哪些观测算同一种失败”与“从当前状态是否还能避开失败”分开。[受限的latent约束分支](https://arxiv.org/html/2509.19555v1)另训failure projector来度量当前图像与约束图像的相似性，但保留原动态state供value和备用policy消费；把两者都压进失败度量空间可能丢失恢复所需的运动信息。正图像对上的conformal召回只约束相应可交换人口中的相似性，不给value近似误差、每个新约束或真实全轨迹安全背书；阈值人口、encoder/world/value和执行门应共同验收。精确value固定点随常数margin平移的性质，也不能补上这些近似误差：有折扣的正value不必表示永久可恢复，短链在当前和下一状态都取正值仍可最终进入失败。因此新constraint不只是换一张图，训练见过的支持、动力学与实际动作介入必须另验。有限仿真和低维实机回放支持这条分责，不授任意新危险、开放机器人或实时安全；交互/失败标签、world与projector训练、校准、value与备用policy、在线预测和独立控制回归全费保留。支持、校准或deadline失配时，回到已验收约束/独立controller、重观测或停机，不让召回率或正value自行签发actuator权限。

<!-- source-family:SF-2025-ARXIV-2509-19555 -->

安全层即使没有触发告警，也可能持续改写每一步动作：常态 steering、throttle 或速度限幅是一种 actuator transform，不能和“异常时切换保守控制器”共用一条 intervention 计数。上层意图更早预见危险后，可能提出幅度更大的规避动作；静默限幅若截断这类动作，会让高层原本提出的规避路径在执行边界失效。因此应分别记录 proposal、限幅后的实际 command、限幅是否绑定、显式 monitor 触发与最终轨迹，并在加入安全层后重新测 intent-consistent progress 和停滞，而不能只凭“零次告警”宣称组合无干扰。简单固定限幅在动作幅度本来较小、动力学边界明确时仍合理；若它频繁截断必要规避，应调整已验证包络或回退保守控制，不应让模型自行绕过 shield。

[一项 CARLA 驾驶实验](https://arxiv.org/html/2604.01723v1)中，结构化场景说明单独使用时的 Driving Score 为 40.45，叠加语义安全层为 35.74；作者另一次日志检查中，显式方向冲突与停滞检查在 96 次 route-check 均未触发，但常态控制限幅仍运行。这个对照揭示了组合验收不能只统计显式切换；“限幅造成下降”的解释与日志相容，尚缺直接去除限幅的消融，也不能外推到真实道路或其他 VLA/控制器。<!-- source-family:SF-2026-ARXIV-2604-01723 -->

### Passivity Shield 把语义 Proposal 与 Contact Authority 分开

让 VLA 直接输出电机指令，在低速、自由空间和可逆动作中接口最短；进入接触操作后，语义模型的低频输出可能在到达时已经陈旧，错误 compliance schedule 还会向物理系统注入能量。仅在输出端裁剪 joint、force 或 workspace 虽能挡住越界值，却不能说明一次时变质量、阻尼或刚度切换是否仍满足接触端的能量约束。

更严格的分权方式是让 VLA 只拥有低频 semantic binding、task stage、recovery intent 与 diagonal admittance proposal；高频 shield 读取当前 contact state、上一版已提交 schedule 与 energy-tank state，先执行 finiteness、freshness 和 context gate，再做 box / passivity-margin projection 与 tank-feasible interpolation。proposal 无效或陈旧时，recovery map 保持或降低主动惯量、增加阻尼、降低刚度并暂停阶段推进；只有 shielded schedule 能到达 admittance port。因此 freshness、energy accounting 与 wrench governor 是独立 control state，VLA 的 proposal confidence 不获得 actuator authority。

为什么参数调节也要限额？看[这份采样控制规则](https://arxiv.org/html/2606.00515v1)的式 3：在同样的位移下提高刚度，虚拟弹簧就多了储能。以单轴为例，保持惯量不变，位移界 0.02 m，经过范围和被动性检查的刚度增量为 100 N/m，需要预留 `½ × 100 × 0.02² = 0.02 J`。假设本拍已经计入阻尼耗散、扣除保底量后只有 0.005 J 可用，记账系数取 1，则最多走完这次参数变化的四分之一，即只加 25 N/m。下一拍以实际提交的刚度和扣费后的余额为准。若能确认位移界为零，单就这一项不再收费；力矩监控依然可能要求停止。这是解释预算的算例，不是实机参数建议。

这种结构让 learned、classical、random 或 recovery proposal 共享同一提交合同，并在论文的 sampled diagonal-admittance residual certificate 与 connector-style tasks 中保持可检查的 passivity margin；代价是保守投影可能牺牲精度和速度，state/wrench/timing calibration、tank 初值与切换瞬态本身也成为 failure mode。该证据不提供 peak-force bound，不覆盖 coupled contact、actuator saturation、全部 plant-side recovery 或开放物体操作。无法满足其采样、对角 admittance 与校准假设时，应回退 verified low-level controller、停止或人工接管，而不是把 sampled-passive 外推成完整物理安全证明。

<!-- source-family:SF-2026-ARXIV-2606-00515 -->

### 从“动作建议”到有状态的安全提交

慢速推理与快速控制分层以后，真正困难的不是再生成一次动作，而是决定何时复用旧计划、何时追加计算、何时把控制权交还给保守控制器。一个可执行的 VLA runtime 因此需要显式状态机：正常状态复用已验证的 thought/action memory；异常监测只触发 `plan`、`update` 或 `recover`，不能绕过 action admission 直接接管 actuator。触发器必须绑定传感器时间戳、计划版本与 deadline，未校准、超时或状态身份不一致时 fail closed。

比如收到滑落信号时，旧计划的更新请求还在路上。先使这份计划的未发动作失效，记录已经交给设备的前缀与回执；恢复用最新状态另开一版。旧请求即使先返回高分，也只能补进旧版记录，不能把新计划从「恢复中」改回「正常执行」。

不确定性触发的 test-time compute 是这条路线的一个条件分支。它只在额外推理仍落在 control budget 内、critic 的相对比较经过校准时有意义；critic disagreement、连续触发或预算耗尽都应切换到 conservative fallback。这样获得的是“把算力花在边界状态”的能力，付出的则是额外尾延迟、触发器误差和更复杂的状态一致性，而不是免费的可靠性。

不确定性还可以触发模型内部重新消费既有观测，而不只是增加整次推理步数。一条[受限 FFN hook 分支](https://arxiv.org/html/2602.18020v1#S3.SS3)在第ℓ层估计 action/condition-token 的 entropy，超过门槛时让第ℓ+1层的 hidden states 查询既有 observation features，以这些 features 作 key/value，再按α与原 FFN 输出混合；它不回溯已算层，也没有取得更新鲜的 sensor observation。不同模型的 action positions、prefix/cognition token与 LM-head top-token projection 是不同不确定性代理，连续动作不能凭该 entropy 获得校准风险概率或 mutual-information 保证。原 matched injection/random/all-layer 控制中的 direct-add collapse与强 mean-blend基线表明，注入位置/比例不是越多越好；逐任务门槛搜索、logit projection与检索/blend均新增费用，真实机器人还需要原模型适配，不称整个系统 training-free。hook、模型/token选择、α、threshold和 deadline 应共同验收；代理失准、触发过频或质量/尾延迟回归时返回原 FFN/base policy，重观测和 conservative controller仍保留独立提交权。<!-- source-family:SF-2026-ARXIV-2602-18020 -->

另一个时间决策不是“是否多算一步”，而是“再看一眼是否会错过物理可达窗口”。固定等待时刻容易复现，在目标缓慢且可随时出手时也足够；目标快速移动或会佯动时，action owner 可比较当前出手价值与继续观察的机会成本，在停止边际非负或达到强制时限时激活一个随后受控制器约束的动作策略。它换取对欺骗动作的延迟纠正能力，却要求足够的状态/信念、单交叉类结构和可信的时限模型；若估计不满足这些条件，继续等待或过早 commit 都可能失败，应回退保守时限、短 horizon 观测或人工接管。论文的量化收益来自 Isaac Lab/Go2 的有限仿真，实机仅为 feint 演示，不是通用安全或成功率保证。<!-- semantic-body-binding:SF-2026-ARXIV-2609-23976 -->

意图歧义和低层技能不足不能只用同一个 uncertainty threshold 处理。一条[条件化 prediction-set 分支](https://arxiv.org/html/2602.22474v1)用校准轨迹的 sequence score 形成候选动作集合：singleton 才提议执行，多候选先澄清意图，仅有 NONE 时才请求 teleoperation、训练 residual 并重新校准。它将澄清和技能学习分责，但原条件明确假设未来 World Model 及 narration 正确完整，因而 coverage 只约束这个 verifier 接口，不是整个物理链的成功或安全概率。80条校准、40条测试与给定 error budget 依赖正确动作标签及 exchangeability；交互、错误路径或 residual 更新改变人口后，原阈值不能静默复用。empty-set 分支未披露，本章仅作工程推断将其交给拒绝/独立控制器，不归因于论文。额外采样、未来预测、VLM verifier、问答与 residual 再训练全部付费，1次问答按1步计数不等真实成本，也不证明无遗忘；标签、分布或 deadline 不可信时，回退 base policy、重观测及保守 controller，而非用集合大小自行签发 actuator 权限。<!-- source-family:SF-2026-ARXIV-2602-22474 -->

#### Masked-modality 差异是 Sensitivity Sensor，不是因果证明

冻结 policy 直接执行一次 factual action，latency 最低，也完整保留训练得到的先验；但部署环境、阶段或 backbone
改变后，policy 可能在当前时刻几乎不使用本应关键的视觉信息。重新训练或在线更新参数能够适应，却把更新失败与
rollback 带进控制环。一个 training-free 分支分别以完整 observation、视觉置零和 proprioception 置零运行同一
policy，用 factual action 与两次 masked action 的差异作为逐时刻 modality-sensitivity signal。

<!-- semantic-body-binding:SF-2026-ARXIV-2607-25516:start -->
当视觉 sensitivity 低于经过验证的 threshold 时，runtime 才允许加入视觉 residual，并用缩放和 clipping 限制
proprioceptive correction；gate 未触发、差异异常、deadline 不足或校准失效时，直接返回 factual base action。这里
三次 forward 与 masked inputs 只提供 action-output sensitivity：全零 modality 可能位于训练分布之外，不能仅凭
output deviation 宣称识别了真实因果效应，也不能让 refiner 绕过 controller。收益是在不改权重的情况下暴露一条
sample- and phase-dependent correction path；代价是每个 control step 三次推理、threshold drift、masked-input OOD
与 residual jitter。exact-v1 的四种 VLA、LIBERO/SIMPLER/CALVIN 和有限真机结果只证明作者设置中的平均改进；
硬件、precision、控制 deadline 与生产 SLO 未完整披露。额外推理越界或 correction 无法通过 action/safety gate 时，
必须回退 base action、缩短动作范围、重新观测或交给保守控制器。
<!-- semantic-body-binding:SF-2026-ARXIV-2607-25516:end -->

即使不用置零、只在正常示教状态附近加入小幅感知扰动，较低的action sensitivity也不自动代表闭环鲁棒。示教者朝目标运动时，干净的本体状态本身可能成为目标位置的预测锚点；给物体读数加噪训练后，policy便可更多依赖这份锚点。[受限低维模仿对照](https://arxiv.org/html/2611.17658v1#S3)中，一份已训练policy的局部gain可用于校准其他噪声水平的响应，但不是从数据单独恢复真实posterior。部署时本体状态由policy自己的旧动作产生，持续读数偏移可能沿这条闭环共同推进，原示教状态上的衰减便不能承诺保留。独立快噪声、持续偏移、真实目标位移与干净读数下的任务成功须分别测；对偏移反应较小也可能只是跟踪迟缓，部分模型与条件仍有噪声增强收益。标定/训练、局部扰动探针、历史闭环曲线与新rollout都计费，所测高斯状态噪声不能直接外推像素policy、真实sensor或接触阶段。噪声支持、gain校准或闭环质量不合时，保可信状态估计、原policy与短chunk真实反馈，不由更平滑的开环动作或较低gain批准安全与通用抗噪。<!-- source-family:SF-2026-ARXIV-2611-17658 -->

物理提交还要经过独立于 actor 的安全层。actor 先提出轨迹，monitor 再依据声明的 safe set、动力学与误差界检查动作准入，只做获准的投影或有界 recovery，最后由 controller commit。示教或经验估计的集合本身不提供 control-invariance 证书；即使满足条件化的不变性保证，也不等于 task success。面对 OOD、校准漂移或不可观测危险，正确回退仍是停止、降级控制或人工接管，而不是让 learned policy 自证安全。

流式 generative policy 还可在产生速度时做 soft metric shaping，而非事后投影 action：从距离/法向构造正定 workspace metric，经身体点 Jacobian pullback 到 action space，再用该 metric 改变原 flow velocity。它能调整靠近障碍时的运动方向与幅度，却改变了原生成分布，neural distance 和有限身体点也不等精确安全几何。[CASF 的受限机制与对照](https://arxiv.org/html/2602.15567v1#S3)并未给出始终留在可行集内的保证。

固定当前位置，把度量简化为一维正数 M = 4，原速度 v = −1。按原文式 7，无约束地最小化 `½ M(u − v)²`，在 u = v 时就取到零，解仍是 −1。按另写的 `M⁻¹v` 更新则得到 −0.25，两者不等价。即便采用后者，从距边界 0.1 处维持这一速度，0.4 个时间单位后也会到达边界，继续走仍会越界。正定只能说明度量合格，不能推出流场在边界指向内部。

示教、点覆盖、动力学与有限 rollout 的假设及运行成本须独立验收，局部零 observed collision 不等任意 OOD 安全。因此这一分支只提供软运动塑形，不能取代已验证 projection/安全层、controller 和停机回退。<!-- source-family:SF-2026-ARXIV-2602-15567 -->

几何修正也可以放在learned motion policy的输入端，而不改flow速度或过滤输出action：从前后点云差分提出动态点，在joint目标吸引与障碍排斥的metric下先改目标joint state，再由同时读取当前点云的policy生成短action chunk。[受限动态目标接口](https://arxiv.org/html/2509.06953v1)因此把动态goal proposal与运动consumer分开；新目标可能落入静态障碍，依赖训练过不可达目标响应的consumer，不能称几何模块已把目标投影到全局可行集。静态privileged几何teacher的局部修正与蒸馏、在线动态点提议、learned动作及独立controller各有信息权限；遮挡/标定误差也会产生点差，修改目标更不等后置action shield。受限Panda对照支持部分动态任务，却仍有碰撞及相对传统planner的反退，reach与collision边际不能拼成无碰撞成功；network高频/局部平均响应也不包含点云融合、近邻、Jacobian/积分、传输与跟踪的完整deadline。轨迹造数与过滤、teacher刷新/蒸馏、感知标定、在线几何、动作生成和控制回归均付费；动态点身份、目标支持、净质量或时序失配时，保留原目标/可信planner、短chunk重观测与已验controller/停机，不由平滑goal或局部成功率批准物理执行。

<!-- source-family:SF-2025-ARXIV-2509-06953 -->

直接把生成后的 action 投影到约束集，在简单任务中便宜，却可能改变 contact-rich policy 学到的运动结构。一条替代分支冻结 one-step generative policy，以输入 noise 而非 action 作为在线搜索变量：多个粒子经过同一 policy 产生 chunk，预测 rollout 的 constraint penalty 经 policy 梯度回到 noise；部分低成本粒子 warm-start，另补新 prior 样本。它在完整 horizon 上算成本，但只按将实际执行的短 horizon 判断提前停止，并在可行粒子中偏好离原 noise 较近者；这个搜索只拥有 candidate proposal，不替代 controller 的物理提交，也不能产生 policy 函数未表示的行为。

shell-radius penalty 只限制 noise 范数，不证明优化后仍服从 Gaussian 或保留原 action 概率。原 Algorithm 1 先生成旧 A、再更新 x，却用旧 A 检查可行并重算新 x 的返回动作；旧候选通过不保证返回候选通过，空 feasible set 的回退也未给出。因此部署前对最终返回 chunk 重新验约束、无可行候选或超时 fail closed 属于工程要求，不是论文已实现的保证。NFE=1 还不包含粒子数、多轮梯度、rollout 与尾延迟成本；waypoint 满足不证明 tracking 执行满足，实机十次中仍有两次碰撞。搜索失配或预算不足时，保留直接 projection、短 horizon 重观测、已验证 controller/停机接管，不能由局部成功率签发实时安全。 [必要机制与反证](https://arxiv.org/html/2609.21220v1)。<!-- source-family:SF-2026-ARXIV-2609-21220 -->

安全包络不能只在部署时才出现：若人类示教本身受到遥操作接口与机器人形态限制，采集期就可能系统性缺少可执行动作。一个实验性分支由代码 Agent 提出可执行 guardrail，分别记录 human proposed action、过滤后实际 action、状态/视频与结果，再以轨迹反馈修订 guardrail；每条训练轨迹记录产生它的 guardrail 版本，部署则用验收后的版本过滤 policy proposal，混用旧版本数据时另查 train/deploy mismatch。每次变更仍须离线验证和独立物理安全层批准。它把示教分布与执行约束对齐，也把错误生成代码、未观测危险和过度过滤带进两条路径；受控任务中某些无 guardrail 条件反而更好，因此不能把过滤器当作普遍收益或安全证明。guardrail 运行时主要读取 proprioception，缺少可靠接触/物体状态时应冻结变更并回退已验证控制器。<!-- semantic-body-binding:SF-2026-ARXIV-2609-24996 -->

<!-- source-family:SF-SENTINEL-VLA-STATUS-CONTROL -->
<!-- source-family:SF-VLA-ADAPTIVE-TEST-TIME-COMPUTE -->
<!-- source-family:SF-TAIL-SAFE-RUNTIME-MONITOR -->
<!-- source-family:SF-VISUOMOTOR-EXECUTION-GUARANTEE -->

### Latent Action 与 Test-time Adaptation 都改变 Control Identity

几何prior也有接入位置的选择：把grasp pose仅拼到denoiser条件，不等于在最终动作接口读取它。可选分支先以action-only encoder学习chunk latent，再让decoder同时读latent与grasp pose；冻结这套codec后训练latent diffusion，输出仍须经controller执行。[相同框架的有限消融](https://arxiv.org/html/2602.22862v1)支持decoder接入相对denoiser-only条件的差额，但visual graspness cue与辅助重构是捆绑控制，不能各自授唯一因果。Detector、depth/外参、pose筛选、codec与action schema形成共同身份；collision filter和近邻pose也不证明整段轨迹安全。4090/horizon8的prior约36ms、decode小于1ms，总推理仍比普通DP慢约15%；实机AnyGrasp在部分OOD及均值更好，另一些基线又多读一台相机，不能推广为foundation policy普效。两个训练阶段、prior和校准都付费，几何失准、候选为空、decoder迁移或超deadline时回退denoiser-only条件、普通DP/几何抓取及原controller，重新观测而不把预测pose当真值。<!-- source-family:SF-2026-ARXIV-2602-22862 -->

从 pixel 直接回归 action 简化了接口，却容易把视觉相关性误当作可执行状态。latent action supervision 试图在 pixel、language 与 controllable action 之间建立中间表示；它可以让少量 action-labelled 数据复用大量视频，但训练目标本身不能保证表示保留了真实后继关系或动作内容。

尤其在两帧重构的加性 decoder 中，decoded transition 容易退化为 state-feature 差分；这样的差分在 decoded space 对任意配对近似满足加性与可逆性，低误差可能只是在测模型遵守了自己的表示约束。例如随便挑三帧 a、b、c，某一维特征是 4、9、6。分两段做差得 +5、−3，和是 +2，恰等于首尾之差；换个顺序也能成立。这不要求 b 真是 a 的后继，更不要求能执行这两步。

[重构误差为什么足以压低这个指标](https://arxiv.org/html/2609.23478v1)？若解码出的每对变化与特征差相差至多 ε，两段之和再减去首尾变化，特征项全部抵消，只剩三个误差，范数至多 3ε；往返两段同理至多 2ε。这只约束解码**之后**。若解码器是满列秩线性映射，码空间相应上界还要除以最小奇异值，接近零时界就很松。归一化指标、非线性或量化解码器须另做对照，不能直接继承这个码空间界。

因此代数分数适合作训练诊断，不足以充当 latent 已学会可执行动作的证书。若要作控制设计或发布判断，至少把 constrained encoder 与相同架构、相同重构预算的无约束模型比较，再破坏时间配对并重新训练，而不是只在固定权重上打乱测试三元组；随后检查 latent 对动作的可解码内容、目标任务的闭环结果与 seed 敏感性。即使通过这些测试，也只证明指定 embodiment、任务和控制器下的条件能力；该论文的下游测试仅为 LIBERO 仿真，并无真实机器人闭环证明。更强的验证增加重训、标注和闭环 rollout 成本；在早期表征探索中，旧的便宜代数指标仍可保留，但不能越过 action/outcome gate。latent 的可解释性、跨 embodiment 对齐和 decoder 校准继续是新责任；latent identity 不匹配时应回退显式 waypoint 或低层 controller。<!-- source-family:SF-2026-ARXIV-2609-23478 -->

#### 一份动作码能在两处通用吗

同样的「向右」，若在桌左半边总编码成 0，在右半边总编码成 1，解码器读了初始位置就能正确解释两套约定。此时只在左侧标几次真动作，得到的固定映射到了右侧就会错。

少量真实动作标签能否校准一份固定的latent→action映射，还取决于同一码字在不同state是否保持同义。[LAPO的条件识别结果](https://arxiv.org/html/2510.01337v1#S2.SS5)对有限离散动作、确定且连续的transition、同state不同动作效果可分、连续概率encoder/forward模型及足够码容量，在无限数据全局零重构/零条件熵解上，另要求每种动作的state支持连通才得到state-independent编码，再以动作支持两两相交排除不同动作共码；仅低重构误差或低熵不够。为什么要两条拓扑条件？零条件熵让码的概率落在离散的独热点上，连续映射在连通区域里不能从一个点跳到另一个。两个动作若在某状态都能发生、后果又不同，则同一编码不能让解码器在这个状态同时重构两种结果。断开的状态簇可以各自交换码字而仍完美重构；确定性行为策略也可能让前向模型忽略动作码。

该保证不覆盖硬VQ的跳变、随机/部分可观测动力学或有限优化，也不提供真实机器人少样本率与安全证明；支持拓扑不能由有限样本连线自行认证。应分验动作可读性、跨state标签一致与真实闭环，保留码本/行为人口/真动作adapter身份；视频、双模型训练、标签校准和闭环回归均付费。条件或接口不稳时，保留显式原生动作标签、状态条件adapter/普通BC与低层controller，不由重构和码字利用率批准通用动作语义。

<!-- source-family:SF-2025-ARXIV-2510-01337 -->

视频latent的学习目标还可加入机器人本体未来，而不只重建下一幅图：有动作标签时让同一码同时支持visual和proprioceptive forward prediction，无标签视频只提供视觉项；部署再分成预测latent动作与原生robot动作的两条flow路径，由后者读取新观察和本体状态。[villa-X的受限分支](https://arxiv.org/html/2507.23682v1#S3)使动作相关监督参与code形成，但不证明所有码都可信或跨本体自然同义，训练时关闭/遮住latent读取也不能代真实执行验收。数据来源、控制频率、两类目标、码本与latent→robot读取mask须共同绑定；局部消融有任务反退，不把平均提升当每项预测目标必要。全部LAM预训、目标本体示教、双flow采样和闭环回归均付费；latent或本体支持失配时，保原生动作监督、新观察/直接policy与可靠controller，不让模拟成功或可重建未来批准真实安全。<!-- source-family:SF-2025-ARXIV-2507-23682 -->

对齐参照还可以来自成对机器人运动，而不只由视频重构自行决定码字含义：用前后帧学习视觉动态码，用动作与本体状态序列学习运动码，让两支共享离散码本，并以成对样本的分布对齐目标约束视觉侧；没有原生动作标签的人视频仍只提供视觉重构监督。[XR-1的受限双支分支](https://arxiv.org/html/2511.02776v1#S3.SS2)由此把robot配对锚点与human-only信息权限分开，但共享码字不保证跨状态、相机或本体已有相同物理意图；运动decoder还读语言与观察，不能把重构好全归纯动作表示。后续policy从当前观察预测这些离线中间target，再由目标本体动作head学习实际控制，训练期future/action编码不成为部署时额外真值。应保存时间窗、相机/动作坐标、码本与双branch版本、各来源可用监督及policy适配阶段；原概率对齐的完整实现接口未闭处不自行补成codec配方。全部视频/机器人采集、双支预训、码本/对齐、policy与目标本体示范适配及真实新旧任务回归都计费，未见本体后的少样本适配也不等零样本控制。对齐、动作支持或净质量失配时，保原生动作监督、直接视觉条件/连续policy与短chunk重观测，由独立controller和真实结果验收，不由共享latent、较低重构误差或名义动作频率批准跨本体同义、物理安全与净加速。

视频的静镜操纵与移动ego数据还可由两份独立latent-action模型分别编码，再共同监督VLA，而不先要求一个码本统一所有身体变化；目标本体decoder输出双臂关节与离散移动方向/高度intent，由独立locomotion模块将后者变成低层参考。[受限双LAM分支](https://arxiv.org/html/2512.11047v1#S3)把预训伪动作、目标本体动作与移动消费者分开，不使两份latent天然同义，也不让intent成为真实速度、平衡或接触证书。两个码本、视频来源/时间窗、本体decoder与LMO状态/时钟须共同保存，目标机器人示教和真实闭环仍是另一层支持。<!-- source-family:SF-2025-ARXIV-2512-11047 -->

原intent平滑式在恒定输入下趋零，未闭处不发布持续巡航recipe；10Hz语义与50Hz低层也不能合成端到端deadline。原三任务子目标平均不等整任务成功，后子目标依赖前项；遥控导航baseline、不同预训与只对成功trial算成本亦限制因果和净速。全部视频/LAM预训、robot示教/适配、LMO/RL、通信控制与失败回归都付费。码字、参考或真实动作支持失配时，保native动作示教、显式移动/操纵分工与已验controller，必要时停机，不由统一VLA批准跨本体无损、真实安全和更低全费。

#### 让谁保留外观、相机变化和运动

外观也可以交给decoder的条件，而不要求每个latent同时搬运场景和运动：用少量queries压缩源视频动态，让预训练video generator读取这份窄载荷、目标初始帧与原先验来重建目标外观中的变化。[DreamX的受限分支](https://arxiv.org/html/2611.05377v1)由此鼓励motion/appearance分责，但query数少不证明真正不变或控制充分；没有query仍能产生部分motion，真实动作adapter的open-loop结果也不是视觉闭环或完整任务成功。先验、初帧、query/decoder及本体适配形成共同身份，视频/latent训练、全部生成和真实动作回归都付费，token压缩比不等执行加速。外观泄漏、运动支持或动作质量不合时，保明确motion监督、目标本体native示教与短chunk重观测，不由跨外观生成或少量实机progress批准通用迁移和物理安全。<!-- source-family:SF-2026-ARXIV-2611-05377 -->

两帧latent action要从无native动作的视频扩展时，还可以把监督从绝对外观重构改为future-feature残差，并用少量motion tokens限制跨帧载荷；另一目标让latent支持由estimated depth、camera pose与optical flow补偿得到的动态3D flow，减少把camera变化全当对象运动的压力。[受限几何潜动作分支](https://arxiv.org/html/2610.34356v1#S3.SS2)再给camera变化单独的latent与pose读出，以反向梯度限制另一份global action latent的camera可读性；这些目标塑形训练表示，不是已经辨识出真实力、接触或原生控制命令。

Decoupling必须指明作用哪份载荷：完整离线descriptor仍拼接motion、global action和camera三部分，不能把某个probe读不出camera解释成全部接口camera-invariant。伪flow/pose与futurefeature是训练权限；latent预训练policy由当前观察与语言预测descriptor，本体适配后直接预测native action。换成目标本体action projection并加入proprioception时，仍须真实动作监督与controller验收，不从相同608维布局批准跨本体同义。视频清洗/teacher标注、几何与重构目标、全部offline编码/预训练和本体适配/闭环回归都付费；camera估计、latent支持或原动作质量失配时保原重构/明确motion监督、native示教与较短可信控制，不由probe、数据规模或低残差批准因果动作、零标签迁移和物理安全。<!-- source-family:SF-2026-ARXIV-2610-34356 -->

视频动态也可只在预训练中塑造policy骨干，而不先冻结一个inverse模型给它发伪动作：由当前图像与任务指令产生一段latent actions，让world model读取这些latent及训练帧，以后续重建/预测误差和后验约束共同更新两者；进入真实动作适配时丢弃world model，重置末端动作层，再用目标本体的示范监督。[受限联合预训练](https://arxiv.org/html/2509.18428v1#S3)因此把辅助动态目标、可迁移参数和新的动作接口分开，训练期真实未来帧不成为部署时policy的可见信息。可预测或与原动作线性相关的latent不等唯一actuator坐标，像素重建还可能靠背景捷径；新动作头仍要经真实闭环和controller验收，不能从少动作标签预训跳到零动作监督。视频/指令制备、联合模型训练、全部目标示范适配与实机回归都付费，局部仿真与五任务结果不授跨本体普效或物理安全；目标支持、latent接口或预算不合时，保留普通BC、已有动作监督预训和较短受控动作路径，而不是把world模型较低重建误差当执行许可。
<!-- source-family:SF-2025-ARXIV-2509-18428 -->

预训练的观察—动作配对也可先来自桌面，而不把键鼠事件直接当机器人命令：同步记录视频与输入事件，以可读取短暂未来的inverse模型离线补伪标签，再迁移骨干、重建目标本体的动作读出并用其示教适配。[D2E的受限分支](https://arxiv.org/html/2510.05684v1#S4)把事件时钟、离线future权限与实体consumer分开；视觉变化不唯一识别真动作，丢弃静止片段也改变训练人口。更多伪标在模拟导航改善，却使所测操纵低于human-only，不能把两者最佳成绩合成同一数据recipe；模拟收益和更小模型都不认证真实本体迁移。压缩率须绑定原存储基线，少worker不等同比训练提速。全部采集/同步、压缩转码、inverse训练/伪标筛选、预训练与本体适配、独立闭环回归均付费；标签、动作接口或任务质量不合时，保human-only/目标本体示教、原policy与可信controller，不由桌面规模批准跨本体动作等价、普遍scale收益或全流程低成本。

<!-- source-family:SF-2025-ARXIV-2510-05684 -->

#### 哪些未来信息只在训练时用，哪些要在部署时解出

自产future接入控制时，还可以先经过分责的inverse-action接口，而不直接把预测帧交action head。多个RGB inverse模型分别以depth、semantic和flow代理目标预训，各自将当前/预测后态压成离散codes；下游冻结视频生成器，联合适配这些codes的producer与action head，后者仍同时读取future视觉features。[MoLA的受限对照](https://arxiv.org/html/2605.12167v1#S4.SS4)支持这种分工，却未匹配所有分支容量与预训费用，也不是取得三种新实测模态；VQ、代理重构与未来画质均不认证可执行或因果动作。错误future会污染接口，意外状态下仍难及时自纠正，真机收益也非胜出全部VLA。视频、码本、辅助标签producer、动作schema与适配阶段须共同绑定，全部生成/训练/采样计费，部件latency之和不替完整控制deadline。未来或码本支持失配时，保留直接视觉条件、真实动作监督、短horizon和原controller，不由更像动作的latent越过真实反馈与安全层。<!-- source-family:SF-2026-ARXIV-2605-12167 -->

另一条接口不先把未来 latent 解成视频、再从画面求动作，而是让离散视频 prior 的短段预测直接交给 waypoint decoder；执行一段后，把实际新观察编码回历史，替换对应的自产未来，再作下一段预测。[受限导航分支](https://arxiv.org/html/2605.15964v1)由此区分预测条件、动作读出与真实回注，预测 latent 仍不是事实状态，也未因此成为可检验任意 action 的反事实 simulator。训练保留视频 prior、teacher 与专家动作监督，部署跳过 video decoder 不等于全流程无它；同一 segment 的共同 reward 缩放除数值稳定项尺度外会在组内标准化中抵消，不能借折扣名义批准较早动作的因果 credit，连续动作密度与 token likelihood 未闭处亦不发布 RL recipe。局部导航仍有动作/路径切片反退，真实两例还依赖 server 通信与 PX4 的 MoCap 或 GPS/LiDAR 稳定；模型只读 RGB 不等于系统没有定位依赖。全部预训、蒸馏、rollouts、latent 转换、动作解码、通信与实际飞行回归均计费。观测、坐标或网络失配时，应缩短 horizon、重新锚定并回到可信 waypoint/controller 与停机接管，不由省掉视频渲染授长任务鲁棒、deadline 或物理安全。<!-- source-family:SF-2026-ARXIV-2605-15964 -->

未来几何还可以只用来训练动作所读的短期查询，而不让控制环先解出一张未来的深度图。将当前和历史点轨迹压成预测查询，训练时让预测的未来点决定在哪些 voxel 附近细化几何，再用未来深度监督这条分支；部署保轨迹/空间 queries 与动作 head，不跑这份几何解码。[GeoPredict 的受限分支](https://arxiv.org/html/2512.16811v1#S3)由此把特权监督的位置、线上读取和动作验证分开。所预测的落点与相机深度不是真实未来，局部几何可能漏关键遮挡，深度渲染没部署也不等线上没有跟踪、查询或去噪费用。应分别绑定帧/相机、关键点和预测时间、训练深度、动作读口及独立闭环，保无这份辅助目标的对照。模拟若干任务反退，少量实机类别不能认证开放环境。全部采集标定、几何训练与线上前向和独立回归均付费；留点、可见性或预算失配时保可信相机/轨迹、直接动作训练和独立控制，不由更好平均成功率批准真实动力学或物理安全。<!-- source-family:SF-2025-ARXIV-2512-16811 -->

可解释的潜在方向还可成为干预提案，但它从离线诊断进入动作环时，消费者身份已经改变。一个受限分支在轨迹的池化residual上训练稀疏字典，用跨episode触发比例、onset次数、峰幅与相对持续时长筛出待检特征，再把选定的单位decoder方向加到冻结策略的指定层residual，绑定剂量、token作用范围、去噪阶段和重新观测时钟；离线采集末去噪状态，不等于运行时对全部去噪阶段干预。统计分类只描述当前数据人口中的人工标签，稀有但跨场景一致的语义可能被错判为记忆。[有限模拟闭环](https://arxiv.org/html/2603.19183v1#S4.SS4)中，pre-grasp方向使策略接近后悬停而不拾取，transport方向使它跳过抓取直向目标，甚至碰撞篮子；改变动作并不等于提高任务成功或获得安全控制。字典/activation存储、人工校准、hook和闭环rollout都付费，v1未有硬件或端到端控制deadline验证；特征或剂量失准时应停用干预、重新观测并保留冻结base policy、原controller与安全层，不让诊断标签取得物理提交权。<!-- source-family:SF-2026-ARXIV-2603-19183 -->

还可选择不重构全部视频像素，而让 predictive hidden 同时接受有标注 motion chunk 的预测监督与视频边界帧 inverse latent 的对齐；无 motion 标签的片段只保留后者。两路输入职责不同：latent-action perceiver 读取训练 chunk 的 start/end frames，latent-state perceiver 读取重复的 initial frame，future frame 是训练 privileged information，不是推理可见状态。一条分支进一步让 state 路径的梯度更新 perceiver backbone、action 路径的梯度更新 learnable queries，再以相反方向的 EMA 传播两类参数，避免直接耦合目标由一侧主导；EMA 本身不保证不 collapse，更不是物理控制证书。[有限人视频预训练与 LIBERO 对照](https://arxiv.org/html/2602.21736v1)中移除 decoupled update 有明显反退，同数据/backbone 的重构基线仍使用不同训练阶段与总时长，不能宣称精确同 compute 或免机器人后训练。视频 encoder、双路/EMA state、额外 alignment 和 embodiment/action head 适配均付费；预测 latent、时间配对或闭环结果失配时，保留重构监督、显式 motion、waypoint 与低层 controller，不能由有标与无标视频共享表示越过 action/outcome Gate。<!-- source-family:SF-2026-ARXIV-2602-21736 -->

#### 在线调整之后，恢复哪一版策略

visual foresight 在 test time 自适应可以利用当前场景，却意味着 adapter、更新数据、step 与 rollback 都成为 control-loop identity。适应过程若越过 deadline、使用受污染 observation 或没有安全验证，必须撤销未获准的适配状态；只有当前状态仍在已验范围内才回到冻结 policy，否则停机、降级或人工接管，不能因权重较旧就自动批准动作。离线固定 policy 在稳定环境与严格实时场景中仍更合适。

<!-- source-family:SF-FROM-PIXELS-TO-TOKENS-A-SYSTEMATIC-STUDY-OF-LATENT-ACTION-SUPERVISION-FO -->
<!-- source-family:SF-TEST-TIME-TRAINING-FOR-VISUAL-FORESIGHT-VISION-LANGUAGE-ACTION-MODELS -->

#### 哪些任务不必先估出三维轨迹

恢复完整 3D 并不是所有快速控制的必要中间步骤。对单目抓接任务，可以把目标 image center 与相邻帧的 center、宽高变化交给 arm/hand policies，再结合各自 proprioception；相机尺度变化只作为距离与运动的代理，不等于已辨识物体深度、速度或动力学。训练中的集中 critic 可读取 privileged state，部署 actors 不能沿用该信息权限。[Pixel2Catch 的有限消融](https://arxiv.org/html/2602.22733v1)支持持续 center 与 scale cues 的互补；center-only 在 simulation 很强，真实侧却常在初次接触后掉落，因此 tracking 与稳定 grasp 必须分验。真实侧还付 SAM2 分割与 mask 跟踪费用，未验证未知视角、遮挡与任意物体。任务分工、奖励 shaping、sim-to-real 校准和 sensing 链均计费，局部抓接成功率不签物理安全；camera/segmentation 或运动分布失配时，保留显式几何、专用 tracker、重新观测与低层安全控制。它说明应按动作所需信息选择状态，而不是按表示维度越大越好。<!-- source-family:SF-2026-ARXIV-2602-22733 -->

### 从外观状态到关系动作状态

端到端 VLA 直接从观测预测动作，在任务与视角稳定时最简洁；跨场景变化增大后，策略容易把 appearance statistics 误当成可迁移的控制依据。一个演进方向是先抽取 object、hand 与 task primitives，再由任务引导构图和 relation-aware interaction 形成 action bottleneck，使控制决策更多依赖“谁与谁以何种关系作用”，而不是像素外观本身。<!-- semantic-body-binding:SF-2026-ARXIV-2605-05714 -->

把 C7 和另一只形状相同的杯子摆在托盘两侧，C7 离右手更近，指令是「拿靠近右手的那只」。若换了杯子的颜色而手和杯的位置不动，目标不该变；若两杯交换位置而外观不变，手该靠近原先的区域，但应选另一只杯子。这样的成对测试比单看熟悉桌面上的成功率更能区分策略依赖颜色、旧对象身份还是当前关系。

关系状态并非免费真值：mask、坐标和关系抽取误差会沿动作链传播，图构建也会增加实时预算。现有实验不能外推到任意机器人、开放任务或物理安全。关系估计不稳定或时延超预算时，应回退端到端 VLA、显式 affordance/trajectory，或由传统 controller 承担低层提交权。

## 压缩容忍度应由动作敏感性定义

压缩是否可接受最终要由闭环 action deviation 决定，而不只是重建误差。相同视觉差异在低速导航中可能无害，在高速接触控制中却会越过安全边界；评估应绑定 control frequency、latency、action distribution、动力学与 safety envelope，并比较未压缩 reference。该合同增加仿真与真实回放成本，但防止平均感知指标掩盖少量致命控制偏移。<!-- semantic-body-binding:SF-2026-ARXIV-2608-21247 -->

杯沿只占几个像素。问「托盘在哪里」时去掉它或许无碍，要在两只杯子之间下爪，这几处差异却可能改变闭合位置。怎么比较？固定观察、指令和策略，分别用原始与扰动后的视觉特征产生动作。[Action-JND](https://arxiv.org/html/2608.21247v1)把动作差异限制在给定容差内，问允许多大的特征扰动；离散输出比较动作分布的 KL 散度，连续输出把平移、旋转和夹爪指令的绝对差分别加权。权重和容差定义了模型输出的近似程度，不是物理安全界。

真正省计算时，不会为每个 token 重跑一次完整策略。训练时冻结策略，让估计器在放大扰动与保留动作之间取舍；推理时从投影后的视觉特征预测扰动图，据此排序，优先复用或删去估计容忍度高的 token。语言通过训练所比较的策略响应起作用，不能据此假定估计器另读了指令。表 I 的 OpenVLA、LIBERO 自适应缓存设置下，四组平均成功率从 VLA-Cache 的 64.10% 到 67.10%，仍低于未压缩的 70.55%；Goal 一组还从 75.40% 降到 74.40%。是否换用这一排序，要计入训练与在线估计费用，并按任务核对闭环结果。

压缩条件也可先来自当前指令，而不在生成动作后逐token做偏差测试：用语言embedding均值调制全局learned queries读取完整视觉，再用语言shift的局部queries读取各自窗口，拼接两路交给动作consumer。[Compressor-VLA的受限分支](https://arxiv.org/html/2511.18950v1#S3)把全局条件与局部细节的保留责任分开，feature网格并非物理3D，attention差异也不认证真正战略/时序预测。两camera与token分配、query/window位置、语言producer、适配及动作head应共同绑定；少token要另验真实闭环，不能从较高均分抵消Goal等切片反退。更换窗口、单路或guidance还会改变预算，不能把不匹配消融当唯一组件因果；少量固定摆放实机不是任意迁移或物理安全。全部encoder、两路query/适配、训练与完整动作执行回归均计费，FLOPs下降不是控制deadline。指令、细节或净质量费用不合时，保原视觉tokens、较宽窗口/完整VLA与独立controller，不由语言条件或小压缩器批准无损感知、通用sim-to-real和净速。<!-- source-family:SF-2025-ARXIV-2511-18950 -->

动作敏感性还可前移到机器人向远端策略传图的通信接口，而不只用于模型内部删 token。传统图像或视频 codec 在视觉保真重要、部署无需策略特定适配时仍合理；受限带宽下，可先以动作偏差对齐 decoder，再用带历史特征与机器人状态的 latent mask 分配各相机、区域的码率。只发送未屏蔽 latent 和 hyper-latent、由接收端重建同一 mask，便把两端 selector 与历史一致性变成消费条件；它不是无状态压缩。[受限 VLA codec 对照](https://arxiv.org/html/2606.16253v1#S4)还用幂次缩小局部熵代价差距，缓和罕见而动作关键的细节因高码长代价被优先屏蔽的训练压力，但过强倾斜和极低码率仍会让任务失败。该首版不具语言 grounding、未验证极差链路，精细操作任务收益也较小；A6000 上 codec 部件均值不授整条控制环的尾延迟或安全保证。策略特定训练、两端历史、编码与传输、解码和闭环回归均应计费；历史失配、信息不足或控制 deadline 未验时，保留通用 codec、较宽观测与已验 controller，而不由相近成功率批准更强压缩。<!-- source-family:SF-2026-ARXIV-2606-16253 -->

平均动作偏差不能证明物理安全，低频关键障碍也可能被漏掉；safety monitor 保留 veto，controller 拥有动作 commit，真实 environment transition 提供结果证据。控制频率紧、场景稳定时可提高压缩，风险不确定或动作不可逆时应扩大观察集并回退 dense perception。

闭环评价还应区分模型求值与动作造成的执行代价。压缩后成功率相近，并不说明完成时间、末端或关节路程、动作变化也相近；这些运动读数仍只是执行负担的代理，不是实测功耗。若只对成功轨迹平均，不同策略可能留下不同难度的人口，失败运行与恢复开销也被移出分母，因此应同时报告成功/失败范围与完整执行费用，不用同一平均成功率批准端到端高效。[有限压缩与适配对照](https://arxiv.org/html/2603.19131v1)中，部分剪枝/位宽扰动保有成功却让运动指标退步，缩短完成时间的动作编码或改善平滑的提示/训练也有其他指标反退；并非每个配置都恶化或改善。尤其 fake quantization 后恢复原浮点执行，只检查行为扰动，不证明低比特 kernel 已加速，也不能由额定功率或模拟路程推算真实总能量。压缩表示、控制频率、任务人口、模型/设备和完整 sensing—执行—恢复费用要联合验收；代理、动作或预算不可信时保留原精度/稀疏配置、已核策略与可信 controller，不让较少参数、FLOPs或成功条件均值代替整条物理链的取舍。<!-- source-family:SF-2026-ARXIV-2603-19131 -->

动作指标分账仍不能假定模拟器的成功标签正确。看到近似策略反而提高成功率，不应先解释为近似更鲁棒：先固定任务实例、初始状态、指令与控制配置，用实际轨迹对照任务规定的动作与 checker 的接受域。再区分实现错误（指令与规则矛盾、初始化或复现不一致）和评价设计缺漏（末态达标却未执行规定动作，或仿真物性不合理）。[受限 VLA 加速审计](https://arxiv.org/html/2609.37771v1#S7)复跑同一检查点的未加速和近似策略，在部分任务发现修订前后的排名反转；运动平滑度也只是补充，不是动作真值或安全证明。应记录原与修订 checker 的版本、种子及真实生成的初始场景、物性和轨迹，分开报告合格成功、动作过程与完整时延，另计修订验证与失败的开销。规则仍未校准时，保留未压缩基线、可信任务验收和独立 controller，不把成功率或模拟器修复签成真实提速与物理安全。<!-- source-family:SF-2026-ARXIV-2609-37771 -->

## 闭环可靠性取决于状态 Gate，而不只是 Cache

想少算一片视觉 token，可以复用旧值，也可以删掉它。两者都要先回答「这次还可以跳过吗」。若上一步就不算杯沿，这一步再只看剩余部分决定杯沿是否变化，杯子被碰动时，检查和缓存可能一起失灵。单步动作误差很小也不排除连错几拍。先追溯选择依据来自哪一帧、那一帧有多少内容真的重算了，再单独判断执行时这份观察是否还有效。

动作级检测还应关注 action-conditioned visual corridor：环境变化是否落在当前动作可能影响的区域、时序是否一致、传感器 revision 是否新鲜。检测器只提供 risk evidence，不能替代低层 controller 的 veto；遮挡、分布外几何或检测失败时，应降速、刷新或请求人工接管。

共享空间中的历史行为还可以只改变监控的保守程度，而不替代当前感知：按接近方向记录越界与经过事件，在已有动态guard上为高历史风险方向提前扩大触发区，低风险或未见方向不因此缩小原保护。这个接口将习惯统计用作更早暂停的hint，不把频率当校准碰撞概率，也不把居民惯例当当前意图。[OmniRobotHome的受限回放对照](https://arxiv.org/html/2604.28197v1)只支持所测布局/几何下的局部取舍；人体中心与TCP的近似碰撞、定时采样和真实四肢/扫掠体安全不同，模拟穿透事件也不是实机伤害发生率。同步标定、状态刷新、history维护、遮挡检查与控制回退都计费；新居民、路线变化、观测过期或保护状态冲突时忽略旧习惯并恢复原guard、减速/停机与人工接管，不由低历史风险、更多camera或局部回报批准物理提交。<!-- source-family:SF-2026-ARXIV-2604-28197 -->

检测出分布变化之后，还要独立回答是否知道怎样修正动作。可以冻结原controller，让已知shift家族的局部expert只提出residual，并为未识别或ID状态保留不修正路径；但ID/OOD可分不代表不同OOD家族可分，人工给出的家族路由也不能冒充自主识别。[局部专家的受限负侧](https://arxiv.org/html/2604.27411v1)中，相同结构的弱preference监督不稳，较高训练偏好准确率仍可伴闭环回报下降，因此专家准入应绑定路由资格、配对监督和真实控制结果，而非只看检测AUC或训练分数。检测与专家训练、shift rollout和双侧回归均计费；有限重复seed且ID差异未显著，不认证行为等价或未知环境安全。路由含糊、修正反退或无法承担试错时，保留原controller、停止/人工接管和显式已知模式，不让冻结base权重替整条闭环签发无遗忘保证。<!-- source-family:SF-2026-ARXIV-2604-27411 -->

### 检索历史，是替模型起草还是直接改动作

完整 policy 逐步重算在接触状态复杂或动作不可逆时仍是可靠基线；动作片段高度重复后，还可在历史检索与小模型草稿之间选择。先从过去运动窗口估计曲率与累计位移，用经示教分布校准的代理提议本步走哪条路径，再从同任务历史 observation–action 记录取候选，或由 drafter 续写。这里历史轨迹与当前观测只是 proposal 的来源：窗口较直或视觉特征相近，不等于下一段动作已被环境认证。库的 task、encoder、action schema、轨迹位置与归一化参数共同构成消费身份；任务失配、突变或接触阶段不能沿用旧窗口的路由判断。<!-- source-family:SF-2026-ARXIV-2603-17573 -->

进一步跳过 target 验证，或允许 position/rotation 组在容差内接受，就把严格生成参照改成了动作质量与成本的近似取舍，不再继承[经典投机解码](../part-05-inference-system/48-speculative-decoding.md)的分布保证。Gripper 与参考一致也不能批准实际接触安全。[受限 AR-VLA 对照](https://arxiv.org/html/2603.17573v1)的加速伴随若干模拟任务与实机成功率退步，且“接受长度”包含跳过验证的候选；历史库、视觉编码、草稿训练、检索通信、阈值校准与现场示教都付费。质量、身份或 control deadline 无法验收时，回退 target 重算、短 horizon 与原 controller；动作仍逐步经过独立安全约束，不能等整段执行后才用任务成功更新代理，更不能把重生成当作已经撤回物理 effect。

历史参考也可以直接用于修正空间动作，而不作为等待 target 验证的生成草稿。[Retrieve to Act 的受限分支](https://arxiv.org/html/2610.37215v1)将成功示教的 kinematics、位移、gripper 与时间位置建图，保轨迹后继边和几何邻近边；当前 VLA 提案连同近期已执行动作/状态形成 query，条件化 GNN 定位，再按任务/进度提案重排，组合候选的未来 motion primitive。另训的逐维 gate 将该 reference 与冻结 VLA 的 pose 动作混合，gripper 保原提案。这里 visual-feature-free 只属于校正器，原 VLA 仍看图，图相邻、预计进度和 learned gate 也不证明当前物体、接触或动作可行。

初始化的 diffusion 从 noise 采目标 pose，再以实际运动到达；它不是证明当前 state 已被无风险投影，目标间路径本身仍须控制器验收。Base 冻结也不免 graph/GNN/gate 训练；主文和附录不同图跨度/训练次序不拼成统一 recipe，RoboTwin 的配对检索、停滞补步与缩短重询亦是额外干预。示教筛选、建图/驻留、query message passing、初始化和全部执行回归均计费；视觉变化以外的物体/任务改变、图支持不足或修正退步时，保原 policy、可信参考与短 chunk 重观测，必要时停止接管，不以几何一致或更高成功率签发全场景 OOD 和安全保证。<!-- source-family:SF-2026-ARXIV-2610-37215 -->

### 提前退出须区分视觉前缀、动作专家和去噪步数

用一次简化的调用计数看节省发生在哪里。前缀 12 层只算一次，每个去噪步调用 6 层专家，原本跑 4 步。前缀少跑两层只少两次层调用；专家少两层少八次；少一个去噪步则少六次。每层的输入形状、读写量不一定相同，不能把次数之比直接换成秒数。

固定深度、完整去噪是可靠的基线；当视觉前缀只编码一次、动作专家却在每个去噪步重复运行时，削减 backbone 深度、expert 深度与去噪步数并不是同一种节省。可以分别选择三轴预算，但浅层视觉出口接深层 expert 时，后者还需要跳过层所对应的前缀 K/V；轻量出口从现有表征合成这些 K/V 是一种可检验的接口替代，不能把缺失状态假装成已计算。附加出口的训练、KV 合成与分任务选择增加了状态和调参成本；固定出口在简单任务或资源稳定时仍可用，复杂任务应按成功率、真实尾延迟及 observation freshness 验收，失效时回退完整 policy 与保守 controller。现有研究只在冻结 backbone 的两类 VLA、仿真任务和单卡 batch=1 延迟上验证受限出口组合，有一项成功率反而下降；离线按任务挑选出口不等于已有在线自适应路由，更不构成实机安全保证。<!-- source-family:SF-2026-ARXIV-2609-29382 -->

跳层训练也可先让中间表示接受动作消费者监督，而不把每个中层都直接用作最终动作头：冻结 teacher 主干，用逐层 token 图与辅助 action 读出训练语义 capsule，再以实例/关系特征和动作目标共同蒸馏 student，由视觉语言输入产生 gate，部署移除辅助头并保原 AR 或 diffusion action head。[ActDistill 的受限分支](https://arxiv.org/html/2511.18082v1#S3)因此分开训练监督、执行深度与最终动作接口；相邻层一致不保证各层严格进步，惩罚 gate 偏离均值也不直接保证稀疏，全部 gate 相同为一仍可零惩罚。Soft→hard、跳空路径和原任务质量须独立验，不能由 proxy 正则推固定算力。部分任务/分布成功率仍退步，较低模型均值延迟也不是机器人 deadline。图构建的全 pair affinity、teacher/缓存与两阶段训练、router/实际跳层、原 action 求解和实体回归全计费；语义、硬 gate 或控制质量不合时，关闭跳层、保原 policy 与独立 controller，不让辅助头或少 FLOPs 提交物理动作。<!-- source-family:SF-2025-ARXIV-2511-18082 -->

出口还可由静态重要层集合与逐步 controller 共同选择：先保留对任务敏感的 layers，用 adapter 跨过其他层，再让近期 action 变化提出动态 skip；首次输出后的连续性检查不合格时，在执行前完整重算当前 policy。这里的“verification”仍是模型自己的 action-consistency proxy，不是独立环境真值。[DySL-VLA 的必要对照](https://arxiv.org/html/2602.22896v1)支持 skip-aware 两阶段训练与 pre/post gates 的受限组合，但完整模型在部分任务仍更好，random skip 会严重伤质量；正文 gain 符号与 stride 口径的歧义不作为可执行保证。Adapter、controller、训练与触发 dense 重算均计费，LLM 分支的 RTX4090/A6000/Orin 时延不能直接换成 control frequency。新动作、接触突变或 continuity 失准时，关闭 skip、刷新 observation 并保留完整 policy 和独立 controller，而非让历史平滑性提交当前动作。<!-- source-family:SF-2026-ARXIV-2602-22896 -->

视觉前缀如果仍是瓶颈，也可以保留层数和动作接口，只替换视觉编码器内部的计算。[SARA-RT 的受限对照](https://arxiv.org/html/2312.01990v1#S4.SS2)在已训练的 RT-2 视觉编码器中，将 softmax attention 换成可分解的近似，再用下游任务数据适配，而不是换一个数学等价的 kernel。应先固定视觉帧数和动作 tokenizer 比较替换前后，把增加历史、改动作表示的收益和费用另算。控制器前向变快也不能代替整条观察到动作的闭环验收；训练或真实任务回归不合格时，保留原 attention 和控制路径。<!-- source-family:SF-2023-ARXIV-2312-01990 -->

### Action Diffusion 的复用状态必须跨三条时间轴标识

Action diffusion 每轮完整 denoising 最容易保持控制一致性。固定 interval 或只沿 denoising timestep 复用
feature，在 observation 或 rollout dynamics 改变后可能继续读取不匹配的 residual state；若每个 timestep
还单独运行 pruner，控制开销甚至会吞掉稀疏 decoder 节省的时间。一个受限演进是共享 condition encoder，
一次批量生成所有 timestep mask，并让 pruner 与 decoder 异步重叠；缓存则按
`block × denoising timestep × rollout iteration` 的三维 lattice 标识，使 gate 能在本轮重算、上一 timestep
和较早 rollout 的状态之间选择。

以第 2 层、第 3 个去噪步、第 7 轮重规划为例，候选可以来自本轮第 2 步，也可以来自上轮第 3 步。前者与当前共用观察，动作样本却还没有经历最后这次更新；后者步号一致，用的可能是杯子移动前的图。三个索引只帮我们找到值，是否值得近似还取决于观察版本和接触阶段。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-13316:start -->
gate 只拥有加速 proposal，不拥有 action commit。三轴 cache、trajectory-level gate、异步 buffer 与 freshness
bookkeeping 都是新增状态；gate 若来自过期 observation，会把复用错误跨控制环放大。身份或 freshness 不完整、
环境突变、接触阶段或 safety-first workload 应触发 dense refresh，并回退完整 denoising 与保守 controller。
现有证据限于作者在 Tesla A40、受测 action-diffusion 模型、模拟 manipulation 和 50-episode 指标上的实验；
它不能把所谓 lossless 外推为实机安全，也没有完成公开仓库的 commit-level reproduction。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-13316:end -->

不论省掉的是视觉计算、去噪还是语言推理，若省下的时间本来能换一次新观察，就应先问：控制器怎么知道眼前的图还可信？

### 闭环检测必须读取动作产生时的控制状态

本体传感器记录夹爪向右移动，标定后的固定相机本该看见相应位移，偏偏连续几帧夹爪一动不动。只检查输出动作，或者只查时间戳，都可能看不出旧画面正在重放。反过来，夹爪本来就没动，静止画面又不够证明传感器冻结。[ActFovea](https://arxiv.org/html/2607.29169v1)将近期动作与运动学投影到图像中，检查预计经过的区域，比较预期与观测运动的方向、幅度，并结合本体反馈、短期延迟、相机健康和重复画面。遮挡、标定误差也会造成冲突，所以先暂停可疑输入，恢复候选仍须复核。

一直暂停和有界地结束不是同一件事。在固定 π₀ 检查点的 LIBERO 冻帧回放中，每种方案有四组、每组十项、每项 50 次。按文中动作和检测预算，完整方案的 2,000 次全部及时进入受限失败，没有一次完成任务。仅按时间戳暂停的对照，96.55% 的查询都在等待，却没有转入终止失败状态。要分别计入检测和同步延迟、检测后还走几步、怎样交还控制权；这些仿真判据不能取代实机控制器的否决、降速与停机。
<!-- source-family: arxiv:2607.29169v1; daily: 2026-08-03; semantic-body-binding: action-conditioned-observation-freshness-monitor -->

若输入本身可用、问题出在反复用稀疏结果决定下一次跳过什么，修法就不同。[一次逐块刷新的对照](https://arxiv.org/html/2608.00391v1)在当前块执行期间，对**同一帧**补一次完整前向。不再发动作，只把完整的筛选依据和 KV 留给下一块。这样能看回此前省掉的区域，却没有拍到新图；状态已变时仍需新观察。只靠剩余区域的分数触发刷新可能太迟：在 OpenVLA-OFT、LIBERO-Object、目标跳过比例 0.9 的对照中，触发式方案 3,222 次编码只触发 3 次，成功率 0.19；每块补算的删除方案为 0.98，完整计算为 1.00。

补算要能在动作缓冲的剩余时间内结束，且下一块必须读取对应版本。作者报告逐块刷新的计算量约为完整计算的 1.6 倍，能量开销每块约增 18%，实机只验证服务延迟。若没有这份余量、状态对不上或收益不足，就回到逐步完整推理；无论哪条路径都重新验收动作。
<!-- source-family: arxiv:2608.00391v1; daily: 2026-08-04; semantic-body-binding: vla-gate-provenance-before-cache-policy -->

### Grounded language 是可消费观测，不必成为控制关键路径的生成物

高层语言能组织任务和指向 detector、depth 或 VLM 工具，但让低层控制器先生成自由文本 CoT，会增加延迟，并把未经 grounding 的叙述混入 action state。硬实时分支应让高层模块产生结构化、可追溯的 evidence，低层 policy 消费它并只对 action token 负责；语言解释可以异步生成，不能阻塞 control deadline。该分层牺牲了单模型端到端叙述的简洁性，却保留 action objective 与实时控制权；在低频、可人工复核的任务中，显式推理文本仍可作为辅助分支。

进一步的分权是让语言模型只提出语义对象，确定性几何工具把它解析为 metric distance、pose 或 affordance，再由 controller 提交动作：`semantic proposal → typed object handle → deterministic metric tool → action commit`。它减少模型承担的数值几何责任，却新增工具调用与定位失败；工具不可用或对象歧义时，应回退显式 map、depth 或人工确认。

<!-- source-family:SF-2026-ARXIV-2609-12285 -->
<!-- source-family: arxiv:2608.05738v1; daily: 2026-08-07; semantic-body-binding: grounded-language-outside-control-critical-path -->

显式对象handle还需要声明属于哪一版场景，不能因检索曾返回一个名字就永久复用。[受限的场景查询分支](https://arxiv.org/html/2509.19571v1)让语言consumer只看持物状态、已检索inventory与typed工具回执，几何和part定位留在地图/skill后端；操作失败使对象位置未知时，桌面分支清空inventory，再从新观察重建地图。此时旧handle的空间量与可操作性应重新ground，而不是拿旧success继续后继动作，这是地图生命周期带来的接口要求。移动分支到达远处对象后用原query在局部地图重检，也不证明远近实例已经可靠同一；它没有启用动态remapping，不能照搬桌面恢复承诺。pointcloud/part分割、技能前置条件、planner可达与执行后是否持物仍是不同证据，VLM选对名或motion plan成功不代签真实effect。有限任务对照还更换机器人、深度/相机与执行预算，不能用其平均胜率淘汰直接VLA或支持长程安全；预采地图、全部检索/分割/几何、重建与retry、规划和闭环验收都付费。对象身份、map revision或执行反馈不可靠时，清除受影响引用、重观测并交已验skill/controller或人工确认，保留静态已标定地图和短任务方案，不让可解析状态批准陈旧对象上的物理动作。

<!-- source-family:SF-2025-ARXIV-2509-19571 -->

双手任务的结构化消费还可先把对象中心、局部interaction points与hand占用分开：由分割和scene raycast提出3D点/距离图，检索共同可达subgoal与少量技能，再按左右手、holding引用和zone生成可含双手同步动作的tuple。[Point-driven的有限模拟分支](https://arxiv.org/html/2512.09310v1#S3)改变的是点图到技能与同步计划的接口，不由距离邻接或prompt里的约束证明完整碰撞/动力学可达。生成tuple后推断下一份文字state也不是新的真实观测，实际执行与接触完成仍须独立环境/低层反馈。应共同保存camera/分割、raycast权限、点/part/parent身份、skill/prototype与双手状态；三Unity场景的120trial和成功人口中的平均tuple数不代表真机、总动作数或墙钟，去整套图输入的消融也不独证某关系因果。全部分割/几何、技能检索/LLM、低层执行与真实反馈验收费；多步纠缠、对称对象/左右翻转或状态失配时，清空受影响引用、重新观察并交已验单手/整体双手planner或人工，不让文字更新和少tuple自行批准闭环成功或物理安全。<!-- source-family:SF-2025-ARXIV-2512-09310 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20856:start -->
共享 visuomotor policy 即使读取 instruction，也可能从 observation 直接学到 scene→action shortcut，使语言只在表面上
参与控制。一个更强、也更昂贵的隔离方式让 instruction-only hypernetwork 生成完整 task-specific policy；运行时
policy 只接收 observation，因此 instruction 决定 policy identity，scene observation 不能绕过它去选择另一任务。
这里的结构约束只切断一种 observation leakage，不证明 language encoder 理解正确，更不授予模型 physical safety
authority。

完整 policy generation 增加高维参数一致性、hypernetwork 训练、每任务资产与恢复成本；生成权重不稳、任务未知或
安全关键场景中，应回退共享 policy 加显式 language gate、reactive controller 与 human override。现有证据只覆盖
exact-v1 的 LIBERO、Meta-World 和披露的九任务真实机器人设置，不能把结构隔离外推为开放环境中的任务遵循保证。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20856:end -->

参数生成也可以同时读取当前状态与目标图像，而不追求 instruction-only 的任务隔离：先编码两份观察，hypernetwork 据此生成小 policy 的权重，再让该 policy 消费近期图像与本体状态提出动作；每次重规划都可重新生成和装载参数。这把目标条件放进计算参数，也让当前 scene 参与 policy identity，因此不能把同一目标下的权重当作任意新状态都可复用的缓存。<!-- source-family:SF-2025-ARXIV-2512-00085 -->

[Hyper-GoalNet 的有限操作对照](https://arxiv.org/html/2512.00085v1#S3)用动态预测与成功示教上的距离约束塑形 latent，但零 margin 仍允许常量距离，learned step/gradient 也不是在线优化的收敛证明。latent 接近目标或环境返回 terminal 不应直接签发真实成功；模拟部分任务、自动终止与真实四任务的评价人口须分账，分布外行为仍可能失稳。encoder、逐轮权重生成/装载、target policy、示教和全部适配/闭环验收均付费；目标、状态支持、完成检测或净时限失配时，保留直接 goal-conditioned policy、真实终验与独立 controller，不由参数自适应或 latent 单调的名字取得完成与物理安全权限。

### 通用语言推理不是每次低层动作调用的必经接口

`Vision -> LLM reasoning -> Action` 在开放指令、知识调用和任务分解中合理，但它把通用语言模型放在每个控制周期的 critical path。若 workload 是具体 execution-level instruction、动作空间固定且感知到动作的映射可直接学习，轻量 `Vision + Language -> Action` policy 可以减少参数、显存和决策延迟，再由上层 planner 只在任务切换或异常时介入。

直接 policy 用较弱开放世界推理能力换更高 control frequency；action chunk 还会增加观测陈旧和中途纠错延迟。受限机器人基准与单机 latency 只能证明对应 embodiment、batch、chunk 和控制设置，不能证明任意安全回路都可移除 LLM。更稳妥的架构是保留 fast policy 与 slow reasoner 的分层：低层 controller 在既定 safety envelope 内提交动作，遇到分布外状态、guard 失败或新目标时回退上层规划与人工接管。

<!-- source-family:SF-2026-ARXIV-2607-27205 -->

这种分层还可把“何时请求强模型”和“恢复时保留什么状态”做成显式接口，而不只按固定频率切换：轻量导航Runner从RGB-D/全景与pose投影grid并读instruction，提出相邻viewpoint或STOP；Regulator分别监测重复访问/轨迹长度、伪标签训练的GNN进展分与STOP后的终点检查，形成critical formulation后才调用较强Ruminator。[一条受限恢复分支](https://arxiv.org/html/2511.14131v1#Sx3)让强模型先描述当前全景，再读instruction、旧plan、轨迹与地图提出新plan，只在navigable候选中选动作；这改变的是干预/执行消费者，不让低进展分、模型终点判断或可导航名单认证实际到达和物理安全。

两侧共享bank却保不同类型：Runner存oriented image，Ruminator存description，执行后用真实观察/结果更新历史；必要重启可清memory，不能把旧文字plan当新观察或把清空视作无损恢复。触发阈值、伪标签/GNN版本、图像/描述来源、当前状态、动作候选与重启权限须共同保存，未闭的完整中断/恢复协议、最大干预/重启次数和全调用费不能由三个角色名补齐。有限导航对照中路径可变长，较弱VLM干预甚至不及无干预，SR/SPL与对象grounding并非无碰撞/真实交付；zero-shot只限相应LLM调用，不抹掉Runner/GNN训练与depth权限。传感/投影、两模型训练推理、全部描述/plan/action调用、bank驻留/清空后重走、环境反馈和独立目标/安全回归都付费，少参数不保证deadline。异常、记忆支持或净预算失配时，保原Runner/显式有界回退、真实重观测与独立controller/人工接管，不由较高模拟均分或强模型纠错解释批准净速、永不循环和开放环境安全。<!-- source-family:SF-2025-ARXIV-2511-14131 -->

### Fast/slow 感知通道必须分别拥有 freshness 与 action commit 边界

把视觉、语言和 proprioception 同步后一次生成 action chunk，简化训练与重放；当相机编码慢、硬件 latency 波动或机器人状态快速变化时，旧视觉会让 chunk 在执行中失去闭环。可将 proprioception 作为每 tick 更新的 fast state，把 vision-language feature 作为异步 slow state，并让 policy 显式条件化 in-flight action 与实际 latency。

例如 40 ms 时，本体反馈已把夹爪位置从 4 更新到 5 cm。若慢通道的目标 5.5 cm 仍有效，相对位移就可以从 +1.5 改为 +0.5 cm；若杯子同时滑动，仅更新夹爪位置不能求出新位移。用新时戳包装旧图也无济于事。

异步化换来更高反应性，也引入跨通道 timestamp、staleness、race 与 partial-observation 风险。每个 action commit 必须记录所用 fast/slow revision，并由 safety controller 在 vision 过期、latency 超界或 proprioception 异常时中断；有限机器人和硬件结果不能给出其他 embodiment 的 freshness 上界，保守同步或 emergency stop 始终是回退路径。

<!-- source-family:SF-2026-ARXIV-2607-26055 -->

Fast/slow 还可以在**一个 action chunk 的最后去噪步**交接，而不是每 tick 重跑慢 planner，或在完成动作后另叠一个残差 policy。慢 VLM–DiT 先生成接近终态的 chunk，按 chunk 缓存 action features；较轻 feedback 分支每 tick 读取新 hand-view，并为对应动作完成最后的 velocity update。这里冻结已收敛的 planner、训练 feedback，把当前视觉用于近终态动作的修正；它不同于只更新 fast proprioception，也不等于任意旧 chunk 都可以被局部修复。<!-- source-family:SF-2026-ARXIV-2609-21022 -->

这种分工依赖初始 chunk 已大体合理；错误规划和近接触不可恢复状态仍需要 safety guard。缩短 chunk、密集重规划或停止是工程回退，不是 feedback 自带的安全保证。[VLA-Feedback](https://arxiv.org/html/2609.21022v1)中约 2 ms 的模型 feedback 不等于物理路径：相机、IPC 等合计约 71 ms，10 Hz 控制中慢 planner 每 16 动作才更新，chunk 内没有重新规划。Table 2 的响应延迟来自均匀到达模型，不是实测 SLO；真实实验每任务 50 个 demos、20 个 rollouts。仿真中的静态 Object 切片反而低于原 planner，异 horizon 与冻结/LoRA 配置也使另一 fast/slow baseline 不是纯架构对照。因此这里保留的是 near-final handoff 的局部取舍，不把速度变化和有限成功率外推为任意动态环境的可恢复性。

## 从机制演进到系统设计

VLA 把多模态表示推进到物理行动后，约束从“生成正确描述”变为“在有限 control frequency 内产生可执行且可恢复的动作”。系统的数据与控制路径可以写为视觉语言 proposal → typed affordance/trajectory → action chunk → low-level controller → environment transition → observation correction；这里连接的是分层消费者与反馈，不是后一技术替代前一技术的历史谱系。高层模型拥有意图和候选，实时 controller 与 safety envelope 拥有最终执行边界。

回到 C7。挡板后轻推，模型猜 5；重见杯子，测到 5.5。先用新位置和夹爪当前读数对齐，再按命令的时钟淘汰旧槽位。35 ms 时仍有 40 和 60 ms 两个候选；若缺少对准证据，闭爪就不能放行，后面的抬起也没有持物依据。即使已经闭爪，滑落也会让抬起失效。最后，托盘里的杯子是否稳定，靠松爪后的观察验收。

层级控制让高层不用等速处理每个伺服周期，也能复用专用策略，却增加了标定、时序和交接风险。验收应记录从观测采集到命令下发的时间、实际执行的前缀和接触／任务反馈，而不只看推理延迟、视频质量或离线动作误差。仍有可信反馈且通过控制检查时，可以缩短执行前缀或切换到已验证的模块化技能；若控制超时、状态不可确认或无法验证剩余路径，就按已验证的保护策略停机或移交人工，不能仅靠缩短动作块继续运行。

## 面试与自检问题

1. VLM 到 VLA 增加了哪些系统 contract？
2. 为什么 action chunk 可以隐藏 latency，也会增加风险？
3. high-level planner 与 low-level controller 为什么应分层？
4. visual trajectory 为什么不能直接视为可执行 action？
5. embodiment-free data 的收益和新 gap 分别是什么？
6. sim-to-real 除视觉差异外还包括什么？
7. 迟到的动作如何处理？四个动作原定 0、20、40、60 ms 下发。第 35 ms 收到，再检查 8 ms，哪些时刻仍赶得上？若第一条改约到第 80 ms，哪些条件不能跟着改写？
8. real-robot evaluation 为什么必须报告 denominator 和 intervention？

## Research Outlook

下一阶段不是只扩大 VLA 参数，而是形成可验证闭环：跨 embodiment typed action、real-time adaptive chunking、uncertainty-aware controller、physical failure injection、sim/real evidence alignment 和人类接管后的状态恢复。

## Reflection

AI 从语言进入物理世界后，最重要的变化不是多了一种输出 token，而是输出拥有 deadline、控制权和后果。越强的 generative prior，越需要独立的现实反馈和安全边界。

## 本章在知识树中的位置

第23章定义 sensor/modality identity，第24章解释生成与 commit，[第25章](./25-multimodal-world-models.md)提供 action-conditioned prediction；本章把这些机制接到真实 actuator 和 environment feedback。Part IV 训练这些能力，Part V 交付模型 execution，Part VI 管理 evidence 与安全，Part VII 的 Agent Planning/Workflow 管理长程任务。

VLA 不拥有 Agent workflow；Agent 也不拥有毫秒级 controller。二者通过 typed goal、action proposal、observation 和 outcome evidence 连接。

Part III 分清了观测表示、合成输出、环境预测和实际行动各自能证明什么，不规定它们必须串进同一架构。若把一次被拦截的闭爪记录复制十遍，十行数据都不是成功抓取的示范。先分清相机帧、动作提案、实际下发命令和执行结果，才有资格问哪些记录应被保留、重复几次、以多大权重进入训练。[第27章「数据」](../part-04-training-system/27-data.md)把场景换成按库存和留存规则决定是否放行订单，追踪采集、过滤、去重和配比怎样改变训练实际消费的分布。行动和状态的语义仍由本 Part 定义。

## Review notes

- [Daily 2023-07-04](../../papers/2023/07/04/README.md#4-证据与知识整合)：HYDRA v1 §4、图 3 及附录 D.4–D.5 分别读稀疏段备用标签、在线动作模式和替代动作损失；不把三者当同一个消融或真实动作许可。

- [2609.37771v1](https://arxiv.org/html/2609.37771v1) §3.2、§4–7：同配置比较要先审实际场景、指令、轨迹及 checker，而不是据近似策略更高的原成功率授予净收益。修复后有限排名变化、物性与运动指标不外推为真实安全；详见 [日报证据](../../papers/2026/10/01/README.md)，未复现。

- `SF-2025-ARXIV-2507-05198` — Tesla，Daily2025-07-09窗July8；R97 exact-v1§3～4/T1～5及R98窄补复用，2+2+2=6，仅冻结sim surrogate参数拟合/独立外观链→policy消费者深入。保50组/轨迹非参数误差、translation.0963→.106退、白杯.467→.133与π0.6→.433、T3混分母/角误差半角与全费；不采唯一辨识或安全，未核实现复现。PRE/SAVE/完整自读/同solePOST后到。

- 2025-07-12 research / 2507.07356v1：本人消费独立首必要层R22、完整拟文经same sole PRE（R32/R34）；仅整合本段具体局部机制与反侧，原分见本日SCREENING。正文保评价支持、全部费用及回退边界，未核实现或复现实验；实际写后复核另见本日REVIEW_20261115.md。

- `SF-2025-ARXIV-2507-05227` — Tesla，Daily2025-07-09窗July8；§49/R131 exact-v1§3～5/T3～4/7～8复用，2+1+2=5，仅路线/summary适配→冻VLM feature+BEV consumer深入。保额外地图权限/MI式9→10未闭、200scene与模拟非实车、QwenVAD1.58/49.90差1.22/43.30及跨城反退/全费；不采信息最优或安全，未核实现复现。PRE/SAVE/完整自读/同solePOST后到。

- `SF-2025-ARXIV-2507-04791` — Tesla，Daily2025-07-09窗July8；本人§29/soleR58～59 exact-v1II～IV复用，2+1+2=5，仅语音选物→mesh/凸包→QP约束支持深入。保Poisson/凸包1.05、静态五人/四人replay碰撞、上身/过期几何与不可行及时限ND/全费；不采普适控制安全，未核实机复现。PRE/SAVE/全差额自读/同solePOST后到。

- `SF-2025-ARXIV-2507-04524` — Tesla，Daily2025-07-09窗July8；R56 exact-v1III～V/TI～III复用，2+1+2=5，仅顺序trajectory→6³voxel条件/示教-v-VLM producer深入。保重访覆盖、12预测8执行/40demo500ep/每50ep选择、OpenDrawer及4blocks反退/实机TDP权限/全费；不采任意轨迹或LLM安全，未核实现复现。PRE/SAVE/完整自读/同solePOST后到。

- `SF-2025-ARXIV-2507-04452` — Tesla，Daily2025-07-09窗July8；R54 exact-v1III-A～C/IV-A～D/TI～II/limitations/B复用，2+1+2=5，仅simRL→视觉BC/BC-v-RL Q选择与bootstrap/replay人口交接深入。保25/25/50mix、Franka10Hz/三seed20trial/首次100%截点、critic缺平方/排预训reset费与全费；不采sim即实机最优/全自主，未核代码复现。完整PRE/SAVE/全差额自读/同solePOST后到。

- `SF-2025-ARXIV-2507-07986` — Daily2025-07-12；exact-v1 §3–6与sole R20必要层，2+2+2=6。仅canonical§8所列具体gap深入；保该正文的关键反侧、原评价人口和全部费用，不授更强普遍命题，未核代码/复现。R23完整PRE通过；SAVE/全差额自读/实际POST以后到事实。

- `SF-2025-ARXIV-2507-07969` — Daily2025-07-12；exact-v1 §4–6与sole R20必要层，2+2+2=6。仅canonical§8所列具体gap深入；保该正文的关键反侧、原评价人口和全部费用，不授更强普遍命题，未核代码/复现。R23完整PRE通过；SAVE/全差额自读/实际POST以后到事实。

- `SF-2025-ARXIV-2507-04730` — Tesla，Daily2025-07-09窗July8；本人§45/soleR113 exact-v1必要复用，2+1+2=5，仅方向标签→迭代修正场/DAgger支持差额深入。保clip非hard安全、理想Q-v三提示、lidar82低93/跨域强提示退、真实500labels约40min定性与全费；不采全局replan/通用安全，未核代码复现。PRE/SAVE/完整差额自读/同solePOST后到。

- `SF-2025-ARXIV-2507-04049` — Tesla，Daily2025-07-09窗July8；R37 exact-v1IV/III-B/V-A～F/TI～III/VIII～XII复用，2+1+2=5，R108 actualowner仅训练多reference/Hungarian→部署anchor/prior模式支持深入。保Eq17公共项抵消/Eq18方向与非光滑未闭、八4090/六mode、SR21.56仍低/L2.87→1.05及三协议全费；不采完整GRPO/安全或GT线上，未核实现复现。PRE/SAVE/全差额自读/同solePOST后到。
- `SF-2025-ARXIV-2507-04039` — Tesla，Daily2025-07-09窗July8；R37 exact-v1III-A～C/IV-A～D/TI～III复用，2+1+2=5，R108 actualowner仅limb十步/bodytoken/previousaction PE与rollout-update同mask深入。保feature.1/PE.75、4096agents/400Msteps/3090、HLT12.56低14.60/三个10秒真机与全费；不采任意故障保证/完全无身份，未核代码复现。PRE/SAVE/全自读/同solePOST后到。
- `SF-2025-ARXIV-2507-03227` — Tesla，Daily2025-07-09窗July8；R35 exact-v1§3.3～3.4/4.1～4.2/4.4/6复用，2+1+2=5，R108 actualowner仅15相对向量/权重平滑/耦合Jacobian目标consumer深入。保五pinch/单九物任务、分环Hz/遮挡hold/拇指与疲劳/全费；不采VLA自主policy/碰撞保证或同E2E频率，未核实现复现。PRE/SAVE/全差额自读/同solePOST后到。

- `SF-2025-ARXIV-2508-03099` — Daily2025-08-07窗Aug06；exact-v1 §3/4.1–4.2/6与A.1.1–1.2必要，2+1+2=5；仅task-conditioned scalar relevancy→3D geometry→grasp candidate消费者差额深入。保derived points/伪mask、双GPU16.5s非闭环、反光/细部失败与全部费用；未核代码或复现。实际PRE/SAVE/自读/POST仅按本日后到事实，不预签。

- `SF-2025-ARXIV-2507-04047` — Tesla，Daily2025-07-09/July8，2+2+2=6；writer§38/soleR79必要及querymatching/fusion反侧复用，仅object/frontier同consumer gap深入。保50/10/10ep、4A100/164GPUh、360episode/90task、SPL12.1反退、SG3D8%与Jetson定性/3090Ti局部测时分责及全费。未核代码/实机复现，完整PRE/SAVE/自读/POST依事实。

- `SF-2025-ARXIV-2507-04494` — Tesla，Daily2025-07-09窗July8；精确v1 PDF§3.1～3.5/4～6必要，2+2+2=6，soleR57标准复用，writer另实际pp5～12仅object-frame pathintegration、同时位移vote与top-two几何goal的owner差额。保GT对象/pose、77隔离YCB、RGBD/多sensor与jump权限、score非posterior、timeout/扩容成本及FLOPs排采集；不采脑同构/通用worldmodel/同wall净速，未核源码/实机复现。原Only理由经same sole指出放大命题而撤销；完整PRE/真实SAVE/完整自读/same sole实际POST依以后到事实。

- `SF-2025-ARXIV-2507-05240` — Tesla，Daily2025-07-09窗July8；exact-v1§3.1～3.4/Alg1/4.1～4.4/T3～5/6/App3，2+2+2=6，same sole R55标准必要复用，仅连续历史原KV-v-geometric代表筛选/动作consumer gap深入。保RGB-v-depth/pose、8frame/voxel最新非pool、window训练量共变/指标反退与训练prune伤、Go2D455/远4090四action计时另通讯及全费；不采无限memory或物理deadline，未核源码/实机复现。完整PRE/真实SAVE/全自读/same sole实际POST依以后到事实。

- `SF-2025-ARXIV-2507-06219` — Daily2025-07-10/Jul09BJT；exact-v1 III–V/VM式1–3/VI，3+1+3=7，消费sole R22，仅breadth/density/embodiment与速度混杂差额。保手选任务/scene-object共同变、AWB/OXE材料差、分步分数非SR、FoldShorts反退、VM条件均值/重采语义/dynamic限制及全费；不授普适scale law/净2.5x或实机安全，未核代码/复现。

- `SF-2025-ARXIV-2507-02356` — Daily2025-07-05，exact-v1 §3–7必要/Limitations/C.4设置，2+1+2=5；仅扰动action借原transition并距离惩罚的训练资格gap深入。保NAMDP非真实MDP、Q低非Q准、Gaussian/Laplace支持与训练+3%/+9%作者局部wall/全费；未采全理论/未核代码复现，不授真实安全。

- `SF-2025-ARXIV-2507-22380` — Daily2025-08-01；2+1+2=5，exact-v1 R20必要域；仅featuremask训练/50轮环境干预搜索消费者差额深入。保单任务/3seed/50episode、.23→.82与正文.88不齐、DR.91反侧、55min4GB→65min5GB及全费；不授因果图/实机安全，未核代码复现；PRE/SAVE/自读/POST按事实。

- `SF-2025-ARXIV-2507-02864` — Daily2025-07-05，保MultiGen v1题名；§3.1–3.3/4.1–4.4/6必要已显示域，2+1+2=5，仅simvideo→generatedaudio→policy的监督/真实读口差额；保audio producer额外正向虚拟camera与受遮挡policycamera不同权限、1031realvideo适配、主policy无realrobotdemo与10realqualitydemo分人口、8条件各12评NMAE非success、极端容器/碰撞与全费，不授物理声学真值/全链无真实数据或安全，未核实现复现。独立PRE精确补语已落实，实际SAVE/自读及same sole POST见本日过程/复核记录。

- `SF-2025-ARXIV-2512-15692`；Daily2025-12-19补Dec18；2+2+2=6，exact-v1IV–VI/Eq1–3/Alg1–2/TI–III/A，R39；仅冻video hidden-v-independent actionflow gap深入。保Cosmos2-2B/5帧/τv1非全控制一步、SIMPLER46.9对按task56.3/Stack12.5<20.8/LIBERO93.9<96.9、200h与512/480episode不同人口、HWprecisionCIwallSLO ND/全费，未核实机；PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2512-15411`；Daily2025-12-19补Dec18；2+2+2=6，exact-v1§3–4/T3–5/B.2，R25；仅同observation原/双向合成动作监督gap深入。保48Dhuman/14Drobot、4A100BF16b128预训/2A100b32适配、900h非matched全预算、50task/2500demo选20、real30/task、bottle6<12/umbrella25<35、H/steps/CI/wallSLO ND/全费，未核实机代码；PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2512-15020`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1IV–VI/T1–4必要层§24；仅GTaction替换/预测action→futurefeature支持日程gap深入，保3seed/every200ep20rollouts/SR5跨训练top5、T4/To2/Ta3与100train10DDIM、RTX5880、有限Piper/D455杯叠/4060时延非完整SLO/realNCI ND及全费。p完整schedule未披不认证执行recipe，未核代码/实机，PRE/SAVE/自读/actualPOST按实际。

- `SF-2025-ARXIV-2512-15258`；Daily2025-12-19补Dec18；exact-v1 §3.1–3.5/4.1–4.3/T1–3，2+2+2=6，只几何安全/waypoint到重分时controller具体影响域深入；保OrinNX16GB/30W、AWQ文本秒/token与2–3Hz不同口径、各stage反退、depth误差/动态障碍/不可行与安全包络未闭，未核实现/flight，PRE/SAVE/POST依本日实际。

- `SF-2025-ARXIV-2512-09851` — Daily2025-12-12补Dec11；2+2+2=6/R22，R102 exact-v1 §3.1–3.4/4.1–4.3/5.1–5.4标准必要。唯一Ch26透明指端共同producer/marker-v近场视觉与DP消费gap局部深化；保64marker/8traj1628frame、UMI/Vive/各task62–147demo/150epoch/20trial(排序24)、Eq4传感分支记号不补及全部费，不授完整120Hz/force truth。未核视频/代码/真机复现，PRE/SAVE/完整自读/sole POST据本日。

- `SF-2025-ARXIV-2512-09619` — Daily2025-12-12补Dec11；2+2+2=6/R22，R98 exact-v1 III-A–B/IV-A–E/TI–III/V标准必要。唯一Ch26image hidden→冻结VGGT latent监督-vaction消费gap局部深化；保UniVLA额外预训/45epoch8A1009天、singleframe非32历史、60k-v48k/验证选点、Spatial与位置/组合反退及全费，不授真实geometry/独因果。未核代码/实机复现，PRE/SAVE/完整自读/sole POST据本日。

- `SF-2025-ARXIV-2512-09928` — Daily2025-12-12补Dec11；2+2+2=6/R22，R104 exact-v1 §3.1–3.5/4.1–4.5/T1–3/8.3/9.1–9.4标准必要。唯一Ch26codec历史motion条件-v未来motion/action共同提案gap局部深化；保Prismatic7B/OXE/8A100、combined121.6ms-vsingle72.9、真Piper三task各100demo/20trial与全费，不授lossless/异步队列或20Hz全链。未核代码/真机复现，完整PRE/SAVE/selfread/sole POST据本日。

- `SF-2025-ARXIV-2512-09537` — Daily2025-12-12补Dec11；2+1+2=5/R22，R94 exact-v1 II/III-A–E/IV/V-A–C/TI–IV标准及直接安全反侧必要。唯一Ch26持续velocity transform/历史感知估计-vnav/loco接口gap局部深化；保5090各stage/训练特权、Go2/Mid360/Orin/有限真机及低/后方障碍失败、50Hz局部与全费，不补独立硬shield。未核代码/真机复现，完整PRE/SAVE/selfread/sole POST据本日。

- `SF-2025-ARXIV-2512-09310` — Daily2025-12-12补Dec11；2+2+2=6/R20，R83 exact-v1 III-C–F/IV-A–D/TI–II及直接失败标准必要。唯一Ch26点/skill/双手占用条件化同步tuple gap局部深化；保GPT4.1/GroundedSAM/scene raycast/FinalIK权限、112/120及Op成功人口、组合消融/单手退化与全费，不授独立状态反馈/真实机器人或实时安全。未核代码复现，PRE/SAVE/完整自读/sole POST据本日。


- `SF-2025-ARXIV-2512-09101` — Daily2025-12-12补Dec11；2+2+2=6/R20，R61 exact-v1 §3.1–3.4/4.1–4.6/T1–5/5/A3标准必要。唯一Ch26新观察下full-horizon未执行低confidence重开-v实际commit gap局部深化；保VQVAE四action/token、Short四观察、三benchmark/150task与选top5、三seed/4090、60demo毛巾25真机trial及全费，不授Bayesian confidence/原seq分布或机器人SLO。未核实现复现，完整PRE/SAVE/自读/sole POST据本日。
- `SF-2025-ARXIV-2512-05107` — Daily2025-12-06补Dec05；R105 exact-v1§4–5/E3–6/Alg1–2/T1–2/A/B2–4标准充分层复用，2+2+2=6；仅stage标签→offline margin/online potential两consumer gap深入。保固定cost无直接反传/梯度方向、PBRS增广/端点条件与Alg2符号不拼、300×3seed-v24trial/benchmark选点、pi0局部退及全费；未核全部C potentials/代码复现，不授实体安全。完整PRE/实际SAVE/selfread/solePOST以后到层。


- `SF-2025-ARXIV-2512-04537` — Daily2025-12-06补Dec05；R55 exact-v1§3–5/E1–3/T1–4/A–D标准充分层复用，2+1+2=5；仅跨外观配对video-v-action监督及condition只读gap深入。保UE人工IK/14scene11172pairs、更多训real退/新本体LoRA、50+50评/多选偏好非严格胜率、90frame约7.5min与全费；不授逐帧/背景无损或安全动作标签，未核全视频/代码复现。完整PRE/实际SAVE/selfread/solePOST以后到层。
- `SF-2025-ARXIV-2512-05094` — Daily2025-12-06补Dec05；R99 exact-v1§3–7/E1–3/T1–3/D必要标准层复用，2+1+2=5；仅噪声keypoint降权-v-fidelity及futuregoal/teacher/保护实机consumer gap深入。保AMASS/PHC/retarget非无监督、student29.78%非teacher86.77%、幸存/NT分母与局部反退、吊架/先仿真、PD200-v500Hz不拼及全费；未核全reward/视频/代码复现，不授真实安全/SLO。完整PRE/实际SAVE/selfread/solePOST以后到层。


- `SF-2026-ARXIV-2607-11498` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 S3–6/B1/B5标准必要及保RGB栅格的metric pointmap消费gap深化；保same D/K/E cues控制、EE仅平移、点云预算/融合混杂、单checkpoint/任务反退、相机数/FOV/标定条件和第二tower全费，不授任意等变/净速/实机安全。未核代码/复现；真实PRE/SAVE/selfread/sole POST依后到本日canonical记录。
- `SF-2026-ARXIV-2607-13033` — Daily2026-07-16补Jul15；2+2+2=6，exact-v1 §3–4/D标准必要R15有效，仅sim-state phase/失败形状生产-vdense sensor消费具名gap深入，R16完整PRE通过。保progress proxy/非保policy、MPC distance非成功、各10真机trial与全造数/模型/rollout费；未核实现/复现，不授一般物理安全。实际SAVE/selfread/POST依本日后到事实。

- SF-2025-ARXIV-2511-22134 — Daily2025-12-02补Dec1；2+2+2=6，sole R27 exact-v1 §3.1–3/Eq1–8/§4.1–4/T2–8/§5/C.2必要，仅AND训练reasoninglabel筛选与按域action/reason双logitteacher消费gap深入。非model层pruning/在线仲裁；保DDM人标/二阶运动单位、teacher反退/实机均值张力/复合judge非安全与全部标签/forward费用，不授能力无损或20%净SLO；未核像素实现复现。PRE/SAVE/POST依实际。

- SF-2025-ARXIV-2511-21886 — Daily2025-12-02补Dec1；sole R11 exact-v1 II/III/IV/TI–III/VI-A/B/E/F必要，2+1+2=5；writer消费有效Source，仅ADG执行代理→planner代价/预算及旧CBS保证失效gap深入。保SMART标签/人工deadline与资格截断、非同搜索预算、局部315.8ms及HW/ND/全费，不授概率校准、真实deadline、安全或最优，未核代码/复现。完整PRE/SAVE/POST依本日后到事实。

- `SF-2026-ARXIV-2607-07855` — Daily2026-07-11补Jul10，2+1+2=5；exact-v1 §2.3/3/4/F.3必要，root R13/R26实际Source/owner/完整PRE通过后保存16515后两段。保固定σ均值反例、population-vSGD、MRN三角v真实可达、绕行/任务反退；未核全proof/实现或复现。实际POST以后到本日REVIEW为准。

- SF-2025-ARXIV-2511-17097 — Daily2025-11-25补Nov24；2+1+2=5，R22 exact-v1必要复用，仅在线soft instruction-prefix与policy共同消费差额深入。保1.2M/500K/oracle标签/NVILA两2B八H20及三阶段费、顺序假设/2动作NE退/RxR称谓冲突/成功only时间；未核实现/复现，不授完成真值或全流量SLO。完整PRE/POST仅本日实际层。
- SF-2025-ARXIV-2511-17199 — Daily2025-11-25补Nov24；2+1+2=5，R24 exact-v1必要复用，仅3D+时间条件至delta/duration消费差额深入。保VGGT估计/人工duration、LIBERO40-150Ksim/Qwen2.5VL7B/8RTX6000Ada两stage、联变和全费；未核像素/实现/真robot，不授metric几何、唯一因果或deadline。完整PRE/POST仅本日实际层。
- SF-2025-ARXIV-2511-17366 — Daily2025-11-25补Nov24；2+2+2=6，R24 exact-v1必要复用，仅统一连续frame/视觉与motion码预训/连续head-IK消费差额深入。保EgoAtlas343K-89.72M八源/24H10072h与post8GPU-LoRA32、bf16骨干fp32head、六任务20trial/lighting持平/全费；未核代码/复现，不授future观测或零本体适配。完整PRE/POST仅本日实际层。

- SF-2025-ARXIV-2511-17502 — Daily2025-11-25补Nov24；2+2+2=6，R32论文事件资格/早artifact分离，exact-v1§3–4必要，仅chunk动作独立mask-v-连续性差额深入。保Chameleon已有pretrain、M2/N1/K5或10/α10、50simrollouts/两SO100任务10trial、67.2/67.8及WM PSNR反侧、训练配置ND与全费；未核像素/实现/复现，不授physics/真实安全或通用Hz。完整PRE/POST仅本日实际层。

- `SF-2026-ARXIV-2607-04739`，[exact-v1](https://arxiv.org/html/2607.04739v1#S4)III–VI，2+1+2=5；只观测score差/离线标签→在线forecast-prefix，保Gaussian/局部/离散chunk、bestcheckpoint人口与全费；root实际必要/owner/完整PRE已通过并授局部位，实际POST以后到记录为准，未复现。

- `SF-2025-ARXIV-2511-15279` — Socrates，Daily2025-11-21补Nov20；§293/R277事前2+2+2=6，§294/R278 exact-v1 S3–5/Eq1–6/T1–2标准必要，仅bbox/RF伪动作→筛选保action替GTbbox→单步真实相机consumer gap深入。保450/50与300校准身份未齐、软件crop权限、positivezoom/未来多步、RL符号/单位/负A冲突、局部反退与全费；不采完整RLrecipe/全局词表最短/无忘/自主闭环或物理安全。未核全部像素/源码/机器人复现，完整PRE/真实SAVE/fullselfread/same sole实际POST以后到层为准。

- `SF-2026-ARXIV-2607-04637` — Daily2026-07-08补Jul07，[exact-v1](https://arxiv.org/html/2607.04637v1)相称必要root已独核，2+1+2=5；仅本段具体接口差额深入，保正文采用域/直接反侧与全费用，未核实现/复现。完整PRE经核并授权后实际SAVE，实际POST仅以后到本日REVIEW为准。
- `SF-2026-ARXIV-2607-04652` — Daily2026-07-08补Jul07，[exact-v1](https://arxiv.org/html/2607.04652v1)相称必要root已独核，2+1+2=5；仅本段具体接口差额深入，保正文采用域/直接反侧与全费用，未核实现/复现。完整PRE经核并授权后实际SAVE，实际POST仅以后到本日REVIEW为准。
- `SF-2026-ARXIV-2607-04609` — Daily2026-07-08补Jul07，[exact-v1](https://arxiv.org/html/2607.04609v1)相称必要root已独核，2+1+2=5；仅本段具体接口差额深入，保正文采用域/直接反侧与全费用，未核实现/复现。完整PRE经核并授权后实际SAVE，实际POST仅以后到本日REVIEW为准。

- `SF-2025-ARXIV-2511-15520` — Socrates，Daily2025-11-21补Nov20；§266/R250事前2+2+2=6，§267/R252实际exact-v1 S2–5/A1/式1–25标准必要后，仅原标量score松弛gain/闭环谱gap深入。保strict边界、stable expert依赖、N维非对称正定推广反例/非交换与B逆资格、任意drift说法不采、无随机/学得score/离散/vision验证、完整费用与退路；不授真实机器人稳定/数据集质量通证/净速。未核全相图像素、外部实现或复现，真实PRE/SAVE/fullselfread/same sole actualPOST以后到为准。

- `SF-2026-TOYBLOCKS`：2026-11-06 官方 ToyBlocks，采用训练支持定义、特权示范/原始观察分界与 high/low oracle 诊断；不采用未完整配置的数据生成倍率、通用 sim-to-real 或安全保证。

- `SF-2026-ARXIV-2611-08449` — Daily2026-11-07/Nov06；exact-v1，消费 SYSTEM 必要及 nov07_arxiv_training 独立核准的完整最小 PRE，仅本差额深入。正文保假设、直接反侧、全费用与回退；未核代码/复现或通用保证。作者真实 SAVE/完整两肩与本人注自读后交该非 Source 作者 actual POST。

- `SF-2026-ARXIV-2611-08425` — Daily2026-11-07/Nov06；exact-v1，消费 SYSTEM 必要及 nov07_arxiv_training 独立核准的完整最小 PRE，仅本差额深入。正文保假设、直接反侧、全费用与回退；未核代码/复现或通用保证。作者真实 SAVE/完整两肩与本人注自读后交该非 Source 作者 actual POST。

- `SF-2026-ARXIV-2611-08308` — Daily2026-11-07/Nov06；exact-v1，消费 TRAINING 必要及 nov07_arxiv_system 独立核准的完整最小 PRE，仅此差额深入。正文保假设、反侧、完整费用与回退，未核代码或复现、不授通用保证。作者真实 SAVE/完整两肩及本人注自读后交该非 Source 作者 actual POST。

- `SF-2026-ARXIV-2611-07513` — Daily2026-11-07；exact-v1 §3–4.5/Tables2–6，2+2+2=6，标准必要后仅shared masked continuous-action path的具体gap深入。main4.46B与counterfactual8.35B分开，不将EGC1单位坐标定义当物理安全，NLR有限差分与ASCR也非能力/总成本证明；保block提案/commit、坐标loss/梯度冲突与独立controller。未核全附录/代码或复现，root必要/actualowner/完整PRE通过；实际SAVE/selfread/非writer POST按本日后到记录，不预签日级。

- `SF-2025-ARXIV-2511-16050` — Avicenna，Daily2025-11-22补Nov21BJT；§216事前2+1+2=5，exact-v1 S3–5/Eq1–7/TII–III与限制标准必要，§217部署token实际依赖触发F5/F7完整原PNG白底只读渲染后实view。确认CVAE训练encoder-v-policy memory两encoder不同，lighting平均latent→FiLM/sequence token→leaderchunk→bilateral follower消费者差额；保latent非独立光照真值、10demos/五rollouts/FiLM蓝光优于full与零成功、成功条件计时/全费，图1000Hz/Avg100Hz非完整deadline/abort。current2026v2新drawer/peg不回填v1；未核全像素/视频/代码机器人复现，完整PRE/SAVE/fullselfread/same sole actualPOST以后到为准。

- `SF-2026-ARXIV-2607-02503` — Daily2026-07-04补Jul03，2+2+2=6；复用root R79唯一必要/日期，作者仅jointaction/tactile去噪、visualanchor读口与部署分支剪除的支持差额深入。保未来touch非真实sensor、trainingcontacthinge/keysdetach非runtime安全或全参数保护、partialcredit/单task/有限trial与预训去噪远传全费；未核code/像素或复现，不授30Hz全闭环/物理安全。root R87完整PRE授指定单段/注；作者真实SAVE/fullselfread后待root actualPOST，不预I/DAY。

- `SF-2025-ARXIV-2511-16449` — Daily2025-11-22补Nov21；exact-v1名VLA-Pruner，2+2+2=6；sole R82实际§3–6/T1–4/A1/Alg1–2/复杂度/B1–2/B5.1/T5/C必要首层采用，writer另核4.2(a)/(c)。仅双score pool/union/距离过滤与history提案gap深入，保回映/未留patch/重置和last-layer-v-layer3未齐、目标切换/质量与单位反侧及全费；v1已有Combine-then-Filter/1.99x，不判仅后版新增。不授完整时间recipe/无损控制/安全，未核全附件/代码或复现。

- `SF-2026-ARXIV-2607-02466` — Daily2026-07-04补Jul03，2+2+2=6；复用root R68唯一必要/日期，作者仅实际动作逆动力预训→language替future-view的condition交接差额深入。保无language不免acttrace/语义/人工安全库介入、两阶段支持/有限任务/反侧及8H100-vGPUhours口径与全费；未遍附件/code/像素或复现，不授纯因果分解/无未来泄漏/通用物理安全。root R80完整PRE授指定单段/注；作者实际SAVE/fullselfread后待root actualPOST，不预I/DAY。

- `SF-2026-ARXIV-2607-02417` — Daily2026-07-04补Jul03，2+1+2=5；作者首次S3–6/A1/A2/C1/C2/C4必要，仅hindsightgain→ARhidden→独立camera-pose消费者与detach责任差额深入。保goal/pose特权非真实intent、预测gain非已读证据、realLoRA额外数据、CA点云代理/成功条件步数/局部反退与全费；未遍附件/视频/代码或复现，不授安全/uncertainty校准/实时。root R78完整PRE授指定单段/注；作者实际SAVE/fullselfread后待root actualPOST，不预I或DAY。

- `SF-2025-ARXIV-2511-16175` — Avicenna，Daily2025-11-22补Nov21BJT；Mantis exact-v1 §3/§4.1–4/T1–2/§5/AppendixB/D-T3–6，事前2+2+2=6，仅current视觉bypass/DVF-latent→actionqueries消费及阶段language监督gap深入。保LAT非真实动作/冻结与connector范围不补recipe、DVF推理删除非免费、Goal/残差/三理解指标反退、实机5尝试/逐项失败及缺state rollback与全费；不采全面能力保留/单次实机率/ATE次数即净速或控制安全。未核全视频/图像素/源码/实机运行，完整PRE/真实SAVE/fullselfread/sole实际POST只以后到层，不预签。

- `SF-2025-ARXIV-2511-15200` — Socrates，Daily2025-11-21补Nov20；完整题摘后仅S1.p5/p4最小决定域→事前2+2+2=6，再exact-v1 §2–4/6/7.1/7.3/7.4/Table1/2/4–7必要，仅demo-reset与teacher/student observation混采两人口/BC-loss-v部署反侧gap深入，成熟RSI/DAgger/WBC不计新算法。保200sim示范/预训、特权226-v学生113+visual、realSysID/FOV非零真实数据、GPU/经验batch混杂、65535算式不齐、54/59-vstreak与expert单人口/全费；不授全recipe/规模唯一必要/硬安全。currentv2与projectdated实验历程非public依据，未看全图/视频像素/7.2全部奖励/实现或复现。完整PRE/SAVE/fullselfread/同sole实际POST只以后到真实层计，不预I/DAY。

- `SF-2026-ARXIV-2607-01768` — Daily2026-07-04补Jul03；2+1+2=5，必要Source/actualowner/完整PRE由root独核，仅双producer contact一致性/每步guide后transition；几何非force/无穿透、GT长度/非全factorial/指标时间反侧及逐步梯度全费的具体gap深入。不授真实接触/机器人控制安全，未核代码/复现。按root具体窄位与确切修正已真实保存，自读/sole actualPOST以后到本日事实，不预I。

- `SF-2025-ARXIV-2511-15704` — Socrates，Daily2025-11-21补Nov20；事前2+2+2=6，exact-v1 §3–5/6.2–6.5与Fig4两幅真实像素，原AB/P分层复用；仅分阶段human/robot数据角色与GRL→sharedfeature/flow梯度消费者gap深入。保π0/混合robot先验、pre/post raw-v-sample62.2/70%human、pouring1完整＋双侧各30分阶段robot示范、OOD human已见/弱language判定、子阶段反退/小trial/碰撞与全费；不采总一条robot监督、probe不可分即完全域不变、无监督新行为/通用安全或全生产净费。未核全部像素/实机视频/retarget源码/训练或复现；schema/动作质量与保域条件分责，PRE/SAVE/fullselfread/同sole actualPOST以后到真实层计，不预I/DAY。

- `SF-2025-ARXIV-2511-15605` — Socrates，Daily2025-11-21补Nov20；事前2+2+2=6，exact-v1 §3–6/AppA–D/F必要，静态官方current89d8764的entry/reward/video/score直接consumer补核，仅同policy成功reference→失败distance载荷与批依赖gap深入。保首版Eq5/8方向及空集/退化未闭、current异配方非2025执行证明、one-demo/V-JEPA外部先验、curated单调评测非真progress、zero-shot/219步反侧与全费。不采完整update正确、无额外监督、统一倍率/净费或实机安全；未核全AppE/G/图像素、actor/KL实现或训练/机器人复现。完整PRE/真实SAVE/fullselfread/同sole actualPOST只以后到真实层计，不预I/DAY。

- `SF-2026-ARXIV-2607-01378` — Daily2026-07-04补Jul03；exact-v1 §4/§5/Tables1–2/具名失败，2+2+2=6，仅生成内跨chunk barrier数值修正接口。保knownsimstate/EEF-only/single-integrator/ellipsoid近似、Object反退、SLSQP非全局/总可行与全部预测优化去噪费用，不授真机/连续轨迹或完整安全。root必要Source/真实owner/逐字PRE已通过并授窄位；作者真实SAVE并完整自读新增/两侧/本人注，实际POST以后到真实记录为准；未核实现/复现。

- `SF-2025-ARXIV-2511-14659` — Cicero，Daily2025-11-20补Nov19BJT；NORA-1.5 exact-v1/R6联合日界/旧AB窄P，current仅十作者/唯一v1Nov18 16:55:48/commentsURL未回填后版。writer§320首次正式必要前2+2+2=6→§321 S2.2/S3.1–3核心→§323另S4.1–5/S5/T4–6/A评价/C训练必要，sole R508有限独核。仅预测t+N-v真实goal/subgoal与GTA→W/L→FM/FAST两更新消费者gap深入，保Eq7/8-v6/7/8未闭/无exactdensity或动作真值。VM基77.9/end76.4/sub78.7/GTA81.2/end组合82.8/sub组合79.0；VA end组合71.9<GTA72.5/sub组合73.0，LIBERO94.5→95.0/94.9/94.8伴Object/Goal退。真机FAST整体56.92→sub组合70/end61.53/GTA57.69，unseen46→62=16pp非原16.08；task7 Dist0→10且success40→70/task11 Dist20→50且success10→30分开保，非全部退步/安全。LIBERO各500ep/3seed、Simpler>1000ep/2run；Galaxea1000teleop/9任务/原每10trial后13扩展，不补新四trial/CI。FM真机弱FAST/50k-v4Mframes解释非因果；400Mexpert/jointCE+10FM、900k/B256后150k/B512/LR5e−5/5kwarmup/约960H100h不补卡数，DPO/WM全recipe/β/候选成对数/精度/全wall-$ ND。全示范-WM-候选排序-两路径训练/真实执行质量路径旧能力费与原SFT/受控接管保；未图像素/全baselines/code/真机或复现，不授通用recipe/安全/净效，PRE/SAVE/fullselfread/sole实际POST仅真实后到。

- `SF-2026-ARXIV-2606-31377` — Daily2026-07-02补Jul01；exact-v1 III-B–D/IV-A–C/V，2+2+2=6；仅VLM弱stage标签到在线分阶段reward，保环境success/OOD与grasp代理、固定顺序/14task四seed30expert/PickCube退、实机仅10train5成功test reward曲线及全费，不授单调/最优不变/真机RL安全。writer必要/root R30及完整PRE已核；SAVE/selfread/POST以本日actual层，未跑实机/训练。

- `SF-2025-ARXIV-2511-14427` — Cicero，Daily2025-11-20补Nov19BJT；MSDP exact-v1/R6联合日界/旧TOPIC3完整AB窄P复用，currentv4Jun10'26/RA-L只字段不回填，无版号自动深入。writer§324首次正式必要前2+1+2=5→IV-A/B/C→另V-A–D/VI直接设置评价/caption定位，sole R510有限独核。仅冻结融合表示→actor先vision均池再modality均池/critic learnable-query cross-attn的读取和参数消费者gap深入；encoder冻结/同raw支持、预训onlymask/vision不全缺、R当前-vP动作条件next保，不是privilegedcritic或sensor因果。Fig7 MSDP-P/PushCube未绑定各variant两端完整配置，不签只改critic/2×2/稳定性唯一因果；未像素不报曲线。Concat/PoE/VTT瓶颈/重建目标与mask不同，sim30k随机样本/30kpretrain/500kinteraction口径-vupdates未全绑、12runs95%CI；Drawer仿真瓶颈/PoE同达最优保。Franka64²RealSense/本体四FT/阻抗controller/末端或aruco成功，20示范+约2000play合约3000样本、6000online另Peg6000pretrain/每online各2actorcritic、Push10000/4critic1actor；Peg5run/Push3run、Push P失败-vR/VTT可高成功，数据量/history解释非因果，<55min全pipeline是作者两任务自报/firstsuccess非final。HWprecision/optimizer/LR/完整wall-$等ND，全采集标定/预训/桥接-replay-online与真实失败回归费及原pool/当前重建/普通控制退路保；不授安全/通用robust/净速，未所有图/代码/真机或复现。PRE/SAVE/fullselfread/sole实际POST仅真实后到。

- `SF-2026-ARXIV-2606-31382` — Daily2026-07-02补Jul01；exact-v1 §3.2–3.4/4.1–4.5主表/5，2+2+2=6；仅direct/recovery分验与module差方向，保Projector20%反例/Long1%非overall、OpenVLA与π保持幅度/未披CI及全费，不采causal语义定位/无损/净速。writer必要/root R28及完整PRE已核，SAVE/selfread/POST以本日actual层，未运行剪枝核/训练。

- `SF-2026-ARXIV-2606-31723` — Daily2026-07-02补Jul01；exact-v1 §3.2–3.3/4.1/4.3，2+2+2=6；root R14首次必要writer消费，仅触觉当前/未来prior高频修正VLA chunk。保tanh非稳定/安全、长窗退/USB单任务消融、四A100/5090/RealMan/DM-Tac/50trial/温和扰动及全费；不授全部因果或任意sensor安全。完整PRE经root核；SAVE/selfread/POST依本日实际层，未运行实机。

- `SF-2025-ARXIV-2511-14391` — Cicero，Daily2025-11-20补Nov19BJT；TLS-Assist旧TOPIC4/Ohm AB/R6联合日界复用，sole R470必要前2+2+2=6→R471分调用v1 S3、S4/5与T1–4完整数表，由writer完整消费；实际物理安全仅cue producer/三帧状态/行动权限与有限闭环反侧深入，完整感知冗余→聚合模板→原LLM driver gap，非已实现硬交通规则。三view/frontcenter720×1280裁剪/失败退单view，light四色/off多数/平局red>yellow>green>off，三帧权重可使当前yellow3<旧green6；全no_detection argmax/reset/freshness、ego-lane关联/off映射/阈值未补recipe。YOLO11x56.9M与11l26.3M/COCO，ATLAS33k/73k/25类300ep→CARLA588红绿50ep6fold83:17，sign4388合成+CARLA5类300ep80:10:10；源scene谱系/跨town独立资格未闭。LangAuto八town三route长度/每配置3repeat均值无CI，作者reproduce非本任务复现；18.53/7.46ms仅局部infer，HWprecision/B/FPS/LLM-call/全wall ND。LM full DS42.57弱TLR46.08、Long27.11<base27.46/RC37.88<40.36，BEV整体IS.86<.90/红灯1.65弱TLR1.34，组合非各项最优；T2/T3 fullRC与文字去SV Long28.02-v表38.02冲突保，不私拼跑数。DS是逐route RC×IS后均值，IS含暴露/终止非每公里风险；T3空cell展平未按x错认消融。全感知/训练/状态/模板/语言控制与失败回归费保，未看Fig2/3像素/全prompt/后版/源码或实车；完整PRE/SAVE/fullselfread/sole实际POST仅后到真实层，不预签。

- `SF-2025-ARXIV-2511-10874` — Maxwell，Daily2025-11-18补Nov17；exact-v1 §2/4.1–4.2/Alg1–2/§5/A1/A3必要，B条件complete与未闭假设实际读，2+2+2=6，仅jointcontact/relative motion-v两层匿名执行gap深入，原P/联合日/current说明复用。保pixel/预算soft-v硬执行、匿名/本体假设、B1未闭/省枚举非同保证、286manip-v270planner/9-v125规模、MAPush宽阈值不同体与预算、avg-vsum路程/全费；不认证完整recipe、真实安全或完整实时SLO。未核全相关工作/视频/图像像素/源码或复现；全文PRE/SAVE/fullselfread/sole实际POST只以后到真实层计，不spawn/改任务设置。

- `SF-2025-ARXIV-2511-11478` — Maxwell，Daily2025-11-18补Nov17；EmbodiedSlotSSM exact-v1 NonMarkovian/Benchmark/Method/Experiment/Conclusion、式1–11/Prop1/T2–4，2+2+2=6，仅对象slot递归/训练未来-v在线关系消费与oracle进度gap深入，原P/联合日/current说明复用。保错绑/近似视觉非严格信息证明、oracle弱基线不归自主记忆、原80.1-v逐任务83/子目标-v成功、chunk/monitor支持与全费；不采完整recipe/无oracle因果、真实对象ID/充分belief、净速或物理安全。未核全部图/代码/实机或复现；全文PRE/原稿SAVE/fullselfread/sole实际POST只以后到canonical真实层计，不预签。

- `SF-2025-ARXIV-2511-14499` — Cicero，Daily2025-11-20补Nov19BJT；[RiskSemanticDistillation exact-v1](https://arxiv.org/html/2511.14499v1) sole R294事前2+1+2=5、R295首次§3/另调用4–6/T1–4与R297图1/3原像素、§1.p1.1–p3.1部署段由writer完整消费。仅离线VG/VLM弱risk目标→标定PV query读取BEV的辅助监督→原planner consumer gap深入，非一般teacher不是真值。保六PVquery/投影维序不补recipe、riskhead实际删去/输出decoder/重叠mask未核、GT教师非独立riskGT/Diff_Risk口径、ADE3s反退/Dev10切片与rollout不明、50M/1%/10x非同费实测/全费。VAD ResNet50/FPN/BEV100²/2past6future/AdamW2e−4/cosine，HWprecision/Qwen size/batch/epoch/teacher token/独立CI/全时延ND，10Hz非控制频率。不采因果risk/实车安全或零runtime实测，未看图4/全部视频/代码或复现；完整PRE/SAVE/fullselfread/solePOST只后到事实，不预签。

- `SF-2025-ARXIV-2511-14178` — Cicero，Daily2025-11-20补Nov19BJT；VLA-Pilot exact-v1有效AB/最小III核心复用、writer§226/sole R365追加前2+2+2=6，writer仅S4/5、sole R366仅S3.SS2.p2.1/SS3.p3.1-p4.1/SS4.p1.1-p2.1与block math，R367 current v2只III-C/D及邻接Alg1由writer完整消费，仅reward code→elite/partial-noise原head→执行critic改reward组合gap深入。保n/N/alpha与实际noised-state/time binding未齐、非exact tilt/manifold/任意head、v1直到完成-vv2 Nmax失败不倒证；未核后版效果/视频/所有prompt/代码或实训。DOBOT双Nova2 6DoF+gripper/三RealSense、DiVLA2B/RDT1B、GPT4o temp.2/max1000、32候选/10轮、六任务/每scenario五instruction/作者20trials；主.31/.30→.62/.60、OOD三任务.50-v.12/.19与Franka四项有限，MSR/±人口与SOA真值/50demo对比全费不等。HWprecision/完整checkpoint/动作chunk-clock/denoise步-schedule/τ/maxloop数值/独立CI/全墙时ND，全部关键点/MLLM/reward/critic/候选/去噪/重试reset/执行回归付费。不采唯一因果、zeroonlinefee、精确recipe/安全/限时收敛或净速；完整PRE/SAVE/fullselfread/sole实际POST只后到真实层，不预签。

- `SF-2025-ARXIV-2511-14131` — Cicero，Daily2025-11-20补Nov19BJT；R3有效AB/Regulator三criterion整段复用，sole R402正式必要前2+2+2=6、R403仅v1 Sx3.SSx1–3/另调用Sx4/Sx5由writer完整消费，仅条件干预/critical formulation→强模型候选动作与typed共享bank/必要重启gap深入。保Runner160M/GridMM/RGB-D-grid非纯RGB，Ruminator GPT4o描述-plan-action候选/图像-v文字不同来源，revisit4/TL20/GNN.35非真实到达或安全。R2R/REVERIE Matterport90场景，SR距离<3m/RGS IoU>.5非交付，R2RTL15.68>13.27/SPL66-v65是1pp，REVERIE3.28/3.30pp仅该表，MiniGPT4干预49.39/35.73弱无干预51.37/36.47。A100/Python3.8/PyTorch1.12/Ubuntu16.04.7，precision/卡数/GPTsnapshot-temp-token/GNN训练预算/最大干预重启/并发CI/全wall-peak ND；全部传感grid/训练/评分/VLM-bank/清空重走与独立回归费，不授无训练/零费、deadline或真实安全。未核完整prompt/轨迹像素/旧GridMM代码或导航复现；完整PRE/SAVE/fullselfread/sole实际POST只后到真实层，不预签。

- `SF-2026-ARXIV-2606-27295` — Daily2026-06-27补Jun26；[exact-v1](https://arxiv.org/html/2606.27295v1)。原2+2+2=6；root sole首次标准必要§3–6，writer只训练输入权限真实差额深入并亲读能力继承前肩/原子示教后肩。保视觉用于造数/人审、paired预算、StarVLA非第二LA-v-VLA、slice反退/安全分验与全费；不采免视觉来源或部署忽视视觉。root范围通过，实际SAVE/POST以后到为准；未核代码/复现。

- `SF-2026-ARXIV-2606-26423` — Daily2026-06-27补Jun26；[exact-v1](https://arxiv.org/html/2606.26423v1)。原2+2+2=6；readerB B37首次标准必要§3–5/仅接触资格§7–9，writer仅三producer有序SE3 composer/controller-profile差额深入并亲读完整interaction-frame/UMIFT邻接。保force非pose因子、LLM只选已校准profile、非独立FT真值、unmatched消融/越envelope/25Hz时限与全费；B74及完整稿范围通过，实际POST以后到为准；未核代码/真实执行或复现。


- `SF-2026-ARXIV-2606-27079` — Daily2026-06-27补Jun26；sole readerB B25精确v1必要III–VI及主要对照/反侧，原2+2+2=6；标准后只安全外推和warning-exposure实际长期差额深入。保steps非秒/CC归一与q/g/w数值未闭、66-v-10/四completebaseline、hazardproxy/monitor非controller、全部费用，不采实机安全/上线或能力必然更安全，未核代码/复现。readerB实际owner/完整段一次通过后保存，实际POST仅按本日后到记录，不预DAY。

- `SF-2025-ARXIV-2511-11266` — Maxwell，Daily2025-11-18补Nov17；GraphPilot exact-v1 §3–5/T1–5必要，2+2+2=6，原P/联合日/current说明复用，仅GT关系输入-v部署撤除/四格可见性gap深入。保prompt非auxloss/ActorOnly非完整道路规则、fence非安全边界、SG00PT-vFT与撤图配置/违规反退、T4/5汇总未齐、三run无CI/选择人口及训练GT/全费；不采真实internalization/全配置安全/生产净速，未回填后版Bench2Drive/SimLingo/SpaceDrive。未核全部像素/相关工作、源码/实车或复现；完整PRE/原稿SAVE/fullselfread/sole实际POST以后到canonical真实层计，不预签。

- SF-2026-ARXIV-2606-26663 — Daily2026-06-27补Jun26；[exact-v1](https://arxiv.org/html/2606.26663v1)readerA batch2 II–IV/T1–3/必要B–D，原2+2+3=7。仅joint stream的query选择模态边及target-v-prev-denoise proxy交接；保间接信息路径、mask单独低于RGB、proxy/bias合拆、零成功与全费，不采总隔离/真实力/普适安全。未核代码/像素或复现；actualowner/完整段独核通过，实际POST以后到层为准。

- SF-2026-ARXIV-2606-26588 — Daily2026-06-27补Jun26；[ReStruct exact-v1](https://arxiv.org/html/2606.26588v1)readerB B7必要域/原2+2+2=6。仅product后accepted轨迹重新填action prior→已BC再冻结controller接口，保SeqPushT退化、SR/SRP、support/训练依赖、conditional/uniform假设、formal非physical和全费；未核全部附件/代码或复现。actualowner/完整段独核通过，实际POST以后到本日记录为准。

- SF-2026-ARXIV-2606-26443 — Daily2026-06-27补Jun26；[WatchAct exact-v1](https://arxiv.org/html/2606.26443v1)readerA batch1 §3–5/T3–6/必要A1–3，原2+2+3=7。仅视频history与symbolic/oracle-plan/pipeline三观测协议；保real-table与abstract planner归属冲突不采用、oracle非数学上界、10trial/300step/FPS/低层适配与全费。未核代码/像素或复现；实际owner/完整段独核通过，实际POST以后到本日记录为准。

- `SF-2025-ARXIV-2511-14148` — Cicero，Daily2025-11-20补Nov19BJT；[AsyncVLA exact-v1](https://arxiv.org/html/2511.14148v1) §3.1–3.3/Alg1–2/式1–7、§4.1–4.3/T1–4、A.1–3/B必要，2+2+2=6。仅同chunk SFM条件/局部重新置噪与联合mask训练差额深入。保相对MSE伪标非安全概率/GT-v-自产条件、mask预算与数据混杂、模拟/任务反退、KV/fullattention未闭及全训练/rater/两轮费用，不授exactcache/完整加速recipe/实时或物理安全；未核图像素/视频/代码或复现。PRE/SAVE/fullselfread/solePOST仅本日后到实际层。

- `SF-2025-ARXIV-2511-09516` — Daily2025-11-14补Nov13；exact-v1 III–IV-F/TI–IV，2+2+2=6，R14首次必要消费，阶段softprompt/邻域检索→双policy动作距离混合差额深入。保pi0先LoRA、6RTX6000Ada制备/4090真机、LIBERO三seed×50及真机20trials、21.6ms仅37.8示教检索/线性条件与全费，不采无训练/任意规模或动作安全；未核代码/视频/复现。PRE/root精确位/SAVE/fullselfread/sole实际POST仅后到真实canonical。

- `SF-2025-ARXIV-2511-09515` — Daily2025-11-14补Nov13；exact-v1§3–4/App6–9必要，2+2+2=6，pixel消费者的想象交互/真实behavior-alignment差额深入。保OXE/示教与128/1280真实策略轨迹、VideoMAE阈值/同奖组、32H100/每真任务30次与接触失败/全费，不采零真实数据/免hacking/物理安全，未核代码/复现。reader首次必要R10；PRE/SAVE/fullselfread/sole实际POST只本日canonical真实层。

- `SF-2025-ARXIV-2511-05007` — Daily2025-11-11补Nov10；[exact-v1](https://arxiv.org/html/2511.05007v1)sole R65首次必要由writer完整消费，2+2+2=6，仅condition路由/阶段绑定/共同denoiser与高层选择分责。保entropy/load非真语义、Topk口径/标注与选择偏差、任务反退/有限重组和全费；未核图像素/代码/视频/复现。完整PRE/SAVE/fullselfread/same solePOST只本日canonical，不预日级。

- `SF-2025-ARXIV-2511-05275` — Daily2025-11-11补Nov10；[exact-v1](https://arxiv.org/html/2511.05275v1)§3–6/A/B/C/D2/D4/E2必要域，2+2+2=6，仅共享/复制组件、token交互与single→bimanual适配分责。保flow方向/方差、输出-v-参数平均/visionfrozen冲突、顺序消融/任务反退/单臂遗忘与全费，不补精确recipe；未核图像素/代码/复现。全文PRE/SAVE/fullselfread/same solePOST只本日canonical，不预日级。

- `SF-2026-ARXIV-2611-05377` — Daily2026-11-05窗Nov04，[exact-v1](https://arxiv.org/html/2611.05377v1)，2+2+2=6；首次必要复用SOURCE_SLICE §05377，helper nov05_source_slice S11唯一采用/actualowner/完整PRE通过后窄SAVE。只采窄motion载荷与target初帧/prior的appearance分责，保zeroquery仍有motion、tokenratio非控制充分/速度、H&R视频评价与YAM openloop实际动作/局部progress非完整任务及全部费用。未核代码/复现，本人自读与sole actualPOST按后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-05249` — Daily2026-11-05窗Nov04，[exact-v1](https://arxiv.org/html/2611.05249v1)，3+1+2=6；首次必要复用SOURCE_SLICE §05249，helper nov05_source_slice S12唯一采用/actualowner/完整PRE及责任碰撞收窄通过后窄SAVE。只采action-token CE与expert反向四格控制、mask/CE分母/futureKV和stopgrad职责，保单seed/跨history预算不等、开放闭环排序及CE staged责任碰撞反侧、LingoJudge非通用VLM保留、仿真progress非物理SR及全费。未核代码/复现，本人自读与sole actualPOST按后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-05155` — Daily2026-11-05窗Nov04，[exact-v1](https://arxiv.org/html/2611.05155v1)，2+2+2=6；首次必要复用SOURCE_SLICE §05155，helper nov05_source_slice S13唯一采用/actualowner/完整PRE及RoboLab不同预训反侧收窄通过后窄SAVE。只采age/delay条件与错时训练、prefix continuity分责，保同步训练直接异步失效、mean时延/OSC频率非P95deadline、IPC未来、模拟具名扰动/实机finalprogress与RoboLab总体SR反侧及全费。未核代码/复现，本人自读与sole actualPOST按后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2606-25360` — Daily2026-06-26补Jun25；[exact-v1](https://arxiv.org/html/2606.25360v1)III–VI/Eq1–6/T1–4必要，R29已读IV-B/IV-D准入层复用，原2+1+2=5。仅mask Side-CNN intermediate residual与输入改图分责；保共同训练非冻结、gate无独立数表/梯度未证、DP缺language、random训练/测试人口联变、任务反退/动态滞后及全费，不授inevitably/guaranteed、所有gate坏/DR无效或fresh300Hz。未核代码/像素/影片或复现；root R78原稿PRE后真实SAVE并完整新增/直接两肩/本人注自读，待指定唯一非writer actualPOST，不预I/DAY。

- `SF-2026-ARXIV-2606-26006` — Daily2026-06-26补Jun25；FORCE [exact-v1](https://arxiv.org/html/2606.26006v1) §3–4/Tables1–3/结论/Impact、AppA/B.1/B.3/Table4实际必要，2+1+2=5。仅warm-up数据资格与buffered-action/候选双门蒸馏；保Eq11归一、Proposition1 empirical目标与真实return分责、margin/MLP-ResNet与VLA接口未闭、Table3共同移除/Table1文表冲突、实机人判与evaluation试次未披露及全部费用。不采asymptotic最优、全support校准或无人监督安全；未核代码或复现。root R57完整PRE通过，jun26_source_b仅按窄授权保存并完整自读；实际POST待root，不预整日完成。

- `SF-2026-ARXIV-2606-25985` — Daily2026-06-26补Jun25；Action ControlNet [exact-v1](https://arxiv.org/html/2606.25985v1) III–VI/Eqs1–17/TablesI–III/V-F实际必要，2+1+2=5。仅executed-suffix→late-action-head residual，保Eq16非显式额外boundary loss、trainable pooling/约20%、backbone混杂/反退、动作二阶差非物理jerk、RTX4080SUPER有限delay与实机20次试验及全部费用；不授观测已刷新、全语义保持或安全。未核代码或复现；root R57完整PRE通过，jun26_source_b仅按窄授权保存并完整自读；实际POST待root，不预整日完成。

- `SF-2026-ARXIV-2606-25800` — Daily2026-06-26补Jun25；ROAD-VLA [exact-v1](https://arxiv.org/html/2606.25800v1) §3–5/Tables1–2、AppA.1–2/B/C.2/D.1–5/F实际必要，2+1+2=5。仅advantage→action-token teacher接口，保重中心化符号、逐token非joint、new-policy occupancy校准条件与停止梯度未闭、sim/反侧与全部费用；D.5单H10080G/850k环境steps的40.8h对25.4h约1.6x，尚须另计reference PPO critic制备，不授净降本。未核代码或复现；root实际owner与完整稿PRE通过后，jun26_source_b仅按窄授权保存并自读，实际POST待root，不预整日完成。

- `SF-2026-ARXIV-2611-01390` — Daily2026-11-04窗Nov03，2+2+2=6；[Same Path, Less Time exact-v1](https://arxiv.org/html/2611.01390v1#S4)由root R298唯一首次必要实读§3–4/Alg1、§5.1/5.3–5.5、§6与A.1条件，本人仅消费完整Source与PRE，不第二Methods。仅wallclock与已消费plan进度分开、变速区间increments守恒；保prefix/线性执行器与chunk覆盖条件、gripper时序、deterministic非条件均值、命令路径非pose/contact安全、动态Object反退与async差CI跨零。全部模拟/injected latency而非真实deadline，选rate、原policy、推理/控制与失败reset全费；root未全proof/附表/代码或复现，本人不冒已读。root实际owner/完整原稿PRE后，nov04_admission_calibration仅授权单段+唯一marker/本人注真实SAVE；完整新增、直接两肩与本人注已自读，实际POST待root，不预I或DAY。

- `SF-2026-ARXIV-2611-01713` — nov04_admission_calibration，Daily2026-11-04窗Nov03，2+1+2=5。本人首次必要exact-v1 §I/II-B/III式1–10与§IV/T1–2/Conclusion，slice20-01713原件；只VLA chunk阻塞预判、soft entry/exit/rejoin与重入后撤引导的任务恢复接口，非成熟CBF/QP本身新。保同π0.5权重对照、Goal/Long部分退步与额外steps，hardQP不等现实安全证书；动力学/几何/离散/整机与solver可行性、完整参数/fallback未闭，hardware/precision/全latency ND，全部路线/QP/执行费用保。未读图资产/代码或复现，不采never-compromises-safety。root具体PRE采纳后按授权单段及本人注实际SAVE；完整新增/两肩/本人注自读，实际POST待root，不预I/DAY。

- `SF-2025-ARXIV-2511-02304` — Curie，Daily2025-11-06补Nov05；必要43/sole R139受影响v1必要5/Ch26真实gap，旧Dalton§15未变域复用，exact-v1 §2–5/Eq1–7/T1/A/B4–5/T2。只取显式taskprogress与冻结taskencoder/控制分责，保全局观察/已知label/有限DFA、2vs4反侧、numenv64→32与五policyseed/全费；不授有限γ同最优、任意图injective/最优assignment或实机安全。未核全证明/采样算法、像素/源码/训练复现；完整PRE/实际SAVE/fullselfread/sole POST以后到本日canonical真实层。

- `SF-2025-ARXIV-2511-02239` — Curie，Daily2025-11-06补Nov05；sole R127首次必要5/Ch26真实gap实际采用，exact-v1 §1/III–V/Eq1–5/Alg1/TI–V。只取同源动作回译→语言一致过滤与低分处扩样人口，保二维动作/无新执行观察、共享grounding误差、阈值与N未闭、语言/真实成功分母和全费；不采通用56.46%、无人标零成本或控制安全。未核图像素/演示、代码或机器人复现；完整PRE/实际SAVE/fullselfread/sole POST仅本日canonical后到真实层。

- `SF-2026-ARXIV-2611-02101` — Daily2026-11-04窗Nov03，3+2+2=7。root R92首次必要exact-v1§2–5/B/C/D直接反侧/E/G由作者消费，不重复Methods；R95实际owner/拟段窄授。只同pair scene×compute安全交互，保20×200/两层不确定性/多重比较、simtime迟到而非硬件争用、H1/H3未支持及全部标定/失败/真实回归费。不造riskcontroller或普遍安全因果，不采科学应用。未复现，已SAVE，完整新增/两侧/本人note自读后交唯一root actualPOST，不预DAY。


- `SF-2026-ARXIV-2610-41028` — Daily2026-11-03，2+1+2=5；exact-v1必要Source/R102 actualgap已独核，仅contactsurface/relativefingertrajectory与hand-specific consumer，两段+本人note；保直接反侧/全费。root原精确双锚SAVE，完整自读后送唯一actualPOST，未核代码/复现。

- `SF-2026-ARXIV-2610-41009` — Daily2026-11-03，2+2+2=6；exact-v1必要Source/R102 actualgap已独核，仅pastproprio调depth residualEMA非跨step动作平滑，严格一段+本人note；保直接反侧/全费。root原精确双锚SAVE，完整自读后送唯一actualPOST，未核代码/复现。


- `SF-2026-ARXIV-2610-41334` — Daily2026-11-03，2+2+2=6；exact-v1必要Source/R99最小actualgap已独核，原NC撤回；仅real−pred同变换整planner-native history/预测handoff身份，严格一段+本人note，不搬完整SE3/44d recipe。root新精确窄位SAVE，完整自读后送唯一actualPOST，保反侧/全费，未核代码/复现。


- `SF-2026-ARXIV-2610-41275` — Daily2026-11-03，3+2+3=8；exact-v1必要Source/R96 actualowner已独核，仅同policy执行noise-floor/null与sensor/label/fire分验，严格一段+本人note，保反侧/全费。root原双锚SAVE，完整自读后送唯一actualPOST，未核代码/复现。


- `SF-2026-ARXIV-2610-41609` — Daily2026-11-03，3+2+3=8；exact-v1必要Source/R95 actualowner已独核，仅同state/instruction干预四行为分母，严格一段+本人note，保反侧/全费。root原双锚SAVE，完整自读后送唯一actualPOST，未核代码/复现。

- `SF-2026-ARXIV-2610-41354` — Daily2026-11-03，2+2+2=6；exact-v1必要Source/R95 actualowner已独核，仅单次计划/反馈inverse消费者、bodygroup noise与独立projection，两段+本人note，保反侧/全费。root原双锚SAVE，完整自读后送唯一actualPOST，未核代码/复现。


- `SF-2026-ARXIV-2610-41663` — Daily2026-11-03，2+2+2=6；exact-v1必要Source/R92 actualowner已独核，仅factorized residual bank的field兼容提议→独立闭环merge资格，两段+本人note；不授参数平均等价或持续无遗忘。root原双锚SAVE，完整自读后送唯一actualPOST，未核代码/复现。

- `SF-2026-ARXIV-2610-41654` — Daily2026-11-03，2+2+3=7；exact-v1必要Source/R92 actualowner已独核，仅action cotangent→robust target→独立多步拟合，两段+本人note；target界非policy硬trustregion，保接触近似/预算反侧。root原双锚SAVE，完整自读后送唯一actualPOST，未核代码/复现。

- `SF-2025-ARXIV-2510-27420` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27420v1) III/IV、V-B–D、VI关键表与VII限制实际读，R98全部必要/直接反侧复用，2+1+3=6，FK-joint irrep/Dg+2queries→twist/jointflow消费者差额深入。保五已知本体固定learned资产、新本体/URDF/masking/partialcloud未做、soft约束非collision、Allegro/Orbit反退与全费，不授真实闭环/通用本体或净SLO。未核图像素/代码/仿真/机器人复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。


- `SF-2026-ARXIV-2610-42053` — Daily2026-11-03，2+2+3=7；必要exact-v1 Source与R90 actualowner独核；仅nativeRun返回边界/共余预算/终局Score，严格1段，gate非oracle；保直接反侧与全部费用。root原双锚/段数+本人note SAVE，完整自读/唯一actualPOST以后到事实；未核代码/复现。

- `SF-2026-ARXIV-2610-41877` — Daily2026-11-03，2+2+2=6；必要exact-v1 Source与R90 actualowner独核；仅currentheading下committail重锚/cleanprefix/suffix训练，严格1段/不授全体物理约束；保直接反侧与全部费用。root原双锚/段数+本人note SAVE，完整自读/唯一actualPOST以后到事实；未核代码/复现。

- `SF-2025-ARXIV-2511-02776` — Curie，Daily2025-11-06补Nov05；exact-v1 §3–4/Eq1–13/T2–5、6.2/T6–8、6.3/T9与6.5必要，2+2+2=6，仅pairedmotion对齐参照/human-only监督权限及离线target→当前policy分责深入。保q/硬VQ接口未闭不补recipe、L1/MSE/flow与concat原记号差异、oob非taskunseen/有目标本体示教、任务反退/数据量口径及完整预训费用；5Hzchunk/200action/s不授真实反馈频率/安全。未核全task/图像素/视频/源码或复现；完整PRE/实际SAVE/完整自读/solePOST依本日canonical后到真实层。

- `SF-2026-ARXIV-2611-03268` — Daily2026-11-04窗Nov03，2+2+2=6；[exact-v1](https://arxiv.org/html/2611.03268v1) §III–V/C–E/TIII–VI首次必要由root R40实际读，作者消费该层并另作actualowner，R46窄授后真实SAVE。采用generatedgoal→taskpredicate/physics→有限world候选选择接口，保q>0top5非全27/非概率、geometric-only与initial例外、共VLM共错/contact拓扑、planning≠execution、不同消融人口/整流程对照及全费。未核代码/真机复现或安全认证；实际POST见本日REVIEW，不预DAY。

- `SF-2026-ARXIV-2611-03622` — Daily2026-11-04窗Nov03；[exact-v1](https://arxiv.org/html/2611.03622v1) III–VI/XII–XIV/TableI/VI必要，2+1+2=5。仅entity-grounded描述→独立context自生criterion评估接口；保非完全blind/criterion非gold、futureoffline/非Markov、decouple反退与TableI数值差、共享视频/多attempt/人口和全费，不采confirmationbias唯一因果或在线因果sensor。未核代码/实机复现；root R24必要/actualowner窄授后真实SAVE，实际POST见本日REVIEW，不预DAY。

- `SF-2025-ARXIV-2510-27114` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27114v1) III–V/Alg1/Eq4–6/T1–2及直接消融/OOD深入，2+2+3=7。仅两个条件flow/terminal外推在生成时交换预测，保首次求值顺序未闭、truefuture-v-generated条件、expert/random人口、MSE/PSNR反退和实测latency缺层及全费，不采exact joint/普遍纠错/OOD或实时控制。未核实机/像素/源码或复现；完整PRE/SAVE/全自读/solePOST只本日canonical真实后到，不预签。

- `SF-2026-ARXIV-2610-40002` — Daily2026-10-31/Oct30，2+2+2=6；root R44实际读exact-v1采用核心/评价/关键反侧，当窗v1/currentnotice/公开组核；作者复用有效必要，完整actualowner与双侧亲读，只所报缺口深入。正文保信息权限/人口、全部成本与旧分支，不授普遍质量/安全/SLO，未核代码/复现。root精确窄授后真实SAVE，作者完整新增/直接双侧/本人note自读后交一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-40401` — Daily2026-10-31/Oct30，2+2+2=6；root R44实际读exact-v1 §3–5支持/直接反侧、uniquev1/currentnotice/Fri30核，作者复用必要。仅learned latentfunction/query-time与两stage消费差额深入，clock/gripper/有限频率与jerk/能耗人口/全费近正文；不授任意frequency或实机安全，未核实现/复现。依root窄授SAVE，完整新增/直接双侧/本人note自读后一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-24108`，Daily2025-10-30补Oct29，2+1+2=5具体gap/安全反侧深入；exact-v1 §2/3.2–3.4/T4–5必要。仅固定词库全动作规则reward→全pi梯度与scoringheads分责，保Eq6概率印式/prevargmax actiondependent b/std0与stopgrad未闭、不授完整闭环无偏PG；16384/nuPlan Kmeans/预训和人类sensor非无人类来源。T4 7.5/23.4为pp、humanIL更高、T5 real-v-sim反向/privatepublic分母和全费保。未核源码/图/实车复现，不采绝对安全/任意动作或通用PG定理，完整PRE/SAVE/自读/唯一POST据实际后到层。

- `SF-2025-ARXIV-2510-27545` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27545v1) §3.6–3.8/Algorithms1–2、§4–6/Tables1–4及直接反侧，2+2+3=7，唯一MULTIMODAL-EMBODIED-VLA。只迭代动作MSE训练energy与gradient/max-step停止分支；保局部停止非校准安全、Fig5文字冲突、DP配置与EBT稳定/多峰采样反侧，训练/采样/闭环全费，不采50倍端到端/普遍retry或物理推理。未核代码/像素/实机或复现；PRE/实际SAVE/完整自读/唯一reader磁盘POST只据本日canonical真实后到，不预签。

- `SF-2026-ARXIV-2610-37865` — Daily2026-10-31/Oct30，原2+2+2=6；root实际读exact-v1 §3–6、关键对照/直接反侧及唯一v1/notice/Fri30组，本作者复用其必要域，不冒称同附件亲读。仅inverse visual-to-state auxiliary经验生产/critic消费路径，模拟视觉RL不等VLA或语言foundation已验；EMA反退/nominal偏差/不同arch与全费近正文，未核实现/复现。作者按root双锚窄授真实保存并自读完整直接双侧与本人注，待一次实际POST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-37917` — `oct31_daily_author`，Daily2026-10-31窗Oct30；精确v1§2–4/Table1–2必要经root独核，仅吸收同episode模拟snapshot与policy stage belief成对恢复的实际差额。100任务/4实例、两独立baseline均值与task-cluster bootstrap；未提高success-per-sim-step，null denoise结果非等价证明，未核实现/复现或物理安全。Chunk/denoise既有主张沿原段保留不重复插入；本段真实SAVE与完整直接两侧自读后送root一次实际POST，未预日级完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-24161`，Daily2025-10-30补Oct29，2+2+2=6；exact-v1 §3–5/AppB/C必要R141；限已SFT骨干冻结-v-可训固定Perceiver条件-v-共享DiT/专属本体接口，保future仅target/stopgradient非跨step恒定、tau/recipe未闭、全模拟seenarm/QA反侧与完整费用。阶段II fp32/200k步等不补卡数/闭环SLO，未核全图像素/视频/代码/复现，不授真机/无损保持/全胜；完整PRE/SAVE/自读/唯一POST据实际后到层。

- `SF-2025-ARXIV-2510-23763`，Daily2025-10-30补Oct29，2+2+2=6安全深入；exact-v1必要R91及AppC2确认/ACT，限多模态意图proposal/确认执行分责，保无独立runtime许可证明、合成141162/OXE与声线人口、长任务/推理计时及15360A100h预训练全费；不采完整拒绝撤销防御/意图gold/真实部署安全，未核代码/复现。完整PRE/实际SAVE/自读/唯一POST只本日后到层。

- `SF-2026-ARXIV-2610-36823` — Daily2026-10-29/Oct28，2+2+2=6，R87必要复用/作者§2.1–2.3/3采用与SUAVE actualowner核；RO Oct28 new464/uniquev1/CoRLAccepted无具名早稿或notice。仅共享patchmap/三模式支持与ZTS-vpred单步；保jointonly删video失败、conditionalmean/多峰限制、视频迁移非唯一jitter成因与全费。未核实现/复现；root授04009后两段/note，SAVE+selfread，actualPOST待独立reader。 后到行政同步：root R100实际POST已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。
- `SF-2026-ARXIV-2610-37215` — Daily2026-10-29/Oct28，2+2+2=6，R86必要复用/作者§3/4采用与17573实际owner核；RO Oct28 new447/uniquev1/20pComments无notice。仅kinematicgraph定位/后继reference/posegate，保base仍visual、noise采初态需真实运动、主C1不同recipe与RoboTwin额外干预/全费，不授projection/safety。未核实现/复现；root授17573后两段/note，SAVE+selfread，actualPOST待独立reader。 后到行政同步：root R100实际POST已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2026-ARXIV-2610-37666` — Daily2026-10-29/Oct28，2+2+2=6，具体CoD后果监督gap深入；R78必要复用/作者§3.2–3.3采用与UniT actualowner核。RO Oct28 new423/uniquev1与ProjectComments无notice。仅motionSFT→固定futureproxy RL/replay与表示消费者，保actionless仅后段、部署无CoD、单seed/累加消融/全费。未核实现/复现；root授19734后两段/note，SAVE+selfread，actualPOST待独立reader。 后到行政同步：root R99实际POST已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。
- `SF-2026-ARXIV-2610-37381` — Daily2026-10-29/Oct28，2+2+2=6，R80必要复用/作者§3/4.1–4.2采用与ELAN owner核。RO Oct28 new441，v1Oct27/currentv2Oct29无具名notice，只采v1不逐字diff。仅midlayerdetach与末层action梯度/WM预训→direct保留，保伪标/特征消融非动作因果/flowCI跨0、ECoT另条件与全费。不授全VLM冻结/语言保真；未核实现/复现。root授30484后两段/note，SAVE+selfread，actualPOST待独立reader。 后到行政同步：root R99实际POST已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。
- `SF-2026-ARXIV-2610-37518` — Daily2026-10-29/Oct28，2+2+2=6，R79必要复用/作者§3.1–3.5采用与MoPA实际owner核。RO Oct28 new434/uniquev1/10pComments无notice。仅校准三plane/To窗口内visibility更新、robotquery交换与动作流分责，非跨decision持久state；保编码/ray费、无factorial/有限simreal与本体支持。未核实现/复现；root授12081:end后两段/note，SAVE+selfread，actualPOST待独立reader。 后到行政同步：root R99实际POST已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。
- `SF-2026-ARXIV-2610-37378` — Daily2026-10-29/Oct28，2+2+2=6安全深入，R82必要复用/作者III采用域与ProSh/safety实际owner核。RO Oct28 new442/uniquev1/12pComments无notice。仅motionreference时空松绑/响应执行，保softreward非shield、GT/AprilTag感知/真实20–40%碰撞与COLL/SUCC双目标/全费。未核实现/复现；root授15720后两段/note，SAVE+selfread，actualPOST待独立reader。 后到行政同步：root R99实际POST已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2026-ARXIV-2610-37219` — Daily2026-10-29/Oct28；3+2+2=7设计反证深入。作者§3–4/B/C关键反侧/D1/D7–8必要/root R90独核；CV Oct28 new922/uniquev1与当前无notice核过。具体anchor/target选择与固定policy目标替换差额，保34593原证据，不重复通用训练/部署原则。保baseline已无部署futuregen、random非iid/剩余pretrain、部分反退/有限selected统计与cachedteacher全费；未核实现或复现。root授34593后两段/note，真实SAVE/完整自读后actualPOST待独立reader。 后到行政同步：root R93实际POST已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2025-ARXIV-2510-25889` — Daily2025-11-01补Oct31；pi_RL exact-v1 §3–5必要方法/消融与§7，2+2+2=6，flow-to-environment训练接口差额深入。只采learned-noise path/两层denoise-environment及one-SDE wrapper的经验训练接口；time/score约定与依赖policy参数的ODE wrapper未闭，不采action-law等价、无偏PPO梯度、path=action marginal或真实安全。保train随机/eval确定、噪声/步数/chunk非单调、VLM冻结/输入与SFT人口差额、语义OOD/仅模拟及全部费用。未核图像素/代码/复现，必要/PRE/SAVE/POST只按本日唯一reader实际记录。

- `SF-2026-ARXIV-2606-25215` — Daily2026-06-26补Jun25；[exact-v1](https://arxiv.org/html/2606.25215v1)§3.2–3.3/4.2/Table3/4.3/C.1/E，2+1+2=5；仅已执行chunk aligned consequence与past-only消费分责；保fixed-K非fixed-tokens、主对照步数/batch差异、first reactive、延迟/接触、history shortcut、训练内存上限与全费，不采显式z/全本体/控制deadline。root R4必要Source/实际owner/修正逐字PRE通过后窄位真实保存，R5唯一非writer实际写后复核通过；未核代码/复现。

- `SF-2026-ARXIV-2606-23617`：Daily2026-06-24补Jun23；同日R28必要Source、R40实际owner/逐字PRE通过，2+1+2=5。仅policy困难state→sim reset恢复数据与旧新支持分验，保非真机online、uncertainty误报漏报、normalization混杂与示教数非全费；未核代码或复现。实际SAVE及完整邻接自读后交sole actualPOST，不授DAY。

- `SF-2026-ARXIV-2606-22540` — Daily2026-06-24补Jun23；PolicyTrim exact-v1 §3.1–3.7/C.6/C.7/D必要，2+2+2=6；仅可靠chunk尾部与physical-step目标分责，保逐成功轨迹门控、固定H/重预训、调用数非墙钟、碰撞反侧与全部费用。未核代码/复现；root R10必要Source/PRE通过，实际SAVE/POST按本日canonical后到层，不授日级完成。

- `SF-2026-ARXIV-2606-20092` — Jun20补Jun19；v1 §3–7/T1–3、A/B.1/B.3/C.2必要见A118，原2+1+2=5原同ID写入机制补全受影响深入。保实际观察后写raw帧、离线teacher标签/NMS非因果utility、FIFO/容量/对照混杂、chunk均值非deadline与全费；未核代码/像素/复现，PRE/SAVE/POST以后到。

- `SF-2026-ARXIV-2606-20562` — Jun20补Jun19，原6分，exact-v1 §3–5/A.1–2必要与旧采用纠偏深入。只保完整anchor/recent/逐framegist驱逐分责，O(NM)非常数、15倍非全HBM、无anchor反侧及单层/真机频率分账，保全部费用。未核实现/复现，不采已实现controller遗忘/漂移reset或安全，SAVE/POST待后到。

- `SF-2026-ARXIV-2606-19980` — Jun20补Jun19；v1 §2.1–2.2/3–4、A.1–2/B.1–3必要见独核§144，原2+3+2=7。仅人核冻结物理实验API→policy搜索边界，保heldout开发反馈、reset非完备、sandbox非已核权限、重试/连续达标及多站利用率/token反侧；未核代码/像素/复现，PRE/SAVE/POST以后到为准。

- `SF-2026-ARXIV-2606-19998` — Jun20补Jun19；v1 §3–5/式1–5/T1–3、A/B/C.1必要见独核§144，原2+1+2=5，实际监测支持/旧trace差额深入。仅source-supervised信息统计跨域报警，保VAE/MI估计、α点wise非轨迹保证、TNR反侧及未知horizon；§5.4恢复future，未核代码/复现，PRE/SAVE/POST以后到为准。

- `SF-2026-ARXIV-2606-19784` — Jun20补Jun19，exact-v1 §3–5/B/C1/C2/C5/C6/E唯一必要见A91，2+1+2=5；只不变语义条件与保变换通道动作消费者分责。C8近邻不授grouphomomorphism，Cor11无条件Rademacher按|G|缩/八倍样本界不采（不变常函数类反例），不否定受限架构/实验。保FullSpatial低actor-only、fewdemo切片、CALVIN ABCD→D非未见D、仅actor从头训与194ms/64ms多路费；未核代码/复现；root§137完整PRE通过，实际写后另核。

- `SF-2026-ARXIV-2606-19774` — Jun20补Jun19，exact-v1 §3–5/7、B/D/F唯一必要见A90，2+2+2=6，仅prefix数值反演+原suffixnoise的异步chunk拼接分支。保H/s/d与覆盖延迟条件、3Nforward、非精确条件law、GR00T与π0相反时延、towel连续score/ATR成功人口；controller20Hz/4070不当远端GPU身份，真实six tasks/20trial与simulation不同。全部传输/三pass与闭环回归费，未核代码/复现/安全；root§137完整PRE通过，实际写后另核。

- `SF-2026-ARXIV-2606-19752`，Jun20补Jun19；消费sole§95唯一exact-v1必要，2+1+2=5，actualCh26 BC/双actor/RM-RL完整前链与normalizingflow/增广policy后肩、Ch32 ratio交接已读，仅config时间target/replay重标-v-freshPPO资格差额深入。保v1 15tasks/statePPO、三seed/速度与success分母、genericSIL反侧/目标收紧局限与全费ND；不授最快/无偏/物理安全，未核实现/复现，PRE/SAVE/selfread/actualPOST仅本日实际层。

- `SF-2026-ARXIV-2606-19656`，Jun20补Jun19；writer首次exact-v1§3–4/AppA/D/F/G必要，2+2+2=6，actualCh26 onlineRL/critic/BC与IG-RFT/噪声头适配完整前链、Q-Flow后肩已读，仅collector候选支持/初始prior/fleet相对尺度差额深入。保frozenbase-v-noisehead、test关闭、stdproxy非risk/argmax尺度非jointassignment、三seed/饱和/每step浪费及全费ND；未核实现/实机/复现，PRE/SAVE/selfread/actualPOST仅本日实际层。

本人注：`SF-2025-ARXIV-2510-18337` — Locke，Daily2025-10-23补Oct22；exact-v1 §3.1–3.3/4.1–4.3采用相关段必要，2+1+2=5，冻结generalist/运动expert与单次hidden动作条件差额深入。保14B主配/1B时延不混、训练预算/非唯一mask因果、运动token非物理truth和双主干/动作/controller全费；未核实现/复现，不授原语言全保或安全。PRE/SAVE/全自读/sole actualPOST仅本日实际层。

本人注：`SF-2025-ARXIV-2510-18085` — Locke，Daily2025-10-23补Oct22；exact-v1 III–VIII必要，2+2+2=6。R24实际既有顺序模仿段复核后，只补周期轮换/各自buffer与固定伙伴阶段的采集差额，非首次单人示范/伙伴人口原则。保VMAS10seed、三HeRo+/中心ArUco与mock LiDAR、五实机初态/3s介入及navigation p=.0773，人工负担/收敛未证、全部示范重训/标定费；不授感知分散/安全，未核实现/复现。整体PRE/SAVE/全自读/sole actualPOST仅本日实际层。

- `SF-2025-ARXIV-2510-15720` — Daily2025-10-21补Oct20；Lorentz首次exact-v1§3.2 Theorem5/8、§4 Theorem1/Remark1与§5.1/5.2，writer核Theorem5，2+1+2=5，期望风险预算/critic sup误差接口深入。保初始budget、2Delta/(1-gamma)条件与正文slack口径差异，不抄完整recipe；三seed/SafetyGym有reward反退与cost波动越线，非每轨迹硬安全。未核实现/复现，shield端到端硬件成本Not Disclosed。

- `SF-2025-ARXIV-2510-15189` — Daily2025-10-21补Oct20；Lorentz首次exact-v1 III-B/C、IV-A/B/C，writer核III-C1/2，2+1+2=5，同scene实测reward动作→重放标签差额深入。限XARM6/D435/RTX4060与cell-plate任务，200历史样本、每轮采集2–3分钟/约7h训练均收费；不采未核53%宣传、任意6DoF迁移或安全保证，未核实现/复现。

- `SF-2026-ARXIV-2606-17385` — Daily06-18补Jun17，2+2+2=6，消费root§45首次必要17385完整3–5/7/A2–3相关state；仅跨模块metric/阶段pose→本体root候选/IK消费者。保上游127K h非processed106clip、每frameIK非任务成功、近静态/粗grasp/无触觉滑动保证、换本体重训与全费；未第二Methods/代码/复现，不采任意视频可执行/净吞吐或安全。root唯一REVIEW§56完整PRE通过，批准稿实际保存，作者完整自读；solePOST只后到真实记录，不预签。


- `SF-2025-ARXIV-2510-12693` — Herschel，Daily2025-10-16补Oct15；消费Cicero R39 exact-v1 §3/4/5/A1/D2/E5首次必要，2+2+2=6，仅三类prior预学习/在线RL与summary/turn-token信用差额。保simtruth/GPT4otrace非真实reasoning、一步summary非充分态、tokenPPO非response单ratio、Qwen2.5VL3BBF16/8192、EPL2节点与RL2H20012h/50×30对48×15配置、分阶段冻结与全费，不授真机安全。未第二Methods/代码/复现；PRE/SAVE/selfread/solePOST只canonical实际层。

- `SF-2026-ARXIV-2606-17408` — Daily06-18补Jun17，2+1+2=5，消费root唯一首次必要§49 exact-v1§3–5/7；仅state-only sourceprior与另读vision消费者分工。保每步共享mean/diag独立噪声、mean直行0%非prior质量、matchedNoPrior/不同bridge源、三task单seed消融/局部task反退与全费；不采概率校准/通用VLA/净墙钟或安全，未第二Methods/代码/复现。root唯一REVIEW§54完整PRE通过，本批准稿实际保存，作者完整自读；solePOST仅后到真实记录，不预签。

- `SF-2025-ARXIV-2510-13054` — Banach，Daily2025-10-17补Oct16；Hegel R15 exact-v1 S3–5唯一必要复用，2+1+2=5，仅原词表字符动作/训练mask到量化-parser消费差额深入。保fullfinetune非原知识保持、250/1000/4000非单调、LIBERO40×50/8A10032h/64epoch/B192与预训人口、真实四任务100demo/5090约4Hz且无ensemble及全费；未核实现/复现，不授物理安全或通用零改动，完整PRE/SAVE/自读/solePOST据canonical。

- `SF-2025-ARXIV-2510-13237` — Banach，Daily2025-10-17补Oct16；Hegel R20 exact-v1 §3–6/式2–5/Alg1/T2–3唯一必要复用，2+2+2=6，仅encoder原clean参照/clean-patched双恢复与动作验收差额深入。保白盒/语言embedding权限、50×50对224×224/50Ksteps/B16/alpha.8/1000reset、LIBERO40×50/三seed、两camera数字覆盖非物理投影、clean约退1.6点/Long FR91.2%及全费；硬件/precision本必要域未披，未核实现/实物或复现，不授安全认证/净速，完整PRE/SAVE/自读/solePOST据canonical。

- `SF-2026-ARXIV-2606-17256` — Daily06-18补Jun17，2+1+2=5，消费root唯一首次必要§42；仅未来handpose对比proxy→部署视觉patch/另训policy交接。保false negatives/手型偏置、encoder混杂、两regression实现非全域、D3 partialcredit非二元全成功、预训128H100和每task32H100费用；不采唯一因果/任意本体/安全SLO，未第二Methods/代码/复现。root唯一REVIEW§50完整PRE通过，本批准稿实际保存，作者完整自读；solePOST只后到真实记录，不预签。

- `SF-2026-ARXIV-2606-18180` — Daily06-18补Jun17，2+1+2=5，作者首次必要完整v1§3–4；仅action-preserving剪辑和localtime/prior消费边界。保overlong/gaps、state/effect/input非同物、viewdelta非mousecounts、无训练消融/标注错误率/迁移与VLM配置未披及全费；未核像素/代码/数据或复现。root唯一REVIEW§46整体PRE通过，按批准稿实际保存，作者完整自读；实际POST只据后到唯一非writer记录，不预签。

- `SF-2026-ARXIV-2606-17463` — Daily06-18补Jun17，2+1+2=5，root唯一首次必要§26完整消费。v1WeaveLA/currentLoopVLA分清；仅event-write/actionread与rawconsumer/normalizedaux、oracle/deploytrigger分责。保rawnorm46→38非0/非唯一因果、六任务23.3≠16任务17.0、StopCube非oracle退至off、A8无完整阈值及全费；未核代码/复现。作者actualowner/完整稿，root独核/PRE通过后作者窄SAVE，实际写后见本日canonical后到层、不由本注预签。

- `SF-2026-ARXIV-2606-17294` — Daily06-18补Jun17，2+1+2=5；exact-v1§3–8/9.1/9.2.1/T1–3必要，normalizedmotionreference与部署尺度接口深入。保联合encoder/目标/频率变化、w/oAH离线一致性略好、1Hz/部分低速失败、本体/视觉歧义及完整训练/控制费用；不采RGB绝对尺度可辨、任意实时或物理安全。作者必要/actualowner完整稿经root独核/PRE通过后窄SAVE，真实写后仅本日canonical后到层，不由本注预签；未核代码/复现。

- `SF-2026-ARXIV-2606-17200` — Daily2026-06-18补Jun17，2+2+2=6；exact-v1§3–5/7/A1.5，仅camera/body/physicaltime/pseudolabelquality分责；保归一权重非绝对ceiling、组件/data混杂、小trial/longhorizon及全费。旧Jun16 daily-books-trace仅标签保留，不冒实际body或已审重复；本次实质补齐。root必要Source/actualowner/整体PRE通过，作者真实SAVE/selfread，未核实现/复现，actualPOST见本日REVIEW后到层。

本人注：`SF-2025-ARXIV-2510-14830` — Schrodinger，Daily2025-10-18补Oct17；exact-v1 §3/Eq12–22及§6/8必要，3+2+2=7。仅完整policy的OPE晋级与真实控制权限分责；保learnedcritic/transition估计、v1的400DDIM/500CM分母/重置与全费，不反投current1000trial或授安全单调。未核全附录/代码/视频或复现；实际PRE/SAVE/自读/solePOST见本日canonical。

本人注：`SF-2025-ARXIV-2510-14836` — Schrodinger采用；Galileo首次必要R6，exact-v1 §3–4，2+2+2=6，仅伪深度量化目标/联合loss/路由差额。保relative-depth非truth、VQVAE条件、Spoon/Block反退与实机4×10trials/全费；不授任意几何因果/安全，未核实现/复现，实际层见本日canonical。

本人注：`SF-2025-ARXIV-2510-14902` — Schrodinger采用；Galileo首次必要R6，exact-v1 III/IV及计算效率，2+2+2=6，仅web概念→ID词汇/mask→VLA消费差额。保500检测图/额外微调、首认知/cache与10.035s模块开销、Object退步/定制外观OOD及全费，不授零训练/真实控制安全；未核实现/复现，实际层见本日canonical。

本人注：`SF-2025-ARXIV-2510-14467` — Schrodinger采用；Galileo首次必要R6，exact-v1 III–V必要，2+2+2=6，仅伪clean条件恢复/双坏discard差额。保majority/独立污染设定、rare动作与uniform反侧、50%阈值非定理、100episodes×5seed/全费；不采所有示范可救回，未核实现/复现，实际层见本日canonical。

本人注：`SF-2025-ARXIV-2510-14828` — Schrodinger采用；Galileo首次必要R6，exact-v1 §3–4，2+2+2=6，仅离散plan序列reward的语义/物理权限差额。保LCS不罚所有危险插入、format非可执行、强关联Base/near-domain Aug与不同shot/API基线和全费；不授通用RL/实机安全，未核实现/复现，实际层见本日canonical。

- `SF-2026-ARXIV-2606-16917` — Daily2026-06-17补Jun16；exact-v1 §3–5/Eq1–7/T1、A1–2/B1–2/C1–4有限必要，原2+2+2=6，仅camera3Dmotion/action互换target与motiononly tasklatent适配差额深入。保label可用/compatiblehead/标定、两套adaLN仍调given/sharedattention、contrastive非纯intent、pseudoGT与20trial人口/失败内分母、15Hz非完整deadline与全费，不授精确joint/跨本体零数据或物理安全；未核全定性/语言goal/scale/图像素/实现或复现。root§134有限必要/actualowner/完整三件PRE通过，按窄授真实保存，完整自读后root§135 sole实际POST通过，窄位释放；仅行政同步不重POST，未DAY。

- `SF-2026-ARXIV-2610-32966` — finish3，Daily2026-10-27补Oct26；N27 exact-v1 §3/4/T1–2、B1/B3–7/C1/E必要，原2+2+2=6。仅video→本体reference与双tracker反馈/偏好资格，保特权非部署、训练retarget/过滤、模仿/跟踪分验、指标/配比/层数反侧、ARqueue与冷启/非tailSLO及全费。4H100训练与RTX5090部署，precision/训练seed/完整墙钟未披；未核像素/代码/复现，不授接触/任意tracker或安全，PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2610-32776` — finish3，Daily2026-10-27补Oct26；N26 exact-v1 §3/4关键/A1–3/B1–2/C共享分段必要，原2+1+2=5。仅fixedbudget/retainedcredit标签-v离线fixedexit汇总与anchor换后保absolute监督接口；保内部时间插值/剩余动作假设、非在线跨段撤销、completion独头/指标反侧与全费。bf16/48PPU-ZW810E/batch192，墙钟SLO/训练seed区间未披；未核像素/源码/复现，不授物理真值/无漂移或安全，PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2610-32330` — finish3，Daily2026-10-27补Oct26；N25 exact-v1 III-A–F/IV-A–D/TI–V必要，原2+1+2=5。仅slotdiff局部latent/crossslot条件独noise目标与twoframe重置binder接口；保softparts非对象ID、proxymotion非contact、低activefloor/非collapse保证、引用baseline/选后score、RH20T退步/一task扰动与全费。硬件precision/Npoint/batch/墙钟SLO未披，未核像素/源码/复现，不授物理action/持久tracker或安全，PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2610-32312` — finish3，Daily2026-10-27补Oct26；N24 exact-v1 §3–5/T1–2/A–C必要/D直接反侧，原2+1+2=5。仅skillquery/bias低秩路由与futuretrajectory热图→部署预测prior双入口；保taxonomy来源、非固定expert/真实接触、validmask/补洞/不mask、mismatch混效/额外depth及sequence反侧/全费。8GPU型号precisionwallseed未披，不授稀疏E2E加速；未核像素/源码/复现或安全，PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2610-32271` — finish3，Daily2026-10-27补Oct26；N23/R241 exact-v1 PDF §II–V/Eq1/TableI必要复用，原2+2+2=6。仅同11D命令后端的commanded/reference/absolute/intent标签与armwholechunk-v-basekeepalive执行接口；保50Hz非VLA、horizon局部工作点、data覆盖/size混效与D3gripper反侧、pushID及实机定性/失败和全费。单RTX6000Pro96G适配，precision/batch/SLO/总时未披；作者未核像素/源码/复现，不授无损/安全，PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2606-16515` — Daily2026-06-17补Jun16；exact-v1 §3/Eq1–3/Alg1/§4条件/5.1–5.5/T1–2有限必要，原2+1+2=5，仅visitedsubgoal训练/方向距离接口/部署goal替换差额深入。保内积/负L2口径、onpath非选器保证、方向非r/全动作等价、AntSoccer及两指标反侧和全费，不授最小充分/真实控制安全；未核全理论证明/附录配置/像素/代码或复现。root§101有限必要/actualowner/完整三件PRE通过，作者已真实SAVE并完整自读，root§103唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2610-32225` — finish3，Daily2026-10-27补Oct26；N22 exact-v1 §3–6/Eq1–13/T1–4必要，原2+1+2=5。仅pooledsoftgate/非simplex组合decoder→冻结interface/每taskselector训练交接；保expertfuture监督非部署、simstate/归一化、共享资产非联合policy、未见transfer/ablation不采用、MSE/return/成功步数反侧与全费。硬件precision/seed/评价episodes/控制Hz未披；未核像素/源码/复现，不授真实primitive/普遍优势或安全，PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2610-32208` — finish3，Daily2026-10-27补Oct26；N21 exact-v1 §2/B–E必要采用域，原2+1+2=5。仅onlineprefix-v-offlinerise解释与policy/grid/budget条件PNR告警时钟，保全500SAE拟合/95probeholdout、4branch宽区间、25uncensored人口与温度/deadline反侧、描述负例/跨pairCI和全费。硬件precision/在线wall/SLO未披，未核像素/源码/复现，不授selfknowledge/因果恢复/物理安全，PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2606-16490` — Daily2026-06-17补Jun16；exact-v1 §3/4/5.1–5.4/T1–3/6与必要A/B/C设置，原2+1+2=5，仅partnerpolicy诱导人口与A-centric闭环纠正差额深入。保更新A再改B人口、额外数据/未披露训练预算、rollout/event与targetedsegment不同分母、双侧纠正/可观察性限制及全费，不授无漂移/无通信成本或物理安全；未核code/像素/视频/复现。root§96有限必要/actualowner/完整三件PRE通过，作者已真实SAVE并完整自读，root§99唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-15232` — Daily2026-06-17补Jun16；exact-v1 §3/4/5.1–5.5/T2–4/6–7/Limit及必要A.2/A.3设置，原2+1+2=5，仅终层空间池化×低res精密动作/多stage消费差额深入。保pooling task反转、额外refine/容量混杂、shuffle未闭/绝对失败与实机无相对增益、全费，不授唯一几何因果/keypoint真值或控制SLO；未核全部solver/图像素/code/复现。root§92必要/actualowner/完整三件PRE通过；作者已真实SAVE并完整自读，root§94唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-15476` — Daily2026-06-17补Jun16；exact-v1 §2/3.1/3.3–3.4/4.1/B query必要，原2+2+2=6，仅query编译/softgeometrybinding/topview复核与star支持差额深入。保handpredicate未校准/anchor-anchor缺口、rerank与embedding反侧、caption异步与可见mask评价/全费，不授逻辑完备/物理安全或5–10Hz全SLO；未核全部主表/D公式/F7执行/代码/像素/复现。root§83完整必要/actualowner/原三件PRE通过；作者已真实SAVE并完整自读，root§86唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-16436` — Daily2026-06-17补Jun16；ADMISSION决定域/root§63 exact-v1 §3.2/4.3/A5/5/Limits有限必要复用，原2+1+2=5，仅geometry/固定pose稳定资格/选择性contactwrench修正差额深入。保rigid/floatingbase/armreachability与仿真proxy/全费，不授全轨可行/真机安全或SLO；未核完整RL附件/代码/像素/复现。root§74整体actualowner/逐字PRE通过，作者真实SAVE，root§76唯一实际完整POST通过，指定窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2610-31845` — finish1027_author，Daily2026-10-27补Oct26；CHINA§23.11 exact-v1 §3/4/A–D必要采用域与F直接反侧复用，R173 2+2+2=6。仅可靠性调action corruption/直接loss与clean-future EMA teacher分责，保普通分布/2%boundary不同、q非逐例概率且future目标不加q、系统bias不消、D3去qweight近不变/部分任务反退、stage数据预算混效与全部制备双流teacher费。未核全retarget/源码或训练实机复现，不授普遍law/动作真值/安全；PRE/SAVE/POST仅后到真实层。

- `SF-2026-ARXIV-2610-32094` — finish1027_author，Daily2026-10-27补Oct26；CHINA§23.12 exact-v1 §3/4/6与B必要有效复用，R173 2+1+2=5、原预6保留。仅fastweight内环写读与human→robot/TBPTT数值-v-credit边界，保不同core路径/normalization、单anchor写多denoise只读、GT/ARstate非真实闭环、shortpair/fullgradient混效/固定目标偏好、MAE与real反转/五倍contrastwall及全部费。未核完整实现/训练实机或复现，不授TTT普遍无效/断图唯一cause/安全；PRE/SAVE/POST仅后到真实层。

- `SF-2025-ARXIV-2510-06492` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06492v1)，2+2+2=6，旧V–VII有效必要与Jason R41新III/IV-A/B/VIII-A执行反侧直接复用，不二Methods。仅训练辅助模态/部署可观察与安全state consumer；保离热后RGB显示失败非事前avoid、RGBIR部署对train-onlyIR、40heldout→32/4/4/五history16imagine、180teleop单z/57–72对77label、DDPG近似HJB/最佳checkpoint600k40k及全费。不采MI下界即充分状态/完整动力学recipe或真实安全，未核图像素/代码/机器人复现；实际落实仅本日canonical后到层。

- `SF-2026-ARXIV-2610-32969` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.32969v1)III-A–C/IV-A–D关键label配对与D/E部署必要，R154评分2+2+2=6。仅samehand target-vmeasuredlabel/collector skill非BC标签与mount/timingconsumer接口；保15trial/partial-vfull/rpm-vholdtime反侧、rotation12joint特定支持、co-training额外数据/容量非唯一因果、单expert30minthroughput非全费。未核全reward/RL超参/图像素/源码或运行复现，不纳任意hand迁移/完整recipe或安全。原三件PRE/SAVE/selfread/solePOST依后到事实，不预签。

- `SF-2026-ARXIV-2610-32102` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.32102v1)III-A–D/Prop1与IV-A–C中factorial、matchednoise/重抽与scalarrescale反侧必要，R154评分2+1+2=5。仅均匀Euler完整区间步数×执行horizon的经验符号/几何条件；保Gaussianlinear非通用centroid、单步失真/协方差非纯scalar、GR00T仍负/RoboTwinpi.5不NI、dynamic目标失败/精接触短反馈、percall/s非总SLO。表文任务数/部分架构措辞未闭不纳、未核图像素/代码或运行复现。原三件PRE/SAVE/selfread/solePOST依后到事实，不预签。

- `SF-2026-ARXIV-2610-32941` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.32941v1)§3–4/5.1–5.3及5.5关键阈值规则、6.1–6.2/A.6必要，R154评分2+2+2=6。仅episodeoutcomehead→暂停/achieveddelta反放→fresh重入冻结policy；保balanced未来标签非当前cause/校准、gripper本体语义/近似返回非scene reset、低阈adaptive负与短suite反退、同doublebudget退步计费/heldoutseed有限与privilegedrestore混杂。全部仿真/未实机安全、wallhardwareprecision未闭；未核源码/全图/运行复现，不全A1–8。原三件PRE/SAVE/selfread/solePOST依后到事实，不预签。

- `SF-2025-ARXIV-2510-07067` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.07067v1)，2+1+2=5，Jason R57唯一必要3.1–3.5/T1–2/4.1–4.3/T3/Limitations直接采用，不二Methods。仅无关context/过滤误删合法条件的双验收；保3–5wordband非精确控制/位置平均、filter prompt与后处理差异、humanparaphrase约5%误删与Description4%缺口、LIBERO-Long .7%反退/.6%事件非1%命令分母，全部teacher/人审/filter/动作回归费。不采唯一语义因果/无损intent或物理安全，硬件/precision/SLO未披，未核图像素/代码/实机复现；完整PRE/SAVE/selfread/solePOST只实际后到，不预签。

- `SF-2025-ARXIV-2510-07134` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.07134v1)，2+2+2=6，作者A49唯一必要S3–6/S4全部/S5T1–4/V-C–D，Jason R64限定采用/直接反侧通过。仅目标身份confidence写门/当前读前步写双clock；保entropy非truth/首步与零guard未闭、GTmask非部署观察、T1TR/CR反退、4.8vs5.2FPS/四至16token非全优，8H100日训/远端4090网络全费，实机trial/CI/SLO ND。不采完整recipe/全SOTA或物理安全，未核图像素/源码/实机复现；整体PRE/SAVE/selfread/solePOST只实际后到，不预签。

- `SF-2025-ARXIV-2510-04436` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，直接采用root R497 exact-v1 II–VI/Alg1–2/TI必要与R514唯一actualconsumer差额，不第二Methods/owner。仅state proposal内有界controls经已知f顺序传播、有限候选近邻与action/state配对；非完整reachable-set投影/全局最优或障碍终点安全。保双时钟/单位、部分投影与terminal索引、Prop/Eq19符号/Eq23漏x及anisotropic理论未闭，不补exactrecipe。100静态quadrotor/4080、18.36秒弱全部所列baseline、4x仅对DRAX21且success不含到达，全部采样/积分/去噪/独立控制费保。未核代码/像素/实机或复现；PRE/SAVE/fullselfread/solePOST只按本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-04774` — Arendt，Daily2025-10-08补Oct07；原6，直接采用root R394必要及R452独占首次consumer差额，不第二Methods/owner。仅runtime stuck触发代码替换/邻居传播与保留他成员监测/全队结果分责；保一次6机器人演示非六重复、20sim17成功与三次删除stuck检查反侧、消息到达非全队义务保持、代码rollback非物理撤销。原稿未实现immutable保护/原子广播/通用shield不代补，全部API/网络/传感器/检查与全队回归费保；未执行代码/核机器人视频或复现，PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-04246` — Arendt，Daily2025-10-08补Oct07；原6，采用root R443唯一exact-v1 S2/S3.1–3.4/T1–7/A1/A5/A7必要，不第二Methods。仅过去前n层causal→均值一token供后层，与提前KV的独立费用分责；保非充分状态/旧KV任意exact、各actionhead需训练与pi0全更/GR00T冻结区别。8frame/n2不是通则，FAST30K/60K未齐、任务/深度反退保；T5 227.2→129.9→96.3ms只单A100 actiongen，33.6ms非全loop，精度/并发/chunk频率ND及全部编码/训练/cache/控制费保。未核动作视频/全T8–9/代码或机器人复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-05681` — Cicero，Daily2025-10-09补Oct08BJT；[MG-Select exact-v1](https://arxiv.org/html/2510.05681v1)R280唯一首次必要§2–4/T1–6/A1–3/C真T10一次采用，2+2+2=6，仅masked反向KL/候选prefix与jointIL状态分责深入。保Qmask非最大熵/score非truth、N/范围反退、JointIL需训、23.7s仍高单候选20.2s与全费，不采动作正确/安全或净速。未核机器人视频/全表/像素/代码或控制复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-06207` — Cicero，Daily2025-10-09补Oct08BJT；[EmbodiedCoder exact-v1](https://arxiv.org/html/2510.06207v1)R222互斥必要余层III–V/TI–VI全部一次采用，2+2+2=6，仅功能几何primitive代码→参数曲线waypoint的消费者差额深入。保partialpointcloud/metric标定、code可运行非valid/独立安全检查未闭、成功cache选择/外部baseline直引与banana反退、全部模型/代码/实体费，不采无碰撞、实时或普遍新物泛化。未核图视频像素/实现/实机复现；demo404非必要不挡，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。
- `SF-2025-ARXIV-2510-06179` — Cicero，Daily2025-10-09补Oct08BJT；[GPU DiffMPC exact-v1](https://arxiv.org/html/2510.06179v1)A131首次必要§2.2–6决定域/Eq1–18/Alg1–4/AppA/B1配置及GPU比较/B2/B3部署，2+2+2=6，仅稀疏KKT前后向共享/PCG并行与solver部署身份深入。保近似curvature/有限容差、单JVP非全Jac、CPU旧路径/专家warmstart、控制bounds非MPC硬约束、实车OSQP及全费，不采精确recipe/普遍最优或安全。未核全参数表/曲线视频像素/实现或实车复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-06138` — Cicero，Daily2025-10-09补Oct08BJT；[LEXPOL exact-v1](https://arxiv.org/html/2510.06138v1)R215唯一必要§3–7/Alg1/T1–12/AppA完整一次采用，2+1+2=5，仅metadata门控action而非state的factorization consumer深入。保固定gate非phase、新任务再训/顺序reward、Alg1/gradient/density资格、checkpoint选择/CARE-MoE不显著与hybrid反退和全费，不采零训练skill组合或安全。未核图像素/实现/训练复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-06038` — Cicero，Daily2025-10-09补Oct08BJT；[H-DSAC exact-v1](https://arxiv.org/html/2510.06038v1)A123首次必要III–V全决定域/Eq1–21/TI全，2+1+2=5，仅takeover双动作proxy锚/双bufferTD与meanactor消费者深入。保DiracKL∞/混合law总质量与梯度印式资格、variance非riskshield、结构化状态/两路线qual/非零cost和100K10Hz时耗冲突，不采完整recipe或真实安全；全费保。未核全曲线图片/外部代码或真实驾驶复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-03545` — Arendt，Daily2025-10-08补Oct07；原6，直接采用root R259唯一exact-v1 III–VI/Alg1/QP/TI–III首次必要，不第二Methods。仅手绘→投影adapter与depth-conditioned三维proposal的消费者差额；保逆向配对不覆盖任意意图、3DGS尺度/坐标、有限slack与Alg1单点不缩反侧、成功条件人口/hard2of5及全制备训练通信控制费。不采普遍无碰撞、50Hz全链或完整终止recipe，未核图像素/视频/代码/训练或飞行复现；PRE/SAVE/fullselfread/solePOST仅本日canonical实际后到层，不以本注预签。

- `SF-2025-ARXIV-2510-05692` — Cicero，Daily2025-10-09补Oct08BJT；[OMC-RL exact-v1](https://arxiv.org/html/2510.05692v1)A117首次必要IV全决定域/Alg1/Theorem1/V/VI全主表与直接caption/VII，2+1+2=5，仅辅助Transformer移除/冻结consumer与特权actionteacher退火深入。保forwardKL/RL共同缩放、covering与相关窗/未知z*资格、非RGBonly/OptiTrack依赖和真实失败全费，不采任务充分state/全局策略或安全。未核全部图曲线像素/外部实现或飞行训练复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05684` — Cicero，Daily2025-10-09补Oct08BJT；[D2E exact-v1](https://arxiv.org/html/2510.05684v1)A117首次必要§3–5关键域/T6–7全/AppA7–8/C2–5/D–G/I，2+2+2=6，仅桌面事件/离线future伪标与目标本体consumer深入。保259/335h口径、human96.6与pseudo92.2反转、局部导航反退/模拟非实机、worker和全费身份，不采键鼠动作等价/普遍scale或完整1000美元。未核全部game行/工具全附录/全图像素/外部实现或训练复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-06203` — Cicero，Daily2025-10-09补Oct08BJT；[RGSD exact-v1](https://arxiv.org/html/2510.06203v1)A111首次必要§3–6/T1/AppB/C1–2全部proof/D双Alg/E1–2/E4/F，2+1+2=5，仅reference冻结/探索encoder及两人口共享policy深入。保perfectalignment/unit条件、flat反例/局部正α版本、KL仅模仿支持、RSI非全支持、baseline/FID反侧和全费，不采唯一模仿/全部WDM失败/任意组合或实体安全。未核全动作目录/全图像素/外部实现或robot训练复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-06216` — Cicero，Daily2025-10-09补Oct08BJT；[DropD exact-v1](https://arxiv.org/html/2510.06216v1)A39有效最小决定/A66作者必要补足，2+2+2=6，fixed virtualdepth/序列consumer差额深入。保clip/oracle/模型共变、CV非autocorr与协方差符号、静态/深度sensor反侧和全费，不采temporal唯一因果、通用metric无drift或22FPS安全SLO。未核全表/图像素/代码/SLAM复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05430` — Cicero，Daily2025-10-09补Oct08BJT；[Active Semantic Perception exact-v1](https://arxiv.org/html/2510.05430v1)R80唯一首必要III–V/T1–2+caption一次复用，2+2+2=6，场景假设/预期取证/真实观察差额深入。保MI充分性缺项、occupancyplanner/人工重问、早段反退与排除计算时耗/全费，不采真实后验、完备IG recipe或自主实时安全。未核像素/代码/真机复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05330` — Cicero，Daily2025-10-09补Oct08BJT；[ADP exact-v1](https://arxiv.org/html/2510.05330v1)R75复用旧安全/IVA5/IVD并补III-A–F/T1–2/IVA1–4/IVBC必要一次采用，2+2+2=6，planner内部fidelity/compute配置差额深入。保加权轨迹不继承安全、恢复与trimmed人口、timeout/环境数反退及全费，不采物理动力学真值、通用安全或tick SLO。未核图像素/代码/真机复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05285` — Cicero，Daily2025-10-09补Oct08BJT；[Action Gradient exact-v1](https://arxiv.org/html/2510.05285v1)R76唯一首必要§2–6/T1–4一次复用，2+1+2=5，冻结policy/动作候选梯度消费差额深入。保criticmax非return、OOD与动作域/伪码未闭、maze/halfcheetah反退及全部critic/episode调参费用，不采普遍不退/真实安全或LLM迁移。未核图像素/代码/控制复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05213` — Cicero，Daily2025-10-09补Oct08BJT；[VER exact-v1](https://arxiv.org/html/2510.05213v1)R66唯一首必要§3–5/T1–5/B/C/D1+caption一次复用，2+2+2=6，预蒸馏visualexpert库/新taskrouter与动作consumer差额深入。保TP/AP/router不同口径、PER/CTA/K与TFS训练、MI梯度未闭、局部反退/评价人口与全费，不采防collapse/特征真实语义、免费迁移或通用安全/SLO。未核图像素/代码/真机复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05580` — Cicero，Daily2025-10-09补Oct08BJT；[exact-v1](https://arxiv.org/html/2510.05580v1)§3.2–3.3/4.1–4.5/T1–2与AppA必要，2+1+2=5。仅auxcontext/本域target消费分工；保aux/默认deterministic与KL反退、换语料混杂、wallclock/GPUhours冲突、context刷新/部署/全费，不采真实机器人安全、普遍更多数据更好或76%净算费。作者必要首备/Galileo R17实际独核，未核代码/复现；PRE/SAVE/selfread/solePOST见本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-03896` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，A88/R92 S3与root R103 S4/T1–9/AppA/T10必要足，原partial必要section完整不重GET。只St/guidepose/live pointcloud到MLP/PointNet conditional diffusion expert、mask预训/全条件FT及部署高低层分责；保VLM语言回归、T3/T6任务反退、T6/9人口差、31824/32768 recipe张力、20Hz控制非全生成与全部两阶段训练费。v1 T10原有150k表合计不借v2，不授无训练/任意本体/安全或净速；未核代码/视频/实机复现，R107精确短语校正/作者A106真实SAVE及完整自读/R109唯一actualPOST通过，具体窄位释放，非DAY。

- `SF-2025-ARXIV-2510-03895` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，A88/R92 S3与root R99 S4/T1–6/A–E/T7–10/D1必要足，不第二Methods。只kinematic/gripper稀疏EE监督、anchor-depth/坐标/样条detokenizer与本体低层、计划handoff分责；保单位/clock/接触与spline界前提、A3语言退步、T1/T2任务反侧、500步/T7及oldloss口径冲突、训练配置ND与全费。不授保技能/语言、安全/稳定或净倍数，未核视频/代码/实机复现；R106精确阶段校正/作者A105真实SAVE及完整自读/R109唯一actualPOST通过，具体窄位释放，非DAY。

- `SF-2025-ARXIV-2510-02738` — Meitner，Daily2025-10-07补Oct06；[Force Field exact-v1](https://arxiv.org/html/2510.02738v1)§III–V/式1–14/TI–III与直接反侧必要，2+2+2=6，模拟force监督/虚拟目标到物理方向consumer差额深入。保frame/零归一与passivity未闭、恢复/成功trial人口及双臂反侧/全费，不采通用安全、力幅一致或零成本实时；未核像素/视频/外部code或实机复现。PRE/SAVE/POST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-03207` — Meitner，Daily2025-10-07补Oct06；[exact-v1](https://arxiv.org/html/2510.03207v1)§2–7/Lemma E.3–4及Forward必要/H.1–4，2+1+2=5，teacher回报与student可模仿性/环境重训噪声差额深入。保finite/独立观察扰动/确定性及随机坏例限定、真实belief与MSE proxy分责、学生噪声/任务反侧与全费，不授任意POMDP保证、连续执行recipe或物理安全；未核全proof/像素/代码/复现。PRE/SAVE/POST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-03142` — Meitner，Daily2025-10-07补Oct06；[MM-Nav exact-v1](https://arxiv.org/html/2510.03142v1)§III–V/式1–6/T-I–II/直接caption必要，2+2+2=6，能力缺口到教师数据人口差额深入。保privileged/部署分权、WTT空成功/停止、176vs192token张力、Reaching时长/单技能反侧、定性真机/远程7Hz与全部费用，不采全SR领先、任意语言/本体或物理安全。未核图像素/视频/代码/复现；PRE/SAVE/POST仅本日canonical真实层。

- `SF-2025-ARXIV-2510-02538` — Meitner，Daily2025-10-07补Oct06；[exact-v1](https://arxiv.org/html/2510.02538v1)§III–VI/式1–3/T-I–VII/直接caption必要，2+2+2=6，在线模拟模仿/离线目标更新与真实state接口差额深入。保1M交互非免费、proxy非成功真值/coverage非因果、encoder/dynamics兼容、均值百分点/小实机人口和全部费用，不采通用recipe/OOD或物理安全。未核图像素/视频/代码/原CDRED全文/真机复现；PRE/SAVE/POST仅本日canonical真实层。

- `SF-2026-ARXIV-2606-14551` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14551v1)§3–6/A1–6/A8–9/A11必要，2+2+2=6，trajectoryaddress/content分离深入。保continuouskey非全policy不变、训练scan/cached更新差额、branchagreement非正确性、容量/latency全费，不授uniquehistory/全任务/硬实时安全；未核图像素/code/复现。作者唯一首备，reader§157必要/actualowner/整体PRE通过并直接窄授，作者已真实SAVE，reader§159唯一actualPOST通过/窄位释放，不预DAY。

- `SF-2026-ARXIV-2606-14536` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14536v1)§2.1/3–6/D2–3/E1–4/E7.1/F3.4/G3–4必要，2+2+2=6，backup学习/冻结投影与slack权限深入。保exact域内/动力学/mesh条件、positiveδ非hard、移filter反例/选bestseed与全费，不授实机开放安全/全局最优/硬实时；未核图像素/code/实机复现。作者唯一首备，reader§155必要/actualowner/整体PRE通过并直接窄授，两处精度句已落实；作者已真实SAVE，reader§156唯一实际POST通过/窄位释放，不预DAY。

- `SF-2026-ARXIV-2606-14535` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14535v1)§3/4.1/4.3/T1–4/5–6/A1/C1必要，2+1+2=5，中间动作选择视觉features差额深入。保sameobservation非新证据、tool/遮挡/标定与参数guard、taskSTD/阶段成功和全部费用，不授RGB普适替代/安全实时；未核图像素/code/实机复现。作者唯一首备，reader§153必要/actualowner/整体PRE通过并直接窄授，作者已真实SAVE，reader§154唯一实际POST通过/窄位释放，不预DAY。

- `SF-2025-ARXIV-2510-00406`：Daily2025-10-03补Oct02；[VLA-RFT exact-v1](https://arxiv.org/html/2510.00406v1#S4.SS4)，2+2+3=7/候选与expert同WM双生成reward消费者具体gap深入。仅共同预测空间的dense reference proxy；保Eq11/type3不同、共享模型偏差/非truth、平均pathratio非联合或action边际/clip非标准min、表均值/局部反退与全预训双生成更新费，不授无偏reward、通用recipe/实机安全或净提速。未核像素/视频/代码/权重或复现。R25原分/日门复用；root R103必要/actualowner/整体PRE及窄授通过，真实SAVE/fullselfread后root R104唯一actualPOST通过、指定窄位释放；仅行政同步既成，不授DAY。

- `SF-2026-ARXIV-2606-14375` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14375v1)§3–5/T1–2/6.1T3–5必要，2+2+2=6，query时钟/性能权限受影响深入。仅latent/K/C外部接口与实际L/请求C分责，保critic代理/连续vs整数、offlinecounterfactual缺层、真实任务反退/stop配置矛盾/完整费用，不授selfaware safety或deadline；未核像素/code/实机复现。作者唯一首备，reader§128必要/actualowner/整体PRE通过并直接窄授，作者已真实SAVE，reader§129唯一实际POST通过、窄位释放；本注仅行政同步既成，不预DAY。

- `SF-2026-ARXIV-2606-14153` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14153v1)§3/4必要小节/T1–2/5–8/5.5，3+2+2=7，native-through-wrapper/固定桥内排名与原路径替换分责深入。保preprocess/投影/两backbone混杂、2–3seed与P2未配平、shuffle非activation守恒、离线非闭环及全费，不授scale因果/最优encoder或部署；未核曲线像素/代码/机器人复现。作者唯一首备，reader§83必要/actualowner/整体PRE通过直接窄授，已真实SAVE，reader§87唯一实际POST通过、窄位释放；本注仅行政同步既成，不预DAY。

- `SF-2026-ARXIV-2606-14084` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14084v1)§3–5/式1–9/T1–4与A1.1–1.5/Alg1/ThA1–2必要，2+1+2=5，双池条件proxy/长预测短执行差额及数学反证深入。保差与ratio排序不等、弱FSD不推指数fail、finiteN/表算术冲突、ALOHA30trial与双池全费，不采do-no-harm/安全或完整recipe；未核像素/code/复现。作者唯一首备，jun16_review§69必要/actualowner/原完整段PRE通过并窄授，作者已真实SAVE，jun16_review§71已实际读回完整新增/两肩/本人trueH2注并soleactualPOST通过，窄位释放；本注仅行政同步既成结果，不预DAY。

- `SF-2026-ARXIV-2606-14048` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14048v1)§3/式1–10/Alg1、4.1–4.4/T1–4/7–8、4.6–4.7/T9/5必要，2+2+2=6，未来geometry单向register/forward与梯度分责差额深入。保trainablehead/伪深度、bidirectional/平均SR反侧、实机subaction口径矛盾与A800chunk均值非deadline及全费，不授无泄漏实现/物理安全；未核像素/代码/复现。作者唯一首备，jun16_review§62必要/actualowner/原完整段PRE通过并窄授，作者已真实SAVE，jun16_review§63已实际读回完整新增/两肩/本人trueH2注并soleactualPOST通过，窄位释放；本注仅行政同步既成结果，不预DAY。

- `SF-2026-ARXIV-2606-14010` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14010v1)§3–5/式1–9/T1–2必要，2+1+2=5，冻结动作/解释支路文字onpolicy与targetspan差额深入。保公开冻结定义/非环境RL、文字非因果、同工作时延/均值非deadline、CARLA与teacher反侧及全费；不授真实驾驶安全/完整实现。作者唯一首备，jun16_review§54必要/actualowner/原完整段PRE通过并窄授，作者已真实SAVE，jun16_review§55已实际读回完整新增/两肩/本人trueH2注并soleactualPOST通过，窄位释放；仅行政同步既成结果，未核图像素/代码或复现，不预DAY。

- `SF-2025-ARXIV-2510-01389` — Hilbert，Daily2025-10-04补Oct03；INSIGHT exact-v1 III–IX/TableI及Fig1–4文字必要，2+2+2=6，chunk内token序列sensor/step-vs-episode help监督具体gap深入。保token不等动作、强弱标签/Dirichlet正性与LSE长度、CP与序列因果未证、shift/加数据反退、step索引非实时时延及全费；不授校准风险、真实接管成功或物理安全。未核AppendixA全数据表/代码/像素/复现；PRE/POST仅按唯一reader实际记录同步。

- `SF-2026-ARXIV-2606-12859` — Daily2026-06-13补Jun12；2+2+2=6；exact-v1§3.2–3.5/4.1–4.3/T1–3/A唯一必要实际读；仅manip→move intent边/输出分区/shared训练权限分责，保dense专家/代理接触、非全隔离/三天然phase、分项反退/idleSafe和全费，不采实机/动力学解耦/净加速或安全，未核pixels/code/复现。root§71必要/actualowner/逐字两段PRE通过，按窄授真实保存；root§73唯一真实POST通过，指定窄位释放；仅行政同步既成，不预日级。

- `SF-2026-ARXIV-2606-11743` — Daily2026-06-12补Jun11，supp_jun12；[exact-v1](https://arxiv.org/html/2606.11743v1)，2+2+2=6。B4本项限定必要/直接反侧/actualowner，按原唯一两段及全部成本/退路，不授普遍因果、无损、生产SLO或安全；未核代码/复现。唯一非writer jun12_review_finish §74必要/实际owner/原稿PRE通过并窄授，作者真实SAVE及新增/完整两侧/本人注自读完成，唯一非writer jun12_review_finish §76已实际完整新增/两侧/本人注POST通过，精确窄位释放；仅行政同步既成结果，非DAY授权。

- `SF-2025-ARXIV-2509-23224` — Singer，Daily2025-10-01补Sep30；[A2C2 exact-v1](https://arxiv.org/html/2509.23224v1)§3–5/7、A1.2–3/A2.2–3/A4–5直接必要，R108原2+2+2=6/R113必要通过。只chunk内新obs/旧baseaction/位置与expert残差监督分责；保512维非token数、z时刻印式/迟到动作实施未核、.31M计数与表人口不齐、d0反退、额外参数训练未配平及全部专家/演示/base预测/latentcache/head/每步encoder与回归费用。RTX5080laptop100trial平均4.7ms不授任何Hz或tail/网络SLO，simulation不授实体安全。未核代码/像素/复现。A133原三项经Sartre R119整体PRE通过并依root明确委托actualfresh独立窄授，Singer按原稿真实SAVE并完整新增/直接两侧/binding/本人注自读，交Sartre本项唯一actualPOST；Sartre R120本项唯一actualPOST已通过，整合即时生效且指定正文/本人注窄位释放；本尾仅同步既成事实，不第三研究或授DAY。

- `SF-2025-ARXIV-2509-22643` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1](https://arxiv.org/html/2509.22643v1)III-A–D/E1–7/Alg1/IV-A–C/T1–2/V必要作者114→Einstein109实际采用，原2+2+2=6。只KDE离线采样/softvisitprior、learnedworld/演示progress和混合后命令三consumer；保density单位/比例/Alg1桥未闭、凸混合非非凸可行、alpha择参/相机与demo人口、Octo10.8pp非印9.8、完整训练/每候选/真实执行费及预算ND，不授标准MCTS保证/实时或安全。未核fig像素/视频/代码或复现。Einstein110已actual整体PRE并依root委托现场独立新窄授；本人已实际采用note更新间隙，只trueH2内23224完整已POST注后/11906完整注前，护首11743 pending及所有他态。作者122按原稿真实保存并完整自读；Einstein111唯一非writer actualPOST已通过，本指定正文/本人注窄位生效且即时释放。只行政同步既成，不第三研究/POST，不授DAY。

- `SF-2026-ARXIV-2606-11906` — Daily2026-06-12补Jun11；[exact-v1](https://arxiv.org/html/2606.11906v1) §3–5/AppA2/B/D1–2必要域，2+2+2=6。仅English reference离线梯度筛选与在线hidden邻域局部介入分责；保代理/τ未披露、all-step局部更好、纯仿真/旧EN能力未证与全费，complete-rollout不授step deadline或物理安全。唯一非writer jun12_review_finish §57必要/actualowner/原两段PRE通过并窄授；作者真实SAVE并读回新增/完整直接两侧/本人注，jun12_review_finish唯一§59实际POST已通过，指定窄位已释放，仅同步既成状态，不预DAY，未核代码/复现。

- `SF-2026-ARXIV-2606-12352` — Daily2026-06-12补Jun11，supp_jun12；[exact-v1](https://arxiv.org/html/2606.12352v1)，2+1+2=5。§3–4/Limit/AppA–C必要；只同权policy分散执行/本地观察充分性与chunk时间跨度，保明确角色/部分得分/严格同步及延迟差限制、每机器人全费；不授普遍质量/安全或SLO，未核代码/复现。唯一reader jun12_review_finish canonical§49实际必要/actual owner/原两段PRE通过并窄授，作者按原稿真实SAVE，jun12_review_finish唯一§52实际POST已通过，指定窄位已释放，仅同步既成状态，不预DAY。

- `SF-2026-ARXIV-2606-12105` — Daily2026-06-12补Jun11，supp_jun12；[exact-v1](https://arxiv.org/html/2606.12105v1)，2+2+2=6，actual gap深入。§3–5/T1–2/AppA–C/F必要；只per-modality buffer/gate与时钟身份，保finetuning/公式未闭/async单项反退及100Hz controller非replan、force不作chunk内纠正；完整费用与原路径/独立核验保正文，不授普遍质量/安全或SLO，未核代码/复现。唯一reader jun12_review_finish canonical§42实际必要/actual owner/原两段PRE通过并窄授，作者按原稿真实SAVE，jun12_review_finish唯一§44实际POST已通过，指定窄位已释放，仅同步既成状态，不预DAY。

- `SF-2026-ARXIV-2606-12365` — Daily2026-06-12补Jun11，supp_jun12；[Ambient exact-v1](https://arxiv.org/html/2606.12365v1)§3–9及AppD/F限定必要，2+2+2=6，actual gap深入。只time-dependent P/Q数据资格，不采全Gaussian外推/完整literal union或可选rejection recipe；保tmin记法冲突、局部借用反退/观察shift未解、最佳checkpoint与trial-v-seed边界及全费，不授物理安全，未核代码/复现。root唯一review§38必要源/actual owner/原两段PRE通过并窄授，作者原稿真实SAVE并完整自读局部，root唯一review§39实际POST通过/窄位释放；不预DAY。

- `SF-2026-ARXIV-2606-12403` — Daily2026-06-12补Jun11，supp_jun12；[World Pilot exact-v1](https://arxiv.org/html/2606.12403v1)§3–5/T1–6必要，2+2+2=6，actual gap深入。只latent residual与粗trajectory prefix两类可错prior；保部分本体/布局与原任务反退、WAM覆盖外耦合失准、在线前向及全费，不授普遍latent优越/免费实时或物理安全，未核代码/复现。root唯一review§36必要源/actual owner/原两段PRE通过并窄授，作者原稿真实SAVE并完整自读局部，root唯一review§39实际POST通过/窄位释放；不预DAY。

- `SF-2026-ARXIV-2606-12372` — Daily2026-06-12补Jun11，supp_jun12；[UniIntervene exact-v1](https://arxiv.org/html/2606.12372v1)§3/4/6及直接AppB/C1/D–H必要，2+2+2=6，actual gap深入。只进展proxy trigger、memory目标与独立recovery分责；保标签/阈值recipe边界、F1-v-SR反侧、IR为step比/仍有人控及全费，不授真实风险/无监督或物理安全，未核代码/复现。root唯一review§37必要源/actual owner/原两段PRE通过并窄授，作者原稿真实SAVE并完整自读局部，root唯一review§39实际POST通过/窄位释放；不预DAY。

- `SF-2026-ARXIV-2606-12109` — supp_jun12，Daily2026-06-12补Jun11；exact-v1§3/4/T1–4/5必要，2+2+2=6，coarse joints→FK aperture proxy→独立dex diffusion差额深入。保stage1改expert/stage2freeze、proxy alias、主表/投影基线与conditional grasp人口、紧装配停滞/仿真限定与全费；不授全旧能力/任意手型/真实部署或安全。root§28必要/actualowner/原两段PRE通过授精确binding后窄位，作者真实保存并完整自读后，root唯一§30实际POST通过/窄位释放；本注仅同步既成事实，不授DAY。未核实现/复现。

- `SF-2026-ARXIV-2606-12299` — Daily2026-06-12补Jun11；exact-v1 §4–6/App7.2必要，2+2+3=7。仅语言feedback、improvement gate与原instruction fallback分责；m9/alpha.1/constant0及>=阈值反例使原Eq8–9无条件保证隔离，保empirical标签、exchangeability、拒绝介入代价及全费，不授任意OOD无害或物理安全。root唯一必要/actual owner/PRE通过并窄授；作者已实际SAVE两段与本人注，root唯一实际POST已通过（canonical §7），该指定窄位已生效释放，仅同步既成事实，不重复正文/PRE/POST或授DAY。未核实现或复现。
- `SF-2026-ARXIV-2606-12366` — Daily2026-06-12补Jun11；exact-v1 §3–4/E.6必要，2+2+2=6，actual owner缺口深入。仅VA warm-start再引语言的初始化/梯度权限分支，保stage2联合更新、Goal-Pos反退、跨baseline混杂/termination失败与全费，不授Bayesian模块独立、永久freeze或物理安全。root唯一必要/actual owner/PRE通过并窄授；作者已实际SAVE两段与本人注，root唯一实际POST已通过（canonical §7），该指定窄位已生效释放，仅同步既成事实，不重复正文/PRE/POST或授DAY。未核代码或复现。

- `SF-2026-ARXIV-2606-06967` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.06967v1) root首次必要§34与作者只补§5/F.2评价；2+2+2=6，固定系数historypair可逆/增广ratio，不采clipped边际等价。保σ条件/逆算与flowstep费用、epoch等对照差异及物理安全分责。 作者实际另一角色采用/actualowner已读，root §38唯一稿通过授窄位；作者真实SAVE待唯一非writer POST，未核实现或复现，不授DAY。

- `SF-2025-ARXIV-2509-18428` — Singer，Daily2025-09-25补Sep24；[LAWM exact-v1](https://arxiv.org/html/2509.18428v1) R64决定性N/A107新增IV–VI/TI–III/III-B必要，原2+2+2=6。仅policy/world共同预训→弃world/reinit真实action接口；保训练future可见性、RSSM后验与预测分责、DP打印noise式未闭、引用跨预算/强BAKU基线、CCA非动作因果/Remove反退、单A100与真实5×10trials/全部预训示教适配回归费。不授零action监督/跨本体安全或完整sampler，未图像素/代码/实机复现。必要差额R84、整体纯PRE R91已通过；root本轮fresh独立新窄授后，A122按原稿真实保存并完整自读新增/直接两完整侧与本人注，Sartre R95唯一actualPOST已实际通过，本轮原段/standalone/本人注窄位即时生效释放，新I16既成；仅行政同步，不第三POST，不授DAY。

- `SF-2026-ARXIV-2606-05737` — Daily2026-06-06补Jun05；[One-Step Action exact-v1](https://arxiv.org/html/2606.05737v1)§3–5/T1–6/A/B/D/E/F必要，正式2+1+2=5/唯一`MULTIMODAL-EMBODIED-VLA` Ch26。仅标准velocity/CFM的training-time noise端采样替代，不换endpoint head或初始化；保条件均值的模式平均、过强shift/多步/horizon/state反侧、flow/action/replan三时钟与旧full-action-loss人口、真机各5trial且10步为official baseline及全费，不授条件集中定理/最优shift或物理deadline。未核图像素、代码或实机复现。root R33必要/actual owner及原单段通过，仅授MM-ABC独立marker后/learned near-action前窄位；作者`supp_jun06_close`按稿实际保存并完整自读新增/直接两完整侧/本人注，待唯一非writer实际POST，未预I或DAY。

- `SF-2025-ARXIV-2509-20109` — Aristotle，Daily2025-09-26补Sep25；本69 exactv1/日门/首次2+2+2=6，98→Einstein87有限标准必要通过。[ReflectDrive exact-v1](https://arxiv.org/html/2509.20109v1)§3–5/E1–4/T1–2/B–D必要文字；只最早低分点局部anchor→inpaint其它位置→完整复评消费者。保NCstatic.5与global0主张差额、threshold/预算耗尽协议ND、当前单帧与预测/GT未来权限、导航未入reward/振荡、分项反退及全部训练搜索重评费用，不授永久安全/真车或硬时限。未看全部演示/图像素/代码或复现。作者102完整原三项经Einstein91整体纯PRE通过；root本轮actualfresh独立新窄授，现按原技术稿真实保存，已完整自读新增、A3完整inline与PacePath完整inline/Safety外侧、本人整注和LAWM/05737/19688/19571/19555完整保护组；限定检查通过，Einstein97本项唯一actualPOST已通过，指定正文/本人注窄位即时生效释放；本尾仅同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-19688` — Aristotle，Daily2025-09-26补Sep25；47→Einstein40日门/首次2+2+2=6，66→Einstein59首次必要通过。[CertifiedLocal exact-v1](https://arxiv.org/html/2509.19688v1)III–VII/Eq1–13/Alg1–3/Th1全proof、-A动力学/TI–II/直接prompt与F2–12caption必要。仅固定reference+小tracking NN/闭环RSOA库的资格消费者；保打印索引/shape不闭、过近似碰障非真碰撞、learnedf模型权限、C accepted与attempt预算冲突、有限K非永久、初态membership/扰动/终端身份、非同配置/筛选人口与全部训练/拒绝采样/验证/partition/库/控制费。不授GMP全域/真实开放安全或净实时，未核全图像素/代码/机器人复现；先资格后nearest与失配回退为项目接口推断。作者67原三项/Einstein60整体purePRE、root本轮fresh独立新窄授；ASP solePOST62释放后本项原稿现已真SAVE，已完整自读新增、RuntimeAssurance/08190与01728/20728完整两侧binding、本人注和05737/19571/19555/19480/18043/17941/15153/16176完整保护组；限定diffcheck通过；Einstein63本项soleactualPOST已实际通过，指定正文/本人注窄位生效释放，仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-19571` — Aristotle，Daily2025-09-26补Sep25；47→Einstein40日门/首次2+2+2=6，作者63→Einstein56首次必要通过。[ASP exact-v1](https://arxiv.org/html/2509.19571v1)III–VI与VI-B/F2–8直接caption必要，非全部图像素/视频或代码复现。仅可查询scene工具state与对象handle随remap失效、远近地图重ground的消费者；保LLM不直接看ObjectMap、precondition/typed回执非effect、mobile预teleop且不remap、几何/技能范围与Franka对XArm/深度相机/预算混杂、progress非成功及全部构图/检索/part/重试/规划/执行费。不授普遍胜VLA、动态一致或物理安全；handle版本/失效重开与回退是项目推断，非论文已实现分布式状态协议。作者64原三项/Einstein58整体purePRE、root本轮fresh独立窄授后现原稿真SAVE，已完整自读新增、grounded-language完整双段/两marker与20856完整双段binding/27205后交接、本人整注及05737/19555/19480/18043/17941/15153/16176完整保护注；限定diffcheck通过；Einstein62本项soleactualPOST已实际通过，指定正文/本人注窄位生效释放，仅同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-19555` — Aristotle，Daily2025-09-26补Sep25；46→Einstein39日门/首次2+2+2=6，root首必要→作者57回原域actual采用→Einstein50角色复用。[AnySafe exact-v1](https://arxiv.org/html/2509.19555v1)III–VII/E1–8/TI–III、VIII-A/B/C/E9–17/TIV–VII及Th1全proof必要。仅运行时失败图像的度量/动态state/value/动作门分责；保正对CP召回非value/轨迹保证、常数平移限精确固定点、discount正value仍最终失败反例、seenconstraint/小样本与配置口径差额及全部交互/标签/world/projector/校准/value/控制费。不授任意约束或物理安全，不私补印式/近似误差界，未核RelatedWork全章/图像素、实现或机器人复现；版本化/联合验收与回退是项目推断。作者60原三项/Einstein53整体purePRE通过、root本轮fresh独立新窄授；19480 solePOST55释放后本项原稿现已真SAVE，已完整自读新增、20728/14758完整前侧与01723双段/Passivity全binding、本人注及05737/19480/18043/17941/15153/16176完整保护组；限定diffcheck通过；Einstein57本项soleactualPOST已实际通过，指定正文/本人注窄位生效释放，仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-19480` — Aristotle，Daily2025-09-26补Sep25；46→Einstein39日门/首次2+1+2=5，root首必要→作者56回原域actual采用→Einstein50角色复用。[OmniVLA exact-v1](https://arxiv.org/html/2509.19480v1)III–VI/VI-A～E、S2.TI/TII–VI与直接caption必要。仅可缺省goal子集mask与动作重标注/执行adapter共同验收；保数据模态/容量混杂、GNM-only碰撞loss/obj-loss与chunk时间口径未闭、图像持平/复杂语言反侧、卫星需训练/跨本体仅demo、RTX4090网络非edge实时和全部数据/重标注/训练/图记忆定位/控制回归费。不授任意传感器/机器人、通用zero-shot或物理安全，未核RelatedWork全章/图视频像素、代码或复现；版本化/组合验收与回退为项目推断。作者59原三项/Einstein52整体purePRE、root本轮fresh独立窄授后已原稿真SAVE并完整自读新增/完整直接两侧binding/本人注与保护组，限定diffcheck通过；Einstein55本项soleactualPOST已实际通过，指定正文/本人注窄位生效释放，仅同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-18043` — Socrates，Daily2025-09-24补Sep23；ReSET exact-v1 III–VI/式1–11/F2–5必要文字，作者39→Helmholtz R48一次actual采用，2+1+2=5。仅人视频flow→robotplay primitive→basepolicy交接生产者差额；时间先验gate非成功率、式5等号/式8严格DPI不采、降spread可损goal信息、监督/摊销口径和全部物理/训练费保留。未核图/视频像素、实现或复现。作者43原三项/Helmholtz R52整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R169唯一actualPOST已实际通过，I8生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-17941` — Socrates，Daily2025-09-24补Sep23；[ComposableNav exact-v1](https://arxiv.org/html/2509.17941v1)§3–8/式1–9及A/B、D/E/F必要直接对照与T2–4、G3失败，2+1+2=5。作者5首备→Helmholtz R4一次actual必要采用；R3联合日门/原分有效复用。只采独立原语塑形→平均null及条件差合成→waypoint/controller分责，保共同prior/条件独立未证、抽取预给、人口/对照不等、组合与跟踪反退及全部费用，不授完整recipe、任意可行或物理安全/SLO。未核像素、代码或复现；作者7原三项/Helmholtz R6整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整新增/两侧/本人注已自读，Helmholtz R162唯一actualPOST已实际通过，I3生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-15153` — Aristotle，Daily2025-09-20补Sep19；[AnoF-Diff exact-v1](https://arxiv.org/html/2509.15153v1) III/IV-A–D/Eq1–9/Alg1/V-A–C/全部TI–III/VI–VII必要作者320已交一次独核，原2+1+2=5/同日295/首次分296复用，条件传感目标与单步批次评分consumer gap局部深入。保t/t−1耦合接口未补recipe、F1best标签权限/现场三trajectory阈值、prying/Nut与parallel反退、窗口/简单controller支持及完整费用；不授测试最优阈值可部署、2.3ms控制deadline或安全/恢复验证，未核视频/图像素/实现或复现。作者321原三项经Einstein317整体纯PRE/root本轮actualfresh独立新窄授后逐字真实保存于FIDeL13788完整end后/04018首段前；本人原注真正H2内顺延现场17941完整新注之后/16176之前，保护全部他注原态。Einstein366本项soleactualPOST已实际通过，I46生效且指定窄位释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-16176` — Singer，Daily2025-09-23补Sep22；ACDC exact-v1旧准入III-B/C、IV-C/V与A246新增III-A/IV-A/B/D/E必要→Sartre R167通过，原2+2+2=6，仅渲染偏好主动pose搜索到独立路径/controller差额深入。保有限trustregion/100次与候选预算非全局、cosine/41人人评权限、mocap/IMU HIL非全onboard与全部制备/查询/控制费；不授无碰撞、专业优胜或完整SLO。未核视频/像素、代码、飞行或复现。A265原三项经Sartre R184 purePRE/root本轮独立fresh新窄授后，原单段/standalone/本人注已按当前01027前窄位真实保存；A279完整自读/限定检查已实成，Sartre R197本项soleactualPOST通过，I32生效/本指定位释放；本尾仅同步既成行政态，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-01027` — root，Daily2026-06-03补Jun02；[exact-v1](https://arxiv.org/html/2606.01027v1) III–VII/Alg1–2/T1–2及直接A/B必要域，正式2+2+2=6/唯一Ch26。只采两级一致性/模拟预算及LAR重新提案后的证据身份；保RCS非成功校准、max progress非安全/整段回报、少量试验及CFG/ACG反退、混合数据/预算混杂和完整费用。旧评价不可继承为项目接口推论，非作者已实现安全门。未核代码/实机或复现；jun03_next_reader R129首次必要/actual owner/原单段PRE通过，root fresh完整邻接后按原稿真实保存并完整局部自读；jun03_next_reader R130唯一非writer实际新增/直接完整两侧/本人注POST通过，I生效且窄位释放；仅行政同步，不授DAY。

- `SF-2026-ARXIV-2606-06147` — Daily2026-06-06补Jun05，作者supp_20260606_author；exact-v1 §3–7/A–B必要，正式2+2+2=6/唯一Ch26。仅共享flow求解时间与primitive解码/物理授权分责；保局部模拟、重训消融非固定policy因果、7.81s/0.5Hz口径冲突与长程退步/完整费用，不采实时安全或净收益。未运行代码/真机或复现。唯一reader R2必要/逐字单段PRE及root本轮fresh精确窄授后已真实保存，作者完整新增/直接两侧/本人注自读；R3唯一actual完整新增/直接两完整侧/本人注POST通过，实际I1生效与窄位释放，仅行政同步既成，不第三研究或授DAY。

- `SF-2026-ARXIV-2606-04708` — supp_20260605_author，Daily2026-06-05补Jun04；[VISTA exact-v1](https://arxiv.org/html/2606.04708v1) §3–4/T1–8/C构造与标签过滤/D协议及直接反侧、B姿态支持/A dispatch必要域，2+2+2=6。只采同腕鱼眼aux与机体条件离线三分/阶段筛分；保生成标签/去坐标QA、通用aux反退、跨机体均值非逐机保证及排序反转、scene objects排除/小trial/全费，不授安全/普遍质量或RPC物理完成。R65必要Source/actualowner/原两段PRE通过，Source T3纸杯standard已按原表窄修4/20（11属Task3），原两正文未用错误cell、逐字不变。root本轮新窄授后真实SAVE/完整新增直接两侧/本人注自读；reader R67唯一非writer actualPOST通过，整合生效且窄位释放；仅行政同步既成，不第三技术或授DAY。未核全图像素/代码或复现。

- `SF-2026-ARXIV-2606-00773` — Daily2026-06-03补Jun02；exact-v1 §3–5/T2–5/C.2–6/D/E必要，2+2+2=6。root首备、jun03_next_reader R89必要/actualowner及仅修抽屉措辞后的原两段PRE通过；仅task-valid谓词/联合成功违例人口/最坏深度分责，保全episode排除、规范量固定CI、两simulator代理/适用集与阈值敏感性，不采v3样本、真实风险或在线shield。未核图像素、代码或复现。root修后原两段真实保存并完整局部自读，R90唯一非writer实际新增/完整直接两侧/本人注POST通过生效；仅同步既成，不预DAY。

- `SF-2026-ARXIV-2606-02486` — Daily2026-06-03补Jun02；exact-v1 §3–6/B.3/B.5–8/C.5–6/D.1/E.2–5必要域，2+2+2=6。root首备、jun03_next_reader R85必要/actualowner/原两段PRE通过；仅运动patch预测/冻结消费者/方差视野的补时接口，保越界非安全步、运动估计/噪声非完整校准、alignment训练与固定视野/全patch反侧、控制费用，不授普遍实时/物理安全。未核图像素、代码或复现。root原两段实际保存并完整局部自读，R88唯一非writer实际新增/完整直接两侧/本人注POST通过生效；仅同步既成，不预DAY。

- `SF-2025-ARXIV-2509-16053` — Singer，Daily2025-09-23补Sep22；Compose exact-v1 III–V/VII/TI–III必要root首备→A223唯一另一角色actual采用→R143角色闭合，2+1+2=5，仅任务相关几何子图到共享diffusion动作consumer的组合差额深入。保所有atomic已训/gripper点云假设、VLM边/完成非硬gate、subskill均值非整任务成功、atomic反退/信息预算共变及全示教/感知图/训练/闭环费；不授新技能零样本、物理安全/完整recipe或SLO，未核像素/代码/复现。A252原三项经Sartre R172 purePRE通过，root本轮fresh独立新授已明确将本人注置当前12747前；原技术段/standalone/本人注按本次窄位真实保存，A273已实际完整自读/限定检查，Sartre R187本项soleactualPOST通过，I28生效/指定窄位释放；本尾仅同步既成行政态，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-12747` — Socrates，Daily2025-09-18补Sep17；reader390首备exact-v1 II–VI有限机制/停止理论/两阶段训练/TI–II直接反侧与费用→作者486唯一actual采用，原2+1+2=5。root488首次current-owner包→作者492回当前正文一次采用，唯一Ch26模块感知→planner差额深入。只异构expert同traversability接口/顺序求值与停止对象分责；保不同图最优值界非同返回path regret、非空可行集/正权输出范围/同步条件、印式标签/绑定未闭、局部质量反退与全部监督/专家/双planner/控制费，不授完整recipe/泛近优/物理安全或SLO。未核图像素/专家代码/全部原论文或复现；原三项经Helmholtz399纯PRE/root本轮独立fresh新窄授，作者498已真实保存/完整自读、限定检查通过；Helmholtz404唯一actualPOST通过，I52生效/指定窄位释放。本尾仅行政同步既成事实，不第三Source/owner/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-13239` — Socrates，Daily2025-09-18补Sep17；exact-v1 III-B/Eq1–2/TI最小N388及482新增III-A/C、IV-A/B/D–G/TII必要由Helmholtz392一次采用，原2+1+2=5/当前Ch26具体差额深入。只跨episode末stage调权/episode内固定与teacher/student阶段权限分责；保手定graph/恢复限制、sim500非训练seed、实机未释放失败、saliency非因果、对照预算未齐与全部调试/训练/感知通信/验收费，不授完整recipe/普遍更快或物理安全。未核全图/视频/引用policy代码或复现；原三项经Helmholtz396纯PRE/root本轮独立fresh新窄授，作者494已真实保存/完整自读、限定检查通过；Helmholtz401唯一actualPOST通过，I50生效/指定窄位释放。本尾仅行政同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-16136` — Singer，Daily2025-09-23补Sep22；RE-GoT exact-v1既成N A191/R126与A203必要差额III–V/TI经R131通过，2+2+2=6/整图奖励提案与反馈消费差额深入。保理想bilevel非实际gradient、图/更新版本未闭、primitive假设、LoadDish不改善/Drawer后期退、best/pp/预算分责与全部费用；不授可执行图、真实reward或控制安全，未核图像素/代码/复现。A218修后原三项经Sartre R140整体纯PRE/root本轮fresh独立新窄授后原稿真实保存，完整新增/直接完整两侧/binding/本人注已自读，限定检查通过；Sartre R146本项唯一actualPOST通过，I26生效且指定窄位释放。本尾仅同步既成行政态，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-14353` — Aristotle，Daily2025-09-20补Sep19；[DreamControl exact-v1](https://arxiv.org/html/2509.14353v1) III-A/B、IV-A/B/TI–II最小N作者243→Einstein239，原2+2+2=6/联合日240；root首次N外必要差额→作者257回IV-C/D/TIII、V、VIII-B/C/TX、IX-A/B/D/TXI–XII原域实际采用→Einstein255角色复用已闭，不第三N/日门/Methods。仅interaction时刻／link pose共同构造参考与训练scene、跟踪／任务／真实支持分责gap深入；保手工筛1条/修形、非无真实支持、privileged重训与首帧静态OWLv2/下身限制、TaskOnly+反侧/PickFID反退/40人有限偏好及全部prior/生成/过滤/训练/感知控制费，不采通用自动规模化、动态闭环/接触安全或SLO。未核VIII-D细节/视频像素/代码或复现。本原三项经Einstein256整体纯PRE及root本轮fresh独立窄授，原技术稿按授权真实保存，作者完整新增/完整直接两侧及外侧/本人注与完整保护注组已实际自读，去本三新增外逐字未变且限定检查通过；Einstein262本项soleactualPOST已通过，指定正文/本人注位即时生效释放，I36；本尾仅同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-14978` — Aristotle，Daily2025-09-20补Sep19；[PA-MPPI exact-v1](https://arxiv.org/html/2509.14978v1) III–VII/Eq1–2/TI–II必要，2+1+2=5，仅已知free内视线/frontier代价到局部rollout/首动作消费者差额深入。AB123/day180复用；root首备→作者210回原域actual采用→Einstein205角色复用闭合，不第三Methods。保ray符号/zero-distance/边界接口未闭、HIL/mocap/rendereddepth非开放真实全链、baseline换goal/tracking、4wall反退/csafe0/预观察与全部感知地图/rollout/反馈费，不补控制recipe/硬安全或SLO。未核像素/视频/飞行/实现或复现；本原三项经Einstein211整体纯PRE/root本轮fresh独立新窄授后原稿真实保存；作者224真实保存并完整自读新增/直接两侧/本人注及限定检查，Einstein216本项唯一actualPOST通过，I32生效且指定窄位释放；本尾仅行政同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-15937` — Singer，Daily2025-09-23补Sep22；[VLAC exact-v1](https://arxiv.org/html/2509.15937v1)§3–5/T1–3/B T4/C–D必要文字，A165/R110有限必要通过，2+2+2=6/无action视频progress生产与动作/value消费差额深入。仅时间pair/done代理与人控、行为概率/物理执行分责；保正反标签非potential、valuehead/动作概率recipe未闭、T3全任务/均值冲突、transfer/scale反侧及全视频/示范/人控/训练重算费，不采critic truth/完全自主/控制安全或净SLO。未核曲线/实机图像素、代码/复现；A175原三项经R115纯PRE及root本轮fresh独立新窄授后按原技术稿真实保存，完整新增/直接两侧/binding及本人注自读、限定检查后，Sartre R120本项唯一actualPOST通过，I20生效且指定窄位释放；本尾仅同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-12813` — Socrates，Daily2025-09-18补Sep17；[S-MSP exact-v1](https://arxiv.org/html/2509.12813v1) IV/V-A–D/式4–16/Alg1、VI-A–D/T1–2/F2caption/式17与VII有限必要，2+2+2=6/逻辑时间条件到轨迹生成参数支持差额深入。427→Helmholtz338必要一次采用通过，保无nested/重叠规则未闭、桶内top2全参与、map/region/标定资格、软目标与局部repair非全局安全、OOD2/单F反退、schedule/d维/成本未闭及全部训练搜索费；未核图像素/代码/实机或复现，不补完整控制recipe、低时延或物理SLO。原三项经Helmholtz345纯PRE、root本轮actual fresh独立新窄授后真实保存与完整自读，Helmholtz349唯一actualPOST通过，I47生效/指定窄位释放；不第三Source/书文。

- `SF-2025-ARXIV-2509-14758` — Aristotle，Daily2025-09-20补Sep19；[exact-v1](https://arxiv.org/html/2509.14758v1)作者157首必要/Einstein161一次实际采用，II-A/C、IV/Alg1、V/VI-A–G/TI–III必要，原2+1+2=5，安全受影响三consumer/表示更新兼容差额局部深入。仅分类/Q/预测消费与encoder更新后配套重训分责；保h<=0与hinge符号/tildez标量印式冲突、精确HJ非近似latent保证、FTcritic/frozenlookahead多因素、TII FT反退/成功率下降与Dubins文字方向冲突、无CARLA闭环/单RGB Markov或真实安全。保A40/5090训练天数、全部labels/训练重训/在线与回归费用，TIII平均8.9–19.3ms不授50Hzdeadline/edge部署。未核图像素/代码/实机或训练复现，不私补可执行recipe。本原三项Einstein165纯PRE通过，root本轮actualfresh完整正文/trueH2notes保护组后独立新窄授；作者164按原技术稿真实保存并完整自读，Einstein168唯一actual完整新增/直接两侧/本人注POST通过，I26生效/本指定窄位释放；本尾仅行政同步既成事实，不第三研究或授DAY。

- `SF-2026-ARXIV-2610-30735`（Experimental）：[精确v1](https://arxiv.org/html/2610.30735v1)；采用命题、必要方法/对照及反侧见[Oct24 Source](../../papers/2026/10/_sources/daily-20261024/SOURCE_WORLD_ACTION.md)。Source与精确PRE独立通过，root已实际保存，非writer实际完整写后复核通过（Oct24 REVIEW R11/R15）；未复现实验。
- `SF-2026-ARXIV-2610-31613`（Experimental）：[精确v1](https://arxiv.org/html/2610.31613v1)；采用命题、必要方法/对照及反侧见[Oct24 Source](../../papers/2026/10/_sources/daily-20261024/SOURCE_WORLD_ACTION.md)。Source与精确PRE独立通过，root已实际保存，非writer实际完整写后复核通过（Oct24 REVIEW R11/R15）；未复现实验。
- `SF-2026-ARXIV-2610-30319`（Experimental）：[精确v1](https://arxiv.org/html/2610.30319v1)；采用命题、必要方法/对照及反侧见[Oct24 Source](../../papers/2026/10/_sources/daily-20261024/SOURCE_WORLD_ACTION.md)。Source与精确PRE独立通过，root已实际保存，非writer实际完整写后复核通过（Oct24 REVIEW R11/R15）；未复现实验。

- `SF-2025-ARXIV-2509-15498` — Singer，Daily2025-09-23补Sep22；[Mental Accounts exact-v1](https://arxiv.org/html/2509.15498v1) §3–6/Eq9–10/Alg1–2/T1–2/A必要两证明/B，2+1+2=5/历史action结果状态→attention读取差额深入，R59必要层通过。保历史时刻/反馈可读域、grid D6的64对B的27/reward变换未闭、平稳频率混杂与TV仅保守单行界、方差/采集指标反退、无独立组件归因及全训练/互动/状态维护费；不采心理机制、无偏value、完整recipe/通用VLA或控制安全，未核曲线像素/实现或复现。原三项经R62纯PRE通过，root本轮fresh独立新窄授后原稿已真实保存；完整新增/直接两侧/binding/本人注已self-read、限定检查通过，Sartre R66本项唯一actualPOST通过，整合生效/指定窄位释放；本尾仅行政同步，不授DAY。

- `SF-2025-ARXIV-2509-14431` — Aristotle，Daily2025-09-20补Sep19；[exact-v1](https://arxiv.org/html/2509.14431v1)§III–VI/Eq1–6/Alg1/TI–III必要，2+1+2=5，Einstein§64准入/联合日与§72必要核心实际通过。仅局部frame→role表示→动作回映及退化可用域；保零速度/零sign/反射与CoM权限、数量接口非泛化、对照/课程/实机条件及全部费，不采无条件E(n)/SO(2)配方或安全。未核视频像素/实现/复现。原三项Einstein§77纯PRE通过，root本轮actualfresh完整正文/真正notes侧组后明确独立窄授；现仅原单段/独立marker及本人注真实保存，已实际完整selfread新增、直接完整两侧/外侧binding及本人/全部受保护相邻注，Einstein§84唯一非writer实际完整新增/直接完整两侧及binding/本人注soleactualPOST通过，本指定窄位即时生效释放；仅行政同步，不授DAY。

- `SF-2025-ARXIV-2509-14380` — Aristotle，Daily2025-09-20补Sep19；[CRAFT exact-v1](https://arxiv.org/html/2509.14380v1) §III–VI文字/公式/表及必要caption，2+1+2=5。仅状态变量/团队reward课程与actor延续、critic/std重置分责；保J次失败后best续训非硬门、未隔离重置/Seesaw课程非普遍必要、top3/maximum/非零课程人口及全部生成/失败训练/判断/实机费，不授物理真值/任意本体或安全。未看图像素/核实现或复现；Einstein§22联合日/§23准入及必要Source通过。原三项Einstein§30纯PRE通过，root本轮actualfresh正文/notes完整侧组后明确窄授；现按原稿真实保存并完整自读，Einstein§36唯一非writer实际完整新增/直接两侧及binding/本人注POST通过，本指定窄位生效释放；仅同步既成事实，不授日级。

- `SF-2025-ARXIV-2509-12129` — root，Daily2025-09-17补Sep16；[NavFoM exact-v1](https://arxiv.org/html/2509.12129v1)§3–5/Eq1–6/Tables1–8/A1–4/B1必要，2+1+2=5/唯一Ch26。只多相机时空标识/最新细与历史粗粒度和共同预算，不采任意长度/相机无损或统一机器人API；保期望非hardcap/epsilon无解与丢旧帧、六视角/任务反退、伪标签/配置与4090/5090分责、本体planner可用额外sensor及全费。未看全图/视频、核实现或复现; Lovelace68 necessary evidence/owner/PRE passed. Root refreshed both complete sides and saved only this paragraph, standalone marker and own note; actual full new paragraph/sides/bindings/own-note self-read completed; Lovelace70 sole actual nonwriter POST passed; this exact slot is effective and released as I15, not DAY.

- `SF-2026-ARXIV-2610-30136` — Daily2026-10-23，Oct22公开；SOURCE_WORLD2.md W3必要exact-v1/actual owner及逐字PRE经独立oct23_live_org通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_org已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29329` — Daily2026-10-23，Oct22公开；SOURCE_WORLD2.md W1必要exact-v1/actual owner及逐字PRE经独立oct23_live_org通过，沿原5分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_org已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-30105` — Daily2026-10-23，Oct22公开；SOURCE_VLA2.md X7必要exact-v1/actual owner及逐字PRE经独立reader通过，沿原5分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-30097` — Daily2026-10-23，Oct22公开；SOURCE_VLA2.md X6必要exact-v1/actual owner及逐字PRE经独立reader通过，沿原5分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29692` — Daily2026-10-23，Oct22公开；SOURCE_VLA2.md X1必要exact-v1/actual owner及逐字PRE经独立reader通过，沿原5分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-28814` — Daily2026-10-23，Oct22公开；SOURCE_MULTIMODAL3.md P8必要exact-v1/actual owner及逐字PRE经独立oct23_live_arxiv通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_arxiv已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29282` — Daily2026-10-23，Oct22公开；SOURCE_VLA1.md V8必要exact-v1/actual owner及逐字PRE经独立reader通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29161` — Daily2026-10-23，Oct22公开；SOURCE_VLA1.md V3必要exact-v1/actual owner及逐字PRE经独立reader通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29264` — Daily2026-10-23，Oct22公开；SOURCE_VLA1.md V7必要exact-v1/actual owner及逐字PRE经独立reader通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29203` — Daily2026-10-23，Oct22公开；SOURCE_VLA1.md V5必要exact-v1/actual owner及逐字PRE经独立reader通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2025-ARXIV-2509-11481` — Bernoulli，Daily2025-09-17补Sep16；Lovelace25首必要包→本人21一次非准备者实际主§2–4/必要supp S1–53、PDF p16/p30，2+2+2=6/唯一MULTIMODAL-EMBODIED-VLA Ch26。只多固定本体全state teacher重标当前student轨迹→部署观测/自身history状态的条件接口，保参考变化/时延混杂、.17/.19m反侧、50s非无限/probe非因果、全teacher/rollout/重标/固件及实机费用。不照录reward/filter印式、不授最优/辨识/稳定安全或完整SLO；未核全图视频/代码或复现。Lovelace30实际必要评分/owner/逐字PRE通过，root fresh仅授原一段/独立marker/本人注后Bernoulli按稿实际保存；Lovelace34唯一actual完整新增/全部直接两侧/自身注POST通过，第7实际整合生效/指定窄位释放；本注仅同步既成事实，不第三Source/书段或预DAY。

- `SF-2026-ARXIV-2610-24573` — Daily2026-10-21/Oct20；A47必要exact-v1 Source/actual owner/完整PRE由agent AG-Review-28具名通过，按root既授精确窄位保存原单段/唯一marker。保原稿受限人口、直接反侧及全部费用，未核实现/复现；作者完整新增/直接完整两侧及本注自读后待唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer AG-Review-34 actualPOST已实际通过并生效；上述待POST仅历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-24587` — Daily2026-10-21/Oct20；A46必要exact-v1 Source/actual owner/完整PRE由agent AG-Review-26具名通过，按root既授精确窄位保存原单段/唯一marker。保原稿受限人口、直接反侧及全部费用，未核实现/复现；作者完整新增/直接完整两侧及本注自读后待唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer AG-Review-34 actualPOST已实际通过并生效；上述待POST仅历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-24705` — Daily2026-10-21/Oct20；A44 exact-v1必要Source/actual owner/完整PRE由agent AG-Review-24具名通过，按root既授精确窄位保存核准单段；保反侧、人口与全部费用，不授实现/复现。作者完整新增/直接完整两侧及本注自读后待唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer AG-Review-29 actualPOST已实际通过并生效；上述待POST只保历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-25407` — Daily2026-10-21/Oct20；A35 exact-v1必要Source/actual owner/完整PRE由reader R214具名通过，按root既授精确窄位保存核准单段；保原稿反侧、人口及全部费用限定，不授实现/复现。作者完整新增/直接完整两侧与本注自读后，待唯一非writer actualPOST；未预生效/DAY。 截至本轮，唯一非writer R221 actualPOST已实际通过并生效；上述待POST只保历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-25600` — Daily2026-10-21窗Oct20；exact-v1 IV–VI必要，2+2+2=6；仅learned闭环predictor的有向FPT建码与controller接口，保BFS非期望最短控制、切换混杂/真机progress分母与全部费用；currentv2无重要cue，采用v1公告。未核代码/复现。oct21_resume_agent_author AG-Review-9必要Source/actualowner/完整PRE原样通过，root既授04525完整两段marker后/图像目标前原单段+本人注；作者已保存批准稿，待完整邻接自读与唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer AG-Review-13 已实际核完整新增/完整直接两侧/本人注并通过actualPOST，本指定窄位已生效释放；前述待POST为历史过程，本句仅行政同步既成事实，不第三核或授DAY。

- `SF-2026-ARXIV-2610-25114` — Oct21/Oct20窗，exact-v1 §3–4/7–8必要域，2+2+2=6；offline artifact/caller边界，selection/feedback与qualification分责，保sim-only/有限exam及全失败成本。root AUTHOR R-A36、reader R189必要Source/actualowner/完整PRE仅修正先freeze再新exam的时序后通过；修后原单段保存，reader R192已一次非writer actualPOST通过并生效释放，不授DAY。未核代码/复现。

- `SF-2026-ARXIV-2610-25043` — Daily2026-10-21、Oct20窗；[exact-v1](https://arxiv.org/html/2610.25043v1) §3.1–3.3/4.1–4.4必要域，2+1+2=5，current v3无重要修订cue不自动改首次采用。reader R144必要Source/actualowner/修后完整PRE通过；旧tail与当前混噪起点分开、不造progress变量，Table2 A+C非单budget且仅部分负载反退，LIBERO-Plus为10030 tasks各1 episode；保confidence非成功概率与全费用。沿root精确条件授位实际保存，待一次actualPOST，无code/复现，不预DAY。

- `SF-2026-ARXIV-2610-25874` — Daily2026-10-21；exact-v1 §4.1–4.5/5/6.1/6.4必要域，2+2+2=6。只transition delta经noise/prefix双入口给动作，保topK非任务因果、联合消融非单支归因、紧凑损失/闭环与全部预训/EMA/expert费，无code/复现。reader R126必要Source/actualowner/完整PRE原样通过，root具名条件授本精确位，已真实保存待一次actualPOST，不自签DAY。

- `SF-2026-ARXIV-2610-25961` — Daily2026-10-21；exact-v1 §3/4/T5–6/A/C3/C5/D1必要域，2+1+2=5。Netcommand非中间path、orderedSO3/controller坐标、base gain差与失败ES分母/全部费用保留；无code/复现。reader R94必要Source/actual owner/完整PRE通过，root具名条件授本窄位，实际保存待actual POST；不自签DAY。 reader R96 已一次实际完整新段/直接完整两侧/本人注 POST 通过，本指定窄位已生效释放；上文待 POST 为过程态，本句仅行政同步既成事实，不第三核或预授 DAY。

- `SF-2026-ARXIV-2610-26584` — Daily2026-10-21；exact-v1 §3/4.1–4.3/supplement controlled variants/cache construction必要段，2+1+2=5。clean completed stage重编码KV/GT-detached与部署自产差、同updates非同费、10trialmilestone/仅末stage执行保留；无code/复现。reader R90必要Source/actual owner/完整PRE原样通过，root具名条件授Actionchunk公式后本窄位；实际保存待一次actual POST，不自签DAY。 reader R96 已一次实际完整新段/直接完整两侧/本人注 POST 通过，本指定窄位已生效释放；上文待 POST 为过程态，本句仅行政同步既成事实，不第三核或预授 DAY。

- `SF-2026-ARXIV-2610-26487` — Daily2026-10-21；exact-v1方法/§IV TableI–VI/limitation，2+1+2=5。永久双维删channel、冻结pruned backbone的action RL恢复，保Plus差距/真机仅intermediate范围与全部SFT/RL费用、局部中位计时非控制deadline；无code/复现。reader R70必要Source/actual owner/完整PRE原样通过，root条件授本窄位，已保存待独立POST；不自签DAY。 reader R77 已一次实际完整新段/直接完整两侧/本人注 POST 通过，本指定窄位已生效释放；上文待 POST 为过程态，本句仅行政同步既成事实，不第三核或预授 DAY。

- `SF-2026-ARXIV-2610-28164` — Daily2026-10-22，[CPR exact-v1](https://arxiv.org/html/2610.28164v1)必要G差分→动作监督motor、两种蒸馏消费者及对照/训练反侧，2+1+2=5。DAY抽检发现原“模块组合”EX未解释具体接口，method恢复后准入；只采用训练监督分责，保相机/因果未证、局部反退与全部费用，不授几何真值或物理安全。root S10/reader R149必要Source/唯一owner/PRE通过；真实写后复核见当日REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-27657` — Daily2026-10-22，[PLaCA exact-v1](https://arxiv.org/html/2610.27657v1)必要差分目标/最终向量消费、训练与消融反侧，2+1+2=5。只采用保patch身份的预测/消费接口；保相机运动、梯度塑形、重训非同policy因果干预与全两阶段费用，不授物理安全或deadline。作者E41/reader R132必要Source/唯一owner/PRE通过；真实写后复核见当日REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-28019` — Daily2026-10-22，[PACT-VLA exact-v1](https://arxiv.org/html/2610.28019v1)必要 pool/新观测评分、commit 时钟与 fixed-pool/反退对照，2+2+2=6。只采用延后整 chunk 选择的接口；保 FlowRes 非成功、prefill/实际延迟和离散 tick 条件、独立 rollout 非 same-pool 及全费，不授硬 deadline 或安全。作者 J4/reader R121 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-28122` — Daily2026-10-22，[DirectWAM exact-v1](https://arxiv.org/html/2610.28122v1)必要两阶段/frozen consumer、等范数替换与质量/计时反侧，2+2+2=6。只采用固定已转换 readout 为 future predictor 的消费误差尺；保局部子空间/非等价、低于 full teacher 与完整费用，不授物理安全或端到端 deadline。作者 J3/reader R117 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-28166` — Daily2026-10-22，[GPL exact-v1](https://arxiv.org/html/2610.28166v1)必要 plan distribution/消费/引导与 outcome/冗余反侧，2+1+2=5。只采用条件 decision handle 的选择接口；保 consumer 另训、全 K 结果加权期望非单次实执行、能力损失与模拟/全费边界，不授真机安全或零适应成本。作者 J2/reader R114 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-28184` — Daily2026-10-22，[Perception–Action Binding Gap exact-v1](https://arxiv.org/html/2610.28184v1)必要 matched-hazard/authority/oracle-guidance 与自动信号迁移反侧，2+2+2=6，安全域深入。只采用可读、动作影响和可表达性分责；保 oracle/自动 gate、定位/阻路识别与全费，不授模拟零接触为实路安全。作者 J1/reader R107 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-28626` — Daily2026-10-22，[UniWALM exact-v1](https://arxiv.org/html/2610.28626v1)§3–4与必要消融/协议/反侧，2+2+2=6。仅language/action同步去噪、自产text重消费及完成channel更新时钟；保30K/100K异预算、β未独立消融、summary对但物理多按、10step非20step deadline与全部费，不授精确FMC recipe/动作安全。作者E20/reader R75必要Source/具体owner/PRE通过，actualPOST另见本日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2605-23733` — Daily2026-05-26补May25；[exact-v1](https://arxiv.org/html/2605.23733v1)，2+2+2=6，Any2Any具体接口差额深入，采用域与直接反侧见A18逐字PRE。条件、全费与原路径退路近文保留；未核artifact/复现。reader必要Source/实际owner/PRE通过，root授权reader协调本窄位与本人注；作者已保存，指定reader已实际重读保存正文、完整直接两侧及本人注，唯一非writer POST通过，窄位生效释放。

- `SF-2026-ARXIV-2605-23163` — Daily2026-05-26补May25；[Fast-dDrive exact-v1](https://arxiv.org/html/2605.23163v1) §3–4/T1–5/A/C必要，2+2+3=7。scaffold/value/section-causal/cache分责，保greedy非随机targetlaw、TPS含scaffold、SGLang额外工程、平均残差独立性/多峰动作与全费；仅单H100bs1/openloop，不授edge/闭环deadline/安全。指定reader Source/actualowner/逐字PRE通过，root授本两段及本人注，指定reader已实际重读保存正文、完整直接两侧与本人注，唯一非writer POST通过，窄位生效释放；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2605-22748` — Daily2026-05-23补May22；[exact-v1](https://arxiv.org/html/2605.22748v1) Results/Discussion/Methods、S1–S3必要原证，2+2+2=6，具体长期差额加深。采用/反侧、全费与旧路线均在相邻正文，未核实现或复现。reader R21实际Source/owner/逐字PRE通过，root授本一段＋本人注；作者实际保存，非writer实际POST已通过（R23），该指定窄位生效释放，不预授DAY。

- `SF-2026-ARXIV-2605-21446`：Daily2026-05-22补查，Lost in Fog exact-v1 §3.1–3.4/4.1–4.3/T1–9/5，2+2+2=6，具体解释稳定代理失效反证深入。只采paired-clean研究信号不可直接线上消费、stableCoC仍偏移与512vs1计算混杂；1996clips/8合成扰动/AlpamayoR1/A10040G openloop不授碰撞率、10Hz或真实道路安全。root R16实际必要Source/date/owner与A18逐字PRE通过，本单段保存待一次真实非writer POST，未核artifact/复现。 保存态完整新增、完整直接两侧与本人注已由root真实非writer POST通过（本日SUP_REVIEW R17），指定窄位释放；前述待POST仅历史过程时态。本次仅同步既成事实，不重开Source/正文或预授DAY。

- `SF-2025-ARXIV-2509-04996` — Carson，Daily2025-09-09补Sep8；exact-v1 §3–6/T1–4/AppendixA与B2/B3必要域，2+2+2=6，容量/接口差额深入。只较早VLM读出→较大flowhead/本体接口，保层/容量反退、表文不合/基线预算与chunk/actionHz分责、真实过力失败及全费，不授无损剪层/通用本体/物理SLO。未核视频/代码或复现；作者46/Zeno60必要Source/正式评分/具体owner/原逐字PRE通过，root本次新授完整directhidden段后/learned action queries段前唯一单段/独立marker/本人注，已按原稿实际保存，Zeno76一次实际完整新增/完整直接两侧/本人注/限定差额非writer POST通过，指定窄位即时生效释放，不等root第三核。本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2509-04853` — Carson，Daily2025-09-09补Sep8；Zeno52实际exact-v1 III–V/Eq1–18/Alg1–2/T1–5必要原域直接复用，2+1+2=5，actiondenoiser差额深入。保entropy/MI/gate未闭、AP与dense不同、100step/H8首步/模拟碰撞反侧及全费，不授真实知识/安全或SLO。未第三Source/核像素、视频、代码或复现；作者51/Zeno61正式评分/具体owner/原逐字PRE通过，root本次新授完整22596 end-binding后/23128 start-binding前唯一单段/独立marker/本人注，已按原稿实际保存，Zeno76一次实际完整新增/完整直接两侧/本人注/限定差额非writer POST通过，指定窄位即时生效释放，不等root第三核。本注仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2610-23662` — Daily2026-10-20窗Oct19；2+2+2=6，exact-v1 II–VII必要及理论条件/固定h反侧见ARXIV_SYSTEMS§9.4。原Source作者oct20_systems_resume据root非作者实际必要Source/owner独核授权，比较Action Chunk时间契约写两段：h共用solver/commitment时间、γ^h与静态h仍合理；不授在线shield/PPO安全或deadline。本人写后局部自检；root已实际完整读新增、完整直接两侧及本人注，非writer POST通过、窄位释放，本注仅行政同步，不授DAY/实现/复现。

- `SF-2026-ARXIV-2610-23271` — Daily2026-10-20窗Oct19；2+2+2=6，exact-v1 §3.1–3.5/4.1–4.4及必要C/H见ARXIV_SYSTEMS§9.5。root已非作者独核必要Source/具体owner，授权原Source作者写Continual VLA两段；只采task-ID生成action delta与VLM残差另存，保新增任务重训/容量损失/重建误差与storage非runtime。本人写后局部自检；root已实际完整读新增、完整直接两侧及本人注，非writer POST通过、窄位释放，本注仅行政同步，不授DAY/实现/复现。

- `SF-2026-ARXIV-2610-23002` — Daily2026-10-20窗Oct19；2+2+2=6，exact-v1 §3.1–3.5/4.1–4.3/5及progress/mask/部署必要补充见ARXIV_SYSTEMS§9.7。root已非作者独核必要Source/owner并授原Source作者Action representation两段；仅progress×scalar/mask接口，保soft/hard command/physical三层、CE非时序、overwrite成功反退/冲突/完整费。本人写后局部自检；root已实际完整读新增、完整直接两侧及本人注，非writer POST通过、窄位释放，本注仅行政同步，不授DAY/实现/复现。

- `SF-2026-ARXIV-2610-22496` — Daily2026-10-20窗Oct19；3+2+2=7，exact-v1 §3–5/6、8–10.2、13及14必要实机安全反侧见ARXIV_SYSTEMS§9.8。root已非作者实际必要Source/owner独核，授原Source作者skill handoff两段；仅探索→可执行程序/条件/Unsure与冻结新scene测试，保agent-in-loop分母、真实collision/resume/四次clean及探索全费，不授零先验/安全。本人写后局部自检；root已实际完整读新增、完整直接两侧及本人注，非writer POST通过、窄位释放，本注仅行政同步，不授DAY/实现/复现。

- `SF-2026-ARXIV-2610-23769` — Daily2026-10-20窗Oct19；3+2+2=7，exact-v1 III–V/关键graph消融与可达性反侧见ARXIV_SYSTEMS§9.9。root已非作者实际必要Source/owner独核，授原Source作者Evaluation progress两段；只采跨trajectory图剩余cost取代时间单调标签，保视觉邻近非可达保证/false-positive、reward差分非policy invariance与完整费。本人写后局部自检；root已实际完整读新增、完整直接两侧及本人注，非writer POST通过、窄位释放，本注仅行政同步，不授DAY/实现/复现。

- `SF-2026-ARXIV-2610-22556` — Daily2026-10-20窗Oct19；2+2+2=6，exact-v1 §3.1–3.7/4.2/4.3.1–4.3.4/5/B.1必要域由oct20_author_resume非Source作者实际独核。只采overlap因果surprise→novelty准入→实际写入/二次query；保visualfeature非纯action、监督detector与部署规则分责、cue保留非task成功、offline真机/漏短事件/训练整batch第二pass与全费。现有predictive write-before-loss/episode memory/read gate实际比较，新两段补具体写门机制；root授窄位，本人已实际完整顺读新增、直接两侧及本人注，root已实际非writer完整读新增、直接两侧及本人注，POST通过、窄位释放，未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2610-23334` — Daily2026-10-20窗Oct19；2+2+2=6，exact-v1 §3.1/Algorithm1/3.4–3.5/4.1/5.5/C必要域由oct20_author_resume非Source作者独核。仅采semantic boundary下成功prefix/局部bootstrap和异步instance/freshness，保五任务不同target混杂、recorded-vs-generated候选、融合/物理完成未保证及全费。与本章timeout/liveness value及skill readiness实际比较，最小两段新增；root授窄位，本人已实际完整顺读新增、直接两侧及本人注，root已实际非writer完整读新增、直接两侧及本人注，POST通过、窄位释放，不授DAY/实现/复现。

- `SF-2026-ARXIV-2610-23018` — Daily2026-10-20窗Oct19；2+2+2=6，exact-v1 §3/4.1–4.2/5–7必要域非Source作者实际独核。只采local action ownership/三功能接口架构重实例化；保All-off分布移位、弱耦合近持平/Arch4低成功、同构fixed-role/网络成本未验与全费。实际比较本章leader/follower与协同消息，最小两段新增；root授窄位，本人已实际完整顺读新增、直接两侧及本人注，root已实际非writer完整读新增、直接两侧及本人注，POST通过、窄位释放，不授DAY/实现/复现。

- `SF-2026-ARXIV-2610-22951` — Daily2026-10-20窗Oct19；2+2+2=6，exact-v1 III-B/C/IV-A1/A3/B/V必要域非Source作者实际独核。只采单query条件压缩/FiLM跨denoise复用与expert资源取舍；保prefix更慢/size混杂/Transformer更快、三seed与partial-credit真机/不同硬件、未测组合及全费。当前latency/视觉token压缩/stream cache具体覆盖比较，最小两段新增；root授窄位，本人已实际完整顺读新增、直接两侧及本人注，root已实际非writer完整读新增、直接两侧及本人注，POST通过、窄位释放，不授DAY/实现/复现。

- `SF-2026-ARXIV-2610-23378` — Daily2026-10-20窗Oct19；exact-v1 III-A–D/IV-A–C/V必要，3+2+2=7。root作者必要域经oct20_author_resume非作者实际独核，当前主动视角/两head训练完整邻接已读；仅AP终点→alignment/成功replay→训练continuation接口，保feasibility筛选/非分布相等、原初态持平/有限实机与全费，不授最优观察/安全。root已授Ch26窄新增，oct20_author_resume实际写两段并顺读新增/两完整侧/本人注；root已实际完整新增/直接两侧/本人注非writer POST通过，指定Ch26窄位释放。未核代码/图像/复现，不授DAY。

- `SF-2026-ARXIV-2610-22576` — Daily2026-10-20窗Oct19；exact-v1 §2–6/主要控制与限制，2+2+2=6。root作者必要域经oct20_author_resume非作者实际独核，当前语言/视觉velocity差分及后续适配邻接已读；仅成功rollout本体分类器密度比→冻结采样修正，保目标数据/pose混杂、clamp/cap启发式、锁腕/规则/holdout反侧及未测完整延迟/全费。root已授Ch26窄新增，oct20_author_resume实际写两段并顺读新增/两完整侧/本人注；root已实际完整新增/直接两侧/本人注非writer POST通过，指定Ch26窄位释放。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2605-16871` — Daily2026-05-20补May19；[exact-v1](https://arxiv.org/html/2605.16871v1) III–V/TablesI–III必要域，2+2+2=6。task/subgoal同时供action/ongoing head、示范末帧0/其余1与p<.2推进；保分段/整task训练人口、sim top3选择、oracle masks/affordance、sensor与HRI/faithfulness未证及全费，未复现。必要Source与具体owner/逐字PRE经独立reader通过；root已协调保存指定正文与本注，非writer R29已实际完整新增/直接两侧/本人注POST通过，指定窄位生效释放，非DAY。

- `SF-2026-ARXIV-2605-15735` — Daily05-16补May15官方Seed1625公告，不作arxiv May15；后到exactv1§3/4/T2、§8/11–12必要域，2+1+2=5/生成Dorsal+未来帧辅助的具体替代接口深入。保无梯度隔离、gen-only非优、winner-only retention、底座/配套混杂、语义退步、实机小样本及16B/1500vs1300ms反侧；不采95%普遍保持/attention因果/零费/实时安全，未核实现/复现。root R9必要Source有效层复用，actual owner/A20逐字PRE独核通过并授本段与本人注；真实新增、完整直接两侧与本人注经root R12非writer POST通过，计本日第5整合、窄位释放，不授日级完成。

- `SF-2026-ARXIV-2605-12369` — Daily05-14补May13；exactv1 III–VI/C/D/F/G/J/L/M/P/Q必要，2+1+2=5，action旁路headfactor/KV入口gap深入。保soft概率非accuracy/heatmap非因果、人工与DA3全费、语言/单head反退、受限shift/20trial与执行时钟分责；不授training-free/安全/实时，未核实现/复现。root实际Source/date/owner/PRE通过授窄位；保存完整局部self-read，root非writer实际完整新增/直接完整两侧/本人注POST通过并释放本窄位；仅行政同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-12167` — Daily05-14补May13；exactv1 §3–5/A1–3/A5及A6必要反侧，2+1+2=5，onlineimaginedfuture→specializedIDM mixture/actionhead gap深入。保代理非实测/非因果、容量预算/表与attempt人口、真机π.5反侧、wrongfuture/纠错失败、module sum非总latency及全费；不授可执行latent/安全/真实deadline，未核实现/复现。root实际Source/date/owner/PRE通过授窄位；保存完整局部self-read，root非writer实际完整新增/直接完整两侧/本人注POST通过并释放本窄位；仅行政同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-11479` — Daily05-14补May13；exactv1 IV–VII/A–C必要，2+1+2=5，timeout-anchor进度value/falseoptimism具体gap深入。保目标终端边界与steps-to-go未闭、tabular/NN分责、success子轨迹/failure人口不并、representationalias与failuremetric反退、5seed/三case/全费；不采完整Bellman配方/真实liveness/安全，未核实现/复现。root必要Source窄域/actual owner/A17.1逐字PRE已通过并授本单段/独立marker/本人注窄位；作者已保存；root已实际非writer完整新增/直接完整两侧/本人注POST通过，窄位释放；本注只同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-11567` — Daily05-14补May13；exactv1 §3–6/A必要，2+1+2=5，双context自重解/连续prefix具体gap深入。保Alg1非Eq11末项捷径、空prefix未闭、kinematic/自一致非truth、K/2H batch与T7复算成本反侧、实机小trial/精度遮挡失败；不授常数work/净加速/安全，未核代码/复现。root实际Source/date/owner/A18逐字PRE已通过并授本单段/独立marker/本人注窄位；作者已保存；root已实际非writer完整新增/直接完整两侧/本人注POST通过，窄位释放；本注只同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-11459` — Daily05-14补May13；exactv1 §3–4/A1.1/1.4/1.6/A4/G1必要，2+1+2=5，motion-conditioned pace/path与horizon分责具体gap深入。保clamp/非零Δp/准静态可行域、oraclevelocity与realizedTCP、模拟pick/真实tracker未验、async基线不忠实/切片反退和全费；不采通用closedform/horizon recipe/稳定安全，未核实现/复现。root实际Source/date/owner/A16逐字PRE通过并授本单段/独立marker/本人注窄位；作者已保存；root实际非writer完整新增/完整直接两侧/本人注POST通过并释放窄位，本注只行政同步，不授DAY。

- `SF-2026-ARXIV-2605-13403` — Daily2026-05-15补May14；[exact-v1](https://arxiv.org/html/2605.13403v1)§3.1–3.3/4.1–4.5 T2–4/AppA必要域，2+2+3=7。仅采SoftVQ/SVD-SO(n)/zI-anchor非加性triplet与joint-mask分责，保proxy非无泄漏证明、SOalone边际差额、LARY*反退/H20 79>61ms及全费；不采pair-frame完整部署recipe、真实几何或执行保证，未核artifact/复现。

- `SF-2026-ARXIV-2605-07931` — Daily2026-05-12补May11；[exact-v1](https://arxiv.org/html/2605.07931v1)reader实际必要§4–6/T1–8/D/F/H复用，2+2+2=6，future每frame/view单token与joint latent/action flow差额深入。保原视觉encoder、fixed融合权重、配置/表文冲突、PCA非因果、有限真机与全ODE/teacher费用，不授全token无损/收益rank/安全/SLO。未核实现/复现；reader实际owner/逐字PRE及root窄授后按原稿保存，待实际非writer POST；不授DAY。 截至本轮后续有效结论：本项独立reader已实际完整新增/直接两侧/本人注非writer POST通过，root已接纳并释放指定窄位；此前“待”仅过程时态，本次纯行政同步、不重Source/正文、不预授DAY。

- `SF-2026-ARXIV-2605-09948` — Daily2026-05-13补May12；exact-v1 §3/4.1–4.3/A5必要，2+2+2=6。只sharedloop/relativeactionlosshead与argmax/earlystop分账，不采真实successprobability/normalconfidence/实机或普遍加速；保mass≤1、任务反退与全费。未核实现/复现；rootR12必要Source通过，逐字PRE/窄写许可已通过，正文/marker/本人注真实保存并作者完整局部顺读；root R17非作者实际POST通过，窄位释放。 本次仅同步已成事实，不重写机制或认证实现/复现、全覆盖或整日Gate。

- Daily2026-05-09补May08：2605.06222v1§3–4/A.1，5分Source R15通过；只采realobs对照planfuture的小verifier/replan，保0.5配置非safety、corruption非完整失败真值、cache依赖/训练chunk混杂与真机成本反退。未核实现/复现；唯一MULTIMODAL-EMBODIED-VLA。

- `SF-2026-ARXIV-2605-03452` — Daily2026-05-07补May06；[BifrostUMI exact-v1](https://arxiv.org/html/2605.03452v1)III-C/III-D、IV必要域，2+2+2=6。仅竖向尺度/显式root-joints reference/独立dynamic tracker分工；保两场景定性、无消融/分母、不可达/支撑与全费用，不回填当前五场景。未核实现或复现。

- `SF-2026-ARXIV-2605-03846` — Daily2026-05-07补May06；[SigLoMa exact-v1](https://arxiv.org/html/2605.03846v1)§3.2–3.4/§4/Table1/§5.1必要域，2+2+2=6。仅sim surface→可见pixel测度的weighted-PCA桥与观测/高频预测分责；保无weight单因素消融、局部/平面、TCN反退、3×10实机及外部VLM API/全费用，不授对齐必成、teleop等效或安全。未核artifact或复现。

- `SF-2026-ARXIV-2605-00667` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00667v1)§III–VI/slack消元、dual target、理论假设/结论与SAC必要消融，2+2+2=6。仅函数目标回归/augmented罚项分工，保拟合/critic/支持域与全费，不采凸精确空间到非凸SAC保证、L2到全state可行或ρ cap安全。may05_source_tail必要Source/date/owner/PRE，root C23实际核完整局部并授此单段/本人注；已保存并自读完整局部，root C25实际正文/完整局部/本人注POST通过，窄lease释放，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2605-00787` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00787v1)，2+1+2=5，具体owner差额深入。reader R28实际必要Source/date/直接反侧；root C13实际owner完整局部邻接/逐字PRE通过，授本单段及本人注。采用限制和全部费用近正文，不授普遍理论/性能/安全；作者已保存，root C15非writer实际正文/完整局部邻接及本人注POST通过、窄lease释放，不预签DAY，未核实现/复现。

- `SF-2026-ARXIV-2605-00623` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00623v1)§3–5/Eq6–16/Algorithm1及必要反侧，2+2+2=6。仅scalar-energy保守score/条件softQ梯度/同state比较，保offset/finite-noise与全部费，不采即时reward恢复、Eq16 transition/PBRS或普遍OOD保证。may05_source_tail实际Source/date/owner/PRE，root实际核指定单段并授窄位；正文及本人注已保存/完整邻接自读，root已实际正文/完整邻接/本人注POST通过、窄lease释放，未核实现/复现，不预授DAY。

- `SF-2026-ARXIV-2604-28197` — Daily2026-05-02补May1；v1§3/4/A1/A4/B1–7必要层，2+2+2=6，history只扩guard差额深入。保sim回放/event分母、ρ非概率、base/max封顶与phase中断约束、遮挡/同步/全费，不授真实碰撞率/通用安全/低风险缩保护；未核artifact/复现。R75/R76非writer必要Source/actual owner/逐字PRE通过，root仅授本单段+本人注窄lease，作者已实际保存，R77非writer实际正文/完整邻接/本人注POST通过，root接纳并释放窄lease；本注仅行政同步并读回，不授DAY。

- `SF-2026-ARXIV-2604-27224` — May02补May1，v1III–V/T5–6必要层，2+2+2=6，desired tactile与辅助预测/低层消费差额深入；保P2/P3持平、真实输出频率/果物定性和全费，不采通用无损或安全。未核实现/复现；reader R72必要Source/owner/逐字PRE通过，root窄写本人段与note，reader R74实际新增正文、完整邻接与本人note POST通过；root仅行政同步并释放窄lease，不授DAY。

- `SF-2026-ARXIV-2604-27411` — Daily2026-05-02补May1；v1§3–5/附A，2+2+2=6，检测/家族路由/残差监督与闭环反侧深入；保manual routes、ID非等价及gear反退，不授未知分类不可能或实机安全；未核artifact/复现。R67非writer实际必要Source/owner/逐字PRE通过，root仅授本单段+本人注窄lease，作者已实际保存，R69非writer实际正文/完整邻接/本人注POST通过，root接纳并释放窄lease；本注仅行政同步并读回，不授DAY。

- `SF-2026-ARXIV-2604-27792` — Daily2026-05-02补May1；v1§2–4/T1–8，2+2+2=6，连续joint-prefix后partialfuture冻结/KV与action-only差额深入。保冻结近似、累计stack非孤立因果、retry分母/多维反退与延迟估计，未核artifact/复现。R64非writer必要Source/实际owner/逐字PRE通过，root仅授本单段+本人注窄lease，作者已实际保存并读回，R68非writer实际正文/完整邻接/本人注POST通过，root接纳并释放窄lease；本注仅行政同步并读回，不授DAY。

- `SF-2026-ARXIV-2604-27711` — Daily2026-05-02补May1；v1§2–4，2+1+2=5，retarget平滑/目标几何保真分验具体差额深入。保定性case/支撑台补偿、open-loop/离线全费，不授pipeline普适优胜/scene-aware已实现或物理安全；未核artifact/复现。R61非writer必要Source/actual owner/逐字PRE通过，root仅授本单段+本人注窄lease，作者已实际保存，R62非writer实际正文/完整邻接/本人注POST通过，root接纳并释放窄lease；本注仅行政同步并读回，不授DAY。

- `SF-2026-ARXIV-2604-27472` — Daily2026-05-02补May1；v1§2–4/6及B，2+2+2=6，shared-goal多positive时间soft-target与role mask差额深入。保matched ablation/反退、singletrace与定性恢复边界，occupancy不等ever-hit、不授Theorem1全域校准或物理安全；未核artifact/复现。R50非writer实际Source/owner/逐字PRE通过，root仅授此单段+本人注窄lease，作者已真实保存并读回，R51非writer实际正文/完整邻接/本人注actualPOST通过，root接纳并释放窄lease；本注仅行政同步，不授DAY。

- `SF-2026-ARXIV-2604-22229` — Daily2026-04-28补Apr27；2+1+2=5，v1§3～6/AppA/C必要；nearestcandidate重新分配模仿责任，singlelatenttest非bestofK、共享θ连带改变其他候选，C.1 E[min]跳步不采globalnoncollapse保证，K调参与固定K反退近文。reader必要Source/date/实际owner与修后逐字PRE通过，root授指定单段+本人注窄lease；作者已保存并顺读完整邻接，reader实际非writer正文/完整两侧/本人注POST已通过，root接纳释放指定窄lease；作者仅行政同步本注并实际读回。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-23609` — Daily2026-04-29补Apr28自然日；[exact-v1](https://arxiv.org/html/2604.23609v1)IV-A–E/V-D/VI与必要App假设，2+2+2=6，具体双时钟接口差额深入。只采用diffusion生成起始动作后fresh-observation streamingflow，不采用完整稳定定理；root必要Source/actual owner/逐字PRE通过；root非writer实际新增正文、完整前后邻接与本人注POST通过，指定窄lease释放，作者仅同步已发生行政状态。收缩额外假设/费用/退路近文，未核实现/复现，不授DAY。
- `SF-2026-ARXIV-2604-24182` — Daily2026-04-29补Apr28自然日；[exact-v1](https://arxiv.org/html/2604.24182v1)III-B–D/IV-A–C/E必要机制/对照，2+2+2=6，具体检索参考接口深入。只采用成功轨迹futurechunk经L1top4注入denoiser，不授当前合法性/无泄漏/不变VQA；root必要Source/actual owner/逐字PRE通过；root非writer实际新增正文、完整前后邻接与本人注POST通过，指定窄lease释放，作者仅同步已发生行政状态。缺失队列身份与全费/退路近文，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-21363` — Daily2026-04-25补Apr24；[exact-v1](https://arxiv.org/html/2604.21363v1) A26必要机制/主控/直接反侧，2+2+2=6。具体owner差额深入；有限接口/代理非物理真值、全费与回退近文，不授唯一因果、安全或生产保证。root非作者actualSource/date/owner/逐字PRE通过授本两段＋本人注窄lease；作者已保存，root非writer已实际顺读新正文、完整两侧及本人注并核限定diff，POST通过、窄lease释放；作者仅行政同步并实际读回；未核代码/复现，不授DAY。

- SF-2026-ARXIV-2604-19734 — Daily2026-04-23补Apr22；[UniT exact-v1](https://arxiv.org/html/2604.19734v1#S3) §3–4/§5.1–5.4/Conclusion，2+2+2=6，为共享码训练target与VLA/WM不同consumer缺口深入。保离散fusion辅助target≠flow action实际解码、WM continuous prequant branch、human额外27,419/robot适配及sim/实机与FVD反侧，不授physical等价/全零数据或物理安全。root必要Source/date/actual owner/逐字PRE通过，按指定窄lease写本人两段及本注；root非作者实际正文/完整邻接/本人注POST通过，指定窄lease释放；作者仅行政同步并读回，未核artifact/复现，不授DAY。

- SF-2026-ARXIV-2604-19536 — Daily2026-04-23补Apr22；[LiveVLN exact-v1](https://arxiv.org/html/2604.19536v1#S3) III–IV/Alg1/Eq4–9/TablesI–III/Discussion，2+2+2=6，为committed guard/revisable tail与wallclock handoff接口差额深入。保EMA估计/validated one-step backup否则STOP、实机固定2actions、有限40runs/平均jitter与模拟反退，不授同动作预算唯一因果/碰撞或最坏时限。root必要Source/date/实际owner/逐字PRE通过，按窄lease保存本人两段及本注；root非作者真实正文/完整邻接/本人注POST通过，指定窄lease释放；作者仅行政同步并读回，未核artifact/复现，不授DAY。

- SF-2026-ARXIV-2604-19011 — Daily2026-04-23补Apr22；[exact-v1](https://arxiv.org/html/2604.19011v1) §3/Eq7–11/Alg1–2、§4.1–4.5/Fig2c及§5，2+1+2=5，为solver反馈gain→逐去噪导数监督接口缺口深入。保已知动力学、训练约2倍/交替双求解、policy加solver总费和碰撞未验，不采20×完整加速或真实安全。root必要Source、自然日资格与逐字PRE通过，按指定窄lease写入；root实际正文/完整邻接/本人注非作者POST已通过，指定窄lease已释放；作者仅行政同步并读回，未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-03540` — Daily2026-04-08补Apr07自然日；[exact-v1](https://arxiv.org/html/2604.03540v1) IV-A–C/V-A–E/Eq6–17/T1–3。2+2+2=6，one-step隐变量joint conditional ratio与executed-prefix credit具体差额深化；保stop-gradient总导数/非边际density、去噪声另验、45/60与55%反侧、全部数据/多hypothesis/训练及真实交互费用和原policy/controller回退。supp_apr08_reader实际Source/date/唯一owner/完整局部/逐字PRE通过，root授窄锁，reader已实际新正文与完整旧邻接POST通过；本注同步已非writer实际读回通过、作者同步后再实际读回，不授整日或实现/复现。

- `SF-2026-ARXIV-2610-13732` — Daily2026-10-13，窗10-12；[exact-v1](https://arxiv.org/html/2610.13732v1)必要位置与actual-owner差额见[本日模型证据](../../papers/2026/10/_sources/daily-20261013/model-evidence.md)。today_models准备必要Source/逐字PRE，经root独立定点通过授本局部及本人末注窄锁后最小写入；仅采用正文continuous posterior/同flow expert换target、VQ仅LAM对照、本体对齐及camera motion限制。root已实际顺读正文、完整邻接及本注，nonwriter POST通过，本family验证完成，不授DAY，未核代码/复现或生产SLO。

- `SF-2026-ARXIV-2610-13740` — Daily2026-10-13，窗10-12；[exact-v1](https://arxiv.org/html/2610.13740v1)必要位置与actual-owner差额见[本日模型证据](../../papers/2026/10/_sources/daily-20261013/model-evidence.md)。today_models准备必要Source/逐字PRE，经root独立定点通过授本局部及本人末注窄锁后最小写入；仅采用正文zero-padding softmax mass、非组合pruning/layout迁移、Long/texture反侧与open-loop chunk。root已实际读核完整正文/邻接/本注的事实边界，并核将本段完整迁至单向action-only接口后、future-condition前的衔接，最后迁移nonwriter POST通过，Ch26窄锁释放，不授DAY，未核代码/复现或生产SLO。

- `SF-2026-ARXIV-2610-13929` — Daily2026-10-13，窗10-12；[exact-v1](https://arxiv.org/html/2610.13929v1)必要位置与actual-owner差额见[本日模型证据](../../papers/2026/10/_sources/daily-20261013/model-evidence.md)。today_models准备必要Source/逐字PRE，经root独立定点通过授本局部及本人末注窄锁后最小写入；仅采用正文capture/execution time分责、fixed action rate、randomization反退与真实deadline边界。root已实际顺读正文、完整邻接及本注，nonwriter POST通过，本family验证完成，不授DAY，未核代码/复现或生产SLO。

- `SF-2026-ARXIV-2610-13516` — Daily2026-10-13，窗10-12；[exact-v1](https://arxiv.org/html/2610.13516v1)必要位置与actual-owner差额见[本日模型证据](../../papers/2026/10/_sources/daily-20261013/model-evidence.md)。today_models准备必要Source/逐字PRE，经root独立定点通过授本局部及本人末注窄锁后最小写入；仅采用正文完整state replay/remaining deadline、操作value非AUROC、恢复反伤与falsealarm renewal成本。root已实际顺读正文、完整邻接及本注，nonwriter POST通过，本family验证完成，不授DAY，未核代码/复现或生产SLO。

- `SF-2026-ARXIV-2603-25406` — [MMaDA-VLA exact-v1](https://arxiv.org/html/2603.25406v1) §3–5/Eq1–5/T1–5；仅same-round partial-goal/action消费与跨modality方向。保无预训消融/主结果人口、近似缓存/配置口径、视觉/实机failure及全费；不采无模态顺序、全精确cache、唯一因果/physics或controlSLO，未核artifact/图像/复现。

- `SF-2026-ARXIV-2603-24941` — [TIES exact-v1](https://arxiv.org/html/2603.24941v1) §3–6/Alg1/T1–2及Limitations；仅attention选择方向的任务反转、rank sensor与受限混合选择接口。保模拟任务反退、目标校准/诊断与触发费用；不采因果locking、完整Interpolation/阈值recipe、全净加速或真实安全，未核artifact/复现。

- `SF-2026-ARXIV-2603-12730` — Daily `2026-03-17`补03/16自然日；[AnchorVLA4D exact-v1](https://arxiv.org/html/2603.12730v1) III–VI/Eq1/TableI–V，2+1+2=5，固定历史原图输入与当前belief/freshness差额深入。冻结图像geometry prior非新测量、stale-anchor/更多近帧反退、采样步/实机预算混杂、频率身份与未验刷新/全费用/短horizon回退近文；未核artifact/复现，不授普遍收益或安全。

- `SF-2026-ARXIV-2603-12665` — Daily `2026-03-17`补03/16自然日；[TacVLA exact-v1](https://arxiv.org/html/2603.12665v1) III-A–C/IV-A–E/TablesII–III/V，2+1+2=5，当前contact参与固定prefix接口及安全反侧深入。resume_mar17必要Source/actual owner/两段逐字PRE经resume_review17_18独核通过，root授本两段/本人注窄锁落实。固定token topology的attention mask+embedding归零非token删除/免费forward，持续触觉输入Task3反退、3DDP表数字冲突不照录、二元低分辨率短horizon/全费与controller回退近文；非writer resume_review17_18实际顺读Ch26 423–451完整局部邻接及1597–1610本人1603/邻注，逐字回对已核PRE/有效必要Source，局部actualPOST通过；本次唯一注同步后最终定点回读待核，不授DAY、普遍鲁棒/安全、artifact核验或复现。

- `SF-2026-ARXIV-2603-12510` — Daily `2026-03-17`补03/16自然日；[exact-v1](https://arxiv.org/html/2603.12510v1) III–VII/Eq1–2/TableII–V，2+2+2=6，competence边缘variance目标/style archive具体差额及安全反侧深入。supp_mar17必要Source由resume_review17_18实际原证/actualCh26差额/逐字PRE独核通过，resume_mar17按root本两段与本人注窄锁落实。G=9/G+1记号不一致不采精确搜索分配recipe；同任务语义非style真值、原指令与部分任务反退、完整搜索/训练成本和独立controller回退近文。非writer resume_review17_18实际Ch26 957–988完整局部邻接及1596–1602本人1599注回对已核PRE/必要Source，局部POST通过；更新本人注后最终定点回读待核，不授DAY、安全、artifact核验或复现。

- `SF-2026-ARXIV-2603-12553` — Daily `2026-03-17`补03/16自然日；[exact-v1](https://arxiv.org/html/2603.12553v1) §3.1–3.3/4.1–4.4/B.3/C.1–C.3，2+2+2=6，运动proxy选视觉目标→同backbone转action-only差额深入。supp_mar17必要Source与actual owner/逐字PRE经review_mar17_18正式独核通过，resume_mar17有效复用，root授本两段及本人注窄锁后实际写入。事件proxy非contact真值、离线过滤/两阶段费用、short-history与hinge反侧和旧路径回退近文；resume_review17_18非writer实际顺读437–475完整局部与1590–1602本人及邻注、回对已核必要Source/逐字PRE，局部actualPOST通过；更新本人注后resume_review17_18实际最终定点回读局部通过/root释放窄锁，不授DAY、安全、artifact核验或复现。

- `SF-2026-ARXIV-2603-10712` — Daily 补查 `2026-03-13`；[FutureVLA exact-v1](https://arxiv.org/html/2603.10712v1) §3.1–3.2/AppA1–2、必要完整Tables4/5/13与接触任务限制。mar13_supplement准备，mar13_admission_review实际必要Source/5分/具体owner差额及三处PRE准确化通过；root实际回上述机制/公式及直接消融，并顺读action-facing latent完整局部后仅新增两段。两路是监督目标分工，不是梯度或因果隔离；T5双监督本已提高，JVG整包不是scalar gate独立因果，精确Eq1/5 recipe资格不采用。未来特权、训练/后训成本、接触反馈与原policy回退近正文；root仅将“支付监督分工”改为“划分监督职责”并去多余空格/给架构描述加引号，未改变技术命题。非writer mar13_admission_review实际顺读新增、完整forward/inverse与导航邻接及本人末注，并回对必要原证，POST通过；root核回执和当前正文后释放本项窄锁，不授DAY、全部像素、代码实现或复现。

- `SF-2026-ARXIV-2603-10682` — Daily 补查 `2026-03-13`；[OnFly exact-v1](https://arxiv.org/html/2603.10682v1) §III/IV-A–D/Eq1、完整 Tables II–IV 与仿真/实机评价范围。mar13_supplement 准备 Source/逐字 PRE，root 实际核双分支、独立 KV、keyframe 更新顺序、局部几何/控制和直接反侧，顺读 Fast-Slow/AR-VLA/Action Chunk 局部后窄写两段，1+2+2=5、具体接口缺口必要深入。只保留最终真实 prefix 复用资格；分支平均时延、OSR/SR 和实机展示不合成为控制 deadline 或安全证明。非 writer mar13_supplement 实际顺读新增、完整邻接与本人末注并回对原证，POST通过；root 核回执、实际正文并修正本注节号后释放本项窄锁，不授 DAY。

- `SF-2026-ARXIV-2603-12193` — Daily 补查 `2026-03-14`；[SaPaVe exact-v1](https://arxiv.org/html/2603.12193v1) §3、必要 Appendix E/G、完整 Tables 2/3/5 与 paired-view 训练限制。mar14_supplement 准备 Source/PRE，root 实际核 camera/body 末端分头、两阶段冻结范围、geometry 条件与反侧，并顺读主动视角/真实与虚拟取证局部，2+1+2=5、具体训练接口缺口必要深入。固定底座可见不等可达，局部成功率不授安全/全局导航；非 writer mar14_supplement 实际顺读新增、完整邻接与本人末注并回对原证，POST通过，root 核回执与当前正文后释放本项窄锁，不授 DAY。

- `SF-2026-ARXIV-2603-10675` — Daily补查 `2026-03-13`；[Cybo-Waiter exact-v1](https://arxiv.org/html/2603.10675v1) III-A–E/Eq4–6、IV完整Tables I–II与JSON条件接口，1+2+2=5。mar13_supplement准备必要Source/逐字PRE，root非准备者实际回原件、完整SkillSchema/ActionPrecondition及next-skill契约局部，核具体Ready/Done连续谓词与失败反馈/预算化remaining plan差额后仅窄写两段。组合消融不识别各模块独立效应，连续错误观测不等真值，参数/unknown与语义引用、controller及全费用/物理安全界限近文；未核artifact、视频、全部图像或复现。非writer mar13_supplement 实际顺读新增两段、完整局部邻接与本人末注并回对原证，POST通过；root实际核回执及当前正文后释放局部锁，不授DAY。

- `SF-2026-ARXIV-2603-10422` — Daily补查 `2026-03-13`；[World2Act exact-v1](https://arxiv.org/html/2603.10422v1) §3/4、主Table2、必要B/S2–3/S5与D失败，2+2+2=6。root非准备者实际必要Source、完整MVISTA/WAM与Ch25表示交接/PRE通过后窄写两段；非writer mar13_supplement 实际顺读新增、完整邻接与本注并回对原证，POST通过，root核回执和实际正文后释放本局部锁，不授DAY。生成latent作Stage1目标、冻结bridge与真实rollout的residual更新分责；数量匹配非语义、Long反退、想象成功但未抓稳、额外全部训练及单动作时间非闭环近文，不授latent免幻觉、exact环境梯度、行为无损或物理安全。未核artifact、全部图像点值/视频或复现。

- `SF-2026-ARXIV-2603-11975` — 2026-03-14补查；[HomeSafe exact-v1](https://arxiv.org/html/2603.11975v1) §3.1–3.3/§4 Eq1–4、§5.1.2–3/5.4–5.5与D1–3必要原证。2+2+2=6，trigger绑定的慢查与Red-priority告警、识别/干预时刻分账具体差额深入；既有controller commit/safety envelope不改。HDR危险视频分母、EWP intent→impact不等PNR前deadline、两帧/触发窗/共同10FPS条件与三个实际停机反侧近文，不授mean offset抵消尾延迟、在线物理安全或全实施认证。root必要Source/actual owner提案与mar13_admission_review实际非准备者Source/评分/完整owner/PRE通过后root窄写两段；mar14_supplement非writer实际顺读新两段、完整Safety envelope至Dreaming邻接和本人末注，回对必要原证及D1–3，POST通过，root核回执并释放窄锁，不授DAY。未核artifact或复现。

- `SF-2026-ARXIV-2603-11558` — 2026-03-14补查；[RoboClaw exact-v1](https://arxiv.org/html/2603.11558v1) §3/Eq1–8、§4/Tables1–3与§5直接限制，1+2+2=5。采集learned reset塑造下一初态人口与部署forward恢复角色差额触发深入；不把reset当物理逆映射/撤销，也不把同VLM接口或固定human-demo预算当成功真值/完整匹配费用。root实际必要原件、公开日夹证、Ch26数据演进与fleet邻接及逐字PRE通过后窄写两段，保留原派生标签与人类观测采集交接。mar14_supplement作为非Books写入者实际顺读631–670、新653/655及本人末注，回核EAP、forward-only、reset反侧和§5，POST通过；root核回执并释放窄锁，不授DAY。未核artifact、图像点值、复现或物理安全实现。

- `SF-2026-ARXIV-2603-11219` — 2026-03-14补查；[Senna-2 exact-v1](https://arxiv.org/html/2603.11219v1) §3/Eq1–10、Tables1–5、A1 Stage2/3、A2 mapping及直接limitation。2+2+2=6，行为投影选择梯度与低层反向目标具体差额深入；一致样本Eq5零loss不等新强化更新，粗类别/unknown人口、stage3 FDE/F1反退、3DGS与真实道路、训练费用和edge异步cache界限近文。mar14_supplement必要Source/逐字提案与root实际原证/完整owner局部/PRE通过后root窄写两段；mar14_supplement真实顺读完整邻接、新两段及本人末注并回源，非writer POST通过，窄锁释放。未核artifact或复现，不授真实道路安全、无偏HRL或实时SLO，不授DAY。

- `SF-2026-ARXIV-2603-11653` — 2026-03-14 补查；[exact-v1](https://arxiv.org/html/2603.11653v1) §3–6、必要AppendixB/D/E。2+1+2=5，具体简单基线/指标差额深入；已预训练、先SFT非零任务与共享schema，NBT均值相抵、消融人口差异和额外交互成本近文。不采用on-policy固定π0KL、高维梯度必正交、免遗忘或物理安全保证。root必要Source与完整continual局部/PRE，mar14_supplement真实独立原证/owner/PRE通过后由root窄写；mar14_supplement实际顺读新增两段、完整局部和末注并回对必要原证，nonwriter POST通过，不授日级完成。未核代码或复現。

- `SF-2026-ARXIV-2603-10126` — 2026-03-13 补查；[AR-VLA exact-v1](https://arxiv.org/html/2603.10126v1) III–IV/TablesI–IV与必要Appendix/Fig6/8。只采用action FIFO/VL single-slot两生命周期、capture-time相对锚及自产history闭环验证；固定内容的RoPE性质不是fresh重算/物理安全保证，teacher-forcing低误差与history长度反退近正文。不同任务进度rubric不混成binary成功，forward时延不授真实deadline。mar13_supplement Source/两段提案、mar13_admission_review实际原证/owner/PRE、root原证和完整快慢接口局部通过后窄写；6分深入维持，mar13_admission_review 实际顺读新增与完整局部、本人末注并回对原证，非writer POST通过。未核代码或复现，不授日级完成。

- `SF-2026-ARXIV-2603-09292` — Daily2026-03-12补查；[exact-v1](https://arxiv.org/html/2603.09292v1)§3/4/AppD.2/E，2+2+2=6，预测异常消费者与成功示教构造退却policy具体差额深入。只采用条件分支，不授物理撤销/必可恢复状态；Table4约1pp与Spatial反退、10trial真机、物理卡住/plan-action不一致、标注模型与训练/重试费用近正文。4×RTX4090的2.08Hz非完整robotloop/SLO；precision/排队/尾延迟Not Disclosed，未核artifact或复现。root实际必要Source/actual owner与逐字PRE通过；作者实际正文/完整局部邻接及本注已顺读，root非写入者实际新568/570、553–600完整邻接及本注POST通过，窄锁释放，不授DAY。

- `SF-2026-ARXIV-2601-16046` — Daily `2026-01-24`补查；[DextER exact-v1](https://arxiv.org/html/2601.16046v1) §3/4.2/4.5、必要protocol与§5限制。2+2+2=6，contact-prefix动作条件差额深入；采用link/position先于grasp的可检查proposal、仿真FK非物理真值和真实controller分责。root实际必要原证及453–483 owner PRE通过授窄锁；作者实际正文/完整邻接/自身末注顺读，root非写入者实际457–478邻接与自身末注1502 POST通过，窄锁释放，不授日级。未核artifact/复现，未采用实机/实时安全保证。

- `SF-2026-ARXIV-2601-10930` — Daily `2026-01-20`增量；[ContactIntention exact-v1](https://arxiv.org/html/2601.10930v1) IV-B/C、V、VII-B/C、VIII与IX必要接口/对照/限制。2+2+2=6，hierarchical具体差额深入；实际discretecontact+w_pos/w_ori而非直接SE3，高层geometry/kinematics与已有低层contact dynamics分责。保留frame/reward混杂、RL步/控制步口径、pose/候选组合/本体参数费用与旧控制回退；不授通用VLA、安全或任意本体。root实际必要原证与hierarchical subgoal实际owner PRE通过、授窄锁；作者实际顺读完整邻接/本注，root实际顺读133–153与本注，POST通过、窄锁释放，不授日级。未核artifact或复现。

- `SF-2026-ARXIV-2601-05675` — Daily `2026-01-13` 增量；[CHDP exact-v1](https://arxiv.org/html/2601.05675v1) §4.1–4.3/5 Tables1–2；2+2+2=6，sequential latent→code→conditional continuous、sg/Q码字差额深入；双采样费用/纯仿真/配置反侧近文。jan10_books_audit必要原证/actual owner PRE通过、root授窄锁；作者完整邻接已顺读，root非Books写入者已实际读正文/完整邻接/自身末注，POST PASS；窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-23024` — Daily `2026-02-28`；[InCoM exact-v1](https://arxiv.org/html/2602.23024v1) §3.2–3.5/4/A，blocks27–57/62–81/89–101；2+1+2=5，具体dynamic scale与分路summary前向互条件/跨路sg差额深入；kinematic非intent、decoder混杂、simonly/不同输入人口、失败与完整费用近文。feb28_vla_last7非原packet作者实际必要原证/owner复核后窄写，正文/完整邻接/自身末注已顺读；root非写入者actual POST通过，未核实现/复现，不授日级完成。

- `SF-2026-ARXIV-2602-23205` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23205v1) §3–4/7、Tables2–3，blocks23–68/103；2+1+2=5，具体derived-motion坐标证据差额深入；dual tracking/3Djoint、单视图depth歧义，proxy/Vicon人口与jitter反侧、采集费/旧示教回退近文。feb28_vla_last7非原packet作者实际必要原证/owner复核后窄写，正文/完整邻接/自身末注已顺读；root非写入者actual POST通过，未核实现/复现，不授日级完成。

- `SF-2026-ARXIV-2602-23253` — Daily `2026-02-28`；[SPARR exact-v1](https://arxiv.org/html/2602.23253v1) III–IV/V、TablesI–II，blocks26–40/45–79；2+1+2=5，具体state-base proposal输入real-residual差额深入；GT+合成noise、base support、demo-update cycle反退/反光小孔与完整费用近文。feb28_vla_last7非原packet作者实际必要原证/owner复核后窄写，正文/完整邻接/自身末注已顺读；root非写入者actual POST通过，未核实现/复现，不授日级完成。

- `SF-2026-ARXIV-2602-22801` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22801v1) III–IV/Eqs4–6/Algorithm1/C2，blocks26–59/83–86/143–148；2+1+2=5，具体输出/积分loss差额深入：P正定条件、窗口detach非原完整梯度；ADE/comfort分验、成本与logged-neighbor边界近文。feb28_vla_last7非原packet作者实际必要原证/owner复核后窄写，正文/完整邻接/自身末注已顺读；root非写入者actual POST通过，未核artifact/复现，不授日级完成。

- `SF-2026-ARXIV-2602-22862` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22862v1) §3–4/A4、Tables2/4，blocks19–49/51–79/108–111；2+1+2=5，具体codec decoder接入grasp pose差额深入；cue/reconstruction捆绑、prior/latency、AnyGrasp反侧与数据/相机差异近文。feb28_vla_last7非原packet作者实际必要原证/owner复核后窄写，正文/完整邻接/自身末注已顺读；root非写入者actual POST通过，未核artifact/复现，不授日级完成。

- `SF-2026-ARXIV-2602-22663` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22663v1) IV-A–D/V、TablesIV/V/VII–X，blocks52–82/85–98；2+1+2=5，具体schema差额深入：direction/value与stop后操作分支；小样本、seen反侧、预训练VLM及训练费用相邻。feb28_vla_last7非原packet作者实际必要方法/评价/反侧与owner核验后窄写，未核artifact或复现；实际正文/完整邻接/自身末注已顺读，root非写入者actual POST通过，不授日级完成。

- `SF-2026-ARXIV-2602-22818` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22818v1) §3.4/E、Tables3/5，blocks52–58/97–99；2+1+2=5，具体异步质量人口差额深入：logical非network、cycle/episode/固定时间吞吐分验；timeout选择、queue条件与同步回退相邻。feb28_vla_last7非原packet作者必要原证/owner核验后窄写，未核实现或复现；实际正文/完整邻接/自身末注已顺读，root非写入者actual POST通过，不授日级完成。

- `SF-2026-ARXIV-2602-22733` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22733v1) §IV–V、blocks31–70/72–98，2+1+2=5；具体owner差额深入：image center/尺度变化与proprioception接口、CTDE权限；center-only sim/real反側、tracking/grasp分验、SAM2费用与几何回退。root非原prepared作者实际必要原证/当前owner复核并窄融正文，未遍历附件、未核artifact或复现；final_audit 非写入者已实际读取正文/完整邻接/自身末注，POST通过，不授日级完成。

- `SF-2026-ARXIV-2602-22896` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22896v1) §3–4、blocks21–59/61–76，2+2+2=6；具体owner差额深入：静态重要层+动态skip、post continuity失败执行前dense重算；自检非truth、质量反側与时延口径。root非原prepared作者实际必要原证/当前owner复核并窄融正文，未遍历附件、未核artifact或复现；final_audit 非写入者已实际读取正文/完整邻接/自身末注，POST通过，不授日级完成。

- `SF-2026-ARXIV-2602-22088`：[v1 III–V / interaction frame、mask、wrench 与反侧](https://arxiv.org/html/2602.22088v1)。绑定 regime-dependent 接口而非增加力输入；EEF 非 contact point、ill-posed/非塑性支持、wrench-only 与新对象退步保留，不授 50Hz deadline/45N 安全证书。非原 packet 作者必要原证/owner PRE 后窄写；root已实际顺读正文、完整邻接与自身末注，POST通过，未复现。

- `SF-2026-ARXIV-2602-22461` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22461v1) §3–5/action-conditioned flow与camera guidance；初始visible/softpenalty、复合success与三模型/标定费用。2+1+3=6，具体owner差额深入，限制与原分支回退近正文。root实际必要原源/owner PRE通过并授窄lease；作者正文/完整邻接/自身末注已顺读，root非作者已实际独读正文/完整邻接/自身末注POST通过，窄lease释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-22474` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22474v1) §3–5/§101/sequence CP set；world/narration先验、exchangeability、empty未披露、残差后重校准及真实费用。2+1+2=5，具体owner差额深入，限制与原分支回退近正文。root实际必要原源/owner PRE通过并授窄lease；作者正文/完整邻接/自身末注已顺读，root非作者已实际独读正文/完整邻接/自身末注POST通过，窄lease释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-21445` — Daily `2026-02-27`；[AutoHorizon exact-v1](https://arxiv.org/html/2602.21445v1) §3.1/3.4/4/6、固定/随机前缀对照与有限实机。2+2+3=7，预测p/执行e与无需额外rollout的attention提案深入；integer tie、完整预测/重规划成本、attention非真值及stage-solve≠任务/安全近正文。root必要原源/actual owner PRE及实际正文/完整邻接/自身末注非作者POST通过，窄锁释放。未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-12532` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12532v1) III/Eqs5–7、VIB/annealing、IV必要反侧。2+1+2=5，具体训练通道分责深入；entropy dominance 原推导隔离，contact/VIB经验接口独立保留，force-only/恒定VIB缺口与torque/control成本近正文。root必要原源/反例/actual owner PRE通过并授一段窄锁；作者已顺读正文/完整邻接；root非作者实际正文/完整邻接及末注POST通过，窄锁已释放。未运行artifact或复现，非日级Gate。

- `SF-2026-ARXIV-2602-14577` — Daily `2026-02-18`；[DriveFine exact-v1](https://arxiv.org/html/2602.14577v1) §3.1/3.2、§4及必要 NAVSIM版本/预算反侧。2+1+2=5，masked/all-token监督与shared/tail梯度边界具体差额深入；generator仍改shared，非整体冻结/无遗忘，simulator修订/完整loop成本与物理安全边界近正文。root必要原源/actual owner PRE通过并授窄锁；实际正文/完整邻接/本末注经root非作者POST通过，锁释放。未核代码或复现，非日级Gate。

- `SF-2026-ARXIV-2602-13476` — Daily `2026-02-18`；[AsyncVLA exact-v1](https://arxiv.org/html/2602.13476v1) §III–IV/Eqs1–2/Alg1、必要§V–VII。2+2+2=6，旧 latent/producer 原图/current observation 配对的具体差额深入；stage1冻结冲突不采用。Orin30W/RTX4090、WiFi .28–6s/人工delay .2/2/5s、20pose/12language場景、pose .85/.45与language .75/.83保留；不授timestamp freshness或导航普适安全。回退为我们的系统要求。root必要源/actual owner PRE通过；root实际正文、完整邻接与末注非作者POST通过，锁释放。未核代码/复现，非日级Gate。

- `SF-2026-ARXIV-2602-12734` — Daily `2026-02-17`；[Real2Gen exact-v1](https://arxiv.org/html/2602.12734v1) III-B/IV-C/D。2+1+2=5，具体 owner gap 受影响深入，仅采用 non-identical semantic mesh→RGBD7DoF→simasset消费接口，预算、反侧及回退近正文；不授 joint 语义、普遍质量/物理或完整约束保证。root 必要原源/actual owner PRE通过并授窄锁；root 已实际核正文/完整邻接与本末注，非作者 POST 通过，窄锁释放。未核代码或复现，日级未验。

- `SF-2026-ARXIV-2602-10983` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.10983v1) IV-B L159/161–162、TableI与必要配置/limitations。2+1+2=5，goal/stage/ground-truth target-padding接口差额深入；zero-pad不改写为loss mask，next-goal同步relabel避免旧padding，不授真实停止、单组件因果或普遍world-model物理保证。root实际必要原源/current owner PRE通过授Ch26窄锁；实际两段正文、前后邻接与末注已由root非作者POST通过，窄锁释放，日级未授；未核代码或复现。

- `SF-2026-ARXIV-2601-05248` — Daily `2026-01-10`；[LaST0 exact-v1](https://arxiv.org/html/2601.05248v1) §III-B–E、IV-A–C。原2+2+2=6，具体dual-clock/mixed-frequency缺口深入；只采用slow latent KV与fast fresh observation条件及训练/部署ratio分账，保1:8反侧、训练未来监督成本与controller。224/384图像配置、mixedratio枚举差异不采用精确recipe；15.4Hz与success是有限4090/Franka协议，不授普遍deadline/安全或latent因果。root必要原源→owner写前通过，root实际正文/邻接与末注POST通过；未复现。

- `SF-2026-ARXIV-2602-04213` — Daily `2026-02-06`；[InterPReT exact-v1](https://arxiv.org/html/2602.04213v1) §3结构/参数/summary、§4.1/4.3及必要§5–6反侧。原2+2+2=6，具体结构-vs参数gap深入：语言restructure可微policy、demo调θ，summary不覆盖全训练权重；结构化模拟观测/34人study与变量训练测试预算不授真机安全或language-only因果。代码生成/验证/重训成本、固定controller回退保留，未复现。root必要源/owner写前通过，正文及源注经root实际顺读正文、前后邻接与末注，非作者POST通过，日级Gate未通过。

- `SF-2026-ARXIV-2601-02295` — Daily `2026-01-07`；[CycleVLA exact-v1](https://arxiv.org/html/2601.02295v1) IV-A/B（含Alg1）、V-C/D/E、Appendix C与VI。2+2+2=6，progress-triggered检查/stop提交与反向动作恢复接口缺口深入；身份/权限约束是工程推导，不冒称已实现。主文MBR与Appendix C规则不同，不选定精确recipe；N²比较、VLM与retry成本分账，不授world rollback或真实机器人安全。root实际必要源与Ch26 owner写前及实际新增段/邻接/末注非作者POST通过；未运行代码或复现。

- `SF-2026-ARXIV-2601-01618` — Daily `2026-01-07`；[ActionSketcher exact-v1](https://arxiv.org/html/2601.01618v1) §3.2.2–3.2.3、§4.1–4.3。2+2+2=6，具体ego-sketch→action chunk接口缺口深入；view/time/edit revision及fresh observation后重生成是显式工程推断。Table3为subtask completion，不采用near-perfect或整任务成功保证，未运行代码或复现。root已实际核必要原源/owner、正文与邻接/末注，非作者POST通过。

- Daily2026-04-30：`SF-2026-ARXIV-2604-26694` [XWAM v1](https://arxiv.org/html/2604.26694v1) §3.3/Eq4/Algorithm2/Table4，clean-action/noisy-video训练支持与异步部署时间表；`SF-2026-ARXIV-2604-26836` [UPSi v1](https://arxiv.org/html/2604.26836v1) §5.1–5.3/§6，沿预测state-action的certain-domain检查及Assumptions2–5/initial backup。apr29_close必要source→actual-owner窄采用通过；保solver路径/控制权以及K0、zero-Lipschitz、softconstraints破形式前提，不采certificate。未复现实验，root已实际读取正文及前后衔接，非作者写后通过。

- `SF-2026-ARXIV-2609-38164` — [Rho v1](https://arxiv.org/html/2609.38164v1) §6.1–6.2、§7.3/7.6、Limitations；Daily `2026-09-30`。仅整合 embodiment midtraining/task adaptation/冻结生成器 latent correction 的更新面区别；FlowDAgger 为复用机制，已知难配置实机纠正不作普遍 OOD 或安全证明。未复现实验，root非作者实际写后及相邻衔接复核通过。

- `SF-2026-ARXIV-2604-22615`（Experimental）：[GazeVLA exact-v1](https://arxiv.org/html/2604.22615v1) §3.1–3.3、§4.4/Table 2、§5；Daily `2026-04-27`。人类带 mask 的 gaze 监督→离散意图 token→其派生 KV 条件化 action expert 是 Ch26 human-video/data-alignment 主线的条件分支，不把 gaze 当真实因果意图或执行授权。所测 PaliGemma/Gemma-2B、十条机器人轨迹加五十条人类示教、有限拾放/OOD 对照，未验证跨机器人通用收益、安全或线上控制延迟；原 PDF v1 本轮下载超时，必要原文采用官方 HTML/v1 且与 abs/v1 身份一致。本地未复现实验；root 已完成旧前闭的非作者反向准入，并对实际正文、相邻 derived-label 段与后续 Plan/chunk 段完成非作者写后复核，PASS。

- `SF-2026-ARXIV-2604-22591`（Experimental）：[exact-v1](https://arxiv.org/html/2604.22591v1) §3.1–3.2/4.1/5.5/App A；Daily 2026-04-27。只吸收良性轨迹关键交互区域→单因子任务可行风险放置/放大→即时、累计、顺序违约分母的受限测试责任；指令/初始场景、六 VLA、两 Franka 任务各十次、预定义谓词与合成 guard 数据不支持跨机器人失效率或生产防护保证。root 已独立核必要来源→当前 owner，并顺读实际写入的正文及前后段落，非作者写后复核通过；未复现实验。

- `SF-2026-ARXIV-2604-21189`：[exact-v1](https://arxiv.org/html/2604.21189v1) II-A/B、III-A–D/Theorem 1、IV–V；Daily 2026-04-24。仅吸收 `ε` 表面覆盖、自由空间侵蚀及点云误差 `δ` 的条件性安全链；QP 不可行、保守性、已知障碍和非 WCET 边界保留。root 已完成必要源→当前 owner 写前及实际正文/相邻衔接的非作者写后复核，通过；未复现实验。

- `SF-2026-ARXIV-2604-18933`：[exact-v1](https://arxiv.org/html/2604.18933v1) §III-B/Fig. 3/Eqs. 1–2、§IV-C、§VIII-E–F；Daily 2026-04-22。仅吸收 memory-off/on 分开校准、冻结读门再重训最终 policy 的职责分支。error-ratio 标签不是同一最终 policy 的记忆因果必要性；历史缓存、联合训练反益、预备 policy 成本及短任务回退保留。未复现实验；root 已对 exact-v1 与本次正文及邻接完成非作者写后复核，通过。

- `SF-2026-ARXIV-2604-21741`（Experimental）：[official PDF v1](https://arxiv.org/pdf/2604.21741v1) §3.5、§4.1–4.4/Table2。采用 world-model 模拟状态回滚与短人工纠正的训练数据分支，不把模拟回滚当物理回滚；有限相关、共同生成器偏差、rollback 因果未隔离及真实机器人验收保留。HTML /v1 内部后发日期不作原版依据。apr02 必要 source→实际 owner 复核通过；root 已复核正文与真实环境人工纠正段的交接，写后 PASS，未复现实验。

- `SF-2026-ARXIV-2604-18791`：[官方v1](https://arxiv.org/html/2604.18791v1) §3/4/Algorithm1/5 Tables1–4/6。仅采用history-conditioned finite-horizon risk sensor与environment truth/恢复分权；Table3的2.3pp是full81.5−SV无memory79.2，不是SV全部效果。有限模拟/A100延迟非物理恢复或实时SLO；6分具体缺口深入，apr20_resume来源/实际owner与root literal采用通过，root非作者实际正文及相邻衔接写后核验通过，未复现实验。

- `SF-2026-ARXIV-2604-16391`：[exact-v1](https://arxiv.org/html/2604.16391v1)，Daily 2026-04-21；§3.1–3.4/§4.1/4.3–4.5/Table4–9、A.2–A.3。采用 action-free forward/inverse 预训→固定 forward→discard reconstruction decoder/action adapter 的责任分支；全训练消融非唯一梯度因果，真机连续尝试与模块时延非 SLO。apr02 必要 source→当前 owner 独立通过；实际正文及相邻衔接写后非作者复核通过（root），未复现实验。

- `SF-2026-ARXIV-2604-13645`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.13645v1) §2.1 Eq1–3、§4.2、§5.1–5.2/Table2；domain condition×对齐与普通混训反例均保留。apr01 已独立核必要源→实际 owner，正文已写，root非作者实际正文与相邻衔接写后复核通过；未复现实验。
- `SF-2026-ARXIV-2604-13733`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.13733v1) III-B–III-E、IV、VI/TableII；训练查询/方向正则与实际执行、reward level/gain 口径分开。apr01 已独立核必要源→实际 owner，正文已写，root非作者实际正文与相邻衔接写后复核通过；未复现实验。
- `SF-2026-ARXIV-2604-13788`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.13788v1) III-B–III-F、IV、VI；名义异常与任务失败分层，后级不继承前级保证。apr01 已独立核必要源→实际 owner，正文已写，root非作者实际正文与相邻衔接写后复核通过；未复现实验。

- `SF-2026-ARXIV-2604-10055`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.10055v1) §4 的 curriculum→clean refinement、Table 3 ablation、Table 2 Gaussian-noise 反例与 §6 限制支撑正文的条件分支；不是物理安全保证。Table 5 的 LR/步数不同，不能采“只改变输入分布”的归因；§4.1.1 hold-out 与 §4.1.2 role-spoofing 训练描述冲突，因此不采用该类未见攻击保证。来源必要范围与正文写后验收均由 apr01 独立通过，不能据此宣称本日完成。

- `SF-2026-ARXIV-2604-03340`（Experimental）：[exact-v1](https://arxiv.org/html/2604.03340v1) §3.2–3.4/4.2–4.4、Table5与Appendix A.2。默认AC-FDM与IDM约束/stop-gradient对照不能混称frozen FDM；pre-VQ位移校准较好而加性残差较差，future leakage未直接测量。Villa-X/PaliGemma与限定tabletop仿真/AgileX Piper实机，不证明全局动作可交换或安全，未复现实验；本次写后独立复核通过（root）。
- `SF-2026-ARXIV-2604-04161`（Experimental）：[exact-v1](https://arxiv.org/html/2604.04161v1) §4、§5.1.2/5.1.5/5.2、Eq5与Table4。GR00T N1.5冻结视觉编码，仅训练diffusion head；样本entropy最大增量/minimum horizon不是校准风险概率，更多候选有延迟及成功率例外。实机仅作者两平台、每任务20trials，不外推物理安全/SLO；未复现实验，本次写后独立复核通过（root）。

- `SF-2026-ARXIV-2604-01618`，Status: Experimental：[exact-v1 PDF §3–5](https://arxiv.org/pdf/2604.01618v1) 支持物体表面 3D 纹理、双渲染对齐和关键帧加权的受限攻击面；作者最高 96.7% 属特定 LIBERO/OpenVLA 仿真条件，实机仅所测 Franka Panda/单 RGB/打印物体及有限位置偏移，不能视作通用真实机器人失败率。PDF 的会议页眉不单独证明正式出版。

- 2026-09-01 typed task semantics：<https://arxiv.org/html/2608.31167v1> III-A–D、IV-D 与 V。采用一次定义/不同消费者编译的分工，不将有限MPC筛门或simulation误判率变成安全证明；外部终态指标参与训练，最终DP3不携带SUN程序，实机宏均值与池化成功率不同。

- `SF-2026-ARXIV-2602-13052`（Status: Experimental）：exact-v1 的 §II～V 建模端云切分、传输、延迟/能耗、量化失真和联合设计，§VI 验证作者近似与方案，§VII 不证明真实动态网络、tail latency、所有 VLA 或物理安全；硬件、模型、位宽与链路条件必须作为同一 evaluation contract。https://arxiv.org/html/2602.13052v1

- `SF-2026-ARXIV-2604-23073`（Status: Experimental）：exact-v1 支持以 RL token 和小型 actor–critic head 对 pretrained VLA 做受限在线动作细化；结果绑定几小时真实实践与四项机器人任务，不证明开放环境安全或通用 VLA 适应。https://arxiv.org/abs/2604.23073v1

- `SF-2026-ARXIV-2606-22729` — primary `arXiv:2606.22729v1`；Method=`arXiv:2606.22729v1 §II Method` 式 (1)–(3)；Evaluation=`arXiv:2606.22729v1 §III Results` 图 2、表 I；Non-proof=`arXiv:2606.22729v1 §IV Future Work`，长时域与更复杂约束仍待验证；Artifact=`Not Disclosed — exact-v1 manuscript does not name a separate artifact used for this review`。4° 与 7° 为教学假设，不是论文测量值。

- Zero-WAM（human-video task contract + future-observation/action decomposition；Status: Experimental）：
  https://arxiv.org/abs/2608.26103v1
- MA-VLA（per-actuator typed prompt + permutation invariance；Status: Experimental）：
  https://arxiv.org/abs/2608.25864v1
  - 证据边界：两项结果分别绑定 RoboTwin/有限实机、特定 backbone 与训练配置；小样本成功率、synthetic
    filtering 和 seen-skill recombination 不证明开放环境安全或通用具身泛化。

- RedFlow（arXiv:2607.27782v1；Status: Experimental）：https://arxiv.org/html/2607.27782v1
  - 证据边界：exact-v1 支持 progress-local action credit、positive-neighborhood support 与 offline corrective-target assignment；结果限于 LIBERO 和三项固定 embodiment 实机任务，不证明 OOD failure 可被可靠纠正或 progress/clustering error 已消除。
- FlowFailure（arXiv:2607.27933v1；Status: Experimental）：https://arxiv.org/html/2607.27933v1
  - 证据边界：exact-v1 支持在作者八个 model×robot setting 中以 flow-trajectory acceleration、成功轨迹校准和 CUSUM 形成 failure alarm；该信号不是成功概率或 certificate，不能覆盖 geometry-normal failure、policy drift 或未披露生产 latency。

- Generalizable VLA Finetuning via Representation Anchoring and Language-Action Alignment（冻结 Teacher 表示锚定与同观测 language-action 对齐；Status: Experimental）:
  https://arxiv.org/abs/2607.13429v1
- Never Too Late for Force: Accelerating VLA Post-Training with Reactive Force Injection（快慢 action loop 与 force-conditioned correction；Status: Experimental）:
  https://arxiv.org/abs/2607.14236v1

- LaMem-VLA（short/long latent policy memory；Status: Experimental）:
  https://arxiv.org/abs/2607.07608v1

- ActionCache（versioned action memoization 与 bounded refinement；Status: Experimental）:
  https://arxiv.org/abs/2607.06370v1
- Diagnosing Semantic Handoff Failures in Chained Robot Skills（postcondition / readiness gap；Status: Experimental）:
  https://arxiv.org/abs/2607.06256v1

- RynnWorld-4D（shared predictive representation with one-forward policy；Status: Experimental）:
  https://arxiv.org/abs/2607.06559v1

- CMU-Drive / V2V-VLA（cooperative driving VLA baseline；Status: Experimental）: https://arxiv.org/abs/2608.07621
- FlashDrive（streaming KV + action drafter + step cache；Status: Experimental）: https://arxiv.org/abs/2608.12932
- SpecVLA（speculative action with bounded physical rollback；Status: Experimental）: https://arxiv.org/abs/2608.15636

MolmoAct2、MPAIL2、DreamZero 与 Xiaomi-Robotics-1 分别提供 action reasoner/generator 分层、online learned dynamics、world-action model 与 embodiment-free breadth→alignment 的实验性证据。ExoActor 作为 modular visual-plan→motion→controller 反例链进入 trade-off，但因 artifact 与定量 evidence 边界不支持通用收益。GameWorld 等 blocked source family 继续冻结。

- MolmoAct2: https://arxiv.org/abs/2605.02881
- Online World Modeling / MPAIL2: https://arxiv.org/abs/2602.24121
- DreamZero: https://arxiv.org/abs/2602.15922
- Xiaomi-Robotics-1: https://arxiv.org/abs/2607.15330
- ExoActor: https://arxiv.org/abs/2604.27711
- Foresight Without Seeing / ForeWAM（latent predictive interface；Status: Experimental）:
  https://arxiv.org/abs/2608.11605
- SafeBranch（same-state rollback branch 与 critic-free deployment；Status: Experimental）:
  https://arxiv.org/abs/2608.19729
- Geometry-normalized VLA fusion（coordinate-frame bridge；Status: Experimental）:
  https://arxiv.org/abs/2607.11498v1
- Action QFormer（action-facing representation / gradient-authority boundary；Status: Experimental）:
  https://arxiv.org/abs/2607.14635
- Reflex（streaming VLA、partitioned cache 与 asynchronous control；Status: Experimental）:
  https://arxiv.org/abs/2607.14695
- FoMoVLA（training-only foresight + point-motion supervision；Status: Experimental）:
  https://arxiv.org/abs/2607.14739
- Lifelong VLA Learning（fast/slow adapters + bounded replay；Status: Experimental）:
  https://arxiv.org/abs/2607.14852
- Think at 5 Hz, Act at 20 Hz（slow semantic cache / fast action expert 与 bounded staleness；Status: Experimental）:
  https://arxiv.org/abs/2607.15621v1
- Foresight Residual RL（downstream-success label 与 phase-specific residual handoff correction；Status: Experimental）:
  https://arxiv.org/abs/2607.16506v1
- CoTinyVLA（Plan/Think 分层监督作为容量替代分支；Status: Experimental）:
  https://arxiv.org/abs/2607.25487v1

### 2026-06-26 source-specific Review notes

- `SF-2026-ARXIV-2606-27355` — RouterVLA。`arXiv:2606.27355v1`（Turning Smoke Tests into Supervision for Heterogeneous VLA Selection）实验协议与表 1、2、4：每个可用策略三试一评，试验编号不是时间戳。旧注所列 Budgeted Commissioning and Expert Onboarding for Growing VLA Pools 与“五个新增策略”来自 `arXiv:2606.27355v2`，不归给 v1。v2 式 2–4、Experimental Design、表 2–3、Discussion and Scope：六次总探测的主比较正文写 60.53%，表 2 列 0.6052，保留这一末位差异；配对 +1.64 个百分点的条件聚类 95% 区间为 [+0.35,+3.01]。另测从 12 增至 17 个策略（34.73% 至 60.96%），不是主路由比较。限可用候选掩码和留出条件，未验未见任务、真机部署与安全。

### Daily integration evidence trace

<!-- daily-books-trace:SF-2026-ARXIV-2607-25516:start -->
- `SF-2026-ARXIV-2607-25516` — Daily [2026-07-29](../../papers/2026/07/29/README.md)；primary [arXiv:2607.25516v1](https://arxiv.org/html/2607.25516v1)。

  **已吸收的语义增量：** factual 与 masked-modality actions 的差异只作为逐时刻 sensitivity sensor；低视觉响应仅触发 bounded residual，三次前向超出 deadline、输入越界或校准失效时回退 factual base action 与保守 controller，不能把全零 intervention 写成因果证明。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25516:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-25912:start -->
- `SF-2026-ARXIV-2607-25912` — Daily [2026-07-29](../../papers/2026/07/29/README.md)；primary [arXiv:2607.25912v1](https://arxiv.org/html/2607.25912v1)。

  **已吸收的语义增量：** object-centric 3D teacher、subtask grounding 与 masks 只在训练期监督中间视觉表示，部署恢复原 RGB-language action path；teacher/mask 不可靠时回退原始 policy，需要 metric geometry 或安全约束时保留显式 3D runtime。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25912:end -->

- `2026-05-02 / SF-LWD-FLEET-OFFLINE-ONLINE-ROBOT-RL` — exact-v1 `arXiv:2605.00416v1`；正文仅吸收 deployment→intervention→offline/online update→redeployment 的版本循环与安全回退，不外推作者 fleet 结果为跨 embodiment 保证。

#### Source-specific exact-v1 Review notes

- SF-2026-ARXIV-2606-28995 — primary arXiv:2606.28995v1; exact-v1 URL=https://arxiv.org/html/2606.28995v1; Method=https://arxiv.org/html/2606.28995v1 — §IV Methodology; V-A 3 CBVF Training Details; Evaluation=https://arxiv.org/html/2606.28995v1 — §III Background and Problem Setup; V Experiments; V-A Experimental Setup; Non-proof=https://arxiv.org/html/2606.28995v1 — §VI Conclusion, Limitations and Future Works；该 exact-v1 只证明论文所述 workload、model/runtime 与 evaluator 范围内的结果，未证明跨模型族、硬件、数据分布、未测 failure mode 或生产 SLO 的普遍成立。。

#### Source-specific exact-v1 Review notes

- SF-2026-ARXIV-2606-28276 — primary arXiv:2606.28276v1; exact-v1 URL=https://arxiv.org/html/2606.28276v1; Method=https://arxiv.org/html/2606.28276v1 — §SimFoundry outperforms state-of-the-art simulation evaluation frameworks and makes fewer assumptions.; 5.2 Sim-to-Real Policy Training; Co-training with sim and real data further improves performance.; Evaluation=https://arxiv.org/html/2606.28276v1 — §SimFoundry: Modular and Automated Scene Generation for Policy Learning and Evaluation; 5 Experiments; 5.1 Real-to-Sim Policy Evaluation; Non-proof=https://arxiv.org/html/2606.28276v1 — §6 Limitations; 7 Conclusion; Appendix C Limitations。

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22794` — UniFS，`arXiv:2606.22794v1` §3.2–3.4，§4.1–4.2 表 1–3、图 5 及附录 B。LIBERO、Qwen2.5-0.5B、两视角与本体状态、每次预测八步；表 3 分开逐层分频、特征倒置与多层监督，表 2 给周期内最快 12.3、平均 17.8、最慢 32.6 ms。仅分频时 Long 的表值 28.4% 与段落 28.0% 不同。§4.3–5 的实机展示与结论不保证生产尾时限或安全。
- `SF-2026-ARXIV-2606-23589` — KEMO，`arXiv:2606.23589v1` §3.2–3.5 式 2–3、§4.1–4.4 表 1–2、§5–6。六项双臂任务，2–6 个计分阶段、830–2846 个执行步（28–95 秒）描述任务跨度，不是收益。按每任务 12 次试验分开看全程成功与从起点连续推进的阶段数；事件选择消融仅 Cover Blocks，窗口和容量依任务调节。
- `SF-2026-ARXIV-2606-23617` — RECALL，`arXiv:2606.23617v1` §3.1–3.2、§4–9 图 2、附录 D 表 1–3、§10–11。Strong INSIGHT 主动与起点补采均用全量回放、各自新归一化，LIBERO-10 每项每检查点 50 次，附录最优点分别在 9000 与 3000 步。仅新数据、EWC、学习率、回放范围另测，不等量归因；未验真实接管。
- `SF-2026-ARXIV-2606-23686` — LIBERO-Safety，`arXiv:2606.23686v1` §3.2–3.4 与附录 A.1 的 BDDL 环境和关键姿态示教生成；§4.1–4.4 表 3–5、§5 及附录 E。八个 VLA 的模拟约束任务与两个具身基础模型的静态语义拒绝分属不同轨道；前者每任务十次、报告三训练种子，后者每任务十次推理。不用轨道间名次推出同一策略从理解到执行的因果关系或真机安全。

#### Source-specific Review notes

- SF-2026-ARXIV-2606-25215: `arXiv:2606.25215v1`; exact-v1 URL=`https://arxiv.org/html/2606.25215v1`; Method=`https://arxiv.org/html/2606.25215v1 — §3 Method; Observation-Action-Consequence Context; Block-Causal Training`; Evaluation=`https://arxiv.org/html/2606.25215v1 — §4 Experiments; C/D Evaluation Protocols`; Non-proof=`LIBERO/SimplerEnv 与有限 real robot/camera placement 不证明长 horizon、强接触或 unseen embodiment；context/latency 失控时回退 reactive VLA。`; Artifact=`https://lianqing11.github.io/reflective-vla-page/`

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-25575**：Primary `arXiv:2606.25575v1`；Method `https://arxiv.org/html/2606.25575v1 — Materials and Methods, Co-embodiment with variable autonomy level paradigm` 四阶段及张手后恢复自主；Evaluation `https://arxiv.org/html/2606.25575v1 — Results` 图 2–5 区分练习轮次、策略变体和主观手势评价；未证明边界 `https://arxiv.org/html/2606.25575v1 — Limitations, Supplementary S4`，单一穿戴手、44 名双手功能正常的参与者、五项已知工具双手任务、部分工具经改装、短期研究；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。额外锁停与恢复条件是工程推论。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-12978:start -->
- `SF-2026-ARXIV-2606-12978` — Daily `2026-06-12`；primary `arXiv:2606.12978v1`；Books review `books-review:SF-2026-ARXIV-2606-12978`。

  **已吸收的语义增量：** VLA 安全测试必须把 prompt 视为跨闭环复用的 trajectory control input，并以最终物理 outcome 而非单步 action/文本相似度判定 redirection
<!-- daily-books-trace:SF-2026-ARXIV-2606-12978:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15099:start -->
- `SF-2026-ARXIV-2606-15099` — Daily `2026-06-14`；primary `arXiv:2606.15099v1`；Books review `books-review:SF-2026-ARXIV-2606-15099`。

  **已吸收的语义增量：** VLA 可把显式 CoT 改成 task-reward 对齐的 latent POMDP reasoning，并用 confidence gate 决定早退。
<!-- daily-books-trace:SF-2026-ARXIV-2606-15099:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15285:start -->
- `SF-2026-ARXIV-2606-15285` — Daily `2026-06-14`；primary `arXiv:2606.15285v1`；Books review `books-review:SF-2026-ARXIV-2606-15285`。

  **已吸收的语义增量：** 把低频 semantic module 与高频 action module 异步解耦，并让 action policy 条件化历史动作以容忍 stale semantics。
<!-- daily-books-trace:SF-2026-ARXIV-2606-15285:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15631:start -->
- `SF-2026-ARXIV-2606-15631` — Daily `2026-06-15`；primary `arXiv:2606.15631v1`；Books review `books-review:SF-2026-ARXIV-2606-15631`。

  **已吸收的语义增量：** VLA新任务可通过版本化cross-embodimenttrajectory pool与每步retrieval注入，而把parameter update留给新embodiment
<!-- daily-books-trace:SF-2026-ARXIV-2606-15631:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16690:start -->
- `SF-2026-ARXIV-2606-16690` — Daily `2026-06-16`；primary `arXiv:2606.16690v1`；Books review `books-review:SF-2026-ARXIV-2606-16690`。

  **已吸收的语义增量：** robot runtime monitor 应以 active action chunk 定义局部 execution corridor，并从 ego-motion 后的 persistent latent residual 决定介入
<!-- daily-books-trace:SF-2026-ARXIV-2606-16690:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17200:start -->
- `SF-2026-ARXIV-2606-17200` — Daily `2026-06-16`；primary `arXiv:2606.17200v1`；Books review `books-review:SF-2026-ARXIV-2606-17200`。

  **已吸收的语义增量：** VLA pretraining data 应以统一 egocentric schema 对齐 human/robot observation-action 时序，并保留 embodiment/source identity
<!-- daily-books-trace:SF-2026-ARXIV-2606-17200:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20698:start -->
- `SF-2026-ARXIV-2606-20698` — Daily `2026-06-16`；primary `arXiv:2606.20698v1`；Books review `books-review:SF-2026-ARXIV-2606-20698`。

  **已吸收的语义增量：** VLA safe RL 可用 interactive world model 生成风险 rollout，但 deployment action 仍需真实环境 safety shield 与 abstention
<!-- daily-books-trace:SF-2026-ARXIV-2606-20698:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-18247:start -->
- `SF-2026-ARXIV-2606-18247` — Daily `2026-06-17`；primary `arXiv:2606.18247v1`；Books review `books-review:SF-2026-ARXIV-2606-18247`。

  **已吸收的语义增量：** Visual verifier 可在 inference 时对 policy proposal 评分/重采样，并把 verified rollouts作为下一轮 policy data；verifier只拥有 proposal/evidence，不拥有物理安全。
<!-- daily-books-trace:SF-2026-ARXIV-2606-18247:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-18847:start -->
- `SF-2026-ARXIV-2606-18847` — Daily `2026-06-18`；primary `arXiv:2606.18847v1`；Books review `books-review:SF-2026-ARXIV-2606-18847`。

  **已吸收的语义增量：** 长期 embodied memory 需保存 visibility-aware observation、action-native state trail 与执行反馈，且旧 state 被覆盖时保留时间身份，供 planning 消费。
<!-- daily-books-trace:SF-2026-ARXIV-2606-18847:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-19769:start -->
- `SF-2026-ARXIV-2606-19769` — Daily `2026-06-19`；primary `arXiv:2606.19769v1`；Books review `books-review:SF-2026-ARXIV-2606-19769`。

  **已吸收的语义增量：** `Data Standards for Humanoid Robotics: The Missing Infrastructure for Physical AI` 路由到 `MULTIMODAL-EMBODIED-VLA`：它把 humanoid 数据 owner 从孤立样本仓库提升为 lifecycle contract：每条经验绑定 body/action/task/scene/trace/outcome，并保留时间、坐标系、标定、运动学、单位、版本和 provenance；capability-specific schema 在水平标准之上扩展，旧数据只能经显式兼容层进入训练。
<!-- daily-books-trace:SF-2026-ARXIV-2606-19769:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-19998:start -->
- `SF-2026-ARXIV-2606-19998` — Daily `2026-06-19`；primary `arXiv:2606.19998v1`；Books review `books-review:SF-2026-ARXIV-2606-19998`。

  **已吸收的语义增量：** VLA视觉/动作hidden经每模型低维压缩，窗口entropy与两类MI提供源监督failure检测分支；目标不重训不等全方法无标签，量尺/阈值与shift仍须校准。本文只报警，abstain/fallback由独立controller另外实现，不声称已验证恢复。
<!-- daily-books-trace:SF-2026-ARXIV-2606-19998:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20562:start -->
- `SF-2026-ARXIV-2606-20562` — Daily `2026-06-19`；primary `arXiv:2606.20562v1`；Books review `books-review:SF-2026-ARXIV-2606-20562`。

  **已吸收的语义增量：** `MemoryWAM`：保anchor/recent完整videoKV和每frame持续gist，移出recent仅驱逐完整frameKV；部署一次cleanprefill后actiondenoise，不生成未来video。Gist仍线性增长且有损，非学得memorycontroller/漂移reset已实现。历史budget、episode/frame身份和真实闭环另验，保原短窗/完整历史分支与全部费用。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20562:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20754:start -->
- `SF-2026-ARXIV-2606-20754` — Daily `2026-06-19`；primary `arXiv:2606.20754v1`；Books review `books-review:SF-2026-ARXIV-2606-20754`。

  **已吸收的语义增量：** `Perturbation-Based Uncertainty for Failure Detection in Vision-Language-Action Models` 路由到 `MULTIMODAL-EMBODIED-VLA`：VLA failure detector 对 observation/action 表征施加受控扰动，以 action prediction 的变化量估计 epistemic risk，再由安全 controller abstain；相比重复 sampling，它把 shift sensitivity 放到执行前。阈值失配时回退人工/保守 policy。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20754:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21088:start -->
- `SF-2026-ARXIV-2606-21088` — Daily `2026-06-20`；primary `arXiv:2606.21088v1`；Books review `books-review:SF-2026-ARXIV-2606-21088`。

  **已吸收的语义增量：** 长时 VLA 运行需要 progress-valued regulator、局部 rollback 与恢复 state，不能把动作持续输出当作任务推进
<!-- daily-books-trace:SF-2026-ARXIV-2606-21088:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21188:start -->
- `SF-2026-ARXIV-2606-21188` — Daily `2026-06-20`；primary `arXiv:2606.21188v1`；Books review `books-review:SF-2026-ARXIV-2606-21188`。

  **已吸收的语义增量：** VLA 可先离散化长期 episodic memory 并预训练 action head，但 memory code、policy state 与真实机器人 observation identity 必须联结
<!-- daily-books-trace:SF-2026-ARXIV-2606-21188:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21372:start -->
- `SF-2026-ARXIV-2606-21372` — Daily `2026-06-20`；primary `arXiv:2606.21372v1`；Books review `books-review:SF-2026-ARXIV-2606-21372`。

  **已吸收的语义增量：** neural action codec 把连续控制压缩成离散 token 时，codebook identity、重构误差与 policy action head 必须作为同一部署 artifact
<!-- daily-books-trace:SF-2026-ARXIV-2606-21372:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21386:start -->
- `SF-2026-ARXIV-2606-21386` — Daily `2026-06-20`；primary `arXiv:2606.21386v1`；Books review `books-review:SF-2026-ARXIV-2606-21386`。

  **已吸收的语义增量：** VLA failure benchmark 应分别标注 perception、reasoning 与 action failure，并保留 intervention/fallback 可执行证据
<!-- daily-books-trace:SF-2026-ARXIV-2606-21386:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21398:start -->
- `SF-2026-ARXIV-2606-21398` — Daily `2026-06-20`；primary `arXiv:2606.21398v1`；Books review `books-review:SF-2026-ARXIV-2606-21398`。

  **已吸收的语义增量：** 具身表征与动作 token 的对齐可由对比目标训练，但 representation gain 必须落到控制任务与 failure slice，而非只看 embedding quality
<!-- daily-books-trace:SF-2026-ARXIV-2606-21398:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21406:start -->
- `SF-2026-ARXIV-2606-21406` — Daily `2026-06-20`；primary `arXiv:2606.21406v1`；Books review `books-review:SF-2026-ARXIV-2606-21406`。

  **已吸收的语义增量：** VLA 自改进必须把 data collection、critic signal 与 policy update 版本化，并在真实动作前保留 independent safety gate
<!-- daily-books-trace:SF-2026-ARXIV-2606-21406:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21509:start -->
- `SF-2026-ARXIV-2606-21509` — Daily `2026-06-20`；primary `arXiv:2606.21509v1`；Books review `books-review:SF-2026-ARXIV-2606-21509`。

  **已吸收的语义增量：** 异构 VLA 模块 stitching 需要显式 sensor/action interface 与 latency budget，子模型可互换不代表闭环状态连续
<!-- daily-books-trace:SF-2026-ARXIV-2606-21509:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21572:start -->
- `SF-2026-ARXIV-2606-21572` — Daily `2026-06-20`；primary `arXiv:2606.21572v1`；Books review `books-review:SF-2026-ARXIV-2606-21572`。

  **已吸收的语义增量：** VLA critic 要先在 failure evidence 上独立训练，再以受限 signal 进入 policy update；critic score 不能拥有物理提交权
<!-- daily-books-trace:SF-2026-ARXIV-2606-21572:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-06256:start -->
- `SF-2026-ARXIV-2607-06256` — Daily `2026-07-08`；primary `arXiv:2607.06256v1`；Books review `books-review:SF-2026-ARXIV-2607-06256`。

  **已吸收的语义增量：** 新增证据边界：Separate skill-local success from compositional readiness: a completed skill must establish both its own postcondition and a typed admission predicate for the next skill under the actual chained terminal state. 该 delta 已进入 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L367`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-06256:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-06370:start -->
- `SF-2026-ARXIV-2607-06370` — Daily `2026-07-08`；primary `arXiv:2607.06370v1`；Books review `books-review:SF-2026-ARXIV-2607-06370`。

  **已吸收的语义增量：** 新增证据边界：Move warm-starting from same-episode temporal continuity to versioned output retrieval: reuse a prior action chunk only when an action-relevant multimodal key passes admission, refine it for a bounded number of flow steps, otherwise fall back to the base policy. 该 delta 已进入 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L153`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-06370:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-06559:start -->
- `SF-2026-ARXIV-2607-06559` — Daily `2026-07-08`；primary `arXiv:2607.06559v1`；Books review `books-review:SF-2026-ARXIV-2607-06559`。

  **已吸收的语义增量：** 新增证据边界：Co-generate appearance, depth and optical flow so predictive state carries geometry and motion, then expose internal predictive features to a one-forward policy instead of placing iterative video denoising on every action step. The generated world branch and control branch share representation but have different latency and authority contracts. 该 delta 已进入 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L96; books/part-03-multimodal-world-models/25-multimodal-world-models.md#L218`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-06559:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-07608:start -->
- `SF-2026-ARXIV-2607-07608` — Daily `2026-07-09`；primary `arXiv:2607.07608v1`；Books review `books-review:SF-2026-ARXIV-2607-07608`。

  **已吸收的语义增量：** 2026-11-13按精确v1 §3.3–3.5窄纠：LaMem-VLA的短期vault保存压缩visual key/value、长期vault保存action hidden，非按新旧观察晋升；各自超容量邻接合并、检索/固定slot凝聚后按来源前置VLA供action queries消费。旧Daily日期元数据保留，不用此注授旧Report日期或本次完成；episode/identity/reset与derived-state边界保持。
<!-- daily-books-trace:SF-2026-ARXIV-2607-07608:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-11498:start -->
- `SF-2026-ARXIV-2607-11498` — Daily `2026-07-14`；primary `arXiv:2607.11498v1`；Books review `books-review:SF-2026-ARXIV-2607-11498`。

  **已吸收的语义增量：** 新增证据边界：Depth is unprojected and transformed into robot/end-effector coordinates, retained in image-form pointmaps and fused with RGB so perception and action share a less viewpoint-dependent frame. 该 delta 已进入 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-11498:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-13429:start -->
- `SF-2026-ARXIV-2607-13429` — Daily `2026-07-16`；primary `arXiv:2607.13429v1`；Books review `books-review:SF-2026-ARXIV-2607-13429`。

  **已吸收的语义增量：** 新增证据边界：VLA fine-tuning is split into action learning, frozen-teacher representation anchoring and same-observation language-action alignment, avoiding the false choice between preserving semantic priors and learning control. 该 delta 已进入 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-13429:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-14236:start -->
- `SF-2026-ARXIV-2607-14236` — Daily `2026-07-16`；primary `arXiv:2607.14236v1`；Books review `books-review:SF-2026-ARXIV-2607-14236`。

  **已吸收的语义增量：** 新增证据边界：A slow cached vision-language prefix is separated from a fast force-conditioned causal action stream, allowing within-chunk contact correction while preserving the original policy at initialization. 该 delta 已进入 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-14236:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-14635:start -->
- `SF-2026-ARXIV-2607-14635` — Daily `2026-07-17`；primary `arXiv:2607.14635v1`；Books review `books-review:SF-2026-ARXIV-2607-14635`。

  **已吸收的语义增量：** 新增证据边界：Direct Evolution: direct action-loss rewriting of inherited representations -> mediated action-facing representation shaping 该 delta 已进入 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-14635:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-14695:start -->
- `SF-2026-ARXIV-2607-14695` — Daily `2026-07-17`；primary `arXiv:2607.14695v1`；Books review `books-review:SF-2026-ARXIV-2607-14695`。

  **已吸收的语义增量：** 新增证据边界：Direct Evolution: stop-think-act VLA serving -> asynchronous observation/action streams with bounded freshness 该 delta 已进入 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-14695:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-14739:start -->
- `SF-2026-ARXIV-2607-14739` — Daily `2026-07-17`；primary `arXiv:2607.14739v1`；Books review `books-review:SF-2026-ARXIV-2607-14739`。

  **已吸收的语义增量：** 新增证据边界：Layering: action supervision -> training-only future feature and point-motion auxiliary supervision 该 delta 已进入 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-14739:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-14852:start -->
- `SF-2026-ARXIV-2607-14852` — Daily `2026-07-17`；primary `arXiv:2607.14852v1`；Books review `books-review:SF-2026-ARXIV-2607-14852`。

  **已吸收的语义增量：** 新增证据边界：Direct Evolution: one-shot task adaptation -> dual-timescale adapters plus bounded stochastic replay 该 delta 已进入 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-14852:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-15621:start -->
- `SF-2026-ARXIV-2607-15621` — Daily `2026-07-20`；primary `arXiv:2607.15621v1`；Books review `books-review:SF-2026-ARXIV-2607-15621`。

  **已吸收的语义增量：** 新增证据边界：A fast-slow VLA can treat slow semantic inference as versioned cached state and run a smaller control expert against fresh observations at a higher frequency. Correctness requires training on the same staleness envelope, exact cache identity and explicit invalidation rather than pretending every action sees a fresh backbone. 该 delta 已进入 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-15621:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-16506:start -->
- `SF-2026-ARXIV-2607-16506` — Daily `2026-07-18`；primary `arXiv:2607.16506v1`；Books review `books-review:SF-2026-ARXIV-2607-16506`。

  **已吸收的语义增量：** 新增证据边界：Subtask success is not a sufficient handoff contract: a terminal state can satisfy the current skill yet make the next one brittle. Backward-estimated downstream success can shape residual policies toward states that preserve future controllability. 该 delta 已进入 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-16506:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607.25487:start -->
- `SF-2026-ARXIV-2607.25487` — Daily `2026-07-29`；primary `arXiv:2607.25487v1`；Books review `books-review:SF-2026-ARXIV-2607.25487`。

  **已吸收的语义增量：** 新增证据边界：Alternative Branch: scale backbone capacity -> preserve temporal evidence -> distill slow Plan and fast Think state -> execute bounded action chunks. 该 delta 已进入 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607.25487:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-27782:start -->
- `SF-2026-ARXIV-2607-27782` — Daily `2026-07-31`；primary `arXiv:2607.27782v1`；Books review `books-review:SF-2026-ARXIV-2607-27782`。

  **已吸收的语义增量：** 新增证据边界：A general reward model estimates smoothed progress; progress delta plus outcome signs chunks; HDBSCAN finds nearby positive corrective centroids; unsupported failures are suppressed. 该 delta 已进入 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-27782:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-27933:start -->
- `SF-2026-ARXIV-2607-27933` — Daily `2026-07-31`；primary `arXiv:2607.27933v1`；Books review `books-review:SF-2026-ARXIV-2607-27933`。

  **已吸收的语义增量：** 新增证据边界：Deviation from affine-isotropic sink geometry links velocity Jacobian/posterior covariance to trajectory acceleration; prefix acceleration feeds calibrated CUSUM. 该 delta 已进入 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-27933:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-07621:start -->
- `SF-2026-ARXIV-2608-07621` — Daily `2026-08-08`；primary `arXiv:2608.07621v1`；Books review `books-review:SF-2026-ARXIV-2608-07621`。

  **已吸收的语义增量：** CMU-Drive 把多车协同放入闭环 benchmark，V2V-VLA 在一次 forward 中联合生成动作、未来 waypoint、语言 reasoning 与 communication policy。它建立了 cooperative VLA 的公开 baseline，但首版实验不能证明通信延迟、消息可信度、车辆异构与真实道路安全已经解决。
<!-- daily-books-trace:SF-2026-ARXIV-2608-07621:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-12932:start -->
- `SF-2026-ARXIV-2608-12932` — Daily `2026-08-14`；primary `arXiv:2608.12932v1`；Books review `books-review:SF-2026-ARXIV-2608-12932`。

  **已吸收的语义增量：** FlashDrive 将驾驶 VLA 的重复状态计算拆开：跨 step 流式复用 KV，以 diffusion drafter 提议动作块，用 adaptive step cache 选择性复用中间状态，并以 CUDA Graph 与 kernel fusion 收紧系统执行路径。作者的延迟与任务结果只支持 Alpamayo 1.5-10B、W4A8 及其驾驶 workload；闭环安全、控制频率和跨机器人迁移没有被同一组数字证明。
<!-- daily-books-trace:SF-2026-ARXIV-2608-12932:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-15636:start -->
- `SF-2026-ARXIV-2608-15636` — Daily `2026-08-17`；primary `arXiv:2608.15636v1`；Books review `books-review:SF-2026-ARXIV-2608-15636`。

  **已吸收的语义增量：** SpecVLA 将 speculative action proposal 与 verifier/硬件执行耦合，使接受与回滚进入控制循环。论文实现把错误执行限制在至多一个 primitive，并用 compensatory reverse motion 恢复；作者主张该范围低于 irreversible-transition threshold。证据因此只支持这一 one-primitive/reverse-motion 假设，未证明超过该阈值或更复杂真实环境中的恢复；后一点是 reviewer 对外推边界的判断。
<!-- daily-books-trace:SF-2026-ARXIV-2608-15636:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-19729:start -->
- `SF-2026-ARXIV-2608-19729` — Daily `2026-08-21`；primary `arXiv:2608.19729v1`；Books review `books-review:SF-2026-ARXIV-2608-19729`。

  **已吸收的语义增量：** SafeBranch 从 actor 自身不安全 rollout 回滚到 safety-critical step，在相同历史上配对原动作与安全替代，再用 BranchPO 内化 step-level safety，使部署时无需在线 critic。IS-Bench/SafetyALFRED 与 OOD simulator 结果只证明给定 32B backbone、单 seed 和可回滚环境中的分支监督；训练仍依赖 critic，物理系统通常不能精确恢复状态，过训练也会损害任务成功率。
<!-- daily-books-trace:SF-2026-ARXIV-2608-19729:end -->

<!-- daily-books-trace:SF-2026-MA-VLA:start -->
- `SF-2026-MA-VLA` — Daily `2026-08-27`；primary `arXiv:2608.25864v1`；Books review `books-review:SF-2026-MA-VLA`。

  **已吸收的语义增量：** 当前书稿 diff 已把以下长期机制写入该 owner：planner 生成有限 atomic prompts；统一 Pi0 executor 联合输出多臂 action；Arm Shuffle 联合置换 state/view/prompt/action tuple，View Dropout 增强视角鲁棒性；并保留边界：只证明 seen atomic skills 的组合重排；planner error、控制频率、latency、安全与 open-world skill acquisition 未评估。 相邻章节对读：books/part-03-multimodal-world-models/25-multimodal-world-models.md#L251;books/part-04-training-system/27-data.md#L214。World Models 拥有环境状态，Data 拥有 augmentation source；多臂 action schema 与 closed-loop execution 属于 Embodied VLA。
<!-- daily-books-trace:SF-2026-MA-VLA:end -->

<!-- daily-books-trace:SF-2026-ZERO-WAM:start -->
- `SF-2026-ZERO-WAM` — Daily `2026-08-27`；primary `arXiv:2608.26103v1`；Books review `books-review:SF-2026-ZERO-WAM`。

  **已吸收的语义增量：** 当前书稿 diff 已把以下长期机制写入该 owner：把 human video 作为 in-context task contract；causal model 先预测 future robot video 再由 inverse dynamics 预测 action；IFP 强迫利用 human prefix，HumanGen 合成74.2K pairs；并保留边界：synthetic video/VLM filter 会引入偏差；仅 tabletop、小样本实机，embodiment gap 与 artifact 均未闭合。 相邻章节对读：books/part-03-multimodal-world-models/25-multimodal-world-models.md#L251;books/part-04-training-system/27-data.md#L214。World Models 拥有 latent transition，Data 拥有 paired-data construction；human-video task contract 到 robot action 的 closed loop 属于 Embodied VLA。
<!-- daily-books-trace:SF-2026-ZERO-WAM:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2605-01772:start -->
- `SF-2026-ARXIV-2605-01772` — Daily `2026-05-05`；primary `arXiv:2605.01772v1`；Books review `books-review:SF-2026-ARXIV-2605-01772`。

  **写回边界：** immutable full-horizon trace 演进为绑定 observation revision、完成条件和 validity horizon 的可修订 subgoal stack；planner 不拥有完成事实或 actuator commit，开放世界终止性、恢复与物理安全没有被作者实验闭合。
<!-- daily-books-trace:SF-2026-ARXIV-2605-01772:end -->

- `SF-2026-ARXIV-2512-24212` — Daily `2026-01-02`；[RANGER exact-v1](https://arxiv.org/html/2512.24212v1) §IV–VI尤其VI-C。5分具体gap深入仅采用offline monocular bank的camera-height metric尺度与initial relocalization条件；HM3D10single-floor/279episodes/300steps及G1/RTX4090Laptop/i9约1Hz有限设置，不采用正文与TableIII有冲突的34.7/39.8、41.7/42.3 SR或通用zero-shot安全。未运行代码或复现实验；root非作者已实际核必要原源、两段正文及前后衔接，写后通过。

- `SF-2026-ARXIV-2512-24428` — Daily `2026-01-02`；[Subsecond 3D Mesh Generation for Robot Manipulation exact-v1](https://arxiv.org/html/2512.24428v1) II-C/III-B/III-E、IV-C、V-A。5分具体消费兼容性gap深入：仅采用textureless shape与render消费者的接口冲突、单目形状/真实metric anchor分工；25YCB/10runs与RTX5000Ada有限评价，不授92%开放成功、subsecond全链或物理安全。未运行代码；root必要源/owner与实际正文/前后邻接写后非作者复核通过。

- `SF-2026-ARXIV-2512-24426` — Daily `2026-01-02`；[CF-VLA exact-v1](https://arxiv.org/html/2512.24426v1) §3.3–3.4、§4/Tables2–3与教师prompt。6分training GT介入与runtime Think gate分责gap深入：paired自由/GT预填各六rollouts、真值教师与错误前缀mask，仅支持诊断/训练人口；AvgADE与强制推理反侧保留，不授运行时自纠可靠、closed-loop实车安全或全部收益因果归属。未运行代码；root必要原源/owner与实际正文/邻接写后非作者复核通过。

- `SF-2026-ARXIV-2512-24766` — Daily `2026-01-02`；[Dream2Flow exact-v1](https://arxiv.org/html/2512.24766v1) III/IV-B–F及H/I/J。7分仅采用metric object-flow目标与actuator/controller分支、初始RGB-D/投影/scale anchor；有限样本/goal-image任务差异、形变遮挡/grasp失败与3–11分钟预处理保留，不授实时或普适安全。未运行代码；root必要原源/owner与实际正文/前后邻接及末注写后非作者复核通过。

- `SF-2026-ARXIV-2512-24288` — Daily `2026-01-02`；[SiLRI exact-v1](https://arxiv.org/html/2512.24288v1) IV/Eq3–12、V-A–F及VIII/Eq18–22。6分statewise dispersion imitation tolerance具体gap深入；八任务/two embodiments、有限operator与扰动评价不授安全。norm/std、squared-norm/average-std和variance理论约束分开；Eq20→22统一κ推导方向争议隔离，不否定全部经验结果。未运行代码；root必要原源/owner通过，实际正文/前后邻接及末注写后经root非作者复核通过。

- `SF-2026-ARXIV-2512-24673` — Daily `2026-01-02`；[VLA-RAIL exact-v1](https://arxiv.org/html/2512.24673v1) IV-B–D/Eq8–14/Algorithm1、V/VI。6分具体chunk接合gap深入，仅采用clock identity/方向对齐proxy/C2曲线与物理约束分账；4080Laptop/G1有限20trial及成功时间、SR口径冲突不授全链SLO或物理安全。未运行代码；root必要原源/owner通过，实际正文/前后邻接及末注写后经root非作者复核通过。

- `SF-2026-ARXIV-2601-05241` — Daily `2026-01-10`；[RoboVIP exact-v1](https://arxiv.org/html/2601.05241v1) §3.2–3.3、§4.2–4.4/5。原2+2+2=6，appearance-edit/原action复用的具体训练接口缺口深入；只采用保护mask/观察身份与派生标签分责。multiview不一致、π0 ID反侧、单view模拟和真实100/200轨迹预算分开，不授几何或物理安全。未运行代码或复现；root必要原源/具体owner写前通过，jan02_v3实际529–554正文/邻接及1784末注写后非作者POST通过；未授本日日级Gate。

- `SF-2026-ARXIV-2601-09111` — Daily `2026-01-16`；[slow4fast-VLN exact-v1](https://arxiv.org/html/2601.09111v1) §2.5、§3/Table4–5。2+1+2=5，反思结构经验→fast visual-query/experience-KV 交接具体gap深入；仅模拟导航与局部分组件对照，SR42.4/SPL42.8口径不一致不采用baseline量化增量，K200非所有slice单调退步，不授通用K/实时成本匹配/物理安全。未运行代码或复现；root已实际核必要原源及owner写前通过，正文/邻接/末注实际POST通过，K身份单点修正为经验库容量并实际再核通过，锁释放；不授日级Gate。

- `SF-2026-ARXIV-2601-09163` — Daily `2026-01-16`；[exact-v1](https://arxiv.org/html/2601.09163v1) III–V、VI-A2/A4、VI-B/B2、TableII/V/VI 与 VIII。6分几何retarget/训练推理同接口gap深入；只采用surface点/normal、DCD/joint-limit/warm-start至next-joint controller与mesh增强，不授动力学/接触或跨本体安全。方向反侧、重复25轨迹和预算比较限制邻近。root必要原源/owner写前通过，root实际两段/邻接及末注非作者POST通过，锁释放；未运行artifact或复现。

- `SF-2026-ARXIV-2602-06339` — Daily `2026-02-10`；[exact-v1](https://arxiv.org/html/2602.06339v1) III/Ass3/IV-A Ass9–11/Lemma10/Thm12、IV-B Def13/Lemma14/Thm15、D-A与VI必要限制。6=2+2+2，FAN局部分布形状至action支持几何的具体gap深入；仅采用固定state/connected full-support/continuous total decoder的seam及薄contact tube条件，不授普遍风险率、所有VLA安全性或有限步solver可逆。二维matched实验的finite-difference L是proxy，不是全局证书；硬件/precision/seed数量未披露，未核代码/复现。root必要原源/owner写前通过，root非作者实际正文/邻接与末注POST通过，不授日级Gate。

- `SF-2026-ARXIV-2602-06427` — Daily `2026-02-10`；[BridgeNav exact-v1](https://arxiv.org/html/2602.06427v1) §3.1–3.5、§4、§5/Table3及AppC/D/F。5=2+1+2，full-future reconstruction至motion-region辅助目标的具体gap深入；保留上游近邻/入口监督与controller责任，不采prior-free、动作因果或碰撞保证。合成/标注及两阶段预算、低分辨率/畸变反侧近正文；硬件频率不足完整SLO，precision/seed/真机trial数未披露，未核代码或复现。root必要原源/owner写前通过，root实际L226–239正文邻接与末注非作者POST通过，锁释放；不授日级Gate。

- `SF-2026-ARXIV-2601-09988` — Daily `2026-01-17`；[UMI-FT exact-v1](https://arxiv.org/html/2601.09988v1) III–VI。2+2+2=6，finger external wrist/internal grasp 示教目标至双 model-based feedback 的具体接口 gap 深入；不误为 learned expert，不授阈值安全证书。柔体/数据耦合/弹簧30→15N反侧与标定成本相邻。未核实现或复现实验；root必要原源/owner写前通过；root实际两段/前后邻接及末注非作者POST通过，窄锁释放；日级Gate未授。

- `SF-2026-ARXIV-2601-09518` — Daily `2026-01-16`；[PAIR/D-STAR exact-v1](https://arxiv.org/html/2601.09518v1) §3.1–3.2、Tables1–2、§5.1–5.2与A1.2/A4。2+2+2=6，仅深入采用 paired partner retarget 与 fidelity 分责的具体数据接口，不重写 D-STAR 产品节；hand proximity 非 force/contact safety，去HA/contact部分smoothness反侧、模拟/真实controller与离线全部成本相邻。固定policy seed42、IsaacGym/G1局部模拟与定性真机，无真实定量安全/20Hz等deadline保证，precision/重复CI/端到端成本未披露，未核代码或复現。root实际必要原源与owner写前通过授两段窄锁，root实际L555–572及本末注非作者POST通过，窄锁释放；非日级Gate。

- `SF-2026-ARXIV-2601-09708` — Daily `2026-01-16`；[Fast-ThinkAct exact-v1](https://arxiv.org/html/2601.09708v1) §3/4.1–4.3/Tables1–3/A1–4/B1/B3必要段。2+2+2=6，planner latent→spatial KV→action条件的具体接口gap深入；readback非faithful、conditioning非AR缓存复用、部署无verbalizer仍需action验收，teacher/训练/环境适配成本及7B局部反退、模拟与视频QA分母相邻。未核artifact或实机动作，不授生产deadline/物理安全；root必要原源/owner写前通过并授Ch26窄锁，root实际两段/前后邻接121–141及本末注非作者POST通过，窄锁释放；日级未验。

- `SF-2026-ARXIV-2602-09430` — Daily `2026-02-12`；[Sci-VLA exact-v1](https://arxiv.org/html/2602.09430v1) §3.2、§4.1、§4.2.3、结论。2+1+3=6，具体 readiness 缺口深入，仅采用冻结原子 skill 的 demo-init controller bridge 与恢复 VLA；20 tries、剔除生成/网络失败、对齐初态 baseline 与内部原子失败限制邻近，不采用化学发现，不授 formal safety。root 必要 source→owner 写前核通过授窄锁；root 已实际核正文、前后邻接及本末注，非作者 POST 通过，窄锁释放。未运行代码/复现，非日级 Gate。

- `SF-2026-ARXIV-2602-09878` — Daily `2026-02-12`；[MVISTA exact-v1](https://arxiv.org/html/2602.09878v1) §4–5/Table1–4/H/I。2+2+2=6，具体owner差额深入：固定future→trajectorylatent反传优化→TCN/residualIDM；100次优化与接触/标定失败相邻，非可达/安全/实时；未核实现或复现。必要source独立通过、root实际owner写前通过；实际正文、邻接与末注经root非作者POST通过，窄锁释放；非日级Gate。

- `SF-2026-ARXIV-2602-10556` — Daily `2026-02-13`；[LAP exact-v1](https://arxiv.org/html/2602.10556v1) §3、§4/5及必要配置。2+1+2=5，具体owner接口差额深入，frame-tagged净变化CE与部署continuous expert分离，attention/gradient隔离、路径和整数cm失真、高频/bimanual未证在正文；16M是shuffle buffer不是dataset规模证据。root必要原源/实际owner PRE及实际两段/邻接/末注非作者POST通过，窄锁已释放；未授日级。未运行代码或复现。

- `SF-2026-ARXIV-2602-15397` — Daily `2026-02-19`；[exact-v1](https://arxiv.org/html/2602.15397v1) 必要方法、主对照与直接反侧。2+1+2=5，codec重构/下游可学性、相邻overlap与latents依赖分账；deterministic条件entropy、RVQ和训练/horizon/任务反侧保留，不采严格同熵/独立性定理或全闭环安全。root必要source/actualowner PRE通过；root实际正文/完整邻接及末注POST通过，窄锁已释放，未运行代码或复现。

- `SF-2026-ARXIV-2602-15549` — Daily `2026-02-19`；[exact-v1](https://arxiv.org/html/2602.15549v1) §3.3.7/阶段anchor/§4；2+2+2=6，postcondition和几何验证后derived DB commit深入。modelrollback非物理回滚，有限试验/CAD、ERT未独立消融/动力学与调用计数边界保留。root 必要源/actual owner PRE 通过并授窄锁；作者正文/完整邻接已顺读，root 非作者正文/完整邻接及末注 POST 通过，窄锁已释放，未核实现/复现，非日级 Gate。

- `SF-2026-ARXIV-2602-15567` — Daily `2026-02-19`；[exact-v1](https://arxiv.org/html/2602.15567v1) §3–5与必要Eq7/有限SPD边界反例；2+2+2=6，stream velocity metric/workspace pullback软塑形深入，仅采用受限机制。精确projection/不变集安全保证隔离，有限distance/身体点/rollout、分布变化与费用边界保留；root 必要源/actual owner PRE 通过并授窄锁，作者正文/完整邻接已顺读，root 非作者正文/完整邻接及末注 POST 通过，窄锁已释放。未核实现/复现，非日级 Gate。

- `SF-2026-ARXIV-2602-12691` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12691v1) §IV/Eq7、clipped Eq11/flow surrogate、TheoremIV.1必要 proof 与真实平台配置；2+1+2=5，chunk current-policy bootstrap 的具体差额深入；只用实际 chunk reward/current suffix 估值，done/support/shared critic、clip 非精确 KL optimum 与三任务预算混杂近正文，不授无偏或动作安全。root必要源/actual owner PRE通过并授窄锁；实际一段/完整邻接作者已读，root非作者实际正文/完整邻接/末注POST通过；未运行artifact或复现实验，非日级Gate。

- `SF-2026-ARXIV-2602-15400` — Daily `2026-02-19`；[exact-v1](https://arxiv.org/html/2602.15400v1) IV–V/TablesI–V；2+1+2=5，normalized view/grid→calibrated raycast metric waypoint接口差额深入。TSDF/pose/controller分责、有限人口及mapping/render/server成本保留，不采domain-invariant/rawpixel排除/安全保证。root必要源/actual owner PRE通过授一段窄锁，作者正文/完整邻接已顺读、root非作者实际正文/完整邻接/末注POST通过，窄锁释放；未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-12684` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12684v1) 必要方法/关键控制/直接限制；2+2+2=6，具体owner差额定点深入。仅采用正文条件机制；相关理论/效果强保证隔离，成本与回退近正文。root必要原源/actualowner PRE通过并授窄锁；作者正文/完整邻接已顺读，root非作者实际正文/完整邻接/末注POST通过，窄锁释放，未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-12978` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12978v1) 必要方法、关键评价与直接限制；2+1+2=5，实际 owner 差额定点深入。只采用正文条件机制与明确有限适用范围，不授任意步长接续一致性、deadline或物理安全保证；root 必要原源/actual owner PRE 通过并授窄锁，作者正文/完整邻接已顺读，root 非作者实际正文/完整邻接/末注 POST 通过，窄锁释放；未核 artifact 或复现，非日级 Gate。

- `SF-2026-ARXIV-2602-13193` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.13193v1) 必要方法、关键对照与直接限制；2+1+2=5，实际 owner 差额深入。多抽象命令消费者合同；pixel非metric、安全权限不移交，人工oracle/progress非自主episode success。root 必要原源/owner PRE通过并授窄锁，作者完整邻接已顺读，root非作者实际正文/完整邻接/末注POST通过，窄锁释放；未运行artifact或复现，非日级Gate。

- `SF-2026-ARXIV-2602-16712` — Daily `2026-02-20`；[exact-v1](https://arxiv.org/html/2602.16712v1) III-E/IV-C、TableII/III与必要modeling assumptions。2+1+2=5，canonical action人口/URDF joint-axis双向回放差额深入；inactive mask、缺轴/LEAP反侧、构形先验和native路径就近，不授任意机构动力学保真或LLM/VLA能力。root必要source/actual owner PRE通过；作者实际正文/完整邻接顺读，root非作者实际正文/完整邻接/自身末注POST通过，未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-16705` — Daily `2026-02-20`；[exact-v1](https://arxiv.org/html/2602.16705v1) III-B/C/D、V-D TablesIII–V与VI/B6。2+2+2=6，浮动base FK/residual到task-space测量差额深入；MOCAP oracle/estimated输入分账、joint-vs-EE与static-feet/FoV/slip反侧、标定成本/传统控制共存，不授全部消融因果或安全。root必要source/actual owner PRE通过；作者实际正文/完整邻接顺读，root非作者实际正文/完整邻接/自身末注POST通过，未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-18020` — Daily `2026-02-24`；[exact-v1](https://arxiv.org/html/2602.18020v1) §3.3/Eq8–9、§4.3 Table4/5、B.2–B.3。2+1+2=5，下一层FFN对既有obs key/value blend差额深入；模型不同entropy代理、matched/random/direct-add反侧与task调参/费用/原训练成本近正文，不授新鲜观测、MI保证或真实安全。root必要source/actual owner PRE通过并授窄锁；作者正文/完整邻接与末注实际顺读、限定diff-check通过，窄锁释放，root非作者实际正文/完整邻接/自身末注POST通过。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-18374` — Daily `2026-02-24`；[exact-v1](https://arxiv.org/html/2602.18374v1) §3.2–3.4/4–5 Table1/2。2+1+2=5，pre/post contact proposal vs grid waypoint差额深入；mask/calibration/controller各自权限、8×10有限任务/迭代/后验oracle与遮挡checker反侧、调用费用近正文，不采IK可疑实现句或通用zero-shot安全。root必要source/actual owner PRE通过并授窄锁；作者正文/完整邻接与末注实际顺读、限定diff-check通过，窄锁释放，root非作者实际正文/完整邻接/自身末注POST通过。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-17259` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17259v1) §3/§4.1–4.3 Tables1–3。2+1+2=5，多 teacher 对应 prefix/LoRA 兼容资产差额深入；同20k步阶段反侧与 H100 同5步内存/latency费用近文，不采用 Eq3 损失符号或 Eq6 均衡/Eq7必更新保证，不以 future representation 授物理状态与执行安全。root 必要source/actual owner PRE通过并授窄锁，作者实际正文/完整邻接已读，root 非作者实际正文/完整邻接及自身末注 POST通过，窄锁释放，未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-18742` — Daily `2026-02-25`；[exact-v1](https://arxiv.org/html/2602.18742v1) §3.2–3.3/4.3/A/B。2+1+2=5，IDM→simulator replay→运动一致性核伪标签的 admission 差额深入；learned classifier/支持域、有限真机、articulated反侧与多阶段/N候选成本近文，不授 physics/safety。root实际必要源/owner PRE通过授两段窄锁；作者实际正文、完整邻接与自身末注顺读及限定diff-check通过，root非作者 actual POST通过，窄锁释放。未核实现/复现，非日级验收。
- `SF-2026-ARXIV-2602-21736` — Daily `2026-02-27`；[JALA exact-v1](https://arxiv.org/html/2602.21736v1) §4/6.3/Table2–3/7。2+2+2=6，predictive/inverse latent与gradient/EMA分责；future只train、有标motion与机器人后训练、不同compute/无dec反侧/总费用及controller回退近正文。root必要原源/actual owner PRE通过；作者实际正文/完整邻接/自身末注顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-20715` — Daily `2026-02-26`；[IG-RFT exact-v1](https://arxiv.org/html/2602.20715v1) §IV-A–C、V-C/TableII/Fig5/TableIV与AppB配置。2+2+2=6，阶段条件化flow初始噪声差额深入；视觉mask外motion/critic是交互proxy，非真实接触或动作授权；60demo＋40HIL与100demo不同人口、两任务min–max非CI、人工标注/critic/rollout成本及固定噪声/BC/人工回退近正文。root实际必要源/actual owner PRE通过并授权两段＋自身末注窄锁，作者实际正文/完整邻接及自身末注顺读，限定diff-check通过；root非作者实际正文/完整邻接及自身末注POST通过，窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-22056` — Daily `2026-02-27`；[exact-v1](https://arxiv.org/html/2602.22056v1) §III–IV/TableII–III，2+2+2=6；具体owner差额深入：same-noise积分edit与horizon ANY-mask gate；二值entropy解释独立隔离，ID/OOD anchor反侧、人类/积分/gate总费用与BC/重训回退近正文。root必要原源/actual owner PRE通过并授窄lease；作者及root非作者已实际顺读正文/完整邻接/自身末注，POST通过，窄lease释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2601-08325` — Daily `2026-01-15`补充；[exact-v1](https://arxiv.org/html/2601.08325v1) §3.1–3.3、§4 Tables1–4、真实Table5及Appendix3。2+1+2=5，具体virtual-view/render-resolution消费接口 gap 深入；同一observed pointcloud虚拟重渲染不授新physical observation，zoom/context与时间、GemBenchL4和训练预算反侧保留，不采整体frozen backbone、安全或开放world保证。root必要原源/actual owner PRE通过授窄锁，作者实际新段/前后邻接及自身末注顺读；root实际65–84完整邻接与自身末注POST通过，窄锁释放。未运行artifact/复现，非日级。

- `SF-2026-ARXIV-2601-08665` — Daily `2026-01-15`补充；[exact-v1](https://arxiv.org/html/2601.08665v1) §3.3/Alg1、label/5.4/6.3/6.5 Tables6–8。2+2+2=6，think_on才reason/summary写memory、off仍当前visual+旧memory出action差额深入；summary非观测真值、missedwrite/stale、独立controller及完整encoder/cache/训练/网络费用近文，2.1%非总省/无安全保证。review_jan15_delta实际原源/owner PRE通过，root授单段/自身末注锁；作者actual正文/完整邻接顺读，review_jan15_delta非作者actual正文/完整邻接及本末注POST通过，锁释放。原hidden变量冲突不采recipe，未核实现/复现，非DAY。

- `SF-2026-ARXIV-2601-06451` — Daily `2026-01-14`增量；[CulinaryCut exact-v1](https://arxiv.org/html/2601.06451v1) §3/4、5.2与D1/S3–S4，2+1+2=5，仅contact-triggered style converter对coarse action proposal后缀的限定差额深入；区别force-memory反馈、不采物理模拟普遍准确或安全保证。拼接索引未闭合不补执行recipe，训练人口/20trial模拟、材料/接触误判与额外分类/转换/仿真/训练费用近文；hardware/precision/完整seed/search与最坏runtime预算未披露。root必要原证/actual Ch26完整邻接 PRE PASS并授最小一段/自身注锁；作者写后完整邻接与本注顺读，root非writer实际428–468完整邻接/新456及自身2009末注 POST PASS，Ch26锁释放。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2601-06748` — Daily `2026-01-14`增量；[exact-v1](https://arxiv.org/html/2601.06748v1) §3/§4/Limitations；2+1+2=5，progress差作为episode内LoRA奖励消费者的具体gap深入。value-free局部A=r不授长程价值/prior保留/动作安全，有限人口、遮挡/非单调与sensor/update/search/reset费用近正文。root必要源/actual owner PRE通过并授窄锁；作者实际正文/完整邻接及本注已顺读、root非writer实际新正文/完整邻接及本注actualPOST通过，窄锁释放。未核artifact/复现，非DAY。

- `SF-2026-ARXIV-2601-07060` — Daily `2026-01-14`增量；[exact-v1](https://arxiv.org/html/2601.07060v1) §3.4、必要评价/Table1/C1及A1/A2 progress标签；2+1+2=5，joint action/progress→阈值phase proposal gap深入。半自动/子步骤标签非completion truth，独立readiness、阈值反側与decoder/label/train/history/search费用近正文。root必要源/actual owner PRE通过并授窄锁；作者实际正文/完整邻接及本注已顺读、root非writer实际新正文/完整邻接及本注actualPOST通过，窄锁释放。未核artifact/复现，非DAY。

- `SF-2026-ARXIV-2601-07821` — Daily `2026-01-14`增量；[exact-v1](https://arxiv.org/html/2601.07821v1) III–IV、VI-A/B1、VI-B3/TableII–III必要对照；2+2+2=6，固定world/recovery替换实际动作与task-policy更新transition分责的gap深入。不是PPO无偏/失败为零或物理安全证书；示范/预测/真实交互全费、有限失败人口及原controller回退近正文。root必要源/actual owner PRE通过并授窄锁；作者实际正文/完整邻接及本注已顺读、root非writer实际新正文/完整邻接及本注actualPOST通过，窄锁释放。未核artifact/复现，非DAY。

- `SF-2026-ARXIV-2602-09580` — Daily `2026-02-12` 补遗漏；[exact-v1](https://arxiv.org/html/2602.09580v1)题名 Sample-Efficient Real-World Dexterous Policy Fine-Tuning via Action-Chunked Critics and Normalizing Flows，SOFT-FLOW为方法名，不用当前SERNF题名倒填。III/IV Eq5–8/Algorithms1–3、V/VI TII/VII与AppC/A-D/A-E关键配置；2+2+2=6，invertible NF可算density的替代接口gap深入，chunk-boundary critic已有ALOE覆盖不重写。171/181轨迹、2500/4000在线梯度及Algo3更新记法矛盾隔离，不采用精确recipe/总预算；ILvsRL、H10vsH20/FM8steps不同不合并，10次真机试验无CI不授通用收益。root必要Source/actual owner PRE通过；作者实际段/完整邻接已顺读，root非作者实际新344段、332–354完整邻接及本注POST通过，Ch26锁释放，不授DAY。未核实现/复现，不授VLA迁移、环境density或安全动作。

- `SF-2026-ARXIV-2602-11758` — Daily `2026-02-14`补查；[exact-v1](https://arxiv.org/html/2602.11758v1)，2+2+2=6，必要Source与actual唯一owner/逐字拟文PRE经非作者通过，root授本段及本人末注窄锁；作者已顺读实际正文与完整局部邻接，非writer实际正文、完整局部邻接及本人末注actualPOST通过，root释放窄锁。费用、直接反侧、争议边界与旧路径回退近正文；未核完整执行recipe、实现或复现，不授DAY。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2602-12099` — Daily `2026-02-14`补查；[exact-v1](https://arxiv.org/html/2602.12099v1)，2+2+2=6，必要Source与actual唯一owner/逐字拟文PRE经非作者通过，root授本段及本人末注窄锁；作者已顺读实际正文与完整局部邻接，非writer实际正文、完整局部邻接及本人末注actualPOST通过，root释放窄锁。费用、直接反侧、争议边界与旧路径回退近正文；未核完整执行recipe、实现或复现，不授DAY。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2603-07647` — Daily `2026-03-11`补充Mar10自然日；[TempoFit exact-v1](https://arxiv.org/html/2603.07647v1) III-A–F、IV-A–D/TableIII–IV/V（91–135、313–383、440–543；TableI/II仅正文必要配对说明，不称全表已核）。2+2+2=6，确认冻结VLA内部五项历史接口差额定点深入；reset/self-match歧义、层/容量/重缩放反退、完整费用与control deadline近文，不采精确realworld rate或物理安全。review_mar11_continue必要Source/actual owner/逐字PRE经root接纳并授Ch26本段/本人注窄锁；作者已actual顺读完整局部，review_mar11_continue非writer实际新正文/完整局部邻接/本人末注POST通过，root已释放窄锁，不授DAY。未核artifact/复现。

- `SF-2026-ARXIV-2603-08122` — Daily `2026-03-11`补查；[MoDE-VLA/IMCopilot exact-v1](https://arxiv.org/html/2603.08122v1) III-A–D/Eq1–5、IV/TableI–II/Conclusion必要95–334。2+2+2=6，teleop采集/部署hand替换双角色具体差额及物理权限/强不退化反侧深入；当前sensor单帧、共享混合/分头非隔离、无自动zero/freeze旧能力保证、SR/PCR与技能人口、全PPO/蒸馏/训练/实时费用与原controller回退近文。完整63DoF触发与handoff/stop/reset协议未披露，不補执行实现；具体mean/低SR与counter保本日证据。review_mar11_continue必要Source/actual唯一owner与逐字PRE通过/root授contact-feedback旧826后单段及本人注窄锁；作者actual810–843完整邻接与Ch25/27交接有效复用，已写，review_mar11_continue非writer实际810–845完整邻接/新828与本人2061注POST通过，root已释放本项窄锁，不授DAY、artifact核验或复现。

- `SF-2026-ARXIV-2603-08124` — Daily `2026-03-11`补查；[SaiVLA-0 exact-v1](https://arxiv.org/html/2603.08124v1) §3–6/Table2–6、Table7表注、Appendix cache/timing/prospectiveRL必要106–508/694–718。2+2+2=6，训练HB缓存/在线adapter与运行刷新具体差额深入；原证实际N1/K16/noROI、split非等价/任务退步、categorical不補反馈、prospective时延/RL及全部生成/I/O/rebuild/训练/runtime费近文。SRcn单位、T7跨来源与未披露控制细节保本日证据，不授净实时/高层语义或安全保证。review_mar11_continue实际必要Source/actual唯一owner/逐字PRE通过/root授快慢费用段后/ActionChunk标题前一段及本人注窄锁；作者actual862–908完整邻接与有效Ch25/27交接已读，已落实；review_mar11_continue非writer实际862–910完整邻接/新874与本人2065注POST通过，root已释放本项窄锁，不授DAY、artifact核验或复现。

- `SF-2026-ARXIV-2603-08476` — Daily `2026-03-11`补查；[LAR-MoE exact-v1](https://arxiv.org/html/2603.08476v1) II–IV/Eq1–8/TableI–II（SUP_CORE_08476.txt73–233），2+2+2=6。只采预付示教futurelatent→obs-only冻结student→可训练soft全部expert以及batchcosdistance提案，DC常量反侧/entropy非均衡/phase非真值/非稀疏免费/全费用与真实controller退路近文；有限LIBERO与硬件20trial/未给完整λ/梯度等反侧保本日日报，不采医学应用/操作安全、全图或实现。review_mar11_continue必要Source与actual Ch26 owner/逐字PRE、root授本段及本人注窄锁；作者actual264–290与既有247–274/288–317交接已读、已写；review_mar11_continue非writer actual264–294完整邻接/新282及本人2069注POST通过，root接纳并释放窄锁，不授DAY。未核artifact/复现。

- `SF-2026-ARXIV-2603-08668` — Daily `2026-03-11`补查；[Exp-Force exact-v1](https://arxiv.org/html/2603.08668v1) II–VI/TableI必要全行（CORE66–243），2+1+2=5。接触前经验条件scalar力提案具体差额深入；标签lift/量化非全局minimum或fragility上界、Appropriate与欠力/统计人口反侧、全部费用与真实controller退路近文，精数/API与deadline限制保本日日报。review_mar11_continue必要Source/actual唯一owner及逐字PRE通过、root授旧fastforce限制后/IM技能前单段与本人注窄锁；作者actual812–851完整邻接及Ch25/27交接已读并落实，review_mar11_continue非writer实际819–847完整邻接/新830与本人2073注POST通过，root接纳并释放本项窄锁。不授DAY、pixels、artifact核验或复现。

- `SF-2026-ARXIV-2603-09542` — Daily `2026-03-12`补充Mar11自然日；[NS-VLA exact-v1](https://arxiv.org/html/2603.09542v1) §4.1–4.3/Eq2–19、§5/Table1/Fig5–8文字与Appendix F/G。2+2+2=6，固定primitive plan的单调pointer/重复推进与真实postcondition分责差额；提前pick→place、grounding与chunk反侧、标注/视觉/solver/在线费用近文，一条demo不等总RL预算。必要Source/date/actual owner/逐字PRE经reviewer通过，root授正文及本人注窄锁；root非writer已实际核正文/完整邻接及本人末注POST通过，窄锁已释放。未核artifact/复现，不授物理安全或DAY。

- `SF-2026-ARXIV-2603-09482` — Daily `2026-03-12`补充Mar11自然日；[StyleVLA exact-v1](https://arxiv.org/html/2603.09482v1) II-D/Eq6–12、III-A2/III-B1/TableIII–VI/IV。2+1+2=5，training-only continuous辅助head与部署token head的具体差额；PSR为ADE阈值非闭环安全，kinematic内部一致/指标反侧、辅助参数与训练/权重成本和原head退路近文。必要Source/date/actual owner/逐字PRE经reviewer通过，root授正文及本人注窄锁；root非writer已实际核正文/完整邻接及本人末注POST通过，窄锁已释放。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2603-09121` — Daily `2026-03-12`补充Mar11自然日；[DexHiL exact-v1](https://arxiv.org/html/2603.09121v1) III/Eq1–12、IV-A–C/TableI/V。2+2+2=6，末次接管成功后缀与重采样监督人口的具体差额；不授原分布无偏/旧能力保留，有限arm–hand两任务/同条数非同状态与费用、时间对齐与原controller退路近文。必要Source/date/actual owner/逐字PRE经reviewer通过，root授正文及本人注窄锁；root非writer已实际核正文/完整邻接及本人末注POST通过，窄锁已释放。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2603-09163` — Daily `2026-03-12`补充Mar11自然日；[SPAN-Nav exact-v1](https://arxiv.org/html/2603.09163v1) III/IV/V必要annotation、VI-A–D/TableI–IV/VII。2+2+2=6，GT→self-predicted occupancy消费者失配具体差额；IoU与动作反侧、连续单token非真实障碍许可、标注/重建/双阶段预测/通信成本及显式estimator退路近文。必要Source/date/actual owner/逐字PRE经reviewer通过，root授正文及本人注窄锁；root非writer已实际核正文/完整邻接及本人末注POST通过，窄锁已释放。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2603-08862` — Daily `2026-03-12`补充Mar11自然日；[APPLV exact-v1](https://arxiv.org/html/2603.08862v1) IV–VI/必要训练与真实TableII。2+2+2=6，planner参数输出而非直接动作接口深入；速度/inflation不继承原安全余量，真实DWA/TEB失败、平均时延非全链deadline、渲染/标注训练/参数验证与原固定参数退路近文。必要Source/date/actual owner/逐字PRE经reviewer通过，root授指定单段及本人注窄锁；作者实际完整邻接及本注顺读，root非writer实际完整正文/邻接及本人末注actualPOST通过，窄锁释放，不授DAY。未核artifact/复现。

- `SF-2026-ARXIV-2603-10340` — Daily2026-03-13补充Mar12自然日；[CGVD精确v1](https://arxiv.org/html/2603.10340v1) III-A–G/Eq1–6、IV-A–E/TablesI–III、V–VI。2+1+2=5，运行时视觉删改/静态补景cache/live robot接口的具体差额深入；初始robot亦移除、safe仅检测集合、Carrot负侧与GT mask/成本/动态失配边界近文。mar13_supplement准备，mar13_admission_review必要Source/实际owner/校正PRE通过，root窄写两段；mar13_supplement非writer实际顺读新增/完整局部/本人末注并回必要v1，POST通过、窄锁释放。不授真机、物理安全、代码/复现或DAY。

- `SF-2026-ARXIV-2603-10469` — Daily2026-03-13补充Mar12自然日；[DepthCache精确v1](https://arxiv.org/html/2603.10469v1) III-A–D/Eq1–4、IV-A–D/TablesI–IV/V。2+2+2=6，跨帧merge/局部restore与conditioned全局reinit、预测chunk辅助压缩差额深入；Eq4为逐patch绝对变化均值，GT/预测/控制权、core与sorting退步、成本及全token回退近文。mar13_supplement准备，mar13_admission_review必要Source/actual owner/校正PRE通过；root顺读完整局部后窄写两段，mar13_supplement非writer实际顺读新增/完整局部/本人末注并回必要v1，POST通过、窄锁释放。不授全部真实证据保留、物理安全、代码/复现或DAY。

- `SF-2026-ARXIV-2603-10158` — Daily2026-03-13补充Mar12自然日；[XL-VLA精确v1](https://arxiv.org/html/2603.10158v1) §3/Eq1–4、§4/Tables2–5、§5及App6.2–6.4/Table6。2+2+2=6，随机joint-pose/FK跨手decode→独立冻结codec→共享VLA状态/动作消费的具体差额；T2全表mean非PC列、T5自重构与cross-direction反侧、已适配手型的heldout任务边界及全部费用近文。mar13_supplement准备，mar13_admission_review必要Source/实际owner/两段PRE通过，root窄写两段与本注；非writer实际顺读新增、完整局部邻接与本人末注并回原证，POST通过、窄锁释放。不授DAY、任意新本体安全、代码核验或复现。time packing与PSR口径不补造。

- `SF-2026-ARXIV-2603-12717` — Daily `2026-03-17`补03/16自然日；[exact-v1](https://arxiv.org/html/2603.12717v1)，2+2+2=6，必要核心/关键反侧及具体差额见本日SUP_VLA_STITCH_PRE_20261011.md。supp_mar17必要Source、实际唯一owner/完整邻接与逐字PRE由review_mar17_18独立局部通过，root授本正文与本人注窄锁；作者按PRE实际写入，review_mar17_18非writer实际顺读952–989完整局部、新968/970与本人2180注，回对已核必要Source/逐字PRE，局部POST通过；resume_review17_18最终末注定点回读局部通过，不授DAY。采用范围、费用、反侧及原路径回退近正文；未核artifact/复现。

- `SF-2026-ARXIV-2603-12772` — Daily `2026-03-17`补查；[PVI exact-v1](https://arxiv.org/html/2603.12772v1) §3.1–3.5/Eq5–6、§4/5/Tables1–2与直接消融，2+1+2=5。冻结main、完整copy旁路、共享h0/各自hidden和部署辅助读取分责采用；zero residual只限定相同输入接口初态，非后续行为保真。增加帧数/组合特征/零初始化未普遍提升，trainable capacity与冻结策略不能独立归因位置，完整copy和encoder成本近正文。真实cloth仅定性，未披露足够实机成功率/服务SLO；必要原证与修正后唯一owner/PRE经独立复核，未核代码、实验复现或物理安全。

- `SF-2026-ARXIV-2603-12942` — Daily `2026-03-17`补03/16自然日；[ReMem-VLA exact-v1](https://arxiv.org/html/2603.12942v1) §3/Eq5–6、§4/Tables1–2/Q2及结论，2+2+2=6。只采用双 EMA 时钟与独立 episode slot，冻结传播不保证 credit 或保真；控制复用非 fresh 频率，成本和回退近文。未核代码、实验复现、服务 SLO 或物理安全。

- `SF-2026-ARXIV-2603-16666` — Daily `2026-03-19`补`03-18`自然日；[exact-v1](https://arxiv.org/html/2603.16666v1)必要§3–4/§5、T1–2及实机反侧，2+2+3=7。只采用future-read阻断与trainvideo/deployimagination分账、共享framework的有限比较；LIBERO/Robotwin/单毛巾任务与RTX5090D V2局部计时，不授未来永不需要、独有归因或控制SLO。未核代码/复现实验。

- `SF-2026-ARXIV-2603-16195` — [S-VAM v1](https://arxiv.org/html/2603.16195v1)§3/Eq1–9、§4.1–4.5/Tables1–4及§5。仅同生成轨迹VFM teacher→首步学生表征/当前anchor→动作消费接口；GT target比较非唯一因果、任务反退、同源预测偏差、action多步/全部费用和chunk频率非fresh-control deadline保留，未核全图、代码/复现，不授metric真值/物理安全。

- `SF-2026-ARXIV-2603-16086` — [exact-v1](https://arxiv.org/html/2603.16086v1)§3–7/Eqs1–23/Tables1–8必要方法/评价/直接反侧，2+2+3=7。仅delayed-boundary音频packet/state与低频决策、training-only future-code/current-flow动作的分工；错误率定义/分母、执行wrapper与实际latency未闭合，不采用即时反应/唯一归因/错误概率或安全保证。未核code、日志/无泄漏实现、实验复现或taildeadline。

- `SF-2026-ARXIV-2603-16218` — [exact-v1 PDF](https://arxiv.org/pdf/2603.16218v1)§II/Eqs1–7、§III/TableI–II及§IV，必要p2–6实际视觉回对。仅采集/训练/部署导数consumer身份与局部mismatch反证；Eq1–2符号冲突、acc未用/RTC跳变、spline速度反侧、单任务人口/全部费用未齐保留，不采原控制律/稳定或安全；未核代码/复现。

- `SF-2026-ARXIV-2603-19199` — [FASTER exact-v1](https://arxiv.org/html/2603.19199v1)，必要§3–5/Eqs5–6/Tables2–4、D.3/D.4及E.2/E.3/F直接边界；同观测位置相关flow时钟、混合微调和prefix早停的有限接口，保留VLM成本、长程反退、恒定周期/均匀相位假设及buffer条件。不授无损、网络tail/物理安全或代码核验/复现。

- `SF-2026-ARXIV-2603-17573` — [HeiSD exact-v1](https://arxiv.org/html/2603.17573v1) §3–7/Alg1/Tables3–6及必要C–E；只采用历史运动proxy→检索/drafter与skip/组容差的近似动作分支。伪码更新冲突、不同action schema、AR/真机质量反退、未验证候选计AL和完整费用保留；不授exact target law、任务/机器人无条件迁移、实时或安全保证，未核代码/复现。

- `SF-2026-ARXIV-2603-17524` — [KineVLA exact-v1](https://arxiv.org/html/2603.17524v1) §3–5/Eq1–7/Alg1/T1–3与A必要数据口径；只双层codec/监督text-action接口与goal/执行分验。冻结码本非函数不变、相似度非真值、受限干预与速度/全费边界保留；current-v2新增强目标不采，未核代码/复现。

- `SF-2026-ARXIV-2603-18342`：[Shifting Uncertainty to Critical Moments exact-v1](https://arxiv.org/html/2603.18342v1)，必要§3–5/Eqs1–10/Tables1–2、§6与A.1/A.2人口总述；有限模拟 rollout 聚合接口，Object/Goal α=.05、阈值反退、test择优及full-rollout/online-prefix边界保留；未核代码、全部图、复现、真实干预或物理安全。

- `SF-2026-ARXIV-2603-17312` — [R2VLM exact-v1](https://arxiv.org/html/2603.17312v1)§3/Eq1–10、§4/T1–4及必要A/B/C/D。仅短片段+可修订累计文字的progress estimator与离线监督/在线差奖励/提示接口；保标签/物理完成、分解revision、加权人口、反退/配置与全费，不采真实value恒等、因果效用、普遍速度或物理安全；未核代码/复现。

- `SF-2026-ARXIV-2603-17240` — [GigaWorld-Policy exact-v1](https://arxiv.org/html/2603.17240v1)必要§3/Eq1–12、§4/T2–7与A配置/直接任务反侧。仅动作先行、future读取action的单向可选消费者；原删future机制已有覆盖。保共享训练、KV/solver协议未认证、模拟/attempt/graded分母、反退/T5冲突与全费；不采物理因果、两模式无损、唯一加速/样本效率、免费诊断或安全deadline，未核代码/复现。

- `SF-2026-ARXIV-2603-18532`：[exact-v1](https://arxiv.org/html/2603.18532v1)必要§3–5/Eqs1–8、Table2与A/B/TableB1/C/TableC1；仅固定采样预算的scene breadth/训练内拟合/留出泛化分账，不采HTML缺失Table1精确列值或全列单调，也不把实机pre-vs-full对照归因单一多样性。保QA后残余失败/scale与controller条件、K/参数更新混杂、时间反退、有限拾放与全部生成/人工/训练/实机费用；未核代码/全部scene图像/复现或安全。

- `SF-2026-ARXIV-2603-19131` — [EmbodiedEfficiency exact-v1](https://arxiv.org/html/2603.19131v1)必要III/Eqs1–2、IV/TablesI–III、V/TablesIV–V与VI、Fig1/3–5文字；仅模型压缩与闭环轨迹代理/成功人口的分账反证。保N50或成功10停止、成功条件指标/失败费未匹配、fakequant恢复float非实测加速、jerk符号口径不采、局部指标/任务反退及全费；不采用实测功耗/全quant单调/唯一token因果或物理安全，未核全图、代码/复现。

- `SF-2026-ARXIV-2603-17850` — ProbeFlow exact-v1 §III–VI/Eq5–11/Alg1/TI–V必要范围；只两点方向probe的训练外预算路由与状态/NFE分责，不采cosine零误差、统一无损或硬实时安全。域级校准、步数cap口径、LIBERO/实机反退和完整费用边界保留；未核代码/复现。来源 https://arxiv.org/html/2603.17850v1 。

- `SF-2026-ARXIV-2603-17834` — GeCO [exact-v1](https://arxiv.org/html/2603.17834v1) §3/Eq1–7/Alg1、§4/T1–7/§5、A2–4/C/D/E必要支持与直接反侧。只采隐藏γ的恢复target与stationary residual-stop/诊断分责；不授全局potential/稳定收敛、零norm安全、未知shift或fresh-deadline/低完整费用。α/a0与最后返回索引recipe隔离，AUROC操作点与NFE/实机小trial边界保留；未核代码/复现。

- 2026-03-21 source supplement — [Sparse Autoencoders Reveal Interpretable and Steerable Features in VLA Models, exact-v1](https://arxiv.org/html/2603.19183v1)：必要§3.1–3.4/§4.1–4.5/T1–2/§5–6、A.1/A.5稀有标签反例/A.6已审；仅采用池化轨迹诊断与单位decoder方向的动作消费者接口，保人工分类人口、末去噪采集与运行hook差异、悬停/跳抓碰撞、sim-only与全部费用边界；不采一般泛化/安全/唯一因果或当前v2硬件结果，未核代码/未复现。

- 2026-03-21 source supplement — [OmniVTA, exact-v1](https://arxiv.org/html/2603.19201v1)：必要IV-A–E/Eqs1–14、V-A–C/TablesII–IX及III-A传感/时间身份已审；仅采用预测/当前/difference表征的慢融合与快修正消费接口，保恢复监督、阈值非安全、插值非新观测、有限xArm7/Xense人口、T8gate口径冲突/反退和component计时/全费边界；不授稳定/实时/唯一因果/普遍鲁棒，未核代码/未复现。

- `SF-2026-ARXIV-2603-17670` — [AgentVLN exact-v1](https://arxiv.org/html/2603.17670v1)必要§3/Eq1–7、§4/T1–3与上下文/部署范围及§5。仅target visibility路由、主动几何query返回context再消费为pixel/metric waypoint；保RGB-D/pose/map支持、共同消融/指标反退、工具与控制全费，不采新透视几何、线上visibility真值、完整recipe、碰撞安全或免费实时。未核supplement全部硬件、代码/像素或复现。

- `SF-2026-ARXIV-2603-17351` — [OmniVLN exact-v1](https://arxiv.org/html/2603.17351v1)必要III/Eq1–10、IV/TablesI–II及V直接边界。仅pose绑定的分层DSG摘要→符号导航/局部controller交接；保旧图/共同Critic资格、信息与prompt混杂、synthetic/实机定性、平均latency与完整deadline和全费用分账，不采精确建图recipe、严格log增长、物理真值/任意平台或动态安全。未核代码/图像像素或复现。

- `SF-2026-ARXIV-2603-17969` — [SpecDistribution exact-v1](https://arxiv.org/html/2603.17969v1)必要III–VI/Eq4–18/Alg1/Prop1/TableII。仅有限离散导航中的history/候选动作/辅助policy余时域rollout到硬支持归一接口；保known deterministic/static、backup真实可继续、空support/原分布零质量、主任务反退与完整费用边界，不采一般平均阈值保证、DQN自动满足/物理安全或实时SLO。未核代码/视频或复现。

- [FloorPlan-VLN2603.17437 exact-v1](https://arxiv.org/html/2603.17437v1)：必要III–VI/Eq1–5/TableIII–IX与VII。仅pose/trajectory绘入语义地图后与ego观察同刻横拼的输入条件，保仿真oracle与实机人工起点/odometry/尺度分责、混杂/质量反側、停止阈值和全费；不采免定位、独立地图真值、普遍噪声/碰撞安全或生产SLO。未核artifact/图像/复现。<!-- source-family:SF-2026-ARXIV-2603-17437 -->

- [WINFlowNets2603.17301 exact-v1](https://arxiv.org/html/2603.17301v1)：必要§3/Eq1–3/Alg1–2、§4/T1–2及§5。只采用随机warm-up后predecessor/flow共享replay共训与动态身份分责；保多解前驱/故障旧数据、sample-efficiency反侧、早期高方差和全部费用。不采原loss/logreward/index混写为完整recipe、reward比例/全局最优、零样本故障或真实安全；未核全部图形/代码或复现。<!-- source-family:SF-2026-ARXIV-2603-17301 -->

- SF-2026-ARXIV-2603-23117 exact-v1 §3–7/T1–6，采用感知→自生成推理→动作污染接口，非middleware直接改写；保多模型竞争、transfer/相关instruction反侧、13/15推理与5/15完整任务终点差异，Eq8歧义不构成可执行recipe；detector未验证，无攻击执行/代码核验/复现。

- `SF-2026-ARXIV-2603-20659` — [StageCraft exact-v1](https://arxiv.org/html/2603.20659v1) III–IV/VI；2+2+2=6，物理初态干预资格深入。仅经验object-set支持/固定policy与pre-execution搬运分责；不采符号混写为严格recipe、never-removal/improvement保证或open-loop物理安全。FR3三任务/有限样本与RLBench单任务、错误移除/单成功误估、离散set/context和全费用边界近正文；未核代码/prompt附件/视频或复现。

- `SF-2026-ARXIV-2603-21017` — [DDP exact-v1](https://arxiv.org/html/2603.21017v1) §3–5/Alg1/2、B/C。2+2+3=7，仅sensor/predicted mode切换与真实pose/重新锚定分责；不采原±delta/SE3 subtraction为完整recipe或低discrepancy安全。保仿真oracle绕自动gate/坐标snapback、ID初态/停止目标、连续OOD与slip反侧、三项实机小样本/2Hz与完整费用；未核artifact/视频或复现。

- `SF-2026-ARXIV-2603-20711` — [RoboECC exact-v1](https://arxiv.org/html/2603.20711v1) IV-B/V；2+2+2=6，双侧boundaryblock驻留/局部重切分具体差额深入。只采用冗余容量换不传权重与可调范围；保compute忽略假设、预测/10.7ms调整、cloud-only更快/全费，不采Alg1全局最优、allVLA、已核状态handoff、质量不变或控制安全。A100/Orin/Thor与有限任务平均计时不授tailSLO；未核artifact/图像或复现。

- `SF-2026-ARXIV-2603-20804` — [Co-VLN exact-v1](https://arxiv.org/html/2603.20804v1) §3–4/Tables1–6；2+1+2=5，peer-task供给/融合生命期有效条件深入。仅同primarypopulation的prior/random、once/persistent与success/SPL分账；保GT配对/MapGPT IDs vs DUET learnedmatch、N5反侧和allpeer/检测通信全费，不采零成本/米制几何/持续融合普效或真实安全。R2R有限静态仿真/2A6000，完整cost/tail未披露；未核artifact/图像或复现。

- `SF-2026-ARXIV-2603-21142` — [AlphaAdj exact-v1](https://arxiv.org/html/2603.21142v1) III–VI/Eq1–13/TableI；2+2+3=7，仅CBF参数提议/几何速度cap/异步fallback分工。不采RGB-only几何、received=fresh observation、continuous/discrete控制安全证明或精确效率；TableI path/time超披露speed上限、场景/试次分母与平均/tail区分保留。仿真/geometry、推理/HTTP/quant/控制/调参费用及fallback共存，未核artifact/复现或真实设备。

- SF-2026-ARXIV-2603-23202 — [Gaze-Regularized VLA exact-v1](https://arxiv.org/html/2603.23202v1)，必要§3–5/T1–6及B–F有关prior/反侧/伪码；仅训练synthetic gaze/softKL及部署gaze-free接口，隔离同v1实机正文/未实机附录冲突、时间窗口/提取recipe与实时安全承诺；保强prior/foveation/task反退/真实gaze另变体和全费用，未核代码/复现。

- `SF-2026-ARXIV-2603-24584` — Daily `2026-03-27`补充03-26自然日；[TAG exact-v1](https://arxiv.org/html/2603.24584v1)必要§3.2–3.5/Eq2、§4/Tables1–7、S1.2/S2.2/S3。2+2+2=6，视觉null训练/部署分责与static/dynamic反侧具体缺口深入；不采用表5/表3不一致的精确消融值、通用最优guidance、唯一因果或真机安全/时延保证，未核artifact/复现。

- `SF-2026-ARXIV-2603-23481` — [VTAM exact-v1](https://arxiv.org/html/2603.23481v1)必要§3/Eq1–10、§4/T1–2、§5与A/B及C315；仅future visuo-tactile训练条件与joint deformationproxy辅助目标接口。保未标定力、StageII frozenbackbone与gradient宣传/动作schema不闭合、有限连续trial/基线预算、30Hz≠1Hz决策/未披露完整deadline和制备训练推理全费；不授recipe、calibrated dynamics、普遍必要性或物理安全，未核code/全部图片/复现。

- `SF-2026-ARXIV-2603-24393` — [3D-Mix exact-v1](https://arxiv.org/html/2603.24393v1)§3–5/T1–3/Fig3text。仅geometryhidden/actioncondition gate placement与metricframe分责；保9fusion的ID/OOD反转/任务反退、zero/noise非3D因果和全费，不采稀疏融合精确deadline/physicaltruth/普遍稳定，未核artifact/复现。

- `SF-2026-ARXIV-2603-25740` — [exact-v1](https://arxiv.org/html/2603.25740v1) §5–6/T1–4；仅profile/style进入action/reward与偏好阈值/独立envelope分责。保adaptive/个案DS-SR反退、碰撞早停harness、AS/人评非安全与训练预算/全费；不采普遍safe backbone保持、真实道路或SLO，未核code/全部clips/复现。

- SF-2026-ARXIV-2603-26322，[exact-v1](https://arxiv.org/html/2603.26322v1)III-A4/Eq10/IV-A/IV-G–H及必要上下文；2+1+2=5。仅trajectorydepth支持域/预算，保teacher/GT说法/米制身份与真实控制费用，不采densecoverage/物理安全/统一onboard SLO或一般多task机制，未核全部图/视频/code/复现。

- `SF-2026-ARXIV-2603-28740` — [FocusVLA exact-v1](https://arxiv.org/html/2603.28740v1) §3/Eq1–11、§4.1/§4.3/T2、§5.1及A/B；仅独立attention求值/fusion和semantic-key/raw-value选择。保Eq6非强制串联、低K/gate/局部实机反退与全部适配费用；不采无shortcut、统一收敛墙钟、任意representation或物理安全，未核artifact/复现。

- `SF-2026-ARXIV-2603-28565` — [StreamingVLA exact-v1](https://arxiv.org/html/2603.28565v1) §3–6/T1–2及A/B/C.1–2；仅完整累计action-space原点、线性scale加法与feature-change早观测分责。保非实际pose、较短horizon质量反退、async变量/commit未闭合和predictor/搜索全费；不授无损/零halting、通用scheduler或物理安全，未核artifact/复现。

- `SF-2026-ARXIV-2604-00055` — Daily2026-04-03；[exact-v1](https://arxiv.org/html/2604.00055v1)III-A–D/IV-A–E/Alg1/TableIII，2+2+2=6，仅采用spurious running-max峰与离线value初始化/后续reward分责；保future窗口、certainty非truth、task反侧/全部训练费用，不授物理安全，未核实现/复现。

- `SF-2026-ARXIV-2604-00557` — Daily2026-04-03；[exact-v1](https://arxiv.org/html/2604.00557v1)III-B–D/IV-A–B/TablesI–IV，2+2+2=6，仅trajectory×views分母/camera动作标签与部署视角匹配；保top/side反侧、校准人工/训练全費，不采PoE歧义精确sampler/独立新示教或物理安全，未核实现/复现。

- `SF-2026-ARXIV-2603-29844` — Daily2026-04-02补04-01；[DIAL exact-v1](https://arxiv.org/html/2603.29844v1)必要S3–6，2+2+2=6，仅frozen native future-target/双暖启→pred-future/action-loss joint接口。保H16/currentvision-proprio旁路、24RoboCasa×50与数据/步数共变、两实机任务/人数据反退及全部制备/训练/反馈费；非indispensable/strict grounding、worldtruth、知识保真或物理安全，未核实现/复现。

- `SF-2026-ARXIV-2603-29165` — Daily2026-04-02补04-01；[LatentPilot exact-v1](https://arxiv.org/html/2603.29165v1)必要S3–5，2+1+2=5，仅跨step旧pilot读取/新slot覆盖接口。保GT v[t+1]/v[t+2]与自产history差、W_a/nativeW_LM冲突、LLaVA7B/SigLIP与MP3D/R2R/RxR/EnvDrop/HM3D、接管/16×4090采集/8×A100训练费；130ms/22.8GB局部异质baseline非纯接口因果，实机无N、不授安全/完整deadline，未核代码/复现。

- `SF-2026-ARXIV-2603-29419` — Daily2026-04-02补04-01；[exact-v1](https://arxiv.org/html/2603.29419v1)III-A–D/Eq1–8/IV/TI–III，2+1+2=5，仅top1 staticcontact与Kreference动态direction消费者分责。保K3 MAE32.55对40.45但drawer16.23>15.45、K4noise、三split/4090训练、FrankaFR3/D455或L515/20placements、mug同70/handlefail与4s非deadline；全检索/训练/标定/执行费，未核代码/复现。

- `SF-2026-ARXIV-2603-29163` — Daily2026-04-02补04-01；[exact-v1](https://arxiv.org/html/2603.29163v1)S3.1–3.5/Eq1–30/S4T2–6/S5，2+1+2=5，仅Δs path×Δt velocity/coarse→joint recondition及丢失召回分责。保1024×256/128:64→20:20与v2 20:10、NAVSIM1192/136/8L20/10epoch、v2 EPDMS86.7/90.1异protocol、CARLA220/44/comfort与overtaking反退；全词库/teacher/训练/仿真费，未核代码/实机/复现。

- `SF-2025-ARXIV-2512-01801` — Daily2025-12-03补Dec02机构研究发布；[GR-RL exact-v1](https://arxiv.org/pdf/2512.01801v1)必要§2/3.1–3.3/Eq1–4/§5及Figs5–7对应正文，2+2+2=6，Feynman Source§6/PRE§8通过。仅latent-noise/noise-Q免穿flow更新与真实后处理/采集人口分责；51.5M非全部在线状态，保673预热/~150online/24窗移动与500step评价分账、history/recent-two及normal/self-noise两混合人口。非KL/逐输入等价/物理安全或零费用，未核实现/复现，PDF本机传输不完整/未呈现图像像素；Carson按root窄锁实际写入，Feynman真实非writerPOST§12通过，root实际接纳并释放窄锁。

- [TAMEn exact-v1](https://arxiv.org/html/2604.07335v1) III-C–E、IV-B–C及TablesII–IV；6分，为采集时target feasibility/真实contact recovery接口缺口深入，仅采用检查项和采集人口分责，不采通用100%可回放、AR/触觉唯一因果或物理安全；必要Source、逐字正文及实际正文/完整邻接/本人注的非作者写后复核通过，未核代码或复现。<!-- source-family:SF-2026-ARXIV-2604-07335 -->

- `SF-2026-ARXIV-2604-14089` — Daily2026-04-17补Apr16；[UMI-3D exact-v1](https://arxiv.org/html/2604.14089v1) IIIA–C/SP1–4/IV/V-A–D/VI，2+2+2=6，measurement label producer≠policy input差额深入。仅采用同步/坐标provenance与采集几何/视觉consumer分责，保IK和长程反退、未matched数据quality因果与标定采集/训练全费；不采全本体兼容、metric无损、物理安全或SLO，未核代码/视频像素或复现。root R52必要Source/date/逐字PRE有效复用，恢复后重新获本位置窄lease实际写入；R57非作者实际正文/完整邻接及本人注POST通过，本人仅同步此注并实读回，不预授日级验收。

- `SF-2026-ARXIV-2604-14125` — Daily2026-04-17补Apr16；[HiVLA exact-v1](https://arxiv.org/html/2604.14125v1) §4/Eq1–4/§5/T1–4/S1a/T5–6，2+2+2=6，original-coordinate crop→action expert差额深入。仅采用原图局部patch位置与全局/subtask条件接口，保norm口径不一致、条件顺序/模拟真机反侧、planner域训练/误差、异步freshness未验及全费；不采8Hz完整deadline、硬semantic compliance、metric pose或物理安全，未核实现/复现。root R55必要Source/逐字PRE与R58限定自然日通过，按窄lease写入；R59非作者实际正文/完整邻接及本人注POST通过，本人仅同步此注并实读回，不预授日级验收。

- SF-2026-ARXIV-2604-15281 — Daily2026-04-18补Apr17；[R3D exact-v1](https://arxiv.org/html/2604.15281v1) §3–5/Table1–10及必要AppB–E。7深入，BN/LN受控反例与pointdensity/capacity/consumer共同选择为差额；保dense/aux反退、预算/静止帧/pretrain与实机tiny-small/CDM差异，不授所有骨干修复、无梯度干扰或安全部署。root必要Source/date、A13逐字PRE及真实正文/完整邻接/本人注实际POST通过；作者仅同步本注并实读回，不授DAY。未核artifact/复现。

- `SF-2026-ARXIV-2604-15455` — Daily2026-04-21补Apr20；[exact-v1](https://arxiv.org/html/2604.15455v1) §III-A–D/IV TablesI–II/VI及VI-A/B，2+1+2=5，为part关系与whole-pose交接缺口深入；仅采用局部对应/任务关系/整体执行分责，保人工部件/重分割、单demo偶合、稀疏Chamfer/碰撞及小集合枚举边界与全费。fresh非作者R2必要Source、root实际A6 owner/逐字PRE通过，按唯一窄lease写入；root实际真实正文/完整邻接/本人注POST通过，窄lease已释放；作者仅同步本注，不授日级完成，未核artifact/复现。

- `SF-2026-ARXIV-2604-15569` — Daily2026-04-21补Apr20；[exact-v1](https://arxiv.org/html/2604.15569v1) III-B/C/Eq1–12、IV-A–E/TablesI–III、V及AppA/B-D/C TableV，2+1+2=5，为几何warp与动作纠正接口缺口深入。保人工功能点、主文/附录坐标方向差异不照抄、静态/刚体/近source位置、退步切片与制备/训练全费；不授自动affordance、常数费用或物理安全。fresh非作者R2必要Source、root实际A6 owner/修正逐字PRE通过，按唯一窄lease写入；root实际真实正文/完整邻接/本人注POST通过，窄lease已释放；作者仅同步本注，不授日级完成，未核artifact/复现。

- `SF-2026-ARXIV-2604-17880` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17880v1)必要Source与本日SUP有效，原分5，具体接口差额必要深入。仅采用上述条件机制，支持/直接反侧与全费用近正文，不授一般无偏、真值、无损、安全或SLO。root实际owner/逐字PRE及保存正文、完整两侧与本人注POST均通过，窄lease释放；作者行政同步并实际读回；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-17896` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17896v1)必要Source与本日SUP有效，原分5，具体接口差额必要深入。仅采用上述条件机制，支持/直接反侧与全费用近正文，不授一般无偏、真值、无损、安全或SLO。root实际owner/逐字PRE及保存正文、完整两侧与本人注POST均通过，窄lease释放；作者行政同步并实际读回；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-20728` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20728v1)必要机制/评价与直接反侧，2+2+2=6，具体owner缺口受影响深入。采用边界、失败退路与全部费用近正文；仅V1条件一步过滤，V2整路概率桥保中心D，不采物理安全保证。fresh实际必要Source与owner/邻接，root逐字PRE通过并授两段与本注窄lease，作者已保存并顺读完整邻接；root非writer实际新正文/完整前后/本人注POST通过，窄lease释放，仅行政同步；未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2604-20348` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20348v1)A5必要机制/评价与直接反侧，2+1+2=5，A7具体owner差额深入。有限命题/失败退路与全费近文，不授全部主张/安全或生产SLO；fresh必要Source独核、root实际插点/逐字PRE通过并授两段与本注窄lease，作者已保存并顺读完整邻接；root非writer实际新正文/完整前后/本人注POST通过，窄lease释放，仅行政同步；未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2604-20841` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20841v1)A5必要机制/评价及直接反侧，2+2+2=6，A8作者actual具体owner接口差额深入。有限采用命题、失败退路与全费近正文，不授全主张/采样正确性或真实安全；非作者必要Source有效复用，root实际现局部/逐字PRE通过并授单段与本注窄lease，作者已保存并顺读完整邻接；root非writer实际新正文/完整前后/本人注POST通过，窄lease释放，仅行政同步；未核代码/复现，不授DAY。

- `SF-2025-ARXIV-2504-20459` — Daily2025-05-01补Apr30；[SAS-Prompt exact-v1](https://arxiv.org/html/2504.20459v1) III–VI/TablesI–II由root实际必要Source核验，2+2+2=6，controller调制/反馈搜索差额深入；Newton§28有效层复用。保8维attenuation非权重RL/逐周期动作、retrieval与synthesis/模拟与24seed真机人口分账、Rastrigin反退/不同预算及安全限制，全费/旧controller回退近文。Godel实际owner比较/逐字PRE经root核当前完整邻接与末注并授指定单段/marker/本人注窄位，作者已保存并self-read；root§8非writer实际完整新段/两侧/本人注及前他注POST通过，接纳并释放指定窄位，本注仅同步既成事实，不授DAY。未核代码/复现。

- `SF-2025-ARXIV-2505-00091` — Noether，Daily2025-05-03补May2；[exact-v1](https://arxiv.org/abs/2505.00091v1)，2+1+2=5。Ohm§36日期/current、§37受限Source/评分通过；因任务场到局部速度接口缺口深入受影响III-B/C/Execution，不采用不闭合PDE/能力标量化/旋转recipe或无碰撞保证。保二维20模拟UAV、解析器/后端共同变化、无时延数据与全费/退路；未看轨迹像素、核代码或复现。Ohm§38逐字PRE通过，root已授指定单段/marker/本人注窄位，作者已实际保存并self-read，Ohm§39非writer完整新增/两侧/本人注POST通过，root实际消费接纳并释放指定窄位；仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2504-20520` — Daily2025-05-01补Apr30；[exact-v1](https://arxiv.org/html/2504.20520v1)III/IV/V/TablesI–II/VI与current必要域，2+2+2=6，sim多视投影标签与real单视consumer差额深入。保mesh/camera/示教及reward真值资格、有限最佳checkpoint/组合对照、Eq2未闭/全费用与controller退路，不授物理辨识/通用安全/生产保证；未核图像像素/实现/复现。Newton§68必要Source/具体owner/逐字PRE通过，root实际完整当前两侧与本人注后授指定单段窄位；作者已保存并顺读完整新增/两侧/本人注，Newton§76一次非writer实际完整新增/两侧/本人注POST通过，root已消费接纳并释放指定窄位；仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2604-27667` — May02补May1；v1 III–V/Alg1–2/TI–II，2+1+2=5，变动子空间/context与真实接纳差额深入。保OneShot预算/各自90%阈值、早期排序不稳/非全空间、全部rollout费用与无真机边界，未核代码/复现。root C19实际必要Source/actual Ch26 owner/逐字PRE通过；root已授本指定单段与本人注窄lease，作者按原逐字PRE保存并读回完整新增/两侧/本人注，root C20非writer实际完整新增/两侧/本人注POST通过并释放指定窄lease，作者仅行政同步既成事实并读回，不授DAY。

- `SF-2025-ARXIV-2505-00500` — Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00500v1)III–VII/表I–II必要域，2+2+2=6，重建初始化后按episode/DTW配对及RL再塑表示的具体差额。保模拟形状监督/有限动作与task人口、真实示教/RGB/reward适配及全费；不采SDF/InfoNCE未闭recipe、遮挡真几何或无适配迁移。未看像素/视频、核代码或复现；Ohm§71日期/current与§75必要Source/6分/具体owner/逐字PRE通过，root已授PRTS完整段后/行为兑现段前指定一自然段与本人注窄位；作者已实际保存，已完整self-read；Ohm§79一次非writer实际完整新增/两侧/本人注POST通过，root实际完整消费接纳并释放指定窄位；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2505-00527` — Noether，Daily2025-05-03补May2；[exact-v1 partial原件](https://arxiv.org/html/2505.00527v1)§3–7/A–C/Table1–7必要，2+2+2=6。Ohm§71日证/current、§78实际必要Source/评分/唯一Ch26通过；仅训练切分/运行完成代理/空间handoff三接口具体差额深入。保full/half文字冲突、goalpose非物体完成、library范围、原skill反退和全部费用/独立controller退路；不采闭合解析recipe或无碰撞保证。未得完整D/E尾部、未看像素/视频、核实现或复现；root实际读本§52逐字稿/当前完整邻接与本人注后直接PRE通过并授指定单段/本人注窄位；作者已实际保存，已完整self-read，Ohm§97一次非writer实际完整新增/两侧/本人注POST通过，root已实际完整消费接纳并释放指定窄位；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2506-23919` — Daily2025-07-02补Jul1；[World4Omni exact-v1](https://arxiv.org/html/2506.23919v1)§3.1–3.4/4.1–4.7/5/Tables1–2必要Source，2+2+2=6，编辑目标→几何proposal→低层planner/controller接口差额深入。Newton§18/26实际Source/分数/唯一Ch26 gap通过，作者当前完整两侧及拟稿已读；不回填Goal-VLA后版。保自产context非真实新观察、background一致未评、跨baseline输入/工具/预训不配、四task各50trial与重复35%非独立证据、真机缺trial分母/闭环及精细抓取失败、完整费用；不授action-conditioned动力学正确、任意本体/真实安全或全SLO。未看图片/视频/核API实现/复现，版本化与验收退路是本项目推断。Newton§32逐字PRE通过，root实际完整稿/当前两侧及本人拟注后授本单段/marker/本人注精确位；Godel按稿保存，Newton§34实际非writer完整新增/两侧/本人注POST通过，root已实际完整读回接纳并释放该精确位。本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2505-00562` — Noether，Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00562v1)§3–6/Impact/A.1–3必要，2+2+2=6。Ohm71日证/current、88受限Source通过；规格tree→trajectory consumer具体差额深入，保1-WL不授任意GCN完备、solver式未齐、1024择优/split不明、Dubins/Franka反退及全费。未看像素/B-C全扩展、核代码或复现；root已实际读Ohm109稿/当前完整邻接与本人注并授指定单段/本人注；作者已实际保存并完整self-read，Ohm114实际完整新增/两侧/本人注非writerPOST通过，root已实际消费接纳并释放该指定窄位；非日级DAY。

- `SF-2025-ARXIV-2506-21853` — Boyle，Daily2025-07-01补Jun30；[exact-v1](https://arxiv.org/html/2506.21853v1)§3–4/T1–2与直接失败段，2+2+2=6，仅planner waypoint与低层可达支持分责。保训练可达保证/部署失配、privileged teacher/student、仿真LLM与真机A*+动捕、课程/全费用，不授任意地形安全或生产实时；未核代码/像素/实机/复现。root本日§70实际必要Source/当前owner/作者§71.1逐字PRE通过并授指定一段与本人注；Boyle按许可实际保存并完整self-read；root本日§71已实际完整新段/两侧/本人注非writer POST通过，接纳6分实际整合并释放指定位置，非DAY。

- `SF-2025-ARXIV-2505-00690` — Noether，Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00690v1)§3.1–3.3/6/7、C.1–3/必要导航训练设置及限制，Ohm129日证/current、137实际Source/2+1+2=5/唯一Ch26小差额通过。仅取常驻asset与非同scene GPU batch接口，保scene覆盖混杂、单L40S/随机action速度测试与完整loop分母、内存单位未明/图caption冲突及全费；不采异步learner、物理隔离已验、多GPU线性或实机安全。作者实读范围见76，reader额外域不冒writer已读；未看像素/核实现或复现，Ohm139逐字PRE/root已实际读稿/完整两侧/末注后授指定单段与本人注；作者已真实保存，已完整self-read新增/完整两侧/本人注，Ohm145已实际非writer完整新增/完整两侧/本人注POST通过，按root最新一次POST即生效规则，本指定窄位已生效释放；本注仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-05126` — Daily2026-05-08补May07；[exact-v1](https://arxiv.org/html/2605.05126v1) §4 Eq3–21/§5 Tables1–7/G.1，6分，具体owner差额深入。仅采用正文局部接口；保在线几何/训练future分责、1/16实机退化、15-trial、sim/real不同batch/chunk，72.7非闭环Hz。未核实现或复现。

- `SF-2025-ARXIV-2505-00693` — Noether，Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00693v1)§3–7/式1–5/表1–4必要，Ohm110日证/current、144实际Source/2+1+2=5/唯一Ch26具体差额通过。仅取用户图示→semantic/function与symbol keypoint两消费者及RGB-D/低层分工；保SE3差/arccos方向/零guard未闭、table均值/试次不齐、成功子群/画法反退/后端混杂、未读附录与全费。不采完整控制recipe、通用画法/端侧已部署或真实安全；未看图/轨迹视频、核实现/机器人或复现；Ohm147逐字PRE通过；root已实读逐字稿/完整邻接并授本精确一段/本人注，作者已按稿保存并完整self-read；Ohm159已实际完整新增/两侧/本人注非writer POST通过，按root一次POST即生效授权，本指定窄位生效释放。本注仅同步既成事实，不授DAY。
- `SF-2025-ARXIV-2506-23125` — Godel，Daily2025-07-02补Jul1；[exact-v1](https://arxiv.org/html/2506.23125v1)III–V/Alg1/TablesI–IV必要，Newton§102真实Source通过，2+1+2=5。仅训练辅助transition与无辅助部署分责，保box增界/有限零力未闭、privileged/随机mask与任务人口、backflip未真机及全费，不采通用reward recipe/加速或控制安全。未看曲线视频/核代码/复现，撤援独立验收与退路为项目推断；root已协调指定单段/本人注；已实际保存并作者完整自读；Newton§105真实非writer完整新增/两侧/本人注POST通过，已生效释放指定窄位。

- `SF-2025-ARXIV-2507-00990` — Boyle，Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.00990v1)§3–5、AppC/D/H/I/J必要域，2+2+2=6/具体owner差额深入。仅采用生成参考→真实深度/物体位姿→抓持相对变换→真实反馈的有限分工；保刚性抓持/首帧标定限制、筛选fail-open、任务终点/改造baseline与全费，不授新滑移更新算法、通用安全/实时性。未核全prompt附录/图视频、实现或复现；root§38已实际必要Source/6分/具体gap/逐字PRE通过并授本窄位；Boyle已按批准稿实际保存并完整self-read，root§40已实际完整新增/完整直接两侧/本人注及限定diff-check非writer POST通过，本指定窄位生效释放；仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2507-00677` — Boyle，Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.00677v1)III–VIII/Eq1–11/TI–III必要，2+2+2=6，Ch26物理修复库/kinematic合成/残差执行小gap深入。仅采producer支持/生成closure与反馈分责，保critic特权、模式稀疏/高命令和混技能反退、实机收紧/统计与全费，不授无监督直接动作、全局可行或硬deadline/安全。未看全部图/视频、核实现/复现；root62已实际III–VIII/三表必要Source/6分/当前完整邻接与66.1逐字PRE通过并授指定单段/本人注；作者已按许可真实保存并self-read完整直接两侧/本人注，root66已实际完整新增/完整直接两侧/本人注非writer POST及两层限定diff-check通过，本指定窄位生效释放；不代整日DAY。

- `SF-2026-ARXIV-2605-13435` — Daily2026-05-15补May14；[exact-v1](https://arxiv.org/html/2605.13435v1)§3/4 Eqs7–10/Alg1/§5.2–5.5 T1–2/G必要，2+1+3=6。只采deterministic/zero-inner-reward/γ1下inner value与velocity更新，保免BPTT非免solver、两网movingtarget/动作维度反退与全费；OGBench std8/adv12seeds不混，不授稳定定理/通用VLA迁移或执行安全，未核代码/复现。

- `SF-2025-ARXIV-2509-01728` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.01728v1) §3/4、B必要前提、C权重反侧/§6，2+1+2=5。仅下一步安全不变式mask/soft重权，保初态/非空/准确模型、硬固定fallback持平且成功退步/soft违例、单SPOC仿真/真机future及全费/独立controller退路；不授任意STL或物理安全，未核实现/复现。Ohm§3/6实际日期/Source/评分/具体owner/PRE通过，root仅协调08190独立marker后/beliefshield前本单段/独立marker/本人注；已实际保存并完整自读；Ohm§27一次真实非writer完整新增/完整直接两侧/本人注POST通过，依root精确协调本指定窄位已生效释放；仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2507-00833` — Boyle，Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.00833v1)§2–3/5–6/T1–2/AppA–C/T3–4/E4/F必要实际读，2+2+2=6，Ch26关系约束producer/检查权限/演示consumer差额深入。保预标注/原子库、ignorelist非安全、模拟state与代码恢复分责、token/示教非单调及全费；不授sim2real/完整MCTS实现。未核全G代码/所有图像/实现/复现，root113已实际必要Source/当前owner/107.1逐字PRE通过并授指定窄位，作者按批准稿真实写入；root117已实际完整新增/完整直接两侧/本人注非writer POST及限定两层检查通过，接纳生效并释放该窄位；四项合计第36实际整合，仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2509-02055` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.02055v1) §4–6必要、AppD/E三算法/F/G，2+1+2=5。仅训练参照与部署consumer分责，Eq9/Alg3不误报冲突；保flow拟合方向/近端未闭、单Gaussian非物理对齐、局部任务退步/单轨迹force/全费，不采用准确flow recipe、通用保知识或安全保证；未核全附录/像素/实现或复现。Ohm§40真实必要Source/正式评分/具体owner与逐字PRE通过，root仅协调本批准单段/独立marker/本人注；已实际保存并经Ohm§43一次真实完整新增/完整直接两侧/本人注POST通过，本指定窄位即时生效释放；不预整日DAY。

- `SF-2026-ARXIV-2605-13321` — Daily2026-05-15补May14；[exact-v1](https://arxiv.org/html/2605.13321v1)III/IV-A–D/Eqs1–13/V-A–D/T1–8必要，2+1+2=5/动态node的当前crop与forecast分责差额深入，readerR106独核，V-D实机必要域一次复用。保6帧/预测3帧非真实intent、softloss非shield、TCR反侧/有限office实机与2A6000/等待/VLM全费；current仅v1，未核实现/复现。

- `SF-2026-ARXIV-2605-13328` — Daily2026-05-15补May14；[exact-v1](https://arxiv.org/html/2605.13328v1)§4–5/Eqs1–4/T1–2/B1/Alg1/B3/C1–2/T4/D必要，2+1+2=5/targetprior输入与stereo/action-depth consumer差额深入，readerR105独核。保额外目标/pose权限、Alg1不照kernel、RxR与fuzzy反侧、BF16/B512/176+688GPUh及G1/ZED云全费；current仅v1，未核实现/复现。

- `SF-2026-ARXIV-2605-12622` — Daily2026-05-15补May14；[exact-v1](https://arxiv.org/html/2605.12622v1)§2.1–2.3/Eqs1–2、§3.1–3.5/T1–3/§5、B3/C必要由readerR120一次独核，2+2+2=6。保20closedset/parse非安全、future监督/prev-intent/FIFO身份、438val有限RFS与TR/蒸馏反退、8GPU BF16与全部费用；current v2无具体纠错说明不全比，不计May14第二事件，未核实现/复现或驾驶安全。

- `SF-2026-ARXIV-2605-14950` — Daily2026-05-16补May15；[exact-v1](https://arxiv.org/html/2605.14950v1)§3/Eq1–8、5/T3、7、B1–2/D1/E–F必要，2+2+2=6。仅globalgeometry descriptor→FiLM调原VLM序列的action条件接口；保池化失位、额外encoder/最终全解冻、预算未配平和接触失败，不授坐标真值/2D主导因果/控制deadline。未核图5像素、实现或复现。

- `SF-2026-ARXIV-2605-15964` — exact-v1§3–6/Eq1–13/T1–2/A1–5/A8–9必要域，A46/R99独核，2+2+2=6。只latent预测→waypoint→真实新latent替换自产历史；保γ同j组标准化抵消、action-density/reference recipe未闭、teacher/预算混杂、retreat/EasyNDTW反退、实机外部定位与通信/全费，不授强credit或安全；未核图像/视频/repo/复现。

- `SF-2025-ARXIV-2509-03658` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.03658v1)作者及Newton19实际§3–6/Eq1–4/Tables1–3必要域，2+1+2=5，data-fit PCA/双归一codec与proposal消费具体差额深入。保whiten/390vs400、variance/重构与sampler表文冲突、expert未来goal/zero-embedding不对称、K20与非同split及全费，不采SOTA/安全或实时。未核代码/像素/全Appendix或复现；本段控制/资产验收为项目推导，Newton23逐字PRE与root本精确位已协调；本一自然段/独立marker/本人注已真实保存；Newton29一次实际非writer完整新增/两侧/本人注POST通过，按root已协调本指定窄位即时生效释放，不预整日DAY。

- `SF-2026-ARXIV-2605-15836` — Daily2026-05-19补May18；exact-v1 III–IV/Eq1–6/TI–IV/现实限制，A58.2/R136，2+2+2=6。只mask代理初始化→无mask动作消费者；保逐点/时序不保证、Stack15/跨sim反退/更多demo差缩、TII口径和TIV混杂，全部controller/两encoder/训练费，不授实机安全、实现或复现。

- `SF-2025-ARXIV-2509-04018` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.04018v1)Cicero旧III-A/C/D/E/IV-A/D/E与Newton49实际III-B/D/E、IV-A/B/C/V及相关表/captions直接复用，2+2+2=6。仅夹爪事件/至多3次supervisor修正proposal与pose/gripper分路历史融合；保伪失败/盲区、坐标及Eq18抵消、TableVI均值未合与全费，不授完整recipe/物理安全/实时。未核代码、全像素/机器人或复现；作者当前完整邻接已读，Newton69逐字PRE通过，root已协调本指定精确位；本批准单段/独立marker/本人注已真实保存，Newton72一次真实非writer完整新增/直接完整两侧/本人注POST通过，本指定窄位已生效释放；仅记录既成事实，不预整日DAY。

- `SF-2025-ARXIV-2509-04324` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.04324v1)作者旧必要域与Newton65完整§3/4/Alg1、5.1–5.3/相关表图注/6直接复用，2+1+2=5。仅sensor安装物理干涉与可见性/混淆双侧接口；保15对象/10健康人口、purse等反退、Eq2单位/仲裁未闭、5.3表文冲突与全费，不采临床/控制recipe/安全或10fps deadline。未看视频/像素、核实现/患者或复现；作者当前完整owner邻接已读，Newton70逐字PRE通过，root已协调本指定精确位；本批准一自然段/独立marker/本人注已真实保存，Newton76一次真实非writer完整新增/直接完整两侧/本人注POST通过，本指定窄位已生效释放，不预整日DAY。

- `SF-2025-ARXIV-2509-02983` — Boyle，Daily2025-09-05补Sep4；[exact-v1](https://arxiv.org/html/2509.02983v1)III–VII/主TI–V/IV必要原公式与caption，2+2+2=6。仅固定辅助depth读出→适配encoder→原动作consumer的双重验收；保规划/MPC示教、goal与reference、深度非几何/行为证书、成功容碰/条件分母、局部反退与全部费用。未核PUDE实现/图视频/实机复现，不授海域安全或实时。root§50实际必要Source/6分/具体gap及作者73.1逐字PRE通过并授指定一段/本人注；Boyle已依许可实际写入并完整self-read；root51已一次真实非writer完整新增/两侧/本人注POST与限定两层检查通过，本指定位即时生效释放、第19整合，仅同步既成事实，不授DAY。
- `SF-2026-ARXIV-2610-04607` — [exact-v1](https://arxiv.org/html/2610.04607v1)，Daily2026-10-07/Oct6窗，2+2+2=6；仅v1非Oct9 v2，reader2 R2-28必要Source/date/owner，§3–5/T1–5/A.3/A.7；literal PRE/实际POST另记，未核代码或复现。
- `SF-2026-ARXIV-2610-04009` — [exact-v1](https://arxiv.org/html/2610.04009v1)，Daily2026-10-07/Oct6窗，2+2+2=6；root R13必要§III–V及日期、in-domain／humanvideo ladder；literal PRE/实际POST另记，未核代码或复现。
- `SF-2026-ARXIV-2610-04391` — [exact-v1](https://arxiv.org/html/2610.04391v1)，Daily2026-10-07/Oct6窗，2+2+2=6；root R13必要§III–V及日期、gate／override／freshchunk与paired/ablation反侧；literal PRE/实际POST另记，未核代码或复现。
- `SF-2026-ARXIV-2610-04659` — [exact-v1](https://arxiv.org/html/2610.04659v1)，Daily2026-10-07/Oct6窗，2+2+2=6；reader2 R2-30必要Source/date/owner，方法/等compute/A.9–10与控制反侧；literal PRE/实际POST另记，未核代码或复现。

- `SF-2025-ARXIV-2509-06932` — Darwin继任Godel，Daily2025-09-10补Sep9；Bacon§43独立[LLaDA-VLA exact-v1](https://arxiv.org/html/2509.06932v1)§3/Eq1–8/§4.1–4.2/T1–6/4.3文字/5必要域，作者直接复用有效原证并实际Ch26/24 owner交接与完整两侧对读，2+2+2=6，具体gap/物理采用必要反侧深入。仅动作schema下local action-class监督/采样支持与整action confidence组→组内token保留分责；保confidence非joint/可执行、reveal非物理次序、保留集合/schedule未闭、长chunk/任务反退、表文数字/任务身份冲突及全费，不采完整recipe/通用速度或物理安全。未核图像/视频/代码/实现或复现；Source/评分/唯一Ch26小gap已过，逐字PRE已过，root新授本原一段/独立marker/本人note精确位后已实际保存；Bacon§51一次真实非writer完整新增/完整直接两侧/本人注/限定差额POST通过，本指定窄位即时生效释放。本注仅行政同步既成事实，不重Source/正文或等root第三核，不预日级。

- `SF-2026-ARXIV-2605-20433` — Daily2026-05-22补May21；exact-v1 III–VIII/Eq6–17/TI–III必要域，2+2+2=6。作者及root R30必要Source/date/具体owner/PRE通过；仅采row/column边际与merge分责，均匀坍缩仅在column边际满足且均匀时，不把五次Sinkhorn视作精确收敛。保固定非均匀merge反侧、LOO非因果、subquery对照/参数口径、三任务/模拟重启及全费，不采物理安全/尾deadline或实现复现。本单段按R30指定窄位保存并自读，待一次真实非writer POST，不预授整合或DAY。 root R32已实际完整新增/完整直接两侧/本人注非writer POST通过，指定窄位生效释放；原待POST为过程态，现仅同步既成事实、不第三Source/POST，不授DAY。

- `SF-2025-ARXIV-2509-08813` — Carson，Daily2025-09-12补Sep11，exact-v1 III–VIII必要机制/式/表与退化域，2+2+2=6。Zeno31首Source及Carson非请求者实际核，仅FM重建/robot运动联合尺度外参桥，保平面z后标定、静态刚性/可观测性、pattern反侧及全费；未核全像素/实现/复现。Zeno37正式采用/唯一Ch26差额/原逐字PRE已过，root新授完整归一化退路三行后/solid-angle首段前仅原一段/独立marker/本人注；已按原稿保存，Zeno43一次真实nonwriter完整新增/完整直接两侧/本人注/限定差额POST已通过，本指定窄位生效释放，不等root第三读，不授DAY。

- `SF-2025-ARXIV-2509-08820` — Carson，Daily2025-09-12补Sep11，exact-v1 §3/4/6及A1/A5–8必要，2+2+2=6。Zeno32首Source及Carson非请求者实际核，仅额外标注RGB→VLA/二试训练与同源反馈接口；保失败/非单调、CR/条件人口/表间冲突和全费，不采用化学成果或安全保证。Zeno38正式采用/唯一Ch26差额/原逐字PRE、42仅root指定措辞差额通过，root对01618 inline后/RoVI首段前改后原段/独立marker/本人注的预授权已生效；已按改后原稿保存，Zeno45一次真实nonwriter完整新增/完整直接两侧/本人注/限定差额POST已通过，本指定窄位生效释放，不等root第三读，不授DAY。未核实现/复现。

- `SF-2025-ARXIV-2509-06953` — Darwin继任Godel，Daily2025-09-10补Sep9；Bacon§62独立[DRP exact-v1](https://arxiv.org/html/2509.06953v1)§3–6/Appendix A–G/Tables1–7必要安全域，作者完整消费有效原证并实际Ch26 owner/完整两侧对读，2+2+2=6。仅动态点→输入joint-goal proposal→learned pointcloud motion consumer；保目标可静态不可达、静态privileged teacher非动态保证、点差身份/距离平方口径、碰撞与reach分母/任务反退、局部300Hz/3.48ms非完整deadline与全费。不采shield/稳定安全保证/积分recipe/全任务优；未核图像/视频/代码/实现/机器人运行或复现，必要Source/原6分/唯一Ch26窄gap与逐字PRE65已过，root新授该原一段/独立marker/本人注后实际保存；Bacon§69一次真实nonwriter完整新增/完整直接两侧/本人注及限定差额POST通过，本窄位生效释放，不等root第三读，不预日级。

- `SF-2025-ARXIV-2509-06201` — Darwin继任Godel，Daily2025-09-10补Sep9；[Grasp-MPC exact-v1](https://arxiv.org/html/2509.06201v1)III–VII/Eq1–6/Appendix A/C–J/Eq7–9/TI必要域，2+2+2=6。Bacon§87必要安全Source/原分/唯一Ch26窄gap通过；仅离线proxy→TD cost-to-go→MPC task成本与独立几何/真实执行分责，保未物理验证轨迹/非校准成功概率、无对象dynamics/shield、discount/terminal未闭、条件分母/retrieve失败、ensemble与全费/step非deadline。不采完整solver recipe/等价最优、普遍安全或性能；未核B曲线/图像视频/实现权重/机器人运行或复现，逐字PRE/root新位/实际POST按后到事实记，不预DAY。 Bacon§88逐字PRE/root新精确位后实际保存，§93一次真实nonwriter完整新增/完整两侧/本人注POST通过，第13实际整合生效释放；仅同步既成事实，不第三读原证/书段，不授DAY。

- `SF-2025-ARXIV-2509-06031` — Darwin继任Godel，Daily2025-09-10补Sep9；Bacon§111复用其§67已实际完整[ZLATTE exact-v1](https://arxiv.org/html/2509.06031v1)III-A–E/IV-A–C/V必要几何/force/observer与设置/反侧域，作者实际完整消费有效Source/原2+1+2=5/唯一Ch26窄gap并对读当前完整邻接。仅surface条件下单约束失败/联合才失败→range vs intensity/order修订分流；保同解析共错、五近waypoint非全轨迹、失败非唯一根因/用户条件不可静默放宽、可行/碰撞不继承及全部几何/调用/IK/controller费。不采完整优化recipe、全局feasibility/安全或实时保证，不回填v2 GELATO；未看像素/精确曲线、核完整LLM prompt/schema/代码或机器人运行复现，逐字PRE/root新位/实际POST按后到事实记，不预DAY。

- `SF-2025-ARXIV-2509-08160` — Carson，Daily2025-09-12补Sep11；[exact-v1](https://arxiv.org/html/2509.08160v1)§2–5/Alg1–3/T1–3/A1–3/T4–6必要。2+2+2=6，single/dual生成支持与全队列冲突搜索/执行分责；保self/plane不可修、三体耦合/形态支持、best-effort与t*时标未闭、排bin/object碰撞和独立grasp controller、QL50→10预算共变及全部示教/训练/模拟/执行费，不采永久避碰/任意规模或实时保证。未核全像素/代码/机器人运行或复现；Zeno99必要Source/正式6与真实gap、100修后逐字PRE已通过，root新授本指定原一段/独立marker/本人注已真实保存，Zeno110一次实际完整新增/完整直接两侧/本人注/限定diff POST通过，第12整合生效释放；仅同步既成事实，不预DAY。

- `SF-2025-ARXIV-2509-08775` — Carson，Daily2025-09-12补Sep11；[exact-v1](https://arxiv.org/html/2509.08775v1)§3–8/两算法/T1–3/A1–3/B–D必要。2+2+2=6，仅轨迹/backup联合clean相容性反馈与末端硬验分责；保SNIS/posterior/support/零权重、采样非hardfeasible、TopLeft/非零violation/分母、325步与N×NK和全部训练/求解/控制费。未核全像素/视频/实现或复现；Zeno117首Source相合，Zeno123必要Source/正式分/具体gap与逐字PRE已通过，root新授本指定原一段/独立marker/本人注已真实保存，Zeno130一次实际完整新增/完整两侧/本人注/限定diff nonwriter POST通过，第18整合生效释放，不预DAY。

- `SF-2025-ARXIV-2509-05614` — Daily `2025-09-10`；Darwin继任Godel，Bacon153首必要稿/作者115一次非准备者核。exact-v1 §3–7/9–10/式1–10/Alg1/T1–4必要域，原2+2+2=6；仅历史/当前三候选、跨层EMA及动作粒度proxy的联合接口，非无损speculation或contact gate。保动作时点/比例/印式未闭、全仿真、任务反退和完整费用/原视觉与controller退路。未核图像/视频、代码/机器人或复现，不回填v3真机，不预POST/DAY。

- `SF-2025-ARXIV-2509-09674` — Carson，Daily2025-09-13补Sep12；[exact-v1](https://arxiv.org/html/2509.09674v1) §3/Listing3/T1–7/§5–6必要域，R23/Zeno52正式2+2+2=6/唯一Ch26窄gap通过。只categorical action-token闭环group outcome与all-same人口/成功先验条件，通用GRPO估计不在此重推。保0→0、无重采硬cap、输入/head/SFT改变、额外sim费用与真机表文冲突，不授新能力因果/无示教/全预算净速或安全。未核全像素/视频/实现或复现；root直接逐字PRE通过并新授R38原三项后真实保存，Zeno56一次实际完整nonwriter POST通过，第8整合生效释放；仅同步既成事实，不第三核或预DAY。

- `SF-2025-ARXIV-2509-09090` — Carson，Daily2025-09-13补Sep12；[exact-v1](https://arxiv.org/html/2509.09090v1)§3–5/式1–6/T1–4必要域，R31首Source/Zeno83一次独核，正式2+2+2=6，唯一Ch26。只量化改变selector→query候选/pose投影保护与FPS同预算分验；保坐标/时点/guard与分项反退，全费不授1.93实测净SLO、量化不变或安全。memory14.3→7.6约46.9%不混BOP73.7%，未核全像素/kernel/机器人/复现；Zeno87逐字PRE/root本次精确新授已过，作者按R58原三项真实保存，Zeno96唯一实际nonwriter完整新增/完整直接两侧/本人注/限定diff POST通过，第15实际整合生效并释放指定窄位；本注仅同步既成事实，不第三核或预DAY。

- `SF-2025-ARXIV-2509-09560` — Carson，Daily2025-09-13补Sep12；[exact-v1](https://arxiv.org/html/2509.09560v1)§3.2–7/Eq1–2/T1–2必要域，Zeno130首Source/Carson R88一次必要采用，正式2+2+2=6，唯一Ch26。只生成内stage刷新已完成条件与同snapshot因果前缀共享，保AR旧KV失效/diffusion不同latent不合、offset/感知时延、运行点反退与全部费用；不采任意最新/无损、全局最优或物理安全，RT2星仅LLaRa7B。未核全曲线像素、代码/真机或复现；Zeno142逐字PRE/root本次fresh新授已过，作者按R88原三项真实保存，Zeno146唯一actual完整POST通过，I27生效/窄位释放，未DAY。

- `SF-2025-ARXIV-2509-09332` — Carson，Daily2025-09-13补Sep12；[exact-v1](https://arxiv.org/html/2509.09332v1)§3–4/Eq1–12/T1–5/A–D/F必要域，Zeno136首Source/Carson R89一次必要采用，正式2+2+2=6，唯一Ch26。只课程任务分×本体可行性到独立consumer的训练交接，不重计已覆盖geometrygate；保format/relativeadvantage非hardshield、VQA最优与执行可行分母、低层瓶颈反侧、配置冲突及全费。F两真机例非trial安全率，未核全像素/视频/代码或复现；Zeno143逐字PRE/root本次fresh新授已过，作者按R89原三项真实保存，Zeno147唯一actual完整POST通过，I28生效/窄位释放，未DAY。

- `SF-2025-ARXIV-2509-09372` — Carson，Daily2025-09-13补Sep12；[exact-v1](https://arxiv.org/html/2509.09372v1)§3–6/Eq1–2/T2–8/A/C/E/F/H必要域，Zeno160首Source/Carson R104一次必要采用，正式2+2+2=6，唯一Ch26。只同层Raw/AQ+proprio双读取/Raw有符号零初注入到actionconsumer，不授最优条件/语言保真或物理安全；保LoRA/freeze两协议、单层子任务反侧、chunk吞吐/新观测频率与全费，不采用8h consumer端到端保证。未核全图/实际代码/模型/训练或真机复现；Zeno164逐字PRE/root本次fresh新授已过，作者按R104原三项真实保存，Zeno166唯一actual完整POST通过，I33生效/窄位释放，未DAY。

- `SF-2025-ARXIV-2509-06233` — Darwin，Daily2025-09-10补Sep9；exact-v1 §3–5/T1–3、Limitations、A1.1/T4、B2–4/T5–7、C/D必要域，2+1+2=5；Bacon271首必要/作者215一次采用。仅双对象功能面→任务代价→终态pose/独立IK与controller接口，保无直接语言grounding、关键表面可见/终态非路径、T4/多视/实机反侧及全费，不授完整recipe/任意one-shot或安全；未核图11函数像素/实现/实机或复现。

- `SF-2026-ARXIV-2605-30484` — 作者jun02_supp_author_b；Daily2026-06-02补Jun01；exact-v1 §3–4/6必要域，原2+2+2=6，唯一Ch26。只FK本体future tracks→隔离track梯度→保留residual，保原action梯度/whole-scene反侧/完整费用与controller退路；不授冻结VLM、零新增计算或安全。root R62必要Source/完整邻接/原B1 PRE通过并新授窄位，作者按原段/marker保存，root R64唯一实际非writer POST通过生效释放；未核实现/复现，不预DAY。

- `SF-2026-ARXIV-2605-31271` — 作者jun02_supp_author_b；Daily2026-06-02补Jun01；exact-v1 §3–4/6/A–B必要域，原2+2+2=6，唯一Ch26。只fine-label/coarse-verification与turn-specific训练反馈，保阈值噪声/predicted饱和/非环境双闭环/全费；不授真实驾驶安全。root R62必要Source/完整邻接/原B2 PRE通过并新授窄位，作者按原段/marker保存，root R64唯一实际非writer POST通过生效释放；未核实现/复现，不预DAY。

- `SF-2025-ARXIV-2509-10317` — Carson，Daily2025-09-16补Sep15BJT；root首最小域、本人REPAIR17一次非准备者采用exact-v1 §2.3/4–7/Alg1/T2，2+1+2=5。仅生成动作tag与部件/层级资源仲裁分权；保priority/parent分支/实际完成状态未闭、五/十tour分母、重复选择/等效margin与全费，不采无人调试/物理安全/人类等效。2026v2重大修订不回填v1，未核ROS/视频/代码/复现；Zeno37必要正式层/原三项PRE通过，root本轮fresh授本精确位，作者实际保存原三项，Zeno44唯一完整nonwriter actualPOST通过，I5生效/位释放，未DAY。

- `SF-2025-ARXIV-2509-10454` — Carson，Daily2025-09-16补Sep15BJT；Zeno72首必要准备，本人REPAIR46实际一次离线非准备者采用exact-v1 §3/4/T1–2及B–G必要条件/反侧、notice，2+1+2=5。仅对象多坐标候选/无可行后继回溯分工；保巧合地标漏触发、SR/SPL分离、约束编码非语义/安全、有限实机分母/全费，不授全局最优/有界终止或免费部署。未核像素/实现或复现；Zeno90原三项PRE通过，root本轮fresh授本精确位，作者按原三项实际保存；Zeno同模型容量失败后root协调改由root唯一非writer actualPOST，ROOT_ADMISSION§13已实际完整核并定点关闭本注责任残差，通过生效为I8/位释放，未DAY。

- `SF-2025-ARXIV-2509-10416` — Carson，Daily2025-09-16补Sep15BJT；Zeno119首必要准备，本人REPAIR72一次实际采用exact-v1 III/式1–5/IV/表I/V与notice，2+2+2=6/唯一Ch26。只关系图/运动线索的阶段意图与平移/旋转控制权分责，明确闭爪后两类自由度自动接管；不授校准意图、路径/接触安全或全程人控。保banana任务反慢、有限真机分母、全费与direct-teleop/低层控制及停机接管要求，后者非声称原文已实现shield。未核视频/像素/prompt/代码或复现；Zeno125原三项/完整邻接逐字PRE通过，root本轮fresh仅授原三项后本人真实保存，Zeno131唯一实际完整nonwriter POST通过，I15生效且窄位释放；未作日级验收。

- `SF-2025-ARXIV-2509-10284` — Carson，Daily2025-09-16补Sep15BJT；Zeno133首必要包，本人REPAIR81一次实际采用exact-v1 §3/Alg1/§4–6与notice、旧出版方摘要角色，2+1+2=5/唯一Ch26。只依赖传播后的超基线等待触发位置，不重计ADG/旧三层架构；保整体slack/mitigation公式缺口、random调用/时点混杂、均值中位尾部和全费退路，不授最优触发、27.37%保证或物理安全。独立controller/停机与人工接管是采用要求，不冒原文已实现全部guard；未核图像素/代码或复现。Zeno148原三项/完整邻接纯PRE通过，root本轮fresh仅授本精确位后本人真实保存；Zeno149唯一实际完整nonwriter POST通过，I16生效且窄位释放；未作日级验收。

- `SF-2025-ARXIV-2509-10247` — root，Daily2025-09-16补Sep15BJT；Zeno147首准备，Carson87明确让出后root17实际一次采用exact-v1 III式1–6/IV表I与直接反侧/V、原日期字段，2+1+2=5/唯一Ch26。只短程可信动力学dense目标与末端稀疏任务value分责，不重计SHAC/通用critic或采用无偏/普胜；保privileged输入、朝向/传感梯度、FPS与全训练、Gazebo/真机状态和全费退路。未核像素/实现/ONNX或复现；Zeno161原三项/完整两侧纯PRE通过，root本轮fresh原SimPT/子空间搜索完整段与绑定后实际保存并自读；Zeno164唯一实际完整nonwriter POST通过，本日按真实顺序为I18，窄位生效释放；未作整日验收。

- `SF-2025-ARXIV-2509-09893` — Carson，Daily2025-09-16补Sep15BJT；Zeno243首必要exact-v1/本人REPAIR139一次不同角色必要采用，正式2+1+2=5/唯一Ch26，140原三项与完整两侧经Zeno253纯PRE通过，root本轮fresh仅授完整00677段及独立marker后/RIGVid00990完整段及marker前；本人已按原稿真实保存，Zeno282唯一actual完整nonwriter POST通过，本日按真实顺序I32即时生效/窄位释放；仅同步既成事实，不第三Source/书段或预DAY。只标注扰动范围→实体逆录恢复段→同示教后缀/进展及采集训练控制分验；球/端点不授全身连续安全，保失败/总费用和示教controller退路，不采原未闭跨任务均值/强安全或本次截断未补的精确省时数字。本人无GET、图像素/代码/视频/真机或复现，后到层仅真实同步，不预POST/DAY。

- `SF-2025-ARXIV-2509-11197` — Bernoulli，Daily2025-09-17补Sep16；[exact-v1](https://arxiv.org/html/2509.11197v1)必要III–V/Eq1–8/TI–III及Fig5实际像素，2+1+2=5/唯一MULTIMODAL-EMBODIED-VLA Ch26小gap，Lovelace154必要Source/owner通过。只几何候选→camera条件未来→逐候选语义叙述→真实新观察进度的供给链；保encoder/式符号未齐、质量/净费用分责、真机20trial与正文每task三次口径未齐及全部生成/控制费用，不授想象真值、独立safety或普遍SLO。未核全图/原组件代码/真机复现；Lovelace155原三项纯PRE通过，root本轮fresh仅授本精确位，Bernoulli已按原三项实际保存并完整自读新增/直接两侧/本人注；Lovelace160唯一actual完整非writer POST通过，I25即时生效且指定窄位释放；仅同步既成结果，未DAY。

- `SF-2025-ARXIV-2509-11417` — Bernoulli，Daily2025-09-17补Sep16；[exact-v1](https://arxiv.org/html/2509.11417v1)完整必要III–V/TI–V及直接反侧，2+1+2=5/唯一MULTIMODAL-EMBODIED-VLA Ch26小gap，Lovelace163必要Source/owner通过。只部署固定/可训练视觉直接concat、共享字符动作consumer与联合监督分责，保π0换flow、50/50数据非梯度平衡、各task反退、25trial/硬件与延迟及全部训练控制费用，不授表示无损/单组件唯一因果或物理安全。F4/F5只正文/caption未像素，不补精数；未核代码/真机或复现。Lovelace165原三项纯PRE通过，root本轮fresh仅授本精确位后Bernoulli已按原三项真实保存并完整自读新增/直接两侧/本人注；Lovelace168唯一actual完整非writer POST通过，I27即时生效且指定窄位释放；只同步既成事实，未DAY。

- `SF-2025-ARXIV-2509-11766` — Bernoulli，Daily2025-09-17补Sep16；[exact-v1](https://arxiv.org/html/2509.11766v1) S2–6/T1–3必要域，L180最小层及L185后必要首包→作者142一次采用，2+1+2=5/唯一MULTIMODAL-EMBODIED-VLA Ch26。仅离散VL/action先验→静态FFN下freeze-flow/joint权限与可选中间c的action消费分验；保drop/gate未闭、非全程隔离/全可微、VQA/训练人口混杂、任务反退/进度非success及全费，不授异步SLO或物理安全。未架构/曲线全像素、训练/机器人代码或实机复现。L193原三项纯PRE及root本轮fresh指定窄位通过，Bernoulli按147原三项真实保存；完整新增/直接两侧/本人注已实际自读，L197唯一actual完整POST通过，I32生效/指定窄位释放，仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2606-16253` — Daily2026-06-17补Jun16；exact-v1 §3–5/Eq2–5/T1、§7与AppA/C–F必要域，2+2+2=6，线上视觉codec与mask对端历史重建、tilted-rate及动作质量具体差额深入。保seed42/部件时延、极低rate/alpha失败、无语言grounding、差链路未测和精细任务反侧；未核代码/复现。root整体PRE及实际SAVE后POST分别记录本日SUP_REVIEW，不预签整日。

- `SF-2026-ARXIV-2606-14981` — Daily2026-06-17补Jun16；exact-v1 §3–6/A1–2/B2–4/Alg1/T8–9/D3/T13必要域，2+2+2=6，视觉longmode与触觉shortfuture-edit及分horizon消费具体gap深入。保phase/WM误差、anchor非hard、visualdecode费、三任务20trial/40pair与非同compute、动作/训练数口径未闭，不授force/安全或SLO；未核像素/代码或复现。root必要/actualowner/PRE及真实SAVE后POST分记本日独核，不预DAY。

- `SF-2026-ARXIV-2606-15550` — Daily2026-06-17补Jun16；root canonical§20/22唯一首次必要v1 §4.1–4.2/5/7直接复用，不第三Source；原2+2+2=6，jointrobot-chunk/trajectorymask/训练地图head接口差额深入。保2D/最多10padding、occupancy与waypoint反向、A*条件不同、小感知/局部极小值/safetyshield及全费，不授任意N、硬安全或SLO；未核代码/复现。root§26已唯一实际完整POST通过，本指定窄位生效释放；本句仅同步既成事实，不重Source/正文或预DAY。

- `SF-2026-ARXIV-2606-15099` — Daily2026-06-16旧retained链恢复（Jun17补查发现），原June13/3+3+3=9保留；exact-v1 §3/4/A/B1–4/C1–4/C6–7/D必要，仅内部update/物理action分责与任务训练/continuationgate。保regularizer非收敛/语义、stop式方向未采、noRL共因/CoT截断/均值SLO与prematureexit全费，不授最优/跨本体不变或物理安全；未核实现/复现。root§37已唯一实际完整POST通过，本指定窄位生效释放；本句仅同步既成事实，不重Source/正文或预DAY。

- `SF-2026-ARXIV-2606-16178` — Daily2026-06-17补Jun16；III-B/C/V-Q4/IX决定点与root§40首次必要Q5/VI/XI直接复用，原2+1+2=5，featureconditioned postattention与scalar/sink、短期summary消费具体差额深入。保29/42非28/45、86/90M非严同参、sharp非单调/压缩损失与全费，不授伪相关唯一因果/长期memory或SLO；未核视频/代码/复现。root§46已唯一实际完整POST通过，本指定窄位生效释放；本句仅同步既成事实，不重Source/正文或预DAY。

- `SF-2026-QWEN-ROBOTNAV` — Daily2026-06-17补Jun16；官方Blog原API/HTML日期/root§20准入与§38唯一首次必要直接复用，原2+2+2=6，仅训练随机化/调用显式四轴+taskmode观察合同。保8B表反侧、无逐轴消融/planner共因/全费，不授anyconfig/全SOTA或SLO；Paperlink恢复不冒PDF已审，未核代码/复现。root§46已唯一实际完整POST通过，本指定窄位生效释放；本句仅同步既成事实，不第三Source/正文或预DAY。

- `SF-2026-QWEN-ROBOTMANIP` — Daily2026-06-17补Jun16；官方Blog原API/HTML日期/root§20准入与§38唯一首次必要直接复用，原2+2+2=6，仅有效slot/cameraframe/history本体条件接口。保80D非物理兼容、context反退/数据与SFT共因、小trial/未披露配置及全费，不授普遍scale前提/任意本体或安全；未读PDF、核代码/复现。root§46已唯一实际完整POST通过，本指定窄位生效释放；本句仅同步既成事实，不第三Source/正文或预DAY。

- `SF-2026-ARXIV-2606-15685` — Daily2026-06-17补Jun16；exact-v1 §3/4.1–4.4/T2–3/5必要，原2+2+2=6，派生skill标签与execution/transition内部adapter分责具体差额深入。保5replay/容量与VLM费、ontology/边界非真值、NBT反侧/anchor漂移非唯一因果、小实机/未披露配置和全费，不授免遗忘/物理安全或SLO；未核代码/像素/复现。root§59整体必要/actualowner/逐字PRE通过并窄授；作者已真实SAVE，root§61已唯一实际完整POST通过，本指定窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2510-01337` — Hilbert，Daily2025-10-04补Oct03；LAPO exact-v1 §2.1–2.5/Th1及Appendix依赖/完整证明必要，2+2+2=6，state-independent动作码与support拓扑具体gap深入。保断连支持交换码的独立直接反侧、globalzero/连续性/动作effect可分/两两相交条件和全部费用；不采硬VQ/随机partial动力学、有限样本率或物理安全。未核外部引文证明/像素、代码或机器人复现；PRE/POST仅据唯一reader实际结果。

- `SF-2026-ARXIV-2606-15753` — Daily2026-06-17补Jun16；exact-v1 §3/4.1/4.3–4.5/T6–9/A1–3/C/D必要，原2+2+2=6，仅entity/view/point推理anchor与分项process监督具体差额深入。保answerconditioned teacher/ID非真值、stage/格式与任务反侧、相关非因果、两任务各5真机/未披露精度与全费，不授跨view物理追踪/免遗忘/安全或SLO；未核全leaderboard/像素/代码/复现。root§64整体必要/actualowner/逐字PRE通过并窄授；作者已真实SAVE，root§67已唯一实际完整POST通过，本指定窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2510-01433` — Hilbert，Daily2025-10-04补Oct03；AFFORD2ACT exact-v1 §1/3–5全部机制公式、关键评价/对照与直接caption必要，2+2+2=6。仅affordance支持→参考对应/跟踪→policy重权的稀疏状态生产消费gap；保非bijective/固定点与可选重锚、gate式维数未闭不抄recipe、86非后版92/基线条件与分母、全预训跟踪示教执行费，不授充分状态/全链15分钟或物理安全。未核图像素/视频、外部实现/权重或机器人复现；PRE/POST仅据唯一reader真实结果。

- `SF-2025-ARXIV-2510-01623` — Hilbert，Daily2025-10-04补Oct03；VLA-R1 exact-v1 III–VI/全部直接TII–V与caption必要，2+1+2=5，仅ordered几何target/坐标采样domain与actionconsumer gap。保零段/折返/尺度独立反侧、ALAF未单独消融、表Avg及等量场景均值不齐、CoT/format非faithfulness、7D映射未闭和全部teacher/训练/控制费；不授完整recipe、内部推理因果/任意本体或安全。未核像素/视频、外部实现/weights或机器人复现；PRE/POST仅据唯一reader真实结果。

- `SF-2025-ARXIV-2510-01642` — Hilbert，Daily2025-10-04补Oct03；FailSafe exact-v1 III–V/TI–III直接必要，2+2+2=6，仅扰动失败/参考pose配对→续成准入恢复监督具体gap。保cosine不约束幅值/pose非完整state独立反侧、窗口/7D接口未闭、模拟population/对照与全生成训练控制费用，不授anysim、真实reasoning/本体零样本或安全。未核图像素/视频、外部实现/weights或机器人复现；PRE/POST仅据唯一reader真实结果。

- `SF-2025-ARXIV-2510-01388` — Hilbert，Daily2025-10-04补Oct03；VENTURA exact-v1 III–IX/式1–4/TI–III及直接caption必要，2+2+2=6，仅无序pathmask→预测条件grounder→metric控制接口/表示支持gap。保同mask不同顺序/投影深度反侧、真动作/人caption监督、backtracking/social/temporal负面、表人口/初始化与baseline safety层差、全部示教跟踪训练去噪控制费；不授任意motion、碰撞安全/实时或净速。未核图像素/视频/project附材/code/weights或复现；PRE/POST只据唯一reader真实层。

- `SF-2025-ARXIV-2510-01404` — Hilbert，Daily2025-10-04补Oct03；KinematicManifold原5，Lagrange R179唯一首次必要由作者另一角色直接采用，官方exact-v1 PDF完整文字V–VII/TI–III与HTML III–V-A实际层，非本地同bytes完整PDF/正式像素。仅predictedknots/插值/执行与每窗local/初始grasp reference误差分责gap；保任务full/single人口、曲率/相关局部限制、sphere二次推广不采、全部示教IK训练统计控制费，不授数据单调/隐式硬约束或物理安全。二partial/Range不同ETag及误报已撤回保原；未核project/视频/代码/实机复现；PRE/POST只据唯一reader真实层。

- `SF-2025-ARXIV-2510-01545` — Hilbert，Daily2025-10-04补Oct03；PPL原2+1+2=5，Lagrange R207互斥首次exact-v1必要由作者另一角色采用，不第二Methods。只当前介入pair向counterfactual未来状态传播的标签权限/horizon差额；保相位翻转/TV反侧、重复动作与实际policy占用、L/L+1及bound未闭、全模拟/小human人口与全部预测监看训练费用，不采完整recipe/最优bound、真机或安全保证。原件partial止F3不冒全proof，未核像素/视频/code或复现，不借v2；PRE/POST只据唯一reader真实层。

- `SF-2025-ARXIV-2510-01711` — Hilbert，Daily2025-10-04补Oct03；RS-CL原2+2+2=6，R255首次必要exact-v1 §2–3/Eq1–5/T1–3/§5/A/B/C/D1与D2受影响T7/E直接限制由本人另一角色采用，不第二Methods。仅当前state距离soft邻域→summary表示/原action目标消费者差额；保sameq非同动作、units/beta/batch与uniform/B1退化、viewmask接口不闭、directq归因替代/局部反退与全费，69.7旧v1表证保而PnP表文口径不补齐。不采完整recipe/状态真值/部署安全；未全D2/图像素/code/真实robot或复现，PRE/POST只据唯一reader实际层。

- `SF-2026-ARXIV-2610-34837` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.34837v1) §2–4/A1.3–4/A2.1–3必要，2+1+2=5，仅危害视频hidden-change的time/motion混杂，以及representation/action/closed-loop分证。保crossfit/wholeclip与coverage、HomeSafe无jointcontrols、815/166过滤人口、digital-cousin几何非GT及源相机假设、delta0.4s与absolute不同且无calmframe动作对照；不采已识别危险、脑同源、有意avoidance、伤害率/实机或实现复现。sole必要、实际owner及完整单段PRE通过，实际SAVE/POST见本日ARXIV_MULTI/REVIEW。

- `SF-2026-ARXIV-2610-34593` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.34593v1) §3–6/8/12.1–2必要，2+2+2=6，仅fixed-family future-loss对照、训练head与部署接口，以及熟悉任务收益与迁移条件分账。保single-training-seed、三taskset不互比、数值簇非内部因果、randomized floor、lighthead仍WanVAE、Wan分支多因素/差额CI跨0、未披露全链成本/仅模拟；不授小模型优越、任意跨域、真机安全或复现。后发v2有界文本比较只有附录重编号/交叉引用/重复总表删除，不借后版；sole必要/完整稿/actualowner PRE通过，实际SAVE/POST见本日ARXIV_MULTI/REVIEW。

- `SF-2025-ARXIV-2510-01519` — Hilbert，Daily2025-10-04补Oct03BJT；2+2+2=6，R542唯一首必要/A513指定IV-A–D/V/VI/T2 key闭合。仅confirmed/unconfirmed局部学习支持与显式入口graph/learned timefield的更新尺度分责，保net复用三条件、地图误分/DBSCAN终止、bbox物理metric/gradient单位未闭、预测图最短非真实最短、成功/路径反退与18s/net/预构建/真实demo全费。未核全部外引TDM证明/图像视频/源码或机器人复现，不授任意动态/无遗忘、通用执行recipe/净实时或物理安全；实际owner/整体PRE/真实SAVE/fullselfread/唯一POST只据本日canonical后到。

- `SF-2026-ARXIV-2610-33685` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.33685v1) III/IV与必要PDF p4–5，2+1+2=5，只采手工XYZ共享/kinematics私有分码及human shared/robot另private监督→连续consumer。撤回原common-only误读；保vocab布局未闭、MANO派生/相机标定、同码tSNE非独立语义、数据/预算联变与不同base、有限trial/训练重复未披露和全部费，不授learned identifiability、完整实现或安全。sole必要、实际owner与修后单段PRE通过，实际SAVE/POST见本日ARXIV_MULTI/REVIEW。

- `SF-2026-ARXIV-2610-35626` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.35626v1) III-E/F、IV及T7–8采用必要，1+2+2=5，仅nominal distance MAE与biased-state已触发停止精度反证；142episode/21476frames/3seed bestval、near与stop不同分母、−2cm特定扰动及未披露coverage/optionalcheck/端到端时限保留。不采3DGS/dropout新原理分、渲染总榜/少量成功、因果唯一性或实机安全。sole必要、实际owner与修后单段PRE通过，实际SAVE/POST见本日ARXIV_MULTI/REVIEW。

- `SF-2025-ARXIV-2510-08044` — Aquinas，Daily2025-10-11补Oct10；Godel R81 exact-v1 §2/3/式1–11、§5/T1–2、§6/7/A/D/E首次必要完整消费，269751B原件。2+2+2=6，仅计划条件熟悉度/歧义/清晰人口success监督分责差额深入；保未校准组合、Eq1方向与SR-HR-AUC完美接管/退化分母、指标反侧和全费，不采真实风险概率/接管收益或物理安全。未核全prompt/像素/外部代码或运行复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2025-ARXIV-2510-08572` — Aquinas，Daily2025-10-11补Oct10；Godel R141 exact-v1 HTML247253B/§III–V/式1–5/T1/完整实机表、AppA文字/B九任务成功谓词首次必要完整消费，不第二Methods/视频。2+2+2=6，仅模拟终态成功程序→SFT小state→code生成器、与冻结skill/真实估计state分责差额；保openloop/终态非路径安全、teacher局部反退、ID/OOD/9与12任务冲突、4胜1平1负/43of90和全费，不采完整promptrecipe、视觉端到端VLA/通用超teacher或物理安全。未读Fig8内prompt像素/全部视频/code/实机复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical真实层。

- `SF-2025-ARXIV-2510-11307`：Popper，Daily2025-10-15补Oct14，exact-v1 §3–5/Table1/2及Limitations，2+1+2=5。仅次优动作的反馈条件与辅助预测不回灌分责；保特权oracle、语言/scalar信息差异、局部反退及全费，不授自然反馈免费、通用stitching或物理安全。未核全附件/实现/复现；PRE/SAVE/完整自读/solePOST只本日canonical真实后到层。

- `SF-2025-ARXIV-2510-12370` — Herschel，Daily2025-10-16补Oct15；[exact-v1](https://arxiv.org/html/2510.12370v1) §4/5.1/5.3/VI/VII必要，2+1+2=5，唯一路径意图消费差额深入。保Gaussian空间proxy/忽略速度、两目标/仿真、无真人与碰撞验收及两阶段全费，不采human intent真值或社会安全。未核代码/复现；PRE/真实SAVE/完整自读/sole actualPOST仅本日canonical实际后到层。

- `SF-2025-ARXIV-2510-08787` — Fermat，Daily2025-10-14补Oct13；exact-v1§2–3/5/AppA/B/C1–2/C6–7/D1必要，2+2+2=6，演示曲线progression/attraction与metric/controller分责gap深入。保lambda2零/端点和混合稳定不承接、PushT三policyseed/11envseed、H1对H8、Square/SAM反侧与全费；未核全部像素/代码/控制复现，不采全球稳定/普遍20x。实际PRE/SAVE/fullselfread/POST仅本日canonical真实层。

- `SF-2025-ARXIV-2510-08851` — Fermat，Daily2025-10-14补Oct13；exact-v1§IV–VI/Alg1/TableI必要，2+2+2=6，weak-mask监督→内部双embedding/重构reward与部署门gap深入。保GT/SN10seed、VLM子集7seed、A10040G4h对8h、组件/GT反侧、实机8/10局部与全费；未核实现/复现，不采真实novelty或一般sim2real安全。PRE/SAVE/fullselfread/实际POST仅本日canonical真实层。

- `SF-2025-ARXIV-2510-09607` — Daily2025-10-14补Oct13；writer exact-v1§3–5/AppA1/A2/A4/T1–6必要，Planck R53关键核，2+1+2=5，teacher动作hidden对齐→后续更新权限的接口gap深入。保30M仅stage1、CALVIN连续反退、LIBERO分母/armshape及ALOHA-PiPer身份差额、0.15s-v-.05s与全teacher费；不采无损/通用冻结失败或安全。未核实现/实机复现，整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-12724` — Herschel，Daily2025-10-16补Oct15；exact-v1 III/IV/AppendixF必要及Cicero R56 key，2+2+2=6。仅link-SE3 node/derived edges→relaxed graph→目标IK/joint consumer差额深入；保新hand zero-shot差、50%遮挡人口、batch/maxfit分责和全费，不授SO3全域recipe/网络硬碰撞或SLO。未核代码/复现；整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-12477` — Herschel，Daily2025-10-16补Oct15；旧III-A/B/C/IV-D/Algo2必要及本轮IV-B配置、Cicero R56 key，2+1+2=5。仅变长剩余任务→固定维坐标query→最近task→真实planner反馈差额深入；保抽象matrix非实体geometry、同guard比较非安全/重规划count-time分责及全费。未核代码/复现；整体PRE/真实SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-12717` — Herschel，Daily2025-10-16补Oct15；exact-v1 III/IV/V-A–D必要，Cicero R56 key，2+2+2=6。仅MPC torque/learned joint-target→PD双控制通道、solver训练/部署分账差额深入；保零joint非零torque、动作尺度混杂、简化约束/实机反侧、残差训练更慢及全费。未核图像素/代码/复现，不授完整碰撞/在线SLO；整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-12392` — Herschel，Daily2025-10-16补Oct15；exact-v1 §3/4/6必要与Cicero R43 key，2+2+2=6。仅current/past同noise双score与queue续旧/替换差额深入；保Taylor记号未齐/局部假设、每步新chunk、batched双分支非免费、单pick-place及全费，不授未来观测/通用VLA或物理安全。未核代码/复现；整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-12710` — Herschel，Daily2025-10-16补Oct15；旧反侧与本轮exact-v1 III/IV必要、Cicero R54 key，2+2+2=6，仅failure反思reward/同源成功SFT人口的双消费者差额深入。保primitive/physical logs、简化课程、Q^.6及PPO/CE方向未闭、去SFT0非保SFT全alignment、83.6<85.5与全费，不授实机安全。未核实现/复现；整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-12560` — Herschel，Daily2025-10-16补Oct15；exact-v1 §3/4/5/A1.1必要与Cicero R43 key，2+2+2=6，仅shared perception/IL–RL两actor、proxy winner参数传递/imagined critic分责差额深入。保特权/waypoint非未来观测、stepaware/logprob/计数未闭、SSR/LAW/navsim反退及全费，不采单组件唯一因果/实路安全。未核代码/复现；整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2026-ARXIV-2606-18955` — exact-v1 III–V/T1–2，2+2+2=6深入；仅mask-guided双码producer与intent/current-state消费分责，保协议/任务反侧、CKA非因果与全部费，未核实现或复现。 sole必要/完整PRE及实际SAVE/fullselfread/独立POST均已通过（本日SUP_REVIEW R42–R64实际层）；仅同步既成状态，不另授DAY。

- `SF-2026-ARXIV-2606-17493` — Daily06-18补Jun17，2+2+2=6，作者首次必要§34，v1III–V/A1必要消费者/B2/C1。仅冻结critic/actor+旧状态/normalizer→单policy离线更新；保IL wake已蒸馏、critic支持外推、有限配权非全目标下降、anchor非行为、PRS非joint、三训练seed-v-三评估seed及单seed消融反侧。Memory f32非训练precision，全部wake/sleep/存储/回归付费；未核代码/复现/净SLO；sole整体PRE§70通过，作者已窄SAVE；实际POST待后到记录。

- `SF-2026-ARXIV-2606-17482` — Daily06-18补Jun17，2+1+2=5，消费root§61首次必要IV/V必要域/VI/VII；仅policy诊断descriptor/window→场景proposal/compile/sim/fidelity验收。保可选mask、entropy非校准/局部mask非唯一因果、共同聚合测试池但独立holdout/全预算/不确定性未闭、MILE/TCP口径及全费。不采完整recipe/真实驾驶安全，未核代码/像素或复现；sole整体PRE§73通过，作者已窄SAVE，实际POST待后到记录。

- `SF-2026-ARXIV-2606-17551` — Daily06-18补Jun17，2+1+2=5，消费root§67首次必要4–6/Alg1/Eq7–15。仅inner/outer时钟、逆流虚拟数据每批重算与terminalTD+BC分责；reverse-v-forwardEuler精确性子主张隔离，重开数值inverse/误差条件或勘误，不删其独立经验机制、不采zero-bias/variance。保新noise/随机环境/critic/support与horizon/ακ反侧/全费；未核代码/复现；sole整体PRE§75通过，作者已窄SAVE；实际POST待后到记录。

- `SF-2026-ARXIV-2606-17598` — Daily06-18补Jun17，2+2+2=6，消费root§72首次必要3–6/T1–3/A2。仅sensor/targetproposal→实测heatmapRGB表示→action两次消费；保homography距离/固定安装/视差、synthetic彩mask非测量、需token适配、720示教-v24/16/12评价人口与6.61GB排11.9GBweights/全费；未核代码/像素轨迹/复现，不采净实时/安全；sole整体PRE§75通过，作者已窄SAVE；实际POST待后到记录。

- `SF-2026-ARXIV-2606-17924` — Daily2026-06-18补Jun17；精确17924v1，消费sole§104必要3–5/A2/B1–3/B8/C2。只8plan/query写入/冻结UWM与同state postedit CRG资格，不采真实causal/动作条件world保证；UWM LIBERO90额外50k步及2kRL/4A100均费，非单域全suite同policy。C2单A100 BF16 WM TensorRT H8，K0 query106ms/75.5Hz对K4291ms/27.5Hz；H20高Hz只chunk加长且SR降，不宣净速。原6不变，未核code/复现，sole§109完整PRE通过，实际保存/自读/POST只按canonical真实层。

- SF-2025-ARXIV-2510-16617 — Socrates，Daily2025-10-22补Oct21；exact-v1 basis/LP构造、skill calibration与policy performance必要，2+1+2=5，固定heads/demo系数组合gap深入。保有限span/闭合空间前提未证、512buffer/16step广播与test固定系数、demo预算不等、有限5任务20/10试验和训练/求解/全控制费，不采zero-shot/zero-cost或物理安全；未核实现/复现。整体PRE/真实SAVE/完整自读/唯一POST仅同日canonical实际层。

- `SF-2026-ARXIV-2606-17937` — Daily2026-06-18补Jun17；exact17937v1，本作者§71必要3–5/A1/A3–5/A8–10。仅teacher未来权限-v-部署interleaved消费与CFG保留条件，训练text/image耦合不证明sampledCoT独立因果；A3futureframe为actionhorizon，A5三路保ViT/fullforwardCoT。保Hard29.3低XVLA35.4/HangCup全90、阶段预算混杂/qualitative成功例非数值验证与完整全费，hardware/precision/seed/实时SLO未披；原5不变，未核code/图像素/复现，sole§121必要key/完整稿PRE通过，实际SAVE/selfread，待sole实际POST。

- `SF-2026-ARXIV-2606-18043` — Daily2026-06-18补Jun17；exact18043v1，本作者§71必要3–6/A2/B1/B4–7/C5–6。仅same-state VFD→task/初态采集及alert资格分责，真实OT marginal身份不外推任意learnedODE；κ端点grid有限非误差保证、相关非probabilitycalibration。保3active tasks已见/15×5demo另有replay、τ>2.5退/40%thresholddiversity优/局部failure小样本与quantile平均，双RTX4090/12.5h及75run1880GPUh+development费，precision/每步SLO未披；原6不变，未核artifact/复现，sole§121必要key/完整稿PRE通过，实际SAVE/selfread，待sole实际POST。

- `SF-2025-ARXIV-2510-20335` — Copernicus，Daily2025-10-25补Oct24BJT；exact-v1 III-B/C、IV-A–F/V，2+2+2=6，目标pose/segmentation联合重标与consumer权限gap深入。保frozen/augmentation对照、seg-only精度反侧、diffusion/controller共变、800CARLA轨迹及3DGS非真车、标签/全费与独立物理验收，不采任意OOD、真实安全或单因果。未核图像像素/原数据/代码或复现；整体PRE/真实SAVE/完整自读/sole actualPOST仅本日canonical后到事实，本注不预签。

- `SF-2025-ARXIV-2510-20264` — Copernicus，Daily2025-10-25补Oct24BJT；exact-v1 §3/4/5.1/5.3/5.4/B1/F1，2+2+3=7。仅fixedbehaviorprior与online reward/task-inference统计分责；保episode/task/linear/perfectUSF/oracle理论域与逐step/128shooting实践、反馈权限、forgetting及4090更新4–5×policy的全部费，不授regret/新技能/无训练成本/物理或实时保证。未核artifact/复现；完整PRE/真实SAVE/全邻接本注自读/sole磁盘POST仅同日canonical真实后到层，不预签。

- `SF-2025-ARXIV-2510-21111`：Daily2025-10-28补Oct27；exact-v1§3–4/6必要、2+2+2=6，R16受限Evidence通过。仅缺证识别/主动补观察/后续整合分责；保IGR oracle、152k合成与640真实轨迹、最终约39%口径和全费，不采最优动作或闭环安全。未核实现/复现，PRE/SAVE/fullselfread/solePOST仅本日真实层。

- `SF-2025-ARXIV-2510-21571`：Daily2025-10-28补Oct27；exact-v1必要层、2+2+2=6，R20通过。仅atomic segmentation/轨迹caption/padding/本体映射，保重建误差和teleop微调全费；未核实现/复现，PRE/SAVE/完整自读/solePOST据本日实际层。

- `SF-2025-ARXIV-2510-21121`：Daily2025-10-28补Oct27；R18必要/R25实际gap，2+2+2=6。仅(skill,mask)→canonical frame→world轨迹接口，保GTmask瓶颈/单对象/planner分权及全费；未核实现/实物复现，PRE/SAVE/完整自读/solePOST据本日实际层。

- `SF-2025-ARXIV-2510-21302`：Daily2025-10-28补Oct27；R19必要/R25实际gap，2+2+2=6/形式安全深入。仅spec逻辑/规划/语言plausibility/probe取证分责，保模型化边界/递归/真实controller与全费；未核实现/实物复现，完整PRE/SAVE/自读/solePOST据本日实际层。

- `SF-2026-ARXIV-2606-20285` — Jun20补Jun19；B2 exact-v1 III/Alg1、IV/T1–6/F7必要复用，2+2+2=6。仅shared/residual动作接口→语义条件滤波；保任务loss人工先验、EMA更平滑却降成功、SAE/LAC局部反退、Co-Motion更快更难学、30rollout与硬件/全延迟ND。27点限Handover非均值，不授物理安全，未核代码/复现；root§140已独核完整稿并授本窄位，作者按批准稿真实保存，独立POST以后到实际记录生效。

- `SF-2026-ARXIV-2606-24049` — Jun25补Jun24；exact-v1 §3–5.3/7，2+2+2=6，仅实测state delta监督与校准/在线LMS command adapter分责；保FR3有限真机、不同数据预算、力与控制模态未闭，不授任意迁移/安全，未核代码或复现。jun25_supp_reader R3必要Source/日期/逐字PRE通过，root授单步action前窄位；真实SAVE并完整自读新增/直接两侧，R4真实新增/完整两侧/本人note实际POST通过，指定窄位已释放，不授DAY。

- `SF-2026-ARXIV-2606-24448` — Jun25补Jun24；exact-v1 §3–5/T1–3，2+2+2=6，仅源human几何独立于generatedpixels、synthetic-vision/real-action及persistentanchor分责；保3桌面任务×30试验、GRA5K+10K对baseline10K的compute差额与asymmetry经验限制，未核像素/实现/复现。reader R5必要Source/日期/owner/逐字PRE通过，root协调指定窄位，真实SAVE完整自读新增/直接两侧；R6实际完整新增/直接两侧/本人note独立POST通过，本项整合与窄位释放已生效，不授DAY。

- `SF-2026-ARXIV-2606-24231` — Daily2026-06-25补Jun24；[exact-v1](https://arxiv.org/html/2606.24231v1)§3–4/Eq4–8/T4/A/F1/F3/F4必要Source R41，2+2+2=6，仅dense reward→逐时生成condition/noise与selector分责深入。保rulelabel假阳性/unsafe升顶、NAVSIM非实机、CPU制备/两stage与全候选费用，不授hard-safe动作；未核实现/复现。sole reader R56完整逐字PRE与root精确位后真实保存，作者完整自读后R57实际正文/完整直接两侧/本人注POST通过，指定窄位释放。

- `SF-2026-ARXIV-2606-24633` — Daily2026-06-25补Jun24；[exact-v1](https://arxiv.org/html/2606.24633v1)§3–4/T1–4/A–C/D2必要作者唯一Source L2，2+1+2=5，仅稀疏retry局部偏好/全局锚→offlinechunk BC差额深入。保可恢复局部人口/非真实value、local-v-global反侧/κ口径与全费，不授碰撞/任意纠错；未核实现/复现。sole reader完整Source/owner/逐字PRE与root精确位后真实保存，作者完整自读后R71实际正文/完整直接两侧/本人注POST通过，指定窄位释放。


- `SF-2026-ARXIV-2610-34717` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.34717v1) §3–4/5.2–3/6/A2/E/F/G，2+2+2=6；只host→action七stage/固定workload逐级优化与瓶颈迁移、actioniteration/hostthreadwake具体边界。保同步/graphkernel归因、19config非qualitymatched、πH10/2slot、precision联变/部分module4bit、GRCPU占比非变慢、两代表JetsonbackendvsAMD不齐、rooflineweightbytes非全流量、11frames/calibrationinput重用/不同编译进程间actiongripper翻转且跨进程seed/噪声锁定NotDisclosed不授compiler唯一因果、median/无闭环质量与全费。不授整机实时/安全或代码复现；root授Latency标题后两段/note，本日reader必要/日期/actualowner/修后完整稿PRE通过，实际SAVE/POST以后到记录为准。


- `SF-2026-ARXIV-2610-34519` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.34519v1) III–IV/V-A–C/VI/VII-A–B，2+2+2=6首次独立必要/date通过，author核三路拟采与actualowner。保V_lastrecompute/age/existence、全浅层/维护quota/预算不保important全覆盖、固定firstsaliency/featurecorrespondence非track、16token/20episode/firstaction诊断。VII-B是深层attention变化非直接全部KV真误差，浅层有效下layer31随age仍退；去age CI[-6.2,+2.2]非等价，OFT/OpenVLA Long与任务反退不以avg≤3pp抹除。bf16 Orin/3090 recordedstream各suite250queries非闭环，SAFE OpenVLA自port/SpecPrune static再实现，δ非通用/全费保。未核代码/复现；root授DepthCache后两段/note，真实SAVE/POST以后到记录为准。

- SF-2025-ARXIV-2510-25191，6分，Daily2025-10-31补Oct30；exactv1 IV–VI/R69必要复用，仅historyFOV新增coverage与detconfidence→语义/几何探索consumer差额。保Eq10 free0、3m且visible、long9vs15预算、Snowy失败/单真实轨与全费，不授完整recipe/真实信息增益/物理安全或净SLO；未核像素/飞控实现/复现。PRE/root/SAVE/全自读/solePOST按本日真实层，Draft。

- `SF-2026-ARXIV-2610-35448` — Daily2026-10-28补Oct27；[Model-Aware Scenes exact-v1](https://arxiv.org/html/2610.35448v1)III–V/T1–5必要，2+2+2=6，仅copied frozenplannerhead+privilegedBEVadapter先廉价搜索、escape另解与最终真实visualconsumer transfer分验。Exacthead回放/有限gradient magnitude不验证视觉gradient方向；TIV5119val L2.620/.643与precision.603/.673/recall.573/.544不是完整faithfulness，3s incidence非TIIpertimestepCR。Rendered50里stock撞32/26只是部分transfer，own-v-cross收益还混场景/label分布，misshalf→premiumlowerbound不采定理。Native detected recall5–35m≥.5不授box/特征/隐变量正确、episodeweight与familyweight不同，95.9%不授规划唯一因果。Escape固定attacker/no planner、1s12frame反应后4mclearance筛拒15%，singleadversary/no VRU/multiactorcontact未验；TIII solvedlabel对brake仅rulebasedscene且30.8vs33.1小差，不授ownscenes完整正交。NormalSparseL2.609→.668±.070/Diff.574→.580±.005，Challenger Diff各baselineCR低于ours1.02，不采无正常退化/真实道路安全。nuScenestrain50×8约13.6%mix/30epoch/headonly/3trainseed；adapter20epochAdamW b8、每scene60optim×40step/15不改善earlystop、escape同预算，30GPUhsearch+70render排adapter/finetune/落选全费，HW/dtype/fullE2E ND，同50不等全search费。Uniquev1Mon26 13:44:59UTC/NoComments，DOI title/findable/arxiv.content registered27 04:49:33Z联合BJT27。未核实现/真实驾驶或复现；sole首次必要/date通过，root授UnsafeTrajectory末段后/OfflineFailure前两段与本人注，author实际SAVE全新增/双侧/note自读，待sole一次actualPOST不预I。

- `SF-2026-ARXIV-2610-34356` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.34356v1)首次必要§3.1–3/4.1/4.3/4.6representation/4.7.1–2/E/C直接controls由sole独核，2+2+2=6。只residualfuturefeature+camera补偿dynamicflow/GRL限制za而full608=[512zm;64za;32zc]不camera-invariant；Eq5同g_pose读zc32/za64未交代维数adapter，不补完整recipe/不授信息独立。LAM36k freeze+20kunfreeze；E variants同data/budget/probe但slice容量不同非语义唯一因果。Fullrelative.38优no3D.50/2D.56/noresidual.57/nofeat.63/zmfromlatent.79只是MLPcontrolprobe，非真实3D误差/因果动作；CALVIN full.40差DreamDojo.35、rawabsolute.14vsdescriptor.27不同协议不混。T9约1000h subset非full30Kh，nativealignment LIBERO4Bshared99.2>98.7、2B去camera98.5>full98.1，nativehumanmocap与latentDA3/pose/flow teacher权限不同。Slots/共同layout不保unseenview/跨本体同义，Pluscamera/robotstate仍不胜pi0.5。Pairstride4与C6chunkspacing不同非固定FPS；fullchunk执行才replan非每frame反馈，2B/4B backbone实际total2.51/5.04B。最终nativeprojection+proprio/fullmodelposttrain仍需真实动作标签。Geom/DPFlow/DA3/Qwen描述、250shards全部offline/预训/本体适配付费；HW/dtype/全wall/probeseedCI/数据test去重ND，不授净效率/真实安全，未核代码/复现。Currentv2同AB/projectcode无具名纠错，不全diff/不搬窗外headline；DOIregistered27 04:24:33Z/title/findable/arxiv.content联v1Sun25 15:05:32UTC闭BJT27。Author只拟采域与LAPO完整前肩/18428完整后肩及消费者交接，root窄授两段与本人注，actualPOST以后到唯一REVIEW为准。

- `SF-2026-ARXIV-2610-34186` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.34186v1)首次必要3.1–3.2/4.1.2/4.2/A–B输入/编辑/人口成本由sole独核，2+1+2=5，仅SONICsimreplay给human图像配对34维伪state与保持action/state/lang的raw-v-editedconsumer，不重授retarget/SONIC/Phantom。64latent+2binaryhand非66jointcommands，handstate可用时actionlabelproxy非独立测得；EgoDex缺handloss mask/state保sim。Stage2 recordedG1state/controllerfreeze，startstate+50step/50Hzchunk非50新反馈。Pseudo加入GR00T+5/Pi+2.86平均但OFT56.43→54.05，截断为作者关联解释非独立traceproof，Pi P&P/OpenDoor/Box切片退。Real仅Pi/G1/cola1task110robot+400human raw13→18/30再edited20/30仅多2成功，无trainseedCI；加data/采样与robotonly不同，robotonly仍用human累计归一信息，不称完全未见human。q1/q99/allstage+downstream归一、robot/ego期望采样不保每demo同权；FD三feature下降/PCA非物理真值。5/10failpickup与手重关联未隔离，视频扰动例非成功率，sim可达不认证真实接触。原HW写8×4090 each48GB身份未闭，不私改标准卡；bf16 Stage1/2约38/12h排replay/Phantom/Stage3/采集，Stage320ksteps，全部生命周期费/闭环仍验。唯一v1Sun25 09:46:41UTC/NoComments，DOIregistered27 04:20:33Z/title/findable/arxiv.content联BJT27。未核代码/复现；author只采用接口与ACE-Ego全前肩/DMDR完整后肩及DexPort/slotchain交接，root窄授两段和本人注，actualPOST以后到唯一REVIEW为准。

- `SF-2026-ARXIV-2610-33705` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.33705v1)首次必要2–6采用模型/证明与8.3–7/10直接反侧由sole独核，2+2+2=6。只floor候选/触觉识别边界与有限look条件，不重授Bayes/VOI。Unseen保持closed/rest且belowunlock、仅动作knownmotions才同jam likelihood；floor只library支持可翻、不保always纠正。Alias只likelihood沿null不变；有相关先验时posterior=prior须条件fiber非所有边际。Reversal分离需othercoeffknown/cleanGaussianstep/双向n>0，不授任意非线性可辨。NIGGaussian却投影positiveparams/evidence没约束不授真实校准。Look gain仅unseen新增success/其他branch损费的一阶模型，ρ.28/μ.40/c.05开发厨房拟/选，remainingtime改s非全局最优。T6 soft378<hard381/strutsoft64<原80，probe11/14fail耗时；T7 2s199/242>free188但10s177退/kitchen不显著，catchfollowup挑miss；mixed329/366剩37均约束违非未达goal，反向新set313/363，body247/366<nobody354。T11两次heldout中修改scorer/relook系统，末70vs62 p.10非同冻结/显著胜oracle，VLM最终parts/motions全正确的权限保。全MuJoCo/render、cachedVLMqueue模拟latency非live/HW；onrequestcode未核，无matcheddata VLA/adaptive对照，scene相关/HWdtype全feeND。1%impact仅ownposterior/trackingdecel/monotonequantile等假设，测得force全sim非实机。唯一v1Sat24 14:41:14UTC/NoComments，DOIregistered27 04:09:46Z/title/findable/arxiv.content联BJT27。Author只采用域与ExpForce全前肩/MoDE全后肩/27224-frame22088-双环交接，root窄授两段及本人注，actualPOST以后到唯一REVIEW为准；未复现/不授物理安全。

- `SF-2025-ARXIV-2510-27607` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27607v1) §4完整双stream/AdaLN/独立noise/Eq3–5与target架构实际读，R136全部其余深入必要/AppA/PDFp18同印式核验层复用，2+2+3=7，joint训练双clock/holding消费差额深入。保统计非do、future非观测、Beta/uniform/Alg2未闭不补recipe、全部No jointforward、GR1/PnP反退/8.4pp与96含半成功人口及全费；未核代码/像素/机器人复现，不授exactjoint/实时控制/安全。PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2026-ARXIV-2611-02660` — Daily2026-11-04，exact-v1，2+1+2=5；消费root R111首次标准必要，未重复附件/实现或复现，仅eventdetect→conditional language write/跨instruction字段与reset接口。保TaskSpec词表支持、误报不可自纠/瞬变漏采、单persistenttext未比、真实/模拟及subtask/strict分母与全费。root R125 actualowner/完整稿通过并授位；作者已SAVE且明确另外两基线受reset假设所限未参测，actualPOST以后到本日REVIEW为准，不预签。

- `SF-2025-ARXIV-2511-01224` — Daily2025-11-05补Nov04BJT；[ET-VLA exact-v1](https://arxiv.org/html/2511.01224v1) §3–5/T1–4必要，2+1+2=5，仅跨样本动作串接的输出schema warmup与目标本体grounding分责差额深入。保后半动作非当前条件真值、真实示教/全费、EGoT接口未闭非runtime保证、T4第三行去两者非完整factorial、53.25pp与pool77非宏平均、RoboTwin两aggregate对打印行不符不采；未核图像素/完整prompt/轨迹/代码或实机复现，不授普遍迁移/思想忠实/安全。完整PRE/实际SAVE/fullselfread/sole磁盘POST仅本日canonical后到事实，本注不预签。

- `SF-2026-ARXIV-2611-00634` — Daily2026-11-04；[PREM exact-v1](https://arxiv.org/html/2611.00634v1) §2.1–2.5/3.1–3.3及必要B.1–B.6，2+1+2=5；`nov04_source_slice`实际首次必要Source与actualowner，root R159/R161逐字PRE。仅训练预测监督与后到观察差调recurrent写入的双消费；保空间相对误差非绝对不确定性、首步/reset、增量消融范围及全部训练/预测/读取费，未核代码或复现。本人实际SAVE后完整自读新增段、直接两肩与本注；实际POST待root，不预I或日级完成。

- `SF-2026-ARXIV-2611-03103` — Daily2026-11-04；[VLALagBench exact-v1](https://arxiv.org/html/2611.03103v1) §3.2–3.6/4–5及AppB/D必要评价反侧，2+2+2=6；`nov04_source_slice`实际首次必要Source与actualowner，root R184完整稿PRE。仅observation staleness与robot idle分责、每robot请求预算和horizon联合选点；保异步非普适改善、有限校准错误、离散延迟仿真与真实网络/控制保证分离，全部请求/校准/衔接与控制回归费近正文。未核代码或机器人复现。本次仅落实授权一段与本人注；实际POST待root，不预I或日级完成。

- `SF-2026-ARXIV-2611-02777` — Daily2026-11-04（Nov03BJT）；[REPAIR exact-v1](https://arxiv.org/html/2611.02777v1)，2+2+2=6。root R205实际首次必要/公告身份/Ch26actualowner及完整短稿复用，作者不重Methods或冒称实机复现。只采阶段专才多候选→值加权监督→learner-state再标注/最终单一VLA；actor固定而on-policy critic更新，phase标签/成功人口jerk及同rollout非同总费边界近正文，30/30不授安全。保specialist/critic、人机交互与全部训练回归成本、原selector/controller回退。作者按授权真实SAVE并完整自读新增/两肩/本人注，actualPOST以后到root真实记录为准，不预整日完成。

- `SF-2025-ARXIV-2511-01276` — Sagan，Daily2025-11-05补Nov04；[exact-v1](https://arxiv.org/html/2511.01276v1) §3–5/Eq1–9/T1–3/App1.1–1.5/T4–6必要，2+1+2=5，仅template三map→同part方向线拟合筛点→目标手FK的consumer差额。保parallel A退化/无限线非正ray与阈值尺度、级联误差、同类模板/模拟回选权限、Cov表30.05/30.55与Inspire/Shadow范围冲突、局部反退/真实lift非task及全费。不采可信置信/三map必一致、任意本体/实时或物理安全；未核像素/视频/代码/原全点云或复现。完整PRE/实际SAVE/fullselfread/solePOST仅本日canonical后到真实层。

- `SF-2026-ARXIV-2611-02474` — Daily2026-11-04（Nov03BJT）；[Gnomon4D exact-v1](https://arxiv.org/html/2611.02474v1)，原件`papers/2026/11/_sources/daily-20261104/slice14-2611.02474-v1.raw`。`nov04_source_slice`首次必要读§3完整/§4设置与关键消融/限制、AppB定义及Alg1/C配置/D几何标签/E控制/F必要probe反侧，2+2+2=6；root R230实际owner/完整稿PRE，仅同源相机本体—物体运动关系决定空间与时间action读出。保有损表面坐标非actuator、motion非接触、human标签权限、累计消融非全factorial、solver/action-grid/controller三clock及完整采集/标注/三expert训练与控制费用。未全附件/图像素、代码或复现，不授实时反馈或物理安全；本人按授权实际SAVE并完整新增/直接两肩/本人注自读，实际POST待root，不预I/DAY。

- `SF-2025-ARXIV-2511-04131` — Turing，Daily2025-11-08补Nov07；exact-v1 §2/3.1–3.4/4，2+2+2=6，日期联合界及R2有效复用。仅三类spec到同一FB控制接口与支持分责，保sim配置/定性实机、DR反退/replay失败与latent搜索费用；不授任意reward最优/可达或物理安全，未核全AppB/视频/代码或复现。必要/PRE/SAVE/自读/solePOST只据本日canonical真实层。

- `SF-2026-ARXIV-2611-01215` — Daily2026-11-04（Nov03BJT）；[JADE exact-v1](https://arxiv.org/html/2611.01215v1)，原2+2+2=6。`nov04_source_slice`首次必要实际读`slice38-2611.01215-v1.raw` §3.1–3.4、§4设置/主π0.5比较与完整Table3、C保证scope、D.3–4、E/F与G平台/协议必要，未全C理论、逐task附榜、图像素或代码/实机复现。仅稳定观察prefix与candidate派生语义features的两级复用支持域；保OAT preFSQ/冻结、prefix不读动作而register逐步重算、clean-label与真实观察分责，不把同观察内部改读称新证据。Static/Fixed/Lagged/RF-Off是同trained checkpoint的推理干预，支持局部匹配亦有接口OOD；query+align与少步/自适应均有反退，零gate只保初函数，moment非成功/curvature或localerror认证。两NVLink H10080GB/BF16/FSDP/B2的30次训练microbenchmark排compile/data，model-side时延排通信/模拟/执行；全部OAT/adapter训练、逐步VLM、驻留与真实控制回归计费，不授完整deadline、无损或物理安全。root完整稿PRE后授MambaAct完整双段后/Quantization标题前单段及本人note；本人实际SAVE并完整新增/两肩/本人注自读，实际POST待root，不预I/DAY。

- `SF-2025-ARXIV-2511-01493` — Sagan，Daily2025-11-05补Nov04BJT；[GlocDiff exact-v1](https://arxiv.org/html/2511.01493v1)III–V/Eq1–7/T1–2及A–C正文必要，[current-v3](https://arxiv.org/html/2511.01493v3)III–V/TI–VI实际差异；2+2+2=6，静态连通→ego短路径与当前depth双条件差额深入。保地图尺度/定位、旧干预与新碰撞协议、改噪声/消融/表间不一致、训练人口/预算及真实LiDAR/40%/平均频率限制；不采严格安全/150倍独立数据或统一最优数值，未核代码/图像素/demo/AGV/复现。PRE及真实SAVE/fullselfread/同sole磁盘POST只依本日canonical后到实际层，本注不预签。

- SF-2025-ARXIV-2511-03591 — Faraday，Daily2025-11-07补Nov06；HaMMAR exact-v1 I–VI/Eq1–23/T1–4必要，2+2+2=6，MULTIMODAL-EMBODIED-VLA具体gap加深。仅任务流形可行动力学与价值学习/规划接口，满秩速度球闭式不授任意actuator/零投影recipe；保末端非全程、近似V非certificate、pairwise交集/同值backup、碰撞/漂移抖动/全费。不授形式安全、净实时或真实人群保证，未核视频像素/代码/训练或复现；sole完整PRE/root精确位/实际SAVE/fullselfread/同solePOST只后到canonical真实层，不预签。

- SF-2026-ARXIV-2606-26025，Daily2026-06-26补Jun25；exact-v1PDFp3–10/15–16/20–22必要，原2+1+2=5/任务前probe消费接口深入。仅专训sameconfig自探prefix与首任务动作分责；保20pool/每step随机N5及KV序列条件、BC<1%、falsectx/视角反退/插值本体与全费。AppA严格MI/任意动作/ψ可辨识不成立只隔离该理论子命题，不采tSNE因果、bbox安全或未测nearbaseline缓存；未核图像素/全B表/代码/复现。

- `SF-2026-ARXIV-2606-25136` — Daily2026-06-26补Jun25；[HALO exact-v1](https://arxiv.org/html/2606.25136v1)III–V/T1–3/VII-C–F/T4–5必要，原2+1+2=5。仅QA-shared retrieval与top-k read/buffer分责；保L1-v-NLL/点积-v-cosine，不补未核STE或概率配方；JSD非逐步因果、任务/k反侧、每task训练与全部制备/驻留/真实回归费保留，不采QA正确即安全、常数storage或实时保证。未核原图/影片/代码或复现；root R75原稿PRE并将实现未闭句仅留注后真实SAVE，完整新增/直接两肩/本人注自读，待唯一非writer actualPOST，不预I/DAY。

- SF-2025-ARXIV-2511-03189 — Faraday，Daily2025-11-07补Nov06；exact-v1 I–V/Eq1–6/Alg1/T1–4全部必要，2+1+2=5，MULTIMODAL-EMBODIED-VLA解析prior训练消费gap加深。仅PPO后teacher-action likelihood与单一learner部署分责，保耦合F/T非意图、单侧帽非KL/退火非零loss、密集罚项/特权人模型、4DoF/成功子集与相关时点反侧及全费；不采完整recipe/普遍净速/真实安全。未核图像素/视频/代码训练实机复现；PRE/root精确位/SAVE/fullselfread/solePOST只本日canonical后到实际层，不预签。

- SF-2025-ARXIV-2511-03100 — Faraday，Daily2025-11-07补Nov06；DiCoDe exact-v1题摘/1/2定义/4–8/Alg1–2/Eq6–12/T1/A2/A5-D-RWARE及T2–3/硬件必要，2+1+2=5，MULTIMODAL-EMBODIED-VLA当前policy初态critic→环境效用选择gap加深。保critic无偏假设/陈旧与支持、cleanproposal与有限投影、score recipe未闭、shaping忽γ/return非严格箱数、equalupdates非全费/独立回归；不采用科学应用、全局最优/可解安全或sim-to-real保证。未核全附录/图像素数据代码训练复现；PRE/root精确位/SAVE/fullselfread/solePOST按本日canonical后到实际层，不预签。

- `SF-2025-ARXIV-2511-00998` — Sagan，Daily2025-11-05补Nov04BJT；[GauDP exact-v1](https://arxiv.org/html/2511.00998v1)§3–5/T1–5、B–E/T7–10必要，2+2+2=6，仅跨view Gaussian属性按来源pixel回配到local动作条件差额深入。保训练depth/pose、非唯一几何、globaljointpolicy-v-local、单任务/四臂反侧、完整620M模块/慢FPS与全费，不采真实几何/无限扩展或安全SLO；图仅caption/A仅task角色，未核代码/robot或复现。全文PRE/root精确位/真实SAVE/fullselfread/同sole实际POST只本日canonical真实后到层，不预签。

- `SF-2026-ARXIV-2611-05093` — Daily2026-11-05窗Nov04，3+2+3=8；消费nov05_independent_slice S18 exactv1 §3–10/A/D/E/G/I/J必要、S22实际owner/完整PRE。只scope/真实低bit consumer与配对shift测量资格；保63%GPU非E2E、1.09仅该scope、181834总分母/n.s.非等价、Thor软件/内存口径、Holm后noise归因未闭、QVLA不同协议只context、October release作者报告/HoloQ inspectednotrun。全部计量/闭环费用保，未核实现或本人复现；按solePRE窄SAVE，自读/实际POST以后到真实记录为准。

- `SF-2026-ARXIV-2611-04166` — Daily2026-11-05窗Nov04，3+2+3=8；消费nov05_independent_slice S19 exactv1 §2–3/5与必要A.1–6/A.10、S22实际owner/完整PRE。只实际文字一致不认证动作与monitor资格；保两scalar一阶非全部logitnullspace、81/154全cohort开环几何非真实碰撞率、81vs75 p=.451、随机VJP非svd/1.73未clip归一值非米、无实机闭环或现成防御。全部白盒/控制验证费保，不存攻击recipe、未核实现复现；按solePRE窄SAVE，自读/实际POST以后到真实记录为准。

- `SF-2026-ARXIV-2611-04873` — Daily2026-11-05窗Nov04，2+2+2=6；消费nov05_source_slice首次必要exactv1 §3–5/A–C/E2–3/F1/G与S34实际owner/完整两段PRE；作者实际读VLA-RFT/AtomicRL完整肩接受。只固定imagined evaluator的mismatch audit→margin/Source fallback→真实trajectory BC，不重旧online proxy/residual。保default111/fixed111不同集合、training230/570预算、三seed/Goal反退、risk非安全概率/所有候选执行费与recorded robotvideo非预拦截、配置ND/全费用；未核实现复现。按solePRE窄SAVE，自读/actualPOST以后到真实记录为准。

- `SF-2026-ARXIV-2611-05023` — Daily2026-11-05窗Nov04，2+1+2=5；消费nov05_source_slice首次必要exactv1 §3–5/A与S35实际owner/完整两段PRE，作者实际读MotuBrain/时序依赖双肩接受。只VAE分别编码的sparse-long/dense-local由sharedVideoDiT建模/direct-v-indirect条件差额，不重复既成cache/DUST时钟。保far非硬隔离/消融仍有间接history、stride8反退/.18pp无CI、RoboDojo6.5%与实机有限slice、RTXPRO5000 cachedprompt单chunk非Hz/SLO、全费用ND；未核实现复现。solePRE窄SAVE，自读/actualPOST以后到真实记录为准。

- `SF-2026-ARXIV-2611-04368` — Daily2026-11-05窗Nov04，2+1+2=5；消费nov05_independent_slice S33 exactv1 §3–4/6/8/10必要与S39唯一owner/完整单段PRE，作者实际读05249/teacheranchor完整肩接受。只groundingLoRA先学后参数冻结；LMbase仍改、modality/budget反转与probe非因果、完整标注/训练/回归费保留，未核实现或复现。solePRE窄SAVE，自读/actualPOST以后到真实记录为准。

- `SF-2026-ARXIV-2611-05062` — Daily2026-11-05窗Nov04，3+1+2=6；消费root R34/R36唯一必要/actualowner/完整PRE，[exact-v1](https://arxiv.org/html/2611.05062v1)。作者实际读现有完整双肩接受，只采已授最小段；exactv1不倒填currentv2；累计flow/估计pose/clip、真实future探针、有限人口与H100/B200时延边界/全费保留。未核实现或复现；窄SAVE后完整局部自读，actualPOST以后到真实记录为准。

- `SF-2026-ARXIV-2611-04391` — Daily2026-11-05窗Nov04；2+1+2=5；helper S138 exactv1 §2–4/A.1–3/A.5/B/C及D预算反侧必要与actualgap深入、S139完整两段PRE；当前geometry-v-futureaction/sourcecodec/D_H已robotframe，保centroid非semantic/weightedprogress非success、robotprior/同场景单policy/额外codec与全费。作者实际读当前完整双肩/相邻交接接受唯一完整PRE；未核实现/视频像素或本人复现，窄SAVE/fullselfread后原nonwriter sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-04006` — Daily2026-11-05窗Nov04；2+1+2=5；root R92 exactv1 §2/3/4.1/6必要及统计接口actualgap深入、完整两段PRE。保mismatch限定/敏感度非语义、EMA历史state与冻结部署/更换head不可直接搬、sim真机各人口与局部反退及全费。作者亲读当前完整双肩/相邻交接接受后窄SAVE/fullselfread；未核代码/实现或复现，原sole非writer actualPOST按后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-03850` — Daily2026-11-05窗Nov04；2+2+2=6；slice S142 exactv1 §2–5/7/B1–3/D1–2/E2必要、S143双池/consumerclock actualgap深入与完整两段PRE。保episode状态/manifest/failure分责、stride非物理跳步、rate等价非逐episode恒等、4GPU/作者48GiB4090身份与搜索全费、RLinf采样混杂。作者亲读当前完整双肩/相邻交接接受后窄SAVE/fullselfread；未核代码/实现或复现，原sole非writer actualPOST按后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-03815` — Daily2026-11-05窗Nov04；3+2+2=7；slice S149 exactv1 §1–6/8/式1–6/表1–4必要与共同tool/wrist/anchor目标示教资格实际gap深入，S150完整两段PRE。保0newrobot采集非0robot训练谱系、target手持后训/partialcredit/其他arm定性、无jointablation与全费，不授任意IK/动力学一致/硬时限。作者亲读SPACE完整段/SF与单步action/chunk完整双肩和相邻交接接受后窄SAVE/fullselfread；未核像素/代码/实现或复现，原sole actualPOST按后到真实记录，不预I/DAY。

- `SF-2025-ARXIV-2511-07416` — Daily2025-11-12补Nov11；PhysWorld exact-v1 III-A/B Eq1–9、IV-A/B/C T1–2及V必要由same sole R107首次实际备、writer消费，2+2+2=6，仅视频场景proposal→交互仿真→baseline/residual动作consumer gap深入。不同于SF2510-21447物性模型；保单帧尺度/mesh与物性假设、SDF非全clearance/碰撞、四元数符号/部署guard未闭、70%上游-v-82%选后不同分母、重建新增失败与全费。不采免机器人数据/普遍sim-to-real、无碰撞/安全或净速；未核图像素/演示/代码/训练或物理运行。全文PRE/真实SAVE/fullselfread/同sole实际POST只后到层，不预签。

- `SF-2025-ARXIV-2511-07381` — Daily2025-11-12补Nov11；EquiTac exact-v1 III–VII/全部式T1–4/Limitations，2+1+2=5且物理强保证/旋转consumer gap深入。保normalfield像素+vector作用/C8非SO2、double-angle模π/weight2与wrap反侧−89/89原差−178-v-短轴2deg、同接触不可辨/半圆非碰撞保证、两速无实际Hz/时延/硬件precision披露与全费。UR5/GelSight/三D455RGB/4task20episode及10–40示教只所测，未核图像素/代码/实机；v2Nov12不倒填，不采first/无训练/普遍单例或硬安全。必要/全文PRE/授权SAVE/fullselfread/sole实际POST仅canonical后到层。

- `SF-2025-ARXIV-2511-06840` — Daily2025-11-12补Nov11；PanoNav exact-v1 MaplessZSON/§3/Eq1–4/全部实验T1–3/Deadlock/Eq5必要writer首次准备、sole R282通过，2+2+2=6，仅多视角派生描述-v-满后summaryqueue-v-导航consumer gap深入。保dotmatrix非depth/metricgraph、f0不读历史、bounded条数非tokens、n/reset/waypoint规则未闭、5起点×10非50独立/失败DTS条件分母、联合消融与强baseline/全部观测/模型控制费；不采无死锁/完整belief/实机安全或净SLO。未核图像素/代码/sim或实机复现；完整PRE/授权SAVE/fullselfread/same sole实际POST仅以后到canonical真实层。

- `SF-2025-ARXIV-2511-05855` — Daily2025-11-12补Nov11；exact-v1全部Method/Experiment/Eq1/T1–4/真实部署限制首次必要writer、sole R310通过，2+2+2=6，仅forceproxy→低力成功示教→学生可见性/真实接触gap深入。保softpenalty非hardcap、TacSL rigid穿透非损伤、50条每任务/256+128点与fullstate权限差、success路径条件分母、10trial力ablation只caption/30trial模态RGB-OP反退、simarm混入真实点云及3060 28Hz非全链SLO；全部工程/训练/失败/标定/数字孪生费。未核像素/code/实机复现；全文PRE/窄SAVE/fullselfread/sole实际POST只本日canonical真实层。

- `SF-2025-ARXIV-2511-05791` — Daily2025-11-12补Nov11；VLAD-Grasp exact-v1完整§3–6/全部式/T1–3必要writer首次，2+1+2=5，仅生成rod标记→非刚体配准资格→真实抓取consumer gap深入。保PCA含λ比尺度/符号det未闭，diag(.5,1,1)反例不指控未核code；rod断口非forceclosure、δ/ε未补、原投影符号未闭。Cornell91.43/Jacquard85.43<88.14、CD-v-UHD反退/去三步std更高、输出-v-reasoning token分母与全API费保；实机FrankaResearch3/Panda/ORBBEC俯视白底hold几秒无完整trial/CI，不授真实wild下界/任意安全或实时。未核图/视频像素/作者code或复现；原核稿全文PRE→真实SAVE/fullselfread→同sole实际POST仅后到本日真实层。

- `SF-2025-ARXIV-2511-06202` — Daily2025-11-12补Nov11；ExpReS-VLA exact-v1完整III–VI/Eq1–19/Alg1/TI–II/Limitations必要same sole R411首次，writer完整消费，2+1+2=5，仅冻结visualfeature producer/有限回放与可训policy consumer gap深入。保1024f32-v-224²RGB只36.75倍单图载荷、相似cos1/−.5给权2/−1或分母0、tuple/action/decoder/小buffer与window N+1未闭；冻encoder非零遗忘/完整任务信息。TI组件名/单因果不齐，TII Push29/30<30/30、一次fail差不授减半/安全，31秒scope/软件兼容未验；全部标注/驻留/预计算检索训练/新旧物理回归费保。未核像素/实现/机器人复现；完整PRE/窄SAVE/fullselfread/同sole实际POST只本日后到真实层。

- `SF-2025-ARXIV-2511-06619` — Daily2025-11-12补Nov11；VLAInherits exact-v1 §3–5/A1–2首次必要writer，2+1+2=5，仅语义先验到动作读出/共训支持与execution条件人口gap深入。保原VLM自标filter、描述词少非全部预训未见、overall/execution非无条件纯vision；Val四checkpoint选点、freeze20k-v-base2–5k、rawemoji-v-tabletop共训与离散/latent混杂。实机freeze28/30与20/28所以overall20/30、五evalseed仅baseline、figcaptionExe-v-textRec冲突及全部费用保；不采普遍遗忘/继承定理、原VLM能力全保或安全/净速。未核像素/code/机器人或训练复现；sole必要/全文PRE/原稿SAVE/fullselfread/同sole实际POST仅本日实际后到层。

- `SF-2025-ARXIV-2511-13207` — Popper，Daily2025-11-19补Nov18BJT；PIGEON exact-v1 Method/Experiments/Conclusion、式1–5/表1–3实际必要，事前2+2+2=6，R62标准通过。仅原图/视域绑定当前几何候选→VLM选点/低层推进与训练privileged距离label的交接gap深入；保0分母guard未闭、单层2D/MP3D SPL及消融时间反侧、commercial API日期标签未核/作者200B不采、v2新增楼层/实机不回填与全部费用。未核图像素/代码/机器人或复现，不授距离reward为语义/安全真值或净实时；完整PRE/SAVE/fullselfread/sole实际POST仅本日后到真实层，不预签。

- `SF-2026-ARXIV-2606-30113` — Daily2026-07-01补Jun30；exact-v1 §3–4/6/A必要，2+2+2=6，仅state-conditioned codec归一/还原接口差额深入。MethodA decoder亦读state；近零scale稳定未闭，保state消融/有限真机/AR与parallel独立训练及全费，未核代码/复现。sole PRE通过，真实保存后实际POST据后到记录。

- `SF-2026-ARXIV-2606-27872` — Daily2026-06-30补Jun29；exact-v1完整§3–5，无附件，2+1+2=5；same sole R45首次必要/作者采用，仅actionhistory/proprioGRU作为fusion gate条件差额深入，不重推三branch；保Eq2 layer/temporal接口未闭、Gate@All94.4<no95、静态95.8-v-best96.4/无seedCI、异backbone/真实trial及HWprecision计时ND。不授belief校准/安全/稀疏省算，未核代码复现。 PRE/actualPOST依本日REVIEW。

- `SF-2026-ARXIV-2606-27807` — Daily2026-06-30补Jun29；exact-v1 §3–4/A1/A2必要，2+1+2=5；same sole最小域及R58正式剩余首次，作者消费，仅population kernel→IF soft reset→rate连续action读出差额深入。不采Eq5全spiking operator展开等价；保Laplacian reward26.72<ANN33.45、memory2.35>1.20与Isaac/RxR反侧，energy为45nm MAC/AC×操作量估算非实机测量，HWprecision/steps/seedCI/端到端时延未披露。未核代码/机器人复现；PRE/actualPOST依本日REVIEW。

- `SF-2026-ARXIV-2606-28133` — Daily2026-06-30补Jun29；exact-v1 §3–5，2+1+2=5，same sole R60首次必要/作者消费，仅camera-t translation bridge/robot另SE3与缺分量监督差额深入。保600h human+robot generic/task额外训练、15tasks×8trial/progress非SR、drawer反退，FM aτ/ε−a与正步noise→data口径矛盾仅精确recipe隔离，HWprecision/seedCI/全费未披。未核代码/真机复现；PRE/actualPOST依本日REVIEW。

- `SF-2026-ARXIV-2607-00666` — Daily2026-07-03补Jul02；exact-v1 §4/5/6/7及supp α配置具名窄纠必要，2+1+2=5，sole R32 Source。仅same-task source/target paired delta/过滤相减具体gap深入，保每scene示教/两次FT、SVD截断、主文.8-v-supp.6/.4与真实任务反侧/全费，不授精确域分离或任意本体接口。未核code/复现，same sole R38完整PRE通过；root指定窄位许可后作者实际SAVE/完整受影响段自读，actualPOST待同一sole读回。

- `SF-2026-ARXIV-2607-00678` — Daily2026-07-03补Jul02；exact-v1 §3/4/5setup/5.4/5.5/6必要，2+2+2=6，sole R32 Source。仅frame-motion中间接口/base-arm typed分支与GT→自产future two-phase训练差额深入；保共享attention/hat范围、ALAM借用、双前向/全预训费及有限实机/无完整deadline。不授严格独立/全exposure消除/物理安全，未核code/复现。same sole R38完整PRE通过；root指定窄位许可后作者实际SAVE/完整受影响段自读，actualPOST待同一sole读回。
- `SF-2026-ARXIV-2607-01804` — Daily2026-07-04补Jul03；2+2+2=6，消费root首次必要，只动作后果predictor连接在线queue中断/下一次首动作flow引导的具体gap深入。保patience印式不闭、监测恢复非成功、truncate-only反侧与1.62–1.68×wall/全费；未核代码/视频/复现，不授真实安全/rollback。root完整PRE/精确位已授，本次真实SAVE/selfread，actualPOST仅本日canonical后到层，不预签。
- `SF-2026-ARXIV-2607-01938` — Daily2026-07-04补Jul03；2+1+2=5，消费root首次必要，只在线Gaussian速度场→localvelocity/offset actionreader具体差额深入。保四RGBD/已知pose/canonical与多轮拟合、分阶段印式不闭、checkpoint非seed、并行非全deadline/全部费用；未核代码/全视频/证明或复现，不授真实dynamics/接触/安全。root完整PRE/精确位已授；本次真实SAVE/selfread，actualPOST按本日canonical后到事实，不预签。

- `SF-2026-ARXIV-2607-01043` — Daily2026-07-03补Jul02；exact-v1 III/IV必要表及V边界，2+1+2=5，same sole R66 Source。仅read-side slot reweight-v-next-hop局部action penalty差额深入；保R2R baseline2.30→decay3.51→combined2.01、testNE反退、write边界和完整费用，离散VLN非真机安全。未核代码/复现；PRE/SAVE/actualPOST仅后到真实层。
- `SF-2026-ARXIV-2607-02222` — Daily2026-07-04补Jul03；2+2+2=6，消费root R44首次必要，仅语言条件空间query→物理velocity field与缓存/积分时钟分离差额深入。保二维local/oracle或人工子指令、非生成flow/全规划、10Hz token反侧与全部费用；未核全controller/代码或复现，不授碰撞安全/完整143ms deadline。root完整PRE/精确位已授；作者真实SAVE/selfread，actualPOST仅据本日canonical后到事实，不预签。
- `SF-2026-ARXIV-2607-02322` — Daily2026-07-04补Jul03；2+1+2=5，消费root R47首次必要，仅采集camera motion×objectpose与固定/动态train mixture、部署activecamera分责差额深入。保base未动/架构比率非普遍、episode-vframes/辅助data混杂、急跳遮挡/长程未验与全费；未核全视频/代码复现，不授唯一内部空间机制/黄金比例/主动控制安全。root完整PRE/精确位及必要窄修已授；作者真实SAVE/selfread，actualPOST仅本日canonical后到事实，不预签。

- `SF-2025-ARXIV-2511-12405` — Popper，Daily2025-11-19补Nov18BJT；VLA-R exact-v1 S3.1–4/S4.1–6/S5/T1–3及Fig9实际像素，事前2+2+2=6，R404准入/路由、R405标准通过，仅显式词典—集合上下文编码—绑定控制具体gap深入。保mean轨迹/控制非交换仅一般推断、yaw/时钟未闭、图非第二实物平台、events/成功分母与监督/预训混杂、goal-agnostic及全费；不授任意零样本词典、驾驶安全或实时SLO，未核代码/视频/实机复现。完整PRE/真实SAVE/fullselfread/同sole实际POST仅本日canonical后到层，不预签。

- `SF-2026-ARXIV-2607-01212` — Jul03补Jul02，2+1+2=5；exact-v1 III–VII/B2必要soleR82源核有效。只progress输出/退让边界/历史gate与buffer清理差额；保any-old-high分支、联合消融/磁铁pose-reset、实机自训练与15rollout及全费；未核代码/复现/物理安全。PRE/SAVE/POST依后到事实。

- `SF-2026-ARXIV-2611-14488`：Daily2026-11-12，2+2+2=6；R47标准必要，仅event与slot/stamp捷径的独立验收差额深入；保visible/hidden同时变两路后再分离、配对episode非多训练seed、sim因果与实机相关、特权detector/真实回返/microstop/duration边界及全费，不授通用去时钟或部署detector。未核视频/代码或复现。

- `SF-2025-ARXIV-2511-12972` — Popper，Daily2025-11-19补Nov18BJT；SplatSearch exact-v1 PDF3–7/III/IV-A–F/V/VI-A–C/TI–II必要，事前2+2+2=6，Mill R496/497/498准入/联合日/完整受限标准。仅真实稀疏map→候选render/goal-conditioned completion→max-match/frontier消费者真gap深入；保生成非独立identity、mask0/阈值与多候选选择、FMM非真实安全、模拟预算/路径非全费。原25trials/SR.77不等整数二元总体比例，不私改；people额外训练不称全新类零样本。未核图像素/代码/视频/实机运行，PRE/SAVE/fullselfread/same sole实际POST只本日canonical后到层。

- `SF-2026-ARXIV-2607-04816`，[exact-v1](https://arxiv.org/html/2607.04816v1#S3)§3–4/6/A，2+1+2=5；只同OAT latent target/GT conditioning→predicted部署及独立horizon，保direct mask非全隔离/gate非许可/反退与全费；root必要/owner与完整PRE已实际核通过并授局部写位；作者实际SAVE/fullselfread，root实际POST待核，未复现。

- `SF-2026-ARXIV-2607-05122`，[exact-v1](https://arxiv.org/html/2607.05122v1#S5)III–VI，2+1+2=5；只长度混杂/目标进展与归一反侧，不写分割recipe，保单episode/stop与stairs过滤、openloop非闭环和全费。未运行模型/机器人；root实际核完整PRE/两肩后授局部位，作者实际SAVE/fullselfread，root actualPOST待核。
- `SF-2026-ARXIV-2607-05377`，[exact-v1](https://arxiv.org/html/2607.05377v1#S3.SS3)§3–6/A2必要，2+1+2=5；仅asymmetricboundary maintain/advance/terminate训练；保76/24与nearuniform口号差额、单fold样本/hold-reset混杂与全费，不采用科学应用或通用安全，未复现。root已实际核完整PRE/直接肩并授局部位；作者实际SAVE/fullselfread，root actualPOST待核。

- `SF-2026-ARXIV-2607-06988` — Daily2026-07-10补Jul09；exact-v1 §3–5/内外训练/测试与Table1–3，2+1+2=5，root R7必要/R8实际owner与修后完整PRE通过。只video fastweights示范适配→videoquery残差→jointattention/action且rollout固定差额，保meta全更新、phase配对、partialprogress/StampPaper反侧及全费，不授在线边执行边学习/零robot监督/安全。未核实现或复现；按窄授实际SAVE/完整selfread，actualPOST以后到真实核为准。

- `SF-2025-ARXIV-2511-18112` — Daily2025-11-26补Nov25；exact-v1§3–5/Eq1–9/T1–3/A/B/F必要、2+2+2=6，仅spatial-map-v-encodedFIFO消费者gap深入。保8A10080GB/50epoch/50steps、成功示教筛选、pose/reset/update/topk recipe缺口、表文成功率冲突及任务反退/全费用；不授跨episode污染免疫、metric地图真值、双动作安全或SLO，未核代码/像素/实机复现。PRE/SAVE/POST以后到事实为准。

- `SF-2025-ARXIV-2511-18085` — Daily2025-11-26补Nov25；exact-v1§3–4/Eq1–10/T1–4/B–C/Alg1/E必要、2+1+2=5，仅可增长混合知识-v固定router gap深入。保H200/B128/每task10K与十task有限顺序、ER1%/实机5%/CLIP先验、层级非单调/NBT末项与实机表冲突、联合ELBO非单调保证及全费；不采用完整NBT scorer/无限技能/安全，未核实现/复现。PRE/SAVE/POST以后到事实为准。

- `SF-2025-ARXIV-2511-18082` — Daily2025-11-26补Nov25；exact-v1§3–4/Eq1–12/T1–3/Alg1/B1–2/E必要、2+2+2=6，仅action-supervised capsule-v-native部署head/输入gate gap深入。保5090训练两stage/BF16、LIBERO/SIMPLER反侧、Eq10非稀疏保证与构图O(N²)/soft-hard全费；原timing设备/控制周期未冻，不授实时/安全，未核实现或复现。PRE/SAVE/POST以后到事实为准。

- `SF-2026-ANTHROPIC-CLAUDE-PLAYS-ROBOTICS` — Daily2026-07-10补Jul09；官方Jul9 launch/核心接口与必要trial/API/latency/vision/compute，2+2+2=6，root R21标准必要/R23具体owner和修后完整PRE通过。只controlinterface/policy-alone-v监督/novel与pausedupperbound的评价资格差额，保不同trial人口、工具/历史与全费用，不授全factorial、实时控制或真实安全；未核代码/机器人复现。按窄授实际SAVE/fullselfread，actualPOST以后到root事实为准。

- `SF-2026-ARXIV-2607-06165` — Daily2026-07-09补Jul08；2+2+2=6，exact-v1 §3–5完整；仅semantic score-v球面系数ego旋转传播/再融合实际差额深入，保已知pose/有限带宽、translation/移动目标未建模、所有视角与时延代价及独立controller。Eq6 log-score作为density矩的R−1/6反例已无害标量重算，posterior校准/MAP/Fréchet/confidence子保证不采用，不否定有效字段旋转/有限作者数据；Suppl未取不冒其检测/置信实现已核。未核代码/机器人运行复现；完整PRE/root精确位/SAVE/selfread/sole实际POST以后到canonical为准。

- `SF-2025-ARXIV-2511-17855` — Daily2025-11-26补Nov25；exact-v1§3–7/A1 Eq7–18/B3/C4/C7必要、2+2+2=6，仅物理-v语言局部偏好观测分责gap深入。保≤6features/对角Gaussian与正variance、mask非硬锁/公式口径未闭、600sim与15人/SEM、CPU约1minute每episode和双gpt4o调用/全部费用；不授完整variance recipe、概率校准或驾驶SLO，未核实现/复现。PRE/SAVE/POST依后到事实。

- `SF-2026-ARXIV-2607-06882` — Daily2026-07-10补Jul09；原2+1+2=5，R25标准必要/R29实际owner完整PRE。仅采用正文受限机制与直接反侧，未核实现/复现或生产SLO；唯一窄位真实SAVE/fullselfread后交root actualPOST，不预I/DAY。

- `SF-2026-ARXIV-2607-06678` — Daily2026-07-10补Jul09；原2+1+2=5，R25标准必要/R29实际owner完整PRE。仅采用正文受限机制与直接反侧，未核实现/复现或生产SLO；唯一窄位真实SAVE/fullselfread后交root actualPOST，不预I/DAY。

- `SF-2026-ARXIV-2607-06262` — Daily2026-07-09补Jul08；[exact-v1](https://arxiv.org/html/2607.06262v1) §3–5/A/C/D1–3/E必要，2+2+2=6，仅加权target与source-condition/OT配对差额深入。熵/TD/baseline/chunk完整recipe及精确conditional保证隔离，不整family H；保finite-alpha/empirical边际、ESS/clip、N候选×NFE+critic/不同训练人口、真机人工重置与全部费用，未核代码/硬件或复现。PRE/SAVE/sole实际POST以后到canonical为准。

- `SF-2026-ARXIV-2607-07608` — Daily2026-07-10补Jul09；2+1+2=5，R31准入、相称必要及R36实际错误依赖域PRE通过。仅窄纠旧正文/schema和旧trace唯一语义行为visual kv/actionhidden来源分责，不搬旧Daily元数据、不重复新段；保episode/identity/reset及派生状态边界。模拟器/选择checkpoint、合并/检索损失和全部编码/训练/控制费，不采无损记忆或真机保证；未核实现复现。真实SAVE/完整受影响块自读后交root actualPOST，不预I/DAY。
- `SF-2025-ARXIV-2511-18810` — Daily2025-11-26补Nov25；exact-v1§4–5/Eq1–7/T1–5/§7–9必要、2+2+2=6，仅组件merge-v独立head/episode路由gap深入。保LoRA/mask/M初始forward与全部驻留、Eq3非signalignment、Qwen.5B/任务suite-v单task、mean退步/本体Handover反侧及全费；不授普遍不可合并/零性能损失/安全，未核实现/复现。PRE/SAVE/POST依后到事实。
- `SF-2025-ARXIV-2511-18960` — Daily2025-11-26补Nov25；exact-v1§3–5/Eq1–14/T1–6/A必要、2+2+2=6，仅上次action-hidden→初始化/视觉reweight双consumer gap深入。保OpenVLAOFT后额外适配/A800/LoRA32/K4-detach、8-v真实25chunk、表项/扰动/90%prune反退、state索引未闭与全费；不授充分belief/完整索引recipe/硬剪/实际SLO，未核视频像素/实现/复现。PRE/SAVE/POST依后到事实。

- `SF-2025-ARXIV-2511-19878` — Daily2025-11-27补Nov26，exact-v1 §3.2/4–6/8–11/T1–8/Alg1必要、2+1+2=5；只模块软proximity-v-freezing/featureteacher差额深入，保固定设计非learned、触发时点/逐层伪码/系数域不作完整recipe、任务反退/10trial与不同budget全费。不授收敛/无遗忘/物理安全，未核代码或复现；完整PRE/实际POST仅本日后到记录。
- `SF-2025-ARXIV-2511-19236` — Daily2025-11-26补Nov25；消费R132 exact-v1§3–6/T1–5/8.1–8.4/T9–10/9.2/9.4/T11必要、2+2+2=6，仅LA/residual/PD与过期slot消费gap深入。保H50/K5、50Hz/200Hz/ceil offset、success非命令完成/standreward hacking、TMR语义-v稳定/CFG反侧与teacher/全部训练控制费；不授平均26/16ms为尾SLO或任意视觉/安全，未核视频/实现/硬件复现。PRE/SAVE/POST依实际后到。

- `SF-2026-ARXIV-2607-06522` — Daily2026-07-09补Jul08；[exact-v1](https://arxiv.org/html/2607.06522v1) 核心/关键对照/直接限制及相关实现必要，2+2+2=6，仅初态/动作放置/首碰撞后果分责及代理门控具体差额深入；保正文限定、反侧/完整人口与全费，不授通用正确性、安全或净速度。未执行源码/复现实验；真实PRE/SAVE/sole实际POST见本日canonical。
- `SF-2025-ARXIV-2511-19912` — Daily2025-11-27补Nov26，消费sole R47 exact-v1必要及R49轻检，2+2+2=6，仅轨迹统计query初始化→双向直接回归/专用修正gap深入。保CoT/动作先验全费、lr打印冲突、RL/碰撞反退及局部动作计时；Eq2斜率非曲率/Eq3非向心加速度，不采完整物理GRPO recipe/安全或全链61倍，未核code/复现；完整PRE/实际POST依本日后到。
- `SF-2025-ARXIV-2511-20095` — Daily2025-11-27补Nov26，消费sole R50 exact-v1§3–7/式1–23/T1–9必要及R51 current-v2同式，2+2+2=6，仅WM多候选teacher→单student query/score两转移接口gap深入。保Eq11负负归一方向/零分母未闭、非独立安全/非唯一动作、comfort/collision反侧、248+168GPUh及全费；不采完整rewardrecipe/因果安全或净65.6%，未核code/复现；完整PRE/实际POST依本日后到。

- `SF-2026-ARXIV-2607-06537` — Daily2026-07-09补Jul08；[exact-v1](https://arxiv.org/html/2607.06537v1) 核心/关键对照/直接限制必要，2+1+2=5，仅历史视图/metric affordance→操作就绪base pose→到位再观测交接具体gap深入；保正文限定/反侧与全费，不授物理真值、安全或净SLO。未执行源码/实机/音频或图像复现；真实PRE/SAVE/sole actualPOST见本日canonical。
- `SF-2025-ARXIV-2511-18950` — Daily2025-11-26补Nov25；消费R160 exact-v1§3–5/Eq1–7/T1–4必要，2+1+2=5，仅指令均值条件化全局FiLM/局部shift queries双consumer gap深入。保OpenVLAOFT双视觉encoder/两camera分摊未唯一、单路guidance-v预算、Goal/Spatial反退、小实机有限与全费；不采attention因果/无损/全部实时或安全，未核图点/实现/复现。PRE/SAVE/POST依实际后到。
- `SF-2025-ARXIV-2511-20156` — Daily2025-11-27补Nov26，消费sole R58 exact-v1§3–5/A–C/T1–10必要，2+2+2=6，仅多query轨迹-vconfidence加权futureBEV辅助/部署单选gap深入。保history/intent先验、非路径积分严格recipe、加权选择偏差/K坍缩、配置R34-vR50/precisionND与局部反退/全费；未核code/像素/复现，不授全未来或物理安全，完整PRE/实际POST依本日后到。
- `SF-2025-ARXIV-2511-20330` — Daily2025-11-27补Nov26，消费sole R60 exact-v1§3–6/T2–4/式1–9必要，2+2+2=6，仅成功demo类型检索→接触/3D注册→动作迁移gap深入。保rigid/articulated双消费者、分割/动力学支持/自判成功未真、L3与长程反侧/实机分母ND和全费；未核code/像素/实体复现，不采开放世界自修复或安全，完整PRE/实际POST依本日后到。

- `SF-2025-ARXIV-2511-21135` — Daily2025-11-28补Nov27，2+2+2=6/安全受影响深入；R25 exact-v1 §3–5/A4/B必要，只固定semantic→动作适配与expert-relative clearance gap。保H20/BF16/96→32→16卡、sim180与success允许两碰撞、SR/SPL反侧、实机51/60与CityWalker37/60非表62.5、云A10>5Hz非tailSLO及全费；未核实现/复现，不授开放人机安全。
- `SF-2025-ARXIV-2511-19033` — Daily2025-11-26补Nov25；消费R197 exact-v1§3–5/T1–3/A1–4实现/metric/检索与frontier必要，2+2+2=6，仅结果派生经验双rank→hierarchicalfrontier gap深入。保PASSFAIL非因果、selfcitation非验收、SR格式/LLM子集与fallback冲突、GOAT不同成功人口/反退和全费；不采全人口精确SR/SPL/因果经验/实机安全，未核A5/全B/C/图像/代码/复现。PRE/SAVE/POST依实际后到。
- `SF-2026-ARXIV-2607-06701` — Daily2026-07-10补Jul09；原2+2+2=6，消费sole R86 exact-v1§3–6/T2–3，仅begin/end/future/一pending transaction的引擎frame排序与client观察边界差额深入。保相邻transaction非相邻frame、非原子rollback、sharedmemory非免GPU读回、paused/singlestep资格与全部队列渲染控制费，不授物理保真或闭环deadline。R89实际owner/完整PRE授唯一位，真实SAVE/selfread后actualPOST依canonical后到；未核实现/复现，不预DAY。
- `SF-2025-ARXIV-2511-19221` — Daily2025-11-26补Nov25；消费R201 v1§3–5/T1–7/A1–3/B/T8/11/D必要，2+2+2=6，仅自产框IoU/四query读域与真实词库部署consumer gap深入。保GT-vmodelpred权限/分项AP退、NAVSIM90.2另词库非直接MLP、LiDAR/任务mix与局部refresh非完整KV、子域倍率/全费；不采概率校准/精确cache/实体安全或净16倍，未核全C/图mask/源码/复现。PRE/SAVE/POST依实际后到。
- `SF-2025-ARXIV-2511-19914` — Daily2025-11-27补Nov26，消费sole R98 exact-v1§3–4/A/B/D/F必要，2+2+2=6，仅分域预训/两阶段D梯度权限-v前帧预测文字consumer gap深入。保域loss非距离/符号与学生人口未闭、困难split请求、openloop/两帧与Mix反退/8H100precisionND及全费；不采完整对抗recipe/界或闭环安全，未核像素/code/实路复现；PRE/实际POST依后到。

- `SF-2025-ARXIV-2511-21169` — Daily2025-11-28补Nov27，2+1+2=5；R48 exact-v1 III–IV/upper/ablation必要，仅15lower/14upper/冻结+task-delta协调gap深入。保FK固定torso/force课程/critic特权、4096env/4090D与OrinNX作者50Hz非deadline、112.8kg轮cart非直接lift、局部振荡/手端载荷与全费；未核实现复现，不授物理安全。
- `SF-2025-ARXIV-2511-21584` — Daily2025-11-28补Nov27，2+2+2=6/安全深入；R48 exact-v1 §3–4/limits/A2必要，仅sim受限冻结base残差与Q候选分责gap。保HUGSIM近ref筛选/teacher-forced、20-v6候选、nominal/safety NC反退、render.3+base.5非4Hz全链与全费；未核代码/道路复现，不授实车安全/净实时。
- `SF-2025-ARXIV-2511-20906` — Daily2025-11-28补Nov27，2+2+2=6；R37 exact-v1方法/实验必要，仅difficulty selector→steps/solver与全cycle费gap深入。保三budget-v六phase/10-v30cm未齐、8人20k标签邻帧划分、CNN-vFT反序/1.357-v1.535s全周期与局部退步；未核代码实机，不授闭环deadline/安全。

- `SF-2025-ARXIV-2511-21054` — Daily2025-11-28补Nov27，2+2+2=6；R61 exact-v1 §4–5/T1–4必要，仅triangular noisyplan跨控制时钟-vreplan gate gap深入。保kappa整除/M64top8、Inv索引未齐、J/TD proxy、locomotion反退/5seed、.086/.052s作者平均不含tail与全费；未核代码/实机，不授通用11–24.8x/安全。

- `SF-2026-ARXIV-2607-06323` — Daily2026-07-09补Jul08；原2+2+2=6，exact-v1 §3–6/B1–4/C核心标准，唯一history-conditioned latent中心/视觉BC offset/同坐标RL residual→手target/wrapper差额深入。保task-specific数据/6DoF→2D、armnative/hand绝对目标再转delta、decoder不证全域demomanifold、同视觉classifier奖励与终验/未标负例/无独立安全及全费。不采用AppA offmanifold公式保证或完整latent-v-executed critic recipe，未核全F波形/代码/实机复现；完整PRE/POST依本日后到，不预I。

- `SF-2025-ARXIV-2512-00324` — Daily2025-12-03补Dec02；exact-v1III–V，2+2+2=6，Source§7/R16；仅selected exo–robot topology/命令与状态/触觉同步接口gap深入。保workspace额外条件、MAE latency补偿、DP-Tac时间反退、v1/v5任务人口分责及全部制备控制费；不授human到任意hand、无retarget误差/安全，未核视频/代码复现。PRE/SAVE/POST以后到实际记录。
- `SF-2025-ARXIV-2512-00062` — Daily2025-12-03补Dec02；exact-v1§3–4，2+1+2=5，Source§7/R15；仅随机tempo先扩behavior prior、online再收窄gap深入。保position-target前提、插值印式不作recipe/state-onlysim/400eval、成功人口时间/失败成本及全费用；不授快放安全/视觉真机泛化，未核视频/代码复现。PRE/SAVE/POST以后到实际记录。
- `SF-2025-ARXIV-2512-00453` — Daily2025-12-03补Dec02；exact-v1III–V/表II–V，2+1+2=5，Source§7/R16；仅一次KNNquantile/后episode专家查询gap深入。保exchangeability/policyshift、q批量越B/quantile边界、收敛run人口/Hopper反退与距离校准训练全费；不授硬label budget/实时接管或conformal安全，未核代码复现。PRE/SAVE/POST以后到实际记录。
- `SF-2025-ARXIV-2512-00085` — Daily2025-12-03补Dec02；exact-v1§3–5/Alg1/表1–6，2+1+2=5，R18标准/本§24仅current+goal动态生成policy权重gap深入；保每轮装载费、β0常量距离/terminal非成功、950demo/500epoch与sim/real人口、OOD erratic及全费，不采goal-only缓存/单调物理进度或收敛/安全，未核实现复现。PRE/SAVE/POST依后到实际记录。

- 2026-07-11 omission supplement / 2607.08024v1：R27标准必要复用，§3.1–3.2视觉span hidden/监督来源与技能consumer补核；不授自适应最优、几何真值或外给感知不存在。

- `SF-2025-ARXIV-2512-02013` — Daily2025-12-03补Dec02；exact-v1 §3–4/A/B/D，2+2+2=6/sole R119；仅manual显式prompt/隐式KV两consumer与描述刷新-v完成gap深入。保400k/10k/100demo额外费、20goal/评价重复非trainseed、关键步非单调/1kPSNR反侧及全费；不授解释忠实或安全，未核实现复现，PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-02002` — Daily2025-12-03补Dec02；exact-v1 III–VI，2+1+2=5/sole R107；静态程序预测反馈-v真实execution gap深入。保20task三repeat/8task实机分母未齐、正确code-v带错code分责、T1/T5差异/API和全费ND；未核实现实机复现，不授text=环境，PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-00903` — Daily2025-12-03补Dec02；exact-v1 §3–4/A–C，2+2+2=6/sole R122；仅训练4D输入/辅助head-v部署剩余2D消费者gap深入。保3viewFIFO仅front消费、SmolVLA训练目标变、.53-v.55及Jetson .166/.167s、450M/100Maction与全费；未核实机/代码复现，实际POST以后到记录。

- `SF-2025-ARXIV-2512-00975` — Daily2025-12-03补Dec02；exact-v1 §3–4/A–D，2+2+2=6/sole R136；仅共训context-v各模态mask/提交与控制时钟差额深入。保chunk8/2048bins、额外LIBERO标签、text81.5→68.7反退与.22s摊销非fresh40Hz/全费；未核图像素/代码或控制复现，实际POST以后到记录。

- `SF-2025-ARXIV-2512-01031` — Daily2025-12-03补Dec02；exact-v1 §3–5/7.1/7.2/7.4，2+2+2=6/sole R143；仅旧image+预测接管state-v真实观测与共享offset训练差额深入。保4H100/3.26×step非同质净速、delay反退/16rollout两点score与理想reaction公式/全费；未核动作执行或实现复现，实际POST以后到记录。

- `SF-2026-ARXIV-2607-13028` — Daily2026-07-16补Jul15；exact-v1 §3–6.3/6.5/7/E，2+2+2=6/root R39必要、R43具体owner/PRE通过，仅程序化训练人口/执行数据面的采用域深入。保shared host-vH2D、GTstate/HDmap、不同预算/无全factorial与future sim2real，不采SPS为样本效率/真实安全；未核实现/复现，actualPOST以后到本日独核为准。

- SF-2025-ARXIV-2511-22181 — Daily2025-12-02补Dec1；2+1+2=5，R52必要标准/R183具体输入与mode选择反侧gap，§137受影响域深入。保blankimage局部/多modetop1退、三输入权限/oracle非部署/RFS非安全及全费，不采普遍视觉无用或多轨迹全面优；未核像素代码实车复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-22928 — Daily2025-12-02补Dec1；2+1+2=5，R125 exactv1必要标准，§140仅prefix前兆-v-未来假设/建议及事后pseudo碰撞时钟资格gap深入。保selected事故人口/正常FPR未齐、链teacher共偏/无单拆归因/规模反侧与全部费，不采真实避险时间/因果faithful/更安全；未核像素代码实车复现。PRE/SAVE/POST据实际。

- `SF-2026-ARXIV-2607-12356` — Daily2026-07-16补Jul15；exact-v1 StageI/II与§4.1/4.3/5最小必要，2+2+2=6；只场压缩→额外GS摘要/保2D动作消费者差额采用域深入。保Morton-globalmatch、同view/demo十trial、query256反退与位置3/10、posed校准/全费和SLO ND；未核代码或复现，不授全空间真值。R59标准必要与R62实际owner/逐文PRE通过，作者按所授窄位SAVE并自读，实际POST待同root。

- SF-2025-ARXIV-2511-22865 — Daily2025-12-02补Dec1；2+2+2=6，R113必要标准/R203实际gap，§150仅MC均值→binaryentropy向.5拉回→候选聚合资格深入。p<.5被抬高/非独立variance与严格安全未证近文，保非反应NAVSIM/训练GT权限/分项反退与全费，不补safe recipe；未核代码复现。PRE/SAVE/POST据实际。

- `SF-2026-ARXIV-2607-12931` — Daily2026-07-16补Jul15；exact-v1 §3.1–3.2/4.1–4.3/C最小必要，2+2+2=6；只cluster-conditioned探索-v-deploymentselector具体差额深入。保同†warm/interaction预算不等全费、K10/128rollout反侧、位置接口未齐、A800与HIL/实机协议分账；未核实现/复现，不授真实mode/全支持。R70必要及R71实际owner/逐文PRE通过，作者按授权窄位SAVE并自读，actualPOST待同root。

- SF-2025-ARXIV-2511-22697 — Daily2025-12-02补Dec1；2+2+2=6，R102标准/R207实际gap，§152仅actiondemo留一trajectory kNN选头→实际模块mask/checkpoint深入。保Q/O/FFN/norm及辅助更新/冻结差、selector非因果与subset重合非无干扰、button/多任务退及全费，不采全能力保持/控制安全；未核代码实机复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-22780 — Daily2025-12-02补Dec1；2+1+2=5，R110必要标准/R208实际gap，§152仅原clutter/occlusion失败人口与DvFC量尺-v-干预后成功深入。保排除/等bin非自然率、共变非因果/overall组成-v条件率、不同子集/oracleunion及全部费；不采全域鲁棒/实机安全，未核代码复现。PRE/SAVE/POST据实际。

- `SF-2025-ARXIV-2512-01358` — Daily2025-12-03补Dec02；exact-v1 III–VI，2+1+2=5/sole R194；仅模拟/派生模态producer-v融合/部署consumer差额深入。force实际physicsengine非真机，保GR1表未见/G1分母与四channel更新资格未闭/全费；未核像素/代码/实机复现，实际POST以后到记录。

- SF-2025-ARXIV-2511-23055 — Daily2025-12-02补Dec1；2+1+2=5，R141标准/R216实际gap，§157仅perspective六层外显schema-v-atomic/ROUGE格式支持-v高层计划深入。保抽取同源/前错后对非全链必要、SR非执行/集合可多错不验序、低层future与全部费，不采真人心智/物理闭环；未核代码复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-23186 — Daily2025-12-02补Dec1；2+2+2=6，R155标准/R220实际gap，§161仅目标有向挡物递归→当前集合→独立可达抓取consumer深入。保图/amodal人标/终集IoU非pathfaithful、NED未闭/四view非独立、D2人工排错复位共同场景及全费，不采最短安全/无人长闭环；未核代码实机复现。PRE/SAVE/POST据实际。

- `SF-2026-ARXIV-2607-12892` — Daily2026-07-16补Jul15；exact-v1III-A–C/IV-A/E/V，2+1+2=5/R78标准必要，仅跨episode平衡progress纠正→advantage消费差额深入。保no-advantage基线非raw-time、单policy/Blue-gray反退、视觉alias/时间带非真误差证书及全费，不采唯一归因/通用value/安全，未核实现复现；PRE/SAVE/selfread/实际POST依同root记录。

- `SF-2025-ARXIV-2512-01550` — Daily2025-12-03补Dec02；exact-v1 III–V及实现/附加评价，2+2+2=6/sole R213；仅hindsightmilestone-v未知部署目标/双latentconsumer差额深入。保fullinstruction/最多20obs、M_t未知/long退化、sim SR-vSPL反退/未闭stop和全费；未核像素/代码/实机复现，实际POST以后到记录。

- `SF-2025-ARXIV-2512-01773` — Daily2025-12-03补Dec02；exact-v1 §3–4/A–D，2+2+2=6/sole R231；仅kinematic示教producer-v物理有效数据/部署consumer差额深入。保focal1000/单图prior、rigidfollow非contact、18.6s摊销未闭/12trial/π0适配和全费；未核像素/源码/实物复现，不授真实data全替代，实际POST以后到记录。

- `SF-2025-ARXIV-2512-01946` — Daily2025-12-03补Dec02；exact-v1 III–VI/TI–VI必要，2+2+2=6/sole R253；仅失败producer-vplan/exec判定-v有预算重试consumer差额深入。保真实loop非离线、三retry非等费/real额外适配、多视角work混杂与反退/小样本及全费；未核视频/源码/机器人复现，不采真实安全保证，实际POST以后到记录。

- `SF-2025-ARXIV-2512-04381` — Daily2025-12-06补Dec05；exact-v1 III–VI/式与TII–III本人标准、R30/35独核，2+1+2=5；仅共享语义/phase-v-两独立consumer时钟与窗口均值协调gap必要深入。保50demos/两任务有限人口、noCL导航反胜、碰撞非安全/非嵌套rates、低层符号与noise schedule未闭及全费，不采完整controller recipe/通用HITL保证。未核全图/代码/复现；PRE/SAVE/selfread/actualPOST只后到实际层。

- `SF-2026-ARXIV-2607-12680` — Daily2026-07-16补Jul15；exact-v1 §3.2–3.5/4.3–4.4核心匹配及反侧，2+1+2=5/root R108标准必要通过。仅execution三态触发intention与coarse-route→action-query条件化接口差额采用域深入；保privileged recovery/checker-v部署无oracle、两3B-v单7B混杂/调用数非净费/全费，不授物理安全，未核代码/视频复现。PRE/SAVE/selfread/POST仅后到canonical实际层。

- `SF-2025-ARXIV-2512-04952` — Daily2025-12-06补Dec05；R83 exact-v1§3–4.4/Alg1/T1–2/A.1–3已充分标准必要层复用，2+2+2=6；仅动作codec轴-vBARconsumer和完整周期gap深入。保物理量/码层非唯一频率、块内近似/teacher支持未闭不授exact、B7/B8和调用数不拼、WBC完整链反慢/码本非单调与全费；不授safety，未核机器视频/源码或复现。完整PRE/真实SAVE/selfread/solePOST以后到层。

- `SF-2025-ARXIV-2512-05964` — Daily2025-12-09补Dec08；2+2+2=6，消费soleR44 exact-v1 III–VI/Alg1必要标准充分层；仅随机delay/逐token clean-prefix条件与postfix-only训练差额深入。保d≤H-s/训练支持、Eq2-vAlg1符号不采recipe、低delay反退/平均非SLO与全费；未全附件/实现复现，PRE/SAVE/POST依实际。
- 2026-11-14：2607.10369v1（VINE）标准必要核§2/3/5与A1.1条件/A4实现配置，仅采用重噪endpoint sampler改变value-gradient路径；保posterior均值非原动作分布、Gaussian确定性非非凸稳定、joint实机对照/人工与完整费用，不核全部proof/代码或宣布训练复现。Owner MULTIMODAL-EMBODIED-VLA，00787与03540完整两肩不改。

- `SF-2025-ARXIV-2512-07212` — Daily2025-12-10补Dec09；R44 exact-v1 forward/reverse bridge/SOC定义、实验主表与限制标准，2+2+2=6；仅observation端点/初态-v普通条件输入差额深入。保4090/三seed/5task×50demo×10eval、Franka/ZED2i、task52/50与epoch3000/4000等未闭和全费；未核全部推导/代码/机器人复现，PRE/SAVE/fullselfread/solePOST以后到事实。

- `SF-2025-ARXIV-2512-05693` — Daily2025-12-09补Dec08；2+2+2=6，消费soleR73 exact-v1 §3–4/T1–8及B必要训练/路由/条件读取充分层；仅异构动作支持/深度expert分责差额深入。保padding、top4/8及flow方向不拼recipe、分项反退和全费，不授通用本体/安全；未全routing/复现，PRE/SAVE/POST依实际。

- 2026-11-14：2607.11167v1原6，§3–6/7.7–7.8标准必要充分，仅per-view unbounded image action→一致相机三角化/姿态consumer差额深入；保非任意预测可逆、aug非严格等变、plane阈hold仅训练、bestcheckpoint/2seed/20trial与全费，不采代码/全proof或物理安全。Owner MULTIMODAL-EMBODIED-VLA，18374完整接触proposal段与29419完整RAAP段两肩保护。

- 2026-11-14：2607.10706v1原6，§3/4/5及6.2/6.6/6.7标准必要充分；仅heatmap分类单pass-v连续像素denoise的采用差额。保标定自洽非真实误差保证、SE3复合codebook比较受限、GT量化非policy精度、出视域训练hold/几何consumer与全费，不核pseudocode/全equivproof。Owner MULTIMODAL-EMBODIED-VLA，11167完整段/marker后与29419完整RAAP起段前。
- 2026-11-14：2607.11884v1原6，§3–5/7、B1–3/C3–5/F2–3标准必要，仅共享noisystate/column与point仿射-vnoise线性差额；保Gaussian路径非无条件等价、oracleframe/成功轨迹选择、三expert实机/多clock与全费。不核全实现或授安全/大VLA。Owner MULTIMODAL-EMBODIED-VLA，11498完整pointmap段/marker后与2509-08813完整Calib3R段前。
- 2026-11-14：2607.10206v1原6，Prelim/Method/Experiments/A标准必要，仅source-handle内部lift/自由-v干预接口差额；保γ训练源mass-vπ部署不自动同、softanchor/finiteODE、五calls复合干预/固定初态selector与全费，不采无条件marginal/真实skill或安全。Owner MULTIMODAL-EMBODIED-VLA，06203完整RGSD段/marker后与09893恢复示教完整段前。
- `SF-2025-ARXIV-2512-06261` — Daily2025-12-10补Dec09；原2+2+2=6，writer§60 exact-v1 II–V/Def1–4/Assumption1/Theorem1/Alg1–3/TI标准必要；仅denoise各sample与最终混合双shield消费者差额深入。保x0∈C/known f/backup与连续路径前提、RTX4090/N100/K20000/T50、projection6-v36障碍/AccelTT1.631s/全费；不采精确目标分布/全局最优、全subsecond或实机安全。未核代码/外置视频/实机复现，PRE/SAVE/selfread/same sole actualPOST依实际。

- `SF-2026-ARXIV-2607-13245` — Daily2026-07-17补Jul16；[exact-v1](https://arxiv.org/html/2607.13245v1)§4.1–4.6/5.1–5.2/6.1–6.2及Table1必要，2+2+2=6；仅按需dense语义生产时点与dormant/active生命周期的具名差额采用域深入。保dormant增长、Top3/intent遗漏、identity/geometry-caption新鲜度分责、记录grounding非物理闭环与全部费用；未核动态cache实现或宣saturation普遍因果/常数总memory/实时SLO。

- `SF-2025-ARXIV-2512-06112` — Daily2025-12-10补Dec09；原2+2+2=6，sole R70 exact-v1 §3.1–3.4/式1–10/§4.1–4.3/T1–6/§5/E标准有效复用。仅数值token几何-v有限采样-v轨迹consumer gap深入，保Janus1.5B/20001tokens/有限范围、32Ascend训练与多阶段预算、非单调步数/质量时延反退及全费；不采GRPO完整path概率/真实安全或等质9倍，未核全D超参/全部附件/实现复现，PRE/SAVE/全新增自读/同sole actualPOST依实际。

- `SF-2025-ARXIV-2512-08500` — Daily2025-12-11补Dec10，2+2+2=6，exact-v1 §3–5/必要受影响域与soleR37/R57复用；仅AR2D future→3Dphysics/camera-conditioned tracker gap深入。保3D/multiview/jitter负侧与所有先验/控制费，不授无需camera/3D或唯一物理恢复；未核实现/复现。PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-07976` — Daily2025-12-11补Dec10，2+1+2=5，exact-v11770h/structured-noise/goal-distance必要层与soleR45/R56复用；仅privileged noisy scalar→video VLD交接gap深入。保ordinal非最短距离、其他policy输入/confidence反退/false-stop与全费，不用v3GeoNoise3000h，不授纯RGB或sim2real；未核实现/复现。PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-08580` — Daily2025-12-11补Dec10，2+2+2=6，exact-v1AWE/horizon/三阶段/food必要与soleR37/R57复用；仅language action prior→embedding/horizon与理由-v动作验收gap深入。保407B先验/全费、subtask reset非九步、self-completion非postcondition，不授通用推理/实时；未核实现/复现。PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-08333` — Daily2025-12-11补Dec10，2+1+2=5，exact-v1必要与soleR35/R57复用；仅同坐标generalist/FT部署前插值/validation工作点gap深入。保Eq3未闭、OOD选参/generalist先验/原新技能及全费，不采无遗忘或安全组合；未核实现/复现。PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-08233` — Daily2025-12-11补Dec10，2+2+2=6，exact-v1 §3/必要评价域与soleR32/R56复用；仅VLM spatial prior×human-video likelihood/CDF→controller gap深入。保条件假设/单位/safe-only、不同视帧/DTW负侧与全费，不授校准Bayes posterior或物理安全；未核实现/复现。PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-07410` — Daily2025-12-10补Dec09；原2+2+2=6，soleR231 exact-v1 §3/§4.1–3/式1–6/§5.1–4/T1–3/Fig2–7文字caption/§6标准充分复用。仅joint-pair图/三流到短动作consumer gap深入；保IsaacGym/PD、成功每motion8轨迹、8RTX4090模型约12h非全费、SIG全score/无保留后归一、1/8edge FID反退和MModality低于部分基线。未核§8视频/9–11全部补充或物理指标/实现复现，不采真实安全/全部compute净省，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-07472` — Daily2025-12-10补Dec09；原2+2+2=6，writer§129/soleR242 exact-v1 §3.1–3.2.2/式1–2/§4.1–4.2.2/式3–6/§5.1–4/T1–5/caption/§6标准充分复用。仅停滞trigger-vfield/历史/实际waypointconsumer gap深入；保低cost较好、顺序实移动/EEF不恢复完整状态、T2正文表不同/20trial极端2–3成功、候选13低10及185ms口径/全费。未核A/B全部任务/像素/代码实机复现，不采安全rollback/全虚拟/任意OOD，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-08280` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/soleR65复用；仅同horizon双分布交替/独立ranker gap深入。保score非exact、nonefeasible/过修正、Go2/warmstart与全费；未核实现/实机复现。

- `SF-2025-ARXIV-2512-08629` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/soleR72复用；仅screenshot→calibrated mechanical contact gap深入。保softwaremirror/CRSE分母/type多tap/全费，不授任意手机权限与安全；未核硬件/代码或复现。

- `SF-2025-ARXIV-2512-07371` — Daily2025-12-10补Dec09；原2+2+2=6，soleR227 exact-v1 III/IV-A–C/式1–4/V-A–D/TI–IV/caption/VI/Limitations标准充分复用。仅语义/空间phase→DTW标签转移→差速监督consumer gap深入；保episode0/人工与GPT/InternVL、fixedρ下O(Tb)=O(T²)、ACT/DP真实重训、任务宏平均非trial汇总/多个success与time反退、gripperguard非全安全与全费。未核视频像素/实现/真机复现，不采全自动/免训/普遍净throughput，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-11218` — Daily2025-12-16补Dec15；exact-v1 III–IV/VI任务对照与ablation/VII-E/VIII，2+2+2=6，仅pre-contact显式姿态重排-v-post-contact latent adaptation consumer差额深入；V理论反侧依soleR10，不采Eq18条件MI/容量保证。保分期/训练费、prior依赖、OOD/遮挡/早停反退，不授无遗忘/净实时或物理安全；未核实现/图像素/复现。PRE/SAVE/POST以本日实际记录为准。

- `SF-2025-ARXIV-2512-11226` — Daily2025-12-16补Dec15；sole R14 exact-v1§4式1–12/Alg1/§5T1–5/§6标准必要复用，2+2+2=6，仅初始轨迹条件latent→offset与GT相对改善训练gate的权限gap深入。保NAVSIM/nuPlan/CARLA有限人口、All-v-Auto反退、g/y与配置标签张力及全部费用；不采未来GT/真实counterfactual安全或净SLO，未核实现复现。PRE/SAVE/actualPOST依本日实际记录。

- `SF-2025-ARXIV-2512-11584` — Daily2025-12-16补Dec15；sole R50 exact-v1§3Alg1/§4T1–3/§5标准必要实际核复用，2+1+2=5，仅typed固定plan-v-VLM边界/predicatefree验收gap深入。保100LIBERO74/93为harness接受、825→2124样本/horizon混杂、无独立人标/真实option与confidence校准及全费；不采verified skill/安全控制/计划搜索已实现，未核实现复现。PRE/SAVE/actualPOST依本日。

- `SF-2025-ARXIV-2512-11047` — Daily2025-12-16补Dec15；sole R62 exact-v1§3/4.1–2/T2/5/A1–2/B2–3/C3–4实际必要层复用，2+2+2=6，仅双独立LAM→本体双臂/移动intent→LMO消费者gap深入。保Prismatic7B/300h/8H100训练与单H100RL、X2/4090/10-v50Hz、3×25trial/78%subgoal非task/遥控导航与成功人口费及Eq2未闭；不采持续巡航recipe/物理安全/全净速，未核实现真机复现。PRE/SAVE/actualPOST依本日。

- `SF-2025-ARXIV-2512-07582` — Daily2025-12-10补Dec09，2+2+2=6，writer§177/sole R298 exact-v1 III-A–C/式1–10/IV/V-A–E/TI–VI/caption及VI标准必要充分复用，仅swapcycle码型-vexpertvideo/query/真实actionconsumer差额深入。保藏码/非动作等价、future监督-v部署、目标本体posttrain、语言配对与伪pose/mesh、12task-v表10未齐/分项退步和全费；未核像素视频/代码/真机复现/后版本，不授zero-shot本体或物理安全，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-07697` — Daily2025-12-10补Dec09，2+2+2=6，sole R315 exact-v1 III-B/IV-A–D/式2–8/整数remark/Alg1–2/V-A–B及Fig3–10文字标准充分复用，仅同步chunk轨迹重映射-vdelay条件consumer差额深入。保总gap-v事前δ可得/坐标/可达性、firststep-vHact未齐/取整残段、三任务全ManiSkill/各自重训、noise1000非明确NFE与全示教/测量/训练费；未核真实硬件/像素/代码复现/后v2，不授真机/zero-shot/实时安全，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-07032` — Daily2025-12-10补Dec09，2+1+2=5，sole R104 exact-v1§II–V/式1–10/TI/Fig1–6文字标准充分复用，仅joint-force绑定/方向变换-v错位sequence memoryconsumer差额深入。保placecode长度-vNn扩维/轴与维度未齐、HSR腕四侧/torso三patch专用memory、singlejoint pseudo-compliance/人工持续touch多joint演示、soft混合非可达/真实stability，以及全部传感同步/驻留/扫描费；未核硬件附录/像素/代码运行或真实复现，capacity/precision/seed成功率未披不补，不授省能或人机安全，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-07130` — Daily2025-12-10补Dec09，2+2+2=6，soleR113 exact-v1III–VI/式1–9/TI–VI标准充分复用，仅Laplace goal尺度→guidance/多速cache gap深入。保8192goal/μ,b坐标、旧b沿用/learnedgate非校准、Navtest134/10k非反应与Navhard77/5912含5462合成、8H20/b64、n3PDMS86.1-vn2043.2/指标反退与全费；未核驾驶附件/像素/实现或实机，不授真实安全/全planner1.6x，ND止；PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-07177` — Daily2025-12-10补Dec09，2+1+2=5，soleR123 exact-v1§3–5/6/7.5/T1–2标准充分复用，仅cheap gate→五log意图分歧/Probe消费者 gap深入。保五天106approach/174参与约150unique/76train30test、gaze前后2s/lookahead-vlive、112+17=129-v487约3.78倍非数量级、distanceonly main更高/Probe命中低与全部费；未核全prompt/附件/实机/源码复现，不授POMDP最优/已校准epistemic或安全等待，ND止；PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-12622` — Daily2025-12-17补Dec16，2+2+2=6；R136 exact-v1§3/E1–3/T1/§4/T4–5/B机器人必要标准，仅3D多粒度读域→plan/ground/waypoint顺序与缺标自产/有标CE消费gap深入。保NVILA-Lite2B/12候选/约10M库存-v100kepisode14天四RTX6000Ada/b8、SG3Dgoldplan/非可微argmax/真实3of10完整与23/32-12/16-11/16异分母、全费，不采语义信用/全自主物理安全；未运行机器人/代码复现，PRE/SAVE/selfread/solePOST依实际。

- `SF-2025-ARXIV-2512-13080` — Daily2025-12-17补Dec16，2+2+2=6；R8/139日证与R172 exact-v1§3.2–3.3/4.1–4.4/T1–8标准复用，仅MANO/pointmap尺度→空间QA/腕motiontoken→双encoder/robotflow另适配gap深入。保InternVL3.5-2B/冻结两encoder/8A800三stage、pretrain6/20h-vrobot5/40h不同人口、LIBERO96.8-v96.9/PutThreeObjsub52%-v48%而whole10%-v40%、全费，不采免robotdata/真几何/全任务优或安全；未核全视频/代码复现，PRE/SAVE/selfread/solePOST依实际。

- `SF-2025-ARXIV-2512-13250` — Daily2025-12-17补Dec16，2+1+2=5；R139/R174 exact-v1§3/4/T1–2/A1.4/A2标准，仅平面pose获取producer→新view/冻QA反馈与答案权限gap深入。保Qwen2.5VL7B/冻vision/SFT7ep-RL5ep/K16/1867tuple1320scene、Proc1512/HM208筛后render/targetview额外权限、83.72-v77.39/78.49非RL总弱与HMexist反退/全费，不采零标签/一轮最优/真实移动安全；未核全curation或实机复现，PRE/SAVE/selfread/POST依实际。

- `SF-2025-ARXIV-2512-07745` — Daily2025-12-10补Dec09，2+2+2=6，writer§222/soleR347 exact-v1标准充分复用，仅intraanchor候选/双轴noise与logpiadv+BC.1 consumer gap深入。保noncollisionmax0/collision−1、sampleσfloor.04-vlogpi≥.1实际surrogate非isotropic等law、NAVSIM非真实车、10epochRL+20selector/8L20/b512/2denoise非全wall、20candidateDiv30.3<42.3/top10非全部20最坏边界与全费；未核全附件/像素/源码复现，不授标准PPO等价/硬安全，ND止；PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-13636` — Daily2025-12-17补Dec16，2+2+2=6；R139/R187 exact-v1§3/4/T1–4/B/C/D1–2必要标准，仅Decision/Action分LoRA→固定IL轨迹consumer→只决策/value后训gap深入。保Qwen2-.5B/7纵6横/950-50clip/32A80080/24sim、speed未来3s-vpath20m、44/220训练评价重叠/adv-value/PPO未闭、更多rolloutDS73.69/SR45.12反退与全费，不补完整recipe/无遗忘/真实道路安全；未运行CARLA/源码复现，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-13380` — Daily2025-12-17补Dec16，2+1+2=5；R139/R197 exact-v1§3.1–5/4.1–6/T1–4/§5/A必要标准与插值安全/成功人口反侧复用，仅整示范单参数编辑→完整执行终局回报→privileged成功采样/RGBconsumer gap深入。保Shadow九/Inspire四style、零joint差/越界未闭、lift10cm稳20step/条件SAD-SA-SD非联合、77.04-v去afford/clip78.28-81.67与实机human32/45-VLM29/45反侧/全费；不采collisionfree/一步物理/任意功能或净省费，未核全部示范像素/机器人或代码复现，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-12842` — Daily2025-12-17补Dec16，2+2+2=6；R48/R267及§164 exact-v1 III/IV-A–E/E1–3/V-A–C/TI–II/VI必要标准，仅固定8role初始3Dheatmap-v当前geometry双流及language/point/c-only适配consumer gap深入。保zero-slot cosine未闭/初始不等动态affordance、Spot19state21action/三RGBD/2m1024/2410demo与九subtask非九独立longtask、十trial/十demo权限和基线混杂及全费；不补NLL/sampler/数值recipe，不采全旧能力/无适配费/安全，未核图像素/实现/实机复现，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-16302` — Daily2025-12-20补Dec19；exact-v1 §3–6/A3，2+2+2=6，R36标准必要复用，仅事件primitive/区域对应→动作迁移差额深入。保10SH×100demo/20LH一demo、sim25trial×5seed/real3×5、小位置扰动、rule优VLM/困难任务/连续交互限制与全费ND；不采22.8%relative、免标注/通用controller或真实安全，未核实现/复现。R44 same sole完整PRE后按原稿窄SAVE；writer磁盘完整自读与sole actualPOST以后到本日记录，不预记日级。

- `SF-2025-ARXIV-2512-16446` — Daily2025-12-20补Dec19；2+1+2=5，R42 exact-v1§3–5标准充分，仅terrain统计→reward与环境/sensor对照身份gap深入。保G1四模拟terrain、1000robot10s与2×500PPO×3000robot×3轮/约99min每terrain、gap速度/torso反退及全部fee；R43出版方同题FirstOnline Jul2 2026不等2025会议日公开。未核实机/复现，hardware/seed ND；PRE/SAVE/selfread/solePOST按实际。

- `SF-2025-ARXIV-2507-23682` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §3/4.1/主要消融/5与soleR19，2+2+2=6；仅visual+proprio FDM/两flow actor consumer gap深入，保mask50%/无标签省proprio/Drawer反退与全费，不采新本体或真机安全，未核全主表/实现复现。PRE/SAVE/自读/POST依实际。

- `SF-2025-ARXIV-2507-23675` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §3.2/3.3必要/4/5必要，2+1+2=5；仅Qweighted flow训练NFE-v部署NFE gap深入，保理想flow/独立性/收缩、MeanFlow反侧/最佳均值选点与全费，不采未平方criticloss recipe/通用最优，未核实现复现。PRE/SAVE/自读/POST依实际。

- `SF-2025-ARXIV-2507-23391` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §IV–VI及sole必要，2+2+2=6；仅视觉偏好直接CPL-v显式RM差额深入。保三帧/teacher不等真reward、8checkpoint×200episode与taskbest/dropout选择、查询费非GPU训练时，未核实现复现。PRE/SAVE/自读/POST依实际。

- `SF-2025-ARXIV-2507-23698` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §3–5必要与sole必要，2+2+2=6；仅跨view goal/mask消费-v特权造task/IL→RL差额深入，保voxel训练only/动作head权限、长程碰撞与有限真机/全费，未核代码或复现。PRE/SAVE/自读/POST依实际。

- `SF-2025-ARXIV-2507-23042-23064` — Fermat，Daily2025-08-02窗Aug01；NovaDrive/XYZ-Drive exact-v1 §3/4必要与soleR21同家族，2+1+2=5；仅goal-query上游空间读取差额深入。保逐帧非memory、LiDAR/1s-v-noLiDAR/2s及84%/.66-v95%/.80不拼、radius/shape与训练阶段未闭/全费，未核实现复现。PRE/SAVE/自读/POST依实际。

- `SF-2025-ARXIV-2508-00697` — Daily2025-08-05，LightDP exact-v1 §4.2–4.4/5.1–5.5/T1–5/6；6分标准必要，仅恢复后选层与少步蒸馏双轴gap深入。保iPhone13/CoreML与denoiser分母、CALVIN长链反退、完整teacher/恢复/部署费用，不采93倍整机或VLA通用等价；未核实现/实机复现，实际PRE/SAVE/POST见本日REVIEW。

- SF-2025-ARXIV-2508-01361 — Maxwell，Daily2025-08-06补Aug05；exact-v1 Method/Implementation/Eval必要，2+1+2=5，仅human haptic output-vrobot tactile observation gap深入。保7D三速度+三力+振动、50demo/110frame/450组合、OpenVLA7Br32/A1004000/b16、INT8/4090/API4–5Hz非飞控、参与者/ANOVA冲突与全fee；未核代码复现，不授飞行/人因普遍安全，PRE/SAVE/POST依实际。

- SF-2025-ARXIV-2508-02062 — Maxwell，Daily2025-08-06补Aug05；exact-v1§3–4必要，2+2+2=6，仅先priming上下文consumer→目标buffer检索/动作token混合gap深入。保400priming3epoch2A100、20teleop另采/四近邻、十rollout八task/旧task三、DINO+FAST、1ms非pipeline/1.33×视频非wall与全费；未核代码复现，不授零总训练/安全，PRE/SAVE/POST依实际。

- `SF-2026-ARXIV-2611-17394` — Daily2026-11-17窗Nov16，exact-v1 §3–5/AppC-D，6标准必要，仅成功程序轨迹→base可学性处理的三条件接口差额深入；保累加/step与数据量混杂、scorer-v-train horizon/阈值未披露、物理replay与全费。未核代码或复现；PRE/SAVE/selfread/actualPOST依本日REVIEW真实后到。

- `SF-2026-ARXIV-2611-17658` — Daily2026-11-17窗Nov16，exactv1§3–7必要、2+2+2=6/same soleR57；仅示教proprioanchor-v自主闭环的局部sensitivity判据差额深入。保Gaussian/linear/data域、V从policy校准、bias原错/κ及8full7mixed/MLP-vdiff未测反侧、α与noise混杂和全部费；不授全Bayes/普遍noise禁令、真机或安全，未核注册artifact/代码/复现，PRE/SAVE/fullselfread/actualPOST仅后到实际层。
- `SF-2026-ARXIV-2611-17730` — Daily2026-11-17窗Nov16，exactv1§2–4/6+A2/D1–2必要，2+2+2=6/same soleR71；仅preddepth固化地图→frontier假耗尽与knownfree重观察修图差额深入，经典occupancy为原理复用。保条件frame/真实障碍损失、GTpose/尺度、静态支持、实机小样本与全费，不授完备/物理安全；未核像素/实现复现，PRE/SAVE/fullselfread/actualPOST仅后到实际层。
- `SF-2026-ARXIV-2611-17751` — Daily2026-11-17窗Nov16，exactv1§3–6/D1–3必要，2+2+2=6；仅singleview marginal-vjointcoupling的增强验收轴差额深入。保selectedtask/平均非等价、冲突与多样性/配置机器与历史记录混杂、未做反证与全费，不授生成器净速、VLA/真机或物理安全；未核图像素/代码/复现。PRE/SAVE/fullselfread/same soleactualPOST仅后到实际层。

- `SF-2026-ARXIV-2611-18176` — Daily2026-11-17；ESI exact-v1§3–6/B2–4/B6–8/C必要，2+2+2=6。仅controllerhandoff/语言条件/validprefix三边界训练接口差额深入；保LLMannotation代理、最终失败局部保留与outcome采样权不同、fixedprompt/skill实际训练、197/taskmean/rollback版本及timeout/transferselection/orderreplacement与全费。不授自主飞轮因果、真机/安全或低总费；未核代码/视频/复现，PRE/SAVE/selfread/同solePOST仅后到真实记录，不预I。
- `SF-2025-ARXIV-2512-16724` — Daily2025-12-20补Dec19；2+2+2=6，§33/R61 exact-v1§3/4与必要ablation/real复用，仅task级MLLM一次view→orthographic RGB/depth→coarse/fine action时钟gap深入。保RLBench17×100demo/四128²view/224²render/8V10016G/25trial×5、83.6≈3DDA83.5与shape/peg反退、动态requery额外费、FR3两D435i/八task×10trial和全费；precision完整预算ND，RA-L后出版非早稿证明，不采新观察/全部更快/实体安全，未运行，PRE/SAVE/selfread/solePOST按实际。
- SF-2025-ARXIV-2512-13660（Experimental）：[exact-v1](https://arxiv.org/html/2512.13660v1) §3.1–3.3、§4.3/4.5–4.6/T4–5/7–8、C.1–C.4、D.1/D.6–D.8与F必要，R409标准复用；仅量尺监督/有尺度trace到预测路点与真实点云抓放的消费分责。保RGB 31→33→39与RGB+ID45不同权限、坐标/reward印式未闭、100例容许重叠非物理安全、1.5Hz非controller频率、局部任务反退和全部训练/几何/执行费；未核全例、代码、像素或实机复现。
- `SF-2025-ARXIV-2512-16824` — Daily2025-12-20补Dec19；2+1+3=6，R90 exact-v1§3–4/5.1；只共享驻留、快慢 latent 与重复模拟费用，保1.5M/单RTX3080/受限振子、差分望远镜和 J0=0 判据未闭、无等算量与 CI；不取其他应用，不采稳定性、净速度或现场执行。
- `SF-2025-ARXIV-2512-16793` — Daily2025-12-20补Dec19；2+2+2=6，R89 精确 v1 §3.1/4/5/限制，仅 egocentric 七类标签及可见性审查、下游面对不同层重新适配。保近3M与等量 FineVision/过滤 Ego4D 不等无预训重叠、forecast SAT反侧与 WidowX 四任务五轮、8H100约22h 动作训练费用；不采后版数、实机安全或效应唯一归因。
- `SF-2025-ARXIV-2512-16811` — Daily2025-12-20补Dec19；2+2+2=6，R89 exact-v1§3.2–4/5；仅训练期轨迹定位局部 Gaussian/深度监督与线上消费分工。保 8 H20/b32/40k、RoboCasa/LIBERO 各自分母、表4局部和全局质量／训练开销及动作切片反侧、实机三类各20试；不采无几何在线输入、真实净速或安全。
- `SF-2025-ARXIV-2512-16881` — Daily2025-12-20补Dec19；2+2+2=6，§67 exact-v1 §4–6，只成对场景下渲染/几何、跨场景混训与评价身份分账。保15场景约350 demo、四 DROID policy、六场景50模拟/每策略场景20真试、1k步适配、最弱相关.81的声明范围、两侧权重不齐/过训反侧，以及全费；不采绝对等价、软体或物理安全。
- `SF-2025-ARXIV-2512-16909` — Daily2025-12-20补Dec19；2+2+2=6，R102 exact-v1 §4–6/表2–3/A1.2。仅任务空间/功能边和动作类型提案、新观测修订与控制分责；保294场景/1315测试、8×A100、Tier2基线无增，+11.4是百分点，问答含额外调用与全费；不采真实控制、动作因果或安全。
- `SF-2025-ARXIV-2512-15996` — Daily2025-12-20补Dec19；2+1+2=5，§69 exact-v1 §II-B/V/VI-C只证书与实验资格。保初态/已知通道/连续过程/概率最终有界、单轨缺同任务基线、离散网与实际费用未齐；不采控制参数、应用、现场复现或物理安全。
- `SF-2025-ARXIV-2512-16911` — Daily2025-12-20补Dec19；2+1+3=6，R120 v1 §3–6/A-D.1；只同状态动作概率下界与访问/真效用分责，保近似后验、Can与Lift反侧、不同选择预算及全费，不采实际控制或效果保证。
- `SF-2025-ARXIV-2512-16842` — Daily2025-12-20补Dec19；2+1+2=5，R125 v1 §3.3/4.3 T2/§5，只同步和跨模态匹配；5→20帧、加pose另人口、轻编码多变量、非真实触压与全费。
- `SF-2025-ARXIV-2512-16907` — Daily2025-12-20补Dec19；2+1+2=5，R127 v1 §4/5 T1–3 H，限真值/自产输入与 oracle best-of；保K=1/5/10和粗腕状态、单支速度、全费，无实机。
- `SF-2025-ARXIV-2512-16861` — Daily2025-12-20补Dec19；2+1+2=5，R127 v1 §5–6 T1–4；限两段状态合格与连接训练/停止分验，保10/500对200/50非同监督、learned反退与全费，不采实操。
