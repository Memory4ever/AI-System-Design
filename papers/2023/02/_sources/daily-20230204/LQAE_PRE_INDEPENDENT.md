# LQAE v1：第 23 章非作者写前复核

复核者：Laplace（非 02-04 日报及拟新增段作者）。结论：PRE 有条件通过，限 [提案](LQAE_BOOKS_PROPOSAL.md) 的一段，不签 Books POST 或日报终验。

- [Ch23 共享离散编码协议](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享离散编码协议)的 SPAE 邻段用图文表征给粗层词引入语义监督。LQAE 的增量不是另一例冻结语言码本，而是无配对的图像 codec 可用语言去噪器给重建施加约束，同时消费者效用仍可能分叉。认可在 SPAE 之后、离散化成本总结之前作替代路径，不改 SPAE 或另一章节。
- [原 v1 §3.2 和 Fig. 2](https://arxiv.org/html/2302.00902v1#S3.SS2)：学到的图像编码器通过冻结 RoBERTa 码本量化，随机掩码交冻结去噪器；**改为「把冻结去噪器在词表 logits 前的连续输出交给图像解码器重建」**，不让句式暗示 RoBERTa 自己生成像素，也不称默认配置把预测离散 token 直接交解码器。前史语言预训练与 few-shot 标签不因 codec 没用图文对而消失。
- 独查 [§5.4 / Table 3 基线与 E 行](https://arxiv.org/html/2302.00902v1#S4.T3)：BERT loss 权重 0.001→1.0 时，ImageNet 线性探针 35.60→36.90，而 miniImageNet 的 GPT-3 Davinci 两类开放式 few-shot 为 53.97→40.45。前者从 RoBERTa 中间层取特征，后者以实际带标签示例提示；不能把差分说成同任务精度，也不推无标签部署或文字可理解。建议成本明确为用到去噪或特征提取的路径另计 RoBERTa，GPT 提示另计消费者；不要求所有消费分支运行图像 decoder。

未修改 Books 或日报。实际写入后的上下文和来源锚点仍需独立 POST。
