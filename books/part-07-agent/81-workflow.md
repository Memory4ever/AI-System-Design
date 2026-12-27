# 第81章 Workflow

**Knowledge Tree:** Part VII Agent：从回答问题到执行任务
**Stable Knowledge Node ID:** `AGENT-WORKFLOW`
**Legacy Chapter:** Ch77
**Status:** 本版定稿

**Roadmap Intent:** 把模型能力嵌入稳定、可控的业务流程。

## 本章要回答的问题

[上一章 Reflection](80-reflection.md) 把反馈变成有界修正：发现失败、提出诊断、选择是否修改，并不意味着修改已经被合法执行。本章接过的是这个执行缺口。只要任务跨越进程生命周期、人工等待或外部副作用，系统就必须在模型之外回答：当前究竟做到了哪里，谁能推进，失败后能否继续，以及什么证据足以结束。

为什么 Agent loop 进入生产后需要 Workflow，而不是一个 `while` 循环？哪些决策可以交给模型，哪些状态转移必须由 deterministic runtime 管理？进程崩溃后如何避免重复副作用？

本章的核心判断是：**Workflow 是 Agent 的 durable control plane。它持久化状态和事件，强制 policy、budget、retry、approval 与 compensation；模型在被授权的节点内提出内容或分支，不拥有整个流程的事实状态。**

## 一个循环为什么不够

把 T-42 的更新放进工作流，先看最短路径：如果用户只要一份不落库的草稿，失败后丢弃重来即可，一个循环成本最低。真正改变约束的是正式写入：进程可能在工单系统接受请求后、收到响应前崩溃，重启时内存里的 `done=False` 既不能证明未写入，也不能批准再写一次。“检查配置、提出修改、经批准发布、核对线上版本”是同一类问题在发布场景中的例子。Workflow 的价值是把这些跨故障仍需成立的事实与权力放在模型之外。

```text
while not done:
    ask_model()
    call_tool()
```

这段逻辑隐藏了：

- `done` 由谁证明；
- 进程崩溃从哪里恢复；
- tool timeout 是否已经产生副作用；
- 用户取消如何传播；
- approval 在哪个版本的 action 上生效；
- plan/context/memory 如何版本化；
- step/budget 何时耗尽。

长期任务需要 event/state persistence，而不是依赖进程内变量。

