# 2026-11-13 Daily 独立复核

复核者：`/root/nov13_reader`（非报告及 Books 作者）。唯一写入范围为本文件；报告窗口为 2026-11-12 北京时间自然日。按当前 AGENTS、研究合同、Report 合同 V3、来源使用说明/每日组/arXiv 主题与 ROADMAP 执行。未 stage、commit、push；不重试或改道既有 Hunyuan CUA Stop。

## R1：首批准入与日期口径校准

状态：首批校准部分通过；本节不表示全日覆盖、候选证据、Books 或日级验收完成。

### 实际检查

- 独立读取 [arXiv availability](https://info.arxiv.org/help/availability.html) 的公告表、deferred mailings 与 2026 Holidays；明确列有 Wednesday 2026-11-11。独立读取 [cs.CL new](https://arxiv.org/list/cs.CL/new) header 为 Wednesday, 11 November 2026。公告按美东时间，Nov11 晚间对应 Nov12 北京日；假日日程和实测列表共同支持本窗无常规公告的限定判断，不把列表未更新单独当零命中证据。其余主题头待作者落盘后抽核，不搬移旧列表，不重开旧日材料。独立站点更早正文的具名线索仍按真实公开日期处理。
- 独立直取并完整读取 [Introducing Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) article；页面明确 Nov 12, 2026。原文列同会话动态切换 Carbon/Hydrogen 的 Orchestrator、coordinator/worker/verifier 的角色分工，以及四种 thinking levels。5 分（1+2+2）准入可成立：单模型端到端与分层执行的资源/质量选择 → 公开的动态模型分工及带条件的比较 → 重估什么任务需要持续使用 frontier 模型。不是把模型名、价目或排行榜当机制贡献。标准审阅足够；不宣称路由算法、训练机制或普遍性能规律已公开。模型卡与 TB4.0 评价限制仍待证据层复核。
- 独立读取 [Kimi Code releases API，per_page=5](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=5) 的完整返回。正式 `@moonshot-ai/kimi-code@2.6.0` published_at=`2026-11-12T09:56:17Z`；同日 canary d729f91=`2026-11-12T03:48:45Z`。正式发布与 canary 不重复计家族；事件贡献需扣除已经公开的同一变化，不把版本号当准入依据。

### 具名修正

正式 2.6.0 body 中 #4757（启动时加载 deny/ask/allow）与 #4550（持久化并应用用户/项目 permission rules）已经列于 Nov11T05:38:42Z 的 `2.6.0-canary.20261111052659-f26481d`。这两项不属于 Nov12 首次公开增量；不得依正式日期将其搬进本窗新机制，亦不因含安全修正标签自动给整个 release 深审。可保留为正式发布背景，若存在前日有效审阅则复用，否则只留真实归属的定点恢复线索。

拟以 #4839（session 创建时绑定 profile/model/thinking）、#4848（多 app 并发恢复同一 session 的重复执行）、#4663（turn/item 流式协议与旧端点移除）支持本窗贡献，具有改变会话生命周期、重复执行与兼容性判断的潜力，不是纯 UI/版本噪声；但须核其最早公开事件后固定准入命题和评分。初拟 6 分（2+2+2）不是全 release 深审授权：仅有具体兼容/安全变化的域深入，其余最多标准必要审阅。不把 #4822 的前日 compaction 审阅重计。

### 排除样本与未检查范围

作者提交的 Meta Intelligent Delivery（Nov11）、Google AlphaProofCode（Nov10）、Seed 旧日前三论文，不搬日期的理由符合合同；Meta 清洁制造与暂缓的 AI for Science 范围理由也合理。但本轮尚未收到这些排除项的当日原始记录/完整题摘，未将其计作已独立抽检。未检查宽列表中的全部条目，也不将宽列表转成逐项队列。后续按来源、主题、排除理由抽样；具名日期错误只重开受影响集合。

## 待下一层

等待当日原始来源记录、Kimi 精确事件差额与必要证据、Hydrogen model card 相关原文和 Books PRE；未验收实际 Books 写入或最终 README。

## R2：Hydrogen 标准证据层

独立以 bundled Python 的 pypdf/BytesIO 读取 [model card 原件](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Hydrogen-Model-Card.pdf) 的相关完整页。页码以下均为卡内印刷页码（封面不计；p1 为 PDF 物理第 2 页）。

- p1：输入输出合计统一窗口最多 1M；默认同步输出上限 64K，background long decode 可至 1M。不能把 blog 的“1M input / 1M output”抄成同时可用的独立窗口。Hydrogen adapted from Carbon，架构细节转引 Carbon card；本轮不主张新架构或训练机制，故不为此扩读另一模型家族。
- p5：明确 hallucination、偶发 slowness/timeout、更高 thinking level 可能消耗更多 token；知识截止 March2026。四档 thinking 是公开可选资源旋钮，不证明每档在任意任务上的质量/成本单调保证。
- p6–7：完整 Safety & Security Report 为 coming soon；现有表是内部自动评价，不是 human evaluation/red teaming。unjustified refusals 相比 3.8 Flash 增加 5.57pp；评价集改进后不可与旧 model card 直接比较。不可选择性抄录 blog 安全提升数字后给通用安全保证。
- p8：targeted CBRN/cyber 评价未达 CCL，但达到 CCL alert thresholds；部分其他判断 carry forward。只能归属作者在其框架下的定点判断，不能扩成全部风险已独立排除。

标准层结论：**通过，限公开执行分工/资源旋钮及其局限**。blog 的 TB4.0 近 Carbon 成功率、平均 quota -24%/time -19% 是厂商特定测量，未披露在本轮材料中的硬件、精度、长度、并发/SLO、完整 evaluator、router决策与统计不确定性不得补造；quota 不等于端到端成本。它可说明该作者比较中的取舍，不支撑跨模型、部署配置或生产负载普适胜出。没有代码或完整安全附件不阻塞上述窄命题，但不声称实现核验、复现或生产就绪。本层不自动改变 Books；等待具体 PRE 后判断现有正文差异。

## R3：Kimi #4848 必要证据、两项 Books PRE

### 事件及窄命题

固定采用正式 2.6.0 的恢复执行排序修正，不把前日/更早公开的组件打包成新机制。独立读取 [PR4848 元数据及完整 body](https://api.github.com/repos/MoonshotAI/kimi-code/pulls/4848)：created_at=`2026-11-11T14:37:36Z`、merged_at=`2026-11-12T03:59:07Z`、merge=`9ae2757d0385ca255ce3ca4bfd2babe6d31b0539`；Nov12 正式发布事件由 R1 releases 原件确认。PR 首公开在 Nov11；本窗是固定修复的合并/正式发行，非论文或该机制首次公开。

#4663 已有 Nov07 报告和 Ch84 turn/item 实际承载，#4757 属 Nov10 报告有效结果；#4839/#4832 的 Nov12 canary 只是已经公开变化的发行。不重计这些内容，不因发行变更多而保留最初的多域准入。#4848 保持 2+2+2=6：晚写入 guard 只能阻止落盘 → 恢复初始化在已有 run gate 下先取得 operation lease → 恢复执行资格必须早于会启动工作的重建步骤。具体安全/正确性变化仅此域深入。

### 实际源检查与边界

独立读取 [PR4848 全部 8 个文件 patch](https://api.github.com/repos/MoonshotAI/kimi-code/pulls/4848/files?per_page=100)。

- `rpc-events.test.ts` 对 occupied 初始化检查 Loop 未创建、completion 未创建、无通知、无 LLM call、无持久 `turn.prompt`；释放占用后连续两次 start 只恢复一次 completion 和通知 turn。`sessionRunGate.test.ts` 检查直接 hold 可到 idle 释放，而 operation lease 跨 idle timer 持有至显式 release。undo 测试保留原 begin，并经 reset acquire。
- 实现不是仅 PR prose 所写的提前 `begin()`：`initializeLoop()` 在 drain/snapshot/reconcile/restoreTaskCompletions/createLoop 之前调用 `runGate.acquire()`，try/finally 在完成后 release；`resetLoop()` 同样用 lease 包住 reset 与相关 await。`SessionRunGateService.acquire()` 调用现有 begin 后取得 `sessionLocks.lease(sessionId)`，没有新增第二套恢复锁队列。
- PR 作者报告 focused 96/96、单独跑失败文件160/160、typecheck/build/targeted lint 通过；同一 body 明确 full concurrent suite 17,422 passed / 3 failed / 30 skipped，未全绿。这里是作者验证故事和静态测试/实现审阅，不是本项目执行结果；不授跨进程任意 crash、外部工具 effect exactly-once 或全系统恢复完备性。

### AGENT-PLATFORM PRE

已读取项目背景/学习理念/写作指南，并实际比较 Ch84 的开头、typed Session/replay、Resume transition、长任务恢复整个相关局部及直接两侧，另读 Ch83 交接。既有 Resume 对外部状态对账、typed Session 不重放 effects、append-before-fold 与 log provenance 均继续有效；它们没有具体解释：恢复构造可以先启动通知 turn/模型调用，晚拒写仍无法阻止重复启动。这是现有 owner 下的窄排序缺口，不是为新论文另造章或把旧设计写错。

作者拟在“长任务恢复”首段之后插入两段：先说明纯数据重建时晚 writer guard 的适用条件，再说明可执行 Loop 恢复必须前置 lease；后以固定 #4848 说明现有 run gate 的 acquire/finally、保留第二道 append guard、互斥成本与外部 effects 边界。**PRE 通过，附两处必要收窄**：

1. 将“busy 会话应释放原锁后显式重试”写成“由原 owner 正常释放占用或排除 stale session 后显式重试”，不暗示恢复者有权强解另一个 owner 的锁。
2. 将“互斥、等待”写成“互斥、占用失败后的重试与 lease 清理”；该 acquire 不引入排队等待实现。

仅此两段与精确来源末注；实际写入仍需 POST。保持 Draft，不扩大 Ch78/81，未知外部结果只交回其现有对账 owner。

### Hydrogen Books 判断

已实际读 Ch82 “Device–Cloud 协同是逐步路由”及 “Equal-budget Pareto Admission”和直接上下文：正文已经解释逐步按状态/预算路由、固定路径 fallback 及同预算质量—成本比较。Hydrogen 的公开产品分工与有限厂商测量可以仅报告；未披露 router 算法，不把这称为具体 Hydrogen 算法已被 Books 完整覆盖，也不以缺少算法/代码倒推排除它的有限贡献。**仅报告决定通过，无 Books 写入需求。**

## R4：Kimi 实际 Books POST

**通过。** 作者真实保存后，独立读取 Ch84“长任务恢复依赖 Event Log”从前节收尾、首段、新增完整两段到 log provenance、normalized trace 与 append-before-fold 的完整直接邻接，并读取自身末尾来源注及 unstaged diff。实际差额只为两自然段与精确末注，R3 两处收窄均已落实：原 owner 正常释放或排除 stale，而非恢复者强解锁；占用失败后重试，而非新排队机制。固定 commit 与 Nov11 PR/Nov12发行事件分清，未把静态测试、局部通知恢复或作者全 suite 非绿写成外部 exactly-once/生产安全。Ch78/81 的目标标题实际存在。Draft、旧来源与旧正文保持；不以本项 POST 预签日级。

## R5：来源记录与分层抽检（进行中）

读取作者当日 `NOTES.md` 的14个每日来源、实际分页/停止及外部保留项说明；没有将 arXiv 旧625条或机构全年目录转成逐项队列。独立重取 CV/DC/MA 三个 new 头，均为 Wednesday, 11 November 2026，结合 R1 的 CL/假日原件核过 4/12 主题头；其余8头没有独立重取，不称全量二次验证。独立重取 Qwen 唯一公开 retrieval 响应，确认 success、40条、data 仅 articles 无总数/next cursor；检查全部40条双日期，最新Sep20，字段冲突条目均远离本窗，未扩查旧正文。限定当前暴露40条而非全站完整的表述成立。

代表排除层：独立读取 Meta 清洁制造完整原文，内容是低碳水泥/钢铁、物流与塑料的长期采购和EAC，`datePublished=2026-11-12T12:00:07+00:00`；范围前排除成立，不因包含AI/data center字样就入选。Kimi 旧事件去重与 UI/剪贴板/动画等局部项的分流，已在 R1/R3 全 release body 及必要变化中检查，不为局部版本噪声制造 Books 缺口。

**具名未闭日期问题：** Meta Intelligent Delivery 原文可见日签 Nov11，但相同原文 JSON-LD 明列 `datePublished=2026-11-11T17:00:38+00:00`，换算为北京时间 Nov12。已通知作者定点解释/处理，不能只称第三方索引误记后忽略官方带时区字段。此项不撤销 R4 或其他已过证据层；它只重开该项日期与必要贡献判断，日级尚不通过。Seed 首项普通待核与 Kimi bullet 计数待作者同步真实后到结果；不由 reviewer 更改其他文件。

## R6：Meta 具名日期纠偏后的范围校准

作者接受带时区原始 `datePublished` 先换算北京时间所属自然日，再比较日期；不是在自然日内加设9:00等时刻筛选。Meta Intelligent Delivery 因而属于本窗 Nov12 公开事件。原先“原文Nov11/第三方Nov12”的日期排除理由撤销，统计与报告须同步，未变化的 R2–4 复用。

独立完整读取该原文的 Goal、Resource Core Model、Allocation Mechanisms、Optimization Loop 与 Next Frontiers 核心。**范围前排除通过，不评分**，但理由不是“广告”标题或没有 LLM 字样：已公开实际增量是广告 request utility、候选漏斗与 region/SKU/host 的多层资源分配。6B sparse/20M dense 模型用于预测广告请求的 outcome/compute/latency，未给出可改变 foundation model 训练或 LLM token/KV/生成服务取舍的具体新机制/证据。GPU fixed blocks、throughput/batching/memory levers 在 Next Frontiers 被明确写作尚在理解并构建的下一压力，不能把它当已实施的 LLM-serving 方案。Agent 读 code/docs/实验日志、提候选并跑实验、最后 human approve，也未披露足以改写本项目执行或可靠性判断的独立机制。保留具体范围理由不等否定其生产价值，不以通用系统类比越过主线边界。

本项关闭只影响日期/入口计数与排除理由；不强行提高候选数，不重开 Books。等待作者完成同类受影响 metadata 核查、计数及 README 后验收日级。

## R7：Hydrogen 同类日期纠正

独立直取同一公告 HTML，实际字段为 JSON-LD `datePublished="2026-11-12T18:00:00+00:00"`，`meta name="published_time"` 同值；仅日期的 `article:published_time` 是 `2026-11-12`。北京时间自然日应为 **Nov13**，不属于当前 Nov12 窗。作者并行定点核到相同原件，已接受纠正。

**当前处置取代 R1/R2/R3 的本窗准入和仅报告口径：** Hydrogen 移出当前候选、评分、审阅完成和 Books 处置计数；已读 R2 技术证据仅保留为真实归属 2026-11-14 Daily（窗口 Nov13）的定点恢复线索，不创建/启动明日报告，不称该日已审验收。当前是新建 draft 的日期纠偏，不是搬迁已有有效候选或重跑旧日。R2 的机制/反证阅读仍可复用，但不能替日期门。

Meta 清洁制造带时区 Nov12T12:00:07Z 换算仍为北京Nov12，R5范围关闭有效；Kimi 两次发行换算均仍北京Nov12，R3/R4不变。因此当前已确认本窗4个入口事件=Kimi2发行+Meta2材料，去重3家族，1候选、2范围前排除；不能继续报告2候选或Hydrogen本日仅报告完成。Google未闭日级来源不因这一纠偏变成零命中。最终记录与计数等待作者落盘同步。

## R8：日级终稿语义验收

**DAY 通过；完成字段的实际 FINAL 读回尚待作者保存。** 独立完整读取纠正后的 README 六部分及 NOTES 全文，复用未变化的 R1/R3/R4/R6/R7 有效层，不重读全部附件或扩大其他日期。

本窗日期、4入口事件/3家族/1候选/2范围排除、6分具体恢复域的深入证据、唯一 AGENT-PLATFORM 实际写入与 R4 POST 均相互一致。Hydrogen 只列§5窗外 Nov14恢复线索，没有留在候选/评分/本窗Books完成数；Meta 两项在本窗按实际内容排除。原始记录保留分页/停止和必要入口，宽列表只核公告头不成为队列。Qwen 已检查仅限定实际40条公开响应，既不漏 advertised cursor，也不授未暴露渠道完整性。

额外独立抽核 [Seedream5.5 原文](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5) 的 Date 为2026-11-09，未见带时区精确字段，目录无日期的普通定点待办已真实关闭，不在本日展开方法。其余机构旧日/明确范围排除按 R5 所述样本与作者实际停止记录复核，未二次全量读全部排除或所有机构正文；本次没有已发现的共同错误理由尚未扩查。

Google Pubs、Meta Research、Hunyuan 与 MiMo9 routes 均明确隔离为外部保留项：不支撑候选、Books、正面覆盖或“无遗漏”，有对应恢复条件，未将普通未做改称外部终态。没有未处理的可执行研究/Books工作；剩余仅作者将头部/§1/§5/§6同步为真实完成与实时时间，随后读回其保存结果。年度暂停与不启动Weekly/明日报告边界保持。

机器检查：本 reviewer 实际运行 `python3 scripts/validate_research.py --report papers/2026/11/13/README.md`，exit0，1份V3通过；实际 Ch84 `git diff --check` exit0，unstaged范围仅Ch84的两段/来源注。作者报告 README/NOTES/REVIEW 共8本地链接与anchors无缺、围栏/表结构正常，untracked no-index check空输出（exit1仅为有差异）；这些是结构证据，不替代上述语义判断。完成字段保存后仍检查最终状态一致性，不重跑已过原源或POST。

## R9：实际 FINAL 读回

**最终验收通过，2026-11-13 Daily 完成。** 作者保存后独立实际读回 README 全文：完成头、检查时间 `2026-11-13T09:36:15+08:00`、§1的4事件/3家族/2排除/1候选及1实际整合、§5普通工作无与明确隔离的外部项、§6通过及 R4/R8 依赖均一致。Hydrogen 仍只为北京Nov13的窗外恢复线索，未混回本窗计数；无新证据或正文变化需要重开技术层。

最终实际重跑 V3 exit0；状态读回为 Ch84 `MM`（原 staged 保持，新增仅 unstaged 窄差额）、本日 README 与 sources 新文件未跟踪。未执行 stage/commit/push，未碰暂停的其他日期、Weekly 或 Hunyuan Stop。R9 只确认真实保存结果，不将外部保留项改称 Coverage/Evidence 通过，也不证明作者性能/安全结论已复现。本 reviewer 到此结束本日任务。
