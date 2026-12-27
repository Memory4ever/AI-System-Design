# 2026-07-05 Daily 恢复：07-04 自然日证据

执行：2026-11-21 18:51（北京时间）。只补 07-04 自然日，保留原小时窗、旧空候选集与原有证据。不做每周源扫描；旧状态、登记正控和整月论文列表不成为本窗候选队列。本文件为作者证据，不是独立验收。

## arXiv：公告日、提交日、登记日三个不同字段

- [arXiv 官方公告与 2026 假日表](https://info.arxiv.org/help/availability.html#2026-holidays)与本日[旧官方原件](../../../11/_sources/daily-20261108/arxiv-rule.raw)都列纽约时间 07-03（周五）为假日；[美国 OPM 2026 假日表](https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/#url=2026)确认独立日 07-04 周六、联邦多数雇员周五补休。联邦表只证日历，arXiv 自身表及发布规则才是批次证据。
- 补窗换算为纽约 EDT `2026-07-03 12:00` 到 `2026-07-04 12:00`（右开）。普通公告在纽约周日至周四 20:00，新稿、replacement、撤回、跨分类、期刊引用都走该过程。普通两侧批次为 07-02 20:00 EDT（07-03 BJT）和 07-05 20:00 EDT（07-06 BJT）；节日可推迟，不能把这两个排程边界表述为每篇实际发布时刻。当前 [status](https://status.arxiv.org/)首页没有在历史窗编造一条公告；另按目标日查 `site:blog.arxiv.org` / `site:status.arxiv.org` 假日、延期及 LLM/Transformer、MoE、推理、Agent 的 replacement/withdrawal 线索，没有可验证的窗内例外。检索止于具名线索，不把今天的正常状态当历史证明。
- 复算 R2 查询：`client-id=arxiv.content`，`query=created:[2026-07-03T16:00:00Z TO 2026-07-04T15:59:59Z]` 或同范围 `registered:[…]`，`page[size]=100`、`page[number]=1`。[created 原件](SUP_DC_CREATED_VALID_20261106.json)、[registered 原件](SUP_DC_REGISTERED_VALID_20261106.json)的 `links.self` 一致且 `total=0`、`totalPages=0`、`page=1`；只证该 UTC 秒精度下两类登记事件切片，无下一页。相同结构的[前一日 registered 正控](SUP_DC_REGISTERED_POSITIVE_20261106.json)结果为 1,283 条 / 13 页，仅核第一页响应元数据，不读取其余页或取为本日报候选。旧 [created](SUP_DC_CREATED_20261106.json)、[registered](SUP_DC_REGISTERED_20261106.json)错误地以 `query=client:arxiv.content AND …` 过滤；其空结果不使用。[单 DOI 样本](SUP_DC_CONTROL_20261106.json)非同参数正控。
- 复用公告边界覆盖 `cs.CL/LG/DC/AI, cs.CV/RO, cs.AR/PL, cs.OS/PF, cs.IR/MA` 的 ROADMAP 主线主题，不能把分类现存文件当逐篇题摘覆盖。检查 12 个旧 `SUP_LIST_*` 响应：CL、DC、AI、CV、AR、PL、OS、PF、IR、MA 显示 `Rate exceeded`；LG、RO 为 404。新核 [cs.CL](https://arxiv.org/list/cs.CL/2026-07) 和 [cs.LG](https://arxiv.org/list/cs.LG/2026-07) 官方列表首屏，分别 1–50 / 1,833 与 1–50 / 4,097；确认是**按月份的作者/标题索引**而非每日公告，不向后分页，不由月索引授零。官方排程与登记仅是不同边界，不以一次搜索空结果替换任何一方。
- [旧 canonical 日期记录](official-arxiv-first-public-owner-receipt-v1.json)的六个原身份 `2607.03693/03751/03870/03876/03948/03964` 均为 07-04 UTC 提交，前四条 BJT 07-04，后两条 BJT 07-05；不能当日已发。最早可能进入周末后批次，足以关闭对本窗 arXiv 首次公告的归属；旧记录用了 `created`，不复用其“精确实际公告 07-07”断言，也没有必要为本窗重建六篇的窗外 owner。[既有队列](canonical-owner-candidate-queue-v1.json)原候选数 0，只用于去重。

## 每日机构：实际切片及筛选

补检限制在目标原始日期段：源有完整近窗 RSS/归档时读前后最近日期；站点关键词补检使用 07-02～07-06（两侧用来识别日期口径与重发布）及确切 `2026-07-04 / July 4, 2026 / 7 月 4 日`，按模型、训练、推理、多模态、Agent 发布词缩小范围，首屏无相关版本线索则停止，不把搜索摘要当正面证据。下表将具名活动与停止界分开记录。搜索引擎日历标注不是发布日期。

| 来源 | 可复读锚点、检查/停止边界 |
| --- | --- |
| OpenAI | [官方 RSS 原件](SUP_OPENAI_RSS_20261106.raw)有 1,366 个 `item`，按原 `pubDate` 转 BJT 后仅核目标日夹界：06-30 最后为 ChatGPT adoption，07-07 首批是 MUFG 与 Australian Payments Plus；无目标条目。[API changelog](https://developers.openai.com/api/docs/changelog)读 06-24/07-06，[Codex 官方 changelog](https://developers.openai.com/codex/changelog)切目标日，[npm 原发布时戳](https://registry.npmjs.org/@openai%2Fcodex)只筛目标日及两侧；`0.143.0-alpha.36` 切片在 07-05 UTC，与其平台构建均不落窗。旧静态 Research 文件不是 RSS 的替代。 |
| Anthropic | [旧 Research](SUP_ANTHROPIC_20261106.raw)与[旧 News](SUP_ANTHROPIC_NEWS_20261106.raw)从内嵌条目读 `publishedOn`：Research 的 06-26 Economic Index 和 07-09 机构消息，News 的 06-30 与 07-08 窗外边界；无 07-04 Research 主线条目。仅取必要身份日期，不打开窗外双用报道正文。[Platform release notes](https://platform.claude.com/docs/en/release-notes/overview)夹 07-02/07-08；[Claude Code v2.1.200](https://github.com/anthropics/claude-code/releases/tag/v2.1.200)与 [v2.1.201](https://github.com/anthropics/claude-code/releases/tag/v2.1.201)见下。v2.1.202 为 07-06 UTC / 07-07 BJT，不扩审。社区反馈不证明新机制、漏洞或修复实际生效。 |
| Google AI | [DeepMind Research](https://deepmind.google/research/)、[News](https://deepmind.google/blog/)站点补检限定早七月模型/系统主题；旧 News 原件只涵盖较近时期，不能单独授零。[Google Research 07 月博客](https://research.google/blog/2026/07/)正文日期列表向前到 07-07 traffic congestion，官方范围内不纳领域应用；[Gemini API](https://ai.google.dev/gemini-api/docs/changelog)早七月夹界 06-30 与 07-06（后者并非本日）。[Gemini CLI nightly](https://github.com/google-gemini/gemini-cli/releases/tag/v0.51.0-nightly.20260704.gf7af4e518) npm `2026-07-04T01:31:28.577Z` 确为本窗 [发行工件](https://registry.npmjs.org/@google%2Fgemini-cli)；[对比上一枚](https://github.com/google-gemini/gemini-cli/compare/v0.51.0-nightly.20260703.gf7af4e518...v0.51.0-nightly.20260704.gf7af4e518) raw source suffix 相同，只新增一次机器人 release chore，公开说明未列新机制；无需全仓/全夜间构建审阅。 |
| Meta / FAIR | [官方博客第 12 页](https://ai.meta.com/blog/?page=12)目标段在 06-29 与 07-07，另有 [Muse Spark 1.1](https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/) 07-09；[Muse Image](https://about.fb.com/news/2026/07/introducing-muse-image-meta-ai/)原公告注明 07-07 PT，不靠页面后续更新日归属。Research/FAIR 主题查 `ai.meta.com/results`、官方 publications 与最近发布页，停止于早七月段，无可核本日材料。 |
| Qwen | [旧 Qwen 博客](SUP_QWEN_20261106.raw)首页旧文章及迁移入口，不凭动态 `qwen.ai/blog` 无可读列表宣称完整 zero；[百炼官方上架记录](https://help.aliyun.com/zh/model-studio/newly-released-models)目标段 07-02→07-03→07-07（境外记录），07-03 的 qwen3.6-flash-us 是已有家族区域上线，不新增模型机制。以独立官方 Qwen Code 稳定版本和 nightly 精确日期补齐发现，见下。 |
| DeepSeek | [官方 Research & News](https://www.deepseek.com/en/news/)列 V4 正文 06-24，[API 更新](https://api-docs.deepseek.com/updates/)检查相邻 04-24 与 07-31；旧 [API 原件](SUP_DEEPSEEK_NEWS_20261106.raw)也见后者。目标期的 `deepseek.com / deepseek-ai` 模型系统发布词检索未见具名例外；不把提醒中的后续接口下线日归作本日事件。 |
| Kimi | [原 Platform blog](SUP_MOONSHOT_20261106.raw)本地列表末次更新到 2025-11，不覆盖 2026，故用 [Kimi Code 官方时间线](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)看 07-02 v0.22.0→07-06 v0.23.0，K2.7 Code 06-12；按发布词补检 MoonshotAI 官方仓和项目页。检索出的 `kimi-cli-x` 不是此官方发行链，不以 fork 上传冒称 Moonshot 研究事件。 |
| 混元 | 只看合法取得的[研究页原件](SUP_HUNYUAN_20261106.raw) DOM：页面标题“腾讯混元”，0 个 `a[href]` 且无可见日期目录/论文条目；已有静态 bundle 不是发布目录，不解析其入口、调用或改道，也没有发出该机构的外部检索。R3 限制仍在，不认证此行覆盖，也不认定站点或材料违规。缺口仅为精确原研究日目录/合法独立转交原件，见[报告 §5](../../05/README.md#5-缺口与下一步)。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research)与[旧页面](SUP_ZAI_20261106.raw)按 GLM/对话长程/多模态/系统主题查目标日，[官方 model notes](https://docs.z.ai/release-notes/new-released)夹 GLM-5.2（06-16）与 GLM-5.3（08-18），相邻百炼 07-07 区域部署在窗外。没有把当前研究页中的营销卡、后续兼容事实或无时间条目重记为 07-04。 |
| ByteDance Seed | [旧 Publications](SUP_SEED_20261106.raw)可见排序切片为 06-30 Seed2.0 Model Card → 07-01 MSQA → 07-06 EdgeBench；[官方 Research](https://seed.bytedance.com/en/research/)可见 07-07 对应博客。EdgeBench 已有 [07-07](../../07/README.md#5-缺口与下一步)与 [07-08](../../08/README.md#5-缺口与下一步)原项目/目录日期冲突，只作本日日期边界，不判新日期、不读窗外候选。 |
| ERNIE | [官网 Research](https://ernie.baidu.com/research/)与[保存入口](SUP_ERNIE_20261106.raw)核 5.1 的 05-09 与本期后的 Flash 更新；并查 [PaddlePaddle/ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases) 和 [FastDeploy Releases](https://github.com/PaddlePaddle/FastDeploy/releases)针对 07-04 的训练/部署版本线索。未见明确日期命中，未逐条看 FastDeploy 历史补丁。 |
| MiMo | [官网 Paper/Blog](https://mimo.xiaomi.com/)及[保存入口](SUP_MIMO_20261106.raw)查 paper 区段，近窗的 MOPD 明标 06-29；[XiaomiMiMo 主组织](https://github.com/XiaomiMiMo)与 [MiMo-Code Release](https://github.com/XiaomiMiMo/MiMo-Code/releases)定点补检早七月。仅命中的用户讨论不是正式技术发布，不用评论日归档。 |
| MiniMax | [Research](https://www.minimax.io/blog)与[旧首页](SUP_MINIMAX_20261106.raw)的明确日期夹 06-09 MaxProof→07-31 H3；[Agent Tech Blog](https://code.minimax.io/docs/techblog)可读列表是较晚日期，窗口未命中；对 [MiniMax-AI](https://github.com/MiniMax-AI)主题/具名版本作补检，不拿较晚技术页起点证明历史团队不存在。 |

另：熟悉的第三方索引一度将 PrismML Bonsai 27B 标 07-04；[作者的发布稿](https://prismml.com/news/prismml-releases-bonsai-27b)明确 07-14，作者 Hugging Face 工件亦在中旬，不移入本日或扩扫表外源。

## 本窗两个家族：精确版本及发布字段

GitHub 原始 HTML 提取 `relative-time[datetime]`，同名 npm 包从官方注册表根对象的 `time[版本]` 读取字段。两者不是同一事件，下面各记原值，不从标签命名推测上线日期。核对 07-04 相邻 Daily 仅用于 v2.1.200 去重，现有候选/证据正文未收该确切机制。原小时窗旧表无候选，不把本次两项搬回历史记录。

| 家族 / 版本 | GitHub release 字段 UTC | npm 工件字段 UTC | 日期归属 |
| --- | --- | --- | --- |
| [Qwen Code v0.19.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.19.6)；[npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code) | `2026-07-03T16:36:59Z` | `2026-07-03T16:36:49.305Z` | 两者均 07-04 BJT；不把 GitHub 显示的 07-03 字面日期误当北京时间。 |
| [Qwen Code v0.19.6-nightly.20260704.5dc2e1501](https://github.com/QwenLM/qwen-code/releases/tag/v0.19.6-nightly.20260704.5dc2e1501) | `2026-07-04T00:48:07Z` | `2026-07-04T00:47:54.734Z` | 07-04 BJT，同一材料家族，不重计。下一枚 nightly npm `2026-07-05T00:48:22.355Z` 在窗外。 |
| [Claude Code v2.1.200](https://github.com/anthropics/claude-code/releases/tag/v2.1.200)；[npm](https://registry.npmjs.org/@anthropic-ai%2Fclaude-code) | `2026-07-03T16:52:33Z` | `2026-07-03T04:33:49.616Z` | 仅 GitHub 官方发布说明落 07-04，软件包本体落 07-03；公告章节不声称新版行为第一天可用。 |
| [Claude Code v2.1.201](https://github.com/anthropics/claude-code/releases/tag/v2.1.201) | `2026-07-03T23:50:35Z` | `2026-07-03T20:52:33.551Z` | 两者均 07-04 BJT，同一材料家族但另有精确版本边界。 |

- **Qwen（2+2+2=6）**：现有阻塞模型等待无反应工具 → 允许启用每次调用的独立截止、发出派生取消且调度器结算 typed result → 把单次等待预算、父取消和外部 effect 对账分开。实际读 [v0.19.6 调度器 3410–3522](https://github.com/QwenLM/qwen-code/blob/v0.19.6/packages/core/src/core/coreToolScheduler.ts#L3410-L3522)及[配套测试 841–900](https://github.com/QwenLM/qwen-code/blob/v0.19.6/packages/core/src/core/coreToolScheduler.test.ts#L841-L900)（未运行），源码确有 parent abort 转发与 listener/定时器清理；竞争中定时先结算时较晚 promise 不覆盖这次结果。测试仅针对合作取消的模拟工具；[提交说明 #6136](https://github.com/QwenLM/qwen-code/pull/6136)明确未验证容器/MCP 执行超时，不授真实退出、无残留写入或安全重放。nightly [#6270 说明](https://github.com/QwenLM/qwen-code/pull/6270)把已在健康探针中存在的指标加至 status；它不改变任务结束或效应权威。其它小改不作跨系统证据。通用约束已经由 `AGENT-TOOL-CALLING` Ch78 的 ambiguous outcome/typed retry 和 Ch81 per-call scope 控制承载，无拟写入。
- **Claude（2+2+2=6）**：用户可能未回应或已取消 → 发行说明把默认等待与超时继续解耦，并修正取消后被故障复起重跑 → 实现评审必须分开 clarification、授权与恢复资格。将 Manual 新标签限定为兼容别名，不当成更强安全；2.1.201 的 Sonnet 5 角色变化不披露替代承担方，只记录模型/harness 版本约束。对照只有厂商的版本前后行为描述，无可比 benchmark；没有源码或自己的复现实验。通用约束已由 `AGENT-WORKFLOW` Ch81 的 Human-in-the-Loop 与 Resume 承载，角色切分只在日报保留，没产生 Books 改动。

除混元 R3 外，作者侧处理已收束。Source/日期、准入、证据、实际 Books 处置及六节仍由非作者作最终核验。未触碰 Books、State、旧原件或索引。
