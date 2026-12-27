# 2023-07-22：Ch23 写前独立复核

复核者：主协调（非 07-22 报告作者）。审 [作者提案](BOOKS_DECISIONS_DRAFT.md)、精确 [Meta-Transformer v1 §§3.2–3.4](https://arxiv.org/html/2307.10802v1#S3.SS2) 和 [§4.2 Table 3](https://arxiv.org/html/2307.10802v1#S4.SS2)，对照 [Ch23 前后正文](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示演进从专用特征到统一协议)。

通过一处写前校准。现文开头区分了 tensor shape、组件组合、连接器与共同训练；后面有部分共享的模态 loader 和训练期语义桥。此处只补「入口/任务头不共享，复用的是感知骨干权重，和直接学习跨模态语义对应是两件事」这一中间选择，不能把同一 encoder 恰好支持多路输入时的权重复用写成多路同时互读。精确 B16 的 SST-2 冻结结果 54.6%，tuned 为 81.3%。原模型表的预训练标的是图像语料，正文另用 CLIP 文本 tokenizer，不写成完全没有任何既有配对监督或改变一个变量的因果证明。交付时必须分别测各任务与跨模态指代；不要擅自保证速度或资源站。

窄授权：仅在共享设计总述后、阶段一 anchor 前修改一段，邻接专用模型和 connector 不变。写前 SHA-256 `aa4f158ea1c6d319f45f3590fd22d0e53fe78c48eaf015d45a2dd41b21522d00`；如与此处同写则先报精确范围。写后留给非作者实际检查。Outlines v2 的语法状态差额不改已覆盖的 Ch51。
