# 2025-03-28 Daily：来源账

仅 2025-03-27 BJT。入口恢复、当窗原件和贡献筛选分别记录；下表保留首次检查时的停点，以后各节记录后续实读及当前边界。近窗 Wayback replay 的 UTC 捕获时刻不是条目首发时刻；HTTP 200 不自动等于可读目录。

| ID | 实际取证及当前边界 |
| --- | --- |
| SRC-OPENAI | [Research 回放](https://web.archive.org/web/20250327174436id_/https://openai.com/research/) 可解析，具名 4o Image Generation 卡 03-25；解析官方 [News RSS](https://openai.com/news/rss.xml) 的 03-25～31 北京日期切片（完整读取），本窗唯一 RSS 项为 03-27 17:00 BJT [Zendesk 个案](https://openai.com/index/zendesk/)，贡献排除。03-26 安全治理及 4o image card 不重报；RSS 不独立证明 Research 的所有列表项。 |
| SRC-ANTHROPIC | [Research 近窗回放](https://web.archive.org/web/20250327175742id_/https://www.anthropic.com/research)、[Tracing 官页](https://www.anthropic.com/research/tracing-thoughts-language-model)和两份论文实取。早先的文章回放、侧链与视频晚于北京窗口；[News 结构化字段补证](#anthropic-tracing-日期恢复)恢复同 slug 当窗官宣，取代日期隔离，不把回放或侧链当首发时钟。 |
| SRC-GOOGLE-AI | [DeepMind Research 03-28 近窗回放](https://web.archive.org/web/20250328111036id_/https://deepmind.google/research/) 已解包，具名 Gemini 2.5 及 Robotics 原卡在窗外；[Google Research publications 03-28 回放](https://web.archive.org/web/20250328094057id_/https://research.google/pubs/) 已实取解包，仍需解析列表筛选、具名 QuestBench 的日期，不能写作 publications 已闭。 |
| SRC-META-AI | [FAIR/Research 03-26 17:03:41Z 历史回放](https://web.archive.org/web/20250326170341id_/https://ai.meta.com/research/) 与 [官方索引 page 8](https://ai.meta.com/global_search/?page=8) 都实取；需确认历史列表是否完整及索引结果的 03-27 具名身份。 |
| SRC-QWEN | [官方 Blog 精确项](https://qwenlm.github.io/blog/qwen2.5-omni/)、[03-28 官方主页回放](https://web.archive.org/web/20250328091000id_/https://qwenlm.github.io/) 均实取；#106 已与博客归并为单家族，固定模型卡与期内公开边界见下节。 |
| SRC-DEEPSEEK | [官方网站 03-27 19:48:21Z 近窗回放](https://web.archive.org/web/20250327194821id_/https://www.deepseek.com/) 已解析，置顶连到 [03-25 V3 模型升级说明](https://api-docs.deepseek.com/zh-cn/news/news250325)；[API 更新目录](https://api-docs.deepseek.com/updates/) 与[当窗固定仓库修订](DEEPSEEK_REVISION.md)分开核查。不能以主页快照证明独立研究目录完整。 |
| SRC-MOONSHOT | 实读现行 [Kimi Platform Blog](https://platform.kimi.com/blog) 留存的日期卡与 [MoonshotAI](https://github.com/MoonshotAI) 原目录；旧 Wayback availability 最近到 2026-03-30，不能替代历史快照。当前官方切片已夹住本窗，详见下表。 |
| SRC-TENCENT-HUNYUAN | 用户暂停。未访问或替代，不推断无命中。 |
| SRC-ZAI | 官方 Research 的 availability 最近 2026-06-28；[官方发布说明](https://docs.z.ai/release-notes/new-released) 已取，尚需旧智谱源或当窗官方 tag/技术卡的定点判断。 |
| SRC-BYTEDANCE-SEED | [Research 04-27 回放](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research) 已解包，所读研究精选显示 03-20 的编辑与激活研究、04-15 Seedream 3.0；[全论文目录](https://seed.bytedance.com/en/public_papers) 的可读年度数据与 Blog 切片见[定点补验](#seed-年度-api-与停止点)。 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/) 最近回放 06-30；实际取 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)，待旧站或本窗口模型原件、tag，不能以现站回填。 |
| SRC-XIAOMI-MIMO | [主页](https://mimo.xiaomi.com/) 最近回放 12-17；已取 [XiaomiMiMo/MiMo](https://github.com/XiaomiMiMo/MiMo) 作者仓，待用明确首次发布日期确认历史适用性。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog) 最近回放 2026-06-01；已取 [官方组织](https://github.com/MiniMax-AI)，尚需中文/Agent 原刊夹窗与具名作者发布。 |
| SRC-ARXIV | [原榜与主题停点](DISCOVERY.md#官方原榜) 已取 CS 675 条及 CV/LG/IR 的同日原榜；其余分类投影、四主题补检与差额在途。 |
| SRC-OPENREVIEW（触发） | [原入口](https://openreview.net/) 的 [#12 LogQuant forum](https://openreview.net/forum?id=PHrqpxUczG)、PDF、v1/v2 notes API 直取 403；近窗 forum / 年末 PDF 无回放，另一 PDF availability 超时。触发不因未入选消失；待固定历史 PDF 或带公开权限的 notes 时间，确认早稿和正文差额。 |

## Qwen 时间边界

- [官博原 HTML](https://qwenlm.github.io/blog/qwen2.5-omni/) 的 article metadata 和 JSON-LD 一致为 `2025-03-27T00:00:45+08:00`；CS 当日原榜 New #106 给 [2503.20215v1](https://arxiv.org/pdf/2503.20215v1)（实际下载 3,261,756 B）。二者互证本窗有明确公开技术正文及官宣。
- [HF 官方 commit 历史](https://huggingface.co/api/models/Qwen/Qwen2.5-Omni-7B/commits/main?p=0) 中 03-26 06:43:17Z 为 checkpoint upload，07:18:43Z 的 [4728b48 固定模型卡](https://huggingface.co/Qwen/Qwen2.5-Omni-7B/raw/4728b48bcd588a84f0353426515f27f5db911d8a/README.md) 已有 Thinker–Talker/TMRoPE；[ead8454](https://huggingface.co/Qwen/Qwen2.5-Omni-7B/raw/ead84544efc3eca84ed9506ce8d8ac4434ff821a/README.md) 是同窗 03-26 16:08:06Z 更新。同一 repo 的 `createdAt` 是 03-22。固定历史内容可在今天访问，不单独证明 03-26 早间 repo/该 revision 已向公众开放；如恢复当时公开快照再判断全球先公开。GitHub 日期过滤 API 403，不借现行发布页回填。
- 03-28 主页回放已解包，逐卡读至 03-06；03-24 Qwen2.5-VL-32B、03-27 Omni、03-28 QVQ-Max 夹窗。取 [QVQ-Max 原 HTML](https://qwenlm.github.io/blog/qvq-max-preview/)，metadata 明确 `2025-03-28T00:00:04+08:00`，不纳入。
- [Transformers 官方 PR #36752](https://github.com/huggingface/transformers/pull/36752) API 的公开创建为 03-16 13:47:55Z，merge 04-14 10:36:41Z，早期 commit 名已有 Omni 模型工作。这里只证明更早有实现渠道线索，不把今日 PR 的最终 diff 当初版，也不把按 v1 数据和边界形成的本窗技术报告改日。

## 机构夹窗实证

| 来源 | 已读具名原件与当前停点 |
| --- | --- |
| SRC-OPENAI | [Agents SDK v0.0.7 release](https://github.com/openai/openai-agents-python/releases/tag/v0.0.7) 原 HTML 的 release `datetime=2025-03-26T16:08:19Z`；[PyPI 原 JSON](https://pypi.org/pypi/openai-agents/0.0.7/json) wheel 16:08:46.416385Z、sdist 16:08:48.104443Z，均在北京时间 03-27。已取 [tag 文档](https://github.com/openai/openai-agents-python/blob/v0.0.7/docs/mcp.md) 与实现。作为同一 SDK 事件进入 [第二批](BATCH2.md)，本轮不扫 MCP 周更仓。 |
| SRC-ANTHROPIC | [News 03-27 17:59Z 回放](https://web.archive.org/web/20250327175937id_/https://www.anthropic.com/news) 实读 Tracing 与 03-20 Web Search、03-19 卡；现已解析 [Tracing 同 slug 的实际 `publishedOn`](#anthropic-tracing-日期恢复)。[Engineering 03-28 回放](https://web.archive.org/web/20250328103355id_/https://www.anthropic.com/engineering) 置顶 Think Tool 为旧日事件。[Economic Index / Claude 3.7](https://www.anthropic.com/research/anthropic-economic-index-insights-from-claude-sonnet-3-7) 是既有 Clio 对使用结构的社会观察，不作为新模型/系统机制。Tracing 从日期隔离转独立准入，不需再请求两篇 PDF 的独立分秒。 |
| SRC-GOOGLE-AI | [Gemini 2.5](https://blog.google/technology/google-deepmind/gemini-model-thinking-updates-march-2025/) 原 JSON-LD `datePublished=2025-03-25T17:00:00Z`、后改是 03-28 17:32Z，不在本窗。具名 [DeepMind QuestBench](https://deepmind.google/research/publications/121987/) 标 03-28、[v1](https://arxiv.org/abs/2503.22674v1) 提交 03-28 17:58:40Z，均不回填。历史 Google Research pubs 已解析 257,249 B 列表/主题导航；另已试年份 URL `/pubs/?year=2025`，仍无足以断言覆盖 03-27 的逐日发表页，历史专门目录隔离。 |
| SRC-META-AI | 官方检索 [p8](https://ai.meta.com/global_search/?page=8) 实际 03-26 Cornerstone（Llama 行业应用）、03-27 [CO3D dataset 卡](https://ai.meta.com/datasets/co3d-dataset/)；[p9](https://ai.meta.com/global_search/?page=9) 另一侧 03-25 音频论文与 03-30 Through-The-Mask。CO3D 同数据的 [2021 ICCV 作者论文 v1](https://arxiv.org/abs/2109.00512v1) 在先，目录卡非本窗首次，不判具体新 release。FAIR 历史回放是 03-26 17:03Z 的入口，不补造全目录。 |
| SRC-DEEPSEEK | [API 官方变更日志](https://api-docs.deepseek.com/updates/) 相邻为 01-20 R1、03-24 V3-0324、05-28 R1-0528；中文[升级说明](https://api-docs.deepseek.com/zh-cn/news/news250325/) 与近窗置顶不另计本窗发布。官方模型仓实际有 [03-27 12:01:53 北京时间的路由正确性修订](DEEPSEEK_REVISION.md)，只保参考实现。API 和仓库定点已查，不据此签独立历史研究目录。 |
| SRC-MOONSHOT | 现行官方 [Platform Blog](https://platform.kimi.com/blog) 旧卡中 [03-03 Moonlight/Muon 技术报告](https://platform.kimi.com/blog/posts/moonlight) 后直接是 [04-07 开放平台价格调整](https://platform.kimi.com/blog/posts/discount)；两页正文日期已核，目录切片无 03-27 卡，不代表已恢复当年实时目录。另核 [Kimi-VL 原仓](https://github.com/MoonshotAI/Kimi-VL) 对应[官方 Thinking 模型历史](https://huggingface.co/api/models/moonshotai/Kimi-VL-A3B-Thinking/commits/main?p=0)，首 commit 04-09 08:13:53Z、权重 upload 04-09 17:57:18Z，均窗外，停止。 |
| SRC-ZAI | 官方现行 Research/Release Notes 有内容但没有目标旧刊目；试 `/release-notes/2025` 为 404。[作者仓原中文说明](https://raw.githubusercontent.com/zai-org/GLM-4/main/README_zh.md) 明确 GLM-4-32B-0414 为 04-14，不回填；历史目录或具名当窗原件才开。 |
| SRC-BYTEDANCE-SEED | [Frontier Research 博客](https://seed.bytedance.com/en/blog_list/frontier-research) 夹窗卡 03-04 SuperGPQA / 04-14 Multi-SWE bench，另列 04-17 UI-TARS-1.5；[Seed-Thinking v1.5 官文](https://seed.bytedance.com/en/blog/bytedance-s-latest-thinking-model-seed-thinking-v1-5-technical-details-disclosed) 04-14。作者 [SeedVR](https://github.com/ByteDance-Seed/SeedVR/releases.atom) / [UI-TARS](https://github.com/bytedance/UI-TARS/releases.atom) Atom 返回 feed 外壳，不作为无命中证据；实读[年度 API 切片](#seed-年度-api-与停止点)均无本窗卡。 |
| SRC-BAIDU-ERNIE | [旧 yiyan 04-10 原回放](https://web.archive.org/web/20250410191148id_/https://yiyan.baidu.com/) 只是应用外壳；[百度 04-25 新闻发布](https://www.prnewswire.com/news-releases/baidu-launches-ernie-4-5-turbo-ernie-x1-turbo-and-new-suite-of-ai-tools-to-empower-developers-and-supercharge-ai-innovation-302438584.html) 实读把 03-16 4.5/X1 与 04-25 Turbo 分开。两事件均在窗外，不用夹窗推论目录完整。 |
| SRC-XIAOMI-MIMO | [MiMo-7B-Base 官方模型登记](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-Base) 创建于 04-29 23:41:27Z（BJT 04-30），[模型论文 v1](https://arxiv.org/abs/2505.07608v1) 提交 05-12；没有本窗已存在的 MiMo 技术研究源，历史不适用。 |
| SRC-MINIMAX | 已取中文技术 Blog / 新 Agent Tech（重定向到 Code Research）与 [04-04 旧中文 News](https://web.archive.org/web/20250404193050id_/https://www.minimaxi.com/news)；旧页导航不覆盖本窗历史清单。[Speech 02](https://www.minimax.cn/news/minimax-speech-02) 技术原件 05-15，不挪日。隔离旧技术/Agent 日录，以具名当窗作者发布或旧日期目录重开。 |

外部目录缺项不作正面证据、不进入 Books、不作无遗漏断言；可以重开的条件分别是各原站当日有日期列表或确指的当窗原始技术材料，而非重新扫描所有新旧站。Anthropic 具名官宣已经恢复，日期不再列外部缺口。

## Seed 年度 API 与停止点

直接读取官网 2025 年升序数据，查询参数 `publish_year=2025&order_desc=false&count=20`，语言头 `x-tt-locale: en`。两响应 `StatusCode=0`，本次逐项复算 `ArticleMeta.PublishDate` 的北京日历日与升序，忽略更晚的 `UpdateTime`：

| API 页 | 实读与窗界 |
| --- | --- |
| [论文 `article_type=1`，token 20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=20) | 15 条，40,489 B，SHA-256 `4065107a17b3b9e47bfd513dcc004c373d86b2d321a5b4a45d2300e41e4c938e`。03-25 ID252 RayFlow 后为 04-01 ID204/268，03-27 为 0；已越窗，不跟下一 token 40。 |
| [博客 `article_type=2`，token 0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=false&count=20&page_token=0) | 17 条，33,757 B，SHA-256 `ea0f0d9840d82dee4de9adae0cab02b3c448a18d1b5fb09564e3ca45901d9ba7`。03-12 ID2427 文生图报告后为 04-14 ID2129/2437，03-27 为 0；已越窗，不跟下一 token 20。 |

这是当前官方年度目录返回的卡片切片，不是历史实时快照；不拿卡片日替代 arXiv 版本归属，不从空 Atom 或 API 切片推出整个团队无发布。未采用暂缓的 AI for Science。

## Anthropic Tracing 日期恢复

- [Anthropic News 同源历史回放](https://web.archive.org/web/20250327175937id_/https://www.anthropic.com/news)，本机原件 `/private/tmp/aisd-0327-anth-news`，558,320 B、SHA-256 `f217eef34228121ef0072524fc3b6f4be6607046f2d115626a72216203261784`。渲染卡的链接是 `/research/tracing-thoughts-language-model`；解析页面内 Next Flight JSON，同一对象包含 `slug.current=tracing-thoughts-language-model`、`title=Tracing the thoughts of a large language model` 及 `publishedOn=2025-03-27T09:16:00.000Z`。折北京为 03-27 17:16，距 03-28 00:00 窗界 6 小时 44 分钟。这是发布方字段，既非抓取时刻也非推定全球首次可见时刻。
- [作者导读](https://www.anthropic.com/research/tracing-thoughts-language-model) 同标题、canonical 同 slug，显示 03-27；其 `article:published_time` 与 JSON-LD 的 `00:00:00Z` 仅保作日期级字段。正文明确当日同发两篇并给出 [方法稿](https://transformer-circuits.pub/2025/attribution-graphs/methods.html) 和 [Haiku 案例稿](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) 两个作者原件；原件均自标 March 27, 2025，并互称伴随论文。两篇出版页没有各自可核的小时分钟，不把 17:16 分别声称为论文文件上线时刻。
- 新闻捕获 17:59:37Z（北京 03-28 01:59:37）、[文章捕获定位](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.anthropic.com%2Fresearch%2Ftracing-thoughts-language-model&timestamp=20250327140000) 17:45:12Z（北京 03-28 01:45:12）、[官方配套视频](https://www.youtube.com/watch?v=Bj9BD2D3DzA) 03-28 01:01:10 BJT 和 [第三方公开链接](https://hacker-news.firebaseio.com/v0/item/43495617.json) 03-28 01:05:36 BJT 各是不同对象的时钟，不能把同 slug 官宣移到次日。已恢复**同次联合公开**，作者导读与配套视频不另计；两份论文各有证据职责，见 [独立准入交接](DISCOVERY.md#anthropic-tracing-当窗联合发布)。

## 具名触发收口

- **SRC-OPENREVIEW。** 作者仓近窗回放实取 281,206 B；固定 README 中正式 workshop 是 [E26zsSXT3J](https://openreview.net/forum?id=E26zsSXT3J)，当前 challenge、notes API 403、PDF availability 无历史回放。与匿名 [PHrqpxUczG](https://openreview.net/forum?id=PHrqpxUczG) 区分。实际可读 [Chen Han 二月预印本](https://www.researchgate.net/publication/388733634_LogQuant_Log-Distributed_2-Bit_Quantization_of_KV_Cache_with_Superior_Accuracy_Preservation) 是作者上传原件，足够去重 Fig. 8、Table 4 与核心机制，缺 workshop 特定日期不用于候选或性能断言。带具体日期的 OpenReview 固定原件只有真的显示受影响新增证据才重开，不再请求挑战页。
- **表外 Wayve。** [03-26 官页与同 ID Drive 的回放/实际 PDF 对比](BATCH3.md)明确本窗 arXiv 不是第一个架构披露；图 13 对照的分母不一致，作为口径保留和代表排除复核，不把原图或当前版本冒充确定新实验。

## 分类原榜与机构入口补验

本轮和 BATCH2/3 的独立证据、PRE 分开，只读新找到的官方来源入口。不重走 CS 675 条或改候选归属。Wayback 首次回放返回 Internet Archive 暂离线页面；之后只按下列确切快照重试。arXiv `/recent` 包含日期分组的 **New/Cross**，不能代 Replacement。只抽取 `Thu, 27 Mar 2025` 区块，实取 arXiv ID 与 [CS 原榜](DISCOVERY.md#官方原榜)求差；下列各数不相加。

| 来源切片 | 实取结果及停止点 |
| --- | --- |
| [cs.DC](https://web.archive.org/web/20250328110757id_/https://arxiv.org/list/cs.DC/recent)、[cs.AR](https://web.archive.org/web/20250328104249id_/https://arxiv.org/list/cs.AR/recent)、[cs.PL](https://web.archive.org/web/20250328105249id_/https://arxiv.org/list/cs.PL/recent)、[cs.MA](https://web.archive.org/web/20250330014432id_/http://arxiv.org/list/cs.MA/recent) | 每页均实际展示整个目标日期块，分别为 13/13、8/8、6/6、6/6；同 CS 原榜的额外 ID 均为 0。 |
| [cs.OS](https://web.archive.org/web/20250401072857id_/http://arxiv.org/list/cs.OS/recent) | 目标日有独立标题、无条目；导航的 03-27 和 03-26 同为 skip=5，未跳过目标区块。只确认 Recent 的 New/Cross 无命中。 |
| [cs.RO](https://web.archive.org/web/20250328092408/https://arxiv.org/list/cs.RO/recent) | 目标区显示首 23/32，已展示 23 个均在 CS 原榜。请求实际下一页 `skip=50&show=50` 后落到 04-01 07:40:52Z 回放的 arXiv reCAPTCHA；其正文只有验证页，不绕过。尾 9 条仅按 CS Subjects，待可读的历史下一页才重开。 |
| [cs.CL](https://web.archive.org/web/20250328102523/https://arxiv.org/list/cs.CL/recent)、[cs.AI](https://web.archive.org/web/20250328104535/https://arxiv.org/list/cs.AI/recent) | 两个首段都是 03-28，第一页各 50 条，未覆盖目标日。链接指定的 03-27 起始页 CL `skip=78`、AI `skip=110` 的 exact availability 无快照，普通回放 404；只保 CS Subjects，待同窗页重开。 |
| cs.PF | `/recent` 最近可定位 03-20 00:18Z，早于目标日期；不用 03-20 当本窗覆盖，仍保 CS Subjects。 |
| SRC-GOOGLE-AI | [03-28 官方 Google Research Blog 首页回放](https://web.archive.org/web/20250328085240/https://research.google/blog/)实际解包 109,630 B，页面最接近目标窗是 03-21；再次读取 [官方 2025-03 Blog 归档](https://www.research.google/blog/2025/03/) 171,396 B，日期顺序 03-31 后接 03-21/20/18，本窗无 Blog 卡。仅关闭 Blog 切片，**未**恢复 `/pubs/` 逐日论文目录。 |
| SRC-META-AI | [Meta AI Blog 03-28 10:44Z](https://web.archive.org/web/20250328104450/https://ai.meta.com/blog/) 和 [旧 Facebook Research publications 03-22 02:29Z](https://web.archive.org/web/20250322022940/https://research.facebook.com/publications/) 可定位，原/普通回放均只返回 503。既有同窗官方站内索引和 CO3D 去重不变，独立 FAIR 逐日目录仍隔离。 |

Anthropic Tracing 单项准入、DeepSeek 路由修订原件与仅报告均已获[分项独立回执](INDEPENDENT.md#medha-修后与两处机构原件)；剩余是实际日报投影和有界日级回读，不再查上述原件或扩源。Seed 和 Kimi 在上述实际切片停止，来源侧不需再扫原榜。只有上列精确缺页、未覆盖机构的当窗 dated 原始目录、或改变某条现有判定的具名原件才定点重开。混元用户停查不变。
