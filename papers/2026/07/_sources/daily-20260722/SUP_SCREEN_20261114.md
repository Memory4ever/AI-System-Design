# 2026-07-22 遗漏补查：2026-07-21 BJT

唯一作者 `/root/jul22_supp_author_nov14`；唯一非作者 root。启动原稿见 `baseline-before-supplement-20261114.md`，旧 13 行/小时窗/整个旧 §4 不变。只补当日遗漏，不重新评旧有效研究。

## 实际入口与停止位置

arXiv 四主题使用 `submittedDate:[202607171800 TO 202607201800]` 的提交包络（只是发现，不充当公告日期）：LM 146（start 0、100；末页46）；训练推理117（0、100；末页17）；Agent150（0、100；末页50）；多模态98（0；末页98）。准确查询与每页标题在 `SUP_TOPIC_*_20261114.json`。这些是重叠导航命中，不是本窗贡献数，也不是全部逐项关闭队列；仅语义相关标题线索进入完整AB。

Web工具拒绝API，shell urllib实际200并解析；不能将前者当外部终态。monthly分类历史入口404保留其限制，后续有界标题补检仍待执行。Hunyuan既有platform Stop不重试、换通道或委派绕行。

## 首批准入校准（完整 v1 AB 原件 FIRST、NFIRST）

| ID | 判断与原有约束 → 实际增量 → 拟改变的选择 | 初评 | 日期与后续 |
| --- | --- | --- | --- |
| 2607.16673 SpecLA | P：线性Attention不能沿用KV回滚 → 拓扑验证与紧凑factor恢复已接受递归状态 → 状态型目标speculation的验证/恢复实现 | 2+2+2=6 | Submitted Sat18；registered Jul21 03:01:13Z；核client后联合约束，必要Methods待读 |
| 2607.16831 GDN Blackwell | P：只改kernel body会平台期 → 结构重写/形状特化/评测对齐的可测因果案例 → AI辅助kernel优化的端到端验收 | 2+2+2=6 | registered Jul21 03:05:18Z；核client/官方contest更早正文cue，标准必要待读 |
| 2607.17283 Lossless not Free | P：分布保持不等于硬件加速 → 消费硬件中串行验证/草稿延迟失败对照 → 是否启用speculation及K选择 | 2+2+2=6 | registered Jul21 03:15:49Z；必要待读 |
| 2607.17299 WAR | P：同一rollout优化不适合不同负载 → 低载suffix draft、高载cache/progress/load调度 → 同步Agent RL的自适应优化边界 | 2+2+2=6 | registered Jul21 03:16:10Z；必要待读 |
| 2607.17715 C2KV | P：压缩与nonprefix重用朴素组合掉质量 → position-agnostic sidecar与压缩拼接共训 → 是否能同时降存取与预填充 | 2+2+2=6 | registered Jul21 03:25:12Z；KDD DOI具体早正文cue待核 |
| 2607.17986 Self-State | P：合法syscall不等于agent状态可信 → workload-conditioned OS可区分性与残余不可区分攻击面 → defense in depth采用边界 | 3+2+2=7 | registered Jul21 03:31:00Z；v2 Sep17有具体后版本，先核当前纠错信号、不全版本diff |
| 2607.17780 ETAS | P：权限/audit靠库约定 → effect row+requested trace+residual obligations区分request/commit → 静态检查与运行时授权的分工 | 2+2+2=6 | R3独核：重要新机制而非已明确改变具体设计结论；registered Jul21 03:26:36Z，必要证明/实现scope待读 |
| 2607.17419 KATA | P：线性state容量与干扰约束 → symmetric-cone feature/PSD容量与Welch floor → state维度/fluency/recall取舍 | 2+2+2=6 | R3独核同上；registered Jul21 03:18:45Z，必要假设与对照待读 |
| 2607.17786 VLA Robustness | P：推理深度/monitor不必增加鲁棒 → 三架构跨stage perturbation与matched-FPR adaptive反证 → reasoning safety signal采用门槛 | 2+2+2=6 | registered Jul21 03:26:44Z；安全/反证受影响域局部加深 |
| 2607.17558 FA-SD negative | P：更强selfteacher不必可学 → 输入无关模板collapse、模型/提示不一致与EMA代价 → 检索agent自蒸馏监督诊断 | 2+2+2=6 | registered Jul21 03:21:47Z；必要待读 |
| 2607.17173 KyrgyzLLM | P：翻译benchmark默认跨语种可比 → 原生/翻译任务上rank转移差异与plausibility shift → 多语言评价口径 | 1+1+2=4（低分关闭） | 完整AB支持有限评价反证；日期已核Jul21；不继续Methods，不因小语种自动排除 |
| 2607.17564 ZifaMem | P：复杂情绪状态模块默认有益 → 预注册memory对照等效、额外状态机无增益 → memory模块成本与评价设计 | 2+2+2=6 | 完整AB有equivalence/negative；日期/必要待核，不因应用外观排除 |
| 2607.18002 ExpertPlex | DUP：07-21既有候选完整行已有效审阅 | 不重评 | 仅精确查07-21对应行与来源ID，不读其Methods |
| 2607.18141 CXL Memory Rack | DUP：07-21既有候选完整行已有效审阅；当前v1 abs标题/摘要出现HyMCache，与NAV/DOI标题不同，旧采用不由此重写 | 不重评 | 保留身份差异cue交root，必要精确历史HTML而非沿用当前摘要 |
| 2607.16669 OpenLanguageModel | N：可读模块组合、preset与教育路径及4GPU验证，未提出改变pretrain/并行机制的新约束；包集成本身不够 | 不评分 | 已读完整AB，无withdrawal；日期不改变排除 |
| 2607.16603 NOWJ@COLIEE | N：现有检索/重排/entailment/难度routing组合用于法律比赛，无可迁移增量或失效边界 | 不评分 | 完整AB；不为排除另追日期 |
| 2607.17441 FFT Deepfake | N：Xception+FFT+cross attention图像真假分类器与领域指标，非生成基础模型或主线系统机制 | 不评分 | 完整AB；日期不影响范围排除 |
| 2607.17038 Reward Workflow | 尚未定：AB声称POMDP+self-correction组合与任务收益，需窄读核心机制判断是否只是重命名；不是因缺实验细节排除 | 未评分 | 普通定点贡献消歧，不冒充外部缺口 |

