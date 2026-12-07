# 本轮精确v1题摘筛选与采用边界

原件均为本目录 `REPAIR_ABS_2512.<短ID>v1_20261114.raw`，解析txt只辅助阅读。完整题摘是准入层，不是标准/深入证据完成。四主题修正267出现/206唯一、旧185相交43；新107相关/含糊题名进入AB（原94＋R9窄恢复13），不是所有206/分类全部Methods。下面只记录已实际读完的范围；尚未判的普通待办继续。

## 1. 首60项完整AB：P/明确关闭

### 日期联合界跨日，只保潜力，不正式评分/Methods

| v1短ID | 准入命题或具体关闭理由 |
| --- | --- |
| 08933 | C：212人/64AI/92组的支持/反对personas对教育论证与学习收益作用；未给模型形成/Agent执行可靠性的独立机制或边界，教育效果不转AI系统因果。 |
| 08935 | C：screenwriter/director/actor三级既有角色生成社会实验脚本，证明场景可演出/降低门槛，没有新增执行规则/受控系统可靠性条件。 |
| 08936 | 决定事实待最小引言/贡献补读：SHARP原则、人/autorater/redteam/用户反馈组合本身不足；13k部署中具体何种初测遗漏若改变评价边界才P，不因安全标签默认深审。 |
| 08937 | P：GPT4o/GPT5一般benchmark增益与专家评价advice排序反转，评价人口/维度不能互换；不授健康建议。 |
| 08943 | P：irrelevant与misleading双检索噪声训练、keyinformation summary修正压缩遗漏；不是仅更短摘要。 |
| 08944 | P：intrinsic/extrinsic hallucination与unanswerable refusal独立reward支持，不能以reasoning能力代factual可靠。 |
| 08945 | C：50MBT人机对话/五精神科医生评模型文本临床形式，未给新的可迁移模型机制或系统设计条件；不把语言结构等同心理状态。 |
| 08946 | C：15类社会/法律挑战与现有缓解/未来机会分类，AB未有具体新机制、可比测量反证或改变主线的条件。 |
| 08951 | C：GPT4+用户选择进化GLSL的创作交互系统/用户研究，未披露新执行/验证机制或其失效条件；不从广泛可用宣称造系统贡献。 |
| 08953 | P窄评价：confirmation提高用户acceptance不认证diagnostic correctness；AI建议/人机接纳与最终正确性人口需分账，非临床可靠。 |
| 08957 | P：rawactivity预训练多任务与future-known-event crossattention，不将已知假期条件与未来不可知行为混同；275Btoken只是作者人口。 |
| 08964 | P需精确分责：本次v1实际是Spectral Edge Attacks，不是current `T2T-LA`。谱边fragility引导删/加边的无梯度攻击与鲁棒评价可支撑学习机制；不把current LLM-agent命题倒填v1，跨日日期仍未解。 |
| 08965 | P：88人工prompt的chainable constraints/strict-loose可执行核，复杂instruction逐约束-v整题，非金融能力排名准入。另NeurIPS25具名早稿需核。 |
| 08968 | P：单expert的cohesion/uncertainty/compute proxy路由；EUD/SSI不等实测energy，潜在取舍需原机制/归因限定。 |
| 08979 | P：乱帧后既有视频benchmark仍高分的shortcut反证，VECTOR排序与MECOT需分评价/训练。 |
| 08980 | P：multiimage工具RL的action/trajectory双层mask与visualrevisit，训练稳定性/输入支持改变；不采宣传数。 |
| 08981 | P：跨群体textfeatures注入faceembedding的demographic-videntity条件取舍，BMVC workshop具名早稿先核；不授公平/隐私保证。 |
| 08982 | P：conditional one-step consistency的highnoise训练分配与dualobjective，不以unconditional现成recipe直接覆盖条件增强。 |
| 08985 | P：按verifierthreshold非均匀重分配T2I搜索计算；不以2–4x与同GenEval认同总预算。 |
| 08991 | P：state→deterministic observation surrogate/control-difference loss与conformal trajectory error供reachability，非真实物理全认证。 |
| 09005 | C：body/face motion representation、datasets、metrics、techniques综述与未来方向；没有具体新盲区/混杂测量或机制，不因first comprehensive称长期增量。 |
| 09006 | P：Double/TT fine-tuning与prompt/RAG选例在Llama3.1-8B漏洞检测的适用条件；ESORICS25具名先稿需核，非安全工具质量保证。 |
| 09010 | P：视觉encoder正交轴merge与LLM低通prune直到末层零视觉token；lossless是待验质量主张非身份。 |
| 09015 | P：TF-IDF+小MLP蒸馏denseembeddings为web训练数据组织/检索提供质量-成本分支，非FastText接口名称改写。 |
| 09066 | P：audiojudge用Beta表示人标正确性与分歧，均值相关不替逐题真值/方差校准。 |