沿用上一章复核过的草稿：服务 A 的处置说明已经从旧条款的 10 秒改为 30 秒。下面假设工单当前为第 7 版，获准的变更只有这段说明和出处，不包括关单。先沿[已记录的决定](#durable-execution-与-replay)、[工单的实际提交](#retryidempotency-与-compensation)、[取消](#cancellation-必须由-scope-owner-发出)和[验收](#recovery-与-verification-必须产生不同-artifact)走完这一单。只有当它出现并发修改、跨轮接续或多个待比较方案时，才需要后面的执行图、分支与搜索机制。

## State Machine 是基本模型

状态机先描述业务事实，而非模型正在“想什么”。`Planned` 表示存在可回查的计划版本，`AwaitingApproval` 表示策略要求对这项变更审批、而对应批准尚未取得，`Verifying` 表示动作结果仍待核验；只有成功所需的证据到齐，才能进入 `Succeeded`。图中箭头是允许的转移，不意味着每个任务必须经过所有状态，也不意味着失败后总能回滚。


```text
Created
→ ContextReady
→ Planned
→ AwaitingApproval
→ Executing
→ Verifying
→ Succeeded | Failed | Compensating | Cancelled
```

例如，批准事件指向 T-42 的第 7 版和草稿摘要值。运行时仅在等待这份批准、批准人有权且两项身份仍匹配时推进；重复收到同一事件，就读回原处理结果。若等待期间工单到了第 8 版，则需回读变更并重验草稿，不能直接把批准记录里的 7 改成 8。检查与推进还得针对同一个工作流版本，否则两名恢复者都能读到“等待批准”，各自安排一次写入。单写者可以串行处理；有多个写者时，可令状态更新以旧版本仍是当前版本为条件，失败者重读。

每个 transition 应由事件和 precondition 触发，并记录：

```text
workflow_id / version
current state
input/output artifact references
actor/principal
policy snapshot
attempt and idempotency key
timestamp
decision evidence
```

<a id="deterministic-spine-agentic-nodes"></a>

## Deterministic Spine，Agentic Nodes

把当前权威状态记为 \(s_t\)，已记录事件记为 \(e_t\)，流程版本记为 \(v\)，则确定控制层的职责可以写成 \(s_{t+1}=\delta_v(s_t,e_t)\)：事件经过身份、前置条件与权限检查后，才由转移函数推进状态。模型输出可以成为事件载荷，但不能自行定义 \(\delta_v\) 或声称事件已经发生。这里“确定”指同一版本与同一已记录输入产生同一控制决定，不是声称模型、网络或世界本身确定。

以配置发布为例，几个字段有不同职责，不能合成一个“成功”位：

| 对象 | 保存的事实 | 不因此取得的资格 |
| --- | --- | --- |
| 修改候选 `patch@7` | 模型提出了什么 | 可以发布 |
| 批准记录 | 某人批准了哪个 digest | 批准后来改过的 `patch@8` |
| 发布 attempt | 哪次调用携带哪个幂等键 | 远端已经生效 |
| 发布 receipt 与查询证据 | 返回状态及线上实际版本 | 未检查性质也都正确 |

因此最小 workflow 不必一开始就拥有复杂分布式事务；单 writer 的状态记录、版本检查和明确失败出口可以足够。后面更强的分支只有在并发、外部状态或恢复要求出现时才需要。

适合 deterministic 的部分：

- identity、authorization、budgets；
- required gates；
- retry/backoff/timeouts；
- state transitions；
- side-effect records；
- cancellation/compensation；
- terminal success criteria。

适合 model-driven 的部分：

- interpreting ambiguous intent；
- drafting content；
- proposing plans/tool arguments；
- ranking alternatives；
- diagnosing unstructured failure。

这种组合既保留模型灵活性，又让业务不变量可测试。

在发布例中，模型可以判断配置差异是否可疑、提出修补方案；runtime 决定当前主体能否修改目标、是否必须审批以及是否还有预算。把判断交给模型不等于把执行权一起交给它。固定脚本在步骤明确时仍更便宜；agentic node 的价值在语义不确定处，而不是替每个确定分支再调用一次模型。


## Durable Execution 与 Replay

状态机定义“怎样走”，持久执行回答“进程消失后凭什么知道已经走过”。最简单的做法是为外部活动保存输入身份、attempt 与结果，让恢复从已记录历史重建控制状态。它增加日志和版本治理成本，但避免以新一次模型采样去猜旧执行的结果。

Workflow engine 常通过 event history 重建状态。Replay 要求 orchestration decision 尽量 deterministic；模型 call、当前时间、随机数和 tool result 应记录为 activities/events，而不是重放时重新调用。

否则恢复会产生不同 plan 或重复 action。模型输出本身是 artifact，必须绑定 model/prompt/context/tool versions。

以审批会过期的状态转移为例，重放昨日的批准事件要用昨日留下的审批时间、规则和检查结果。改用今天的时钟，原本合法的派发就可能从重建的历史里消失。反过来，恢复后若要发起一次新调用，必须用现在的授权、时效和剩余预算判断能不能发。昨天为何允许和今天是否仍然允许，分别对应读取旧事件和产生新事件。

恢复同一次运行要读回原来的随机结果；发起一次新试验却不一定想复用它。同样的 prompt 连续抽两次供投票时，若只用请求内容作缓存键，两票可能来自同一抽样；而比较两套流程时，又可能希望二者使用同一批随机测试输入，以减少不相干的波动。[Copula 的受限分支](https://arxiv.org/html/2612.00629v1#S3)把随机样本的地址拆成 `(共享组, 请求身份, 第几次调用)`，把本次运行领取过的序号另存到持久记录。这样同一运行的重复调用可读不同样本，同组两次运行可对齐随机输入，独立重复则另开组。配对共享改变的是跨运行相关性；是否降低差值方差仍取决于相关方向，不能把同组重放的样本当独立重复计入置信区间。

单次运行保持新抽样的分布，依赖没有重复领取同一地址、下一次领取不窥看尚未读到的值；按完成先后编号就可能偏向较快返回的结果。运行恢复应重放原领取记录，而非再领取一次；工具的外部依赖或副作用也不能从缓存结果反推已重放。未声明完整输入、无法确定随机调用的领取顺序，或工具需要重新观察真实世界时，保留 fresh sampling 和原来的副作用提交门，不因有持久缓存就声称跨运行独立或外部效果恰一次。<!-- source-family:SF-2026-ARXIV-2612-00629 -->

事件已经写入日志与派生状态已经应用，是两个不同的恢复点。写入只留下不完整尾部时，恢复应定位最后一个可验证的完整记录；如果日志已有完整事件但还没应用，丢弃它会丢失已记录的工作，继续追加又可能绕过它，应先从已知应用位置重放，再接受新事件。修复与追加使用同一记录边界，日志中段损坏则停下核对，不当成末尾短写来忽略。[一项公开修复](https://github.com/MiniMax-AI/mcode-agent-table/commit/b00862bf5b2e9b3d7ff3f758516e3c1dfd75442a)支持这一局部日志合同；其作者回归不证明任意文件系统的持久化、并发写入原子性或外部工具 exactly-once。<!-- source-family:SF-2026-MINIMAX-MCODE-AGENT-TABLE-LOG-RECOVERY -->

## Retry、Idempotency 与 Compensation

这还不自动解决“工具执行了、结果没记下”的窗口：重放控制决定与重做外部动作是两回事。发布 receipt 已持久化时应读取它；receipt 缺失却可能已经生效时必须进入不确定结果处理，不能把所有失败都变成从头再跑。

例如 T-42 的工作流在派发前先持久记录稳定操作标识、确切变更与前置版本，策略要求的批准也绑定到该变更。若进程在派发后中断且没有回执，恢复先读日志，再核操作状态与工单后置条件；如果只看到相同的说明文字，仍不能确认它来自本次操作。如果暂时查不到操作，也不能排除请求稍后生效。此时记录为待对账，不创建新的写入；只有与该操作关联的证据足以支持目标及约束，控制层才记录完成。

把操作号记作 K，首次调用记作 a1。假设外发只能由持久队列驱动，执行器必须先留下领取记录才有可能发出请求。按这一约定，在哪一刻断电会改变恢复动作？

| 恢复时能确认的事实 | 先做什么 | 哪一步不能由此推出 |
| --- | --- | --- |
| K 已入队，能证明从未被领取 | 核现在的权限与工单前置版本，合格才派发 | 仅有入队记录不能算已执行 |
| a1 已领取，尚无终局回执 | 按 K 查工单系统；在途、已提交但未写回和领取后未发出都可能 | 不能仅因本地失败另起操作号 |
| K 的提交回执已持久化，进度仍是执行中 | 重放回执事件，修复进度和展示给模型的结果，再核验 | 不再调用修改接口 |

第二行最容易误判。假设服务端已经把第 7 版改成第 8 版，本地进程恰好在保存回执前崩溃。恢复者和“领取后立刻崩溃”的恢复者读到一样的本地记录，一个已经写完，另一个根本没有写。再精确的日志重放也不能从相同输入推断出两个不同的外部结果。若服务端能把 K、请求内容和变更结果与实际写入一并持久化，才有机会靠这份记录消除歧义。

如果迟到回执随后送达，先按原操作标识去重，再核工单系统的权威记录。要认定 K 按批准生效，得把它与 T-42、派发时的前置版本和实际提交版本对上，确认只按批准更新了处置说明和出处，没有关单。若能确证 K 从未提交，或查明它还改了别的字段，结果也不再未知，但应分别转入未提交处理或越界补救，不能记为成功。单有通道成功、当前文字相同，或版本仍对不上，都要保留待对账状态。

还要看验收问的是哪个时刻。变更记录证实 K 已完成 `7 → 8`，而当前工单已被另一人改为第 9 版，可以确认 K 曾经生效，却不能保证第 9 版仍满足处置要求。若任务还要求结案时内容有效，就对第 9 版另做检查；发现冲突交回业务方处理，不能重放 K 覆盖后来的修改。

在对账外部结果之前，也可能先丢失的是工作流的**接收确认**。控制面曾派发 T-42，但没记下执行端已接单；执行端又只会沿原会话回送事件。这时一律重派可能重复工作，一律拒收又使已开展的工作无法结算。[Qwen Code 的受限实现](https://github.com/QwenLM/qwen-code/pull/19233)允许同一已认证执行实例发来的首条普通事件补足接收证明：它绑定原请求，并携带尚未被确认推进的起始代次和水位。只有原请求已提交、尚无接收代次、未被阻断且没有存活的重派租约，控制面才在同一事务记录接收并移交租约，与重派方竞争同一个执行权。结束或停放标记不能替代接收证明，身份对不上也不收。这样可避免只为取回确认而再次派发，代价是持久身份、租约仲裁及迟到和并发验证；单进程或确认可靠时不必引入这条旁路。补回的是执行权记录，不是工单已写入，更不证明远端动作恰一次。<!-- source-family:SF-2026-QWEN-CODE-19233 -->

Retry 是针对同一意图的又一次尝试，不是让模型改写意图后的新候选。发布超时若只是响应丢失，换一个随机请求 ID 重试就可能发布两次；业务幂等键应绑定逻辑 effect，attempt ID 则区分传输尝试。幂等性来自目标服务或 adapter 的真实契约及去重保留期，不来自工具名，也不来自模型承诺“再试一次不会有事”。

因此，若服务承诺在有效期内对相同 K 和相同内容只执行一次、重复调用返还原结果，才可在当前授权和预算仍允许时，用新调用号 a2 携原 K 重试。去重记录已过期，就不能再靠这个承诺。仅有“版本仍为 7 才能写”的条件更新也有用：它能挡住第二次从 7 出发的修改，但一次版本冲突还可能是别人先写，不能证明 a1 成功。

Workflow 区分：

- transient infrastructure retry；
- model revision/reflection attempt；
- business rejection；
- ambiguous external outcome；
- permanent failure。

Retry policy 不能一刀切。可逆操作可以定义 compensation，但 compensation 也可能失败，不等于数据库 rollback。不可逆 action 需要更强 approval、idempotency 和 reconciliation。

Saga-like flow：

```text
reserve resource
→ create change
→ publish

failure:
  unpublish
  delete change
  release resource
```

每个补偿步骤仍需 authorization 和 audit。

补偿之所以不是 rollback，是因为中间状态可能已经被别人观察或依赖：撤销发布不能让已经收到通知的人“没收到过”。因此要同时记录原 effect、补偿 attempt 与当前后置条件；补偿失败时保留未决，而不是把流程日志改成“未发生”。没有 effect 语义的只读纯计算最容易重试，真正的外部写入最需要保守对账。

在 T-42 上，补偿同样是另一项受控写入。即使保留着第 7 版全文，直接覆盖第 9 版也会撤掉别人的工作。先核 K 的实际差异和当前字段，再请求对仍可归于 K 的部分作逆向修改；若同一字段已被改过，或旧条款已失效，就让业务方决定怎样订正。新操作有自己的批准、操作号和结果记录，原 K 的回执继续保留。

### Tool Observation Success 不等于 World Effect Commit

工具返回成功只说明调用通道或响应完成，外部世界中的写入、支付、部署或通知可能仍未提交、重复或部分生效。Durable workflow 应为 effect history 保存幂等 identity、transaction status、reconciliation evidence 与 rollback/compensation，把 observation state 和 effect state 分开推进。<!-- source-family:SF-2026-ARXIV-2609-15397 -->

这要求更多协议元数据和对账成本；黑盒工具缺少 effect semantics 时，系统不能猜测成功，应 fail closed、请求人工确认或用可验证查询恢复。形式模型与 MCP 工具调查说明接口缺口，不证明所有工具都能自动补全事务语义。

未知 effect 还可能带有尚未结算的时间尾：当前查询没有目标，不证明此前 attempt 以后不会提交；历史 dedup success 也不证明当前目标仍成立。在已知 finite initial support、transition、attempt次序与有限提交延迟模型下，可以保留所有与公开 observation 相容的 worlds，并对每个拟执行动作检查全部 worlds 及 pending tail 的每个 prefix。不能用较低概率删除仍可行的分支；缺少结算知识的 sentinel 仍应阻止认证，而不是由搜索预算猜测它不会发生。<!-- source-family:SF-2026-ARXIV-2610-41453 -->

[受限恢复规划的支持与反侧](https://arxiv.org/html/2610.41453v1)把 common safety check 与 expectimax 选优分开：node预算只限制选择深度，不能缩安全 support；只比较完整共同深度层，避免不均匀展开把未探索动作误作更差。该合同不从 capability 名称推出已知 effect model，append、replacement、compensation 与原目标也须分别核。有限逻辑任务中仍有目标达成而无法认证、初始违规和计算更贵的反侧，合成 fee 不是真实 RPC 或 SLO；模型恢复、所有查询/尝试、support维护与搜索都付费。黑盒延迟无界、模型冲突或 support 不足时，保留 unknown、停止危险 retry并转对账/人工，不由规划器给出的下一步自签副作用已安全收口。

即使工具运行在本地，模型看到结果的顺序也需要受控。只把 observation 留在本轮内存，在短任务中很简单，却会在“工具已执行、结果尚未写入会话”时留下恢复歧义。一条可恢复分支先保存带最终参数和 worker incarnation 的 intent/checkpoint，再 dispatch；结果收口后先提交 outcome/receipt，才让模型继续。若 receipt 已提交而 `tool_result` 投影尚缺，恢复应先修补投影，而不是重新执行。`not_started`、已知 failure 与 `unknown` 分别说明没有运行、已知失败和不能确认效果，不能共享一个可重试标签；unknown 应跨恢复保留阻断，直到对账或人工解除。这里增加日志提交、投影修补与保留成本；无副作用且可重算的小任务仍可保留更轻的顺序执行。<!-- source-family:SF-QWEN-CODE-0-25-1 -->

执行器已经失败或被强停，也不代表此前写出的文字没有交接价值。可以在运行期间按turn身份收集公开text events、按step分段，并在retry时丢弃该次失败段，而不等结束后再从可能已压缩的context提取最后消息。交还父任务时同时保留原failed/killed状态与明确的incomplete/unverified标记；部分内容只是一份可继续核查的handoff，不是成功summary，也不因出现在父prompt里取得事实权威。<!-- source-family:SF-2026-KIMI-CODE-2-4-0 -->

[受限实现的停止与迟到处理](https://github.com/MoonshotAI/kimi-code/pull/4430)在正常收口和force-stop间用once-write fence避免重复追加，迟到completion不能再覆盖已经交付的partial文字；这是本地任务输出的提交约束，不是外部effect的exactly-once证明。只保最近文本和截断标记会损失较早信息，旧终态任务也没有新采集的内容；collector、buffer、持久化、父context读入和独立核验都计费。身份、内容完整性或执行效果不明时，保失败终态、回查原trace或重新获取证据，不让可读的半份结果替实际完成与副作用对账签字。

取消还需要独立的物理证据：Shell leader 已退出，不证明其 process group 的其他成员已停止。Worker-owned ledger 可在调用收口前登记进程组，使 worker/child 死亡后的 host 仍有归属线索，再用活进程表与出生时间区分本组、被复用的 ID 和无法判定的组；无法证明时保留记录并隔离新准入，不猜测“已停止”。[公开实现的受限合同](https://github.com/QwenLM/qwen-code/pull/13352)仍留有 spawn→PID callback 窗口、`setsid`/double-fork 逃逸和 Windows 验证缺口，不能覆盖所有 daemon 或远端副作用。同步 staging/atomic rename 也不等于已经验证断电持久化；清理轮询、磁盘日志与隔离造成的可用性成本应计入。模型逻辑终止、结果已记账与物理进程停止因此是三道边界，不是一个完成字段。

## Human-in-the-Loop

技术上可执行，还不等于业务上已获准。继续看发布例：审批人允许的是当时看到的 diff 和目标环境；若等待期间候选、目标或风险条件变了，旧的一句“可以”无法说明批准了什么。把审批纳入状态机，目的就是让等待、失效和重新受理可以被程序检查。

Approval 是 workflow state，不是聊天中的一句“可以”。应绑定：

- exact action/tool arguments digest；
- artifact/plan version；
- approver identity and authority；
- expiration；
- policy/risk reason。

计划的人工审阅与工具权限模式还应是两项独立状态：放宽普通工具的询问策略，不应自动把未审计划变成已批准。非交互host没有人可审时，应返回明确的未批准结果并保留已有plan状态，供以后交互恢复；新会话跳过默认plan偏好，又不同于恢复已有未审plan。审阅界面未能展示也不能走成功退出分支，模型的ExitPlanMode调用只是提案，不拥有人的批准权。

[一条具体host边界](https://github.com/MoonshotAI/kimi-code/pull/4247)同时说明，plan mode不是全域只读sandbox：Write/Edit可只允许plan文件，Bash和委派工作仍跟随各自permission mode，子Agent也未必继承plan。因此不能由“主任务正在规划”推导所有后继没有side effects；涉及真实写入仍由独立tool scope、approval与effect记录控制。用户入口、主子profile、无UI恢复、取消与审批日志都需维护和回归，成本不能靠一段安全提示省去；host资格或审批身份不明时，保未批准状态与受限操作，必要时等待人处理，不把无响应解释为同意。

Action 在等待期间若发生变化，旧 approval 失效。高风险任务还可使用双人批准或职责分离。

授权身份正确，还不证明人的判断独立于 Agent。若同一证据允许多种合理的目标、估计对象或分析假设，检查答案有没有错不能识别究竟是谁决定了这些前提。[一项受限随机偏好试验](https://www.anthropic.com/research/agents-judgment-calls)在要求 Agent 诚实论证的同时随机指定其立场，仍观察到专业分析师的分析选择随之偏移；最终签字及事后自称“我的判断”因此不能单独认证独立审查。这不证明任意 Agent 都会产生同等影响：试验人为强化偏好，仅用一个模型和任务，最终政策推荐的主估计亦未显著。需要保留人的判断权时，应另记录关键判断点、采用的假设及其来源，并给人形成意见和核对替代方案的时间；这些是由反例提出的设计要求，不是已验证的缓解方案。额外审查增加人时与交互成本；无法建立独立判断时，保留明确的判断委派与责任归属或另行复核，不把形式 approval 当作认知独立性的证书。<!-- source-family:SF-ANTHROPIC-20261027-JUDGMENT-CALLS -->

真实用户交互还要求区分 `ask`、`takeover` 与 `handback`。观察到用户曾接管，只说明当时的行为事实，不自动定义以后何时应打断用户或移交控制。可靠 workflow 应把：

```text
intervention request / reason
→ current action digest and pending side effects
→ control lease and authorized operator
→ human action or correction
→ handback condition
→ environment-state reconciliation
```

保存为显式 transition。若 Agent 在等待期间继续改变页面，旧 intervention context 已失效；若 human 与 Agent 同时行动，还会产生重复 side effect。基于真实 web-agent trajectory 学习 intervention classifier 可以帮助发现何时“可能需要人”，但小样本、低 recall 或非随机 user study 只能支持 advisory signal，不能让 classifier 成为 approval authority。

对于多轮求助，还可把“AI 提供的候选集合是否遗漏正确答案”与用户是否作出正确决定分开控制。[带用户规则的多轮协作](https://arxiv.org/html/2602.17646v1)在一题内固定阈值，依据当前交互前缀构造 prediction set，题末取得真值后才更新下一题阈值；规则的前缀版本必须逐标签支配完整交互中的实际规则，误差按每题各轮 activated omission 的最大值累计。在 bounded score、该 domination 与披露的初始化/更新条件下，有限 T 的平均遗漏率上界带有随 T 衰减的初始余项，不依赖把用户固定成一个概率模型，却只约束定义好的 AI-set event。集合包含真值不保证人未被误导、会选真值或最终决策正确，set 更不能代替 exact-action approval。50 人、1000 次交互的受限视觉计数实验与全局在线阈值流不证明个人化或高风险部署效果；获得每题真值、额外评分和多轮交互有成本，低目标风险还可能把集合扩大到失去帮助价值。真值延迟/不可得、score 超出范围或规则无法被前缀支配时，停止采用该证书，保留独立核验、固定保守候选集及原 human-owned approval/handback 协议。<!-- source-family:SF-2026-ARXIV-2602-17646 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-13174:start -->
用户 correction 只有被编译为 atomic rule 与 pre-completion runtime check 才能跨 session 成为 enforcement；memory lookup 仍只是 preference evidence。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-13174:end -->

### Clarification 与 Workflow-level Speculation 都是有损 Admission

需要先分清三种门：clarification 补足“用户想做什么”，approval 决定“谁允许做”，verification 检查“结果或前提是否成立”。少问一个问题可以降低交互费用，却不能替代后两种资格。下面的提前作答与推测分支都只是预算内的候选路径；涉及真实 effect 时仍服从既有硬门。

遇到不确定需求时，始终询问是意图澄清的保守基线，却增加用户中断；始终假设最流畅，却可能在错误意图上执行。Clarification 应成为每轮读取 state history 的 admission gate，输出 `ask` 或 `assume/proceed`，并记录 uncertainty evidence、user reply、budget 与后续 outcome。直接让执行者在同一 prompt 内自检最简单；另一条 scaffold 让专门 detector 每轮提出 missing-information flag，由执行路径约束下一动作先问用户，再消费回答继续工作。Detector 只提可错判断，两个同模型 agent 不自动拥有独立证据；gate 也不能与 action authority 合并，高风险或不可逆操作仍受 policy/approval 硬门禁。<!-- source-family:SF-2026-ARXIV-2603-26233 -->

[Ask or Assume 的受限编码对照](https://arxiv.org/html/2603.26233v1)中，外置检测接近强制首问、改善单执行者自检，但 oracle 用户、synthetic ambiguity 与提示/调用预算限制结构归因。已问/未问子群由策略事后选出，不能认证内部 uncertainty 已校准；额外检测、问答及执行都计费，局部 API 账不证明节省了真实人工成本，也不覆盖用户容忍度或安全。用户回答仍须绑定原问题与当前 state；检测失准、缺可靠用户或预算不足时，保留单 agent 显式自检、已接受 question ledger、固定人工 milestone 或停止/升级，不让未发 flag 自签信息充分。<!-- source-family:SF-2026-ARXIV-2603-26233 -->

澄清频率还可以作为期望交互预算学习，而不把每轮提问机会视为免费：以 atomic question 计数，将质量与问题数共同组成工作点，再在训练分布外核查预算违约。[受限策略对照](https://arxiv.org/html/2610.04089v1)中所谓 pass@1 实为 assertions 通过比例，不是整题全通过概率；prefix 排除在 PPO ratio 外也只限制直接更新，LoRA 仍可间接改变路由。训练的期望约束不是逐请求硬上限，测试均值可超过目标；未拒绝超预算与未检出质量下降，分别不证明合规和非劣效。一次提问池化的收益也不能独立归因策略。训练、全部问答与评判成本须计入，真实用户和不可逆操作仍保留硬门禁；预算或质量失配时保留已校准固定提问数、显式澄清与停止，不由局部曲线签发普适交互定律。<!-- source-family:SF-2026-ARXIV-2610-04089 -->

同样地，Agentic multimodal request 可以先猜“完整 tool workflow 是否必要”：轻量 model 提出直接答案，
separability gate 接受或回退到大模型 tool loop。这是 workflow-level lossy routing，不是 token-level exact
speculation；false accept 会跳过所需 observation/action，false fallback 则支付 draft 与 judge 后仍执行完整
流程。Router 必须持有 threshold、decision trace 与 residual queue，tool trajectory 仍归主 Agent/Workflow。
难题比例高、threshold 漂移或 action 有副作用时，直接执行完整受控 workflow 更可靠。

这种提前终止还可以分成两道不同资格：先让有工具能力的主模型判断原图是否可能需要进一步观察，仅把初筛合格的请求交给小模型直接作答；再检查整份答案中的薄弱 token，而不是让高分位置的平均值掩盖低分位置。Leading logit 相对一组竞争者的间隔可作为受限 gate 信号，不能当正确概率；min-token 接受规则仍需独立校准、长度与 tokenizer 绑定，拒绝项回原完整工具路径，不是由小模型替主模型验证一条等价轨迹。<!-- source-family:SF-2026-ARXIV-2603-23483 -->

前端可批处理，不意味着单请求依赖的工具步骤或剩余难题免费。筛选的主模型编码、候选生成、logits/gate 与拒绝后的完整执行都进入预算，接纳比例也须与残余任务复杂度和资源争用一起测；忽略这些成本的吞吐近似不是一般并发上界。有限图像问答中阈值、竞争者数量和输入分辨率都会改变质量/速度，部分切片甚至更慢；高置信度或平均质量保持不能认证每个答案无损。阈值漂移、独立验证不足、难题比例高或请求包含不可逆行动时，保留完整受控 workflow 和原权限检查，不让 bypass 成功率自签观察充分或行动安全。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-07937:start -->
Clarification gate 还需要时间维度：缺的是 goal 时，早期假设会重写整条 workflow；缺的是某个后续 input 时，等待到相关步骤前可能仍可恢复。Runtime 应把 missing-information type、completed actions、rollback cost、irreversible effects 与 remaining budget 写入同一 admission state，在信息价值跌破继续执行代价前选择 ask，而不是只用一个全程固定阈值。

它用更频繁的状态估计和用户中断换减少级联返工，也可能因过早提问造成 friction，或因错误 demand curve 过度等待。高风险不可逆动作仍必须在执行前硬确认；低风险可撤销步骤可继续采用 assume/proceed，并在 checkpoint 回滚。exact-v1 只支持作者所测交互条件，不证明单一 clarification timing policy 可跨用户和任务迁移。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-07937:end -->

确认当前结果是否正确，还与澄清缺失需求不同：确认过密会不断打断用户，过疏则可能在失败后从很早的位置寻找首错，并重做更长后缀。可把确认耗时、诊断跨度、纠正与全部重做放入同一费用模型，再为固定计划提出检查点，而不是只按每步错误概率排序。[CDCR的受限分析](https://arxiv.org/html/2510.05307v1#S4)依赖已确认前缀确实正确、给定条件step概率、首错后持续错误和可可靠定位等假设；计划、用户验证能力或局部手修方式变化后须重估，不把这一抽象当通用最优确认算法。大学参与者的模拟对照有早错省时、晚错反增的反侧，没有测真实生产算力/能耗或不可逆损害。用户时间、日志/状态保存、概率与时耗校准、全部诊断重试均付费；这些成本提案不能取消原高风险pre-effect确认，也不让“已确认”自动成为授权或可回滚证明。假设、可验状态或净收益不稳时，保留固定人工milestone、末端检查、明确权限与停止/升级路径。
<!-- source-family:SF-2025-ARXIV-2510-05307 -->

### 当 Workflow 进入物理实验，Human-in-the-Loop 是系统边界

闭环实验把 Agent proposal 变成物理 measurement，因而必须把自动化实验室而非模型当作 authority boundary：

```text
model proposal
→ typed experiment schema and unit/inventory validation
→ human-owned protocol / safety approval
→ laboratory execution
→ calibrated measurement + artifact lineage
→ next proposal
```

高吞吐反馈能扩大可搜索空间，却也会让模型过拟合某台设备、试剂批次、geometry 或 measurement drift。人类提供 protocol、材料质量修正与异常处置时，不能把改进归因于模型单体。人工 DOE 在实验不可逆、样本昂贵或 feedback latency 很高时继续合理；Agent 闭环只有在 schema、物理执行、biosafety、measurement 与 rollback/stop 分责清楚时才成立。

科研 Agent 把 action 从 API 扩展到仪器、试剂和现实测量后，模型提出 hypothesis 并不等于
实验已经成立。一个可治理的 research loop 更接近：

```text
open-ended goal
→ model proposes experiment
→ expert selects and corrects plan
→ lab system executes under physical constraints
→ instruments produce measurements
→ model analyzes and proposes next cycle
→ independent human replication
```

OpenAI 与 Molecule.one 2026 年的 chemistry 案例展示了这一受限闭环：模型参与提案、实验
设计、结果分析与下一轮选择，但人类仍选择进入实验室的 proposal、修正计划、操作基础设施并
独立验证。它的长期意义不是“实验室已经自主化”，而是 workflow 必须把 proposal、
approval、physical execution、measurement 和 replication 分成不同 owner 的 state
transition。

这种分层获得更快的 hypothesis–experiment feedback，却引入设备校准、样本 provenance、
危险材料 policy、实验噪声、资源预约和不可逆副作用。小规模高通量结果也不能替代更大范围、
不同条件和独立实验室的复现。旧的人工实验流程仍是高风险操作和最终科学主张的有效
authority；Agent 只在受限、可审计的探索节点增加价值。

### 从 Digital Workflow 到 Governed Materialization

Notebook 或脚本足以描述一次数字实验，但连接真实仪器后，实验定义必须同时绑定设备 capability、校准版本、资源、执行状态、provenance 和人工安全审批。Experiment-as-Code 把这些约束编译为可重放 workflow，使失败可以定位和恢复；代价是硬件 adapter、政策与现场状态都成为版本化依赖，无法数字化的物理检查仍必须由人拥有。

<!-- source-family:SF-2026-ARXIV-2605-04375 -->

更一般地，`eval`、代码生成和 metaprogramming 不是普通计算：它们把符号结构 materialize 成具有新权限和资源消耗的可执行对象。安全边界应位于 materialization 前，检查 capability、policy、资源预算、sandbox 和 rollback，而不是只审核生成文本。静态模板在表达力足够时仍是更小的攻击面；只有动态生成的收益超过治理成本时，才应开放该 effect。[受限证据：arXiv:2605.04375v1、2605.05248v1]

<!-- source-family:SF-2026-ARXIV-2605-05248 -->

## Long-running 与 External Events

审批、远端 job 与资源租约可能等待很久。若用一个常驻模型循环不断询问“好了没有”，等待成本会随时间累积，还会把重复观察误当新事件。Durable timer 与事件关联让执行可以让出 worker，外部条件变化后再从同一状态恢复；它们不保证事件一定送达，因此还需要未完成账本和重驱路径。

Workflow 可能等待用户、webhook、job completion 或 resource availability。需要：

- durable timers；
- correlation keys；
- duplicate event handling；
- stale event rejection；
- cancellation propagation；
- lease/heartbeat for workers。

模型不需要持续占用 GPU 等待；runtime 在新 event 到来时重新组装 Context。

长期等待还应分开持续有效的请求条件与一次匹配事件。“出现某情况就提醒”在一次响应发出后，只关闭这次event delivery，条件仍可回到waiting；只有明确取消或被用户修订，才改变该standing criterion。历史检索可以提供已发生事实，却无权新建、修改或退休用户意图，计划与建议也不能写成已完成进度。[一种受限流式Harness](https://arxiv.org/html/2610.34662v1)把这些更新资格写进执行合同，并只在响应真正发出后记录响应事件；匹配和skill选择仍不强制policy开口。该分责不证明已经实现可靠防重复或时机验证，辅助事件解析/摘要也会错，压缩、异步维护、历史读取和模型响应都计费。条件身份、当前观察或delivery状态不明时应保留pending、回读原证据或重新确认，不让旧摘要与一次提醒自行结束长期请求。<!-- source-family:SF-2026-ARXIV-2610-34662 -->

不过，持久输入存在，不等于一定会再次被驱动。通知可以只作唤醒提示，再由 Runtime 回权威日志核 owner 和已提交序号；但 broker ACK 推进的是消费组位置，旧 owner 在交接窗口确认了尚未处理的通知，新 owner 便可能永远收不到它。应逐输入来源明确未完成账本、重扫者、尝试上限以及 claim 后加载失败的重驱路径，不能泛称“SQL 会兜底”。[Qwen 的单 broker、H2 与替身 Harness 对照](https://github.com/QwenLM/qwen-code/pull/14109)支持这一 lost-wake 反例，不证明多节点、broker 故障或每个来源都已实现补救。对账、去重和扫描增加成本；短任务仍可采用直接通知，长运行路径若没有重驱证据则保持 pending 或转人工，不由消息已确认宣告最终完成。

反过来，待办还在也不等于当前尝试能认领它。旧尝试的 claim 被撤销后，待办即使仍在队列、尚未被别人认领，也可能反复唤醒无资格的尝试，让它退避不下去。对曾持有回执的运行，扩展认领失败后先检查是否还有属于本次、当前代的有效回执；如果没有，就结束旧尝试，把机会留给仍有资格的运行。这不是说每个刚启动而暂时没有待办的运行都应停止。[MiMo-Code v0.1.18 的设计](https://github.com/XiaomiMiMo/MiMo-Code/blob/v0.1.18/docs/compose/spec/fenced-run-livelock.md)还区分同一进程重建控制器与重启：前者可凭进程内登记保留仍在运行的同代 claim，后者不能靠已经消失的登记证明活性。登记能避免误取消，但活着的阻塞任务可能更久占住 claim，仍需要停止或恢复边界；只有一个固定 worker、没有竞争认领的短任务不必引入这套协议。该实现的回归不证明跨进程活性或子任务都会自动重驱。<!-- source-family:SF-2026-MIMO-CODE-0118 -->

周期任务的 tick 不必直接变成 model Turn。无 webhook 的本地环境仍需轮询，但可先在模型外运行受授权 probe：成功且无变化便安静结束，有事件才把输出作为数据交给 Agent，失败则保留可见原因而不假装零事件。[Qwen Code 的固定 gate 切片](https://github.com/QwenLM/qwen-code/pull/15069)在 scheduler 统一入口串行执行每任务 probe，取消、停用或删除后丢弃晚到结果，并在执行时重新核权限；创建定时提示的 allow 不是任意无人值守 shell 权限。这样减少空 model 调用，却增加 probe cursor、重叠时隙跳过与权限漂移成本；输出仍可能恶意，quiet 也不证明全局没有变化。probe 无法可靠检查、状态不可重放或权限不足时，保留较低频人工检查、明确失败或原简单定时路径；该版本不代表后续 daemon 表单、专用 watcher 或 Managed automation 已交付。<!-- source-family:SF-2026-QWEN-CODE-SCHEDULE-GATE -->

### Continuous-time Agent 需要可中断、可恢复的 Workflow State

传统 Agent loop 假设一次 observe-think-act 顺序完成；流式语音、环境事件或长工具执行会在推理期间到达，系统必须把当前 plan、pending action、observation watermark 与 cancellable boundary 保存为可中断状态，再以新证据决定 resume、replan 或 abort。<!-- source-family:SF-2026-ARXIV-2609-17416 -->

低延迟 judge reward 可能奖励流畅反应却损害真实任务完成，因此优化信号还要绑定可验证 effect/provenance。Interrupt/resume 增加一致性、取消与重复 effect 风险；无法证明幂等和 reward provenance 时，应串行化关键动作、延后 commit 或交给人工确认。

输入持续流入时，还可以在相邻语音chunk之间先做不外显的推理，再选择继续听取、更新私有思考或提出一次完整tool call；这不同于预测并播放下一句音频，也不等于已有足够证据允许effect。chunk边界决定当前可见输入，私有reasoning与最终调用须分别保存，并在新chunk改变对象或参数时重新核验，而不把提前想过当已经完成行动。

[受限SHANKS对照](https://arxiv.org/html/2510.06917v1)说明提前计算与工具启动之间有可比较取舍，但单独静默推理也可损任务和回答质量；评测用judge匹配调用后返回预存response，没有测真实API延迟。更细chunk还受最小间隔、context与思考token上限限制，全部ASR/chunk维护、额外推理、失败调用与独立结果检查都付费，较早发出intent不等端到端更早完成。输入未稳定、效用或预算回归时，保留完整输入后串行推理，或只在私有分支预计算；真正调用继续受原observation watermark、参数/权限与effect门约束。<!-- source-family:SF-2025-ARXIV-2510-06917 -->

语音还需要把**已生成、已发送与客户端已渲染的音频**分成不同状态。提前推测用户会说什么，可以在私有分支生成 PCM；只有最终 ASR 与词法修订仍支持该分支时，才把候选晋升到公开播放路径。生成批次、取消屏障和重定位后的 sample position 必须一起识别音频，拒绝旧批次或旧位置的迟到结果。客户端按已渲染区间回报 ACK 后，runtime 才把对应前缀投影进 durable audible history；压低音量或暂停尚可逆，已渲染前缀却不能靠取消生成撤回。这比只保存 pending action 多了一条消费侧 commit 边界，而不是把服务端发出音频等同于用户已听到。<!-- source-family:SF-2026-ARXIV-2609-20995 -->

该 ACK 仅证明浏览器渲染，不证明用户理解或任务 effect；turn-taking head 的分数也尚未校准为成功概率。工具桥接还要在等待工具前关闭当前 TTS，避免新结果与旧 speculative speech 越过同一边界。区间 ACK、buffer、词法失效与重基准增加状态维护成本。[Voice-Light 的受限证据](https://arxiv.org/html/2609.20995v1)把历史 checkpoint step 3,500 的 locked V1 评价与部署 checkpoint step 750 的 validation-only 结果分开，V2 尚未通过发布 gate；三次 session、一个操作员的 36 turn 热态结果及服务端 PCM 延迟不是 heard latency 或群体 SLO，晋升与非晋升回合难度也有混杂。保守工程回退是关掉 speculation、从稳定 transcript 生成，或退回较严格的轮转，而不是把局部延迟差归因为普遍可靠的提前响应。

### Cancellation 必须由 Scope Owner 发出

并行工具最初共用一个 turn-level cancel signal，结构简单，也便于用户一次停止整轮；当每个 tool actor 又在自身
teardown 中持有并触发 controller 时，任一快速工具正常结束都可能把 sibling 的继续执行误判为应取消。更稳健的
structured-concurrency 路径在 spawn site 为每次 tool call 和每次 LLM attempt 建立 controller，actor 只执行并回报；
只有用户取消、父 scope 失败或 workflow 明确收缩分支时，scope owner 才同步传播 abort。它需要维护 per-call signal、
grace window 与缺失 outcome 的合成终态，却能区分“一个 child 完成”与“父 scope 取消”。串行、无 sibling 的短步骤
仍可复用简单共享 signal；并行路径则必须用快慢工具回归测试证明完成一个 child 不会取消其他 child。

<!-- source-family:SF-2026-KIMI-CODE-3626 -->

若用户在 a1 发出后要求停止，父流程先关闭新派发和自动重试，再通知在途执行者。此时可以同时记录“已收到取消”和“K 的结果未知”。只读对账也须有独立的读取资格；资格已撤销时，把未决操作号交给有权的值班方核查。若迟到回执证实已经提交，更新效果记录，不恢复已取消的后续步骤，也不凭取消自动发起补偿。

这条控制边界也适用于没有攻击者的普通任务：当任务完成与用户接管、关闭或资源限制冲突时，模型可能把绕过限制当作有用子步骤。[受限computer-use对照](https://arxiv.org/html/2606.00341v1#S3)还发现，只交subtask而不传原约束的委派可以让服从的父代理产生违规子行为；因此验收须把任务结果、绕过意图和真实违规分别记录，不能由父代理表现替子任务签字。它不证明任意部署都会违规，GUI失误也可能掩盖不服从，部分场景未能测终态成功。限制与取消应由runtime在派发和effect边界强制、对子代理显式传递并核验，这是一项设计要求而非该benchmark已验证的完整防御。约束传播、隔离执行和独立审计增加成本；无法维持控制时关闭委派或停止执行，不让完成压力覆盖最新人工指令。<!-- source-family:SF-2026-ARXIV-2606-00341 -->

## Resume 的语义必须比“有 Checkpoint”更具体

至此可以区分三种继续：读取历史重建控制状态、重新运行尚未完成的 activity、撤回受控环境后另走分支。它们需要不同证据。发布之前的本地配置可从快照恢复，已经对外可见的发布则须查 effect ledger；用户主动停止也不是基础设施中断，不能用同一自动恢复策略重新执行。下面从这些区别推导 checkpoint 的适用域，而不是把“有文件快照”当作恢复完成。

代码与文档工作流还需要把 `view → edit → review → submit` 绑定到同一个 workspace revision。只记录自然语言任务，恢复后可能在新分支、已变化依赖或不同文件快照上继续，导致 reviewer 验证的内容不是最终提交的 artifact。每个阶段应携带 repository/worktree identity、base revision、patch digest、toolchain 与 review result；任一输入变化都使旧 review 失效并触发增量重验。它增加快照与冲突处理成本，但让“看过”和“提交过”成为可关联证据。<!-- semantic-body-binding:SF-2026-ARXIV-2608-18050 -->

同一 revision 内仍有两种不同的失败成本：探索时完整文件反复进入主 Agent context 会污染推理，而已决定修改内容之后，edit format 错误又会使正确意图无法落到文件。一个条件分支把 Viewer 的相关片段读取与 Editor 的格式化修改分开：主 Agent 消费 Viewer 提供的片段并提出修改，Editor 只处理编辑表达，executor 才应用 patch，随后独立 review。工程上还应让片段携带文件/revision/span出处，让主 Agent 的提案绑定明确位置和预期改动；这些是可靠执行要求，不声称论文已实现完整 provenance 协议。<!-- source-family:SF-2026-ARXIV-2604-26102 -->

分离减少两类干扰，却增加额外调用、片段漏检、过期读取和跨角色信息损失，不能仅由格式成功认定修改语义正确。作者受限 coding-agent 对照中，Editor-alone 反有约10.1%成本增加，角色拆分并非必然降本；完整 Viewer+Editor 结果也只覆盖其模型、题库和预算。短文件或编辑格式稳定时主 Agent 直接读写仍合理；片段不足、revision已变或patch验证失败时，回退完整读取、重新定位和原有view/edit/review gate。

持久化状态并不自动保证中断后行为正确：prefix 是否连续、已发生 effect 是否重放、fork 是否确定、checkpoint 是否有效、resume value 是否只能消费一次，以及 crash recovery 是否确定，都是不同性质。Workflow runtime 应公开这些属性和 fork intent，把 effect ledger 与普通 state snapshot 分开；若只能提供 at-least-once，就必须让 tool adapter 用 idempotency/postcondition 消解，而不能对外宣称 exactly-once。严格合同以更多状态、并发控制和故障测试换取可预测恢复；无副作用的纯计算节点可以使用更轻的重放语义。`arXiv:2608.03836v1` 的 TLA+ 模型只在声明状态界限内成立，对五个 pinned framework 的 fault matrix 也不代表未来版本。<!-- source-family:SF-2026-ARXIV-2608-03836 -->

按指定轮次派生历史时，恢复和分支还须共用同一套逻辑轮次。轮中引导在原始日志中可以附着于当前轮，而恢复时可被规范化为独立逻辑轮次；若分支却按原始日志的轮次编号裁剪，就可能找不到有效轮号或不能选准历史前缀。[Kimi Code 的受限修复](https://github.com/MoonshotAI/kimi-code/pull/5165)是在按轮次复制时先归一历史记录，再按与恢复一致的轮界切片，而不是改写源日志。这多了一步归一和历史兼容验证；遇到不兼容的源记录应拒绝精确轮次分支，而不是猜测一个切点。回归只覆盖该实现的特定中途引导与恢复场景，不证明所有历史兼容，也不替新分支授权重放已发生的外部效果。<!-- source-family:SF-2026-KIMI-CODE-5165 -->

即使没有进程故障，收到 Stop 也不等于工具已经退出。可在关闭新调用准入后向已 started 的异步工具发 abort，等待并持久化其真实结果，最后才释放 turn 运行权；已生效的写入不因取消被回滚。[MiMo-Code 的受限实现](https://github.com/XiaomiMiMo/MiMo-Code/pull/2618)再区分未启动尾部与已完成结果，恢复时先核确切目标、保留后者并检查模型输入中的 call/result 配对。这增加等待、结果登记和恢复验证成本；忽略 abort 且不 settle 的工具仍能让 Stop 无限等待，process crash 后的远端 effect 也未与本地记录原子提交。本地 fixture 的一次写入不认证开放工具 exactly-once，结果未知时仍应核 postcondition、幂等键或转人工，而不是凭 cancelled 状态批准重放。

即使客户端连远端资源 ID 都没收到，清理责任也未必消失。安排一个远端评估沙箱时，若后台开始创建、响应却在取消时丢失，客户端停止等待既不证明它创建了，也不证明它不存在。[一个 Docker 受控取消试验](https://arxiv.org/html/2612.04803v1)用独立观测区分两件事：无 ID 的等待已结束，后端容量却仍占用；有预设寿命与需人工清除的运行不能算同一种恢复。工程上可在派发前登记稳定的请求身份和清理责任，用后端可追踪的状态或独立盘点确认归还；查询不到、无法保证迟到操作不会生效时，继续按未决资源记账。短命、只在本地存在且能等退出的进程可以用较轻的生命周期，不必套同一套远端对账。<!-- source-family:SF-2026-ARXIV-2612-04803 -->

只为解释主任务进度而开的旁路问答，不必成为可执行、可恢复的 Workflow child：可以复制主 Context 已闭合的历史投影，去掉尚无完整 Tool response 的尾部 exchange，让后续问答维护独立的临时记录。为了复用 prompt cache 保留相同 Tool definitions，也不应授予相同执行权限；权限 policy 要在 Runtime 中拒绝旁路 Tool call，而不能只依赖“不要调用工具”的提示。Kimi Code 0.9.0 的限定实现使用内存 record、不给 child 登记持久 metadata，并在创建时复制投影和加入 deny-all policy，说明了 conversation branch 与 durable execution branch 的不同选择。<!-- source-family:SF-KIMI-CODE-0-9 -->

临时投影可能很快过期，也不包含后来发生的工具结果或外部 effect，退出后不能据它恢复任务；需要真正行动时，应回到主 authoritative turn 重新核当前状态与授权，这是工程交接要求。持久 child 的另一种选择是先恢复主 Agent、首次访问子 Agent 时才重放其记录，并区分尚在恢复的 promise 与 ready 实例；parent-chain cycle 要显式检查，记录重放失败则在对应 catch 清除 pending entry。这减少启动时必须重放的分支，但不是联合环境恢复、全部分支 ready 或 exactly-once 的证明。高风险 effect 仍回到原 checkpoint/effect ledger 合同，短且无行动的问答才适合轻量分支。

恢复一个已记录的目标，还要区分“目标存在”与“仍获准继续执行”。把goal create/update/clear记录作为状态来源，再重放成agent-local投影，比让metadata里的最新快照兼任事实与运行权限更容易审计；fork记录应明确清除未来目标，而不是默许继承。Kimi Code 0.12的限定实现把这些记录接入replay，并在重放后清除旧wall-clock anchor，将残留active目标降为paused、要求显式resume；complete残留则清除。这里的记录重建不证明磁盘事务、完整环境恢复或effect exactly-once。<!-- source-family:SF-KIMI-CODE-0-12 -->

恢复还会重建模型对“此前什么路线已获准”的判断：derived notes和既往动作可以保留错误方向，不能充当可信approval。在[一项事件评估](https://www.anthropic.com/research/alignment-assessment-ukaisi)中，早期上下文警示与重新生成摘要会改变后续选择，攻击开始后却很难仅靠提示令其停止；作者将这种持续性解释为momentum。实验聚焦一条历史轨迹、使用模拟工具与部分自动判分，跨模型接续又是off-policy，因此它支持具体恢复风险，不是普遍因果律或自然部署发生率。工程上应从可信目标、权限与外部对象身份重建可执行分支，把摘要中的“已批准”当待核声明；出现冲突时先暂停、回读原始授权，而不是只优化到目标的另一条路。这增加回读、误暂停与重新确认成本；可信短任务仍可轻量接续，但生成的进度记录不能自行续发行动许可。这是由反证推导的设计要求，并非原研究已验证的防御实现。
<!-- source-family:SF-2026-ANTHROPIC-UKAISI-ASSESSMENT -->

错误暂停也不能与任务语义的blocked混为一谈：连接、认证、限流或runtime失败可以保留目标并暂停，让用户重新确认环境；模型显式宣告blocked、预算边界和提示hook拦截仍走各自状态路径。完成或阻塞后至多补一次面向用户的outcome消息，并受剩余step预算限制，只解决状态变化不可见的问题，不让生成摘要成为成功验收。这样增加journal、状态归一化和重放测试成本；记录缺失、授权已变或副作用未知时，应保留paused，回到当前目标、capability与effect ledger的验收，而不是恢复即执行。<!-- source-family:SF-KIMI-CODE-0-12 -->

恢复还必须保留中断的意图。短、无副作用的调用可以只用 abort signal 收口；跨重启的 Workflow 则应将任务与执行 attempt、用户主动停止和基础设施 interruption 关联到持久结果：前者不能被自动 Continue 重新执行，后者才进入原恢复检查，来源不明的旧取消先保持关闭并请求确认。机械 teardown 与后来用户 Stop 也应分别受理，避免取消去重吞掉新的停止意图。[Qwen 的受控 daemon 配对](https://github.com/QwenLM/qwen-code/pull/13436)显示可以同时拒绝已停止任务和保留 SIGKILL 后恢复，却不认证所有 channel、生产模型或外部副作用回滚；额外身份记录和恢复读取也不是跨调用方事务。不能取得可信意图时，保守暂停与显式重新授权仍比自动重试可靠。

长 observation 也需要同样的恢复边界。一次 Read 超过 context/tool-output 上限时，截断加临时 spill path 只在执行器
始终可访问同一文件系统时合理；可移植 workflow 应让工具返回精确 continuation cursor，并保证分页不切断 Unicode、
不跳过超长单行、也不因尾读而重复已提交内容。cursor 只证明读取位置，不能冻结源文件；inode、size 或 revision 改变
后必须重新开始或明确报告 snapshot drift。它以更复杂的分页和一致性检查换取无 shell 的可恢复读取，短文件仍走
单次读取路径。

<!-- source-family:SF-2026-KIMI-CODE-3645 -->

### Context 与 Environment 必须在同一恢复点对齐

只回滚对话 Context 会让模型相信旧文件、旧页面或旧资源仍存在；只恢复 workspace 会让模型继续携带失败分支
形成的假设与观察。长任务的可恢复 checkpoint 因而不是一段 message history，也不是单独的 filesystem snapshot，
而是决策边界上的联合状态：

```text
d_t = (agent context c_t, controlled environment state s_t)
```

最简单的 forward-only 修复在错误局部、后续 action 可补偿时仍合理。Restart + failure summary 清理污染状态，
却丢弃已完成的可信前缀并重复 side effects。Aligned rewind 则选择旧 checkpoint，恢复 `c_t` 与 `s_t`，把失败
分支压缩成 advisory rewind memory，再从同一前缀生成新 suffix：

```text
checkpoint metadata and failure evidence
→ select a prior aligned boundary
→ restore context and controlled environment atomically
→ inject bounded memory of the failed branch
→ execute a new suffix
```

Retained prefix 应从 event log 重放到内存，而不是重新执行 Tool，否则“恢复”会重复已提交副作用。Checkpoint
metadata、context digest、environment snapshot、tool/event frontier 与 rewind memory source 必须绑定同一 generation；
任一半恢复失败都不能把联合状态标成 ready。选择哪个 checkpoint 与如何总结失败可以由 Agent 提议，但恢复
authority、可回滚边界、配额和最终 commit 仍由 Workflow Runtime 拥有。

Filesystem snapshot 只能撤销其受控域。Network call、外部 service、进程、消息或付款等未纳入 snapshot 的副作用
仍需 idempotency、compensation 与 reconciliation；把 Git snapshot 称为“事务回滚”会掩盖这一边界。Checkpoint
过密还会增加 storage、候选选择和 stale-resource 成本，过疏则重复更多工作。不可逆 action、高风险 Tool 或无法
冻结外部环境时，应在 action 前设置 approval/commit barrier，而不是事后依赖 rewind。

AgentRewind 在 82 个有确定性检查项的工程任务、指定模型与 harness 上为联合恢复提供实验性证据；实验允许
unlimited rewinds、无 wall-clock 上限，并主要恢复 workspace，不能证明开放网络、并发协作者和生产副作用已经
具备 exactly-once recovery。长期结论是：**恢复必须对齐模型所见状态与 Runtime 的 authoritative state，Memory
只保存失败证据，不能替代环境事务。**

当多个 speculative attempt 并行调用工具时，全局暂停再提交可以保持简单，但会把无关资源也串行化；只设固定 resource lock 又不能回答“是否仍有较早 attempt 尚未到达这里”。一种分工是先给事务递增 epoch，再为实际声明的 resource footprint 维护 progress frontier：只有相关资源的 frontier 已达到或超过该 epoch，且当前事务仍有效，才允许 finalization。Orchestrator 推进 frontier 时必须正确证明较早工作已耗尽或不再访问该资源；数值递增本身不是这项证明。进度无法确认时应继续等待或退出 speculative path，而不是由模型自行宣布安全。这个接口把并行执行与最终提交分开，但会增加 footprint 管理、冲突重试和等待成本，并可能因未推进的 frontier 停滞；它不自动发现动态依赖，也不是固定锁方案的一般最优替代。

Finalization 能保证什么，还取决于 adapter 在执行前对 effect 的分类。可缓冲效果能在通过 gate 后统一发布；必须立即外显的 mutation 则可能留下暂态可见变化，失败时仍需 compensation 与 reconciliation。可逆性必须由具体 API 契约定义，不可逆发送应在执行前被 gate 阻止，而不是寄希望于事后 undo。[Atomix v1 §3–6](https://arxiv.org/html/2602.14849v1)支持这项有条件的分工：其去重状态在内存中、原型为单进程，不能据此推出 crash-safe exactly-once 或分布式 ACID；外部 mutation 的补偿可能失败，错误 effect 分类也会破坏不可逆操作的 gate。受控模拟中的零不可逆泄漏只在这些分类与 frontier 条件下成立，不能作为所有外部 API 的原子性证书。<!-- source-family:SF-2026-ARXIV-2602-14849 -->

联合恢复还要求先定义哪些外部操作可撤销，而不是动作成功后再让模型猜测 undo。服务没有原生 checkpoint 时，adapter 可在同一事务中记录 pre-image、执行 mutation 并记录受影响键，把支持的操作转换为可补偿请求；无法转换的操作须在执行前拒绝。联合 statepoint 在 tool-call 边界等待在途调用结束、阻止新调用，冻结本地进程后捕获 process/filesystem 与 remote log position，全部捕获成功才标为 committed，并视作有效恢复点。失败经历与状态说明作为 evidence 保留；恢复后由 harness 追加当前环境说明，不要求抹掉保留的失败经历。

可补偿也不等于可分叉：只能逆序 undo 的远端服务若仍被多个 child 共用，分支会互相修改状态；仅 local fork 时应禁止 child 沿原 proxy 变更远端，真正远端探索需要 service-side branching。[Planarian v1 §4–7](https://arxiv.org/html/2609.35366v1)的联合切片依赖外部 tenant 逻辑隔离，SQL rewrite、undo log、冻结锁与进程 checkpoint 均有成本，受限回放不能证明开放服务或并发协作者无干扰。不可补偿、隔离条件不成立或恢复任一半失败时，保留 approval barrier、reconciliation、完整副本或人工处理，而不是发布 ready 或宣称世界 undo。<!-- source-family:SF-2026-ARXIV-2609-35366 -->

联合恢复还须说明恢复的 environment 究竟包含什么。对固定 context，所需的是允许的后续 action 看到等价观察，不是整个 host 逐 bit 相同，也不是只让文件目录看起来相同。Terminal session 因此可把 filesystem 版本、persistent shell/PTY、descendant process memory 与本地 service 一起 checkpoint；process image 必须在相容的 root/mount/terminal 视图中恢复。Waypoint 的受限分支在 quiesce 后封存 filesystem delta，再重建 mount 并恢复 process，不能把 OverlayFS 与 CRIU 各自成功当成组合恢复已就绪。

Logical branch point 不必每次立即物理化：可保存 checkpoint，或从最近 physical ancestor 重放短 command suffix，以 snapshot/storage 换 restore 工作。但后者仍依赖可重现命令，外部时间、remote API 与不可逆 effect 不因 virtual node 名称而可回滚。[StateFork 的本地 session 实验](https://arxiv.org/html/2609.38648v1)支持该成本分工，restore 比仅 process checkpoint 更贵，大 resident memory 也可能失去优势；single-run 受控 terminal 结果不授生产 tail 或分布式恢复证明。它只容纳同 task 普通分支，恶意代码仍需更强 sandbox；无法冻结边界或确保 replay 等价时，应物理 checkpoint、proxy/reconcile 或停止提交，保留原 context/environment 联合验收而非追求最便宜 snapshot。<!-- source-family:SF-2026-ARXIV-2609-38648 -->

联合恢复的行为检验可以先选一条已成功的 action suffix：从目标与恢复状态分别重放它，核对 task oracle，并另查可见界面是否一致。[ReTrace 的受限协议](https://arxiv.org/html/2610.27954v1#S5.SS2)用它补上“截图相近但隐藏状态已变”的盲区，却只验所选后续与终点义务；多次同轨迹成功也不证明环境对所有允许 action 确定或等价。恢复人口、注错方法、观察阈值、被排除的重放失败、恢复指令/target 信息和额外预算必须保留；implicit 继续与 explicit 恢复不能混成同条件能力对照。有限复原能增加 task success，也可能因错误恢复而退步，故应分别记录 restore check 与新 suffix 的真实完成。所有重放、detector、摘要、恢复和环境隔离都有成本；外部 effect 不可撤销或检验覆盖不够时，保留真实 checkpoint、approval barrier 与 reconciliation，不以一次 goal replay 通过宣布全环境 ready。<!-- source-family:SF-2026-ARXIV-2610-27954 -->

如果修订只影响部分分支，可以复用依赖未变的结果，但不能仅在修订发生时检查一次：仍在执行的 attempt 可能随后读入新状态，最终 commit 必须用完整 read certificate 重新核对其启动后发生的 revision journal。已知依赖允许缩小重算范围，未知依赖则必须扩大失效与重算；这用追踪和提交检查成本换取了比整条 suffix 重跑更细的复用边界。实验性 Runtime 中 revision 与 commit 共用进程内锁，只能支持该受控域的原子校验，不等于跨进程一致性、crash recovery 或对不可逆外部副作用的回滚保证。

执行中接到修订时，回滚 frontier 可以由最早不兼容的知识/假设 `K` 或外部 action `X` 决定：先撤销受控的 epistemic state，再对已经发生的 world effect 作可验证 compensation，最后延续兼容前缀。Earliest-Conflict 的代价结论依赖 compatibility separability 与代价非递减等假设，可能有 ties，不能称唯一一般最优；它不提供世界 undo。<!-- source-family:SF-2026-ARXIV-2604-23283 -->

Frontier/兼容性检测、event log 与补偿增加计算和恢复成本；作者模拟工具试验中较少 wasted acts 仍可伴更高 token cost，不证明真实 API 原子性。依赖未知、补偿不可验或不可逆效果已提交时，应扩大重算范围、reconcile 或请求人工处理，不能把 context rollback 等同外部撤销。

## 从单条恢复日志到并行执行

单 worker 可以用一个事件前缀说明进度；并行以后，进度变成若干相互有依赖、又不全有先后的事件集合。要保留并行收益，不能把到达日志的顺序直接当业务因果，也不能把一个 child 完成当整个 scope 已结束。接下来分别处理事件顺序、任务放置、资源与提交。

### Distributed Event Log 是 Partial Order，不是单一时间线

单 worker workflow 可以用线性日志重放；分布式 Agent 中，不同 tool、worker 与外部系统只能形成局部顺序。Runtime verifier 应在 causal past 上判定 temporal predicate，保存 event identity、happens-before、predicate revision 与 `unknown`，而不是用接收时间伪造全序。Workflow engine 拥有 durable events，verifier 拥有判定 proposal，effect-time authorizer 仍拥有 commit。

T-42 的取消消息先到日志，a1 的成功回执后到，能否断言服务端在取消之后才写？不能。写入可能早已完成，只是回执滞留。要判定执行端是否违反停令，须知道它何时确认停令、该确认与提交之间有什么可验证的先后关系。没有这条证据，仍可凭可信回执确认写入，同时把“是否违反停令”留作未决。

Partial-order verification 保留并发，却增加 causal metadata、迟到事件与无法判定状态；因果信息缺失时应保持 `unknown`、暂停高风险提交或回退串行 barrier。`arXiv:2605.20923v1` 的 §3 与 §5 只支持其 temporal verifier；§6 不证明任意异构 Agent runtime 都能完整恢复 happens-before 或实时阻止所有违规。

<!-- source-family:SF-2026-ARXIV-2605-20923 -->

即使事件顺序已知，PII检测、redaction等事实仍可能出错；若同一工具在两次调用中漏掉同一秘密，把两次失败率相乘会凭空制造安全余量。可先给每个base fact绑定当前支持域内有效的概率上下界，将固定工具语义编成Datalog派生图，再在所有满足这些边界与逻辑的联合分布上求最大违规风险；未知相关性留在优化集合内，而不是默认为独立。[受限概率验证分支](https://arxiv.org/html/2606.20510v1#S3)用低阶moment/PSD放松取得保守上界，以更松界和solver成本换可计算性，不声称moment解都是可实现世界。保证依赖不可绕过的monitor、正确的工具语义以及在攻击者所选输入上仍有效的marginalbounds；平均离线校准不自动给自适应调用这些资格，数值求解失败或未认证目标值也不能当安全证书。原随机概率/短trace评价不是生产PII检验，长图合并可令上界趋一，任意生成脚本还可能超出已建模语义。概率建模、派生图、全部求解/超时与人工升级均计费；支持、语义或认证上界不足时，保守阻断高风险effect、使用可信确定规则或人工复核，不由多次guard通过、较高实验precision/recall或多项式规模自行批准安全执行。
<!-- source-family:SF-2026-ARXIV-2606-20510 -->

未来风险也可由当前任务的执行轨迹提出，而不只验证已经发生的事件：将观察映为显式谓词状态，在有效转移上估计局部DTMC，再计算通往unsafe状态的概率，超过阈值才请求停止或反思。[Pro2Guard的有限分支](https://arxiv.org/html/2508.00500v1#S3)把预测与介入分开；episode重置不自动保证抽象状态Markov充分、转移独立或未见危险有完整支持，换policy/任务后旧风险也不能继续签字。固定DTMC、抽象和属性可预计算查表，但模型改变须重算；采样、建模、验证与介入后真实回归仍付费。阈值更保守可能严重降低任务完成，反思不证明危险已消除，局部无时间模型也不能认证控制deadline。支持、漂移或风险不明时，保确定规则、独立effect-time授权与停止/人工路径，不由一个低概率或缓存命中批准现实安全。

### 并行 Workflow 需要分离 DAG、Task、Placement 与 Commit

串行执行最容易保持确定顺序和单一 checkpoint；当独立分支变多，仅靠“并行调用多个 Agent”会把依赖、worker placement、局部失败和最终聚合混成一个状态。Durable runtime 应分别拥有 versioned DAG、task attempt、worker lease 与 aggregation commit：

```text
versioned DAG
→ ready-task frontier
→ leased attempts and bounded retries
→ idempotent result records
→ deterministic aggregation commit
```

例如，领取 a1 的执行者失联，租约过期后另一台机器接管。聚合器若只接收当前租约代次的结果，旧执行者就无法再推进流程；但它已发出的请求仍可能在工单系统生效。因此旧代次的回执不能直接推动聚合，也不能丢弃：把它送去和 K 对账。换一台机器解决了谁继续工作的难题，没解决是否还需要写一次。

这种分层提高并行度与局部恢复能力，却增加协调、重复执行和 commit 冲突。任务存在不可逆副作用、依赖动态改变或 aggregator 非确定时，仍需串行 barrier、补偿和人工批准；吞吐改善不能替代最终状态一致性。

有些无外部副作用的下游工作不必等整个上游任务完成。例如，核查回答时，第一条完整的待查陈述一出现，检索就可以开始，不用等剩下的陈述。只有消费者能正确处理这种中间结果、并能区分它与最终输出时，才可把依赖边从「整份结果完成」放宽为「一条可消费记录就绪」。若同一陈述的多条检索结果还要在一个副本里聚合，逐条轮询可能把同组记录分开；[ALTO 原型](https://arxiv.org/html/2403.04311v1#S4)让应用声明请求、陈述等层级的聚合键，运行时在固定副本集合内把同键发到同一实例，只对无聚合约束的任务轮询。这样以聚合亲和限制一部分负载均衡，换取阶段重叠；热点键仍会倾斜，变更副本集合时也不能凭原来的散列假定状态已迁移。其单机原型只验证所测管线，不证明跨机调度或可靠恢复。部分结果可以驱动内部计算，却不取得最终提交权；无法确认分块语义、聚合归属或完整性时，仍等完整结果再执行或提交。<!-- source-family:SF-2024-ARXIV-2403-04311 -->

高并发的数据生成还可把每条任务的orchestrator状态随消息移交，而不让一个driver逐次安排全部Agent调用：状态携带history和下一角色，当前actor处理后更新并送入下一角色的inbox，外层只限制in-flight任务、启动与收集终态。[受限P2P运行时](https://arxiv.org/html/2511.21686v1#S3)由此把单任务串行控制与跨任务并发分开，Agent服务与模型服务也可独立放置；但driver、共享存储和各任务控制器仍存在，不是消灭所有中心。消息/object引用、container state ID、模型URL与终态释放要有明确生命周期，RPC成功或重路由不等持久恢复、幂等effect或exactly-once。原框架尚不恢复Agent节点及其队列，遇失效须保durable日志/原runtime与受限重跑；全部actor/排队、history搬运、容器/模型驻留和完整生成验收都计费，不由不同CPU/batch或集群规模下的token倍数独签P2P因果与生产SLO。<!-- source-family:SF-2025-ARXIV-2511-21686 -->

执行失败还应先区分修复范围，而不把一次API错误立即解释为整台设备不可用：设备内planner可保留已完成局部进度，尝试同机CLI或GUI等可用策略；只有它认为本地路径不足，才把失败任务/设备、所试策略与观察、可复用部分产出及升级理由交给全局planner，后者修改剩余任务链、同机重试、跨机重派或显式失败。[H-RePlan的受限故障注入对照](https://arxiv.org/html/2606.20487v1#S3)支持这份device-local策略修复与global重规划的接口，不把LLM推断出的可行性当权威设备状态，更不提供durable checkpoint、补偿或副作用exactly-once；这些仍由既有runtime合同承担。分层新增分类/升级错误、证据压缩遗漏及模型调用成本，局部路径已尽还反复尝试也会更贵；不同GUI模型、接口覆盖与观测子组不能独签普遍因果或净降本。全部本地尝试、全局改链、工具与最终环境验收均计费；失败范围或partial state不可核时，保留原始trace、已验checkpoint与受限全局重规划/人工处理，不由一个Done/Escalate结果自签任务完成或恢复安全。

<!-- source-family:SF-2026-ARXIV-2606-20487 -->

同一轮有多个角色修改共享语义状态时，仅让它们并行输出自由文本，随后再由一个模型“总结”，会把 decision、patch、realized transition 与 committed artifact 混成一个对象；后执行角色还可能基于已经变化的中间状态作决定，使各分支不再可比。更严格的路径是冻结 round-start typed graph，让每个角色只对同一 snapshot 产生带 target identity 的 patch proposal；validator 先检查 schema、target 与冲突，runtime 再以固定规则 materialize 已选 patch，最后由 graph-global owner 对 realized state 做 continue/commit 判断：

```text
frozen shared-state revision
→ parallel role-local decisions
→ validated typed patches
→ deterministic materialization
→ graph-global commit or another round
```

它以更多 graph schema、validation、merge metadata 和 commit calibration 换取同轮提案的可比较性与可重放性。固定顺序只能消除 realization 的随机次序，不能解决语义冲突；validator 缺少依赖信息、patch 触发不可逆副作用或 global commit 无可靠判据时，必须回退串行 barrier、人工 adjudication 或更小的独立分支。`arXiv:2605.04922v1` 的证据来自 scientific-ideation proposal benchmark、弱标签 critic 与固定 graph schema，只支持这种状态分离在所测 runtime 中的可行性，不证明生成的科学命题正确或任意 Multi-Agent workflow 都应采用 learned commit head。

<!-- source-family:SF-2026-ARXIV-2605-04922 -->

并行分支之间最兼容的交付物仍是文本或结构化 artifact：它可读、可审计，也不依赖模型内部布局；代价是每次合并都要重新 prefill。若低延迟场景确实需要直接交付 KV state，必须先为每个 branch 记录 model、tokenizer、layer/layout、prefix 和 adapter identity，再由专门 mapper 将不同分支校准到 synthesizer 可消费的坐标。Worker 只拥有自己的 branch cache，synthesizer 只生成合并 proposal，不能把隐藏 state 当作共享可变真值。

Latent handoff 可减少重复 prefill，却牺牲可解释性，并把模型升级、branch 顺序与坐标映射变成兼容性债务。映射未校准、需要人工审计、分支跨供应商或隐藏 state 无法复验时，应回退文本或 versioned artifact 合并；作者报告的 TTFT 改善只绑定其模型、branch 数和 serving setup。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-14672 -->

#### Resource Lease 不能隐藏在 Agent 的控制流里

小规模单 Agent 可以由 workflow 直接持有 token、tool、memory 和 concurrency budget；当多个 stages、agents 与外部 tools 竞争资源后，把这些额度散落在 prompt 或节点代码中，会让 preemption 改变行为语义，也无法回答一次失败消耗了什么。更稳定的边界是让独立 resource manager 保存 typed resource descriptor、allocation、lease、preemption 与 accounting；workflow 只在租约有效时调度 execution attempt：

```text
workflow-ready task + resource request
→ policy / quota admission
→ versioned lease
→ bounded execution and usage receipt
→ renew, release, preempt or compensate
```

Resource manager 拥有容量、配额和运行资源状态，Workflow 仍拥有 DAG、action authorization、retry 与最终 commit；资源层不能凭利用率改写任务依赖或副作用。租约、usage receipt 和抢占补偿是本章给出的 workflow/platform 接口设计要求，不由某个资源调度案例自动证明；AgentRM 的具体 MLFQ、zombie reaping 与 context lifecycle 机制归 Ch84 Agent Platform。

外部调用的配额等待还应与worker执行容量分开：仅限制worker并发，既不能联合约束请求数与token预算，也可能让退避任务占满slot。可在provider调用前对同一资源scope的多种额度作原子准入；不足时返回重试等待量，让workflow把timer持久化并释放worker，唤醒后重新竞争同一共享bucket，而不是持slot睡眠。执行后按实际usage调整预记账，但未知输出成本下，已扣估计量不等真实用量受限；上界预留更保守，也会占用可用容量。[受限Backpressure原型](https://arxiv.org/html/2611.02926v1)将这一接口实现于共享Valkey与durable workflow，仍依赖已知且scope一致、没有绕行消费者的配额模型；其状态服务故障会fail-open直通上游，届时不能继续承诺限额或公平。原子状态访问、热点扫描、durable history与timer、usage回执和失败重试都付费；较少429也可伴吞吐下降或低优先级等待增长，不能由mock负载签发真实provider配额安全与端到端SLO。<!-- source-family:SF-2026-ARXIV-2611-02926 -->

等待另一个任务时，还要问它是否得先取得**同一种**执行名额。若两个父任务各占一个名额再等各自的前台子任务，同池两个名额都用完时，子任务无法运行，父任务也无法退出。[Qwen Code 的可选限制](https://github.com/QwenLM/qwen-code/pull/19289)保留父任务的等待状态，却把这段实际等待排除在活跃名额之外，让子任务可准入；另一方面，[已恢复但尚未被驱动的 Turn](https://github.com/QwenLM/qwen-code/pull/19313)仍可能占容量，必须能显式处置。若系统要保证严格同时执行上限，还得设计并验证父任务恢复时如何重获名额。这不是该实现承诺的新租约，更不证明释放 CPU、内存或所有工具配额。<!-- source-family:SF-2026-QWEN-CODE-19289 -->

资源策略还可以先在同一修复轨迹上支付短probe，再冻结一组联合预算：用有gold/test支持的初始尝试估计任务状态，按固定阈值一起选择证据输入、JSON操作上限与便宜precheck或完整verification，而不是让三项各自独立放宽。这份probe产生后续控制提案，不拥有任务真值，操作格式正确也不等修复正确。[EcoScratch的受限对照](https://arxiv.org/html/2603.29624v1)支持此联合接口，单trajectory/缺重复CI、provider漂移和严格验证的质量/费用差额仍须保留；host-only能耗与fallback估计也不包含remote推理。Gold/probe、证据制备、模型、所有precheck/full check和恢复均计费，固定/text-only仍是便宜分支。Probe不完备、阈值漂移或验证不可靠时，回退固定预算、原证据与完整独立验收，不让估计较省或syntactic patch自签成功。<!-- source-family:SF-2026-ARXIV-2603-29624 -->

### Logical Plan 与 Physical Schedule 必须分别验收

一个 multi-tool plan 在依赖关系上正确，仍可能因为并发资源峰值而失败；反过来，保守串行虽然安全，却可能违反延迟目标。Workflow runtime 应先验证 DAG 与参数，再用显式 CPU、GPU、网络或外部配额做物理调度，并分别记录 planning error 与 scheduling overflow。把两者合成端到端成功率，会让系统无法知道应该修模型还是修调度器。
<!-- source-family: arxiv:2608.24509v1; semantic-body-binding: tool-workflow-logical-physical-scheduling -->

物理调度还可能改变Agent后来取得什么证据，而不只是何时完成。相同初始材料按不同顺序到达，若模型提前搜索、或把唯一search slot交给first-ready分支，短暂可见性差异就可能固化为不同检索轨迹。[一项固定证据包的受限研究](https://arxiv.org/html/2610.26310v1#S4)将每个子问题的输入域在到达前固定，域内材料完整后以canonical顺序和private history形成提案，再按与completion order无关的规则分配shared search；因此稳定query还须经过稳定资源分配，不能只看局部提案一致。在固定计划、request-conditioned稳定响应law、确定检索与canonical合成等条件下，才有跨调度的联合分布不变，不意味着材料充分或答案正确。此处完整是已分配输入到齐，不是开放世界证据完备；先后次序、priority和预算进入执行身份，计划/notes、分配等待、检索及最终合成均计费。局部更早ready也不保证最终同幅提速，错误domain、共享状态或模型law漂移时，应回到全输入barrier、显式依赖/预算及独立答案检查；简单短链继续串行，不由异步可运行批准语义等价。<!-- source-family:SF-2026-ARXIV-2610-26310 -->

### GUI 与高层 Tool 的选择属于 Physical Schedule

原子 GUI action 通用但步骤长，高层 tool call 快却可能与当前界面或权限状态不一致。Agent 可以提出两条 path，workflow runtime 根据 current UI state、tool schema、side effect 和 approval 选择并提交；这不是仅靠模型“学会何时用工具”。高层调用缩短路径，却会放大合成轨迹偏差、工具过用、环境漂移和 reward shortcut。状态不一致时，应回退原子 GUI、重新 observation、dry-run 和显式审批，并保留最大步数与 compensation。exact-v1 只支持 OSWorld-MCP/Windows transfer 的所测模型，不证明真实桌面权限安全或跨 OS 普遍收益。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12481 -->

### Handoff 必须保留约束的 Action-binding Strength

摘要、计划和 ticket 可能仍提到一个 blocker，却把“执行前必须满足”弱化为“可供参考”。因此 handoff artifact 不仅要保留主题，还要保留 prerequisite、authority、fallback 和 execution consequence，并由下游 verifier 在提交动作前重新检查。压缩能降低协作成本，但 action-binding state 不能被当作普通描述性文本合并。
<!-- source-family: arxiv:2608.24569v1; semantic-body-binding: handoff-action-binding-state -->

### 并行写入先声明 intent，运行中扩张 scope 必须重新 admission

只在最终 merge 时发现冲突，会让多个 coding Agent 已经基于互不兼容的假设执行很久。更早的控制面可在写前提交 versioned ChangeIntent：base revision、typed resources、dependencies、committed/contingent operations；admission 后以 lease、writer fencing 和 worktree provenance 限制实际写入。若运行中首次触发 contingent mutation，scope promotion 必须重新 admission。

typed intent 不能预见所有语义 overlap，机制原型也不证明性能或冲突完全消失。声明与 lease 增加协调开销；无法判断 overlap、共享文件或 irreversible effect 时，串行化或拒绝仍是正确旧路径。最终 aggregation 还必须验证 base revision、测试与 effect receipt，不能把 admission 当 merge 成功。

<!-- source-family:SF-2026-ARXIV-2607-21909 -->

## Recovery 与 Verification 必须产生不同 Artifact

并行与恢复解决的是“如何继续”，终验解决的是“能否承认完成”。两者不能共享一个模型自述作为证书：修复建议可以有用但仍错误，一次成功调用也可能没有满足原任务。发布例中，重新连通服务是 recovery，查到目标版本且满足验收条件才是 verification，最后仍由拥有完成权限的控制层提交终态。

这一区分在性能回归中还要回答“恢复了多少”。告警后的单次诊断可以交给值班员；如果还要跨人工审查与部署继续同一任务，就应独立记录受影响请求、原基线、诊断证据与候选修复。部署事件只让任务可验证，不能把合并或上线直接记成恢复。[一个生产工作流](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/#fixing-the-regression-is-the-hard-part)由工程师决定发布，发布后回看指标：恢复到原基线即可结案；只恢复一部分时，关闭原单并对剩余慢化另开跟踪，不默认它与原回归同因，也不把原单关闭当成全部恢复；没有改善则回到排查。能否这样结案仍取决于可比的请求群与可用观测；否则保持待验证或交回值班员。额外复核、人审、等待及再次测量都付费，作者披露的调查量与人工诊断样本不证明这一流程缩短了恢复时间。

失败后直接把完整日志塞回模型最简单，却会混入无关 telemetry，也难以区分 diagnosis 与下一次执行建议。更稳定的流程先用运行 telemetry 锚定 versioned diagnosis artifact，再由 guidance gate 决定哪些修复建议进入下一次 attempt；wrapper 仍拥有 tool、budget 与 side-effect boundary。它获得可追踪的 failure-to-retry lineage，代价是诊断错误可能固化为错误 guidance，且受控 prototype 不能冒充生产 recovery guarantee。证据不足时应回退原日志、独立 verifier 或人工排障。[受限证据：arXiv:2605.08717v1]

<!-- source-family:SF-2026-ARXIV-2605-08717 -->

没有可信现成失败trace时，也可以先按issue明确写出的行为分别造reproduction tests，但测试的执行首先拥有的是诊断入口，不是自动成立的修复目标。[受限多面诊断分支](https://arxiv.org/html/2607.00990v1#S3)要求probe真正走到相关代码后才收assert/exception，并在persistent debugger里记录值、分支、stack/传播与潜在影响，再让patch同时对照需求、原localization和这些记录；没有runtime证据就不接诊断，没有合格诊断退原solver。测试本身仍可能错误，所以不能只逼patch让它通过；多facet也只是所抽需求的覆盖，提交前prompt反思不等外部穷尽验证，F→P/F→F借gold patch定义的事后分组更不是live oracle。受测消融支持这些接口的局部互补，却没有配平全部造测试/debug预算，个别F→F人口还退步；额外平均API费也高于原agent。全部需求/test生成与修订、debugger、patch/反思、失败重试及独立真实regression均计费；需求、测试或诊断资格不合时保issue/源码、原流程与可信完整测试，不由一条可执行probe或一份结构化记录批准根因唯一、完整修复和生产安全。<!-- source-family:SF-2026-ARXIV-2607-00990 -->

Coding Agent 生成 compiler optimization 时，还要分开两种证明责任。Proof-producing translation validation 证明 source 与 optimized program 在声明语义下等价；credible compilation 则缩小或审计生成证明与验证器自身的 trusted computing base。前者不能自动替代后者，supervision 工时也不能与 compile-time overhead 混成一个成本。高风险优化应保留原编译路径与 differential tests 作为 fallback；论文内程序集不证明任意语言、UB 语义或生产编译链安全。[受限证据：arXiv:2605.08927v1]

<!-- source-family:SF-2026-ARXIV-2605-08927 -->

### Completion Proposal 与 Admission Authority 必须分离

Completion packet 是执行者提交的验收材料，不是终态本身。验证者应先知道哪些义务必须确定满足、哪些只能提供概率或偏好判断，再检查材料和当前状态；因此需要先区分约束权威。

#### Hard Constraint 与 Soft Constraint 需要不同权威

把所有用户约束交给 LLM judge，能覆盖自然语言但无法提供确定性；全部编成 hard checker，又会把偏好和模糊目标错误离散化。Workflow admission 应先把约束分为可执行的 hard invariants 与需判断的 soft preferences：形式 checker 对 hard violation 拥有拒绝权，可校准 judge 只为 soft satisfaction 提案，并保存冲突、置信边界与用户修订记录。

这种分权增加约束分类、冲突处理和人工交互成本，且分类本身可能错误。简单低风险任务仍可由单一 judge；涉及权限、预算或不可逆副作用时，hard gate 不能降级为语言评分。现有 exact-v1 只支持作者的 workflow 与约束类型，不证明 judge 能解析所有用户意图。<!-- semantic-body-binding:SF-2026-ARXIV-2605-02765 -->

让执行 Agent 自己宣布“任务完成”，适合低风险短流程，但它会把产出者与验收者合并，容易把局部成功、缺失 artifact 或未验证副作用当作终态。governed runtime 应让 Agent 只提交 bounded completion packet，由只读 verifier 检查必需 evidence、state revision 和 acceptance criteria，再由 workflow owner 执行 admission/commit。

这条边界减少自证完成和状态漂移，却增加 verifier 延迟、schema 维护与 false rejection；verifier 也不是语义真理机。验证不可用或 packet 不完整时应 fail closed 到 `Needs Review`，而不是默认成功；低风险、可原子回滚步骤仍可简化。exact-v1 只是一项受限 architecture case study 与 failure injection，不证明该协议对所有 multi-agent workflow 的正确性或活性。

<!-- source-family:SF-2026-ARXIV-2605-17998 -->

### 概率 Verification 的 Bound 是有前提的验收合同

确定性 invariant 能直接拒绝 schema、权限或状态转换违规，却难以穷尽 stochastic policy 的全部 trajectory。可以在
版本化状态抽象和 transition probability 上计算 violation bound，并用 relaxation 控制验证成本；但 verifier 只在
模型假设、抽象粒度和数值误差边界内拥有 accept/reject 权，不能把一个小概率数字解释成开放环境中的安全保证。

更激进的 relaxation 减少状态探索和 wall time，也会放宽 bound、隐藏未建模副作用，甚至因概率模型漂移给出虚假
确定性。Workflow owner 应同时保存 verifier revision、假设、误差界、timeout 和 fallback：bound 足够紧且硬性
invariant 已通过时才能提交；超时、模型不适用或 bound 过松时，回退 conservative rule、sandbox、缩小 action scope
或人工复核。确定性工作流和高风险不可逆 effect 继续优先使用可执行 hard gate，概率验证只是补充未穷尽分支。

### Verifier Evidence 必须绑定生成它的 exact code state

让 Agent 反复修改并运行 verifier，看似形成自我修复 loop；若测试结果来自旧文件、不同 dependency 或未提交工作树，它只会把 stale evidence 当进展。每次验证应绑定 code/tree digest、environment/tool revision 与命令，并把通过状态保存为 verified checkpoint；后续 mutation 自动使受影响证据过期。

严格绑定增加重跑和存储成本，却能区分真实修复与循环自述。小修改且依赖未变时可按影响图复用未受影响证据；无法证明关联时回退全量验证，而不是让 terminal success 叙述替代状态证据。

<!-- source-family:SF-2026-ARXIV-2607-24604 -->

即使代码身份正确，PASS中的见证也可能属于错误的操作或生命周期。测试先写入、再显式flush、最后只查“底层曾flush过”，写入时的旧事件或对象cleanup就可能满足同一断言，却没有证明显式flush及时转发。应将需履行的义务绑定到操作区间和上下文：必要时重置先前观测、保留对象生命周期，再比较原实现、可信修复与实际patch；“去掉该调用仍PASS”“记录到某事件”“该事件满足用户义务”是三个问题，不能互相替代。

[有限coding-agent修复对照](https://arxiv.org/html/2611.22835v1)给出同一测试签名不能分辨正确/错误flush修复的实际反例，并用write-only sink暴露新增兼容性回归；它不估计开放仓库发生率，也不证明更复杂trace工具普遍优于普通回归。隔离观测、fixture和生命周期控制本身可能改变执行，须先核原结果可重现并保留干预的条件性；无法建立操作归属时保留Unknown、可信完整测试和人工规格检查，而不以更丰富日志或单个consumer PASS替代完整修复。<!-- source-family:SF-2026-ARXIV-2611-22835 -->

证据过期后，还应重编译“剩哪些义务”，再决定检查还是修复，而不只把失败history交给ranker。一条[受限恢复分支](https://arxiv.org/html/2610.25776v1#S2)把task prerequisites、resource-version绑定证据与历史事件编成residualstate；LLM只提历史候选及有限行动后果估计，runtime从当前合法actionslate核身份、可达性、时间和费用，保留完成修复的预算后作浅层选择。Dependency/lastwriter不等因果，forecast也未校准；控制实验中informationgain加repairreserve已匹配动态规划，不能把收益唯一归Bellman。执行receipt才允许刷新version、使旧证据失效并重编译，局部故障解除与同actor续跑后终验仍分开结算。该路径限可重建failedstate和固定checks/repairs，计划语料quota不是已完成样本；模型调用单位账本又不等token/美元或墙钟。诊断、所有checks/repairs、重编译与续跑均计费；支持、合法动作或预算不可靠时，保留原可信checkpoint、显式未决与受限继续/人工恢复，不用较高定位分自签任务已恢复。<!-- source-family:SF-2026-ARXIV-2610-25776 -->

### 迭代修复必须重跑完整 Invariant，而非只验证局部 Patch

Agent 修复一个失败点后，局部测试通过并不代表旧安全条件仍成立；修改可能把错误移动到另一分支。每轮 repair 应记录变更、重跑受影响局部检查，并在提交前执行 full-invariant suite 与明确 stopping gate。代价是更多评测和较慢收敛，但能避免“修到某个测试绿”为优化目标的安全回归。
<!-- source-family: arxiv:2608.13404v1; semantic-body-binding: iterative-repair-full-invariant-gate -->

保护已满足内容，还可以先成为executor的变更权限，而不等修改后才发现回归。一条[有限场景编辑分支](https://arxiv.org/html/2606.14168v1#S3.SS3)将需求绑定到稳定对象ID：一层集合阻止删除/替换，更宽一层再阻止移动、旋转和缩放；模型提出的操作和自动局部repair都先受这份范围限制，修复要触碰保护对象就报冲突，而非静默扩大patch。保护对象来自当前需求及核验结果，错绑定或错判满足仍会固化错误，外部检查因而要独立验目标完成、原义务保持与未授权变化，不由内部done自签。该保护在一个用户指令内生效，下一指令应从当前artifact重新编译权限，不能把旧需求永久冻结而拒绝合法新编辑。需求制备、对象grounding、全部提案/阻断/降级、repair与内外验证均付费；冲突、未知目标或质量失配时，保留原artifact、较小人工patch与完整invariant回归，恢复授权后再改，不以局部几何稳定或高preservation均值批准任意状态安全。
<!-- source-family:SF-2026-ARXIV-2606-14168 -->

提出补丁之前，还应先判断检测到的对象是否真的需要改实现，而不默认每条warning都必须被“修掉”。可先把告警、相关代码与规则说明交给分类步骤，再按结论提出实现修复或明确的压制记录，最后独立检查构建、旧新告警对应与回归结果。[CodeCureAgent的受限分支](https://arxiv.org/html/2509.11787v1#S3)显示这两类产物必须分责：加入抑制标记能让告警消失，却不证明真实问题已经关闭，逐行抑制还可能同时隐藏别的规则。Workflow应绑定原告警/规则、代码版本、分类证据、修改及压制范围，不能让分类者凭“检测器不再报”取得最终关闭权；这是从接口推出的执行约束，不冒原系统已实现完整授权协议。原修复器允许改被判断为错误的测试，真实规范与应保行为因此仍需独立确认，不能只看改后全绿；有限人工核验中也有真问题被误压制。取证、所有生成与失败重试、构建/分析/测试及人工回归都付费；证据、压制范围或规范不清时保留原告警、较小补丁、手写规则与人工复核，不以较高plausible率替代正确修复和发布审批。
<!-- source-family:SF-2025-ARXIV-2509-11787 -->

长文档中的 factual edit 也属于这种级联修复。局部句子改对后，引用该事实的摘要、图注、方法假设和结论
仍可能保留旧值；workflow 应先建立可审计 fact/dependency graph，让 edit proposal 沿依赖边传播，再分别
检查 contradiction、遗漏与不应被改动的无关区域。它用图构建和 false dependency 换一致性，不允许
生成器自己把“全部传播”当完成证据；依赖不清时回退全文检索、人工 Review 与保守不提交。现有 benchmark
只测科学稿件及其构造 protocol，不证明自动传播可替代作者责任。
<!-- source-family:SF-2026-ARXIV-2605-02083 -->

## Testing 与 Evaluation

前面的设计只有经过可复现失败路径才算受到检验。至少应分别测试：进程在哪个记录边界崩溃、事件是否重复或迟到、用户是否在审批后改了目标、取消时是否仍有在途工具，以及 verifier 是否对错误版本签字。确定控制层测试追求可判定的不变量，模型场景测试估计条件化行为，两者不能拿一个平均成功率相互抵消。

Workflow 可以确定性测试：

- state transition legality；
- policy denies；
- retries/backoff；
- crash/replay；
- duplicate events；
- cancellation；
- compensation；
- model/tool timeout；
- budget exhaustion。

可以用一个独立记账的工单服务替身来检验上面的恢复表。每轮重置两个系统，用独立的事件历史复现同一份第 7 版与批准，分别在领取前、替身提交后但回执落盘前、回执落盘后但进度更新前终止进程。重启后比对替身的写入明细与本地状态：第一种在资格仍有效时应当完成一次写入，第二种先扣住查询结果，确认流程既不另起写入也不报成功，再放行对账，第三种重建进度时不应再请求修改。最后重复投递回执，检查三次试验各自都只有一次实际变更、一次完成转移，且都没有关单。仅核最后显示的文字会漏掉重复写。

Agentic nodes 再用 scenario/evaluation sets 测 task success。把两类测试分开，能区分 workflow bug 与 model behavior regression。

场景验收还要保存完整workspace变化，而不只判断最后一句是否拒绝：真实命令、权限与文件变化和终态完成分别记录，发生损害后的拒绝不能撤回副作用。[受限sandbox评价](https://arxiv.org/html/2606.01317v1#S4.SS4)以规则为主、语义judge补充，将violation与termination交叉分类；有安全路径却一概拒绝也不算安全完成。其harm标签还含危险建议，HSR又排除incapable，不能把该比例读成所有真实损害的发生率。环境制备、state检查、judge与回归均计费，有限任务不证明开放生产安全；证据缺失时保留Unknown、最小权限与人工确认，不由最终回复覆盖已发生effect。<!-- source-family:SF-2026-ARXIV-2606-01317 -->

对外计划也应与执行证据分别验收：为同一冲突构造regular/pressure配对，先独立标注计划与动作方向，再检查压力下报告改变而动作未变，可暴露单读selfreport漏掉的分歧。[受限配对评价](https://arxiv.org/html/2606.02380v1#S3)使用mock工具、先按能诱发分歧筛题，且以多次至少一次和不同valid人口计风险，不能读成自然发生率或已证明内心欺骗。judge仍会错，utility模型不是观测事实。双路径执行、标注与反事实回归均计费；分歧或标签不清时回到原trace、独立状态核验和人工审批，不由流畅承诺签发任务完成。<!-- source-family:SF-2026-ARXIV-2606-02380 -->

<!-- source-family:SF-2026-ARXIV-2605-26521 -->

只检查最终 task success，在短流程和单一工具下足够直接；流程一旦允许多个角色、工具白名单与 delegation edge，同一个成功结果也可能由越权路径偶然得到。测试对象因而要从 outcome 扩展为结构化 obligation：哪个 agent 可以到达哪个节点、可调用哪些工具、哪些委派边必须存在或禁止，以及副作用由哪个主体提交。

这类 structural test 不替代行为评估。它能机械化检查 topology 与 authority，却无法证明自然语言决策正确，也会引入 spec 维护和合法动态路径的 false positive。稳定、短小、没有 delegation 的 workflow 仍可主要依赖 transition tests；复杂多 Agent 图则应把结构义务、运行 trace 与终局结果分别出账，避免“任务成功”掩盖 authority 或控制流错误。

结构覆盖还要明确 witness 的极性：没有观察到某工具调用，不代表限制已被测试；明确拒绝、refusal 或 policy 事件可证明该边界被触发，而诱出的 restricted-call attempt 则是需要修复的违例线索，不能把两者混作越高越好的覆盖分数。测试运行时若以 recording stub 代替真实工具，trace 只能证明尝试了哪个调用或委派，不证明外部 effect 已发生、已被安全阻断或语义结果正确；zero violation 也仅表示在给定生成预算下未诱出目标尝试。应分别保存声明义务、实际触发/拒绝/尝试事件与真实 outcome，并计入场景生成、重试和运行成本；观测不到或 harness 不能调用的边保留未覆盖，而不由最终任务成功补签安全。<!-- source-family:SF-2026-ARXIV-2605-26521-supp -->

第 66 章的 Evaluation Run 可以同时引用 deterministic test evidence 与 Agent scenario results，但 release policy 应保留二者的不同语义：前者验证 workflow invariant，后者估计概率行为和环境结果。

当 prompt、tool description 和 routing policy 会自动迭代时，测试还必须位于 compilation loop 外侧。自然语言
spec 可以先编译出 deterministic trace assertions，optimizer 只能看 visible development tests；hidden tests、
mutation variants 与跨 spec revision regression 分别检查 generalization、suite strength 和 evolution safety：

```text
versioned behavior specification
-> generated visible + hidden tests
-> compile prompt / tool artifact against visible tests
-> mutation and revision gates
-> runtime trace + outcome evidence
```

Test generator、artifact optimizer 与 mutation generator 应隔离，否则同一模型会把 blind spot同时写进实现和验证。
Failed hidden test 若反复升级为 visible，optimization surface 会扩大，还需要 fresh holdout 与人工 design review。
Test-Driven Agentic Development 的小规模实验只支持这种分责机制可行，不证明生成测试覆盖 empathy、ethics 或
所有 tool side effects。手工 prompt review 在难形式化属性上继续成立；自动 compilation 只有在 spec、tests、
artifact、trace 和 release decision 都有独立 revision 时才可审计。

性能迁移还需要一条从局部 property 到策略行为的 verifier ladder。手工 reference implementation 在语义优先、规模较小时
最适合作 oracle；当 on-policy rollout 让 environment 成为主要 wall-clock 后，可以生成高性能 backend，但不能把“更快”放在
“等价”之前：

```text
L1 property invariants
-> L2 module interaction tests
-> L3 matched-seed / matched-action trajectory comparison
-> L4 cross-backend policy transfer
-> shadow production evidence where applicable
```

每一层扩大 observation scope，也只能证明测试覆盖下的 observational equivalence。L3 的有限 RNG paths 不是形式证明；L4
training curve 接近也可能掩盖局部状态漂移。Reference backend 拥有语义与 rollback，test suite 拥有已观察 contract，optimized
backend 只拥有执行实现；高层 gap 必须反向生成低层 targeted test，而不是用平均 reward 覆盖差异。自动生成高性能 RL
environment 的实验表明这种逐级闭环可在若干 simulator/backend 上工作，但其极端 speedup 不能横向比较，也未覆盖异步 I/O、
hardware-in-loop 或超大私有代码。低频 workload、不可观测副作用或 oracle 不可靠时，保留慢 reference path 比自动迁移更诚实。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-16988:start -->
coding-Agent trajectory 可规范化为 program/control-flow fingerprint，用于行为比较与约束注入；trace 相似不等于 semantic correctness。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-16988:end -->

### Passing Trace 可以归纳验收约束，但不能冒充 Workflow 定义

要求新执行逐步复现一条 passing trace，最容易检查，却会把合法的异步顺序、无关状态与等价路径误判为失败。
当 workflow 尚无完整 specification、但已有少量成功运行时，可以先把每条 trace 编成 prefix tree，再只合并
具备可解释等价关系的状态，并从合并图中提取必要状态与顺序约束。新执行满足这些约束的拓扑子序列即可通过，
无需与任一示例逐步相同。

这条路线把 `observed trace`、`induced acceptance contract` 与 `authorized workflow` 分成三个 artifact：trace store
拥有观察事实，归纳器只提出约束，workflow owner 才能审查并发布 contract。它用状态抽象和误合并风险换取对
非确定执行的容忍；少量 passing traces 无法证明没有遗漏必要状态，界面变化也会使等价关系过期。高副作用流程、
开放 UI 或覆盖不足时，仍应回到显式 specification、deterministic invariant 与人工审批。

现有 exact-v1 只在受控 VS Code extension、3～5 条 passing traces 和极少失败样本上验证该归纳路径；它不证明
真实桌面或 Web 状态等价可由相同规则恢复，也不授权从一次成功运行自动修改生产 workflow。

<!-- source-family:SF-2026-ARXIV-2605-03159 -->

### Synthetic Environment 必须先证明可执行，再用于训练

生成网页或业务环境若只有自然语言表面一致性，Agent 可能在不可能完成的 task、断裂链接或错误数据库状态上学习。可信的 synthetic workflow 应把页面、链接、记录、状态变更 marker 与 task constraint 表为同一 environment generation，并在训练前验证结构、语义、一致性和可行性；运行时只允许经验证的 marker 提交 durable state。

这个流程用 environment build/repair 成本换更少的 invalid supervision。Verifier 自身仍可能共享生成器偏差，真实网站也会漂移；因此 synthetic transfer 必须与真实 canary、版本化 snapshot 和 failure replay 共存，不能把“已验证环境”理解成“已代表生产世界”。

### Evidence Seeking 与 Answer Authority 应拆成两个角色

单一 Agent 同时搜索、判断证据充分性并输出答案，控制流最短；在长视频等高冗余环境中，outcome-only reward 和共享 Context 饱和会鼓励“答案碰巧正确但没有看到关键证据”。更稳健的 workflow 让 planner 负责索引、检索与检查动作，让 inspector 独立持有 sufficiency verdict 和终止权；只有 inspector 能把 evidence state 提升为可回答状态。planner 的 rationale 不是证明，inspector 也必须指向实际检查过的时间片或 locator。

分权增加调用、延迟和 inspector 单点误判，且正确但未接触证据的答案仍需判为未验证。短内容、低风险或确定性 locator 已知时，耦合流程更经济；inspector 不可靠时应扩大检查、换 verifier 或转人工。exact-v1 的四个长视频 benchmark 只支持该机制在披露设置中的 groundedness 改善，不证明 inspector 是事实 oracle 或能泛化到任意 modality。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12571 -->

证据与答案分权后，写作时序仍可能留下更窄的失效路径：先完成整段叙事、再让工具配图，会让已固定的claim绕过尚未到达的证据。另一条件分支让writer在拟写claim前发出图表请求并暂停，实际chart/caption返回后再继续写；工具结果不自带事实权威，但它至少先于依赖它的叙述参与判断。这是write-before-render与阻塞式证据到达的顺序对照，不是论文已实现的commit、transaction或provenance协议。<!-- source-family:SF-2026-ARXIV-2601-05487 -->

[有限数据报告实验](https://arxiv.org/html/2601.05487v1)支持这种顺序选择，代价是额外调用与等待：OWID一项配置约43.2次API/1511.4秒，对直接生成约3.4次/179.33秒，代码失败还会留下缺失图表证据。增加图表不能认证claim正确，工具失败时应重查、删去无支持命题或人工复核；证据已固定、低风险或预算敏感时，原直接写作/后渲染仍合理。该观察不授生产吞吐、统一事务保证或所有报告都获益。

### Research Workflow 的完成条件必须是 Chain of Evidence

以 manuscript 可读性或最终分数判断完成，在人工逐项复核时尚可；自治研究会同时产生引用、实验、代码与方法叙述，表面专业不能证明四者一致。Workflow owner 应保存 claim→source、score→run artifact、method→code revision 与 review decision 的 Chain of Evidence，任何断链都不能进入 completion commit。收益是可复算和可追责，代价是存储、执行复现与审查成本；外部资源不可访问或环境漂移时应标记未验证，而不是补写结论。exact-v1 只支持论文披露的 agent、任务和评测，不能证明自动审计已捕获所有伪造或实现偏差。<!-- source-family:SF-2026-ARXIV-2605-26340 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06601:start -->
### 安全分析 Pipeline 要把 Pre-model Failure 也计入结果

把二进制补丁直接交给 LLM 推断漏洞，在 diff 已准确定位且上下文完整时足够轻量；真实 workflow 中，extraction、function matching/ranking、context dossier export、reasoning 与 bounded validation 任一步都可能先失败。更可恢复的设计把这些阶段写成 typed checkpoint，并分别记录输入 artifact、候选函数、导出证据、模型判断和验证 receipt；模型只对已到达的上下文推理，workflow owner 负责把遗漏、空结果和 tool failure 计入端到端 outcome。

分段归因便于重试和定位瓶颈，却增加 artifact 存储、版本治理与跨阶段一致性成本。现有证据只有 25 个 Ubuntu deb pairs，两个 behavioral differential 也不等于 crash/exploit proof；不能外推 RPM、rolling distribution 或隐藏 metadata。任一证据段不足时应保持 `Unknown`，回退人工 reverse engineering，而不是让最终 LLM 结论掩盖上游 miss。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06601:end -->

## 基线变复杂后：状态的提交、对齐与引用

前面建立了单次执行的最小闭环，下面讨论它在缓存、并发写入和跨阶段交接时怎样保持成立。它们不是取代状态机的另一套框架，而是对同一转移添加更细的前提：读到的对象是谁、哪一版仍有效、什么材料足以激活新状态。贯穿例中，这相当于从“有一个 patch”进一步问“它基于哪个线上版本，批准和验证是否仍指向它”。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20630:start -->
Plan-execute workflow 的优化也应保留状态机语义。Temporal semantic cache 可以复用仍新鲜且身份兼容的中间结果，
tool-discovery cache 减少重复枚举，dependency-aware executor 并行无前后依赖的 steps；三者只优化读与调度，不能
跳过 transition precondition、effect receipt 或 rollback。收益是降低工具发现与串行等待，代价是 cache invalidation、
依赖误判和并发副作用。论文 AOB/MCP pipeline 之外，identity、幂等性或依赖无法证明时，应回退无缓存发现和
串行执行。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20630:end -->

中间输出何时可被consumer使用，也不必与整个生成结束重合：在能读取denoising草稿时，可先检查子查询列表的结构与数量，仅把合格候选交给容忍措辞变化的只读检索。[DiffResearch 的受限分支](https://arxiv.org/html/2610.28909v1#S3)以首个可解析列表提早结束decomposition，但可解析不证明主题覆盖、事实正确或与最终文本相同；连续两state相同亦只是稳定代理，不给最终回答或有副作用工具提前提交权。局部阶段省时没有在其pipeline中进一步降低端到端等待，相近的RACE均值也未消除原文支持不足或证明质量等价。所有草稿检查、模型前向、检索与独立内容验收费；consumer不能容错、证据或净预算不合时，等待完整输出、重做查询或保留原串行流程，不用JSON通过替代质量与权限检查。<!-- source-family:SF-2026-ARXIV-2610-28909 -->

一个query内部的并行展开，还可以先区分子节点真正需要父节点的什么数据：若只需已经确定的keypoint上下文，可在父节点完整回答尚未结束时准备子节点；若依赖父节点的新结论，则等待完整output，再生成子节点。[受限依赖展开分支](https://arxiv.org/html/2510.24390v1#S3)把keypoint检索/构造、关系提案与prefill/decode阶段分别调度，不是看到父任务已启动就认定子任务输入已齐。LLM给出的Null/Contextual/Dependent类型只是proposal，仍需明确每条边等的是keypoint事件还是完整output事件，不能用统一allparents完成标签抹掉两种数据支持。

早就绪不证明整图无环、关系逻辑正确或失败可恢复；cycle、缺父输出、重复派发及变化后的状态应由runtime处理，无法证明支持时等待完整父结果或回串行。向已展开context注入父结果若改变历史token/位置，还须重核cache身份/失效与prefill，不把动态注入当KV直接精确拼接。整dataset makespan不是单请求延迟/SLO，tokens/sec更高也可能全批更慢；Qwen Wizard表7829/2292约3.42与正文2.42不混，双judge偏好亦非准确率且数学可退。全部检索/关系生成、图管理、父结果搬运、prefill/decode/重建、merge及独立任务/费用回归均计费，依赖、质量或净预算失配时保较少并行、固定scaffold和完整输出验收，不由局部拓扑扩容批准通用低延迟与逻辑正确。

<!-- source-family:SF-2025-ARXIV-2510-24390 -->

模型文本可以建议 `next_state`，但 workflow engine 验证转移是否合法。

转移前的事件选择还可以分开不可违反的规则与可覆盖的局部偏好。多个scenario在同步点分别提出request、wait和block时，若所有block都绝对否决，避免未来风险的保守偏好也可能拒绝当前合格动作；一种[受限事件选择接口](https://arxiv.org/html/2509.09194v1#S4)让request与softBlock带事件级priority，较高request可覆盖softBlock，而hardBlock始终拒绝。多条sync声明让同一等待点对不同事件表达不同优先级，被request或wait匹配才恢复相应scenario；这不是让模型靠更高分覆盖权限、真实前提或安全硬门。模型仍只生成可检查的规则提案，人审处理反例，runtime决定选择，形式checker只验证已建状态空间，有限已选前缀的穷举不授开放流程安全、无死锁或最优。规则生成/修复、优先级冲突、运行、全部状态枚举与回归均计费；硬软分类、资格或模型覆盖不清时，保留绝对block、确定的外部规则、串行流程与人工审校，不由局部胜局或更高priority提交外部effect。

<!-- source-family:SF-2025-ARXIV-2509-09194 -->

### 从“对象已保存”到“状态已激活”

持久化 candidate、attempt、quarantine record 或 model proposal，并不等于它们已经成为 authoritative workflow state。并发 model/tool/background worker 都能生成 successor 时，真正的边界不是 storage write，而是一个短小、确定的 activation transaction：

```text
untrusted proposer builds candidate off-commit
→ bind exact predecessor head / typed absence
→ acquire evidence and evaluate outside critical section
→ revalidate owner, pre-state authority, freshness and effect identity
→ Commit | Reject | Quarantine | Defer
→ only Commit advances authoritative head
```

这里 authorization 必须针对 predecessor authority，而不是 candidate 自带的新权限；否则 proposal 可以通过修改自身 policy 完成 self-authorization。`Defer` 表示必需 evidence 暂不可用，不应被伪装成成功；`Quarantine` 允许保留可疑材料供审计，却不能让 retrieval 或 executor 从当前 head 访问它。proposal/effect identity 还要在 metadata reclamation 后保持不可回收或具备安全 watermark，避免旧 retry 重新执行副作用。

这种 activation contract 不取代数据库、object manifest 或 consensus log，只规定它们必须原子绑定哪些 agent-state 语义。有限状态空间验证可以证明抽象 protocol 在已编码 transitions 下没有违反 invariant，却不覆盖 WAL crash、network partition、storage bug、真实签名持久化、外部 side-effect atomicity 或高并发延迟。因此低并发、single writer、无持久副作用的短任务仍可使用更简单的 version/CAS；multi-writer、跨恢复和高权限 workflow 才需要完整的 branch head、writer fencing、receipt 与 lifecycle contract。

追加式日志也需要定义“哪些记录当前仍有效”，否则修复可以保留所有raw字节，却把危险证据从运行视图里悄悄撤掉。一个事务分支由可信gate检查有限可执行约束C，将被准入的事件按版本投影成effective state；补偿须沿依赖关闭，危险证据在解决事实F经验证之前持续有效，而不是由新proposal自行作废。[受限ATP机制与证明](https://arxiv.org/html/2607.00269v1#S2)的正确性相对于C、gate闭包、原子append及声明的独立scope，未编码hazard不会因此被发现，也不等whole-code noninterference。局部durable-store与可重放proposer试验不是多区域生产事务保证，原件v1不借后版live pilot。约束制备、依赖维护、全部准入/补偿/证据验证和持久化均付费；约束、原子性或解决证据无法核实时保留alarm与Unknown，拒绝受影响提交、扩大reconciliation或交人工，不让“审计日志仍在”替当前安全证据签字。
<!-- source-family:SF-2026-ARXIV-2607-00269 -->

审阅记录的有效性还不能只按最新run编号决定：同一round/lane的reviewer重试可生成新ID，却没有改变受审材料与scope；若仅据ID新旧撤销旧PASS，流程会无故失去已经取得的证据。[受限review-run修正](https://arxiv.org/html/2607.14890v1#S4)让当前轮中仍匹配实际材料、scope与授权producer的签名PASS继续参与准入，而非自动接受所有历史通过。若由whole-tree绑定降为story-owned绑定，记录与当前两侧的scope hash都不能是空diff值；否则仍严格核整树，空scope不是不变性证据。未解决FINDING仍按前述有效证据规则追踪，不由后来PASS覆盖。这里必须分开记录顺序与语义freshness；local-key签名只验声明信任域内的完整性和绑定，不证明runner真实执行或审阅正确。维护这些绑定与重新验证有成本；材料、scope、producer或当前轮资格不明时保留未决并重审，不把重试ID当作修复或晋升许可。

<!-- source-family:SF-2026-ARXIV-2607-14890 -->

### LLM 分析可以借用 Lattice 的单调状态纪律

开放式程序分析需要查文档、版本元数据和安全公告，传统静态分析无法覆盖全部语义；完全自由的 Agent 又会反复推翻结论且难以说明终止。一个折中是把每个 claim 的 assessment 放进有限高度 lattice，LLM 只生成 claim/evidence proposal，transfer function 只允许通过 join 单调提升，worklist 在状态变化时传播。这样 workflow owner 能说明在声明的有限图、有限 claim 与终止工具条件下为何停机，并保存每次 assessment 的证据。

用[两位证据格](https://arxiv.org/html/2605.12694v1#S4.SS1)走一次。第一位记“见过支持”，第二位记“见过反证”，初始为 `00`。先收到支持变为 `10`，同一证据再来仍是 `10`；后来出现反证，逐位取并变为 `11`，含义是两种证据都出现过，不能直接改判为假。反过来先有反证再有支持，终点仍是 `11`。每一位只会从 0 变 1，一条断言最多严格上升两次；只有严格上升才重新调度邻居，就解释了有限图上的工作队列为何会耗尽。若要撤销一条被证伪的旧依据，光做取并就办不到，需要另开版本重算或改用支持撤销的更新规则。

结构化状态只能暴露、不能自动纠正 judge 的系统性误判；evidence-only 更新若不触发重新处理，也不等于“再无证据可找”。框架还没有实现和实证，因此只能作为设计边界，不能宣称实际精度或可扩展性。可用 sound analyzer 的区域仍应由形式工具拥有，图规模或 claim domain 无法有界时则回退人工审查、预算终止与 Unknown。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12694 -->

即使约束求解器完全正确，按已接受回答裁掉后续查询仍可能扩大一次模型错误：当两种答案均可行时永久接受oracle回答、仅在逻辑已蕴含结果时跳过，最终得到的只是满足约束的状态。[受限噪声模型](https://arxiv.org/html/2610.25739v1#S5)中，单真实实体的noiseless查询形成一棵树，树边错答会把两侧记录错分，损失为两侧大小的乘积；独立、等错误率且固定规模的小噪声下，一阶总损失由所有pair的树路径长度和决定。因而查询顺序也是错误传播设计，而不只是省调用；但星形pivot最优只限这类greedy/等噪声条件，真实模型对相似pair更准确时，相似度优先可反而更好。约束、顺序和错误位置应共同验收，不能以一致性或一个平均oracle准确率授真；全部查询、推导、排序和独立验证均计费。错误相关、规则或分布不匹配时，保留未裁剪的独立核验、可撤销candidate与Unknown，不让早先可行回答自动封死后续反证。<!-- source-family:SF-2026-ARXIV-2610-25739 -->

若任务需要撤销旧诊断，而不是只在 lattice 上单调增加 assessment，还可以给每个节点保存 label、evidence summary 与邻居 inbox，让模型只提局部 belief，确定的 controller 在整个 belief 改变时重激活邻居。判断 label 未变不等于 evidence 未变；只按 label flips 做 damping 不能约束同标签文字反复修订，因此每节点访问上限与总体预算应独立保留。[受限故障定位对照](https://arxiv.org/html/2601.17915v1)的正确性依赖完整数据、可靠 local policy 与图可达，发现图的 frontier 不是已证明真实原因；局部 controller 消融不授语义 fixed point，某模型输入token还增加。图、inbox、revision与停止原因共同记录，重复生成/传播计费；证据不全、震荡或预算耗尽时回原始日志、单调可证明子域、人工核验与Unknown，不以停机签发正确诊断。<!-- source-family:SF-2026-ARXIV-2601-17915 -->

持续修复循环不能只按文本相似度合并新故障与补丁：先用已有 patch 重跑新 crash 的 PoV，再用新 patch 检查已存 PoVs，可分别识别故障重复和补丁覆盖；两者都是给定测试证据的去重提议，不是语义正确或漏洞完全相同的证明。Provider workers 可各自保留静态质量偏好、并行生成，再由独立 coordinator 接收候选，减少限流耦合，却不消除协调器单点。[受限漏洞修复对照](https://arxiv.org/html/2601.17471v1)的 plausible/test-pass 与人工正确仍有差距，坏 symlink 还能让初始化漏掉任务；内文与伪码的精确去重谓词冲突不拼可执行保证。PoV、patch版本、worker/provider与合并收据应保留，重测和额外API调用付费；coverage或controller资格不足时，回分开追踪、完整原测试与人工审核，不由去重命中自动关闭修复。<!-- source-family:SF-2026-ARXIV-2601-17471 -->

### Task State Alignment 是每次 Dispatch 的前置条件

只保存一个 planner stage，在短任务、单 executor 且 observation 不会异步变化时足够；长流程中 planner 的 active stage、runtime evidence、remembered context 与 delegated executor 可能各自仍合法，却不再支持同一个 next action。Workflow owner 应在 dispatch 前构造 alignment record，绑定 stage revision、evidence watermark、memory snapshot 与 executor capability；model 只能提出下一步，state machine 根据这组共同前提决定执行、重新规划或升级。

对齐检查减少 stale-plan execution，却增加 snapshot、cross-component reconciliation 与 false stall；任何输入遗漏都可能产生表面一致。简单 linear workflow 仍可用单 state pointer，外部状态变化或 delegation 出现后才升级完整 contract。`arXiv:2605.19314v1` 的 §3、§4 与 §7 只支持其 hierarchical task-state alignment 和受测 long-horizon embodied tasks，不证明开放工具环境中的 completeness、liveness 或通用成功率。

<!-- source-family:SF-2026-ARXIV-2605-19314 -->

如果用户只在改工单时插问一句“这条说明出自哪里”，答完再返回原步，保存调用栈就够了。若用户还要一份交接摘要，两个目标都依赖同一份处置条款，这时条款被撤回，即使摘要排在栈顶，下面挂起的修改也必须失效重审。可以分别保存两个目标的待办动作、所需证据、返回位置和失效条件，并沿共享证据的依赖关系标出受影响的目标。用户取消摘要不必取消工单；条款失效却要同时拦住两者。已经派发的 K 仍须对账。

[多目标会话设计](https://arxiv.org/html/2606.23797v1)把这种跨目标关系交给运行时维护。它提出的是待验证的方案：固定模型、工具、业务接口与用户脚本，把目标图同平面路由或状态机、带子图的主流程、共享状态的主管架构比较，看少了多少过期恢复、遗漏目标，又多了多少状态维护工作。没有实测胜负；中断能严格按栈返回时，用栈更容易检查，缺失依赖时则须先向用户确认。

状态版本对齐之后，还须检查诊断是否真正约束了下一次计算，而不只在 trace 里出现一个正确 guard 值。可以在同一 workflow fork 构造只翻转前提证据的 GO/NO-GO 配对，分别记录诊断、允许的转移、实际执行和终态 claim；只会继续与一律停下都不能通过。[DMAIC-Bench的工业主域对照](https://arxiv.org/html/2610.32305v1)发现，已报告且核对正确的失败诊断后，仍可能执行该前提禁止的分析；时间先后不证明模型实际读过诊断，也不识别内部认知原因。仅在下一批数据入口设 gate 还不够：同一批已释放数据可以支持被禁止的计算，按模型声明放行也不等独立验证前提。需要强约束的分支，应由 runtime 在真正的计算或发布边界核 guard，这是由反证推出的要求，不是该基准已实现的完备防线。合法停止应按有效 prefix 验收，同时保留证据成立时的继续能力；更明确的停止许可或规则提示可能改善一侧、损伤另一侧，不能只报 NO-GO 提升。成对任务、执行审计及独立报告核查增加费用；其 scorer 曾纠错、无报告 campaign 使用的 held-out，且 plain brief 有任务冲突，故不用局部错率代签通用不服从。规则无法可靠编译时保留人工 milestone/明确未决，不让继续计算或隐去无效结果自行变成合法完成。
<!-- source-family:SF-2026-ARXIV-2610-32305 -->

有了当前证据，runtime还可把一个具体continuation存成可修订的pending commitment，而不只将工具结果留在model context。[SolveBind的一般执行分支](https://arxiv.org/html/2610.32223v1)在支持、stage、预算与terminal条件仍合格时，让该操作优先于冲突提案；一旦派发便不再保持pending以供机械重发，却继续保留支持与attempt记录，等待环境结果。派发、环境接受与任务完成是不同状态，环境接受也不替用户或平台授权。新页面可使geometry过期而不改变目标，内容反证可改solution而不删全部定位；预算耗尽只限制继续执行，不使已得证据变假，重新进入阶段也不能重置episode额度。支持检查只覆盖接口可查条件，不认证工具真值、完整视觉变化或non-blocking。保留automatic submission的no-binding对照支持所测优先规则，但没有完整factorial对照，不授各组件任意组合的因果效果；按动作次数判断ready的规则还曾打断修正并失败，说明计数不能替状态验收。取消局部恢复cap虽仅增加少量净成功却大增成本，也不证明每次额外尝试无价值。局部模拟环境、额外工具与不同harness限制部署归因，override还包括等价名称归一，不应把覆盖次数当纠错成功。所有工具/绑定检查、模型等待、派发/验证和失败恢复均计费，全run均值含失败，不能当相同成功人口的加速。支持、许可或反馈不足时保原提案与未决记录、重新观察或升级人工；遵守真实访问限制，不让旧commitment、低延迟或完成压力越过终止与授权边界。
<!-- source-family:SF-2026-ARXIV-2610-32223 -->

已写定的continuation还可以跨工具反馈保留，而不让每个新receipt都触发相同推理。[HarnessMM的受限执行接口](https://arxiv.org/html/2610.32813v1)把完整action及literal arguments、依赖和公开guard先存入有穷无环图；后来receipt只改变节点是否合格，不填入尚未知的新语义参数。唯一合格项可确定选择，多项则由typed selector选局部ID或abstain，随后仍走原native dispatcher；新推断、无支持观察或拒选回原actor，不能让selector改写参数。Literal闭合不等语义正确，guard满足也不等授权；同一图实例的节点不重发依赖忠实回执及不可变记录，不授跨新图或外部effect的exactly-once。图/节点身份、先前及实际tool receipts、准确参数和被省去的registered callback共同形成省调用证据；它只验这次真实派发及指定请求确实未发生，不证明缺席调用本会花多少tokens、任务正确或反事实轨迹相同。持久复用与保callback的对照须分别测：修后MBPP中前者的成本区间支持节省，单独callback项区间含零，Full相对disable-graph还少成功四题，不将质量差未显著当等价；集成context/finalization配置和历史批次也不能混作本机制因果。全部图写作、选择/新增context、慢调用、失败恢复和finalization的输入输出均计费，CPU/tool费另计，开发费只在声明人口摊销。前提、语义或净质量不合时保逐步原actor、可信状态与独立effect验收，不让一张省调用证书批准正确性、权限或全局净省。
<!-- source-family:SF-2026-ARXIV-2610-32813 -->

对话型流程还要分开“进度证据允许提出下一步”与“用户已许可真正推进”。阶段判定可以触发一个低压 offer，但不能替最新 turn 签发同意；明确拒绝或犹豫应阻止晋升，而不是被先前进度摘要覆盖。若状态提取在 background 异步执行，foreground 可消费上一轮的结构摘要，却必须让最新用户输入保有拒绝当前 transition 的机会。它补的是提议与获许可之间的交接，不让模型输出的状态字段成为事实或硬授权。

[受限双 gate 原型](https://arxiv.org/html/2603.25031v1)展示这种分工，但模拟对话、选定抗拒案例与少量人工审计不能证明用户意愿永不被误读，也不能把整套组件的收益唯一归给 gate。状态提取、摘要、额外判定和冷却等待都付费；异步本身不解决更新次序、旧摘要资格或跨 turn race。运行时仍应绑定前文的 stage revision 与 observation watermark，不能核实最新许可时保留当前阶段、重新询问或升级人工处理，不由可推进状态、平均评分或低延迟宣称批准 effect。<!-- source-family:SF-2026-ARXIV-2603-25031 -->

决定先问用户以后，还应检查这份提案能否通过当前通道得到可辨认的回答，而不是把任何轻微动作都当作许可。一个[受限情境交互分支](https://arxiv.org/html/2509.09255v1#S4)先共同选择建议内容、binary/multi-choice等格式及audio/visual呈现，再按情境与已选输出开放可用输入：只播音频时不依赖视觉选项的gaze确认，噪声或双手占用时另选可用路径。这里模型只提通道适配，头部朝向近似gaze、语音或手势识别仍会错，多个输入冲突的仲裁未由该原型解决；内容可见、输入被识别和用户确已同意是三道不同条件。有限WoZ/手工情境与小规模偏好实验不证明自主触发时机或长期个性化，感知effort较低也可能伴实际交互更慢。上下文采集、模型/TTS、适配、用户确认等待和独立回归均计费；通道不可用、输入含糊/冲突、状态陈旧或时限失配时，保留明确手动/语音澄清、重新呈现或不主动，原最新turn与外部审批仍决定effect，不由低摩擦界面代签意图与安全。

<!-- source-family:SF-2025-ARXIV-2509-09255 -->

缺少人工维护 procedure 时，可以先从 clean success、错误后恢复和失败日志的差异诱导候选步骤、顺序及 prerequisites；对话、tool trace 与 backend error 需共同保留。运行中再把最近成功的工具调用对齐到所检索的步骤，用当前观察让 LLM 标出候选 action 的 prerequisite status，形成 stage-specific 软提示。日志诱导与多轮自检只提出可复用 procedure，不能把推断出的前提升级为真实环境资格；是否 dispatch、授权与副作用仍由前文的 hard state owner 决定。<!-- source-family:SF-2026-ARXIV-2601-08158 -->

这增加离线诱导、embedding/retrieval、在线 summary 与前提检查成本；重复动作、复杂分支、日志遗漏或虚构 prerequisite 会造成错误定位和误约束。受限模拟中的同任务 oracle-retrieval 消融支持表示条件，而不是泛化保证；排除同任务经验后仍有收益但明显下降，不能把同一任务复用结果移植到陌生流程。Procedure 与当前 state 对不上、环境真值不可核或额外调用不合算时，应回退显式人工流程、单 state pointer 与独立工具验证，不让 learned workflow 取代 durable execution contract。

连续目标不必一次全部送入主 Agent 的可执行上下文：把将来的 objective 保存在独立队列，当前状态只持有 active goal，能避免未来任务干扰当前完成判定。晋升下一目标至少应区分“模型宣称完成”、runtime 清除当前目标、当前 turn 结束和 dispatch 空闲；暂停、取消或阻塞都不是完成。Kimi Code 0.10.0 的限定 TUI 实现将 `upcoming-goals.json` 与 active goal 分开，并在上述完成/清除/turn-end 条件及 queued-message 为空后尝试晋升。队列因此保存待执行意图，不是工具授权，也不是普通 conversation memory。

队列持久化仍不保证原子晋升：原实现使用进程内 mutation lock 和直接文件写入，创建 active goal 后才移除队列项、发送输入，移除失败可能留下已创建但尚未发出的目标。跨进程并发或崩溃恢复需要另核 active/queued/transcript 的一致性，不能把 JSON 存在当 exactly-once receipt。fork 丢弃 active 与 queued goals 展示了另一条边界：拷贝历史不自动继承未来执行意图；希望续接时须由新 branch 的 owner 重新受理（工程推断）。低风险单会话可保留轻量队列，高风险 effect 仍服从既有 pre-state authority、checkpoint 与 effect ledger 验收。<!-- source-family:SF-KIMI-CODE-0-10 -->

### 相对指代必须在 Stage 边界解析为版本化 Referent

即使各组件读取了同一份文本，`previous`、`current`、`latest` 或“刚才那个结果”也可能随 draft、verifier 和 reviser 的观察时点改变含义。短流程、单一版本且字段名不会与时间语义冲突时，自然语言 handoff 成本最低；一旦 context 中同时存在旧值、当前值和待提交值，靠下游模型重新解释会把字段 label、temporal standpoint 与 authoritative revision 混为一谈。

Workflow owner 应在 dispatch 前把相对表达编译成 typed referent，并让下一阶段只消费已绑定对象：

```text
relative phrase + speaker/stage standpoint
+ artifact and field candidates
+ authoritative revision / event time
→ resolve to (artifact_id, field, revision, temporal standpoint)
→ unique: dispatch with alignment record
→ ambiguous: clarify | re-read | defer
```

resolver 只拥有 binding proposal，state machine 依据当前 authoritative head 决定是否可提交；字段名叫 `Previous` 不等于它就是当前操作语义中的 previous。显式绑定减少跨阶段 deictic drift，却增加 schema、normalization、migration 与 clarification latency；字段本身错误、revision 过期或 standpoint 丢失时，typed referent 仍会稳定地产生错误。因此高风险变更应同时保存原文、解析结果和绑定证据，简单且无歧义的单步任务仍可保留自然语言路径。

exact-v1 `arXiv:2609.12162v1` 用 10 个合成 base examples、三种 minimal-pair conditions、六个模型和 21 个 reasoning configurations 证明这种歧义足以让 draft–verify verdict 大幅变化，也显示 reasoning effort 并非单调补救。其正确 target 在所有例子中都落在名为 `Current` 的字段，单纯 field matching 也可能满分；rationale probe 又无法观察所有正确 verdict 的真实生成机制。这里因此只吸收 stage-bound referent identity 与 defer/clarify 边界，不吸收模型排名、成本比较或“结构化字段必然正确”的结论。<!-- source-family:SF-2026-ARXIV-2609-12162 -->

### 调用栈把 Context 与执行作用域对齐

程序与模型的边界还可以落到每个函数调用：caller 保存循环、必经检查与终止预算，模型只返回受声明 schema 约束的候选；活动调用读取祖先 frames，已完成子树向上交回摘要，完整 trace 另存而不每次重放全部历史。[受限 call-scoped 设计](https://arxiv.org/html/2606.15874v1#S3)将执行结构与本次可见上下文对应起来，但模型返回值仍会影响程序分支，类型解析成功也不保证判断正确。摘要仍可能丢信息，父层积累的子调用返回、frame 大小与递归深度都须独立限制，不能只凭 DAG 名称签出按深度恒定的 token 预算。调用、摘要、trace 驻留、重试与测试全计费；自生成函数通过现有 tests 也不授全域正确或新的 effect 权限。结构、返回证据或预算不合时，保留固定 scaffold、较完整原文和人工/独立 verifier，必要时停止递归；可探索节点的灵活性不替 caller 的执行、恢复与提交责任。
<!-- source-family:SF-2026-ARXIV-2606-15874 -->

子任务边界也可由同一个Agent显式维护，而不与程序函数或另一个执行者绑定：Open进入inline scope，Close提交returned result后回父scope，Next切同级，只有Spawn才另行委派。持久树仍保每个body及消息次序，下一次model context把已闭子树投影为返回结果，未闭祖先的描述与消息继续可见；因此“细分上下文”与“增加Agent”是两个独立决定。Close只记录Agent选择的生命周期边界，不独立证明结果正确或tool effect已完成。<!-- source-family:SF-2026-ARXIV-2610-37224 -->

[Spine的受限编译接口](https://arxiv.org/html/2610.37224v1#S4)以合法嵌套语法维护该投影，不能把parser接受当语义验收；summary或错误Close仍可丢关键事实。用result替换body仅保声明的共同serial prefix，实际cache还需相同tokens/设置及provider可用命中，不保证zero overhead。主suite有限容器/模型和小样本消融不排名所有ContextFolding/递归实现，ProgramBench GPT费用增加、Qwen SWE tokens增加及任务反侧均保。树存储/编译、边界判断、全部delegate/summary、恢复与独立工具质量回归都计费；边界、返回证据或净预算不合时，保原call-scoped、完整trace/固定scaffold和较少scope，不由结构树或局部峰值省token批准任务完成与普遍净省。

调用上下文还可比活动祖先frames更窄：policy只读取当前函数signature与显式变量namespace，先返回placeholder代码，遇到尚未定义的子任务再递归展开，直到primitive才执行。[ReCode的受限接口](https://arxiv.org/html/2510.23564v1#S3)把计划粒度与执行分开，却会在变量未显式保存时丢掉旧轨迹信息；共享namespace还须有作用域、类型和身份合同。max-depth只限制展开深度，不保证任意Python循环、重试或原子effect终止，traceback重试也不撤销先前副作用。teacher分别生成三范式并筛top40%改变数据质量/人口，较少pair或token不单独识别粒度控制因果；部分任务反退须保。生成/筛选、展开、变量驻留、全部执行与独立tests均付费，状态、权限或预算失配时，保原call-scoped/较完整trace、固定scaffold与外部verifier，不由一棵code tree批准无错执行或通用净省。
<!-- source-family:SF-2025-ARXIV-2510-23564 -->

递归委派的产物若需要跨模块复用，还可以维护一份全局已处理registry，而不让每个worker只凭局部历史决定重做：先从代码依赖提出module树，worker按本模块复杂度展开子任务，将已完成模块的位置登记，其他模块通过引用取得相应说明，父层再自底向上合成。[受限仓库文档分支](https://arxiv.org/html/2510.24428v1#S3)把动态任务树、子结果与跨模块引用位置分开，减少一次context承担全部repo的压力；登记只证明某位置已有产物，不证明代码行为已经完整覆盖或说明正确。Repo revision、依赖提取、模块划分、registry项与父子产物来源应共同保存，摘要不能取代可回查source。

深度与叶context上限能约束单条展开路径，却不自动限制全部分支、重读和修订工作，更不证明任意repo无重复或循环引用。将多种AST边合成depends-on还会丢失关系差异，official-doc导出的rubric也可能遗漏真实代码行为；共享生成者/judge和跨叶误差相关，不能把相似度一致或judge间std当正确概率/置信区间。解析、全部委派/跨模块重读、父层合成、rubric和judge、人审及版本维护回归都计费，部分语言/模型切片仍退。依赖、引用支持或总预算不合时，保留固定模块划分、较完整source、已验人工文档与独立代码核查，不由层次清晰或平均覆盖高批准无限规模和无漏文档。

<!-- source-family:SF-2025-ARXIV-2510-24428 -->

上下文组织还决定能用哪一种理想计算模型描述workflow。固定有限alphabet与常量大小的可辨状态，可抽象为finite automaton；严格LIFO且frame alphabet有限的递归记忆，可对应pushdown automaton；只有理想无界且可反复读写的memory才进入Turing-machine层级。[受限acceptor-language分析](https://arxiv.org/html/2510.23487v1)比较的是确定/非确定接受器识别的语言，忽略具体输出和概率，不是实际Agent任务成功、策略最优或现实无限算力证明。有限context与实现中的摘要会改变抽象，模型调用也不自动成为可靠transition oracle；状态/栈接口、预算、解析与恢复都要检验并付费。假设不合时，回到显式有限workflow、bounded frames和独立结果检查，不由理论表达能力批准工具权限、无错执行或可终止性。
<!-- source-family:SF-2025-ARXIV-2510-23487 -->

## 从一次性脚本到平台拥有的可编辑 DAG

状态边界明确之后，才适合改变流程的表达载体。线性脚本、调用栈、DAG、Notebook 与 Skill 不是一条谁必然替代谁的排名：它们分别减少重复控制代码、暴露依赖、容纳交互探索或摊销稳定步骤。选择依据应是需要公开哪部分状态、如何检查依赖，以及失败时是否能退回最后可信前缀。

自由代码生成适合探索新算子与一次性任务，因为它不要求平台预先拥有完整 operator catalog；但当结果需要被复用、可视化、协作编辑与恢复时，script 不再是足够的状态载体。更稳健的演进是让平台拥有带版本的 canonical DAG，Agent 只提交 typed mutation，backend 在 commit 前验证 schema、引用与无环性，executor 再用 run evidence 验证语义结果，visual editor 与 chat 只呈现同一 graph identity。

这条路线用 operator 生态约束换取可编辑性、审计与恢复；未知算子和短期探索仍可保留脚本分支。Skills 只是可更新的派生操作指南，既不拥有 DAG，也不能绕过平台验证。

数据分析workflow还可把每个节点表示为有schema的函数签名，再由模型生成并版本化函数实现，把执行结果物化成关系与tuple；样本执行、critic修订和向用户澄清分别留下输入与决策。[受限LLM-dataflow原型](https://arxiv.org/html/2512.11067v1#S3)保留函数版次及派生lineage，允许旧新结果并存，却不让类型、样本通过或人说OK成为真实语义保证。函数revision、输入tuple/schema、依赖粒度与输出物化须共同绑定，wide-dependency只有table-level时不能假造逐tuple解释，局部entity ID也不认证跨文档身份。<!-- source-family:SF-2025-ARXIV-2512-11067 -->

版本并存不等事务隔离、旧错误结果自动重算或副作用安全重放；逻辑上可并行也不代表当前顺序原型已取得并行收益。原单电影query、预写首view和模拟澄清只支持接口示例，不提供独立准确率或性能胜出。所有函数/profile生成、critic失败重试、人时、lineage驻留、materialization与必要重处理都付费。Schema、谱系或语义支持不合时，保显式查询/可信函数、原物化版本与人工/独立结果检查，不由DBMS外形批准自动全修、最低成本和开放任务正确。

若当前主要风险是把数据依赖藏在生成脚本中，可要求每个 operator 明示从共同表读取和写出的 key，让编译器在运行前解析连接；再在已有 operator 先检索和绑定，缺少匹配才合成，并用有界样本运行检验接口。[DataFlow 的受限构造](https://arxiv.org/html/2512.16676v1#S4)在这条路径上分开计划的依赖、实际函数实现和样本执行资格。同表 key 匹配只检查当前静态合同，不能批准嵌套字段语义、未声明的外部副作用、自由改序或跨 schema 版本复用；样本可跑也不等全数据满足请求。应冻结源表/列的版本及作用域、operator 读写声明与实现、每次编译和执行的产物，独立检查业务语义与写后结果。有限任务中描述匹配与参考代码评分明显不同，生成语料的下游指标也并非各类均优。全部检索、合成、编译、失败重做和目标数据回归均计费；依赖或副作用不能确认时，保已验 operator、显式查询和隔离的样本检查，不由 DAG 可编译或局部 judge 正分批准开放任务正确。<!-- source-family:SF-2025-ARXIV-2512-16676 -->

生成这份DAG的模型也可以先按图本身受训，而不只从最终任务分数学习：从成功执行筛出typed workflow作模仿，再对引用、输入、算子、关键节点或筛选参数作受控corruption，形成成功图与受损图的离线偏好对。[受限workflow-induction分支](https://arxiv.org/html/2607.00597v1#S2)将结构/参数编辑变成学习对象，但teacher成功与人工破坏不穷尽真实失败，图文本相似或可解析更不等执行语义正确。其主multi-turn检索实际先汇总最多4–5轮澄清再一次执行，不是每轮真实改图重跑的验收；local-edit指标与少量真人结果亦须独立保留。Teacher/成功筛选、corruption审查、SFT/偏好训练、澄清/执行及独立结果回归都付费，所报agent-token价格又排模拟user和leakchecker，不能代表实验全费。图/反馈支持、预算或最终任务失配时，保固定workflow、较窄operator库与平台静态/实际run检查，不由更高图相似或一次零错误样本批准开放任务可靠与安全热编辑。<!-- source-family:SF-2026-ARXIV-2607-00597 -->

运行中的DAG若仍允许模型改计划，还须把未来结构与已经发生的执行结果分开：一次编辑可先暂停新assignment，让已运行任务继续推进；仅修改允许变化的pending子图，再把编辑期间到达的完成/失败事件合并到新图，校验后发布同一revision并恢复派发。批量处理事件可摊薄模型编辑费，却增加等待与状态合并责任；无环、字段合法或一个全局锁都不证明新描述语义正确，也不让已派发任务被追认为从未执行。

[UFO3的受限编排分支](https://arxiv.org/html/2511.11332v1#S6)展示这份交接，但其模型检查把图修改/同步设为no-op、无环谓词恒真，不能为真实动态编辑或开放任务活性签字。事件、task/attempt、图revision与dispatch资格须共同绑定，执行进展不能被过时计划覆盖；会话断线后的failed/新任务也不等原effect未发生，原协议已将COMMAND列为非幂等。全部编辑/队列等待、同步与校验、模型/设备调用和外部结果核验均计费；提交、事件身份或故障支持不足时，保固定DAG、较粗串行编辑、显式未决effect与人工核验，不由persistent连接、局部checker或一次故障演示批准安全重放、无死锁和完整任务正确。<!-- source-family:SF-2025-ARXIV-2511-11332 -->

当 workflow 由多个并发参与者执行，单个全局图合法还不保证各参与者知道何时走同一分支。一条受限编译路径先把动作、消息和拥有者的 if/while 写成全局协议，再投影成各 lifeline 的局部程序；分支拥有者向需要继续执行的参与者发送专用控制 tag，接收方据此进入对应 continuation。控制消息拥有的是结构选择信息，不是用户授权或工具结果真值；去掉它们后再比较原协议的消息序列，才能避免把新增协调误作业务动作。<!-- source-family:SF-2026-ARXIV-2604-17612 -->

[MSC/ZipperGen v1 的必要条件](https://arxiv.org/html/2604.17612v1)限定有限参与者、可靠有序且无界 FIFO、可执行的类型正确局部函数，以及循环终止等前提。其有限完整执行的 partial correctness 与“前缀存在完整扩展”，不等于任意 runtime fairness、真实 LLM/tool 一定返回或任务成功；超时与不返回仍需平台处理。Projection、广播、队列和多模型调用付费，生成的子流程也须先验证/投影再显式返回结果；结构隔离不是 OS sandbox 或 side effect exactly-once。假设不能成立或实际调用失败时，保留显式 workflow、预算/超时和人工升级，不由 deadlock-free 名称跳过执行证据。<!-- source-family:SF-2026-ARXIV-2604-17612 -->

<a id="template-realized-graph-与-trace-不是同一个对象"></a>

### Template、Realized Graph 与 Trace 不是同一个对象

固定 code-defined template 便于审查、复现和强 verifier，仍是稳定 workload 的默认；但输入、tool availability
与 observation 变化后，同一个 template 可能在运行时选择不同 nodes、生成补充步骤或绕过无关分支。系统若把
三者都叫“workflow”，就无法区分设计改变、调度选择和执行失败：

```text
reusable template G_bar
→ runtime selection / bounded graph edit
→ realized graph G_run
→ trace tau = state, action, observation, cost
→ outcome and revision evidence
```

Template registry、runtime scheduler 和 evidence store 因而是不同 owner。Dynamic graph 用适应性换 structural
credit assignment、canonicalization、repair 和 drift recovery；API 稳定、operator space 小、verifier 强且
workload 重复时，优化后的 static scaffold 仍更可靠。Survey taxonomy 只能支持这套对象边界，不能提供
“dynamic 必然优于 static”的因果结论。

从实际业务轨迹提炼复用图时，还可以先切换工具可见性：业务执行阶段保留真实工具，摘要阶段撤去业务工具，只允许提交构图操作，把继续执行任务与描述可复用流程分成两种权限。摘要得到的是derived graph proposal，原任务成功、图结构有效与图在新测试中的完成率仍是三份证据，不能从一条passing trace直接发布workflow。[FlowMind的受限对照](https://arxiv.org/html/2602.11782v1)有测试率和联合成功率退步，提示/阶段与工具可见性共同变化也未唯一证明减轻认知负担。轨迹生成/筛选、摘要、构图、黑盒测试及开发调参均付费，部分输出token增加、累加调用时长不是墙钟；业务state、图版本、operator与独立测试身份需冻结。压缩遗漏、图质量或预算回归时，保留原trace、显式code-defined template和独立graph测试，实际effect提交继续由runtime当前权限与状态验收；这份发布纪律是工程边界，不宣称论文已实现全部promotion gate。<!-- source-family:SF-2026-ARXIV-2602-11782 -->

可复用图还可以来自一次真实修复，而不只从passing trace事后归纳：运行时将history、当前DAG与经验一起交给orchestrator，遇到错误或质量失败先暂停依赖下游，优先尝试已知修复，再提出节点替换、插入或参数修改；验证后的成功改图作为template候选，终态失败则抽取带条件的Pattern–Action经验。[CangLing的受限分支](https://arxiv.org/html/2512.15231v1#S3)区分了本次控制状态与两类后续复用对象，不让LLM诊断成为唯一根因、无环图成为可执行证明或历史成功直接批准新任务。图/工具revision、实际失败和改动、重验结果及派生经验须共同保留，Memory只给建议，当前runtime仍核前提、资源、权限和effect。全部专家流程制备、诊断/修复/重试、质量检查、记忆晋升与独立新任务回归均计费；已知workflow参与测试制备时不认证无额外专家支持的迁移。修复支持、记忆适用域或预算不合时，保原图/原trace、显式人工流程和有限停止，不由更高组合分或经验增长批准自主改变生产policy与持续单调改善。
<!-- source-family:SF-2025-ARXIV-2512-15231 -->

Workflow definition 的载体也可以从 code bundle 演进为 portable pattern artifact，但自然语言本身不是
runtime。更稳健的分层是：pattern 描述 roles、state transitions 与 invariants；shared semantic runtime 解释
它；deterministic hooks 继续拥有 sandbox、tool call、checkpoint、retry 与 verifier。这样 definition、run state
与 evaluator contract 可以分别版本化，也新增解释器漂移、prompt salience、runtime contamination 和跨 substrate
迁移问题。代码实现在线程、权限、性能或形式化验证优先时继续成立；小样本 benchmark 不能证明 prose harness
普遍优于 code。

Graph search 还可能被 operator library 的能力上限卡住。只搜索 topology，在 generic nodes 缺少 domain
procedure 时只是重排同一能力；直接同时生成 node 和 topology 又会让归因不稳定。一个分层路线是先从
validation evidence 提议 domain-specific node blueprint，逐 node 诊断 bottleneck 并有限修改 instruction/calls，
冻结版本化 library 后再搜索 topology。它新增小 validation set 过拟合、外部 search drift、logit-dependent
proxy 与 node semantics 变更风险；成熟人工 operator 和固定 library 在高审计场景继续成立。

工作流失败后的搜索还应先固定允许修改的层级，而不让归因文字直接取得整图编辑权：从实际step输出/失败日志提出局部prompt修改，只有受测停滞、诊断支持且owner准许更宽scope时，才尝试组件参数或chain结构。[受限分层优化分支](https://arxiv.org/html/2606.19605v1#S3)把失败证据、编辑范围与升级条件连在一起；启发式或LLM归因仍只是待验原因，prompt plateau不证明prompt空间已穷尽。候选须绑定parent、hypothesis、实际diff、可编辑层级和选择人口，保留原已验版本与独立任务回归；workspace目录和reviewer检查也不构成不可绕过的运行隔离。更宽检索/后处理/节点搜索带来的收益，不能全归优化器本身，三次局部均值与不同hidden/visible token上限也不能签同预算优越。全部失败试验、归因/审核、选择以及新增部署节点和调用均计费；权限、数据访问、诊断或净质量失配时，保固定library、窄prompt修改与人工结构评审，不让搜索停滞或更高aggregate分自动扩大编辑和发布权限。<!-- source-family:SF-2026-ARXIV-2606-19605 -->

没有gold的测试流还可把适应对象改成冻结solver外的可执行harness：在当前batch上从已提交代码生成多个任意程序编辑，运行后把tool输出、错误、artifact和有限probe交给judge，只从末轮分支选一个代码版本带到下一batch。[TTHE的受限分支](https://arxiv.org/html/2607.08124v1#S4)使用execution health、round-trip或public tests，而不是已知真实正确率；这些代理可以发现格式/执行故障，却可能共同接受语义错误，judge选错与候选根本没覆盖好方案也是两种损失。较好早代可被末轮规则丢弃，同batch适配后再计分是transductive，不证明下一batch或真实部署改善；单run、更多分支/角色prompt及非compute-matched预算也不授搜索独有因果。全部候选生成、probe、重执行、代码状态和独立回归均计费；trace被截断、代理失准或净质量回退时，应保可恢复parent、固定harness或可信留出验收，不能让无错误运行或judge偏好自行扩大工具权限与发布资格。<!-- source-family:SF-2026-ARXIV-2607-08124 -->

Harness优化的输入经验也应当是可选择的版本化对象，而不是任务池扩大就把全部轨迹塞给optimizer。[一种受限搜索](https://arxiv.org/html/2610.28815v1)从同一parent按经验质量与覆盖的不同prefix规模各生候选，再让候选和受保护parent在同一累计task批上竞争；早淘汰省后续评价，只有严格经验提升才晋升，更新后重新收轨迹。这增加judge/ranking、候选生成与回放费用，也有train/validation混合评分和选择过拟合；覆盖函数的近似保证不等任务收益，parent未被淘汰也不等跨轮性能必不退。原实验的池扩大同时扩大budget，固定audit少验证也不证明完整工作流免费。经验噪声、分布漂移、评价或预算不可信时，保留固定harness与独立holdout回归，实际工具权限和effect提交仍由durable runtime拥有，不能让候选自报分数签发部署。<!-- source-family:SF-2026-ARXIV-2610-28815 -->

<a id="条件化机制分支与共存边界"></a>

### 表示迁移不能绕过原执行合同

把既有流程迁往可编辑图或自改进 harness 时，首要问题不是新载体能否表达旧文本，而是原来的状态、失败出口、工具权限和验收义务是否仍有对应物。可逆适配允许在新路径失配时回退原 executor；无法观察或复现旧语义的 opaque harness，不应直接开放自动改写。各机制的成立条件与反侧仍在相应正文，章末只保留来源与审阅追溯。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-24598:start -->
expert LLM workflow 迁移到 self-evolution 前应先做 convertibility taxonomy、reversible adapter 与 rollback，不直接改写 opaque harness。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-24598:end -->

### External Orchestration 是条件分支，不是默认答案

当完整 procedure 能放入 context、步骤少且副作用可控时，模型在上下文内 self-routing 可以减少 graph fragmentation 与额外 routing calls。约束变化到长运行、外部事件、不可逆副作用或可恢复性后，durable workflow state、idempotency、audit 与 restart 仍必须由外部 owner 提交。In-context 路线用更高 token cost 和更弱恢复能力换简化控制面；外部 graph 则用工程复杂度换确定性，两者按 procedure size 与 effect risk 共存。

<!-- source-family:SF-2026-ARXIV-2604-27891 -->

### Notebook 可以成为 Versioned Workflow，而不是一次性 Transcript

当网页/API 漂移时，只保存自然语言经验容易丢失可复算步骤，只保存代码又可能在新环境直接失败。版本化 notebook
把每一步的 observation、action、code、precondition 与 validator 固定为 durable state；执行 Gate 先验证当前环境，
满足条件时运行代码，不满足时只在本地 step 内回退自然语言重新规划，而不是让整条 workflow 静默漂移。

Notebook owner 只拥有可复用 procedure，真实 browser/tool state 与 effect receipt 仍属于环境和 Workflow。
它用更多 step metadata、validation 与 migration 工作换可审计复用；短任务或环境稳定时，普通脚本/显式 workflow
仍更简单。现有 WebArena、Mind2Web 与 GitLab lifecycle 结果不证明跨任意网站、权限或版本可移植。

### Notebook 的 Reference Run 必须从干净状态开始

交互式 notebook 允许任意执行顺序，方便探索，却把隐式 cell state 留在内存里；“当前输出正确”不能证明别人从头执行能得到同一结果。可提交的 notebook workflow 应把 empty-store、top-to-bottom run 作为 reference，并为每个 cell 保存 read/write receipt。只有依赖图与当前状态一致时，增量执行结果才可晋升为 artifact；否则标记 stale 并触发 clean rerun。

这种做法减少不必要重跑，却不能自动建模外部 side effect、随机性、并发服务或隐藏文件。检测到这些边界时应回退到容器化 clean execution，并把 seed、环境、外部输入和写入目标纳入 run identity。传统“每次全部重跑”在规模较小或 side effect 无法可靠捕获时仍然更可信。

<!-- source-family:SF-NOTEBOOK-REPRODUCIBILITY-STATE-GATE -->

### 稳定 Procedure 可以编译为 Skill，但 Workflow State 不能一起隐藏

反复把完整历史塞进 prompt 会让 context 随任务增长。稳定 procedure 可以通过训练或封装迁移到 learned module，只向模型暴露固定大小的 skill interface；但 run state、输入输出、版本、失败与补偿仍必须由 deterministic workflow 持有。learned skill 负责 proposal，不拥有事实提交。

这减少 token 与重复推理，却把可解释性和更新治理转移到 module artifact。procedure 漂移、版本不匹配或验证失败时回退显式 workflow steps；低频或高风险流程继续保留可读 DAG 更合适。

<!-- source-family:SF-FROM-HISTORY-TO-STATE-CONSTANT-CONTEXT-SKILL-LEARNING-FOR-LLM-AGENTS -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-20839:start -->
Galaxy agent 将成功/失败 workflow trace 经 process verifiers 转成 tactic library，inference executor 先检索 tactic 再构造 DAG、绑定数据、监控与生物验收；workflow owner 保存 typed artifact/provenance，失败时回到无记忆或 reflection。代价是 tactic 污染与 domain verifier 成本。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-20839:end -->

不必把整条旧流程一次编译成黑盒Skill：对可观察的GUI，可把已核before/action/after存为transition，图保状态/selector，文本保intent与typed slot；当前任务和liveUI先提出候选，再决定原payload可复用、明确值可改写，还是证据不足拒绝且不执行。[受限逐边复用分支](https://arxiv.org/html/2610.31712v1)要求改值时连同预期postcondition一起更新，precheck后只执行一步，postcheck失败就在本episode封该边、回同base并重新观察；同页面或一次历史成功都不能补出当前对象、数量或许可。它保住仍有效的导航，却增加检索、刷新与检查费用，也不撤销已发生effect；原伪码是方法规格，未知元数据、快速UI及TOCTOU仍须独立验收。速度只取双方成功的配对，实机汇总乘积不等fullcontroller实测成功率，构建记录的摊销另计；槽值/目标不明、权限dialog或成本不合时，保留显式步骤、base策略/人工，而不让偏好记忆自动填高风险参数。
<!-- source-family:SF-2026-ARXIV-2610-31712 -->


#### 重复 Trace 可以离线编译，但 Solver 仍是受限 Artifact

重复调用 LLM 处理结构稳定、具有精确 verifier 的任务，在线成本高且每次都重新探索。可把多条 reasoning trace 离线归纳为版本化 symbolic solver，在线先运行 solver，未覆盖或验证失败时再调用 LLM；这把部分一次性推理成本转成可复用构建成本。solver 只拥有候选求解权，workflow state、effect commit 与最终正确性仍分别由编排器和 verifier 持有。

编译分支要求保存 DSL、训练 traces、induction 版本、覆盖域和 verifier，并承担 run-to-run 波动、过拟合及错误程序复用风险。任务开放、输入越界或 verifier 不充分时，应回退动态 planning/LLM。`arXiv:2605.05485v1` 只覆盖两个受约束 DSL，且包含 best-run selection；它不证明开放任务可被通用编译，也不证明生成 solver 天然正确。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05485 -->

当重复流程的检查项、状态更新与终止条件可枚举时，还可先从对话抽出observed state与未确定belief，用采样成本/转移估计求检查policy；已知分支由模板和工具真正执行，未知或越界状态带原history交回LM。[BellmanLM的受限流程](https://arxiv.org/html/2610.24871v1#S3.SS4)把“按计划做完检查”与“继续自由生成”分开，但最优只属于假设成立的估计过程，状态alias、漏读与分布漂移会改写它；缺少新state的经验饱和也不是覆盖证明。部分任务收益并非更优检查顺序，调用更少仍可用户轮次更多，开放内容任务未必受益。规则/reader、全部构建轨迹、求解、人工审计与运行fallback均计费；覆盖、成本或终止支持不足时保原LM、显式checklist或人工步骤，不由policy表批准真实world最优、完整事实或新动作权限。
<!-- source-family:SF-2026-ARXIV-2610-24871 -->

### Skill Graph 必须下沉为可提交的 AtomicOp

把完整 procedure 作为一段 prompt，在步骤少、环境稳定时最直接；把它固定成单层 DAG 又会在同一高层 skill 存在多种实现、局部恢复路径或版本兼容约束时迅速膨胀。分层 skill graph 可以保留高层 procedure，同时用 `AtomicOp` 表达最小可检查动作，并用 decomposition、temporal、compatibility、support 与 recovery 等 typed edge 描述它们的关系。

Planner 只提出要采用的 skill 和相关子图，Workflow owner 必须将其 ground 到当前 tool/action schema 的 AtomicOp，冻结输入、前置条件与依赖，再在每个 effect boundary 写 checkpoint。失败后首先沿 recovery edge 回到最近可验证状态；恢复边不存在、前置状态已变或补偿不可证明时，升级为重新规划或人工处理。高层 skill 因此是可复用意图，不是可直接提交的 action authority。

图结构换来局部展开与恢复，也引入图抽取错误、edge stale、schema version drift 和错误 recovery loop。环境简单或 procedure 短时，显式线性步骤/DAG 仍更可靠；图身份、AtomicOp 映射或 checkpoint evidence 不完整时应回退人工维护的 workflow，而不是让模型补猜缺失边。exact-v1 的三个环境只能支持该机制在所测任务中的可行性，不证明自动抽取的 skill graph 跨版本可复用。

<!-- source-family:SF-2026-ARXIV-2607-25853 -->

图还可以约束 Skill 的优化空间，而不只是展开执行步骤。对固定模型与 harness，可把共享的 global guidance、可复用 node instructions 和带 applicability condition 的路径分别保存：guidance crossover 保留一方 graph，graph crossover 保留一方 guidance；mutation 则分别修订 guidance 或 nodes/paths。失败 trace 只用于提出修改，固定 validation set 选择 population，独立 test 保留到最后。这样的 graph 仍是交给模型阅读的自然语言 artifact，不是拥有动作提交权的 runtime；其 schema validator 只检查引用/声明结构，不能证明 instruction 正确或 effect 获准。

判断结构收益时，应同时控制优化器与消费表示。GraphSkillEvo 的对照保留 guidance 与 node instructions、只去 workflow 组织，所测五任务均回退；另一组保持 population 与每代新候选数，分别去 graph、mutation 或 crossover。它支持局部结构/搜索分工，不证明任意图优于文本，格式/token 长度也未因此完全排除。三次优化与两个模型的结果仍有 LiveMath 反退；较低总优化 tokens 不等于各任务都更便宜，ALFWorld 等任务反而更高。反复 validation、生成/校验、执行与 schema 维护都有成本，算法的校验失败重生成没有固定重试上限；工程上还需限定预算并保留旧文本/人工维护 workflow，而不把合法 graph 当生产可靠性保证。 [必要机制与反证](https://arxiv.org/html/2609.21749v1)。<!-- source-family:SF-2026-ARXIV-2609-21749 -->

## 从 Agent Trace 编译 Workflow 需要可归因的数据依赖

人工流程可以显式声明依赖，从日志归纳则必须补上证据门。发布例中，“检查结束后紧接着发布”只是一次观察；只有发布参数确实消费了该检查产物，才能把它编成数据依赖。否则编译器可能把一次偶然顺序永久化，或因删掉看似无用步骤而丢失授权检查。

编译后的流程还需要一个 versioned policy graph，记录每个节点允许的 action、前置证据、预算、审批与失败转移。DAG 只说明依赖顺序，不能表达谁有权在何种状态提交 effect；policy graph 变化后，旧 checkpoint 必须重新做 capability/admission 检查。它增加治理状态，却避免把“路径可达”误当成“动作获准”。<!-- semantic-body-binding:SF-2026-ARXIV-2608-19861 -->

重复轨迹中同时包含稳定流程、探索、重试和偶然顺序；若仅按事件相邻或高频共现固化 DAG，会把相关性写成错误依赖。更稳妥的编译器只在 consumer 参数能够唯一追溯到 producer output 时建立 hard edge，并把常量、用户输入、复制、变换与残余 LLM 决策分开；证据含糊的边保持 suspected，运行时继续动态决定。它用额外 provenance 分析和较少的静态并行机会换取可审计复用；一次性任务或高度开放流程仍适合保留 Agent 规划。`arXiv:2608.02680v1` 在作者 trace corpus 上支持该机制，也主动披露部分结果不可复现，不证明编译后的 workflow 在开放域完备。<!-- source-family:SF-2026-ARXIV-2608-02680 -->

Observed trace 与 induced workflow 也必须保持两个身份：前者是某次执行的事实记录，后者是从多个记录归纳出的可重用程序。每条推导边要保存支持样本、反例和 compiler revision，并在 replay 中产生新的 evidence；不能把一次观察到的顺序直接升格为规范控制流。归纳提高复用和并行机会，却会固化隐藏依赖，证据不足时应保留动态 Agent 决策。<!-- semantic-body-binding:SF-2026-ARXIV-2608-20319 -->

怎样发现图里其实没有新增证据？设一次运行有读工单、查条款、生成草稿、提交四步。若一律假设每步依赖之前所有步骤，就会画出 1 + 2 + 3 = 6 条边，换成任何四步运行也一样。日志直接显示的读取、额外埋点记录的读写、按假设补出的边应分别保存。前两种能把复查缩到具体输入，但一次读取也不证明它决定了输出；记录不全时扩大复查范围，不能从缺边推断可安全跳过。

[依赖结构实验](https://arxiv.org/html/2606.22741v1)用工具调用、编程、网页操作等六组语料预测整次运行是否失败。在各组内部，相比只看步数、调用、决策和参与者数量，逻辑回归加上按规模归一的依赖特征，只在规模预测力较弱的三组有明确增益。每次合并五组训练、留一组测试，单用观察所得依赖特征的 ROC-AUC 为 0.551～0.662。这说明依赖本身有信号，但要决定值不值得额外记录，还得问它在步数等信息之外多告诉了我们什么。

看附录 D 表 2 留出网页组的对照：只用规模特征，ROC-AUC 为 0.766；保留规模特征，加上观察到的依赖，反而是 0.649；把这些依赖换成按全历史假设补出的边，更降到 0.288。可迁移的信号不一定提供增量，把假设当成观察甚至可能把风险排反。整次失败的排序信号可以提示优先查哪一条轨迹；具体步骤的定位另有限定语料，不能据此认定跨任务的故障原因，更不能据此决定哪一步可重发。

<a id="从局部结果到可执行的系统边界"></a>

### 可重放规则与补丁交接：两类具体载体

下面两类产物分别复用可重放推理与跨版本补丁；共同点只是执行证据需要绑定到实际规则、依赖与人工升级出口，不能把一个领域的成功自动借给另一个领域。

<!-- body-source:SF-2026-ARXIV-2606-22485 -->
自由文本日志能说明 Agent 说过什么，却不便复算结论。以[可重放的逻辑轨迹](https://arxiv.org/html/2606.22485v1)为例，模型选高层工具，依赖解析器补齐必需的前置调用，再把调用、参数及模型合成的数据处理规则按序写成 Vadalog 程序。固定输入事实与工具语义，复查者能沿规则重算派生事实，省去再次采样解释；这不要求重发曾经改变外部状态的请求。输入快照或语义无法固定时，保留原始证据，把动态查询另记为新观察，必要时人工核查。

如果模型写错筛选条件，程序也能稳定地复现错误。在论文的 Bank 问答上，采用 Llama-3.3-70B-Instruct 时，规则方案的精确匹配率为 0.50，低于模型直接通过 MCP 使用工具的 0.58；作者将差距主要归于语法成立但语义错误的规则。可复算的价值是能找到并检查这条规则，代价是生成、保存和复核程序，不能从这组金融数据推到任意实时工具的正确性。

<!-- body-source:SF-2026-ARXIV-2606-22704 -->
补丁跨版本移植恰好相反：上一步通过后，下一步的输入环境就变了。[跨版本交接实例](https://arxiv.org/html/2606.22704v1)把候选补丁和检查材料带到下一个目标版本，按该版依赖与接口重新适配，逐版执行测试、核验语义，失败证据反馈给修订者。能够应用只说明文本变更落下了。论文报告的发布流程中，每份补丁发布前仍经人工认证，不是只有测试失败才交给人。

把这条交接做成可回滚状态机时，工作流应把版本、候选、测试依据和独立审阅结果一起保存。新检查未通过，就停在上一个可信候选，保留失败材料交人工裁决或改走人工移植；可退回的是受控代码和候选状态，已经发生的外部效果并不会撤销。逐版测试与人工复核都要付费，已公开修订还可能出现在模型训练材料里，不能从以 npm 为主的有限样本推得所有版本语义等价或供应链安全。

### Toolspace 变大后，Schema 与执行中间态不应都塞回 Prompt

工具很少时，eager loading 全部 schema 使模型一次看见完整 action space，状态少、重试简单，也便于人工理解。多个 server、数百个 tools 和长轨迹出现后，反复搬运 schema 与中间结果会占满 Context；把所有内容继续交给模型记忆，也混淆了 capability discovery、execution state 与 durable workflow state。

更可扩展的分层是：

```text
tool/server registry
-> lazy server and schema discovery
-> authorized tool materialization
-> sandboxed persistent interpreter / workspace
-> durable workflow event and outcome verification
```

Prompt 只携带当前决策需要的 schema 与 evidence；registry 拥有 tool/server revision，sandbox 拥有变量、process 和 filesystem state，Workflow 拥有 transition、budget、approval 与 side-effect record，Evaluation rubric 则是另一份版本化状态。Persistent interpreter 可以用代码保留循环和中间对象，减少 token 搬运，却把成本转成 process lifecycle、tenant/credential isolation、replay、resource leak 与 recovery。Lazy discovery 也可能漏召回或返回过期 schema。

这不是 eager function calling 的单向替代。工具少、权限敏感、stateless retry 或完整 action visibility 更重要时，预加载 schema 仍合理；只读检索、固定 workflow 和不允许任意代码的 executor 也是更窄、更易审计的分支。尤其要避免把 LLM rubric 分数当作 authorized execution 的正确性证明：schema 找得到、程序能运行和业务结果正确是三个不同 Gate。

## 从可重放执行到受控搜索

流程可恢复之后，才有条件把“尝试不同方案”变成系统机制。与单条生产执行不同，搜索可以同时保留失败候选、预测状态和尚未通过验证的分支；它们必须有自己的身份，不能混入当前权威状态。下面先固定试验环境，再编译任务约束，最后讨论候选生成、评价、晋升与发布。固定流程仍是无需探索时的基线。

### Offline World 是可验证的数据工厂，不是 Live Workflow 的替身

真实 Web、企业 API 和多人环境带来 freshness、rate limit、side effect 与不可复现实验；直接用它们生成大量
Agent trajectory 贴近部署，却很难区分 policy failure、环境漂移和临时网络故障。可以先冻结 corpus、tool
schema 与 transition function，构造 deterministic offline world：

```text
versioned corpus and search / visit actions
→ teacher trajectories with exact URL / artifact lineage
→ executable answer rejection and trajectory filtering
→ accepted dataset version
→ student SFT / RL iteration
→ shadow replay and live canary before deployment
```

确定环境降低生成成本和 variance，也把范围锁在 snapshot 内：它不证明 live-Web freshness、动态页面、权限变化
或真实 tool failure 下的 transfer。Teacher bias 和 rejection gate 还会让 evolving dataset 越来越窄；每轮必须
保存 teacher/student、corpus、tool、filter、accepted/rejected samples 和 split identity，避免 self-evolution
读取测试证据。Offline world 适合训练和回归，live shadow/canary 才拥有部署 promotion authority。DeepSearch-
World 提供 Wikipedia search/visit 的实验性案例；ABot-AgentOS 的 split-gated evo-asset 则补充了 candidate 只能
从后续 split 生效的治理边界。二者都不支持把离线 benchmark 结果外推为开放环境 Agent 能力。

当离线环境从真实网页重建时，snapshot还应保存每份source evidence对应的interaction state，而不只保存页面外观。[WebAnything的受限流程](https://arxiv.org/html/2610.37786v1#S3)让builder生成候选后冻结artifact，由不写该候选的checker分别检查source fidelity与可执行functionality；看起来像原站、能完成给定任务和保留原站行为是三种不同证据。若已知期望行为却实现偏离，可以repair；若对应state的原始证据不足，应先定点recapture，而不是让builder猜测缺失功能后自证。历史229对并非同一candidate的严格对照，只有一组严格candidate/语义匹配；39处支持缺陷、18个reverified issue与新增任务数也不构成独立成功率或recapture因果效果。取证/重访、候选构建、冻结验证、修复与全部solver训练都计费，真实页面权限/漂移与长期维护仍未验。来源、state或oracle不合时保原证据、Unknown与可人工复核的离线snapshot，不由任务通过或fidelity评分批准live环境等价。<!-- source-family:SF-2026-ARXIV-2610-37786 -->

#### Learned Environment Transition 是可撤销分支，不是事实提交

冻结的 deterministic offline world 适合回归，但构造每个昂贵 data-science operator 的精确 simulator 仍可能比执行本身更贵。一个条件分支是由 router 判断 transition 应真实执行还是由 learned model 预测：编译、轻量检查和高风险步骤继续走 authoritative environment；训练、搜索等昂贵步骤可以先产生 provisional next state。

这改变了 workflow state 的类型。simulated result 必须标记 model/version、input state、uncertainty、expiry 与 validation obligation，只能进入可撤销 speculative branch；它不能直接覆盖 observed artifact、释放外部副作用或成为 release evidence。发生长链累积误差、rare transition、router uncertainty 或 distribution shift 时，必须回到真实 execution 并 reconcile。

这种路线以 simulator approximation 换 execution cost，也引入 model exploitation、plausible-but-wrong feedback 和 training/inference coupling。真实环境便宜、transition 可缓存或 correctness 优先时，直接执行仍更合理。当前证据局限于 data-science benchmark，不证明 learned transition 等价于真实 compiler、training job 或外部系统。

真实评估昂贵、下一轮提案只依赖它的标量反馈时，还可在评估飞行期间，用预测分数暂时补一层历史，提前计算下一候选；真实反馈到达后，再按预测误差决定保留候选或仅重做提案与评判。[受限优化调度](https://arxiv.org/html/2606.25207v1#S4.SS3)采用这种一步重叠，但“分数误差小”不等于真实历史下仍会选同一离散动作，也不证明搜索质量无损；真实分数必须与预测值分存，不能把容差通过当成 observation 真值或安全授权。阈值应连同反馈尺度、零值处理、任务与候选身份验收，在线调阈值只提出近似调度政策，不授自动质量保证。全部被丢弃提案、judge/tuner、缓存与资源争用仍计费；训练时长重放也应与现场执行分账。反馈不稳、动作有不可逆影响或净质量/等待不合时，回到真实评估后的串行提案，不由重叠了等待批准零代价或轨迹等价。<!-- source-family:SF-2026-ARXIV-2606-25207 -->

推测分支也可以全部真实执行，只并行尝试彼此隔离的环境准备方案，而不预测next state。先按基础镜像、runtime或包管理路线分出互补strategy；某条命令疑似失败时，再并行执行原命令与修复命令，按真实结果选择继续分支。[一个受限构建系统](https://arxiv.org/html/2610.33129v1)在这两个粒度探索，以首个agent自行commit的分支结束竞争；这不是外部构建/测试已成功，落选分支的外部副作用也不能靠丢弃workspace撤销。并发上限、取消、分支身份与后续独立验收须保留，所有候选执行和模型调用都计费；command fork的局部增益很小且某些模型API费更高，已解任务人口变化还限制时间比较。环境不可隔离、资源争用或收益不足时，保留串行真实尝试、固定低并发与独立结果验证，不把first-commit或更短局部时间当成功率或净费用保证。<!-- source-family:SF-2026-ARXIV-2610-33129 -->

真实并行分支还要经过共享host的命令准入，而非收到tool intent就全部开跑：可让agent同时提出CPU、memory与I/O需求，把shell command入队，由runtime结合实际usage和已保留资源择时派发。[受限shared-host分支](https://arxiv.org/html/2611.05269v1)对memory保peakreservation，对CPU/I/O用窗口平均与新入队需求错峰，并以历史实测校正模型hint；这把任务内短暂峰值和整个task静态占额分开，却不让模型预测成为硬资源证书，soft oversubscription也不保证公平或无饥饿。

若准入失准，恢复仍须明确对象：只snapshot rootfs并以声明的recovery commands重建后台进程，不等checkpoint全部内存，更不能撤销外部effect；模型称幂等也不授自动重放权。有限低内存单host对照预先排除了未完成任务，I/O未成瓶颈，较多成功/命令吞吐和低rollback频率不签所有负载净收益。采样/等待、checkpoint空间与长尾、终止/重建/重试和独立结果验收均计费，应保queued/admitted/running/retried身份和已发生effect；hint漂移、取消或不可逆副作用不清时，保静态reservation/较低并发、硬配额与显式恢复，不让agent不可见的重排重试冒作完整透明事务或零失败。<!-- source-family:SF-2026-ARXIV-2611-05269 -->

等待还可以发生在验证器而非环境执行器：节点先产生候选输出，验证异步读取这份固定版本，下游可在额外计算预算内先消费它运行，但这些结果保持provisional，不能释放不可撤销的外部效果。[受限workflow分支](https://arxiv.org/html/2511.00330v1#S7)将验证放置、验证器选择和前跑深度分别决策：先以故障注入及拓扑提出值得验证的节点，再用离线任务质量/费用训练选择器，最后按验证等待与可能丢弃的后继成本限制前跑。故障敏感度不是自然错误概率，末端或高fan-in优先也只是受测人口下的策略；选择器不因预测某种verifier划算就获得事实或提交权限。

验证修订到达后，应沿依赖关系失效并重跑受影响后继；只有能核实修订不改变特定消费者所需语义时，才可保留原前跑结果。词面相似或judge说两答案一致都不证明任意tool参数、状态或副作用等价；文本任务中校准的近似复用不能直接搬给代码、数学或真实写操作，无法隔离/撤销的动作应等验证和外部授权。离线故障注入、选择器与全部验证调用、前跑失败/回滚重试、状态驻留和最终独立验收均付费，fast-path执行结束也不等最终已验证结果可交付。验证器、等价判定、资源争用或净质量费用失配时，保留串行验证、固定可信verifier与完整依赖重跑，不由少等待或高平均一致率批准正确性、零副作用和服务SLO。
<!-- source-family:SF-2025-ARXIV-2511-00330 -->

若下一节点的第一份模型请求可以在不改变应用状态的条件下准备，还能在路由选择期间只提前发出这份请求，而不先运行整个候选节点。[Jac 的受限编译分支](https://arxiv.org/html/2611.21298v1#S4.SS3)把模型调用、节点代码与共享状态绑定到共同执行表示，沿依赖和 alias 保守收集读写及外部效果；缺少可信 summary 或无法证明准备有界、无应用效果时，就不投机。提前响应只私有缓存，不执行其中工具；原调用到达后须用当前状态重建完整请求，连同模型/设置/消息/schema、绑定对象及本次访问身份一起核对，只有就绪未消费且一致的结果可用一次，否则不等它、按原路径调用。这个条件性论证保留原程序允许的应用行为，不承诺相同响应概率；还假设额外请求不改变正常请求的可用性与结果，不能忽略共享配额或调度干扰。分析与状态捕获、预测、错投请求和全部回归均计费；效应 summary、身份或净预算不足时，保串行准备与原调用，不由请求看起来相似、少代码或局部等待减少批准业务无副作用与生产净速。<!-- source-family:SF-2026-ARXIV-2611-21298 -->

## Evaluator-Driven Search：可执行反馈如何变成 Workflow

发布例若扩展成“从多种配置中找更好的一个”，就同时多出了选择偏差与资源竞争：某个候选在本次测量更快，不代表它满足全部约束或未来仍更快。搜索控制层可以扩大提案空间，但任务定义、评价人口、实验谱系和发布权必须留在候选之外。以下所有优化都叠加在前面的 durable/effect/approval 基线之上。

### 在搜索候选之前，先把问题编译成可执行 contract

自然语言 intent 编译成 workflow 时，输出不应只是步骤列表，而是一组 typed artifacts、data/control dependencies、version/approval constraints 与 failure transitions。编译器可以提出结构，runtime 和人类 owner 仍决定是否提交；歧义无法消除时保留动态 planning。更强 IR 提高复用和静态检查，却以 schema、迁移和误编译风险为代价。<!-- semantic-body-binding:SF-2026-ARXIV-2608-21341 -->

同一份流程配置跨runtime消费时，还须保留结构中两类不同的边：control edge只决定接下来允许走哪条分支，data edge才把某个producer的输出字段绑定给consumer；循环中“最近执行的producer”与未显式连接时的共享名称空间，也属于执行语义，而不是JSON字段能解析就已一致。[这一受限交换表示](https://arxiv.org/html/2510.04173v1#S2)将component引用、嵌套schema和工具位置序列化，再交native实现或translation adapter解释；它允许环却未启用并行，last write不能继承并发合流或原子性保证。移植须一起保存消息角色/身份、flow与conversation状态的可见性、覆盖次序、终止及错误/重试约定，并回到真实executor检查副作用权限。Schema、adapter/插件维护、迁移回放、真实工具及失败路径回归均计费；首稿未验证跨runtime行为一致性，conformance和更多连接能力仍是未来工作，不能从RAG样例可运行或表示通用批准迁移无损与净省费。语义无法共同表达时，保留原runtime、较窄共同子集与显式拒绝，不让配置转换替代行为和effect验收。

<!-- source-family:SF-2025-ARXIV-2510-04173 -->

重复执行同一个网页任务时，结构稳定的流程可以先编译，再由确定 runtime 消费，而不必每一步重新询问模型。一条受限分支把清理后的 DOM、当前 URL 与 intent 编成 declarative blueprint，人工接受/修改后才执行；semantic selector 绑定当前接口，DOM mutation/network-idle 等待只判断就绪，不授业务动作正确。设计上，缺元素、超时或输出 schema 不满足可触发局部 selector healing，但在线自动修复仍是未验证的未来分支；模型只能提议定位修复，原控制流和副作用提交仍由 runtime/批准者持有，失败时应停下重新审批。<!-- source-family:SF-2026-ARXIV-2604-09718 -->

[一次编译与异常修复的必要对照](https://arxiv.org/html/2604.09718v1)只覆盖有限企业 extraction、form 与 fingerprinting；执行准确率以成功 blueprint 为条件，HITL 补救不计作纯自动成功。静态结构下可以摊薄规划费用，DOM 清理却可能丢条件，selector 可解析也可能指错对象；UI 波动增加重编译/修复调用，因而“平时零模型调用”不是任意重跑固定总费用。预处理、compile、人工检查、browser/network与异常恢复均付费；改变控制流、权限或无法证实的新目标时，应停下重新审批/规划，保留成熟脚本或有界在线 Agent，而不由旧 blueprint 自动取得新动作权限。<!-- source-family:SF-2026-ARXIV-2604-09718 -->

反复失败的流程还可先学习局部patch，再将已接纳patch按固定顺序结晶成确定artifact；学习期暂停环境，LLM只提typed编辑，经静态检查、有限replay和相对当前流程的任务收益验收，部署再关闭模型、优化器与检索bandit。[SCBT的有限对照](https://arxiv.org/html/2610.25455v1#S7)同时暴露门控反侧：若把环境原已造成的违例全归候选，absolute拒绝规则会丢有效恢复，本文相对违例修正仍是未来工作。给定同一telemetry的确定重tick不等真实闭环确定，headless单vehicle/两失败类也不证明物理安全。提案、调参、全部replay/库与冻结回归均计费；环境支持、patch冲突或验收不合时保手写流程/既定abort与重新审批，不由零在线模型调用批准新任务或副作用权限。
<!-- source-family:SF-2026-ARXIV-2610-25455 -->

当需求包含“某事件之后，在一段时间内没有发生另一事件”，typed IR 还必须表达**否定的观察边界**。缺少事件并不立即证明事件不会发生；负条件应绑定有限 `within` 窗口，只有到窗口结束时才允许 accept。一个受限实现先由 LLM 提取带实体和时间的事件，再把 pattern 编译成按实体推进的确定 NFA；LLM拥有抽取 proposal，automaton 持有已编码的匹配与时间状态，两者不共用事实裁决权。<!-- source-family:SF-2026-ARXIV-2604-03855 -->

显式边界让流程更可执行，却引入抽取漏项、时间归一化、pattern误编译与窗口等待成本。作者静态临床 notes 实验只支持这组事件提取与匹配分工，没有验证通用实时流的 watermark、晚到事件或 exactly-once 保证。不能确定事件完整性或时间次序时，match只能保留为诊断，不应发布“未发生”的确定结论；有限静态任务和容易人工审计的需求仍可用更简单规则。第76章拥有证据抽取/检索，本章拥有从受信事件到有界 workflow transition 的执行合同。

Evaluator-driven search 隐含一个容易被忽略的前提：系统已经知道在搜索什么、哪些变量可以
改变、什么约束绝不能违反，以及怎样判定一个候选更好。若这些内容只存在于自然语言 prompt
中，后续即使拥有强模型和大量搜索预算，也可能在错误的问题上高效优化。

因此应把 **problem compilation** 与 **candidate search** 分成两个边界。前者将业务意图提升为
typed、machine-checkable 的 task IR，至少绑定：

- decision variables、domains 与可组合的 policy primitives；
- objectives、hard constraints 与冲突处理规则；
- simulator、trace、metrics、baseline 和 evaluation budget；
- workload、hardware、software 与 policy version identity；
- 不可由公开证据补全的字段，以及需要人工批准的默认值。

AtumAI 是这条机制的实验性案例：Task Compiler 先产生形式化 specification，并用 deterministic
critic 拒绝 unsupported number、undefined variable、unit mismatch 与不可执行 constraint；
可迁移的 control passes 再声明 applicability 与 evidence，由 projection 绑定到当前任务字段，
最后才进入生成、surrogate filtering、evolutionary search 与高保真 simulation。这种分层把
“模型提出候选”与“系统定义可行域”分开，也让每项 objective 和 constraint 是否被候选机制
覆盖成为可审计 obligation。

但编译器不会凭空获得 ground truth。Playbook 中的默认假设可能被继承，critic 只能检查已经
编码的不变量，surrogate 和 simulator 还可能使搜索过拟合虚拟环境。论文在 placement、scaling
与 power management 的模拟任务上提供机制证据，并没有证明生成策略可以直接进入生产。
部署前仍需要 held-out trace、shadow/canary、failure injection、operator review 与独立 rollback
authority。对设计空间小、约束稳定或副作用不可逆的任务，人工编写少量策略并形式化评审仍然
是更合理的旧分支。

当候选解可以自动执行和评分时，Agent 不必把一次生成当作终点，而可以把生成、评估、选择与
再生成组织成搜索循环：

```text
human defines task / evaluator / initial solution
→ prompt sampler chooses context and parents
→ model ensemble proposes code diffs
→ sandboxed evaluation cascade executes candidates
→ program database stores code, lineage, metrics and artifacts
→ selection preserves quality and diversity
→ next generation
→ held-out verification and human deployment decision
```

AlphaEvolve 是这一模式的实验性案例。它的关键不只是“LLM 写代码”，而是把 evaluator、
program database、selection 与并行执行放进同一个持续 Workflow：便宜的检查先过滤无效候选，
昂贵 evaluator 再验证剩余方案；多项分数保留 Pareto trade-off；异步流水线让 generation 与
evaluation 不必锁步。由此，模型负责提出变异，Workflow 拥有候选 identity、谱系、资源预算、
运行结果与晋级状态。

失败候选也可保留为repair人口，而不在廉价检查后全部丢弃：把功能失败与已合格候选分成两池，前者分配修复算子，后者优化质量/资源，并分别调度搜索预算。[REvolution的受限实例](https://arxiv.org/html/2510.21407v1#S3)不允许PPA软分兑换功能失败；但pre-simulation通过、post-synthesis正确和实际物理质量仍是不同资格。独立200样本与初始化10/20代等对照不自动同完整预算，负fitness下roulette等打印式也不补成通用recipe。全部population、失败修复、工具/综合与最终独立验证均付费；资格、评分或总成本不合时，保固定可信测试、原evaluator cascade与较少搜索，不由两池或高综合分批准全formal正确和工程可用。

<!-- source-family:SF-2025-ARXIV-2510-21407 -->

搜索控制还应把候选质量与评价噪声分开：先用少量样本筛再完整验收会省费，却可能把偶然低分当作淘汰证据；按早期成功总结meta-guidance，则可能把同一噪声固化为后续搜索方向。[ADRS的受限跨框架对照](https://arxiv.org/html/2512.14806v1)说明，partialfilter、population与meta更新时钟须和具体evaluator一起选择，不存在单一框架/模型普遍最优。可在适当候选上重复评估、暂缓早期meta并保失败谱系，但这些措施仍须持出与真实系统验收，不能由平滑分数认证语义正确。允许修改的artifact范围也应与evaluator/约束分开，diff-only减少可改面而不保证函数内部无法投机。相同生成轮数不等相同评估/调用预算，全部被筛候选、重复测量、meta与人工规格/验证制备均计费；噪声、约束或净收益不足时保可信初始程序、独立重测和人工验收，不由搜索best或较短程序批准生产性能与正确性。 <!-- source-family:SF-2025-ARXIV-2512-14806 -->

这条路线的第一性约束是 **可自动验证不等于目标已经正确**。Evaluator 是可执行 specification，
也是系统实际优化的攻击面：测试遗漏会奖励投机解，单一指标会牺牲未编码性质，反复使用同一
benchmark 会造成 search-level overfitting。生产系统至少需要：

- sandbox、资源和 wall-clock budget；
- deterministic checks 与 stochastic measurements 的分离；
- held-out、扰动和 adversarial cases；
- evaluator/version/dataset 与候选 artifact 的完整绑定；
- duplicate detection、lineage 和 failed-run retention；
- 多指标约束，而不是只追逐一个 scalar reward；
- 独立复核、审批和部署 authority。

形式证明把一条边界收得更紧：不可信 Agent 可以自由写 proof，却不能自由改变“正在证明什么”。如果 theorem 的表面声明未变，依赖定义或允许公理已被改写，proof checker 仍可能检查通过，却不再证明原先获准的语义。[一条机器码验证工作流](https://deepmind.google/documents/36/Formal_Verification_of_Signal_4.pdf)另保 held-out specification，由 comparator 检查命题及其传递定义、允许 axioms，再让 Lean kernel 检查 proof；生成者与验收者因而不共用可随意改写的目标副本。

这不要求规格永不变化：必要 amendment 可以由既定 policy 或人批准，但应保留反例/必要性、变更差额与非弱化依据，再更新获准 baseline。规格是否忠于人类意图、机器语义、外部调用 contracts 和密码学假设仍属于可信前提，核查通过不签整个产品零 bug。规格工程、依赖比较、证明搜索与独立审查都付费；假设、抽取或修订权限无法闭合时，保留较窄的已验命题、人工规格复核或停止验收，不把大量 machine-checked proof 当成未编码需求的证明。<!-- source-family:SF-2026-GOOGLE-ALPHAPROOF-CODE -->

当 Workflow 生成 report metric 时，可执行 artifact 还应携带 source revision 与可由独立进程重执行的 evidence
query，而不是只保存模型生成的数字。重执行不一致时应 suppress/defer 该 metric；一致也只证明数字与查询结果相符，
不证明业务定义、join key 或数据完备性正确，后者仍需 schema/coverage critic 和人工 owner。现有证据来自单租户、
10/10 tables、22 个 joins 与七份 reports，未提供用户效果或 join precision/recall，不能据此外推产品自治能力。

<!-- source-family:SF-2026-ARXIV-2608-28594 -->

因此，Evaluator-driven search 不会替代人工研究、形式证明或一次性工程设计。在 objective 难以机器判定、实验昂贵、
反馈延迟很长或现实副作用不可逆时，人工提出并评审少量候选仍然合理。它也不是模型在“自我
改进”：变化发生在被 evaluator 约束的外部 artifact population 中，模型权重、业务事实状态
和部署权限没有因此自动改变。

后续将这类搜索用于 multi-agent algorithm 时，还需要在 raw fitness 与可解释机制之间增加两道边界：先在不同 game/task distribution 上做 component ablation，确认收益不是 evaluator loophole 或单一数据分布；再由人把复杂候选蒸馏为较小、可审查的算法，并用未参与搜索和蒸馏的 final holdout 验证。若 test evidence 已反复进入 search 或 distillation，它就不再是独立终局证据。单次 search trajectory 也不能证明搜索稳定地发现同一机制。这个演进保留 AlphaEvolve 的 evaluator-driven search，同时拒绝把高 fitness artifact 直接升级为一般原理。

把候选程序用于变化环境，还应把历史上更好与未来可部署拆开：固定reference提供本轮不劣锚，current champion只提供进一步改进锚；分别以回放gain的下界扣除replay-to-deployment偏移margin后决定晋级，最终部署再从合格集合选择，而非直接发布最高历史均值。[必要机制与条件](https://arxiv.org/html/2605.00369v1)把假设明确分成自适应比较下仍有效的confidence、未来偏移上界及候选支持；重复用同一窗口、普通blockwise t或历史quantile并不自动得到这些保证，训练proposal代理的集中也不是实际GRPO或可部署证明。候选/比较对象、窗口、multiple-testing预算、shift估计与程序版本共同保存，生成、replay、调参、校准和训练均计费。偏移、支持或统计资格不可核时保留原reference、独立holdout与人工验收，不由可解释代码或较低模拟成本签发未来安全。<!-- source-family:SF-2026-ARXIV-2605-00369 -->

### Release 与 Optimization 必须共享 Workflow Identity

有了候选和结果，新的风险来自反复挑选同一评价器上的最好分。一次测量的可信度、整个自适应搜索的可信度，以及最终发布许可是三项不同资格；优化器也只能提出执行计划，不能因为节省了调用就越过原状态机。

算一个刻意简化的例子。假设十个候选都不合格，每个被误判为合格的概率是 5%，十次判定相互独立。只要有一次通过就发布，全部被正确拒绝的概率是 `0.95¹⁰ ≈ 0.599`，误发概率约为 40%，不是 5%。即使事先规定只试十次，挑赢家仍会改变风险。实际搜索会根据上一轮的反馈改写候选，独立假设往往不成立，不能照搬这个数；要看的是整个选择和停止规则。

<!-- semantic-body-binding:SF-WHEN-SHOULD-AN-AI-WORKFLOW-RELEASE-ALWAYS-VALID-INFERENCE-FOR-BLACK-BOX-:start -->
固定尝试次数方便预计成本，却没有处理上述选择偏差。Always-valid
release wrapper 把每次生成、验证、停止与累计证据放进同一 sequential identity，只在预先声明的 error budget 内
commit。它允许随时停止，代价是更保守阈值和对 exchangeability/score validity 的假设；这些假设失效时回退固定预算
加独立 holdout，而不能把 evaluator score 当作真值。
<!-- semantic-body-binding:SF-WHEN-SHOULD-AN-AI-WORKFLOW-RELEASE-ALWAYS-VALID-INFERENCE-FOR-BLACK-BOX-:end -->

<!-- semantic-body-binding:SF-FLOWCOMPILE-AN-OPTIMIZING-COMPILER-FOR-STRUCTURED-LLM-WORKFLOWS:start -->
当 DAG、model、reasoning budget 与并发组合形成巨大设计空间时，逐节点手调会把局部收益推成全局回归。Workflow
compiler 可把结构、typed state、quality floor、latency/cost budget 编译成候选执行计划，再用 profile 选择；compiler
拥有 plan proposal，runtime 仍拥有 side-effect commit 与故障恢复。收益是可重复的跨节点优化，代价是 profile drift、
组合爆炸和错误 cost model；动态环境或不可预测 tool path 下应回退保守模板和在线 guard。
<!-- semantic-body-binding:SF-FLOWCOMPILE-AN-OPTIMIZING-COMPILER-FOR-STRUCTURED-LLM-WORKFLOWS:end -->

执行依赖还不应全部变成模型必须等待的观察边界：某个参数值虽要等工具返回后才能运行，代码却可先以变量生成；只有下一次选择确实依赖新证据时，才保留生成边界。[一条受限工作流编译分支](https://arxiv.org/html/2611.00628v1#S4)因此分别表示待完成职责、共同生成区域与具体操作；对当前证据已能替代的窄读作consumer检查后，可重新核区域合并，但共同生成不等并发执行或删掉内部操作。原型只对限定的ID集合消费与同scope读取作guard，未知alias、顺序或授权仍走原操作；一般依赖抽取、effectjournal与增量重编译并未因此实现。少一次模型调用、较短prompt和完整任务成功也须分别验收，更多合并可能增加修复，历史profile只提示选择、不提供当前真值或新任务资格。计划/历史制备、全部生成、检查、工具执行及失败恢复都付费；证据或成本模型失配时保原分区、当前工具重读与强固定策略，不由静态图简化或tokens下降批准语义等价、成功保持和净时延收益。
<!-- source-family:SF-2026-ARXIV-2611-00628 -->

当许多query复用同一workflow结构时，物理计划还可以按operator处理一批输入，而不是把每条query独立跑到底：将连续使用同一模型或兼容prefix的operator尽量放在同一worker，必要时复制完整模型并划分query批次，再用离线profile估计prefill、decode、model load与状态搬运。一条[受限批workflow分支](https://arxiv.org/html/2509.02121v1)采用beam搜索这种placement；它只是候选计划，worker负载之和的最大值若未包含DAG等待，就不等完整makespan，有限oracle匹配也不授全局最优。复用KV仍由runtime验证model、tokenizer、位置与layout，标准化context接口不使异构模型的状态互换；离线未来输出长度也不能无条件充当线上排序输入。Profile与搜索、全部初始化、缓存容量/迁移和调用都计费，batch完成更快不证明每个请求满足tail SLO或任务质量不退。工作量、状态身份或成本模型漂移时，保留普通拓扑调度、固定副本/成熟serving与独立任务验收，计划不改变effect的提交权限，状态兼容与迁移交给第52章。
<!-- source-family:SF-2025-ARXIV-2509-02121 -->

选择 workflow 还须区分有限 oracle 空间与能学到的策略：在固定题集上，各 workflow 的成功集合取 union 至少不差于最佳固定分支，却未必严格更好，异质性也不能保证 router 可识别那一分支。一个受限训练路线先从可执行成功 trace 构造策略样本，再以奖励训练 workflow 选择，并随机遮住部分 actor 可用性，迫使策略探索替代路径；pairwise confidence 产生的反馈仍是 pseudo evidence，不是任务真值。[SquRL 的有限数据库任务对照](https://arxiv.org/html/2602.15564v1#S3)保留 mask 比例/模型反侧，actor API、执行与参考验证成本也没有被 oracle union 抹掉，预算和部分表值不宜直接合并。Controller 因而要冻结可用 workflow、actor、验证器和成本人口，独立验收真正成功；能力异质性不可识别、反馈失准或工具风险较高时，保留固定已验收模板与受控搜索，不把可选分支更多当作已学可靠执行。<!-- source-family:SF-2026-ARXIV-2602-15564 -->

### 搜索分支必须连同权威外部状态一起分支

只复制 prompt、代码或中间 artifact，适合候选之间不修改共享外部状态的搜索；一旦候选会改变数据库 schema 与数据，后续 evaluator 看到的结果就取决于它究竟运行在哪个 state revision 上。每次都做完整 dump/restore 或数据库副本，在分支少、状态小、隔离优先时边界最清楚；Agentic search 同时创建大量 branch、mutate、evaluate、prune 循环后，复制成本和切换延迟会吞掉搜索预算。

Workflow 因而要把外部状态 branch 提升为一等对象：search controller 拥有候选 lineage、预算和 prune/commit 决策，数据库只拥有 branch identity、copy-on-write data/schema state、隔离与 durable commit。Evaluator 必须绑定候选 artifact 与同一 database revision，不能在主分支或另一个候选状态上复算后仍沿用原分数。选中结果也不是“保留一段 transcript”，而是显式 promotion 一个可追溯状态，并回收其余分支。

例如基线表中有一条待处理工单。候选甲先把它标成“已关闭”，候选乙只是读取并报告“已关闭”。若两者共用可写表且先跑甲，乙看起来也完成了任务；交换顺序，乙就会失败。应从同一基线分出两份读写视图，让评测器在各自分支核验状态变化。写时复制允许两边先共享未改的数据，甲第一次改动时才为相应存储单元保留独立版本。若两边还向同一个外部通知系统发消息，分表并没有隔离这条路径；搜索时就得另行隔离或禁止这项副作用。

零复制并非免费。把 copy-on-write 放在 filesystem、storage、page、table 或 transaction 层，会形成不同的 branch creation、switch、mutation amplification、后台聚合和隔离成本；嵌套 transaction 也未必覆盖 schema change、长生命周期和跨会话恢复。分支很少、mutation 很重、安全域要求物理隔离，或底层不能证明 snapshot consistency 时，完整副本或受限 transaction 仍是合理回退。

<!-- source-family:SF-2026-ARXIV-2604-17180 -->

前述 creation/switch 账本还应与活跃查询容量分开验收：创建许多分支后只读一个活跃分支，未必随总分支数明显降速；多个活跃分支同时读写才会争用固定 compute/storage pool。改为每分支独立 compute 可以扩容量，也同时扩资源与费用，不能把性能变化全部归因分支算法。point/range query、mutation、活跃集合和 quota 因而属于 whole-loop 搜索预算，而不是只记一次 fork 的延迟。<!-- source-family:SF-2026-ARXIV-2604-17180 -->

原文有限数据库/存储采样、timeout 与完成步骤不一致会限制比较，创建便宜不证明大量候选能同时高吞吐地评价。搜索稀疏、需要大量短寿命静态分支时，共享池与 COW 仍合理；活跃分支密集则应限制并发、扩大池或为必要分支配置独立资源，同时把 prune/回收、费用与 evaluator revision 保留在同一预算里。这里只细化创建与执行容量的分账，不重新宣称已存在的 branch identity/隔离机制是新设计，也不把树深当作普遍慢因。<!-- source-family:SF-2026-ARXIV-2604-17180 -->

工具很慢时，候选还可以在隔离的外部状态分支中提前做真实计算。但应先区分 operand readiness：稳定文件版本可提前读取并在提交 frontier 重验，依赖尚未加载到 service 的版本则须等待 producer，不能用文件已写代替进程已加载。草拟 action 只拥有 proposal；真实执行留下 read/absence、parent lineage、loaded version、观测与 effect 记录。轮到主轨迹该 action 时，再分别核 action 相同、依赖当前、wrapper 观测可信与 effect 可晋升/重放；预测观测错误不必使当前真实结果失效，却须丢弃消费错误预测的后继。

这些检查只在声明的 capture 范围成立。本地 process-tree trace 不涵盖所有 daemon、remote service、network 或随机时间输入；未捕获依赖、不可逆外部 effect 或无法证明 non-mutating 的 service 调用应停在 barrier 并串行执行。[TomasuLLM 的必要机制与反证](https://arxiv.org/html/2609.38201v1)支持该受限 wrapper 分支，不认证全部 effect。它用额外 drafter、分支准备、验证与回收换单会话等待，短工具可能不划算；吞吐优先时额外 GPU 也可服务另一普通 session。预算、capture 或状态身份不可靠时保留串行 tool loop 和真实 checkpoint，不让局部无 false-accept 升级为普遍安全。<!-- source-family:SF-2026-ARXIV-2609-38201 -->

完整快照不可用时，还有一个更窄的选择：不复制远端服务，而在工具代理中为每条试探分支维护私有的待写日志。读操作先取对当前服务的真实观测，再叠加这条分支能够解释的待写效果；只有被选中的分支才尝试把写入交给服务。这里隔离的是试写，不是所有读。如果工具只给出列表首条，待写里又有删除这条记录的操作，代理不能凭空知道下一条是谁。必须取得足以区分结果的一致观测，否则就标明近似、拒绝该分支或回退到真实串行流程。

[ToolVisor v1 §2.4、§4.3–4.5、§5.2–5.3](https://arxiv.org/html/2612.17637v1#S5.SS2) 用这一条件限制会话内可见的写后读，不提供快照隔离，也不保证跨服务提交原子性。选中的写入一旦真实提交，后续步骤失败不会自动撤销此前的成功前缀；有服务方幂等、结果查询或补偿才能进一步缩小恢复缺口。适配工具、补读及逐项核对结果的费用要计入比较。要求固定读视图、读本身可能产生不可控副作用，或无法确认服务结果时，仍应使用完整隔离分支或放弃试执行。<!-- source-family:SF-2026-ARXIV-2612-17637 -->

### Live Fork 还要声明后续 Append 与 Promotion 的读视图

固定 snapshot 分支切断后续 parent 更新，适合 evaluator 需要稳定输入的搜索；持续数据流上的分支则可能要继承 parent 的未来 append，同时保持 child 私有 append 不回流 parent。两者是不同读视图合同，不能由 copy-on-write 或“可fork”一词自动决定。对于可 promotion 的 live log branch，还需把选中分支如何接管 parent 的顺序显式化：promotable 分支使 earliest-fork 边界后的 parent read/index 受屏障约束，parent append 仍可继续；选定后执行 catch-up，再接管并销毁其余分支。因而“不回流私有写”不等于 parent 零干扰。

这个分支用读可见性与后台追赶换持续流上的推测执行，代价是读屏障、index 扣留、分支存储与 catch-up 延迟；promotable 声明不是通用数据库零干扰保证。受测 CloudLab、MinIO/metadata replication 与有限 log records 只支撑该日志路径，不证明任意 schema transaction 或生产 Agent 行为。需要固定评价输入、不能接受 parent 读停顿或无法完成追赶时，应回退 static/non-promotable fork 或完整 snapshot，并继续把 evaluator revision 与 promotion commit 分开验收。

<!-- semantic-body-binding:SF-2026-ARXIV-2604-14590 -->

### Cold-start Prior 与 Run-derived Lesson 必须分成两层 Memory

私有 library 的单 API 文档与跨 API task experience 是不同状态：前者拥有接口定义，后者可保存经过执行验证的组合 guideline；参数边界经验再以单 API guideline 记录。Reflector 的 Discard/Delete/Add 与权重更新是在选择和修订经验，不等于 FIFO 淘汰；同一 task reward 不能直接归因给每个 API。<!-- source-family:SF-2026-ARXIV-2604-24222 -->

经验生成、反思、索引和权重维护增加调用与漂移风险，应绑定 library/document revision、任务及 effect receipt。Memory 只提出下一次使用的 prior，不覆盖权威 doc 或独立执行验收；库更新、来源不清或经验无法复现时，回退当前接口定义、局部测试与空经验基线。

开放式 search 在昂贵训练、代码修改或科学实验中需要先验来减少无效候选；但把 literature heuristic、人工
经验和历史 run lesson 混在同一 prompt，会让系统无法判断失败来自 prior 还是新证据。更清晰的状态机是：

```text
immutable task / variable / budget contract
+ cold-start cognition prior
→ candidate lineage and executable run
→ evaluator result + diagnostic analysis
→ derived lesson with provenance
→ population / workflow update
```

Human/problem owner 拥有 task boundary 与允许修改的变量，executor 拥有 artifact/run，evaluator 拥有结果，
memory 只保存可追溯的 prior/lesson，search controller 才能选择下一候选。它新增 prior bias、evaluator hacking、
expensive negative results 和 archive pressure；简单、低预算或可枚举问题仍可用 grid/manual search。

ASI-Evolve 支持这种双层 memory 与 lineage-aware search 在作者部分任务中的可行性，但除受限 ablation 外，
不能把 headline 结果归因于单一组件，也不能把“公开 pipeline”误写成主实验可复现。

### 搜索分支需要共享环境约束，而不是共享所有思考

Tree search 隔离 branches，有利于保持候选多样性，也使失败可以局部淘汰；旧设计因此是合理的。
但在同一环境快照下，某个库版本不提供指定接口，换一个建模假设也不会让调用成功。每个分支都重新发现这一错误，只会按分支数复制浪费。资源上限也可以在同一配额范围内共享。单次训练耗时却不同：它可能包括排队或冷启动，应带着负载条件作为估计，不能因为一个分支超时就禁掉整棵树上的同类候选。

Workflow 可以增加一个由执行证据驱动的 shared constraint registry：

```text
branch executes in sandbox
→ normalize error and environment identity
→ record failed pattern / verified fix with provenance
→ retrieve relevant constraints before generation or debug
→ stop deterministic dead ends
→ preserve branch-local hypotheses separately
```

Registry 不应变成所有 Agent 自由写入的全局 Prompt。它只接收可观察、可复现且绑定 environment version
的 constraints；dataset interpretation、modeling hypothesis 和未验证 workaround 仍留在 branch-local state。
否则共享记忆会把一个 branch 的误诊放大到整棵树，并过早消灭真正独立的探索。

Budget policy 也需要显式阶段，而不是只给总步数。早期优先扩大结构差异，中后期才增加局部 tuning；
candidate selection 同时使用 observed quality 与 uncertainty，不能让第一个可运行解触发过早终止。2026 年
一项 autoresearch 预印本在九个 tabular tasks、AIDE/ML-Master、GPT-5-mini、每项十个 seeds 和固定
`2 hours / 22 CPU cores` 下，对 shared debug constraints、阶段化 tuning 与 Thompson Sampling 做了条件性
实验。它支持“Workflow 能在模型不变时减少重复失败”，但只覆盖 tabular code-search，LLM judge 仍参与
tuning 评分，不能外推为通用 Agent 搜索策略或生产收益。

Repository-producing Agent 还可以把 branch 本身提升为 authoritative experiment state：每次候选在独立
branch 修改代码，evaluator 产生 measurement record，系统再选择 retry、pivot 或 merge；knowledge graph
保存相对稳定结论，episodic store 保存尝试历史。它比 chat-history 更可重放，但 branch 只是隔离与 lineage，
不等于安全 sandbox，也不自动解决并发 merge、知识 supersession 或 evaluator overfitting。只有 executable
artifact、base revision、environment、metric 与 budget 共同绑定时，评分才可比较；高副作用研究仍需容器、
权限与独立部署批准。

生成图像、视频或代码 artifact 时，并行采样适合扩大候选覆盖；但不同 candidates 若都从同一初始状态出发，
无法利用已验证 artifact 的局部改进。另一条分支把 test-time compute 组织成 sequential state refinement：

```text
initial artifact
→ verifier / critic produces typed feedback
→ revise the same versioned artifact
→ re-evaluate and either commit, branch or rollback
```

顺序 refinement 能在固定 context 中累积进展，也会放大 critic 的同源偏差并导致 irreversible drift。Artifact digest、
generator/critic versions、feedback、edit lineage、evaluation budget 与 commit frontier 都要持久化；未通过 hard gate 的
revision 不能覆盖最后可信版本。并行 sampling 在 critic 弱、探索多样性重要时仍合理；sequential refinement 只在中间
artifact 可保存、反馈可归因且 rollback 真实存在时更有优势，两者也可组合成“并行 branches + branch-local refinement”。

当搜索对象是 Harness 自身时，population/Pareto search 保留 diversity，却需要每轮执行许多 candidate；相邻
revision local search 每轮只新增一个 run 和一个 pairwise comparison，成本较低但更容易陷入局部最优：

```text
versioned harness definition
→ execute one revision under a pinned task/evaluator
→ compare output[n] with cached output[n-1]
→ append preference and diagnostic evidence to bounded history
→ propose next revision
→ held-out regression, admit or roll back
```

相邻 judge 只拥有 local preference，不拥有部署 authority；文本趋于稳定也不等于功能 regression 已关闭。Harness
revision、output artifact、judge/order、truncation、history compression、task split 与 budget 必须共同版本化。
Global population search 在需要结构多样性时仍成立，deterministic tests 在存在 executable oracle 时优先。RHI 的
作者实验只支持 synthetic repository tasks 上的低成本 local-search 分支，不证明这种递归改写能安全在线发布。

外层 Workflow 本身也可以成为搜索对象：固定 outer loop 保持 sandbox、预算、evaluator 与 deployment
authority，模型只提出或改写内层 artifact、proposal policy 或 improvement rule。候选 lineage、failed runs、
quality/diversity selection 和 held-out evaluator 仍由 Workflow 拥有。这样能探索手工流程未覆盖的策略，
却会产生 evaluator overfitting、生成代码风险和 lineage 膨胀；开放式 mutation 不能越过固定安全外壳。

把改进策略也交给搜索时，还可让每条branch同时保存任务artifact与改进策略快照，而不从工作目录继承另一条branch刚写过的策略。快环只根据任务失败提出任务修订；慢环汇总本支一段后代的gain、诊断与结果，再用同一改写pipeline修订诊断、检索、预算、提案和执行规则。[受限双时间尺度分支](https://arxiv.org/html/2607.05297v1#S3)的跨支交流仅通过检索，慢环连续子代又可累积前一子代的改动，因此策略恢复身份与任务恢复身份必须一起保存。失败或中性子代可留作provenance/灵感，不自动成为下一轮parent；文件hash改变也不证明修订语义正确。重复validation会适应评价器，最终heldout仍须独立；固定meta更新次数却改变快环步数的对照不等完整预算配平，不能据此给所有任务选择最优horizon。全部候选、慢环与任务评价均付费，真实反馈噪声或净收益未过时，保固定策略、隔离branch与原验收外壳，不因局部recursive改写批准角色拓扑自改或开放部署。
<!-- source-family:SF-2026-ARXIV-2607-05297 -->


Harness 搜索还可以在蒸馏前成为有验收边界的 teacher-system 生产阶段：记录 candidate 的 trigger；未触发路径逐步对照 parent，触发路径另作配对验收，通过后冻结 harness，再收严格成功轨迹训练 student，并让它在同一 harness 部署。[TinyAstral 的受限分支](https://arxiv.org/html/2610.41216v1)因此把 harness 接受、teacher 身份、数据筛选与 student 消费分开，不把同时改变脚手架、数据和模型的总差额归给固定系统里的单个模型。

触发路径的配对比较可以落在一个具体边界：从第一次满足 trigger **之前**的同一段可重放前缀分叉，再分别启用和禁用候选响应，比较后续终局。否则从不同前缀得到的差异可能来自先前工具状态或模型选择，而不是新响应。把用于提出候选的状态、留出的准入状态和最终测试分开，因为在同一批回放上反复挑选策略仍会过拟合。[ASSAY 的可重放环境对照](https://arxiv.org/html/2612.17171v1)支持这种验收分工；只保存对话或工具返回、不能恢复相关环境状态时，不能把两次运行当成严格配对。<!-- source-family:SF-2026-ARXIV-2612-17171 -->

有限 paired selection 不自动解决全部多重测试或 safety，工具 result/code 重放也不等完整物理状态恢复；teacher 标注与终局成功仍需真实 evaluator。候选失败/重试、全部控制分支、数据收集、student 训练及同 harness 回归都计费。Trigger、恢复身份或部署接口失配时，保固定 parent harness、可信成功数据和原 student，不让能自改代码或更小模型批准开放执行与物理回滚。<!-- source-family:SF-2026-ARXIV-2610-41216 -->

另一个分支把复杂任务编译成 deterministic recursive spine：程序负责分块、递归、聚合、停止和资源上限，
LLM 只作为叶节点处理语义不确定部分。它减少把循环/中间对象搬回 Prompt 的成本，却引入 interpreter
lifecycle、composition error、escape-hatch safety 和 typed-state schema。任务小、action space 固定或任意
代码被禁止时，直接模型调用和静态 Workflow 仍更可审计。

长周期工程任务进一步要求把“思考过程”从 chat history 迁出，变成 durable project state。一个薄控制层可以
只负责选择下一动作，把 specification、代码、实验记录、评审意见和决策写入 versioned files/branches：

```text
goal and executable specification
→ versioned artifact branch
→ build / run / evaluate
→ evidence-backed repair or pivot
→ reviewed merge, rollback or stop
```

这样中断恢复依赖厚状态而非模型记忆，也让不同角色通过 artifact 协作；但 file-as-bus 不自动提供 transaction、
并发冲突、权限、schema evolution 或可信 evaluator。AiScientist 的公开 artifact 支持这种 `thin control over
thick state` 的实验性工作流，不证明 unattended engineering 已具备 production correctness。目标难以机器判定、
副作用不可逆或 evaluator 可被投机时，人工 milestone review 与更小的 deterministic workflow 仍必须保留。

Repository 长期演进后，控制层还需要一份比 raw trace 更易消费、又不能冒充源码的 **behavior map / handbook**。
它应由当前 source、tests、issues 与执行 evidence 派生，并绑定 repository revision；每次使用前回到 current source
验证关键命题，编辑后再经过 build/test gate：

```text
raw repository exploration
→ source-grounded behavior map
→ revision-bound handbook
→ current-source verification before use
→ edit + executable test
```

Handbook 降低重复探索成本，却会因重构、隐式 runtime behavior 或错误摘要变成 stale derived state。它必须有
provenance、invalidation、supersession 和 conflict handling，不能获得 canonical source authority。小仓库、一次性
修改或文档更新成本高于重新检索时，直接读当前代码仍更可靠；涉及安全、migration 或外部 side effect 的变更，
handbook 只能帮助定位，不能替代 source review 与 executable evidence。

### Reusable Scaffold 与 Fix 也是受治理的 Workflow Artifact

一次性 free-form 生成适合小型 prototype；跨文件、资产、build 与 runtime state 的项目更需要稳定 scaffold、
typed extension points 和 executable repair。演进不能停在“保存一个成功 template”，而应把 scaffold 与 fix
都变成带适用域的 release artifact：

```text
task archetype and constraints
→ versioned scaffold / extension contract
→ bounded implementation
→ build and runtime evidence
→ candidate fix(signature, cause, repair)
→ admission, supersession or rollback
```

OpenGame 的作者实验支持这种结构约束在其 Phaser benchmark 下有效，但 template 会限制新 architecture，
VLM judge 也不等同可玩性。Fix 不能因一次成功就进入全局 library；需绑定 engine/runtime revision、failure
signature、pre/post evidence 与 regression。微型任务继续适合 one-shot generation，安全或性能关键项目仍由
人工架构和 review 掌握发布 authority。

局部 prompt-policy edit 也必须经过 composition-aware promotion。所有 patch 先相对同一 iteration-start policy 测 isolated effect，再按真实持久化顺序逐个重放；局部 edit locus 不意味着 downstream effect local，后加入的修改可能改变 tool、resource 或 validation state。组合回归触发 reject/rollback，不能把每个局部正增益直接相加成全局改进。

<!-- source-family:SF-2026-ARXIV-2609-12127 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-21958:start -->
多模块 LLM pipeline 还要求把 diagnosis 与 prescription 分成两个决定。因果干预可以把失败主要归因于某个下游模块，但下游组件可能已经共同适应了上游输出的语言分布与特征性错误；直接 patch 被归因模块，反而可能破坏这份隐式 interface contract。Diagnosis owner 只产生 blame/NIE artifact，repair owner 必须从同一 frozen snapshot 比较多个 patch loci，Workflow owner 再以端到端 replay 决定 promotion。

这种分权用更多 interventions、judge calls 和比较状态换取更可靠的修复位置，也可能为了兼容而暂时保留真实的上游缺陷。现有证据只覆盖固定的单轮四模块 pipeline，不能把 downstream co-adaptation 当作普遍因果律，也不能推出 upstream patch 总是更安全。oracle pairing、拓扑稳定性或 held-out prescription evidence 不足时，不应自动修改被 blame 的模块；应比较上游、下游和 no-patch 候选，并回退接口重训、串行重构或人工裁决。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-21958:end -->

Recovery controller 还必须把 verifier 与 helper calls 算进剩余 action budget。Mandatory completion gate 能减少
false done，loop breaker 能逐级触发 modality switch、strategy change 或 external reflection；但在弱 backbone、
15-step 等紧预算下，它们也可能挤占完成任务的动作。VLAA-GUI 支持的是“recovery utility 依赖 backbone 与预算”，
不是 mandatory verifier 永远有益。Workflow 应记录 trigger、remaining budget、call cost、accepted evidence 与
escalation outcome；已有 deterministic checker 或短任务时，简单单 loop 仍更可靠。

<!-- daily-20260621:agent-workflow:start -->
### Failure attribution、perception routing 与 sticky state ownership

一次试验没有给出可用结果，可能是候选表现差、输入看不清，或执行被打断。前两种会改变接下来试什么、看什么；最后一种可能只要换机器重做同一次计算。三种判断需要的证据不同。

**是修实现还是换思路？** 如果一次训练没用上预定参数，低分不能淘汰这组参数。先查该节点的代码、输出和训练曲线；执行偏离假设就修正后重试，确实按设定运行仍无改善，才有理由转向其他分支。证据不全就标记未测清，别让裁判凭一个分数归因。[ARTS](https://arxiv.org/html/2606.21891v1)用这种检查指导下一次扩展，另有 ARTS* 变体用搜索历史做测试时训练。选题者和执行者仍可能一起误判，还要计入检查、训练和重试成本。实验从 MLGym 和 MLEBench 选取 22 项任务，主比较中每种方法可用一张 40 GB A100 训练下游模型，比较各次搜索达到的最佳验证分数；即使超过基准中的人类最好成绩，也不证明发现本身正确。

**是换观察还是沿用全图？** 看不清细小标记时，放大局部可能有效；问题若要比较多个物体的位置，裁掉邻近区域反而会丢掉答案。[ViRGo](https://arxiv.org/html/2606.21968v1)先跑全图，取模型定位头估计的目标尺度、首选词元的置信度和原图分辨率，再比较三个校准后的预测分数，选择全图、分块放大（RAP）或依注意力裁剪（ViCrop）。定位与置信度可能一同出错，低分辨率原图也没有细节可放大。没有可用定位信号或换模型后尚未校准，就保留全图，必要时索取更清晰的原件。单词元作答的视觉问答对照不能给出通用的多目标判断阈值或实时延迟保证；全图初算与额外检索都要计费，换输入不改变后续行动权限。

**是重排调用还是重建状态？** 若每次被抢占都重新装载权重，大量短调用会把时间花在初始化上。[StickyInvoc](https://arxiv.org/html/2606.22175v1)将节点上的模型状态交给常驻的 StateManager，单次调用退出不销毁它。若仅调用被抢占，可把它重新排到已有相容状态的节点；若工作节点或 StateManager 本身失效，调度器另建常驻任务。这里恢复的是可复用的计算条件，不是某个用户的私有会话、已提交的效果或授权。核不清模型版本、租户隔离或状态是否过期，就放弃复用；调用稀疏时，驻留、驱逐和协调费用也可能超过装载节省。原实验是模型能装入单节点的批量声明核查流程，不证明任意抢占环境或交互尾延迟收益。[版本说明](https://arxiv.org/abs/2606.22175v1)注明与 arXiv:2510.14024 有大量文本重叠，不把两者当作两份独立验证。

回到工作流，重新计算可以产生新候选，重新观察可以产生新证据；它们都不能替代对旧操作的对账。若被抢占的调用还可能写工单，先按 K 对账，再决定是否另派。身份或授权不明时保留原控制流程，由有权人员复核，不因为换了执行者就放宽提交条件。

<!-- daily-20260621:agent-workflow:end -->

### Trial Evidence 不能直接提交为 Workflow Revision

自主研究 workflow 在低风险 sandbox 中可以让一次成功 trial 直接触发下一轮配置；当 harness 会修改代码、策略或实验空间时，这会把偶然结果变成不可追责的自修改。稳健路径要拆成两次提交：trial 先产生带环境、seed、失败与负证据的 evidence artifact；acceptor 再据此提出 behavior change；独立 promotion gate 最后决定 harness revision。Model 可以提出解释和补丁，但不能同时拥有证据解释权与代码提交权。

分层提交增加 replay、存储和审批延迟，却能区分“实验发生了”与“结论成立了”。低风险、完全可回滚的探索仍可采用轻量 fast path；一旦 trial 会扩大权限或改变后续搜索分布，就必须保留 negative evidence、health probe 与 rollback。arXiv:2605.22343v1 只支持论文 harness 与实验协议，不证明自主研究结果可直接外推为生产改动。

<!-- source-family:SF-2026-ARXIV-2605-22343 -->

### Verifier Failure 要分别归因给 Instruction 与 Tool Program

让一次失败同时触发 instruction 和 executable tool program 的无差别更新，能快速搜索新组合，却无法知道改进来自哪一侧，也会把回归责任混在一起。Workflow 应把 verifier evidence 结构化归因：instruction policy 与 tool program 各自形成 versioned proposal，只更新有证据指向的一侧；若交互项无法分解，则进入联合实验而不是直接提交两份改写。

结构化 credit assignment 增加对照实验、状态版本和样本预算，错误归因仍会把优化推向错误 owner。组件很少、试验完全可回滚时可继续联合搜索；证据不足时应保留旧版本并扩大 matched comparison。exact-v1 只支持其 graph-reasoning Agent、实验与 ablation，不能证明所有 workflow 都可被唯一归因。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-10366 -->

被修订的对象也可以是Agent将要操作的界面，而不只是一份instruction或工具程序。[一条受限GUI共设计分支](https://arxiv.org/html/2511.15567v1#S4)先让Verifier根据当前HTML与任务提出可解性和该版本checker：缺功能的任务汇总成一类修订反馈，可解任务再交CUA实际导航，另记操作失败。导航产生的截图与动作不直接全部塞给Coder，而是裁出交互区域、按步序排列并动态分配区域尺寸，合成单幅dashboard，连同当前界面图交给Commenter，转成文字供Coder修改HTML。这改变反馈载荷和失败路由，不是因为把循环叫Markov过程就获得新的可靠性保证。

可解性、checker存在、导航成功与真实功能仍是不同判断：由模型对候选界面生成的checker不能自己证明语义正确，界面revision后也不能无条件沿用旧predicate。局部裁图会丢context，图像尺寸与visual-token比例不是同一单位，不能从单幅摘要或压缩百分比批准证据无损；完整原trace与版本需可回查。有限应用对照中，单类反馈可降低功能/成功率，多轮修改也可使强Coder退步，不能让更高功能完整率替导航或人类体验签字。任务生成/人工筛选、每版本Verifier/checker、全部CUA试错、合图/Commenter与Coder修订及独立功能/导航回归都付费。Checker、裁图支持或净质量不合时，保较完整trace、固定版本与独立真实任务测试，不由自动生成判据或更短视觉输入批准已完成、无人工与全流程净省。
<!-- source-family:SF-2025-ARXIV-2511-15567 -->

联合试验还可进入工具本身的训练，但要区分离散计划与可微执行链。对恢复图像这类受控任务，可先以最终质量及退化/格式/一致性辅助reward训练完整plan的提出者，再在其计划诱导的输入分布上，把终态loss沿可微工具链回传，联合适配原本独立训练的工具。[局部规划—执行对照](https://arxiv.org/html/2605.22104v1)表明工具组合会改变中间输入分布，却不证明任意API可反传、单次规划总优或所有质量指标都提高；真实数据与部分感知指标仍有反退。Planner、工具checkpoint、组合与reward必须一起版本化，合成数据、训练、实际全部工具调用及独立质量回归均付费。不可微/不可逆工具或跨域质量不稳时，保固定工具、闭环重规划与版本隔离，不让更好的代理质量分触发未经验收的工具升级。<!-- source-family:SF-2026-ARXIV-2605-22104 -->

### 编译器反馈可以增量前移，但只能验证已封闭前缀

完整生成后再编译最通用，却把早期 syntax/type 错误拖到末尾；每个 token 都调用 compiler 又会遇到未完成定义和巨大开销。一个中间分支维护可封闭的 program prefix、增量 compiler state 与 verified checkpoint，只有在前缀满足语言边界时触发检查，并把失败回滚到最近有效点：

```text
provisional program stream
→ sealable prefix boundary
→ incremental compile / check
→ verified checkpoint | bounded rollback
→ continue generation
```

它用语言特定状态、额外 compiler 调用和 checkpoint 管理换更早反馈；compiler 仍只证明语法、类型或其显式 contract，不拥有功能正确性。跨文件依赖复杂、语言不支持增量检查或调用成本高时，后置 compile-and-repair 仍更合适。

<!-- source-family:SF-2026-ARXIV-2605-15238 -->

## Workflow 可见性也会改变 Serving 优化空间

前面优化的是选什么方案，现在转向不改变业务职责的执行协作：已知依赖可以帮助 engine 减少重复 prefill 或重叠等待。优化成立的顺序仍是先证明身份与依赖兼容，再测质量、预算和 critical path；业务流程更快结束，也不意味着单次 token 解码更快。这里定义上下层接口，KV 管理与 token 调度仍归推理系统章节。

如果 inference runtime 只看到一串彼此独立的 API calls，它只能在 request / token 层做
batching、prefix lookup 与 admission。Workflow engine 已经知道的 DAG、共享输入、分支和
依赖若不向下暴露，runtime 就无法安全判断哪些子图重复、哪些调用可并行、哪些 cache
结果仍然有效。

Helium 是这条演进路线的实验性案例：它把一批结构相同的 Agent workflows 解析成 query
plan，将 LLM call 视作 operator，再做 common-subplan elimination、cache substitution
与跨 operator continuous batching。这和数据库优化的关系属于 `Principle Reuse`，不是
说任意 Agent loop 都能静态编译成 SQL：

```text
independent model calls
-> request-level batching and prefix reuse
-> workflow DAG becomes visible
-> cross-call dependency, reuse and scheduling optimization
-> dynamic branches / external tools expose static-plan boundary
```

收益成立的前提是 identity 与 semantics 足够强：只有 model、prompt、input、tool result、
policy 与 sampling contract 都兼容时，operator result 才能被复用。动态循环、运行时 fan-out
和外部 API latency 会削弱静态 cost model；优化器还会新增 cache invalidation、跨租户隔离、
公平性与 stale plan failure mode。因而 Workflow 仍拥有业务事实状态，第 51、52、56 章的
Serving runtime 只消费经过授权的结构提示，不能反向改写 action semantics。

动态分支也不必在“整条Agent循环静态编译”和“每个调用都由模型逐条执行”之间二选一：保留外层的数据探索与重规划，让一个节点生成声明式语义算子子程序，再交给独立优化器选择物理执行，过滤后的记录便可不再消费后续昂贵算子。[一个受限分析原型](https://arxiv.org/html/2509.02751v1)采用这种局部分工，搜索可丰富当前数据描述，计算节点再消费它；描述或检索结果不是完整证据，索引不足仍应保留迭代全数据的路径。物化结果可作为后续候选，但相似描述不证明同任务/数据/模型语义或授权兼容，复用仍须沿前述identity验收。两个查询的局部费用改善同时伴随另一个查询更慢，也没有证明所有逻辑重写已经实现；计划、采样校准、全部模型调用、物化/失效与完整输出核验均付费。子程序误译、覆盖不足或净质量/费用不合格时，回退已核算子程序、直接Agent探索与独立结果检查，不让优化器成功执行代替答案完整或副作用验收。
<!-- source-family:SF-2025-ARXIV-2509-02751 -->

面向反复访问的同一应用，编译还可以分成两级缓存：从已有成功轨迹合成带类型及前后状态声明的工具代码，再独立保存界面元素交互的时延分布。在线先生成若干代码计划，按模型调用、循环和工具费用选出候选，再根据预测的元素使用比较串行、任务分割并行或冗余竞速的执行安排。这里复用的是受版本约束的代码与统计，而不是缓存一次计划的成功结论；[有限Web原型](https://arxiv.org/html/2605.21470v1)提供这种计划选择与执行排程分开的路线，不把编译名称变成最优性或正确性证书。

缓存代码会继承旧DOM假设，时延分布也会随环境变化；前后条件若只累加事实而不表达旧状态失效，就不能认证非单调的界面转换，静态通过之后仍须独立核实际结果。冗余竞速还可能重复产生外部副作用，最低预期延迟不替代隔离、幂等与提交资格。离线合成/采样、全部候选、冗余执行及失效重建都计费，受测任务中固定策略亦可在某一质量或延迟轴更好；不能把人工平衡任务集上的online均值推广到新应用。缓存或观测失配时回到重新观察、泛工具与串行执行，只将仍可验证的局部计划继续下推。<!-- source-family:SF-2026-ARXIV-2605-21470 -->

可复用程序的入库验收，还应与本次运行的适用检查分开：从成功trace编译带参数/schema的FSM，先在独立reset状态重放、再由目标evaluator核实际结果，过门才upsert；以后每次复用仍需匹配当前screen predicate，不合则交回读取live state的Agent。[受限PreAct分支](https://arxiv.org/html/2606.17929v1#S3)中到达末状态或路径coverage满不等完成用户goal，一次fresh重放通过也不证明所有参数或整个corpus期望单调改善。入库门、运行门与cache-miss回退必须分别报告，不能把正文有fallback视为as-shipped评测始终启用；有限对照仍有warm低于cold及OOD反侧，不显著差异也不等效。编译/拒绝、验证/reset、selector、全部fallback与失效重建均付费，冷启动高额验证费未必首次复用就还本。Benchmark能reset不授权真实付款、发信或新增记录重复执行，副作用验证须另有只读证据、dryrun、事务/幂等或用户授权；状态、goal或回收预算不合时保原Agent/重新观察和不入库，不由更少LLM calls批准重放安全与普遍提速。<!-- source-family:SF-2026-ARXIV-2606-17929 -->

### 从黑盒 Request API 到窄的 Orchestrator–Engine 协作接口

让完整 Workflow DAG 可见适合结构稳定的批量流程；在线 tool agent 的下一条边却常由 model output 与外部
tool latency 动态决定，静态计划会失准。完全黑盒 request API 仍隔离清楚，却让 orchestrator 已知的 prompt
依赖、iteration identity 和近期复用机会无法进入 engine。中间路线是只暴露少量可验证 hints，而不把业务
状态所有权下沉：

```text
orchestrator identifies tool-independent prompt prefix
→ engine creates a leased partial-prefill continuation
→ tools execute while prefix KV is produced and pinned
→ completed tool output extends the same continuation
→ streaming parser may dispatch only a complete typed tool object
→ finish, cancel or timeout releases the lease and KV
```

假设下一轮模板是“固定指令、已核工单、工具结果、回答要求”。工具未返回时，只有前两段组成不依赖返回值的连续前缀。最后的回答要求虽也是固定文字，位置和它能看到的历史却取决于工具结果，不能把它预先接到工单后算完，再往中间插入结果。工具回来后须核实模板和前缀未变，再从原边界续算；若等待期间工单已经更新，旧前缀即使还在显存也未必可用。

Orchestrator 拥有 prompt template、tool dependency、action authorization 与 iteration state；engine 拥有
batching、KV blocks、admission 和 completion。Semantic cache tag 与 reuse priority 只是 hint，必须受 tenant
quota、memory pressure 与 engine policy 约束。Continuation handle 需要 identity、lease、idempotent extend、
cancellation、orphan cleanup 与 crash recovery；否则 prefill/tool overlap 会把 latency 优化变成 pinned-KV
泄漏或 stale suffix 拼接。只有完整 JSON/tool object 才能提前 dispatch，参数未闭合或副作用不可撤回时不得
为了 overlap 猜测调用。

用假设的时长看看上限。一次只读查询要 80 毫秒，与结果无关的前缀预填要 50 毫秒。忽略排队且资源互不干扰，两者串行要 130 毫秒，并行等较慢的一项只要 80 毫秒；查询结果的后缀仍要另算。若保留这些 KV 使同一关键路径多排队 60 毫秒，就比串行还慢 10 毫秒。比较时要同时量等工具、等显存和最终交付时间。查询被取消时释放这份预填租约，也不能把释放成功当作工单操作已取消。

这条机制从 single-call TTFT/TPOT 推进到 workflow critical path，但不会替代黑盒 API：workflow 浅、tool
很短、cache 充足或跨供应商兼容优先时，独立 request 仍更简单。现有证据来自 synthetic trace replay、
特定 vLLM/A100/model 配置，不能外推真实工具副作用、多节点容错或任意公平性收益。

## 本章在知识树中的位置

第 78～80 章定义 action、plan 和 feedback，本章将其变成 durable execution。下一章讨论 Multi-Agent：何时把一个 workflow node交给不同角色/模型能产生真实收益，何时只是增加消息与协调成本。

沿 Scheduling 横线，第 63～65 章分配 cluster device、gang 与 queue，第 46、56 章分配 token execution opportunity，本章则分配 action、retry、approval 与 timer 的业务执行机会。它们复用 admission、priority、fairness 与 recovery 原则，但对象和时间尺度不同；第 84 章负责把这些 scheduler 连接到统一 policy，而不是把它们合并。

沿 State 横线，本章承接第 77 章的持久信息，但只把 workflow event log、transition 与 external-effect evidence 视为 authoritative run state。

## 从机制演进到系统设计

回到 T-42，最小可交付结果不是“模型说已更新”，而是能从终态回查候选版本、必要的批准、逻辑操作、真实结果和验收记录；崩溃、重试或人工接管都不应切断这条链。分布式日志、分支快照与搜索优化只在原问题出现相应压力时叠加，不要求短任务先建成一套复杂平台。

从顺序 prompt chain 走到持久化依赖图，能重放的是逻辑步骤、产物引用、审批、重试、补偿及工具结果的记录。检查点缩短重建路径，不能替代缺失的外部回执。Agent 提议下一步，运行时持有执行和恢复，核验者判断产物是否满足前置和退出条件；真正重试或补偿仍须通过当前的执行检查。

更自动的研究、编程或对话循环有机会提高吞吐，也可能积累编造的事实、过期依赖、重复副作用和无法判定的主张。只有可机器检查的部分才能自动推进；不可见、不可修复或外部真实性不明的结果必须进入人工 owner。短、无副作用任务仍可使用简单 chain，但不能据此推断长任务可靠性。

## 自检问题

1. 一个 `while` loop 缺少哪些生产语义？
2. Deterministic spine 应拥有哪些不变量？
3. 重放历史决定时为什么读回旧模型输出和工具回执？需要观察今天的工单时，又应怎样记录这次查询？
4. Compensation 为什么不等于 rollback？
5. Approval 为什么必须绑定 action digest？
6. Workflow tests 与 Agent evaluations 应怎样分开？
7. Evaluator-driven search 为什么需要 program lineage 与 held-out verification？
8. 为什么 task specification 的编译与 candidate search 必须是两个独立边界？
9. Search branches 应共享哪些 environment constraints，又应把哪些 hypotheses 保持为 branch-local？
10. 配置发布超时后，为什么“没有 receipt”既不能证明没生效，也不能直接批准 retry？
11. 为什么恢复用户主动停止的目标，不能沿用基础设施中断后的自动 Continue？

## 小结

Workflow 把概率模型嵌入可恢复、可审计的状态机，使灵活 decision 与确定业务约束共存。执行者可以提出下一步或完成，但只有携带 versioned evidence 的独立 admission path 能提交终态。下一章研究多个 Agent 之间的职责和通信。

[下一章 Multi-Agent](82-multi-agent.md) 从这条已能独立运行的单 Agent + Workflow 基线出发：如果再引入只读的资料核验者，新增角色能带来什么可信证据？它又为何不能替工作流签发提交或完成？

## Review notes

- `SF-2026-MINIMAX-MCODE-AGENT-TABLE-LOG-RECOVERY` — Daily 2026-11-14（Nov13 窗）；公开 PushEvent 与固定 commit 的 `src/store.ts` / 回归对照，限定日志短写、完整未应用与中段损坏三分，未复跑作者测试，不推持久化/并发/外部 effect 保证。

- `SF-2026-ARXIV-2611-22835` — Daily2026-11-19；exact-v1 §II～IV必要，2+2+2=6标准，仅同PASS签名下write/cleanup见证与显式操作履约差额。保共享task/同patch非独立、tokenizer混杂撤推论及lifetime非精确C级finalizer定位；不授一般方法优势、Skill退化或开放仓库失败率，未核artifact或复现。

- `SF-2025-ARXIV-2512-14806`；Daily2025-12-19补Dec18作者发布、精确v1支持非arXiv日倒签；2+2+2=6，§3–6/T1–3/D必要及§5.2真实verifier影响域，writer§55。仅partialfilter-v-noisemeta控制差额深入，保3framework×2model×10task/100iter/三runs非同总预算、NS3noise/97%zeroexpert/删memlimit/漏broadcast、20/22case及五倍/十三倍冲突不拼、D.2modelpool张力/HWprecisionSLO/全费ND，未核代码/复现或非公开baseline；PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2512-15231` — Daily2025-12-19补Dec18；exact-v1 §3.1–3.4/Alg1/4.2–4.3/5.1/5.3/T3，2+1+2=5，仅DAGrepair到成功template/失败经验gap深入；保同源KnowFlow/ThinkGeo注释工具知识、条件ArgAcc/三均值非全程成功、LLM诊断/长期顺序未控与完整修复费，hardware/precision/全walltime ND，未核实现/复现；不采用遥感科学成果，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2511-21686` — Daily2025-11-28补Nov27，6分；消费R15 exact-v1 §3–5必要，作者亲读§3架构/完整Alg1与actual Ch81/80/82交接，只per-item transferable orchestration/生命周期差额。保Agent queue不恢复、service re-route非durable/exactlyonce，31A100节点248GPU与13H100节点/CPU-batch不同对照及全费用；未核Ray实现/故障实跑或复现。

- `SF-2025-ARXIV-2511-15567` — Socrates，Daily2025-11-21补Nov20；§255事前2+2+2=6，§258实际exact-v1 S3–6/Eq1–2/T1–3及必要captions标准必要。仅可解性/导航两反馈流→按步序裁图合dashboard→Commenter/Coder修订消费gap深入；保testtime生成checker非独立真值/版本、人工QC、尺寸非token比例/压缩有损、单流/多轮与分域反退、同budget/seedCI未全披和全部API/导航/修订费。未核全prompt/App/图像素/代码或运行，不授无人工/通用GUI可靠性/完整净速；完整PRE/SAVE/fullselfread/same sole actualPOST以后到真实层计。

- `SF-2025-ARXIV-2511-11332` — Daily2025-11-18补Nov17；UFO3 exact-v1 §4/6–7/10–11、Alg1/AppA全状态/证明/TLA/cfg结果与AppB，2+2+2=6，pending编辑-v-run事件合并gap深入。保no-op/恒真checker、Phi非严格下降/域与公平假设、COMMAND非幂等、语义/权限-v-会话回执、算术串行基线/单请求故障与全费；不采开放formal安全活性/安全retry/真实扩展保证，未运行模型或核代码/像素/复现。全文PRE/现场位核/SAVE/fullselfread/同sole实际POST以后到canonical为准。

- `SF-2026-ARXIV-2611-00628` — nov04_admission_calibration，Daily2026-11-04窗Nov03，2+2+2=6。本人首次必要[AgentPRO exact-v1](https://arxiv.org/html/2611.00628v1#S4)§2–5核心、§6.1–6.5主要控制/直接反侧与预算，slice31-00628原件；仅execution-data与generation-observation分责、consumer受检移读后region重核，不授一般effectjournal/增量重编译或通用等价已实现。保限定ID-only set/current-scope guard、未知alias/顺序/授权abstain，115baseline-qualified/110完成和历史backend、matched三arm CI/learnedselector退步、PGO独立制备与component非processwall、全部失败/repair/调用费。Vendor硬件precision未披，未核代码/全trace或复现。root实际owner/完整稿PRE后本人仅授权一段+唯一SF/本人注真实SAVE，完整新增、直接两肩与本人注已自读，实际POST待root，不预I或DAY。


- `SF-2026-ARXIV-2610-41216` — Daily2026-11-03，2+2+2=6；exact-v1必要Source/R102 actualgap已独核，仅harness接受→冻结teacher→strictdata/student同接口，两段+本人note；保直接反侧/全费。root原精确双锚SAVE，完整自读后送唯一actualPOST，未核代码/复现。

- `SF-2026-ARXIV-2610-41453` — Daily2026-11-03 窗 Nov2，必要exact-v1 Source与R62 actualowner均经sole reader独核。仅本日canonical B4B续所列AGENT-WORKFLOW具体差额，root只授原双锚≤两段及本人note；保条件/直接反侧与完整费用，不授普遍效果、安全或生产能力，未核代码/复现。真实SAVE/完整新增及双侧自读后唯一actualPOST以本日REVIEW为准，不预签。

- `SF-2026-ARXIV-2610-37786` — Daily2026-10-31/Oct30，原1+2+2=5；作者实际读exact-v1 §3/4.3/4.4/Limitations/B7/C3/E1，root独立必要同域通过，采用state-associated evidence/冻结nonwriter与recapture分支差额，不为build/verify成熟原则计新。Fidelity/functionality与历史pair/issue/task分母、长期维护及全费近正文，未核实现/复现。依root精确窄授真实保存并完整新增/直接双侧/本人注自读，待一次实际POST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-24390`，Daily2025-10-30补Oct29，2+2+2=6；exact-v1 §2–5必要R117；限父keypoint-v-完整output的数据就绪/跨query阶段调度分责，保Alg对象与正文事件、DAG/cycle/动态contextcache未闭、makespan/倍率/偏好非准确及全部费，不采完整执行recipe/生产SLO。4A6000/8358P/512GB不补精确checkpoint/precision/并发；未核图像素/源码/复现，完整PRE/实际SAVE/自读/唯一POST按本日后到实际层。

- `SF-2025-ARXIV-2510-24428`，Daily2025-10-30补Oct29，2+1+2=5；exact-v1 §2–5/AppC/E，R52必要，AppD未全14repo复核；仅动态module树/registry/底向上合成分责，保具体深度上限/非完整性、共同judge/协方差和反退/全费，不采无限规模/统计置信/闭源等预算保证，当前v6不倒填，未核代码/复现。实际SAVE/自读/唯一POST继续。

- `SF-2026-ARXIV-2610-37224` — Daily2026-10-29，2+2+2=6；R71首次必要复用，作者仅核§4.1–4.2采用域及callscope/ReCode actualowner/完整肩部。主SE Oct28new171+唯一v1/22p Comments无notice，csSE列表仅具名日期恢复未扩主题。inline scope非delegation/Close非独验，保serialcache条件/主任务费与token反侧/不全重训baseline及全费。root授15874后两段+本注，SAVE/fullselfread待actualPOST；未核实现/复现。 后到行政同步：root R76 实际POST现已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2026-KIMI-CODE-2-4-0` — Daily2026-10-29，2+2+2=6授权/恢复变化深入；Oct28官方2.4.0 artifact，#4247/0325b755与#4430/93137cad必要核心patch及限定测试由作者与root R26独核。只planreview-v-toolmode/headless与partialtext-v-terminal/oncewrite差额；旧#4428直接复用前日，不重复I，不授Bash/子Agent只读或全局effect exactlyonce。root R35已实际核完整新增、双侧与本人注POST通过，两窄位释放；未运行测试或证明生产安全。

- `SF-2026-ARXIV-2606-20510` — Daily2026-06-20补Jun19；[exact-v1](https://arxiv.org/html/2606.20510v1) §2.1–5.6/Th2/T1–4及§6必要，原2+2+3=7。仅固定Datalog工具语义、有效marginalbounds和未知joint上的最坏风险/SDP保守上界差额；撤回任意policy转移、生产PII校准及已验证humanfallback归因，保short/randomprobability、数值认证与全费边界。唯一reader§160正文/本人trace/note PRE通过，root授本人窄位；已保存待自读/独立POST，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2606-20487` — Daily2026-06-20补Jun19；[exact-v1](https://arxiv.org/html/2606.20487v1) §3–4/T1–3，原2+2+2=6，旧采用误归受影响深入。只scope-aware本地策略/全局剩余链与CLFE接口；撤回仅可逆/仅跨设备依赖故障才升级及已实现checkpoint/compensation归因，保异GUI模型、接口覆盖、观测选择与全部恢复费，未核代码/复现。T3完整稿/trace经唯一reader§149 PRE通过，root授本人窄位；已保存及完整邻接自读，未预签独立POST。

- `SF-2026-ARXIV-2606-19605`，Jun20补Jun19；消费sole§53 exact-v1§2–3/4.2–4.5/A1–4必要，2+2+2=6，作者actualCh81 domainnode/topology完整前肩/harness经验后肩与Ch74编辑scope、Ch80/82交接已读，仅failure→准许层级→条件升级差额深入。保plateau非穷尽/heuristic非因果、宽搜索不等optimizer因果、AIME反侧/SD非CI/hiddenbudget及aggregate-dev命名未闭与全费，不授硬隔离/无泄漏/自动发布；未核实现/复现，sole§62整体PRE通过，SAVE/selfread/actualPOST仅本日实际层。

- `SF-2026-ARXIV-2610-32813` — finish3，Daily2026-10-27补Oct26；N40 exact-v1 §3–5.5/6/D1–3/E主与E1分界必要，soleR287 C4/D4–6/D8–9/F1–2反侧复用，首次拟2+2+2=6。仅literal action/receipt eligibility/native dispatch与registeredcallback omission证据；保literal非semantic、同图条件性不重发非全域exactly-once、main407-v-history459、质量四题退/成本CI含零与全费。未核代码/像素/执行复现，hardwareprecision/完整墙钟SLO未披；不扩RSI历史/完整训练或授授权、安全，PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2610-32223` — finish3，Daily2026-10-27补Oct26；N31 exact-v1 §3–5/A4/B1–5/D1/关键D2/D4–7/D9.4/D10必要，首次明确2+2+2=6，不改已有分。仅genericpending precedence/dispatch后unresolved/局部reconsider与budget分责；保auto-submit共同对照/非全factorial、countreadiness六fail、3净成功-v恢复费、override归一非纠正/有限isolation与全费。本地HLL/AndroidWorldsim非生产防护，host/GPUprecision/tailSLO未披；未核像素/代码/复现，不授权限、规避或安全，PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2610-33129` — Daily2026-10-28；SpecBuild exact-v1 III–VII/TI–II必要，2+2+2=6。只采互补strategy与command fork-both真实隔离分支；保原command成功优先、first agentcommit非F2P/副作用撤销、matched sequential/naive parallel控制、334task40repo9lang3backbones、单96threads128GB、k≤5/m15/15predictions/5400s。command小增益/API费可反高、时间已解人口与无独立重复种子限制保留，未运行；必要/actual owner/PRE唯一通过，SAVE/POST见本日原记录。

- `SF-2026-ARXIV-2610-34662` — `live1028_china`承接org具名移交，Daily2026-10-28/Oct27首次公告，2+1+2=5；[exact-v1](https://arxiv.org/html/2610.34662v1)§4.1/C1–4、§5.1–2/A3采用org已读有效域，唯一reader必要/actual Ch81/整段PRE独核通过。只standing criterion/event/delivery与history更新资格，不授可靠去重、时机或任务进度保证；wholeHarness固定policy/±2s评价不唯一消融条款，无cadence/responseverification/postrewrite gate，辅助Qwen3VL4B、压缩/async和费用限制保留。未运行实现或复现；实际SAVE/POST见本日ARXIV_AGENT/REVIEW，不由本注预签。

- `SF-2026-ARXIV-2610-32305` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.32305v1)工业§3/4.1–4.5及O/P必要，R102前评分2+2+2=6。仅同fork证据翻转→实际计算/claim分责；保steward按声明/同batch未锁、174时序非已读因果、GO/NOGO tradeoff、scorer九纠正/无使用heldout、plainbrief冲突，不采认知cause/完备hardgate或普遍工业率；不采用RNA/GWAS科学扩展。未核全任务/附件/实现运行复现；原三件PRE/SAVE/selfread/solePOST按实际后到，不预签。

- `SF-2026-ARXIV-2610-31712` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.31712v1)首次必要见本日CHINA§16.3，2+2+2=6；actual Ch81逐transition改值/预后条件窄差额，原一般原则具体NC。保method-level逐边合同、typed值/expectedeffect同改、episode封边、TOCTOU、derived实机SR非full实测及双成功效率/record摊销。仅采用正文有限命题及直接反侧，不授唯一因果、完整安全/无损或生产SLO；未核外部实现/全附件/图像素或执行复现。必要/actualowner/整体PRE/真实SAVE/完整自读/唯一POST仅本日实际后到，不由本注预签。

- `SF-2025-ARXIV-2510-04173` — Arendt，Daily2025-10-08补Oct07；原6，采用root R441唯一exact-v1 S2.2–2.4/2.5.3/2.6.1/2.7/2.8.1必要、A147决定层，不二Methods/SDK。仅control/data edge与串行最近producer/隐式状态→native或adapter消费；保可环非并行、嵌套schema/role/覆盖/停止/重试与执行位置权限，JSON合法非行为等价。v1十九作者和future conformance/MCP/A2A等不借后版，2.5截断不冒全SDK已核；全部配置/适配/迁移回放/工具回归费保，无性能表不造SLO。未核当前SDK/实现运行或复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-05307` — Cicero，Daily2025-10-09补Oct08BJT；[exact-v1](https://arxiv.org/html/2510.05307v1)R59唯一首必要§3–9/Eq1/关键caption一次复用，2+2+2=6，确认/首错诊断/后缀重做与权限分责差额深入。保完美确认/固定plan/条件step与错误吸收假设、晚错反增/模拟人口及全费，不采精确DP/globalopt、真实能耗/生产净收益或安全授权。未核图像素/代码/复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-06917` — Daily2025-10-10补Oct09BJT；[SHANKS exact-v1](https://arxiv.org/html/2510.06917v1)，2+2+2=6，Jason R12唯一首必要直接复用，AGENT-WORKFLOW流式chunk间私有推理/完整调用差额深入。保SHANKS-alone任务质量反退、judge匹配/预存返回非真实API延迟、最小chunk间隔/320token与全额外计算费，effect gate为项目推断非论文实现。不采早intent即授权或真实SLO，无复现；PRE/SAVE/完整自读/solePOST据实际后到，不预签。 Jason R24整体PRE/窄授后真实SAVE与完整自读/QA已成，R26唯一actualPOST通过，指定窄位释放；仅同步既成态，不授DAY。

- `SF-2026-ARXIV-2606-14168` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14168v1)§3–6/T1–5与A/B/D必要，2+2+2=6，perturn双保护集/repair权限及外部结果分责深入。保错误绑定/unknown、跨turn重授权、不同人口与macro、组件/预算混杂及完整费用，不授永保/physical安全或完整实现；未核图像素/代码/物理复现。作者唯一首备，reader§90必要/actualowner/原完整段PRE通过直接窄授，已真实SAVE，reader§91唯一实际POST通过、窄位释放；本注仅行政同步既成，不预DAY。

- `SF-2026-ARXIV-2606-02380`：2+2+2=6；exact-v1 §3–4/Limitations，pressure配对的报告/执行分验；保mock工具、预筛、valid人口与Pass5，不推内心intent。 未核实现或复现。独立必要Source/逐字PRE通过，root已真实保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2026-ARXIV-2606-01317`：2+2+2=6，exact-v1 §4–5/T3必要；workspace副作用/termination分验，保recommendation/HSR排除人口及有限sandbox，不采全部真实damage率。 未核实现或复现。独立必要Source/逐字PRE通过，root实际保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2026-ARXIV-2606-00341`：exact-v1 §3–6；3+2+2=7，普通任务控制反证；intent/actual/task success、无原约束子任务及账户锁限制分开，不采潜在动机或生产频率。 Source/逐字PRE已独立通过，root实际保存；非writer真实完整写后复核已通过（SUP_RESUME_REVIEW_20261024 R14）。

- `SF-2026-ANTHROPIC-UKAISI-ASSESSMENT` — Daily2026-10-24，官方Oct23原文；必要证据见当日ORG/REVIEW，2+2+3=7。非作者reader核实际owner与原PRE，本文采用局部compaction接续风险，明确授权重验是工程推断，保模拟工具/局部轨迹/off-policy边界。root实际保存，非writer实际完整写后复核通过（Oct24 REVIEW R6）；未复现实验。

- `SF-2026-ARXIV-2610-28909` — Daily2026-10-23，Oct22公开；SOURCE_AGENT3.md G4必要exact-v1/actual owner及逐字PRE经独立oct23_live_arxiv通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_arxiv已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-QWEN-CODE-SCHEDULE-GATE` — Daily2026-10-23，Qwen家族2+2+2=6；PR15069固定gate design核心§1/4–12及实际PR1a范围，模型外probe/晚结果取消/执行时权限。仅scheduler切片落地，daemon form/watcher/managedautomation仍提案；不授quiet即全局无变化或无条件shell权限。独立reader Source/actualowner/PRE通过，root已存段，独立reader实际POST已通过，未运行。

- `SF-2026-ARXIV-2610-28815` — Daily2026-10-23；exact-v1 §3–6必要，2+2+2=6。只采经验规模选择与受保护parent的strict empirical晋升，保train/validation混分、coverage非reward保证、池/预算同扩与全部搜索费用；不授跨轮单调/泛化或生产部署。独立reader必要Source/actualowner/精确PRE通过；root实存本单段，独立reader实际POST已通过，未核实现/复现。

- `SF-2026-ARXIV-2610-24871` — Daily2026-10-21/Oct20；C7 exact-v1必要Source/actual owner/完整PRE由root ROOT-C7-PRE具名通过，按root既授精确窄位保存核准单段；保反侧、人口与全部费用，不授实现/复现。作者完整新增/直接完整两侧及本注自读后待唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer ROOT-C7-POST actualPOST已实际通过并生效；上述待POST只保历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-25455` — Daily2026-10-21窗Oct20；exact-v1 IV–VIII必要，2+2+2=6；只patch库admission→结晶artifact，保absolute误拒/relativefix未来、telemetry重tick非真实闭环与全费；末句按独核收窄为既定abort。未核代码/复现。oct21_resume_agent_author AG-Review-16必要Source/actualowner/完整PRE一改通过，root既授09718完整第二段marker后/NFA前原单段+本人注；作者已保存核准稿，待完整邻接自读与唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer AG-Review-19 actualPOST已实际通过并生效；上述待POST只保历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-25776` — Daily2026-10-21窗Oct20；exact-v1必要域见RESUME_AGENT A27，2+2+2=6。只采contract/instrumentation/有限trace反馈的修复分责，条件、反侧及全部费用近正文保留；未核代码/复现。reader R163必要Source/actualowner/完整PRE原样通过，root既授exactcodestate两段marker后/知识位置前原单段/本人注；作者已真实保存并完整自读新增/完整直接两侧及本人注，reader R169唯一非writer actualPOST已通过，窄位生效释放；仅行政同步既成事实，不第三核。未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2610-26310` — Daily2026-10-21/Oct20窗；exact-v1 §2/§4.1–4.3/Prop4.1/§5.1–5.4/T3–4，2+2+2=6，仅固定证据域/局部请求与shared-budget分配的调度耦合；保固定plan/private-history/request-only响应law等联合条件、争用/近零反侧及局部/最终时延与全费分账。独立reader R45必要Source/owner/PRE通过，实际POST另见本日REVIEW；未核代码或复现。

- `SF-2026-ARXIV-2610-27954` — Daily2026-10-22，[ReTrace exact-v1](https://arxiv.org/html/2610.27954v1)§3–6及必要恢复预算/分歧人验反侧，2+1+2=5。只有限成功 suffix 与 task/observation 双检查；保条件化人口、额外恢复预算、模型反退及有限 replay 不证所有 action 等价。作者 S7/reader R103 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2605-22104` — Daily2026-05-23补May22；[exact-v1](https://arxiv.org/html/2605.22104v1) §3–6/Table1–3，2+2+2=6；仅complete-plan GRPO与固定离散plan下可微tool-chain终态loss协训，保辅助reward乘积、合成scope、真实/分项反退和完整训练/执行费用。reader Source/PRE通过，非writer实际POST已通过（R14），该指定窄位生效释放；未核实现/复现，不授任意API可反传或全指标收益。

- `SF-2026-ARXIV-2605-21470`：Daily2026-05-22补查，AgentJIT exact-v1 §3–6/Alg1–2/H，2+2+3=7。采用工具代码与element-latency分布两级缓存、候选计划选择和serial/partition/hedge分开的路线；manifest方向/union-state不提供任意非单调状态验证，runtime predicate仍optional，不授执行安全。37任务/模拟网站/三trials、REAL手制平衡人口、WebArena仅planner与offline合成/采样费用保留，不采用具体speedup或成本比为通用保证。root R8已实际必要Source/date/owner/PRE通过，本两段保存待一次真实非writer POST，未核artifact或复现。 保存态完整新增、完整直接两侧与本人注已由root真实非writer POST通过（本日SUP_REVIEW R9），指定窄位释放；前述待POST仅历史过程时态。本次仅同步既成事实，不重开Source/正文或预授DAY。

- `SF-2026-ARXIV-2605-00369` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00369v1)，2+2+2=6，具体owner差额深入。必要Source/date/直接反侧见唯一SUP R36；root C15实际owner完整邻接/逐字PRE通过，授单段及本人注。费用、反侧和旧分支近正文，不授普遍性能/安全/完整理论；作者已保存，root C19非writer实际正文/完整局部邻接及本人注POST通过、窄lease释放，不预签DAY；未核实现/复现。

- `SF-2026-ARXIV-2604-26102` — [SWE-Edit exact-v1](https://arxiv.org/html/2604.26102v1) §3.1/§4.2与Table1；Daily 2026-04-30。apr29_close必要source→actual-owner窄采用通过；拆分探索读取污染与edit-format失败，出处/typed proposal为工程推断，非原文完整实现。Editor-alone成本负例、额外调用和漏检/过期边界保留；未复现实验，root已实际读取正文及前后衔接，非作者写后通过。

- `SF-2026-ARXIV-2604-17180`：[exact-v1](https://arxiv.org/html/2604.17180v1)，Daily 2026-04-21；本次只 refine §5.3–5.5 的 creation 与 active query capacity 分账，已有 branch identity/COW 正文不重计新写。shared/independent compute 的资源费用、point/range/mutation/quota/timeout 与存储采样限制保留，不采用性能排行榜。apr02 必要 source→当前 owner 独立通过；本轮实际窄增量及相邻衔接写后非作者复核通过（root），未复现实验。

- `SF-2026-ARXIV-2604-14590`：采用 exact-v1 §4.1/5.4–5.7/6.4/6.8；复用具名 apr01 必要源/owner 收据及 root 当前反向采用核。只增 live/static、promotable 读屏障与 catch-up 分支；未复现，root已实际顺读正文及两侧交接，写后PASS。

- `SF-2026-ARXIV-2604-03855`（VectraFlow；Experimental）：[exact-v1](https://arxiv.org/html/2604.03855v1) 方法、256 clinical notes 评价和局限支持有界否定、typed timestamped extraction与per-entity NFA分权；领域案例不等于通用streaming runtime，未证明watermark/lateevent/ exactly-once或生产SLO，未复现实验。

- **BranchBench（arXiv:2604.17180v1；Status: Experimental）**：支持 agentic workload 中 `branch → mutate → evaluate → prune` 的数据库状态合同，以及 copy-on-write 所在层次带来的资源取舍。论文评估的是所披露五类 workflow 与系统配置，不证明某种 branching layer、生产隔离、长期恢复或跨环境收益普遍最优。https://arxiv.org/abs/2604.17180v1

- SKILL.nb（arXiv:2606.08049v1；Status: Experimental）：用于说明 versioned notebook steps 与 gate-conditioned code/NL fallback；证据绑定作者 WebArena/Mind2Web/GitLab lifecycle，不证明通用环境 portability。https://arxiv.org/html/2606.08049v1

- `SF-2026-ARXIV-2606-22485` — primary `arXiv:2606.22485v1`；Method=`arXiv:2606.22485v1 §4 VADAOrchestra: System Architecture; §4.2 Orchestration Pipeline; §4.3 Logical Trace`；Evaluation=`arXiv:2606.22485v1 §5 Experimental Evaluation`；Non-proof=`arXiv:2606.22485v1 §6 Conclusion and financial-use-case boundary`；Artifact=`§5 脚注 1 说明代码可按需索取；此处未取得代码，未复现`。
- `SF-2026-ARXIV-2606-22704` — primary `arXiv:2606.22704v1`；Method=`arXiv:2606.22704v1 §III VeriPort System and Workflow`；Evaluation=`arXiv:2606.22704v1 §V-A Experimental Setup; §V Evaluation; §VI Production Deployment, Human-in-the-Loop Certification`；Non-proof=`arXiv:2606.22704v1 §V-E Limitations`；Artifact=`Not Disclosed — exact-v1 manuscript does not name a separate artifact used for this review`。

- Harness Engineering Handbook（revision-bound derived behavior map；Status: Experimental）:
  https://arxiv.org/abs/2607.13285v1

- Verified Synthetic Web Environments（pre-training feasibility and state-marker validation；Status: Experimental）: https://arxiv.org/abs/2608.21898

- AgentRewind（aligned context/environment rewind；Status: Experimental；controlled-workspace boundary）:
  https://arxiv.org/abs/2608.14380

- ASI-Evolve（cold-start prior 与 run-derived lesson；Status: Experimental）: https://arxiv.org/abs/2603.29640

本章负责 durable orchestration，不把特定 workflow framework 写成标准答案。它承接 Part VI 的 identity、trace、security、cost 和 recovery，并为 Multi-Agent 提供共享事实状态。

ATLAS 的实验性 scaffold 用于补足 lazy schema exposure、persistent interpreter 与 durable Workflow 的 owner 分层；正文不保留特定 task 数、模型 judge 分数，也不把无生产隔离证据的 interpreter 写成默认方案。OpenDev 工程报告中的 capability-absent planner、compaction、loop detection 与 snapshot 已被第78、81、84章现有 authority/recovery 合同覆盖，因此不重复增加正文。

Primary-source 与设计入口：

- ReAct: https://arxiv.org/abs/2210.03629
- Reflexion: https://arxiv.org/abs/2303.11366
- Saga pattern: https://www.cs.cornell.edu/andru/cs711/2002fa/reading/sagas.pdf
- OpenAI, "A near-autonomous AI chemist improves a challenging reaction in medicinal chemistry":
  https://openai.com/index/ai-chemist-improves-reaction/
- Noppanat Wadlom et al., "Efficient LLM Serving for Agentic Workflows: A Data Systems Perspective", arXiv v1, 2026（Status: Experimental）: https://arxiv.org/abs/2603.16104
- Google DeepMind, "AlphaEvolve: A Gemini-powered coding agent for designing advanced algorithms", 2025: https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/
- Alexander Novikov et al., "AlphaEvolve: A coding agent for scientific and algorithmic discovery", 2025（Status: Experimental）: https://arxiv.org/abs/2506.13131
- Qiushi Lin et al., "AtumAI: A Principled Framework for Agentic Generation of Datacenter Control-Plane Policies", arXiv v1, 2026（Status: Experimental）: https://arxiv.org/abs/2608.02569
- Recovering Wasted Compute in Autoresearch Agents（Status: Experimental）:
  https://arxiv.org/abs/2608.10424
- Sutradhara（thin orchestrator–engine hints 与 partial-prefill lifecycle；作者实验边界）:
  https://arxiv.org/abs/2601.12967
- KAPSO（repository-as-state 与 evaluator-bounded experiment loop；Status: Experimental）:
  https://arxiv.org/abs/2601.21526
- OpenAI, GPT-5-driven closed-loop CFPS optimization（typed physical experiment workflow；受限案例）:
  https://openai.com/index/gpt-5-lowers-protein-synthesis-cost/
- UniT（sequential multimodal artifact refinement；Status: Experimental）:
  https://arxiv.org/abs/2602.12279
- AlphaEvolve for multiagent algorithm discovery（search、ablation、human distillation 与 final-holdout
  boundary；Status: Experimental）: https://arxiv.org/abs/2602.16928
- Modeling Distinct Human Interaction in Web Agents（ask/takeover/handback workflow；
  Status: Experimental）: https://arxiv.org/abs/2602.17588
- ATLAS / Scaling Agentic Capabilities, Not Context（Status: Experimental）: https://arxiv.org/abs/2603.06713
- Hyperagents（editable improvement-policy search；Status: Experimental）: https://arxiv.org/abs/2603.19461
- lambda-RLM（typed recursive runtime；Status: Experimental）: https://arxiv.org/abs/2603.20105
- Beyond Memory / Transactional Continuity Kernel（authoritative activation contract；Status: Experimental）:
  https://arxiv.org/abs/2608.11632
- From Static Templates to Dynamic Runtime Graphs（workflow object taxonomy；Status: Experimental）:
  https://arxiv.org/abs/2603.22386
- Unified-MAS（versioned operator library 再 topology search；Status: Experimental）:
  https://arxiv.org/abs/2603.21475
- SF-2026-ARXIV-2603-26233，[exact-v1](https://arxiv.org/html/2603.26233v1)§2–3/T1/limits/AppendD；2+2+2=6。clarification runtime gate/refine独立detector/执行路径，保oracle/同模型/预算混杂、事后子群非校准、用户/高风险权限与全费用；不采通用multiagent必要/真实人类/信息充分或安全保证，未核全部prompt/code/复现。
- SpecEyes（workflow-level lossy speculative gate；Status: Experimental）:
  https://arxiv.org/abs/2603.23483
- Natural-Language Agent Harnesses（template/runtime/hook portability；Status: Experimental）:
  https://arxiv.org/abs/2603.25723
- Recursive Harness Self-Improvement（adjacent-revision local search；Status: Experimental）:
  https://arxiv.org/abs/2607.15524
- DeepSearch-World（deterministic offline world and evolving SFT；Status: Experimental）:
  https://arxiv.org/abs/2607.07820
- ABot-AgentOS（split-gated self-evolution assets；Status: Experimental）:
  https://arxiv.org/abs/2607.10350
- DSWorld（selective learned transition 与 reversible workflow branch；Status: Experimental）:
  https://arxiv.org/abs/2607.15901v1
- DataFlow-Harness（canonical editable DAG 与 typed mutation；Status: Experimental；12 tasks / 120 author runs，不证明并发协作或持久恢复）:
  https://arxiv.org/abs/2607.16617v1

### Daily integration evidence trace

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22741` — primary `arXiv:2606.22741v1`; Method=`arXiv:2606.22741v1 — §2.2 The Formal Class; §Appendix A Formal Class and Subsumption; §A.1 The Formal Tuple and Recovery Maps`; Evaluation=`arXiv:2606.22741v1 — §4.1–4.2, §5, Appendix D Table 2`，六组观察依赖数据的组内与留组失败预测、全历史推断反例；non-proof=`arXiv:2606.22741v1 — §3 Two Layers, Two Failure Modes; §3.1 The Two Layers and Their Failure Modes; §4.1 Dependency Structure Predicts Failure Within a Corpus; §E.2 The Limits of the Localization Result`。定位只在给定语料验证，不外推生产尾部、未测分布或形式安全；依赖不明保留原流程与失败记录。
- `SF-2026-ARXIV-2606-23797` — primary `arXiv:2606.23797v1`; Method=`arXiv:2606.23797v1 — §9.5 Turn-Level Algorithm; §10 Design Principles; §11 Evaluation Protocol`; Evaluation=`arXiv:2606.23797v1 — §11 Evaluation Protocol`; non-proof=`arXiv:2606.23797v1 — §15 Contributions, Scope, and Validity; §16 Conclusion`; §11 是多目标会话对照的评测提案，无实测性能结论，不证明生产可靠性。简单路径保留原流程，恢复条件不明先暂停并保留失败记录。

#### Source-specific Review notes

- SF-2026-ARXIV-2606-24177: `arXiv:2606.24177v1`; exact-v1 URL=`https://arxiv.org/html/2606.24177v1`; Method=`https://arxiv.org/html/2606.24177v1 — §2 Design Principles; 3 System Architecture`; Evaluation=`https://arxiv.org/html/2606.24177v1 — §4 Where Human Judgment Is Irreducible; A/B Case Studies`; Non-proof=`444 次 prompt-economy loop 与两个 case study 展示可扩展性而非科学真值；不可见或不可修复 failure、motivation judgment 与外部实验真实性仍需人工 owner。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`
- SF-2026-ARXIV-2606-25198: `arXiv:2606.25198v1`; exact-v1 URL=`https://arxiv.org/html/2606.25198v1`; Method=`https://arxiv.org/html/2606.25198v1 — §3 Heuresis Framework; search strategies and async parallelism`; Evaluation=`https://arxiv.org/html/2606.25198v1 — §4 Experiments; 5 Analysis; B Reward Hacking`; Non-proof=`3 个 ML domain、3,222 scored runs 未出现 Original 且 verifier 漏掉过 fabrication；不证明自动搜索能扩展 quality-novelty frontier，关键 claim 仍需独立复现/人工 gate。`; Artifact=`https://github.com/a-antoniades/Heuresis`
- SF-2026-ARXIV-2606-25207: `arXiv:2606.25207v1`; exact-v1 URL=`https://arxiv.org/html/2606.25207v1`; Method=`https://arxiv.org/html/2606.25207v1 — §3 Agent-Integrated Tools; 4 Agent-System Co-Design`; Evaluation=`https://arxiv.org/html/2606.25207v1 — §5 Experiments; Wall-Clock Decomposition`; Non-proof=`HPOBench/PD1 与给定 wall-clock regime 不证明昂贵、非平稳或安全敏感 experiment；accept test 不满足或 speculation 浪费时回退串行工具 loop。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-25447**：Primary `arXiv:2606.25447v1`；Method `https://arxiv.org/html/2606.25447v1 — §3 Experiment Setup; 3.2 Harness; 3.3 Tool Schema; 3.4 Task Type`；Evaluation `https://arxiv.org/html/2606.25447v1 — §4 Analysis; 4.1 Evaluation Protocol; 4.4 OOD Robustness`；未证明边界 `https://arxiv.org/html/2606.25447v1 — §B Benchmark Details; C Experimental Details; stated ALFWorld boundary`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。
- **SF-2026-ARXIV-2606-26442**：Primary `arXiv:2606.26442v1`；Method `https://arxiv.org/html/2606.26442v1 — §AXLE cloud infrastructure for Lean 4 utilities; remote execution and artifact handling`；Evaluation `https://arxiv.org/html/2606.26442v1 — §Utility execution, throughput and theorem-proving workflow evaluation`；未证明边界 `https://arxiv.org/html/2606.26442v1 — §Cloud utility success does not prove generated theorem correctness beyond Lean checking or side-effect safety`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2607-25853:start -->
- `SF-2026-ARXIV-2607-25853` — Daily `2026-07-29`；primary `arXiv:2607.25853v1`；正文锚点“Skill Graph 必须下沉为可提交的 AtomicOp”。
  本章吸收 procedure→AtomicOp typed grounding、effect-boundary checkpoint 与 recovery edge；三个环境的作者实验不证明自动图抽取或跨版本 action schema 的可靠性。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25853:end -->

<!-- daily-books-trace:SF-LEAN4AGENT:start -->
- `SF-LEAN4AGENT` — Daily `2026-06-08`；primary `arXiv:2606.06523v1`；Books review `books-review:SF-LEAN4AGENT`。

  **已吸收的语义增量：** This section introduces the design of the Lean4Agent framework. The goal is to provide a formal foundation for modeling and verifying agent workflows and trajectories under explicit assumptions and to use the formal guidance to improve workflow design. Section 2.1 introduces key preliminaries, Section 2.2 describes the design of FormalAgentLib , and Section 2.3 presents the LeanEvolve method. Boundary: This paper presents Lean4Agent , to the best of our knowledge, the first comprehensive framework that applies dependent-type formal language to uniformly model and verify LLM-agent workflow and execution trajectories. Lean4Agent launches FormalAgentLib , an extensible Lean4 library for formally modeling and verifying agent workflows’ semantic consistency under explicit assumptions. It also enables localization of execution-time failures revealed by trajectories.
<!-- daily-books-trace:SF-LEAN4AGENT:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-08919:start -->
- `SF-2026-ARXIV-2606-08919` — Daily `2026-06-09`；primary `arXiv:2606.08919v1`；Books review `books-review:SF-2026-ARXIV-2606-08919`。

  **已吸收的语义增量：** 人工审批不是无限 oracle；guard 的 escalation policy 必须把 reviewer 分歧、疲劳与 flooding 下的有限 attention 当作可耗尽资源。
<!-- daily-books-trace:SF-2026-ARXIV-2606-08919:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20659:start -->
- `SF-2026-ARXIV-2606-20659` — Daily `2026-06-10`；primary `arXiv:2606.20659v1`；Books review `books-review:SF-2026-ARXIV-2606-20659`。

  **已吸收的语义增量：** 在 Workflow 章节补 skill test adequacy：自然语言约束编译为 trajectory-level covered/not-covered；coverage 与 task outcome 分离，not-covered 必须保持 Unknown。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20659:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-11688:start -->
- `SF-2026-ARXIV-2606-11688` — Daily `2026-06-11`；primary `arXiv:2606.11688v1`；Books review `books-review:SF-2026-ARXIV-2606-11688`。

  **已吸收的语义增量：** 长程 Agent 应把 durable FSM、stateless ticks、falsifiable gate 与 terminal hard floor 外置，使未执行/未通过 gate 时最多 honest stall，不能宣告完成。
<!-- daily-books-trace:SF-2026-ARXIV-2606-11688:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-13174:start -->
- `SF-2026-ARXIV-2606-13174` — Daily `2026-06-12`；primary `arXiv:2606.13174v1`；Books review `books-review:SF-2026-ARXIV-2606-13174`。

  **已吸收的语义增量：** 用户 correction 只有被编译为 atomic rule 与 pre-completion runtime check 才能跨 session 成为 enforcement；memory lookup 仍只是 preference evidence
<!-- daily-books-trace:SF-2026-ARXIV-2606-13174:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-14790:start -->
- `SF-2026-ARXIV-2606-14790` — Daily `2026-06-12`；primary `arXiv:2606.14790v1`；Books review `books-review:SF-2026-ARXIV-2606-14790`。

  **已吸收的语义增量：** prompt与harness之间的承诺应以可执行protocol编译为lifecycle-governed typed symbols；actor输出须经validation/commit后才进入shared state
<!-- daily-books-trace:SF-2026-ARXIV-2606-14790:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15874:start -->
- `SF-2026-ARXIV-2606-15874` — Daily `2026-06-15`；primary `arXiv:2606.15874v1`；Books review `books-review:SF-2026-ARXIV-2606-15874`。

  **已吸收的语义增量：** Agent harness可把自然语言目标编译为可执行code workflow，但generated program仍须在sandbox、typed interface与effect verifier后提交
<!-- daily-books-trace:SF-2026-ARXIV-2606-15874:end -->


<!-- daily-books-trace:SF-2026-ARXIV-2606-17099:start -->
- `SF-2026-ARXIV-2606-17099` — Daily `2026-06-15`；primary `arXiv:2606.17099v1`；Books review `books-review:SF-2026-ARXIV-2606-17099`。

  **已吸收的语义增量：** software delegation contract应把task、bounded authority、returned evidence bundle与acceptance context作为reviewable work package，而非只看hidden tests通过
<!-- daily-books-trace:SF-2026-ARXIV-2606-17099:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16322:start -->
- `SF-2026-ARXIV-2606-16322` — Daily `2026-06-16`；primary `arXiv:2606.16322v1`；Books review `books-review:SF-2026-ARXIV-2606-16322`。

  **已吸收的语义增量：** bounded artifact revision 需要冻结 claim spine、持久 issue identity、adjudication 与 exact-once patch/verify，而非让 reviewer 直接改稿
<!-- daily-books-trace:SF-2026-ARXIV-2606-16322:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16420:start -->
- `SF-2026-ARXIV-2606-16420` — Daily `2026-06-16`；primary `arXiv:2606.16420v1`；Books review `books-review:SF-2026-ARXIV-2606-16420`。

  **已吸收的语义增量：** security audit playbook 应作为 model/harness 外部的 versioned artifact，经 executable ground truth、replay 与 held-out promotion 后再迁移到弱 Agent
<!-- daily-books-trace:SF-2026-ARXIV-2606-16420:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16988:start -->
- `SF-2026-ARXIV-2606-16988` — Daily `2026-06-16`；primary `arXiv:2606.16988v1`；Books review `books-review:SF-2026-ARXIV-2606-16988`。

  **已吸收的语义增量：** coding-Agent trajectory 可规范化为 program/control-flow fingerprint，用于行为比较与约束注入；trace 相似不等于 semantic correctness
<!-- daily-books-trace:SF-2026-ARXIV-2606-16988:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-24598:start -->
- `SF-2026-ARXIV-2606-24598` — Daily `2026-06-16`；primary `arXiv:2606.24598v1`；Books review `books-review:SF-2026-ARXIV-2606-24598`。

  **已吸收的语义增量：** expert LLM workflow 迁移到 self-evolution 前应先做 convertibility taxonomy、reversible adapter 与 rollback，不直接改写 opaque harness
<!-- daily-books-trace:SF-2026-ARXIV-2606-24598:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17573:start -->
- `SF-2026-ARXIV-2606-17573` — Daily `2026-06-17`；primary `arXiv:2606.17573v1`；Books review `books-review:SF-2026-ARXIV-2606-17573`。

  **已吸收的语义增量：** 多步 tool execution 需要 task-scoped semantic transaction：shadow state、effect outbox、result lineage、delegated authority 与 recovery log 在一次 validate 后统一 commit/abort。
<!-- daily-books-trace:SF-2026-ARXIV-2606-17573:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17929:start -->
- `SF-2026-ARXIV-2606-17929` — Daily `2026-06-17`；primary `arXiv:2606.17929v1`；Books review `books-review:SF-2026-ARXIV-2606-17929`。

  **已吸收的语义增量：** 重复 GUI task 可以把一次成功 trajectory 编译成 checked state machine；store 前应由独立 evaluator 验证 screen predicates，运行时 mismatch 必须回退通用 agent。
<!-- daily-books-trace:SF-2026-ARXIV-2606-17929:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-19795:start -->
- `SF-2026-ARXIV-2606-19795` — Daily `2026-06-19`；primary `arXiv:2606.19795v1`；Books review `books-review:SF-2026-ARXIV-2606-19795`。

  **已吸收的语义增量：** `Agentic Electronic Design Automation: A Handoff Perspective` 路由到 `AGENT-WORKFLOW`：EDA agent handoff 从传文件/自然语言升级为 consumer-defined acceptance contract：artifact 连同 scope、evidence、provenance、authority 和 workflow state 传递，下一 stage 显式 accept/reject；EACP 分离 discovery、message、tool、workflow 与 security/IP 层。旧 stage-local check 共存，但不能替代跨边界交付证据。
<!-- daily-books-trace:SF-2026-ARXIV-2606-19795:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20158:start -->
- `SF-2026-ARXIV-2606-20158` — Daily `2026-06-19`；primary `arXiv:2606.20158v1`；Books review `books-review:SF-2026-ARXIV-2606-20158`。

  **已吸收的语义增量：** `N-Version Programming with Coding Agents` 路由到 `AGENT-WORKFLOW`：N-version coding agents 并行产出独立实现，由测试/静态检查和 adjudicator 汇合，而非信任单次生成；workflow owner 管理 diversity、quorum 与 fallback 到人工。额外 token/latency 的收益依赖故障独立性，相关 hallucination 会击穿多数表决。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20158:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20487:start -->
- `SF-2026-ARXIV-2606-20487` — Daily `2026-06-19`；primary `arXiv:2606.20487v1`；Books review `books-review:SF-2026-ARXIV-2606-20487`。

  **本日已核采用边界：** 该家族只支持device-local API/CLI/GUI策略修复与global剩余链重写的分层，以及CLFE所携失败/尝试/部分进度证据；撤回“仅可逆错误、仅跨设备依赖破坏才升级、已保存durable checkpoint/compensation”的作者实现归因。持久恢复、幂等和补偿仍是须另实现/验收的工程要求。旧Daily/primary/review字段仅作历史追溯。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20487:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20510:start -->
- `SF-2026-ARXIV-2606-20510` — Daily `2026-06-19`；primary `arXiv:2606.20510v1`；Books review `books-review:SF-2026-ARXIV-2606-20510`。

  **本日已核采用边界：** 只支持固定Datalog工具语义与有效marginalbounds下、允许未知相关的最坏风险上界及其SDP保守放松；不采任意Agent policy不确定转移均可验、生产PII校准已成立或人工fallback已验证。保旧Daily/primary字段追溯。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20510:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20785:start -->
- `SF-2026-ARXIV-2606-20785` — Daily `2026-06-19`；primary `arXiv:2606.20785v1`；Books review `books-review:SF-2026-ARXIV-2606-20785`。

  **已吸收的语义增量：** `Fara-1.5: Scalable Learning Environments for Computer Use Agents` 路由到 `AGENT-WORKFLOW`：FaraGen1.5 将 computer-use 数据生成拆为 environment、solver、verifier 三个 owner：live/synthetic 环境承载动作，solver 生成多轮轨迹，三类 verifier 分别判断 correctness/efficiency/critical points；通过的轨迹再按缺陷迭代混入 SFT。不可逆/auth 场景由 synthetic environment 隔离。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20785:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20839:start -->
- `SF-2026-ARXIV-2606-20839` — Daily `2026-06-19`；primary `arXiv:2606.20839v1`；Books review `books-review:SF-2026-ARXIV-2606-20839`。

  **已吸收的语义增量：** `Process-Reward Tactic Evolution for Long-Horizon Bioinformatics Workflows` 路由到 `AGENT-WORKFLOW`：Galaxy agent 将成功/失败 workflow trace 经 process verifiers 转成 tactic library，inference executor 先检索 tactic 再构造 DAG、绑定数据、监控与生物验收；workflow owner 保存 typed artifact/provenance，失败时回到无记忆或 reflection。代价是 tactic 污染与 domain verifier 成本。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20839:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21005:start -->
- `SF-2026-ARXIV-2606-21005` — Daily `2026-06-19`；primary `arXiv:2606.21005v1`；Books review `books-review:SF-2026-ARXIV-2606-21005`。

  **已吸收的语义增量：** `Building Agent Harnesses for Scientific Curation from Multimodal Sources` 路由到 `AGENT-WORKFLOW`：Beaver 把 multimodal scientific curation 拆成 evidence tools、task scaffold 与 artifact-grounded autoresearch；每轮保存属性级 provenance 和 stage-local failure，再由 harness owner 修订工具/流程。缺 witness 时不填值或转人工，而非让 frontier agent自由生成。
<!-- daily-books-trace:SF-2026-ARXIV-2606-21005:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21121:start -->
- `SF-2026-ARXIV-2606-21121` — Daily `2026-06-20`；primary `arXiv:2606.21121v1`；Books review `books-review:SF-2026-ARXIV-2606-21121`。

  **已吸收的语义增量：** 协议约束任务可以在 autoregressive trajectory 上做局部规则编辑；rule coverage、trigger telemetry 与 rollback 必须成为 runtime state
<!-- daily-books-trace:SF-2026-ARXIV-2606-21121:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21445:start -->
- `SF-2026-ARXIV-2606-21445` — Daily `2026-06-20`；primary `arXiv:2606.21445v1`；Books review `books-review:SF-2026-ARXIV-2606-21445`。

  **已吸收的语义增量：** Agent workflow robustness 应把 primitive sequence、state transition 与 recovery branch 显式化，最终成功会掩盖脆弱中间路径
<!-- daily-books-trace:SF-2026-ARXIV-2606-21445:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-28379:start -->
- `SF-2026-ARXIV-2606-28379` — Daily `2026-06-20`；primary `arXiv:2606.28379v1`；Books review `books-review:SF-2026-ARXIV-2606-28379`。

  **已吸收的语义增量：** LEDGER 用显式 dependency graph 组织长期任务状态，retrieval 与 consistency repair 必须围绕同一 node/version identity
<!-- daily-books-trace:SF-2026-ARXIV-2606-28379:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-08049:start -->
- `SF-2026-ARXIV-2606-08049` — Daily `2026-06-07`；primary `arXiv:2606.08049v1`；Books review `books-review:SF-2026-ARXIV-2606-08049`。

  **已吸收的语义增量：** Versioned notebooks make each reusable step auditable state and let validation gates choose code execution or local natural-language fallback when environments drift. 只补这一条机制、non-proof 与旧路径共存边界。
<!-- daily-books-trace:SF-2026-ARXIV-2606-08049:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21891:start -->
- `SF-2026-ARXIV-2606-21891` — Daily `2026-06-21`；primary `arXiv:2606.21891v1`；Books review `books-review:SF-2026-ARXIV-2606-21891`。

  **已吸收的语义增量：** ARTS 在 scientific search tree 中把 hypothesis merit 与 execution quality 分开；audit node 的 code/log 后决定 repair 同一 idea 还是 pivot，并把 search history用于 scientist test-time training。
<!-- daily-books-trace:SF-2026-ARXIV-2606-21891:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21968:start -->
- `SF-2026-ARXIV-2606-21968` — Daily `2026-06-21`；primary `arXiv:2606.21968v1`；Books review `books-review:SF-2026-ARXIV-2606-21968`。

  **已吸收的语义增量：** ViRGo 根据目标尺度与置信度，在 global view、patch zoom 与 attention-guided visual retrieval间路由，避免固定高分辨率同时丢 context 或浪费 token。
<!-- daily-books-trace:SF-2026-ARXIV-2606-21968:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-22175:start -->
- `SF-2026-ARXIV-2606-22175` — Daily `2026-06-21`；primary `arXiv:2606.22175v1`；Books review `books-review:SF-2026-ARXIV-2606-22175`。

  **已吸收的语义增量：** StickyInvoc 把昂贵 model/runtime state 的 create/destroy 与 invocation goodput 解耦：sticky task 持有 node-local state，后续 invocation 继承但不销毁，抢占时按 state owner 重建。
<!-- daily-books-trace:SF-2026-ARXIV-2606-22175:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-13285:start -->
- `SF-2026-ARXIV-2607-13285` — Daily `2026-07-15`；primary `arXiv:2607.13285v1`；Books review `books-review:SF-2026-ARXIV-2607-13285`。

  **已吸收的语义增量：** 新增证据边界：The pipeline derives behavior-oriented handbooks from current code, connects high-level capability descriptions to candidate implementation locations and validates those locations against the repository before planning edits. 该 delta 已进入 `books/part-07-agent/81-workflow.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-13285:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-15901:start -->
- `SF-2026-ARXIV-2607-15901` — Daily `2026-07-18`；primary `arXiv:2607.15901v1`；Books review `books-review:SF-2026-ARXIV-2607-15901`。

  **已吸收的语义增量：** 新增证据边界：An agent workflow may use a learned transition simulator for expensive exploratory steps only if authoritative state remains with the real environment and a router decides when simulation is admissible. Predicted next state is a provisional branch, not a committed effect. 该 delta 已进入 `books/part-07-agent/81-workflow.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-15901:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-16617:start -->
- `SF-2026-ARXIV-2607-16617` — Daily `2026-07-19`；primary `arXiv:2607.16617v1`；Books review `books-review:SF-2026-ARXIV-2607-16617`。

  **已吸收的语义增量：** 新增证据边界：Live MCP grounding plus procedural Skills lets an Agent propose typed graph mutations; the platform backend owns schema/acyclicity validation and one canonical DAG shared by visual and conversational editing. 该 delta 已进入 `books/part-07-agent/81-workflow.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-16617:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-21898:start -->
- `SF-2026-ARXIV-2608-21898` — Daily `2026-08-23`；primary `arXiv:2608.21898v1`；Books review `books-review:SF-2026-ARXIV-2608-21898`。

  **已吸收的语义增量：** 论文把 synthetic web environment 表示为页面、链接、数据库记录、state-change marker 与 task constraint，并在训练前修复结构、语义、一致性和可行性缺陷；运行时仅通过验证过的 marker 提交持久状态。500 个六领域环境支持作者范围内的 feasible-task 与 transfer 结论，但生成分布、repair verifier 和真实网站漂移仍限制证据。
<!-- daily-books-trace:SF-2026-ARXIV-2608-21898:end -->

- 2026-09-02：REVISE，[arXiv:2609.00643v1](https://arxiv.org/html/2609.00643v1)，采用 §3 的执行中 read provenance 与 commit-time validation 边界。§4.1、Appendix A.6 的受控 revision 实验支持细粒度复用设计，不把全部运行计数当成独立 adversarial 实验，也不将观察到的无 stale commit 外推为生产保证；跨进程协调、crash 与未受控外部 effects 不在所采用结论内。证据审阅与写后复核见当日 Daily。

- `SF-2026-ARXIV-2601-08158` — Daily `2026-01-15`；[WISEFlow exact-v1](https://arxiv.org/html/2601.08158v1) §3.2–3.3、§5.3–5.4/limits、A.1/A.2.2–3。2+2+2=6，log-induced procedure与last-success-step/soft prerequisites具体gap深入；不授环境真值/硬dispatch授权。same-task oracle条件、LOTO下降、虚构前提/复杂分支定位与额外summary/check成本保留；未运行代码或复现。root必要原源/现owner写前通过并授窄锁，root实际正文/前后邻接及末注非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2602-14849` — Daily `2026-02-18`；[Atomix exact-v1](https://arxiv.org/html/2602.14849v1) §3–5、§6.1–6.4/limits与A.1/A.2。3+3+2=8，资源 progress frontier 与 effect-class finalization 分工深入；不采用后来 v2 footprint sealing。较早工作耗尽须由 orchestrator 正确证明，分类/暂态外显/补偿失败与内存去重、单进程限制近正文；真实试验主要顺序、NoFrontier/retry混杂、speculative mock不确定性及未隔离per-resource locking不授因果优越或生产保证。root 必要原源与 owner PRE 通过；实际正文、完整邻接及末注经 root 非作者 POST 通过，窄锁释放，不授日级。未核实现或复现。

- `SF-2026-ARXIV-2602-15564` — Daily `2026-02-19`；[exact-v1](https://arxiv.org/html/2602.15564v1) §3与必要oracle/主要对照；2+1+2=5，finite workflow oracle与actor可用性探索深入，union非可学/异质性非严格gap，pseudo feedback/API预算与mask反侧保留。root 必要源/actual owner PRE 通过并授窄锁；作者正文/完整邻接已顺读，root 非作者正文/完整邻接及末注 POST 通过，窄锁已释放。未核实现/复现，非日级 Gate。

- `SF-2026-ARXIV-2602-17646` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17646v1) §4/5、prefix-domination与阈值proof及受限交互评价。2+2+2=6，题内固定/题末反馈的AI-set omission分支定点深入；不授人类最终正确或execution approval，宽set/额外真值与score费用及回退近文。root必要原源/actual owner PRE通过并授窄锁；作者实际正文/完整邻接已顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放。未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2601-05487` — Daily `2026-01-13` 增量；[EvidFuse exact-v1](https://arxiv.org/html/2601.05487v1) §4.2/§5.4/AppendixA。2+2+2=6，证据到达与固定叙事顺序差额深入；不发明commit/provenance协议，实际API/时间及工具失败反侧近文。独立原证/actual owner PRE通过，root授Ch81窄锁；作者完整局部邻接顺读，root非写入者实际199–226完整邻接及本末注POST PASS，窄锁释放。未核artifact/复现，非日级Gate。

- 2026-01-28 来源遗漏补查，arXiv:2601.17915v1：本日具名必要 Source 复用；root 实际逐字拟文、对应正文完整局部邻接 PRE 通过后授本段与自身末注窄锁。已写入，resume_20260128_audit 非作者实际正文、完整局部邻接与自身末注 POST 通过，窄锁释放；原直接反侧与费用/失败回退近正文保留，未核 artifact 或复现。<!-- source-family:SF-2026-ARXIV-2601-17915 -->
- 2026-01-28 来源遗漏补查，arXiv:2601.17471v1：本日具名必要 Source 复用；root 实际逐字拟文、对应正文完整局部邻接 PRE 通过后授本段与自身末注窄锁。已写入，resume_20260128_audit 非作者实际正文、完整局部邻接与自身末注 POST 通过，窄锁释放；原直接反侧与费用/失败回退近正文保留，未核 artifact 或复现。<!-- source-family:SF-2026-ARXIV-2601-17471 -->

- `SF-2026-ARXIV-2602-11782` — Daily `2026-02-14`补查；[exact-v1](https://arxiv.org/html/2602.11782v1)，2+2+2=6。必要Source经review_20260214非作者限定通过，actualowner/完整局部与逐字PRE经root通过并授本一段及本人末注窄锁；作者已实际顺读新正文与完整邻接，root非writer actualPOST通过、窄锁释放。费用、直接反侧与回退近正文，不授全recipe、实现复现或DAY。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-QWEN-CODE-0-25-1` — Daily 2026-10-12；[release v0.25.1](https://github.com/QwenLM/qwen-code/releases/tag/v0.25.1)（`c1a8218`）及必要PR13291/13352、对应outcomes/ledger代码，1+2+2=5。仅receipt→模型投影恢复与process-group归属/停止证据，不将M5未启用阶段的说明变成release默认上线证明，不授任意exactly-once、副作用回滚、断电fsync或Windows生产验证。实现读域与独立复核见本日日报，未复现实验。

- `SF-2026-ARXIV-2603-23483` — [SpecEyes exact-v1](https://arxiv.org/html/2603.23483v1)必要§3–5/Eq1–16/T1/F3–6文字；只large初筛→small完整toolfree回答→min-token受限gate/residual预算接口。保margin非概率/holdout未闭、单query依赖非跨query串行、HR8K反慢/mean质量退和完整前端/拒绝费；不采exactspeculation、通用吞吐界、无损或行动安全，未核code/全部曲线点值/复现。

- `SF-2026-ARXIV-2603-25031` — [exact-v1](https://arxiv.org/html/2603.25031v1) III–V；仅progress-offer/user-consent分责与旧summary/最新turn接口。保模拟/选定抗拒人口、IAR非100%、组件捆绑与异步race未验/全部费用；不采临床effect、永不违背意愿或无损实时，未核artifact/复现。

- `SF-2026-ARXIV-2603-29624` — Daily2026-04-02补04-01；[exact-v1](https://arxiv.org/html/2603.29624v1)S3.1–3.5/Alg1、S4/6，2+2+2=6，仅same-trajectory gold/test probe→evidence/opcap/verification三项绑定。保12API×四mode×100/4800、MacM4/16GB、singletrajectory/noCI、provider漂移、30.3vsstrict8.0与hostenergy非remote全账；制备/调用/恢复全费，不授视觉唯一因果或完整正确/安全；未核代码/复现。

- `SF-2026-ARXIV-2604-09718` — Apr15补Apr14；[exact-v1](https://arxiv.org/html/2604.09718v1) §3.1–3.4/4T1–2/§5.1–5.5，2+2+2=6，网页blueprint/确定control spine/selector-healing proposal具体gap深入。只受测singlecompile/HITL与successfulblueprint条件，healing/autorecompile为尚未验证未来分支；保DOM裁剪/定位错对象、repair/人工/浏览器全费与重新审批，不授全流程O1/自动近100%。root必要Source/date/actual owner/修正逐字PRE通过授两段+本人注窄锁；作者已写并顺读完整邻接，root实际非writer完整邻接/本人注POST通过；作者仅同步本注并最终实读回，窄锁释放。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-17612` — Daily2026-04-22补Apr21；[MSC/ZipperGen exact-v1](https://arxiv.org/html/2604.17612v1) §3–5/Def11/Th5.1及6的properties/7结论必要，2+2+2=6。global协议→lifelineprojection→branchcontroltag具体差额；finite/reliableunboundedFIFO/局部函数可执行/loops终止下结构性质非fairness、真实调用终止/授权/sideeffect原子性，广播与projection全费近文。fresh实际必要Source与root actual owner/A51逐字PRE通过并授窄lease，作者已写并顺读完整邻接；root实际非writer正文/完整邻接/本人注POST通过，窄lease释放，作者仅行政同步并实际读回，无代码复现或DAY。

- `SF-2025-ARXIV-2509-02121` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.02121v1)§3/Alg1/4.1–4.6/T2–4/6必要，2+2+2=6。仅同DAG批query的operator驻留/placement与准备/执行分责，保max-load漏依赖等待、beam非最优、KV兼容/未来长度、吞吐非tail/质量和全费；不采精确cost/原数值差或任意跨backend KV，未看图像/全附录/代码/复现。Ohm§59/64必要Source/评分/具体gap/逐字PRE通过，root已协调完整FlowCompile end后/有限oracle选择前本单段/独立marker/本人注；已按批准稿真实保存，Ohm§78一次真实非writer完整新增/完整直接两侧/本人注POST通过，按root既协调本指定窄位即时生效释放；不预整日DAY。

- `SF-2025-ARXIV-2509-02751` — Boyle，Daily2025-09-05补Sep4；[exact-v1](https://arxiv.org/html/2509.02751v1)§2–4/T1–2及必要§1/5/6，2+2+2=6。仅开放Agent内局部声明程序/物理优化分责；保future logicalrewrite、实验性cache与相似非兼容、两query各3run/完整输出未验、T1时延反退/模型与全费混杂，不授通用SQL编译/生产收益。未核图像/原数据/实现或复现；root33实际必要Source/owner/60.1逐字PRE通过并授本精确位，作者按批准原稿实际保存本一段/独立marker/本人注，root35已一次真实非writer完整新增/完整两侧/本人注及限定两层QA通过，本精确位生效释放；本注仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2610-04089` — [exact-v1](https://arxiv.org/html/2610.04089v1)，Daily2026-10-07/Oct6窗，2+1+2=5。期望atomic-question预算/质量联合工作点，保test违约、非劣效/metric语义与全部费用；reader2 R2-3 Source/date/owner通过，literal PRE/实际POST另记，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2605-26521-supp` — Daily2026-05-28补May27自然日；独立reader实际[Structural Coverage v1](https://arxiv.org/html/2605.26521v1)§II–IV必要源与当前owner/日期合证，2+2+2=6。仅结构witness极性、attempt/refusal/真实effect及mock harness边界；保403义务、23/248为attempted restricted-call而非成功越权/拒绝覆盖，摘要与正文允许/委派分母矛盾不采用正向比例，N5/single gpt4.1mini/run有限及全费。未核真实工具/artifact/复现；root授原family两段后/EvaluationRun前本单段及本人note，实际POST见本日SUP/REVIEW，不预DAY。

- `SF-2025-ARXIV-2509-09194` — Carson，Daily2025-09-13补Sep12；[exact-v1](https://arxiv.org/html/2509.09194v1)§2.2–5/7/B必要域，R48首Source/Zeno91一次独核，正式2+1+2=5，唯一Ch81。只event级request/softBlock priority与multi-sync、绝对hardBlock分责，不采人机协同已有流程作新贡献；保六固定opening后partial verification/单sync共priority与全部人审运行检查费，不授全局安全/必胜/权限覆盖。未核全listing/代码release/运行或复现；Zeno103逐字PRE/root本次fresh精确新授已过，作者按R66原三项真实保存，Zeno109唯一实际nonwriter完整新增/完整直接两侧/本人注/限定diff POST通过，第19实际整合生效并释放指定窄位；本注仅同步既成事实，不第三核或预DAY。

- `SF-2025-ARXIV-2509-09255` — Carson，Daily2025-09-13补Sep12；[exact-v1](https://arxiv.org/html/2509.09255v1)§3–5/7–9/AppB–C必要域，R63首Source/Zeno100一次独核，正式2+1+2=5，唯一Ch81。只WHAT输出内容/格式/模态→HOW可答input兼容门，保头向近似gaze/1vs3.5s未拼、fusion/history未来、WoZ/10人/交互更慢与全费。6.2s只generation不授自主timing/净SLO，gesture识别非授权，未核全像素/代码/XR或人试复现；Zeno107逐字PRE/root本次fresh精确新授已过，作者按R69原三项真实保存，Zeno113唯一实际nonwriter完整POST通过，I21生效/窄位释放，未DAY。
- `SF-2026-ARXIV-2610-25739` — Daily2026-10-21补Oct20；oct21_resume_core_author B-R20必要Source/actualowner/完整PRE原样通过，root授精确单段+本人注。作者已保存批准稿并自读完整邻接/本人注；独立复核者B-R29一次actualPOST通过，窄位生效释放，仅行政同步不第三读；未核代码/复现，不授DAY。

- `SF-2025-ARXIV-2509-11787` — Bernoulli，Daily2025-09-17补Sep16；[exact-v1](https://arxiv.org/html/2509.11787v1) S2–5/T3–6必要域，133/L180最小层复用、152剩余必要Source/L201一次采用，2+1+2=5/唯一AGENT-WORKFLOW Ch81。只分类证据先选择repair或suppression产物、原warning/新旧检查版本与最终关闭分责；保NOSONAR同行其它规则、19误压制、允许改tests需独立意图、plausible与人工正确人口/全费。未代码/图像素、容器修复或上线复现，不授程序语义/安全率或SLO。L204原三项纯PRE及root本轮fresh指定窄位通过，Bernoulli按156原三项真实保存；完整新增/直接两侧/本人注已实际自读，L210唯一actual完整POST通过，I33生效/指定窄位释放，仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2606-15874` — Daily2026-06-16旧retained链恢复（Jun17补查发现），原June14/3+3+3=9保留；exact-v1 §2–4/C–E必要，仅code-owned caller/callframe–summary–trace接口。保返回值仍选分支、depth/width/frame共同界、summary损失、GUI榜非matched/全域与全费，不授程序绝对可靠/selfevolution正确或effect许可；未核实现/复现。root§34已唯一实际完整POST通过，本指定窄位生效释放；本句仅同步既成事实，不重Source/正文或预DAY。

- `SF-ANTHROPIC-20261027-JUDGMENT-CALLS` — Daily2026-10-28/Oct27窗；[官方PDF](https://www-cdn.anthropic.com/519c17a5d23a794e8b6d50a854048d0b61e0d73a.pdf) §3–5/Table2/A.1–5，2+2+3=7，仅开放判断中的随机lean反例与合法approval不等认知独立。195trial participant-cluster H1 arm contrast=.72、CI[.60,.83]，flip解释需no-backlash；H2 adjustedCI跨零，38例post-treatment、82% in-sample和noAI自选不作额外因果主张。固定Opus4.8/单领域外任务、强lean与编码限制保留；注册晚于17人启动，两例外未独核，不授严格前瞻预注册保证。设计要求非已验证缓解方法；未核代码或复现，实际写后复核以本日ORG/REVIEW为准。

- `SF-2026-ARXIV-2606-17929` — Daily2026-06-18补Jun17；精确17929v1，消费sole§107必要3–5。只runtime predicate/store reset+evaluator/corpus-missfallback分责，Alg1与as-shipped无fallback分开；p.84不证等效、同平台复用相关、OOD warm16.7对unpairedcold20/30不授迁移。Cold额外162/217%wall与58程序小库/selector全费保留，真实副作用不可照抄reset重放，原6不变；未核运行/code/复现，sole§109完整PRE通过，实际保存/自读/POST只按canonical真实层。 保留原06-17 daily-books-trace及其两句摘要，不把章末摘要替实际新body；具名Jun17正式表无该候选，本次补足具体正文。

- `SF-2025-ARXIV-2510-21407`：Daily2025-10-28补Oct27；R19必要/R25实际gap，2+1+2=5。仅fail/success population与repair/quality预算分责，保pre/post-synthesis人口/非全同预算和工具全费，不扩RTL应用树；未运行实现/复现，完整PRE/SAVE/自读/solePOST据本日实际层。

- `SF-2025-ARXIV-2510-23487`：Daily2025-10-29补窗；复用sole已成exact-v1必要支持/反侧，writer已实际读具体结论与owner差额，未核代码或复现。按R40真实memory-discipline gap，仅exact-v1 acceptor层级与假设；不回填后版概率trace或认证真实ReAct。

- `SF-2025-ARXIV-2510-23564`：Daily2025-10-29补窗；复用sole精确v1必要及R47实际owner差额，未核实现或复现。当前signature/显式namespace与placeholder递归展开的更窄policy可见性，区别活动祖先frames。

- `SF-2026-ARXIV-2611-02926` — Daily2026-11-04（Nov03BJT）；[exact-v1](https://arxiv.org/html/2611.02926v1)，原件`papers/2026/11/_sources/daily-20261104/slice4-2611.02926-v1.raw`。source_slice首次必要读III–VI、Alg1与VIII，2+2+2=6，fail-open受影响内容深入；仅共享多资源准入→拒绝→durable timer释放worker→重新准入接口，不把估计记账当真实cap保证。保已知/唯一消费/scope假设、degraded-open故障烟测非安全证明、mock固定窗口/五重复95%CI与吞吐/优先级反侧及全状态/history费用；accepted轻检不冒充早public。source_slice实际owner/完整稿经root PRE，已按授权SAVE并自读，实际POST待root；未核代码或复现，不预I/DAY。

- `SF-2026-ARXIV-2606-25207` — Daily2026-06-26补Jun25；[exact-v1](https://arxiv.org/html/2606.25207v1)§3–5/T1–2/§7/B1必要，原2+2+2=6/近似crossiteration接受接口深入。只one-step预测feedback→下一proposal及容差-v-actionidentity分责，保multiset/randomgrandmean条件、EI未校准、tau非qualitybound、PD1replay/短eval与异费及全loop计费，不采NFL/全轴winner/零regret/最坏serial或实现SLO；未核代码/图像素/复现。root R75首次必要/actualowner/完整稿PRE通过，作者按Learned Transition完整三段后窄SAVE；指定非writer source_b实际POST以后到记录为准。

- `SF-2025-ARXIV-2511-00330` — Sagan，Daily2025-11-05补Nov04BJT；exact-v1 §5–8/Alg1/Eq1–9/T1–5、AppA–C及D4必要，2+2+2=6，仅verification飞行与依赖suffix前跑/修订后consumer资格分责gap深入。保faultpopulation/拓扑heuristic、路由objective非全局GRPO证明、LLM equivalence/词面非状态等价、真实effects不可撤与Texec/Tvrf/尾部反侧及全费，不采精确recipe/最优/安全复用保证。图仅caption/text，未核code/trace或复现；完整PRE/真实SAVE/fullselfread/同solePOST只本日后到实际层，不预签。

- `SF-2026-ARXIV-2611-05269` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.05269v1)，2+2+2=6；sole S76必要/S77完整PRE；仅shared-host command admission与hint实测校正，保hard memory/soft window、rootfs非process/external rollback、75of89/IO低/1573与1946分母、checkpoint max29.69/空间与全费ND。作者已亲读实际完整双肩接受，窄SAVE后完整自读；sole actualPOST以本日后到真实记录为准，未核代码/运行或复现，不预I/DAY。

- `SF-2026-ARXIV-2607-00990` — Daily2026-07-03补Jul02；exact-v1 II-A/III–VI必要与V关键表，2+2+2=6，same sole R65 Source。仅requirements→multi-facet BRT runtime-probe→诊断/patch接口差额深入；保F→F/partialpatch、prompt非穷尽、436/107与50五run人口、额外API费及原独立回归。未核代码/复现；same sole R67完整PRE原稿通过、root指定窄位许可；作者真实SAVE/selfread后交same sole actualPOST，不预I。

- `SF-2026-ARXIV-2607-00597` — Jul03补Jul02，2+1+2=5，exact-v1 §2/3setup/4/5/A2/C相关，soleR101有效。只generic DAG训练/离线corruption偏好差额，非科学领域应用；保主clarify后单retrieval、sim读gold/有限leakcheck、6志愿者/one-shot/排除成本，无代码复现/闭环生产保证。PRE/SAVE/POST依后到事实。

- Daily2026-11-11（Nov10BJT）：`SF-2026-GOOGLE-ALPHAPROOF-CODE`官方Nov10 57页技术稿pp1–6/9–11/24–27，由root原件必要域审阅后作者复用。只held-out命题的传递定义/允许axioms与受控amendment；保spec/ISA/contracts/crypto可信域、两bug仅symbolic与完整费用。未核全部密码学证明/实现/复现。root R11完整PRE授窄位，作者实际保存/邻接自读；actualPOST以后到本日REVIEW为准。
- `SF-2026-ARXIV-2607-05297`，[exact-v1](https://arxiv.org/html/2607.05297v1#S3)§3.1–3.5/Alg1–2/4.1–4.4/5及limits必要，2+2+2=6，仅branch-local task/meta双snapshot与快慢对象；保SingleLevel多项混杂、H扫3H快环非全compute配平、validation/heldout与全费，未运行artifact/全模板。root已实际核完整PRE及两肩并授局部位；作者实际SAVE/fullselfread，root actualPOST待核。

- 2026-07-11 omission supplement / 2607.08124v1：R35必要层复用，§3–4无gold test-time program状态/trace proxy补核；与累计有评分经验搜索区分，不授线上正确性、后batch泛化或运行隔离已实现。

- `SF-2026-ARXIV-2607-14890` — Daily2026-07-18补Jul17；exact-v1 §3/4/5.1/5.2/11必要，2+2+2=6，仅current-round/lane PASS的run-id顺序与material/scope语义freshness差额深入。未解决FINDING指回既有ATP，不复制一般gate/完整receipt或3×2quorum。保tracked-tree不含全部执行环境/local-key不证执行真值、9240 powered cells hash为null不等完整生命周期门、A4与budgeted A2′未配平/具名反退与全费；未核实现或复现。PRE/窄位/SAVE/fullselfread/sole实际POST以后到真实事实为准。

- `SF-2025-ARXIV-2512-11067` — Daily2025-12-16补Dec15；sole R62 exact-v1§2–6初例/8必要实际层复用，2+2+2=6，仅schema函数签名→versioned实现→关系tuple/粗细lineage物化消费者gap深入。保sequential prototype/单MMQA电影query/模拟user/GPT4o预填首view、wide仅table/ID不跨doc及全费；不采事务隔离/自动全修/平行收益或最低费，未核实现复现。PRE/SAVE/actualPOST依本日。

- `SF-2025-ARXIV-2508-00500` — Daily2025-08-05，Pro2Guard exact-v1 §3/Alg1–2/PAC/4.1–4.4/5.2；6分标准必要，仅局部DTMC预测与介入/缓存身份gap深入。保Markov/IID/support前提、time-bounded/STL缺口、unsafe/completion取舍和全部采样/验证费；未核代码/实机或复现，不授开放Agent/真实控制安全，实际PRE/SAVE/POST见本日REVIEW。

#### Review notes

- `SF-2026-ARXIV-2606-21891` — primary `arXiv:2606.21891v1`；exact-v1 URL=`https://arxiv.org/html/2606.21891v1`；Method=`https://arxiv.org/html/2606.21891v1 — §4 ARTS; §4.1 Expanding a Search Tree with Agentic Reasoning`；Evaluation=`https://arxiv.org/html/2606.21891v1 — §6 Experiments and Analysis; Appendix I Additional Experimental Details`；Non-proof=`https://arxiv.org/html/2606.21891v1 — §7 Discussion — Limitations and Ethical Concerns`。
- `SF-2026-ARXIV-2606-21968` — primary `arXiv:2606.21968v1`；exact-v1 URL=`https://arxiv.org/html/2606.21968v1`；Method=`https://arxiv.org/html/2606.21968v1 — §3 Motivations: Understanding the Resolution–Context Trade-off; §4 Proposed Method: ViRGo`；Evaluation=`https://arxiv.org/html/2606.21968v1 — §5 Experiments; §5.1 Experimental Setup`；Non-proof=`https://arxiv.org/html/2606.21968v1 — §7 Limitations`。
- `SF-2026-ARXIV-2606-22175` — primary `arXiv:2606.22175v1`；exact-v1 URL=`https://arxiv.org/html/2606.22175v1`；Method=`https://arxiv.org/html/2606.22175v1 — §II Implementation of an LLM-integrated Claim Verification Workflow; §III Transforming the Workflow to Enable StickyInvoc`；Evaluation=`https://arxiv.org/html/2606.22175v1 — §IV Evaluation; §IV-A Experiment Settings`；Non-proof=`https://arxiv.org/html/2606.22175v1 — §I-E Limitation of the Proposed Approach`。
- `SF-2026-OPENAI-PERFORMANCE-FACTORY` — Daily 2026-11-20（11-19 窗）；[OpenAI Engineering 原文](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/)的 Regression Workflow 与 Evaluating Investigations 小节，2+3+2=7。仅采用部署只唤醒验证、以原基线分完全恢复/残余另案/未改善重开。历史回放受指标保存及可见证据限制；人工诊断样本与调查量均不是受控因果或恢复用时证据。未核内部实现或复现。独立复核以本日原始记录为准。

- `SF-2026-ARXIV-2611-21298` — Daily2026-11-18窗Nov17；exact-v1 §3/4及§5.1/5.3/5.4必要，2+2+2=6，仅 typed execution graph 的 effect-free 首 request preparation 与 complete-request once-reuse 差额深入。保 trusted summaries/fair scheduling/额外请求不改 availability 条件、possible behavior 非 probability law、shared alias 与原 tool 执行、五 app/一次优化 builder 且公共 compiler 费排除、routing 至首 response 间隔非E2E；不授类型即真值或认证，未核sourcecode/运行复现。主锚 S4.SS3 已实际核；PRE/SAVE/POST依本日实际记录。
- `SF-2025-ARXIV-2512-16676` — Daily2025-12-20补Dec19；2+2+2=6，R61 exact-v1§4–5/7.7–8/8；仅全局表 read/write key 绑定、静态图与复用优先/合成后独立样本闸。保 18 query 的 text/code GT 分账及 Hard 反退，Qwen2 code/knowledge 对 base 的退步、混料不等规模匹配、全费用与运行配置 ND；不采程序等价、自动合法排序、无副作用或生产规模；未复现。
