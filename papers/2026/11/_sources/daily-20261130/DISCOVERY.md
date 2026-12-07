# 2026-11-30 Daily：来源停点与筛选依据

目标窗为北京时间 2026-11-29 完整自然日，自动化触发于 2026-11-30T09:43:34+08:00。本次只运行每日组和具名补检，未扫描周频组。

| 主题 | 精确 arXiv 公告页 |
| --- | --- |
| 模型训练及评价、分布式、推理和 Agent | [cs.CL](https://arxiv.org/catchup/cs.CL/2026-11-29)、[cs.LG](https://arxiv.org/catchup/cs.LG/2026-11-29)、[cs.DC](https://arxiv.org/catchup/cs.DC/2026-11-29)、[cs.AI](https://arxiv.org/catchup/cs.AI/2026-11-29) |
| 多模态、World Model、VLA | [cs.CV](https://arxiv.org/catchup/cs.CV/2026-11-29)、[cs.RO](https://arxiv.org/catchup/cs.RO/2026-11-29) |
| 大模型加速器、编译、运行时和性能 | [cs.AR](https://arxiv.org/catchup/cs.AR/2026-11-29)、[cs.PL](https://arxiv.org/catchup/cs.PL/2026-11-29)、[cs.OS](https://arxiv.org/catchup/cs.OS/2026-11-29)、[cs.PF](https://arxiv.org/catchup/cs.PF/2026-11-29) |
| RAG、记忆与 Agent 协作 | [cs.IR](https://arxiv.org/catchup/cs.IR/2026-11-29)、[cs.MA](https://arxiv.org/catchup/cs.MA/2026-11-29) |

12 页均 HTTP 200，返回 `Sun, 29 Nov 2026`、`Total of 0 entries` 与 `No updates`，无后页；独立复核亦直接取得该正文。[官方节日安排](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/)指定美东 11 月 29 日 20:00 的公告，对应北京时间 11 月 30 日 09:00，已经过本窗结束。只据排期限定窗口，不在本次预录该批，也不从某分类零条目推所有作者渠道都无新稿。

一次公开首批定点补检：`"November 29, 2026" LLM agent model inference research official release DeepSpeed Kimi Qwen November 29 2026`；`2026-11-29 AI systems research official code release model inference GitHub LLM November 29 2026`；Qwen 目录截断后补 `site:qwen.ai/research Qwen 2026 November 29 research Qwen November 2026 publication`。只从首批还原具名原始证据，不翻搜索分页或按转载日期收录。

| 线索 | 措施与证据 |
| --- | --- |
| Qwen 旧稳定版、当窗 nightly 与次日稳定版 | 只对 [v0.29.0 到 c66e3b5a 精确比较](https://github.com/QwenLM/qwen-code/compare/v0.29.0...v0.29.0-nightly.20261128.c66e3b5a)的新合约审阅；昨天的 Broker 恢复和可选事件上报不重复。[v0.29.1 正式 release](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.1) `2026-11-29T17:43:37Z` 已属北京时间 11-30，SDK、Desktop 包装及后续 nightly 也不搬入本窗。 |
| Kimi 新桌面 canary | [精确提交对照](https://github.com/MoonshotAI/kimi-code/compare/a6ac07d...a731006)仅一个合并提交；不重审原日初始工具基线恢复，也不把普通 Lab UI 文案当新机制，留实际 profile、默认状态及工具可用性的差别。 |
| DeepSpeed 0.20.2 | 11-29 北京时间正式发布，前日报的具名接力，不将周频组整个扫一次。不把本次版本发布、较早 PR 和 W48 0.20.1 的 ReFlow 重合。 |
| Pydantic AI、openset-llm | 对精确[发行](https://github.com/pydantic/pydantic-ai/releases/tag/v2.77.0)与 [v0.3.4](https://github.com/opensetlabs/openset-llm/releases/tag/v0.3.4)日期止点分别核仍属北京时间 11-28；未见有具名本窗后继事件，不再读前日报已经采用的机制。 |
| 其余推广线索 | 带运行性能标题的外部转述不能证明本窗新制品，也不能用其口径代替官方同配对照。只通过确定的官方索引复核具名事件，不使用第三方星标、趋势或报道日期。 |

GitHub 部分 REST 请求受限；精确 release HTML、可解析 Atom（`updated` 不当 `published_at`）、精确 commit/patch 足以恢复上面三个发行的身份及实质差额。Qwen 官方研究的双语 API 在本次下载截断，首页已返回的最新卡仅作有日期切片，不把以前抓到的完整列表或官网索引局部等同于当前全覆盖。腾讯混元及用户指定的 Google/OpenReview 材料未访问，未使用替代。见[当日日报](../../30/README.md)。
