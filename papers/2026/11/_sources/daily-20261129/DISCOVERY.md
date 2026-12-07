# 2026-11-29 Daily：来源停点与排除样本

目标窗：北京时间 2026-11-28 自然日。检查时间：2026-11-29T12:24:49+08:00。只跑每日组及具名触发；发布日期不以发布时间、归档日期或媒体报道替代。

| 主题 | 精确 arXiv 公开列表 |
| --- | --- |
| 模型、训练、分布式、Agent、评估 | [cs.CL](https://arxiv.org/catchup/cs.CL/2026-11-28)、[cs.LG](https://arxiv.org/catchup/cs.LG/2026-11-28)、[cs.DC](https://arxiv.org/catchup/cs.DC/2026-11-28)、[cs.AI](https://arxiv.org/catchup/cs.AI/2026-11-28) |
| 多模态、World Model、VLA | [cs.CV](https://arxiv.org/catchup/cs.CV/2026-11-28)、[cs.RO](https://arxiv.org/catchup/cs.RO/2026-11-28) |
| 架构、编译、系统、性能 | [cs.AR](https://arxiv.org/catchup/cs.AR/2026-11-28)、[cs.PL](https://arxiv.org/catchup/cs.PL/2026-11-28)、[cs.OS](https://arxiv.org/catchup/cs.OS/2026-11-28)、[cs.PF](https://arxiv.org/catchup/cs.PF/2026-11-28) |
| RAG、记忆与协作 | [cs.IR](https://arxiv.org/catchup/cs.IR/2026-11-28)、[cs.MA](https://arxiv.org/catchup/cs.MA/2026-11-28) |

十二页同日响应均为 HTTP 200，返回 `Sat, 28 Nov 2026`、`Total of 0 entries` 及 `No updates`，无后页；独立复核也逐页取得相同正文。与 [arXiv 周五及周六美东不公告](https://info.arxiv.org/help/availability.html)一致，且[官方节日状态](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/)安排有关稿件在下一个美东周日公告。这里只证明该日该组官方公告；不用邻日凑候选，不预归档未公告稿件。

公开线索检索使用 `"November 28, 2026" LLM AI inference agent release research GitHub model November 28 2026`、`2026-11-28 AI system LLM runtime official release Qwen Code Kimi Code Pydantic openset-llm November 28 2026`；只读首批，回到具名官方材料，亦校验发布时间到了北京时间次日的常见误例。不从搜索结果条数推日级覆盖。

| 线索 | 窗内判断与停止依据 |
| --- | --- |
| Qwen CLI、Desktop、SDK、nightly | [官方 release 页](https://github.com/QwenLM/qwen-code/releases)的 v0.29.0、preview、Desktop、其 SDK 发布包装不并作四项；nightly `2026-11-28T22:46:54Z` 是北京时间 11-29，未计。11-27 稳定版旧 writer 移交与本窗 Broker 恢复分别见各自日报。 |
| Kimi Desktop 发布物 | [同项目精确提交对照](https://github.com/MoonshotAI/kimi-code/compare/5304618...a6ac07d) 16 commits；只选启动工具基线的恢复纠错和直接回归。工作区大小写、TUI、普通测试改动不入选；`a731006` 发布 `11-29T03:34:03Z` 在次日。 |
| DeepSpeed v0.20.2 | [原始 release](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.2) `2026-11-28T22:22:02Z` 属北京时间 11-29；不从媒体周末列表搬入当天。 |
| MiniMax 软件保护评估 | [作者中文说明](https://www.minimaxi.com/blog/minimax-internal-model-reverse-engineering-evaluation) 是目录显示 11-28 的在窗事件。材料是内部系统、有限案例及防护讨论，未给可独立验证的通用模型安全或防护比较；不纳入候选，不复述能用于复现的技术细节。早期 H3 家族简介不与本条合并成研究证据。 |
| 其他搜索线索 | Azure 产品预告没有取代正式可靠的模型或技术证据；Firefox 的既有模型集成并未公开一份本窗新模型或独立系统机制验证，不以分发渠道当首发。补检不遍历平台、产品和周频源。 |

未访问用户停查的腾讯混元源、指定 Google/OpenReview 家族或替代材料。完整判定见[日报](../../29/README.md)。
