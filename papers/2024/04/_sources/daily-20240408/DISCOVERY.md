# 2024-04-08 Daily：原始发现与停点

- 目标公开日：北京时间 2024-04-07（周日）。定点核查 2026-12-03 10:50～10:59（+08:00）；历史截面经实际回读后按本日窗口过滤，不沿用其他日报的候选或零结果。
- 受限范围：只做日常来源及时窗内具名触发；无 Weekly、Catchup 或 AI for Science；腾讯混元和指定 OpenReview 路径及等价入口维持暂停。

## arXiv：两个原榜夹核，未将公告两侧展开为筛选队列

[官方公告表](https://info.arxiv.org/help/availability.html#announcement-schedule)列的是美东时间。周四 2024-04-04 20:00 EDT 按日程对应北京 04-05 08:00；周日 2024-04-07 20:00 EDT 对应北京 **04-08 08:00**，都不是本窗。这里换算的是排程，不是每篇的公开时刻。

复核恢复包脚本 `find-board.rb` 的两端输出，停在页面标题、新稿/跨列/修订三组及完整分页计数：

| 原榜捕获 | 榜头日期 | 新稿 / 跨列 / 修订 | 原件 SHA-256 |
| --- | --- | --- | --- |
| [20240405043353](https://web.archive.org/web/20240405043353id_/https://arxiv.org/list/cs/new) | Fri, 5 Apr 24 | 339 / 39 / 235 | `2defd92f6878d5a6a89e0f9d408a2c2bef1c5d05ec39e853cc6684d572d694b2` |
| [20240408225509](https://web.archive.org/web/20240408225509id_/https://arxiv.org/list/cs/new) | Mon, 8 Apr 24 | 252 / 25 / 213 | `c741a8662bdc4a91d1d3f550b32a098951b841834add39e5d22b94c2b5528626`（gzip 原件） |

12 个合同分类均受此常规公告边界约束；不扫两侧标题来填周末，不把邻日条目、作者提交记录或第三方索引日期当作日内公开。无需以 DataCite 重建不存在的常规榜；有界具名检索也没有需要用 DOI 最晚界来解消的本日 arXiv 身份问题。

## 官方机构切片

日期变体为 `2024-04-07`、`April 7, 2024` 和 `2024年4月7日`；检索以 04-06～04-08 日期锚点和 `LLM / training / inference / model release / multimodal / research / Agent` 为主题，仅查看首批返回线索并回原件。机构有可恢复的日期段就核该段；搜索命中数和现行首页不单独当作历史覆盖。

| 入口 | 实查范围与停止位置 |
| --- | --- |
| OpenAI | [Research](https://openai.com/research/)和[官方 RSS](https://openai.com/news/rss.xml)；按 XML `item/pubDate` 转北京时间看 04-04～04-15：04-04 fine-tuning API、04-05 Klarna、04-14 OpenAI Japan，区间内 04-07 无可见条目。RSS 的整点字段只用于归档日，不是实际公开时刻。 |
| Anthropic | [Research](https://www.anthropic.com/research)与 [Alignment 新闻存档](https://www.anthropic.com/news?subjects=alignment)的可见切片、限定官方域的当窗主题补查。窗前 [04-02 可靠性文章](https://www.anthropic.com/research/many-shot-jailbreaking)只核日期，未采用操作性内容；另一个具名 [Circuits Updates](https://www.anthropic.com/research/circuits-updates-april-2024)由 `article:published_time` / `datePublished` 定为 04-26，不以同月命中入窗。 |
| Google | [DeepMind News p9](https://deepmind.google/blog/page/9/)可见 [SIMA](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/)（03-13）与 [AI 助手研究](https://deepmind.google/blog/the-ethics-of-advanced-ai-assistants/)（04-19）；[Google Research 三月档](https://research.google/blog/2024/03/)旧段到 03-29，[四月档](https://research.google/blog/2024/04/)最早 04-09，停于月末/月初相邻日期。[论文目录](https://research.google/pubs/)只补有界的当日主题线索。 |
| Meta / FAIR | [Research](https://ai.meta.com/research/)和 [Blog p8](https://ai.meta.com/blog/?page=8)历史可见块从 [SceneScript](https://ai.meta.com/blog/scenescript-3d-scene-reconstruction-reality-labs-research/) 03-20 至 [OpenEQA](https://ai.meta.com/blog/openeqa-embodied-question-answering-robotics-ar-glasses/) 04-11；另查 [MTIA 原文](https://ai.meta.com/blog/next-generation-meta-training-inference-accelerator-AI-MTIA/)为 04-10，均不计入本窗。 |
| Qwen | [Blog p8](https://qwenlm.github.io/blog/page/8/)的 [Qwen1.5-32B](https://qwenlm.github.io/blog/qwen1.5-32b/)发布日期 04-02，后续可见下一历史话题卡为 04-16。直接读取 [base](https://huggingface.co/api/models/Qwen/Qwen1.5-32B/commits/main) 和 [chat](https://huggingface.co/api/models/Qwen/Qwen1.5-32B-Chat/commits/main) 精确提交列表：base 权重上传 04-03T09:03:04Z，chat 为 04-03T20:10:45Z（北京 04-04）；可见提交无北京 04-07。 |
| DeepSeek | [官网](https://www.deepseek.com/)和[更新日志](https://api-docs.deepseek.com/updates/)，以 [VL](https://github.com/deepseek-ai/DeepSeek-VL)及 [V2 新闻](https://github.com/deepseek-ai/DeepSeek-V2#2-news)定点夹核，未获覆盖本日的官方技术发布目录。 |
| Moonshot | [平台博客](https://platform.kimi.com/blog)旧端 05-29，另以 [MoonshotAI](https://github.com/MoonshotAI)定点查看早期长上下文与 API 线索；不能用组织仓库代替 04-07 日目录。 |
| 腾讯混元 | 暂停，未访问。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research)现行“全部”目录与[发布说明](https://docs.z.ai/release-notes/new-released)；[GLM-4](https://github.com/zai-org/GLM-4)、[CogView3](https://arxiv.org/abs/2403.05121)只作具名时段锚点；现行段未恢复当日。 |
| Seed | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、2024 官方 [论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)与 [博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)原始响应，`x-tt-locale: US`；实际分页差额见下。 |
| ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)现存历史入口；[季度官方披露](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2024-results)无本日技术切片，不能作覆盖。 |
| MiMo | [官网](https://mimo.xiaomi.com/)、[MiMo 首代仓](https://github.com/XiaomiMiMo/MiMo)建于 2025-04、[作者技术稿](https://arxiv.org/abs/2505.07608)为 2025-05；2024 本窗不适用。 |
| MiniMax | [英文](https://www.minimax.io/blog)／[中文](https://www.minimaxi.com/blog)站、[组织](https://github.com/MiniMax-AI)与 [Agent 技术博客](https://agent.minimax.io/docs/techblog)当前可见入口；[abab6.5](https://www.minimax.io/news/abab65-series)准确原文日期为 04-17，不以邻项推断本日无发布。 |

Seed 原始响应的 `sub_article_list`：论文 token 0/20/40 实返 19/18/10（`total=52`）；博客 0/20 实返 2/0（`total=31`）；均在 `has_more=false`、`next_page_token` 为空时停止。共 49 个实返日期，以 `ArticleMeta.PublishDate` 毫秒换算到 +08:00，其中无 04-07；论文末页可见的 `ArticleID=75`（03-20）与 `74`（04-09）仅给日期边界，不能填实返差额，也不代表这些论文的首次公开日。

## 具名触发与代表性筛选

llama.cpp 的历史提交切片，仅对 SYCL IQ 兼容、紧邻的构建/后端路径及公开 API 纠错线索回读 exact commit、PR 和 issue。较宽的 GitHub API 查询返回 403；网页嵌入事件字段、精确源码和原始 patch 可用，不把网页标题的当地日期或邮件头当合入时刻。仅个别项需要回上游原件确认已有机制。

| 原始材料 | 日期字段和处置 |
| --- | --- |
| [llama.cpp #6521](https://github.com/ggml-org/llama.cpp/pull/6521) | 公开合入 `2024-04-07T02:56:00Z`（北京 10:56），邮件头早 1 秒不作为公开时间。最终 [d4f220a patch](https://github.com/ggml-org/llama.cpp/commit/d4f220a5ccdc6308173c1a31fad21d7c3fbc96c1.patch)核对类型转换、点积分派与资格判断后入选。README 的格式支持表不单独证明实机能力。 |
| [llama.cpp #6457](https://github.com/ggml-org/llama.cpp/pull/6457) | 合入 `2024-04-07T11:05:40Z`，北京 19:05。[9472bce patch](https://github.com/ggml-org/llama.cpp/commit/9472bce30800a581071478a839bf93abf404c893.patch)只改 README-sycl 的 configure/build 说明；未改工程构建逻辑、算子或性能约束，不把说明更正视为执行机制发布。 |
| [llama.cpp f77261a](https://github.com/ggml-org/llama.cpp/commit/f77261a7c525fa1fa47b18a3d78cd308ae41cafc) | `committedDate` 为 `2024-04-07T17:05:40+03:00`（北京 22:05）。对旧 CUDART 不编译带 `cudaHostRegisterReadOnly` 的分支并显式返回 false；[上游 Whisper #2020](https://github.com/ggerganov/whisper.cpp/pull/2020)在 04-04T12:49:24Z 已公开同一兼容逻辑。llama 的同步是本窗独立事件，但没有新增进程级机制或 LLM 端到端证据。 |
| [llama.cpp #6513](https://github.com/ggml-org/llama.cpp/pull/6513) | GritLM 支持最终合入 `2024-04-07T17:33:59Z`，北京 **04-08**；仅日期排除，不评相邻日实现。 |
| [llama.cpp #6475](https://github.com/ggml-org/llama.cpp/issues/6475) | 初报 `2024-04-04T09:54:30Z`；04-07T01:44:53Z 的当事人跟帖重复批处理 API 的 logits 位置传参解释、指向 [#6519](https://github.com/ggml-org/llama.cpp/pull/6519) 的拟议修订，未新增本窗对照，不能从误用推断合批数值退化。其最终合入 `2024-04-08T13:02:30Z` 属北京 04-08，不能倒填本窗。 |
| [TensorRT-LLM #1413](https://github.com/NVIDIA/TensorRT-LLM/issues/1413) | JSON `createdAt=2024-04-07T14:12:18Z`（北京 22:12）；用户报告旧 Triton 24.03 容器中 Python import 不成功，不是新的容器发布或机制修复。首个区分 runtime backend 与 Python 构建包的社区跟帖 17:47:18Z 已属北京 04-08；官方维护者 04-09 才明确范围，均不归到本窗。 |
| [NeuralSynthesis-7B 榜单修订](https://huggingface.co/Kukedlc/NeuralSynthesis-7B-v0.1/commit/abc4f35f2835722152eb1ec984d59ee4928320b6) | [官方工件提交列表](https://huggingface.co/api/models/Kukedlc/NeuralSynthesis-7B-v0.1/commits/main)显示 `2024-04-07T01:14:43Z` 的 “Adding Evaluation Results” 补榜单信息；合并原卡与权重是前一日。新榜单没有相同预算的合并基线或独立消融，不能归因为 Model Stock 的机制增量。 |

停点：已完成上述有界核查、候选证据与 Books 比对；[日报 §5](../../08/README.md#5-缺口与下一步)列外部恢复条件，[§6](../../08/README.md#6-复核)由非作者验收。
