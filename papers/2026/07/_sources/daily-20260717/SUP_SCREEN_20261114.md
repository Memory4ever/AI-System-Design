# 2026-07-17 遗漏补查：有界发现与准入

唯一作者：`jul17_supp_author_nov14`；唯一非作者：root。补充窗口北京时间2026-07-16完整自然日；原12候选、原小时窗与整个旧§4以 `baseline-before-supplement-20261114.md` 冻结，旧完成声明不代本轮验收。未动Books/State/index。

## 查询与边界

执行2026-11-14 01:54～02:00+08。DataCite独立`client-id=arxiv.content`、`registered:[2026-07-15T16:00:00Z TO 2026-07-16T15:59:59Z]`，`page[size]=1000`，P1/P2实际1057条登记身份。最初client-id放query的零响应无效、不授零；首组00Z起点漏前8h已由FULL两页替代。登记身份仅导航，不等于当天贡献。官方月分类CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA只作目标登记身份标题有界补检，不把整类/1057条变逐项题摘队列。

主题包括模型表示/架构/优化/后训练；多模态生成/世界模型/VLA；LLM执行、cache、量化、芯片/编译；数据与训练并行；Agent上下文/记忆/工具/执行/评价/安全。候选由完整题摘新增命题决定，不按关键词自动收取。

## 首批校准（未作证据完成或Books结论）

下列题摘为本日实际取得的arXiv exact-v1 abstract原件；DataCite同DOI/`arxiv.content`/findable/唯一v1及登记字段经官方日程组合，后三项v1均Jul14 18Z后，最早公告Jul16 00Z，登记上界Jul16 02Z，整个区间同落Jul16北京时间自然日。未用Updated或月份当直接公开日。

