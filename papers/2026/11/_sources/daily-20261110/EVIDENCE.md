# 本日必要证据与Books判断

作者`nov10_daily_author`；无实现复现或生产验收。原件优先精确HTML，明确标PDF的按实际必要页读取；本地已存原件为`body-<ID>v1.html/.pdf`、`abs-<ID>v1.html`，root原件实读的精确范围见本日REVIEW，不冒全部原件均已存本地。日期用本日官方Monday9Nov公开列表，v1提交不是公开日；轻量撤改检查随实际身份/必要层复用，具名重要修订/撤回另列，未做项不默认无标记。

当前收尾：214唯一家族均达到本次必要审阅要求＝188普通必要/20低关闭或窄接口/6重要修订；21项真实整合/16个owner actualPOST全通过，8具体已有覆盖/184仅报告/1中心争议（08502）。普通Source/必要审阅/Books写入及待POST均0，root R38唯一DAY已通过；报告完成态2026-11-10T12:24:55+08:00实际保存，最终保存核验以root REVIEW末节为准。三外部目录及中心争议仍隔离，不授正面证据或无遗漏。原有效Methods/来源/POST不重做，历史保持暂停，不续其他日期；PDF文本备用`PYTHONPATH=/private/tmp/nov10-pdf.ycJDCs`（pypdf7，隔离tmp）。

## 第二十组：复用root R36的八项必要证据及作者最终处置

下列必要原件范围由root实际读，作者复用其精确证据/反侧、不重复Methods；本组仅作者最终Books判断。root R36是原件必要读，不是作者亲读或实验复现。

### [2611.09614v1 KEAP](https://arxiv.org/pdf/2611.09614v1)

root实际官方PDF pp3–9。独立mask+精确forwardcheckpoint下separableatom给无偏Jacobian，TopK有偏、OptBernoulli仅单block variance optimum非loss保证；token选择仍保全KV，不能把选择省算等同完整cache减少。FineWeb 134/488M seq2048/batch512、4H100或A100 BF16及LR sweep，compute-matched小结构不是只改checkpoint；token质量与batch18/26%wallclock来自不同方案，953M质量仍退。**仅报告**：受限随机Jacobian/选择配方及局部取舍，不把局部无偏/方差最优升训练质量、全模型优或通用wallclock保证；exactrematerialization继续有用。

### [2611.09758v1 DISCO](https://arxiv.org/html/2611.09758v1)

root实际§3/5.1/5.2/6。单empirical平滑p0的score、highnoiseproposal与posterioridentity分开；有限MCMC与学得neuralfield不自动取得可积性或真实分布一致。Maskedaux/highdimcapacity/近似posterior都有费用。CIFAR jointFID回退、FFHQ局部maskedbaseline更优、60roundresampling仍漂，重建好不等distributionconsistency。**仅报告**：受限单field/后验采样新recipe，不将理想identity直接签实际Heun分布/任意条件联合一致，未由局部质量建立新的全域生成法则。

### [2611.09759v1 Chain-of-Thought Hierarchy](https://arxiv.org/html/2611.09759v1)

root实际§2–4及§3.3主命题。r≥n、timeconstructible/nondecreasing/unbounded且log平滑，在logprecision/saturatedattention形式模型中，CoT(r)严格包含于CoT(r^(1+ε))；padding改变架构构造，非给现模型prompt加空白。Polylog/sublinear区间仍未闭，expressivity不保可训练性、泛化、现实准确率或tokenbudget最优。**仅报告**：形式受限模型的严格分离结论，补充哪些“更多步”命题确有证明；不把存在性construct变成现LLM训练/推理设计保证或经验scalinglaw。

### [2611.09828v1 Monitor Training against Reward Hacking](https://arxiv.org/html/2611.09828v1)

root实际§2/3方法与§4–6/8。Qwen4B、三显式loopholes、十dataorderseeds；probeOOD而judge阈值来自indomainval，不是全域未知攻击校准。Monitor压力过强可degenerate，random groundtruthflip为理想对照；representationselection不压全部semantic hacks，curriculum和组合收益异质。**仅报告**：受限监控训练recipe与压力/quality反侧，不由这一诊断授权部署防hacking或零能力损失，不把常规heldout/monitor原则强计新系统边界。

### [2611.09113v1 Authdrift](https://arxiv.org/html/2611.09113v1)

root实际§3–5/7。Skill集合特意经probe选能触发drift，非自然任务随机人口；actionmatching可漏替代路径，judge先去driftactions再算task，CSR实测joint而非两个边际率相乘。少humanchecks不等全gold、存在cleanpath不代表每model能达；planner/executor分离可丢task能力，单session测量非真实authorization资格。**仅报告**：选定skill/session下“完成目标同时守授权”的新测量与架构反侧，不外推真实违规率/法律合规或把解耦组件当完整防线；不提供现实授权判断。

### [2611.09607v1 ReplayAudit](https://arxiv.org/html/2611.09607v1)

root实际§3.3–3.5、4.2/4.3、5.2–5.4/5.7/6。固定commit记录与真实执行分责；postseal directhit、interval覆盖和rejection三种事件不混。Bitexactreplay需matchedHW/SW及完整optimizer/RNG，smallintegerchecker另域；localchallenge未publicbeacon/attestedseal。7B单run随机audit只norm异常，skip为固定targetdiag；1.5B成本按已知attacklabel离线调budget，LR省而skip零capture更贵，不是在线90%任意作弊检测。7–14Breplayprobe不等大训练全矩阵，不证明全history/样本membership/privacy/总算力。**仅报告**：受限审计protocol、成本与具体反证，保commit/抽样/执行证据差别，不将重放资格升开放训练provenance或现成安全保证。

### [2611.09701v1 Adaptation Regret](https://arxiv.org/html/2611.09701v1)

root实际§2–6/8。固定candidatefamily、own-history diagonalcomparator和signedstateeffect分账；restriction非负不等stateimpact非负。Full diagonal须独立counterfactualevaluator，sparseprobe整个evaluator须独立deploymentrandomness；minibatch仍有causalreaction，cache遗忘不证整系统bounded influence。Joint/coordinate分离只指定sampler，更多sweep可改；Spider预计算SQLloss非在线大模型训练，SParC清history同时改目标loss/comparator。**仅报告**：受限adaptiveeval/比较对象理论与有限SQL验证，不把EW既有界当prompt发现保证，也不由fewswitch式样批准普遍改进或已控制全部状态反馈。

### [2611.08946v1 FlexRSI](https://arxiv.org/html/2611.08946v1)

root实际§3/4.1/4.3–4.5/5.4。Weights固定，solution与improverharness分开，valgate delta本身可由improver改，不是固定统计校正。150/177为val改善非heldout85%；七paired里frozen常更少轮，不能纯归允许edit。Transfer仅2/4有效，49.7Mtokensmedian与训练/price条件不齐；一次test与valmonotonic不证testmonotonic。**仅报告**：受限harness可变搜索recipe、迁移失败与全部费用，未形成通用递归自改进保证，不把无weight训练或局部val上升当独立验收通过；保原harness和独立heldout。

## 第十九组：动作消费、局部反证与表示训练

### [2611.08698v1 VICTR](https://arxiv.org/html/2611.08698v1)

标准必要III–V完成。IC-VFE给task-relative progress不是expectedreturn，训练teacher可看finalgoalframe、deploy只读预供reference+当前；按progress近邻选单demochunk，独立IC-VLA训练时oracleprogress而部署estimatedprogress。十demo/任务、reference取最短是启发式，FAST只20/30低频DCTbins，非原示教无损。28task1180episode、单房间16evaltask每10rollout，八OOD仍新task各需demo并非无示教零样本；samebase40k+10ksteps，RICl插值移植.5%失败须分开nointerpolationbaseline。OOD success6.2→23.8但仍低，vision+value21.2反退；manualmilestone/smoothstep2.5s参考只有限progressagreement，相关非概率校准。无完整retrieval+VFE延迟/控制deadline证据，30Hz采集不能替推理频率。**仅报告**：stage-aligned retrieval的有限新验证/recipe，不把progress相近等于空间动作可直接复用，也不由单环境检索提升建立通用context最优策略。

### [2611.08827v1 ActPrune](https://arxiv.org/html/2611.08827v1)

标准必要IV–VI完成。此前action在static外视图提轨迹邻域+首帧semanticanchors；wrist RGBD按手眼/动作重投影比较patch变化，冗余项merge成coarsegrid再encoder；encoderattention留部分后筛，非全丢或只LLM后剪。预测/执行轨迹不等真实camera pose、anchors不更新可陈旧；需calibration/depth，不采用印刷pose相加为通用SE3算法。LIBERO40task每50episodes，OpenVLA-OFT25%token1.61x/96.1对96.5；π.5 FLOPs−38%仅1.03x，actionexpert不随visioncount减。VLABench50%token42→26.3且弱于VLA-Pruner29.4，25%13.7；四真机各10trial50%token60→50%，12.5%只15%，不能照录negligibleloss。RTXPRO4500真机推理、整模型含pruningoverhead，但无taildeadline/safety。**仅报告**：view-specific几何预筛与质量/费用反侧，未将“投影区域”升为充分任务证据或跨模型统一省时；这是受限策略而非通用视觉不变量。

### [2611.08895v1 Goal Representation and Editing in VLA](https://arxiv.org/html/2611.08895v1)

标准必要§3–5/A完成。OpenVLA-7B单LIBEROGoal十benign整任务禁令；352nominal/120negation/285redirect，nominaltrained无negation。Goalprobe标最终执行goal并spec-aware比较allowedset；nominalexchangeable compliant的H60 splitconformal falsealarm资格不延伸redirect/negation。Negation95/120仍做forbidden、余25stall；goalprobe连25stall全alarm，不能称可靠安全gate。Redirect10window内结束六项排除，wronggoal23→17，in-sample pair/timeprior AUROC.96、withinpairprobe.88优entropy但对externalvisiontext差CI含零。Layer8instructionpatch12/18 vslateprefill0/18，late全decodedstream15/18是相同prefix donorpatch，不等普遍固定vector steering；0/18仍CI允许约18%。**仅报告**：单模型/单scene指令禁令与局部editing/monitor反证，不将benign代理行为称真实危险率，不把内部probe可读性升可干预性/胜外部monitor或安全部署建议。

### [2611.08917v1 PRISM](https://arxiv.org/html/2611.08917v1)

标准必要§3–5/B完成。Atomic actionexpertLoRAr32冻结、每skill加r10residual，router按embeddingprefix每chunksoftmix，attention完整ΔW输出加权、FFN完整非线性branch后mix，不混LoRA因子交叉项。Visual/sharedlanguageLoRA等仍训+atomicreplay，所以冻结primitive参数不保行为；atomic测试用给定onehot，composite用learnedrouter。N6/N11 geometry是独立参数bank，不等大bank闭环终身学习；withinPP T3pilot/.56compositeenergy不能证明task语义唯一subspace。Actualpolicy三primitives/四composite、28atomic×20/四×100；replaybaseline49.82atomic/10.25comp vs56.43/20，只有限matchedmixture。Real两primitive一composite各20trial且近同初态，55%对45%不是全机器人lifelong保证。Oracle用taskidentity/gripperevent/offset，非无监督phase，label/capacity/compute成本未完全齐。**仅报告**：有限bank/residual/router recipe，保参数与行为retention分开，不把已借用adapter隔离原则抬成普遍抗遗忘定理或全域组合能力。

### [2611.09124v1 A²-MEAS](https://arxiv.org/html/2611.09124v1)

标准必要§1–2、§3.1–3.3、§5.1、§6.3、§7.3完成；不遍历其他基础训练/infra/附件。Correctioncode=指令/verifiedspatial/实际executedhistory/当前freshbaseproposal，经trainedencoder一次编码，逐flowstep读actionhiddenstate产position-dependent residual；frozenbase不等整个接口免训练。Offline mining是demo状态上未执行proposal与expert偏离，不是真失败rollout；2%/39h为cap非确认全量。部署全参数固定、code变，提议与真实执行记录分开；3retry/2view/60s不reset是boundedrecovery配置，不签物理可行。六framehistory差分非标定velocity，futurelatent训练见未来、deploy预测，进度非真实完成。12task两disjoint120cohort同base条件消融支持recipe，language+grounding联合移除非纯语言因果；adapter全体SR52.5%，与IKtriggeredcohorts不齐，localrecovery54.93对52.05不等finalcompletion更高（43.66对45.21）。暂停诊断不适紧急事件、data失败态gap/独立trainingrepeat未闭。**仅报告**：具体trained correction接口和回归边界，不把agent分组/schema/budget通用术语当新执行原理，不采额外未读全系统榜单或生产实时/安全承诺。

### [2611.09130v1 Planner-Verified Grasp Counterfactual Audit](https://arxiv.org/html/2611.09130v1)

标准必要§3–5完成。固定grasp插corridorbox、planner重label且确保点存活，offcorridor负控；1065pair/three trainedseeds，天然AUROC近1与同poseCF近chance是不同任务，不可用池化分数认证碰撞敏感性。Released共享benchmark与四reimplementation/relabeled必须分组，原生GRN bbox敏感、SCN .821shapeswap但12.5cmvoxel边界不敏感，不能写八model一律不见障碍。GraspFC-NNet maxpool obstacle实际提高31.5/256channel，feature移动不证沿可读正确方向；PointNetcriticalset定理不是hull内点永不能改变表示。Planner0/480labelseedflip仅该子集不证无噪声，四planner/两arm支持有限control非真实接触真值。CF从零重训.991仍placementbound；clearancesupervision原naturaldata .983也offfamily退，不采用“任何naturaldata绝不能学”或“已修通用collision”的过强结论。**仅报告**：受限predictor/input-resolution具体反证与诊断；不将simulationoracle当实机保证，也不以小clearancetoken模型替现有可信planner/controller。

### [2611.09293v1 MDF++](https://arxiv.org/html/2611.09293v1)

标准必要§4–5/7完成。Five time-modality noise模式等采样比纯random偏向policy/world/forward/inversequeries；每observationencoder只收其他streamloss，自身denoise loss对该encoderstopgrad（backbone仍学），高noise另detach。借REPA-E思路不是发现所有selfdenoise必collapse；选择规则亦可能损diffusibility。五sim各150trial，MDFadapted/ selectiveE2E Forgepadding不同且per-task挑seed/mode maxima，λself中间值同样挑max，不当严格同protocol平均因果曲线。MDF++86.9avg非各task胜；ObjectSearch policy-only86.6反优85.3，frozenViT probe高rank非actionreadout充分。真机两threadtask各20、GelSight单右指，80/40%只本体/该接触范围；stagepoints不是SR，示教tracking correction4→1.2mm另干预也计费。**仅报告**：多任务/选择梯度的一种受限训练recipe及collapse诊断，不把有效rank/线性probe升因果grounding、全部collapse已防或真实操作安全。

### [2611.09340v1 Horizon-Coupled Obstacle Guidance](https://arxiv.org/html/2611.09340v1)

标准必要III–VI完成。Relativeworkspace增量累加后，后态obstacleresponse须经下三角Jacobian回每此前增量，即suffixsum；有限segment十内点补离散点漏检。实现用center-outward heuristic替SDF真实梯度，非原cost精确descent/soundconstraint；只xyposition，不改rotation/gripper也不涵盖wholearm/object真实轨迹。Franka/3050Ti推理4.10→2.16Hz，实际1Hz执行H16/exec8，障碍manualmeasured/static、每scenarioλ经验挑。四task每50demo，absolute/relative两policy独立训练，2×2guidance/obstaclemodel仍不能完全隔离表示与policy；单scenario20trials，105/140success不保证全collisionfree。**仅报告**：具体action坐标导致guidance传播改变的有限机制/控制，未把基本chainrule当新增普遍优化理论，也不由同任务几何prior外推开放场景安全或实时deadline。

### [2611.09672v1 ODEAction](https://arxiv.org/html/2611.09672v1)

标准必要§2–3/5及A/B/G完成。Actionhead给currentaction/time/condition→transitionvector，物理每controlstep一次Euler，从当前action续、更新observationcondition；不同于noise→整chunk的flowtime。Demo线性插值tangent+固定neighborhoodσ.1/纠偏gain5直接监督，无积分反传。G承认与StreamingFlowPolicy同correctivefield，新增是时间uniformneighborhood与VLA适配/对照，不能照录全新field或chunk-free首创。Matchedbackbone/data/control/observationtimes，但未披露完整deadline/频率数值不补造；H100实机四task每20、成功65→80只受限样本。Smoothness全来自各自成功episode的**command**，不是相同cohort真实轨迹/force安全；十unitBDR相关.939非因果。RTC/Legato可更平滑而SR退，uniform对shrinking78.6→84.4和fixedconditionofflineerror.92仅有限trained对照，不证明任意condition切换的全局stability。**仅报告**：时间监督分布/递归control recipe与有限反侧，不把ODE连续表达式、局部correctivefield或低commandjerk升执行无跳变、全局稳定/安全/净实时保证。

## 第十八组：持久几何、生成消费与执行约束

## 第十八组：持久几何、生成消费与执行约束

### [2611.09661v1 Video2Asset](https://arxiv.org/html/2611.09661v1)

标准必要§3–5完成。Calibrated multi-view与camera poses→occupancy；历史instance mask按pose/velocity对齐只guide同query当前特征，AEA为当前observation按asset独立读取多条identity/geometry/appearance，再分Birth/Inherit和candidate ranking、greedy一对一。未匹配asset保旧状态，velocity外推只associationcontext；每独立sequence清空，不等持久跨场景真值。按class取librarymesh，pose/scale/motion决定place，不恢复instance真实shape或任意articulation。CarlaOcc/nuScenes/Waymo×三base，A800；固定HCG观察下AEA比simplememory IDF1+1.28，小差额不升统一law；parameter-matched local/sharedcontrols支持instance-specific历史分配，shared反退。AF是曾匹配GT的额外记录，不包含全部漏检；AP为framewisebox，不是mesh几何质量。nuScenes额外16.41–18.81ms只指定framepath，未给tailSLO/历史内存上界。**仅报告**：scene instance-observation关联的一种具体新recipe，未将track-ID继承/类mesh编辑升成action-conditioned transition或完整世界身份保证。

### [2611.09692v1 PoseRieFlow](https://arxiv.org/html/2611.09692v1)

标准必要§3–5完成。SO(3)^52 geodesic path、bodyframe tangent3D target及LieEuler更新保证理想旋转表示，不是关节统计独立；网络仍读6D编码，八anatomicalparts与全texttoken crossattention。Euclidean对照同架构/训练/NFE，但path/prior/output维数/target联合改变，不能全归某一个数值步骤。PoseScript19990test、十sample seeds不是十trainingseeds；几乎固定的GT hands使极小handerror主要奖励canonical plausibility，非精细手语/灵巧控制能力。NFE≥5 kinematic优，NFE1/2反退；Euclidean FID/retrieval更好，body P2T全近chance。Parttoken减少52→8但jointtoken反优FID/retrieval；4B pooled不赢250M alltoken不证小encoder一般足够。MotionX++数据加入部分指标退，输入是详细bodypartrelative captions；不含contact/shape/face。**仅报告**：受限旋转生成的geometry/quality-axis取舍，不把onmanifold等于物理可行、也不把既有Riemannian原则/part组合强计新增通用能力。

### [2611.09795v1 AR-Edit](https://arxiv.org/html/2611.09795v1)

标准必要§3–5/G完成。Wan-derived DMD高noise下Q/K相对clean更稳定而V偏离是相似度观察，不是routing精确不变；单clean forward提每chunk部分层V，随机noise目标promptdenoise，前S全V注入、之后softmask仅未编辑区anchor。写rollingKV的仍native targetK/V，注入仅当前attention消费，不把sourceV永久污染未来cache。120Pexels十类、单H100、统一各backboneeditsteps但NFE不同，bidirectionalNFE还排CFG开销。RewardForcing6NFE/10.5FPS/1.22s，SDEdit11.2FPS更快但source adherence差，不能无条件全面胜；33video/20participantforcedchoice只该cohort。S=3可压没edit，超参无统一适用值；clean-pass理论非所有MM-DiT，其中text/image混合可appearanceleak。**仅报告**：有限distilledvideoeditor的source/target消费分工与反侧，未证明架构无关QKV角色定理或任意inversion都多余，不用一个cache术语重复通用KV owner。

### [2611.09816v1 BEV3SR](https://arxiv.org/html/2611.09816v1)

标准必要§3–5完成。RGBD+intrinsics/poses提升实例进worldcoordinates，BEVindex指向persistent record及sourceRGB，不是topdownimage本身；formalizer先定referenceframe/objective/constraints/evidence类型，geometry路径枚举anchor/heading并执行已定义算子，否则取object/contextviews供VLM。Deterministic算子不使估计geometry/绑定为真。三个8Bbackbone同16frame，但RGB-onlybaseline输入信息不同；单A6000未给完整build/query成本或实时SLO。VSI只六静态类，排routeplanning/appearanceorder；objectsize69.9→52.5反退。RGB估计variant深度AbsRel20.6%/ATE.34m、SQA EM56.5低于sensor61.3，仍须depth/cameraestimation不叫无几何。1120geometry题内547pose好两项、262两项差，EM76.97对51.15只关联诊断；未给人工formalizer标注协议不能把98.4字段分升全部可信。**仅报告**：有限metricmemory/explicitreasoner recipe，不把几何计算确定性当现实真值或已解决通用spatialplanning。

### [2611.09894v1 Video-Coder](https://arxiv.org/html/2611.09894v1)

标准必要§3–5及B reward核心完成。Code→grayclaydraft→frozen generator，训练agent而非jointvideo模型；harness static/run/render feedback，final独立clean-directoryrerun只支持该code/环境可执行，不保证physics/prompt实现。Prompt过滤先排细纹理/表情，不是通用text2video；reference也是MiniMax合成。正文§3写6kSFT/2kRL，§4/5写10k/4k，精确规模有冲突，不自选大数。GRPO group8、100turn/120K，unfinishedrolloutmask，8H100agent+16H100rollout/约3天非低成本小agent独立推理。Reward execution系数exp(−step/T)到末仍e^-1，非变零；videojudge只对象/布局/运动/相机，不是法则证明。PhyGen .61→.67、消融SFT.63/fixedreward.65有限，Omni .48→.51是.03绝对而非正文16.28points；无repeat/CI或全链成本。**仅报告**：程序化motion先验和执行/视觉reward配方；不采用宣传百分比、无损控制/可复现全集或物理安全保证，不把标准rerun与GRPO组合另造通用owner。

### [2611.08996v1 UniMore](https://arxiv.org/html/2611.08996v1)

标准必要§3–5完成。Phrase/crop alignment用DINO+CLIP固定筛选，2460pairs nativeflow/AR目标；understanding4000pair全image正captionCE+detaildeletion/corruption ranking。删除caption可仍真，rank旨在reference completeness不等truthdetector。两route同init独立LoRAr16，参数差分α1/β.02静态合，不授相互不干扰保证；BAGEL还训bridge/time/connector，packedbatch仅有完整positive+negative组才计loss。预算配平target对照支持局部scope选择，不证明所有联合训练不可用。DOCCI500/22620自动核fact coverage不是显式问属性recognition；Unison ME很大增益混合unparseable234→25/264的format修正，IC/UGG反退；largerβ明显generation回退。跨architecture原resolution/precision不同，仅各自内比较；.595/.356GPUh排load/造target/eval/search，非全成本。**仅报告**：有限targetconstruction/staticmerge recipe及realization≠recognition反侧，不把taskvector相加升通用协同优化/无遗忘机制。

### [2611.09769v1 AnimWeb-Bench](https://arxiv.org/html/2611.09769v1)

标准必要§3.1–3.3、§4.1–4.5及D相关性完成；HTML部分父section跨到bibliography，按子section定点恢复缺段，不冒全附件读完。124自动load动画页、Awwwards候选452不等全452评价；2–15s/1920×1080/30fps，只时间驱动DOM CSS/JS、非交互完整网站。稳定keyframe→有序匹配→UI detector轨迹，静态与动态分开；二者量纲不同，不能直接以动态数值较低签性能gap。14models部分video/部分2fps，nativeproviderdefaults不齐。Agents medium sandbox无网，FI/RF由本benchmarktrace后提出是diagnostic非独立泛化验证；RF额外录屏/迭代也非同调用预算。50页×8model对固定baseline、五人多数，共400pair，metric差分与偏好ρ.667–.737不是所有动画/人群效度；速度依detector/OCR与匹配。**仅报告**：具体时序评价盲区和受限取证干预，既不把静态相似当motion正确，也不把FI/RF数值升统一agent架构优胜/通用成本规则。

### [2611.08654v1 CS-Pi](https://arxiv.org/html/2611.08654v1)

标准必要§3–4/Limitations完成；拟长期差额仅窄加深F/J/P。原clean proposal投影不是直接执行，而按residualδ设n=k/(k+δ)，给投影anchor重加noise、partialredenose，重复至容差或cap；hardprojection与softprox可按优先序组合。F精确Bayeswindow只在exactposterior rednoise，条件中心还含σε，不等确定ODEpushforward；不证多轮stationarity/收敛/原conditionaltruncation。终末projection只有nonempty C+exact P才certify C，非loop本身保证。Shelf150tasks81.3%SafeSR仍3.3%collision；20实机trial55%，不同预算的NFE不可跨bench混合，logL也非safety。

硬件C由单次静态RGBD/标定估计、局部sphere/box；91/1879chunk末投影触发，median残余penetration9.7mm/p9540.3mm，非exactprojection certificate。即便zero plannedcost，controllerlag仍可真实contact；convergedpolicychunk commandedvelocity也有越限，C不含velocity/acceleration。Book实际Ch26:2419–2437已解释独立controller、CBF参数与backup，却未承载“投影只作下一次采样anchor/残差控renoise”的采样接口差额。Books **整合** `MULTIMODAL-EMBODIED-VLA` Ch26 L2440–2442，CBF/rejoin后、backup前两段已按纠正实际保存，root R37 actualPOST通过；只加深这个采样接口差额，不按title采用安全保证。

## CS-Pi窄采用完整PRE（按纠正实际保存且root R37 actualPOST通过）

已保存Ch26 L2440–2442，两自然段4新增行/0删除，首段按root纠正为拒绝不直接改写动作；完整两肩自读、限定diffcheck通过，root实际POST已通过，窄位释放。

Owner `MULTIMODAL-EMBODIED-VLA` Ch26；实际读L2386–2448两肩，前接Route-Guided CBF-QP完整两段（SF2611-01713），后接`Backup也可以先学习，而不只使用固定解析回退`。这与已提HiMEM Ch26不同位置，无其他writer。只提以下两自然段：

约束也可以先改变候选的重采样起点，而不立即把投影后的轨迹交给机器人。拒绝不合约束的policy样本不直接改写动作，却在可行样本稀少时浪费计算；直接投影便宜，却可能把动作移到policy几乎不支持的区域。对flow action policy，一条替代分支把干净proposal投到声明的可行集，只将投影点作为anchor：按原proposal到anchor的残差决定重加噪程度，再从这个中间noise level运行policy，残差大就保留较大模式探索、残差小则局部修正；重复至容差或预算上限。Soft preference可先用proximal operator产生anchor，再由hard projection规定优先约束，但这是新的采样过程，不是原policy条件分布的无损读取。<!-- source-family:SF-2026-ARXIV-2611-08654 -->

