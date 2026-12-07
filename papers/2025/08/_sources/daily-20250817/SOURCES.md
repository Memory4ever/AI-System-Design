# 2025-08-16 BJT 来源与准入

范围：`papers/2025/08/17/README.md`，北京时间 `2025-08-16`；UTC `[2025-08-15 16:00, 2025-08-16 16:00)`。以下是当日作者取证，不是独立复核。

## arXiv 公告

[2025 年版公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)在美东周日至周四 20:00 统一公告，新提交、交叉列表和替换共用公告日。目标窗在美东周五中午至周六中午。直接解码 [08-16 窗内官方存档](https://web.archive.org/web/20250816140412id_/https://arxiv.org/list/cs/new)，标题仍为 Friday, 15 August 2025，New 458/458、Cross 47/47、Replacement 289/289；解码 SHA-256 `87080d8d56a4feec68d5e9657b223bf7747b4a9fb71582a6bb5eaa5bdc652375`，与 [08-15 回放](https://web.archive.org/web/20250815142309id_/https://arxiv.org/list/cs/new)一致。后界 [08-18 回放](https://web.archive.org/web/20250818125747id_/https://arxiv.org/list/cs/new)明示 Monday, 18 August 2025，New 373/373、Cross 40/40、Replacement 222/222，New 首项 2508.10903。仅核窗口与公告批，不把三段正文逐条导入本日队列。

[DataCite 窗内登记过滤](https://api.datacite.org/dois?client-id=arxiv.content&page%5Bsize%5D=6&query=registered%3A%5B2025-08-15T16%3A00%3A00Z%20TO%202025-08-16T15%3A59%3A59Z%5D)实际返回 `total=0`、`totalPages=0`。这只能佐证常规公告空档，不能单独证明无替换、无特殊发布或所有来源零事件。不使用 Catchup、提交日或社区收录时间作公开日。

同一登记方 `arxiv.content`、状态 `findable`：[前榜首项 2508.09991](https://api.datacite.org/dois/10.48550/arXiv.2508.09991) 的 `registered=2025-08-15T01:24:08.000Z`，[后榜首项 2508.10903](https://api.datacite.org/dois/10.48550/arXiv.2508.10903) 为 `2025-08-18T01:13:18.000Z`；两者只核公告转换和入口正控。[2025-08 官方公告目录](https://blog.arxiv.org/2025/08/)实际两项，08-27 的特殊日程只覆盖 09-01，不影响本窗。状态站当前首页不是 2025 历史故障登记；不单以未找到历史状态证明没有异常。

## 首批准入校准

| 身份、版本和窗内依据 | 原判断 → 材料增量 → 需要复核的选择 | 初拟 |
| --- | --- | --- |
| [Anthropic conversation ending](https://www.anthropic.com/research/end-subset-conversations)；[近窗 Research 捕获](https://web.archive.org/web/20250820030918id_/https://www.anthropic.com/research)的同名 slug `publishedOn=2025-08-15T16:52:42.888Z` → 08-16 BJT，官网显示 August 15 | 单轮拒绝不改变 session 是否能继续 → 产品端公开对话级终止，保留用户新开/编辑分支和反馈，另约束紧迫风险情形 → 复核会话状态和单次拒绝的治理边界，不采心理状态或一般风险下降结论。 | 拟入选，`2 + 2 + 2 = 6`；涉及安全发布约束实际变化，定点深入。 |
| [llama.cpp b6177](https://github.com/ggml-org/llama.cpp/releases/tag/b6177)、[b6179](https://github.com/ggml-org/llama.cpp/releases/tag/b6179)，08-16 BJT；同一运行时家族内两个不同事件 | 有 GGUF 权重并不意味着 backend 能执行全部操作 → OpenCL 增加 MXFP4 的 MV/索引路径与首个有限 F16 FlashAttention 路径 → 复核逐操作及功能支持、等数值与工作负载边界，不采全模型自动加速。 | 拟纳入 llama.cpp 家族，`2 + 2 + 2 = 6`；标准审阅，纠错事件定点深入。 |
| [llama.cpp b6178](https://github.com/ggml-org/llama.cpp/releases/tag/b6178)、[b6180](https://github.com/ggml-org/llama.cpp/releases/tag/b6180)、[b6181](https://github.com/ggml-org/llama.cpp/releases/tag/b6181) | 把序列边界和 kernel 能力当作隐含约定会漏掉正确性问题 → 初步看到 chat template 的重复 BOS 修复、Vulkan 边界纠错和尚未接通的 FP32 累加路径 → 定点核各自实际改动，不把底层实现存在视为已接到 runtime。 | 同家族纠错及边界复核；Vulkan 安全仅按防御验证，不记录触发或复现步骤。 |
| [DINOv3](https://ai.meta.com/blog/dinov3-self-supervised-vision-model/)、[Gemma 3 270M](https://developers.googleblog.com/en/introducing-gemma-3-270m/)、[Qwen-Image-Edit](https://qwenlm.github.io/blog/qwen-image-edit/) | 官方公布日分别为 08-14、08-14、08-19；只因周边搜索命中不算本窗公开。Qwen 后出的博文与权重时间须分开。 | 排除公开文章事件，权重可见性另核。 |
| [llama.cpp b6175](https://github.com/ggml-org/llama.cpp/releases/tag/b6175)、[b6176](https://github.com/ggml-org/llama.cpp/releases/tag/b6176)、[b6182](https://github.com/ggml-org/llama.cpp/releases/tag/b6182) | b6175/76 为 08-15 日白天 UTC，b6182 公开 `2025-08-16T17:20:48Z` 已是 08-17 BJT。相邻发布边界只作对照。 | 窗外，不重列，不移动既有日报。 |

精确构建的官方字段：b6177 `2025-08-15T17:17:42Z`，b6178 `2025-08-15T18:47:19Z`，b6179 `2025-08-16T08:29:45Z`，b6180 `2025-08-16T09:31:52Z`，b6181 `2025-08-16T09:32:33Z`；均为同一窗口。只记录公开合入/构建引入的支持边界，旧 PR 讨论和后来修复都不倒填。GitHub API 回过匿名速率限制后不重试；上述字段来自初次成功的发布 API 响应或原公开 release 页 `relative-time`，不把失败 API 当覆盖。

## 机构目录的实际停止点

- [Google 2025-08-20 Publications 捕获](https://web.archive.org/web/20250820084958id_/https://research.google/pubs/)实际可回放，254,914 字节；页内条目链接有 SSDTrain、CountQA 等跨主题结果，无 `time`、目标日排序或首公开筛选结束页。不能把页面抓取时间当各正文公开时刻。DeepMind [当前 Publications](https://deepmind.google/research/publications/)为精选列表，开头是 2026-10-27，日期卡与网页入目录时间不是完整发布序列；其官方新闻与 Google 8 月 Blog 有单独审查。需当期历史正文目录，或目标日前后具体材料的原发布证据，仅定点重开相应论文。
- MiniMax 中文目录当前最早层级可见 2025-10-27 和 01-15，但两条间是否是当期完整目录不可证；M1 仓只代表其自身。小米现站旧 Blog 不能按目标日期恢复，保留可核作者权重与团队仓。腾讯混元访问停止不作任何请求。
