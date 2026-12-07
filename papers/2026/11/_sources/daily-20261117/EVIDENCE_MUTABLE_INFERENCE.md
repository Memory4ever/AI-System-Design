# 2611.18523v1 — Mutable Inference

Mutable Inference: Architecting LLM Accelerators for Inference-Time Learning；exact https://arxiv.org/html/2611.18523v1 / RAW_html_18523.gz，normal Mon16资格有效。2+2+2=6：把ITL视独立训练作业或整块新鲜权重barrier→逐层visibility与预留反传reader、可暂停归约利用prediction碎片空闲→重审forward/backward版本寿命与硬件计算/带宽余量联合边界。actual完整§3/4/5.1–5.4必要（末5.2–5.4截断已分三段重取实际核），未代码/硅片复现或所有引用机制独立实现核。

TTT-E2E3B32层末8MLP可变，1024chunk/8192window，16 Books3序列。Forward与对应backward读相同量化version，但梯度应用到最新高精master，**并非同步SGD轨迹等价**。质量software BF16强制各层最大lag，hardware读取符合deadline的最新version，二者不是逐步同轨迹。1111|0000（输入侧先列）只该人口128k保fresh Learning NLL改善99.34%，不是99.34%accuracy或0质量损失；uniform1=.9629、冻结输入半=.7623，层异质有有限证据，不授通用lag策略。其余8架构映射TTT图不等都有learning质量证据。单longsequence chunkedprefill；decode/batching不在本次评价。

LWS每layer ℓ+1bank在本负载足够；VersionTable current/tag/readercount。**Forward acquire即为forward和未来对应backward各预留reader**，不是forward结束就准回收。更新destination既非current且无reader，没free bank就等；高精master sequential、不versioned，新量化bank写完才publish。Prediction逐层取得最新合格tag或等deadline，不声称整模型单一快照。暂停Learning在32-reductionblock边界/drain后，保存partialsum与包含layer/weightversion的descriptor，受原readerclaim保护，最多8suspendedtiles/cluster，不是任意cycle抢占或yield即fence。

硬件145组×4clusters，8equippedgroup加dS/dZ、stashquant和LearningEngine，不增matrixarray。原activation BF16stash，Learning侧gather/量化减Prediction关键路径但付DRAM；attentionbackward显式保存unnormalizedP′+normalization metadata，非FA2重算的同I/O预算。dZ两pass不等全向量工作免费。Inferentia2 trace仅说明碎片空闲，LWS是modelledTPUv5e-class资源不是在Inferentia2/真实TPUv5e部署。Operation-level模拟+Ramulator2、16nmRTL综合/onegroup布局与gatepower，不是整芯片service测量。

同underlying资源映射DaCapo/Neu10/Equinox非原原生系统直接benchmark。九模型meanη serial .64/DaCapo .69/Neu .74/Equi .75→LWS1；TTT7046tokens/s是模拟prefill工作点，不E2E服务。Learning能耗额外37.6%(DC)/29.3%(edge)，非免费。freshlag0 η.84，resumable删 η.74，dS/dZ删 .87；inputprefix等可重叠，learning空闲利用31pp后仍19.5%MACidle，不把理论peak空闲与实际工作混为一体。Learningbenefit质量在16条TTT/特定LaCT，LaCT native0 LWS1-vEquinoxlag1 .928收益，非所有方法不退。

新增逻辑1.47mm²/DC、.49edge=compute3.3/4.3%，含SRAMcore口径1.5/2.7%，不说全芯片面积仅1.5%。TTT约3GB量化weights+178MBversion+1.04GBmaster≈4.2GB；每chunk8.5GBattentionprob与2.43GBmaster/residual/publicationtraffic都入模拟。96配置可变深度最多1/4，77需求fit配置全η1，94/96到roofline并非全部免吞吐代价；容量超19中17达各自较低上界。OnlineLoRA全32层DCη1而edge MAC超7%只η.93。端到端热稳/并发/训练收益质量未覆盖，不能由资源fits或syntheticroofline签ITL免费。

## Ch49具体差额/窄PRE

actualCh49计算图状态/速率/生命周期、tilegraph/SIMTurn/Petal完整直接链（37–63）与1287–1316 atomicphase/overlap/TMEM最后consumer链。现有正确地保最后consumer后复用与可恢复调度，但未承载mutable-weight一次forward取得version时预先登记**未来反传reader**、逐层published新权重不释放旧版，以及暂停归约的version绑定。这是实际ITL执行接口差额，不把一般RCU/双缓冲原创性授本论文。拟SIMTurn完整段后/Petal前一段+本人note，owner INFER-TENSORRT-LLM，Ch49共享位须root协调，未SAVE。

> 执行中还会更新权重时，读者生命周期必须越过一次forward的结束：同一chunk的backward还要读取对应forward使用的版本。一条[受限ITL加速器分支](https://arxiv.org/html/2611.18523v1#S4)在取得某层权重时，同时为当前forward与未来backward预留reader；更新器只向非current且无reader的bank写入，整份新量化权重完成后才发布，旧版则等两类reader退出再复用。每层可按visibility期限读取合资格的新版本，不等整模型取得同一快照，也不使把旧梯度应用到最新master等价于同步训练；允许多少滞后仍须以实际Learning收益另验。可暂停的归约又要把部分和、位置与权重version共同保存，在已支持的归约块边界让出计算，不能把yield或新版本发布当成旧读者已完成。版本bank与高精master、activation stash、额外概率/更新流量、控制硬件及完整质量回归都付费；局部空闲MAC不保证向量、带宽或容量还有余量。模拟的单序列chunkedprefill可隐藏Learning时间，仍有能耗和面积增量，需求超容量时吞吐也下降；证据或资源不合时保串行更新、更严格新鲜度和已验固定权重执行，不由局部满速或有限NLL改善签发免费学习、任意batch/decode兼容与生产SLO。<!-- source-family:SF-2026-ARXIV-2611-18523 -->

本人note拟：`SF-2026-ARXIV-2611-18523` — Daily2026-11-17；exactv1§3–5.4必要，2+2+2=6，只有forward预留未来backward reader/发布-v回收/暂停归约版本接口差额深入。保software maxlag-vhardware最新可用、16Books3人口/质量收益分母、模型映射与模拟单序prefill、全部bank/master/stash/DRAM与硬件/能耗费及edgeLoRA.93反侧；未核实现/实芯/复现，不授同步轨迹等价与服务SLO。PRE/SAVE/selfread/actualPOST依后到真实记录。
