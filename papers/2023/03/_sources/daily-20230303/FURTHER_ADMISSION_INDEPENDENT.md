# 2023-03-03 Daily：后续具名项独立准入

复核人：当前对话主执行，非日报作者。只比较北京 2023-03-02 来源窗的 cs.AI 原榜具名四项与相邻版或同类早作。无候选日期变动。

- **#46 准入。** [SpeechPrompt 2022 §3](https://arxiv.org/html/2203.16773v1#S3) 已有冻结 spoken LM 与预定义 verbalizer，不能重报。[SpeechPrompt v2 的 arXiv v1 §3.2/Table 1](https://arxiv.org/html/2303.00733v1#S3.T1)将离散输出读口设为可学习映射；Lithuanian 命令列随机至学习映射 GSLM 是 93.2→95.5、pGSLM 是 90.9→79.5。不要照抄表内括号的跨列差值，也不把音素/韵律的效果归给该读口。仅采用普通分类，不取声线或原媒体。
- **#75 重要纠正准入。** [EnGCN v1 Table 4](https://arxiv.org/html/2210.07494v1#S5.T4) 的 ogbn-products 87.99±0.04% 被 [v2 Table 4](https://arxiv.org/html/2210.07494v2#S5.T4)改为 75.59±0.04%；v2 添无 SLE 的 76.35±0.06%，原先超越比较组的文本撤回。不是论文撤稿；未证改值原因或 SLE 普遍负效应。不重报训练机制。
- **#58 重要负结果准入。** [WSGAN v4 §D.1](https://arxiv.org/html/2203.12023v4#A4.SS1)的伪标签 ACGAN 基线已有；[v5 §D.1](https://arxiv.org/html/2203.12023v5#A4.SS1)确加原始弱监督投票直接调节 ACGAN／投影判别 GAN 没有收敛的记载。不把非收敛填成数值结果，不保证其他资源或配置也失败。
- **#77 排除。** [Regression as Classification v1 §5](https://arxiv.org/html/2211.05641v1#S5) 和 [v2 §5](https://arxiv.org/html/2211.05641v2#S5) 都是以一维数据、两层 ReLU 及相关优化问题比较特征支撑；v2 的变量替换细分和澄清不足以支持新的部署或选损失条件。无实质参数域改变的证据，不重收；如有改变主定理适用域的具名版本差额才重开。