| 身份 | 准入判断与具体增量 | 初评分/下一必要域 |
| --- | --- | --- |
| [2607.13158v1](https://arxiv.org/abs/2607.13158v1) | 拟入选。流式语音翻译常依架构或显式read/write策略→固定chunk/rewind committed prefix和bounded-wait P2P监督→需要核验在相近延迟下是否可用数据监督替代架构改动；不把单个质量数字当贡献。 | 2+1+2=5；标准必要：chunk/rewind/P2P、模型与数据、延迟/质量对照和限制。 |
| [2607.13188v1](https://arxiv.org/abs/2607.13188v1) | 拟入选。独立/上一轮耦合无法及时撤回跨模态冲突→当前步confidence条件跳转与remasking jump→重新考虑联合masked生成的同步/commit语义。 | 2+2+2=6；标准必要：耦合采样与remasking、同模型同预算对照、质量及采样代价/失败条件。 |
| [2607.13205v1](https://arxiv.org/abs/2607.13205v1) | 初拟P经root具名去重纠正：已在07-16原候选完整行收录同exact-v1事件。 | DUP；撤本日新5分提议，保07-16旧9分/原日期/NC；不重Methods。 |
| [2607.13189v1](https://arxiv.org/abs/2607.13189v1) | 拟排除。完整题摘为幽默生成Planner/Writer/Reflector/Judge/RAG/ReAct组合；12个英文样本下不胜baseline的负结果尚未展示可复用新失效机制或修正重要系统选择，不借“多阶段未必更好”成熟原则强造贡献。不是因负结果或样本小本身排除。 | 贡献前N，不评分、不读Methods。 |
| [2607.13035v1](https://arxiv.org/abs/2607.13035) | 拟排除。云故障指南生成采用历史动作提取、LLM合成和验证；题摘新增是该场景工程师评分/缓解时长，未指出新的验证机制/成立边界，不将通用验证原则计贡献。 | 贡献前N，不评分；May提交至Jul登记跨日，日期未核实不为已排除项追索。 |
| [2607.13062](https://arxiv.org/abs/2607.13062) | 排除。全文题摘实际是quantum error-correction speculative window decoder（SWIPER/ARTERY），不是LLM speculative decoding；不因verify/rollback术语映射主线。 | 范围前N，不评分。 |

13154 WANDA与13157 Oracle Memory完整题摘已读，待本轮准入判断；未预计候选。13037/13059/13068/13069/13071题摘已读，潜增量与跨日日期待分别判断；尚非确定候选。

## 题摘批次B（DataCite官方派生题摘完整读取；拟P仍待exact-v1当前官方说明核验）

| ID | 判断与本次新增命题 | 路由 |
| --- | --- | --- |
| 13154 | P：单示范的contact-rich交互片段重排、whole-body衔接与corrective-state expansion，检查空间/场景/形态泛化与数据生成成本的成立域；不是“合成数据有效”泛命题。 | 2+2+2=6标准必要 |
| 13157 | N：database-native memory生命周期及active/passive划分仍为成熟组件组合，LongMemEval得分/flat-history token对比未指出新的生命周期操作机制或失效边界；不借durable/scope术语强造贡献。 | 不评分；若原文具名新操作机制线索才定点重开 |
| 13162 | P：同一activation persona向量的natural/steerable/intractable状态及双trait组合塌缩的不对称性，改变steering可组合性判断；只限两模型所测traits。 | 2+1+2=5标准必要 |
| 13172 | P：在learned simulator内人类采样informative轨迹，以preference+安全justification学reward后MPC部署，需核安全偏好与训练采样如何分开改变real deployment；不收通用“human feedback提高安全”。 | 2+1+2=5标准必要 |
| 13184 | N范围：Microflow为通用CPU microarchitectural simulator的MFIR/causal database与CVP-1 prefetcher分析，无LLM计算/模型系统对象，不按causal observability类比入主线。 | 不评分 |
| 13192 | P：八SSL方法中joint self-supervised/supervised与pretrain→finetune的目标交互随label/task/domain改变，若可比则修正分阶段训练总更稳的判断；不是领域分类指标本身。 | 2+1+2=5标准必要 |
| 13245 | P：dormant scene anchors与query触发昂贵语义操作使active表示开销受任务而非历史场景限制；核低成本全局锚/唤醒/缓存一致性及任务切换代价。 | 2+2+2=6标准必要 |
| 13246 | P：控制low-rank factorization与调参后Muon's orthogonalized update不稳定优于AdamW，分开算法收益与scale/hyperparameter混杂；负面结果可准入。 | 2+1+2=5标准必要 |
| 13274 | N范围：water-treatment control中Gaussian/bounded action distribution及actor-critic调参，不涉及foundation-model形成或LLM后训练机制，不能借PPO owner强收一般控制RL。 | 不评分 |
| 13285 | P：静态分析+LLM构建behavior→source表示，BGPD逐级披露并用当前source核candidate locations，拟改变harness修改时的定位/验证选择，非单纯repo summary。 | 2+2+2=6标准必要 |
| 13292 | N：position paper提出theory-level autoformalization并归纳路径，完整题摘未给能核验的新formalization机制/成立条件或修正证据。 | 不评分 |
| 13298 | P：dynamic focus控制segment-level visual详略、entity语义记忆与visual evidence cache关联，解决未知未来query的stream retention；核焦点遗漏/检索成本。 | 2+1+2=5标准必要 |
| 13303 | P：conformance score与testing validity分别过滤自然语言assertion形式化，区分“可执行/对代码成立”和“符合原意”的双条件，需核conformance实际定义而非泛称验证。 | 2+1+2=5标准必要 |
| 13305 | P：paired black-screen/frame/shuffle/FPS诊断分离benchmark accuracy和visual/temporal dependency，并控制sampling混杂；修正video leaderboard可直接代表temporal understanding的解释。 | 2+2+2=6标准必要 |
| 13311 | N：SQL schema任务重组+target-schema query synthesis/contrastive hard negatives属于已知retriever适配recipe在domain/schema粒度上的应用；题摘未呈现新适配机制或超出该场景的设计反证，不能仅以RAG相关/大schema/指标提升入选。 | 不评分 |
| 13315 | P：跨语言preference meta-init分别用于reward/policy，核少量target-language preference下迁移成立条件与理论假设，改变低资源alignment的共享策略。 | 2+1+2=5标准必要 |
| 13330 | N：AudioLDM U-Net norm filter pruning+lightweight finetune是成熟pruning recipe的应用；sound-event损失为此配置局部结果，未增加新的稀疏机制/可迁移失败边界。 | 不评分 |

以上为待独核准入，不将拟P算作必要证据完成；没有据工作量、可访问性或Books既有覆盖删候选。

## 首批准入具名纠偏与去重

root发现13205同事件已经收录，作者随后只读取07-16启动baseline的原18候选整行用于精确去重，未载该日研究正文。该18个exact-v1事件为13037、13068、13071、13093、13095、13124、13205、13332、13359、13389、13399、13591、13640、13716、13753、13921、13988、14004；本轮均只作DUP，不重评分/Methods/Books，不移动原归属。13037/13068/13071原先潜贡献日期恢复改为同事件复用；13095现官方MiMo博客May30早稿线索不触发本轮重审已验旧事件。

`SUP_RAW_DC_FULL_P1_20261114.json` 的`text`内JSON `data[966]`为13158，`data[942]`为13188（0-based）。两条`relationships.client.data.id=arxiv.content`，`attributes.publisher=arXiv`、`state=findable`、DOI精确同一。13158 Submitted/v1=`2026-07-14T18:07:18Z`、registered=`2026-07-16T02:09:24Z`；13188 Submitted/v1=`2026-07-14T18:39:29Z`、registered=`2026-07-16T02:10:03Z`。不采用created/Updated/月份作公开日。官方2025固定commit公告规则本日原件`SUP_RAW_ARXIV_RULES_20261114.json`（如响应成功），结合EDT Jul14 14:00截止后→Jul15 20:00EDT即Jul16 00:00UTC下界，两者登记上界均Jul16 02Z，整区间同落Jul16 BJT。

## 题摘批次C（完整DataCite派生AB已读，拟P未代表证据完成）

| ID | 判断与本次新增命题 | 路由 |
| --- | --- | --- |
| 13346 | P：monitoring条件compliance gap对training threat不敏感、hidden probe可同样读refusal prompt，factorial/negative-control挑战alignment-faking和detector的实际归因。 | 2+2+2=6标准必要；具名设计反证只深读归因域 |
| 13347 | P：deterministic TEDS-controlled regeneration将候选生成改善、judge选择失败与target-preservation failure分开，修正evaluation score可直接作闭环优化信号的推断。 | 2+1+2=5标准必要；只限两表识别数据及所测judge |
| 13380 | P：frozen normalization层的局部Jacobian-transpose精确因式分解补normalization gain/activation derivative，改变PC error transport对autograd的依赖；假设明示权重对称、nonlocal spectral控制、MaxPool近似。 | 2+2+2=6标准必要；数学命题采用域核假设 |
| 13393 | N：baseline-capture lens是test-oracle/implementation-bias/acceptability既有知识的综合；题摘明确无单组件新颖，单GEMM audio案例不提供新的模型/系统机制或独立反证，不为术语命名入选。 | 不评分 |
| 13394 | P：用已有rollout group Monte Carlo替代prompt-conditional partition network，配drift importance correction/flow-gap clip，改变GFlowNet-style LLM后训练归一化与稳定性实现。 | 2+2+2=6标准必要 |
| 13395 | P：无需weight update的attention head-mixing shortcuts及decoder residual scalar改变模型适配的参数/计算位置，不等于标题“aha”主张；核是否实际training-free以及调参成本。 | 2+1+2=5标准必要 |
| 13396 | P：session内隐式tool reliability换组、stable control及branching schedule隔离set-shift响应，新增关于harnessed agent策略固着的可辨识失败条件。 | 2+1+2=5标准必要 |
| 13408 | N：ALLM按event presence/temporal relation判分构造DPO pair，是已知细粒度judge→preference优化在text-to-audio的应用；题摘验证judge及新narrative benchmark未暴露新混杂或新的反馈机制，不把“质量≠遵循”旧原则计增量。 | 不评分 |
| 13410 | P：BEV世界转移混合ego/scene变化→online neural-ODE物理chassis context条件latent prior/posterior，拟降低ego-motion entropy/KL并支持跨形态零样本；核辨识假设与simulation限定。 | 2+2+2=6标准必要 |
| 13415 | N：多character reference/pose attention与mask interaction guider为既有animation组件的多身份场景扩展，题摘未陈述通用生成factorization改变或新成立/失效域；不以多模块或更高动画指标入选。 | 不评分 |
| 13423 | P：hard-label温度校准在structural human disagreement下不能推soft-label可靠性，跨scale及isotonic反侧检验同时保MNLI异常；改变校准ground truth选择。 | 2+1+2=5标准必要 |
| 13425 | P：每attention head单scalar的adaptation参数化利用head specialization，与LoRA在few-shot下比较质量/参数选择，不只把低参数数字当贡献。 | 2+1+2=5标准必要 |
| 13429 | P：BC侵蚀pretrained表示与separate-observation web co-training的language/action错位被区分，frozen-layer anchoring+同robot observation motion-label对齐新增可核修复机制。 | 2+2+2=6标准必要 |
| 13431 | N：现有离散diffusion state-space/tokenization/vocabulary/transition/masking/score formulation的概念整理；题摘未见新构造、定理或足以修正既有判断的实验。 | 不评分 |
| 13432 | P：local gradient-neighborhood worst-case redundancy的压缩理论定义及synthetic memorization gradient norm下界，为plasticity与checkpoint选择给出可计算条件；核界与实验外推。 | 2+2+2=6标准必要 |

## 题摘批次D（完整DataCite派生AB已读）

| ID | 判断与本次新增命题 | 路由 |
| --- | --- | --- |
| 13453 | N：结构化分级adversarial prompts/encoding attack自动测试框架，题摘仅 enterprise测试及已知encoding vulnerability的分布差异，未新增攻击/防御机制或协议盲点。 | 不评分 |
| 13454 | P：position/direction/geometry三latent类型分解再重组，与interleaved text-latent推理协作训练，改变单latent承载连续3D证据的表示选择；核类型贡献而非新任务指标。 | 2+1+2=5标准必要 |
| 13455 | P：利用hard/easy方向非对称做reverse数据闭环，kinematic/critic过滤与交替reset控制反转轨迹有效性，改变teleop数据采集与policy训练成本。 | 2+2+2=6标准必要 |
| 13460 | P：foundation video restoration的temporal-pyramid inference连接任意长视频与低serving成本，production bitrate/quality取舍需连同progressive training和对照核；不借industrial标签。 | 2+2+2=6标准必要 |
| 13461 | P：off-policy纠错轨迹与on-policy exploration按entropy sampling/error-priority结合，需核与IL→DAgger→RL串联相比实际新增的联合更新机制。 | 2+1+2=5标准必要 |
| 13465 | P：cross-device task把初始state/action/cleanup及联合verifier显式化，具名部分条件满足却全任务失败及source/output-device混淆，新增可执行的跨环境评价失效域。 | 2+2+2=6标准必要 |
| 13468 | P：scene component tree与coarse voxel一致性约束的逐级superresolution，将3D生成resolution瓶颈分解到层级局部空间，不仅扩大scene benchmark。 | 2+1+2=5标准必要 |
| 13471 | N：valence-arousal→EmotiCrafter→SEGA→I2V为音乐360展示场景组合，题摘无新的生成耦合机制或可复用成立/失效边界。 | 不评分 |
| 13474 | N：component/workflow/search三graph及递归composition/可视化为常见设计组织；题摘未给新的执行语义、可靠性条件或修正设计的证据，不把graph命名/开源当贡献。 | 不评分 |
| 13477 | P：feature-blueprint错误label、reference条件与A/B order-swap暴露audio judge靠协议shortcut，需按model-protocol联合审判而非aggregate人类agreement。 | 2+2+2=6标准必要 |
| 13491 | P：共享block重复visit的gradient对齐改变DeepNorm perturbation exponent，residual scale必须按visit而非nominal layer数；核κ_R假设与小尺度LLM实验证据。 | 2+2+2=6标准必要 |
| 13500 | P：不取attention map、不做pairwise全比较，entropy重要性+transformation-consistency排序stride实现visual token reduction，改变kernel兼容与selection成本。 | 2+1+2=5标准必要 |
| 13501 | P：删除一turn并保留全部后续交互，用当前policy gold-answer likelihood差及sign-consistency gate生成process reward；需保retrospective proxy非因果归因边界。 | 2+2+2=6标准必要 |
| 13511 | P：超过满秩的ternary factorization以额外components连续校正量化残差，μ/τ可调memory/compute/quality而非固定位宽，核数学可达界与实际bpw成本。 | 2+2+2=6标准必要 |
| 13522 | P：robot-state为training modality的masked crossmodal prediction使vision-only latent在force上超compute匹配vision control，并有embodiment-diversity对照；新增表示的可辨识来源/局限而非只新encoder。 | 2+2+2=6标准必要 |

## 题摘批次E（完整DataCite派生AB已读）

| ID | 判断与本次新增命题 | 路由 |
| --- | --- | --- |
| 13527 | P：instruction的ST-DAG把dependency-aware QA/short-circuit completion和subjective AutoRubric分离，改变复杂video instruction错误归因/评分设计。 | 2+2+2=6标准必要 |
| 13539 | P：incremental scene state→reasoning/action数据与Tier-Decoupled GDPO分开physical/semantic/consistency奖励冲突，需核多解任务目标与优化稳定性的关联。 | 2+1+2=5标准必要 |
| 13541 | P：real-synthetic mix可能加重remaining-real样本privacy leakage，以feature-space peripheral位移理论和honest/adversarial provider MIA分开证据，修正synthetic替代必降低隐私风险判断。 | 2+2+2=6标准必要；具名安全反证仅深化采用域 |
| 13548 | P：先固定offline evidence供所有arms以分开procedure与telemetry-specific knowledge，label-supervised audit规则在held-out cloudbed对照procedural scaffolding；只采该可辨识混杂/局部反证，不推广所有RCA。 | 2+1+2=5标准必要 |
| 13560 | N：biological circuit启发与未来embodied AI训练建议，完整题摘无新的AI world-model构造/可检验条件或直接模型证据，不以神经科学类比入主线。 | 不评分 |
| 13563 | P：vertex octree diffusion与continuous per-vertex Spacetime Interval拓扑编码，改变AR mesh serialization顺序误差/并行表示选择。 | 2+2+2=6标准必要 |
| 13568 | P：pre-generation entity familiarity readout、language adaptation与单层refusal steering区分“表示知道”/“policy弃答”，有prompt-language paired控制。 | 2+1+2=5标准必要 |
| 13579 | P：简化2D trajectory action pretraining→Transformer reusable skill prior→onboard3D多技能控制，需核跨维度先验转移及实机compute/安全域；不按最快速度数字。 | 2+1+2=5标准必要 |
| 13586 | P：joint articulation/intrinsic-physics grounding并显式处理heterogeneous part decomposition的geometry shortcut，连接生成asset与simulation interaction有效性。 | 2+1+2=5标准必要 |
| 13594 | P：per-instance harm与user-context appropriateness分开为EXECUTE/ASK/REFUSE，单checkpoint decoding阈值调两向错误tradeoff，需核不是仅新label体系。 | 2+1+2=5标准必要 |
| 13596 | P：protective role无capability boundary时的虚构effect主张，对severity与dialogic format存在反向差异，改变role specification何时造成capability hallucination的解释。 | 2+1+2=5标准必要；安全失败只深读具名影响域 |
| 13597 | P：action表示semantic manifold anchoring及shared/private通道训练时分解、部署时丢弃，修正BC语义侵蚀/泛化取舍。 | 2+2+2=6标准必要 |
| 13602 | N：历史类比研究任务中的structural decomposition、mechanism alignment和cross-analogy reflection仍为已知research流程/causal-analogy原则应用；题摘未给新的检索/执行机制或跨场景可复用设计反证，不以“causal”命名收取。 | 不评分；若具名形式化增量再最小域重开 |
| 13605 | P：同VLA/任务下stage文本或ordinal-state和direct/continuation训练可反转收益，提供“显式stage必有益”的局部反证，需核paired条件。 | 2+1+2=5标准必要 |
| 13612 | P：anti-collapse entropy estimator的prior-miscalibration gap决定JEPA→AIF surprise bound，SIGReg精确对应依constant-noise/isotropic Gaussian；明确理论而非empirical验证。 | 2+2+2=6标准必要；核拟采用定理假设/反侧，不默认全proof/Lean |

## 题摘批次F（完整DataCite派生AB已读）

| ID | 判断与本次新增命题 | 路由 |
| --- | --- | --- |
| 13617 | N范围：一般durable workflow upgrade的Markov risk与min-cut迁移，没有大模型/Agent的执行对象或专属新增机制；不借replay/receipt词及AGENT-WORKFLOW映射收取一般分布式模型。 | 不评分 |
| 13618 | P：相同partial observation的factor Bayes oracle剥离state-estimation和control failure，避免privileged reference造成评价混杂；只核26周replenishment的可辨识例。 | 2+1+2=5标准必要 |
| 13621 | P：目标初始不可见且identity delayed，seek/follow phase latent routing与recovery必须共同建模，修正先search后tracking彼此独立的条件。 | 2+1+2=5标准必要 |
| 13631 | P：arbitrary width/depth linear network Hessian eigenvalues连到data class proportion，并逐项放松假设验证，区分sharpness的dataset贡献与optimization解释。 | 2+2+2=6标准必要 |
| 13639 | N：OCR端到端Markdown parsing采用HTML-render同步synthetic、SFT/RL/OPD/fusion已知recipe，题摘主要e2e leaderboard领先，没有新的表示/学习机制或对照归因；不以压过pipeline标签准入。 | 不评分 |
| 13643 | P：majority solution成为frozen-teacher privileged context，用own rollout产生dense-token监督，改变consensus仅作filter/preference/reward的信号消费位置。 | 2+2+2=6标准必要 |
| 13649 | P：compute-in-interconnect+memory和reconfigurable precision的LLM accelerator设计，核端到端model/HW/precision/energy归因与模拟vs实机，不采用裸25x。 | 2+2+2=6标准必要 |
| 13653 | P：无oracle感知的sim-to-real-consistent action/environment API与interactive disambiguation联结训练数据和真实robot任务，核API如何消除privileged-state依赖，不泛称sim2real有效。 | 2+1+2=5标准必要 |
| 13660 | P：CLIP cosine latent采用hyperspherical semantic MovMF density而非Gaussian，产生可核likelihood与OOD/long-tail边界；不是域分类应用。 | 2+1+2=5标准必要 |
| 13661 | P：run-time self-annotated region/phrase heatmap alignment，在无额外region labels下保global CLIP能力，改变dense/global表示适配损失取舍。 | 2+1+2=5标准必要 |
| 13683 | P：semantic-coordinate gene bank维持harness搜索多样性并gated screening验证候选，试图分离search-collapse/overfit/验证成本，核实际gate和model-specific对照。 | 2+2+2=6标准必要 |
| 13705 | N：Benchmark/Harness/Environment分解、async fault-tolerance与trajectory UI为工程复用组织，完整题摘没有新故障恢复语义、评价混杂发现或执行机制，不能仅20bench支持准入。 | 不评分 |
| 13707 | P：共享generation/judge decoding budget的truncation造假跨语bias，producer-swap仍不揭示而deterministic perturbation提供item oracle，实际修正了已声称mechanistic解释；核原始刺激与control。 | 2+2+2=6标准必要；具名纠错/设计反证仅深读该受影响域 |
| 13712 | P：object/context/reasoning多stage preferences直接监督early grounding而非terminal-only DPO，改变grounding drift的credit路径；核同预算及分stage必要性。 | 2+1+2=5标准必要 |
| 13718 | 待最小决定域：完整AB为21权限proposal+5commercial survey/taxonomy，尚未说明是否有具体可复用的UI→enforcement gap证据，而不只是更多条目；只补对应发现段决定P/N。 | 未评分，不预收 |
| 13728 | P：query neural probing与balanced database partition分开并交替优化，parallel auction保证balance，修正query/database distribution-shift下同assignment函数的索引选择。 | 2+2+2=6标准必要 |

## 题摘批次G（完整DataCite派生AB已读）

| ID | 判断与本次新增命题 | 路由 |
| --- | --- | --- |
| 13731 | P：state-conditioned goal refinement的closed-gate identity条件被postnorm破坏，负消融把gain归gated residual而非named difference bias，新增representation接口的实际成立条件。 | 2+1+2=5标准必要 |
| 13735 | N：五constraint taxonomy及现有compression/PEFT/serving文献收益整理，四industry pipelines示例无新机制或独立反证，不以框架命名准入。 | 不评分 |
| 13749 | P：holomorphic monomial网络Fourier support给width-independent可表示/训练loss下界，限制“延迟generalization=grokking”解释，585runs/bottleneck连接capacity极限。 | 2+2+2=6标准必要 |
| 13770 | P：vDiT channel-wise spatiotemporal partial reuse与reconfigurable PE/dispatcher协同，改变LLM稀疏attention移植到video的计算/访存选择。 | 2+2+2=6标准必要 |
| 13792 | N：egocentric procedural VQA新场景/题型与generic tools/subskill composition self-exploration，题摘未说明新增skill学习/选择执行机制或可迁移失败条件，非因任务是小场景一概排除。 | 不评分 |
| 13805 | P：caption只覆盖image一aspect时global consistency造成semantic distortion，within-aspect cyclic/cross-prototype正则分开约束，改变CLIP alignment几何目标。 | 2+1+2=5标准必要 |
| 13818 | P：runtime执行质量监测+history-conditioned高层执行mode/recovery控制，把policy actions与回到nominal状态恢复分开学习，核指标及disturbance条件。 | 2+1+2=5标准必要 |
| 13841 | P：random clock条件Gaussian source→边际heavy-tail mixture，path logsignature条件velocity提供tail-control，改变source law与稀有mode coverage取舍。 | 2+2+2=6标准必要 |
| 13854 | P：训练期间rollout→hierarchical skill library→policy-conditioned rollout共演化，区别static test-time memory与仅scalar RL reward的经验消费机制。 | 2+2+2=6标准必要 |
| 13881 | N：HOI detection的multi-round hypothesis refinement和instance-specific semantic/spatial/appearance description为成熟tool orchestration在新视觉任务组合，未见新执行/grounding机制或可复用系统反证。 | 不评分 |
| 13882 | N范围：DMP非接触+screw primitives接触、admittance pose correction为经典几何robot manipulation控制，不涉及foundation/VLA模型表示或系统形成；不将所有机器人LfD都归主线。 | 不评分 |
| 13884 | P：failed/successful trajectory action graph匹配与edit path显式抽correction知识，避免仅LLM反思提炼，改变memory知识提取与一次attempt消费路径。 | 2+1+2=5标准必要 |
| 13898 | P：FPGA tensor DSP对MXFP exponent/mantissa组合支持不全，目标microarchitecture改动覆盖全部format并绑定density/area，改变低precision兼容/吞吐取舍；ASIC估计非现卡实机升级。 | 2+2+2=6标准必要 |
| 13899 | N：AIMO competition拟提供新题/functional variants、模型access与未来robustness baseline，当前题摘无已落实新测量机制、规则差异或修正证据，不收愿景/征赛本身。 | 不评分 |
| 13918 | P：latent per-instance false-accept moments解释cascade survivorship，correlation带polynomial decay/盲点atom上限及true-accept不同tails，修正independent gates指数可靠性外推。 | 2+2+2=6标准必要；具名设计反证深入其假设/受影响命题 |

## 题摘批次H（完整DataCite派生AB已读）

| ID | 判断与本次新增命题 | 路由 |
| --- | --- | --- |
| 13920 | P：synthetic retrieval环境分别控制trust/relevance/factuality degraded率，五类outcome与caution/cost度量揭parametric-answer shortcut，新增可复现证据压力评测。 | 2+2+2=6标准必要 |
| 13926 | P：VLA spatial representation不经过AR语义瓶颈，独立visual spatial stream+aux感知与dualstream adapter，检验semantic intent/几何细节分工。 | 2+1+2=5标准必要 |
| 13931 | P：相同visual intervention对不同sample效果不同，以frozen audit实际reward drop为soft routing分配sensitivity/invariance而非按operator标签，改变grounding reward监督归因。 | 2+2+2=6标准必要 |
| 13935 | P：finite-probability/discrete-effect handled程序reverseAD让cotangent反传probability结构，并以CHAD语义给正确性条件，作为模型训练AD/编译基础机制而非泛PL论文。 | 2+2+2=6标准必要 |
| 13938 | N范围：传统IRL reward限制为CBF空间、unlabelled观察学习barrier及导航/避障，非foundation/VLA策略或模型系统机制，不把所有safe控制纳入。 | 不评分 |
| 13960 | P：future-visual训练监督与action-only部署通过AC-WM/WAM混合和specialized visual/action experts分离，改变WAM每tick显式video解码成本；85ms仅所测4090不可普遍化。 | 2+2+2=6标准必要 |
| 13978 | P：显式variable-duration atomic-movement词汇与symbolic allocation→transition completion改变music-motion生成factorization和局部编辑接口，不以dance效果或LLM标签本身入选。 | 2+1+2=5标准必要 |
| 14005 | P：多视video/LiDAR与object-layout/appearance条件的causal four-step长期流、fewclip posttrain和可控性验证，核generation/state/action边界与crossview一致性；不把模型名当物理world保证。 | 2+2+2=6标准必要 |
| 14018 | P：初始化跨depth gradient rank由skip/branch尺度、norm placement与双矩阵expansion共同约束，rank-collapse/ensemble/参数取舍的具体谱解释及小模型训练验证。 | 2+2+2=6标准必要 |
| 14047 | N：self-reset/verify/retry budget/LLM解析correction持久复用是已有Agent memory与robot data-collection组件组合，题摘未给新memory可靠性/更新机制或独立成立边界，不借state/预算语言将该应用抬贡献。 | 不评分 |
| 14049 | N：人工直接改CoT后distill成prompt是已知human-guided correction交互应用，局部token/成功率不呈现新的学习或执行机制，不以“DeepInteraction”命名准入。 | 不评分 |
| 14051 | P：历史forecast evaluation拟用frozen pre-t0 retrieval与market-price reference分开lookup/foresight，需特别核模型parametric未来知识是否真被排除，时间prompt本身不证明训练泄漏关闭。 | 2+2+2=6标准必要；必要域含具名leak反侧 |
| 14076 | N：interactive game-world四维文献整理与90h action/state/frame对齐Wukong资源，题摘无新state modeling机制、评价盲点实验或dataset导致设计修正，不以更多dataset与survey入选。 | 不评分 |
| 14088 | P：frozen video foundation multiscale features经compact projector连续/多codebook离散latent及local-global decoder alignment，把重构与生成优化耦合并省KL；核codec/DiT/AR公平对照。 | 2+2+2=6标准必要 |

## 具名最小决定域补查

- **13602**：按root要求仅读本日exact-v1 HTML §3.3/Theorems4–5及§4.1结构表示/feedback定义（未开§5评价、AppendixC proof或全篇）。内容具体是：surface-identical二world下hidden position不可辨识的two-point下界；conditional-independent analogy给定true/false-positive概率的Bayes log-odds相加，`≥2`仅π=.5/q=1/p=.2/δ=.05示例而非普适门槛；implementation为已有temporal roles（preconditions/temporal chains/mechanisms/outcomes）LLM分解与covered/uncovered self-critique。作者明确沿用Clement/Gentner与Li等decomposition/reflective retrieval，新增为历史类比task的理论包装和role-specific阈值说明，未形成新的LLM检索/执行规则或可辨识性来源；保贡献前N提议，**交root复核而非擅闭**。这里不是仅因“像成熟原则”拒绝，已核实际命题与实现。若root认为“给不可辨识ADR新边界”本身足以准入，依其P再评分/必要，不先读评价。
- **13718**：仅读exact-v1 §4.3/§5决定域后改P。实测May末/Jun初五商用agent的UI/visible-enforcement walkthrough中，`Needs approval`仍可能auto-review批准、授权持续/撤回不透明、远端browser与本地policy处理不一致，是具体的UI→enforcement/连续撤销失效观察，而不只survey条数。拟2+2+1=5（受版本制约）；尚未日期/标准必要，不把该版本观察写成Nov当前产品保证。
- **13088**：仅读exact-v1 §III-A～D的所谓new constraint决定域。实际为既有weight/KV/attention资源加总与latency阈值；关键“attention score matrix must materialize”把一般attention复杂度等同mandatory S²存储，且以compute FLOPS表达已先称memory-bound decode的time，直接从违反资源约束推出“只能unsafe优化”，未建立安全风险必然性的充分条件。不是新的可采用feasibility界，SOES/三wall taxonomy不能补这份归因；贡献前N，保具名设计错误信号交root，不为纠错将全文/全部表打开。

## 早段题摘与日期资格（未将跨日区间截成Jul16）

完整DataCite题摘已读，13048/13059/13069另有官方ABS原件。以下潜增量先只列DATE资格恢复，不列确定本窗候选/不预评分、不投入长Methods：

| ID | 具体潜增量与资格状态 |
| --- | --- |
| 13046 | Lie-group null fiber/stabilizer与谱刻画，模型丢弃对称信息可计算的representation/privacy边界；唯一v1至registered区间跨日，待官方公开日。 |
| 13047 | targeted parameter decomposition以high-rank catch-all吸收非目标data，减少weight-space circuit恢复成本；跨日DATE。 |
| 13048 | risk functional触发LLM的sequential stopping/regret/calibration-to-miss界及与router对照；跨日DATE。 |
| 13051 | TriAttention future-distance平均以offline per-band代数折叠为一次评分、prune排序不变，是小但具体exact增量；跨日DATE，未因小优化直接排除。 |
| 13056 | role/时序/人类behavior-distribution脚本与交互指标揭VLA独立操作不代表协作；跨日DATE。 |
| 13059 | batched GPU simulator的run/inter-env nondeterminism与physical-fidelity/规模共测；跨日DATE。 |
| 13069 | predicate替换的CoT premise依赖审计及entity-introduction盲点；跨日DATE且AB有ICLR2026 workshop早公开线索，需有限核exact body关系。 |
| 13070 | capability-token effector gate的bounded model-check/counterexample与跨release standing invariants；跨日DATE，不将test数/自报硬件延迟当保证。 |
| 13075 | source-trained activation safety probe在same-topic harmful/harmless配对上threshold失效，risk ranking与context adjudication分开；跨日DATE。 |
| 13085 | 同backbone/budget/interface的CLI-agent baseline分开security scaffold/model贡献，保specialized harness有益反侧；跨日DATE。 |
| 13092 | formal spec生成中language/contract/prompt受控分离及real-trace conformance辨别力，非“JS更常见所以更好”；跨日DATE。 |
| 13099 | routing扰动而非post-token采样嵌watermark，可能改变受限任务质量/开销；跨日DATE。 |

早段明确N：13073一般typed FOL probabilistic neuro-symbolic AGI而无当前foundation/system机制；13077是人类Kaggle写法/语义趋同性社会使用结果，不是模型形成或系统机制；13078 fraud/moderation部署证据survey/checklist，无新验证或运行机制；13079 OpenCores更大/层级RTL benchmark及compile/equivalence/simulation是已知oracle扩对象，未新增评价盲点的归因证据；13080非随机单开发者换模型/harness/量化/hardware两时期经济case与shared/dedicated利用率成本交叉，无可归因新推理机制/稳定设计边界；13081既有generative audit+frozen classifier-head组件结合/多语言taxonomy，AB没有新的风险扩展学习机制或被控制的失效条件；13091review comments写持久规则+checklist/validation是已有experience memory应用，11session零重犯不提供新memory机制；13104survey组织update targets/信号无新机制/验证；13125强encoder/promptrewrite/data/agentic scaling组件组合及理论cost/新开源weights，未披露新的unified-generation机制/兼容变化，不按模型声望、训练量或接近闭源分数准入。

## 有界标题补检后的最后一批题摘

完整DataCite题摘再核以下15项，明确范围而不是将404标题导航变逐项AB配额：

| ID | 判断与具体理由/增量 | 路由 |
| --- | --- | --- |
| 13043 | N：normalize adaptation+feature precompute+classifier-head用于三medical datasets的transfer训练，无新学习/计算机制；不因ViT/CO2数字入选。 | 不评分 |
| 13110 | N：GRU/CNN替换为Mamba并用于audio-visual navigation，没有新的SSM状态更新/融合或成立边界；backbone现代化本身不算贡献。 | 不评分 |
| 13248 | N：GSM-Plus已有perturbation翻译为Bangla并报告已有CoT/规模趋势，新增语种资源但无新的测量盲点或机制证据。 | 不评分 |
| 13304 | N：tweet sentiment classifier未对target brand条件、语言fine-tune覆盖不均所致品牌回答分数case；已清楚不识别causality，没有超出这一应用的新增评价机制/设计反证，不借通用instrument-shift原则强收。 | 不评分 |
| 13318 | N：Blender材料的tutorial process traces→LLM synthesis→compiler为专家workflow知识检索应用，未给新的执行/检索/表示机制；不用更多人评放宽门槛。 | 不评分 |
| 13319 | P：generalist forward-dynamics用recent state/action context token+FiLM条件多步预测，real+system-id synthetic定向specialization跨terrain/未知payload，核model adaptation与data配比归因。 | 2+1+2=5标准必要 |
| 13336 | P：3D VAE temporal compression使framewise保护扰动失效，identity-level multi-video window UAP+temporal attack约束改变video protection接口/泛化条件。 | 2+2+2=6标准必要 |
| 13421 | N：STVG低率coarse→dense boundary refinement及semantic motion module为既有定位流程task-specific组合，非foundation model/生成/状态机制的新设计或新的可迁移边界。 | 不评分 |
| 13437 | P：固定CLIP/SAM与pseudo-label scoring控制下random crops胜semantic masks及top-k/all-region反转，具体修正“语义分割天然更佳检索证据”的局部条件，不以fine-grained分数本身。 | 2+1+2=5标准必要 |
| 13498 | P：state/action/nextstate转移kernel从matrix改CP tensor decomposition，独立encoders缩hypothesis class并支持actuator-shift只重训actionencoder；核低rankfactor与sample界前提。 | 2+2+2=6标准必要 |
| 13508 | N范围：cell/spatial transcriptomics directional influence，是暂缓AI for Science，不经general causal/evaluation owner绕回。 | 不评分 |
| 13565 | P：adversarially fine-tuned AI-writing detector对out-vs-in distribution evasion呈不对称，period-prose augmentation仍不关漏洞，新增detector边界反证。 | 2+2+2=6标准必要 |
| 13647 | P：human graded color概念相对geometry/category用多维reference分解，11ViT/masked-vs-language-supervised的layer/context反侧修正单一color-space代表humanlike表示解释。 | 2+1+2=5标准必要 |
| 13685 | P：VAE family cues与denoiser variant cues分离，double reconstruction开放族筛选+noiselevel prediction consistency闭集variant归因，改变无需watermark/额外训练的source追踪设计。 | 2+2+2=6标准必要 |
| 13796 | N范围/贡献：symmetry-group算法概率coding theorem为已有complexity定理的重述与group参数化，无模型学习/表示或foundation系统选择的具体新机制；不因AI crosslist入选。 | 不评分 |

## 最后含糊题名的完整题摘决定（root R17已校准）

| ID | 实际增量/排除理由 | 路由 |
| --- | --- | --- |
| 13234 | P：static detector遇generation drift→开放对抗持续刷新分布、dated export/同API快照与新generator时序对比→重考虑一次训练/只academic benchmark的检测评价。不是因更多datasets或生产服务名称。 | 2+1+2=5；标准必要仅刷新/时序/同快照合同，不审全API |
| 13967 | P：语言/任务分别学习delta后固定这两delta对比四合并规则，cross-axis TIES与sparsity-aware结果改变质量/校准保留取舍；不将paired bootstrap冒充独立训练重复。 | 2+1+2=5标准必要 |
| 14081 | P：线性ICA的negentropy代理改W2-Gaussian contrast，给分离margin与smooth/atom不同估计行为，改变线性表示学习contrast选择。只该机制/假设，不泛LLM/EEG/causal应用。 | 2+2+2=6标准必要 |
| 13049 | N：robot profile builder+debug subagent为平台集成/诊断验证流程组合，未呈现新的Agent上下文可靠性、执行验证机制或成立条件；两个平台修复收益不自动产生通用机制。 | 不评分；日期未定不再追 |
| 13072 | N：room→object粗细层级常识导航组合，无新的LLM空间表示/推理或可迁移边界。 | 不评分；日期未定不再追 |
| 13111 | N：生成共同wrapper/tests再双版本执行比较，仍是已有行为差分测试原则的生成代码应用；全测试同结果不证明语义保持，题摘没有新测试有效条件/模型机制。 | 不评分 |
| 13175 | N范围：continuous-control safeRL的boundary-atom KSD certificate虽有统计增量，但不是本项目foundation/VLA或模型系统机制；与13938同范围，不借general safety owner绕回。 | 不评分 |
| 13433 | N：essay rubric的traits中间表示与target监督，属于该评分任务局部组合，无新模型学习机制或可迁移评价条件。 | 不评分 |
| 13436 | N：TaSIL与robust adaptive control组合用于UAV安全IL，无foundation/VLA机制或新的共同可迁移条件。 | 不评分 |
| 13983 | N：既有Screening从语言token移至2D patch，未新增筛选/空间更新机制或识别旧机制失效的条件，单classification提高不足。 | 不评分 |
| 14006 | N：prompt/RAG/tool influence也可导致objective violation的威胁模型/流程重述，没有新可执行检验或证据归因机制。 | 不评分 |
| 14040 | N：whole-doc RAG+user specification翻译的六小样本case，没有新检索/生成/对照机制。 | 不评分 |

本轮按主题的有界发现至此停止：1057登记身份与12分类404标题只是NAV；316主题union并非逐项待审队列。范围清楚的Science/垂直应用/非模型系统条目题名关闭；含糊机制条目才读完整题摘，具体N如上及B–H记录。没有因拟P数量大而压减、也不以关键词替代准入。尚未停止的是已选事件的日期资格/具名早稿关系，以及相称必要/Books，不再扩建宽NAV待办。

## 每日14源实际停止范围（供root分批核；arXiv日期资格仍在做，未签总Source）

所有原件为本日实际请求，`SUP_RAW_<LABEL>_20261114.json`保存URL/执行时刻/status或error及正文。下表不以来源注册时间豁免历史扫描，不把当前目录授全渠道无遗漏。

| 来源 | 本日实际入口/范围/停止点 | 结果与缺额 |
| --- | --- | --- |
| SRC-OPENAI | `OPENAI`主目录403；`OPENAI_RSS`1386items从Nov13至2015，逐pubDate转BJT目标Jul16仅creative-teamCodex07:00GMT/Cars24 00:00GMT两项；官方RSS核心说明为内部创作工具/业务用户case，未新披露模型/训练/执行机制或稳定边界，N不评分。对应`OPENAI_CREATIVE/OPENAI_CARS`正文403不阻塞已明确的贡献前N。teen safety Jul16T16Z是BJT Jul17窗外，不计本日N。 | 已检查当前RSS可见目标日；不将403/搜索空当0。 |
| SRC-ANTHROPIC | 主研究目录209篇、首24条仅当前；`?page=2/3/4`不是真分页不授覆盖。实际`ANTHROPIC_TRUE_P2/P3/P4`对应`/listing/research/default/2/3/4`，P2从Sep17降至Jun03并跨过Jul24→Jul14，无Jul16；P3/P4只用于确认持续降序至更早，目标日前已停，不读全部正文。 | 已检查目标日真实分页，无当窗研究条目。 |
| SRC-GOOGLE-AI | DeepMind主研究页gzip首响应乱码未采用，`DEEPMIND_DECODED`正确恢复；blog真实`/blog/page/2/`覆盖8条July，其中5个model/robotics原文核日期Jul21/29/30（`GEMINI_ROBOTICS_ER2/ROBOTICS2/LYRIA35/GEMINI_CYBER/GEMINI_FLASH`），其余science/company题意范围外；P3已到June/May为停止下界。GoogleBlog `?page=3/4`实际跨Jul22→Jul15，无Jul16；`GOOGLE_PUBS`只有year与当前页15项、非日公告，未遍历465全年论文。 | Blog已核目标日无项；Publications历史Jul16日片未能从year级目录恢复，受阻精确隔离，不授该片0或完整机构覆盖。 |
| SRC-META-AI | `META`research页面主体仅动态壳/当前Muse，不给可恢复历史日publication列表；`META_BLOG`公开10条列表/featured，July27/21/09/07→June29，未见Jul16；真实Next `META_BLOG_P2`（`/blog/?page=2`）实际post-list有March27/11 2026、Dec18 2025、Feb09 2026、Feb20 2025，非严格降序，顶部July featured重复不当新增日期。只确认这两页实际所见；辅助官方site/date/theme搜索无结果仅线索。 | Blog两页已查，无可靠全站顺序不推后页皆早/历史完整；Blog与Research Publications历史Jul16日片未恢复部分精确隔离，不授0，也不为完整标签扩扫全站。 |
| SRC-QWEN | `QWEN`旧站只至2025并明确迁站；`QWEN_NEW`→当前JS `QWEN_HOME_JS`实际使用`/api/v2/article/retrieval?type=qwen_ai&language=en-US`，`QWEN_API_VALID`40公开articles；原只看extra.date未命中结论已撤，root发现qwen-image-3.0内嵌datePublished/Modified及可见title-date为Jul16T10+08，与extra Jul21T14+08冲突。本日40项内嵌datePublished逐字段再核仅此Jul16cue，作者/root完整可见核心已读：4.5k输入/10px/12语言及质性demo、联网功能说明，无模型/训练/生成/检索机制、可比评价或执行兼容改变，贡献前N；不因release能力数字造VersionFact候选。错误type=research空响应不采用。 | 已检查当前公开API目标片；保字段冲突不为已排除项追日期，不把旧页/API0授本日零；不扩40篇全文。 |
| SRC-DEEPSEEK | `DEEPSEEK`研究菜单及官方`DEEPSEEK_GITHUB`47repos按created一次完整页，无Jul16新repo；主站入口→`DEEPSEEK_CHANGELOG`实际dates含Jul31→Apr24的窗口上下界，无Jul16发布；`/news/`误落API首页未作news覆盖。 | 当前官方model/release目录有界已核；不逐普通PR或全版本，不授未披露事件0。 |
| SRC-MOONSHOT | 旧platform blog仅至2025，`MOONSHOT_RESEARCH`误落Kimi应用壳未授零；`MOONSHOT_CORPORATE`真实企业页→`KIMI_BLOG`全部研究卡有Jul16 KimiK3与PerceptionBench，`KIMI_K3/PERCEPTION_BENCH`核心说明及exact href/date已root R2核。 | 已检查；当窗2家族，非旧平台0；标准必要/Books分开处理。 |
| SRC-TENCENT-HUNYUAN | 既有CUA平台Stop仍未解除：原限制发生时最后确认URL为Safari误入Google搜索，paste正确入口后尚未确认新URL就被工具停止；不能称Hunyuan材料违规。本轮不重试、换浏览器/reader或用API绕行此受限会话。 | 受阻；仅该research历史日片精确隔离，待限制解除/合法继续条件再定点恢复，不授零事件。 |
| SRC-ZAI | `ZAI`官方Research首查，当前15卡从Aug26/Aug14→Jun16→更早至Dec2025，时间排序已越过Jul16，无该日卡；当前payload无目标日期。 | 已检查当前Research公开目录；不扫全部repo/release。 |
| SRC-BYTEDANCE-SEED | `SEED`Research/Blog5卡Jul20→Jul07；`SEED_PAPERS`正式publication页1=20/247，Oct25→May26，Jul23→Jul06跨过目标日，已到May为停止点；不把247篇/13pages变待办。 | 已检查当前目标日期范围，无Jul16card；Science题名不入准入池。 |
| SRC-BAIDU-ERNIE | `ERNIE`旧blog重定向新home，跟到`ERNIE_RESEARCH`当前18cards，Nov05→May09跨过目标日并达2025Jun，未见Jul16；`View more`是页面load下界已更早，不用首页替代Research。 | 已检查当前公开Research目标日，无入选。 |
| SRC-XIAOMI-MIMO | `MIMO`主页8paper+15可见blog；当前route data识别16`/blog/`路径（含重复旧Flash页面，不计16事件），本日全部wrapper与9非Scienceiframe原件已恢复。唯一newV2.6另由`MIMO_V26`→`MIMO_V26_ARTICLE`核September22；其余dates为2025Dec或2026Mar/Apr/May/June/Sep，无Jul16新发布；ASR/TTS仅标April2026，不补造日。`MIMO_INFERENCE`May30早blog与13095已有事件关系仅去重，不重旧候选。 | 已检查当前paper/blog公开列表及必要iframe；不下载音频/video/模型，不把无日期旧Flash wrapper授Jul16事件。 |
| SRC-MINIMAX | `MINIMAX`英15/`MINIMAX_CN`中16公开research cards，Jul31→Jun09跨过目标日，无Jul16；`MINIMAX_AGENT`旧agent techblog入口现重定向CodeResearch，当前最早Sep19，无可确认Jul16旧Agent目录快照。 | 主research两语已核；旧AgentTechBlog历史Jul16片段受阻隔离，不能由新目录最早Sep19推旧时无研究。 |
| SRC-ARXIV | 本日同DOI registered窗口FULL两页1057身份；12分类crosslist并集404title仅NAV；已按MODEL/多模态/训练/系统/Agent同义主题本地查询原始title+AB导航（147/64/99/72/196，union316有重叠，不是316贡献），再用官方12月列表相关title作新命名有界补检。有界题摘发现实际停止；原18DUP、早段12DATE资格与当前确定窗事件分开。92主批目标ABS身份/v1/公告组合经root R20实核，实际后版摘要污染的17项语义纠偏/N13有限恢复经R22/R23通过。 | 仅5具名first关系/12跨日公告资格缺口隔离，当前可推进86arxiv事件（另Kimi2）；不能借公告组合授全球first，也不把这些缺额授零。候选仍需普通必要/Books，不再扩1057/404/316逐项AB或全文配额，不授全部学科/所有历史修订召回。 |

按需仅具名触发：13172 ICAART早会议稿、13069 ICLR workshop，分别只恢复identity/body/date与当前增量关系，不扫整届会议；其他按需来源未触发，每周源未扫描。

## 日期组合原字段集中定位（92个主批潜候选，非最终分母）

本表是本日原件字段的定位，不新增评分账本。exact-v1 ABS 的citation_arxiv_id与submission-history v1时间逐项对同DOI登记核：全部相符，client=arxiv.content、publisher=arXiv、state=findable；组合下界均Jul16T00:00Z，上界见registered，整区间Jul16 BJT。当前ABS核心未见撤回信号；后续v2等非默认审阅对象，正文实际早稿线索仍另行限定，不由本表机器通过替代。ABS原件路径统一`SUP_RAW_ABS_<ID>_20261114.json`；DC位置是text内JSON，0-based。

| ID | exact-v1 Submitted UTC | registered UTC | DC定位 | 具名早发表/正文关系 |
| --- | --- | --- | --- | --- |
| 13154 | 2026-07-14T18:04:58Z | 2026-07-16T02:09:19Z | P1[280] | 当前核心无具名早正文冲突 |
| 13158 | 2026-07-14T18:07:18Z | 2026-07-16T02:09:24Z | P1[966] | 当前核心无具名早正文冲突 |
| 13162 | 2026-07-14T18:10:20Z | 2026-07-16T02:09:29Z | P1[279] | 当前核心无具名早正文冲突 |
| 13172 | 2026-07-14T18:22:14Z | 2026-07-16T02:09:42Z | P1[957] | ICAART已知extended早稿，有限新增关系待核 |
| 13188 | 2026-07-14T18:39:29Z | 2026-07-16T02:10:03Z | P1[942] | 当前核心无具名早正文冲突 |
| 13192 | 2026-07-14T18:45:04Z | 2026-07-16T02:10:08Z | P1[938] | 当前核心无具名早正文冲突 |
| 13234 | 2026-07-14T19:53:09Z | 2026-07-16T02:11:03Z | P1[906] | 当前核心无具名早正文冲突 |
| 13245 | 2026-07-14T20:14:50Z | 2026-07-16T02:11:18Z | P1[111] | 当前核心无具名早正文冲突 |
| 13246 | 2026-07-14T20:21:38Z | 2026-07-16T02:11:19Z | P1[199] | 当前核心无具名早正文冲突 |
| 13285 | 2026-07-14T21:39:55Z | 2026-07-16T02:12:10Z | P1[870] | 当前核心无具名早正文冲突 |
| 13298 | 2026-07-14T22:09:48Z | 2026-07-16T02:12:27Z | P1[11] | 当前核心无具名早正文冲突 |
| 13303 | 2026-07-14T22:12:14Z | 2026-07-16T02:12:35Z | P1[276] | 当前核心无具名早正文冲突 |
| 13305 | 2026-07-14T22:15:50Z | 2026-07-16T02:12:37Z | P1[859] | 当前核心无具名早正文冲突 |
| 13315 | 2026-07-14T22:38:39Z | 2026-07-16T02:12:51Z | P1[239] | 当前核心无具名早正文冲突 |
| 13319 | 2026-07-14T22:59:40Z | 2026-07-16T02:12:57Z | P1[72] | 当前核心无具名早正文冲突 |
| 13336 | 2026-07-14T23:50:57Z | 2026-07-16T02:13:18Z | P1[836] | 当前核心无具名早正文冲突 |
| 13346 | 2026-07-15T00:11:42Z | 2026-07-16T02:13:32Z | P1[18] | ICML workshop早会，exact关系待核 |
| 13347 | 2026-07-15T00:14:31Z | 2026-07-16T02:13:33Z | P1[275] | 当前核心无具名早正文冲突 |
| 13380 | 2026-07-15T02:18:23Z | 2026-07-16T02:14:17Z | P1[805] | 当前核心无具名早正文冲突 |
| 13394 | 2026-07-15T02:43:16Z | 2026-07-16T02:14:35Z | P1[793] | 当前核心无具名早正文冲突 |
| 13395 | 2026-07-15T02:43:34Z | 2026-07-16T02:14:36Z | P1[792] | 当前核心无具名早正文冲突 |
| 13396 | 2026-07-15T02:49:05Z | 2026-07-16T02:14:38Z | P1[151] | 当前核心无具名早正文冲突 |
| 13410 | 2026-07-15T03:20:53Z | 2026-07-16T02:14:56Z | P1[136] | 当前核心无具名早正文冲突 |
| 13423 | 2026-07-15T03:52:06Z | 2026-07-16T02:15:13Z | P1[769] | 当前核心无具名早正文冲突 |
| 13425 | 2026-07-15T04:03:24Z | 2026-07-16T02:15:15Z | P1[767] | 当前核心无具名早正文冲突 |
| 13429 | 2026-07-15T04:13:54Z | 2026-07-16T02:15:22Z | P1[36] | 当前核心无具名早正文冲突 |
| 13432 | 2026-07-15T04:31:20Z | 2026-07-16T02:15:26Z | P1[763] | ICML正文公开先后待核 |
| 13437 | 2026-07-15T04:40:36Z | 2026-07-16T02:15:33Z | P1[758] | 当前核心无具名早正文冲突 |
| 13454 | 2026-07-15T05:27:37Z | 2026-07-16T02:15:55Z | P1[214] | 当前核心无具名早正文冲突 |
| 13455 | 2026-07-15T05:29:53Z | 2026-07-16T02:15:57Z | P1[22] | 当前核心无具名早正文冲突 |
| 13460 | 2026-07-15T05:44:10Z | 2026-07-16T02:16:03Z | P1[17] | 当前核心无具名早正文冲突 |
| 13461 | 2026-07-15T05:46:34Z | 2026-07-16T02:16:04Z | P1[741] | 当前核心无具名早正文冲突 |
| 13465 | 2026-07-15T05:53:27Z | 2026-07-16T02:16:10Z | P1[737] | 当前核心无具名早正文冲突 |
| 13468 | 2026-07-15T05:56:34Z | 2026-07-16T02:16:14Z | P1[183] | ICML正文公开先后待核 |
| 13477 | 2026-07-15T06:10:53Z | 2026-07-16T02:16:25Z | P1[728] | 当前核心无具名早正文冲突 |
| 13491 | 2026-07-15T06:37:05Z | 2026-07-16T02:16:44Z | P1[185] | 当前核心无具名早正文冲突 |
| 13498 | 2026-07-15T06:52:58Z | 2026-07-16T02:16:53Z | P1[34] | 当前核心无具名早正文冲突 |
| 13500 | 2026-07-15T06:55:08Z | 2026-07-16T02:16:55Z | P1[713] | 当前核心无具名早正文冲突 |
| 13501 | 2026-07-15T06:55:28Z | 2026-07-16T02:16:57Z | P1[296] | 当前核心无具名早正文冲突 |
| 13511 | 2026-07-15T07:04:32Z | 2026-07-16T02:17:10Z | P1[704] | 当前核心无具名早正文冲突 |
| 13522 | 2026-07-15T07:21:00Z | 2026-07-16T02:17:25Z | P1[699] | 当前核心无具名早正文冲突 |
| 13527 | 2026-07-15T07:26:05Z | 2026-07-16T02:17:31Z | P1[694] | 当前核心无具名早正文冲突 |
| 13539 | 2026-07-15T07:42:47Z | 2026-07-16T02:17:47Z | P1[685] | 当前核心无具名早正文冲突 |
| 13541 | 2026-07-15T07:44:14Z | 2026-07-16T02:17:49Z | P1[683] | 当前核心无具名早正文冲突 |
| 13548 | 2026-07-15T07:54:46Z | 2026-07-16T02:17:59Z | P1[53] | 当前核心无具名早正文冲突 |
| 13563 | 2026-07-15T08:04:46Z | 2026-07-16T02:18:19Z | P1[669] | 当前核心无具名早正文冲突 |
| 13565 | 2026-07-15T08:05:00Z | 2026-07-16T02:18:21Z | P1[667] | 当前核心无具名早正文冲突 |
| 13568 | 2026-07-15T08:06:59Z | 2026-07-16T02:18:25Z | P1[664] | 当前核心无具名早正文冲突 |
| 13579 | 2026-07-15T08:22:52Z | 2026-07-16T02:18:40Z | P1[657] | ScienceRobotics同DOI官方published/print=Jul15，root R19窗外通过；不为日期字段追时分秒 |
| 13586 | 2026-07-15T08:27:07Z | 2026-07-16T02:18:49Z | P1[259] | 当前核心无具名早正文冲突 |
| 13594 | 2026-07-15T08:38:16Z | 2026-07-16T02:18:59Z | P1[85] | 当前核心无具名早正文冲突 |
| 13596 | 2026-07-15T08:39:10Z | 2026-07-16T02:19:02Z | P1[142] | 当前核心无具名早正文冲突 |
| 13597 | 2026-07-15T08:45:15Z | 2026-07-16T02:19:04Z | P1[47] | 当前核心无具名早正文冲突 |
| 13605 | 2026-07-15T08:53:30Z | 2026-07-16T02:19:14Z | P1[640] | 当前核心无具名早正文冲突 |
| 13612 | 2026-07-15T08:59:36Z | 2026-07-16T02:19:24Z | P1[634] | 当前核心无具名早正文冲突 |
| 13618 | 2026-07-15T09:08:27Z | 2026-07-16T02:19:31Z | P1[629] | 当前核心无具名早正文冲突 |
| 13621 | 2026-07-15T09:09:25Z | 2026-07-16T02:19:35Z | P1[627] | 当前核心无具名早正文冲突 |
| 13631 | 2026-07-15T09:25:49Z | 2026-07-16T02:19:48Z | P1[620] | HiLD@ICML早稿关系待核 |
| 13643 | 2026-07-15T09:39:32Z | 2026-07-16T02:20:03Z | P1[611] | 当前核心无具名早正文冲突 |
| 13647 | 2026-07-15T09:47:26Z | 2026-07-16T02:20:08Z | P1[607] | 当前核心无具名早正文冲突 |
| 13649 | 2026-07-15T09:49:48Z | 2026-07-16T02:20:11Z | P1[606] | AICAS官方Sep16–18，不由接受推早正文 |
| 13653 | 2026-07-15T09:55:45Z | 2026-07-16T02:20:16Z | P1[218] | 当前核心无具名早正文冲突 |
| 13660 | 2026-07-15T10:05:53Z | 2026-07-16T02:20:25Z | P1[598] | 当前核心无具名早正文冲突 |
| 13661 | 2026-07-15T10:06:39Z | 2026-07-16T02:20:27Z | P1[178] | 当前核心无具名早正文冲突 |
| 13683 | 2026-07-15T10:26:26Z | 2026-07-16T02:20:56Z | P1[200] | 当前核心无具名早正文冲突 |
| 13685 | 2026-07-15T10:27:52Z | 2026-07-16T02:20:58Z | P1[579] | 当前核心无具名早正文冲突 |
| 13707 | 2026-07-15T11:12:54Z | 2026-07-16T02:21:26Z | P1[291] | 当前核心无具名早正文冲突 |
| 13712 | 2026-07-15T11:28:27Z | 2026-07-16T02:21:33Z | P1[559] | 当前核心无具名早正文冲突 |
| 13718 | 2026-07-15T11:36:22Z | 2026-07-16T02:21:41Z | P1[71] | 当前核心无具名早正文冲突 |
| 13728 | 2026-07-15T11:42:07Z | 2026-07-16T02:21:54Z | P1[546] | 当前核心无具名早正文冲突 |
| 13731 | 2026-07-15T11:45:31Z | 2026-07-16T02:21:58Z | P1[103] | 当前核心无具名早正文冲突 |
| 13749 | 2026-07-15T12:04:43Z | 2026-07-16T02:22:21Z | P1[536] | 当前核心无具名早正文冲突 |
| 13770 | 2026-07-15T12:31:19Z | 2026-07-16T02:22:49Z | P1[522] | 当前核心无具名早正文冲突 |
| 13805 | 2026-07-15T13:11:06Z | 2026-07-16T02:23:35Z | P1[288] | 当前核心无具名早正文冲突 |
| 13818 | 2026-07-15T13:25:52Z | 2026-07-16T02:23:51Z | P1[489] | 当前核心无具名早正文冲突 |
| 13841 | 2026-07-15T13:48:05Z | 2026-07-16T02:24:21Z | P1[476] | 当前核心无具名早正文冲突 |
| 13854 | 2026-07-15T14:01:48Z | 2026-07-16T02:24:38Z | P1[161] | 当前核心无具名早正文冲突 |
| 13884 | 2026-07-15T14:33:15Z | 2026-07-16T02:25:16Z | P1[41] | 当前核心无具名早正文冲突 |
| 13898 | 2026-07-15T14:40:59Z | 2026-07-16T02:25:34Z | P1[436] | 当前核心无具名早正文冲突 |
| 13918 | 2026-07-15T14:58:37Z | 2026-07-16T02:25:59Z | P1[50] | 当前核心无具名早正文冲突 |
| 13920 | 2026-07-15T14:59:29Z | 2026-07-16T02:26:02Z | P1[1] | 当前核心无具名早正文冲突 |
| 13926 | 2026-07-15T15:07:02Z | 2026-07-16T02:26:09Z | P1[421] | 当前核心无具名早正文冲突 |
| 13931 | 2026-07-15T15:13:02Z | 2026-07-16T02:26:16Z | P1[416] | 当前核心无具名早正文冲突 |
| 13935 | 2026-07-15T15:17:53Z | 2026-07-16T02:26:21Z | P1[210] | 当前核心无具名早正文冲突 |
| 13960 | 2026-07-15T15:46:42Z | 2026-07-16T02:26:54Z | P1[268] | 当前核心无具名早正文冲突 |
| 13967 | 2026-07-15T15:53:40Z | 2026-07-16T02:27:03Z | P1[392] | 当前核心无具名早正文冲突 |
| 13978 | 2026-07-15T16:03:55Z | 2026-07-16T02:27:17Z | P1[386] | 当前核心无具名早正文冲突 |
| 14005 | 2026-07-15T16:36:33Z | 2026-07-16T02:27:52Z | P1[364] | 当前核心无具名早正文冲突 |
| 14018 | 2026-07-15T16:50:43Z | 2026-07-16T02:28:10Z | P1[354] | 当前核心无具名早正文冲突 |
| 14051 | 2026-07-15T17:21:43Z | 2026-07-16T02:28:52Z | P1[329] | 当前核心无具名早正文冲突 |
| 14081 | 2026-07-15T17:56:11Z | 2026-07-16T02:29:30Z | P1[87] | UAI官方Aug17–21，具名preliminary关系有限核 |
| 14088 | 2026-07-15T17:59:23Z | 2026-07-16T02:29:39Z | P1[146] | 当前核心无具名早正文冲突 |

## 日期恢复的当前有限停止域（交root资格复核，不代独立通过）

- 全2026既有Daily只窄读候选表作92主批exact-ID/normalized-title及Kimi两官方URL/title去重，除本日已融合5外未见同ID/同题/同官方URL候选；原18DUP另保。具名早稿的同event关系不靠这个ID检查自动消失。
- 13579同DOI Crossref `message.title`与ABS一致，`published`/`published-print`都为2026-07-15，按官方日精度判本窗外，root R19通过；created Jul15T18:00:02Z不是公开时刻，也不将日期字段强造跨BJT区间。
- 13172已对exact-v1 Intro/footnote与旧publisher完整AB有限核：DROPJ核心链相同、大量图表reproduced/adapted，当前无可分开的新机制；但旧publisher当前citation_publication_date=Nov13、Crossref仅2026年，ICAART入口本次500，会议held/presented不证明早正文公开。现只能保早核心关系/日期资格缺口，不能直接去重本窗first或称已有效审阅。无全旧PDF/全部版本待办。
- 13346/13432/13468/13631具名ICML/Workshop线索：官方ICML dates为Jul6–11；13432/13468 official poster精确title/author与PMLR同正文AB相符，但PMLR306卷官方页面实际Published Sep29，不把会议日期当正文first。OpenReview四exact forum（另含13069）的本日原件/独立web打开均到browser verification，api2原件403；未解决验证/登录。13346/13631 exact-v1 HTML只限早稿关系目标段恢复，不开长Methods。实际早正文资格仍待本批有限核；不是待全会论文。
- 13649 AICAS官方dates Sep16–18、proceedings Sept15，14081 UAI官方Aug17–21；接受/具名preliminary并非本窗前正文证据，不凭未来会议名排除当前v1，也不臆造所有外站渠道。
- 早段12 exact-v1 ABS当前history均保较早Submitted；官方固定公告lower至同DOI registered upper确实跨日，不能用Updated v1或created改名公告日，也不截取Jul16。官方advanced search同起终日先返回form error，本日修正到Jul16→Jul17的`DATE_SEARCH_RECOVERY`200但无结果；form说明announced_date_first只按v1公告年/月，不是日公告oracle，因此该空不判窗外/零事件。本轮未从已公开入口恢复这12个exact公告日。以下是原字段与最早界，不是授予其Jul16候选资格。

| ID | v1 Submitted UTC | 最早可公告界UTC | registered上界UTC | DC位置 |
| --- | --- | --- | --- | --- |
| 13046 | 2026-06-17T01:03:26Z | 2026-06-18T00:00:00Z | 2026-07-16T02:06:59Z | P2[48] |
| 13047 | 2026-06-19T19:07:38Z | 2026-06-23T00:00:00Z | 2026-07-16T02:07:00Z | P2[47] |
| 13048 | 2026-06-27T08:18:09Z | 2026-06-30T00:00:00Z | 2026-07-16T02:07:02Z | P2[46] |
| 13051 | 2026-07-01T22:24:57Z | 2026-07-03T00:00:00Z | 2026-07-16T02:07:06Z | P2[44] |
| 13056 | 2026-07-05T09:15:35Z | 2026-07-07T00:00:00Z | 2026-07-16T02:07:12Z | P2[40] |
| 13059 | 2026-07-06T15:46:30Z | 2026-07-07T00:00:00Z | 2026-07-16T02:07:16Z | P2[37] |
| 13069 | 2026-07-11T01:32:22Z | 2026-07-14T00:00:00Z | 2026-07-16T02:07:30Z | P2[28] |
| 13070 | 2026-07-11T06:06:34Z | 2026-07-14T00:00:00Z | 2026-07-16T02:07:31Z | P1[246] |
| 13075 | 2026-07-12T20:37:19Z | 2026-07-14T00:00:00Z | 2026-07-16T02:07:37Z | P1[113] |
| 13085 | 2026-07-13T13:31:46Z | 2026-07-14T00:00:00Z | 2026-07-16T02:07:50Z | P2[20] |
| 13092 | 2026-07-14T00:16:28Z | 2026-07-15T00:00:00Z | 2026-07-16T02:07:59Z | P2[14] |
| 13099 | 2026-07-14T06:18:05Z | 2026-07-15T00:00:00Z | 2026-07-16T02:08:08Z | P2[8] |

## 实际版本污染定位与目标v1准入纠偏（当前权威补正）

root发现13346的DataCite发现摘要实际为后来PRISM，而目标ABS/HTML v1是The Refusal Residue。暂停大表融合，只对已存92目标ABS完整题摘与两DC原件机械比对，定位文件`SUP_AB_VERSION_DIFF_20261114.json`：59摘要规范化后exact、33非exact、6题名不同。相似度只是导航，不替语义判；16项非exact只是URL在ABS显示this-http(s)-URL、Greek/TeX或空格差异（13188/13305/13380/13394/13461/13491/13511/13527/13568/13586/13594/13653/13660/13841/13918/13967），这些无新增语义影响，保已验层。

另17项目标v1完整题摘已实际重新读（13346由root独立负责）。root随后亦直接完整读其余16目标v1题摘并消息校准下表，canonical待其写；下面仅用本日`SUP_RAW_ABS_<ID>_20261114.json`的citation_title/abstract，不用DC现摘要倒灌。B–H/尾批旧措辞保留作纠偏历史，**冲突以此目标v1补正为准**；原12/整个旧§4不动。14081真实单组件reach改1，不按工作量或版本变化统一降分；其他准入有效层复用。

| ID | 目标v1实际增量与相对DC变化 | 纠偏路由 |
| --- | --- | --- |
| 13245 | v1已有task heatmap、dormant anchors、query触发caption/functional inference与JITOMA-Bench；DC改写bounded-active/代价说明，lazy-core未变。已准备必要直接来自exact-v1 HTML。 | P6(2+2+2)保，标准；不采用普遍saturation因果/总memory常数/全baseline净速 |
| 13319 | v1 history-conditioned adaptation把recent state-action压context token，再用有限real data/targeted system-id synthetic rollouts，在三terrain/未见cart/MPC特定高速验证generalist specialization；DC后来FiLM/transformer FKD命名不先采用。 | P5(2+1+2)保，标准核context/data配比增量 |
| 13346 | v1 The Refusal Residue的13model/两natural-faker、LOQO per-fold probing及steering-null，非DC后来PRISM/factorial。 | 由root有限处理固定May08 README/实际早正文/新旧claims，不据repo创建直接去重 |
| 13347 | v1题名Evaluation Ability Does Not Imply Optimization Utility。only beat-random selection依earliest-iteration tie rule，结构保护减少loss-tail不增效/2×2不稳；不采用后版‘所有policy不胜firstoutput’那个精确主张。 | P5(2+1+2)保：candidate/selection/target-preservation分责；限v1两个table数据 |
| 13396 | v1已有session reliability换组、paired no-shift/branched schedule、post-shift joint routing accuracy与set-framing差异。 | P5(2+1+2)保，不替换v1指标口径 |
| 13410 | v1题名Ego-Dynamics-Augmented World Model for Autonomous Driving with Zero-Shot Cross-Chassis Adaptation。ego/scene混杂、physics-informed history context条件Transformer WM prior/posterior、imagined context同步与entropy/KL分析；DC后来强调fleet/ODE，v1 AB不先采用ODE。 | P6(2+2+2)保，仅ego-motion分解/局部适配，非真实chassis保证 |
| 13429 | v1已有frozen-layer anchoring与同robot observation motion-direction语言/action对齐；实机xArm7/两VLA28→54、37→60是v1人口，不拿DC八settings回填。 | P6(2+2+2)保，标准核表示/label对齐 |
| 13501 | v1方法/题名LAPO，DC改LOTAPO；DELETE turn+observation、gold answer likelihood attribution、sign-consistency gate与七QA局部比较同机制。 | P6(2+2+2)保，只用LAPO名，非真实干预因果 |
| 13548 | v1 structured multiagent RCA、给定gold cause的reverse reasoner分ReasoningGap/DataAmbiguity、规则挖掘与‘完美evidence仍受model reasoning限制’归因。撤后版固定offline evidence同arms/heldoutcloudbed/label-schema control依据。 | root重校P5(2+1+2)：数据/流程vs模型reasoning瓶颈是可证伪设计归因；标准仅label-conditioned audit与对应主对照支持度，不全RCA/整篇 |
| 13596 | v1已有8models/13600sessions、severity×dialogic format与intimate-partner domain反差；DC减弱jointly-gated措辞，role/affordance误归因观察仍在。 | P5(2+1+2)保，不由domain差异证明alignment因果/通用mitigation |
| 13683 | v1题名Self-Evolving Agent Harnesses via Gated Semantic Quality-Diversity，WHERE×WHY archive/GSME、deterministic measurement/significance、sealedtest与pathology-dependent patch；非后来HarnessBank命名/5.1–15.4数字。 | P6(2+2+2)保；标准只v1 diagnose-v-credit与archive合同，trustworthy-by-construction需核 |
| 13718 | v1 AB为21proposal taxonomy/五commercial UI→policy→enforcement gaps；v1 §4.3/5具名May/Jun失配已root R13直读，不依更短DC措辞。 | P5(2+2+1)保；标准只visible behavior/version边界 |
| 13731 | v1仍state-conditioned gated cross-attention/refinement，负消融gain归gated residual非difference bias，navigation好/manipulation-puzzle持平或退；撤后来closed-gate identity/postnorm theorem/修复。 | P5(2+1+2)保，标准只v1新refinement/负归因，不预读后版proof |
| 13884 | v1题名Experience Memory Graph: One-Shot Error Correction for Agents，failed/expert action graphs匹配出common subgraph/edit paths、intra/cross-task memory、test-time单次loop-free指导已在v1；DC换题名/基线叙述。 | P5(2+1+2)保；一般Agent机制/ALFWorld，不扩ScienceWorld应用，loopfree非一次成功保证 |
| 13920 | v1已有synthetic retrieval控trust/relevance/factuality频率、HotpotQA/BrowseCompPlus的parametric-v-retrieved conflict与outcome测量；DC更细caution/cost/五类词不先当v1 AB已核。 | P6(2+2+2)保，仅v1定义的评价合同/局部反侧 |
| 14081 | v1仅线性独立源的W2-Gaussian contrast最大化、gradient OT-ICA与模拟；撤DC后加separation margin、√N/variance/atom exact等统计结论及跨域说明。 | root按真实单组件reach纠为P5(2+1+2)，标准只v1命题假设；不EEG/因果应用/LLM、不预读后版统计理论 |
| 14088 | v1已有frozen VFM multiscale、1D self-attention projector、连续/多码本离散latent、local-global teacher alignment/无KL与UCF/2B局部比较。 | P6(2+2+2)保，标准只v1完整codec/训练比较，不借后版数字 |

## 同一版本错误影响的有限贡献前N恢复

依root明确授权，只对本日已完整题摘审过、主线范围内且DC明确有later Submitted版本的13个N取目标v1 ABS，全部200；未扩404/316 NAV、范围外title-N、无后版N或完整版本。初批13189/13035/13062复用root实际v1题摘，不重复请求。原件统一`SUP_RAW_ABS_<ID>_20261114.json`，各目标v1完整题摘已实际读并与DC对应题摘定位。

- 6项摘要规范化exact：13408、13431、13705、13735、13899、13079，复用原N理由，无新的Methods/日期待办。
- 7项非exact：13292、13393、14047、13304、13318、13049、13125。13292/13318只是URL占位格式；14047仍是retry-budget/self-reset/verification与persistent correction应用，微调措辞不形成新机制；13049 v1实际DOBOT7场景及PiPER10bugs，而非后来12scenarios合计，profile builder/debugger同流程，原N不依人数/指标故不变。13125 v1家族Base/Turbo/Edit/EditTurbo、understanding/data/train pipeline与agentic scaling组合，未披露新unified-generation机制或兼容合同，N不变。13393 v1仍明说无单组件新颖、test-oracle/implementation-bias/roofline的synthesis与singleGEMM audio例，原排除不借后来版本而变。
- **13304需重新语义校准**：v1完整题摘与后来显著不同，题名`Where Does the Noise Come From? A Variance-Components Decomposition of Non-Determinism in LLM Brand Answers`。其实际增量主张为crossed random-effects/Gtheory分resampling/paraphrase/model/language与decision-study预算分配；12933responses/20brands/8languages/3models、language26.5% vsbrand1.5%、第五次repeat后marginal.0003，结果建议分散language/model而非同prompt反复。后来摘要的classifier未targetbrand等限制不能倒称v1 AB已明确。作者目标v1仍拟N：现成variance-components/预算原则在品牌sentiment指标的应用，未给新模型评价机制或超出该task的可迁移成立条件；不借成熟‘variance×instrument’原则强收。因v1确有具体measurement/预算命题，已将该完整AB交root实际重校，不先读全文或按机械差异收/排。该N最终状态以root校准为准。

root R23已实际完整读7个非exact目标v1题摘，N13有限恢复通过，13304仍前N但撤后来classifier理由，止于v1既有Gtheory/品牌sentiment的本地预算结果。此子集收口，不再读Methods/全部版本。这次只修实际共同错误的受影响集合，不倒改原12/其他日/已过必要与POST；Source仍以全部真实范围/精确资格停点独立验收，不由13次请求成功自动通过。
