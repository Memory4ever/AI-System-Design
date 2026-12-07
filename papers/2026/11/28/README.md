# Daily Research — 2026-11-28

**规范：** V3
**窗口：** 2026-11-27 ～ 2026-11-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-28T11:28:40+08:00

## 1. 结论

本窗保留 5 个具名发布家族，不把同项目的稳定版、SDK 包装和 canary 逐个计数。5 项均只对受影响的正确性或兼容合同加深；外围的 CPU kernel 和等待开销仍按标准审阅，不审阅整份变更日志。官方 arXiv 的 12 个相关分类当期都是明确的零公告；不推断其他原始机构当天没有研究。

平台接管的关键不是把旧租约缩短，而是让控制面能在证据齐全时主动结束旧 writer 的资格；工作流的反向风险是待办一直存在却没有可认领的执行者，反复唤醒反而阻止退避。上下文侧则要区分归档读口和下轮推理的短历史：模型侧消息条数不变，并不等于压缩开销不变。这三项已写入各自章节；另外两项不改书。星期六无到期 Weekly。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/)和 [API Changelog](https://developers.openai.com/api/docs/changelog)日期上沿 11-24；Private Intelligence 当前 alpha 页回查至[早已披露的 DevDay 回顾](https://openai.com/index/devday-2026-recap/)。 | 已检查 | 未把无日期意向页、备忘视频或内容复述作本窗首发。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)研究编年 11-25 Rust→11-23，点核 [Claude Code v2.1.332](https://github.com/anthropics/claude-code/releases/tag/v2.1.332)发布也为北京时间 11-25。 | 已检查 | 较晚推广不是独立机制事件。 |
| SRC-GOOGLE-AI | [DeepMind News](https://deepmind.google/blog/)和 [Google Research 11 月目录](https://research.google/blog/2026/11/)所见具日期研究分别至 11-23、11-25；[Google Publications](https://research.google/pubs/)只能按年浏览。 | 受阻 | 官方编年不能补足按日出版覆盖；不访问用户停查的具名家族或替代原件。 |
| SRC-META-AI | [Meta Research](https://research.meta.ai/) Latest 由 11-09 Muse Ember→11-06；[旧研究出版入口](https://ai.meta.com/research/publications/)直接返回不可用。 | 受阻 | 公开新闻覆盖不能代替 FAIR 正式目录。 |
| SRC-QWEN | 旧域名重定向后读取[英文](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)与[中文](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN)各 41 条 `extra.date`；均 11-16 上沿，下一项 09-20。只点核 [Qwen Code releases](https://github.com/QwenLM/qwen-code/releases)本窗稳定版、nightly 与 SDK。 | 已检查 | 研究目录无本窗记录；SDK 内嵌同 CLI，不复制核心机制。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)与[研究编年](https://deepseek.com/en/news/)；News 首次限流后恢复，具日期的研究上沿 06-24；[Transparency](https://deepseek.com/en/transparency/)及 [API 更新](https://api-docs.deepseek.com/updates/)点核具名发布线索。 | 已检查 | 不用状态页一般运营事件代替模型、研究或推理设计变化。 |
| SRC-MOONSHOT | [官方博客](https://www.kimi.com/en/blog/) K3.1 / K3 / PerceptionBench；[平台博客](https://platform.kimi.com/blog)具日期上沿 2025-11-07；[Kimi Code Releases](https://github.com/MoonshotAI/kimi-code/releases)止于 11-26 稳定档，点核本窗 CLI、Desktop canary 对应提交。 | 已检查 | 不重列 11-26 稳定版，不把预发行合并为正式默认。 |
| SRC-TENCENT-HUNYUAN | 按用户停查要求未访问该组及替代入口。 | 受阻 | 不记作零发布。 |
| SRC-ZAI | [官方 Research「全部」](https://www.zhipuai.cn/zh/research)上沿 GLM5.4 11-22，下一项 08-26；[发布说明](https://docs.z.ai/release-notes/new-released)所见具日期上沿 08-26。 | 已检查 | 未见可核的本窗 GLM 新论文或发布事件。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)11-14→11-08；置顶 [Seedream 线索](https://seed.bytedance.com/en/research)回到 11-09；[VeOmni](https://github.com/ByteDance-Seed/VeOmni/releases/tag/v0.1.14)北京时间 11-26。 | 已检查 | VeOmni 已由 11-27 日报处理，不重列。 |
| SRC-BAIDU-ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/)日期 11-11→11-09；[ERNIE 官方代码发布](https://github.com/PaddlePaddle/ERNIE/releases)所见稳定版 4.5 在 2025 年。 | 已检查 | 未见本窗的公开研究及实现增量。 |
| SRC-XIAOMI-MIMO | [官方 Paper / Blog](https://mimo.xiaomi.com/)点核研究栏目；[MiMo-Code releases](https://github.com/XiaomiMiMo/MiMo-Code/releases/tag/v0.1.18)落本窗，点查恢复合同和前版边界。 | 已检查 | 正式交付与更早已公开的 PR 分开。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog) H3 家族 11-26，[中文博客](https://www.minimaxi.com/blog)对应 11-24；[Agent Tech Blog](https://code.minimax.io/docs/techblog)上沿 11-17→11-05。 | 已检查 | 不把同 H3 家族的语言版本或产品回顾再计为新模型。 |
| SRC-ARXIV | [12 个精确日期公告及节日排期](../_sources/daily-20261128/DISCOVERY.md#arxiv-公告)；本窗各页面均返回完整日期和明确 `Total of 0 entries`。 | 已检查 | 节日延期，按真正公告归属，不扫描相邻日填补本窗。 |
| 表外：[Pydantic AI](https://github.com/pydantic/pydantic-ai/releases) | 只查具名 history/compaction 线索的 v2.76.0 与相邻 v2.77.0 公布时间、[#13211](https://github.com/pydantic/pydantic-ai/pull/13211)实现行为与回归定义。 | 已检查 | 2.77.0 属于 11-28 公布日，不提前采入。 |
| 表外：[openset-llm](https://github.com/opensetlabs/openset-llm/releases) | 因无 AVX-512 端侧推理线索，点核 v0.3.0 / v0.3.1 及在窗后续发布的差别。 | 已检查 | 包装、安装、文档和一般修复不单列，不推广作者榜单。 |
| 补检：[公开查询示例](https://www.google.com/search?q=site%3Adeepmind.google+2026+November+27+November+26+research+DeepMind+publication) | 限于目标日的模型机制、Agent 行为或推理发布；[回执](../_sources/daily-20261128/DISCOVERY.md#本窗代表性排除与归并)记录实际查询、首批停止范围与具名原始证据。 | 已检查 | 仅具名线索，非全量召回；不整组运行每周来源。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen Code v0.28.7](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.7) | 2026-11-27 | 有凭证的主动移交，把旧 writer 结束与 placement 换代一起提交。2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-PLATFORM` [Ch84 的 Session 恢复与交接](../../../../books/part-07-agent/84-agent-platform.md#resume-是新的状态转换不是简单读回-checkpoint)。 |
| [Kimi Code 2.9.0 canary](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.9.0-canary.20261127101819-da8bdbb) | 2026-11-27 | 将按会话确定可连接的 MCP 定义与何时向模型暴露工具分开。2 + 2 + 2 = 6 | 深入完成 | 仅报告：预发行的跨会话配置和固定工具基线变化，不改写 Ch83 通用的就绪、发现与授权边界。 |
| [MiMo-Code v0.1.18](https://github.com/XiaomiMiMo/MiMo-Code/releases/tag/v0.1.18) | 2026-11-27 | 待办存在不是本次运行的可认领证据；旧 run 不应靠待办信号反复取消退避。2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-WORKFLOW` [Ch81 长期等待与外部事件](../../../../books/part-07-agent/81-workflow.md#long-running-与-external-events)。 |
| [Pydantic AI v2.76.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.76.0) | 2026-11-27 | 恢复完整会话读口后，持久保存与跨 run 传递的历史不应再隐式共用。2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-CONTEXT` [Ch75 的原始记录、摘要与工作集](../../../../books/part-07-agent/75-context.md#context-是一次调用的可见状态)。 |
| [openset-llm v0.3.0–v0.3.1](https://github.com/opensetlabs/openset-llm/releases/tag/v0.3.1) | 2026-11-27 | 端侧执行版本改变可选 kernel；持久化 KV 恢复按实际生效的权重约束复用。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)的 adapter 身份边界；CPU kernel 结果仅报告。 |

## 4. 证据与知识整合

### [Qwen Code v0.28.7](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.7)

官方 release `2026-11-26T18:04:26Z` 属北京时间 11-27；所述 PR 有 11-26 已公开的实现，不把稳定版交付记作设计首发。v0.1.39 TypeScript SDK 内嵌该 CLI，nightly 未形成这里的第二个机制。受影响的是可恢复托管运行的发布合同：旧 writer 在仍可写时不能靠某个节点看似空闲接管；但[标签验证代码](https://github.com/QwenLM/qwen-code/blob/v0.28.7/packages/managed-agent-server/persistence/src/main/java/com/alibaba/qwen/code/managedagent/persistence/JournalWriterLifecycle.java#L496-L573)能把当前 epoch 的封存、同 revision 的唤醒状态与 activation 释放绑定为可验证回执。[接管事务](https://github.com/QwenLM/qwen-code/blob/v0.28.7/packages/managed-agent-server/persistence/src/main/java/com/alibaba/qwen/code/managedagent/persistence/JdbcHarnessPlacementStore.java#L181-L223)同时推进 placement epoch 和结束匹配的旧 writer 租约，因此被选中的中间节点若还没取得新 writer，不再让后继一直等前任的租期；真正取得的新 writer 仍受保护。缺少合格回执时，不放宽原到期和资格检查。

[精确标签集成测试](https://github.com/QwenLM/qwen-code/blob/v0.28.7/packages/managed-agent-server/verification/src/test/java/com/alibaba/qwen/code/managedagent/HostedPublicWorkspaceIT.java#L1470-L1612)检查交接前后两端可接单、后继在前任原截止之前获得下一 epoch、同一审批重送获得同一 operation、Allow/Deny 的受测副作用分别一次/无；不是 Turn 保证在截止前完成，也不证明外部系统普遍 exactly-once。静态审阅，未运行 fixture 或采用作者单次耗时。Ch84 原有无合格凭证的 bounded recovery 仍有效，此处仅补主动交接和中间节点未取租约的分支。

### [Kimi Code 2.9.0 canary](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.9.0-canary.20261127101819-da8bdbb)

CLI 标签 `da8bdbb` 发布于 `2026-11-27T10:38:35Z`，同源 Desktop `10:22:19Z`；同日较晚的工作区迁移不是本候选的第二次 MCP 发布。[#5433](https://github.com/MoonshotAI/kimi-code/pull/5433)限制首轮等待，连接可在后台继续。这不是初次调用才启动传输，也不是首轮完成 SLO。精确 canary 还包含 [#5638](https://github.com/MoonshotAI/kimi-code/pull/5638) 的纠正：没有动态工具加载的模型保留启动时的工具定义，迟到工具提示不是当前会话的可调用定义；支持动态加载时才走 `select_tools`。不能把 #5433 中间版本对固定列表的追加当最终行为。

对 [#5555](https://github.com/MoonshotAI/kimi-code/pull/5555) 的兼容变化同步加深：先在会话内选出同名配置赢家，再建立连接；同项目会话对同一获选进程分别持有引用。只在界面隐藏会留下已启动的进程；先仲裁省掉无效启动，却要处理会话退出、配置变化和其他会话的有效引用。SDK 未持久化的新增由旧共享行为变为仅当前会话可见，显式持久化才改共享配置。作者本地 stdio 回归支持该版本的行为边界，不证明 Windows、远程传输、安全隔离或正式版承诺。只报告具体主机行为；已有 Ch83 的工具就绪与授权分责不变。

### [MiMo-Code v0.1.18](https://github.com/XiaomiMiMo/MiMo-Code/releases/tag/v0.1.18)

标签 `c76be68bc478` 的 `published_at=2026-11-27T15:16:31Z`；[#2819](https://github.com/XiaomiMiMo/MiMo-Code/pull/2819)于 11-16 合入，本窗是交付。直接等唤醒在只有稳定 owner 时足够；同进程重建控制器后，一刀切取消持久 claim 会误伤仍在执行的同代 run。[设计 S2–S3](https://github.com/XiaomiMiMo/MiMo-Code/blob/v0.1.18/docs/compose/spec/fenced-run-livelock.md)及[对账代码](https://github.com/XiaomiMiMo/MiMo-Code/blob/v0.1.18/packages/cli/src/inbox/controller.ts#L571-L620)用进程内活性登记保护同进程、同代的有效 claim，旧代或真正重启后的孤儿不能借此继续。[运行时检查](https://github.com/XiaomiMiMo/MiMo-Code/blob/v0.1.18/packages/cli/src/session/prompt.ts#L5209-L5230)针对曾持有回执的 run：扩展认领失败且无仍属于本 run 的有效 receipt 才停止，避免待办一直打断退避；不把普通空队列当成 fenced。

[固定版本回归](https://github.com/XiaomiMiMo/MiMo-Code/blob/v0.1.18/packages/cli/test/session/fenced-run.test.ts#L65-L171)区分主 lane 能由合资格新 run 接续与 subagent 仅取消，不承诺两者都自动重驱；活着却无进展的 run 可保留 claim，须另有停止/恢复判断。本次未运行测试，不授跨进程活性或任意外部动作隔离保证。Ch81 在已有的 lost-wake 段落后吸收相反故障，不改 Ch84 的队列所有权。

### [Pydantic AI v2.76.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.76.0)

正式发布 `2026-11-26T23:49:06Z` 是北京时间 11-27，此次是稳定版本可用，11-26 合入记录不搬移。兼容性关键在 [#13211 的变更及回归](https://github.com/pydantic/pydantic-ai/pull/13211)：run 内 capability 可以改写短视图，但以前 `result.conversation` 可能随之失掉本次已经产生的消息，导致存储端也收不到它们；新版在工作历史被删改时从输入历史加本次追加消息构造持久读口，失败或暂停路径也有相应测试。要延续压缩后的工作集，应显式给下一 run 传 `result.all_messages()`，另存需要的完整轨迹；API 不替应用保证业务副作用持久化。

作者的 10 轮 summarizer 例子中模型所见消息数量相同，完整历史反复送给 summarizer 却使其读取字符量增长；不等于 token、成本或延迟基准，也不证明两路径内容一样。此前短历史续接便宜但不能兼任归档；更改后的正确性需分别验收存储与续做路径。Ch75 补的是消费接口和重复压缩成本，不再额外引入一种 Memory。

### [openset-llm v0.3.0–v0.3.1](https://github.com/opensetlabs/openset-llm/releases/tag/v0.3.1)

[v0.3.0](https://github.com/opensetlabs/openset-llm/releases/tag/v0.3.0) `04:52:59Z` 与 v0.3.1 `09:04:30Z` 均在 11-27。前者的 [#76](https://github.com/opensetlabs/openset-llm/pull/76)提供 AVX2/可用时 AVX-VNNI 的三值权重计算路径，适用于没有 AVX-512 的 CPU；两个 draft token 的可选推测解码在作者的代码/JSON 与 prose 负载有不同方向，不自动开启。作者 Ice Lake 禁用 AVX-512 的实验不是对实机全套硬件、端到端服务或外推吞吐的证明，故不引用速度数字。

只对 v0.3.1 的状态兼容性纠错加深：[#116](https://github.com/opensetlabs/openset-llm/pull/116)说明磁盘 prefix 键未区分 LoRA 身份和权重比例，因此有非零 adapter 的路径既不载入也不写入共享 base KV；实际不改变权重的零比例仍能复用。作者 C++ 断言核的是走不走该缓存分支，不是模型输出或隔离部署验证。禁用不兼容复用会提高冷启动代价，和 Ch45 已有的 adapter 成为缓存语义身份的论证一致，不需要改书。稍后的 v0.3.2/v0.3.3 主要是其他完整性修复和安装制品；v0.3.4 GitHub 时间已属 11-28，未混用。

## 5. 缺口与下一步

**本窗终态保留项：不用于正面证据、Books、无遗漏断言或性能、安全保证。仅在下列条件满足后定点重开。**

- Google Research 的出版列表没有目标日受控枚举。已读取官方分日博客和新闻；若有 11-27 的官方带日出版清单或具名作者正文/制品，只补查该日相应条目。已停查的具名家族另须用户明确授权，不作请求或替代搜索。
- FAIR 的旧 [正式出版入口](https://ai.meta.com/research/publications/)不可用；等有公开按日 FAIR 索引或原始日期可核的具名论文再定点恢复，新闻页不是替代目录。
- 腾讯混元按用户停查；只在用户重新授权后检查官网「全部」的 11-27 项及链接，不作补查或镜像替代。

**窗外日期交接：** Pydantic AI 2.77.0 的 11-28 版本变化只可在 11-29 Daily 点查。arXiv 延期批次只按实际公告日期进入后续相应日报，不将档期或待公告稿推入本窗。

## 6. 复核

复核者：`nov28_review`

结论：通过

独立复核核对 14 个每日来源的覆盖判断与 3 项隔离缺口，实际重新打开 12 个 arXiv 目标日公告，逐项复核 5 个候选及其版本边界。分层抽检 9 个具名排除身份和 VeOmni 的跨日重复，覆盖日期、同家族归并和贡献不足；没有重扫各机构全部历史目录。复核发现并修正 Kimi 中间实现与实际 canary 的差别、MiMo 的认领适用范围、Pydantic 的工作历史读口，以及补检的查询停点。独立读回 Ch75、Ch81、Ch84 的实际增量与相邻段落，三处只新增、不删原有内容。

机器检查：V3 报告校验、42 项窗口回归、Markdown 链接与 `git diff --check` 通过；未运行作者项目的测试，也未触碰现有暂存内容。