### 联合界Dec11的具体P，先评分/正式必要域后审阅

| v1短ID | 原约束→增量→判断 | D+R+U | 下一必要域 |
| --- | --- | --- | --- |
| 09056 | pose需训练→VLMsaliency concept3Dmap+对应→zero-shot feature与几何配准分责 | 2+1+2=5 | map/saliency/3D correspondence、benchmark/view/template支持、费用/失败 |
| 09081 | 相近composition难区分→agent造对照+preference训练→数据区分性与toolteacher偏差 | 2+2+2=6 | 造数/筛选/偏好目标、T2I质量同预算/消融与独立judge |
| 09101 | 连续action采样慢→discretetoken masked/refine与newobs轨迹修订→可变action计划-v已执行 | 2+2+2=6 | MGPshort/long、discretization与sim150task/丢观测/成本，不授真机 |
| 09108 | 单组件调优忽略耦合→语义遗传联合config+logs→搜索配置与独立evaluation分账 | 2+2+2=6 | configurable discovery/mutation、4agent selection/heldout/全搜索调用费用 |
| 09148 | 线性化KG显著路径误依赖→PRD/SAS与posthocdetector→代理相关不等因果grounding | 2+2+2=6 | metric/labels/训练测试、同KG与semantic/confidence控制、hidden访问成本 |
| 09164 | single-scale3D无法zoomdetail→scaleadaptive surfels+progressivedetail→可视生成-v物理worldstate | 2+1+2=5 | 3Drepresentation/progressive/dataset与quality/scaleconsistency，非physics |
| 09172 | compositional class复现→session/agnosticprompt+recencyteacher→forget与novelcompositions共验 | 2+1+2=5 | teacher/anchors/projection、closed-worldsplit/消融/存储费用 |
| 09187 | staticdeception分类不验多轮→producer/detector分离+rolelogs→honestyselfreport-vgamegroundtruth | 2+2+2=6 | 有具体安全评价反侧，仅深入label/role信息/falsepositive/100run分母，不全附件 |
| 09196 | 无profile代码试改→profiling引导变换/验证loop→目标bottleneck与净搜索成本 | 2+2+2=6 | profiler反馈/transform/正确性、kernel/GPU/baseline/profile全费 |
| 09199 | circuit设计prompt胜负依格式→representation/training比较→结构validity与语义物理正确分账 | 2+1+2=5 | 仅局部model/format/heldout/稳定性与constraintchecker，不引模拟科学应用 |
| 09212 | proxy-policy不合可能共享无知→PACS/Kendall与targethumanquery→conflict不能自当谁正确 | 2+2+2=6 | conflict/反馈选择、biasedproxy与独立humantruth/总标注预算 |
| 09215 | 密集多视cue纠缠→external multi-layer scenegraph主动读→空间数据索引-vVLMreasoner | 2+2+2=6 | 构图/toolvisibility、zero-shot同input权限/检索/费用 |
| 09238 | fixedsparse不跨prefill/decode→离线headbudget+online冗余选token→读稀疏与存储压缩分账 | 2+2+2=6 | 校准与近似界、128k/model/同kernel/全KVpeak/质量/预算 |
| 09247 | flattenimage不产layeralpha→canvasjointlayers+iterativeerase/RGBAcodec→可编辑结构与视觉质量分账 | 2+1+2=5 | layer/alpha表示、train/canvas/erase、独立层结构/费用 |
| 09254 | generalreasoning不保协商理性→三gamecontrolled anchoring/modelequilibria→payoff与rationality非同度量 | 2+1+2=5 | payoff/valuation/角色/turn预算、随机/seed与先手锚控制 |
| 09271 | longprompt平均MOS不可归因→entity/attribute/relation人标graph→匹配/score解释与human支持 | 2+2+2=6 | annotation protocol/14k、judge/heldout/分项权重与费用 |
| 09275 | trainablePE容量不免费→单层ICregression Rademacher与对抗界→bound-vempiricalrisk分责 | 2+1+2=5 | 具体norm/dim/PE假设、upperbound与simulation，不普遍归罪PE |
| 09277 | memorybound tokenbalance反增expertbytes→activeexpertrouting+globaltopk gather→负载单位依phase | 3+2+2=7 | 深入仅routing/objective/守原router与8A100-vB200sim对照/SLO/费用；AB原totaltoken表述矛盾保留 |
| 09282 | 多restorationtask混合静态→equilibrium数据mix+taskMoEprior→任务配比与prior容量一起核 | 2+2+2=6 | v1事件-v早FoundIR关系、mixlaw与schedule、同预算/50task反退 |
| 09310 | unimanualplan不含双手占用→worldpoint/subgoal/skill绑定→affordance与同步executability分责 | 2+2+2=6 | 3module/handstate/skill权限、sim/real证据、失败与成本 |
| 09321 | attacker不知multiinput顺序→orderobliviousloss/orderGCG→部分source可控与排列风险 | 3+2+2=7 | 实际安全反侧深入只attack知识/顺序/预算、3data12model/防御与全费 |
| 09331 | shard scattergather放大远程IO→globalgraph/query状态迁移→locality-vhandoff网络/尾延迟 | 2+2+2=6 | state/termination/dedup、10server/0.95recall/100M1B/相同hardwarebudget |
| 09349 | VLM语义与连续control断裂→criticalobjectprior+consistencyloss→semantic-vaction约束 | 2+2+2=6 | prior/RL/loss、CARLA训练/未见scenario/同budget，非真车安全 |
| 09350 | OCR只测已有文字→contenttoken/regionattention guidance补omission→textrecall-vspelling/画质 | 2+1+2=5 | 两loss/earlystep/regionproxy、同generator/预算/独立OCR与费用 |
| 09354 | 先encode全帧再答→queryadaptive perceptionloop→少frames不等sameevidence/quality | 2+2+2=6 | 实际loop/framequota/5benchmark名单冲突、输入/质量/端到端费用 |
| 09369 | neuralpathencoder/多LLMrank费→orderawareHDC+oneLLM→检索表示与adjudication分责 | 2+2+2=6 | exactv1PathHD-vcurrent题名、pathbinding/TopK、3KGbench/同权限/全费 |
| 09373 | pairmatching不globalconsistent→jointlatent attention+SE3N diffusion→coarsepose与refine联合条件 | 2+1+2=5 | 2Dpriortransfer/denoiser/ELBO假设、3data对照/求解费 |
| 09406 | pairedhumanrobotvideo稀缺→inpaint+posecue跨embodiment→视频可视迁移不授执行物理正确 | 2+1+2=5 | unpaired支持/posemapping/Wan2.2训练、同cue/quality验证/全费 |

