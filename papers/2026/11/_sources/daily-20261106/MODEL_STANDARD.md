# 2026-11-06 模型与系统标准审阅

root为非Report作者，独占本批8项首次必要/独立证据层；作者复用后仅核实际采用差额，不重复Methods。启动及压缩恢复重读本日适用合同，窗口仅Nov05北京时间自然日。完整题摘均实际读过，日期复用本日官方日组与精确身份核验，不以提交时刻筛选；原件为`abs-2611.<ID>.html`及本文件同目录`root-2611.<ID>v1.html`，八份HTML均HTTP200。

全部维持原标准投入：06837为2+1+2=5，其余2+2+2=6。以下只记录核心方法、关键评价与直接反侧，不代表全附录、代码审计、复现或生产验收。当前八项均仅报告：有具体局部机制/评价增量，但没有据此证明既有Books错误或独立长期知识缺口，不为论文命名和指标制造书稿差额。未采用性能字段不另补猜值；未披露/不适用字段不冒充可比条件。

## 06828 — Systolic Linear Attention

[精确v1](https://arxiv.org/html/2611.06828v1)。实际读§2.2/2.3、§2.4.2/2.4.3的机制与边界、§2.5、§3.1、§3.4/3.5相关评价及§6；未完整审理论附录或全部表格。原GPU窄state、逐channel decay重标定与顺序solve在宽MXU/慢VPU失配；256-wide共享key、四个64-channel gate把decay移出各组inner product，block-doubling将chunk inverse转矩阵乘，VMEM融合与backward重算减少HBM中间量。它同时改模型geometry、gate/precision及kernel，并非原KDA的无损替换。

标准评价边界：TPU v7x上的kernel/full-layer与MoE pretraining须分开；portable Pallas跨代roofline不能混成对optimized Tokamax的同一倍数。无head-sharing的宽key版本反而慢，缺同wide-key/shared-head的融合KDA/GDN控制；GDN-2未融合端口与SLA比较也受kernel成熟度影响。Exact Inv与1-Step Neumann不是等价模式，后者训练有perplexity代价。§3.4的64–512chip/run、8K Dolma sparse-MoE配置不等“每run2048chip”；2048为总cluster。§3.5 clamped KDA可恢复长ctx、某任务更强，G=1外推可优于G=4，小QA集/单seed大模型限制因果归因。不采用普适质量/加速数字，不把同seed差异写全架构定律。仅报告面向硬件tile的operator协同实例。

## 06084 — Shallow Encoding Emits Deep Memories（SEED）

[精确v1](https://arxiv.org/html/2611.06084v1)。读§3、§5.1/5.2、§6 Protocol/Exams/Repetitions/Scores及closed-loop drift、§7 Setup/Workload/Measurements/Throughput/PD/Low load、§9；§4只用已读sink/working-memory解释，不声称完整证明。前N−1 prompt token浅层anchor由新训练emitters写深层memory，末prompt及每个生成token仍走所有原层；新参数需蒸馏，原weight frozen不等完全training-free。recurrent state独立存sink+低秩content、每步append更新、周期截断；它不压attention KV。

“update exact”仅指两次截断之间的factored递推，完整SEED仍近似；open-loop界要求相同输入和decay上界小于1，不授closed-loop无限稳定。code字节/复制probe限制anchor编码，GLM无法在预算内通过故不用code；方差重建高不保证identifier copy。训练包含初始state截断、续写不含周期截断，不能说全训练与serve逐步相同。六checkpoint/五hybrid、11 exams的部分单次/选择集和heldout repetitions要分清；63/66 cells在两SE内或以上不等所有质量等价。served性能仅Qwen3.8-Flash-Next、GB300/SGLang，NVFP4 TP1、bf16 TP2或bf16每phase TP2的1P:1D，双方fp32 recurrent state；900s agentic trace含prefix hit，计数包含cached prompt tokens。best-of曲线与both-together比值、peak和equal-user-rate不可混；低负载吞吐几乎不变。正文只采用两类memory成本拆分，不外推dense/其他模型SLO。

## 05748 — EE-RL

[精确v1](https://arxiv.org/html/2611.05748v1)。读§5全部controller、§7.1–7.5及§8。分generation/training phase选频，用governor本身观测拟合同generated/valid/longest token workload的反事实基线；同步/排空更新短trial，in-flight更新用governor–candidate交替block避免请求跨clock污染，试验、confirmation、correction、idle及同步均计全allocation能耗。

评价为GRPO、H100上的Qwen3-30B-A3B与Mistral-NeMo12B在线控制，不能把H100/GB200固定频率headroom sweep当同一在线结果。trial保持98%预测吞吐不保证含搜索/纠偏的全run损失上限；每配置一对seed、独立物理allocation、token长度漂移以及async policy age限制学习等价/因果归因。after-lock节能不等完整interval节能，active降频与idle drop贡献未隔离；异步overlap会让可降频瓶颈不同，不通用降低rolloutclock。仅报告whole-job工作归一化controller实例，不新增能效配方或承诺quality-matched savings。

## 06079 — TauLang

[精确v1](https://arxiv.org/html/2611.06079v1)。读§3–5、§6.2、§8.1–8.6及§10，未读全部代码/模拟器。无动态调停的TSP-like stream依赖以到达cycle为正确性条件；显式affine pins/time maps进入TauIR，先查与placement无关的必要时间冲突，再以exact-gap timing clusters消元，joint ILP联算tensor buffer memory-slice placement和issue time。不是所有functional slices也都自由search，functional slice仍沿规则结果；memory依赖不等式与stream rendezvous等式不能混。

作者cycle-accurate simulator源自93-slice RTL，最小kernel在Verilator验证，较大例不是芯片实测/实际Groq端到端LLM。ten kernels×three sizes的30实例与固定placement ILP对照区分greedy scheduler和placement收益；pin可降搜索费，但仅在pins约束内最优，solver timeout不证明无解。Affine validation通过仅必要条件，不等最后可调度；time maps不总降compile time，jointsearch换quality也增加编译成本。保静态schedule的具体语言/编译机制，不称全局最优、通用GPU提速或已部署新编译器。

## 05642 — Runway Characters

[精确v1](https://arxiv.org/html/2611.05642v1)。读§2–5、§7 setup/7.1/7.3/7.6与§8，未逐附件或运行测试。57B AR video diffusion，四denoise passes，batch1；四H100 SXM/NVSwitch为TP3 diffusion加一张audio/VAE decoder，不是四张全给diffusion。固定757新tokens读5788slots；ring、write-time RoPE/FP8及reset delta rotation避免240次读时整cache维护。reset引入周期慢步，buffer换持续24fps而非每步都低于166.7ms。FP8 GEMM与tile-ready NVLS reduction融合隐藏通信，但只换collective收益有限，小GEMM反而退步。

直接反侧已读：ring+physical-slot RoPE是错误组合；FP8 scale可clip，rotation algebra exact不等FP8 bitwise exact。undeclared symmetric-buffer mutation、compiled call复用与CUDAgraph pool会出现eager测不出的错误；shape-dependent buffer泄漏曾导致升级后OOM，已rollback，重启只fuse稳态形状。compiled bug描述是作者案例，不声称本地修复/验证。53短clips/51共同可测SyncNet和四10minsession不证明跨style/长session等价；后者segment bootstrap低估session不确定性。performance harness排queue/LiveKit/voice agent，baseline为旧八GPU软件回放在四GPU；public-API另30recordings且含112ms测量开销。仅采用write-time/通信融合及安全回退的具体实例，不将capacity、browser/video完整延迟或质量混作一个SLO。

## 06019 — Phantom

[精确v1](https://arxiv.org/html/2611.06019v1)。读§III/IV、§V核心、§VI以及§VII-A至E；§V后半实现未逐gate审查。周期full diffusion refresh与TopK changed token复算、跨block地址累积、其余reuse；text tokens保持全算，UNet不沿Transformer地址累积。global-buffer detector/reuse与dense systolic arrays并行，selected-query attention仍用重构的全K/V，不是仅outlier对outlier做attention；diffusion KV固定image token数不沿生成步增长。

评价SD1.4/SD3.5及DiT、各自dataset/resolution/steps；custom架构是28nm synthesis、cycle simulation经RTL校验、CACTI/DRAMSim3估能，GPU A100计时/NVML实测另列，能耗对比还做7nm scaling。不能把abstract平均跨baseline的4×/5.5×当实芯片对GPU同口径值。stride/TopK按FID选择、模拟硬件/precision配置及对手quality-aware sweep有条件；cache bulk仍在DRAM、并非零内存开销。GPU上同reuse算法收益小且TaylorSeer可优，定制硬件排序反转，只支持co-design。仅报告这种近似重用/数据通路选择，不授无损、固件已用或生产加速保证。

## 05991 — Serving configuration / cache evaluation

[精确v1](https://arxiv.org/html/2611.05991v1)。实际读§3.3–3.5、§5.3–5.4、§6.2–6.4及§9。单NVIDIA L4、Llama3.1-8B-Instruct BF16/16Kcontext，旧vLLM0.6.3 V0与SGLang0.4.1、prefix caching启用；不能外推当前版本。固定seed合成six-request DAG、固定prefix/unique suffix与128/256输出cap，非真实Agent语义质量试验。matched臂只把vLLM chunk prefill改为2048，SGLang已相同；memory fraction同数字不等同cache bytes。

独立allocation仍与vLLM配置部分confounded，SGLang internal control只约束自身漂移不等直接限制vLLM。残余tail差与cache-aware ordering一致但未隔离scheduler/attention kernels/预算语义。近饱和TTFT含runlength累积queue，fluid model仅解释七run、并非可部署预测器；partially closed DAG让模型过估。每条件n3且多重测试未纠正，30s等待/首graph排除不能证明cache全冷，不能按cumulative counter宣逐run hitrate。只采比较协议和局部反证，不把64×宣传成cache架构或现版本通用优劣，不为有限复现强造Books差额。

## 06837 — Context–Answer Metamodels

[精确v1](https://arxiv.org/html/2611.06837v1)。实际读§2、§3与§5。contextactivation经pooling学习mean-pooled answeractivation的point或distribution forecast，Gaussian估residual covariance、flow匹配条件向量分布；target不含完整token轨迹，也不输出真实回答。Qwen3.5-9B block18为主要target，50万prompt/四rollout，WeirdChat/IFEval有限OOD；Qwen2.5 conditioner跨到Qwen3.5/Gemma4的特定layer，不代表任意checkpoint/任务迁移。

behavior probe在真实answeractivation训练，再用预测mean/分布sample，labels来自GPT-6 Luna缺大量humanvalidation；§3.2另用WeirdChat train重新fit，不是全场景原LMSYS模型零样本behavior泛化。law依赖decoding、chattemplate、cap、layer与pooling；variance ranking/energy score不等逐回答安全概率或置信度校准。未读全appendix metrics/compute、未引用性能数字或保证可省掉真实rollout，只保有限预生成表示预测增量。仅报告，不作为安全检测器或Books确定机制。

## 第二批 — 06759 稀疏偏置与continual regularization

[精确v1](https://arxiv.org/html/2611.06759v1)，2+1+2=5。实际读§2、§4.1/4.2与§5，不审全高维证明。单任务两层diagonal linear network中参数L2可诱导predictor L1，但直接中心移到previous weights破坏所用齐次关系；把旧知识保留放到sign-weight函数而非norm中心，产生SW-L1。这是参数化/正则化诱导偏置的具体变化，不把linear函数类误写成非线性。

理论setting为所有任务共享fixed teacher、独立Gaussianfeatures、logistic/noisylabels、每任务新样本且无旧数据，高维比例极限；不是任务分布任意变化的LLM终身学习。稀疏teacher下中程优势伴随固定s的非消失长期偏差，s变大L2可胜。synthetic/MNIST logistic和2000-neuron two-layerReLU、五seed只有限验证；DLN等价不自动为ReLU全理论。仅报告条件偏置/长期取舍，不入Books或推广所有continual finetuning。

## 第二批 — 06718 EOS conservation drift

[精确v1](https://arxiv.org/html/2611.06718v1)，2+1+2=5。实际读§2–4：GF的symmetry conservation在central-flow描述下多出oscillation covariance的curvature drift；将raw breaking matrix投影到架构允许的test space，scalar、matrixfactorization和two-layerReLU不同。式6对theta求方向导数时固定Sigma，不能多添Sigma时间导数，也不能把任意kernel generator都当gradient potential。

只支持central-flow近似中的受限二层例子，critical eigenspace/SDCP假设不能静默等同任意离散GD或Adam；ReLU Hessian计算仅activation-pattern固定的局部区域。作者仍未完成EOS守恒数目/完备性或uniform与trajectory-specific distinction，不能把GF完备性借给EOS。理论无须硬件benchmark，不审全部附录仿真/证明；仅报告连续/有限步解释边界，不强造optimizer章节差额。

## 第二批 — 06512 Nowcasting / SOTF

[精确v1](https://arxiv.org/html/2611.06512v1)，2+1+2=5。读§3.2、§4与§5。已完成trajectory在train/validation拟合predictor，在同zoo新test population冻结使用；当前和前三checkpoint/metric、weightstats或SANE表示预测5epoch/终值，再分轮不可逆剪枝。未来testcheckpoint只用结算，不输入policy；这是可复查的选择协议，不是live调度器已验证。

九image-classification zoos中异质population可能有收益，同质CNN当前accuracy已足够；regression RMSE好不等pruning boundary保留未来winner，SANE并非所有zoo最佳。retrospective savedepochs不计checkpoint I/O、SANE训练/推理、变量epoch费/实际能耗和资源竞争；权重stats或编码architecture/hparams，缺直接configbaseline，未多seed。只采用条件checkpoint预测/选择评价，不授LLM迁移、能源节约或通用比当前accuracy更强。

## 第二批 — 06438 CoT compositional OOD

[精确v1](https://arxiv.org/html/2611.06438v1)，2+2+2=6。实际读§2、§3开头Assumption1及§3.1/3.2、§4.3、§5.1与§7，未审全部证明/下界构造。共享single-step predictor沿显式状态转移组合；bounded epsilon-clipped CE、hardargmax、固定slidingwindow及oracle-state atomic marginals限定risk分解。系数O(k)不随T不等总risk不随T：summed step-risk可线性累积。各step数据nT独立且shared class有uniform capacity control，才有固定每步n下估计项sqrt(T/n)；固定总N时变为T/sqrt(N)。

training atomic distribution偏离target oracle marginals要加discrepancy；自身rollout drift只有hard-decoding reduction层面的界，不授生成轨迹distribution保证。AtomTask/state-tracking消融只是有限支持，不由表中实验证明一般OOD；监督NTP设定不覆盖RL、搜索或adaptive selection。仅报告composition/estimation区分，不写普遍CoT纠错/不累积错误保证。

## 第二批 — 06372 Test-time budget allocation

[精确v1](https://arxiv.org/html/2611.06372v1)，2+2+2=6。实际读§2、§4、§5开头verifier/priors/policies的八段及§6，不重做221论文survey。已知passrate、独立同成功率/等cost重复attempt、binarysuccess/staticbudget，marginal p(1−p)^k使invertedU，不是新发明经典concave分配，也不描述单次tree/self-correction内部budget。无verifier的uniform与有verifier后unsolved RR不是同一baseline。

多stored-pool replay以及一次新采样：相关模型同题past outcomes形成history prior，crossfit避免本题testoutcome泄漏；exchangeable prior下四种受测policy无明显普遍增益，不能说所有adaptivepolicy都不行。learned verifier falseaccept/未见新题弱prior会耗尽收益；尝试相关、可变latency/FLOPs、frontier/open-ended任务未覆盖。tempering权重部分posthoc、survey LLM-assisted筛入未全独验，lower-bound prevalence不完整。只采用条件预算/信息瓶颈反证，不授权放弃真实困难请求或通用难度阈值。

## 第二批 — 06255 LeNO（仅text-to-image）

[精确v1](https://arxiv.org/html/2611.06255v1)，2+1+2=5。实际读§3.1–3.3、§4.2与§5，只检查T2I路径；protein应用不进入项目研究。冻结few-step generator，另训anchor-conditioned Gaussian residual transport，norm-project保原anchor norm；LocalGRPO在同anchor多action比较scalarreward，ratio在投影前action density上计算，不要求implicit corrected marginal可计算。

Gaussian prior/norm-preserving transition/sigma>0和有限二阶矩下的KL上界是tractable regularizer，不是训练必达rewardtiltedtarget或质量保证；实践groupnorm+clip是surrogate而非原目标精确求解。训练/推理须同stochastic transport/noise scale才继承界。SDXL-Turbo/SANA-Sprint的reward与GenEval是特定评价，selection/training花费多次generator/reward；NFE比较不等同墙钟/全生命周期成本。state-independent控制仍同训练协议，仅改conditioninput；过大/过小sigma均有坏侧。仅报告amortized noise-space设计，不采用“无rewardhacking/所有diversity无损”推断，不跨入science。

## 第二批 — 06108 VITAL

[精确v1](https://arxiv.org/html/2611.06108v1)，2+2+2=6。实际读§4、§5.1–5.3/5.5/5.6及Limitations，未审全部RL附录。按step保importance anchors，连续非anchor段换固定latentplaceholders；gate显式步回馈token embedding、latent步回馈hidden state，仍是逐步AR不是省掉所有forward。curriculum LM/gate训练后可RL，hybrid action ratio包含gate；Qwen比较只正确性reward与小模型正确性/简洁性reward应区分。

正文“top-gamma”与Eq2 empirical gamma-quantile/大于阈值的定义存在口径含糊，未核code，故不采用精确保留比例或其单独因果归因。Qwen无RL版本更短但accuracy更差；RL与baseline监督/预算差不能全归gate。noise-injection stress不证明真实任意longdecode稳定；总reasoninglength包含latentsteps不是只计可见token，更不是实测latency/energy。GSM8K-derived训练与有限small-model math/OOD、最大3B仅SFT未完成RL，限制规模迁移。仅报告conditional latent/explicit接口，不将anchor当可读忠实CoT或普遍性能保证。

## 第二批 — 06055 Fixed-dimension softmax complexity

[精确v1](https://arxiv.org/html/2611.06055v1)，2+1+2=5。实际读§1.1/1.2开头七段、§2.1、§3.2及§9，未审全维度递归/全部几何证明。rowmax shift后远离log-window的exponential tail可控制，平面以range/moment aggregate、高维以不交Cartesianblocks降维；不是任意删key而保持exact结果。Theorem1.1为固定d/r、rationalencoding/magnitude/error有界的LasVegas期望bit复杂度；softO藏poly_d精度及常数，r增加有线性因子。

arbitrary positive temperature可吸入query数值界，非无条件constantcost。固定d的小维近线性不等真实head尺寸/可增长d通用近线性，superconstant维仍有OVH条件hardness；固定维最佳已知上界匹配BMIP不等optimal exponent已证明，两向同维blackbox reduction仍是猜想。staticquery预处理固定keys/bounds不解决growingKV，microheads建模能力/硬件实现仍futurework，无实测GPU对比。只报告复杂度适用域与结构选择，不取代现有attention实现。

## 第三批 — 06082 Fast adversarial training / EMA guard

[精确v1](https://arxiv.org/html/2611.06082v1)，2+1+2=5。读§3.1/3.3/3.4、§4–6。ResNet/CIFAR有限设置下single-step训练loss/clean行为看不见PGD robustness崩溃，raw–EMA插值揭示目标失配；设计joint coupling base后依赖validation PGD-10下降触发EMA离散reset。不是所有SGD drift定理，§3.4三proposition明确informal/带无持续偏置假设；不采随机噪声平均方差公式为网络级证明。

BN recalibration是观察该EMA效果的条件；vanillaFGSM的EMA也会漂移，不能救。base新增clean/adv coupling的三forward费用和guard自身复用既有val成本分开，dataset couplingweight需重调；CIFAR100/TinyImageNet正式guard不触发，收益不能归reset。只有4/4/3seed、某collapsed run的validation看不见test失效，零CO不保证零失败。有限图像robustness不外推LLM safety或通用训练回退配方，仅报告loss与独立接受域分离的具体反证。

## 第三批 — 05942 Reward budgeting

[精确v1](https://arxiv.org/html/2611.05942v1)，2+1+2=5。读§3.2/3.3、§4、§5.1/5.2/5.5。组内减minimum、按positive gaps重分固定reward总额、居中，all-equal组跳过；binary reward/independent on-policy下未clipped scorefunction才对应finite-G凹目标。generalreward仅额外regularity下asymptotic shifted-logmean，理想nonshifted estimator的rate不能借给实际G8，KL target/effective sharpness也不能当完整clipped更新的唯一因果机制。

Qwen3-8B/Llama3.2-3B、DAPO-Math17K、G8/32prompts，评估Qwen平均accuracy与Llama pass@8不同；8response测decodingvariation不等8trainingseeds。主每配置一seed，plateau训练长度/数值判据/主表checkpoint规则未披露，不能把“最终”当渐近最优或等compute。reference-free另ablation、不保证clipping全局trustregion；只报告advantage构造和有限稳定性证据，不以熵非唯一解释宣熵无用。

## 第三批 — 05835 Pathwise-budgeted routing / ADP-HT

[精确v1](https://arxiv.org/html/2611.05835v1)，2+2+2=6。读§3、§4.2–4.4核心/界条件、§5.1及§6，不审全部EC推导。每call回后才知输出费用，ledger过线后停止后续服务；**允许crossing call超剩余并计成功，不是硬不超支保证**。coarsened Kbit length intervals训threshold exceedance heads，monotone envelope选first-safeedge，score用成功UCB减由剩余任务/花费路径调整的shadowcost；retry按已花本题费用和新状态重估。

quantile allowance界依赖confidence calibration/localtail/gridcoverage，不是joint adaptive controller的end-to-end pathwise证明；empirical topedge可被超，fallback不构成硬上界。更多K有估计/离散权衡，实测覆盖finegrid下降。warm-start数据不计test budget，五replicates共享warm日志、各budget cell相关；宽model菜单、horizon/verifier/prices限制比较，tightbudget完成数非免费全生命周期效果。仅读已采用MATH/GPQA协议，不把commercialrouter或理论最优普遍化，不采正文举例产品spec为独立事实。仅报告后付费预算/重试机制。

## 第三批 — 05724 Parallel Reconsideration

[精确v1](https://arxiv.org/html/2611.05724v1)，2+1+2=5。读§3–5、§6.1–6.4与§8。learned self-query在原位置修feature，one-pass仍向后长tree；gate估额外一pass可恢复性，bid用到达概率/不确定性分配有限reconsider pool。两个路径co-forward只在memory-bound小batch余量下低开销，不是额外forward免费。训练保one-pass无条件loss、停深度权重/stopgradient及balance项，混合深度KV训练配合serve；新增child经原globalcut/target verifier，不取代验证或改变目标语义。

三target Llama3.1-8B/Qwen3-8B/Gemma3-12B，H200/SGLang与EAGLE3.1 matched budget，七benchmark和所测batch最多16；不由平均acceptance或“productionengine”授全部负载SLO。更大两层drafter虽acceptance涨却更慢，直接说明acceptedlength不等净收益。未读全kernel/code/所有预算附件，因此不搬headline百分比为一般性能，只有有限drafttime allocation实例、仅报告。

## 第三批 — 05655 SAE correspondence / OT

[精确v1](https://arxiv.org/html/2611.05655v1)，2+1+2=5。读§3.1/3.2、§4.1/4.3、§5.3/5.4及§6。energyweighted dictionary、指定decoder/activation/causal geometry下entropyregularized transport，用同plan分解整体cost与latent分配；Pjk/aj和Pjk/bk不是同fraction，transportcost也不是语义身份或相同因果作用证书。

jointdocument bootstrap重算cost与两marginals以保同样本协方差，不能按token独立重采。假设fixedtrainedSAE/固定字典和epsilon、positive energies、iid documents与有限moments；trainingseedvariation另算，不由渐近coverage授小样本/rare-doc准确。四小语言模型/有限width与topic差异可取消，TinyStories结论不全模型同向，regularization/selfcost会改值。仅报告表征比较/不确定性合同，不把SAE similarity或总cost小当同一功能。

## 第三批 — 05591 C-GRPO：有限实验与中心保证争议

[精确v1](https://arxiv.org/html/2611.05591v1)，原2+2+2=6不改。初读§4、§5.1/5.5/5.7后发现具体理论矛盾，**只深入受影响§4.3/4.5及AppD.1/D.2和有限反例**，未扩全证明或其他附件。可描述的工程分支是按APS singleton或code verifiedsuccess扩展rollout group、周期重校准/zero-variance pruning；不能采用headline finite-sample selected-stop/单调budget保证。

- Eq6与D.1把L=ceil((n+1)(1−delta))截为n，却在lowerbound步骤反向写成L≥未截值。具体允许情形：n=1、delta=.1、完美closed-form policy使gold频率1，APS分数就是连续Uniform(0,1)；q为一份cal score，新iid score低于它概率1/2，不是至少.9。此反例由本文score定义直接得到，不是运行复现。
- D.1称first-success score因localpassrate连续所以没有atom，错误：j*/k仍离散，未成功亦score1；即全部不成功时coverage=1，超过n=200、delta=.1所写upperbound .9+1/201。APS未抽到gold也保atom1，U随机化未消去它。并非否定正确处理ties/边界的普通conformal方法，而是本文精确陈述/证明未闭合。
- D.2以平均accuracy改善推score一阶随机占优并不成立：pi0所有prompt成功率.5，pi1的60%prompt成功率1、其余0，平均升.6；k=4 code score≤.5的概率却从.75降到.6。故不能从该mean假设推出普遍quantile/预算单调。更小threshold也可能形成emptyset而非singleton，未补成普遍停止定理。

现结果自己明确同cal选delta/quantiles、每budget无multiplicity修正，复用cal与policy drift；建议split/multiplicity方案不倒填成已跑保证。多数4–8B LoRA/300steps/n200–400、单次点估计差数pp可属噪声，训练rollout节约不等总wallclock；batched offlinecal与released小batch成本不同。报告仅保提出的adaptivebudget与原协议下有限实验，中心coverage/monotonic保证隔离为争议、不入Books、不用反例删去其他有效边界。重开需修正orderstat/ties、匹配实际adaptive loop的有效保证及修订协议实测；不要求泛读全旧版或可选代码。

## 第三批 — 06854 Visual Token Routing

[精确v1](https://arxiv.org/html/2611.06854v1)，2+2+2=6。读§2、§3、§4与§6，未核所有附录。current/previous同region视觉features经MLP Bernoulli gate筛token，保originalposition/text/actions，周期fullanchor避免永久丢区域；router与Qwen3.5-2B jointtrain以action CE/full/blind参照及adaptiveweight取舍。不是纯pixel-diff/低分辨率，更不是所有visionencoder费用消失；anchor选择/保留比与吞吐需分开。

只支持CUA-World训练/OSWorld等有限任务，以及36games heldoutrecordings的next-action预测；后者不等live闭环游戏成功。single2B、K10/B10与特定分辨率不授任意模型/长任务无损。weighted Ldeg与unweighted ratio约束不是同一表达，dual-update为所述训练策略，不采全局最优约束求解证明；gate scaling的梯度也不标成unbiased离散梯度。正文未采用speed/cost倍数，避免在未核完整hardware/precision/batch时外推。仅报告按任务动作保真选择时空token的有限机制。

## 第三批 — 06840 Same-noise count evaluation

[精确v1](https://arxiv.org/html/2611.06840v1)，2+1+2=5。读§3、§4/5相关同noise/细noise对照、§6–8与Limitations；不审全部counter/LoRA/fig附录。固定object+noise后改number，same-noise order只在counts不相等的pairs计方向，需同时报告ties/变化幅度并与新seed/无关措辞编辑及带人类计数噪声的looseestimator参照，不能由单exactmatch或relativeerror区分“不准但响应数词”与“完全不响应”。本文不是count-aware generation新配方。

五openT2I/单object模板/up-to30、每model16types人类计数、densecrowd moderateagreement，counter需人类校验；QwenImage4bit/非native resolution和sampler不同，不按排行榜解释架构优劣。SD3.5-M的同layout但count变化反证不等所有model或‘噪声决定一切’，CLIPprobe可读number不保denoiser可控数目。noisedgrid注入改善计数但损imagequality，且是条件probe非公平免费替代；保其受限有效性，不授所有数词>10都失灵的通用门槛。仅报告测量盲区与配对控制。

## 实际采用复核停点

二十四项必要层已完成且对应正式Report唯一行/完整证据段均实际读回通过（R13/R15）；第二批三句窄纠亦已真实核回。05591中心保证具体争议不用于正面证据或Books。只核采用，不第三Methods；此处不授日级完成，其他家族普通待办由canonical负责。
