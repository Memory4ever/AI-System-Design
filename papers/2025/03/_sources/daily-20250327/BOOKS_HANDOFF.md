# 2025-03-27 Books 写前提案

以下均未写入章节；作者按 [独立必要审阅](INDEPENDENT.md#六项正式证据与-books-差额) 的精确证据拟定，只申请两处相邻文字，不改目录、相邻路线或章末记录。

## AdaptiVocab：Ch11 联合迁移

`MODEL-TOKENIZER` [Vocabulary Adaptation 是 Tokenizer 与 Checkpoint 的联合迁移](../../../../../books/part-02-model/11-tokenizer.md#vocabulary-adaptation-是-tokenizer-与-checkpoint-的联合迁移)，写前 SHA-256 `5bf7e9caee4bcae958dd7a8fdbc91f86ba2dcdd23d284d56ff8c5e7075ba7fbd`。放在「这是一种高效初始化而非 training-free transfer」的小段之后，承接恢复行为，再进「映射新embedding之后，还可在共同文本segment上蒸馏后层交互」段。现文已讲联合映射与独立 head 增量，不重复；只把进/出赋初值作为两种不同边界角色串入链路。

> 初始化也要问新 token 是被读入，还是即将被生成。假设新 ID 将旧序列 `A B` 合成一个 token：前缀中的 `A B` 已读完时，要接续其后的文本；还没读到 `A` 时，则要让输出头有机会选择整个 `A B`。[AdaptiVocab v1 §3.3](https://arxiv.org/html/2503.19693v1#S3.SS3)在输入表与输出头分别存权重时，给新输入行较大的末端 `B` 权重，给输出侧较大的首端 `A` 权重。它只是一种初始化先验，合并后只走一个模型步，不等于原来逐 token 计算；若两端共用一份权重，也不能直接给同一行写两个值。仍要用适配后的模型验证后续接续、生成新 ID 的质量和被替换项原来覆盖的语言。论文的均值/方向化比较没有隔离两端贡献；效果或兼容性不稳时，保留简单初始化或原词表。<!-- source-family:SF-2025-ARXIV-2503-19693 -->

## Overtrained：Ch28 选交付点的实验反证

`TRAIN-PRETRAINING` [Learning-rate schedule 为什么决定训练轨迹](../../../../../books/part-04-training-system/28-pretraining.md#learning-rate-schedule-为什么决定训练轨迹)，写前 SHA-256 `0d807ce21f829c69d6dde7c1fd64a3fc40986fd716cd54d5196649b56f4eff92`。保持现有 base checkpoint × SFT scale 的验收矩阵，只在它的现有段落中，「作者主要 1B–3B 实验尚未重训不同 annealing 来建立预训练因果，也不足以普遍取消 decay。」与「预训练收敛优先……」之间插入下面两句。前者是 2604.13627 的限制，后面接新 2503.19206 的反侧而不把两篇不同协议拼成因果；下一段的 weight decay 轴不动。不将“末 checkpoint 可能不最佳”再写作整节，也不保 3T 常数。

> [一组受限的终点对照](https://arxiv.org/html/2503.19206v1#S3.SS4)还显示：用不同 token 预算训练同为 30M 参数的模型，各自在终点把学习率衰减到零，再逐个按域内验证调微调学习率，某些任务仍出现适配后表现或旧分布困惑度反退。相同的最终预训练学习率只消去一个混杂项，不能解释全部原因，也不能据此设通用停止阈值。<!-- source-family:SF-2025-ARXIV-2503-19206 -->
