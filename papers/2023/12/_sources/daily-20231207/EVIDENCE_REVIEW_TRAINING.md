# 2023-12-07 ASPEN 与 EDM2 独立证据复核及 Books 处置建议

复核方：主对话（非本日报作者）。仅消费已完成准入与当窗原榜，不替全日验收。

- [ASPEN v1 §§4.1–4.3、§5.1、§6.1–6.2/Figs. 8–9](https://arxiv.org/html/2312.02515v1#S4.SS1)：一次融合冻结底座的 GEMM，按照作业身份运行各低秩分支；不是先合并训练好的 adapter，也不是各作业梯度一起更新底座。按每作业长度选批减少 padding，但跨作业调度不能将训练内全量按长度排序当成免费操作，Fig.5 有收敛反侧。正文约 +20% 明确是非 padding 的有效吞吐，摘要约 +17% 不合并；同并发数平均约 53% 是 A100 上相对有重复底座基线的显存，非一般训练收益。Ch30 [多租户训练](../../../../../books/part-04-training-system/30-lora.md#多租户-fine-tuning从共享权重转向复用-backbone-执行)已有 MuxTune、ALTO、LoRAFusion 负责本次拟采用的独立 optimizer/step、冻结底座 GEMM、adapter ID/梯度、异长 padding 和隔离回退，这些是实际正文而非主题相似。建议已有覆盖，不为早期实例重写。
- [EDM2 v1 §§2–3.3/T1/Fig.4–5、App.C.5](https://arxiv.org/html/2312.02696v1#S3.SS2)：权重快照组合的拟合对象是**时间权重曲线**，再把系数应用到参数；它不是对现有参数拟合训练目标，也不从末态重建任意历史。按 8M images 步进的例子由文中给定名义 batch；附录中快照密度、存储压缩和可重建长度是有界的，不能把图四的曲线误差近似当生产结果保证。Fig.5 配置 B 与 G 关于逐张量/共用 EMA 的反侧有证；架构对照按 T1 顺序，不把整组操作改善都归给平滑。真正 owner 是 `TRAIN-CHECKPOINT` [Ch35 的同训练步权重平滑段](../../../../../books/part-04-training-system/35-checkpoint.md#weight-trajectory-extrapolation-只能产生-checkpoint-proposal)上一段，已按 EDM2 官方实现写出保源快照、目标步、曲线、系数、精度、I/O 和重新验收，不视为可恢复优化器状态。Ch24 仅为生成质量消费者；建议已有覆盖，不复制同一机制。

两项均未实跑；若合入本证据回执，只更正处置与引用，不改变材料既有日期、不改 Books。
