# 2611.17967v1 — prediction/loss/bottleneck distinction

Analyzing Learning-Dynamics Across Loss and Prediction Choices for Diffusion Models；exact https://arxiv.org/html/2611.17967v1 / RAW_html_17967.gz，Mon16资格既有。2+1+3=6：oracle代数互换常使prediction/loss混同→linear bottleneck丢失full-dimensional noise造成目标误差底且转回采样场放大不同→架构输入信息、目标与loss权重必须分别选，不能拿平均MSE替生成质量。

实际完整题摘/§3–6含Limitations、A2–A5完整必要证明/B8完整规模验证及T12–13；未全A1/B1–7/C或代码/复现。zt=t x+(1−t)eps，v=x−eps，t0noise→1data（勿反向套别文）。固定prediction时loss改变为deterministic timeweight，oracle不变但finitecapacity优化可变；endpoint clamp.05破坏原端点exactidentity，不授所有实现严格等价。

Prop2明heuristic：忽略误差沿trajectory传播，把cross-time相关压κ且假定κ不受loss影响、MSE反比samplingdensity×weight，再假定high-t敏感。不是训练理论/普适loss排名；简单2D和ImageNet强压缩epsilonloss对xpred反侧直接保，xloss23.9比epsloss36.8好，vloss20.1最好。

Theorem4/A2条件固定rankm线性E、isotropicGaussiannoise独立data，只见ρ=Ezt的任意后续measurable predictor；nullnoise独立可观测，nativeepsMSE≥D−m。vbound还需独立sumvariance；clean-data子空间injective EP只说不因这条null机制丢失data，不说从混噪ρ完美恢复x/零Bayesrisk。GELU在最初compression后不恢复信息，不推广任意非线性压缩。patch独立观测/邻patch信息和全网skip不能被静默纳入onlyρ假设，U-Net/EDM skip明确可绕开；不能把任何tokenwidth<patchdim即宣告全模型同下界。

转换回x使用外部已知完整zt，eps误差系数(1−t)^2/t^2、v为(1−t)^2。mu−.5/sigma1期望20.1/.403≈50，只是相同目标MSE所容D−m必要上界比例，不是实际宽度需50倍/充足条件；JiT训练mu−.8/sigma.8不同。r≥1下界归0而仍FIDgap，不拿理论补成全rank优化解释。无压缩r≈4恢复是经验阈值不是Cor7证明。

U-Net97M/JiT130M、CIFAR32/Imagenette64/ImageNet256；无条件U-Net与classCFG JiT不同，不横比绝对FID。CIFAR/Imagenette500epochs，ImageNet compressed100vsfull600不能把压缩收益归唯一信息机制或同trainbudget；CIFARU-NetMSE3seed/JiT2seed，不授全部ImageNet跨seedCI。MSE per-dim与rawD−m不能混，ImageNetepsnative .834≈.833只是所测一致证据，不证明所有真实data精确子空间。

ImageNetfull600 xMSE .022/.043/.026仍FID5.7/330.6/140.6；vpred FID原因未解，不强行以无转换目标解释。B8 .05clamp即oracleoutput也缩velocity，eps低t问题混有conversion和clamp，未分离唯一因果。T12对sampledtarget含共同Bayesrisk，比较native误差不能直接按一个系数排序不同训练模型；t.95 eps/v velocityMSE反低x。未去clampinterval才用共同risk分解。

T13 ODE99NFE/SDE50NFE同50steps非等compute；FID4K向上偏非主50K，SDE共享同velocityconversion才仍坏，不说一切随机采样救不了，nativeDDPM不继承该放大路径。训练/全9组合/长训/评估samples与CFG费用，hardware/precision/wall/SLO在必要证据NotDisclosed，不能称净资源最优。Books具体owner/差额待读，不预处分。

## Ch24具体差额与窄PRE

实际owner读DDPM noise/score/CFG至CFM完整路径/OUKac/两consumer交接；并读退化/表示小节的RAE、像素预训、DiP/DeCo完整论证。已有schedule/参数化共同目标、RAE线性rank与rawpixel consumer，不冒泛“瓶颈要验”。具体差额是固定prediction的loss换空间与更换prediction本身两轴、只见rankm压缩观测的noise-nullspace下界及转换条件，能解释oracle等价不授权有限架构任意换head。拟在“DDPM的noise prediction…二者…”完整交接段后、“它的优势不是…”前一段。

> 预测什么与在哪里计 loss 还须分成两轴：在噪声到数据的直线插值中，固定网络直接预测的对象后，把平方误差换到另一空间等价于按时刻重加权；改成预测 clean data、noise 或 velocity 本身，却会改变有限网络必须恢复的信息。[一项受限瓶颈分析](https://arxiv.org/html/2611.17967v1#S4.SS2)中，若后续预测器只能看到固定 rank-m 线性压缩后的 D 维带噪输入，独立各向同性 Gaussian 噪声在其零空间留下至少 D−m 的 native noise/velocity 总平方误差；对数据子空间的映射可逆，也只排除了同一种信息丢失，不意味着带噪观测能零误差恢复 clean data。这个界不自动覆盖带 raw-input skip、邻域额外信息或一般非线性压缩的网络，转回采样场时的时间系数与端点 clamp 还会改变误差。表示/目标、时间权重、训练预算和完整采样都须分账；平均去噪 MSE 接近仍可有很大 FID 差，条件或生成质量不合时，保原预测参数化、较完整输入与已验 solver，不由 oracle 代数互换批准任意换 head 或普遍最优 loss。<!-- source-family:SF-2026-ARXIV-2611-17967 -->

本人note拟：`SF-2026-ARXIV-2611-17967` — Daily2026-11-17；exact-v1§3–6/A2–A5/B8标准6与固定预测loss重权-v目标信息需求/onlyρ线性瓶颈差额局部深入。保独立isotropicnoise/数据子空间可逆非零Bayesrisk、skip/邻域权限、clamp混因/heuristic反侧、100vs600epoch与MSE-vFID/ODE99vsSDE50NFE；不授任意ViT全网下界、50倍宽度或最优loss。未核全proof/代码或复现；PRE/SAVE/fullselfread/same sole POST依本日记录。
