# 2611.18392v1 — VelServe

VelServe: Taming Decode Jitters in LLM Inference with Tail-Calibrated Scheduling；exact https://arxiv.org/html/2611.18392v1 / RAW_html_18392.gz，Mon16资格既有。2+2+2=6：mean/pooledgap与静态budget掩逐请求尾停顿→当前策略残差校准margin+remainingprefill排序，PDjoin另成coordinatedepoch→重审SLO分母、预算校准人口和join接纳，不把新名称当贡献。实际II-B/C必要、III/IV完整、B/C/H/K完整必要；A仅四Proposition statement与模型/Prop1开头，不授全证明、未D–G/I/J/L全附件/代码/复现。

每请求TTFT≤max(1s,3*t_solo(P))且自身P99TBT≤150ms，attainment分母所有arrivalwindow请求，fail/300s timeout算miss，非完成者筛选；批量交付一次gap再零。goodput90%首次跌破处插值/最高未跌只下界；alternativeSLO多为相同日志重评分，非每target重新运行。两seed/主V4三seed pooled不独立逐gapCI；13cell预定共享stall复跑规则3改。高负载90s warmup+120s arrival，trace150requests/150s，非长期生产保证。

每500iteration用最近8k Huber+offlineprior refit成本，但**margin rank读最近200k有decode残差**，不是8k tail窗口。eta=beta(1-alpha)(k+1)/meanoutput，beta.5/alpha.99/colocatedk0；window<3/eta时保Q0下限，不等有限样本置信保证。以最小batch仍不可吸收stall频率fmin，取eta+fmin的rank，故不把全部不可吸收stall清零；minbudget标不可行。高负载reference与独立decayingcutoff、向下即改/向上两轮>5%滞后；policy改变iteration人口，别的policy/offline margin不自动搬用。突发深stall校准前仍miss。经典Markov式statement需stationary marginal/reference-load等条件，非实测alpha证书；不能把meanoutput当所有长度上界。

planning decode先，feasible未缓存remainingprompt升序再late FCFS，最多6chunks；无decode用engine最大cap。Contextfree且cd≈cp才token mode，否则模型time+bisection；cachehit取engineblockhash，TTFT仍fullprompt。SRPT声明给定decode轨迹/linearcontextfree下sumTTFT/完成prefill，非真实SLO全局最优/无starvation。单requestsolo已经late排后不等取消其计分。Plugin1kPython/vLLM0.30V1，fallstock是planningerror边界，未实现核验。

单H100NVL94GB/400W，CUDA13/PyTorch2.13/vLLM0.30V1，graphs≤2304token/async/≤256requests/90%HBM。Qwen3-8B真权重YaRN128k、V2Lite真权重；V4Flash仅256expert中0–63/router切片模拟4wayEP单shard，固定output长度/生成文字不真实，非完整模型质量。MixedPoisson75%128–2k/20%8–32k/5%64–120k prompt，64–512output。Baselines同engine自实现/不同调度策略，非均官方artifact；收益2.4–2.9×/≥4.4×局部goodput不授各系统原版绝对倍率。随机权重会低估/400W功耗/graphbreakbug fixedpath属于实际环境条件，不可迁所有GPU。

H关键反侧：QwenMixed在线99.3/99.6/96.4%(.6/1/1.4rps)对offline9.4ms66.4/47.6/35.6；跨workload29.3ms99.3/83.1/91.8。移48ms到Medha100/92.2/59.2仍TTFT损，证明组合条件，不单margin因果普适。**V4Flash frozen60ms或offline staticbudget均匹配online**，价值自动选/漂移适应，非online始终优越。两组件单独≤66而组合>90局部，不授泛互补必然。

PD是完整V4Flash/一8卡RTXPRO6000PCIe节点P4/D4DP+EP/NIXL/RR/同prefillstep8seq6144token；freshservers/warmothertrace/同1200requests20min1rps。join末prompttoken使decodegraph不可replay/collective传stall，gate量joincost181–183ms；T由recentcompleted n*td/max(k(n),1) median2.15s向power2grid取4s，若join≤SD−2ms关闭；0.15s opening/0.5surgent及.25/.05slack手设。约一半stall来自TTFTurgent提前开，理论tailbudget不直接覆盖此机制。所有主系统均远低90：Vel35.1 vs15.6/14.8%，不是满足SLO goodput；TTFTp50/p99可恶化。gateablation同servers先off再on300各一window14.7→44.7无跨runvariance。只一node/split/model/engine/trace；shortpromptTTFT牺牲，极tight1.5scale略输，join本身未加速。调度/在线拟合/host/全GPU与等待费用均付，不授生产保证。

## Ch56具体差额/窄PRE

实际读Ch56指标49–62、SLOadmission100–140完整；现有slack/保守margin/在线batch估计与SLAI逐deadline分责，不承载当前policy所选iteration的残差人口反过来校准budget的闭环。拟SLAI完整评价段后/Agent重入session前一段+本人note。PDgate有限实现仅报告，不另搬一整机制或制造Ch55第二owner。

> 余量还必须跟随调度器自己制造的工作人口：先在当前策略的近期iteration上拟合计算成本，再用包含host停顿的实际残差尾部留出margin，剩余时间才分给Prefill；换了batch组成或排序，旧策略测出的margin也可能失配。[一条尾部校准分支](https://arxiv.org/html/2611.18392v1#S3)把这份预算与剩余Prefill优先组合，要求分别验每请求自身的gap尾部与首token期限，不能让大量平滑流把少数停顿流淹没。最近成本拟合、较长残差窗口与起始floor是不同状态；连最小batch也吸收不了的stall仍须计入不可行和失败，而不是由经验quantile承诺硬期限。在线校准有追赶滞后，稳定工作点的固定margin也可匹配它；过度缩batch又会损TTFT和长请求公平性。所有到达、超时、cache支持、model/engine与reference-load须绑定，profile、host采样、拟合和重排全部计费；突发尾部、窗口或净达标容量不合时，保离线保守margin、aging/原队列、较小chunk与明确拒绝或降级，不以平均迭代更快或一个单卡模拟shard批准全模型生产SLO。<!-- source-family:SF-2026-ARXIV-2611-18392 -->

本人note拟：`SF-2026-ARXIV-2611-18392` — Daily2026-11-17；exact-v1 II-B/C、III/IV、B/C/H/K必要，2+2+2=6，仅policy-conditioned residual人口校准budget差额深入。保8kfit/200krank与floor/fmin、逐请求gap/allarrivals、frozenV4匹配、PD低于90/单pair与TTFT反侧、shard非全文质量和完整成本；A只statement非全proof，不采代码/复现/通用SLO。PRE/SAVE/POST依真实后到层，不预I。