完整AB中未发现撤回公告。`notice_cues`的self-correction字面命中属于正文，不是官方纠错信号。DataCite字段保留原意，不把registered称为发布时间；初取client字段位置不对为null，关系client待补核后才成立。

## 第二批具体分流：MODEL_A / AGENT_A / MM_A

以下已读36完整题摘；P只是贡献准入，日期与必要未完成者不先列为确定本窗。经root对Reach的独核纠偏，单组件/跨层/多模型不当作跨系统边界；各行分数按拟验证命题，低分仍保准入判断和身份后关闭，不抬分、不扩大Methods。

| ID | 处置；原约束→增量→要重考的判断 |
| --- | --- |
| 16427 | P5=2+1+2；router浅/孤立表示→跨层语义+局部交互融合→expert一致性是否应改善路由上下文而非只改负载项 |
| 16431 | P5=2+1+2；hardest单pair丢信号→平滑multi-pair聚合与误差/梯度边界→小模型噪声RAG preference采样与objective |
| 16442 | P6；单模态unlearn默认跨模态→不对称且typographic可恢复/按影响块缓解→遗忘安全验收范围；安全域局部加深 |
| 16693 | P5=2+1+2；等价表述失败可能不同电路→跨format共享neuron与activation patch恢复→机制解释应分电路identity和状态 |
| 16721 | P6；专家剪枝默认同一重要性和PPL可用→跨family策略翻转/等内存量化交点/修复回合反证→按任务和真实预算选压缩 |
| 16741 | P5=2+1+2；truth方向可迁移默认普遍同维→knowledge-conditioned dimensionality与FFN作用→probe结论的人口/架构归因；精确v1待核后版本差别 |
| 16799 | P5=2+1+2；correctness probe迁移默认客观真值→OC/SJ冲突与方向控制→不能由可迁移性赋予正确性语义 |
| 16821 | P5=2+1+2；小单步可线性默认多update可组合→pairwise/order fragility与Lie bracket尺度→task arithmetic/steering组合半径 |
| 16850 | P5=2+1+2；全局entropy忽略prompt异质→group-entropy不对称advantage shaping→GRPO异质探索控制 |
| 16872 | P6；dLLM SFT mask offpolicy/RL sparse→沿自身denoising trace教师reverseKL→蒸馏训练状态与to-accuracy成本 |
| 17019 | P6；hidden geometry改善默认KV量化收益→直接KV正规化、coarse scale有效而KIVI近等→训练干预与量化粒度共设计 |
| 17043 | P6；synthetic collapse被当均匀退步→能力极化与failure-guided/boundary curation→按弱能力采数不只汇总分 |
| 16421 | N；一般RL reactive/decision-time motion/nav switching，无foundation model、world-model dynamics或主线模型机制；不以compute allocation类比回流 |
| 16448 | P5=2+1+2；SAE/oracle提升默认来自参数学习→activation/context检索+probe工具在多任务对照更强→解释方法须控制可取数据 |
| 16451 | P4已关闭=1+1+2；reasoning可读默认推导答案→单probe行为precommit与oracle wording positive-control→小样本只支持诊断协议边界，不升普遍circuit结论 |
| 18316 | P6；entity lock默认阻漂移→drift/初错传播分离、lock放大注错与reverify对照→持久化不等校验；registered可能延期，日期普通待核 |
| 16591 | P6；worldmodel uncertainty默认risk→同planner的等效预测误差/风险代理反相关与worldfeedback对照→world-model风险控制不以内部误差代理替代边界；控制不是LLM普遍论 |
| 16617 | P6；script生成与平台artifact脱节→typed增量DAG/live registry和state grounding→NL2pipeline完成验收与可编辑性 |
| 16632 | P5=1+2+2；pass@k掩hardware跨stage closure→同设计hiddenobjective/工具费/anytime recovery协议→agent长程能力评价不只代码局部通过 |
| 16716 | P6；memory只测fact update→下游invalidations/独立支持/时间反事实→memory评价须测变更后的依赖传播 |
| 16727 | P6；错误CoT会snowball→symbolic视觉anchors+约束传播+backtrack→可校验中间状态与overhead取舍 |
| 16745 | P6；skills协作默认共享policy/code→私有search只共享可实例化principles+team验证→异构agent知识迁移边界 |
| 16848 | P6；memory排行榜默认架构差→固定retrieval预算后lead消失/稀疏hybrid及judge分辨率→比较需控制rawtext/预算/模态；AI论文corpus评价非Science应用 |
| 16851 | P6；强teacher notes默认弱student可执行→failure-triggered环境验证+student-aware颗粒度→不改权重的外部经验蒸馏 |
| 16409 | P6；统一生成难满足多对象空间约束→layout共享think-plan-paint与RL alignment→统一表示与plan-render fidelity |
| 16401 | P5=2+1+2；视频plausibility默认物理world能力→感知/建模/推导分段+law指标→worldmodel评价需拆失败stage，不是Science应用 |
| 16506 | P6；subtask成功默认可串联→terminal handoff foresight奖励及不变局部成功/变全任务→长程VLA奖励须选成功终态 |
| 16540 | P4已关闭=1+1+2；50余encoder controlled chroma弱一致属于局部表征测量，项目未承诺其必涌现人类color阈值；无跨系统边界增量，不升Design保分；身份/日期待核后关闭 |
| 16560 | P5=2+1+2；模态latent缺共同可解释实体→统一atomic proposition codebook→多模态shared表示/组合检索分支 |
| 16602 | P6；ID action-video reconstruction作policy evaluator会OOD乐观→PAV rewards+无pairedvideo的OODaction探索→worldmodel后训练评价用途 |
| 16636 | P6；VLA/world/planner组合缺execution abstraction→session/state文件+termination-vsemantic verdict→具身runtime接受与可追溯交接；不由OS命名抬分 |
| 16726 | N；medical VLM unseen modality评测，entropy routing+expertBayesian statistics适配用于该临床shift；未给主线foundation机制或非领域的可迁移边界，不能以MoE术语突破暂缓/领域应用边界 |
| 16806 | P6；慢VLM推理使动态观测过时→token hidden stream经slots持续条件fast planner→具身推理/控制多频同步与staleness评价 |
| 16841 | P6；只纠languageprior遗漏逐步视觉退化→sink再分配/KVsaliency对齐/受限contrastive解码→感知历史维护与推理cost |
| 16956 | P6；VLM端到端动作黑盒/延迟→语义costmap+上游track验证/高频safety检查→语义规划与快速安全边界分责 |
| 17052 | P5=2+1+2；单block importance可加与capability标签可迁移→等预算组合搜索及sealedOCR反退→VLM剪层按组合与跨域验收 |

