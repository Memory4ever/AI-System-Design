# 2024-11-26 Daily：2024-11-25 北京窗口的来源及筛选记录

检查时间：`2026-12-02T20:24:34+08:00`；实际处理止于 2024-11-25 一天。原始入口如下，不使用 Catchup，不从周报或其他 Daily 反推。用户明确暂停的腾讯混元整源/不可分材料、指定 OpenReview 记录未查询；以下不存在关于暂停范围的无遗漏断言。AI for Science 暂不开展。

## 原榜、日期与主题过滤

- 原件：[Wayback `id_` raw](https://web.archive.org/web/20241125023439id_/https://arxiv.org/list/cs/new)。HTTP 200，`memento-datetime: Mon, 25 Nov 2024 02:34:39 GMT`，`rel=original` 指向 `https://arxiv.org/list/cs/new`。本次消费 HTML SHA-256：`bdbaa3961f084fa54c65a92d018f7615e4924cebabe9e49ca4fd9fe88b07f854`。
- 原 HTTP 文档标题 `Computer Science`，列表日显示 `Showing new listings for Monday, 25 November 2024`，`Total of 574 entries`，page capacity 2000；三段各为 320/320、44/44、210/210，已到文档 Replacement 尾，不分页。宽榜中的条目计数不是独立候选数。
- [当时 arXiv 官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)：America/New_York 冬令 11-24 周日 20:00 对应 UTC 11-25 01:00 / 北京 11-25 09:00。归档 02:34Z 已确见该期；下一周一夜的公告归北京 11-26。v1 提交日期不用于替换公布日（例如 `2411.14458` 的 v1 提交在 11-16，但真实可见于生成在当窗的公告）。正式选中使用 raw `New` 中相应 arXiv ID 的 v1 以及当期 `Replacement` 中版本史吻合的 v3/v4；交叉收录不重复计分。
- 实际筛法：读取 `<dt>` 条目的展示 ID 与对应 `<dd>` 的 `list-title`、`list-subjects`、完整 `mathjax` 题摘和 comments；三段使用 ID 关联，不串天。不以主题关键词代替贡献判断。先看 `cs.CL/cs.LG/cs.DC/cs.AI` 的语言模型、新训练/优化、上下文、推理服务、Agent 和验证，再以 `cs.CV/RO` 补视频/图文生成、表示、VLA、动作扩散；`cs.AR/PL/OS/PF` 补模型 runtime、硬件和可执行语法，`cs.IR/MA` 补 RAG 与 Agent 协同。人工浏览上述类别题行复查漏掉的新命名（如 FLARE、CoordTok、DyCoke、XGrammar），跨分类按唯一 arXiv ID 合并。Cross-list 仅保对应主题线索；Replacement 只读有机制、评估或安全/修订信号的具体近邻版本。名单之外的传统分类、行业活动和明确不相关的题行没有逐项读摘要。
- 精确 arXiv HTML `https://arxiv.org/html/<ID>v<N>` 作证据，`https://arxiv.org/abs/<ID>` 与原页 Comments 作身份/版本/撤回和勘误的轻量复查。出现有意义的差额时读受影响正文而不读所有版。下文是分层抽检的可重开记录，不是把宽榜每项另建关单队列。

## 查重／定点回查

| 身份 | 原件与结论 |
| --- | --- |
| RE-Bench `2411.15114` | [METR 11-22 发布](https://metr.org/blog/2024-11-22-evaluating-r-d-capabilities-of-llms/) 已带主要预算比较和 [同核作者 PDF](https://metr.org/AI_R_D_Evaluation_Report.pdf)。不是本窗正文首发；不据日期误记为 arXiv 最新发现。 |
| Tülu 3 `2411.15124` | [Ai2 11-21 说明](https://allenai.org/blog/tulu-3-technical) 直接给出 [Tech Report](https://allenai.org/papers/tulu-3-report.pdf) 与已公开 recipe。此处不扫描 Ai2 每周组。 |
| AttriBoT `2411.15102` | [ICLR 原公开稿](https://openreview.net/forum?id=9kJperA2a4)，[原 API 精确题名检索](https://api2.openreview.net/notes/search?term=AttriBoT&limit=15) 中 `9kJperA2a4` 的 `readers=[everyone]`、`odate=2024-10-04T02:22:45Z`，同标题、作者与 LOO／缓存／代理模型机制。不拿 v1 arXiv 重新声称正文首次公开。 |
| Tra-MoE `2411.14519` | [OpenReview 早期条目](https://openreview.net/forum?id=InUpEfpXQS)，[精确 API](https://api2.openreview.net/notes/search?term=Tra-MoE&limit=15) 的 `InUpEfpXQS` 为 `everyone`、`odate=2024-10-04T02:22:45Z`，核心同为按点轨迹、Top-1 MoE 与 2D mask 供 policy 条件，但该投稿已撤回，不收录、不评分、不作正面证据。arXiv v1 的有效身份不受该撤回替代；本窗看到的新版本不是同核心第一公开，题摘及方法主线未显示需独立采用的新增结论。 |
| XGrammar `2411.15100` | [原 PyPI 元数据](https://pypi.org/pypi/xgrammar/json)：0.1.0 至少有文件 `2024-11-22T18:15:29.566584Z`；0.1.1 `2024-11-24T02:11:28.606962Z`。仓库较早可见与发布软件不等于已有该份受控论文数据；本窗只采 v1 的精确证据，见日报。 |
| CoordTok / DyCoke / Ranking / LLM-Modulo / Double-Ellipsoid / ReVisionLLM / WildLMa / DiffusionDrive | OpenReview [精确题关键词接口](https://api2.openreview.net/notes/search) term=`CoordTok`/`DyCoke`/`Ranking Unraveled`/`Robust Planning with Compound`/`Double-Ellipsoid Geometry`/`ReVisionLLM`/`WildLMa`/`DiffusionDrive`，每个 `limit=20`，只对题名一致的 root records 看 `odate/readers`；后续出版、CoRR 年份记录和空 `odate` 不是此前已公开证据。LLM-Modulo 早期 position paper 并非本研究的四域实验。 |
| ADOPT `2411.02853v3` | [OpenReview 正式记录](https://openreview.net/forum?id=rzvVm0LsyK) `everyone`、`odate=2024-11-06T06:18:46Z`。[v2](https://arxiv.org/html/2411.02853v2)→[v3](https://arxiv.org/html/2411.02853v3) 实际主文本 diff 只有 §4 两段：gradient update 更清楚地表述为 parameter update，移动带裁剪版本的引介；近零不稳定条件、式、算法2与 Theorems E.2/E.3 未改。轻量检查后关闭非实质修订。 |
| Quantization without Tears `2411.13918v2` | [v1](https://arxiv.org/html/2411.13918v1)→[v2](https://arxiv.org/html/2411.13918v2) 主文本仅新增贡献者分工；未改变方法、实验或保证。 |
| Just In Time Transformers `2410.16881v2` | [当期版本](https://arxiv.org/html/2410.16881v2) 及原 v1 的任务/摘要；目标为住户智能电表分类及消费预测，具体替换不改变当前 LLM 模型/系统设计。 |
| NonGEMM / FrontierMath | raw 对应 #423/#517；[2404.11788 版本史](https://arxiv.org/abs/2404.11788)，[2411.04872 版本史](https://arxiv.org/abs/2411.04872)。正文对照指向日报 §4；用本次修订的已比对段落，不借提交时间代归属，也不复收原家族。 |
| ScribeAgent | [版本史](https://arxiv.org/abs/2411.15004) 提示新摘要数改变；只比 [v1](https://arxiv.org/html/2411.15004v1) 与 [v2](https://arxiv.org/html/2411.15004v2) 的前言、WebArena §4.3/T7–8，确定新增 AgentOccam 对照和原 14.1% 不能采用。 |

## 排除与未采用项（代表性分层）

| 原始身份 | 处置理由 |
| --- | --- |
| [Engineering Education `2411.14433`](https://arxiv.org/abs/2411.14433)，[Medical Agent `2411.14461`](https://arxiv.org/abs/2411.14461)，[ReXrank `2411.15122`](https://arxiv.org/abs/2411.15122) | 技术教育情境、医疗场景迁移和专科放射报告榜单不是项目模型/推理机制；后一两项也不能经 Agent/Eval 章节重引医学研究。 |
| [World Models Survey `2411.14499`](https://arxiv.org/abs/2411.14499)，[Middleware vision `2411.14513`](https://arxiv.org/abs/2411.14513) | former 按理解现状/预测未来归纳已知框架，后者描绘自托管/中间件愿景；完成题摘后未见新增机制、独立对照或经验证失效边界。 |
| [The Impossible Test `2411.14486`](https://arxiv.org/abs/2411.14486)，[VisGraphVar `2411.14832`](https://arxiv.org/abs/2411.14832) | 特定合成题/图样的新评价数据。前者的“故意不可解”题组和承认不知道的比例不足以隔离能力、难度与写作约定；后者的图线、重叠与布局局部变体并未证通用多模态设计边界。均非因“是 benchmark”自动排除；对照 AbilityLens 进候选的训练时间/分项指标不等价证据。 |
| [GhostRNN `2411.14489`](https://arxiv.org/abs/2411.14489)，[EdgeFlowNet `2411.14576`](https://arxiv.org/abs/2411.14576) | 前者的 hidden state 替代依赖语音 KWS/增强小型 RNN 的观测，不能作为基础模型状态一般冗余；后者是 tiny robot 光流模型，未出现 VLA／World Model 的新分责。 |
| [FedMLLM `2411.14717`](https://arxiv.org/abs/2411.14717)，[Star-Agents `2411.14497`](https://arxiv.org/abs/2411.14497)，[SRSA `2411.14574`](https://arxiv.org/abs/2411.14574) | 模态异质数据下组合既有 FL 策略、评估器打分后重分配生成 agent、以及多查询策略路由都可关联 owner；就题摘及可定位配置而言，尚不能把提分从数据覆盖、二级评价者和多次调用预算中分离而形成新的系统边界。保留原身份，不因某机构署名不合范围或访问成本排除。 |
| [VisionPAD `2411.14716`](https://arxiv.org/abs/2411.14716) | 驾驶感知预训练对照本身不改变模型或以上系统边界。对比当日纳入的 DiffusionDrive 有独立动作生成与步数/计算取舍，BIP3D 的 2D 语义与 3D 位置通道分拆只支持离线空间感知。 |
| [HeadRouter `2411.15034`](https://arxiv.org/html/2411.15034v1)，[mR²AG `2411.15041`](https://arxiv.org/html/2411.15041v1) | 定点试读 §3–5/§3–4。前者的实例内 head 选择与双 token 修补仅支持专用图像编辑配置，额外校准与控制策略伴随未分离；后者把“是否检索”和“读哪些片段”联合到视觉问答微调，主要依赖 INFOSEEK/Enc-VQA 特定引擎、训练数据和评估侧同配置，未新增足以替代通用证据选择机制的外部有效性条件。 |
| 安全主题定点 `2411.14502`、`2411.14842`、`2411.13587` | 宽榜含相关信号，抽查的是公开状态与风险/防御意义。竞赛自动探测材料、单通道干扰敏感性榜单以及 VLA 扰动报告不足以直接选出可复用且独立验证的防御机制；不以公开排名、攻击可复现性或操作步骤作本项目知识，也不实施攻击。有关原始条号可从 raw 列表复核。 |
| [MiniMax 旧条款 `11/25/2024`](https://chat.minimax.io/doc/terms-of-service.html) | 日期为服务条款修改，不是技术论文、模型公开或系统行为证据。 |

## 官方目录与版次证据

- [OpenAI News RSS](https://openai.com/news/rss.xml) 的 2024-11-21 `10:30:00 GMT` 与 12-04 `10:00:00 GMT` 夹住窗口；[Qwen 官方 RSS](https://qwenlm.github.io/index.xml) 11-15 与 11-28 已带 `+0800`。两者检索在相邻条目截止，不翻全年新闻。Kimi [变更日志](https://platform.kimi.com/blog/posts/changelog) 从 11-04 到 12-02；[官方 Blog](https://platform.kimi.com/blog) 对该日期做站内条目定点，未把 API 旧收费变化搬入本日。
- [Meta 全球检索 11/12 页](https://ai.meta.com/global_search/?page=11) 由 12-09 流模型页面至 11-20 多场 NeurIPS 版本，[Meta blog](https://ai.meta.com/blog/?page=12) 同期到 11-19；没有按目录日期重新收旧论文。DeepMind [公报第 3 页](https://deepmind.google/research/publications/page/3/) 翻到 11-26 / 11-22，两端条目独立判日期；[Google CVPR 历史组织页](https://research.google/conferences-and-events/google-at-cvpr-2025/) 对上 §3 同家族 Context-Aware Multimodal Pretraining，2025 年目录不是 2024 年新事件。[Understanding LLM Embeddings for Regression](https://deepmind.google/research/publications/135718/) 目录标 11-22 并直链 arXiv，无不同全文；其数值序列化/平滑现象限定下游低维预测，未作为通用 LLM 表示结论采用。
- [DeepSeek 的 11-20 官方技术通知](https://api-docs.deepseek.com/news/news1120/) 与目录相邻版本、Z.ai [正式 Research](https://www.zhipuai.cn/zh/research) 及旧模型仓库对 11-24/25/26 做名称-日期补检；普通社区 issue 和再次入榜不算厂商 release。
- [Seed 官方目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)，`x-tt-locale: US`。论文 `ArticleType=1` 第一页实际英条目 19，日期从 12 月先跨 11 月结束于 10 月，第二页也过窗；不采用全站 `total`。`article_type=2` 博客第 0 页 2 条、page token 20 空且 `has_more=false`。`ArticleMeta.PublishDate` 原值 `1732550400000` = UTC 11-25 16:00 = 北京 11-26 00:00 的 DiG 只是目录收录，[arXiv 原稿](https://arxiv.org/abs/2405.18428) 已是 5 月正文；相邻 DSTC 原值 `1732032000000` 是北京 11-20。两条博客是实验室/中心成立，不是本日技术成果。
- 百度千帆平台更新记录的[官方静态原件](https://bce.bdstatic.com/p3m/ai-doc/online/WENXINWORKSHOP/ai-doc/WENXINWORKSHOP/page-data/Dlfmc9dxj/page-data.json)，文档路由迁移后浏览页可能重定向；本地恢复的渲染页标题为“平台更新记录”，按 2024年11月 h2 截至下个月份边界，共 25 条数据行（表头不计）。11-25 的 SDK 行仅加入 ERNIE-Character-Fiction-8K-Preview（原文注明 10-28）与 Qianfan-Agent-Lite/Speed-8K（原文注明 11-21）的调用途径，不能当三个新模型或行为机制；11-26 API 模型详情条目已出窗。MiniMax 和 Z.ai 的更早官网只限可恢复的目录/具体命中，不宣称全站找齐，详见日报 §2。

## MCP：包与公告是两种事件

- Anthropic [MCP 公告](https://www.anthropic.com/news/model-context-protocol) HTML 的 article 日期 `Nov 25, 2024`，JSON-LD 和 article meta 都复制 `2024-11-25T00:00:00.000Z`。它是内容日期字段，不把固定午夜当可证实际发布时刻。描述的是本地客户端与能力 server 的协议/SDK、示例，不采后版 transport/auth 语义。
- 随后恢复的原域 News [11-29 快照](https://web.archive.org/web/20241129235416id_/https://www.anthropic.com/news)与[12-01 快照](https://web.archive.org/web/20241201010440id_/https://www.anthropic.com/news)，两份对象均为 `slug.current=model-context-protocol`、`title=Introducing the Model Context Protocol`、`publishedOn=2024-11-25T15:50:00.000Z`（北京时间 11-25 23:50）；独立复核解开原始页面数据后验证 AWS 是另一对象（11-22 13:00Z）。据此采用公告的官方日期，不把 `publishedOn` 当最早观测、registry 上架或规范仓公开。未出现同窗独立机制或评价增量需要第二次采用。
- [`2024-11-05` revision](https://modelcontextprotocol.io/specification/2024-11-05)、[Lifecycle](https://modelcontextprotocol.io/specification/2024-11-05/basic/lifecycle)、[Transport](https://modelcontextprotocol.io/specification/2024-11-05/basic/transports)：历史版遵循 JSON-RPC、client/server ability negotiation、`stdio` 和 HTTP+SSE；可编码为 tool 的能力不授真实执行权。Revision 串不是日期公开证据。GH Archive 的 specification repo 11-25 `WatchEvent` 为 16:34:31Z、`PublicEvent` 为 16:45:44Z；两者在北京 11-26。这是已观测记录，不自行推出更早任何服务器/文档都不可见。[员工公开帖](https://x.com/alexalbert__/status/1861079762506252723) 的雪花 ID 换算 `2024-11-25T16:09:27.228Z`；[同期发链接记录原 JSON](https://hacker-news.firebaseio.com/v0/item/42237424.json) 的 1732551262 是 `16:14:22Z`，都只给北京 11-26 的可见上界。没有 11-25 北京更早公开原件时不入本窗。
- 官方 [npm packument](https://registry.npmjs.org/@modelcontextprotocol%2fsdk) 给 `0.7.0=2024-11-20T21:30:47.952Z` / `1.0.0=2024-11-25T15:06:19.231Z`（北京 11-25 23:06）。同包此前已有 `0.4.0`。比较原 [0.7.0 tarball](https://registry.npmjs.org/@modelcontextprotocol/sdk/-/sdk-0.7.0.tgz) (`7a56542875b3cd0d421a26e1cc6c93c534c7979f3852f9701dd29cad49c3b625`) 与 [1.0.0 tarball](https://registry.npmjs.org/@modelcontextprotocol/sdk/-/sdk-1.0.0.tgz) (`b8e3eccebdd8223ef272566e60a336cf009251f130d100e2f873abbb81d22589`) 的成员名及逐文件内容 SHA-256：同文件列表，差额只有 `package/package.json` 版本号和 `package/README.md` 增加 documentation／specification／example servers 三链接。已发 JS、类型声明与 maps 不变，不作技术候选。这不改动公告归属。
- [Books Ch83](../../../../../books/part-07-agent/83-mcp.md) 已有接口扇出、Host/Client/Server、发现、协商与授权分界；新版 HTTP 及授权便利不能倒填历史。正式规范具名事件另按其原物件与公开依据评估，不拿公告第二次计分。
