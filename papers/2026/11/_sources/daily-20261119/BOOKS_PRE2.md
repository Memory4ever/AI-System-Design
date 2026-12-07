# Nov19 后续具体Books比较与窄稿（未写Books）

R48–R56必要层有效，仅补实际差额。所有写位先请求root，不预I/POST；5～6仍标准，仅确认的下面具体gap域局部深入。

## Moonshot canary — 拟仅报告

本次可采用的是精确canary的v1路由/字段兼容、前台/后台cancel边界及ACP preview持久绑定修正；continue不受target支持。Ch84的216–224已区分foreground结束与delegatedtask持续，228–243将workspace/真实effect与run身份分责，110–116分开稳定定义与临时有效overlay。此次API字面、默认值与给定版本correctness应留报告/升级检查，不把相似术语再造成一份通用状态机制；overlay修复只支持该capability装饰路径、未证并发/真实SSH。拟Only，不以已覆盖精确release为由假报NC，也不为版本事实造新Books段。

## FastFrames23226 — Ch24视频clean-pass段后、semantic-body-binding前，两段

现有248–255区分clean-pass提交与跨帧memory，但没有低分辨率readout替换codec和近似KV更新分责。拟稿：

状态写入纪律确定后，还须区分“何时提交”与“怎样计算这份待提交状态”。少步视频生成中，完整VAE解码和额外clean-latent前向可能比去噪本身更贵。一条[受限分支](https://arxiv.org/html/2611.23226v1#S3)固定主干，让低分辨率上下文化特征经小型因果读出器还原像素；另一网络则读取clean latent与各层noisy K/V，预测相对完整clean pass的残差修补。像素读出和历史写入因而可以分别学习，不能把省去原模块理解为这两份义务消失。

修补是相对teacher cache的近似，不是原主干输出逐bit不变；直接删clean更新或让模型沿用noisy cache仍会产生伪影。读出器还需逐模型训练，像素对抗目标、缓存修补及系统并行共同决定质量与延迟，不能将整栈收益归给单次前向减少。全部适配、teacher目标、codec/修补与full-cache稳态生成都计费；高分辨率、动作条件或细节超出验证域时，保完整codec/clean pass或较短可靠生成。AR单位与整clip、吞吐与交互响应也须分报，不从低时延单点批准任意设备实时或无损。

note拟`SF-2026-ARXIV-2611-23226`，v1§3–4/AppA必要R50；仅readout/cache更新具体gap域局部深入，未全repo/视频像素/实跑，真实POST待root。

## AGA23038 — Ch24 signed-flow09175两段后/endpointreward段前，两段

现有1378–1382已解释负advantage无下界与reference预算反馈，却没有movinganchor改变positive stationary target的冲突。拟稿：

用于稳定负反馈的移动anchor，还可能改变正反馈究竟拟合什么。对固定样本系数和已detach的anchor，设局部目标为`a‖v−u‖²/2+ω(a)‖v−v_a‖²/2`：正advantage若要求对任意anchor都停在原target，就需`ω=0`；负advantage若要求prediction-space梯度不随当前预测继续放大，则需`ω=−a`。[具名二次族分析](https://arxiv.org/html/2611.23038v1#S3)据此将正支保留为目标拟合，负支改为在移动副本处的一阶切线，得到按反馈符号切换的gate，而非用同一affine规则同时拉两边。

这只解开局部正支靶与负曲率的耦合，不证明神经参数全局收敛或模型不漂移。移动副本提供负支展开点，长期行为保留另由冻结预训参考承担，并应匹配实际CFG所执行的conditional/unconditional组合；velocity场匹配仍不等严格端点KL。额外副本预测、两支guidance、rollout与持出质量检查都付费，完整recipe比较还共同改变guidance和时间权重；高guidance后段退步说明强参照也非无条件安全。独立质量或更新稳定性失配时，保较窄反馈、原非负拟合与可信预训生成，不由高reward批准无限稳定。

note拟`SF-2026-ARXIV-2611-23038`，v1§3原math/4/AppB必要R50；仅已确认正负目标分责gap域深入，保detached/family假设/配套混杂，未复现；POST待root。

## π4 23144 — Ch23几何特征供光流段后/BA消费者段前，两段

现有1089几何条件两帧flow未承载“共享预测表面消除独立trackingdepth”的输出分解；不重复深度prior简介。拟稿：

几何与运动联合输出时，还可让运动消费者复用已预测表面，而不再独立回归另一份3D终点。先预测各view的camera-local pointmap、相机与scale，冻结几何分支，以其detached特征条件化运动decoder；运动只估image-space correspondence，再在目标view的pointmap上采样得到3Dtrack。[π4的受限设计](https://arxiv.org/html/2611.23144v1#S3)由此去掉独立trackingdepth或全局XYZ与自身重建surface不一致的一条来源，几何与运动decoder仍有各自参数，不能由共享encoder推出全部权重相同。

落在预测surface只是构造一致性，不证明pixel对应、surface或世界坐标真实；主导前景/弱纹理仍会混淆相机与对象运动，长序列和远origin误差也未解决。训练、metric-scale与motion监督、冻结先验及对应/几何读头都计费；真值可见点拟合scale/shift后的tracking指标，不代无对齐metric准确性。对应或几何支持不足时，保专用flow/传统几何优化、真实校准和原观察回读，不由单forward或较少参数批准实时、真实动力学和物理安全。

note拟`SF-2026-ARXIV-2611-23144`，v1§3/4.1/4.6/5/6.4–5/7必要R51；仅correspondence→同surface消费gap域局部深入，未全data/代码/复现；POST待root。

## 其余七项：三个不改与四个具体PRE（待root）

- Invoker22925拟NC：Ch25“从双向视频补全到可交互的因果少步Rollout”及其后historybank/selfrollout段，明确先causal适配再少步distill、teacher/student historymismatch、配套训练与真实controller分责；PrimeSim/WorldPlay相邻段也区分连续自产history与短窗teacher的来源。当前采用的分段训练/代理renderer边界由这些具体论证承载，不声称旧文已写本次critic/AdamWcarry配方。该recipe与steadycodec/CPU组合是报告证据，未隔离出需另添的普遍训练定律，保v1限定。
- M3OPD23034拟Only：Ch29蒸馏609–622已经拆prefix/teacher/局部目标与完整教师成本，本次同prompt先MOPD再MixRL的有限效果是特定起点/三域recipe，未控制串行teacher训练与全部预算；不能把均值小增量抽成先蒸馏再RL普遍最佳或新的RL目标。保逐阶段结果/失败边界在报告，不说精确recipe已覆盖，也不为openrecipe加重复段。
- SpikWM22981拟Only：本次positive/negative两流、regionalpooling与finitecontext membrane针对单步spiking架构的局部方案；已核新planning反侧有报告价值，但不能从能耗估算升级硬件路线，完整plan仍慢于LeWM。一般动作需可辨、表示须保controlrelevantstate在Ch25 Action接口/AIM与1116–1138已解释；当前证据不足提出更普遍脉冲编码选择定律，不为单模型code细节另加整条硬件/WM路线，不冒精确模块已NC。

### TransferOnce23085 — Ch23视觉记忆节中FlexMem段后/未知问题对象文本分支前，两段

现段已覆盖按问题回读clip以及问题未知时多问复用派生文本，但未有AV跨模态player评分/保原embedding的一次传输接口。拟稿：

同一媒体要在问题到来前准备、又供设备端反复问答时，按当前query选帧的入口不再可用。可以先将视频时空块与对齐音频窗作为player，用embedding覆盖的边际贡献估分，按模态utility分配预算，并对跨模态重叠下调权重；打分可用pool后的描述，交给语言消费者的仍是被选组的原embedding。[受限音视分支](https://arxiv.org/html/2611.23085v1#S3)把问题未知时的媒体选择与后续问答分开，不把共享memory变成所有未来问题的充分证据。

这种布局只在固定接口/媒体身份有效、多问复用足够时摊薄一次编码、打分与传输。MonteCarlo评分更准也未使QA单调改善，embedding范数和跨模态cosine只是代理，少见音频或视觉线索仍会被删；原素材还上服务器，问题留本地不等媒体隐私。预处理若被排除在线费用，payload除带宽的估算不能改称完整实网端侧时延；encoder、全量评分/存储、每次回答和独立遗漏回归都计费。查询覆盖或净预算不足时，保较宽载荷、原帧/音频回读与问题到来后再选的路径，不由一次传输或少tokens批准无损长期记忆。

note拟`SF-2026-ARXIV-2611-23085`，v1§3–4必要R50，6分仅AV预query选择gap局部深入；未真实device/实网复现；POST待root。

### HiT22962 — Ch24“一次求值内部压缩”MPDiT两段后/粗细并行分支前，两段

现MPDiT固定coarse/fine深度布局没有随input与denoisetime变groupcount的机制。拟稿：

一次求值内部的层次也可以由当前特征提出，而不固定哪些patch必须始终独立。先按learned affinity聚合hard groups，再以soft权重从全部输入pool成compact tokens，主干处理后用同一权重读回原位置并加skip；离散分区在反传中固定，梯度仍经soft读写到router。[HiT的受限分支](https://arxiv.org/html/2611.22962v1#S3)用跨设备批均group/input比例约束平均压缩，使图像和各去噪时刻选择不同组数，而非给每例硬token上限或证明分组可逆。

渐进、适度压缩与更多fine层可保质量，却分别增加中间tokens与计算；更强/更早压缩或hard readback会退步。主结果还配groupguidance与部分timegrid调整，不能把联合质量收益单归router；nominal目标组数FLOPs不是真实树构建、分派、尾时延或峰值memory。全部训练、threshold校准、affinity/soft读写、CFG两支和完整采样都计费；动态shape、细节或预算失配时，保固定层次/全细patch与较保守压缩，以实际生成质量和完整执行费用选型，不由语义外观或平均token率批准无损和实时。

note拟`SF-2026-ARXIV-2611-22962`，v1§3–4/A.6必要R55，6分仅动态层内group/batchbudget gap域局部深入；未devicebenchmark/代码复现；POST待root。

### BeyondCoGeneration22857 — Ch24共同音画去噪节首概念段后/TTS分支前，两段

现读域/codec时钟与同步分责未承载共同textfollowing可掩盖semanticjointness的具名反侧。拟稿：

两模态都遵循同一份详细文字，还不能证明它们彼此协调：若提示已经指定乐器，声音与画面可以独立选中同一对象。可将一个共同因子留未指定，再分别识别音频与视频实际实现的identity，并与同prompt跨seed乱配的基线比较。[受限semanticjointness诊断](https://arxiv.org/html/2611.22857v1#S3)由此将共享文字约束与跨模态共同实现分开；分类器agreement只是操作化指标，既不证明真实同步，也不能从近shuffle推出所有内部信息流独立。

改善这一接口可在原flow目标上，同时将每模态hidden对齐其自身与另一模态的冻结encoder表示，让AVattention有更可用的语义交换目标。有限LoRA对照提高协调指标，却伴部分文字、音频或视频质量退步；encoder/分类器同源也不能替独立听视验收。训练、双模态目标、采样判分与保原质量回归均计费，更多sharedfactors/多样性或时序仍需另验；条件支持或单模态质量不合时，保较明确提示、原顺序生成与较窄交互，不以更高agreement批准全面共同生成正确。

note拟`SF-2026-ARXIV-2611-22857`，v1§3–5必要R55，6分只具名评价盲区/反侧gap域局部深入，缺HTML表不采用未读数字，未原AV听视/复现；POST待root。

### CFG23025 — Ch24原始CFG构造段后/FlowMatching标题前，两段

现535解释CFG外推不保质量，未有基于遗漏因子的修复/诱发损害分母与跨model方向反转。拟稿：

放大现有条件差，并不等于修复任意未遵守的子句。可从prompt删去困难因子构造default，在同一带噪latent上比较full、default与空条件预测，读取模型对该因子的反应幅度，再对已失败与原成功人口分别统计repair和induction。[视频CFG的具名反侧](https://arxiv.org/html/2611.23025v1#S3)中，Mochi对rare composition的修复与否定/晚发生事件不同；但CogVideoX上增大scale会损前者、帮后者，所以故障类别不能替代当前model/配置的实际验证。

Demand只给反应大小，不给正确方向，也不是预先判单prompt失败的oracle；阈值为宽不确定性的局部operatingpoint，最初不共享seed的比较仍含采样噪声。还须计入default制备、额外早期denoiser、重采样、判图和被修坏的原成功请求，不能只报recovery。模型若使用distilledguidance embedding而非原两支CFGweight，增大同名参数又是另一干预；条件、净质量或成本不足时，保原scale、显式内容/时间修正与重生成，不从一模型的分类规律批准普遍修复规则。

note拟`SF-2026-ARXIV-2611-23025`，v1§3–8/AppD/J必要R54，6分仅具名修复反侧/口径gap域局部深入；未全附录/原视频像素/复现；POST待root。

## R60/R62后三项具体比较（待root，不预写Books）

### Moral circuits21705 — R87具体NC（下段为作者历史Only提案；root按长期control-map已有覆盖接受NC）

实际Ch15 373–393直接读回：head-bias审计之前已要求prompt/label/混杂共同绑定并主动打破耦合，配对activation/层位随机null/positivecontrol与无法判分人口；其它写入proxy/role随任务变分责。21705同cue、nonmoralnorm和descriptive/mirrorheadselection更具体，SAE低paircapture与hiddencategory方向也不同，不能称准确三因素或14dict已NC。其长期不变判断“组件效果/标签命名不能绕过匹配对照或把probe可读当唯一因果角色”已承载，本次特定短英文evaluationword、lay类别/给定margin及SAEdict选择不能新增一个普遍道德模块owner/稳定安全编辑规则。因此准入的具名moral/norm/cue反证保留报告，尤其pooled非每model等效/字典非模型全量，不再紧邻复制同一head审计规则；拟Only，不否定新增对照证据或假报完全覆盖，无写位请求。

### Scaling22351 — R82后拟Only，TRAIN-PRETRAINING/Ch28

实际Ch28 103–119 PPL同tokenizer/corpus/mask与不代下游、255–266曝光/目标权重的不同轨迹；Ch27 225–236 data mixture预算/梯度与不同域多目标及非通用最优。该文early/late是训练曝光时刻，绝不映成Ch23融合读拓扑。实际分解exchange/shift及早迟caption/textloss相反可支持本recipe，但数据改写/过滤、earlytransient/ratio1崩溃排拟合、300M/1B 56Btoken时序不足一个跨配方稳定选择器；正文推荐early普遍优超出所测。拟合框架/有限下游反侧留报告，非声称这些准确经验law已有NC。拟Only，不补公共law常数或Book稳定优化日程。

### EPM22294 — R82后拟I，MULTIMODAL-WORLD-MODELS/Ch25（申请一段窄位，未写）

实际Ch25 1181–1197从imagined transition/reward训练actor，接对象slots对policy/value与reward/dynamics；旧文未明确同份memory只在policy/value可见还可能不给reward学习相同事实，且reward必须消费本action后/新观测写前memory的时钟差。拟在对象worldmodel两段完整marker2511-14262之后、有限离线data规划段之前补一段+本人note，不改旧段：

记忆进入policy/value，还不保证想象的reward会使用同一份历史事实。可在真实replay中先用该action的测得运动推进前一份memory，再将这个transition的read-out交给rewardhead，避免下一观察写入或目标切换后的信息倒灌；想象时则用预测motion沿candidateactions推进同份localrelation，让reward与行为学习都读其变化。[EPM的受限同信息对照](https://arxiv.org/html/2611.22294v1#S3)中，所有arm已编码同memory，冻结不动的read-out直接送reward反而伤return；动作依赖演进与给reward的读口不是可互换的开关。额外open-loop真实future reward监督只训练rewardhead，不能说因此校准了全部dynamics；MiniWorld的独立rewardaccess增量仍未解，localstate也不模拟新观察/targetswitch。校准感知的simulatorlabels、全部想象/奖励head更新和真实回归均付费，read-out时钟、运动或净return不合时，保policy/value-only、原reward与短horizon真实反馈，不让历史可读本身批准可靠想象或物理提交。

本人note拟`SF-2026-ARXIV-2611-22294`：v1§3–7/A必要R82，6分仅rewardtransition-align/heldmemory反侧consumergap局部深入；保OL仅rewardhead、MiniWorld未解和校准/总费，未全B–J/代码/真实机器人复现；待PRE/实际POST。

### VisHead21839 — R83后拟Only，INFER-SPECULATIVE-DECODING/Ch48

实际Ch48 274–290 targetfeature选择/多模态depth聚合、proposal不能借commit与全搬运/训练费，及124–136错误prefix/verification界；已有长期接口是缩小draft仍以acceptedprogress与完整cost验收。但准确固定layers25/33、draft2/3四/八KVhead图像mask未写，不能称精准NC。单Qwen3VL/A100/batch/训练状态特定结果，B1没优势与B64scratch慢AR，层/头无通用应选多少或跨revision稳定规则；16%AR增益与DFlash回放限定留报告，不因head稀疏另开通用视觉路径知识owner。拟Only，保其具体机制准入与代价证据，不重核全部appendix/代码或造gap。

### EyeHeight21782 — R78后拟I，MULTIMODAL-WORLD-MODELS/Ch25（未写，申请窄位）

实际当前ActionRoPE段与其marker之后、LiveWorld离屏推进段之前读回；旧文限制footprint/动态/非平面相机，不含“恒高动作输入+初帧仍context时输出的新room-scale仍回归默认高度，以及局部floor-motion可与globalreconstruction分裂”的具名独立评价差额。此处不改变ActionRoPE论点，不把SANA修法泛化；拟两段+本人note窄位，未先写：

相机控制接口正确，还须独立验生成画面的观察几何：只输入水平平移和原地yaw，并保初始帧在context中，不保证新生成房间仍保持初始相机高度。[EyeHeight的受限反证](https://arxiv.org/html/2611.21782v1#S3)以跨帧共同尺度重建和地面平面读取高度比，再用已知恒高渲染、其他重建器与局部floor homography交叉检查；在部分Matrix-Game转动片段，floor纹理运动近似恒高，新补房间结构却对应更高的全局视点。因而命令pose、局部flow和整体场景scale应分别验收，不能由轨迹输入或画面连贯相互代证。

这仍是生成几何的代理测量：必须保地面可见/可重建人口和实际执行yaw，不能把重建器输出当真实3D。所测导航后果来自将推断pose变化重渲染到真实场景后的open-loop路径偏移，不认证闭环碰撞或物理控制安全。SANA-WM在所测设置下去早期文字guidance、平衡视点LoRA可改善高度，却存在真实/合成差和画质代价，RL代理reward改善也不等真实照片保留改善；标定、重建/分割、额外训练与完整生成回归均计费。高度、几何支持或质量不合时，保可靠camera/显式renderer、短段真实观察校正与独立controller，不把扩大context或减小guidance当普遍修复。

本人note拟`SF-2026-ARXIV-2611-21782`，v1§3–7必要R78，6分仅cameraheight约束/局部全局几何反侧gap域局部深入，保proxy与可测人口/nativeyaw/非闭环/质量代价；未全supp/代码/原视频像素/复现，待PRE与实际POST。

### Sketch21812 — R77后拟Only，MULTIMODAL-REPRESENTATION/Ch23与MULTIMODAL-GENERATIVE-PARADIGMS/Ch24

实际Ch23 70–88 encoder留差别/consumer真使用与probe分责、Ch24 FastFrames251–263像素交付固定费用和加速轨迹5346后已有终端质量不能由局部预算签字。它们未写固定prethought后的omission/render/同独立noise干预，所以不假报精确诊断NC。该证据在给定model-task中明确drawcausal/decorative/harmful（并跨model翻转）有用，但blind可用性/画后decoder、轨迹parser与selfabstain高度依赖任务，8step/stop3和10label tier并非稳定通用规则。具体有限干预、correlatederror与NFE/wall反侧留报告，所支持的consumer是否消费/完整终端费主线已有；当前不足添加“视觉思维越粗越好”或所有生成推理的统一工作流。拟Only，不否定局部因果证据，不因报告Only省必要反侧，也不强补新Books。

### BATMoS22028 — R75后拟Only，MULTIMODAL-GENERATIVE-PARADIGMS/Ch24

实际Ch24 5346后完整加速开头/离线prior与在线选择/ALLOT窗口传播/可训练cachemask数段，已要求明确statefreshness、轨迹偏差、模型solver步数变更后重校准、块数/FLOPs非完整服务时间。BATMoS准确缓存guidancedifference与保持每步conditional并非这些段精确已有，不能写NC；其主要新选择是12同benchmark轨迹的时间magnitude启发式排名和单整数prefix预算，非通用最优schedule或质量证书。单CogVideoX既有cache在同budget均分还略强，较低branchbudget显著反退，innerresidual仅给定runshape合法，未得跨模型稳定准入条件；这些实际质量/费用工作点留报告比复制一套固定索引更合适。拟具体Only，非因为5分少做/否定新意，不请求Books窄位或全supp。

### DWD22287 — R72后拟Only，MULTIMODAL-GENERATIVE-PARADIGMS/Ch24

实际读当前Ch24 251–273：FastFrames把“像素读出”和“历史写入”两个consumer与各自teacher/损失/费用分开，完整VAE/cleanpass保回退；5346后的加速轨迹段要求完整sampler而非局部feature/近似分数签无损。DWD与其不同：适配末主干+denoiseanchor/像素head，不是固定主干的两个轻量网络，也未负责cleanKV修补。故不报准确目标拆分已NC；但本日采用的是一组给定head/正末时刻/anchor调参及配套质量费用工作点，pixelmodel取消decoder不是一般决策（其本无decoder），强FLUX/大patch无足够新适用规则，质效收益也不普遍。现已存在producer–consumer分责与近似轨迹验收，精确训练recipe/非唯一decoder控制及多项反退宜留报告，不因“无需decoder”再增稳定机制段。拟Only，不声称DWD无新意或同FastFrames等价，不扩查全部附录造gap，不请求写位。

### InertialWorld22314 — R71后拟Only，MULTIMODAL-WORLD-MODELS/Ch25

已实际读Ch25持久状态1434–1526完整局部：1517的群结构分支在map写当前观察后按inverse ego搬运、velocitychannels推进外物，再从updatedmap读下一观察；1495附近对象bank写门与1530前后可见/不可见状态界分责。旧文已能解释carry与write不同、搬运误差不等真实dynamics，但没有精确coexisting Eulerian grid+canonical regionalcarrier及jointgate的新架构，故不谎报其方案NC。新证据的Full–Plain比较共同加入route/geometry/contact等aux与staging，不能将carry作为唯一因果；canonicalcarrier是learnedregion非物理object，当前实测为有限singlemainseed/小域，未给通用何时双视state优于单map的可迁移准入条件。因此具体组合/诊断反侧留报告，拟Only而非为一套模型另添“持久状态”名词分支；不否定机制新意/论文准入，不额外扫全附录造gap，不请求写位。

### 22564 Lost in Read-out — R67/R68具体NC

实际Ch23 70–88从encoder留差别、connector交可用位置到consumer实际使用三步，以及producer目标后的probe成功不等语言consumer使用，承载本次长期readout定位判断。单neuron近常gate闭式fit与heldout形容词位置、domainrefit/文本副作用的准确recipe仍报告，不谎报已写相同实验或通用无害编辑；Ch17一般FFN/gate不因“neuron”词命中另加owner。root R68实际同位核NC通过，无写入。

### CURE22561 — R69后拟Only，MULTIMODAL-WORLD-MODELS/Ch25

实际读Ch25 1215–1240和1346–1363：真实replay短展开/模型bias与支持、simulator采失败人口、真实失败更新dynamics但不模仿，以及高层搜索利用未支持区域/可信bank邻域proposal。已有主线足承载“视觉或低forecastcost不等规划可执行、真实支持不能由想象增加”及真实采数/全部rollout费用；但没有声称已覆盖CURE的utilityresidual×behaviorratio certificate、固定action估计或三干预路由。当前来源只支持受控support条件下的经验工作点，正式高概率附录/完整实施配置未见；把未核估计资格的证书另写通用Books会越界，也不能据有限模型宣布统一最优采数/重权/rollout日程。因此选具体Only而非假报精确NC；主文有用诊断与相反domain/真实数据proxy在报告保留，不因缺supp阻该标准命题，不请求新写位。

### VSpark22666 — R65后拟NC，MULTIMODAL-EMBODIED-VLA/Ch26与INFER-SPECULATIVE-DECODING/Ch48

实际读Ch26当前3715–3732完整闭环gate/动作草稿与容差分支：明确允许position/rotation容差接受就不继承严格生成参照，并保controller独立提交。实际Ch48 125–136拒绝后错误prefix计算只能作辅助proposal、不能提交；650–674 verifier-state/rejected candidates与历史logits均须新prefix重验，proposal不拥有commit。VSpark本次最有用的长期边界“动作近似不等token接受、被拒continuation可在纠正prefix下重验”已具体覆盖；不声称旧文已有其calibrated noise covariance、Markov promotion或三组件训练代码。当前配套draft输入/回归和扰动状态人口、所测BF16/FP32与速度/排除口径留报告，不为单recipe另造跨域通用优化顺序。拟具体NC，不写Books；不再扩必要层或所有附录。

### PanoEvo22733 — 拟NC，MULTIMODAL-WORLD-MODELS/Ch25

实际读Ch25当前1434–1526：persistent state开头分renderer与状态、LiveWorld离屏推进保imagined而非observation、Momentum段明确先推进共同reference world rollout再按target camera读同一时刻。后者已承载此次长期命题“离屏推进与最终观察路径解耦、共享一条生成世界轨迹”，并保inactive复制非持续模拟的具体旧约束。PanoEvo改用固定中心ERP全方向latent与frustum renderer，范围较窄而非已覆盖其准确新codec/attention或论文结果；其所有方向先演化并不等任意action可修订闭环。该单中心实现与renderer质量/状态反退留本报告，不把旋转更连贯另造状态truth段。拟具体NC，不新增Books。

### LoopZip22728 — 拟I，MULTIMODAL-REPRESENTATION/Ch23

实际读Ch23空间算子与权重共享段（当前4520附近）及4580–4610压缩/费用上下文。现循环CLIP段区分共享参数与执行位置，压缩段核语义/量化/参数删减，但未承载“同一个共享block的两个调用state应共同参与token选择和value补偿，修正生效时钟仍不同”。拟在循环CLIP段闭合marker之后、Edge split标题之前，两段；只请求此窄位+本人note，未先写：

参数共享还会使视觉token的删减必须跨执行位置联合验收，而不把第一次调用的重要性当作同一block以后调用的固定答案。同一组权重读取不同hidden state时，保留token的attention和输出误差都可改变；一条[受限looped-VLM分支](https://arxiv.org/html/2611.22728v1#S4)记录前两次既有调用，对注意合计选出共同视觉子集，再以同一value修正联合拟合两次原输出。这里复用的是参数与一份近似补偿，不保证两个调用的功能相同或剪后输出等价。

补偿只在第二次调用应用，第一次输出与cache不回写，整个block结束后才压短后续序列；不能把“不额外调用block”说成首轮已经只读短序列或零代价。早期大候选、attention/output记录与共轭梯度解算都计费，全调用平均token预算也不同于每层同一硬上限。更多拟合调用在所测模型上更慢且质量非单调，较高平均任务保留率不是逐例证据保真；质量、调用状态或净费用不合时，保更多视觉token、原dense路径或较低剪枝，不由共享权重批准一次重要性永久有效。

本人note拟`SF-2026-ARXIV-2611-22728`；精确v1§3.2/4–5.5必要R60，6分仅共享调用选择/补偿时钟gap域局部深入，保首次不改/第二次修正/CG费用与非单调反侧；未全appendices/代码/复现，待PRE/实际POST。

### PCRG22717 — 拟Only，MULTIMODAL-GENERATIVE-PARADIGMS/Ch24比较

实际读Ch24缓存/稀疏职责：4379–4383已有按首轮选择历史读取与后续query rows/沿用旧KV、明确不是删除token/存储压缩，并保初始化、刷新和质量退步；2899–2914编辑分支区分条件token/gather、全局背景与最终媒体验收。它们不声称已写PCRG的精确reference三tier或局部VAE×VLM选择规则。此次采用界是单H3蒸馏INT8工程工作点：冗余与重要性的启发式组合、参考视频/编辑/图像不同删法以及同seed未剪proxy的速度保真取舍；未给跨模型稳定重要性或无损条件。因此不把所有三角色都重新列成普遍缓存机制，也不谎报精确实现NC；这组配置/消融留报告，拟Only。必要R62通过，未为Books扩全代码/公式/bench。
