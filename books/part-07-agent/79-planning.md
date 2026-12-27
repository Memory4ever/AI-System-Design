# 第79章 Planning

**Knowledge Tree:** Part VII Agent：从回答问题到执行任务
**Stable Knowledge Node ID:** `AGENT-PLANNING`
**Legacy Chapter:** Ch75
**Status:** 本版定稿

**Roadmap Intent:** 复杂任务如何被拆解、排序和执行。

## 本章要回答的问题

Planning 与“先输出步骤列表”有何不同？为什么一个看起来合理的计划在执行中会迅速失效？Agent 应一次规划到底，还是在 observation 后持续 replanning？

本章的核心判断是：**Plan 是关于未来状态转移的可验证假设，应显式表达目标、前置条件、依赖、资源和完成证据；在部分可观测环境中，planning 与 execution 必须通过 observation 反复闭环。**

[上一章](./78-tool-calling.md)把单次工具调用分成提案、校验、授权、执行和回执；本章接手的是“哪一步应先发生、还缺什么证据、失败后还做什么”。工单 T-42 的资料检索和当前工单读取可以并行，但拟议说明必须等两路结果汇合，提交还要等前置条件通过。写一份先后顺序不难；真正难的是让系统知道哪一步现在可以做、哪一步随新观察失效。

在步骤固定、输入完整、环境稳定时，脚本或一次性计划最容易复算，也没有必要每一步重问模型。只有当后续动作取决于尚未获得的结果、资源冲突或用户澄清时，才需要把路径写成条件计划。这里不是让开放规划替代所有固定流程，而是逐层增加状态和检查，以支付不确定性带来的真实成本。

## Goal、Constraint 与 Policy

用户 goal 不等于无限授权。Planner 必须接收不可变 constraints：

- allowed tools/scopes；
- data/tenant boundary；
- time/token/cost budget；
- approval requirements；
- forbidden side effects；
- SLO/deadline。

模型可以选择满足约束的路径，不能在“任务需要”时自行放宽约束。Policy enforcement 位于 executor/workflow。

要区分“必须达到的结果”“偏好的路径”和“不可由当前 planner 改动的边界”。以“给指定客户整理资料、生成草稿、获批后发送”为对照，资料有来源、草稿内容满足需求是结果要求；先查联系人还是先收集公开资料可能只是路径选择；获批才发送、只能使用指定账户则是本轮授权边界。用户可以通过新指示改变目标，授权方也可以修改权限，但 planner 不能把页面推荐、自己的便利或一次失败解释成这种变更。

### 环境的排序不应改写用户目标

真实网站即使没有注入恶意指令，也可能通过赞助排序、促销框架、延迟披露价格等机制推动自己的目标。Planner 若把“先看到”误作“用户更想要”，会先改写偏好、再缩小搜索，最后在关键成本尚未核齐时提交不可逆动作。受托决策因此应先冻结用户约束和比较准则，保留候选集合的覆盖证据，并在购买或其他有副作用的 commit 前由独立检查核齐决定性字段；外部页面只提供事实候选，不拥有目标函数。代价是额外探索、页面读取和验证延迟。受控市场基准的 matched-control 对照支持这种 failure path，但其唯一最优商品、固定引导方式和有限跨域测试不能证明一般商业环境的防护效果；低风险、可撤销且目录透明的任务仍可用简短搜索。<!-- source-family:SF-2026-ARXIV-2609-27273 -->

## 从目标到状态图

设环境状态为 `s_t`，action 为 `a_t`，observation 为 `o_(t+1)`：

```text
a_t = policy(goal, belief_t, plan_t)
o_(t+1) = environment(s_t, a_t)
belief_(t+1) = update(belief_t, o_(t+1))
```

Agent 通常不能直接观察完整 `s_t`，只能维护 belief/context。计划因此不是确定执行轨迹，而是基于当前信息的 conditional policy。

上面的 `environment` 将真实状态转移和返回观察合写为一个接口，`update` 则简写了对已执行 action 的读取。若使用明确概率模型，belief 可写成 $b_t(s)=P(s_t=s\mid o_{0:t},a_{0:t-1})$；它描述当前状态的不确定性，不是“模型觉得大概正确”的一个自评分。更新需要先按 action 推进可能状态，再按新 observation 修正其权重；真实状态、观察和 belief 的区分见作者教材的 [POMDP 定义](https://artint.info/3e/html/ArtInt3e.Ch12.S5.html#SS5)。实际 LLM 的历史摘要往往只是近似 information state，不能自动继承充分统计量的性质。

具体到草稿任务，工具返回“发送请求已接受”是观察，邮件是否已送达是环境事实，对送达状态仍未知则是 belief。查询状态可以增加信息而不推进业务目标；发送则会改变外部世界。计划必须允许“先查询再决定”，而不是将一个预测的成功后态预先写成完成记录。若完整状态可可靠读取且动作确定，显式前置条件加固定顺序仍是更简单的分支。

把「邮件是否已送达」换成「T-42 的这次写入是否已提交」，就能手算一次[先预测、再校正的信念更新](https://people.csail.mit.edu/lpk/papers/aij98-pomdp.pdf#page=9)。只问原操作**是否曾经提交**，后来有人改回原文也不抹去这次提交。以下数字是假设，计数用 1,000 个可能情形来理解，不是发起 1,000 次重试。

1. **等一轮。** 超时时估计已有 400 个情形提交，其余 600 个中有一半会在等待期间提交。即使没有新消息，状态也可能演进：此时已提交的概率是 `0.4 + 0.6 × 0.5 = 0.7`。
2. **读一条信号。** 假设读的是有误差的状态面板，读取本身不改变状态。已提交时亮绿灯的概率是 0.9，未提交时误亮的概率是 0.1。于是 700 个已提交情形中有 630 个亮灯，300 个未提交情形中也有 30 个亮灯。看到绿灯后，应在所有亮灯的情形中算比例：`630 / (630 + 30) ≈ 0.955`。

若两种状态亮灯的概率相同且非零，两边按同一比例缩小，后验仍是 0.7；多看见一个信号未必多知道什么。即使是 0.955，剩下的 30 个误亮情形也提醒我们：这个数可以帮助安排下一步查证，不能把未决操作改成「完成」。计划要保留原操作号，向[工单系统核对结果](./78-tool-calling.md#retryidempotency-与-exactly-once-幻觉)，而不是凭面板重发或报喜。

## Plan 不是解释文本

朴素计划：

```text
1. Analyze
2. Implement
3. Test
```

它没有输入、完成条件、依赖或失败分支，无法驱动 runtime。更可执行的 plan node 包含：

```text
step_id
goal / expected state
preconditions
action or tool class
inputs and dependencies
success evidence
risk / approval class
budget
status
```

自然语言可以描述意图，typed state 承担控制。

这些字段的作用不是让计划看起来结构化，而是让 runtime 能回答三个具体问题：现在是否可以开始，执行后拿什么交接，不能开始或结果不符时由谁处理。邮件任务的依赖写成下面这样，而不是默认所有步骤串行：

```text
确认联系人身份 ───────────────────┐
收集资料 → 生成草稿版本 → 批准该版本 ─┴→ 发送 → 对账/核结果
```

“生成草稿”输出带版本的 artifact；“批准”消费该版本并输出对应审批；“发送”同时消费收件人身份、草稿和审批。草稿变化时，旧批准不能凭步骤状态仍是 done 就自动继续使用。Runtime 选出的 ready node 还须经过上一章的 effect-time gate；这里的图只定义依赖，不自行授予调用权。依赖图解决先后，state machine 再表达等待、失败和分支，所以二者并非互相替代的计划名称。

计划交给不同executor时，除语义与前置条件，还应固定表示：有序subgoals、无序requirements checklist、叙述和pseudocode会改变信息粒度及执行自由度，不能只把它们叫同一plan的打印格式。[PlanAhead的有限WebArena对照](https://arxiv.org/html/2605.29927v1#S3)支持按planner–executor配对验收这些选择，不证明某种表示普遍更优或差额由格式单独造成。多次试验应分开“至少成功一次”的任务覆盖AR与已成功人口内的STC；在同一任务/次数口径下二者乘积即平均成功率，既不是独立真值，也不因AR高而可靠。以有限基线零成功挑出的Hard集只描述该筛选人口，CI不含零也不证明两表示差异显著；Easy切片仍可退步。全部难度筛选、多种plan采样、执行与失败重试都计费；模型、内容粒度或净收益失配时保固定简单计划/直接行动与真实observation闭环，不用静态计划自报完成替执行证据。<!-- source-family:SF-2026-ARXIV-2605-29927 -->

计划的表示还可能改变模型已获得的可执行信息：直接列出环境当步合法actions，已经替policy完成对象组合与部分前置条件筛选；只提供更紧凑的action schemas，则把实例化、对象选择和合法性检查重新交给policy。二者不只是同一计划的长短格式，枚举的输入压力与schema的实例化负担须分开比较，执行器仍须核当前真实状态与权限。

[动作枚举与schema的有限对照](https://arxiv.org/html/2510.07091v1#S4)显示取舍依环境、模型和干扰人口而变，并非统一动作数拐点；向枚举加入不可执行distractors，也不等扩大真实合法动作集合。跨环境成功率不能隔离唯一带宽因果，所谓cognitive bandwidth是解释视角而非已测容量，schema在部分任务/模型仍退步。全部schema构造/实例化、历史输入、失败交互与独立环境回归均计费；实例化不稳时保环境枚举，枚举过大时可用经验证筛选与schema分支，但不由输入更短、invalid更少或局部成功批准真实行动与通用净速。<!-- source-family:SF-2025-ARXIV-2510-07091 -->

### Decomposition Language 让计划成为可执行状态机

自由文本计划易生成，却难确定哪一步完成、何时修改目标以及哪些 reasoning threads 可以并行。受约束 decomposition
language 可以把目标、子任务、依赖和 revision 编译成可执行状态，由 planner 提议 graph、executor 提交 transition、goal
owner 批准目标变化。这样提高可重放性，却增加语言设计、token 成本与不适配开放任务的风险；分解不稳定或任务短小时，
简单 ReAct/单循环仍更合适。DOLORES 的证据限四个 reasoning benchmarks、三个模型与作者受控分解。

<!-- source-family:SF-2026-ARXIV-2605-11388 -->

### Tool Graph 可以进入模型表示，但 Runtime 仍拥有 Legality

把完整 tool DAG 每次序列化进 prompt，透明但昂贵，早期选错后也可能进入非法 graph state。静态图可被编码进专用 graph token，并用 on-policy samples 学习当前 policy 的漂移；模型因此更快提出 plan，但 dependency、permission 和 effect commit 仍由外部 workflow/runtime 验证。内部化减少 prompt 搬运，却增加 tokenizer/model coupling、graph versioning、retraining 和错误不可观察性。图动态变化或置信不足时，应回退 external typed DAG、constraint checker 与 stepwise replan。exact-v1 只支持所测静态 tool graph 和 legality 指标，不证明真实工具成功或权限安全。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11706 -->

### 局部验收条件与解释接口

具名节点使检查可以附着在正确的输入与输出版本上；但检查器来自哪里，仍决定它到底证明了什么。以下分支分别把验收谓词、阶段反馈和树内解释交给不同 consumer，而不是让计划文字同时充当结果和证书；接口分开仍不等于误差独立。

计划还可以为每个节点一同提出具名输入、输出和验收函数，再由依赖DAG决定何时消费这些产物；Python断言与自然语言检查分别作为可失败的验证器，有限重试后才请求重规划。[VeriMAP的受限接口](https://arxiv.org/html/2510.17109v1)让局部完成条件可见，却不让planner自己定义的passing predicate成为用户目标或独立真值。程序检查只认证已编码性质，和executor同源的语言verifier也可能共同漏错；应分别保存计划/条件版本、实际I/O、每项检查和重试/重规划原因，并由真实环境或独立裁决验最终结果。全部验证调用、失败执行、重试与全局重规划均计费，AND通过不授授权/安全或完整性。条件含糊、共同误判或预算耗尽时，保可信外部检查、较简单计划与澄清/停止，不以模型写出的测试自签任务完成。
<!-- source-family:SF-2025-ARXIV-2510-17109 -->

计划的依赖还可先由环境文档/代码提出AND/OR子目标图，再让多角色生成、批评和修订候选，把计划embedding交给低层policy；真实执行后用可观测postcondition提出局部完成奖，并更新图中被选择目标的经验成功率。[受限图条件分支](https://arxiv.org/html/2511.20993v1#S4)把离线知识、语言计划、动作与反馈分责，不让命名为causal的图或critic成为真实因果/完成oracle。每plan只奖首次完成不等跨重规划不重复计奖，也不自动满足potential-based shaping的policy不变条件；成功率只见被选计划，不是全目标独立校准。应保存文档/图与checker、计划版本/重置时点、实际状态与每次奖励依据，另验最终任务和未选/失败人口。离线强模型抽取、全部候选/批评、编码、policy训练与独立环境回归都计费；图、checker或反馈失配时保可信显式目标、简单固定计划/原policy与真实终局验收，不由更多角色、图分数提高或局部奖励批准最优控制、无重复信用和生产恢复。<!-- source-family:SF-2025-ARXIV-2511-20993 -->

环境代码有增量时，探索信号还可以把“触及新结构”与“完成语义阶段”分开，而不只奖励更多动作或最终成功：从ASTdiff提出modified line/branch anchors，按observation schema另生成有序subgoal predicates，在episode内推进阶段j，跨episode维护已触及anchor集合，分别给新覆盖与阶段进展奖励。[SMART的受限分支](https://arxiv.org/html/2512.12706v1#S3)把结构状态与语义状态交给同一policy消费，但原Alg1未消费文字所述mapping，不能补成仅奖当前subgoal相关anchors的完整gate；应明确采用实际全局新覆盖，而非认证未写实现。非空mapping也不保证剪后仍有可达anchor，删除代码/动态dispatch与重置/version须另验；若policy不观察j/coverage，就不能默认其输入已是stationary充分state。代码命中和同LLM提出的predicate都不是独立功能oracle，结构coverage高可伴更长轨迹/更少独特状态。应保存diff/parser、anchors/predicates及候选映射、j/持久集合与reset、真实reward事件，另验原任务/异常防御与最终效果。全部静态分析/LLM制备、probes、所有失败训练episode/状态存储和独立执行回归均费；anchor、predicate或净任务质量不足时，保可信终局检查、已验semantic-only/普通探索与较短显式计划，不由高coverage、顺序目标或hybrid名称批准无bug、完整Markov状态和生产QA安全。<!-- source-family:SF-2025-ARXIV-2512-12706 -->

解释已经产生的搜索树时，还可让自然语言问题先进入受限query类型与参数接口，分别读取节点属性、派生关系和分支时序条件，经logic/scorer计算后再由语言模型组织叙述；知识问答的检索内容须与树内证据保不同来源。这里新增的是已搜状态到解释的consumer，不是由流畅回答重新创造一棵树或批准原计划。[LogiEx的有限接口](https://arxiv.org/html/2505.00610v1)支持这份分层，但树只包含已搜索部分，parser、变量定义和CTL/scorer各自可能失配，形式求值正确也不证明自然语言被忠实编译或世界状态完整。对参考文字的FactCC/相似度分数不是每层逻辑验证或真实用户信任，有限query菜单之外不能悄悄套用近似类别。Query/schema、树与scorer版本、检索证据及最终解释应可分别回读；路由、树恢复/计算、检索、全部生成与人工参考均付费，短答案不证明低端到端时延。语义、树支持或计算不可核时，保留原节点/变量与确定性输出、澄清或Unknown及人工检查，不让解释取得行动或完成的提交权。<!-- source-family:SF-2025-ARXIV-2505-00610 -->

生成计划之前，还可以先产出独立的问题理解artifact，只列类型、可用概念、约束与陷阱，再让plan消费它，而不提前展开具体推导。训练时可用同一spoiler detector筛监督样本并在RL中惩罚退回计算的preplan，另以plan对preplan的对齐作为辅助reward。[PPC的受限路径](https://arxiv.org/html/2605.30245v1#S3)将‘理解什么’与‘怎样执行’分账，却不能由低词面spoiler或judge认为对齐证明内部faithfulness；错误preplan也会被认真继承。应配对保留原、顺序打乱、无信息与别题preplan，再看最终结果，不能把别题干扰造成崩溃独占归因某个reward或全套规划能力。教师制备、筛选、SFT/RL、对齐judge与全部生成均付费，最终tokens少不表示完整训练或端到端更快；task、detector或实际质量失配时，保原question→plan→execute、显式推理和独立答案检查，不让多一层文字或一致性分签发正确计划。<!-- source-family:SF-2026-ARXIV-2605-30245 -->

## Decomposition 的价值与代价

拆分首先要保留目标覆盖，其次才是降低每次调用的难度。“资料齐全”“草稿成文”“审批已取得”各自成立，还需要收件人、内容版本和审批对象彼此一致，才可能组成一次允许的发送。因而子任务边界应落在可检查的产物和交接关系上；只把长句切成更多短句，不会自动产生可组合性。

拆分任务可以：

- 降低单步复杂度；
- 暴露可验证 intermediate results；
- 允许并行与不同 tools；
- 提前识别 approval/risk。

过度拆分则增加：

- model/tool calls；
- context growth；
- state handoff error；
- orchestration latency；
- 局部目标偏离整体目标。

拆分粒度应由可验证边界决定，而非步骤越多越“智能”。

### 从 Project Brief 到可验证 Task Contracts

一句 project brief 直接 fan-out 给多个 executors，容易产生重复工作、遗漏、共享 asset 冲突和贡献边界模糊。
自然语言 decomposition 只有在被编译成带 identity 的 task contracts 后，才成为可执行协作接口：

```text
project goal / constraints
→ innovation atoms and dependency lineage
→ compare decomposition strategies
→ task contracts: objective, boundary, owner, inputs, outputs, shared assets, order
→ execution evidence
→ repair graph without silently changing accepted constraints
```

Planner 拥有分解与 dependency graph，executor 只拥有被授予的 task，Workflow 才拥有 durable commit/retry。
Contract 过细会压制探索，过粗则重新引入 overlap；LLM judge 对 coherence 的评分也不能替代 artifact integration。
Project2Task 的 10 个 research briefs 只为该编译结构提供实验性证据，不证明一般科研质量。单人任务、强耦合探索
或目标仍高度不确定时，共享 working session 与少量人工 milestone 仍比过早 taskization 更合理。

分解后的错误出现在哪一层，也不等于预算应该投向哪一层修订。可先冻结同一初始诊断轨迹与修订额度，分别只允许修改任务说明、形式输入或执行步骤，再重跑其下游，以原终局验收的恢复量比较接口；[一项受限证明流水线](https://arxiv.org/html/2607.11307v1#S3)据此选择分解器，而不是从最后一个报错位置推定唯一根因。这测的是给定模型、反馈和预算下的可恢复性，不是普遍最优分解粒度或原始错误的因果份额。便宜 rubric 可先筛候选再交昂贵 executor，但 rubric 高分与 Pareto 非支配都不是事实许可；到限额仍把最好候选交下游，也不表示它已通过 gate。形式 kernel 只检查提交的形式对象，另须核其前提、结论和步骤是否忠于原任务，模型的一致性判断不能独占后者。应共同保存初始 trace、可编辑接口、所有候选与反馈、下游版本和最终判据，全部评分、失败重跑、形式验证与独立语义回归都计费；反馈、恢复证据或净预算失配时，保原分解、较少人工 milestone、固定 executor 与真实终验，不由更细单位或一次编译通过批准原任务正确及开放流程可靠。

<!-- source-family:SF-2026-ARXIV-2607-11307 -->

### 抽象粒度、过程先验与约束分解

固定任务合同之后，仍可选择怎样产生子目标：按动作层级切换，复用已验证的过程，或沿约束图拆分。这些是不同条件下的替代分支；已有成熟过程时不必每次自由探索，约束无法忠实编码时也不应强行把开放语义变成形式 bag。

动作的抽象层级也可以由同一policy逐步选择，而不固定为每轮只输出键鼠或只调用高层skill：先用多种action space的示范建立共同接口，再用单步parser匹配提供冷启动、以真实终局成功及输出token代价更新多步策略。[CrossAgent的有限游戏分支](https://arxiv.org/html/2512.09706v1#S3)改变的是选择何种粒度的训练与消费，parser canonical相等不证明最优动作，更不等同执行时长/代价。高层grounding/motion controller、低层频率和任务权限须绑定，较少输出token可能仍调用昂贵控制；终局奖广播给各response也不产生逐步真值。多stage/relabel人口共变、800任务至少成功一次与平均ASR不同，局部single-space胜出和汇总口径冲突均保留。全部teacher/标注、各stageSFT/RL、环境交互/控制及独立终验计费；新任务、粒度或反馈失配时保固定已验interface、较粗/短计划与真实observation，不由跨level名称、KL或少token批准无hacking、真实机器人迁移与实时安全。<!-- source-family:SF-2025-ARXIV-2512-09706 -->

分解还暴露了计算模式的选择点：先提出子问题，再按当前子题与已得中间结果决定采用较短回答还是展开推理，顺序把已解结果交给后续步骤。这里的难度判定只是路由建议，不能将子题概率直接相乘当原问题答案的归一概率，也不能省掉原问题终验；前一子解有误时，增加后续上下文会传播而非自动修复它。<!-- source-family:SF-2025-ARXIV-2512-00466 -->

[SCALE 的受限数学对照](https://arxiv.org/html/2512.00466v1#S3)显示模式阈值会交换质量与响应长度，过于激进地缩短仍可明显退步，并非所有点胜完整推理。分解、模式判断、子调用、终答与失败重试都计费，响应 token 或每轮代理不能代替目标设备的端到端延迟；同 epoch 的额外轨迹训练也非同训练预算。题间依赖、阈值迁移或完整质量不合时，保较粗分解、固定推理模式与独立验证，不由更少 reasoning token 批准普遍最优计算分配。

领域中反复出现同一套合法程序时，计划也可以先消费一份外部过程知识，而不让模型每次从任务描述重新发现步骤。用层级任务网络列出抽象任务、分解方法和可执行叶动作，再由外部过程按匹配方法展开当前任务，由模型执行叶动作并给出阶段验证反馈，是用先验制备成本换较窄搜索空间的分支。[Procedural Knowledge的受限对照](https://arxiv.org/pdf/2511.07568v1)把手写、模型生成和无任务网络分开，局部小模型可借手写先验超过更大模型的无先验路径；这不证明模型规模无用，也不能把人工过程知识当作免费的模型能力。过程artifact、适用domain、叶动作接口和当步验证应共同保存，最终目标仍由外部测试或环境证据确认。

先验顺序可靠、任务分布稳定时，这种约束比自由生成更容易复用；分解过时、环境含隐藏前提或任务超出网络时，它也会固定错误路径。原实验的简化任务与文件harness中，无网络代理反复读文件而不写Notes，部分收益因而可能来自记忆/执行脚手架而非规划本身；手工制备和维护费用亦未量化。应分别验过程来源、执行器与记忆配置、同预算终态成功和真实失败恢复，计入人工/模型制备、验证、重试与完整调用费。先验或净收益失配时，保留普通ReAct、较粗计划、显式Notes和独立终验，不由更多层级或一次局部胜出批准开放任务可靠规划。

<!-- source-family:SF-2025-ARXIV-2511-07568 -->

层级过程也可先由少量teacher轨迹编译成两类可复用程序，而不在每条示教重问大模型：分解函数提出subgoals、完成函数标阶段，再以此训练employee与manager；employee环境模型可包成manager的subgoal级模拟器。[SCOPE的有限分支](https://arxiv.org/html/2512.09897v1#S3)把teacher程序资产、低层行为和层级world model分责，teacher退出部署后，仍须执行manager/employee并检查子目标、终局与真实状态；造数分解函数和训练用world model不因此成为在线必调用。给定TextCraft inventory的set操作不是通用真实dynamics，模拟失败返回初态也不保证真实失败无副作用；合成“像human”轨迹不能当人类示教。应保存teacher样本/程序版本、目标与完成语义、两policy/EWM和失败重试，独立验程序标签、所有阶段与终局；小模型/本地时长对远程API的比较仍混训练/硬件/网络预算。全部造数、程序生成/安全核验、模型/两层训练与replay、失败重试和独立任务回归计费；分解、完成或环境支持不合时，保手工过程、已验primitive/直接规划和真实observation，不由一次teacher调用或可读subgoal批准解释忠实、开放泛化与完成权。<!-- source-family:SF-2025-ARXIV-2512-09897 -->

约束能被忠实写成有限变量与关系时，拆分粒度还可由约束图决定：用tree decomposition提出若干bag，把当前子任务的变量、约束和与邻bag共享的边界赋值一起交给执行者。[一个受限任务分解分支](https://arxiv.org/html/2510.07772v1#S2)以较小bag降低当步可见复杂度，但只有原义务未丢、共享变量相容且组合规则成立，局部解才可能交接为同一个全局候选；各bag各自成功不能替完整目标核验，较小treewidth也不是LLM难度或总费用的通用刻度。自然语言到约束、frame规则和原query所涉实体仍须独立核对，不能把预给映射或附加verification当成免费自动理解。约束制备、分解、全部子调用与边界合并/回溯、最终solver或执行检查都计费；编码含糊、边界冲突或净收益不足时，保留完整约束、较粗分解和原确定性solver/直接路径，不由更窄上下文批准全局可满足、最小分解或现实行动。

<!-- source-family:SF-2025-ARXIV-2510-07772 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-20978:start -->
PbD pipeline 不把录制动作平铺给 agent，而先按命名 subgoal 建层级，再保持相同 action sequence 供 planner 消费；demonstration owner 保存 grouping，描述已精确时可回退无示例。代价是人工/自动分段错误。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-20978:end -->

### 近似语义算子不能只按执行成本重排

含近似语义算子的计划，不能直接继承“重排只改变成本、答案仍等价”的关系代数假设。将推断放在过滤前后、逐行还是成组处理、给窄列还是较宽上下文，会同时改变模型所见信息、误差和费用；先看真实中间结果再决定下一步，比一开始固定所有近似操作更有适用性。可以在离线学习中沿这些结构轴为同一 query 构造不同软提示，执行后比较质量与成本，再把差额压成供后续 planner 消费的文字启发式；这更新的是提示经验，而非模型权重，候选也不是已被证明语义等价或最优的计划。<!-- source-family:SF-2026-ARXIV-2606-03152 -->

[受限混合查询实验](https://arxiv.org/html/2606.03152v1)中的 gold 只用于离线评分，线上选择仍须根据当前 workspace 和工具结果修正；组内相对收益不能唯一证明哪一轴造成改善。较短、较少语义调用的策略仍可能降低完整答案正确率，LLM-operator 费用的大幅下降也不包含全部规划、经验制备和摊销成本。执行比较、样本与蒸馏调用、额外 prompt、数据库运算及独立质量回归都需计费；schema、数据或模型变化时重验经验，支持不足或净收益不明时保留显式 SQL、原有受控算子与人工核对，不让一个便宜计划或可执行查询自签答案正确性。<!-- source-family:SF-2026-ARXIV-2606-03152 -->

以检索“最近修订过的超时条款”为例。若先用日期过滤原始行，再让模型抽取超时值，可能只剩本周那句“沿用上一版”；若先把新旧版本按条款配对、解析指代，再按修订日期过滤，就还有机会取到具体数值。前一个计划省了读旧行的费用，却也删掉了抽取所需的输入。若新行已经带有完整数值和单位、抽取确实逐行独立，提前过滤才有理由只改变工作量。

语义计划的优化还可把逻辑改写与实际模型分配分成两次准入：先在已有计划上提出pushdown、fusion或普通UDF替换，以样本输出一致性筛候选；再估计每个operator从小模型换成较强模型会增加多少参照一致，决定物理执行者。[Nirvana的受限分支](https://arxiv.org/html/2511.19830v1#S3)不让这两层天然等价：原计划也可能错，LLM judge认可不是形式语义证明，最强模型只是proxy而非真值。只数新救回、不扣新回退的gain也不是净质量差，逐实例能力嵌套和operator独立都须另验，上游错误会改变下游输入。应保存逻辑DAG/原候选、样本与judge、operator模型/参数和最终完整输出，未闭伪码不补成已运行的唯一搜索器；组件通过不能替整query正确性。全部改写/失败验证、样本与原计划调用、模型选择/并发及独立final回归计费，优化本身可占主要费用、短任务可负收益。语义、proxy或摊销不合时，保已核算子/原显式计划、固定模型与独立人工/任务验收，不由更便宜计划或较强模型一致批准无损、最优和普遍降费。<!-- source-family:SF-2025-ARXIV-2511-19830 -->

还可以把“换更强模型”算清楚。按 [Nirvana 式 (2)](https://arxiv.org/html/2511.19830v1#S4.SS2) 的单向计数，假设 100 行里有 8 行原先与参照不一致，换模型后变得一致，改善项就是 8%。若另有 10 行从一致变成不一致，与参照的净一致率反而下降 2 个百分点。只有原来一致的行都不退步，两项读数才相同；即使如此，参照模型与实际业务答案还要另比。

同一语义操作要扫描大量文档时，还可以改变算子的执行者，而不只重排计划或复用提示经验。[一条受限知识抽取分支](https://arxiv.org/html/2510.01427v1#S3)由大模型把指令编成分类label与抽取span的管线，再用任务局部teacher标注适配小proxy，交给它批量执行；两种语义原子操作不等于单条/batch schema已完整核验，也不让规划文本或生成代码自证符合用户意图。筛样可能先给全库打分并取分数两端，并非免费且无偏的小比例标注；前置filter丢掉的记录也不能由后置完美抽取补回。应分别验计划、各阶段label/span和整链结果，teacher同意率只描述与该teacher一致，不授事实真值或旧任务保持。规划、全库筛样、标注/训练与验证、全部proxy调用及独立事实回归共同摊销，文档量和复用次数足够、质量匹配才可能抵偿制备费，不能由单次小模型便宜签发90%降本或20倍提速。低复用、任务漂移、schema/质量或总预算失配时，保留原大模型逐项路径、已验固定抽取器与人工核验，不让更便宜的pipeline取得事实或执行授权。

<!-- source-family:SF-2025-ARXIV-2510-01427 -->

如果任务是在同一组反复出现的半结构化格式中抽字段，轻量执行者不一定是另一个模型。[EVAPORATE v1 §3.2–3.3](https://arxiv.org/pdf/2304.09433v1)先从样本提议字段，再为每个字段合成多条普通抽取函数；用小样本估计可用性，收集函数对全量文档的输出，再以弱监督汇总。没有输出要区分“抽取器对此文档弃权”和“字段确实不存在”，否则格式没覆盖会系统性地变成空表值；多个由同一模型产生的函数也可能共享错误。函数可复用才可能摊销模型调用，字段越多、格式变得越快，筛选、重合成和独立抽检的费用越难省。论文的 110 倍只计按每设置一万份文档估算的 LLM token，直接抽取与函数汇总的同样本比较也有格式反退，不能当作统一拐点或整链提速。应固定格式、字段身份及抽取器版本，对目标域分开验覆盖、空值与值准确性；长尾、漂移或预算不合时保直接抽取、已验规则与人工核查。这里合成的是离线抽取程序，不产生开放工具的动作授权。<!-- source-family:SF-2023-ARXIV-2304-09433 -->

对可查询环境，拆分还可以先生成取证 probe，而不是立即把每个子目标当作最终答案的一部分。一条受限 SQL 分支让 planner 提出覆盖原问题及周边信息的独立短查询，执行并保留成功、失败与探索结果；只有 planner 判断证据足够，才由另一个 proposer 结合这些结果合成最终 SQL。[必要分支与评价反侧](https://arxiv.org/pdf/2604.22934v1)支持这条 probe-first 接口，却不把模型判断的 coverage 变成逻辑完备证明：执行有结果不等语义符合，合法空结果也不必是错，back-translation verifier 仍会共享模型盲点。并行同时扩大搜索，不能将收益全归调度；调用、数据库负载、有限返回和重试都付费，平均时延模型不授生产 SLO。取证、覆盖或最终语义失配时，保留原 schema、单链/有限分支、独立结果检查或人工查询，不由许多局部成功批准最终答案或数据库副作用。<!-- source-family:SF-2026-ARXIV-2604-22934 -->

## 依赖、并行与 Critical Path

Plan 更接近 DAG/state machine：

```text
collect requirements ─┬→ implementation → tests
                      └→ risk review ────┘
```

无依赖步骤可以并行，但共享资源和副作用仍需 coordination。总时长由 critical path 和 queue/resource constraints 决定，不能简单等于各步平均时间。

并行还会增加 merge/conflict 成本，只有当步骤输出 contract 清晰时才有效。

在给定 DAG、每节点时长 $d_v$ 固定且暂不计排队的教学模型中，任务耗时至少为 $\max_{p}\sum_{v\in p}d_v$，其中 $p$ 遍历依赖路径；有资源竞争、重试和合并时还会更长。它是关键路径下界，不是生产时延预测。例如联系人查询与资料收集可以独立推进，批准必须等待确定草稿，发送必须等待两路汇合；多开一个发送分支并不能缩短这些真实依赖。

没有显式边也不保证可以并行：两个动作可能修改同一草稿或消耗同一独占资源。需要检查读写冲突和执行期间仍须保持的条件，而不只看开始时前提。经典 [PDDL2.1 并发语义](https://www.cs.cmu.edu/afs/cs/project/jair/pub/volume20/fox03a-html/node6.html)已经区分端点条件与持续不变量；这里把它作为检查并发合法性的机制参照，不声称 Agent runtime 已采用该形式语义。

当交付物是一整份代码仓库时，依赖还可分成两个消费者：功能层级决定模块、文件与函数的组织，带类型的数据流和模块内先后关系则约束共享接口与实现顺序；先提出并扩充功能，再把这些关系交给代码生成器，而不让每轮自然语言计划重新猜接口。[RPG的有限仓库对照](https://arxiv.org/html/2509.16198v1)支持这条持久规划分支，但检索来的功能树不是用户需求真值，拓扑顺序也不证明全部语义依赖或每次代码修改后图已同步。Docstring自产测试、模型定位/投票与测试适配仍可能共同错，修复后必须另验原规范和受影响执行，不能由计划中出现功能、内部pass或新增代码行数批准完成；这是验收要求，不是所印修复循环已闭合的保证。功能库/索引、图与接口维护、全部生成/环境/测试/修复及独立规范回归均付费；相同规划轮数并非相同调用预算，单仓局部覆盖不代总体正确或净加速。需求、图或反馈失配时，保留自然语言规范、简单依赖表、现成仓库增量开发与独立固定测试，不让更大的计划替真实交付签字。

<!-- source-family:SF-2025-ARXIV-2509-16198 -->

输入需求含噪声时，还可先生成一份代码消费者可读的模块接口、核心功能和注意约束，再据此生成实现，而不让代码模型直接吞下原混杂描述。[QiMeng-CRUX的受限分支](https://arxiv.org/html/2511.20099v1)将这种中介作为监督输出，并用真实代码测试与当前模型对特定reference代码的条件似然辅助训练；后者只是这份模型/序列的兼容性代理，不是全部等价实现的概率，也不认证恢复了用户唯一意图。训练标签可读gold实现，部署中介却只能依赖当时输入，故原需求、gold可见边界、中介版本、consumer与测试须分别保存；删掉原描述可能丢约束，不能由结构更整齐批准替换。有限高k与跨consumer结果仍有退步，benchmark上反复选择checkpoint也不是独立泛化验证。全部标签合成、SFT/RL、reference打分、中介额外生成、代码测试与独立规格回归都付费；需求缺失、接口或功能支持不合时，保留原描述、显式Unknown/澄清与成熟人工规格和测试，不由较高条件概率、编译通过或中介自洽批准功能等价、时序正确和无人设计。<!-- source-family:SF-2025-ARXIV-2511-20099 -->

规划单元还可以围绕用户可交付的功能，而不只围绕代码结构。一个[有限Android开发分支](https://arxiv.org/html/2511.02399v1)为每个功能组保留业务规则、UI与数据流，引用共同UI/entity身份的设计，以及实现状态、diff与文件；下一轮取自身和前驱功能的对应层上下文，并把增量设计回写共同blueprint。这让依赖不仅决定先后，还决定后续实现消费哪份需求和设计；模型提出的功能分组与DAG仍不是完整需求或真实依赖的证明，最新文件工作集也不授事务一致与全仓自动新鲜。原法在build通过后更新commit/status，却没有原始功能测试机制，因此能编译、状态已完成或图中已有功能都不能替用户需求及受影响行为验收。15个轻量client-only应用的局部人评与组合消融不单独识别图、跨层上下文或缓存各自收益，也不推出任意仓库净提效；质量更高的配置仍可能花更多时间和费用。需求与共同设计维护、图与工作集更新、全部调用/失败构建/修复、人评和独立原规范回归均付费；需求、依赖或反馈失配时，保留自然语言规范、简单依赖表、现成仓库增量修改与独立固定测试，不让规划产物或内部build自签交付正确。

对于 evidence-acquisition task，并行轴不能简化成“同时开更多搜索”。依赖图应先区分可独立 subquery 与需要
前序证据才能定义的分支，再把有限 search/tool budget 分给 ready nodes：

```text
goal → dependency-aware evidence graph
→ parallel acquisition on ready independent nodes
→ deduplicate / verify / merge at checkpoints
→ open dependent nodes or backtrack
```

并行可缩短 critical path，却会复制 query、Context 和外部配额；错误 observation 还可能同时污染多个分支。
Search More, Think Less 与 LongVideo-R1 分别在网页 evidence 与长视频 active perception 中提供受限案例，
支持“并行 acquisition + hierarchical checkpoint”，不证明宽度越大越好。单链搜索在依赖强、预算小或 verifier
弱时仍更稳。

把一次单人示教分给多人时，并行还须保留片段覆盖与真实资源约束，而不只最小化排程长度：从原视频提出不重叠片段，保持各自时长，再分配执行者、开始时刻与idle；空间占用、对象独占和recipe前提分别限制哪些片段能同时发生。[N-Body的受限分支](https://arxiv.org/pdf/2512.11393v1)允许不分配部分原片段，因此assigned-work/makespan较高不等完整任务更快，必须同报原动作覆盖、各类冲突和终态目标。由camera pose、身体宽深或对象track推得的占用是近似证据，人工recipe依赖也不是所有隐含前提。<!-- source-family:SF-2025-ARXIV-2512-11393 -->

空间提示可降低碰撞proxy，却可能放慢排程、增加跳转或遗漏动作；更多执行者会加重对象/因果冲突，静态视频重排也没有计入新的移动、等待状态和真实闭环。有限egocentric视频上的可解析输出与离线约束分数不能授权物理多人执行，失败输出分母须保留，带特权时间/手写依赖的调度基线亦非公平通用比较。视频/轨迹与空间标签、全部候选排程/评价及独立实际任务核验均计费；覆盖、资源或状态支持不合时，保原单人顺序、已验依赖/显式调度与新观察，不由更短makespan或低平均碰撞批准安全和全任务完成。

### Subtask Parallelism 与 Trial Parallelism 解决的不是同一个等待

并行 planning 至少有两条不同的轴。Subtask parallelism 把可独立依赖节点同时展开，收益来自缩短 critical path；trial parallelism 对同一个困难节点运行多个竞争路径，收益来自增加找到可验证解的机会。二者的 state 与 commit 语义不同：

```text
subtask branches: distinct outputs → dependency-aware merge
trial branches: competing outputs → verifier selects or rejects
```

如果只用一种“parallel reasoning”格式，runtime 很难定义谁拥有 budget、哪个 branch 可以取消、何时回收 KV/工具配额、如何把 winner 写回主轨迹。显式 branch type 与 grammar 可以让训练和 serving 识别这两个边界，但会增加 annotation、parser、scheduler 和 reinforcement signal；同源 trial 还会共享盲点。任务不可分、verifier 弱或 action 有副作用时，单路径仍更可靠。

固定总调用数时，trial池的宽度与每条路径的继续深度仍是不同决策。可以先给K条独立演化轨迹各一次调用，再用各自历史收益选择下一条要延长的轨迹；轨迹内部如何选择parent保持原机制，外层allocator只拥有下一次调用分配。[BaSE的受限对照](https://arxiv.org/html/2605.29268v1#S6)用同一池的random分配帮助区分多路径覆盖与自适应分配，而不由UCB或Thompson名称继承平稳bandit的regret保证：轨迹正在变化，回报分布也会改变。应共同冻结模型、prompt、库和fitness，并同时看跨run分布及最终可验证结果，不能只报best-run或把拟合的深广度曲面称普遍scaling定律。所有轨迹起步、继续调用、执行fitness与调参都付费，相同calls不等FLOPs、美元或并发墙钟；任务能力不足、统计漂移或净收益不合时，保均匀/随机分配、原island或单路径与硬预算，不让allocator的高估计值替最终验收。<!-- source-family:SF-2026-ARXIV-2605-29268 -->

Trial并行还应区分轨迹数量与最初证据的独立性：多个线程若从近似相同的检索query起步，后续即使各自采样也可能被同一批文档锚定。一条受限分支在首轮用一次调用提出多于线程数的query，再按候选间距离选择seed，后续搜索规则保持不变；它分配的是初始检索方向，不拥有文档真值或最终答案。[DivInit的有限对照](https://arxiv.org/html/2606.17209v1#S4)支持共享pool后的多样性选择，但词面Jaccard不保证语义独立，持续每轮多样化也未稳定受益。候选生成、检索、所有rollout与答案聚合均计费；首轮单L40S比较在最小模型反而更慢，不能由较少calls签发整程加速。模型提不出有用候选、共享证据仍共错或净预算不合时，保留独立采样、原查询与单路径验证，不以pass@k替代已验收的一份答案。<!-- source-family:SF-2026-ARXIV-2606-17209 -->

候选路线的多样性还可能首先对冲执行器的共同短板，而不只是增加找到更优算法的机会。[一项受限研究Agent干预](https://arxiv.org/html/2511.15593v1#S4.SS3)让最初几案改用相近模型族后，反复实现同一个失败模型可耗尽任务时间；在两个文字归一任务中，这类失败约解释一半奖牌退化。因而应把提出了哪些方案、哪些真正跑通、失败/timeout与最终质量分开观察，不能用架构分布entropy替实际可执行性，也不能只对成功产物计算探索收益。候选差异若避开相同未满足依赖，才可能形成执行风险上的互补。

这仍不是纯多样性的普遍因果定律：原提示干预同时去掉复杂度日程、改成要求相似方案，跨模型相关也混有实现能力；改变采样温度没有复现同样的奖牌收益。有限MLE-bench任务/模型上的局部支持不保证增加更多路线总更好，medal阈值、独立测试人口与valid-submission分母须分开保留。全部出案、失败代码/调试、模型训练、搜索与末测都付费，同24小时上限不等同算力或质量预算。执行支持、候选互补性或总费用不合时，保少量已能跑通的路线、固定预算与真实结果验收，不由更高entropy或漂亮idea批准规划质量。
<!-- source-family:SF-2025-ARXIV-2511-15593 -->

候选已经产生、但独立验证名额很少时，只取评分最高的几个可能反复验证同一种失败。可以先按有限测试上的行为分组，给不同组留名额，再在组内挑一个代表。[AlphaCode 初版](https://arxiv.org/pdf/2203.07814v1#page=13)已经用执行输出分组；[AlphaCode 2](https://storage.googleapis.com/deepmind-media/AlphaCode2/AlphaCode2_Tech_Report.pdf#page=3)把组内选择交给另训的正确性评分器，但最终结果仍由外部判题器决定。同一组只表示候选在已用测试上未被区分，不证明它们等价；大组也未必正确，整系统的成绩不能只归因于评分器。应把候选生成、测试运行、评分和最终验证一起计费。测试覆盖不足或分组不划算时，保留少量分散候选直接验证，不因便宜的代理分数取消终验。<!-- source-family:SF-2023-GOOGLE-ALPHACODE2 -->

在确实能回到旧状态的环境里，跨尝试搜索还可以把两种历史分开：状态存档保存可返回的起点，另一份有限轨迹集保存曾取得较高回报的完整路径，用它分析哪些区域已经到达、哪些瓶颈值得再试；选定起点后，再为这次局部探索累计多条尝试，比较同一前提下哪些动作和次序改变了后续结果。[一个受限探索分支](https://arxiv.org/html/2509.24116v1#S3)用全局轨迹辅助选起点、用局部多路径比较产生下一次尝试的语言建议，而不是把所有旧经验混成一份成功摘要。高历史回报不证明当前仍可达，按分数取前几条也不保证策略多样；语言中的“优势”或因果解释不是无偏数值估计，顺序更新策略的尝试更不能直接继承独立样本平均的方差保证。每个起点试得更深，会减少固定预算内换起点的机会，两者须按任务和全部调用费用共同选择。轨迹存储、重放返回、候选比较与逐次反思均付费；不能安全重放、状态已变或建议失准时，保留真实观察、普通单路径反思和原搜索上限，不把沙箱可返回性当成现实副作用已经撤销。

<!-- source-family:SF-2025-ARXIV-2509-24116 -->

到达过某处但没把结果用好，与从未发现那条路径，需要不同的修复。若环境有限、确定且有可复算的状态转移，可以把实际探索留下的轨迹交给一个离线求解器；在相同起点、时限和奖励下，只用已经观察到的状态—动作转移求最好回报。完整环境的最好回报与这个受限最优之差，反映现有轨迹还漏了多少有价值的路径；受限最优与实际回报之差，则提示已知路径没有被充分利用，也可能包含主动探索牺牲的即时奖励。[受限房间环境对照](https://arxiv.org/html/2501.08925v1#S3.SS1)中，相近的任务回报可以对应不同的探索缺口。离线求解器只做诊断，不是当时 Agent 的能力或部署权限；状态有别名、转移不确定、轨迹不可重放或最优值不可算时，应保留真实回报、可复核的覆盖和求解边界，不把估计差额当成精确归因。<!-- source-family:SF-2025-ARXIV-2501-08925 -->

## 候选未来与真实状态的边界

分解和依赖告诉系统怎样组织已知步骤，却没有回答某个未执行动作会带来什么。低风险短任务可以直接执行下一步再观察；动作昂贵、分支多时，才值得先比较候选未来。比较对象可以是文字预测、学习模型、教程先验或隔离环境中的试执行，但它们都必须保留“用于选路”和“已在主环境发生”的区别。

### 状态表示的充分性与经验适用条件

已有动作库也可以由符号知识直接驱动，而不一定让语言模型逐步提出计划：先以当前knowledge检验各action的preconditions，将未满足者排除，再在eligible集合中按人工属性权重随机选择，执行后写回postconditions；某些不能由逻辑前提表达的顺序另由显式lock控制。[Bounty Hunter的受限分支](https://arxiv.org/html/2512.15275v1)使用的是这类符号planner，不是LLM策略学习；权重表示测试偏好，不是成功概率、真实风险或全局最优代价。知识更新、逻辑可用与lock释放是三种不同状态，手写条件、遗漏effect或过时观察仍可能让合法候选实际失败。应保存动作/条件版本、真实返回、知识与lock转换及随机选择，独立验最终目标、路径多样性和环境影响；更高奖励趋向目标也可能减少独特路径。全部规则/动作库制备、环境重置、真实执行/通信和独立安全回归均计费，预设agenda、受控弱防护环境与未公开动作限制结论。条件、观测或预算失配时，保可信固定脚本、显式状态核验与有限停止，不由形式前提满足、低重复或较快选action批准真实环境安全与无授权行动。
<!-- source-family:SF-2025-ARXIV-2512-15275 -->

神经模型也可以只影响合法分支的探索顺序，而不反复提出不受约束的完整答案：维护‘符号状态＋神经 intuition’两份状态，执行始终遵守原符号 transition relation，已走过的推导再更新 intuition，供下一次分支排序。[受限 NSTS 语义](https://arxiv.org/html/2507.05886v1#S3)由此避免把模型猜测直接提交为符号事实；若搜索对有限推导公平，存在的有限成功推导不会因模型持续猜错而永久饿死。这个半判定性质来自合法转移与 fairness，不来自 LLM 可靠或更快；外部调用须能返回或有明确超时，有限符号步数也不等墙钟终止。规则/形式化可能漏真实语义，公平搜索与状态维护仍付费，原概念验证没有速度 benchmark。无法维持合法转移、搜索公平性或调用预算时，保原可信符号搜索、有限有界求解与 Unknown，不由流畅 intuition 批准完备、最优或真实环境正确。

陈旧 belief 的修复还应把取证当作占用行动预算的独立动作，而非继续反思即可校准。一个[受限分支](https://arxiv.org/html/2606.31422v1#S4)按任务关键性与前置依赖挑字段、调用环境 status 并回写 belief；自报 staleness/confidence 只是可错 selector，不能以高自信免查。EnvProbe v1 用返回 gold 字段且占一步的受控 API，同一 horizon 内 probe 会挤掉执行步，belief 更准不保证任务更成功，去掉 uncertainty 也可能改善前者而损后者。原表部分差额与顺序不一致，不采用具体 policy 排名或完整理论保证；真实 status 并非 gold、读后变化、费用或可用步数失配时，保留少量依赖触发核验、短计划与真实 observation。字段扫描、全部 probe/critic 与任务回归均计费，不授最优 budget。<!-- source-family:SF-2026-ARXIV-2606-31422 -->

递归更新的agent-state还不能自动等同于充分belief：有限窗口、RNN或摘要即使能由旧state和新observation继续更新，也可能把需要不同动作的历史合并。一个[有限表格Q-learning分析](https://arxiv.org/html/2508.21314v1#S4)在固定状态更新、固定探索policy、充分访问和步长/极限分布等条件下，把regularized更新的收敛对象写成探索占用加权的代理MDP；同一压缩state中的隐藏状态混合因behavior policy而异，value收敛不等于原环境或这份state上的最优控制。这里是表示消费者的边界，不是LLM/RNN训练通用定理，也不把周期policy扩展签成任意在线变更可收敛。应把state构造、采集policy/人口与value/decision consumer分别保存，换policy、压缩器或环境后重新验任务return与失效历史，状态构造、探索和回归费用都计入；支持不足、aliasing或目标漂移时，扩大可审计history、请求真实observation或回退已验简单policy，不由稳定Q表或紧凑状态自签充分信息、最优行动或安全。
<!-- source-family:SF-2025-ARXIV-2508-21314 -->

若观察由有限latent states产生，还可先用随机探索与谱聚类学习观察到state的decoder，再在同簇共享访问counts和探索bonus，减少逐context独立估计。[受限BlockMDP分析](https://arxiv.org/html/2510.13748v1)把表示学习与后续规划分阶段，却不能让聚类内较小统计方差覆盖把不同状态误合并的结构偏差；latent-state bonus校准与decoder正确是两项资格。其已知有界reward、有限context/动作、确定decoder、均匀初态、可达性与可辨识条件须保留，探索阈值仍含state、action和horizon成本，不能缩成无维数负担的低regret。应绑定探索policy/人口、聚类及映射版本、共享counts与规划器，换decoder后不把旧counts当天然兼容；十run固定小BMDP只是proof of concept，不授LLM规模或任意部分可观测环境。全部初期探索、谱分解、decoder与后续规划/回归计费；可辨性、错分或真实return失配时，保更细state/完整history、原context计数和可信短horizon规划，不由聚类稳定或更窄置信区间批准充分belief、最优行动和安全。

<!-- source-family:SF-2025-ARXIV-2510-13748 -->

部分可观测性还要区分三种状态：事实在接口中不可获得、事实可由 tool 查询但尚未查询、以及 observation 已实际进入
当前 Context。把第二种误写成第三种，会让 planner 在没有证据时行动；把第二种误写成第一种，又会漏掉本可通过
observation action 消除的不确定性。因此 plan node 除业务 action 外，还应显式安排何时查询哪些 latent state，记录
query freshness，并让查询成本与行动风险竞争同一预算。稳定的小状态若能被动推送或每轮完整读取，旧的固定
observation schema 更简单，不必强制增加主动监控循环。

旧经验与当前目标相似，也未必适合当前状态。一个受限文本环境分支先按目标类型、对象与目的地召回冻结的经验，再用当前 belief 检查其可用条件；ALFWorld 中的轻量筛选实际上只比较手空/非空，不等于核验位置、手持对象和所有动作前置条件。随后对经验条目作规则优先仲裁：直接冲突者不进入提示，潜在冲突加警告交模型判断。[受限规则—经验对照](https://arxiv.org/html/2603.17831v1)支持把召回相关性、状态相容性与建议冲突分开，却没有在模型生成新 action 后显示独立的执行拦截。belief、人工规则与历史经验仍可能共同出错，允许进入 Context 不取得真实行动授权。<!-- source-family:SF-2026-ARXIV-2603-17831 -->

因此更多经验不应成为默认发布条件：原有限任务中，单独加经验使部分切片退化，完整筛选和仲裁后仍有任务不如仅规则。平均成功率或更少执行步数不能消除这种差异，也不能由更换模型后的另一环境成绩识别唯一机制。规则编写、seen-task学习、解析/检索和每步额外 Context 都计费；状态与规则接口不可靠时，停止采用不相容经验，保留原无记忆/已验规则基线、真实 observation 与独立执行检查。需要跨环境复用时重新核验动作语义、compatibility predicate和旧任务反退，而不是把“rules-first”名称签成通用可执行或安全保证。<!-- source-family:SF-2026-ARXIV-2603-17831 -->

复用经验时，还可以把“如何识别相似任务”“为什么这样解”和“逐步怎么做”分成不同粒度：先按任务描述召回候选经验，已匹配的任务读取方案与细步骤，新任务只借相似方案的高层思路，再随真实工具结果分阶段续计划。[受限经验规划分支](https://arxiv.org/html/2506.23485v1)从成功轨迹、人工纠正的失败轨迹与专家说明更新这些文本，不是更新主模型权重，也不证明被纠正的轨迹已经成功。应把经验来源、适用条件和执行结果分别保存；相似匹配不授当前前置条件或行动许可。原推荐实验的query与模拟用户共享目标item信息，移除某类模板的测试不等盲真人需求或开放任务泛化，内部阶段循环也不代替用户多轮互动。经验制备/检索、人工、额外context与全部工具调用均计费；匹配或执行支持不足时，退回工具说明、原始观察、无经验计划与独立终局验收，不因高层提示仍可生成而自行批准模板迁移。
<!-- source-family:SF-2025-ARXIV-2506-23485 -->

Planner与state-summary也可以分阶段训练，而不让低层executor一起改变：先用带标注的旧状态训练原子指令，再冻结planner和executor，让候选summary通过这两级消费者产生动作，用动作与参考label的匹配训练summary生产者。[CES的受限GUI分支](https://arxiv.org/html/2511.22235v1)使状态压缩按固定consumer的可用性受监督，却不让summary成为新观察；其Tracker只见旧summary与executor的思考/动作，不直接看screen，已提出动作更不等已经执行成功。Type、bbox命中、文本F1与scroll方向的一步reward也不能冒充整任务完成率。应保存训练GT与部署自产state的边界、两consumer/summary版本及动作label来源，独立验证真实新screen、长期目标和失败恢复；更换executor、使用摘要或分角色prompt均可能退步，不能从少量模型推任意swappable或容量冲突唯一因果。标注、两阶段训练、额外模型/全部调用与真实GUI回归都付费；状态支持、grounding或净效益不合时，保原history/真实观察、固定简单计划和可靠executor，必要时人工处理，不由可读summary或更高一步SR批准环境事实与行动完成。

<!-- source-family:SF-2025-ARXIV-2511-22235 -->

将组合优化的partial state压成MDP表示时，还须保证被合并状态对后续动作保持right congruence、相同reward及可行延伸，而不只共享打印特征。[受限CO-RL分析](https://arxiv.org/html/2512.08601v1#S3)区分这一表示资格、projected Bellman fixed point、真实最优值与有限采样误差；近似类中的固定点不是V*，压缩后的输入更小也不自动保最优解。

所述条件限有限deterministic horizon及明确的convex近似/收缩假设，不授一般神经DQL全局最优、所有proper随机模型无环或uniform polynomial runtime。Gamma、cover与sample精度会进入求解费用，toy有限收敛不消除这些依赖。全部状态构造、采样/批量增长、拟合与独立solver核验计费。等价或近似条件不成立时，保较完整状态、可信组合solver与显式误差界，不由MDP命名批准通用最优与净加速。<!-- source-family:SF-2025-ARXIV-2512-08601 -->

### 学习到的 Transition 只能验证候选，不能提交环境事实

<!-- semantic-body-binding:SF-2026-ARXIV-2606-27806:start -->
只让语言模型在同一 Context 中想象 state delta 并继续规划，成本低且能处理开放语义，但一次错误 transition 会被后续步骤当成事实继续传播。条件允许时，可以保留 LLM 的语义 proposal authority，同时让独立的 parametric transition model 估计 action validity、候选 state delta、risk 与 value；两者不一致时，它只能降低候选优先级或触发定点 revision，不能把 provisional transition 提交为外部事实。事实 commit authority 仍属于真实 environment observation 或具有明确契约的 controller。

这条分支用额外模型调用和状态校准换取更早的错误拦截，也会引入共享盲点、distribution shift 和错误否决。状态不可结构化、transition confidence 失准或风险不足以支付校验成本时，纯 LLM planning 仍可用于低风险 proposal；高风险或 OOD 状态则必须回到规则、真实 rollout、tool observation 或人工复核后再推进。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-27806:end -->

识别错误也可成为生成policy的独立输出，而不是另请transition model：在正确轨迹之外加入“一次非法局部转移后输出abort”的监督，只训练错误样本末尾的abort，运行时由外部harness丢弃整次尝试、从原prompt重新采样。[受限规划研究](https://arxiv.org/html/2610.25300v1#S4)在固定DAG上构造读取前一节点邻接与当前节点的非线性门；它检查最后edge，不等检测全部deadend或求解剩余规划，受限FFN宽度界也不是任意模型的学习保证。实验中识别、单次有效率、最终harness有效率须分开：abort可压低单次成功，粗终点/格式门仍会接收别类错误，质量改善还增加draws与训练监督。所有错误制备、训练、丢弃尝试/重采及独立终验均计费；有副作用、误拒或净预算不合时，保真实transition检查、原单次policy与有界重规划，不把局部abort、固定图构造或无限重试公式当执行安全与最终成功证明。<!-- source-family:SF-2026-ARXIV-2610-25300 -->

模型估计与policy求解也不必每条新轨迹后同步重跑：在模型可实现、offline估计器和精确planning oracle都满足声明条件时，可分epoch固定探索policy，并将各horizon位置的数据分别交回估计器，再更新下一轮计划。拉长epoch可减少两类昂贵oracle的调用次数，却不减少其内部计算、每epoch的horizon分段、样本获取或长时间持有旧policy的代价。[必要条件与调用界](https://arxiv.org/html/2605.00393v1)区分known/unknown总时长及tabular/线性模型，线性情形的统计界仍较弱；不能把oracle次数独立于状态/动作空间大小写成整个算法同样廉价。估计资格、探索支持或漂移条件不成立时，保留更频繁更新、真实rollout和已有短horizon规划，旧model只能生成候选，不认证环境事实或真实执行安全。<!-- source-family:SF-2026-ARXIV-2605-00393 -->

执行先验也可以从教程中获得，而不只从自己的成功轨迹回放：先以字幕筛选相关操作视频，再把相邻关键帧、界面元素与邻近字幕交给 annotator 反推可能发生的动作；从这份派生轨迹分离 coordinate-free workflow 与 UI 外观/功能描述，分别给 planning 与 grounding 消费者。这里获取的是观察驱动的参考知识，不是已执行 action 的回执，更不是教程里的坐标在当前界面仍合法。应保留视频、帧对、字幕、annotator 与软件版本的来源，当前 screenshot 冲突时重新定位或弃用参考；提示中的“优先观察”不能代替执行器的真实合法性检查。<!-- source-family:SF-2026-ARXIV-2603-26266 -->

[GUIDE 的有限 OSWorld 对照](https://arxiv.org/html/2603.26266v1)支持这种知识获取与双消费者接口，但成功主要来自 planning，更多 grounding 描述也会降低成绩；部分应用和多应用任务仍反退。字幕缺少操作信息、教程版本或流程失配时，检索相关性不保证建议可用，未覆盖任务保留原 agent 路径。视频搜索/下载、ASR、关键帧、元素检测、annotation、额外 context 和行动调用都计费；成功任务少几步不抹掉每步 latency 增长，也不认证全人口总费用。派生动作不可信、当前界面无法核对或预算不值时，回到原 screenshot-grounded planning、现有工具说明或人工示教，不让教程知识自行提交环境事实。<!-- source-family:SF-2026-ARXIV-2603-26266 -->

教程还可以同时进入候选模拟与候选评分，而不只给planner建议步骤：用检索到的操作知识条件化短程next-state预测，再用同一参考评价计划，由一次较长推理展开并比较多个候选，最后仅执行第一action、重新读取真实环境。[受限教程规划分支](https://arxiv.org/html/2510.11892v1#S3)把参考、想象和执行分开；同一教程同时支持状态和reward，可能形成自洽共错，不是两份独立验证。Oracle教程与实际retrieval是不同权限，next-state二选一、教程judge一致和真实任务成功亦是三种评价，不能互代。教程/软件revision、检索支持、候选与horizon、judge及实际action/observation须共同保存；较长horizon收益减弱说明更多想象并非免费。全部教程制备/检索、候选tokens、模拟/评分和真实执行均付费；版本、预测或净质量失配时，缩短horizon，保原界面、直接行动/固定教程与独立结果核验，不由模型内grounded名称批准真实未来、全局最优和安全执行。

<!-- source-family:SF-2025-ARXIV-2510-11892 -->

即使把候选的后继画面换成真实环境分支观察，选择器也不自动知道哪些变化代表进展或任务完成。[通用 OSWorld 的教程条件对照](https://arxiv.org/html/2611.04073v1#S6.SS3)固定三候选和零样本 judge，比较不展开、文字预测与从同一 VM checkpoint 执行的短程视觉分支；有配对教程时，较真实的未来没有带来稳定的额外成功收益，无教程时却仍有正向差额。因此要分别验状态预测、候选覆盖、judge 对进展/完成的使用能力和真实 outcome，不能只提高画面保真就承诺更好规划，也不能由未显著增益宣布 world model 无用或两方案等价。该 oracle 仅有限 horizon、单模型家族且仍有少量 clone/live 差异，错误归因也主要由另一个 MLLM 标注，不证明修 judge 是唯一有效干预。全部教程制备、候选、分支恢复/执行、未来读取、评分、grounding 与主环境验收都计费；分支只为选路，真实动作与有副作用状态不能假定可回滚。未来利用、完成判断或净费用不合时，保 tutorial-conditioned 直接选择、较短 horizon 与独立终局检查，不为更长想象取消真实 observation 闭环。<!-- source-family:SF-2026-ARXIV-2611-04073 -->

想象下一状态时，还可以让每个transition的隔离消费者主动读取原始环境，而不只消费一份预先序列化的快照。消费者从固定初始状态取得只读records，再结合已想象的action/observation历史推算候选后继；这里真实读取只支持底层资料，历史中的假想mutation仍须由模型推理，**并未物化一份可直接查询的hypothetical state**。[AWM的受限机制](https://arxiv.org/pdf/2610.40927v1)因此把active grounding、模拟和最终真实commit分开；候选评分仅负责选路，最终只执行所选路径的真实下一action，并重新观察结果。<!-- source-family:SF-2026-ARXIV-2610-40927 -->

只读并不自动提供一致snapshot、隔离并发writer或阻断隐私泄漏；这些仍是环境能力与访问控制的前提。一步预测后回灌真实observation的评测，不等于长期free-running误差已经闭合；有限pointer-chain理论也不覆盖任意环境。所有候选的subagent、主动读取、受限程序、模拟/聚合与真实执行均计费，token节省不能代替完整时延。记录时点、模拟误差或净质量失配时，缩短horizon，回到真实observation、固定读取与直接行动，不让grounded名称把推测状态升级为执行事实。

Plan的表示也可先是完整连续latent路径：把rationale、tool embedding和observation编码成训练anchors，条件flow提议未来anchors，再按与当前可用tool的embedding距离解码；执行器只消费第一个tool，拿到真实返回后丢弃剩余anchors并重规划。这是一种receding-horizon proposal接口，不使embedding距离成为语义等价、参数合法或真实状态证明。[FlowAgent的有限工具对照](https://arxiv.org/html/2605.07339v1)支持该表示分支，但其理论需强manifold/margin/contractive假设且论证未闭，不能授未见工具保证或必然抑制错误。状态修改仍明显弱于oracle，部分parse/执行指标旧检索更好；多次ODE积分、编码、训练/搜索及全部工具执行均付费。Latent、grounding或净预算失配时，保留离散计划/逐步tool选择、已验retrieval与真实observation闭环，不因生成了全路径批准整条执行或替代effect-time检查。<!-- source-family:SF-2026-ARXIV-2605-07339 -->

完整state轨迹也可以在固定真实历史的条件下补全，而不让生成器重新猜已经观察到的前缀：训练时随机选择历史—未来分界，只对未来后缀施加去噪监督；推断时固定当前真实prefix，先采样后续state，再用独立的轨迹属性预测器修正最终sample，使其接近给定目标值，最后由inverse-dynamics消费者把下一候选state转换成action。[CBD的受限分支](https://arxiv.org/html/2509.03348v1)说明这三项接口，匹配目标并不等一味最大化return，后缀条件训练和较高预测属性也不保证动态可达或满足硬约束；本次不采用正文与算法未闭的完整更新配方。历史cut/时间尺度、condition与属性单位、生成器、属性模型和inverse consumer须共同版本化，执行首action后应以真实新观察更新prefix，不能把剩余预测写成环境事实。全部去噪/条件调用、属性模型训练与梯度、inverse映射、日志和真实回归均付费，更多修正或候选也可能损质量。候选越出支持、可行性或净预算失配时，保留直接policy、原diffuser/较保守目标与短horizon重规划，并由可信执行约束决定提交，而不由平滑轨迹或局部业务收益批准行动。
<!-- source-family:SF-2025-ARXIV-2509-03348 -->

条件policy也可以先估计下一步应追求的return范围，再用它生成action，而不只给定一个人工常量目标。[受限Decision Transformer分支](https://arxiv.org/html/2509.02458v1)从历史和当前state学习各reward维的conditional quantiles，推断时选取目标分位形成return prompt；这可避开延迟reward尚未到达时错误地递减旧目标，却仍只是日志支持下的目标提案，不是未来observation或当前action必能达到的承诺。分别选择多个reward的高分位，也不证明该向量联合可达或没有目标冲突；训练GT未来return与部署预测值必须分开，reward定义/预测器、有限horizon、quantile范围、history模型版本与action资格共同定义policy接口。可用动作的embedding条件不替代可信执行约束，较高模仿准确率也不替代真实长期return。日志收集/标注、feature/history存取、训练与prompt搜索、全部在线试验和独立效用回归都付费；支持域、延迟反馈或净quality/cost失配时，保留固定/较保守目标、已验baselinepolicy与真实反馈，不由更高预测return批准action或已实现业务收益。
<!-- source-family:SF-2025-ARXIV-2509-02458 -->

给定目标的轨迹分布还不等于按目标生成动作后真正执行的分布：若先用原policy产生完整路径，再按未来目标事件筛选，条件化会同时改变动作与随机后继的相对权重；把学到的动作policy放回真实环境，transition仍按原规律发生，不能把筛选后较幸运的后继继承为可控制状态。[目标条件化的有限分析](https://arxiv.org/html/2510.06545v1#S3)还要求区分哪份prior/policy提供后续似然；更新policy后继续用旧条件分布，不自动保持同一统计对象。有限horizon、正支持与将非正reward指数化的人工事件只定义一种soft-success目标，模型内一致性既不等真实期望return最优，也不保证重复条件化单调改善；非均匀prior下的重权更不能省略。已有离线return prompt仍可作受支持的行动提案，但应分别验条件轨迹、真实rollout与当前policy的效用，目标/先验、训练和全部环境评价均计费。后继、支持或目标不匹配时，保已验behavior policy、较保守目标与真实observation闭环，不由goal-conditioned名称、posterior高分或自洽状态批准最优控制和真实行动效果。<!-- source-family:SF-2025-ARXIV-2510-06545 -->

已知目标还可以直接成为离线procedure-label生成的端点条件，而不假装已经观察了中间过程：给定始末视频clip，先推断task，以可学习端点插值供denoiser读取，只在初始化按task限制动作槽，再生成有限horizon的离散步骤。[MTID的受限分支](https://arxiv.org/html/2507.03393v1#S3)交付的是候选动作标签，不是物理后态或可执行controller；错误task也会先排掉所需动作。每轮重复task mask反而大幅损伤成功率，说明初始支持与迭代修订不是同一权限；端点、task/动作词表、插值与mask时钟应共同保存，执行时仍需真实观察核验。给定终点的短视频结果有horizon/数据集反退，不能继承到未知未来闭环；1500候选×10步的不确定性估计也不是单plan费用。特征预训、task/扩散训练、全部候选和独立步骤/真实执行回归均付费；目标、动作支持或净质量不合时，保普通离线proposal、显式plan检查与逐步真实反馈，不由步骤相似批准世界转移和执行安全。
<!-- source-family:SF-2025-ARXIV-2507-03393 -->

若环境能被可靠隔离并恢复，还可先获得真正的局部transition观察，而不只预测它：从当前界面提议有限动作，逐个在沙箱中试执行，保存前后screen与Activity，再恢复同一snapshot，才把这组观察交给有界路径搜索。筛选后的动作不是全部可行支持，LLM生成的变化摘要也不是原画面真值；snapshot恢复更不覆盖外部服务已经发生的副作用。[LTGDroid的受限对照](https://arxiv.org/html/2603.29623v1)支持这种pre-assessment分支，但75reports/45apps排除特殊初始化、filter漏动作与不支持的gesture限制可达性。较高成功率付出更多trial、restore、调用与等待，原无预评路径更快；100动作/60分钟上限是本配置预算，不是开放环境可解保证。恢复不完整、观察/摘要不可信或总费无益时，保留当前真实观察、短horizon/直接执行或人工排障，不从沙箱试成功批准真实effect。<!-- source-family:SF-2026-ARXIV-2603-29623 -->

缩小 action 分支之前，还要问 partial model 覆盖了哪些任务。task-agnostic language intents 若只保留当前模型认为可行的动作，会把遗漏 intent 永久排除；一个条件分支让 partial-action proposal 与 full-action support 混合，给被遗漏动作保留非零探索机会。这与 transition 是否准确是两个约束：合法、可预测的少量候选不证明固定任务人口已被覆盖，语言提示也不自动形成准确 world model。<!-- source-family:SF-2026-ARXIV-2602-10390 -->

[受限 affordance 分析](https://arxiv.org/html/2602.10390v1)依赖 communicating MDP、deterministic competent planner、固定任务/长度与独立采样等条件，不授任意 LLM 的最优搜索或通用 regret。混合支持和调参增加调用；Pybullet 局部对照中，减少搜索步也可能增加 LLM calls。coverage 失准、任务人口改变或预算不值时，回退 full-action 搜索、真实 observation 和既有短 horizon，不能用剪枝后成功的样本证明被剪动作无用。

向前预测还可以只为冻结的黑盒 actor 提供可沉默的建议，而不替它选择动作：actor 先给 tentative action，独立模型检查当前真实 history 与该提案，无需干预时返回 pass，有具体 pitfall 预告才让 actor 再提一次 action；最终候选仍须原执行检查。[PAWM 的受限分支](https://arxiv.org/pdf/2610.29139v1)逐轮重建 history 并去掉旧 guidance，防止预测累积成环境事实；预测到下个有意义 milestone 与是否发言也是两项选择，更多改动作不等更可靠。后见成功/失败对照只产生 advisor 监督，prompt 限制不证明无未来泄漏，pass 比例和 outcome 更新还会改变干预习惯。每步 advisor、标签/训练、必要的 actor 重提案与环境重试均付费，少 actor calls 不等全流程降费；Web 对照未匹配其他 baseline 的 RL，终局又换成 LLM judge，不授独立任务真值或通用安全。预测失准、任务/actor 配对变化或净收益不合时，保原直接 actor、固定短 horizon 与真实 observation 后再规划，不让 pass 或预告自行批准 action。<!-- source-family:SF-2026-ARXIV-2610-29139 -->

显式 transition/lookahead 之外，还存在直接预测**自身 policy 条件 return**的理想分支。[AIQI 的必要分析](https://arxiv.org/pdf/2602.23242v1)对完整 history/action 的离散 H-step return 作 Bayesian mixture，不模拟未来 environment；用 N≥H 的 phase-separated augmentation，只在完整奖励已观察后补该 phase return，再以正探索概率和固定 tie-break 选 action。有限 action/observation/reward、奖励[0,1]、折扣γ∈(0,1)，以及每个 mixture 对自身 policy 的真实 conditional return 有正 prior 的 grain-of-truth 都是条件，不是普通 value network 自带的性质。其 asymptotic ε 分析还需足够小的探索/截断误差、足够细的离散级别及 N−H counterfactual buffer；reflective-oracle 闭包不提供有限硬件可部署性、sample complexity 或墙钟效率。旧 policy 日志只让 predictor 学到旧 policy 后续 return，最大化它不等自己后续最优，原 off-policy 存在性反例正限制这种迁移。条件无法核实或只能有限近似时，保留 reactive policy、显式 model/search 与真实 rollout 评价；该理想分支不授近似实验、LLM 或环境事实提交权。<!-- source-family:SF-2026-ARXIV-2602-23242 -->

## 把可行性检查交给明确的模型与求解器

若 domain 的对象、前置条件和 effects 能可靠写出，符号规划并不是落后的文本生成：它直接在已定义的转移关系中求解，可复用同一 domain 处理不同初态和目标。[PDDL 的 domain/problem 分离](https://www.cs.cmu.edu/afs/cs/project/jair/pub/volume20/fox03a-html/node2.html)说明这份基础合同。开放语言任务增加的压力是原意、隐含前提和观测未必已经进入模型；因此让 LLM 提出模型、让 solver 核其内部一致性，是分责组合，不是后者接管现实真值。

Replanning 前还要区分两个 failure channel：计划图本身不可行，还是 action 执行偏离了一个本来可行的计划。
前者需要修改依赖、资源或目标；后者应先约束 executor、修正 mismatch，再决定是否废弃 plan：

```text
plan graph + resource / temporal constraints
→ solver or deterministic feasibility check
→ constrained execution with step evidence
→ compare observed transition with planned transition
→ repair execution or version the plan
```

外部 solver 提高可判定约束的一致性，却会把建模错误、离散化和 solver availability 变成新边界；开放世界或
语义目标不能全部形式化。TAPE 的合成任务支持 feasibility/execution-conformance 分离，不证明形式求解器能覆盖
所有 Agent planning。短任务和低副作用场景仍可用轻量 plan + observation-triggered replanning。

生成与求解也可以在候选的片段层交接，而不只从完整候选中投票选一个：先按标签相似将多份图合成带出现频率的partial model，再让solver从这些元素的并集中选出满足显式约束的图。[AbsCon的有限对照](https://arxiv.org/html/2508.00255v1#S3)允许重用不同候选中的局部正确部分，但出现频率不是事实概率，标签合并也可能把不同实体误认同一对象。可满足只认证给定形式约束，不认证自然语言被忠实建模；候选集合没有提供的真实元素不能靠solver凭空补全。全部采样、相似匹配、合并与约束求解都付费，更多候选还可能放大共同错误；无可行解、身份冲突或语义质量不合时，保原描述/候选、可信完整solver或人工澄清，不由一致图批准真实目标与行动。

若难点在于把原指令编成约束，可以先从形式结构生成带出处的训练对，而不是从整段文本猜唯一的平铺公式。[一条受限的空间翻译分支](https://arxiv.org/html/2512.13670v1#S4)先形成带层级和同层关系的约束树，为各节点保存子公式、规则化文本及改写；正向翻译再自上而下提出节点，让软语言检查器根据对应原文片段筛选，最终合成完整公式。它改变的是局部对齐与检错位置，不由逐节点通过推出全局一致、语义覆盖或几何可行。尤其当规则化文本没有写出接触容差、包含余量等参数时，不同阈值可能对应同一句描述；若确实使用全局固定常量，须另有显式版本，不能把文本当成可逆序列化。应并存原跨度、节点和横向关系、单位/容差、checker决定、整体约束及独立几何检查。作者有限实例没有充分的平铺翻译配对结果；同一动作的多次模拟中选最好结果也不会改变该动作，不能由代理分数批准执行。公式和语言对制备、逐节点调用与重试、真实几何定位和独立判定均计费。参数、组合或语言意图不明时，保原话与显式公式、可信判定器和澄清，不让软语言一致性冒充硬约束验收。<!-- source-family:SF-2025-ARXIV-2512-13670 -->

当每步约束可被精确验证，还可让不可信模型先提出多步 draft，逐转移 Verify 后只接受价值边界内的最长 prefix，剩余交可信 solver 修复，而不每步完整求解。[受限 CGPA 合同](https://arxiv.org/html/2606.31023v1)的安全来自精确 Verify 与每个 reachable state 都有可行 repair，不来自 LLM 或 value 预测；确定性转移/非负 cost 与 accepted endpoint 误差、repair slack 均是前提，不能移植未知真实工具。conformal 还需 calibration 与部署 boundary exchangeable、逐点 δ/(T+1)，经验 coverage 不授自适应/shift 下全轨迹保证。UC 48步/50 episode 均时2.96与aggregate2.02不同，solver重才可能摊销；draft、verification/value、calibration 与全部 fallback 费用须计，条件不合时保留逐步可信 solver/更短 prefix 与真实执行核验，不用 formal 命名批准通用 Agent 生产安全。<!-- source-family:SF-2026-ARXIV-2606-31023 -->

形式评价还应保留整条state轨迹的约束，而不只检查最后到达goal；先声明哪些条件须持续、先后或在某状态成立，再让独立验证器同时检查中途义务、终态和给定代价下的最优性。[LexiCon的受限分支](https://arxiv.org/html/2510.05972v1#S3)还会把不合格式的模型action按字符串近似修成候选，这时原输出合规、具体repair和修后valid必须分账，不能把修后通过归原计划严谨。自然语言到形式problem的映射仍需验原意，动作count最优不等latency/风险最优；新增约束使一条旧最优plan失效，也不独自证明所有同长plan失效或任务仍可达。应保存原candidate、映射/编译版本、repair日志、全轨迹和solver参考，允许不明格式/不可解时停止。约束制备/重采、编译与最优求解、所有模型/repair/验证及独立真实任务回归均费；映射、状态或预算失配时，保未修原输出、可信有限solver/人工澄清与真实执行核验，不由valid、shortest或较多约束批准用户目标和安全。

<!-- source-family:SF-2025-ARXIV-2510-05972 -->

候选action还可先接受给定动力学下的有限horizon检查，而不让语言上合理的计划直接交给controller：将固定动作词典映成temporal约束，以likely预测剪去不合规则的候选，再用set-based occupancy与可达分析约束碰撞。[SanDRA的受限分支](https://arxiv.org/html/2510.06717v1#S3)区分这两种预测权限，但outer reachable set非空只说明过近似中仍有状态，不证明任意真实执行轨迹都安全；还须核实际controller实现、环境行为和安全fallback的覆盖条件。有限horizon之外依赖始终可用的fail-safe及合法障碍行为，固定LTL映射也不等任意自然语言已被忠实翻译。应保存动作/规则版本、动力学与occupancy假设、过滤/回退结果和真实新观察，执行后重新核当前状态，不沿旧预测继承安全标签。全部LLM、可达计算、重规划/回退与独立闭环检查都计费，Highway-env有限seed与重复不是实车证书；模型、观察或fallback前提失配时，保可信controller、保守动作/受控停止与人工接管，不由合法候选、非空可达集或模拟成功批准开放物理安全。<!-- source-family:SF-2025-ARXIV-2510-06717 -->

运行轨迹还可以供critic提出可撤销的效率约束，而不让它改写专家定义的硬边界：分别维护hard与soft两集合，先用二者过滤动作；若soft把全部候选禁掉，撤回这层限制，只按hard集合继续选择。[LTLCrit的受限分支](https://arxiv.org/html/2507.03293v1#S3)把LLM提出的轨迹经验降为可回退的决策偏好，区别于把学得规则直接升级成安全事实；全禁回hard只撤软约束，不证明hard自身可行、完备或对应真实环境。应共同保存规则来源/版本、状态抽象、过滤结果与回退时钟，独立核动作wrapper和执行后新观察；形式验证器只认证给定逻辑模型，不能替语言翻译或底层执行担保。该研究在Minecraft有限seed中仍有失败，所述法则数量上界存在反例，故这里只保经验双层consumer，不采用线性复杂度或学得安全保证。离线轨迹、critic/API、人工规则制备、验证/回退和真实执行回归全部计费；抽象、hard支持或执行条件不合时，保原可信规则、短计划/澄清与受控停止，不让soft更少或模拟成功批准开放安全。
<!-- source-family:SF-2025-ARXIV-2507-03293 -->

环境若已有有限MDP模型，还可先冻结完整的memoryless决策函数，再只展开它可达的状态：每个状态的输入编码、模型调用、解析和default/error分支共同决定action，组合后诱导一条DTMC，再由model checker计算指定到达或避坏性质。[受限LLM策略验证](https://arxiv.org/html/2510.06756v1#S4)的证书因此属于这份闭合函数与动力学，不属于抽象的模型意图；固定seed也不自动保证不同服务/硬件上的函数相同。有history、随机API或环境转移改变时须重新建模，不能继承memoryless证书。到达某坏状态的概率为零，还可能来自循环或不行动，并不等已到goal；timeout行里的零也不是验证完成。应保存编码、parser/fallback、模型/运行配置、完整性质与建模状态，分别报告badreach、goal和未完成核验；较小可达集不证明更强策略。全部逐状态推理、建模、solver和真实部署对应/目标回归都计费，推理可支配验证时延；封闭模型、确定性或预算不成立时，保真实observation闭环、可信controller/受控停止与Unknown，不由可达子图或形式概率批准开放环境安全。<!-- source-family:SF-2025-ARXIV-2510-06756 -->

可行性通过之后，还应单独验优化质量：在固定地图/环境、目标、约束和离散时段内，可用枚举或可靠solver产生有界参考，再比较候选是否满足约束及其objective gap；语言上合理的计划并不等最优。[一个有限规划benchmark](https://arxiv.org/html/2605.00276v1)将reference从普通可行itinerary换为模板下的最短时间标签，但单标签exact-match还可能拒绝等成本替代，未公开的tie/容差规则不能补成唯一最优证明。离线traffic与模型化停留时间也不代表实时、多目标或开放环境真值；参考制备、全部候选/工具调用和修订计费，同模型同tools不等同搜索预算。目标或参考不可靠时保留可行性与执行符合的分层结果、澄清及已验证轻量计划，不用一个accuracy归因通用编排优越或批准真实行动。<!-- source-family:SF-2026-ARXIV-2605-00276 -->

外部求解还必须冻结“缺少证据”怎样进入推理。默认规则允许在当前不能导出反例时暂时成立，新事实到达便可能撤回原结论；这与把未知当作现实为假不同。采用answer-set求解时，还要区分一个stable model支持与全部stable models支持的答案。[LLM翻译加ASP反馈的受限对照](https://arxiv.org/html/2604.27960v1#S3)说明这条非单调分支可以接入计划验证，却不证明自然语言被忠实形式化，模型回答PASS也不是独立认证。规则翻译、参考制备、solver与有限修订都计费；默认、例外或查询语义不明时保留Unknown、人工澄清与原轻量规划，不让可满足性替需求正确性签字。<!-- source-family:SF-2026-ARXIV-2604-27960 -->

开放环境的模型缺项还可变成计划内的验证义务，而不只把新常识加入前提后重求解：为候选对象、属性或动作效果保存hypothesis身份、依赖与可验证配置，再把取得该配置和验证动作编入符号模型。[HUME的受限分支](https://arxiv.org/html/2607.06501v1#S4)以true/false/unknown状态跟踪它们，并用较高代价标记依赖未验证对象的动作；当前实现采用乐观确定化，规划时省略验证失败分支，实际观察反驳后才更新模型和重规划。这不是校准的Bayes belief或安全屏障：有限惩罚仍允许先操作未知对象，无verification condition的假设还会被直接视为真，要求全部假设验证的goal也是可选配置。专门VLM/感知验证仍可能与提议共用同一模型和偏差，须另验原始观察、验证条件及失败/超时分支，不让形式可解替新增事实签字。该分支假定初始grounded模型、可靠技能、目标可表达且正确假设在有限尝试内；实机对照为隔离符号规划，重试低层动作并人工复位部分无效状态，不是完整自主物理成功或开放环境安全证书。全部建图/技能训练、假设生成、编译/solver、感知、重试/复位及真实闭环核验均计费；证据、技能或预算不合时，保原已验证模型、明确Unknown、澄清或受控停止，不由乐观计划和低验证成本批准真实执行。<!-- source-family:SF-2026-ARXIV-2607-06501 -->

图上的潜在通路还要与机器人能否改变障碍分开：从RGBD/pose构楼层、房间与对象图，先按拓扑效率提出可移动障碍，再让VLM筛语义与物理条件，将通过者加入可操作的导航图。[HERO的受限分支](https://arxiv.org/html/2512.15047v1)中，“movable”首先是改善连通的候选资格，不证明质量、摩擦或真实抓推可行。应保存地图/对象身份、拓扑提案、VLM筛选和真实操作结果，导航与manipulation分验；无interaction对照的动作权限不同，路径长度只在共同成功子集统计，不能当全人口总操作节省。有限手放障碍场景不认证开放环境安全。全部建图、CLIP/VLM、移动障碍与重观察/闭环回归均付费；地图、技能或权限不合时保原已验证通路、可信操作器与受控停止，不由更高连通效率和局部成功率批准物理执行。
<!-- source-family:SF-2025-ARXIV-2512-15047 -->

把验证义务写进模型以后，还可以延后昂贵的后果计算：先沿 learned skill-effect 产生的候选后继展开，等它进入有希望的路径时，再从已由仿真验证的前驱状态运行高保真仿真，不让猜测前驱替真实验证起点。[Lazy-MOSAIC 的受限分支](https://arxiv.org/html/2611.21517v1#S4)在预测后继被否定时，只使真正依赖该后果的搜索部分失效，再保留不受影响的结果；返回路径的每个 skill 仍须经过仿真验证。这里改变的是后继检查和失效修复的时点与范围，不是减少最终验证义务；依赖记录、learned model和仿真都可能漏条件，仿真通过也不授真实环境安全。模型训练/推理、全部候选与失败检查、局部修复和最终路径验证均计费；依赖不可核、偏差过大或净预算不利时，保原逐候选仿真、较短计划与可信 planner，不由更多预测节点、较少查询或有限物理演示批准完备、最优和任意动作许可。<!-- source-family:SF-2026-ARXIV-2611-21517 -->

若同一 domain 的约束长期重复，每个 query 都重新生成求解代码还会重复支付建模成本。[一条受限分支](https://arxiv.org/html/2601.09097v1)先用示例 query/answer 导出组合参数、约束参数与输出结构，再生成枚举、过滤和交付函数；之后每个 query 只提取参数，消费已编译的 domain artifact，而不改 solver。这样把可变的语义抽取与可复用的确定性执行分开，但确定性只属于已编码约束：参数遗漏、错误 schema 或渲染失真仍会让一个正常运行的 solver 交付错误计划。<!-- source-family:SF-2026-ARXIV-2601-09097 -->

Artifact 应绑定 schema、约束解释、代码与输出版本，除构造示例外还用 held-out query 检查覆盖与失败路径；禁止硬编码的提示和单例 refinement 不证明无过拟合或全域完备。收益须按复用次数摊销 schema/code/refinement 的离线成本，枚举空间过大也可能转成新的资源瓶颈；作者的闭合任务与有限消融不支持把采样/枚举预算改变都归因于单模块。新 domain、参数无法确认或隐藏约束暴露时，应重新建模/版本化 artifact，或回退逐 query 求解、轻量计划和澄清，而非继续套用旧函数。

即使只生成一次求解程序，也可以用信息边界而非一句‘不要硬编码’来分开建模与求解：若实例的数值能与约束结构分离，先把它们替换成打乱编号的占位符，只让执行器在运行时绑定真实值，生成器便不能先在trace中算出这些值对应的答案再把结果写回源码。[受限formalizer对照](https://arxiv.org/html/2611.02395v1#S6)同时检查trace、程序是否继承其中的决策及最终输出，说明正确输出无法区分独立搜索与恰好正确的硬编码；警告也可能只把显式答案改成隐含搜索顺序。占位符仍可被模型排序或固定，真实约束、绑定和输出映射也可能错，所以这不是语义完备证明，部分已解决策也可能是目标语言无法表达约束时必要的编译步骤。该边界只在值与结构确实可分的任务成立，所测另一模型的完整reasoning反而变长；占位转换、全部生成、solver、trace判分与独立新值回归均付费。结构、绑定或预算不合时，保已验参数化artifact、普通逐query求解与独立约束验收，不让少solver-like文字或一次正确答案授求解独立性、净省算和真实执行安全。
<!-- source-family:SF-2026-ARXIV-2611-02395 -->

复用也可以发生在同一任务内部，而不只复用跨query的domain solver。[一条受限地图分支](https://arxiv.org/html/2504.20628v1)先以重复片段及其平移、旋转等变换提出近似地图程序，再为每类片段求一次局部策略，遇到对应位置时复用；片段之间的访问次序另由当前目标与有限启发式决定。程序压缩改变了规划支持，不证明保留全部环境细节、得到全局最优，选出的单个程序也不等已校准后验或人脑机制。应分别检查程序重构、片段对应与策略适用条件，并以真实观测更新belief；观察与近似程序冲突时，失效相关复用，退回未压缩状态上的普通规划或澄清。程序提案、解析/重构、局部求策、对应检查与回退都付费，有限规则地图上的人类行为拟合不能认证开放环境省算或行动安全；结构不重复、变换不保动作语义或验证成本不值时，原逐query求解、轻量计划和observation-triggered replanning仍合理。
<!-- source-family:SF-2025-ARXIV-2504-20628 -->

### 从原始语义到形式对象的边界

前面的检查默认已经拿到可信模型。下面的分支处理这份模型怎样产生与修复：结构正确、可编译、存在解和忠于原需求是不同验收，不能用后一层的成功替前一层签字。

自然语言约束的另一条交接分支，是先声明 predicate 及其 arity，再在这份签名下翻译成形式表达式，而不是一次生成未显式约束的 FOL。声明给后续翻译一个可检查的中间对象；若生成项与签名不一致，可让模型提出 repair，再交由 parser/compiler 与 solver 分别检查结构和已编码约束。模型修复不是编译器，使用的 predicate 都已声明也只说明自一致，不能证明原问题中的实体、关系或量词被忠实表达。[predicate-first 的受限实验](https://arxiv.org/html/2601.09446v1)支持考察这个中间接口，但不授自然语言到形式语义的完整性。<!-- source-family:SF-2026-ARXIV-2601-09446 -->

因此应分开记录签名/arity 检查、可解析或可执行比例、solver 输出与最终语义正确性，并保留过滤前人口；把 solver 成功筛出的训练样本称作可靠语义标签会隐藏模型遗漏。翻译、重喂签名和修复增加 prefill、模型调用与验证成本，输出 token 相近不能证明延迟免费。小模型/数据集切片仍有性能退步，覆盖指标也未消除量词错误；签名不确定、修复循环失控或语义无法形式化时，保留直接翻译后验证、人工澄清或轻量计划，而不让自一致的 formal artifact 自动授权执行。

若环境已经给定 typed signature，可以把翻成逻辑关系与为它绑定当前实体分成两步：先产出可解析、尚未绑定常量的表达式，再按每个谓词参数的类型筛出候选实体并逐槽选择。[GinSign 的受限分支](https://arxiv.org/html/2512.16770v1#S4)选择的是现有类型表中的常量，不从表里推导环境事实。谓词合法、各槽类型正确或 model checker 在指定规则内等价，都不能证明实体实际可见、意图没有换义或整个动作安全。应分别保存签名和实体表版本、逻辑结构、每槽支持、新环境未知项与 grounding 验收，并让 parser/model checker 和真实规划约束分工。分片搜索并非与全表评分等价，有限三类任务上的高同分布得分也伴联合 grounding 在新实体人口明显退步。实体制备、抬升与翻译训练、全部候选评分、解析与语义回归均付费。签名不完整、低置信或意图未定时，保未绑定的槽、澄清和可信符号表，不由类型通过批准环境事实或执行。<!-- source-family:SF-2025-ARXIV-2512-16770 -->

形式修复还可按失败类型分配consumer，而不让一个通用模型盲重写整份plan：NL先经JSON到domain/problem，orchestrator依据syntax、constraint、temporal或adapter反馈选择修复agent，再交planner/VAL检查。[受限agentic PDDL路径](https://arxiv.org/html/2512.09629v1#S3)分开了路由、改模与当前形式计划验证，NoOp或预算停止都不保证已valid，未在实验使用的clarifier也不能替原意消歧。Timeout时缩小problem可能改变原任务，当前模型内A*最优不认证原spec最优，回译自然语言亦需独立核验。应保存原需求、各版JSON/PDDL、错误/路由/修复和退出原因，分列全任务成功与valid子人口的verified accuracy；agent调用频率不识别组件唯一贡献。全部模型/重编、solver/VAL/失败修复、回译和独立原spec回归计费，plan cost不是API总费；语义、预算或约束不闭时，保原spec、已验domain、澄清与直接solver/较短修复，不让形式文件自一致批准需求完成与真实执行安全。<!-- source-family:SF-2025-ARXIV-2512-09629 -->

形式签名所需的概念若尚未在上下文中落地，还可先展开定义依赖，而不让生成器凭名称猜完整声明：把概念递归拆到可检索的库定义，再用选中的代码/类型自底向上构造缺失定义与父statement，并在各节点有限次消费compiler反馈。[Aria的受限形式化分支](https://arxiv.org/html/2510.04520v1#S3)改变了声明的grounding来源，不证明检索命中就是正确数学对象；同名符号的参数、左右作用和假设仍须按原意核对。编译仅支持相应环境下的语法/类型资格，含`sorry`的statement也不是已完成proof；把实际引用term的metadata交给语义judge，可补其可见性，却不把非形式解释或模型判分变成oracle。应分别保存原命题、库/定义版本、依赖声明、编译结果和独立语义判定，保编译前失败与未确认人口；递归检索、生成/修复、全部编译与judge及人工核对均付费。定义对应、语义或预算不合时，保原库接口、较小声明与人工逐假设检查，不让高compile率或自动高分替原需求、定理真值及完整证明签字。<!-- source-family:SF-2025-ARXIV-2510-04520 -->

Proof分解还可先验证“所有子claim合起来足以推出parent”，再递归分别证明每个子claim，而不只检查一份statement可编译：模型只能在规范化assumptions/goal下提出子义务，symbolic后端先验父子蕴含，叶子再由可靠prover闭合。[LMGPA的有限TLAPS分支](https://arxiv.org/html/2512.09758v1#S3)把分解充分性与全部叶子已证分开，timeout/child失败不成为反例，也不能跳过最终组合；印式未完整写出失败传播时不补完整可执行recipe。检查器只拥有当前TLA语义，人工翻译与原自然语言/协议的对应须另核，119个受支持对象不认证全部数学。每claim有限重试仍可产生递归全树费用，事后union和直接整proof的预算不相等；全部翻译、分解/失败、多backend与最终proof/独立spec回归计费。语义、支持或总预算不合时，保原形式库、较小proof obligation、人工逐假设核验与可信solver，不由normalized语法或较多解题批准翻译真值、穷尽和协议安全。<!-- source-family:SF-2025-ARXIV-2512-09758 -->

编译检查之外，还可让视觉状态模拟与规则翻译分别提出一份动力学模型，再用行为分歧指向待修位置：一条[受限双模型规划分支](https://arxiv.org/html/2510.03182v1)让专门训练的模拟器从初态图与规则描述预测动作过程，另一模型在给定类型/action模板下生成domain与problem PDDL，结构预筛后以双向walk相容反馈修文件，再交planner求解。这里增加的是发现不一致的通路，不是让模拟器充当真实环境oracle；430K仿真监督与人工schema也不因推断时不访问环境而消失。仅比较walk能否执行，即使两边所有action都合法，也可能漏掉后态或goal相反，因此还须独立验effects、终局与真实规则，不能由相容率或语法通过宣布domain正确。应共同保存初态/规则、模板、两model/两份PDDL、walk/修订及退出预算；口头能复述新规则不保执行，有限gridworld和共享domain下的多problem也不是独立训练重复。仿真制备/训练、双模型模拟/生成、walk与solver、全部修复和独立环境验收均付费；分歧无法归因、规则支持或预算失配时，保人工/已验domain、直接语义检查与真实观察闭环，不让内部一致替行动或完成签字。<!-- source-family:SF-2025-ARXIV-2510-03182 -->

UI规划也可把候选动力学先从应用source静态恢复，再用真实观察更新transition图，按语言目标选一个target node，交符号solver求路径后再翻回GUI行动。[Agent+P的受限分支](https://arxiv.org/html/2510.06042v1#S4)分开图生产、目标选择、形式求解和真实执行，但按屏幕可用动作合并的node可能混淆账户/隐藏数据状态；静态不可行边与未见边也不因局部update/add而全被纠正。同一(src,dst)的单action标签、NL/PDDL映射和实际观测须共同保存，unit-cost最短只属该图，不是完整用户postcondition、风险或墙钟最优。无路径时邻域summary只帮助普通探索，逐轮监测亦不等任意偏离自动replan；不能由solver合法性宣布消除hallucination。Source分析/图更新、node与plan翻译、求解、所有真实行动/失败重试及独立完成核验均费，少action不等同比少时间或含制备的净收益；图、grounding或目标不可信时保原GUI探索、显式observation和人工确认，不让最短形式路径授真实事实与执行安全。

<!-- source-family:SF-2025-ARXIV-2510-06042 -->

符号模型不完备时，还可在每个真实状态先尝试求完整goal plan，找不到才让LLM提出下一action，再把该action的precondition交回domain内solver：若已满足则执行，否则先尝试求使它成立的subplan、执行后回读真实观察。[SCLPlan的受限分支](https://arxiv.org/html/2510.06357v1#S5)因此把全解优先、单步提案、前置修复与真实动作后果分开，而不是让一个语言计划替整个控制器签字。Symbolic cost为零只表示所写条件已成立，不是验证免费；domain漏项、错误effects或修复副作用可以损害任务，原伪码对恰一步plan的分支也未完整闭合，不能补成总是可执行的recipe。应绑定人工domain、状态/goal翻译、LLM与fallback、修复计划和执行反馈，分别验实际goal、失败和所有新增动作；成功更多仍可能使重复性下降，full也有弱于只加PV的设置。Domain工程、感知、每轮全解/PV搜索、全部LLM/历史与真实执行/人审均付费。模型、观测或预算失配时，保已验domain、原提案/显式观察、可信controller与受控停止，不采“至少不损baseline”，更不由少量模拟/Spot成功批准开放物理安全。<!-- source-family:SF-2025-ARXIV-2510-06357 -->

形式化目标也可以在生成阶段改变验证对象，而不先从任意源码恢复并发关系。针对受限并发骨架，可先让模型提出全局命名的shared resources、保护映射与带statement identity的控制流，再由deterministic checker检查结构，机械翻译为有限状态的verification net；counterexample以原statement identity回指局部repair。这样把resource identity显式化，减少alias恢复压力，但证明对象是生成的模型，不是同一次生成的真实源码或原自然语言需求。<!-- source-family:SF-2026-ARXIV-2604-09318 -->

修掉已编码bug也不证明保留了要求的行为：还可独立检查指定critical outcomes是否至少在一个状态可达，拒绝通过删行为变得“无bug”的候选。[CIR/CVN的必要受限评价](https://arxiv.org/html/2604.09318v1)只支持这个验证接口，existential goal不是所有schedule的liveness；unknown过近似可能产生spurious path，goal释义与源码对应仍另验。算法与正文对advisory warning/接受规则以及一个bug-free例子的口径未闭合，不发布统一solver/repair保证。九个小pattern、有限变量与少轮修复不能代表生产规模，结构生成/检查、state exploration、修复与目标核验都付费；状态爆炸、目标遗漏或模型—源码对应不明时，保留源码静态/动态分析、独立语义检查与人工澄清，不由formal模型自一致批准真实程序。

形式签名约束之外，还可把候选支持与答案选择分开：先对同一问题采样自然语言建模计划，在各计划条件下生成并有限修复求解程序，再按问题指定的逻辑关系查询候选答案。只有任务确实要求单一答案时，才把该编码得到的答案集合恰含一个元素作为保留门，最后对保留路径的答案投票。空集合或多元素说明这条编码没有满足当前答案合同，不自动证明原问题逻辑矛盾；单元素和多数票也只属于生成编码，不能反过来证明实体、关系与量词忠实于原问题。原问题、计划、编码、查询关系、修复和被剪路径应可回指，语义资格仍另行验收。<!-- source-family:SF-2026-ARXIV-2603-17233 -->

[形式化候选筛选的有限对照](https://arxiv.org/html/2603.17233v1)支持局部支持集与聚合取舍，不授所有任务普胜：保留集合仍可能全错，也可能已有正确候选却被投票淹没；未按形式等价去重会重复计算同源错误。可执行/通过筛选比例、过滤后准确率与全问题结果须分账，并保留剪枝前人口。多计划、程序生成与修复、全部solver查询、投票和fallback共同付费，更多路径或较低timeout比例不证明严格deadline/总预算收益。系统性漏译、无可靠单答案合同、共错或费用失配时，回退原形式接口、可信语义检查/澄清、明确Unknown或标明best-guess身份的直接回答，而不让求解成功自动授权事实与真实执行。<!-- source-family:SF-2026-ARXIV-2603-17233 -->

形式系统不能推出答案时，还可以把“缺什么前提”交给模型提议，而不是让 solver 扩大自己的事实权限：从已可推出的 backbone literals 取少量 antecedents，生成新 commonsense literal，再用模型的常识性与相关性代理筛选，加入候选前提后重试条件推理。SAT 只证明给定全部前提下的 entailment，单条假设各自相容不保证它们与原前提联合一致，更不验证新常识或翻译真实；应另核 joint consistency、来源与语义，模型自评不能认证它自己补入的事实。[受限 ARGOS 对照](https://arxiv.org/html/2601.18595v1)仍有错误翻转与翻译失败，投票 fallback 必须保留 best guess 身份。Literal生成、评分、CoT、prefill和solver共同计价，平均CoT较少不等完整省算，内文阈值/成本冲突不拼精确配方；缺可信前提或预算耗尽时，回原solver、独立澄清与明确Unknown，不由可满足的假设自签正确结论。<!-- source-family:SF-2026-ARXIV-2601-18595 -->

## Search-based Planning 的边界

Chain-of-Thought 产生一条路径；Tree of Thoughts 等方法探索多个候选并评价/回溯。搜索可以提高某些任务成功率，却使模型 calls 近似随 branching factor 和 depth 增长：

```text
candidate_nodes ≈ 1 + b + b^2 + ... + b^d
```

Pruning、heuristic、budget 和 verifier quality 决定是否值得。模型自己生成并评分候选可能共享同一盲点，搜索更多不等于可靠性单调提高。

这条求和式计的是一棵每节点扩展 $b$ 个候选、到深度 $d$ 的完整树；实际 LLM calls 还取决于一次批量产出几个候选、评价器和工具怎样计费。搜索首先扩大“曾提出过正确候选”的机会，selector 再决定是否交付它，二者应分开验。回溯若只发生在沙箱或推理状态中，也不能撤回已经发送的邮件。

### 候选算子、状态身份与选择器

搜索开销也可以先付在训练数据上：在同一expert状态分出数个候选，让模拟环境执行完整rollout，以结果反馈形成critique，再合成比较各动作的deliberation供SFT；部署只生成学过的比较文字，不再真实展开同一搜索树。[SAnD的受限分支](https://arxiv.org/html/2507.07441v1#S4)因此把反事实执行与部署思考分开，expert动作和终局reward仍可错，平均reward/步数不是每一步的真实价值。多候选、全部失败rollout/critique和迭代训练都付费，测试输出也更长；思考文本与收益相关不证明唯一因果。模拟器、标签或净效用不合时，保原ReAct、较少可信候选与真实结果核验，不由没有test-time分支批准无搜索成本、忠实思考或任务完成。 <!-- source-family:SF-2025-ARXIV-2507-07441 -->

选择怎样扩树之前，还应冻结节点能执行的改写算子：换MCTS或Evolution而保持贫乏的draft/improve/debug接口，不一定获得有意义的新候选；改进算子的记忆范围、上下文与生成预算后，同一selection policy才可能表现不同。[受限MLE-Agent对照](https://arxiv.org/html/2507.02554v1#S5)支持把operator-set与search-policy交叉比较，不把整个prompt bundle的收益归给某一记忆cue，或宣称非greedy普遍优胜。搜索过程用validation、最后交付却在held-out test评价时，还要分开候选覆盖与最终选中：事后从全树按test挑最好者只是oracle诊断，不是线上免费selector。应共同保存算子/节点环境、proxy、搜索与最终选择、预算时钟和种子，计全部失败执行、生成/解析、搜索与独立验收费；预算改变可反转排名。算子支持、proxy或净效用不合时，保较简单greedy、可信固定检查与有限候选，不由更深树、更多medal或test选优批准通用研究能力。<!-- source-family:SF-2025-ARXIV-2507-02554 -->

搜索也可以先停在可见的计划前缀，而不等完整答案生成后才否决：先训练模型交替产生内部推理与可见输出，再让外部评价者从多个短计划中选择，或把被拒计划留在历史中，要求下一次提出不同路径，获准后才继续生成答案。[Plantain的受限接口](https://arxiv.org/html/2512.03176v1#S4)改变的是反馈进入搜索的时点，不让计划文本成为内部推理忠实性、动作授权或最终正确性的证明；原算法重试耗尽后还会从被拒计划中选择并续写，因此预算耗尽与批准必须分开记录。其用户反馈由模型judge模拟，首次可见计划前的thought-token数也不等wall-clock或最终获准答案的时延。训练划分与部分表述未闭，不能据此采用无污染跨域迁移或普遍质量增益。合成轨迹、SFT/RL、全部候选、judge、拒绝历史与最终验证均付费；评价不可信、计划反复失败或净预算不合时，保普通think-then-answer、有限重试与真实澄清，不由更早输出步骤列表批准任务已经进展或完成。<!-- source-family:SF-2025-ARXIV-2512-03176 -->

开放问题的搜索还可以先改变候选来自哪里：从功能相似但表面不同的领域拆出组件，替换现有方案中的对应部件；另一分支则先提出新的组件，或把隐含假设显式化后变异规则，再在新空间生成方案。[UoT的受限提示实现](https://arxiv.org/html/2511.20471v1#S4)区分这几种候选生产方式，不证明类比语义成立、搜索完整或改变规则后仍在解同一个任务。应分别保存原问题/硬约束、可质疑假设、组件来源与替换/变异谱系，并在原授权条件下重新验实际效用；新奇度不能作为越过原约束的另一张通行证。少量自建任务的模型canonicalization、距离与judge分数不是真实可行性，原接受式的高creativevalue亦不能补回被删的要求；更多类比可能降效用。全部跨域生成、拆解/池维护、规则搜索、筛选和独立执行回归都付费；类比、约束身份或净收益失配时，保原问题内的有限搜索、固定硬门与人工澄清，不由新规则下的漂亮方案或较高新奇度批准原任务完成。<!-- source-family:SF-2025-ARXIV-2511-20471 -->

候选会实际改写代码时，搜索节点必须同时保存程序版本与对话状态，而不只保留一个thought文本：从旧节点继续探索前，先恢复对应源码分支、history和验证上下文，再让有界agent读取局部错误、提出修改并运行固定检查。[R3A的受限RTL修复](https://arxiv.org/pdf/2511.20090v1)用外部测试进展与调用/错误成本构成启发式，随机分配宽深展开；定位候选只作起点，不封死候选外的修复。这让重访和反馈可归属，却不使启发式成为校准成功概率或完备搜索证明，原伪码的score/freshness更新不作为已验配方。测试可不暴露bug、gold波形一致亦不等完整spec成立；所有定位、分支恢复、失败调用/编译和独立需求验收都计费，软超时/token检查也非硬资源界。状态无法可靠恢复、oracle不完整或预算失配时，保单链/少量隔离分支、固定可信测试与人工诊断，不由更多重试或较高pass@k批准程序正确及生产可靠性。<!-- source-family:SF-2025-ARXIV-2511-20090 -->

组合程序的候选也可以放在同一DAG节点的多个alternative中，再枚举或采样各节点选择所形成的path，用共享子图减少重复评价。[EvoLattice的受限设计](https://arxiv.org/html/2512.13857v1#S3)按当前组合中的条件分数选择局部mutation/repair，不使该均值成为节点的独立因果贡献；保留best-so-far也不是泛化单调提高。源码signature只能帮助找重复，复用执行还须核闭包、输入、依赖、环境状态与权限；含随机或外部副作用时，不由相同代码直接重用观察或重放操作。多alternative组合仍可指数增长，图结构修复不认证函数语义。其NAS代理实验没有验证真实Agent/tool工作流收益，低相关proxy更不能当实际训练后架构质量；全部proposal、失败执行、组合采样/统计与cache驻留和独立任务回归均计费。复用身份、proxy或净预算不合时，保隔离候选树、较少显式组合与可信外部验收，不由图共享和较高局部分数批准免费搜索、因果归因与真实执行安全。<!-- source-family:SF-2025-ARXIV-2512-13857 -->

执行前的候选排序还可显式考虑检查负担，而不只预测哪个答案更对或运行金额更低。一条受限分支为工具的稳健表现、可调试性与参数复杂度指定人工cost，让同一LLM提出少量工具序列、合计代价后再顺序执行所选方案。[LIT的实际提示接口](https://arxiv.org/html/2511.14903v1#S3)把可检查性偏好放进plan选择，却没有独立oracle证明候选正确，要求“不牺牲accuracy”也只是一句提示。工具版本、任务/数据、cost各轴与聚合、fewshot、候选数和执行观察应共同保存；模型算出的低分不是确定性最短路证明，更不能替代工具参数、权限和最终任务核验。

较低人工cost首先证明选择更符合该偏好，不独立证明错误更少、人类debug更快或全链更便宜。有限模板题对照仍有质量反退，cost提示、多候选和示例共变；可读的模型系数也不保证其预测正确，未知当前答案质量时不能假设可免费oracle切回baseline。全部候选生成/比较、cost维护、数据/代码与预测工具、额外tokens和独立结果检查都付费，框架免训练不免工具预训；任务、cost校准、质量或净预算失配时，保留原baseline、固定已验工具序列与可信task verifier，不由可检查性分数批准普遍可靠、正确性无损和安全执行。
<!-- source-family:SF-2025-ARXIV-2511-14903 -->

搜索还可以先为启发式模型生产训练监督，而不只在部署时消耗更好的critic：从采样起点做有限次展开，把访问到的状态交给训练，并以到各frontier的已知路径代价加冻结target heuristic，取最小值形成bootstrap标签。[受限有限搜索分支](https://arxiv.org/html/2511.10264v1)将frontier接到共同辅助终点、反转边后求一次最短路，复用同一局部图给多个状态制标；这解决图内循环的标签传播，不是已知真实goal距离，也不使学得网络满足admissibility。应分别保存起点与展开策略、horizon、状态/边身份、非负代价和终端约定、target快照与训练人口，空frontier或不可达终端时保明确失败而不造有效label。更长lookahead增加已知边成本，也继续消费近似frontier值并选择性采状态，训练分布接近部署只是待验目标；不能由一次图solve或较少随机起点批准神经收敛与全局最优。全部展开/target前向、图驻留与最短路、网络更新和最终搜索回归均计费，同架构也不让node数自动等于时延。支持、近似误差或净预算不合时，保单步Bellman、只改采样的分支及可信启发式/独立任务核验，不由更深树或局部solve率批准开放行动与无限搜索。

<!-- source-family:SF-2025-ARXIV-2511-10264 -->

搜索的状态表示还可保留已经展开的转移关系，而不只读取当前节点的手工features：把explored history与frontier构成图，为各候选端点抽取局部邻域，经GCN和edge scorer选择下一条需展开的边，独立controller-synthesis算法继续判winning/losing。[GCRL的受限分支](https://arxiv.org/html/2512.15295v1)只让学习器拥有搜索顺序，不把Q分数或候选局部图当可交付控制器的证明。相同打印状态也须绑定转移/展开身份，邻域截取可能漏远依赖、对称图可能没有足够区分信息；训练/迁移只在特定已解支持邻域中采样，不能外推整个组合网格。应保存图/候选、邻域与encoder版本、训练支持、预算和真正DCS判定，展开AUC也不等墙钟；图驻留可OOM，学习/抽图/排序和全部验证费不能只按少展开结算。表示、资源或搜索支持不足时，保原DCS启发式/原搜索顺序、明确未解与可信形式验收，不由局部迁移提升或更少边批准通用最优、净速和真实动作安全。<!-- source-family:SF-2025-ARXIV-2512-15295 -->

剪枝的读出还可以来自模型内部，而不直接改写其activation或另生成一段critic：在候选末token的指定层/表示上训练分类probe，用logit排下一批延伸；完成后再提取答案、把同答案的分支分数汇总。[ThoughtProbe的受限分支](https://arxiv.org/html/2510.27355v1#S3)因此有两个消费者，节点排序与最终答案聚合不能共用一张正确性证书。CoT显式步骤的分类标签不等推理正确或忠实，固定token段也未必对应完整思考；binary分类器没有自动取得同人口BT偏好胜率或跨任务校准资格。即使单branch次序可用，不同branch数的logit和仍依赖零点：两条各1可压过一条1.5，全部减1却反转聚合选择，故该和不是已归一的答案概率。应绑定base/checkpoint、层/读出位置、probe标签与split、分段/beam、答案抽取和聚合尺度，分别验正确候选覆盖与实际选中率；候选中有正确答案不保证selector找得到，部分任务仍输vote或普通CoT。全部造标/hidden抽取、选层/probe训练、已剪及完成分支、答案归组与独立正确性回归都付费，更多深宽亦会退步。读出权限、人口或净收益不合时，保单链、固定预算采样/普通vote与独立任务verifier，不让较高CoT logit批准内部真思考、最优聚合或真实action。
<!-- source-family:SF-2025-ARXIV-2510-27355 -->

把搜索树合并成共享图之前，必须核对“同一状态”的执行含义，而不只比较打印出的目标。[一条形式证明分支](https://arxiv.org/html/2510.01346v1#S2.SS1)按目标表达式、局部context表达式与局部变量名等价共享搜索，但tactic的全局状态可能破坏等价，动作history还要保留以限制循环；相同目标文本不能自动继承另一分支的执行结果。非正式reasoner可提出lemma与proof sketch，形式反馈分别保留已证lemma、修订尚未证出的部分，预算耗尽未证不等反证；局部tactic成功后仍须把候选渲染为完整Leanfile，核kernel、公理与实际lemma依赖，形式成立也不认证原自然语言已被忠实翻译。这改变共享搜索与反馈的交接门，不是MCGS或金牌成绩证明普遍优越。状态重建、全部并行proposal/搜索、formalization、完整核验及RL/TTT都付费；全局状态、形式化语义或净预算无法核对时，保留未合并分支、原statement与人工澄清/独立验收，不让去重或局部已证自行签发全任务完成。

<!-- source-family:SF-2025-ARXIV-2510-01346 -->

形式核验还可用于生产验证器自己的抽象程序，而不只检验完整证明：先固定concrete operator、抽象域及DSL，让语言模型提出候选transfer function，经语法/type/shape检查与有限修复后，交独立语义checker判断是否覆盖所有合法输入；只有该全局检查通过才交付。[一条受限合成分支](https://arxiv.org/html/2511.13663v1#S3)另把失败反例的违反量聚合成cost，提示下一轮候选。这里全局证明负责发布，有限样本cost只负责搜索；零samplecost、能编译或更流畅的解释都不取得soundness权限。Operator语义、抽象/具体化关系、关系约束、DSL/checker版本与候选/反例必须绑定，局部单赋值也不自动保护全部关系不变量。

固定下降门槛只能约束成功改善次数，不保证总能生成下一更好候选或降到零；预算耗尽返回未证best-code仍是失败，不应发布为已证transformer。非线性算子若实际依赖人工证明，须保留这个责任而非称端到端SMT；原稿GELU单调/端点interval论证有反例，本处不采用该具体证书或所有operator已sound的主张，也不虚构实际checker已误接纳。全局sound与抽象精度亦分开验：原威胁模型、正确样本分母及下游网络决定可认证比例，有限任务退步或过松bound不由形式valid抵消。全部候选/修复、静态/全局检查、反例采样与cost、人工证明和certifier运行均计费；语义、checker能力、精度或净预算不合时，保已验手工transformer、更保守域与明确未证结果，不由量化反馈或少轮成功批准通用收敛、最精确或净加速。
<!-- source-family:SF-2025-ARXIV-2511-13663 -->

多次采样若总沿同一工具路径，候选差异还可来自可用模块，而不只改变文本随机性：给同一问题开放不同的模块子集，让每条策略按真实调用返回续写下一步，再把各自完整trace与答案交给比较器。[CAViAR的受限分支](https://arxiv.org/html/2509.07680v1)用成败示例提示critic选择整条策略；比较器只读文本调用记录，不重新观察视频，因此它取得的是候选选择权，不是新增感知证据或重写已执行结果的权力。模块返回、可见区间、策略支持和selector示例须共同保存，多个相同答案也可能共享感知错误。局部质量提高不隔离额外策略/调用预算的全部收益，强制猜选项更不等正确性已验证；所有分支、模块感知/检索、完整trace、critic和独立结果核验均付费。模块支持或selector校准失配、共同错误不可控或净预算不足时，保留单条已验策略、直接观察与可信任务验收，不由更流畅的比较理由批准事实或真实行动。
<!-- source-family:SF-2025-ARXIV-2509-07680 -->

固定选择题还可先强制覆盖每个答案假设，而不让第一次偏好决定只解释哪一项：分别要求模型在“该选项正确”的条件下生成短支持理由，再把原题、全选项及这些理由交给同一消费者仲裁。[BiasPrompting的受限分支](https://arxiv.org/html/2511.20086v1#S2)改变了候选论证的覆盖，却没有增加独立事实；错误选项也会被编出流畅理由，多份理由可共享偏见或反向锚定答案。应保存选项/顺序、每份假设与理由、最后仲裁模板及全部调用，不把两阶段描述成已证单次forward或将三种排列当全排列稳健。原质量有模型/任务退步，极小差额的未配对显著性不代真实共同错对计数；准确率改善亦不证明已识别内部推理机制。全部选项理由、较长仲裁context、失败解析与独立答案回归均计费，生成token较少不单独认证端到端省费。假设支持、仲裁或净收益不合时，保直接选择、短CoT/固定预算vote与可信答案检查，不由穷举选项名称或可见辩护批准穷举事实、确定真值和普遍去偏。<!-- source-family:SF-2025-ARXIV-2511-20086 -->

候选生成与选择还可以使用不同生成范式，而不只给同一个AR模型增加采样：让DLM以多次并行denoise提出一组下一段thought，再把原问题、已有路径和整组候选交给AR evaluator，输出所选index及理由，继续树式展开。[Diffuse Thinking的受限接口](https://arxiv.org/html/2510.27469v1)消费的是完整片段，不是逐token接受/拒绝的exact speculation，不能继承原AR分布或让selector自动取得正确性。Denoise步数、候选长度/数量、两端checkpoint/模板、索引解析、路径与停止预算须共同保存；一个prefill可读整组输入，不等完整index/reason只需一次物理forward或费用不随输入增长。独立预测丢相关的分析也未证明当前两模型的真实误差关系，打印MI差方向/联合分布资格未闭，不由Fano名称授AR必修复DLM或每步更接近真解。应分别验候选覆盖、选中正确率、整树任务质量和端到端资源，pass@k有正确候选不等selector成功，局部任务仍可低于AR。全部proposer预训练/可选单步SFT、所有候选与denoise、padding/跨模型交接、evaluator整组prefill及理由decode、失败分支和独立任务核验均付费；理想并行lane/FLOPs及未闭70B硬件口径不认证16倍或生产吞吐。候选、selector或净预算失配时，保普通AR proposal、固定预算采样/vote与独立任务verifier，不由更快提案或流畅理由批准最优思考、答案真值与真实action。
<!-- source-family:SF-2025-ARXIV-2510-27469 -->

### 候选空间、共享与档案管理

对能拆成局部约束的形式任务，还可以改变候选空间的几何，而不只扩大搜索：让每个factor能量对被优化变量保持凸，再以非负权重求和，在声明的凸relaxation上做投影求解。凸性在组合后保留，避免新增非凸局部陷阱；但正确性还需要valid解的certificate、无效margin与足够小的近似误差，不能由ICNN架构本身认证离散答案。Context分支可以非凸，决策变量的convexity责任仍须单独检查。

[CCEM的有限组合任务](https://arxiv.org/html/2605.23395v1#S3)支持这个条件分支，不证明任意推理可化为可解凸程序：Birkhoff约束不是含diagonal的完整N-Queens凸包，fractional结果还需greedy decode，表达性/平坦区域与离散validity仍成压力。预训练factor、unrolled solver、随机warmstarts与重复投影全计费；正文预算口径及“凸landscape仍multimodal”的矛盾不拼成统一recipe。Relaxation、certificate或最终约束无法核验时，保留原搜索、明确离散solver与独立verifier，不以低energy或局部最优为提交证明。<!-- source-family:SF-2026-ARXIV-2605-23395 -->

搜索预算也可以分给同一问题的不同表示，而不只在一个statement下增加尝试。形式证明中，可生成带等价证书的rewrites，在各自状态上搜索，再把通过Lean核验的proof提升回原命题；[受限rewrite-ensemble研究](https://arxiv.org/html/2605.22257v1)将proof变换的等变性与成功概率不变性分开。采样覆盖加上每rewrite尝试数也趋于无穷，才支持其极限invariance；固定总预算、相关attempt或有偏sampler不能直接继承，有限实验也有模型/题集反退。改写生成、排序、全部尝试和证书/Proof核验共同付费，普通自然语言相似不构成等价证书；等义性、预算或净成功率未通过时，保原statement搜索、少量已核rewrite或确定性solver，不以更多表达变体认证任意推理稳健性。<!-- source-family:SF-2026-ARXIV-2605-22257 -->

候选之间还可以共享一部分策略，再把核验放到一组候选之后，而不让每条分支完全独立生成和逐节点检索：按段落比例取前一候选的策略尾部，提示下一候选另找方向；整列候选再共同条件化检索结构triples及来源原段，汇总为后列的输入。[受限候选共享分支](https://arxiv.org/html/2509.03918v1)改变的是分支可见信息与检索/汇总频率，不保证候选真正不同、相互独立或摘要已经纠正事实。比例须绑定段落边界与提示，原索引/矩阵边界和summary参数未闭，不补成可执行搜索recipe；KG抽取/去重也没有取得完整事实或删除传播权限。局部去通信对照与同源judge只支持有限选择，更多行列仍会质量平台或反退；local分钟数与不齐的调用预算不认证复杂度阶降低或一般加速。图构建、全部prefill/候选生成、检索/summary、调参及独立原文验证全计费；共错、信息支持或净预算失配时，保留独立候选、更频繁核验及简单CoT，不由共享与汇总给答案或真实执行签字。
<!-- source-family:SF-2025-ARXIV-2509-03918 -->

搜索的变化也可以发生在候选结构之间，而不只让语言模型重写整段文本。[一条受限结构分支](https://arxiv.org/html/2504.20643v1)先把已有候选解析为树，再沿两树的最小编辑路径提出中间结构，经任务value约束筛选、另按novelty排序，最后才交模型转回文本。编辑路径规定的是proposal空间，不保证每个中间树语义有效；解析/修复后的合法结构、筛后新颖与未筛全体质量必须分账，不能让共享parser或模型摘要兼任独立真值。结构解析、候选枚举、约束/ranking、回译和人审都增加费用，有限领域中更多变化也伴value退步；结构不适配、parser失真或价值约束不可信时，应回到原候选、普通文本变体与独立任务验证，不由树距离或新颖排序自签创造力/安全。
<!-- source-family:SF-2025-ARXIV-2504-20643 -->

搜索可执行策略时，存档准入也可同时保留新颖分支与局部质量改进：先用代码表示的近邻和独立声明的novelty判据决定是否加入新分支；若不新颖，再与指定近邻在同一对手/评价条件下比较，决定是否替换。[受限自博弈分支](https://arxiv.org/html/2507.06466v1#S3)用两方archive交替提供proposal条件，不要求预先手定行为格子，却仍依赖embedding、judge与对手人口，文本不同不证明策略新颖，局部胜出也不等全局更好。应保候选/parent、novelty依据、对手与fitness版本及替换理由；archive存活不授真实执行，代码仍须隔离运行和独立任务/安全检验。全部生成/修复、近邻/判分、比赛和验证都付费；表示失真、对手漂移或预算不足时，保已验incumbent、固定比较池与普通单谱系搜索，不由填满archive或有限回测批准开放式自改进。
<!-- source-family:SF-2025-ARXIV-2507-06466 -->

若模型的提案反复集中在少数结构区域，还可先按可计算复杂度固定划分 niche，各区分别保留父代、生成变体，并机械检查有效性、新颖性和区内归属，再用反馈更新下轮启发 prompt。[受限架构搜索分支](https://arxiv.org/html/2510.01472v1#S3)把覆盖约束放在 proposal 人口，而不是只期待 archive 自行长出差异；代价是分区先验可能错切有用邻域，每区有候选也不证明区内覆盖或真实设备 Pareto 完备。零成本 proxy 的高相关不保最优候选，预测质量回写知识库仍是同一代理，不能与查表或实测 latency 混成独立质量证据。中途 archive 的接纳/父代选择规则也须单独核验，最终 non-dominated sort 不能撤销此前人口对搜索的影响。Predictor 标签与训练、所有提案/无效重试、KB 更新、proxy/profile、最终架构训练与设备复验均付费；分区、代理或净预算失配时，保留更宽/随机探索、固定比较池与已验候选，先做独立质量和硬件评价，不由填满 niche 或更好代理 front 宣布搜索最优或分钟级全成本。

<!-- source-family:SF-2025-ARXIV-2510-01472 -->

搜索的启发来源也可先分给多个文献专家，再按重合与质量平台合并成当前建议，保留reflection memory供后轮消费。[RevoNAD](https://arxiv.org/html/2512.05403v1#S3)的具体算法以较低reward variance提高ε、增加探索，较高variance偏向利用；motivation文字的相反方向不能混入执行，附录经验均值Q也不补成已验神经value网络。专家共识与Jaccard稳定只是停止代理，不证明建议正确或搜索收敛。ResNet18起点、三代每代五次搜索及分类四run仅支持有限设计，其他NAS空间/预算不同不授同费优越，latency降低亦有accuracy代价；人为加噪的绘图envelope不是真实CI。应保文献/专家、合并与ε规则、memory/parent、候选训练和Pareto评价身份，全部检索、模型调用、失败候选训练及独立设备回归均费；方向、代理或净预算不合时保固定启发、较宽受控搜索和已验incumbent，不由稳定共识或少trial批准通用自改进和全局最优。
<!-- source-family:SF-2025-ARXIV-2512-05403 -->

架构生成还可以把可复用代码与真实训练反馈分成两份资产：先沿符号作用域与依赖关系收集代码块，排序后检查AST、编译和隔离导入，再让配置模型调用这些块训练，保存真实日志、拟合性能读出，并在积累一批成功运行后更新生成器。[NNGPT的受限分支](https://arxiv.org/html/2511.20333v1#S2)把程序制备、配置资格和训练效用分开；import通过不证明任意forward可执行、代码功能等价或达到目标accuracy，去空白hash也不认证结构新颖。代码/依赖、配置schema、训练数据与seed/预算、日志、预测器和更新checkpoint须共同绑定，不能拿schema成功率当模型能力，亦不能因整体相关较高就让预测器安全淘汰所有候选。局部数据集相关可近零或为负，长适配还会损格式，新生成结构短训也可弱于旧模型；旧模型和不同trial/epoch对照不批准普遍持续改善。全部库构建、LLM生成/修复、真实训练失败、读出拟合与周期适配、独立最终训练和回归均付费。依赖、预测支持或净质量不合时，保已验代码/显式配置、原生成器与成熟受控搜索，不由更少推荐数、可解析JSON或一轮反馈批准自主研究、全局最优和净提效。<!-- source-family:SF-2025-ARXIV-2511-20333 -->

系统配置搜索还可同时读取量化trace与可视化执行轨迹：将失败现象交给多模态消费者提出配置，再由模拟/profile反馈更新候选。[受限DSE分支](https://arxiv.org/html/2512.08476v1#S3)因此增加了反馈通道，不让视觉解释拥有硬件可行性或驾驶安全权限。配置、仿真/ROS版本、trace、目标和候选谱系应共同保存，Pareto容量指标也不是财务成本。

280点有界配置空间与参考人工核验保留，GA初始化/预算未配平、ROS版本冲突不补统一实验。所有模型调用、失败配置、模拟/profile与独立实际系统核验计费。仿真、反馈或预算失配时，保已验配置、成熟受控搜索与真实硬件测试，不由轨迹更好看或局部Pareto前沿批准全局最优、自动驾驶安全与生产部署。<!-- source-family:SF-2025-ARXIV-2512-08476 -->

搜索坐标还可以来自算法在一组固定workload上的实际反馈，而不只来自源码或设计描述：把若干运行指标组成向量，再用外部词刺激提出properties、问题映射、设计和可执行程序，运行后才把新反馈写回搜索记录。[这一受限算法设计分支](https://arxiv.org/html/2510.03851v1#S3)还以旧词刺激与反馈拟合GPR，在新词组的预测中选取较接近目标方向者；模型拥有下一次刺激与设计的提议权，真实运行拥有观察权，独立正确性和未参与选择的workload仍拥有验收权。有限反馈向量相同不表示程序功能等价，向量离旧点较远也可能只是更差、噪声或遗漏了资源代价；指定目标不保证存在可实现程序，词名更不证明设计具有对应的数学机制。应绑定workload、指标单位、程序与环境版本、无效/超时状态和候选谱系，将反馈搜索与最终选择分开；在同批trace上反复挑最优再报告该批分布，不能当作独立泛化。可执行候选数也不是完整生成预算，prompt中的只读/确定性要求和时间、内存watch不构成隔离或安全证书。全部词/设计/代码生成、失败修复、GPR反复拟合、各候选运行与选择、独立质量及成本回归均计费；反馈支持、可达性或净收益不稳时，保留人写heuristic、已有受控搜索和冻结heldout replay，不由新颖分、命名或少量API费用批准通用创造力、全局最优与生产替换。

<!-- source-family:SF-2025-ARXIV-2510-03851 -->

Workload 性能向量除了引导搜索，也可以决定选哪些成员组成候选集合。若每个实例以集合中表现最好的成员计分，首个成员可按平均表现选，之后按它给**当前集合**带来的逐实例正改进之和增加成员，而不照单体均分拿前几名。两条向量相距很远，可能只是其中一条处处更差；[EoH-S 的受限分支](https://arxiv.org/html/2508.03082v1)用距离提出互补父代，再用集合的真实边际改善验留。固定候选池的选择不保证开放搜索的全局最优，原测试也并非每个切片都获益。集合的离线上界需要知道谁在每题最好，部署时必须为运行多个成员并判分付费，或单独验收在线选择器；若两种都不合算，保留可预测的单一 heuristic。<!-- source-family:SF-2025-ARXIV-2508-03082 -->

经验反馈还可以改变下一题的完整计算结构，而不只给固定agent追加一段提示：先让Guide读取当前问题与经验库，提出包含模型调用、工具及分支/迭代的完整策略，再由执行器逐个运行候选。[受限经验策略分支](https://arxiv.org/html/2511.11519v1#S3)把两份状态分开：每个候选从新的局部执行状态开始，跨题记忆只保存带问题、trace、成本与反馈的经验，经Consolidator归纳/删除后成为下一题的生成条件。其原算法返回首个候选答案，不以本题verifier挑最佳答案；其他候选提供比较经验，并非免费的在线答题提升，也不是更新模型参数。

可执行策略仍是proposal，不因过去成功就获得修改权限、预算或工具环境的权力；第81章的runtime须按当前授权和状态检查生成产物，这是一项采用边界，不是原grammar已证明隔离或安全。原经验更新依赖ground-truth反馈，错误或过期归纳也会污染后续策略，因此应绑定策略/执行器版本、经验来源、局部与跨题状态边界，并保更新前评价与独立留出人口。Guide生成、全部候选执行与失败、工具/verifier、整份记忆读取/归纳和独立末验全部计费；只报排除反馈/更新的执行美元，不能批准全流程净省。反馈或权限不可验证、分布漂移或总费不合时，保已验固定workflow、原始执行证据与冻结经验，不让一份生成代码、较短对话或局部高分自行成为新的控制规则。

<!-- source-family:SF-2025-ARXIV-2511-11519 -->

### 反馈复用与 incumbent 接受权

开放环境里，搜索剪枝还须区分“当前前置条件不满足”与“永久不值得探索”。一条[受限规划分支](https://arxiv.org/html/2602.17622v1#S4)把 observation、hypothesis 与 proposed action 保存在外部 typed evidence tree，以预计剩余步数和启发式 difficulty 分配预算；剪掉的分支仍留在树中，新证据或可用凭据改变其 precondition 时重新评价并恢复候选。这里可撤销的是 search-support 决定，不是已发生的世界 effect；LLM 预测 horizon 与经验难度阈值均是排序代理，不授完整性、MCTS soundness或执行授权。Tree／证据传播、重复评价与额外模型调用有费，也可能受外部假证据、遗漏分支和 token预算误导；原三模型／三 trial 的 best-of-three与mean表述不一致、累计组件消融和不同tool接口不能证明reopen单独造成headline成功率，公开walkthrough还限制任务外推。证据未能可信满足前置条件、heuristic失准或预算不值时，应保留更宽搜索、真实observation与独立终局verifier；简单稳定任务继续普通静态剪枝，不从一次未成功授永久排除。<!-- source-family:SF-2026-ARXIV-2602-17622 -->

候选程序不断改写时，反馈还需要可归属的谱系。只按语义相似度检索旧plan或summary，可能把另一条分支的失败误当当前候选已经失败；一个更窄的复用分支让plan/summary与对应parent-ID关联，只在匹配候选谱系时作为下一次改写条件。它保留“这条经验来自哪个程序”的约束，文本summary仍只是对已有执行反馈的解释，不是当前程序的因果事实或正确性证明。<!-- source-family:SF-2026-ARXIV-2512-24077 -->

如果每一轮只把当前第一名交还给模型，早期占优的思路可能挤掉日后可用的分支。[FunSearch 的候选循环](https://doi.org/10.1038/s41586-023-06924-6)固定程序骨架，让冻结模型只提议改写其中一个函数；独立评价通过的候选才写回分组的程序库，各组分开演化、周期性迁移，下一轮提示可从库中组合多个已评价的例子。于是**本轮谁能入库**与**下一轮用谁启发生成**是两个决策，都不是训练模型参数。评分签名只代表受测输入上的表现，不证明程序等价或能在生产环境执行。部署前还要用独立输入和资源上限检查，完整记录失败运行与搜索费用；评价不可自动验证或成本失控时，仍可保留固定候选、传统搜索和人工验收。<!-- source-family:SF-2023-DOI-10.1038-S41586-023-06924-6 -->

评价预算也可分层：先用局部fast-fail检查筛掉明显不值得继续的候选，再让完整evaluator决定全任务结果。谱系管理、summary生成与早筛增加状态和调用成本，也可能过度限制跨分支经验迁移；局部通过不授全任务成功，早筛也可能错丢有价值候选。[LoongFlow v1 §4.1.1/Algorithm1/§5.4](https://arxiv.org/html/2512.24077v1)只支持作者程序搜索下的归属与预算机制，不证明summary可靠、科学成绩可迁移或搜索最终找到全局最优。反馈身份不明、代码变化已使经验过期或早筛不可信时，应保留原始执行结果、重新跑完整评价或回退普通宽搜索，而不是把近邻文本当新候选的验收。

搜索对象还可拆成“当前history怎样生成下一step”的模块与“怎样反复调用step”的metapolicy，各用便宜代理先筛，再组合交完整任务验收。[ARM的受限分支](https://arxiv.org/html/2510.05746v1#S3)先在baseline CoT小窗替换step、沿baseline继续估终局，再用原step优化meta后换入新模块；窗口得分属于prefix、候选片段和continuation的联合接口，不是局部step真值，也不证明替换后全程state分布仍相同。应保baseline/模块/调用策略、窗口与实际续写人口，不能从语法有效、critic解释或局部均奖推全局最优和无损迁移。原TV/hazard论证未闭时，不把模块契约补成一般value保证；完整组合也有任务反退。Designer/critic、全部baseline轨迹/失败搜索、内外层调用、选参和独立新任务验收均费；代理、接口或迁移失配时，保原CoT/固定meta、完整evaluator与真实终局，不由one-time搜索或局部低错误率批准任意caller复用和净速。

<!-- source-family:SF-2025-ARXIV-2510-05746 -->

搜索骨架也可以随当前问题逐节点生长，而不先选一张全程复用的图：轻量controller读取已有节点的状态与已选策略，逐条提议是否连接前驱、在边上采用哪种文本策略；有非零连接时再调用冻结LLM生成新节点，全零选择则转向最终回答。[这一受限动态DAG分支](https://arxiv.org/html/2510.04116v1#S3)把结构提案与节点内容分开，但策略提示不是内部认知操作，图无环也不证明节点内容、逻辑依赖或最终答案正确。有限结构可表达还取决于边标签有非零支持和预算足，不意味着容易找到或全局最优。采样身份必须同时包含新增边和终止事件，不能在训练log-prob中只记录已接纳边、遗漏受policy控制的全零停止后仍称完整law或无偏更新；空前驱均值、预算和终答规则未闭处也不补recipe。可读hidden是这条controller的输入权限，不是普通黑盒文本接口免费获得的状态；较少骨架采样次数还需计所有状态维护、策略prompt、失败节点、最终回答和controller训练。应保实际图、生成轨迹和独立任务验收，分别比较固定链/固定图、结构选择与动态生长的质量和全费；支持、停止或净收益不稳时，保已验固定流程与可靠verifier，不由拓扑覆盖、短内容token预算或冻结LLM批准推理正确、低复杂度和净速。

<!-- source-family:SF-2025-ARXIV-2510-04116 -->

多链搜索还可以在生成后重组候选依赖，而不只动态生长图：先自/交叉核验各链，再合并相似step成DAG，以乘积或NoisyOR式累积分数后选路径。[MGRS的受限分支](https://arxiv.org/pdf/2511.23136v1)把局部判断交给图重排consumer，但同模型与共享祖先造成相关错误，合并相似文字不消依赖；必要前提是否AND、替代路径是否OR也应由任务决定，未校准局部分数只能作启发式，非真实成功概率。应保存生成谱系、合并映射、判分/聚合版本与所有失败支路，并独立核最终答案；强制分支也会制造幻觉。全部生成、self/crossjudge、图构建与重排均费，局部24点已有verifier及特定搜索比值不授通用净速。依赖、校准或预算不合时，保单链/普通vote、较少候选与独立终局verifier，不由无环结构和高路径分批准逻辑正确或最可靠答案。
<!-- source-family:SF-2025-ARXIV-2511-23136 -->

候选改写的内循环也不必固定为“抽一条历史、生成一个答案”：可以把读取谱系与资料、选择修改方向、编辑、编译、测量和失败诊断交给同一个有界 coding agent，自行决定下一步。但自由的是 variation proposal 的内部步骤，不是 incumbent 的接受规则；外层仍须先验 correctness，再按冻结评价集合比较质量与资源，只有符合接受准则的版本才持久。失败尝试可保留为带上下文的反馈，不能因为 agent 已解释它就写成接纳的程序谱系。<!-- source-family:SF-2026-ARXIV-2603-24517 -->

这条分支适合修改空间难预先写死、且编译与测量可验证的程序；它新增资料检索、试编、profiling、长对话与 supervisor 干预费用，也可能在同一 benchmark 上不断择优而过拟合。[受限单谱系 attention-kernel 搜索](https://arxiv.org/html/2603.24517v1)只支持披露硬件和 workload 的探索接口，不证明 agent 内循环优于同预算固定改写、最终 kernel 延迟等于搜索成本，或开放搜索必然更可靠。正确性判据不完整、测量噪声大、旧义务回归或预算耗尽时，应保留已验 incumbent、扩充独立测试并回退固定 variation/人工诊断；模型仍只提出修改，checker 和接受准则拥有 commit。

两角色程序搜索还可以把跨轮档案与轮内纠错分开：strategist读取high/low/recent记录，包括invalid尝试，implementor在当前轮有限修编；轮后重置两角色context，但继续保留档案。[AUTO的受限分支](https://arxiv.org/html/2511.22651v1)让失败提供proposal反馈，不把失败代码变成合法incumbent，也不由reset清除历史偏差；外层correctness与冻结性能评价继续拥有接受权。无文档的WMMA编译失败说明工具/知识支持仍是依赖，有限shape/容差和三次kernel均值不认证任意输入或服务SLO。代码向量的探索标签一致也不是BO等效、regret或实物最优；价格/工资投影须保估算身份。所有档案/模型调用、失败编译与运行、双GPU驻留、profiling和独立正确性回归全费，不能只计获胜kernel。工具支持、验证或预算不合时，保已验incumbent、较窄固定variation与人工诊断，不由角色分工或短轮次批准全自动可交付程序和实际净省。
<!-- source-family:SF-2025-ARXIV-2511-22651 -->

只有少量 I/O 而没有完整文字 specification 时，还可以先限制“怎样提出变体”，不只放宽候选存活门：用从常数、标量变换到条件与循环的简单构造优先提示，引导 mutation；将可见例按声明启发式分阶段加入，并在后阶段重放旧例，把执行差额继续反馈给改写器。[受限发现搜索](https://arxiv.org/html/2605.15334v1)里的 prior 仍是 prompt 偏好，不是强制 AST 顺序、最简程序证明或完整复杂度量度；有限可见例全过仍会在隐藏例失败。Parent/变体、当前 curriculum 与 replay 集、错误反馈和评分应分别保存，少量隐藏输入也不证明全函数语义。更多岛或轮次可以退步，等采样次数不等反馈与 context 全预算；模型、sandbox、迁移/重试及独立隐藏验收均付费。Prior 失配、复杂度罚项未闭或旧例回归时，保留已验 incumbent、普通宽变异与更有区分力的独立测试，不让“更简单”替程序正确性、未见输入或真实执行签字。<!-- source-family:SF-2026-ARXIV-2605-15334 -->

搜索人口的存活门还可以与已接纳程序的 commit 门分开。若候选始终留在隔离的设计搜索环境，可暂时保留只通过部分当前测试、但在资源或结构上有用的分支，再逐代提高存活阈值；同时以正确性测试比例和面积、延迟、功耗维护多目标候选。它允许探索中间的不完整设计，不允许把它替换已验 incumbent，更不能进入真实执行。任务要求每个中间版本都合法、测试覆盖不足或隔离不可保证时，原来的严格 correctness-first 剪枝仍更合适。<!-- source-family:SF-2026-ARXIV-2604-15001 -->

[COEVO 的有限 RTL 搜索对照](https://arxiv.org/html/2604.15001v1)支持这种分层门的可行性，但逐步抬到所有当前测试通过，仍不是完整功能或安全证明；最终 Pareto front 也须重新接受独立 validator。部分面积—延迟乘积更好时单个分量仍可更差，某些任务始终失败，消融又混合改变排序和测试反馈，不能把全部收益唯一归于放宽早期门。多人口、修复、增强 testbench 与 EDA 测量均付费，完整搜索后的 Pass@1 不是一次模型生成的同预算结果。反馈失真、质量/资源目标冲突或预算耗尽时，保留旧 incumbent、严格门与更强独立测试，不让有限 test fraction 取得语义真值或发布权。

从历史解检索出可用操作，还不等于知道它们应以什么顺序执行。对有可靠形式状态与前置条件检查器的任务，可以从检索到的成功 trace 构造操作 precedence graph，把出现频率和先后关系作为当前候选的排序 prior，再由 symbolic executor 检查提议是否可执行。Retrieval 拥有候选支持集，历史图提出顺序偏好，executor 才拥有合法状态转移；历史中常见的边不是当前任务必需的依赖，也不能自行签发最终证明。<!-- source-family:arxiv:2603.04852v1 -->

这用图构建、状态过滤和多次模型调用换取更窄的搜索；检索集过小会直接漏掉必要操作，局部 precedence 又不能保证全局深度一致。[相同逐步执行器的受限对照](https://arxiv.org/pdf/2603.04852v1)在固定模型、形式输入和超时下，检索加图优于仅检索，支持将覆盖与顺序分别验收，但没有评价上游视觉/解析，困难长证明仍会失败。历史库、形式化或前置条件不可靠时，应保留更宽候选、确定性搜索与独立终局 verifier；简单任务继续用直接计划或普通检索，不把 prior 当作开放环境的事实与安全授权。

在部分可观测环境中，固定 branching factor 也会浪费预算：某些节点只有一个可信方向，另一些节点存在
高 epistemic uncertainty。Planner 可以把“请求展开”显式化，并给整棵搜索树共享 leaf budget：

```text
current belief node
→ expose uncertainty / branch request
→ allocate bounded local alternatives
→ execute or simulate observations
→ prune by external evidence
→ return unused budget to global pool
```

自报 uncertainty 不是可信概率，teacher retro-annotation 也可能教会格式而非真实校准；因此 branching request
只能影响候选预算，不能绕过 policy、tool authorization 或 completion evidence。固定单路径在低风险、成本敏感
或 verifier 弱时仍合理；固定宽搜索在可并行且每个分支便宜时更可复算。动态 branching 只有在 uncertainty
calibration、global budget 和 branch-state identity 同时可观测时才有意义。

不确定性也可先服务失败轨迹的局部重试，而不在每个节点同时长出一棵宽树：在给定参考 plan 的各工具步采样候选、执行多数选择并记录候选分布 entropy，终局失败后按高熵位置依次换未执行候选，再从该处重放后缀。它把预算分给哪次动作选择重新考虑，不识别唯一错误原因，也不从零生成新 plan。 [EGB 的有限对照](https://arxiv.org/html/2604.12126v1#S5)只以 deterministic simulator/reference终态验收；真实副作用是否可恢复须由工具与Workflow另外保证，不能把搜索回放当已执行effect的rollback。多次采样、重复后缀和白箱logits-only forwards都计费，少outputtokens不等少总求值；信号失准、状态不能重建或预算不值时，保留单路径/固定宽搜索与独立终局verifier，停止探索而不放大不可逆动作。<!-- source-family:SF-2026-ARXIV-2604-12126 -->

搜索分支也可消费已经探索过的兄弟信息与失败文字，而不只根据当前轨迹或候选entropy重试：为节点保留本branch观察、同层兄弟和过去error，分别让step evaluator提出展开优先级、answer evaluator提出继续或终答。[FGDIP的受限分支](https://arxiv.org/html/2510.05577v1#S3)因此新增可回读的搜索状态，却不让sure/maybe/impossible成为校准概率；错误剪枝仍可能丢掉唯一有效路径。只见question和候选答案的相关性judge不是读过全部原文的正确性oracle，拒绝产生的error反馈与兄弟传播也可能重复同源盲点，应保节点/来源/失败原因和重开身份，不把拒绝当环境已证错。节点生成、所有分支/重试、检索、两个evaluator、context驻留与外部验收均费，少搜索步不证明比单路径更快；本法所报token与时延也可高于普通ReAct。支持、剪枝质量或预算不合时，保宽候选/显式硬上限、原文回读与简单ReAct或固定搜索，不由judge通过、DFS终止或反馈一致授事实与执行权。

<!-- source-family:SF-2025-ARXIV-2510-05577 -->

保留有限候选还可用particle重采样分配下一轮祖先：对各prefix打分后复制被选者，观察权重过度集中时调平分配，再用每个祖先的一次额外successor试读调节选择。[ePF的受限分支](https://arxiv.org/html/2510.05825v1#S3)将探索控制放到resampling consumer，但等权clone也可有高entropy/ESS，权重多样不等语义覆盖或正确分支；被丢弃的lookahead只是选择依据，不是已执行或已证实后继。PRM同时引导与最终选答仍可共同误判，调温/乘后继分数改变目标分配，不自动保真实posterior无偏。原ESS与温度印式、正文和算法不一致时，只保这份控制分工，不私补完整采样配方。所有particle续写/评分、试读后丢弃的生成与PRM、驻留/重采样和独立答案核验均费，等候选数不等同token或时延预算。评分、祖先身份或净收益不合时，保普通PF/独立BoN、硬预算与可信外部verifier，不由更平分布、更多步骤或局部pass率认证全局搜索与正确性。

<!-- source-family:SF-2025-ARXIV-2510-05825 -->

分支预算也可分配给不同完整模型，而不只重采样同模型prefix：为每个model保留一个已生成head，按候选reward与答案一致性的组合选入集合，只为上轮胜者生成新head，最后在已选集合中作BoN。[RoBoN的受限分支](https://arxiv.org/html/2512.05542v1#S3)因此把未选head变成可复用状态，但总生成n条不等最终n个候选，末轮未选head仍被丢弃；低预算可不及单模型。跨模型reward须连同各自empirical-CDF校准语料/映射保存，字符串一致也不证明语义相同或真值。应绑定model suite、head/selected身份、校准与最终selector，另验原始质量和全费；预制校准、全部候选/丢弃项、reward、多模型驻留与串行补样都付费，等生成条数不等同token、显存或时延，未测runtime不能断言单BoN在任意预算永远追不上。校准、预算或净质量失配时，保单模型/均匀portfolio、固定硬预算和独立答案检查，不由一致性、局部均分或training-free批准免费搜索与正确性。
<!-- source-family:SF-2025-ARXIV-2512-05542 -->

### Rollout 预算应投向边际信息，而不是均匀扩树

均匀扩展 search tree 容易在相似分支上重复消耗 tool call。预算受限时，可以把候选 rollout 看成覆盖不同 failure/evidence region 的集合，按边际信息增益选择下一分支。它提高有限预算下的多样性，却依赖相似度与价值估计；代理目标失真会系统性漏掉稀有路径。

因此 selector 必须保留随机探索、预算水位和 coverage receipt。任务小、branching factor 低时，简单 breadth/depth search 仍更透明；只有候选高度冗余时，信息分配才值得承担估计与调度成本。

<!-- source-family:SF-MAXIMIZING-ROLLOUT-INFORMATIVENESS-UNDER-A-FIXED-BUDGET-A-SUBMODULAR-VIE -->

### 昂贵真实查询与代理模型的分工

当一次真实查询比候选提议昂贵得多，预算问题会转为“下一点查哪里”。下面的 surrogate、核与 acquisition 分支共享真实评价闭环，但分别改变预测器、候选生产或选择器；它们不是一条逐代替换的统一规划算法。代理只能提出优先级，真实 objective 与独立末验仍决定是否有收益。

昂贵查询也可分成真实观察与模拟训练两条环：用已观测点更新若干surrogate，在各自估计的ROI候选里展开不同acquisition的轨迹，再让序列policy学习这些轨迹的查询选择，最后只把下一个proposal交真实objective。[受限直接regret分支](https://arxiv.org/html/2507.06529v1#S4)将多步模拟当teacher支持，而不让模拟结果占据真实观测；surrogate、ROI、轨迹来源和return定义须随每轮policy一起绑定。模型相信的低EI只拥有停止模拟的提议权，不证明真实全域已无改善，baseacquisition的理论也不自动传给蒸馏后的policy；多个GP若共享错误先验仍可能一起剪掉好区域。真实查询次数减少不免去全部GP拟合、ROI/采样优化、轨迹生成与反复policy训练，必须独立验最终质量和总预算。模拟支持、目标编码或真实回报失配时，扩大候选范围、重新观察并保普通BO、已验acquisition和短horizon查询，不由有限低regret或模拟停止批准全局最优、安全和净加速。

<!-- source-family:SF-2025-ARXIV-2507-06529 -->

当查询动作是连续design、目标是预期信息收益时，也可把估计器制备与选点policy分开，而不为每份policy重新学习同一design下的观测分布。一个受限score-matching分支先从联合模拟样本回归固定design的marginal score，再让多个design-policy复用这份模型计算训练信号；policy改变访问哪些design，不改变给定design下的理论回归目标。[ScoreBED的条件分支](https://arxiv.org/html/2607.08335v1#S3)仍要求相应likelihood、连续可微reparameterization和design支持，有限网络只覆盖其训练过的范围。多采样可以降Monte Carlo波动，却不会消除score近似的偏差底，population目标独立policy也不等新policy已被校准。联合数据/score训练、policy搜索与全部真实查询均付费；支持、bias或实际信息/任务收益失配时，保原已验acquisition、扩大真实取证与独立最终评价，不由可复用score或更小估计方差批准最优设计和免费探索。<!-- source-family:SF-2026-ARXIV-2607-08335 -->

另一个分支把可变对象放在surrogate的核结构，而不是只在固定surrogate上学习选点policy：每得到新真实观察，先把当前数据交给语言模型，在声明的基本核与加法、乘法语法内提出候选，结合种群交叉/变异后分别拟合GP，再用拟合惩罚与acquisition效用给这些模型分配选择权，由被选模型提出下一次真实查询。[受限核演化对照](https://arxiv.org/html/2509.17998v1#S3)只支持给定语法、任务人口和预算下这种结构生产/查询消费接口；BIC或归一EI不是核正确性、校准后验或真实全局最优的证明，不能由语言解释认证函数结构。核候选、拟合数据与超参、acquisition及真实objective应一起版本化；用于反复优化的所谓test分数也不能兼任独立最终验收。候选调用、逐核GP拟合、提示增长/重试、acquisition优化和全部真实查询均付费，单次surrogate耗时不含完整objective，较少查询或较好有限rank不证明净加速。语法支持、独立质量或总预算不合时，保普通GP/已验固定核、固定acquisition与真实反馈，不让自适应核生产取得停止全域搜索或部署安全的权力。

<!-- source-family:SF-2025-ARXIV-2509-17998 -->

即使核保持固定，posterior variance也只反映所选函数类内的未知，不自动包含类外的系统偏差。若真实目标可由该RKHS中范数有界的函数在全搜索域逐点逼近到b，受限GP-TS分析会把近似bias与随机观测噪声分开，并在探索尺度中另付随b√t增长的项；对真实目标的误差界还须再加近似误差。[misspecification分支](https://arxiv.org/html/2510.27643v1)因此不允许用越来越小的sigma自签模型正确，也不让在线改核/拟合超参继承固定核置信。B/b、pointwise支持、噪声、候选网格与acquisition求解资格须共同保存，测度意义的essentialsup不能直接替每个可查询点背书；未闭早期常数或未知bias不在此补成完整调参recipe。固定b时其regret界未必趋零，best-queried真实目标亦不是线上可观察的停止信号；更少query不保证更多信息或更好最终决定。全部objective评价、核/GP拟合、样本路径/候选最大化和独立质量回归都计费，成功人口的迭代数不代全部失败和initial设计。函数类、bias或净收益无法核对时，扩大真实取证支持、保普通已验acquisition/较保守探索与独立最终评价，不由小方差或更好的有限峰值批准全域最优、停止搜索或安全部署。
<!-- source-family:SF-2025-ARXIV-2510-27643 -->

联合动作数呈乘积增长时，搜索器还可把一次joint action编码成各成员动作的拼接指示向量，以低维线性回报代理和不确定性奖励提出树内候选，再交给已学习的动力学与价值模型展开。[一条受限LinUCT分支](https://arxiv.org/html/2511.06142v1#S4)改变的是候选生成消费者，不让加性表示取得完整交互回报权限：两个成员只有同选才获奖时，任意逐成员分数之和都不能精确表达该交互，非对称残差loss也不增加表示能力。随着rollout、bootstrap与模型更新，回报目标和残差权重都可变化，不能直接继承固定线性bandit的噪声与置信假设；原次模桥接和近似比证明亦未闭，不据此授全局最优、regret或1−1/e保证。每个state的特征、参数/矩阵、候选支持、prior与更新时钟须绑定，rank-one逆更新不等所有新候选查询和矩阵驻留均为线性费；训练steps、模拟次数和完整wall time仍是不同预算。学习模型、reanalysis/所有rollout、候选打分/矩阵更新与真实任务回归都付费；交互拟合、候选支持或净收益失配时，保原联合候选、较完整搜索与已验短horizon planner，不由低维拟合、更多孩子或有限胜率批准通用协调、严格近似比与净加速。<!-- source-family:SF-2025-ARXIV-2511-06142 -->

核的坐标也可以来自候选实际做了什么，而不只来自文字或预设参数：先让全部prompt在同一control批上执行，以预测vector的差异定义行为kernel、以该批accuracy作均值，再用posterior/acquisition分配另一批额外评价。[受限prompt搜索](https://arxiv.org/html/2510.04384v1#S3)因而把行为探针与后续验证分开，但两个prompt在有限探针上相同，仍可在新输入上分歧；低方差不认证部署能力。探针本身已对全部候选付费，Expand的修改/去重、控制批、选中重评、GP求解与独立末测须累计，单选调用数不是全预算；模型、采样、批数据/标签与cache身份也应共同冻结。适应搜索中的峰值test不能兼任未参与选择的验收，原噪声/超参和去重口径未齐处不补完整recipe。支持不足、posterior早塌或质量费用不合时，保原多候选小批、独立重评与冻结baseline，不从UCB名称或少数局部峰值批准通用regret、净省费或真实多轮Agent可靠性。<!-- source-family:SF-2025-ARXIV-2510-04384 -->

搜索的信用还可以分给“想做什么”和“具体做出了什么”两层对象：保存高层idea及其派生的多个可执行候选，用真实评价相对当前基线的增量更新该idea的统计，再据此选择继续变体、跨idea组合还是提出新idea。这样可复用一个方向的局部经验，却不让一句看似合理的建议直接拥有收益；每个候选的代码、数据、评价器和归属关系都要可回读，critic认为可运行也不等语义正确。

[FELA的受限实现](https://arxiv.org/html/2510.25223v1#S3)用两层记忆与idea级UCB消费这些反馈，不是已训练的通用RLpolicy；奖励随已选feature和基线变化，零访问/非平稳支持不清时不继承经典bandit保证。反复用于搜索的Xprime/Yprime以及累计最好曲线不能兼任独立最终holdout，全部idea/feature生成、失败代码、critic、模型拟合、记忆与最终独立测量都付费；16小时搜索不与数分钟基线签净加速。反馈泄漏、idea支持或质量预算不合时，保固定特征/有限直接候选、独立末测与真实回执，不由UCB名称、解释热图或局部峰值批准泛化、因果和全局最优。<!-- source-family:SF-2025-ARXIV-2510-25223 -->

Surrogate也可把跨任务拟合费用预付，而不每获得一个真实点就重新训练：先用有声明先验的合成函数和偏好训练条件预测器，部署固定权重，将已评估点集与当前偏好作为context，预测聚合目标分布，再由acquisition提出下一次真实查询。[FoMEMO的受限分支](https://arxiv.org/html/2509.03244v1)把权重更新改为输入集更新，不让后验均值或不确定性取得真实objective的提交权；训练先验、目标单位/归一化、context支持与偏好定义须共同绑定。RBF合成与有限维度之外不保证校准，querytime还排除了模型更新和真实函数评价，不能把无需在线重训说成全流程免费；局部对照有质量反退，重复生成批候选也不保证多样性。本次不采用其未闭合的超体积测度变换或把UCB当概率上界。合成/预训、历史编码、候选优化、全部真实评价及独立校准均付费；支持、质量或净预算失配时，回到普通GP、已验固定acquisition与真实反馈，不从一次前向批准全局最优或部署安全。
<!-- source-family:SF-2025-ARXIV-2509-03244 -->

不直接让head为每点预测效用时，还可先保留真实与代理两份population的不同权限，再选择是否花一次真实查询：分别编码已测(x,y)和候选(x,yhat,sigma)，跨个体、维度与目标聚合后，连同已用FE比例交给元策略。[受限双空间搜索分支](https://arxiv.org/html/2511.15551v1#Sx3)输出的是继续重采样，或选五种infill准则之一、取得一个真实评价再更新surrogate；它不直接配置EA参数，训练与测试的候选生成器也不同。TabPFN离散预测的方差只是代理不确定性；x按search range归一，目标/不确定性按各空间observed extrema归一，不等原尺度一致，更不使pool后的state成为完整Markov统计或真实最优证明。

真实query cap还不等总循环cap：印算法的重采样既不增加FE，也不给非零reward，单由FE耗尽不能保证停止；实际采用需另验重采样限额/时限，而非假称原文已有guard。零分母reward、五准则细则与混合生成完整recipe未齐，不自行补全。有限留一任务/高维测试、局部持平与未配平状态容量，也不授普遍zero-shot或校准。应共同绑定真实人口、各代理及两路归一、候选来源、六动作/准则与预算时钟；初始80加后续40真实评价、预训、全部meta训练/重采样/attention与独立末测均计费。代理、数值或净预算失配时，保已验固定acquisition、较简单候选和有界真实查询，不由少FE批准全流程有限、最优与净加速。

<!-- source-family:SF-2025-ARXIV-2511-15551 -->

已预训的条件预测器还可在解码成预测分布之前，把候选相关 hidden state 交给一个另训的选点 head，而不固定用该分布计算 acquisition。[受限 HPO 分支](https://arxiv.org/html/2606.25197v1#S4)让 policy-gradient 只更新 head，backbone 若需适配则另用预测监督；于是“让表示继续会预测”与“让决策符合这份效用”有不同更新权限。Hidden 不能仅凭可读出某个目标的后验，就认证包含未来取证所需的全部状态；可行候选、观测机制和未被目标包含的上下文仍须保存。局部效用增量的训练也不等无偏的长时域信用，查询数低不自动成为净省时。预训与适配、训练任务/标签、所有候选编码、head 和真实 objective 全部计费；先验、效用、候选池或净质量失配时，保普通 surrogate、固定已验 acquisition 与真实反馈，不由更好的有限池 regret 批准充分统计、全域最优或自动停止。<!-- source-family:SF-2026-ARXIV-2606-25197 -->

有限查询的可变对象也可以是语言proposal分布，而不只是surrogate的核或context：用已观察reward更新固定feature GP，再以其反馈对生成候选的语言模型作小步适配，近似获得偏好更有希望但仍保探索的候选。[ToSFiT的受限分支](https://arxiv.org/html/2510.13328v1)用概率最大化与variational近似连接Thompson-style选择，不等精确posterior Thompson sampling；GP所知的均值/不确定性也不是未查询候选的真实reward。Regret条件保Gaussian reward/noise、特征界与额外Bregman近似误差累计，小learning rate不使该误差自动次线性，对分布的凹性也不传成神经参数凸性。应分别保存GP数据/feature、候选policy与适配版本、真实评价和batch查询预算；best-seen reward测已搜到的峰值，不是平均生成质量，FAQ同embedding造reward/GP更不认证答案事实。Burn-in、全部GP拟合/梯度、语言适配、候选与真实反馈均计费，batch候选多也不是同查询预算。近似、支持或净质量失配时，保原语言候选、普通GP/固定acquisition与独立真实评价，不由少量反馈更新或Thompson名称批准Bayes最优、全局最优和净省费。

<!-- source-family:SF-2025-ARXIV-2510-13328 -->

查询候选也可以直接从以效用加权的生成分布中采样，而不先在每个候选上显式优化一个surrogate acquisition：把非负expectedutility或指数化utility定义为目标密度，以成对偏好或divergence目标训练proposal，再交真实objective评估采样点。生成器因此承担acquisition的候选生产，不获得未查询点的真reward；偏好只保比较方向与使用效用幅值的目标不同，拟合一种密度也不等找到全域最优。

[Generative Bayesian Optimization的受限分析](https://arxiv.org/html/2510.25240v1#S3)需要共同函数空间、正支持、光滑/强凸目标及可控拟合误差，不能把这些条件授给任意神经参数训练或任意偏好噪声；去掉importance权重的实用分支也改变目标。各轮生成器训练、先验/偏好制备、全部候选、真实utility与独立质量核查均计费，有限合成或模拟负载的局部收益不授所有任务统一优势。支持、噪声或总预算不合时，保普通surrogate/固定acquisition、原proposal与真实反馈，不从生成密度或少查询数批准Bayes最优和净加速。<!-- source-family:SF-2025-ARXIV-2510-25240 -->

## 预算是规划状态，不是事后统计

Tool 本身有价格、延迟或有限调用次数时，planning 还要把 information value 与机会成本放在同一个 belief state。
预先固定“最多 N 次调用”容易复算，却会在简单问题上浪费、在关键分叉前耗尽。Budget-aware planner 可在每一步估计：

```text
belief over task state
+ remaining cost / time / call budget
+ tool price, reliability and expected information gain
→ choose act, ask, verify or stop
→ update belief and remaining budget from observation
```

这不是把未知任务压成精确 knapsack。模型估计的成功概率和 information gain 可能失准，tool pricing、latency 与
version 也会变化；平均成本最优还可能牺牲 worst-case safety 或高价值少数请求。静态 budget 在成本稳定、风险高或
calibration 弱时仍更可靠。动态分配必须保留 hard cap、reserve for verification、stop/fallback policy，并按 task slice
校准实际 utility，而不是让 planner 用自己的主观置信度证明自己值得继续花费。

剩余预算不只是外层 hard cap，也可以成为 tree selection state。固定宽度或并行采样在分支便宜、critic 弱或
低 latency 依赖并行时仍合理；当不同路径共享前缀且 tool/output token 都昂贵时，planner 可以在每个 node 保存
累计 value、访问次数、父子关系和剩余资源，再根据资源收紧程度逐步从探索转向利用：

```text
node value + uncertainty + remaining multi-resource budget
-> widen / deepen / answer / stop
-> execute and observe
-> update path statistics and remaining budget
```

Critic call 自身也消耗 token、latency 与 cache，不能被排除在 budget 外；耗尽预算后强制回答只证明 termination，
不证明 correctness。Budget-Aware Value Tree 的作者实验支持这一控制面在其检索问答中改变 quality/cost frontier，
但其 deterministic positive-delta 等理论假设不适用于开放环境。多工具价格、deadline 与不可逆风险不能压成一个
无量纲比率；高风险或 calibration 弱时仍应使用静态上限、保留 verification reserve，并允许 abstain。

### 价值与进度代理决定预算会被投向哪里

value target 也可以从当前树中的成功证据构造，而不把表示距离自动当作真实进度。一条受限分支将 dialogue-prefix hidden state 以 root 为参照归一后映射到 Poincaré ball，按到 root 与最近 verified-success leaf 的距离比例构造 potential，再让 value head 回归该 target、供 MCTS 选择与有限 latent 聚类剪枝。success leaf 是训练/搜索人口的必要输入，真实终局 outcome 仍决定 backup；没有成功证据或 hidden geometry 失准时，这个比例并不是可调用的 goal oracle。 [必要机制与几何对照](https://arxiv.org/html/2602.09375v1)。<!-- source-family:SF-2026-ARXIV-2602-09375 -->

同预算的有限几何对照支持它作为 value/search 替代接口，不认证语义距离、可靠 progress 或普遍长 horizon 优势。若边上定义 potential 差、随后沿路径聚合成单一 rollout reward，该和会望远镜化为端点差，不能从“dense”标签认定逐 step 真实 credit，也不能自动取得 policy-invariance 保证。树过滤人口、额外生成、tool 与 value 训练都要分账，部分任务仍反退；成功 leaf 稀疏、geometry/value 漂移或预算不足时，保留原 critic、可靠 outcome backup、固定搜索与 verification reserve。<!-- source-family:SF-2026-ARXIV-2602-09375 -->

目标已能用语言表达，也不必让同一个 judge 直接给整段 history 打进度分。另一条搜索评分分支把已观察事实与目标要求分别整理成 object、attribute 和 value：状态随真实 observation 更新，目标解释保留任务来源；再为每个目标实体比较候选实体的 identity 与属性值相似，聚合成可供候选排序的连续 proxy。它把信息抽取、实体/属性对齐与最终打分拆成接口，便于检查哪条要求没有匹配，但 LM 抽取和 relevance filter 仍可能漏事实，历史属性也会陈旧；目标与当前状态更像，不表示目标已经实现。

[受限因子化状态对照](https://arxiv.org/html/2603.09400v1)支持这一替代评分接口，不提供完整约束或环境真值证书。各目标独立选最大相似，可能重复占用同一实体或把不同属性错配；均值也不是全部条件同时满足，须另验对象数量、关系、否定、时序和真实 terminal outcome。轨迹相关型评价不认证绝对 reward 校准，部分非科学文本任务的误差仍高于直接 judge，在线增强又增加候选提案与预测/评分调用，不能单独归结构或继承同预算收益。状态/目标抽取、所有 embedding 比较、候选与 world-model forward、真实工具和回归均计费；匹配失准、事实不可核或预算不足时，保留直接 judge、原 critic、可信 symbolic check 与真实 outcome backup，不让语义 proxy 提交环境事实。<!-- source-family:SF-2026-ARXIV-2603-09400 -->

在离线 goal-conditioned value 学习中，几何还可以约束训练目标，而不仅给树构造 potential。一条分支用随机邻域内 target-network value 的 Monte Carlo 均值，对当前 value 超过允许 cost 偏差的部分施加 one-sided penalty，并与原 TD 目标共用；它避免显式求高阶梯度，却把邻域、表示与 cost 假设引入 critic。[Physics Informed Viscous Value Representations 的受限对照](https://arxiv.org/html/2602.23280v1)中原表示平均34→30，VIB35→45、Dual41→48，不能承袭表示无关改善。hierarchy仍决定可达性：point-stitch-large DualFK30低于EIK55，humanoid-giant HIQLFK4低于EikHIQL68，regularizer不是通用 hierarchy 替代。<!-- source-family:SF-2026-ARXIV-2602-23280 -->

训练、随机邻域估计、64-anchor BFS与表示构造增加费用；四seed支持这些任务的有限对照，15/50 episodes评价口径冲突不合并成总体效应，硬件、精度和墙钟未披露。Gaussian扰动没有有界范数，仅缩小系数不保证从未越界；本处不采用“kinematically valid”、完整PDE最优性或真实物理安全保证，也不据公式猜测实现有bug。表示空间失配、长程stitch退步或费用不合算时，应保留原TD、经核的Eikonal/层级策略和真实outcome验收，不把几何prior当环境oracle。

搜索目标还决定 value 应该累加什么。若一次任务只交付搜索中找到的最好程序，累计所有中间 reward 会偏爱多次一般改善，却不一定选出最终最好结果。一个受限代码优化分支冻结 code generator，只训练 value model；它把历史最好折扣 reward $u$ 加入状态，以未来路径上的最大折扣 reward $\hat G$ 构造 $V(s,u)=\mathbb{E}[\max(u,\hat G)]$，而不是累计 reward 的 sum。这个 best-so-far 状态使 critic 的目标与“预算内交付最好候选”相接，generator 本身并没有因此成为已更新的策略。<!-- source-family:SF-2026-ARXIV-2601-05475 -->

为什么还要把历史最好值交给评分器？取不折扣、只剩一次尝试的例子。路径甲稳定得到 7 分，路径乙一半机会得 10 分、一半得 0 分。若手里没有可用程序，甲的期望 7 高于乙的 5；若已有可保留的 8 分程序，走甲最多仍交付 8 分，走乙则能交付 `(10+8)/2=9` 分的期望值。未来候选分布没变，选择却翻转了，因为已有结果替探索兜住了下界。若失败会破坏旧程序且无法恢复，这个取最大值的前提就不成立。

[最大回报 critic 与受限代码评价](https://arxiv.org/html/2601.05475v1#S2)通过单路径采样构造训练目标，再在 beam search 中使用 learned value；搜索分布改变会造成 critic 失配，原对照也包含最大回报目标不如累计目标的配置，不能授通用最优选择。程序 reward 仍依赖真实编译/执行、硬件性能与测试，critic 的自然语言诊断和推断也消耗预算；测试通过不是开放任务的普遍正确性。低预算、critic 校准不足或执行代价吞掉收益时，继续使用直接生成、真实测试与静态搜索上限合理，不能把相同候选数当成相同端到端成本。

### 统计身份变化时，旧价值需要重新校验

跨尝试 replanning 还可以把 planner history 从自然语言反思提升为可审计 path state：operation DAG、结构 prior、
execution count、observed return/error 与 environment revision 分开保存。Macro path 能减少 token-level search，
却会漏掉未建模操作；UCB-like statistics 依赖 reward stationary，derived advice 还可能固化 parser/judge error。
Deep Tabular Research 的受限证据支持 execution feedback 与 path statistics 可以共同驱动 replan，不证明多数投票
消除相关错误。干净 schema/短查询继续适合 direct execution；新颖一次性任务在历史不可靠时应回到 stateless
search，任何跨 query state 都必须防止 tenant 污染和 benchmark-order leakage。

当搜索还会修改策略 prompt、评价 criteria 或全局经验 bank 时，只冻结环境 revision 已不足以维持 path statistics 的同一语义：同一个 action 的 pairwise 胜负、访问次数和累计 value，可能分别来自不同策略与 judge/context 人口。一个受限分支把成对比较转换为相对排序，再让经验反馈参与后续 MCTS 选择；这些胜率不是任务正确概率，prompt 与经验 bank 联合变化的收益也不能归因于 memory 单一机制。[必要方法与反侧](https://arxiv.org/html/2602.04248v1)支持这条经验驱动的搜索分支，而不支持所有指标同时改善。部署时应把策略、judge/criteria、比较样本及 context/bank snapshot 绑定到统计版本，在一段统计积累期间冻结其身份，或对变更前统计失效、重估；这是审计合同的工程推导，不是原实验已验证的通用实现。成对 judging、bank 更新和重新搜索都消耗预算；评价漂移、历史样本不具可比性或剩余预算不足时，回退固定 criteria、独立终局验收与 stateless search，不把旧 UCB value 当作更新后策略的可靠证书。<!-- source-family:SF-2026-ARXIV-2602-04248 -->

经验还可分成探索与利用两条消费路径：保存正负经验，引导不同类型的扩展，再从elite pool选择继续改写的候选。[CogMCTS的受限分支](https://arxiv.org/html/2512.08609v1#S3)让失败记录影响搜索而非仅淘汰节点，但经验归纳与候选评分仍依赖当前任务、模型和solver，不能把两轮best值变化当经验正确或独立因果。策略、候选谱系、正负记录与评估预算须共同保存。

1000次evaluation不是全部LLM/solver调用，小训练人口、TSP20和OR-tools较强的反侧均限制泛化；候选更多样也不保证有更优可行解。所有生成/变异、经验归纳、elite维护、执行与独立最终核验计费。经验陈旧、solver支持或净预算不足时，保固定heuristic、无bank受控搜索与独立终验，不由认知名称或局部best批准全局最优和自主算法发现。<!-- source-family:SF-2025-ARXIV-2512-08609 -->

搜索得到的同前缀候选，还可以同时成为当前实例的参数更新数据，而不只改变树中的选择权重：对每份中间承诺补全可执行程序，用执行、数值共识和有限扰动测试形成相对reward，再更新一份临时adapter，供后续分支生成；下一实例重置这份状态。[受限建模搜索分支](https://arxiv.org/html/2606.15197v1#S3)由此把树扩展与generator适配接在一起，但补全文的分数不能唯一归因于中间节点，同objective或正常执行也不证明约束语义正确。自生prior与测试还可能共同误导搜索和训练，更多反馈未必胜过固定policy；策略更新后的旧统计仍须声明来源，而非自动成为同分布价值。全部补全、solver与测试、adapter梯度/同步、树存储和最终repair/独立核验都付费，单次扩展数不等总候选预算。信号、统计身份或净质量失配时，保固定policy搜索、可信执行测试和无更新的原模型，不由暂时学习或更大树批准真实决策与全局正确。

<!-- source-family:SF-2026-ARXIV-2606-15197 -->

### 总额度、Lookahead 与每步努力是不同控制量

硬截止能阻止继续付费，却不等 policy 学会怎样在多轮里分配预算。另一条训练分支把总额度和每轮实际剩余额度写入 policy 条件，按整 episode 的成本相对额度塑形回报，并在同一 resource 定义下混合多个 budget 训练；它可以保留越界轨迹作为负相对信号，而不是训练时一律 cutoff。成功且未超支、没有外部 cutoff 时的自然合规，以及已经违规时超了多少，是三个不同目标：只给 within-budget success 留奖、对所有违规固定扣分、按每个 budget 学违规频率价格并另罚幅度，会形成不同取舍，不能合成一个“省 token”分数。

[有限 AppWorld/BabyAI 对照](https://arxiv.org/html/2610.28409v1#S4)支持 budget-shaped policy 比只训 task success 更能响应给定额度，但同训练配置不等生成/优化总成本，训练能越界本身也付费；多项排名主要来自单 seed，跨 benchmark 又对齐了 Python action 接口。一个 policy 仍只管一种 resource，额度/成本定义固定，learned price 有上限也不保证目标违规率；自然合规不是硬 budget 证书。严格限制继续由 executor 截止，分配失准、未见成本或预算更改时，保留固定额度、保守逐步执行与外部 controller，不由较低平均违规或观测冠军给 policy 自行放宽约束的权力。<!-- source-family:SF-2026-ARXIV-2610-28409 -->

即使 transition 可用于比较候选，向前想象多少步仍是另一项决策。固定短 horizon 在模型误差大、状态简单或预算紧时是合理基线；若不同状态需要的 lookahead 不同，可以把步数 $K$ 与 action 一起交给 policy。[一项文本环境实验](https://arxiv.org/html/2601.08955v1)先冻结 world model，以 teacher-forced 专家动作生成 imagined states，再按专家动作 likelihood 减去 $K$ 惩罚构造步数伪标签；action 与 $K$ 两个监督目标 warmup 后，用环境回报与步数代价联合更新两项决策。这里的伪标签最优值只是给定专家路径和模型下的 proxy，不是环境中真实最优 horizon；预测状态仍不能替代实际 observation。<!-- source-family:SF-2026-ARXIV-2601-08955 -->

这条分支使 planning compute 成为 state-conditioned 控制量，但增加 world-model 数据、policy 训练与误差耦合：错误 transition 可诱导错误的 $K$，更大的、未经该 transition 训练的模型也未必改善规划。步数惩罚与 episode token 归一化预算不等于 wall-clock latency、费用或完整训练成本，比较质量时应分别核这些账；原有文本模拟结果不授予物理行动或 OOD 安全。模型失准、额外调用不值得或缺少可校准状态时，应保留 reactive action、固定短 horizon，以及回到真实 tool/environment observation 后再规划的退路。

当环境不会等待模型思考时，延长单轮horizon之外还可分开计划的生命周期与当前动作时限：长规划线程跨环境步持续产出partial guidance，短反应线程在本步末读取最新observation和已到达的指导，再提出当前action。[受限双线程分支](https://arxiv.org/html/2511.04898v1#S3)因此不要求每次行动前先完成整个计划，但旧观察上的长推理仍只是假设，partial文字也不拥有动作提交权。给反应留得太少会截断有效action，留得太多又减少规划工作；主实验的独立吞吐与等吞吐交替分支应分开计价，不能把两个模型当一份免费资源。Tokens/step不等真实deadline，六分钟环境步长的API墙钟结果亦不证明低延迟控制。全部双线程调用、观察/协调与真实轨迹回归计费；指导陈旧、时延或净质量不合时，保留短horizon、直接反应与可信controller，未及时输出时的默认动作更不能自行充当安全保证。<!-- source-family:SF-2025-ARXIV-2511-04898 -->

规划预算也可以在同一 actor 的每个决策步选择 reasoning effort，而不改变 lookahead 或另换 workflow。先固定一条成功的高努力轨迹，再在每个既定 history/observation 下试用有限档位，以复现功能等价 action 的最低档位作局部监督；这个标签只度量指定路径、试验次数和等价判定，既不是任务计算下界，也不认证组合这些局部选择后整条任务仍成功。Router 的 teacher rationale 与 SFT 只是选择器训练，真实 rollout 仍须独立验 trajectory outcome、工具合法性和完整费用。[Ares 的有限对照](https://arxiv.org/html/2603.07915v1)再以 outcome 与成功轨迹的平均档位 penalty 调整选择；档位 penalty 不等累计实际 tokens，失败不受该 cost 惩罚也不授全任务最小总费用。有限重试的零成功不证明任务不可解，筛选人口与 rationale 消融不授全分布保持或唯一内部因果；跨模型与检索任务仍有质量退步。路径采样、三档重试、teacher 标注、router/actor全部调用、训练和工具均计费，token缩短不自动改善墙钟或安全；状态、label或outcome失配时，保留固定已验收努力、原actor与可信tool/task gate，而不让路由预测批准真实effect。<!-- source-family:SF-2026-ARXIV-2603-07915 -->

规划控制还可以选择本轮先构造显式首个 subgoal，还是直接延伸下一个隐式 subgoal，而不只改变同一路径的思考档位。一条[有限 web 规划分支](https://arxiv.org/html/2604.17821v1)用当前任务分析的自报标量与阈值切换两种展开方式，再按共同节点预算继续搜索；静态两端在不同负载上的优劣会反转，因此不能把显式计划或隐式推进之一写成统一默认。这个标量不是已校准的知识边界，动作候选自报 confidence 导出的两个 uncertainty 量也不拥有真实错误来源；它们只改变 prior、shaping 或重新生成的提议。阈值、prompt、搜索节点和真实环境状态/动作权限应分别保存，rollback/不可逆操作仍须真实执行契约；每 subgoal 的节点上限不等整 task 的硬预算。分析、重生成、树搜索和工具等待均计费，局部成功率提高也可能比另一基线更慢；代理失准、未验证 live 环境或净收益不足时，保留固定已验模式、短 horizon 与真实 observation 后再规划。<!-- source-family:SF-2026-ARXIV-2604-17821 -->

若选择器在抽象任务上学习“何时多想”，部署时还须重新对齐它付出的成本：一个[受限编排分支](https://arxiv.org/html/2603.16673v1)固定执行器与推理后端，只训练读取当前观察、近期执行结果和剩余资源的调用策略，再用真实后端的经验时延分布重标抽象成本，而不把模拟步数或 token 档位直接当墙钟。一档可以绑定一组角色与输出上限，但上限不是实际消耗，校准均值和方差也不保证尾时延或逐 episode 硬预算；最终预算准入与真实 action commit 仍应由执行层独立控制。抽象环境预设的推理收益不是真实后端已经改善决策的因果证据，有限模拟对照也仍有成功率退步和评价单位未闭合，不能用减少调用签发无损或物理安全。校准采样、策略训练、全部推理与环境等待均计费；后端、任务人口或时延漂移时，应重新测量并独立验完整轨迹，必要时回退固定已验努力、直接行动或可信 controller，而不让成本模型自签部署成功。<!-- source-family:SF-2026-ARXIV-2603-16673 -->

### 内部 State 只能建议 Planning Mode

低维内部 state 可以作为“探索、执行、复核”模式切换的 sensor，帮助 controller 分配预算；它不拥有答案正确性、工具授权或最终 commit。mode detector、模型 revision、trajectory slice 与外部 verifier 必须共同校准。<!-- source-family:SF-2026-ARXIV-2609-16245 -->

冻结模型和有限 research trajectory 只支持受限可读性；模型特化或误判会把合理探索提前终止。信号不稳时回退显式 workflow、固定预算和外部 verifier。

### 先校准不确定性，再决定行动、询问或探索

成本感知 planning 的关键并不是让模型输出一个置信度，而是把 prior、可获得 observation、action cost 与错误后果绑定到同一 decision contract：

```text
calibrated prior over task state
+ expected information gain of ask / explore
+ action, delay and failure cost
→ act / ask / gather evidence / defer
→ update belief from an observed outcome
```

合成环境中拟合的 prior 不能直接当作生产概率；cost 也不只是 token 数，还可能包括用户中断、工具价格、延迟与不可逆副作用。因此 expected utility policy 必须受 hard safety override、预算上限和低置信 fallback 约束，并按 deployment slice 重新校准。固定 rule 在样本少、概率失准或风险极高时继续合理；Calibrate-Then-Act 只为受控低维任务中的 uncertainty/cost-conditioned exploration 提供实验性证据，不证明现实 Agent 已获得全局最优行动策略。

当任务分布相对稳定且有独立 validation 时，可以再把**环境先验估计器与行动策略分开**：先估计未观察属性的分布，或继续检索/测试后的成功概率，再把这些估计与行动成本一起交给 selector，而不是让同一次规划直接把自述 confidence 当事实。先验仍不是 observation；它应绑定 estimator、模型、schema 与适用分布，校准样本和额外标注、训练、调用/context 都要计价。[Calibrate-Then-Act 的有限实验](https://arxiv.org/html/2602.16699v1)将 QA confidence 校准或合成文件属性估计传给 policy，但检索质量是全体验证估计、unit-test 返回合成属性真值，reward 改善也伴随部分准确率下降，不能推广为真实工具最佳停止或无损降费。分布漂移或先验失准时，应回到真实 observation、固定 test-first/检索或人工复核；估计器只提出决策依据，不获得环境事实的提交权。<!-- source-family:SF-2026-ARXIV-2602-16699 -->

信息获取策略还可以由候选问题的实际下游结果训练，而不只提示模型先想缺什么：在同一history下，由guide提出多个问句，每句都先取得teacher回答，再让student采样任务解，以有标签答案或测试结果选择延长历史的问答分支，并把问题偏好用于SFT/DPO。[受限主动提问分支](https://arxiv.org/html/2512.13102v1#S3.SS3)因此学习的是特定teacher应答与student解码条件下的获取策略，不是问句文字的独立质量，也不是无外部监督的自我学习；assessment另把teacher纠错写入history，不能按相同轮数当作同信息预算。应保存原题/gold可见性、全部候选问答、各分叉的采样/判答与选择、训练和最终新题的隔离，禁止将训练后仍在同D交互的印出流程补签held-out泛化。教师提示不泄终答也不构成硬内容隔离，更多对话收益可能来自额外知识而非提问本身。所有筛题、guide/teacher分叉、k次求解、废弃候选、SFT/DPO与完整历史调用及独立新题/旧能力回归均付费，较少问答轮不等总费用更低。标签、teacher支持或净预算不合时，保留固定讲解、原始问题/明确澄清和可信任务检验，不由judge认为进步或更多成功采样认证普遍获取能力。<!-- source-family:SF-2025-ARXIV-2512-13102 -->

停止器还可以独立于信息采集policy训练，而不只给原planner附加一个置信阈值：从同一轨迹的前缀派生信息替换或删除版本，用固定answerer在各前缀上的重复成功率筛出相反停止标签，再以给定标签生成理由作监督。[CaRT的受限分支](https://arxiv.org/html/2510.08517v1#S3)得到的是指定采集policy、answerer和筛选规则下的continue/terminate策略，不是环境信息真正必要/充分的证明。成功率陡升、当前能答对和继续获取信息的净价值须分开，已知label后写出的理由也不自动faithful；替换措辞、删除更多前缀或筛除无突变轨迹都会改变人口。应保存父轨迹、干预范围、重复判答/阈值、分割与采集/停止/最终回答三个checkpoint，另验真实后续收益与平均停止位置以外的全费用。更多理由或RL并非每个消费者更好，有限医疗/数学模拟也不代真实用户和临床安全。全部造对话、逐前缀多次判答、反事实重试/废样、理由/SFT/RL和每次停止调用都计费。标签、效用或分布不合时，保固定stop规则、较窄已验采集与预算/人工接管，不由较平滑停止曲线或相反标签批准最优停止、真实信息因果和净省费。

<!-- source-family:SF-2025-ARXIV-2510-08517 -->

校准了“能否答对”，也还不能直接决定“再搜索是否值得”。同一history下继续思考与继续搜索各有成功概率，控制需要的是两者的增量差，而非共同的题目难度；[受限配对重复执行](https://arxiv.org/html/2610.34714v1)中，历史校准改善主要落在success level，所测估计器却几乎没有解释逐题search gain。这里gain包含整段query规划、取回和回答，不是纯retriever的因果效果；应固定actor、history、backend和预算，另计重复生成噪声、reference判分与来源相关性。用事后label抽样免费选分支，只给机会诊断，线上获得confidence、答案一致或其他信号仍要付费，局部实付probe对照甚至损utility。观测支持或净收益不足时，保留固定search/stop规则与明确预算，不能由更低Brier或更高成功概率自签动态控制更优。<!-- source-family:SF-2026-ARXIV-2610-34714 -->

还有一种不同于“概率尚未校准”的情况：已知的是一组可行环境约束，却没有依据给它们分配精确 prior。此时可以保留不精确的假设集合，先对每个候选 policy 求集合内最坏期望，再选其中较优者；若集合只有一个带权假设，它退回普通 Bayes 期望，而不是废弃概率规划。[有限 infra-Bayesian 实现](https://arxiv.org/html/2605.23146v1#S4)用极小仿射测度的端点表示做这种选择，但只验证小型 stateless 问题，部分例子已知全部奖励/预测器且不发生学习，普通合适 prior 也可给出同一动作。较大假设集合带来表示、逐 policy 搜索及保守性成本，报告的 regret 仍线性；未知集合边界或多步问题不能继承保证，应保留已校准 prior、硬安全约束、短视规则或人工选择，不把 maximin 名称当作开放环境鲁棒证书。<!-- source-family:SF-2026-ARXIV-2605-23146 -->

询问与示教还可按已知后续任务的共同价值比较，而不只解决当前一次不确定性。若任务组成和顺序已知、偏好在声明的离散集合中保持稳定，一次示教可视为打开可复用skill的固定成本，之后相似任务只再支付执行与预期失败代价；请人直接完成则只覆盖当前task。[COIL的受限分支](https://arxiv.org/html/2505.00490v1)先按当前belief分配剩余任务，再逐可能偏好回答重算计划：只有询问费加回答后整份计划的期望成本值得，才优先澄清，每次真实只执行首action再更新。信息熵下降未必改变行动分配，这个value-of-information也不是多轮问答的全局最优；相似性给出的return、偏好belief和示教成功率是不同代理，formal任务都获分配不等物理全成功。任务序列或偏好变化、skill迁移失准会破坏摊销，示教失败应更新后续估计而非重复购买；全部离线expert制备、示教/人中断、belief与success模型校准、候选计划重求和真实执行验收都计费。代理、预算或可行性不足时，保留原固定rule、逐task人工/可信skill与停止接管，不让成本最小或一份计划取得真实安全/执行权。<!-- source-family:SF-2025-ARXIV-2505-00490 -->

若可获取的信息已经列成有限菜单，还可把“模型提供知识”与“模型直接决定要查什么”拆开：先用独立短问题取得base rate和各检查结果的条件似然，再由外部数值模型更新belief、计算检查后最优行动价值的期望增量，扣除获取费用，只有净值为正才继续。事实观察更新后可复用同一模型，不必再让LLM逐一想象posterior。[DIVA的受限分支](https://arxiv.org/html/2610.32181v1#S3)说明，即使信息减少不确定性，若任何结果都不能改变当前行动，它对这一步的决策价值仍可为零；短视停止又可能错过多次检查组合才产生的价值，有限动态规划只在所给模型内补这个缺口。

显式计算保证的是给定模型内的自洽，不保证LLM给出的概率、检查独立性或效用表正确；相关检查若没有相应联合模型，不能直接相乘。当检查可靠性未知时，先对不确定强度分别求信息价值再平均是一条乐观启发式，不等先形成一致预测分布再决策，可能修复首步早停却在后续过度查询。原对照的regret只收费事实检查，不含提取概率的模型调用，部分episode还用reference模型决定最终行动，不能签发整条部署链更优或净省费。全部提取、校准、数值规划与真实工具执行均应计费；菜单、概率或预算失配时保留固定查询规则、可信外部概率和停止接管，不由自洽posterior取得事实或行动授权。
<!-- source-family:SF-2026-ARXIV-2610-32181 -->

未知环境可反复交互时，还可以把不确定状态显式保存在规划器之外，再按episode采一个环境假设。[一条受限探索分支](https://arxiv.org/html/2504.20997v1)以文本摘要保留已经观察的统计与仍未知的转移，从该状态提出假设、按假设选择动作，真实episode轨迹再用于下一次摘要更新；假设在本轮保持一致，不代表它是真实环境或已校准Bayesian posterior。计数记住了也可能没有正确集中概率，长horizon和随机转移还会使planner失败；按假设较优的动作也不一定最有信息。摘要、假设、policy/cache与真实observation须分开回指，不能让模型补出的状态覆盖实际记录或获得行动授权。轨迹更新、假设采样、每步规划、缓存及交互验证全部计费，整体轨迹与逐tuple更新又有遗忘/调用取舍；统计不可复查、假设失准或随机长程不稳定时，保留可靠统计更新、固定探测/短horizon与独立执行检查，不由近似posterior或有限胜率签发通用探索、安全或regret保证。
<!-- source-family:SF-2025-ARXIV-2504-20997 -->

求助信号也可以来自原控制 policy，而不是语言模型自报：对冻结 policy 多次 MC Dropout，按 action 分布的聚合 entropy 触发外部语言建议，把原 policy 动作一并给建议者，无法解析时回退原动作。这是一条不重新训练 policy 的条件化介入分支；这个聚合 entropy 信号不是已认证的 OOD 或安全概率，高 uncertainty 也不证明建议者更可靠。调用率、实际改写动作的比例、改写后收益应分别验收，并另保目标、合法动作与可信执行 gate。<!-- source-family:SF-2026-ARXIV-2604-02226 -->

[ASK 的受限导航对照](https://arxiv.org/html/2604.02226v1)只在 deterministic FrozenLake、Qwen2.5 与按 evaluation set 调参的阈值下给出局部证据：同尺寸多数持平且可退步，缩小地图时大模型组合能恢复部分结果，却在该 shift 上全部调用语言模型，不能再以“选择性”宣称省费。百次 policy 前向、建议 prompt/回答及阈值搜索都付费；咨询次数不等有益覆盖，也不由 token 或 episode steps 签发 wall-time、安全或一般规模定律。原 policy 足够、建议弱或预算不可验时，保留原动作、固定咨询规则或明确停止，不让 uncertainty 自己授予动作正确性。

有限任务中校准过的 prior 仍可能完全漏掉某种灾难，因此“估计风险低”与“排除了首次危险事件”是不同命题。一条理想 Bayesian 探索分支保留所有下半可计算环境的可能性：真实环境必须在 prior 中有正权重，真实 reward 沿运行始终非负，而主观模型允许低至 −L 的持续 reward。未见事件若仍可能开启这种长期低值尾部，就会压低最优主观 discounted value；该值不超过 −1 时交由 trusted mentor，同时用逐渐稀疏、长度增长的 mentor rollout 继续探索。在 universal-prior 的严格设定中，对复杂度为 K(E) 的可判定事件，L 足够大到覆盖相应指数界时，optimizer 不会先于 mentor 触发它；这不同于把某个已知场景的 entropy 阈值当安全概率。<!-- source-family:SF-2026-ARXIV-2604-13609 -->

这个边界由 prior、reward 范围、事件复杂度与 mentor 的安全假设共同拥有，不保证固定 L 同时阻止所有未知事件。相对非忽略权重 mentor，理论给出累计平方 value 缺口和表现较差时刻数的受限界，不是普通有限任务的 regret、胜率或全环境最优；更保守还会禁止有益的新事件和超越导师的表现。导师继承其他策略产生的历史后仍安全也是前提，创建无约束 successor 又可能逃出原接管边界。Universal prior、最优 value 与 stopping probability 不可计算，不能直接把有限神经近似或真实 LLM 部署认证为该定理的实例；模型遗漏、reward 失配或导师资格不足时，仍保留显式动作限制、独立 effect gate 与停止/人工接管，不以主观价值或 reward 饱和自行签发安全授权。

多个任务共享稀缺的人类澄清机会时，提问时机还会受其他任务的待答状态与可独立工作量影响，而不是每个 Agent 独立按 uncertainty 排序。一条[受限组合调度分支](https://arxiv.org/html/2610.41129v1)联合选择 search、ask 与 continue：在人尚未回答时继续独立工作或搜索，必要时撤回问题；因此某任务局部最优的提问顺序可以被全局组合反转。该模型预设已知 search 成功率/成本、人和搜索答案正确、成功可观察及明确的周期可用性时序，不把现实搜索或人工可靠性作为已证事实。<!-- source-family:SF-2026-ARXIV-2610-41129 -->

单任务与双任务价值的 pairwise correction 提供可计算近似，但 pair-resolution≤2 的结果不自动授予实际 coordinate-search 全模型保证；后者另需全状态 forward-closed Bellman-defect 条件与相应认证成本。有限反转实例、脚本化正确人类和合成费用只支持这份条件接口，错估 availability 时简单独立策略也可更好。完整 DP/预计算、搜索调用、问题准备、人类延迟与回答都应计费；概率、正确性或时序条件不合时，保留简单排队、明确澄清与实际服务反馈，不由近似价值批准生产最优调度。

## 训练计划生产者，也要训练并验证消费者

运行期搜索与重规划是一份开销，离线数据、teacher 和训练则是另一份。把搜索结果蒸馏成直接 proposal 可以减少线上展开，但前提是执行器确实能消费计划，且生成器所见状态与部署一致。下面按能力获取、反馈塑形和接口整合区分这些责任，不以较少线上步骤抹去离线费用。

若形式规则可以生成推导闭包，离线搜索还可以回答「哪些步骤值得教给提议者」。[AlphaGeometry 的合成监督](https://pmc.ncbi.nlm.nih.gov/articles/PMC10794143/)从采样前提出发生成闭包，再从结论沿证明依赖回溯：保留定义问题所需的前提，把只在证明中用到的辅助构造移到证明序列中，作为模型提出新构造的监督。线上模型只提议构造，仍用同一套符号规则重新推演并核验终局，沿用[局部验收条件](#局部验收条件与解释接口)的职责边界。候选验不过就退回显式符号搜索；题意不能忠实形式化或预算内仍无可验证结论时，回到人工定式或保留未证，不让模型自行宣布成功。<!-- source-family:SF-2024-DOI-10.1038-S41586-023-06747-5 -->

桌面操作没有现成的推导闭包，可以让环境核验终态。[ENVS](https://arxiv.org/html/2606.22948v1#S3)在训练时从真实虚拟机状态分支，筛出通过终态检查的轨迹，再拆为逐步监督。若一题搜出十条成功路径、另一题只有一条，按步均匀抽样就会偏向容易且路径长的题。按任务成功率与贡献步数调整权重能改变已有样本的份额，却变不出从未成功的示范。

作者用 UI-TARS-1.5-7B，在 300 题中分开 86 道训练池题和 214 道留出题，并另加可恢复的桌面干扰。原任务与受扰任务上都要区分八次内成功与一次成功；终态通过也不能逐步证明过程最优。搜索成本移到了虚拟机运行和状态复原，不能把训练时的重试自由搬到已会产生真实效果的操作。<!-- body-source:SF-2026-ARXIV-2606-22948 -->

### Planning 能力要区分 Acquisition、Shaping 与 Integration

长程 planning 失败可能是模型从未获得基本 transition 能力，也可能已有能力但搜索/反馈没有塑形，或多个教师/阶段产生不兼容策略。受控环境应分别测：能否学习局部状态转移，额外 feedback 是否改变规划路径，以及不同来源能力合并后是否保持可执行的一致 plan。

这种分解提高诊断力，却依赖环境“物理规律”和任务设计，有限实验不能给出开放世界能力结论。若基础 acquisition 未通过，不应靠更长 search 掩盖；若 integration 冲突，则回退单一已验证 planner/teacher，并在 state-transition 与 outcome 层分别验收。

<!-- source-family:SF-2026-ARXIV-2607-24720 -->

学会局部转移以后，还须判断路径生产者是否会把已有片段组合成未见路径。[ALPINE 的定图分析](https://arxiv.org/html/2405.09220v1#S4)先给出单层单头在具备邻接与可达关系时能逐步选邻居的构造，再分析有限训练路径为何只能为部分关系提供直接学习信号。在理论构造和所测单层中，前馈分支相关项对应邻接，Attention 的 value 相关项反映训练路径已显示的可达对。原对照按源点和目标间的片段拼接难度分组，需要较高阶组合的点对往往退化；其 BlocksWorld 切片没有这组高阶点对。应在验收里单列未见路径组合。需要确定可行路径且已知图可用时，可回到独立图搜索，并计建图、搜索和可见状态核验的开销。<!-- source-family:SF-2024-ARXIV-2405-09220 -->

规划策略的训练目标也可以在只预测下一动作之外，加入对已观察转移的历史动作解释；原forward-only监督最直接，保有目标与可信轨迹时，另一受限分支让同一GUI策略同时输出下一action与导致当前画面的上一action，检验历史表达是否与当前观察相容。这里的“回溯”是辅助监督，不是实际undo或已验证的环境动态；训练输入保留哪些history、目标action是否仍可见、自然语言指令与原始action格式怎样转换，都必须独立声明。[ScaleTrack的有限对照](https://arxiv.org/html/2505.00416v1)中train/test历史表达匹配较失配好，但公式输入仍含被回溯target、图示文字又不同，不能据此发布无泄漏recipe或从截图唯一识别历史原因。辅助目标后部分grounding退步、一个离线step成功率不变；在线结果另用GPT4o规划、该模型定位，不归辅助目标独立因果。轨迹与截图制备、两阶段训练、历史/输出tokens及外部planner评价均付费，step预测与完整任务成功分别验；输入支持、历史格式或净收益不合格时保留原forward-only策略、已验历史编码与真实observation后再规划，不让自述历史取得执行或环境事实权。<!-- source-family:SF-2025-ARXIV-2505-00416 -->

Planner 与 executor 还可以在训练中交替适应，而不只在部署时互相重试：先生成一份候选 plan pool，按当前 executor 的实际成功反馈筛选或重排，再让 executor 练习已掌握技能与至多一个新增技能的组合，随后更新 plan 偏好。这里改变的是供给给 executor 的训练计划分布；后续 DPO 不等于每轮都自由生成新计划，LLM 给出的 prerequisite 也不是真实依赖 oracle。[有限共适应对照](https://arxiv.org/html/2604.20601v1)支持计划选择相对固定供给的局部作用，却仍有新对象反退；同环境步数不包含 ontology、初始 plan、筛选、planner DPO 和全部 executor 训练费用。应共同绑定技能定义、掌握阈值、pool 与两端 checkpoint；依赖图有环、技能误判或迁移回归时，保留固定可信计划、简单 curriculum 与独立执行验收，不让计划偏好批准环境完成。<!-- source-family:SF-2026-ARXIV-2604-20601 -->

共享同一模型参数时，planner 与 executor 还可以先后学会配合，而不立即混合所有奖励：先用较强教师提出的计划训练执行器遵从，再训练计划生成，最后以端到端任务反馈联合适应；已执行前缀保留，新的 observation 只触发未执行计划的修订。[一项三阶段对照](https://arxiv.org/html/2508.00344v1)在相同总 epoch 下发现，直接混合奖励或交换前两阶段会损失部分平均收益，提示计划消费者的能力可能先于计划质量优化构成约束，而非证明这一次序普适最优。教师在该实验中同时提供计划、模拟环境和终局评分，遵从教师不等于真实任务完成，计划文本也不获得工具授权。教师调用、全部 rollout、训练与运行期重规划均有成本；固定 epoch 不是完整预算配平。应分别检查执行遵从、计划质量与独立环境 outcome；教师或环境支持不稳时，保留可信固定计划、原执行策略及真实结果核验，不靠更高同源评分批准开放任务泛化。

提示策略的效用也要绑定**目标 policy 的实际执行**：源解法常用某条规则，不表示另一个模型读到该提示后就能完成任务。[受限 strategy-selection 对照](https://arxiv.org/html/2602.22583v1#S3)把问题–策略在固定模型、prompt 和 decoding 下的试用结果作为 utility 监督，再用检索/图特征排序指导；human 与 model source 的优势会随策略/目标模型反转，不能把源频率或“人类方法”直接当可执行性。Beta–Binomial 平滑与后续校准只属于训练/验证人口，adherence judge 的相关性不证明提示因果，correctness judge 也可能共享盲点。源抽取、试用 rollout、图/估计器训练与判分都计费，较短线上输出不等总成本下降；有限模型和任务之外、数据泄漏或校准漂移时保留固定提示、无 guidance 与可验证过程，不让估计器获得最终答案真值权。<!-- source-family:SF-2026-ARXIV-2602-22583 -->

策略提示也可在每一步由小planner从有限九类策略中选择，再交reasoner生成下一步，并用trace反馈联合训练。[rSIM的受限分支](https://arxiv.org/html/2512.08300v1#S3)将策略选择与具体推理分开，不是小模型直接替代全部reasoner；0.7/0.3更新权重也不等冻结其中一方。应绑定策略词表、两checkpoint、提示/遵循检测、reward及trace，分别验选择、遵循和最终正确。

遵循detector及step credit不提供无偏因果证明，780对222 tokens还提示额外策略链费用；main与appendix的prompt/temperature冲突保留。全部planner/reasoner训练、每步提示、生成与独立答案核验计费。策略、迁移或净预算失配时，保固定提示、无guidance大模型与可信终验，不由少参数planner批准任何小模型可替代70B或普遍更快。<!-- source-family:SF-2025-ARXIV-2512-08300 -->

计划训练的评分还可比较同一executor有计划与无计划的相对收益，而不奖励它本来就能完成的任务；再固定两个不同后训练能力的consumer，分别保存其基线和计划后结果。[EAGLET的受限分支](https://arxiv.org/html/2510.05608v1#S3)将plan生产与执行收益分责，却不由同架构或两模型同意识别计划因果：两侧都失败也可能通过不下降过滤，收益求和还可掩盖其中一侧退步。严格完成率提高才给任务reward，与单独format奖励及步数乘子不是同一资格，不能把短、tag完整或相对分高当可执行计划。教师见gold完整轨迹的监督与部署只见task的信息权限也须分开。教师/筛选、每plan两consumer有无计划的全部执行、planner训练和独立环境验收均付费，少迭代/少executor步不等全链便宜。基线、随机执行或净质量失配时，保固定简单计划、直接行动与真实observation闭环，不由相对reward批准全局最优、安全或免人工控制。

<!-- source-family:SF-2025-ARXIV-2510-05608 -->

教师轨迹还可由检索树搜索提出，再按答案支持与冗余筛成训练序列，而不把完整搜索树原样蒸馏。[PathFinder](https://arxiv.org/html/2512.05336v1#S3)用gold answer命中及subanswer recall辅助选择，再让同一较大模型过滤错误/不忠实节点、择加权短路径；gold recall1不证明逐步真实或独立验证。训练mask检索文本的loss仍让模型读取这些文本，不能叫没有外证或部署gold已可用。八千起始到6852筛后轨迹、wiki快照/ColBERT top3和小模型的有限对照保留，五与两epoch不配平总费，OOD及Hotpot消融仍有反退。应保query/检索/节点、gold可见性、filter/路径代价和loss mask，计所有搜索分支、检索、teacher过滤与训练/独立回答回归；支持、路径或净收益不合时保原完整轨迹、普通检索推理与独立答案核验，不由最短、少loss token或命中gold批准真实因果链和普遍高效。
<!-- source-family:SF-2025-ARXIV-2512-05336 -->

Search 还要区分训练期 teacher 与运行期 controller。符号 graph search 可以离线为一批问题生成较优 plan，模型再从
这些监督中学习直接提出计划；迭代时只在未覆盖或失败样本上继续搜索并更新训练集。部署是否保留 search，则由
latency、optimality 与 verifier budget 决定，不能因为训练用过 search 就默认线上也支付同样的分支成本。

训练期搜索还可以不只输出一条文本计划，而把树上的局部进展变成运行时连续条件：先让小head把当前hidden映射到几何空间，以到解的距离和状态间树距监督；再把该向量投影为每步的额外输入位置，让策略学习怎样消费它。消费者必须覆盖自己实际会访问的状态：只在gold路径上训练，部署走错后便可能遇到从未学过的引导条件；可用自身rollout加可靠oracle标注迭代适配，而不是把一个较好的value表示当作行动能力。[受限树推理对照](https://arxiv.org/html/2605.24140v1)支持这条表示—消费者分工，不证明双曲距离是真实因果进展；不可枚举任务只用采样近似，跨任务仍需新head，局部结果也有反退。它以离线搜索、标注、适配及每步条件位置换少分支，短输出不等完整费用更低；树结构、oracle或净收益不可靠时，保留普通直接计划、显式搜索和独立终局验证。<!-- source-family:SF-2026-ARXIV-2605-24140 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22221:start -->
Backtracking policy 还必须区分“当前 search state”与“到达该 state 的完整历史”。把整段 trajectory 交给模型保留了 provenance，却可能使两个相同当前状态因为不同历史顺序得到不同回退判断。更稳健的分层是：durable full trace 留给审计和 diagnosis，reactive policy 只消费 canonical current-state block，并用 same-state/different-history transplant 检查不变性。Selective State Attention 或 block-relative position 只改变 action proposal 的输入；search runtime 与 verifier 仍拥有 state transition 和 commit。

隔离历史可以减少伪相关，却增加 state localization、位置处理和训练复杂度，也不解决 state aliasing、隐藏前提或 proactive verification。现有实验只支持其披露的反应式搜索设置，没有证明 current-state text 完备，亦未证明预训练 LLM 能在生产中安全清空上下文。若 state reconstruction 或 aliasing 尚未闭合，应在策略输入之外保留完整轨迹，回退确定性 search checkpoint、显式 backtracking 或外部 verifier，而不是删除唯一的审计依据。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22221:end -->

上述训练期 teacher / 运行期 controller 分层用离线搜索和数据迭代换取更快的 runtime proposal，但会继承 planner domain、搜索启发式与生成计划的偏差。
训练计划通过也不证明开放环境中的 tool effect 正确；运行时 verifier 弱、环境部分可观测或代价可接受时，保留搜索
仍更稳健。现有证据限于 PDDL/Blocksworld/Logistics/Labyrinth/Sokoban 等可判定环境，不覆盖开放世界和不可逆副作用。

<!-- source-family:SF-2026-ARXIV-2605-03625 -->

## Replanning 的触发条件

如果工具调用及依赖可以事先确定，而运行结果只需填充参数，就可以提前写出调用关系。例如先查出工单号，用结果槽 `#E1` 构造第二次查询，最后把两次回执交给答案生成器。[ReWOO 的历史对照](https://arxiv.org/html/2305.18323v1#S2)让 Planner 提前写出结果引用，Worker 在依赖结果到达后解析参数，Solver 再读证据。较长的观测可以集中交给 Solver，节省每次规划都回放历史的 token。端到端耗时还取决于工具等待和模型调用，需要单独测量。

当观察内容决定**下一步要查什么**，预先列完路径就会扩大搜索空间。在原文 gpt-3.5-turbo 的 HotpotQA 两工具对照中，预先规划大幅减少了 token，Accuracy 上升而 Exact Match 下降。作者用 ALFWorld 的未知物体位置说明，环境和候选动作随观察变化时，交错推理有明确用途。实际系统可以沿用依赖明确的步骤，在运行结果暴露新前提时再重规划受影响的后续部分。[任务对照](https://arxiv.org/html/2305.18323v1#S3.SS2)，[局限](https://arxiv.org/html/2305.18323v1#S4)。

执行 observation 可能显示：

- precondition 不成立；
- tool/API 变化；
- data 缺失或冲突；
- budget 即将耗尽；
- user goal 改变；
- step 失败但存在替代路径。

Runtime 应在这些事件触发 replanning，而不是每一步都从零规划，也不是无条件坚持原计划。Plan version 与 superseded steps 要保留，便于审计。

如果 T-42 的条件更新明确因工单版本冲突而未执行，应回读工单，重核哪些后继依赖旧快照；已查到的资料只有在来源版本、适用条件和读取资格仍成立时才可继续用。若只是提交超时、结果未知，就不是同一个分支：先核对操作结果，不生成第二份写入计划。计划修订只能改变未来步骤，不能靠自己判定已经发生了什么。

回到草稿任务，新资料只影响未批准的内容时，可以重新生成受影响后缀；用户改了收件人，则相关身份、批准和发送前提都要重验。若发送 timeout，首先处理的是 effect 的 unknown 状态，应查询回执、对账或升级，而不是把原步骤标失败后另开一条发送计划。Plan revision 修改未来控制状态，不回滚已经出界的副作用。

因此一次局部修订至少要回读依赖的输入版本、仍有效约束和已完成证据，再决定哪些后继失效。只修报错处可能漏掉更早的建模错误；全部推倒重来也可能重复已发生动作。后面的 commitment ledger、active-constraint ledger 与 goal stack 分别追踪行动承诺、义务和当前子目标，不是三种可以互相替代的历史摘要。

预算还可以持续作为规划输入，而不等快耗尽才触发停止：把已用与剩余tool余量交给planner，结合当前证据选择继续深挖、换分支或先验证，并保留分支计划与触发依据。[BATS的有限搜索Agent对照](https://arxiv.org/html/2511.17006v1#S2)用显式tracker和SUCCESS/CONTINUE/PIVOT反馈实现这条分支，但prompt中的余量不是执行器hard cap，self-verification也不是答案真值。Tool次数上限、token费用和事后统一价格口径须分账；压缩历史或只保最近结果会改变后续可见证据，摘要应能回到原结果。全部搜索/浏览、规划、selector、摘要与独立终验都付费，首次自验成功的早停亦不能与单次生成混为相同评价。余量估计失准、证据被摘要丢失或净预算不合时，保留硬执行上限、较短直接路径和真实证据核验，不由更多calls或tracker批准成功与净省费。

<!-- source-family:SF-2025-ARXIV-2511-17006 -->

重规划也可能只调整任务条件由哪一步消费，而不放宽条件本身：Web流程先把结果筛选等目标条件留给执行子任务，只有实际页面出现可用widget时，才把对应条件前移到navigation并更新后续goal/plan。这是任务约束的放置，不是允许planner修改用户授权或executor硬门。[WebDART的受限对照](https://arxiv.org/html/2510.06587v1)中某些环境步骤反增，漏检widget、过期selector或不完整页面历史也可能错移条件；未见控件不证明功能不存在。页面/控件证据、条件身份、旧新计划和真实执行结果应共同保存，所有页面选择、重规划/抽取、judge与失败执行均付费，少steps不等更低全延迟。控件资格、状态或净收益不合时，保原执行阶段条件检查、固定分解/真实observation与人工澄清，不由更短计划批准完整coverage、可执行性或安全。<!-- source-family:SF-2025-ARXIV-2510-06587 -->

重规划的触发也可以先来自局部输出与全局目标的语义差额，而不把每次低分都扩大成重建全图：为子任务生成若干domain规则，融合结果后用另一个global规则给离散匹配标签；低于阈值先带差额重做，反复未过再提议删除无关节点，或把过于复杂的节点拆成更小子图。[一条受限图重构分支](https://arxiv.org/html/2509.10054v1)给出了这类接口，但标签、投票和较高membership仍由模型产生，不是可执行谓词、校准概率或真实完成证据。Plan revision应保存触发证据、旧节点与新依赖，另以工具/环境结果检查可行性；生成更多规则、重试、重新分解、全部调用与终验都计费，少tokens不代表相同预算下的普遍降本。语义judge共错、循环重构或预算耗尽时，保留已验计划、确定性约束/真实观测与有界重试或人工裁决，不让“目标更一致”自行批准副作用提交。

<!-- source-family:SF-2025-ARXIV-2509-10054 -->

是否更新计划也可以成为与动作共同学习的选择，而不只由固定频率或外部触发器决定：同一个actor在本步输出可选plan块及action，解析器只在新块出现时替换保存的计划，否则沿用旧plan；监督阶段先让相同动作轨迹分别带或不带teacher计划，再用真实环境回报调整这种输出选择。[一项有限文本环境对照](https://arxiv.org/html/2509.03581v1)支持这条训练到状态消费者的接口，不证明模型显式求出了规划收益或最优频率。概念目标虽含token代价，主训练后来去掉显式reward shaping，另加代价的消融减少计划长度/频率却未明显改变最终分数，不能把少说计划解释成已识别的内部推理或净降费；动态组额外监督tokens、不同prompt和后期相近平台也限制因果归属。Teacher轨迹、SFT/RL、采样、完整context与行动都计费，暂停等待的游戏环境不测真实deadline。新计划与真实观察不符、额外费用不值或分布改变时，保留固定已验频率、直接行动与observation-triggered重规划；选择生成计划并不获得行动合法性或安全的批准权。
<!-- source-family:SF-2025-ARXIV-2509-03581 -->

计划版本也可由受控编辑产生，而不每次追加或替换整个plan：action侧先发更新或重规划请求，editor再读当前完整plan与已返回证据，只重写controller选定的answer槽或question片段/后缀，并同步未解引用；tool日志和真实observation不随plan改写。[DiffuPlan的有限分支](https://arxiv.org/html/2610.24717v1#S3)用可扩张mask和allocation边缘化训练支持增长编辑，却不支持任意收缩，也不保证引用语义或计划可行。局部匹配对照支持可编辑性与扩散实现的interaction，非双向attention单因果或普遍Agent能力。Editor全canvas求值、KV重建、检索与全部训练计费，少plan tokens不是净降费；协议失效、证据冲突或编辑费用不值时保版本化wholeplan、固定canvas或observation-triggered重规划，再单独验执行与事实。
<!-- source-family:SF-2026-ARXIV-2610-24717 -->

“计划过”也不等于“执行过”。对近期可检验承诺，runtime 应把 target、expected action、deadline/window 与完成证据
写入 typed commitment ledger，再与后续真实 action 和 observation 对齐；窗口内 partial、未执行和被新证据
supersede 必须分开。该 ledger 为 replanning 提供 mismatch evidence，却会增加抽取误差、陈旧承诺与检查开销，
也不能把固定窗口命中率当作完整 planning quality。[长时程 tool-mediated pilot](https://arxiv.org/html/2609.02459v1)
只说明 PMR 与 RAG@10 能暴露“可查询状态未进入 Context”和“自述承诺未落实”两类接口失配；23 次受 playbook
约束的游戏运行、缺少 random/scripted baseline，不能支持模型排名或通用阈值。

对主动行动，承诺中的window还不同于评价标注的opportunity interval：同一个动作可能在一段上下文内都合适，单一参考turn会把有效的提前或延后误计为错误。可以先声明reference action的候选机会窗，分别测动作对齐、命中时机、过早/无机会行动，再用这些指标构造训练反馈；不能把‘做对动作’与‘何时该做’压成同一个成功率。[ProActor v1 §3–4/§6](https://arxiv.org/html/2605.24900v1)的窗口由可见后续对话的oracle annotator生成，不是在线已观察到的最早可执行真值，比较组内归一PRI也不是跨组绝对分数。标注/验证、rollout与时机reward训练均计费，较高综合分仍可能增加false-trigger，三个基线运行与最后四checkpoint也非同种独立重复；固定英语任务、4bit LoRA与未完成的人类协议不授真实用户最优时机或通用训练加速。机会窗、用户偏好或分布不可信时，保留显式deadline/真实反馈与保守触发，runtime的授权、行动回执和重新规划不由标签window替代。<!-- source-family:SF-2026-ARXIV-2605-24900 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11225:start -->
Observation-triggered replan 还可以从“重新生成计划”演进为带接受准则的 trajectory refinement：当前已接受轨迹是 versioned incumbent，executor 提供观测，inspector 从 trace 生成 backward discrepancy，evolver 只替换受影响 suffix，verifier 比较新旧轨迹并独占 commit。这样可保留已验证 prefix，并阻止一次看似合理的局部修改静默降低整体计划。

它用额外执行、inspection、版本比较和 verifier 成本换更精确的失败定位；错误 textual gradient 也可能让系统稳定地优化错误方向。工具能力不足、验证不可靠或迭代预算耗尽时，应回退从 checkpoint 全局 replan、保守 retry 或人工接管。exact-v1 只支持 DeepPlanning、GAIA 与作者披露的 token proxy/有限任务；未直接测 latency，也不证明 human-in-the-loop 上界等于 autonomous result。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-11225:end -->

### 局部 Replan 后必须回归全部已接受约束

Feedback-conditioned planning 若只修复本轮新暴露的问题，容易破坏先前已满足的 world、user 或 policy constraint。
Planner 因而需要一份带 authority、valid-time 和 provenance 的 cumulative ledger，并在每次 plan revision 后重新
验证全部仍有效 invariants：

```text
new observation / user clarification / policy feedback
→ append or supersede typed constraint
→ produce a new plan revision
→ regression-check every active constraint
→ execute only after global evidence passes
```

Ledger 减少重复违反，却增加 conflict、staleness、token/selection cost 与 oracle dependence；world fact、user
preference 与 immutable policy 也不能由同一 judge 随意改写。一次性 planning 在约束完整稳定、交互预算低时仍
合理。AdaPlanBench 的 text-only household simulator 只支持“terminal constraint-valid 不等于 plan effective”以及
局部 repair 会回归的受限证据，不证明 text plan 已在真实环境成功执行。

重新规划不必只由失败触发：完成一个subgoal后，资源、内在需求或目标间的边际价值也可能已经改变。可以在保留已完成证据与有效约束的前提下，重新评价尚未完成目标，合并、重排或删除冗余项，再把新目标交给符号planner；persona/value权重只提出偏好，不拥有世界事实、用户授权或安全优先级。[ValuePlanner的受限模拟对照](https://arxiv.org/html/2604.27699v1#S5)支持比较成功后重估与固定序列，却没有在价值、偏好对齐和执行失败上全面占优；模型打出的value分数也不能独自认证长程coherence。状态估计、目标/critic调用、形式建模、全部搜索与重新验证均付费，solver未找到计划不自动证明真实目标不可达。偏好不稳、形式域遗漏或收益不足时，保留固定已授权目标、原milestone与显式澄清，不以一次成功为由悄悄改写剩余承诺。<!-- source-family:SF-2026-ARXIV-2604-27699 -->

重新规划也可以由新出现的机会触发，而不必等当前 subgoal 完成：把当前观察、尚未完成的目标和带来源的语义 memory 一起交给调度器，沿“某对象可能提供某结果”的关系提出较近的可选目标，再比较时效、预期收益与移动代价。[受限机会式分支](https://arxiv.org/html/2606.12852v1#S3.SS2)可因此把后来才计划做的事提前；图中的关系部分来自外部知识与模型解释，不是现场已验证的因果或动作前置条件，优先级提高也不改变目标授权和不可交换的依赖。

图构建在后台运行，只把它移出当前控制调用，不保证内容已及时完成、位置仍有效或抢占没有副作用。应分别保存观察/坐标、derived 关系及其来源、pending 目标与本次换序依据，再验完整任务成功与中断后的恢复，而不只比较成功 episode 的平均步数。定位、知识制备、VLM/图更新、检索、重新规划和真实控制回归都付费；信息陈旧、依赖不清或换序净收益不足时，保留原固定顺序、明确 milestone 与短时重新观察，由 executor 继续校验动作，不因一个被命名为 causal 的图或异步调用批准行动安全和零延时。
<!-- source-family:SF-2026-ARXIV-2606-12852 -->

对只在决策点取得街景的策略，也可把位置估计的刷新时钟与当前动作的决策时钟分开。一次视觉推理输出目标、当前估计位置和行走方向，另外每隔若干决策用同一可用街景另作一次定位调用；决策保摘要以读进度，同时保紧凑动作序列和访问次数用于识别局部重访。[CityNav 的受限分支](https://arxiv.org/html/2512.15933v1#S4)没有让摘要代替该动作序列或额外街道测量，位置推断与实际节点身份仍分开，本段道路无新观察时不能声称持续闭环。应绑定地图节点/方向、观测时点、定位频率、动作历史与摘要 producer，并检验错误定位、重复及错图造成的停滞。原实验逐项累加组件，不能将总分差唯一归定位、摘要或更强模型；合成反边与目标区域也限制现实推断。图制备、额外定位、长历史、重复路径和实际任务回归都计费。位置、地图或预算失配时，保显式历史、请求真实新观察/可信定位及保守导航，不因局部成功和较短摘要批准无损状态压缩、真实可达或安全。<!-- source-family:SF-2025-ARXIV-2512-15933 -->

Active-constraint ledger 保存已接受的约束，却不能替代尚未解决的澄清承诺。Planner 若已识别缺信息，可以维护带 item ID 的可变 question pool，让每项在提交前获得 asked 或显式 drop disposition；pool 非空时阻止最终提交，避免自由文本计划在后续推理中悄悄遗失问题。这只保证显式 accounting：初始 pool 可能不完整，drop 理由、用户回答与问题映射仍须独立核验，不能把移除视作已获得真值。

持续更新、额外提问和 pool 操作增加用户中断与 token 成本；预算耗尽时应保留 unresolved 项、请求升级或停止，而不是为过门任意 drop。[PlanPool 的受限实验](https://arxiv.org/html/2610.02739v1)的 BIRD 对照限于经 oracle clarification 筛为可解的子集，并由同一模型家族扮演 Agent 与用户；groundedness 是对已标 ambiguity 的映射指标，增强它不必提高执行正确率。条件已齐或用户不允许交互时，一次性计划与独立最终 verifier 仍然合理。<!-- source-family:SF-2026-ARXIV-2610-02739 -->

求助还应把 when 与 how 分开：timeout 或固定失败次数可以决定何时交还人类，一个学习模块则只优化如何描述目标、失败状态与所缺信息，返回指导再由独立 planner 转成上下文或声明的动作。[受限具身分支](https://arxiv.org/html/2602.22546v1)的触发仍是固定规则，学得的求助表达来自 MuSiQue/search 替代反馈的 GRPO，不是 Minecraft 中自主学会求助时机；escape 动作也只是预定义恢复，不能让 human response 自签可执行真值。提高失败阈值会延迟求助，部分难任务因此失败、波动增加；有限任务与有经验参与者的改善不证明所有 Agent 必须交互，信息量、用户分配和重复预算亦未完全隔离。求助训练、用户中断、问答与返回指导的验证都付费，问得更清楚不免除 goal/policy/actuator gate；帮助不可验证或时限不足时，回退 log-only 求助、固定人工 milestone、保守恢复或明确停止，而不是继续消耗重试。<!-- source-family:SF-2026-ARXIV-2602-22546 -->

不依赖完整符号 domain 的恢复，还可维护有界 active-goal stack，并在目标激活、失败或 observation 实质变化时分别检查两件事：当前动作是否推进 terminal root goal，眼前前提是否允许推进当前子目标。被阻塞而仍相关的前提可以 Push，完成可以 Pop，偏离根目标则回到父层；把失败诊断与有限重试、Push/Backtrack 合并，避免只写一段反思却不改变控制状态。<!-- source-family:SF-2026-ARXIV-2610-41564 -->

[VBL 的受限接口](https://arxiv.org/html/2610.41564v1#S3)中，unknown 或没有合法前提时仍可能执行，因此不是安全 abstention；Backtrack 只修改规划栈，不能撤销环境副作用。单独 verification/diagnosis 可反退，去 diagnosis 的消融还一起去掉重试/回退纪律，额外 episode buffer 和 token 也有成本，不能把全收益唯一归于标签。栈深、push/retry/backtrack 与总调用预算须共同限定，诊断、状态维护和真实 action/验收全部计费；前提可信度或预算不足时，保 root 义务、原计划/真实观察与有限停止或升级，不让 schema 合法或回到父节点冒充环境恢复。

若需求本身仍在变化，先固定 solver 也可能过早：用户可能尚未决定“哪个群体、哪些字段、按什么口径”才算满足问题。一条关系数据分支把这份解释外化成目标关系集合与其上的答案程序；目标列、语义和群体定义可由用户修订，数据物化则负责用已检索源构造这些关系，最后执行程序得到答案。对表内容不确定时，先查询实际值、分布和结构，再改目标或补来源，而不是让字段名、几条样本或流畅答案暗中决定统计人口。转换依赖图与可重跑脚本使构造过程可检查；它们展示的是已编码操作怎样产生结果，不证明目标忠实于用户、源数据完整或语义生成列真实。

[Pneuma-Seeker 的有限对照](https://arxiv.org/html/2603.10747v1#S7)中，显式目标关系帮助一条多表统计补齐遗漏来源，主动查询也修正了把非空 capital 都当国家首都的筛选；但消融同时改变目标定义与物化责任，两个人工构造的模糊需求案例不认证普遍收敛或用户信任。目标协商、数据检索与探测、物化、模型调用、依赖记录和人工检查都有成本，某些数据集的总时间或内存反而高于直接作答基线。应分别验收目标语义、来源覆盖、程序执行与答案；预算耗尽后的回应也可能仍不完整。目标口径漂移、数据不齐或执行无法可靠确认时，回到澄清、原始数据与简单可检验查询，不让确定性运行替用户确认需求已满足。<!-- source-family:SF-2026-ARXIV-2603-10747 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-20122:start -->
ScaffoldAgent将deep-research outline作为附有节点意图、证据与utility统计的可迭代状态，以Expansion、Contraction和Revision调整局部结构并试写；达到最大迭代数或近期utility增益停止条件后，由Reporter沿最终outline生成报告。Citation-support的NLI verifier只是utility输入，不是预算耗尽后接手的独立终验；outline版本归属和超预算后的独立复核是仍需另外实现的工程要求，不能归作原文已验证的交接。Utility可能偏向易检索证据，局部引用支持也不保证整份论证正确；检索、嵌入、反复试写与NLI调用都付费，代理失配时保有限预算、可追溯outline与另行独立复核。[原文受限机制](https://arxiv.org/html/2606.20122v1#S4)。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-20122:end -->

## 完成证据与 Verification

每一步需要 machine-checkable evidence，例如 test pass、resource state、signed response、human approval。模型说“已完成”不是完成条件。

证据还要与声明相配：草稿产物证明内容已经生成，审批证明指定版本获准，发送回执只证明其合同承诺的接受或投递阶段；这些都不自动证明收件人已读或用户所有目的已经达到。终验应回到原目标和仍有效约束，而不只汇总各节点的 done。若只能确认部分结果，就保留 partial、unknown 或需人工确认的状态，不让停止原因变成成功证据。

对于无法自动验证的开放任务，可使用 rubric、多样化 reviewers、sampled human review 和 uncertainty escalation，但要标明仍是经验判断。

预算还可在提议候选与检验候选之间分配，而不只继续扩展搜索：先冻结已有答案池，再让同工具接口的verifier从候选反查各项条件，分别增加搜索或验证的轮次/并行数后比较最终选择质量。[深搜索的受限对照](https://arxiv.org/html/2510.06135v1#S3)利用有些任务从答案回核比从问题发现答案更容易的差额，不保证开放任务总有这种非对称；近对称时追加验证收益很小，judge也可同源共错。重复confidence取平均不创造独立真值或概率校准，oracle passK与实际可选答案仍分开。全部候选、工具内部辅助模型/递归浏览、答案抽取、多次验证和终局事实回归均付费，外层toolcall数不是完整tokens、墙钟或统一费用。条件、来源、校准或净预算不合时，保原搜索、有限预算与可信独立审查，不由更多calls、较高自评分或“容易验证”批准事实正确、普遍最优分配或全请求净速。

<!-- source-family:SF-2025-ARXIV-2510-06135 -->

固定候选池之后，还要问排序器看到的置信来自哪里。在短检索答案的多条轨迹中，已追加到上下文的文档会使复制来的 token 更容易预测；错误轨迹也能取得高 logprob，同题权重因而趋同，置信加权可能退回近似多数票。[有限检索对照](https://arxiv.org/html/2608.24024v1#S3)固定已生成的轨迹，分别检查复制 token 与检索文档对内部评分的影响，再用答案正文与该轨迹实际取回文档的词面重叠提出投票权重。不额外调用模型不等于免费搜索，候选生成、工具读取、证据日志与原件复核仍要计费；有效支持可能被改写，词重合也可能来自错误证据。无可靠检索、答案需整合多文档，或词面与语义支持不合时，保留原候选与有界多数票作待核的选择，以原件或独立验证判断事实，不让排序代理自行签发结论。<!-- source-family:SF-2026-ARXIV-2608-24024 -->

长程任务的 subgoal 不应只是自然语言分解标签，而应成为可验证 milestone：每个 milestone 绑定 expected
state、checker、supersession 和完成证据；环境 observation 触发 replanning，milestone progress 还可作为
受限训练信号。这样把稀疏终局反馈前移，却新增错误 checker、过早终止和为了 milestone 得分而偏离最终目标。
任务短、状态不可可靠检查或 action 不可逆时，少量人工 checkpoint 与 approval 仍比自动细分更稳健。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-21260:start -->
对可获得 oracle trajectory 的受控环境，可以把实际 trajectory 与 oracle 的 mismatch 分解为 planning risk：错误
来自目标路径本身、局部 action 偏离，还是误差沿 horizon 传播。这个分解让 verifier 定位哪一段 plan 需要重建，
却依赖 oracle 与环境模型完整；理论上下界和作者环境不证明开放世界任务完成。oracle 不存在、状态部分可观测或
不可逆动作占主导时，应回退真实 outcome、保守 milestone 与人工 approval。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-21260:end -->

完整成功计划作为示例在任务同质时直观，却可能让长 trace 隐藏是哪一个局部操作违反约束。可在离线训练题上用独立 oracle 定位第一处违规 transition，仅把函数名、输入与正确输出作为 primitive 示例更新 prompt；测试时仍由模型按 specification 执行，不再提供训练 oracle。它把反馈粒度从整条轨迹收窄为局部 IO，并未给模型真正的可执行实现，也不能用局部示例通过证明 terminal success 或 optimal。Oracle 覆盖、train/test 隔离与示例 budget 需分别保存，状态跟踪或搜索未改对时仍失败；没有可信局部 oracle、任务不可分解或约束相互作用强时，保留 whole-plan 示例、明确 ledger 与独立终局验证。<!-- source-family:SF-2026-ARXIV-2602-00276 -->

### 条件化机制分支与共存边界

上述分支增加的是不同层的能力：typed plan 暴露交接，过程先验约束分解，transition model 提前筛候选，solver 检查已编码可行性，搜索和预算控制决定继续在哪条路投入，重规划则维护尚未完成的承诺。它们可以组合，却不会互相补出缺失的真值或权限。短任务保留直接行动，稳定域保留固定过程，缺可信 verifier 时缩短探索并保留人工终验；具体来源和审阅记录留在章末，机制与限制在对应讨论处共同成立。

## 本章在知识树中的位置

Tool Calling 定义单次 action contract，Planning 组织多个可能 action。下一章研究 Reflection：当 observation 或 verifier 暴露缺陷时，系统如何产生反馈并修正，而不是无限自我批评。

具体交接是：本章负责保留“哪项前提或义务不符、哪段计划可修改、什么检查拥有接受权”。如果 T-42 的处置草稿还引用 10 秒旧条款，计划可以定位到待修的产物，不能仅凭增加步骤修好这项错误；[Reflection](./80-reflection.md)接手如何从证据差额生成可检验的诊断与修订。[Workflow](./81-workflow.md)再负责让版本、等待、重试和提交跨进程故障仍可恢复。

第25章的 World Model 可以为本章生成 imagined rollouts；第26章的 controller 仍独立拥有 physical action authority。Planner 选择模型内高分轨迹不构成执行许可，必须经过 uncertainty、policy、freshness、safety envelope 与真实 observation reconciliation。

## 从机制演进到系统设计

Planning 从一次性计划文本演进到可执行、可修正的搜索状态。节点要绑定前置条件、环境观察、候选 action、commit point、预算和 verifier；test-time search可以动态扩展候选或分配 thinking time，但只有环境证据才能提交下一状态。

更多搜索提高找到可行路径的机会，却增加延迟、branch explosion、stale observation 和 verifier bias。deadline、风险或工具成本越界时应缩短 horizon、选择保守 plan 或交还 Workflow/人工；固定流程在环境稳定时仍比开放搜索更可预测。

## 自检问题

1. 步骤列表为什么不是可执行 plan？
2. 部分可观测性如何改变 planning？
3. Decomposition 过细会引入什么成本？
4. Replanning 应由哪些事件触发？
5. Tree search 的调用成本怎样增长？
6. 为什么模型不能自行修改 constraints？
7. 联系人、草稿与批准版本分别怎样进入发送节点的前置条件？
8. 没有依赖边的两项工作，为什么仍可能不能并行？
9. 正确候选存在、selector 选对与真实执行成功分别证明什么？
10. 预测后态、沙箱观察、主环境回执和 belief 应怎样区分？
11. 发送 timeout 后为什么不能只重写计划再发送一次？
12. 局部修订应使哪些约束、证据和下游步骤重新进入验收？

## 小结

Planning 把 goal 转成带依赖、前置条件和证据的可修正状态图。它的可靠性来自 execution observations 与外部 constraints，而非计划文本的流畅度。下一章进入反馈和修正。

## Review notes

- `SF-2026-ARXIV-2608-24024` — 2026-08-27 Daily 补 08-26。exact-v1 §3–6、Limitations、Appendix I.1–I.2；只采固定候选的局部置信污染与外部证据排序接口，不外推长答案、完整校准、实现复现或端到端延迟。

- `SF-2025-ARXIV-2512-15047`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1§3–4/Eq1–5/T1–4/A8，R44；仅topology proposal-v-semantic/physical filter gap深入。保100scene约7kquery与HM3D8scene160task18障碍不同人口、PL共同成功子集/非同动作权限；实际manipulation/HWprecisionCIwallSLO ND/全费，未核代码实机像素；PRE/SAVE/自读/POST按实际。

- 2025-07-12 research / 2507.07441v1：本人消费独立首必要层R22、完整拟文经same sole PRE（R32/R34）；仅整合本段具体局部机制与反侧，原分见本日SCREENING。正文保评价支持、全部费用及回退边界，未核实现或复现实验；实际写后复核另见本日REVIEW_20261115.md。

- `SF-2025-ARXIV-2507-03393` — Tesla，Daily2025-07-09窗July8；R26 exact-v1§3.1～3.3/4.1～4.3/T1～5/A2～5复用，2+1+2=5，R105 actualowner只始末clip→task/插值→初始化mask→离线procedure proposal深入。保各3秒/3～6horizon、每轮mask SR3.38对40.45、COIN/长horizon反退、1500×10及全费；不采闭环/真实transition/完整印式recipe，未核实现复现。PRE/SAVE/全自读/同solePOST后到。

- `SF-2025-ARXIV-2507-03293` — Tesla，Daily2025-07-09窗July8；same sole R20 exact-v1§2～5/T1～2/Thm1必要复用，2+1+2=5安全域，R103 actualowner后仅expert hard/critic soft与全禁回hard消费者深入。保N=1多合法前件反例/失败4.5%/Mineflayer高层wrapper与全部费，不采法则N界/线性复杂度/真实安全完备；未核代码或复现。当前改名不回填新稿，PRE/SAVE/全差额自读/同sole实际POST以后到事实。

- `SF-2025-ARXIV-2507-05886` — Daily2025-07-10/Jul09BJT，exact-v1 §3–4/Example4.1，2+1+2=5；R9决定性原证支持N→P，保原N理由。仅symbolic/intuition双状态、legal transition与fairsearch分责差额深入；constant-time/可返回调用条件、规则非世界真值与逻辑程序改写/搜索全费保留，无benchmark/实现复现。PRE/SAVE/selfread/actualPOST以本日实际后到记录为准。

- `SF-2025-ARXIV-2507-02554` — Lovelace，Daily2025-07-05；exact-v1§2–4/5.1已显示/5.2–5.3/7.1，2+2+2=6，仅operator×selection/最终oracle权限gap；保22lite/24h/单H200/4h执行、R1/o3/4oparser、bundle/约2倍thinking、预算rank和污染/全费，不授testoracle可部署或MCTS普胜，未核全附件/实现复现。same sole完整PRE通过后真实SAVE，actualPOST依本日REVIEW后到事实。

- `SF-2025-ARXIV-2512-15295`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1§3/Alg1–2/4/T2，writer§35；仅historygraph→frontier priority-v-independent DCS gap深入。保2hop/2GCN/k1–3预试选2、100episode/五train/只邻居已解eligible≤15²/5000expand、i9-9960X64GB/noGPU与CatMouse2000edgeOOM、DP52<RA97等反侧、precision/optimizer/墙钟CI ND，全费，未核源码运行；PRE/SAVE/自读/actualPOST据本日。

- `SF-2025-ARXIV-2512-15275` — Daily2025-12-19补Dec18；exact-v1 symbolic Caldera/pre-post/lock与reward sampling、1000两路径设置及i7-9850H/16GB VM必要层R19复用，2+2+2=6，真实安全条件必要域后仅planning接口gap深入；保999unique/15.58对628/5.16、通信执行>80%/总12.5min/1700action选择约15s、部分agenda/防护禁用/动作未公开与全费，未核代码/复现，PRE/SAVE/POST据实际。

- `SF-2025-ARXIV-2512-09897` — Daily2025-12-12补Dec11；2+2+2=6/R22，R104 exact-v1 §3/4.1–4.2/5.1–5.4/T3–4/B1–B3标准必要。唯一Ch79teacher分解/完成Python资产-vemployee/manager层级消费gap局部深化；保50teacher样本/500k合成非人demo、TextCraft state更新权限、11.04M与API非同预算、remap反侧及全费，不采厂商模型估算参数。未执行程序/复现，PRE/SAVE/完整自读/sole POST据本日。

- `SF-2025-ARXIV-2512-09629` — Daily2025-12-12补Dec11；2+2+2=6/R22，R98 exact-v1 §3/4/T1/直接讨论/AppA orchestrator标准必要。唯一Ch79错误类型→修复consumer/NoOp-budget-v原spec保真gap局部深化；保GPT5mini/每bench30/vanilla同model但预算不齐、valid条件分母/口径冲突和全费，不采所有原意最优。未核代码复现，PRE/SAVE/完整自读/sole POST据本日。

- `SF-2025-ARXIV-2512-09758` — Daily2025-12-12补Dec11；2+1+2=5/R22，R102 exact-v1 §3.2–3.6/Alg2/4.1–4.4/T1–3/A4标准必要。唯一Ch79parent-entailment gate-v递归叶证明/完整组合gap局部深化；保93数学+26协议/人工筛译、TLAPS/Z3/Zenon/Isabelle、每claim4次非全树上界、portfolio反退与全费，不授原NL/全协议。未核证明或代码复现，PRE/SAVE/完整自读/sole POST据本日。

- `SF-2025-ARXIV-2512-09706` — Daily2025-12-12补Dec11；2+2+2=6/R12，R36 exact-v1 §3.1–3.3/4.1–4.4/T1–2/A1/C1–2/D2标准必要。唯一Ch79 mixed action-space/STRL parser单步→MTRL终局/粒度选择gap局部深化；保Qwen2VL7B/Minecraft1.16.5、OpenHA/SAM/MineCLIP/VPT/contractor额外支持、30RL/80+轮6400+交互/8A800与全部费，T1/T2口径不补，不授sim2real/最优粒度。未核代码复现，完整PRE/SAVE/自读/sole POST据本日。

- SF-2025-ARXIV-2511-22235 — Daily2025-12-02补Dec1；writer§24/26 exact-v1 §3/4/5/T1–3/A.1–2/B.1–3/D.2必要，2+2+2=6；仅GTstate→planner/冻结consumer→summary训练与动作label-v-effect分责gap深入。保Tracker不看screen、一步SR、CES-P/32B反退、3K/1K权限和8×80G/ND全费，不授真实任务完成/任意executor/最优，未核代码或运行；PRE/SAVE/POST依后到事实。

- SF-2025-ARXIV-2511-17006 — Daily2025-11-25补Nov24；2+2+2=6，R8 exact-v1 §2–6/A1–2/E必要复用，仅余量条件dig/pivot/verification差额深入。保三base/三搜索集、三run与200题scaling/早停分人口、prompt非hardcap、selector同源/摘要损失与事后价格和全费；未调用工具或复现，不授多资源最优/开放可靠。完整PRE/POST仅本日实际层。

- `SF-2025-ARXIV-2511-15551` — Socrates，Daily2025-11-21补Nov20；§301/R284事前2+1+2=5，§304 exact-v1 Sx3–5/Alg1/Eq3–6必要，同v1 PDF9页具名appendix位置导航未得A1–3正文。仅双人口state→重采样/五infill→真实query consumer gap深入；保不耗FE循环/数值未闭、train-v-test候选、80+40真费、fold非同任务seeds/容量混杂与全费，不采完整recipe/充分Markov/校准/有限时停机或普遍最优。未核曲线全像素/源码/复现，PRE/SAVE/fullselfread/same sole实际POST只后到层。

- `SF-2025-ARXIV-2511-15593` — Socrates，Daily2025-11-21补Nov20；§274/R260事前2+1+2=5，§276 exact-v1 S3–5/S7、A.1/A.2与具名预算/seed必要，仅原多样性-v-实现共同失败/全尝试分母gap深入。保prompt复杂度混杂、温度负侧、22任务10seed/medal人口与264000GPUh非本干预全量、全失败训练费，不采纯因果/普遍diversity总优/净速。未核全图像素/全部模型附件/代码或复现，真实PRE/SAVE/fullselfread/same sole actualPOST以后到为准。

- `SF-2025-ARXIV-2511-14903` — Daily2025-11-21补Nov20；exact-v1 S3–6/A.1/A.3/A.5/Table1–3与Fig5/6真实完整prompt像素，2+1+2=5，仅人工inspectability cost→执行前多候选toolsequence排序接口gap深入。保同cost自评非真实可靠/人类debug、accuracy提示非oracle、模板/指标/NA/反退与全部候选tokens/工具费用，不采完整执行recipe/普遍非劣效或SLO。root已解旧intro过严停点，原事实保/未补造历史；未核全模板/其它全部图/源码或复现，PRE/SAVE/fullselfread/same sole actualPOST仅本日后到真实层。

- `SF-2026-ARXIV-2606-31023` — Daily2026-07-02补Jul01；exact-v1 §2.1–2.5/3.1/3.5，2+2+3=7；root R20首次必要writer消费，只可信逐转移Verify/repair-v-untrusted draft/value prefix分责。保reachable修复/确定转移非负cost、accepted端点/repair slack、exchangeability/δ/(T+1)、UC48步50episode均时-v-aggregate及全费；不授未知工具/通用Agent安全/全部regret保证。完整PRE已核，SAVE/selfread/POST依本日actual层，未运行solver/动作。

- `SF-2026-ARXIV-2606-31422` — Daily2026-07-02补Jul01；exact-v1 §3–7，2+2+2=6；仅gold字段probe占行动slot及结构/self-report分责，保belief/task权衡、T2差额冲突与受控环境边界，不采完整理论或policy优序；未核实现/复现。

- `SF-2025-ARXIV-2511-11519` — Maxwell，Daily2025-11-18补Nov17；EGuR exact-v1 §2.1/3/4/6/Alg1、B4/C T3–4/6必要，2+2+2=6，仅逐题完整strategy proposal/候选局部σ-v跨题Σ与反馈消费者gap深入，原P/联合日/current复用。保a1非oraclebest、GT更新/heldout身份未齐、版本/表口径与任务反退、排更新成本/全部k与Guide/Consolidator全费；不采111x净收益、通用最优/自主弱反馈或code安全。未读全C余表/D–F/代码或运行复现，未改变本任务model/effort/fallback；全文PRE/SAVE/fullselfread/sole实际POST仅以后到canonical真实层计。

- SF-2025-ARXIV-2511-07568 — Daily2025-11-13补Nov12，exact-v1 PDF Alg1/§4–6/p8–11，1+2+2=5，sole R3必要/R5联合日。只采用外部过程知识artifact/模型执行与终验分责，保简化TP43/recipe20/BW/UM、No-TN Notes混杂、手工HTN全费未报与局部20B/120B对照；不授模型规模无用或一般自主可靠。HTML未来渲染日不作公开日；未核代码或复现。完整PRE/精确anchor协调/SAVE/fullselfread/actualPOST只据本日后到真实层，不预签。

- `SF-2025-ARXIV-2511-04898` — Daily2025-11-11补Nov10；[AgileThinker exact-v1](https://arxiv.org/html/2511.04898v1)§2–6/9/A/C2/C5/D必要，2+2+2=6，跨步持续规划/本步最新观察反应具体差额深入。保独立吞吐与等吞吐、observed分数归一/seed层级、pressure标签反侧、墙钟intercept及6min非低延迟、default非安全和全部费用；未核代码/轨迹复现。完整PRE及真实SAVE/fullselfread/same solePOST只本日canonical实际层，不预日级。

- `SF-2025-ARXIV-2511-02399` — Curie，Daily2025-11-06补Nov05；sole R143首次必要5/Ch79 gap复用，exact-v1 §3–7/Eq1/T1–6。只取用户功能为迭代单元、business/design/implementation依前驱携带与blueprint回写；保模型依赖不完备、build非功能验收、15个Android客户端/ordinal人评、组合归因与全费退路。不采普遍净提效、57.3%当前摘要回填或训练overfit因果，未核图像素/源码/Android复现；PRE/实际SAVE/fullselfread/sole POST以后到本日canonical真实层。

- `SF-2025-ARXIV-2510-27469` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27469v1) Methodology提议/整组index-reason/Eq6–11与可选训练实际读，R103必要/直接反侧复用，2+2+2=6，只DLM片段proposal→AR选择跨范式消费者差额深入。保多denoise/多token输出非oneforward、非exactspeculation、MI方向/联合资格未闭不授自动纠错、passk-v-selector、硬件冲突与全部双模型/树费用，不采16x/最优或生产SLO。未核像素/代码/运行复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2025-ARXIV-2510-27643` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27643v1) §2.2实际读、R90必要AppA/直接反侧复用，2+1+2=5，只通用misspecifiedGP-TS的bias/variance与查询资格差额深入，未采用领域应用/图kernel全recipe。保b√t/真实目标再加b、pointwise-v-essentialsup、早期常数/在线改核未闭、besttrue-v-stop与全部查询费。未核源码/像素/复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2025-ARXIV-2510-27355` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27355v1) §3/4主表/Limitations实际读，R72 A1/B/C/D/E2必要反侧复用，2+1+3=6，hiddenprobe节点排序-v-答案聚合差额深入。保CoT非correctness、BT额外假设、logit零点反例/cover-v-selection、有限反退及全部树/训练费；不授概率边缘化/最优答案/内部忠实。未核代码/执行或复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2026-ARXIV-2610-41129` — Daily2026-11-03，2+2+3=7；exact-v1 §3–6/B6/7/9/11/C3–6必要 Source与R68 actualowner独核，仅共享human的search/ask/continue耦合及task-local次序反转。保knownp/正确答案/时序、pair-resolution与fullmodel证书分责、错估反侧和全费；不授现实最优调度。root原双锚≤2段+本人note后SAVE，完整自读/唯一actualPOST以后到事实为准；未核代码/复现。

- `SF-2026-ARXIV-2610-41564` — Daily2026-11-03，2+1+2=5；5分双 horizon 与 typed bounded-stack 差额深入；保 unknown-still-execute/非envrollback、组合消融与token费，不授安全abstention。 Source已独核、R53 actualowner通过，root原双锚lease后SAVE；作者完整新增/直接双侧/本人note自读，待sole reader唯一actualPOST，不预DAY；未核代码或复现。

- SF-2026-ARXIV-2610-40927 — Nov03 author，Daily2026-11-03/BJTNov2；精确v1必要核心/评价/直接反侧已由sole-reader R18–20 Source通过，R41 actualowner确认具体gap，root六窄lease授权后仅本批正文与本注SAVE；保本日canonical限定与负面证据，不采全量安全/无损/净速。SAVE后完整自读新增与两侧，待sole-reader唯一actualPOST，不预签完成/不重PRE。

- `SF-2026-ARXIV-2606-20122`，Jun20补查具名旧采用链纠偏，旧Jun19标签/原1+1+2=4保留；仅§4/5.3/AppA/D与actualCh79唯一body/完整两肩/旧trace深入。撤不存在的budget→独立verifier交接及version实现归因，保outline局部utility、Reporter/NLI真实角色、检索偏置与全调用费；未核代码/复现，未新建重复段，PRE/SAVE/selfread/root actualPOST只记本轮真实后到层，不预签。

- `SF-2025-ARXIV-2510-13328` — Banach，Daily2025-10-17补Oct16；writer exact-v1 §3–5及Hegel R27必要复用，2+1+2=5，仅GP反馈/近似TS到语言proposal更新差额深入。保固定feature/Gaussian/diag≤1/加性noise、Bregman误差和/非参数凸、25seed bestseen非平均输出、FAQ自embedding reward、A10080G/SGD无momentum/burn16/B16/c1与batchBO16异预算及全费；不采科学应用/全proof/实现复现或通用19%净费，完整PRE/SAVE/自读/solePOST据canonical。

- `SF-2025-ARXIV-2510-13748` — Banach，Daily2025-10-17补Oct16；writer恢复exact-v1 §1.3/1.4/2/4/5.1–2/6及Hegel R23必要复用，2+1+2=5，仅decoder误分与聚类内counts/bonus分责差额深入。保knownboundedreward/finitecontext/deterministicdecoder/uniforminit/eta可达/I可辨、omega(nA(S³∨ln n))及S/A/H费用、10runs n100/200 S3/6 A3 H20；未核全附录proof/实现/复现，不授普遍最优或LLM收益，完整PRE/SAVE/自读/solePOST据canonical。

- `SF-2026-ARXIV-2606-17209` — Daily2026-06-18补Jun17；exact-v1§3–7/Tables1–2/B.4Table5，2+1+2=5，采用首query人口/选择与后续搜索分责，保词面proxy、后续多样化/小模型墙钟反侧及全费。root必要Source/actualowner/PRE§3通过，作者已实际SAVE并完整自读；未核实现/复现，实际POST见本日唯一REVIEW后到层。

- `SF-2026-ARXIV-2606-15197` — Daily2026-06-17补Jun16；exact-v1 §3/4.1–4.2/T2–6/C.1/D Eq12–18/D.1–2必要定义/D.3完整Alg1/H有限必要，原2+2+2=6，仅sameprefix completion反馈→实例transientgenerator更新与tree分责差额深入。保completion非因果credit、objective非语义、proxy共错/旧统计identity、可选stage mask/终结不更新、反退与全费，不授工业正确/同K同预算或SLO；未核完整E/全部B/图像素/实现或复现。root§114有限必要/actualowner/完整三件PRE通过，作者已真实SAVE并完整自读，root§116唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2510-06357` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06357v1)，2+2+2=6，作者A80/A95唯一必要S3–5/TI–V/S5.1–5与Jason R117/R119复用。仅globalplan优先→LLM单步→PV/domain subplan→真实回验，zero-cost非免费/length>1漏一步recipe不补。保134textworld/16custom/10Spot与跨四ablation>40rollout分母、miniPV.688>full.625、成功/重复性分离；手工predicate/GroundingDINO/FastSAM/Spot技能及全部domain/solver/LLM/执行/回归费，硬件precision/SLO ND。不采baseline-loss下界/physical安全，未核代码/视频或复现；actual落实仅本日canonical后到层。

- `SF-2025-ARXIV-2510-06756` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06756v1)，2+1+2=5，Jason R79唯一必要S4–7/T1/5.1.5完整配置复用，不二Methods。仅完整I→LLM→O/parser/default的固定seed42 memoryless函数→PRISM有限MDP/诱导DTMC/Storm；保bad概率0非goal、Stockdeepseek Result0却TO/5h、parser/faultyaction与全部可达查询/建模/重验费。16GBRAM/AMD7735hs/Ollama本机/Storm1.7.1dev非跨硬件确定，未核solver运行/实现复现；不采history/stochasticAPI或真实环境安全，实际落实仅本日canonical后到层。

- `SF-2025-ARXIV-2510-06545` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06545v1)，2+1+3=6，作者A68唯一必要S3–6/A2/A3/C/D，Jason R85仅定义/真实transition分责限定采用。保finitehorizon/非正r/O=e^r/fullsupport与softsuccess非J；A2只证logsuccess、toy J−25.5→−29.2297，T1非均匀prior下G²/F² .609756/.862069反例，强monotonicreturn/equivalence隔离。不采全证明/实际LLM或DT新实证、通用收敛/最优，无代码/图像素/复现；全部训练/rollout/目标回归计费，实际落实仅本日canonical后到层。

- `SF-2026-ARXIV-2610-34714` — Daily2026-10-28；exact-v1 §3–6/A/B/C/E必要，2+2+2=6。只采success-level校准与同history continuation gain之别、free-selector与实付probe成本；保conditional generation independence假设非provider echo保证、source-qualified人口/四跳32、reference与同源AIpanel非事实真值，不授所有gain不可预测或动态控制普遍无用。唯一reader必要/actual owner/PRE通过；未运行实现，实际SAVE/POST以本日ARXIV_AGENT及REVIEW为准。

- `SF-2025-ARXIV-2510-04116` — Arendt，Daily2025-10-08补Oct07；原6，采用root R417唯一exact-v1 S3–4/Eq1–4/Alg1/T1/A1–2/Alg2/C1必要，不第二Methods。仅hidden/strategy条件逐edge骨架policy→节点生成/终止与验收分责；保DAG可表达非易搜/正确、Eq3遗漏受控allzero终止概率、Alg1 i0/空mean/预算未闭、RS48/QI/CA不同支持和选图预算、表名/难度文字张力与全费。不采完整REINFORCE recipe/无偏骨架law或普遍动态最优，未核曲线像素/代码/搜索或训练复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-06042` — Cicero，Daily2025-10-09补Oct08BJT；[Agent+P exact-v1](https://arxiv.org/html/2510.06042v1)A178首次必要§2.1/3–6/真Alg1/Listing1/T2–4/§8/限制，2+2+2=6，仅静态图/真实更新→形式路径→GUI consumer分责深入。保statealias/不可行边无删除、target非完整effect、PDDLrequirements/外层预算未闭、选失败子集/配置与37.7%action非time及全费，不采完备实现/无幻觉/全局真实最优。未核图像素/其余listing/prompt/code/solver或Android复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-07091` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.07091v1)，2+1+2=5，Jason R18唯一必要§3–7/T2/A–D直接采用，仅合法枚举信息与schema实例化分责。保每环境100/30轮、distractors非真实合法人口扩展、SciWorld/WebShop反退、跨环境/训练差异非单因果、judge/signature资格与全部交互费；不采35/500普遍定律、可测认知容量、权限/安全或E2E净速。未核实现/复现；PRE/SAVE/自读/唯一POST据实际，不预签。 Jason R33整体PRE、A26真实SAVE/完整自读/QA、R35唯一actualPOST已通过，本精确窄位释放；仅同步既成态。

- `SF-2025-ARXIV-2510-06587` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06587v1)，2+1+2=5，直接复用Jason R23首次必要，仅真实widget使任务约束execution→navigation及goal/plan更新差额。保Admin16.7→17.7steps、history/selectorJSON缺口、service排除/不同模型设置、全replan/judge/codefail费，不授步骤即全费/coverage/权限安全。未核浏览器/实现复现；PRE/SAVE/自读/唯一POST仅实际后到。 Jason R39整体PRE、A30真实SAVE/完整自读/QA与R40唯一actualPOST已通过，本窄位释放；仅同步既成行政态。

- `SF-2025-ARXIV-2510-05972` — Cicero，Daily2025-10-09补Oct08BJT；[LexiCon exact-v1](https://arxiv.org/html/2510.05972v1)R305唯一首次必要§3–6/A1–3真Alg1–2/B2全T3/C1全T4一次采用，2+2+2=6，仅trajectory义务/原plan与repair后消费者分责深入。保NL形式映射非意图truth、排一旧plan非全最优提升、编译投影/参数未闭、格式反侧和异模型预算及全费，不采完备verifier/内部tree证明或实时SLO。未核图像素/全榜/solver实现与复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-06717` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06717v1)，2+2+2=6，旧SUP_INDEPENDENT§17真实II-A/B、III-A/C/E、IV-D1/V与Jason R32限定采用直接复用，不二Methods。仅固定action/LTL、likely legal剪枝与给定动力学/occupancy set-based消费；保outer set非空不证全真实轨迹safe、有限horizon/failsafe/legal obstacles、HighwayEnv10seed×3非真车与全部计算回退费。不采任意NL翻译、完整安全证明或实机保证，未核代码/车辆/复现；actualowner沿R32校Ch79，实际落实仅本日canonical后到层。

- `SF-2025-ARXIV-2510-03851` — Arendt，Daily2025-10-08补Oct07；原6，采用root R312唯一exact-v1 S2.3/S3–5/A/B1必要与R399独占actualowner差额，不第二Methods/owner。仅固定workload反馈向量→外部词/GPR刺激→设计/真实运行消费差额深入；保有限向量非行为等价/目标可达、RSDict不依赖反馈、同evaluation选best/报告的select-test资格、packing96/288人口冲突、350可执行非全生成预算、B1名称不证DP/量子/RL与全cache扫描成本。全部生成/失败/GPR拟合/运行/选择和独立迁移费保，不采完整recipe、prompt即sandbox或通用创造/净省费；未核图像素/外部模拟器/代码执行或复现，PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-05746` — Cicero，Daily2025-10-09补Oct08BJT；[ARM exact-v1](https://arxiv.org/html/2510.05746v1)R291唯一首次必要§3–7/真Alg1/T1/A1–3/E一次采用，2+2+2=6，仅stepmodule/调用meta与局部proxy→全程迁移分责深入。保TV同界不控制异value/吸收hazard假设、窗口尾界/AlgC未闭、hierarchy与任务反退、搜索teacher/全费，不采完整MCTS/理论保证/通用净速。未核全轨迹/codeblock/像素/实现或搜索复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05825` — Cicero，Daily2025-10-09补Oct08BJT；[ePF exact-v1](https://arxiv.org/html/2510.05825v1)A164首次必要§2–4决定域/T1/§6/A–C/F真Alg1–3/H身份，2+2+2=6，仅resampling调温/祖先与lookahead选择分责深入。保ESS倒数与温度/PRM尺度未闭、clone非语义多样/非真实posterior、同PRM与反退及全费，不采完整recipe/最优搜索或净速。未核其余全表/曲线像素/代码或推理复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05608` — Cicero，Daily2025-10-09补Oct08BJT；[EAGLET exact-v1](https://arxiv.org/html/2510.05608v1)R271唯一首次必要§2–4/Eq1–10/T1–7/限制/C–E决定域一次采用，2+2+2=6，仅两consumer有无plan相对gain与筛选/reward人口深入。保全失败可过/两侧和掩反退、严格gain与步长文字不合、格式奖非可行、额外teacher/gold/四执行及全费，不采脑盲试消除、8x净速或plan安全。未核全prompt/曲线像素/代码或训练执行复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05577` — Cicero，Daily2025-10-09补Oct08BJT；[FGDIP exact-v1](https://arxiv.org/html/2510.05577v1)R265唯一首次必要§3–6/T1–3/A1–4/D1–2/T9–10/E2–4一次采用，2+2+2=6，仅失败/兄弟context与step/answer双消费者深入。保judge无全部原证据/错剪与同源传播、Reflexion gold权限不同、总token/时延更高及全费，不采完备搜索、校准oracle或净速。未核全跨model表/像素/检索实现或搜索复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-06135` — Cicero，Daily2025-10-09补Oct08BJT；[Asymmetric Verification exact-v1](https://arxiv.org/html/2510.06135v1)A104首次必要§2–3/T1/§4配置与决定结果/§5/AppB–G文字，2+2+2=6，仅固定候选池后search/verifier独立扩预算消费深入。保K2内层工具/次数非全费、100题/近对称反侧、主附候选数与xbench协议未闭、异底模verifier和全费，不采校准/全榜单等价或普遍最优净速。未核主T2全榜/图prompt像素/实现或运行复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-04384` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，行为probe/额外评价数据与全费差额深入。A182/R199决定与root R202 exact-v1 S3–6/Alg1–3/T1/D/E首次必要复用，不第二Methods。仅75item已付费行为kernel与50item额外评价/独立末测分责；保36提案vs去重约3/seed、GP variance求解非无条件线性、R固定/MLE未齐、三seed/初始随机/LIAR峰值反退与test选后人口、QA仅firstturn及全部Expand/control/retry/API费用。不授posterior真能力/全流程O(T)/bandit保证或净速，未核代码/API日志或复现；PRE/SAVE/POST仅本日canonical真实后到层。 R222唯一actualPOST/I55已通过，指定窄位生效释放；本尾仅正常同步本人既成态，不改正文/他态或授DAY。

- `SF-2025-ARXIV-2510-04520` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，依赖声明/grounding消费者具体gap深入。作者A185 exact-v1 S3–5/T1–5/A–C及12内嵌listing必要经root R204独核有限采用，不第二Methods。只定义依赖递归grounding/compile-vs原意分验；保sorry为statement任务边界非proof、term metadata非oracle、69个compiled选后人口/alpha精召取舍、C3 compile误写final/T5 54vs56及全检索/生成/16次repair/判分费，不授忠实/完整proof/最优或同预算净优。未跑Lean/下载库、核实现/全部像素或复现；PRE/SAVE/POST仅本日canonical真实后到层。 R222唯一actualPOST/I54已通过，指定窄位生效释放；本尾仅正常同步本人既成态，不改正文/他态或授DAY。

- `SF-2025-ARXIV-2510-03182` — Meitner，Daily2025-10-07补Oct06；[VLMFP exact-v1](https://arxiv.org/html/2510.03182v1)§3–5/T1–4/A4.2–3/A5.2–3必要由Boole R148唯一首次必要，作者只actualowner；2+2+2=6，learned模拟/规则编译与walk修复consumer差额深入。保EW非后态/goal、template/430K监督、Rule5/组件反侧、真实evaluator/预算未闭和全费，不授全自动domain/真实规则、安全或净速；未核像素/全PDDL/code/复现。PRE/SAVE/POST仅本日canonical实际层。

- `SF-2026-ARXIV-2606-12852` — Daily2026-06-13补Jun12；2+2+2=6；exact-v1§3.1/3.2/4.1/4.4/4.5/T3/A2–3/A5–7必要实际读；仅观察-derivedmemory提示未完成目标换序，保Wiki关系非因果、position/λ/API/GPU口径不闭/不抄recipe、成功人口/组合反侧与全费，不采rawvision无特权/零时延/真实安全，未核pixels/code/复现。root§87必要/actualowner/逐字两段PRE通过，按窄授真实保存；root§89唯一真实POST通过，指定窄位释放；仅行政同步既成，不预日级。

- `SF-2025-ARXIV-2509-24116` — Singer，Daily2025-10-01补Sep30；[GLoW exact-v1](https://arxiv.org/html/2509.24116v1)§2–4/T1–3、A1/B/C/C1与仅D3必要，R68联合日门/原2+1+2=5及R72必要通过。只可返回statearchive/global高值完整轨迹与同起点localattempt池分责及深度占全局重选预算，非物理worldstate/数值A或1/m方差保证。保m_a与m/相关顺序样本/LLM目标不同反例，topk不保diversity/freshness、validaction/replay前提、局部游戏及n反退、std/SE未齐、污染null未校准与全部frontier/align/MAR/API/replay费；100–800×interaction不等全费，未核其它prompt/全部图像素/代码或复现，不授因果/开放环境安全。A87原三项经Sartre R77整体PRE通过；root本轮独立新窄授后，Singer逐字真实SAVE并完整新增/直接两侧/本人注自读，交Sartre本项唯一actualPOST；Sartre R92本项唯一actualPOST已通过，整合即时生效且指定正文/本人注窄位释放；本尾仅同步既成事实，不第三研究或授DAY。

- `SF-2025-ARXIV-2509-17998` — Socrates，Daily2025-09-24补Sep23；CAKE exact-v1必要§2–3/Alg1、§5.1/5.4、A2/B1/B2/B3.1/B4/C2/C7/D，作者27→Helmholtz R32一次实际采用，2+1+2=5。仅核结构候选生产/重新GP拟合与真实BO查询分责；保BIC/EI非概率校准或全局保证、HPO test复用、调用/GP计时口径与全费。未核其它任务附录、像素/代码或复现。作者38经40唯一语法修正/Helmholtz R49整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R168唯一actualPOST已实际通过，I7生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-16198` — Singer，Daily2025-09-23补Sep22；RPG exact-v1 §3–7/T1–4/C4 Alg3–4/D3有限必要A231→Sartre R157通过，2+2+2=6，仅功能层级/typed依赖到仓库组织与生成consumer差额深入。保FeatureTree先验非需求GT、改名非去污染、自产tests/LLMvote/适配非独立oracle、修复后重执行接口未闭、coverage/pass/novelty各人口与局部反退/全费；不授完整recipe、自动图同步或生产等价。未核全A/B/E附录、像素/代码/复现。A241原三项经Sartre R162 purePRE/root本轮fresh独立新窄授，原技术段/standalone/本人注已按批准窄位真实保存，A276已实际完整自读/限定检查，Sartre R190本项soleactualPOST通过，I31生效/指定窄位释放；03152他注状态保护不动，本尾仅同步既成行政态，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-03152`：2+2+2=6；exact-v1 §2–5.1/5.5，approx算子重排非answer-equivalent，结构soft hints→gold限offline→文字pool非weightupdate；保40/80/三runs、heldout更省可更错、317x仅operator/base88x与learning/总费边界，未授最优/生产SLO。未核实现或复现。待实际写后复核。

- `SF-2026-ARXIV-2610-29139` — Daily2026-10-23，Oct22公开；SOURCE_AGENT4.md G2必要exact-v1/actual owner及逐字PRE经独立oct23_live_reader通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-24717` — Daily2026-10-21/Oct20；A43 exact-v1必要Source/actual owner/完整PRE由agent AG-Review-23具名通过，按root既授精确窄位保存核准单段；保反侧、人口与全部费用，不授实现/复现。作者完整新增/直接完整两侧及本注自读后待唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer AG-Review-29 actualPOST已实际通过并生效；上述待POST只保历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-28409` — Daily2026-10-22，[Budget-Aware Rewards exact-v1](https://arxiv.org/html/2610.28409v1)必要 objective/协议/反侧，2+1+2=5。只采用动态 budget 条件训练与 utility/compliance/excess 分责；保单 resource、越界训练费用、capped price 不保违规率、单 seed 与接口迁移限制，不授硬预算。作者 E24/reader R90 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2605-30245` — Daily2026-05-30补May29；A86 exact-v1必要Source/当前AGENT-PLANNING具体preplan→plan consumer差额与原PRE经唯一reader R142实际通过，2+2+2=6。仅独立理解artifact与spoiler detector两端联动，保字面非无泄漏、reward范围/正确性优先反例、匹配非唯一因果/质量与token反退及全费用，未核实现/复现。root授LogiEx2505-00610完整marker后/目标到状态图H2前原单段+本人注，作者已真实保存，唯一reader R145已实际读完整新增/直接两侧/本人注POST通过并释放，不预DAY。

- `SF-2026-ARXIV-2605-23395` — Daily2026-05-26补May25；[CCEM exact-v1](https://arxiv.org/html/2605.23395v1) §2–4/6–7/C必要，2+2+3=7，组合保凸几何缺口深入。采用域v1/v2文本一致，不重复评分；保certificate/margin误差条件、Birkhoff非全凸包、fractionaldecode、多start/预算与multimodal语义冲突及全费，不授solver recipe/离散正确性。reader必要Source/actualowner/逐字PRE通过，root授两段及本人注，指定reader已实际重读保存正文、完整直接两侧与本人注，唯一非writer POST通过，窄位生效释放；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2605-24140` — Daily2026-05-27仅补May26，exact-v1 §3/§4.1–4.4/T1–4/AppE，2+2+2=6，具体signal/consumer接口缺口深入。仅采用几何progress信号与自身访问state上适配消费者，保v1自身额外连续输入位置，非v5 direction predictor；树oracle/MC、每dataset新head、Mistral MATH反退与全费保留，不采真实因果进展/零position/通用加速。root必要Source、当前owner完整交接及A12逐字PRE已实际通过并授唯一单段与本人注窄位；作者按稿保存，root R13已实际完整新增/直接两侧/本人注非writer POST通过，指定窄位生效释放；本句仅同步既成事实，不重做Source或POST。未核实现/复现，不授DAY。

- 2026-05-26 supplement：`2605.23146v1` §4–6；只采用有限stateless imprecise-set/maximin与Bayes特例的选择接口，保known reward/predictor、Bayes uniform同动作及linear regret反侧，不授通用RL/多步开放环境鲁棒性，未复现。

- `SF-2026-ARXIV-2605-22257` — Daily2026-05-23补May22；[exact-v1](https://arxiv.org/html/2605.22257v1) §3–6/8/Assumptions7/13/Prop14/15/T1–2必要原证，2+2+3=7，具体长期差额加深。采用与限制、完整费用和旧路线退路均在相邻正文；未核实现或复现。独立reader R15实际Source/owner/逐字PRE通过，root授本指定一段＋本人注窄锁，作者实际保存；非writer实际POST已通过（R16），该指定窄位生效释放，不预授日级验收。

- `SF-2026-ARXIV-2605-07339` — Daily2026-05-12补May11，FlowAgent exact-v1必要§3–6/T1–5，reader另A1–4/B4，2+2+2=6。只采latent整plan→firsttool→观察后弃尾replan接口；保强条件/论证缺口不授generalization/contraction、statechange距oracle/PredExec反退、多ODE/全stage训练费用，未核代码/复现。reader必要Source/actual owner/逐字PRE通过，root单段窄授后保存，actual非writer POST待执行。 截至本轮后续有效结论：本项独立reader已实际完整新增/直接两侧/本人注非writer POST通过，root已接纳并释放指定窄位；此前“待”仅过程时态，本次纯行政同步、不重Source/正文、不预授DAY。

- `SF-2026-ARXIV-2605-00393` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00393v1)，2+1+2=5，具体gap深入。必要Source/date/反侧见唯一SUP H17/R39；root C24实际owner完整局部/逐字PRE通过授单段及本人注。限制、全费与旧分支近正文，不授完整理论/recipe、普遍性能安全；作者已保存，root C27非writer实际正文/完整局部及本人注POST通过，窄lease释放，不预签DAY；未核实现/复现。

- `SF-2026-ARXIV-2605-00276` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00276v1)，2+1+2=5，具体owner差额深入。必要Source/date/直接反侧见唯一SUP R35；root C15实际owner完整邻接/逐字PRE通过，授单段及本人注。费用、反侧和旧分支近正文，不授普遍性能/安全/完整理论；作者已保存，root C19非writer实际正文/完整局部邻接及本人注POST通过、窄lease释放，不预签DAY；未核实现/复现。

- `SF-2026-ARXIV-2604-27960` — May02补May1，v1§2.2/3/4必要层，5分，default/answer语义具体缺口深入；PASS非翻译真值，不采SMT表达能力/全费速度强断言，保局部反退。未核artifact/复现；非writer D11必要Source/owner/逐字PRE通过，root窄写本段与本人note，非writer D12实际新增正文、完整邻接与本人note POST通过；root仅行政同步并释放窄lease，不授DAY。

- `SF-2026-ARXIV-2604-27699` — Daily2026-05-02补May1；v1§3–6，2+2+2=6，成功后remaining-goal重分析差额深入。保十场景、NoAdjustment价值反侧/对齐反退、LLM评分与形式域限制，不授coherence唯一因果/真实安全。未核artifact/复现；reader R36必要Source/owner/逐字PRE通过，root授本单段及本人注窄lease；作者已实际保存，reader非writer实际正文/完整两侧/本人注POST R37通过，root接纳并释放本窄lease；作者仅行政同步既成状态并实际读回，不授DAY。

- `SF-2026-ARXIV-2604-22934` — Daily2026-04-29补Apr28，supp_apr29_author_fresh；[exact-v1](https://arxiv.org/pdf/2604.22934v1)PDFp2–6/B2/C1/C4/C6，2+1+2=5，probe-first控制接口必要深入。Planner coverage非完备证明，SQL→NL verifier非formal等价，680→351只modelled非实测2×；搜索/并发混变、合法空行与全费反侧近正文，不授生产SLO/数据库副作用许可。root必要Source/actual owner/A21逐字PRE通过并授本段+本人注窄lease；作者实际保存并顺读完整邻接/本人注，root非writer实际新正文、完整前后邻接与本人注POST通过，窄lease释放，作者仅行政同步并读回；未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2604-02226` — Daily `2026-04-04`补Apr3自然日，2+2+2=6；作者/supp_apr04_reader实际v1 II–IV/TableI/B/C必要Source与原cost/uncertainty段及Ch78/80交接PRE通过，root两body/本人注窄锁。只聚合entropy→consult/overwrite/benefit分账，N100/dropout.2成本、eval-tunedthreshold/downsize100%调用与same-size退步近文，不授OOD、安全或OR式精确ratio；作者实际写后邻接与本人注读回，supp_apr04_reader实际非writer完整局部及本人注POST通过，作者同步状态实读，窄锁释放。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2603-10747` — Daily补查 `2026-03-13`；[Pneuma-Seeker exact-v1](https://arxiv.org/html/2603.10747v1) §3–7与完整Tables1/2。mar13_supplement准备，非准备者mar13_admission_review实际回原证、1+2+2=5/Ch79具体目标关系与答案程序差额、完整编译/predicate/Goal邻接通过；root读完整回执与现章后，仅窄写两段，并将“证明”准确化为“展示”。不借SQL/DAG成熟原理抬分，不采同稿题名差异为新家族或PVLDB模板为发表事实；耗尽强制回应、LLM语义列、组合消融、有限人口及时间/内存反退近文。非writer mar13_admission_review实际顺读新增、完整编译/predicate前后分支和本人末注，并回对必要原证，POST通过；root核回执和当前正文后释放本项窄锁，不授DAY、实际代码/复现或普遍完整性。

2026-03-12增量：2603.09400 exact-v1，采用状态/目标因子化softmatch评分接口，不采用真值、完整约束或普遍规划保证。作者必要§2–4/Table1–2、B/C4/C6；root必要Source/date/逐字PRE通过，实际两段写于LaPha后/Physics-informed前，root非writer已顺读两段、完整局部邻接及本末注并回对有效原证，actualPOST通过。独立max/非injective、Pearson非校准、真实反侧、历史state陈旧与全费用保留；未核全图/代码/复现。<!-- source-family:SF-2026-ARXIV-2603-09400 -->

- `SF-2026-ARXIV-2602-22546` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22546v1)，fixed when/learned how与returned guidance执行权限。2+2+2=6，具体owner差额深入；限制、反侧、完整费用与原分支回退近正文。root实际必要原源/owner PRE通过并授单段窄lease；作者正文/完整邻接/自身末注已顺读，root非作者实际正文/完整邻接/自身末注POST通过。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2601-05475` — Daily `2026-01-13`；[MaxCode exact-v1](https://arxiv.org/html/2601.05475v1) §2.1/2.3、§3及最大目标不如累计目标的反侧。只采用冻结generator、best-discounted状态与max-value目标；单路径到beam失配、真实执行及critic成本保留，测试不授开放correctness。未复现；root 必要源/当前owner写前通过，root实际新增正文/前后衔接及末注写后复核通过。

- Daily 2026-03-07：[Pri-TPG exact-v1](https://arxiv.org/pdf/2603.04852v1) §3、§4.1/4.3 Tables3/6与§5limitations。Table3同GPT5mini/iterative executor、1400 GT形式输入/600s，RAG72.64与RAG+TPG84.42、Hard22.95与40.98；只采用覆盖≠顺序的受限反证，不采一般推理普胜或真实视觉输入证明能力。K检索支持、多次calls与局部依赖≠全局深度保留；root准入/窄锁已核，作者实际写入，root实际原文/正文及邻接独立POST通过，未复现。

- AdaPlanBench（cumulative constraint ledger；Status: Experimental）: https://arxiv.org/abs/2606.05622

本章不把 hidden reasoning 当作 durable workflow state；第 81 章拥有持久执行和重试。ReAct/Tree of Thoughts 作为经验机制，结论不外推到所有模型和任务。

Primary-source 入口：

- ReAct: https://arxiv.org/abs/2210.03629
- Tree of Thoughts: https://arxiv.org/abs/2305.10601
- Chain-of-Thought prompting: https://arxiv.org/abs/2201.11903
- SPARK（uncertainty-triggered bounded branching；Status: Experimental）:
  https://arxiv.org/abs/2601.20209
- DeepPlanning（constraint-rich closed-world planning evaluation）:
  https://arxiv.org/abs/2601.18137
- INTENT（budget-constrained costly-tool planning；Status: Experimental）:
  https://arxiv.org/abs/2602.11541
- Calibrate-Then-Act（prior-calibrated cost-aware exploration；Status: Experimental）:
  https://arxiv.org/abs/2602.16699
- Search More, Think Less（dependency-aware parallel evidence acquisition；Status: Experimental）:
  https://arxiv.org/abs/2602.22675
- LongVideo-R1（hierarchical active-perception planning；Status: Experimental）:
  https://arxiv.org/abs/2602.20913
- TAPE（plan feasibility 与 execution conformance 分层；Status: Experimental）:
  https://arxiv.org/abs/2602.19633
- Subgoal-driven Long-Horizon Agents（verifiable milestones；Status: Experimental）:
  https://arxiv.org/abs/2603.19685
- Project2Task（project brief 到 task contract；Status: Experimental）:
  https://arxiv.org/abs/2608.05225

### Daily integration evidence trace

#### Source-specific exact-v1 Review notes

- SF-2026-ARXIV-2606-27806 — primary arXiv:2606.27806v1; exact-v1 URL=https://arxiv.org/html/2606.27806v1; Method=https://arxiv.org/html/2606.27806v1 — §Our approach: GILP.; LLM API ecosystem.; 4 Method: Grounded Iterative Language Planning; Evaluation=https://arxiv.org/html/2606.27806v1 — §5 Experiments; Setup.; Cost analysis.; Non-proof=https://arxiv.org/html/2606.27806v1 — §6 Discussion; 7 Limitations; 8 Conclusion。

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22948` — primary `arXiv:2606.22948v1`; Method=`arXiv:2606.22948v1 — §3 ENVS; §5.1 Experimental protocol; §Appendix C Evaluation pool construction`; Evaluation=`arXiv:2606.22948v1 — §5 Table 1; §Appendix C Evaluation pool construction`; non-proof=`arXiv:2606.22948v1 — §6 Conclusion`; OSWorld-Noisy 保留任务目标，评估可恢复干扰；不代表线上任意中断。

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-25274**：Primary `arXiv:2606.25274v1`；Method `https://arxiv.org/html/2606.25274v1 — §3 Problem Definition; 4 Method; 4.2 Candidate Expansion; 4.3 UC-Beam`；Evaluation `https://arxiv.org/html/2606.25274v1 — §5 Experiments; 5.1 Implemented Evidence; 6 Analysis`；未证明边界 `https://arxiv.org/html/2606.25274v1 — §7 Limitations`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。
- **SF-2026-ARXIV-2606-26463**：Primary `arXiv:2606.26463v1`；Method `https://arxiv.org/html/2606.26463v1 — §Variable-delay real-time RL; lightweight gate selects state-dependent planning budget`；Evaluation `https://arxiv.org/html/2606.26463v1 — §Pac-Man, Tetris, Snake, Speed Hex and Speed Go evaluation`；未证明边界 `https://arxiv.org/html/2606.26463v1 — §Game planners and timing model do not prove benefit under production tool latency or safety deadlines`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-14574:start -->
- `SF-2026-ARXIV-2606-14574` — Daily `2026-06-13`；primary `arXiv:2606.14574v1`；Books review `books-review:SF-2026-ARXIV-2606-14574`。

  **已吸收的语义增量：** Executable planning evaluator 必须让 symbolic world model 区分 immediate precondition failure、latent hazard 与 irreversible failure，并在 action commit 前运行 counterfactual foresight。
<!-- daily-books-trace:SF-2026-ARXIV-2606-14574:end -->


<!-- daily-books-trace:SF-2026-ARXIV-2606-20122:start -->
- `SF-2026-ARXIV-2606-20122` — Daily `2026-06-19`；primary `arXiv:2606.20122v1`；Books review `books-review:SF-2026-ARXIV-2606-20122`。

  **本轮已核采用边界：** `ScaffoldAgent: Utility-Guided Dynamic Outline Optimization for Open-Ended Deep Research`归属`AGENT-PLANNING`；保动态outline的局部结构/证据/utility及检索偏置与调用代价。撤去“planner已实现outline version、budget耗尽交独立verifier”的作者实现归因；原v1是T/utility停止后Reporter生成，NLI仅为citation-support utility输入。版本归属、预算后独立终验仅是需另行实现的工程要求，非本篇验证结果；旧Daily字段只作历史追溯，不证明正确或本窗日期。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20122:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20978:start -->
- `SF-2026-ARXIV-2606-20978` — Daily `2026-06-19`；primary `arXiv:2606.20978v1`；Books review `books-review:SF-2026-ARXIV-2606-20978`。

  **已吸收的语义增量：** `How Should Agents Read Demonstrations? Hierarchical Structure Beats Flat Action Logs` 路由到 `AGENT-PLANNING`：PbD pipeline 不把录制动作平铺给 agent，而先按命名 subgoal 建层级，再保持相同 action sequence 供 planner 消费；demonstration owner 保存 grouping，描述已精确时可回退无示例。代价是人工/自动分段错误。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20978:end -->

<!-- daily-books-trace:SF-2026-PARASON:start -->
- `SF-2026-PARASON` — Daily `2026-08-26`；primary `arXiv:2608.24658v1`；Books review `books-review:SF-2026-PARASON`。

  **已吸收的语义增量：** 新增两类 parallelism 的 merge/cancel/commit、budget ownership 与单路径共存边界。
<!-- daily-books-trace:SF-2026-PARASON:end -->

- `SF-2026-ARXIV-2512-24077` — Daily `2026-01-02`；[LoongFlow exact-v1](https://arxiv.org/html/2512.24077v1) §4.1.1/Algorithm1及§5.4。5分针对具体知识缺口深入受影响机制，采用parent-ID plan/summary反馈归属与fast-fail/full-evaluator分层；不计MAP-Elites/PES组合、Kaggle/科学奖牌，不称文本summary为causal事实。未运行公开代码或复现实验；root非作者已实际核必要原源、两段正文及前后衔接，写后通过。

- `SF-2026-ARXIV-2602-00276` — Daily `2026-02-04`；[L-ICL exact-v1](https://arxiv.org/html/2602.00276v1) §3–4/6。5分针对反馈粒度知识缺口深入受影响接口，只采用training oracle→first-failure函数/输入/正确输出→离线prompt与test无oracle分工。PTP只有spec而非实现，valid/success/optimal分开；Alg1 P0/batch与iterative prose、2k/5k/7k及89%/63%协议表述冲突不拼接为性能点，不授约束或终局保证。未复现实验；root必要原源/当前owner写前通过，root实际正文及前后交接写后通过，日级Gate通过。

- `SF-2026-ARXIV-2602-04248` — Daily `2026-02-06`；[Empirical-MCTS exact-v1](https://arxiv.org/html/2602.04248v1) §3–5/7。原2+2+2=6，具体策略/judge/context变化与MCTS统计绑定gap深入；BT/Borda/Normalized Dominance为相对比较，UCB选择不改写成softmax，Table2非全Pareto。prompt与bank联合变化不授memory单一因果；snapshot/invalidation为工程推导，未称原实现已验证。未运行代码/复现；jan01_v3实际必要原源/owner写前通过，root授窄锁；root实际新增正文/前后邻接及末注POST通过，日级Gate未验。

- `SF-2026-ARXIV-2601-08955` — Daily `2026-01-16`；[exact-v1](https://arxiv.org/html/2601.08955v1) §3.1/3.3.1–2、4.3–4.4及Limitations。6分对state-conditioned imagination horizon的具体知识缺口深入，采用teacher-forced expert/冻结WM的伪K→action/K warmup→联合A2C控制分支；likelihood减K罚是proxy，episode token非wallclock/费用/训练成本，未采用通用最优horizon或物理/OOD安全。root实际必要源/owner写前通过，新增两段、transition/Decomposition前后与末注实际非作者POST通过；未运行代码或复现实验。

- `SF-2026-ARXIV-2601-09097` — Daily `2026-01-16`；[exact-v1](https://arxiv.org/html/2601.09097v1) §3.1–3.4/4–6/Table2/Limitations与B/C/E必要片段。6分compiled-domain/每query参数接口具体gap深入；单例校验不授全域完备或无过拟合，建模遗漏、heldout/version与offline摊销成本相邻；sampling/enumeration消融不作单模块归因。root必要源/owner写前通过，root实际两段/前后与末注非作者POST通过，锁释放；未运行artifact或复现。

- `SF-2026-ARXIV-2601-09446` — Daily `2026-01-16`；[exact-v1](https://arxiv.org/html/2601.09446v1) predicate-first方法、LM arity repair、Table2及数据/限制。2+1+2=5，声明签名→translation→repair proposal→parser/solver具体接口gap深入；coverage自一致不授语义faithfulness，过滤人口和多pass prefill成本、反退/回退近正文。未运行代码或复现；root实际必要源/owner写前通过，root实际正文169/171、153–182前后及末注524非作者POST通过，窄锁释放，非日级验收。

- `SF-2026-ARXIV-2602-09375` — Daily `2026-02-12`；[LaPha exact-v1](https://arxiv.org/html/2602.09375v1) §2.1–2.4/3 Table2/A配置。2+2+2=6，具体owner差额深入：root/verified-success potential作value/search；几何非进度，聚合差分非真实stepcredit/一般policy-invariance；未核实现或复现。必要source独立通过、root实际owner写前通过；实际正文、邻接与末注经root非作者POST通过，窄锁释放；非日级Gate。

- `SF-2026-ARXIV-2602-10390` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.10390v1) §3–5 fixed-task-distribution与full-support混合分支；communicating/deterministic/fixed-length条件及调用反退保留，不采用一般epsilon最优/LLM regret保证。root必要源与实际owner PRE通过，具体差额受影响深入；实际正文/完整邻接与末注已经root非作者实际POST通过，窄锁释放，不授日级。未核代码或复现。

- `SF-2026-ARXIV-2602-16699` — Daily `2026-02-20`；[Calibrate-Then-Act exact-v1](https://arxiv.org/html/2602.16699v1) §3、§5 与必要 B/C 配置。2+1+2=5，环境 prior estimator/action selector 接口差额深入；全体检索质量非 query-specific 真值，synthetic unit-test 非任意代码 verifier，discount reward 非费用/SLO，accuracy 反退与校准成本近正文。不采用一般最优停止或无损收益。root 必要源/实际 owner PRE 通过；root非作者实际正文/完整邻接/自身末注 POST通过，窄锁释放；未运行 artifact 或复现。

- `SF-2026-ARXIV-2602-17622` — Daily `2026-02-21`；[What Makes a Good LLM Agent exact-v1](https://arxiv.org/html/2602.17622v1) §4.3–4.4、§5.1/Table6/§6.1。2+2+2=6，typed precondition变更后恢复pruned支持集差额深入；heuristic非sound/complete/授权、mean-best报告冲突/cumulative组件/tool差异、walkthrough与外部假证据/调用费用及宽搜索回退近正文。root必要原源/actualowner PRE授窄锁；作者实际正文/完整邻接/ownnote顺读，root非作者实际195、完整185–207/own548 POST通过，窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-22583` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22583v1) §3–4/必要控制，2+1+2=5；source频率与目标hint可执行性分账，模型/协议绑定、source反转、judge代理及试用/校准全费用近文。fresh非旧作者独核prepared原证与actual owner，root授该窄ownership；作者实际正文/完整邻接顺读，root非作者实际正文、完整邻接及自身末注POST通过，窄锁释放。未核代码/复现，非日级Gate。

- `SF-2026-ARXIV-2602-23242` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/pdf/2602.23242v1)必要pp2～7/§3–4.4，2+1+3=6；fresh非旧作者独核原PDF/actual owner与包26差额，phase-return/理想onpolicy与offpolicy分责深入。grain-of-truth/正prior/探索、τ/M/H/N条件、reflective oracle非部署与旧日志反侧近文；root授Ch79窄ownership，作者实际正文/完整邻接顺读，root非作者实际正文87、完整78–105邻接与自身末注560 POST通过，窄锁释放。未授全appendix证明或有限实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-23280` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23280v1)，2+1+2=5；当前作者非原packet作者必要原源/actual owner具体差额深入，root once准入通过并授窄锁。作者实际正文/完整邻接/自身末注已順读；final_audit非原作者必要原源/actual owner独核通过，root非写入者实际正文/完整邻接/自身末注POST通过，窄锁释放；未核实现/复现，非日级。

- 2026-01-28 来源遗漏补查，arXiv:2601.18595v1：必要 Source 复用本日具名独核，root 实际正文邻接与逐字 PRE 通过后授本段及自身末注窄锁；已写入，resume_20260128_audit 非作者实际正文、完整局部邻接及自身末注 POST 通过（Ch31 段分隔亦已独核），窄锁释放。采用范围、直接反侧与回退近正文保留；未核 artifact/复现。<!-- source-family:SF-2026-ARXIV-2601-18595 -->

- `SF-2026-ARXIV-2603-07915` — Daily `2026-03-11`补查；[Ares exact-v1](https://arxiv.org/html/2603.07915v1) 必要101–177/497–498/640–724/734–803/1070–1096，Table1/2仅正文必要对照。2+2+2=6，step-local effort标签与trajectory outcome/费用的具体差额深入，档位penalty非token总费、筛选/重试/功能等价与effect权限分离、反退/全费用/旧路径近文。review_mar11_continue实际Source/Ch79 owner逐字PRE通过，root授原85完整段后单段+本人注窄锁；作者实际60–110局部（74–100输出缺口已补）与Ch78/80交接已读；新增正文已写，review_mar11_continue非writer实际完整正文/邻接与本人注POST通过，root已释放窄锁，不授DAY、实现核验或复现。

- `SF-2026-ARXIV-2603-16673` — [v1](https://arxiv.org/html/2603.16673v1)III–V/Algorithm1/TablesI–IV与VI-A–D。仅冻结后端的编排与经验成本校准接口；角色/预算映射、抽象收益设定、评价单位/预算执行和全部费用边界保留，不采严格单调、hardbudget、精确显著性或物理安全，未核代码/复现。

- `SF-2026-ARXIV-2603-17233` — [Draft-and-Prune exact-v1](https://arxiv.org/html/2603.17233v1)必要§3、§4/T1–4/Eq1–3、§6–7与A12–15/A17接口。仅计划条件formalization→任务答案集合单元素筛选→保留路径投票的受限分责；保语义漏译/单路径与消融反退、过滤人口/全错与误票、等价重复、split与全费/timeout边界，不采faithfulness/通用可靠或完整执行保证；未核代码/复现。

- `SF-2026-ARXIV-2603-17831` — [exact-v1](https://arxiv.org/html/2603.17831v1)必要§3–7/Eq1–8/T1–5、A.1–2、C.1–3与D.2消费位置。仅goal召回、粗状态筛选与经验条目规则仲裁的有限接口；保occupancy非完整前置条件、belief/人工规则错误、task反退、不同模型环境及全费用。Memory-only不冒完全无SCF，不采精确learningcurve/唯一因果、动作硬阻断或真实安全。未核代码、完整统计附件或复现。

- `SF-2026-ARXIV-2603-24517` — [AVO exact-v1](https://arxiv.org/html/2603.24517v1)§2.1/§3–5。仅采用自由variation内循环与外层正确性/持久接受分责；保单谱系、supervisor、同suite选择与全搜索费用，B200/BF16局部因果/非因果差异不外推。不采全自主、同预算优势、kernel实现或生产保证；未核artifact/复现。

- `SF-2026-ARXIV-2603-26266`，[exact-v1](https://arxiv.org/html/2603.26266v1)§3–5/Eq1/T1–2/F2–3与failurecases；2+2+2=6。教程帧对derived action→planning/grounding参考分流，保旧baseline/50task选择、应用反退、annotation/执行总费用及prompt非guard；未核appendix全部prompt、视频或复现。

- `SF-2026-ARXIV-2603-29623` — Daily2026-04-02补04-01；[exact-v1](https://arxiv.org/html/2603.29623v1)IV-A–C/Alg1、V-B/D/E/TIV/VI，2+2+2=6，仅XML/LLM有限候选→真实trial/screen-Activity→snapshotrestore→有界BFS接口。保75reports/45apps、GPT4.1/MacM4/Android9/三run、100action/60min、filter/gesture漏失、7.96min68.44与20.45min87.51及全部试用/恢复费，不授外部副作用回滚、全支持或安全；未核代码/复现。

- `SF-2026-ARXIV-2604-09318` — Daily2026-04-14补Apr13，supp_apr14_author；[exact-v1](https://arxiv.org/html/2604.09318v1)§3.1–3.2/4.1/4.3/5.1–5.4/6.1–6.6，2+2+2=6具体target/采用边界深入；只generatedCIR/SIDdiagnostic与独立existentialgoal，不采arbitrarysource/fullsoundcomplete/统一接受recipe。保Alg1与Pattern5advisory接受口径、Pattern3deadlock叙述疑点、unknown spurious、9patterns/<250states/k≤3/d≤2/|D|≤3及未核artifact/生产规模；reader必要Source/逐字PRE及实际正文/完整邻接/本人注POST通过，作者仅同步此注并实读回。

- `SF-2026-ARXIV-2604-12126` — Daily2026-04-16补Apr15，supp_apr16_author；[exact-v1](https://arxiv.org/html/2604.12126v1)§4–6.2/Tables3–6/§8，2+2+2=6，失败trace entropy排序/原候选后缀重放具体差额深入。固定referenceplan、sim终态oracle不授真实effect rollback或新plan合成；sampling/重放/logit-only forward总费保留，不采普遍省费/可靠。reader R17必要Source/R15 date/R31逐字PRE与R34实际正文、完整邻接及本人注POST通过；作者同步本注并实际读回，未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-13609` — Daily2026-04-17补Apr16，supp_apr17_author；[exact-v1](https://arxiv.org/html/2604.13609v1)§3–7/AlgGH/Thm1/3/5/Cor6局部proof，2+2+2=6，宽prior/rewardrange/mentorfirst理论差额安全必要深入。保wμ>0/realreward≥0、L-K(E)机器常数、累计平方value缺口与较差时刻数界、mentor继承history安全、benignnovel/successor/不可计算；不采普通regret/有限近似或真实部署安全，未审全AppA/代码或复现。root R47必要Source/date/修后A32逐字PRE通过授两段＋本人注窄锁；作者实际写入并顺读完整邻接/本人注，root R51非writer实际正文/完整邻接/本人注POST通过，作者仅同步本注并实际读回，待root终读释放，不授DAY。

- SF-2026-ARXIV-2604-15001 — Daily2026-04-18补Apr17；[COEVO exact-v1](https://arxiv.org/html/2604.15001v1) §3–5/Eq1–9/Alg1/T1–3/§6，2+1+2=5。隔离searchpopulation存活门≠incumbent/finalcommit，testfraction非formal正确；组件混变、PPA分量反退/失败与完整searchbudget近文，不推翻旧合法接受规则。独立reader必要Source/root接纳/date有效，作者actual owner比较，A35逐字PRE通过并获指定窄lease，正文/本人注已保存，root实际正文/完整邻接/本人注POST通过，窄lease已释放；未核artifact/复现。

- `SF-2026-ARXIV-2604-17821` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17821v1)必要Source与本日SUP有效，原分5，具体接口差额必要深入。仅采用上述条件机制，支持/直接反侧与全费用近正文，不授一般无偏、真值、无损、安全或SLO。root实际owner/逐字PRE及保存正文、完整两侧与本人注POST均通过，窄lease释放；作者行政同步并实际读回；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-20601` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20601v1)A5必要机制/评价及直接反侧，2+1+2=5，A7具体owner差额深入。有限采用命题、失败退路与全费近正文，不授全主张/生产保证；非作者必要Source按A5 root/fresh具名结果有效复用，root实际现局部/逐字PRE通过并授单段与本注窄lease，作者已保存并顺读完整邻接；root非writer实际新正文/完整前后/本人注POST通过，窄lease释放，仅行政同步；未核代码/复现，不授DAY。

- `SF-2025-ARXIV-2504-20643` — Daily2025-05-01补Apr30；[DishCOVER exact-v1](https://arxiv.org/html/2504.20643v1)§4.1–4.5/§6.1–6.3/§8/AppendixB必要Source，2+2+2=6，proposal算子差额深入。只采两已存结构间编辑路径的候选接口；保parse/repair非语义、value与novelty人口/反退、共享摘要非独立真值与全部费用，不授烹饪安全/Science迁移或创造力保证；未核代码/复现。Newton§39实际Source/owner/逐字PRE通过，root授指定单段/marker/本人注；Godel已按稿保存，Newton§41非writer实际完整新增/两侧/本人注POST通过，root读回接纳并释放指定单段；仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2504-20628` — Daily2025-05-01补Apr30；[exact-v1](https://arxiv.org/html/2504.20628v1)Methods/GMM/FP/Alg1、Results/Discussion与current必要域，2+2+2=6，片段策略复用接口差额深入。仅采用近似程序→局部策略消费者及失效回退，保Eq2方向未闭不发布recipe、单程序非后验、30人/20规则地图/均匀先验与fallback未验证、全部费用，不授人脑因果/全局最优/开放Agent安全；未核代码、图像像素或复现。Newton§55实际Source/具体owner通过；root已授compiled-domain两段后/需求变化前指定窄位；Godel按逐字稿保存，Newton§62一次实际非writer完整新增/两侧/本人注POST通过，root已消费接纳并释放指定窄位；仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2504-20997` — Daily2025-05-01补Apr30；[exact-v1](https://arxiv.org/html/2504.20997v1)§4–7/A.1–A.2/B.1/C与current必要域由Newton§60实际核，2+2+2=6，显式epistemic state消费接口差额深入。仅假设/观察/状态更新分责；保stochastic RiverSwim/规模反退、缓存非stationary能力、更新遗忘/费用及协议数量差，不授真实posterior/全探索或行动安全；未核代码/全prompt/图像/复现。逐字PRE及完整邻接经Newton§60/67实际核/root指定窄位通过；Godel按稿保存，Newton§70一次非writer实际完整新增/两侧/本人注POST通过，root已实际消费接纳并释放指定窄位；仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2505-00416` — Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00416v1)§3–5/Tables1–7必要域及Figure2文字，2+1+2=5，联合前后action监督的历史支持/target可见性差额深入。Ohm§53必要事实/§61受限Source与唯一AGENT-PLANNING通过；保Eq2/模板未闭合、train/test格式、grounding反退/step分母及在线外部planner角色，异常硬件标签未修。未看截图/曲线像素、核数据/代码或复现；Ohm§66逐字PRE及root实际完整稿/邻接/末注核通过，root已授指定单段/marker/本人注窄位；作者按许可保存；Ohm§69一次非writer实际完整新增/两侧/本人注POST通过，root已实际完整消费接纳本项整合并释放指定窄位，不授DAY。

- `SF-2025-ARXIV-2505-00610` — Noether，Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00610v1)§1–4/Table1/图注必要，2+1+2=5。Ohm71日证、95有限会议角色/必要Source通过；只取posthoc query→typed树证据→解释consumer差额，保26类型/有限树、GPT4/4o冲突、@1/@3未闭及全费。不采全形式验证/真实plan/用户信任保证，未核底层树/620原答/实现或复现；root已实际读Ohm111稿/当前完整邻接与本人注并授指定单段/本人注；作者已实际保存并完整self-read，Ohm114实际完整新增/两侧/本人注非writerPOST通过，root已实际消费接纳并释放该指定窄位；非日级DAY。

- `SF-2025-ARXIV-2505-00490` — Noether，Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00490v1)§3–7/A–D/E.2–3必要，Ohm129日证/current、153必要Source/2+1+2=5/唯一Ch79小差额通过。仅已知任务顺序内teach未来覆盖摊销与query的plan-cost value；保固定离散偏好/相似性前提、rho/teaching/belief分责、非全POMDP/metric或实际安全保证、相似度/算法描述未闭、假定费用/真实GEM预训及实机计数分母。Writer未看图像素/E.1/E.4/F/G全统计、核solver/代码或复现，reader额外E域不冒已读。root已实读逐字稿/完整邻接并授本精确一段/本人注，作者已按稿保存并完整self-read；Ohm159已实际完整新增/两侧/本人注非writer POST通过，按root一次POST即生效授权，本指定窄位生效释放。本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2506-23485` — Godel，Daily2025-07-02补Jul1；[exact-v1](https://arxiv.org/html/2506.23485v1)§3–5/Tables1–3、6.1–6.4/T4–5、7/E1必要，2+1+2=5。仅经验三粒度/匹配后消费层级/阶段反馈；保人工纠正非已验成功、目标item共享/模拟评价、novel人口/消融反侧与全费，不采真实满意度、多轮用户已验或无开销。未核全附件/像素/实现/复现，来源绑定及退路为工程推断；root已协调指定单段/本人注；Newton§94真实非writer新增/完整两侧/本人注POST通过，已生效并释放指定窄位。

- `SF-2025-ARXIV-2507-06466` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.06466v1)partial原件§3、§4必要协议/反侧、5.1/Table1/5.2/6实际必要，2+2+2=6。只采novelty admission/近邻replacement/对手fitness身份，不采攻击配方/未知安全、维数无限或全局最优；保统计/benign有限与全费，未核全附录、sandbox/代码/复现，binding/退路为项目推导。Newton72必要安全Source/6分与最新逐字PRE通过；root已协调本指定单段/独立marker/本人注，已按稿真实保存，Newton77一次实际完整新增/完整直接两侧/本人注非writer POST通过，已生效释放本精确位；不代整日DAY。

- `SF-2025-ARXIV-2507-06529` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.06529v1)§3–6/AppendixB/D必要，2+2+2=6。只采real-observation/surrogate-rollout/learned-query双环，保return/编码未闭、ROI/全域posterior条件、baseacquisition保证不可转移与全部训练费；不采current后版matched-budget或通用regret/最优/安全。未看曲线/核代码/复现，身份/回退为项目推导；必要Source/逐字PRE已Newton97通过，root已协调本指定一自然段/独立marker/本人注；已按批准稿真实保存，本人已完整顺读新增/完整直接两侧/本人注，限定两层diff-check通过；Newton101已实际完整新增/完整直接两侧/本人注非writer POST通过，按已协调规则生效并释放指定窄位；本注只同步既成事实，不代整日DAY。

- `SF-2025-ARXIV-2508-21314` — Godel，Daily2025-09-02补Sep01；[exact-v1](https://arxiv.org/html/2508.21314v1)II-B/III–VII及A末必要，2+1+2=5。仅固定behavior-induced代理MDP与递归state非充分belief/收敛非最优，保有限表格/phi/访问/步长/极限分布、toy与全部费，不认证全proof/神经Q或LLM效果。consumer版本/退路为项目推导，未看像素/核代码或复现；Newton56必要Source/具体owner与本逐字PRE通过，root已协调本指定一自然段/独立marker/本人注；已按稿实际保存，Newton58一次真实完整新增/完整直接两侧/本人注POST通过，本指定窄位生效释放；不预整日DAY。

- `SF-2026-ARXIV-2605-15334` — Daily2026-05-19补May18；exact-v1§2–4/Eq1–3/T1–3/4.4/C/D/E/G/H/I必要、R71独核，2+2+2=6。保prompt prior/visible curriculum而非hard复杂度最优、8/15输入权限与反退/有限overfit、外部MM工具/不同配置/全费；未核实现/像素/复现。

- `SF-2025-ARXIV-2509-03581` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.03581v1) §3–6/AppendixC/D.2，2+2+2=6，具体plan更新选择/训练→parser消费接口深入。保概念目标与主训练撤shaping差异、额外tokens/prompt/后期平台、human20-vs-auto100、全部训练/调用费用及游戏暂停条件；不授最优频率、内部推理/性能/安全保证。未核代码/图像素或复现；Newton5/7实际Source/具体owner/逐字PRE通过，root已协调Runtime完整触发段后/两failure-channel前本唯一一段/marker/本人注；已按稿实际保存，Newton12一次实际完整新增/完整直接两侧/本人注非writer POST通过，按已协调规则本指定窄位生效释放；不代整日DAY。

- `SF-2025-ARXIV-2509-02458` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.02458v1) §3–8/Eq1–10/Table1–3必要，2+2+2=6，仅预测return目标prompt与conditionalpolicy的有限分责。保GT/部署权限、marginal非joint/量化边界、EAS非hardmask、buffer并发未核、basicCTR退/长context费用和全费，不采准确插值/通用最优或生产SLO；未看图像/源码/trace/复现。Ohm§90必要Source/评分/具体gap/逐字PRE通过，root已协调本指定一自然段/独立marker/本人末注；已按批准稿真实保存，Ohm§99一次真实非writer完整新增/完整直接两侧/本人注POST通过，按root既协调本指定窄位即时生效释放；不预整日DAY。

- `SF-2025-ARXIV-2509-03918` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.03918v1)作者51/Newton85实际Sx3/4/5、式1–13/Alg1/T1–4及图注、A1.SSx4 summary文字，2+1+2=5。仅部分策略共享→列级retrieval/summary消费；保段落比例/索引与summary未闭、同源judge/预算联变、尺寸/权重反退、local时间与式13缺项/全费，不授事实纠错、最优或渐近加速。未看图内完整模板/像素、核代码/原数据或复现；作者当前完整两侧已读，Newton93逐字PRE通过，root已协调本指定精确位；本批准一自然段/独立marker/本人注已真实保存，Newton97已实际完整新增/直接完整两侧/本人注非writer POST通过，指定窄位已生效释放；不代表本日DAY。

- `SF-2025-ARXIV-2509-03244` — Boyle，Daily2025-09-05补Sep4；root分担[exact-v1](https://arxiv.org/html/2509.03244v1)必要S3–S6/A/C/D/T1–7与直接反侧已实际非请求者核，2+1+2=5。只固定条件预测器消费真实评估集/偏好→acquisition→真实query接口；保GP先验/维度/归一化、预付140h与querytime排除项、局部反退和UHVI测度未闭，不授全率/全局最优/安全。未核像素/实现/复现；root52实际原PRE/当前完整两侧通过并授本位，Boyle依稿真实保存并完整self-read；root54已一次真实非writer完整新增/两侧/本人注及限定两层检查POST通过，本精确位即时生效释放。仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2509-03348` — Bernoulli继任Boyle，Daily2025-09-05补Sep4；exact-v1 S2–6/Eq1–13/Alg1–2/T1–6/B必要已读，2+2+2=6。仅真实prefix/随机cut后缀训练→最终属性匹配→inverseconsumer，保原算法口径、非hard可达/ER/validity、D4RL反退及完整训练/执行费；不授完整recipe/线上通用SLO，未看像素/核code/日志或复现。root78实际必要Source/Ch79gap/94.1原PRE与本精确位通过，原一段/独立marker/本人注已真实保存，root80已实际完整新增/完整两侧/本人注nonwriter POST通过、生效释放。仅同步既成事实，不第三读机制/原证，不授DAY。

- SF-2025-ARXIV-2509-07680 — Bernoulli，Daily2025-09-11补Sep10；exact-v1 S3–6/T1–5/as1_S1–3/S5及critic完整preamble必要域，2+1+2=5。55/root80有效最小层复用，59只补正式采用必要差额；模块子集生成/真实返回续写与全文trace选择分责，保critic无视频/强制bestguess、不同预算与全部费用。未读全部critic示例/视频像素/代码或复现。唯一Ch79具体gap与59.1原稿已root82实际必要独核/正式五分/逐字PRE通过并新授Pruning完整后/CCEM首段前一段，现按批准稿真实保存，root87已一次真实非writer完整正文/完整直接两侧/本人注及限定diff POST通过，第12新增实际整合生效、指定窄位释放；本注仅同步已发生事实，不授DAY。

- `SF-2026-ARXIV-2605-24900` — Daily2026-05-27补May26，exact-v1§3.1–3.3/4.1–4.4/6，root R44有限Source，2+2+2=6；opportunity参考窗/动作/时机分测gap深入，保future-aware annotator/组内PRI/FTR反侧/非独立checkpoint与全费。未核代码/复现。root授本指定一自然段＋本人注窄位，作者实际保存并完整读回新增/直接两侧，root R52实际完整新增/完整直接两侧/本人注唯一POST已通过，指定窄位生效并释放；仅同步既成时态，不预日级验收。

- `SF-2026-ARXIV-2605-29927` — Daily2026-05-30补May29；exact-v1必要Source/当前owner/A58原PRE由唯一reader R104实际通过，首次1+2+2=5；只表示×consumer与重复试验分母，保内容/粒度共变、Hard筛选人口、AR×STC=SR、CI非差异显著、Easy反退与全费。root协调授22583后/直接typedcommitment前本原单段+本人注，作者实际保存；唯一reader R106已实际读完整新增/直接两侧/本人注POST通过并释放，未核实现/复现，不预DAY。

- `SF-2026-ARXIV-2605-29268` — Daily2026-05-30补May29；精确Mayv1必要Source由唯一reader R96完成，作者A65实际消费，2+2+2=6；当前AGENT-PLANNING与原逐字PRE经R109通过，root仅协调授Trial完整末段后/Replanning前原一段+本人注。仅跨独立轨迹外层调用分配，保非平稳/Random同池/无regret继承、能力与全费限定，未核实现/复现；作者已真实保存，唯一reader R115已实际读完整新增/直接两侧/本人注POST通过并释放，不预DAY。
- `SF-2026-ARXIV-2610-25300` — Daily2026-10-21/Oct20；C09必要exact-v1 Source/actual owner/完整PRE已由core B-R45原样通过，依root既授精确窄位保存原单段/唯一marker。保受限人口、直接反侧与全部费用，不授一般正确或执行安全；未核实现/复现。作者新增/完整两侧/本注已实际自读，core B-R47唯一actualPOST通过，窄位生效释放；本注仅行政同步不第三读，不授DAY。

- `SF-2025-ARXIV-2509-10054` — Carson，Daily2025-09-16补Sep15BJT；root首最小域、本人REPAIR17不同角色采用及同exact-v1 §4/T1–3必要评价续读，2+1+2=5。仅semantic goal差额驱动局部plan重做/删节点/再分解，保六档非truth、judge共错、消融/费用不匹配及终止/边版本未闭，不采普遍无幻觉/净降本/完整prompt或实现复现；Zeno36必要采用及原三项PRE通过，root本轮fresh授本精确位，作者实际保存原三项，Zeno43唯一完整nonwriter actualPOST通过，I4生效/位释放，未DAY。

- `SF-2025-ARXIV-2510-01346` — Hilbert，Daily2025-10-04补Oct03；Aristotle exact-v1旧§2.1/2.2有效必要/独核分层直接采用，仅补§1/§3.1总设置/§3.2及AppendixB LeanInteraction，2+2+2=6。仅共享goal状态身份/已证与未证lemma反馈及完整file kernel-axiom验收gap；保aesop全局state/history、人工初始formalization、预算耗尽非反证及全部搜索/核验/RL/TTT费，不授金牌因果、全MCGS配方/完备性或自然语言忠实。原HTML partial只授完整局部，未读几何/分题证明/其余附件、核外部代码或复现；PRE/POST仅据唯一reader实际结果。

- `SF-2025-ARXIV-2510-01427` — Hilbert，Daily2025-10-04补Oct03；Falconer exact-v1必要由Lagrange R123互斥首备、作者另一角色实际采用，2+2+2=6。仅planner/teacher→任务适配label/span语义executor与批量执行/整链摊销gap；保单/batch记法未闭、双尾非无偏5%、filter召回子事件、teacher一致非truth、局部反退/旧任务未全验和全部制备/筛样/训练/执行费，不授90%/20x、完整API/可靠事实或任意DeepResearch。未核C/D完整任务/图曲线、外部Cuckoo实现/权重或复现；PRE/POST仅据唯一reader真实结果。

- `SF-2025-ARXIV-2510-01472` — Hilbert，Daily2025-10-04补Oct03；PEL-NAS原2+1+2=5，Lagrange R197互斥首次exact-v1必要由作者另一角色采用，不第二Methods。只固定结构niche/父代提案人口与proxy-KB/硬件评价分责gap；保占位非覆盖、相关非极值、Alg1 dominatedchild中途存档反例/末NDS非追溯修复、ViT预测quality/F菜单与HV配置未闭及所有离线/LLM/候选/profile费。不采完整recipe、真实Pareto完备/净分钟或全局最优，未核像素/code/API搜索/硬件复现，不借后版LLM-NAS，PRE/POST只据唯一reader真实层。

- `SF-2026-ARXIV-2610-32181` — Daily2026-10-27，DIVA exact-v1 §3–5/C1/C2/F2必要，2+2+2=6，仅LLM一次提numericmodel→外部VOI/stop的consumer差额。保finiteclosedchecks/条件分解、myopic与model内DP、U乐观非coherentBayes/长episode过采、reference最终动作与首步不同、regret不含elicitation及全费；不采真实领域oracle/业务建议、完整E2E自主或净性能保证，未核代码/复现；实际独核/POST见本日REVIEW。

- `SF-2025-ARXIV-2510-07772` — Aquinas，Daily2025-10-11补Oct10；exact-v1 §2–5必要，HTTP200/87547B。2+1+2=5，仅constraint-graph bags/共享边界与完整目标消费gap深入；保PaS/CSP译义、frame/例子不完备、最小treewidth/自动转换未证、预给SAT/table映射与best-of/不同人口及全部费用，不采普遍全局成功/最小复杂度或净速。未核全部图像素/代码/运行复现；PRE/SAVE/完整自读/solePOST仅本日canonical真实层。

- `SF-2025-ARXIV-2510-08517` — Aquinas，Daily2025-10-11补Oct10；Godel R127 exact-v1 §3–6/式1/T1/A/B1–3/C1–2/D3首次必要完整消费，HTML202819B；writer重复下载同字节但未第二Methods。2+2+2=6，仅受控前缀编辑/固定answerer经验标签→独立停止policy及已知label理由监督分责差额；保阈值突变非最优/标签非信息充分、人口/分割未闭与direct/probe反向、RL更长和全部费，不采clinical可靠/faithful理由/全局VOI或净省费。未核全部造对话prompt/曲线/外部数据代码或复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2025-ARXIV-2510-11892` — Herschel，Daily2025-10-16补Oct15；消费Cicero R17 exact-v1 §3.1–3.4/4.2/Alg1/5.2–5.4首次必要，2+2+2=6，仅教程同时条件化simulate/reward、候选排序后首action真观测差额深入。保二选一next-state/教程judge/真实成功三协议、oracle非retrieval、horizon3后减益与全部教程/候选/rerank费，不授无界可靠rollout。未第二Methods/代码/复现；PRE/SAVE/fullselfread/solePOST只本日canonical实际层。

- SF-2025-ARXIV-2510-17109 — Socrates，Daily2025-10-22补Oct21；A19 exact-v1 §2/3/Limitations/B.1/B.3及R38支持复用，planner I/O/VF→依赖执行/有限重试深入。保Python只验predicate/NL同源、FP/FN反侧、预算与样本口径及全费，不采全可靠/授权/安全；未核实现/复现，整体PRE/SAVE/全自读/solePOST按本日真实层。

- SF-2025-ARXIV-2510-25240，7分，Daily2025-10-31补Oct30；exactv1§3–6/A1–3/配置/R23必要复用，仅utility定义targetdensity→proposal→真实query接口。保RKHS/优化误差、rPL独立flip<.5、函数强凸非NN参数强凸、实用去importance异目标和stability反侧/全费用；模拟蛋白不授湿实验/AI4Science采用，未核全部证明/实现/复现。R67全文PRE/root窄位后实际SAVE，自读/POST据本日实际层，Draft。

- SF-2025-ARXIV-2510-25223，6分，Daily2025-10-31补Oct30；exactv1§3–5/R69必要复用，仅idea→feature两层credit/增量reward→UCB选择差额。保Eq10搜索与末测未隔离、nonstationary/零访问未闭、16h预算、分项反退与全费用，不授完整recipe/通用bandit界/独立泛化或净速；未核像素/代码/部署/复现。全文PRE/root/SAVE/自读/solePOST据本日真实层，Draft。

- `SF-2026-ARXIV-2611-02395` — Daily2026-11-04（Nov03BJT）；[Solver-Like Behavior exact-v1](https://arxiv.org/html/2611.02395v1)，2+2+2=6，设计反证受影响域深入。作者首次必要与实际owner详本日RESEARCH E58：§3–6全采用机制/主结果/直接干预与限制、A设置/费用、C/D模型/prompt、E判分可靠性/placeholder反侧；未全F/G、代码或复现。仅值盲生成/运行时绑定与trace—程序继承—输出分账，不授占位符完整性/语义完备；partialfix有合理编译条件、少SLB非总trace/费用少，Qwen完整reasoning增加及单次生成/判分筛后人口近源保留。root实际参数化artifact两段与地图复用完整两肩后授原稿，作者实际SAVE并完整新增/两肩/本人注自读，actualPOST待root，不预I/DAY。

- `SF-2026-ARXIV-2606-25197` — Daily2026-06-26补Jun25；[exact-v1](https://arxiv.org/html/2606.25197v1)§2–4/6.2/A1–2/B2/D3/E必要，原2+1+2=5/hiddenconsumer梯度权限gap深入。只candidatehidden→utilityhead及policygradient-v-supervisedbackbone分责；Eq3/5一般p_w充分性按明确z=(w,u)反例隔离，不采整理论/hidden已充分。保localincrement偏差、有限pool/训练target、EI对照非同head充分性因果、HPOmetatrain/seed与全部预付/在线费，不展开科学应用、不授净速或全局停止。未核实现/像素/复现；root R76理论边界与R78完整PRE后窄SAVE，source_b唯一actualPOST以后到记录为准。

- `SF-2026-ARXIV-2611-04073` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04073v1)，3+2+2=7；sole S84 exactv1 OSWorld必要反证深入/S85实际gap完整PRE；仅tutorial条件正确future非可靠selection，保固定候选/同family zerojudge/H≤3、no-tutorial正反侧/clone-live非零/LLM错误归因非唯一因果及全费，不引ScienceBoard/不授无WM收益或等价；作者亲读实际完整双肩接受窄SAVE/fullselfread，sole实际POST只据本日后到，不预I/DAY；未核实现/复现。

- `SF-2025-ARXIV-2511-06142` — Daily2025-11-12补Nov11；MALinZero exact-v1 same sole R217首次必要/直接反侧由writer完整消费，2+2+2=6，仅joint动作n-hot线性代理→动态候选搜索gap深入。保2×2对角回报交叉差2非加性、残差权MDS偏置.125、Alg1与累计外积/回报定义未闭、A2 inverse norm方向/额外范数条件错误；正控未找到简化F本身反例，不宣全部Ψ必非次模。中心regret/1−1/e/完整O(nd)保证不采；三seedSMAC、小环境非线性CI重叠、A6000或A100配卡/precision未齐与全部model/reanalysis/θ,V/候选费保。未全A1/C/D/图像素/代码或复现，原PRE/授权SAVE/fullselfread/solePOST只本日canonical后到。

- `SF-2025-ARXIV-2511-10264` — Daily2025-11-15补Nov14；R112准入/联合日证复用，writer exact-v1 LimitedHorizonUpdate/Algorithm1/完整EmpiricalEvaluation/Appendix A-B文字必要，2+1+2=5，仅离线search同时生成训练state/terminal-bootstrap标签与graph-v-DNN差额深入。保非负/终端/空frontier前提、非admissible/非严格同分布、Rubik只sampling胜full和horizon/batch反侧、图/制标/训练/末端search全费；RAM不擅改VRAM，不采LLM倍率/收敛最优/净SLO。未核完整图像素/源码或复现；PRE/窄SAVE/fullselfread/same sole实际POST只本日后到事实，不预签。

- `SF-2025-ARXIV-2511-13663` — Popper，Daily2025-11-19补Nov18BJT；SAIL exact-v1 S2–4/S5.1–4/T1/A3，2+2+2=6，候选cost-v-global proof、形式正确性域深入。保有限采样非soundness/Thm4.1不保证存在下降、false fallback、非线性人工检查与GELU所印单调端点反例，未断言实际checker误接纳。只完整受限生成/证明/精度消费者，不采具体错误GELU证书或通用收敛；未核全部像素/代码/NN复现，PRE/SAVE/fullselfread/sole实际POST仅本日canonical后到事实。

- `SF-2025-ARXIV-2511-20090` — Daily2025-11-27补Nov26，exact-v1PDF p2–6/§3–6.3/Alg1/T2–3及p6全像素必要，2+1+2=5；只源码branch×history恢复-v-随机启发式预算gap深入，保fault候选不封support、score/freshness伪码未闭、波形oracle不暴露/无effectbug、软budget/基线/时长表文反侧与全费。不授spec正确/完备或硬资源界，未核代码/EDA复现；PRE/实际POST仅本日后到。

- `SF-2025-ARXIV-2511-20471` — Daily2025-11-27补Nov26，exact-v1 §3–6/T1–3/A1/A2/C.2/D必要，2+1+2=5，仅跨域组件-v-rulemutation支持/原约束接受gap深入。保prompt非已验embedding实现、OR高creative接受漏洞、score/repeats协议未闭、E退步/异模型budget与全费；不采超GPT5/阶乘净速/真实可行或通用创造性，未核code/像素/复现；完整PRE/实际POST只本日后到。

- `SF-2026-ARXIV-2607-06501` — Daily2026-07-09补Jul08；[exact-v1](https://arxiv.org/html/2607.06501v1) III–VII及A.III-B必要，2+2+2=6，仅hypothesis身份/验证配置/action编译差额深入。保乐观失败分支遗漏、unknown有限惩罚非hardgate、无condition直接真/goal可选、同源验证与可靠技能/人工复位前提及全费；非校准Bayes/真实物理安全，未机器人/源码复现。真实PRE/SAVE/sole实际POST见本日canonical。
- `SF-2025-ARXIV-2511-20099` — Daily2025-11-27补Nov26，消费sole R52 exact-v1方法/实验/CRUX-GRPO/T1–6必要，2+1+2=5，仅需求→三字段中介→codeconsumer与reference序列兼容性分责gap深入。保gold可见/非唯一意图、165k/4A100/precisionND、checkpoint选择与高k/删原描述反退、全制备/生成/验证费；不采pass@k打印式、完整等价或无KL通用保证，未核代码/EDA/复现；完整PRE/实际POST依本日后到。
- `SF-2025-ARXIV-2511-20333` — Daily2025-11-27补Nov26，消费sole R61 exact-v1§2–4/T2–10/7.5/7.8–11/8.6–8必要，2+2+2=6，仅依赖闭包可导入blocks→真实训练日志/读出→周期生成器适配gap深入。保schema-vfunction/MD5非新颖、7.10预测目标不合/整体相关掩负分项、长训格式/短训结构反退及全费；不采完整recipe/安全earlystop/持续单调或普遍省费，未核code/训练复现；完整PRE/实际POST依本日后到。
- `SF-2025-ARXIV-2511-19830` — Daily2025-11-27补Nov26，消费sole R100 exact-v1§2–5/A–E必要，2+2+2=6，仅逻辑近似候选筛-vphysical强modelproxy分配两层准入gap深入。保Alg候选口径/能力嵌套反例与实际强错、judge漏验/36query支持/优化占费及反退，不采等价/单调/最优或免费质量，未核像素/code/实跑；PRE/实际POST依后到。

- `SF-2025-ARXIV-2511-20993` — Daily2025-11-28补Nov27，2+2+2=6；R38 exact-v1 §4–5/A1/2/4/5必要，仅AND/OR plan→policy与postcondition反馈/重置计奖gap深入。保DeepSeek671B offline/三Qwen角色3×3、Crafter1M-v5M、首次+.2非potential保证、selected-plan率/OR归因与全费；未核实现复现，不授真因果图/最优策略。
- `SF-2025-ARXIV-2511-20086` — Daily2025-11-27补Nov26，exact-v1§2–3/T1–3/Limitations/A1必要，2+1+2=5，仅每option条件支持理由→同model全理由仲裁gap深入。保错误理由/非独立、微差ztest配对/多重问题、两阶段-vsinglepass/原表文字冲突、分项反退/1024context与全费；不采普遍显著/全事实覆盖或净速度，未核图像素/code/复现；PRE/实际POST依后到。

- `SF-2026-ARXIV-2607-08335` — 2026-07-11 omission supplement / 2607.08335v1：R47标准必要；固定design marginal-score制备-vpolicy消费解耦，保likelihood/可微/support、bias floor和全费；仅generic planning/estimator，不引入Science应用。

- `SF-2025-ARXIV-2512-03176` — Daily2025-12-05补Dec04；exact-v1 §3–6/Algorithm1–3/T1–4/A4–7必要，2+2+2=6，训练划分/TTFR具体冲突域深入。仅可见plan前缀→外部反馈/重采消费接口；保失败history fallback、模型judge非真人、共享训练划分未闭与全费，不采普遍+6%、真实60%时延或无污染OOD，未核实现/复现。PRE/SAVE/POST据本日本轮canonical真实后到层。

- `SF-2025-ARXIV-2512-00466` — Daily2025-12-03补Dec02；exact-v1机制/Setup/T1–3，2+1+2=5/sole R22，subproblem模式与顺序context具体gap深入。保Eq5索引/Eq7非marginalization、八采样pass1非训练seed、τ.9质量退/训练与response全费；未核实现复现，不授通用最优路由，PRE/SAVE/POST以后到实际记录。

- SF-2025-ARXIV-2511-23136 — Daily2025-12-02补Dec1；2+1+2=5，R54必要标准/R184当前中心gap，§137仅多链核验/合并DAG→乘积NoisyOR启发式消费者深入。保共享祖先相关/AND-OR资格与未校准Wi、24点专用verifier/全失败分支费，不采概率保证或13.6x普遍净速；未核像素代码复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-22651 — Daily2025-12-02补Dec1；2+2+2=6，§55/R88必要通用标准/R196实际gap，§146仅策略/实现轮内纠错-v-跨轮high-low-recent含invalid档案与reset影响域深入。保gate非新发明/编译支持和有限容差、代码proxy非BO/价格工资估算及所有失败/GPU费，不采科学发现/已交付kernel/净省保证；未核像素代码实跑复现。PRE/SAVE/POST据实际。
- `SF-2026-ARXIV-2607-11307` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §2–5/7/A2–3/A1.6标准必要与same-trace单接口恢复-v错误归因差额深入。保NL tuple非typed runtime、D/F/P重跑下游/非唯一因果、rubric fallback非通过、Lean-v语义judge与Qwen反侧、模型预算/parallel混杂及全部搜索验证费；不授通用D瓶颈/原proof正确或生产保证。未核代码/复现；实际PRE/SAVE/selfread/sole POST以后到本日canonical计。

- `SF-2025-ARXIV-2512-05542` — Daily2025-12-09补Dec08；exact-v1§3/Alg1–2/4/T1/5/A.2–3标准充分，R23独核分表有效层复用，2+2+2=6；仅跨model head持久化/CDF/生成-v-selected预算gap深入。保n-M+1/低n反退、校准语料权限、串行/驻留/全部候选费及未测runtime，不采任意suite/单BoN永不追上/净SLO；未核代码复现，完整PRE已通过，真实SAVE/自读/POST据后到事实。

- `SF-2025-ARXIV-2512-05403` — Daily2025-12-09补Dec08；2+2+2=6，消费soleR66 exact-v1 §3–4/T1–5及方向纠错B2/Alg1充分层；仅文献expert合并与variance→探索分配差额深入。保低variance高ε、经验Q、不同NAS预算/accuracy反退/绘图非CI与全费，不采精确神经Q实现或收敛；未全源码/复现，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-05336` — Daily2025-12-09补Dec08；2+1+2=5，消费soleR60 exact-v1标准充分层；仅gold辅助检索树筛选/短轨迹与loss mask消费者差额深入。保同teacher/gold权限、6852筛后人口/epoch不等费/OOD与EM反退；未全搜索附件/复现，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-08300` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/soleR73复用；仅逐step九策略smallleader/联合反馈gap深入。保0.7/0.3非freeze、detector/credit、780/222与全费，不采无偏或小替大；未核实现/复现。

- `SF-2025-ARXIV-2512-08601` — Daily2025-12-11补Dec10，2+1+3=6，必要原件/soleR65复用；仅state quotient/投影固定点/采样费用分责gap深入。保有限deterministic/convex收缩/gamma-cover预算，不采神经DQL/统一多项式保证；未核代码/复现。

- `SF-2025-ARXIV-2512-08476` — Daily2025-12-11补Dec10，2+1+2=5，必要原件/soleR73复用；仅quanttrace+visual failure→proposal→profile gap深入。保280DSE/人工/GA预算/ROS冲突与全费，不授硬件或驾驶安全；未核代码/硬件/复现。

- `SF-2025-ARXIV-2512-08609` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/soleR63复用；仅正负经验双track/elite gap深入。保CKV两轮非truth、1000eval非总费、TSP20/ORtools反侧，不授globalopt/因果；未核实现/复现。

- `SF-2025-ARXIV-2512-11393` — Daily2025-12-16补Dec15；sole R32 exact-v1 PDF4–9页§3.2–5必要实际核复用，2+1+2=5，仅视频片段assignment的coverage-v-makespan与空间/对象/recipe分责gap深入。保80HD+20EPIC/1FPS/Gemini2.5Pro、Qwen失败输出人口、CVR60子集/HEFT特权、空间提示反退/真实移动未计与全费；不采真实多人安全可执行/完整任务净速，HTML截断不冒全稿，未核实现复现。PRE/SAVE/actualPOST依本日实际记录。

- `SF-2025-ARXIV-2512-13857` — Daily2025-12-18补Dec17；2+2+2=6，same sole R49标准必要，writer实际owner/search全链，仅multi-alternative DAG/path与memoized执行身份gap深入。保条件评价非因果、组合指数/状态与副作用、NASBenchSuiteZero384架构/FP16/约.15–.16相关非真实NAS/Agent收益及全费；不采一般单调/免费搜索，未核源码/复现。完整PRE/SAVE/selfread/actualPOST依本日事实。

- `SF-2025-ARXIV-2512-12706` — Daily2025-12-17补Dec16，2+2+2=6；R46/R228 exact-v1§3.1/3.3–7/Alg1/4.1–4/T1–2必要标准与mapping/state反侧复用，仅ASTdiff新anchorcoverage-v顺序predicate/j两反馈时钟gap深入。保Overcooked21/100k步-h300、Minecraft20/1M-h500/SB3-MLP/原子展开、Alg1无M/ICM实际countbonus、success/coverage非功能oracle/轨迹更长与全费；不采未闭currentstagegate/探索稳定/完整Markov/真实无bug，未运行游戏/源码复现，PRE/SAVE/fullselfread/solePOST依实际。

- SF-2025-ARXIV-2512-13102（Experimental）：[exact-v1](https://arxiv.org/html/2512.13102v1) §3.1–3.3/4.1–4.3/5.1–5.3/T1–2/6.1–6.2及A两完整Alg必要。仅采guide问题→teacher回答→student下游有标签结果的偏好producer与历史/预算分责；保teacher可解/student难筛后人口、assessment多信息、同D训练后评价未给heldout、Pass@k/turn接口未闭与coding局部.47反侧，不采普遍自学习/因果提问优势或few-turn净省。R316标准层复用，仅采用接口gap深入；所有分叉/造数/训练与独立回归费保，未核全prompt/代码或复现。

- `SF-2025-ARXIV-2508-00344` — Daily2025-08-05，PilotRL exact-v1；6分，标准必要§PilotRL/Experimental Setup/Tables2–5及hardware，因共享参数三stage顺序的明确owner差额有限加深。只采用consumer→planner→joint训练分工与教师/环境/judge共源边界，不采闭源同参数、普适最优或真实环境安全；32H20/4epochs不等全预算配平，端到端token/latency/precision/重复seed为Not Disclosed；未核实现或复现。实际PRE/写后核验见本日_sources/REVIEW_20261115.md，不由本注预签。

- `SF-2025-ARXIV-2508-00255` — Daily2025-08-05，AbsCon exact-v1 III/V.B–G；5分标准必要，仅跨候选partial graph→约束具体化gap深入。保freq非真值、union支持/标签merge、CLEVR定义性相关与更多候选反退；未核实现/复现，不授语义/执行安全和净速，实际PRE/SAVE/POST见本日REVIEW。

- `SF-2026-ARXIV-2611-21517` — Daily2026-11-18窗Nov17；[Lazy-MOSAIC exact-v1 §IV](https://arxiv.org/html/2611.21517v1#S4)，R127有限必要2+2+2=6，仅predicted successor延迟仿真、依赖局部失效/修复、仿真认证前驱与返回路径全验证差额深入。保单学习排序-v延迟验证、query量与每次检查/repair全费、有限skill/task及仿真相对有效性；非通用物理安全，未核代码/机器人复现。R132换HUME完整段后唯一PRE，作者实际SAVE/fullselfread后待同一root actualPOST，不预I/DAY。
- SF-2025-ARXIV-2512-13670（Experimental）：[exact-v1](https://arxiv.org/html/2512.13670v1) III-B/Def1–2、IV-A–C/HLT、V、VI-A–C/TI–II、VII/VII-A/TIII；R374必要标准和受影响域复用。只采用公式先行的层级监督、span级软语言过滤与独立几何判定的分工。保TIII implicit/未列阈值的可逆反侧、局部语言接受不等全局解、同动作最好模拟不等改变真实动作、有限结果与全部生成/验证成本；不采语义双射、安全控制或完整recipe，未核代码、像素或复现。
- `SF-2025-ARXIV-2512-16770` — Daily2025-12-20补Dec19；2+2+2=6，R65 exact-v1§2.2/2.3/4–6/A.7；固定签名与提升→有类型逐参数绑定，保 VLTL 三域 4–7 predicates/44–175 constants、分片采样费用、LE/GLE 与 reference/grounding 不混，OOD joint F1 50.7–65.4，完整耗时/精度未齐；不采全 vocab 净速、意图等价或动作授权，未运行。
- `SF-2025-ARXIV-2512-15933` — Daily2025-12-20补Dec19；2+1+2=5，R80 exact-v1§3–5/7/App1；仅稀疏定位时钟与摘要、原紧凑轨迹、访问计数分责。保四城各100、150决策与2000 transitions 两个分母、NY 提升/东京等反侧、组件叠加非因果对照和图修剪/软件接口费；不采充分统计、100×一般记忆律或真路安全。
