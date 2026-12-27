# 2023-04-01：实际 Books 写后复核

复核者：本轮主协调，非实际写入者。结论：三处实际段落和前后衔接通过，不代整日日报。对照 [写前回执](BOOKS_PRE_INDEPENDENT.md)及当前磁盘：

- [Ch24 有限画布](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#下一步也可以是一层尺度而不是下一个像素位置)的上一段先写不同去噪步移位，新增段才明确同一步共享重叠状态、减重叠 score，下一段转采样条件/尺度的另一个控制问题。留局部 FID、信息传播和并行峰值，不写一般有环精确或全局一致。标记 `SF-2023-ARXIV-2303-17076`。
- [Ch23 密集空间输出](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从主干表示到密集空间输出)保 IdleViT 当层 token 重选与 SparseViT 同阶段窗口排序的区别，分别验计算布局和速度。下一段的传感事件改变输入来源，不混成稀疏窗口同一机制。RTX A6000 backbone 范围与输出质量复验清楚。标记 `SF-2023-ARXIV-2303-17605`。
- [Ch28 数据重复](../../../../../books/part-04-training-system/28-pretraining.md#数据受限的-scaling-必须把-unique-data-与-repetition-分账)原 semantic block 未改；新增段在其后先限定记忆是如何测量的，再接固定总 token 和固定每参数 token 的规模实验区别。不把 GPT-J-6B 局部实验推成接触判定阈值或数据删除证明。标记 `SF-2023-ARXIV-2303-17557`。
