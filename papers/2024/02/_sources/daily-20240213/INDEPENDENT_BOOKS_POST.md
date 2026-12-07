# 2024-02-13 Books 写后独立复核

复核者：主协调者（非作者）；写入者：Lorentz。复核日期：2026-12-03（北京时间）。对照[写前回执](INDEPENDENT_BOOKS_PRE.md)及下列实际书稿和确版原件，两处通过；本回执不替代对当日报告其它候选或来源的独立复核。

- `INFER-KV-CACHE`：[Ch45 实际段落](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#全局容量上限之前先保护结构边界)位于位置/指令 span 保护之后、attention mass 的局限之前。对读 [RoCo v1 §4.2–4.3、Fig. 4](https://arxiv.org/html/2402.06262v1#S4.SS3)：高标准差条目先移出当前淘汰域，域内按实际观测均值比较；预算仍包含已保护条目，书稿单列统计与选择成本，也保留近期窗口和 FullKV 回退。扣住 Fig. 4 的 Llama2-7B-Chat、CNN/Daily Mail、0.5 压缩和 prefill-only 对照，没有把波动当命中保证或宣称 decode/线上吞吐收益。实际正文只增加这个决策分支，没有取代前后的结构约束或删除风险。
- `PLATFORM-EVALUATION-SYSTEM`：[Ch66 实际段落](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)承接二元的排序、校准与放行，转入分级长答，再回到后续固定阈值的计数规则。对读[确版 §4–5、Table 1 和附录](https://arxiv.org/html/2402.06544v1#S5)：ASQA 的 Llama2-13b 自一致/自评相关系数按表显示 48.0/18.1，而 `F1_0.8` 为 3.6/51.0，方向相反；实际书稿只取方向，不把数值当通用率。正文同时区分分布距离，明确只有单次判分时才退成点质量，并用附录明确单评的 CNN/DailyMail 切片举例，不把该条件误归所有 ASQA 标签。保留双阈值、评分者和额外生成、判分及人工费用；没有把任何读数变成放行认证。
