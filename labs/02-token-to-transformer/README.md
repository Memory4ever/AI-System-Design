# Lab 02 — Token to Transformer

**同一个前缀，怎样确认 Decoder 只读取可见信息？** 固定窗口便宜，但两个后缀相同的查询可能要取不同的远端值。用一份全序列参考输出，给后续 KV 解码提供逐位置判据。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `MODEL-TOKENIZER` / `MODEL-EMBEDDING` / `MODEL-POSITION-ENCODING` | Ch11～13 | 输入表示链 |
| `MODEL-SELF-ATTENTION` / `MODEL-MULTI-HEAD-ATTENTION` | Ch14～15 | 内容相关路由 |
| `MODEL-FFN` / `MODEL-TRANSFORMER-LAYER` | Ch16～17 | token-wise transformation 与 residual path |
| `MODEL-DECODER-ONLY` | Ch18 | 自回归组合 owner |

## Prerequisites

完成 [Lab 01](../01-learning-from-data/README.md)。沿用[查表任务与 R 配置](../../tasks/plan.md#共同实验)。只手写因果 attention 的关键计算，其余层可复用框架。

## A 机制验证

1. 取一对短窗口不可区分、答案不同的表，核对表级切分、词表往返、未知符号和 padding。用程序查表生成答案，核对首个答案的预测位置，仅答案和 EOS 参与 loss。
2. 固定权重和输入，对照框架参考核算 `softmax(QKᵀ/√d_head + mask)V`，接回同一 Decoder。改动未来 token，前缀输出应不变。选择注意力分数和 V 都有差异的样本，分别放开一格未来位置、去掉缩放，定位首个差异。
3. 在干净进程重载配置和权重。对齐逐层激活、梯度及全序列 logits。按 `2 × 层数 × 有效位置数 × KV 头数 × 头宽 × 元素字节` 核算单请求 KV 载荷，单列分配开销。

## Acceptance Criteria

- [ ] 有效位置输出与梯度在预设容差内，改动 padding 内容不影响有效位置。mask、scale 两种负控均触发断言。
- [ ] 恢复正确配置并重载后能复算同一前缀，按形状核对 KV 预算。初始权重只验证计算语义，任务质量留到训练后评测。

## Experiment Packs

**选做**　对比共享与展开的 KV 头、不同 FFN 或 Pre/Post-Norm，各自对齐参考。另见 [GDN / GDN-2 选择性记忆实验](runs/2026-09-03-gdn-gdn2/README.md)，其递推结果不能替代本实验的 Decoder 输出。

## Next Lab Handoff

向 [Lab 03](../03-autoregressive-runtime/README.md)、04 和 07 交付同一份配置、权重、词表、输入与掩码、逐层形状、参考 logits 和容差。
