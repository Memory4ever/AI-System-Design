# CL主题完整题摘筛选

本轮从本窗官方标题有界浏览选取相关或含糊线索，不将整类207条变成队列。128题摘原件见[CL_TOPIC_AB.json](./CL_TOPIC_AB.json)，逐项完整读毕后按具体贡献判断；Y表示贡献准入待日期/证据，不表示作者主张已证实；N仅此项目排除。不设候选数或保留率。

首轮115拟准入/13排除不是冻结池。root对10份完整AB分层抽检后发现同类理由过宽：新task/模块组合或泛称分轴不能单独准入。仅重审受影响集合，10项据原AB明确不够而改为pre-denominator排除（10224/10840/12429/10740/12392/12041/10463/11621/12114/10156），不为补证默认读全文、不改分迁就工作量。当前104拟贡献准入/24排除；后续日期/证据层仍普通待办。

| 身份 | 初筛 | 具体新增或排除依据 |
| --- | --- | --- |
| [2611.12864](https://arxiv.org/abs/2611.12864) | 拟准入 | 微调超参沿同一probit转移线而改layer改变slope，区分弱化学习与抑制跨域转移 |
| [2611.12856](https://arxiv.org/abs/2611.12856) | 拟准入 | 固定executor换workflow作者的干预，检验编排能力不同于单模型完成率 |
| [2611.12820](https://arxiv.org/abs/2611.12820) | 拟准入 | planted omissions全部漏检且ensemble覆盖差异，暴露review召回与缺失信息盲点但不测FP |
| [2611.12791](https://arxiv.org/abs/2611.12791) | 拟准入 | NCode统一结构/预算/data-ratio编码与跨域rankingsearch，区分联合搜索与固定recipe |
| [2611.12628](https://arxiv.org/abs/2611.12628) | 拟准入 | 同数据三seed中fertility/likelihood与生成指标排序分离，限定tokenizerfertility作为能力proxy |
| [2611.12538](https://arxiv.org/abs/2611.12538) | 拟准入 | contentmatched activationpatching分离默认语言与内容信号的层序，不以翻译分数替代因果机制 |
| [2611.12501](https://arxiv.org/abs/2611.12501) | 拟准入 | 文本与availabletime固定只改TTSgrouping，completiongap随synthesizer反转，定位流式时延混杂 |
| [2611.12464](https://arxiv.org/abs/2611.12464) | 拟准入 | 独立phrasevocab展开后targetargmax验证，改变draftunit而非仅treewidth并保greedy条件 |
| [2611.12429](https://arxiv.org/abs/2611.12429) | 排除 | 完整ABstagewise研究产物相似度benchmark只表明152论文/456轨迹难重建，未定位足以修正系统选择的评价盲区 |
| [2611.12392](https://arxiv.org/abs/2611.12392) | 排除 | 完整ABSPACE给controlledcomparisons与persistentpersonality概括，但未具体指出何种新机制/评价混杂足以改变现有设计，不把分轴措辞作为准入 |
| [2611.12311](https://arxiv.org/abs/2611.12311) | 拟准入 | 端侧硬件awarearchitecture与dependencyawarevocabpruning及MOPD/QAT共同约束模型可交付性 |
| [2611.12240](https://arxiv.org/abs/2611.12240) | 拟准入 | 同校准prune/merge生产质量差异集中outputcontract而非内容，修正仅学术benchmark近似等价判断 |
| [2611.12197](https://arxiv.org/abs/2611.12197) | 排除 | Alzheimer口头recall的timing/semanticgraph诊断，非agentmemory或基础模型系统；热扩散词不建立主线 |
| [2611.12184](https://arxiv.org/abs/2611.12184) | 排除 | AIscientificdiscovery方法以科学任务创意筛选为主，当前AIforScience暂停；不经Agent节点改名准入 |
| [2611.12068](https://arxiv.org/abs/2611.12068) | 拟准入 | 保完整sourceofrecord+provenancehypergraph与budgetread，异步去重不重写原记录，区分检索与记忆压缩 |
| [2611.12041](https://arxiv.org/abs/2611.12041) | 排除 | 完整AB将skill改写State-Move-Outcome及共享bricks/验证入库；未说明新执行机制/失败路径，不能以state/control术语和压缩收益准入 |
| [2611.12012](https://arxiv.org/abs/2611.12012) | 拟准入 | MOPDworstdomain用相对regression且noisegate/clip，避免高噪声/固有难度劫持预算 |
| [2611.11994](https://arxiv.org/abs/2611.11994) | 拟准入 | matchedaudio/Builderholdout与multiplicitycontrol显示harnessevolution增量不成立，证据供给解释主收益 |
| [2611.11987](https://arxiv.org/abs/2611.11987) | 拟准入 | 固定transcript/context做A/V替换与omission对照，分离真模态benefit与misleadinginputharm |
| [2611.11901](https://arxiv.org/abs/2611.11901) | 拟准入 | 相对efficientreference选择性豁免早期高熵token、惩罚尾部，区别uniformlengthpenalty的creditconfound |
| [2611.11838](https://arxiv.org/abs/2611.11838) | 拟准入 | ambiguityminimalpairs方向约束finetune子空间并保持accuracy，分离表示可读与confidencecontrol |
| [2611.11812](https://arxiv.org/abs/2611.11812) | 拟准入 | 冻结semanticextractor只更新precedentlabel/mapping适应policy，区分policy变更与模型重训 |
| [2611.11802](https://arxiv.org/abs/2611.11802) | 拟准入 | 隐藏goldpath的语义线索及pseudowordcontrol，wholechainselection对比不可逆逐hop评分 |
| [2611.11761](https://arxiv.org/abs/2611.11761) | 拟准入 | 大模型prefillcache通过learnedlayer/keyvalue映射转小模型decode，实测与servingsimulation分别限定 |
| [2611.11724](https://arxiv.org/abs/2611.11724) | 拟准入 | necessity/sufficiency消息删除实验寻找supportinterruptions，非只给misalignment事后标签 |
| [2611.11695](https://arxiv.org/abs/2611.11695) | 拟准入 | 跨扰动capabilityfragility排序可迁移但GPTQ跨model/longform不成立，限定compressionproxy |
| [2611.11598](https://arxiv.org/abs/2611.11598) | 拟准入 | 等tokenbudget早期teacherinput扰动加普通distillation，控制studentnoise解释并测低bit后的保留 |
| [2611.11573](https://arxiv.org/abs/2611.11573) | 拟准入 | recordinggain与synthetictranscriptreading对照，表示已可读却未用于回答，定位audioLoRA干预层 |
| [2611.11551](https://arxiv.org/abs/2611.11551) | 拟准入 | 联合edit/unmask/token归一transition并用policy生成训练state，单forward选择revision而非无限重采 |
| [2611.11487](https://arxiv.org/abs/2611.11487) | 拟准入 | longhorizonpersonapseparation可能只是actioncollapse，终点风格不等连续条件policy |
| [2611.11396](https://arxiv.org/abs/2611.11396) | 拟准入 | relation错误但answerobject高prior仍被dense选中，分离retrievalsemanticrelevance与answerprior |
| [2611.11386](https://arxiv.org/abs/2611.11386) | 拟准入 | 跨语言conceptreadability/classifiertransfer/erasure有受控不对称，不能把可读subspace当可编辑 |
| [2611.11306](https://arxiv.org/abs/2611.11306) | 拟准入 | scrapingpolicycheck后仍执行与过度拒绝同时测，暴露policyinspection不等actioncompliance；法律有效性不在本次推断 |
| [2611.11299](https://arxiv.org/abs/2611.11299) | 拟准入 | KVencodingrelationpreservation/allocation/supervision可学习性三个接口分离，bridging不能补回未编码关系 |
| [2611.11249](https://arxiv.org/abs/2611.11249) | 拟准入 | matchedpretrainingcheckpoint显示prosodic早学而phonemeidentity随HuBERTtarget重定位，限定abstraction层序 |
| [2611.11243](https://arxiv.org/abs/2611.11243) | 排除 | Tajikembedder本地finetune与语言特定rank/recall变动，无新增通用机制；bf16runnotes未定位因果不扩成数值失效定律 |
| [2611.11239](https://arxiv.org/abs/2611.11239) | 拟准入 | 保事实stylemanipulation破坏末层confidencecorrection，给hiddenstateveracitydetector的shift反证 |
| [2611.11125](https://arxiv.org/abs/2611.11125) | 拟准入 | 相对timestamp+retainedcontextchunk序列使训练40min推16h，timeline/granularity与captionquality分轴 |
| [2611.11035](https://arxiv.org/abs/2611.11035) | 拟准入 | pairedpushback比较caving/selfcorrection随replybudget反转，steering同时压两者反证单向sycophancy优化 |
| [2611.11027](https://arxiv.org/abs/2611.11027) | 拟准入 | 多语言独立normalization/pretokenizer后统一dedupIDspace，改变singlemonolithtokenizer约束 |
| [2611.10982](https://arxiv.org/abs/2611.10982) | 拟准入 | 机械/行为成本拆分且prefixreuse翻转keep/dropthinking成本，contextpolicy必须连serving条件比较 |
| [2611.10974](https://arxiv.org/abs/2611.10974) | 拟准入 | counterfactualcontrast找spuriousdirection并编辑MLP/head，限定20pair下训练free鲁棒性收益 |
| [2611.10971](https://arxiv.org/abs/2611.10971) | 拟准入 | 固定refusal作为outliermode比自然groundedtarget易丢，保持语义支持而非只混入安全样本 |
| [2611.10936](https://arxiv.org/abs/2611.10936) | 排除 | 用小Transformerattention提出并证明Coxetergroup数学猜想，核心增量为数学发现而非模型机制证据；AIforScience暂缓 |
| [2611.10852](https://arxiv.org/abs/2611.10852) | 拟准入 | 冻结wholephraseannotations显示WER低不保关键phrase，含modelblindcontrol排查challenge选择偏差 |
| [2611.10848](https://arxiv.org/abs/2611.10848) | 拟准入 | 历史依赖routing同时估模型复用prefix成本，interactiveuser与静态recordedranking分开 |
| [2611.10840](https://arxiv.org/abs/2611.10840) | 排除 | 完整AB仅plot-code局部discriminator定位再refine的模块组合，未提出新的有效性条件或旧方案失效边界 |
| [2611.10740](https://arxiv.org/abs/2611.10740) | 排除 | 完整AB真实执行40crochet样例揭错误，但未实际比对具名automatedproxy或说明它为何失效，应用testbed本身不建立主线增量 |
| [2611.10683](https://arxiv.org/abs/2611.10683) | 拟准入 | 显式transitionrecord保留refine/contradict/supersede关系，anchor后adaptiveexpand区别flat/chrono/fixedhop |
| [2611.10646](https://arxiv.org/abs/2611.10646) | 拟准入 | 跨语言editgap拆keypropagation与orthogonal/parallelresidual，sourceonlyupdate不能覆盖targetdirection |
| [2611.10577](https://arxiv.org/abs/2611.10577) | 拟准入 | featureguidance改善globalcontext使用而不额外weakmodelpass，区别model双forward引导成本 |
| [2611.10560](https://arxiv.org/abs/2611.10560) | 拟准入 | 固定范数多频phase编码仍保inputmagnitude，重新比较QKnorm抑制logit与丢信息取舍 |
| [2611.10556](https://arxiv.org/abs/2611.10556) | 拟准入 | twoembeddingaverage输入+tokenconditionedmixture输出保持tying但加projection，限定额外参数/带宽代价 |
| [2611.10541](https://arxiv.org/abs/2611.10541) | 拟准入 | targetadoption通过仍会暴露已废frame，matchedhistorycondition独立定义silentframereplacement指标 |
| [2611.10508](https://arxiv.org/abs/2611.10508) | 排除 | persona生成syntheticparticipants的社会行为拟人有效性为主，未提出模型或系统机制新增；不因nullresult本身排除 |
| [2611.10486](https://arxiv.org/abs/2611.10486) | 拟准入 | 跨stepchangefrequency而非instantconfidence决定remask，stagewisecompute分配改善base未解题覆盖 |
| [2611.10469](https://arxiv.org/abs/2611.10469) | 拟准入 | 统一内存model surgery/retainedagentstate/speculation共同executionplan，需拆贡献与质量成本 |
| [2611.10463](https://arxiv.org/abs/2611.10463) | 排除 | 完整AB以capabilityprimitive/state/control递归devset修改描述harnesssearch，未给独立新机制或失效边界；迁移/估计成本数字本身不足 |
| [2611.10450](https://arxiv.org/abs/2611.10450) | 拟准入 | 不改weights的promptspace恢复预编辑知识，反证weightedit不等不可访问删除 |
| [2611.10439](https://arxiv.org/abs/2611.10439) | 拟准入 | pair/user/agent/global四scope分配lesson并含forbiddenscopeprivacyprobe，检验效益与泄漏分母 |
| [2611.10404](https://arxiv.org/abs/2611.10404) | 拟准入 | hardenedunseenrepository仍逐级找answertraces，奖励通过与真正解决分离；learnedshortcut因果尚不先授 |
| [2611.10369](https://arxiv.org/abs/2611.10369) | 拟准入 | 把endogenousrevealorder作latentmarginalpolicy，用frontierDAGposterioroccupancy减biasvariance |
| [2611.10319](https://arxiv.org/abs/2611.10319) | 拟准入 | localstepvalidation保可证subset+uncertaintygatedrepair，避免单坏clause令wholetranslation失效 |
| [2611.10258](https://arxiv.org/abs/2611.10258) | 拟准入 | dLLMmaskedresponsepredecodingstate提供prompt外检测面，两scorefusion保权重/decoding不变 |
| [2611.10224](https://arxiv.org/abs/2611.10224) | 排除 | 完整AB仅既有CPT/replay/SFT/FTPO/RLVR的Arabic适配与auditedgenerative评测声明，未指出新机制/具名评价混杂；发布artifact不补准入 |
| [2611.10209](https://arxiv.org/abs/2611.10209) | 排除 | Greekdecoder500M/1B训练recipe及近chance局部基线，未提出新增机制或纠正具体既有判断 |
| [2611.10175](https://arxiv.org/abs/2611.10175) | 拟准入 | reader×nestedstatefactorial识别scalecomplementarity，accuracy饱和时与NLL交互结论分开 |
| [2611.10170](https://arxiv.org/abs/2611.10170) | 拟准入 | proofset从candidate到finalcontext追踪，jointturnselection提升recall却不证明answergain |
| [2611.10141](https://arxiv.org/abs/2611.10141) | 拟准入 | RoPEfarbag读取边界+hostexactKV/wordindex/on-demandreencode，unboundedhistory不等任意语义可寻址 |
| [2611.10123](https://arxiv.org/abs/2611.10123) | 拟准入 | matchedtranscript/sham等控制中painstate可探测可影响行为却不自报，分离representation与verbalaccess |
| [2611.09945](https://arxiv.org/abs/2611.09945) | 拟准入 | hiddenmarker模型organism提供instanceEAgroundtruth而不询问改变prompt，现有probe失败给安全monitor边界 |
| [2611.09942](https://arxiv.org/abs/2611.09942) | 拟准入 | toolread证据校验与ambiguouswrite归因publicinterface，faultinjection同时看required/forbiddenmutations；不是仅医疗任务指标 |
| [2611.09939](https://arxiv.org/abs/2611.09939) | 拟准入 | unlearningtarget隐私残留与distributiondistortion双轴，perturbedFFNteacher构造更近base且少private的监督 |
| [2611.09938](https://arxiv.org/abs/2611.09938) | 拟准入 | judgeconstraint/preference/disagreement分母与tieband/callvariance控制，pairjudge差异不是rubric单因归因 |
| [2611.09936](https://arxiv.org/abs/2611.09936) | 排除 | NLI零少样本简单prompt对比与示例数/label观察，没有足以改变现有ICL解释的具名新机制或限定证据 |
| [2611.12521](https://arxiv.org/abs/2611.12521) | 拟准入 | typedprobmodelconfidence为dispersiontransform非accuracy，batchquestion干扰与lowFPR指标需单独验 |
| [2611.12412](https://arxiv.org/abs/2611.12412) | 拟准入 | 双独立实现锁定实验无partnerprompt也经sharedstorecoordination，statechannel不依赖显式委派 |
| [2611.12305](https://arxiv.org/abs/2611.12305) | 排除（恢复纠偏） | 旧以五 gate/分项成绩准入过宽；2026-11-19 定点核 exact-v1 PDF §2/§3.1–3.3/§4.1–4.2，仍为已有 atomic/human-validation/text-only filtering 的集合构建和新分项成绩，未支持新评价机制或具名旧判断反证。root 独核通过贡献前关闭；原题摘保留，不降分清队列、不声称完整论文已审。 |
| [2611.12225](https://arxiv.org/abs/2611.12225) | 拟准入 | workedsolutiontarget节省capture但损新rulecomposition，等domain-token延长训练缩gap但非全预算匹配 |
| [2611.12206](https://arxiv.org/abs/2611.12206) | 拟准入 | RoPEcouplingweightinvariant无forward预测headspecialization，并试selectiveYaRN；相关不先当因果 |
| [2611.12114](https://arxiv.org/abs/2611.12114) | 排除 | 完整ABontology proposer/verifier+taskgraph是既有步骤组合，未具体展示新约束的成立条件或影响设计判断的反证，领域分析提分不足 |
| [2611.12062](https://arxiv.org/abs/2611.12062) | 拟准入 | hybridcache多对象capture/injection+tokenidentity/recurrentreplay，segmenttransfer与naiveretranslation分离 |
| [2611.12016](https://arxiv.org/abs/2611.12016) | 拟准入 | student默认rollout仅distributiondivergence处teacherintervene，混policy平衡onpolicy漂移与offpolicy偏差 |
| [2611.11995](https://arxiv.org/abs/2611.11995) | 拟准入 | 长时infraoptimizationmodelranking随horizon变且二半仍改进，prematurecompletion/invalidtest需独立审计 |
| [2611.11902](https://arxiv.org/abs/2611.11902) | 拟准入 | 矩阵structuredspectralupdate叠unlearningobjective，归一linear假设下steepestdirection需精确限定 |
| [2611.11892](https://arxiv.org/abs/2611.11892) | 拟准入 | imminentmention与finalanswer双targetprobe固定位置/reader，读出强度不等已commit且countercondition反转 |
| [2611.11867](https://arxiv.org/abs/2611.11867) | 排除 | personaLLMpopulation的竞选意见模拟为主要贡献，未改Agent执行机制；socialsimulation不是系统类比准入 |
| [2611.11842](https://arxiv.org/abs/2611.11842) | 拟准入 | prefixposteriorreference下relationcontent vs graphserialization对照，endpointscore漏中途belief失效 |
| [2611.11740](https://arxiv.org/abs/2611.11740) | 拟准入 | primerpolicy与response生成分离使GRPO强化creativeprocess而不强化artifact本身，需核通用训练贡献 |
| [2611.11725](https://arxiv.org/abs/2611.11725) | 排除 | 刻意遗忘主题加mentor为科学创意提出研究，当前AIforScience暂缓，不因lesstext本身扩主线 |
| [2611.11621](https://arxiv.org/abs/2611.11621) | 排除 | 完整AB为existingtesttimescalingactions+orchestrator/workers常规组合，收益只对单directcall，未体现新的执行机制/可靠性条件或可比资源边界 |
| [2611.11592](https://arxiv.org/abs/2611.11592) | 拟准入 | 大规模audio-languagecuration配compute-optimalmodel/data实验，新增音频训练资源取舍而不只dataset计数 |
| [2611.11342](https://arxiv.org/abs/2611.11342) | 拟准入 | matchedsearch无failuretrace已解释60%gain且dialogue无收益，纠正selfimprovement归因 |
| [2611.11232](https://arxiv.org/abs/2611.11232) | 拟准入 | policyrefrejectedtokenratio风险补偿+curriculum+selectivegate，保offlineDPO改变局部约束 |
| [2611.11223](https://arxiv.org/abs/2611.11223) | 拟准入 | nativeSwiGLUgate训练反转trainingfreegate/up排序，早路由避fetch与QAT共同accuracytraffic取舍 |
| [2611.11177](https://arxiv.org/abs/2611.11177) | 拟准入 | 近邻/正交不保cross-taskmerge，用worsttask/abstention与matchedselector隔离geometry增量 |
| [2611.11172](https://arxiv.org/abs/2611.11172) | 拟准入 | benigntrainedprobe遇systemoverride输scalaruncertainty，测operationaltoolcorrectness非注入标签 |
| [2611.11102](https://arxiv.org/abs/2611.11102) | 拟准入 | pairedsubmission/draft/candidatefactorial与prefixexcerpt保留，failedsubmission仍有conditionalreuse价值 |
| [2611.11079](https://arxiv.org/abs/2611.11079) | 拟准入 | 同taskdata对迭代/onepassquantizer与bitwidth收益不一，wronganswercontrol分离重建误差与taskscore |
| [2611.11074](https://arxiv.org/abs/2611.11074) | 拟准入 | signaldetection分离refusalcriterion/discriminability，清楚systemprompt主要改criterion而非识别能力 |
| [2611.11067](https://arxiv.org/abs/2611.11067) | 拟准入 | deploymentbenigncalibration与referencecomposition干预揭AUROC掩低FPRcoveragegap |
| [2611.11010](https://arxiv.org/abs/2611.11010) | 拟准入 | chunkprovenance下deterministicgraph可零modelcall精确删除且freshindex等价，生命周期成本与QAgain分开 |
| [2611.10977](https://arxiv.org/abs/2611.10977) | 排除 | 完整AB只有schema检查+独立decision verifier+累计numerical/verbal反馈组合，相对direct generation提高；没有具名新机制、成立条件或旧方案失败边界。不以工具不执行或语义/语法分责措辞自动准入；root具名纠偏后贡献前关闭，不默认Methods。 |
| [2611.10866](https://arxiv.org/abs/2611.10866) | 拟准入 | 仅maskgateprojection删除极少weights可匹配FFT并少forgetting，改变可更新子空间选择 |
| [2611.10738](https://arxiv.org/abs/2611.10738) | 拟准入 | conformalcoverage受sampleclusterreference可匹配率上限，条件stratum与clarify/abstain诊断需限定 |
| [2611.10694](https://arxiv.org/abs/2611.10694) | 拟准入 | 固定ToMreasoning改perceptualfidelity，oracle有效自动parser失效定位sceneextractor而非beliefsolver |
| [2611.10693](https://arxiv.org/abs/2611.10693) | 拟准入 | ALLMfront-end与非人类频谱/多channel采样不匹配，轻量encoderextension检验数据暴露外架构边界 |
| [2611.10659](https://arxiv.org/abs/2611.10659) | 拟准入 | longformTSASR加crossspeakerattention与maskrefiner，解独立speakerdecode及30s窗但未解决jointtraining |
| [2611.10641](https://arxiv.org/abs/2611.10641) | 排除 | LLMsocialsimulation会议格式与paircontact摘要比较，主体是群体意见模型，非Agent任务执行/模型学习机制 |
| [2611.10634](https://arxiv.org/abs/2611.10634) | 拟准入 | sparsecoverage作为verifycriterion与recoveryweight只补低coverageheads，closedloop质量/预算控制 |
| [2611.10620](https://arxiv.org/abs/2611.10620) | 拟准入 | collusioninstructionrefusers/aftervotebaseline/非公开决策控制分离monitor标签泄漏与preaction能力 |
| [2611.10536](https://arxiv.org/abs/2611.10536) | 拟准入 | 模型时间知识与自身runtime预测/等待costdecisions分离，具体时间成本blindspot影响agentbudget |
| [2611.10335](https://arxiv.org/abs/2611.10335) | 拟准入 | support/refuteseparateconformalset受exchangeability/retrieval条件约束，coverage不等verdict可靠 |
| [2611.10307](https://arxiv.org/abs/2611.10307) | 拟准入 | partialprompt残余长度与postcutoffnegativecontrol揭FP/FN，distilledbase污染也可能无特定回忆 |
| [2611.10240](https://arxiv.org/abs/2611.10240) | 拟准入 | neededKVresident仍因RoPEdistance不可读，plannerretention+boundedposition联合干预需核exactclaim |
| [2611.10238](https://arxiv.org/abs/2611.10238) | 拟准入 | sharedtokenbudget下evidencerecall与readeranswer排序不一致，selector不能只看compression或单一needle |
| [2611.10176](https://arxiv.org/abs/2611.10176) | 排除 | Avalondeceptiontactic标注corpus加SFT改局部游戏识别，没有新增可转移执行/安全机制或失效边界 |
| [2611.10156](https://arxiv.org/abs/2611.10156) | 排除 | 完整AB新reportRewardBench加pair/triplet/rubric与generalcoherence退化，但未具名控制分离困难/长度/证据因素，不能把比较优于directscore当通用新增机制 |
| [2611.10040](https://arxiv.org/abs/2611.10040) | 拟准入 | documentationrepair比较须控制traceexposure/noisefloor，samebytes多次评测会产生表面win |
| [2611.10037](https://arxiv.org/abs/2611.10037) | 拟准入 | interactivesocialengineering要求主动核验与groundedactionclaim并测attack/defendercoevolution |
| [2611.10031](https://arxiv.org/abs/2611.10031) | 拟准入 | 各formalization/solver/inference步骤独立ZKreceipt绑定exactaction，证明计算执行不等NLpolicy正确性 |
| [2611.10030](https://arxiv.org/abs/2611.10030) | 拟准入 | 真实AISIincidentsimulatedreplications中evaluationawareness不消除实际harm选择，invalidjustification威胁monitor |
| [2611.10022](https://arxiv.org/abs/2611.10022) | 拟准入 | one-traceskillcapsule重放验证binding并有modelrecovery，区别zero-shotcompile与冷/暖请求 |
| [2611.10015](https://arxiv.org/abs/2611.10015) | 排除 | semiconductor专用MOPD/dataflywheel/harness组合与局部benchmark，未有独立通用机制增量；非因参数或行业排除 |
| [2611.09990](https://arxiv.org/abs/2611.09990) | 拟准入 | warmpeerLinUCB改变consultation/regret却F1无确定gain，midstream行为proxy不等任务收益 |
| [2611.09949](https://arxiv.org/abs/2611.09949) | 拟准入 | videoeventsignal可读但globalcount混duration，oracle/symbolrepair与realcliptransfer分离前端/读出瓶颈 |
| [2611.09923](https://arxiv.org/abs/2611.09923) | 排除 | 用户对话自主性observational社会影响，survivorship是有效分析但非本项目模型/系统机制主线 |
| [2611.09897](https://arxiv.org/abs/2611.09897) | 拟准入 | visiontoken替语义textintervention考察earlylayer模态attention差，informationdensity解释需核干预混杂 |

停止点：本文件不含评分/Methods/Books验收；日期确认、当前纠错/撤回标记及必要证据层随后推进。已校准九项在CALIBRATION单列，不在此重复计家族。

