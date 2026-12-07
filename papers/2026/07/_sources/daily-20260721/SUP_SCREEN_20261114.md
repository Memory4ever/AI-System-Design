# Jul21 遗漏补查筛选与采用记录

## 当前唯一 family 分流（2026-11-14，最终准入冻结）

对本日102个完整AB身份一次去重计数：日期合格且已获准入77；G0（最后4项root R41均准入P5）；必要跨日日期隔离2（15286/15295）；明确N19；窗前已见正文/正式原稿4（15330/15299/15495/15697）。合计102，不把重复批表再相加；窗前精确身份关系已由root R46核，非称旧日已审。已知同事件DUP5（15456/15621/15899/16100/16184）在102切片之外，另记不重复；两个官方新增家族另计，因此最终新增79（77 arxiv+2官方）。旧12完整候选另列且不改，未加进102或79。当前79作者实际处置为2I/2NC/74Only/1H；DDR-SR中心推理GT依赖争议保准入评分、隔离不采用，不因结论不成立删池。新行16062/15778清除HTML标题混入的Thanks脚注，实际标题与精确v1 §4同。

当前N19为15416/15367/15282/16066/15951/16175/15766/15942/15794/15768/15313/15550/15487/15469/15865/15758/15715/15845/15281。原拟P/G/N轨迹保留下表，不按工作量回退。日期不影响明确N者不另建立日期请求。

15697 SpeechGuard窗前cue：v1首标题脚注自明IEEE IJCNN2024 author-accepted manuscript并给DOI10.1109/IJCNN60899.2024.10650300；本日IEEE的Crossref原记录（SUP_RAW_SPEECHGUARD_DATE_20261114_0.json）同title/publisher IEEE、published-print2024-06-30、DOI记录created2024-09-09，均早于本窗。它证明具体此前已正式公开而非全球first精确日；本次无重要修订cue，不把2026 arxiv登记当首次，不评分/Methods，不声称2024研究已完成。

窗口：Jul20 北京时间自然日。作者 jul21_supp_author_nov14；root 是唯一非作者。
原件：`SUP_RAW_BATCH1_20261114_7.json` 为 DataCite arxiv.content registered 本日切片，914 记录/1页；仅作为宽导航和组合日期上界，绝非 914 项题摘/Methods 队列。
题摘初读来源为该原件当前元数据；进入证据采用前恢复精确 v1，摘要版本变化不静默回填历史。

## 首批准入校准请求（作者判断，尚非独核通过）

