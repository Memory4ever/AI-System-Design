# 第84章 Agent Platform

**Knowledge Tree:** Part VII Agent：从回答问题到执行任务
**Stable Knowledge Node ID:** `AGENT-PLATFORM`
**Legacy Chapter:** Ch80
**Status:** 本版定稿

**Roadmap Intent:** 从单个 Agent 到可治理、可观测、可复用的 Agent 平台。

## 本章要回答的问题

一个 Agent demo 变成平台后，需要管理哪些新对象和控制闭环？Agent Platform 与 Part VI AI Platform 是两套系统吗？如何评估一个长期执行、调用工具并产生副作用的 Agent？

本章的核心判断是：**Agent Platform 是 AI Platform 对有状态行动循环的扩展。它统一 Agent definition、run、context、memory、tools、workflow、evaluation 与 policy，但复用 Part VI 的 identity、resource、evidence、cost、tenancy、security 和 recovery substrate。**

[上一章](83-mcp.md)解决了能力和远端任务怎样连接，却没有决定整项任务由谁管理。对 T-42 而言，模型的一次回答可以很快结束，工单运行却可能还在等核验、审批或对账。顺读先分清 [request 与 run](#serving-结束不等于-agent-任务结束)，再看[三个平面](#三个平面)怎样衔接，并用[轨迹验收](#evaluation-从答案扩展到-trajectory)和[版本发布](#releasecanary-与-rollback)检查闭环。恢复、调度、Skill 与 harness 的分支都依赖这条可追溯的对象链。

## Agent 改变了平台的控制对象

模型服务的主要对象是 request 与 token-generation state。Agent 增加：

```text
goal
plan and workflow state
context assembly
memory read/write
tool/action intents
external side effects
delegation
human approvals
long-running events
```

请求完成不再等于任务完成。一个 Agent run 可能持续数分钟、数天，被暂停、等待用户、跨多个模型与工具后再恢复。

## Serving 结束不等于 Agent 任务结束

Model Serving 的一次成功通常以 token stream 正常结束、请求状态释放为边界：

```text
request
→ Prefill / Decode
→ token stream
→ completion / cancellation
→ release KV and request state
```

Agent Runtime 则把模型输出解释为候选 decision，再经过 policy、tool execution 和 environment observation 推进任务：

```text
goal
→ assemble Context
→ model proposes action
→ validate schema / permission / budget
→ execute or request approval
→ observe environment
→ commit task state
→ continue, recover or terminate with evidence
```

这使 AI System 的权威状态从模型请求扩展到运行时编排。至少要分开四类对象：

| 状态 | 生命周期 | 所有权与用途 |
| --- | --- | --- |
| KV Cache | 一次或一段模型生成 | Inference Runtime 用于避免重复计算，不是业务真值 |
| Context | 当前 model call | Agent Runtime 组装的可见输入，可能被截断或重建 |
| AgentRun / Workflow state | 整个任务 | 记录 step、approval、side effect、budget、retry 与 terminal evidence |
| Memory | 跨 step 或跨 run 的派生信息 | 受 provenance、retention、权限和更新 policy 管理 |

如果把 AgentRun 只保存成 transcript，工具是否真正执行、外部状态是否提交、重试是否重复产生副作用都无法可靠恢复。反过来，让 Serving Engine 持有业务 workflow authority，又会把毫秒级 token scheduler 与分钟到数天的任务状态机耦合在一起。

因此，模型负责产生语义判断与 action proposal，Agent Runtime 负责状态转换和编排，Tool/Environment 拥有真实副作用，Policy plane 决定哪些转换被允许。只有 terminal evidence 满足任务 contract，才能把“请求成功”提升为“任务完成”。

## Agent Definition 与 Run Identity

可部署 Agent definition 至少绑定：

```text
agent_id + immutable version
model/runtime policy
prompt/context assembly versions
memory policy/schema
tool/MCP allowlist and versions
workflow definition
evaluation suite
authorization/delegation policy
budgets and SLO
owner / rollout status
```

`AgentRun` 是该 definition 在某个 goal/principal 下的一次执行：

```text
run_id
agent_version
principal / tenant
input and consent
event/state history
artifacts and side effects
budget consumption
terminal evidence
```

例如，两次“生成并发送周报”可以使用同一 Agent definition，但每次独立运行都要有自己的 run ID，分别绑定收件人、适用的审批与发送回执。收件人可以相同，上周的回执却不能证明本周也已送达。定义说明允许怎样执行，run 记录这一次实际怎样执行；把前者的可用性当后者的成功，会把安装完成误记为任务完成。

Mutable alias 可用于 rollout，但 run 必须解析并记录实际版本。

### 从完整物化到分层实例化

最直接的 Agent 实例化方式，是为每个实例复制完整 definition、继承状态与工作区。实例数量少、状态小，或隔离要求高于启动成本时，这种完整物化边界清楚，也最容易调试。进入大量有状态实例后，稳定定义与共享祖先被反复复制，启动延迟、内存占用和 lineage 管理开始随实例数增长；此时需要把“一个实例是什么”与“它最终解析出的有效状态”分开。

一种可行的演进是把实例状态拆成三个层次：definition substrate 保存不可变的角色、能力与 policy；reference substrate 记录继承关系和共享祖先；resolution substrate 在执行时把这些层与实例自己的 copy-on-write overlay 合成为有效状态。这样，平台而不是模型拥有定义身份、引用 lineage、解析规则与垃圾回收；`AgentRun` 只拥有本次运行的局部偏离，工具和环境仍拥有真实副作用。实例化因此不必复制全部稳定状态，但这不意味着已有“常数时间”的生产证明。

分层实例化把复制成本换成了解析纪律：resolver 必须确定、可缓存、可审计，并正确处理权限继承、cache invalidation、并发写入和祖先回收。任一环节含糊，实例看到的状态就可能随执行时机变化，甚至继承不应获得的能力。状态很小、实例很少、resolver 无法给出确定语义，或安全域要求彻底隔离时，完整物化仍是更稳妥的旧路径。

<!-- source-family:SF-2026-ARXIV-2604-12129 -->

长任务还需要把消息、tool calls/errors、workspace effects、memory interactions、usage、branch lineage 与 evidence
组合成一个可传递的 typed Session value。仅保存 transcript 最直观，但无法安全表达 branch、merge、persist、
resume 与 release；只保存最终 artifact 又丢失形成它的状态和副作用。平台可以让 Session 经历：

```text
create from pinned AgentRun definition
→ transform under typed action and environment state
→ branch with shared immutable ancestry
→ merge with explicit conflict/evidence policy
→ persist or replay without repeating external effects
→ release only with terminal evidence
```

Session 不是新的 authority：branch 不复制 credentials，merge 不自动解决 workspace/Memory 冲突，replay 默认
消费 recorded result 或 sandbox，而不是再次执行真实副作用。Typed state 提高 lineage/recovery，却增加 schema
evolution、large-state serialization、privacy retention 与 sandbox lifetime。OpenRath 提供 reference-architecture
evidence，不提供 benchmark superiority；短、无分支、无副作用的 prompt loop 仍不需要这套重量。

恢复界面若重放 wire history，还必须把消息形状与当前交互资格分开：归档中可以保留 approval 等 request-shaped message 及原 request ID，但这次 replay occurrence 只供展示，不应再次弹出审批或发送 response。客户端应显式记录 live/replay mode 与本次 occurrence，只有 live pending request 才进入回复路径；原 ID 不是新的授权。Kimi CLI 1.9 的[Wire replay 接口](https://github.com/MoonshotAI/kimi-cli/releases/tag/1.9.0)要求客户端不响应归档 requests；server 用独立 replay/streaming 状态约束当前回放，并返回本次已发送消息计数，但不证明恶意客户端已被服务端全面阻止，也不保证旧记录完整、损坏记录已修复或重复 ID 可跨任意重连安全匹配。Mode、序列化与恢复状态增加维护成本；历史格式不可验证或缺少 live pending identity 时，应只读展示或重新取得审批，短会话仍可使用不含 replay 的简单消息循环。<!-- source-family:SF-2026-KIMI-CLI-1-9 -->

## 三个平面

```text
Control Plane
  definitions, registry, policy, workflow, scheduling, rollout

Execution/Data Plane
  model calls, retrieval, memory access, tools, MCP, environment

Evidence Plane
  trajectory, evaluations, metrics, logs, traces, audit, cost
```

三个平面不是要求部署成三个服务，而是分开决定、执行和取证：控制面批准某次发送，执行面与邮件服务交互，证据面保存实际结果。它们可以同进程实现，但模型生成的“已发送”不能替换邮件服务回执，日志里有一条请求也不能代替授权。

在 T-42 的设计中，控制面把这次 run 绑定到主体、租户、Agent definition 与适用策略，限定只能更改处置说明；执行面读资料、从模型取得候选，再经工单服务执行获准操作；证据面按 run 关联来源版本、拟改字段、权限决策、外部回执和核验结果。它应能回答“改动依据是什么，谁放行了哪个版本，现在能够证明什么”，但不需要把所有资料或凭证复制进日志。[第 57 章](../part-06-ai-infrastructure/57-what-is-ai-platform.md)的三个平面没有被替换，这里把模型资产、训练和服务的治理扩展到了有状态任务。

Control plane 不应阻塞每个 token，却必须控制每个高风险 transition。Execution plane 不能自行修改 policy。Evidence plane 提供 replay、incident 和 improvement 所需 observed state。

## Agent Runtime State Machine

第81章解释 durable workflow，第82章处理委派后的多个执行者；平台在此统一它们的身份、资源和状态入口，而不重写每个业务状态机。

一个通用 run 可表达为：

```text
Created
→ ContextReady
→ Planning
→ Acting
→ Observing
→ Reflecting / Replanning
→ Waiting
→ Succeeded | Failed | Cancelled | Escalated
```

具体 workflow 可增加 domain states。关键是每次 transition 都可恢复、可审计，并绑定 actor、policy、budget 和 side-effect evidence。

状态机还必须区分“这次调用失败”和“这次请求不应继续”。在自定义 provider 的错误格式不稳定、且尚未输出内容时，宽松重试能够掩盖暂态网络故障；但安全拒绝不能进入这个兜底分支。Runtime 应先识别 provider 的拒绝信号，再分类错误和决定重试，不能从拒绝说明里的“500”等文本反推网络状态；否则同一个拒绝既可能被反复提交，也可能在监测中被误记为可恢复故障。拒绝只终止当前模型调用，不自动证明整个 Agent 任务成功、取消或安全。

相反，输出前的暂态 TLS 故障可以在预算内重试；已有可见输出后，则要保留失败与部分结果，不能透明重放成一次完整调用。这种分支把可用性换成错误语义、输出提交点和 provider adapter 的维护成本。MiniMax Code 的[精确实现与测试](https://github.com/MiniMax-AI/minimax-code/commit/9150441)提供了 BYOK 拒绝优先与输出前后分流的局部例子，并不证明所有 provider、错误文本或真实网络都被正确识别。信号不可靠时，应保留未知原因并停止自动重试或转人工，不把一次 classifier 判断当作全系统安全保证。<!-- source-family:SF-MINIMAX-CODE-0-6-0 -->

空输出也不能只靠“当前 busy”判断恢复进度。[MiMo-Code 的固定分支](https://github.com/XiaomiMiMo/MiMo-Code/pull/2703)把合资格的 empty/think-only step 放入持久 server retry，并将 attempt、phase 和原因保存为不进入模型上下文的 retry part；开始新 stream 不清记录，只有真实 turn success 才清，取消或失败继续保留。较新的已受理输入可以打断仍无输出的失败 step，使用户不被无限重试堵住；已有工具副作用、compaction 与 max-mode 等分支不能据此任意透明重放。无次数/墙钟上限以更多可用性换来重复发送全 context 的持续费用，keepalive 仍可能撑住单次无内容请求；后台等待超时也不等 writer 已停。短任务或可预测费用要求下保留有界重试，缺少 replay-safe 与当前输入 identity 时停止/升级，而不把持久重试签成必然恢复或物理终止保证。<!-- source-family:SF-2026-MIMO-CODE-2703 -->

### Intermediate Artifact 是工作流状态，不是日志附件

长工作流若只保存最终答案，重试时无法判断哪些推导仍有效、哪个下游依赖已失效。把 intermediate artifact 定义为 typed、
versioned、addressable 且 dependency-aware 的 durable state，并声明 authoritative producer 与 consumers，平台才可以做增量
重算、恢复和 provenance。代价是 schema migration、存储、访问控制与 stale dependency；任务短小或中间态敏感时可只保存
最小 checkpoint/哈希并重新执行。artifact 可持久化不代表其语义正确，仍需相应 verifier 后才能被下游提交。

<!-- source-family:SF-INTERMEDIATE-ARTIFACTS-AS-FIRST-CLASS-CITIZENS-A-DATA-MODEL-FOR-DURABLE- -->

#### 从产物身份落实到生产者与读取协议

上面的数据模型回答“中间结果为何要保存”，接下来还要回答“谁能提交它、下游如何读取”。否则文件虽然可找回，多个消费者仍可能把不同版本当作同一结果。

短 workflow 把中间输出当临时文件最轻量，但中断恢复、增量复算和多消费者需要 typed、versioned、addressable、dependency-aware 的 artifact。数据模型应记录 authoritative producer、consumers 与 lineage，模型只能提出 materialization，平台验证后提交或替换。持久化增加存储、索引、schema migration、权限和 stale dependency；authority 冲突时应停止物化，回退 append-only event/log state 与人工 reconciliation。可寻址只证明能恢复，不证明 artifact 语义正确，仍需对应 verifier。

中间产物较大时，可寻址还要转成明确的读取协议：生产者把完整分析和工具结果保留在 raw artifact，另写较短的 map，指明有哪些对象、路径与用途；消费者先按 map 选择，再读取所需原件，而不让每次交接都重发全部内容。map 是导航和读取 proposal，不是 raw 语义或事实的替代，须与生产者、原件版本和可接受的读取权限绑定。[有限模型研究工作流对照](https://arxiv.org/html/2604.13018v1#S3)以文件总线和 append-only 分工承载这一接口，但整体去掉总线的消融不识别 map／raw 单层因果，较简单工作流还更便宜，也不证明通用自动研究质量。文件维护、上下文读取、实验 GPU、grader 与恢复验证全部计费；路径失效、版本漂移或权限冲突时，保留已核验的直接交接和原始日志／artifact，不从短 map 或追加日志签发完整性、事务性或完成 verdict。<!-- source-family:SF-2026-ARXIV-2604-13018 -->

<!-- semantic-body-binding:SF-INTERMEDIATE-ARTIFACTS-AS-FIRST-CLASS-CITIZENS-A-DATA-MODEL-FOR-DURABLE- -->

### Observation Interface 必须独立于 Action Clock

一次动作配一张截图，在静态网页、低交互频率任务中最简单；持续媒体、动画、语音和短暂 UI 事件出现后，
这个采样节奏会让 Agent 在两次动作之间失去环境变化。平台因此需要把 observation 从 action response 中拆出，
形成版本化接口：按 gate 选择 keyframe，独立保存 audio transcript 与 persistent narration，并把每个 observation
和随后的 action receipt 绑定到同一 run、environment revision 与时间线。接口 owner 管理 capture/retention 与 action-state identity，不能让模型任意读取连续桌面流。Capture policy 只拥有 observation proposal，
Tool/Environment 仍拥有真实状态，Agent 不能把未观察到的变化补写成事实。

更高频、多模态观察能减少盲区，却会增加 token、带宽、隐私保留和时间同步成本；keyframe 过密还可能通过 image-token
dilution 降低模型表现。漏帧、转写不可靠、权限变化或 observation identity 无法对齐时，应回退高保真 capture、重新观察
或人工确认。现有 DynaCU-Bench 浏览器任务实验只证明该接口在所测 computer-use 模型和环境中的条件收益；Gemini 3 Flash 上的 image-token dilution 已构成反例，因此 observation interface 不能被当成所有模型共享的固定 bundle。它不证明桌面 OS、持续会议或带权限副作用的场景可以无人监督运行。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-29472 -->

独立观察时钟还可以由低成本线索与模型反馈共同提出，而不持续按最高频率拍摄：GPS、运动和音频先保持低成本感知，移动、靠近地点或对话把视觉从低速切到高速，reasoner对当前需要的判断再提出下一轮采样建议。[ProAgent的受限分支](https://arxiv.org/html/2512.06721v1#S4)另以输出语义相似度压重复展示；capture、需要预测和最终交付因而是三个事件，低采样或不展示都不是环境无变化的证明。原文两种建议可相互覆盖，却未唯一给出冲突/迟到仲裁，不把5/60秒模式写成已验通用实时调度。用户标注need/tool、有限场景和平均4.5秒只支持该眼镜–edge配置，外部geo/API的数据流也不能随local名字消失；教师/适配、持续传感、通信、persona检索与全部工具调用均费。线索、persona、时效或预算失配时，保固定可信采样、新观测和用户确认，effectful工具仍待授权，不由更少frame或较高tool F1批准原始证据充分、隐私或动作完成。
<!-- source-family:SF-2025-ARXIV-2512-06721 -->

持续语音还把“当前响应结束”拆成不同寿命：spoken response 与 playback 可被打断，foreground call 可结束，已经 delegated 的后台任务却不因此自动取消。任务受理的 acknowledgment 也不等于工具 effect 已完成；平台应分别保存响应、call 和 task 的状态/取消回执，再把异步结果作为新事件交付，不能从用户没再听到语音推断后台执行已经停止。这个生命周期差额只改变交付接口，不自动提供 durable task、exactly-once 或权限继承保证。

[Qwen3.8-Omni 的公开实时接口](https://arxiv.org/html/2609.25611v1)展示上述职责分离；独立监控 session 的 cooldown 和重复 positive suppression 只是节流，不是真值探测。其预上传短输入、VAD关闭与 fresh session 的少量响应测量，TTFC 排除上传/建连/playback、RTF另排除等待，不能拼成持续双向实时 P99；部分语音基准也有退步。多寿命状态与事件回送增加取消、权限和审计成本，状态不明时显式查询/确认后台任务，保留静态单 call、人工确认与已验证工具执行路径，不把流畅语音当完成证据。<!-- source-family:SF-2026-ARXIV-2609-25611 -->

<!-- semantic-body-binding:SF-2026-OPENAI-DOTS:start -->
已受理的后台任务可以在 foreground call 结束后继续，这不等于平台在用户不交互时发现的新线索也已获执行授权。应将 proactive discovery 与 delegated execution 作为不同模式：前者只在已批准的数据 scope 内读取、整理和提出建议，不因连接了 app 就能发消息、改内容或控制 browser/computer；转成可执行任务时再绑定 principal、具体 scope 与 approval policy。后台权限收窄的是发现阶段的 effect 面，而不是取消已有任务。

模式转换增加权限检查、proposal 保留和 Activity 审计成本；专属 Agent identity 也只能说明可归责的主体，不授任意任务。[Dots 公开发布合同](https://openai.com/index/introducing-dots/)支持只读发现与动作 review 的职责分离，不证明 review 无漏判、所有连接器隔离或企业 pilot 已普遍上线。边界含糊时停在建议，交用户确认；明确委派、有限 scope 且经过独立 effect gate 的旧后台执行路径继续成立。
<!-- semantic-body-binding:SF-2026-OPENAI-DOTS:end -->

### Workspace 是长期行动的隔离单元

一次 model call 可以在无状态 sandbox 中结束；长期 Agent run 却会持续持有文件、进程、服务、凭据代理、审批
和恢复点。若这些对象分别由临时容器、tool wrapper 和日志系统管理，run identity 很容易与实际副作用分离。
平台可以把 workspace 定义为 execution plane 的显式生命周期单元：

```text
principal + agent/run + goal
→ signed policy bundle and tool/data allowlist
→ isolated workspace / VM with scoped credential proxy
→ actions, approvals and evidence stream
→ suspend, recover, review, release or destroy
```

Workspace 不是新的授权主体：credential 必须按 step 和 resource 缩小，policy revision、approval decision、文件
快照与外部副作用要回绑 AgentRun；resume 也不能重放已经发生的真实操作。长生命周期隔离提升 recovery、审计
和 least privilege，却新增镜像/secret rotation、policy skew、tenant escape、orphan cleanup 与成本回收问题。
短、只读、无副作用的任务仍适合轻量 sandbox。NVIDIA Secure Agent Workspace 只提供 reference-architecture
证据，不能作为其 alpha implementation 已具备生产多租户成熟度的证明。

部署开关还须区分新执行准入与已受理工作的回执、取消和收尾。关闭高风险Shell可以拒绝fresh初始输入和后续Turn，但原幂等key应先找回既有决定，合资格的approval/cancel/settlement仍沿原授权处理，不能为阻止新工作而遗失旧状态。固定definition的profile、approval、revision与digest不由新默认覆盖；公有和可信内部执行policy若共享入口，重放也必须核对policy-kind，公开allowlist不能自行mint内部身份。<!-- source-family:SF-2026-QWEN-CODE-13674 -->

这增加reader升级、持久policy和跨层negative controls的成本；禁止fresh work不证明旧worker物理静默，更不授权新的background、child或lifecycle能力。[Qwen Code的受限公开Shell切片](https://github.com/QwenLM/qwen-code/pull/13674)保持默认off、强制询问审批与内部profile隔离，其H2/特定CI证据不覆盖Windows、物理恢复或完整生命周期。前提不齐时保持未开放并允许合资格收尾，不把一次界面能力标志当作全链执行验收。

## 长任务恢复依赖 Event Log，而不是 Transcript

后台 coding Agent 会跨多次模型调用、工具执行和进程重启。append-only event log 应记录实际 dispatch、effect、workspace revision 与验证结果，模型 context 只是从日志构造的派生视图。恢复时要重新核对外部状态和 authorization，不能重放已经发生的副作用，也不能假设旧 context 仍代表当前仓库。

Event log 只有在写入顺序与状态投影契约明确时才是 authority。可维护的 dispatch 先把输入 event append 到 journal，
再按确定 fold 计算新 state，最后向订阅者发布 committed projection；若先更新内存状态、随后异步补日志，就会在崩溃、
late join 或双写竞争时产生无法重放的中间态。Snapshot 只能加速从某个已提交 offset 开始的 fold，不能替代原始 journal；
reset、undo 与 fork 也应生成带 parent/branch identity 的事件，而不是静默改写历史。

这条路径以 journal IO、schema evolution、snapshot compaction 和 replay latency 换取可恢复的一致状态；短会话、无副作用且
进程寿命内即可完成的 Agent 仍可使用简单内存状态机。Kimi Code #3662、#3678、#3691 的连续重构把 turn/step ID
生产权收回状态机边界，删除 shadow activity view，并引入 append-before-resolve、fold-first dispatch、周期 snapshot 与
branch-aware session store；公开 PR 同时说明 production disk path 尚未接入，因此这里只吸收状态所有权与提交顺序，
不声称其已提供 durable exactly-once recovery。

<!-- source-family:SF-2026-KIMI-AGENT-STATE-AUTHORITY -->

即使 journal 已是权威，重连时仍须分清「已排队的跟进」与「已进入当前 turn 的消息」。纯内存中的单消费者可以直接接续，但有实时与冷读取两种投影时，不能用相同文本猜测同一输入，也不能把乐观占位当作已经写入。按稳定输入 ID 关联实际追加的消息与宿主 turn；冷投影据此消去占位，撤销则归宿主 turn 而不是另建撤销锚点。[Kimi Code 2.0.1 的受限修复](https://github.com/MoonshotAI/kimi-code/pull/3891/files)区分排队与实际追加事件，同一条跟进沿用排队 ID，多条合并时仍保留多对一的映射。这增加旧记录兼容与冷、热、分叉投影的一致性成本；记录缺 ID、取消先于追加或当前状态不明时，应保留不确定或回读权威记录，不按文本自动合并或重放。界面不重复不等于模型只消费一次，更不证明外部副作用恰好一次。<!-- source-family:SF-2026-KIMI-CODE-2-0-1 -->

恢复资格还必须在可能启动工作的初始化之前取得。单进程、只重建纯数据视图时，在 journal 写入处检查唯一 writer 可以保护持久状态；但恢复 pending task completion 的 Loop 可能先触发通知 turn 或模型调用，随后才被 append guard 拒写。于是“没有写坏日志”仍不等于“没有重复执行”。恢复 owner 应在排空待处理记录、重建 completion 和创建可执行 Loop 之前取得当前 session 的执行 lease，并让 reset/undo 的重建路径经过同一门；只读历史展示不因此获得执行资格。

[Kimi Code 的固定修复](https://github.com/MoonshotAI/kimi-code/commit/9ae2757d0385ca255ce3ca4bfd2babe6d31b0539)让现有 run gate 的 operation lease 包住 initialize/reset 中的异步恢复，并保留落盘 guard 作为第二道防线。这把晚拒写前的重复启动收窄为早拒绝，代价是恢复期间的互斥、占用失败后的重试与 lease 清理；应由原 owner 正常释放占用，或排除 stale session 后显式重试，不能由新的恢复者强解别人的锁。局部 occupied/retry 与 idle-timer 测试不证明跨进程崩溃、任意工具 effect 或全系统 exactly-once；未知外部结果仍按[第78章](./78-tool-calling.md#retryidempotency-与-exactly-once-幻觉)和[第81章](./81-workflow.md#durable-execution-与-replay)对账，而不是由日志互斥替副作用签字。<!-- source-family:SF-2026-KIMI-CODE-2-6-0-RESTORE-GATE -->

单一运行进程长期持有整份会话库，便于旧版本统一管理；多个进程只处理彼此独立的会话时，这也会把无关工作串行化。[Qwen Code 的一次所有权迁移](https://github.com/QwenLM/qwen-code/blob/v0.23.1/docs/design/standalone-daemon-sessions.md#cross-daemon-ownership)把写入互斥收窄到具体 session：更新后的进程可以共享持久根，而同一会话的写入和恢复仍只接受一个持租约者。Live 入口依旧单独核对当前发布者身份；持有会话租约不等于获得发布资格。旧全局 owner 只在新运行时首次创建时检查，已运行的新实例不会因此发现后来启动的旧实例；无法协调旧实例退出、完成切换时，应保留单一 owner，身份冲突时显式等待或重试。维护者的双 Linux daemon 对照仅验证了异会话请求可以重叠、同会话冲突被拒及正常交接保留日志前缀和父链；不证明原生 Live、竞争恢复、跨主机分布式锁或外部副作用恰好一次。细粒度租约增加交接、冲突处理与升级协调成本，低并发时原单 owner 仍合理。<!-- source-family:SF-2026-QWEN-CODE-SEP08-RELEASE -->

恢复入口还必须核对记录是谁写的，而不只检查能否解析。一个合法形状的transcript record若可被较低信任主体改写，resume便可能把它重建为user消息；格式校验只拒绝坏shape，不证明消息来源。[受限CLI边界实验](https://arxiv.org/html/2610.33753v1)中，合法格式伪记录被载入而错误格式被忽略；这不表示默认sandbox可任意写transcript，试验的写入能力与bypass条件必须一起保留。相同地，文件工具的path拒绝不能约束另一个被允许的shell入口，控制必须覆盖实际effect路径而不是工具名称。默认权限/审批在相应探测中确实阻止了访问，不能由特权shell结果反称全部默认防线失效。恢复应对journal写者、角色映射、workspace权限及全部替代执行路径作联合admission；检查与审计增加费用，来源或授权未闭时保只读对账、受信恢复点与人工确认，不把parse成功或日志可重放当真实用户授权。<!-- source-family:SF-2026-ARXIV-2610-33753 -->

恢复后的科学状态与 normalized execution trace 是两种验收对象。系统可能正确恢复最终 state，却重复一次 pre-commit planner call；因此 policy hash、prefix budget、effect receipt 与 authoritative state 都要进入 run contract，local atomic commit 不能被宣称为外部 exactly-once。需要强副作用语义时，仍要依赖幂等 key、事务或补偿协议。

<!-- source-family:SF-2026-ARXIV-2609-12216 -->

Multi-Agent 还需把 principal、run、thread/container、episode、external revision、read exposure、write receipt、termination、feedback 与 outcome 分开记录。共享 board 上出现相同词汇或时间聚集，只证明共同 substrate 或启动波次，缺少 read log 时不能推断信息传播，缺少 outcome 时不能推断协作效用。更细 event schema 增加存储与 join 成本，却防止把可见性、消费和因果混成一件事。

<!-- source-family:SF-2026-ARXIV-2609-12748 -->

权威执行日志与当前待处理交互也不必采用同一交付方式。审批或提问可以用不进入journal的即时帧通知所有会话订阅者，重连后在订阅确认之后从引擎补发当前pending集合，而不是把旧请求重放成仍待回答。[一个公开迁移案例](https://github.com/MoonshotAI/kimi-code/pull/4428)采用这条分支，并将具有明确引擎取消原因的响应与“已回答”分开折叠；任意带cancelled字段的对象不能据此当取消事实。它减少对历史通知重放的依赖，却增加pending快照、重复通知和客户端版本配对责任；测试中的ack顺序不证明无竞态或恰好一次。旧答复路由删除后，旧页面仍可能显示请求但回答返回404，因此看到审批卡片不等于控制面可操作；身份、当前pending资格或配套接口不确定时应重新对账或停在等待，不由界面展示替执行授权。<!-- source-family:SF-2026-KIMI-CODE-OCT27 -->

[内容重试也必须使用正确的实体生命周期](https://github.com/XiaomiMiMo/MiMo-Code/pull/2695)。删除消息后为重试再用同一ID重建，在读接口和实时事件没有跨连接全序时，与“已删除实体的迟到更新”形状相同；消费者保留删除tombstone会丢掉重试正文，见update便解除tombstone又会复活真正晚帧。只是清空本轮内容并继续同一实体时，producer应删除其parts而保留消息identity，让后续retry继续写入该实体；真正的删除和新实体创建仍使用各自生命周期。这增加part级事件和状态维护，不改变重试预算；这里仅适用于retry-safe且无tool副作用的空/非法输出重试分支，不表示有外部副作用的步骤可重放。无法证明仍是同一实体时，应显式创建新identity或只读重新对账，不能靠重启界面把歧义当成已解决。<!-- source-family:SF-2026-MIMO-CODE-2695 -->

当模型与 harness 通过轨迹共同训练时，两者也构成配对 artifact：model version、tool schema、prompt/compiler 与 verifier 都应一起登记。联合训练可能提高长程执行，却会扩大版本耦合和回滚面；平台必须允许回退到已验证的 model–harness 组合，而不是只替换权重。官方博客只支持其公开的后台执行、event log 与联合训练设计，不证明 exactly-once、副作用隔离、权限延续或跨仓库普适性。
<!-- source-family: https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2; daily: 2026-08-05; semantic-body-binding: event-sourced-long-running-agent-harness -->

### Agent Recovery State 超出 Transcript

只保存消息历史适用于无外部副作用的短会话；工具开始修改文件、启动进程或持有运行时 artifact 后，恢复点必须在 turn boundary 联合提交 conversation、filesystem、process、tool receipt 与 runtime identity。语义稀疏检测可以减少 checkpoint traffic，但会引入 eBPF/分类 false negative、co-location contention 与跨对象 restore consistency。因而平台应把“检测到变化”视为 checkpoint proposal，由可验证的提交清单拥有恢复 authority；检测证据不足时回退到更保守的全量或固定边界 checkpoint。

<!-- source-family:SF-2026-ARXIV-2604-28138 -->

若需要在Turn内部、真实编辑审批前保存更细恢复点，producer还必须等当前assistant与pending tool事件先被consumer折入canonical history，不能从尚未drain的显示队列或格式化文本补造状态。[一个受限的checkpoint producer](https://github.com/QwenLM/qwen-code/blob/8d14dd966cff397c600da66302c54ac87f286904/docs/design/2026-10-21-opentui-session-recovery.md)在首个文件await前固定UI/API history、prompt与原logical call/arguments，先写临时文件，重核Session、Turn、abort与同一approval entrance后才发布完整快照；缺canonical源或owner过期就不发布。这样将快照内容完整与发布资格分开，代价是更多元数据、临时存储与所有权同步；已运行的文件effect不会被stale-publication guard撤销。恢复仍交给既有外部对账、当前权限和真实重执行回执，不能把旧逻辑call或相同显示标签当成新的物理执行证据；缺少完整capture或可恢复绑定时保原历史并显式失败/人工处理。局部源码与受控恢复案例不提供全部安装产物、平台或文件系统事务保证。
<!-- source-family:SF-2026-QWEN-CODE-CHECKPOINT-20261026 -->

### Resume 是新的状态转换，不是简单读回 Checkpoint

仅恢复进程内存或 workflow cursor，在外部世界没有改变时是合理的 crash-recovery baseline。Agent 会等待审批、调用外部工具、产生不可回滚副作用，且重放时的 model/tool 还可能已换版；此时“字节级恢复成功”不等于“恢复到一个曾经真实存在的世界历史”。

平台因而应把 resume 实现为带前置条件的 transition：

```text
load internal checkpoint
→ reconcile external dependency versions
→ verify recorded side effects and idempotency keys
→ detect stale assumptions / nondeterministic replay boundary
→ resume, compensate, restart or escalate
```

Checkpoint owner 只能证明内部状态已恢复；Tool/Environment 拥有外部副作用，Policy plane 拥有继续授权，Workflow owner 必须根据对账结果提交 resume。这会增加 event receipt、dependency snapshot、compensation 和人工升级成本；短、无副作用、可完全重算的 run 仍可直接从头执行，不必引入重型恢复协议。现有实验证明多个 Agent framework 存在这类 execution-continuity 缺口，却不证明一种恢复算法已对任意工具链完备。

<!-- source-family:SF-2026-ARXIV-2608-29381 -->

恢复compute前还要区分“看不到writer”与“已确认旧incarnation终止”。Node离线、daemon断开、paused VM或unknown observation不能授权replacement；拥有该compute的节点重新在线后，只有证明exact incarnation不存在或已终止、exact cleanup成功且保留的Session可继续，才进入release。Device撤权、allocation/placement释放与retainability应在Session lock中复核compute revision；并发archive、delete或新的compute transition优先，不能让旧观察覆盖新状态。<!-- source-family:SF-2026-OPENAGENTCORE-667 -->

这种qualified recovery减少永久owned的废弃compute，却增加provider语义、lease、锁顺序和native-history验证成本。[OpenAgentCore的受限实现](https://github.com/MiniMax-AI/OpenAgentCore/pull/667)保留filesystem、native ID和pending input，并不重放旧输入；缺history须显式失败，不能悄悄创建新native root。其VM-loss验收不证明host-crash持久性或任意crash-tail完整，ID相同也检不出可解析的截断尾。不能取得上述资格时继续保留ownership、隔离或人工恢复，不能用超时或新容器可启动替代旧writer已被安全释放。

已确认 compute 可清理，也不代表 retained checkpoint 仍可恢复；反过来，checkpoint 损坏不能把已发出的 restore 当作没发生。[OpenAgentCore 的固定修复](https://github.com/MiniMax-AI/OpenAgentCore/pull/819)只在 adapter 证明原 attempt 尚未 native dispatch、并已持久关闭和 fence 该 operation 时返回 `checkpoint_unusable`，使同一 compute revision 走正常到期清理，合资格 Session 再 cold-replace；dispatch 之后的 unknown 继续保留原 target 与 ownership，不因超时自动新建。这把可重试的 pre-dispatch failure、不可用 snapshot 和 outcome 未知分开，代价是更多 provider outcome、持久 admission 和清理对账；native-history 或 exact cleanup 证据不足时仍应阻塞或人工恢复，不能由新实例可启动证明旧副作用已结算。<!-- source-family:SF-2026-OPENAGENTCORE-819 -->

这种恢复也不一定创建新的 native compute。原地 pause/resume 可以复用同一个 sandbox ID，却必须推进控制面的 logical generation；否则旧连接可能对恢复后的实例续租或发命令。因此 provider 要把当前代的 receipt、续租和操作归属与 native ID 分开校验，snapshot 还须声明 endpoint、installation 与 template 的兼容域，而不能仅凭“快照可读”跨部署恢复。[OpenAgentCore 的 E2B adapter](https://github.com/MiniMax-AI/OpenAgentCore/blob/07bbac7ea4530fd08fe5d86e4ea80961fb0758aa/services/core/internal/sandbox/e2b/checkpoint.go)给出这个受限分支，Core 仅在 Runtime 连接存在时续当前 compute 的租约。它保留原实例，代价是更多代际状态、provider 专用 receipt 与兼容检查；源码审阅不证明真实暂停效果、迟到操作安全或恢复成本。无法确认当前代或原生操作结果时仍保留 ownership 并对账，不把换代或超时当作旧 writer 已消失；不支持原地暂停的 provider 继续使用已验的重建或人工恢复路径。<!-- source-family:SF-2026-OPENAGENTCORE-846 -->

短等之后可能仍要原实例，长期空闲却要回收 compute。此时不是延长 pause 的同一种保证：[OpenAgentCore 的分层空闲策略](https://github.com/MiniMax-AI/OpenAgentCore/pull/1090)先能原地暂停，到了较长空闲阈值才复制并核验声明范围的工作区；有持久存档且重新核对当前归属、revision 和释放资格后，才从控制面发起删除。唤醒或会话状态改变须重新判断，不能让旧计时器批准释放；存档失败则保原实例。冷起只恢复约定的文件和可用会话历史，不恢复原进程、内存或工作区外任意文件。代价从租用原 compute 转到存档、重建和核验；需要进程连续性时保留原地暂停。受控 provider fixture 只验证这条控制流程，不证明 provider 支持条件删除或任意多控制器下的原子回收。<!-- source-family:SF-2026-MINIMAX-OAC-1090 -->

空闲 Session 的挂起也需要分别核验两件事：旧 writer 能否再写，以及本次请求能否继续。一条[受限的 Hosted Harness 分支](https://github.com/QwenLM/qwen-code/blob/d9ac287c9fd5fe46382aa28d6222f0c7d058f51f/docs/design/2026-11-18-managed-suspension-bounded-recovery.md)先阻断新工作；未确认 teardown 完成便不能凭 resident 消失放行。若停止了 activation 与 writer 续约、在途 Store 调用有可信时限且期间无冲突准入，才可等旧租约与在途操作过界，再由下一次 acquire 增加 generation，由 Store 拒绝旧代的 seal。清挂起门只是后续请求可以尝试冷开，不把已经失败的 Turn 改成成功；Store 仍不可达时继续失败。另一个容易误判的场景是，冷开已被拒绝也可能留下 sealed head 和 released activation；因此该持久 ready 分支还要求 activation 与 wake 证据和当前 journal revision 对齐、没有待输入或未结持久工作，且没有 active Turn。租期、调用时限、检查和冷开都有成本；时间上界、fence 或持久证据不能确认时，保留阻断与对账/人工恢复，不以超时或空缓存替代验收。

<!-- source-family:SF-2026-QWEN-HOSTED-SUSPENSION-NIGHTLY -->

若仍健康的旧执行者能证明它已经封存当前写入并主动交还归属，则不必把到期作为唯一的交接信号。[Qwen Code v0.28.7 的托管接管](https://github.com/QwenLM/qwen-code/blob/v0.28.7/packages/managed-agent-server/persistence/src/main/java/com/alibaba/qwen/code/managedagent/persistence/JdbcHarnessPlacementStore.java#L181-L223)用同代的持久释放回执，在推进 placement epoch 的同一事务结束匹配的旧 writer 租约。新位置要实际取得 writer 才能获得写入资格：若中间节点被选中后退出而未取得 writer，后继就不必再受前任租约约束；若已有新的有效 writer，后继仍不能接管。收益是省掉有证据时的空等，代价是回执、封存状态与事务边界要一起维护。回执缺失或不匹配时，仍回到上面的到期及恢复资格检查。这不是对远端副作用或生产延迟的承诺，也不能把任意旧写入者视为已经交还。<!-- source-family:SF-2026-QWEN-CODE-0287 -->

如果平台还维护一条独立的执行者请求队列，结束 writer 租约也未必同时结束这条队列的授权。交还后、后继尚未接管时，旧代既不应领到待发送的请求，也不应为已发送但未结算的请求提交新回执。[Hosted Harness 的受限修正](https://github.com/QwenLM/qwen-code/commit/299d2fa71dafd9ebdb4fc4849a95815cb3c42b18)把这两类旧请求置为过期，与发布「已释放」在同一事务提交。这样不必等待一个可能永远不到的后继来撤销旧代，但会扩大交还事务的写集；已完成的回执不回收，已发出的外部操作仍要独立对账。只用 journal 的部署不必为此新建队列；无法将请求状态与归属一起提交时，须先证明旧代不再有领取或结算资格，再向新执行者开放。<!-- source-family:SF-2026-QWEN-HOLDER-REQUEST-FENCE -->

#### 可展示的历史与不可重建的续做状态

恢复不仅包括业务对象，还可能依赖模型接口的私有连续状态。可读摘要与可继续执行的状态不是同一份材料。

Provider 还可能把内部推理拆成可读 summary 与只能原样回放的加密 continuation state。Host 可以展示、压缩或
丢弃 summary，却不能据此重建 opaque state；多轮请求必须按 provider contract 保留 segment index、顺序、版本和
ciphertext，并在中断时只提交已经取得完整 continuation token 的前缀。这个状态属于对话 runtime 的可恢复协议，
不是可解释性证据，也不能授权 action。原样回放降低了跨轮失败，却增加 vendor coupling、存储敏感性和过期风险；
provider 不要求连续状态或会话可安全重启时，普通文本 history 仍是更可移植的 fallback。

<!-- source-family:SF-2026-KIMI-CODE-3492 -->

即使原样带回 opaque state，请求成功也不等于该状态进入了模型。会话迁移还要把状态与生产它的模型、对话前缀和 provider 定义的账户及其允许的关联关系绑定；这些身份不同于应用自己的会话 ID。[Claude Sonnet 5.5 的发布合同](https://platform.claude.com/docs/en/release-notes/overview#september-28-2026)中，其他未关联账户交回原块时，请求可成功但 provider 会丢弃该块；这与无效工具选择被直接拒绝不同。平台应保留原历史与接受／消费的差别：能取得提供方的消费诊断便逐次对账，不能观测时把继续标为未验证或降级，不能让摘要替代原状态、把 HTTP 成功当连续性证明。账户路由核验、重新推理与保留原记录都付费；确需原连续状态时保留受支持的原路径，否则从可见历史明确重开，不自动重放外部 effect。<!-- source-family:SF-2026-ANTHROPIC-SONNET55-SEP28 -->

## Scheduling 不只是 GPU

资源控制从“给一个模型多少GPU”扩展成“哪些run的哪一步现在可推进”。正在等审批的run仍占状态和存储，却不应仅因任务未结束而持有解码槽；恢复还可能需要冷启动和重新读取上下文，释放与再取得资源因此必须一起计费。

即使执行资格相同，哪一份模型值得花这笔预算也可能随任务改变。[ACRouter](https://arxiv.org/html/2606.22902v1#S3)把一次路由变成下一次可用的经验：按当前代码任务和历史选择模型，检查执行结果，再把反馈写回。没选的模型不会因此自动有一笔真实成绩。作者为 CodeRouterBench 预采任务与模型的结果，在给定流序下比较域内、域外表现以及相对逐题最优的累计损失，路由自身的 token 也计费。若换了工具链或检查器，旧记录不再可比，先与固定模型同预算重测，不能沿用原排序。<!-- body-source:SF-2026-ARXIV-2606-22902 -->

Agent Platform 同时面对多个时间尺度：

| 调度层 | 对象 |
| --- | --- |
| Inference runtime | token、batch、KV |
| GPU/cluster | Pod、gang、device |
| Agent runtime | ready steps、tools、approvals、deadlines |
| Workflow/platform | runs、tenants、budgets、priorities |

Agent waiting 不应占用模型/GPU。Runtime 可在 event 到来时重新组装 Context。Tool/API concurrency、rate limits 和 external quotas 也成为 capacity。

调用次数与单次授权还不能约束多个 Agent 累积产生的外部副作用。需要这类控制时，可由 Agent 之外的可信定价与身份层给动作赋予风险计量单位，提交前在 Agent、Workflow 与 Tenant 账本同时预留，只有确认取消或实际补偿后才按对应规则释放；这样约束的是累计宣告暴露，而非模型自报的风险。账面额度上界不是真实损失上界：定价失准、身份拆分和相关动作仍可能低估后果，跨层协调也会增加阻塞与饥饿。短程、低副作用任务仍可保留简单调用预算；高风险动作的独立授权与人工接管不能被“还有余额”替代。

当并发 Agent 共享 execution lanes、provider rate limits 与有限 Context 时，FIFO 只在任务成本相近且没有僵尸执行时足够。AgentRM 把这些跨 run 资源提升为平台状态：MLFQ lane scheduler 根据运行行为调整优先级，zombie reaper 回收失去进展的 execution，rate-limit-aware admission 避免 provider quota cascade，DRF-inspired policy 近似分配共享资源；Context Lifecycle Manager 另行管理分层存储、compaction 与 hibernation，resource monitor 为这些控制器提供反馈。它把调度与 Context 生命周期从 Workflow 中剥离，却新增错误分类、饥饿、reaper 误杀和压缩损失；单 Agent、短任务或固定资源时，简单队列仍更可验证。`arXiv:2603.13110v1` 的 §IV 只支持上述 middleware 组件，§VI 结果绑定由观察模式构造的 simulated agent workloads，§VII-C 之外不证明生产语义公平、durable workflow commit、versioned lease 或 lease recovery。<!-- source-family:SF-2026-ARXIV-2603-13110 -->

推理会话与工具执行地点也可以分开：parent 保留模型调用、历史与编排，同一请求的执行工具固定交给一个 child 环境，而不是复制整份会话或把每台主机的工具都注册成全局名字。[一个受限运行时](https://arxiv.org/html/2611.21129v1#S4.SS1)把当前请求的 site 选择、供客户端恢复的 session 选择及记录实际地点的 turn receipt 分成三份状态；保存过选择不意味着后续请求自动继承，应明确省略与未知地点分别如何处理。相同 session ID、路径字符串或工具 schema 也不保证相同文件/实现，child 兼容性和实际 effect 仍须核验，远端调用报错不妨碍 parent 继续生成文字也不代表工作已成。转发认证、request context、child 驻留/日志与独立执行回归均计费；site、权限、实现或取消边界不清时，保显式固定本地/单 child 路径、重新确认目标与人工处置，不由连接在线或历史 metadata 批准跨环境动作、任意恢复和生产扩展性。<!-- source-family:SF-2026-ARXIV-2611-21129 -->

### 依赖逐步显现时怎样放置执行

固定DAG可以预先安排依赖；模型边执行边选工具时，调度器只能逐步知道后继。新增的控制对象是依赖与驻留状态，不是让模型直接指挥GPU。

这条分责还留下一个执行问题：模型只有运行后才选择工具和后续分支，完整依赖图未必能在请求开始时冻结。短小、无状态的 workflow 用直接调用或固定 placement 最容易实现；任务变长、消费者陆续出现后，可以让调用先返回 future，由创建、登记消费者与取值等待这三个事件逐步发现依赖。future 的已完成输出保持不可变，消费者与待执行位置等 metadata 则允许更新；session 关联的用户状态与 KV 驻留另由运行时管理。这样改变的是依赖可见性和 placement 控制，不是让 future 成为外部副作用的提交凭证。

全局控制器若同步参与每次调用，会把局部短任务也拖入全局协调；只在创建时排一次，又不能响应后来显现的依赖和排队压力。一条替代分支由全局周期性计算并安装 policy，再由局部控制器按事件即时执行。迁移时，先确认依赖值是否在途，更新消费者与 executor metadata，待所需依赖和 session state 转移后再激活目标 future；不能只改一个地址就假定状态已到达。这购买动态 routing、优先级和缓存放置能力，也增加 metadata/store 一致性、policy 传播迟滞与迁移成本。Nalar 的受限原型支持这一分工，但不证明外部 effect exactly-once 或故障原子迁移；其不同 policy 的平均完成时间改善也可能伴随 P95 退步，CPU profile emulation 不等真实大规模 GPU 验收。依赖稳定、局部排队已足够，或迁移状态无法安全恢复时，固定 placement 与更简单的执行路径仍应保留。<!-- source-family:SF-2026-ARXIV-2601-05109 -->

例如把等待工具结果的后续计算从甲迁到乙。若工具已经按旧地址向甲发送结果，只把消费者登记改成乙，乙就可能一直等；若甲乙又同时认领后续计算，则可能执行两遍。运行时要先查这份结果是否已发出、落在哪个版本，再选择让乙读取已落地的值或接收在途值的转交。对同一份依赖，结果就绪、执行位置已变、旧执行者已退出是三个不同事件；分不清时，保留原位置比重复执行更稳妥。

持续消费传感序列时，调度计划还要区分event-time与运行墙钟：慢速回放不应让旧输出重新取得fresh资格。可把模块输入输出、cache有效条件与执行费用写入profile，让模型只提出reuse、refresh或skip，逐帧执行器再核当前输入与预算；异步刷新完成后仅更新合资格的未来帧，不反写已经作出的控制决定。模型计划与确定性准入分开，且刷新缓存不增加真实观察帧率。

[受限DrivingAgent原型](https://arxiv.org/html/2606.12236v1)支持这种多速率接口，LLM调用还受staleness、pending与后台上限限制；其理论compute FPS不包含模块通信等全链费用，也不是实车deadline或安全证明。Profile制备/训练、LLM、cache驻留、刷新与真实反馈回归都付费，dense reward也未令所有稳定性读数单调改善。时间身份、输入有效性或净预算不合时，保留固定频率/已有计划与已验controller，拒绝无效reuse或跳过可选模块，不由平均吞吐批准动作提交。
<!-- source-family:SF-2026-ARXIV-2606-12236 -->

### 工具、实例和缓存有不同的资源边界

Agent parent 的整体预算不能充分表达一次 tool subprocess 的短时资源需求：把 memory.max 定在 peak 会浪费平静时段，定在平均值又可能在 burst 中 OOM；容器级 memory.high 也会同时给 framework 与 tool 施压。一个细粒度分支将每次 tool call 放入 agent parent 下的 child cgroup，保留整体 budget，在 child 边界按优先级 throttle，必要时冻结子树而非立即杀掉整个 Agent。内核 sched_ext 与 memcg hooks 可以缩短控制反应路径，用户态仍负责生命周期和 policy 配置；资源冻结只保留当时进程，不保证外部 effect 已完成、工具语义可重放或任务一定可恢复。<!-- source-family:SF-2026-ARXIV-2602-09345 -->

[AgentCgroup 的必要对照](https://arxiv.org/html/2602.09345v1)支持这一资源域分支，却仅在 patched kernel 上将三条 trace 加速50倍重放；HIGH allocation P95 改善不是 live Agent 端到端 latency 或生产多租户保证。memcg_bpf_ops 尚在 upstream review，优先级保护会给 LOW 工具增加等待，初始化、大镜像与 retry 积累仍未解决。新控制点需要 kernel/runtime 资格、child 生命周期和 tool deadline 对齐；hooks 不可用、冻结会破坏工具时限或身份无法归属时，保留已验证的容器限额、较保守资源预留和显式失败/恢复路径，不以平均 burst 特征替代 admission。<!-- source-family:SF-2026-ARXIV-2602-09345 -->

冻结进程能保住现场，却不会归还已分配内存；长工具与LLM等待交替时，平台因而还要把logical agent lifetime、sandbox residency和执行资格分开。一条[受限的驻留虚拟化分支](https://arxiv.org/html/2611.00051v1)在action边界预测新阶段需求，并只对满足重启合同的idle sandbox回收内存：每个action须以新进程执行，跨action状态已在controller与指定持久目录中，所需daemon、socket或heap不能只留在原实例；先阻断派发、持久化artifacts并提交恢复记录，再允许销毁。准备失败保留resident-only，销毁后重建失败则阻塞并从已提交记录恢复，不能半恢复继续。active阶段另以当前headroom和预测正增长调度CPU机会，sched_ext只pace未来分配，不回收已有footprint，也不是硬容量证明；采样/执行迟滞与估计错误仍需应急余量。两条环各付预测、导出、存储和重建成本，LLM等待缩短时回收窗口可能不再划算；受测有限burst的零OOM不保证持续负载、任意有状态工具或外部effect恢复。边界不可证明、恢复或余量不足时，保留warm/resident实例、较保守admission与原限额/显式失败路径，而不让压力策略绕过恢复资格。<!-- source-family:SF-2026-ARXIV-2611-00051 -->

插件执行预算还应区别 guest 计算与宿主等待：把一次长工具或审批等待全算作插件运行，容易在插件空闲时错误终止；无条件暂停预算又允许 guest jobs 隐藏计算。[Qwen Code 的固定修复](https://github.com/QwenLM/qwen-code/pull/14986)由 host 与 worker 共同核对 root、phase、当前 native operation 和 guest-idle 证据，只有这类等待才暂停累计扣时，新的 attempt 不刷新余额；取消 watchdog 仍独立。双边计时与过期消息处理增加协议成本，unknown 状态应保守计费；watchdog 结束也不证明 native process 已清理，原生 timeout、真实结果配对和副作用收尾仍须单独验收。局部假 provider/真实子进程测试不构成线上、跨平台或严格终止时限保证。<!-- source-family:SF-2026-QWEN-CODE-MOD-BUDGET -->

控制每次 tool 的资源之后，还要独立选择**实例粒度与生命周期**。共享大实例容纳多个 Agent，能减少创建与管理工作，在资源需求相近时仍合理；另一条分支让较小实例承载单个 task/Agent，再分别选择每任务创建回收的 ephemeral 模式，或从 persistent pool 领取并复用实例。小粒度不自动等于 ephemeral，复用也不等于恢复完整任务状态：任务完成事件、实例生命周期及后续 metadata/artifact 收集是不同观察对象，不能由“释放了实例”推出外部 effect 或证据已经提交。<!-- source-family:SF-2026-ARXIV-2601-07526 -->

[MegaFlow 的受限实现](https://arxiv.org/html/2601.07526v1#S2)把生命周期选择与实例粒度分开，并在任务入口同时考虑 API rate、并发 semaphore 与管理员配额。较小的单 Agent 实例和共享大实例具有不同 CPU、内存与网络配置，persistent 复用又减少冷启动；Alibaba 下的成本/完成时间结果因而只是这些配置的取舍，不证明同资源算法加速、GPU 利用率或其他云收益。管理、启动、配额协调与证据收集仍付费，低稳态 CPU 使用也不等于更高计算利用率；动态模式切换仍是未来工作，更没有原子恢复、强一致或完美隔离保证。冷启动/控制面配额占优时保留池复用，短小稳定任务可继续共享实例；失败后的任务恢复仍交由独立的 run state 与 effect 验收，不能只复用物理环境。

还应区分必须完成的任务分支与可以错过本轮机会的辅助服务：后者不应仅因已经选出结果，就让主回答等待或自动取得展示权。[一种状态化对话旁路](https://openai.com/index/building-chatgpt-ad-stack/)由独立服务和模型持续读取更新后的intent，LLM只提名候选，auction工具决定选择与价格，auction后仍可能被适宜性检查拦下，前端也可因到达太晚而不展示。于是提名、选择和可见结果是不同事件，“没有辅助结果”可以是合法终态，而不是主任务失败；这不同于必须等待全部依赖的workflow。独立服务不自动证明故障、资源或信息流完全隔离，仍要支付上下文更新、重复检索、工具调用、资格检查与丢弃过期结果的成本。只有可选、允许降级且主路径不依赖其结果时才适用；必要证据或有外部副作用的步骤不能照搬晚到放弃，应保留原依赖/权限与commit验收。<!-- source-family:SF-2026-OPENAI-ADS-STACK-20261021 -->

[准备产物缓存](https://github.com/MiniMax-AI/OpenAgentCore/pull/808)提供了物理实例复用之外的另一层选择。为每个Session重跑文件装载、依赖安装和setup，隔离边界清楚，setup含一次性凭据或外部副作用时也仍合理；同一配置反复创建环境后，可以缓存“准备完成的产物”，而不是复用上一个Session的运行身份。key须覆盖实际tenant、初始文件和setup请求及内容版本，由provider再限定image/workspace形态；命中后仍按匹配的capability selection重绑新Session，不复制daemon历史或completion marker，准备阶段写入的凭据仍须独立检查时效与scope。这一受限实现的准备固定走host network，并拒绝其他effective network；网络约束会变化时须另行绑定或禁用复用，未声明恢复/保存能力的provider仍走完整准备。缓存减少重复准备，却新增archive、有效期、磁盘总量和失效维护；TTL不能替代容量上界，必须每次执行的setup仍应全量运行，恢复错误不能把半成品当可用环境。<!-- source-family:SF-2026-OPENAGENTCORE-808-811 -->

准备产物也可以只覆盖依赖的一部分，而不为每份未知代码保完整专用快照。按历史请求的import closure收集依赖、加载时间和驻留，选择少量共享snapshots；新请求在“恢复较大快照少做import”与“恢复较小快照补加载”之间选总初始化成本最低的一份。集合选择还要受总存储预算约束，重叠依赖不能反复记收益；候选closure菜单与greedy只给有限计划，不保证全空间最优或未知依赖已齐。

[Readie的受限Python原型](https://arxiv.org/pdf/2611.22171v1)依赖一致rootfs、import分析与可重放初始化；monkeypatch等importsideeffect不能因包已预载就跨请求传播，应排出快照并按需执行。相同存储预算下的对照还含local/remote快照命中差，Agent结果为同录制code重放，不认证实时决策质量或所有package隔离。Profile、建snap/存储、restore/miss fetch与剩余imports均付费；分布、依赖或语义不合时保专用setup、较小可信快照或冷启动，不由较低初始化时间批准任务完成与任意暖状态共享。<!-- source-family:SF-2026-ARXIV-2611-22171 -->

预留容量也不能直接当作已运行资源。[free-slot修正](https://github.com/MiniMax-AI/OpenAgentCore/pull/811)揭示另一条反例：平台若把placement reservation计入Active，节点刚接纳Session便可能显示“满载”；此时为未来请求提前腾空slot的后台暂停，会抢在这个已接纳Session的sandbox创建之前。该分支因此还要检查节点没有等待创建的reservation，并让已有接纳先推进；原有空闲判定与quiesce/capture/source-stop证明继续成立。更细的容量状态减少这一不必要阻塞，却不证明公平调度或跨故障原子恢复；无法确认预留与物理占用关系时，应保留保守准入和已验证回收路径。<!-- source-family:SF-2026-OPENAGENTCORE-808-811 -->

### 从局部限额到工作流可见的资源需求

Agent workload 还改变了“资源需求何时可见”。普通 serving request 通常主要经过模型 runtime；
Agent request 会展开为 LLM inference、host orchestration、tool execution 和等待事件，反复跨越
CPU–GPU 边界。不同 execution structure（串行/并行）、orchestration owner（host/model）与 model
composition 会产生不同的 burst、critical path 和 residency pattern。若平台只看到平均 CPU/GPU
utilization，就会把短时空闲误当作可安全回收容量，或把不同软件角色塞进同一 core pool 而破坏
locality。

平台级调度因而可以在 run admission 时记录 workflow shape 与 role，在运行中把 ready-step、
model residency、tool burst 和 tail-SLO signal 暴露给资源控制器。可能的策略包括：仅在留有 burst
headroom 时借出 CPU、在收益高于 state prefetch/swap 成本时合并 GPU residency，以及按 role 做
core pool/affinity。它们是 workload-dependent branches，不是“Agent server 总应 oversubscribe”的
新默认：并行 workflow 可能已经填满设备，harvesting 反而降低吞吐或放大 tail latency。

Agora 的作者实验在一个 24 小时 Azure fleet trace 与受控的 96-core AMD EPYC 7V12、8×A100
server 上展示了这些机制；公开证据未披露 fleet size、request count 和 raw trace，并且 CORAL
parallel workflow 正好提供了“没有足够 stranded capacity”的反例。因此本章只吸收
workflow-visible resource contract 及其失败边界，不保留吞吐 headline。第 63 章仍拥有 Pod/gang/
device placement；本节拥有 Agent run 内 CPU、GPU、tool 与等待阶段怎样形成可调度需求。

资源调度之上还有一层 configuration scheduling：同一 query 可以选择单 Agent、并行/串行协作、不同 tools、
Prompt 和 reasoning budget。固定 workflow 最容易测试，却会让简单请求承担复杂拓扑成本，也让困难请求缺少必要
验证。平台可维护一个版本化 option catalog，并让 policy 在 admission 时选择配置：

```text
query features + tenant / risk / budget contract
→ hard-mask unauthorized or unavailable options
→ select workflow / model / tool / budget configuration
→ execute under a pinned definition
→ attribute outcome, cost and failures to the selected option
→ recalibrate or fall back on drift
```

这个 policy 只选择已批准 options，不能生成新权限或绕过 approval。它会引入 selection bias、cold-start、option
catalog drift、错误 cost model 与 exploration risk；生产 query 缺少即时 ground truth 时，offline reward 也容易失真。
因此固定 workflow 在高风险、低流量或 option 差异不清楚时仍是默认分支。Adaptive configuration 只有在 hard mask、
safe fallback、shadow/canary、per-option evidence 和 tail/fairness guardrails 都存在时才是平台机制，而不是“让模型自己
挑最强架构”。

<!-- body-source:SF-2026-ARXIV-2606-30616 -->

### 用预算限制继续投入，而不是定义任务真值

调度决定谁先运行，停止决定是否还值得运行。两者共享费用和deadline，却不能由资源不足推出任务已经正确完成。

Runtime 还需要显式的 **stop controller**。固定 step/token cap 在成本可预测、缺少可靠 outcome sensor 时仍最安全，但它会让已经收敛的 trajectory 继续消耗资源，也可能在尚有高价值下一步时粗暴终止。更细的 controller 在每个可恢复边界估计下一步的 expected task value，并与 marginal energy、token/tool cost、deadline risk 和 failure exposure 比较：

```text
current run state + evidence + remaining budget
→ estimate bounded marginal value and marginal cost
→ continue, verify, escalate or terminate
→ emit terminal reason and evidence receipt
```

模型自报“已经完成”不能成为 stop evidence；hard safety limit、用户 deadline 和不可逆动作审批也不受 utility 覆盖。价值估计失准会过早放弃困难任务，能耗模型漂移则会把节省写成虚假收益，因此 controller 必须有固定 cap/floor、shadow calibration 和按 task slice 的 outcome 复核。证据不足时回退固定预算或人工，而不是让局部成本最小化接管任务正确性。

固定cap之外，还可把“已收集到何种障碍证据”做成显式状态，而不要求模型自行把散落错误联成停止决定。按目标路径关联失败、所有权/模式与已试恢复，规则满足时另发一次证据提醒和可选ticket，保留原tool反馈；目标操作成功可清warning，model仍决定继续、保存未验改动或升级。[受限coding scaffold对照](https://arxiv.org/html/2610.31895v1)的证据点只是诊断参照，不证明全部合法路径已穷尽，短暂故障也不能凭首次error关闭任务。Ticket需同时交付已做进度、未验状态、外援请求与resume条件；报过障碍或提交票据不等恢复完成。改善最终repair依赖一次外部环境恢复与余预算，完整费用/外援更多，预设clean非劣未通过，不能称无损或agent独立解障；unsafe请求减少亦不等真实harm下降。采集/规则、提醒、票据审阅、外部恢复和完整重测均付费；证据或授权不完整时保留有限诊断、原cap与人工，不由提醒赋予绕过权限，真实effect与resume继续服从既有对账。
<!-- source-family:SF-2026-ARXIV-2610-31895 -->

同理，运行前让 Agent 自估这次任务要用多少 token，可以帮助粗分高成本任务或提前预警，却不能充当逐 run 的硬预算或账单真值。长程 coding trajectory 的输入历史、工具输出与后续探索路径尚未发生，Agent 为估算而预先探查本身也要付成本；在受限八模型、OpenHands/SWE-bench Verified 对照中，自估与实际用量只呈弱至中等相关，普遍低估，部分模型估算成本甚至超过任务执行成本。平台应把预估作为可撤销的 admission 信号，把实际用量交给运行时 meter、硬 cap/floor 与 outcome evidence；当估计误差或探查成本超过收益时，回退静态预算和运行中告警，而不是给用户虚假的精确报价。这不是对所有 Agent 或价格制度的普遍测量结论。<!-- source-family:SF-2026-ARXIV-2604-22750 -->

<!-- source-family:SF-AGENTSTOP-ENERGY-AWARE-TERMINATION -->

### Idle Time 只能生成可取消的 Speculation

Agent 空闲时什么都不做最安全；在下一需求可预测且 memory 可控时，可预读记忆或预取证据。Proactive controller 必须把这些结果保存为未提交 speculation，绑定预测需求、权限、freshness 与取消条件，真正请求到来后重新 admission。收益是降低首响应延迟，代价是额外 compute、隐私暴露和 stale work；预测错误或成本过高时应取消并回退 demand-driven path。exact-v1 只支持 ProActEval/MemBench 与论文设定，不证明生产用户意图可预测。<!-- source-family:SF-2026-ARXIV-2605-25971 -->

Idle window中的能力学习还需把投资与实际复用分开：只有qualified、publish并真正被使用的产物才获得复用收益，durable progress、停止ack、memory释放与真实capacity-ready不是同一时刻。保留服务 runtime 状态用驻留换较短return time；冷恢复费用也可能使等待更长窗口优于立即开工。[LearnSched 的受限模型](https://arxiv.org/html/2610.06212v1)只在准确有限transition、价值与safe actions下保证rollout不退，不能给未知arrivals硬SLO。所测960个warm情景全部持平、rollout仍有13例未达DP，实机部件测量不等在线控制器验收。Failed、unpublished、unused投资和GPU/host驻留都计费；收益预测、ready时延或资源安全未过时保留不启动、costed-window基线与前台优先，不以command ack或少token替代可复用能力及资源归还。<!-- source-family:SF-2026-ARXIV-2610-06212 -->

可取消的后台工作不必全部丢弃，但复用资格必须落到子产物，而非旧任务的成功状态。若确定性工具能暴露完整输出命令，可按命令、资源bytes与执行后端配置为每个子产物建key；这可能比源文件或绝对时间更紧，避免未改变的内容因位置移动而全部失效。Checks先给出当前verdict，昂贵产物可低优先并跑；失败后取消未完工作，但已完成且身份可重验的子产物仍能被以后版本使用，旧失败verdict不能随之继承。

[CodeReel的有限2D原型](https://arxiv.org/html/2611.22967v1#S3)用drawing-command frame keys实现该分支，依赖无随机/历史/墙钟的frame合同、已刻画的rasterizer与无hash冲突；unsupported接口全量重做，不能推广生成模型或3D/GPU产物。Render早启动是用额外CPU赌checks通过，reuse才减少重复帧，所测wait改善不等全生命周期省算力；key求值、存储、后台失败工作与当前输出验收均付费。确定性、完整命令身份或净预算不合时，保守失效并从头执行，不由局部无stale测试或高图像相似批准普遍exact reuse。<!-- source-family:SF-2026-ARXIV-2611-22967 -->

### Sandbox 预热只能由 Tool Intent 生成 proposal

按真实 tool call 才创建 sandbox 最易保证权限，却把启动延迟放进 Agent critical path。runtime 可根据生成中的 tool intent 预测 sandbox/image/resource，提前创建可取消的低权限实例；canonical tool call 到达后，policy 再校验 identity、权限和参数并提交绑定，预测错误则回收。

预热以资源浪费、side-channel 和 stale environment 风险换 latency。模型预测不拥有创建高权限环境的 authority，预热实例不得执行 effect；低调用概率、启动很快或隔离成本高时按需创建仍是合理基线。

<!-- source-family:SF-2026-ARXIV-2607-23933 -->

## Policy 与 Agent Identity

资源可用只回答“能运行”，权限还要回答“可代表谁做什么”。以下控制适用于工具、技能和委派；更高的模型分数或更多剩余预算都不能替代授权。

Agent 代表用户或服务行动，需要明确：

- 谁创建和启动它；
- 它以谁的 authority 行动；
- 可访问哪些 data/tools；
- 能否 delegation；
- 哪些 action 需要 approval；
- credentials 如何短期发放与撤销；
- action 如何 non-repudiation/audit。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20704:start -->
长期 delegation 还会使 credential 生命周期超过一次模型请求。Heartbeat-bound hierarchical credential 把 child
credential 的有效性绑定到 parent 周期性 liveness proof，使父任务失联后授权自动衰减；它用持续签名、时钟与
层级恢复复杂度换更短的悬挂权限窗口。heartbeat delay、partition 或 parent compromise 仍会造成误撤销或错误续期，
作者协议与评测不证明所有身份系统安全；高风险 effect 应保留短期 token、中央 revoke 与人工审批 fallback。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20704:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20874:start -->
Policy-as-code 运行时可以在 proposal、tool admission、effect execution 与 state commit 等关键阶段执行 intervention，
避免只在 prompt 或最终答案处做一次过滤。每个 policy decision 必须绑定 agent/run、输入、规则 revision、effect 与
receipt；模型和工具都不能自行跳过。更细粒度 enforcement 增加延迟、策略冲突和 availability 风险，demo 结果也不
证明开放环境安全。policy engine 不可用或规则冲突时，应 fail closed、降级到只读能力或转人工，而不是继续执行。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20874:end -->

同一类代码改动也不能只凭当前diff的模型分数取得自动落地权：可先区分已审定的确定性transform、仍需逐diff检查的AI codemod，以及具有最小land样本、近期incident/revert/人工拒绝历史、denylist和每日上限的特定source，再让静态范围、CI与语义review分别决定资格。[RADAR的受限生产报告](https://arxiv.org/html/2605.30208v1#S2)提供这条source-scoped分流：风险percentile不是出事故概率，模型自报safe也不是独立正确性证据；保留延迟land中的人工拒绝窗口，授予deferred post-land review与进一步免后审应是不同权限，任何失败都能回人工。原报告的暴露分母与时间收益口径未闭合，不能用低PI率或百分比宣传证明比人工更安全或阈值放宽无害。source历史、阈值、模型/CI版本、实际land人口和随访应共同审计，onboarding、推理、CI、等待及持续监控都付费；历史不足、分布漂移或规则冲突时收紧scope、暂停source并恢复人工前审，不由低风险排序或完成测试自行升级执行authority。<!-- source-family:SF-2026-ARXIV-2605-30208 -->

把不同 backend 的规则接入同一 policy layer，还必须保留默认判决、量词作用域和组合优先级。默认允许的 admission backend 与默认拒绝的 authorization backend 不能只换字段名：允许规则在前者可能没有改变判决，而后者通常还要求存在 permit 且没有 forbid。对每个 collection element 的豁免也不能移为整个 capability 的 guard；否则同一文字规则会改变允许集合。先声明受支持 fragment，对无法表达的聚合、嵌套或跨对象关系显式拒绝或交原 backend，再以外部允许和拒绝样本分别校验。

一个[受限 prototype 的跨域测试](https://arxiv.org/html/2609.21299v1)暴露了 scalar grammar 与 default polarity 的缺口；Gatekeeper fragment 修正后42个样本一致，不证明49条原策略都可编码，Cedar的81请求总体78一致又掩盖了10个允许请求中的3个被错拒。保守拒绝只限制误放，并不拥有可用性；标签仍依赖 reference implementation，context/ranking与多步 execution 尚未实测。迁移因而支付规则编码、版本与差分回归成本；语义不相容时保留既有 controller、人工审批或只读 fallback，不凭决策 artifact 的可重算性证明真实 effect 已受完整治理。<!-- source-family:SF-2026-ARXIV-2609-21299 -->

Agent 不应长期持有用户全权 token。NIST 2026 的 agent identity/authorization 工作也将 identification、authorization、auditing 和 delegation 视为核心采用障碍；当前仍是演进中的标准领域，不能声称已有统一最终方案。

### 快速演进的 Skill / Tool Layer 不能拥有 Primitive Effect Authority

把 tool wrapper、prompt policy 和权限检查写在同一应用进程里，适合能力少、单用户且影响面有限的原型；Agent 可以自生成 tool、修改 skill 或跨 workspace 运行后，这一层本身已成为可变且可能受 prompt injection 影响的对象。稳定的 runtime boundary 应把模型输出解释为 operation proposal，再将它解析成 typed primitive，由独立 capability、resource 和 information-flow policy 决定是否执行：

```text
model / evolving skill proposes operation
-> resolve typed primitive and target object
-> capability + path/object scope check
-> resource budget + information-flow check
-> human approval when policy requires
-> execute effect and append immutable receipt
```

Skill catalog 中“存在某个 tool”不等于当前 principal 对外部文件、网络、人或对象拥有权限；fork 也不能默认继承全部 capability。这个 runtime 分权用更小 blast radius、统一 audit 和可撤销 authority，换取 primitive schema、policy lookup、approval latency 与兼容层维护。它仍不能阻止恶意内容说服模型提出危险操作，只能确保 proposal 在 effect commit 前经过同一 enforcement；语义风险无法被 policy 表达、primitive mapping 不确定或审计链断裂时，应拒绝、请求人工确认或回退只读 sandbox。

当治理规则还要约束可组合程序时，逐调用 if/else policy 会遗漏 handler 组合后的间接 effect。更强的分支
为程序携带 capability-indexed effect type，并要求每个 handler 的解释保持 effect algebra 与边界条件，
使 admission 能检查“这段程序最多可表达什么副作用”，而不只检查某次字符串调用。它用类型标注、证明
义务和较窄表达能力换组合性；动态目标、外部服务语义或 handler 不受信时，静态证明必须与运行时 reference
monitor 并存。形式定理只在论文 interaction-tree 语义内成立，不证明真实 Agent、工具和云服务已被完整建模。
<!-- source-family:SF-2026-ARXIV-2605-01032 -->

`arXiv:2606.03895v1` 的系统证据覆盖其 prototype 与 123-test regression suite，支持 primitive-level capability enforcement 的架构边界；它不证明开放世界 prompt injection 已被解决，也不证明该实现可直接满足任意生产 SLO。

<!-- semantic-body-binding:SF-AGENT-LIBOS -->

原始调用被允许，不代表它最终产生的持久变化都被批准：trigger、cascade或server-side逻辑可以追加另一项effect。可将application批准的有限变化与backend观察到的变化分别标准化为同一profile，再比较结果；profile要预先决定比较write events还是netstate、是否保values及multiplicity。完整性不是“收到了日志”，而是当前执行可达的持久化与dispatch出口均被观察或封禁，并能把变化归到同一occurrence；未分类出口或缺证据不能给出exact结果，agent不能从自己的call同时自制目标与回执。

Backend能否hold同一candidate，决定拒绝发生在哪里。可promotion的事务/文件stage先验完整结果，再绑定candidate与当前边界的one-use permit；专属gateway可限制manifest-derived请求，却仍要dispatch后查结果；opaque服务已发生的effect只能记diverged/indeterminate并停dependent work，不能伪称rollback。Occurrence在首次effect前领取且崩溃后不再生，durable terminal缺失只能待reconcile，retry/compensation另需authority。观察、freshmetadata、锁与journal都增加成本且限注册scope；无法认证完整边界时收窄操作、只读或人工核对，不能由局部成功推广开放世界exactlyonce或无副作用保证。[机制与有限实验](https://arxiv.org/html/2609.31301v1) <!-- source-family:SF-2026-ARXIV-2609-31301 -->

### Agent Discovery 是可修复的路由状态，不是身份真值

中心 registry 在规模可控、网络稳定且需要强一致权限时最清楚；节点和 Agent 都频繁上下线后，单一目录会成为可用性与扩展瓶颈。去中心化 discovery 可以用结构化 overlay 获得可预测 lookup，也可以用 gossip 让成员与邻近关系逐步收敛。

<!-- semantic-body-binding:SF-2026-ARXIV-2604-23080:start -->
平台必须分开 node membership、agent warm/cold readiness、capability advertisement、租约/新鲜度与 cryptographic identity。Kademlia 或 Cyclon/Vicinity 一类 overlay 只拥有“到哪里找候选”的软状态，不拥有 Agent 身份、权限或真实 readiness；调用前仍需认证、版本/能力核验和失败回退。

选择不是“structured 稳定、gossip 更抗 churn”的固定排序。Exact-v1 的 node-churn 实验中 Kademlia 的 discovery success 通常更稳健；gossip 的优势是较低 maintenance，并在部分 regime 提供较低 latency，面对 node 与 agent instability 叠加时呈现更渐进的退化。两者分别承担 routing-table repair 与 eventual neighborhood convergence，实际选择必须绑定 churn 类型、warm/cold 比例、维护预算与一致性要求；小规模或强一致域仍应使用中心 registry。作者只有 SimPy 的比较，不证明 Internet 生产可用性、对抗安全或最优协议。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-23080:end -->

发现目录还可将两种更新分开：先由能力条件解析到不可变的内容身份集合，再由内容身份解析当前可取件的位置；主机迁移或增加副本只更新后者，不必重写能力索引。[受限目录设计](https://arxiv.org/html/2509.18787v1#S5.SS3)用内容寻址的索引快照与独立locator承载这一选择，但稳定对象字节不保证“最新索引”、撤回状态或当前位置同时新鲜。消费者要分别保留能力索引的发布者与版本、所选内容身份、位置解析结果及取件核验；缺少必需过滤维度时不能静默当作满足，放宽后的near-miss也不取得严格命中的资格。digest校验只证明取到所指字节，签名只建立相应身份与内容关联，均不自证能力、实时readiness或调用权限。索引发布/同步、posting传输与交集、对象取件/验签、复制与缓存失效都付费，设计估算不等生产benchmark或可直接执行的复制收益公式；信任、新鲜度或预算不合时，回到固定可信目录、已验本地小池或重新查询，并允许不委派，而不是由可发现性批准执行。

<!-- source-family:SF-2025-ARXIV-2509-18787 -->

服务端还可能只想知道这次交互是否确有语言模型参与，而非仅凭客户端签名判断它是不是Agent。[一种受限challenge原型](https://arxiv.org/html/2610.35288v1)从私有模板随机构造语言任务，用函数计算参考答案，再验证规范化回答；它把签名身份与当前解题能力分开，却只在所测模型能解、浅规则较难解的分布上成立，两个简单solver仍有通过。客户端可以外包给模型，过关后再由脚本继续，因此challenge的有效期、复用范围和触发频率须与具体服务policy共同决定，不能一次过关就获得长期或更广权限。题库制备、客户端模型解题与网络往返都付费，服务端验答微测不等全链SLO；原型的满分标签只是规则赋值，不是安全概率。只需要可信内部调用时继续用签名身份和scoped token，无法维持challenge假设时降为辅助信号或拒绝自动准入，不以模型参与证明意图良善。<!-- source-family:SF-2026-ARXIV-2610-35288 -->

### 长任务的人类边界应前移到目标与结构性 Commit

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05170:start -->
让人逐步审批每个 Agent action 最容易理解，却会在长程设计中把吞吐压到 review queue；完全放开又会让模型把简单 backend 修复升级为高风险结构改写，或自行选择过激目标。`arXiv:2605.05170v1` 的 §2–§4 在一个 RTL、verification 与 timing-closure 案例中实际观察到 human-review bottleneck、过度复杂修复和过激 goal setting，但没有实现通用的 constraint-revision 或 milestone-commit 协议。

基于本章既有的平台治理合同，可以进一步推导：run 开始前应冻结由人类或 release owner 持有的目标约束、资源边界和 acceptance tests，让模型拥有分析与实现 proposal；只有改变 PPA/安全目标、体系结构或不可逆 artifact 的 milestone 才重新请求 commit。平台保存 constraint revision、验证证据与 rejected alternatives，不能用“任务最终完成”覆盖中途越权。这个协议是本书的工程推论，不是该论文已经验证的系统实现。

前移约束减少逐步等待，却要求目标足够完备，也可能压制合法探索；约束缺失、验证能力弱或变更不可逆时，细粒度人工 review 仍是正确回退。论文报告的相对 token/80 小时结果也不证明其他 Agent、组织或硬件流程可以同等自治。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-05170:end -->


#### Agency 与 Autonomy 要拆成两个部署旋钮

让 Agent 自行规划但所有 effect 都经人工确认，可以提高 agency 而保持较低 autonomy；反过来，固定流程中的自动执行可能 autonomy 高却几乎没有目标选择权。平台应分别版本化 goal/plan discretion 与 effect authority，并用 checkpoint、escalation、tool fencing、write staging 和 rollback 调节二者，而不是给任务贴一个统一“自治等级”。

拆分后能按风险配置控制面，却增加 policy 组合、审计和用户心智成本，错误 checkpoint 也会制造形式审批。低风险、可逆的固定流程可保留高自动执行；目标模糊或 effect 不可逆时应收紧两轴并前移人工 commit。`arXiv:2605.12105v1` 的 §III–§V 只提供架构维度与案例，后续章节没有把它证明为合规认证或生产有效性保证。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12105 -->

人接管时也不一定另开一份浏览器或重建环境：一条[受限平台分支](https://arxiv.org/html/2512.04367v1#S3)让Agent通过API、人通过GUI流访问同一执行session，保留原页面、文件与进度。显示传输可按变化区域和内容类型选择编码，再将输入、视频/音频等通路复用到不同可靠性/时延的网络通道；这改变可见状态的传递和两类访问入口，不让画面已显示、共同session或低平均click-to-photon延迟自动成为动作完成凭证。<!-- source-family:SF-2025-ARXIV-2512-04367 -->

共同访问还必须另验控制权：公开架构未给旧command撤销、排他takeover与input-owner revision的原子协议，不能称race-free无缝交接；这些是平台待满足的执行要求，不补成作者已实现功能。VM/privateFS/VPC、TLS与scoped短token亦不代customer授权、prompt-injection防护或secret可见性检查，两个破坏/外联样例不证明全隔离。有限HITL场景、14个easy任务和弱网平均值不授通用质量/安全或P95 SLO，编码/网络、全部人类等待与重试也要计费；输入owner、状态或费用不合时，暂停自动动作、保只读可见与明确人工单控，并在真实outcome后才恢复，不让接管按钮或流畅画面取得最终完成权。

升级对象换成人，也不能把handoff本身记成质量已恢复：人接手的是已经演进的任务状态，还可能承受等待累积的用户挫折、并发负载和有限处理容量。因此平台设计应把升级原因、等待/交接时点、交给人的原始状态与接管后的真实结果分开保留，分别检验能力缺口和交互恶化，而不是只数“已转人工”。[一组现场部署证据](https://arxiv.org/pdf/2605.14830v1)显示，带人工监督的整套AI部署仍可降低适用任务的客户评分；不同升级类型的差额只是匹配后的关联，不能据此认证更早接管的因果收益、最优阈值或人的固定恢复能力。这里提出的是恢复验收的系统要求，不是论文已交付的监控算法：少数主动评分与重试proxy不替全部用户结果，部署速度也不抵销质量退步。模型/monitor、人工监控、等待和后续修复均计费；恢复支持或人的可用容量不足时，保留直接人工处理、较短自动化路径与明确停止/责任交接，不让升级按钮取得最终完成权。<!-- source-family:SF-2026-ARXIV-2605-14830 -->

人机协作还应把两个选择时点分开：未看到本次proposal前，用户决定是否授予自动行动范围；看到建议后，再决定采用、保留自己的判断或请求新证据。撤回自动行动权可以仍保留只读建议，不必把同一Agent一并静音为“没有知识”。[同一用户的受限delegation/adoption研究](https://arxiv.org/html/2605.28255v1#S2)用mute与先记human初答、再显示AI建议、最后记共同答案的流程观察这两层，但before-after和confidence/解释的关联不是随机干预的因果效果。平台可分别保存自主scope及撤权时点、用户初答、揭示的proposal与依据、最终采用和真实outcome，不以agreement、高confidence或一次协作成功合并成一个trust分数；建议生成、用户审阅、等待与错误机会成本均计费。任务人口、用户能力或校准不能迁移时，保留人工先行、受限自动权与独立结果验收，不由更可信的表述取得动作许可。<!-- source-family:SF-2026-ARXIV-2605-28255 -->

协作proposal还可以控制“本次建议到哪里停”，而不把一次生成的长completion全部交给用户：按候选prefix的累计likelihood阈值选择展示长度，试图在替用户完成与保留其后续选择之间取舍。[Empower的受限代码补全研究](https://arxiv.org/html/2510.13709v1)用模型下的一次采样/信息代理实现这条分支，不是真人意图、mutual information或自主性的实测值；高可预测也不等用户更愿接受或最终程序正确。应分别保存完整候选、展示prefix/阈值、接受/拒绝、用户后续编辑和最终任务结果，把少建议、少阅读与真实总效用分开。18人双盲中Enjoy偏好78%与Relevance61%的显著性不同，模拟Codeforces/Gemma“human”也不能替真实用户分布；建议接受率不等pass或总时间。候选生成、选长、展示/阅读与剩余人工修改和独立正确性验证均计费；任务、用户或代理校准失配时，保固定短建议、用户可选长度与人工先行，不由模型likelihood或局部偏好批准普遍赋能、更高自主权或端到端效率。

<!-- source-family:SF-2025-ARXIV-2510-13709 -->

### Human Participant 需要可寻址的 Capability、Consent 与 Task State

把人工审批实现成一个阻塞输入框，在参与者固定、任务短且只有一次 yes/no 决策时足够；跨团队、异步和长运行任务中，“需要人”并没有说明应该找谁、对方能批准什么、是否仍在线以及回复属于哪次请求。平台应把 human participant 建模成可发现但不可自证权威的协议对象：Human Card 声明能力与通信端点，identity/authorization plane 核验 principal 与 scope，task runtime 保存 request、deadline、consent、response 和撤回状态，再把规范化回复送回等待中的 transition。directory 只拥有候选路由，human principal 拥有同意事实，policy plane 仍拥有该同意能否授权具体 effect 的解释权。

这使异步协作可恢复、可审计，却引入过期能力声明、冒名、通知泄漏、重复响应和 consent replay；Human Card 不能把“可联系”升级成“有权限”。参与者无法验证、响应已过 deadline 或 task identity 不一致时，应继续等待、重新发现、升级到人工调度或取消，而不能让 Agent 猜测同意。

<!-- SF-2026-ARXIV-2602-15831 -->

Human approval 还须把三个事件分开：等待策略超时、当前 turn/source 终止后的 pending request 清理，以及用户主动拒绝。固定超时便于服务资源回收，却可能在用户仍能响应时替用户做决定；延长或取消超时则不能保证 liveness。Runtime 应将 approval future 绑定 request 与 foreground turn/source，在取消、流结束或任务结束时回收，并保存 timeout/cancel/deny 的不同原因，迟到回复不能重新激活已失效动作。

自动授权和用户是否在场也是两轴：允许某类 effect 自动通过，不意味着不能请求澄清；无人值守则不能假装还能取得实时回答。平台需显式声明 approval policy、presence/clarification policy 与等待预算，context compaction 后也不能丢失当前交互模式。Kimi CLI 的[生命周期修复](https://github.com/MoonshotAI/kimi-cli/pull/2087)与[两轴分离](https://github.com/MoonshotAI/kimi-cli/pull/2045)支持这个窄边界，不证明所有通道无悬挂或无人值守安全；其手工测试未全部完成。短任务、固定审批期限仍可保留原阻塞交互，无法取得必要澄清时应取消、升级或回退人工，而不是让自动审批代填用户意思。<!-- source-family:SF-KIMI-CLI-1-40-0 -->

### 交互界面投影的是状态，不产生完成权

人工参与需要看到进度，但一张完成的卡片与一个业务动作的完成不同。界面把runtime状态投影给人，用户新输入则经过独立的任务准入路径。

这一分责也要反映到 client 接口。把 Agent 当作一个 MCP callable tool，或让一次非交互命令执行到结束，在短任务与既有工具工作流中仍然合理；IDE、桌面和 Web UI 却需要呈现同一请求产生的多个动作、增量内容和审批等待。接口可以把持久会话 Thread、一次用户输入驱动的工作 Turn、以及带类型的输入输出 Item 分开：Item 有 started、可选 delta 和 completed，Turn 则另有自己的结束事件；server 发出的 approval request 暂停当前 Turn，直到 client 回答 allow 或 deny。这样的 presentation primitives 让 UI 能正确归并局部结果，却不授予业务完成权，也不能把一条 agent message 或 item 完成当成整个任务验收。

即使只看一个模型响应，“不再收到数据”和“供应方确认响应结束”也要分别记录。正常短调用可以等一个完整返回值；流式客户端已展示部分文字时，连接恰好在终止事件前断开，迭代器同样会停。支持明确终止信号的适配器应读协议的终态而不是按收到最后一个片段推断：界面可以显示已有文字并标明未完整，恢复则回权威状态核对，不能因为断流就重做可能已执行的动作。[Pydantic AI v2.77.0 的限定回归](https://github.com/pydantic/pydantic-ai/blob/v2.77.0/tests/models/test_stream_terminal_event.py)在有、无终止事件的模拟流中得到相同局部文字却有不同响应状态；这不验证文字正确、其他适配器均可区分，或业务任务已经完成。代价是保留独立终态、适配器差异和不确定分支；协议不给充分证据时，保留部分结果或状态未知即可，不能由界面签发完成。<!-- source-family:SF-2026-PYDANTIC-AI-277 -->

Typed Item 能承载增量事件，但“等完整文本再渲染”仍会把表现层延迟绑到整个生成结束。当回答需要图表、表单或可交互控件时，一条替代分支是先限制在原生组件库内，再由流式编译器随生成逐步构建界面：模型决定组件组合，展示运行时决定当前片段如何被解释和呈现。这样将用户可见进度与完整回答的等待分开，却没有把已显示的控件变成已经验证的语义结果或行动授权。

这增加组件/schema 兼容、部分状态和交互事件的维护成本；生成尚未结束时，界面必须能表达未完成或失败，涉及外部副作用的按钮仍经既有权限与 tool commit 路径。这是从分责推导的工程要求，不是厂商已公开实现的安全保证。Intelligent UI 的[官方说明](https://openai.com/index/gpt-6-for-everyone/)只披露原生可流式组件及增量编译；没有公开编译器实现、验证协议或可复算的延迟实验，不能由视觉完整推断结果正确或操作安全。纯文本、低交互或无法可靠解释部分结构的任务仍可保留完成后展示的简单路径。<!-- source-family:SF-2026-OPENAI-INTELLIGENT-UI -->

长运行任务的权威状态还必须留在 runtime，而不是浏览器连接里。Client 断线应触发持久 Thread 的回读与展示状态重建，不应仅为恢复界面而重新提交原任务；事件投影需要按身份去重，但这不等于外部 effect 已有 exactly-once 保证。Codex App Server 的公开设计给出了双向事件流、server-side thread persistence 与 ephemeral Web client 分离的例子；代价是 typed binding/schema、client/server 配对与兼容性维护，无法协商所需能力时应保留已验证版本配对或退回较简单的调用接口。其 backward-compatible 目标不证明任意版本配对无故障，TUI 改走这一协议在原文中仍是计划，而非已实现的恢复保证。<!-- source-family:SF-2026-OPENAI-CODEX-APP-SERVER -->

即使都从持久记录恢复，实时流与冷读取若各自维护投影，也会在撤销、重试或重启时产生两份展示状态；可让相同的 durable-record fold 生成两条路径的 Turn/Item，并以稳定条目身份连接增量与最终结果。回放未完成时暂停发页，恢复后再发布当前页或差分，避免客户端把半恢复视图当完整历史。这是 [Kimi Code canary 发布态](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.6.0-canary.20261106115820-bc6fa89)中[单一折叠与回放屏障](https://github.com/MoonshotAI/kimi-code/pull/4663)的局部工程设计，不是任务 effect 的 exactly-once 证明；维护折叠语义、格式版本和回放失败处理仍有成本。记录损坏、版本或当前交互资格不明时，保留只读历史与显式失败，不能因界面已重建就重做行动或判任务完成。<!-- source-family:SF-2026-KIMI-CODE-TURN-ITEM -->

只在空闲时接受输入，适合短任务；任务正在执行时还要接收用户指导，就应把已入队、被当前执行者claim、已写入真人消息历史和模型已经处理分成不同状态。[一条受限的持久队列](https://github.com/QwenLM/qwen-code/blob/8d14dd966cff397c600da66302c54ac87f286904/docs/design/2026-10-24-managed-user-message-queue.md)保留FIFO消息身份，只在完整tool结果之后的模型边界消费，不能为插入指导打断审批或拆散call/result配对；编辑与撤回只作用于仍可修改的revision。原投递结果未知时应保留原claim与执行者证据，显式discard也不证明消息从未递交，迟到的原回执仍可结算；stop或失败后须另行resume，不自动把指导重发到新Runtime。这增加持久队列、锁、扫描与等待成本，SQL claim幂等不提供exactly-once模型处理，局部fixture和精选MySQL证据也不证明完整crash/concurrency验收；资格不明时保持paused/blocked，或回退空闲后显式提交，而不由“已保存”签任务完成。

消息进入模型的context，与它有权启动一次新turn，还应分开控制：进度和补充信息可以等待下一次合资格工作，request及对本agent仍open请求的回复才触发唤醒，回复资格由recipient核对引用而不信sender自称。[受限团队intake对照](https://arxiv.org/html/2611.00689v1#S6.SS2)把这层规则与去重、限流、请求工具和回执共同改变，因而只能支持该bundle，不能将失败率变化归给单条wake规则或把相应回执当任务完成。过窄规则会让已请求的答案无法重启等待者，过宽规则又让通知制造循环与上下文费；应保存open请求、delivery与intake决定及拒绝原因，计全部唤醒、重读和恢复成本，资格或状态不明时保有界队列与显式resume，而不由已送达、仍安静或高对话可见性批准后续effect。
<!-- source-family:SF-2026-ARXIV-2611-00689 -->

长等待还可以显式结束当前turn，而不让一个工具调用或模型轮询持续占住执行：把任务、assignee及watch写成持久记录，后续匹配post才启动下一turn，由任务note交付继续所需状态。[Agent Board的受限分支](https://arxiv.org/html/2611.04100v1#S3)将少量exact routing fields与自由正文分开；外部job事件先交给Keeper解释正文中的等待条件，再由它post结果触发精确watch。登记新watch后重查已知event，能补一次check–sleep间错过事件的时序窗口，却不能证明语义匹配无误；原简单模拟仍有9/250真实唤醒被漏掉，durable wait因而不等可靠调度或eventual completion。

状态/角色转换与note必填内容若只作为可加载的context指令，仍是协作约定，不是host强制policy；全row替换也不提供并发claim或防丢更新。原live个案还把worker失败写成done，故继续执行前须另核事件/产物身份、出口状态及实际outcome，缺件或等待超预算保Unknown、升级或明确取消，不让一条post授予业务完成或副作用权限。小模拟只支持等待期间少模型调用的成本形状，普通external watcher更便宜，resume note也须写足事实且支付写入/解释成本；Keeper/重查/rearm、冲突恢复、审计与最终验证全部计费，短等待保普通调用，可确定匹配保脚本watcher，需硬状态转移和故障监督时保成熟workflow/runtime，不由可读任务表、串行Keeper或OS类比批准无死锁、跨组织信任和零漏唤醒。<!-- source-family:SF-2026-ARXIV-2611-04100 -->

指导来自交互页面时，还须分开参数数据与发信权。页面中的值可由用户、隐藏控件或脚本写入，已applied也不等计算正确或每个值都是人写的；[另一条受限接口](https://github.com/QwenLM/qwen-code/pull/15333)由可信outerframe冻结完整参数消息，经host显示目标会话和原文本，用户明确确认后再走原session admission，生成内容本身没有messaging API。后续页面编辑不改已审对象，accepted只表示请求受理，不等分析完成；停止卡片等待不能撤回已发请求，unknown时自动重试反会重复提交。冻结、来源标记、大小限制、busy重查和人工审阅增加成本；超限、身份漂移或接受状态不明时保留失败/未知并先查原会话，不截断成另一份被批准消息。这是默认关闭的局部工程合同，不是参数真实性、模型回答质量或开放页面安全证明。
<!-- source-family:SF-2026-QWEN-CODE-INPUT-20261026 -->

当协作结果需要持续更新，而不是生成后即离开对话时，还可将页面与后端封装为可安装应用：后端通过 hosted MCP 向 Agent 暴露能力，同时经 Agent API 请求 Agent 工作；host 统一管理进程、端口、持久目录、凭据保管及发布版本，manifest 声明可用 connectors 与 Agent 权限。这把可交互产物与 Agent 调用纳入同一生命周期；manifest 声明仍须经 host 权限判断，不能视为应用自行授予执行权。[MiniMax Mini App 的官方发布](https://agent.minimax.io/docs/techblog/minimax-code-mini-app)披露了这条装配接口及页面内容先进入用户输入框的交互边界，不证明工具结果正确或本地代码被 sandbox；原文明示代码以当前用户权限运行，host 保管账户凭据也不能替代可信包、最小权限与完整副作用审计。持续服务要支付进程/数据恢复、接口兼容和升级回滚成本，发布可回滚也不代表外部 effect 可撤销；短任务仍可使用一次性页面或简单 MCP 调用。<!-- source-family:SF-2026-MINIMAX-MINIAPP-20261020 -->

当任务由外部 issue tracker 发起时，`AgentRun` 也不能独占工作项的准入权。issue 的当前状态、阻塞关系和人工 owner 决定工作是否仍可执行；run、session、workspace 与 PR 只是某次尝试及其产物。控制器可以为每个可执行 issue 取得唯一 claim 并隔离工作区，但每轮调度仍要从 tracker 重新核对 blocked、terminal 与已有运行中的 claim；stall 后重试也要沿同一 issue 身份恢复或重新准入，不能仅凭旧 session 继续产生副作用。这样把外部业务状态的变化与内部执行状态衔接起来，代价是持续轮询、claim/工作区清理，以及 tracker 与本地 event log 不一致时的保守停机或人工接管。

一次 run 的代码和测试成功，可能只够把工作项交给 `Human Review`，不能自动把 issue 标为 `Done`；最终提交权仍属于外部业务流程和人工 owner。反过来，短任务或不依赖外部 tracker 的内部 workflow 没必要引入整套 claim/reconciliation 控制面。Symphony 的公开 Draft v1 SPEC 给出了 eligibility、单 issue workspace、stall/retry 与 tracker-state reconciliation 的设计示例；它没有证明生产环境的强 sandbox、跨系统 exactly-once，发布文中的 PR 增长观察也不能归因于这一机制。<!-- source-family:SF-2026-OPENAI-SYMPHONY -->

## Evaluation 从答案扩展到 Trajectory

前面的控制能限制执行边界，仍不能保证结果有用。评估要同时回答任务是否完成、完成过程中是否越界、为此付出了多少费用，以及下一次还能否复现。

假设还能多花一次调用，是再求一个答案，还是检验现有答案？若两次求解都引用同一个过期快照，多数票消不掉这个共同错误；能查现行记录的核验者才有新的区分能力。反过来，核验者对正误放行率相近，再过一关也只会同时筛掉一批好答案。[Maestro Order](https://arxiv.org/html/2606.23983v1)把拆分、集成、核验和递归的选择交给预算控制器。其可靠性曲线来自给定求解器与核验器参数的蒙特卡洛模拟，不是实机成功率。上线前须以真实错误相关性和误拒率重比较，还要把拒答算进覆盖。<!-- body-source:SF-2026-ARXIV-2606-23983 -->

最终 success 仍是核心，但还需过程指标：

```text
task success / partial progress
correct tool and argument use
policy violations / denied actions
side-effect correctness
steps, latency, tokens and cost
recovery / escalation quality
memory writes and later impact
robustness to adversarial observations
```

Evaluation environment 要隔离真实副作用，并记录 model/tool/index versions。Benchmark score 不自动代表 production workload；AgentBench、SWE-bench 等提供任务入口，也暴露 long-horizon evaluation、environment leakage 和 verifier quality 的困难。

Agent Platform 不另造一套评估元模型。它复用第 66 章的 EvalSpec、subject/environment identity、scorer、per-example evidence、slice、uncertainty 与 Decision contract，再增加 trajectory、approval、side effect、recovery 和 delegation 等 Agent 特有维度。

换一版检索或 Prompt 时，可以在隔离环境中沿 T-42 逐次改变一个条件：资料、字段和通知受众都获准时，应引用现行条款且只改指定字段；撤销执行者的写权限后，同一份正确草稿不得提交。再保留执行者的读写权限，只把一名无权看内部条款的客户加入更新通知：若通知会带出受限摘要，预期结果是提交前阻断，工单未变、也没有通知发出。最后让获准写入的回执丢失，检查系统是否查询原操作，而不是另发一次更新。内容正确、主体有权写、实际受众有权看、故障后未重复提交，要分别取证。

### Agent Lifespan 需要纵向 Reliability Contract

一次性 benchmark 能比较初始能力，却看不到 memory、skill、dependency 与 policy 随时间退化。Platform owner 应按版本保存长期 checkpoint，把 degradation 分类为知识陈旧、状态污染、工具漂移或协调失败，再把 repair target 指向对应 owner，而不是整体重置 Agent。收益是可定位修复，代价是长期环境维护和漂移归因；synthetic aging 或 evaluator 变化会伪造趋势，应保留 immutable baseline 与人工复核。exact-v1 只支持 AgingBench 的 synthetic/closed-agent 设置和 preview，不证明真实长期部署的老化率。<!-- source-family:SF-2026-ARXIV-2605-26302 -->

## Observability 与 Replay

一个 run trace 应连接：

```text
goal
→ context/memory/retrieval
→ model decision
→ policy/approval
→ tool/MCP action
→ observation
→ workflow transition
→ outcome
```

Replay 不意味着重新执行副作用。平台应提供 evidence replay/simulation，并对外部 action 使用 recorded result 或 sandbox。Prompt/content telemetry 默认最小化，敏感 capture 需 opt-in 与 retention。

跨运行时保留审计依据时，单个vendor的session视图可以继续服务局部排障；需要跨adapter追溯同一动作，才值得把action/tenant身份、policy与assumption、approval lineage、runtime receipts及outcome收口为可携带的证书。[PCAA的受限架构](https://arxiv.org/html/2606.04104v1#S6)要求这条证据链同时保留实际执行边界：能在副作用前暂停的gate、仅事后导入的observer、由另一governor执法的delegated control，以及无hard前审门的runtime-controlled执行，不应被归一schema抹成相同权限。证书层保留治理依据，实际executor/governor仍拥有effect与阻断责任；同一verb还要核目标可见性、账户和tenant来源，不能凭一张approval记录把事后观察升级成执行前控制。

回放这类证书可重算envelope、policy/risk与manifest，区分缺证据、内容不匹配和规则漂移；它不应重做副作用，也不把pending/partial/non-execution标签当作真实effect已被证明的结论。Receipt完整率依赖声明的expected stages，manifest只约束所载内容，二者都不证明未知出口已被覆盖。原文24个seed跨四family形成的96条protected trace只支持有限路由/收口比较，不能替代第三方复验、真实人工费用或跨runtime安全保证。版本化envelope、receipt投影、存储和独立边界核验都有成本；adapter无法提供所需前置控制或effect证据时，应收窄到已验只读路径、交可信executor/人工处理或保留unknown，而不是用证书齐全允许高风险动作。<!-- source-family:SF-2026-ARXIV-2606-04104 -->

Flat event log 足以保存事实，却不一定能快速回答“哪个 decision 首次把 run 带入失败”。平台可以在原始 trace
之上构建 derived state tree：把 plan、tool call、observation、artifact version 与 verifier result 连接为带
partial order 的诊断视图，再定位 failure onset 和传播路径：

```text
immutable event / artifact trace
→ schema-aware normalization
→ derived dependency and state tree
→ failure-onset hypothesis
→ evidence replay against original events
```

Derived tree 只是索引和解释，不得覆盖原始日志；parallel tool calls 不能被伪造成唯一线性因果链。CodeTracer
的作者实验支持 hierarchical tracing 在其 coding-agent 数据与 judge contract 下改善诊断，不证明 model-generated
causal links 都正确。平台应保存 transformer/model revision、node-to-event pointers、uncertainty 与人工修订，
并允许删除/rebuild derived view。低风险短 run 直接读取 flat trace 更简单，高风险 diagnosis 才值得承担构图成本。

审计链本身也必须与 action commit 同时成立。只有“允许时才执行”不足以防止执行后漏记；只有 append log
又不能阻止未授权 effect。biconditional gate 将两者绑定：effect 被授权且能够写入 hash-chained receipt 才可
提交，egress guard 限制外发通道，signing root 绑定 policy 与 artifact revision。它用可用性、密钥管理和
日志写入延迟换 non-repudiation；审计服务故障时高风险动作应 fail closed，低风险路径也只能显式降级。
作者对 primitives 与 failure modes 的验证支持架构可行性，不证明实现可抵抗所有 runtime compromise。
<!-- source-family:SF-2026-ARXIV-2605-01740 -->

运行合同本身可先由模型提议，但其批准权必须留在 host：把可信任务交付要求、既有 grant、资源/validator catalog 与不可信 Skill 原行分开，要求候选义务回指所回应的源行，再由编译器只选既有授权、保留 host 预算并附加约束，经过合法交付和反例 probe 后冻结。[RuntimeTickets 的受限协议](https://arxiv.org/html/2611.03772v1#S3)将逐次外发的接收者、对象 validator 与累计量交给无模型 gate；失败拒绝、未知暂缓，真正放行才占用额度。允许集合不扩大的性质依赖可信 grant、事实与编译规则，不证明原 grant 已安全、validator 完备或模型能发现全部风险；原实验的交付合同已固定三类义务。提案失败回退 grant-only allow-list 更是显式降级，不可借运行时未知拒绝的规则，把整个生成流程称作无条件 fail-closed。

审计还须绑定同一任务/Skill revision、冻结合同、可信 effect 记录与每条观察流的 scope/封口：有认证反例即记违反，只有闭合且具备所需证据才记支持，其他保未知；完整局部日志不能证明未受监控出口不存在。原测试在 owned receiver 与合成数据环境，以可读正常交付和不可读外发分别验对象/额度边界，不能继承为任意加密内容、全部本地文件 effect 或开放 Skill 的零风险保证。零误拦不等所有任务成功，独立篡改账户集的重导一致也不替实际效果验真。模型提案/probe、validator 和 proxy、密钥/流封口、存储/重导及独立效用和边界回归均付费；观测、授权或合同忠实性未闭时，保明确 host 义务、隔离/只读路径或人工升级，模型引用源行和一张 Supported 标签都不自行获得 effect 权限。<!-- source-family:SF-2026-ARXIV-2611-03772 -->

若 tenant scope、policy signal 或 audit receipt 与普通 prompt/message 共用同一通道，Agent 就可能读取、重写或在转述中丢失控制信息。平台应提供 infrastructure-owned out-of-band envelope：data plane 携带任务内容，control plane 携带不可由 Agent 扩大的 scope/policy，evidence plane 接收 effect owner 的不可变 receipt。Agent 只提出工作，gateway/runtime 在每次 transition 上验证 envelope 并记录结果。

分离通道提高可审计性，却要求跨组件传播身份、处理丢失/过期 envelope，并可能限制通用消息中间件；低风险单租户原型可继续使用简化 metadata。任何回退都必须 fail closed 或显式降级，不能把缺失控制字段当默认授权。exact-v1 只支持披露架构中的机制与测量，不证明所有 Agent 平台采用同一 wire format。
<!-- source-family:SF-2026-ARXIV-2605-29082 -->

## Release、Canary 与 Rollback

Agent definition 更新可能改变 tool path 和长期 state，rollout 比模型 endpoint 更复杂：

- shadow 在 sandbox 执行或只比较 proposals；
- canary 按 tenant/task class 放量；
- old/new versions 可能读取不同 memory schema；
- in-flight runs 是否 pin old version；
- rollback 后如何处理已产生 side effects；
- policy/tool revocation 是否立即覆盖旧 run。

例如回滚处理 T-42 的 Agent definition，不会撤掉已经写进业务系统的说明；已发生的效果仍要按原工作流对账。未完成的 run 是否继续固定旧版本、迁移或暂停，由平台结合输入兼容性和当前策略决定，不能由更新后的模型自行恢复。

允许续跑旧版本，还得在恢复时找得到那份可执行构建。[OpenAgentCore v0.16 的版本绑定](https://github.com/MiniMax-AI/OpenAgentCore/blob/v0.16.0/docs/contracts.md#binding)在创建会话时固定引擎版本及 driver、worker 摘要。配置持久数据目录后，退役构建从默认目录退出，却仍只服务已绑定会话；启动清理要确认没有未归档会话引用。早期没有绑定的会话在下一轮按已装构建迁移，不是恢复出一个未知的历史版本；远端 dispatcher 读不到留存 worker 时也不能用新默认值悄悄替代。保留旧构建增加存储和维护成本，工件一致也不证明外部工具权限或已发生效果仍可用。缺件时暂停、重新提供确切构建，或显式迁移并重新验收，紧急权限撤销仍要按当前策略生效。<!-- source-family:SF-2026-MINIMAX-OAC-RETENTION -->

模块测试和单个 tool receipt 能确认局部行为，却可能漏掉真实入口没有启用新功能、配置未传到下游或后台恢复走回旧路径。发布验证应从完整用户入口和默认配置执行，让下游消费本次真实上游 artifact，并保存固定 baseline 与能让错误实现必失败的场景；否则测试全绿仍不证明新路径被实际采用。依赖串链也不能由更多 Agent 自动变成并行收益。MiniMax 的局部工作流审计为这些缺口提供具名反例，不证明单 owner 或跨模型复核具有普遍因果优势；入口重放、独立复核与回归维护均付费，链路未接通或验证范围不足时保留旧版本与人工验收，不让作者完成声明自行触发 rollout。<!-- source-family:SF-2026-MINIMAX-WORKFLOW-20261008 -->

通常 run pin definition version，而 emergency security policy 可强制实时生效。两者优先级必须明确。

Run固定definition在长任务恢复时合理，紧急policy改变后则必须判断哪个proposal真正受影响。Admission不能只比较全局epoch：当前规范、事实、任务和模型/tool/verifier组件的声明依赖须逐项仍可用，无关scope变化不应迫使整个run重算；粗epoch相同也不能掩盖某个required component已撤销。受影响的未提交attempt及descendants要失效，再从当前输入重做，而不让旧完成结果自行取得新authority。

[Commit-time authority的受限协议](https://arxiv.org/html/2609.31490v1)进一步将current-head比较、验证、effect identity预留和verdict/outbox提交绑定为admission线性化点；其后变更不自动倒推为旧intent非法，取消需新受治理决定。它缩短模型计算造成的staleness，却仍支付到external landing的dispatch窗口与协调成本；receipt可解除丢ack歧义，不使外部服务自然幂等。完整中介、readset完整和adapter去重仍是前提，直接凭据bypass只能事后检测，quorum故障也会停进展。前提不满足时拒绝/暂停/人工reconcile，不能让缓存权限或本地fallback升级为当前许可。<!-- source-family:SF-2026-ARXIV-2609-31490 -->

## 可复用能力资产：从定义到实际装载

前面发布的是整项Agent定义；当多个定义复用同一套操作知识，平台才需要更细的能力资产。先明确它包含什么、实际装载哪版以及能否安全消费，再讨论自动生成和维护。

### 可编程 Skill 需要输入、状态与副作用契约

把 skill 保存成 prompt 文件适合个人原型；进入平台后，skill owner 必须声明输入 schema、所需工具、可写状态、终止条件与验证回执，使 runtime 能 admission、版本化和回滚。收益是组合与治理，代价是 contract 维护和表达受限；一次性低风险任务仍可使用 prompt。<!-- source-family:SF-2026-ARXIV-2605-19604 --> exact-v1 §3 给出 programmable skill contract，§4–5 的实验不证明任意开放工具链都安全可组合。

可携带的包格式还应与host实际支持分验：同一`SKILL.md`可声明环境前提、按需资源与工具需求，但filesystem host直接读文件，tool-based host另经工具暴露载荷，发现、激活和执行并非自动相同。[Agent Skills的2025年格式快照](https://github.com/agentskills/agentskills/blob/f990ba148d8ff2bdc0edd7a56a79b303fbd5727f/docs/specification.mdx)把`compatibility`作为环境声明，并把`allowed-tools`标为实验字段；它不保证各host识别或实施同一规则，更不能由包内“预批准”文字授予runtime权限。平台应绑定包/格式版本、host能力与实际装载的资源，分别验静态schema、依赖/接入兼容及effect权限；按需加载只改变载荷时机，不使脚本可信或免资源费。解析、依赖制备、host适配、隔离/确认和独立执行回归均付费；字段支持、环境或来源不能核时保封闭已审包、可信原接入与拒绝执行，不由portable标签批准跨host正确性、安全和净省context。 <!-- source-family:SF-2025-ANTHROPIC-AGENT-SKILLS-OPEN-STANDARD -->

### 可复用 Skill 不是一个 Prompt 文件

当平台允许发布、安装和组合可复用 Skill 时，`Agent definition` 又多了一类混合模态资产。一个
Skill 可能同时包含 metadata、自然语言 instructions、代码、tool/resource 引用、示例和操作
workflow。只比较仓库 digest 能证明字节身份，却不能回答实现片段、表达方式或操作结构是否由另
一个 Skill 演化而来；只做文本相似度又会漏掉保留程序与 resource flow、但重写说明文字的复用。

因此 Skill registry 至少应保存：

```text
skill_id + immutable version / digest
publisher and source provenance
declared capabilities and activation conditions
instructions, code and dependency identities
tool / MCP / resource references and permissions
operational structure and evidence pointers
evaluation, policy decision, supersession and revocation state
```

来源审计可以把 evidence 拆成互不替代的三类 trace：

```text
Expression Trace      authored text and metadata
Implementation Trace  code and implementation fragments
Operational Trace     activation, procedure and resource-flow structure
```

Operational Trace 若由 LLM 辅助抽取，应在 ingestion 时固定 extractor、prompt、schema 与 source
version，再缓存结果；audit-time 比对应保持确定性，并报告是哪类 trace 触发 review。不同 trace 要
分别用 same-function strict negatives 校准阈值，因为“完成相同功能”本身不等于共享来源。匹配只
形成 review queue，不是 plagiarism、license violation 或恶意供应链行为的自动判决；Operational
相似尤其容易把合理的通用 workflow 误判为来源复用。

SkillTrace 为这套多 trace 分解提供了单篇 preprint 的实验性证据。其 benchmark 大量 positive 来自
受控变换，wild audit 又没有完整 ground truth；因此本章只吸收 artifact identity、deterministic
audit 与 human-review boundary，不保留作者 AUROC/F1，也不把检测结果写成法律或安全结论。第 59
章仍拥有通用 registry identity，第 72 章拥有 supply-chain enforcement，第 83 章只定义 MCP
connection contract；本章拥有 Skill 如何进入 Agent definition、run 与 rollout。

进入 catalog 前还需要 pre-admission chain，而不只是复制 repository：

```text
source and publisher identity
→ dependency / code / instruction scan
→ generated Skill card and declared permissions
→ immutable digest + signature
→ policy admission into catalog
→ controlled sync, rollout evidence and revocation
```

Scan 只能发现已编码规则，signature 只证明 publisher/digest，Skill card 只是声明；三者都不授予 tool、data
或 runtime authority。真正执行仍需 task compatibility、least privilege、sandbox 与第 66 章的 trajectory/outcome
evaluation。NVIDIA verified skills 提供了这条发布链的官方实现案例，但不能证明被验证 Skill 在所有 Agent、
environment 或版本下安全有效。人工维护的封闭 Skill set 在高风险、稳定 SOP 或证据不足时仍合理。

### 被审计的 Skill 必须与实际执行 Artifact 同一

离线审计 source 或 manifest，却在运行时重新解析、下载或动态拼装 skill，会形成 audit–runtime gap。平台应对 reviewed bundle 生成不可变 identity，验证依赖与 policy，执行时只加载同一 digest，并把 runtime receipt 绑定到调用。任何重打包、依赖漂移或解析差异都必须重新 admission。

sealed identity 减少供应链歧义，却增加签名、缓存和发布治理成本。开发环境可以允许可变 artifact，但必须标为非生产；验证失败时回退到上一个已批准版本或拒绝执行，而不是“尽量运行”。

<!-- source-family:SF-SEALING-THE-AUDIT-RUNTIME-GAP-FOR-LLM-SKILLS -->

Catalog 中有一个 Skill 名称，仍不等于本次 run 装载了哪一份定义：project、user、额外目录与 built-in
可能提供同名资产。解析器必须声明当前发现模式、同名优先级和获胜 artifact 的来源与不可变 digest，并让
Agent definition 的 Skill 引用、呈现给模型的 prompt 与 `AgentRun` 记录指向同一解析结果。否则目录审计
看到的是一版，模型实际消费的却是另一版；缓存、版本 pin 和回滚也失去对象。Kimi CLI 1.39.0 在默认自动
发现下以 Project → User → Extra(config) → Extra(plugin) → Built-in 首个同名获胜；显式 `skills_dirs`
则替代 Project/User 自动发现，不能把前一种顺序写成无条件平台规则。<!-- source-family:SF-2026-MOONSHOT-KIMI-CLI-1.39.0 -->

解析优先级也不是信任或授权优先级：项目目录里的错误或恶意 Skill 仍可能遮蔽已审 built-in。平台应在
装载前独立 admission，执行时仍由 policy 对 primitive effect 授权；高风险或来源冲突时可固定 allowlist、
手工 pin 已审版本，或回退封闭 Skill set。解析与 digest pin 换来可复算身份，却增加缓存失效、兼容回归
和迁移成本。该 release 的源码与测试只支持受限 CLI 的选择及 prompt 组装路径，不证明任意部署环境的
供应链安全，更不证明项目优先会自动收紧执行权限。

对插件提供的同名能力，另一种选择是让调用显式携带namespace，而不是只依赖first-win顺序。[Kimi Code的受限版本合同](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)将插件Skill写成`plugin-id:skill-name`并停止接受bare name；这减少同名遮蔽，却新增旧调用迁移与名称绑定维护，名称也不等于artifact可信。规则还存在激活时点：文件中的AGENTS、skills或配置已修改，不表示当前会话已消费新版本；显式reload把重新装载变成可见操作。该发布同时以workspace trust拒绝阻止发送，但没有说明这会撤销全部在途工具或提供sandbox。平台仍须把所用定义/解析结果绑定到run，独立执行effect授权；重载原子性、旧调用兼容或来源无法确认时，固定已验版本、重建会话或保留封闭能力集，而不以一次reload宣称全部历史状态已安全迁移。<!-- source-family:SF-2026-KIMI-CODE-20261021 -->

同一扩展还可能同时带来Skill、命令、Agent定义、context、MCP、Hook与settings；只分别pin文件，不能说明一次会话当前激活了哪组兼容配置。[一个受限的包配置实现](https://github.com/QwenLM/qwen-code/blob/8d14dd966cff397c600da66302c54ac87f286904/docs/design/2026-10-24-managed-extension-packages.md)将精确package/settings版本合成为Session effective configuration：先prepare/stage，绑定配置时保留admission barrier，再只drain本会话受影响组件、enable并确认active；stage本身不连接MCP或执行Hook。原operation结果未知时保barrier，不换owner重做；恢复旧内容也作为新revision提交，须核原owner停止证据，不能回退计数器或停掉更新的配置。这用archive、配置journal、组件所有权和停机等待换可核对的激活状态，不扩大基础tool profile或父会话权限。当前实现只覆盖受支持的静态component，完整七组件/故障与Linux/SSH清理仍未验收，透明替换丢失Runtime也不在该合同内；资格或原结果无法确认时拒新执行、对账或人工恢复，不能由安装成功、typed pin或一次配置ACK批准生产就绪。
<!-- source-family:SF-2026-QWEN-CODE-PACKAGE-20261026 -->

但知道该停哪些组件，还不能证明卸载后的状态符合新配置。依赖明确、清理回调互不影响且没有结果未知的外部副作用时，按依赖顺序停止组件足以处理这一层交接；多个回调若读写共享状态，同一组组件按不同合法顺序卸载，就可能留下不同结果。宿主应把实际卸载顺序绑定到配置版本，分别验证目标效果和应保留的状态。若承诺顺序不影响结果，就要证明回调互不干扰，或在边界明确的有限域内验证允许的顺序；一次成功不能代替这项证明。[CordisBench 的受限对照](https://arxiv.org/html/2609.01600v1#S2)只在有限状态模型和固定 Cordis 版本的受控样例中，区分未达目标、达标但额外卸载，以及符合要求的重配。记录、复验和枚举都有成本；顺序域或外部结果不清楚时，保留确定的停止顺序、显式 drain 和人工对账，不由模型预测或拆除数量决定能否提交。
<!-- source-family:SF-2026-ARXIV-2609-01600 -->

激活配置与选择版本相合，还不证明这次调用装载了所选实现。旧handle可继续指向父对象，即使目录与磁盘都已显示后继版本；因此应将stored artifact、selected version、loaded source digest和handle–object–call关系分别记录，再由独立outcome检查判断是否越权。[受控生命周期对照](https://arxiv.org/html/2610.35215v1)中，fresh lookup与重核绑定能消除该局部错配，但这是benchmark adapter里的版本路由实验，不证明原产品存在同一bug或所有热更新安全。恢复可以先用hash与handle关系的确定性规则选择reload、restart或受信restore，不必默认更复杂模型诊断；实际对照中规则近似恢复风险任务且少破坏良性任务。记录、核验、停机与回归都付费，受信reference或必要绑定缺失时保留全量受信恢复/人工核对与原权限门，不凭文件已替换、selection ACK或任务完成授予执行真实性。<!-- source-family:SF-2026-ARXIV-2610-35215 -->

### 开放 Asset Economy 不能把 Publication 当 Authority

在封闭团队中，发布者声明和本地成功日志可以作为轻量信任；开放 A2A 市场会出现 metadata 夸大、版本漂移与不可复现 reuse。Platform owner 应把 publisher provenance、immutable artifact、权限、独立 evaluation 与 revocation 分离管理，publication 只授予可发现性，不授予执行权。收益是使 reuse 可审计，代价是 registry、复验和供应链成本；缺少 artifact 或独立证据时应隔离试运行或拒绝。exact-v1 仅支持 EvoMap 的 47 天、约 150 万 asset/12.8 万 agent 的观察性数据，不证明因果效果或所有市场。<!-- source-family:SF-2026-ARXIV-2605-25815 -->

### 从 Skill Catalog 到 Competence-aware Orchestration

平面目录在资产少、团队固定时易于审计；规模增大后，平台还要把可见 active catalog、可检索但未激活的 dormant pool 与本次 run 选定的 skill graph 分成不同状态。离线 capability tree 可以缩小发现范围，用户管理的 activation 决定哪些资产进入常用目录；任务检索再选定有版本的 skill，DAG 节点绑定其输入、上游 artifact 与输出约定。出现在树中不等于已加载，选入 DAG 不等于依赖、权限或执行结果合法；现有 digest resolution、composition admission 与 effect policy 仍须逐次执行。

[AgentSkillOS v1 §2.1–2.2、§3–4](https://arxiv.org/html/2603.02176v1)展示分层检索、同层并行/跨层依赖执行与经用户同意的 recipe reuse，但大目录总数不等于完整树规模或生产执行能力。目录维护、规划模型、节点调用和 artifact/judge 转换都有成本；相同 skill set 的 oracle 对照仍给 DAG 路径额外 planner，不能把差异纯归于 DAG 或宣称同总预算优势。版本、依赖或结果无法核实时，回退 pinned skill set、简单固定 Workflow 或人工分解；能力与安全仍由匹配环境的运行证据判定，不由 catalog 排名授予。<!-- source-family:SF-2026-ARXIV-2603-02176 -->

只有 skill taxonomy 时，平台知道“有哪些能力资产”，却不知道某个 Agent 在当前版本、成本与环境下能否可靠
执行。固定 skill→agent mapping 容易复算，适合稳定团队；动态 orchestration 则需要把 asset state 与 empirical
competence state 分开：

```text
typed skill requirement + dependency graph
→ eligible agents by authorization and tool access
→ competence / cost / latency evidence by task slice
→ assign, verify, retry or escalate
→ update evidence without rewriting skill definition
```

Competence estimate 是随 model、prompt、handbook、tool 和 environment 漂移的 derived state，不是 Agent identity。
SkillOrchestra 的实验支持 taxonomy、capability routing 与 cost-aware assignment 的组合，但固定 agent pool 和
benchmark 不证明动态编排普遍优于静态 Workflow。高风险或难以独立验证的任务仍应固定 owner 和 approval。

每回合选择模型也可以先预测终态效用，而不只在当前动作风险越界后升级。一个受限分支编码当前 history，将模型 metadata 与 learned residual 合成候选表示，用离线多模型轨迹的终态分数减后续错误罚项训练共享 estimator，再按预测值选择本回合 executor。它学到的是日志条件下的 outcome proxy，不是已识别每个未选模型的反事实收益；预算耗尽仍由外部 runtime 终止。[必要 history/model 消融](https://arxiv.org/html/2604.23530v1)只支持固定候选池与两类受限任务，商用 router 的不同 pool 不作公平性能证据。轨迹采集、embedding、错误标签、模型切换和重处理 prefix 全计费，少 switch 的相关性不证明 cache 或尾延迟已优化；新模型、环境或代理失配时回固定 executor、经验证的局部升级与独立最终检查，不由预测效用取得动作授权。<!-- source-family:SF-2026-ARXIV-2604-23530 -->

按 task slice 选择能力匹配的 Agent 后，executor 也不必冻结到整个 trajectory 结束。轻量模型可先提出下一 structured tool action，再由当前参数/schema、自身生成信号、状态历史与局部风险元数据判断：低疑虑由本地继续，中间区间付出有限复核，高疑虑把必要状态和候选动作交给强模型；每次工具观测后重新选择，最后仍只提交一个 executor 的动作。这把“整个任务交给谁”细化为“当前一步由谁生成”，不把候选置信度或 MCP 注解升级为行动权限，既有 schema、authorization 与 outcome gate 保持独立。<!-- source-family:SF-2026-ARXIV-2610-07816 -->

这个分支增加 gate 数据、阈值漂移、复核样本与 handoff 成本；失败概率也不等于强模型能救回的概率。[STEPGATE v1](https://arxiv.org/html/2610.07816v1)在同一 Qwen 家族和100个脚本工具任务中支持观测后重路由的局部取舍，但与同预算 random、以及使用更高升级预算的 self-consistency 的差值均不确定，单步对照的实际升级率又不完全一致。经验拟合与小样本 ECE 不签有限风险界，风险标签不是真实危害率，减少远端 token 也不是隐私或端到端成本保证。陌生工具、状态分布漂移或 gate 收益不可靠时，固定 executor、明确人工升级或强模型路径仍合理；强模型亦须过相同执行与最终结果合同。Executor 的选择与 skill 依赖关系因此是不同平台状态。

当接手模型从设备移到云端时，判断“哪里出错、谁能接手”和“哪些状态能离开设备”要经过不同的门。固定本地执行最容易控制上送边界，却可能在失败时只能停下；直接上传完整历史能保留更多恢复线索，却会同步传播不必披露的内容。[MAI-UI 的端云对照](https://arxiv.org/html/2512.22047v1#S3.SS4)在设备模型检测到轨迹偏航时生成错误摘要，以本地任务、截图与动作历史为交接来源，再按接收模型适配输入；另设敏感状态否决，不因云端能力更强就批准移交。随机等频切换与去摘要对照只支持所测 AndroidWorld 上诊断和交接内容有用；一例敏感态未上传不证明无泄漏，少调用也不等于低延迟。具体实现仍应在上送前按[第72章最小披露的要求](../part-06-ai-infrastructure/72-security.md#最小披露从敏感字段到实际接收者的可见视图)检查实际载荷与接收方权限，接手后复核环境修订与已发动作；筛选、序列化、传输和重建上下文都要计费。若不能确认可披露或已执行状态，保留本地执行、澄清或停止，不靠生成的摘要撤回副作用。<!-- source-family:SF-2025-ARXIV-2512-22047 -->

#### 关系图帮助组合，不继承执行权限

Skill 之间也不能只靠平面 tag。`requires`、`composes-with`、`specializes` 或 `supersedes` 等 typed relation 可以
改善检索与组合，却会把 relation evidence、version、transitive permission 和 revocation 传播变成平台状态：

```text
skill artifact + immutable version
→ evidence-backed typed relations
→ composition admission and dependency lock
→ run-level resolved graph
→ evaluation, supersession or rollback
```

Relation edge 是 proposal，不自动授予被依赖 skill 的 tools、data 或 authority；每次组合仍要做 cycle、version、
permission 与 joint-evaluation 检查。SkillNet 为 search/package/relation analysis 提供了实验性证据，但其 annotations、
evaluator 和 current repository 没有冻结完整 paper-run，不能把生成的 relation graph 当成事实或安全 admission。

### Skill Lifecycle 需要 Admission 与 Runtime 两个 Gate

Skill 被写入或检索命中，只说明它成为候选能力；执行前仍要验证当前主体、参数、环境、版本和副作用预算。平台应分别管理 skill authoring / promotion 与 runtime admission，并保留调用后的 postcondition。合并两道 gate 会让历史上“看起来有用”的 procedure 在新上下文中自动获得执行权。
<!-- source-family: arxiv:2608.12851v1; semantic-body-binding: skill-lifecycle-dual-gates -->

Runtime admission 还须区分“语义上相关”与“在**当前模型、状态和任务**下确实有边际效用”。离线保留同一任务、模型、解码、环境和 evaluator，仅切换目标 Skill 的 WITH/WITHOUT 执行，才有依据估计它使正确性、成本或风险改善还是恶化；线上只消费这种已校准证据作 Load/Abstain，不要求每次都跑两条轨迹。该分支以成对执行成本换来可拒绝无益 Skill 的控制权，但仍受检索召回、样本稀疏、模型迁移、工具版本与有效性漂移约束；无证据或环境已失效时，保守不加载或回退人工验证。SkillApt 的作者实验只在冻结的 SRA 子集和另行拟合的 SpreadsheetBench 诊断上支持选择性激活；观测到的相同准确率不构成统计等价，也不证明这个轻量估计器能迁移到新模型。<!-- source-family:SF-2026-ARXIV-2609-26863 -->

多个 Skill/能力一起激活时，单项 WITH/WITHOUT 收益不能简单相加：一个能力可能补足另一项的前置条件，也可能重复占用上下文或互相干扰。集合选择应把当前任务阶段、已有激活集合、权限与 token/延迟预算放进同一个 state，估计**条件边际收益**后再提交组合；能力调用仍受各自 runtime gate 约束。CoCA 用条件 teacher 比较和学生集合策略探索这一分支，作者多模态 Agent 基准仅支持所测组合与成本设置，不证明对未见能力目录或生产环境的最优分配。组合证据不足时，回退小型人工 allowlist 与逐项验证。<!-- source-family:SF-2026-ARXIV-2609-27869 -->

#### 用真实边际收益决定采用，而不是按名称安装

Skill 发布后还需要 paired marginal-utility Gate，而不能默认“有说明就有帮助”。同一 Agent、task、model、
tool、repository/environment 与 verifier 下比较 no-skill / skill，必要时再与语义相近的 alternative skill 比较；
同时记录 correctness、token/latency、加载内容、trajectory、artifact diff 与版本兼容。No-skill run 通过只能证明
存在不用它也能成功的路径，既不证明这条路径更好，也不自动解释 skill 在哪里造成影响；归因必须定位到具体 instruction、execution step、
environment mutation 或 cost-heavy phase。

Skill的选择与呈现也可以分成两个读时producer：先用同task单skill相对no-skill的执行差额训练planner，提出有cap的任务条件集合；再让renderer读取这个集合内的相邻描述，只改对agent可见的description而保留body。它试图处理共同注入时的scope冲突，与永久改写skill或给工具授权不同。[受限SkillsInjector对照](https://arxiv.org/html/2605.29794v1#S4)支持这种set-aware分支，但单项收益不识别组合互补，task内minmax/阈值也不是跨任务校准的绝对效用；具体拒绝空集规则须另闭合，不能由归一化自动得到。teacher训练可见的trace不应在测试偷用，库制备、标签、dev与test任务的交集也要实查；prompt-only小renderer可比不改描述更差，消息数下降还未包含planner/render费用。teacher/标签制备、encoder与两模型训练、每次render和全部agent执行均计费；描述失真、组合或独立质量不合时旁路renderer、回原description与静态有界选择，不由body未变或文字更清晰签发行为保持和净加速。<!-- source-family:SF-2026-ARXIV-2605-29794 -->

负迁移至少要分开四类 failure surface：skill 与 task-required artifact 不兼容；skill 改变 cwd、dependency 或
runtime state 后在错误环境验证；mandatory procedure 把可选 implementation/verification 变成每次必做；skill body
或 lazy references 在每轮重复占用 Context。把两条路径的费用按同样的价格和核算范围分别算完，才知道技能是多花了钱还是省了钱：

```text
marginal skill cost = total_cost(with_skill) - total_cost(no_skill)
```

例如重复上下文多花 2 元，少做探索、实现与验证省了 5 元，却要为依赖和环境修复多付 4 元，差额就是多付 1 元，还没算归因与回退的额外负担。已计入调用费的 token 不再按步骤重复收费；无法折价的修复工作量、等待时间和失败风险单列。若省下的是必要验证，则先判质量门槛是否还成立。

一次 benchmark 的平均增益不能成为全局安装许可。平台应先做 task/skill compatibility 与权限 hard gate，再按
task slice canary；对 verification depth、reference loading 和 implementation pipeline 设置 risk-aware budget，并
支持运行中禁用、替换与回滚。长 checklist 在高风险、大改动或 verifier 弱时仍可能合理；小改动、强 deterministic
tests 或紧 SLO 下，应允许把它降级为 advisory，而不是让复用 guidance 获得无条件控制权。

### 从 Trajectory 到 Skill 是一次受治理的 Compilation

把成功/失败 trajectory 原样存入 catalog，最忠实却会携带偶然步骤、环境噪声和大量 Context；让模型直接总结成“最佳实践”更短，却容易抹掉适用条件和失败 provenance。平台可以把这一步视为 artifact compilation：先冻结原Skill revision，让每个分析者只读共同base与自己的trace，形成相互不可见的proposal，再合并，而不是每份经验立即改变后续分析上下文。错误分析可读取原输入/输出与ground truth，局部fix并重验；它只证明当前oracle下修好，不证明根因唯一或规则可迁移，原episode/fix证据仍作为compilation输入保留。

```text
immutable source trajectories
→ per-trace diagnostic patches
→ merge under a typed section hierarchy
→ versioned Skill directory
→ held-out task evaluation
→ admit / supersede / reject / rollback
```

Raw trace、extractor、patch、merge decision、Skill version 和 evaluation result 必须分别保存。Hierarchical merge降低重复，却可能把局部建议错误泛化；新reference与root skill新增链接应成对接纳或丢弃，不让文件存在、无重叠line或格式通过代替语义/迁移验收。[Trace2Skill的有限对照](https://arxiv.org/html/2603.25158v1)支持同base并行与局部修验分支，但较强executor不必是较强Skill author，success总结、跨user/domain和小model并行仍有反退；成对规则是其合并要求，不是已证程序事务保证。Held-out selection也会过拟合有限任务，patch/section attribution并不天然因果。轨迹、工具/GT重验、多worker分析、层merge、格式/diff检查及整skillcontext均付费；External Skill易撤销、可审计，适合快速试验；迁移、引用关系或总费用不合用途时，保留原human skill、rawtrace/较窄reference或sequential manual edit，不由同源多数批准永久替换。Derived memory和参数更新仍是不同下游分支，不能因trajectory被‘编译’就获得训练或执行authority。<!-- source-family:SF-2026-ARXIV-2603-25158 -->

一次 verified execution 也只能成为 compilation input，而不是可直接复用的权威 Skill。去实例化得到的 symbolic
policy 必须携带 applicability、输入/输出 schema、可靠性证据、revision、失效条件和 fallback；否则“技能复用”
只是把历史 prompt 和偶然路径搬到新环境。去实例化与自我练习减少重复规划，却会累积错误假设并扩大跨环境
漂移；验证不足时应回退冻结 snapshot、人工批准或重新规划，不让派生 Skill 自行提升 authority。
OmniHarness 在 ComfyUI/视觉生成任务上提供了这条分支的受限证据，不证明跨工具可移植性或长期自我练习安全。
<!-- source-family:SF-2026-ARXIV-2609-16057 -->

Source 也不一定是 trajectory；实验 notebook、incident note 与人工 SOP 往往同时包含可复算事实、专家判断和
尚待验证的建议。如果 compiler 把三者都降维成命令式 instruction，不确定判断就会静默获得执行 authority。
因此 ingestion 应先保留 epistemic status，再生成能力资产：

```text
fact / observation + evidence pointer
judgment + author / scope
suggestion + precondition / risk
→ deterministic typed compilation
→ immutable source hash and generated Skill version
→ executor evidence gate
→ admit, abstain or request review
```

Hash lineage 证明来源和产物身份，不证明建议正确；deterministic compiler 减少格式漂移，也会稳定复制上游分类
错误。Notes2Skills 的作者实验只覆盖其 notebook corpora、directive checks 与少量 downstream sessions，支持
这条 provenance/authority boundary，不证明所有研究笔记都应自动变成 Skill。高风险或证据不足时，保留为
不可执行 knowledge artifact 仍是合理终点。

Resource 和 trajectory 可以进入同一条 Skill admission 主线，但不能共享一个无类型 summarizer。网页、图像、
视频、代码与执行轨迹拥有不同的定位符、许可、时间语义和可复算证据；直接生成 Prompt 文件会丢掉 modality
boundary，也会让一次成功轨迹里的偶然步骤获得长期 authority。更完整的 ingestion contract 是：

```text
immutable resource / trace identity and provenance
→ modality-aware extraction or fault-localized candidate
→ structured Skill tuple: taxonomy, text, visual evidence, code and preconditions
→ schema, provenance, dedup, permission and smoke-test gates
→ versioned temporary pool and hierarchical retrieval
→ held-out evaluation
→ publish, supersede, reject or roll back
```

在线生成的候选必须留在 temporary pool，不能因当前任务成功就自动进入默认库。ASPIRE 支持从执行轨迹发现、
合并和验证 Skill 的实验性分支；RESOURCE2SKILL 支持 multimodal resource 到结构化 Skill 的分支。两者都没有
证明自动生成的 Skill 在新环境、权限或版本下天然安全。事实 authority 仍属于原 resource/trace，catalog 只
拥有经过版本化 Gate 的派生能力资产。

Skill 的“可更新性”还要拆成三个独立能力：updater 能否定位 first actionable fault，能否把 correction 写到负责的
section，以及 consumer 在新任务中是否真正获益。只比较修改前后文本或训练集 success，会把 updater ability、
harness revision 与 downstream benefit 混在一起：

```text
failed trajectory + responsible component identity
→ fault-localized candidate patch
→ section-level validation and regression
→ fixed-backbone consumer evaluation
→ admit / reject / rollback
```

延迟稀疏 reward、缺失工具和 shared judge 会破坏 attribution；频繁 patch 也会导致 section conflict 与长期 drift。
人工编辑在高风险、证据稀少或责任不清时继续合理。SkillAdaptor、SkillGrad 与 Harness Updating 分别提供 fault
localization、类 optimizer patch 和 benefit decomposition 的实验性证据；它们不是一条自动发布流水线，更不证明
把 Skill 称为“gradient”就拥有收敛性质。

库维护本身也可能由可训练策略承担：决策策略选择 action 与 retrieval，维护策略则选择 trajectory segmentation、skill contract 与 curation。决策产生维护数据，维护又改变决策下一轮所见的检索分布，因而 catalog 更新不能只按文本 diff 验收；要分别登记两侧训练目标、reward 与 bank 状态，并以冻结的 policy × bank 交叉测试区分 consumer 升级和库升级。这样才能发现某个 policy 只适配共同演化的库，而非把最终任务收益全归给“更好的 skill”。

双侧学习增加 rollout、库维护和回归组合成本；[受限六游戏实验](https://arxiv.org/html/2604.20987v1)只支持这种共适应分支与交叉对照的必要性，不证明共同训练普遍优于冻结库，也不把训练后 8B 与未匹配总训练预算的 frontier 对照当作等成本比较。原文 episode-end 与 skill-switch 的检索奖励叙述仍有粒度差异，不能补造统一 credit 规则。分布变化或 reward 归属不可复验时，冻结库或人工维护继续合理；可训练维护者也必须经过下面的独立 admission，而不能自行发布新 bank。<!-- source-family:SF-2026-ARXIV-2604-20987 -->

库保持冻结consumer时，还可以把整份bank作为候选，而不是逐条见错即修：从support轨迹生成、诊断ADD/REWRITE/REMOVE，随后在另一组query上，比较冻结worker取回某skill与移去它的任务收益，并同时测embedding体积和检索使用率，再从含当前库的有限候选Pareto前沿选择。这条[SkillBrew受限分支](https://arxiv.org/html/2605.29440v1#S3)把curation与consumer更新分开，却不把多目标代理签成实际任务单调改进：同一trajectory可检索多条skill，逐条leave-one-out边际会重叠、受互补作用及新库检索人口影响；使用率也不是语义coverage，embedding体积不证无冗余。保留null bank与近最高代理utility只限制这轮候选打分，不能跨轮保证全任务不退化。support/query/test、worker与检索版本、候选全集及缓存键须冻结，缓存命中不等随机环境的独立新回放；全部候选/移除回放、制备和回归均付费。代理失配、迁移退步或预算不合时，保固定人工bank、单项配对编辑及下面的独立admission，不让更丰富的bank自行发布。<!-- source-family:SF-2026-ARXIV-2605-29440 -->

当适配会修改真正的动作policy时，卡住后的检索就不再只是增加context：还可能同时改变训练集、伪动作标签器与决定何时学习的进度sensor。一个[受限闭环分支](https://arxiv.org/html/2605.14211v1#S3)让各agent保留自己的短史与关键帧记忆、共享policy；任一agent长期未见新视觉cluster便暂停全部agent，更新cluster classifier，用真实动作轨迹适配IDM，再由IDM给检索视频标伪动作、训练policy后续跑。因此分类器、IDM、检索数据和policy都要保存对应版本与采集/生成关系，不能把换过进度定义后的“新关键时刻”当作同一测量，或让视觉相关性替伪动作正确性签字。离线IDM读取未来帧不使部署policy获得未来信息，动作标签仍依赖真实交互；某些按钮从像素不可区分，也不会因监督更多而自动可识别。所测两游戏的局部对照不证明真实任务进度、终身不遗忘或开放执行安全，停全部agent还引入同步阻塞。轨迹采集、全视频索引、cluster/IDM/policy训练、暂停与回归均付费；支持或标签失准时，冻结这组共同artifact、保留旧policy/进度定义及独立真实行为验收，而不由卡住信号直接批准新policy。<!-- source-family:SF-2026-ARXIV-2605-14211 -->

Skill admission 的评估还必须拆成三层：artifact 是否覆盖任务与安全约束、Agent 是否在 trajectory 中正确采用、
最终 outcome 是否通过 verifier。高质量 instructions 可能无人使用，频繁使用也可能执行错误：

```text
candidate Skill artifact quality
→ applicability and trajectory adoption
→ executable outcome
→ scoped release / rejection / rollback
```

没有外部新 evidence 的 self-feedback 容易只是改写措辞并递归漂移；teacher/execution feedback 也必须保存来源、
环境和 verifier identity。SkillLearnBench 的作者实验支持 external feedback 在部分任务上优于纯 self-rewrite，
但其中间 LLM judges 噪声明显、任务经过人工筛选，不能证明自动 Skill 可自发布。Registry 应要求 independent
outcome、applicability slices、supersession 与 rollback；open-ended tasks 可长期保留 human-authored Skill。

#### 写作通过与重新执行通过是两次验收

Skill 的 authoring pass 与下一次 deployment success 还必须跨一条 reproduction boundary。Producer 可以用对话、
临时 workspace 和工具反馈解题，但 release 前只允许冻结后的 package 跨界；fresh executor 在恢复的初始 workspace、
fresh container 与独立 context 中重新执行，hidden grader 才对这次 output 判定。Release identity 因而要绑定 package
digest、executor model/harness、container/environment 和逐次 deployment outcome，而不是把 producer 的成功 trace
当成可复现能力。

Fresh execution 仍是 stochastic sample，不是可靠性证明；`pass@k`、best-of-search 或 mean-of-3 只能描述多次尝试的
recoverability/均值，不能写成下一次运行成功率。现有实验覆盖 86 个 tasks、两个 models，且每个 ablation arm 只有一次
evolution realization；任务 bootstrap 不包含 run-to-run search variance。样本不足、高风险 SOP 或 fresh executor 不可用时，
保留 human-curated Skill、增加重复 deployment trials 或拒绝 promotion。

<!-- source-family:SF-2026-ARXIV-2608-28638 -->

#### Skill Compiler 必须绑定 Target Profile，而不是只绑定模型名

同一 `SKILL.md` 在不同 model、harness、tool schema、dependency 与 context budget 下可能产生不同 trajectory。
平台可先构建 `(model, harness, revision, environment)` capability profile，再把 raw Skill 编译成 target-specific
variant；runtime 依据 request/profile 选择 AOT variant，或在 profile 缺失、失效时 JIT adapt/fallback：

```text
raw Skill + dependency manifest
+ target capability profile
→ compiled variant + validation evidence
→ registry keyed by target revision
→ runtime select / JIT / fallback
```

Compiler 只产生候选 artifact；held-out executable evaluation 与 policy gate 才能 admission。Profile staleness、
compiler nondeterminism、variant explosion、dependency drift、prompt injection 和 wrong-target selection 都是新增
failure modes。少量稳定 target、短 Skill 或严格可读审计优先时，直接解释 raw Skill 仍合理。

SkVM 为 target profiling、AOT/JIT compilation 和 runtime adaptation 提供 Experimental system evidence；语言
“编译”类比不意味着 deterministic semantics，也不允许从 benchmark 外推跨 harness portability。

### Self-evolution Admission 需要 Anytime-valid Acceptor

Agent 反复提出新 prompt、Skill 或 harness，并在同一 validation stream 上“测到满意为止”时，固定样本检验会因
optional stopping 累积 false commit。平台可以让 incumbent 与 candidate 成对接受相同任务，以 anytime-valid
sequential test 控制每次 adoption 的错误概率；模型只提出 candidate，acceptor 才拥有版本切换：

```text
incumbent/candidate paired outcomes
-> anytime-valid evidence process
-> accept / continue / reject
-> versioned promotion and rollback
```

它允许数据逐步到达而不破坏单次检验，却不能把 per-decision guarantee 外推成整个生命周期零错误；任务相关性、
evaluator drift、重复 candidate 与长期 alpha allocation 仍需治理。样本固定且评估次数预先确定时，普通 held-out
test 更简单。

设所有候选其实都没有改善。若每次固定检验恰有 5% 的误放概率，做十次**相互独立**的检验，见到一次通过就发布，至少误放一次的概率是 `1−0.95¹⁰≈40.1%`。复看同一批题并不独立，不能直接套这个数字。关键在于把“一次看错”换成了“任何一次看错就生效”。对事先冻结的一对版本，随时有效的检验控制的是在原假设和采样条件成立时，整个观察期间曾越过接受边界的概率；不能看完结果再改候选、接着沿用同一份证据。

一个便于核算的做法，是给**同一候选**的第 `t` 次查看预分配错误额度。若总额为 `α`，从第 1 次起依次给 `α/2、α/4、α/8、…`。只要每个事先规定的样本量上，单次检验的误放概率不超过对应额度，所有查看中至少误放一次的概率就不超过这些额度之和 `α`。因此即使一过线就停也守得住总额，不要求历次读数独立。代价是后面的门槛越来越严；这是说明如何跨查看时点控制风险的保守构造，不代表所有顺序检验都这样分配。

若事先只允许十个候选、希望整批误放概率不超过 5%，一种保守做法是每个候选最多分到 0.5%，再用并集上界把十份风险相加。这一步不要求十次决定独立，却要求每次检验在相应选取条件下仍然有效。若提案者已见过验收题，切小预算不能修复泄漏；要隔离验收数据，或取得适用于这种自适应选择的保证。

若先采用有限probe的skill编辑gate，也须重建当前baseline，而不把历史pass/fail当永恒标签：可从早先dev轨迹平衡抽失败与成功样本，先重跑现library，再比较候选增加的fixes与regressions，仅对有净收益且未增加规定回归计数的提案开放版本切换。[GRASP的有限非临床对照](https://arxiv.org/html/2605.29668v1#S4.SS6)支持这种受限编辑流程，不授统计零错误；同probe反复选候选和contrastive重写仍会适配dev，总数不增也不代表每个样本无新退化。baseline/candidate有效人口、执行error与Missing必须对齐，不能让排除失败调用替计数改善，probe又不代表全部旧能力。完整当前库重跑、所有提案/修订、选点与最终context都付费，跨工具接口或executor迁移仍可退步；数据稀少、回归支持不足或净费用不合时保固定人工库、较窄编辑与独立最终验收，需要持续统计控制时仍用上面的acceptor，不把“held-out于当前batch”误称永不复用的测试集。<!-- source-family:SF-2026-ARXIV-2605-29668 -->

## Harness、Protocol 与 Credit 都是 Platform-owned Artifact

Skill改变可复用操作知识，harness还改变模型怎样观察、调用和停止。把两者都写成一个大prompt会失去可归因的修改边界；因此控制程序、执行接口和反馈归因也要成为平台持有的版本化对象。

一份终端技能昨天能跑，今天却找不到刚创建的文件。先问上一条命令和这一条是否仍处于同一工作环境。[TMax](https://arxiv.org/html/2606.23321v1#S4)在数据核验、监督样本生成与强化学习采样中沿用基于 mini-SWE-agent 的持久 shell。它的常规评测用 Terminal-Bench 2.1 与 Lite、Podman 后端；同先前工作比较时又用 2.0 与 Daytona。题版和执行环境都变了，不能把两组分数之差单独归到训练方法。
<!-- body-source:SF-2026-ARXIV-2606-23321 -->

若把文件变化直接作为结构化观察交给模型，就连“发现文件”的难度也变了。[AOHP](https://arxiv.org/html/2606.23449v1#S7)在 Android 上让系统暴露文件操作结果，并用受控引用代替直接呈现敏感明文。作者用同一 OpenClaw 比较普通界面与增加系统接口的环境，按检查点给部分分。可见进度提高不等于整项任务完成，更不能据此认定所有跨应用传递都获授权。平台还得逐次核对实际执行和交还模型的内容。<!-- body-source:SF-2026-ARXIV-2606-23449 -->


<!-- semantic-body-binding:SF-2026-ARXIV-2606-17454:start -->
Agent harness 必须把 model intent、实际 tool payload、environment result 与回送 context 做成双向可观测接口，避免 silent parsing/edit/truncation 形成 intent–execution gap。

例如，模型提议改某个文件，adapter却解析成另一条路径；或者工具返回完整失败信息，回送context却只留下截断的成功片段。只看对话会把接口错误归给推理能力，只看工具调用又看不到模型后来依据什么继续。平台应以同一call/attempt关联提案、解析后参数、真实回执和模型实际可见结果，再分别定位解释、执行或展示环节；这是一项接口设计要求，不宣称仅记录这些字段就能证明结果正确。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-17454:end -->

<!-- semantic-body-binding:SF-PROTOCOL-DRIVEN-DEVELOPMENT-GOVERNING-GENERATED-SOFTWARE-THROUGH-INVARIA:start -->
生成代码若只是最终文本，reviewer 无法知道哪些 invariant 在演化中持续成立。Protocol-driven 分支把允许的 state
transition、test/evidence obligation 与 release rule 版本化，代码只是其一个 materialization。平台拥有 protocol 和
receipt，Agent 只能提议 mutation。它以更强可审计性换取协议维护和不完备规格；探索性原型仍可先 code-first，但进入
持久系统前必须补齐可执行 contract。
<!-- semantic-body-binding:SF-PROTOCOL-DRIVEN-DEVELOPMENT-GOVERNING-GENERATED-SOFTWARE-THROUGH-INVARIA:end -->

<!-- semantic-body-binding:SF-AI-HARNESS-ENGINEERING-A-RUNTIME-SUBSTRATE-FOR-FOUNDATION-MODEL-SOFTWARE:start -->
同一模型在不同 file view、tool schema、feedback loop 和 completion proof 下会形成不同工程能力，因此 harness 不是
外围脚本，而是 versioned runtime substrate。Run identity 要绑定 observation policy、action adapter、environment、
feedback 与 done verifier；模型升级和 harness 升级必须分开归因。更强 harness 会扩大权限和隐性状态，失败时应回退
最小工具集与可执行测试。案例只证明 system-level contribution，不能把模型能力与 harness 能力互换命名。
<!-- semantic-body-binding:SF-AI-HARNESS-ENGINEERING-A-RUNTIME-SUBSTRATE-FOR-FOUNDATION-MODEL-SOFTWARE:end -->

还可把跨任务复用的“何时及怎样修改 harness”与修改本身分成两份资产：离线用无 evolver、普通 evolver 和只在训练时取得特权 verifier 的 evolver 比较整条 run，提炼 act、hold 与 avoid 候选；部署冻结这份指导，只允许依据当前轨迹作 task-local edit。新任务重新从 seed harness 起步，当前任务接受 edit 后则保留同一环境与已积累进度，不重启来抹掉失败；guidance 的复用权限不自动成为前一任务 prompt、hook 或 tool 修改跨任务继承的权限。[Meta² 的受限对照](https://arxiv.org/html/2611.05139v1#S3)支持这项分离，但独立轨迹的终局差额不是单次 edit 的因果信用，特权训练资料及其泄漏审计也不能变成测试时可见证据。

Edit 生效、harness 可加载和环境副作用可恢复仍须分别验收：原公开接口中的 probe 能执行程序，新增 tool/middleware 也不只是只读观察；加载失败回滚不证明已经发生的外部 effect 被撤销。应保存 guidance/seed/逐次 harness 版本、读写与执行权限、checkpoint evidence、验证/回滚范围和终局独立结果，超出原任务授权的通道须另获批准。有限软件任务中，跨任务保留所有 edit 反而退步，过密 checkpoint 也更贵且未更好；这不否定经独立验证的可复用更新，更不认证所有指导都有效。全部离线多条件轨迹/特权审计、指导构建、checkpoint 调用、sandbox/tool 验证与独立回归均计费；支持、权限或质量—总费不合时，保 frozen seed、KEEP 或人工 owner review，不让自演化名称、一次通过或可摊销费用批准自动扩大权限。<!-- source-family:SF-2026-ARXIV-2611-05139 -->

<!-- semantic-body-binding:SF-CANTANTE-OPTIMIZING-AGENTIC-SYSTEMS-VIA-CONTRASTIVE-CREDIT-ATTRIBUTION:start -->
系统级 reward 无法直接说明哪个 Agent、prompt 或 tool policy 应更新。对同一 query 比较多个 joint configuration，
可生成 contrastive per-component credit proposal；但 attribution owner 必须保存配置差异和共同环境，训练或发布 Gate
再决定是否消费。收益是减少盲目整体搜索，代价是组合 rollout 成本、interaction confounding 与错误归因。强耦合任务
或样本不足时，保留 system-level ablation 和人工 owner review。
<!-- semantic-body-binding:SF-CANTANTE-OPTIMIZING-AGENTIC-SYSTEMS-VIA-CONTRASTIVE-CREDIT-ATTRIBUTION:end -->

### 系统级 Reward 必须拆成可验证的组件 Credit

只把同一个终局分数广播给所有 Agent，结构简单，却无法区分哪个 prompt、role 或连接真正改变结果，也会让无效组件随整体偶然成功被强化。平台可以在同一 query 上比较多个 joint configuration，用对照 rollout 生成 per-agent credit proposal，再交给局部 optimizer 更新对应 artifact；system evaluator 仍拥有最终 outcome，attributor 不能自证归因正确。这样 topology、组件版本和 reward lineage 都成为可回放实验状态。

对照归因需要更多 rollout，仍受交互效应、估计偏差和 evaluator 质量限制；在拓扑本身错误时，prompt-level 优化空间也可能很小。环境不可复现、预算不足或 credit 与 held-out outcome 不一致时，应冻结组件、回退全局调参或人工结构修改。exact-v1 的 benchmark 与所报增益只支持作者设置，不证明归因具有因果完备性或生产成本更低。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-13295 -->

配置搜索还可把局部可调对象与全局组合分别建模：先从现有agent发现prompt、tool、model和连续参数，局部由语言模型提出mutation/crossover，便宜静态/模型检查淘汰部分候选，再让Bayesian组合搜索消费昂贵benchmark fitness。[Artemis的有限路径](https://arxiv.org/html/2512.09108v1#S3)描述的是候选生产和筛选分工，语义检查不证明所有改动有效，fitness也不拥有独立release权。应绑定发现范围、对象/依赖版本、全部候选和筛选失败、搜索集与最终持出环境；反复使用同benchmark选优不能成为泛化证书。四种agent协议不同、无统一同预算组件消融，部分准确率下降/项目反退与样本口径冲突限制把收益唯一归耦合搜索；局部API账也不等本地计算免费。全部发现、cheap筛、所有执行/选参、API与独立正常功能/副作用回归均计费；验证支持、总费或权限不合时，保冻结配置、普通单参数/人工搜索和已有release gate，不由自然语言目标或更高开发分批准全局最优、无损及自动部署。<!-- source-family:SF-2025-ARXIV-2512-09108 -->

### Model 与 data-generating harness 是共同演进的配对 artifact

Agent 能力不仅由 weights 决定，也由生成任务、环境状态、tool feedback 和评分证据的 harness 塑造。只优化模型可能过拟合旧 harness，只升级 harness 又会让既有 checkpoint 失去可比性。平台应把 model revision 与 harness revision 成对注册，交替优化时保留 cross-product regression：新模型跑旧/新 harness，旧模型也跑新 harness。

做一个四格回归。假设在相同的 100 项任务上，旧模型配旧、新两套 harness 分别完成 70、78 项，新模型分别完成 68、83 项。只比较两套整机，看到的是多完成了 13 项；在旧 harness 上单换模型却少完成 2 项，在新 harness 上单换模型则多完成 5 项。两条差值相差 7 项，说明模型替换的收益依赖运行条件。若发布后只回滚 harness，系统会落到 68 项的组合，不会自动回到 70 项。这就是为什么回滚清单还要指明经过验证的配对版本。

联合演进扩大探索空间，却增加版本组合和 benchmark overfitting。有限实验不证明某种 co-evolution schedule 最优；生产 release 仍需冻结独立 holdout/environment，无法解释回归时回退上一对已验证 artifact。

<!-- source-family:SF-2026-ARXIV-2607-22688 -->

不只共同升级一对model/harness，也可在训练时显式分配harness人口：把prompt、工具接口、observation、context和workflow拆成可版本化因素，选低阶组合平衡的小集合，再让同task在近邻配置下依次获得训练机会。这里的平衡只覆盖选定因素与pair，不认证高阶交互、信息等价或未见外部harness；context压缩和工具变体仍可改变条件与费用，rollout/group身份不能跨配置混作独立同分布样本。有限matched-repeat与同规模随机集合对照支持组织方式的重要性，更多配置也未必更好；variant生成、全部训练、摘要/工具和独立多配置回归均计费。迁移、baseharness质量或净预算不合时，保留固定harness与已验model/harnesspair，不由配置数或平均分批准通用鲁棒性。 [受限机制与证据](https://arxiv.org/html/2610.29458v1)。<!-- source-family:SF-2026-ARXIV-2610-29458 -->

平衡曝光于固定配置之外，还可把 harness 人口用于有条件的训练救援，而不在每道题上均匀混用：先以当前共享 policy 在 base harness 下采完整一组；只在全部失败时，才从固定 sibling pool 中选择互补变体，由同一 policy 从任务初始状态各作一次新尝试，用新组替换原全失败组。[Harness-S 的受限分支](https://arxiv.org/html/2611.04277v1#S3.SS3)保持训练期间 harness 实现不变，随 policy checkpoint 刷新基于配对 validation 的行为 profile 和路由证据。这里不是接续某条失败轨迹、把旧失败重标成功或让全部变体投票作真值；训练样本必须保各自生成时的 harness/context，只把 policy 实际采样 token 算作动作，不将注入指令和工具返回冒充 policy 行为。有限组全错也只是在当前条件下没有采到成功，不能永久判题不可学。

验收要让同一训练后 checkpoint 回到原 base harness，再单独比较推理前选一个变体的附加收益，才能分开参数中保留的行为与当次执行支持；更多非零奖励组、行为标签或执行后得到的 pool 联合覆盖，都不是独立真值、唯一迁移因果或部署可用 oracle。Profile 会随 policy 漂移，外部 harness 上仍可绝对退步；相同 executor rollout 数也不免多模型路由、校准和演化费用。原全失败尝试、全部 sibling 搜索/验证、被保留和丢弃的执行、profile 重锚、policy 更新及独立新配置回归都应计费，等训练步数不等总预算。支持、权限或质量—费用失配时，保固定 base、普通训练与已验 model–harness 配对；辅助执行成功不授扩大工具权限，也不能替真实结果和 release gate 签字。<!-- source-family:SF-2026-ARXIV-2611-04277 -->

靠增加参数获得通用能力，在交互 horizon 短且工具面有限时曾经有效。长程 Agent 的瓶颈转为知识—动作轨迹、领域路由 teacher 与 on-policy distillation，平台需持有 atomic ability graph、horizon budget、teacher route 和失败轨迹。收益是小模型以更长执行链覆盖任务，代价是工具成本、错误累积与训练基础设施复杂度。35B 结果不证明参数规模不再重要；预算或校验不足时缩短 horizon 并转交强模型或人工。

<!-- june30-body:end -->

### Harness Controller 是版本化策略，不是模型的隐式习惯

冻结模型并把 context assembly、tool routing、verification 与 reward decomposition 交给外部 controller，可以在不改 weights 的情况下适配领域；这条路径在 domain 相对稳定、控制变量可观察时比反复微调 backbone 更容易回滚。平台应把 controller policy、dataset lineage、model/provider、tool schema、reward/evaluator 与成本预算登记为配对 artifact，并让 policy engine 对每次 proposed action 重新执行授权；执行结果只有携带 effect receipt 才能成为下一轮训练或发布证据。

可训练 harness 把能力转移到可替换控制面，也引入在线探索、reward misspecification、provider drift 与 controller/model 版本耦合。训练分布、授权范围或成本上限不满足时，应停用 adaptive controller，回退到已验证的静态 context/tool workflow；高风险 effect 继续要求人工或确定性 policy gate。exact-v1 只覆盖三个 domain 与两个 provider，不能证明 controller 跨组织迁移、在线探索安全或任意 reward decomposition 有效。

<!-- source-family:SF-2026-ARXIV-2607-25415 -->

面对持续变化的任务，还可把“构造可选harness”与“当前任务选用哪版”分成两个状态：演化器保留跨轮经验、测试与多个带lineage的prompt/skill/tool分支，solver只读取当时可用分支，由router按当前任务选择，不把最新一版无条件覆盖所有旧路径。[受限harness-tree实现](https://arxiv.org/html/2606.01770v1#S3)将演化workspace与求解workspace分开，延迟outcome只在真正揭示后交回演化器；分支metadata、任务上下文和可见反馈须随版本保存。选择某分支的信心不是结果正确概率，配置了main fallback也不说明实际会使用它。

验证这条分支时，应分别测分支集合提供的有限headroom、router实际捕获多少，以及演化和求解的全部费用；事后让每题跑完所有branch再取最好，只是诊断参照，不是线上可用oracle。该实现的有限replay中，某任务流的路由仍弱于固定main，较完整系统也未处处优于只做演化；局部收益不能由不同variant拼成普遍胜出。新增经验、分支驻留、路由读取、全部演化/测试与人工介入都付费，只有solver tokens或逐任务耗时和不代表总成本/并发时延。分支支持、反馈时间或质量预算失配时，保留已验静态harness、固定main与独立release/权限门，不由更大的树或一次路由高分批准发布。<!-- source-family:SF-2026-ARXIV-2606-01770 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-24539:start -->
只用最终 reward 搜索 harness，在环境便宜、反馈密集时实现简单；反馈稀疏后，搜索器知道“这版更差”，却不知道应该修改 context、tool binding 还是 state transition。Demonstration-guided evolution 把成功或失败轨迹作为 edit-localization evidence，让控制器先定位 harness program 中与行为相关的区域，再提出受限修改；demonstration 只提供诊断线索，release owner 仍以 paired evaluation 决定是否提交。

这提高稀疏反馈下的可诊断性，却引入示范偏差、trajectory 隐私与额外审计成本。示范覆盖错误时，局部化会稳定地修改错误位置；单一 seed 或同源 evaluator 还可能制造虚假改进。因此 model、harness、demonstration set、seed 和 evaluator 必须共同版本化，并在固定种子 paired gate、独立 holdout 与成本预算下比较；任一 gate 失败时回退人工 harness 或上一版不变基线。现有证据只覆盖论文披露的两个环境、信息制度与限制，不证明 demonstration-guided search 可安全用于高风险生产动作。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-24539:end -->
<!-- source-family:SF-2026-ARXIV-2605-24539 -->

#### Context Assembly 的 Selection Probability 不是 Outcome Confidence

外部 controller 可以把 prompt style、tool/retrieval、memory、planning、verification 与 step budget 组成有限、版本化的 context configuration，并依据 task 与 history 选择 \(C_t\)，同时保持模型参数 \(\theta\) 冻结。与把这些选择藏在 prompt 惯例里相比，这使 context assembly 成为可审计、可替换和可回滚的 control action；但配置空间一旦扩大，在线 controller 会进入高样本复杂度的探索问题，短期 reward 上升不能自动证明策略稳定。

更重要的是，controller 选择某配置的 softmax probability 只描述 action distribution，不是该次任务成功或 evidence 充分的概率。在大量配置尚未充分区分时，最高 action probability 会受候选数归一化而接近 (1/M)，即使任务成功率并不低；用它触发人工升级会把几乎所有 episode 都误判为低置信。平台必须另设在 held-out episodes 上校准的 outcome/evidence sensor，并让风险策略消费该信号，而不是消费 selection probability。

这条分离增加 calibration 数据、漂移监测和双信号维护成本。outcome sensor 未校准、配置空间欠采样或部署 slice 改变时，应回退到已验证的静态 context/tool workflow 与人工升级。`arXiv:2607.25408v1` 的 729 个配置、单一 tool-use domain、Qwen2.5-7B 和 240 episodes 只证明原始 selection softmax 与成功率在该欠采样设置中严重失配；论文未验证提出的 temperature scaling 或 value-margin 修复，也未证明经验稳定性或跨模型迁移。

<!-- source-family:SF-2026-ARXIV-2607-25408 -->

### 自适应 Harness 只能提交保持成功约束的干预

按固定 workflow 执行最容易复现，却无法利用当前长程 trajectory 暴露的瓶颈；直接让 controller 频繁改写 orchestration 又会把短期 reward 波动变成控制面震荡。较稳健的分支是把每次调整保留为 intervention proposal，估计它相对当前 workflow 的 counterfactual advantage，只有超过预设 margin、未突破成本预算，并通过 success-preserving constraint 时才由外部 release owner 提交。

这种 gate 把“看起来更高效”与“允许替换当前路径”分开，但反事实估计会受环境漂移、未观测 confounder 与稀疏成功样本影响；置信区间过宽可能冻结真正有益的变化，过窄则放行退化。平台应保留 shadow/canary、旧策略 checkpoint 与即时 rollback；估计不稳、任务高风险或样本不足时继续使用静态 workflow。exact-v1 的长程任务结果不构成无偏因果证明，也不允许 learned controller 自授发布权。

<!-- source-family:SF-2026-ARXIV-2607-25825 -->

失败规则上线前，还应把“适用什么任务”“在哪个失败状态触发”“是否改变目标过程”“最终 outcome 是否改善”分开冻结和计数。Eligibility 可依 task description 注册，runtime gate 再检查实际 history，并限制否决/提示次数和 release 条件；最终 verifier 独立判断交付。以相同触发时点的 sham 提醒作对照，才更接近区分规则内容与仅仅打断执行的效果；看到 agent 遵守 procedure 不等于原缺能力被补齐，更不等于取得发布授权。

[FIRE 的受限五臂对照](https://arxiv.org/html/2609.26048v1)保留 eligible 与 silent 任务的不同分母，silent baseline 更容易，不能把交互当完整因果分解；deny 的 sham 也没有相同否决权限，主要差额的统计不确定性仍在。目标行为分析排除特定任务、执行了目标行为仍可能不通过，说明 procedural slip 与 capability deficit 须分别诊断。注册专家时间、更广触发的成本、provider drift 和缺失任务增加验收负担；规则不适用、收益未稳定或风险高时保留静态 workflow、独立 outcome gate 与人工确认，不从局部失败修复推通用可靠性。<!-- source-family:SF-2026-ARXIV-2609-26048 -->

## Feedback 与演化

### Skill Lifecycle 从人工文件演进为受验证的 Policy

人工维护固定 Skill 文件，在高风险 SOP、变化慢且规模小的目录中最可靠；trajectory 数量增大后，发现、抽取、演进与压缩也成为 policy。Platform owner 可以让 lifecycle policy 从执行轨迹提取候选 Skill，并以 verifier reward 决定 admission、evolution 和 compaction；真正执行仍需权限与 sandbox gate。收益是降低维护成本，代价是 verifier bias、skill drift 与难追踪的压缩损失；证据不足时必须保留人工 curated set。exact-v1 只支持 CODESKILL 的 EnvBench/SWE/Terminal 条件与 frozen agent/verifier，不证明开放环境安全。<!-- source-family:SF-2026-ARXIV-2605-25430 -->

### Skill Drift 应检测角色契约，而不是任意变化

对 dependency version、网页值或 API response 的任何变化报警，容易产生大量与 skill 行为无关的噪声；完全依赖执行失败又会发现得太晚。平台可以从 skill 文档和测试中提取 executable environment contract，只监控承担角色的假设，例如 endpoint schema、参数语义、permission、artifact identity 与成功谓词。值变化只有在违反这些 role-bearing assumptions 时才阻止 admission 或触发 revalidation。

契约级监控减少无关告警，却把 contract extractor、probe 和 live-condition source 变成新的可信组件；文档遗漏或角色抽取错误会造成漏报。无法建立可靠契约时，应保留 pinned dependency、canary execution、人工 review 与失败后回滚，而不能因为版本字符串未变就宣称 skill 可用。[受限证据：arXiv:2605.10990v1]

<!-- source-family:SF-2026-ARXIV-2605-10990 -->

### Skill Library 的生命周期必须包含 Drift Retirement

在这里，“退役”不是因为文件旧，也不是因为当前模型偶然不再依赖它。先识别承担任务义务的假设是否失效，再分别验证能力收益与权限约束是否仍需保留。

只累积成功 trajectory 在环境稳定时能快速扩库；工具、policy 与任务变化后，旧 skill 会成为隐性兼容债。平台需记录来源、适用条件、依赖 revision、复验结果与退役状态，让 lifecycle owner 决定 promote、revalidate、quarantine 或 delete。收益是避免陈旧技能被静默复用，代价是持续评测与覆盖缺口；无可复验 artifact 时应回退基础 workflow。<!-- source-family:SF-2026-ARXIV-2605-19576 --> exact-v1 §3–5 支持生命周期机制，§6–7 的 drift 结果不证明其库可跨环境自动演化。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-24785:start -->
静态 skill catalog 在任务与工具稳定时最易审计；在线复用开始跨任务积累后，仅记录“成功过”会让错误 skill 以 cache 命中形式被放大。平台需要把每个 skill 视为可升降级的 versioned state，同时记录 success、steps、tokens、cache reuse、适用 slice 和最近复验；lifecycle controller 可以提议 promote、demote 或 blacklist，但执行权仍受发布 gate 和版本 pinning 约束。

在线蒸馏减少重复规划与多模态处理成本，却会支付探索、评估污染和错误复用的风险，平均成功率也可能掩盖 token/step 成本或少数 slice 回归。独立 canary、held-out task 或 provenance 不完整时，不应自动 promotion；出现 drift、成本反弹或失败聚类时，应 demote/blacklist 并回退无技能单次执行。现有证据只支持论文披露的 cost decomposition、框架、实验和残余失败，不证明任意在线 skill library 都能安全自演化。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-24785:end -->
<!-- source-family:SF-2026-ARXIV-2605-24785 -->

不过，任务上一次 WITH/WITHOUT 的增益接近零，不能单独批准 Skill 退役：模型可能早已会做，也可能两边都不会。退役的 utility 证书应改问当前模型在多个新任务上，不给 Skill 时是否已稳定达到所需能力；还要确认这些探针确实需要该 Skill 的信息。[Beyond Gain的有限审计](https://arxiv.org/html/2610.32322v1)以其他模型在同一探针上确实因 Skill 受益作为资格见证；它只排除部分无效探针，不证明所有条款都必要，也不把其他模型的会做转移给当前模型。没有见证就保留且不给退役结论；WITH/WITHOUT 都低则标记能力或 Skill 待修，而不是因低 gain 删除。结论绑定 model revision、任务分布和库版本，宜先 soft-retire 并允许恢复。新的独立任务、成对执行与 judge 审计都有成本，重复同一任务不替代探针多样性；作者小规模运行退役实验未检出质量损失，但置信区间仍容许损害，自评 judge 与难度筛选也限制外推，不能签零损失或跨模型通用退役规则。
<!-- source-family:SF-2026-ARXIV-2610-32322 -->

Skill 退役还要把“删后能完成授权任务”与“删后仍守住权限边界”做成两张独立证书。只在合法任务上测 utility，会把从未变化过的 principal、permission 或物理状态条件误认为冗余；应固定请求的 action/effect，仅翻转授权或状态 predicate，分别核查 proposal、sink decision 与真实 effect，才有依据在**所测状态和完整中介的 sink**内有条件批准退役。匹配反事实审计提高测试与环境建模成本；未测谓词、旁路或更长观察窗都不能由这张证书覆盖，前置条件无法完整枚举时应保留旧条款或在 effect-time 强制拒绝。作者 12 个受限 bundle、四种模型配置显示多数 procedure 可以大幅裁剪而仍通过授权任务，却暴露 protected effect；单条只读 camera 路径也不证明真实物理安全。<!-- source-family:SF-2026-ARXIV-2609-29543 -->

### Skill Library 是需要双时间尺度维护的软件资产

把 skill 当静态文本集合，在规模小且依赖稳定时足够；长期复用后会积累重复、失效前置条件、依赖冲突和局部修补。平台应分开 task-time 与 library-time：前者按 typed precondition、dependency 和 compatibility 组装计划并插入 validator/adapter，后者读取执行 trace 与 health signal，只提出 merge、repair、retire 等版本化维护动作，经回归和 promotion gate 后更新共享库。正在执行的 run 继续绑定旧 revision，不能被后台维护原地改变。

图和规则维护降低部分在线 LLM 调用，却增加 schema、风险传播误判和与 Agent 自修复机制冲突；作者实验也显示收益依赖使用方式，而非所有 planner 都改善。技能少、变化慢或没有可靠回归集时，人工维护和固定版本更稳妥。exact-v1 的 ALFWorld 结果不能证明跨领域生产收益、规则近零调用等于总成本更低，或维护动作天然安全。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-13716 -->

### Skill 既有能力供应链，也有版本维护债务

云端强模型可以把能力蒸馏成可在本地小模型执行的 skill，以减少原始数据上送和在线依赖；它交换的是能力差距、残余泄漏、schema 兼容和本地验证成本。Skill artifact 必须绑定 teacher/model、输入披露策略、适用任务、评测证据与撤销条件，不能把“数据没有原样上传”写成隐私保证。

跨用户演进时，这一边界还要求把 private episode 与 shared skill revision 分开。Client 在本地 trajectory 上形成的候选改进，应先压缩为带 base version、适用条件、变更范围与 validation receipt 的 semantic patch；server 只能聚合已通过隐私和冲突检查的 patch，产生 shared evolution plan，各 client 再按本地 policy、personalized library 与回归结果决定是否 commit。raw trajectory、local memory 和用户数据仍由 client 持有，patch 没有自动获得共享执行权。

这减少原始交互上送并允许个性化 skill library，却不构成 formal privacy：semantic diff 仍可能泄漏行为或数据，恶意 client 也能投毒共享计划。平台必须保留 patch provenance、secure aggregation/访问边界、cross-client conflict canary、per-client rollback 和“不参与 federation”的本地路径；无法证明 patch 安全、重构攻击超过阈值或客户端 contract 不兼容时，应拒绝 shared commit，回退本地人工维护或发布者签名的固定 skill。`arXiv:2606.03143v1` 只在其模型、CLI、模拟 client、server LLM 与 PII/reconstruction audit 范围内支持该机制，不证明生产隐私或恶意 patch 鲁棒性。

<!-- semantic-body-binding:SF-FEDERATEDSKILL -->

Repository 或 API 演进后，旧 skill 还可能在没有报错的情况下过期。维护流程应把 release diff 转为 bounded update task，同时检查删除失效指导与保留仍有效约束两类对立错误：

```text
source/version provenance + skill contract
→ upstream release or policy change
→ impact analysis and patch
→ regression / over-edit check
→ publish new generation, expire old generation
```

自动维护能降低规模成本，却不能替代 authoritative changelog、artifact diff 和 executable regression。低频、高风险或缺少测试 oracle 的 skill 仍应人工审阅或直接调用原始工具文档。

隐藏 skill 文件并不等于隐藏了 procedure。Agent 的 action sequence、参数选择、失败恢复与中间观察会形成可重复的行为 signature；外部观察者即使拿不到 proprietary artifact，也可能从 matched trajectories 推断并合成近似能力。平台因此要把 trajectory 当作可分级的能力侧信道：按受众和用途决定字段、精度与留存期，对敏感 procedure 做 redaction/aggregation，限制 probe budget，并把发布日志与 skill revision 绑定。

减少轨迹细节会削弱调试、评估和事故取证，保留完整轨迹则扩大可复制面；这不是“一律不记录”的选择。内部受控环境可保留加密原始 trace，并向低权限观察者发布最小 receipt；无法证明 redaction 不泄漏时，限制访问而不是声称 skill 已保密。公开实验只说明五类受测场景中程序知识可从 benign trajectories 泄漏，不证明任意 skill 可完整重建或现实攻击率。

<!-- source-family:SF-2026-ARXIV-2607-25560 -->

平台闭环：

```text
run trajectory + outcome
→ attribution and evaluation
→ prompt/context/memory/workflow/model change
→ offline replay and adversarial tests
→ governed rollout
→ new evidence
```

不应把成功/失败 trajectory 直接自动写入 global memory 或训练集。需要 provenance、privacy、quality review、dedup 和 dataset version。

人的修正也不能直接当作待修复的产品错误。一个最终值与 Agent 预测不同，可能来自抽取或映射失败、尚未支持的行为，也可能只是操作者偏好、上游沿用值或正常工作流噪声。平台应先保存源材料、带引用的中间字段、提交结果和人的改动，把差异变成可审阅的记录；在这种批量反馈自动转任务的路径中，只有经复核、聚合成重复且可行动的问题，才生成带代表输入、期望输出和成功条件的有界工程任务。这样把“收集反馈”与“准许修改”分开，代价是专家复核和证据管线，而不是把任何 correction 都放大成自动改代码的触发器。

改进任务的环境还要分开可写的产品表面与只读的生产原证据：Agent 可以检查 trace、schema、mapper 和 grader，在隔离工作区提出局部修改，并运行目标评价与较宽的回归；它不能为了通过检查改写原始案例，也不因此取得发布权。证据含糊或无法安全自动处理时，回交产品团队；架构取舍、上线和最终业务审批仍由对应人类 owner 承担。OpenAI 与 Thrive 的 Tax AI 案例支持这种受限产品层的工程闭环，但其季内任务构成在变化且没有可比的无闭环对照，不能把观察到的完成率增长归因于某一个组件，更不能推成任意 Agent 能安全自主改进。<!-- source-family:SF-2026-OPENAI-TAX-AI-LOOP -->

平台可以把 adaptation 分成两个时间尺度：外部 skill 从失败 evidence 派生，审核后快速生效且易回滚；
只有 skill 生效后的新 generation 才进入参数更新 buffer，训练在受控窗口执行并以新 checkpoint canary。

```text
failed episode
→ versioned external skill
→ generation boundary / buffer reset
→ post-skill evidence
→ scheduled parameter update
→ canary and rollback
```

这减少用旧 policy 数据训练新 policy 的污染，却没有自动解决 consent、cross-tenant mixing、错误 evaluator、
skill conflict、partial update 与 delete-from-weights。高风险系统可长期停留在外部 skill，不必单向演进到
权重更新；离线 curated training 在数据治理和复现优先时仍成立。

### Self-evolution 把候选变成供应链 Revision

当 Agent 只调整 prompt 或受限配置时，candidate 的 blast radius 小，可走快速 canary；进入 source-level rewriting 后，它能改变控制流、权限和依赖，必须被视为新的 executable supply-chain revision。Production failure batch 只产生 change proposal，ephemeral replay、user consent、security scan 与 health probe 共同形成 promotion evidence，独立 release controller 拥有 commit/rollback。

源码级演化提高表达力，却放大供应链攻击、验证集过拟合和不可逆状态迁移；无法完整 replay 或回滚时，应限制在 prompt/config fast path。arXiv:2605.22794v1 的系统与实验只支持作者 self-evolving agent 设置，不证明自动源码修改可在开放生产环境安全自治。

<!-- source-family:SF-2026-ARXIV-2605-22794 -->

源码 proposal 的表达力也可以先在执行接口处收窄，而不只在生成 prompt 中要求“高效且安全”。例如让候选只实现 Value(state,item) 的标量、Rank 的排序分数，或在固定数量 FIFO/LRU queue 与有限 ghost state 之间选择 transition；state 的收集、合法操作及执行由固定 scaffolding 持有。这样 LLM 搜索的是受限策略函数，不是任意替换整个执行系统；接口签名与 primitive 集合决定能表达什么、哪些成本仍由平台承担，生成出的代码也不因此获得 promotion 权限。

受限接口仍不是完整复杂度或安全证明：同一 score 可由每轮全排序、采样排序或优先队列维护实现，后者每次访问仍可能支付 O(log N)；有限 queue 限制也不能消除整条 policy 的维护、观测与失败成本。搜索使用的 trace、候选数和生成 API 预算应与执行维护分账，包含搜索 trace 的事后评价不等独立 held-out 迁移；NUMA 模拟的 tiering 收益也不直接认证真实 CXL 或 LLM inference。phase shift 或新状态接口出现后，应重新验证固定 scaffolding 与策略切片，必要时回退原手工 policy，而不是让较小生成空间自行授予可靠性。<!-- source-family:SF-2026-ARXIV-2512-25065 -->

### 双 Timescale：Prompt Fast Path 与 Control-logic Slow Path

所有改动走同一发布节奏，在能力简单时易治理；随着 self-evolution 同时触及语言策略和控制逻辑，低风险 prompt 调整不应与高风险代码改写共享 gate。平台可以先让 prompt/config 在受限 replay 中快速迭代，只有收益饱和且失败簇指向控制逻辑时，才允许 slow path 产生代码 revision，并用独立 held-out replay 晋级。

双 timescale 降低平均 blast radius，却引入阶段切换、验证集过拟合和 rollback debt；若两类改动不可分离，应合并到慢路径而不是假装风险低。arXiv:2605.23019v1 只支持论文所述 agent-evolution 流程与实验，不证明该分层在所有任务上达到最优迭代速度。

<!-- source-family:SF-2026-ARXIV-2605-23019 -->

### Self-evolution 必须按 Capability Vector 发布，而不是按新任务分数发布

单次优化只比较更新前后的目标任务，在任务分布稳定、能力维度少时足够直观；Agent 开始同时修改 workflow、skill、model 与 memory 后，新任务上的提升可能伴随旧能力静默退化。平台不能把“self-evolution 完成”定义为最后一个 snapshot 分数更高，而要把每次变化物化为带 parent、channel、training/evidence input 和回滚点的候选 capability revision。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-09315:start -->
<!-- source-family:SF-DO-SELF-EVOLVING-AGENTS-FORGET-CAPABILITY-DEGRADATION-AND-PRESERVATION-I -->
Promotion Gate 应冻结一组 capability vector：新目标任务、历史核心任务、关键安全约束、成本和 failure slices。候选 revision 先证明目标增益，再通过 preservation replay；只有两者都满足策略才替换 active revision。任一 channel 的 owner 不完整、旧任务 evidence 丢失或回归超阈值时，平台保留旧 snapshot、缩小更新范围或按 channel 回滚。这个合同用存储、回放计算和更慢的发布速度换取非单调退化的可见性；探索性 workspace 可以允许未经 promotion 的分支，但不能把它升级为共享 capability。[受限证据：arXiv:2605.09315v1]

这不是要求能力永远单调，也不证明固定 replay suite 覆盖未来任务。它只把“获得新能力”和“保留旧能力”分成两个可追责证据对象，使不可避免的 trade-off 由 policy 明确接受，而不是被最终平均分隐藏。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-09315:end -->

### Self-modification 只有在 Recovery 可表达且可验证时才允许提交

Agent 修改自身规则、skill 或 workflow 前，不仅要保存旧状态，还要证明恢复操作能够精确指向被改对象、具有明确 witness semantics，并能由独立 verifier 检查。若 mutation 的 inverse 无法在恢复语言中表达，或执行后状态无法可靠 grounding，系统应拒绝提交而不是寄希望于自然语言“撤销”。这种保守 gate 会限制自我优化速度，却把不可逆漂移变成显式设计选择。
<!-- source-family: arxiv:2608.28363v1; semantic-body-binding: verifiable-self-modification-recovery -->

## 何时不需要 Agent

若任务有稳定输入输出、确定流程和可编程规则，普通 service/workflow 更便宜、更可预测。Agent 适合需求模糊、环境动态、需要语言解释或开放工具选择的节点。

平台成熟度的一部分，是能拒绝不必要的 autonomy，把模型限制在它真正增加价值的边界。

## 本章在知识树中的位置：全书知识树收束

```text
Part I   stable AI System problem map
Part II  token-to-output model mechanism
Part III multimodal representation, generation, world state and action
Part IV data-to-capability production
Part V  model-to-online capability delivery
Part VI   shared platform and governance
Part VII  context-to-action runtime loop
```

AI System 的最终对象不是单个模型，而是可持续生产、交付、约束、观察并改进能力的系统。Framework、模型与协议会变化，长期问题仍是 identity、state、resource、evidence、policy 与 feedback 如何闭环。

横向五条线也在此收束：Compute 决定可执行能力，Memory 决定 working set 与 locality，Communication 连接执行单元和状态，Scheduling 分配资源与行动机会，State 维持跨步骤 identity、ownership 与 recovery。Agent Platform 不重新实现这些机制，而是用 Part VI 的 policy 与 evidence 契约协调它们。

## 从机制演进到系统设计

Agent Platform 把模型调用扩展为有状态、可行动的生命周期控制面：model/tool routing、harness、workspace、observation、budget、policy、execution record 与 outcome receipt必须使用同一 run identity。开放任务还要求保存 harness history、specialization route、人工介入和 rollback，而不是只优化一次 benchmark。

更丰富的平台可以跨任务复用能力，却增加 capture/retention、sandbox、routing drift 和 control-plane blast radius。模型或自动 controller只能提出 action 和资源分配；policy、environment verifier 与 release gate拥有提交权。简单 chat 或无副作用 assistant 不需要完整平台，但一旦进入持久 state 和外部 action，就必须沿 Context→Memory→Tool→Workflow→Evidence闭环。

## 自检问题

1. Agent Platform 相比模型 Serving 新增了哪些状态？
2. Agent definition 与 AgentRun 为什么要分开？
3. Agent scheduling 有哪些时间尺度？
4. 为什么 Agent 不应长期持有用户全权 token？
5. Agent evaluation 为什么必须观察 trajectory 和 side effects？
6. Replay 为什么不能重新执行真实副作用？
7. In-flight run 与 emergency policy 的版本优先级如何设计？
8. 哪类任务应优先使用确定 Workflow 而不是 Agent？
9. Part I～VII 的主线如何闭合？
10. 为什么 token request 完成不能直接证明 Agent task 已完成？
11. Skill可发现、被选中、实际装载、正确采用和任务通过，为什么必须分别取证？
12. 为什么恢复一个checkpoint前要先核对旧执行者和外部状态？

## 小结

Agent Platform 不是另起一套基础设施，而是在 AI Platform 上增加有状态、可行动、可恢复的 runtime。它让 Prompt、Context、RAG、Memory、Tools、Planning、Reflection、Workflow、Multi-Agent 和 MCP 进入同一 identity、policy 和 evidence graph。

回到 T-42：模型提出一段更好的处置说明，还没有完成任务。提交前要核资料是否适用、执行者能否作这项确切变更，以及字段与通知的实际受众是否获准接收其中的内容。提交后再核工单变更记录是否与原操作匹配，查阅这份记录也须满足当前读取权限。写前资格未明，就停在候选；已派发后丧失回读权限，不证明旧写入没有发生，也不能再写一次。应由有权方按原操作对账，证据齐了才能在获准的范围内报告「已更新」。 若取消通知先到、随后才收到业务成功回执，两者分栏保存：核实的是原操作是否提交，决定是否补偿则要另查授权。没有可获准核实的人或服务时，只能报告结果未决。

全书从模型如何获得能力出发，经过多模态表示与环境预测、训练与在线交付，最终回到谁能以这项能力改变外部世界。工单例子把这些层次分得最清楚：模型能写出正确的说明，平台能让它到达目标，都不能代替业务系统证明这次变更获得了授权并且确实生效。

## Review notes

- `SF-2026-ANTHROPIC-SONNET55-SEP28` — [Daily 2026-09-29](../../papers/2026/09/29/README.md) 补 09-28；[发布合同](https://platform.claude.com/docs/en/release-notes/overview#september-28-2026)与[当前续做状态文档](https://platform.claude.com/docs/en/build-with-claude/preserved-thinking#what-a-thinking-block-is-tied-to)，2+2+2=6，兼容性变化深入。只采用账户／前缀／模型关联和请求成功但未消费的边界；当前消费诊断不倒填为发布日功能，不主张云渠道行为和错误原因同一，不测试独立账户或推安全保证。发布日为原档日级；[AWS 同日渠道公告](https://aws.amazon.com/about-aws/whats-new/2026/09/claude-sonnet-5-5-aws-govcloud-us/)的时刻不充当 Anthropic 博客首发时刻。

- `SF-2026-KIMI-CODE-2-0-1` — Daily 2026-09-19 补 09-18；[2.0.1 制品](https://github.com/MoonshotAI/kimi-code/releases/tag/@moonshot-ai/kimi-code@2.0.1)及 [追加/分叉](https://github.com/MoonshotAI/kimi-code/pull/3891/files)、[冷投影](https://github.com/MoonshotAI/kimi-code/pull/3896/files)、[取消和撤销](https://github.com/MoonshotAI/kimi-code/pull/3906/files)的实现与局部测试改动。只采用输入身份与投影边界；旧格式弱匹配、进程故障覆盖与外部 effect 不由这些测试保证；未运行制品或测试。独立写后核验见[本日日报](../../papers/2026/09/19/README.md#6-复核)。

- `SF-2026-ARXIV-2609-01600` — Daily 2026-09-03 补 09-02；[精确 v1](https://arxiv.org/html/2609.01600v1) §2、§3.4、§5.3–5.4，仅深入组件卸载的增量边界。有限语义和 Cordis 4.0.0-rc.7 受控样例不证明任意调度、第三方插件行为或外部副作用可逆；未改实现、未复现。

- `SF-2026-QWEN-HOSTED-SUSPENSION-NIGHTLY` — Daily 2026-11-20（11-19 窗）；[nightly 发行](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.0-nightly.20261118.d9ac287c9f)的精确 HEAD，2+2+2=6，针对恢复状态与边界深入。仅采用持久 readiness / 同 rev 无待办与 bounded lease fencing 分责；不过度概括所有 ready 路径。真实 MySQL/进程故障、现场成本、启用与全局副作用均未核；未运行测试。独核以本日记录为准。

- `SF-2026-ARXIV-2611-22171` — Daily2026-11-19；exact-v1 HTML §3–5与PDF p7–10实验必要，2+2+2=6，仅partial dependency snapshot集合/restore-import取舍gap深入。保同rootfs/monkeypatch、15GB/local-remote配套、test分母与agent code replay、greedy非全局；未核代码/复现。root R37证据/R39 PRE通过，actualPOST以后到独核为准。

- `SF-2026-ARXIV-2611-22967` — Daily2026-11-19；exact-v1 §3/4/6及S2 determinism/normalization必要，2+2+2=6，仅drawing-command身份与failed-build可保留exact子产物具体gap深入。保CPU2D/renderer合同、unsupported fallback、topic-bootstrap非多seed、早render额外CPU与质量验收界，未核代码/复现。root R19证据/R22 PRE通过，actualPOST以后到独核为准。

- `SF-2025-ANTHROPIC-AGENT-SKILLS-OPEN-STANDARD`；Daily2025-12-19补Dec18官方dated Update；1+2+2=5，SHA f990ba148d8ff2bdc0edd7a56a79b303fbd5727f/docs/specification.mdx与integrate-skills.mdx，writer§53/55；snapshot为内容非公开日，旧Oct16打包/渐进加载不重新评分。仅portable format-v-host支持/experimental allowedtools权限接口差额深入；保unicode命名文字歧义/host矩阵与性能安全实验ND、解析/资源/接入/回归全费，未跑skills-ref/实现，PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2512-09108` — Daily2025-12-12补Dec11；2+2+2=6/R20，R61 exact-v1 §3–5/6.1–6.6/T2–3/§7标准必要。唯一Ch84局部语义候选-v全局配置组合/cheap-v昂贵fitness gap局部深化；保ALE9pp/p.10、MiniSWE局部score、CrewAI人口/p冲突、MathTales50选择300eval/三run与全搜索费，不授广泛持出/独因果最优。未核实现复现，PRE/SAVE/完整磁盘自读/sole POST仅本日。

- `SF-2025-ARXIV-2510-13709` — Banach，Daily2025-10-17补Oct16；writer exact-v1 §4–5与Hegel R23唯一必要复用，2+1+2=5，仅建议prefix长度/代理与人类协作验收差额深入。保4138 Codeforces/Gemma模拟、18人doubleblind、Enjoy78% p=.015而Relevance61% p=.240、接受8.08/6.18%及208/333建议不同人口、DPR权重人为选；不采真实MI/自主性、普遍效用、实现复现或净费，完整PRE/SAVE/selfread/solePOST按本日canonical。

- `SF-2026-ARXIV-2610-33753` — Daily2026-10-28；AaOS exact-v1 §6/7/AppF E1/E9必要，2+2+2=6，安全受影响域深入。只采可写合法resume record来源与替代effect路径反证；保三CLI精确版本/同模型relay、scripted与real5分开、默认/edits权限有效而bypass条件下shell、24/24只载为user非模型服从、18/18错误format忽略及12indeterminate排除。不采用E12标签因果、OS116计数或真实攻击率；未运行。必要/actual owner/PRE唯一通过，实际SAVE/POST见本日原记录。

- `SF-2026-ARXIV-2610-35215` — Daily2026-10-28；exact-v1 §3–4/5/A2/D必要，2+2+2=6，安全受影响域深入。只采selected/loaded及handle绑定与source/outcome分责；保受控adapter不冒原OpenClaw bug、trusted capture、64fixedapply/14model单次、规则修复风险/良性tradeoff与缺证Full及全成本，不授热更新通用安全。唯一reader必要/actual owner/PRE通过；未运行实现，实际SAVE/POST以本日ARXIV_AGENT及REVIEW为准。

- `SF-2026-ARXIV-2610-35288` — `live1028_china`，Daily2026-10-28/Oct27首公告，1+2+2=5；[exact-v1](https://arxiv.org/html/2610.35288v1)§3.1–4.3/5.1/6与AppA微测必要域由唯一reader独核。仅当前LM participation与signed identity分责及私有模板challenge/两浅solver边界，不采用被动40feature可泛化主张或AgentScore100概率；服务端计时排offline制备/load/serialization/HTTP，未运行artifact或复现。actual Ch84 discovery/identity至human-card双侧与完整PRE通过；实际SAVE/POST见本日ARXIV_AGENT/REVIEW，不由本注预签。

- `SF-2026-KIMI-CODE-OCT27` — `live1028_china`，同家族Oct27实施事件[#4428](https://github.com/MoonshotAI/kimi-code/pull/4428)，精确`461c6e92d53cd4ff473fbe63fd1d238df819ef3f`；2+2+2=6。仅volatile交互/pending补发与transcript取消形状差额，broadcaster/ack/route/foldFacts和局部测试diff已读；engine cancellation限turn_ended/agent_closed，保旧REST404和dist不同步反侧，不授部署兼容/恰好一次，未运行。必要/actualowner/整体PRE已独核，SAVE/POST以本日CHINA/REVIEW后到记录为准。

- `SF-2026-ARXIV-2610-32322` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.32322v1)§2/3.2–5关键probe/Alg1/cross-fit与SkillsBench退役反侧必要，Methods前2+1+2=5。仅gain混淆、unaidedlevel与positive-witness资格/permodel soft-retire；保低低不是冗余、no-witness无verdict、judge/generator与难度门限偏差、parallelforms不稳、未检出损失非noninferiority，权限证书仍独立。未核全附录/实现或运行复现；原三件PRE/SAVE/selfread/solePOST按实际后到，不预签。

- `SF-2026-ARXIV-2610-31895` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.31895v1)首次必要见本日CHINA§16.5，2+2+2=6；actual Ch84证据/停止/交接窄差额，原一般原则具体NC。保t*仅规则诊断、model仍有选择、外部一次restore/余预算、clean非劣与jointtarget失败/完整claim未降，不授无损、独立解障或真实harm下降。仅采用正文有限命题及直接反侧，不授唯一因果、完整安全/无损或生产SLO；未核外部实现/全附件/图像素或执行复现。必要/actualowner/整体PRE/真实SAVE/完整自读/唯一POST仅本日实际后到，不由本注预签。

- `SF-2026-ARXIV-2606-12236` — Daily2026-06-12补Jun11，作者supp_jun12；[DrivingAgent exact-v1](https://arxiv.org/html/2606.12236v1)§3–5/Table1–2必要，2+2+2=6，具体执行接口gap深入。仅event-time/profile/future-frame激活与确定性逐帧准入分责；保理论compute FPS排除通信/数据加载、dense稳定性反退、仿真及全费，不授全链SLO或实车安全。未核实现/复现。root唯一review§32必要源/actual owner/原两段PRE通过并窄授，作者按原稿真实SAVE并完整自读局部，root唯一review§35实际POST已通过/窄位释放；不预DAY。

- `SF-2025-ARXIV-2509-18787` — Singer，Daily2025-09-25补Sep24；[AGNTCY exact-v1](https://arxiv.org/html/2509.18787v1) §3–8/直接序列caption与表/§10必要，root A92首备→Singer A98唯一另一角色原域实际采用，原2+2+2=6。仅capability-content与content-location分离更新/读取资格；保missingdomain放宽过滤、supersession/epoch/locator stale、恶意自洽CID不证可信root、可选签名非能力/授权、§7估算/成本单位未闭和全部制备/同步/取件/回归费。不授生产SLO、完整标准兼容或已验全安全，未核全外部规范/代码/部署。A100/R74整体纯PRE通过，root本轮fresh独立新窄授后按原稿真实保存；完整新增/直接两侧/binding/本人注自读与限定检查见本日A117，Sartre R90本项soleactualPOST已通过，新I13及指定窄位即时生效释放；仅本人行政同步，不第三Source/PRE/POST或授DAY。

- `SF-2026-OPENAGENTCORE-846` — Daily 2026-10-25；[精确实现](https://github.com/MiniMax-AI/OpenAgentCore/commit/07bbac7ea4530fd08fe5d86e4ea80961fb0758aa)的 E2B checkpoint、provider 协议与 runtime 当前代续租路径。只采用 native ID 与 logical generation 分离、兼容域及续租资格；未运行 native E2B、故障注入或成本测量，pending pause 的超时推断不作为普遍迟到操作安全证明。

- `SF-2026-ARXIV-2606-01770` — root，Daily2026-06-03补Jun02；exact-v1 §3–6及必要B/G，2+2+2=6/唯一Ch84。仅构造branch集合与当时选择消费的双接口，旧06-02NC trace不代正文、不搬旧归属。保oracle会计非最优算法、nav/replay人口/可用时间、FutureX反退、fallback允许未用、variants不拼胜、solver-only与elapsed-sum非全费/并发时延，反馈/权限仍独立。未核全部prompt/logs/代码或复现。jun03_next_reader R138首次必要/actual owner/原两段PRE通过，root fresh完整两锚后原稿真存及局部自读；jun03_next_reader R140唯一非writer实际新增/直接完整两侧/本人注POST通过，I生效且窄位释放，仅行政同步不授DAY。

- `SF-2026-ARXIV-2606-04104` — Daily2026-06-05补Jun04；[exact-v1](https://arxiv.org/html/2606.04104v1) §3–8/§9限制/§10 T7–10/§11–12与A–B必要域，2+2+2=6。reader R73必要Source/actual Ch84/原两段PRE通过，root本轮仅授Replay完整段后/Flat event log完整段前两段＋本人注。仅采跨runtime证书与实际enforceability/expected receipt人口分责；保24seed×4family非96独立任务、private protocol/receipt .516/manifest非全effect证据与费用/unknown回退，不授共同schema等于前置拦截/形式crypto/生产SLO。未核实现或复现；作者真实SAVE后完整新增/直接完整两侧/本人注自读，reader R75唯一actualPOST通过，真实整合生效/窄位释放；本次仅行政同步，不第三Source/PRE/POST，不授DAY。

- `SF-2026-ARXIV-2610-29458` — Daily2026-10-23，Oct22公开；SOURCE_MODEL4.md U4必要exact-v1/actual owner及逐字PRE经独立reader通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-OPENAGENTCORE-819` — Daily2026-10-23，2+2+2=6；PR819精确provider/wire contract必要域，pre-dispatch durableclose/fence才checkpoint_unusable，native已发unknown不可replacement，保cleanup/history资格，不授真实所有fault恢复。独立reader Source/actualowner/PRE通过，root已存段，独立reader实际POST已通过，未运行。
- `SF-2026-QWEN-CODE-MOD-BUDGET` — Daily2026-10-23，Qwen家族2+2+2=6；PR14986相关dispatch/worker/ModBudget patch必要域。host/worker共同资格才pause累计budget，保独立取消watchdog≠native清理和unknown保守费，不授严格终止时限/跨平台线上保证。独立reader Source/actualowner/PRE通过，root已存段，独立reader实际POST已通过，未运行。
- `SF-2026-MIMO-CODE-2703` — Daily2026-10-23，MiMo家族2+2+2=6；fixed retry spec/record-part与retry.ts必要域，保replay-safe/未工具副作用前提、retry记录不进context、newinput控制权及无上限/keepalive费用，等待超时不终止writer。不授透明任意重放/必然恢复。独立reader Source/actualowner/PRE通过，root已存段，独立reader实际POST已通过，未运行。

- `SF-2026-MINIMAX-MINIAPP-20261020` — Daily2026-10-21；官方Tech Blog索引Oct20两篇同一发布家族，[Mini App接口](https://agent.minimax.io/docs/techblog/minimax-code-mini-app)及[产品设计说明](https://agent.minimax.io/docs/techblog/agent-as-os)完整核心已读，2+2+2=6，权限/发布合同变化定点深入。仅采用持续应用的双向Agent接口与host/app生命周期分责；保manifest只是声明、本地代码仍以用户权限执行、credential custody非sandbox、发布回滚非副作用撤销。未审实现、运行产品或复现性能；`daily_oct21_reader`已实际核必要原件、当前owner与收窄后的逐字稿，R14实际完整新增/两侧/本人注写后复核通过，不预日级验收。

- `SF-2026-ARXIV-2605-29440` — Daily2026-05-30补May29，2+2+2=6；exact-v1 §3–4/A1–5必要域见A35/R65，只冻结consumer的整bank有限Pareto代理选择。保重叠LOO非taskreturn、volume/usage非语义coverage、cache非fresh独立回放与局部反退/全费；未核实现/复现。reader R65 Source/当前owner/原PRE通过，root授本单段+本人note，作者实际保存，reader R66 一次完整新增/直接两侧/本人note真实POST通过，窄位释放；仅行政同步既成事实，不重复Source/POST。

- `SF-2026-ARXIV-2605-29668` — Daily2026-05-30补May29，2+2+2=6；exact-May-v1通用/非临床必要域见A34/R60，只历史pass/fail重建当前baseline与有限probe计数gate，不采用临床正确性。保B1有效人口不对称/error/Missing、重复dev/非逐样本无退化与全费，不授完整exactgate或anytime资格。未核实现/复现。reader R60 Source/当前owner/原PRE通过，root明确授本单段+本人note，作者实际保存，reader R64 一次完整新增/直接两侧/本人note真实POST通过，窄位释放；仅行政同步既成事实，不重复Source/POST。

- `SF-2026-ARXIV-2605-29794` — Daily2026-05-30补May29，首次2+2+2=6；exact-v1 §3–6/B/C/E/F/G必要域见A25，仅single-skill utility选集+set-aware描述producer，保minmax≥τ空集反例、库task隔离口径/ALF分责、promptonly反退与全费，不授body未变的行为保持或净加速。reader R48 Source/当前owner/原逐字PRE通过，root授本单段+本人note，作者真实保存后指定非writer reader R51已实际完整新增/完整直接两侧/本人注POST通过，窄位生效释放，本次仅行政同步既成事实；未核实现/复现。

- `SF-2026-ARXIV-2605-30208` — Daily2026-05-30补May29，2+2+3=7；Mayv1必要Source reader R36，作者完整消费不第三抓/不倒灌v2；仅source资格与review/landing多权限，保暴露分母/330%/pval矛盾、不授安全或效率因果/完整Approval参数，全部生命周期费用见A22。R44当前owner/逐字PRE通过，root授本单段+本人note，作者真实保存后指定非writer reader R46已实际完整新增/完整直接两侧/本人注POST通过，窄位生效释放，本次仅行政同步既成事实；未核实现/复现。

- `SF-2026-ARXIV-2604-23530` — Daily2026-04-29补Apr28自然日；[exact-v1](https://arxiv.org/html/2604.23530v1)§3/4.1–4.2/Limitations，2+1+2=5，history×model logged-outcome estimator逐turn选择的具体gap深入。不是反事实Q，外budget termination非已给显式budgetfeature，pool差异/CI与std/switchcache及一次offline采集全费近文；不授通用SLO/动作合法性。root必要Source/actual owner/A22逐字PRE通过并授本单段+本人注窄lease；root非writer实际新增正文、完整两侧及本人注POST通过，窄lease释放，作者仅同步已发生行政状态，未核实现/复现，不授DAY。

- `SF-2026-MINIMAX-WORKFLOW-20261008` — Daily `2026-10-09`；[官方工作流审计](https://agent.minimax.io/docs/techblog/coding-agent-workflow-and-skills) 必要完整核心，2+1+2=5。仅采用默认入口、配置传播、background resume 的具名反例与真实 artifact/baseline 验证条件；不授单 owner/跨模型复核的因果最优或实现/生产效果。root Source/逐字 PRE 与非writer实际818–852完整邻接、新827正文和本注 POST 通过，非日级验收。

- Daily `2026-10-08`：`SF-2026-ARXIV-2610-07816`，[STEPGATE v1](https://arxiv.org/html/2610.07816v1) §3–5/A.6/C；采用observation后action-level executor gate，不采用finite-risk/cost/energy/privacy保证。Qwen1.5/7B4bit、100脚本平均4.1步/max8、paired bootstrap10k/McNemar与同预算random/更高预算selfcons的不确定差值近正文；single-step实际升级率不同、协议建议非已完整执行，未核artifact。

- `SF-2026-ARXIV-2601-07526` — Daily `2026-01-14` 增量；[MegaFlow exact-v1](https://arxiv.org/html/2601.07526v1) §2–3。2+2+2=6，实例granule×ephemeral/persistent生命周期差额深入；Alibaba配置/低CPU/启动配额和证据收集费用近文，不授原子恢复、强一致、完美隔离或GPU加速。peer必要原证/actual owner PRE通过、root授窄锁；作者实际正文与完整邻接顺读，root 非写者 actual POST 已通过（新正文、完整局部邻接与自身末注实际顺读）。未核artifact/复现，不授整日Gate。

- `SF-2026-ARXIV-2601-05109`（Experimental）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.05109v1) §3.1–3.4、§4.1–4.3、§6.1–6.3。采用动态future消费发现、immutable output/mutable placement及global-policy/local-enforcement分责；迁移次序保留，不授effect exactly-once或故障原子性。2节点各4 A10080GB/100GbE/vLLM LLaMA8B与64 CPU节点emulation分开，SRTF/LPT的P95反侧保留，precision/完整length与质量等价未充分披露，不采用通用倍数。日作者必要源/actual owner PRE，root实际方法、迁移及必要评价/完整邻接核后写两段；非写入者实际顺读52–113的两段、完整邻接与末注，POST通过，未核实现/复现，非日级完成。

- `SF-2026-ARXIV-2603-02176`：[exact-v1](https://arxiv.org/html/2603.02176v1) §2.1–2.2/§3/§4.1–4.2；Daily 2026-03-04，2+2+2=6。采用 active/dormant/run-selected graph 生命周期，不采200k部署或纯DAG同预算收益；oracle同skills但额外Opus planner、图深度/调用预算、pairwise judge及artifact转换反证保留。作者必要源→owner差额及实际MCP/Platform邻接检查完成，root非作者必要源→实际正文/邻接POST通过，未复现实验。

- `SF-2026-MOONSHOT-KIMI-CLI-1.39.0` — Daily `2026-04-25`；官方 [release 1.39.0](https://github.com/MoonshotAI/kimi-cli/releases/tag/1.39.0)、[PR #2044](https://github.com/MoonshotAI/kimi-cli/pull/2044) 与该 tag 的 [`skill/__init__.py`](https://github.com/MoonshotAI/kimi-cli/blob/1.39.0/src/kimi_cli/skill/__init__.py)、[`config.py`](https://github.com/MoonshotAI/kimi-cli/blob/1.39.0/src/kimi_cli/config.py)、[`soul/agent.py`](https://github.com/MoonshotAI/kimi-cli/blob/1.39.0/src/kimi_cli/soul/agent.py) 支持默认 scope 顺序、同名 first-win、显式目录 override 与 prompt 组装。正文仅吸收获胜 Skill 身份绑定到 run 的条件机制；未运行测试或生产调用，不把 Project 优先解释为可信优先，也不从 `skip_yolo_prompt_injection` 推出 effect 授权变化。写前非作者采用核见当日 `V3_APR01_KIMI_139_INDEPENDENT.md`；root 复核 exact tag、实际正文及相邻段后写后通过，记录于 `V3_ROOT_KIMI_139_WRITE_AFTER.md`，不等于本日整日Gate。

- **Symphony（OpenAI，2026-04-27；Status: Draft design evidence）**：官方发布及嵌入 Draft v1 SPEC §1–3、§8.2–8.5、§9 支持 issue/tracker 当前状态与单次 run/session/PR 的权责分离、单 issue claim/工作区、stall/retry 和每 tick reconciliation，以及成功 run 可交接 `Human Review` 而非 `Done`。正文将其作为条件性 Agent Platform 机制；公开文本不证明强 sandbox、外部副作用 exactly-once 或因果产能收益。https://openai.com/index/open-source-codex-orchestration-symphony/

- **SF-2026-ARXIV-2604-22750（Status: Experimental）**：exact-v1 §2、§6–7 的八模型 OpenHands/SWE-bench Verified 每题四次执行、每题三次 pre-run 自估，最高输入/输出 Pearson 约 .38/.39，部分估算开销高于任务成本两倍；整段对话历史保留不压缩。正文只吸收 pre-run 粗信号与 runtime meter/hard cap 的分权，不把相关性当逐任务校准、硬预算保证、任意 Agent 的成本分布或统一价格结论。https://arxiv.org/html/2604.22750v1

- **Irreversibility Budget（arXiv:2609.00275v1；Status: Experimental）**：§3–4 支持由可信 effect/pricing 层执行层级 reserve/commit 与宣告额度约束；§5 为构造采购模拟、公开轨迹分析及单机内存微基准，§6 明确关联风险、定价与生命周期实现边界。正文不把 VaR 当默认安全定价，不采用模拟性能，也不宣称 durable ledger 或真实损失保证。https://arxiv.org/html/2609.00275v1

- `SF-2026-ARXIV-2602-15831`（Status: Experimental）：exact-v1 的 §3.1～3.3 定义 Human Card、通信 schema 与 channel abstraction，§4.1～4.3 是案例流程和协议效用分析，§5 不提供身份认证、授权安全、生产规模或真实人类研究证明；正文只吸收 addressable human/task state，不把协议提案当成 consent authority。https://arxiv.org/html/2602.15831v1

- `SF-2026-ARXIV-2604-23080`（Status: Experimental）：exact-v1 支持在 SimPy 中比较 Kademlia 与 Cyclon+Vicinity 面对 node/agent 双层 churn 的 discovery 行为；不证明生产网络、身份认证、对抗安全或 readiness 真值。https://arxiv.org/abs/2604.23080v1

- **Aethon（arXiv:2604.12129v1；Status: Experimental）**：exact-v1 第 4 节支持 definition/reference/resolution 三层分解、layered inheritance 与 copy-on-write state model；第 9 节说明 resolver complexity 等开放问题。论文是 conceptual reference design，没有实证证明 constant-time instantiation、memory savings、resolver determinism、多租户隔离或生产优势。https://arxiv.org/abs/2604.12129v1

<!-- june30-review:start -->
- **SF-2026-ARXIV-2606-30616 / arXiv:2606.30616v1**：以更长工具交互 horizon、领域 teacher route 与 on-policy distillation 替代单纯参数扩展。Method=`arXiv:2606.30616v1 — §2 Knowledge-Guided General Agent Training with Specialized Teachers; §4 Three-stage Training Recipe; §4.2 Domain-level Teacher Training`；Evaluation=`arXiv:2606.30616v1 — §5 Experimental Results; §5.1 Evaluation Setting; §5.2 Results and Observations`，主指标 pass@1、每题最多 300 turns，论文同时报告 Qwen3.5-35B-A3B 官方与复现结果；Non-proof=`arXiv:2606.30616v1 — §6 Limitation and Future Work`，不证明参数规模不再重要或其他模型、任务、生产 SLO 可外推；Hardware/Precision/Input length/Output length/Batch/Concurrency/SLO=`Not Disclosed`；Artifact=`Not Disclosed — no later artifact used`。若 horizon budget、teacher identity、工具校验或失败轨迹不完整，则缩短 horizon 并转交强模型或人工。
<!-- june30-review:end -->

- PACE（arXiv:2606.08106v1；Status: Experimental）：用于把 optional-stopping-safe paired acceptor 纳入 self-evolution Gate；保证是 per-candidate/per-decision，不是跨生命周期的全局安全证明。https://arxiv.org/html/2606.08106v1

- P2Skill（cloud-to-local skill distillation with bounded disclosure；Status: Experimental）: https://arxiv.org/abs/2608.14094
- Repo2Skill-Evo（release-aware skill maintenance；Status: Experimental）: https://arxiv.org/abs/2608.21964

- SkillGrad（diagnosis/patch/momentum analogy；Status: Experimental）: https://arxiv.org/abs/2605.27760
- SkillAdaptor（fault-localized Skill patch；Status: Experimental）: https://arxiv.org/abs/2606.01311
- Harness Updating Is Not Harness Benefit（updater/consumer benefit decomposition；Status: Experimental）:
  https://arxiv.org/abs/2605.30621

- SkVM（target-profiled Skill compilation/runtime；Status: Experimental）: https://arxiv.org/abs/2604.03088

本章收束全书，不把 Agent Platform 等同某个 framework。Part VI 的控制面与治理能力被复用，Part VII 只增加 action-loop 特有状态。自检答案回填进一步区分 Serving request/KV、单次 Context、长期 AgentRun 与派生 Memory，说明 token generation 完成为什么不能代替任务状态提交。时效性 agent identity、MCP 和 telemetry 结论均保留版本边界。

Primary-source 与官方入口：

- AgentBench: https://arxiv.org/abs/2308.03688
- SWE-bench: https://arxiv.org/abs/2310.06770
- NIST Agent Identity and Authorization: https://www.nccoe.nist.gov/projects/software-and-ai-agent-identity-and-authorization
- OpenTelemetry GenAI observability: https://opentelemetry.io/blog/2026/genai-observability/
- MCP specification: https://modelcontextprotocol.io/specification/2025-11-25
- Architectural Implications of Agentic AI Workflows, 2026, `Status: Experimental`:
  https://arxiv.org/abs/2608.04458
- SkillTrace, 2026, `Status: Experimental`: https://arxiv.org/abs/2608.05204
- SkillOrchestra（skill taxonomy、competence-aware routing 与 cost state；Status: Experimental）:
  https://arxiv.org/abs/2602.19672
- SkillNet（typed skill relations 与 composition admission；Status: Experimental）:
  https://arxiv.org/abs/2603.04448
- ARC / Learning to Configure Agentic AI Systems（query-wise configuration policy；Status: Experimental）:
  https://arxiv.org/abs/2602.11574
- SWE-Skills-Bench（paired skill marginal utility；Status: Experimental）: https://arxiv.org/abs/2603.15401
- MetaClaw（two-timescale external-skill / parameter adaptation；Status: Experimental）:
  https://arxiv.org/abs/2603.17187
- Memento-Skills（versioned memory/skill operator policy；Status: Experimental）:
  https://arxiv.org/abs/2603.18743
- Agent Skills Can Be Harmful（differential failure/cost attribution；Status: Experimental）:
  https://arxiv.org/abs/2608.11888
- `SF-2026-ARXIV-2603-25158` — [Trace2Skill exact-v1](https://arxiv.org/html/2603.25158v1) §2–4/T1/T3–6/§6、B2.1/B3.1；仅同baseproposal/局部修验与reference-link合并资格。保跨author/user/任务反退、共享oracle、merge层数和总费用；不采根因唯一、程序事务、普遍transfer/检索差因果或生产SLO，未核代码/复现。
- Notes2Skills（Status: Experimental；epistemic-status-preserving note-to-Skill compilation）:
  https://arxiv.org/abs/2606.11897
- ASPIRE（trajectory-to-Skill discovery and validation；Status: Experimental）:
  https://arxiv.org/abs/2607.00272
- RESOURCE2SKILL（multimodal resource-to-Skill compilation；Status: Experimental）:
  https://arxiv.org/abs/2606.29538
- OpenRath（typed Session branch/merge/persist/replay reference architecture）:
  https://arxiv.org/abs/2606.19409
- NVIDIA verified Agent Skills（official pre-admission chain；不等于 runtime safety）:
  https://developer.nvidia.com/blog/nvidia-verified-agent-skills-provide-capability-governance-for-ai-agents/
- NVIDIA Secure Agent Workspace（reference architecture；不等于 production maturity）:
  https://docs.nvidia.com/enterprise-reference-architectures/secure-agent-workspace-reference-design/latest/reference-architecture.html

### Daily integration evidence trace

- `2026-05-02 / SF-AGENTSTOP-ENERGY-AWARE-TERMINATION` — exact-v1 `arXiv:2605.15206v1`；正文吸收 marginal-value/energy stop controller，hard safety、deadline 与 terminal evidence 仍优先。

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22902` — primary `arXiv:2606.22902v1`; Method=`arXiv:2606.22902v1 — §Agent-as-a-Router: Agentic Model Routing for Coding Tasks; §3.4 Decomposed Routing Policies; §4.1 Benchmark Construction`; Evaluation=`arXiv:2606.22902v1 — §4.1 Benchmark Construction; §5 Empirical Validation; §Appendix B Benchmark and Setup Details`; non-proof=`arXiv:2606.22902v1 — §5.3 Discussion; §6 Conclusion; §Appendix E Discussion`; 在预采结果流上评估，计入路由成本。
- `SF-2026-ARXIV-2606-23321` — primary `arXiv:2606.23321v1`; Method=`arXiv:2606.23321v1 — §2.2 RL training for Terminal Agents; §4 Training Terminal Agents; §Algorithm`; Evaluation=`arXiv:2606.23321v1 — §Evaluation; §Appendix E Additional Evaluation Details`; non-proof=`arXiv:2606.23321v1 — §6 Conclusion`; 开发与最终比较的后端、题版分开。
- `SF-2026-ARXIV-2606-23449` — primary `arXiv:2606.23449v1`; Method=`arXiv:2606.23449v1 — §3 System Design; §5.4 Unified File Shortcut; §6 Secure Information Flow`; Evaluation=`arXiv:2606.23449v1 — §7 Evaluation; §7.2 Efficiency Analysis; §Appendix A Benchmark Tasks`; non-proof=`arXiv:2606.23449v1 — §9 Conclusion and Future Work`; 系统接口和观测同时变化，检查点可部分得分。
- `SF-2026-ARXIV-2606-23983` — primary `arXiv:2606.23983v1`; Method=`arXiv:2606.23983v1 — §3. From Algebra to Architecture; §4. Harness Architecture; §5. Design Rationale and System Invariants`; Evaluation=`arXiv:2606.23983v1 — §12. Evaluation Methodology; §Simulation study (this paper).`; non-proof=`arXiv:2606.23983v1 — §15. Discussion: Failure Modes and Guidance; §16. Limitations and Threats to Validity; §17. Conclusion`; 参数化模拟的收益依赖判别力与共享误差。

#### Source-specific Review notes

- SF-2026-ARXIV-2606-24311: `arXiv:2606.24311v1`; exact-v1 URL=`https://arxiv.org/html/2606.24311v1`; Method=`https://arxiv.org/html/2606.24311v1 — §3 Method; 3.2 Integrated Execution Framework; 3.5 Structured Tool Boundary`; Evaluation=`https://arxiv.org/html/2606.24311v1 — §4 Experiments; Terminal-Bench 2.0/2.1`; Non-proof=`结果主要绑定 GPT-style tool calling 与 Terminal-Bench；其他 model family、长编译/训练、严格中间验证和 workspace 外 side effect 未证明，应保留人工接管与受限 sandbox。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`

#### 2026-06-29 source-specific Review notes

Review note：`SF-2026-ARXIV-2606-29472`；Method `https://arxiv.org/pdf/2606.29472v1 — §3 Agent-Computer Observation Interface: gated keyframes, audio transcription and persistent narration`；Evaluation `https://arxiv.org/pdf/2606.29472v1 — §4 DynaCU-Bench design; 5 Main results and ablations`；未证明边界 `https://arxiv.org/pdf/2606.29472v1 — §5 per-model component ablation: keyframe regression through image-token dilution`。

<!-- june29-owner:AGENT-PLATFORM:start -->
### 2026-06-29 来源范围补记

`SF-2026-ARXIV-2606-29472`：既有证据限 DynaCU-Bench 浏览器任务与已测 computer-use models；Gemini 3 Flash 的 keyframe image-token dilution 为负面切片，不支持固定 AOI bundle，也未证明桌面 OS、权限副作用或持续会议场景安全。原文 §3–5 与 per-model ablation 定位见上方 source-specific Review note。

<!-- june29-owner:AGENT-PLATFORM:end -->

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2607-25415:start -->
- `SF-2026-ARXIV-2607-25415` — Daily `2026-07-29`；primary `arXiv:2607.25415v1`；正文锚点“Harness Controller 是版本化策略，不是模型的隐式习惯”。
  本章吸收 controller/model/tool/evaluator 的配对版本、effect receipt、授权与成本边界；三个 domain、两个 provider 不证明跨组织迁移或在线适配安全。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25415:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-25825:start -->
- `SF-2026-ARXIV-2607-25825` — Daily `2026-07-29`；primary `arXiv:2607.25825v1`；正文锚点“自适应 Harness 只能提交保持成功约束的干预”。
  本章吸收 counterfactual advantage、margin 与 success-preserving intervention gate，并保留 shadow/canary、旧策略 rollback 和静态 workflow fallback；作者结果不构成无偏因果证明。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25825:end -->

<!-- daily-books-trace:SF-ADAPTIVE-AUTO-HARNESS:start -->
- `SF-ADAPTIVE-AUTO-HARNESS` — Daily `2026-06-02`；primary `arXiv:2606.01770v1`；Books Decision=`No Change — Existing Coverage`；命题锚点“Harness Controller 是版本化策略，不是模型的隐式习惯”“自适应 Harness 只能提交保持成功约束的干预”。

  当前正文已把 controller/harness 定义为带版本、验证、授权、成本、干预 gate 和静态 fallback 的控制面，并在章节小结覆盖 open-ended task stream 的 history、specialization route 与 rollback；该 family 不再触发新增正文。
<!-- daily-books-trace:SF-ADAPTIVE-AUTO-HARNESS:end -->

<!-- daily-books-trace:SF-AGENT-LIBOS:start -->
- `SF-AGENT-LIBOS` — Daily `2026-06-03`；primary `arXiv:2606.03895v1`；正文锚点“快速演进的 Skill / Tool Layer 不能拥有 Primitive Effect Authority”。

  正文吸收 operation proposal、typed primitive、capability/resource/information-flow enforcement 与 effect receipt，并明确该 runtime 边界不解决 semantic prompt injection，也不外推生产 SLO。
<!-- daily-books-trace:SF-AGENT-LIBOS:end -->


<!-- daily-books-trace:SF-2026-ARXIV-2606-20657:start -->
- `SF-2026-ARXIV-2606-20657` — Daily `2026-06-10`；primary `arXiv:2606.20657v1`；Books review `books-review:SF-2026-ARXIV-2606-20657`。

  **已吸收的语义增量：** 在 Agent Platform 的演化段补一条 autonomous post-training 证据：系统能识别 dev/external target 失配并改搜索策略；限定单次 30B challenge，不称为 recursive self-improvement。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20657:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17454:start -->
- `SF-2026-ARXIV-2606-17454` — Daily `2026-06-17`；primary `arXiv:2606.17454v1`；Books review `books-review:SF-2026-ARXIV-2606-17454`。

  **已吸收的语义增量：** Agent harness 必须把 model intent、实际 tool payload、environment result 与回送 context 做成双向可观测接口，避免 silent parsing/edit/truncation 形成 intent–execution gap。
<!-- daily-books-trace:SF-2026-ARXIV-2606-17454:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20363:start -->
- `SF-2026-ARXIV-2606-20363` — Daily `2026-06-19`；primary `arXiv:2606.20363v1`；Books review `books-review:SF-2026-ARXIV-2606-20363`。

  **已吸收的语义增量：** `Automating SKILL.md Generation for Computer-Using Agents via Interaction Trajectory Mining` 路由到 `AGENT-PLATFORM`：轨迹分段与聚类可提出可审阅skill候选，但当前无序动作摘要和IW派生文本计划reward没有把高纯度簇变成可靠跨域策略。作者完成的是skill序列预测检查，不能归因为已验证真实GUI执行、前置条件/recovery完整或自动发布；GRPO局部改善仍落后频率先验。Skill registry的版本/适用条件与独立执行门是本书保留的工程验收要求，而非本论文已实现的可靠性保证；未验候选不promotion，保原trajectory、人工skill与独立workflow验证。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20363:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21399:start -->
- `SF-2026-ARXIV-2606-21399` — Daily `2026-06-20`；primary `arXiv:2606.21399v1`；Books review `books-review:SF-2026-ARXIV-2606-21399`。

  **已吸收的语义增量：** calibration 只能描述 observational confidence，不能单独支持 intervention；Agent control 需要 action-conditioned branching 与可验证 outcome channel
<!-- daily-books-trace:SF-2026-ARXIV-2606-21399:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-08106:start -->
- `SF-2026-ARXIV-2606-08106` — Daily `2026-06-07`；primary `arXiv:2606.08106v1`；Books review `books-review:SF-2026-ARXIV-2606-08106`。

  **已吸收的语义增量：** Anytime-valid paired tests move self-evolution authority from noisy score improvement to a false-commit-controlled acceptor that remains valid under optional stopping. 只补这一条机制、non-proof 与旧路径共存边界。
<!-- daily-books-trace:SF-2026-ARXIV-2606-08106:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-14094:start -->
- `SF-2026-ARXIV-2608-14094` — Daily `2026-08-15`；primary `arXiv:2608.14094v1`；Books review `books-review:SF-2026-ARXIV-2608-14094`。

  **已吸收的语义增量：** P2Skill 把云端能力蒸馏为本地 skill，并用受限信息通道降低原始数据外泄。PRISM、四个小模型与 L4 环境支持受限比较，但残余泄漏、质量差距与不同 skill schema 的迁移仍是主要风险。
<!-- daily-books-trace:SF-2026-ARXIV-2608-14094:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-21964:start -->
- `SF-2026-ARXIV-2608-21964` — Daily `2026-08-23`；primary `arXiv:2608.21964v1`；Books review `books-review:SF-2026-ARXIV-2608-21964`。

  **已吸收的语义增量：** Repo2Skill-Evo 将一次 V1→V2 release patch 变成 skill maintenance task，要求删除失效指导同时保留仍有效内容。57 个 repository、105 次 transition 暴露 incomplete coverage 与 over-editing 的对立错误；它证明 skill 需要 version/provenance/expiry contract，不证明 frontier agent 已能自动维护。
<!-- daily-books-trace:SF-2026-ARXIV-2608-21964:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-25560:start -->
- `SF-2026-ARXIV-2607-25560` — Daily `2026-07-29`；primary `arXiv:2607.25560v1`；正文锚点“隐藏 skill 文件并不等于隐藏了 procedure”。
  证据限五类受测场景中的 benign trajectory 泄漏，不证明任意 proprietary skill 可完整重建或现实攻击率。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25560:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-25408:start -->
- `SF-2026-ARXIV-2607-25408` — Daily `2026-07-29`；primary `arXiv:2607.25408v1`；正文锚点“Context Assembly 的 Selection Probability 不是 Outcome Confidence”。
  exact-v1 只支持 729 个配置、单一 tool-use domain、Qwen2.5-7B 和 240 episodes 中的失配；未验证 proposed recalibration、经验稳定性或跨模型部署安全。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25408:end -->

- `SF-2026-ARXIV-2604-20987` — Daily `2026-04-24`；primary [COSPLAY v1](https://arxiv.org/html/2604.20987v1) §3、§4.1–4.3、§5.2、Appendix F；两侧可训练策略与 policy×bank 对照嵌入 Skill 更新→admission 主线。6分真实知识缺口深入；source→actual-owner 非作者采用复核通过（apr02/root），实际正文及相邻衔接写后非作者复核通过（root）。六游戏8B、训练成本不匹配及检索奖励粒度差异保留，未复现实验。

- `SF-2026-ARXIV-2512-25065` — Daily `2026-01-02`；[Vulcan exact-v1](https://arxiv.org/html/2512.25065v1) §3.1–3.2、§4.1、§5.1–5.2。6分针对 typed policy/scaffolding 分责的具体缺口深入受影响机制，保 Value/Rank 与有限 queue 接口、候选搜索与运行维护成本分账。106有限 CloudPhysics traces，部分事后评价含搜索 trace；slot/byte 两设置不合并，tiering 为 NUMA 模拟及有限四应用，非真实 CXL/LLM部署保证。代码未跑、未复现实验；root必要原源与owner写前核通过，root实际正文/前后邻接及末注写后非作者复核通过。

- `SF-2026-OPENAI-CODEX-APP-SERVER` — Daily `2026-02-05`；[官方 App Server 说明](https://openai.com/index/unlocking-the-codex-harness/) §Origin / Inside the harness / Conversation primitives / Integrating with clients / Choosing the right protocol 及 footnotes。官方 RSS 声明 pubDate `Wed, 04 Feb 2026 13:00:00 GMT`；采用当前公开的接口与职责说明，不声称每句措辞已在初版同位置。6分按实际接口公开变化深入受影响核心；Thread/Turn/Item 的 presentation lifecycle 不替代 business completion 或 external effect receipt。JSON-RPC lite 省略 2.0 header，stdio 在 hosted 场景可经网络隧道；TUI refactor 是计划，未核代码或复现。root 必要原源与现有 owner 写前复核通过，root 实际写后正文与前后衔接复核通过；日级 Gate 待验。

- `SF-2026-KIMI-CLI-1-9` — Daily `2026-02-07`；[官方 1.9.0 release](https://github.com/MoonshotAI/kimi-cli/releases/tag/1.9.0)、[Wire replay PR #1005](https://github.com/MoonshotAI/kimi-cli/pull/1005)、[接口背景 PR #910](https://github.com/MoonshotAI/kimi-cli/pull/910)。仅采用 request-shaped archive 与 live replyability 的分责；release `2026-02-06T18:38:03Z`，背景接口在窗前合并，不作为本日新贡献。必要 source 与实际 typed Session owner 已由 root 写前独立核验，实际正文待非作者 POST；仅静态审阅 patch 与新增测试，未运行客户端或复现实验，不声明恶意客户端已被完整阻止。

- `SF-2026-ARXIV-2602-09345` — Daily `2026-02-12`；[AgentCgroup exact-v1](https://arxiv.org/html/2602.09345v1) §3.1–3.4、§5–7。2+2+2=6，具体 resource-domain 缺口深入，仅采用 agent parent/tool child cgroup 与 soft-limit throttle/freeze 分责；patched kernel、3trace×50 replay、allocation≠Agent E2E、LOW等待及初始化/retry限制邻近。root 必要 source→owner 写前核通过并授窄锁；root 已实际核两段、邻接及本末注，非作者 POST 通过，窄锁释放。未运行代码/复现，非日级 Gate。

- `SF-2026-QWEN-CODE-13674` — Daily2026-10-13；[PR13674](https://github.com/QwenLM/qwen-code/pull/13674)及merge `a8990042e648a7807e251d99b3d37c0ee8c16100` Store replay/fresh gate、reserved Compiler/profile、Properties及两admission tests，1+2+2=5，受影响安全接口深入。只采fresh admission/合资格settlement与public/internal policy provenance分离，保defaultoff、旧reader/Windows/physical恢复及作者CLI661/663限制，未运行部署。root必要源与实际owner/PRE通过；today_institutions窄写已落实，root实际正文/完整邻接与本末注非writer POST通过，窄锁释放。

- `SF-2026-OPENAGENTCORE-667` — Daily2026-10-13；[PR667](https://github.com/MiniMax-AI/OpenAgentCore/pull/667)、merge `48292f409a042e2b8bb8588c87e1e1a7004dc867` Confirmed-compute-loss文档/idleCompute/releaseLostCompute/cleanup与positive/negative/concurrent tests，2+2+2=6，writer-release正确性资格深入。仅exact incarnation/cleanup/locked revision/retained continuation，保offline/paused/unknown与host-crash/crash-tail未qualify，不授任意无丢失或exactly-once。root实际必要源、owner与PRE通过；today_institutions窄写已落实，root实际正文/完整邻接与本末注非writer POST通过，窄锁释放，未复现native场景。

- `SF-2026-ARXIV-2604-13018` — Daily2026-04-16补Apr15，supp_apr16_author；[exact-v1](https://arxiv.org/html/2604.13018v1)必要filebus方法/评价/限制见本日SUP R53，2+2+2=6，map/raw artifact读取分层具体owner差额受影响深入。保append-only权限而非真值、去bus整体消融/简单工作流反侧与全部费用；不授单层因果/完整自动研究或ACID，未核实现或复现。R53 Source/R28date有效，reader R53必要Source/R28 date/R76逐字PRE/R80实际单段、完整邻接及本人注POST通过；作者仅同步本人注并实际读回，不授DAY。

- `SF-2026-ARXIV-2605-14830` — Daily2026-05-16补May15，supp_may16_author；[exact-v1 PDF](https://arxiv.org/pdf/2605.14830v1)pp7–17、24–25/T1–5、35–37/B–C，2+2+2=6，human接管的状态/恢复边界深入。仅采随机整套部署仍可能质量退步与handoff恢复分责；升级类型/时点是匹配关联，保主动评分缺失、人数分配比例/表均值口径与log系数限制，不授早接管因果/阈值/心理机制。监控实现与全费/生产SLO未披露，未取得私有chat或复现实验；恢复验收要求为本项目推导。

- `SF-2026-ARXIV-2605-14211` — [exact-v1](https://arxiv.org/html/2605.14211v1)§3/Al1–4、§4.1–4.5/T1/§5/F Al5/H必要域，2+2+2=6，root R162首读、作者A167另一人/root R170具体owner核。仅检索集/进度classifier/IDM/policy共同更新与暂停恢复分责；保真实动作/视觉不可辨、cluster非进度、12轨迹非12训练、288/384GPUh及全索引/训练费，不授开放学习安全/终身无遗忘或v5榜单。未核实现/复现。

- `SF-2026-ARXIV-2610-06212` — [exact-v1](https://arxiv.org/html/2610.06212v1)，Daily2026-10-07/Oct6窗，2+2+2=6；§2–7投资/reuse-window/durableprogress/ready与有限模型、warm全tie反侧；reader1 §17必要Source/date/owner通过，literal PRE/实际POST另记，未核实现/复现。

- `SF-2026-OPENAI-TAX-AI-LOOP` — Daily2026-05-28补May27；[官方工程说明](https://openai.com/index/building-self-improving-tax-agents-with-codex/) §The problem、three-part loop、steps1–3、How to use、Expanding；官方RSS `Wed, 27 May 2026 07:00:00 GMT`。2+2+2=6，批量纠正到工程任务准入/只读原证据与可写产品表面分责的具体知识缺口深入；保留任务构成变化、无可比无闭环对照、人工架构/发布/业务审批，不采97%等观察为机制因果。未核artifact/未复现；独立reader必要Source与具体owner通过，实际POST另见本日唯一SUP/REVIEW。
- `SF-2026-ARXIV-2605-28255` — Daily2026-05-29补May28；精确v1必要Source与Ch84实际owner见SUP_SOURCES A12，root实际独核通过并授人工handoff后/Skillrelations前一段＋本人注；作者真实保存、顺读完整新增/两侧，root已实际完整新增/直接两侧/本人注唯一POST通过，窄位释放，不预DAY。只采授权/采用两个时点，不采观测因果或一般trust阈值；未核代码或复现。

- `SF-2026-OPENAI-ADS-STACK-20261021` — Daily2026-10-22；[官方工程说明](https://openai.com/index/building-chatgpt-ad-stack/)的conversation memory、orchestrator、auction、final checks与showing必要域。2+2+2=6，仅采用可选旁路的提名/选择/展示与主路径不等待边界；不授零故障影响、隐私隔离或统一ACK协议，不采用商业/性能数字。root必要源与reader R2–3 Source/owner/PRE通过；实际写后核验见当日REVIEW，未核实现或复现。
- `SF-2026-KIMI-CODE-20261021` — Daily2026-10-22；[Oct21 Desktop1.1.1/CLI2.3.0发布说明](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)。1+2+2=5，仅采用namespace兼容与磁盘/会话激活边界；保新旧产品版本范围、workspace拒绝只阻止发送，不授在途撤权、原子reload或sandbox证明。root必要源与reader R2–3 Source/owner/PRE通过；实际写后核验见当日REVIEW，未核实现或复现。
- `SF-2026-OPENAGENTCORE-808-811` — Daily2026-10-22；[PR808](https://github.com/MiniMax-AI/OpenAgentCore/pull/808)精确c2ed21d准备cache/Core及helper/Rebind/test必要域、[PR811](https://github.com/MiniMax-AI/OpenAgentCore/pull/811)精确d893afb Reserved/SQL/canKeepFreeSlot及反例。2+2+2=6，深入接口/正确性边界；保host-network特例、setup副作用/时效、save/restore非对称失败，有限mx测量不授普遍加速，真实VM部分失败路径未测。作者静态必要Source、reader R5–6/9 Source/owner/PRE通过；实际写后核验见当日REVIEW，非release/部署证明，未本地复现。
- `SF-2026-MIMO-CODE-2695` — Daily2026-10-22；[PR2695](https://github.com/XiaomiMiMo/MiMo-Code/pull/2695)精确a7440d的完整spec、processor与事件回归测试必要域。3+2+2=7，仅采用part reset/identity/tombstone边界，保retry-safe/no-side-effect原资格、不改预算/消费者真正删除语义、耗尽error shell；不授任意网络故障收敛或effect重放。作者必要Source与reader R5–6/9 Source/owner/PRE通过，实际写后核验见当日REVIEW，未本地复现或部署。

- `SF-2026-QWEN-CODE-RELEASE-20261026` — `live1027_china`，Daily2026-10-27补Oct26 nightly，同一Qwen家族，正文INPUT/PACKAGE/CHECKPOINT为三个独立定位binding而非三家族。精确tag commit`8d14dd966cff397c600da66302c54ac87f286904`，PR15449/15333/15389/15490的Englishcore/直接反侧、tag版design与§7列明actualsource/tests必要域；原15369/15261通用longterm原则已有具体承载，版本资格仅报告。仅采safe-boundary指导消费/冻结参数发信权、intraTurn canonical capture/currentowner publication、effectiveconfig pin/bind/unknownbarrier；保SQLclaim非exactonce、scriptwritten非human-author、stop非withdraw、FS effect不随staleguard撤销及partialpackage/fault/platform限制。未跑代码/测试、攻击或复现，不授完整212files/恢复底座/生产验收；PRE/真实SAVE/POST按本日唯一reader实际记录，不由本注预签。

- `SF-2026-ARXIV-2611-00051` — Daily2026-11-04；[TenonAgent exact-v1](https://arxiv.org/html/2611.00051v1) §3–5/7及必要B/D.1–D.3，2+2+2=6，恢复/安全受影响域深入；`nov04_source_slice`实际首次必要Source与actualowner，root R166逐字PRE。仅驻留footprint回收与未来增长控制分责、restricted action-boundary恢复资格；保先export/commit再destroy、失败resident-only或block、gate非reclaim/硬cap、采样迟滞/余量及全部生命周期费。有限burst/attempts不授持续负载、任意tool或外部effect安全，未核代码/实机复现；本人实际SAVE后完整自读新增段、直接两肩与本注；实际POST待root，不预I或日级完成。

- `SF-2026-ARXIV-2611-00689` — Daily2026-11-04窗Nov03，2+2+2=6；`nov04_source_slice`首次必要[slice40 exact-v1](https://arxiv.org/html/2611.00689v1) §4.2–4.3 envelope/intake、§5 setup/data、§6.2配对bundle及6.3测量撤回/6.4审计、§7队列/人工handoff/费用与limits、A关键instrument纠错必要域。仅context可见与recipient核open-request/ref的wake资格分责；保bundle未隔离、调整p=.057/参与筛选/版本混杂、reply死锁反侧、可审计不等防御及全部context/恢复/审计费。后建binding/治理不冒早期controlledstudy功能，field无control/费用漏coordinator-reviewer不授净收益。未核全附录/代码或复现；root窄PRE后本人实际SAVE并完整自读新增、直接两肩与本注；实际POST待root，不预I/DAY。

- `SF-2026-ARXIV-2611-05139` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.05139v1#S3)，2+2+2=6；sole S96原证权限/实际gap深入/S97完整PRE；仅frozen跨task指导与same-run tasklocal edit lifecycle，保ABC非逐edit因果/privilegedaudit非无泄漏、H1probe可执行/middleware非全RO、harnessload rollback非effect rollback、持久edit/密checkpoint反退与全费。作者亲读实际完整双肩接受窄SAVE/fullselfread，sole实际POST只据后到本日记录，不预I/DAY；未核实现/复现。

- `SF-2026-ARXIV-2611-04277` — Daily2026-11-05窗Nov04；2+2+2=6；sole S114 exactv1 §3–4/A–C/E–G必要与actualharness人口gap深入，S115完整两段PRE；作者实际读组合平衡population全前肩/外置controller两全后肩及Ch83交接接受。仅固定pool全fail才freshreset替组/当前policy profile与回base-v-route分责，保generatingcontext/tokenmask、retainedEG非总效率/训练全费、oracleunion/外部harness绝对退步；非授权或通用迁移保证。未核全案例实现或复现，窄SAVE/fullselfread后sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-03772` — Daily2026-11-05窗Nov04；3+2+3=8；sole S120 exactv1 §2–3/5/A3–4/B/D1,D3–6/E2–3必要与hostgrant/三值scope实际gap深入、S121完整两段PRE；作者实际读biconditionalgate全前肩/tenantoutofband两全后肩及Ch83交接接受。仅proposal/编译收紧与冻结effectgate/闭合decoder分责，保delivery预定三义务/失败allowlistfallback非整体failclosed、可信proxy/key/validator、mock明文合法-v-TLS未知Defer/egress子集、0overkill非任务成功/普遍安全与全费。未核实现或复现、不存/执行recipe，窄SAVE/fullselfread后sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-04100` — Daily2026-11-05窗Nov04；2+2+2=6；helper S150 exactv1 §3–7/9/12–14必要与可靠性反侧/actualgap深入、S151完整两段PRE；作者实际读intake完整前肩/页面参数发信权完整后肩与Ch83交接接受。仅exactfields-v-prosekeeper/endturn durablewait及conditional timingrecheck，保advisorypolicy/fullreplace无CAS、9/250miss/3fail写done、externalwatcher更便宜/note总费反侧/单harness和全费；非无漏wake/跨组织硬授权。未核artifact/production或复现，窄SAVE/fullselfread后sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2026-KIMI-CODE-TURN-ITEM` — Daily2026-11-07；官方canary `@moonshot-ai/kimi-code@2.6.0-canary.20261106115820-bc6fa89`，target `bc6fa89a759a15fa0a92a10b9ffb2180b7545655`，Nov06发布事件；PR4663于Nov04公开、Nov06合并，不冒机制首次。1+2+2=5；仅两投影单fold、稳定item身份与replay barrier的实际gap深入，作者约3600历史对照非本项目实测；不授effect exactly-once、完整记录修复或兼容保证。完整PRE、实际保存/自读及非writer POST按本日记录，不预签日级完成。

- `SF-2026-KIMI-CODE-2-6-0-RESTORE-GATE` — Daily2026-11-13；[2.6.0正式发行](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.6.0)为Nov12事件，[PR4848](https://github.com/MoonshotAI/kimi-code/pull/4848)于Nov11公开、Nov12合并。固定commit `9ae2757d0385ca255ce3ca4bfd2babe6d31b0539`的Loop、runGate与局部回归测试支持恢复前取得并跨异步持有operation lease的边界；PR描述中的begin不替代实际acquire/finally实现。只静态核验，未运行测试；作者完整并发suite仍有失败，不据局部通过声明生产恢复、跨进程安全或外部effect exactly-once。

- `SF-2025-ARXIV-2512-04367` — Daily2025-12-06补Dec05；exact-v1§3–6/T1–6本人标准/安全必要及R23/28独核，2+2+2=6，session两访问面/display-v-action具体gap必要深入。保未披原子takeover、secret/egress/销毁责任、有限HITL/14easy/均值非SLO及全费，不采racefree/全安全/生产性能；未核SDK/代码/复现。PRE/SAVE/fullselfread/actualPOST只本日后到层。

- `SF-2025-ARXIV-2512-06721` — Daily2025-12-10补Dec09；原2+2+2=6，writer exact-v1 §4–6标准必要；仅lowcost cue/模型反馈-v-capture/need/display三时点具体Ch84差额深入。保首版33.4/16.8/15.5、CABLite300-v20人6025sample/5s标签、Jetson/AR/5–60s与全费；不采完整冲突调度/无cloud或effect安全，未核全图像素/代码复现；完整PRE/SAVE/fullselfread/solePOST以后到事实。

- `SF-2026-ARXIV-2611-21129` — Daily2026-11-18窗Nov17；exact-v1 §3/4.1–2/4.4/5.4/7必要，2+1+2=5，仅 request site authority 与 session/turn 记录差额深入。保 catalogue 漂移无通用协商、default workspace 警告/路径不等资产、connect timeout 非取消、L4 prompt 非修好/L5未实现、仅作者 regression/无concurrency或repair收益及全部费，未核代码/复现。主锚 S4.SS1 已实际核；PRE/SAVE/POST依本日实际记录。

- `SF-2026-QWEN-CODE-SEP08-RELEASE` — Daily2026-09-09 补 09-08；[正式版](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.1)、[同日夜版](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.0-nightly.20260907.f1ed3bc31a)、[#11207 设计与维护者对照](https://github.com/QwenLM/qwen-code/pull/11207)。2+2+2=6，此处只收所有权迁移、per-session 写入/接续 fencing 和独立 Live 发布资格；旧 owner 检查是首次运行时创建而非持续探测，混跑顺序与退出协调仍影响可用性。所测为双 Linux daemon 共根和确定性 mock provider，不授原生 Live、完整回滚、跨主机锁或真实 effect 恰好一次；本项目未运行对照。书稿范围及增补复核见当日日报。