09309已看到精确SEC25 Dec3–6先稿线索，P为分割offload/多server隐私边界，但先核原DOI/公开资格，不预评分或采用。09088完整AB为192人qualitative calibratedtrust/intuition扩展，无模型机制或可验证执行约束，C不把HCI人感受当系统可靠性。09117 formalcategory grounding论证尚含糊，待少量definition/claim决定域，不预Methods。09142 toolkit仅统一Dialog/评估/activation/audio现有能力，没有具体新对象契约/失效条件，C。09149MMPI persona benchmark只报告不同modelfamily模拟差异/随训练进步，没有具体改变主线判断的条件，C不以人格问卷等同人的心理。09222CORE的operators+semanticstate替history是既有摘要/状态组织，AB明言模拟prototype的42%非realestimate，未给新状态一致性/恢复/执行语义，C不由token节省造新机制。09394是以LM研究人类可能语言的未来program，未给本次具体架构增量/验证反证，C且不引回暂缓科学应用。

本节P仅首60完整AB的实际判断；其余47新AB、日期与原候选证据/Books普通待办继续。不从此页数量推DAY完成。所有拟P和反证项请sole逐项校准，普通C按主题/理由分层抽检，不叫107/163全量独核。

## 2. 后47项完整AB及R9有限恢复

