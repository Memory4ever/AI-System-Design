# 2023-05-06：BranchNorm 窄写前复核

复核者：本轮主协调，非日报或书稿拟写者。独立读取 [exact v1 §3.2/Eqs. 7–8/Table 1](https://arxiv.org/html/2305.02790v1#S3.SS2)、§4.1–4.3、§5.1 与 [Ch17 现有 Post-Norm 段](../../../../../books/part-02-model/17-transformer-layer.md#从-pre-norm-到可控-post-norm问题不只在-norm-的位置)。当前稿写 Keel 控 carry、ResiDual 另设累积状态、方差机制改变训练目标。本材料增加的是 `LN(x+α_t F(x))` 中 `α_t=min(1,t/T)` 只随训练步打开变换支路，达到 1 接回普通 Post-Norm；并非改学习率、提前停止梯度或随输入门控。WMT17 En-De 的 50L–50L 重实现 DeepNorm/作者 BranchNorm 为 29.7/30.7 BLEU，只支持该训练方案，不证明所有深度、硬件配置或现代 decoder-only 同向。若采用，只在 Keel 与 ResiDual 之间写短段，保进度状态、配方绑定、未证净成本与失配回退；实际写入另做非作者核对。不代整日。
