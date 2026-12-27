# 2023-05-04：Ch22 写前与前窗去重复核

复核者：本轮主协调，非报告、拟稿或实际写入者。仅签以下两项，不是整日验收。

- [Unlimiformer v1](https://arxiv.org/pdf/2305.01625v1#page=3) §2.1–2.3、式 2：以同一 encoder 末层状态空间建索引。每个 decoder 层和 head 用自己的 `W_q W_k^T` 将 query 变入索引空间，命中后才计算该 head 使用的 value。等价只指同一编码结果和完整内积，不涵盖 ANN 候选、分块编码、Top-k 后的 softmax 或 decoder-only 的因果历史。§6.3–6.4/Fig.3/Table 6 确认 WikiSum 的 TF-IDF/1,024-token 反例及 BookSum 的相应成本和范围。Ch22 原选择器保有投影后历史，后文另有跨层共享一次候选的 MemOnce；此处新机制是共享搜索空间而头/层仍各自查询。批准在 [指定小节](../../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择)加一短段，须实际写后复核。
- MTrainS：实际读取已恢复的[2023-02-07 同版机构论文 PDF](https://web.archive.org/web/20230207132618id_/https://deepblue.lib.umich.edu/bitstream/handle/2027.42/175614/hiwot_1.pdf?sequence=1&isAllowed=y) 142 页本体，第 96–97、100–101 页，对照 [arXiv v1](https://arxiv.org/pdf/2305.01515v1)。图 4.13 已呈现 model 2 从三机压到一机却不达 QPS，二机也未达；图 4.19 及相邻正文已呈现约 60%/30% 平均功率降幅却不省总训练能耗。捕获时刻只提供早于本窗的公开上界；本轮直连重取 TLS 未成功，未把 2023-01-30 的馆藏日期或 2022 年演讲读成全文公开日。原 PDF 与馆藏题名和相同案例足以排除本窗同内容，不新建候选或 Books。
