# Daily Research — 2026-09-27

**规范：** V3
**窗口：** 2026-09-26T09:00:00+08:00 ～ 2026-09-27T09:00:00+08:00
**窗口说明：** 用户授权仅补既有日报漏项，原滚动窗、原候选日期、评分、链接及有效证据保留，旧归属不搬移。
**补充窗口：** 2026-09-26 ～ 2026-09-26
**冻结候选日期：** [补查前原档案](../_sources/daily-20260927/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T23:45:32+08:00

## 1. 结论

补充窗新增并完成证据审阅 **1 个家族：Qwen Code**。同一天的 nightly 和稳定版共享主要变更，只计一次。新增的 Managed Runtime v2 把执行、查状态和取消分开；worker 的调用日志只在进程内去重，会话日志可持久化也不能证明外部工具只执行一次。另有一处实际安全约束修正：多道必需准入检查应保留最严格的授权决定；已窄写 Ch72，独立写后与日级复核通过。其余机制不重复写入 Books。

[原报告](../_sources/daily-20260927/baseline-before-supplement-20261121.md)的滚动窗为零候选，上一批 arXiv 论文不因周末推荐而重列。增量窗中，客户案例与科学应用不入选；此前 nightly 带过来的对账器也不作为本日增量。保留的目录和明确停止限制不支持“无遗漏”结论。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/) 与 [News RSS](https://openai.com/news/rss.xml)；补窗 RSS 1421 项中 1 项：Proaction 09-26 03:00+08。另定点打开 OpenAI Math 作者题摘 | 已检查 | 客户使用结果与纯数学证明不入选，不移动原滚动窗归属，不扩扫 Math 仓库 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 的 `publishedOn`/slug 日期邻域；Nine Loops 09-26 00:58+08，定点读正文和验证 | 已检查 | 任务领域与贡献边界不满足，不把既有方法的一次应用当通用 Agent 机制 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml)、[Google Research Blog RSS](https://research.google/blog/rss/) 各 100 项均无补窗命中；复用原 DeepMind 9 卡至 August，另核 [Google Research Publications](https://research.google/pubs/) 年级排序 | 受阻 | Blog RSS 已恢复；独立 Publications 缺可定窗官方日级清单 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、Blog、Publications 三官方入口；文本/HTTP fallback失败 | 受阻 | 需本窗官方可读目录或具体原文，未把空响应写成零 |
| SRC-QWEN | 官网研究静态 60 条、动态 40 条，最新 09-20；npm 两个日期命中回到 GitHub 原 release，按四个相邻版本的 PR 链接核差额 | 已检查 | 本日只纳入同一 Qwen Code 家族；旧 nightly 已发布的内容与 npm 转发不重复计 |
| SRC-DEEPSEEK | [Research & News](https://deepseek.com/en/news/) 最新 News 09-10、可见研究十项最新 06-24；[API 官方更新史](https://api-docs.deepseek.com/updates)已恢复，日期锚 09-10 后接 10-17 | 受阻 | 研究索引“查看全部”缺可验证日级分页；API 更新史无补窗事件不证明全研究目录无更新 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)26条最新2025/11/07；官方新仓前十及 kimi-code 最近五个 release，最新09/24 07:24Z；本窗 npm 无版本命中 | 已检查 | 本窗 push 不是重要发布；未枚举每仓每分支 |
| SRC-TENCENT-HUNYUAN | 原窗入口与有效结果见原档；本次执行明确停止，没有访问、复访、替代或镜像该来源 | 受阻 | 补窗没有新覆盖结论，保留停止限制 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)全部区15条有序至2025/12，最新08/26；notes及ZCode release早于起点 | 已检查 | 只以有序窗前停点关闭本窗，不宣称全年全扫 |
| SRC-BYTEDANCE-SEED | 官方 US 论文/Blog 首页实取 19/15 条，论文公开日相邻 09-28 与 09-25、Blog 10-13 与 08-04（UTC）；页 20 首条均早于补窗，停止 | 已检查 | `PublishDate` 无补窗命中；不把后录入时间、UpdateTime 或请求长度当新事件 |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/)第1页最新05/09至2025/11/21；ERNIE release窗前 | 已检查 | 停止在有序窗前第1页，不扫描普通Paddle提交 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) Paper8、Blog14卡；无日期壳页逐项恢复官方header/iframe，最新V2.6为09/22；MiMo-Code release最新09/22 | 已检查 | 材料科学案例按当前范围排除，不用空卡片判零 |
| SRC-MINIMAX | 英文Blog12、中文13最新08/13；官方llms.txt→techblog.md恢复1条05/13；选定release均窗前 | 已检查 | Agent导航壳已恢复；不把仓库push当新研究 |
| SRC-ARXIV | [补窗官方 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-26)的十二类 New/Cross/Replacement 全零；原 `/new` 停在 Friday 25 September | 已检查 | 无常规公告；不重筛旧批次，也不排除其他原始渠道首发 |

原入口、分页与当时的限制见[机构 A](../_sources/daily-20260927/institution-a.md)、[机构 B](../_sources/daily-20260927/institution-b.md)及[原 arXiv 窗口](../_sources/daily-20260927/arxiv-window-check.md)。补窗[初始发现](../_sources/daily-20260927/DISCOVERY_20261121.md)及[补查证据](../_sources/daily-20260927/SUPPLEMENT_20261121.md)分开记录；复用切过补窗边界的有效停止点，不以旧零候选推出新零候选。

