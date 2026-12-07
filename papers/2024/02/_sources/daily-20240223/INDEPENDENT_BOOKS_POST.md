# 2024-02-23 Books 写后独立复核

复核者：主协调者（非日报及两处书稿作者）。读实际段落、前后内容以及[日报 §4](../../23/README.md#4-证据与知识整合)，以[独立写前和精确版本](INDEPENDENT_SECOND.md#可采用的两个独立差额)作对照。仅此两处写后通过，不代表其余来源和候选已验收。

- [Ch48 Verification 与 Exactness](../../../../../books/part-05-inference-system/48-speculative-decoding.md#verification-可以稀疏化但-exactness-不能稀疏化)，`SF-2024-ARXIV-2402-13485`：写入位置紧接候选路径与最终目标的区分，下面继续“目标本身是 sparse”这一不同选择。[ProPD v1 §4/Fig. 5、§5/Table 2](https://arxiv.org/html/2402.13485v1#S4)支持同一 target forward 的中间 head、缩小后段候选树及完整目标下的 fallback；正文保留祖先可见和位置，不把裁掉的候选当作目标否定，不把低接受长度写成正确性损失。剪枝、重排和实际净提交速度分别验，并限制原证据为 greedy，与近并列、随机采样和不同后端的额外验收分开。
- [Ch13 从共同频谱到内容条件坐标](../../../../../books/part-02-model/13-position-encoding.md#从共同频谱到内容条件坐标)，`SF-2024-ARXIV-2402-13753`：段落在固定/已训练 RoPE 上先谈一次独立变更频率坐标的选择，再接邻段的共同训练频率。[LongRoPE v1 §§3.2–3.4、Tables 9–11](https://arxiv.org/html/2402.13753v1#S3)支持频率表和最初位置免插值分开、冻结已长训 checkpoint 再搜，短窗另表。运行时相位兼容性是工程前提，不冒充论文 cache 测量；最长 PPL 对照和短窗回归不作为通用有效长度结论，书稿明确把有效性与容量交回 Ch22。
