# 03-15 具名修订核对

以 [03-14 CS Original](https://web.archive.org/web/20250314032211id_/https://arxiv.org/list/cs/new) 实际 Replacement 的精确版本链为边界，只比较下述会影响当前判断的项目，不按版本号重计。

| 条目 | 决定与必要证据 |
| --- | --- |
| #583 [MoE-Infinity v2](https://arxiv.org/html/2401.14361v2) → [v3](https://arxiv.org/html/2401.14361v3#S1) | 重要修订（独立复核通过、仅报告）：不重计 request-level tracing、预取和缓存；新增 v3 Table 1 的 DeepSeek-V2-Lite、单 A5000 24GB、PCIe4 24GB/s 对照，MoE-Infinity / vLLM 的 GPU idle 51/254 ms、Avg TPOT 155/485 ms、Tail TPOT 169/493 ms。它将预取与 cache 失配的风险落到新增模型/系统对照；不同系统均是各自完整配置，不支持归因为单个部件。§5.1 Fig.7 对 Mixtral 仍称与 BrainStorm、Mixtral-Offloading 相近，批次、显存/专家大小与预取 I/O 的反侧不能抹去。只采新对照，独立确认 Ch54/56 已有相应驻留与按需回退边界；不采通用上线倍率。 |
| #587 [Subobject v2](https://arxiv.org/html/2402.14327v2#S2) → [v3](https://arxiv.org/html/2402.14327v3#S3) | 重要修订：v2 DirectSAM 已能单次预测边界；其 §3 下游实际用 MobileSAMv2 + SeqAE。v3 的具体差额是小型边界模型与 watershed 连成覆盖整图的分区，区域池化与框/形状编码分责，另有五个内在数据集与四个下游训练集。Table 1 是 tokenizer 多进程；App. D 有细结构与最高 1.7B 限制；Fig.6 丢小 token 与随机丢 patch 不做归因。唯一 Ch23 窄段已写入、[实际 POST 通过](INDEPENDENT.md#ch23-epoc-实际写后复核)，写权释放。 |
| #613 [ClassDiffusion v1](https://arxiv.org/html/2405.17532v1) → [v2](https://arxiv.org/html/2405.17532v2#A8) | 重要修订（独立复核通过、仅报告）：语义保留损失已有；v2 §4 Table 1 新列 TIFA，App. G Table 2 加 Prospect 对照，App. H Table 3 给定 SPL 权重 0.01、1、100 的 CLIP-T 0.299/0.300/0.301 与 DINO-I 0.677/0.673/0.661，提示文本与主体相似度须分验。未采优选通用权重，也未把代理当独立组合因果。Seed 03-14 目录卡指的是家族 ID；目标榜链接 v2，v3 虽在 UTC 03-14 提交却不是该榜发布版本。 |
| #763 [DSMoE v1](https://arxiv.org/html/2502.12455v1#S4) → [v2](https://arxiv.org/html/2502.12455v2#S4) | 不重计。§4.1 与图表措辞 MLP→FFN；比过两稿 23 个表格/公式容器（去 inline citation），按顺序的正文值一致，未见分片、路由与质量/FLOPs 对照新增。 |
| #766 [MEDA v1](https://arxiv.org/html/2502.17599v1) → [v2](https://arxiv.org/html/2502.17599v2) | 不重计。比过 23 个表格/公式容器（去 inline citation）内容一致；MileBench 附录加与静态分类的区别及引用，另改基金号。没有新增分层 KV 算法、质量数字或解码代价；不把已有模型和比例算作 v2 增量。 |

作者证据已逐项复核：#587 见首批技术 PRE 与实盘 POST；#583/#613 深入通过、仅报告，#763/#766 排除通过，见[具名独立回执](INDEPENDENT_FINAL_ITEMS.md)。没有将 331 个 Replacement 全量排查；不代整日复核。

**#587 日期：**03-14 原榜精确指向 v3；[版本页](https://arxiv.org/abs/2402.14327)的提交 03-12 18:22:25Z 是 14:22:25 EDT，超过该轮 cutoff，不是公开时间。[Meta 官卡](https://ai.meta.com/research/publications/subobject-level-image-tokenization/)的 03-13 无时区，最近 04-15 归档不证首日；本次只按已实取 BJT 03-14 Replacement 定 revision 入场，不另建家族或移动既有日期。
