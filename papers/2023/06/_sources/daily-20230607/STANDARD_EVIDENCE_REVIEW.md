# 2023-06-07 Daily：标准证据独立复核

复核者：主协调，非以下证据段作者。只核北京时间 06-06、以下九项普通候选和 Ch17 已写第三方回执。不重验 Ch49/Ch24/Ch66 写后、Tutel/APA、已审核修订或整日。

| 确版 | 实际独立核查 |
| --- | --- |
| [Video-LLaMA v1](https://arxiv.org/html/2306.02858v1#S2) | §§2.1–2.2、Fig.1 视觉与音频连接器分开消费多模态表示、分别训练，音频分支借 ImageBind 共享语义坐标而非无音频预训练。作者限制主要是定性例与长视频/错误生成；没用全程部署 benchmark，Ch23 连接器已有分工。 |
| [PolyVoice v1](https://arxiv.org/html/2306.02982v1#S4.T4) | 语义单位翻译、时长及声学分别受损。Table 4 mini 比例保持为 CVSS 英西 18.3→70.8 oracle ASR-BLEU，不拿英语合成表或真实非书写语言替换；Table 7 去持续时间的 6.40→31.93 WER 是 U2S 的 ASR 代理。Ch23 已有时长和分层语义接口。 |
| [LLM-Blender v1](https://arxiv.org/html/2306.02561v1#S4) | Table 2 的 OA/Pairs/Fusion GPT-Rank 3.90/3.20/3.01 与 §§3–5 对比、融合两阶段一致。已排候选不能当真实请求答案或独立人类评分；平方或线性近似的成对阶段与再生成各需资源，Ch20 已有选集/融合分账。 |
| [InstructZero v1](https://arxiv.org/html/2306.03082v1#S4) | 方针是冻结黑箱模型，另一个模型将连续搜索向量解为指令、以任务验证样本输出衡量。与同辅助模型随机搜索及 APE 模型不同的对照分开，Table 1 各类有小差。不得从 BO 推目标模型无请求代价、无验证选偏或普适可迁移；Ch74 已覆盖。 |
| [MHA Memorization Capacity v1](https://arxiv.org/pdf/2306.02010v1#page=3) | 定理已对实际 query 的 Kruskal rank、context 的 rank、维度/头的设定作限制，Lemma 1 的 H(n−1)+1 为存在性；共享 context 上界是另一情况。§5 的数据抽样和合成扫 H、n 不控制总参数或直接证明泛化；Ch15 保持固定预算读法。 |
| [SMC Steering v1](https://arxiv.org/html/2306.03081v1#S3.F4) | 只核普通一句文本限制。Fig.4 10 次重复、K=3 比两 proposal 对同一条件目标的 log-normalizer 估计，不能当精确后验、同延迟或语义正确性；Ch20 的合法前缀与目标条件概率已有分工。 |
| [Extracting Reward Functions v1](https://arxiv.org/html/2306.01804v1#S5) | 普通模拟。原定理同噪声/初值的耦合条件与实际估计相对标势不同；图 3 的 78.12% 是峰值位置容忍下的近似，Table 1 27.75/27.84/32.36 是三环境另一比较。增加训练和采样不能称等预算或真实控制效果，仅报告。 |
| [Conditional Generation v1](https://arxiv.org/pdf/2306.01900v1#page=6) | §4 与 §5 分开接口和证据，500 图同分割代理的 Table 2 验 mIoU/FID 三组 0.28/106.90、0.23/87.68、0.31/74.74。标签、固定先验读口、反传、条件微调或拒绝的费用不合报；Ch24 已有限定，只报告。 |
| [VLM Adaptation Robustness v1](https://arxiv.org/pdf/2306.02080v1#page=6) | 干净得分与 RR 的除数不同；Table 2 GQA CLIP-BART 的新分手算为约 36.83/36.53，不能将 RR 66.92/67.47 的相反顺序解释为误差绝对量或显著性。自然线上错误率与测试扰动另验，Ch66 已覆盖。 |

补充查 [APET v1](https://arxiv.org/pdf/2306.02320v1)：图 4 是冻结基座上的增量掩码，而不是按需解冻；图 5 在分组训参大小做对照不控算力，图 7 保留极低预算的随机/全参参照。只采不同规模和预算下的受限差别。另对 [Modular Transformers v1 §3 和 Table 2](https://arxiv.org/pdf/2306.02379v1#page=7)读回固定重组与逐请求早退的不同，以及 30.3 BLEU 相同并不说明 39.25/38.94 ROUGE-L 相同；[真实 Ch17 写后回执](BOOKS_POST_EXTRA.md#ch17通过)可复用，不预签其它 Books。