后续只需对N分层抽核与P全部核日期/必要；root已先读这36原AB，不重复抄全文。

评分纠偏：16451的precommit/oracle措辞控制是单个解释读数协议，1+1+2=4关闭；17173翻译benchmark局部可比性同为1+1+2=4关闭，日期已Jul21核实；16540表征测量同4，日期普通核后关闭。以上不因小语种、小样本或负结果排贡献，而是不把单组件影响冒充跨系统Reach。16427/16431/16693/16741/16799/16821/16850/16448/16401/16560/17052为2+1+2=5，标准必要不变；其余跨实际边界的行6分不等于已证有效。后续候选逐项评分，不沿用默认6分。

第二批日期已逐字段实际核：34条DOI均client=arxiv.content/state=findable；18316 registered Jul22 01:50:19Z，Submitted Jul17 20UTC，联合包络跨Jul21–22，不能列确定Jul21候选；先定点查直接公告/早正文，普通日期待办。其他33项registered Jul21 02:55–03:10Z配合各自Fri17 cutoff之后提交，公告包络全在Jul21BJT；低分16451/16540日期亦闭合。TITLE上的16741 current-abs/v1与DOI历史title异同不拿metadata证明历史内容，必要读精确v1HTML。

## 第三批49完整题摘的具体分流

来自MODEL_B12、MODEL_C13、AGENT_B12、MM_B12；全部已读完整AB。各分值显式列出，P不代表日期或Methods完成。抽象比喻/综述不自动准入。

