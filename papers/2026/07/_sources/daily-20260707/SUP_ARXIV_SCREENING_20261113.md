# arXiv：有界主题发现与日期门

实际执行2026-11-13。四份`SUP_ARXIV_*_THEME.xml`保存完整请求URL/查询及stop：start0/max1000，返回数等totalResults，无后页：LM38、Agent33、多模态15、System10，96跨组命中去重为89身份。只在12约定分类、正常可能对应Jul06公告的submitted tranche Jul02 18UTC～Jul03 18UTC发现；不是完整Jul06公告清单。全部89标题及完整API题摘已读；未将此前378分类NAV或1833月NAV变逐项任务。

查询为：LM分类中的language model/LLM/transformer/attention/distillation/pretraining/diffusion language；Agent分类中的agent/RAG/tool calling/model reasoning/retrieval augmented；CV/RO中的world model/VLA/vision-language-action/multimodal model/diffusion transformer/foundation model/video generation；DC/AR/PL/OS/PF中的LLM/language model/GPU/transformer。查询只发现，不凭关键词准入。

API返回当前版本，包含v2/v3；本记录只作发现层的潜贡献/排除判断，不声称当前摘要等于历史v1、不把revision号本身当实质事件。下列“潜贡献”表示题摘描述了值得核验的具体增量，但**尚未确认Jul06事件，未纳候选、未评分、未以摘要授证据或Books**。不为无法落窗的材料提前扩Methods。

## 确定去重与范围关闭

- `2607.03333v1` SPORK、`2607.02980v1` HiLS：本日旧13候选已有有效事件/证据，只去重，不搬日期/评分，不重旧审阅。
- `2608.21375v1` SchemaRouter、`2608.13571v1` InflationAgent、`2608.09946v1` HoosierHelp、`2608.14604v1` Wiola、`2609.02896v1` PiPMRE、`2608.13573v2` Year in Serving、`2608.07517v1` Judge Abstention：arxiv发号月份已晚于Jul06，此submitted tranche不等公告；不将其arxiv事件算Jul06，无具体早正文线索，不开其他日报。

初筛以下23项完整题摘已读，原先关闭当前发现的范围/增量；独立R4指出02879可能漏收，后文以具体核心证据撤回该项排除，当前此集合实际关闭22项。不授其历史精确版本已审，不评分：

| arXiv身份（2607前缀） | 具体关闭理由 |
| --- | --- |
| 03440 | 历史档案OCR修复+检索/重排应用，题摘仅报告该域指标改进，未指出新机制/已用机制的新成立边界。 |
| 20506 | HypergraphRAG加self-consistency/PPR，简短题摘只组合既有方法，未给出改变哪项设计判断的机制/边界证据。 |
| 03228 | 企业程序知识的共享治理层要求与采购PoC，未披露超出既有治理/curation原则的执行/一致性机制或反证。 |
| 16266 | 经典action-language的typed functional验证管线，没有语言模型驱动机制或足以接入本项目主线的特定证据，不以multi-agent名称准入。 |
| 02703 | 科学RSE中心现有平台/插件与流程实践；核心为科学应用适配、规范与机构治理，没有新增通用模型/系统机制，且科学应用路线暂缓。 |
| 03015 | 预测市场交易Agent的局部收益比较，未将belief→trade增量具体化为可复用机制/设计边界；不以正收益准入。 |
| 03525 | Unreal110任务/新C++运行环境benchmark，主要贡献为任务覆盖与分数，不足以证明新评价盲区或系统失效边界。 |
| 03233 | OSINT领域综述/分类与该领域缺评价统计，未建立通用评价机制的新因果/设计增量，不由hallucination术语准入。 |
| 03510 | CAGE企业治理与Prebind术语/检查框架，未披露可核验的新控制机制、反证或执行有效性。 |
| 02879 | **原排除撤回**：初筛以医疗calculator组合判不足；R4发现其single/指定工具→nested/fuzzy的评价盲区，后续核心定点已确认，见下文。 |
| 11910 | 复合材料逆设计，AIforScience暂缓，不通过beam search/Transformer重引入。 |
| 02716 | 城市交通仿真用LLM决定replan，模块组合与配置内行为变化，不新增模型/系统机制。 |
| 03414 | SemEval方面情感任务的ensemble/合成说明/结构预测组合，局部比赛方法。 |
| 03196 | WiFi人体姿态估计的动态conv/attention与调参，特定感知应用，没有基础模型表示/部署新约束。 |
| 03003 | CLPsych心理状态/文本总结任务，现有LSTM/BERT/LLM方法比较，领域应用。 |
| 03160 | 四篇西中新闻翻译prompt比较；局部reference/人评分歧，不足建立本项目新的通用评价机制或受控混杂结论。 |
| 03007 | 分子SMILES-graph学习，AIforScience暂缓，不能通过pretraining/representation owner重引入。 |
| 02885 | CBT临床对话策略组合及14案例局部效果，没有超出临床协议应用的通用机制，未将其用作安全保证。 |
| 20505 | 道路冲突预测的异质GNN/attention，具体领域分类，不由SSM/GPU术语关联准入。 |
| 03146 | Drone Exp2VLA把专家演示蒸馏给紧凑VLA，题摘主要为已有distillation路线的场景移植，没有新增动作接口/泛化或部署约束。 |
| 03209 | 3DFM初始化GaussianSplatting与姿态优化重建流水线，特定重建指标/单场景时间不证明基础表示或生成机制新边界。 |
| 05439 | 蛋白纳米粒子模型的context parallel应用，AIforScience暂缓，不借并行owner重新纳入。 |
| 02925 | HPC云实验Agent组合容器/Kubernetes/调优与四应用，未披露新的执行/恢复机制或可迁移设计反证。 |

