# DisCo-CLIP：Ch36 单段差额提案

状态：历史提案，已获 [独立 PRE](DISCO_PRE_INDEPENDENT.md)与局部 ownership，实际落点见[作者写入交接](DISCO_BOOKS_SAVE.md)。本项 owner `TRAIN-DISTRIBUTED-TRAINING`。[Ch36 全批对比损失](../../../../../books/part-04-training-system/36-distributed-training.md)的放置约束为现有 Inf-CL 环式分片段之前，不动该段或其他 owner。实读相邻段：现文先给显式 collective 的时序边界，后用 Inf-CL 的分轮 log-sum-exp、tile 重算和回送梯度例解释全局目标；段末虽提回退全局聚合，尚未区分复刻全局 logit 与只物化本地行。新增段只补这个中间可选工作点。

证据：[DisCo-CLIP v1 §§3.1–4、Tables 1/3/4](https://arxiv.org/html/2304.08480v1)：所有 rank 可读取聚集的全局 embedding，两个方向本地各只持 B/N 个 anchor 行对 B 个元素的相似度；拆出远端 embedding 梯度并全归约，把合并梯度交实际特征 owner。固定全局配对和分母才谈梯度语义等价。只把 B²→B²/N 指向每 rank 每方向矩阵，仍付全 embedding 带宽/显存、归约和编码器后向。Table 4 的 64 A100 40GB / 32,768 batch，loss 子计时 61.5→12.0 ms，605.6→481.5 ms 是包含 backbone、loss、backward 且排除数据加载和 optimizer update 的作者计时总列。它不是后向专项、完整训练步，也不是与环式 Inf-CL 同机、同质量、同通讯的对照。

拟单段：当全局 embedding 能放下、但复制相似矩阵过贵时，可先保留一次全局特征聚集，只物化各 rank 自有 anchor 的相似度行，再把远端特征的梯度贡献归约回所有者。[DisCo-CLIP 的受限实现](https://arxiv.org/html/2304.08480v1)因此将每卡全局批次的相似矩阵从 `B²` 缩到 `B²/N`，但不去掉全局特征与梯度通信。配对、归一范围和反向贡献必须保持，不从代数分拆推出低精度逐位一致。该选择与沿环逐片消费、保存分母并重算 tile 不同：前者用全局特征驻留换直接读全体，后者降低驻留但要支付轮次、流式状态和重算。应在目标批次和拓扑下分计 embedding/logit 峰值、归约与全步骤；缺有界显存或梯度匹配证据时，保显式全局聚合的小批和原实现对照。两种工作点没有论文内的同机强弱对照。<!-- source-family:SF-2023-ARXIV-2304-08480 -->
