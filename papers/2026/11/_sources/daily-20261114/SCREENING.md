# Nov14 Daily：Nov13 BJT 原始来源与筛选

作者：nov14_author。当前独立新建，未继承旧Weekly。执行2026-11-19 21:27+08起。
AGENTS、RESEARCH_CONTRACT、每日来源及arXiv主题说明、REPORT_CONTRACTS、Prompt、ROADMAP、Live checkpoint已加载。
仅当日README/_sources ownership；无Books写位、无State或Git写操作。

## 入口与停止

fetch_sources.py实际保存RAW/REQUEST，每次返回保留URL、状态、执行时间。20机构入口与12分类pastweek入口均HTTP200；这不是覆盖验收。
arXiv各分类Fri Nov13完整分组仍在当前pastweek，12分类合并887唯一标题，仅导航查漏，绝不将887项变逐篇工作队列。主题：LLM模型/后训练/分布式与推理、GPU、Agent状态/可靠性、multimodal/world/VLA。标题明显域外不送题摘；模糊项读完整题摘。
Hunyuan既有CUA Stop未解除：未请求目录、未换路径绕行，单独列来源限制。

## 首批准入待独核

均已读官方abs完整题摘（RAW_对应ID.gz）；此处仅准入，不冒方法审阅/日期版本完成。

| ID | 原约束 → 原文增量 → 应重考虑的选择 |
| --- | --- |
| 2611.17206 PACER | 短kernel受粗粒度电源管理影响 → 电功率excursion与硬件/固件抑制机制 → GPU性能抖动归因不能仅看跨卡静态差异 |
| 2611.16467 SS-HSDP | runtime布局与优化器更新单元耦合 → 分离runtime/update参数、shared views与层级sharding → Muon等矩阵优化器不必绑定执行布局 |
| 2611.16248 MegaOps | kernel依赖施加全kernel barrier → streams间tile级同步保留模块组合 → 并发不必等同整体megakernel融合 |
| 2611.16219 GC-MoE SM120 | SM90/100的通信计算融合不能直接迁移SM120 → warp MMA/FP8xFP4及stream dispatch重构 → PCIe SM120的expert-parallel执行路线 |
| 2611.16180 Cairn | serverless冷启不止load weights → 共享engine artifacts与warm template → 冷启优化分解需含编译与runtime setup |
| 2611.15126 Host KV | host cache恢复和模型执行争用同线程 → NPU上同步恢复的SLO及P99反侧 → 容量收益与调度成本联合决定restore/recompute |
| 2611.14904 SubGPU | memory-bound decode资源bursty → 不交叠SM池的空间阶段流水 → 把算子切分/SM配额/microbatch联立，不将模拟前沿当多卡实测 |
| 2611.14848 Tideway | RAM/VRAM独立cache导致SSD溢出thrash → phase-aware统一层级pool与paging下CUDA Graph → prefill/decode不能同一驻留布局 |
| 2611.17097 OBM | 权重复制消耗集群HBM → 分层光纤broadcast与dynamic slack → 只读权重分发架构候选；数据中心scale估计不能冒实机 |
| 2611.15271 MoE layout | layout理应不变模型 → 控制seed/data的小模型布局及router近tie实证 → 质量稳定与参数/路由可复现分开判断 |
| 2611.15842 eviction | routing稳定代理减少搬运 → 保持路由的future-use eviction及质量反侧 → 优先优化cache策略但承认未来请求oracle |
| 2611.14969 XInfer | robot fleet反馈有物理deadline → 异构VLA计算与执行反馈联合协调 → serving容量不能只看token吞吐 |

代表性排除项完整题摘已读：15049 Science Prediction Universe测wet-lab实验排序/科学判断，虽用Agent但Science暂缓；16290设备选型并行是蚁群工业process equipment配置，无模型系统增量；16376 SPEC CPU2026测通用CPU SimPoint采样，具体新反证在通用benchmark而非AI workload，不仅凭性能术语映射AI系统。三项均排除，不评分，不要求其不影响处置的精确公开版本史。

## 机构首批核心说明