| ID | 准入与拟验证的具体增量 | 评分 |
| --- | --- | --- |
| 17060 | P：不同posterior可同mean预测→PMC从nexttoken采样回latent任务信念→解释需识别而非只比预测 | 2+1+2=5 |
| 17117 | P：SAE独立token→每feature learned timescale/persistentstate→监控时需保跨token信号 | 2+1+2=5 |
| 17152 | P：ASR排名不等训练价值→黑盒subsetutility的AttackSHAP/选择→redteam数据按防守训练增益预算；安全域局部必要 | 2+2+2=6 |
| 17154 | P：远程expert必须调用→similaritygroup+质量/trajectory-aware local替代→edge通信与近似质量权衡 | 2+2+2=6 |
| 17219 | P：nexttoken survey分布被近确定性饱和→QQ机制类条件及saturation审计→不能由healthgate过推分布contextuality | 2+1+2=5 |
| 17247 | P：无条件OPD模仿异teacher无效→reverseIS/负样reset/序列几何归一→teacher监督如何进入RL目标 | 2+1+2=5 |
| 17409 | P：自适应eval默认比uniform省→confidence-sequence/预测误差与queryspikiness及反例→主动抽题的覆盖成本 | 2+1+2=5 |
| 17427 | P：refusal删除默认只影响拒绝→无拒绝任务的跨family disposition副作用/模板污染对照→改权重后的agent行为验收 | 2+2+2=6 |
| 17447 | P：word概率/口述confidence不等latentstate后验→可检验semanticmap与calibration条件→声明meaning概率的可识别资格 | 2+1+2=5 |
| 17568 | P：独立unit评分忽略共删曲率→Fisher offdiagonal/单ablation Gram近似→attention+FFN共同预算pruning | 2+1+2=5 |
| 17572 | P：DiT每step backprop昂贵→endpoint Jacobian插值/按线性检验路由→diffusion RL backward与近似误差成本 | 2+2+2=6 |
| 17620 | P：单LoRAfactor Muon不稳→product-aware谱方向/curvature/magnitude→LoRA优化按乘积几何与每step成本 | 2+1+2=5 |
| 17624 | P：单架构universality默认局部最优→learned nonlinearities与跨任务transfer代价→architecture专用性；ICLR2026明确早正文cue先核，不先当Jul21 | 2+1+2=5 |
| 17689 | P低分关闭：language字符cue减少homograph共享，是单tokenizer局部替代与不稳定MT收益，未跨系统边界；核日期身份后不送Methods | 1+1+2=4 |
| 17696 | P：causal/residual被当必然Ushape→无条件flow估计与有条件boundaryshape充分条件分开→lostmiddle理论的假设域 | 2+1+2=5 |
| 17710 | P：Turing能力不等可学planning→常量SCW外部窗口+iterative计算/符号算术分责→可迁移状态接口与错误归因 | 2+2+2=6 |
| 17770 | P：SAE单义度metric依赖外encoder几何→activation-set coherence标签无关TMS→anisotropy下解释质量/删除有效性代理 | 2+1+2=5 |
| 17843 | P：block固定depth角色→cyclicfolding/多worker局部stack→深度角色与分布式驻留的条件性替代 | 2+2+2=6 |
| 17944 | P：forgetting只能replay/EWC修补→local/sparse非backprop对照及accuracy/null代价→learningrule取舍；不由结果认证backprop是唯一结构因果 | 2+1+2=5 |
| 18026 | P：异维checkpoint必须蒸馏/对齐→deterministic扩/截+小ratio averaging及collapse→合并baseline与安全比例边界 | 2+1+2=5 |
| 18027 | P低分关闭：head-specific L1+低维投影是单attention score局部变化，小WikiText2证据；核身份日期不抬Reach或继续全文 | 1+1+2=4 |
| 18082 | P：rubric标量advantage压掉已满足criteria→UC/SC区分与localizedteacher/反事实token信号→通用RL学习机制；不是以医学/Science任务应用回流 | 2+1+2=5 |
| 18130 | P：mHC pretrain设计默认可搬PEFT→identity residualmix常胜/LoRA同预算组合→残差routing的训练阶段边界 | 2+1+2=5 |
| 18163 | P：clip有尖点→OR smooth one-sided saturation与PPO/GRPO收益分化→不能以residual归零当preference提升 | 2+1+2=5 |
| 18199 | P：whole-seq PPL忽略task目标/预算→taskaware区段及budget筛选→采数排序应对齐训练目标 | 1+2+2=5 |
| 16900 | P：API轨迹需可执行backend→LLM stateful模拟/teacher生成/judge筛→无环境造数与真实statechanging任务泛化 | 2+2+2=6 |
| 16961 | P：工具成功率混discovery/use→curiosity/recognition/efficiency分解与inverse scaling→tool发现能力的评价假设 | 2+1+2=5 |
| 16973 | P：codebook训练与postfilter各泄漏/损召回→corpus-free quantizer+kernel allowlist→tenant隔离/检索质量/容量费用；syntheticprivacy不作生产保证 | 2+2+2=6 |
| 16999 | P：CAP混skill/luck→counterfactual Shapley reward重分与policy-preserve条件→基础policy-gradient信用归因而非仅一般planning应用 | 2+1+2=5 |
| 17044 | P：verification loop总增益默认归verification→specialists/scaffold/loop分解与swap对照→agent可靠性归因及实际小救回份额 | 2+2+2=6 |
| 17047 | P：solver-hard默认model-hard→近同density的hardness对照/错向关系→LLM reasoning难度与预算代理资格 | 2+1+2=5 |
| 17050 | P：E2E混GUI perception/planning/recovery→三类state-transition probe自动标注→单组件诊断补E2E而非替代成功率 | 2+1+2=5 |
| 17082 | P：exactmatch误伤validplan/success掩luck→依赖图OT pseudo-metric与重排不变→trajectory评价受graph恢复准确性限制 | 2+1+2=5 |
| 17136 | P：单run CUA repair提升不稳→crossdata/seed/重复运行方差分解与done-v-openended修复→训练证据如何转为task成功，不以单run升结论 | 2+2+2=6 |
| 17149 | N：Perspective将computational/modulation两层重命名并倡source attribution，无新执行/可核验诊断机制或改变设计的证据；泛化分类不足以准入 | 不评分 |
| 17181 | DUP：root指出并本人实际核07-21旧12完整候选行，原日期Jul21T08、既有有效审阅；不再新增/评分/Methods，保当前AB仅作身份发现 | 不重评 |
| 17205 | P：数据质量默认单调/数量可忽略→固定LoRA的scale依赖与retry主维度→trajectory curation的边界；CE/firstaction只是局部proxy；具名Springer DOI先核日期 | 2+1+2=5 |
| 17140 | P：unified架构不等texttarget/generatedimage语义一致→sharedtarget channel+SFT再RL→理解与生成训练交接 | 2+2+2=6 |
| 17257 | P：多模态同步fusion阻高频→relative action rebasing+async denoising guidance→slowvision/fastforce延迟一致性 | 2+2+2=6 |
| 17323 | N：AB后窄core§II Methods/C5/D/E/F实际消歧；cuRobo MPPI、potential-field、SAM2追踪/重获与手势授权/现成Spot grasp的成熟组合，未给新可迁移条件；移除组件产生自然失败不构成新增设计边界。root实际5节校准通过；不采用文中guarantees作新证明，日期不影响N | 不评分 |
| 17423 | P：interval reward依赖cardinality匹配→merged-support Wasserstein+dense feedback→多span视频定位训练目标 | 2+1+2=5 |
| 17454 | P：BoN worldaction rollouts都花费→futuregeometry质量代理与actionfuturegate/false-low反例→选择性testcompute；CVPR EAI明确extension早稿先查 | 2+2+2=6 |
| 17521 | P：visionaction缺futuregeometry→ego3D/futurelatent与trajectory迭代→worldstate与planning的安全/progress取舍 | 2+2+2=6 |
| 17523 | P：plausiblevideo当causalreasoning→perception/prediction双judge与audio-visual反例→worldsimulator能力采用边界 | 2+2+2=6 |
| 17559 | P：窄core§2/3/8发现单向descriptor-anchor bridge无需scent-image pairs的表示成立条件，不是因嗅觉新任务准入；只审anchor训练定义/关键对照/限制，不借robot/cloud/federated跨度。Edge int8与FP32→FP16/footprint不混，heatmap非校准概率；root有限贡献校准通过 | 2+1+2=5 |

## 第四批完整题摘（AGENT_C/D、SYSTEM_B、MM_C；49项）

作者均已实际读完整AB；下表作者分流不冒充root独核，已收到的校准逐项注明。P仍先核本窗日期/早正文，再作必要证据，未审不是外阻。

