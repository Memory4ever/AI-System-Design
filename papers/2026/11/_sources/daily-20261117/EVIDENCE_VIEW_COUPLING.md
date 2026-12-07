# 2611.17751v1 — standard necessary

When Does Cross-View Consistency Matter in Multi-View Appearance Augmentation? A Controlled Study for Visuomotor Policies，exact https://arxiv.org/html/2611.17751v1 / RAW_html_17751.gz；Mon16已核。2+2+2=6：jointgenerator比较混single-view质量与coupling→state replay匹配每camera marginal/physical trajectory/actionlabel，只改joint pairing→外观平均小效应与几何同边缘反侧支持选择性一致性，而非所有跨view必须同或都可散。

实际§3–6完整与D1–3必要反证读；未全A–C/Egeneratorpilot/源代码/图像素/数据复现。qρ共享-v独立recipe单view同分布且每demo保持，混合原copy相同；ghost coupled两有/两无 vsanti恰一边有概率同，不保证可见；recolor保持objectidentity/shape，不能推广重映身份/删除。netcouplingeffect还混conflict代价和combinationdiversity收益，非纯矛盾惩罚。state逐frame恢复而不重放action，visualoffset不改physicalcollisions/labels；这是故意观察错位不是有效新真实trajectory。

C1–C8多photometricjitter改变marginal不是耦合control。C11wristonly固定10cm与C12both不是单coupling；真正geometry保持both10cm/direction50:50，用(d,d)/(d′,d′)对(d,d′)/(d′,d)，90deg方向和affectedview数匹配。primaryc同batch，fidelityL跨旧C1batch，后训14anchor+5.7pp/10_9+32.5不能回填“修正”旧baseline。OffsetTest首次10cm与mask为OOD，不等内在policy比较对应区域证明。

7task从16候选single-seed20episode筛40–90%而非随机代表，15demos各4aug+1original。DP从scratch separateResNet18/spatialsoftmax lateconcat，20kstepsbatch64/2obs16horizon8execute/10DDIM，ACT25ksteps融合/feature/head/renderer不同非隔离attention因果。896distinctpolicy，总episodes93,660含测试reuse；大多数5–7trainseed，formalACT2–5，不将episodes当独立task样本。primaryheldout一致外观setB20episodes/固定init，MCMCbinomialtask和taskseedrandomintercept+32nodeintegral的modelmarginal效应，90%CrI不等每task/新task预测界。部分观察后从早glmer/VB切MCMC，非全部prospectiveregistered。

globalcost-.64[-3.43,2.09]pp、ghost0[-2.53,2.55]、color-1.85[-4.63,.69]小平均不是普遍等价/所有task低成本；leaveoneout上界到3.30pp、单taskcolor8[-.3,16.3]。geometryc3.30[.64,6.28]90%/95%[.14,6.94]，同边缘仍有变化；不跨不同dose比较“几何一定比外观重要”，无正式cross-type差异检验。wristmask56.2pp/首次offset33.3pp说明依赖但OOD。covisbilityfeature仅descriptive/seed1少state、ratio分子分母均变，表面共同可见不证明网络逐pixel correspondence。ACTcolor2.19[-.52,5.28]与DPinteraction4.10[.36,8.52]删多task即含0/多项配置混杂，不授attention需要一致性定律。

D1明确geometry内时间戳Nov4→Nov5训练但外部archivalregistration未全，其他plan观察后/20→15demo与10→7task/ACT50k→25k；早9.7pp未达10ppgate不能用后来10.0回签；contrastvector、rerun与旧估计重构缺口保。D2ACTC1和C11完全按machine分离不可同时识别，14paired训练差1.1[-7.7,9.8]不排机器混杂；coloradjust4.2pp不同sample/estimator不并主表。D3finalexport核106inputs/hash≠重跑MCMC/全部policy再生，historicalrender像素/feature差异未决、大trainingdatasets/checkpoints未发布；8initialdivergencereruns记录缺；highcovisghost已触发未做/ACTgeometry未做。文中Nov4/Oct23为内plan不自动等正文早公开，无具名公开早稿信号，不无限搜索。

Resource：渲染所有variants、policy独立训练/sweep、calibration/统计、controller与新task真实回归都付费；没有生成器joint-vindependent同预算E2E或真机/VLA/预训backbone证据。硬件/precision/concurrency/SLO本次采用机制不依赖，必要所读段Not Disclosed，不把coupling放松变成实测成本倍率。一般选择性一致性贡献仍有效，非只新benchmark；Books待具体owner差额，不预NC/整合。

Books实际Ch26 2387–2407完整顺序模仿/R2BC→RoboVIP→human keypoint两段交接读。RoboVIP保护action/view/时间、feature不保几何已有；但没有把singleview边缘质量固定后单测jointcoupling的选择，也没区分外观配对可有限放松与几何配对仍敏感。长远差额是增强验收轴而非新增jointgenerator或完整统计recipe。唯一`MULTIMODAL-EMBODIED-VLA`，拟紧接RoboVIP完整段/marker后、人类视频没有robot action标签之前一段，不改原有边界。

逐字PRE：

> 保住动作标签，不意味着所有外观因素都必须跨相机锁成同一份，也不意味着各视图可任意独立生成。应把每个相机自身的观察质量，与同一时刻多相机之间的配对关系分开验：[受限state-replay对照](https://arxiv.org/html/2611.17751v1#S3)固定物理轨迹、action标签和逐相机扰动边缘，只改变跨视图的联合配对；所测late-fusion policy对几类外观配对变化的平均代价较小，却仍对匹配边缘下的几何反配对敏感。这支持按任务因素安排一致性约束，而非先付费把所有背景颜色绑死，或由外观近零均值批准目标位置、形状与身份错位。配对变化同时改变冲突与组合多样性，七项选定模拟任务的平均区间不是每任务、新VLA或真机等价保证；mask/feature比率也不证明policy在作真实几何对应。渲染、独立policy训练、全部组合与统计筛选和真实闭环回归均计费，原图、label、view/时间、扰动因素及其joint/marginal版本应共同保留。因素与动作依赖不清、特定任务或控制支持不足时，保更严格一致性、原真实示教与可信controller，不由更自由的外观增广签动作安全或实测净成本下降。<!-- source-family:SF-2026-ARXIV-2611-17751 -->

本人note拟：`SF-2026-ARXIV-2611-17751` — Daily2026-11-17窗Nov16，exactv1§3–6/D1–3必要，2+2+2=6；仅singleview marginal-vjointcoupling的增强验收轴差额深入。保selectedtask/平均非等价、冲突与多样性/配置机器与历史记录混杂、未做反证与全费，不授生成器净速、VLA/真机或物理安全；未核图像素/代码/复现。PRE/SAVE/fullselfread/same soleactualPOST仅后到实际层。
