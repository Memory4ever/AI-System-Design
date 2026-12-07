# 2026-12-07 Daily · 2026-12-06 北京自然日

## 首批筛选校准

| 具名事件 | 日期及候选取舍 |
| --- | --- |
| [Qwen Code v0.29.5](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.5) | 正式 CLI `12-06T15:11:43Z`；nightly `07:27:45Z`、SDK `15:36:43Z`、Desktop `15:40:03Z`同日，旁证同一代码交付，不分别评分。相对前版的明确变化含当前会话 REPL 状态、扩展信任需外部策略批准，以及原调度确认丢失时由权威事件与租约重建接收；不为前两者泛称新的权限原理，也不假定全部模式都隔离。重点核最后一项是否属发布纠错、在既有 Workflow/Platform 思路上的新约束。 |
| [Kimi Code Desktop 1.7.0 canary](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.7.0-canary.20261206032536-c2dcfe7) | `12-06T03:42:27Z`，作者工件指向 `c2dcfe7`，不默认 CDN/稳定发行。固定比较仅验证[#5970](https://github.com/MoonshotAI/kimi-code/pull/5970)在工件中的用户可观察错误语义：执行前参数校验失败交回原轮供修正，不再默认做隐藏 provider 重试/终止原轮。与前日 MCP 连接和清理身份不同；其余普通提交无差额不读。 |
| [MiniMax Code 0.8.4](https://unpkg.com/@minimax-ai/code@0.8.4/CHANGELOG.md) | npm 产物 `12-06T04:09:46.166Z`。多阶段 adviser 的稳定规则与动态阶段注记分开；只读固定版本解释缓存前缀选择，不取菜单、假提示修复作贡献，不把“可复用”改写为实际命中或质量不变。 |
| [OpenAI／Anthropic 联合声明](https://openai.com/news/rss.xml) | 原始 RSS 首发 `12-05 09:00 UTC`；镜像页的修改字段/转帖可能跨日，不重计。内容只留治理处置，不使用操作性资料。 |
| [DeepSeek Harness alpha.4](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.2.3-alpha.4) | GitHub `12-05T14:16:33Z`、npm `12-05T14:21:08.798Z` 均属北京 12-05；正向技术线索必须回真实日，不算本窗候选。 |
| DeepSeek AI Systemic Risk Management Policy Summary | 独立复核读取 [12-03 原站归档](https://web.archive.org/web/20261203123008/https://www.deepseek.com/en/transparency/)及[同哈希 PDF 归档](https://web.archive.org/web/20261203151014id_/https://fe-static.deepseek.com/chat/transparency/b1175a43248a48eecf814aea5f31a97ee12a229b3f11fc782d68e3d89424752e.pdf)，PDF Memento 时间为 `12-03T15:10:14Z`。足证不晚于北京 12-03、非本窗首公开，不证明精确首次公开日；随后归档首页少了入口或当前访问受限也不证明政策已撤回。 |
| 聚合站的 Qwen4-Max／M4 首发说法 | Qwen4-Max 和 M4 均已有早于本窗的作者发布；后到分发或新闻、另家工具支持同模型不能赋予新首发。 |
| [LiteLLM CVE 登记](https://www.cve.org/CVERecord?id=CVE-2026-145672) | CNA `12-06T00:16:24.452Z`；其引用的[维护方原通告元数据](https://api.github.com/repos/BerriAI/litellm/security-advisories/GHSA-w4c7-34wj-hqm8)为 `10-27T20:33:15Z`（北京时间 10-28），本次编号和数据库同步不是新的修复或首次披露；只记录时间和去重，不收操作性细节。 |

## arXiv 公告

[官方常规公告时间](https://info.arxiv.org/help/availability.html#announcement-schedule)为美东周日～周四晚 20:00。本窗完整一天对应 EST 12-05 11:00～12-06 11:00；上一个常规公开为北京 12-04 09:00，下一场是北京 12-07 09:00，属于未来报告窗口。在 12-07 运行实查 [CS New](https://arxiv.org/list/cs/new) 与 cs.CL、cs.LG、cs.DC、cs.AI、cs.CV、cs.RO、cs.AR、cs.PL、cs.OS、cs.PF、cs.IR、cs.MA 各 `/new` 首批，均 HTTP 200、首批标识 Friday, 4 December 2026；独立核 `/recent?skip=0&show=25` 的日期导航得到同样边界。没有旧批次补抓，不把提交时刻用作公告。对状态和 [2026 官方节假日](https://info.arxiv.org/help/availability.html)未观察到覆盖本窗的例外或补发信号。该零批次不证明其他正式来源无发布。

## 限定的会议触发检查

[NeurIPS 官方日程](https://neurips.cc/Conferences/2026/Dates)的 12-06 是 Expo Day，正式主会 12-08～10；[Sydney 当期检索](https://neurips.cc/virtual/2026/loc/sydney/papers.html)现有题摘目录，不能由页面当前存在判其首次公开日。[Proceedings](https://proceedings.neurips.cc/)最新可见为 2025；2026 卷路径返回 404；[OpenReview 组](https://openreview.net/group?id=NeurIPS.cc%2F2026%2FConference)可辨会期，官方 notes 查询 403。用 WordEval（[2611.10475](https://arxiv.org/abs/2611.10475)）、PivotLoRA（[2611.23428](https://arxiv.org/abs/2611.23428)）作具名边界检查：已有 11 月 arXiv ID，会议展示不能将既有论文挪到本窗。此记录不代替未来已验证发布批次的主题筛选，也不证明当前目录完整。