已实际读取原选择60–93与R9新增13的完整精确v1 AB/comment。以下P需要先按精确原件联合界确定资格；表中分数为拟处理命题的事前路由，不将日期未知者提前列本窗正式候选。实际原料是局部实验或机制，非用任务/组件名称硬排。

| v1短ID | 约束→实际增量→判断 | D+R+U | 下一必要域 |
| --- | --- | --- | --- |
| 09472 | 多model冷启损TTFT→universalworker/evictaware prewarm/切换→预测-v真实resident分责 | 2+2+2=6 | placement/forecast/共享KV内存切换、trace/TTFT/请求与全部warm费 |
| 09485 | 动态安全策略缺闭环→parallelSecLoop反馈SA-GRPO→策略执行/验证-vreward | 2+2+2=6 | 真实安全反侧仅策略权限、验证/反馈、5bench攻击对照与全费；先IEEE原稿资格 |
| 09496 | subgroupbalance非必胜→latent separation预测partialFT敏感性→收集配比依表示 | 2+1+2=5 | hypothesis前提/四visionlanguage干预、分组/分配与对照/费用 |
| 09504 | timbre/style纠缠→StyleCLAP/cCFG hierarchicaldropout→多条件guidance独立合同 | 2+2+2=6 | 表示/分层CFG与REPA消融、intelligibility/style独立、人评与全费 |
| 09506 | 金融capability不保multi-turn safety→HICS/evidence/动态option→拒答-v真实受约束结果 | 2+2+2=6 | 实际安全反侧仅harmfuldialogue/falsepositive/rule真值、21model15tasks与校准；非法规指导 |
| 09510 | visiblemask不等occludedextent→amodal/occlusion双head→推测遮挡结构-v观测分开 | 2+1+2=5 | 双head/loss、synthetic/COOCA/KINS同权限/质量/真实执行范围 |
| 09530 | attention训练轨迹不等OT最优→dummyclass geometry/MLP替代→先验几何和优化费用分开 | 2+1+2=5 | OTcoupling/初始化、standardizedtabular有限对照与复杂度，不授通用Transformer替代 |
| 09537 | reactive locomotion/navigation/safety耦合→分模块RLshield+exteroestimator→时序/仲裁接口 | 2+1+2=5 | 三policy与point输入/时钟、真实/模拟/ablation，非所有机器人安全 |
| 09538 | multinomial重复造成UQvariance→beamset一致性+质量下界→coverage-v真实不确定性 | 2+2+2=6 | beamassumption/概率mass bound、6QA同预算/duplicate/seed与wall费 |
| 09543 | SLM省参数不省Agent总能耗→四scaffold固定硬件2SLM低success测量→success分母与循环费分账 | 2+2+2=6 | 150run/配置、energydevice/memory/失败/同任务、框架-v模型因果限制 |
| 09549 | securitypaper高分可受评估陷阱驱动→72paper audit+4controlledcase→评价有效性审计 | 2+2+2=6 | 实际安全/设计反侧只四case关键对照、9pitfalls/audit分母/不确定，不重72paper全文 |
| 09619 | VLA只RGB忽geometry→VGGTteacher对齐LLMvisualhidden→teacher/source-vaction消费分责 | 2+2+2=6 | teacher位置/loss、Bridge同数据-vUniVLA、LIBERO/splits与fee |
| 09627 | demo语义相似不等ICLutility→delta帮助矩阵蒸馏encoder→检索分数与LLM效果分账 | 2+2+2=6 | MMR/delta/MMD目标与训练testcrossdomain、baseline权限及全teacher/检索费 |
| 09629 | NLprompt不可直接认证plan→PDDLvalidator/refine+planner→形式正确-v原spec语义 | 2+2+2=6 | orchestrator/validatorloop、domain/problem/result翻译、歧义/失败/全调用 |
| 09679 | 长CoT未必增code质量→structure/teacherquality/type/capacity条件比较→模板-v内容分责 | 2+2+2=6 | 5paradigm/6model/语言、6Python+12lang同budget、MI只是解释视角 |
| 09682 | 小MARL任务不能推scaling→deterministicgames与Dijkstrabaseline→agent数规模/控制分账 | 2+1+2=5 | gamefamily/2MARL/baseline预算、局部scalability/通信，不等LLM协作 |
| 09695 | vectorselectivity误差影响混合queryplan→indexexact或adaptivesample cardinality→规划代价-v执行 | 2+2+2=6 | optimizer/index/sampling、pgvector/VBASE/DuckDB同recall/plan/全费 |
| 09758 | TLAhierarchy生成整proof易错→normalizedclaim拆分+symbolicverification→LLM提案-vchecker | 2+1+2=5 | claimgrammar/decomposition/checker失败、119theorem泄漏/预算/证明范围 |
| 09796 | universalpolicy整体部署重→SVDfactorunit/taskmorphgates→shared-vspecific与真实实体化 | 2+1+2=5 | 初始分解/softgate/部署、任务/形态split与参数-v全compute |
| 09829 | randomfault覆盖贵→sensitivityprune+RL最小faultsuite/UVM→搜索覆盖-v真实hardening | 2+2+2=6 | 实际硬件反侧仅fault权限/coverage分母/UVM/ECC面积proxy，别把软件注入当硬件攻击 |
| 09851 | tactile/vision交替失同时观测→透明STS/keyline与同步diffusionpolicy→传感producer-vpolicy | 2+2+2=6 | sensor/同步/标注+5real任务同条件、组件/遮挡/成本，非一般VLA律 |
| 09872 | BFA大参数搜索难→sensitivity+Qlearning bitsets→注入攻击权限/位置与保护分责 | 2+2+2=6 | 安全反侧深入仅BFAaccess/评价budget/模型/对照与ECC限定，非真实任意远程攻击 |
| 09882 | 小CTF排行不代表realpentest→同enterprise人/Agent比较与falsepositive→scope/时间/费用与有效漏洞 | 2+2+2=6 | 实际安全评价深读授权/network/人机权限/triage/validity分母，非职业普遍替代 |
| 09897 | 反复teacher subgoals贵→初始化trajectory提subgoal蒸馏student→plan消费/不再query与质量代价 | 2+2+2=6 | TextCraft/轨迹/teacher预算/ADaPTcomparison、解释性下降/全训练费 |
| 09927 | 单prune丢邻域context→先expand后actionmerge→视觉压缩与动作支持共验 | 2+2+2=6 | spatial/action选择/merge、LIBERO/真实输入输出tokens/全推理与quality |
| 09928 | 当前图像Markov近视→pastmotion/futuremotion joint expert→预测-vobserved与异步action | 2+2+2=6 | motion来源/teacher/未来泄漏、LIBEROlong/CALVIN/realhorizon、全费 |
| 09307 | foundation转轻量有domaingap→semanticprior+frequencydistill→teacher特征/本地质量边界 | 2+1+2=5 | distill对象/频域/训练数据、五segdata/9x分母/非临床保证 |
| 09801 | multimodalSSL语义失配→modalitychannelattn+complementaryfusion/unlabeledconsistency→私有/共享分责 | 2+1+2=5 | MEM/CIF/consistency与BraTSHGG 1/5/10%splits、标签/预算、非全部跨模态 |
| 09471 | 整序列embedding丢时序→短tubelet(2)表征对照→局部时间span/跨日内容分账 | 2+1+2=5 | 决定域先核是否仅现成ViViT应用或有可迁移受控边界，原P不借农业领域硬排；有增量才正式标准 |
| 09592 | 高频event C3D费→分解3Dconv/softspike/时空attn→算子压缩-v能耗分账 | 2+1+2=5 | 事件编码/分解、同device21.97%分母/quality、不能由spike名签硬件节能 |
| 09925 | sparseviews材质几何光照不可辨→先geometry后material的priorregularization→NVS不认证真实分解 | 2+1+2=5 | 两阶段priors/IID/seg、sparse vsdense控制/独立relight/全费 |