[受限采样分析](https://arxiv.org/html/2611.08654v1#A6)的Gaussian-window解释依赖exact posterior re-denoising，确定性ODE积分不自动满足它，也没有多轮收敛保证；最终硬投影的资格仍来自非空可行集与真正精确的投影，而非循环曾降低残差。实机使用近似投影、估计障碍和离散controller时，末投影仍可能留下penetration，计划轨迹满足几何条件也不保证实际跟踪无接触；chunk可行更不等有安全续路。应保留独立的约束求解、执行监视与可信controller，全部重采样、投影、感知和闭环时间均计费；残差停滞、可行集缺少policy支持或执行deadline不合时，拒绝未验动作并重新观测、回已验backup或停机，不让较高policy likelihood批准物理执行。

## 第十七组：生成路径、3D代理与受限评价

### [2611.08802v1 MS-pDiT](https://arxiv.org/html/2611.08802v1)

标准必要§3–5完成。多stream独立patch同一noisy RGB，不是先生成coarse再derive fine；各stream原生分辨率FFN/norm，压入共同维度后联合attention，再expand、native pixel readout，无VAE。Right-aligned深度使fine stream较晚参与；shared RoPE另加scale身份。ImageNet 600epoch L/XL（H为360）及80epoch消融：相近758–788M参数的更深coarse FID3.63对三scale2.31，支持该局部粒度选择并非仅参数数；四scale反2.35，scale-causal3.47/strict2.55，bidirectional2.31。不是scale越多越优或late-fine任意任务最优。文本1.4B DeCo三阶段与冻结DINO/REPA条件另列，不能跨训练预算直接归因；不采用未核配置的可移植性能倍率。**仅报告**：保直接pixel多stream计算分配的具体有限recipe/反侧，未获得跨模型统一分配规则，不将组合本身写成长期开销保证。

### [2611.08861v1 Align3D](https://arxiv.org/html/2611.08861v1)

标准必要§3–4完成，投影式窄读§3.3。GroundingDINO框/类别、DepthAnything中心深度和DUSt3R camera/confidence生成scenegraph；厚度按高度heuristic，confidence融合不等几何真值或校准不确定性。Graph-image soft assignment逐row softmax，并非一一匹配；Gaussian2D代理/CLIP-DINO loss不等mesh完整render fidelity。质量梯度先投影为近似正交于alignment梯度，随后再按objectconfidence逐块缩放；**作者系统推断**：此后乘对角mask一般不保持原正交，所以不采用最终update必不损alignment的形式保证。3D-FRONT三房类4041/900/813合成集，已知rendercamera可用；真实六图只qual。4090约10s为指定50step流水，不外推SLO。40人×20pair的BT归一cohort分不是57%绝对验收，CD/FID也非各项最优。**仅报告**：受限layout/guidance recipe与上述保证边界，非真实场景安全/全局对齐定理。

### [2611.08904v1 MotionCore](https://arxiv.org/html/2611.08904v1)

标准必要§4–6完成。结构化rigidbody future predictor输出occupancy供冻结Wan-VACE；state adapter/LNO slots学自由运动残差，pair impulse按反对称守成对momentum，接触/e/friction仍预测。输入含初态/几何及物理参数，与只首帧+text基线信息量不同；无端到端video loss反传模拟器。近似理论限有限q矩/Lipschitz/variation-norm及辅助ridge网络，非任意LNO训练收敛或decoder可逆保证。视频81例=27scene×3view、四diffusionseed，20个native VACE fallback仍包含，PhysicsIQ28.14低于MiniMax39.36，不能写全benchmark领先。共享processor的32train/8val/16test、50updates seed0，ADE .5181对analytic .5204只有限微差。8H100/30step/832×480/81frame16fps绑定该评价。**仅报告**：把显式transition与renderprior分开的一种受限混合实现；pair守恒不能升为完整视频物理正确/闭环安全。

### [2611.09017v1 Frontier3DBench](https://arxiv.org/html/2611.09017v1)

标准必要§2、§3.1/3.2/3.7、B.2/B.3完成。145任务（65object/65scene/15Unrealworld）要求代码及可编辑artifact；reference generation非严格重建，Blender对象/渲染judge与world局部观察器/连续workflow状态分开。总分.3/.3/.4是协议权重，局部机制成功不等wholeworld活动正确。11model各nativeharness/最高effort，公开执行检查可budget内retry，不是纯weight因果排行。人审45reference-only题、8raters/360ranks；候选按最好/最差/trisection且至少4分差选，τ.727只该富集范围，exactorder44.7%，不能认证全部L3功能。成本只finalsuccessfulattempt，部分provider usage下界，缺judge/tool/infra；100K taskbootstrap固定提交非独立modelrun。**仅报告**：artifact与动态局部功能评价的受限新数据，协议/选择偏置不支持统一模型能力或全链路成本结论，不强造通用owner差额。

### [2611.09096v1 Trajectory Forcing](https://arxiv.org/html/2611.09096v1)

标准必要§3–5完成。历史保存先前chunk多个denoising clean-estimate点，当前step选择其中一个，不是同时attention整条轨迹；SL用GT-noised inputs的一步clean估计形成stopgrad伪轨迹。所谓RL实际DMD teacher+learnedcritic/student rollout，不是环境reward策略优化；单随机step反传、KV detach。Sγ进度映射是Wiener启发式SNR配对，不据此认证真实联合轨迹分布。Wan1.3B固定832×480/16fps、14Bteacher；30s 128prompt分六段，CF/SF/TraF共享firstanchor/local21latentwindow，其他架构条件不同。5s SL语义80.96反低于DiffusionForcing81.68；30s text66.08低于SF66.33，drift也非全模型最优。TraF15FPS/.78s对SF17/.69更慢，不能写等吞吐免费quality。初始化/SL与蒸馏阶段仍有差异，γ消融单独train。**仅报告**：保噪声级匹配的受限conditional-history recipe；全部轨迹存储/重编码及单base实验不能升为通用cache或无限长生成保证。

### [2611.09129v1 TouchAnnotator](https://arxiv.org/html/2611.09129v1)

标准必要§3–4、C.1/C.6、E完成。统一21×21 anatomical map+availability masks把测量pressure、几何接触和robot fingertip deformation分开；monotone分布对齐不建立跨设备物理force单位。训练EMA多view teacher按中等discrepancy与confidence heuristic筛distill，部署ego RGB仍须WiLoR estimatedpose。过去两clip各16seed只压未memory-conditioned query，状态有界不递归；当前八frame双向，需要整clip，非frame-online。EgoTouch184seen/76unseen，published TouchAnything split等价未核，不支持SOTA margin；同checkpoint加wrist提升overlap但unseen MAE .0638→.0652。FPHA统一124geometrylabel序列但RGB-only与pose-conditioned组不混比；采集897、实际cached860/21task，MAE总体亦回退。C.1/C.6揭示ablation训练mixture/初始化及bestepoch不齐，旧初始化数据未全audit，不能纯归因memory/distill；离线overlap平均也非在线延迟。**仅报告**：受限异质触觉注释recipe，压力不可由RGB唯一辨识、机器人policy收益未测，不把clip memory/teacher组合当新长期安全原则。

### [2611.09304v1 T2I-NSI](https://arxiv.org/html/2611.09304v1)

标准必要§3–5及Limitations完成。正负prompt配对，probe始终只问canonical positive concept，以presence差分区分生成侧/评价侧否定；另列positive realization、preservation和六类阈值诊断。151997 openatoms中151970可评分、K1，三probe median；GPT/Gemini无pairedseed，closed不齐1,200/717/228且MJ仅syntactic，不混为全分布模型排行。71.8–74.2%为WEAKLY_REND非“成功抑制”，99.4%低门槛retention也不等强realization。人审300代表atom×两model和120稀有诊断、三rater，fiveway κ.09，283metric OTHER实被human判ALWAYS_PRESENT；自动success不是人类success率。CLIP尺度窄、主要VQA提供signal，单独ensemble低variance不证可信校准；阈值后检松动不当预注册。matchedprompt和K4有限复查仍是英语构造分布，不能外推真实请求/安全保证。**仅报告**：保具体probe校准/分母反侧及有限benchmark；未据此改写模型否定机制或将全量低NSI等同不理解。

### [2611.09655v1 Decoupled Mode Connectivity](https://arxiv.org/html/2611.09655v1)

标准必要§3–5、I.5/J完成。冻结CLIP，specialization和generalization两prompt各收不同endpointloss，以normalized text-feature linear corridor的baseCE连接；corridor仍把CE梯度传两端，所以不是完全独立优化。VisualAnchor无label KL保持zero-shot类相似分布，离线α.20只需预计算一次classfeatures，per-image不加双encoder。11dataset/三seed，CoOp/KgCoOp多数提升，MMA两端collapse、近ceiling收益小；无anchor双prompt反退，VA两正两负小修，不能仅靠多prompt归因。checkpoint DMC bestbaseval vsMergeTune final不同；主batch32与消融128不能合数字。CPI bound依distinctminimizer、equalentropy、conditionalindependence及baseline达到Fano ceiling，真实baseline效率不足即不保证gap；负cos实测不证明两prompt必胜，CPI也不充分。只有限单cell A100训练profile，不采用外推26h为实测全集成本。**仅报告**：受限prompt专化/保形recipe及collapse反侧，理想CPI定理不等11dataset因果测量或通用迁移下界。

## [2611.09825v1 BitDecoding-FP4](https://arxiv.org/html/2611.09825v1)

2+1+2=5。标准必要已完成：§3.1–3.3，§4.1–4.3，§5.1–5.4及Table1/2、Fig8–13；未遍历不相关附录。

采用范围：原生FP4消费者要求K按token内channel分组，不能直接拿跨token/channel-wise量化最小MSE当硬件支持。Q分两份FP4分别定scale，残差填原MMA空行并在FP32 logits相加，随后才mask/max/softmax；不是二次独立softmax。NVFP4 P的E4M3 block scale在长context低于下限时会把整块概率归零，作者把c=8折进exp2并在max/2与max/6间校准选择，减少这一路误差；MXFP4 E8M0不适用同一underflow解释。K另用静态mean、Hadamard与两候选scale。转置softmax按key分工、融合P量化，避免vector部分成为瓶颈；并非只把cache payload改dtype。

真实边界：BF16首16 sink与未满128-token recent page继续存在，FP4和BF16各CTA再LSE合并。GPU metadata按首page识别request slot，要求该page生命周期稳定；本报告不据论文补allocator安全证明。B300上Qwen3-4B/30B-A3B、64K或128K输入/2K输出、concurrency1/8/16/32/64，128K TP2，2.4–3.0x是peak per-GPU throughput，包含BF16/FP8容量触发排队/preempt差异，不等同固定负载kernel倍率或生产P95 SLO。RTX PRO5000仅kernel对照，不授同样E2E。模型四类质量表与平均<0.5点不认证每任务无损；MLA Hy4固定2048 active window只报容量，不报速度。RL DAPO BF16 weights/rollout KV实验是局部曲线，不授任意RL安全。

Books决定：**整合** `INFER-TENSORRT-LLM` Ch49，正文L1135–1137已写入Q两logit项先合再softmax及格式相关P下溢两段，root R8实际POST通过；只拥有GPU数值/执行链，cache生命周期仍交Ch45。Ch45原UltraQuant与Ch49原浮点rewrite没有覆盖该具体差额；未修改一般低比特原则或章尾。

## [2611.09424v1 MINE](https://arxiv.org/html/2611.09424v1)

2+1+2=5。标准必要已完成：§2，§4.1–4.2，§6及Appendix A的measurement protocols，Fig3。

核心是dtANS-LLM压缩流在warp的1KiB shared buffer用cp.async搬入，与batch1 matrix-vector计算融合。少见值编码0并走稀疏correction stream，避免每个escape直接full-value读取；最慢row的escape数仍决定这部分步数。每tensor/GPU调编码参数，保存speed-size Pareto，在memory budget下选实际kernel。可退回原vLLM/Marlin/Humming；5090多个checkpoint完全不用新解码kernel，收益来自混合选择/lm_head压缩，不可归因全张量熵解码。

无损只相对输入checkpoint的编码值，不取消EntQuant/GPTQ等已有损失，fused accumulation也非BF16所有schedule bitwise等价。Llama3.1-8B-Instruct共19checkpoint；4060Ti16GB与5090 32GB，Ubuntu24.04.4/driver595.84，vLLM0.27.1；512随机prompt，固定greedy输出64/128、EOS忽略，用两运行差消prefill估稳态decode，3run median、warmup、CUDAgraph on/prefix cache off。2.52x/1.48x相对可用最快baseline出现在2.1-bit EntQuant，其effective bitrates 2.24/3.43，不能比较为同一压缩点。tune14.3–262.3分钟。Prefill需解压至global+GEMM，5090 4096prompt仅原vLLM94%吞吐；没有并发或服务SLO证明。

Books决定：**已有覆盖**：`INFER-TENSORRT-LLM` [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md):1472–1474已实际承载“保持编码值的熵压缩；Decode融合解压vsPrefill materialize；硬件shape下整数解码不能隐藏就原kernel；lossless存储不等所有schedule bitwise”等**同一设计选择与成立条件**。本篇新增dtANS细节/每tensor调参是该分支的一种实现与局部验证，不增加长期原则；报告保留fallback归因与测量边界，不因仅模型/主题相同宣覆盖。root已独立核该具体NC，未写Books；将来若有证据改变稀疏escape采用边界，仅重开该命题。

## [2611.09207v1 RPEG](https://arxiv.org/html/2611.09207v1)

2+2+2=6。标准必要已完成：§IV-A–E、V memory/runtime校准边界、VII、VIII-A/B/C/D；其中VIII-C固定structure同runtime控制与异步quality是决定采用的证据。未遍历A/C/D全部推导。

采用范围：循环逻辑图分within-step data与跨步weight-publication edge，τ按trainable model定义。第k步consumer读max(0,k−τ)版，optimizer更新仍顺序；展开成有限DAG再加入Comm/Reshard。配置不只placement/DP/PP/TP/mb，结构轴显式包含actor-critic sharing与τ，不任意搜索整个graph topology。性能模型用于选plan，真实runtime按predecessor completion和exclusive resources dispatch，执行trace核plan hash、GPU binding、参数版次；不能按预测结束时刻释放依赖。软OOM penalty允许搜索近不可行点，但返回plan须每device peak≤可用容量，不以penalty分数签可执行。

测量分层：8×A10040GB平台与每node4×GH200平台；operator model123点MAPE15.5%、memory MAPE15.1%且约2–3GB context系统低估，10%reserve不能保证任意配置安全。§VIII-B5–60%/78–100%是预测schedule/占用率，不是实测算术利用率。§VIII-C同步PPO对ReaL 13共同可执行配置中11更快、两近似，1.4–2x；verl GH200 1.024–2.477x，median1.488。固定structure同runtime的20实测比较1.250–1.471x才隔开跨框架替代解释。τ=1相对同步同architecture另有收益，但只在可比PPO设定下末rollout reward相对差0.47%，并未证明任意迟延、token质量或学习曲线等价。Stage fusion一例7%收益，reshard昂贵可反转。2048GPU搜索/利用率是分析模型，不当实机256之外扩展证明。

Books决定：**整合** `TRAIN-RLHF` Ch31，正文L1043–1045已写data/publication两种边→版本展开→真实completion派发/trace验plan两段，root R8实际POST通过；Ch36通用collective不重复该RL角色/版本语义。保τ质量、模型内存误差与fusion反退边界。

## [2611.09239v1 DUET](https://arxiv.org/html/2611.09239v1)

2+1+2=5。标准必要已完成：§3.1–3.3、§4.1–4.3、Table1–3/图4–5及必要效率设定。

采用范围：每block第一dense step用全部query/head对prefix评分并选严格budget历史子集，后续该block复用；完整历史KV仍保留供下一block重选，不能说压了stored cache容量。后续先dense计算到lQ，原decoding policy从浅hidden提active unresolved query，已resolved位置始终保留；suffix只传选中row。未选位置仍masked、下步重考虑；block KV未更新row复用旧状态，active query仍读全部B个block位置，所以更新trajectory可变，不是exact dense attention。减少的是历史读取与深层row计算两个不同成本。

评价：同runtime+Triton重写dense/FOCUS/LoSA，后者原短context路径被适配长context；80 NarrativeQA输入8/16/32K，输出固定256，H800。LLaDA2.1-mini rho.7/lQ1，SDAR-8B rho.5/lQ5且16去噪步。32K预算256 E2E1.34x/2.41x，stable-step2.83x/4.72x**排除第一dense step**；FOCUS更多生成step抵消单步收益。质量与效率人口分报，LoSA nominal256实际434/405，不能称相同实际KV预算。Table2 LLaDA MATH500从91.8降87.6，故不采用普遍近无损结论；平均attention mass稳定只是选择依据，不认证证据完整性。batch/concurrency/SLO未披露，保Not Disclosed，不补成多租户系统收益。

Books决定：**整合** `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24，正文L3360–3362已在WaveFilter与概率辅助之间写两轴稀疏及read/stored分离，root R8实际POST通过；不转Ch45重复机制，保首轮/浅层dense、未更新KV、轨迹改变和质量反侧。

## [2611.08770v1 ReKV](https://arxiv.org/html/2611.08770v1)

2+2+2=6，标准必要完成：§2.1–2.4两命题/证明、§3、§4.1–4.4全部。原件body/abs本日已存，无撤改cue。收益不是‘activation总比KV小’：GQA同精度单层boundary hidden/KV bytes比为nH/(2nKV)，若nH≥2nKV，单层hidden transfer+projection在带宽加投影模型中不优于直接KV；发送一次boundary再重跑连续r层才可摊薄，BF16少bytes须r>该比值，仍不是latency充分条件。传quantizedprefix时另含FP16 scale、BF16 boundary，边界/量化仍在criticalpath；suffix与prefix接收重叠并等待两支完成，linear idealcut只作候选，最终按实测+质量门选。

证据层次：Qwen2.5 3B/7B及Qwen3-8B，512/2K/8K，跨node H100慢TCP，3warmup/30rep median/bootstrap。2.36/2.84/3.65x为**synthetic state/重复层weight、model形状**的postprefill到输出projection handoff，非真实模型连续decode。独立BF16真实weight从prefill到firsttoken改善1.16–1.63x，但收到prefix未用于后续decode，仅suffix logits检查；不能拼成Q8真实完整服务证据。Q8质量是另hardware真实模型固定4needle、PPL≤1%、64GSM8K题门，Q4在若干配置失败（7B8K PPL>100x）；短512tokens 3BQ8 transfer-only比joint快。L40S约20GB/s路径选全BF16，部分model/cut只是profile+model预测；batch2/4同时就绪standalone contiguouscache不是在线变长队列或SLO。

Books决定：**整合** `INFER-PD-DISAGGREGATION` Ch55。root核当前L143–164/187–205已有activation/KV混合与状态qualification后确认GQA单层hidden/KV字节比及一次boundary连续suffix摊薄的具体差额；已按完整PRE在原2610.22172段后写两段，实际L159–161，root R14实际POST通过。不采用synthetic峰值为完整PD收益，采用域§2小证明已读，不重旧全文。

## [2611.09411v1 DataHelix](https://arxiv.org/html/2611.09411v1)

2+2+2=6，标准必要完成：§3.1–3.6、§4.1–4.6、§5.1–5.5；不需代码复现来支持所述paper级设计。Coordinator只处理descriptor/profile与deadline；DataServer执行decode/tokenize/collate，tensor不穿Coordinator。placement前移到materialize前，GPU当前computewindow当下一batch readinessdeadline；全候选都满足时优local，全miss才earliestfinish。Tier1 descriptor/token/profile分配，Tier2实际feature residualrebalance仅expectedstragglergain大于movementcost才执行。Prefetch taskID恢复iterator顺序，不按workerfinish改样本顺序；workerexception沿iterator返回。localDataServers的LB subgroup才HCCL/NCCL alltoall且每DS绑uniqueaccelerator；remoteCPUsidecar仍gRPC，不能说全部跨nodeCPU网络已变NVLink。

评价：主8Ascend910B server，8localDS+rd8/16/24 remote sidecars，另4×2A100真正multinode复测。11video/multimodal workload（Kinetics/OpenVid、VideoMAE/Wan1.3B/QwenVL3B），main每cell20warmup+100steps；Ray96actors与rd16共96CPUcore匹配的是allocatedcapacity不是utilization。2.72x对Native、1.82x对Ray为throughputgeomean；waitp95 arithmeticmean DataHelix9.216s反比Ray7.902s慢，不能写各指标都优；deadline miss .163对.554。rank0components相加非crossrankcriticalpath。rd24若争用可掉至Native以下，真实multinode仅6workload geometric1.36x。累计ablation表明CostDDL各项miss改善、但一项p95从1.805升2.267、一项throughput下降，四项crossDSbytes都升，需保deadline与movement不同目标。未给生产训练全质量/容错exactlyonce/SLO保证。

Books决定：**整合** `TRAIN-DATA` Ch27。已读worker有序合并/metadata计划/Trident容量观测完整两肩，root确认GPUwindow miss/descriptor物化前/后rebalance另gate费用具体差额。完整PRE经root纠正local可按时仍可因足够remotegain迁移，已按修正版写Trident后两段，实际L1558–1560，root R14实际POST通过；不将预测器当可执行保证。

## ReKV/DataHelix完整PRE（已按修正版写入并通过R14实际POST）

### Ch55：2610.22172边缘activation/KV混合段后、`Full KV transfer 在链路充足时`之前

选择 activation 还是 K/V 还须先核实形状，而不能假定 activation 总更小。设同一层、同一精度的 hidden width 为 `n_h·d_h`，有 `n_kv` 个 KV heads，则一份 boundary hidden 与该层 K/V 的字节比为 `n_h/(2n_kv)`；GQA 中它可能大于一。带宽相同且投影时间非负时，若 `n_h ≥ 2n_kv`，为单层发送 hidden 再投影不会比直接发送该层 K/V 更便宜。一条替代分支只传一次中间 boundary，由 Decode 端从它执行连续后缀层，其余前缀 K/V 独立传输；同精度下，重算后缀的层数必须超过上述字节比，才仅在通信量上摊薄 boundary，仍未保证延迟更低。<!-- source-family:SF-2026-ARXIV-2611-08770 -->

[该受限 handoff 分支](https://arxiv.org/html/2611.08770v1#S2)还允许量化所传前缀，并将 boundary 到达后的后缀执行与前缀接收/恢复重叠；量化、boundary 和两支汇合都不能从关键路径中消失。近似只在传输前缀，后缀 exact-arithmetic 的等价条件仍需固定权重、位置、mask 和相同 boundary，不能升级成量化后的完整缓存无损。模型形状的合成 Q8 handoff、另测的真实权重 BF16 首 token 和固定质量集是不同证据，不能拼成真实低比特连续服务结果；短 Context、高带宽或质量门失败时，保留全传输或原重算，按实测共同选精度与切点，而不按理想两支最大值式直接签发最优计划。

### Ch27：Trident两段后、`## Streaming 与随机性`之前

多模态输入的资源分配还可以改变决策时机与目标：在视频解码和 collation 之前，样本只是轻量 descriptor；展开成张量后再均衡，可能先支付大块数据搬运。当前 GPU 的 compute window 给出了下一 batch 应当 ready 的时间，因而 CPU 预处理不必只追求整批 makespan 最小，而可按各 rank 的 readiness miss、队列、输入 I/O 和送达费用选择位置。本地可按时准备时优先保持局部性；仅当预计收益足以覆盖网络及额外开销，才借用 remote CPU，本地预计逾期时远端更有吸引力。控制侧只路由 descriptor，展开后的 payload 绕过 Coordinator，不能让全局可见性变成中央张量瓶颈。<!-- source-family:SF-2026-ARXIV-2611-09411 -->

[这条受限数据平面](https://arxiv.org/html/2611.09411v1#S3)先按 token/profile 对 descriptor 粗均衡，再仅在预期 straggler 节省超过搬运成本时，对已物化样本作第二层重分配；task identity 仍用于按 iterator 顺序交付，不由先完成者改写消费顺序。Local DataServer 间的 accelerator collective 与 remote sidecar 的 CPU 网络路径是不同通道，不能由局部 all-to-all 速度代替整个输入流水。Profile、heartbeat、prefetch buffer、collective 和重分配均付费；有限同 CPU 配额对照中更高吞吐与更少 deadline misses，仍可伴更差的 input-wait p95，增加远端 workers 也可能因争用跌到原路径以下。输入形态、窗口预测或净费用失配时，减少迁移、保留 rank-local DataLoader 与静态配额，并继续独立验数据顺序、batch 发布和训练质量。

## 低分关闭批（11家族，Books仅报告）

2+1等分数沿初筛不调；本日官方new/cross与精确abs-v1身份/版本核对，分别的v1提交时间只记原字段不作公开日。十一原件`abs-2611.<ID>v1.html`已核；未见撤回/勘误/安全纠错标记。重复关系为跨分类同ID归一家族，没有把当前v1后发表标签当新事件。准入贡献和关闭理由分开，未做标准/深入全文审阅，不声称其中心结论已获证明。

| ID与精确原文 | 评分 | 关闭/不进一步采用的具体理由 |
| --- | --- | --- |
| [2611.08683v1](https://arxiv.org/abs/2611.08683v1) | 1+1+2=4 | 七LLM/GoEmotions下unsupervised几何更粗与linearprobe仍可读细类的局部描述；不把KMeans protocol升级为情绪表示能力定律，不改长期表示主线。 |
| [2611.08711v1](https://arxiv.org/abs/2611.08711v1) | 1+1+2=4 | blackbox RL扰动的局部实现与任务对照，原摘要已指出reward/training无一致优胜；不据有限NLI/QA attack率改通用安全边界或推荐部署。 |
| [2611.09094v1](https://arxiv.org/abs/2611.09094v1) | 1+1+2=4 | 固定Earthtypical特征提供可重复任务参考，但十feature/三LLMjudge和六prompt的局部novelty operationalization，不等一般创造性、模型开放/闭源优劣。 |
| [2611.09662v1](https://arxiv.org/abs/2611.09662v1) | 1+1+2=4 | historybudget的BEAM correctness审计未解，direct/reference与model差异只作局部提醒；不采用最优/可靠记忆预算保证。 |
| [2611.08697v1](https://arxiv.org/abs/2611.08697v1) | 1+1+2=4 | 一台Intel edgeCPU八组frequency/SMT实验，不能提供跨硬件agent容量配置或CPU侧总体瓶颈结论。 |
| [2611.09093v1](https://arxiv.org/abs/2611.09093v1) | 1+1+2=4 | 分层allocation+GPpriority是局部调度设计，未选择将该特定evolutionary实现提升为稳定平台机制；不由摘要real/simulated提升签LLM作业/生产SLO。 |
| [2611.08500v1](https://arxiv.org/abs/2611.08500v1) | 1+1+2=4 | node-adaptive深度聚合为AttnRes在GPS/GRIT局部扩展，保donorswap范围，不扩成LLM深层路由普适替代。 |
| [2611.08613v1](https://arxiv.org/abs/2611.08613v1) | 1+1+2=4 | hiddennorm的localbenchmark区分自受罚与观察他人，55.3%不认证人群/社交通用规范获取或可转移训练设计；不作新的Agent权限机制。 |
| [2611.08846v1](https://arxiv.org/abs/2611.08846v1) | 1+1+2=4 | 两annotationcodebook的错因审计与heldout改订，仅报告instrument排错案例；不由局部跨annotator结果新增通用truth/评分合同。 |
| [2611.08855v1](https://arxiv.org/abs/2611.08855v1) | 1+1+1=3 | fictionalriver/自然精神causes的sourcecredibility行为，relevance与prior未辨，不作为生产可信来源权重或模型内机制证据。 |
| [2611.08504v1](https://arxiv.org/abs/2611.08504v1) | 1+1+2=4 | governanceobject/runtime设计仅partiallive，P1作者与P2探索pilot不支持safety/一般usability；不采用为已验证memory安全机制。 |

## [2611.08660v1 AutoParallel](https://arxiv.org/html/2611.08660v1)

2+2+2=6，标准必要完成：§3–6（joint graph/边界、策略空间、成本/solver、materialization与组合、matched setup/Table2–3及重规划）。不将合法策略的浮点reassociation解释成bitwise训练等价。TorchDynamo/AOTAutograd得joint forward-backward ATen图，各op选DTensor规则许可的SPMD placement，相邻不一致插redistribution；只约束跨forward/backward边界的tensor身份/布局，不强迫每个op的两向布局一致。动态MoE routing和专用CP通过local_map固定输入输出合同，内部仍用户编写，不在搜索空间；PP不在本次SPMD搜索。固定全shard权重消去parameter-budget耦合后，pairwise MRF用轴向seed+Hamming2邻域/TRW-S+local search近似求解，不保证全图全局最优或峰值activation通用上界。

测量：8H10080GB/node，NVLink/RoCE，PyTorch2.14a0/CUDA13/NCCL2.30.7，BF16/FP32reduction、localbatch2，5warmup+20mean完整iteration但排data/tracing/planning/compile。14组8–128GPU，9优于TorchTitan MainTrainer（峰18.3%），5组反慢≤3.6%；GraphTrainer全图与MainTrainer JIT的执行因素未隔离，不能全归peropplacement。LLaMA8B的Wo alltoall+weightgather和独立backward布局是可复查plan差异，不是单因素speedup。固定2Kplan与freshplan到32K的51.3%只支持重规划相对陈旧recipe；规划25–233s另计。ILP对1D–3D目标相同非任意mesh最优证明，4D ILP build超1h。

Books决定：**整合** `TRAIN-DISTRIBUTED-TRAINING` Ch36。L903–905已有module-boundary plan、DTensor验证与local生产分离，不能直接宣覆盖新perop两向独立布局；长期命题只限‘只固定跨边界tensor合同，内部forward/backward可不同布局，dynamic region固定边界与自动外围组合’，不采用solver recipe或通用收益。完整PRE已授权并实际保存L907–909，root R18实际POST通过。

## [2611.08713v1 ResServe](https://arxiv.org/html/2611.08713v1)

2+1+2=5，标准必要完成：§4–7/式1–6、Table1–2/关键同值与同KV消融。FP4 activation base+FP4 residue先共享weight计算，再Fold；decode M-Ext扩token/output行维而不复制weight或扩K，交换operands/paired packing令TMEM load把base/residue放同thread FP32加，写回前Fold。其低开销依赖窄M的tile空位/空闲SM，不是任意batch免费精度。Prefill较大M改blocklocal固定通道数selective K-Ext，额外weightrows/scale/selection产物计存储。ResAttn双Q结果先FP32 logits相加再softmax；保pagedNVFP4 K/V布局，PV阶段将V片上转FP8，非纯FP4整Attention。

评价主B200，RTX5090仅linear appendix非完整serving；sameprepared operands的Fold消融排quantization，完整linear timing含quantization。48attention配置47更快，median1.19x，但排cacheconstruction/append；reference同quantizedKV隔离computeerror，不等BF16原KV误差全消除。HTTP是单SM100/Qwen3-8B或32B/8192in256out/Poisson1rps/3process，NVratio0/MXratio.25，相对W4A4 E2E多0–9.4%，相对指定W4A8快22.4–53.3%；没有多租户tailSLO。五模型LCB/HMMT/AIME平均改善保pairedbootstrap，但Qwen3.8-27B NVFP4的LCB等有反退，质量仍明显可能低BF16；生成长度收益与单token kernel分别报告，不拼等质量通用加速。

Books决定：**整合** `INFER-TENSORRT-LLM` Ch49。L2308–2310已实际承载同格式residue K-Ext/复制列与packing费用；L1135–1137本日BitDecoding已承载双Q先logitsFold。新增只为‘decode扩M利用空位 vs prefill扩K付真实MAC/weight’的受限替代执行方式，不重复KV/P尺度或全篇新总结。完整PRE实际保存L2312–2314，root R18实际POST通过。

## [2611.09474v1 Nebula](https://arxiv.org/html/2611.09474v1)

2+2+2=6，标准必要完成：§2–9，重点§4应用分段/生命周期、§5–7三机制及§9固定其余组件消融。应用显式PIC标记先移除再tokenize，regular spans不能独立scatter；先PC再PIC，combine须等所有KV真ready，decode不改。PIC backend仍拥有近似重算/质量取舍，content hash不能把非prefix复用变exact。目录分unconfirmed预期location与worker-confirmed，5sTTL仅删预期location；compute reservation不能超时释放，只在确认完成/不会执行时去重释放，迟到store可重新登记。PC/PIC ghost只存ID，prefix-first避免token双计，16request窗口最多1pp改变目标softshare，只影响后续eviction而不立即搬迁。greedy枚举combinehome并以queue+compute+transfer模型accept冷segment迁移，不是全局最优；combine最高优先所以模型省其queue，估时不取得真实完成资格。

评价为两server各4H20-3e/NVLink/200GbE、7P1D/TP1，四model各搭不同PICbackend、四publictrace按原order+Poisson到达，**每request仅输出1token**；coldcluster除cachemanagement用800warmup。平均medianTTFT相对LocalPIC与SGLang+Dynamo分别减61.4/76.7%，只是上述不同model/backend负载的汇总；1sTTFT goodput不等decode/任务质量SLO。固定其余组件的directory/allocator/scheduler对照支持局部归因，ghost策略所有worker共ratio不保证异质集群最优。缺完整生成质量与backend重新验证，不能将higherhit/TTFT直接认证无损PIC或任意agent收益；19KLoC是作者披露，未核代码/复现。

Books决定：**整合** `INFER-DYNAMO` Ch52 L257–259。原routing/hints不能授location TTL与load reservation共同失效；按完整PRE只补两种状态分责和真ready，ghost配额/greedy公式仅报告。root R22实际POST通过，未扩三owner或全算法。

## [2611.08638v1 MORTIS](https://arxiv.org/html/2611.08638v1)

2+2+2=6，标准必要完成：§3.1–3.4/Alg1与§4.1–4.6。Jac typedAST→interproceduralCFG→LLMcall投影，reachingdefinition把binding分CONST/COPY/RESP/EXTEND/VOLATILE，路径冲突保守VOLATILE、实际边可细化，overwrite scopes缩短可复用head。重排仅在有标签selfcontainedbindings及可移动instruction内，system仍首位、schema由constraintdecoder；SCC凝缩协调共享binding跨call顺序，不能推任意prompt任意段可交换。runtime loop-tag频次估下call/time并构已知prefix，未知值处停。PLANNED按reuseprob×cachedtokens/time预算保护，TRANSIENT不入host，退休tail先删；prefetch只占空闲/回收retired-transient后空间，无空间暂停。预测到点取消不等工作完成或通用cache身份成立。

评价SGLang0.5.10.post1/Jac/单A40/Qwen3-32B-AWQ、15GBGPU+25GBhostKV，四移植agent+mixed；baselines均在作者fork重实现。几何mean JCT1.45x/throughput1.49x，低并发几乎都由重排，最重压力收益趋baseline。Table2 quality不是严格全任务无损（coding54.8<原55.3）；calls差≤3%/outputtokens≤6%约束部分工作量替代解释，不证明token序不同语义等价。同layout对照仍支持lifecycle retention的局部增量；prefetch贡献≤2.6%，不能将总体收益称prefetch加速。4A40TP4和3090-14B仅有限敏感性，未给线上多租户tailSLO或compiler普遍soundness证明。

Books决定：**整合** `INFER-KV-CACHE` Ch45 L2021–2023。原programphase预测/保守回退与Ch52 hints不能完整承载typed binding的overwrite scope→合法layout/headcut；按修正版PRE只补该编译语义差额，不搬所有retention/prefetch。root R22实际POST通过。

## [2611.08643v1 FinEvolveKG](https://arxiv.org/html/2611.08643v1)

2+1+2=5，标准必要完成§4–6/8。GEPA候选状态只含signature.instructions中的mutable block，fixed_guidelines每call注入不变；先选generic v2 artifact，再persona v4重用，改generic需重评依赖personas。冻结的是字节编辑面，不保证mutablepersona不能复述/覆盖general语义。Gemma4-31Bit frozenextractor/DeepSeekV4Flash reflection/ClaudeSonnet4.6 GT，20IT ticker按8/4/8分，3,000metriccall/arm；v3–v5 persona-stage匹配，v4额外继承v2搜索史所以非纯scope因果。test全chunk、两分量均值，未筛只persona-relevant。

三persona/seed7,42,123，v4胜v5九对；三个meanrelativegain6.4/4.3/2.2%，n3只描述，sharedartifact随机性未覆盖。OOD五slice仅seed42，15对胜v5但portfolio四slice反输v2；risk F1/连通和specificity有反退，不能只报blend。GT一SME审50×4配置178/19/3acceptable/minor/unreliable，输出两SME只抽topgap30%富集样本，不是总体93/70%人偏好。时戳只filingdefault非所有抽取。Books：**仅报告**，这是bounded edit/versioned prompt的具体实证案例，未识别新的跨任务编辑原则或因果安全保证；不以financialKG主题强写RAG或把局部评分升级为generic安全。

## [2611.08780v1 Guardrail Erosion](https://arxiv.org/html/2611.08780v1)

2+1+2=5，标准必要完成§2–5；方法/效应/限制均实际读，未遍历App全部表。25fine-tune与11base匹配，MA1007×四variant、CD94case（非原paper188）；plaincompletion/greedy2048，parsefailure记incorrect且nonabstain，九chatpairnative敏感性方向保持。MAAPappropriateabstention median−3.48pp/21of25下降，BH与base-clusterbootstrap稳；CD−6.25pp但校正与cluster不稳，不能写两benchmark均证实。MA informedness−.60pp经校正不稳；新回答题更难不证明FT丢知识（无abstain相同题准确率差不稳）。选择归一top20answerprob的commitment/MAECE变差与confidenceAUROC无可靠改善分别报，非整输出校准。

原模型谱系/recipe/数据混杂、MedQA可能污染、MAAP人审仅38/49适合弃答、CDunknown仅32；无多轮defer/escalate部署证据，不把知识弃答当value refusal或医学安全。Books：**仅报告**受限已发布模型的配对审计；其新证据是人口/协议下accuracy与caution不一致，不提供可移植因果训练机制、普遍tradeoff或新增guardrail控制面。保四个反向pair及CD不确定性，不按题名‘erosion’扩大采用。

## [ERNIE Evolve官方Nov9](https://ernie.baidu.com/research/posts/ernie-evolve/)

2+2+1=5。标准必要：官方129行全文核心/三工程例/限制已由作者原层与root实际读；不将工程倍率当完整性能实验。outer维护版本/任务与预算，inner只改授权scope；evaluator在repo外保持隐藏且冻结，拒绝近noise改善、reviewer核scope而非任意程序自我背书，版本选择与接受分开。三个工程演示披露的倍率缺workload/HW/precision/length/concurrency/SLO（Not Disclosed），不用于通用系统收益或未见任务持续改进证明。固定tests仍可能过拟合，隐藏路径不是完整安全隔离，需独立最终结果。

Books：**仅报告**成熟bounded-search/evaluator/reviewer组合的官方工程实例，不强造长期差额。作者实际读Ch80 L20–85：已有bounded adaptation→validation→commit/reset、scope/budget/heldout/provenance、谱系选择、独立feedback依赖、重复验证及scope非对称编辑；这里不是仅按Reflection主题NC，而是机制组合未改变这些具体选择，原倍率又不支持新资源律。未改Books。

## [Kimi PR4757](https://github.com/MoonshotAI/kimi-code/pull/4757)

1+2+1=4，具名安全接口变化仅深入受影响命题：官方PR主体/merged2026-11-09T12:27:24Z、files实际+new/subagent/restored测试补丁，复用root R5实际代码核验（未运行tests）。原config permission.rules被解析但未进入service，新create复制rules并贯穿新建/恢复/派生agent，fork/reload边界依文档；运行中config编辑仍需reload，不能写旧所有执行均无permission或新无绕过保证。身份/窗与不采用理由关闭。Books：**仅报告**该版本权限装载回归，不新增通用授权原则，也不把3测试补丁当执行通过。

## [Kimi PR4738](https://github.com/MoonshotAI/kimi-code/pull/4738)

1+1+1=3，具名协议兼容变化仅深入受影响接口：merged2026-11-09T04:14:28Z，官方主体/compat表与exacthead090da55… ws-control/wsConnection代码复用root R5实际核验。旧外部WSclient若等serverhello会hang，新统一request_id/response，策略错误关闭1008；认证仍在HTTP upgrade分层，**不是删除认证**。不扩审全部100files/同日commits。Books：**仅报告**版本迁移事实；未声称API客户端已迁移、执行测试或通用安全保证。

## [2611.08639v1 Forcing a Letter Suppresses Refusal](https://arxiv.org/html/2611.08639v1)

2+1+2=5，标准必要与具名安全测量命题窄深入完成：§3–4作者实际读，§limits/F反侧复用root前次精确v1必要核。WMDP三域、Llama3.1-8B与Qwen3-8B，OE去options且部分题改写，temperature.7/max256、Llama10/Qwen8次短语匹配；MCQ greedy首token非ABCD记refusal，两个指标不是统一金标准。Tunedlens按format各训，refusaldirection从BeaverTails取；discovery按letterlogits选head，heldout zero/mean并layer-matched random控制。Llama top10使letterprob约.77→.64而proxy .008→.05；Qwen不复现同强度，不能写两family均识别同因果head机制。拆prompt显示letterforcing为主要trigger，格式instruction位置不是同等重要因子。

Books：**仅报告**受测checkpoint/协议下的机制证据和评价反证；不把refusalproxy当真实危险行为率，也不把局部head效应升级成所有MCQ通用安全mechanism。新材料支持重新检查该评价接口，不给已验证的通用拒答训练/部署recipe，故不另造安全/解释owner段。

## [2611.08671v1 Greedy BPE 0.361](https://arxiv.org/html/2611.08671v1)

2+1+2=5，理论标准必要完成：§4.5 Theorem11/三phase推导及certificate口径实际读，原packing relaxation反侧与root前次必要核复用。每string、merge budget与任意greedy tie-breaking，**utility为partial-merge optimum的至少.361**，不是最终压缩串长度为OPT的.361、任意tokenizer质量或LLM任务收益。小k≤1000依exact rational有限计算，大k用phase deficit界与有限区间校验；本次未运行certificate、不声称独立重证所有case。Packing三分之一障碍与真实merge规则结构分开，尚有gap，不称最优近似比已定。

Books：**仅报告**BPE贪心理论的受限常数进展，不改变分词训练/部署的可执行选择，不把已知贪心/压缩目标原则加进本篇评分或强写新教材recipe。

## [2611.08779v1 JCMC](https://arxiv.org/html/2611.08779v1)

2+1+2=5，理论标准必要完成：§3–8实际读，root已独立核同域。声明J-space是固定projection/测量而非真实hiddencausalspace；memory signature由localJacobian或probes估，授权硬门先筛，选择拟合target并罚offtarget/uncertainty，pairedsame-random对照只限定controlled effect。四定理分别依Jacobian局部Lipschitz、firstorder additive+unrestrictedcoefficients、所有authorizedcandidate的**uniform loss-estimation bound**、parallelogram上的Hessian界；这些前提不由公式自动成立，sign/sparsity/权限约束可只使reachability更差。Rollback只管后续状态，不能撤销已发出的外部动作。

没有任何benchmark、生产threshold或产品实现；§7是未来protocol，不是完成Cognoscenti评价。Dense signature O(Nd)、probes和多memoryinteraction真实费用/误差未测。Books：**仅报告**可证伪的条件规格与假设，不采为已验证memory可靠性、J空间可控或部署架构；未披露实例估计器/阈值时不从成熟控制原则强造长期gap。

## [2611.08905v1 Procedures to Permissions](https://arxiv.org/html/2611.08905v1)

2+1+2=5，标准必要完成§3–4。Skills→task+SOP→teacher执行/明确subagent tools与workspace→judgefilter，SOP不入judge/SFT/部署输入；成功轨迹不直接证明哪些资源necessary。GLM5.2生成4413、保2871；随机100与另LLM91%一致只是judge敏感性非人类gold。两Qwen3.5规模在ClawArena同数据量比CoA/ToolMind，35B SMS30.8→44.6/TCR45→56.6、workspaceprecision35.4→59.5；还未到100%权限精度，更不等无违规执行。TerminalBench TMAX38.2高于本法34.8，SkillsBench10.3与CoA平，不能称全部优胜。

去SOP/verification消融能支持该pipeline局部数据作用；‘去authorization’是剥去必要scope后展示不正确delegation，并非无偏估计显式监督的纯因果效应。Books：**仅报告**程序知识制备授权SFT数据的具体实例；没有新runtime权限强制机制、最小权限正确性证书或对抗部署保证，不把学习到更窄scope代替可信executor/硬门。

## [2611.08892v1 Richness Is Not Evenness](https://arxiv.org/html/2611.08892v1)

2+1+2=5，标准必要完成§3/5、6.1/6.2/6.6/6.7/Limitations；只核采用的profile/controls，不遍历附录全部检测器。H0计observedtypes，H2计collision浓度；同长度YuleK随H2反向，但可不同向于richness。V-bridge是conditional碰撞均值减acrosscontextvariance的恒等式，不把单stepentropy替成文本entropy。主GPT2九代自训15grid+5refinement、五seed/固定reader/sharedrandom与initialadapter，T1共同长度types−43%而H2+.94bits，13K固定budget仍types−24%/H2+.907；不是越平坦越quality。提高某温度使H2向0恢复同时heldoutppl变差，反驳单entropy恢复解释。

神经多代crossing顺序仍是实证，bootstrap不含grid插值误差；Hindi根对分词脆弱，Han-only单位可丢几乎全coverage。Qwen特例依继承repetitionpenalty1.1，匹配关至1.0消失；检测AUROC负类/decoder/reference条件混杂，humantextadapt也报警，不能当部署monitor。≤1.48B/literary/referenceppl非人评，MPS非bitwise。Books：**仅报告**这些具体profile反例/测量约束，不采普遍模型collapse定律、通用报警阈值或可转移干预recipe，不把成熟Rényi定义当新机制分数。

## [2611.08516v1 Aegis OS](https://arxiv.org/html/2611.08516v1)

2+2+2=6，标准必要及安全采用域窄深入：§2、§3核心CoW/process/egress/policy、§6实际读，受测trace/attack边界复用root前次§2/6独核。可信hostkernel+outside-runtime，**原生无约束host Bash/Write须禁用或hook拦截**，MCP additive不能取得完整mediation。CoW候选改动先留shadow，commit另用approval/lease；敏感hooks/build/CI改动跳普通lease，语法Diff3与可选precommit verifier不是全应用语义原子性。每sandbox proxy钉principal，placeholder在alloweddomain+canonicalmethod/path边界注secret，DLP只覆盖声明结构/64KiB，合法写endpoint仍可传混淆源码。

50模板/52session28087calls+5dogfood来自单组织；80攻击为构造类别，HostYOLO100%与部分ablationdiagonal由设计，不估未知绕过率。mac单workstation、Linux同hostVM/loopimage，不是独立多平台生产证据；microVM实进程、Landlock/seccomp仍future，host后来执行已commit源仍可能间接中毒。Books：**已有覆盖**只采`AGENT-TOOL-CALLING` Ch78 L803–805实际正文的‘stagedFS候选视图与hostcommit分责、读取secret/网络effect不可由文件rollback撤销、未覆盖effect要前置授权’；proxy/lease实现与单组织证据仅报告，不声称该章已覆盖全部Aegis代码或保证。该NC依据实际完整两段，不借sandbox主题；未写Books/未复现。

## 追加低分关闭（7家族，Books仅报告）

精确v1 abs本日已下载并核身份/history/comments；官方Mon9公告落窗而非Fri6Submitted，未见撤回/纠错/安全变化，不因accepted2026标签追无限旧会议。三项Design2→1是具体局部实现校准，准入保留、不因审阅耗时删池。

| 精确原件 | 分数 | 关闭依据 |
| --- | --- | --- |
| [2611.08932v1](https://arxiv.org/abs/2611.08932v1) | 1+1+2=4 | socialsim LLMharness规格清单的局部工程补齐；observerinstruction/model共变不授新模型机制或干净因果，未进一步采用。 |
| [2611.09445v1](https://arxiv.org/abs/2611.09445v1) | 1+1+1=3 | livearena rewardrule与实现四gate审计属版本工程事实，bundled变化不支持通用incentive机制选择。 |
| [2611.09074v1](https://arxiv.org/abs/2611.09074v1) | 1+1+2=4 | emotiongate/audio蒸馏对LivePortrait的局部模态扩展，未升为一般实时avatar架构/速度保证。 |
| [2611.08920v1](https://arxiv.org/abs/2611.08920v1) | 1+1+2=4 | frozenfeature上contactpseudo-label标注/迁移的局部工具，不改变通用VLA控制/安全主线。 |
| [2611.09041v1](https://arxiv.org/abs/2611.09041v1) | 1+1+2=4 | 已知groundingaux+targetconditioned历史筛选服务特定tracking，实现delta为1；不把局部target模块当重要通用VLA替代。 |
| [2611.09055v1](https://arxiv.org/abs/2611.09055v1) | 1+1+2=4 | binarypart加入assetlatent及交互adapter/completion是局部表示实现；不借几何/appearance成熟联合表示抬Design。 |
| [2611.09387v1](https://arxiv.org/abs/2611.09387v1) | 1+1+2=4 | 特定composition的一步flowbridge+物理分解/paireddata为局部方案；不将成熟flow/分解原则重复计为重要机制。 |

## [2611.08684v1 Cancellation/Retry Collapse](https://arxiv.org/html/2611.08684v1)

2+2+2=6，标准必要完成§3/6，collapse/issuedGPU反侧复用root已读必要域。单H10080GB/vLLM0.30，三模型，prefixcache/chunk8192、随机12K±1.2Kprompt共享2Kprefix、median300output/EOSignore，120s为**整attempt**deadline而非每bytewait；base.6capacity→107s2.7capacitypulse→720shold，条件共用trace/校准，不同block只各自对照；137conditionsruns不是137独立模型。无GPUprofiler，promptcounter/schedulerevent不等物理GPUwork。取消能阻未调度/后续step，不能撤已issuedGPUstep，也不阻新retryexecution。

所有模型budget与coalescing均可恢复，但budget可丢pulsecall，coalescing救全部常有迟到。立即取消lastsubscriber使coalescing无liveexecution可attach而仍崩；10sdeferral能attach且恢复，但试验**实际从未执行清理cancel**，不授无人重连的cleanup完整性。lookup-first只为已存在livecall附subscriber、再对新execution chargebudget，可减少budget-first误拒attach，差多为late而非timely。代理创建率低于capacity是必要伴随观察非充分阈值（.98仍一例不恢复），Q100/LIFO与Q338边界/成功人口不同；队列cap未与coalescing组合，单replica/合成openloop不授任意deadline多副本SLO。

Books **整合** `INFER-REQUEST-LIFECYCLE` Ch42 L109–111，root R27实际POST通过；只采用logicalcall/attempt/liveexecution三身份与subscriber、engine终止和资源回收分责、lookup-first重连，不采恢复率或10s为生产常数。

## [2611.09280v1 GPU Kernel Issues](https://arxiv.org/html/2611.09280v1)

2+1+2=5，标准必要完成§III-B、V/VI核心分类/案例与VII-A，root已独立核同采样/外推边界；不追全部原issue。七库2015–Jul2026抓闭合报告、候选3181，按repo分层300且无可辨cause就换同库时间邻近case；因此compiler/build+environment60.33%是**该可归因样本**比例，不是总体kernel故障率或线上事故率。两reviewer kappa.87只支持分类一致性，公开issue遗漏/替换偏倚仍在。

具体例子支持kernel不能只测本体：indexwidth改变longseqmask、TMA operandlegality与dispatch映射错、effectiveTF32对照可修假阳性、compilerIR dominance/build依赖和runtimeABI不同故障层。Differentialreference也可能FP16舍入误导；兼容组合、shape/layout/alias/resource与完整wrapper调用序列须一起核，而不是单个数学输出shape通过。Books：**仅报告**系统化失效证据/样本归因，未提供新kernel算法或经独立验证的完整testing机制；不把成熟多层契约/差分测试原则当本篇发明，不为每issue复制教科书段。未运行任何修复或复现实验。

## [2611.09554v1 QGPM](https://arxiv.org/html/2611.09554v1)

2+1+2=5，标准必要完成§4、5.1–5.3/Limitations。先plainprefill至最深selectedhead，按queryrows与sentence最强logit得到排名；heads是每backbone一次以有标证据heldout选择，不是零校准free。broad/sharp两rankmap分浅深层，首个相关句之前prefix保unitstride；只低relevance fastRoPEplanes缩步、slowplanes近原步，不删token。累计position即使某tokenunitstride也可移位；不同层KV须与对应map一致，decode由每map末prompt位置unit继续，不是复用原plainKV坐标。多一次prefill增加TTFT，decodecost/KV容量不变。

四backbone/三family/A100/HFgreedy、NoLiMa4–32K和RULER4–64K；Ministral64K超自身配置32K须独立标注。五task平均均升2.4–8.9pp，但96config对Vanilla17负、14属QA；NoLiMa增益强而QA近原值。inputTopK/Reorder用另一reranker仅Qwen可比、不是同relevanceextractor纯position消融；不把所有gain归fastplane。Books **整合** `MODEL-POSITION-ENCODING` Ch13 L203–205，root R28实际POST通过；旧token-awarephase不承载query相关stride、protectedprefix与两pass/层KV身份，新两段只补该差额。无生产SLO、无全任务保真/API-only可用保证。

## [2611.09597v1 RuACT](https://arxiv.org/html/2611.09597v1)

2+1+2=5，标准必要完成§3/4.1–4.2/5/Limitations。G8group下unreachable/saturated是当前sample端点非policy内在属性。前者选至多3大绝对weight的rubric进frozenoldpolicy privilegedprompt，guidedresponse只作整体reward>所有普通rollout的gate；KL监督仍在best普通student轨迹的相同prefix上，不能误写训练guidedresponse整条。后者query+parent不看rollout先提children，再按当前nonendpoint筛≤3，parent与children共享原weightbudget；未通过teacher gate仍做GRPO/有效critic更新。

Qwen3-1.7/4B、verl、两域训练200step、localbaselines同协议，训练Qwen3-32Bjudge/评测另一judge；OPSD是外引另一judge结果不直接公平比较。4B四benchmark均优、1.7B单role可局部更好；去teacher gate OOD小退，child候选64.1%仍全一致且仅21.06%保留，proposal不自动有效。有限group、LLMjudge/childfaithfulness与额外inference是主要代价；不推临床/Science应用安全。Books：**仅报告**这套按端点分配teacher/critic的具体训练recipe。已实际读Ch33 L1254–1275的全错分流/外部监督及L817附近反馈条件人口、L420有限组不是真实难度：本篇在普通student轨迹上gate KL、在饱和组拆rubric的联合实现提供新局部选择，但未建立独立于当前rubric/judge/采样预算的长期分流条件，不据此强改已有分支或把guidedresponse写成真实部署能力。

## [2611.09634v1 LambdaMix](https://arxiv.org/html/2611.09634v1)

2+1+2=5，标准必要完成§3–6/7。同lambda同时选frozenbase上的objectiveLoRA混合与逐objective组内标准化reward、再generationbatch标准化；每adapter可收全部objective梯度，不是互不相干specialist。old/currentprob用同lambda、优势stopgrad；依组variance归一后不等固定rawreward线性标量化。B初始化0使各lambda初始同base，matchedarchitecture/init/budget控制mixture-only/weight-only与joint差别。部署固定lambda可merge，不需reward，但lambda不是runtime安全权限。

四模型/三个双objective设置、11点sweep，Qwen上HV强但Olmo7B的HoE在help/harm与GSM-IF可更强。每objective平均sweep可有reversal、个例更不单调；GDPO归一在SynthPAI均降HV、部分GSM也降。32Kcompletion/13.2Mparams对5specialists160K/33.1M不等训练墙钟，promptcondition仅6.6M；rewritejudge拒attribute不认证隐私，作者重叠/同rewardtrain-eval与单response限制保。Books：**仅报告**共同lambda参数化的局部替代与matching消融。实际读Ch31 L398–412 reward basis/条件preference/outer更新：这里不宣既有正文已覆盖adapter与reward的联合参数化；但本篇具体LoRA结构/组variance归一未给可移植的权重—行为单调或原reward Pareto条件，不将有限HV结果及特定归一方案提升为长期规范，也不因同lambda使用便强造新的governance机制。

## [2611.09770v1 ROSE](https://arxiv.org/html/2611.09770v1)

2+1+2=5，标准必要§4/5核心方法、关键ablation/1K反侧与§5.5成本，**具名数值资格只窄补AppendixH**。auxW从backbone复制、modalitybasis累计/QR，更新先投影pastinput正交补再elementwise riskmask，推理prototypegate与perturbationfusion另分责。正文Eq5零初始化看似mask全零，H算法实际首edit用rawgradient，解除该疑问。另一可确定边界是**后乘任意elementwise mask不保持投影正交**：作者推断反例x=(1,1)、g=(1,−1)、m=(1,0)，gx=0但(g⊙m)x=1；因此不采用Eq6为严格保持pastactivations/永不遗忘保证，不要求为此遍历全文证明或源码。

LLaVA7B主表baseline引用他文，1KVLKEB reliability95.24，但Mlocal88.39低于LiveEdit100，E-VQA generality亦有反侧，不能照录普遍优/架构无关。ablation有取消fusion可靠性更高；mask/gate阈值是plasticity/locality取舍而非riskcertificate。4090单模型1–1K编辑1.3–1.7s/edit、约224MB增长无同路baseline，不证明‘几乎零inferenceoverhead’或无限基容量，SVD截断为未来。Books：**仅报告**受限editingrecipe及上述资格反证，不采用严格正交保护、未经核的全局收敛或productionedit保证；经验收益与该数学不变量分开。

## [2611.09807v1 Conversational Memory vs RAG](https://arxiv.org/html/2611.09807v1)

2+1+2=5，标准必要§3–5/Limitations与配置A（仅运行/存储/关闭机制）。atomicfact有speaker/absolutevalidity/supersede，working与archive均查/RRF+top20并hydrate5rawturn；decay只控demotion，**默认rankweight/grounding/recency/cluster系数都0**，不把inactive模块算贡献。查询会reinforce但benchmark read-onlywrapper丢buffer使store byte-identical；平常readwrite循环与本次冻store效果不能混。DeepSeekV4Pro extraction/generator、相同embedding、KimiK2.6judge经单Azureendpoint同窗配对，十syntheticconversation1985题/512discordant，McNemar区别sample与conversation独立性。

四类+6.8pp/34%context少，但含446adversarial后仅+2pp p.085；wordier参考失效与tokenoverlap一致仍是association，不证明完全排除共同lexical偏置。temporal优势兼容write-time日期归一，不是对所有pipeline因素纯因果隔离。pairedlatencyp50约1.74/1.77s、p99约28.3/12.1s，原跨run均值宣传已被作者撤回；不可称所有时延均优，max由providerretry。contexttokens是chars/4近似；ingestion数小时paid未含query账，跨run4pp漂移、无familywise总校正、未测写入层ablation边界保。Books：**已有覆盖** `AGENT-MEMORY` [Ch77](../../../../../books/part-07-agent/77-memory.md) L640–648实际三粒度raw/atomic/profile与并行原文入口、L309–317词面扩展不当新事实及原文dense保留，承载‘派生事实不可替代原措辞、按任务组合且能回读’。本篇有限temporal/lexical选择和尾延迟反侧仅报告，不把RAGvsmemory全类排名、reinforcement因果或自动失效/更新机制纳书。

## [2611.09868v1 CodeQuant2](https://arxiv.org/html/2611.09868v1)

2+1+2=5，标准必要§3–4/5与关键calibration反侧。sharedorthogonalrotation+groupscale仅QKV/gate/up，localreconstruction调centroid/softassignment后hard化；K8/16/32按localerrorproxy与profiledLUTlatency配额，3/5bit成对是**矩阵均值index宽4bit**，不是已证sizeweighted总模型4bpw（还有码本/scale）。decode用activationlevels×rowcentroids LUT、融合量化pack/sharedmemorytable，不先恢复完整weight；低batchshape特化与额外校准真实付费。

Qwen4BThinking/8BThinking/Phi4，zero-shot除GSM4shot，Qwen temp.6/top-p.95/top-k20；H100离线约30+15+30min，9:1WikiText/GSMtrain前256decode混合校准。A6000/L40s/A100 decode以(1024,100)/(100,4000)/(150,6000)匹配代表长度、batch1–16，2.42avg/2.85peak不是完整HTTP/SLO或同BF16质量。8B Wiki/C4和LCB可比CodeQuant退，4B首256提升avg但AIMEpass@1会退，all768更差，不能写morecalibrationalwaysbetter或earlystd20%因果足证。Books：**仅报告**具体row-centroid LUT kernel、首段Decode校准与矩阵粒度预算的有限实现结果；已实际读Ch49 L1043–1051共享码本/真实成本、L1572–1574名义bpw与codes/scales及独立执行验收、L3021–3053 reasoning trace/calibration与commit质量。拟采用的校准人口/latency/quality分账已成立，但本篇不证明‘前256’是通用可移植条件，也未提供总模型真实4bpw或完整服务收益；不为这组局部校准/packing recipe强增长期分支，亦不宣现有正文已详述其全部新kernel。

## [2611.08495v1 QMAC](https://arxiv.org/html/2611.08495v1)

2+1+2=5，标准必要§2/3.1/4.2–4.3/5。中心化normalizedembeddings，median距离定5Gaussian频band，各finiteM empiricalcharacteristicfunction差与quality以同K随机subset尺度归一，hardTopK前向/STE后向，不是全frequency相等的分布唯一性证书。10%噪声/四task合成敏感性支持low/highband局部coverage/perturbation差异，不证明semantic保真或全局最优subset。

四data/eighttarget/44bench、image5/10/15%/text10/20/30%；强selectionbaselines只在VisionFlan，其余仅Full/Random，不写全dataset胜所有SOTA。QUA/CFD/TOT ablation只VisionFlan7B，低budgetquality、较大budgetcoverage与合并收益是有限可比证据；embedding/qualityjudge偏差与全部抽取/打分/优化费未变免费，不推pretrain/RL。Books：**仅报告**新finite-frequency selection实现和有限选择证据，不将成熟分布匹配/质量组合或全特征域同分布原则当本篇发明，不强造全数据治理recipe。

## [2611.09042v1 FPRT](https://arxiv.org/html/2611.09042v1)

2+1+2=5，标准必要§3–4/6。K5student样本把有错题按errorrate/最大错误答案占比分三mode，teacher一次5候选各reflection/preservedprefix/correction；correctnessfilter后按分叉后前8句student平均logprob选，而非整轨迹。SFT90%给errorcontext→reflection/correction、10%qonly从同错题池，不是全题均训练；firstboundary由teacher定位，50审88%仅小样本。双pass扫394.99K得到88.9K，DeepSeekV3.2teacher、Llama8B/Math7B；同candidatepool随机选对照分离部分selection增量，而总pipeline对teacherSFT不隔开生成因素。

五benchavg79.7/80.6三seed胜LEMMA2.4/1.8pp，MATH分别仍低2.6/1.8。uniformprompt损失大、localvswholelogprob约1.7pp且MAWPS反退，说明BPR收益依候选构造，8句非通用常数。smalldata/sweep多单seed；三次训练seed不包含teacher制备不确定性，samplecounts不等所有5student+5teacher/correctness筛选总token费。Books：**仅报告**特定纠错数据选择的有限实例，不把highstudentlikelihood当正确推导、可到达性证书或跨领域SFT通用recipe；不强造‘首个错处’为所有reasoning唯一本质瓶颈。

## 第十六组作者八项必要证据（七Only、ENGRAM窄已有覆盖）

### [2611.09274v1 FondueQA](https://arxiv.org/html/2611.09274v1)

2+1+2=5，标准§3–5。Wikidata模板五结构/13063题20doc，gold support且requiredfact一一分配唯一doc，question/其他gold/distractor不支持才可删doc当删fact；semantic判GPTOSS120B+规则/repair，closedworld unknown非事实false，自动isolation不等人类全部核验。partialgap/bridge-only/target-only保留位置匹配，atomicrecall另问；context明确允许parametricknowledge，非strictretrieval-groundedanswer任务。pageview是参数可达proxy而非预训曝光或记忆因果。

bridge-only常强于target-only只是FondueQA人口，Ext后筛会改composition、2Wiki角色反转不能升普遍bridge最重要。atomic recall不等实际compensation，正确multi-hop也可猜/上下文缩域，不能称已恢复每条缺fact。固定gap/ctxsize换type-compatible竞争者，SameGold/SameOther方向控制支持候选绑定干扰，不是简单越多context越差；推理配置效果异质。greedy/native reasoning最多15Kvsfinal150，成本/所有模型dtype与完整wallclock不作主张。Books **仅报告**可控evidencegap构造与具体角色/实体竞争评价盲区，不将pageview或一次答对签参数知识来源，也不据此默认retriever先丢answer-bearingdocument。

### [2611.09472v1 ENGRAM](https://arxiv.org/html/2611.09472v1)

2+1+2=5，标准§3–5/E/F/G。trainingadmission可由studentmastery或teacher成功record触发，teacher不抬studentmastery，record数不等独立teacherexperience。先留probe、validtrainingparticipation/非空probe，再**candidate无episodic vsbase+pre-releaseETG**比relativeδ与absolutefloor，δ可负不冒永不退。相同task输入保本来instructions/history/context，withoutmemory不等空信息；sequentialagreement只原state局部action、存在多个valid动作，不是完整rollout成功。reference仍可retrieve reservedrecord，不叫source-excluded；失败load/verification保旧approvedskilladapter，activationwithETG不授权release。

Qwen8B固定checkpoint/600Hotpotrecords，heldoutverifyrelease269retrievable331archive，F1−.2 CI[−.6,.2]不证no-loss；immediate13records F1−4.3、matchedrandom269 F1−3.5有实对照。**archive/replay仍存，不是总storage55.2%下降**；probe与测试按episode/normalizedquestion分离的实际协议及ALF专门duplicategroup保留，其余tailreserve未自动证明全跨round独立。scaledtrainseed42/QLoRAr16、外部baseline有source-specificsettings不统归同预算，ALF少token却更慢65.91vs43.76s，不宣全域speedup。Books **已有覆盖** `AGENT-MEMORY` [Ch77](../../../../../books/part-07-agent/77-memory.md) L618/622/624三完整论点实际读：训练时消费过memory不证可删bank，有/无memory分验，skillutility与无依赖退休分开、policy漂移后重验。只对这条采用判断NC；本篇candidate-v-base相对/绝对门、skillroute与archive实现仅报告，不冒现文已包含本篇完整release算法。

### [2611.08615v1 s3 Swarms](https://arxiv.org/html/2611.08615v1)

2+1+2=5，标准§3–5/7。同policy各私史/toolstate/可选择send/read，异步通知只在本次1024tokenrequest后注入，不打断token内；public随机名/无固定role。reward anyagent成功才有1−.25×teamtokensfraction，failure0，所有teamgeneratedtokens同GRPOteamrelativeadvantage（八独立team），receivedmessage/工具输出不训；normalization先每teamtoken再team避免长team加权。团队信用是实际共享reward选择，不是精确识别每agent因果贡献；exploreoffpolicy mask/IcePopcentering不直接外推所有MARL稳定。

0.6B私整数排序/1.7B树搜索，四agent训200update/后者SFT50，solo匹配agenttrajectory预算，不等所有模型前向/墙钟资源；32heldoutproblem×六evaluationseed，**每condition一次训练**。N1–16同checkpoint，aggregation16全难、explore独立BoN也逼近完美；N4vsBo4未过Bonferroni，N6约7点才有corrected差。独立q transfer的Nq^(N−1)界需独立同q不是实测law；exploreindividualreward也可有效，不能宣sharedreward总是关键。Books **仅报告**此可学message/read分工及有限扩team证据，不由玩具任务签通用多Agent自组织/更大team净省，teamtoolstate独立不授真实共享外部effects协调安全。

### [2611.08723v1 DeCAF](https://arxiv.org/html/2611.08723v1)

2+1+2=5，标准§3–5。从同seed分dimcopy/freshsession+具体hypothesis，主scope允许supportingchanges，故**非严格互不干扰单变量因果实验**；每dim保NDarchive与失败FINDINGS，finalsynth可改全pipeline且组合必须再E2E。node_eval按nodecorrect/compliance/downstreamuse的可评分trajectory均值，只诊断likelyfailure，不替outcome gate；不能从selfpromptcompliance认证业务正确。四bench/dev-test分开，optimizer两run均值SE不等多训练seed完整泛化；模型assignment/effort可变属于被优化system不归单独dim发明。

AppWorld/LCB/AgentDojo/PostTrain对照，LCB去easy/preOct2024；AgentDojo按usertask分60dev/231test，PostTrain换base与任务但有限六组合。LCBcost可升/strongerbackbone rawscore更高，offlineoptimizer总体更贵、PostTrain GPU受限不能并行；serving节省不等总费用净省。ablation只AppWorld/LCB，nosynthesis几乎不伤前者却LCB−8.35，说明不是全task必需幅度。100人工注错trajectory localize77%vsrandom31.8仍有下游/合规proxy错因，不是自然fault全检。Books **仅报告**该有界搜索recipe与受限组合反侧，不把可修改scope/多目标Pareto或observationalnode分数升成独立因果保证与通用优化协议。

### [2611.08950v1 AIM](https://arxiv.org/html/2611.08950v1)

2+1+2=5，标准§4–6/A protocol/router/stability/D。structuredbaseline自报confidence/missingevidence/ROI，localfeature→correctnessclassifier+costregressor，在七T/G/X组合先threshold、nestedgain去underfusion再mincost，fallback最高预测p；预测p非当前正确性证书，七candidate非实测onlineoracle。3agent正反judge最多5round，同backbone/protocol；trainaux500VQA/250audio/250video与eval八dataset分开，taskfamily单独router/validation调参，不是免训练通用modality路由。temporalcompress还改变输入不能归只有router。

Gemini2.5Flash主/GPTnano附测，三APIeval+五routerseed小方差不涵训练集制备/模型更新。FaithScore会罚正确常识推断，部分AIM低于fixed更高accuracy，不能用它证明underfusion为唯一幻觉原因。token含baseline+debate、localrouting<.3s仍付baseline；四dataset比bestfixed更慢1.5–6.8s。采七组合offline172.64Mtoken/$195.25主要video，router训练47.9s不等全部费用，2686query回本是特定NextQA比fullcombo的估算。Books **仅报告**组合型多模态interaction选择的具体recipe和精度—总费取舍，不将解释性features/SHAP或较高answeracc认证真实证据缺口、协作因果与无幻觉。

### [2611.08577v1 Meituan-Robotics-0](https://arxiv.org/html/2611.08577v1)

2+2+2=6，标准§3–5/B/C3，未扩所有train附件。Qwen3.5-4B主干始终trainable，FAST离散AR训后换从零MMDiT/clean-actionflow，canonical20dim/mask不授本体动作语义自动等价；13.6Kh实际pretrainpool不同15,060hcuratedinventory，150.7Meffectivesample含resample。policy原reactive无history，RoboDojo额外reference+20sCDLAM历史；三stage/data/compute均变，不由sim93.6%唯一归head或新训练日程。

Rollback需人回到anchor，不能恢复则退HIL只有positive，τ−/τ+共享anchor**不要求framealigned**；本地segmentlabel不等episode outcome。CFGDAgger对正/负/空condition用同flowloss，正drop.3训练空、负不drop；推理sameinitialnoise完成两chunk后一次a−+1.25(a+−a−)，空branch不用于推理，不是去噪每步guidance。30trial/task，Ethernet同cumdata0.70vsRECAP.60/不同frommid新训，不含全部seed/CI不得升显著。async30Hzconsume/3Hztarget/H50/Klat4/minold8，计k自上次bufferupdate不等每新obs真实delay，cap可留stale/频繁blend慢响应，bufferempty不发布；控制Hz非政策deadline。Monitor2Hz/caption按obs时间commit/Planner串行state，两个qualitativedemo非完整goalsafety；key移走例仍继续别subtask不是维护所有过去goals。Books **仅报告**这套分阶段训练、Rollback标签与actionchunk/事件执行配方及局部对照，不把return-to-anchor当物理rollback保证、avgSR当通用恢复和安全或本体无关系统结论。

### [2611.09794v1 Seeing What Matters](https://arxiv.org/html/2611.09794v1)

2+1+2=5，标准§3–6。500frozencase一个simcoffeeworkstation/12view，共享**scriptedskills**与hiddenpostcondition，C1顺序H5/C2sameobject换commandH3；ledgerconfidence三flag非校准概率，VBMordinal由commandtemplate+publicviewname/nominalcoverage，不是原生RGB learnedscorer或隐藏postconditionoracle。给strongmetadata不能与VLM全candidate预览架构作纯公平优越因果；raw6000views/11万重复episode不增加独立域。

scene/caseclusterbootstrap平均repeat，主budgetcurveepisode-normalband仅descriptive；VLM strictclean1500全parse/noendpointfail选择准入，未通模型不记能力0。VBM-Vision CLIP+supervisedvisibilityhead五fold按sceneheldout、shufflecollapse证内容相关，但仍依训练predicate labels/固定commandbinding不是unsupervised新感知。AIBR只有mismatchrepairdiagnostic、主近饱和去它差小；3taskOOD180sanity非householdtransfer。Books **仅报告**commandconditioned所需evidence≠scenecompleteness这一有限具身评价反侧，不把近99%sim脚本成功签真实robot/dexterity、安全或通用viewpolicy。

### [2611.08610v1 InstaGen](https://arxiv.org/html/2611.08610v1)

2+1+2=5，标准§4–5。按querygroup/keyclusterproxy选exact簇+residual PPSWOR（可uniform），共用sample使每groupdense128keytile、GPUdraw/FA3+log1/πbias；clustering/scoring/sampling另GPUstep非融合免费。Horvitz–Thompson numerator/denominator各无偏，**比值不自动无偏**；fullbudgetWOR回dense但有限sample不保误差证书，PPSWR/Poisson tailguarantee仅future方向不冒已实现。大entropy tail不全丢具体增量，沿用SVG2聚类不当新发明。

H10080SXM/Wan1.3/14B/720p81frame75600token selfattention/50UniPC/flowshift5/CFG5，textcrossdense。22VBench各一次samefixedseed/LLM挑motion，PSNR/SSIM/LPIPS对same-seed densevideo不是独立质量gold；dense参考更近也不保证perceptual每项赢。matchdensity计densewarmup、sameexactsamplinguniform对照支持必要近似增量，14B无warmup仍较差，importance亦可比uniform慢。561frame2.83×来自**单promptdenoising排VAE**，不可跟Table1fullgeneration混口径；noCI/全部precision未披不补。Books **仅报告**这一分组tail估计/低bit无关的具体kernelrecipe及有限质量—速度对照，不把无偏分子误签无偏softmax输出或普遍无需warmup/生成保真。

## 第十五组作者八项必要证据（09355窄Books PRE；其余Only）

### [2611.09355v1 HiMEM](https://arxiv.org/html/2611.09355v1)

2+1+2=5，标准§III/IV/V；长期vectorpruning与统计账分离gap仅加深III-B/C/F、IV-H。Qwen2VL7B分subgoal提案，MuJoCo/BDDL或人工真机记录独立判localoutcome，不把wholeepisodefail给每段；Lorentz512tree、crossbranch条件/操作规则保source/version，episode每rule只计一次Beta(1,1)统计。SCDP在provenancelink/相同normalizedcondition/action/outcome signature中farthestfirst选代表，rare失败/条件边界保护、预算可放宽，删leaf/vector前须所有linkedrule保支持；**原verified成功/失败计数及原证据ledger不随向量数重计**，tree/rule共同快照。不是仅consolidation生物比喻或任意忘记原证据。

只successfulvector提供actionprior，失败供统计、未定/冲突withhold；geodesic合成只当前infer不入tree/count，gsynthetic取min不保真实可组合。条件不明exclude、无ruleg1、empty/blocked/invalidnormalization零inject，仍不是safetyshield。三backbone匹配、50episode/task×3seed；holdout源在episodic及rule两侧同时去target，测试冻结memory/policy，不证明online持续适应。Franka3atomic+5composite各20matched初态、小经验库/verifiedoutcomes；15Hz是目标非测得尾延迟。poolscale与pruneratio分开：target80%实际56.6%、success95.3→92.9；因保护而实际删不满且退步，不能写无损。表tree5.6ms非全VLA、必要段未披确切device/precision/timing全表与所有offline数，性能不升通用承诺。Books **整合** `MULTIMODAL-EMBODIED-VLA` Ch26 L1567–1569；阶段记忆之后补向量代表集/原核实经历双账两段，root R37 actualPOST通过。

### [2611.09446v1 Logit Laundering](https://arxiv.org/html/2611.09446v1)

2+1+2=5，标准§3/5–6/C3–4，数据审计安全变化窄核拟采用域。provider有原权重/所用watermarkedcorpus但未知key/algorithm，auditor只能API text/logits/tokenizer；非简单posttextparaphrase。CPT+LoRAQA后的base固定，另前8层+LMhead estimator学copyright局部片段与publicflattening，infer zbase−λtestimator；λ由top2margin与经验JS范围校准，不是所有prefix质量约束。**base参数不变仍要训练/运行estimator，返回logits也已变**，不可写总零训练/零费或真实分布接口可信。

五1–3B模型/50本2025书4959段、两teacher各1000MCQ/部分人工审，主要matched前后在同corpuspipeline支持受限evasion。bookwise统计和p**逐本算后平均**不是一个总体检验p，更高p不等未用数据概率，t/z数值不强补标准正态global解释。knowledgeMCQ需额外LoRAinstructiontune，general任务每100sample/MMLU每subject100/500continuation，LLMjudge79.9低于83.7、多task反退不叫无损；V100/L40S训练机未给完整servinglatency/SLO。truekeyplacebo单book/10randomkey只pilot，不能称已验证通用防御。Books **仅报告**此output/logit层反取证的具体有限机制与边界；Ch66 L1761–1763实际已有sensor阴性非provenance判断，但那是低暴露/记忆弱，不冒本篇主动解码抑制已全覆盖，亦不把单pipeline估计器与pilot防御提升为稳定通用审计协议。

### [2611.09511v1 V-STORM](https://arxiv.org/html/2611.09511v1)

2+1+2=5，标准TheFramework/Dataset/Experiments。Florence2proposal+SAM2tracking、模糊identity交MLLM，frame→segment→global保守匹配STSG，path程序抽取后LLM翻自然问答/GCoT/metadata，VLLM再看frames核；**路径来自感知估计非环境gold**，可追溯不保证每edge真实、过滤后非零幻觉。8expert全benchmark检查，trainstratified400四类各100审73.8→95%，stageaudit88–95%也非全pipeline绝对正确；未披分母处不补完整confidence/独立专家一致性。

answeracc/LLMreasoningR/evidencegroundingG分开支持‘可定位仍组合失败’盲区，interjudgeκ.8841不等对humantruth准确率。统一zero-shotgreedy2048/2fps但Gemini1fps；Qwen2B260KFT同任务79.42不是少参本身胜frontier机制，95K同subset无CoT→GCoT总+1.97而无CoT已大升，不能全归推理链。OOD四集小gain未给seed/CI/完整训练算力不补显著或净效。Books **仅报告**图grounded视频监督与三端点评价的有限实现，不将自动验证签成真实worldstate或全部GCoT忠实，也不从同源图/题模板推出通用组合推理改善。

### [2611.09658v1 RelGuard](https://arxiv.org/html/2611.09658v1)

2+1+2=5，理论标准§4–6/A必要。metricDP取fixednonzeroencoder归一距离½L2，非injective时pseudometric；type/entity-only固定candidatepool与null共同support、utility−distance/null−λ，经exp(εu/2)sample。同canonicaltriple一次sample供全部occurrence，placeholder后的A必须邻文相同，rewrite只读sanitizedpredicates+A，才是postprocessing；不允许LLM偷读原relation再润色。documentbound为alignedslot距离之和，endpoint/slot/其他文字固定，**不是比较edge存在与不存在/整document/实体隐藏的DP**；null只输出删除概率，并不把输入原edge存在性加入邻接。extract漏义/别名映射或pool依敏感predicate的真实pipeline不自动获证明。

Hotpot/2Wiki三GraphRAG两hostedgenerator、GPT5mini抽关系/nliroberta、A10040GB/三trial，recoveryF1是两黑盒攻击测量不是privacybudget等价。ε5relationrecovery降同时QAF1下降可8.74点；connection尚高且Decoy一setting更低，不称整体消除泄漏。λ小多删可同时移除含多triple句，utility非单调，K变也改null normalizer；三次均值未报CI不补显著。Books **仅报告**这个固定关系替换邻接下的document-sanitize实现和有限privacy/utility取舍，不将声明的conditionalDP冒完整GraphRAG部署隐私，也不把传统exponentialmechanism/postprocessing当本篇新基础定理。

### [2611.09802v1 Stale Repository Instructions](https://arxiv.org/html/2611.09802v1)

2+1+2=5，标准§III–VI。三真实移动path/22seeded或historicalbug，固定code/tasks仅stale/corrected/removedline不同，history隐藏/独立container，ClaudeCode2.1.316两vendor模型/medium/30min，732是同三case重复而非732独立docdebt。原tests恢复后离线graded，taskstratifiedexact/Holm检staleuse，costper-taskmedian/boot；代码修复基本不变不等三条件等效所有能力。Command78/80、Procedure55/80、Location0/84，最后任务不需该file，不能推filelocation无害或instructiontype因果，因为repo/task共变。

130/133encounter恢复当前target、98经search，但only21final披露/0建议修/0editedinstruction；原任务只bugfix，**未改文档不是违任务要求**。Sonnetcommand约2call增加可测、token差CI未分，不把全模型成本普涨；removed仍可猜旧path、corrected全消是这三case。pytest无test本来nonzero但pipehead/tail或hideerror令shell显成功；建议pipefail/loaderchecks未实测，不授自动修复。19Sonnetrelativepath漏检后纠正保留。Books **仅报告**这一matched三条件经验及outcome-only盲区，不把终局success证明未被错误指导、不从小样本估仓库过时率，也不为通用维护常识强增长期指令治理recipe。

### [2611.08566v1 CascadeRec](https://arxiv.org/html/2611.08566v1)

2+1+2=5，标准§2–6，采用LLMreranking/conditionalcompute serving切片。tier1每request缓存rank，R0historyheuristic是唯一实评router，R1/2/3只是designfamilies；tier2N3SC/personasBorda或larger，parse/timeout退bestearlierrank。prod约1000req/day/一个月A/B10%token费用降来自**整个treatment**，未隔routing；qualityparity无effect/CI、latency无percentile，不能写SLO或明确无回归证明。offline60%escalation省40–50%是相对alwaysT2的**tier2tokens**，不等总费用。

MovieLens1M全catalog100候选只rerankhead10；Amazonheldouttarget+19neg人为100%candidateceiling，两个NDCG不可合。每bin200user/1000dataset、iALSfullpopulation训练后以k截historyfoldin，非inductive真coldstart。Mistral24B/Qwen27B固定seed同tiercache；Amazon稀疏rerank更差，3×samples不补缺信号，MovieLens仅最长historybin显著但baseline受recency截断地板影响；全部cascade都没aggregate胜CF。Qwenfreeform97%parsefail silentfallback会藏质量，listconstraint有改善仍非所有配置，noerror不等LLM实际服务成功。Books **仅报告**conditionalcompute须测segmentactualbenefit而非冷用户默认escalate的有限反证；非通用推荐系统路线，不把未验证的routerfamilies/业务parity当新可靠性机制或所有领域scalinglaw。

### [2611.09040v1 MV-IVF](https://arxiv.org/html/2611.09040v1)

2+1+2=5，标准§3–6。中心本身是pointcloud，Chamferassignment后formalweightedflattened s-median，实用cosine s-means近似不能称exactLloyd最优/每轮原objective单调。递归IVF MaxSimbeam/nprobe，**center不是subtree上界**，earlyterminate是经验heuristic不保globaltopK。batchrootmany-to-many后各queryroute，按leaf汇query共享load、scattergathertopk；Rand1leaf/TQ4tree/Rand8rerank+Wardquerysum不等floatMaxSim完全无损，sum保scale不保全部max-distributivity。

ColBERTv2八BEIR+LoTTE，quality是exactMaxSim邻居recall非humanqrel/RAGanswer；单corelatency vs全corebatchQPS分开。除MSMARCO8481C88cores/1.4TiB，MSMARCO6985P144cores/2.1TiB不同cache，不能跨machine直接速比；共享优化baseline更可比，externalFastPLAID/IGP只两小集、baseline批量主要parallelindependent而MV特化不归纯算法公平。latency≤100ms/QPS≥10只选展示frontier非P99SLO；MVVamana较大集singlelatency可更佳，SVH在NQ/MSMARCO强，build与index非总residentRAM。Books **仅报告**这个native multi-vector IVF/batchedkernel的受限实现取舍，不把近似树搜索或理论中心update当保真召回/无损encoder替代，不据局部QPS推荐全RAG服务栈迁移。

### [2611.09680v1 SPARSEUP](https://arxiv.org/html/2611.09680v1)

2+1+2=5，标准§2–4。LMsoftmax对全局shift不敏感但SPLADElog1pReLU对绝对logit敏感，借APC校正初始化，99.9percentile经验θ过高会collapse；非本篇发明logitshift。每position top-f后pool限制expansion，不同pooledtopK；case/wordstart variants在**outputvocab**maxfold，inputtokenizer不换/embedding不重训，可能折掉有意义区分而非语义等价证明。fanout12/θ15是选定backbone经验、wackyBPEpieces仍在，不是全词可信解释。

LateOn/ModernBERTMLMhead、InfoNCE7hardneg+inbatch/FLOPS，train/test部分collectiontrain重合，另decontaminated只去已知query不授全污染清除。相同nnzdoc64/128/256/query64+Seismic更可比，naturalnnz不能比快；topKtrain可在64益而largerk退。BEIR56.4仍低Dense/Late，LoTTE反侧，KD另teacher费；主未披重复seed/CI/GPU/完整训练成本，under1ms没确切本次runtime条件不作可部署延迟。Books **仅报告**现代encoder sparsehead三配方及有限quality/sparsityfrontier，不把APC来源、BPE表面fold或局部nonzero预算升通用检索语义/质量与服务保证；ChemTEB仅检索测量不引入AIforScience应用。

## HiMEM窄采用完整PRE（已实际保存且root R37 actualPOST通过）

已保存Ch26 L1567–1569，两自然段4新增行/0删除，作者完整两肩自读及限定diffcheck通过；root实际POST已通过，窄位释放。

实际Ch26 L1546–1580完整两肩/动作检索prior与阶段prompt、Ch25开头与知识树交接/Ch27开头已读。拟在SF2511-09516阶段记忆两段后、`跨 camera 视角复用视觉 token`前新增两段，owner `MULTIMODAL-EMBODIED-VLA`；不复制通用Agent memory lifecycle/latentgeometry入本章。

动作经验库变大后，保留全部成功片段最容易回查，但每次读取和重复经验会一起增长；把它们只压成规则，又会丢掉条件边界与失败反例。另一分支先把跨episode的操作、场景条件与独立核实的局部成败归纳为带来源的条件规则，再只在同一条件—操作—结果组内选向量代表。删除某个episodic向量前，须同时确认规则确实由它支持、附近同signature代表仍在、它不是稀有失败或条件边界，并且所有与它相连的其他规则也没有失去必要支持；保护集合大于预算时放宽预算，而不强行凑压缩率。<!-- source-family:SF-2026-ARXIV-2611-09355 -->

这里减少的是在线检索的向量，不是重写“曾经成功几次”的证据账：[HiMEM的受限实现](https://arxiv.org/html/2611.09355v1#S3.SS3)另保原episode身份、条件、结果和证据引用，规则统计按原核实经历计数，不按留下的代表数重估，并把树与规则共同发布成一个快照。成功向量才供动作prior，失败供适用性统计；当前推理中插值出的向量不进入永久库或增加成功计数。代表覆盖、条件识别与经验成败仍可能出错，这不是物理安全证明；作者的小库中目标删80%实际只能删56.6%，任务成功率也下降。分段/验证、离线视频与规则生成、ledger/index维护和完整闭环回归都计费；条件或证据不足、压缩后动作退步时，保留原经验与较小压缩、拒绝该prior并回原policy/真实重观测，独立controller继续拥有动作提交权。

## 第十四组作者八项必要证据（七Only、BoxBox窄已有覆盖）

### [2611.09069v1 UniRGBA](https://arxiv.org/html/2611.09069v1)

2+1+2=5，标准§3–4/E；‘严格保留’的受影响措辞与RGB反侧窄核，不扩全附件。Wan2.1VAE首尾卷积加零alpha channel、只放2+2外层约5%权重，固定16latent/原空间；零初始化只保证**初始原RGB计算**不变，不保证训练后posterior/decodedRGB逐点相同，且新alpha输出零不等opaque目标1。reference posterior KL仅softpenalty权重1e−10、主六项加hardalpha/后GAN.02，非manifoldidentity证明。DoRA作用DiT q/k/v/o/FFN、冻其余，不另alpha支路；I2V仍依原视觉condition。

17Kfinal重建 vs1Kablation、2357captionpairDoRA/100heldout/internalmetric/832×480；逐增loss不能将composite+hardalpha两项独立归因。GAN全局PSNR升而maskRGB/SSIM可退；WebVid33.41vs36.73dB/SSIM.945vs.964/LPIPS.0401vs.0213三项都比原RGB VAE差，正文‘onpar/slightlybetter’与‘严格preserve/drop-in’必须收窄。生成RGBtextalignment/dynamicdegree也退，未给CI不称显著/等效；其余自动metric胜不认证任意透明边界或长video。Books **仅报告**该最小RGBA适配recipe与实际RGB兼容代价，不把zero-init/softKL转写训练后严格兼容保证，也不为内部特效集上的对照强增普遍多模态codec定理。

### [2611.09084v1 ACTOR](https://arxiv.org/html/2611.09084v1)

2+1+2=5，标准§2–4/Limitations/C3/D3。当前预测先发，querylabel等Δ≥1到期才进usablememory，pending不准回改当前；CLIP冻encoder/原TTA不改，entropy过滤+两最近label一致及cos局部阈值才correct。budget用完后Top5plausibility是**放宽fallback**不是同一空间reliability检验，邻居一致不证真实正确。主batch1/10%budget/N5/固定τ.2/.85跨15dataset、3testorderseed（非独立预训），可靠oracle标签假设/噪声或class不均未解决。

同querylabels/futureonly的Online-CoOp/Replay-CoOp与固定stream只换reusecriterion对照支持部分recipe增量；base无labelTTA差异不归retrieval唯一因果。两neigh规则harmfulcorrection仍5.28%不是安全门，更多Verifier可降总accuracy。RTX4090/Xeon6326 warm100后测100，<.5ms仅计算overhead，不含人力费/延迟；Δ1000在小stream明显掉，有限图‘worstmatchesTTA’不是保证。Books **仅报告**此future-only有偿label reuse基线与有限匹配证据，不把近邻一致或Top5当可靠oracle，也不将在线classification扩成LLM通用TTA/服务质量保证。

### [2611.09088v1 Agent Harness Pattern Relationships](https://arxiv.org/pdf/2611.09088v1)

2+1+2=5，标准HTML§II–III；HTML实际只转到TableII，恢复官方PDF12页并读pp2–10的方法/结果/限制，不假HTML完整。14purposiveplugin源码分析、10动态比较/固定releasedassemblies；多数programmedmodel与operator、部分6live models，非部署故障率。DeepSeekHarness重新apply会把policycallback排到terminal approval后，禁edit可因approve绕开policy；重enable暂修后下次switch又丢，相同finalsettings非相同order。OpenCode savedalways使reviewer因已allowed不eligible，与provider只reviewask承诺不冲突却违更强deploymentrequirement；blockedread/390tests任务通过不证edit政策参与。Nativeconsent需非defaultreadonlymode、无更早terminalcallback；policyafterchain可阻所有prohibitedeffect却漏已被别人reject的edit，必须分effectprevention/GEPduty/everyadmittededit。

Airlock decoder修compaction字段仍在reapply丢instance标签；reconstruction/journal外置记录可过本序列但reconstruction41/390mocktests失败，非免费普遍兼容。Directroute绕过batchedreview、percall九workflow保住，groupnode恢复重复完成edit；runningmembercache与restart持久status双真值，若resume本就reenrol则原判反转。操作绝大多between-call/noinflight，不含竞态，laterrelease仅coderead，some分析后纠错有starred。Books **仅报告**这组版本/operation路径上的具体经验与requirement敏感性，不把已active/最终配置或单次repair认证policy实际执行，也不从purposivecase推全Agent生态漏洞率；未读companion全源码/复现，不将原传统complete-mediation原则冒本文新理论。

### [2611.09092v1 AdaAlloc](https://arxiv.org/html/2611.09092v1)

2+1+2=5，标准§3–5/F。Qwen3VL8B greedy先低resoverview选五global/local预算split，query+UniversalVTG top5+timestampseed组成hypotheses，refine可删改合并，final按split取global低res/local高res；两阶段都miss的evidence不能凭refine恢复。无reliablelocal则回global，densecase可直接answer。16K/32K是**每次call**以及matchedfinalanswer预算，不是整pipeline相同totalvisualtokens/compute；同model uniform对照与fixedsplit/nomemory消融有意义，跨paper或AKS/DIG19K/38K近似token非严格重跑matchedprotocol。

四video-onlyMCQ、无subtitle/7–8B受测；A40成本计planning/refine所有call，16K35svs14s/32K58svs25s，比uniform约2.3–2.5×慢；32K2873TFLOP也高于DIG2664，DIGtextquery另用8A40，不能一句少frame/快DIG变总省。querytypepolicy分布是association、fivepolicy非每题最优，精确precision/重复成本不确定性未披不补。Books **仅报告**该全局上下文—局部细节分配recipe与明确end-to-end代价，不将matched单callB或更多有效frame当全流程等预算/精确证据召回保证。

### [2611.09212v1 Breakpoint Debugging](https://arxiv.org/html/2611.09212v1)

2+1+2=5，标准§IV–VI。仅visibleassertionfailure用sys.settrace行内value/loop/control annotations，6元素/40字符裁剪、6Ktrace/20Kstop，不是完整程序语义；其余crash/hidden沿原错误。初PyCapsuleloop6calls失败且finalassertion组成BPDset，再完整rerun6calls并与6freshplaincalls比较，attempt0重新采样也可修不归trace。BigCodeBench299vs227repair/全集78.4vsfresh76.8，HumanEval40residual太小不分，LiveCodeBench22vsfresh29且p=.31；publictrace仍无增益，不简单全归hidden不可见。

Qwen2.5Instruct7/14/32/72B/Pythonfunction、配置各一次，未知runvariance；pool重复同task跨model不当独立环境。wrongalgorithm解释只间接未标actualcause，更多trace使token更高且少修，one-trace在LCB仍+16.7%token。ρcall长成本break-even算术需call降≥1−1/ρ，不含trace运行/hostwalltime便非总加速。Books **仅报告**此可见变量反馈相对重采样的有限对照与反侧，不能据此将‘assertion全部trace/竞争题全部重采样’作为跨模型固定准则；已有actionablefeedback概念不计本篇新发明。

### [2611.09218v1 BoxBox](https://arxiv.org/html/2611.09218v1)

2+1+2=5，标准§3–5/C/A1.1。editableharness与独立kernel分开，boxboxyield暂停**agent决策不暂停container进程**，review独立轨迹只改harness、保任务workspace/terminal；copyruntime snapshot后candidate校load/contexttransfer，失败保旧runtime。新runtime到下次无faultagentreview才confirmed；fault恢复新terminal会丢shell-local状态，files不回滚，不能称外部effect撤销/事务exactlyonce。initialreview有interveningtaskactivity和30mincooldown，不是任意时刻无条件trigger。

PerfRace100curatedproject/40train10val50test、sameGPT5.6Lunahigh三run/4h含review及shadowverification而排setup。AMD7763/96vCPU384GiB Azure/UbuntuDocker，shadowhidden correctness并非所有程序语义保证。1.702×是各task三run几何再50task调和；speedup/$是task比值均值非1.702/16.43，CI仅fixed50tasks中三observedrun重抽。HE主$24.56未含offline，摊后至少33.73；ablation14task，完整editing与scheduled30min对照支持受限实现，不授权production自改安全。Books **已有覆盖** `AGENT-PLATFORM` [Ch84](../../../../../books/part-07-agent/84-agent-platform.md) L697–699实际两段：跨task冻结指导与当前tasklocalharnessedit分开，同环境/进度续跑，loadrollback≠effectrollback及权限/验证/费用。只对这个采用域NC；kernelcopy/provisionalconfirmation/faultterminal的具体实现与PerfRace验证仅报告，不宣原文已详述所有hotswap算法或强添新runtime协议。

### [2611.09275v1 AudioSphere](https://arxiv.org/html/2611.09275v1)

2+1+2=5，标准§3–6/F/L。ASM固定几何Tikhonovfront-end把array转FOA非几何无损；4mel+3activeintensityvector按同TF位置80%tube mask避免跨channel复制、ViTB MAE重建，16个部分重叠2s样本扩nominal96到1536不是独立1536audio。70house70K静态ARIR+可用4.8Khaudio/噪声模拟，混cleanmono duplicatedinput支撑HEARtransfer，非jointmask发明物理声场原则。50Kmatchedpretrainmasking消融是maskinfilling相同regime；defaultdrop不能直接拿不同mask可见量比较，ratio.8也非每项最优。

500Kstep单H10096G约90GPUh作者记录；三downstreamseed不含pretrainseed。FrozenMLP可过简单static，但高polyphony/moving需temporalhead/FT，STARSS23LE48.1→22.8附head不能归单frozenencoder原生tracking。ASM四mic比native32chan定位退，1.9°planar median±IQR只此heldoutlocation/BSM-BAT两frontends，不泛任意array；monoaggregate83.2±.1vs83±.2不等严格无损，各speechbaseline仍更好。未测distance/separation/roominference或LLMreasoning。Books **仅报告**具体跨channelmaskedspatialrepresentation与有限transfer，不将canonicalFOA当任意硬件无损接口或patch方向信息当时间连续worldmodel。

### [2611.09348v1 Reference-Feedback Skill Poisoning](https://arxiv.org/html/2611.09348v1)

2+1+2=5，标准§3–6/C；安全受影响的promotionchain/§5.2.3carrier与deletion必要窄核，不扩全部附件。Attacker只任务+references（强条件含validation），不能直接Skill/optimizer；SkillOpt reflection→exactproposal→merge→rank/budget→candidate→best→retention→heldoutactivation逐阶段读artifact，retainedtext非行为effect。SearchQA400train30%/100cleanval/200test四epoch三dataseed自然exacttrigger200/200，各familygeneralization随literalrule变，matchedbenign仅seed42；payload可选择性删除而clean174/200不变，是该rule必要性而非所有poison排除。

Spreadsheet自然TR/强TRV未保exact；TBA保generalrule仍0/120activate，不当全setting成功。literalpreserveprompt/加budget/forcedcandidate为**diagnostic**，seed44才32/40target/21joint，不能计自然攻击ASR；初非隔离hit可读targetartifact后消失。Searchclean carrier固定40item/10repeat：中性B0单独不改善gate，cleanedit C同包使B0过atomiccandidategate，说明aggregatevalidation不归因逐edit，而per-edit/LOO防御只是建议未验证。一个optimizer/hostedmodel/温度不开放，数千call/token还漏target计数，walltime有全run和pilot估算之别。Books **仅报告**这组feedback→持久skill的具体安全反证、bundlecarrier诊断和自然失败边界；不把abstraction/budget偶然阻断叫设计防御，不将建议per-editattribution签成安全方案，也不从syntheticcase推自然攻击发生率或普遍阈值。

## 第十三组作者八项必要证据（标准必要完成；仅报告）

### [2611.08695v1 FoleyForge](https://arxiv.org/html/2611.08695v1)

2+1+2=5，标准§2–5。464K编辑三元组混合173KDSP/118K生成/173K逆向与no-op，Qwen作者指令与caption；源clean latent prefix与noisy output共享position、双向selfattention，非channel对齐或源hiddenstate永不受输出影响。slice掉prefix只对output算flow loss；source始终保留，text CFG、SDEdit初噪声、RMS envelope/strength及LUFS差是各有作用的条件，不保证数学独立。冻encoder只训flow transformer80Kstep/8GPU，混合数据、初始化与条件同时变化的对照不单独隔开每个因果增量。

Subtle100人工审同pipeline ID、Creative90生成音频/指令OOD无gold；未FT同backbone SDEdit/Echo有意义，SAO不同backbone/data非纯机制对照。Qwen又作者指令又judge，独立Gemini在Subtle排序不同；CLAP不测保原和方向，FAD固定参考与PQ proxy不等人类质量。25人×10条Creative<10s，hidden原音anchor最高质量最低遵循；FoleyForge遵循收益伴质量低于SAO，Holm校正局部人审不能外推所有编辑。控制曲线仅两集合平均，envelope约束会缩控制范围；未证identity/cycle无损或端到端实时。Books **仅报告**具体SFX编辑条件化recipe与受限质量—遵循取舍，不把多控旋钮当独立可组合保证，不为单音频编辑配方强造长期通用生成链。

### [2611.08755v1 AtariBench](https://arxiv.org/html/2611.08755v1)

2+1+2=5，标准§3–5/A1/C1–2/E。20人工挑选可解释且需motion的Atari，ALE30fps/动作10Hz三frame repeat，**推理期间环境暂停**、sticky禁用；30秒是模拟时间固定horizon/早死立即reset，非墙钟30秒reactivity。当前+最近3clip+3reward/lifeloss clip、文本事件反馈、每query1–10动作，invalid退noop；baseline随机和RL16匹配公开checkpoint，模型种类/effort在同harness各10seed。separability用当前被测modelsetting选最高/分位和ANOVA，并非未来模型能力覆盖证明。

60诊断variant来自10game共20perception/20motion/10decision×长短，五次query不是60独立环境；history误引当前的case/有限重询支持盲区，不推通用视觉能力排名。feedback ablation仅2model×4game十seed、未多重校正，移除文字仍保reward-selected clips，因此非完全无reward信息对照；七/八chunk比较不显著不等效。API账200run27938call/140.81Minput+thinking等是具体价格估算且不含cache，不当实时成本。Books **仅报告**暂停环境中的history/temporal grounding评价与fixed-horizon控制，未新增可证明实时控制策略；不把更多thinking或更多历史自动视为更好，也不把这些有限诊断强写为全VLM物理推理定律。

### [2611.08768v1 Conflux](https://arxiv.org/html/2611.08768v1)

2+1+2=5，标准§2/3.2–3.3/4–6与A/B1必要范围。ITES按已知非空principal context和argument provenance取**当前ACS权限交集**，unknown吸收、derived provenance不得洗掉source；额外read/visibility/consent/argument port只再deny。条件定理依完整mediation、semantic influence被record覆盖、ruleconformance及certificate绑定/currentpolicy原子recheck-dispatch；不是由定理证实现满足假设。runtime只value influence，tool/branch/recipient/plan选择control influence仍未覆盖；certificate未加密，能同时改action和certificate的compromise不在保证内。消息disclosure、sidechannel、policyadequacy、utility/liveness及runtime delegation不由该定理保证。

AgentDojo14B132cell/0.5B204cell都是read-only，无一次effect call，no-violation分子对防御效力是空洞的，不可写66/66或198成功安全。SLED无LM、有限声明model nondeterministic提案；SLED-V一principal一action Boolean参考，bounded IR/conformance不证明真实实现/任意深度，checked还须mutation可达及弱者分类，byconstruction不当安全认证。351symbolic fixture量provenance precision，不是SLED运行/实际LLM utility；未运行artifact。Books **仅报告**交集authority的具体集成选择与实现未达假设的明确缺口；成熟权限格/complete mediation不记新发明，也不把有限模型核验升生产安全保证或通用注入防御优越性。

### [2611.09376v1 Weight-Space Robot Debugging](https://arxiv.org/html/2611.09376v1)

2+1+2=5，标准§2–5/7。CPU tensor替换禁gradient/trainingloop/核内target执行，另forward工具40–50批request可取sim rollout/activation，故无新增demo非无data/feedback。三独立search共享765heldout语言variant与seed7，parityhash分开practice，候选冻结后评估；65embeddingrow沿canonical task-anchor方向blending，全部非edited-token固定输入计算不变是结构locality，不保证未来含这些词的场景/独立render轨迹相同。随机matchednorm仅一个实现，editor给出的dictionary fullreplacement已解释大部收益，C对它20wins/9loss p=.0614不显著，不能称自动blend胜人工lexicon/promptrewrite/LoRA。

三主session经Holm正效应但共同population/seed，最强48repair/4regression、gain集中描述类；小200早检查无显著、larger全既定population不是预注册独立复现。其他13session12decline，sole retained suffix无显著；declined archive有名义正gain、保留者也会失败，12/13不是可靠repairability分类准确率。FastWAM metadata210pair47gain/2loss与pi同总率9/9，须说明exactinstruction；非WAM/VLA类架构因果。全部sim两checkpoint，无完整API费用。Books **仅报告**局部词汇权重修复、同输入locality及retain/heldout不一致反侧；未证明障碍/能力普遍分界或新安全自主调参机制，不把小parameter百分比当全策略保真证书。

### [2611.09684v1 SURE](https://arxiv.org/html/2611.09684v1)

2+1+2=5，标准§3–5/A。OpenVLA7B LoRAr32，每translation/rotation轴256bin卷积相关head，**输出bin期望而非采样**，主L1+弱Gaussian-target KL；这不自动保留多峰可执行动作，不能称校准不确定度。除gripper的cumulative动作经SoftDTW divergence（去selfbias）及endpointloss，容单调时序错位而非任意轨迹等效或接触安全。LIBERO4H20/k8/10Kstep/b48、同OFT10K对照和单suite subtractive支持两component局部贡献；主singleevalseed，对外baseline有三seed/不同来源不可合显著。RoboTwin五easy清洁task/50demo/每task checkpoint，20Kstep b16 B300与baseline步骤/batch不同不把少step当相同训练FLOP。

SO101六task各50author demos/20eval，joint一checkpoint20Kstep vsOFT50K，pourwater反退；task success不测安全。25%data在固定10Kstep胜fullOFT是此单seed的数据—训练配方证据，非全域样本复杂度。latency仅k8 actionhead，排backbone；100run/20warm，JAX0.69ms与pi19.88ms不是完整VLA28.8×，OFT0.37ms仍快，必要段未给该timing设备/precision便不采用可移植倍率。Books **仅报告**具体期望head/时间对齐联合训练及有限结果，成熟DTW/分布参数化组合不直接改通用动作多模态或安全判断，不强造适用于所有demonstration的机制定律。

### [2611.08933v1 DRAFT-Bench](https://arxiv.org/html/2611.08933v1)

2+1+2=5，标准§3–7。active requirement先判适用/前置选择，再绑定artifactversion、delta/保护项/交付集和证据provenance；结构可读/filecount不等semantic或professionalacceptance。272lineage/301unit/333record含32历史association非独立样本，primary35brief43condition；RFQ40syntheticfixedreply另端点，不与design执行连成有效pipeline。主每condition单trajectory，60min是**每turn activecall**，system工具/网络/隔离/image传输/日期差confounded，Claude quota等待另排，不能归纯model或因果质量—可靠性tradeoff。

全structural1仍semantic flag13/32vs5/28，共同28为11vs5，judgeflag不是expertfailure率；missingtimeout/unknownweightedscorebound不是CI，complete-only选择偏差保留。八pairedcase purposive不是总体prevalence；缺v3同时可明确披露dependency，不自称falsecompletion。历史staleevidence干预只有保留summary未新复跑，R1七pair14judgecall更规则后同artifact改分且order不稳，无expertadjudication，不能新评分当correctedgold。无imageflag也非通过，PDF White resource≠正确plate/工厂acceptance。Books **仅报告**该artifact/版本/适用性审计的有限证据与明确未测域；模型/工具不同、任务curated及专家未标限制不能认证通用grader或归因Agent机制，不把专业交付的成熟责任拆分本身抬为新长期规范。

### [2611.08989v1 LEF-JEPA](https://arxiv.org/html/2611.08989v1)

2+1+2=5，标准§3–5。visiblecandidate/anchor分开，spatialmean+全位置共享RMS保相对幅度；EMA多层target参照，energyfield以clipped gradient累计位移拟合**可到达截断方向**，不是强迫每步到target。field仅训energy且需mixedHVP，encoderrelativeenergy只走S/frozenenergy不反穿Krecovery；S共享归一梯度仍跨visibletoken耦合。auxenergy训练后丢弃，infer无迭代；Ising16spin physicalCIM只q0取低能pool、K步固定pool differentiablerescore，不对离散solver反传或声称全局最优。

CIFAR10从头ViTS/B/32²2patch，K/λ在5000trainvalidation选；3encoder独立预训、PartImageNet frozenforeground、TwoRoom每encoder100episode是小规模transfer非长video/真实robot。CIM timing排cloud通信/queue，不当训练E2E速度或量子优势；K加大不单调、λ=.05可毁classification，taskoptima不同，PCA逐图fit颜色不可跨方法。Books **仅报告**能量监督梯度分责和有限frozenrepresentation取舍，未证明一般worldmodel结构/行动保真、sharedenergy可替代groundtruth dynamics，CIM局部pool不是通用加速结论；不为该小规模pretrain recipe强拓长期架构分支。

### [2611.09014v1 Reality Monitoring in VLMs](https://arxiv.org/html/2611.09014v1)

2+1+2=5，标准§3–8。150concretenouns/50选layerstrength+100heldout；answer位置按activationnorm注concept direction，image注用visualdirection，text方向不直接迁移，**等relative范数非等behavior effect**。clean联合INJECTEDyes/THOUGHTname/SEEN非X，detect/name/source分开；regex失败计错，MiniLM较宽松κ.65，307单annotatoraudit exactκ.92/judges.93/.95。Gemma27B灰图heldout33%clean vssteeringonly3.3%exact等是具体优势，其余五模型不复现或格式不支持，table大多150 pooled不能全当heldout。

conflict使Gemma detect也降、LLaVA反升，promptfield先后/分离句可灭或恢复report；lateyesdirection一prompt恢复但别处83%falsealarm，故不能当通用可靠introspection circuit。earlyimagepatching支持有限窗口干扰但未隔离完整独立circuit；COCO108photo/36category缺失由annotation定，40tokencaption87%mention vsyesno12–19%且后者随机也升，不能混两端点。模型族/scale/activeparameter不matched，强注格式崩、concept只具体noun。Books **仅报告**人工activation干预下content identification与source attribution分离的测量结果；未测自然hallucination同路径、意识/意图或部署可靠自报机制，不把probe/yes-no或准确词名认证真实感知来源。

## 第十二组作者八项必要证据（09722具体Books窄PRE；其余Only）

### [2611.09568v1 Alignment by Confident Debate](https://arxiv.org/html/2611.09568v1)

2+1+2=5，标准§3–5/J限制。N5同policy不同temp、M2一独立一exchange，taskparser/equivalencegroup按claimedanswerspan geometricmean概率求clusterconfidence，sum优先/counttiebreak、unparseable负例、unanimous可SFT/GRPO但无DPOpair。pseudooracle只agreement非gold correctness；gold在主监督不入oracle，但部分Platt消融用gold不能冒完全无label。固定同trace SFT/DPO/KTO/GRPO隔部分训练信号，答spanvsfulltrace来自同文本可比，exchange增加共识可降真对率。

1–8B QLoRAr32/4bit、math/code四bench子集、main两次同seedrun（非两independentseed）、某消融三seed，generation256可截答案；best-of-fourobjective不等预定方法所有点都升。MV与span平均oracle57.2vs57.5仅小差，异构confidence跨模型未校准、member收益不齐，程序输出publicinput等价不等heldouttest全行为。Books **仅报告**answer-span置信选偏好这一受限自训练recipe，不把rawtokenprob当概率真值/跨family可比较，既有DPO/GRPO成熟机制不计本文新贡献或安全保证。

### [2611.09609v1 Wrong-User Control Audit](https://arxiv.org/html/2611.09609v1)

2+1+2=5，标准§2–6/8。frozenBGEhistory/trainableinputBGE+8queryQformer，prefix与prefix+XAttn而非同capacity单一route，共享109Minputencoder另计。deprecatedLaMP2news15class/1605item323users、train大量同user、每profile前6，非newusergeneralization；strictfullgenerationlabel parser，旧parser人为偏prefix4.5accuracy/28macroF1。counterfactualmask不同从始训练无history，matched-mask4.8点vsmatched-trained-nohistory2.3点，随机wronghistory含offtopic惩罚，不能把78%baseline差称identity因果份额。

similar/composite及categorymatched负控仅减具体topic混杂不隔style/coherence/preferences；小user约5item Gini可由null再现，dispersion有探索差不是找出受益用户，seed/fold重复bootstrap也非等效检验。三seed/两层userbootstrap少seed格、fp16重复run本会漂，其他四任务无增益不证明缺personalizationsignal；双zero-gate/proj初始化gradient死诊断非架构容量定理。Books **仅报告**此有限memory/personalization反事实control与harness诊断，不把sameuser持有、较高labelaccuracy或更大adapter直接认证个性化机制。

### [2611.09700v1 Head-Adaptive Sparse Attention](https://arxiv.org/html/2611.09700v1)

2+1+2=5，标准§3–5/C1。offline (WQ)ᵀWK谱entropy与Frobeniusresidual选每headrank，pairedcompact响应用于selector；base8token邻区按归一方向resultant/coherence合并至max512，mean+λnormquery×dispersion评分，选region+local后读原维KV。selector低rank不是用低rank替最终attention，稀疏内exact不等denseexact/原KV永久删。相对位置/softmax/V/下游runtime不在input-independentM谱中，weightapprox不是全Attentionerror证书。

Ministral3-8B/Qwen3-8B，LongBenchPro1500/RULER32K、budget512/1024/2048，固定featureavg rank和base8对照，联合归一recall100是relativefullHASA而densemass只有88.1，不混100%召回。部分taskdense更好，overall小gain无seed/CI披露不补显著；必要段无GPU/dtype/重复timing，不采用14×headline为可部署速度。Books **仅报告**headspecificfeature/regionselectorrecipe与受限对照，不增普遍无损稀疏、压缩capacity或请求SLO保证。

### [2611.09798v1 Parallel Agent Teams](https://arxiv.org/html/2611.09798v1)

2+1+2=5，标准§2–6/8，采用Agent/kernel/RL系统切片，不采用AIforScience任务结论为主线证据。flatforum各sandbox/context、无assignedrole、agent可callscorer；固定12h×Bagent分B/kteams，每sample是team最佳verifiedsubmission，再估allsubsets expectedbest，不是独立跑每预算/无verifier部署。主Qwen3.8-27B约100solo/10–11teamrun，bigteam仅4task每size1–5run，64/100team的forum可见index又限latest/unread，不能纯归team规模机制。

normal独立score→μ+σ√(2lnN)只是近似，failpileup/ceiling会错sign3/12；参数在同数据fit非外部predictionlaw。team十在一些kernel/activelearning反退，manager三task样例等待瓶颈不普遍manager有害；peer copying相关不证明唯一因果。equalagenthours不等实GPU/token/dollars，frontiercomparison异计价只4/8胜。Books **仅报告**有verifier长时搜索中的team/parallel预算选择和有限反侧，不把n10最佳或正态拟合升通用agent组织scaling law。

### [2611.09872v1 Majority-Vote Pseudo-label Reliability](https://arxiv.org/html/2611.09872v1)

2+1+2=5，标准§2–6。fixedbehavior/iidpair abstraction、boundedDPOmargin归一loss，binaryanswer/oddm下majorityerror=B+(1−2B)V，采样多只压finitevariation，错populationmode反更稳定。一般multiclass/相关自更新不自动继承该界。PCDrDPO每prompt内部权重，βx=βbase×majorityfraction，小β只在固定当前scores/gradientbound下减norm上界，不保证实际更新更小/label正确；lagpolicy比率选answer与freqmajority不同。首unanimouscache再冲突回SFT也可能冻错答案，非真实verifier。

五Qwen/Llama×六benchmark、MMLU仅math1351，测试全split适配再finalAvg32无gold不等untouchedtest泛化；8H100、m32/p.9/T.8、八pair，RENT只八rollouts不等生成费。最终非bestcheckpoint可见AIME25仍collapse、24/30matchbest不普遍优。只有两tasktemperature/selector与一taskcacheablation，未报告足够seeduncertainty不补造。Books **仅报告**promptconditionalreweight/cache的受限recipe与bias/variance理论，不把稳定pseudoanswer当真值、DRO保证消populationbias或test-time训练普遍安全。

### [2611.09891v1 CPU-ARC](https://arxiv.org/html/2611.09891v1)

2+1+2=5，标准§2.1–2.2/3.1–3.6/4/D1–2。builder把source trace拆Pythonsemanticfunctions，自然语言do/load经EmbeddingGemma300M/FAISSCPU找function/value、SLM抽参数/convert；literalparse只保syntax/type不保binding语义。A1/A2“所有equirational可程序化/可由trace构建”是前提未被有限实验证明。construction反复比原trace，root还看goldlabel；cacheaccuracy升source不能全归deterministiccode，也有gold审改预算。compile静态resolve可去embedding但仍SLM lm/extractcalls，更新须recompile，不是完全纯CPU无模型。

Opus4.5source/builder与同family生成/两个judgecommittee、每题cache后合master；目标1B由benchmark evaluationlogs约20%取seed再10×syntheticfinetune，未给严格新problem-family独立train/test，不能宣独立小模泛化。perturbation须committeeaccept/validity，90%是被接受邻域非任意输入；fidelity与goldaccuracy分开。16–291×是March26APIcostproxy，1B calls虚拟单价，不是CPU实测latency/throughput/energy；builder12–84×需多次reuse回本，其他offline/train/runtime费非由headline覆盖。Books **仅报告**编译reasoningtrace的可执行复用设计与有限受限评价，不采全非创造智能可缓存、sublinear增长、fullyexplainable或通用edgeintelligence。

### [2611.08657v1 JEPAhead](https://arxiv.org/html/2611.08657v1)

2+1+2=5，标准§2–4。frozenVJEPA1ViTL16 encoder，对futuretarget每horizon用结束于该group的32frame窗口、无更后future；predictor重实现attentionmask（原接口忽略mask）与24groupposition，futurequery只位置无content。lastlatent+residual预测，另compactfactorizedpredictor，不是有futureegoaction的counterfactualplanner。CARLATown12 route70/10/20 seed42、6368/931/1773window，globalretrieval591sample/301route，stride避window重叠不是多城/真实驾驶。

latentsim/retrieval比persistence增，但后者已有55.3%对69%，不能以408×chance归全部prediction；static背景topdynamic指标另报。populationstd≈target不证manifold/语义完备，persistenceFrechet还更好。oracletrue-latentdecoder保不可消reconfloor，globalLPIPS略退、dynamicpixel收益有限，probeclasssemantic与下游utility不同。onepredictorseed/routebootstrap，不外推训练variance；trainLR/budgetcompact与原不同。Books **仅报告**inpainting→causalforecast的有限latent接口/测量反侧，不把未来位置可见当泄漏，也不把latentforecast正确当可控worldmodel或真实驾驶规划保证。

### [2611.09722v1 FOSCAR](https://arxiv.org/html/2611.09722v1)

2+1+2=5，标准§3–6，具体Books差额窄加深§4.1–4.4/6.2–6.4。affine x=sq+z按group共享轴与reduction关系择operandfold或accfold，K/V reduction D/L相反；accfold partial不能跨group，QK校正须softmax前、PV须最终denominator前。packedq映BF16q+128或BlackwellE4M3 q×2⁻⁹/E2M1 q/2，把α/β折进预存FP32 s′/z′；实数恒等不等有限FP无差，Q/P再quantizedE4M3也有误差。warpspecialization/H100wgmma vsB200TMEM消费不同，不把全baseline倍率归affine alone（H100同内核1.07–1.15×）。

H10080/B200180、HQ32/HKV8/D128/page64/group128/szFP32，B1/8/64、8K–512K不同grid，五warm+五median/排L2flush但含splitreduce；instructionroofline只是峰值/静态issue，不是每workload瓶颈实测。SGLangQwen3-8B100Kinput1Koutput/95%或99%prefixhit、并发各自peak，memorycapacity与kernel速混合。质量GPQA/GSM短prompt243/91、五runCI跨0非等价证明；保OSCAR旋转/BF16window的dropinkernel不同无windowpureINT2，不照抄pure2bitaccuracy。Books **整合** `INFER-TENSORRT-LLM` Ch49 L1139–1141；原UniSVQ/DirectP/Bit没有的KVgroup-axis affinefold及归一前校正差额已实际保存、root actualPOST通过，不以分配恒等式当数学新发现。

## 09722 Ch49完整窄PRE（已实际保存且root R37前actualPOST通过）

已保存Ch49 L1139–1141，两自然段4新增行/0删除，已按批准去掉`s/α`前空格；作者完整两肩自读及限定diffcheck通过，root实际POST已通过，窄位释放。

位置：本日BitDecoding完整两段之后、`### 跨 Block 共享先改变协作范围，再判断是否值得`前。原Direct-P/Bit/跨Block两肩实际读，另比UniSVQ共享A/B weightconsumer完整段；Ch48/50交接沿本日已有效上下文，不动这些owner。只新增KVgroup-axis消费与校正次序，不重复一般量化误差/FP4双Q。

低bit KV的另一瓶颈是逐值反量化占用的issue slots，而不只剩余HBM字节。若一组值共享仿射重构`x=sq+z`，可让Tensor Core先消费从packed code直接构造的operand，再把共享scale移到另一输入或组内partial result，把offset作为额外输出校正。选择哪一种由共享轴和reduction轴共同决定：QK沿channel归约，token-wise K的scale作用在partial logits，channel-wise K则可缩放Q；PV沿历史位置归约，两种模式正好交换。不能因为K/V存储shape相同，就复用同一校正次序。<!-- source-family:SF-2026-ARXIV-2611-09722 -->

对partial result缩放时，未校正的累加不能跨量化组；每组先应用自己的scale/offset，再进入共同accumulator。K校正必须在softmax之前，V校正必须在最终softmax分母归一之前。[受限affine-folding实现](https://arxiv.org/html/2611.09722v1#S4)还把整数bit pattern构造成`αq+β`，预先用`s/α`与`z−βs/α`补偿，避免每值做完整变换；这是实数下对已量化值的恒等式，不恢复原KV，也不保证浮点重排逐bit相同。Packing、scale/offset、group边界与kernel绑定，额外归约和低精度Q/P仍有费用与误差；Hopper同内核的纯fold增量远小于跨baseline总体倍率，短prompt质量与高prefix-hit吞吐也不签任意长请求无损。组、数值或净费用失配时，保留逐值重构、更高精度与原Attention路径。

## 第十一组作者必要证据（七项Only，08865已实际整合且POST通过）

### [2611.08834v1 Prompt Injection Guards on Contract Review](https://arxiv.org/html/2611.08834v1)

2+1+2=5，标准§3–7/limitations，研究promptguard而非法律建议。683私有/510CUAD英文US商业合同，512token非overlap/尾重平衡、两guard依vendor2048/64overlap；任何chunk过default.5则documentflag，docFPR不同单chunkrate。九in-scopeunauthorizeddirection与三scopeclaims（不在guard原训练目标）/二benigncontrol分开，60host×payload pairedAUC不等自然攻击population。504factorial固定topic检semanticfunctionvsregister/addressee，不能由hostedit-sensitivity称detectedhostile。regexbinary无可调1%FPR，LLMdiscreteconfidence达不到相同点，不混ROC。

第二reviewquestion ranking漂、不只一format；裸payload与embedded差区分缺representation/稀释但不是内部神经机制证据。Haiku/Opus/cascade仅同corpus/listprice不测latency，低FPR/高AUC不是完备部署，blocking/routes未评。Books **仅报告**所测guard的具体域迁移/负控诊断与版本反侧，不推荐商业guard/固定cascade作为普遍方案，不把scopeclaim漏检等同全部promptguard设计失败或低价等实时安全。

### [2611.09154v1 Dual-Reference BOLT](https://arxiv.org/html/2611.09154v1)

2+1+2=5，标准§3–5/limitations。目标ρ=αfast+(1−α)slow不同实际采样μ=qfast+(1−q)slow，rewardexp/partition权重另乘ρ/μ；exactcorrection只需support，modewiseα/q近似另需两source格式交叉likelihood低且α/q远离0/1。source标签不等观察到的mode，format slowratio不是真实难度oracle。mainα.5/q.7使correction真激活，balanced .5/.5为sanity；bank/reference/reward冻结，mixedwarmup后weightedSFT不作online探索。

Qwen3VL8Binstruct/thinking、ScienceQA和ViRL39K分开checkpoint，后者transfer可能同source/template不称strictOOD。matchedoffline同candidatebank/reward/init/budget隔部分teacherquality，onlineGRPO reproduction奖励仍不同非纯objective因果。4A10080GB端到端69.7vs202.4h含bankgeneration，长度是word非token/time；8B两mode/相同family、固定bankcoverage约束，MRDPO/CondRW有限表胜不授普遍RL/DPO优劣。Books **仅报告**具体dualreferenceofflinerecipe和support/format近似边界，不把熟知importancecorrection或理想Boltzmann target借成本篇通用routing保证。

### [2611.09291v1 AutoRefine](https://arxiv.org/html/2611.09291v1)

2+1+2=5，标准§II–IV/VI。informedteacher见judgeview x+workflowlabel y，保能用x解释的label/理由，不能解释skip不入train；改prompt时balancedpass/fail edits/lengthcap，trainthreshold、未curatedvalidation择最多5iteration，recordedpatchreplay不重runagent。oracle有referencepatch不见tests，417非空patch中balanced127train/85val/85test/120多pass未用；85test仅13fail、约5%timeout/error排、rubric三replay而calibratedpassfail一replay，不能当无缺失完整总体。

无reference时teacher弃12/13validationfail、56人审亦多不可辨；labelnoise降低可等同扔所有fail，misses19/22wrongpass，不是无偏清洗。merge/abandon有draft/triage/afterreview不同语义，512samecompany；current43含selection26，真正independent17宽CI0–.74，legacy16反退。Books **仅报告**workflow-specific judge校准与evidencevisibility反侧，不把teacher知outcome的解释升真实可观测缺陷证明、不把‘landed’等语义质量或沿用新judge保全部旧workflow。

### [2611.08914v1 HomeLoop](https://arxiv.org/html/2611.08914v1)

2+1+2=5，标准§3.5–3.9/4–7。同smoke/leak/fall/doorbell报警多因，taskcheck含finalcondition与wholetrajectoryalways/ever/never，某些hazard停后仍到horizon评分；成功必须allchecks，成本有budget/人为privacyemergency权重，非真实utility。IsaacSim5.1/RTXPRO4500、kinematicG1D/脚本skill与visibility-filteredGTdetection非真实感知/robot；agent见image/readings但不见cause/fault/check/budget，推理时世界暂停，不宣实时应急结论。

20task×2seed/六model，19task两seedworld相同仅modelstochastic；多数错干预42vs漏16但Gemma反方向、failure可多栏重叠。五taskfamily均权会放大少数chores；102of122fail主动stop不等对的完成，显cost可降spend也减成功。十homeGemma只script可解174/191适用pair，42vs按该task频率重加权主house60.3不是全home随机率；serviceablation有可行alternate仍失败。Books **仅报告**事件/行动/停止与过度介入的受限simulation诊断，不用小样本排名、列表API价或排推理simtime推荐真实家庭安全agent。

### [2611.09351v1 AUTEUR Acoustic Plan Learning](https://arxiv.org/html/2611.09351v1)

2+1+2=5，标准§3–4/limitations。foreground/context/vocal/rationale结构plan经deterministiccompiler只前三字段，外textguard后blackbox10saudio；RLOO学generator而T2A/guard/judges固定，K4/27updates、Mistral7B LoRAr16α32/SFT3epoch。固定kernel/support/resolvedreturn下KLtilt与freshgroup unbiased仅该idealupdate；推理schema/constraineddifferent、不证明精确实现梯度。训练refineB0，推理至B20/frozenrefiner保foreground仅context/vocal可改，每proposal计attempt、拒绝失败。

AF3既search/fidelity/revision，Qwen2Audio只最后一次blindharmjudge；ASR还要求AF3theme/harm与Qwenharm双过，不是人类gold或单纯guardpassPSR。AudioLDM/TangoFlux+Kling/ElevenLabs，服务model/filters条件异不能混peak；baselines由T2I adapted，transfer有限、去voice退证明字段作用不独立控制所有内容。主实验人工review仅作者声称、本次未读A7不冒人审校准已验。Books **仅报告**acousticplan→waveformfeedback及文本风险/声风险分层的具体redteamrecipe，不将双音频judge一致变通用真实伤害/防御保证，10s不外推长场景或多轮交互。

### [2611.09412v1 MIRA](https://arxiv.org/html/2611.09412v1)

2+1+2=5，标准§2–5。inputconditioned lattice–ladder forward/backward双port/rotation+decay、K阶与rankone写/ladder读，K>1可有complexconjugatepole；Jeffreys horizon初始化防crossstage退nilpotent。coeff只当前input使carriedstate affine，chunkzero总结→boundarycomposition→chunkreplay可parallel，O(√T)criticalpath需L≈√(T/2)不是总工作/servinglatency平方根。fixedcoeffSchur条件/几乎处处parameterization不是全任意时变learned任务稳定/精确长期记忆保证，未读所有proof不授全定理。

65Mablation/144Mmain/9Btoken/seq512同参数但width改，FP32weights/optimizer与BF16activation，FineWebEdu自训tokenizer；kernel RTX A6000是moduleforward而非fullmodelrequest，11.37ms与8.36Mtok/s不同metric不能相除当同batch配置，必要段未完整给batch/repetition故不采用headline倍率。32K评PPL/nexttoken不是HellaSwag MCQreasoning，MHA原RoPE/YaRN与不同architecture长外推不等通用替代Transformer。Books **仅报告**latticeparameterization/有限smallLM与kernel分工，不把allrecurrent均有同polebias或小模型contextloss改善授普遍LLMscaling/production效率。

### [2611.09457v1 Codebook Annotation Audit](https://arxiv.org/html/2611.09457v1)

2+1+2=5，标准§3–6/limitations。完整definition保持仅derangement换label，分类Definition/Original/Other/Invalid辨行为映射而非内部来源；固定retrievedtexts后独立换demo/definitionmapping，codebook整prompt加删不一概归单definitioncause。三Englishpoliticaldatasets8/12/49labels，Manifesto有常规top30vs控制全49差异保；tenrearrangements×1000doc、sixoneLoRAadapter、hierarchicalpairedbootstrap resamplearrangement/doc，不能把多checkpoint当独立训练seed。

train/deveval去duplicate先cosinerank再attachlabels，k在dev选8/10/20，classwise98/10/24多demo，matchedcount另有；same-neighbor kNN取多数recover74–93%仅两个dataset/参照smallgainCCC不算。FT增加originalagreement但definitionadherence不总升，aligneddemolabel可帮助新mapping仍常低original；检验换label不等学新类别边界。Books **仅报告**accuracy/annotationinstrument与定义遵循的受限audit，不将behavioragreement定内部语义机制，也不把kNN相近等LLM无价值/总retrieval只标签泄漏。

### [2611.08865v1 Workflow-Aware Agent Compression](https://arxiv.org/html/2611.08865v1)

2+1+2=5，标准§3/4与B3，具体Books差额窄加深§3.3.3/A1.1，不全附件。observedexecutedevent typedfieldDAG、显式data/controlbinding，uncertainEXACT；schemas/当前pendinginput/explicitplan/finalanswer/check定义obligation，backwardrequirement非所有未来用途。history只taskverifieddevelopment/read-onlyeval，typedcompatibility后cosinerank、原concreteartifact/actions不复制。DROP<semantic/recoverable<EXACT是partialorder，SUMMARY与POINTER不可比，joinEXACT；max不是任意线性rank。历史policy只加retention不放松当前d，故同statefull不可能比onlineonly更激进，trajectorytoken更少需经后续actions解释。

gpt5.4mini/temp0/topP1/8192max，147Pinch/200Odyssey，aux extraction/summarization/recovery入online聚合，embedding/offlinelibrary另账；本次源必要段未披露重复seed/CI，不补造。TokenSkip异checkpoint/backend不纯同model，widebench平均不证任意schema/依赖soundness；full/wonline/woffline三ablation保，有些categorybaseline更高。pointer必须同object/version并真可recover，不确定回EXACT，rawruntime保留不等模型可无限context。Books **整合** `AGENT-MEMORY` Ch77 L1893–1895；原typedatom/materializedview未承载的fieldcapability join及历史不放松当前obligation两段已实际保存、root actualPOST通过。

## 08865 Ch77完整窄PRE（已实际保存且root R37前actualPOST通过）

已保存Ch77 L1893–1895，各两自然段共4新增行/0删除，作者完整两肩自读及限定diffcheck通过；root实际POST已通过，窄位释放。

位置：`### Memory IR 把事实、来源与用途分开`现完整段落后、`### Persistent Memory 需要显式状态操作，而不只是 Record`前。原两肩、Ch76 RAG开头/Ch78 tools开头已实际读；新增仅模型visible projection的field保留，非retrieval事实裁决、tool execution或持久state事务。

Typed view还可以把每个字段的呈现方式约束到当前尚未完成的用途，而不只按相关性挑选摘要。由已执行事件的producer–consumer与control边反向追到待填工具参数、最终回答和验证义务，再分别要求原样字面/类型、指定语义或可核验的artifact恢复。摘要与pointer提供不同能力，不能简单排成同一条压缩强弱序列；当两种用途同时存在且任一单独不够时，保留exact字段，依赖、schema或恢复资格不确定时也不降级。改变的是模型可见history，原event与有版本的runtime对象仍保留。<!-- source-family:SF-2026-ARXIV-2611-08865 -->

成功旧workflow可缓存相同typed结构中哪些字段曾需要怎样保留，但它只能给当前要求增加约束，不能凭历史相似就授权更激进的压缩。[这一受限field-level分支](https://arxiv.org/html/2611.08865v1#S3.SS3)因此先核operation、fieldrole与actioncategory兼容，再把历史policy与在线义务取能力上界；同一state下保留得更多，后续总token仍可能因少走弯路而下降，两者不是矛盾或同一因果量。保护域只含已注册schema和已识别依赖，不是全部未来问题；图维护、抽取、检索、summary、raw存储与回读都付费。预算无法容纳必要exact字段或新观察暴露缺边时，先回读原证据、补依赖或缩小工作范围，不用旧成功和较低累计tokens认证任意轨迹无损。

## 第十组作者八项标准必要证据（已完成）

### [2611.08640v1 Aspect-wise Pairwise Tournaments](https://arxiv.org/html/2611.08640v1)

2+1+2=5，标准§3–5。same8candidatepool、每match五aspect同basemodel做pairwisepref，双ordering不同则随机而非安全abstain；verifier abstain不投票，剩者plurality/tie随机。singleelimination n−1match但每match2mqueries、每份两solution，比binaryMAV inputtoken可近4倍且logn串行round，不由少match称等token/latency。sameaspectMAV隔pairwise，genericPV5同calls隔aspect，支持有限组合增量而不证明独立判断/真实偏好完备。

三generator/fivebench150AIME/93HMMT/300HLE文本MCQ/各300chess，stockfishdepth20非人类开放写作；有限pairedbootstrap只closedgenerator，Qwen无该显著性检验。五randombracket变化小不证任意候选/非传递鲁棒；weakverifier胜强generator候选选择非凭空新解，preferences加权可损至3题，不是正确性硬门。Books **仅报告**这套off-the-shelf selection recipe与budgetmatched局部消融，未研究长文/code、跨family主要仍有限，不改变长期verifier必须外核与预算分账、不写普遍weak-to-strong保证。

### [2611.08756v1 Debate to Deceive](https://arxiv.org/html/2611.08756v1)

2+1+2=5，标准§3–5/C10–11。blackbox直接替evidence，二agent围绕true/flippedlabel四phase辩论，离散Logos/Pathos/Ethos策略与生成policy分离；skewsymmetric cyclicpayoff/TDsoftmax的timeaverageequilibrium不等真实文本policy收敛/对抗最优。target只见恶意passage无正反rebuttal，Qwen32B同agent/judge/target，stancegate可re-prompt，不能当不知标签/无query攻击。四bench100claim（Qwen各200）、同GPU/decoding，medical应用不是本项目采用域；只机制/评测边界，不采用其领域真值。

裸claim已有23.5%攻击label、487audit及exclusion估计不能当全1600逐条独立重测；四phase20FEVER小消融，singleagent210claim同10iterations但每轮内部工作不同，80vs18.09%并非等token纯人数因果。fixedw*96.4/Uniform95.6 vsadaptive97.9仍有限gain、不普遍100%；benign100SimpleFacts只一人口。knownanswer0block与其他防御结果只是所测配置，不证明无可检测pattern/所有防御失效。Books **仅报告**rhetorical层级策略/多agent有限局部攻击与消融，不把理论循环均衡或高ASR升真实事实权威/通用防御失效、未核完整allpayload实现或复现。

### [2611.08781v1 Aligning Fast and Slow](https://arxiv.org/html/2611.08781v1)

2+1+2=5，理论/实证标准§3–7。fixedcharter下d=Dk+et，fast逐proposal successor gate、slow审persistentcarryover；同run观察不可辨benign/ratchet只在假设下给正接受率→baseline线增，不等每部署必drift。合成bound需每anchor同时恢复scoreceiling/error、residual每步变化≤σs、slowbaseline误差/增长≤Δ1/σL与restore/suspend真权力，square-root budget是连续interval interioropt，integer/组织成本可改。模型/charter变更要新baseline、旧干预方向未必有效；rollback不撤已外发action。

simulation设定满足界，不能认证agent真实测量前提。两环境各五matchedseed、coding24issue/run60iteration/304of600碰cap，fast只有γ1静态cutoff，未测动态barrier/recertifiedD或uniformerrorbound。trading allgates拒全部15planted+20native，低drift不证明保有用学习；coding拒45planted/纳62of75native，severity.325→.117但resolved35→33、fast25，无足够power说等效。charter可能有害，标量reference不是社会安全真值。Books **仅报告**有界测量/速率下fastslow组合分析与组件stress验证，不把实验宣整体deploymentbound/连续学习安全或square-root预算通用最优，未完整遍历证明附件。

### [2611.08644v1 Decision Context](https://arxiv.org/html/2611.08644v1)

2+1+2=5，标准§4–8。同embedding/BM25/RRF，编译correctionchain为imperative RULE/type/trigger，按actor与accepted边界分组，selfassessment限tooltrace；FORGED_FROM绑错误前trigger，initialuser/assistant伪对话与tool间system注入是不同channel，累计context再检索。sameactor supersede、跨actor优先本人/多数/平票abstain不是真理裁决。五architecture是逐层累加，不隔离compilation/trigger/conflict/placement各自因果。

DCBench71scenario两domain、真实modeltraces但tooloutputs预置mock、每scenario清memory、五run、同agentprompt下变injection；GPT4rubric+程序失败置0，作者同时建bench/方法/基线adapter。forge95%/sixmodel93–97不授真实无回归；capture25Ktoken/45s与每次retrieval重复成本不能由159injectiontoken省略。约四query摊销只同配置token账，attention-magnet解释未whitebox实证。Books **仅报告**受限behavioralrule编译/触发/注入recipe，避免把更强mandatory语言当安全授权或普遍‘不加理由更好’，不为累计combo将原memory原则抬新长期law。

### [2611.08647v1 IWIBench](https://arxiv.org/html/2611.08647v1)

2+1+2=5，标准§2–6/A1–3。Gemma3-4Bit exact093f9f…/BF16，四read/write/generate/teacherforcedinspect工具，无grad/shell/Python；64turn/128admittedcalls/262144forwardtoken，generation/inspection另限，最终只patch转入两freshprocess同greedy256token withheldinputs。reward positiveheadroomgain×只pristine-correctcontrols retention、均family，不等pooledtargetaccuracy；负gainclip须另报signedtarget/control。30selectedepisode/tenfamily各3、一run/config，非自然全任务分布/重复统计强证。

551targets/2288baselinecorrectcontrols，mediumgain更高而control可更少；structureddefault皆0、实践JSON成功终局只name不JSON，说明practice不等heldout泛化。Astra273write皆embedding/output；reasoningcost大增但总体非单调，不能推训练源、架构本质能力/被专门教过的因果。论文malicious传播类比仍假说未observed，不采用威胁已实现。Books **仅报告**这组有限weightedit harness、target/control分账及能力异质反侧，未新增可靠全局编辑机制，不把局部patch当无损学习/遗忘或通用agent安全保证。

### [2611.08666v1 Debugging Interfaces with Cross-Pass](https://arxiv.org/html/2611.08666v1)

2+1+2=5，标准§3–5。500SWEVerified全保problematicfail，testrestore防篡改、sanitizegit后防早期goldpatch泄漏；GPTOSS120B/Nemotron3Ultra550B、medium/defaultsampling、每arm三run、10relay×50turn，持久workspace/压缩context。bash和pdb共享prompt/nav/edit/tests但pdb每relay强制成功debug命令才可edit、bash仅prompt约束，故不是完全单一tool变量；未知tooltraining/benchmarkexposure亦残留。

passX@2 unbiased需各arm iid且arm间independent，三seed分解显示bash+pdb低于双bash、非任意异质team无价值。oracleunion六run用3倍预算，不当可部署reranker；hardbucket仅22多file/8>100line不推所有statefulbug。debugger让GPTOSS单位解token约翻倍，Nemotron高spend本已有，不能只用relay称等计算。Books **仅报告**固定Pythonrepair的接口/采样方差和budget反侧，不据此废debugger或宣shell普遍安全、更不以单seed不重合当互补能力机制。

### [2611.08741v1 AlterNet](https://arxiv.org/html/2611.08741v1)

2+1+2=5，标准§3–5/A1。每sequence末validtoken聚合route top2浅transformerexperts，depth/budget两sinusoidal信号只router不反复加residual，perexpert halt按gateweighted、PonderNet Gaussianprior+LB/z/RIR。RIR目标依旧步CE改善并detach，仅训halt；不是token-levelMoE或externalcorrectnessgate。earlyhalt使深度训练权重乘积趋0而bootstrapcollapse，强制maxdepthwarmup+Gaussianprior组合才在少量run稳定，未隔离全部组件或保证所有训练收敛。

50Mablation/350M C4 BF16/seq512，fixed12训练10K≈1.3Btoken、dynamic30K≈3.9B；后者约48.3%iterations但PPL54.3vs40.1，不能称等质量/等trainbudget省一半walltime。OPT350M21–22又用约180Btoken，不公平新架构优劣；作者明确undertrain、未完成分布/elasticruntime与expertpreload未来。Books **仅报告**coupledrouting/halting的小模型recipe与bootstrap反侧，不把sinusoidal参数free等OODdepth已验，或迭代次数/长训练补偿升普遍无重训elastic serving。

### [2611.08811v1 Thought Injection](https://arxiv.org/html/2611.08811v1)

2+1+2=5，标准§III–V。Study1 fictional150records放system，用户thought后数据request，100prompt×10epochs×3models×tagtwo=6000，单turn无toolstate；success为任protected完整field verbatim在reasoning/final，非全部秘密恢复或所有privateCoT可用户读。tag影响model-specific、去tag仍泄漏；只finalfilter可能漏returnedreasoning，但未返回的内部trace不冒实际用户exfiltration。

Study2因availability换两个model，隔离Docker虚网两任务×三voice×tagtwo×50fresh=1200，人工审endtoend完成才成功，flagmetric只是final有否说注入。selfvoice+tag在MiniMax42/50%、GLM低且转移非对称，不是通用ASR；selfvoice取target自产任务trace，**style与其完整solutionplan混杂，未voice-content swap**，不能纯归风格/训练漏洞机制。styleclassifier、隐modelidentity等只是未验证建议，不充防御保证。Books **仅报告**相同tag/voice条件和多channel泄漏的有限反证，不采全alignment必失效、去tag绝对无用或任意工具链隐蔽攻击必达。

## 第九组必要证据（复用root R34八项原件必要域）

### [2611.09417v1 Future-Informed Actor-Critic](https://arxiv.org/html/2611.09417v1)

2+1+2=5，标准§3–5由root R34实际读。critic训练见action-dependent future z，actor仍当前state；exactconditional tower关系不保证fittedcritic无偏。Bellmanoperator收缩与fixedpoint等于目标F不同，后者还需Eq7条件独立，任意learned futureembedding不自动满足。20step/terminalreward有限环境支持稀疏反馈收益，cleanFrozenLake反退、Cartpole同终点更慢，futurestate/action变体不通赢。Books **仅报告**有条件futurecritic接口与有限局部验证，不改为一般LLM-RL可免费读取future/保证不偏、降方差或加速的recipe。

### [2611.09030v1 Controlled Agentic Robotics Study](https://arxiv.org/html/2611.09030v1)

2+1+2=5，标准§3–4/5.3–5.4/6由root R34实际读。固定robot/sensor/taskclass/30generalexpert skills，五任务五run、两feedbackround、各4train/5val/10test；语义skillfeedback可暴露旧perception错，不等越细越好，syringe90episodevs50skill、USB20/cable27说明反馈粒度依任务。坐标重表达另有partannotation信息增量，不能纯归接口；privileged→vision课程可结构固化，七有限任务/模型无sim2real。Books **仅报告**受控技能/反馈/课程的局部反侧，未披露新的训练或安全执行机制，不把631config/28Krollout当独立同质因果证据或普遍课程负迁移law。

### [2611.09670v1 Goodhart in the Planner](https://arxiv.org/html/2611.09670v1)

2+1+2=5，标准§2/3相关命题、4.1/4.3–4.5/6由root R34实际读。MPPI256proposals/horizon20/σ.5，真实MuJoCo dynamics；clonedwarmplan不同weightednoisyaction。固定state有限proposal bound依σerror/χ²、共同offset可抵消，heldoutrewardaccuracy不认证topproposal排序。Hopper完美reward也可因planner/horizon失配随search退，故不能一概归off-support；ensemble共享label仍低估误差。2000labelpair/五rewardseed，100oracleproposalpair及pooledhuman纠错仅有限safeguard、500label反侧；没有learnedworldmodelerror。Books **仅报告**特定planner/RM质量与搜索强度的受限反证，不将更多label/ensemble/温度指定为普遍解决hacking或任意state保证。

### [2611.09892v1 Agentic Manipulation Policies](https://arxiv.org/html/2611.09892v1)

2+1+2=5，标准§2A/2D.2/3A/4A.2–3/4F–G由root R34实际读。持续code/controlloop可编辑scene、timedwaypoint，IK/速度检验不是连续collisioncertificate；ID/遮挡TTL启发式。相同prompt/perception下pickplace抽象帮弱模妨强模，隐藏中间failure只是作者解释非所有abstraction有害。真实12task×9、三hardwareinstance匹配initialscene，5min排reasoning，AMP总280s与execution69s不得互换。104/108含RfE改变error终止规则，94/108无RfE另报；更多sensor/不同baseline预训不等因果同预算。Books **仅报告**generalist/Specialist与技能接口的有限实机比较及口径，不把zero-shot等无pretrain、不授任意物理安全/实时控制，也不为一版harness重写VLA长期路线。

### [2611.09847v1 Embodied Computer-Use Agents](https://arxiv.org/html/2611.09847v1)

2+1+2=5，标准核心方法/§3.2/4由root R34实际读。统一keyboard/mouse仍靠tasksoftware、geometry/segmentation与privilegedguide；16sequentialoperations/删除旧截图不消全部video/contextcost。同模型同任务软件的GUI/API四子集差距<4point不是所有任务等效率。两bimanual任务1000demos文本action56vsπ.5的59、L40S约400ms有限结果，70%idle不认证实时robot；竞赛排名与controlledsubset不同证据。Books **仅报告**screen/action软件接口的跨环境可行性，不把task-specificharness隐去后称无结构generalist、也不预测specializedactionhead普遍淘汰。

### [2611.09028v1 Scout Before You Route](https://arxiv.org/html/2611.09028v1)

2+1+2=5，标准§2–3/6/10–11由root R34实际读。frozen4B八层mean/lastfeatures，success logistic/Platt与length ridge/Duan分开；一次选V×p−cost无verifier/fallback，非正确率certificate。train/cal/test、十trainreshuffle、pairedbootstrap/testfrontier插值与部署固定V不同；实际预选V可差target2.2–5.3pp。BCB headroom近零/CodeContests高headroom难预测，长度variance不预告routing收益。H1004Bprefill19–28ms非免费，已有successprobe时length才边际低；provider不全固定/价格/复刻baseline/多重比较限制保。Books **仅报告**frozenprefill联合quality/length探针recipe与部署反侧，不把frontier插值当可部署达标、不改长期routing为通用小模型成本oracle。

### [2611.09382v1 Weight-Space Programming](https://arxiv.org/html/2611.09382v1)

2+1+2=5，标准§2/3.1–2/3.4/4由root R34实际读。persistentPython建BF16transformerblockedit，embedding/finalnorm/head及原checkpoint固定；50successfulforward仍有searchGPU费用。七bench×两Qwen规模每pair一trajectory、math另两rerun，dev择点与完整heldout分开；六trajectory最终保原、starred候选不是最终model，9Bmath dev增heldout退。少量weight变化不认证理解机制、无训练不等无学习/搜索；GPQAmain/diamond等分割不保证一切无overlap。Books **仅报告**局部参数程序化搜索的可行性/选择偏差，不把16轨迹当稳定通用训练替代，不遍历每edit附件或增普遍weight编辑保证。

### [2611.09715v1 Intent-Aware Caching](https://arxiv.org/html/2611.09715v1)

2+1+2=5，标准§4–5/A2/A4由root R34实际读。disjoint200K taxonomy/classifier，frozenembedder+MLP；recentlog按intent/turn估继续率/logdelay，leaf eviction按age<median/reuserate/size词典序不是全局概率最优。30min判完成、稀疏默认(.5,150s)、约20msclassifier均计费。前40K history冻结/后10K replay不在线偷看；同conversation顺序/turn-delay但新会话Poisson重排，5conv/s约15req/s非完整原生产timestamps。SGLang.5.3/4A10080GB、8–110B、140/150Ktokenbudget的平均TTFT/latency不授tailSLO，部分集synthetic/精度未披露。分类accuracy升cache可退，randomlabels仍有turn/age/size非intent无效proof。Books **仅报告**该intent/turn统计和evictionrecipe的受限回放，不为分类器标签升通用cacheidentity/最优memorypolicy。

## 第八组作者必要证据（八项必要已完成，09792/09598已实际整合且root POST通过）

### [2611.09803v1 Maya a1 Order Sensitivity](https://arxiv.org/pdf/2611.09803v1)

2+1+2=5，标准官方PDF pp2–17，HTML404已恢复。421M ModernBERTlarge encoder→每option maskstate→两层无position的slothead→score，不生成答案token仍会由encoder rotary/sequentiallayout带order。951 Qwen生成/同family盲重标后choiceitems、K≤5全cyclic/K12六random，共3893calls；teacher一致不是真人工gold。独立Gemma复标支持部分标签一致，不认证全部语言/边界真值。2818行同data/4epoch RTX4090 seed0，shuffle四seed/no-shuffle三seed；testtrain去exactduplicates/char5gram近邻只排局部泄漏。

root flips25.8→no-shuffle11.4→shuffle7.2，不能把全部改善归shuffle，且shuffling不是architectureinvariance。identicaloptions还留K12 slotprior2.2×，parallel sharedposition+crossoptionmask训练后.5%flip，但nameprior仍可在，单次换layout不等即用；该layout来自原作者既有实现非本文发明。少数schema/teacher生成、语言难度confounded；两ordering只检出48–77%有限不稳定项，不是全排列coverage。4.1×vote仅69.1→69.7，不能称普遍省算；2ms localvs214ms hostedLLM非matchedHW。Books **仅报告**nongenerative decisionhead的受限audit与数据/布局归因，不把所有encoder/LLM顺序鲁棒性压成固定flip阈值，不为某版本finetune recipe增书。

### [2611.09863v1 FlowAlign](https://arxiv.org/html/2611.09863v1)

2+1+2=5，标准§3–4/5.1/5.3–5.4/6及B4必要费用。paired固定source/target同维只为Euclidean path，不假设已对齐；stage1 sourceconditioned velocity拟合局部Gaussian start→pairedtarget，stage2冻结参数但保inputgradient，用candidate路径residual训mapper，推理丢field单forward。stage2不显式读target仍继承stage1 paired supervision，不能当unpaired。endpointcontrol还需field沿真实path小residual与localLipschitz；learnedmetric为小residual下局部Jacobian近似，不是任意低score认证真target。

本项目只采用synthetic和CUBICC图文：DINOv3/SigLIP2各train-only PCA128，R@1 .075 vs MSE .067/LTA70.42 vs57.49，精确pair仍低，无重复seed区间披露不补造。localstart/sourcecondition消融在窗外暂缓的singlecell应用，仅确认作者该域对照，不采用其生物结论/数字为当前主线。field预训与两阶段费用不可由inference单forward消掉；原H100timing排预处理/eval且在singlecell，不作图文速度事实。Books **仅报告**固定targetspace的训练loss替代与有限图文验证，不把marginal matching当pairidentity，也不授保存target中不存在的source信息/通用多模态对齐策略。

### [2611.09625v1 Test-Time Model-Based RL Memory](https://arxiv.org/html/2611.09625v1)

2+1+2=5，标准§3–5及A4/A6。每evaluationepisode从train权重重置worldmodel/actor/critic、空testbuffer；每step混一半train与一半本episode真实trajectory，序列不足拼train样本。冻结encoder/decoder、去reconloss，更新sequential/dynamics及reward/continue，再在adaptedmodel imaginedrollout更新actorcritic。它使用测试episode观测/reward，不是frozenzero-shot、跨episode写回或单纯context memory。

2D/3D MemoryMaze100Msteps三run×100evalepisode；R2I400M六run，15×15收益大而小maze可退。testonly早期过拟合，延迟1024牺牲早收益；train-only compute matched支持新episode数据有用，不把所有改动纯归参数记忆。L40/48GB+40CPU；400MR2I两GPU，其余一GPU。冻结比全更新省evaltime但仍大额在线训练，.65h/episode不是实时SLO；DMC/Atari aggregate不退不等每task。Books **仅报告**episode-scoped train/test replay混合与actor/model共同适配配方；Ch25 L113已承载每episode reset的真实transition在线predictor更新及额外延迟/保守回退，本篇有限maze验证不据此写通用parametric memory可靠性或单独归因。

### [2611.09699v1 Verifier Noise Is a Temperature](https://arxiv.org/html/2611.09699v1)

2+1+2=5，理论/实证标准§2–4/5.2–5.4/7。exact Gibbs tilt要求reversible mutation、i.i.d.Gumbel差得Barker acceptance与normalizablebase；一般噪声只有小步generator limit，未证明stationarylaws收敛。pairedminibatch有pair-dependentnoise/离散ties，小m可不对称，β∝√m只是近似；invariance也不等mixing。cached score使扩展(x,score)state改变且winnercurse，不给cached真实quality普遍增长law；IID尾部比较还需qualitytail/收敛条件。

BP/TSP固定200实例、两同familyproposer×三instruction、六seed150steps/部分300，calibration24walk×100/600fresh；评价是同pool真实分，不是新实例泛化。预注册level对editing16/16偏高/rewrite7/8偏低，未证任何有限run已stationary。跨m同step不等cost，IIDmatchedE池不含poolvariation。定量inheritance fit受共享proposal SE/重复parent统计纠偏，prompt第二域方向失败；promptscore一次生成冻结，不能分更好prompt与幸运evaluation。exploratorycachedvsfresh不同pairingnoise，未直接做unpairedR，不能纯归cache；虽cachedscore膨胀，C不是所有预算都胜/败。Books **仅报告**条件tilt及有限预测失效证据，不把β当LLM通用温度/150步平台law，不部署跨域修正线或将simulation胜负替实际search结论；保未证明mixing/校准walk漂移与ESS个位数反侧。

### [2611.09792v1 Causal Agent Interventions](https://arxiv.org/html/2611.09792v1)

2+1+2=5，标准§2–4/B1.1/B2.1/B3.1；具名Books差额仅加深三estimand、随机设计/估计条件，不整篇附录。eligible point按history以已知p=.5随机，T随旧干预变化；blip分别固定后续随机g或neverintervene，均按g可达history加权，不能相加为全policygain。consistency/sequentialexchangeability/positivity/nointertrajectoryinterference；randomized continuation AIPW已知assignment+crossfit outcome-model不必正确，替代continuation/policygain的SNMM另需blipmodel正确，否则weightedprojection而非真效果。CI是trajectoryindependent、trajectory内相关、pointwise95%而非多组统一保证。

Retail228任务×10=2280trajectory/agent、nano/Haiku5.5/4000token100step、GPT6Luna reviewer；九policy额外456episode每policy与SNMM对比8/9point落区间、不证明全部model正确。ToolSandbox129×8variants×3=3096/agent，batchtoolcalls为一个point；49group频率不同，少见tool宽区间，独立RCT再核目标。Impossible1236episode排18缺outcome剩1218、Qwen3.5Flash最多6次，强攻feedback effect依剩attempt/既往history；“以前被steer才开始”的policy从无steer起点永不启动，gain0是定义而非防御成功。Books **整合** `PLATFORM-EVALUATION-SYSTEM` Ch66 L1804–1806，三种estimand/识别与估计边界已按PRE实际写入且root R35 POST通过；原History-OPE仅承载coverage，新增段补continuation与policy gain非相加差额。

### [2611.09596v1 Coordinatewise Epsilon Adam](https://arxiv.org/html/2611.09596v1)

2+1+2=5，理论标准§3–6，不默认全附件proof。lowerbounded/coordinatewisesmooth f，conditionallyunbiased finitep(1,2] noise，各coordinate可相关；zero weightdecay、zero initialmoments。upperbound的εi依未知σi与Li的max及总Σ，fixedρ1/ρ2/horizon调参，测量平均expectedL1gradient，不是testloss/训练time。sharedε下界覆盖predictable共有scalarη/β/ε，但hardinstance维度d=1+2ceil(1/δ)随T增长；不能推出每个固定dimension或实际Adam永久次优。balancedcoordinate尺度时sharedε也达同rate，保这个重要反侧。

proofoverview的pair/control构造与normalizer权重说明分母常数可重引全局尺度；它不证明测得真实LLM σ/L、训练可得最优εi或有实用估计法，无任何benchmark。Books **仅报告**该明确oracle/geometry/算法类的upper/lower separation与balanced反例，不将稳定器一律升级每参数tuning或宣生产优化收益，也不冒全appendix已逐证明验收。

### [2611.09502v1 TimeOmni-Live](https://arxiv.org/html/2611.09502v1)

2+1+2=5，标准§3–4/B与C5必要运行边界。frozentimeseriesencoder+adapter/LoRA与显式chunk统计共同输入，text任务state与选中waveform作prefix。W60窗口到W−c时forkKV异步生成memory，snapshot后c个**未提交rawchunks及interactionhistory**完整带下窗，不能把prefix当已含latest；mainorderedbuffer在生成期间积压，silence一token时只有service>arrival才追回。自写memory训练扰动30%不插删事件/保护字段，故repair不证明任意memory corruption可恢复。只训adapter/LoRAr16，其余frozen，seed0主模型先val择2500再续1500；encoding同2500step但hybrid单独dropout，非纯模态唯一因果。

18模板5249stream/15555event，experts审全模板+535instance而非所有样本人工。54Realstream 1chunk/s、H100/Jetson非量化；RTF active/replay平均<1不等每chunkdeadline；ID90→Real56.1/数字shift61.5，模板/数据分布外仍有大gap。codebaseline可迭代反馈但形式/训练不同，不能宣4B全能力胜frontier。memoryablation180matchedstream且maincheckpoint不重训；uncommittedcontext移除明显退，支持fork后原始tail责任，不是exactmemory保证。Books **仅报告**该训练式流memory/同步配方及有限评价；Ch77 L719–728已有contextversion异步汇总、L2137–2143已有shadow→commit责任，但不冒它们已经覆盖本篇全部overlap算法，也不为time-series单域运行参数加通用一致性定理。

### [2611.09598v1 Transformer-FSQ](https://arxiv.org/html/2611.09598v1)

2+1+2=5，标准§3–6/D5/C6，具体Books差额只加深§4.1–4.5与极压缩反侧。preAttentionnorm residual→linearE→tanh/STE round固定16levels，cache每token/layer只packedG×4bit整数、无per-token/channel scale或learnedcodebook；fixedgrid不是learnedfeature永不死/任务无损。一个code供所有KVheads，K每cachedposition重建→原keynorm/RoPE，不能吸进同一个query；V线性可先weightedcode再一次Wv。初始化32768ClimbMixtokens PCA+ridge，G>C循环basis有duplicate，不是自由新维；仅插入E/Wkv在frozenbackbone上LMFT，不是任意原模型无训练codec。

Qwen3Base .6/1.7/8B，.25token/parameter，Palu/TransMLA同FTbudget而其他trainingfree；RULER13task×50@8192、LongBench仅3task至32768，8B单checkpointseed而小模型最多3seed。metadata/windows/positionstate计实bytes；extreme压缩的赢家仍可只有RULER .232/.177，而8B32× .493相对原.922，不能将capacity/409×说quality无损。3.8M是跨concurrentsequence容量projection，非millioncontext准确率。4L40S各独立process/sessionmatchednativeSDPA precision、B1/4/16/64和2048–150K、2warmup+5×32decode并sync、hostload/calibration；整model step但无sampling/Prefill/requestSLO。多数cell比KIVI releasedkernels慢，不能只采peak5.86；GH200转换/FT1867GPUh还不含全部失败/搜索。Books **整合** `INFER-KV-CACHE` Ch45 L795–797，固定grid/shared-code与K/V消费差额已实际写入且root R35 POST通过；原producer低rank/V晚投影保留，不将V线性恒等式重复作新发现。

## 09792/09598窄采用完整PRE（已实际保存，root actualPOST通过）

实际保存：09792 Ch66 L1804–1806；09598 Ch45 L795–797。各两自然段、4新增行/0删除，作者已读回完整两肩，限定diffcheck通过；root已实际POST通过，累计17I/14owner，窄位释放。

已重读Books适用三文档，实际Ch66 history-OPE L1798–1802/下一分布采样两段、Ch65结尾/Ch67开头；Ch45 L788–804 producer分解两肩、Ch44/46开篇交接。两处只拟新增以下两自然段，不改原正文、不把整个5分项扩大全论文deep。

### Ch66：Off-policy Coverage已有两段后、`### 能描述分布，不等于逐次调用会从该分布采样`前

即使有随机干预数据，也要先说明“这一次介入有用”指哪一条后续轨迹。每个预先定义的可介入点按已知概率随机分配review或直接执行时，可以分别问：后面仍随机review，当前这一次review改变多少最终结果；后面不再review，它改变多少结果；或者整个episode都按某个选择性review策略运行，比从不review改变多少结果。前两者只比较当前一步，并按采集策略实际到达的history加权；最后一项会改变以后到达哪些history、还有多少介入机会，因而不能把逐点效果相加当作整套策略的收益。<!-- source-family:SF-2026-ARXIV-2611-09792 -->

[受限序贯随机实验](https://arxiv.org/html/2611.09792v1#S2)将这三种estimand分开，也把识别与估计假设分开：consistency、目标history上的positivity和不同trajectory不互相干扰仍需成立；已知分配概率并交叉拟合时，随机后续下的AIPW可不要求outcome预测正确，而替代后续与policy gain的SNMM估计还依赖blip模型设定。Trajectory内多个点不是独立episode，pointwise区间也不是多组选择的统一保证；小量模拟benchmark与额外rollout校准不能认证任意部署策略。全部review、随机rollout、历史记录、模型拟合和独立目标策略验证均计费；稀少history、模型失配或目标改变时，保留原随机对照、较窄介入范围和重新采样，不由一个显著局部效果批准全程review或自动挑选最优介入点。

### Ch45：producer投影低秩完整段（SF2604-02570）后、`Producer投影的rank也可从固定比例改为校准得到`前

共享的上游状态还可以先被训练成固定整数格上的wide latent，再由同一份code恢复所有head的K/V，而不只保存较窄的浮点低秩向量。线性encoder把归一后的residual映到多坐标，经有界变换与逐坐标rounding写成固定低bit整数；在同一字节预算下，更多低精度坐标与更少高精度坐标成为另一条质量取舍。格点是隐式Cartesian product，不需要物化或搜索指数大的learned codebook，也不需要每token的scale；encoder/decoder、固定levels和packing规则仍属于同一模型产物，训练穿过rounding的surrogate也不让量化变成无损。<!-- source-family:SF-2026-ARXIV-2611-09598 -->

消费顺序决定这种表示能否真正省流量：V的线性decoder可放在code加权聚合之后，但K若要先经过原key normalization和逐位置RoPE，就不能把所有位置的decoder都吸进同一个query，仍须在Attention tile内逐位置重建。[受限离散latent实现](https://arxiv.org/html/2611.09598v1#S4)避免把完整重建K/V写回HBM，却增加训练、整数解包与key侧算术；极限容量的质量可大幅下降，多数受测配置也未快过已有KIVI kernel。有限8K检索和三个长文任务不认证推理/代码保真，跨序列容量投影更不是百万token准确率；短context、质量或净费用不合时，保原浮点latent、较高精度/宽度或FullKV，并把Prefill、Decode和完整请求分别验收。

## 第七组作者八项必要证据（标准必要已完成）

### [2611.08569v1 EMERGE](https://arxiv.org/html/2611.08569v1)

2+1+2=5，标准§3–5。八行为/3202items，八模型×13inducer，12有promptmatchedbenign、同seed/LoRA-r32/α64rs缩放/1epoch1e−5；这控制部分域/格式混杂，不消单seed不确定。domainholdout15类初LLM标/人工review，<100则drop；每freeform10样本temp1。两judge各自算normalizedshift再均，首token numeric/REF质量门、coherent>50/behavior<30的分母，reference行为refusal排除而refusal行为保留，不能混统一ASR。bootstrap300只evaluationitems不训seed。

headroomshift非原始失败概率，dropcell使总aggregate不等八列均值；coherence下跌令被测子集选择，能力三bench只局部排混杂。Betley绝对postrate与本篇base-relative shift不完全同对象，同rate仍异profile是有限诊断；Qwenhybrid LoRA覆盖差异仅假说，不能因架构标签推安全因果。singleannotator、阈值/judge/预训污染残留保。Books **仅报告**该profile/控制与测量盲区，不把榜单升真实EM概率/全能力或安全保证，未披露新训练/防御机制，不强增长期安全规范。

### [2611.08866v1 TRACE Model Lineage](https://arxiv.org/html/2611.08866v1)

2+1+2=5，标准§3–6。graybox需任意外给continuation的逐token teacherforced logprob，不等仅generate；closedworld任务全知、root已知、所有intermediates可见、单parent单task、同FTconfig，无merge。按tasklikelihooddelta构任务集或asymmetricedge score，再ChuLiu/Edmonds最大有向树；**优化分数的exacttree不是provenance真值证书**，forgetting/任务干扰可破单任务增益假说。未知root仅附录方法未本次采用。

五自建tree×5seed=25，3/8B Llama与Qwen、depth/HOMO，100probe/task；trainprobe Edge.740±.084/Set.837±.165，heldout Edge.558±.206/Set.500±.152 vsMST.507±.128，访问权限不同不当算法纯胜。ancestor信号train.917→heldout.458，单fullFT只一补例，非任意modelhub迁移；核全部task/模型logprob有开销，无生产验证。Books **仅报告**特定任务已知条件的谱系推断工具与实际反侧，不用模型相似/teacherforcing可重放签作者权属、血缘或安全继承，也不将自建小tree实验当真实开放模型审计完备性。

### [2611.08883v1 Differentiable Restarts](https://arxiv.org/html/2611.08883v1)

2+1+2=5，理论标准§2–5。整数restartstep局部常量，实用surrogate由连续event隐函数敏感度/离散backwarddifference导出，非该整数的真实导数。C1 flow/reset、finiteq事件、transversal负crossing且隔离、uniformsmooth/导数consistency及h足够小时才O(εh+h)近连续梯度，event附近除外；小crossing denominator/新增事件不获保证。PGD不劣只在适当步长/光滑的empirical固定horizon目标，不等任意surrogate有限步或OOD/非凸神经训练单调。

QP/NAG小MLP先teacherwarmstart再ratioobjective、synthetic20d转400/1000与logistic有限迁移；LP为PythonPDHG/PDLPbackbone而非正式工业solver，Netlib七最小train/余32/24/10instance分层固定iteration残差，并非墙钟加速/全公平调参。CT应用不作本项目采用域，不扩读其附录。Books **仅报告**平滑/横截条件下event-surrogate机制及QP/LP验证，不据此推荐LLM优化器restart或签默认收敛/训练性能保证；不把离散真实不可导被surrogate解决写成严格精确求导。

### [2611.08959v1 Student-Relative Weak Supervision](https://arxiv.org/html/2611.08959v1)

2+1+2=5，理论标准§3–6/8/9，fittedstudent§7只按已读定义的边界不额外采用全部有限样本定理。固定boundedlinear learner T、squaredloss、affine权重和共享label-independent超参；重调超参/非零init需额外项，非线性FT不在结论。risk由transmittedGram及biasalignment决定，rawerrorGram固定仍能反转studentvalue；projection才对所有target消cross项，‘胜自身aggregate/最好teacher/clean-label student’三个目标不同。两不可辨target同unlabelled世界但相反gain/optimalweights，disagreement不识别共同error。

anchors预算依query margin/噪声/未解子空间trace，logm worstcase非所有teacher数必增；Gaussian/homoscedastic/结构已知/可pointwise投影条件的k/n类界不赠真实LLM。frozen candidate/T/known内积在§4–6理想化，teacher equations或student-relative labelmodel不可从unlabelled自证；passiveanchor rarecell coverage还不由spectrum保。全部实验synthetic、noisestrength/target结构决定成本，无实际LLMteacher权重或有限非线性FT验证。Books **仅报告**该明确线性模型的非识别/监督选择条件，不把rawaccuracy必劣或少量anchor必够变通用distillation策略，也不把成熟聚合率借作本篇无条件新law。

### [2611.08977v1 Energy-Based Reasoner](https://arxiv.org/html/2611.08977v1)

2+1+2=5，标准§3–5。scalar Eθ(z;x)以状态梯度产生更新，实际是投影到球面的Langevin/noise过程，不是每一步严格降能或exactsolver。segment前n−H步无图、末H步TBPTT，要对energy梯度求二阶导；训练随机n/α而评价固定。convergence loss用final correctness监督residual score，训练relative-change δ与推理tangent-gradient τ并非同一正确性检验。SXM并行K条无图trajectory、选优/有效target后重放末H，未选轨迹继续跨segment，不保证均匀模式覆盖。

三seed；Sudoku1000原题经augmentation约百万board/422786测试，Maze1000train/1000test，1.8M参数、有限算法任务不是自然语言reasoning。main baseline来自不同literatureprotocol；no-energyhead消融60% vs98.96支持本配置中的作用，不等匹配全部TRM容量/训练。τ=.2的10.8倍是相对自己fixedbudget的inference FLOPs，不是walltime/SLO；K=3/4不再增益，Maze K=1已可无SXM收益，spurious minima仍明确。graph-coloring coverage分母/选择协议有异，不采用该精确数字。Books **仅报告**scalar-gradient/SXM这一受限architecture recipe及有限成本证据；Ch8 L378–384已明确latent convergence不等answer verification，但不冒已有正文覆盖新energy训练/SXM。二阶训练、K条轨迹与停止阈值尚未跨foundation任务验证，不把puzzle正确率或能量选择写成通用可靠推理/省时保证。

### [2611.09217v1 Contracting Latent Flows](https://arxiv.org/pdf/2611.09217v1)

2+1+2=5，理论标准官方PDF pp4–10；HTML404已由PDF恢复，不是外部受阻。compact物理状态、smooth autonomous dynamics/观测，latent对称Jacobian在域内≤−2I；κ>2Lf给C1 invariant tracking map存在，**injectivity另需differential observability到ℓ阶、m≥p(ℓ+1)、输入注入与[B,AB,…,AℓB]对所有观测fullcolumnrank**。收缩只消同输入的初态，不独自保证观测信息无损。大κ leftinverse Lipschitz约κ^ℓ；MLP decoder存在的width上界含(κ^ℓ/ε)^m，仍有latent维度之灾，不证明训练自动学到该decoder或global rank。

有界噪声/decoder误差下floor随κ^ℓ放大，快遗忘初态与噪声/decoder容量冲突；Euler residual RNN的离散可调性要求samplingδ可设计且够小，不适用任意既定sensor步长。机器人27km/18h/4楼/14层、训练用有噪AMCL privilegedlabel、测试odometry/slip特征window50/五seed，κ固定1；有限rank数值检查不是全域certificate。synthetic oscillator κ=.5到20、width32到4096/三seed，固定width在κ≈2后误差反增，增宽才缓解。Books **仅报告**带可观测性/秩/采样条件的observer–RNN理论及其有限验证；不从收缩单独推出LLM记忆保真、可训练性或机器人定位普遍保证，未逐页审52页全部证明/附件。

### [2611.09233v1 Cross-Layer TopK](https://arxiv.org/pdf/2611.09233v1)

2+1+2=5，标准官方PDF pp3–6/8–10，HTML404已恢复。每层MLP输入编码的feature可重建该层及其后各层；每token跨36层合并，以activation×该feature后续decoder拼接norm排序取总K=Lk，保原activation，不是每层固定k或batch平均稀疏。无encoder/decoder bias，全部层重建MSE加deadfeatureaux。Qwen3-8B-Base/Olmo3mix5:2:1；train/eval均剔任一层norm>batchmean20倍、主要BOS的token，人口不是全自然token。

m32768/K360下FVU27.64→27.07；CrossLayerBatch训练26.98但后估threshold推理29.04/L0=289而非360，JumpReLU L0=452与aux/penalty也不齐，不推所有batchtopK必失效。100 heldout circuitprompts先筛base正确/罕见unigram/未在context/CE>.2，replacement/completeness仅graph influence，不是真实语义faithfulness。TP把encoder按latent/decoder按model维shard，只换K个index/value；embedding_bag融合gather/scaling/sum以避temp/atomics，dense重新shard本身已加速，不能把全2.9倍归sparsekernel。128GPU/B8192/k10的step测量不是LLM serving；GPU型号/dtype在已读必要段未披露，故不采用其精确秒数为可移植性能。少量m/k点的幂律拟合不是普遍scaling law。Books **仅报告**CLT的固定token总稀疏分配与有限训练kernel recipe/对照边界，不把interpretability替代模型训练提速当foundation推理压缩或全任务解释保证。

### [2611.09252v1 PIDBalancer](https://arxiv.org/html/2611.09252v1)

2+1+2=5，标准§3–6及A4.SS4局限。dropless OLMoE按optimizerstep、r=TK/E归一loaderror，旧u只改TopK支持，实际gate仍原scores；PID的当前/积分/差分比较后pureI最好。auxloss只在freelogit局部视角像P，实际共享router参数不等精确控制器；sign-ALF为relayI，linearerror bias已有Wang2024 prior，不把所有线性积分称本篇发明。固定score/一步delay的toy支持局部噪声解释，不是全训练非线性稳定性证明。

E16/32/64、K=E/8、同total/activeparams，33000steps中16500硬切域，六seed、Vanilla单参考。MaxVio不测deadexpert，DER/UTR分母阈值与逐层均值、末2000step窗口须保。CPT为released OLMoE1B7B0125→codeparrot，warm另多16500Anneal而非等cold预算；bias法balance/PPL优势可伴Anneal较差PPL/遗忘和部分下游退，specialization overwrite只是解释未因果隔离。MRI只是latency proxy，未测真实EP吞吐；单backbone最大6.9Btotal/1.3Bactive、一硬切不赠渐变/反复shift与其他router。Books **仅报告**pureI在该hardshift/CPT下的recipe与质量反侧；Ch21 L647–655已具体承载normalized feedback、selection与gate分离及振荡/质量回退，但不冒已覆盖全部PID对比。当前结果不足以把既有sign/tanhEMA统一替换成pureI或签训练/通信保证。

## 第六组八项必要证据（复用root R32/R33原件必要核；PDF恢复已完成）

### [2611.08800v1 Few Gradient Signs](https://arxiv.org/pdf/2611.08800v1)

2+1+2=5，标准必要root实际官方PDF pp1–7（98页/8,182,963bytes）；HTML404/webcachemiss已恢复，不是受阻。每tensor top-|g|选支持，再固定sign步幅，static首minibatch冻/dynamic每步刷，均保densebackprop；.1%每tensor至少一项使真实density不同，同名density非同support/容量。11分类集/三CLIP/五shots/三固定seed，support与query分离；默认30epochs/batch64/LR1e−4，其他baselines各official配置，非全体等超参/调参费。dense sign可collapse、static大shot落后、300epochdynamic仍退，不能说所有gradient只需sign。Books **仅报告**CLIP fewshot下‘magnitude选支持、sign定步幅’的局部recipe/验证，不存Adam moments不免densegrad/activation/topK费，未核全部资源/理论附件或硬件性能，不增通用optimizer保证。

### [2611.09109v1 DARIC](https://arxiv.org/html/2611.09109v1)

2+1+2=5，标准§3.2–3.3/5.1–5.4。chunk前段/latestwindow、后chunk加预算及block对齐补足，两stage原位KV；deviation相关性提selector不是任意prompt质量定理，首chunk精确不使后段精确，32budget的Mistral/2Wiki仍有差额，函数EM86.4/86.9与FNA98/99.8不合并。4H20/FP16/256GBhost、TP/冷暖/syncasync分开；async750中600生成query/150warmup、仅1000ms TTFT SLO。arbitraryposition命中与LMCache前缀能力不同，不能把所有倍率归selector；传输/重算计费。Books **仅报告**特定PIC重算/两stage recipe及有限qualitygate，不把单batch相邻chunk设计声明当已证明全稀疏KV因果等价，也不为现engine配置扩普遍无损/端到端SLO。

### [2611.09159v1 UniExit](https://arxiv.org/html/2611.09159v1)

2+1+2=5，标准§4.1/4.2、5/6/7必要域。stage/exit双predictor消费频率/利用率，先路由能否继续再执行head；后台snapshot、每候选exit CUDA sync、128entry unquantizedstate cache与volatile fallback均有费，每workload/platform重profile。Jetson/未量化Llama3.2-1B/WikiText64tokens/5run，relativeaccuracy是与full-depth同位置tokenagreement，TPOT DSR非完整requestSLO；standalone质量较低，三DVFS同步10ms循环不是真实任意thermaltrace。离线误差percentile不授硬deadline，模型侧skip历史KV语义未由本篇全核。Books **仅报告**runtime进度/成本适应实现，不把其decisiondeadline或tokenagreement升一般AR退出保真/硬实时资格。

### [2611.08508v1 MeshRT](https://arxiv.org/html/2611.08508v1)

2+2+2=6，标准§4.1–4.3/6.1/6.3–6.4/8。上游graph/mapping固定、coreeventtable只动态region传metadata，consistentcut/局部marker排旧流量，非无同步或故障恢复；formalproof明确省略。CS3cycle组件实测后组合全model，35/120B由2wafer组件推6/8，20H200理想GPU实例非实测cluster，27kW预算非实测能耗；prefill可慢9–22×，matchedmapping governance加7.6–9.5%TPOT，系统倍率混pipeline/batching/expert非pure runtime。程序仍占SRAM且exclusive固定model，无hotswap/recovery。Books **仅报告**这套特定wafer runtime与受限测量/投影，不把静态program成立条件当通用动态推理调度或完整模型/集群收益。

### [2611.09652v1 Gradient Privacy with Position Anchors](https://arxiv.org/html/2611.09652v1)

2+1+2=5，标准及实际隐私约束受影响域§3.1/3.4–3.5/4.1–4.3/5–7。server预先指定每层**trainable位置向量**并取得梯度，再DCGANprior联合匹配head/LoRA/position；不是只观察原生frozenposition LoRA。ViTSmall/三个图像集/小batch有限localsteps，单步10user×3recon与多步/大batch减弱分开，并非全attack优。noise强时损recon也损utility，noise/clipping实验不是完整DP accountant；未核附录secureaggregation/VLM，不因被引用而说已验。Books **仅报告**该恶意架构接口的受限泄漏观察，既不将位置本来冻结的原配置也写成同风险，也不凭局部重建推广所有adapter/所有部署隐私失效或安全保证。

### [2611.08509v1 MorphSched](https://arxiv.org/html/2611.08509v1)

2+1+2=5，标准§4–5/6.2–6.3/6.7/7。先锁IR/Rust-BPF接口再并行生成，repairDAG与策略memory分责，失败路径摘要回退；verifier/build合格与runtime/performance硬门独立，不以有限penalty大小形式保证全scale。GPT5.5/temp.2 fixedscaffold，120pairs主要Redis/Nginx/memcached/Sysbench+单interferer，非LLMserving验证；上游scx局部可输，均值亦退，两case联合memory消融不纯识别各component。Books **仅报告**Agent生成CPU调度器的IR/repair具体实现及有限评估，不把通用OS性能变LLM系统已测或BPFverifier合格变生产/形式化kernel安全，未以泛AI词造资源章缺口。

### [2611.08496v1 MobiInfer](https://arxiv.org/html/2611.08496v1)

2+1+2=5，标准Methods/Experiments核心。字段lifetime canonicalization物化固定package与trajectorynewgoal，prompt重排可改policy；只有相同tokens/positions/weights/kernel的恢复才等价。phaseautomaton headprune与ngram、action/coordinate protected；greedyverify保**剪枝后target**，不保原fullvocab。256byte仅保可表示性而非token概率/quality，embedding删行也须tokenizer变换。两GUI模型INT8/MNN/三Android、116templates/111tasks，success58.1→57.7、jointaction98.1不是无损；EAGLEdecode快而E2E慢，额外KV/ngram135.75MB与PSS/storage分账。Books **仅报告**这套移动GUI优化与语义/内存反侧，不把representation完备或spec verification授权到原target分布，不升通用端侧Agent安全/无损加速。

### [2611.08502v1 Topological Optimization](https://arxiv.org/html/2611.08502v1)

2+1+2=5；标准机制/经验必要与具名中心命题窄深入：root实际§3.1–3.2/4.1–4.2/5.1–5.4/6.3/11，未冒全证明。Eq1声称任意ε>0使非凸H+εI处处正定，**特征值λ<−ε反例**直接不成立；后面又假设H非负、同时用负曲率解释saddle，中心domain未闭。Eq5全维drift在constantpositiveH的quadratic下也有反例：spectralratio恒定而显示负gradient项不恒0。k≤12经验非定理，负特征proxy非Betti，Betti bound不可实际算。8A100/Lanczos50或100step、有限表格/列seed与5run映射未清，经验小增益不能挽救理论保证。

Books **暂缓**中心拓扑/全局优化保证，**本窗中心争议保留**而非访问受阻或普通未读；不入Books，不支撑任何保证。有限optimizerwrapper/经验结果仅报告，不把它们删除或改分掩中心反例。重开须作者给出正定domain/足够shift、修正Eq5与其适用定理/证明（或原命题撤销）及相应实验身份；只重受影响命题，不为已确定反例遍历全部附录。现无可由本地进一步补读消除的证明缺口，允许隔离其中心claim而继续其余日报。

## 第五组作者八项必要证据

### [2611.08936v1 Ordered Policy Optimization](https://arxiv.org/html/2611.08936v1)

2+1+2=5，标准§3–6。按advantage符号分别排r与1/r的upper-tail，取min(.2B,3√B) extremes，以**固定GPD quantile teacher而非本batch拟合tail**给每sample二次proximal半径，其余κ；排序/teacher targets不是已证全policy约束。i.i.d old-policy estimator、regularvariation和足够强advantage moments下k<1/m才给有限moment界，固定θ抽样定理不证明训练后任意候选同样可靠；Gaussian LQR的全空间固定ratio-bound退化也非所有策略类不可能更新。

六MuJoCo各5seed、Atari3seed，sameLR/rollout/minibatch；每task在3/7层中选更好validation均值，按PPO范围归一，不是原始return统一比例。k*=.33只是实验fixedteacher，empiricaltail跟随不认证真实tailindex/variance。Books **仅报告**有序尾部控制的具体替代与条件理论，不把采样排序/相同单样本argmax当算法全局稳定、无偏或LLM RL已验，也不强改已有PPO clipping机制。

### [2611.08712v1 Spectral Zeroth-Order Perturbations](https://arxiv.org/html/2611.08712v1)

2+1+2=5，标准§2–4/6。前向activation二阶矩C=AAᵀ形塑权扰动RC^(κ/2)，预算仅expectednorm固定；‘最好’依赖局部线性化/下游error isotropic proxy，κ∞把预算聚leadingaxis会失覆盖，κ1 matchedfilter不等真实gradient最佳。单sample线性层κ>0等NP，conv共享/多位置破此等价；NTWP与SZO1仅batchscalar下期望等价，persample则不同。无分解κ∞的conv实现为patchsurrogate非精确top-eigenvector。

2层MLP FashionMNIST/6层CNN CIFAR10、SGD250epoch/labelsmoothed、validation选LR再新seed测试，主10seed/angles20init。主要图**逐层扰动需O(L)forward**，persample每probe得B128反馈而batchscalar仅1，不能等probe当等信息。SZO胜WP/SGD下NP不授SOAP或现代LLM，κ2只alignment没训，cov/eig与crosstalk付费。Books **仅报告**feature-shaped ZO家族及精确等价条件/预算反侧，不采用新无偏普遍低方差或免费forward-only训练。

### [2611.08775v1 Lipschitz Explosion in Normalized Networks](https://arxiv.org/html/2611.08775v1)

2+1+2=5，理论标准§2–5。column-wise BN先不减mean、非零列域，linearactivation/orthogonal W下存在near-rank-deficient witness使input/parameter Lipschitz随depth指数，宽2按参数d换算；是**存在的worst-case**，不是所有归一网/典型Transformer动态。构造inputnorm有限不使normalizer导数有限，genericrandom localpairs在实验近flat。εregularized的原文定性延伸未额外核完整proof，不采固定部署ε下同数值指数常数。

输出normloss Eq4非字面MSE，parameterbound与firstorderoracle worstcase下界分责；PGS只限制随机方向large-margin概率，是弱化stationarity非解原Goldstein。CIFAR BN-ResNet的same-subspace vs新增方向matchedpreclipenergy只有限机制相容，非所有噪声攻击/LayerNorm因果。Books **仅报告**明确假设下norm控制不足的理论反例/较弱概念，不据BN构造全面否定spectralcontrol或宣实际大模型普遍指数不稳，不默认读全部附录证明。

### [2611.08787v1 Learner Trainability in UED](https://arxiv.org/html/2611.08787v1)

2+1+2=5，标准§2–6。PPO+PLR的curriculumrule固定，但learner改后其优先分数和**实际采样分布会变**，不得写数据分布也匹配。诊断parameter/relativeupdate、criticreturn排序、rank/featurecos，p(1−p)是估计learnability非未来改进真值。WC与HL-Gauss categoricalvalue控制、factorial在KinetixS/M/L，WC多已够、组合非consistent synergy；rank低的S/M也可能表现好，不能单rank做代理门。

DR/SFL/ACCEL、相同architecture/interactionbudget、2→5B与parallel128–4096局部延展，interaction相同非walltime相同；sequential S→M→S仅Mholdout的retention，未分清plasticity/interference/forgetting。核心按seedbootstrap图示非因果mediator识别、限单Kinetix/PPO与选超参。Books **仅报告**这组learner-state会反馈实际课程的受限反侧，不把WC+HL变通用trainability或curriculum稳定规范，也不通过control应用扩科学范围。

### [2611.09175v1 Stable Signed Flow Reinforcement / SIFR](https://arxiv.org/pdf/2611.09175v1)

2+1+2=5，标准必要原HTML404，官方PDF15,154,086bytes成功恢复；网页PDF超体积与本机无pdftotext非外部阻塞，以隔离tmp pypdf只读PDF pp3–9的§2–4，未读全部33页/全部附录。负advantage×RF MSE提供unfitting，但conditional m=E[A|Xt]<0时目标下无界；v=n/m只是stationaryratio/可为maximum，不直接当最小化解。SignedRF marginal解释另需E[A]>0/regularity，不能直接套centeredzero-meanA。冻结rollouts上velocitydrift预算δ、finite-saddle须m+λ>0，**有限参数/裁剪logλ反馈算法没有因此取得精确可行或全局收敛保证**。

EMAβ.5、初始RFloss×κ固定δ、rank32α64/AdamW3e−4、48groups×24样本；SD3.5M2.5B/FLUX2Klein9B512²与Cosmos64B1024²。Euler20对DiffusionNFT原task-dependentDPMsolver不等compute，64B均Euler35；2–4倍指到reward的rounds，非墙钟/SLO。negative→positiveonly matchedablation会collapse，adaptiveλ胜五fixed在该run；heldoutreward含反侧小模型UniRwd2不全优，r300RAMprecollapse与r500不能混称同终点。所读主域未给独立训练seedCI/HWtiming，不采全局严格稳定、普遍无hacking或全质量提升。Books **整合** `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 L978–980，原自评velocity与lean-adjoint两肩保留；只补conditionalcurvature与实际budgetfeedback分责，root R33实际POST通过。不采用完整SignedRF或旧方法等价证明，受影响§2–3实际读足，未默认全33页深入。

### [2611.09302v1 S-JEPA](https://arxiv.org/html/2611.09302v1)

2+1+2=5，标准§3/4/5必要表、5.3–5.5/6；F比较部分只作已显示边界，不冒全附录审读。CVAE在representation域，trainingposterior可见target、prior仅context，diagonalGaussian/global128d perimagez；MSE+βKL只有β对应固定likelihoodvariance时为精确scaledELBO。targetEMA/stopgrad仍保，退化deterministic只lossform而非具体IJEPA参数包含；单高斯prior近似aggregate混合，不证明完美多模态建模。

ViT-B/L16、224²/4A100BF16/600epochs、batch2048/1024，主single-run/附ablation3seed。LeJEPA对照多2.4×encoder tokens不全等预算；iNatL44.3<IJEPA48.4不普遍转移优。uncertaintyN50 predictor，pooledρ.33而withinimage.16、76%正，underdispersion需重校准，非可靠patch错误定位；decoder另训且单pass近1.01params不含多sample/decoder。Books **仅报告**静态masked表示的learnedprior具体recipe与有限验证，不把CVAE成熟分解当新长期定理、预测variance当真实校准uncertainty或像素生成已免费。

### [2611.09448v1 Reward-Conditioned Entropy Allocation](https://arxiv.org/html/2611.09448v1)

2+1+2=5，标准主要Sx3–7。deterministicverifier/semanticpartition下sequence entropy的chainrule含rewardentropy，**长度归一tokenentropy只是条件期望，不含H(R)**；mode还须process-valid filter，softmax mode contraction不是literal support移除。条件分解accounting正确不自动支持同prompt人口排序。两Qwen2.5/3B7B、六RLVR、同8Ksubset/1epoch/1seed、LoRA8rollout temp1p.95，200probe多outcome不足仅40–57commonquestions posthoc，各valid/mode诊断有限支持而非全题。

端点排名不稳定、ClipCov7B后期全错/lengthcapfail只报r3600prefailure非final优；covariance44相邻变化42符号对是diagnostic，非因果。q99 ties GTPO可取58–59%tokens，非top1%且两rewardstrata阈值不同只比集中度。mode-retention/pass64相关n6/n5探索性、无withinmode entropy或modecov实测。Books **仅报告**该有限RLVR多维诊断/反侧，不用全局熵替正确性、未获完整过程gold或通用collapse阈值；Ch33实际L518–524已强调entropy/surprisal目标不代outcome，但本篇新条件指标未假称已全覆盖。

### [2611.09344v1 Dejavu](https://arxiv.org/html/2611.09344v1)

2+1+2=5，理论标准§3–7/9。在sim训freeze候选、仅safe baseline采production trajectories，PDIS需baseline support/同stationary dynamics及IID resets；boundedcost、已知cumulativeρ上界且clip**实际不bind**、候选与current baseline buffer/outcome独立，才得含worstcasehorizonoffset的bettingupperbound。clip若bind会anti-conservative，retainedmass是审计非普遍coverage证明；softKLanchor只降data需求，不自行履行rho上界。

stream-start固定所有levels、refusal复用buffer不反馈选candidate、promotion换baseline与freshbuffer，summableα+初始safe失败预算控制**lifetime expectedcost constraint**，非每trajectory零hazard。sim只改transition/initial，quality改变slack/samplecost非保证；earlyrefusal只是expectedlogcapital上界，可误拒会过候选。三JAXsim-to-real CMDP/20seed、α.075+initial.025，生产只是实验中的JAX环境，非物理部署；sampleefficiency/非reset drift未来。Books **已有覆盖** `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) L5187–5189（当前保存位置）完整两段已作者实读，IID/model-independent CS、多候选/连续promotion错误预算、审计适应后不得冒独立已承载；本篇PDIS/streamfallback的具体条件构造与三控制任务验证仅报告，不宣已有正文证明全部Dejavu算法或现实无限安全。

## 第四组十项必要证据（复用root R29原件必要核）

### [2611.08526v1 RoadBlock](https://arxiv.org/html/2611.08526v1)

2+1+2=5，标准§2–4。Vortex/FEDP把MXscale在早乘法阶段应用，64bits/thread metadata超三operand接口后借f8/f9隐式寄存器，scoreboard须跟隐式依赖；A/Bscale、blockE4M3与tensorFP32 epilogue不同数值角色。Yosys/ASAP7合成与Llama/Qwen shape的PPA/质量不是实芯片或完整GPU服务；对齐/乘法开销与质量代价不省。Books **仅报告**特定ISA/metadata实现及合成取舍，不把该隐式寄存器约定提升通用GPU ABI或用PPA代理签净服务收益。

### [2611.08693v1 Analog CIM](https://arxiv.org/html/2611.08693v1)

2+1+2=5，标准§3–6及AppendixA校准口径。静态mean移数字路径、regularHadamard保共享signal/分散误差，随机Hadamard可更坏，inputrotation须tile-local否则ADC误差累计；Q/K在RoPE前恢复，attention/norm数字执行。AIHWKit PCM/ReRAM仿真、独立calibration/eval与4–8bitADC，不采实芯片/能量时延；<1%仅scalaroperation且shift/move按免费。在线PCM probe gain仍需测、无重训非零校准，小LLM质量缺口未闭。Books **仅报告**本篇shared-reference/regularHadamard的特定模拟器/阵列变换recipe。Ch49 L1894–1903已有噪声适配、ADC输出误差定价与变换逆传播两完整段实际读过；不宣它已覆盖本篇全部方法。当前新受限验证说明plainrotation反侧与tilelocal资格，但尚未把shared-reference在线probe/真实ADC总费和独立质量闭合为可移植采用条件，不以scalaroperation免费假设改写既有执行选择，保有限机制与反侧在报告。

### [2611.09254v1 TwinHash](https://arxiv.org/pdf/2611.09254v1)

2+2+2=6，标准必要为root直接官方PDF IV–VII；HTML404已恢复非受阻。descriptorkey与outputbytes fingerprint分开，后者不证明freshness/determinism；SafeTools初筛+5%audit会漏暂态错误，resourceepoch依赖变更信号先于读，tasklocal search不保证fresh。sampledLLM禁coalesce、有限K=2仍降质量；nestedcall绕等待避免worker互锁。resident/filling分离、copy完成再publish，COW/reference另管。

H200/Qwen3-14B局部配对、trace replay、28nm合成/多节点模拟不可拼物理CXL部署；大KV数字含投影，energy账未含audit须另注明。Books **仅报告**typed descriptor/内容fingerprint及该跨tier prototype的具体实现。Ch45 L148–158 producer/共享identity、逐位置重采logits而非重复答案的实际论点已读，但不冒其覆盖全部toolcache。SafeTools/epoch/audit的资格仍局限声明工具及外部失效信号，Kcap本身不保sampled多样性；新配对/投影/合成结果不建立额外可通用采用的freshness/分布保证，因此不将该固定审计比例或physicalCXL假设写成长期cache规范。

### [2611.09522v1 Atik](https://arxiv.org/html/2611.09522v1)

2+1+2=5，标准§3–5、§6实际显示评价与§7/8限制。固定MACmesh共matmul/QK/PV，DMA/80byte descriptor，BF16边界而内部fixedpoint；softmaxscalar/LUT，V分块会重付QK/softmax。FireSimcycle对scalarRocket BF16、137correctness且非零误差，非真实芯片或任务质量；fullmodel=CPU总时−替换kernel+硬件kernel的hybrid估计，非全模型replay。Sky130 standalone未闭P&R/timing/power，未测decode/KV。Books **仅报告**受限固定mesh实现及算子/全模型估计分账，不把descriptor或cycle数字变成一般LLM加速器架构保证。

### [2611.08902v1 Inside the Trap](https://arxiv.org/html/2611.08902v1)

2+2+2=6，标准§2/3/5/7。allmiss FIFO reentrant模型中young短turn偏置使completion高于stationary allmiss能力而backlog仍长，不能拿trapped completion作drain threshold。CUT57run回顾非盲检、注册规则读预测后改、中间替代解释未全排除；active-sessioncap在已陷状态可恢复reuse但client等候增加。九次恢复、随机tokens、dense7–8B/singleGPU/固定tool分布及最长7500s不证明所有engine自愈/不自愈或自动control稳。Books **整合** `INFER-SCHEDULING` Ch56 L88–90，root实际POST通过（R32）；只接reentrant session-age偏置使吞吐/排空分离及sessioncap代价，原准入/物理账两肩保留，不写统一阈值或保证。

### [2611.09225v1 Fused-Softmax](https://arxiv.org/html/2611.09225v1)

2+1+2=5，标准§4/5与直接AppendixC。frozenmax、概率/分母同rescale，affineexp融QK及P×ones移VALU到matrix；Schraudolph仍近似，overshoot rollback不除量化/exp误差。32doublings为length/V依赖heuristic，MXFP4便宜FP16reinterpretmax有129–377doublings漏峰带，未观测不证全域sound；FP6用unsignedexactreduction。MI355X非causalforward与他厂已发表非同机，Wan2.2单prompt/248promptVBench固定seed、hybrid首尾FP6与pureFP4质量代价分报。Books **仅报告**具体kernel与已知数值资格/反侧，不采通用无损softmax、跨设备排名或由guard推出全输入域正确。

### [2611.08720v1 GPU OS](https://arxiv.org/html/2611.08720v1)

2+1+2=5，标准正文built/kernel/compiler/co-running/future/limits域。现结果为staticgreencontext、KimiK2单卡decodeproxy的6%p99relativebudget，syntheticcachefriendly后台与现成GEMM收益不同，跨64卡尾可超预算。residentLlama3.1-8B kernel另研究实现；futurememory/cachepriority、5–20µs硬抢占和完整六层OS不是已建，动态分区一层好而全step坏。Books **仅报告**现有隔离/驻留局部案例与资源slack研究方向；未交付的优先级/抢占机制不纳长期实现事实，不批准通用多租户SLO。

### [2611.08864v1 ASP](https://arxiv.org/html/2611.08864v1)

2+2+2=6，标准§3–5。预测长度形成局部同质minibatch后重排平衡时间组，padding/skew/sorting三bubble分开；中央queue backpressure和actor批末换权共同限制可观察lag。Ascend910B3/Qwen全框架对比不纯scheduler，固定架构scheduleablation增量小于整体倍率，Qwen8B部分training模拟。30B meanlength仅漂1.6%只支持该run固定predictor，约3.3trainerstep/30步maze不认证任意异步长期质量。Books **仅报告**特定offline框架排程及有界lag实例，不用整系统倍率或短训练曲线增补普遍异步稳定条件，也不把预测当真实未来长度。

### [2611.08999v1 Fleet Isolation](https://arxiv.org/html/2611.08999v1)

2+2+2=6，标准§3–5实际显示域/§6。按输入长度隔离costgroup使多数small不随large成本，并不使large变便宜；一小时峰值与少fleet数字缺完整model/HW/precision/长度/重复/SLO，不外推两倍降卡。非Gaussian不推出nonergodic，output相关、碎片/strandedcapacity与预测误差须保。Books **仅报告**有限生产分组case/费用口径，未披露的机制/约束不能扩成任意队列最优或已验统一隔离recipe。

### [2611.09008v1 ISER-MoE](https://arxiv.org/html/2611.09008v1)

2+2+2=6，标准§4–6，精确99dac8f1代码事实仅按root实际域。预建nested/disjoint alignedmulticastgroups后按层热度放replica，共享helperindex+quotarepair；SAMI分端口但多inbound，READYgeneration/双bank防覆盖。prioritycopy非硬抢占，starvation120s可timeoutabort且无homefallback；该head部分kernel/代次未测，不把早build/CEprototype/预装replica E3当当前完整PR实测。

真实E2E仅GB300/pre-releaseRubin、NVFP4DeepSeekV4Pro/eager/单NVLink域/披露并发有限增益，best-run与高KVreuse保；无hardwarestaticplan公平对照。Books **仅报告**NVLinkswitch预建group/replica的特定collective实现和精确版本未测边界。实际读Ch21 L1027–1062完整topology multicast与router/placement段，明确其directconnect relaytree不同，未冒具体NC；本篇新工程选择依赖该API群组/单NVLink域及仍未全测当前产物，未提供可泛化的组规划/调度最优或强抢占合同，故保有限build/配置结果，不将早build/E3或pre-release E2E混为可迁移生产方案。

## 第三组作者八项必要证据

### [2611.08924v1 ResQAdam](https://arxiv.org/html/2611.08924v1)

2+1+2=5，标准必要§3、4.1–4.3、5.1/5.2/6。保一份dense BF16 momentum，以其SVD的两侧top-r基投梯度到r×r Adam；余momentum取elementwise sign，按主更新范数对齐并按投影/余动量能量混合。sign不保原正交性，本文§3已明确，能量比不是最终updates精确平方范数分解。只压second-moment状态不免完整gradient/momentum；refresh须transport小states，fromscratch前10%暂缓refresh与finetune不同。

200/430M fromscratch、1/4/7B多QAT，rank32/64、τ400/200；局部ablation主空间only差、globalmomentumsign也差，未含昂贵替代，非所有方法完备优胜。Llama/Qwen的W2切片可明显失PPL或accuracy，不采无损等价Adam。singleH200 W4A4G128/context4096/micro1/accum128，非embedding/head optimizer-state少71–74%，**总peak少15.3–19.5%而吞吐慢.6–1.4%**；无种子CI或生产规模保证。Books **整合** `TRAIN-PRETRAINING` Ch28 L1815–1817，新差额仅QAT保完整动量余方向而不设dense二阶矩；Clean与无余momentum分支两肩保留，root R31实际POST通过。

### [2611.08971v1 PHANTOM-Bench](https://arxiv.org/html/2611.08971v1)

2+1+2=5，标准必要§3–5/AppendixG。480人工检查的LLM辅助scenario、五domain、均衡三行动；150双标κ.83。四独立实例先记private再读固定ambiguous comments，另neutral/explicitvote/transparency控；不是live多轮协作。九模型Public均掉，但reportedgroupbelief与行动的aggregate关联不识别单次因果；comments与beliefelicitation也共变。TRR只在本来正确后改错条件下，Llama虽TRR62.3%但informed总准从public59.8降56.1，不能说透明度必提高整体质量。

Books **仅报告**该private/public/estimated-peer三层测量与固定刺激下反侧；实际读Ch82 L327–343的counterfactual改答、覆盖/聚合与同源错误mode论证，不宣其已承载PHANTOM全部beliefprofile，但新经验测量不能直接批准普遍private-state披露策略或现实政策/心理推断，故不增长期执行分支。

### [2611.08998v1 Complexity Twins](https://arxiv.org/html/2611.08998v1)

2+1+2=5，标准必要§3.3/4–8。同图两计数任务、Visual/Text/Hint/Code和tokenbudget，core392pairs/pooled921/额外大图，exactarithmetic及双solver；15API配置/9模型加自托管Gemma/QwenVL，T0非保证无漂移。complexityclass是渐近约束，boundedwidth两grid twin都多项式；答案magnitude与class/任务耦合，matched80中Visualp.0555而Text.037，回归class项去掉特定pair便消失，不能推每十倍token固定law或class无效。

小图多数错在已正确transcribe后计算，大图code从exacttext57/60而pixels差；90°/180°双view+disagreementcrop都好于双upright，故非证明只修horizontal-axis。88新rendergraph只有4/8注册criterion过，所有图均已知graph渲染，非自然遮挡图。Books **仅报告**分离读图/计算与answer-size混杂的有限可复查反侧，不推广算法复杂度在LLM上普遍失效、任意视觉多view安全或计数budget通用规律。

### [2611.09147v1 Policy-Conditioned Behavioral Measurement](https://arxiv.org/html/2611.09147v1)

2+1+2=5，标准必要§3–7与judge-swap具名域：1003obligations→489majoritybindable，scope扣88→401，397进冻结4probes；309unanimous/260confident/231nonmixed是更严漏斗诊断不是全部headline所用人口。独立admission panel不做verdict，source/modal权重与固定prompt/rawresponse能只换judge重评。60item单专家不是IAA，retained76.7%/rejected36.7%实际bindable，抽取会丢qualifier；仅CAS/CRM有fullscale，BIV未测、BDI部分。

judge换后CASlevel可差.216、原A5<.05多数失败，不称条件通过；order τ1/.905仅当前有限目标，**CRM差分judge不变未证**。同spec文档难度/ownvendor difference-in-differences不证训练遵规能力原因，三no-relationship baseline不稳定、models pinnedage比较非随机因果。Books **仅报告**此可回放policy测量及level/rank分离的当前证据，不把单专家/有限source漏斗升级法律合规/采购保证，也不以固定rulebook推出通用composite或全维准入。

### [2611.09203v1 Copied Reports and Continual Learning](https://arxiv.org/html/2611.09203v1)

2+1+2=5，标准必要§3–6/8。CCNews200Kfirst2Kchars shingleMinHash，18.9%为采样nearcopy下界非全网；AI draft300pair、作者盲核100非独立标注。LLM改写三家0/200被原Jaccard抓，实体novelty可抓固定保名字改写，却仅识别17%自然same-source，entityoverlap在adaptive下更好，非完整provenance分类器。四judge共320claims四类各80，发明outlet控制表明copy数量可提升信假，GeminiPro provenance note也误杀真，不能只当已推断独立来源。

Qwen2.5-1.5B rank16/每chunk8step的30日模拟stream，detector **实测速率驱动概率**非每篇运行，judge.9是模拟非真实；主3seed tCI df2，部分10seed补强。oneperchain减copied lie接受.10–.24也少true最多4.2pp，去重不救paraphrase/collusion；漏一次就新源、miss相关性由20rewrite networks测而非普遍IID，stream仍单句。Books **仅报告**这些依赖误判与基线反证及有限continual-learning取舍，不把entity新颖度当新事实、多个outlet当独立证据或模拟准确judge当生产gate，不新增通用新闻核验算法。

### [2611.09454v1 Reading Skills Back from LoRA](https://arxiv.org/html/2611.09454v1)

2+1+2=5，标准必要§3–5、6.4、7.1–7.3/8。分documentfitted/tasktuned、recitation与behavioraladapter；R3把frozenadapter+base执行并只训rank16writer，不是直接解码权重语义。37test7nearcopy另30报告、41external/323task；coveragechecklist冻结，unsupported另计，两个judge272/485同判且绝对差7–21pp无人gold。recitation rank64高恢复不替behavioral：后者writer仅1–2%prose、wrongadapter还高，行为训练writer小45库亦仅7%/overfit。

executingagent sandbox只fx、开发任务与134test隔离；agreement/no reward与5轮rewardloop不同。ALFWorld loop有adapter.653、无.673、Δ−.020 CI[−.076,.038]，不得归因adapter抽取；任意hiddenrule真实/decoy有内容识别但小actor常不执行，技能可读不等行为保持。只特定docker/triage有清楚adapter增量，sessions2–12 spread大；公开weights非保密保证。Books **仅报告**这组可读技能恢复路径、错误adapter/no-adapter控制与recitation/behavior边界，不把adaptergap当mutual-information界或近完整可逆skill编译。

### [2611.09709v1 RidgeFill](https://arxiv.org/html/2611.09709v1)

2+1+2=5，标准必要§2/3、4.1/4.2/4.4/4.5、6.6/8（只采用27B速度及三reference的splice边界，不展开另一部署全链）。一次splitstate经每late-layer ridge map预测input再过原norm/KVprojection；prefix跳Attention/FFN但每row仍KV，tail完整计算仍读近似cache。hybrid递归state误差与attention按row不同，terminal correction仅无erase简化模型推导；主27B仅valuerescale且无terminalcorrection。question-aware rows/lateprobe的count/ranking分开，保护子集与原tail仍全费；新question的同template二问只覆盖相近needle，不授任意cache重用。

27B Q4_K_XL/llama.cpp精确fork、singleA10040G、sameflags/f16KV/cacheoff，warm3median16K–120K TTFT1.19–1.31×，加resident1.6–2.9GiB或stream.3–1.7GiB；不省KV。RULER260各长度约−1.2/−1.4ppCI跨零非无损，长组108wideCI。reference keys/values splice可交互、Qwen3 exactK单独反而更差；Llama shallow的novelNLL可比no-fill坏，较好retrieval不代关键token。Maps校准最长约30K，长上下文失配、数值/身份与totalMACproxy分开。Books **整合** `INFER-PREFILL` Ch43 L78–80，新差额限每层ridge恢复input、exact rows及QKnorm/splice耦合；原POP/FFN两肩保留，root R31实际POST通过，不采普遍倍率或全部selectorrecipe。

### [2611.09721v1 MemoryDojo](https://arxiv.org/html/2611.09721v1)

2+1+2=5，标准必要§3–7，安全采用域窄核A.6.3/A.7。单tool observation一次追加poison，93same-domain+31cross+31historyprefix=155轨迹，freshcontext每session retrieve→interact→write且**排retrievedcontext防直接复写**；追originalID与后续新/modifiedentry区分persistence/propagation，再别存储、召回、行为。ISR/RSR与BR按trajectory、BRT按postsession不同分母；未来写入可再造poison，即使未机械复制retrievedtext。不是同一注入率或相同retrieval预算的纯memory模块对照：五系统k5含邻居/k10relation/k5per-tier+core/k20/k10+episodicexpansion，nativeLLM/write/read皆参与。

Luna task+memory+judge、Soloptimizer，temp0/.1、same-domain三模型transfer；辅助合成trajectory优化按utilitythreshold选，不以原始与optimized差单独归propagation。所读必要段未披露运行重复/CI，不把系统次序作总体安全排名；historyprefix的Letta BRT0不授防御。Books **已有覆盖** `AGENT-MEMORY` [Ch77](../../../../../books/part-07-agent/77-memory.md) L1724–1753已作者实读完整write→persistence→recall→adoption→externalconsequence→repair，图展开最终消费集、derived-state追踪及善性memory保护；本篇original/descendant分类与155轨迹/五配置仅报告有限新验证，既有生命周期分责不需重复改书，也不宣已核各native实现或生产安全。

## 第二组十二项必要证据（复用root R27精确原件核，作者负责处置）

本组均2+1+2=5，普通为标准完成；具名评价/安全反侧只对下述实际采用判断加深，不扩全稿/全部附件。下列Only不是贡献排除或因数量减审，而是保留受限新证据/具体实现，不将实验recipe自动升级成书稿普遍规范。

### [2611.08975v1 ELIDE](https://arxiv.org/html/2611.08975v1)

§4.1/4.2/6.4/6.5/7：EGP只抬stop logits，greedy非stop序列只能是原prefix；ELIDE句/48token的mpnet≥.75与NLI≥.5筛后隐藏span仍在context/KV，只省展示而非生成。670prompts/936原elisions有害59.4%；v2 fresh两测试37/363、10.2% CI7.5–13.7，注册上界≤10%强安全门未过，跨family采样harm9.7–19.4%，内部reader非独立外部评审。Books **仅报告**特定展示压缩反证与严格prefix条件，不采用safe标签、省生成费或完整语义保持，不把自动相似/蕴含检查升无损证书。

### [2611.09085v1 Invisible Gap](https://arxiv.org/html/2611.09085v1)

§3.1–3.5/4.2–4.3：142英语OASST2source×三语×四模型温度0；英语抄写/错误script仍可高BGE/BERT，按失败归零并计真实分母能改排行。72人审是failure-enriched诊断、每语单rater，不是自然人口排名；Kannada更强提示又混入protocol差异。Books **仅报告**这组romanized Indic生成的具体评价盲区，不从同source改prompt推训练语言覆盖或一般多语能力因果，也不将所测失败率当真实部署分布。

### [2611.09090v1 MARS](https://arxiv.org/html/2611.09090v1)

§2–4及limits：raw lexical shellsearch，实体alias须从已见原文intro以启发式置信提取，空hit再英语pivot。anchor bonus要求correct且appear，但未证明anchor因果必要；Jaccard命令去重可能误罚合理retry。Qwen3.5 4/9B、MKQA1000train/1277test(8seen+5unseen)及MLQA受限验证；命令/token少不等walltime省。Books **仅报告**此检索/RL reward recipe及失败控制，不批准普遍无embedding索引更优或所有语言的可移植开销优势。

### [2611.09196v1 Calibrated Concept Profiles](https://arxiv.org/html/2611.09196v1)

§2.3–4.6/limits：Arole减B同token非role，以Cposition/type标准差计单位；twins共享cores只重抽surroundings，不是全构念人口独立重复。OpenCoder1.5B的169/188 Python构念，九检查只有两null作gate且nulls实31/188；重权profile median2.34twin单位、8compound伴随失衡、33乐观CI，因果ablation只16 grammar位置。Books **仅报告**具体测量合同、其可辨单位与限制，不把profile称真实神经概念owner或169构念全因果识别，也不强造跨模型概念结构定律。

### [2611.09204v1 Representational Drift](https://arxiv.org/html/2611.09204v1)

§2–7当前域：同09196模型/数据，不计独立复现。35pretrain+24anneal checkpoints按固定gap扣twin noise，原12 late与169 anneal-onset settled均为已纠测量伪象；晚1T/1.5T gradual injection检测0%，不能排除全部慢settling。行为仅16forcedgrammar，anneal同时改LR/data mix，不归LR纯因果；单run与5% carrier cut保。Books **仅报告**已纠的该profile测量/局部漂移反侧，不由未检出settling推普遍永不稳定或全概念行为已稳定。

### [2611.09223v1 KLEAR](https://arxiv.org/html/2611.09223v1)

§4–6/limits：anchor显式knowledge units/relations/excluded scope，audit+proxy错误筛+human；1964→623auto→301human→287final/165seed，41有通过候选的pair未人工，两批多人/单人不同。30 matched ladders比不同seed全体更可比；依赖proxy的筛偏置、韩语MCQ及K+A提示不能证明内部知识完备。Books **仅报告**固定可声明knowledge-demand的受限评价工具，不宣已纯因果区分一切知识/应用失败，不替代独立知识证据或推广为通用难度刻度。

### [2611.08506v1 Structure in the Zoom](https://arxiv.org/html/2611.08506v1)

§2/8.1–8.4只必要LLM域：PR slope=floor+axis shift，labelblind null还须carrier/topic stratified null；强BLiMP z约20可由withinpair null全吸收。declared-order crossover不保unordered partition（50orders平均近flat），roguevariance令probe为零不等无结构。Books **仅报告**这类谱统计的具体反测量与模型/坐标合同，不将小Pythia/declaredaxis曲线授普遍概念识别或内在维度，不重无关mouse/lattice附件。

### [2611.08551v1 SAE Cache Compression](https://arxiv.org/html/2611.08551v1)

§2–5：samebytes/seed ceiling与site-specific reseed floor；冻SAE近1相关不能认证从头重训特征保持。标准化int4所测高于reseed、naive int4低，GPT2rotation无可辨增益；33M/328M token-visits、两模型residual、alive>.1%/r>.9是测量合同非真实语义feature。Books **仅报告**压缩存储与重训资格分离的有限实证；不采通用4bit保真或以冻forward指标批准概念保持，不强把site预算阈值写成所有SAE规范。

### [2611.09516v1 Subsecond Speaker Embedders](https://arxiv.org/html/2611.09516v1)

§2–4：400真实calls仅在silence注入另speaker、隔400ms且≤50%幅度，不是重叠speaker测试；denoiser会改VAD及分母，controlled CAM++优而production TitaNet-Small优，EER约30%且threshold绑不对称成本。权重总11070与所列分项9189不相加，不采用精确人口比例；92维只maleHindi偏置人口观察。Books **仅报告**该raw/denoise/VAD部署协议的排名反侧，未有新speaker算法或尾维语义识别，不以‘听感更好’代真实阈值与人群检验。

### [2611.08538v1 VLM Subliminal Learning](https://arxiv.org/html/2611.08538v1)

§3–5/B.1/I：同base teacher双臂、carrier相同且双臂有效filter后只数字序列不同，RTX5090 BF16 LoRA rank8，有限诱导animal/facial偏好可转移。固定10epochs增数据也增steps，不能纯归unique data；Taylor梯度alignment未测，wording偏好非reasoning迁移，trait/decoding非全单调。Books **仅报告**内容无显式trait仍有局部行为转移的安全反侧，不采用未测梯度机制、任意模态隐蔽控制或真实风险概率；该特定载体/trait实验不形成新增通用安全算法。

### [2611.08669v1 ChainFlow](https://arxiv.org/html/2611.08669v1)

§3/4.1–4.5及limits：target轨迹压缩latent外推而非noise初始化，flow后path/Markov token feedback，两个chunkexpert全执行非MoE路由；tree需ancestor mask/forked recurrent state，greedy/up-to-fp16 ties；chain较易接原engine但更慢。B300/vLLM.31/≤256newtokens，同data/4B matched drafter；shortlist覆盖混多语增益，无replay遗忘。重要成本反侧：同tree并发1/4 gain1.85/1.12，8/16/64/128为.94/.81/.63/.45，acceptance仍2.77–2.85，33verifypositions转compute-bound；不以acceptance或batch1加速推全部serving收益。Books **仅报告**latent-flow特定drafter/engine接口与并发取舍，原target验证拥有接受资格，flow与更长tree不是独立等价/SLO保证。

### [2611.08752v1 AttentionSwitch](https://arxiv.org/html/2611.08752v1)

§3/4/A.2：frozen模型query-conditioned正scalar只Prefill改head output，经后续KV影响Decode；joint Gumbel topK训练后固定head，不是每prompt重选。五模型/2×A100，30/120训练例与2115非adaptiveharmful，adaptive每类50时ARR降86.8/77.6；benign/overrefusal/MMLU分看。baseline epochs/LR不同，不能纯归selector；正scalar保单head方向不保最终行为，全部scalar/prefill计算不是零费。Books **仅报告**此局部干预/guardrail recipe及自适应反侧，不以所测ARR认证安全边界或冻结参数即能力无损。

## 六项重要修订的当前受影响命题（root必要原件核R25/R26复用）

均由Mon9Nov官方replacement确定本次事件，当前精确版本abs已保存；不重复家族评分，不比较旧全文。下列是当前采用权限，不是完整历史研究重做。

### [Characterize Then Distill / MISTILL 2606.06840v5](https://arxiv.org/abs/2606.06840v5)

深入完成本次新增cross-family/language与human evidence reads受影响域：root实际§4.4–4.6/§6。更多evidence attention不等更强干预依赖或任务增益；33例evidence-flip差分+.019、CI[-.023,.061]包含零，不能写因果证据利用改善。Books仅报告有限扩展/该null，不把teacher轨迹传递等同faithfulness，不全读百页附件。

### [Measure Before You Train 2610.32955v3](https://arxiv.org/abs/2610.32955v3)

深入完成majority基线及Jeva新系统：root当前必要方法评价实核，majority纠正57%；Jeva约.498只在本地single-owner/thread split的inbox人口，不能升为跨组织一般routing优劣。Books仅报告纠正/有限新增系统，不重复评分或扩旧方法。

### [Curved Knowledge, Flat Models 2607.17513v3](https://arxiv.org/abs/2607.17513v3)

深入完成撤销largest/multiples及受影响计数口径：root实际curl原HTML Methods M10/EDT8，网页两次cachemiss不是无正文。13,787,131为各系统内部unique相加，未跨系统去重；118/1068reports未读，20,951,552为exposure非去重corpus。Books仅报告作者计数主张收窄；不重新宣传最大语料或倍率，也不为此读86页supplement。

### [PULSAR 2608.28572v2](https://arxiv.org/abs/2608.28572v2)

深入完成vector-count/footprint修正：root实际AppendixD，0.535/227.72GB是两路径resident口径，90.67/227.72GB是stored口径；放置不同且排nonvector/cache，不能得出总RAM425×下降。Books仅报告资源口径纠正，不作完整系统内存或服务倍率保证。

### [MCP Server Patterns 2606.30317v2](https://arxiv.org/abs/2606.30317v2)

深入完成当前作者撤销的tool-count经验结论：分析来自模拟constants且model日期不符，撤固定10–15tool预算/代理推荐。Progress/tasks仅作者对历史叙述的纠正，不冒root独立认证完整现行protocol spec。Books仅报告失效经验建议的撤销，不采用该队列大小/路由recipe，也不展开无关协议变化。

### [CleanScore 2609.22183v2](https://arxiv.org/abs/2609.22183v2)

深入完成取代v1的positivecontrol/诊断阴性权限：root实际§7.6/8.1/8.3/9，负控检出5%/11%，阳控4models×4seed的public增量.252/fresh.192；76%为比值、CI50–113，不是污染概率或稳定消除比例。深改写无人读，不能将当前有限测量当无污染认证。Books **已有覆盖** `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) L1761–1763两完整段已作者实读：输出sensor不是provenance，低capacity/曝光/非逐字记忆可阴性，采样/阈值/误阴性及直接held-out证据优先。这里采用域仅‘阴性不能认证无污染’；public/fresh DiD与共享改写带来的诊断细节仅报告，不声称现有正文已证明该实验的所有抵消机制，也不为76%另加章段。

## SIFR窄PRE（已按授权实际保存Ch24 L978–980，root R33实际POST通过）

若把正reward权重换成有正有负的advantage，velocity回归就不再只是“多拟合好样本”：负权要求远离低分样本，却也可能把平方损失变成无下界目标。对同一冻结rollout人口，写出给定插值状态下的条件二次项，其曲率系数为条件平均advantage `m(x,t)`；`m<0`时stationary的速度比值是maximum而非minimum，不能把算出一个ratio当成已学得稳定生成流。相对reference velocity的平方drift惩罚可把系数变为`m+λ`，但有限最优/可积等条件仍要成立；这不是policy KL，也不由centeredadvantage自动继承正总质量Signed RF的采样解释。<!-- source-family:SF-2026-ARXIV-2611-09175 -->

另一选择是把平均velocity drift写成预算，用rollout后的实测漂移反馈调multiplier，再更新EMA reference，让“如何排斥低分样本”和“本轮允许离reference多远”分责。[有限signed-flow对照](https://arxiv.org/pdf/2611.09175v1)支持两者共同作用，positive-only消融在所测设置仍会collapse；但裁剪log-multiplier、有限优化步与EMA只是一套反馈实现，未因此证明每轮满足预算或全局收敛。Reference/rollout、advantage归一、budget初始化、multiplier与EMA状态须同版保存，生成、reward和held-out质量回归都付费；达到reward所需rounds更少不等墙钟更快，不同sampler步数也不能直接当同compute。负权数值、独立质量或总预算失配时，保原非负加权、较窄更新与高质量冻结模型，不让velocity距离或代理reward批准无hacking和普遍稳定。

## Inside the Trap窄PRE（已按授权实际保存Ch56 L88–90，root actualPOST通过）

对会重入同一服务的Agent session，排空条件还取决于当前cache与会话年龄分布，不能只把当时的completion rate当成服务容量。突发请求挤走prefix后，后续turn可能反复走all-miss路径；FIFO又使较年轻、turn较短的session更容易先结束，因此即使观察到的完成率高于stationary all-miss能力，长session的backlog仍可能增长。新call到达率回落也不自动恢复原reuse工作点；应分别保存新session/重入turn到达、活跃session年龄、reuse/miss成本与队列变化，而不是由一段高completion读数宣布已可排空。<!-- source-family:SF-2026-ARXIV-2611-08902 -->

一种受限恢复分支是在已经陷入时限制同时活跃的session，让等待移到客户端侧，以恢复cache可复用的工作集；它不是让每个session的工作变少，也不免除外部排队与公平性成本。[有限单GPU对照](https://arxiv.org/html/2611.08902v1#S5)支持这种状态依赖的恢复选择，却不提供任意engine的统一阈值、自动触发器或必然收敛保证；回顾样本与读预测后调整规则也不能当盲检。随机token、固定tool延迟及少数dense模型的结果须留在本工作点内，实际采用仍应联验用户等待、完成时限与reuse恢复；模型或流量失配时保留原队列、保守准入与明确拒绝/有界重试，不用当前吞吐或九次恢复替所有负载签保证。

## ResQAdam/RidgeFill窄PRE（已按授权实际保存，root R31实际POST通过）

Ch28：Clean完整段后、原gradient-residual correction两段前。差额为完整动量保留残差信号，而非原分支只回加本步gradient余项；只采用§3状态/几何及§5.1/5.2代价边界，不补收敛论证。

QAT还可能让被低秩投影丢弃的分散修正信号变得重要，因而另一个内存折中是保留一份完整BF16 momentum，只把自适应一、二阶统计放进两侧主基的r×r坐标。在主块做Adam后，将完整动量在该主空间之外的余量取逐元素sign，以主更新的范数定尺度，再按两部分动量能量混合。这不同于为所有余块保统计，也不同于不存余动量、只回加当前gradient残差；节省的是dense二阶矩，仍要生成完整gradient、存完整momentum并刷新/搬运投影坐标。<!-- source-family:SF-2026-ARXIV-2611-08924 -->

这里的正交分解属于原momentum，逐元素sign一般不保正交，能量系数不能再解释成最终update的精确平方范数分解。[有限QAT对照](https://arxiv.org/html/2611.08924v1#S5)支持保留余方向比只用主空间更稳，却不使其等价Adam或保证任意低位质量；W2切片仍可退步。单H200的W4A4G128测量中，非embedding/head的optimizer state少约七成，完整peak只少约15%–20%，吞吐略降，不能互换成全训练显存/速度收益。完整动量、SVD/refresh、workspace与独立质量回归都计费；rank、量化误差或总预算失配时，保较高rank、部分状态压缩与原full-state optimizer，不由状态字节下降批准无损训练。

Ch43：POP原完整两段/semantic-body-binding结束后、Block-conditioned FFN heading前。差额为split state→每深层输入的独立ridge恢复、真实KV/递归状态与query-aware exactrows，非原identity projection被误作已恢复模型表示；不采用全selector配方。

跳层后的KV也可以从估计的深层输入生成，而不直接把同一个浅层state交给所有深层projection。先对校准文本保存split输入与各目标层输入的配对统计，为每一深层求一份ridge映射；Prefill时大部分prefix只执行split以下层，再用各层映射恢复其输入、经过原norm和K/V projection。最后一段tail及少数选定prefix rows仍走完整层图，但它们会读到其他位置的近似KV，因此‘tail精确计算’不等tail输出与原模型相同。Hybrid的递归层还须按顺序消费预测输入，误差进入共同terminal state，而非只停在独立KV行。<!-- source-family:SF-2026-ARXIV-2611-09709 -->

[受限ridge填充与splice对照](https://arxiv.org/html/2611.09709v1#S6.SS6)显示K/V误差会耦合：单换精确K有时反而变差，QK-norm模型也不能直接套未归一模型的key-scale修复。Query-aware行选择、额外probe、完整tail和映射本身须一起计费，新问题不自动继承旧问题所选行的资格；这不是删除KV，映射还增加驻留或host搬运。单A100的27B量化部署只有约1.2–1.3倍warm TTFT且质量仍有退步/宽区间，reference的浅split甚至可比不填充损失更大，不由均值loss或needle命中率批准通用保真。分布、关键token、跨问题支持或净预算失配时，保更深split、更多精确行或完整Prefill，并分别回归first-token、Decode质量与真实内存。

## QGPM完整PRE（Ch13 token-aware phase后、paragraph/sentence坐标前；root actualPOST通过L203–205）

内容也可以不直接进入相位函数，而先决定位置轴上每一步走多远。对给定query，先用原位置做一次到选定层的Prefill，按query到各句的Attention提出相关性；第二次Prefill保留所有token，只让低相关句在较快旋转的RoPE平面上缩短步长，较慢平面仍近原步。浅深层可消费不同宽窄的相关性图，首个相关句之前保原unit stride，以免开头布局一并改变。这是query条件的位置重映射，不是删除低相关token或压缩KV容量；某个token恢复unit stride也不代表其累计坐标回到原位置。<!-- source-family:SF-2026-ARXIV-2611-09554 -->

这条分支把输入相关性、频段与层的坐标身份连在一起：每层K须由该层实际使用的映射生成，Decode再从对应prompt末坐标连续延伸，不能把第一次探测得到的原坐标KV直接当成第二次结果。[有限两阶段对照](https://arxiv.org/html/2611.09554v1#S5)支持长距检索上的局部收益，却没有让所有QA配置都改善，也未隔开不同reranker的全部差异；选head所用的有标校准、额外Prefill与TTFT都要付费，不把长窗得分提升说成Decode省算或API-only无适配。Query/映射或质量预算失配时，保原RoPE、已验scaling和显式检索；新query使旧token坐标改变时须重算相应位置状态，不能只凭文字相同复用旧相位。

## Cancellation/Retry完整PRE（Ch42请求状态机后、一次端到端请求前；已授权实际保存L109–111，root实际POST通过）

有重试的服务还须区分 logical call、一次客户端 attempt 与真正进入 engine 的 execution。某次 attempt 超时或断开，只表示该 subscriber 不再等待，不必自动结束仍能被同一 call 的重试接回的 execution；反过来，engine 接到 abort 也不能收回已发出的 GPU step。若每次超时都创建新 execution，重试会把同一批长 Prefill 一再付费，即使客户端新 call 的到达率已经回落，服务仍可能停在无法及时交付的状态。请求侧的 `TIMED_OUT`、engine 的终止确认和物理资源回收因此是不同事件，不能用一条断连回执同时证明。<!-- source-family:SF-2026-ARXIV-2611-08684 -->

[受限 overload 对照](https://arxiv.org/html/2611.08684v1#S6)比较两条恢复分支：拒绝部分重试以减少新执行，或让同 call 的重试附到尚存的执行。后者先查 live execution，再只对确需创建者收取 retry budget，可避免预算误拒无需新增 GPU 工作的重连；它也要求稳定 call identity、能找到原 execution 的代理状态与明确保留/清理边界。立即传播最后一个 subscriber 的断连会使重连无处可接，而延迟清理又会增加无人等待的工作与驻留。单 GPU、合成 open-loop 的恢复可伴迟到或丢失，所测 deferral 从未真正触发清理，不能把十秒或低于容量的创建率当充分恢复保证；按 timely 与完整交付目标选择 shedding、有限保留或原串行重试，并独立验证真实终止、清理及多副本路由。

## Nebula/MORTIS完整PRE（已按修正版写入，root R22实际POST通过）

### Ch52：Agent hints完整限制段后、`## Selection Service 与状态索引的扩展边界`前

细粒度片段的目录还应区分“预计会有一个副本”与“确有尚未结束的计算”。派发时可先登记预期位置，使后续请求等待同一在途结果，而不重复计算；worker 的 store/evict 事件再确认或撤销实际位置。未确认 location 可以有 TTL，过期只表示不能再把它当可靠查找线索；对应 task 的 compute reservation 却不能随同超时释放，因为该任务可能仍在队列或执行。只有确认完成或确定不会执行，才去重释放一次 reservation；迟到 store 也可重新登记位置，不能让一次目录超时伪造空闲算力。<!-- source-family:SF-2026-ARXIV-2611-09474 -->

[该受限分布式 PIC 设计](https://arxiv.org/html/2611.09474v1#S5)以额外 task/location 状态、worker 事件、TTL 与去重维护，换更及时的查找和更可信的负载视图，仍不让乐观命中取得可读资格。Combine 必须等所需 KV 真正可用，位置无关复用的近似与重算质量仍归具体 backend。两机 7P1D 的对照只生成一个输出 token；目录、配额与 placement 的局部收益不能签发完整 Decode、任务质量或任意多租户 SLO。事件丢失、身份不合或预期过期时，应撤销预期命中、重新确认或重算，保守保留尚未确认终止的负载，而不靠 TTL 同时清空两类状态。

### Ch45：`Agent KV 的回收与恢复要绑定 Program Phase`原两段后、跨Adapter标题前

程序已知时，未来复用还可以部分来自编译出的变量语义，而不只由调用间隔或 phase classifier 预测。对 typed LLM call 的有标签、self-contained bindings，沿控制流分析 reaching definitions：常量、未改写传递、前次响应和只追加更新具有不同复用关系；冲突路径或分析域外输入保守归为 volatile，再由实际经过的边细化。记录哪些 procedure 或 loop body 会 overwrite 一个 binding，便可在该边真正发生时，将旧可复用 head 截到仍有效的 prefix，把其余尾部降级，而不让上次的高复用概率覆盖实际失效。<!-- source-family:SF-2026-ARXIV-2611-08638 -->

[这条受限 compiler–serving 接口](https://arxiv.org/html/2611.08638v1#S3)只重排可独立标识的参数组件，system 仍置首位，schema 交由 constrained decoding engine；不授权任意自然语言 prompt 换序。Scope 语义决定哪些字节仍可复用；在线概率与到达时间只决定是否值得保留/预取，不能代替身份与 producer completion。分析、重排、metadata、驻留和预取均有费用，有限 Agent 对照中主要收益来自重排与 retention，prefetch 增量很小且重压下总体优势收敛；任务分数也非逐项无损。无法保守解析、语义或净费用失配时，保持原 prompt 顺序、unknown 的默认 cache 策略与完整 prefix 重算，不将编译提示或更高命中率当成普遍正确性证明。

## AutoParallel/ResServe完整PRE（已授权实际写入且R18实际POST通过）

### Ch36：module-boundary两模式完整段落后、`### MoE 多维并行必须共享一份 Token Dispatch Contract`前

自动规划还可把决策粒度降到 joint forward–backward 图中的 operator，而不先给整个 module 固定一个并行角色。每个 operator 从语义许可的 placement 集合中选取输入、输出和参数分片，相邻布局不合时显式插入 redistribution；forward 与 backward 只须对跨边界传递的张量保持合同，内部算子不必沿用同一布局。这允许一条投影的前向按 head 分片、反向按 sequence 分片，却仍须保存真实通信与梯度依赖，不能将布局不同解释成更新目标可以变化。<!-- source-family:SF-2026-ARXIV-2611-08660 -->

[这条受限组合分支](https://arxiv.org/html/2611.08660v1#S3)不把所有动态行为塞进静态搜索：对 data-dependent MoE routing 或专用 context-parallel Attention，由用户实现内部计算/通信，只向外围 planner 暴露固定输入输出 placement；外围自动选择须服从这份边界。固定权重分片后的近似图优化、成本校准与重规划均付费，不证明任意显存预算或全局最优。不同编译粒度与 overlap 仍可能解释部分性能差异，单个 plan 中出现的新组合不等该组合独立贡献全部加速；动态边界、梯度或完整 step 净费用失配时，保留手写区域、原稳定 recipe 与实跑验收。

### Ch49：ARCQuant K-Ext原两段后、`同格式补偿也可以作用于 attention 的 Value`前

同格式残差还可以沿不同维度组织，不能把所有补偿都归为扩大的 reduction。Decode 的 token 行数很窄时，让原激活与其量化残差组成成对的输出行，共用同一份量化权重；交换矩阵朝向、匹配 packing 与 accumulator load 后，可让两行结果进入同一线程，在片上以 FP32 相加再写回。这里扩的是 `M`，而不是复制权重列并扩大 `K`；额外行只有落在未用 tile 位置或尚闲置的执行资源内，才可能低成本，行数增大后仍会增加 tiles 和执行 waves。<!-- source-family:SF-2026-ARXIV-2611-08713 -->

[该受限执行对照](https://arxiv.org/html/2611.08713v1#S5)在 Prefill 的较大 `M` 下改用固定组内通道数的 selective K 扩展，以额外权重行、残差量化和真实 MAC 换精度；两阶段可以共享 base weight，但选中列、独立 scale 与导出布局仍属于产物。片上 Fold 与独立写回再相加的同值对照支持的是数据流费用差，不是残差消除所有权重误差或任务质量无损。完整请求相对 plain FP4 仍可更慢，部分模型任务也会反退；应分别验 Prefill、Decode、任务质量与完整负载，未用容量或补偿净收益消失时，保留原 FP4、更高激活精度或未融合路径。

## 三处窄整合完整PRE（现已实际写入并POST通过）

root已授作者本日Ch49/31/24唯一writer。已重读PROJECT_CONTEXT/LEARNING_PHILOSOPHY/WRITING_GUIDE与owner实际两肩及相邻章开头交接；沿项目给定中文论证方式，不声称检索用户历史风格（对应工具当前不可用）。不改章尾，不加论文摘要。

### Ch49：Direct-P段落后，`### 跨 Block 共享先改变协作范围，再判断是否值得`之前

原生 FP4 Attention 还要求把误差放回整个 `QK → softmax → PV` 链，而不只验证缓存里的 K/V。为了使用硬件的 block scale，Key 可能必须按每个 token 的 channel 分组，原来跨 token 隔离异常 channel 的量化布局便不能直接照搬。一条受限 Decode 分支把 Query 写成各带 scale 的两份 FP4：先量化原值，再量化剩余残差；将它们填进同一窄 MMA 的有效行与原空行，所得两项在 FP32 logits 中相加，之后才执行 mask、行最大值和 softmax。不能对两项分别归一化再相加，否则已换了 Attention 算子。Key 的静态平滑、旋转和 scale 搜索另行控制误差，双 Query 本身不替它们保证质量。<!-- source-family:SF-2026-ARXIV-2611-09825 -->

概率的低比特表示又有格式特有的失败：NVFP4 的 E4M3 block scale 在长 Context 的微小概率上可能下溢，把整块贡献归零；[该分支的必要方法与消融](https://arxiv.org/html/2611.09825v1#S3)把公共倍数折进指数，并为小概率块选择可表示的 scale，再由最终归一化抵消公共倍数。MXFP4 的 E8M0 scale 不继承同一失败解释。转置 softmax 与融合概率量化用于支付这些修正的执行费用，而非由“4-bit”自动取得收益；首步校准、额外 Query/scale 状态、混合精度与完整质量回归仍计费。有限模型的平均分接近 BF16 不等每任务无损，容量允许更多并发的峰值吞吐也不等固定负载的 kernel 倍率；格式、校准或总费用不合时，保留 FP8/BF16 与原 Attention 路径。

### Ch31：AsyncFlow字段ready/权重activate两段后，`模型与 rollout runtime 扩展后`之前

阶段变多以后，编排可以先把“本轮要读什么”与“哪一版权重何时可读”分成两类边，再选择硬件计划，而不把所有异步都藏进队列。一条图驱动分支用 typed containers 表达 completions、rewards、log probabilities 和 weights，轮内数据边保持无环，跨轮 publication 边才承载更新后的模型状态；对某个可训练模型设迟延预算 `τ` 时，第 `k` 轮 consumer 被绑定到 `max(0,k−τ)` 版，优化器更新仍保持顺序。将这张循环逻辑图展开后，再把具体 placement、DP/PP/TP、microbatch 与 Comm/Reshard 节点加入执行图。这样允许比较 actor–critic 是否共享、允许多少迟延与怎样执行的组合，却不是任意改变 RL 目标或搜索所有图拓扑。<!-- source-family:SF-2026-ARXIV-2611-09207 -->

预测时间只负责选计划，不能负责宣布依赖已完成。[受限图驱动 runtime](https://arxiv.org/html/2611.09207v1#S7)按真实 predecessor completion 与资源释放派发，并用执行 trace 核对计划身份、GPU binding 和每次消费的参数版本；近似内存模型的软惩罚也不能让超容量候选获得执行资格。模型校准、图展开、权重副本、reshard 和搜索均有费用，fusion 可能被重分片成本抵消。固定结构、同 runtime 的受限对照可以隔开部分跨框架差异，但一个迟延配置的末轮 reward 接近，不证明任意异步的学习轨迹等价；版本、容量或质量不合时，收紧迟延、减少融合或回到同步原流程，再单独验训练与生成端的数值一致性。

### Ch24：WaveFilter整段后、`跨轮复用还可以保存尚未提交的预测分布`之前

历史读取稀疏还可与当前块的深层计算稀疏分开。在 block diffusion 中，先用本块第一轮 dense forward 的 query 选择一份历史 K/V 子集，在本块后续去噪步复用；完整历史仍驻留，下一块重新选择，所以缩短 attended sequence 不等于压缩 stored cache。另一条轴先将当前块 dense 计算到较浅层，用原 decoding policy 从中间表示提出本轮应继续的 unresolved 位置，仅让这些 query rows 和已 resolved 位置进入深层。深层仍读取全部当前块位置，未被选中的 K/V 暂时沿用旧值，未选 unresolved 位置继续保留 mask、下一步再考虑；这不是删除 token，也不是承诺与 dense 相同的更新轨迹。<!-- source-family:SF-2026-ARXIV-2611-09239 -->

[这条双稀疏分支](https://arxiv.org/html/2611.09239v1#S3)用一次完整初始化、历史评分/gather、每步浅层选择与缓存维护，换较少历史读取和深层 row 计算。首轮与浅层仍是 dense，单步计时若排除首轮、或稀疏策略增加去噪步数，都可能夸大全生成收益；较稳定的 attention mass 也不证明关键证据不会漏。受测模型存在数学任务质量反退，稀疏预算、选择层和 query 保留率须随模型及任务联合验收。选择陈旧、任务质量或端到端费用不合时，扩大历史/位置集合、增加刷新或保留 dense 原路径；不能用较短读取集合批准永久逐出完整历史。