| ID | 具体贡献判断 | 分数 |
| --- | --- | --- |
| 17225 | N：AJR/ADP要求分类与两例illustration，未给新执行机制/可靠性条件；root分层N通过 | — |
| 17240 | P：承诺不天然减少成本/错误→source-v-validation与stage accounting实际LLM反侧→只让已验不变量约束后续；QCQP是载体非Science引入；root准入通过 | 2+1+2=5 |
| 17243 | P：sum-KL混入长度奖励→guidedprompt consistency与stagedlength守卫→奖励密度须隔离短答偏置 | 2+1+2=5 |
| 17266 | N：UKG置信度启发式子图+成熟debate组合未增可迁移机制/条件，不因摘要缺实验细节而排；root具体N通过 | — |
| 17269 | P：LLM隐式知识不提供atomicdelta→条件化显式Eval可组合反事实→DB与模型职责；KV/hotupdate/Agent仍future，root准入通过 | 2+1+2=5 |
| 17288 | N：为领域GNN生成temporalgraph的pipeline，未建立foundation模型数据/系统机制；root通过 | — |
| 17291 | P：ordinary伪记录给捷径→双间接真实证据仍被忽略→检索/引用之外的reconciliation验收 | 2+2+2=6 |
| 17347 | N：genericembedding微调在新agent/skillcatalog有效，未改变具体项目判断；撤回初拟4分，不能以低分保无贡献候选；root指出后纠正 | — |
| 17352 | P：agent/benchmark共演化可漂分→trusted Lean snapshot+masterythrottle+anchor重校→mutableworkflow的选择证据资格 | 2+2+2=6 |
| 17384 | P：raw correctnesscorrelation不预测ensemble收益→rescue/damage分解与accuracy-adjusted冻结迁移→组合前诊断 | 2+1+2=5 |
| 17432 | N：通用adaptive toy控制时序，无foundation模型关系，不借Agent类比准入；root通过 | — |
| 17531 | P：多agent拓扑不天然提质→fixedpool recoverablemass/fidelity/harm→选择器与生成器资格分别验收 | 2+2+2=6 |
| 17545 | P：retention/consolidation无普遍赢家→coverage与signedreplacement utility及预算crossover→按信息损害选择memory操作 | 2+2+2=6 |
| 17575 | P：单一unsafe解释会偏判→双hypothesis与componentweightedSFT→guardrail训练/解释条件；安全域必要加深 | 2+1+2=5 |
| 17598 | P：progressivedisclosure增益随harness/corpusscale变化→single/manybooks与深routing反侧→层级深度按导航盲区验收 | 2+2+2=6 |
| 17621 | P：textreflection不能看memory实际利用→retrievalhead注意力segment矩阵+reexecution→更新信号与真实任务收益分开 | 2+1+2=5 |
| 17641 | P：多轮verify接受增不等真valid→四噪声项/stoppingsign与弱判别fallback→停止也需可识别margin | 2+2+2=6 |
| 17657 | P：camera-centric shortcut→orientationtoken/Fourier显式方位+curriculum→非相机视角表示的受限替代 | 2+1+2=5 |
| 17674 | P：latentstrategy posteriorcollapse→fractionalgain/surprisal objective→保响应分布时迫latent承载策略 | 2+1+2=5 |
| 17701 | P：proactive只测回复不测撤销→timing/cancel/multistep事件协议→过度行动与状态更新分别验收 | 2+2+2=6 |
| 17751 | P：decomposition会伤toolretrieval→counterfactual reward与scorecliff TopK→拆分与候选长尾共同控制，不先认纯因果 | 2+1+2=5 |
| 17879 | P：每query独立reflection样本浪费→searchexperience重放学习reranker→retrieval适应样本效率条件 | 2+1+2=5 |
| 17883 | 拟N待安全core校准：六成熟RAG/约束/verification/abstain/trace/oversight组合+claims应用未给独特条件；ZeroHallucination强标签不当已证保证，也不自动贡献 | — |
| 17884 | P：dMLLM当前confidence不识别后续不稳→二阶动态预测+visualattention veto→token解码次序改变 | 2+1+2=5 |
| 16488 | P：异构NPU非单一deviceprofile→vPod/roofline联合纵横扩→SLO/成本分配；必要层纠正初摘简记：含真实160TPU原型，最大规模/能源主结果另为模拟，二者不混 | 2+2+2=6 |
| 16621 | P：memory被动context→gain/valuebackfill治理callableskills→skill转化的证据/适用性条件 | 2+1+2=5 |
| 17143 | P：intermodelsharing与intramodelcut硬约束耦合→feasibledecoder/preactpruning→部署搜索不得只看奖励 | 2+2+2=6 |
| 17175 | P：单一placement忽略query与quantquality→联合modelsize/quant/device QoS预测→route配置资格 | 2+2+2=6 |
| 17250 | 未定：open-schema文学roleplay可能仅场景与模块组合，窄core确认持久state/update有无新可迁移条件，不先P | — |
| 17415 | P：operatorlocal最优被切换费抵消→prevbackend进入shape dispatch→跨backend净费；trace replay不是已改runtime | 2+2+2=6 |
| 17733 | P：MXINT均匀mantissa忽略columnsensitivity→layer/column混bit→量化组件质量成本；不因format自动Reach2 | 2+1+2=5 |
| 17979 | P：kernelproposal与验收混合→harness/profilecontroller分责与官方aligned计时→AA/FullAgent/参考身份；contest早公开cue须定点 | 2+2+2=6 |
| 18069 | P：fullshutdown太粗→硬件knobs细粒度资源节流→performance控制代价；安全宣称受影响域加深，不将慢=安全 | 2+2+2=6 |
| 18081 | P：全部weights驻留/计算→offline neuronloading与runtime selectivecompute→内存和执行费分别付 | 2+2+2=6 |
| 18152 | P：listwise denseattention费用→终层global/LBNL约束+hybrid/selfdistill→单reranker质量/延迟取舍 | 2+1+2=5 |
| 18213 | P：外置pruner重复读tooloutput→agent内hiddenhead+lengthawareline剪→上下文节省与模型head成本共验 | 2+2+2=6 |
| 17612 | P：rare visualtokens与parallel空间伪影→raritysampling/邻域confidence ranking→discretediff解码；限SR实例 | 2+1+2=5 |
| 17675 | P：多shot无显式边界→planningtoken/fractional temporalRoPE→frame级transition控制 | 2+1+2=5 |
| 17820 | P：fewshot balance假设→Dirichlet类分布下退幅+prototype regularizer→更多标注不天然更好 | 2+1+2=5 |
| 17970 | N：机械臂高扭矩/装配成本数据台，既有闭链结构；未给foundation训练机制/新数据质量边界 | — |
| 17977 | P：模型grounding脱离接触/action格式→contactpoint/3D及cross-embodimentmask→表示到机器人动作接口 | 2+2+2=6 |
| 18016 | P：actioncondition与successcheck对象state分离→同persistent3D record支持两者→闭环状态一致；external Being0非matched | 2+2+2=6 |
| 18042 | P：futureimage仅privileged诊断→futurequery训练latent目标、部署移除→训练only信号与policy表示 | 2+1+2=5 |
| 18060 | P：异policyhandoff分布不匹配→capabilityevidence与MemoryBridge入分布迁移→不能仅技能名调度 | 2+2+2=6 |
| 18078 | N：foundationfeature+pose/Gaussian用于驾驶occupancy指标，没有通用foundation机制增量 | — |
| 18217 | P：MLLMfeature直接拼损control→selfattention全局guidance/reference embedding→MLLM/VAE条件对齐取舍 | 2+1+2=5 |
| 18231 | P：视觉memory漏小接触事件→forcehistory VAE tokens接action→非Markov接触控制与memory成本 | 2+2+2=6 |
| 18236 | P：pooledtoken丢空间、大VLM太重→denseViT patch/blockcausalmask→轻量robotpolicy表示 | 2+1+2=5 |
| 18237 | P：scalar视觉相似度抹aspect→textcondition人类triplet metric→生成评价需声明比较维度 | 2+1+2=5 |

