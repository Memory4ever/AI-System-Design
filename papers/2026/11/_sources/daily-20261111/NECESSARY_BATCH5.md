# 第五批必要证据（标准必要与Books判断已独核）

三份精确v1主文备份NECESSARY_BATCH5_RAW.json。以下三项已实际完成标准核心、关键对照与直接限制，root R53实际独核通过；不以存在RAW授证据，不重未变化的Methods。Books经R55为Σ-LeWM具体NC、Dense/Outcome与SimulationCV仅报告，实际理由见BOOKS_BATCH5与README。

## 2611.12732v1 Σ-LeWM — 标准必要完成

2+1+2=5。实际§3–6的核心Eq3–20/关键Table1–2、标准/extendedhorizon/CEMbudget/robot simulation/latentprobe及factorialablation；不扩全Appendix/代码。LeWM+multiStepforward另B/IDCL辅助，只训练期增加网络；test仍原forward CEM（300candidates/top30）。DCL去positive的persample softplus单调关系不等所有sharedparameter平均目标同一全局最优；Gaussian fixedvariance MSE/entropy upperbound与SIGReg高entropy只作MI/SInfo动机，实际weighted surrogates/有限batch不证精确SInformation最大/完整物理因果状态。

同encoder/predictor/optimrecipe但原baselines不含multiStep；单独multiStep arm与B/I、MSE/DCL factorial才支持增量。3training×5eval×50episode主要scene/pushT改善，TwoRoom/Cube/Reacher部分在noise内；15eval SD非15独立训练。Backward直接raw z退步，implementation额外E^z projection与λ有敏感性，Table2/ablation另用seeds不与Table1拼同run。CEM30→8/4/2采用限搜索iteration预算减少，不当同倍端到端墙钟/机器人deadline；本次未审核Appendix B latency，不声称论文没有latency实验，也不授7.5×实际speedup。

Gear/CubeStacking为IsaacSim，gear成功filter到约21kframes、test成功首frame作goal且排train，robotsetting λSIG=0；不是自然全任务人口/实机验证。Gear可监督线性success读出、PCA和另训GC-IDM是latent诊断，不定位唯一表示机制或全部rollout可靠；更低dimension不授可辨识物理世界。未复现。标准必要支持aux结构与有限planability比较，Books为具体NC，R55见BOOKS_BATCH5。

## 2611.12728v1 Dense/Outcome Reward — 标准必要完成

2+2+2=6。实际§3–6核心、Table1–5/主要支持与直接反侧，未遍全hyperparameter/样例/后续计划附件。三个deterministic synthetic ask-to-commit环境、手设utility/questioncost .03、exactoracle与support12；MedGemma4B-it同base/LoRA，GRPO group8，2node optimisation/vLLM rollout且envtokens mask。300训练/60test独立simulatorseed、SFT800；主要diagnostics control/credit三trainingseed，其余单seed。Main高风险只有2/60，moderate35更有信息；两case support只能0/.5/1，不能把seedcollapse当人群风险效应估计。没有真实临床数据/专家验证utility，不作患者用途或真实benefit/harm判断。

Dense credit是posterior entropy reduction加终态reward，评价仍纯utility-cost；非宣全设置policyinvariant shaping。Decoupled单model/adapter用modetoken分explore/exploit梯度与不可见latentstate边界，不等完整DREAM。复用同terminalverifier支持比较，但entropy下降不是decisionvalue；λ .1/ .2在不同task会under/overgather，不能搬固定λ或两gate当安全证书。finite support12无成功不证明policy真实support为零或所有RL必不能修复，作者Gate2是采样筛选，不授不可能性定理。

Outcomecontrol overall .285优base .251同时highvalue .098低base .160；dense .313和moderate support .67有局部改善但三seed区间重叠，高risk .5只是保同一case。Decoupled step40是同heldout后选的乐观值；finalstep60 highvalue回.158/support.5，questions5仍超oracle3.9，不能宣持续高risk胜出。Titrationλ.1接近oraclegathering但overall低base；Refillwarmup后RL aggregate升、highvalue/实际信息下降，support12仍1可来自under-gathering。BiasedSFT 200cases/14highrisk，30%coverage保留动作可采样却两repair方法都让support/benign退；不据此宣所有SFT/RL regime或真实临床结论。只保“终态均分/采样成功存在不认证可靠gather-commit程序”的具名训练反侧。未复现/未核代码，标准证据已足，Books仅报告，R55见BOOKS_BATCH5。

## 2611.12643v1 Simulation Control Variates — 标准必要完成

2+1+2=5。实际§3–6/8及理论Eq2–4/Thm4.1的必要条件、Alg1、主要Fig1–3和直接限制，不遍全附件/代码。real与sim MDP仅transition不同，state/action/reward/初态/discount相同；在真实(s,a)重置sim取K独立nextstates，加独立simdataset并以stateaction ratio作CV补偿。不是直接无偏使用任何sim目标，定理固定theta/冻结target V^T、真实densityratio w和独立样本；需w存在/二阶量有限。只降低stateaction间梯度variation，独立real transition noise项不能由sim取消；理想gradientλ*不等实现用losscovariance/EMA的λ估计。

实现classifier估wψ，mask=wψ<βw（精确MathML直接核）；“unbiased”与mask variance界只在truew/相应条件下，不能让learnedratio+同data拟合自动继承。本批CV RAW曾将含literal<的alttext在stripHTML时吞掉，已定位为extractor问题：先escape alt再strip/最终unescape，并以本式正控重抽；这不是原论文无公式，未据坏文本下判断。CV减项若overfit会负/不稳，mask/实际样本支持是必要约束，不补未披guard。

Online SAC改softBellman，offline CQL须已知behaviorpolicy/足overlap；sim远多会稀释保守reg所以两域分开regularize。所有“real”实测仍是另一MuJoCo参数配置，不是physicalrobot；Humanoid Qerror由10rollout MC估计再range归一并非精确groundtruth，policyeval/部分online/offline10seed，ODRL图5seed，不混统一seed数。最少realbudget时naiveReg更好，CV在约2K后超过并plateau更低；10×updates/realinteraction另加sim计算，不能当同算力更省。offline平均最后50k/200ksteps非独立最优stop，不声称普遍提升/硬件SLO。关键限制是fullstate reset，POMDP不能直接用，本方法只改critic evaluation非已证actorgradient新算法。未复现，标准支持理想CV资格和局部估计收益已足，Books仅报告，R55见BOOKS_BATCH5。

## 当前普通停点

本三实际标准必要与R53独核完成，Books R55处置完成；未核artifact/复现。source RAW的<字符修复只恢复同精确版本原文，不扩大Methods/版本范围。尚余263普通必要不冒终态。
