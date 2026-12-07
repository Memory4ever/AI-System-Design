# LoRAWeaver — 精确必要与Ch30最小拟稿（未SAVE）

2611.17340v1，2+1+2=5；root R5题摘准入有效。当前official Mon16 cs.AI段精确ID支持本窗公告；abs唯一v1提交Sep1不当公开日；具名title搜索未见独立primary更早正文（无证不作全球first保证）。RAW_abs_17340/RAW_html_17340。已实际读§3–6/8及其主表/必要图caption，不核完整附录/图像素/实现或实验复现。

方法：module/layer索引不是Transformer block。Llama2-7B的32blocks上q/v共64targetmodules，13B为80。每adapter/module由20support examples的maskmean hidden均值得mu，p=BA mu；对query单次base-probe得到mean hidden h，r=BAh，各归一后cosine挑Top3/逆温度softmax混合，输出space逐adapter独立计算sum lambda BAx，无dense merged weight；正alpha/r在方向归一中相消但仍进入实际update。每query/module的set和weights锁住生成，不是每decode token重路由，也不是整网同一adapter。

对照/评价：48固定FLANv2 adapters、rank6/alpha12，2395test混合，IID含own-task，cross-task屏蔽ownadapter，不能称taskseen等同OOD。主macro平均12个domainmetric行，structure-to-text占三行而非所有48task等权；EM/BLEU/ROUGE不同量尺。IID7B LW50.2低于trainedLR52.1，13B56.9高于54.6；crosstask47.7/54.5 vs46.0/47.0，个任务/生成式任务反退，code refinement明显低于qa-FLoRA，不能写全任务或所有OOD胜。

机制控制：§6.1 adapter-output cosine优于base-cosine39.5/44.5→47.7/50.2，与norm/queryscaled/dot的对照支持方向而非magnitude信号；§6.2 boundary-layer共享selection更差只支持受测layerwise匹配，旧层語法/深层语义只是解释未证唯一因果。第二backbone Llama3.1-8B只4adapter zh/es/ru/math、MGSM8shot，不能当48pool同协议独立复现。

费用/限制：§6.4–6.5 CNN-DailyMail/Llama2-7B/单L40S显示短输出慢，约120tokens后probe摊销趋稳；0.006s/adapter、48≈.29s是作者设备/选择测量，不授全部SLO。全pool adapter驻留随M线性，routing O(LM)、prototype/support制备与单probe都非免费，probe关KVcache；decode只受每moduleK控制，不能用K掩盖全poolmem。dtype例子0.60GB是fp32因素估算不含allocator，precision/batch/concurrency/length具体性能配置不全，不补实时保证。data-dependent prototypes不是隐私保护，20samples统计仍可能泄漏分布；不把没有原文本共享升级为formal privacy。

Books实际对照：Ch30“从静态Adapter到输入相关容量与专家”559起已有cosine中心的implicit projection experts，573起“从已有库检索分量与模块”已有Gaussian sequence→rankcomponent、SVD norm粗筛/谱重排、shared-A QR范数路由；这些没有表达**在每adapter自身输出空间内比较与其support方向是否一致**，共享base空间、响应大小与方向本身是不同proxy。相邻Ch29/31开篇与Ch30此完整小节已读。拟只加一个条件分支，不挪dynamicserving/KV owner到训练章。

拟插入Ch30“从已有库检索分量与模块”在SVD粗筛—谱重排段后、已有QR norm段前。逐字拟稿：

> 库内相关性还可以测响应方向，而不只测投影长度：为每个adapter及target module保存少量支持样本的平均hidden，经该adapter的低秩更新映射成prototype；query也经同一更新映射后，在adapter自己的输出空间比较cosine。这样比较的是“当前输入诱发的更新是否沿该adapter支持集的典型方向”，不是不同adapter原始坐标中的范数大小或已认证task identity。[LoRAWeaver的受限对照](https://arxiv.org/html/2611.17340v1#S3)先做一次query probe、逐module独立Top-k，再将选择固定于后续生成；即使称layer-wise，也不能把q/v等多个target module与Transformer block混为一数，更不能在token变化后沿用逐token重选的假设。
>
> 不训练router只移走了拟合成本，仍需支持集/prototype制备、全库低秩评分和驻留，以及额外probe；短输出可能更慢，方向统计也不保证隐私或新任务正确。作者48adapter的跨任务控制支持这一选择信号，却有单任务反退，第二backbone只核四adapter与不同shot协议，不是全规模无损扩池证据。应共同保存base/adapter、支持人口、module/prototype、归一化与Top-k/混合规则，另验质量和全请求费用；统计失配、probe不合预算或原型不可共享时，保显式任务选择、已验范数检索或较小固定库，不由training-free批准免费路由和安全共享。

拟本人Review note（未写）：SF-2026-ARXIV-2611-17340；exactv1§3–6/8，5分标准充分/仅输出空间方向proxy与querylocked-module接口差额局部深入；保crosstask/IID/macro/任务反退、4pool8shot与48pool非同协议、短outputprobe/全mem/prototype隐私；未核全附录/代码或复现，PRE/SAVE/selfread/solePOST以本日后到真实层为准。
