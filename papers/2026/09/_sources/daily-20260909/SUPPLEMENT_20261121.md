# 2026-09-09 Daily：09-08 自然日增补

北京时间 2026-09-08，即 UTC `[2026-09-07T16:00:00Z, 2026-09-08T16:00:00Z)`。2026-11-21 晚查；只补此自然日，原报告 11 项和滚动窗有效证据不重审、不重计。两窗重叠处用原证据做定点去重；GitHub 补查只查已纳入关注范围的具名仓库/发行，需查询此前未覆盖的交集时用 UTC `[09-07T16:00:00Z, 09-08T01:00:00Z)`，不把所有组织提交、PR 或 release notes 都变成待审队列。未查周频来源。

## 每日来源：范围与停止点

| 来源 | 本次可复查记录 |
| --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,421 条按 `pubDate` 筛得 6 条，UTC 分别 00:00、09:00、10:00、11:00、11:30、13:00。[Images 2.5](https://openai.com/index/introducing-chatgpt-images-2-5) 已在原报告；[The Work Now Within Reach](https://openai.com/index/the-work-now-within-reach/) 的 Jalapeño 与 serving cost 段引用原具名发布/案例，未新增硬件或 serving 对照。[1Password](https://openai.com/index/1password/) 是用户 cohort 的交付/采用及收益估算，不改变 runtime 设计；[teen-development grants](https://openai.com/index/teen-development-research-grants)、[journalism initiatives](https://openai.com/index/supporting-journalism-from-classrooms-to-newsrooms) 是资助/倡议，[Navier–Stokes](https://openai.com/index/navier-stokes-solution) 是暂缓的 AI for Science。 |
| SRC-ANTHROPIC | [Publications 目录](https://www.anthropic.com/research?course=conversation-design) 的邻项为 09-09 [安全评估](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents)、09-04 FLT、08-28 对齐研究；目录在目标日无独立条目。09-09 报告按其官网日期是窗外安全线索，不在本日报开展。 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml) 100 条中唯一命中 UTC `14:00:15`／北京 `22:00:15` 的 [AlphaGenome Atlas](https://deepmind.google/blog/alphagenome-atlas-a-predictive-map-of-every-possible-dna-letter-change-in-the-human-genome/)，是暂缓的领域科学；[Google Research RSS](https://research.google/blog/rss/) 100 条在自然日无命中。Google Research 目录部分材料仍无日级日期，不将 Feed 覆盖等同完整出版历史。 |
| SRC-META-AI | [官方 Research 已迁入口](https://research.meta.ai/) 的 Latest 从 09-23 推到 09-08 Muse 安全披露、09-02 Spark 1.3；安全披露的作者页和 [Newsroom](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) 交叉支持 09-08。研究索引已恢复这一项；[旧出版列表第 2 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=2&sort_by=most_recent)的可读快照已到 07-17，更靠前的当窗完整出版列表仍不能稳定恢复。 |
| SRC-QWEN | [英文](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)及[中文研究列表](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN)所列目标日前后时间从 09-18 到 09-03，不见当日文章；[npm 版本时间](https://registry.npmjs.org/@qwen-code%2Fqwen-code)与 GitHub release 的日期并非总相同。精确版本与差额见下。 |
| SRC-DEEPSEEK | [官网更新日志](https://api-docs.deepseek.com/zh-cn/updates/)最新页中本窗日期邻项 09-10 Flash、08-21 Flash Vision；到 08-21 已越过 09-08，无本日模型发布信号。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)可见列表停在 2025 年；[研究博客](https://www.kimi.com/blog/)相邻具名正文为 10-24 与 07-16；[Kimi Code npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code)无自然日制品。代码侧已验原四项外，只填 [Kimi Code PR 查询](https://github.com/MoonshotAI/kimi-code/pulls?q=is%3Apr+is%3Amerged+merged%3A2026-09-07T16%3A00%3A00Z..2026-09-08T00%3A59%3A59Z)的凌晨差额：页面 1 项为 #3630，合入时点另核。 |
| SRC-TENCENT-HUNYUAN | 原窗的 Research 列表和 UniRL 证据只作原有快照。补查延续平台既有停止，不复访、不切换入口；没有自然日完整官方目录，不给零命中结论。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)论文目录已看到日期 08-26、08-14；[官方 New Released](https://docs.z.ai/release-notes/new-released)相邻有 10-10 和 08-26/08-18；[Open-AutoGLM](https://github.com/zai-org/Open-AutoGLM/pulls?q=is%3Apr+is%3Amerged+merged%3A2026-09-07T16%3A00%3A00Z..2026-09-08T00%3A59%3A59Z)只补凌晨具名仓范围，无合入线索。 |
| SRC-BYTEDANCE-SEED | [Publications](https://seed.bytedance.com/en/public_papers)从 Newest 首页的 09-19 看到 09-01，已越过目标日；[Research](https://seed.bytedance.com/en/research)只检查当日相关公开卡片；[VeOmni](https://github.com/ByteDance-Seed/VeOmni/pulls?q=is%3Apr+is%3Amerged+merged%3A2026-09-07T16%3A00%3A00Z..2026-09-08T00%3A59%3A59Z)凌晨差额无合入线索，不改原报告三项。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)可见索引邻项 11-05 与 05-09；[ERNIE](https://github.com/PaddlePaddle/ERNIE/pulls?q=is%3Apr+is%3Amerged+merged%3A2026-09-07T16%3A00%3A00Z..2026-09-08T00%3A59%3A59Z)的具名仓凌晨差额查询无合入线索。 |
| SRC-XIAOMI-MIMO | [Paper 与 Blog](https://mimo.xiaomi.com/)可读 Paper 最新 06-29，Blog 仍不全有日级日期；[MiMo CLI registry](https://registry.npmjs.org/@mimo-ai%2Fcli)的相邻制品为 `0.1.14` 09-02、`0.1.15` 09-22，[MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code/pulls?q=is%3Apr+is%3Amerged+merged%3A2026-09-07T16%3A00%3A00Z..2026-09-08T00%3A59%3A59Z)凌晨差额查询无合入线索。不将代码制品、论文列表结论移给缺日期的 Blog。 |
| SRC-MINIMAX | [中文研究目录](https://www.minimax.cn/blog)日期邻项 10-19/08-13，[Code 技术博客](https://code.minimax.io/docs/techblog)最早可见 09-19；[Provider Verifier](https://github.com/MiniMax-AI/MiniMax-Provider-Verifier/pulls?q=is%3Apr+is%3Amerged+merged%3A2026-09-07T16%3A00%3A00Z..2026-09-08T00%3A59%3A59Z)凌晨差额查询无合入线索，原 #60 不重计。 |
| SRC-ARXIV | [自然日 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-08)逐换 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA，返回标题为 Tue 08 Sep、无条目/分组；对照 cs.CL [09-07](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-07) 152 条和 [09-09](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-09) 439 条，均有 New/Cross/Replacement。对照仅校验入口，不将其条目转归 09-08，也不据提交日重建公开批次。 |

## Qwen Code：同日两个发布制品与实际差额

| 事件 | 原始时点 | 归属 |
| --- | --- | --- |
| [#11207 合流](https://github.com/QwenLM/qwen-code/commit/55926e46172d6c1bc007af18a2a5e09a2157ae2c) | PR timeline `2026-09-07T15:52:22Z`（+08 23:52:22） | 窗前代码合流，不作为本窗第二家族或第二机制事件。 |
| [夜版 `v0.23.0-nightly.20260907.f1ed3bc31a`](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.0-nightly.20260907.f1ed3bc31a) | GitHub `released this` datetime `2026-09-07T22:01:05Z`（+08 06:01:05）；npm `22:12:03.658Z`（+08 06:12:03.658）；`gitHead=9f4f0e61c4c650a69315d0994a3a3b74f13dc6ec` | 本窗夜版；npm 为同版第二分发。 |
| [正式版 `v0.23.1`](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.1) | GitHub `released this` datetime `2026-09-08T15:56:16Z`（+08 23:56:16）；npm `16:17:55.104Z`（+08 次日 00:17:55.104）；`gitHead=d9331e6fcf7f8f8225a16a9ec6973f8f38f56747` | 首个本日可取正式发布，不因 npm 跨日改归属；与夜版一个家族。 |

前置 [夜版](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.0-nightly.20260906.92a8a8d179)和 [0.23.1-preview.2](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.1-preview.2)的清单均已列 #10924 和 #11026；preview.2 还已有 #11090（代理消息入站资格不等于工具权限），都不计新增。两个本日版本的 [nightly 源码](https://github.com/QwenLM/qwen-code/blob/v0.23.0-nightly.20260907.f1ed3bc31a/packages/cli/src/serve/conversations/conversation-runtime-manager.ts)和 [stable 源码](https://github.com/QwenLM/qwen-code/blob/v0.23.1/packages/cli/src/serve/conversations/conversation-runtime-manager.ts)都在初始化时调用 `checkLegacyOwner` 而非持有旧全局 owner。[正式 tag 设计的 Cross-daemon ownership](https://github.com/QwenLM/qwen-code/blob/v0.23.1/docs/design/standalone-daemon-sessions.md#cross-daemon-ownership)明确：同共享根的独立会话可并行；同会话的写、恢复和相关更改仍服从 per-session writer lease，Live 保独立的 exact-publisher 门；模糊占用状态不是允许接管的凭据。

[#11207](https://github.com/QwenLM/qwen-code/pull/11207) 中 `Maintainer verification — real two-daemon environment on Linux` 使用同构建方式对照 pre-cutover base `9a954b4198` 与 PR head `1215cb8e5b`，两 Debian 13 daemon、隔离 workspace、同 Conversations root、确定性 mock provider、Chromium。维护者 86/86（含 3 个基线旧行为检查）支持异会话请求重叠、同会话写入被拒及正常移交保其 transcript 前缀与 `parentUuid` 连续性；Linux Live 只测 gate，原生 macOS Live/Host、并发任务 restore、完整升级/回滚与 Linux PID namespace 边界未验。不声称同会话多写、跨主机/文件系统共识、毫秒级性能或外部操作 exactly-once；模型、硬件、精度、真实应用负载、SLO 不适用于这项正确性对照。

同发行清单的 [#11246](https://github.com/QwenLM/qwen-code/pull/11246)、[#11311](https://github.com/QwenLM/qwen-code/pull/11311) 展示可选 read-hook 与另行开启的 literal write；两者不是权限共用：前者把受限观测作为不可信上下文，后者保留已存／已受理／未知的外部操作区别，未知不自动重试。默认扩展仍只查，未把 GitHub CLI 发布当作独立第三方连接器的部署证明，未将这两条另计家族。UI 文案／测试资源调整、已早公开的 #10924/#11026，以及单纯 CLI 版本号都是代表性不重复计数样本。

## Kimi Code #3630：同身份的关闭、清理与删除结果

官方 [#3630 timeline](https://github.com/MoonshotAI/kimi-code/pull/3630) 记录 commit `fa87d04` 合入 main 于 `2026-09-07T19:00:41Z`，即北京时间 09-08 03:00:41；不按 PR 创建或之后的制品日期计。与原四项 `#3626/#3645/#3492/#3654` 的子任务取消、分页、模型续写、结构化结果均不是同一事件。[合入提交](https://github.com/MoonshotAI/kimi-code/commit/fa87d040c3086cdceb3bee24762451cf47af0336)和[官方 diff](https://github.com/MoonshotAI/kimi-code/pull/3630.patch)中的 `SessionManager.delete`、`SessionLifecycleService.delete`、`SessionEventBroadcaster` 和 `sessions.test.ts` 定点支持：同 session ID 的管理器队列覆盖关闭、等待清理与持久删除；journal、cache 和全局通知分属不同组件，不各自定义删除成功。cleanup reject 不发删除成功，session 仍可重试，已完成的部分清理由此不获得回滚承诺；排队创建在实际执行时取 controller，迟到的 broadcaster 绑定核对同一个活会话实例。持久删除与索引 flush 后发布核心删除事件，WebSocket fanout 另行调度，不证明客户端逐一送达。作者报告 1,344 passed、1 pre-existing skip，最终两受影响 server suites 再跑 171 个通过；这是单进程确定性回归，未验跨 daemon 串行、崩溃原子性、外部清理或物理擦除，不把测试数作全平台可靠性。

## Meta Muse：产品首发和安全架构同族

[官方 Research](https://research.meta.ai/)和[原作者安全文](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse)均标 `September 8, 2026`。[同日 Newsroom](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)保留 09-08 发布日并另列较晚更新日。用研究与正文原日期、不附造时刻。该材料是整套 Agent 执行架构的发布，不是 09-02 Muse Spark 1.3 模型事件或 08-05 Muse Code 的重复；不把配套发布页、正文和设计文分别计数。

原文 `Muse Secure VM`、`A Built-In Sentinel / Connectors / Network egress`、`Human in the Loop`、`Least Privilege` 和 `Defense in Depth` 支持范围：不可信运行域提案，宿主侧许可主体检查具体外部请求，认证服务保管真实凭据，许可后在网络边界使用真实凭据。只在原有低风险策略且进程证据可验证时自动放行；读过用户数据或归属无法验证的进程退出该路径，回到独立审批。模型训练、输入标记与分类器是额外层，不能覆盖未经过守门器的 effect。原文未提供可重做的安全评测协议、发生率、误报率、覆盖完整性、所有部署实现或 egress 审批的时延/可用性影响，“接近 SOTA”不采。只消费发布中的防御设计，不列触发、复制入侵或绕过细节。
