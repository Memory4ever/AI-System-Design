# 04-06 Daily：首批窗口与准入校准

仅北京 2025-04-05；等价 UTC 半开区间 `[2025-04-04 16:00, 2025-04-05 16:00)`。首次检查 2026-12-02T15:47:58+08:00。不跑 Catchup，不从下周论文反推，不访问暂停中的混元。

## arXiv 周末边界

实际读回 [2025-01-06 版官方公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 和 [当前官页](https://info.arxiv.org/help/availability.html)。当时纽约为 EDT，北京 04-05 全天对应纽约周五 04-04 12:00 至周六 04-05 12:00（不含末点）。相邻计划公告是纽约周四 04-03 20:00（北京 04-04 08:00）和周日 04-06 20:00（北京 04-07 08:00）；周五、周六无计划公告，新稿、替换、交叉分类及撤回通知统一走公告流程。因此不是「周末不发」的泛断言，且无需扫描任一相邻榜。不否定有独立的作者或机构官方发布；遇到偏离日程的具名一手公告才单查。

## 首批具名对照

| 原件 | 初筛处置 | 日期和证据边界 |
| --- | --- | --- |
| [Meta Llama 4 英文原公告](https://ai.meta.com/blog/llama-4-multimodal-intelligence/)／[Meta 同次西语公告](https://about.fb.com/ltam/news/2025/04/la-coleccion-de-modelos-llama-4-el-inicio-de-una-nueva-era-de-innovacion-multimodal-nativa-para-inteligencia-artificial/) | Scout/Maverick 具架构与部署增量，但不放进本窗候选，交独立校准日期；Behemoth 在这轮只预告，不另算已发模型。 | 英文原页实取 212,905 bytes，H1 下 `April 5, 2025` 无时钟；西语官页 `article:published_time` 与 JSON-LD 都为 04-05 19:38:27Z（北京 04-06 03:38:27）。[Meta 官方代码与模型卡首版同提交](https://github.com/meta-llama/llama-models/commit/5fdf83110cc9daa7435dfba6eb304892cc0041b8) 为 04-05 18:53:18Z（北京 04-06 02:53:18），提交自身不等官宣上网。[Scout](https://huggingface.co/api/models/meta-llama/Llama-4-Scout-17B-16E-Instruct)／[Maverick](https://huggingface.co/api/models/meta-llama/Llama-4-Maverick-17B-128E-Instruct) 的 HF `createdAt` 分属更早的仓库建档，不能当权重开放时间，现行 `gated=manual`，不绕过。 |
| [Hugging Face 发布配套说明](https://huggingface.co/blog/llama4-release) | 同家族配套，不把它另作新的独立模型机制；不据其机器字段判 Meta 首发。 | 原页 JSON-LD `datePublished` 与 `dateCreated` 同为 `2025-04-05T00:00:00.554Z`；[项目索引](https://raw.githubusercontent.com/huggingface/blog/main/_blog.yml)只有 `date: April 5, 2025`，[原稿首次入官方主线](https://github.com/huggingface/blog/commit/489e14e45673f38380ea1feb19a225faf076150a) 为 04-05 19:30:07Z；不把索引转换出来的午夜当已证部署时间，也不以提交单独证明网站上线。 |
| [vLLM 项目 04-05（日期级）技术说明](https://vllm.ai/blog/2025-04-05-llama4)／[v0.8.3 tag Release](https://api.github.com/repos/vllm-project/vllm/releases/tags/v0.8.3) | 区分模型兼容说明与可安装 release；正式 release 排在窗外，配套说明只支持所列配置，不直接当本窗独立发布。 | Blog 只标日期，明确依赖 v0.8.3。Release `published_at=2025-04-06T04:11:42Z`（北京 04-06 12:11:42）；[PyPI](https://pypi.org/pypi/vllm/0.8.3/json)最早文件时间 `2025-04-06T06:47:12.378621Z`。这是两个产物事件的时钟，不回填 Blog 自身时钟，也不证明可用性和服务上限。 |
| [NVIDIA TensorRT-LLM 配套官文](https://developer.nvidia.com/blog/nvidia-accelerates-inference-on-meta-llama-4-scout-and-maverick/) | 具体按需线索，文章窗外；仅查临界归属，不采厂商吞吐。 | 可见 Apr 05，但 Open Graph 与 JSON-LD 的 `datePublished` 均为 `2025-04-06T02:18:34+00:00`（北京 04-06 10:18:34）。文章时钟不是对应软件 tag 的发布时钟。 |

独立补证后作者从原 HTML 复取：[AI at Meta 官方 LinkedIn 帖](https://www.linkedin.com/posts/aiatmeta_today-is-the-start-of-a-new-era-of-natively-activity-7314365947975217152-bDKM) JSON-LD `author.name=AI at Meta`、`datePublished=2025-04-05T19:18:56.322Z`（北京 04-06 03:18:56.322），正文正式介绍 Scout/Maverick。作为确定的同族官方事件交 04-07 报告作者定点去重，不当英文原页此前不存在的下界。[Meta 04-18 日文回顾](https://about.fb.com/ja/news/2025/04/llama-4-multimodal-intelligence/)只确认该轮为美国 04-05 日历日，没有首发小时，不能消除北京双日。

## 交给非作者

请先独立校准：arXiv 两侧计划日及不扫榜；Meta 英文日期级与同族带时钟证据是否有真正跨界冲突、HF 零点和仓库时钟各自能证明什么；vLLM Blog 与 release 分开处理；NVIDIA 时间转北京。当前没有已定本窗、已过贡献门槛的家族，**不是日级零候选结论**。如找到 `2025-04-05T16:00:00Z`（北京 04-06 00:00）边界前且仍在本窗的官宣或可确证同窗的不同机制，给原件、时钟及新增命题，不泛扫邻日。作者不签独立回执，不写共享 Books。

补检已实际落盘，可同一回执定点校准：

- [Meta English 原始实页与 CDX](SOURCES.md#已抽取的入口) 最早实际 200 是 04-05 18:51:32Z，该快照只给「此时已公开」，不当首次公开下界。另读 Zuckerberg [官方 Threads 原件](https://www.threads.com/@zuck/post/DIE2cjxy0hO)，本次取到标题 `New drop: llama.com/4`，没有可绑定的公开时钟；未绕过平台限制。
- [OpenAI Vision 代表排除](SOURCES.md#本窗真实事件和代表排除) 为明确当窗但不披露技术差额。两个 [llama.cpp 当窗 PR](SOURCES.md#按需停点) 分别核前稿重复与局部调参，另核合入临界与 vLLM rc1。日源要求与真实外部保留见 [日报 §§2、5](../../06/README.md)。
