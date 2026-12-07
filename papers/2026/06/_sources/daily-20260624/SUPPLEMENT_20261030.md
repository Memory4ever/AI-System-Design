# 2026-06-24 遗漏补查（2026-10-30）

**当前停点（后到权威）：** 70确定候选的材料/Books普通待办=0；36实际写入（34新I+22570/22600旧纠偏）、18具体NC、14仅报告（13低分关闭+1标准完成）、2中心争议隔离。4dateP含Qwen同页日期冲突，不计候选。14每日源实际范围已融README§2，Googlepubs/Meta等必要归档缺段有限隔离。R1–R51已过层复用，唯一DAY通过后已保存完成态；最终实际保存核验以sole canonical后到FINAL为准，不预记年度分子、不再改有效研究或已POST Books。以下保各阶段真实拟稿/等待记录作为历史，未变化判断以当前README、本表§5后到状态及sole canonical为准，不将旧pending复活成当前材料todo。


## 16. R18三篇的实际owner比较

本组直接消费canonical R18唯一必要Source、关键反侧与日证，不重Methods；均2+1+2=5，未核代码或复现。

### 2606.21704v1 CoT Compression — 拟已有覆盖

训练target保留率、realized压缩长度与student部署长度必须分验；step/token/symbol保护及rewrite收益依领域/数据。Short/long语料不同，不识别纯长度因果；C的entropy/NLL命名、公式正负不一致不私修，temperature.7不称确定性greedy。Long组teacher更短不保证student同比短；作者safe regime只是精度阈值。数据/rewriter/LoRA/选参与全eval均费。

实际读TRAIN-SFT Ch29 CATS两完整段（142–144）及“轨迹是否值得模仿，还须与最终输出协议分别验收”完整段（382），前者分别验target–output属性误差/保义/质量且保数据长度混杂，后者交叉训练reasoning与部署thinking、保target长度/contextcap混杂。它们承载本次长期采用的“压短监督不保证部署长度或质量，数据与输出协议分验”。拟已有覆盖到这三具体段，不称已覆盖所有CoTpruner；新局部条件矩阵留Report，不由未闭recipe添泛段。NC待root。

### 2606.21775v1 Variable-Length Latent World Models — 小gap提案

R18支持causal predictor消费整段候选action tokens，从最后action位置读指定horizon终点latent，联合多horizon监督/curriculum；不同于单步递归或只换codec stride。Main每cell best P1/P2/P3是oracle而非online selector；固定/随机部分配置输LeWM、Cube50/75 curriculum退。Kmax5/frame-skip5、三模拟环境/CEM300候选30迭代30elite为受限合同，少递归不等免费/真实实时，latent距离不证物理安全。

实读MULTIMODAL-WORLD-MODELS Ch25“Latent dynamics”one-step公式/代价段及随后检索式两完整段（451–469），并读Abstraction×Timescale/BeJEPA两段。后者是慢摘要/期望，不是指定actionsequence的终点。拟在“它可以更快rollout，却可能丢失…”完整段后、检索式段前新增：

