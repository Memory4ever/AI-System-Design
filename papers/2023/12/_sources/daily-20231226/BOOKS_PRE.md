# 2023-12-26 Daily：三项 Books 写前协调

本文件由日报作者根据 [分批独立证据](EVIDENCE_REVIEW.md)及 ROADMAP 唯一 owner 提交主对话协调；**不是独立写前签字或实际写入**。建议每处至多一个自然段，不建新小节。未写 Books、共享索引或 Learning State。独立证据内第四项生成 profile 仅保留日报，不开 Books 任务。

## Parrot · Ch23 · MULTIMODAL-REPRESENTATION

- 位置：[表示生产者的目标与来源](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源)，在 Web-DINO 对照之后。现有段落回答不同预训练目标怎样影响 OCR 与非 OCR 读出；这里补充训练前的筛选如何让文字重合成为高分代理，保留对比筛选作为合理基线。
- [v1 §5.1、§6.1–6.2（T2–5、F6–7）](https://arxiv.org/html/2312.14232v1#S6)只支持有限案例：图内字和配对 caption 重合可提高筛选分数，在实际训练子集里 OCR 与更广下游不总同向；含字但 CoTR=0 的子集让「只因有字」不是完整解释。建议同时验控字对照、文字读出和独立迁移切片，不能仅按有字/无字删除数据。当图像擦除和子集重权也改变真实内容分布时，不将观测升级成单因果、固定阈值或普适改善。F7 是同 LAION-2B 来源切片，DataComp 才是独立任务族。
- 建议 source-family：`SF-2023-ARXIV-2312-14232`。

## OT Attention · Ch14 · MODEL-SELF-ATTENTION

- 位置：[Mask 定义哪些边可以存在](../../../../../books/part-02-model/14-self-attention.md#mask-定义哪些边可以存在)，在 causal/padding 及合法前缀说明之后、或量化反例之前。不改现有固定形状因果检查，补的是输入比较口径如何受位置约束，而不是再推导一遍 mask。
- [v1 §3.2–3.4](https://arxiv.org/html/2312.14820v1#S3) 的一般有界支持 `W_p` 结果允许把无序输入看作概率测度；masked 的条件运输只在两边有相同位置边际时是有限比较。固定形状矩阵扰动、无位置的可变支持比较、需配平位置边际的因果比较不是同一结论，不能拿其中一个界签另一个。特殊增长下界额外依赖维度与投影约束；不在正文推广成生产误差界、任意插删或扩窗许可。
- 建议 source-family：`SF-2023-ARXIV-2312-14820`。

## Forward-Time Diffusions · Ch24 · MULTIMODAL-GENERATIVE-PARADIGMS

- 位置：[Flow Matching 基础](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#flow-matching先指定概率路径再学习移动方向)，接在条件目标与边际平均速度区分／ODE 积分说明后，与现有条件构造并列。不移动 12-02 DMD 或反向扩散的旧论证。
- [v1 §§3.1–3.2 / Eq. 8 / 附录 A](https://arxiv.org/html/2312.14589v1#S3)：先给端点耦合并混合相应扩散桥，再按当前状态对桥漂移作条件平均，得到一个前向 SDE。在该定理正则条件下，每个单时刻边际可同于桥混合，不能由此恢复路径联合律或原端点耦合。相对已有 CFM 的差额只在保留随机扩散的前向构造；学习近似漂移和有限步积分保留独立误差，不能当少步或部署保证。
- 建议 source-family：`SF-2023-ARXIV-2312-14589`。

写入前请协调 Ch23／14／24 共享 ownership；写入后需要另一位非作者核实际相邻论证、确版边界和 source-family 唯一性。

## 主对话独立写前结论

本日报非作者复取三份 v1 和三个目标正文，认可上述三个窄差额，不采用额外性能结论。Parrot §3 的 CoTR 是文字词集重合而非是否含字，§§5–6 的清洗/训练子集共同改变内容与样本选择；正文只给分层验收，不承诺擦字收益。OT §3.4 先加位置坐标再定义条件距离，Def.3.7 对不相同位置边际给无穷；已读 Ch14「固定 tensor 形状的未来依赖反例」段，写入须标该距离定义不等任意序列改写的数值误差。Forward-Time §3.2/Eq.8 将固定端点的桥按耦合混合，并按条件期望得到仅保单时刻边际的前向过程；参照 Appendix A 正则条件，正文不把该存在性结论授予近似漂移或数值积分。只允许三处短段；后续独立核实际书稿，不以本文替代签收。