发现停止范围已报root：四theme查询LM146/TRAININFER117/AGENT150/MM98各到最后页；registered-title NAV281在200+81后EOF，非完整AB/候选分母。余138非API题名不变逐项队列，仅此前明确定义47个relatedcue（NAV_FINAL_A/B/C/D）最后一批AB；读完即冻结本次发现，不从月/类或全DOI再扩。正确2026-07月列表只核已具名cohort的官方标题/去重，不再造新池。

机构有限恢复新事实：DeepMind RSS100从Nov12到Dec11已跨过目标日，Jul21 15:16:30Z三模型联合发布另读；Cyber专文RSSJul17与页面Jul21冲突，只作早公开/日期cue，不记本窗首次。Qwen native v2 API恢复40篇索引EOF（原500仅失败记录），target Image3索引Jul21 14:00+08与内嵌正文metadata/可见日Jul16冲突；完整核心仅功能/样例，未披露新机制/受控评价，N，不为不影响处置的日期另请求。Anthropic Teacher Jul21修订为district/state决定数据用途，非将Aug28例子回填，待安全/修订排除独核。

## 最后47具名NAV cue已读，发现冻结

四份NAV_FINAL_A/B/C/D完整题摘已实际读，root亦分段全部AB校准。此集合完结即停止本次发现，不把281宽NAV其余身份转成新工作量。P表示潜贡献；前20过早Submitted使公告联合包络跨日，未经单独恢复不得当确定Jul21候选。N不为不影响处置的日期增加请求。