> 还可把一次预测的horizon显式交给模型，而不总将单步transition递归k次：让causal predictor读取已观测state与整段候选action tokens，在最后action位置提出对应终点latent，并在训练中监督多个horizon。[受限可变长度分支](https://arxiv.org/html/2606.21775v1#S3)减少部分递归，却增加一次输入与多horizon训练，跨过的中间接触/碰撞并不因此被验证。规划分段长度和curriculum也要独立验，逐环境事后选最佳planner不是线上已知的selector，部分配置和阶段仍可退。编码/联合训练、所有action条件、CEM搜索与真实反馈均计费；horizon、动作支持或规划质量失配时，保单步/较短rollout、已验固定planner与真实重观测，不由终点latent更接近或更少模型调用签物理可行、实时和安全。<!-- source-family:SF-2026-ARXIV-2606-21775 -->

同ID旧Ch25 dailytrace仅provenance，非正文。保存时只转接该trace，不搬旧Report。

### 2606.21994v1 PG-OPD — 小gap提案

R18支持所有候选先生成固定P，以其中前R位置teacher/student TopK overlap评分；每prompt至少一条继续，其余全局B−M预算按排名。未继续prefix仍训练，非删除全部低分轨迹/完整rollout目标的无偏估计。P5000/R128/4rollouts、train7168与eval31744/avg16分合同；probe256与部分task/预算反退，异tokenizer/tooluse未证。已生成P、teacher评分和全部训练均费，不搬clock为通用SLO。

实读TRAIN-RLHF Ch31 PrefixOPD两完整段、本轮ReNIO与异tokenizer两完整段（1198–1210）：前者统一截断，ReNIO改变weight；新差额是共同prefix仍训练、只选谁继续付长尾。拟在ReNIO完整段/23104 binding后、异tokenizer段前：

> Rollout预算也可分成所有候选先付的公共prefix与少数候选继续付的长尾，而不只统一截断或重权已有轨迹。[受限PG-OPD分支](https://arxiv.org/html/2606.21994v1)以前段teacher/student候选重叠提出continuation优先级，每prompt先保至少一条，再分全局余预算；未继续的prefix仍训练。这改变访问人口与归一分母，不是原完整rollout目标的无偏估计，TopK重叠也不证明真实信息量、teacher正确或探索充分。更长probe和某些预算/任务可反退，短训练上限不能代完整部署尾部验收。已生成prefix、teacher评分、全部长尾与参数更新均计费，分歧代理、预算或质量失配时，保uniform continuation、较长固定prefix/full OPD与独立结果验证，不把更少长轨迹批准免费或普遍更稳。<!-- source-family:SF-2026-ARXIV-2606-21994 -->

## 17. R24/R26已过Source的四项实际owner处置提案

直接消费canonical R24/R26精确v1必要Source/反侧/日证，不重Methods，以下均2+1+2=5，未核代码或复现；只申请实际最小差额，不以topic/trace证明已有覆盖。

### 2606.22357v1 ORBIT — 窄gap

实际读MODEL-TRANSFORMER-LAYER Ch17 residual插值完整段、粗子空间修正及failure两完整段（78–91）。原文有投影/粗空间与不扩张条件，未有多个行为属性共同子空间内、按当前token旋转的控制对象；该差额不等新安全原理。拟在2603-09815粗空间failure完整段/binding后、跨层anchor段前加一自然段：

> 若要同时改变多个行为属性，把若干steering方向直接相加会相互抵消或偏向较大分量；另一条分支先由对比activation构造共同低维子空间，再按当前token的属性gate形成目标，在该平面旋转当前表示并保垂直分量。[受限多属性对照](https://arxiv.org/html/2606.22357v1#S4)的纯旋转保单token范数，不证明跨样本距离、非目标语义或全模型函数不变；可选additive boost是另一操作，加入后不能再沿用范数守恒。原文符号乘积为正可能包含两项退步，平均改善属性比例也不等全部属性同时成功，因此不能用这些汇总指标签联合无损。对比数据/子空间校准、每token投影与独立属性/连贯性回归均付费，gate、目标支持或质量失配时，保较弱单属性干预、原Residual/Norm与独立输出检查，不由正交或training-free批准免费解耦与行为安全。<!-- source-family:SF-2026-ARXIV-2606-22357 -->

### 2606.22361v1 First-Token Broadcasters — 拟具体已有覆盖

R24支持有限language-identity诊断，但o_proj输出切片不是精确隔离每个head；switch不是正确、Base/Instruct不识别唯一训练因果。实际读MODEL-MULTI-HEAD-ATTENTION Ch15 “多个heads是否真的分别对应”完整段及“Head怎样分化”前三完整段（121–131）：可视化只提供线索、head概念不唯一、训练可重新相关、局部posthoc/pruning不推出所有输入固定无效head。本次长期采用“head行为/语义与实际任务、干预人口分验”已由这些具体段承载；language-identity的有限模型观测留日报，不把一份未隔离干预升级为新训练因果。拟标准完成/已有覆盖，不新增泛提醒段。

### 2606.21345v1 Factual Retrieval — 窄gap

实际读WORLDVIEW-LLM-INTELLIGENCE Ch8 bridge-state事实组合完整段及2601-03542 probe decodability完整段和随后路径泛化两段（309–320）。已有可读≠因果顺序，但没有搜索多个恢复路径及单点可读仍不充分的具体干预边界。拟在bridge-state完整段/2608-07261绑定后、probe解码段前加一自然段：

> 可读出的事实状态也不必是唯一充分的知识容器：对已经答对的单token事实，用activation locking与clean/反事实patch逐步搜索恢复输出的路径，能够发现多条受限替代路线，单点注入却仍常不足。[受限事实回读干预](https://arxiv.org/html/2606.21345v1#S5)因此将“某处可解码”“在此干预能恢复”和“原生计算唯一经过此处”分开；贪心跳层不是全局最短或唯一原生路径，反事实底噪也会改变所找路线。所选两8B模型与正确事实人口不授所有知识定位、任意编辑安全或真实跳层加速。激活采集、全部patch搜索与独立事实/改写回归均付费，路径或干预保真不足时，保多位置/多路径对照与原模型行为，不以最后实体可读便删除中间传播或宣布知识只在一层。<!-- source-family:SF-2026-ARXIV-2606-21345 -->

### 2606.23276v1 Illusion of Erasure — 拟具体已有覆盖

实际读TRAIN-SFT Ch29 ETW完整段、noun-dependency forget完整段及EMDU两段（158–166）：forget输出/MCQ/空回答下降不证明完整删除、等同重训或不可提取；retain与独立提取检查分责。R26本次仅有限CounterFact白盒恢复反证支持这条已有边界，不采用“全部KE必可绕过”或nullspace推出全部事实可恢复。其blind训练仍知triplet、10000prefix聚合不是零知识单次查询；这些具体条件保Report。拟标准完成/已有覆盖上述正文，不因新增攻击recipe另造相同删除提醒。

## 18. 三份作者持有Source与两项Agent诊断处置

### 2606.22249v1 Expressive Power of Weight Quantization — 中心争议隔离

2+1+2=5。作者实际读exact-v1 §2.2/Eq1–3、§4.1–4.3/Thm3–4.5、§5.3/5.4/6以及决定性A/B，root R35独立核同反例通过。原模型全部learnable weights/bias来自整数集合，省Norm、ATT用ReLU，故零输入沿有限网络始终为整数，不能在含零compact域以误差小于1/2一致逼近常数1/2。A将整数平方求和、右移bit算子、无限乘积倒数写入构造，B仍归回原MLP，没有在定义中给出可解除整数闭包的分数scale/额外primitive。不能私补量化scale使其定理成立。中心“最低bit仍普适表达”暂不采用，不因只未读而H；LLM QAT实验豁免embedding/output，低bit训练120k/高bit40k与float配方不同，亦不验证该全权重定理。需原定义/定理勘误或清楚的新假设和对应证明；仅重开这些决定性位置，无Books正面采用、未核artifact或复现。

### 2606.21497v1 Hierarchical Block-Local Learning — Source完成 / 窄gap

2+1+2=5。实际读exact-v1 §3.1/3.2 Thm1与Algorithm1、§4.4 WikiText、§5限制、§6.1决定分解、6.4 Taylor逆、6.5.4与6.5.5/6.7训练计时条件。Markov后验的树分解不等便宜可执行posterior；实际Gaussian已知σ²/局部Taylor逆为近似，不签Eq29对任意非线性精确。WikiText GPT2-style D3/B2/context1024/AdamW/10epochs/bf16，full7blocks PPL22.22 vsBP18.17、short3blocks21.98 vsBP20.99。MNIST recurrent共享cell、bestK fixedpoint修正与detached边界，部署普通因果chain；未融合matmul双方计时不是cuDNN最优比较，硬件未完整披露。不以logspan授无限资源/LLM净speedup。

实读TRAIN-PRETRAINING Ch28 “Gradient Horizon”前三完整段/04346 binding与DBP两侧（425–441），局部loss已有，但层级posterior边界尚无具体实现。拟在04346 binding后、DBP段前一段：

> 局部目标还可按树形边界组织，而不只沿原层链逐块截断：把输入与训练标签作为两端，逐层级采样区间中点的条件状态，同一层级的区间并行更新。[受限层级局部学习](https://arxiv.org/html/2606.21497v1#S3)在一阶Markov链及所需条件分布可得时有对数层级的后验分解；这不让任意深网的条件分布免费可算，也不是完整BP轨迹等价。实现以已知方差Gaussian和局部Taylor逆近似得到学习信号，新增边界模型/采样与误差；WikiText的完整路径PPL仍弱于BP，MNIST的未融合cell计时不能搬成LLM或最优fused训练加速。全部边界估计、局部反向、并行资源与最终任务回归均付费，近似、跨层协调或净预算失配时，保更长gradient horizon、混合全局目标与完整BP，不从log层级数批准总工作量或墙钟同步下降。<!-- source-family:SF-2026-ARXIV-2606-21497 -->

### 2606.21803v1 TTT-NTP — Source完成 / 窄gap

2+1+2=5。实际读exact-v1 §3全方法/Eq1–18、§4.1–4.3全主RULER表、§4.5两目标/solver消融及§4.6/5限制。选层SwiGLU down fastweight，经训练Wproj把t+1 hidden作value；训练exclusive chunk prefix、排各chunk末pair。不是直接NTP CE gradient；innerproduct写target而推理ridge复原W依赖项，训练/推理objective不同。§4.5.2所谓innerproduct写R Xᵀ（R=Y−WX）还不同于原训练Y Xᵀ，不能称逐字同update；本次只采共同target和solver分责。四fullattention .6–8B，CPT各.4B/.1B/2B/.2B、seq32768，RULER4–32k，有Llama/Qwen4B短4k低于Base，Mistral HellaSwag−3.8/总−.96，不能称全质量无损。推理仅最多8192后缀fit、复用原KV、Decode后reset，全部CPT/activation/Gram solve付费；hardware/端到端SLO不采用数字。未核代码/复现。

实读MODEL-LONG-CONTEXT Ch22“先定义写入目标”三完整段、FSM consolidation两段与后续CRAM两侧（858–879），已有KV回归/后续teacher但无下一已见token hidden的目标和train/infer solver资格；同ID只有Review trace非实际body。拟在KVbinding第一完整段后、AHN历史写入段前一段；旧trace转实际owner：

> 写入目标也可以是已经观察到的下一token所产生的同层hidden，而非局部重建聚合：以当前MLP激活作key，经已训练投影把下一位置状态作value写入down-projection fast weight。[受限NTP条件分支](https://arxiv.org/html/2606.21803v1#S3)训练只让后续chunk读取此前chunk的写入，且舍去跨chunk末token配对，因此目标不会回流到自身预测；它不是原NTP交叉熵的直接参数梯度。推理改在已见prompt的有限后缀上解带ridge的完整回归，再只影响Decode，原prompt KV不重算，答完恢复权重；共同target不等训练outer-product与推理solver同一目标。去whitening可崩溃，部分短窗检索与通用任务仍反退；持续预训、投影、prefill中间量、Gram求解与请求reset均付费。支持、数值或净质量预算失配时，保冻结MLP/原KV、较弱写入与显式回读，不把closed-form或未来已知监督签为免费、无限记忆和无损适配。<!-- source-family:SF-2026-ARXIV-2606-21803 -->

### 2606.22953v1 Plans Don't Persist — 拟具体已有覆盖

复用R26必要Source。实际读AGENT-CONTEXT Ch75 Trace-as-State两完整段及2610-25760旧thought保留完整段（185–193）：fresh state与cache预算分责、高probe不证action实际使用、移除旧reasoning及原history/可信replay回退已明确。本次长期采用是“计划可读不等稳定执行、删历史须验真实状态消费”，已承载；B强制A路径/strictstrip另删think、recent4另删observations、pin/probe未恢复保Report，不将stress反退独占归因plan eviction。拟2+1+2=5/标准完成、具体已有覆盖，不加同义提醒。

### 2606.22936v1 Premature Commitment — 拟仅报告

复用R26必要Source。原拟准入的内部commit sensor被实际反侧收窄：filler可提高cosine却使CV更差，router困难集不胜output baseline，统计mediation不识别唯一机制。仍保所测hidden similarity与跨run CV的有限诊断关系，但该具体实验sensor没有新增可稳定采用的runtime阈值、正确性或省费选择，不以通用“proxy非truth”再记新Books机制。实读AGENT-PLANNING Ch79 commitment ledger完整段与前后动作schema/机会窗两段（104–115），这些是外部可核承诺，不让内部cosine偷换其authority；本篇新局部读数留日报，不改已有执行机制。拟2+1+2=5/标准完成、仅报告，未因Books已覆盖改分或删除候选。

## 19. R28/R29/R30四项具体NC与恢复数据窄gap

均复用本日canonical已过必要Source/日期，不重新Methods；23546/21509为1+2+2=5，其余2+1+2=5，以候选表为准。有限局部数字留报告，未核代码/复现。

- **21372 NAC：拟标准完成/已有覆盖，MULTIMODAL-EMBODIED-VLA。** 实读Ch26 action codec/encoder扩容两完整段（566–568）、RoboCode完整段与ActionCodec完整段（570–583），明确codec重构、条件可预测性与闭环成功分别验收，固定码本不随更强encoder自动恢复细节。R28本次可采用的音频perceptual loss不适配kinematics、重构低不等policy好、token少不等完整实时，已由该具体链承载；RVQ+ISTFT是有限codec实现配方，不再为论文名补段。H32执行16、4090仅codec且慢FAST、真实逐task反退保Report。
- **20867 FOCA：拟标准完成/已有覆盖，MULTIMODAL-EMBODIED-VLA。** 实读Ch26 WAM future-register完整段、RIGID关系蒸馏完整段、occupancy消费者与future-condition单token两完整段（362–370），已承载未来参照的训练权限/部署输入、辅助latent不是真实未来或物理充分状态、forward mask与共享梯度分验。R30的future/box训练可见、部署无需并不超出此长期链；explicit/implicit两future-token及synthetic action-free配方留日报，不冒称所有decoder已间接解耦/无真实示教成本。
- **23546 EnergyRoofline：拟标准完成/已有覆盖，PLATFORM-COST。** 实读Ch70到达率/利用率完整三段（133–141）、device/host与sensor cadence、instruction归因两完整段（150–157）、execution-idle三完整段（204–210）。已分别承载time/compute不等能耗、拟合不等物理可分、主动device边界不等整机、未知硬件须重校准。本次仅支持BERT主动训练积分的局部模型；不把估算LLM/TPU验证或指数系数通用化。局部回归系数/配置曲线留Report，不同义新增通用能耗段。
- **21509 Stitching：拟标准完成/已有覆盖，MULTIMODAL-EMBODIED-VLA。** 实读Ch26“几何表示还要满足下游消费者的输入合同”完整段（301），以及action表示/encoder扩容两段与BN/LN假瓶颈两段（566–578）。这些具体正文已要求新perception交给既有policy须实测消费者，不由表示质量/同shape签动作成功；本次有限paired-state affine/1×1conv+BN校准是局部实现，不推出任意encoder可stitch。Case5费用不拼Case6收益、CARLA不是真道路、离线anchor/encoder训练仍费保Report；不称旧文已有该affine全部recipe。

### 2606.23617v1 RECALL — 恢复状态来源的窄gap

实际读Ch26既有真实robotwaypoint逆序恢复完整段及前侧reference探索两段（76–84），另读normalization两完整段（309–311）。已有recovery示教/归一化身份，但没有policy困难state→sim reset→新旧支持分验的具体采集接口。拟在2509-09893恢复完整段及binding后、RIGVid视频段前一自然段：

> 恢复数据还可以从policy实际访问的困难state出发，而不只在示教waypoint周围预设扰动：先让受训help/uncertainty predictor标出可能需要接管的状态，再在模拟器重置到这些状态收集恢复示教，并分别验新分布适应与旧任务保持。[受限RECALL对照](https://arxiv.org/html/2606.23617v1#S3)的online指模拟部署式采集，不是实机器人安全接管；预测有漏报/误报，重置权限也不是现实环境免费能力。仅新数据更新可能遗忘，但replay与new-only还改变normalization，不能把全部差额唯一归给旧数据；正则和较小步长也不保证补足旧支持。示教数相同不等轨迹长度、人工或总费用相同，reset、predictor/policy训练、旧数据驻留与全部checkpoint回归均计费。困难state、旧支持或实际动作质量失配时，保目标本体多示教、已验replay/坐标统计与独立controller/人工接管，不由uncertainty名义或模拟恢复率批准真实安全。<!-- source-family:SF-2026-ARXIV-2606-23617 -->

## 20. 表示/代码/Skill与两类rubric的owner批次

本组直接复用R21/R28/R31必要Source与本日组合日证，不重Methods；22330为1+2+2=5，其余2+1+2=5，未核实现或复现。

- **23041 SPAR：拟标准完成/已有覆盖，MULTIMODAL-REPRESENTATION。** 实读Ch23 ST-STORM内容/风格两目标与重建两完整段（326–328），它们承载“判别不变性与重建保真有不同目标、双路径不保证语义纯净/无信息损失、teacher/重建全费”。R28的shared encoder两streams和DTR是有限实现，不能由shared源补回已丢pixels、later unfreeze另重学，也不由内部teacher宣称没有预训练依赖；这些长期分责已承载，不称旧文已有SPAR全部module。局部GenEval/理解/重建条件及DTR不省FLOPs留Report。
- **22417 Code Isn't Memory：拟标准完成/已有覆盖，AGENT-CONTEXT。** 实读Ch75 ContextServing多view/source identity/validity整段（133–154）及SPADE结构图两完整段（160–163），已分lexical/dense/symbol/historical views、构建维护成本与返回候选不等Agent遍历/修bug。R21只支持两tools/schema整体干预的有限结构索引对照，ViewB candidate path不等实际到达resolve、paired/seedmean人口及provider-only费保Report；不再以索引名为相同长期链加段。
- **22330 HDSO：拟标准完成/已有覆盖，AGENT-MEMORY。** 实读Ch77 prospective-admission完整段（165）、失败receipt/pending→accept三完整段（177–187），已要求候选先用相关/无关/风险probe比较有无、独立验质量，不让反思自述直接成为持久程序。R31假设卡、paired rollout、confirmation/review是该链的有限实施，p只记录非硬门、跨executor/feedback噪声资格及全试验预算留Report；不称已证明通用统计保证或skill永久可信。

### 2606.23038v1 EvoRubrics — 双移动尺子的窄gap

实际读TRAIN-RLHF Ch31 generativeRM完整段（137）、2508-21476动态评价prompt完整段（176）、rubric来源/长文checklist与IRT完整段（399–417）。离线prompt资产已有，但每batch回答×rubric双适配共演化的移动人口/anchor权限尚缺。拟在2508-21476 binding后、utility-difference强度段前一自然段：

> 奖励尺子也可与policy共同更新，而不只离线修一次prompt后冻结：让rubric生成分支与回答分支各持一份适配参数，对每批回答和rubric交叉评分，再以候选分差、多样性、可信anchor或revision改善代理更新尺子。[受限共演化分支](https://arxiv.org/html/2606.23038v1#S4)增加的是两份移动资产和M×N评价人口，不使更大分差或更多判据成为真实质量；共享base还可保留共同偏差。Gold-anchored与self-supervised目标不能混称同一权限，撤去gold会使部分任务退步，主实验的领域收益也不授开放安全。双适配、全部judge/revision、rollout与独立结果校准均付费，尺子漂移、共谋或净效用失配时，冻结/回退可信rubric、外部outcome与原policy，不让奖励双方自我改善取得质量和部署授权。<!-- source-family:SF-2026-ARXIV-2606-23038 -->

### 2606.21262v1 ARCO — score/text信用的窄gap

实际读Ch31 outcome覆盖两段（111–113）、IRL不唯一完整段（115）和generativeRM完整段（137）及后续同模型多角色完整段（139）。现有非唯一reward和生成式评分尚没把“sum-step MSE只定和、score head梯度不直接识别离散rubric忠实性”连成具体接口。拟在2604-27505 generativeRM完整段/binding后、同模型多角色段前一自然段：

> 终局标签也可以用来拟合逐步评分，但总分相符不等逐步责任已被识别：让同一模型的rubric生成头与score head共享骨干，以各step分数之和匹配最终outcome，再与policy共同更新。[受限ARCO分支](https://arxiv.org/html/2606.21262v1#S3)只约束这份和，两个step的相反偏移仍可能给相同误差；离散rubric文本经共享参数受到影响，也不证明score梯度已经忠实优化每条文字理由。Warm-up注释、逐step生成/评分和双模型训练仍有费用，无后续external judge不等没有前置教师。有限QA/search协议与部分F1反退须同终局任务分开验，credit或解释失配时，保可信outcome、明确过程标注与较窄的固定评分器，不由可读rubric或终局拟合签发因果归因。<!-- source-family:SF-2026-ARXIV-2606-21262 -->

## 21. 最后五项作者owner比较（非来源覆盖表）

直接复用R29/R34已过必要Source与日证，均2+1+2=5，未核代码/复现；四份实际差额稿只申请下述窄位。

### 2606.22798v1 MoE Routing Signal

实读MODEL-MOE Ch21 2604-17837 routing nullspace/语义诊断完整段、前侧路由干预完整段和后侧无Wr两段、RoE完整段（70–95）。已有内部routing诊断与每步route ensemble，但无完整rollout pool的routing-density选择；不是把新sensor当truth。拟在2604-17837完整段后、无Wr段前：

> 路由状态还可作为完整候选之间的选择特征，而不只控制当前token执行哪些experts：记录每条rollout在指定anchor窗口的稀疏routing向量，用加权集合相似与近邻密度选择一条完成轨迹。[受限routing-consensus对照](https://arxiv.org/html/2606.22798v1#S3)不需要答案字符串规范化，但需先生成整个pool并取得内部路由；若窗口已延伸到答案开头，它也不是严格无答案内容。路由相近不是答案正确，同错多数时可弱于随机，部分数学对照与文本多数票的差异区间含零；不能把decoder细粒度sensor当verifier。全候选生成、路由采集/驻留、近邻选择与独立任务验证均付费，闭源接口、错误共识或净质量预算不合时，保固定Top-k、可用的答案投票/外部verifier和原模型，不由内部轨迹一致批准真实推理路径或省掉验证。<!-- source-family:SF-2026-ARXIV-2606-22798 -->

### 2606.21649v1 EvoEmbedding

实读AGENT-RAG Ch76独立/contextual编码完整段及后续ingestion/index版本与TemporalGraphRAG完整两侧（97–103），差额是前态segment向量与最终memory query的递推条件不同。Memory为模型内派生编码状态，不将事实/授权owner挪入latent。拟在2602-16974 contextual-encoding完整段/binding后、ingestion段前：

> Contextual encoding也可以沿文档或会话顺序递推，而不每次重读完整长窗：让一份latent memory先消费当前segment，segment向量保留生成当时的前态条件，最终query再消费较新的memory，随后仍返回原始segment给reader。[受限双adapter分支](https://arxiv.org/html/2606.21649v1#S3)因而使顺序、memory版本与segment编码时点成为index identity，不是把latent升级为事实库。FIFO只限制显式entry数，新entry已经读过旧memory，不能由队长推出祖先信息最多循环几次或无反馈塌缩。冻结base与零额外生成token仍支付memory/segment编码，context/query时间可高于静态检索，部分时间/偏好任务也退步。双适配训练、顺序重编码、驻留与独立reader回归均计费，版本、顺序或检索支持失配时，保独立静态chunk、较短已验context和原文回读，不由固定容量批准无限记忆或无损增量索引。<!-- source-family:SF-2026-ARXIV-2606-21649 -->

### 2606.21802v1 Noise Granularity

实读MULTIMODAL-GENERATIVE-PARADIGMS Ch24 locality两完整段与AR难度分桶两完整段（1624–1635），已有位置预算/visible关系，但没有noise-dependent连续组相关性与推理reveal粒度这个共同轴。拟在locality failure完整段后、AR teacher段前：

> 局部性还可通过同一噪声时刻的遮罩相关性控制，而不只改变某些位置更常被预测：按noise level调整连续token组大小，训练使组内共同暴露，推理按组平均confidence选择新揭示集合。[受限粒度分支](https://arxiv.org/html/2606.21802v1#S4)保持单token遮罩边际，却改变joint可见条件，不能由相同CE形式推成原联合目标不变；组也不是真实语义span或隐藏planner。已揭示位置仍固定，不是普遍回改权限。相同reveal数量不控制contiguity，连续片段可偏向early-parser评价，有限两seed与单参考故事相似不认证稳健规划质量。组尺度/阈值、训练、全去噪步和独立长程回归均付费，语言依赖、提交边界或质量预算不合时，保tokenwise/固定块、均匀混合mask和已验sampler，不由较早可解析或不添head批准免费全局规划。<!-- source-family:SF-2026-ARXIV-2606-21802 -->

### 2606.21982v1 CoDMD

实读Ch24 pairwise diversity/temporal方向控制两完整段、logdet Gram完整段与condition-token干预两完整段（1134–1144），已有推理期联合候选代理，差额是训练期明确batch/frame relation target与DMD joint-score分责。拟在2610-22267完整logdet段后、condition-token联合干预段前：

> 关系约束还可以前移到少步蒸馏训练，而非在每次采样时额外排斥候选：对pool后的batch与frame表示构造cosine关系矩阵，用detached参照的归一关系分布监督student。[受限CoDMD分支](https://arxiv.org/html/2606.21982v1#S3)增加了明确的跨样本/跨帧代理压力；原DMD的joint score本可隐式耦合各坐标，不能因梯度逐坐标书写便说它只能匹配边缘。关系pooling仍丢细节，KL梯度经softmax Jacobian重权，不无条件与原关系差共线，也不识别完整copula或真实joint law。同4-NFE DMD才是新增loss的比较，不能把50步teacher到4步的调用减少全计给它；frame-only仍有语义退步。All-gather、二次关系矩阵、训练选参与完整语义/运动回归均付费，代理、细节或总预算失配时，保原DMD、较弱关系项与多步teacher，不由无新增teacher批准零开销或普遍多样性保持。<!-- source-family:SF-2026-ARXIV-2606-21982 -->

### 2606.23623v1 dVLA-RL — 拟具体NC

实读MULTIMODAL-EMBODIED-VLA Ch26 2604-03540隐变量/条件density完整段（833），并读Ch24 2604-06491离散路径两段和Mask-GRPO完整段（3217–3223）。它们承载边际action、路径/条件likelihood及masked selector资格不可互换；新unmask token概率乘积不是自动exact gradient。R34实际dVLA-RL丢参数相关selector项，故仅受限surrogate；LIBERO best taskwise/Hybrid按初SFT选择、chunk费上涨保Report，不据PPO/多步名新签精确final-action目标。拟标准完成/已有覆盖Ch26该具体概率接口，Ch24仅交接理论，不堆重复loss段。

## 22. 14个每日源的本窗实际停止范围（2026-10-30）

后到窄修：Google发布导航与pubs分别验。实际打开https://research.google/pubs/，展示15/11644条、2026 year count435；可见过滤只有Year/Team/ResearchArea，排序Title/Year，没有日级日期。先前成功HTTP200/330081字节不等本窗pubs层已完成。当前隔离pubs日级目录缺段，不用ResearchBlog/DM已核范围替它签零，也不把年度435项扩为逐Methods队列。README§2该行已改检索受限；下表该行仅保此前实际blog/DM范围，不能解读为pubs完成。

本段对应README§2当前覆盖，取代旧09-14笼统零声明对本轮的授权。主线/窗口与有界标题规则不变，不将外部归档缺段或dateP说成Coverage通过，也不把普通待办转H。网页/索引只负责导航；涉及入选一律回正文/精确事件。实际范围逐源如下。

| ID | 本轮实际入口/停止/判断 | 结果与缺段 |
| --- | --- | --- |
| SRC-OPENAI | [官方RSS](https://openai.com/news/rss.xml)共1337条，Oct29～2015；按原pubDate转BJT筛Jun23，仅shared standards与Omio。Research直连403、RSS带Mozilla UA可恢复；无UA重试403不作全源失败。 | 已检查；两标题分别政策标准/应用案例，范围外；GPT5免疫学原17Z实落Jun24且AIforScience，不入本窗。RSS不证明未发布研究或互联网全召回。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)当前199链接及Jun23具名定点；[Diffuse AI Control](https://alignment.anthropic.com/2026/diffuse-ai-control/)实际正文→2606.08892早v1/v2事件，R1分流。 | 受阻；当前目录未恢复完整June历史分页；已读同家族不计新，剩余归档缺段不支持零/无遗漏，需官方同期列表或原始发布。 |
| SRC-GOOGLE-AI | [Research June档](https://research.google/blog/2026/06)12条Jun30→Jun3、Jun24/16夹窗；[DeepMind p2](https://deepmind.google/blog/page/2/)/p3实际Jul→Jun→May、11个June卡，7相关原页日期无Jun23。另实际[pubs](https://research.google/pubs/)15/11644条、2026 year计435，筛选仅Year/Team/Area、排序Title/Year，无日级字段。 | 受阻；Blog/DM发布导航切片已核，不等pubs全部完成；pubs本窗日级目录未恢复，不把435年目录逐项送Methods或用blog零覆盖它。需pubs同期日级记录或具名原始发布日期，只重开该缺段。 |
| SRC-META-AI | 本日root实际IAB Research主页/完整资源/footer已读，沿真实Publications到[results](https://ai.meta.com/results/)，再点publication及已知合法year2026入口；实际只见Publications/Filter by/Clear allfilters与footer，加载后仍无年份控件、结果卡或分页。 | 受阻；隔离Publication历史结果层及同期Blog发现缺段，不是curl shell/June零/全站故障；需可读本窗官方列表/日feed或具名原始发布，root R49实际独核，不借别日报卡片授本日范围。 |
| SRC-QWEN | [Research](https://qwen.ai/research)真实IAB，初载后恢复卡片，全部5卡实际loadmore→10卡，Jul21→Jun23AgentWorld→Jun16RobotSuite，停前邻接；[原始摘录](SUP_QWEN_AGENTWORLD_VISIBLE_20261030.md)。 | 受阻；AgentWorld24597 headerJun23，但同页article:published_time与modified_time=2026-06-22T16:08:30+08:00，R44实核相冲突。精确dateP不计71；需官方日期解释/同版同期原件，不倒灌后日paper。 |
| SRC-DEEPSEEK | [官方主页](https://www.deepseek.com/)与updates实际相邻Jul31/Apr24，模型/研究导航和Jun23定点无具体新事件。 | 已检查；范围只官方公开研究/发布导航，不把普通仓库PR扩为逐项Methods；未发现本窗相关发布线索。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)26条当前Nov7/2025→May/2024，无2026段；[MoonshotAI](https://github.com/MoonshotAI)org-created Jun23官方API total0/incomplete=false及主线日期补检。 | 受阻；created查询只覆盖新仓建立，不证明既有repo无release；历史2026博客/既有release段未恢复，不签全源零，需官方同期研究/发布入口。 |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research)真实浏览器全部列表11卡，Jul6与May21形成本窗相邻，按主线标题浏览至前邻接。 | 已检查；仅该Research全部展示范围；无Jun23卡，不将不同topic/GitHub普通变更无限扩队列。 |
| SRC-ZAI | [官方Research](https://www.zhipuai.cn/zh/research)14条，实际Aug26/Aug14后Jun16/May20，按题名与日期浏览至本窗前邻接。 | 已检查；该研究目录未发现Jun23事件；不以机构名自动引入非主线应用。 |
| SRC-BYTEDANCE-SEED | [官方list API](https://seed.bytedance.com/api/get_article_list_v2)type1 Publication/2026/count20/token0+US locale，18可见subitems、next20/total87，未置顶Jul1→Jun19夹窗；type2 Blog同参无US，12可见items/20slots，Jun23 Seed2.1后Apr23。真实next/has_more保§22，不按length猜offset。 | 已检查；Seed2.1 ID1949/PublishDate1782172962000=Jun23BJT08:02:42，核心RL GUI/nonGUI概述已读但新增机制/归因不足，R1前N；不称完全没技术披露。只处理目录本窗段，不审其余领域论文。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)实际p1共10条，最新May9/Apr30；p2更早2025，当前列表无June段。 | 已检查；当前官方技术博客有界范围无Jun23；不把发布日期缺失的任意repo文件当首公开。 |
| SRC-XIAOMI-MIMO | [官方Paper/Blog](https://mimo.xiaomi.com/)Paper8条，Jun29→Mar13夹窗；Blog15题名无明确日期，主线Jun23有界补检无具名新原件。 | 受阻；Paper导航已核；Blog历史发布日期段未恢复，不能签全源零，需官方dated archive/同期原始发布；不作候选/Books依据。 |
| SRC-MINIMAX | [EN](https://www.minimax.io/blog)/[CN](https://www.minimaxi.com/blog)14/15条，Jul31→Jun9/Jun1夹窗；[Agent Tech](https://agent.minimax.io/docs/techblog)8条当前Sep19～Oct29，无June条。 | 已检查；限实际三个目录与主线标题/日期边界；没有用空响应证明June零。 |
| SRC-ARXIV | 本次[§1/§5原始记录](SUPPLEMENT_20261030.md)：12分类主线主题、ID20600～23742有界标题补检（ID非日证），CL/LG/AI/CV skip0/2000，余8类skip0；LG/AI skip4000补界内无项。76精确v1完整题摘及DOI/holiday日期组合。 | 已检查；76≠retained/Methods，70确定Jun23、3前N、3dateP；只覆盖所列主题/有界导航，不宣称当日全学科。 |

Seed实际API参数：`article_type=1&publish_year=2026&count=20&page_token=0&order_desc=true`，header `x-tt-locale: US`；type2同参但不加US。Publication可见18/20slot、next_page_token20、has_more=true、total87，非p0已读完全部87。未置顶相邻Jul1/Jun19已跨本窗；pinned实际含Oct25/Sep28/Jul6/Jun30/May29，未把置顶显示当时间排序。Blog可见12/20slot、next20、has_more=true、total24，Jul7/Seed2.1 Jun23/Apr23形成本窗段；停止按日期邻接，不按visible length算next。只读目标Seed2.1核心，其他题名明确领域或窗外不逐篇审。

Google Research June档实际12条：Jun30热韧性/TabFM，Jun26 frozenMTP Nano，Jun25 elastic cache，Jun24 thinking-to-recall，Jun16 EarthAI，Jun12皮肤/retired phones，Jun10 unlearning audit，Jun5AgenticRAG，Jun4心脏，Jun3水文；无Jun23卡。DeepMind实际p2/p3显示June11卡夹Jul/May；本项目相关7原页datePublished分别Jun30 16Z、Jun24 16Z、Jun18 14Z、Jun11 12Z、Jun10 16Z、Jun9 15Z、Jun3 16Z；余合作/住房规划/教育/欧洲robotics合作标题明确不是模型新增机制，不增Methods队列。

OpenAI RSS成功带Mozilla UA；无UA再次403只是请求变体，不取消已经成功恢复的原件。1337item原pubDate实际BJT筛Jun23只2条：sharedstandards Jun23 13Z、Omio Jun23 00Z，标题明确政策标准与应用故事；GPT5immunology Jun23 17Z落Jun24BJT且AIforScience。Meta原200响应清script/style后只剩Research Muse标题，解析并未取得历史research cards，故隔离的是June目录缺段而不是普通候选未读；Qwen则真实异步UI成功且读到前邻接，不能沿用空shell零。

Qwen24597原始核心全文已实际读取，必要摘录见[可见原件](SUP_QWEN_AGENTWORLD_VISIBLE_20261030.md)。headerJun23与实际DOM meta `article:published_time=2026-06-22T16:08:30+08:00`、`modified_time=同值`冲突，root R44实核；它不是仅旧web解析，也不由ID24597或Jun24 DOI上界推翻。当前独立dateP，不计本窗70，不写Books；需官方明确日期口径/同期可核原始版本，精准重开本家族，不无限排除所有假想渠道。

## 23. R46其余三项实际owner处置与两窄稿

复用同日R29/R30/R36必要Source；root R46实际比较20814/21562/22840，不重Methods。三项2+1+2=5，未核artifact或复现。

- **20814 Emergent Misalignment：标准完成/已有覆盖，TRAIN-SFT。** root实际读Ch29语境捷径、trait输入/训练与default-vs-matched/额外安全切片、probe可读不授安全几组正文（63、180、1262–1268），已承载有限窄适配外溢与activation sensor非因果/安全oracle。本次训练loss/有限schedule不证明无其他安全minima，Lasso预测/δPCA是相关、非risk neuron真值；人类高票也可外溢的局部反证留Report，不为同一安全回归链添泛段。作者采用root实际owner证据，不冒称自己重读全部该上下文。

### 2606.21562v1 recurrent bottleneck监督 — 窄gap

作者实际读Ch22固定state节首段、固定预算两完整段及ThoughtGestalt训练图两完整段（560–591）；根R46指出完整prefix teacher→同shape recurrent memory的监督接口确未承载。拟在“完整Attention把各位置K/V保留下来…”首完整段后、固定深度预算段前：

> 固定容量是否可学，还可先给student一个明确的历史压缩teacher，而不只从下游loss同时学会记住与读取：让可重看当前完整observed-prefix的非因果teacher先学query-independent bottleneck，再在多个prefix终点用同shape目标监督recurrent student，另保任务loss。[受限观测记忆蒸馏](https://arxiv.org/html/2606.21562v1#S3)的teacher不看未来帧，但拥有student部署时不再保留的全部旧历史；这份权限与教师训练/反复prefix前向都须计费。同shape/L1匹配不证明任意query的信息充分或架构容量从不受限，有限sim pose的较长测试也不授自然语言精确回读与真机安全。Bottleneck、prefix人口、segment/梯度窗口与下游质量须共同验收；压缩、teacher支持或总预算失配时，保显式history/keyframes、较大state或较短已验窗口，不由teacher可压缩推出student已递归保存全部历史。<!-- source-family:SF-2026-ARXIV-2606-21562 -->

### 2606.22840v1 response cascade — 窄gap

作者实际读Ch48经典target分布vs质量路由段（84）、末“Speculative Decoding没有取消…”与“至此46–48…”总结两完整段及双视图AR/Diffusion两段（1153–1163），同ID旧命中只有泛Review source定位，不算body。R46支持加入具体三route但不采用错误数字/概率界。作者此前由head截断的heading查询误称无自检，root实定位1076自检，已纠正；当前指定窄位为1074“降低verifier成本…”完整段后、自检前，不在收尾后加分支。写前另实际读该直接完整两侧：

> 不共享词表或内部logits的API还可在整份response上做近似cascade，而非token级拒绝采样：按请求规则走便宜draft直出、draft后由另一模型语义accept/rewrite，或对特定工具请求直接走原模型三条路。[受限RLM-Cascade接口](https://arxiv.org/html/2606.22840v1#S3)没有target-law保证，语义接受也不证明事实与schema正确；verify故障直接回draft是fail-open，工具旁路仍须独立验结果与权限。原稿2%调用比例所依算式与实际计数不符，错误阈值/倍率和ENHANCED代理风险界均不采用；12/125/39/20不同评价人口也不能拼同一质量–成本点。所有provider调用、顺序验证/重写、失败重试、proxy与运维均付费，严格target复现或高风险任务仍用target-only/可靠工具gate，只有独立任务质量与完整费用通过时才启用响应级近似，不让speculative名称取得lossless权限。<!-- source-family:SF-2026-ARXIV-2606-22840 -->

## 范围与实际停点

- 作者：`/root/jun24_supp_author`；独立 reader：`/root`。本文件及本日 README 由作者唯一写入；独立意见由 reader 回传后按实际记录。
- 用户授权为保留原候选日期、评分、原小时窗和有效证据，只补遗漏。原窗为 `2026-06-23T09:00:00+08:00 ～ 2026-06-24T09:00:00+08:00`；旧候选 29 项不搬移。新增只处理北京时间 `2026-06-23` 自然日。
- 实际旧停点：README 的 2026-09-14 再认证完成，29 个候选与旧 exact-v1 定位仍存；没有本次自然日补查。旧通用 owner 标题不自动证明新增具体命题已有覆盖，不以旧标签反推准入，也不无差别重审旧 29。
- 已全文加载 AGENTS、RESEARCH_CONTRACT、REPORT_CONTRACTS、CODEX_RESEARCH_PROMPT、ROADMAP；来源仅使用说明、每日组及 arXiv 主题范围。State 仅查本日路由，无本日精确命中；未借 Weekly 或相邻日报研究结论构造候选。

## 1. 已执行查询与停止位置

2026-10-30 执行。arXiv `/list/<cat>/2606?show=2000&skip=0` 四个核心类入口 web 返回 404；可用替代为 `/list/<cat>/2026-06?skip=0&show=2000`。分类月目录只用于恢复有界标题线索，不是整类题摘或全文队列。

本次主线表达：language/LLM/foundation/Transformer/MoE；attention/KV/cache/serving/GPU/kernel/compile/parallel；post-training/RL/distillation；Agent/tool/memory/context；multimodal/diffusion/world model/VLA。先在 `2606.22000～2606.23742` 邻近批次浏览相关标题，再用完整题摘判断实际增量。这个 ID 边界只是检索边界，不是公开日期证据。

实际读取 `cs.CL/cs.LG/cs.AI/cs.CV` 两页（skip=0、2000，show=2000），`cs.DC/cs.RO/cs.AR/cs.PL/cs.OS/cs.PF/cs.IR/cs.MA` 一页（skip=0，show=2000；官方 total<=2000）。按上述 ID 范围取得标题线索（含交叉分类、尚未当作当日论文数）：CL=124、LG=163、AI=88、CV=200、DC=26、RO=92、AR=16、PL=6、OS=4、PF=7、IR=25、MA=10。跨类先按 ID 去重；主题词用于发现，不决定贡献。

跨日只定点核同 ID：读取 `papers/2026/06/23/README.md` 候选表的论文 ID/链接，遇同事件时复用原件可核实的身份与事件后去重，不重复评分或计 Source。未阅读相邻日整套证据结论。

机构首轮日期定点搜索共 8 条：OpenAI/Anthropic、DeepMind/Google Research、Qwen/Meta、DeepSeek/Kimi 的 `June 23, 2026`/`2026-06-23`，及 Hunyuan、Zhipu、Seed、ERNIE 的 `2026-06-23`。搜索只作线索，不以无命中证明全源覆盖。命中原件与判断见下；其他机构尚是普通待办，未伪装为外部保留项。

## 2. 首批准入校准（待 reader）

以下 3 项均已读官方完整题摘及当前事件页。拟留理由不是“可映射章节”，而是原约束→实际增量→可能改变的设计选择；公开日期组合核验进行中，未提前登记确定候选。

| ID / 原始材料 | 题摘语义与拟采用的最小增量 | 初步处置 |
| --- | --- | --- |
| [2606.23670v1 Tapered Language Models](https://arxiv.org/abs/2606.23670v1) | 均匀层宽默认将参数均布深度；本文在固定总预算下反向/正向宽度分配对照，提出 MLP 宽度随深度递减，并报告 Transformer、Gated Attention、Hope-attention、Titans 三规模结果；若证据成立，应把深度容量分配与“总参数相同”分开评价，而非把每层同宽当不可变结构。 | 深入完成；2 + 1 + 2 = 5；整合 MODEL-FFN；当前README/sole canonical R50对应层有效 |
| [2606.23567v1 Scheduling Thoughts: Learning the Order of Thought in Diffusion Language Models](https://arxiv.org/abs/2606.23567v1) | 固定去噪器下启发式解 mask 顺序影响生成质量；本文由 sequential mismatch KL 上界构造 trajectory reward，单独训练轻量 order policy，并区分 frozen-denoiser 阶段与二阶段微调；会改变“解 mask 置信度只是采样启发式”的解释，并要求拆开 schedule 收益与去噪器再训练。 | 深入完成；2 + 1 + 2 = 5；整合 MULTIMODAL-GENERATIVE-PARADIGMS；当前README/sole canonical R50对应层有效 |
| [2606.22976v1 Understanding Parallel Samplers in Masked Diffusion via Random Walks on Graphs](https://arxiv.org/abs/2606.22976v1) | 并行低熵解 mask 不必比随机更好，即使条件概率精确仍取决于条件依赖图；图随机游走提供可验真反例，bisection sampler 在精确边缘与有限阶 Markov separator 条件下得到精确采样。若成立，需把并行度选择绑定条件独立结构，而非只凭置信度排序；语言实验只支持所测迁移。 | 深入完成；2 + 1 + 2 = 5；整合 MULTIMODAL-GENERATIVE-PARADIGMS；当前README/sole canonical R50对应层有效 |

代表性排除：

- [Seed2.1 官方发布](https://seed.bytedance.com/en/blog/seed2-1-officially-released-advancing-ai-productivity)，官方日期 2026-06-23。已读核心说明，确实披露通过 RL 引导 GUI/非 GUI 动作空间混合选择的概述；但未给足新增机制、控制对照或可复查评价协议来支持长期设计变化，候选前关闭，不写成完全没有技术说明，不因品牌或新版本入选。
- [Diffuse AI Control on Fuzzy Tasks](https://alignment.anthropic.com/2026/diffuse-ai-control/)，博客日期 2026-06-23，但链接精确家族 [2606.08892](https://arxiv.org/abs/2606.08892)，v1=6/8、v2=6/17。博客说明对应已公开论文的 adversarial scorer/red-team 方法，暂无本日新机制/新实验/重要修订事件，不能把博文日当论文首公开日；不计本窗新候选，保留实际日期恢复线索。
- 2606.22138 BioMatrix、2606.22375 ARIA、2606.23443 Chemical Language Model：标题明确属于当前暂缓的生物/材料/化学领域应用与科学模型，不通过通用表示、评价或 Agent 节点重新引入。

## 3. 普通待办与外部限制

- 尚可执行：其余主线标题完整题摘、拟留日期核验、首批准入校准、必要精确版本审阅、机构来源窄补检、Books 比较、写后及最终复核。
- 已知访问现象：本机 Python 缺 `bs4`，改用标准库 HTML 解析后分类标题提取成功；Anthropic 博客 urllib 403，但 web 原件已成功，不构成正文缺口。上述均不是终态保留项。

## 4. 首批实际 Source 与 Books PRE 提案（待 reader 批准，不是已写入）

2026-10-30，R1 独立完整题摘准入通过；作者实际已读各精确 v1 的下列必要方法、关键评价与限制，未核实现或复现。root reader 的不同角色必要 Source 亦已实际读取，不再从头重复原件。

### 2606.23670v1 — Tapered Language Models

- 评分：`2 + 1 + 2 = 5`。新增是同预算下随深度重分配 FFN 宽度，而非另一个模型名；知识 gap 触发深入比较。
- Source：[v1 §2.3](https://arxiv.org/html/2606.23670v1#S2.SS3)、§3.1–3.3、§6。`sum_l d_ff(l)=L*d_ff_baseline`；宽度取 16 倍数并调整内部层使总和精确保留。固定 residual dimension/head/KV dimension，仅变 MLP。440M Transformer 选 cosine、1.5→0.5；760M/1.3B 与四种 backbone 直接复用该选择。训练 tokens=30B/50B/100B、seq=4K、global batch=.5M tokens、AdamW；硬件仅 accelerator，precision/运行时间/并发/SLO 未披露。主结果 LAMBADA perplexity 8/8 改善，WikiText 7/8，平均 commonsense 8/8；不据平均宣称每任务无反退。§6 限定 sweep 只在 440M，不证全尺寸最优；参数/FLOPs相同不等墙钟或搜索免费。残差 novelty 为诊断，不能证明唯一因果。
- 实际 owner：`MODEL-FFN`，Ch16 已读 FFN 参数/FLOPs、GLU预算和相同预算/训练行为附近正文及 Ch15/17 交接。同 ID 全书未命中；现文解释同层宽度与 gated 对照，没有深度分配恒预算命题。
- 最小拟写：在“参数量与 FLOPs”中 `Attention 对 T 有成对项…不能只比较复杂度阶数。` 完整段后、`两条 gated 分支…` 完整段前增加一段：

> 固定总 MLP 预算也不要求每层同宽：当 residual dimension 与 block 其余结构不变时，可使早层的 `d_ff(l)` 较大、后层较小，并保持 `sum_l d_ff(l)=L*d_ff_baseline`；两层或 gated MLP 的参数与理论 FLOPs 对宽度线性，因此改变的是深度容量的分配，而非总量。[受限深度分配对照](https://arxiv.org/html/2606.23670v1#S2.SS3)在 440M 上选平滑递减，再迁往 760M/1.3B 和四种主干，支持把它与均匀宽度作为替代设计比较，不证明所有规模、任务或相反训练 recipe 都适用。后层输出与 residual 更对齐只是机制诊断，不是冗余因果证明；宽度对齐、schedule 搜索、完整训练与真实 kernel/墙钟都付费，不能把同 FLOPs 改称免费加速。质量、训练稳定性或执行形状不合时，保留均匀 dense/gated FFN 与原预算。<!-- source-family:SF-2026-ARXIV-2606-23670 -->

### 2606.23567v1 — Scheduling Thoughts

- 评分：`2 + 1 + 2 = 5`。冻结内容模型、学习位置 policy，并以 teacher-forced gold path likelihood 训练；新 gap 触发深入。
- Source：[v1 §3.1–3.2/4](https://arxiv.org/html/2606.23567v1#S3)、§6.1/6.3–6.6、Limitations。`R=sum_t log p_theta(x_it|partial_gold)`；GRPO更新轻量 order policy，推理只读当前部分状态。联合 latent-order KL 的上界不能视作任意 frozen predictor 下必 tight，joint realizability/perfect-conditional 条件必须保留。SMDM1B Sudoku 先 1M puzzle 适配，再以 1000 puzzles 学 policy；91.8%是冻结denoiser阶段，97.5%另含二阶段denoiser微调，human order二阶段97.8%。LLaDA8B policy在GSM8K/MBPP训练，seq<=512，长度/块大小和五样本协议限定语言评价。训练gold/free-running gap、per-task训练与额外policy训练/forward都保留；不把self-aware叫无监督自证或oracle-free任务正确性。
- 实际 owner：`MULTIMODAL-GENERATIVE-PARADIGMS`，Ch24 已读 masked generation 位置选择、DPRM、Gt-Margin、Where-to-Unmask 等完整相关段与 Ch23/25 交接。同ID未命中。现文已有位置policy/代理不等真值，但没有 frozen denoiser 的 gold-path likelihood、联合KL与二阶段内容再训练分责。
- 最小拟写：在 DPRM 完整段（SF-2604-24357）后、Gt-Margin 开头完整段前增加一段：

> 位置 policy 还可在冻结内容 predictor 时，以完整示例的 gold token 沿所选顺序的累计 log-likelihood 作为训练回报，再在部署时只读当前部分可见状态选择下一位置。[受限路径似然调度](https://arxiv.org/html/2606.23567v1#S4)由包含 latent order 的联合分布给出 sequential mismatch 上界；它不保证任意冻结模型下上界都 tight，更不使 teacher-forced 的训练轨迹等同自由生成或正确答案。先学顺序与随后固定顺序再微调 denoiser 是两项干预，后者的质量增益不能全归给在线调度。Policy训练、gold轨迹、额外forward和各长度/块大小下的质量回归均计费；迁移、训练—部署偏移或净成本不合时，保留 confidence/Margin、原内容监督与保守schedule，不由“self-aware”批准最优顺序或正确提交。<!-- source-family:SF-2026-ARXIV-2606-23567 -->

### 2606.22976v1 — Understanding Parallel Samplers…

- 评分：`2 + 1 + 2 = 5`；可验真反例和 separator exactness 补具体理论边界，深入比较。
- Source：[v1 §3–4.2](https://arxiv.org/html/2606.22976v1#S3)、§6–7。Assumption1为所有访问的可行context上one-coordinate条件精确。两个DAG家族分别使two-at-a-time entropy或random占优。Order-k bisection每interval取中间连续至多k个token；块内顺序抽样，块间在已揭示长>=k separator条件下才并行，深度`O(k*(1+log(L/k)))`，不是任意k-token同批独立。OWT仅1024生成样本、top-p=.9、2048reference、MDLM；AR在主要质量指标仍最强，bisection约145/161 NFEs只是模型调用，不是墙钟。v1没有GSM/MBPP/HumanEval实验，不借v2补入。
- 实际 owner：Ch24 已读 entropy-bound、pivot、attention折扣与独立marginal/conditional-total-correlation相关完整段。同ID未命中。已有“条件依赖≠confidence”的通用命题，不覆盖有限阶separator、块内顺序与块间并行的明确不同权限。
- 最小拟写：在 entropy-sum 条件理论完整段（SF-2603-22248）后、`顺序还可优化剩余mask的几何形状…` 完整段前增加一段：

> 若联合结构本身可核，还能先构造真正的separator，再并行两侧，而非把低熵位置直接当独立。[图随机游走的受限反例与采样](https://arxiv.org/html/2606.22976v1#S4)显示，熵优先与随机的两位置并行会随图结构互换优势；有限order-`k` Markov链在已揭示连续长度至少`k`的separator后，不同interval才条件独立。Bisection在各interval取中间separator，块内逐坐标重新condition、块间并行；只有访问的one-coordinate条件精确时，才得到目标分布与`O(k*(1+log(L/k)))`并行深度。这不是任意语言依赖会在`k`处消失的保证；v1的OWT迁移仍低于AR主要质量，较少NFE也不计全部模型、调度与墙钟成本。结构、条件精度或质量预算不成立时，保留逐位置、小块和原保守schedule，不从几何均衡推出无损并行。<!-- source-family:SF-2026-ARXIV-2606-22976 -->

以上保留为实际PRE原稿；R2协调批准后，作者已修“其他训练recipe”与“固定已学位置policy”，按三窄位实际SAVE并顺读新增/完整邻接，R3独立actualPOST通过。三项已整合，同步本日README，不对已通过层重开或再写Books行政注；来源注中的待POST为保存时历史状态，以canonical R3后到结果为准。

## 5. 76条有界题摘的实际筛选与下一层（2026-10-30）

本表逐项基于[精确v1完整题摘及history原字段](SUP_TITLE_ABSTRACT_20261030.json)。76不是retained配额或Methods完成数；只读题摘者不称证据审阅完成。最终3项N（含23668决定性定理改判）在候选前关闭；原3项P日期跨界R20有限隔离，未计候选/评分，另Qwen博客dateP独见§22不塞回76。其余70确认当窗：官方Jun17假日特例将Jun18 18Z～Jun22 18Z的新提交最早界限定Jun23 00Z，结合[exact DOI原字段](SUP_DATACITE_20261030.json)的findable/arxiv.content/registered最晚界，各自完整区间均在Jun23BJT；不用created、Updated或ID带冒充公开日。重复事件已定点比旧Jun23候选和本日旧29精确ID，无同ID重列；此不等同接受旧空表或旧降级理由。

评分以本篇实际增量为对象：I/S中的5通常为2+1+2、6为2+2+2；HyperQuant/23546/21509/22330等个案为1+2+2=5（成熟部分不重复计新delta），逐项以候选表/本表为准。R5独核指出作者原24项C4把“未证明普遍/因果/无损”误作关闭理由，已撤回原理由，只复查受影响集合；13局部实现4分关闭已由R7实际独核批准，其他逐篇按标准审阅处理到本表当前状态。诊断/局部理论不因不普遍自动低分，成熟组合无具体增量才前N；不按数量或工作量改判。

| 精确v1 ID / 题名 | 实际新增命题或不采用的边界 | 处置 / 下一层 |
| --- | --- | --- |
| [2606.23670 Tapered Language Models](https://arxiv.org/abs/2606.23670v1) | 固定总宽度沿深度前移容量，而不是增加总参数；原同宽选择须独立比较。 | 深入完成；2 + 1 + 2 = 5；整合 MODEL-FFN；当前README/sole canonical R50对应层有效 |
| [2606.23567 Scheduling Thoughts: Learning the Order of Thought in Diffusion Language Models](https://arxiv.org/abs/2606.23567v1) | 冻结denoiser、以gold-path likelihood学位置policy，与后续内容微调分责。 | 深入完成；2 + 1 + 2 = 5；整合 MULTIMODAL-GENERATIVE-PARADIGMS；当前README/sole canonical R50对应层有效 |
| [2606.23406 HyperQuant: A Rate-Distortion-Optimal Quantization Pipeline for Large Language and Diffusion Models](https://arxiv.org/abs/2606.23406v1) | Hadamard/晶格/熵编码与KV内积无偏校正结合，需重新比较表示bits与可执行Tensor-Core路径。 | 深入完成；1 + 2 + 2 = 5；整合 INFER-TENSORRT-LLM；当前README/sole canonical R50对应层有效 |
| [2606.22874 SpotAttention: Plug-In Block-Sparse Routing for Pretrained Long-Context Transformers](https://arxiv.org/abs/2606.22874v1) | 冻结主干的蒸馏selector输出分布，改变稀疏候选选择及自适应预算接口。 | 深入完成；2 + 1 + 2 = 5；整合 MODEL-LONG-CONTEXT；当前README/sole canonical R50对应层有效 |
| [2606.22976 Understanding Parallel Samplers in Masked Diffusion via Random Walks on Graphs](https://arxiv.org/abs/2606.22976v1) | 有限阶separator条件下块内顺序、块间并行，修正置信排序等同可并行的解释。 | 深入完成；2 + 1 + 2 = 5；整合 MULTIMODAL-GENERATIVE-PARADIGMS；当前README/sole canonical R50对应层有效 |
| [2606.22406 Asymptotic Signal Subspace Recovery in Softmax Attention Models](https://arxiv.org/abs/2606.22406v1) | 在可核的一维signal/nuisance模型中，把随机query学习与确定ODE连接，并给高维/step-size下几乎处处signal-subspace收敛条件；它改变attention能否从噪声学出信号的条件性解释，不需先证明真实Transformer全适用。 | 深入完成；2 + 1 + 2 = 5；整合 MODEL-SELF-ATTENTION；当前README/sole canonical R50对应层有效 |
| [2606.22942 Understanding Knowledge Distillation in Post-Training: When It Helps and When It Fails](https://arxiv.org/abs/2606.22942v1) | 数据量与teacher强度交互使KD相对SFT收益反转，改变是否蒸馏及teacher选择。 | 标准完成；2 + 1 + 2 = 5；已有覆盖 TRAIN-SFT；当前README/sole canonical R50对应层有效 |
| [2606.23668 On the Limits of Prompt-Conditioned Language Models as General-Purpose Solvers](https://arxiv.org/abs/2606.23668v1) | 定点Thm1是预设packing/互信息下Fano，Thm2定义可行集合infKL再取期望，未增本项目可用LLM-specific新界/反证；详见§11原件理由，成熟原则的prompt映射不足以作新增贡献。 | root R10批准候选前N，不评分；保原初筛与恢复轨迹 |
| [2606.23525 Self-Compacting Language Model Agents](https://arxiv.org/abs/2606.23525v1) | 给工具不保证恰当调用，判词本身不执行压缩；周期rubric与实际summary工具共同改变压缩时点；新增的是何时允许/抑制compaction的具体控制条件，而非元认知正确性。 | 深入完成；2 + 1 + 2 = 5；整合 AGENT-CONTEXT；当前README/sole canonical R50对应层有效 |
| [2606.23104 ReNIO: Reweighting Negative Trajectory Importance for LLM On-Policy Distillation](https://arxiv.org/abs/2606.23104v1) | 错误SGO与正确SGO监督不对称，prefix概率比加权改变OPD预算和样本选择。 | 深入完成；2 + 1 + 2 = 5；整合 TRAIN-RLHF；当前README/sole canonical R50对应层有效 |
| [2606.22305 Learning at the Right Pace: Adaptive Data Scheduling Improves LLM Reinforcement Learning](https://arxiv.org/abs/2606.22305v1) | 新增是cluster级与cluster内边界采样两个已有控制量的局部组合，实现上替换uniform采样；本次只记录该具体data-scheduler配方，不把组合或均值提升再计成新的课程学习原则。 | 已关闭；1 + 1 + 2 = 4；仅报告；当前README/sole canonical R50对应层有效 |
| [2606.22570 What are Key Factors for Updates in RL for LLM Reasoning?](https://arxiv.org/abs/2606.22570v1) | 每rollout梯度步数经importance-ratio/clipping改变token更新归属，需按off-policy程度比较clip规则。 | 深入完成；2 + 1 + 2 = 5；整合 TRAIN-GRPO；当前README/sole canonical R50对应层有效 |
| [2606.22540 PolicyTrim: Boosting Intrinsic Policy Efficiency of Vision-Language-Action Models](https://arxiv.org/abs/2606.22540v1) | 把VLA效率拆成可靠action-chunk长度与物理steps，而不只降单forward延迟。 | 深入完成；2 + 2 + 2 = 6；整合 MULTIMODAL-EMBODIED-VLA；当前README/sole canonical R50对应层有效 |
| [2606.23105 Compression and Retrieval: Implicit Memory Retrieval for Video World Models](https://arxiv.org/abs/2606.23105v1) | 新增是viewpoint位置条件与context-compression网络构成的具体attention-memory实现；本次保留这一局部表示/检索配方，不采用为新的persistent-state或scene记忆有效性解释。 | 已关闭；1 + 1 + 2 = 4；仅报告；当前README/sole canonical R50对应层有效 |
| [2606.23617 RECALL: Recovery Experience Collection for Active Lifelong Learning in Vision-Language-Action Models](https://arxiv.org/abs/2606.23617v1) | 主动uncertainty recovery采样提高适配但仅新数据会遗忘，需保plasticity/retention分账。 | 深入完成；2 + 1 + 2 = 5；整合 MULTIMODAL-EMBODIED-VLA；当前README/sole canonical R50对应层有效 |
| [2606.23041 SPAR: Semantic-Pixel Self-Alignment and Adaptive Routing for Unified Multimodal Models](https://arxiv.org/abs/2606.23041v1) | semantic/pixel两流tokenizer与内部teacher分责，改变统一理解/生成表示的监督来源。 | 标准完成；2 + 1 + 2 = 5；已有覆盖 MULTIMODAL-REPRESENTATION；当前README/sole canonical R50对应层有效 |
| [2606.22249 On the Expressive Power of Weight Quantization in Large Language Models](https://arxiv.org/abs/2606.22249v1) | 1.58bit表达阈值与降质理论如成立将改写量化精度选择；须限定数学模型而非宣传硬下界。 | 争议；2 + 1 + 2 = 5；暂缓；当前README/sole canonical R50对应层有效 |
| [2606.22317 Curriculum Reinforcement Learning Can Incentivize Reasoning Capacity in LLMs Beyond the Base Model](https://arxiv.org/abs/2606.22317v1) | teacher在base能力边界注入轨迹后再RL，与RL只重分配现有轨迹的容量判断不同。 | 标准完成；2 + 1 + 2 = 5；已有覆盖 TRAIN-SFT；当前README/sole canonical R50对应层有效 |
| [2606.22330 Hypothesis-Driven Skill Optimization for LLM Agents](https://arxiv.org/abs/2606.22330v1) | frozen curator/executor之间用可证伪skill hypothesis与paired control/treatment运行决定批准，并检验反馈噪声/跨executor失配；会改变反思文字直接变永久skill的采用条件。 | 标准完成；1 + 2 + 2 = 5；已有覆盖 AGENT-MEMORY；当前README/sole canonical R50对应层有效 |
| [2606.22357 ORBIT: Training-Free Multi-Attribute Behavioral Steering via Orthogonal Subspace Rotation](https://arxiv.org/abs/2606.22357v1) | 多属性向量直接相加会失衡/抵消，改由共享SVD子空间的一次norm-preserving旋转，再分开per-token gate与additive boost；新增的是控制对象与干扰处理接口，而非安全保证。 | 深入完成；2 + 1 + 2 = 5；整合 MODEL-TRANSFORMER-LAYER；当前README/sole canonical R50对应层有效 |
| [2606.22361 First-Token Broadcasters: Mechanistic Origins of Language Identity and Distributed Robustness in Transformers](https://arxiv.org/abs/2606.22361v1) | head ablation与Base/Instruct对照使language-identity定位随训练改变，限制单一固定语言电路的解释。 | 标准完成；2 + 1 + 2 = 5；已有覆盖 MODEL-MULTI-HEAD-ATTENTION；当前README/sole canonical R50对应层有效 |
| [2606.22417 Code Isn't Memory: A Structural Codebase Index Inside a Coding Agent](https://arxiv.org/abs/2606.22417v1) | 固定harness/model三arm配对对照区分结构index与agentic grep，改写仅看retrieval成本的部署选择。 | 标准完成；2 + 1 + 2 = 5；已有覆盖 AGENT-CONTEXT；当前README/sole canonical R50对应层有效 |
| [2606.22473 Interleaved Speech Language Models Latently Work In Text](https://arxiv.org/abs/2606.22473v1) | 不同speech-text模型中text token在中间层可读出并经历next-text预测，再回speech空间，且比较interleaving/init；诊断即可改变跨模态计算解释，未因果只限制采用强度。 | 深入完成；2 + 1 + 2 = 5；整合 MULTIMODAL-REPRESENTATION；当前README/sole canonical R50对应层有效 |
| [2606.22511 Breaking the Likelihood Trap: Variance-Calibrated Modulation for Large Language Model Decoding](https://arxiv.org/abs/2606.22511v1) | 新增是PMI项与按logit标准差缩放的重复惩罚放在truncation前的局部打分规则；记录该采样实现替代，但不进一步采用为新的校准理论或一般多样性机制。 | 已关闭；1 + 1 + 2 = 4；仅报告；当前README/sole canonical R50对应层有效 |
| [2606.22600 On the Position Bias of On-Policy Distillation](https://arxiv.org/abs/2606.22600v1) | student/teacher前缀偏离使后位token监督退化，改变uniform-token OPD目标。 | 深入完成；2 + 1 + 2 = 5；整合 TRAIN-RLHF；当前README/sole canonical R50对应层有效 |
| [2606.22627 Orthogonal Representation Editing: Decoupling Semantic Entanglement in Batch Knowledge Editing of LLMs](https://arxiv.org/abs/2606.22627v1) | 新增是共同semantic子空间的orthogonal编辑向量和gated head组合；本次仅保局部batch-edit实现，不以接口描述建立重要的新事实存储/擦除或干扰边界。 | 已关闭；1 + 1 + 2 = 4；仅报告；当前README/sole canonical R50对应层有效 |
| [2606.22798 Does the Same Token Mean the Same State? MoE Routing as Signal for Reasoning Control](https://arxiv.org/abs/2606.22798v1) | 同token的MoE routing state仍携带轨迹差异，可替代answer-string投票接口而非充当verifier。 | 深入完成；2 + 1 + 2 = 5；整合 MODEL-MOE；当前README/sole canonical R50对应层有效 |
| [2606.22830 Finding the Evidence: Discovering Decision-Supporting Tokens for On-Policy Reasoning Distillation](https://arxiv.org/abs/2606.22830v1) | 区分uncertain decision与confident-wrong evidence token，改变只按熵分配distillation监督的选择。 | 争议；2 + 1 + 2 = 5；暂缓；当前README/sole canonical R50对应层有效 |
| [2606.22840 RLM-Cascade: Response-Level Speculative Decoding for Cost-Efficient LLM API Serving](https://arxiv.org/abs/2606.22840v1) | 把draft/verify提升到API response级并按复杂度bypass、对schema-critical工具调用回原模型；该消费接口不继承token-exact分布，但可改变不共享词表时的质量/费用选择。 | 深入完成；2 + 1 + 2 = 5；整合 INFER-SPECULATIVE-DECODING；当前README/sole canonical R50对应层有效 |
| [2606.22844 RaMem: Contextual Reinstatement for Long-term Agentic Memory](https://arxiv.org/abs/2606.22844v1) | 新增是episodic字段、query recall条件与context-preserved synthesis的pipeline实现；本次只记录该局部检索条件化配方，时间/provenance有效性本身是已成熟原则，不重复计重要机制。 | 已关闭；1 + 1 + 2 = 4；仅报告；当前README/sole canonical R50对应层有效 |
| [2606.22936 When Agents Commit Too Soon: Diagnosing Premature Commitment in LLM Agents](https://arxiv.org/abs/2606.22936v1) | hidden commitment预测跨run一致性但不区分正确/错误，明确诊断传感器与正确性gate边界。 | 标准完成；2 + 1 + 2 = 5；仅报告；当前README/sole canonical R50对应层有效 |
| [2606.22953 Plans Don't Persist: Why Context Management Is Load Bearing for LLM Agents](https://arxiv.org/abs/2606.22953v1) | plan replay pairing识别reasoning-trace残留混杂，context eviction实际降成功且probe重现无救，修正计划已内化假设。 | 标准完成；2 + 1 + 2 = 5；已有覆盖 AGENT-CONTEXT；当前README/sole canonical R50对应层有效 |
| [2606.23019 ScalingAttention: Discovering Intrinsic Sparse Attention Topology for Video Diffusion Transformers](https://arxiv.org/abs/2606.23019v1) | 离线权重稀疏topology与在线fidelity预算/硬件kernel分开，改变动态搜索开销选择。 | 深入完成；2 + 2 + 2 = 6；整合 INFER-TENSORRT-LLM；当前README/sole canonical R50对应层有效 |
| [2606.23038 EvoRubrics: Dynamic Rubrics as Rewards via Adversarial Co-Evolution for LLM Reinforcement Learning](https://arxiv.org/abs/2606.23038v1) | policy与rubric生成器在每训练步adversarial共演化，改变static scorer饱和/外部judge依赖。 | 深入完成；2 + 1 + 2 = 5；整合 TRAIN-RLHF；当前README/sole canonical R50对应层有效 |
| [2606.23063 Attention-Spectrum Regularization for Replay-Free Continual Multimodal LLMs](https://arxiv.org/abs/2606.23063v1) | 保存skill条件attention谱prototype、以phase-invariant谱漂移正则约束新任务更新，替代保旧teacher/replay；新增的是需保存的retention状态及其sufficiency条件，不需普遍不遗忘。 | 深入完成；2 + 1 + 2 = 5；整合 TRAIN-SFT；当前README/sole canonical R50对应层有效 |
| [2606.23181 DART: Draft-Agreement Routing for Training-Free Adaptive Thinking Budgets in Hybrid Reasoning Models](https://arxiv.org/abs/2606.23181v1) | 新增是两份draft agreement触发模式与entropy分预算的局部router规则；本次仅保不用标签训练的具体实现分支，不将同源多样本agreement成熟思路或预算曲线计作新机制。 | 已关闭；1 + 1 + 2 = 4；仅报告；当前README/sole canonical R50对应层有效 |
| [2606.23276 Exposing the Illusion of Erasure in Knowledge Editing for LLMs](https://arxiv.org/abs/2606.23276v1) | 参数编辑后旧知识可被adversarial elicitation恢复，修正输出压制等于知识擦除的采用边界。 | 标准完成；2 + 1 + 2 = 5；已有覆盖 TRAIN-SFT；当前README/sole canonical R50对应层有效 |
| [2606.23296 IOI: Decoupling Kinematics and Physics for Interactive World Models](https://arxiv.org/abs/2606.23296v1) | 解析kinematics提供确定轨迹、生成器负责交互外观，改变纯data-driven世界模型的控制接口。 | 深入完成；2 + 2 + 2 = 6；整合 MULTIMODAL-WORLD-MODELS；当前README/sole canonical R50对应层有效 |
| [2606.23419 GRINQH: Graded Input-based Quantization Hierarchy for Efficient LLM Generation](https://arxiv.org/abs/2606.23419v1) | decode按activation动态分precision并用nested layout/kernel消费，改变静态bits与phase执行的绑定。 | 深入完成；2 + 2 + 2 = 6；整合 INFER-TENSORRT-LLM；当前README/sole canonical R50对应层有效 |
| [2606.23546 The Energy Consumption of Transformer Fine-Tuning: A Roofline-Inspired Scaling Model](https://arxiv.org/abs/2606.23546v1) | 用实际并行speedup修正compute/memory proxy到设备能耗的映射；会改变以参数/GPU-hours直推energy的规划模型，需审校准/外推和预测误差而不是把roofline名称计增量。 | 标准完成；1 + 2 + 2 = 5；已有覆盖 PLATFORM-COST；当前README/sole canonical R50对应层有效 |
| [2606.23568 SVD-Surgeon: Optimal Singular-Value Surgery for Large Language Model Compression](https://arxiv.org/abs/2606.23568v1) | 把被截singular值造成的二阶loss扰动分配给保留singular值补偿，并据此给prune saliency；新增的是固定factorization下仍可改系数的operator，不等通用最优也可入选。 | 深入完成；2 + 1 + 2 = 5；整合 INFER-TENSORRT-LLM；当前README/sole canonical R50对应层有效 |
| [2606.23581 Kamera: Unified Position-Invariant Multimodal KV Cache for Training-Free Reuse](https://arxiv.org/abs/2606.23581v1) | RoPE relocation之外还需跨chunk conditioning patch，single-hop命中不足以验收multihop KV复用。 | 深入完成；2 + 2 + 2 = 6；整合 INFER-KV-CACHE；当前README/sole canonical R50对应层有效 |
| [2606.23607 Scaling Linear Mode Connectivity and Merging to Billion Parameter Pretrained Transformers](https://arxiv.org/abs/2606.23607v1) | 对称变换与双端点联合对齐分开函数等价与Euclidean插值路径，改变直接weight merge可行条件。 | 深入完成；2 + 1 + 2 = 5；整合 TRAIN-CHECKPOINT；当前README/sole canonical R50对应层有效 |
| [2606.23623 dVLA-RL: Reinforcement Learning over Denoising Trajectories for Discrete Diffusion Vision-Language-Action Models](https://arxiv.org/abs/2606.23623v1) | 最终action marginal不可解时改优化denoising path joint，必须区分轨迹目标与终态策略分布。 | 标准完成；2 + 1 + 2 = 5；已有覆盖 MULTIMODAL-EMBODIED-VLA；当前README/sole canonical R50对应层有效 |
| [2606.23641 Flatness Preserves Instruction Following in Vision-Language-Action Models](https://arxiv.org/abs/2606.23641v1) | 新增是同robot数据下采用SAM/选择性sharpness的局部训练recipe与instruction-following证据；本次记录该VLA适配选择，不将成熟flatness优化方法本身再计新学习机制。 | 已关闭；1 + 1 + 2 = 4；仅报告；当前README/sole canonical R50对应层有效 |
| [2606.23740 Weight-Space Geometry of Offline Reasoning Training](https://arxiv.org/abs/2606.23740v1) | v1 Jun21但registered Jun24，组合跨Jun23/24；拟保同数据六loss几何与DPO学习率混杂边界，先恢复实际公告日。 | 贡献线索保留；日期普通待办，不先计候选 |
| [2606.20698 SafeDojo: Safe Reinforcement Learning for VLA via Interactive World Model](https://arxiv.org/abs/2606.20698v1) | v1 Jun15早于holiday区间，registered Jun23只能上界；拟保imagined task reward/safety cost分责与constrained GRPO，先恢复日期。 | 贡献线索保留；日期普通待办，不先计候选 |
| [2606.20754 Perturbation-Based Uncertainty for Failure Detection in Vision-Language-Action Models](https://arxiv.org/abs/2606.20754v1) | v1 Jun18 05:41早于holiday区间，registered Jun23只能上界；先恢复日期，再判断activation扰动uncertainty的局部增量。 | 贡献线索保留；日期普通待办，不先计候选 |
| [2606.20785 Fara-1.5: Scalable Learning Environments for Computer Use Agents](https://arxiv.org/abs/2606.20785v1) | 环境/solver/verifier模块与多尺度SFT数据配方，题摘只给组合与榜单收益，未提出可改变本项目设计的新执行机制/边界；日期无须为此追完。 | 候选前N，不评分 |
| [2606.20814 What Shapes Emergent Misalignment? Insights from Training Dynamics, Model Priors, and Data](https://arxiv.org/abs/2606.20814v1) | 相近或更低fine-tuning loss未找到更好broad alignment，pretrain/instruct priors预测后续差异，限制loss代理解释。 | 标准完成；2 + 1 + 2 = 5；已有覆盖 TRAIN-SFT；当前README/sole canonical R50对应层有效 |
| [2606.20867 FOCA: Future-Oriented Conditioning for Data-Efficient Vision-Language-Action Adaptation](https://arxiv.org/abs/2606.20867v1) | future latent交互预测与goal observation对齐支持action-free co-training，改变few-shot VLA额外监督接口。 | 标准完成；2 + 1 + 2 = 5；已有覆盖 MULTIMODAL-EMBODIED-VLA；当前README/sole canonical R50对应层有效 |
| [2606.20936 Comparing Transformers and Hybrid Models at the Token Level](https://arxiv.org/abs/2606.20936v1) | matched token对照使hybrid状态语义收益与attention复制/闭括号优势分离，不以平均loss判普遍替代。 | 标准完成；2 + 1 + 2 = 5；已有覆盖 MODEL-LONG-CONTEXT；当前README/sole canonical R50对应层有效 |
| [2606.20945 Grouped Query Experts: Mixture-of-Experts on GQA Self-Attention](https://arxiv.org/abs/2606.20945v1) | GQA保持dense KV、仅稀疏激活query-head experts，区分query compute与KV-cache预算。 | 深入完成；2 + 1 + 2 = 5；整合 MODEL-MULTI-HEAD-ATTENTION；当前README/sole canonical R50对应层有效 |
| [2606.20959 Right Knowledge, Wrong Answer: Test-Time Steering for Temporal Fact Conflicts in Open-Weight Language Models](https://arxiv.org/abs/2606.20959v1) | 新增是temporal-conflict检测、层定位和newer-fact方向steering的局部流程；本次记录该activation-control实现，不额外采用为新事实来源或通用知识更新机制。 | 已关闭；1 + 1 + 2 = 4；仅报告；当前README/sole canonical R50对应层有效 |
| [2606.20971 UNITY: Attention Flow Networks for Adaptive Conditioning in Diffusion](https://arxiv.org/abs/2606.20971v1) | 新增是universal→specialized两阶段adapter与spatial/channel flow fusion的局部结构；本次记录该复合conditioning实现，不把shared/specialized训练的成熟原则重新计重要机制。 | 已关闭；1 + 1 + 2 = 4；仅报告；当前README/sole canonical R50对应层有效 |
| [2606.21144 AdaMem: Learning What to Remember for Personalized Long-Horizon LLM Agents](https://arxiv.org/abs/2606.21144v1) | 新增是role-specific自然语言memory policy随周级QA作patch/rollback的局部写入控制器；本次只记录这套personalization实现，不将已有write-control/反馈rollback原则计新长期机制。 | 已关闭；1 + 1 + 2 = 4；仅报告；当前README/sole canonical R50对应层有效 |
| [2606.21257 An Empirical Study of OpenPangu Quantization on Ascend NPUs](https://arxiv.org/abs/2606.21257v1) | 统一Ascend/OpenPangu校准下model-size与位宽质量反转/W4A4非有限结果，限制GPU量化经验的直接迁移。 | 标准完成；2 + 1 + 2 = 5；已有覆盖 INFER-TENSORRT-LLM；当前README/sole canonical R50对应层有效 |
| [2606.21262 ARCO: Adaptive Rubric with Co-Evolution for Multi-Step LLM-Based Agents](https://arxiv.org/abs/2606.21262v1) | 同backbone rubric/score双head与step-sum到terminal约束改变step reward构造及共演化训练责任。 | 深入完成；2 + 1 + 2 = 5；整合 TRAIN-RLHF；当前README/sole canonical R50对应层有效 |
| [2606.21345 Factual Retrieval in LLMs Is a Redundant, Distributed and Non-Contiguous Process](https://arxiv.org/abs/2606.21345v1) | iterative patching得到多个不连续可替代fact path，限制单层定位等于唯一知识存取位置的解释。 | 深入完成；2 + 1 + 2 = 5；整合 WORLDVIEW-LLM-INTELLIGENCE；当前README/sole canonical R50对应层有效 |
| [2606.21372 NAC: Neural Action Codec for Vision-Language-Action Models](https://arxiv.org/abs/2606.21372v1) | action codec借音频架构但替换mel loss，区分kinematic fidelity与audio perceptual目标，改变tokenizer/decoder接口。 | 标准完成；2 + 1 + 2 = 5；已有覆盖 MULTIMODAL-EMBODIED-VLA；当前README/sole canonical R50对应层有效 |
| [2606.21428 Does Mixture-of-Experts Actually Help Inference on Consumer and Edge Hardware? An Empirical Study](https://arxiv.org/abs/2606.21428v1) | 同active参数MoE在两个设备实测更慢/更耗能，按total footprint、dispatch与KV压力而非仅FLOPs选模型。 | 标准完成；2 + 2 + 2 = 6；已有覆盖 MODEL-MOE；当前README/sole canonical R50对应层有效 |
| [2606.21448 Fast-TurboQuant: A Multiplier-Free Online Vector Quantization Approach](https://arxiv.org/abs/2606.21448v1) | 新增是用成熟FJLT/Rademacher/FWHT替换dense随机投影以及padding的局部实现取舍；本次保具体算术/维度变化，不把成熟变换的复杂度本身计新量化机制或LLM KV实测证据。 | 已关闭；1 + 1 + 2 = 4；仅报告；当前README/sole canonical R50对应层有效 |
| [2606.21497 Breaking chains with trees: Deep learning with $\mathcal{O}(\log N)$ parallel time complexity](https://arxiv.org/abs/2606.21497v1) | 层树状local objectives替代完整backprop依赖，需区分理想parallel depth与真实训练/通信成本。 | 深入完成；2 + 1 + 2 = 5；整合 TRAIN-PRETRAINING；当前README/sole canonical R50对应层有效 |
| [2606.21509 A Stitch in Time Saves Nine: Preserving Policy Compatibility Under Perception Updates in End-to-End Autonomous Driving](https://arxiv.org/abs/2606.21509v1) | perception更新后保持policy冻结，用轻量latent stitcher恢复consumer兼容；sensor/domain/initialization变化与重训成本对照可能修正必须全policy重训的判断，非普遍保证也应审。 | 标准完成；1 + 2 + 2 = 5；已有覆盖 MULTIMODAL-EMBODIED-VLA；当前README/sole canonical R50对应层有效 |
| [2606.21562 Compressing Observation History into Agent Memory: Distilling Transformers into Recurrent Transformers](https://arxiv.org/abs/2606.21562v1) | 教师显式fixed bottleneck监督recurrent memory，改变全历史teacher到固定状态student的压缩责任。 | 深入完成；2 + 1 + 2 = 5；整合 MODEL-LONG-CONTEXT；当前README/sole canonical R50对应层有效 |
| [2606.21611 The Two-Hump Problem: Bridging the Difficulty Gap in Mathematical Reinforcement Learning](https://arxiv.org/abs/2606.21611v1) | Andrews–Curtis数学搜索的难度分布/造数/supermoves是领域RL研究；题摘未建立LLM训练或通用学习机制的新直接证据，不能借课程类比纳入。 | 候选前N，不评分 |
| [2606.21649 EvoEmbedding: Evolvable Representations for Long-Context Retrieval and Agentic Memory](https://arxiv.org/abs/2606.21649v1) | recurrent latent memory改变context-conditioned embedding与query目标，检索表示不再只是静态片段编码。 | 深入完成；2 + 1 + 2 = 5；整合 AGENT-RAG；当前README/sole canonical R50对应层有效 |
| [2606.21704 When Compression Helps and When It Hurts: Condition-Aware Analysis of Chain-of-Thought Distillation](https://arxiv.org/abs/2606.21704v1) | 解耦pruning granularity/rewrite/压缩预算发现领域反转及训练短不等推理短，改变CoT压缩费用假设。 | 标准完成；2 + 1 + 2 = 5；已有覆盖 TRAIN-SFT；当前README/sole canonical R50对应层有效 |
| [2606.21775 Beyond the Next Step: Variable-Length Latent World Models for Long-Horizon Planning](https://arxiv.org/abs/2606.21775v1) | 用可变长度action sequence直接预测终点latent，替代单步递归rollout并显式长程训练/规划合同。 | 深入完成；2 + 1 + 2 = 5；整合 MULTIMODAL-WORLD-MODELS；当前README/sole canonical R50对应层有效 |
| [2606.21802 When to Plan, When to Polish: Noise Level as a Granularity Axis for Diffusion Language Models](https://arxiv.org/abs/2606.21802v1) | noise level控制训练corruption与commit granularity，而非添加显式planner；需分别验训练/部署路径。 | 深入完成；2 + 1 + 2 = 5；整合 MULTIMODAL-GENERATIVE-PARADIGMS；当前README/sole canonical R50对应层有效 |
| [2606.21803 Test-Time Training with Next-Token Prediction](https://arxiv.org/abs/2606.21803v1) | 用下一位置contextual hidden state监督fast-weight write，改变local proxy与NTP因果目标之间的匹配。 | 深入完成；2 + 1 + 2 = 5；整合 MODEL-LONG-CONTEXT；当前README/sole canonical R50对应层有效 |
| [2606.21847 UniRank: Unified Rank Allocation for Low-Rank LLM Compression](https://arxiv.org/abs/2606.21847v1) | 新增是local singular energy与global module cosine组合的rank打分及分解权重上的LoRA实现；本次保局部allocation/update配方，不将全局rank预算或避免二次截断成熟约束再计重要机制。 | 已关闭；1 + 1 + 2 = 4；仅报告；当前README/sole canonical R50对应层有效 |
| [2606.21848 Keyless Attention: Value-Space Routing and Value-Only Caching for Efficient Transformers](https://arxiv.org/abs/2606.21848v1) | 去掉K projection、value-space routing耦合寻址与取值，改变cache表示而非仅压KV bits。 | 深入完成；2 + 2 + 2 = 6；整合 MODEL-SELF-ATTENTION；当前README/sole canonical R50对应层有效 |
| [2606.21935 CoRDE: Concept-Prior Routed Diffusion Experts for Structural Generalization in Robot Manipulation](https://arxiv.org/abs/2606.21935v1) | 新增是concept→responsibility软映射/entropy控制与shared LoRA experts的局部diffusion-policy组合；本次保该router实现，不将semantic prior、变分分解或低秩专家成熟原则再计重要机制。 | 已关闭；1 + 1 + 2 = 4；仅报告；当前README/sole canonical R50对应层有效 |
| [2606.21982 CoDMD: Copula-aware Distribution Matching Distillation for Fast Video Generation](https://arxiv.org/abs/2606.21982v1) | score关系矩阵补跨样本/帧relational约束，需分开边缘distribution matching与联合关系目标。 | 深入完成；2 + 1 + 2 = 5；整合 MULTIMODAL-GENERATIVE-PARADIGMS；当前README/sole canonical R50对应层有效 |
| [2606.21994 Prefix-Guided On-Policy Distillation: Mining Golden Trajectories from Rollouts](https://arxiv.org/abs/2606.21994v1) | 固定prefix probe的teacher/student overlap决定是否续长rollout，改变OPD每候选等预算规则。 | 深入完成；2 + 1 + 2 = 5；整合 TRAIN-RLHF；当前README/sole canonical R50对应层有效 |

前三项actualPOST不再重开。作者将准入与评分分开：上述24项逐项保正面delta；13项确属单组件局部实现者以1+1+2=4关闭，另3项局部实现跨producer/consumer或测量边界者为1+2+2=5，其余具体重要机制/条件证据为2+1+2=5。root canonical R7已实际读13项完整题摘、histories及精确DOI/holiday日期组合，批准13项低分关闭（仅最小局部实现事实，不称Methods完成，不采用未审数字或强宣传）；不是因“未证明普遍”关闭。R6只审批第二批五项，不借它授其他通过；以上不代DAY或外部保留项验收。

## 6. 第二批五项必要 Source 与具体 Books 提案

作者实际分页读取精确v1必要方法、关键评价与直接限制；root另已独立读各必要主文/反侧，可复用该不同角色层，不再从头重复Methods。以下为标准审阅所得限定结论；遇明确知识差额的采用部分深入比较，未核实现或复现，不因题摘读完称完成。

### 2606.23406v1 HyperQuant — Source完成，最小PRE待审

- 评分`1+2+2=5`。原增量为weight/KV与实际MMA消费的统一codec，而非把Hadamard、晶格、熵编码成熟原理各算新机制。
- [§4](https://arxiv.org/html/2606.23406v1#S4)与§5.1–5.4：weights离线编码、KV在线编码；KV可选rotation与subtractive dither，默认/是否启用须分别绑定，不把理想无偏证明当默认执行。Quality使用pseudoquant（保存等价dequantized BF16 tensor）与真正存Rice bitstream的resident/throughput测试分开。§5.3对变长Rice码增加每S个符号的32bit起始offset及k，substream内仍顺序扫描；大S摊薄metadata却减少可并行threads，S=512是论文工作点而非通用最优。
- §6.6/Table10、§8：单H100、Llama3.1-8B-Instruct、BF16 base、4bps，prefill一次2048token forward，decode M=1；输出长度/并发/SLO在该表未披露，不外推服务。BF16 decode51.8 tok/s，W-only7.8、KV-only10.8、W+KV5.4；resident14.96GiB→W-only5.29，但KV装载时空cache的resident不计生成后节省。真正KV节省约3.79倍，仍付每步全past re-decode与QJL逆旋转，不能把compression或某kernel内1.5倍改善改名端到端加速。未来fused MMA/rANS方向不是已验证实现。
- 实际owner `INFER-TENSORRT-LLM`，Ch49已读lossless ZipServ/阶段共存、规则packed量化重建及单次Hadamard量化完整相关段和Ch48/50交接。同ID无命中；现文虽有“压缩不等加速”，未解释变长有损code如何用substream offset换随机访问/并行occupancy。
- 拟在“规则码流与自适应重建可以分离”原packed-code段及其source binding后、数值验收段前加一段：

> 另一条容量优先分支允许量化索引再经变长熵编码，但符号起始bit依赖前面全部码长，不能把更少bits直接交给原定宽Tensor Core路径。一个[受限Rice-code实现](https://arxiv.org/html/2606.23406v1#S5.SS3)把符号分成substreams，另存起始offset与编码参数，分别解码后再恢复为MMA输入；更长substream降低metadata比例，却保留流内串行并减少并行threads。Weights可离线编码，KV则新增在线编码及每步历史解码，质量pseudoquant与真实压缩驻留/吞吐也要分验。H100对照取得容量节省却明显慢于BF16，局部fusion改善不等端到端获益；packing、offset、解码scratch、格式cast与所有重读都付费。解码或执行预算不合时，保留规则packed格式、独立解压或原BF16路径，不从晶格逼近或理论压缩率批准无损质量和serving加速。<!-- source-family:SF-2026-ARXIV-2606-23406 -->

### 2606.22874v1 SpotAttention — Source完成，最小PRE待审

- 评分`2+1+2=5`。精确[§2](https://arxiv.org/html/2606.22874v1#S2)/setup、§4.2/4.3、§5.2–5.3与Limitations：冻结backbone，selector的forward KL可在全keys或自选topK支集上各自重归一；teacher是softmax后head均值。静态topK与dual-topP不同：sink/recency先保留，residual blocks经block-max score再softmax，累积到p且设K_min，不是原token质量的精确相加。
- DenseKL在更长长度下分布过尖，使topP在少量block饱和；SparseKL为经验上更可用的shape而非全尾概率校准保证。100M FineWeb-Edu、16K训练，Qwen家族5个主评估backbone（native Qwen3≤32K，Qwen3.5≤128K）。准确率基准与YaRN×16 latency扩到512K是不同合同；single B200、sparse Decode而Prefill dense，原backbone KV全保，另有selector K-cache。selector INT4/FP4实际缩内存但dequant使decode selector变慢，FP4端到端也退，未测大batch/multiGPU/SLO。bootstrap误差内接近不等全任务无损，激进topP有反退。
- 实际owner `MODEL-LONG-CONTEXT`，Ch22已读per-head block、周期selector、native NSA的完整相关段与Ch21/23交接。旧同ID只在Review notes，并非当前正文。已有“selector需校准”，没有loss支集→分布形状→mass-budget是否可消费这一具体交接。
- 拟在NSA原完整段（以“远程block时不可恢复的信息损失。”结束）后、laLTE原完整段前加一段：

> 可训练selector也可以只附着于冻结dense模型，而不与backbone从头共同训练；此时“选得对”还不等于输出概率可直接决定读取预算。[受限selector对照](https://arxiv.org/html/2606.22874v1#S2)在全key上匹配KL时出现过尖分布，自选top-K支集内重归一训练则给出不同shape；这只是所测分布的经验边界，不是支集外校准证明。若再把每block最大score经softmax后按top-p取集，所累积的是selector的block分布，不是原Attention token质量之和，sink/recency与最低预算也须显式保留。该分支减少Decode读取，却仍保存完整backbone KV并新增selector cache，Prefill仍dense；量化selector可省memory却因dequant损延迟。额外训练、打分/排序、双cache与全部生成回归均计费；shape、关键证据覆盖或净预算失配时，保留固定top-K、保守稀疏或dense，不由低KL或高p批准无损读取和生产SLO。<!-- source-family:SF-2026-ARXIV-2606-22874 -->

### 2606.23104v1 ReNIO — 必要Source完成，owner比较进行中

- 评分`2+1+2=5`。精确[§2–3](https://arxiv.org/html/2606.23104v1#S3)、§4.1–4.4/Limitations；author已实际读incorrect/correct-only对照、logratio→selected key tokens→geometric mean→batch归一的必要方法和prefix/ablation评价，root独立方法层复用。Student/teacher token概率比仅标分歧，不是真错误标签；反思词频不是因果推理证明。Clipping、阈值筛选与batch归一有各自反侧，平均weight=1也不保证真实gradient norm或平均update相同。
- 所测Qwen3-1.7B/8B及R1-Distill系列、数学与代码；1024/4096训练prefix与完整rollout评价分开，最长prefix也不能保证含终答。短prefix与ReNIO组合仍有单benchmark反退，不能借平均收益签每task改进；额外teacher概率、选token与normalization均计费。硬件/precision/并发/SLO仅在需要引用具体性能数字时再取必要配置，本次不采用跨方法总训练加速headline。
- 实际比较`TRAIN-RLHF` Ch31“后训练分支的本质差异是 State Distribution”，已读Prefix OPD两完整段与后接异tokenizer两完整段及Ch30/32交接。现文解释prefix省预算与未监督尾部，没有negative-SGO信息量与prefix概率比汇成sample-weight的新差额，同ID未命中；不把Ch33负advantage或token重权当同一个正权sample-distillation目标。
- 拟在Prefix OPD完整评价段（“新的预算取舍不取消前述revision/freshness条件。”结束）后、`Teacher/student tokenizer不同时…`段前加一段：

> 同样长度的student前缀也可能提供不同强度的纠正信号，而不只是完整回答是否成功。[受限OPD对照](https://arxiv.org/html/2606.23104v1#S2)中，incorrect-only轨迹比correct-only更有用；一个替代分支从同prefix的student/teacher log-probability差选少量高分歧token，经clipping与几何均值形成sample weight，再按batch均值归一后重权蒸馏目标，不要求先生成终答。这个正权信号不等错误标签：teacher也可能错，batch平均weight为1不保证真实gradient norm或更新保持，反思词频也不证明推理因果。所测数学/代码、短prefix及best-checkpoint结果仍有单任务反退；两模型概率、阈值/归一、全部训练与完整尾部评价均计费。Teacher分歧、权重稳定性或净质量不合时，保留uniform prefix OPD、较长监督与原student，不由负轨迹均值优势批准只学所有错误或忽略终答验证。<!-- source-family:SF-2026-ARXIV-2606-23104 -->

### 2606.22570v1 ACPO — Source完成，现有同ID正文需定点修正

- 评分`2+1+2=5`。作者实际读[§3–5](https://arxiv.org/html/2606.22570v1#S3)、Appendix N；root另读§2/C.1必要反侧。采用仅限token-level clipped-IS下off-policy程度、advantage符号及实际保留更新人口的分责，和按behavior-token概率分bin、用bin内ratio std调clip窗口的经验设计。不采用C.1 Eq23–27未充分成立的精确渐近等号、普遍单调或任意参数域dominance反转。
- §5为Qwen2.5-3B/3B-Instruct/7B，ORZ57K/HiTab/Countdown，2与16updates/rollout；AIME avg@32、其余math avg@8，HiTab/Countdown avg@4，各评价协议不混。仅Qwen族，direction principal-angle为诊断非closed-form理论，不传给sequence-level/unclipped IS；额外rollout/bin统计/clip与回归均费。本次不采用headline速度或硬件外推。
- 现`TRAIN-GRPO` Ch33已有同ID完整正文，但只有笼统freshness/update-count，并写成“单模型/任务与固定1e-6 LR”，与必要原证不匹配；不是trace-only，也不该重复另加Source段。
- 拟替换“从局部结果到可执行的系统边界”下`<!-- body-source:SF-2026-ARXIV-2606-22570 -->`之后那一自然段（相邻前为该标题，后为22716 marker/正文），其余不动：

> 同一rollout多次更新不只增加policy drift，也会通过ratio与advantage符号改变clip后真正参与梯度的token人口；因此相近gradient norm仍可对应不同方向，低概率token的更新优先级不能脱离off-policy程度固定。[受限ACPO对照](https://arxiv.org/html/2606.22570v1#S4)按behavior-token概率分bin，以各bin的ratio dispersion调clip窗口，而不把所有token套同一门槛。Qwen2.5三配置、三任务中2/16次更新的结果只支持该局部选择，方向subspace测量是诊断，理想化渐近推导不作普遍单调定律；token-level clipped-IS也不能直接传给unclipped或sequence-level目标。Rollout、bin统计、额外更新与独立质量回归都计费；分箱/目标或稳定性不合时，保留原clip规则与较fresh rollout，不由更多optimizer steps批准免费收益。

### 2606.22942v1 Post-Training KD — Source完成，拟已有覆盖待独核

- 评分`2+1+2=5`。作者实际读[§3.1–3.5](https://arxiv.org/html/2606.22942v1#S3)、§4.4–4.5/Limitations；root方法层复用。Tulu3 10K～939K子集、Llama3.1-70B teacher与1B/3B/8B students、SFT-init/base-init分开，data饱和下KD优势可缩小但不能推出所有大数据KD无效。换Llama3.3-70B-Instruct同时改teacher identity/训练exposure，并未识别唯一“额外知识”因果；synthetic混合/两阶段涉及额外造数与预算，不能宣称免费。评价BBH/GPQA/IFEval/InFoBench/MMLU-Pro，各协议、safety/长context未测边界保留；不采用任何精确运行速度数字。
- 实际owner `TRAIN-SFT`，Ch29“Distillation不是Teacher越强越好”首完整段已明确：分别改变teacher训练人口与student数据比例，区分目标分布、额外监督与teacher计算，联合计teacher预训/前向和student全训练，预算不合保直接监督。这个长期命题已经实际承载，本篇Tulu3新operating points与更强teacher的局部验证不要求再加一个recipe段，拟**已有覆盖**到该具体段；不是仅同主题就判NC。root需独立确认这一最小采用命题及actual owner。

第二批实际结果：root R6已通过必要Source、22942具体已有覆盖与四处PRE；实际SAVE后root R8读回四完整段、完整两侧及来源注，scoped四Book diffcheck=0，actualPOST通过。23406/22874/23104新增到Ch49/22/31；22570在Ch33原绑定窄纠，不重复计新整合。Spot旧泛trace已改实际采用说明；ReNIO实际首句已改为“除前缀长度外，student轨迹与teacher的分歧也可提供不同强度的纠正信号”，不声称控制全部长度。正文内历史“拟”稿仅保PRE轨迹，以本段及canonical R6/R8为实际结论，四窄位均已释放。当前7处实际写入全部POST通过，不代表全日完成。

## 7. 第三批：PolicyTrim 与端侧 MoE 必要 Source / Books 比较

### 2606.22540v1 PolicyTrim

评分2+2+2=6。实际读精确[§3.1–3.7](https://arxiv.org/html/2606.22540v1#S3)、C.6/C.7/D：第一阶段在同初态group内分配不同acceptance ratio，仅成功trajectory获horizon bonus（Eq2由success indicator逐轨迹门控，不能误写组内任一成功就奖励所有长失败）；第二阶段才奖励少physical steps，按成功样本group均值/std加有floor的bounded penalty。延长已生成chunk的执行prefix和缩短任务所需physical steps是两个不同目标，不是kernel变快。π0.5/GR00T支持两阶段，原OpenVLA-OFT固定H=8仅第二阶段，重预训H=16结果另算，不把新增pretrain消去；AR OpenVLA也只第二阶段。

关键对照为LIBERO四集、ManiSkill、Meta-World，真实Agilex Piper双D435i三桌面任务另经少量real demo SFT；sim hardware正文8 A100/64env，与C.6 posttraining68h×8H100、RLinf78h配置不能混为一套。表1的speedup近似来自(S/h)推理调用比，不签相同倍数完整物理墙钟；真机标准条件另测时间，dynamic只给SR。Stage1 alone延长chunk但物理步数增加；step-only节省动作却SR降，正则只能支持所测稳定性不是安全shield。失败例为短路径碰撞；尾部误差、接触和动态目标仍需controller。未核artifact/复现，不采用headline总倍数或普遍安全。

实际owner MULTIMODAL-EMBODIED-VLA：Ch26“更长 chunk 获得吞吐和动作连贯性…”及2605-22493绑定已有open-loop边界；后接adaptive physical granularity、metareasoning、frozen adaptor及AutoHorizon均是执行/调度或solver分支，未解释训练policy可靠尾部与物理step-count分责。拟在2605-22493 marker后/“物理执行节奏还可…”前最小增一段（待root PRE，不写入）：

> 不只在部署时截取prefix，还可在后训练时分别改变可可靠执行的chunk尾部与完成任务所需的物理步数。[受限两阶段对照](https://arxiv.org/html/2606.22540v1#S3)先在同初态组内试不同执行比例，只给成功轨迹额外horizon奖励，再以成功条件下的step-saving目标及group-anchored penalty抑制偶发短路径。仅延长chunk可能增加纠正动作，只奖少步骤也可能损伤成功率；group正则不是安全证书。固定容量decoder未必可直接延长，重预训更大H与只用第二阶段必须分账；调用数大约由物理步数/执行长度决定，不等相同比例真实墙钟改善。全部posttraining、示教适配、重观测/推理和真实执行均计费；尾部质量、接触或扰动失配时保留短chunk、原policy与独立controller，而不让更少调用批准更长盲执行。<!-- source-family:SF-2026-ARXIV-2606-22540 -->

### 2606.21428v1 Consumer/Edge MoE

评分2+2+2=6。实际读精确[§3–6](https://arxiv.org/html/2606.21428v1#S3)必要方法、吞吐/内存/长度/能耗与限制：单llama.cpp tag，Q4_K_M、-ngl99，同一OLMoE1B-7B与Llama3.2-1B/Qwen2.5-1.5B/Gemma2-2B；M2Pro16GB和JetsonOrinNano8GB15W，12prompt+3长度、三重复、greedy/seed42/maxnew256，最长1500words。对照不是质量匹配或同架构只开关MoE，不能由跨模型时间识别纯MoE因果。OLMoE吞吐比Llama1B慢但比Gemma2B快；表/文字对Qwen1.5B排序存在Jetson冲突（22.9<24.6，而叙述声称两设备都在二者之间），按表限定不传递统一排序。

峰RSS/所有expert驻留与每token实际HBM读流量是不同量；作者“总参数导致每token读所有权重”的归因未由吞吐/存储本身证明，本次不采用。M2 router pernode sync使patched binary14.9x变慢，只能上界而非真成本；Jetson1.26x仍有instrumentation扰动，不签全链profile。Jetson zram使接近8GiB峰运行不等独立原生fit；能源仅SoC rails generation窗口，排除load/shutdown，M2无可信能耗计数。并发/SLO未披露，未测长多轮/生产tail。

拟已有覆盖到MODEL-MOE Ch21“通信为何可能吃掉稀疏收益”完整小节和“推理时为什么仍然不免费”前两段：现文已分别保留expert dispatch、小GEMM、总权重存储/加载与active FLOPs不保证时延/吞吐。本文新设备点支持该有限边界，但未控制质量、架构与真实traffic，故不以新recipe再造唯一普遍瓶颈。无Book改动拟NC待root独核，不按泛标题或trace判断。

## 8. IOI / GRINQH 必要 Source 与逐字 PRE

### 2606.23296v1 IOI

评分2+2+2=6。实际[exact-v1 §3–5.5/6](https://arxiv.org/html/2606.23296v1#S4)必要读取：joint delta先积分；末端pose用前joint初始化IK；URDF/FK给名义link mesh，front/side/top canonical orthographic render→frozen VAE→fusion/align→zero-init gating adapter注入frozen DiT。解析部分只在输入joint/IK解与URDF正确时确定，控制误差/接触不因此确定；三投影不证明任意3D几何无损重建，也不证明任意camera硬对齐或生成物理正确。

WAN2.1 backbone，RoboTwin2.0 50tasks、每task100train/10heldout，100ksteps globalbatch32；OOD40/10分任务，生成PSNR/SSIM/LPIPS/FVD，不等物理结果。五task每50候选，三独立评估者双盲判生成video成功，与sim outcome仍可有+4point误差；5点相关系数非普遍evaluation oracle。Franka sandwich训练后real主要定性，未采用真实闭环成功headline。Table5换condition representation同时换URDF内容和MKAI，不能识别纯架构唯一因果；Table6 canonical tri-view vs GTcamera oracle，FVD41.23>37.15，支持少依赖camera extrinsics的有限tradeoff不是lossless/calibration-free保证。接触appearance缺失与高层action不支持保留；hardware/precision/serving输入输出length/并发/SLO未完整披露，不采用性能数字。未核代码或复现。

现MODEL owner为MULTIMODAL-WORLD-MODELS，Ch25已实际读“command→nominal trajectory→renderer→environment-response”完整段及Kinema4D两完整段（1738–1746），前后交接保留。名义robot几何/真实结果分工已有覆盖，但pixel-aligned pointmap仍以camera标定为输入；本篇具体差额是改用canonical多view条件，把observation-view mapping交给learned injection，不是新物理定律。拟在Kinema4D完整第二段及其2603-16669 binding后加一自然段：

> 几何条件也可不先投到观测相机的像素面：由同一URDF与joint/可求解末端轨迹生成front/side/top规范正交视图，再经训练adapter与当前观察共同进入冻结video generator。[受限多视图对照](https://arxiv.org/html/2606.23296v1#S4)把显式camera外参的要求移成learned view mapping，而非让三投影拥有无损3D或任意camera硬对齐保证；名义轨迹正确也不证明接触结果。GT外参oracle仍可更好，生成评价和少量任务的成功率接近不能认证真实policy evaluator；观测外观、IK/URDF误差与分布外相机仍需分别验收。渲染/codec、adapter训练、全部去噪与独立物理回归均付费，条件或观测映射失配时保留标定pointmap、显式simulator和真实短程反馈，不由“无需外参输入”推出无校准、无漂移或控制安全。<!-- source-family:SF-2026-ARXIV-2606-23296 -->

### 2606.23419v1 GRINQH

评分2+2+2=6。实际[exact-v1 §3–6](https://arxiv.org/html/2606.23419v1#S3)、必要C.1/C.2及E.2：每token的input activation magnitude与离线每layer thresholds比较，决定对应weight input-channel取0/2/.../bmax bits。128×2048 Pile校准各sample percentile再均值，目标P不保证部署实际比例/流量；0bit超过30%常退。单bmax父表示分2bit significance planes、input-major/transposed、uint32打包16个partialweights，按所选bits取plane，uniform截断须midpoint bias；nested格式必须兼容高位重构，不是任意已有量化码可截。

Quality reference PyTorch模拟与真实Triton/vLLM kernel分开：reference在prefill也dynamic，kernel prefill解包bmax dense、Decode才dynamic。Llama3/Qwen3多scale及七任务分别保prompt/chat/evaluator，Figure5 Llama3.1-8B/RTX4090 GSM8K0shot max4096、IFEval max256，ShareGPT平均225input/1000samples2seeds。Table2 random3000:1 prefill throughput约0.80×MARLIN，1:3000decode部分档更快但effective4bit8b档0.98×，不普遍全phase收益。isolated GEMV16384×4096与全模型/服务分开；batch1、bmax DRAM驻留、calibration/sweep/packing/unpack均费，effective bit是读量代理非装载容量。C2 FP roofline不含integer shift/mask，低bits仍有staticoverhead；MatGPTQ某nested需额外bit并损高精度不能自动兼容。不采用headline无损/通用加速，未核artifact/复现。

现INFER-TENSORRT-LLM Ch49“粒度与校准决定谁共享同一份误差预算”内StagQ→2510-02822动态channel→MX transpose完整邻接已实际读。原2510-02822是离线nested channel集合与边界索引，不是当前activation逐channel决定按需取plane；具体差额成立。拟在2510-02822原完整段/marker后、MX共享exponent段前加一自然段：

> 若Decode由weight读取主导，还可让当前token的activation幅度决定对应input-channel要取多少weight位，而非只切换一份全局档位。[受限input-graded分支](https://arxiv.org/html/2606.23419v1#S3)把同一高位父码拆成可独立读取的2bit planes，以离线percentile阈值在线分档；布局、符号/scale与截断midpoint校正共同决定重构，不能把任意codebook直接截位。目标档位比例不是部署实际读量，低effective bits也不降低bmax父权重驻留；prefill可仍解包最高位做dense，Decode才选择性读取。Batch1实测存在prefill变慢及部分档位无净Decode收益，reference全phase动态质量不能替真实kernel路径。校准/搜索、packing、阈值、mask/shift、全部解包与生成回归均计费；outlier/分布、nested格式或净质量费用不合时，保固定高精度与成熟定宽kernel，不由activation大或平均bits低批准无损和服务加速。<!-- source-family:SF-2026-ARXIV-2606-23419 -->

## 9. 2606.23581v1 Kamera：实际必要 Source / Ch45 最小提案

评分2+2+2=6。已实际读[exact-v1 §2–6/8、A/B、C.1/C.6/D](https://arxiv.org/html/2606.23581v1#S3)必要部分。固定K/V读集的softmax-LSE merge是恒等式，不因此证明端到端single-hop任意cache拼接无损；各层B的KV(B|A)与KV(B|empty)可能不同。纯RoPE relocation仅在兼容scheme/位置身份下修正phase；不补hidden/Value的conditioning。本文先付一次[prefix,A,B] conditioned forward，取全层Δ，再以SVD保低rank factors；新antecedent的coefficients并无已核廉价预测器，不能宣称任意新context零forward。Orbit patch只在受测同set重排共享，recall随窗口周转原patch可有害，deepstack survivor需额外removal patch；保留canonical与patch分离不是遗忘安全证明。

GQA Qwen2.5-VL、deepstack Qwen3-VL、MLA Kimi-VL及部分MHA；MM-NIAH reasoning n56、retrieval某MLA仅n29，2-page QA与Video-MME/EgoSchema协议不合并；rank16/64与η gap-recovery/answer-flip指标均不是对真答案认证，部分token-oracle格优于feature，未签所有selector必劣。B中negative predictors、D false-reuse24–47%反侧已读；superset/newdistractors会使stale patch有害，须重形成。C6 live SGLang FA3/bf16报告next-logit KL约1e-3及89–95%agreement，不从“one ULP/≈ceiling”改签全生成精确。H100roofline、最多2048reusedtokens、prefill-only TTFT与~9reuse amortization仅作者工作点；全resident canonical+factors、formingforward/SVD、rotate/GEMM、poolwrites及fullquality均费，未披露concurrency/SLO。本次不采用29xheadline；未核代码或复现。

实际INFER-KV-CACHE Ch45已读222–245的两完整因果repair段、KVCOMM两段及2606-04302物理共享两段；同ID旧命中仅Review note2155，不是正文采用。已有“position≠conditioning”长期边界；新具体差额是修复对象从token子集重算转为**全层KV deficit的feature低rank patch**，以及coefficients按antecedent重新取得/摊销的接口。拟在“这种方法节省的不是任意 Prefill…”完整段后、KVCOMM段前新增：

> 跨chunk修复还可沿feature维度而非token子集进行：先在当前antecedent后完整运行一次目标chunk，减去独立缓存经位置校正后的KV，再保存这个conditioning deficit的低rank因子。[受限多模态分支](https://arxiv.org/html/2606.23581v1#S3)把RoPE phase修正与K/V内容补丁分开；固定读集的softmax合并恒等式不保证原KV已包含跨chunk依赖。低rank可覆盖分散在许多token上的差异，但只对形成补丁时的上下文有效；新antecedent仍需conditioned forward，旧patch在窗口周转或加入distractors后可有害，不能靠相似度免验。Canonical KV、全层factor与forming/SVD成本须同rotate/GEMM、pool写入及完整生成计费，只有重复复用才可能摊销；少量任务的next-logit KL和答案agreement不授全生成精确或服务SLO。条件、位置或净预算不合时，保exact prefix、已验局部重算或full-context Prefill，不让“position-free”绕过conditioning身份。<!-- source-family:SF-2026-ARXIV-2606-23581 -->

## 10. Keyless / ScalingAttention：实际必要 Source 与窄 PRE

### 2606.21848v1 Keyless Attention

2+2+2=6。已实际读[exact-v1 §2.1–2.6/3/4/5.1–5.6/Limitations](https://arxiv.org/html/2606.21848v1#S2)、B的architecture/position说明。提出softmax(QVᵀ)V，QVV(3)把两个线性Q矩阵训练后合并，V同时用于routing与读值。单head方形满秩WV可解等价；多head还需col(Ωᵀ)⊆col(WV)，不是只full-column-rank就保证任意预训QKV可无损转换。Theorem按无position logits写，RoPE另需绑定实际lookup/aggregate对象；B只列partial/fullRoPE配置，未闭所有value-only cache位置信号实现，本次不采用通用RoPE可drop-in或全架构exact50%。routing/value共享产生直接梯度路径，但标准QK梯度仍可经loss/output依赖V，“全解耦”与更少overfit的唯一因果均不采用。

所有backbones从头训练于WikiText103的30M-token子集，不是复用成熟预训权重；GPT2 280/557M三seeds，Pythia410M/Qwen2 1.5B/Llama3.2 1B为architecture，不混称大规模语言训练。单A10080GB，GQA benchmark B1 context512/2048/8192、生成256、3seeds，仅decode与显式cache footprint，未测服务SLO/大batch，precision未完整披露。SciQ退、12层最佳PPL微退，标准deeperfactorization消融不证明implicitregularization唯一。latent-value/MQA扩展主要公式非全经验实现；value-only容量节省按本表示对象结算，未核代码/复现。

MODEL-SELF-ATTENTION Ch14已实际读Q/K/V shape、独立routing/value解释与后接拆层受控段完整两侧；同ID旧命中仅Reviewnote，不是正文。新增架构替代是可训练地耦合寻址和内容，而非绝对必要性证明。拟在“Q/K/V projection为这两个角色提供不同坐标空间。”后、拆层段前：

> 独立坐标是可用自由度，不是每个受训架构都必须保留三份投影：也可令V同时参加匹配与加权读取，用softmax(QVᵀ)V形成另一条分支；多个纯线性query因子训练后可先合并。[受限keyless对照](https://arxiv.org/html/2606.21848v1#S2)改变了routing与内容的耦合，并不使任意已有QKV checkpoint自动等价。无位置变换的单head方形满秩V可吸收原QK；多head还要求原score矩阵的子空间可由V承载，RoPE等位置对象另验。小语料从头训练的质量与value-only cache结果不证明大规模预训、所有任务或完整服务无损；较少过拟合也不识别共享梯度的唯一因果。重训/选参、query合成、位置处理与全部生成回归均付费，表达子空间、位置或质量预算不合时，保留标准独立Q/K/V与原cache，不由删一组投影批准普遍冗余或净加速。<!-- source-family:SF-2026-ARXIV-2606-21848 -->

### 2606.23019v1 ScalingAttention

2+2+2=6。实际[exact-v1 §3–6](https://arxiv.org/html/2606.23019v1#S4)及C短序列overhead：WEST不是直接静态分析weights，而是冻结模型下27calibration prompts的attention先聚合128²blocks，再把各prompt不同p下union汇成threshold map。不能由样本内union趋稳推导全prompt通用的weight-determined/hard支持。FAST按layer/timestep离线Hellinger fidelity profile与目标globaldensity搜索，部署mask固定，不是逐request在线动态adaption。Hellinger只是attention分布proxy不是生成质量证书，16sampledrows的经验相关非uniformerrorbound。分辨率interpolation/ceil只对所测轴/layout不能签任意3D拓扑保守覆盖。

CRM按uint32保存32blocks bitmask，bit-scan/clear遍历active128²tiles；kernel局部对照与整video separate。Wan2.1T2V1.3B480P、I2V14B720P与HunyuanVideo480P，GPU只写high-end large-memory/1545MHz，具体型号NotDisclosed；frames/token化/qualityPSNR/SSIM/LPIPS/VBench各protocol不合并。部分正文HTML有截断文字，采用完整表述与可读表边界，不补造数字。<40%density粗块损质量，union冗余；WEST单prompt采样2228s/17GB、FAST340s/96GB，加map构造759s/8.6GB、search330s和mask118s/8.2GB均不是免费；这些offlineHunyuan720P profiling与main480P不拼为同套。Dense0%sparse kernel仍最高9%overhead，静态uniformbaseline有30%densewarmup而FAST0，不能据此识别纯budgetschedule唯一因果。不采用无损、所有prompt任意scale或精确speedup，未核代码/复现。

实际owner INFER-TENSORRT-LLM Ch49细粒度attention/gather段（2509-16518）只解释在线选择/跨步复用与硬件tile，对离线union支持＋layer/timestep冻结预算尚无具体论点。拟在其完整段及binding后、下一稀疏格式段前新增：

> 稀疏选择也可提前冻结为可复用计划，而不在每次生成重新寻找支持：先在冻结模型的多prompt Attention上汇成block threshold map，再离线按layer/去噪时钟的fidelity profile选择各自预算。[受限video-DiT分支](https://arxiv.org/html/2606.23019v1#S4)用bitmask遍历已保留tiles，部署读取的是离线计划，不是当前prompt的动态oracle；样本union趋稳也不证明weights唯一决定所有输入支持。分布距离只能指导选参，真实视频质量、分辨率/布局迁移与完整执行仍须独验。较粗tile限制极稀疏质量，union又保留冗余；采样、巨大attention中间量、mask构建/搜索及在线metadata全部计费，密集情况下也有kernel开销。校准人口、生成时钟、layout或净质量费用失配时，重校准/刷新、保守稀疏或回dense，不由“once per model”批准任意prompt无损和服务SLO。<!-- source-family:SF-2026-ARXIV-2606-23019 -->

## 11. 本轮实际结果同步与定点准入修正

root R10/R12通过22540必要Source/PRE与真实POST，Ch26已释放；21428具体Ch21已有覆盖通过。R11/R14通过23296/23419/23581必要Source/PRE、实际保存后的完整正文/两侧/来源注POST，三位释放。R13/R15通过21848/23019必要Source/PRE/真实POST；21848实际正文只窄修“Value投影方形满秩”而非activation V，Ch14/49释放。累计13处实际写入（12新整合+22570原采用纠偏）、2项具体已有覆盖；另13项R7低分关闭。不是DAY。

23668原S5准入定点修正为候选前N，root R10批准：作者实际读exact-v1 §2/4/6/7.1/AppA决定性定理。Thm1预设finite uniform task packing、shared-context分离δ及接口互信息B后直接Fano约束αδ[1−(B+log2)/logK]+，没有从LLM或具体prompt接口推导新的B；Thm2定义admissible输出集合距离infKL再取期望，正界由ε/β分离预设；Thm3明确还原标准PACBayes，Thm4为change-of-measure。这里不是因理论/stylized或没有实验关闭，而是初筛把成熟channel-capacity/可行集合原理的prompt解释误计成了新的项目机制/界，当前未见能改变本项目具体选择的新LLM界或反证；不评分、不作Books证据。原题摘与定点恢复保留，不因深审成本缩池，其余准入不受影响。

## 12. Query experts / speech latent：必要Source完成与owner比较

### 2606.20945v1 Grouped Query Experts

2+1+2=5。作者实际读[exact-v1 §3–5](https://arxiv.org/html/2606.20945v1#S3)，root独立必要层已读可复用。每GQA group保持dense KV，从queryexpert pool softmax后TopK，选中head作为未缩放concat slots；额外renormalized weighted-sum slot给router task-gradient，always-on sharedhead另占一次attention。主设定8/16 routed heads+1shared=9/16 activeattention，10 outputslots（8hard+1sum+1shared）而非原16；较小W_O不parameter-match，不能称整网halfcompute或KV再减半。renorm与sharedhead同时改，消融未独立识别二者各自因果。

250Mscale，30B FineWebEdu、2048seq、globalbatch1.05Mtokens、BF16，WSD/FusedAdamW/ZClip，三下游HellaSwag/ARC-E/PIQA（非AIforScience，通用语言能力）；平均nearbaseline不是每task提升，multiple seeds未充分验证。seq2K–1024K的速度为prefill图，不替同长度质量或Decode/SLO，具体硬件/输出length/并发NotDisclosed。本次不采headline1.8倍或全链减半，未核artifact/复现。

MODEL-MULTI-HEAD-ATTENTION Ch15已实际读GQA/MQA架构约束、SAGA与SQA静态减query两完整段；同ID无精确命中。新增差额是固定KV groups内的**输入条件queryexpert选择**，不是共享KV本身。拟在SQA完整段及2510-01817 marker后、“一个GQA分组例子”前单段：

> Query数量也可随token在固定GQA group内选择，而不只静态缩窄全部Q投影；各group的KV仍dense保存。[受限query-expert分支](https://arxiv.org/html/2606.20945v1#S3)将选中heads不缩放地拼接，另加renormalized weighted-sum槽给router可微task信号，并保always-on sharedhead；hard TopK本身不提供这条梯度。主设置实际为9/16次query-attention与10个outputslots，不是整网计算减半，W_O也比dense更窄；sharedhead和sum槽联合消融不能拆成独立因果。小scale/固定token预算的质量接近与长序列prefill收益不代同长度质量、Decode或生产SLO。Router/aux训练、dispatch、全部投影/KV与生成回归均计费；路由、容量或净预算不合时，保原all-active GQA、静态较少Q或dense路径，不以跳过queryheads批准历史cache也同步缩小。<!-- source-family:SF-2026-ARXIV-2606-20945 -->

### 2606.22473v1 Speech LM latent text

2+1+2=5。实际[exact-v1 §3–4.1/4.3–4.5/6/Limitations](https://arxiv.org/html/2606.22473v1#S3)方法/关键评价，root独立层已读。Logit lens用finalunembedding读中间层，speech-token span经Whisper对齐后取span最大、跨层累计/topk命中，不是固定一次读取能力，也不证明必经textmediator。§4.3明确transcription/next-word ordering并不一致；单词/nextword/answer三target和模态probabilitymass分别验，max及textvocabsize会影响读出人口，top200控制仅有限排该混杂。

SIMS Llama3.2-3B/Qwen2.5族不同init/mix，controlled Llama variants20ksteps seq2048 batch32；合成Kokoro82M语音与Whisperlarge-v3对齐、282手工commonsense/counterfactual likelihoodpair，不是真实自由生成/声学能力。Pretrained+interleaved较强但5/6 interleave退，未证明更多配对总有用；跨modelknowledge相关最多ρ.70，模型/预算仍异且无causal干预，不认证完整解释或“先转录才能推理”。Hardware/precision与服务协议不采用数字，未核代码或复现。

MULTIMODAL-REPRESENTATION Ch23已实际读派生模态与text→TTS完整段及前后gaze/数值canvas，现文区分新观察与易读表示，但没有speech-only输入中可线性读出text/序列未必因果这一具体解释边界。同ID无命中。拟在2602-21646 TTS完整段后、数值canvas段前一段：

> 没有显式转写输出，也不表示speech模型的中间计算始终停留在声学token空间。[受限interleaved-LM诊断](https://arxiv.org/html/2606.22473v1#S3)把中间状态投到最终词表，在对齐speech span与多层中可读出当前词、部分nextword或答案；这是指定读出和最大化汇总下的decodability，不证明必经“先转写、再推理”的因果链或保留了原声细节。Text预训与interleaving的联合条件比单纯增加配对更重要，高interleave比例也可反退；与fact likelihood的相关只解释部分差异。语音合成/对齐、各训练变体、全层诊断与真实声学/任务回归均付费，读出或数据支持失配时保原声、显式转录与独立声学验收，不由latent text可见批准声学无损、知识正确或部署时替换输入。<!-- source-family:SF-2026-ARXIV-2606-22473 -->

## 13. 三条日期线索的有界恢复（不作当窗候选/Books正证）

这三项不因贡献弱而排除，也不以普通未读审阅改H；失败只在**首公开日期无法限定Jun23BJT**。共同常规/holiday＋exact DOI方法已在前三项、R7十三项及后续组成功使用；本表保留失败域，不截断跨日区间，也不猜历史daily URL或用ID顺序补日证。

| 身份 | 实际原始恢复与结果 | 仍不能采用的原因 / 精确重开 |
| --- | --- | --- |
| [2606.20698v1 SafeDojo](https://arxiv.org/abs/2606.20698v1) | v1 Jun15 08:58:37Z早于holiday特例；findable/arxiv.content exactDOI registered Jun23（完整字段在SUP_DATACITE）。实际export OAI GetRecord、arXivRaw成功：v1 date仍Mon,15Jun08:58:37GMT，header datestamp=2026-10-22是最新元数据修改，不是June公告；不能拿Oct21v2作v1日证。[作者项目页](https://easonai-5589.github.io/projects/safedojo/)核心可读但无June日发布字段，作者news仅Sep accepted；题名/项目/GitHub有界搜索未定位另一个带日期的原始发布。 | 规则最早界Jun16BJT至registered Jun23BJT跨日；需要这一个ID的官方June日公告/可核实际首公开正文日期或同时代作者原始公告，只重开本ID，不恢复全批。 |
| [2606.20754v1 Perturbation-Based Uncertainty](https://arxiv.org/abs/2606.20754v1) | v1 Jun18 05:41:45Z早于holiday Jun18 18Z；精确DOI registered Jun23只上界。实际同OAI GetRecord成功：v1 date仍Thu,18Jun05:41:45GMT，header datestamp=2026-09-15；后v2/v3改weight-perturbation/新题名，不借September原件证明v1June日。v1HTML外链无可用带日期project公告，题名/作者/GitHub.io有界补检未恢复同时代发布。 | 常规最早Jun19BJT至registered Jun23BJT跨日；需该ID的官方日公告/作者实际first-release说明，不能用后来epistemic新版本题名或方法替代。 |
| [2606.23740v1 Weight-Space Geometry](https://arxiv.org/abs/2606.23740v1) | v1Jun21 15:34:21Z；holiday最早Jun23BJT，registered=2026-06-24T01:57:56.000Z，跨Jun23/24。[作者HF commit API](https://huggingface.co/api/spaces/AlexWortega/same-data-different-losses/commits/main)成功，378a07476d854d5f9b4d5e957adca449ffb9a014为Jun21T16:52:09Z；其[当时README](https://huggingface.co/spaces/AlexWortega/same-data-different-losses/blob/378a07476d854d5f9b4d5e957adca449ffb9a014/README.md)及index正文已实际读取，六loss/Qwen3-4B/LoRA/几何与LRconfound同家族，非空placeholder。然而commit时间不独证当时已public，只保更早原件信号。[OpenReview同家族forum](https://openreview.net/forum?id=mzgEXubB5M)web返回browserverification；api2及api /notes?id均HTTP403，必要public/pdate未取得；搜索PDF可定位身份但未用其crawl日期替publication。 | 不能安全把该arXiv事件或更早作者稿归Jun23，也不能擅判Jun22全球首公开。需要该精确arXiv实际公告日，并处理HF/Workshop原始公开时间；若先证已Jun22或更早公开，分流实际归属日，不追加本窗。 |

实际OAI入口形式：export.arxiv.org/oai2?verb=GetRecord&identifier=oai:arXiv.org:2606.20698&metadataPrefix=arXivRaw（20754同形，均实际成功）；它未提供所需announcement字段，不是接口受阻。Monthly只导航，advanced announced只有年月；当前无已验证的历史特定日官方入口，不猜路径。普通Source/Books尚待执行不受本三项影响。拟将三项作为本窗日期外部保留隔离，待root独立核实际尝试范围；未据此签Coverage零或日级完成，也不以一条403代表全部来源已尽。

## 14. R17 唯一必要 Source 的实际采用与最小 Books 比较

23525/22600/22830直接消费同日canonical R17的首次必要Source（精确v1＋关键评价/反侧），不重新Methods；身份/日证仍来自本日原始题摘/DOI与holiday组合。以下评分均2+1+2=5，未核代码/复现。

### 2606.23525v1 SelfCompact

采用仅限**何时压缩**的条件性分支：周期probe让同模型按rubric判断当前子推导/search unit是否闭合，再由真实summary tool替换可见history；给出工具不保证恰当调用，rubric判词本身不执行压缩；不冒称有rubric-only实测arm。原问题+summary不保未来任意依赖，appendprobe只保旧prefix cache复用而非免费，summary替换仍需prefill。数学no-compaction16K与长预算压缩、fixed44K/self48K等不等严格逐样本预算；token成本proxy不代provider墙钟。必要模型/任务与成本限制直接保R17，不采用无损或“near-free judge”。

实读Ch75 AdaCoM逐observation编辑与nativeoperator完整两侧（119–130）；Ch77同ID仅泛trace2344，不能作已采用正文。Owner应为AGENT-CONTEXT的本任务view assembly/compaction时点，非持久Memory写入；Ch77泛trace需改为实际Ch75交接而不留假owner。拟在AdaCoM完整段/2605-30785 binding后、nativeoperator段前：

> 压缩时点也可与摘要执行分开控制，而不只在token阈值到达时立即替换历史：周期性让模型按rubric提出当前子推导或搜索单元是否闭合，再由summary工具形成下一次可见view。[受限SelfCompact对照](https://arxiv.org/html/2606.23525v1#S3)中，给出工具不保证恰当调用，判词本身也不执行压缩；这支持时点控制与真实转换分责，不使closed-unit自评成为未来信息充分性证明。保留原问题与摘要仍可漏掉后续需要的中间证据，probe追加与summary替换的cache成本也不同。Probe/摘要tokens、全部重prefill和原任务回归均计费，非严格等token预算的质量比较不授唯一时点因果或墙钟净省；单元未闭、摘要失真或预算不合时，保较完整history、固定保守compaction与原文回读，不让自判可压缩取得原证删除权。<!-- source-family:SF-2026-ARXIV-2606-23525 -->

### 2606.22600v1 On the Position Bias of On-Policy Distillation

标准必要Source完成，实际Ch31原同ID正文（body-source22600后单段）只有笼统prefix proxy，还混入下一篇23740的“DPO小10×LR/少40×rows”条件，属实际归因错误，必须回原绑定窄纠，不重复新增整合。R17支持前后position的population mismatch与最终unsigned/norm/blend的实用proxy，不能把它称原densityratio的无偏校正或gradientnorm保持；全trajectory差=0时分支未披露，主文大teacher与E“4B-only”冲突保留，不拼统一规模结论或搬headline样本效率为墙钟。

已实读原段完整前侧process/outcome排序及后侧selective-token×LR两完整段，拟只替换该22600绑定单自然段：

> On-policy蒸馏中，teacher虽读取相同student前缀，监督信号的状态分布仍会随位置偏离，不能把同一权重视为所有token都同样有信息。[受限position-bias对照](https://arxiv.org/html/2606.22600v1#S4)从densityratio动机走向前缀log-prob差的归一衰减，再与原OPD底座blend；最终unsigned实用权重是proxy，不是原目标的无偏importance校正，也不保证gradient norm或实际更新预算固定。全轨迹差为零须另有已验分支，主文与附录模型规模口径不合时不拼通用scaling结论。Teacher概率、rollout、权重统计和完整尾部/任务回归均计费，prefix差、teacher质量或净预算失配时，保uniform OPD、较短已验监督与原student，不由早位token均值优势批准后位监督必可省略。

### 2606.22830v1 Finding the Evidence / DEAR

题摘准入及5分保留，**中心训练objective/收益归因争议，Books暂缓**。直接复用R17实际HTML/PDF第4页同式核验：Eq2在min内部已乘A后外面再乘sg(A)，未clip局部loss为−A²ρ，固定负A也鼓励增概率，与文字/AppendixE应抑制的叙述相反；不能私删外A修成想要的算法。AppendixE忽略未来累积的局部半梯度亦不作完整sequenceKL精确梯度。Selector式5–8可读，不以cosine gate或signal代理批准causal evidence；部分任务反退保留。

作者另实际在精确v1正文范围查外链/代码发布说明，没有取得一个可绑定此v1实验的官方loss artifact定位；这不声称互联网绝无代码，也不因该次检索无命中否定论文。未审代码不自动H，真正保留原因是已经确认的印刷目标矛盾。本轮不采用带冲突训练合同的收益、不写Books；需作者勘误或可绑定精确版本/配置的实际loss实现及对应实验，定点重开Eq2与该因果链，不重审其他候选。此为中心主张争议的外部保留提案，待root确认最终隔离。

## 15. 后续理论/权重机制的必要 Source 与具体采用提案

### 2606.20936v1 Comparing Transformers and Hybrid Models at the Token Level

2+1+2=5，标准Source完成。作者实际读§3 pairedtoken方法、§4.1–4.3、§5局部解释、E/F限制；root另R21唯一独核必要层可复用。Olmo3 7B/OlmoHybrid7B同recipe-family、tokenizer/数据近匹配、同8192packed prefix逐token NLL差，不是logodds。多tag重叠同token可被重复归属，不把tagmeans当独立人口；频率/难度/subword/位置/localreuse等regression只减少混杂。英文prose与Python/HTML/LaTeX，synthetic pronoun/entity与closure反向，描述state-readout和visiblecopy的条件性分工，不定位特定层/头或因果神经状态。部分效应是相对globalmean，不把负adjusted effect叫绝对更差；词类/括号是proxy。计算约100GPUh/8H100node forward，另1Bfiltered20GPUh，不采用serving speed。

实际读Ch22 Hybrid首两完整段（压缩背景vs显式回读、质量/状态双成本）与Olmo Hybrid训练预算两完整段（约7B/6T、形状recipe变与部分heldout退），本次采用长期命题“按state-query/显式copy分别验、不由平均NLL选通用替代”已承载。**已有覆盖：MODEL-LONG-CONTEXT Ch22该四段**，不声称旧正文已有每种tag统计；新operatingpoint/诊断留日报，不堆新recipe段。root R21 Source及后续具体NC已认可。

### 2606.22406v1 Asymptotic Signal Subspace Recovery in Softmax Attention Models

2+1+2=5。实际读exact-v1 §3/§4.2/§5 Thm1与Cor1/Remark1/§6必要。输入token为v_i θ_d ξ_d+独立标准Gaussian noise，R informative与N nuisance；query在单位球面，softmax池化自身X并最大化新独立样本的expected pooled norm²，不是训练真实Transformer NTP。SGA步η=γ/d²且Robbins–Monro、boundedβ/θ，作者Thm1的R,N→∞联合regime给±ξ子空间a.s.极限，非有限样本/统一训练时间保证。§6只是合成R500、N500→10000和θ.25→4、T5000/30trials的alignment，不是大语言模型/滤除所有noise实验；具体d、wallclock/hardware等未完整披露，不搬数字。

关键采用边界为Remark1：query几何对齐不等softmax总mass集中；boundedβθ时完全partition filtering另需R/N→∞，不能借N增长仍高alignment签已经丢掉全部nuisance。Cor1印刷Eq47/48的I/N符号与前文informative定义反置，本次不照抄该索引式或私修完整定理。实际读Ch14现“capacity不等可学习”2603-15923完整段及其前后；新差额只取query学习目标-v-最终读取mass的分责，不扩成通用SGD收敛。

拟在该2603-15923完整段/marker后、跨语言ATD段前：

> 学会一个方向与把全部读取质量放到相关token上，也需要分开验收。一条[受限signal/nuisance构造](https://arxiv.org/html/2606.22406v1#S3)在独立Gaussian背景、共享信号方向和球面query下，以池化输出的平方能量训练query；这是fresh-sample随机逼近目标，不是普通语言模型训练已满足的条件。即使方向对齐，有限温度下大量nuisance仍可分到softmax mass；几何收敛的条件与完全partition filtering所需的相对informative密度并不相同，不能以alignment曲线替代实际读取和下游质量。全部样本/更新与独立mass、噪声和任务回归均计费，分布、目标或有限预算不合时，保原QKV训练、显式检索和短context，不由合成渐近方向恢复批准全noise过滤或真实答案可靠。<!-- source-family:SF-2026-ARXIV-2606-22406 -->

### 2606.23607v1 Scaling Linear Mode Connectivity and Merging

2+1+2=5。实际读exact-v1 §2.1/2.3/3.1–3.3、§4.1–4.4/6及A。先以weightmatching固定head/FFN permutations，再对两端连续symmetry共同优化随机λ上的interpolated loss，区别于一端fixed另一端alignment；更多自由度可改变优化landscape，不证明多出函数容量或所有模型零barrier。QK逆转置补偿未纳RoPE时才直接成立，原文明确position限制；Norm affine/center/RMSNorm与实际epsilon、g等数值资格需独验，不将原文理想全family视作已核所有checkpoint exact转换。

ViT ImageNet与Pythia WikiText、0.1path采样、lossbarrier（采样max非全路径上界），Pythia可低但OLMo7B仍高，不推出scale-only决定同basin。初始化absorbed/nonabsorbed与symmetryparameterization也影响结果，dual收益不是“两个独立capability相加”；architectures/dims/tokenizer compatibility限制保留，准备数据、两份checkpoint、matching/gradient/逐λ验证全费。硬件/precision/部署concurrency与SLO不在采用范围，不搬runtime数字；未核代码/复现。

TRAIN-CHECKPOINT Ch35实际读转换artifact pipeline及“LoRA merge…转换完成必须重新验证”完整段，随后是在线加载与delta。已有artifact重验，但没有独立预训权重**先对齐坐标而保持端点函数、再检插值路径**的具体交接。拟在该转换重验完整段后/在线加载段前：

> 独立预训的两份权重即使shape相同，也未必处在适合直接平均的内部坐标系。可先限定并验证不改变各端点函数的重参数化，再用校准loss搜索较低损失的插值路径；[受限dual-matching分支](https://arxiv.org/html/2606.23607v1#S3)让两端同时调整，而非固定一端作唯一target。Head/FFN permutation与连续QK/OV或residual变换各有资格，Norm数值、RoPE及tokenizer/维度兼容不能由抽象对称继承。端点函数保持也不保证中间平均模型相同，离散采样低barrier更非全部任务或连续路径证书，部分大模型仍有高barrier。双checkpoint、匹配/梯度、数据与所有路径/能力回归均计费；坐标、质量或预算不合时，保原checkpoint、普通同base merge或不合并，不由“同basin”命名批准免费能力聚合和发布。<!-- source-family:SF-2026-ARXIV-2606-23607 -->

### 2606.23568v1 SVD-Surgeon

2+1+2=5。实际读exact-v1 §3.2–3.6/§4.1–4.2/5限制：固定U/V方向，只有σ变化；把每sample全weight gradient投为diag(UᵀGV)，外积形成σ空间empiricalFisher。Nearstationarity、layerblock、忽略高阶与Fisher≈Hessian等是近似，不能把empiricalFisher直接称exactHessian。给定C删除集的quadratic模型可解H_SS Δσ_S=H_SC σ_C；实际damping/λ和截断Fisherblock均改变理想最优。单triplet saliency给多项排序不保联合globaloptimal。

SVD-LLM whiteningonly host、OPT1.3/2.7/6.7B与Llama2-7B，WikiText2/C4 PPL、20–80%参数比；不是端到端latency/下游行为。H200单卡、OPT3seeds/Llama相同报告单值。Compressiontime图只计prune与读预存Hbar，排模型/校准装载及构造Fisher；每sample额外forward/backward仍贵，不能用图说training-free就无反传/准备费用。方向不放松、host/任务泛化未证，不搬944→46 headline为接近dense或服务加速；未核代码/复现。

INFER-TENSORRT-LLM Ch49实际读BSI basis-saliency完整段、前原子剪枝及后PGSVD两因子ALS完整段。新增差额是删去triplets后**重调留下的coefficients**，非只换删集或继续训练U/V。拟在BSI2605-01627完整段后、PGSVD段前：

> 删掉哪些basis与留下的系数是否原样保留，是两个选择。固定分解方向后，可把校准gradient投到系数坐标，形成较小的二阶代理；[受限SVD-Surgeon分支](https://arxiv.org/html/2606.23568v1#S3)在给定删除集下联立调整保留系数，补偿被移除项，而不是只按奇异值截断。EmpiricalFisher、layerblock、stationary与quadratic近似不保证真实loss最优，damping/缩放和截断又需独立验；单项saliency排序也非联合全局解。PPL改善不替完整任务/执行质量，compression计时若读取预存曲率，不得漏计其构造所需的前反向。校准、矩阵存储/求解、factor布局与全部生成回归均费；曲率、方向或净预算不合时，保原截断、更高rank、输入重构/ALS或dense，不由闭式系数更新签无损和runtime加速。<!-- source-family:SF-2026-ARXIV-2606-23568 -->

### 2606.23063v1 Attention-Spectrum Regularization

2+1+2=5。实际读exact-v1 §4.1–4.5、§5.1谱sufficiency假设、§6.1–6.3/7。从question功能tokens的text→vision attention归一、FFT power，经radial/angular/anisotropy/peak、headmean/variance成descriptor；固定skillparser赋softskill，存EMA mean/diagcov/angularprototype，以Mahalanobis+angularKL约束当前训练，远离prototype时权重衰减。Power丢phase，不保关注绝对位置、语义或全部旧行为；Gaussian/EMA统计也非全旧分布原样保存。§5 loss-drift界依赖skill-wise spectral sufficiency/Lipschitz/residual条件，不能从谱相似推真实oldloss必小；原旧输入分布上的条件不因只读新task就自动满足。

主LLaVA1.5-7B冻backbone训adapters/heads，Qwen2.5VL7B/InternVL3-8B robustness；VQAv2/VQACL/CLT-VQA/CoIN/UCIT各AP/AF/Last/Avg协议分责。单因子及raw/radial/angular/prototype对照支持局部统计选择，但未给所有真实skill统一充分性；新旧能力各验，不能由未存rawreplay称无memory或0cost。Attention提取/FFT、parser、全部训练/EMA/选参与旧新回归均费；本次不采精确memory/speedheadline，未核代码/复现。

实际TRAIN-SFT Ch29旧模型输入KL、SALAD双参照与2509-06096顺序适配两完整段及FedGTEA相邻已读。现文说明teacher/replay/feature参照，无skill频谱小统计的不同retention状态。拟在2509-06096两完整段/marker后、FedGTEA段前：

> 保留参照也可是一份skill条件统计，而不常驻旧teacher或旧样本：在多模态训练中，将当前question读取visualgrid的Attention转成power spectrum，按skill保存径向/方向等低维prototype，再约束后续同类读取的统计漂移。[受限谱正则分支](https://arxiv.org/html/2606.23063v1#S4)改变了需保存的retention状态，但power没有phase，谱接近不保绝对位置、语义或旧答案；loss漂移界还假设这些谱对旧skill足够解释，不能让该假设自证真实能力保持。Skillparser与EMA可错，远离prototype而减轻约束也可能遗漏旧支持。Attention提取/FFT、prototype与全部适配/新旧任务回归均计费；skill或谱sufficiency、实际旧能力不合时，保原checkpoint、可信replay/teacher或独立adapter，不由replay-free或小统计签无忘与总费用恒定。<!-- source-family:SF-2026-ARXIV-2606-23063 -->









