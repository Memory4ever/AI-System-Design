# 2611.17730v1 — standard necessary

ERA: Error-Resistant Autonomous Object Navigation with Predicted Depth，exact https://arxiv.org/html/2611.17730v1 / RAW_html_17730.gz；Mon16已核。2+2+2=6标准：同preddepth序列下固化occupancy导致frontier假耗尽，revision即使改善仍需knownfree新view修图，受控失效链改变navigation终止与状态消费选择，非depth+VLM+planner组合名称。

实际§2–4/6必要、A2固定轨迹/maprule诊断、D1odometry/D2runtime；未看图像素/读全B/Cparameter或D3代码/实机复现。输入有RGB/intrinsics/pose/collision/planarpos，仿真pose是GT，realwheelodometry；“RGBonly”只是无depthsensor非无metricpose/低层反馈。DA3metricfrozen/RadioSigLIP2/SAM3无navfine-tune不等全链无训练。VGGT改用knowncameraheight恢复scale，不能当纯单图自主metricdepth。

120fixed ERA trajectories给各种map同preddepth和pose；rebuild仅近30frame近似MVPmap非原完整reconstruction。No-frontier分母为sensor有frontier的frames；enclosure另选未来64frame内可实际走远1m的21,602相关frame，不是所有部署population/独立episode。错误/真cell用同pose sensordepth判、各map自己标记的人口与过去证据共享，非completeGT occupancy。Apex强化free更新能补部分收益且代价删真实obstacle，revisable89%realretention非全真保留，45%仍无frontier不能只靠map修复。

Map用bounded signed evidence/observedflag分unknown、occupied>0；δ=E/2一两次free清旧障碍、同frameobstacle优先。Footprint历史走过处重设free/failedmotioncontactblock不可仅视觉清，依静态支持/pose和collision判据，不授动态障碍或物理safetyinvariant。Reachableknownfree里挑view不是必须frontier，rayunknowngain只是排序；goal驻留到不可达/停滞/预算到，candidateempty转三圈再判耗尽，非保证总能看见真出口。Targetscore累积但surface用最新可靠替换，保历史做不同相机位验证；多view相关不独立测量/确认proxy不等真target或无碰撞。

HM3Dv1/v2/MP3D val2000/1000/2195episodes、Stop≤1m SR/路径SPL/500steps；对照含文献别protocol，†VLFM/L3MVN/MVP同协议重测，非全榜公平一致。HM3Dv2full70.1/30.6，removefree13.9/6.4、frontieronly32.6/18.1、noverify67.6/29.9（verification同时去更新/一致性多check，不唯一多view因果）；sensorfull70.7/33.7、frontier66.2/33.9，SR/SPL取舍非全胜。两system DA3/VGGT顺序累加组件改善有支持，不授所有navruntime稳定。无独立多seedCI不称显著。

Odometry每actionGaussian距离/角误累积、初poseexact/无纠，high末均.96m/11.4°SR66.9，非任意重尾/系统bias/真实wheel稳健保证。Real11/12含3category/7初不可见；另paired6start/place base0→revision1→view6，只小型corridor/无大规模独立safety/分布回归。两A100共享服务step depth.50/perception.45/map.13/plan.41秒含queuewait，singleepisode机器人约.7s非各模块相加即E2Etail/单GPU吞吐。全部预训prior/pose、基础模型调用、map/view候选、低层controller与独立真实回归费保。

候选长期限定：预测几何是可修belief，不可撤销累计能切断补观察路径；no-frontier不直接等真实探索完成。既有occupancy更新是原理复用非作者发明，采用其foundation-depth受控反证与新view消费位置，不抹旧sensor/简单frontier合理条件。same sole R71标准通过，无SAVE。

Books实际Ch26 74–92完整取证/Monty/相机action/gain/图像目标nav两肩，以及Ch25 120–142 beliefreconcile/owner完整读。Ch25一般新观察推翻belief已有，但Ch26尚未讲preddepth错误会删除frontier→提前停止取证的自封闭路径，及在knownfree中继续取view来修图而非认真实搜尽的具体选择。唯一`MULTIMODAL-EMBODIED-VLA` Ch26，拟在2607-02417完整intent-camera段/marker后、2511-12972的“补观察之前，也可先在已估计的场景……”前单段；不搬经典occupancy全公式或重复Ch25状态总论。

逐字PRE：

> 补观察还可能是为了修正规划器自己积累的地图错误，而不只是看清目标。用基础模型预测的depth建图时，若每次障碍判断只能累加，相关几何误差会把通路封死，继而让frontier消失；此时“没有探索目标”只描述当前派生地图，不证明真实环境已搜尽。[ERA的受限对照](https://arxiv.org/html/2611.17730v1#S3)把有界占据证据与后续free-space观察相接，并允许从仍可达的已知空闲区域选择另一取景位置，让新视图有机会修正旧障碍。Unknown不能直接当free，已执行位移/碰撞反馈与预测depth也有不同权限；允许修订不是把低置信障碍一概清掉，更不是保证每次都能找到安全新视角。原方法依赖pose、尺度、静态场景与本体通行约束，保留历史走过路径亦不能对动态障碍永久签字。基础模型调用、地图/候选更新、移动与真实目标验证都付费；几何、反馈或可达支持不足时，保可信depth/较保守地图、独立controller与停止/接管，不由可重观察、少量真机成功或已知区域的路线批准探索完备和物理安全。<!-- source-family:SF-2026-ARXIV-2611-17730 -->

本人note拟：`SF-2026-ARXIV-2611-17730` — Daily2026-11-17窗Nov16，exactv1§2–4/6+A2/D1–2必要，2+2+2=6/same soleR71；仅preddepth固化地图→frontier假耗尽与knownfree重观察修图差额深入，经典occupancy为原理复用。保条件frame/真实障碍损失、GTpose/尺度、静态支持、实机小样本与全费，不授完备/物理安全；未核像素/实现复现，PRE/SAVE/fullselfread/actualPOST仅后到实际层。