| ID | 作者具体分流/校准 | 分数 |
| --- | --- | --- |
| 16197 | P：风险belief与categoricaldecision分开测，稳定姿态不等真实风险校准 | 2+1+2=5 |
| 16199 | P：planner injection级联与同backbonecritic盲点；heterogeneity必需为过强安全句待证 | 2+2+2=6 |
| 16200 | P：transport记录+isolatedreplay/requestkey/noisediff可重放条件，非live API latency加速 | 2+2+2=6 |
| 16201 | N：prompt生成typedontology/nodecoverage，成熟pipeline无新模型或系统条件；root通过 | — |
| 16204 | P：MDLM双向anchor约束环境transition与RLutility，current v2不倒灌v1 | 2+2+2=6 |
| 16206 | P：verifieduniquetrajectory覆盖奖励对modecollapse，novelty不等正确 | 2+1+2=5 |
| 16207 | P：any-order mask选择+jointquery membership gap攻击，target/reference费与低FPR必要 | 2+2+2=6 |
| 16208 | P：固定graph后替换image-node MaxSim验证inclusion，非发明MaxSim或全GraphRAG必优 | 2+1+2=5 |
| 16213 | P：valuegate merge/drop与prefill→decode logit补偿，attentionmass/缓存费用共验 | 2+2+2=6 |
| 16232 | P：可编辑自然语言preferencebasis，选择归因与人类修订可检验，不泛LLMalignment | 2+1+2=5 |
| 16237 | P：recursive共享块quant误差→blockscale granularity恢复，非低bit天然失败 | 2+2+2=6 |
| 16257 | P：hindsight intent空间/Wasserstein低variance梯度，条件与映射费必要 | 2+1+2=5 |
| 16266 | N：传统action-language/functionalverification，没有foundation/model-driven新关系；root通过，停止窄core | — |
| 16303 | P：evidence-degradedteacher差分重权token蒸馏，限该通用机制不引入临床应用 | 2+1+2=5 |
| 16305 | P：连续多模态embedding两级lookup/稀疏layerinjection与外置表取舍 | 2+2+2=6 |
| 16314 | P：depthprior/SIGReg+trainingonly overparam对JEPA latent transfer的限制 | 2+1+2=5 |
| 16316 | N：成熟CKAprune/层distill的局部压缩移植，未建立hole-covering改变具体对齐判断；撤回拟4分，不靠低分留无贡献候选 | — |
| 16322 | P：motiondifference/semanticgate减staticshortcut，BRG仅conditiononcorr proxy | 2+1+2=5 |
| 16326 | P：preLLM textguided证据与contextdiversity剪visualtokens，非inLLMattention免费 | 2+1+2=5 |
| 16352 | 先拟N后按root仅准入点复查：Approver execute/clarify、sim hiddenuser、success−λturn reward与SFT/DPO/同interface基线/ablation已实际读；仍拟N，成熟澄清训练接线在3D新任务，未给新可迁移选择条件；等root窄CORE校准，不因3D或四roles排除 | — |
| 16372 | P：serializedproof迁移AST/操作附subgoalstate，省relocation不是逻辑truth新保证 | 2+2+2=6 |
| 16523 | N：经典constraintpropagator ML选择，无foundation训练/推理关系；root通过 | — |
| 16604 | P：固定pipeline四路ablation区分graph/vision与captionanswerable/pixelonly，效用与image token费反侧 | 2+2+2=6 |
| 16637 | P：source topologydrift派生可复用freezingprofile，trainable参数少不自动净费低 | 2+1+2=5 |
| 16648 | P：localtokenpair代数watermark免同步，可靠恢复仍限channel/密钥模型 | 2+1+2=5 |
| 16708 | P：elementtrace/changeimpact+CSP repair，syntactic可执行不等semantic正确 | 2+2+2=6 |
| 16789 | P：shared/modalityspecific lowrank投影解耦表示，非单新domain指标 | 2+1+2=5 |
| 16870 | P：exposed speechcodebook voiceprintinversion，speakerdisjoint/attackerencoder条件 | 2+2+2=6 |
| 16955 | P：coverage-adaptive pertoken KLsurrogate与reward/entropy稳定，非sequenceKL估计；corrected512token协议信号有限核 | 2+1+2=5 |
| 17147 | P：typedslots/sessiongraph边界隐藏localtranscript，恢复仅trustedruntime；plant数据不等零泄漏证明 | 2+2+2=6 |
| 17188 | P：latent速度/弯曲与entropy phase诊断/截断，非认知能量普遍定律 | 2+1+2=5 |
| 17213 | P：causalstatefulstream explicitrunclock定义异步输入消费/replay，正确性限runtime模型 | 2+2+2=6 |
| 17326 | N：经典RL transfer重述sample-v-wallclock/domainrandomization通则，无foundation新机制/边界；root通过 | — |
| 17452 | N：人类dyad传统声学/交互feature可靠性，无foundation表示/系统贡献，不借future affect回流；root通过 | — |
| 17522 | P：Gaussian相关field单步confidence选择碰撞阈值，直接对应maskedparallel的受限理论非真实dLLM保证 | 2+1+2=5 |
| 17652 | P：selfcorrecting dLLM stalecontext wavefront/顺序commit+heteropacking，草稿就绪不等final | 2+2+2=6 |
| 17673 | P：trimodal encoderJacobian conditioning改善objectiveexpressivity，非单一loss排名 | 2+1+2=5 |
| 17712 | P：crossmodalnegation表示条件与visual依赖language；政治视频自动标签不泛所有VLM | 2+1+2=5 |
| 17722 | N：kernelRCA领域artifactagent/证据图成熟组合，无新agent执行或可靠性条件；root通过 | — |
| 17822 | P：MRSNorm channelphasor/共享affine直接normalization增量；强unconditional数学句只核局部定义/反例 | 2+1+2=5 |
| 17823 | P：max@k历史dependent目标需stateaugmentation、样本复杂度不同，非单纯expectedreturn | 2+2+2=6 |
| 17937 | P：codeaudit长context白盒失败分类/外部checklist，p.0698趋势/非通用阈值保留 | 2+2+2=6 |
| 17972 | P：forwardaligned temporalconsensus+deviationguidance，不把Kalman类比当已验证统计最优 | 2+1+2=5 |
| 17973 | P：subgoalprior actionproposal再由frozenworld评选，固定预算长horizon可行域 | 2+2+2=6 |
| 18004 | P：paircondition positiveMahalanobismetric避免globalnorm/任意distance退化，限视觉RL表示机制 | 2+1+2=5 |
| 18101 | P：inferenceaccelerator frozenfeature+CPUhead异构适应/quantrestore可行域，非fullbackprop/LLM终身训练 | 2+2+2=6 |
| 18154 | P：history不可见transition因素→后向提取+unpairedsimreal翻译，非所有隐状态可恢复 | 2+2+2=6 |

两个第四批消歧：17250窄CORE实际看到HiddenTracker把弱证据与profilecommit分开、维度timescale累积，remove tracker而保逐sceneupdate的对照有局部退幅；拟只此memory更新条件P/2+1+2=5，等root校准，不借文学world放大Reach。17883 HTML404后实际PDF p1–8/§3/4/5.4/6/8有限确认：六成熟层+weighted source matching，product-of-misses独立性未证、Meridian数字明说illustrative非客户结果，残余承认；拟N，不采零幻觉保证，待root受影响core校准。

日期有限恢复：FOURTH40与COLIP1均同DOI/arxiv.content/findable/唯一v1 Submitted在正常Fri17 18Z–Mon20 18Z包络、registeredJul21，组合限定Jul21公告；17979 contest更早正文cue另存不由登记掩掉。17205精确Springer DOI publisher-online Jul14，print2027不改首次，窗前同正文不审Methods；17715同完整标题KDD DOI onlineAug8，不构成早稿，该cue关闭。16841原串10.1145/3767308.383611，第一次429后Crossref/doi.org均404；不猜补数字，也不将无法解析当不存在早稿，具名关系尚需恢复。
| 17585 | N：pDiT综述归纳既有codec/architecture/noise/统一多模态挑战，无新对照或修正设计的证据 | 不评分 |
| 17599 | P：video语义记忆缺跨viewgeometry→GCM与answer/metric/topology自监督一致性奖励→组织证据与postSFT目标联合 | 2+2+2=6 |
| 17634 | P：单条件diffusion模型难组合→derived noise分布整合与假设→多模型条件融合的适用域和多次调用费 | 2+2+2=6 |
| 17651 | P：critic排OODcandidate不可靠→contact阶段切换/进度解析selector保持actorcritic目标→flowaction采样与执行选择取舍 | 2+1+2=5 |

