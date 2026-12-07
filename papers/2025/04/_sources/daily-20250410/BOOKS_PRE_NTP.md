# 04-10 NTP：Ch37 狭窄 PRE 候审

只申请复核，不持有 Ch37 写权；请主控先检查和其他日报的冲突。唯一 owner 为 `TRAIN-TENSOR-PARALLEL`，[Ch37 同步尾部小节](../../../../../books/part-04-training-system/37-tensor-parallel.md#扩大-scale-up-domain-会放大同步尾部)。核对时文件 SHA-256 为 `a8c68bb8ed9af5abeec5193da301012dacfd31e986ceee37e7c7c2e75afb725f`。只拟在前肩段的既有 marker 后、后肩标题前加一个自然段，不改其他位置，不加入 Notes。

**前肩原文：**

> 更大的高速互联域降低单次 collective 的平均传输成本，却不会消除不同 rank 的到达时间差；barrier 等待会把最慢路径扩散到整个 step。并行度选择因此必须把计算时间、collective service time 和 synchronization tail 分开核算。旧方案在负载均匀且通信占主导时仍合理；当专家路由、输入长度或硬件噪声扩大尾部时，继续扩域可能反而降低有效吞吐。

保留既有 `<!-- source-family: arxiv:2608.22503v1; semantic-body-binding: scale-up-synchronization-tail-tax -->`。

**完整拟段：**

故障还可能让同一个 DP job 的副本使用不同 TP degree。整组摘除简化了梯度对齐，却会丢掉故障组内仍健康的 GPU；让部分副本继续用较低 TP 时，相同 rank 号已不保证持有相同的逻辑梯度切片。[Nonuniform Tensor Parallelism v1](https://arxiv.org/html/2504.06095v1#S3.SS1)把计算布局与同步布局分开：健康副本先在本组高速域内把梯度临时重分到与低 TP 副本匹配的逻辑切片，再做跨副本归约，之后恢复原计算布局。普通 checkpoint 重分只说明能换布局，不解决每轮归约前后的搬运或同步尾部。两台 DGX-A100 的原型显示末次反传可遮蔽部分重分成本，不保证完全隐藏；32K B200 近零吞吐损失是带故障分布、batch 或机架功耗条件的仿真。部署仍须核切片身份、样本量与归约权重、临时显存和较慢副本的整步耗时；无法保 batch 或布局/功耗预算时，保留摘除并重配健康副本或恢复均匀 TP，不以健康 GPU 数量替代整步训练进度。<!-- source-family:SF-2025-ARXIV-2504-06095 -->

**后肩原文：**

`### Optical Interconnect 也有物理控制回路成本`

> 光互联的名义带宽不能直接替代训练 step time：MoE 的突发通信会触发调谐与热稳定过程，使链路在完成逻辑路由之外还承担物理控制延迟。规划并行度时要把 tuning、thermal stall、故障恢复和流量形态纳入 collective contract。跨层模拟可以揭示风险，但在真实 wafer-scale 训练验证前，只能作为 placement 的约束，不是确定的性能收益。

保留后肩既有 marker。事实与限制参 [第三批证据](BATCH3.md)；Ch36 的 collective 公共语义、Ch35 的恢复生命周期并不挪位。

## 作者 SAVE 与 POST 交接

[非作者 PRE](INDEPENDENT.md#ntp-正式证据与-ch37-窄写前复核)和主控窄授权均已到。作者实际将完整拟段逐字插到 [Ch37 第 239 行](../../../../../books/part-04-training-system/37-tensor-parallel.md#L239)，保留唯一来源标记。双肩原段、标题及已有标记已回读，双肩正文逐字节一致。

写后 SHA-256：`e13c15e4440c955538cce75bd73f42623cd4ada2c9615a73715399eee82e6296`。从写后文件反除恰好该段和它后面一个空行，SHA-256 恢复为 `a8c68bb8ed9af5abeec5193da301012dacfd31e986ceee37e7c7c2e75afb725f`。已运行该文件 `git diff --check`，无报错。请非作者实际核段、两肩及范围，再落 INDEPENDENT；当前不标整合。

[非作者实际 POST](INDEPENDENT.md#ntp-实际写后复核)已通过，写后 SHA 相同；主稿已正式投影，此处独占写权释放。
