# 18542/18549/18550 — sole先行Source后的作者Books判断

Source实际必要证据复用本日REVIEW R205(JVT)、R207(ReDiverse)、R208(EllipticSampling)，作者已逐段完整消费这三份限定，不冒本人重新读Methods。正常官方exact-v1原件已从sole临时目录逐份保留为RAW_html_18549.html/RAW_html_18550.html/RAW_html_18542.html；未改变版本/身份/先前Mon16准入。

## JVT18549：拟Only

6分(2+2+2)维持。Patchfirst通过空间后时间的瓶颈与cleanprediction/velocityloss、register有无和sampling RG分责的有限受控证据成立；R205完整反侧保留：register单独不增classFVD，unconditional部分反退，RG多一次forward/整sample1937ms对1144，patchembed省FLOPs不等fullnet同倍，UCF训练含test/2048或10000FVD分母、Pi3X伪depth与同源pose评价、depthless推理不免训练teacher。实际比较Ch24 574–591基线退化/表示/计算主干接口，1631–1648目标-v-consumer；不冒这些段已拥有JVT patchfirst或register算法。拟仅报告的是当前这套pixel-video embedding/register/多branch配置的局部质量成本剖面；不把选择的register/patch宽度写成稳定通用配置或新能力法则。也不由某些指标反退否定贡献，更不因视频/小模型排范围；具名跨架构同费与独立持出consumer显示稳定构造边界时可重开。不写Books、不NC冒覆盖。

## ReDiverse18550：原拟Only及定点纠正

6分(2+2+2)维持。R207保相同prompt/noise的TV-vPR统计及teacher隐藏目标回归/teacher方向扰动的有限diversity-quality取舍；不采PR是容量/单block唯一根因、确定性后缀必保rank、random方向只纹理或质量无损。TF每新prompt25teacher轨迹/teacherPCA与全部采样费用、SDXL IR.854→.672/多模型质量反退、randomsameenergy更diverse但quality劣、pairednoise不等独立重训CI及选prompt人审保。

实际读Ch24 3443–3473完整少步DiversityControl：student当前PCA扰动、内部DC衰减、ReSeed teacher-firstinterval替换与secantvelocitybias两段。原拟Only过度要求跨任务选择定律；经sole指出，当前局部consumer已足：teacher中间表示/方向供student首步指定block消费，不是旧ReSeed终点velocity或student当前PCA。保持原理由留痕，改为下列窄差额；不改变Source/分数，不再以通用阈值缺失关闭。拟ReSeed完整第二段后/Self-revision标题前一段+note。

> Teacher参照还可以下沉到student要交给后缀的中间表示，而不只监督首interval的终点速度：在teacher/student架构与block对应时，对相同prompt和初始noise，以teacher若干步后的指定block输出监督student首步的该block，让后续原student继续消费；另一条推理分支则从该prompt多条teacher轨迹估计内部方向，再给student首步注入受限变化。[受限跨模型对照](https://arxiv.org/html/2611.18550v1#S4)因此把参照producer、注入层/时刻和后缀consumer绑在一起，不能把student当前PCA或全程随机加噪视为同一输入接口。较低谱effective-rank不证明容量丢失或唯一根因，方向也不认证语义模式被恢复；同能量random可更diverse但损质量，teacher方向的价值只是本条件下的不同质量—多样性取舍。训练分支仍付teacher轨迹与LoRA反传，推理分支每个新prompt的teacher轨迹/PCA又是额外制备，不能只按四步student计总费。共同保存teacher/student、noise/时间与block、方向制备人口/强度及后缀版本，独立验最终质量和alignment；接口、质量或总预算不合时，关闭扰动/adapter，保原student、较弱干预或更多原采样步，不以较高内部PR和有限偏好批准无损覆盖或净加速。<!-- source-family:SF-2026-ARXIV-2611-18550 -->

ReDiverse本人note拟：`SF-2026-ARXIV-2611-18550` — Daily2026-11-17；Source复用sole R207必要，作者实际消费完整限定并读现owner，2+2+2=6，仅teacher中间状态/方向→student首步指定block→原后缀consumer接口深入。原Only过严要求通用规律已纠正；保PR非容量/唯一根因、同noise不同time与同架构、perprompt25teacher/PCA成本、random更diverse但quality退及多模型反侧，不冒代码/复现。PRE/SAVE/POST依真实后到层，不预I。

## Elliptic Sampling18542：Ch24窄PRE

6分(2+1+3)维持。R208完整限定：Gaussian exactscore/obliviousspan算法类与endpointnormalized非标量minimizer、stronglogconcave genericcollocation非Zoloflow/无matchinglower、approxscoreopen、center各baseline都有、imagegrid择参与stackedCFG/allcost/κ1退trig保。不冒全部proof已证。

实际Ch24 962–995完整预测分布-v-grid-v随机state与前后衔接；原logSNR非均匀grid只给经验位置分配，未承载target谱位置/宽度与限定score-query算法类的条件复杂度接口。拟2509.12569独立marker后/PhysEdit前一段+本人note。

> 选择时间网格前，还应区分目标谱区间的位置与宽度：整体尺度会移动有利的噪声区间，condition number才描述区间内不同方向的差异，二者不宜用一个schedule旋钮混在一起。[一条精确Gaussian score分析](https://arxiv.org/html/2611.18542v1#S4)把预先固定时刻和组合系数的score-span采样写成有理逼近，在该受限算法类内得到随谱宽和误差变化的query复杂度；endpoint归一化保特定模式，却不使实际sampler成为原标量误差问题的精确minimizer。这不是任意自适应算法的下界，更不覆盖学习score误差；非Gaussian强logconcave的上界属于另一个collocation构造。图像模型上的尺度修正、elliptic网格与solver只是须另验的有限组合，κ=1还退回trigonometric，covariance启发式和更多调参也未必找到更好工作点。应绑定谱/曲率假设、center与width、端点/earlystop、score权限及solver；全部谱估计、参数搜索、CFG批、模型求值和最终质量验收均计费。假设、近似score或净质量预算不合时，保原生schedule、保守更多步与同费对照，不由较少oracle calls签发全模型墙钟最优、精确终态或通用无损加速。<!-- source-family:SF-2026-ARXIV-2611-18542 -->

本人note拟：`SF-2026-ARXIV-2611-18542` — Daily2026-11-17；Source复用本日sole R208 actual§2–7/J/N4必要，作者消费其完整限定后比较owner，2+1+3=6，只center/width与受限query复杂度接口深入。保exactscore/obliviousspan/endpointnormalization、genericcollocation另域/approxscoreopen、κ1/heuristic与grid费，不冒全proof或runtime复现；PRE/SAVE/POST依真实后到层，不预I。
