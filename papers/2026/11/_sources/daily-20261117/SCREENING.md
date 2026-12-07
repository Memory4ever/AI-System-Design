# Nov16主题筛选（作者工作记录）

当前R76覆盖旧计数：118本窗家族、40闭=I12/NC15/Only13、78普通、held0；README已投39闭，第40项17746待投。准入池不随审阅费用缩减，既有资格排除与共同理由纠正保留；未读不记Only/NC。

后到canonical处置覆盖早初判：17338因ACL October、17495因Redwood Sep10同core窗前排本窗（非贡献否定、无Books SAVE）；17908/18035范围N、18553贡献N经接续sole核；补36题摘见SCREENING_SUPPLEMENT，17566最终N，其余18P准入通过。当前总118候选（116个2611 arXiv家族＋Qwen/CVD），same sole R53已25项完成证据/Books（I4/NC13/Only8），其余93普通待办；当前README投24项，第25项待投。本文件旧P与计数作为可复查过程保留，不继承为新完成声明。17495有限资格证据见ELIGIBILITY_17495.md/R26，不扩Sep10日任务。

12分类正常recent于Nov19 22:09+08取得；仅解析`Mon, 16 Nov 2026`段，其后`Fri,13`停止，不采用Nov17–19正文。各分类全显示：CL62、LG160、DC14、AI164、CV91、RO38、AR12、PL12、OS1、PF5、IR7、MA10；跨类422独立标题仅导航，非全量题摘队列。`collect_topics.py`明确列134个主线/含糊标题定点AB；另17811已具名。当前P为拟候选，须root独立校准、日期/版本资格及审阅，不是全文已审。

## 已读完整题摘批A

