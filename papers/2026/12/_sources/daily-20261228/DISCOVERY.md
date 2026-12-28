# 2026-12-28 Daily 的检索与初筛依据

本页补充[当日报告](../../28/README.md)的检索过程。窗口为北京时间 2026-12-27。12-28 09:06:55–09:07:02 +08:00 按每日清单依次发起首访，至 09:17 补读动态目录、具名发布、日期原件和相邻版本。每个带时区的字段按原精度折算为北京日期，网页只给日期时保留原日期。来源页的更新、推送、收录或构建时间只用来找原件。

## 从日期目录定位公开事件

- [OpenAI 新闻 RSS](https://openai.com/news/rss.xml)构建时间 12-28 00:09:52 GMT。读单份 1,492 个日期，最近为北京 12-23，与研究索引首卡一致。[Anthropic 站点图](https://www.anthropic.com/sitemap.xml)单份 651 个位置，最晚修改 12-26T15:42:32.466Z，仍在窗前。Research 页眉变化不据以改动卡片日期。
- [DeepMind Blog](https://deepmind.google/blog/)到 11 月，按[官方订阅](https://deepmind.google/blog/rss.xml)前 100 项和[站点图](https://deepmind.google/sitemap.xml)拆解月份。置顶 [Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) 发布 12-18，编辑说明 12-23。两组 Google Blog 外链源 [DeepMind](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/rss/) 和 [Gemini](https://blog.google/innovation-and-ai/models-and-research/gemini-models/rss/) 各 20 项，最晚北京 12-23。[Google Research 站点图](https://research.google/sitemap_main.xml)缺少可用的逐篇首发日。出版物目录试 `year=2026` 配 `q=language model`、`query=transformer` 仍返回未过滤总集。以 [Depth-CoT](https://research.google/pubs/depth-cot-tradeoffs-in-transformers-a-look-at-path-following/) 和 [Code Churn](https://research.google/pubs/code-churn-and-coding-agents-how-much-why-and-by-whom/) 核日期能力，均只见发表年份或待刊状态。后者按题名、作者与会议信息回查仍无本窗首公开依据。只作日期缺口样本。
- [Meta Blog](https://ai.meta.com/blog/) 导向出版物结果。前两页各有 12 张连续日期卡和混排旧卡，首项[原文](https://ai.meta.com/research/publications/curse-of-corpus-do-models-reason-beyond-counting-and-composition/)与列表均为 12-18。[综合结果](https://ai.meta.com/results/)首批同一上沿。旧出版路径及站点图不可用，已由上述目录恢复。
- 定向网页补检用 `site:` 限 openai.com（排除社区）、anthropic.com、deepmind.google、research.google/pubs/ 和 ai.meta.com，`after:2026-12-25 before:2026-12-29` 加 `model OR LLM OR transformer OR training OR agent OR multimodal OR inference`，分别带或不带日期短语 `"December 27, 2026"`。只取返回集核原件，不用空结果、搜索排序或动态页眉断定覆盖。机构名与模型名的日期补查只回到具名事件。
- 通义旧博客提示迁站，浏览器核[研究索引](https://qwen.ai/research)「全部」首批 5 项 12-10 至 09-18，再按两种语言的完整响应各自排序。混元首查静态外壳后浏览器核[研究页](https://hunyuan.tencent.com/research?page=1)「全部」17 条，首尾 12-17 Hy Image3.5 至 02-03。另核 [T1 主干](https://github.com/Tencent/llm.hunyuan.T1/commits/main/)最新 c565245 为 2025-04-03。WorldClaw 的 [#8](https://github.com/Tencent-Hunyuan/Hunyuan3D-WorldClaw/pull/8) 是主页导航，[#11](https://github.com/Tencent-Hunyuan/Hunyuan3D-WorldClaw/pull/11) 是次日排版说明。正文以 #9 的唯一提交及公开 PR 定日。

## 发行版本、代码与负面结果

对通义、DeepSeek、Moonshot、混元核组织最近更新的前 10 个仓库，回到跨窗活动的发布页和具名提交。Qwen Code 发版页按全部前 10 个时间字段筛，稳定版置顶导致显示顺序与时间顺序不同。Kimi Code 第一页已到 12-23，另取第二页核边界。前缀相同的多个客户端、摘要和主干回合按原件归并。DeepSeek 的 [Node 组件](https://github.com/deepseek-ai/dsh-node-addon-require-builtin/releases)无发行，[主干](https://github.com/deepseek-ai/dsh-node-addon-require-builtin/commits/HEAD/)最近为 11-19。API [图片检索](https://api-docs.deepseek.com/updates/)在 12-25，不移入本窗。

智谱、Seed、小米、MiniMax 按 [组织仓库](https://api.github.com/orgs/XiaomiMiMo/repos?sort=pushed&per_page=15) 和 [公开活动](https://api.github.com/orgs/XiaomiMiMo/events?per_page=100) 依次替换成 `zai-org`、`ByteDance-Seed`、`XiaomiMiMo`、`MiniMax-AI`。仓库按推送排序首 15 项跨过窗口，活动每页 100 项，前三组分别到 12-26 14:26:54Z、12-25、12-23，MiniMax 至第 3 页。对 [MiniApps 主分支](https://api.github.com/repos/MiniMax-AI/MiniMax-Code-MiniApps/commits?since=2026-12-26T16:00:00Z&until=2026-12-27T15:59:59Z&per_page=100) 复查，最新活动 12-27T17:22:06Z 已到北京次日。活动流只作补漏，不扫描全量议题。小米 Paper 读完 8 项，含 More 的 Blog 组件列 15 项，核[工具重复](https://mimo.xiaomi.com/zh/blog/mimo-v2-6-tool-call-repetition)、[V2.6](https://mimo.xiaomi.com/mimo-v2-6/article)、[长程 Agent](https://mimo.xiaomi.com/zh/blog/mimo-code-long-horizon)原文分别为 09-27、09-22、06-10。

以下八条是单独留下判断的排除线索，不是八篇当日论文。与候选同族的重复说明和反例随正文审阅。

| 线索 | 范围或增量判断 |
| --- | --- |
| [GLM-OCR #281](https://github.com/zai-org/GLM-OCR/issues/281) | 空重排批次的死信事务未提交，局限在应用队列，未涉及模型资源回收或推理执行变化。 |
| [GLM-OCR #283](https://github.com/zai-org/GLM-OCR/issues/283) | 取消后已有处理者覆盖状态，描述应用层写竞争，未提出模型调度或多 Agent 交接的新条件。 |
| [反馈 #1870](https://github.com/zai-org/feedback/issues/1870) | 单次长会话中工具均返回成功却反复空转，缺少区分模型决策与客户端重复调度的对照。 |
| [反馈 #1873](https://github.com/zai-org/feedback/issues/1873) | OCR 后同会话报 1301，缺少移除该片段的对照或新的策略说明，不能将时间先后归为触发条件。 |
| [GLM-V #299](https://github.com/zai-org/GLM-V/pull/299#issuecomment-8119345261) | 窗内答复重述 12-24 已有数字分隔符格式测试 779f319，无新判分依据。 |
| [Seed-Coder 91f522b7](https://github.com/ByteDance-Seed/Seed-Coder/commit/91f522b7c2c647b43301ebac83b3355cbb1e9827) | 恢复 README 主页链接。旧 BigCodeBench 更正未变。 |
| [Seed-Coder 06aa2264](https://github.com/ByteDance-Seed/Seed-Coder/commit/06aa22645f0d39895b0f28c14b1acce27c15e72c) | 文档首页重定向，未修改评测或训练。 |
| [VeOmni #1713](https://github.com/ByteDance-Seed/VeOmni/pull/1713#issuecomment-8108030594) | 原大张量地址偏移修正提案在 12-26T15:42:51Z 已公开。本窗 802b8882 补回归测试，未见新的错址条件、GPU 实测或主干采纳，不能用格式检查确认修复。 |

## arXiv 的日期筛选

[公告日程](https://info.arxiv.org/help/availability.html)覆盖首发、跨列、替换及撤回。北京周日对应美东周六后段至周日上午，美东周日 20 时的常规批次要到北京周一。另核[状态页](https://status.arxiv.org/)和[官方博客](https://blog.arxiv.org/)，并逐类读实际日头。以下链接为 `new`，将末段替换为 `recent` 即可核对最近公告日列。12-28 09:08–09:09 的 12 份 recent 都列 12-25、24、23、22、21，09:14–09:17 的 12 份 new 都标 Friday, 25 December 2026。LG 在一次连接失败后成功重取。

| 入口 | 本窗公告内预设主题和同义词 |
| --- | --- |
| [CL](https://arxiv.org/list/cs.CL/new)、[LG](https://arxiv.org/list/cs.LG/new)、[AI](https://arxiv.org/list/cs.AI/new) | LLM、foundation model、Transformer、MoE、长上下文、优化、后训练、reasoning、tool use 与规划 |
| [DC](https://arxiv.org/list/cs.DC/new)、[AR](https://arxiv.org/list/cs.AR/new)、[PL](https://arxiv.org/list/cs.PL/new)、[OS](https://arxiv.org/list/cs.OS/new)、[PF](https://arxiv.org/list/cs.PF/new) | 训练与服务的 GPU、collective、并行、accelerator、kernel、编译、KV、运行时、调度和测量 |
| [CV](https://arxiv.org/list/cs.CV/new)、[RO](https://arxiv.org/list/cs.RO/new)、[IR](https://arxiv.org/list/cs.IR/new)、[MA](https://arxiv.org/list/cs.MA/new) | 多模态、生成、world model、VLA、RAG、检索记忆与 Agent 协作 |

所有分类都在日期层停止，没有可做标题补检的本窗批次。接口初访及 `cat:cs.CL AND (all:LLM OR all:transformer) AND submittedDate:[202612261600 TO 202612271559]`（start 0，max_results 100）超时。提交日查询只用于补线索，不裁定公告日。定点核验混元指向的旧论文，未将 12-25 列表、周末提交稿或其他网站发布算作本窗 arXiv 公告。
