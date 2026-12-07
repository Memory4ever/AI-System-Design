# 本日有界模型、系统、多模态题摘分流

nov06_author完整读取本表75个唯一身份的标题与摘要。均从十二官方分类首个Thu5Nov2026日段的主线相关标题导航恢复；不把589导航全变逐项队列。原件`abs-2611.<ID>.html`。同批77个取件身份中06634已有首批、06343属于AI片，均去重不重计；此表75项与CL61/AI65/首批8须最终按精确ID归并（首批05389 N亦在其中）。

K仅具体贡献准入，仍需日期/去重与相应必要审阅；评分是拟采用新增命题，不借成熟原则/组件数量升分。N不评分；标准不因可能Books强行加深。文中数值均未在AB阶段采用为证实结果。

| 2611.ID | 分流 / D+R+U | 原约束 → 新增 → 改变的选择，或具体N理由 |
| --- | --- | --- |
| 06828 | K 2+2+2=6 标准 | GPU适配GDN/KDA在TPU宽tile/vectorunit失配→256key+groupedvalue、64channelgate/blocksolve矩阵化→operator表达/头共享与hardwaretile协同 |
| 06837 | K 2+1+2=5 标准 | rollout行为分布须昂贵多次AR→contextactivation到answeractivation distributionforecast→低费预测可保存何种行为信号，不能当真实rollout替代 |
| 06759 | K 2+1+2=5 标准 | previous-weight-centered L2不保单任务diaglinearnet sparsitybias→weightedL2理论/实验恢复稀疏教师中程优势→continualregularization中心与结构分开 |
| 06718 | K 2+1+2=5 标准 | gradientflow守恒不适用finite-stepEOS→centralflow covariance诱导有限维drift→不能把连续对称守恒直接当实际GD不变量 |
| 06681 | K 2+2+2=6 标准 | unlearning snapshot output匹配不保feature→一headgradientstep可破匹配/小量删样本需新feature→评价包含后续adaptation及feature recovery |
| 06661 | K 2+1+2=5 标准 | splitaccount内容检测漏campaign→arrival/completiontiming还原dispatcher→账号关联可用流量结构但pinning规避/吞吐代价必须核 |
| 06606 | K 2+1+2=5 标准 | voting不steer、beam放大verifier错误→双signal acceptance/resampling+多trajectory→近似tilteddistribution下多样性/验证权衡 |
| 06598 | K 2+2+2=6 标准 | rank/weightreconstruction不度量行为bits→reloadcompressedadapter保持heldoutgain的operationalrate随dataset-receiver换序→压缩验收对象为行为/接收者配对 |
| 06542 | K 2+2+2=6 标准 | blackboxteacher无logits、固定PI策略随student失配→repairutility演进PIstrategybank+privilegedteacher→feedback购买随训练state分配 |
| 06512 | K 2+1+2=5 标准 | 早停当前accuracy会错杀latewinner→weight/checkpointrepresentationforecastfinalperformance→异质population与简单当前分数的适用边界 |
| 06476 | K 2+1+2=5 标准 | DPOmargin增加常被统一解读capabilityloss→多seed三task/等效检验与NF4-fp16margin轴差→loss/format/taskselectivity分验而非单alignmenttax |
| 06438 | K 2+2+2=6 标准 | CoT短长泛化解释不清→sharedstepcomposition risk/estimation界及反例→区分系数不随T与总risk仍随T、条件state支持 |
| 06372 | K 2+2+2=6 标准 | 难题越给预算在hardworkload低效→invertedU marginalgain、先验信号/falseacceptance条件→先问可解性信息质量再选allocationpolicy |
| 06255 | K 2+1+2=5 标准 | fewstepnoiseoptimization逐样本搜贵→learnedresidualtransport+normprojectedKLbound→离线摊销noise控制；只采用text-to-image域，protein结果不纳入 |
| 06108 | K 2+2+2=6 标准 | 全latent失精度/全text贵→gating选择anchorverbalization+curriculum/RL→显式/隐式reasoning的动态接口 |
| 06084 | K 2+2+2=6 标准 | hybridprompt全层写cache/whole recurrentstate搬运贵→浅层emitter写深层memory、sink+低秩state→prefill深度与decode状态表示独立预算，不能误写KV压缩 |
| 06082 | K 2+1+2=5 标准 | fastadversarial训练loss看不出多步robustness崩→nearflatweightdrift与EMAresetguard→validate不同attackobjective而非只训loss；局部CIFAR不外推LLM安全 |
| 06055 | K 2+1+2=5 标准 | quadraticsoftmax复杂度界依维度/temperature→fixedd任意正temperature近MIP界及同维reduction→理论近线性不能外推真实大head/kernel运行 |
| 05942 | K 2+1+2=5 标准 | 保entropy不一定解RLplateau→implicit-targetsharpness、perprompt固定rewardbudget的有限Gconcaveobjective→advantagegap随成功率调节，clipped实现非exactobjective |
| 05835 | K 2+2+2=6 标准 | call费用事后才知且tail可耗尽总预算→Kbitquantilecost/conservativebandit penalty随实际spend调节→pathwise停止前的quality/cost与校准依赖 |
| 05724 | K 2+1+2=5 标准 | drafter所有token只onepass→uncertainty引导并行extra-pass候选树→多给hardtoken计算不必target串行等待 |
| 05655 | K 2+1+2=5 标准 | SAEfeature对应/whole-dictionary差异/有限sample不统一→energyweightedOT同时定义匹配/拆分/误差与jointdocumentbootstrap→context变化下featureidentity与不确定性分验 |
| 05609 | K 2+2+2=6 标准 | OPD近INDteacher被当capabilityconsolidation→跨taskOOD保留负结果与coverage/teacherbottleneck控制→蒸馏验收另测外推/组合，几何patch非普遍修复 |
| 05591 | K 2+2+2=6 标准 | fixedGRPOgroupbudget/heuristicstop→conformalthreshold+periodicrecalibration的coverage/stopping条件→rollout预算可调但保证有交换性/改善假设 |
| 05748 | K 2+2+2=6 标准 | rollout/train GPU demand不同且trial自身付费→同tokenworkloaddefaultgovernor预测、分phasefrequencycontroller→GPUenergy/validtoken与throughput一起优化 |
| 05642 | K 2+2+2=6 标准 | realtime57Bvideo每call重复wholeKVwork→ring/write-timeRoPE/FP8、resetdelta、GEMM-reducefusion/decoder独卡→cachework搬到写时及latencycriticalpath，须保资源/rollback/生产筛选分母 |
| 06019 | K 2+2+2=6 标准 | diffusiontemporalreuse增加复杂mem→outliertokenupdate映dense systolicpipeline→algorithm-accelerator共设计可行性，需分仿真/实硬件 |
| 06079 | K 2+2+2=6 标准 | 静态TSP无硬件dynamicresolver→显式time参数IR验证+tensorplace/cycleschedule联合ILP→时刻是正确性约束而非一般GPU调度hint |
| 05971 | K 2+2+2=6；真实披露约束受影响域深入 | CVM内机密不保Agent外发→exactpayload/recipient/reason先tamper-evidentdeclare+IFC/attestation→confine-or-declare是可审核披露而非不泄露保证 |
| 05380 | K 2+2+2=6；日期/版本先恢复 | visualARblockKVoutliers不同LLM→feature×block分组与projectionbias/RoPEscatter归因→量化粒度应服从blockgeneration；Comments具名ICCV2025preliminary，先核本窗差额 |
| 05991 | K 2+2+2=6 标准 | defaults比较把chunkedprefill混成cache架构收益→matchedprefill/internalcontrol/queuegrowth模型→公平servingbench要同时匹配配置和负载/运行时长 |
| 06727 | K 3+2+2=7 深入 | 只停源或全停都不控制跨agenttaint→垂直权限树+横向consumptionDAG、alert后fence-then-prunecut→执行边界与数据血缘共同限blast radius，非检测前全安全 |
| 06918 | K 2+2+2=6 标准 | VLA继承固定视觉终点易丢controlsignals→patchconv/nativejoint多层视觉供actionexpert→是否需固定encoderendpoint可受控比较 |
| 06901 | K 2+2+2=6 标准 | JEPAdistributionregularizer可保staticidentity丢statechange→randombackground受控反例+sameepisodemotioncontrast→worldmodel表征需controlrelevant动态区分 |
| 06844 | K 2+1+2=5 标准 | 固定单视觉层/固定跨层连接→每LLMlayer按stategate全ViT层→visualgranularity路由需显式建模 |
| 06838 | K 2+1+2=5 标准 | fixed/randomARimageorder忽视结构依赖→global/localcontext决定nexttokenlocation→生成顺序是可学设计轴而非固定外参 |
| 06817 | K 2+2+2=6 标准 | 人视频规模未必转robotgeneralization→50Khumanonly与human-robotjoint/visualgoal对照scaling→数据混合/目标condition与外推须分别判断 |
| 06796 | K 2+2+2=6 标准 | student-score中间分布失配→velocityadversarial统一不同matching目标/partialtrajectory监督→fewstepdistill应匹配真实studenttransition |
| 06854 | K 2+2+2=6 标准 | screenshot多visualtoken temporalredundancy→jointspatiotemporalrouter+actionprediction损失→压缩动作所需视觉而非uniformresolution |
| 06840 | K 2+1+2=5 标准 | T2Icountmetric不能区分looselyfollow与忽略数字→samenoise/counterfactualcount、人盲count与metric反例→objectcount控制应测条件因果方向非仅exactmatch |
| 06748 | N | explicitworldbrain维护state+segmentrenderer与新outofsight任务，题摘未给超既有VLM计划/渲染组合的新状态更新机制或可归因边界，不因worldstate词自动准入 |
| 06741 | K 2+1+2=5 标准 | 多turnediting累积drift→earlybaseflowanchor/trajectorytailpreservation自rollout训练→保护位置与生成prior的取舍 |
| 06518 | K 2+2+2=6 标准 | subjectivefixedreward可刷且跨regime不稳→phase/conflictgating+上轮trace可靠性限定下轮weights→rewardmemory只校准primitive而非更新rewardtruth |
| 06653 | K 2+1+2=5 标准 | actionshape合法不保axis/scale语义→matchedfalsepositive下joint/conditionaleffectrelation诊断、跨robot失败→interfacecontract验收限offline闭词表 |
| 06544 | K 2+2+2=6 标准 | GUIstate格式不能同时含layout/semantics/location→type-aware渲染标注TSM+actionconditionednextstate→预测state与真实postactionUI的接口 |
| 06415 | K 2+1+2=5 标准 | 单entropy静态confidence不足→轨迹高置信与局部跳变触发visualrealignment→诊断/再次取证时机须与真实hallucination分验 |
| 06377 | K 2+2+2=6 标准 | 高压缩后重建全KV不省attentioncompute→clustercenter/sharedheadchannelcoeff及K-output-v-V-reconstruction拟合→同压缩表示兼容mixed-dimensionalattention |
| 06247 | K 2+1+2=5 标准（root决定性core纠偏） | heteroscedastic latent预测与crossmodal EP adversarial项形成具体表示目标取舍；只有XSIG项unpaired、predictor/NCE仍需对应信息，variance未验calibration；原按遥感/损失组合N理由撤回，不扩领域应用路线 |
| 06141 | K 2+1+2=5 标准 | 3D训练guidance与supervision同resolution但部署coarse→high失配→RoPEguidance保持512/geometry1536监督→生成几何的condition-target分辨率解耦 |
| 06120 | K 2+2+2=6 标准 | actionvideo局部接触响应弱→responsefield+featuredelta/temporalattentionpositionbias→局部预测的动态如何真正进入rendering |
| 06149 | K 2+1+2=5 标准 | textembedding训练不能直接读videoembedding→textonly时间任务与testmodalitygap、nearesttextentitymap局部恢复→crossmodal共享空间不保可互换 |
| 06083 | K 2+1+2=5 标准 | omni直接听audio被当瓶颈→ASR+agenticVLM视频查证局部对照→modalityexposure和searchbudget区分；未先采用榜单归因 |
| 06070 | K 2+1+2=5 标准 | 多参考3Dtexture correspondence不明→RoPEspatialsemanticrouting+local/globaldedupattention→position可承载引用寻址但不新增参数不等免费 |
| 06047 | K 2+1+2=5 标准 | singleimageattentionprune不迁多图→同tokenleave-in/delete反侧及query/crossimage/representativeness平衡选择→attention不能作多图重要性真值 |
| 05917 | K 2+2+2=6 标准 | video稀疏attention逐步选block贵且缓存maskstale→全keycompensation+offlinepositionexactbudget/每步reassigncentroid→区分固定精算位置与动态误差补偿 |
| 05893 | N | prompt/keyframeanchoring+多generator按metricrouting的challengepipeline；无新归因、稳定机制或失败边界，仅榜单第一不足 |
| 05755 | K 2+2+2=6 标准 | singlepassCFG丢base/guidance可分接口→双LoRAhead共享pass与multiscaledistill、postpass任意scale→少pass仍可控但extremescale误差放大 |
| 05648 | K 2+2+2=6 标准 | diffusionadversarial只用imagefeatures→已看图textstream可按aspectcue作critic→语义条件改变判别表示而非仅拼新loss |
| 05451 | K 2+2+2=6 标准 | discreteUMM细节量化瓶颈→continuouslatentinterface+LoRA/dualobjectiveflowteacher蒸馏→保backbone语义的生成范式转接 |
| 06453 | K 2+1+2=5 标准 | driving乘法score奖contact闯过不罚该停→certifiedfactoraxis分别commit/competence曲线→闭环安全评价分开冒险与能力，局部sim不授物理安全 |
| 05847 | K 2+1+2=5 标准 | JEPAlatent欧氏distance不保temporalprogress→offline triples marginmetric/frozenworldmodel→规划cost单独学习不必变hierarchy |
| 06905 | K 2+2+2=6 标准 | robotRL只适单task未证generalistimprovement→控制value/policyextraction/taskmix/resource的多taskonline评价→valuebased与训练taskdistribution决定未见任务迁移 |
| 06908 | K 2+1+2=5 标准 | teleoperationdatalinearhumanhours→proceduralhome视觉语言motion合成→sim-data scale与physicalzero-shot能否替代采集的局部证据 |
| 06881 | N | VABAR任务标准/33skills/referenceprogram与普通baseline，无specificnewfailure或机制边界，不因roboticsbenchmark新颖准入 |
| 06863 | K 2+1+2=5 标准 | retryfeedback收益可能来自resample/guidance→固定failure/totalbudget与mismatch/staticcontrol→repair须证明failure-specificfeedback增益，保不显著非等价 |
| 06768 | N | physicalexplore→memory/skills→code refinement再deploy的框架组合和总体成功率，题摘未给新执行机制/模块成立条件或具体归因差额 |
| 06710 | K 2+2+2=6 标准 | 单GPU单优化不能预测VLA部署→七VLA/四GPU family多optimizationinteraction测量→stack优化须按现有bottleneck/executionmode重测 |
| 06673 | K 2+1+2=5 标准 | tactileimage混多physicalcue难归因→同demonstrations/backbone分RGB/depth/markerflow/fusion→cuefactorization及stage取舍局部证据 |
| 06654 | K 2+2+2=6 标准 | stagebottleneck只解前项才暴露后项且finetune遗忘→stagefailure objective/validatedofflineRL/weightinterp retentionpromotion→递归能力继承的接受域 |
| 06475 | K 2+1+2=5 标准 | fixedtargetbench可绕history→laterconstraints由prioraction决定→mobilemanipulation评价必须绑定行为历史而非单静态目标 |
| 06447 | K 2+1+2=5 标准 | actionloss容易visualshortcut→interactionchange候选+offlinesegmentation生成attention/contrastive双监督→训练期perceptionguidance与action目标分责 |
| 06118 | K 1+1+2=4 关闭 | frozenpolicy/dynamics只更新physical latent的在线systemidentification与未见COM成功率约30%，局部适配边界，不展开全方法 |
| 05838 | K 2+1+2=5 标准 | validationactionloss忽略recoverability与偏离后reference失效→stateconditionalaction阈+runningproduct→rollout-freecheckpointproxy应降权后续不可达reference |
| 05571 | K 2+1+2=5 标准 | videolatentaction先学表示不为控制服务→actionmodel/policy/decoderjointtraining→actionfreevideo表示按可解码/可学policy共同优化 |
| 05567 | N | MESA/BiMESA分泛化axis、扩task/demonstration与baseline榜分，未给新的失效机制/超常规分层评价的反证；不以52%分数单独准入 |

普通待办：K必要/日期/Books处置与最终Report审阅尚未全齐。P/具名早正文差额另由canonical及root日期恢复记录，不把普通未做改终态保留。
