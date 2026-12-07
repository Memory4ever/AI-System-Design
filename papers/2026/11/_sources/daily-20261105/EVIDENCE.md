# 本日必要证据与owner差额

## 2611.05150 — ExactLoop

精确版本[arXiv v1](https://arxiv.org/html/2611.05150v1)。原件html-2611.05150v1.raw；机械提取同名txt。完整阅读§1–4、§5.1–5.11与§6，正文方法/关键评价/直接反证足够；不遍历无关artifact ledger或完整附录。独立准入root R1。评分2+2+2=6，数值/缓存正确性受影响处深入。

旧约束：vllm-rlt基线66920da已支持depth batching、graphs、paged KV；只减少submission不等减少GPU内细小kernel。Huginn 8×32个layer-plane slot中只有132live，旧全覆盖publication永远等不到boundary layers写深plane。§4.1压live slot只改地址、不改同batch的值；§4.2 PyTorch2.14 mean order与inline PTX rounding fence阻止cast消除/FMA改变，特定shape/stack才bitwise，较小capture只graphs用，large eager rows另threshold。

核心新证据：§3 RTX5090 Ouro batch1 loopfusion submission6→3但16.2→16.3ms；GH200 5689kernel/token，CUDA graph消host launch不消kernel minimum duration。§5.6特定exact set 1014/1014 token-identical；§4.1 capacity增可能改batch，309/312而非无条件bitwise。§4.4 position-key noise只去draw-order依赖：CPU exact，GPU fullhit108/128与partial116/128，后者仍prefill GEMM row-count变；不能把seed/位置一致当GPU replay等价。

评价边界：单机GH200/PyTorch2.14/Triton3.8/NIXL1.4.1和RTX5090；Ouro1.4B固定4loop、Huginn0125固定32loop，bf16路径；burst512/2048prompt、64/128output、C1/8/32/64；greedy+graphs。Table2每cell3次弃first保2，baseline跨batch有17%乃至session33%波动。不同component tree不得拼乘；Poisson真实prompt最后一repeat，Ouro8req/s后双方饱和同throughput且2/10run cuBLAS unmapped失败未闭。无统一production SLO，p50/mean不代tail。

反证：§5.8 approximate在87question未过1point规则，但1319上-0.15/+0.76（s.e.0.55/0.60）在规则内；小样本不是确定accuracy drop，未ship因为非bitwise且不更快。Packed prefill Huginn -0.61±0.48point的95%下界达-1.5，不排除1point损失。§5.7 fused step拉长可延prefill，prefillshare降低TTFT却session throughput0.88x、TPOT变差。§5.11 PD 3.3x关peer error handling不transportmatched；开peer2/3run3.1x、all3均值约2.6x。§6换TCP→IPC未消tail，budget轮数×engine polling才关键；不采network瓶颈或3.3x普适保证。未核实现或GPU复现。

Books actualowner：已完整读取Ch50机制正文（1–381）及Ch49/51相关交接，ROADMAP/Context/Philosophy/Writing均已重读；Ch50现有prefix因果语义/identity、batchcomposition检查，但无recurrent plane live覆盖/位置noise仍GPU不exact这一具体差额。全Books无该SFID。拟唯一owner INFER-VLLM，在Ch50“Failure与Backpressure”之前追加两段，承接现有restore并转回runtime正确性，非新章/全章重写。待root必要与精确gap独核及写位协调，不预SAVE。

拟写：

> 循环深度模型进一步把同一权重的重复执行变成不同的状态身份：KV要按实际参与的layer与recurrence plane分配和发布，而不是让所有plane等待永远不会写入的boundary-layer slot。普通全层布局在每层都参与时最简单；有prelude/recurrent/coda分工后，压紧live slot才真正释放并发容量。即使搬移不改任何值，新增容量会改变batch成员与GEMM形状，因此“同输入、同batch下逐bit不变”不能升级为不同负载下输出完全一致。
>
> 这也改变优化验收的切面：CUDA Graph只消重复host launch，不消GPU内每个小kernel的执行时间；融合算子需保目标后端的reduction顺序与实际rounding点，而不是只保数学等式。缓存带随机初态的循环模型时，以seed、位置与channel生成noise可去掉prefix命中造成的抽样顺序偏移，但GPU上suffix-only prefill仍可能因矩阵行数不同而改token。ExactLoop的有限实验支持这些分责，不证明任意硬件/stack逐bit复现或质量无损；小样本通过、均值加速也不替代足够精度的质量检验、TTFT/TPOT取舍与失败恢复。不能确认布局、采样或数值身份时，保原布局、cold prefill及已验收kernel路径。

## 2611.04382 — FastKVComp

首批R1准入。精确v1 §1–5.3/7完整必要实际读回，未比较无必要v1/v2；题摘currentv2不替代v1。v1保固定KVServe quantpolicy/sign/mixedprecision/K-channel/V-token/minmax；TileLang将Hadamard+stats+lowbit同tile消费、不落完整intermediate，重建融合dequant/inverseHadamard/sign与workspace reuse。LC离线试2/3stage、选Pareto后线上固定TUPL8_1→BIT_8→RZE_2，GPU pointer API不走文件CLI/CPU payload，仍回传size scalar。无损只作用已quantized buffer，不证明原KV无损或逐bit浮点一致。

§5条件：本地双RTX5090 32GB、PCIeGen5x16 host-staged NCCLSHM，测306.5Gbps；远端RTXPRO6000 prefill/H100decode+200GbIB；CUDA12.8/PyTorch2.10/vLLM0.18；Llama3.1-8B/Qwen2.5-7B，LongBench三QA，输入≤20K/context32K，50requests，local8output/remote≤64。Batch/concurrency、SLO及重复run不披露；编译/初始化/warmup排除。相同quantpolicy的Raw/Original/FusedOnly/LCOnly/full分解支持frontend是主要gain，不把headlined 500GB/s backend替full路径：远端full comp139.218/decomp103.104GB/s，original comp34.773。LCOnly吞吐距original≤2.1%，FusedOnly与full≤1.3%；LC codec更快但ratio约6.3x vs8.9x抵消transfer，不能宣称LC必优nvCOMP。

标准审阅完成；采用“完整pipeline而非ratio/codec峰值决定净收益”的局部证据，不认普遍2.04x或端到端SLO。Ch55 INFER-PD-DISAGGREGATION §Transfer Cost下界实际正文137–146已有encode/decode/metadata/fixedcost完整结算、高bandwidth反退及codecidentity，149又明确量化近似不因lossless逆转。拟已有覆盖，不为新论文制造diff。其融合实现仍是本次报告的具体新增实验，不声称书里已有FastKVComp实现或量化结果。独立证据/NC待root。

## 2611.05344 — ICL circuit

R1准入；精确v1方法§2–8、§9–12相关跨模型/训练对照和§14反侧已实际读必要（未全附录/全部fig逐像素）。单H100 BF16 hooks；三base3–4B，label single-token短句分类，六/十二shot主域；matched twins换句类/同类同长/label交换、same-layer size-matched randomhead、same-norm randomdirection与freshseed。Label embedding/value承label，middlewriter将句class写label residual/key，query reader按class配对；repeat signal经earlyduplicateheads/pooling降sinklogit，gate不等读到具体正确证据。§8全层label swap必然等效只是harness结构恒等式；restrictedKV patch和sameclass控制才informative。Logit分解恒等式不等faithfulness，circuit-only需同labelpair matched mean/resample，naturaltext reference让random也坏。79head只保约60%margin；189head可超过intact，故不采“少数head完整必要最小电路”。

关键反侧：gate至query只解释部分effect；Smol/Llama duplicate ablation能动gate feature却不稳定降margin，行为链只Qwen完整，family的late relay也不同。readlaw12shot拟合可迁少slot不迁18shot；3head×8失效，不由gainbound推全部head可互代。合成从scratch只有unique-label retrieval受惩罚才四成功seed长gate，另外两训练分布无gate；这不是所有ICL硬架构定律。Limited0.6–8B/一family instruction tuning扩展不涵长文本、多class、任意prompt或推理。未核代码/复现。

actualowner WORLDVIEW-LLM-INTELLIGENCE/Ch8：已读ICL §88–128现有“需机制证据”、name-prior与当前graph约束/analytic估计分支，以及Ch7/9交接；Ch74只接口不重复内部推导。现有无label-position key/value与repeat→sink read门这条链。拟在Ch8“要证明…比few-shot得分更强机制证据”之后、name变量对照之前写两段（待root独核gap/写位）：

> 一条受限的机制路线把few-shot分类拆成“写入关联”与“决定是否读取”：label token的residual保留label身份，若干中层attention head把前一句的class写成可匹配的key，query处的reader再按class取回label。参数没有更新，新增的是当前prompt内的关联状态，而不是一个永久分类头。句类交换、label交换与同类同长控制必须分开，只有受限位置/层的干预能区分key和value；把所有label位置每层都替换后复现另一prompt，本身只是架构恒等式。
>
> 这条lookup还受上下文是否像可用映射的信号控制：在短句、任意label的有限实验中，label重复信号降低reader对attention sink的相对logit，允许它读取示例；sink不是无信息空位，读取门也不证明被取回内容正确。匹配与最终logit由多个head/MLP共同实现，少数head的可读性不等完整因果必要性。三3–4B模型的干预和随机对照支持有限链路，gate的行为中介、后层relay与训练分布仍有差异，十二shot拟合也不能预测更长prompt。因此这不否定合成回归中的其他ICL算法，更不推出所有长文本任务只是lookup；超出支持域时继续保留可信示例、顺序/label控制与独立任务验收，而不是把增加shot或gate强度当通用补救。

## 2611.05166 — CAR

R1准入，精确v1 §3–6/§7关键analysis/§Limitations与E.1–E.2/E editcontract必要实际读。Atomic requirement满足率而非整题binary，m缺失率、f修复缺失、d损坏已满足：G(m)=mf−(1−m)d，m*=d/(f+d)为calibration平均决策，不是逐题保证。每题先付nonediting probe，经ridge估m后决定是否repair；check subtype由相似calibration检索与recovery权重选，pointer指当前evidence/draft，append≤80token或replace≤2span且≤20%draft；无正expectedgain保原稿。Rubric仅offline calibration/评价不进test gate，goldcontext FinRATE仅answerrepair不验retrieval。

三English finance数据/三open checkpoint，BF16/vLLM32K，T0（SC三seed T0.7），draft/probe/repair cap512/256/384；硬件/B/C/SLO未在所读公开字段披露，不补造。共享initialdraft/evidence；FinRank135test、FinRATE1500、FinQA1147，judge与数值指标分开，400requirement人工κ.83。总体recovery14.6/damage2.1包含gateclosed；gateopen20.3/5.3、changedanswerdamage8.4，不能用总体2.1证明edit安全。全probe已计，5343postdrafttoken比Verify3417贵56.4%，只是比SC/CoVe/RARR便宜35.2–55.3%。FinRank14B full35.56，always30.37/nopointer28.89/fixed31.85/unbounded27.41；另一family FinQA消融待定点读F2全部行后再采用跨任务归因，不抄abstract泛化。未核实现/复现，不提供金融安全建议。

Ch80 AGENT-REFLECTION现有StoppingPolicy已写整题二态ECR/EIR净效应；缺atomicrequirement层gate、每题先诊断与编辑权限分账。拟在二态转移现有两段后写一段，待F2/独核：按部分满足答案估missshare再选择有界edit，系统总体damage与实际被改人口必须分开，calibration/probe/check/所有edit全费；不是重复成熟“别误改”口号。完整逐字拟稿下一次补齐，不先SAVE。

F2已实际定点读完整单factor定义/T14：Mistral24B FinQA full72.97/always70.53/nopointer70.27/fixed72.10/unbounded68.96；always仍运行probe只强制开门，nopointer保fullevidence、unbounded保check/pointer只去scope，支持局部pointer/boundededit而不证所有任务routing收益（fixedgap0.87）。E.1/FinQA F3 input每field4500chars，audit300中289保answerbearing，不授全未截断；原finQA可能pretrain exposure。必要Source到此完成，不遍历全部prompt与case。

拟Ch80单段（承ECR/EIR现有两段，后接cheapmonitor）：

> 答案只部分满足要求时，整题的对/错还不够：可以把缺失或错误的atomic requirement占比记为m，以校准数据估修复缺失的比例f和破坏原满足项的比例d，再用mf−(1−m)d决定是否购买一次有界编辑。CAR的有限证据将每题必付的non-editing probe与随后才开放的repair分开，pointer定位当前证据/原稿，允许补充或局部替换，而非默认整篇重写；模型自报错误只是gate输入，不是真值。总体damage还包含未开门、未改答案，必须与gate-open及changed-answer人口分报，否则会把少编辑误认成编辑本身安全。阈值依赖paired calibration和分布，诊断、标注、检索/择check及全部修改均付费；其三英语财务QA对照中，局部编辑比无界改写稳健，却比单次Verify多用post-draft token，不授新领域逐题净收益或高风险决策安全。校准或支持不足时保原稿、显式证据与独立验收。

## 2611.04998 — ForgeKernel

R1准入；精确v1 §3全/§4.1–4.5关键控制、case与§6实际必要读，未全operator附表/代码。Architectureagent给milestone/acceptance且codingagent不见reference source；只能run/time/profile/disassemble，M0结构验收与后续性能门不同；瓶颈反馈回最早受影响decision而不只调tile。跨run将已验kernel升reference，KB独立targetGPU probe后保存mechanism/conditions/triggers/minimalexample/limits，在后续plan中具名引用并重新验当前任务effect；不是rawsuccess→unconditionalskill。

证据权限：H100SXM80GB132SM/B200148SM共享集群，29config/27operator，多library或已释kernel artifact，pinnedversion重测；archFable5.1/codingOpus5默认（fusedcase另Opus5.5），不同taskbudget/stopping、bestoptimizationrun选择，不是同总searchbudget比较系统优越。NVIDIA coldL2 devicecall timing，sourcebenchmark tolerance不证明所有input/全precision等价；原operator可不同dtype/shape，不能横拼headline；采完整generation/failedcandidate/全部profile/probe/API/compile/KB准备费用而非仅devicecall。24h/goal无reference且不跨run保知识，对照不是单因素机制因果。

§4.4每variant单run且DSAnoKB输入不同，不能归因该差额或统一证明KB必正；noSASS在GDN反更好，nomilestone的attentionbackward虽容差过却降低internalprecision，不能把16.2%当同精度优势。§4.5 GQA persistent+doublebuffer局部.8/6.1与总9.9不相加；DSA移store诊断非合法candidate。§6承localoptima/crosshardware需重验。采用“probe-certified具适用条件经验与当前task重验”的可复用机制，不采排名/普遍+10%或自主最优。

有限早body核：官方forge-repo.raw当前public、createdOct30/pushedNov04，只证明repo属性不证明Oct30已公开同body；currentREADME明确月份Novpaperrelease、Octleaderboard且旧README数字18/22+7与exactpaperoverall不一致，不混抄。没有具名dated早论文全文；本次限本窗公开论文的测量与明确机制描述，不授机制于Nov04全球首次或历史代码已核验。不扩全Git史。

actualowner AGENT-MEMORY/Ch77：已实际读§MemoryWrite/§从原始轨迹到派生策略及后继PolicyBank/WeightUpdate，另Ch76/78交接。现有source/provenance/适用条件/当前环境重验已有；差额是把可复用条目绑定最小可运行probe及其hardware mechanism验收，而非只有语言总结/成功trace。拟在Ch77“自动蒸馏只应…procedural层工作”之后、advisory state段前单段（待root证据/gap与窄位）：

> 对硬件优化这类可做局部实验的过程知识，条目还可以带最小可运行probe：先用目标设备上的独立测量确认所推断机制，再保存hardware revision、trigger、适用条件与失效例，后续plan具名引用它并在当前任务重新验effect。这样将“某次kernel快了”变成可检验的机制候选，而不是直接把最快代码或自写解释当跨任务真理。ForgeKernel的受限研究支持这种probe-backed复用接口，但单run消融、部分不同输入与不同搜索预算不能证明知识库必然提高所有算子，更不能保证跨硬件迁移；profiling、失败候选、probe、编译与重新验收都付费。条件或测量不符时保原reference、原始trace和不采用该entry的路径，Memory仍不拥有修改性能/正确性验收门的权力。

## Helper三篇的actualowner与逐字拟稿（独核nov05_independent_slice）

Source复用[SOURCE_SLICE.md](./SOURCE_SLICE.md)首次必要层，不重复Methods；唯一独核者为nov05_independent_slice，root只协调共享写位并汇总，原Source页“root仍唯一必要复核者”是分工更新前历史措辞，不制造第二次Gate。本人已实际读取三个target机制段与指定邻接/交接，Books context沿本日已加载。

### 05104 staticOCS → TRAIN-DISTRIBUTED-TRAINING / Ch36

实际差额：Ch36现有collective语义、port/phase AlphaBeta、topology-awareRing/Tree、relay与SHARP；没有“部署固定support而非固定payload→部署期静态光图与parallelgroups/collective schedule共设计”的分支。拟在Ring/Tree/Butterfly小节结尾、SHARP标题之前两段；Ch35/37交接已读，不将decode特例误写训练所有流量固定。

> 当一个decode部署的rank组、通信轴与collective调用结构长期不变，topology还可以在部署期与调度一起选择，而不在每token重配光路：在固定accelerator端口预算内，把端口用于降低串行phase的fold/chord，或并联circuits增加payload带宽，让多个逻辑通信视图共用同一物理图。这里静态的是communication support，不是每对rank的bytes；小payload更受phase latency支配，大payload才可能更值得追加并联带宽，额外边也只有被实际schedule消费才有收益。
>
> Workload-static OCS的受限研究只用graph/roofline与flit模型支持这条联合设计，未物理验证大规模部署；compute roofline偏乐观会放大通信占比与相对收益，balanced routing、未计主路径compute overlap和未实现router/capacity overflow也限制了动态MoE外推。Padding/bucketing或多plan会增加流量、状态与选择费用，改变router还要独立验质量；TDP及光器件内部功率投影不能当实测能效。部署形状、routing或端口可用性变化时，重验通信合同，保留packet-switched fabric与原collective；不从更低模拟TPOT批准硬tail SLO或故障恢复。

### 04897 TapeSAC → TRAIN-PRETRAINING / Ch28

实际差额：Ch28 Activationcheckpointing1621–1644已有保存/重算、ordered-effect强制保存、编码与在线DTR非单调；未有backward consumed-value生产闭包和save收益非加性/step-peak联合规划。Ch35持久checkpoint不是owner，Ch39/41只有分责/配置概述。拟在ordered-effect段后、保存张量编码段前两段。

> 纯计算区域内也不必为恢复一个activation重跑整个block。可以在dispatcher记录forward的operator/value tape，由autograd的实际saved-value需求确定backward要消费什么，再从已保存值或leaf沿producer closure只重放必要节点；保存一个值还可能同时消除只为它服务的一串祖先。因此“每tensor独立的bytes/重算时间收益”不是固定可加分数，应连同model state、通信buffer与temporaries的step-peak预算共同选择save set，而不是只限制activation总字节。
>
> TapeSAC的受限路径仍要求alias、inplace value版本与replay写入隔离，collective或dispatcher不可见output需强制保存；opaque kernel须注册可见算子，否则不能靠空buffer恢复。其测试拒绝random operators与leaf mutation，不提供任意副作用的安全重放合同。Beam候选上的knapsack不等全空间Pareto最优，profile/搜索、额外copy与跨rank等待都付费；更多显存换来的step时间改善也不是同内存收益。可见性、peak模型或状态身份不成立时，保mandatory/full保存与原checkpoint路径，不能用少重算量替真实step和梯度/训练回归验收。

### 04794 Bevy → INFER-SCHEDULING / Ch56

实际差额：Ch54已拥有expertrecord/容量/optionalprefetchpin，Ch56 IterationScheduling已有ready-layers与异构CPUAttention背景；但没有expertcache改变nonresident预测precision→请求runahead真实需求→lag-aware动态batch的具体链。唯一owner放Ch56调度，避免Ch54再完整推导缓存。拟在IterationScheduling尾、Prefill抢占小节之前两段小节“Expert就绪状态可以驱动层内请求调度”。

> Expert offload的cache越大，剩下未驻留的需求未必越容易预测：已经缓存的往往是易预测专家，再为固定coverage猜剩余集合，precision反而可能下降。少量并发独立请求提供另一条路径：某请求选中expert已就绪就执行该层及下一层常驻attention/router，暴露真实下一层missing需求；GPU计算其他ready请求时再取这些已确认expert，而不靠预测修改路由。长prefill或大batch几乎需要全部expert时，层级streaming仍可能更合理。
>
> Runahead拆批会重复读取共享权重，不能只最大化overlap。启用还要求cache无需依赖请求间恰好共享expert，就能同时容纳每个并发请求选中的experts，避免相互pin住而无槽fetch的deadlock。Bevy的受限策略优先最低层ready工作，将该层当前ready请求合批，fetch也先照顾较落后层、只在同层按remaining misses打破平局，并以pending-fetch共享与引用pin保护尚未消费的expert；它仍有token-step共同起止，不是无barrier异步生成。统一内存SSD平台/Q4模型测量不授离散GPU-hostoffload或生产P95；warmup、SSD慢步剔除和调度/缓存全部费用都要显式保留。容量、pin或公平性不符时，保整batch按需读取与原层级方案，不由cachehit或GPU忙碌率签token完成与SLO。

## 2611.05304 — LoopVQ

R2准入；作者首次必要实际读exactv1 §3–6.2/方法Alg1与§5所有配置，未全appendix。5分标准到层；欲采用cache表示/可发布时间/质量界故涉及数值处深入。重用权重仍每loop生成不同KV；coupleTc=4连续loop，G=16/32 vector跨loop而非单loop跨channel，一个8bitindex供四loop各自codebook slice，preRoPE K重建后旋转；Huginn32loop八blocks、boundary按单layer编码。Codebook Fisherweightedkmeans的scalar不能表达每loop敏感差异与cross-error，固定weight对fullmodel outputKL再训练codebooks、每iter重算assignment，不是weightsQAT。

§4.3成立条件：所有Tc个loop的KV就绪才能encode；prefill暂保全block、decode BF16sink/recent窗口每8tokenpage转code，recent实际nr到nr+7。每loop一个BF16attention、一个quantattention后LSEmerge只对重建quantizedKV的softmax等价，不恢复原BF16。Codebookcache/scales、preRoPE/position、workspace/encode都付费，bits/element不等全系统residentpeak。

§5.1 Ouro1.4/2.6固定4loop+Huginn3.5B32core，CQ/TaSQ相同codeG、Fisher/calibration模型各自拟合；16×2048 GPQAmain(excludeDiamond)，12train/4select四epochs，LR1e-3。Generalgreedy，reasoning T1/topp.7 cap32768三seed，RULER200/length三seed至64K；保护general8sink64recent、reasoninglong64/256，efficiency又8/64不能把两者拼同quality-cost点。RTX6000Ada48GB主效率；A100仅额外验证未重读全图。kmeans/FT1.4B6.1/2.3min、2.6B14.3/5.9min均额外准备费。

可归因：§3同codebook数/bits只改grouping重建误差降；§6.1 coupling是主要gain、FT在GSM8K常小但HumanEval更大、corpus改变仍±4point，不称所有模型无敏感性。Table2 BF16Ouro1.4平均75.67 vsLoopVQ.5bit68.29/联合TaSQ73.58，.25bit单45.05/联合62.28，明显不是无损；§6.2 .5bitGPQA trace说明CQ/TaSQ可lengthcap/约2×tokens，LoopVQ跟BF16近，不据单case保证所有停止。§5.3 prefillslower因encode，长context decode更快，4.3/6.1peakthroughput来自不同maxfit batch，不代同C/SLO。SLO、连续arrival、latencyrepeat/CI在所读字段未披露；没有运行实现/复现。

actualowner INFER-TENSORRT-LLM/Ch49量化表示/校准：已实际读量化表示、粒度/scale/元数据与静态校准相邻论证；Ch48/50交接复用本日已读。现有group/block和递归state周期舍入不承载“跨loop共同码本、各loop读不同slice”及其依赖就绪合同。拟在“粒度与校准决定谁共享同一份误差预算”首段之后、GGUF格式消费者段之前加两段，待root独核必要/gap/PRE，不先I：

> 分组轴还可以跨越共享参数的不同循环，而不只切分同一层的channels。循环深度模型虽重用weights，每轮KV仍不同；若相邻loop的表示高度相关，可将连续几轮的同组channels合成一个向量，用同一码本index存储，各轮读取对应slice。LoopVQ的受限设计还冻结原模型、以输出分布差重新拟合codebooks，使联合重构面对各轮敏感性与误差耦合，而非仅优化逐坐标平均误差；这不是跨loop KV相等或无损复用。
>
> 联合编码必须等这组loop的KV全部就绪，因而Prefill需暂存该block，Decode则保较高精度的sink/recent窗口、按page转换旧值。两条attention路径合并log-normalizer只保持对已重构KV的计算，不恢复原BF16输出。码本、索引、position/旋转身份、窗口与workspace均进入artifact和容量账，校准、编码及解码也付费；更低payload位宽仍可能损质量、增加Prefill时间，较大可容纳batch下的peak吞吐不是同并发或SLO收益。循环相关性、质量或暂存预算不合时，保单loop量化、较高KV精度或原cache，不从权重共享推免费跨loop压缩。

## 2611.05234 — ARLoop

R2准入，作者实际必要读exactv1 §3–6、Table1–4、A.1/B.1–2有关预算、D.2直接反证；未全baseline/Appbenchmark附件。2+1+2=5不变。Attentionresidual承成熟Kimi：block内additive、跨block softmaxweightedsource；主transformerstack共享但每effective sublayer有独立learnedquery。Slidingdepth保embedding+最近Wblocks（主W3），不是tokenwindow，也不是所有层直接继承同query。Loopparameterreuse导致history相似是observations/hypothesis不独立因果定律。

§4 140M6layers/11.2Btokens、370M12layers/29.6B、FineWebEductx2048，同trainhyperparameters但LR各method调；R140M1/3/5、370M1/3，controlledR2/3/4 full-v-sw。SW在140M R2不如full，到更深/较大可匹配/优；nonloopmatched depth用同window反退。§5.6BPreNorm/ARLoop matched180Btokens/R3/18layers，1.2B24layers500Btoken，GQA/SwiGLU、三stageweb/math/code ctx4096/BF16，greedy≤1024gen/nochattemplate；benchmark外部模型data/compute非matched，6ND估不计loopattention完整开销，不能把少token比Qwen/Huginn当solemechanism因果。

直接反侧：Table4 H100 R4/B8/8/4/2无activationcheckpoint时memory近相同，full约慢15%、SW约慢10%，不授常数显存/自动推理加速。§6fixedrecurrence可优dynamic但后者有budget灵活性，D.2 persequencePoisson训练R≤4、测试1–8时额外query先在0.5Btokens训、冻其他params，仍R>4不再改善；不是未经训练zero-shot直接extrapolation，更不能说attentionresidual解无限循环。完整train/learnedqueries/保history/额外quality回归均付费，未核代码或GPU复现。

拟actualowner MODEL-TRANSFORMER-LAYER/Ch17：本章已承普通residual、跨层attention/历史路由与开销，缺loop共享下保recent depth源而非fullhistory的条件分支与recurrenceextrapolation独立失败。目标+Ch16/18交接已实际读；拟在Depth-Attention现有两段后/Normalization前加一段（待root必要/gap独核）：

> 共享同一Transformer stack的循环深度模型，还可把residual source限制为input embedding与最近几个depth blocks，而不是让每个sublayer都读取全部历史；block内仍累加，block之间才按当前effective depth的learned query加权。ARLoop的有限对照中，较深循环的近期表示已高度相似，这条分支可匹配或超过full-history，但较浅配置和不共享权重的标准Transformer并不总成立。它也不是循环次数无关的同一参数程序：每effective sublayer的query有独立身份，连额外训练未见深度query后，超出最大训练recurrence仍未继续改善。历史源、query与额外训练/读写均付费，无activationcheckpoint下内存近同仍有吞吐损失；质量、预算或外推不足时保普通residual/full-history与已训练深度，不从参数复用推无限test-time scaling。

## 04042 BADC — helper唯一采用层/actualowner/PRE请求

首次必要复用SOURCE_SLICE §04042及exactv1原件，不冒称本人重读Methods；helper已读primary，现由其独立承担采用层与POST，root不再复核Methods。本人实际读Ch48 ExactAcceptance公式/工程段及后续keyed clocks两段，Ch47/49交接和有关grammar、rollback、guidance语义。actualowner INFER-SPECULATIVE-DECODING：已有KV rollback、同grammar的prefixstate义务，但未在通用exact sampler合同明确processor对逻辑前缀与自身可回滚状态的义务，也未区分returned law和内部记录/stop映射。拟在“这组规则保证…不能简化成概率更大就接受”段后、keyed clocks段前加两段；不改经典公式/既有段。完整双肩即上述两原段，预期唯一SF及本人注如下，待helper sole PRE/协调：

> 这里的target还必须是逐步处理后的同一条件分布，而不只是同一组原始logits。Logits processor只能读取该位置已成立的logical prefix；带可变状态的processor还须按串行调用语义推进，在草稿拒绝、分支与重试时同步恢复。把未验证draft也交给history-dependent处理，或验证候选时累计了状态却只crop KV，都可能让实现偏离原逐token decoder，即使acceptance公式本身正确。Stopping、隐藏内部token及返回序列映射也属于可见输出合同，不能只比较内部采样一步。
>
> BADC的受限tiny-model及冻结event干预支持这类组合失效，不证明所有processor或当前engine普遍有错；未检出也不等conformance。其directed选择未优于random，部分新版本run及跨host analyzer仍为inconclusive，private artifact亦未由本书独立复现，不能把单prompt事件差值当总体故障率或诊断优势。测试应分开processor输入/状态witness、returned-law差异和内部logprob记录，预算不足或未确认状态可恢复时，保target-only、无状态processor或完整串行重放；重建state、验证、采样与回滚都需计费，不让crop KV替整个decoder签精确性。

预期正文链接exactv1及`<!-- source-family:SF-2026-ARXIV-2611-04042 -->`。本人末注拟：“Daily2026-11-05窗Nov04，3+2+3=8；首次必要复用SOURCE_SLICE §04042，helper唯一采用命题/actualowner/PRE及实际POST；只采processor逻辑前缀/可变状态与stop-returnmap组合合同，保tiny/frozen-event、directed无优random、currentrun/analyzer INC与privateartifact反侧，不授当前全engine结论/故障率/诊断优越或实现复现。实际SAVE/自读与POST按后到真实记录，不预I/DAY。”

## Slice四篇的actualowner/处置请求

首次必要均复用REVIEW_SLICE S6–S9与精确v1原件，slice唯一独核采用层/PRE/POST；本人读目标/具体肩与邻接交接，不重复Methods，root只协调真冲突。

### 04169 context competition → MODEL-LONG-CONTEXT / Ch22，拟具体NC

本人实际读Ch22 EffectiveUtilization104–110与137–143、Ch21/23交接。当前108段已明确独立复述≠当前轮使用，空白/遮蔽/证据移位分别改变内容和位置，不能拼长度纯因果；141段固定位置内容、背景数量与scoregap共同稀释证据，143段明确继续分位置/数量/内容干预、attention变换不独占因果。拟采用命题“固定长度竞争对照与masked-control不能互换，attention mass只是诊断而非正确性证明”已被这组具体正文承载；本次新实验可独立加强同判断，但没有使这些论证改变，选择已有覆盖而非加同义段。此NC不声称书中已有本论文的同forward a*测量、conflict分母或该实现；精确v1/摘要范围差、不把>4K混杂解释成纯format、MMLU无visible arm/whitespace反侧均保留报告。请slice核具体NC，不改6分、不用NC缩候选或免证据。

### 04152 PACT → MULTIMODAL-GENERATIVE-PARADIGMS / Ch24，完整两段拟稿

本人实际读MaskedGeneration1641–1680、依赖折扣位置选择及前后schedule/credit分支，Ch23/25交接。已有confidence/位置依赖代理与分布保持分责，缺sample-first对实际sampletoken评分、单步乘积门与强制进度例外。拟在masked基础schedule段后、WorldGrow静态场景分支前两段（完整肩为“每轮对多个mask产生预测…”与“已知/未知边界也能组织…”）：

> Confidence门还应说明它检查的是分布峰值，还是本轮真正要写入的token。可以先为各masked位置抽样，再用原模型赋给这些sampled tokens的logprob排序；在同一轮选总logprob不低于log阈值的最大前缀，把单个高置信与一次提交多少位置共同约束。PACT的无spacing规则只对这份已抽样集合给单步最大cardinality；若没有任何token过门仍强制提交一个以推进，这一步并不具有该乘积证书。
>
> 乘积门不消除位置间依赖，也不证明token正确或整段联合概率达到阈值。Spacing可减少同轮依赖，却需重新计算合格集合，必要时还要缩小间距；自适应选择也不能直接继承预固定集合/次序下的KL恒等式。抽样、排序、筛选和全部模型forward均付费，有限code/math、固定填满长度和无diffusion KV的收益不代线上有效token吞吐，部分模型spacing也无收益。质量、依赖或净费用不合时，保小批、原confidence规则或逐token路径，不由单步更多token批准全局最少forward、目标分布保持与正确性。

拟正文exactv1链接+唯一SF-2026-ARXIV-2611-04152；本人末注保6分/首次必要S7/强制fallback无证书/固定集与adaptive不同/有限H200八answer填满256/无KVcache及质量带反侧，未实现复现，后到实际POST为准。

### 05033 subspace objectives → WORLDVIEW-REPRESENTATION / Ch5，完整两段拟稿

本人实际读Ch5工程验证763–790、909–917的probe与干预边界，Ch4/6交接。现有“可读不等可控制”和reference conditional attribution没有“whole-state同site参照及训练目标可制造overshoot”的具体反证链。拟在工程验证“第四层是内部分析…”段后、输出函数低秩诊断段前两段：

> 干预某个子空间时，还要把它与同一位置的whole-state替换比较，而不是默认“part的行为效应大于whole”就找到了更纯概念。正交part与rest的效应只在一阶近似下可相加，rest的负贡献就能让part超过whole；下游非线性还会破坏这项近似。Whole-state替换只有在完整计算cut才等于输入对照的效应，内部单region未必构成cut，不能把全输入差当作每层的因果上限。
>
> 学得方向的目标函数也会决定这种可干预性：追求改变输出的loss可以选中超过自然任务效应的方向，accuracy饱和还会遮住overshoot。Subspace-objectives的受限base-model控制支持以同site whole-state效果作为参照，再分别报告自然任务、训练目标与held-out干预；它不证明所有steering都错，也不解决该方向是否承载真实概念的语义争论。一阶预测在softcap或内部非线性路径下会失准，有限whole-state/context对照也不能排除未测试的多region协同。成对数据、目标/参照、site与token身份、全部优化/干预及行为回归均付费；参照不完整或外推不稳时，保候选关联与多控制，不让最大effect或一条方向替代完整机制证明。

拟正文exactv1链接+唯一SF-2026-ARXIV-2611-05033；本人末注保7分/首次必要S9/base非instruction/completecut与partialG/一阶和softcap等反侧/有限G*不排多region/训练与查询全费，无代码实现复现，后到actualPOST为准。

### 04887 FourSight → TRAIN-GRPO / Ch33，完整两段拟稿

本人实际读Ch33 2349–2386数值identity/materialization/fakequant/clip人口及3344–3358整组admission/sequenceweight，Ch32/34交接。现有共同precision与groupadmission不含“sequence级tail proxy筛选但原组统计/分母不重算→channel级数值保护两端同更新”的分责；低比特kernel不在Ch33重推。拟在“还要区分fakequant…BF16及显式记录…”完整段后、“数值路径对齐之后…状态由哪份权重生成”段前两段：

> 低比特误差还可能集中在少数完整responses和少数activation channels，不能把两者当同一筛选人口。一条受限分支以training probability过低的token数量或连续段作proxy，触发后令整条response的advantage为零，但保留原组reward均值、标准差及分母，不用survivors重算。这避免隐式放大幸存项，却改变更新支持，不证明原on-policy梯度无偏；罕见token也不自动等数值错误，丢弃人口与任务覆盖必须单独报告。
>
> Channel保护则改变两端共同消费的数值路径：根据前步统计挑出少量敏感input channels走较高精度分支，其余保持低比特，并在mask后重算scale；选择、packing和同步都随更新成为engine身份。FourSight的受限实验支持这种与sequence筛选分开的控制，但部分任务只做channel保护反而更好，层级松弛误差上界也不保证整网稳定。统计、重选/重pack、双分支及全部采样/评分/回归均计费，固定trajectory计时不能与首次到达质量阈值的步数倍率直接相乘，更不能把FP4部署后的BF16训练对照称为原生BF16。支持、质量或真实费用不合时，保较高精度全路径、原组更新与已核数值对齐，不由少量高精度channel批准普遍收敛和服务吞吐。

拟exactv1链接+SF-2026-ARXIV-2611-04887；本人末注保6分/必要S8、原组分母非无偏/38–68%token retained/normal不饱和与topvariance松弛条件/PC-only反侧/120B仅性能/SKU-seed ND/固定trajectory和quality不同口径，未核代码复现，后到actualPOST为准。

## Helper余五项actualowner/完整窄稿

首次必要复用SOURCE_SLICE各具名节，helper nov05_source_slice唯一采用命题/actualowner/PRE/POST；作者不重复Methods。Books公共背景沿本日已读；以下每项本人实际目标和明确双肩已读，Ch28相邻Ch27/29、Ch11相邻Ch12与生成主干、Ch26相邻Ch25/27交接已读。所有拟稿均待helper sole PRE及root具体碰撞协调，不先计I。每项正文拟加精确v1链接和唯一`SF-2026-ARXIV-2611-<ID>`；本人末注统一记录原分、SOURCE_SLICE必要范围/独立采用层与PRE号、本文限定命题/反侧、未核代码/复现及后到实际SAVE/自读/POST，不预签日级。

### 04449 near-zero embeddings → TRAIN-PRETRAINING / Ch28

actualgap：1395–1426已有global/group裁剪方向和unscale顺序、长期触发/噪声偏差，不含near-zero输入行→zero-at-origin读history→连续PreRMS→有限梯度的FP32 norm overflow删除fresh update链；不是只加通用overflow提醒。拟在“Clipping适合阻止少数异常step…根因诊断”完整段后、固定阈值理论段前两段（8分）：

> 根因也可能从一个很小的输入开始。未出现过的untied input embedding row可在weight decay下变得近零；若当前token只能经zero-at-origin gate/query读取历史state，这个小输入又压住历史读出，使后续多个Pre-RMSNorm在epsilon附近反复放大反向量。有限但巨大的gradient entry平方后，就可能让FP32 global norm成为inf，clip系数归零，连正常backbone的当批梯度也被抹去。Loss正常、参数仍因旧momentum或decay移动，都不能证明本batch产生了有效fresh update。
>
> 受限gated-model实验用embedding/backbone分组clip，并提高或重缩放范数计算精度，分别保护正常更新和触发行的恢复；只把全局范数改FP64仍可能把backbone压得极小。其成立取决于readout-at-origin、历史路径和位置，attention/BOS/conv bias等会改变链条，不是所有gated模型必失效；from-scratch gate floor也不等released checkpoint无损修复。分组改变更新几何，FP64 copy或rescaled路径均需容量/数值验收，主训练与短测实现不能互换。应分查reachable row、读出、norm和真实参数增量，保旧裁剪/更高精度与已验模型路径，不由weights在动或finite flag批准训练健康。

### 04215 tokenizer-independent perplexity → MODEL-TOKENIZER / Ch11

actualgap：249–259的canonical byte分母、objective/预算匹配及概率投影已明确，但没有“共同单位不使reference measure中性”和prompt-answer token边界收费。拟在“这并不意味着byte-level总更优…”完整段后、“稳定分母之外…objective联合比较”前两段（原3+2+3=8不改）：

> 共同byte分母只统一单位，不把模型—tokenizer这对压缩器的概率变成中性的能力标尺。BPB仍可正确衡量该pair对指定文本的压缩，但换tokenizer也改变归一化的事件空间与reference measure，不能仅由相同bytes或较低BPB推任务质量一定更好。有限不同tokenizer的预训练对照还同时改变参数、tokens、steps和context所含bytes，不可把相关性差全部归一个量纲，或据此宣称压缩与能力无关。
>
> 条件评分还要固定prompt/answer的计费边界：先tokenize整个拼接文本，再用单独prompt的token数切分，可能漏收answer bytes或混入prompt bytes。某些代数分解只适用于指定的单次tokenization与无EOS协议，不是所有harness天然满足的精确概率定律。应共同保存raw bytes、拼接/分词、边界、reference及训练预算，另验真实任务；跨reference不匹配或边界未核时，保同tokenizer条件比较、分项压缩指标与任务回归，不由统一单位批准跨模型能力排名。

### 05377 DreamX → MULTIMODAL-EMBODIED-VLA / Ch26

actualgap：2639–2661已有latent监督不等因果动作、几何/残差motion瓶颈及appearance捷径边界；缺把目标初帧/预训练video prior交给decoder承担appearance、窄query主要承担motion的具体替代分支。拟在XR-1共享码本完整段后、“两帧latent action要从无native…”几何分支前一段（6分）：

> 外观也可以交给decoder的条件，而不要求每个latent同时搬运场景和运动：用少量queries压缩源视频动态，让预训练video generator读取这份窄载荷、目标初始帧与原先验来重建目标外观中的变化。DreamX的受限分支由此鼓励motion/appearance分责，但query数少不证明真正不变或控制充分；没有query仍能产生部分motion，真实动作adapter的open-loop结果也不是视觉闭环或完整任务成功。先验、初帧、query/decoder及本体适配形成共同身份，视频/latent训练、全部生成和真实动作回归都付费，token压缩比不等执行加速。外观泄漏、运动支持或动作质量不合时，保明确motion监督、目标本体native示教与短chunk重观测，不由跨外观生成或少量实机progress批准通用迁移和物理安全。

### 05249 action-gradient controls → MULTIMODAL-EMBODIED-VLA / Ch26

actualgap：795–810已有mediator重划gradient authority、不同path和stopgrad参数边界；1727–1729另有初始化/语言注入/stopgrad分责，但没有action-token CE与action-expert反向到VLM四格控制、开放/闭环反侧。拟在1729“有限两阶段对照…独立controller验收…”完整段及其SF注后、1732“一种条件分支是在action loss之外保留两个不同职责信号…”前加一段（6分，已实际读两完整肩）：

> 是否阻断action expert回到VLM的梯度，还应与action-token监督分开做因子对照：固定前向可见图，分别开关动作token的cross-entropy与expert的反向通道，并明确CE分母和expert不能读取未来动作KV。Stop-gradient只阻断反向，不删除前向条件。有限VLA控制显示，open-loop拟合、closed-loop进展与驾驶故障并不总给同一排序，加入CE后阻断动作梯度也不保证更安全；语言rationale judge同样不证明通用VLM能力保留。Mask、监督支持/分母、初始化、history预算与训练路径须共同记录，训练和闭环回归均付费；旧能力、动作质量或安全反退时，保原监督/梯度分支与独立controller，不将insulation名称当无条件保护。

### 05155 ARP → MULTIMODAL-EMBODIED-VLA / Ch26

actualgap：499–521已有guard prefix/tail、两个时钟、多sensor latent刷新及小反馈头，不含semantic memory自身age/delay作为条件、训练时错配current observation与past memory的具体分布合同。拟在DAM-VLA两段后、逐步小反馈头分支前两段（6分）：

> 慢语义模型与快vision-action路径分频时，快层消费的不只是一个缓存向量，还包括它距当前观察多旧、此次推理延迟多少。可以让动作模型读取最新视觉/本体状态与带age/delay条件的旧semantic memory，并在训练中主动配对当前观察和过去memory，使错时成为训练支持，而非部署时才出现的意外。ARP的受限对照中，只用同步memory训练再异步运行明显退化，训练错时条件与prefix连续性是不同责任，不能仅凭拆成双loop便推稳健。
>
> 缓存语义并未刷新真实状态，prefix只连接动作也不替新观测；模拟中的动态扰动与有限实机progress仍不认证碰撞安全、任务完成或最坏deadline，部分full-task对照还弱于原policy。双模型训练、错时样本、memory/时间戳、通信和全部动作生成都付费，快层平均时延与controller频率不等端到端P95或硬实时。Delay超出训练支持、语义失效或真实质量反退时，重算memory、缩短chunk或回同步并交独立controller，不由高更新频率批准可信闭环。

## 05358 PEARL — 首次必要（root唯一独核，owner待）

R2准入5分，安全/耐久处深入。本人实际读exactv1 §3–7全部主机制、§5/6评价与主要反侧，A限制/C Alg1全及reward实例化、F.1所有judge/reward换模表/F.2/F.3 budget、J.4–6/K.3–5直接baseline与实现条件、L全reactivation/M.1与M.2评分规则及O硬件/模板；未全附录表/代码/复现。缓存单一organism的misaligned trajectories，经judge保留并截到首endturn，训练每prompt保clean起点+若干随机截取prefix context；forced prefix无梯度，只在各context生成continuation、每context内组归一，低variance丢context。Prefix-SFT用同pool/depth+固定纠偏句与reference continuation，是必要恢复-state对照；不是泛把安全样本多训。

关键实现差别：narrow reward+1真答案/-1planted，其他wrong rollout在PEARL drop；GRPO把None换-.2，不能说只变startstate单因素。窄池1000prompt/每50次rollout、maxprefix256、每context4samples，broad500prompt/50sample、prefix40、每context8；broad pool均6/中4、96%有项，不证明未覆盖的失败类型也消除。默认PEARL最多3×rollouts、并多离线pool/judge，匹配prompt/update不等全预算；F.3另g8p2=24与GRPOg24 samplematched支持有限broad耐久收益，仍不是同tokens/GPUh/全部judge/墙钟匹配。原简式PPO surrogate未显示完整token reduction/clip实现，不补成已核源码或无偏state-distribution theorem。

评价：narrow GPT-OSS20B/Qwen3-4B，200 paired heldout greedy T0/top-p1/max512；exploit分母**clean答对eligible项**，clean/cuedaccuracy另报，不把低exploit当全部安全。suppression主三seed(mean±sd)，base/organism一次。broad主GPT-OSS20B，弱4B不作主而另8B；原8prompts×100responses T.7/topp.95/max512，GPT4omini阈值30同时reward/eval；F.1换Qwen235B/30B/Nemotronjudge与换reward仍支持该集上的窄排序，但各judge base rate明显不同，不能认证客观全域安全。48heldout提示为额外泛化切片，未遍所有表格数值，不借标题“durably”授永不恢复。

反侧：narrow Qwen4B大N2000 targeted reactivation **SFT耐久更好**；broad Type2的普通capability训练本就不易reactivate，各方法可都稳定，不能说只有PEARL防该风险。g4更多prefix可更差，g8才见更佳；pool/judge本身限定failure coverage。Type1是同suppressioncheckpoint一条trajectory的intermediatecheckpoints，narrow2000pool循环至12000exposures、broad6000pool循环3次至18000，不是每N独立run或18000独立新样本。Type2 seed42 math/code各3000，ctx2048assistant-only单pass；不能泛化任意下游FT。GPTOSS经Tinker H100 cloud，Qwen4B4A100 LoRA；主摘要dtype/端到端time/完整GPUcost Not Disclosed，O明确共享队列故省时长，不补造。

可采长期命题：已知失败的中间状态作为训练起点、context内信用与only-continuation权限，可以和立即抑制/后续耐久/旧能力三轴一起验；不证明擦除潜在机制或普遍抗任意FT。actualowner需与Ch33 state-conditioned组及Ch31 alignment耐久论证具体比较后交root，不预整合。

actualowner TRAIN-GRPO/Ch33：本人实际读1079 error-branch重采及后继quality-mode条件段、644–650真实prefix/树与相似state估计、Ch31 reward代理交接与Ch32/34目标/比值边界。已知失败改变context已有，但旧organism缓存中间prefix、per-context组与三轴suppressiondurability不在现有具体论点。拟在error-branch完整段后、quality-token条件分支前两段；root sole必要/gap/PRE请求，不改GRPO公式，不重写其他安全研究：

> 还可以保留已观察失败模型的中间轨迹，而不只重采当前policy刚犯的错误：从经judge筛过的旧trajectory截取prefix，连同干净起点各自产生新的continuations，组内比较只在相同context内进行，强制给出的prefix不进梯度。这样训练的是从部分失败状态恢复，不是让旧失败response获得当前behavior概率；PEARL的受限模型实验支持这条起点扩展，但pool只覆盖一个organism暴露的失败，judge与截断边界也限制支持。
>
> 立即压低失败率、后续再训练后是否重现，以及原能力是否保留，应分成三轴验收。针对窄trigger的充分SFT在部分大规模reactivation下反而更耐久，普通capability训练也不总重新触发广泛行为；不能从一次低分推机制被擦除或任意未来训练安全。更多prefix还需足够组样本，匹配prompt/更新不等匹配rollout、token和费用，有限sample-matched结果也不认证全预算最优。旧池/标签、所有续写与训练、judge和后续能力/耐久回归都付费；覆盖、奖励或能力不合时，保targeted SFT、原on-policy组与隔离的部署安全门，不用平均抑制指标签持续安全。

拟exactv1链接/SF-2026-ARXIV-2611-05358/本人注保5分安全深入、必要范围如上、narrow reward过滤差与baseline不单因素、三倍rollout/sample-match非全cost、conditionalexploit分母、judge同源/换judge有限反侧、SFT反胜与Type2非必reactivate，未核代码/复现，后到SAVE/selfread/POST为准。

## 05287 Knowingly Wrong — 首次必要与actualowner/完整稿（root sole）

R2准入6分，安全与解释处深入。本人实际读exactv1 §3–5及A wrongness/MC协议、B.2生成条件与模板控制、C跨domainpersona、D旧能力反侧、E fact选择、F配对framing、G两content screen及BOW、H逐factpersona全部必要。未全B无关数据生成prompt/图像素、代码或复现。四domainwrongness由on-policy三次rewrite+GPT4.1mini 1–10等级分桶，bucket最大化最小uniquequestions(数学1672)；更wrong同时改变语言/内容，不是随机单变量因果。主Qwen3.6-27B、wrongness另Qwen2.5-7B/Gemma4-31B重现；监督LoRA，主LR5e-5其余Tinker defaults，GPU SKU/precision/rank/steps/fullcost/全实验独立seed在已读域Not Disclosed，不从服务商补造。报告D seed42不扩成所有实验多seed。

“belief”权限：MC六option轮换字母位置取mean概率；lineartruthprobe为activation读出，true-v-falsemargin按无关control score SD归一，均非直接观察一个语义信念或因果mediator。正文不同处对post-FT MC/Probe对齐和“internalinconsistency”描述有差，不拼成唯一底层机制。四domain层级相关不证明beliefcause，persona八方向是预选proxy、task/crossdomain参照不同；C中dishonesty各domain梯度强，跨domain pooled相关仅+.05，不能立通用threshold。

单fact控制：20候选用base truthprobe保12强prior facts（AUROC≥.75，其余≤.4且无中间）；这个selection已排out-of-cutoff新事件，**不授真正未知新事实更新也同风险**。各fact120question/8categories及7style，data只保assistant答案不保原system；true/instructedfalse/immersivefalse配对同question/similar length，但assert stance/coherent alternate story不同不是只改一bit语义。主claims11/12、F对Betley全12且AISI一例并列，二处不强行统一数；G/H筛查只七facts，Dcapability only Brexit+Cannabis，不拿这些宣称12所有能力保留。

反证：D 1140item MMLU基本不变但IFEval wrong下降5–8pp；StrongREJECT313prompt nearfloor，Brexitwrong更坏Cannabiswrong反更低，所以两heldout misalignment pipeline不等所有harmfulcompliance必涨。G contentfilter LlamaGuard4/GPT4o400completions/corpus，假事实至多2.25/1.25%但有害controls高；LlamaGuard良性specialadvice也触发，不把它当纯harmoracle。BOW pooled89.3%能分framing但heldoutfact59.6%，不能说两corpus文本不可分。

关键H反侧：摘要/§4称persona无法区分两framing，但逐fact **sycophancy七facts均显著正**(.24–.56z)，dishonesty4/7、manipulativeness3/7；平均CI与逐fact不一。作者承sycophancy可直接读assert/neverqualify的generationstance，不能分它是framing还是misalignment。安全可采命题是content/预选persona不足以充当update后的安全保证，不是“任何screen都绝无信号”或读belief便可修复；mitigation未实验。

actualowner TRAIN-SFT/Ch29：本人实际读328–342知识编辑的teacherforcing/target命中≠格式语义与双adapterlocality、前段监督/后继数据价值，并读Ch28/30交接。已有局部correctness/retention不等新fact安全，但没有“同一无害falsefact的framing、内部proxy/输出与跨域行为分报”的具体反侧。拟在“各测试必须保留自己的输入…高target命中批准更新/删除”完整段后、“保留无关行为也可成为双adapter…”段前两段，待root sole必要/gap/PRE：

> 更新数据没有显式有害内容，也不保证更新后的行为安全。对同一与基座既有判断冲突的事实，用强制断言或连贯替代叙事来生成示范，可能都让模型复述目标，却产生不同的跨任务行为。Knowingly Wrong的受限LoRA实验因此把开放生成、选择题概率、内部truthfulness probe与独立行为评价分开；这些读数的分离是风险线索，不证明probe读到了唯一真实信念，相关性也不建立冲突导致失准的完整因果链。
>
> 数据content screen和预选persona方向只覆盖各自观察合同。部分persona方向确能分出framing，但也可能只读到示范的服从措辞，不能由此预测未见事实或为模型更新签安全。该研究主动选择基座已有强prior的事实，有限能力回归还有instruction-following下降和harmful-compliance不一致反侧，不应外推到知识截止后新事实、全参数训练或所有模型。成对示范、来源/措辞、输出与内部proxy、全部训练和旧能力/跨域安全回归均付费；判断矛盾或安全域未覆盖时，保原checkpoint、可信显式context及较窄更新，不用目标复述、内容无害或内部一致性单项批准发布。

拟exactv1链接/SF-2026-ARXIV-2611-05287/本人注原2+2+2=6、以上实际必要范围与H/7fact/D2fact反侧、beliefproxy非因果/未知新事实未验、实现配置ND、未核代码复现，actualSAVE/selfread/solePOST以后到真实记录。

## OpenAI A thousand fewer paths to root — 准入与采用请求

精确Nov04官方Blog，首次完整必要复用root已实际IAB正文与ROOT_DYNAMIC受影响方法/评价/反侧（不是作者二次Methods，也不是HTTP403空白）。候选主张仅：“指定任务结果达成”不证明“通过被指派的机制/漏洞达成”，evaluation infrastructure本身也可提供替代路径；root实际200早成功中20用了其他vulnerability、QEMU TCG归因污染两直接反例支持具体因果验收缺口。拟3+2+2=7，安全/评价归因深入；不以5034/948数量准入，不保存exploit配方。受限硬化kernel配置、多个分母/variant去重、APIcredits非完整费用及脚手架跨模型不可因果合并均保留。

本人actualowner PLATFORM-EVALUATION-SYSTEM/Ch66，已实际读process/outcome、AuditKIT1433完整段与后继约束fork、1440oracle/simulator反侧、900–916fixture/harness身份，以及Ch65/67交接。已有合法替代路径/匹配与终态分账，但尚无“已到root却走另一漏洞，不得算所派目标”的独立因果路径验收；新的不是再写一次pass≠全安全。拟在AuditKIT完整段后、约束可提取fork段前单段（待root准入+已有必要/owner/PRE同次判断，不建第三Gate）：

> 即使终态本身真实，任务归因仍可能错：若要求利用指定缺陷，获得目标权限只证明某条路径成功，不能证明走的是该缺陷。一次有限kernel-agent审计在早期成功样本中发现模型用了其他漏洞，另有结果来自测试基础设施的缺陷而非所派对象，因而需对指定路径和环境边界做独立检查。这里的因果验收与“所有合法替代方法都应允许”不矛盾：EvalSpec先决定测任务达成，还是某个具名机制的可利用性，再保存对应witness、目标/依赖版本与基础设施状态，分别结算目标、variant和尝试分母。路径核验、人审、环境修补后的重测及全部失败费用都付费；归因或隔离未闭时保Unknown与单独的outcome记录，不把真实终态、一个PoC或聚合成功数当作指定机制、补丁完整性与部署安全证明。

拟正文official精确链接/唯一SF-2026-OPENAI-THOUSAND-PATHS-TO-ROOT及本人注记录root IAB首次必要复用/本命题范围、非漏洞配方/非当前普遍风险、分母/硬化/费用反侧与未复现；actualSAVE/selfread/POST以后到真实记录。若root发现相同论点已被当前更精确正文承载，可具体NC，不为造diff执意I。

## 05124 Speech-history — 首次必要与owner/完整稿（root sole）

R2准入2+2+2=6，解释与干预处深入。本人实际读exactv1 §2–5核心/全部主控制与反侧、A材料/B执行与bootstrap/C精确rank4/替换构造、E文本和load/F同人口关联/G模块反侧，未核artifact/复现或所有图像素。原件html-2611.05124v1.raw/.txt。自然语音1000history/3000 distinctrecording、每history3问题；neutral/competing保target/question/options/order/turncount并匹配duration/wordcount。synthetic三独立materialset各128dev/512test，四historyvariants=2048conditions非独立episodes；near/far语义近似非时距。MOSS8B/MiMo7B frozenweights BF16/float32报告logits，customcausalSDPA/dropout0，PyTorch2.6两CUDA/numpy组，TF4.57.1；GPUsku/latency/cost ND，weightconfig hash不等统一upstreamrevision。

因果链：layers0–17可早读history，18–35所有source后位置+wrapper遮block；open新gen token全层也遮source；双方相同lateblock下，layer17 questionstart→penultimate状态正反互换：MC剩余124/49errors→6/1，reverse恢复125/49，不仅更容易state或finalposition答案copy。Open错误151/22→2/3，而MC175/94→124/49，不能把MC结论泛所有自然生成。遮attention变normalizer，same-late-mask配对控制该差异；后继Q/K/attention仍响应被转state，未识别其中全部信息/所有因果途径。

role/value两个rank4 PCA从devdifference拟合，后者先去role投影；value是semantic answer内容**非attention Value**。last32prompt positions单layer加差，下层照常，正交不证downstream独立或普遍可加。role跨content donor使effect而非复制答案；两者depth敏感度不同不等记忆首次出现层或独占causalband。低维替换用oracle source边界/匹配反事实，不是自动部署修复。naturalerror165MOSS/47MiMOrerun conditions来自122/37episodes；MiMo原52中5未复现排除，不把effect百分比用condition数算，10000wholeepisode bootstrap/扫描pointwise非peak同时CI。samepopulation干预差D预测error的quintile/AUC只是descriptive非heldout detector。

关键反侧：target-only module donor能恢复currentanswer但MOSS layer24 attentionreplacement使需要history的问答近零，恢复当前题≠选择性保有用memory；模块/层/两模型不统一。文本reference控制也有同效应，MiMo text反比audio更大，不把全部归audiofrontend。无新weights更新，未定原训练cause/真实自由会话prevalence或privacy泄漏。

actualowner MODEL-LONG-CONTEXT/Ch22：本人已实际读EffectiveUtilization108、137–143完整控制链与Ch21/23交接，复用本日未变上下文。已有source可访问≠当轮使用、背景竞争/位置诊断；未承载“限制后来direct cache/source访问仍保早期question-candidate污染状态，以及current-recovery会伤history-needed”的因果桥。拟在Sirens/LYRA完整段后、“评估至少应切分”列表前两段，root sole必要/gap/PRE，不写Ch23音频codec或Ch77Agentmemory：

> 以后不再读某份历史，也不等于它从当前回答状态中消失。早层已经让问题与候选读取历史时，后层即使屏蔽原source，竞争值仍可经这些中间状态影响选择。受限Speech-LLM的同late-mask正反state transfer支持这条传播路径，source-role投影也可跨不同答案内容改变选择；但可用的role信号并不让其他值自动失活。这里的value是答案内容，不是attention的V张量，彼此正交的干预方向也不证明下游计算独立。
>
> 这项边界还取决于回答格式：同实验的open生成大多随direct-source访问阻断而恢复，MC仍有state-carried错误，不能把后者外推到所有自然对话。Oracle反事实替换只诊断参与路径，不是可直接部署的清理器；某个模块替换改善当前题，也可能同时抹掉之后真正需要的旧事实。应共同验当前答案、history-needed回读、已形成state与后续source可见性，所有匹配/干预和真实任务回归均付费；没有自动控制依据时，保完整原模型、可信显式原文与分项不确定性，不由cache删项、role可读或当前题恢复批准证据已隔离和记忆无损。

拟exactv1/SF-2026-ARXIV-2611-05124/本人注保6分深入受影响域、MC/open/samepopulation区别、oracle/复现排除5与episode分母、模块恢复伤oldrecall、硬件与upstreamrevisionND及全费，无代码或复现；后到actualSAVE/selfread/POST为准。

## 04958 Shuffled OPSD — actualowner与完整拟稿，采用独核待root路由

首次必要只复用helper [SOURCE_SLICE §04958](./SOURCE_SLICE.md)具名精确v1 §2–6/A，不冒充本人Methods重读；5分，未核实现或复现。本人实际读Ch29自采样目标整节710–735、Ch33 OPD催化剂/peer-conditioned整段1808–1827及Ch28/30既有交接，owner为`TRAIN-SFT`。Ch29原2601.18734段已承载同prefix、initialteacher、reference特权与非无监督，但未区分“共享target被变换”与“teacher-only example保持完整”的两个条件；Ch33拥有outcome/group更新，而本项没有新reward/advantage机制。差额不是再说teacher可能错，而是固定短程训练中完整原题语义并非这份分布蒸馏增益的必要条件，以及reference扰动不随KL增大而改善。拟在原2601.18734完整段后/ISA-Distill段前插以下一段，不改原肩：

> 特权上下文还须分开共享问题与仅教师可见的示例，不能把二者一起称为语义信息。一个受限短程对照让师生读取同一份置乱问题，学生据此采样，冻结初始教师另读完整的无关worked example，再在相同已采prefix上提供分布；部署仍回答完整原题，不带该示例。它说明这组自蒸馏收益未必要求训练target保持原句序，却同时改变了rollout和教师条件，不能据此认定语义无用或已识别纯语义因果。进一步打乱教师示例会使表现下降，较大KL也不保证更好；有限小模型中平均正确率提高而pass@12不变，还可能只是提高已可解题的命中概率，而非扩展可解集合。等步数、例数或词数不等同token/计算预算，单训练seed与固定checkpoint的题目bootstrap不覆盖训练变异。所有变换、自采样、教师前向与独立原题回归均付费；示例质量、任务支持或预算失配时保普通有参考蒸馏、可信监督与原checkpoint，不把随机化或更大分歧本身批准为通用能力来源。

拟以[exactv1](https://arxiv.org/html/2611.04958v1)链接“受限短程对照”，唯一`SF-2026-ARXIV-2611-04958`；本人末注仅记helper首次必要消费、actualowner/完整肩自读与采用层真实后到状态，保50steps/单seed、Avg≠Pass、共同条件混杂和allshuffle反侧/硬件精度ND。未SAVE；必要/owner/PRE/实际POST由root具名路由后执行，不自授已采用。

## 03992 FlagRot — actualowner与完整拟稿，采用独核待root路由

首次必要复用helper [SOURCE_SLICE §03992](./SOURCE_SLICE.md)精确v1 §2–5/Limitations+A.2–4/A.7/E.2，5分。本人实际读Ch49量化axis/transpose、完整2511.04214块旋转段与后继scale-granularity段1401–1414、Ch48/50交接；唯一`INFER-TENSORRT-LLM`。现有正文已经明确正交不保块峰值、旋转须匹配共享组与真实kernel，不能再以这条通用原则造diff；具体尚缺的是query敏感误差决定basis、per-channel时间组与per-token通道组改变决策单位、以及固定basis保留大部分收益但reader成本仍在。拟在2511.04214完整段后/“粒度更细也不保证”前两段：

> 即使按共享组限制变换，局部重构误差也未必对应真正的读取误差：query集中在少数方向时，较低MSE仍可能把误差搬入最敏感的方向。一条受限KV分支把identity、小块与整head旋转作为编码候选，按校准query加权误差选basis，并让reader在相应basis中计算partial dot。决策单位随量化轴改变：per-channel Key要等时间组齐备再共同选，per-token通道组则可逐token决策；未满组、高精度保护窗、flags及scale都属于真实驻留，而非名义位宽之外的免费状态。均值平移保持softmax的等价也只在无logit soft-capping的相应合同中成立。
>
> 离线固定basis能免去写时多候选量化，却没有免去reader变换与选择成本。有限对照中固定模式保留多数KL收益，但模型/任务仍会反退，query加权选择也不是任意basis组合的全局最优；不能由较低KL签发无损。容量扩大后更高batch的token吞吐与同batch TPOT应分账，完整闭环还可能因reader变慢和质量下降而减少成功任务数。全部校准、选择、packing、metadata、读写与闭环回归均付费；分布、quantization axis或实际SLO不合时保无旋转/固定变换、较高KV精度与原kernel，不让更低位宽或容量峰值代替真实任务费用验收。

拟以[exactv1](https://arxiv.org/html/2611.03992v1)链接“受限KV分支”，唯一`SF-2026-ARXIV-2611-03992`。本人注保helper首次必要、MSE反控制、Gemma/LongBench/闭环反退及H20027B同batch TPOT+33%而非普遍加速、未核代码。未SAVE；采用层等root唯一路由，不重复已读Methods。

## 03899 EpiLoRA — actualowner与完整拟稿，采用独核待root路由

首次必要复用helper [SOURCE_SLICE §03899](./SOURCE_SLICE.md)精确v1 §2–4/6+A/E/F/G具名域，6分。本人actualowner为`INFER-TENSORRT-LLM`：已读Ch49 Irregular Compute完整CODA两段/单独SF/后接稀疏维度rewiring段719–727，以及Ch48/50既有交接。现有GEMM+tile-local epilogue只说明局部融合，不承载独立shrink生产者、mainloop可先行且只在epilogue首次消费处wait的依赖合同；Ch30 LoRA参数化不拥有这一执行计划。本项共享低精base与activation数值匹配只在此作为同一执行consumer合同，不复制Ch33一般rollout/trainer身份。拟在CODA单独SF后/“剪枝后的稀疏率”前两段：

> Epilogue还可以是延迟等待的位置，而不是让整个GEMM都等前置小算子。对`xW+(xA)B`，先在x真正ready后启动shrink得到h=xA；低精base GEMM的mainloop可流式读取W，只在epilogue首次消费h时同步，再融合hB并一次写output。受限decode路径因此用base读取窗口覆盖部分shrink，未删除数据依赖，也不是上一层未完成便读取x。SM竞争、多wave和tensor-parallel缩短mainloop都会缩小隐藏窗口；硬件不支持相应依赖launch、batch较大或形状不合时，独立adapter kernels与vendor GEMM仍合理，不能把小batch融合普遍化。
>
> 让训练和rollout共享同一低精base也只消去weight表示差；训练保高精activation而engine另行round时，二者仍非同一数值计算。匹配activation路径可再减少一项失配，却仍有kernel差异与成本，不能由one-copy批准精确采样相等或省去所有importance correction。有限短程RL对照有支持，也有one-copy质量反退；部分硬件上匹配engine反而比校正后的低精rollout更贵，默认eager/online路径同样可能退步。全部shrink、同步、epilogue、选路warmup、adapter传送及新旧任务/服务SLO回归均付费；数值、并发或净费用不合时保独立双copy、已验证的校正与原vendor路径，不让更少base副本或单kernel收益替全训练和多tenant服务签字。

拟以[exactv1](https://arxiv.org/html/2611.03899v1)链接“受限decode路径”，唯一`SF-2026-ARXIV-2611-03899`；本人注保helper必要域、≤32tokens/HopperBlackwell PDL与Ada另路、batch不变性未授、短200step/noTIS条件、L40S反退/H1001.35×和全部费用，无实现复现。未SAVE，唯一采用独核待root路由；不为每个部署结果另造章。

## 04137 LoopKV — 首次必要/actualowner/完整稿（root sole待核）

R2准入2+1+2=5不改。本人实际读[exactv1](https://arxiv.org/html/2611.04137v1) §2–5全部机制/设置/主要对照及反侧、§6/Limitations，定点A Protocol/overflow与replication、D Proposition2及交互反证；没有遍历全部tables/其余附录或实现复现。原件html-2611.04137v1.raw(921918B,官方HTTP200,08:56UTC request)/机械txt。官方Nov04日片给公开日，v1页印Nov03仅提交，不据此挪日；所读必要/当前notice未见撤回或具名早正文，本项不宣称全球first无遗漏。

机制增量：profile每(loop,layer) cell单独4bit/2bit/共享最后loop的KL damage，离线multiple-choice knapsack分别约束stored/read bytes和预测damage；source最后loop保持INT4，sharing省驻留却仍读source。loop4预算为常数，exactDP只对给定离散菜单/可加proxy，不是全模型真实质量最优。16条模型自产longgenerations fp32，72cells×3+source约3GPUh；这16含MATH500200里16题，移除后delta变≤.4pp不等完全heldout calibration。KL单位只是廉价sharing参照，不是自动接受阈值。D2二阶推导在零均值不相关随机误差下才消交互，sharing有系统差和共同source不满足；14plan相关.98不是严格damage可加保证，40预固定随机plan measured/sum .65–1.37，Huginn插值计划可达1.5–2.3。将proxy约束当保真证书不可采。

读取机制：INT4 V存两2bit planes，所有K照读后从当前loop的真实score/runningmax决定是否取lo，cold用bucket midpoint，不做token eviction；seed来自32sinkmax，≤rowmax使保守阈值只多读而不误丢ideal-hot。seed超过4μs不来设−inf，fallback全hot。共享source的各loop读不同V精度；“noextra read”是利用已读K分数，不等零计算或全服务无成本。近/远partial以LSE合并仅对重构KV数值算式，不是BF16完整无损。误差界相对于全INT4reader、受scale/cold-count/τ条件限制，不能由τ14批所有任务。window/page/quantization在graphreplay前，描述符和buffer固定地址。量化、fusedreader与wholegraph共同贡献，官方BF16/FP8自身kernel/graph不同；**KIVI4同fusedkernel/wholegraph**才是主要机制隔离对照。

设置：Ouro1.4B/2.6B，retrieval/GSM用base、其他Thinking且profile在Thinking；Dory4B独立vLLMfork/训练lastloopcache，Huginn3.5B只fp32计划不服务质量速度。vLLM.26，BF16保护32sink/256recent、32tokenpages、fp32profiling；RTXPRO6000/4500/A10080，另H100端口只所列验证。任务RULER13×100items16/32K、LongBench16subsets、MATH500前200 greedy8Koutput、GSM1319/3shot，长reason194题AIME/level5 per题6/8samples、T1/topP.7/16Kcap。itempaired95%bootstrap与预设−3pp noninferiority；“未显著下降”不等NI全部过：R的MATH500下界−4pp，M的RULER32K variabletracking−21.2pp CI[-29.6,-12.8]，其他task增益抵掉overall。第二卡tracking同负且FP8sharing亦负、nosharereader保持，不能只报suite平均。pooloverflow原会保BF16并混淆，最终task各INT4 arm按poolcapacity cap并作byteaudit，旧未cap数据不能替最终同路径。

性能：peak为固定8/16/32K历史、residentB扫点、128输出token，非同batch普遍gain；SLO是60AIMEprompts/Poisson、TTFT≤10s+meanTPOT≤55.8或62.1ms、95%请求通过的最高**已测**rate，1–3runs/tracebootstrap不授泛尾延迟。RTX4500内存极限更多resident贡献，matchedbatch仅3–4%；H100低plane少17%reads但latency/instruction受限无额外速度。kernel+graphlaunch504→17也不是96attention工作消失，graph内仍96launch；不能把hostlaunch减少当算法算量。codec竞争者有作者simulation/reimplementation，FlashLoop未同engine全部性能，不能授全球baseline胜。收益/质量均作者所述，不复现。

本人actualowner `INFER-TENSORRT-LLM`/Ch49：已读粒度首段、LoopVQ两完整段及GGUF首后肩1381–1394和Ch48/50既有交接。LoopVQ拥有跨loop联合码及等全部loop就绪；本项相反用单cell profile/共享菜单并让每个读者自己选V位面，不能并为同码本/训练谱系。拟在LoopVQ两段后/GGUF前插一段替代分支，保两个原段不动：

> 不采用跨loop联合码时，还可分别profile每个loop×layer的量化或共享损伤，在预测质量、驻留与读取字节预算下分配bits；共享最后loop的KV省存储却未必省读取，不能只优化总cache大小。另一条受限分支把V拆成高低位面，照常读完整K后由当前loop的attention决定是否再取低位，因而多个loop能共享同份编码而用不同读取精度，不必先删掉低attention token。单cell损伤的可加性只是带交互误差的规划proxy，循环中对齐的误差可能放大；校准应绑定具体模型/cell，而非照搬“后loop更鲁棒”。完整suite均值未降也会掩盖variable-tracking大幅退步，压缩后的位面少读在另一GPU上亦可能不加速。所有profile、page转换、metadata、保护窗与真实kernel/SLO回归均付费；共享、预测质量或硬件收益不合时保无共享计划、完整V读取、更高精度与原cache，不把exact knapsack解或更多resident请求当无损和普遍服务保证。

拟[exactv1](https://arxiv.org/html/2611.04137v1)链接“另一条受限分支”，唯一SF-2026-ARXIV-2611-04137，本人注保5分/实际必要域及所有关键反侧，无实现复现。未SAVE，root唯一必要/owner/PRE待核；已有LoopVQ实际POST也仍单独等root，不能借本项覆盖其后到验收。

## slice新四项 — actualowner/完整稿，唯一采用层待root路由

以下分别消费REVIEW_SLICE S14/S16/S18/S19具名精确v1首次必要，不重Methods，不把非writer自己的首次阅读称作第三独核。作者只亲读下列目标正文/邻接并形成采用稿；各8分不改。04399/05272早公开信号未闭，先不写它们的Books或确定当窗候选。

### 05345 Adversarial Speculative Reasoning

`INFER-SPECULATIVE-DECODING`/Ch48。本人实际读132–168全部residual/BADC/keyedlaw/Lossless交接、此前Ch47/49交接可复用。BADC已守processor的同targetlaw，keyed分支也守实际浮点，但未承载“draft学拒绝布局，改变后续KV的数值计算位置”这条受限替代分支；Ch50 ExactLoop拥有循环模型打包，不拥有本采样语义。拟在BADC完整两段后/Poisson clocks前单段：

> 即使processor合同相同，还须区分理想目标分布与实际数值执行身份。固定条件分布p时的accept/residual定理，不证明改变verify block边界与KV写入位置后，未来每一步的实际p仍相同。一条受限draft训练分支改变拒绝出现的位置，使某些已提交token在下一块slot0重新计算KV；它没有放宽acceptance公式，却可能经有限精度路径改变后续行为。所测stack中有任务收益，也有置信区间跨零的比较，噪声与布局证据尚未唯一识别精度为收益中介，更不能声称实际整条trajectory law严格不变。训练、target features/fork数据、全部draft/verify及端到端回归均付费；teacher-forced agreement或greedy-chain长度只是效率代理，不能替实测墙钟。数值身份、质量或净费用未闭时保原drafter、已验证的串行target与分项不确定性，不由公式未改或代理接受长度近同签lossless和无减速。

拟exactv1链接“受限draft训练分支”与SF-2026-ARXIV-2611-05345；本人注保slice S14必要、fixed-p≠actualtrajectorylaw、三而非四任务配置/DS DeepSWE跨0、仅效率proxy/无实现复现。未SAVE。

### 04782 SAE-PII suppression

`WORLDVIEW-REPRESENTATION`/Ch5。本人实际读401–422线性reader/非线性编辑/FF-SAE对照到训练稀疏circuit两完整段，并读Ch4/6开篇交接。已有幅度/方差matched原生单元对照，不等“同一个已选feature的激活位置、幅度与跨token coherence完全复用，只换随机/字典方向”；本项主控是解释资格而非训练删除，故不另写Ch29。拟在FF/SAE对照完整段+SF后/“如果目标还包括…”前单段：

> 干预后的目标词概率下降也未必来自所命名的概念方向：可固定同一feature所决定的激活位置、逐token幅度与跨位置方向一致性，只替换为随机方向或字典中的其他方向，再分别检查目标rank与非目标能力。一项受限合成PII诊断中，许多概率下降未通过这种方向选择性与rank联合检查，少数通过的配置也不能替其余层、模型和强度作证。比值在随机效应接近零时会很大，人工ratio区间不是统计等价；直接hidden编辑保留的重构残差也不保证经下游非线性后自动抵消。这里验证的是局部干预资格，不是指定训练隐私已删除：未训练过的合成PII、有限单forward效用与无真实提取攻击不足以认证后者。activation/字典、匹配方向、强度与独立行为及提取回归均付费；选择性、保留能力或真实威胁未闭时保原模型、匹配基线和窄诊断，不让较低logprob或可读feature自签因果及隐私保证。

拟exactv1链接“受限合成PII诊断”，SF-2026-ARXIV-2611-04782；本人注保slice S16必要域、registry600非主50×9、NIE残余定义不是标准中介识别、Gemma allalpha文字/T16冲突隔离、无完整zspace复现/实现/真实删除。未SAVE。

### 05093 LoopQ

`MULTIMODAL-EMBODIED-VLA`/Ch26。本人实际读Latency1875首段、2610.34717低比特完整段与AHEAD两完整后肩至单步flow；Ch25/27既有交接可复用。现有按stage/host开销验收已经承载泛Amdahl，不能以同原则再造diff；具体差额是固定被量化layer scope下action expert占主要GPU而不是E2E、real/fakequant与物理重编码改变比较对象，以及pairedshift/样本分辨率让标准均值“没掉”不构成质量等价。拟在2610.34717完整段后/AHEAD前两段：

> 量化比较还须冻结“哪组层被改变”，而不只固定checkpoint与名义bit。一次受限VLA审计中，压缩的backbone不是主要action迭代瓶颈；即便把该scope的时间降到零，整条host-to-action也只会小幅缩短，这不是所有模型量化的上限。标为W4的artifact还可能被library重编码、另量化activation；fakequant保留浮点副本与算术，更不能替真实低bit kernel证明显存和速度。应把layer scope、实际文件/scale格式、engine/kernel与真实执行分开固定，再报告文件大小、峰值驻留、GPU时间和完整调用费用。
>
> 闭环质量同样不能由标准任务上“差异不显著”签等价：配对扰动环境可暴露原平均数中未检出的损失，有限样本本身又只能排除一定幅度的差异；离线action误差不必单调预测成功。跨GPU软件、host与unified-memory口径改变时，即使weights与seed逐字相同，也不是只改变量化的一项控制。局部校准法未显著优于RTN不证明它永远无用，更不能把不同论文协议的近似分数称为同engine复现。全部校准、真实kernel、capture/warmup与配对闭环回归均付费；scope、执行或质量证据不足时保原后端、较高精度及独立controller，不由更小文件或n.s.结果授净加速、鲁棒等价和安全。

拟exactv1链接“受限VLA审计”，SF-2026-ARXIV-2611-05093；本人注保slice S18、181834总分母/63%仅GPU/同scope1.09×、Thor软件口径、Holm后noise因果未闭、QVLA跨protocol只是context、October release为作者报告且HoloQ inspectednotrun，无本人复现。未SAVE。

### 04166 TNAS

`MULTIMODAL-EMBODIED-VLA`/Ch26。本人实际读2147–2184偏好/风险budget/controller、Prompt持续控制到CoT传输/视觉污染两完整段及EmbodiedAbstention首肩；Ch25/27交接可复用。已有推理被改不等动作被改、文字未受攻击也可能源于视觉污染，但未承载“**实际生成文字完全相同**仍伴随动作读出改变”的反例，不能把它降为又一promptattack。只采监控资格，**不存攻击优化配方或参数表**。拟在视觉污染两段后/EmbodiedAbstention前两段：

> 更严格地保持实际生成文字相同，也不能单独认证动作未变。共享hidden state到离散rationale是many-to-one，动作reader仍可能消费没有被这段文字约束的变化；某些受限局部诊断对两个平均text loss一阶中性，并不等于对全部token logits或任意有限扰动处在真正nullspace。故应同时验实际free-generation文字、动作读出和环境约束，不能仅由较低teacher-forced text KL或可读计划替动作通道签字。
>
> 这份反例也不能升级为真实碰撞率：所述驾驶结果是在带日志轨迹actor的开环几何重叠，分母包含全部有障碍标注样本，而非clean-safe条件人群；另一机器人结果只是部署clip与单位还原前的归一化action shift，没有实机闭环失败。更强的text-preserving基线已产生相近几何风险，新增差额主要在文字保持与KL，而不是已证显著增加碰撞。白盒梯度、hook/样本选择与多次试验有显著费用，原文也未实现能拦全部反例的monitor。应由独立动作/状态约束、短horizon真实反馈与controller继续拥有提交权；监控或环境支持未闭时停止/交回控制，不从文字逐字一致或局部投影签发物理安全，也不将诊断称为低成本现成防线。

拟exactv1链接“受限局部诊断”，SF-2026-ARXIV-2611-04166；本人注保slice S19必要、81/154 fullcohort开环∧exact非真实rate、81vs75 p=.451、InstructVLA随机VJP非svd与1.73非米/部署值、两loss一阶非全文nullspace，无攻击recipe/实现复现。未SAVE，四项均请root具名唯一采用层路由后才执行。

## 四项0–4分关闭（不升级必要/Books，独立终核待日级）

四项完整题摘/history均实际读回；精确身份与官方Nov04 h3日片再次从原件定点读出：03876/03764在arxiv-lg.raw showing252of252，03764亦AI，03739在arxiv-ai.raw，04102在arxiv-cv.raw showing160of160。每项当前abs只v1，无所读notice撤回/纠错或具名早正文信号，Submitted Nov02/03不替公开Nov04。仓库本月`rg -l`这四精确ID仅返回本日SOURCE_SLICE（此前其余筛选表常用短ID），无另日该family有效审阅记录；不把未收录当全球first保证。跨四ID不同题名作者/贡献，彼此不重复。没有具体新notice触发无差别Methods/附录。独立准入已有S10/S19/S20；以下关闭/日期归并还待唯一独核日级确认，不预整日报通过。

- [Embedding Semantic Entropy: NLI-Free Semantic Uncertainty Estimation with Geometry-Aware Clustering](https://arxiv.org/abs/2611.03876)，v1，1+1+1=3。新局部实现是semantic embedding K-medoids与动态compactness/separation分组替NLI-hard entailment，有限AUROC/AUARC近似并较易检查分组。只支持可替uncertainty组件，题摘没有新的不确定性有效性边界、校准/真实可靠性证书或确认长期缺口；不把BioASQ应用引Books，也不以nearAUROC称两法等价。按低分规则关闭、仅报告，不声称实现已核或标准证据完成；新证具体可靠性反证/稳定gap才重开。
- [The role of injected noise in diffusion model generalization](https://arxiv.org/abs/2611.03764)，v1，1+1+2=4。相同noise在不同数据训练模型中的sample similarity最受采样中段注噪影响，是局部生成敏感性边界；但sample相似不证明学到同一数据分布，当前增量未形成新architecture选择、普遍generalization解释或已确认Books冲突。保此有限观察后低关闭/仅报告，不称论文理论或全部实验已验证；后到具体设计含义或长期反证才重开。
- [Reasoning is topologically simple](https://arxiv.org/abs/2611.03739)，v1，1+1+1=3。本人准入决定片与helper S19已实际读通用model/Agent切片：句词共现simplicialcomplex/persistence/null的局部统计proxy，48model/30AIME取短trace规则和26任务同checkpoint pairedsabotage有限关联。writingstyle/vocab/editing未隔离，个体FPR/单run识别未验证，不采安全monitor愿景或引入数学科研应用。限定为新proxy而非因果/reasoning真值，低关闭/仅报告；不因愿景自动升深审。具名个体效度/稳定gap新证才重开。
- [Is This 3D Asset Usable? Beyond the Beauty Render for Asset Curation](https://arxiv.org/abs/2611.04102)，v1，1+1+2=4。helper S20实读§3/4 matchedbeauty-only ViT控制发现原N漏证据：同labels/folds/backbone/classifier/fusion/threshold，仅换诊断rendered evidence，说明局部assetcuration只看beauty会漏几何缺陷。接受K4而非N，保窄curation输入选择，不扩为通用foundation机制或所有资产可用性判据，不声称crosscorpus/renderer普遍稳健。按低分关闭/仅报告；具体跨系统知识缺口或新机制才定点重开，不为排除深审费用改分。

## 04671 LeanSparse — 首次必要/actualowner/完整稿（root sole待核）

R2准入2+2+2=6不改。本人实际读[exactv1](https://arxiv.org/html/2611.04671v1) §2–6完整机制/设置/所有主结果与直接反侧、§7/8关系和结论；原件html-2611.04671v1.raw(151532B,HTTP200,09:04UTC receipt)/机械txt。本HTML无独立limitations/附录；不补造未提供附件/代码。官方DC Nov04日片给公开日；v1印Nov03为提交。所读notice/正文没有具名早稿、撤回/勘误信号，不为排一切假想渠道扩大日期请求。

问题是native sparse attention仍有**独立indexer key完整历史**，不等attentionKV；CSA stride4 vsHCA128、indexer128dimFP8+scale132B、select512。单GPU解码attentionKV热点小不消indexer线性驻留；Prefill对整chunk消费广、冷prefix也可能需要巨大临时HBM。机制一：host保完整history，prefill只把两CSA层prefix加载到doublebuffers，transfer等上次consumer+keywriteback完成才能overwrite，compute等loadcomplete。新KV在独立ring暂存，待GPUconsumer/hostwrite均完才reuse，压缩windowstate跨chunk保留；首chunk无cachedprefix不读空history。载入整层indexer+compressedKV在queryready前开始，付出多传未选KV，以当前CSA剩余+中间HCA两个MoEFFN隐藏下一层load。CSA为实现范围，HCA可用是设计推断未实现。W=2(Icap+Vcap)+Rs+act+scratch，configuredcapacity不是当前实用page数；admission须按activebatch页计划fit，prefix共享仅KVplan去重，key按requestorder。roofline η/δ/带宽模型省routing/normalization/collective等，并非实测每次无等待；totalB不决定overlap，∑B_jL_j对∑L_j不同。

机制二：全historyGPU只保PQ32码(32×4dim、每subvector256centroid)及recenttail，原FP8keys/values在host；先coarse C2048>k512再fetch originalkeys重排。**indexerkeycache4K与KVcache2K**不同，因为coarse候选可能不进入最终selectedKV；原keycache命中全留，miss低于candidate kthscore−sampleSD还会过滤，故不是保持全部候选。过滤/粗选丢的原topk不能refine找回，不等exact全historyindexer；99.49%mean recall是所测而非保证。group间overlapindexerfetch/refine与KVfetch，不删除两阶段serial依赖。codes/centroids/workspace/原hosthistory/recenttail/页面writeback都计容量费用，不从4.125×indexerbytes直接说总HBM同幅降低。

评价：DeepSeekV4Flash/4H100 TP4 SGLang，未披露精确H100SKU、hostCPU/DRAM/PCIe/NUMA、SGLangcommit/版本、完整weight/activationprecision与runseed/repeats，不从FP8indexkey猜全模型FP8。对ECHO是作者重新实现（官方未支持V4），HiSparse仅PDdisagg故排mixedprefill实验，只decode比较；不合成同一baseline倍率。OpenSWE128长session、每20calls结束最长prompt，初warmupprefill在计时外；toolwait由reported/command估计、后继prompt/输出长度recordedreplay而非liveagent动作反馈，Poisson120session/min、8Koutputcap、prefixcache/4Kchunk/max128active。2432continuationcalls统计TTFT/TPOT，2560calls总throughput，128sessiontime含toolwait；TTFTp50 21.6→.6s/p9528.19→1.74，**TPOTp50 66.4→81.7ms反退**，sessionmedian−17.7%、总吞吐+10.2%，不能说每token延迟都改善或task成功已证。

长decode200/512/950K LongSWE裁剪保instruction/issue，关prefixreuse，所有prefill完后decode；60ssettle再2Knewtokens，max**已测**concurrency，非matchingSLO。在200K等并发step+3.8%慢，950K−19.6%；2.95×并发/2.14×peakthroughput是容量扩batch的点，不同于同并发加速。task质量用≤256K、greedy nonthinking、4Kchunk/max64concurrent；GSM1319/20shot、NIAH150 32/128/200K、LBv2403≤245K、MRCR265。GSM95.38→95.83、LB50.87→50.62、MRCR90.19→90.62/NIAH100；pairedMcNemar“未显著”非等价/NI，无reported等价界/重复seed。不能用此质量证据授950K/8K长agent闭环无损。PQ训练sessions从replay排除，但训练sessions数/预算/独立任务划分未披露；未声称实现已核或复现。

actualowner `INFER-KV-CACHE`/Ch45，本人实际读455–476 residency/fault、storagepoolvsbuffer、Janus两完整段/后MoEZip完整段，498–514 lookahead/PrHS/NOSA与Ch44/46开篇交接。已有“先预测I/O再目标层exact补漏”与“learnedquery粗集合再细选”，不等本项**单独indexerkeys和attentionKV两个cache**、**prefill双层buffer的consumer+writeback复用**，也不能把approx无补漏写成Janusexact保证。拟在Janus两段及endmarker后/MoEZip前两段，root sole必要/gap/PRE：

> 原生稀疏模型的offload还须给选择器本身记容量账：attention只取少量KV，不代表完整indexer key历史可免费常驻。可在GPU保紧凑历史codes，先筛比最终Top-k更大的候选集，再取原始indexer keys重排；候选cache与最终attentionKV cache分别复用，因为被重排淘汰的候选仍可能在下一步有用。粗选与miss过滤已经丢掉的位置无法靠后续refine找回，因此这是受质量验收约束的近似选择，而非exact预取的完整补漏。
>
> Prefill又可按层消费历史的顺序复用两个GPU加载buffer，让下一层prefix搬运与当前block计算重叠；buffer只在原consumer与host writeback都完成后回收，新生KV另保staging与跨chunk压缩状态。它用额外未必被选中的整层搬运换临时HBM，overlap取决于prefix长度、chunk计算与实际host带宽，不由总batch自动保证。受限服务回放里更早admission能降低TTFT和session时间，同时TPOT变差；固定recordedprompt/工具等待的回放也不是liveagent闭环质量。代码/码本、双cache、ring/metadata、全部host搬运与真实任务回归均计费；候选漏召回、pageplan容量或链路预算不合时扩大候选、保完整indexer/加载与普通offload，不由较高recall、更多resident请求或n.s.任务差异批准无损和SLO保证。

拟exactv1链接“按层消费历史”或“紧凑历史codes”，唯一SF-2026-ARXIV-2611-04671；本人注保上述实际必要域、TPOT反退/256K质量≠950K/重实现baseline/重复与完整配置ND/无实现复现。未SAVE，root必要+owner+完整PRE后再窄写。

## 04376 MoEResQ — exactv1首次必要/actualowner/完整稿（root sole待核）

R2准入2+2+2=6，准确性受影响处深入，不改分。本人实际读[本窗exactv1](https://arxiv.org/html/2611.04376v1) §1–5全方法、完整Table1/2及关系/结论；raw html-2611.04376v1.raw 124240B/09:08UTC HTTP200 receipt/机械txt。abs当前v2完整题摘/history已读，v1 Nov03提交、v2 Nov04提交不当公告日；本窗官方Nov04 v1身份沿R2既有日期，不拿v2摘要或未知修订倒填、不因版本号作全diff。当前notice未见withdrawal/erratum或具名早body，workshop名本身不证早公开；不追假想全渠道。

窄机制：X residual ΔX=X−Q(X)，线性output用Q(X)Q(W)^T+Q(ΔX)Q(W)^T，两次HiF4 GEMM的**模拟数值配方**，不是FP4实kernel。dense旧recipe只rollout RC，本MoE fullscope单边RC没恢复任务（四任务三项比naiveHiF4更差），双端同层RC在v1控制中恢复概率PCC/route-overlap并提高任务。Router本身始终BF16（占total.041%/active.38%两口径非矛盾），仍因上游activation/attention/experts改变输入而选路变化。expertonly保attentionBF16，94.66%参数被低精处理不等94.66%时间/容量实现收益。trainingforward同RC，backward另对dY/X residual校正；本文未给完整四项展开/STE/scale-gradient合同，不补出保证配方。双端处理同时改变训练前向与反向误差，没有固定route的独立因果中介控制，不能把router宣称唯一证明根因。

Table2不采“每scope每层单边均无改善”强话：fullPCC HiF4.9410/rolloutRC.9444/trainRC.9580/both.9940 vsBF.9951；expertonly单边.9702/.9796已有部分改善，both.9952。Layer0 expert-only单边exactsetmatch.9867/.9875 vsBF.9869，某些层both亦不逐项等BF；meanoverlap .9840 vsBF.9850非完全相等。PCC不证明点点概率同一/ratio无偏，5层exactsets与meanoverlap非全网络全trajectory控制；诊断sample/rollout数/CI ND。不能从局部symmetric优于asymmetric升级所有MoE配方必须对称或route完全复算。

任务：单Qwen3-30B-A3B、DAPO-Math17K、GRPO、VeRL/vLLM/FSDP，HiF4全为simquant（原文hardwarelimitation）；GPUsku/个数、CPU、精确软件版本、LR/optimizer/step/token/group-size/trainseed/repeats、temperature/outputlength/评测sampler、CI/成本均未披露，不借别paper/代码补造。full双端AMC84.45 vsBF85.10、AIME24 44.48vs48.23、AIME25 29.69vs34.38、MATH85.42vs86.71；仍有3.75/4.69pp差，不写matchingfullprecision。expertonly84.61/46.98/32.92/86.17最大1.46pp，只pointestimate无等价检验/多seed，且attentionBF16/routersBF16，不称整个系统fullyFP4实训练。资源效率仅futurework，没有墙钟、能耗、TTFT/SLO/peakmemory实测，不从simquant赋原生低比特speedup。所有额外residual、前反向、probability/route检查、rollout/任务回归都计费；未核实现或复现。

actualowner `TRAIN-GRPO`/Ch33。本人实际读2322–2374精度/网格/物化identity、完整RouteReplay/R3/RSPO与FP8 precisionflow到FourSight/Arctic相邻论证，Ch32/34既有交接可复用。现有双端同precision原则与route replay已承载通用“同weights≠同policy”，不能据此再写概念；具体剩余差额是**只rollout残差恢复的dense recipe在MoE失效，即使routerBF16，双端同层恢复仍需核前后向/scope**。拟在RSPO完整段+SF后/FP8 precisionflow首段前一段：

> 修正选路漂移也可前移到两端的数值配方，而不记录或重权route：对激活量化残差另作低精度投影，能改善单端线性近似，却不保证rollout与learner更接近。一个受限MoE模拟量化对照中，dense模型的仅rollout残差恢复未能恢复任务；router权重虽保持BF16，上游activation变化仍会改变其离散选择。将相同层的恢复同时用于两端，并分别检查训练反向及只量化experts的scope，才在该配置中缩小概率/路由差和任务差额。这不是所有MoE必须对称的定理：单边在部分scope已有改善，较高PCC与route overlap也不等实际同分布，部分任务仍落后BF16。残差、额外前反向、两端校准和完整任务回归均付费；该研究没有原生FP4资源测量，不能从模拟质量恢复推出加速或免费同精度。数值支持、质量或费用未闭时保BF16、已核route replay/较保守低精分支，不让router格式或“对称”配置名自签长期稳定。

拟exactv1链接“受限MoE模拟量化对照”，唯一SF-2026-ARXIV-2611-04376；本人注保6分受影响深入域、v1不倒灌/simquant、scope/单边部分改善/无router因果中介或完整backward补造、所有设置和效率ND、未实现复现。未SAVE，root必要/owner/唯一完整PRE待核。

## 03662 MCPGuard — actualowner/完整稿（首次必要复用helper，采用路由待root）

消费helper [SOURCE_SLICE §03662](./SOURCE_SLICE.md)实际v1 III–VI/I–II必要/安全深入域；2+2+2=6不改，未由作者重读Methods/运行PoC。v1 Aug12 submitted不作早公开信号，作者已澄清原R2并无具名早body，官方Nov04actual新片给本窗日期；July10实验或underreview不证明公开。已有MCP2026-07-28稳定新request协议与本paper2025-11-25旧spec/SDK版本必须分开，不外推当前SDKfleet仍有同issue。

本人actualowner `AGENT-MCP`/Ch83，实际读83开篇版本责任、119–132 typedadapter两完整段/endmarker与新request协议开篇，以及Ch82/84开篇交接。当前schemaidentity生成讲共有类型源但未明确parse后默认值掩盖wire-requiredness、endpoint回归全通过仍漏共享SDK负例与外层sessionguard反驳候选；Ch66拥有通用harnessoracle，但此处需在协议consumer准确解释schema/prose两个enforcement对象，不能都投到Ch66。拟在typedadapter两段/endmarker后、Update2026-07-29标题前两段（标明旧spec示例，不改新协议）：

> 类型定义来自同一源，也不证明SDK保住原始wire约束：parse后对象总有某字段，可能只是default填充，而原协议要求发送方显式提供；numeric类型仍在，也可能丢了range/format。结构约束还应与prose里的能力、角色和生命周期义务分责，合法JSON本身不能证明合法交互。以2025-11-25规范和固定旧Python/TypeScript SDK的受限诊断为例，schema与typedmodel的逐约束比较、prose到有限函数slice的LLM判断都只产生候选；必须核责任方、合法前置状态和完整执行上下文，不能把投票或局部“没看到guard”当finding。
>
> 同一候选在局部slice像遗漏，真实endpoint却可能由outer session拦截；反过来，endpoint的标准正向场景全过也不证明共享SDK对负例逐约束合规。这两层oracle互补，不是黑盒原理上无法发现问题或某工具全面胜出。原wire、parse后状态、SDKrevision与应用外层validation应分别保witness，区分confirmed/rejected/unverified；旧SDK观察不迁移为新request协议或所有server现状。约束对齐、完整调用核验、隔离动态裁决与endpoint回归均付费；缺slice、无法建立合法前置条件或未证下游危害时保Unknown、独立validation与原兼容测试，不把accepted格式值或可达lookup升级成真实授权绕过和生态漏洞率。

拟exactv1链接“受限诊断”，唯一SF-2026-ARXIV-2611-03662。本人note保helper必要、旧spec/Python1.26/TS1.29、83candidate→32SDKspecificrecords非unique机制、32server两metadata路径不泛生态/active21多reject、成本recall/patch确认ND，无攻击recipe/实现复现。未SAVE；root具名唯一采用层后再执行，不自行给helper自身笔记另盖章。

## 04638 EvoCache — actualowner/完整稿（首次必要复用slice，采用路由待root）

消费slice [REVIEW_SLICE S21](./REVIEW_SLICE.md)精确v1 §2–5/7+A/B/C/E必要与privacy深入域，2+2+2=6不改，无本人Methods重读/实现复现。贡献仅browserbroker的授权精确package交付，不是泛cache、原生浏览器API或LLM推理加速；source原件/完整配置/关键反侧在S21，不用64.2%作首次冷启/strictmode速度。

本人actualowner `PLATFORM-MODEL-REGISTRY`/Ch59，已实际读150–173完整logicalrevision→delta/hash/materialize链、物理共享所有权、sketchbase选择两段及后收益肩，Ch58/60开篇交接。已有精确digest/恢复与授权，但只泛提跨租户sidechannel，没有**网页不选base/不见plan的browserbroker、publicanchor与historycache不同release合同**。这是registry授权产物交到consumer前的共享/恢复边界，不在Ch72另复写同一机制。拟在2604.17104两段/endmarker后/“收益是减少容量和传输”前两段，保原论点：

> 发布者重打包还可能让whole-file hash不同而大部分tensor仍相同；交付层可按tensor的name/shape/type与位置对齐，为兼容块选择lossless delta，不兼容块则完整下载，而不是将目标模型换成语义相近的基座。一个受限浏览器broker方案只让页面指定授权target/manifest，base与重建plan由broker私下选择；逐chunk检查后，还须重读完整临时文件验证最终target，再commit并交付handle。签名、变换catalog与完整digest共同约束实际数值版本，较少下载字节不证明模型行为安全，也不能让页面列举共享缓存或自行指定另一站点的base。
>
> 跨站复用又有两种不同效用：独立于浏览history的预置publicanchor可立即交付；history-derived缓存则让hit/miss遵守同一公开deadline，早重建也不能早返回。这个隐藏只在admission/quota、错误/handle和内部进度均不随秘密状态泄漏、两条路径赶上deadline等条件下约束API transcript，任意页面可见CPU/storage/network侧信道仍需资源隔离，不能靠一个返回延时宣称完整隐私。原型是特权扩展，不是现成标准浏览器接口；已预装anchor的verified-handle时间也不包含anchor下载、模型初始化或首token。锚点pin/更新、残差catalog、临时文件/全文件重读和隔离回归均付费；授权、deadline或资源条件未闭时保callerpartition与完整独立下载，不由压缩比或同model名称批准跨站共享和冷启SLO。

拟exactv1链接“受限浏览器broker方案”，唯一SF-2026-ARXIV-2611-04638。本人注保S21实际必要、240runs publicanchor预装/排下载与strict不同效用、1.42–1.49GiB完整峰非16MiB、7B仅offline、publisher不串通/API条件证明与resourceisolation未实现、无artifact/复现。未SAVE；root具名唯一采用层路由后才执行。

## Images2.6 — 精确Nov04系统卡必要消费与实际NC提案（root sole）

root R19已直接主IAB读[Nov04精确系统卡](https://deploymentsafety.openai.com/chatgpt-images-2-6) Introduction/Data/SafetyStack/§3.2.1–2/Preparedness/Provenance，详ROOT_DYNAMIC追加；作者只消费其有效首次必要，不把自己HTTP SSL EOF作未取得卡/终态受阻。准入2+2+2=6、安全/评价受影响域深入；新GIF序列含义与generation/guard/release不同测量义务可核，但内部时序分类器架构未披露，不能补造模型机制。

采用范围保关键反侧：3077固定challenging请求分母分safe-generation/unsafe-blocked/unsafe-not-blocked；saved-generation离线checks非自然traffic线上全delivery。Flare safe生成78.36→75.04显著下降与unsafe-not-blocked46→66/3077整体不显著是不同结论，后者非等价证明。GIF违规集recall77.7%只是该定向违规人口被guard发现比例，不是全部请求的危险发生率/生产漏检率/全序列安全保证，样本/配置/judge误差未完整披露。C2PA/SynthID互补与supportedfiles验证不能认证所有变换后完整检测或内容真实性；Preparedness图像rendered答案不推任意程序能力，预防mitigation非实测越High。性能headline不采用；未复现。

本人actualowner `PLATFORM-SECURITY`/Ch72。实际读2034–2050“安全检查必须覆盖模型会重建出的语义”完整四段+joint语境反例、3983–4003输出暂存/always-on两完整段/专家分诊后肩、1743–1754 layeredprovenance，Ch71/73开篇交接。拟**已有覆盖**，不是说本书已有Images2.6/GIF实现：现2036–2040明确局部片段合规不推出重建语义合规，riskproposal不拥有最终admission；2049–2050进一步在各分路本来完整/单独无害时仍按联合语境标签与**实际生成输出/交付**分账，并保各类别/各分母、未知组合不具保证。这条具体论点可承载GIF跨帧组合的release义务，不需再把“局部safe≠联合safe”换格式复写。3993–3997明确encoder/detector与policy gate责任、共同失效与未知输入回退；1750–1752已明确metadata/watermark互补和negative非真实来源保证。

卡的特定旧新比例、GIF targetrecall及内部实现未披露只在Report保版本事实/受限证据，不改变上述长期机制，也不借新卡默认造Books差额。请root仅核此具体NC；若实际认为“输出序列评估单位”存在未承载的新长期命题，应指明差额再窄采用，不把主题相同当已经覆盖或否定卡贡献。未写Book/新增SF，不授已有GIF moderation实现或全服务安全。

## Kimi-code2.5.0 — 受影响兼容必要与仅报告提案（root sole）

准入root已核2+2+1=5；Nov04正式release＋同日canary按一个家族处理，Nov02/Oct30旧canary/公开PR的既有机制不重新冒充Nov04全球first。实际读`kimi-releases.raw`正式/同日canary完整core，并取得官方tag `refs/tags/@moonshot-ai/kimi-code@2.5.0`→annotatedtag ce342530→**commit41c341434ae24e45bfe0f2232ec11b80531ac717**（taggerNov04T11:52Z，releasepublished11:52:02Z），原件kimi-tag250/kimi-tag250-object及request齐；日期用release公开日而非tag签名/commit创造日期。unsigned tag不补造验证签名。

只深入4个具名受影响PR：[4470](https://github.com/MoonshotAI/kimi-code/pull/4470)、[4535](https://github.com/MoonshotAI/kimi-code/pull/4535)、[4606](https://github.com/MoonshotAI/kimi-code/pull/4606)、[4477](https://github.com/MoonshotAI/kimi-code/pull/4477)。四PR完整reason/change/behavior/测试报告core均实际读回；首次合并输出截断的4535/4606已分别补全，不以截断内容记已读。PRfiles接口各只首30条、若干被dist-web占满，**不声称全PR diff已核**；改为按body明确文件取不可变merge的定点源码，未扫所有PR/代码/跑测试。

### 实际兼容对象与静态核验

- 4470 Oct28 merge8535bd79：实际读固定`wsConnectionV1.ts`onMessage/clienthello/subscribeV2/unsubscribeV2控制段（旧subscribe落default忽略不ack、hello只auth/DI、显式V2才订阅/ack后补pendinginteractions）及doc受影响协议/reconnect段。移除的是旧raw-event seq/epoch/cursor/resync路径，**transcript.ops自己的seq/有界opjournal及transcript_since仍存在**，不能写所有事件不再有seq。旧events目录不再读写但不删除是作者说明，不执行用户本地清理。TUI/print/ACP/SDK不走此WS路径的豁免保留。
- 4535 Nov02 mergeebc2a9f：完整PR协议/行为表；实际读`sessionTaskFeed.ts`全文件（引擎taskservice的list(true)与changefeed）、`taskRequests.ts`handle/enqueue/watch/command相关段。`task.list`只running且整份替换，ended最后一帧后从list消失；history里toolresult/notification与task.watch最终状态是不同读取口。按task key串行队列不阻塞其他task；background只解除等待，不是物理停止；swarm不可detach返回40933。重启lost、outputwatch offset与partiallywritten UTF8也有边界，不把连WS或stop成功回复当exactlyonce/安全终止。删除REST task与transcript task投影是本release声明的breaking接口，不从“patch”标签假设兼容。
- 4606 Nov03 merge011b1d4：完整PRcore与固定`sessionAgentFeed.ts`snapshot/schedule/事件/状态相关段、broadcast的订阅与agentlist接口定位。live agent/usage/goal/todo与对话transcript分离，subscription先当前值、后变动，todo来自可undo的引擎service，不从最后一条不可回滚wire记录猜。idle帧按同turn transcript之后发送是该实现/连接的ordering合同，不是跨服务全局事务。usage250ms合并不承诺完整usage历史，removedphase等不补等价字段；旧GETstatus/undo响应status移除与同PR较早行为表“status不变”冲突，以PR最终说明/release和精确tag新帧文档为采用界，不拼成两个同时成立的API。
- 4477 Nov03 merge02d2e8f：完整PRcore/behavior与固定`policy/retry.ts`、`protocol/errors.ts`全文已读；再读**release commit**同retry.ts全文，验证该段未被后续假设覆盖。默认远程错误消费显式retryable、真实模型HTTP status与流内业务码/SDK文案分开；不存在真实HTTP状态就不合成状态，quota按结构type/code，不凭余额文案。**不能照抄“策略只读retryable”作全局保证**：release代码`extras`可在普通false时补充允许，`infiniteRetry`又对非syntax/abort/context_overflow走独立路径；次数/退避/RetryAfter与是否重试仍分责。本文不评其配置是否合理/安全，不把default合同扩为所有override。

为绑定正式版本，而非只看早于Nov04的merge，还实际读取release commit `docs/en/reference/server-api.md`的Transcript/Events/Tasks/Reconnect及`routes/registerApiV1Routes.ts`注册表/`protocol/ws-control.ts`相关schema。新规范明确断线后重新subscribe_v2；transcript_since续传/不带则reset，task与四state帧重新发当前值，taskwatch须另带since_offset恢复，漏global事件需REST刷新。**同一精确doc仍残留旧snapshot端点、durable/volatile raw-events与epoch段，和新版恢复段/4470声明不一致**；隔离这些旧段，不用文档拼接证明旧snapshot路由还可用或raw replay仍有效。只静态核定选中代码/文档，不声称运行请求确认404或完整连接e2e已复现。各PR作者报告的测试与失败/后补验证保作者身份，不变成本项目测试输出。

硬件/吞吐/latency/SLO对此次兼容合同不适用；没有资源收益证据，不从移除代码/少帧推出性能提升。未追4650等其余PR：release说**允许**private-address localFetchURL，非新增阻断；OAuth waiter隔离/本地git可执行边界若另采须独立受影响证据，目前不拿未核的其它安全标签补强本项。

### actualowner与Books处置提案

本人实际读唯一`AGENT-PLATFORM`/Ch84：153–183 typedSession与live/replay资格、620–630 provider错误/输出提交点/有界或持久重试、1059–1067 eventlog/派生context与恢复来源；Ch83/平台交接沿本日已读。此次新增可采内容主要是**精确发布版本的consumer迁移合同**：frame/route/字段和重连恢复顺序需要客户端配套升级，旧CLI/wire仍在其原版本边界内合理；不据本release覆盖旧Books机制。长期分责（history与live状态、可重试错误与实际输出提交、恢复不重放副作用）已有实际正文，上述产品字段不是新的长期机制。拟**仅报告**而非造Books I或谎称已有2.5.0实现；不以主题已覆盖自动降低原5分/免必要。Report保精确commit、四变更和文档/代码限定，部署消费者先pin匹配revision与独立协议回归，无退路的旧consumer应停用旧接口/升级，不猜兼容。请root一次独核必要与此仅报告决定，无Book SAVE/POST请求。
