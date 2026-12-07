# 2025-04-17：Ch32 KL 估计写前交接

状态：原拟文撤回；收窄后的一段已通过新 PRE、按唯一授权写入并通过[实际独立 POST](INDEPENDENT.md#ch32-实际写后复核通过)，写位已释放。下列是逐字留档，不申请其他位置或章节。

唯一 owner `TRAIN-PPO` [Ch32，KL penalty](../../../../../books/part-04-training-system/32-ppo.md#kl-penalty-与-ppo-clipping-不是同一约束)。Ch31 的 reference-KL 行为目标保持不变，Ch33 的组更新不在改动范围。Ch32 已分 `pi_old` 比率、固定 `pi_ref`、词表求和费用；净新增是同目标值估计的非负/无偏、逐项条件化不保证全路径降方差，以及前缀占用的梯度责任。[依据与反例](EVIDENCE.md#48-better-estimation-of-the-kl-divergence8深入)：v1 Eq. 17、附录 E.2、§§4–4.1 及 §5.1/Table 1。反例不否定 IMDB 的观察结果，观察结果也不推翻反例。

本轮只读时全章 SHA-256：`a0054f57ee3604274fb7c6cd36cb4228fbae0f425f8221529875151794714b49`。唯一插入点：第 199 行以“Estimator choice 会影响 bias、variance 和计算。”结尾的段后、第 201 行 `## 完整 PPO-style loss` 前。两肩与全章其他文字不改；写前须重核 SHA、唯一位置及并发授权。新拟文仅下列一段：

> [条件 KL 估计](https://arxiv.org/html/2504.10637v1#S3.E17)从当前策略采前缀，在每个未停止位置对完整词表计算当前策略相对 reference 的条件 KL，再沿序列累加；每条估计非负，按全期望对同一有限截断的序列 KL 无偏。EOS、词表支持及截断目标必须对齐，只算 top-k 不自动保目标。条件化去掉的是单步在该前缀下的抽样波动，不能保证整条路径降方差：不同步用不同前缀，原 log-ratio 的跨步协方差可能抵消波动，固定两步且四条路径均有正概率也能反转比较。[IMDB 对照](https://arxiv.org/html/2504.10637v1#S5.SS1)观察到较低标准差，但不是通用或等算力结论。优化时还要分开给定前缀的条件 KL 导数和当前策略到达前缀的概率变化；固定样本只反传第一项不是完整的 on-policy 梯度，旧策略采样需另核支持与重要性校正，`pi_old` 不是 reference。两份全词表求值、归约和梯度均计费；目标支持、方差实测或预算不合时，保留已验的 sampled estimator 并明确采样与梯度口径。这不为 PPO 提供硬 trust region。<!-- source-family:SF-2025-ARXIV-2504-10637 -->

## 实际写后与独立 POST

上半部保留为 PRE 时的精确记录；[不同作者 PRE](INDEPENDENT.md#kl-修后证据ch32-写前与第三批准入)已通过且用户已授权唯一写位。作者已逐字插入 [Ch32 L201](../../../../../books/part-04-training-system/32-ppo.md#L201)，L199 原 sampled estimator 段和 L203 `## 完整 PPO-style loss` 不改。实际段去行尾 SHA-256 `f7c8c103726255b2683bb740f56f5d9f55f093d814cb014d5c56e129d9176b3c`，与批准段完全一致；marker 仅一次。全章写后 SHA-256 `d987347884a45e863b1727e444bdc8875bbd6b76fc837fe5aedea9c88d8d8712`；在内存去掉该段及其后空行，恢复写前 `a0054f57ee3604274fb7c6cd36cb4228fbae0f425f8221529875151794714b49`。[独立 POST](INDEPENDENT.md#ch32-实际写后复核通过)已比对上述证据与两肩，确认值估计和梯度边界，允许 #48 记整合；不代签其他项和日级验收。
