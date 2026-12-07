# 2611.18113v1 — adjacent folding and step-conditioned correction

Folding Language Models into Themselves；exact https://arxiv.org/html/2611.18113v1 / RAW_html_18113.gz，Mon16资格既有。2+2+2=6：删depth省参数会损生成、远层tie有角色差→邻层共主权重、SVD差额stepLoRA+token/stepgate并蒸馏，有限同recipe拓扑/门控对照→参数容量与执行深度/KV/恢复数据必须分账。实际题摘/§3–6/T1–4与4.6所有控制、AppendD完整limits；未AppA/B/C全部/代码或复现。

N邻layer→同block执行N次，7linearmaps共享W0=firstlayer，RMSNorm/QKnorm每step保原尺度，embedding/head不折。每laterstep rank64拟原Wk−W0，first无correction；截SVD只matrixFrob最优非activation/task最优，相邻weightsdifference仍近fullrank不等功能无差。gate输入token/step对所有correctionssoftmaxmix，N2可缩放secondΔ，非按token跳过loop；从b8近onehot不严格onehot，**加gate后firststep不是exactcopy**，正文static初始化exact不能给finitebiasgate继承。

全部student含W0/embedding/head共同更新而非LoRAonly；frozenteacher每batch fullKL+CE.25，teacher资源不免费，distill22B不等项目只训22B，已经继承4B teacher36T及synteacher30B/cleaner235B成本。13gram去污染不保证所有语义/生成重叠清零，不把数据清洗judge当事实真值。

Qwen3-4B4.02B→2.27B保持36layer执行，8B8.19→3.68B N3，限同家族。T1平均84%=各benchmarkteacherratio平均，不是全部90%；MMLUPro75%/BBH79%等硬知识退保。Qwen1.7B参数更小且另36Tpretrain，强于6/8非全部，训练来源/teacher继承不公平不能说千倍纯data效率。

T2 same20B数据/teacher/objective下19layerdense2.31B vs36depthfold2.27B，支持完整recipe有限优势；densegenerationrepetition/error可解释部分任务分，但不是depth程序-vparams随机事实唯一机制。GPQAours.283劣dense.298，small198items未给CI故“withinnoise”不授等效。base7 likelihood vsGSM/MATHfewshotgreedy不混，MATH1250subset，no独立runseedCI/完整wall硬件。

§4.5不同publishedbaseline CE/frozenbackbone vsoursdistill/fulltrain，十倍少token优势是recipe不能归结构；§4.6才同seed/distill/rank/norm控制topology与静态-vgate。Adjacent.498vsCycle.468 /2B.535vs.521，Gate.455→.462/.471→.477是另一mainconfig/数据设置，不能拼同2×2因果表。residualupdatecos.43vs.21关联非唯一因果/跨模型保证；gatebenefit无独立seedCI，小gain有限。

dataT3 20B→generic22B混预算与配方，targeted22B对generic同budget但base7.580劣.592，不能所有能力一起升/只修readout不学新知识。main22B曲线按evaluation看plateau是描述非独立验证最佳预算。N3 8B保Pro58%/BBH64%，不授任意ratio同恢复。

AppendD明确forward FLOPs与KV仍fullteacher depth，不是参数减43%就decode快/缓存省43%；额外所有correction/gate还有compute，存量参数省而全model低rank动态未形成fullW。无多enginewall/throughput/SLO，teacher和所有syn/data preparation/精度与运行配置未齐，不称部署净速。

## Ch17具体差额与窄PRE

实际读773–840完整parameter/execution分离、路由/增长/ARLoop、聚合监督/尺度与状态及局部loop迁移交接。原文已承载共享不省FLOPs/KV、逐step状态与后训练loop，但未承载把邻层原差额压进step-conditioned correction bank以保原执行深度的消费接口。拟ARLoop完整段后/“循环状态的汇聚与监督”小标题前一段；不在Ch30复制LoRA推导。

> 共享深度也可以从已有的独立层栈压缩而来，而不只把同一块额外执行几轮：将相邻层的主权重绑到首层，保留各步独立的归一化，再用低秩矩阵近似其余层相对首层的差额；逐token、逐步的gate读取这组差额并混合修正。[一条受限折叠分支](https://arxiv.org/html/2611.18113v1#S3)因此把共享主权重、执行步身份与差额bank分开，SVD的矩阵近似最优不等任务最优，有限bias初始化的softmax也只是近one-hot，不保证加入gate后严格保持原函数。全部student参数与教师蒸馏共同恢复能力，同recipe的邻层对照只支持有限拓扑优势，较难任务与部分数据混合仍有反退；不能把不同已发表训练recipe之间的差异全归给折叠。应共同保存邻层映射、差额/gate、逐步Norm与蒸馏来源，压缩的是存参而不是原执行深度：完整前向、每步KV、修正和教师/恢复训练都计费。质量或净资源不合时，保留独立层栈、固定共享块或较浅模型，不由较少参数批准同比decode加速与缓存节省。<!-- source-family:SF-2026-ARXIV-2611-18113 -->

本人note拟：`SF-2026-ARXIV-2611-18113` — Daily2026-11-17；exact-v1§3–6/T1–4/4.6/AppD必要，2+2+2=6；邻层共享主权重/step-conditioned差额bank接口局部深入。保finitebias非strictonehot、全student训/teacher与合成数据费、同recipe-vpublished、GPQA/mixture反侧，存参不免FLOPs/KV。未核全部附件、代码或复现；PRE/SAVE/fullselfread/同sole actualPOST仅据后到真实记录，不预I。
