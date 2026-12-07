# 2611.17767v1 — standard necessary

Learning Anisotropic Prediction Targets for Flow Models，exact https://arxiv.org/html/2611.17767v1 / RAW_html_17767.gz；Mon16已核。2+2+2=6：x/noise/velocity信息等价不等网络回归难度与恢复condition→learnPSD方向noise系数和basis、恢复velocity的同目标loss→重新考虑target选择/有限精度放大，不以单FID数准入。

实际完整§3–7、B1–3/B5必要；未全A/C证明/图像素/代码或复现。linearpathα1-t/σt，u=ε-x；patchwise共享PSD W=Bdiag(w)Bᵀ，768dim并非imageglobal任意densebasis。targetWε-x，恢复(αW+σI)^-1[(I-W)z+pred]；非负w使t∈(0,1]可逆，w0在t0仍奇异，真实实现expη严格正+denominatorclamp.04全baseline共同。精确代数只ideal target/conditionmean；learnederror按1/(αw+σ)放大，clamp后不再未截代数逐字等价。loss在恢复velocity不是直接targetMSE，优化w包含恢复算子，不能写仅把训练label换掉一切不变。

defaultW=I不需PCA数据，weight与network联合Adam；spectralmoment来自stopgradnetworkprediction、EMAβ1e-5、跨device平均/每step eigendecomp、按eigenvaluerank绑定w，basis切换非无状态成本。StiefelAdam/EMAQR另路，不混成默认。spectralclosedform需各directionloss共享eigenbasis，PCAfixedpoint只linearoptimal模型/初始化零输出期望；不声称任意NN全局收敛PCA。§5 frozen-error近似假设局部不变A/C、忽略errorcorrelation；nearlinearscale还需timecancel/噪声方向近同与相对dataerror同，未定比例c，非universaldata-onlyoptimum。c.15来自已收敛H模型供PCAinit，不冒无先验hyperparam。

JiTH16/600epoch同backbone与recipe，T1fixedPCAcontinuous1.63vsbinary1.76/x1.90，learnedbasis Iinit early2.30不及fixed2.25、late1.55最佳；T2文献best/incompatiblearch/extraencoders/不同FIDstats不作同条件全榜。B2每模型与epoch另gridCFG.1/interval.02，需计选参且非所有条件同CFG，单run/未独立seedCI不称显著。sampleFID只是其protocol/outputquality不证明一般distributionequal或物理正确。

T2I同918M/917Mpixelbaseline、T5Gemma2B与mix/trainschedule/sampler32SDE+APGCFG相同，256stage1M/512stage250k batch1024/bf16autocastFP32master；basis512冻结而w续训，不能所有stage不断basis更新。T3GenEval .820→.814反退；i1latent1.3B/codec/flowshift等另配不是纯target因果。1MP/SFT另数据与150k/2kstep、无匹配baseline只qualitative，不把图1效果回投512quantitative。

W8A8只Transformerlinear量化，prompts/seeds/sampler固定；INT8/FP8/blockFP8图6caption定性patchseam/噪声稳定，不看pixel或无量化后metric/硬件throughput无法签同FID/净加速/所有模块全8bit。正w改善conditioning不是任意image全domainquantguarantee，clamp.04共同支持保。SiT/SDVAE与RAEv2 latentlearnedtarget近原默认/FID1.44=1.44与1.05=1.05，无普遍收益；RAEv2两者同时改timedistribution/clamp不能拿新baseline比原论文。latentprofileflat，pixelnearlinear假设不直接外推。

B5Dweights/D²basis及trainingmoment、每forwardbasis transforms+directionoperations、每trainstep eigendecomp/跨devicecomm；T1.803→.819seciter约2%/.179→.180secstep约.6%为所测JiTH16，不是任意D/GPU负载，必要所读段hardware/batchtimingwarmup/precision定时口径Not Disclosed，不凭这个填生产SLO。cov100kimages/PCA、所有target/basis与CFGsweep、文本encoder/预训数据、完整sampling与独立量化回归都付费。Books待唯一Ch24具体差额，性能/理论基本条件已足，不全proof。

Books actual Ch24 1570–1593完整CFM目标/guidance参数化/rawpixel两段与source/feedback两段交接读。既有rawpixel已解释clean/velocity外部旁路、同函数不等同网络类/时间权重；未有directionlearnedtarget和PSD恢复条件、新增basis训练/量化误差放大的consumer。唯一`MULTIMODAL-GENERATIVE-PARADIGMS`；拟2511-13720 rawpixel完整两段marker后、2511-06857源分布段前一段。只采用target-v恢复条件，不搬PCA近线性定律/完整basis优化器。

逐字PRE：

> 目标选择也可以细到每个patch内的方向，而不只在整张图上固定clean、noise或velocity：令线性路径为z_t=(1-t)x+tε，在一份正交basis中用非负方向权重构造W，网络预测Wε−x，再由((1-t)W+tI)的逆把预测与当前z_t恢复成velocity。[受限各向异性分支](https://arxiv.org/html/2611.17767v1#S4)保持的是恢复后velocity的平方目标，不是直接最小化新target误差；t>0时PSD保证该代数可逆，有限网络/量化误差仍按各方向分母放大，端点clamp又是另一数值近似。方向权重可在预测难度与恢复条件数之间取舍，但数据方差近线性的解释依赖局部冻结误差等假设，不是任意representation的最优谱律。Basis/权重、patch尺度、loss与clamp应同sampler保存；训练中的矩估计/分解、每次basis变换、全部选参及独立量化质量回归都付费。原有限pixel收益不抹潜空间近零差、部分语义指标反退，也不让8-bit定性图变成全链吞吐证据。维度、训练支持或净质量不合时，保原标量参数化、较宽精度与已验latent路径，不由精确恢复公式批准无误差、全面优越或免费部署。<!-- source-family:SF-2026-ARXIV-2611-17767 -->

本人note拟：`SF-2026-ARXIV-2611-17767` — Daily2026-11-17窗Nov16，exactv1§3–7/B1–3/B5必要，2+2+2=6；仅directiontarget→恢复velocity/有限精度consumer差额深入。保t>0/PSD-vclamp、局部误差假设/训练选参与basis全费、GenEval/latent反侧，未授PCA普遍定律/量化吞吐或1MP匹配质量；未核像素/代码/复现。PRE/SAVE/fullselfread/same soleactualPOST仅后到实际层。
