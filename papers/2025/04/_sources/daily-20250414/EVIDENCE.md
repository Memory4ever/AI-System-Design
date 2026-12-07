# 04-14 作者证据

Harvey，窗口仅北京时间 2025-04-13。此为作者审阅，不是独立复核。只采用当时固定源和该时点可归属的材料，未运行训练。

## Skywork OR1 首发受限证据

**精确版本与分工。** [首发仓 README](https://github.com/SkyworkAI/Skywork-OR1/blob/30dbe1d6db2e9092d5e4dea9545daa21fe1ffe01/README.md) 的 News、Evaluation、Training 与 [固定 Math-7B 卡](https://huggingface.co/Skywork/Skywork-OR1-Math-7B/blob/33731701b9dc7d5510effd440d5b1518be393f14/README.md) 的 Overview、Evaluation、Training Recipe 是同窗原件。固定 README 明示训练脚本后发，训练数据标 Coming Soon；卡片有数据仓链接，与 README 不能合并为「首发已给完整数据/训练配置」。后出的 [五月完整报告](https://arxiv.org/abs/2505.22312)只作家族识别，不借其 ablation 回填。两份首发布链接的 Notion 现页/网页提取仅作定位：已见目录与概要但未恢复 04-13 的完整快照； 04-13 至 04-30 的精确页面 ID CDX 无结果。这里不用未钉住的正文细节支撑命题。

**实现机制。** [固定 `EntController` L56–74](https://github.com/SkyworkAI/Skywork-OR1/blob/30dbe1d6db2e9092d5e4dea9545daa21fe1ffe01/verl/trainer/ppo/core_algos.py#L56) 的适配分支按观察量和 target 比较，每步固定幅度增或减，再限幅；达到 target 时关闭熵奖（内部系数仍可减），小于 target 时打开。[训练器 L1095 后](https://github.com/SkyworkAI/Skywork-OR1/blob/30dbe1d6db2e9092d5e4dea9545daa21fe1ffe01/verl/trainer/ppo/ray_trainer.py#L1095)把控制状态交给 actor 并重算 old logprob，[L1167](https://github.com/SkyworkAI/Skywork-OR1/blob/30dbe1d6db2e9092d5e4dea9545daa21fe1ffe01/verl/trainer/ppo/ray_trainer.py#L1167)在当前步指标取得后更新控制器供后续步使用。不是把 target 当约束来精确求解。

**观察量不等优化项。** [DP actor L203–225](https://github.com/SkyworkAI/Skywork-OR1/blob/30dbe1d6db2e9092d5e4dea9545daa21fe1ffe01/verl/workers/actor/dp_actor.py#L203) 把响应 mask 下已采 token 的 `-mean(old_log_probs)` 记录为 `actor/entropy_loss`；它是采样负对数概率，不是求和全词表的逐位置熵。只有采样/评分分布同一等条件下，它的样本期望才可解释为熵的相应平均；有限采样、温度/采样过滤或聚合口径变化不等价。真正的 [loss L263–287](https://github.com/SkyworkAI/Skywork-OR1/blob/30dbe1d6db2e9092d5e4dea9545daa21fe1ffe01/verl/workers/actor/dp_actor.py#L263)另从当前 actor 前向的词表分布求熵，按响应 mask 加权，将「系数×开关×熵」从 policy loss 减去。不要从指标名误判在对 old logprob 直接反传，也不要从代码推终局奖励或输出长度必变。其[固定配置](https://github.com/SkyworkAI/Skywork-OR1/blob/30dbe1d6db2e9092d5e4dea9545daa21fe1ffe01/verl/trainer/config/ppo_trainer.yaml#L32) `adaptive_entropy.enabled: False`，这是具名可用分支，不证明首批模型实跑默认配置、每个 backend 都用它或榜表数值可复现。

**有限评价和反侧。** [固定首发曲线](https://raw.githubusercontent.com/SkyworkAI/Skywork-OR1/30dbe1d6db2e9092d5e4dea9545daa21fe1ffe01/assets/skywork-or1-math-7b-multi-stage.png)实看横轴是训练步、AIME24 为 avg@8，阶段窗口 8K→16K→32K；同一条训练轨迹走势不能隔离阶段、题目过滤和熵控制，也不是统一 token 预算或墙钟。卡表另报 AIME24/25 为 avg@32、LiveCodeBench 为指定题期 avg@4；Math-7B 对底座 AIME24 69.8 对 55.5，但在 LiveCodeBench 的 43.6 未过同系列 7B-Preview 的 43.9，32B-Preview 的三个点也均略低于 DeepSeek-R1 对照，不沿用「全胜」描述。avg@k 是多次成功指示的平均，不是任一次成功的 pass@k，也不能单凭均值认证同题语义一致。费用要计采样、过滤、old/当前 policy 求值、熵与统计归约、长窗显存与所有重测；固定代码未披首发完整超参及控制器开闭的同预算原始比较，不采因果和训练省时结论。

**Books：仅报告。** [TRAIN-GRPO Ch33 L517](../../../../../books/part-04-training-system/33-grpo.md#L517) 已分开采样 surprisal 与总体熵，L525/L527 已把反馈时钟、测量人口、系数状态、目标与正确性分别验收。首发代码的差额是用采样代理调节完整词表熵正则、且系数增减和开关分开，不能说与 Ch33 的 PI 调节高概率 token 更新是同法；但没有启用版的隔离对照或稳定运行边界，保为历史实现反例，不改变书中长久选型。作者判 2 + 2 + 2 = 6，必要段标准审阅；没有写书或签独立。

本地临时原件 SHA-256：`sky-v1-readme.md` `f76a3a39a07c12617e39e09143580c27f015b00b85e2e138b5982aa33e5b7364`；`sky-v1-card.md` `3f06ea324abd1488dd006ae4d2fd215dd4215e802d5732dc4ec67cf4c15e9faf`；`sky-core.py` `68d341293c226830f2ac32f3f59e19286d27a437f1ed6ef3ec7d383b28a87395`；`sky-actor.py` `d10b1fb1e0af39c19b2abc4646a37a620bc7b4b3eb227fc242d697e0c7f07e2c`；`sky-trainer.py` `f7cb7440a5e823b4e7d64fde2573fac0b58ac77942f2d94cb8daf9066f159855`；`sky-curve.png` `7acb487d213549015259bd5553544b09047d7ab9bfd603dd2bb068ffe67ab6db`。
