# 2025-03-13 Daily：具名 Replacement

北京时间 03-12；序号来自当日 CS 原榜。以下为作者同步后的处置；五项排除的独立依据见[具名修订回执](INDEPENDENT.md#具名修订和一处机构排除)，不作日级结论。

| 榜位、原件 | 正文／证据差额及处置 |
| --- | --- |
| #786 Cut Your Losses [v1](https://arxiv.org/html/2411.09009v1) → [v2](https://arxiv.org/html/2411.09009v2) | 重要修订 / 不重复评分。§5.3 新增预训练反例：过滤 classifier gradient 使罕见／未见词缺少更新，加上低精度归约失准；FullC 与 Kahan 恢复所测 PPL，但 Table 1 局部 backward 更慢。原融合 LSE、训练损失结果不是本日报告的重新首发。 |
| #831 SCBench [v1](https://arxiv.org/html/2412.10319v1) → [v2](https://arxiv.org/html/2412.10319v2) | 不纳入：两版 §3 已是 12 任务、931 sessions / 4,853 queries，多轮均用正确历史；Table 2/4/5/6/10 的单元格一致。Table 1 增列 NSA/MoBA，但无两法的匹配性能行；HashHop 与注意力图内容未变，仅移位，Tri-shape 也不是新证据。 |
| #866 MambaQuant [v2](https://arxiv.org/html/2501.13484v2) → [v3](https://arxiv.org/html/2501.13484v3) | 不纳入：两处正文改动在相关工作（Mamba 架构与 PTQ 引用），量化配置、性能表无实质新增。 |
| #896 FR-Spec [v1](https://arxiv.org/html/2502.14856v1) → [v2](https://arxiv.org/html/2502.14856v2) | 不纳入：主体及结果表相同，摘要补会议／代码指向，不把旧的词表裁剪、接受和加速数当新。 |
| #920 (How) State [v1](https://arxiv.org/html/2503.02854v1) → [v2](https://arxiv.org/html/2503.02854v2) | 不纳入：v1 附录 Fig. 14 与 v2 正文 Fig. 6 是同一训练曲线文件；§5.1 将已有证据前移，未增加原机制或改变对 Ch5 选择边界的反证。旧日报及 Ch5 不变。 |
| #951 Silent Hazards [v1 PDF](https://arxiv.org/pdf/2503.06794v1#page=6) → [v2 PDF](https://arxiv.org/pdf/2503.06794v2#page=6) | 不重复纳入，保纠错：Table 1 的 LOFI VQAv2 / TextVQA 绝对准确率不变，只改归一保留率。β=6 两处 98.6% → 97.57% / 97.17%，β=4 两处 98.1% → 96.99% / 96.8%，β=2 两处 97.74% → 95.35% / 95.86%；不是新运行。Table 2–4 的图逐字节相同；一致性的文字定义与印式方向仍冲突，不采为正面证据。 |