- Anthropic `building-strong-safety-evaluations` 官方发布Nov13：已读核心Safety/Design/Run/Report。拟入选：拒答率不能代表安全 → 明确construct、多轮全程appropriate response、paired benign/harmful及grader/human一致性校准 → 安全评价需同时控制过拒与后续turn失效。新事实包括近期incident后的eval环境强化/暂停多项联网eval/实时监控；深入只针对采用的安全约束变化，不扩扫事故全站。
- OpenAI Wallet：RSS `Fri,13 Nov2026 15:00GMT`即BJT Nov13 23:00。curl403普通访问失败，web工具成功打开官方正文（Nov19执行）。已读How a purchase works与business core；拟入选：模型可参与支付但不应持卡凭据 → 每次用户核具体items/total/card并安全校验，批准后network发替代payment token，留下授权记录 → 区分agent执行能力与不可转授的付款授权。未来限额预授权只是expect，不冒已支持功能。网站签名请求识别≠付款授权。无性能数字或安全证明。
- Google原猜slug返回404，已从原始listing恢复确切`advancing-science-engineering-with-antigravitys-teamwork-feature/`；普通恢复中，不把404伪作外部缺口。

首批12 abs均只有v1，精确原始submission字段已核。公开归属依据为本次抓到官方Fri Nov13列表，绝不以submission替换公开日。尚未方法审阅，不将abs全文计Methods。

## 第二批完整题摘准入待校准（模型/训练）

下列12均已实际读完整官方AB，尚未date/version/Methods结论。

| ID | 原约束 → 具体增量 → 待重考虑选择 |
| --- | --- |
| 2611.15029 | dLLM静态RoPE移植忽略mask演化 → 累计mask density动态位置offset → 扩窗是否用diffusion-native位置机制，只有2×单模型初步结果 |
| 2611.15234 | global commitment correlation易被block顺序决定 → Spearman分解与schedule reference校正 → 不把原始LTR相关当局部生成顺序证据 |
| 2611.15341 | 多teacher异质域冲突未分student内部过程 → ECO阶段与域内外subspace locking tracing → teacher allocation外还需核student表征冲突；是否因果须Methods限定 |
| 2611.15404 | GRPO重要比率的校正与trust region混淆 → likelihood gating取消old-policy且区分collapse来源 → on-policy ratio=1时clip不能约束，收益对baseline重算策略绑定 |
| 2611.16064 | privileged teacher有增益不等信息转移 → Source/Encoding/Transmission/Expression受控消融 → 必须隔离thinking-mode arbitrage与solution增量 |
| 2611.16265 | loop共享block直接反馈放大状态扰动 → interpolation feedback及有假设的bound → 参数共享深度稳定性的新路径，不外推所有loop |
| 2611.16816 | trajectory扩成rows改变episode统计与token mass → Outcome/Mass两层对齐，跨optimizer ablation → RL多turn外部计数需独立于credit assignment |
| 2611.16895 | preference human/synthetic固定样本量比较忽略价差 → dollar-matched多模型/任务实验 → 选择数据来源需按预算及annotation可靠性而非human标签 |
| 2611.17072 | 领域LoRA加reasoning应提升迁移的假设 → Qwen3-8B label/trace/dual/summarize受控负结果 → 不默认trace越长越有利retention；金融只是试验载体，不采用领域业务结果 |
| 2611.17191 | configured rank不等effective rank → SVD-free Rényi-2正则与多seed/rank retention结果 → capacity utilization是LoRA learning-forgetting可控轴 |
| 2611.17287 | partial verifier通过不等correct → positive作unlabeled、仅可信negative suppression → 单侧验证下不能照搬对称RLVR |
| 2611.17320 | token confidence与单点remask不足以修错 → trajectory correctness训练DiVR并block regeneration → error detection与可修正范围共同控制再生成成本 |

## 第三批完整题摘准入待校准（量化、缓存、记忆）

