# 2025-02-02 Daily：来源与筛选记录

- 窗口：北京时间 `2025-02-01`，UTC `2025-01-31 16:00` 起、`2025-02-01 16:00` 前；不运行 Weekly，不使用 arXiv Catchup。
- 执行启动：`2026-12-02T05:18:13Z`。腾讯混元全来源与用户点名的 `FDruZlKWUb` 单一家族不访问、不恢复、不另找镜像；Google 其他家族照常检查；AI for Science 不进入当前范围。
- 检索边界：机构目录按模型架构、训练与后训练、GPU 推理、模型评估、多模态/VLA、Agent 与工具接口过滤。用明确的 Jan 31 / Feb 1（含 `2025-01-31`、`2025-02-01`、`2025年2月1日`）及前后相邻官方事件校验日期；只跟进窗内可疑身份或最邻近的相关条目。索引搜索以首屏相关命中为止，不把索引时间、现有目录、搜索无命中或截止页当作完整历史发布清单；没有根据邻近日任意扩大主题或读 Annual 年表。仅查每日组；没有另起会议、协议或第三方 benchmark 的有效触发，未扫描每周组。

## 公开 arXiv 名单：以公告边界排除整批，而非标题排队

[2025-01-06 冻结公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)在纽约当地时间只排周日至周四 `20:00`。本窗最近的正常公告为纽约 `2025-01-30 20:00 EST` = 北京 `2025-01-31 09:00` 与纽约 `2025-02-02 20:00 EST` = 北京 `2025-02-03 09:00`，均不落窗。页面的日期是 mailing/榜单日期，用公告时区换算，不把 `Friday, 31 January` 直接当北京时间公开日证明，也不把本窗抓到这张榜当作本窗有新事件。

