# 2024-03-31 Daily 原始发现与筛选

独立历史补跑：报告日 2024-03-31，公开日期窗为北京时间 2024-03-30，检查时间 2026-12-03T10:05:05+08:00。只保留模型能力形成、训练、推理、平台、多模态/World Model/VLA 与 Agent 的事件切片；不纳入 AI for Science，未扫 Weekly 来源、未用 Catchup，未访问暂停的混元来源或具名 OpenReview 暂停项。原件包括当日核验的官方网页及按窗口挑取的官方网页存档，不以其他报告正文恢复发现。

## arXiv：无常规批的证据

[官方公告表](https://info.arxiv.org/help/availability.html)与[项目所引官方历史版](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)说明公告和发号规则。此处相邻安排在美东夏令时周四（03-28）20:00 EDT 和周日（03-31）20:00 EDT，对应北京 03-29 和 04-01 的早间。本窗周六不落在常规安排。前后真实 CS 原榜验证组标题，不拿抓取日期或 arXiv 提交日当成公开日。

| 原榜组标题 | 完整捕获 | New/Cross/Replacement | SHA-256 |
| --- | --- | --- | --- |
| 29 March 2024 | [20240329190813id_](https://web.archive.org/web/20240329190813id_/https://arxiv.org/list/cs/new) | 385 / 48 / 251 | `474df80f587abb1a0c3f61e82c6908ec8799746e4478e51debf79d1cca61cd72` |
| 1 April 2024 | [20240402020025id_](https://web.archive.org/web/20240402020025id_/https://arxiv.org/list/cs/new) | 287 / 36 / 210 | `3bd3d23cb624c0ac57c35b7643ce6f09e916cae0f468965dbfa1808e33110c55` |

按三个组页眉和页尾条数判定已到原榜末端。只用两榜夹核日程和定点查 [Jamba v1](https://arxiv.org/abs/2403.19887v1)，不扫描邻日分类或逐项阅读。日期批证据适用于清单主题切片：CL/LG（架构、训练、优化、长上下文）、DC/AR/PL/OS/PF（服务、计算、状态、并行）、AI/IR/MA（推理、检索和协作）、CV/RO（多模态、世界模型和 VLA），不是各分类论文的逐篇命中数。

[DataCite REST](https://api.datacite.org/dois) 以 arXiv 原登记方的 `registered` 补查是否还有需要恢复的例外；[字段释义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)区分登记与创建。实际 GET 的 URL 参数是 `query=client.id:arxiv.content AND registered:[<UTC start> TO <UTC end>]`、`page[size]=3`（04-01 对照取 `1`）。右端取秒精度当天最后一秒，以下为 `meta.total`，并非只读首条作断言。

| 北京日 | UTC 查询边界（闭区间、秒精度） | 登记数 | 正对照样本 |
| --- | --- | ---: | --- |
| 2024-03-29 | 2024-03-28T16:00:00Z ～ 2024-03-29T15:59:59Z | 835 | [10.48550/arxiv.2403.19568](https://api.datacite.org/dois/10.48550/arxiv.2403.19568)，`registered=2024-03-29T02:32:07Z`，findable |
| 2024-03-30 | 2024-03-29T16:00:00Z ～ 2024-03-30T15:59:59Z | 0 | 无可分页的命中 |
| 2024-04-01 | 2024-03-31T16:00:00Z ～ 2024-04-01T15:59:59Z | 676 | [10.48550/arxiv.2403.20299](https://api.datacite.org/dois/10.48550/arxiv.2403.20299)，`registered=2024-04-01T02:10:38Z`，findable |
| 2024-04-02 | 2024-04-01T16:00:00Z ～ 2024-04-02T15:59:59Z | 1300 | [10.48550/arxiv.2404.01256](https://api.datacite.org/dois/10.48550/arxiv.2404.01256)，`registered=2024-04-02T05:37:09Z`，findable |

登记查询只支持本窗未见例外登记，不替代公告、不给任何版本分配首公开日，不将 `created` 改称公告时间。正对照用于证明查询有实际登记数据；与原榜不是同一计量口径。

## 每日机构入口

入口和近窗邻项按来源 ID 核对。补检限定 03-29 至 04-01 的日期写法（`2024-03-30`、`March 30, 2024`、`2024年3月30日`）及官方网站上的 language model、multimodal、training/inference、long context、release/技术报告语义；以首批结果筛线索并回原件，不把搜索索引当档案。以下止于近窗分界、截断点或列表末；不延伸未具名的邻日论文。

| 来源 | 原始入口、核对范围与停点 |
| --- | --- |
| OpenAI | [Research](https://openai.com/research/) 与 [RSS](https://openai.com/news/rss.xml) XML `item/pubDate`：03-28 Zelma，03-29 Voice Engine，04-01 Oscar/Instant ChatGPT，04-02 Harvey。Voice Engine [原文](https://openai.com/index/navigating-the-challenges-and-opportunities-of-synthetic-voices/) 明示 03-29；RSS 为 `Fri, 29 Mar 2024 00:00:00 GMT`，仅作同日交叉，不把午夜理解为作者披露时刻。 |
| Anthropic | [Research](https://www.anthropic.com/research)、[News 历史归档](https://www.anthropic.com/news?subjects=alignment)可见历史索引段：03-13 Haiku、03-19 Vertex、03-20 合作、03-25 第三方测试、04-02 Alignment 研究；以该日期带和 `site:anthropic.com` 的近窗技术主题查询收窄，未见当窗技术原件。 |
| Google AI | 按 [DeepMind Research](https://deepmind.google/research/) 的新闻历史页原件（可见 2024-01～09 段）只查 3、4 月：3 月 SIMA/TacticAI，4 月 [The ethics of advanced AI assistants](https://deepmind.google/blog/the-ethics-of-advanced-ai-assistants/) 04-19；其余从 [Publications](https://deepmind.google/research/publications/) 按同窗主题补线索。Google Research [3 月](https://research.google/blog/2024/03/)存档首项 03-29、[4 月](https://research.google/blog/2024/04/)最早 04-09；[论文入口](https://research.google/pubs/)同域定点按日期和模型/多模态/训练推理补查，没出现当窗待审线索。未把 03-29 天气研究算作项目候选。 |
| Meta / FAIR | [Research](https://ai.meta.com/research/) 与 [Blog 第 8 页](https://ai.meta.com/blog/?page=8) 的历史条目，03-20 SceneScript、04-11 OpenEQA 之间未见适用技术原文；对 `ai.meta.com/blog` 日期和 LLM/FAIR 关键词补检。 |
| Qwen | [官方 Blog 第 8 页](https://qwenlm.github.io/blog/page/8/)相邻条目是 03-28 Qwen1.5-MoE 与 04-02 Qwen1.5-32B。以各条 `+0800` 日期为准，未将正文中的评测采样日改作发布日期。 |
| DeepSeek | [官方站](https://www.deepseek.com/)，[VL](https://github.com/deepseek-ai/DeepSeek-VL)官方仓历史可见 03-07 建仓，[V2](https://github.com/deepseek-ai/DeepSeek-V2)为 04-22 建仓，均只作所见工件上下界线索；定点查 March 2024 官方模型发布，[API Change Log](https://api-docs.deepseek.com/updates/)回到 05-17 的早端。未见当窗具名发布，不把仓创建字段叫公告时间。 |
| Moonshot | [平台博客](https://platform.kimi.com/blog)可见最早 05-29，复核[官方组织仓](https://github.com/MoonshotAI)的模型/长上下文条目与 `site:platform.kimi.com`、`site:moonshot.cn` 的近窗公开线索；未恢复 03-30 官方发布索引或具名新技术原件。 |
| 腾讯混元 | 不访问原站，不用等价来源替代；按授权暂停。 |
| Z.ai | [研究目录](https://www.zhipuai.cn/zh/research)现行可见段非 2024 年；[里程碑](https://www.zhipuai.cn/en/about)列 2024 年 1 月 GLM-4，[官方 GLM-4 仓](https://github.com/zai-org/GLM-4)为 05-15 建仓；[现行发布说明](https://docs.z.ai/release-notes/new-released)无可用的 03-30 索引。同域补检只限 GLM 正式技术发布，未恢复当日原件。 |
| 字节 Seed | [Research](https://seed.bytedance.com/en/research)与[论文目录](https://seed.bytedance.com/en/public_papers)当前默认段为新版；[官方组织](https://github.com/ByteDance-Seed)与 2024 年作者工件定点补查：[Seed-TTS 评测工件](https://github.com/BytedanceSpeech/seed-tts-eval)建仓 06-03；本报告不能以现行目录和这个后发工件取代本窗发布清单。 |
| 百度 ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)当前呈现较新 6 条；[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)现行页为 4.5/ERNIEKit，[百度年报](https://ir.baidu.com/static-files/aa26913e-2e09-4ca2-be14-ce655b68adac)列 4.0 Turbo 于 2024-06。补检限定在文心模型发布和技术报告，不将 Q1 商业披露作研究发布。未恢复 03-30 所属历史页。 |
| 小米 MiMo | [官方项目](https://github.com/XiaomiMiMo/MiMo)仓页 `createdAt=2025-04-26T09:31:17.000Z`，与[现行项目入口](https://mimo.xiaomi.com/)的家族一致，2024 年 3 月本来源不适用。 |
| MiniMax | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)技术博客、[GitHub](https://github.com/MiniMax-AI)与[Agent 技术博客](https://agent.minimax.io/docs/techblog)均为较新目录。用同域具名 2024 模型线索找到 [abab6.5](https://www.minimax.io/news/abab65-series) 04-17 官方原页；没有取得 03-30 的历史条目清单，也不能由后发模型推断当日无事件。 |

Seed 定点补证：复用 [官方 2024 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) 与 [博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) 的原始回包，`x-tt-locale: US`。论文游标 0/20/40 实返 19/18/10，声明 52，末页 `has_more=false`；博客游标 0/20 实返 2/0，声明 31，末页 `has_more=false`。`ArticleMeta.PublishDate` 从毫秒按北京时间换算，49 条可见记录无 `2024-03-30`；缺少 5/29 条的身份和日期，未虚补。可获得完整的官方页或具名当日正文才重开该差额。

## 具名触发、跨源边界和排除

| 线索及原始身份 | 核对与处置 |
| --- | --- |
| [llama.cpp #6396](https://github.com/ggml-org/llama.cpp/issues/6396)（正确性信号） | 原始创建 `2024-03-30T09:32:12Z`，为当窗实际触发。阅读 issue 主体、项目标签、时间线：报告者提出 Windows CLI 输入的编码契约不一致，并给出局部观测；项目标为 `bug-unconfirmed`，后来因不活跃关闭。无可归入本窗的确认修复或对照，不把入口兼容性报告写成分词器机制变更或广泛故障。 |
| [llama.cpp #6394](https://github.com/ggml-org/llama.cpp/discussions/6394)（发布约束线索） | GitHub 原始日期 `2024-03-30T08:30:20Z`；对版权标注和许可的讨论，维护者当日确认维持现有 MIT 立场，不含新运行机制、可确认的发布约束改变或新的系统证据。 |
| [llama.cpp #613](https://github.com/ggml-org/llama.cpp/pull/613)（日期同月日） | 会议幻灯仅显示 `Mar 30`；原 PR 初始时间为 `2023-03-29T23:51:39Z`，三月的原讨论是 2023 年，非本年度。 |
| [March Papers: Low-Rank Galore & 1.58-Bit Weights](https://graphcore-research.github.io/2024-03-30-potm/) | 厂商原文是 03-30 的二次研究导读。五节分别链接 GaLore、BitNet b1.58、DiPaCo、Massive Activations、G-Retriever；核心结论来自被解读的旧论文，未发现能把某个评价边界改判的自有对照或新机制，不把解读事件当论文重发。 |
| [Smaug-72B-v0.1-bpw5 精确工件](https://huggingface.co/blockblockblock/Smaug-72B-v0.1-bpw5/tree/3c3b14e4cf3033769f167464ad22a9d2eba1ee99) | [官方托管提交接口](https://huggingface.co/api/models/blockblockblock/Smaug-72B-v0.1-bpw5/commits/main)显示 `3c3b14e4` 上传于 `2024-03-29T21:41:00Z`，北京为 03-30；初始仓 `f3b82047` 已在 03-16。精确树包含权重分片及配置，[该次模型卡](https://huggingface.co/blockblockblock/Smaug-72B-v0.1-bpw5/blob/3c3b14e4cf3033769f167464ad22a9d2eba1ee99/README.md)沿用 [Smaug 原论文](https://arxiv.org/abs/2402.13228)的训练和评价叙述，无该工件的新量化机制或可归因评价。可确认上传事件，不能把旧模型排行榜重记为 5-bit 结果。 |
| [Marlin 原仓](https://github.com/IST-DASLab/marlin)与 [AutoGPTQ v0.7.0 官方 release](https://github.com/AutoGPTQ/AutoGPTQ/releases/tag/v0.7.0) | 03-30 [TDS 文章](https://medium.com/data-science/marlin-nearly-ideal-inference-speed-for-4-bit-large-language-models-feb0b610dd8e)为具名第三方解读。AutoGPTQ 发布原件于 `2024-02-16T13:10:08Z`，明示集成原仓 FP16×INT4 kernel，是公开早于本窗的证据；[原仓近窗 commit 列表](https://github.com/IST-DASLab/marlin/commits/master/?since=2024-03-24&until=2024-04-01)无本窗提交，仅作辅助停止依据。文章不是原工件当窗发布，也不据此采用宣传中的峰值数字。 |
| [Jamba 作者技术公告](https://www.ai21.com/blog/announcing-jamba/)与 [2403.19887v1](https://arxiv.org/abs/2403.19887v1) | 03-30 日期来自第三方聚合，作者披露为 03-28；arXiv v1 实际提交 `2024-03-28 23:55:06 UTC`，不是公开日期，[04-01 CS 榜](https://web.archive.org/web/20240402020025id_/https://arxiv.org/list/cs/new) New 组可核同 ID。首公开、提交和公告分别判断，不搬已有归属。 |
| [xFormers v0.0.25.post1](https://github.com/facebookresearch/xformers/releases/tag/v0.0.25.post1)的分发事件 | GitHub release 时间 `2024-03-29T14:05:53Z`（北京 03-29），明示 wheel 依赖 PyTorch 2.2.2；[PyPI 版本原件](https://pypi.org/pypi/xformers/0.0.25.post1/json)列 9 个文件，`requires_dist` 同样锁定 `torch==2.2.2`。最早的 wheel 是 `xformers-0.0.25.post1-cp310-cp310-manylinux2014_x86_64.whl`，`upload_time_iso_8601=2024-03-29T16:19:46.279410Z`（北京 03-30）。本窗分发落实前日同版构建约束，不提供新的性能或执行路径判断。只核此版本，不扫组外工程发布。 |

停止条件：常规 arXiv 当窗无公开批；固定可回溯入口及具名工件已处置；现存官方历史目录缺口在日报 §5 隔离。无候选进入证据审阅，无 Books 或需协调的共享写入。不把目录截断写成未披露机构事实。
