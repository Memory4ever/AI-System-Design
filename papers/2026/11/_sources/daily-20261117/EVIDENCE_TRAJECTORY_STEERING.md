# 2611.18274v1 — allocation, history and conditional linear stability

Right Token, Right Time: From Per-Token Gating to Trajectory-Aware Activation Steering；exact https://arxiv.org/html/2611.18274v1 / RAW_html_18274.gz，Mon16资格既有。2+2+2=6：dense固定强度易伤输出→同方向/幅度下tokenallocation与PI-history受控比较→幅度/频率/实际gate人口与行为质量分验。仅英语detox与一般emotion/utility范围，不采用越权/规避或有害目标。实际§3–4/Alg1/T1/B/C1–2及连带T4fear/A2Jury短证明/E；未A1/A3–5全噪声证明/C3全部/Dprompt/像素/代码复现。

SameSAEdirection/fixedα/corrections，CFP当前alignment阈值；CLABS标准化alignmenterror+leakyEWMA决定Bernoullip，经p0校准expectedfraction。Budget只heldoutactivecalibration平均fire率，非每request hardcount/精确一样，test.04偏差；不等compute/quality或安全预算。Gate历史只是internalproxy，不是语义truth；SAEtopfeatures不授真实单义/orthogonalfluency。CFPdeterministic-vCLABSstochastic+standardize/controller不同，二者gap不能唯一归memory；P-only/PI同family反侧才更窄。

3.5Linearresponse onlyinteriorclipinactive，φ∈[0,1)/g>0/mean0boundedvariance噪声；a=φ−gκp，A2Jury exact determinant a(1−β)，P1=β(1−a+gκi)>0、P−1=(2−β)(1+a)−βgκi>0，boxsufficient非necessary。不采真实modelglobalstability或clip/corrections下inherit：normpreserve+activationclamp令实际update非简单固定add，fullLLM响应未估可认证φg。Leakyintegral减offset但fixedp0/otherconstants才monotone，gainbox内非zero一般；empirical每cellrecalibratep0不能直接用该fixedp0 corollary归因。

两openbase Gemma2 2B/Llama3.1 8B，单layer/singlebehavior，toxicsuppression与fear/sadnesselicitation非chat/universal。Direction每侧200/cal100/eval300disjoint，emotioncorpus由同externalclassifier>.9筛，measureclassifier偏差；T.1/max128，AlpacautilityT.7/max256是另运行分布。Strength按calibrationfluency最大、norm/clamp/reppenalty全方法相同但不说明机制原生无副作用。SIA-PE/ER只是取selectionhypothesis的singlepass变体不是完整SIA复现；entropy读前一步、alignment读本步midlayer，informationtiming不同保。

All3seedmean±SD不是CI/独立人审。MainT1Gemma detox utility twojudge overallprefer但p.2 SIA-PE GPT58.6>CFP53/PI52.5；SIA-ER Sonnet56.7亦高于56.4，不能每cell最佳。CLABS PPL22.8vsnosteer23差SD重叠不授无损。fear连带T4PIwin48.7/48.9于p.2、44.6/46.2于.5，更多p更低，行为改变不保generalutility；无steer全target优的保证。

C1ratesrange按sixpanels汇总，.1–.9与utilityT1 .2/.5/.8不同table网格，不冒utility所有cell严格match。C2Gemma detoxcap64（三seed）PIreduction.24±.02 vsPonly.21±.02，fullPItoxbest但distinct.94<Ponly.95；±SD相近不等statisticallyclear/全面qualitydominance，不能从onlymemoryless无法持续错误区分变成所有PI必优。更短cap使绝对PPL8.4vsmain23不同人口，不能合并。

Runtimeclaimed1e−6仅2dFLOPs/参数估算，未实际wall/throughput/sync；SRE另SAEpass而newgatefixedvector，少fire不省已算MLMforward，calibrationbisection/SAE预训与directioncorpus/完整新旧任务回归都费。Humanvalidation无，English3classifiercleanendpoints限定，不授任意behavior/语言/安全或自动失控检测。Books具体owner待比较，不预Only/NC/I；必要支持和关键反侧足，不补全gainproof或prompts。

## Ch17具体差额/窄PRE

实际读502–541完整representation-update/上下文代数/measurements/数值执行器/局部响应/深度PID及Layer冗余交接。现文拥有depthclock与来源均值差，不承载固定单layer下跨生成token分配干预频率及rate校准/实际轨迹历史接口。拟2510.04309独立marker后/Layer冗余标题前单段+note；只benign控制分责，不抄gain/方向发现recipe。

> 干预的时钟也可以改成生成token，而不再沿模型深度累加：在固定层、固定方向与强度下，用当前alignment决定是否注入，再让最近token的偏离历史调节下一次触发概率。[一条受限分配分支](https://arxiv.org/html/2611.18274v1#S3)将瞬时阈值与带泄漏积分的随机门分别校准到目标触发率，从而把“在哪些token施加”与“每次施加多强”分开。校准的是一份人口上的期望频率，不是每个请求的硬次数上限，部署仍应记录实际触发位置与比例；内部projection也只是行为proxy，不是正确性或安全反馈。线性、未触及概率截断的局部响应模型可给条件稳定区，却不替真实非线性生成、归一化修正或新目标签收敛；每个工作点重新校准bias，也不能直接继承固定bias下的offset比较。受控detox与emotion对照支持有限allocation收益，部分情绪控制仍损指令效用，更多触发不必更好。方向/SAE制备、频率校准、状态读取和完整质量回归均计费；rate漂移、行为或内容代价不合时，保固定小幅、较简单门或不干预基线，不用较少触发、PI名称或估算FLOPs批准免费且安全的控制。<!-- source-family:SF-2026-ARXIV-2611-18274 -->

本人note拟：`SF-2026-ARXIV-2611-18274` — Daily2026-11-17；exact-v1§3–4/B/C1–2/A2Jury/E必要，2+2+2=6。仅固定层跨tokenallocation/历史gate及rate消费差额深入，不重复depthclockPID；只detox/一般emotion/utility。保linearinterior/局部稳定、fixedbias-v重校、expectedrate非硬cap、CFP-vPI随机化/时序、fearutility与FLOP非wall及全费，不采规避/攻击目标或通用安全稳定。未核全部proof/D模板/图像素/代码复现；PRE/SAVE/fullselfread/同solePOST仅后到真实层，不预I。
