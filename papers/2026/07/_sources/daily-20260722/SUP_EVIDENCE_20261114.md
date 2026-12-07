# Jul21 补充候选必要证据

题摘准入与日期原件见 `SUP_SCREEN_20261114.md`、`SUP_AB_*`、`SUP_DATES_FIRST_FIXED_20261114.json`。初始日期文件的client空值已由关系字段补正，不能复用为证明。下列是实际读过的精确v1内容，不以取回替代审阅；未实际读的原件仅列普通待办。

## 2607.16673 SpecLA — 6分标准必要完成，Books待独核PRE

采用 https://arxiv.org/html/2607.16673v1 的§2.3/3/4.1–4.3/5.1–5.2/6.1–6.2/7/8.1–8.5/9（原件CORE；只为factor-state采用差额补§2.2，RECURRENCE）。KV suffix可crop，而GDN同一dense state被反复覆盖；草稿若写入durable state会污染后续分布。serial verifier按layer-major/V-tiling留state在片上；树路线将ancestry mask带入Delta-rule UT变换；短窗下factorized parallel setup反而难摊，heavy-light链分解在chain内serial、边界已就绪后跨chain并行。不能把tree mask视为撤销已经覆盖state的方法。

核心采用差额是verification时缓存每候选的层特定因子，acceptance后仅gather已接受路径，按原递归更新恢复state，避免每候选完整snapshot或整model token replay。GDN因子包括k/v/decay alpha/Delta beta；其他层因子不同，不能泛化同一加法式。可以把已接受因子留pending，下一轮加载state tile时先应用，再verify当前草稿；被拒候选的factors释放。此处logical commit与物理state materialization分开，不放宽target acceptance/commit owner。

测量：单H100、public GDN-1.3B、FP32 recurrent state/BF16 projected activation，greedy每prompt至多128新token；mixed480/GSM8K1319/HumanEval164 prompts，每prompt-route一次，matched summed latency/按prompt bootstrap不是重复runCI。tree至多16nodes/topk4、chain8；分别1.42/1.70/1.06倍端到端，对照含同drafter的native FLA-SD及chain；HumanEval低acceptance下几乎不赚，FLA-SD可反慢。state恢复微测FP32差≤9.54e-7、convstate0；fused path局部exact check不等任意采样整trajectory保证。9B仅替换target-only时间的校准projection，未测9B speculation，强制acceptance热图不是正确性端到端结果。本文支持层特定compact-factor实现分支，不支持任意hybrid、并发服务/SLO或production稳定。

Books比较修正（root R4后的精确查重）：本人初查507–521不足以证明factor缺口；已补读Ch48 1028–1034，1032的2611.04055分支已明确块内compact factors/accepted-boundary GDN恢复，故原整套factor PRE撤回，不重复写。真实差额仅pending accepted factors在下一verify入口融合、physical materialization与logical commit分开；修后PRE如下。相邻Ch47末尾/Ch49开头已读。

## 2607.17283 Lossless but Not Free — 6分标准必要完成，拟仅报告

精确v1 §3.1–3.2/4/5/6.1–6.5/7；CORE实际读完。经典p/q接受和正残差公式是借用机制，新增是固定consumer stack的负加速拆解。所有实际数据是Apple M3-class/18GB、macOS26.5、PyTorch2.12.1 MPS、Transformers5.13.0、llama-cpp-python0.3.33 Metal；同Qwen2.5 tokenizer，0.5B draft与1.5/3/7B不同backend/precision。主测K4/T.8/128tokens、28记时prompt（另2warmup）；K扫描8prompt/96tokens；无server并发，无CUDA实测。

MPS target的mixed_3b主测1.57倍，K6小扫描1.61倍，但K2/4/6误差重叠应视平台；另外三种Metal verifier路径K4只有.33/.50/.52倍。draft step可能比小target还慢；Metal小verify batch实际近串行GEMV、较大batch切换kernel，而MPS能摊并行，故acceptance不能单独预测收益。TTFT均变慢，峰RSS是process highwater上界，不是独立配置显存。

分布测试约9200tokens的binned chi-square未检出差异不证明整sequence等价；greedy精确5prompt只在FP32 CPU做，quantized Metal批量布局改变logits可翻argmax。analytic fixed-p定理不替实际batch-invariant decoder保证；8B/CUDA脚本未跑不可当证据。Books仅报告：这是旧“draft+verify须小于被替target steps、实际shape/backend回归”框架下的局部设备测量，不把特定Metal版本阈值或K6写成长期最优；Ch48约300–329及155–159已读作比较，不声称本论文精确数字已有覆盖。

