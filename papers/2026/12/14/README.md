# Daily Research — 2026-12-14

**规范：** V3
**窗口：** 2026-12-13 ～ 2026-12-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-14T09:13:00+08:00

## 1. 结论

本窗有 1 个已核材料家族（Codex 的 1 个稳定版与 2 个预览版），按接口正确性定点深入。三项版本证据共同说明：辅助预测可以读上下文但不继承原轮访问选择；重新连上客户端应恢复显示状态，而不是重跑工具；真正的恢复与分支却要核对服务器确认的当前授权，不能静默拿启动默认值替换。现有 Ch84 已承载三条原则，本次无书稿改动。其他日频来源切片见下；未在本窗发现 arXiv 常规公告。

## 2. 来源覆盖

北京时间 12-13 对应 UTC `[2026-12-12T16:00:00Z, 2026-12-13T16:00:00Z)`。只处理日频及确有触发的按需入口，不扫周频组。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 索引](https://openai.com/research/index/) 12-11 Astra/系统卡→12-10；[官方 RSS](https://openai.com/news/rss.xml) 12-11T19:00Z→00:00Z；[API changelog](https://developers.openai.com/api/docs/changelog)上沿 12-11。[Codex 首 15 个发行](https://api.github.com/repos/openai/codex/releases?per_page=15)越过 .177.3 `12-11T23:26:08Z`，核窗内三个 tag。 | 已检查 | 只采用发行确版，不把预览版特性写入稳定版。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 12-10→12-09、[News](https://www.anthropic.com/news) 12-10→12-05；[Apps 周度回顾](https://claude.com/changelog/also-shipped-december-7-2026)和 [RSS](https://claude.com/changelog/rss.xml)上沿 12-11T16:26:48Z；[Platform feed](https://platform.claude.com/docs/en/release-notes/feed.xml) 12-11→12-10；[Claude Code 发行](https://api.github.com/repos/anthropics/claude-code/releases?per_page=15)到 v2.1.346 `12-11T19:54:56Z`。 | 已检查 | 周度回顾明确是 12-07～11，未发现新技术事件；不重列 .345 或 .346。 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml) 12-11T14:59Z→12-10；[Google Blog RSS](https://blog.google/rss/) 12-11 17Z→03Z；[Research Blog](https://research.google/blog/2026/) 12-11→12-08；[AI Studio 更新](https://aistudio.google.com/docs/changelog) 12-11→12-10。 | 受阻 | [Google Publications](https://research.google/pubs/)首 15 项可按年/标题排序，DeepMind 论文精选非日序；公告已查，日级论文未完整可枚举。 |
| SRC-META-AI | [Research](https://research.meta.ai/) 9 个精选发布卡 PSIVal 12-11→Ember 12-08/11-09；[FAIR](https://ai.meta.com/research/)及论文目录、当前结果页均定点检查。 | 受阻 | 论文入口未取得可用编年，结果页显示旧精选，不能从其中推回当天完整研究目录。 |
| SRC-QWEN | [Research](https://qwen.ai/research)与[目录 API](https://qwen.ai/api/v2/article/retrieval?key=research.research-list)未返回研究实体；[模型 changelog](https://docs.qwencloud.com/changelog/models) 12-09→12-08。[Qwen Code 前 20 个发行](https://api.github.com/repos/QwenLM/qwen-code/releases?per_page=20)跨窗：0.29.10 家族窗前；0.30.0、其 SDK 与 Desktop 12-13T18:52Z～20:01Z 均窗后。 | 受阻 | Code 工件已核，模型目录空响应不等于无发布。 |
| SRC-DEEPSEEK | [News](https://deepseek.com/en/news/)的新闻至 09-10→04-24、研究至 06-24；[API 更新](https://api-docs.deepseek.com/updates/) 11-13→10-17；[Harness 首 15 个发行](https://api.github.com/repos/deepseek-ai/deepseek-harness/releases?per_page=15)至首项 rc.1 `12-12T12:06:13Z`→alpha.1。 | 已检查 | 均在窗前，不使用更新时钟代替发行时钟。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)至 2025-11-07、[研究 Blog](https://www.kimi.com/en/blog/) 10-24→07-16，[Code 更新](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)最新 12-10；[发行前 30 项](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=30) 12-13 同 SHA canary→12-12→12-11。 | 已检查 | 1 项重新打包事件，非机制更新；同提交不等字节相同，也不等 CDN 生效。 |
| SRC-TENCENT-HUNYUAN | 按[既有暂停](../_sources/daily-20261204/DISCOVERY.md)不访问官方或替代入口。 | 受阻 | 用户解除暂停后才定点核本窗官方「全部」和具名原文；不作零命中。 |
| SRC-ZAI | [官方研究](https://www.zhipuai.cn/zh/research)全部／时间倒序 11-22→08-26；[模型发布](https://docs.z.ai/release-notes/new-released) 08-26→08-18、[ZCode 产品](https://zcode.z.ai/en/changelog) v4.2.0 12-08；仓库 release 至 v4.0.0 11-23。 | 已检查 | 所见均窗前；不以开源仓库替代产品时钟。 |
| SRC-BYTEDANCE-SEED | [中文论文目录](https://seed.bytedance.com/zh/public_papers)日期倒序第 1/15 页（1–20/299）11-14→09-28，与[英文论文目录](https://seed.bytedance.com/en/public_papers)和[官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2026&page_token=0&count=20&order_desc=true)首段相符；英中博客各到 11-30 后跨窗；VeOmni v0.1.15 12-09。 | 已检查 | 中文 API 无数组，官方中文 HTML 有可枚举日期，覆盖按 HTML 而非空 API。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与[全部研究](https://ernie.baidu.com/zh/research/) 11-11 Flash Preview→11-09 Evolve→11-05；[发行](https://github.com/PaddlePaddle/ERNIE/releases)至 2025-06-30 ERNIE 4.5。 | 已检查 | 可枚举条目均窗前。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)具名论文卡 8 项 06-29→03-13；核[重复工具](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition) 09-27 与[长任务工程](https://mimo.xiaomi.com/blog/mimo-code-long-horizon) 06-10；[MiMo-Code 发行](https://github.com/XiaomiMiMo/MiMo-Code/releases) v0.1.18 11-27→v0.1.17 11-13，官方标签及同包无窗内版本。 | 受阻 | 可见版本和具名页已查，博客非可靠编年，官方日级条目仍不可枚举。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)／[中文](https://www.minimax.cn/blog) MFlashKV 12-07→12-05／04；[Agent 技术博客](https://code.minimax.io/docs/techblog) 11-05→10-29；[产品 changelog](https://code.minimax.io/docs/changelog) Desktop 12-11、CLI 12-10；[仓库 release](https://github.com/MiniMax-AI/minimax-code/releases)与 OpenAgentCore 至窗前。 | 已检查 | 置顶不等最新，产品发版与下游 GitHub 列表分开。 |
| SRC-ARXIV | [公告规则](https://info.arxiv.org/help/availability.html#announcement-schedule)和 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 的 `list/<cat>/new` 实际均显示 12-11；[CL recent](https://arxiv.org/list/cs.CL/recent)、[DC recent](https://arxiv.org/list/cs.DC/recent)亦至 12-11。12 个[官方 RSS](https://rss.arxiv.org/rss/cs.CL)均可解析且共 0 个 item；RSS 页头只是刷新日期。 | 已检查 | 纽约周日 20:00 对应北京周一 09:00，非本窗。邻窗样本 `2612.17287`、`2612.15529`、`2604.08595v2` 分别核了 New、Cross、Replacement，不重算或重审整个邻窗；不声称其他会场或作者发布为零。 |
| SRC-OPENREVIEW | [NeurIPS 2026 赛程/Workshop 日期](https://neurips.cc/Conferences/2026/Dates)、[当年 OpenReview 入口](https://openreview.net/group?id=NeurIPS.cc/2026/Conference)、[官方 2026 notes](https://api2.openreview.net/notes?venueid=NeurIPS.cc%2F2026%2FConference&limit=1)和[正式卷](https://proceedings.neurips.cc/)定点查公开批次。 | 受阻 | 组页不出正文、notes 403、正式索引最高仅 2025。会期不是公开，亦不把获奖的已审稿重入池。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Codex CLI 0.177.4 与 0.178.0-alpha.4／.5](https://github.com/openai/codex/releases/tag/rust-v0.177.4) | 2026-12-13 | 区分预测、显示事件恢复和真实线程续跑，各自只继承有资格的状态；2+2+2=6 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 预测重新准入](../../../../books/part-07-agent/84-agent-platform.md#idle-time-只能生成可取消的-speculation)与[恢复](../../../../books/part-07-agent/84-agent-platform.md#resume-是新的状态转换不是简单读回-checkpoint) |

## 4. 证据与知识整合

### [Codex CLI 0.177.4 与 0.178.0-alpha.4／.5](https://github.com/openai/codex/releases/tag/rust-v0.177.4)

[精确发行差额](https://api.github.com/repos/openai/codex/compare/rust-v0.177.3...rust-v0.177.4)显示两个 tag 非直线祖先；新一侧两项提交仅一项是功能回植 [`3700437`](https://github.com/openai/codex/commit/3700437a8c31432d7179ec8f7bc90b57125691fc)，对应原厂 [#67501](https://github.com/openai/codex/pull/67501)。API 将稳定版时间记为 `2026-12-12T21:59:07Z`（北京 12-13）；原厂 changelog 标 12-12，不重复列。与上一份日报的模型目录/模式差异不同，本次的确版代码和作者回归显示：普通源轮仍保留其原访问选择，派生预测不复制那份配置。回归覆盖已完成和仍进行中两种源轮；不把省略继承配置说成禁用所有控制、证实后端部署，或为预测授予任何额外访问。未运行客户端或重现问题。

在 [alpha.4](https://github.com/openai/codex/releases/tag/rust-v0.178.0-alpha.4)（`12-12T17:32:19Z`）的[版本化协议](https://github.com/openai/codex/blob/rust-v0.178.0-alpha.4/codex-rs/app-server/README.md#rejoining-a-running-thread)和 [#67320](https://github.com/openai/codex/pull/67320) 中，重新连接仍在执行的一轮时，服务先尽力补发客户端缺失的未结束项，再发实时后续。补发包含可见的部分回答及有界的近期命令输出，不是重新执行工具，不覆盖跨轮存活的任务或完整 transcript；PR 在更早日期合入，本窗是预览分发，不是首次技术披露。Ch84 的[交互界面投影](../../../../books/part-07-agent/84-agent-platform.md#交互界面投影的是状态不产生完成权)已区分这些状态。

[alpha.5](https://github.com/openai/codex/releases/tag/rust-v0.178.0-alpha.5)（`12-12T20:04:12Z`）与稳定版共享上述预测修复，只算一次；另由 [#67512](https://github.com/openai/codex/pull/67512)、[#67519](https://github.com/openai/codex/pull/67519)等明确区分服务器确认的父会话配置、明确要求的覆盖与本地启动默认值。普通的同任务会话恢复或分支使用适用的已确认设置，无法验证则不接受把它当成功恢复；托管环境或预设有单独的启动配置，不能代入这一普通路径。这里是受限 CLI/TUI 预览协议；不能外推到所有环境或声称已验证运行中的权限即时回收。版本说明有测试证据而无自跑或线上验证，不列无关构建/界面改动。

可丢弃的建议复用上下文，省的是重新准备输入；观看正在进行的任务需要补可见状态，省的是重建显示，不是重做执行；真的接手执行则必须重新核对权限和当前 owner。Ch84 已分开可取消的 speculation、事件投影与真正的恢复状态转换，因此仅保留确版案例，不改书稿。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、不进入 Books、不支撑无遗漏断言）：

- Google Research／DeepMind 与 Meta FAIR 的官方论文入口缺可枚举的 12-13 编年，Qwen Research 现有目录空响应，小米 MiMo 的研究博客无可核日序。重开条件：取得当日官方目录实体、历史快照或具名作者确版；只定点恢复相应入口，各自已核公开新闻、发行与上表范围不重跑。
- NeurIPS 2026 的 Workshop 日期不证明当日发布正文；当前无法核官方卷或 OpenReview 出版批次。取得带日期的当年正式目录、具名作者原件或确切的 OpenReview 正文后，只补对应事件，不重读整个会议。
- 混元因既有暂停未访问。仅待用户解除后补当天官方「全部」与具名材料，不绕行替代入口。

已关闭的非候选：[Kimi 12-13 Desktop canary](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.7.1-canary.20261213032516-2c23a7c) 和前一天已审版本均指向 `2c23a7cce15492b98874c4aa4d1d850dec0cfee1`，资产摘要变化没有提供新机制证据；Claude Apps 周度回顾也不重列原发行。Qwen Code 0.30.0 家族保留真实北京 12-14 归属，作为下一窗线索，不重开本日。未用这些排除项补数量。

## 6. 复核

复核者：`/root/d1214_review`（非作者独立复核）；`/root/d1214_west` 与 `/root/d1214_east` 提供日频机构原件分片。

结论：通过

独立复核了全部入选的 1 个家族及 3 次发行、精确时间、稳定／预览边界、权限与恢复两个高信号差异，以及 Ch84 的实际论证。重查 12 个 arXiv 分类榜及 RSS，按 New/Cross/Replacement 各抽查一条相邻材料；定点复核 Kimi 同提交重包、Qwen 跨日版本、Seed 可用的中文官方目录及会议的正文缺口，未独立重抓全量机构历史或运行客户端。V3 结构、42 项报告窗口测试及本次变更的空白检查均通过；结构检查不代替本节语义复核。
