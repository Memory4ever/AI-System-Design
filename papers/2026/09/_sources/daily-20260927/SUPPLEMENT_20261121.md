# 2026-09-27 Daily：北京 09-26 自然日补查

原滚动窗 `[2026-09-26T09:00:00+08:00, 2026-09-27T09:00:00+08:00)` 不动；本次只补 `[2026-09-26T00:00:00+08:00, 2026-09-27T00:00:00+08:00)`，UTC 为 `[2026-09-25T16:00:00Z, 2026-09-26T16:00:00Z)`。检查日 2026-11-21（Asia/Shanghai）。[原报告](./baseline-before-supplement-20261121.md)没有候选，原核查与独立结论只复用于原窗。 [初始发现](./DISCOVERY_20261121.md)记录实际 Catchup/RSS/npm 查询。没有扫描 Weekly、Live 或补建别日。

## 1. 来源窗口与停止点

| 来源 | 实际依据与停止点 | 补窗边界 |
| --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 初始记录 1421 项仅 1 日期命中，定点读 Proaction 正文。复用[原研究目录的日期邻域](./institution-a.md#1-实际来源与停止范围)，另外打开定点发现的 [OpenAI Math 正文的作者源文件](https://raw.githubusercontent.com/openai/math/main/preprints/Bounded-Step-Walks-on-Gaussian-Primes-September-26-2026/build/main.tex) 的题摘。 | 客户案例和数学证明均未准入；不是遍历整个 OpenAI 仓库。 |
| SRC-ANTHROPIC | [原 Research 数据](./institution-a.md#1-实际来源与停止范围) 168 个不同日期/slug，Project Swap 在补窗前，Nine Loops 在窗内；定点读该正文而非重扫 168 篇。 | Nine Loops 未准入，理由见下。 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml) 与 [Google Research Blog RSS](https://research.google/blog/rss/) 实际各 100 项，补窗均无日期命中；[Publications](https://research.google/pubs/)仍为 2026 年级过滤、年份/标题排序，未以年份代日期。 | 原 Blog RSS 缺口已恢复；并不覆盖独立 Publications 精确公开日。 |
| SRC-META-AI | 复用原 [Research/Blog/Publications 三入口失败](./institution-a.md#3-精确覆盖限制)定位；按 “September 26, 2026”/“2026-09-26” 与 Meta AI/FAIR 日期定点补检，只见追踪聚合/媒体及非日期页，未取得有界可读官方历史清单。 | 仍受阻，不拿未命中替代官方目录。 |
| SRC-QWEN | 复用原官网合并研究目录（60+40，最新 09-20）；npm 两版本线索均回到精确官方 release，以四个相邻标签和选定 PR 核实差额。 | 收一个代码项目家族；不把 CLI 更新当模型发布。 |
| SRC-DEEPSEEK | 复用 [Research & News](https://deepseek.com/en/news/) 最新 News 09-10、可见研究十项最新 06-24；实际恢复 [API 更新史](https://api-docs.deepseek.com/updates)，页中相邻日锚为 `date-2026-09-10`→`date-2026-10-17`，补窗无日锚。 | API 更新史缺口闭合；研究索引“查看全部”未恢复，不证明研究目录完备。 |
| SRC-MOONSHOT | [Kimi Code npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code) 补窗无版本；复用 [原 Blog、官方新仓与最近五个 releases](./institution-a.md#1-实际来源与停止范围)（最新 2.1.1，09-24 07:24Z）。 | 窗内 push 不等于 release；不扫分支提交。 |
| SRC-TENCENT-HUNYUAN | 本次存在明确停止限制；未访问、复访、替代或镜像任何入口。 | 补窗受阻。原报告的当时有效结果仅保存在原档及原来源记录，不转成本轮访问或补窗阴性。 |
| SRC-ZAI | 复用 [Research 全部区 15 条、官方 notes 与 ZCode 精确发布](./institution-b.md#32-智谱--zai) 的窗前停点（Research/notes 最晚 08-26，ZCode 09-24 10:54Z）；结合官方域名日期定点检索，未确认新身份。 | 无补窗新候选；不展开历史“查看更多”。 |
| SRC-BYTEDANCE-SEED | 重新读取[官方论文数据入口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&count=20&order_desc=true&page_token=0)（`x-tt-locale: US`）及同接口 `article_type=2`。论文/Blog 首页实取 19/15 条：论文邻界 `09-28T12:00Z`→两笔 `09-25T12:00Z`，Blog 为 `10-13T16:00Z`→`08-04T16:00Z`；同比较所有有效 `ArticleMeta.PublishDate`。页 20 首条分别为 `08-04T12:00Z`、`02-11T16:00Z`，至此停止。 | 补窗没有公开字段命中；页面后录入的旧日期或 UpdateTime 不当成补窗新稿。 |
| SRC-BAIDU-ERNIE | 复用[中文 Blog 与 ERNIE Releases](./institution-b.md#34-百度文心)，第 1 页最新 05-09 并全部早于窗、release 2025-06-30。 | 无补窗线索；无理由翻旧页。 |
| SRC-XIAOMI-MIMO | 复用 [Paper 8/Blog 14 与其实体页日期、MiMo-Code Releases](./institution-b.md#35-小米-mimo)，文章和 release 最新均 09-22；官方域名日期定点补检无新增原始技术发布。 | 不把页面卡片时间、分支 push 或旧材料案例当新机制。 |
| SRC-MINIMAX | 复用[英中 Blog、Agent Markdown 目录与所选代码版本](./institution-b.md#36-minimax)（Blog 08-13、Agent 05-13、minimax-code 09-24、cli 09-19）。 | 无补窗新机制线索，不翻普通提交。 |
| SRC-ARXIV | [官方 date catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-26) 与 [十二分类结果](./DISCOVERY_20261121.md)；CL/LG/AI/CV/DC/RO/AR/PL/OS/PF/IR/MA 全部 New/Cross/Replacement=0/0/0。 | 依据 [公告规则](https://info.arxiv.org/help/availability.html)与周六官方日期页；不把前一批提交、后一个工作日公告、推荐日或第三方索引归入。 |

辅助检索只针对该日和 ROADMAP 的大模型、Agent、系统、训练/推理主题，使用 "September 26, 2026"/"2026-09-26" + 模型/系统/RFC、机构官方域和明确触发词。对如 MLPerf v6.1 的旧轮次、其他时段的会议/版本未确认本窗正式触发，不扩成周源或按需仓库发布流扫描。Qwen Code 的实际发布触发本日覆盖行内的精确协议读证；没有独立证据触发 A2A、MCP 或其他注册表项目。

### 代表性负项：不先评分再排除

- [OpenAI Proaction](https://openai.com/index/proaction/) 官方 RSS `Fri, 25 Sep 2026 19:00:00 GMT`，北京 09-26 03:00。见案例「Saving engineering hours」「Bringing voice agents」：客户用现有 Codex/语音模型做定制演示和车队维修协作，辅以人工处理。收益是客户估算；没有独立可迁移的机制、运行边界对照或架构增量，前分母关闭。[09-26 原报告](../../26/README.md)已据原窗关闭同一事件，本日不重计。
- [Anthropic Nine Loops](https://www.anthropic.com/research/yes-claude-can-do-nine-loops) 原 Research `publishedOn=2026-09-25T16:58:00.000Z`，北京 09-26 00:58。见「So, problem solved?」和验证附记：已知高阶物理计算方法、单项专家核对；未给出可分离的通用 Agent/runtime 新机制或对照。按暂缓的 AI for Science 与贡献边界关闭，亦与 [09-26 原报告](../../26/README.md)同一事件。
- [OpenAI Math：Bounded-Step Walks on Gaussian Primes](https://github.com/openai/math/tree/main/preprints/Bounded-Step-Walks-on-Gaussian-Primes-September-26-2026) 的[作者源文件](https://raw.githubusercontent.com/openai/math/main/preprints/Bounded-Step-Walks-on-Gaussian-Primes-September-26-2026/build/main.tex) 标题/署日与摘要对应纯数学图连通分量的证明，没有模型、训练、推理或 Agent 系统方法；前分母关闭。作者署日并非首公开时刻，无论日期归属都不改变排除，不追历次提交。

## 2. Qwen Code：版本、实际增量与适用边界

GitHub 四个 release HTML 的 `relative-time datetime` 是公开 release 日期证据，npm 时间仅交叉定位。严格对照变更表中的 PR 链接集合后，才定点读机制正文与限制；不把公开 PR 的创建/合并日写成 release 日，也不把旧 PR 当本轮新增 RFC。

| 事件 | UTC release 字段 → 北京时间 | 关系 |
| --- | --- | --- |
| [v0.24.5](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.5) | 09-24 16:59:46Z → 09-25 00:59:46 | 窗外基线，只点验重复关系。 |
| [v0.24.5-nightly.20260924.ffea2d024e](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.5-nightly.20260924.ffea2d024e) | 09-24 21:58:09Z → 09-25 05:58:09 | #12632、#12633、#12654、#12655、#12660 共五组已在此前版本；特别是 #12655 的 UNKNOWN 对账器并非本日增量。 |
| [v0.24.5-nightly.20260925.c3a4058a0c](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.5-nightly.20260925.c3a4058a0c) | 09-25 21:57:58Z → 09-26 05:57:58 | 本日先发；对照前一 nightly，候选采用的 v2 协议/transport/worker、Managed Session 准确边界及安全仲裁首次出现在已核 release 包装。 |
| [v0.24.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.6) | 09-26 00:42:23Z → 09-26 08:42:23 | 同一家族同日稳定发布；release notes 对照当日 nightly 唯一新增列出的 PR 为 #12688。不能据 notes 集合等同整个 tag 的代码树；npm 晚于对应发布。 |

准入命题：**此前 owned Runtime 仅有 attestation 与较早的 Broker 对账器 → 同日发布声明、客户端和 worker 的 execute/status/cancel 新边界，并增加独立的 durable Session 模块 → 架构上可分开原调用的状态查询、实际执行和会话恢复，不能拿一次调用/拒绝/会话可读当成外部效果已结算。** 作用是核对何时可以复用进程内调用结果、何时必须保留未知，而不是将 runtime 演进归于误差很大的 startup 数字。Design Delta 2（新的契约/实际挂载、状态和写者边界）+ System Reach 2（Java transport / TypeScript worker、session state 和执行隔离）+ Durability 2（authority、未知结果与恢复区别）= 6。标准证据读到下面的机制/边界；安全与正确性局部深审，未把整 release 每个 PR 或多版本默认升级为深审队列。

- [#12630 v2 声明](https://github.com/QwenLM/qwen-code/pull/12630)定义原调用引用、只读 status 和 unknown；只有 settled 携结果。该单独 PR 的 raw gate 仍只启用 attestation。 [#12637 Java transport](https://github.com/QwenLM/qwen-code/pull/12637)把三类响应验证成闭合状态/错误集合，作者验证使用真实本地 HTTP stub（macOS、JDK 21、Maven、Node.js），不等于真 worker/Broker 集成。 [#12671 worker 挂载](https://github.com/QwenLM/qwen-code/pull/12671)才把真实 worker routes 接上：同一原始身份且输入一致，尝试可加入原执行或读取原结果；冲突拒绝，未见 reference 仍 unknown。调用日志是**进程内**的，worker 重启进入新 generation；cancel 不是回滚或“它从未执行”的证据。从作者定向 fixtures 和新建 bundle 的已证明工作区测试，可支持局部身份约束及持久化前限制，不支持跨进程、外部工具或所有环境 exactly-once。
- [#12693 session authority](https://api.github.com/repos/QwenLM/qwen-code/pulls/12693) 的合并提交 [`53afcb6930fc8`](https://github.com/QwenLM/qwen-code/commit/53afcb6930fc8b32541f98eaac1dbdc1c49e3cd4) 是另一种 journal：TypeScript 会话记录、checkpoint 引用、writer lease/fence、事件完整性与投影。作者在 macOS、Node 22.14.0 的本地 JSONL 与假 HTTP service 验证提交、重开、旧写者拒绝及本地维护边界；不能外推 Java/MySQL 真存储、进程/机房恢复或工具效果。 [#12691](https://github.com/QwenLM/qwen-code/pull/12691)/[#12692](https://github.com/QwenLM/qwen-code/pull/12692)明示 Hosted 不是可运行闭环，相关集成与生产故障切换未获证明。 [#12681](https://github.com/QwenLM/qwen-code/pull/12681)/[#12700](https://github.com/QwenLM/qwen-code/pull/12700)有 workspace binding 与协商信封的共享 fixture，但还没接到 Broker/worker。不要以“会话账本是 durable”替执行账本补持久性，未有权威回执应继续对账而不是自动重做。
- [#12689 防御合同](https://github.com/QwenLM/qwen-code/pull/12689)把多个 PreToolUse 安装检查在最终 gate 消费的许可字段上合并为最严格结论（拒绝、待确认、允许），理由跟随获胜级别。普通输入字段、单钩子及另一个权限请求事件不因这个修复而改变；作者 Linux 聚合和调用路径测试只支持所测字段/gate 的决策，不能担保真实工具普遍安全。只审防御策略、测试证明边界；没有运行测试或整理可复现的绕过流程。
- [#12688 Advisor](https://github.com/QwenLM/qwen-code/pull/12688)为稳定版独有列出项：主/子 Agent 共用 runtime 咨询尝试预算，失败计入、workspace 不能放宽，默认延迟暴露，仍留原权限。作者定向 unit/CLI 测试支持版本行为，不证明咨询质量、成本净收益或自动取得正确性。 [#12492 Batch API](https://github.com/QwenLM/qwen-code/pull/12492)在同版本增加模型准备/用户显式提交/确定性批任务执行的路径，收据不明时先查原任务而不是再付费提交；是已有幂等/成本与效果对账原则的受限实现，不是新的通用 serving 运行时。 [#12622 startup](https://github.com/QwenLM/qwen-code/pull/12622)的清环境本地 A/B 针对 CLI 进程启动、按键可用与 RSS，不等于模型推理加速或服务 SLO；不采用发布宣传数字。其他兼容/界面/测试或普通修复不作为独立家族。

这一版本家族不含采用的 serving benchmark。模型、GPU、precision、输入输出长度、batch、并发、SLO 与 evaluator 对协议/组件验证不适用；以上为作者组件测试条件，不声明重跑、部署或生产验收。

## 3. 复用与重开条件

Ch81「Durable Execution 与 Replay」「Retry、Idempotency 与 Compensation」已经区分 replay 控制与外部动作，缺回执且可能已生效时进入未知结果处理；Ch84「长任务恢复依赖 Event Log，而不是 Transcript」已承载 journal 提交、writer/lease 门及 effect 对账边界。Qwen 的 Java/TypeScript 接线、支持集和测试条件保留为报告版本证据，并非再写新的工作流/平台机制。最终 Books 处置与独立复核见[日报](../../27/README.md)。

补窗的 Meta 官方目录、Google Research Publications 日级清单、DeepSeek Research 全目录及混元停止限制没有用于候选、Books、性能/安全保证或覆盖完整断言；接受对应窗口的可读官方目录或具名正文与可靠日级依据，混元另须明确解除现有停止限制，才定点重开。没有依赖这些缺口继续扩池。
