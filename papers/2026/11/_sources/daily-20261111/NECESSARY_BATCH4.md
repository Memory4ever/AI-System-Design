# 第四批必要证据（支持与停止边界）

原始主文NECESSARY_BATCH4_RAW.json取精确v1 article至bibliography，MathML保alttext；下载不等已审。作者以下实际读完核心/关键对照/直接限制，不默认全部附录/代码；root另own12825/12799/12678及12856/12835/12820，不重复。

## 2611.12869v1 PRH Closer Look — 标准必要完成

2+1+2=5。实际完整主文§2–4/Limitations，21generative LM/2textembedding/3visual与CLIP/SigLIP/Qwen3-VLEmbedding对照，单A100 80GB可执行不等我们复现。mutualkNN固定N1024/k10、CLS/meanpool/L2norm，score依gallery/邻域比例、layermax/PCA/metric与dataset。§3.2五次独立imagepair抽样给mean/SD，WIT原1024只有一次；Fig5另三runs，不能合并成五trainingseeds。

DOCCI同image的Qwen3-8B摘要10/25/50/75%控制verbosity，10%仍保MMLU关联，不证明cleanliness因果被单独隔离；WIT/CC3M vsDOCCI也有图/标注来源改变。最大layerpair后r/p是该已选protocol，未作全model/metric多重比较或独立预注册选层，不授universality。MMLU/ARC正相关而GSM8K不显著，故不是通用能力代理。PCA保40%variance/约100dims在当前数据保邻域，不证明唯一共享语义子空间或下游任务保真；低variance也不必无用。CLIP/SigLIP超context分块独立embed后avg，与unimodal各层max/meanpool并非相同任务head；分数超过显式对齐VLM不是其检索/下游质量更好。原始/校准metrics及同模态/随机baseline分别支持测量限定，没证明“同一真实世界表示”或替代multimodaltraining。标准证据已足，不追所有Appendix；Books具体比较待。

## 2611.12729v1 KiteNorm — 标准必要完成

2+1+2=5。实际§2.1–2.3/3/4.1–4.3/6，Eq4–5/11–13、主要tables与全部直接反侧。LayerNorm Jacobian bound需sigma>0、忽略epsilon；是gain/variance的局部上界，完整layer另乘I+F'，不直接给全网络梯度不消失保证。rankcollapse/variance共时经验不是唯一因果；skip/residualscale等价仅正系数且忽略epsilon，regularizer对外侧LayerNorm输入variance作用不同，所以不能因前向等价就称训练含reg目标等价。

实际机制是c=1/(2L) residualscale、mean ReLU(variance-1)加lambda1，双LN的skip/residual可独立调尺度、scalar gain/bias。候选正则与preNorm/原PostNorm共存，不称普遍替代。SlimPajama/FineWeb、最多1.3B、AdamW固定beta1=beta2/GLU/RoPE；48layer各方法LR网格选best后再2seed，三seedbest/worst非全超参独立holdout，scalingsweep多为每点LRgrid选最优并非全点三seed。KEEL改GLU等参、mixnorm部分GPT2初始化有作者实现差异，不是原发布checkpoint公平替换。1.3B在低LR .0002处PreNorm ppl16.044优于Kite17.387；最优LR与高LR稳定反侧需同时保。PIQA小模型近chance，ARC趋势不等全能力；1B combinedrun15Btoken/constantLR与前20token/param比例不是一份预算。正则复用LNvariance的低overhead是实现意图，主文未给完整训练wall/hardware可比费，不从loss优势推实际成本。未核artifact/复现；标准必要足，Books比较待。

## 2611.12884v1 Data Allocation — 深入完成（仅中心公式/表一致性），中心保证争议拟隔离

2+1+2=5不改分。实际主文§3–5/Eq1–3、Table1–2与直接限制，并因具名符号问题只定点读AppendixA Proof of Lemma1（Eq4–9），不扩B–J。第一次“Proof of Lemma”搜索命中TOC，未当证明；改h2实际AppendixA后完整读回。网页PDF工具连接失败不作正文外部受阻，HTML足以核当前争议；已直接核MathML/alttext与原table，不是本地清洗掉符号。

Gaussian model的a1=y、physical group mean μ_a=[a1μ1,...]在§3.1与Lemma后明确；Eq1却写μ_a^T w+a1b，按给定定义分类正确率的meanmargin应另乘label。Eq2对应a1m1+tau a2m2+a1b，tau=b=0/m1=2时四group得[.07865,.07865,.92135,.92135]，AA=.5，而按实际label正确率应各.92135；正文balanced .921亦与打印Eq2不合。此为公式sanity check，不是重现作者实验。AppendixA仍复写同式，先把两labelconditional写成同一r_a mixture并TP/TN拼接，不澄清physical mean与labelalignedmean身份，不能消解。

