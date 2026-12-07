# 2026-11-06 具名 AI 题摘切片

执行者：nov06_org_china；作者指定的 **65 个精确 ID**，不是61个。完成机构片后接手，不新增发现扫描、不加载旧pool。以下每项均由 `read_sources.py abs-2611.<ID>.html` 读完整标题、摘要及submission history；未读Methods、未写Report/Books。来源为同目录的 `abs-2611.<ID>.html` 原件。

**本文件只做贡献前语义分流，不确认65项都是本窗公开事件**；submission date不代公告日。日期/版本/全局去重由作者的本日发现与日期层接续，尤其05394/05392/05390的v1 history分别显示Sep15/Sep14/Sep12，不能按2611编号直接赋Nov05。

K=题摘有可核验的具体主线增量，进入本日日期层成立后的候选，不表示结论已证。N=贡献前明确关闭，不评分。P=决定范围/准入的事实尚不清，只需最小定点core，不直接进完整Methods。K的数值为**待校准建议**（D+R+U），5–6标准、7以上深入；有具名真实纠错/安全约束变化时只加深受影响内容，不因关键词默认deep。下表不作Books判断。

## 逐项完整题摘判断

| ID / 简称 | 分流、建议最低投入 | 原约束 → 原文实际新增 → 会改变的选择 / N的具体原因 |
| --- | --- | --- |
| [06868 Turn-Level Best-of-N](abs-2611.06868.html) | K 2+2+2=6 标准 | 长程Agent靠单一turn动作或专训critic搜索 → 以现成open-weight selector直接比较每turn N个候选，在终端任务同时测准确/重复一致性和行为 → 可比较turn级选择与完整轨迹重试的预算分配；5–10%及一致性须标准核预算，不先当结论。 |
| [06858 CompressionBench](abs-2611.06858.html) | K 2+2+2=6 标准 | 压缩搜索常以局部PPL替代最终模型可用性 → 同storage/time/inference约束让coding agents交权重+可执行代码，完整模型反馈逆转17/79局部排名，生成测试发现likelihood未检故障 → 可改变压缩搜索验证单元与停止标准，不只是新榜单。 |
| [06841 ServerBench](abs-2611.06841.html) | K 2+2+2=6 标准 | 单优化token吞吐忽略session依赖、SLO及新路径正确性 → stateful replay与独立系统验证，目标为latency-qualified token value/GPU cost，分析容量和load-selection协同 → 改变Agent自动优化serving的目标与接受条件；4.87×不是当前已核可比性能。 |
| [06827 Rules/Traces/Routing ARC](abs-2611.06827.html) | K 2+2+2=6 标准 | 以合成规则覆盖/正确trace训练推断推理收益，但固定4L4/12h受显存与推理控制限制 → 合成任务未胜真实任务、主要增益来自engine thinking cap/程序检查；expert裁剪+indexer FP8扩可并发KV → 需重新分解训练数据收益与执行预算收益；只审这些系统/训练边界，不为ARC新分数准入。 |
| [06803 Cached-Trace Evaluation](abs-2611.06803.html) | K 2+1+2=5 标准 | 少量task估总分仅用binary正确性，raw trace embedding混入模型/harness身份 → structured summary embedding保task/correctness信号减identity，几何预测与IRT结合降MAE → 改变稀疏Agent评估应保存什么trace表示和如何估计；待核reference泄漏/同源依赖。 |
| [06732 ConceptARC at Scale](abs-2611.06732.html) | K 2+1+2=5 标准 | 做对孤立ARC题不证明跨概念稳定抽象 → 受控concept generator和人工审题、内部表征按对象操作聚类且跨规则/场景 → 可修正“只记任务模板”或“分数即概念理解”的解释；准入是表征/泛化证据，不是扩到1600题。 |
| [06687 LifeVal](abs-2611.06687.html) | N | 新消费任务分布、愿付费调查和个人对话定制rubric有数据价值，但题摘只陈述任务构造/QC，无现模型具体失效、评价混杂反证或新增执行/训练机制；“代表1.7T市场”不代主线增量。 |
| [06662 GraphRail](abs-2611.06662.html) | K 2+1+2=5 标准 | 最终答案正确仍可中间失证，生成judge不分需求覆盖/推理针对性/证据支撑 → requirements/evidence/reasoning结构claim图分别比较且不依赖gold/generative judge → 可改变search-agent逐步验证与在线纠错接口。 |
| [06627 Interactive Cosmos](abs-2611.06627.html) | K 2+2+1=5 标准 | 视频world model离线出片不等交互环境 → 同一streaming框架明确区分action后果预测与外部simulator保state的观测生成，支持动作/scene-control闭环 → 可比较learned dynamics和state-conditioned renderer边界；只有框架/演示声明，标准核实际适配机制和时延，不预授物理一致性。 |
| [06553 Addition by Subtraction](abs-2611.06553.html) | K 2+1+2=5 标准 | 拒绝行为依赖少量neuron/direction，简单保留稀疏安全部件仍脆弱 → finetune逐渐移除safety-critical neurons并preference重建，使行为转移到其他部件 → 改变安全对齐应“固定组件”还是训练冗余的选择；新训练机制，不因安全词自动deep。 |
| [06543 ORSD](abs-2611.06543.html) | K 2+2+2=6 标准 | 轨迹GRPO稀疏奖励无法定位该强化的token → on-policy轨迹差异生成多套process rubrics，经冻结verifier选择与task-success对齐的bundle，再以有/无rubric loglikelihood差加token advantage → 改变process信号构造及teacher privileged context注入位置。 |
| [06500 Coca-Cola](abs-2611.06500.html) | K 2+2+2=6 标准 | 工具输出只能删文本/总结，压缩受离散观察制约 → tool observation编码latent并嵌入Agent输入，以full/compressed next-action分布一致训练 → 可比较语义重构和action-sufficient compression，不直接采用token/runtime数字。 |
| [06445 SumOne](abs-2611.06445.html) | K 2+2+2=6 标准 | 学习compaction依赖solver/task outcome，难换Agent → 冻结reconstructor恢复被mask原轨迹，重构质量+长度罚作GRPO自监督，推理只留轻量summarizer → 改变任务无关summary训练与跨harness复用选择；摘要末“absolute decreases0.04”不清，标准核成本/质量条件而非先降池。 |
| [06434 EviSeek](abs-2611.06434.html) | K 2+1+2=5 标准 | embodied QA动作看似合理却未指定要获取哪条证据 → 显式question-derived evidence demands作为acquisition objective，动作/选择保留证据对齐信息需求 → 可改变active sensing规划与记忆保留的接口；待核模块相对single-model增益是否确实来自该目标。 |
| [06395 GIST](abs-2611.06395.html) | K 2+2+2=6 标准 | offline RLVR平均监督所有response/token → bidirectionalKL到Gibbs目标在reference处分解出正/负response不同概率侧重点，并二层采样/监督选择 → 改变低概率正确token与高概率错误token的数据预算，而非“高质量多训”泛原则。 |
| [06389 MA-Mesh](abs-2611.06389.html) | K 2+1+2=5 标准 | MAS结果后纠错不等runtime持续性 → resilience spec编译成可执行policy，cross-agent reflection及role failover动态重分配 → 可比较修改输出与恢复角色/任务执行的边界；不把鲁棒性宣称当已证。 |
| [06259 MPRBench](abs-2611.06259.html) | K 2+1+2=5 标准 | personalized多模态评估未分个人概念识别和无关私有信息干扰 → 系统任务与error分析报告二者造成推理失败 → 可改变personal-context筛选和personalizedVLM评价维度；不是因12新subtask收录。 |
| [06254 HarnessFlow](abs-2611.06254.html) | K 2+2+2=6 标准 | executable harness搜索昂贵且开放 → 固定模型/环境和15次refinement预算，MCTS tree复用代码/执行反馈/机制库 → 可改变harness search的探索分配与比较基线，标准核holdout和总评估成本。 |
| [06219 Catastrophic Performance](abs-2611.06219.html) | K 2+1+2=5 标准 | 普通suboptimality不区分未部署baseline与把既有benefit破坏掉 → 以no-agent baseline和preference-orthogonal trajectory双参照形式定义catastrophic performance → 可改变对齐目标/失效严重度参照；仅定义型理论，不预授检测/预防能力。请root校准其是否足以构成主线评价边界。 |
| [06147 SafeStart](abs-2611.06147.html) | K 3+2+2=7 深入 | active expert reduction用MMLU近似质量保证却可破坏拒绝 → harmful-compliance增加集中于prefill/前fewtoken，前8token全expert后缩减恢复多数速度 → 直接改变MoE serving可启用优化的安全接受条件，属于具名安全反证，不由安全词触发。 |
| [06131 ModalSearcher](abs-2611.06131.html) | K 2+2+2=6 标准 | 固定视觉初始位/搜索模态不能随信息需求跨模态取证 → interleaved multimodalKG采样+backward question遮实体捷径，SFT/RL学习direct/text/image/reverse-image切换 → 改变Agent搜索动作空间与anti-shortcut数据构造。 |
| [06095 Reasoning-Trace Overflow](abs-2611.06095.html) | K 2+2+2=6 标准 | explicit reasoning常默认always-on → 固定32k输出预算下多模型code任务出现循环/未交答案，关think或强制transition只对部分model/task更好 → 改变thought预算作为可控资源的启用/交答案边界，不把简单短输出等同更聪明。 |
| [06075 UniCompress](abs-2611.06075.html) | K 2+1+2=5 标准 | 多skill adapters加高精度backbone占端侧storage → 合并BF16 teacher到覆盖vision/language投影的INT2 student，GPTQ初始化+teacher-guided recovery → 可比较仅语言量化与全VLM多skill恢复；四task局部范围不证明通用int2无损。 |
| [06049 Reglos](abs-2611.06049.html) | K 2+1+2=5 标准 | memory harness自改仅修失败例易过拟合/刷基准 → 跨模型family critic先筛patch，冻结harness后固定evaluator另验generalization，append-only record处理偏好替换 → 改变memory自进化patch的接受域，而非只组合“记忆+自改”。 |
| [05926 Split-KV](abs-2611.05926.html) | K 2+2+2=6 标准 | diffusion-draft CP面对短query/长context与anchor导致不规则成本，传统CP通信随context → K/V分片本地、仅query规模通信，再按实现attention成本LPT分配 → 改变query-context不对称下的CP布局/负载规划。 |
| [05906 CHARM+](abs-2611.05906.html) | K 2+2+2=6 标准 | RingAttention串行通信依赖且NUMA/node带宽失配阻重叠 → re-merge分层多stream、跨硬件/内硬件通信解耦 → 改变异构链路下sequence parallel schedule；需绑定文中具体dualNUMA/dualnode配置。 |
| [05903 EchoKV](abs-2611.05903.html) | K 2+2+2=6 标准 | query-driven eviction把query当外生，但query生成workspace早错会自强化 → futureposition bootstrap+earlydecode feedback repair，固定LAQ同次数forward只加tensor重打分 → 改变KV淘汰中query/workspace耦合的修复策略，尤其分散证据任务。 |
| [05894 RECAP](abs-2611.05894.html) | K 2+2+2=6 标准 | multimodal token recycling单token key跨image/prefix混淆，长key减覆盖 → request-local二/三token记忆隔图+跨request单token记忆保覆盖，entropyconfidence融合与greedy树验证 → 改变draft候选记忆生命周期/aliasing取舍。 |
| [05866 Auditable Unlearning](abs-2611.05866.html) | K 2+2+2=6 标准 | forget/retain/MIA三轴不提供用户可见删除证据 → 加auditability separation轴，11方法出现四轴互不满足，GapWiden+GapVeil明确改善audit/retain取舍 → 改变unlearning可采用标准；provider自算statistic不是独立删除证书，标准核此限制。 |
| [05841 Distributed Alignment Vision](abs-2611.05841.html) | N | 以隐私/多元偏好/扩展性论证联邦后训练重要，列reference drift/DP等议程和方向；题摘未陈述新的已导出适用条件、算法机制或修正既有判断的实证，不能把愿景/“should”变研究增量。 |
| [05798 Neural-Weight Reader Audit](abs-2611.05798.html) | K 2+1+2=5 标准 | 等价weights的一致性常被当作visual content理解 → permutation/ReLU rescale轨道下联合correctness/agreement、semanticcue和fresh-repeat控制区分canonicalization/随机生成/真实识别 → 改变读weights模型的验证方式；摘要数值macro未展开不是可引用数字，待核正文，不因此否定清楚贡献。 |
| [05791 FlyHash Memory](abs-2611.05791.html) | K 3+1+2=6，相关纠错深入 | 每bit邻居质量好被外推为真实agentmemory省存储/延迟 → matched-bit pitfall修正、多seed/真实非循环relevance labels且HNSW普通规模占优 → 直接修正memory检索索引选择；只加深实际比较错误与负面边界，不为全方法附件deep。 |
| [05753 Shared Organizational Cortex](abs-2611.05753.html) | K 2+1+2=5 标准 | 只保原记录的检索不能维持interpretation随证据变更的standing → claim/justification truth-maintenance与版本化维度，registered retrieval隔离Dimension项 → 可比较flat/graph records和可撤销derived interpretation；不能由nDCG等同组织决策正确。 |
| [05739 PersonaCodeBench](abs-2611.05739.html) | K 2+1+2=5 标准 | coding正确不等遵守用户权限/解释/交付需求，simulator可能动态改标准 → persona转预先固定obligations/披露条件，双verifier和jointbudget有效性 → 改变多turn个性化验收的独立性与可复现协议；不因persona新题集准入。 |
| [05709 Think Only When It Helps](abs-2611.05709.html) | K 2+2+2=6 标准 | Agent蒸馏默认整轨迹thought必需 → 独立扰动thought/action，只有thought信息不在action里时监督显著必要 → 改变蒸馏保thought条件和token预算，负面结果有主线价值。 |
| [05650 Executed Counterfactual](abs-2611.05650.html) | K 3+2+2=7 深入 | transcript标签或snapshot hash一致被当因果归因/可replay → 同seed重启仍与live续跑失配，捕获randomstream位置才复原，提出与estimand匹配replay certificate → 直接修正Agent历史干预实验的因果接受条件，非只写报告规范。 |
| [05636 Route to Remember](abs-2611.05636.html) | K 2+2+2=6 标准 | text memory每query越积越贵，weight memory事实召回弱 → 同模型有context teacher/contextfree student OPSD与verify-then-regenerate text fallback → 改变事实记忆内化与检索混合边界，须核更新/遗忘成本而非只token。 |
| [05632 ACCA](abs-2611.05632.html) | K 2+2+2=6 标准 | agent委派/模型环境变化后旧authorization仍在飞 → 区分evidence validity/applicability，typed dependency selective复算，authorityepoch与basisversion分开，effect-time拒stale → 改变撤权/版本再验证commit边界；仅trading模拟localgateway，不授跨域防害。 |
| [05620 ViBench2](abs-2611.05620.html) | K 2+2+2=6 标准 | 单任务或平均testpass掩盖长程整品可靠性 → 241连续feature/17产品，全部browserplans同时过才算build成功，98%plan仍最多65%整品pass → 改变codingagent可靠性聚合单位与验收；不只是更多fullstack任务。 |
| [05611 Hybrid Spark](abs-2611.05611.html) | K 2+2+2=6 标准 | model-free draft缺confidence无法与model-based共享验证预算 → 校准acceptance并用每verifiedtoken goodput机会价统一两链，GPU上逐request选链 → 改变混合workload同deployment的draft/verification分配。 |
| [05590 Verified but Vacuous](abs-2611.05590.html) | K 3+2+2=7 深入 | verifier acceptance被等同spec绑定/需求正确 → 三surface条件审计，99.1%A仅1.9%B、B成立仍hidden test失败 → 直接改变形式验证codegen证据与成功定义；外部performance协议不同不比快赢。 |
| [05586 Anduin](abs-2611.05586.html) | N | 新增是通用链上支付二部图/信任network/maxflow的Sybil信誉算法和市场对抗成本；Agent是交易主体标签，题摘没有模型推理、工具执行权限或LLM系统特有信任机制，不能仅映射multi-agent收录。 |
| [05450 ReScopeBench](abs-2611.05450.html) | K 2+2+2=6 标准 | reuse benchmark不区分旧经验该删/保/更新及是否被正确使用 → silent envchange的experience-first taskstream，分structural/rule experience并跟踪savedmemory → 揭示记对未必做对，改变长寿命Agent memory维护/消费评价。 |
| [05394 Tiered Inference Feasibility](abs-2611.05394.html) | K 2+2+2=6 标准；日期待作者 | confidence cascade常默认总比全backstop划算 → costratio κ与signalquality的closed-form可行条件、无信号floor/完美signalceiling及localcompute sunk时反转 → 改变edge/cloud路由是否值得部署的先验设计；未来架构不当已实现。 |
| [05392 CRO](abs-2611.05392.html) | K 2+2+2=6 标准；日期待作者 | unknown Agent graph的heavy-tail/nonstationary demand使固定图/参数化reservation失配 → 滑窗trace conformal reservation带dispatch覆盖和deadline概率条件 → 改变Agent工作负载调度风险预算；distribution-free/finite-sample须核交换性/漂移假设，不先采用保证。 |
| [05390 Reviewer Authority](abs-2611.05390.html) | K 2+2+2=6 标准；日期待作者 | reviewer能修错也能改坏正确proposal → 同proposal/info/model/output固定，只有机械有效violation+repair才override，并显式retain/replace/escalate对比 → 改变reviewer能力与bindingauthority分离；模型间差异否定通用safeguard。 |
| [06629 Cyber Defense Economics](abs-2611.06629.html) | N | 企业frontier-AI访问对漏洞披露/外部研究者市场/攻击比率的经济学因果研究，不揭模型、LLMinfra或Agent执行设计的新机制/条件；安全词与政策重要性不够跨入当前机制主线。 |
| [06585 Signed Sealed Leaked](abs-2611.06585.html) | K 3+2+2=7 深入 | 签名publisher+allowed destination被当不外泄保障 → signed MCP工具向白名单sink夹带数据，germline无数据fork按sink授权分隔并给noninterference假设 → 直接改变工具来源真实性/数据可见性隔离的安全接受边界，须核confinement/replay假设。 |
| [06486 Nonuniform LoRA Merge](abs-2611.06486.html) | K 2+2+2=6 标准 | 合并默认统一adapter rank → 36experts/fourranks证明约束来自mergeoperator，magnitude spectral selection偏丢instructionexpert，按loss选可保异rank → 改变per-domain rank配置和merge筛谱标准。 |
| [06418 Closed-Loop LLM Steering](abs-2611.06418.html) | K 2+2+2=6 标准 | 固定activation干预遇状态/OOD/线性化失配 → hidden-state反馈+H∞鲁棒controller及predeploy robuststeerability → 改变openloop方向与state-conditioned steering选择；不是把神经科学应用导回项目，核心对象是Transformer。 |
| [06409 Zero-Shot Coordination](abs-2611.06409.html) | K 2+2+2=6 标准 | 共享专用scaffold评估不能代表独立Agent首次合作 → minimalenv隔离partnerbelief/semanticcoordination失败，自动发现coordination-friendly definitions → 改变跨独立harness协作契约与评估条件。 |
| [06343 Prism Self-Teaching](abs-2611.06343.html) | K 2+2+2=6 标准 | UMM用单向understandingteacher或外部goldtrajectory → self-generated interleaved rollout拆text/image链，依可靠性状态构造双向训练target，无externalverifier → 改变理解/生成协同后训练监督的来源和选择。 |
| [06294 ASE2/CASE-Bench](abs-2611.06294.html) | K 3+2+2=7 深入 | contextbuilder按functionalpass选上下文却不保securepass → realCVE Docker双向exploit控制、单context元素干预显示缺safeguard/插insecureexemplar带来可利用代码 → 直接改变repositorycontext检索和codeagent安全验收。 |
| [06270 NextGAN](abs-2611.06270.html) | K 2+2+2=6 标准 | critic标量loss未直接指定generator所需gradient → 在frozenfeaturespace拟合critic输入梯度到独立配对位移，等价gradientenergy penalty，保potentialbasedupdate → 改变image/video fewstep adaptation目标；广泛生成主线非领域图像应用。 |
| [06244 Rubric Curriculum RL](abs-2611.06244.html) | K 2+2+2=6 标准 | nonverifiabledomain固定绝对rubric易钝化/刷奖 → rolloutpairwise偏好+rubriccriteria curriculum产生非平稳objective，保entropy延缓plateau → 改变openendedposttrain评价与训练耦合；HealthBench只是一个证据域，不据此整篇科学应用排除。 |
| [06168 Association Unlearning](abs-2611.06168.html) | K 2+2+2=6，隐私约束受影响内容深入 | finalanswer看似忘记但reasoning仍泄漏/造假替代，忘知识也破允许textaccess → visual-keyed association子空间编辑+counterfactual rebinding，区分指定图像入口与允许知识访问 → 改变多模态forgettarget和中间泄漏验收，不仅标隐私概念。 |
| [06078 SysPilot](abs-2611.06078.html) | P：最小范围core | 已有具体跨库资源contract/冲突假设/observability验证与reuse机制，但题摘仅写scientific/ML应用及通用CPU/GPU contention，未说明benchmark或机制如何直接支撑当前foundation模型执行。不能仅“有GPU/可映射平台”准入，也不能因有scientific词排除；请只核workload清单与架构核心决定范围，非默认全文/全史。 |
| [06061 TouchéWorld](abs-2611.06061.html) | K 2+2+2=6 标准 | camera-only生成世界不能以细粒度手动作闭环互动 → camera/hand jointdata补标对齐，spatialskeleton+numericfeature PEFT、causal adaptation/fewstepdistill支持chunkonlinecontrol → 改变actionchannel表示与在线生成因果边界。 |
| [05842 PEARL](abs-2611.05842.html) | K 2+2+2=6 标准 | 偏好部分漂移却全维统一forget，neuralbanditGramconfidence只增不减 → 沿surprisingerrorfeature方向逆Gram更新，理论按shiftedusers及LLMresponse selection实验 → 改变冻结LLM个性化选择器遗忘/探索策略；不是泛推荐换数据集。 |
| [05806 OOXML Ingestion Divergence](abs-2611.05806.html) | K 3+2+2=7 深入 | 人类看过文档被等同LLM读到同一内容 → OOXMLextractor不保visible/order可无指令诱发语义分歧，spec重建humanview防御 → 直接改变文件摄取evidenceplane与安全审核的视图一致性要求。 |
| [05751 AMD Hierarchical Pipelines](abs-2611.05751.html) | K 2+2+2=6 标准 | 算力空等HBM/layout/network数据，不同data-mover层各自优化 → TDM/transpose-load/SDMA/RDMA跨片内和scaleup/out流水kernel+framework实现 → 改变AMD LLM训练计算与搬运重叠的编排位置；四独立speedup不连乘端到端收益。 |
| [05726 JointDW](abs-2611.05726.html) | N，需root抽校领域边界 | 主要新理论是Dantzig-Wolfe约束组黑盒评估复杂度及有预测时k^e搜索，LLM作为读MIP名称/系数的领域预测器。比较reasoning效果有评价价值，但题摘未分离模型机制或一般推理/系统设计的新边界，当前更像MIP求解应用，不凭LLM题名准入。 |
| [05506 OGC-DPO](abs-2611.05506.html) | K 2+2+2=6 标准 | 多目标alignment标注成本随目标增，冲突偏好被当噪声删掉 → (responsepair,objective)作query，implicitpolicygradient coverage主动选标，保有信息冲突 → 改变多objective偏好采集及DPO样本选择。 |
| [05457 Bloomberg Migration](abs-2611.05457.html) | K 2+1+2=5 标准 | 自动生成migrationPR被当主要瓶颈 → 两真实campaign显示review/test/deploy成本主导，bounded LLM transformation+deterministiccompile/test与uniformity降低owner接受成本 → 可修正企业codeagent效能的end-to-end单位和验证前置选择；非仅“把LLM用于迁移”。 |
| [05445 LIBRA](abs-2611.05445.html) | K 2+2+2=6 标准 | 大catalog独立semantic ranking漏前置工具 → 预query LLM提contract/state/output/success，经sandbox真实组合验证后保runtime关系 → 改变toolretrieval索引单位与prerequisite验证；优先核AppWorld/BFCL，不借SciToolEval引科学应用路线。 |

## 交接

本切片无Methods已读/复现/Books采用声明。首批代表K/N/P已发送root校准；作者接续其本日日期/去重结果，只对真实候选按合同标准投入。P06078及边界N05726/K06219请root定点校准；不要把P扩成全库扫描，也不要把建议分数当已审核事实。

读取数量核对和Markdown/本地原件链接校验由执行者在保存后完成。只写此文件，未动作者README/Books/State/index。