| ID | 初筛 | 具体增量与待核命题 |
| --- | --- | --- |
| 17338 | P | stale memory硬删除在resolver误差下由收益翻转损害；query-critical false-drop比false-keep更重，改变删除gate而非只看全局准确率 |
| 17339 | P | 两4bit小模型detector排名反转与TruthfulQA标签器近随机，需区分检测器失败和labeler失败，不能直接迁移大模型排名 |
| 17340 | P | LoRA池增量扩展时无需重训router，adapter-output方向prototype匹配；需核动态新增和计算成本 |
| 17388 | P | 历史T0冻结图/代码隔离下，hierarchical context与flat AST匹配评估，改变graph收益是否泄漏的判断 |
| 17394 | P | VLA成功示范不等于有效监督；故障state continuation+相关噪声/idle保gripper/flow loss过滤，构成针对弱点的训练数据链 |
| 17395 | P | 无forward/梯度/task数据的LLM直接编辑可植入backdoor，需核实际模型与clean质量保存，局限小模型 |
| 17398 | P | 将原则遵循训练为可迁移reflect-reasoning，而非固定规范内容；需核OOD原则/对照和jailbreak范围 |
| 17440 | P | 同solve率不同search/edit/test轨迹，跨仓profile识别agent stack但task mix未完全控制；不能把行为差异等同能力因果 |
| 17460 | P | persistence使隐藏于文档规则的违反率上升，且多数已显示/复述规则；从“看见规则”转向任务完成压力下遵守的评价边界 |
| 17461 | 定点待决 | 16模型24benchmark内部signal诊断可能超越泛framework；AB只说systematic differences，需定点方法确定具体新增可保留诊断，未评分 |
| 17472 | P | 小任务router ensemble多样性分解：专家多样性而非router多样性增益；不将小图像/表格实验外推LLM MoE |
| 17481 | P | activation steering可由input优化近似重现，German可迁移但anti-refusal严格分类更弱；区分输入表达可达性和运行时whitebox依赖 |
| 17484 | N | 完整AB是一般多目标PF分布拟合；未建立foundation模型训练/系统机制的具体关系，不因optimization关键词准入；日期未另核 |
| 17495 | P | NLS depth用NL-rooted bottleneck给训练前可判指标，区分层数与不可见serial cognition，非CoT忠实性证明 |
| 17501 | P | native MXFP6 W/A GEMM在工业R&R严NE阈值下的形状级选择与E2E上限；是低比特执行/精度约束证据，不是推荐业务应用提分 |
| 17515 | P | 同gain/loss文本诱导与internal-state注入方向相反，改变把语义framing当persona内部因果proxy的解释；仅单模型市场模拟 |
| 17520 | P | orchestrator自读近零误写而委派弱subagent后同事实失败，真实未改harness的跨委派信任退化；不能将“最弱决定所有系统”外推 |
| 17524 | P | snapshot memory+disagreement dreams/reheat，跨架构分离relearn与schedule；SGD ResNet准确率受损反证保留 |
| 17526 | P | Halide codec把quant格式编码/解码暴露可调度stage，roundtrip测出q8_1 block-sum不一致；改变format×ISA手写kernel维护边界 |
| 17527 | P | caller/enclosing而非callee等方向信息校准传播，mask/词汇控制下仍有localization信号，改变bounded context检索邻居选择 |
| 17529 | P | 冻结world model下goal embedding MSE跨障碍失真，轨迹顺序训练adapter代价；小toy环境不等通用规划改进 |
| 17563 | P | self-antithesis/ruling与verifiable reward训练“何时坚持/让步”，独立于first accuracy，不靠另teacher；需核compute对照 |
| 17585 | P | preference tuning侵蚀视觉推理，shared-image/different-prompt翻轴配对带来tradeoff改善，非只更多偏好数据 |
| 17598 | P | 真实长导航pipeline明确RGB模型与LiDAR/odometry低层控制边界及site-twin adaptation，不将纯RGB宣传扩为整栈无LiDAR |
| 17605 | P | 同M2/24GGUF/EvalPlus能耗每solved task，7B q2在3GB预算未胜3B q4且更耗能，修正larger-lower-bit选型捷径 |
| 17610 | P | 9研究516配置resource-vector匹配后multiagent收益逆转，区分协调与sample/budget；综合研究需核一级取数和混杂，不宣称普遍负收益 |
| 17620 | P | preventative persona保持MMLU不能证明安全中性，3模型安全bench随trait改变，新增评价反证而非安全标签 |
| 17621 | P | 48 workload-shape kernel优化成本指标STS+model/harness分离；需核是否发现具体rank/预算盲区，而非仅新硬件benchmark |
| 17626 | P | differentiable dynamics-constrained优化只在训练用，生成joint state/action后world-model排序；改变WAM模仿与控制有效性的交接 |
| 17629 | P | 3类attention角色决定保matching/first-view keys与选择8/16bit，反例是LLM sparsity假设不可直接搬到multiview |
| 17632 | P | suite平均pass rate被coverage ceiling遮蔽，trace-aligned/orthogonal故障需per-cell与行为覆盖，明确controlled defects反证 |
| 17639 | P | count/list第二匹配记录显著不同，安全write应检查competing identities而不只user声称；matched ambiguity反例 |
| 17658 | P | proprioceptive anchor解释感知噪声discount，open-loop alpha不保证closed-loop偏差稳健，注册失败强预测保留 |
| 17662 | P | OR-of-AND betting monitor在exchangeability/stability条件下同data学习/校准的false-positive界；不能将13.64%误报隐去 |
| 17671 | P | 固定image侧、可训text侧unconstrained features模型中HAS传递界，hierarchical cooccurrence而非contrastive目标自动创造层级；需核假设 |
| 17681 | P | 完整game评分拆public completeness/hidden richness发现不恒更难，static gate失败/人工分歧揭示aggregate盲区，非可玩性证明 |
| 17696 | P | frozen backbone+versioned external assets+machine gates及human regression approval，200+step workflow控制asset与语义检索失效分离；需核ablation |
| 17728 | P | proxy spectral coverage/leakage给独立task merging干扰界，J/F/O在NTK等价而非线性偏离不同；不是一般merging综述 |
| 17737 | N | LLVM sanitizer check super-analysis虽有Julia GEMM案例，核心为一般四语言安全检查优化；AB未建立foundation模型计算/执行特有机制关系，不能凭GEMM一词纳入；未评分，日期未核 |
| 17751 | P | marginal-matched appearance与geometry coupling分离，late-fusion DP外观一致性弱而geometry有损；不以负面结果排除 |
| 17753 | P | local interactive/agent多runtime隔离、调度、共享prompt与durable-token log/fleet故障处理的可行性边界，性能必须绑定设备与负载 |
| 17754 | P | MDLM blockwise ELBO每block一次消除between-group方差，同sample预算unbiased估计，改变随机重复采block成本 |
| 17763 | P | 同首次错误adoption history冻结分支测persistence/recovery，词句/历史改变访问事实，不把adoption当知识永久消失 |
| 17766 | P | workbook严格all-criteria pass与complete/exclusive set暴露平均子项得分的交付盲区；非只70任务排行，需核judge |
| 17767 | P | anisotropic可学习target+闭式velocity恢复不改sampler，预测目标条件数和reduced precision seam关联 |
| 17772 | P | teacher activation style corruption反蒸馏无surrogate，但malicious-query识别与utility应为边界，不无条件采“零代价” |
| 17775 | P | latent action支持须超出state/progress捷径，LASR正负控区分predictive gain和action grounding；非因metric名准入 |
| 17784 | P | task activation basis+random output dictionary只训scalar，fixed-basis共享/aggregate降低optimizer state，需计固定存储成本 |
| 17786 | P | 显式grid+低秩二阶decoder+error pool可查询video表示的fit/storage tradeoff，需核与NeRV BPP和总fit+quant口径；不扩大到领域重建 |
| 17788 | N | 完整AB仅generic global/local mixed search+elite memory组合做query rewriting，未说明有别既有blackbox优化的机制/条件或足以修正判断的新证据；不因能映射RAG就准入，无评分/日期请求 |