Table1标Under-sampling AA=.777/WGA=.837，违反定义min≤mean；原HTML两列/行与数值实核，不能静默交换或纠正。当前不采中心解析gradient/“近最优”理论或drop-in配方，不授未证的符号修复。经验部分：ResNet50/BERT全finetune，4数据、343配置；§4.3特意选择3个理论分歧且gap大的起点，fixedbudget add/remove后重训、3seed minmax不等所有起点保证；AAgradient非WGA全局，main自己留二者理论关系开放。对所有attribute的2N-1参数也不是任意2^N-1联合分布，主文N2特例可比，不授N多attribute任意joint。非平衡可达近balanced的局部观察不能单独修复中心推导/表冲突。

Books暂缓已R46通过：仅隔离中心解析选择/配方，保持候选与原5分；可留有限经验描述但不作正面理论或性能保证。重开需作者精确erratum/明确groupmean定义、与统计定义一致的表和同recipe可复核结果，不要求无限全附件/旧新版比较，不先称本窗完成。

## 12729实际owner差额与完整PRE（待root批准，未写Books）

唯一owner MODEL-TRANSFORMER-LAYER，目标books/part-02-model/17-transformer-layer.md。实际读126–234及405–480/前后交接；Ch16 373–405/Ch18开头已读。后段Keel已讲初始化/branch比例与双Norm，原PostNorm/PreNorm段及stop-gradient门/连续深度角速度均保留；真实差额仍是未讲“输出已Norm仍可训练期外侧LayerNorm输入variance长大→超阈值方差正则+分支尺度控制”的目标。不是只因新Norm名字/较好loss就整合。

按root更合适的窄位：现Ch17:452–455之间，完整前肩为“这条演进关系是 Direct Evolution：新分支修复旧 Post-Norm 的梯度路径，同时接受了额外结构约束。Pre-Norm 在成熟实现、宽模型或证据不足的 workload 中仍然成立。”；完整后肩保留“联合形状还有一条需要分开的解释：残差表示维度D、每层MLP隐宽M与层数L……”的整段及其后shape/随机极限分支。仅插两段、SF-2026-ARXIV-2611-12729与末注，不改/删旧正文，不新增section/性能榜。

完整拟正文：