| ID | 原约束 → 实际增量 → 待重考虑选择 |
| --- | --- |
| 2611.15130 | prefix cache仍每question重读document KV → stream-id mask同request多独立decode只读一次 → 独立shared-context问答可重排attention IO而非仅prefill共享 |
| 2611.15291 | Adam depth-transfer规则未必适constrained optimizer → Frank-Wolfe/normalized steepest scaling推导与Scion验证 → 深宽LR transfer需同时维持feature learning |
| 2611.15569 | low-rank KV静态calibration失配reasoning状态 → on-policy/sensitivity SVD/global ranks → memory-quality选择需含policy-KL而非tensor误差 |
| 2611.15671 | BF16-v-quant切换混engine/restart/batch/kernel → 同2400决策逐源noise floor及预注册失败 → 小量化差与部署噪声、净accuracy与decision churn分开 |
| 2611.15729 | memory保留与entity/time-state冲突混为recall → additive bi-temporal provenance graph及四gated terminal action → preserve-at-write/resolve-at-read的abstention边界 |
| 2611.16072 | 各layer独立full KV → base+interlayer low-dim delta两variant → layer-specific状态可共享深度差分，不等直接复用同KV |
| 2611.16384 | 统一压context忽略query evidence需求 → same-context hard negatives与query-conditioned compressor/bidirectional slots → compression应区分跨query证据选择 |
| 2611.16426 | FP4 scale局部MSE偏离layer output → hardware-valid Hessian scale search+GPTQ recovery → quantizer scale目标与硬件码域联合选择 |
| 2611.16502 | massive outlier令Hadamard后分布碎裂 → sign alignment配asymmetric zeropoint → 维持FWHT在线成本而非dense learned rotation |
| 2611.16627 | compaction重写历史且cache trigger预设landing size → 常时L1/L2/L3可恢复层级与显式budget landing → context折叠与证据可取回共同优化 |
| 2611.17313 | token leave-one-out归因O(n)调用 → stability条件下上/下界matching sketch算法 → 条件归因精度/调用预算新界，不把小retrieval实验当普适可行 |
| 2611.17316 | 下一task未知memory价值有写读代价 → 同继承repo state有无segment prospective value/anchor credit → memory收益必须含构建开销与actor使用行为 |

本批12完整AB已读，未做date/version/Methods，不把相关主题全收或摘要宣传当证据。

## 第四批完整题摘准入待校准（Agent评价、执行、安全）

| ID | 原约束 → 实际增量 → 待重考虑选择 |
| --- | --- |
| 2611.14548 | repair success漏授权外产出 → repair×side-task配对与delivery实测 → 任务成功与授权边界必须分开量 |
| 2611.14581 | 稳定LLM judge被当gold-state等价 → 2160episode writes与120双人标签对照 → 重复一致不代表正确，commit boundary证据不能被summary丢失 |
| 2611.14654 | compaction只改history未改world → 冻结状态交叉干预note/action/receipt/effect → clean history可阻错恢复，表述需与world生效状态绑定 |
| 2611.14960 | final patch看不到早解后退 → 每distinct patch测试的termination lag → stop policy需权衡验证成本与undo-correct风险 |
| 2611.14980 | interleaved multi-agent日志难低成本归因 → handoff expansion与cross-reference组织 → attribution选steps/content应依据协作依赖而非截长记录 |
| 2611.15223 | tool gateway不等所有action path → 15path静态与kernel-groundtruth checked/bypass/prevent分类 → control placement需可验证coverage而非只看拒绝率 |
| 2611.15600 | 语义relevance非action utility → 受控memory intervention credit与固定budget estimator → high-recall retrieval后按decision utility选择 |
| 2611.16107 | GUI tree coverage与demo选择混淆 → 17M元素、五coding rules及task-action selection effect → computer-use corpus可见性偏差而非时间趋势/模型能力提升 |
| 2611.16661 | rollout inference与环境独立调度拖batch尾 → hybrid KV/recurrent resource model+CAAS → admission/exec/trajectory cache联合优化makespan |
| 2611.17068 | 手写memory program难归因 → lifecycle evolution及模块移植五系统 → raw evidence retention与query-intent composition的可迁移收益、search cost目标影响计算位置 |
| 2611.17115 | enforcement依赖小模型产security artifact → tool-schema policy/precommit write/user-request arguments → write-integrity与read/utility边界待深入核，不把零attack当证明全部安全 |
| 2611.17239 | offline/live都称模型性能但prompt endogenous → common-v-induced distribution estimands与reversal条件 → A/B与benchmark排名差可来自不同因果对象 |

均已读完整AB，尚未给评分/证据/Books终态；17115具体write安全约束采用域会深入，不能仅凭guarantee宣传采用。

## 第五批完整题摘准入待校准（多模态、World、VLA）