上表P仍是需证据核验的增量，不按标题给分、不代表已审阅；17461为准入关键事实未清的普通定点待办。134条剩余未读不冒已关闭、无受阻声明。

## root R3校准后的局部重开（保留上表初判理由）

root实际独读17338/17472/17501/17598/17681/17766及17484/17737/17788共9AB。17338/17472保P；17501仅native MXFP6执行/严质量阈值可行性边界保条件P，须核不是旧量化换业务。三N不变。共同误收理由是“新benchmark维度或产品组合的描述即可准入”，仅重开此集合，不推倒真实负结果或具体机制。

- **17598 P→N**：完整题摘的RGB+LiDAR低层+site-twin组合示范没有独立新机制/可控反证，不能只因明确pipeline边界就收录。
- **17681 P→N**：capability维度、static gate比例与有限人检分歧仍以新评测诊断为主，AB没有足够证据改变长期评价判断；不能将所有细粒度benchmark自动准入。
- **17766 P→N**：strict-all-rubric是定义；38.3%低通过率不等已证明相对平均criteria得分存在新的受控失效，原理由对此过度推断。
- **17621 P→N（作者依共同理由重校）**：48 Ascend workload kernels及STS成本metric本身是benchmark拓展，未给出成本匹配下改变既有选择的具体反例/排名反转，不能只以shape贴近真实和两模式收录。
- **17696 P→N（作者依共同理由重校）**：external versioned assets/state-machine/acceptance gate/human approval属于已知机制组合，AB报3部署工作流与泛ablation，未说明新的执行机制、成立条件或可修正现判断的受控失效。原“200+步可靠性”不足以建立贡献。
- **17753 P→N（作者依共同理由重校）**：priority scheduling/prompt共享/durable log/fleet routing是系统组合；不同server的排队TTFT与fleet扩容数字，未在AB给新调度/恢复机制或匹配配置下的设计边界。不能只因开源local server配置齐就P。若后到具体新恢复协议/对照证据，仅重开本项。
- **17461 待决→N（作者重新完整AB判断）**：framework只声称attention/activation/representation信号与knowledge/reasoning任务相关，没有给哪一种受控失效或哪项既有选择需要改变；“16模型24benchmark”规模不替具体增量。原模糊贡献不升级全文搜索。