> 初始化与 branch 比例确定后，还要检查训练途中是否再次发生尺度扩张：归一化后的输出受控，也不表示外侧 LayerNorm 的输入方差在全程保持同一水平。对 Post-Norm，反传仍要经过作用于相加后状态 z 的 Norm Jacobian；在方差非零、忽略 epsilon 的理想化分析下，其范数可由 gain 的最大幅值除以 z 的标准差控制，但完整子层还须乘上 identity 与 residual 导数之和 I+J_F。因此可以把训练中晚出现的输入方差扩张作为另一份受控量，而不只依赖初始化：固定 residual 缩放处理早期扩张，再对训练中超过声明阈值的外侧 LayerNorm 输入方差加入损失；保留双 Norm，并以独立可学的标量尺度给两条分支提供不同的调节接口。[受限训练对照](https://arxiv.org/html/2611.12729v1#S3)支持这一替代分支，它改变了训练目标和 block 参数化，不是给既有 checkpoint 热换 Norm。
>
> 局部 Jacobian 上界不是全网络梯度不消失的证明，方差扩张与 token 对齐同时变化也不唯一确定 rank collapse 的成因。正比例缩放在忽略 epsilon 时可能给出相同前向归一结果，却不保持施加在归一化前方差上的正则项；缩放、阈值、权重、Norm 类型和完整训练配置必须一起比较。原有限 decoder-only 对照在较低学习率也有普通 Pre-Norm 更好的工作点，不能把高学习率稳定或最优 validation loss 当成所有尺度、任务与预算下的优势。额外正则反传、双 Norm、调参、监控和独立行为回归均付费，复用方差统计不等真实训练墙钟没有代价；质量、稳定或净预算不合时，保留原 Pre-Norm、较保守学习率/初始化及独立梯度监控，而不由一条局部界批准任意深度和现成模型改造。

末注拟：exactv1 §2–4/6标准后仅已确认外侧LayerNorm输入variance训练目标/局部Jacobian分责差额域深入，2+1+2=5不改分；保sigma>0/epsilon/完整I+F'、正scale前向与regularized目标不等、≤1.3B/低LR反侧/选LR后补seed及全费；未核代码或本地复现。root R46必要通过，PRE/实际SAVE/POST以后到事实为准。

12869拟Only：只采用本protocol的PRH metric/caption/样本选择诊断，不把相关当通用能力或共享语义机制；实际Ch5的度量身份/可读vs使用原理无需因这组新数据另写普遍层序，不能声称已覆盖该完整实验。此处Only处置亦待root核。

## R42/R43/R45后九项实际Books判断（待root独核）

必要层均直接复用本日唯一root已核结果，不重Methods。只两项提出具体NC；其余Only保本地机制/原始反侧，不以“有限实验”一刀切排除贡献，也不把相邻一般原则冒充整份新算法已覆盖。无新正文写位。

| 家族 | 拟Books处置 | 本次采用边界与不改书理由 |
| --- | --- | --- |
| 12825 MaxIM | 仅报告 | 新增是给固定actor/不可重访stream训练summary的局部reward组合：PMIcritic/递归grounding代理仍依赖privilegedtarget和teacher分布，不能把MI/grounding叫真值；过程与终态belief反侧使其不是现成通用memory压缩准则。只保本prototype训练/评价条件，不改变Ch77 derived内容/原文回读的权限合同；不声称原章已含此完整训练算法。 |
| 12799 Agentic-OPD | 仅报告 | checkpoint池coverage与studentvisited位置上的LAD是可报告的恢复recipe，非新通用蒸馏/无遗忘原理；val选best的60收回/45丢失、额外2BG/rho/teacher费不能给跨任务teacher选择或免费checkpoint保证。实际Ch33:139–144已要求新增/遗失能力分账，Ch29的reference/student位置与新旧回归也有条件；不冒这些邻近原则已覆盖HCN/LAD整算法，保局部实现与预算在报告。 |
| 12678 Library of Hands | 仅报告 | 新增是特定action-map/delay family的拟合/缓存实现；sensor仍准、world未变、rank可辨是使用资格。same-sensor/one-memory及高质量sensor快速重拟合、低质污染库/动态world反侧未产生可迁移的“何时缓存而不重拟合”新选型准则。实际Ch25:149–153/Ch26相关schema/标定分责已读，但不把一般consumer/calibration原则叫已覆盖该library；保完整局部结果，不由仿真及旧sensor混杂强造长期库recipe。 |
| 12856 WorkflowArena | 仅报告 | 固定executor换workflow作者提供可干预evaluation接口，但source同时给task知识/worker指令，不能把差额纯归topology或形成通用并行/静动态设计规则。新增benchmark与每配置单run的人口/完整费用条件留报告，不把排名改成workflow机制；既有Ch81 dependency/effect仍有效，不声称已含此全部benchmark。 |
| 12835 ePoG | 仅报告 | 新增是近似monitor/verifier评价博弈训练：negative-scoreclip改变实践目标，有限FNR/FPR不满足uniformepsilon/bestresponse前提，原roleplay6–9%反侧保留。只采用局部训练/评价相互作用，不把理想SPOE或近零数改写为可信runtime阻断/通用抗欺骗机制；Ch72既有监测/外部effect权分责不变，也不冒现书已覆盖这份game。 |
| 12820 AI PeerReview | 仅报告 | 新增是已知植入错误召回/omission盲点的有限测量，不是新的审查执行机制；未知自然errors/precision未鉴定、同100选ensemble且Mar/Jun旧alias，不能修成今日reviewer替代/通用自动审稿准则。保该历史人口和独立FP/事实审查缺口，不将其benchmark数字再扩成科学应用路线。 |
| 12304 EvolvingInfra | 已有覆盖 INFER-DYNAMO | 作者实际读Ch52:85–95/339–343/393–403/后Ch55交接。现正文明确stateedge带branch/producer兼容性及fork/transfer/evict操作，Agent hints不拥有cachecorrectness；内存owner持KV与短生命周期executor分离，ready→停admission/drain→切换/旧映射最后释放，readerrefcount/publish另验。本次采用限compute assignment与KV lifetime/可见性分责；新branchhint协议/双phase engine与NNLS选择器实现和GB300数字留报告，不声称已覆盖整个实现或任意activebranch回收保证。 |
| 12296 RecoGEM | 仅报告 | 新增是特定generativerecommendation runtime/engine分工、SID/beam算子与profile的工程实现；score集合保留不保证tie数值身份，cutover实需drain，硬件/precision/input人口不足支撑可迁移kernel/服务选型。只保该实现/production作者事实，不把154×微kernel、改写TRTbaseline或future分布式状态换成通用LLM plan优势，不伪称现书已含全部beam实现。 |
| 12356 DForkTree | 已有覆盖 INFER-SPECULATIVE-DECODING | 作者实际读Ch48:263–275/344–354。现正文已明确概率行按完整prefix识别、旧状态最多辅助proposal，fork后须在已实现prefix下继续条件化/重新验证，selector不拥有accept/commit或原proposal law；“更多候选/代理acceptedprogress不等净速”亦明确。本次只采用fork后条件身份与target验证权分开；新trigramPMI/tempering/topW estimator及局部吞吐结果留报告，不说原书已有完整score或其最优性。 |
