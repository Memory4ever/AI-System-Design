# 2611.17529v1 — standard necessary

Learning Latent Goal Costs for Visual World-Model Planning with an Expanding Curriculum，exact https://arxiv.org/html/2611.17529v1 / RAW_html_17529.gz，Mon16本日公开。2+1+2=5标准。准入链：视觉latent MSE未必按绕障进度排序 → 冻encoder/dynamics只适配goalcost并以扩起点课程取弱序监督 → 区分预测表示与planner目标读出，不是新导航场景涨分。

作者实际§III–VI完整必要；HTML若干dataset/appendix链接显示回同题、详细失败pair匹配未展开，不声称完整可执行训练recipe，不因未采用的细节默认PDF全读。IJEPA ViTH14冻结、worldmodel actionconditioned latent/proprioception预测保持原输入，sharedresidualMLP64bottleneck identityinit只作用于candidate/goal两边，CEM选terminalcost执行首action再重观测。DINOv2只用于rawcost ordering热图诊断，不是同adapter跨encoder复现。

训练起点按goal中心squareband扩，成功轨迹后观测当较好弱label、近位置回环删掉/静止观察剔除，失败pair按现cost与成功route匹配；排序不是geodesic真值/成功路单调保证，loopfilter需位置信息、goal成功oracle/可生成goal邻域starts不能被“无专家”消去。冻结adapter在collection后fit/cumulativereplay，各轮policy分布变。不采用未披露失败pair细则或m等完整recipe。

同encoder/worldmodel/CEM/startgoal/plannerseed/100simsteps配对，每环境50case/10heldoutgoals，非50独立训练seed。DotWall27→49/50，PointMaze41→48/50，后者local25全过、detour16→23/25；子集重叠不累加。6121/5721 collection与632episodes是不同训练人口，非heldout性能。四unseenlayout×4goal16case各688renderpositions仅latentcost geometry/mapordering71.9→85.8、uphill39.2→15.6，不是未见layout闭环成功或16×688独立试验。未做多trainseedCI，缺直接移除curriculum/失败pair等control，不能全收益唯一归课程。

主结果把goalcost与dyn预测误差分开：渲染真实位置costmap不经过worldmodelrollout，可诊断目标景观；改善排名仍不证真实通行/物理安全。二维toyreset/有限layout、goal成功信号与快速扩starts高维成本增长，§VI承认curseofdimension/弱pair及selfcost反馈。未核代码/图像素/复现；hardware/precision/CEM具体budget/全训练与端到端latency在采用证据NotDisclosed，不宣净提速/世界模型通用规划。

Books拟NC：作者完整实读`MULTIMODAL-WORLD-MODELS` Ch25 290–314及直接两侧，现有goalcomparison-v-transitionprediction分责段不让同latent强兼两职、typedconfiguration terminalcost与dynamicsfiber、遗漏变量/漂亮距离可错计划，后续保真实reset/反事实support与短horizon。本文仅costadapter训练实例与二维局部验证，不要求把弱ranking课程写统一规则；可采用核心选择（冻结dyn、修goal读口而非盲拉longrollout）已由该具体链承载，非声称现书含这套adapter/配方。不写Books，待same sole实际标准/NC。