17038已窄读精确v1 §3.3/3.4（CONTRIBUTION）：actor上下文序列化graph、GAT辅助、LoRA critic JSON打分、阈值后最多3次重生再执行，未给超出已有actor-critique/generate-retry组合的新执行机制或可迁移成立边界；POMDP/PPO等理论术语主要重述。报告任务分数不单独准入，故N关闭而不是因缺摘要实验细节；无需新增日期请求。

后续有限身份纠偏：18141精确v1首页题名HyMCache、同作者/CXL-HM摘要与Jul21冻结旧CXL Memory Rack行同家族，currentv3无实质改名/纠错说明；DUP不重Methods，旧行不动。16831/17979只有旧contest代码/日志而无已见同篇分析早正文，不再卡paper的有效Jul21公告资格。16841有限精确title检索得到具名DOI10.1145/3767308.3836111，再由Crossref核同长题/7作者、published-onlineNov9/printNov10，故ACM cue不是更早正文；原坏383611串及404保留，不猜修源元数据，也不无限追全渠道。

17624精确OpenReview forum B08MW8oDqN于本轮恢复跳browser verification；不重试/改通道绕过。此前官方accepted/underreview PDF只证身份，搜索相对发布时间不作为首公开日期；具体公告缺口仍留。17454已从官方June4 EAI workshop目标条目恢复同7作者『Geometric Verification』独立静态PDF，正文2页有frozenVGGT重投影BoN核心与4设置；本篇arxiv为extension，只进一步核其gate/失败诊断等新增delta，不把整篇当首次或扫描其他workshop papers。

16741具名早稿真实：Zenodo21426879（概念20938285）Jul18公开zip包含两tex及论文PDF。仅列zip成员与tex title/abstract/footnote已证PartI单轴及PartII relational/FFN/categorygeometry在早正文，不因软件resource type忽略其中论文；精确新stress差额仍定点。当前v3只核实际纠正scope（raw .03 floor、complex-plane/自成分解释等），非整篇withdrawn，十四模型新结果不倒灌Jul21。

机构普通尾部：MiMo V2.6 header真实9431chunk→article.html页头Sep22，8custom页日期/route已有限恢复，源行只授当前暴露正式目录范围。OpenAI Jul21 Alignment原生目录Aug26→Jul21→Jun18新发现Contrastive SDF官方core（不是扩arxiv冻结199集合）；作者完整读后P6=2+2+2、root准入通过，paper18966为同家族后到正文，仅补必要方法/反侧，不将其独有数字回填Jul21 Blog。Teacher Jul21只district/state policy备注、后到Aug28/Nov13修订隔离，N理由仍按部署政策而非研究机制。

日期资格有限停止获root核：FINAL_NAV前20中16266/16316/16352已N不请求，余17早Submitted的包络跨日；加18316跨Jul21–22与17624具名早ICLR/forum验证形成19隔离资格，不记确定本窗候选、不投入其Methods、不由registered截日。Report§5逐组列精确ID/已有失败入口/必要材料/重开范围，其他正常P必要继续。17454与16741已按真实早core/本窗extension关系闭合，采用域重要修订不重复评分；16841具名正确ACM DOI为Nov后到，非早稿，该cue关闭。

17427具名早正文关系有限恢复：Zenodo Jul11公开Dataset没有paper PDF；精确PAPER.md唯一commit/Publicrelease、repo pushed Jul19与immutable同core v0.5正文已读，currentpublic/createdJul11仍不能排除以后才转public。root核后按单独资格保留，不确证Jul20 owner、不记Jul21首次；与前19合为20个资格隔离家族。只缺同期public/正文归档或可核首次公开说明，不再扩repo/全球渠道，已读CORE不进本窗候选或Books。原潜项初评不作已落窗最终评分。

本轮最终作者归并：199个冻结完整题摘不再增NAV，exact-ID互斥对账为148个确定arXiv候选、25贡献/范围N、3DUP（18002/18141/17181）、2窗前同正文（17205/17712）、21资格隔离（前19加17427/17884），无未分流/重叠。17712后来currentnotice给出具名IEEE DOI，精确同题/三作者publisher published/print/issued Mar20与May26登记支持窗前同正文，非event单独代公开；IEEE原页一次202空保留，不读Methods、不评分或冒旧日报已审DUP。此前P/初评为准入阶段潜项而非最终当窗采用。

另4官方家族为Gemini联合发布、OpenAI incident、Alignment SDF、SLPO官方core；Alignment后到18966只补同家族必要材料，不增加分母，故Report新增152。作者实际处置I1/NC2/Only139/H10（含六4分关闭），最后same-reader实际独核与DAY/SAVE/actualFINAL仍待；不由作者落盘授全日完成。普通作者候选为0，21资格/10中心争议/机构历史精确片继续隔离并按Report§5重开，不用保留项掩普通待办。

确定候选当前notice轻核已逐家族覆盖148个arXiv ID，原件均status200且保完整metadata；旧ACTUAL_FIRST空metadata不授状态覆盖，FIXED与后续有效批复用。17147 v2隐私/评价澄清、17219 major revision及16741已知纠正scope仅定点处理采用域，不全版本diff或倒灌后到新实验；无具名新变化不扩。最后批来源见CURRENT_NOTICE_NAV_NEXT5/NAV_LAST10与对应v1 CORE，具体标准/有限加深及实际判断以Report§3/4为准。
