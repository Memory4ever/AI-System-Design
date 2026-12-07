# 2611.17610v1 — standard necessary / NC proposal

More Agents, More Samples, or More Thinking? Untangling Coordination, Ensembling, and Test-Time Compute in Multi-Agent LLMs，exact https://arxiv.org/html/2611.17610v1 / RAW_html_17610.gz，Mon16本日公开。2+1+2=5标准；准入是抽取same-MAS对greedy/多sample两baseline成对差额与资源控制审计可修正协作归因，不是一般综述归纳。

作者实际§3.1–3.3核心/3.4有限模型、§4/5.1、5.3/5.6/5.7必要。个别3.4推导/5.1末table输出截断不冒全数学证明/全数格；不采未读REML精确估计、不复核原9paper所有表。本文作者是extraction/synthesis primary，不能替原研究验证具体实验；拟采用是其明确来源/比法的描述性发现，非本作者新runtime测量。

9source初5purpose选无systematicsearch、另7eligible筛4，516uniqueMASconfig/531rawrows；同一source多个model/bench/arms共用baseline，不是516独立研究。前提samebenchmark objectivegrades，exactmodels/toolpermissions/budgets不同；thinkingtoken/iteration/samplematched分开，不能合称同compute。6resource向量里money/FLOP不能未经换算混同、sample/model-forwardpass与完整generation也须原口径。本文strict/approx/unmatched/unreported是作者编码，不是原paper独立认证。

samplinggap algebra(pMAS-psample)-(pMAS-pgreedy)=pgreedy-psample本身无MAS信息，只说明baselinestrengthening，不归因coordination损害；未观测singleagent最优frontier，pairwise差额不是全最佳可达收益。318pairedcontrasts五source均负、studymean-.038（描述），onepaper180config影响大，移除后部分CatA均值反号；CatB/C类部分只samplematched/未verifiedfullbudget，不能泛“多agent在等算力必输”。成本ratio仅一个source，不拼全九生产账。

45%threshold是外paper局部现象，本文segmentedfit无break，常数wrong→right/right→wrong模型只illustration，参数未实测、不授普遍阈值。DPI只依指定Markovchannel等前提，原文相同budget“internal全思考”并未证明任意LLM的算法可实现同互信息/准确率最优，不采DPI推出MAS必不能提高；data-processing不等计算复杂度或实际policycapacity。fullhistory scaffoldKT/K²T²只是明确广播读全部历史协议，不套最近轮消息；equicorrelatedeffectiveK仅varianceidentity不保证majorityaccuracy/独立证据。

sampleN有publishedbenchmark推断、AGIEvalplaceholder100及smalln20，assumed correlations/continuitycorrection影响REML，未独核原provenance实现。统计pool不掩sourceconfound与selection，主题正例/negative都保，不采必须先exhaust无限单agentsearch的绝对工程命令。未跑PACEutility/benchmark或验证其工具groundtruth防御，全部calls/tools/history/搜索与实际wall/质量回归应计费；不是新的性能/生产SLO结果。

Books拟NC：作者实际完整读`AGENT-MULTI-AGENT` Ch82 1598–1603/1632–1656含两肩，equalbudget单CoT/selfconsistency/refinement/debate/MoA质量-token-latency-costfrontier与singleagentfallback、prompt/context同条件、totalcost-vcriticalpath分账已有明确论证。本文新的抽取证据与baseline分类强化这条判断，不需再造PACE命名段/45%门槛/重复资源表；无Books写入，待same sole核。
