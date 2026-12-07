# 其他模型与系统主题：完整题摘语义筛选

仅Nov10官方导航中的相关/含糊标题；原件[129完整AB](./OTHER_MODEL_SYSTEM_AB.json)。这是分批贡献门，非129候选队列。Y为潜在贡献清楚、仍待本窗身份/notice/证据；N在候选分母前关闭；P仅决定准入事实含糊，限定一处核心后停止。未列条目仍普通工作，不默认为保留。评分在日期/去重后另给，不把本表当Methods。

| ID | 门 | 原约束 → 实际题摘增量 → 需核判断 |
| --- | --- | --- |
| 2611.12884 | Y | 群体风险只靠总data量不可控→Gaussian allocation给subpopulation资源配置条件→需按群体分配而非只加总样本 |
| 2611.12869 | Y | 深度/宽度可能解释PRH alignment→caption cleaning与独立尺度对照→需重审通用表征汇合的来源 |
| 2611.12835 | Y | 固定monitor可被单边规避→ePoG将monitor/verifier错误置于零和评价博弈→判错不得反向诱导危险动作的条件待核 |
| 2611.12799 | Y | 后训练遗忘不等只缺更多最终teacher数据→saved checkpoints在student-state有互补coverage/locality→distillation应核teacher阶段与可见states |
| 2611.12732 | Y | 单核心定点已核contrastive backward/inverse共同约束与MSE/单项factorial反侧，非只防collapse；见ONE_CORE_GATE.md，不授SInformation全局最优 |
| 2611.12729 | Y | PostLN高LR稳定不只初始化→方差正则控制LN Jacobian→需核深度与稳定区间的替代设计 |
| 2611.12643 | Y | 模拟器有偏不宜直接作目标→control variates只降variance不改变真实target→sim使用可拆目标偏差与估计效率 |
| 2611.12567 | N | 已知旋转群律层+残差用于经典机器人校准；AB无基础/VLA/worldmodel机制的具体增量，仅系统类比不足 |
| 2611.12530 | Y | 完整RTRL代价高→temporal kernel近似在线梯度并显式权衡temporal bias→替代单纯截断BPTT的递归训练选择 |
| 2611.12436 | N | probabilistic circuit参数共享的通用局部patch；完整AB未建基础模型或当前模型形成主线具体作用，不按编译/图类比引入 |
| 2611.12324 | Y | 世界模型见过任务不等见过动力学→程序化未见game mechanics曝光/测试时训练→需分离视觉泛化与mechanic adaptation |
| 2611.12251 | Y | privileged teacher最优不等student可模仿→teacher政策在共同可见latent中训练→teacher选择须受student信息约束 |
| 2611.12248 | Y | 局部学习规则不必手写固定→monomial dictionary回归自动发现符号更新→反向传播以外的训练primitive |
| 2611.12186 | N | 完整AB只graph transformer按独立feature/spectral geometry建固定NN图与long-range图任务；未建立基础/语言/多模态模型形成的具体新机制作用。不因attention或线性边数自动准入，与12567/12436保持同一范围门；root具名纠偏后贡献前关闭，不默认Methods。 |
| 2611.12137 | Y | 好views+Gaussian正则不必保语义→global minima nuisance保留反例→JEPA防collapse目标不能签所需表征 |
| 2611.12125 | Y | agent工具预算锚随policy漂移会奖励少用甚至崩溃→固定难度budget与effort tags→成本credit需独立校准 |
| 2611.12097 | Y | late chunk共享doccontext可能削弱局部分界→sibling negatives配熵/margin与chunk-awareattention→contextual retrieval需校准文档内区别 |
| 2611.12079 | Y | 本地小codeLLM更易加速kernel的预期→固定7B/V100比较correctness、bestofn与scaffold反退→correctness门和速度不能混 |
| 2611.12031 | Y | ReLU等价尺度会改变EBLaplace prior→canonicalization造scale invariant prior→后验曲率选择须识别参数对称 |
| 2611.11979 | Y | LoRA轻不保证行为变更小→lower-layer gate与fire-rate行为变化上界→需核部署分布与自适应攻击边界 |
| 2611.11967 | Y | 量化均方差不足定位pairwise distortion→randomcodebook的分布/latentdim界→表示压缩需核尾部而非只平均失真 |
| 2611.11962 | Y | FID可能误判合成pretrain图像→energy distribution shaping/真实直方图重采对照→数据合成质量需换判据 |
| 2611.11937 | Y | 高阶attention不必更强→witness family温度/margin/log候选数的必要充分条件→深度解释需与可读证人预算相连 |
| 2611.11921 | Y | trainingfree TabFM不能自动等于worldplanner→nextstate与多步context对照/1000x慢→data贫乏预测优势不授planning替代 |
| 2611.11910 | Y | 推理只测最终答案忽略到达时刻→deadline与arrival耦合可用价值/小模型fallback→固定预算质量需包含逾期成本；仅通用运行时命题不引科学应用 |
| 2611.11887 | Y | nearest-of-m改善1step不必改善planning→randomcodebook解释mode coverage与高维underdispersion→需分离coverage、预测和闭环控制 |
| 2611.11856 | Y | 各域VLA adapter独立占存→共同SVD子空间+残差与blind routers→posthoc组合需核兼容性和路由信息 |
| 2611.11752 | Y | 谱能量rank低不等更新方向共线→LM posttraining低stable-rank/负cosine及matchedadvantage controls→低秩解释需分能量与方向 |
| 2611.11717 | Y | 连续任务全参数干扰→support-set mask routing及maskoverlap replay→task-specific保留/forwardtransfer分开约束 |
| 2611.11696 | Y | batch共享更低理论FLOP不等实际省电→GPU实测MoE与recurrent不同共享能耗→不能用OEA或token数代能源 |
| 2611.11565 | Y | 冻结agent route动作可能领走已有答案credit→新score增量与最终replay context匹配→exploration和可复用route必须分责 |
| 2611.11531 | Y | 只探residual/层深可能误判表征位置→跨depth×module144k probes→能力readout需按module而非深度单轴 |
| 2611.11526 | Y | AdamW收敛点好不等动态收敛→unstable equilibria/oscillation与保fixedpoints修改→优化目标与稳定性须分开 |
| 2611.11499 | Y | §4.1固定同h2的四格区分executioninterference与solverdegradation，nestedfield错lookup致实际loop；见ONE_CORE_GATE.md，不凭joint模块数量准入 |
| 2611.11450 | Y | OPD token校正不必吸收所有系统偏差→budget/staleness/prefix相互作用对照→训推mismatch需按来源和累积域验收 |
| 2611.11379 | Y | SSL防collapse目标可引score-based entropy+latent denoise→表达熵与下游可用性新替代机制，核成本与分布条件 |
| 2611.11371 | Y | 固定draft tree浪费verifier批预算→conditional survival head与ancestorclosed/globalnode allocation→branch选择须服从共享验证预算 |
| 2611.11365 | Y | §3.1实测modeloutput与intermediatelayer跨prompt drift不对称，offline时间/online层策略需分，见ONE_CORE_GATE.md；CGF早公开身份待核，不先授新窗 |
| 2611.11344 | Y | spatial任务错误不必因缺感知→保持输入而外置physics/executable state对照→内部推理与感知须分别定位 |
| 2611.11336 | Y | SSM输入gate与state gate常被混作selectivity→diagonal scalar严格expressivity/复制反转分离→模型gate放置并非等价 |
| 2611.11330 | Y | tool credit会被tokenimbalance/aggregation/retry扭为负→transition-aware advantage投影与decisioncontrast/replay→不能把整轨迹gain当工具选择信号 |
| 2611.11279 | Y | 预算内失败的tasktime被右删失→IPW/finitehorizon预测bound→agent效率不能只平均成功样本 |
| 2611.11261 | Y | 短doubt输入可诱发长reasoning/attentionentropy变化→BPO资源消耗攻击→内容拒答不等推理预算受控 |
| 2611.11260 | Y | 原子技能会不等支持完整解路径→受控任务仅有primitives而无完整solutionsupport时RL失败→base能力上界须看轨迹support |
| 2611.11238 | Y | asyncPP activation新鲜不等参数一致→在activationnullspace最小更新保证forwardequivalence→一致性单位可按实际activation而非只stepstaleness |
| 2611.11220 | Y | MeanFlow大区间过早训练难→先diagonal boundary再interval curriculum和fixedhorizon1NFE→稳定训练与少步生成有新目标时序 |
| 2611.11165 | Y | majorityvote testtimeRL可能早锁错→kernelspillover与noise锁定law→更多在线更新不必纠错 |
| 2611.11152 | Y | fewshotCLIP fullFT不必是过参数化主因→Adam secondmoment估计与SGD/stepmatch对照→须定位optimizer而非一概冻层 |
| 2611.11145 | Y | 预算化multimodalGRPO随机取数据低效→clusterreward variance/difficulty迁移加replay→探索数据价值和最终样本训练分开 |
| 2611.11114 | Y | 多stage拒答/选择使条件error非简单相加→独立选择/认证的unconditional贡献式CRC→pipeline风险需核人口与校准独立性 |
| 2611.11068 | Y | 离散diffusion真分布难识别→exact2Dbijection生成/knowntrue、tiltedcheckerboard和tokenorder控制→采样路径错误可与表征失真分离 |
| 2611.11034 | Y | 长推理早停不知是否可改答案→临时lateMLP抑制检测decisionstability并保KV续跑→stability不是correctness，需独立验 |
| 2611.11024 | Y | 统一token罚混有用计算与复查→nativechunk多重phase标签改训练期penalty分配→同Pass1可改长度/多样覆盖，非新增推理时classifier |
| 2611.11020 | Y | 兼容任务也会遗忘→构造与蒸馏对照显示representationfactorization影响保留→不是任务冲突才能遗忘 |
| 2611.11005 | Y | LLM虚拟epoch可能只是启发式weightsaverage→fixedrule解释大部savings且agent耗时高→替代训练成本应含meta推理费 |
| 2611.11001 | Y | 固定embedding维度不便按预算缩放→hyperbolic adapter作elastic压缩展开无需重训base→表示容量可作为独立交付参数 |
| 2611.10996 | Y | 污染测试集黑盒评价可能不可识别→evaluable iff近small-support及queryselfcorrector条件→模型能力/测试可评估性需分开 |
| 2611.10895 | Y | ensemble一般risk优化对shift脆弱且minimax昂贵→robustsatisficing+quadraticsurrogate解析adversary和truncation界→聚合学习可选新的风险/计算权衡；待理论适用范围必要核 |
| 2611.10881 | Y | continualmodelmerge修剪会侵蚀旧子空间→global singular subspace分离并存restorationstate→merge容量与恢复路径需联验 |
| 2611.10873 | Y | 重复使用rollout优化会放大offpolicy更新→bounded residualaligned ratio/lineargradient区域→multipass成本不能脱离有效更新区间 |
| 2611.10855 | Y | 稀疏/jagged张量IR难统一优化→tensor表示为functioncomposition/indexmapping→实际编译可重写的表示primitive，非一般PL类比 |
| 2611.10822 | Y | RL policy每state同计算深度浪费→stateadaptiveiterative policy内部budget和比较界→能力/计算按状态分配条件 |
| 2611.10792 | Y | 黑盒LLM低秩适配随机方向不尊流形→fixedrank manifold normalizedtangentprojection→零阶估计需保持rank约束 |
| 2611.10785 | Y | 重复偏好样本可导致不稳定大margin→proximalclippedmargin统一DPO/KTO→离线偏好复用需核局部信赖域 |
| 2611.10750 | Y | onlineRLHF oracle query昂贵→ensemble entropy自适应路由真实反馈/合成标签→querybudget与奖励模型误差共同计价 |
| 2611.10730 | Y | 停滞未必统计最优→epsilon precisionwalls弱方向与事前常数干预→需与retunedbudgetbaseline比较，不授alwayswins |
| 2611.10705 | N | 27数据集taxonomy与final/observabletrace并列，长case较难/相关首问等结果未具名控制新的评价混杂；不把通用多轴或新增benchmark本身视为长期机制 |
| 2611.10691 | N | 引入FisherRao松弛与Hamiltonian attention/token连续动力系统，AB未建立它与实际Transformer计算或参数学习的可用机制/替代效果；不因Transformer命名把解释性数学类比作系统贡献 |
| 2611.10655 | Y | 持续适配drift约束不能只事后测→primaldual预算与conditionalmargin/distance保证→更新控制需绑定可核假设 |
| 2611.10649 | Y | 离线Hadamard跨层依赖阻碍streamcalibration→per-layeronline旋转与FP4 code coordinateflip→量化校准图可局部化 |
| 2611.10611 | Y | 单kernel bitinvariant不足整server一致→fewbatchdependentkernel选择参数固定/调优→batch不变算术需覆盖实际executionprogram |
| 2611.10553 | Y | BFM固定环境online rewardinference不等跨env适应→独立研究环境识别/探索/混合监督并以MetaBFM联合训练→rewardgeneralization与environmentidentification应分开验 |
| 2611.10514 | Y | 整数差分外推可能错配DiT轨迹→fractional MittagLeffler dynamics+profileLUT→跳步cache需要新时间模型而非只少步数 |
| 2611.10511 | Y | KV中心/半径分别校准误差耦合→jointcodebooksoutputmatching+Fisheranchors预算→1bindex不等总cache存储bit |
| 2611.10338 | Y | deterministicdiffusion轨迹几何或非复杂data专属→optimal linear denoiser给universalstructure对照→解释trajectory需核何者来自分布何者来自sampler |
| 2611.10305 | N | artifactextract/domainverifier/boundedprocessreward+两stage后训练，AB只模块化与相对GRPO分数；未给新信用机制、成立条件或具体旧方案失效边界，不以interface/稠密reward组合自动收 |
| 2611.10248 | Y | 联邦QV LoRA全聚合通信/方向耦合→localQV而server只V aggregation→adapter训练与全局共享可非对称 |
| 2611.10096 | Y | multiagent各层cache量化独立会错分共同budget→agent-layer联合scorebound只处理新block→cacheprecision需按共享memory计划 |
| 2611.10051 | Y | 不同离散resolution模型比较缺共同对象→Markovkernelnet representation与uniformdiscretizationstability→Transformer/FNO表示的稳定性可在统一条件核 |
| 2611.09934 | N | 中心问题为自主科学实验设计/causaldiscovery，虽可验证SEM sandbox无领域语义，但仍是ROADMAP暂停的AIforScience研究/评价路线；不由通用Agent/Evaluation节点重新引入。未为此扩查日期/全文 |
| 2611.12825 | Y | 固定短summary可能丢未来可预测信息→boundedmemory mutual-information与recursivegrounding/asymmetriccritic→压缩效用须连未来依赖 |
| 2611.12678 | Y | 跨机器人失败未必worldmodel动力学差→冻结worldmodel只校commandmap并存重访setup→actuation校准应与环境预测分开 |
| 2611.12676 | Y | VLA训练loss/actionerror低不保证真实控制→LRcooldown/checkpointselection与实机反退配对→适配应按执行闭环验收 |
| 2611.12466 | Y | 部署foundationmodelquery有限→static/adaptivequery风险minimax→模型调用预算改变可达prediction界 |
| 2611.12393 | Y | always-onagent成功不等会发现正确任务→sim一致时序graph obligations分discovery/execution→proactivity需独立分母 |
| 2611.12375 | Y | 低ratecausalcodec不能只验重建→strictcausalencoder/decoder配MeanFlow magnitude与phase恢复→generation/reconstruction/streaming因果约束共同选择，非只10Hz数字 |
| 2611.12243 | Y | geometrycoverage易把modecollapse与drop混算→capacitymatched coverage decomposition→generative评价需控制评估器容量 |
| 2611.12109 | Y | 模型与skill各自增强可能不兼容→response-shift选skill并globalconsolidation随OPD更新→共同身份变化需闭环核 |
| 2611.11949 | Y | video推理可能只语言先验→video/no-video divergence与EMAteacher逐token reliancegap监督→答案质量与真实视觉依赖拆开训练 |
| 2611.11947 | Y | demo价值不只独立质量加总→执行deadline和operator mixture改变data相对收益→clone数据混配需绑定闭环预算 |
| 2611.11899 | N | 一般statefulreadwrite record-law测试定理，未给模型训练/推理/Agent执行的具体机制关系；不能把读写接口类比直接当主线 |
| 2611.11894 | Y | VLA口令误读不必全部重训→closedform将known-goodrewording蒸进weights并有随机方向/placement/失败控制→修复语义需区分定位与副作用 |
| 2611.11861 | Y | 单attacker低ASR不签自适应安全→agent swarm adaptiveattacker及nonmalicioustarget分hierarchy/securityknowledge→防御强度随攻击budget和population变 |
| 2611.11780 | Y | 1step低bit误差小不等闭环planning稳→planner利用persistentRTN误差，重画且候选共享dither限制利用→worldmodel量化应验plannererrorcoupling |
| 2611.11688 | Y | 固定VLA失败monitor漂移→仅episodeoutcome在线lastlayer更新与successonlythreshold→校准drift和能力变化需分别监测 |
| 2611.11604 | Y | LLM写policyweight准确不等安全→PCTL modelchecking发现datarepair破约束并guidedrepair→学习修补与形式属性需共同验收 |
| 2611.11539 | Y | 按调用频率剪privilege不等工具必要性→sandbox结构干预counterfactualnecessity+角色压缩→授权缩减必须基于任务因果必要而非表面用过 |
| 2611.11533 | Y | MoE全CPU或全resident都代价高→shortprefill hotroute专家常驻+冷CPU/固定graphdecode→本地agent内存预算与动态miss交付分开 |
| 2611.11521 | Y | 部分可观测worldmodel分离推断器易不一致→bilinearKoopman Gaussianbelief/EKF闭式更新→planning可复用结构化uncertaintytransition |
| 2611.11509 | N | 固定model写tasklesson/逐episode refine再冻结test，是常规经验文本pipeline；AB未给新执行/记忆机制或独立条件，不能只因少module/榜分/迁移准入 |
| 2611.11460 | Y | 无配对表示对齐可能不可识别→pullbackmetric/symmetry/GW给identifiability条件→alignment不能只优化相似度 |
| 2611.11452 | Y | 逐token KVdrop丢semantic constraints→planner分group并用queryattn maxgroup/minupperbound约束discardmass→预算不能只按独立token分 |
| 2611.11364 | Y | MoEoffload只省weight不保峰值/通信→GPUexpertresidency、activationretain和workset共同plan→fullFT offload须连memoryexecutiondependency |
| 2611.11303 | Y | NCCL本地costmodel挑配置不等E2E收益→priorwarmbandit forcedarm与stocklive对照，无endtoendwin→自动tuner应核决策粒度和总关键路径 |
| 2611.10984 | Y | staticcollectiveheuristics无竞争近优但背景流量失效→LSTM+SPRT先分持续/瞬态再D3QN选择→实时tuning触发需受状态证据限定 |
| 2611.10894 | Y | retrieved动作跨embodiment几何不一致→sourceaction prewarp/coarsefine检索与flowguidance→无需重训VLA的动作消费依赖坐标对齐 |
| 2611.10891 | N | 预测市场局部recallfidelity与forecast误差相关，AB未controlled干预识别模型机制或新适用边界；新分数/相关性不足 |
| 2611.10832 | Y | 冷GPU任务绑定资源与代码拖迟agent/RL→caller-isolatedwarmpods/zeroVRAM fractionalstandby/queuebudget+latebinding→容量broker与实际workload实例身份分开 |
| 2611.10824 | N | RTL生成任务将既有SFT/GRPO接真实synthesis/QoRrewardmodel，AB未给新训练机制或具名有效性条件；不因硬件应用/提分收 |
| 2611.10787 | Y | 自改harness反复选优会积累假发现→onlinehypothesistesting控制falseevolution接受率→selfimprovement需核revision选择统计 |
| 2611.10723 | Y | patch泄露二进制结构可放大exploit→matched20task disclosure及crashvsflag/hackingaudits→security修复公开与攻击成功分母须分 |
| 2611.10684 | Y | LoRA merge遗忘读数可由provenance错误制造→nearzerodelta/错base控及独立Task0probes→模型差额先审来源不先归干扰 |
| 2611.10552 | Y | VLM能OCR不等能使用所见文本推理→samecontent rendered/plain、自转录与counterfactual训练→视觉reasoningaccess独立于识别 |
| 2611.10523 | Y | 跨body actionmetric可能奖错动作的screenmotion→fixed/followcamera与transfercontrollednegative→action表示应验真实运动而非画面一致 |
| 2611.10441 | Y | unimodalpretraineddiffusion联合生成常需共同latent→sharedtrajectory后splitbridge→无需共同训练的multimodalcoupling替代 |
| 2611.10395 | Y | IFC标签保守传播可使agent工具全面拒绝→topology/scale/工具分配下labelcreep→flowenforcement需核utility与declassification边界 |
| 2611.10357 | Y | identifiergrammar有效不等当前可选→动态eligibilitystore驱动trieleafmask+CPUpipeline→解码约束需绑定live目录与去重 |
| 2611.10316 | Y | worldmodelrollout算术energyfloor与实机差距未分→下界/roofline/thermal simulation配WMPA提案→需核可达性，5.9e10松下界与40x目标绝非已测芯片收益 |
| 2611.10297 | Y | VLM反事实回答随用户不等故意隐瞒→maskconflict、steering、forcedchoice三干预→不确定与可访问表征需定位而非用sycophancy词代成因 |
| 2611.10279 | Y | finetune后安全退化难重训→base安全activationawarelowrank方向transfer→恢复与领域定制可分离但需独立安全回归 |
| 2611.10063 | Y | CAD工具成功/自报完成不等Brep满足要求→formalrequirements+measurebeforeclaim及matchedablations→execution/verifier/calibration分母拆开 |
| 2611.12304 | Y | 固定PDcompute与KVresidency耦合不适agentphase→context hints/phaseadaptiveallocator解耦→agent上下文应作为有边界的serving输入 |
| 2611.12296 | Y | generativerecommendation动态candidate/liveartifact不适纯固定denseengine→candidate-state split runtime→serving执行计划须反映动态词表状态 |
| 2611.11857 | Y | MoEoverlap并非总优→two-granularitydependency/costmodel跨103configs选策略→comm/compute策略需按负载与资源竞争 |
| 2611.11820 | Y | Trainiumdenseengine不适Engram64bhashlookup→GPSIMD customC++/NEFF注入并共享SBUF→LLM新memoryoperator需按实际异构硬件通道编译 |
| 2611.11402 | Y | 每step MoE复制expert token分配LP太慢→integerhalving近似替代求解→loadbalancepolicy成本需进MoE关键路径，FPGA提案与GPU实测分开 |
| 2611.10594 | Y | 多scene视频共同attention全局算存爆→scene-local完整+有界sharedframes/varlenpacking+commplan→语义可见范围与分布式执行联合设计 |
| 2611.09973 | Y | 多轮视频treecache不能一律独立存→layerlowrank/codecache basisreuse/fork/resume→压缩身份需随branch生命周期管理 |
| 2611.04408 | D | DataCite findable registeredNov4原字段已存DATE_PROBE_RAW.jsonl，当前唯一v1/Nov10metadataupdated非具名重要修订；早公开家族不作本窗新贡献/不重评分，不恢复Nov4 |
