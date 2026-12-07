# 2611.18124v1 — exact-polar, shuffling and problem-dependent momentum

Muon Attains O(ε−3) Iteration Complexity under Shuffling；exact https://arxiv.org/html/2611.18124v1 / RAW_html_18124.gz，Mon16资格既有。2+1+3=6：有限和非独立采样下Muon guarantee缺口→任意逐epoch permutation、growth条件下exactpolar复杂度及固定β反例→不能把任意固定momentum与降LR当普适收敛配置。实际§2–5完整/Alg1/T2/C/D3、B失败证明完整；未全A收敛证明/D1–2/D4/图像素/实现复现。理论正面只核假设/完整结论不冒全proof。

每component全域L-Frobsmooth、f有下界；平均gradient²≤D1平均gradient²+D0；r=minshape，Γ0=N√(rD0)、Γ1=N√(rρ)。Exactpolar compactrankSVD U_sV_sT，zero→zero；不补nullspace。Momentum跨epoch连续、任意permutation RR/SO/IG，非withreplacement；nesterov/decay关闭且shapeeta吸收，实践NS5近似另域。

Theorem3.1 positive nonincreasingeta；weightednucleargradientbound条件2(1−β)Γ1<1，有不随T消的R=2(1−β)Γ0/[1−2(1−β)Γ1]。Cor3.1 D0>0/Minit0/Δf>0，β对horizon/problem选择且每runconstant，1−βΘ(T−1/3)、etaΘ(T−2/3)；ε−3主阶掩N/r/heterogeneity/initialloss等常数，匹配SGD仅ε阶非省FLOPs/更快。Cor3.2 stronggrowth D0=0、sumeta∞/sumeta²有限且β条件才pointwisegradient→0，非固定LR一般训练。

Theorem3.2/完整B：先任给β<1再选K使(4K+2)β^K<1，N4K+1；2×2rank1动态化为signmomentum，Huber一大componentN与4K个−1。每epocheta恒且0<eta≤1/(2N)，任何permutation；epochstartx≥0→epoch内x≥−.5→g′≥1/N，且lossgap≥(N+1)/(2N²)。B用K步负梯度抹动量符号、计数每epoch至少2K+1负，阻止靠小或diminishingeta救回。Rescalefi/N使L1/D1=1/D0≤1仍同polar轨迹，gap降1/N²而非uniformpositive常数。这是∀固定β∃问题，不是每个β对每个模型都失败/β随训练必须改变/降低LR永远无效，也非quantizedNS实装定理。

实验MLPtanh/MNIST exactpolar与ResNet18/GPT2 NS，fixedbatches作为components；RR/SO相对WR局部收益但ResNet SO/IG后期更差，IG排序依赖。T2 median3seed，IG1次非CI；图range非置信区间。MNIST变batch/N同时改变每step计算与梯度组成，fixed20kupdates不等sample预算，不采“onlyN”唯一因果。β/LRgrid试验有限训练loss非测试质量/通用recipe。

GPT2small为74matrix124.4M全部Muon含embedding，移linearbias/LNaffine、拆QKV，非标准原GPT2/混合AdamW基线。300Mtrain/5Mval，1024nextpred固定9155batches，3epochs；初始化fixedseed，RR/SO/WR3samplingseeds/IGonce。eta用1000stepRR候选选择，trainingloss估128components；tuningβeta1epoch/512估计/单seed，未报告全域heldout收益或wall。NS5BF16与矩阵shape factor未完全等Alg1eta，数值近似误差不授理论。所有polar/NS、完整训练/择参、数据与诊断预算应计费。

Books具体owner/采用待对照，不预NC/Only；理论假设和反例范围已足标准必要，不为原ε−3headline全审A。

## Ch28具体差额/窄PRE

实际读807–851完整optimizer/parameterization总述、polar首段、equivariance论证及下一估计器交接；既有trajectory含dataorder，但未承载固定momentum与finite-sum component数量/heterogeneity共同约束，以及降LR不能普适消除的构造性失败。拟polar总述后/“逐坐标与矩阵更新…”前一段，不抄不可知常数调参recipe。

> 数据次序还会改变矩阵归一化更新所需的时间平滑，而不只是让同一批样本换个位置：每epoch不放回地遍历有限组components时，momentum保留的是跨component、跨epoch的方向历史。[一项exact-polar分析](https://arxiv.org/html/2611.18124v1#S3)在component光滑和梯度增长条件下给出problem-dependent momentum与步长的平均stationarity界；其复杂度中的ε阶不是与SGD同计算费用，更不是有限Newton–Schulz实现自动继承的保证。更重要的是，任给固定β小于一，存在足够多components的光滑凸构造，使所有遍历次序在规定的epoch内恒定小步长下仍离驻点有正距离，连一类逐epoch递减步长也不能补救；这不表示该β对每个训练问题都失败。应将component划分/采样顺序、跨epoch buffer、β与步长共同保存，诊断平台期时区分噪声、方向历史和数值近似，不只反复降低学习率；改变batch又会改变梯度组成与处理样本数。全部调参、矩阵归一化和独立任务回归均计费；理论前提或验证未闭时保留已调Muon/AdamW与原采样流程，不由较大β、较低训练loss或渐近阶批准普遍收敛和净提速。<!-- source-family:SF-2026-ARXIV-2611-18124 -->

本人note拟：`SF-2026-ARXIV-2611-18124` — Daily2026-11-17；exact-v1§2–5/C/D3及B完整失败证明，2+1+3=6。仅finite-sum次序/跨epoch动量与固定β构造边界差额深入，正面定理只假设/statement不冒全A证明；保∀β∃问题、epoch内恒步长/降步类、rescalegap1/N²、NS/BF16另域与N/batch预算混因，不授真实LLM通用调参/收敛或净速。未核代码/复现；PRE/SAVE/selfread/同soleactualPOST仅后到真实层，不预I。