## 2607.17299 WAR — 6分标准必要完成，拟仅报告

精确v1 Background/Workload-Aware/Overview/Cache-Aware/SuffixDecoding/Implementation/Evaluation各必要段已读（CORE indices5–17/23）。同步on-policy barrier保原算法；低载suffix-tree model-free草稿省drafterGPU争用，高载可关speculation并用cache/progress/inflight/等待TTL调度，suffix每RLstep全worker广播、异步HTTP更新并非零通信费。调度waiting优先避免sandbox TTL终止，turn估计偏短，cache/inflight另各计；不是仅缓存率最大化。AIMD阈值/启停界是实验选的具体配置，不通用控制稳定性证明。

Qwen3-32B+YaRN96K、2节点16H100/IB；train TP4PP2CP2、rolloutTP4不变，SWE500prompts、batch4/8/16/32/64、每prompt8rollouts、每试验5steps；veRL0.8.0/SGLang.5.5/Megatron.13.1，precision未披露，真实完整训练质量/SLO不适用本实验。T1只选prefill/decode/assistantturn与baseline差≤5%的run，控制工作量但引入选择条件、不是所有run无漂移；无样本数的全训练收敛证明。

§Evaluation四开关对照显示低载spec_only收益强、高载sched_only更强，组合报告约1.4/1.6倍；acceptancelength高载约6反而不保证净吞吐，因为验证费吃饱和GPU。禁waiting的ablation在batch64减少44.5%prefill、41.3%decode及38.9%turn，所谓时间下降46.9%是trajectory提前终止，不是真加速。新增证据支持固定SWE负载的互补优化和完整轨迹成本验收，不证明一般任务/并发或fullRL净费。Books拟仅报告：这是现有同步rollout/状态生命周期/资源代价的具体组合，原算法未改变、未测完整训练质量，不把batch16阈值或该线性score提升为长期通用policy。

## SpecLA 修后完整PRE（未写，取代原重复factor稿）

精确命题：已accepted的factor可以暂缓物理应用，在下一verify入口与state tile读取融合；physical tensor与logical commit frontier应分开，不重讲已有的compact factor恢复。

唯一owner `INFER-SPECULATIVE-DECODING`，`books/part-05-inference-system/48-speculative-decoding.md`，精确插位为1032现有`提交仍须覆盖循环state、conv与KV...局部质量非劣不能冒充逐token或bit-exact。`整段之后、1034`依draft内容或router读数选择长度时`之前；不改原段任何字或2611.04055注释。

前文原段完整：

> 提交仍须覆盖循环state、conv与KV：可保留块内紧凑因子，在接受边界重构各GDN层，而不为每个候选存完整state；被消费的旧anchor与已接受draft组成commit前缀，新发出的target token留作下轮anchor。因子、原state与workspace仍驻留，跨层并行只发生在state重构，不是整个targetforward。理论等价要求causal prefix不受截掉suffix影响，受capacity限制的MoE或不同浮点运算顺序均需另验；局部质量非劣不能冒充逐token或bit-exact。

完整新增拟稿（3句）：

