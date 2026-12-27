# 2023-06-30 Daily：首批准入独立校准

复核日期：2026-12-22（北京时间）｜复核者：06-28 作者（非 06-30 作者）｜范围：首批四项与一个代表性排除，不是整日验收。

**时间归属。** 实际重取并按榜项统计 [00:24:04Z 前一期](https://web.archive.org/web/20230629002404id_/https://arxiv.org/list/cs/new) 与 [00:47:34Z 当期](https://web.archive.org/web/20230629004734id_/https://arxiv.org/list/cs/new)（均 HTTP 200，HTML 完结）。前者仍是 06-28，后者为 06-29，New/Cross/Replace 分别为 296/45/157；New #44/#56/#289 的 ID 与下表相符。两次捕获均在北京时间 06-29 的来源窗（UTC `[06-28 16:00, 06-29 16:00)`）；它们夹住榜单切换，不是精确公布秒值，也不把论文提交时间当公开时间。两份独立下载的 SHA-256 依次为 `f23833f74140c744396875cbd30989f8b7f0efa37d9d991f09089e3d8b1eb4d5` / `c618ebac38c7117f4fef8c9c1d4a26bda764a587d7a8561917afbf61c8b70dcd`。

| 对象 | 独立读回与准入边界 |
|---|---|
| New #44 · [Exploring Fully Offloaded GPU Stream-Aware Message Passing，2306.15773v1](https://arxiv.org/pdf/2306.15773v1#page=4) | **准入。** §4.4–5.1：应用进程仍入队，GPU stream 驱动已入队的同步和数据操作，跨节点借 NIC 触发；不是 GPU 任意发起 MPI，也不是 NCCL 对照。§6.8 图 16/17：Faces 的 ST active RMA 相比传统 P2P，单节点好 61%，但八节点是传统 P2P 好 11%（按原文基线方向）。保留拓扑、触发/进度成本和相反结果。 |
| New #56 · [FLuRKA，2306.15799v1](https://arxiv.org/pdf/2306.15799v1#page=4) | **准入。** Procedure 1 先沿序列压缩 K/V，再作投影和 kernel 特征映射，先合 K/V 再乘 Q，不实例化注意力矩阵；宽度、序列长和降采样约束决定何时省算。Table 1 的 11 小时 BookCorpus 比较与 Tables 2–3 的 120k 步 WikiText-103/GLUE 是不同口径；等步 WikiText-103 的完整注意力困惑度更低。非通用加速或等质结论。 |
| New #289 · [GlobalOpinionQA，2306.16388v1](https://arxiv.org/pdf/2306.16388v1#page=5) · [Anthropic 06-29](https://www.anthropic.com/research/towards-measuring-the-representation-of-subjective-global-opinions-in-language-models) | **准入，同一家族只计一次。** §2 将模型选项概率与指定调研人口的答案分布比较，相似度是 `1 − Jensen–Shannon distance`。指定国家与翻译提示是两种不同干预；Fig. 4 的俄、汉、土三种译本未显示模型回答变得更接近对应人口。贡献是可重复描述的测量协议，不是模型代表某国或因果解释。 |
| [Google MediaPipe 端侧扩散插件，06-29](https://research.google/blog/on-device-diffusion-plugins-for-conditioned-text-to-image-generation/) | **准入端侧实现与对照，不收静态条件复用本身。** 作者明确 [T2I-Adapter](https://arxiv.org/abs/2302.08453v1) 已跨步共用纯图像条件特征；本项是约 6M 参数的轻量多尺度插件。人脸关键点对照用 5,000 张图与 SD v1.5；V100 50 步、S23 20 步不可横向当等负载；S23 的 48 ms 是插件本身，11.8 s 是带插件总生成（基础模型 11.5 s）。不能外推到其他条件或手机。 |
| [OpenAI 全球对话回顾](https://openai.com/index/insights-from-global-conversations/) | **排除，非日期错配。** 原站标 06-29，实际解析 [官方 RSS](https://openai.com/news/rss.xml) 的对应条目为 06-29 15:00 +08:00。内容是走访、意见与政策承诺；提及既有措施，没有可归因的技术机制变更或受控评估。仅为一个排除样本，不代表其他机构覆盖。 |

**交还 06-30 作者：** 可保留四项进入逐项审阅；未做完整首公开穷尽、后续候选、横向覆盖、评分、Books 判断或 §6 整日签署。
