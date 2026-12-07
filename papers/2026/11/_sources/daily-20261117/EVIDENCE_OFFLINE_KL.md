# 2611.17603v1 — standard necessary, Books pending

Offline KL-Regularized Reinforcement Learning with Stochastic Transitions，exact https://arxiv.org/html/2611.17603v1 / RAW_html_17603.gz，Mon16本日公开。2+2+2=6标准；准入因stochastic/reset reference-data coverage与fixeddesign不同的样本/plug-in可行性边界，非把一般理论映射章节即可。

作者实际§3–4完整、§6覆盖/§7主要bound及§8counterexample、10.1limits必要。未遍历A–G证明、不称全文定理逐行认证；采用命题限定到正文具体假设/显式反例与proofoutline，若Books只采用coverage边界再局部核对应证明，不全proof默认深。

有限discountedMDP、reward[0,1]、gamma≥.5/H=(1-gamma)^-1、reference每action正、β>0，目标是KL-regularizedsuboptimality非rawreward最优或LLM开放轨迹。D1 μ独立P/r的iid transition tuples；D2 referencepolicy rollout带独立1-gamma reset，n计transitions非episodes；D2' iid occupancy labels带P信息与D2不同。coverage针对regularizedopt d*/μ，positiveπref不等有限样本可达保证。setcoverage/uncoveredmass单列，不能忽略rarepairs项。

PSVI empmodel subtractpessimisticpenalty、clip[0,H]、unseenQ0，Bernstein max(4σsqrt(iota/n),16Hiota/n)的floor支撑monotone/contraction，不把常见additivevariancebound也说必contract。algorithm表述不等已实现LLM训练。正文H4一般温度/H3 β≥1.4H，smallβ要burnin/epsilon≲β与大常数，不能写通用H3；referenceD2上界用even/odd segments计数/约quarterdata，不套wholetrajectorycorrelatedsamples iid界。

§6 stochastic killedpath coverage Pref(E)≥exp(-2.75H/β)P*(E)^(1+6H/β)，不是uniformpathlikelihoodratio常数。deterministicfixedH有exp(H/β)比界，但discounted即便one-state deterministicloop也可沿N次rewardaction比(2p)^N无界；finite state occupancy cap另为exp((2Sr-1)H/β)，勿把pathunbounded当fixedfiniteoccupancy无界。高βstochasticchain可需powerloss，其构造与K随epsilon增长条件保。§7 lowerbound是family/minimax预期损失及具体epsilon/K/beta条件，不是每instance实际费用；upper与lower exponent常数不match。

§8 explicitthree-state manyrareactions family m=ceil(n/H)、smallβ条件下，rareaction常只有一次好运样本使empplugin赋大Q，CΣ≤6仍SubOpt≥.09γH，说明有限coverage/smallKL并不自动验证naiveplugin；m随n增长不是fixedK下不一致性证明，PSVI上界去0仅各自条件。未采未读§9模拟精确倍率。limits明说模拟规模bounds比直接returnreference还松、powerprice显著需极高精度、wholeD2 loose；不将asymptotics当实用配置或真实LLM收益。无hardware训练/productionSLO结果，math非适用未披项，未复现代码/数值。

Books拟Only：保本篇有限MDP的样本率/数据模型边界与罕见好运plug-in反例，不把它们改写成RLHF实际温度/采样配方。界常数本身超过直接用reference的loss，H3适用强β或burnin，额外power对具体语言生成/神经近似与非reset交互尚无转移证据；在本报告准确保数学条件，比为常数/渐近率建立独立Books公式链更合适。不用“有限MDP所以范围N”删贡献，也不借一般support风险签NC包含新定理；若后续真实消费到state访问覆盖/离线估计器设计时，再按该具体采用命题核对应证明进入已有训练owner，不以假设未来需求阻本日。无需为了仅报告标准结论全读proof，不写Books；待sole此处分核。
