# 2024-01-03 Daily：两处 Books 写后复核

复核者：本对话主协调者，非日报和以下两处 Books 写入者。按 [写前回执](INDEPENDENT_BOOKS_PRE.md)检查实际段落、确版及相邻段，书稿两处通过，但不代日报 §6。

- **`TRAIN-DISTRIBUTED-TRAINING` / [Ch36 Live Reconfiguration](../../../../../books/part-04-training-system/36-distributed-training.md#live-reconfiguration-需要-target-world-与显式-commit)，`SF-2024-ARXIV-2401-00134`。** 写入接在双 world 开销与 commit 回退之后，先问健康作业值得停吗，再回到 per-world 的 RNG 迁移约束。[Unicron §5.1](https://arxiv.org/html/2401.00134v1#S5.SS1)的 WAF、最低资源置零、新 WAF × 预计持稳时间减旧 WAF × 过渡时间均有落点；扣停顿只对 worker 数改变或有故障的作业，不向所有任务统一收取。区分调度决策、实际吞吐与训练质量，不替代 Ch35 checkpoint 或语义 commit；保留只恢复受影响作业的选择，不引论文倍数。
- **`INFER-SCHEDULING` / [Ch56 可消费的 SLO 预算](../../../../../books/part-05-inference-system/56-inference-scheduling.md#从静态优先级到可消费的-slo-预算)，`SF-2024-ARXIV-2401-00588`。** 紧接 DLPM 的 quota 分账，再过渡到请求自己的 TTFT/TBT。按 [VTC §4.1/Alg. 2](https://arxiv.org/html/2401.00588v1#S4.SS1)检查：新请求到达前该客户无等待请求才抬计数；取当前队列客户最小计数，队列为空才取最后离开队列的客户，running 中仍有请求不是否决。抬升不算服务；prompt 在被纳入运行批时计、生成随 token 加权计。书稿没有将 DLPM cache 折扣套入 VTC，不推广持续积压的单 worker 服务差为任意请求的尾延迟、跨副本份额或分发公平；保留可验收的本地基线。

仅核写入的机制、条件、反侧与相邻衔接，未做运行复现。剩余候选与来源复核单独收口。
