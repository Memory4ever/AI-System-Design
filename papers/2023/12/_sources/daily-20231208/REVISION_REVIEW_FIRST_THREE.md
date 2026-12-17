# 2023-12-08：首组三项重要修订独立复核

复核者：主对话，非当日报告作者和初筛者。BJT 12-07；[原始来源回执](DISCOVERY.md#replace-第一组精确父子)所列父子与榜位不变。只采用新差额，不重评旧机制；未运行实现。

| 修订 | 确版增量、适用与 Books 边界 |
| --- | --- |
| #439 AlpacaFarm [v2](https://arxiv.org/pdf/2305.14387v2) → [v3 T2 / App. B.3](https://arxiv.org/html/2305.14387v3) | v3 新列 DPO 的模拟结果和有噪模拟偏好配方（β=0.1，1 epoch，batch64），v2 没有该方法对比。T2 是各自对 Davinci003 的胜率，不是 DPO 对 PPO；46.8±1.7 对 46.8±1.8 的相同均值不证明成绩等价，DPO 人评为空，PPO 人评 55.1±1.7 也不能移给 DPO。模拟标注和线上采样/更新预算不同；不从这个对照推出普遍优胜或净训练费。仅报告；Ch31/34 已分训练目标、人评、在线/离线预算。 |
| #505 Zipformer [v1 T2](https://arxiv.org/pdf/2310.11230v1#page=7) → [v2 App. A.4/T7–8](https://arxiv.org/html/2310.11230v2) | v1 多帧率和 pruned-transducer 数据已在；v2 加动态长度预算配置与 CTC、带六层 AED 的 CTC/AED 对照。以 Zipformer-M 为例 T8 encoder 对 30 秒输入均为 62.9 GFLOPs，test-clean/other WER 为 CTC 2.51/6.02、CTC/AED 2.22/4.97、transducer 2.21/4.79；T7 的训练分别是 100、50、50 epoch，动态时长包与 head 参数不同。只说测试条件中的额外路径，不指称相同端到端延迟、等计算或实际替代通用 LLM。仅报告；#310 Cross 属同家族，未重计。 |
| #539 Nash LFHF [v2 §7.2](https://arxiv.org/pdf/2312.00886v2#page=12) → [v3 式(9)](https://arxiv.org/html/2312.00886v3#S7.SS2) | v2 公式将固定 prompt 的完整分布 KL 作为已采样响应 score-function 的常乘项，而该项对自身策略采样取期望时消失；其后文字已经提到按响应估计。v3 改为与样本响应绑定的 log-ratio，基线 1/2 仍独立，不是重新提出目标。**§8.3 式(12)仍按旧样显示上下文 KL**，不能以式(9)恢复实际实现或证明实验是否重跑，也不推广新的性能结果。仅报告纠错；Ch32 已写分布层 KL 不同于逐样本 log ratio，无需改书。 |

三项仅留版本差额，不产生重复家族分数或 Books 结论。