这些N均不评分、不用日期未核制造阻塞，当前事件页题摘未见撤回/纠错标记。其余初判P尚未独核，不默认通过。

## 批B：其余84完整题摘已读，按R3收紧

| ID | 初筛 | 准入链中的具体增量，或前置排除理由 |
| --- | --- | --- |
| 17790 | N | AutoRL的perceptor/proposer/orchestrator+hotupdate/恢复是已知监督角色组合，AB没有具体新算法/可靠性条件；静态recipe胜出不自动证明新长期机制 |
| 17796 | N | GPU租价quote缺失的median/recovery/masking统计，不涉及模型训练推理机制；不能经cost节点重引一般市场数据测量 |
| 17797 | N | 外部VLM作为tool是模块分工组合，五atomic actions与应用fidelity数字没有具体新失效/成立条件；不能仅凭text-only获得视觉就准入 |
| 17806 | P | fixed history仅改follow-up date/时钟形式仍“知道过期但未改计划”，computed relation消错，修正看见时间即可更新state的假设 |
| 17808 | P | summarization/whole-history两端都丢决策效率，compact执行state与细粒度source-linked evidence分责，learned selector/adaptive retention无额外LLM调用；需核可训练保留机制不是泛摘要组合 |
| 17814 | N | 电商持续训练reward routing/entropy/gov checkpoint组合，AB未给新机制或具体受控失效条件；real部署/adaptation改善本身不足 |
| 17820 | P | 单agent alignment不能迁team且critique/chat常失败，responsibility分配干预与不同任务capability反例改变team安全owner设计 |
| 17824 | P | 同语义GPU storage操作的带宽赢家非tail赢家，phase约束profiling/backend-shape-placement选择支持FSDP/ZeRO的端到端条件 |
| 17827 | P（范围待独核） | blocking subgroup可让stack reconvergence死锁，compiler yield+bounded resumable pool以非每线程PC取得forward progress；是GPU执行基础约束，需核能直接支撑主线而非一般硬件泛扩 |
| 17831 | P | frozen video encoder可线性读speed但VLM chance，同预算encoder×counterfactual supervision区分“能被读”与“被语言路径读出” |
| 17834 | P | reviewer学习从模仿人类转成soundness/substantiveness precision与reference recall联合reward，需核参考质量和F1目标是否真的改变有效critic而非新dataset排行 |
| 17846 | P | refusal removal新代更难并不统一，matched budget/KL/selection下release-pair×method×prompt-source可翻转结论；真实安全反证信号需局部处理 |
| 17850 | N | orbital GPU rank placement/通信顺序的LLM+simulation planner，是特定拓扑优化组合，AB无新planning机制/约束变化所生的可验证设计规律，JCT提升不单独准入 |
| 17853 | P | 同页同call预算focused factual问项比原问题重读更准；verifier不见候选/记录，分开证据核验和候选偏置 |
| 17856 | N | consensus proxy+人工analytics+active seed三stage案例系统，AB未给独立真值/受控failure attribution新证据；不能因解释可视化而准入 |
| 17857 | P | token-slot固定destination保routing语义同时可重排expert，fuse onchip与EP/TP分工应对skew；需把kernel与serving-stack收益分开 |
| 17864 | P | retention representation左nullspace约束update、antipodal forget闭式目标与lowrank adapter；需核局部投影保证不等全能力保存/真实删除 |
| 17867 | P | 同data一forward option scoring yes−no比yes alone更重要，encoder低时延却更大peak memory，改变小decision模型选型而非只新checkpoint |
| 17868 | P | prototype收缩轨迹可保持可识别中间图像，noise-latent绑定解决反向一对多，速度换variation而非传统noise→data路径 |
| 17876 | P | Muon临时decay在移除时loss更差而最终更好，matched shrinkage/重置norm干预分离时机和相对step，改变只在removal评估schedule |
| 17879 | P | expert共享local error下降可导致final error上升，方向/相关性理论与controlled reversal，route label也不证专家功能归属 |
| 17880 | P | verified plan同时作前执行spec检查及blocked-action恢复指导；需核plan/spec一致与runtime enforcement实际机制，不采零violation即一般安全 |
| 17883 | P | semantic consistent-subset aggregation对恶意response有条件security界，改变简单多数/单aggregator信任；须核surrogate攻击与subset假设 |
| 17900 | P | steering alone弱于prompt且提高正常case过度澄清，input ambiguity条件gate分离行为诱发与恰当触发，有具体负面边界 |
| 17908 | P | diffusion codec占用NPU与长数据路径造成干扰，cUFS+PIM/patch scheduler把执行移data侧，需核quality/硬件建模而非宣传计算比例 |
| 17910 | P | symbolic vocab adversarial重命名在仍理解domain下破坏plan，揭示任务解释≠规则规划；不是新domain benchmark本身 |
| 17924 | P | 同on-policy语义下长尾rollout时GPU改训+rollout迁移，提出资源转移与policy同步的新调度接口，需核切换成本/stale边界 |
| 17930 | P | token-wise exact选择union后pack GPU tile，lowrank Q/K空间保logits与query residual，把精度粒度和执行粒度分离 |
| 17933 | N | rental200天资源/承诺benchmark及agent低于规则baseline，主要新任务与现象描述；AB没有受控识别计划一致/机会成本的新机制，不能仅任务复杂/longhorizon收 |
| 17939 | P | 同agent重跑漂移、开发集14点与heldout1.5点跨noise，预定rule将真实省费和未证准确率提升分开；单9题限制保留 |
| 17953 | N | Transformer dynamic-weight/SIDPP是解释性paradigm重述，AB无新形式结论/受控验证或改变设计选择的证据 |
| 17955 | N | 20网站/AV/parallel300任务扩benchmark覆盖，排行数字无具体受控评价盲区/成立条件，不因可复现/新模态即准入 |
| 17958 | P | hidden activation edit使CoT和self-report一起捍卫错误请求，prompt warning/attention强不恢复，反驳自述/attention即on-task监控的具体假设 |
| 17967 | P | prediction与loss space九组合拆开，loss改变等价timestep加权、linear bottleneck D−m下界解释noise/velocity容量限制 |
| 17991 | P | overlap通信仍全replica使用相同outer update、避免staleness，two-stage accumulation改变DiLoCo overlap漂移取舍 |
| 18026 | N | textual constraint retrieval+inspector+LoRA/testtime更新组合，没有AB具体新适用性学习/安全保证或受控反例；不以safe planning标签准入 |
| 18030 | N | correctness+latency/memory/energy测量和13模型7语言排行是新benchmark/量尺组合，无具体受控失效或设计判断修正 |
| 18035 | P | actor release refresh bound+slack-aware GPU permit使learner更新和actor deadline可独立约束；embedded GPU不是领域指标应用，需核真实刷新费用 |
| 18053 | P | VAR语义误差在coarse scales出现而细scale少修正，跨scale confidence masking与uniform LoRA控制，评价发现改变训练干预位置 |
| 18067 | N | agent-as-judge综述/设计空间与补榜，AB“uneven gains”无具体混杂或新控制证据；不以主动工具新名称收 |
| 18075 | P | stream memops+CE+CPU proxy免SM通信减少GEMM干扰却增小message/hostbound费用，给大transfer/GPUbound/deepPP成立边界 |
| 18088 | P | causal attention两cluster猜想在lambda_max>0成立、≤0一般假及非autonomous扩展；是model component理论条件而非领域类比 |
| 18089 | P | activation autocorrelation深层长尾由controlled hierarchy与SAE persistence/ablation解释，替代不可操作“abstraction随深度”的量化命题，非语义全部因果 |
| 18096 | P | 英文attention定位mask构造同answer不同evidence充分性DPO，对照random mask，改变多语视觉grounding无需translation/rewardmodel的训练路径 |
| 18099 | P | content-independent pinned keys+scene cache使后续frames独立batch，exact仅指既定keys joint算子；alignment局部adapter与长video质量/费用边界 |
| 18101 | N | 双视图taxonomy/VQA/human collaborative新benchmark，AB只泛“notable gaps”无具体受控盲区，不能从规模/诊断名准入 |
| 18104 | P | handoff后text fingerprint继承history风格，fresh reference误报honest模型；same-history exchangeability rank检验修复真实测量资格 |
| 18113 | P | 相邻teacher layers折进共享block执行N次+step低秩修正/token gate，权重压缩不等串行执行减少；需分distill data/budget |
| 18114 | N | 主要神经科学encoding/发现属AI for Science；toy transformer WSP展示未提供相对已有WSP的新算法或控制证据，不经model节点回收科学研究 |
| 18124 | P | shuffled Muon problem-dependent beta→1才有收敛，固定beta存在smooth convex反例，小stepsize不救；更新训练调参解释 |
| 18127 | N | IPL预测risk/retrieval/abstention的应用pipeline，不是foundation模型/系统机制；selective accuracy不能让体育应用准入 |
| 18145 | P | GPU initiated communication入IR，buffer lifetime下completion/memory ordering可协同compute编译，直接LLM serving/alltoall实验 |
| 18163 | P | sufficient explanation存在性依赖classifier×select relation，bounds对任意explainer，语言任务可限定解释能力而非主观解释排行；仅language相关采用 |
| 18176 | P | LLM correction恢复好state被VLA handoff再次毁掉，collaboration supervision区分subtask语义/恢复continuation与失败episode局部经验，非仅两模型组合 |
| 18261 | P | UMM understanding路径grounding支持生成路径，training phrase masks/contrastive/scaffold退场，无test额外输入；需核不是teacher真值与质量/预算控制 |
| 18272 | P | privileged nonmodifying live debugger取得residual byte-exact，allocation/kernelclock适配33模型，区别静态weights和live state及probe attribution限度 |
| 18274 | P | fixed steerable-token预算仅改allocation，memoryless与closed-loop积分gate对照，理论线性stability不等任意模型稳定 |
| 18284 | N | browser WASM demo/privacy部署与server99%同输出，未有新运行机制/可推广correctness边界；具体应用展示不准入 |
| 18293 | P | 同codingagent generic→explicit privacy intent检出42–51→88–91%并有11–15%false alarm，prompt-conditioned检测盲区不是单纯新dataset |
| 18330 | N | frozen ASR features+lexical/nonlexical heads多任务接口与mixed benchmark报告，未指新机制/控制条件，不能仅一forward typed决策收 |
| 18367 | N | consumer-credit gradient-boosted solver的known dynamics干预benchmark，核心不涉及foundation/LLM/planning机制；一般evaluation类比不够 |
| 18372 | N | 88篇VLA生命周期taxonomy/趋势综述，AB未建立新失效控制证据或纠正既有结论；保持原始研究入口不评分 |
| 18392 | P | 单步rare jitter随长response累计破坏TBT，tail校准headroom+shortprompt/PD admission改变mean预测预算；需核SLO goodput/饥饿边界 |
| 18397 | N | general game VLA的sparse-thinking、multi-turn RL/cloud-edge都泛述，无新明确机制/受控反证；数据规模与熟练展示不单独准入 |
| 18417 | P | 任务专家线性增长→固定genericpool合并+private sharedbasis/cores，历史routing keys冻结新key正交，控制continual redundancy/遗忘 |
| 18419 | P | controlled pretraining68M里verbatim类别规则重复伤害context flexibility，多样表达改善；改变仅cooccur/重复记忆的学习解释 |
| 18422 | P | GDN固定state超FPGA片内时paged state仅13%layer时而weights62%，synthetic/单层条件反证state一定瓶颈，不授全模型生产性能 |
| 18453 | P | nested decoding×semantic perturbation covariance给AU/EU条件分解/有限sample偏差和Bayesian差界；paired ambiguity/knowledge干预区别consistency单值 |
| 18459 | P | invalidated KV只用draft，exact re-prefill核验后commit，资源空隙推测+不接纳时抢占；突破cache miss必须完全阻塞decode的执行边界 |
| 18471 | P | frozen execution跨delegate/compaction/native/restored视图，仅observability变动使verifier错/abstain不同，恢复provenance修复85.5%，新增受控传递失效 |
| 18482 | P | visualdependence quartile acceptance46→22%，multimodal训练仍在；adaptive reweight+video sparse draft改变接受率瓶颈而非只新draft模型 |
| 18485 | P | LM prior下主动query消ambiguity，greedy oracle sample复杂度与approx equivalence条件；信息预算不等多被动示范 |
| 18494 | P | rationale编typed tool/observation/verification traces再条件hierarchical reward，需核新增grounded监督和matching baseline，不采泛“可审计即正确” |
| 18514 | P | probe steering85%纠hallucination却伤7%valid，轻微action-format变动失效，反证readout方向≠稳定Agent错误机制 |
| 18516 | P | pixel-diff驱动空间prune/跨屏KVreuse+adapter保持检索，改变重复截图全重算/视觉vsOCR取舍，不由逐像素相同推所有hidden等价 |
| 18523 | P | inference-time learning与prediction共享idle矩阵，per-layer weightversion与可恢复reduction兼容stale tolerance，硬件model/RTL不等真实GPU结果 |
| 18527 | P | freeform wafer mapping放松模板几何、branchjoin throughput/routing model支持固定fabric/context，直接LLM decode资源边界 |
| 18531 | P | selection模型中fixed linear reward随stakes失守、learned disposition/memory与singleviolation hard prohibition的有限理论反例；不得外推真实LLM对齐保证 |
| 18533 | P | harness compression/steering改为typed-state可执行program，RL过程trajectory验证/replay随model漂移，区别固定scaffold的共同训练对象 |
| 18542 | P | condition-number aware elliptic schedule+discretization联优，Gaussian最优score-query界和logconcave条件，非通用image采样最优 |
| 18549 | P | pixel-space video大patch普通DiT无需latentcodec/级联，controlled patch/register/AdaLN与RGB-disparity camerafollowing，需核表示/算力和质量条件 |
| 18550 | P | diversity collapse总variance仍在但方向数下降，定位初步特定block/step并teacher PCA干预，改变“失容量”解释与恢复位置 |
| 18553 | P | weight-programming small控制网络可写但LM patch/datafreecompress与impossibleedit识别失败，跨scale任务边界而非macro排行榜；需核任务权限/不可能性定义 |
| 18562 | P | simulation RL无demo训练reasoner直接end-effector跨robot/realworld，task change下VLA(.75%)vsRUA57.4具体generalization边界；需核interface/预算非公平默认 |

全部135题摘已读（含另17811），AB捕获不是证据审阅。批B大部分P尚未校准；17501/17827等条件P需实际决定事实，不凭任务工作量缩池。后续只对通过准入的命题评分/必要审阅，N除已有安全/修订信号外不读全文。

## R5/R6追加改判与当前数量

- 17440 P→N：root完整AB独读只支持同solve轨迹不同和stack身份检索，没有实际设计/资源判断反转，不为找贡献读方法。
- 17786 P→N：root完整AB独读为逐视频拟合压缩grid/QG/sampling，UVG重建未建立基础模型表示/生成/world或LLM计算直接贡献；坐标可查询/SwiGLU名称不使其准入。

批A当前50＝38P/12N，root分R3/R5/R6已逐相关P实际准入校准；批B84＝64拟P/20N，尚待独核。不把135AB直接叫135候选；合初筛拟家族105（批A38+批B64+另17811/Qwen/CVD3），只有已通过独立准入者推进必要审阅。数量不是筛选目标，后到决定事实可局部改判。
