# 08-24 Daily 原始来源记录

作者检查自 2026-11-22 21:18 +08:00 开始；唯一发现窗 2025-08-23 BJT，即 `[2025-08-22T16:00:00Z, 2025-08-23T16:00:00Z)`。下面的邻日仅为字段/事件边界正控、旧候选去重或精确反证，未扫描旁日报道窗、未访问混元停点或其替代入口、未运行 Catchup。

## arXiv 周末回放

1. [2025-01-06 官方历史版](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 实际 200：普通公告 US Eastern 周日至周四 20:00，周五、周六无；新稿、替换、撤回与交叉列表同批处理，审核及假期可延期。08-21 EDT 20:00 对应 08-22 BJT 08:00；08-24 EDT 20:00 对应 08-25 BJT 08:00；本窗在两者之间。使用这条规则，不凭「中国周六」推断任意平台停发。
2. 直接 `/list/cs.CL/2025-08-23`、`/2025-08-22`、`/2025-08-25` 实际均 HTTP 400，`/list/cs.CL/2025-08?skip=0&show=25` 200 只有月度目录/25 条，没把它当分日公告或遍历月度列表。[近期列表的存档定位](https://archive.org/wayback/available?url=arxiv.org/list/cs.CL/recent&timestamp=20250823) 最近快照 08-17，[RSS 的存档定位](https://archive.org/wayback/available?url=rss.arxiv.org/rss/cs.CL&timestamp=20250823) 最近快照 09-08，均不冒充目标日回放。
3. 实际取得的官方回放为 OAI `ListIdentifiers`，`metadataPrefix=arXiv,set=cs,from=until=2025-08-23`，[原件](https://oaipmh.arxiv.org/oai?verb=ListIdentifiers&metadataPrefix=arXiv&from=2025-08-23&until=2025-08-23&set=cs) 200，XML `noRecordsMatch`，无结果游标。覆盖约定的 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 大类；按其名称作为独立 OAI set 的探针返回 `badArgument / Set does not exist`，不算额外 12 个空列表。[ListSets](https://oaipmh.arxiv.org/oai?verb=ListSets) 有 `cs` 与 `cs:cs`；类别查漏用上位 `cs`，没有形成大类逐篇审阅。OAI datestamp 是元数据记录时间、会因更新而改变，回放不是当晚 RSS 快照或逐篇日期证明。
4. [DataCite 目标 UTC 窗口](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2025-08-22T16%3A00%3A00Z%20TO%202025-08-23T15%3A59%3A59Z%5D&page%5Bsize%5D=100) 实取 `data=[];total=0;totalPages=0`，到第 1 页即止；这是发号登记旁证，不单独当作发布全集或修订列表。

本窗返回原件有本地副本：[官方 OAI XML](oai-in.xml)、[DataCite JSON](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250824/datacite-in.json)。

| 具名正控 | 官方 OAI 当日原件 | 精确 v1 提交（UTC）与 DataCite 原字段（UTC） | 推断公开日（BJT） |
| --- | --- | --- | --- |
| [Scaling Group Inference for Diverse and High-Quality Generation](https://arxiv.org/abs/2508.15773v1) | [08-22](https://oaipmh.arxiv.org/oai?verb=ListIdentifiers&metadataPrefix=arXiv&from=2025-08-22&until=2025-08-22&set=cs) 477 IDs、无 resumptionToken，末条 `2508.15773`；只核该身份 | `2025-08-21T17:59:57Z`，周四 EDT 14:00 截止前；[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2508.15773) `registered=2025-08-22T01:43:57.000Z`、`arxiv.content/findable` | 最早 08:00 至最晚 09:43:57 同属 08-22，不是本窗 |
| [MV-RAG: Retrieval Augmented Multiview Diffusion](https://arxiv.org/abs/2508.16577v1) | [08-25](https://oaipmh.arxiv.org/oai?verb=ListIdentifiers&metadataPrefix=arXiv&from=2025-08-25&until=2025-08-25&set=cs) 447 IDs、无 resumptionToken，末条 `2508.16577`；只核该身份 | `2025-08-22T17:59:40Z`，周五 EDT 14:00 截止前；[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2508.16577) `registered=2025-08-25T01:39:26.000Z`、`arxiv.content/findable` | 最早 08:00 至最晚 09:39:26 同属 08-25，不是本窗 |

[官方状态页](https://status.arxiv.org/) 当前只显示近期，旧状态 GitHub 路由 404，不以此断言历史无故障。[官方 2025-08 博客归档](https://blog.arxiv.org/2025/08/) 读到页末的两条文章（年报、劳动节通知）；[08-27 特例](https://blog.arxiv.org/2025/08/27/laborday2025/) 明写 09-01 停公告及 08-29 至 09-02 批次缓发，不改本周末，本窗没有另一个具名临时公告线索。无当日原始 RSS/邮件确档，不能声称排除未归档的事故或临时发布；只有获得 08-23 BJT 官方 RSS/邮件/公告例外或具名精确版本日期反证才重开 arXiv 的受影响分类。仅对 arXiv 常规公告有效，不替其他来源。

## 非 arXiv 按入口核查

站内受限处，做窄补检：对各机构官方域围绕 08-23 查询 `model / research / release` 与当期具名项目；只回到官方正文、历史栏位或作者发布，不用搜索结果作为无命中证明。窗口边界只允许用 08-22/08-24 的显示日期与带区字段识别同事件，不以网页索引日归档。

| 来源 | 实际入口、停点与原件判断 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[Research index](https://openai.com/research/index/)、[Research sitemap](https://openai.com/sitemap.xml/research/) 和 [Engineering sitemap](https://openai.com/sitemap.xml/engineering/) 返回目录（sitemap 65/27 路由，无当期首发日分区）；[Model Release Notes](https://help.openai.com/en/articles/9624314-model-release-notes) 查 08-05、08-07 到 09-12 的连续条目，期间未列 08-23；[GPT-5 原发布](https://openai.com/index/introducing-gpt-5/) 显示 08-07。模型变更记录与 Research 目录覆盖不同，后者历史单日受限。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news) 首页及 [Claude Release Notes](https://support.claude.com/en/articles/12138966-release-notes) August 2025 小节读至 08-21→08-26→08-27；产品日志没有 08-23。[Opus 4.1](https://www.anthropic.com/news/claude-opus-4-1) 08-05，不移入窗。Research 首屏没有当期发布日期分页，官方域窄搜无新的合格原件。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/) 与 [Research 类 Blog](https://deepmind.google/blog/?category=research)，[Google Research Publications](https://research.google/pubs/) 带 `?year=2025` 试查仍为当前结果，没有可靠日级分页；[Google 官方八月回顾](https://blog.google/innovation-and-ai/products/google-ai-updates-august-2025/) 定点看双边产品链，原件 [Gemini Live](https://blog.google/products-and-platforms/products/gemini/gemini-live-updates-august-2025/) 08-20、[Gemini Flash Image](https://blog.google/products/gemini/updated-image-editing-model/) 08-26；不把总结日期当各子项目重发。产品切片无本窗线索，research bibliography 尚无日级回放。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[Blog](https://ai.meta.com/blog/) 第 1 页有 Next，[Publications](https://ai.meta.com/global_search/?content_types%5B0%5D=publication&page=1) 初页与主题窄搜；具名 [DINOv3 Research](https://ai.meta.com/research/publications/dinov3/) 和 [原博](https://ai.meta.com/blog/dinov3-self-supervised-vision-model/) 均显示 08-14。未把首页或无日戳的滚动归档当作当期完整清单。 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/blog/) 首页已跨目标窗，定点读 Qwen-Image-Edit 08-19 与下一批 09 月入口；[第 2 页](https://qwenlm.github.io/blog/page/2/) 起于 07-22，停止。[Qwen-Image-Edit 原文](https://qwenlm.github.io/blog/qwen-image-edit/) 是早发布；不由部署话题再记一次。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/) 与 [官方 Change Log](https://api-docs.deepseek.com/updates/) 查 08-21 V3.1 到 09-22 V3.1-Terminus；[精确模型历史](https://huggingface.co/deepseek-ai/DeepSeek-V3.1/commits/main) 的 release 08-21 UTC、工具说明修订 08-22 08:30Z、UE8M0 配置/说明 08-26 08:14Z；前两者分别在窗左，后者在窗右。08-23 转载不重记 V3.1。 |
| SRC-MOONSHOT | [开放平台 Blog](https://platform.kimi.com/blog) 对 08 月取 08-01 与 08-22 Turbo、下一 K2 模型更新 09-05；[MoonshotAI 官方组织 Kimi 仓](https://github.com/orgs/MoonshotAI/repositories?q=Kimi)、[Kimi-K2](https://github.com/MoonshotAI/Kimi-K2)。[08-22 Turbo](https://platform.kimi.com/blog/posts/k2-turbo-enhance) 核全文，只有服务吞吐峰值、折扣和可用性宣传，无机制/对照配置；即使另有跨时区推送也不改变排除，不追找更多时间字段。 |
| SRC-TENCENT-HUNYUAN | 授权停点；本轮没有请求、搜索或镜像/组织仓绕行，也不复用其他日报代判。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 第 1 页止于 2025-12-09，[第 2 页](https://www.zhipuai.cn/zh/research?page=2) 站方提示无更多，末项 GLM-4.6V 2025-12-07；[官方 release notes](https://docs.z.ai/release-notes/new-released) 可见 09-30 GLM-4.6；[GLM-V 作者仓 News](https://github.com/zai-org/GLM-V) 有 08-11 GLM-4.5V。现行 Research 归档左端不到目标窗，官方组织/定点日期检索未补到可确认的原件。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Publication](https://seed.bytedance.com/en/public_papers) 首屏 1–20/278，`?page=8/12` 仍回首屏；从站方客户端找到年度过滤和 `page_token` API，结果另见后续。精确 [Seed-OSS-36B-Instruct 历史](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/commits/main) 08-20 UTC 首发，在窗前，08-22 的 06:31/08:21Z 更新亦在窗前，下一可见记录 08-25；窗内是 llama.cpp 移植，不是模型首发。 |
| SRC-BAIDU-ERNIE | 中文入口到 [官方 Research](https://ernie.baidu.com/research/)，已跨窗：FastDeploy 2.0 08-14 → ERNIE 4.5 推理提速 09-12；[PaddlePaddle/ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases) 定点查 4.5 开源与 ERNIEKit，不以目录更新时间当 release。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 当前产品主页，[官方组织](https://github.com/orgs/XiaomiMiMo/repositories)、[MiMo 7B 仓](https://github.com/XiaomiMiMo/MiMo) 的公开项目入口及 [MiMo-7B-RL 权重历史](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL/commits/main)：2025 年所列最晚 06-05，下一跳 2026-10；[MiMo v1](https://arxiv.org/abs/2505.07608v1) 五月提交，不当八月首发。窄检无窗内技术项；主站无日级历史。 |
| SRC-MINIMAX | [EN](https://www.minimax.io/blog)、[中文](https://www.minimax.cn/blog) 与 [Agent Tech Blog](https://code.minimax.io/docs/techblog) 实取当前卡片/索引；EN 该屏最早 M2/Agent 10-27，中文延伸 MiniMax-01，[Speech 2.5 原文](https://www.minimax.io/news/minimax-speech-25) 08-07，[Hailuo 02](https://www.minimax.io/news/minimax-hailuo-02) 06-18；[官方组织](https://github.com/orgs/MiniMax-AI/repositories) 和 [MiniMax-M1](https://github.com/MiniMax-AI/MiniMax-M1) 定点补检。没有完整历史单日发布切片，不能当平台无发布。 |

Seed 分页恢复：用站方客户端的 [Publication 接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&page_token=0&count=100&order_desc=true)，加其公开页面发送的 `x-tt-locale: US`；无该 header 返回没有 `sub_article_list` 的元数据，不能当空。首批 `total=94,next_page_token=20`、18 个英文可见对象，按 `ArticleMeta.PublishDate` 已从 12-15 到 06-26，目标窗被 09-01 Robix 与 08-13 Multimodal Agent 夹住，无窗内目录日期；后续 token 20 起首项已是 06-20 前后，日期停止，不逐条审旁日。对应 [Blog 接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&page_token=0&count=100&order_desc=true) 首批 `total=49,next_page_token=20`，按日期已经跨窗，08-21 Seed-OSS 后是 09-09 Seedream 4.0；同一 [Seed-OSS 官方稿](https://seed.bytedance.com/en/blog/seed-oss-open-source-models-release) 不重复计入。从日期字段判断目录条目落窗，不宣称穷尽没有归档的首发。

Qwen 补核 [Qwen-Image-Edit 官方模型提交](https://huggingface.co/Qwen/Qwen-Image-Edit/commits/main)，日期从 08-18 17:10:39Z 跳到 08-25 04:41:11Z，没有在窗内的具名权重/卡片变更。OpenAI [ChatGPT Release Notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 与 [Newsroom Research](https://openai.com/news/research/) 补查，未提供本窗可定位研究/模型增量；前者不代替 Research 历史目录。Google [Vertex 模型更新日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 核到 08-26 Flash Image，不用于声明 Google Research 已全覆盖。

## 实际触发：SRC-LLAMA-CPP

具名 b6252 构建线索触发。[主线 commit history](https://github.com/ggml-org/llama.cpp/commits/master/?since=2025-08-22&until=2025-08-24) 首屏按 `committedDate` 的可读结构截 UTC 窗（首个窗前 #15182，首个窗后 #15281；日期列不能替发布字段）；沿第一窗内标签 b6248 至第一窗后控制 b6258，核 release 页首 `relative-time`，并定点核有贡献 PR 的 opening / merge 原字段。GitHub REST 未认证返回 403；项目官方 HTML 与不可变 patch 足以定点恢复以下事件，不用搜索缓存代日期。

| release 页面 | `relative-time` UTC | 对应内容与归并 |
| --- | --- | --- |
| [b6248](https://github.com/ggml-org/llama.cpp/releases/tag/b6248) | 08-22 16:38:14 | `32732f2`，#15494 merge 08-22 16:04:09Z，Harmony-aware schema；旧 PR 开于 08-22 02:05:02Z。 |
| [b6249](https://github.com/ggml-org/llama.cpp/releases/tag/b6249) | 08-22 18:47:50 | `4536363`，#15440 merge 08-22 18:28:03Z，WebGPU 量化选择边界；旧 PR 开于 08-20 04:02:36Z。 |
| [b6250](https://github.com/ggml-org/llama.cpp/releases/tag/b6250) | 08-22 22:30:59 | `e92734d` #15503，只放宽 test-opt 容差，不改变生产执行或定义合格质量边界；不引用该测试证明精度。 |
| [b6251](https://github.com/ggml-org/llama.cpp/releases/tag/b6251) | 08-23 07:20:36 | `330c3d2`，#15427 merge 08-23 06:31:55Z；旧 PR 开于 08-19 15:51:43Z。本窗主线/发布事件。 |
| b6252、b6253、b6256 | release 页面 404 | #15393 的 [b6252 CI](https://github.com/ggml-org/llama.cpp/actions/runs/17172357629) 与主线 `0a9b43e` 只证明算子支持/构建线索；b6253/6 不由编号推断公开，主线相邻 #15282 SDK 安装方法、#15521 bench 脚本修复分别无执行/评价机制增量。 |
| [b6254](https://github.com/ggml-org/llama.cpp/releases/tag/b6254) | 08-23 08:14:46 | `289bf41`，#15489 merge 08-23 07:33:36Z；旧 PR 开于 08-21 20:14:14Z。本窗主线/发布事件。 |
| [b6255](https://github.com/ggml-org/llama.cpp/releases/tag/b6255) | 08-23 08:59:46 | `21dc4dd` #15520，trim debug assert 的局部修复，不改 chat constraint/生产行为。 |
| [b6257](https://github.com/ggml-org/llama.cpp/releases/tag/b6257) | 08-23 13:41:59 | `b1afcab` #15490，merge 08-23 13:21:52Z，读转换映射、graph、模板 patch；为已有 Seed-OSS 复制架构/正常接入，没有新的算子或独立机制证据。不能当模型首发或已验质量。 |
| [b6258](https://github.com/ggml-org/llama.cpp/releases/tag/b6258) | 08-23 18:46:39 | BJT 08-24 02:46:39，右边界外，不计入。 |

- [#15524](https://github.com/ggml-org/llama.cpp/pull/15524#issue-3348111826) 08-23 11:55:32Z 首开，提案入选；不逆用后续 b6264 和修复。若另有旧版本主线/同 SHA 证据，只重开此事件日期而非扩日。
- [#15526](https://github.com/ggml-org/llama.cpp/pull/15526) 08-23 13:58:40Z 首开：读首帖与 [proposal patch](https://github.com/ggml-org/llama.cpp/pull/15526.patch)，仅在既有 Conv2D 支持谓词上删除 Apple vendor deny，dtype 与 contiguous 条件保留，未新增 shader、执行机制或 runtime 版本门槛；它消费的是窗外 [MoltenVK 1.4.0](https://github.com/KhronosGroup/MoltenVK/releases/tag/v1.4.0) 已有的上游修复。没有旧/新 MoltenVK × 设备的可比编译/运行对照可限定新可执行域。因是上游旧修复触发的局部开关、无独立设计或新实证边界，作为兼容线索排除贡献，不是因只开 PR 或次日才合并而排除。较晚的 merge/b6261 属相邻日报，不用它补造当日证据。
- [#15504](https://github.com/ggml-org/llama.cpp/pull/15504) 首开 08-22 10:49:53Z，merge 08-24 10:07:07Z；本窗夹在两事件之间。[#15537](https://github.com/ggml-org/llama.cpp/pull/15537) 首开 08-24 03:37:30Z；[HIP #15529](https://github.com/ggml-org/llama.cpp/pull/15529) 首开 08-23 18:59:04Z；均不列本窗。仅作为具体规则反证，不接手续跑旁日。
- 有界查漏：没有发现本窗某届会议公开批次、独立评测轮次或其他具名重要 release/RFC 的有效线索；其余按需组不触发、不常规扫描。未扫描每周组。安全信号只记录非操作影响/防御判断，不复现。
