# 发现与筛选 — Daily 2024-03-10

接力 `ASD-DAILY-2024-0304-RELAY`。默认窗 2024-03-09 北京时间自然日，UTC 半开区间 `[2024-03-08T16:00:00Z, 2024-03-09T16:00:00Z)`。入口及原件于 2026-12-03 07:25～07:32 +08:00 重新核对。这里只维护本日材料，周日的日报不触发历史 Weekly。

## 机构与辅助定位

| 来源 | 实际入口、停点与排除 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[Milestone](https://openai.com/research/index/milestone/)历史节点；官方域 03-08～03-10 模型/训练/系统定点补检。[Sora 技术原发](https://openai.com/index/video-generation-models-as-world-simulators/)为 02-15，不把其文章现有相关链接当作 03-09 技术公开。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Newsroom](https://www.anthropic.com/news)与官方域窗口近邻查询；[Claude 3 原文](https://www.anthropic.com/news/claude-3-family)正文日期 03-04，更新字段不作本窗原发。 |
| SRC-GOOGLE-AI | [DeepMind Blog p9](https://deepmind.google/blog/page/9/)、[2024 Publications](https://research.google/pubs/?category=2024)、[Google Research 3 月归档](https://research.google/blog/2024/03/)以模型、训练、推理、多模态题意缩小。核实 [Social Learning](https://research.google/blog/social-learning-collaborative-learning-with-large-language-models/) 03-07、归档 03-08 健康应用不入范围、03-11 Chain-of-Table、[Talk like a graph](https://research.google/blog/talk-like-a-graph-encoding-graphs-for-large-language-models/) 03-12、[SIMA](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/) 03-13；只作相邻发布边界。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[Blog p8](https://ai.meta.com/blog/?page=8)实际覆盖 02-15 至 05-07 的可见条目。核 [SceneScript](https://ai.meta.com/blog/scenescript-3d-scene-reconstruction-reality-labs-research/) 03-20 和官方域窗内定点，不把当前首页当 2024 全量。 |
| SRC-QWEN | 博客 [p8](https://qwenlm.github.io/blog/page/8/)/[p9](https://qwenlm.github.io/blog/page/9/)定位相邻 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/) 02-04 与 [Qwen1.5-MoE](https://qwenlm.github.io/blog/qwen-moe/) 03-28；无本窗具名增量。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[News](https://www.deepseek.com/news)及[API 历史](https://api-docs.deepseek.com/updates/)均已访问；后两者当前可见记录主要为 2024 年 5 月及以后。用作者 [DeepSeek LLM](https://github.com/deepseek-ai/DeepSeek-LLM)、[MoE](https://github.com/deepseek-ai/DeepSeek-MoE)、[Math](https://github.com/deepseek-ai/DeepSeek-Math) README 近端发布信息（分别早于本窗）补定点归属，非完整组织史。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[平台变更](https://platform.kimi.com/blog/posts/changelog)、[组织项目](https://github.com/orgs/MoonshotAI/repositories)。平台现存 2024 年变更段近端仍晚于 03-09；限官方域 03-08～03-10 模型/长上下文关键词补检，未发现可回指当日的具名技术原件。 |
| SRC-TENCENT-HUNYUAN | 用户暂停；未访问相应入口、等价线索或不可分割材料。 |
| SRC-ZAI | 首查[官方 Research](https://www.zhipuai.cn/zh/research)，后核[里程碑](https://www.zhipuai.cn/en/about)、[原 DevDay](https://www.zhipuai.cn/zh/news/8)、[GLM-4 仓库](https://github.com/zai-org/GLM-4)及[发布说明](https://docs.z.ai/release-notes/new-released)。01-16 为首代 GLM-4，开放 9B 为 6 月阶段，均非当窗具名增量。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Public Papers](https://seed.bytedance.com/en/public_papers)、[组织项目](https://github.com/orgs/ByteDance-Seed/repositories)与下节年度 API。未返回条目不用于覆盖断言。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE)与百度 [ERNIE 4.0 原发](https://www.prnewswire.com/news-releases/baidu-launches-ernie-4-0-foundation-model-leading-a-new-wave-of-ai-native-applications-301958681.html) 2023-10-17；现行博客不是早期目录。 |
| SRC-XIAOMI-MIMO | [官方站](https://mimo.xiaomi.com/)、[首代项目](https://github.com/XiaomiMiMo/MiMo)、[首代技术报告](https://arxiv.org/abs/2505.07608v1)都在 2025 年，非历史本窗适用来源。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)、[MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01)；当前入口较晚，近端原件 [abab6.5 作者公告](https://www.minimax.io/news/abab65-series) 04-17。只覆盖有界能回指的项目。 |

辅助搜索只取单轮靠前的有界线索：多机构官方域交叉 `language model / research / training / model release` + `after:2024-03-08 before:2024-03-10`；另搜 `"March 9, 2024"` 与 `LLM / inference / technical release / GitHub`，并对 `Kimi 3月9日、ERNIE、abab` 限定官方域。搜索排序与发布日期元数据不当证据。相关结果中，[Gemma-Ko 作者仓库](https://huggingface.co/api/models/beomi/gemma-ko-7b/commits/main)的权重上传 `4a4b859f3fdf08f4ff259c4e9858fb490a6b8918` 为 `2024-03-08T13:53:36Z`（03-08 21:53 北京时间），与模型卡首次发布标记一致；仓库创建日（03-02）和后改（03-26）并非本窗。Answer.AI 的后续转载不作首发；由于有可回指的作者版本线索，另检查其代码仓库的本窗变更。未用 Weekly 做发现，也未搜索暂停来源或打开被排除的材料；当日未得到需要另开会议索引的具体触发。

### Seed 有界目录恢复

用 `x-tt-locale: US` 请求[论文起点](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)与[博客起点](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)。`ArticleMeta.ArticleID` 去重，`ArticleMeta.PublishDate` 毫秒值转北京时间日期。论文 token `0/20/40` 得 `19/18/10`，`total=52`；40 的 `has_more=false`，token 60 返回 0。博客 token `0/20` 得 `2/0`，`total=31`；20 的 `has_more=false`，token 40 也为 0。可见论文边界：ID 26 `1709308800000` → 03-02，ID 220 `1710000000000` → 03-10，ID 75 `1710864000000` → 03-20。ID 220 链向 `2503.07906`，不能把该目录字段直接当作者公开日；可见博客仅 2024-10-11、12-12。没有返回 03-09 目录日期，不把缺失的 5 篇、29 篇目录空间解释为没有相关材料。

## arXiv 公告与登记交叉核验

1. [官方公告规则](https://info.arxiv.org/help/availability.html)和[历史文档原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：北京时间周六对应纽约周五 11:00 至周六 11:00 之前（EST，UTC−5），纽约周五夜间、周六无例行公告。前一常规公告是纽约周四 20:00 → 北京 03-08 09:00；下一次纽约周日 20:00 已切换 EDT，换算是北京 03-11 08:00。按日程推定的是常规批次边界，不是任何单篇的实际公开时刻。
2. 对 [Internet Archive 保存的官方榜索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20240308&to=20240309&filter=statuscode:200&output=json)仅筛窗口内捕获：111 个 HTTP 200 捕获，以 [03-08T16:06:41Z](https://web.archive.org/web/20240308160641id_/https://arxiv.org/list/cs/new)、[03-09T00:02:25Z](https://web.archive.org/web/20240309000225id_/https://arxiv.org/list/cs/new) 和 [03-09T15:47:54Z](https://web.archive.org/web/20240309154754id_/https://arxiv.org/list/cs/new) 抽核榜头；均仍题为 `Fri, 8 Mar 24`，New/Cross-lists/Replacements 三段合计 #1–664。这是前一榜的重复捕获，不将快照日期、#1–664 或 [cs 2024-03 月表](https://arxiv.org/list/cs/2024-03)当成本窗原始命中或初筛队列。
3. [DataCite 目标日登记查询](https://api.datacite.org/dois?client-id=arxiv.content&state=findable&query=registered%3A%5B2024-03-08T16%3A00%3A00Z%20TO%202024-03-09T15%3A59%3A59.999Z%5D&page%5Bsize%5D=2) HTTP 200，`meta.total=0,data=[]`。同条件[前一日正控](https://api.datacite.org/dois?client-id=arxiv.content&state=findable&query=registered%3A%5B2024-03-07T16%3A00%3A00Z%20TO%202024-03-08T15%3A59%3A59.999Z%5D&page%5Bsize%5D=2) `meta.total=810`，例如 `10.48550/arxiv.2403.04565`（`registered=2024-03-08T02:41:07Z`，`findable`）、`10.48550/arxiv.2403.04116`（`02:30:17Z`，`findable`）；不读取这些窗外样本的正文。`registered` 不是提交、DOI 草稿创建、作者首发或修订的通用时间戳，见 [DataCite 日期定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。

按约定重点核 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 对应的 LLM 架构、对齐与训练、推理 kernel/资源调度、Agent/RAG、多模态/生成/World Model/VLA 等主题；无当日新榜可做定向题摘筛选，未把历史宽榜逐项排除。登记零不是修订零，Replacements 读榜头确认没有当日批次，未得到需要恢复确切日期的具名 arXiv 修订线索；不是对作者外部发布或特殊无时标事件的全量断言。

## 代码与官方文档事件

**llama.cpp。** [GitHub 主分支窄版历史](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-08&until=2024-03-09)的 `payload.commitsRefRoute.commitGroups` 两组 22 条，以实际 `committedDate` 转 UTC 后取半开区间，得到 13 条；用更宽到 03-10 的历史（32 条）按同一时间字段过滤，仍是同样 13 条。独立的 [REST exact range](https://api.github.com/repos/ggml-org/llama.cpp/commits?since=2024-03-08T16:00:00Z&until=2024-03-09T15:59:59Z)一次返回相同 13 条，随后额度 403；不拿 REST 错误、URL 筛选或 HTML 的 `Mar 9` 分组标签代替记录时间。最早 `c2101a2` 03-08 22:31:00Z，最后 `8380ecf` 03-09 15:36:20Z。各事件按固定 hash / PR 判角色：

| 本窗身份 | 决策及影响 |
| --- | --- |
| [#5328](https://github.com/ggml-org/llama.cpp/pull/5328) / `c2101a2` | GitHub PR `merged_at`/`mergedTime=2024-03-08T22:31:00Z` → 03-09 06:31 BJT，PR 初开 02-05 不等于默认分支可用。深入审阅：本版的每序列 state、生命周期、partial erase 失败与重播边界；见日报 §4。原 Mamba 论文 `2312.00752` 不重立为当日论文。 |
| [#5956 / fb215c3](https://github.com/ggml-org/llama.cpp/commit/fb215c3832236fec7380c4fb618bd7154cb196ef.patch)、[#5955 / 0db32be](https://github.com/ggml-org/llama.cpp/pull/5955)、[#5953 / 9674aaf](https://github.com/ggml-org/llama.cpp/pull/5953) | 独立于 Mamba 的接口正确性，已定点审阅版本差分/理由。#5956 server 正常向量过 L2 归一化（零范数不作为单位向量承诺）；改变向量尺度合同而非 embedding 表示质量。#5955 是 token-array 路径与字符串分支错配的修复；#5953 围绕实际 token 化结果处理 BOS-only 边界。均为当时 API 的局部修复，不能从作者烟测泛化全部输入；不作为同一 recurrence 机制或跨项目候选。 |
| [#5951 / 8380ecf](https://github.com/ggml-org/llama.cpp/commit/8380ecfb219c2e73cc706fcc83935b7c806cc7c3.patch)、[#5933 / fd72d2d](https://github.com/ggml-org/llama.cpp/commit/fd72d2d2a5e79d61ccef6af3d15f16e5e5cbc352.patch)、[#5964 / 58308a0](https://github.com/ggml-org/llama.cpp/commit/58308a0ecce7cc261b802f4803c38d420063db21.patch) | 关注精度与评价纠错而非只看标签。#5951 `ggml_vec_dot_q4_1_q8_1` 的 MMLA 路径直接消费 CPU Q8_1 的 float scale，不再经半精度转换宏；未给端到端速度或质量数值。#5933 在 server 测试中修正上下文预算并检查已截断输入；短样本不证生产 prompt 截断行为普适。#5964 修正指标对象初始化时点，不等新指标定义、正确性统计保证或性能报告。未将三者归入 Mamba 证据。 |
| [#5926 / e1fa956](https://github.com/ggml-org/llama.cpp/commit/e1fa9569ba8ce276bc7801a3cebdcf8b1aa116ea.patch) | 有传输边界变化，检查 CMake/README 与 server 配置，只确认可选的 OpenSSL 后端与证书配置、构建默认 OFF；不能推出每次运行都有 TLS、已授权、生产安全或新版协议兼容。该版本事实非新的安全设计，未执行网络探测。 |
| `5b09797`、`97c0958`、`2c4f566`、`8a3012a`、`950ba1a` | 余 5 条：清理旧量化函数、README 澄清、测试忽略表、共享源码去重、HTTP 代码整理。只看其版本变更意图，不把重构改名当作新机制或运行时结果。 |

`#5956` 不入选的理由不是改动小：固定非零 query 仅做自身归一不改变一次点积排序；如果文档侧从未归一切换到单位范数，原本各不相同的向量幅度就可能改变排序，旧索引或分数阈值也不能直接照搬。[Ch76 度量选择](../../../../../books/part-07-agent/76-rag.md#度量选择先诊断几何再验收任务收益)已分别说明两侧 norm 的作用，并把 encoder、两侧变换、索引向量和评分共同版本化。PR 只展示归一化的烟测，未做索引迁移、处理不对称语料库或召回/排名比较；它给出这个已有约束的局部接口实例，没有改变该约束或增加可采纳的实证结论。

**Answer.AI。** [作者正文](https://www.answer.ai/posts/2024-03-06-fsdp-qlora)原发 03-06；[作者仓库近邻主分支](https://github.com/AnswerDotAI/fsdp_qlora/commits/main/?since=2024-03-08&until=2024-03-10)按实际 `committedDate` 过滤，仅 `a920ad4942c968b8c5fc5b6b1b6456e5e1ae246f` 在窗（`2024-03-08T16:49:25.000-08:00` = `2024-03-09T00:49:25Z`）。[精确 diff 网页](https://github.com/AnswerDotAI/fsdp_qlora/commit/a920ad4942c968b8c5fc5b6b1b6456e5e1ae246f?plain=1)及 GitHub commit connector 均确认只移除 README 中的 70B host RAM 估算，理由是原数不正确、尚待对照。没有把未采用的原数写入结论，也未将窗外的其他提交归到 03-09。Ch30 与 Ch39 读现有具体段落，均无引用此被撤回的数字。

PRE 由主会话校准：#5328（核心状态表示与 API 恢复约束）和 Answer.AI 纠错（同家族新公开更正、不重评原机制）保留；Answer.AI 原发的晚转载、周五榜重复存档、Gemma-Ko 具体上传日、Seed 目录日期均不作为 03-09 新发。余下有纠错、接口或安全变化信号的排除见上表，不用口号替代精确变化；待独立复核者抽检与主日报回执。
