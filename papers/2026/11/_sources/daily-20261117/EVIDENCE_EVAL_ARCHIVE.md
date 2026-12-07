# 2611.17632v1 — standard necessary

Generated Evaluation Suites as Diversity-Driven Search for Real Agent Regressions，exact https://arxiv.org/html/2611.17632v1 / RAW_html_17632.gz；已核Mon16公开。2+2+2=6标准：具体tool缺失全局passrate反号与trace足迹/门槛分母，足以改变仅报告平均回归率的选择，不以新生成benchmark名称准入。

作者实际完整§2–6及AppB grader/AppG配置必要。生成器按30requirements×3kinds=90scenario/8personas；airline90全跑、retail seeded50，S1手写airline50/retail48，S2 size匹配20draw。基线/每mutation每scenario仅一rollout；pairedbootstrap2000按scenario取样，不能覆盖rollout噪声/各draw当独立trial。7mutation各只有一个实例，retail只有T1/O1后验增验，不泛各operator。Agent/user/judge同gpt5.6luna共盲点、generator5.6terra，defaulttemperature/reasoningnone，2026Aug29 harnessv1.0.1fc0055d；实验日期不是正文首次公开证据。

预设检测Δ>θ=.10且CI不含0；.05/.15敏感度预设但scopedscore/gradingviews/两ablation均posthoc。b/N ceiling只约束“tracedfootprint内baselinepass全转fail”贡献，依trace完整与受影响集不外溢；不是wholeΔ无条件上界。O1 trace0仍显著、T2 readtool不在grade无足迹，正说明coverage描述不完整，不称反驳条件bound。C1 coverage51/90/ceil.49仍不检出，高coverage非充分；θ下调受限数变，.10不是科学常数。

移除canceltool确实杀死baseline3/3 airline与6/6 retail，但offtargetdrift使总pass25→27/50及20→21/48，非均值可靠认证无回归。事后scopedairlineS1 Δ.43而三重重跑baseline仅3/21/mutant0，Δ缩到.14；不照录初次大effect为稳定收益。R1删rule局部显著改善源自baseline过拒，测到变化不总是退化。O1 programmaticterminal可由不作为达成，judge看transcript才检，judge本身κ.21/75%agreement非groundtruth。488dualgraded来自61scenario×8config相关，不是488独立场景。

scenario-kind size30对照探索性O1大多驱动，requirementcomposition仍变、persona数量与子集大小混杂非唯一diversity因果。未来behavioraldescriptor/clusteroccupancy仅提议未实验，occupancyshift只能提示何处grade不等回归；不能因“archive”把未验新检测器当实现。全生成2.31美元+airline3.17/1120conversation+retail1.54/300为作者实验价，不等完整人审/seed搜索/生产成本，singlemodel/2domains限制保。未核代码/所有C–F表或复现，不默认所有附录。

拟采用有限命题：回归切片须由具名mutation/真实affectedpath确定，整体均值可因离靶修复/噪声翻转；coverageceiling是baseline/trace/评分门槛联合条件，不是任何行为的硬界。same sole R51 Source通过。

Books拟NC，作者实际`PLATFORM-EVALUATION-SYSTEM` Ch66 2336–2384完整Agentregression链、1278–1293完整接口/mutationoracle段、7436–7455完整逐settingcorrect→wrong/wrong→correct及jointartifact两肩、106–117人口/条件分母读。实际承载不是泛“平均有害”：requirement→test/code revision绑定，breaking/stale/missing分类与coverage/mutationdetection分别报告；workflowtrace产生assertion、覆盖/非确定性决定重复，保存claimlevel结果非聚合passrate，保randomaudit与criticalpath。逐item双向errortransition明确分开离靶改善与原正确被破坏；mutationkill只覆盖所生成变体、不能证明需求完整。足以承载本文核心选择：先认affectedpath/coverage与repeat，再分项判断回归，非直接采wholemean。b/N是本pilot的baseline+trace+θ条件诊断实例，不声称现书已载精确ceiling或已实现behavioraldescriptor；后者本文本未验，不制造新算法gap。保本次有限反例/重跑缩效应于报告，无Books写入，待same sole具体处分核。
