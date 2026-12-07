# 2024-02-10 Daily：首批 Books 实际写后复核

复核者：主对话，非三段作者。2026-12-03 北京时间。按[独立写前](INDEPENDENT_EVIDENCE_FIRST.md)逐段对照[作者实际保存位置](BOOKS_SAVE.md)、精确出处和实际上下段；三段通过。不代表补充批、日级或实验复现。

- `MULTIMODAL-WORLD-MODELS` [Ch25 Imagined rollout](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout)：实际接在 MPC 与 actor 两种消费后、WATO 优化解敏感性之前。依 [AWM v1 §§2–5/App. F](https://arxiv.org/html/2402.05290v1#S4.SS2)，区别预测器不读前一预测状态与策略仍逐次读取并选动作，是训练计算图的差别，没有取消闭环因果或把上界当真环境梯度保证。正文维持动作历史/模型误差/训练费用和短展开、可信规划或真实观测回退；未搬入速度或真机控制结论。
- `MULTIMODAL-WORLD-MODELS` [Ch25 Planning](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#planning怎样消费-imagined-rollout)：实际以 DreamFormer 的位置压缩接到“观察内仍保多个 token”的选择，再交回对象 slots。核 [POP v1 §2.3](https://arxiv.org/html/2402.05643v1#S2.SS3)预测槽不成为实际历史，独立更新只消费结果和动作；[§3.2](https://arxiv.org/html/2402.05643v1#S3.SS2)的训练与想象成本反侧保留。不宣称跨步并行、同联合分布、物理可达或线上时延，保顺序和短可信展开作对照。
- `TRAIN-DPO` [Ch34 KL-constrained 最优策略](../../../../../books/part-04-training-system/34-dpo.md#kl-constrained-最优策略)：实际接有限策略族的全局解反例，再过渡到 Bradley–Terry。核 [GPO v1 §4.1–4.2/Eq. 8](https://arxiv.org/html/2402.05749v1#S4.SS2)，正曲率与 margin 的局部条件、逐回答 log-ratio 和按当前策略取每样本梯度期望均已明示，也不计算移动采样下平方期望的全梯度。共同最小点不是训练路径相同；正文继续要求实际重采样测漂移与质量，不替代 Ch31 的在线目标。

三段未引入新节点或跨 owner 技巧索引，保护原来有效的对照路径。可以将三项在 §3–4 改为实际整合；其他材料仍按独立回执分别走证据和 Books。
