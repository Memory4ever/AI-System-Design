# 2024-04-21 Daily：原始发现与停点

- 目标窗口：北京时间 2024-04-20（周六）；检查 2026-12-03 12:05～12:09（UTC+08:00）。只加载每日来源、当日主题与实际具名触发。
- 检索以 `2024-04-20` / `April 20, 2024` / `2024年4月20日`、可见邻接卡片、机构官方域名及模型、训练、推理、Agent、多模态同义词相结合。网页辅助搜索止于首屏具名线索及其精确原件；分页源以实际停止点为准。邻日只核日期或同家族，不扩成筛选队列。未执行 Weekly，未使用 Catchup，未查 AI for Science 或暂停的混元和指定 OpenReview 路径及等价入口。

## arXiv 常规公告边界

[官方现行公告表](https://info.arxiv.org/help/availability.html#announcement-schedule)与[历史版](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)一致：美东周五、周六无常规公告。前一常规批周四 04-18 20:00 EDT 为北京 04-19 08:00，下一批周日 04-21 20:00 EDT 为北京 04-22 08:00；排程推导表头日期，不是逐篇发布时间。合同 12 个 CS 分类同用这一边界。

| 原始公告捕获 | 榜头 | 新稿 / 跨列 / 修订 | 捕获原件 SHA-256 |
| --- | --- | --- | --- |
| [20240419044123](https://web.archive.org/web/20240419044123id_/https://arxiv.org/list/cs/new) | Fri, 19 Apr 24 | 345 / 30 / 230 | `f6791f45dcb5d89afb29b9d2fdc8cf508e158c0879abe35f561befdeef73a8c6` |
| [20240423004749](https://web.archive.org/web/20240423004749id_/https://arxiv.org/list/cs/new) | Mon, 22 Apr 24 | 313 / 29 / 218 | `347374749f9e6f357fcb4a6b9f8b0d91f01873efe648d7d530cb3c93fbe1fcbc` |

停止于 `find-board.rb` 定位的榜头、三栏起点及计数；本日不是批次公告日。两侧原榜只作边界见证，另有具体论文时按 ID 定点取其榜项。未对邻日扫题摘、未以提交时间代替公开日期。

## 每日官方切片

| 入口 | 实查及停止位置 |
| --- | --- |
| OpenAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)的 `item/pubDate` 取北京 04-19～04-23；本日唯一事件为 Instruction Hierarchy 摘要，其他可见 04-23 条目不前移。原页 `Publication / Abstract / Authors` 与 [论文 v1](https://arxiv.org/abs/2404.13208v1) 同标题和作者。用站内原页和两个历史路径定位，以下单列日期证据。 |
| Anthropic | [Research](https://www.anthropic.com/research)及[Alignment 新闻归档](https://www.anthropic.com/news?subjects=alignment)；限域本日 Claude、解释性与可靠性，止于 [Circuits Updates 原页](https://www.anthropic.com/research/circuits-updates-april-2024) 04-26 等可见边界，没有本日具名技术稿。 |
| Google | [DeepMind Blog p8/p9](https://deepmind.google/blog/page/9/) 的 04-19 助手伦理条目和 [Google Research 四月档](https://research.google/blog/2024/04/) 04-19 Gboard／04-23 broken builds；定点查两份较近技术原件及[出版目录](https://research.google/pubs/)当日主题，不扩扫平台全部研究。 |
| Meta | [Research](https://ai.meta.com/research/)和 [Blog p8](https://ai.meta.com/blog/?page=8) 04-18 Llama 3 发布/责任说明与 04-25 Meditron 之间；相关 MPS 第三方提案回 PR 时间线和不可变首个代码提交。 |
| Qwen | [Blog p8](https://qwenlm.github.io/blog/page/8/)读 04-16 [CodeQwen1.5](https://qwenlm.github.io/blog/codeqwen1.5/)一段，并用当日模型和代码生成限域补漏；不把旧公告当新事件。 |
| DeepSeek | [官网](https://www.deepseek.com/)、[API 更新日志](https://api-docs.deepseek.com/updates/)、具名 [VL](https://github.com/deepseek-ai/DeepSeek-VL)和 [V2](https://github.com/deepseek-ai/DeepSeek-V2)只用于定界。未取日级原档，不把可见月外条目推为本日无发布。 |
| Moonshot | [平台博客](https://platform.kimi.com/blog)当前可见旧端 `<time datetime="2024-05-29T00:00:00.000Z">`；[官方仓](https://github.com/MoonshotAI)只回查 Kimi 长上下文、模型/API 具名线索，当日档未恢复。 |
| 混元 | 暂停，未访问。 |
| Z.ai | [官方 Research](https://www.zhipuai.cn/zh/research)和[发布说明](https://docs.z.ai/release-notes/new-released)，回查 [GLM-4](https://github.com/zai-org/GLM-4)／[CogView3](https://arxiv.org/abs/2403.05121v1)，没有足以恢复当日历史目录的字段。 |
| Seed | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)查 2024 官方 [论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)／[博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)两类 API 原件。论文 token 0/20/40 的 `sub_article_list` 长度 19/18/10，对应 `total=52`；博客 0/20 为 2/0，对应 `total=31`。两类到 `has_more=false`、`next_page_token` 为空。49 条的 `ArticleMeta.PublishDate` 毫秒按 `+08:00` 转换无本日；一条近邻 `ArticleID=152` 的 `1713628800000` 是 04-21 00:00，属 Hyper-SD 目录字段。 |
| ERNIE | [博客](https://ernie.baidu.com/blog/zh/)、[官方仓](https://github.com/PaddlePaddle/ERNIE)、[季度披露](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2024-results)限核语言和多模态模型技术线索；季度披露不能填补当日档。 |
| MiMo | [官网](https://mimo.xiaomi.com/)、[首代仓](https://github.com/XiaomiMiMo/MiMo)及 [2025-05 作者报告](https://arxiv.org/abs/2505.07608)证明本窗早于来源存在。 |
| MiniMax | [英文站](https://www.minimax.io/blog)、[中文站](https://www.minimaxi.com/blog)、[官方仓](https://github.com/MiniMax-AI)与 [Agent 技术博客](https://agent.minimax.io/docs/techblog)限本日相关稿，已查具名 [abab6.5](https://www.minimax.io/news/abab65-series)发布原页 04-17；未恢复当日官方技术档。 |

## 日期异常与代表性筛选

- **Instruction Hierarchy（公告在窗；正文另日）。** [官方 RSS](https://openai.com/news/rss.xml)中同标题原字段 `Fri, 19 Apr 2024 19:00:00 GMT` → 北京 04-20 03:00，作者[原页](https://openai.com/index/the-instruction-hierarchy/)显示 April 19、正文为摘要和 arXiv 按钮；RSS 用于公告日期归档，不当作全文实际可见或实际上线时刻。用原作者两条路径查历史原件，旧 `/research/the-instruction-hierarchy` 未找到同窗存档；`/index/` 的 [06-16 原页捕获](https://web.archive.org/web/20240616065113id_/https://openai.com/index/the-instruction-hierarchy/)同样只有摘要内容与 arXiv 链接，不证明 04-20 的状态。摘要提出按可信来源区分冲突请求，并通过生成训练数据让模型有选择地遵循低优先级输入；它不包含足以核验训练和正常任务效用的正文及对照。官方摘要是具名预告，不作为另一个材料家族评分。
- **同一论文的独立 arXiv 事件。** [精确 v1](https://arxiv.org/abs/2404.13208v1) 的 `Submitted = Fri, 19 Apr 2024 22:55:23 UTC` 即美东周五 18:55:23，错过周五 14:00 截点，最早公告为周一 04-22 20:00 EDT（北京时间 04-23）。[`10.48550/arXiv.2404.13208` 登记](https://api.datacite.org/dois/10.48550/arXiv.2404.13208)由 `arxiv.content` 发出、`state=findable`、`registered=2024-04-23T02:18:51.000Z`，与排程组成同一北京自然日界；另有 [Tue, 23 Apr 24 原榜新稿 #64](https://web.archive.org/web/20240424000243id_/https://arxiv.org/list/cs/new#item64)直接证明。v1 现有页面未见撤回、勘误或替换。非本日报文；仅传递给 04-24，缺少本窗作者完整稿的恢复条件见日报 §5。
- **Google 的日期对照。** [DeepMind 助手伦理作者页](https://deepmind.google/blog/the-ethics-of-advanced-ai-assistants/)的 `datePublished=2024-04-19T00:00:00+00:00` 为北京 04-19。可见介绍给出社会、伦理和价值对齐的分析问题，不是当日推出的 Agent 执行机制或有对照的系统安全证明。[Gboard 文章](https://research.google/blog/improving-gboard-language-models-via-private-federated-analytics/)标 April 19；其具体联邦词汇发现的 [2404.11607](https://arxiv.org/abs/2404.11607) 已在 [Fri 04-19 原榜 #604](https://web.archive.org/web/20240419044123id_/https://arxiv.org/list/cs/new#item604)列作修订。不能用专题页收录日期把它重记为本窗首次公开或当前独立修订。
- **Meta 仓第三方 MPS 提案。** [#87](https://github.com/meta-llama/llama3/pull/87) `createdTime=2024-04-20T08:39:16Z`，在场的[代码提交 `6cce6e7`](https://github.com/meta-llama/llama3/commit/6cce6e7bae491c78c9154c973c4ee69a655eaf03)与[同日 PR 差分](https://github.com/meta-llama/llama3/pull/87.patch)表明这是继承原架构的设备和算子适配：把缓存设备分配从固定 CUDA 改为按设备选择，RoPE 计算与预填充 mask 有 CPU 路径，README 提醒不支持的算子需回退；不是新的推理算子、缓存布局或并行算法。提案没有可对照的完整成功输出或端到端评测；在不以现行代码推测历史运行的前提下，静态可见多设备边界也不能证明正确运行。仍是未合入第三方 PR，且时间线的 M2 失败报告 `2024-04-21T16:14:39Z` 在北京 04-22，仅作回看反向佐证；不采可用性、GPU 加速或成本结论，不因范围相关而准入。
- **llama.cpp 当日工程线索。** [#6741 OLMo](https://github.com/ggml-org/llama.cpp/pull/6741)虽在 `2024-04-20T09:52:21Z` 被其他事项引用，但 `9958c81` 合入事件 `2024-04-19T09:35:55Z` 在窗外；引用不重开。主线日期切片首屏给出 [#6748](https://github.com/ggml-org/llama.cpp/pull/6748.patch) 的 Linux/打包编号流水线，与 [#6780](https://github.com/ggml-org/llama.cpp/pull/6780.patch) 的 Android 构建 guard；均只核受影响的改动。#6780 的 `get_math_cpu_count` 探测代码在 Android 不启用，提交目的为通过 CI，未给线程并行、推理性能或质量的新边界证据；#6748 增 CI 产物及构建标签，不改变模型的生成或缓存语义，不作研究候选。REST 列表限流后用原 PR、精确 patch 与主线网页字段核验，未把 REST 错误作为“无结果”。
- **非本日版本线索。** Hyper-SD 的 [v1](https://arxiv.org/abs/2404.13686v1) 提交 `Sun, 21 Apr 2024 15:16:05 UTC`，且在 [Tue 04-23 原榜 #299](https://web.archive.org/web/20240424000243id_/https://arxiv.org/list/cs/new#item299)，既非本日，也不凭 Seed 次日目录字段推断首次正文。模型效率补检命中的 [OpenELM 作者页](https://machinelearning.apple.com/research/openelm)只标月份；[精确 v1](https://arxiv.org/abs/2404.14619v1)在 04-22 UTC 提交、[arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2404.14619) 04-24 登记，Hub 对象 `createdAt` 仅是仓库创建记录，不是 04-20 开放证明，也无本日具名事件，故不将其推进本窗。

可执行扫描、初筛和未入选处置已完成；未恢复的目录与公开原件按日报 [§5](../../21/README.md#5-缺口与下一步) 隔离，不要求对已知边界无限搜索。独立复核只在日报 [§6](../../21/README.md#6-复核) 记录。
