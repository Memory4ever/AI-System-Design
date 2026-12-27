# 2023-04-19 DisCo-CLIP 写前独立复核

复核者：主协调（非提案或拟写入者）
结论：通过 Ch36 单段差额，实际写入后另核。

- 独立读取 [2304.08480v1 §§3.1–4、Table 4](https://arxiv.org/html/2304.08480v1#S5.T4)。对每 rank 的 `B/N` 个本地 anchor，只物化两种方向各自对全局 `B` 特征的相似度，保留配对与全局分母；聚集完整特征，远端特征贡献再归约给实际编码器 owner，仍需特征通信、驻留与反向。代数上的对应不等低精度逐位相同。
- Table 4 的 64×A100 40GB、batch 32,768：loss 小计 61.5→12.0 ms；605.6→481.5 ms 是包含 backbone、loss 和 backward 的作者计时总列，并非“后向总计”，也排除了数据加载和 optimizer update。建议同时修日报和提案误称，不与 Inf-CL 作为同机器同精度比较。
- 实读 [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md) 中显式 collective 边界、环式 Inf-CL 段及后续 executor 主题。将全局特征驻留/只保本地 anchor 行写在 Inf-CL 前，把跨分片的原配对与归一约束作为共同前提；当全局特征装不下，再过渡到沿环逐片读与反向重算。仅此知识 owner，不另在 Ch23 重述。
