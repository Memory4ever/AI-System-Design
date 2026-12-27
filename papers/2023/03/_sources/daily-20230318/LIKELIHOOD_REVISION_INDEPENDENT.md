# 2023-03-18 Daily：Likelihood–Utility v2 的定点修订复核

复核者：本对话协调者，非当日报告作者。只核 [v1 原 Figure 2](https://arxiv.org/html/2210.07228v1#S5.F2)、[v2 Appendix C.1](https://arxiv.org/html/2210.07228v2#A3.SS1)及 [Figure 6](https://arxiv.org/html/2210.07228v2#A2.F6)的普通 REBEL 信息抽取和 WMT14 翻译。

结论：以重要评价修订准入，不重计同家族或新增通用解码算法。v1 的图已把两种任务参考答案的 log-likelihood 设为零点；v2 对同研究增加未减去按样本参考答案 log-likelihood 的横轴作为检查。它改变了跨样本的比较标度，并未新增测试人群、人工真值或运行路径；greedy、beam、stochastic beams 的原方法不算更新。论文 §4 所示由任务 utility 评输出，不得由一次模型分数的全局排序判任务目标。只读普通任务的设置/图注，不采用同图其他领域，不推出没有归一的曲线一定同向或选择器保证。现有 Ch20 的概率/选择与 Ch66 的 task utility 已分离，本条仅报告归一化敏感性，无必要再写 Books。