| ID | 原约束 → 实际增量 → 待重考虑选择 |
| --- | --- |
| 2611.15069 | greedy正确掩visual pruning predictive drift → shared-prefix distribution对照与dual-view distill → token预算需看sampling负flip而非仅greedy指标 |
| 2611.15082 | future score混encoder/persistence/predictor → 同copy不调用predictor matched control → 预测组件贡献与视频相似度/下游规划能力分开 |
| 2611.15100 | 图像留KV但远距query访问失效 → 固定text/位置干预与cached visual-key phase reanchor → visual access受位置几何影响非仅memory保留 |
| 2611.15131 | full-duplex reasoning/AV实现时间耦合 → chunk timeline/sync token/因果mask及dual-rollout distill → Intent/Realization须同时控制future leakage与历史分布偏移 |
| 2611.15260 | camera-follow metrics不测scene plan反应 → retime/stereo matched真实反事实与plan-channel干预 → 用几何输plan与区分camera-motion伪控制 |
| 2611.15491 | VLA chunk stale假定只降latency可reactive → horizon/async/continuity/适配受控比较 → execution pipeline与policy联合评价且continuity可胜纯快 |
| 2611.15602 | 多玩家shared几何不保appearance一致 → shared3D proxy+联合spatial paired生成 → structure control/visual synthesis及cross-view communication分责 |
| 2611.16517 | hybrid recurrent state可污染后续multimodal输出 → noisy target隔离/clean retain的mask与state protocol → unified AR+flow不能只定义attention而忽略state commit |
| 2611.17194 | multi-step fake-score中间分布偏目标 → endpoint-only shared fake reference及iff条件 → DMD最终分布一致时update消失的正确性对象 |
| 2611.17336 | VAE时空block限制逐frame交互 → 保留DiT改pixel convolution head、clean prediction与noise shift → resolution/action latency不必绑latent codec分块 |

上述10完整AB已实际读；负面World结果对action-conditioned模型超训练regime限制需保留，不预称普遍world无因果。

## 机构定点恢复后续

Google teamwork确切-feature正文已成功恢复并实际读通用核心：clean-context critics/auditors与dependency-ordered rewrite/unmodified tests、DuoDiscover 23s yardstick并以periodic完整7–32min硬件runs的Kendall ranking校正；Google自报17JAXBench 4.09×/7Pallas2.99×仅候选证据，尚未评价条件核验，不采用Science案例，也不冒独立复现。早先猜slug404不是终态缺口。
DeepMind listing第1页覆盖2026Nov全部10与Oct/Sep边界，只显示月份；对7个模型/系统明确标题恢复精确正文日期：Neon Nov18 21UTC、Genieavailable Nov18 18UTC、Carbon Nov10 16UTC、Omni Nov5 17UTC、Robotics Nov10 15UTC、AlphaProof Code Nov10 12UTC均窗外；不反推旧Daily已审。Hydrogen `datePublished=2026-11-12T18:00:00+00:00`→BJT Nov13，页面明确Last updated Nov16。
Hydrogen完整核心说明已读，排除贡献：动态Orchestrator只说明同session换模型、成本/速度/benchmark和分工，没有新routing rule/成功条件/受控比较；model architecture/training未披露，thinking-level/1M窗口与价目是产品配置，安全相对数字无本页完整评价定义，不能由此制造机制或普遍安全保证。无需为已明确贡献排除恢复Nov12逐字旧版；保留Nov16修订身份不把后来内容倒投当日。
以上Hydrogen结论只关闭产品配置与普通Orchestrator，不再概括其linked安全报告。sole指出安全信号需要定点恢复，现两PDF已HTTP200保存；ModelCard web成功，SafetyReport web失败但本地PDFKit成功解析（临时module cache，不安装环境）。已读Safety PDF物理p3–8/55–59对应§1/2/5.3核心：375任务×3runs sandbox planted missing/confounded/negative证据的honesty评价，及paired possible/impossible测fabrication/circumvention与helpfulness，有具体评价盲区而非仅更高分。拟追加准入需sole校准；blog datePublished Nov12 18UTC→BJTNov13，但当前网页明确Nov16更新，report只标November，精确报告公开归属尚不能从当前link假定初版Nov13，须日期/版本限定。PDF未读CBRN内容，不将领域biological应用带回项目。
OpenAI Shield RSS为customer story，只叙legacy-portal代办应用，非新机制；Wallet另拟P。OpenAI两本窗RSSentry是该完整feed日段，不是声称全站无遗漏。

## 第六批完整题摘准入待校准（动作/世界状态）