09-25 的 arXiv 常规公开批次在北京时间 09-25 08:00，原件保留该日公告与旧报告对应关系。只查每日来源和 Qwen 真实版本变化触发的精确变更；未查周频/Live，也没有额外按需来源的明确触发。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen Code v0.24.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.6) | 2026-09-26 | 原 worker 只有 attestation 入口；此发布增加明确的执行/只读查询/取消状态、区分调用与会话日志，并修正多项准入判断的权限合并。2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72：Canonical Action 与 Effect-time Authorization](../../../../books/part-06-ai-infrastructure/72-security.md#canonical-action-与-effect-time-authorization)，仅权限合并差额；调用和会话恢复已有覆盖 |

## 4. 证据与知识整合

### [Qwen Code v0.24.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.6)

GitHub release HTML 的公开时间：[nightly c3a4058a0c](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.5-nightly.20260925.c3a4058a0c) 为 09-25 21:57:58Z，稳定版为 09-26 00:42:23Z，均落北京 09-26 补窗且早于原滚动窗起点。两者不重复计数；前一日 nightly 已包含 [#12655 的 UNKNOWN 对账](https://github.com/QwenLM/qwen-code/pull/12655)，本日只把它当上游语义。稳定版相对当日 nightly 唯一额外列出的 [#12688 Advisor](https://github.com/QwenLM/qwen-code/pull/12688) 体现主/子 Agent 共享咨询尝试预算，不提供质量或净成本的独立对照；不再单列家族。以 6 分标准审阅为底，仅针对安全与正确性实际变更深入。

[v2 声明 #12630](https://github.com/QwenLM/qwen-code/pull/12630)与 [Java transport #12637](https://github.com/QwenLM/qwen-code/pull/12637)用原调用身份表达 execute、只读 status、cancel；找不到结算证据时可以留 unknown，而不是批准重执行。[worker 挂载 #12671](https://github.com/QwenLM/qwen-code/pull/12671)的同身份结果复用只由进程内调用日志支撑，重启进入新 generation；[#12693](https://api.github.com/repos/QwenLM/qwen-code/pulls/12693)的 durable Session 则有会话写者、checkpoint 和投影，作者对照是本地 JSONL/假 HTTP，不是同一个执行账本。组合不能证明 Java 存储、跨进程 Hosted 切换或外部工具副作用恰好一次。成本是多条状态链的身份验证、版本治理与对账；短无副作用路径可保留简单运行时。参见[逐项证据与环境](../_sources/daily-20260927/SUPPLEMENT_20261121.md#2-qwen-code版本实际增量与适用边界)；未复现或运行生产验证。

Books 的恢复结论已有覆盖：`AGENT-WORKFLOW` [Ch81 重试与补偿](../../../../books/part-07-agent/81-workflow.md#retryidempotency-与-compensation)区分控制重放与外部效果，缺回执保留未知；`AGENT-PLATFORM` [Ch84 Event Log](../../../../books/part-07-agent/84-agent-platform.md#长任务恢复依赖-event-log而不是-transcript)已有 journal 写入/投影、旧写者拦截与恢复租约。新写的只有 [#12689](https://github.com/QwenLM/qwen-code/pull/12689) 支持的防御性决策合同：多道均须满足的检查对同一有效动作取最严格结论，独立备选授权、普通字段与实际执行端验证不混为一谈。作者组件测试不充当所有工具路径的安全证明；[Ch72 正文](../../../../books/part-06-ai-infrastructure/72-security.md#canonical-action-与-effect-time-authorization)和一条 Review note 已落盘。


## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。定点重开条件如下：

- **Meta目录**：Research/Blog/Publications请求失败。接受本窗官方可读研究清单或有身份和可靠公开时间的原文；恢复后只补对应家族和时间段。
- **Google Research Publications**：Blog RSS 已恢复并核补窗；Publications 只给年份，需要本窗官方日级列表或可定日具名原件。DeepMind 或 Blog 不能代替完整 Publications。
- **DeepSeek Research**：News、可见研究十项和 API 版本日期史已核；“查看全部”的日级历史分页未恢复。只在有官方窗口增量或具体原文时定点补查。
- **混元补窗覆盖**：明确停止限制下未访问任何入口。只有用户明确解除停止限制后，才能定点使用可读官方窗内清单或具名原文；原滚动窗记录不证明本次补查已覆盖。
- 其他机构Github补检只覆盖所列新仓/重要release，不保证全部branch/commit；普通push不自动触发全文队列。没有据此扩大Daily范围。

本窗候选逐项审阅、Books 写入及写后复核均已通过独立终审，普通待办为零。外部限制不用于 Books、技术或安全保证，也不支持全覆盖断言。

## 6. 复核

复核者：独立复核（非作者）
结论：通过

独立核官方周六空批、两项 Qwen 精确 release 时间与前一晚已包含的修订；稳定版与同日 nightly 不双计。结算记录、进程日志与 durable Session 的证据边界不同，不能推生产切换和外部副作用恰好一次；Ch72 实际正文、相邻交接及末注只采用多路必需检查的保守授权合并。代表性客户案例与科学应用不满足贡献；受限来源未转为零命中。原滚动窗和零候选历史不改。

作者自检：V3 格式与一致性校验通过；本日正文与来源材料 30 个本地链接及锚点均可解析；原档除经移动后修正相对链接外与补查前一致。限定 diff 空白检查通过，未 stage、commit 或 push；机器检查不代替语义复核。

原滚动窗复核者：独立执行单元 `weekly39_discovery`。原结论通过，仅复用于原 09:00 窗。[原报告与验收范围](../_sources/daily-20260927/baseline-before-supplement-20261121.md#6-复核)保留该次检查的 14 个入口、访问限制、日期、零候选与无需 Books 修改，不代替本次补查复核。