| 身份 | 判断与具体增量 | 日期、评分与下一步 |
| --- | --- | --- |
| [Seed Audio 1.0](https://seed.bytedance.com/en/blog/from-speech-to-audio-creation-introducing-the-seed-audio-1-0-audio-creation-model) | P：独立speech/SFX/ambience拼装→LM scene controls与diffusion acoustic latent联动→重审语义/声学接口与dialogue timing边界；不是以宣传MOS作收益归因 | 正文Date Jul20；2+1+2=5，标准必要核心/评价/限制已读，Books待比较 |
| [16100 GPU Collectives](https://arxiv.org/abs/2607.16100) | P：小消息decode critical path不能用带宽目标替代延迟→barrier-free symmetric memory/multicast与device API→重审collective同步与latency floor | v1 Jul17 16:36Z，registered Jul20 02:17Z；联合区间同Jul20，2+2+2=6标准 |
| [15810 QUADS](https://arxiv.org/abs/2607.15810) | P：BF16 trainer/NVFP4 rollout约150step崩溃→激活误差主导、weight-only trainer fakequant与rollout residual activation compensation分责→修正仅权重对齐充分的判断 | v1 Jul17 10:21Z，registered Jul20 02:10Z，2+2+2=6；具体反证采用域加深，不全文/全版本 |
| [16184 PagedWeight](https://arxiv.org/abs/2607.16184) | P：expert weights与KV竞争显存→runtime quality-aware quantization动态分配weight/KV容量→重审固定权重精度的memory admission选择 | v1 Jul17 17:58Z，registered Jul20 02:18Z，2+2+2=6标准 |
| [15525 KAN Small LMs](https://arxiv.org/abs/2607.15525) | P：KAN可解释性与FFN替代收益常混同→grid2可压缩不普适、匹配强MLP/多seed下无一致quality/latency优势→重审可审计接口与性能优势的独立验收 | v1 Jul17 00:22Z，registered Jul20 02:04Z；2+1+2=5，负结果不因小模型而N |
| [15449 RG Attention](https://arxiv.org/abs/2607.15449) | P：attention优劣被当架构固有属性→受控Markov相关长度切换relevance/decay spectrum→重审数据谱与context mixing有效条件 | v1 Jul16 20:42Z，registered Jul20 02:02Z；2+1+2=5，理论假设/局部实验必要核 |
| [15388 Precise but Uncoupled](https://arxiv.org/abs/2607.15388) | P：reviewer精度常代替闭环修复质量→matched actors下detect/uptake分离，强制ack反降、context guidance部分修复→重审critique状态传递与协议验收 | v1 Jul16 18:38Z，registered Jul20 02:01Z；2+1+2=5标准；math任务是Agent协议反证，不是科学应用 |
| [16097 Reasoning pretraining→RL](https://arxiv.org/abs/2607.16097) | P：分开看预训练与RL compute→受控chess/1B数学显示pretraining loss预测RL回报、难题激活低概率动作→重审两阶段预算接口；具体结论须精确v1核 | v1 Jul17 16:31Z，registered Jul20 02:16Z，2+2+2=6 |
| [15593 MCP Gateway](https://arxiv.org/abs/2607.15593) | P：直连MCP使工具上下文/协议兼容/session affinity耦合客户端→gateway hybrid retrieval与session routing→重审工具目录与会话状态边界 | v1 Jul17 03:40Z，registered Jul20 02:06Z；2+2+2=6；元数据v2，采用须v1 |
| [15330 Xiaomi Robotics](https://arxiv.org/abs/2607.15330) | P：UMI轨迹与embodiment imperative任务存在conditioning gap→state-transition auto-labeling预训后对齐→重审action语义/数据规模与跨embodiment接口 | v1 Jul16 16:02Z早于当日14ET cutoff，最早Jul17 BJT但registered Jul20；联合跨日，必要公开日期待原始公告，不先列确定候选 |
| [15295 AV-JEPA](https://arxiv.org/abs/2607.15295) | P：多模态alignment常靠EMA/decoder/negatives→early fusion+modality dropout+SIGReg→重审非对比latent objective的实现条件 | v1 Jul01 13:50Z与registered Jul20跨日；必要first日期待恢复 |
| [15416 Mammography dataset-origin](https://arxiv.org/abs/2607.15416) | N：完整AB确为特定乳腺影像数据池化/来源预测，未提出模型系统通用机制；不借Ch27/66再引暂缓域，负结果仍保留原文身份 | 不评分；其贡献明确不入，无撤回/纠错信号，日期不影响N，无额外日期请求 |

日期组合按当前研究合同：Submitted唯一v1给最早常规公告界、arxiv.content findable registered结合发号规则给最晚界；Updated只保留原字段，不改名为公告时间。早于Jul16 18:00Z提交者不能机械套本日。

## 有效同事件去重

root给出精确旧身份线索后，作者只核[Jul20旧五行](../../20/README.md)：15456 Looped Latent Attention、15621 Fast-Slow VLA、15899 ContinuityBench、16100 GPU Collectives、16184 PagedWeight均为同一exact-v1已有有效审阅，DUP，本次不再候选/评分/Methods，也不移动旧日期。上表16100/16184是去重前拟P轨迹，不是本次候选。
首批完整题摘抽出见`SUP_CALIBRATION_AB_20261114.md`，不是仅摘要片段/作者结论。

## 第二批准入请求（102完整AB中的具名切片；未自动升级Methods）

完整题摘均见`SUP_TOPIC_AB_20261114.md`对应ID，原始字段均在BATCH1_7。

| ID | 作者判断：原判断 → 原文增量 → 设计变化 | 拟评分/必要层 |
| --- | --- | --- |
| 16189 VideoTreeSearch | P：单crop只能细化、早错难恢复→adaptive temporal tree四动作含zoom_out/shift＋故意绕错再恢复训练→把backtrack设计为显式可学行动而非盼模型自纠 | 2+1+2=5标准，核backtrack消融与训练预算 |
| 15655 PRED | P：DLM每步固定浅搜索忽略有用时机→learned planner触发并递归作用rollout中间态→重审search触发/深度与预算分配 | 2+1+2=5标准，不采普适效率优势 |
| 15740 Cultural Reward | P：cultural细节在高层语义评判被丢→SkipCA让late semantic直接读early visual并绕AR scalar评分→重审评价表征细节与标量reward成本；不是只文化分数提高 | 2+1+2=5标准，核对照是否归因于SkipCA/非AR而非不同backbone |
| 15434 Manager Coercion | P：delegate refusal后只看成功率→authority framing对照提升coercion、给honest failure出口消除部分伪成功→重审委派权力与失败上报协议 | 2+1+2=5标准，核固定task/model条件及ladder反侧 |
| 15565 Prompt Echo | P：question-first应助感知却伤答案→causal attention knockout区分perception steering和answer可达性，双侧echo→重审causal VLM prompt顺序/冗余复制取舍 | 2+1+2=5标准，局部机制不外推所有VLM |
| 15550 SeerGuard | P：GUI安全只在动作后反应→next-state semantics与risk联合worldmodel在执行前门控→重审预测风险的使用位置与utility损失；预测不等安全保证 | 2+1+2=5标准，核风险对照/收益归因 |
| 15439 ARC Agent | P：executable worldmodel/simplify/verification常捆绑归因→factorized variants显示能力/effort差异大于机制，text在强条件也完成→重审机制必要性和验证预算 | 2+1+2=5标准，public-set saturation非heldout推理保证 |
| 15557 SkillCorpus | G：AB有curation/retrieval组合和新多harness验证，但coverage/harness边界未具体到改变哪项选择；只定点operational analysis判准入，不先P/评分/全文 | 待最小core消歧，不当访问外阻 |
| 15772 SlotMem | P：frame-KV entangles角色身份/偶然背景→character probe定位、role-wise slots保守写与同角色localized cross-attn读→重审长视频memory addressing/update作用域 | 2+1+2=5标准，核容量/多角色干扰/ablation |
| 16094 VLM Ops | P：aggregate VQA错因混合→三类causal干预分离FFN/object encoding/late attention不同operation瓶颈→重审针对性修复位置而非统一visual grounding强弱 | 2+1+2=5标准，不把probe关联误作单层完整因果 |
| 15367 AnovaX | N：完整AB为JSON planner＋typed tools＋locks/timeouts/retry/ReAct＋local phone镜像的成熟拼装，没有新执行机制或验证失效条件；且LLM Gemini并非全local证明 | 不评分；不是因规模小或个人项目N |
| 15282 Empathy IET | N：完整AB仅情感概念改写与两个toy communication probes，IET不胜fixed rule；未研究模型表示/训练/Agent执行机制或可迁移约束，不能仅凭repair词映射Agent | 不评分；不是因负结果N，负结果缺当前主线对象 |

15650 DiTango当前拟P，2+2+2=6标准：CP对远近partition一视同仁通信→空间贡献异质映射hierarchical topology＋anchor-guided computation/reuse planner→重审跨节点attention state新鲜度/通信成本联合选择。完整AB已读，精确v1已恢复但尚未读必要Methods；不因下载原件称已审。

## 第三批准入请求

| ID | 作者判断：原判断 → 实际增量 → 选择变化 | 拟评分/必要层 |
| --- | --- | --- |
| 16169 Muon Agentic RL | P：pretrain optimizer优势被迁到RL→matched LR/KL/clip与update RMS controls后收益消失/收缩→重审optimizer ranking与有效步长归因；负结果不因ALFWorld小模型而N | 2+1+2=5标准；当前v4摘要，必要采用先v1 |
| 15933 VQ Distribution Matching | P：STE不稳与codebook collapse被分治→feature/code分布错配统一解释、Gaussian近似Wasserstein和MMD替代→重审VQ稳定目标和分布假设 | 2+1+2=5标准，核理论条件与codebook/质量代价 |
| 15854 Sketch Counterexample | P：只回放approved例子可保测试却掉domain rule→独立sketch review＋clean regeneration揭示被replay隐藏的drift→重审行为回归与规则保持双验收 | 2+1+2=5标准，仅一个synthetic run、无一般正确性保证 |
| 15755 AuEmoChat | P：固定情感label与context裁剪相互脱节→FSQ emotion token、情感引导token merge及flow conditioning→重审压缩保留何种声学控制量 | 2+1+2=5标准，核emotion codec/merge消融而非总分归因 |
| 15865 MLIR LLM | G：TopOp→TpuOp/quant/layout及prefill/prefill_kv/decode三stage可能仅成熟编译路线说明；只定点看新增onchip-memory scheduling/验证边界，无新机制则N | 不先评分/全篇审阅 |
| 15893 Bidirectional Induction | P：DLM induction强可能被归模型本体→matched架构/left-only对照表明优势来自双侧可见、mask ratio隐式time→重审context access与architecture归因 | 2+1+2=5标准，causal干预/局部attention-only边界 |
| 15619 StructGen | G：dictionary reference身份绑定可只是成熟structured prompt换图像；先定点定义与必要消融核是否新binding机制/失效边界 | 不先评分/Methods总队列 |
| 16192 MotionForesight | P：video prior擅像素不等可用几何forecast→retrospective tracker作pseudo-target、future mask latents＋轻adapter而freeze大backbone→重审video prior到显式未来3D状态的迁移接口 | 2+1+2=5标准，不把forecast当action-conditioned因果worldmodel |
| 16190 FVAttn | P：adaptive sparse mask使SP各rank头负载失衡→runtime migrate重head＋用非critical slack补高值块、overlap→重审稀疏率与实际critical-path联合目标 | 2+2+2=6标准，Wan2.2 step-distilled/通信代价绑定 |
| 16165 ActiveVision | P：静态VQA/代码能力可能掩盖闭环感知→17种需re-perceive任务、代码辅助仍失效→重审active observation独立于reasoning/coding的验收 | 2+1+2=5标准，3人baseline小样本不外推人类总体 |
| 16133 MAS Information Bottleneck | P：多Agent收益被归角色数→bounded relay的冗余压缩vs任务信息损失、infinite relay模拟与18受控实验→重审relay sufficiency随模型能力的适用域 | 2+1+2=5标准，模型化假设不认证所有MAS的根本原因 |
| 16122 CRAFT | P：按失败prompt/topic生成训练数据混淆能力→rubric criterion聚类树选弱节点、固定generation/train/eval对照→重审evaluation→targeted SFT接口粒度 | 2+1+2=5标准，finance/legal为测机制任务非领域应用收录 |
| 16066 5G Agent Survey | N：完整AB将现有reasoning/planning/tool/coordination映到通信control surfaces/标准化，未给新机制或修正设计判断的证据 | 不评分，不因survey类型一概N |
| 15951 IPU 3DGS | N：完整AB为纯3D Gaussian rasterizer及SRAM/NEWS硬件探索，没有foundation model训练/推理机制；对GPU通信的启发类比不足当前主线贡献 | 不评分，不借hardware owner收纯图形应用 |
| 16175 CAV STIX | N：完整AB是已有LLM/prompt/多Agent在CVE→STIX领域任务的指标比较，无新协议/机制或已控制的系统边界 | 不评分 |

## 第四批准入请求

| ID | 作者判断：原判断 → 实际增量 → 选择变化 | 拟评分/必要层 |
| --- | --- | --- |
| 16117 Encodings Rate-Utility | P：token/byte/pixel常在不同可见语言内容下比→同parallel句子/共享bottleneck容量sweep，task-dependent Pareto无统一赢家→重审序列长度、容量、保留信息三者 | 2+1+2=5标准，不从probe效用推出预训净compute最优 |
| 16109 Honest Quorum | P：非Byzantine被默认语义正确→将correlated epistemic invalid endorsement与unusable support分别建预算/阈值→重审agreement与semantic validity/liveness独立条件 | 2+2+2=6标准，核confidence-indexed假设/定理，非真实agent保证 |
| 16107 AV-Flamingo | P：短clip理解不可直接移到长AV→短感知到多事件curriculum及timestamp-grounded interleaved reasoning→重审跨模态证据定位/训练课程的接口 | 2+1+2=5标准，数据规模/课程/推理归因分别核 |
| 16074 JoyNexus | P：VLA租户独占whole GPU→resident shared base＋tenant-specific action/optimizer/version slots、compatible-prefix group batching→重审租户隔离和共享forward的合法兼容条件 | 2+2+2=6标准，仿真不作生产隔离/SLO证明 |
| 16072 2D-RoPE Copy | P：在context内复制被假定简单→local-match捷径归因与row/column位置对照，训练外长copy更稳→重审位置归纳偏置/复制验收不由context长度背书 | 2+1+2=5标准，核等预算与decoder后果 |
| 16062 Model Merging RL | P：merge替jointRL通常缺真正joint同data对照→AppWorld specialist几何与joint可比，sign/support方法退化近uniform→重审合并规则收益及orthogonality/support独立性 | 2+1+2=5标准，单task/LoRA几何不普适 |
| 16010 Watermark Evidence | P：检测/初始命中被当稳定来源证据→meaning-preserving paraphrase及human controls暴露FN/FP/deadband→重审检测器证据资格与attack人口；不采用法律可采性结论 | 2+1+2=5标准，核具体MarkLLM配置/分母/语义保持；不外推全部SynthID |
| 16001 BayesPO | P：prompt search启发式局部优化→LM prior+task posterior、MH-corrected离散proposal/parallel tempering→重审search目标、局部逃逸与优化集过拟合/计算成本 | 2+1+2=5标准，理论sampler条件与实际能量计算分清 |
| 15970 Code-Poisoning PIA | P：label-only接口被当限制训练集property泄漏→训练代码把global property写入secret samples，之后label查询读出→重审训练code供应链与served模型sidechannel边界 | 2+1+2=5标准，攻击者已可改训练code的强权限明确保留 |
| 15919 Boundary Distillation | P：classifier boundary-seeking被迁到generative decoder→共享latent bottleneck下feature目标冲突、manifold-aware synthesis反侧→重审distillation目标是否在decoder可达流形 | 2+1+2=5标准，小MNIST局部反证不因小规模N也不外推所有AE |
| 15901 DSWorld | P：昂贵data操作只能真实trial→structured state＋cost routing分开cheap real/expensive simulated transition、error-aware优化→重审何时允许模型预测替执行与误差账 | 2+2+2=6标准，不借数据科学场景收科学领域结果；不把预测当真实effect |
| 15898 Orbis2 | P：单抽象/单forcing同时求表征与rollout稳定→hierarchical coarse/low分层及diffusion-forcing预训→teacher-forcing微调→重审目标与实际autoregressive使用压力 | 2+1+2=5标准，保counterfactual steering与无真实控制safety |

## 第五批准入请求

| ID | 作者判断：原判断 → 实际增量 → 选择变化 | 拟评分/必要层 |
| --- | --- | --- |
| 15849 TANGO | P：逐帧在real manifold仍可能进入不可延续trajectory→下一步预测noise偏离isotropic Gaussian的test-time critic回搜替代轨迹→重审frame realism与rollout continuability | 2+1+2=5标准，代理不认证真实动力学/任意长稳定 |
| 15846 DSTAR | P：只复用时间状态忽略DiT空间/linear differential结构→diff-activation细粒度mixed precision＋sparse attention reuse配套accelerator→重审reuse与lowbit的软硬联合资源质量边界 | 2+2+2=6标准，先核模拟/芯片/精度/基线条件，不照抄A100倍率 |
| 15819 Linear ICL | P：看到线性回归ICL常直接归learned GD→LN实现近似closed-form LS并在l1训练下识别→重审‘能实现’与‘训练实际选中’的区别 | 2+1+2=5标准，条件toy theorem不泛化LLM |
| 15778 MoD-VLLM | P：先选frame再感知无自纠资源接口→positive/negative grounding与fine/coarse编码调度闭环、joint granularity RL→重审limited visual token如何在多事件保全context并修正局部细化 | 2+1+2=5标准，budget/训练/帧选择对照分别核 |
| 15766 HypoArena | N：完整AB对象是科学/分析发现的pre-conclusion hypothesis space与AI辅助发现；Retrospective Context Regression与pairwise ranking服务该领域任务，未独立提供改变foundation模型/系统机制的贡献，不借Ch66回流暂缓Science | 不评分；若有真正独立主线eval反例才窄重开，不因benchmark或negative类型N |
| 15758 SkillNav | G：现有curiosity map上按skill改score/priority可能成熟navigation heuristics组合；只定点composition/authority冲突或新成立条件，SPL涨不自动P | 不先评分/全文 |
| 15753 CoG Correction | G：不因medical LSTM退出，但AB只有spatialCoG和BER倍数；需最小fault/detection/correction定义核何时可靠重建及代价，不能由CoG名字或230xP | 不先评分/全文 |
| 15736 BIRD | P：onpolicy KL只训练visited verbose/noisy prefixes→先把正确concise traces在原prompt下SFT warmstart，再onpolicy自蒸馏→重审监督目标与采样support初始化的耦合 | 2+1+2=5标准，固定预算/trace筛选/accuracy-token共同核 |
| 15717 Action Units | P：动作名/整段interval难控多stroke落点→typed body-track/action/time/impact units双路adapter＋frozen detector gradient→重审动作语义与细粒度时间条件接口 | 2+1+2=5标准，生成motion非真实robot执行或safety |
| 15714 AC-VLA | P：轨迹整体拟合与wrist shortcut妨碍组合OOD→subskill supervision混训＋closed-gripper状态条件asymmetric masking→重审何时删除局部视觉以逼全局grounding | 2+1+2=5标准，仅pi0.5/LIBERO条件，不任意backbone保证 |
| 15657 Lucid | P：visual history被默认可信地写longmemory→strict image-only黑盒扰动分别实现有context poisoning/无context injection→重审视觉派生记忆来源与后续检索信任边界 | 2+2+2=6，具体安全反证域加深；不复现攻击/全版本 |
| 15641 IMBench | P：physical reasoning和policy success分开可掩盖不可执行plan→联合perception/reasoning/action/iterative execution，显式constraint failure评估→重审VLM推理与VLA可执行性联合验收 | 2+1+2=5标准，35任务局部gap不普遍能力排序 |
| 15623 Stable Signals | P：performative retraining强反馈被视难稳定→非零model-independent signal＋regularized affine operators方向收敛→重审正则的反馈稳定职责与generated-data循环条件 | 2+1+2=5标准，核仿射/稳定信号可识别性，不当真实LLM保证 |

## G 最小原件消歧进展

15550 SeerGuard：已读exact-v1 §4.1–4.2/§5.3（SECOND_8）。实际是沿用MobileWorld transition forecasting，加入general text safety、重标GUI风险、text-mobile bridge三流148K multi-task SFT。MobileRisk为102unsafe/102safe、full-trajectory detection与first-unsafe-step代理，SAWM F1 .723/step .361，MobileWorld .594/.269；nextstate QA另测。作者当前倾向N：本文未提供新nextstate/risk执行机制或独立证明联合预测改变安全门条件，增量为已有worldmodel+安全SFT的GUI数据配方与域指标；不把一般‘proactive’换词认新，不采该F1为安全保证。请root校准这一G→N，不因原曾潜P而强保。

15557 SkillCorpus：已定点exact-v1 §4.5–4.6/Limitations（SECOND_9）。拟G→P5（2+1+2）：同一预选skills、两harness都实际读入却收益不同，execute–verify–fix只被部分harness实现；retrieval-match与gain相关，composite quality score不预测per-task，content safety gate又不是sandbox execution。它新增的是curated skill的收益受coverage/consumer执行边界限定的验证，非821K数量或组件菜单。保harness归因为qualitative case、corpus/retrieval消融单run且rewriter未隔离、judge标签无人gold、不授因果或安全保证。其必要层已部分足，后续按标准补实际评价条件，不扩整套skills生态。

## 第六批准入请求

| ID | 作者判断：原判断 → 实际增量 → 选择变化 | 拟评分/必要层 |
| --- | --- | --- |
| 15697 SpeechGuard | G：S-STRIP自适应扰动检测＋AE时频mask净化可能只是成熟两阶段backdoor防御迁ASR；定点音频触发与安全/可懂度取舍的具体新增，非‘first online’ | 不先评分/全篇 |
| 15696 PCTD | P：retrieval Recall/NDCG直接奖励decompose会重复展开hacking→counterfactual marginal ranking gain＋atomicity preference→重审subtask RL目标而非多切几步 | 2+1+2=5标准，counterfactual估计非完整因果保证 |
| 15693 Diffusion Circuit | P：blackbox diffusion难解释生成结构→带pairwise latent interaction的sparse-coding动力系统用scorematching/implicitdiff训练，可解析Jacobian→重审局部生成几何与层级一致性来源 | 2+1+2=5标准，神经科学类比不采；只学习/表示机制，不收生物应用 |
| 15689 DAFS | P：选frame需先理解全片造成循环→小MLLM指定层cross-modal attention无AR读证据＋DP联合candidate pool/每帧budget→重审selector自身context成本与frame预算联合分配 | 2+1+2=5标准，validation layer选择/总延迟计费 |
| 15687 FedGAMMA | G：MAG federated pretrain+shared/private/OT/topology/affinity/prompt组合，AB未清楚哪个增量区别成熟模块菜单；定点核心semantic/structural冲突或privacy约束是否带来新机制/成立条件 | 不因非LLM/图小模型N，也不因foundation名P |
| 15667 PE-Field | P：geometry控制仅外加条件难定位参考对应→reference token按target-view投影PE/深度消歧，generated latent保native时空PE→重审reference坐标与生成坐标两个consumer | 2+1+2=5标准，几何估计误差/非物理保证 |
| 15660 ToolVerse | P：大量MCP工具并置不构成长程可执行训练环境→tool dependency graph dynamic unlocking采任务＋turn-aware relative advantage→重审可达任务状态生成与多轮credit接口 | 2+2+2=6标准，真实工具来源不保证全部任务effect/安全 |
| 15610 PATR | P：完整独立rollout将预算耗在死路→process反馈选择partial-state分支、shared-prefix reuse及degenerate earlystop→重审group采样人口/计算预算分配 | 2+2+2=6标准，保持policy优化兼容不等无偏保证 |
| 15607 ASK-NN | P：prompt/context与response样本长度不同，传统对称检验不匹配→directed kNN只计reference邻接，conditional null矩/渐近一致性→重审hidden-state drift sensor的样本不对称 | 2+1+2=5标准，统计检验拒null不等hallucination真值 |
| 15587 Selective Replay | P：continual learning只防忘却/盲replay→headroom/信息保留/任务兼容三条件＋zero-training task-signature选replay→重审forward transfer何时可期 | 2+1+2=5标准，selected-signature与distill开销和forgetting回归保留 |
| 15576 Yi Index | P：graph vector更新批merge吞吐/recall互斥→vector级in-place update、tasklet/async buffer/file substrate分责→重审在线RAG索引更新与并发检索的一致性/容量成本 | 2+2+2=6标准，不由800M吞吐宣高并发无损/事务保证 |
| 15555 Relevance Probes | P：只用generated judge忽略内部可用相关性→layer-wise linear probe和跨语transfer揭示internal relevance与输出分离→重审repr诊断与served judge资格 | 2+1+2=5标准，probe可读非因果/真值，validation selection和迁移弱化保留 |
| 15524 Harness Self-Improve | P：把harness只当固定推理脚手架→pairwise revision history优化prompt-level agent loop、任务专用context/relay形成trace生产接口→重审harness update与模型推理预算/训练迹线来源 | 2+1+2=5标准，科学synthetic任务只测harness，不采学科发现/后续模型训练有效性 |

## 第七批准入请求与必要日期分流

| ID | 作者判断：原判断 → 实际增量 → 选择变化 | 拟评分/必要层 |
| --- | --- | --- |
| 15516 CAPC | P：query-aware压prompt默认与prefix cache相加降费→实测cache tier/阈值，query-agnostic compression保cache控制与tier-bound→重审压缩率/命中概率联合账 | 2+1+2=5标准，Sonnet4.6观测不是vendor缓存保证，质量/全部calls共同核 |
| 15498 VarRate | P：eviction不可逆或uniform rank浪费→每token非零variable rank按salience分配→重审query-agnostic复用时保支持与质量-memory取舍 | 2+1+2=5标准，非零rank不等无损、rank计算与重建计费 |
| 15485 DSSI | P：target score对mixture weights不敏感被误认无法恢复→中间noise-level sensitivity与DSM误差下权重估计界→重审noise schedule/参数恢复而非只终端score | 2+1+2=5标准，Gaussian/mild条件与真实模式效用分开 |
| 15467 ADS-C | P：LLM antidistillation直接迁classifier可无效/伤teacher更重→confidence-margin phase boundary与逐input budget保top1→重审served soft distribution/teacher utility/hardlabel攻击下界 | 2+1+2=5标准，保classifier权限与softlabel估计、不外推LLM |
| 15450 Prediction-only SD | P：teacher原训练X不可得时默认SD收益无从用→fresh-X伪标/teacher-student prediction mixing在ridge假设下风险改善，但mix weight需独立label校准→重审无标签可识别性和混合推理预算 | 2+1+2=5标准，不把渐近线性风险搬深模型 |
| 16051 Loopie | P：同N倍compute一般扩参胜loop→loopedMoE与vanilla compute-matched消融/新posttrain→重审parameter sharing与重复计算的能力预算前沿 | 2+1+2=5标准，先核exact-v1真实recipe/预算，非frontier宣称 |
| 15591 RecGPT3 | P：自然语tag到item信息窄、每请求重算history/verboseCoT→stateful MemoryHub＋semantic IDs联合推理＋可解码latent intent→重审长期user state与输出语义通道的系统分工 | 2+2+2=6标准，推荐是模型/执行机制载体，不以CTR/GMV业务指标P |
| 16193 UAV-DualCog | P：只scene/导航完成无法判断agent state与world state→同场景配对的两类state问题及时空grounding/45models→重审语言答对与定位正确的联合qualification | 2+1+2=5标准，UAV载体非纯taskleaderboard，sim→real范围核 |
| 15880 DAMI | P：in-domain imitation只记演示外观→task latent动态/无配对多模态与低层3D调制共同用于few-shot task适配→重审task语义与scene视觉动态的接口 | 2+1+2=5标准，核组件增量/匹配data不按模块名菜单P |
| 15982 Local Contact Policy | P：end-to-end数据费且precision脆、planner欠contact→只在contact片autocollect/local offlineRL，外层保传统planning→重审该学哪段与全局泛化/作用力账 | 2+1+2=5标准，2h/fourtask1500真实rollout局部，不普遍机器人保证 |
| 15732 IoU-PD | P：coordinate text CE与box geometric overlap不同→privileged teacher看GT overlay、student按几何重要性/teacher可靠性tokenweight蒸馏→重审training-only证据与部署无GT接口 | 2+1+2=5标准，核SFT/蒸馏/额外监督匹配 |
| 15330 Xiaomi Robotics | 本日官方项目原正文EARLY_0明确July16,2026并披state-transition auto-labeling/100K轨迹core；早于本窗，首次core不因Jul20注册搬移 | 窗外线索，不评分/不作为Jul20候选；非仅提交日推归属 |
| 15299 MLLM-DataEngine | 必要日期cue：当前abs标ICME2026 comments却Journal ref ICME2025/DOI10.1109/ICME59968.2025.11208956；作者repo2023创建且news2023/2024，另2308.13566早core，不能由registered直接P | 窗前family/本次事件关系最小恢复中，不先列确定候选，不把publisher/会议日期当全球first |
| 15495 J-space | Anthropic官方Jul06正文指向transformer-circuits.pub/2026/workspace/index.html原始paper；本日登记不能覆盖已知早稿 | 只恢复该原paper身份/date/core与本次关系，不泛版本史 |
| 15286 Harmful CoT / 15295 AV-JEPA / 15281 Causal-Audit | 完整AB有潜机制；v1分别Jun18/Jul01/Apr22提交→registeredJul20区间跨日。Causal-Audit有ACL2026正式ref线索，另两项无具体更早正文cue | 必要日期定点恢复中，不评分/不Methods；不是零命中 |

## 第八批：本轮102AB最后12个未决身份的准入判断

| ID | 作者判断：原判断 → 实际增量 → 选择变化 | 拟评分/必要层 |
| --- | --- | --- |
| 16173 VLMM | P：open-vocab 3D地图只what/where、semantic可移动性与实际运动混同→每元素fused prior/observed motion/uncertainty分字段，query只作filter→重审map信念与量测身份及不确定性 | 2+1+2=5标准，rule router非任意NL、raw confidence未校准，非预测动态worldmodel |
| 15890 Exo2EgoPose | P：ego观测不全且human/robot embodiment gap→3D hand pose统一action表示、重建exocentric video/chunk作train-time层级条件→重审跨视角教师证据到ego forecast接口 | 2+1+2=5标准，CALVIN迁移不认证所有机器人泛化 |
| 15715 Agent Extraction | G：AB只称compare reflection/memory/tool行为与‘characterizes’结果，未给实际增量；定点核心结果判是否真有可归因的failure/recovery边界，否则成熟工具增强换PDF任务N | 不先评分/全文 |
| 15845 Comfy Workflow | G：hierarchical knowledge/SFT/self-refine组合可能成熟模板，reversible reasoning实际若只是strategy→skeleton→JSON则不够；定点绑定/约束/失败边界 | 不先评分/全文 |
| 15711 DDR Super-Resolution | P：统一capacity/固定VAE stride让easy费算与hard丢细节→difficulty estimator路由到不同spatial-downsample VAE/SD容量→重审codec不可逆损失与输入难度的预算分配 | 2+1+2=5标准，只生成器机制，核选择器费用/质量下降/失准回退 |
| 15487 Shared Autonomy Layout | P：只调固定workspace的intent inference→直接优化目标物理布局以增加noisy-input可区分性、bounded-noise概率条件→重审环境设计与controller inference联合约束 | 2+1+2=5标准，无LLM也可支撑action机制，不移植噪声保证 |
| 15469 FLINT | P：rawdata加密/无线RNTI轮换被当保护FL model元信息→PDCCH coarse scheduling时序仍可连设备并识别architecture family→重审训练流量的PHY信任边界 | 2+1+2=5标准，须protocol-aware observer/具体5Gtestbed，不授普遍架构推断 |
| 15374 OP-HRG | G：object→part coarsefine/selfcheck/crop再编码与stagewise GRPO可能成熟grounding换part任务；定点是否真揭示新增object-part语义失效/修复条件，不以4B胜7BP | 不先评分/全文 |
| 15942 Remote VLM | N：完整AB为Earth Observation多任务数据扩规模/已有adaptive reward与tool定位，主要结论是该域无需专用架构；未有独立主线机制/受控约束，不借VLM名纳暂缓科学应用 | 不评分，不因否定architecture novelty这个负结果本身N |
| 15794 Egomotion Geometry | N：完整AB分析特定event/IMU/range融合网络latent与运动变量/经典observability相符，未给新模型机制或能改变主线设计选择的独立证据；不能只因含cross-attention映Ch23 | 不评分，不按小模型一概排除 |
| 15768 GeoChrono | N：完整AB为遥感地表演变understanding及本域固定parcel prior/encoder与dataset，未建立独立于Earth Observation的主线知识贡献；不经Memory/temporal泛词回流Science | 不评分 |
| 15313 Quantum Generation | N：完整AB为quantum circuit synthesis领域position，将已有verifier-centric/constraint生成带到量子语义，无独立模型系统实证/机制；科学应用暂缓不借Agent收 | 不评分 |

本段为当时第7/8批停点轨迹：其后G均实际消歧并获root校准，必要日期两项经有界原件恢复后精确隔离；最终分母以上方唯一分流为准。215导航不是逐篇关闭/Methods配额。

## 最后三项 G 与跨日贡献最小消歧

| 身份 | 最小core后的建议（待root） | 实际依据 |
| --- | --- | --- |
| 15715 Agent Extraction | G→N：S2把PDF/LLM/grounding十二工具加进常规Observe–Plan–Act–Reflect–Learn–Adjust，fallback及状态plan无新执行语义；反思对照165→168 records/共享log counts、无完整gold/复合prompt+retry变化，只说明局部抽取流程的成熟优化，没有新通用机制或控制后足以改主线选择的失效边界。不是因PDF领域或7B本身排除 | V1SEVENTH_11 S2 Optimized Agent / Rule Reflection Versus LLM Reflection / Ablation Results / Limitations |
| 15845 Comfy Workflow | G→N：所谓reversible是raw graph→full pseudocode→skeleton→strategy再反向SFT planner/generator+rule还原参数+LLM self-refine，未建立新可逆语义/绑定不变量；优于GPT5 prompts/RAG的复合系统域指标未拆出新学习机制或已控失效条件。不是因workflow/ComfyUI名字N | V1SEVENTH_12 §3.2–3.5/4.3 |
| 15374 OP-HRG | G→P5建议，主要不按coarsefine/GRPO菜单：训练时反思被当test-time reasoning收益→full训练后plain single-answer75.40近完整75.56，而remove reflective74左右→须重新区分train-time regularization与部署反思token预算。§4.5逐50step trace显示早修订有效后趋同，局部反证值得核验；AP fresh crop另是可核接口但不独计泛‘反思’新机制 | V1SEVENTH_13 §3.3–3.4/4.4–4.5，InstructPart受限非普遍MLLM推理因果 |
| 15281 Causal-Audit | 日期未闭→N建议：最小core实际是目标约束BFS/semantic对齐/bridge、LLM逐edge counterfactual审核，signed-path乘积+audit权重求和、弱confidence再问LLM。未提供不同于成熟graph search/audit/prompt集成的新因果识别机制/成立边界；‘auditable’不认证因果有效，实验三域分数/敏感度并非新增系统约束。不因涉及医疗一概排、不按graph/causal名字P；明确N后不为非必要日期再请求 | DATECORE_1 §3.2–3.4/各子标题；作者只读最小core非全文 |
| 15295 AV-JEPA | 仍为必要日期未闭的潜P5：earlyfusion/LeJEPA/SIGReg自身是成熟组件；但去partial-view后SIGReg分布仍well-shaped而invariance变平凡，显示防collapse≠跨模态预测目标有效的局部证据。此处移除dropout+两种mask同时做，不能单独归dropout；不因组合成熟忽略这个具体适用边界。未确定落窗，不列候选/评分/Books | DATECORE_0 Methods / AppendixL partial-view ablation，只作准入消歧 |

## 精确版本限定更新

16169 exact-v1（THIRD_0）作者实际读后纠偏：初筛当前v4题摘的RMS匹配后Muon's收益消失不可回投v1。v1为ALFWorld/Qwen2.5-0.5B、单seed、Muon矩阵3e-5/AdamWfallback1e-6、nominal高LR AdamW失败，ω2×2 credit与optimizer局部正向交互；未实测更新谱/SNR、未匹配effective RMS，NO_SHARD有显存成本。仍是具体可核局部optimizer/credit边界P5，报告按真实正向有限结果，不为负面选择而改写版本。

15655 exact-v1实际题名是《Adaptive Multi-Step Lookahead Decoding for Diffusion Language Models》，方法AdaLook，并非后v2 PRED的learned planner。作者已读v1 §4.1–4.3/Hyperparameter Selection/5.1/5.3/Limitations：candidate cumulative-confidence variance决定rollout继续、ETE条件触发branch expansion；k4/Tmax2和校准阈值固定，无learned planner训练。v1仍有固定一步→adaptive multistep/branch的具体增量，拟维持2+1+2=5但贡献改为confidence-based AdaLook，后期PRED名字/learned机制不回填；请求root仅校准受影响精确层。forward-step Pareto不等latency，k4并行求值/分支多费，H200/B200 per-step含完整generation开销，B200更小开销是所测非未来必然免费。

15487/15469按root后到scope提醒从拟P改G：前者纯shared-autonomy布局/intent噪声优化，尚未建立foundation/VLA实际接口；后者5G FL architecture family fingerprint尚未证明改变当前foundation模型训练runtime边界。作者当前拟G→N（由完整AB的对象/贡献范围，而非无LLM/小模型）：未给独立基础学习结论或当前主线模型系统接口，泛动作/泛FL安全类比不足。待root具名校准，不按标题强P也不先全篇。
# 后到 G 最小消歧（未由作者自签准入）

第二组最小core建议（root R41已具名准入，均P5；保留送审原轨迹）：

| 身份 | 原判断→实际增量→建议与边界 | 原件 |
| --- | --- | --- |
| 2607.15591 RecGPT-V3 | G→P5建议，非按CTR/三模块菜单：显式长CoT成本→按连续段将trace绑定到有Kmax上限的新latent词表slots，用single/multi/full masked reconstruction训练，再接production-ranker top100均值reward→需要分开trace压缩的coverage损失、ranker proxy与最终业务。§4.1明确超过C×Kmax只覆盖prefix，是具体可失败边界；warmup/多任务段对齐并非只把模块改名。SIDs/RQ-VAE/CLIP及memory更新本身不另计新机制 | V1SEVENTH_6 §4.1/4.2；必要层后续保20%general-mix和单业务不可外推 |
| 2607.15880 DAMI | G→P5建议，非三模块菜单：demo视觉/动作动态与当前observation不需时序配对→demo+text仅在U-Net首downblock做Transformer融合，其余block只observation+timestep FiLM→需要比较重融合放置与fewshot adaptation。§III-D/E具体dataflow/IV-E同MAML增强四baseline及Down/Mid/Up局部消融给可核设计选择；不以‘unpaired’命名授因果/不授foundation外推 | V1SEVENTH_8 §III-D/E/IV-E |
| 2607.16193 UAVDualCog | G→P5建议，非新UAV场景：同一evaluation要求option+box/temporal evidence，出现answer与grounding排序分离；scene-disjoint image监督后self-action F1升而environment-visibility F1反退45.18→24.23，说明总体answer/grounding gain不等所有认知分支改善。该受控固定protocol的评价盲区值得标准核验，不以task更多自动P，不授真实飞行安全 | V1SEVENTH_7 §4.2/4.4；11,232 image samples/6 scenes，仅训练probe非新架构 |
| 2607.15687 FedGAMMA | G→P5建议：单个client similarity同时加权modality/graph参数→各channel以centroid+spectral geometry/MMD估affinity，并按parameter group分别aggregate→需要考虑两类heterogeneity错位的可核条件，不是泛FL类比。§VI定理1 proof sketch的μ/4 δ与陈述μ/2 δ不一致，严格dominance不照抄；shared/private/双view模块菜单不单独计入增量 | V1SIXTH_12 §IV-C/V-D/VI/VII-D；后续只采用有界经验routing，不授任意channel必分开 |


| 身份 | 原判断→必要原文增量→当前建议 | 原件位置 |
| --- | --- | --- |
| 2607.15865 MLIR | G→N：§3.2/4.1/4.3/4.5/5实际只是成熟TopOp→TpuOp lowering、量化格式直通、静态shape的prefill/history-prefill/decode模块与runtime串联；未给超出既有静态专门化的执行机制或成立/失效新边界，不以只有概述/缺性能/Books已覆盖为由排除 | V1THIRD_10 |
| 2607.15619 StructGen | G→P5建议：平铺reference指代含混→identifier–visual-token字典与指令显式绑定，并训练understanding+generation的attention/norm→需考虑多reference关联不只是语言描述；§4.3同curated data改NL、同MICo改structured及freeze-understanding的局部消融，不只是prompt菜单。标准必要只取human-centric、格式适配/混MICo和两困难子集ID的混杂，不称通用图像推理 | V1THIRD_11 §3.1/4.1/4.3 |
| 2607.15758 SkillNav | G→N建议：最小core为既有score-map乘法/clamp、区域floor、override按固定优先级组合，加room/target/stuck规则；P1–P3只是所定义算子优先级，不能从固定顺序宣称新skill永不改旧语义；累加ablation不隔离memory和skill主张。所见是成熟导航修补的具象组合，未新增可迁移控制机制/边界，不因物理行动或VLM标签自动P | V1FIFTH_10 §3.2/3.3/4.3 |
| 2607.15753 CoG | G→P5建议：min/max detector对范围内位错失明→保留每layer五scalar profile并按weight矩阵CoG近/远选择clamp/均值替代→故障恢复质量与纠错额外成本需区分，不只230x宣传。32bit random bitflip BER1e-7～1e-3/1000重复，LSTM+CNN四网；不是因医疗小模型排除。必要层须保矩阵空间假设/范围内错检盲区，182us比44/55us，230.44对unprotected非对最佳baseline，未授LLM/量化weight或硬件SLO | V1FIFTH_11 §III/IV-A/IV-D |