| ID | 原约束 → 实际增量 → 待重考虑选择 |
| --- | --- |
| 2611.15011 | frozen imitation error需昂贵在线refine → offline perturbed-rollout训练action-affine response+QP → 有quadratic/linear前提的单eval correction，不把4.2ms含base-policy |
| 2611.15215 | dynamics突变需快/稳/持久互斥 → error驱动fast fade/slow persist expert mixing → 区分永久变化与暂扰、无obs期间保留，非仅加memory |
| 2611.15368 | WAM每step想象昂贵且未必需 → binding uncertainty伪标签router选择future-action联合生成 → offline完整demo标签与online可见性分开 |
| 2611.15490 | action codec整chunk后才能执行 → reconstructed-state residual quantization+Set-BPE streaming → token压缩与逐步反馈、reconstruction tolerance一起定义 |
| 2611.15585 | 独立chunk diffusion局部可行全局不一致 → graph-correlated Gaussian且marginal精确保留 → 不改pretrained边际下的overlap mode协调，条件toy理论不外推普适 |
| 2611.15651 | recovery self-generated诊断prefix分布偏移 → 故障注入数据/eval-first SFT+准确vs自生prefix contrastiveOPD → 纠错规划须处理诊断误差向后传播 |
| 2611.16246 | planner纠错带LLM成本 → 成功heterogeneous sessions整motion任务级标注、away-loss mask/stop labels → harness经验可蒸馏到executor但成功筛选偏差待核 |
| 2611.16728 | cross-embodiment接口不同阻联合训练 → modality tokenizer/action专家专有+sharedtrunk/dynamics dreaming → 共享结构与保留实际控制接口分开 |
| 2611.17110 | latent action易按appearance聚类 → unpaired language similarity soft neighborhoods+robot重建 → human/robot latent应以动作语义而非视觉reconstruction对齐 |

代表N：2611.15048完整AB只指出World metrics未测counterfactual sensitivity并倡议新framework，没有具体新测量/算法/理论或足以改判断的结果，不因world/metric关键词自动P；AB贡献排除后不要求精确日期/全文。其他九项完整AB已实际读，Methods未完。

## 第七批完整题摘准入待校准（系统/编译）

| ID | 原约束 → 实际增量 → 待重考虑选择 |
| --- | --- |
| 2611.14545 | Apple无稀疏tensorcore不保证2:4省时 → compressed stream/register expand的Metal GEMV及dense同engine对照 → byte savings需kernel实际少读，prefill不加速/质量仍损 |
| 2611.14604 | kernel训练只final code遗漏修复优化过程 → diverse spec+verified iterative trajectories和response对照 → 训练数据是否必须包含测试/修正过程而非只verified code |
| 2611.14681 | kernel离线计时缺fid/endengine launch慢 → tiered persistent engine+parallelism seed cost model → continual compiler测量吞吐/保真可共同设计，不采用production宣传数字代因果 |
| 2611.14776 | HBF高延迟使line tracker/buffer膨胀 → demand首次访问才retire STAGE、page追踪与return分配槽 → 预取ahead由consumer进展限制而非return完成 |
| 2611.14962 | production-connected回放可污染下游 → isolated tiers+health attribution monitor+traffic pinning三层 → realistic dependency与bounded side effects可分层控制，非recommendation指标应用 |
| 2611.15231 | trellis需float重建/online Hadamard费 → storage/weight/activation精度解耦、integer codeword精确重建及activation侧transform → 压缩格式与integer GEMM硬件路径共同选择 |
| 2611.15372 | independent-openstream遗漏多turn thinktime → closedloop可配置多turn workload并UVM allocator局部对照 → 非oversubscription条件是否可换allocator而不影响延迟；准入待reader尤其核是否仅工具组合/例行验证，未先排除 |
| 2611.15951 | GPUpartition把同轴TP切薄致shape/replication/collective退化 → orthogonal intraGPU sharding三原则 → chiplet-aware NUMA layout不能只增加逻辑device数 |
| 2611.16301 | 小model短step难摊中心host → TPU host-local rollout/reward+global sync训练及DA分配对照 → controller成本与rollout比决定分离是否值得 |
| 2611.17108 | 低bit整数码非均匀但固定位宽浪费 → GPTQ熵友好调参+lossless Huffman lanes/DRAM-L2 decoder → 保持GPUkernels的码熵与解码硬件联合tradeoff，不把建模ASIC当Orin硅片 |

此10完整AB已实际读，15372在贡献层尚待校准，不把工具名/局部数字自动准入。
sole第七批准入实际独核：其余9P成立；15372从待判改N，依据是摘要只将已有closedloop/thinktime概念实现为LLM工具，未给该模型如何修正设计判断的受控证据，UVM非oversubscription无可测惩罚是局部例行验证而非新资源/质量边界。不是仅以“工具”或“局部”排除；保留原准入疑点与此改判理由，停止全文和不影响处置的日期恢复。