| 直接复核入口 | 公告页表头 | 页内分组边界 | 处置 |
| --- | --- | --- | --- |
| [01-31 22:59:31Z 官方 cs/new 原页存档](https://web.archive.org/web/20250131225931id_/https://arxiv.org/list/cs/new) | Friday, 31 January 2025 | 288 New、67 Cross、247 Replacement；总 602，页首与页末总数一致 | 存档时点为北京时间 02-01 06:59:31；实际是上一场常规榜，不能转算为当日论文、不能分配给当日主题漏斗 |
| [02-01 10:28:01Z 官方 cs.CL/new 原页存档](https://web.archive.org/web/20250201102801id_/https://arxiv.org/list/cs.CL/new) | Friday, 31 January 2025 | 19 New、15 Cross、35 Replacement；总 69，页首与页末总数一致 | 存档时点为北京时间 02-01 18:28:01；窄分类仍是上一场榜，69 与 602 不相加 |

另抽查 [01-31 12:41:05Z 窗前 cs/new 存档](https://web.archive.org/web/20250131124105id_/https://arxiv.org/list/cs/new)的同一 Friday 页表头及 288 New 条目边界（首个请求超过超时，头部可读；完整组数以窗内检得页为准）。`[arxiv.org/list/cs/new]`、`[arxiv.org/list/cs.CL/new]` 用 [Wayback available](https://archive.org/wayback/available?url=arxiv.org/list/cs/new&timestamp=20250202120000) 以 `20250202120000` 请求相邻捕获，仍分别指向上述窗内两份捕获。查 [arXiv status](https://status.arxiv.org/) 与 `arXiv January 31 2025 February 1 2025 announcement deferred` 补信号，未获目标时段的单独临时公告，现状页不证明历史从未有过例外。

按共同公告门槛覆盖 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 的约定切片：语言模型、MoE 和后训练；GPU 推理/KV/cache/通信/调度与编译；多模态/VLA/World Model；Agent/RAG、工具和评价。没有本窗常规榜可进入分类题摘分流；仅检查旧 `cs` 母榜（跨类已重叠）与 `cs.CL` 小榜边界，不逐扫 602 条，也不把搜索引擎称为完整外部首发证明。对公开日期作有界判定，未假设“无人于周末发布论文”。

## 具名原件、筛选与停止位置

| 来源 | 权威入口、检查位置和紧邻线索 | 本窗处置 |
| --- | --- | --- |
| OpenAI | [Research](https://openai.com/research/)切片以 `OpenAI o3-mini January 31 February 1 2025 announcement release` 找到[首发公告](https://community.openai.com/t/launching-o3-mini-in-the-api/1109387/1)、[根 JSON](https://community.openai.com/t/1109387.json)和[发布正文](https://openai.com/index/openai-o3-mini/)；定点[模型页](https://developers.openai.com/api/docs/models/o3-mini)、[现行退役表](https://developers.openai.com/api/docs/deprecations)，不回投产品现状 | API 根贴 `1497229` 是本窗准入；12 月同型号预览是窗外先事；system card 另作日期保留（下节） |
| Anthropic | [Research](https://www.anthropic.com/research)及[官方 release notes](https://platform.claude.com/docs/en/release-notes/overview#january-31-2025)，相邻段为 Jan 23（Citations/文档输入）、Jan 31（Java SDK beta）、Feb 10（组织 ID 响应头）；Jan 31 跟到 [`v0.1.0` release 对象](https://api.github.com/repos/anthropics/anthropic-sdk-java/releases/tags/v0.1.0)和差分，不扩到代码项目日历 | `published_at=2025-01-31T20:54:29Z`，北京 02-01 04:54:29。新增单必需属性的 union 构造便利函数、内部对象构建调整与文档，非模型、推理或服务端接口增量。正确性信号单列下一段 |
| Google AI | [Google DeepMind Research](https://deepmind.google/research/)及[新闻档页第 8 页](https://deepmind.google/blog/page/8/)查临近的 Gemini 与安全框架；[Google Research Publications](https://research.google/pubs/)的年度入口仅作导航，`site:research.google OR site:deepmind.google OR site:blog.google` 下按本窗模型/训练/推理/多模态题名搜索，不扫 700 条年度目录。官方 [Gemini App 2.0 Flash](https://blog.google/feed/gemini-app-model-update-january-2025/) HTML `datePublished=2025-01-30T21:00:00+00:00`（北京 01-31），下一可定位 [Gemini 2.0 多模型更新](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-updates-february-2025/)标 Feb 5 | 没有确认其他本窗候选。排除指令只用于 `FDruZlKWUb`，查询中排除该 ID/标题，无打开、镜像或恢复；现行年度索引不构成每日时间戳全集 |
| Meta / FAIR | [Research](https://ai.meta.com/research/)用 `ai.meta.com`、`about.fb.com`、`research.facebook.com` 上 FAIR/Llama/Agent 与日期下钻，边界核 [Our Approach to Frontier AI](https://about.fb.com/news/2025/02/meta-approach-frontier-ai/) 的首发 `February 3, 2025`，不是页面后续更新的 `April 20, 2026` | Frontier Framework 窗外，垂直应用、公司业务及后续模型导航不混入；无确认本窗候选 |
| Qwen | [Qwen Blog](https://qwenlm.github.io/blog/)定点 [Qwen2.5-VL](https://qwenlm.github.io/blog/qwen2.5-vl/) Jan 26、[Qwen2.5-Max](https://qwenlm.github.io/blog/qwen2.5-max/) Jan 28；[Model Studio 版本表](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/newly-released-models)检查可见国际区 Jan 30 与中国内地 Jan 27、Feb 3 的相邻段，不把 `qwen-*-2025-01-25` 型号标记当公布日期 | 模型官方首次发布均在窗外；聚合目录的 Qwen VL Max `February 1` 日期线索没有对应的新首发原件。官方原条目已覆盖该产品变化，不把重复上架或第三方目录日期作新事件 |
| DeepSeek | [官网](https://www.deepseek.com/)连接 [API 发布档](https://api-docs.deepseek.com/updates/)，R1 发布段 Jan 20 到下一模型版 Mar 24；[Janus 作者仓库](https://github.com/deepseek-ai/Janus#news)明确 Janus-Pro Jan 27。补 [R1 Releases API](https://api.github.com/repos/deepseek-ai/DeepSeek-R1/releases?per_page=100)一页只有 1 条六月版本，不以空窗口推断没有原始 R1 发布 | R1 与 Janus-Pro 均为窗外事件，未发现新技术事件落窗 |
| Moonshot / Kimi | [Kimi Platform Blog](https://platform.kimi.com/blog)史段从 2024-09-02 到 [Kimi Latest 2025-02-17](https://platform.kimi.com/blog/posts/kimi-latest)，[开放平台 changelog](https://platform.kimi.com/blog/posts/changelog)无 02-01 独立记录；[Kimi-k1.5 作者仓库](https://github.com/MoonshotAI/Kimi-k1.5)定点核[目标前 README 提交](https://github.com/MoonshotAI/Kimi-k1.5/commit/49c36015cfd6ce5dcb08e973dd4ae96d253e6f69)及 [arXiv:2501.12599](https://arxiv.org/abs/2501.12599)；该早期模型在 Jan 20–23 已有技术原件 | 二手年表提到 Jan 31 App/Web 上线同一 k1.5，未定位带新增推理、工具界面或 serving 约束的一手技术差分；不把分发渠道线索算模型首发，也不为已明确无增量的渠道记录补造北京时间。代码 Releases API 无条目不是唯一证据 |
| Z.ai / 智谱 | [官方 Research](https://www.zhipuai.cn/zh/research)、[官方发布说明](https://docs.z.ai/release-notes/new-released)、[公司里程碑](https://www.zhipuai.cn/en/about)及[GLM-4 Releases API](https://api.github.com/repos/zai-org/GLM-4/releases?per_page=100)首末一页零条；定点关键词 GLM、GLM-PC、AutoGLM、模型/Paper 向 Jan 31/Feb 1 收窄，再看 GLM-Zero-Preview 和 AutoGLM Rumination 边界 | 可见官方时间线仅能证明具名里程碑在其它时段，当前目录不是每日历史快照；未定位本窗新增技术原件 |
| ByteDance Seed | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[GitHub](https://github.com/ByteDance-Seed)、[官方模型表](https://seed.bytedance.com/en/seed_model_portfolio)定点到 [Doubao-1.5-pro](https://seed.bytedance.com/zh/special/doubao_1_5_pro/) 2025-01-22 与 Seed1.5-VL 2025-05-13；按推理、MoE、模型训练、Agent 日期查漏，不扫其 AI for Science 线 | 已知相关官方技术发布不落窗，未定位新技术原件；现有论文页不提供当日快照 |
| 百度 ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)按文心、多模态、推理及日期收窄，[PaddlePaddle/ERNIE release API](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100)一页 1 条六月开源发布；[百度一季报](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results)原载 ERNIE 4.5 / X1 首发在三月 | 三月首发与六月开源各为不同窗外事件；没有定位 Jan 31/Feb 1 新的合格技术事件，现有博客非历史逐日全集 |
| 小米 MiMo | [MiMo](https://mimo.xiaomi.com/)及[首个作者仓库元数据](https://api.github.com/repos/XiaomiMiMo/MiMo) `created_at=2025-04-26T09:31:17Z`、[作者 README](https://github.com/XiaomiMiMo/MiMo/blob/main/README.md)命中首个公开 MiMo 方向，而非早期其他小米 AI 活动 | 历史目标窗尚无此 MiMo 公开研究入口；不把仓库创建当作所有项目的发布时间 |
| MiniMax | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)以 MiniMax-01、长上下文、Agent、语音/图像和目标日期查，[MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) Jan 15 与 [Image-01](https://www.minimax.io/news/image-01) Feb 28 可见，[MiniMax-01 GitHub release API](https://api.github.com/repos/MiniMax-AI/MiniMax-01/releases?per_page=100)一页零条 | MiniMax-01 与 Image-01 都是窗外事件；没有定位中间的本窗技术原件，现有产品/研发入口不构成历史时段的详单 |
| 腾讯混元 | 根据用户指示，不打开任何腾讯混元原始入口或镜像 | 授权排除，不作命中或覆盖判断 |

### Anthropic Java SDK 的正确性信号（已定点排除）

`v0.1.0-alpha.11...v0.1.0` 的[精确改动 #103](https://github.com/anthropics/anthropic-sdk-java/commit/052894b2a757a4436194266fe41677239b6fa17a)中，`RetryingHttpClient.kt` 的同步/异步失败响应路径先读取 backoff 相关字段，再在重试前关闭被弃用的 `HttpResponse`；最后返回的响应仍归调用者。在同一 patch 的 `RetryingHttpClientTest.kt`，WireMock+计数器验证只剩最后一个 response 打开。核过实现和测试源码，未运行测试，也未取得吞吐、token 流或服务故障证据。这是一个 Java 客户端实现纠正现有 HTTP 响应资源所有权，不改变重试条件、对外 Messages API、模型执行或计费/工具幂等，不能外推 runtime retry 新机制或生产可靠性。修复标签本身不作排除依据；排除的是读过精确行为后证据增量不足。

## OpenAI 分离事件的日期权限

公开 API 是本窗唯一通过准入的家族，根贴 `staff:true`、`created_at=2025-01-31T19:38:51.575Z`，与发布正文、当前模型页校验历史接口身份；现行文档里的退役标记不是本窗事件，也不是当时接口功能的反证。公开 API 与 preview、system card 不是同一时刻。

[system card 官方页面](https://openai.com/index/o3-mini-system-card/)仅标 `January 31, 2025`；[档存官方 PDF](https://web.archive.org/web/20250131182131id_/https://cdn.openai.com/o3-mini-system-card.pdf)返回 `HTTP 200`、`Content-Type: application/pdf`、`x-archive-orig-last-modified: Fri, 31 Jan 2025 05:31:31 GMT` 和 `memento-datetime: Fri, 31 Jan 2025 18:21:31 GMT`。来源可分别支持对象修改与可访问最迟观察，不支持实际首发时刻：北京时间分别是 01-31 13:31:31 和 02-01 02:21:31，跨自然日。官网日期无时区，产品页与证据快照不能把 card 独立首次公开锁进本窗；保存安全评价透明度相关材料身份就停止，不把细节、安全结论或后续报告当成当窗贡献。
