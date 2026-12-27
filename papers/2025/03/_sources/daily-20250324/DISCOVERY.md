# 2025-03-24 Daily：发现、排除与独立交接

作者 Harvey。唯一窗口为北京时间 2025-03-23（UTC `2025-03-22T16:00:00Z` 至 `2025-03-23T16:00:00Z`，右开）。03-23 日报冻结，本次没有修改或重新分配其中的候选。未用 Catchup，未访问混元。以下是作者记录，不是独立复核。

## 1. 先交非作者：1 个候选家族

- **TensorRT-LLM #2978，拟准入 2 + 2 + 1 = 5。** [官方 PR](https://github.com/NVIDIA/TensorRT-LLM/pull/2978) 的嵌入结构化记录 `pullRequest`（[原件](raw/tensorrt-2978.html)）给出 `mergedTime=2025-03-23T08:39:35Z`，即北京时间 03-23 16:39:35。这里核的是在公共 `main` 的合入，不证明 preview 分支此前未公开，不把仓库公告、讨论串或子功能另计为候选。受审命题是新加入的主线 PyTorch 路径如何将逐请求 grammar 状态绑定到调度组，传递下一 token 的许可 mask，在采样用到的 logits 上执行。属于执行路径和兼容边界（2）、跨请求调度/CPU-GPU/logits 选择（2）、具体版本工程价值（1）。
- base `c2ac9e62698bfea03f5bdca4196427b9022ffcf6`，合入提交 `2631f21089f2a30e2f1e1bf8cee8eac70e2296cd`。官方 Git 对这两个 SHA 的 `diff --no-renames --name-status` 有 1834 个路径（A 466、M 1255、D 113）；只筛机制对应路径，不把宽 diff 当逐文件队列。不可用的 PR Files 页面和 .diff 未作为证据；用不可变 SHA 下的原件。新增 [guided_decoder](raw/trt-2978-guided-decoder.txt)、[logits 对照测试](raw/trt-2978-test-logits-bitmask.txt)，执行入口 [creator](raw/trt-2978-executor-creator.txt) / [model_engine](raw/trt-2978-model-engine.txt)。未在 GPU 运行。

## 2. 代表排除与时钟反证

| 材料 | 实际原件和事实 | 处置 |
| --- | --- | --- |
| arXiv 例行公告 | arXiv 自己的[公告时刻指南固定修订](raw/arxiv-schedule-20250106.md)；[精确本窗 CDX](raw/arxiv-cs-window-cdx.json)返回 171 条成功存档记录，全部 digest 为 `XTZM7JVBU5WLFFAHTQZCDMF3HQ6FAK6K`。[本窗 03-23 08:08:54 北京](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/03/_sources/daily-20250324/raw/arxiv-cs-20250323000854.html)和[窗外 03-24 08:05:27 北京](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/03/_sources/daily-20250324/raw/arxiv-cs-20250324000527.html)均为 Friday March 21，469 新／45 cross／305 replacement，2,453,945 B，SHA-256 相同。[延伸 CDX](raw/arxiv-cs-cdx.json)首个变 digest 的[实取榜快照](raw/arxiv-cs-20250324020316.html)是 03-24 10:03:16 北京，标题 Monday March 24，485／50／322，2,569,909 B。 | 本窗是美东夏令时周六 12:00 至周日 12:00；周日 20:00 EDT = 北京 03-24 08:00，且 08:05 的实际快照仍显示旧榜。没有本窗例行批次；不把两侧批次送筛或据此排除机构原件。 |
| Qwen2.5-VL-32B | [官方原页](https://qwenlm.github.io/blog/qwen2.5-vl-32b/)，[保存原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/03/_sources/daily-20250324/raw/qwen25vl32b.html)的 `article:published_time` 与 JSON-LD `datePublished` 均为 `2025-03-24T00:00:04+08:00`。 | 仅迟 4 秒仍在窗外。未处理机制，也不改其他日报日期。 |
| Gensors | [DeepMind 目录](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/03/_sources/daily-20250324/raw/deepmind-publications-p3.html)标 03-24；[Google Research 卡](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/03/_sources/daily-20250324/raw/gensors-pubs.html)与[作者精确 v1](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/03/_sources/daily-20250324/raw/gensors-arxiv-v1.html)同标题、作者和以 MFM 按条件构造视觉传感器，v1 显示 2025-01-27。 | 日期在窗外；后出目录项不构成首发或独立新家族。 |
| SeedVR / DORA | 官方论文 API [2025 paper、升序页 token=20](raw/seed-2025-paper-page20.json)的相邻 `ArticleMeta`：243 SeedVR 03-22（arXiv 2501.01320），246 DORA 03-24（arXiv 2412.17808）。同年[第二内容类型首个升序页](raw/seed-2025-type2-first.json)邻接 03-12 与 04-14。 | 源卡日期两侧，不拿目录入库日当论文首发；不重排旧稿。只声明两条 API 记录区间的实际覆盖。 |
| DeepSeek-V3-0324 | [官方 API 日志 03-24 条目](https://api-docs.deepseek.com/updates/#date-2025-03-24)，[发布者模型元数据](raw/deepseek-0324-model.json)为 `createdAt=2025-03-24T09:28:22.000Z`（北京 17:28，仅资产时间佐证）。 | 不在窗内；不推定这一时分为真正首发。 |

arXiv 快照原始 URL：[精确本窗 CDX 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20250322160000&to=20250323155959&filter=statuscode%3A200&output=json&fl=timestamp,original,statuscode,length,digest)、[当窗](https://web.archive.org/web/20250323000854id_/https://arxiv.org/list/cs/new)、[窗后旧榜](https://web.archive.org/web/20250324000527id_/https://arxiv.org/list/cs/new)、[窗后新榜](https://web.archive.org/web/20250324020316id_/https://arxiv.org/list/cs/new)。旧榜 SHA-256 为 `f8fed9a7428dfb874e4a9c73d38b6c10ccc77f4cc3578de6d1cfb8159916abdc`，新榜为 `9f26bce09fe8943d7701c1936208bc52f2b531259cdd8c676dff28cfa7d8ccda`。CDX 定位索引不是用来统计论文数，也不是连续监测。抓取的活目录只支持实际可见的日期和条目，不代表完整的历史目录。

## 3. 非作者独立边界

先核 §1 的精确事件时钟、公共 main 新路径、贡献而非流程改名、是否与已有事件重复；再核 §2 的三类代表排除（时制/精确越界/旧稿再登记）。日级复核另看正式 §4 的必要实现与 Books 理由，分层抽取机构停点和隔离缺口，不需要读旧 arXiv 榜、宽 PR diff 或本目录每份原件。回执由非作者独立写；本文件不预写验收结论。