> 已接受的紧凑因子还可暂存为 pending buffer，等下一轮 verification kernel 加载 state tile 时先按原递归应用，再从推进后的 state 验证新草稿；这避免独立 state-update kernel 的额外 HBM 往返，而不是等下一轮才决定哪些 token 被接受。此时 logical commit frontier 由基态及已接受的 pending 因子共同表示，不能只凭物理 state tensor 判断当前提交位置。[SpecLA 的受限融合](https://arxiv.org/html/2607.16673v1#S5.SS2)支持单 H100、GDN-1.3B 的这条实现分支，不证明任意 hybrid 或随机服务等价；pending 因子驻留、选择和恢复仍计费，数值或净收益未闭时保留立即物化的 commit 或原串行路径。<!-- source-family:SF-2026-ARXIV-2607-16673 -->

后文仍从长度选择与随机draw资格继续，不改原source。primary：v1 §5.2的3步workflow、§7/8.1/8.4，原件CORE及RECURRENCE；逻辑frontier的表述是对已accepted但未materialized状态的系统解释，不冒充作者形式定理。未核代码运行/复现，待root新PRE审议。

R7修PRE通过后已按精确窄位实际写入Ch48并本人顺读1028–1038；原1032及2611.04055注保留、`#S5.SS2`实际HTML锚存在、限定diffcheck无输出。全章810已有一般KV pending/commit-v-materialization框架，故本次只声称recurrent accepted-factor与下一verify入口融合的新实现差额，第二句接回已有frontier语义，不认领新增一般理论。待root实际POST，不先称写后验收。

root R8已实际POST通过，R10已实际核Report对应三段。无未释放写位；本日仍进行中，不借局部通过代DAY。

## 2607.17558 FA-SD — 6分标准必要完成，拟仅报告

实际读exact-v1 §3.1–3.4/4.1–4.7/5，以及仅为共同预算与结果口径补B/C.1/C.3/C.4（CORE/CONDITIONS）。学生Qwen2.5-3B-Base，Wiki2018/E5 top3，NQ+HotpotQA训练、7个QA任务EM；assistant生成token才算KL，retrieved observation不反传。每题5rollouts选另一条成功轨迹作selfteacher额外context，stopgrad目标/反KL；题无成功则有效监督稀疏，这不等无外部答案验收。学生不见teacher额外反馈，强teacher行为不代表这种条件分布能被barestudent吸收。

clipped/unclipped与FA-SD+GRPO都退，passrate/有效样本/问题无关模板构成decodingcollapse诊断。fixedreference与EMA(alpha.95)缓解movingtarget，EMA七任务meanEM .206高于base .114但Bamboogle .081低于.089；不高于GRPO .348，且teacherOPD afterGRPO从.348降.287。外teacher加反馈FA-MOPD也退。因果只支持“最简单teacher弱解释不够/稳定化有用”，不声称prompt与modelinconsistency被唯一因果确认或EMA全解。

共同配置prompt4096/response500/obs500/max4turn、batch512/minibatch256/micro64、vLLM/T1、AdamW1e-6；selfteacher200步、external1000步，不能当等总训练预算；hardware/precision/实际墙钟和重复run统计未披露，不估算训练加速。额外teacher副本、rollout/反馈筛选/双条件logits都付费。Books仅报告：Ch29 177–179已实际读teacher额外可见性、无hint独立验收及全费用框架，相邻Ch28/30开篇已读；本次是固定检索agent上的负结果与成熟EMA应用，不升级成通用selfdistill定理或新增EMA章节，也不假称该论文数字已在书中。

## 2607.17419 KATA — 6分标准必要完成，拟仅报告

实际读v1 §2.1 assumptions/2.2 outputgate、§3 Welch/PSDpacking/idealpSNR、§4映射成本/scan/微测、§5 MQAR/overwrite/340M/needle/cloze/compute与§7limits（CORE）；未遍证明附件，采用仅这些明确条件的结论。单位方向+selfdual nonnegative/isometric/homogeneous cone下读出分母给convexoutputgate；它不擦除旧写，不能替contentdelta/recurrentdecay。rank-one PSD squaring降低干扰，learnedprojection仍p但feature占p(p+1)/2、state约nψ(dv+1)，无新参数不等无扩state。固定ε且超过Welchfloor后packing下界可随p指数增，但isotropic/orthogonalvalue的idealreadout阈值只是Theta(p²)，不是exponential可靠tokenrecall，更非可学性证明。

H100/bf16 B8H16d64微测：quadratic KATA仍O(T²)，linearpersistentstate实现131K可报11倍FA2 forward，不等端到端服务。340M/24layer/dmodel1024/16heads、SlimPajama15B/T2048/TinyLlama tokenizer，混合层替换同其余条件；四H100训练的全模型tokens/s/GPU中softmax188、KATA190，但DeltaKATA77，不能把attention局部倍率直接外推。MQAR三learningrate取最佳、训练T256评16倍OOD；M1固定state266240 vssoftmax KV1048576 entries时.985，参数与state不等预算。overwrite需delta/gate：additive重复写叠加，GatedDeltaM2 overwrite均.960同时MQAR均.423；纯outputgate不忘旧值。

340M语言质量仍有反退：KATA-M1 PPL43.5/29.1 vssoftmax38.6/27.6，M2更差51.8/30；硬UUIDneedle在训练窗内强于GDN但softmax仍更高，长度OOD反而GDN gate更可靠。M2半state却比M1 hardneedle强，显示geometry≠learnability；cloze substringmatching被verbosity混杂，SQuAD11vs202tokens不能当纯检索优势。采用边界只为所测正交/几何和toy/340M配置，不认证大模型替代或无限记忆。

Books拟仅报告：本人已读Ch22 911–947的rank寻址与高阶feature→state/数值费用、相邻Ch21/23开篇；新增是条件cone几何与有限KATA实例，而非改变现有“state/计算/精确addressing三角取舍”的长期采用结论。εpacking、pSNR、learnability不同口径留本报告，不将细分几何上界写成普适语言记忆容量；也不把已有topic当该paper具体NC。