## 尚缺Jul06事件日期的57个潜贡献线索

身份后缀/当前版本精确保留在四XML；下面只缩写2607前缀，不能当历史v1结论。各项原约束→摘要增量→待核选择如下：

| ID | 潜在增量及拟影响的选择（尚未证实） |
| --- | --- |
| 05438 | 预先按模态相关性升级→先便宜回答再按缺证据/utility升级→多模态调用决策点。 |
| 03441 | episode内TTT重复自训漂移→按重复ngram降权并运行时LoRA→持续适配的触发/稳定条件。 |
| 02966 | 固定teacher轨迹的prefix mismatch→student-visited逆KL锚→多语RAG后训练的teacher消费位置。 |
| 02975 | centralized benchmark权限共置→同任务分散角色/信息→access topology与能力排名混杂。 |
| 02807 | 单轨迹/程序陷局部→全局shepherd调local分支深度→开放搜索如何分配并行。 |
| 03220 | 单独扫描skill不覆盖配置交互→configuration树搜恶意动作→个性化安全威胁边界（不授安全保证）。 |
| 02846 | free-text记忆难执行核验→对象模型与依赖它的procedure两代码库同步验证→经验更新一致性。 |
| 02911 | 只压token忽略后续action→next-action preservation筛选compressor监督→上下文压缩的行为目标。 |
| 03162 | 精炼query掩盖偏好发现→raw query/噪声history对照→personalization的评价输入假设。 |
| 02942 | node独立routing忽略verification/backend耦合→联合physical plan+只换未发任务→workflow runtime边界。 |
| 03473 | 互信息proxy不等return→反事实消息value与unlearning→通信预算能否按真正任务价值稀疏（尚需主线关联核）。 |
| 02814 | deal rate不等授权忠实→固定counterparty经济/动态consent与deterministic checks→协商成功定义。 |
| 03316 | comment数量不等有用→大规模真实开发者反馈分层→Agent review验收与用户意图错配。 |
| 03451 | 复杂skill优化组件不清→轨迹探索/属性共识/独立gate最小化→harness优化的必要组件。 |
| 02927 | video search只text丢证据→时间/空间/多模态工具轨迹与双分支policy→工具和答案reward解耦。 |
| 03423 | 单工具准入不保组合→monotone policy composition+taint→组合权限边界（安全命题未采用）。 |
| 03324 | 电力/冷却/AI workload分离→跨站与站内层级调GPU/时间→job/energy联合约束，待核是否超领域配置。 |
| 02805 | 双向Mamba状态不能prefix-cache→reverse scan限active block→hybrid diffusion精确状态复用。 |
| 03236 | confidence不含proposal历史→EMA/history gate+固定当代proposal→diffusion commit时机。 |
| 03528 | correctness/calibration目标不等selection→AURC直接RL→risk/coverage后训练目标。 |
| 03358 | VLM路径单一解释→image直接/text中介及干预fallback→ablation可行路径不等正常路径。 |
| 03377 | benchmark不适于大模型谱系→weight spectral signature→数据外模型lineage/性能proxy的资格。 |
| 02755 | 低stakes风险厌恶能否外推→多方法OOD高stakes对照含steering损能力→failsafe边界。 |
| 03248 | preference noise偏置→URM/UDPO校正→噪声条件下alignment目标。 |
| 02893 | 单bitwidth不等质量/byte最优→group64精度学习→train-time精度预算与packed执行。 |
| 20507 | 程序一次性reasoning→program cache绑定/小模型辅助draft→cache reuse与speculation接口。 |
| 02959 | long-video outcome-only reward弱→temporal-logic primitives验证retrieval→可验证video evidence reward。 |
| 02964 | 局部电路解释不等全输入weight语义→held-out解释何时ablation有影响→稀疏权重解释资格。 |
| 03158 | specification表面格式可能掩隐式规则→complete-information多格式对照→prompt格式与信息完整度混杂。 |
| 03050 | audio/video信息密度不同→独立重要性与对齐压缩→modality预算对称性。 |
| 03012 | clustering节省被overhead/CTA抵消→local/window/anchor更新+merge→视频稀疏kernel端到端取舍。 |
| 02869 | small-model outcome稀疏→process/outcome权重局部对照含反向组合→RLVR监督粒度。 |
| 02668 | generator/validator差受utterance频率混杂→frequency correction目标→一致性定义。 |
| 03426 | onlineBED推理贵→EIG multi-turn GRPO amortization→询问策略训练/推理分工。 |
| 03089 | sensor prompt长/LLM专训昂贵→light tokenizer接frozenLLM/本地个性化→跨模态适配与资源边界。 |
| 02802 | 显式游戏规则仍可被叙事越权→rhetorical injection受控对照→language adjudication威胁（非领域泛用安全证书）。 |
| 02686 | entropy咨询不改变action→trajectory-aware context→action uncertainty与state信息的区别。 |
| 03057 | localSVD误差累计→loss-sensitive rank allocation+propagation correction→压缩预算/残差。 |
| 09739 | benchmark subset selection依赖分数→embedding facility-location coreset→rank保持的低成本评价选样。 |
| 03461 | unifiedVL模型world能力未知→VLAW统一表示与任务特定对照→unification是否是有效性条件。 |
| 03449 | reasoning慢而control快→executor/sentry/planner分频memory→闭环记忆更新责任。 |
| 03182 | 坐标AR长/语义弱→behavior anchor+residual flow→离散decision与连续trajectory接口。 |
| 02865 | shift时依赖示范finetune→latent world/value重排chunk→部署时state/model误差边界。 |
| 03118 | interactivevideo实时成本→TurboDiffusion/TurboServe→持续生成/控制的可行性，需核机制披露。 |
| 03068 | correctness-filter归因未经控→paired seeds/predicted-label control近同收益→contrastive分支与filter收益分离，负结果不因小幅排除。 |
| 02711 | 3DFM pinhole bias→position/camera小适配→camera几何变化的encoder迁移条件。 |
| 03180 | DiT stereotype跨层传播→hub特定稀疏steering→fairness/fidelity与机制归因。 |
| 02798 | object/camera控制分裂→共享3D noise transport→video生成的输入控制接口。 |
| 02968 | DiT大量activation作用混淆→timestep/AdaLN与生成/理解分责→抑制/增强相反消费目标。 |
| 02840 | 视觉修正不保contact→visuo-tactile纠错rollout筛选/标注→触觉world-model后训练条件。 |
| 02909 | LM目标不保taxonomy→entailment cone+angular dispersion→hierarchical表示目标。 |
| 03372 | history可解码不等被使用→causal interchange/occlusion对照→VLA memory与steerability分离。 |
| 02945 | module rewrite不覆盖多模型→operator pattern search于PT2→执行图变换粒度与compile成本，非因推荐模型就排除。 |
| 03229 | MLLM encoder/pipeline空闲→schedule algebra导出异构transpose→multimodal训练调度单位。 |
| 02969 | perdevice虚拟I/O重复roundtrip→backend fanout/coalescing→多GPU/存储请求边界。 |
| 02748 | verifier报错位置不等失去proof位置→bpfix定位+LLMrepair对照→代码Agent错误反馈的因果信息。 |
| 03148 | activation primitive固定→threshold-gating统一等价/实现→架构原语及硬件映射。 |

