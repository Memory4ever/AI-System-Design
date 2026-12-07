# 后续主题有界题摘筛选（作者，候选池未冻结）

## 两条定点日期线索（Nov20恢复，不扫额外分类）

本日正常RAW_abs_21705/21702与REQUEST均HTTP200且晚于窗尾，完整标题/摘要实际读。官方Wed18Nov cs.CL new21705与cs.CR new21702由root定点原件独核，非Nov17提交即公开/非别日报结论；21702不扫全cs.CR。

- 21705 [Disambiguating Moral Circuits and Moral Features](https://arxiv.org/abs/2611.21705v1)：moral prompts的patch/SAE效果可来自道德content、一般normjudgment或cueword → 同词/去词、非道德norm/descriptive、分开heads与dictionary/hidden类别方向 → 改变组件命名和可读性/因果特异性解释，不是agent eval。2+1+2=5标准准入，root R85通过，必要只相应设计/结果/直接反侧，不全附件。
- 21702 [Watermark Evidence under Open-Weight LLM Modification](https://arxiv.org/abs/2611.21702v1)：作者原拟仅benign selection后独立certification可靠性，但该分离本身属成熟holdout重验原则，AB未证明新的独立可靠性合同；核心增量仍抑制优化，不开展该操作/实现/复跑。root R85具体贡献前置N，不评分/不计候选；非访问受阻、非已证明全部方法无效，不采用AB数字或保证，不展开正文/安全操作。

213条宽regex命中只是跨分类相关标题导航，不逐条建立AB/closure/Methods队列。以下是从实际标题语义发现的具名模型、多模态/生成/世界模型机制线索，已完整读精确v1题摘；不把AB数字当必要证据。RAW_abs_*有本日正常HTTP200及请求时刻，均晚于窗口结束。下表保初筛过程，当前结果以本段及REVIEW R49–R62为准：26项为24P/2N（23177、23155）；24家族官方Nov18区段资格已核。SpikWM实际2+1+2=5；22925和22287仅采用可核精确v1，v2提交时刻不等版本公开。已通过日期的同日同family仅去重不继承结论。

## 第一组六项：完整题摘实际读

| ID/标题 | 具体准入链或N理由 | 草案 |
| --- | --- | --- |
| [2611.23226 FastFrames: Video Generation at Interactive Latency](https://arxiv.org/abs/2611.23226v1) | AR视频把VAE decode/KV更新视为固定开销 → profiling指出其主导端到端时延并替换轻量路径 → 要重估只减denoise步数能否满足交互，以及替换后的质量/延迟取舍；不是因36ms数字收 | P 2+2+2=6标准，具体替换机制/质量及完整成本待必要读 |
| [2611.23177 Déjà View: A Shared Working-Memory Model for Visual Tasks](https://arxiv.org/abs/2611.23177v1) | 完整AB采用dynamic activity+temporary feature associations、显式任务cue，在五种记忆/识别任务测delay/distraction/history及40短trial；没有明确给出相对既有recurrent/associative memory的新增存取规则、能力形成解释或反证。联合答对率随问题数下降/历史增加false alarms本身不足改变主线模型设计；不是因小模型或非LLM排除 | N，限当前题摘贡献判断，不授方法无效/全论文无创新 |
| [2611.23155 TextSphere](https://arxiv.org/abs/2611.23155v1) | class-conditioned hyperspherical sampling缺自由文本alignment → 保球采样而加AdaLN CLIP与alignment+uniformity联合目标 → 需要区分重建改善与生成分布质量、目标几何和少步取舍，而非仅把CLIP接入新任务 | P 2+1+2=5标准；必要核目标相对baseline增量与rFID不代gFID反侧 |
| [2611.23144 π4: A Foundation Model for 4D Scene Geometry and Motion](https://arxiv.org/abs/2611.23144v1) | 跨视图geometry与motion分别恢复可能不一致 → geometry-conditioned motion先估image correspondence再由target geometry提升3D、sharedbackbone联合表示 → 要核共享条件关系/长视图外推的成立条件；不按foundation标签或排行准入 | P 2+2+2=6标准；限通用多视图表示机制，不扩所有视觉应用 |
| [2611.23085 Transfer Once, Ask Locally](https://arxiv.org/abs/2611.23085v1) | query依赖剪枝难共享一次传输多问题 → block/audio-window Shapley embedding coverage与cross-modal redundancy calibration，保原embedding作query-agnostic memory → 需比较构建成本与多问摊销、模态遗漏和device时延，不预授隐私保证 | P 2+2+2=6标准 |
| [2611.23038 When Anchors Shift the Target](https://arxiv.org/abs/2611.23038v1) | moving-anchor稳定负advantage会移动正反馈target → affine quadratic family给出两目标不兼容条件，并以negative tangent/positive target拟合的advantage gate分开 → 要改变稳定更新与保留行为各由谁承担的解释，核定理假设及质量反侧 | P 2+1+3=6标准，理论必要假设/主要反侧足即停，不默认全附录 |

每项拟P的公开日期、必要方法/评价和Books均未预签。新批送root按具体增量校准后再展开。

## 第二组20项：完整题摘实际读（下表初筛过程；独核结果见首段）

| ID/标题 | 旧约束 → 具体新增 → 需核改变的判断 | 草案 |
| --- | --- | --- |
| [23034 M3OPD-Reasoner](https://arxiv.org/abs/2611.23034v1) | mixed-domain训练未必保各teacher → 同prompts比较GSPO domainteachers→MOPD→同数据MixRL连续阶段 → 核teacher分工/蒸馏后同数据是否仍有增量及配套预算，不按openrecipe标签收 | 2+2+2=6标准 |
| [23025 Larger Guidance Scale Repairs T2V](https://arxiv.org/abs/2611.23025v1) | 提高CFG并非通用prompt修复 → rarecomposition/negation/lateevent对照与earlydenoiser demand阈值 → 指导重采样vs提高scale的条件，核拟合/heldout与固定修正probe | 3+1+2=6标准，具名反侧局部 |
| [22981 SpikWM](https://arxiv.org/abs/2611.22981v1) | 单步spike抹动作方向/运动 → regionalencoding+BiSpike action+带组时间常数subthreshold history → 核稀疏计算是否保可规划state/action区分及估算能耗条件 | 2+2+2=6标准 |
| [22962 HiT](https://arxiv.org/abs/2611.22962v1) | pixelDiT固定patch序列压缩/表示受限 → 动态group token/ungroup与batch平均compression budget，随图/timestep变 → 核端到端层次生成与固定token预算的真实质量/训练成本取舍 | 2+2+2=6标准 |
| [22925 Code World Model2/Invoker-Render](https://arxiv.org/abs/2611.22925v1) | 四步蒸馏与selfrollout漂移叠加 → 先causal/distill用真视频history，再continuousselfrollout的ProForcing，sharedproxy接口支持粒度选择 → 核何阶段解决哪一误差及长rollout/serving代价，非30min数字准入 | 2+2+2=6标准 |
| [22857 Beyond Co-Generation](https://arxiv.org/abs/2611.22857v1) | 详细prompt让独立遵文伪装AV协调 → underspecified details intrinsicjointness评价+JointREPA跨模态alignment → 核jointness盲区与后训是否真正改善共同实现而非textfollowing | 3+1+2=6标准，具体评价反侧 |
| [22733 PanoEvo](https://arxiv.org/abs/2611.22733v1) | 离开视野的场景无状态演化 → 全方向panorama latent持续evolve再directionrestrictedattention渲染view → 核持久世界更新与高分辨render分离的可行边界，非排行收 | 2+2+2=6标准 |
| [22728 LoopZip](https://arxiv.org/abs/2611.22728v1) | sharedlayer多调用token重要性/输出误差不同 → 前两现有调用attention聚合选token、sharedvalue correction联合拟合两状态 → 核单调用剪枝在loop中的失效与多状态近似费用 | 2+2+2=6标准 |
| [22717 PCRG](https://arxiv.org/abs/2611.22717v1) | 静态reference仍随每step全attention → latent冗余+conditioner importance分prune/cache/keep，保RoPE位置 → 核删reference与只缓存K/V各自质量条件及与8step/int8叠加成本 | 2+2+2=6标准 |
| [22666 VSpark](https://arxiv.org/abs/2611.22666v1) | 近似同动作token仍被strict verifier拒绝 → calibratedactionnoise rollout/featurealign/rejectedcontinuationreuse改draft → 核动作tokenizer覆盖与lossless验证语义是否仍成立，非新VLA场景替代机制 | 2+2+2=6标准 |
| [22564 Lost in Read-out](https://arxiv.org/abs/2611.22564v1) | VLM好坏回答不佳未必缺quality表示 → 层probe加单neuron closedformedit、heldprompt/反向/transfer失败 → 核表示可读与答案readout分责，不把linearprobe当cause单独准入 | 3+1+2=6标准，必要干预反侧局部 |
| [22561 CURE](https://arxiv.org/abs/2611.22561v1) | perceptualrealism不能保证规划决策 → support相关certificate区分upweight/moresampling/newexploration → 核certificate假设/decisionregret与视觉质量的反侧，不授任意安全认证 | 2+2+2=6标准 |
| [22314 InertialWorld](https://arxiv.org/abs/2611.22314v1) | 每frame重建遗忘已有证据 → Eulerian grid+canonical Lagrangiancarrier按actiontransport，再gate新旧state → 核persistentstate怎样影响长rollout及transport/gate代价，非惯性比喻收 | 2+2+2=6标准 |
| [22287 DWD](https://arxiv.org/abs/2611.22287v1) | 同denoise输出兼顾sampling与pixel重建 → 保原samplinghead/anchor，仅finalstep独立linear pixelhead+末blocks微调 → 核分责后decoder移除/质量与训练费，不把无decoder标题当等价保证 | 2+2+2=6标准 |
| [22028 BATMoS](https://arxiv.org/abs/2611.22028v1) | 相同denoiser次数在不同time分配质量不同 → 保samplingupdates按magnitude temporalrule fresh/cachedCFG、单整数预算 → 核equalbudget分配与全部质量/额外profiling费，不按20%数值收 | 2+1+2=5标准 |
| [21812 Sketch Dont Paint](https://arxiv.org/abs/2611.21812v1) | fullrender不一定有因果推理价值 → 只变render的干预分causal/decorative/harmful，少步sketch+vote/小样本tier选择 → 核视觉thought是否必要以及准确率/预算的反侧 | 3+1+2=6标准，具名干预域 |
| [21782 Every Camera Grows Up](https://arxiv.org/abs/2611.21782v1) | startframe在context也未保cameraheight → calibratedheight/rotation/floorhomography/CFG/平衡微调反侧显示生成geometry回人眼prior → 核viewpoint持久性与导航决策偏移，保非唯一原因/画质代价 | 3+1+2=6标准，具名设计反侧 |
| [22351 Scaling Laws for VL Fusion](https://arxiv.org/abs/2611.22351v1) | early/latefusion凭经验选 → 分baselearning与modalitycompetition distribution shift建losslaw → 核固定data/modelscale的text/vision权衡和预测适用域，不授所有架构scaling | 2+1+3=6标准 |
| [22294 Executable Perceptual Memory](https://arxiv.org/abs/2611.22294v1) | 旧perception只供policy/value不够预测动作后果 → 显式state随imagineddynamics演进并给reward，transition对齐/openloop奖励监督 → 核记忆消费者的位置而非泛长期memory收益 | 2+2+2=6标准 |
| [21839 VisHead-Spec](https://arxiv.org/abs/2611.21839v1) | 高batch多视觉draftattention成compute瓶颈 → 少数固定KVheads读target顶层visual，余head仅text → 核acceptedlength与batch依赖的draft计算/吞吐取舍，非视觉版speculation直接准入 | 2+2+2=6标准 |

上述20均有具体待核增量而非仅主题映射；评分不借长期原则。全文/所有版本/Books未预签，独核校准后每篇只必要支持与直接反侧，不因数量扩高分或默认深入。