日期未知只保P：08934 XMED跨模态解释discrepancy与人可contest操作的grounding-readability取舍；08939 syntheticdigitaltwin的方差压缩/尾部丢失与平均populationtrend分账，非医疗推断。两项不以HCI/clinical标签直接C，仍需原publicdate，不预分数/Methods。

具体C：09458是既有typed/schema/idempotency/permission/control等架构原则与taxonomy整理，无新的机制或受控适用条件；09552为如何将现有prompt/FT/embedding用于语言科学的research-method框架，不给模型能力形成或执行机制新证据，不绕回暂缓领域；09577多agent取benchmark信息+FactReasoner原子entailment既有流程组合，AB无新文档一致性/源权限机制或受控反证；09579hybrid/hierarchicalViT-vCNN多任务性能、医学augmentation只一般既知结论，无可核新适用条件/机制，不将更好分数本身准入。

R9有限恢复C：08998是dermatology专用NAS/one-v-rest StackNet和GeminiRAG说明的系统集成，原AB无新搜索/训练机制与独立可迁移条件；09311是现成YOLO/DCNN/Transformer融合成主观suspiciousness分数与领域标签，无新通用机制/评价反证，不采现实威胁/人格推断；09492将既有VisionMamba方向扫描/teacherstudentprototype用于叶病，只报告领域指标/可视图，无新mixer或SSL训练条件；09525是maskedSTN/AE针对病人胫骨CT重建，具体科学/医疗建模应用暂缓，不借generative章节引入；09797 GNN-MoE预测网络delay/jitter/drop的领域指标，没有model系统机制增量；09917原AB明确粒子加速器FaaS控制/physics.acc-ph，非MLaccelerator/runtime，本项目范围关闭。09769是LLM合成隐写cost程序+已有进化搜索/重训detector获得任务收益，无新的Agent执行/验证机制或可迁移边界，本次贡献C而非安全威胁论文排除。

