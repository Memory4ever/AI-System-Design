# 2023-03-11 Daily：DSQ 窄写前独立复核

复核者：Zeno，非 03-11 日报及拟写书稿的作者。对象仅为 [DSQ 写前申请](DSQ_BOOKS_PROPOSAL.md)，未改 Ch28，未签写后或日级验收。

- **已有覆盖与实际差额。** `TRAIN-PRETRAINING` [Ch28 Activation checkpointing](../../../../../books/part-04-training-system/28-pretraining.md#activation-checkpointing-移动了什么瓶颈)已有原样保存/重算、无损编码及按对象有损保存；[Mixed precision](../../../../../books/part-04-training-system/28-pretraining.md#mixed-precision-为什么不是简单改-dtype)已有 operand、累加、写回和实际带宽各自验收，Jetfire 也已说明尺度和融合条件。真正未覆盖的是：**保留同一类供反传使用的 activation 时，它的 stash 码精度可在不同训练阶段调整，而不是为每一步重新选择重算对象。** 邻接 Ch27 的样本分布和 Ch29 的任务监督合同不变。仅准按对象有损保存段后、在线 rematerialization 前的窄插入；不另写整体量化综述和重复配方。
- **精确支持。** [v1 §3/Fig. 2](https://arxiv.org/html/2303.05295v1#S3.F2)把前向计算精度 `q0`、给反传的 activation stash `q1` 和后向操作精度分开。`q1` 可以不同于 `q0`，并在后续训练阶段切换到另一准备好的 BFP 配置；同一份已保存值的解码仍要消费与写入匹配的格式、尺度，不能在读回时补回已舍去的信息。[附录 B](https://arxiv.org/html/2303.05295v1#A2)写的是连续数轮验证 loss 平坦/上升后采用较不激进设置，不能反推停滞必由量化造成，也不能写所有训练必须单调升位或切换可自动修复此前训练质量。
- **反侧与成本。** [Table 1](https://arxiv.org/html/2303.05295v1#S4.T1)的 IWSLT2017 DE→EN 六层 Transformer，DSQ 34.81 BLEU，固定 BFP stashing 34.78，FP32 35.22；没有显示能由此判等、消除 BP 精度影响或给通用配方。附录 B/Table 4 自标 IWSLT14 DE–EN 且极窄固定配置退化，不能将两个标签的实验拼作一张同次对照。算术/DRAM R/W 是作者成本模型，而后向中间量被建模为必落 DRAM，融合时可能不落；不得把它写成墙钟、真实字节节省、部署吞吐或低比特推理。正文如保留数字，要限定到所属表；也可省略数字。必须验同目标质量的完整训练/步时、编解码与尺度转换、峰值/save lifetime、对照较高或固定精度的回退。

结论：按上述 **同一保存对象的跨训练阶段精度选择** 窄采用，写前通过。实际作者落盘后再按相邻论证、格式契约和成本边界做独立写后；本回执不覆盖别的材料或章节。
