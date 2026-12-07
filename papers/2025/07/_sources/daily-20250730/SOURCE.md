# 2025-07-30 来源与停点

窗口：2025-07-29 BJT（UTC [07-28 16:00, 07-29 16:00)）。本日独立启动，不从旧日报或周报反推。初检 2026-11-23T13:21:37+08:00。不访问混元，不用 Catchup，不扫周频。本文件仅记实际取得证据与停止条件。

## arXiv 当日公告

- [Wayback Availability](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250729120000)为 `20250729120000` 查询返回 `20250729120336`、status 200。实际 GET [官方 CS 公告历史页面](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new)：页头 Tuesday, 29 July 2025，New 773/773，Cross 71/71，Replacement 566/566。首次 22s 传输超时、重取同一原件完整成功；完整响应 4,197,586 bytes，SHA-256 `8ae6f47cdb38536517fe1773f001fcdcbf36f671d52b9cfe0d5a2580d738828b`。
- 三段原件锚：[#item1](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item1)、[#item774](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item774)、[#item845](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item845)。三个栏的 1,410 行是原始条目，不是唯一家族/候选数。按[当时适用的官方日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md#announcement-schedule)，对应北京自然日公告，非论文提交日或归档抓取时刻。
- 主题限 CS CL/LG/DC/AI，扩到 CV/RO、AR/PL、OS/PF、IR/MA 同主题：推理 cache/量化/投机、训练与后训练、长上下文数据、MoE、Agent、跨模态表示／世界模型。第一轮标题线索 122 New、8 Cross、85 Replacement（同页的字面预筛，未去重、未逐项判定）；第二轮加 compiler/kernel、offload/checkpoint、并行/调度、prefill／KV、偏好优化、模态控制与数据选择别名，字面匹配 44 New／1 Cross／38 Replacement（与第一轮相交，不相加为分母）。据此实际后批见 [SCREENING](SCREENING.md)；标题过滤不是逐项题摘或最终处置。首批实读见 [CALIBRATION](CALIBRATION.md)，其余不把 1,410 行排成阅读队列。
- 窄尾补检同一原件，既有条目剔重后按 cache、kernel、quantize、serving、inference、speculative、latency、parallel、tokenizer、加速、调度和执行状态与模型/硬件信号交叉。实读 3 个新增 New 完整题摘：#769 转为拟送，#126/#489 按贡献／范围排除，均见 [筛选停点](SCREENING.md#系统补检代表排除)。此步不新增 Cross／Replacement 的逐项阅读义务。

## 机构与实际触发

- Google：目标日 [Blog 正文](https://research.google/blog/simulating-large-systems-with-regression-language-models/)明链[六月 arXiv v1](https://arxiv.org/abs/2506.21718v1)，[DeepMind 论文页](https://deepmind.google/research/publications/page/2/)同时标该文 06-26，目标日在 07-21／08-01 间无该页条目。定点 GET [GitHub 仓库原字段](https://api.github.com/repos/google-deepmind/regress-lm) `created_at=2025-06-09T15:08:53Z` 只是创建；限定 UTC 07-28T16:00:00Z～07-29T15:59:59Z 共一条[官方提交](https://api.github.com/repos/google-deepmind/regress-lm/commits/ef6a6d7377db1b7308cc002197f733ccb5c1cd44)，`2025-07-29T03:59:06Z`。实际 diff 两处独立：README 增已有 T5Gemma 用法、实现换类名，测试调整期望 loss/整理例子；没有当次新回归机制，不能以测试改值称测得质量提升。[PyPI 原记录](https://pypi.org/pypi/regress-lm/json)首个包 0.0.1 最早 `2025-08-01T19:15:55.728193Z`，窗外。Google Research Publications 不由 Blog 和 DeepMind 页代证。
- Qwen：[BF16](https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507/commits/main)和 [FP8](https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507-FP8/commits/main)各读至首次上传/初始化和次日配置/文档变化；API 入口未取到原字段，正常作者人类可读时间轴可读。公开日与提交日期不同；继续定点核作者正式公告及固定制品，当前卡的 1M 不倒填早制品。 [官方项目发布表](https://github.com/QwenLM/Qwen3/blob/main/README.md)明确标该型号 2025-07-30；按官方日期级收据不纳入。旧权重提交不证明当时仓库已公开，07-29 配置变化不当新 checkpoint。只接受同一固定制品的可定界公开记录重开。
- Kimi：[Platform Blog](https://platform.kimi.com/blog)原 `time` 为 07-11、07-17、08-01、08-22，07-17／08-01 夹窗。K2 当窗[精确 v1](https://arxiv.org/html/2507.20534v1)实查升权广播与 H800 Appendix G/Fig.13：广播全参数、推理端选择装载、H2D 与广播冲突时回退两阶段都对得上 [07-22 已存的具名报告证据](../../23/README.md#kimi-k2-技术报告首次完整提交)。原 GitHub PDF 与 arXiv PDF GET 各因 25s 超时只收到部分字节，不把部分文件或校验和当完整比对；已核机制不再采用，若有具名新披露只重开该差额。
- 其余机构历史与现行入口的实际取得范围见 [日报 §2](../../30/README.md#2-来源覆盖)：OpenAI／Anthropic／Meta／DeepSeek／ERNIE 的实际近档是各自的上一段或精选页，未据页面可读补造连续目录。Anthropic 近档中的 `siteSettings._updatedAt=2025-07-28T19:18:26Z` 只是页面设置更新时间。Z.ai 官方发布正文当前不能恢复时不换路证明日期；MiniMax 三个现行站点为可读索引，非 2025 当日分段。混元只按用户停点零请求，没认定其他需要扩扫的按需 release。

### 机构子流补核

复查起始 2026-11-23T15:32:30+08:00。下列为本窗实际的新原件或可执行入口的停点；不把发布日期标签、Git 创建日、公告发布时间与抓取时刻互相替代。

| 来源 | 新实读、限定结果与终点 |
| --- | --- |
| OpenAI | 实取[官方 Research Index 的归档首页](https://web.archive.org/web/20250729225730id_/https://openai.com/research/index/)（抓取 07-29 22:57:30Z，即 07-30 06:57:30 BJT；解压后 257,415 B）。All 页为按日期倒序的 9 张卡，首个原始 `time=2025-07-22T10:00` 不带偏移，末卡 04-16，随后是 Load more；窗口之后的归档、首卡明显早于本窗，限定为「该公开 Research Index 当时首页无本窗研究」，不因久远分页扩扫。另实际读 [Study Mode 作者产品文](https://openai.com/index/chatgpt-study-mode/)的构建／限制及[产品 Release Notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)同名条目，两处公示日 07-29，未见带偏移的原发时分。它采用自定义系统指令，文中明确存在不一致和错误，未披露新的训练机制或控制学习效果的比较；贡献排除不依赖日期边缘。产品流与 Research Index 不是同一分母；开发者 API 旧连续段另缺，不由两者代证。 |
| Anthropic | 实取 [官方 Newsroom 窗内前帧](https://web.archive.org/web/20250729015058id_/https://www.anthropic.com/news)与[窗末后帧](https://web.archive.org/web/20250730064331id_/https://www.anthropic.com/news)，分别为 07-29 09:50:58 BJT 与 07-30 14:43:31 BJT（各解压 561,820 B，不以此签逐字相同）。实际所列新端都是 07-24 Claude Code 团队实践，没有 07-29 Newsroom 文章。连续的 [Claude Platform 原日志](https://platform.claude.com/docs/en/release-notes/overview#july-28-2025)实际夹 07-28→08-05，07-28 是 `text_editor_20250728`（可选查看截断预算与若干修复），无 07-29 日栏，不从版本名字或无偏移的 07-28 日期倒填时分。复取 [07-30 Research 原页](https://web.archive.org/web/20250730041243id_/https://www.anthropic.com/research/)仍是主题落地页，无目标日期正文列表；平台日志和 Newsroom 完成的子流不代完整 Research 历史目录。 |
| Google | Blog、DeepMind 和 RLM 代码此前已核。另读 [Google Research Publications 原目录](https://research.google/pubs/)界面实际 2025 年桶为 698，不是按日公开流；原页面 GET [年筛选参数](https://research.google/pubs/?year=2025)仍返回默认 1–15 / 11,943 和 2027 的条目，不把它当已过滤结果。当前 2025 年桶、精选论文和搜索不足以生成 07-29 的顺序子流；停止在需要有可用日序的原目录或可核具名原稿。 |
| Meta | 实取 [官方 Newsroom 07-29 12:53:59Z 快照](https://web.archive.org/web/20250729125359id_/https://about.fb.com/news/)（07-29 20:53:59 BJT；解压 227,904 B），页面所见日期至 07-25，`time` 有 `-07:00` 且同卡能并列发布和更新字段。只核当时精选新闻，没有当日完整 FAIR 序列。[Meta 07-30 具名愿景文](https://about.fb.com/news/2025/07/personal-superintelligence-for-everyone/)是后邻且没有运行机制；[Research Publications](https://ai.meta.com/research/publications/)明确不可用，停止，不换路取该页面。 |
| Qwen | 实读作者旧 [Blog 页 1](https://qwenlm.github.io/blog/)末段与[页 2](https://qwenlm.github.io/blog/page/2/)开头；研究 Blog 在 07-27 GSPO 与 08-04 Qwen-Image 夹住且无 07-29，07-22 Qwen3-Coder 在后页。链接的 [旧 Publication](https://qwenlm.github.io/publication/)是精选老稿；现行跳转目标 [Blog](https://qwen.ai/blog)本次无可读列表。不补造新站日期目录。原项目 07-30 发布事件在窗外；07-28／07-29 的 BF16/FP8 提交没有证明固定权重当时对公众可取得，原制品缺口仍留，不把两类事件合并。 |
| DeepSeek | 除此前 [API 官方日期轴](https://api-docs.deepseek.com/updates/)外，搜索命中的官方 [API Upgrade](https://api-docs.deepseek.com/news/news0725/)是 **2024** 的条目，不把月日相似当 2025 命中。未发现值得重开的具名研究事件；已有首页快照早于窗，无法用 API 夹点宣称完整 DeepSeek Research。 |
| Z.ai | [清单的 Research 首查](https://www.zhipuai.cn/zh/research)本次超时；[国际官方 New Released](https://docs.z.ai/release-notes/new-released)是更晚产品的现行短表，没有可核 2025-07 段。[作者 GLM-4.5 的 Releases 原表](https://api.github.com/repos/zai-org/GLM-4.5/releases?per_page=100)实际返回空数组，只证该 GitHub release 对象表，不证模型没发布。保留已有 07-28 发现线索；不凭该线索签首公开，不换通路取受限发布文。 |
| ERNIE | 原中文站已换版，页面指向的[正式 Research 目录](https://ernie.baidu.com/research/)超时；[PaddlePaddle/ERNIE 发布原表](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100)仅一条 `ernie-4.5`，`published_at=2025-06-30T01:15:24Z`（BJT 06-30 09:15:24）。作者 [4.5 技术报告](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf)署期 06-29，报告署期和 GitHub 实际 release 字段不是同类证据。本窗无此仓发布对象；不代历史研究流。 |
| MiMo | 复用官网论文卡 06-04／09-19 的邻点，只补官网所涉 [MiMo 参考仓](https://api.github.com/repos/XiaomiMiMo/MiMo/releases?per_page=100)与 [MiMo-VL](https://api.github.com/repos/XiaomiMiMo/MiMo-VL/releases?per_page=100)的 GitHub Releases；均实际为空数组。仅排除这两仓的 release 对象，不拿空表排除 Model Card 或研究流。 |
| MiniMax | [英文 News](https://www.minimax.io/news)现索引未回到日期段；[WAIC Keynote 正文](https://www.minimax.io/news/minimax-ceo-keynote-at-waic-2025-everyones-ai)站方日 07-30，会议发生在此前，不能移为 07-29；[M1 技术研讨原文](https://www.minimax.io/news/minimax-m1-technical-seminar-2)站方日 07-14。这两个是可读邻例，不证明是相邻日期；[M1 Releases](https://api.github.com/repos/MiniMax-AI/MiniMax-M1/releases?per_page=100)实回空数组只限此仓。用 `20250729120000` 定点查英文 Blog 存档，最近返回 2026-06-01 而非本窗，不 GET 远离目标的内容。仍无本窗连续 Research 分段。 |

Moonshot/Kimi、Seed 已有原件和边界继续复用；不重读 07-23 K2。混元仍为用户停点零请求。真正欠缺的外部原件只按上述具名入口／有日期证据重开。新增查到的发布对象、产品宣介和旧报告不触发周频列表、整仓提交或广义按需扫描。

### Seed 英文日期流

站方公开 `get_article_list_v2`，`locale=en&publish_year=2025&page_token=0&count=100&order_desc=true`、`x-tt-locale: US`。两条目标日期已在同一单调返回页夹住，末项均到六月；该页 18 个实取对象不等站方 total。用 `ArticleMeta.PublishDate` 转 BJT 的站方目录日，不当精确部署秒。

- [Publication `article_type=1`](https://seed.bytedance.com/api/get_article_list_v2?locale=en&article_type=1&publish_year=2025&page_token=0&count=100&order_desc=true)：状态 0，total 94，next token 20，12-15 至 06-26。相邻 07-31 ID 881 与 07-24 ID 300，中间无 07-29 条目。
- [Blog `article_type=2`](https://seed.bytedance.com/api/get_article_list_v2?locale=en&article_type=2&publish_year=2025&page_token=0&count=100&order_desc=true)：状态 0，total 45，next token 20，12-24 至 06-25。相邻 07-31 ID 1956 与 07-24 ID 2115，无 07-29 条目。
- 到相邻夹点并确认本页进入六月停止，不扫其他 locale、AI for Science 正文或整仓；只证两个历史目录接口的英文条目。

### SmallThinker 制品与论文

- 作者 [PowerInfer 项目 News](https://github.com/Tiiny-AI/PowerInfer/blob/main/README.md#latest-news-)明记 2025-07-27 两个 Instruct 模型及对应框架发布，直接链接制品与说明。它是作者对 release 日期的明示，优先于从 [GGUF 固定提交](https://huggingface.co/Tiiny/SmallThinker-4BA0.6B-Instruct-GGUF/commit/c529f7a78a757d73a3d363b4d9b50c98557692a3)推断公开；不授时分、各量化变体或当前正文每段的最早公开日期。[下游 issue #1461](https://github.com/kvcache-ai/ktransformers/issues/1461)正文提及集成，独立回执采原时间 07-28T19:43:44Z＝07-29 03:43:44 BJT；作者回读取到网页正文，API 在本次读取不可用，未另换通路取字段，不用它作窗前证据。
- 当窗公告 #741 的[精确 v1 §2.1/§6.1–6.3](https://arxiv.org/html/2507.20984v1#S6)明确区分预先路由与 attention 期间 IO、专家间加载/计算交错、全层共享专家缓存。当前[正式引擎说明](https://github.com/Tiiny-AI/PowerInfer/blob/main/smallthinker/README.md#intro)已经讲路由预选和稀疏计算；21B 无限制 PC 30.19 与限 8 GiB 20.30，以及 4B 对应 108.17 / 29.99，与 v1 表 4–7 同值。不能将两边同值当新跑分；限内存是特定 Q4_0 工作点，原文设备/任务对照也有反向，不把吞吐全部归给 router。
- 处分：产品/框架按官方声明在窗外，不列新品。论文公告在窗、技术 7，尚不认领机制首次披露。定点需要一份可定日期的早期引擎说明或作者同核心原件，核是否已同时解释跨 attention 的预取依赖、专家间交错及相同实测；当前 README 和早期 Git commit 各自都不能单证当时公开正文。此项停止在具体差额，不继续扫仓、模型全量历史或 v2。
- 本轮只尝试 [PowerInfer 官方 API 对该 README 路径的时段查询](https://api.github.com/repos/Tiiny-AI/PowerInfer/commits?path=smallthinker%2FREADME.md&since=2025-07-26T00%3A00%3A00Z&until=2025-07-29T16%3A00%3A00Z&per_page=10)，访问工具返回 Internal Error，未取得提交表，未换通路或以当前内容回填。论文首披露差额隔离，不用于入选、Books 或无遗漏断言；只在有带日期的旧说明或同期完整披露时重开。

### 作者交接时的来源尾项

- [OpenAI 官方开发者 API Changelog](https://developers.openai.com/api/docs/changelog)实际可读按月倒序：August 2025 的旧端为 08-07，紧接 June 2025 的新端 06-27，中间没有 July 2025 月块。只记现行公开 API 日志在此夹点没有 07-29 条目；不由缺月认证其他产品、当时不可见历史或私有部署。Research Index、具名产品、API 各自独立。
- arXiv [尾批](SCREENING.md)已有两个独立准入回执及作者必要证据；Cross 保具名撤回与两个领域代表，Replacement 保三个独核实差及两个无可证核心差额的定点。日期归属、风险隔离、代表排除不是同一层；不把 1,410 个原位置或题名匹配数当已逐项审完。日级分层复核仍由非作者完成。
- 其余机构仍按上表已得子流、可用精确入口和重开条件保留。未对受限原件换路；混元零请求，无 Catchup。外部保留项不支撑覆盖无缺口、入选、性能或 Books。

### Coverage 作者终点

只交 07-29 BJT 的实际停点，由非作者签 DAY。OpenAI、Moonshot、Seed 的可证子流及 arXiv 官方三栏按日报 §2 的范围完成作者检查。未触发新的按需目录扫描；Google RLM 只查目标日具名代码变化，SmallThinker 只核对应制品与论文归属，不打开无关 release。arXiv 不再按列表行数补队列：New、Cross 与 Replacement 保留实际分层与具名停止理由，待独立抽核。

| 外部保留 | 实际停止与重开所需 |
| --- | --- |
| Anthropic Research、Google Research Publications、Meta FAIR | Anthropic 两帧 Newsroom 与 API 夹点不能补 Research 当日清单；Google Lab 的 Blog 与 DeepMind 已核，Research Publications 的年份筛选没有给日序；Meta 精选 Newsroom 不代 FAIR。各只凭可读的当窗研究目录、或带可核日期的具名原始发布重开。对不可用的 Meta 原目录不换入口。 |
| DeepSeek Research、Z.ai、ERNIE | DeepSeek API 夹点不证明研究首页连续；Z.ai 官方研究入口超时且新日志无历史段；ERNIE release 原表止于 06-30，Research 超时。需要本窗官方 Research 归档或可定日的同事件原稿；无该原件前不从列表空值、另年公告或旧报告归因。 |
| MiMo、MiniMax | MiMo 官网论文卡夹点及两仓空 release 只覆盖已点名页面。MiniMax 两篇具名原文分别属 07-14 与 07-30，并非完整相邻日期流。只按本窗清单、带日期官方正文或固定交付对象重开。 |
| Qwen、混元 | Qwen 研究 Blog 已夹住目标日，旧 BF16/FP8 权重须另有固定制品公众可取得时间；07-30 官方发布不回填。混元零请求，无替代；仅用户解除停查重开。 |

本轮对 [DeepSeek 官网](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.deepseek.com%2F&timestamp=20250730120000)、[MiniMax News](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.minimax.io%2Fnews&timestamp=20250730120000)、[Google Research Publications](https://archive.org/wayback/available?url=https%3A%2F%2Fresearch.google%2Fpubs%2F&timestamp=20250730120000)各补一条窗后原档定位。访问工具均返回 Internal Error，未取到返回对象或快照，不叙为无存档，不更换访问路径。由此保留上表具体缺口，不签零命中。论文归属保留另见日报 §5 与对应定点记录。