## 已执行的日期集合检验与停止

`SUP_ARXIV_POTENTIAL_DATES.json`以57精确DOI的OR查询、page size1000取回57/57，全部client=`arxiv.content`、state=`findable`、唯一Submitted v1时间落上述提交段；与四官方API的published身份字段相核，无漏身份。54个registered在Jul07 UTC03:51～04:15，05438在Jul08，09739在Jul14，20507在Jul24。原始精度保留JSON，不用created。正常最早界Jul06 08BJT（Jul03假期只可能延期），57个最晚界全部在Jul07或以后，整个可能区间均不能限定为Jul06。具名03050的官方ABS/注册/日程已R2独核，其他元数据检验仅证明同类组合失败，不证明其实际日公告或历史v1内容；不能从“最后界晚”反推实际首次公开就在后日。

已尝试官方日清单、原件API、完整题摘语义分流及全部具名潜贡献注册组合，没有剩余可直接复算为同日的字段；官方advanced form的Announcement date选项另说明按原版公告year/month排序，月级入口不能凭一个query参数伪造精确Jul06日slice。**日期/公告层外部保留**：这57身份只支持恢复线索，不计候选/分数/审阅完成、不进Books、不支撑本窗零公告或无遗漏。恢复需要Jul06官方公告清单/逐篇明确公告，或满足当前合同的同BJT日联合界；若取得则只恢复实际落窗者的exact-v1/实质revision审阅，不追其他日、不为缺口扩大到所有可能早稿渠道。