09440/09548仍待最小定义/贡献决定域（与08936/09117同类含糊），不是已关闭或正式方法审阅完成；除此107题摘层均已作具体P/C/日期层待办，全部P与安全/反证/版本差额交sole独核，普通C按source/theme/reason分层抽检并指明未核范围。不以现有书稿覆盖缩池、不以工作量改分/造争议。

## 3. 本轮后到收束（取代上文当时待办，不改真实读取顺序）

09440/09548/09117最小决定域C已R25通过，08936按R32保P但跨日不评分/Methods，09471按R37明确P5并R107必要/实际POST。09142 current-v2实际撤回是指向旧2506.10622的重复关系，R37已核，不把v1工具组合C说成全family技术错误。09589原107中已有精确AB但缺明示判断，writer§71实际补完整题摘，sole R121再定点PDF§I/贡献确认：新增为多跳时延/丢包预算/有效窗的纯网络凸优化，ordering假定上游；Physical AI是负载动机，未提供模型/动作consumer新机制，本项目C、未评分/Books0。不是按领域名、无LLM或无benchmark硬排，不追加Methods。

107精确AB现分59原事前评分P（含09187/09485具名先稿资格保留）、20跨日P、09006窗前正文、09309具名早稿资格保留与26C。08936正式准入已明确但其跨日边界不变；08964 v1 SEA-vcurrent T2T-LA保精确角色。正式日期/先稿分责以REPAIR§70/R119及最终Report§5为准，不以此计全球first。

26C中same sole实际独核22（R20九/R22九/R25三/R121一，09142版本反侧另R37全核），未逐项普通C四项08946/08951/09311/09525；未称26全Methods/全量独核。剩56题名范围止内仅09356/09621由R9实际完整发现AB范围核，其余54未逐篇AB/Methods；原69中4抽样后2恢复与另13有限恢复不混母数。准入缺项已补，原P/分数不因完成工作量改动。
