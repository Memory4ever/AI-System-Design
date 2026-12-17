# 2023-12-09 Daily：三个替换事件的独立确版

复核者：主对话，非本日报作者。发布日取 [12-08 BJT 的真实 Replace 榜和版本配对](FOLLOWUP_3.md#replacements-第二组定点父子版)，不从 abs 的提交时刻倒推，不重复给家族评分。未重跑任何模型、实现或训练。

| 事件 | 原件、增量与建议处置 |
| --- | --- |
| R523 低秩 Transformer v1→v2 | [v1 主文](https://arxiv.org/html/2307.14023v1)已有低秩 contextual mapping 和连续置换等变函数逼近；有前置 FFN 量化等条件。新增 [v2 §5 Eq.20/Fig.1](https://arxiv.org/html/2307.14023v2#S5)为 CoNLL-2003 token 分类训练曲线，batch 32、1/3/6 层、单头维度 1、Q 与 V 共享向量且无 LayerNorm。1 层在 400 epoch 上升慢于更深者，另训到 800 epoch 的训练准确率为 0.9872。支持表达存在性与优化效率分开；没有测试泛化、LLM 训练预算或通用的最小深度证明。精确训练预算不可跨不同深度按 epoch 当作等墙钟。建议重要修订、深入、仅报告，Ch4/Ch6 不重写理论。 |
| R551 Auto-J v1→v2 | [版本说明明确为 Table 1 勘误](https://arxiv.org/abs/2310.05470v2)，[v1 T1](https://arxiv.org/html/2310.05470v1#S3.T1)→[v2 T1](https://arxiv.org/html/2310.05470v2#S3.T1) 改多行分组，Auto-J 的 Code 59.2→47.5、总体 54.8→55.0，GPT-4 总体 61.9→62.3；例如 Claude-2 Code 41.7→42.5、总体 42.4→42.6。§5.1 是 58×24=1392 个带人工标签的回复对、含平局，衡量 agreement；未见重新训练或改协议，v2 §6.4 的消融段仍引 54.8，保冲突，不强行更新为新的显著性判断。建议重要勘误、深入、仅报告；Ch66 的分组协议与整体可靠性不变。 |
| R561 SILC v1→v2 | [v1 §§3–4](https://arxiv.org/html/2310.13355v1#S3)已有全局图文对齐、EMA 局部蒸馏与检测之外的评价。新增 [v2 §§4.5–4.6 / Tables 4–5](https://arxiv.org/html/2310.13355v2#S4.SS5)用固定 OWLv2 配方把 VLM 替为 SILC 后，以 WebLI N-grams 伪框训练；SILC-S* 对 SigLIP 的 COCO / LVIS all / LVIS rare AP 是 42.7/34.2/32.4 对 40.9/32.8/30.4。zero-shot 仅是未在 COCO/LVIS 微调，不能解读为没用框监督；LiT-Decoder 是另一个冻结视觉主干、训练解码器的对照，不能合并成同一模型或成本成绩。保留更换读出仍需训练，不能据局部 AP 宣告普遍定位。建议重要修订、深入、仅报告，Ch23 已区分视觉表示与输出读出职责。 |