## R4指出的有界标题补检与02879改判

R4准确指出title术语查询仍会漏新命名机制。于是仅在已保存的**官方API同提交段NAV首100项**中，按ROADMAP上述四主题浏览相关标题作命名查漏（未把378身份逐项题摘/关闭，也未重扫整月）。选出四query未覆盖的29个确切身份，完整题摘已读，原件在`SUP_ARXIV_TRANCHE.xml`。导航中明确的临床检测、气象/分子/材料应用、传统WiFi姿态、一般联邦预测/一般轨迹控制和非模型领域条目只作范围外标题定位；不是逐项queue，不对其余月份/分类授覆盖。

补检初将四项排除，后续独核指出03210的受控训练/模态边界不能因缺任务收益排除，已撤回该项（理由保留：原先只把intrinsic-dimension/形状读数视为命名“信息”，忽略了4condition、volume-matched及fixed-N控制）。现仅三项明确无本项目具体增量：03025 HCRA仅stochastic-game+human-calibrated RL/linguistic reflection总括，没有新增可核验执行机制；02680 K9Bench增加犬视频任务/QA与领域表现，不披新机制或足以修正一般模型判断的受控证据；02956 MORE扩149语言/结构覆盖与标注pipeline，题摘只证新增基准覆盖，未分析改变设计的混杂或盲区成因。其余26作为潜贡献、仍未确认Jul06：

