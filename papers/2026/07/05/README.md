# Daily Research — 2026-07-05

**规范：** V3
**窗口：** 2026-07-04T09:00:00+08:00 ～ 2026-07-05T09:00:00+08:00
**窗口说明：** 用户 2026-11-21 恢复固定 279 份既有 Daily 的补遗漏工作；保留原小时窗、原候选及有效证据，不移动旧材料归属。
**补充窗口：** 2026-07-04 ～ 2026-07-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T18:51:37+08:00

## 1. 结论

原小时窗未收录候选；该结论只描述[原报告](../_sources/daily-20260705/baseline-before-supplement-20261106.md)。本次按 7 月 4 日北京时间自然日补查：arXiv 独立日周末无排程内公告（新稿、替换与撤回共用日程），不把周末提交或相邻登记批次当本日发布。机构来源按实际可读历史证据处理，不以注册表加入时间断定当时尚不存在。

补窗纳入并定点深入审阅 **2 个材料家族**。Qwen Code 的单工具超时区分了调度器返回与工具真实终止；Claude Code 公告区分用户无响应、用户主动取消与后台恢复。两者均说明运行时需要分开记录这些状态，未改变 Books 的现有设计判断，无书稿写入。补窗独立复核通过；混元历史目录仍隔离，不用作覆盖或零命中证据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [旧官方 RSS](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260705/SUP_OPENAI_RSS_20261106.raw)按原 pubDate 换算，到窗前最后 06-30、窗后最早 07-07；[API 日志](https://developers.openai.com/api/docs/changelog)核 06-24→07-06，[Codex 公告](https://developers.openai.com/codex/changelog)与官方 npm 版本切片查漏 | 已检查 | 无 |
| SRC-ANTHROPIC | 旧 [Research](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260705/SUP_ANTHROPIC_20261106.raw)、[News](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260705/SUP_ANTHROPIC_NEWS_20261106.raw)中目标日邻近日期，Platform 07-02→07-08；Claude Code 核 v2.1.200/201 及相邻 v2.1.202 日期 | 已检查 | 1 个家族；v2.1.200 的工件与发布说明日期分开 |
| SRC-GOOGLE-AI | DeepMind News/Research 窄日期补检；[Google Research 07 月](https://research.google/blog/2026/07/)最早 07-07，[Gemini API 日志](https://ai.google.dev/gemini-api/docs/changelog)06-30→07-06，[Gemini CLI 07-04 nightly](https://github.com/google-gemini/gemini-cli/releases/tag/v0.51.0-nightly.20260704.gf7af4e518)比对前一日只有重打包 release commit | 已检查 | 无入选 |
| SRC-META-AI | [AI Research](https://ai.meta.com/research/)与[博客第 12 页](https://ai.meta.com/blog/?page=12)核 06-29→07-07/07-09；官方论文入口用模型、训练、多模态主题补检目标日 | 已检查 | 无入选 |
| SRC-QWEN | [旧博客](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260705/SUP_QWEN_20261106.raw)与 qwen.ai 动态入口；以[官方模型上架记录](https://help.aliyun.com/zh/model-studio/newly-released-models)和 Qwen Code v0.19.5→0.19.6→两枚 nightly 定点收束 | 已检查 | 1 个家族；旧博客停止更新、迁移页无可读列表，不凭此推零 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)核 06-24 V4 正文入口；[API 日志](https://api-docs.deepseek.com/updates/)邻近 04-24 与 07-31，明确晚于窗口的兼容记录不移入 | 已检查 | 无入选 |
| SRC-MOONSHOT | [旧 Platform Blog](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260705/SUP_MOONSHOT_20261106.raw)最晚条目停在 2025；[Kimi Code 官方更新](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)以 07-02 v0.22.0、07-06 v0.23.0 夹住本窗，K2.7 Code 06-12 | 已检查 | 无入选；不是按旧博客停止日期断定没有项目 |
| SRC-TENCENT-HUNYUAN | 只检视[已获本地 research 页面](../_sources/daily-20260705/SUP_HUNYUAN_20261106.raw)：标题/静态壳，无日期目录或论文条目；[旧 R3](../_sources/daily-20260705/REVIEW_20261106.md) 的入口停止约束继续保留 | 受阻 | 07-04 历史目录/具名原件不可从合法既有材料恢复；见 §5 |
| SRC-ZAI | [官网 Research](https://www.zhipuai.cn/zh/research)与本地原页查目标日期；[模型 release notes](https://docs.z.ai/release-notes/new-released)核 06-16 GLM-5.2→08-18 GLM-5.3，并核百炼的 07-07 GLM-5.2-US 区域上架 | 已检查 | 无入选 |
| SRC-BYTEDANCE-SEED | [Research/Blog](https://seed.bytedance.com/en/research/)和[已保存论文目录](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260705/SUP_SEED_20261106.raw)早七月切片，核 06-30→07-01→07-06；EdgeBench 只作已在相邻日隔离过的时间边界线索，非本窗重复候选 | 已检查 | 无本窗入选；不重启相邻日报 |
| SRC-BAIDU-ERNIE | [Technical Blog](https://ernie.baidu.com/research/)及其 [旧入口原件](../_sources/daily-20260705/SUP_ERNIE_20261106.raw)核 ERNIE 5.1 与目标日；[ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)及 FastDeploy 具名变更补检 | 已检查 | 无入选 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)和[旧原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260705/SUP_MIMO_20261106.raw)，核 06-29 MOPD 与目标日论文/版本线索；MiMo、MiMo-Code 官方 GitHub 定点补检 | 已检查 | 无入选 |
| SRC-MINIMAX | [Research/Blog](https://www.minimax.io/blog)核 06-09 MaxProof→07-31 H3；[Agent 技术页](https://code.minimax.io/docs/techblog)按日期、MiniMax-AI 工件按目标期具名补检 | 已检查 | 无入选 |
| SRC-ARXIV | [官方 2026 Holidays 及公告过程](https://info.arxiv.org/help/availability.html#2026-holidays)、有效登记/创建查询、官方分类列表停止界与六条旧提交身份交叉校验；覆盖模型、训练、多模态、GPU 推理/系统及 Agent 相关分类 | 已检查 | 无常规批次或已证实的实质例外；月份列表不作整月逐项队列 |

[补窗证据与停止范围](../_sources/daily-20260705/SUPPLEMENT_20261121.md)。未扫描每周源；没有触发独立按需源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen Code v0.19.6 与同日 nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.19.6) | 2026-07-04 | 为可挂死单个 session 的调用加入可选的单次执行截止与有类型结果，使等待上界、取消意图与 effect 回执可分别判断；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md#retryidempotency-与-exactly-once-幻觉) |
| [Claude Code v2.1.200 / v2.1.201 发布说明](https://github.com/anthropics/claude-code/releases/tag/v2.1.200) | 2026-07-04 | 默认不再因用户沉默继续任务、避免取消轮次在后台复启后重跑，并收紧 Sonnet 5 的中途提醒角色契约；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#human-in-the-loop)；模型适配事实仅留报告 |

## 4. 证据与知识整合

原小时窗有效记录（仅对应原报告）：

无候选。前后日材料均按真实首次公开窗口归属，没有重复评分。

### [Qwen Code v0.19.6 与同日 nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.19.6)

[精确版本调度器](https://github.com/QwenLM/qwen-code/blob/v0.19.6/packages/core/src/core/coreToolScheduler.ts#L3410-L3522)默认关闭单工具执行超时；显式开启后，单次调用派生取消信号并承接父取消，截止到达则发出取消、让本地等待以 `EXECUTION_TIMEOUT` 结束，再清理定时器及监听。即使工具忽略取消信号，调度器也不继续等它；工具可能仍在运行，超时结果不证明远端线程已退出、外部写入未提交，或可以安全重试。这不是同一 release 中的模型 stream idle timeout。[测试](https://github.com/QwenLM/qwen-code/blob/v0.19.6/packages/core/src/core/coreToolScheduler.test.ts#L841-L900)针对观察到取消后才 settle 的 mock，断言调用收到信号且调度器保留 typed error；未运行测试，官方 [PR](https://github.com/QwenLM/qwen-code/pull/6136)未验证容器/MCP 超时，不对跨进程和远端 effect 外推。缩短被卡住的调度等待代价是提前返回、遗留后台 work 和 effect 对账成本。

[同日 nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.19.6-nightly.20260704.5dc2e1501)扩充状态诊断字段：把已有健康探针的活动计数、上次活动和 idle 时长投影至 daemon status，不新增作业完成权威；其余列出的仓库自动化 gate/工作区维护是实现修补，不另立家族或将其当作 Agent 安全证据。可配置委派深度是该版本事实，不证明某深度更可靠。

Ch78 [Retry、Idempotency 与 Exactly-once 幻觉](../../../../books/part-07-agent/78-tool-calling.md#retryidempotency-与-exactly-once-幻觉)已明确超时后保留 `unknown/in-flight`、以稳定 operation identity 和权威状态对账，[失败反馈](../../../../books/part-07-agent/78-tool-calling.md#失败反馈是-retry-state不是普通文本)已要求有类型错误而非盲重试；同一取消机制在 [Ch81 的作用域示例](../../../../books/part-07-agent/81-workflow.md#cancellation-必须由-scope-owner-发出)也已经区分每次调用的取消与父作用域取消。本次新增的是一个发布版本的可读实现与边界例证，不改书。

### [Claude Code v2.1.200 / v2.1.201 发布说明](https://github.com/anthropics/claude-code/releases/tag/v2.1.200)

v2.1.200 的官方发布说明记录 `AskUserQuestion` 默认不再因等待超时自动继续，仍可选择闲置超时；同一公告修正后台 stall 后复起时重跑已被用户取消的轮次。前者改变澄清默认路径，后者区分基础设施恢复与用户的终止决定。等待会增加交互延迟，超时回退若受允许仍需了解未答问题影响，不能把未答当批准。把默认权限模式显示为 Manual 并接受兼容别名只是命名/兼容变化，不据此声称新的权限保障。[v2.1.201](https://github.com/anthropics/claude-code/releases/tag/v2.1.201) 的说明只支持 Sonnet 5 会话不再用中途 system role 承载 harness 提醒；替代角色、指令优先级及其他模型行为没有披露，不外推。v2.1.200 的 npm 工件是 07-03 BJT，不按 07-04 公告日期重记；v2.1.201 工件与公告均在补窗。这里只核官方发布事实和受影响控制点，未检源码、故障复现或性能实验。

Ch81 [Human-in-the-Loop](../../../../books/part-07-agent/81-workflow.md#human-in-the-loop)已要求无响应不是批准，并将澄清、批准与结果验证分开；[Resume](../../../../books/part-07-agent/81-workflow.md#resume-的语义必须比有-checkpoint更具体)已明确不以基础设施中断的自动策略重跑用户主动取消的操作。发布本身不证明所有后台恢复都满足这套合同，Sonnet 5 变更也不足以改写通用的消息角色/授权语义；不改书。

## 5. 缺口与下一步

本窗普通可执行待办：无。

- **终态保留项不用于正面证据、Books 或无遗漏断言：** [混元 Research](https://hunyuan.tencent.com/research) 07-04 的历史列表不可从合法既有保存件恢复。旧会话明确停止，本轮未重开或改道；并不据此判断混元材料违规。定点重开条件是获得可合法使用的带日期、标题、原始材料身份的历史目录或确切单条公开记录；不再尝试该会话、切换访问途径或委派。
- 窗外仅作边界留痕：PrismML Bonsai 27B 的[首方发布声明](https://prismml.com/news/prismml-releases-bonsai-27b)为 07-14，而非补检索引写的 07-04；不挪入本窗。EdgeBench 的目录、项目与博客日期差异由 [07-07](../07/README.md#5-缺口与下一步)与 [07-08](../08/README.md#5-缺口与下一步)现有隔离记录处理，本轮未复扫或替它决定首次公开日。

## 6. 复核

复核者：root（2026-11-21，非作者）
结论：通过

独核 14 个日源的实际查询、早期归属和两家族的精确时戳与已保存证据。再查 DataCite 合法区间零登记、1,283 条相邻正对照与 arXiv 假日规则；检查 Qwen 调度器的定时结算不等同于工具停止、Claude 的工件与发布说明分账及已有语义覆盖。窄查 Gemini nightly、区域上线与 PrismML 代表性排除；明确保留混元目录缺口不认证该源。旧小时窗及有效证据不改；V3 与限定 `git diff --check` 通过。见[实际终审记录](../_sources/daily-20260705/REVIEW_20261106.md#r4-补窗日级终审)；[历史原报告](../_sources/daily-20260705/baseline-before-supplement-20261106.md#6-复核)仅适用于旧窗。
