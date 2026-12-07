# 2025-06-23 Daily：定点发现

窗口北京时间 2025-06-22，即 UTC [2025-06-21T16:00Z, 2025-06-22T16:00Z)，只做这个自然日。

## arXiv

[历史例行公告表](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)给周日公告为美东 20:00；本窗对应美东周六正午到周日正午。[arXiv 同一发布者的 06-17 假日公告 API](https://blog.arxiv.org/wp-json/wp/v2/posts?after=2025-06-16T00:00:00&before=2025-06-19T23:59:59&per_page=15)确认美东周四取消发榜，周三 14:00 到周五 14:00 接收并通过的稿件延到美东周日公告。两条规则不产生本窗该例行批次。[近邻快照记录](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250623133000)可以定位到 06-23T13:34:04Z，实际重放未成功，不能据快照状态判没有站外研究。

## 工程

GitHub Search Issues 使用 `is:pr is:merged merged:2025-06-21T16:00:00Z..2025-06-22T15:59:59Z repo:ggml-org/llama.cpp repo:jax-ml/jax repo:NVIDIA/TensorRT-LLM repo:llm-d/llm-d`，per_page=100，一页 14 条、incomplete_results=false。只检查有分词流程、资源上限、内核兼容或分片 API 信号的合入；不看每周项目列表。

| 具名事件 | GitHub 合并时间 UTC |
| --- | --- |
| llama.cpp #14314；#14326；#14323 | 06-21 16:12:05；06-22 12:44:57；06-22 14:51:23 |
| JAX #29631；#29632；#29565 | 06-22 01:15:23；01:35:43；00:08:33 |

由 #14326 具名报告触发定点核 [Mistral Small 3.2 model card](https://docs.mistral.ai/models/mistral-small-3-2-25-06) 与 [发布记录](https://legal.mistral.ai/ai-governance/models/mistral-small-3/)，厂商给模型版本日 06-20；不作为本窗新增发布，不扫 Mistral 的原始每周来源组。

去重和负样本：llama.cpp [#14202](https://github.com/ggml-org/llama.cpp/pull/14202)是 06-16 的 RDNA4 前置变更，只用于解释本窗纠错；[Qwen3 Embedding](https://qwenlm.github.io/blog/qwen3-embedding/)是 06-05 的原发布；JAX [#29634](https://github.com/jax-ml/jax/pull/29634)保关键字兼容的参数签名调整，[#29633](https://github.com/jax-ml/jax/pull/29633)修报错文字；TRT-LLM [#5355](https://github.com/NVIDIA/TensorRT-LLM/pull/5355)只改测试 fixture 的 MPI 跳过条件。三类都不新增执行或系统设计结论。

JAX [正式 Changelog](https://docs.jax.dev/en/latest/changelog.html)将 experimental 名称移除记录在 2025-07-22 的 0.7.0；本窗仅核合并后的公开导出与本地执行分支，不能把后来的 API 迁移生效日倒填。

机构入口只按 [日报 §2](../../23/README.md#2-来源覆盖) 的日期条带、查询和历史可见边界处理。日期附近的媒体或产品重复不作研究证据；需要原始目录的限制已经写入 §5，不能以此断言没有候选。