| ID（2607） | 原约束→具体潜增量→待核设计选择 |
| --- | --- |
| 03210 | 离散endpoint监督是否忽略过渡结构→volume-matched/fixed-N条件下structured interpolation改变phonetic/semantic表示维数、但visual/crossmodal无同效→训练样本轨迹结构与模态依赖；这是潜在表示学习边界，不因局部/负结果或缺下游分数排除，尚未证实因果解释。 |
| 19393 | OOD detector低AUROC→fit-set泄漏识别/排除对照及撤回旧循环相关→decodable不等detectable的评价资格；保纠错信号不关闭。 |
| 03346 | valuation需重训/泄露数据→model-merging近似marginal utility+secure aggregation→多任务数据估值的预算/隐私界。 |
| 03166 | 模板共享token稀释监督→KG slot-aligned contrastive与SPA→preference信号粒度；混合生医/化学实验不使通用slot机制自动出范围。 |
| 02845 | 多view冗余/遮挡导致attention drift→task-guided内/跨view differential放大→感知选择机制是否改进而非只有电路类比。 |
| 03213 | wearable算力低/云传输隐私与等待→近端sensing-compute split真实ESP32路径→端到端visual assistance约束，非认证导航。 |
| 03447 | GraphRAG末端错误难定位→分stage独立指标/校准→检索图生命周期的可诊断性，待核是否超框架包装。 |
| 03502 | filler无显式CoT→logitlens与KV transplant识别内部中间量→行为监控接口边界。 |
| 03011 | localstep/workers增使DiLoCo退化→Iso-C聚合+momentum→通信频率与optimizer状态耦合。 |
| 02781 | 单reward惩罚手调→KL约束dual校准并区分sequence解/token heuristic→inference-time安全约束资格。 |
| 03517 | BBDM heuristic schedule→MoG解析posterior下MSE/Wasserstein目标分歧→生成质量与重建fidelity调度目标。 |
| 03365 | 内容证据可能被publisher视觉cue覆盖→配对masthead干预/SAE局部→VLM credibility prior与可读/因果分离。 |
| 02932 | prompt遮蔽隐私损utility→按类型选redact/abstraction/replacement/noising→user-side隐私/任务保真取舍。 |
| 03126 | global entropy长尾且advantage含义不同→mode-local surrogate/asymmetry→token-level RL credit。 |
| 02819 | cloud-edge传visiontoken→MITM预算操纵→分割推理的激活信任边界，保安全信号。 |
| 02915 | tree sampler估node NFE昂贵→flow-map一次构路径与变step→推理搜索分配（通用图像域机制，未开展分子应用）。 |
| 02963 | densecaption全串行→latent eventplan与eventfactorization→跨事件弱依赖的并行生成成立条件。 |
| 19395 | teacher多轮轨迹只作一次模仿→prefix replay+online continuation/历史token更新→distillation/RL更新状态。 |
| 03328 | continuous→terminalbinary失配→HashRegister/SemanticWorkspace沿backbone refinement→检索表示与量化消费接口。 |
| 03143 | caption漏细节但对比学习强对齐→core/residual与multi-view不确定性→VL表示监督强度。 |
| 02841 | open-loop imitation不保closed-loop→residual waypoint RL+simulator/learner分组→VLA训练/rollout系统约束。 |
| 02770 | 多encoder模型的模态/推理预算→Gemma4含encoder-free12B支路→架构与原始patch/audio输入选择；仅当前v2发现，不冒充v1内容。 |
| 19391 | LoRA全层统一rank→训练中Fisher/归一/阻尼动态rank→adapter预算稳定性。 |
| 02689 | 离线wholevideo检索不等流式记忆→causal trigger+同query答案/定位联合验收→streaming memory评价对象。 |
| 02897 | forget/retain独立图过简→同图private/public纠缠→unlearning collateral damage的评价假设。 |
| 03397 | text-only guidance可能语义崩溃→text/denoiser联合concept-graph对齐→bias mitigation与生成保真目标。 |

**02879 MedCalc-Pro改判：** R4后仅定点读exact-v1 Introduction/Table1、§3.2–3.3（[`SUP_MEDCALC_CORE.html`](https://arxiv.org/html/2607.02879v1)），足以判断准入增量，不展开全实验。Table1与核心任务说明把“指定单tool”对比为fuzzy目标、多tool、dependency；§3.3先识别依赖、sub→parent执行，再做completeness/type/enum/unit检查与原始文本evidence audit，失败回parameter extraction。即使检查项本身成熟，benchmark明确隔离tool selection、parameter extraction、dependency与sub/parent结果，这确实提出评价盲区/错误传播链，不能只因医疗应用或模块组合排除。故恢复为第58个原query潜贡献，不评分，不授安全/临床有效性；没有因此扩医疗正文或AIforScience研究。

`SUP_TITLE_NAV_DATES.json`保存上述29＋02879共30精确DOI，30/30 client arxiv.content/state findable/Submittedv1同提交段。27 registered Jul07、19391/19393/19395 Jul23；最早Jul06→最晚Jul07以后全部跨日，无法落本窗。包括3已关闭者的日期只是共用恢复请求顺带返回，不为不影响处置另开日期待办。02879独立精确记录也保`SUP_MEDCALC_DATACITE.json`。

**当前总分流**：四主题89＋标题补检29＝118独立身份完整题摘，2旧dup、7后发号月、25明确范围/贡献关闭（旧23减02879＋补检3）、84潜贡献日期保留（原57＋02879＋26）。84均未成为Jul06确定候选，不计必要审阅完成/评分/Books；其余未纳本次有限标题范围的NAV不变逐篇待办。这不是声称覆盖所有当日公告。共用日期检验与个别原件已执行到支持域，仍缺官方日公告层，不能用假日条目证明实际deferred cycle。status当前健康页与限定July5/6 holiday搜索未给出可确认具体Jul06mailing的官方notice；保此范围，不继续无限早稿/所有渠道请求。
