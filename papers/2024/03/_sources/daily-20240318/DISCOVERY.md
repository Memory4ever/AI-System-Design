# 发现与筛选 — Daily 2024-03-18

接力 `ASD-DAILY-2024-0304-RELAY`。目标是 2024-03-17 北京时间自然日，UTC 半开区间 `[2024-03-16T16:00:00Z, 2024-03-17T16:00:00Z)`。2026-12-03 08:14～08:21 +08:00 取得或复核以下原始入口及目标切片。不扫描 Weekly 来源、Catchup、已暂停的腾讯混元或具名 OpenReview 材料；没有从旧 Weekly 反推候选。

## 机构与补检

| 来源 | 实际入口、停止位置及初筛 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 [官方 News RSS](https://openai.com/news/rss.xml)。解析 `rss/channel/item/pubDate` 的 03-15～03-20 邻域，近端三个条目均为 `Mon, 18 Mar 2024 07:00:00 GMT`（BJT 03-18 15:00）：[Superhuman](https://openai.com/index/superhuman)、[Holiday Extras](https://openai.com/index/holiday-extras)、[Salesforce](https://openai.com/index/salesforce)，非当日技术首发；研究补检的 [Sora 原始正文](https://openai.com/index/video-generation-models-as-world-simulators/) 为 02-15。并未把当前 Research 首页当历史目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Newsroom 模型/机制的近邻定位](https://www.anthropic.com/news)；能回指的 [Claude 3 Haiku 原发](https://www.anthropic.com/news/claude-3-haiku)为 03-13。定点到 03-16～03-18 官网页，不把现在的专题分类当历史全档。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Blog p8](https://deepmind.google/blog/?page=8)/[p9](https://deepmind.google/blog/?page=9)与 [Google Research 2024-03](https://research.google/blog/?year=2024&month=3)。月档紧邻 03-15 与 03-18；[SIMA 原发](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/) 03-13、[MELON 博文](https://research.google/blog/melon-reconstructing-3d-objects-from-images-with-unknown-poses/) 标 03-18、[ScreenAI 博文](https://research.google/blog/screenai-a-visual-language-model-for-ui-and-visually-situated-language-understanding/) 标 03-19；不把相邻博文误为本窗论文。只浏览与多模态、基础模型及训练／推理相关主题。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 与 [Blog p8 的 2024 可见切片](https://ai.meta.com/blog/?page=8)，限定模型和多模态；最近可回指的 [SceneScript 原发](https://ai.meta.com/blog/scenescript-3d-scene-reconstruction-reality-labs-research/) 为 03-20，不拉入本窗。 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/) 及相邻 [p9](https://qwenlm.github.io/blog/page/9/)；跨越本窗的原件为 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/) 02-04 和 [Qwen1.5-MoE](https://qwenlm.github.io/blog/qwen-moe/) 03-28。 |
| SRC-DEEPSEEK | [官网 News](https://www.deepseek.com/news)、[API 变更](https://api-docs.deepseek.com/updates/) 并不是早期完整目录；有限核查 [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM)、[DeepSeek-MoE](https://github.com/deepseek-ai/DeepSeek-MoE)、[DeepSeek-Math](https://github.com/deepseek-ai/DeepSeek-Math) 版本边界，均已有早于本窗发行线索。精确官方域补检未定位本窗设定所需的新正文。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)、[变更记录](https://platform.kimi.com/blog/posts/changelog)、[MoonshotAI GitHub](https://github.com/MoonshotAI)。现行历史快速抵达晚于本窗的段落；以 `Kimi / Moonshot / long context / 2024-03-17` 官方域回查而非遍历所有仓库。 |
| SRC-TENCENT-HUNYUAN | 用户暂停；未访问、未替代。 |
| SRC-ZAI | 首查[官方 Research](https://www.zhipuai.cn/zh/research)，补查[里程碑](https://www.zhipuai.cn/en/about)、[GLM-4 项目](https://github.com/zai-org/GLM-4)与[官方发布说明](https://docs.z.ai/release-notes/new-released)。近端代际边界为 2024-01 GLM-4 与 2024-06 开放 9B，新闻归档不是日级全量。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Public Papers](https://seed.bytedance.com/en/public_papers)与[组织项目](https://github.com/ByteDance-Seed)；年度接口实得与标称条数不符，详见下一节。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[作者仓库](https://github.com/PaddlePaddle/ERNIE)和 [百度发稿 ERNIE 4.0](https://www.prnewswire.com/news-releases/baidu-launches-ernie-4-0-foundation-model-leading-a-new-wave-of-ai-native-applications-301958681.html)（2023-10-17）。当前 README 与近期博客非当时版本；官方域窗内补检没有可回指另一原件。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)、[首代作者项目](https://github.com/XiaomiMiMo/MiMo)和[首代技术报告 v1](https://arxiv.org/abs/2505.07608v1)均指向 2025；本窗不适用。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)与 [MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01)。最近可回指的 [abab6.5 原发](https://www.minimax.io/news/abab65-series)是 04-17；未用后来目录填回未经核实的本窗。 |

补检停在一轮有界搜索结果：`after:2024-03-16 before:2024-03-19` 与相关官方域，主题为语言模型、训练、推理、多模态及 `model release / open weights / long context`，另搜 `"March 17, 2024" "language model"`。不把索引日期、报道日期或客户案例作为研究发布。除 Grok-1 外，具名的 MM1 [作者页面](https://machinelearning.apple.com/research/mm1-methods-analysis-insights)仍只标月份；[arXiv v1](https://arxiv.org/abs/2403.09611v1)已有 03-15 公告证据和 [03-16 日报](../../16/README.md#mm1)记录，03-17 的报道不重开。未发现需要启动会议、协议、新评测轮次或其他按需项目的具体信号。

## Seed 目录的分页停止点

使用已取得的同一官方英语 2024 年 API 目录原件（请求头 `x-tt-locale: US`），只按 `ArticleMeta.ArticleID`、`PublishDate`（毫秒转北京时间）定位 03-17。[论文起页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) token 0/20/40 依次返回 19/18/10 条；`total=52`，token 40 的 `has_more=false`、`next_page_token=""`。[博客起页](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) token 0/20/40 返回 2/0/0 条；`total=31`，token 20 已结束、40 为空。可见论文临界日期：ID 220 的字段 `1710000000000` 为 BJT 03-10（所链论文却是 `2503.07906`，不能当真实首公开日），ID 75 的 `1710864000000` 为 BJT 03-20；可见博客在 10 月和 12 月。没有 03-17 目录日期不等于没有 03-17 发布，缺档按报告 §5 隔离。

## arXiv 公告与登记

1. [arXiv 官方日程](https://info.arxiv.org/help/availability.html)的常规 ET 公告为周日到周四 20:00；这一天的 BJT 时区转换用 EDT (UTC−04)。ET 周日 20:00 是 BJT 周一 08:00，非目标周日。核验 [2024-03-18 00:21:58 UTC 的完整 CS 历史榜](https://web.archive.org/web/20240318002158id_/https://arxiv.org/list/cs/new)，仍见 `New submissions for Fri, 15 Mar 24`、`Cross-lists for Fri, 15 Mar 24`、`Replacements for Fri, 15 Mar 24`，分组为 420/50/268 行，下载 SHA-256 `918d4969cb521a7d4156c514e21fa68ae3c40948bfb59cba6549a232df47d335`。捕获日不能当所载批次日，未把相邻榜队列引入本窗。
2. [本窗 DataCite](https://api.datacite.org/dois?client-id=arxiv.content&state=findable&query=registered%3A%5B2024-03-16T16%3A00%3A00.000Z%20TO%202024-03-17T15%3A59%3A59.999Z%5D&page%5Bsize%5D=2)在 `client-id=arxiv.content`、`state=findable`、`page[size]=2` 条件返回 `meta.total=0,data=[]`。[同条件周五对照](https://api.datacite.org/dois?client-id=arxiv.content&state=findable&query=registered%3A%5B2024-03-14T16%3A00%3A00.000Z%20TO%202024-03-15T15%3A59%3A59.999Z%5D&page%5Bsize%5D=2) 869，例 `10.48550/arxiv.2403.09563`、`registered=2024-03-15T01:53:34Z`；[周一对照](https://api.datacite.org/dois?client-id=arxiv.content&state=findable&query=registered%3A%5B2024-03-17T16%3A00%3A00.000Z%20TO%202024-03-18T15%3A59%3A59.999Z%5D&page%5Bsize%5D=2) 882，例 `10.48550/arxiv.2403.10481`、`registered=2024-03-18T02:20:00Z`。正控只查总数和字段，不打开窗外论文。
3. 零批次检查先于分类，覆盖登记的 CL/LG/DC/AI 及 CV/RO、AR/PL、OS/PF、IR/MA 主题切片，无当日本榜可逐标题补检；不建立整类待办，不用 `submittedDate` 替换公开日。[DataCite 的 registered 字段](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)不是任意修订或站外发布的时间戳。补检未得需另核的本窗 arXiv 个案。

## Grok-1 上传不等于公开

| 原件 | 可确认事实 | 不能证明 |
| --- | --- | --- |
| [现官网公告](https://x.ai/news/grok-os)和 [历史 x.ai 正文](https://web.archive.org/web/20240317233521id_/https://x.ai/blog/grok-os) | 显示 Mar 17, 2024；公告对外明确发布 Grok-1 基础权重与架构，而非聊天微调模型。旧 URL 的 [CDX](https://web.archive.org/cdx/search/cdx?url=x.ai%2Fblog%2Fgrok-os&from=20240317&to=20240318&output=json&filter=statuscode%3A200) 所得最早 200 捕获为 `20240317194647`（BJT 03-18 03:46:47），另一正文捕获为 `20240317233521`。 | 日级文案或模板午夜不能直接当 BJT 或实际发布时刻；CDX 首次捕获只是可见上界。 |
| [作者 @grok 原帖](https://x.com/grok/status/1769441648910479423)及 [X 的公开嵌入返回](https://publish.twitter.com/oembed?url=https%3A%2F%2Fx.com%2Fgrok%2Fstatus%2F1769441648910479423) | 公开宣布权重；由帖子 ID 换算 `2024-03-17T19:12:18.393Z`（BJT 03-18 03:12），与历史公告捕获落在相同北京时间自然日。 | 一条宣布不证明所有托管渠道同一时刻转为公开。 |
| [初始代码 GitHub commit](https://github.com/xai-org/grok-1/commit/be76c959faa3ee0a6b5fa6770b793ab6e7c9abab)和[时钟 API](https://api.github.com/repos/xai-org/grok-1/commits/be76c959faa3ee0a6b5fa6770b793ab6e7c9abab) | message 为 initial code，提交者时钟 `2024-03-17T18:11:31Z`（BJT 03-18 02:11:31），作者时钟 `2024-03-14T22:03:58Z`；版本内容含加载与示例推理，未声明包含训练栈。 | Git 时钟不是公开仓库可见性、push 或权重可下载时间。 |
| [作者权重库 API](https://huggingface.co/api/models/xai-org/grok-1)、[分片上传原件](https://huggingface.co/xai-org/grok-1/commit/767f1ea23d9a86abba8be38e6ef1968ca246c0d6)、[权重项目历史快照](https://web.archive.org/web/20240317223339id_/https://huggingface.co/xai-org/grok-1) | 库 `createdAt=2024-03-17T05:47:21Z`，`tensor00769_000` 上传 `10:13:20Z`，两者在 BJT 03-17；作者权重卡的外部快照 `22:33:39Z` 见到权重库及 int8 checkpoint 说明，已是 BJT 03-18。 | 库创建、分片上传或今日能读取旧 commit，均不能证实那个时点公众能匿名获取完整 checkpoint。追溯上界须保留；不外推权重量化质量、部署性能或训练细节。 |
| [llama.cpp #6120](https://github.com/ggml-org/llama.cpp/issues/6120)及 [原始评论](https://github.com/ggml-org/llama.cpp/issues/6120#issuecomment-2002632072) | issue `created_at=2024-03-17T20:31:28Z`，含 Grok 模型支持请求；带原作者权重链接的独立评论为 `22:03:14Z`，均在 BJT 03-18。第三方 contemporaneous 引用仅证其时已指向公开线索。 | issue 并不是 runtime 落地、兼容性或硬件能力测量；不能用后来编辑的 issue 正文回填全部链接的起始时间。 |

准入校准：匹配版本的实际发布没有确认落在本窗；上传线索隔离，已经确认的作者公开宣布交给后一日判断。没有从部署示例或参数量推出工程收益。由 [Ch21](../../../../../books/part-02-model/21-moe.md) 和 [Ch59](../../../../../books/part-06-ai-infrastructure/59-model-registry.md) 检查现有设计边界，无需为这个未定日线索修改 Books。

## llama.cpp 的实际按需范围

由具名 Grok 支持关联作一次有界主分支核查：[查询页](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-16&until=2024-03-18) `payload.commitsRefRoute.commitGroups` 给出 18 行，`filters.pagination.hasNextPage=false`、`hasPreviousPage=false`，末行 `a56d09a4`。以 `committedDate` 的明确偏移换算，BJT 03-16 5 条、03-17 0 条、03-18 11 条、03-19 2 条；03-16 的末次 BJT 23:52:02（`c47cf414`），03-18 首次 BJT 01:12:22（`dc0f6125`）。`pushedDate` 全为 null，故仅将本页用作主分支提交的定向检查；对 issue 自身用 GitHub 事件钟，不把窗外需求单当作窗内实现。未把历史主分支附近条目逐份扫进队列。
