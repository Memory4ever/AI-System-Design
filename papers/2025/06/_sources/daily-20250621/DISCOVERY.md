# 2025-06-21 Daily：定点发现

窗口为北京时间 2025-06-20，UTC [2025-06-19T16:00Z, 2025-06-20T16:00Z)，不借旧周报反推。

## arXiv

[arXiv 2025-06-17 官方假日公告](https://blog.arxiv.org/2025/06/17/attention-authors-temporary-changes-to-announcement-schedule-due-to-upcoming-holidays/)（[同一发布者的 API 原帖](https://blog.arxiv.org/wp-json/wp/v2/posts?after=2025-06-16T00:00:00&before=2025-06-19T23:59:59&per_page=15)）：美东 06-19 无公告，周三 14:00 至周五 14:00 EDT 接受的稿件移至周日公告；原文仅推迟公告，不停止投稿或既有论文访问。

[当年官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)列 06-19（当地周四）为假日，正常周四 20:00 EDT 对应北京时间本窗 08:00；[06-20 13:25 UTC 快照](https://web.archive.org/web/20250620132526id_/https://arxiv.org/list/cs/new)与[06-21 13:41 UTC 快照](https://web.archive.org/web/20250621134100id_/https://arxiv.org/list/cs/new)仍显示「Thursday, 19 June 2025」及 765 条（与更早 [06-19 12:58 UTC 同页](https://web.archive.org/web/20250619125833id_/https://arxiv.org/list/cs/new)一致）。它们界定公告批次，不以日期直链 HTTP 400 或提交字段作未发布证明，也不排除站外先公开。

## 工程具名线索

GitHub 公共合并查询限定 UTC [2025-06-19T16:00Z, 2025-06-20T15:59:59Z]，按实际执行／兼容线索定点核 llama.cpp、JAX、TensorRT-LLM 与 llm-d，一页 30 条，incomplete_results=false。首遍组合查询曾混入每周组 vLLM；已剔除，不以其结果作本次候选或覆盖，随后单独重跑对应按需组。只展开机制与兼容信号，不依次审遍普通 PR。

| 原始身份 | GitHub 合并时间（UTC） |
| --- | --- |
| llama.cpp #14217；#14288 | 06-20 07:14:14；06-20 11:57:36 |
| Mosaic GPU #29585 | 06-20 08:50:21 |
| TRT-LLM #5312；#5374；#4762 | 06-19 19:01:10；06-20 05:11:32；06-19 21:23:40 |

JAX Format [#29611](https://github.com/jax-ml/jax/pull/29611) 公开合并 06-20 15:23:48 UTC；同接口先见 [#29574](https://github.com/jax-ml/jax/pull/29574) 06-19 14:19:36 UTC，随后 [#29597](https://github.com/jax-ml/jax/pull/29597) 回滚。两合入补丁的相关差异只是已提交、允许 alias 的 device_put 快路径把旧属性名 layout 同步为 format，调用条件未变，不作为新的布局设计或首次公开。TPU 邻接反样 [#29577](https://github.com/jax-ml/jax/pull/29577) 与 [#29609](https://github.com/jax-ml/jax/pull/29609)是 strided memref 验证和压缩维推导对齐，未提出模型运行时新的布局所有权。llama.cpp [#14304](https://github.com/ggml-org/llama.cpp/pull/14304)是文本空白清理；[#14281](https://github.com/ggml-org/llama.cpp/pull/14281)作局部 ARM 特征探测修正，没有支持改变 Books 设计判断的新证据。[#14301](https://github.com/ggml-org/llama.cpp/pull/14301) 合并于 06-20 14:13:06 UTC，是 tokenizer 局部边界防护；不将未披露的影响等级或普遍安全写成事实，不复现，也不把边界检查当独立 tokenizer 设计演进。

## 机构线索与停止点

本窗限定模型、训练、推理、多模态和 Agent 的公开查询发现 [MiniMax Hailuo Video Agent](https://www.minimax.io/news/video-agent)。原件只确认开放预置模板第一阶段，不把后续的可编辑或自主路线写成当天可用；未披露足以支撑系统机制的运行时细节或评估条件。其他来源已查范围、停止点与不能恢复的历史切片见[日报 §2](../../21/README.md#2-来源覆盖)及 §5。
