# 第78章 Tool Calling

**Knowledge Tree:** Part VII Agent：从回答问题到执行任务
**Stable Knowledge Node ID:** `AGENT-TOOL-CALLING`
**Legacy Chapter:** Ch74
**Status:** 本版定稿

**Roadmap Intent:** 模型如何调用外部系统，把语言能力变成行动能力。

## 本章要回答的问题

Tool Calling 为什么不是“让模型输出一段 JSON”这么简单？模型选择工具与平台授权执行分别属于谁？当调用产生付款、发信或部署等副作用时，如何处理重试、重复和恢复？

本章的核心判断是：**模型产生 tool intent 与 typed arguments，可信执行器完成 discovery、validation、authorization、execution 和 observation。Tool use 扩大能力，也把错误从文本域放大到真实环境。**

[上一章](./77-memory.md)让 Memory 保存跨调用的信息，但“记得用户习惯”既不代表知道当前环境，也不构成执行许可。工单 T-42 的说明可以先起草，真正更新却要触及业务系统：能查工单、能提交合格的参数、被允许更新、已确认生效，是四种不同状态。这里先把单次调用的边界解释清楚，再把多个行动交给 Planning 组织。

顺读先从[是否需要工具、是否准入](#tool-necessity-与-execution-admission-是两个-gate)，看到[调用提案](#模型输出只是-proposal)怎样进入[执行与验收](#安全执行需要-preventive-gate-与-evidential-gate)。另保留“把已核验的巡检报告发给 Alice”的反例：客户系统中的可改字段和邮件外发后的不可撤回信息，需要不同的合同与补救安排。

## 从生成文本到环境转移

没有工具时：

```text
Context → Model → Text
```

有工具时：

```text
Context
→ Model proposes tool call
→ Policy/Executor validates
→ Environment changes or returns data
→ Observation enters Context
→ Model continues
```

把两份状态分开，才能理解这个循环。`b_t` 是模型当前可见的 Context/Memory 所形成的信息状态，`s_t` 是真实环境状态；模型从前者提出动作 `a_t`，环境接受动作后产生新状态和 observation。概念上可写成：

```text
a_t ~ proposal_policy(b_t, available_contracts)
(admit_t, reason) = check(a_t, authenticated_principal, current_state, policy)
if admit_t:
    (s_next, raw_result) = environment_transition(s_t, a_t)
    observation = typed_observation(raw_result)
else:
    observation = typed_rejection(a_t, reason)
b_next = update_context(b_t, observation)
```

这只是责任划分的伪代码，不是任一框架的实现。真实环境还会独立变化，检查与提交也可能被并发更新隔开，因此 `current_state` 不应被误读为模型已掌握完整真值。后面的版本前提、幂等键和结果核验，正是为这些缺口增加协议；多输出一个 JSON 无法消除它们。

只给少量调用示范，模型可以学会 API 形式，却不一定学会什么时候值得调用。[Toolformer v1 §2](https://arxiv.org/pdf/2302.04761v1#page=3)用原文的后续 token 构造离线监督，以计算器和翻译接口为例：比较无调用、只有调用没有返回、调用并带返回三种条件；只有带返回的加权预测损失比前两种中较低的一个至少再降低预设阈值，才把该调用与返回插入微调样本。这把「返回是否对这段原文有用」与「模型是否会写调用串」分开，仍需支付离线执行与打分成本。ReAct 则展示 reasoning 与 environment actions 的交替；两者都不把离线代理变成线上必要性判断，也不授予任意接口的访问权或执行权，更不证明返回可信。部署时仍由可信执行器按当前主体、输入与接口合同检查具体调用。<!-- source-family:SF-2023-ARXIV-2302-04761 -->

工具是否扩展计算能力，首先取决于接口允许留下什么状态，而不是能否输出调用标签。[受限有限精度分析](https://arxiv.org/html/2607.06155v1#S4)把固定有限状态的 controller 与工具共同建模：若工具的状态、输入初始化及 command–observation 转移都是真正有限状态的，二者可编成乘积状态机，只增加有限记忆，不因此超出原有语言类；仅说工具返回一个 bit 不足，因为任意初始化映射本身就可能藏入无界计算。相反，允许在无界持久 tape 上局部读、写与移动，已足够让一个合适的有限 controller 模拟任意 Turing machine；新增能力来自外部可增长状态与交互，不来自标签文本或无成本模型推理。这是存在性与接口分离，不证明已训练模型学会该控制、所有 SSM 都能实现它，或任意无界存储工具都自动通用；论文的具体 SSM 构造依赖 observation-selective 转移，而非统一固定线性递推。外部空间、读写/移动次数、执行时长与结果核验仍随任务付费，理论可计算也不保证有限 deadline、事实正确或真实动作授权。设计应把可增长状态、初始化/转移能力与实际预算一起列入 tool contract；需要的接口或可核控制不成立时，保已验固定工具链、有限存储与明确拒绝/超时，由可信 executor 验效，不以通用计算标签批准可靠自主执行。<!-- source-family:SF-2026-ARXIV-2607-06155 -->

## Tool Necessity 与 Execution Admission 是两个 Gate

先问“任务是否必须跨出模型”，再问“这一份具体调用可否执行”。前者关心信息与能力是否足够，后者关心真实主体、目标、当前状态和副作用。巡检报告若只要求润色，不必发信；明确要求发送也只开启工具路径，不能让模型猜出的联系人自动获得收件资格。

<!-- source-family:SF-LLM-AGENTS-ALREADY-KNOW-WHEN-TO-CALL-TOOLS-EVEN-WITHOUT-REASONING -->
最薄的 Agent 把“模型生成了一个合法 tool call”同时解释成需要工具和允许执行。在知识已经位于模型能力范围、计算可以可靠完成、或任务只要求解释时，这条路径简单且成本最低；但外部知识、超出可验证计算规模或必须产生现实副作用时，纯文本回答无法满足任务 contract。调用前应先按三类压力判断 **tool 是否必要**：知识边界、计算边界与执行可靠性。该判断只决定是否进入工具路径，不授予任何权限；不确定时可以检索受限 catalog、请求澄清或 abstain，而不是用模型自信替代边界检测。[受限证据：arXiv:2605.09252v1]

必要性也可以在训练中学习，而非统一惩罚调用数：同组保留由runtime禁止工具的trajectory，与允许工具的路径比较，再按当前组的解题难度调整惩罚，避免压掉难题探索。[受限agentic RL](https://arxiv.org/html/2606.02132v1#S3)支持这条选择分支，但rollout正确率只是当期proxy，coldstart、reward shaping和token重权同时作用；少调用也可能伴质量下降，部分任务调用反而增加。训练、完整rollout、检索/执行和回归均计费，混合质量均值与TC不授端到端SLO。分布或奖励失配时保留普通GRPO、显式necessity规则与澄清路径；学会少调用不等任何具体调用已经获授权。<!-- source-family:SF-2026-ARXIV-2606-02132 -->

能在直接提问时查到更新事实，也不证明模型会在隐式请求里主动检查旧前提。可以固定同一变化事件，分别询问最新状态与要求作出仍依赖旧状态的推荐，再观察是否检索、引用了什么以及最终行动是否避开过期假设。[Blind to Change 的受限对照](https://arxiv.org/html/2610.41435v1)把“工具可用、直接问题能答”与“本次任务会发起必要核验”分开；提高 reasoning effort 后搜索增多是行为关联，不独证搜索导致改正，更不能用未提及过期对象就断言获得了新证据。

评价还须保存筛选人口：先按各模型无搜索时仍稳定使用旧事实筛题，会让每个模型面对不同条件集合，跨模型比较要另用共同题目；直接问题要求明确新事实、间接推荐只看是否避开旧对象，也不是同一答题合同。事件核验、无搜索筛选、所有 search/摘要与答案判分均付费；必要事实未核、结果不充分或真实前提仍不确定时，应显式查询、澄清或保留 Unknown，而不是从模型会查某个直问、一次搜索 trace 或更长推理批准本次行动。<!-- source-family:SF-2026-ARXIV-2610-41435 -->

两级 Gate 的演进关系是：先判断是否需要跨越模型边界，再判断某个具体 proposal 是否可以跨越执行边界。把两者合并会把“最好使用工具”误读成“这个调用已经安全”，把两者完全割裂又会产生无意义的 catalog search 与 latency。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-18882:start -->
Tool Necessity 本身还需要可校准的 sensor，而不能只看历史调用率。一条受限的诊断路线把模型对 call/no-call 的 proposal margin 与 activation-independent call offset 分开：前者反映当前输入证据，后者近似模型固有的调用倾向。对 offset 做 inference-time steering 可以减少过度调用，但它仍只修改 proposal；外部 policy 继续拥有澄清、调用、拒绝和 effect-time authorization 的决定权。

该 sensor 依赖 SAE basis、局部线性近似与离线 calibration，模型或 workload 漂移时可能压制必要调用。高风险或低置信场景应回退显式 necessity rule、ask-user/abstain 与确定性授权。现有证据只覆盖 When2Call、六个模型和作者的 AMCS 设置，不证明偏置的训练来源、长程 Agent 行为或跨模型稳定性。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-18882:end -->

技能被检索为相关，也不等于当前应调用：注入的指导可能扰乱本来正确的执行。一个[选择性调用分支](https://arxiv.org/html/2606.00510v1#S4)从同一轨迹prefix分别强制invoke与skip，比较后续成功及环境步数，再与整episode偏好共同训练；entropy只优先选择值得分支检查的位置，不是调用必要性的证明。两支继续采样、双失败丢弃与较短step偏好都限定信用人口，不能当无偏因果或总费用最优；部分任务改进反而伴随更多调用。库制备、双续跑、偏好训练与部署注入均计费，固定skill库或反馈迁移失配时保留静态调用规则、原执行路径与独立验收，真正授权和effect检查仍由可信executor决定，而不由learned invoke分数签字。<!-- source-family:SF-2026-ARXIV-2606-00510 -->

何时搜索也可以由混合示教与真实工具反馈训练，而不预先要求每题固定检索：先保留最终答案匹配gold的教师轨迹，混入无需搜索的示例，再在在线rollout中更新调用与回答策略。[受限多模态搜索分支](https://arxiv.org/html/2510.12801v1#S2)把检索span作为新输入、不是直接模仿的loss target；gold匹配不认证整条工具理由或来源真值，私有搜索/裁剪/摘要仍是独立依赖。Search/free比例、taxonomy、工具/API与索引快照、调用上限和reward版本须共同保存，reward主附文身份冲突不能补成唯一版本；固定两次RAG也不代表全部RAG。有限混合比例最佳、少调用或均值上升仍伴局部任务反退，不授通用零搜索或无遗忘。全部teacher造数、grounding/search/摘要、冷启/多rollout和独立答案/工具回归均付费；来源、reward或净质量失配时保明确检索规则、原回答路径/不调用与独立executor，不由训练过的调用意愿批准真实证据、权限和服务SLO。

<!-- source-family:SF-2025-ARXIV-2510-12801 -->

发现一个可用 Tool 不等于应该调用它。纯模型回答在知识稳定、风险低且不需要外部真值时延迟最小；无条件调用所有相关工具会增加 tail latency、费用、失败面和错误 observation。Tool selector 因而还需要一个独立的 utility admission：估计调用后可减少的决策不确定性或错误损失，并与调用延迟、失败概率、副作用风险和预算比较。

```text
current uncertainty + candidate tool contract
→ estimate bounded benefit and failure/latency cost
→ call, ask approval, use model-only path or abstain
→ attribute outcome back to the admission policy
```

selector 只决定是否提出调用，schema validation、authorization 与 effect commit 仍由 executor 拥有。utility model 错误会系统性少查关键证据或频繁调用廉价但无用的工具；高风险事实、强制合规检查和不可逆动作不能被“预计收益低”跳过。只读、低延迟且高度可靠的工具可用简单规则直接调用，低流量或不可校准场景则保留固定 policy。

单次报价还不足以比较需要重试的计划。若每次尝试费用为 c、满足当前意图的概率固定为 `0<ρ≤1`，并暂不计重试带来的信息与策略变化，几何试次数给出的期望费用 `c/ρ` 可以用于候选路径排序；它不是最坏费用上界、费用分位数或工具结果正确性的证明。规划期的“预计划算”和执行期的“当前付得起”因此是两个判断：执行器仍须在每次真实调用前核当前报价、剩余可用余额与权限，再扣减或预留本次费用。风险折扣、历史成功率或沿用缓存计划均不能免除这些检查；这是运行时应保持的工程边界，不是预测模型已经实现了完整预算与授权保证。<!-- source-family:SF-2026-ARXIV-2602-11541 -->

这条分支用额外预测、模拟和校准换取对重试成本的提前辨识，却新增成功概率漂移、模型与真实工具共同失配的风险。[INTENT 的受限实验](https://arxiv.org/html/2602.11541v1)只在给定任务、合成工具价格和预算下支持该规划接口，工具价格预算不包含全部模型调用、oracle、token 与等待费用。模拟 cache hit 可以减少重复预测，不能证明当前价格、余额或权限仍有效；成功概率不稳、重试改变参数或首次调用尚在 in-flight 时，应停用该估算或重规划，保留固定 cap、真实反馈与后文的幂等/协调协议，而非让预期成功替代实际执行证据。<!-- source-family:SF-2026-ARXIV-2602-11541 -->

<!-- semantic-body-binding:SF-MODEL-ADAPTIVE-TOOL-NECESSITY-REVEALS-THE-KNOWING-DOING-GAP-IN-LLM-TOOL-:start -->
同一问题对弱模型可能必须调用工具，对强模型却可直接回答，因此 tool necessity 不是固定数据标签。Evaluation 先在同一 model/version 上估计 no-tool capability，再测模型是否在必要时选择、在不必要时克制；policy owner 仍按风险和成本决定执行。它揭示 knowing-doing gap，却依赖 benchmark 与能力估计，不能授权模型自评后绕过 verifier。
<!-- semantic-body-binding:SF-MODEL-ADAPTIVE-TOOL-NECESSITY-REVEALS-THE-KNOWING-DOING-GAP-IN-LLM-TOOL-:end -->

### 执行后行为只能更新下一次 Intent Gate

上面的必要性估计主要在当次调用前工作；反馈学习增加一份跨请求状态。它改变以后如何判断，不是事后替已经发生的行动补授权。语音是容易看清这个区别的例子。

ASR 后使用一次固定 classifier，在设备、噪声和用户习惯稳定时容易校准；false wake 或漏响应反复出现后，系统可以把 repetition、cancellation、silence 等后续行为作为弱反馈，提炼带 noise、energy、speech-rate、word-count 与转写一致性的 correction pattern。它们只能更新下一轮 intent-admission proposal，不能追溯改变已经发生的 effect，也不能把“用户取消”直接解释成某句话必然没有意图：

```text
audio / ASR + device state
→ base intent proposal
→ policy gate decides suppress or continue
→ observe repetition / cancellation / silence
→ bounded correction-pattern proposal
→ slice-calibrated update for a later request
```

行为反馈器拥有 pattern proposal，policy owner 拥有 threshold 和启用范围，authorizer 仍在 effect time 判断具体 action；高风险工具不得因历史模式而跳过完整意图、参数和权限验证。自适应可减少重复误触，却引入 cold start、feedback misattribution、stale pattern、threshold drift 与 silent false rejection。新用户、语言/设备切换、clean slice 退化或 confidence 未校准时，应清空/隔离 learned correction，回退 base classifier 与显式确认。

Not All Speech Is Intent 的 exact-v1 §3.2–§3.4 支持 base classifier 与 NLU 并行、基于后续行为的结构化 correction 及设备端 suppression；§4 的 3,667 次私有 interaction 只证明作者 slices 中的条件恢复。其 54.27% 是 baseline-failure subset 的恢复率，clean/no-issue slice 在另一阈值下还会恶化；论文不证明跨用户、语言、设备或长期在线稳定性。因此这里吸收“反馈只更新未来 gate”的控制边界，不把行为 heuristic 变成用户意图真值。<!-- source-family:SF-2026-ARXIV-2609-12469 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11169:start -->
固定 tool selector 在 action space 与反馈分布稳定时最容易复算；部署环境变化后，可以在 frozen reasoner 与 executor 之间维护 per-action contextual-bandit state。Reasoner hidden state 只提供 context，每个 action 保存线性 sufficient statistics，UCB uncertainty 只决定探索优先级；action-level feedback 更新下一次 selector，不得追溯改变已发生的授权或越过 permission/effect gate。

在线适应以冷启动、unsafe exploration、reward poisoning、per-action state 膨胀和 non-stationary regret 为代价。高风险 action、反馈无法归因或 action space 快速变化时，应回退 frozen policy、allowlist、offline evaluation 与显式审批。exact-v1 只支持 ToolBench、TaskBench、TaskBench-MM、BFCL 及作者的 Qwen3-4B/Mistral-7B tool-multiset F1；它不证明真实 effect success、权限安全或生产 tail latency。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-11169:end -->

## Tool Contract

确认需要外部能力后，先定义这项能力究竟承诺什么。合同不是给模型看的几行 description，而是把“可以怎样调用”和“执行后能认定什么”同时交给生成器、执行器与结果消费者。邮件工具的输入即使都是字符串，也应区分联系人身份、显示名、草稿引用与发送操作；把它们混成一段自由文字会把歧义推迟到副作用发生时。

一个可执行工具至少需要：

```text
tool identity + version
description
typed input schema
typed output/error schema
side-effect class
required authorization scopes
timeout / cancellation
idempotency and retry semantics
owner and audit policy
```

Description 帮助模型选择工具，Schema 帮助构造参数；二者都不能替代服务端业务校验。Tool name 或描述可能来自第三方 server，应视为不可信 metadata，不能据此自动提升权限。

合同至少经历三次消费：discovery 用说明找到候选，proposal 用类型构造字段，executor 用当前版本、主体和前提决定能否执行。因此目录版本更新不仅是换文档；旧描述、旧模型映射、旧缓存与新实现若失配，同一工具名可能已不再表示同一个可执行动作。

参数提案不必总由模型自由生成：若所需值可由请求、schema、已观察结果和明确的固定转换规则构成有限集合，可先确定性地产生问题与选项，再由模型只选成员；缺少必需值就澄清，而不是补出一个看似合理的字符串。[一种受限选择式接口](https://arxiv.org/html/2611.21053v1#Sx4.SSx2)把“正确选项是否存在”交给候选构造，把“选了哪个”交给判别模型。关闭集合外生成只约束值的来源，不证明选对工具、绑定对参数、满足 schema 或获得执行授权；历史结果与派生值也须保原来源。每题一次前向仍可能有多个选择、冲突消解与列表步骤，不等整次调用只算一次。候选提取与校验、全部判别/澄清、日志和独立真实消费者回归均计费；合法值无法穷尽、输入结构失配或净质量不足时，保原生成后严格校验、较窄 schema 与人工确认，不由不生成新文本批准业务正确、任意 schema 完备或动作安全。<!-- source-family:SF-2026-ARXIV-2611-21053 -->

沿巡检邮件这个例子，`resolve_contact("Alice")` 的输出应是带来源的联系人候选，而非直接作为授权收件人的字符串；`get_draft(draft_id)` 返回内容及版本，`send_draft` 再引用已确认的联系人身份和草稿版本。这里是教学性的合同拆分，不是某个邮件服务的现成 API。拆开会增加查询与状态维护，却让同名联系人、过期草稿和重复发送分别有可拒绝的位置；一次粗粒度 `send_report` 也可以成立，但它必须在内部承担相同义务，而不能把这些检查从合同中省掉。

## Agent-friendly Tool 不等于把 CLI 包一层

接下来从最窄的确定接口逐步扩大表达能力。这里比较的是并存的接口分支：窄 API、通用脚本和 GUI 各自把不同工作留给模型，并非后来者天然取代前者。

怎样区分“不会操作”和“接口没给这条路”？[一组桌面对照](https://arxiv.org/html/2606.24551v1#S5)把 18 个应用的 440 项任务固定到同一初态、目标与终态检查器，再分别只给屏幕操作或已有命令行技能。表 2 中，Codex GPT-5.5 的命令行完整通过率从原技能集的 48.2% 提升到按检查器补齐技能后的 69.3%，跨过了 GUI 组 GPT-5.4 的 59.1%。两组并非同一模型，GUI 数字只作参照。补齐技能用到了额外的接口工程和验收信息，改善不能归功于换成命令行本身，更不是自由混用接口时的上限。<!-- body-source:SF-2026-ARXIV-2606-24551 -->

领域任务常先让模型生成自由文本命令，再由 shell、网页或人工解释结果。这对 demo 足够，
却让参数、版本、来源和失败语义难以复现。更可靠的演进是把稳定能力暴露为确定工具：

```text
natural-language guess
→ typed domain operation
→ deterministic retrieval / computation
→ structured result + provenance
→ model interprets, workflow validates
```

在生物信息任务中，官方 agent study 把确定的基因组检索能力作为工具提供，比让模型凭参数
知识作答更可靠。长期意义不是某个工具名，而是 **模型负责选择和解释，authoritative system
负责检索、计算与版本化**。代价是维护 schema、数据库版本、rate limit 与错误分类；工具
本身的数据过期、覆盖不足或错误返回仍会成为 Agent 的系统性盲点。

这与 RAG 是 `Principle Reuse`：两者都把易变化事实移出模型参数。区别是 RAG 通常返回
Context，而 Tool Calling 还拥有执行语义、权限、预算和可能的副作用。

目标语言陌生时，工具还可让模型先在熟悉host language中显式维护分配、指针和控制状态，再由generator生成目标source，测试失败后修generator并重新生成，而不每次手补脆弱目标文本。[受限陌生语言对照](https://arxiv.org/html/2606.10933v1#S3)支持把可执行generic primitives/helper与纯文字建议分开提供和验收；有库不等所有模型会组合，也不把生成工具变成语义正确性证书。禁metaprogramming的控制同时减少bash/host执行权限，不能把全部差额唯一归内部策略；观察到outputtokens相关亦不是额外预算的随机因果。Generator/helper、目标语言解释器、版本/测试及跨题复用状态共同定义资产，所有构建、测试反馈、生成与回归都计费；状态映射、兼容或净效用不足时，保留直接编写、可信编译链与独立测试，不由helper存在或少量hidden通过批准任意DSL与生产正确性。<!-- source-family:SF-2026-ARXIV-2606-10933 -->

### Interface Granularity：不是 Tool 越多越有能力

大量 narrow tools 提供清晰 schema、最小权限与可治理的 operation，却会产生 catalog coverage debt：复杂任务
需要模型先猜对 tool，再受限于 tool 没暴露的 filter、payload 或组合操作。另一端，terminal + filesystem +
generic API 把 discovery、批处理和组合能力交给 Agent，减少 catalog 维护，却扩大 credential、命令构造、
endpoint discovery、output parsing 和 side-effect surface。

```text
typed narrow tool
→ generic typed API client
→ terminal / script composition
→ browser fallback for UI-only state
```

这是并存的 interface branches，不是单向升级。平台应根据 task risk、operation coverage、request volume 与
auditability 选择最窄且足够表达的 surface，并保持 canonical action、authorization 和 effect identity 不变。
Terminal Agents 的受限实验说明部分 enterprise gap 来自 interface granularity，不证明 shell 比 MCP、domain
API 或 browser 普遍更好；benchmark sandbox、模型、tool catalog 与成本条件变化都会改变结论。

同一GUI能力还可暴露两种执行粒度：atomic端口由外层逐动作选择，复合`execute_task`则让本地specialist拥有子步骤，只向外返回summary。[Step-GUI的受限分支](https://arxiv.org/html/2512.15431v1)改变了观察与执行层级，不使summary自动匿名或无遗漏；不传raw screenshot仍可能泄露语义。应保存本地/外层主体、委派范围、summary producer及真实action/effect，分别验隐私、grounding和最终任务；轨迹成功也不认证每条提取思考真实，Pass3不能与Pass1混预算。全部本地驻留、云调用、失败/hint与训练、summary/协议和独立敏感信息/任务回归都计费；权限、摘要或端到端质量不合时保最窄atomic接口、本地原证据核验与人工/可信executor，不由privacy-mode名称批准保密或安全提交。
<!-- source-family:SF-2025-ARXIV-2512-15431 -->

比较web访问接口还须先对齐检索域与观察权限，而不把差额直接归协议：四店统一RAG一次查全域，逐店MCP/NLWeb至少分别调用；cleaned HTML、原WooCommerce记录/各店索引和不许截图的HTML树也不是同信息支持。[一项受限跨店对照](https://arxiv.org/html/2511.23281v1)因此只能连同这些合同比较，schema统一或同embedding不会自动补召回域。RAG未召回、API已取回却未选、near-miss违反硬约束是不同失败，URL集合CR/partial F1/目标状态也不能改成真实成交成功。应绑定店铺/字段/索引时点、调用域、交易surface和严格约束消费者，91-v83与微宏分母未合不补统一排行；729人工FP仅两model非HTML三接口，不扩全接口。离线crawl/embed/index/update被排在线计时不等生命周期可忽略，全部查询/至少四call、token/tool/运维与独立约束和真实effect回归均费；轻校验只是建议非已测修复。权限、召回或预算不合时，保较完整授权数据、显式约束/逐店核验与可信executor，不由少token或低平均latency批准协议天然更强、真实购物结果和SLO。
<!-- source-family:SF-2025-ARXIV-2511-23281 -->

接口粒度也可以成为离线搜索对象，而不只由人预先决定：meta-agent 读取同一 actor 的任务轨迹，将反复 setup、逐项操作或不可用反馈改成可复用 API 及 usage knowledge，作为独立 repository 版本交回固定 code-execution 入口。[Evolving Agent Interfaces 的有限分支](https://arxiv.org/html/2610.28601v1#S3)让未带成功 label 的训练轨迹提供修改假设，另由 meta 看不到的 validation 执行选择 parent 和最终版本；新增的是可演化的 request/observation artifact，不是模型因此取得新的权限。

“不见 validation”仍不等没有选择监督，反复 selection 会适配它；报告 full benchmark 还含 validation 任务，异 GUI harness 的倍率也不能当纯 evolution 收益。同 harness seed→evolved 仅支持有限配置，成功 subset 较少 calls 并不在 matched tasks 上普遍更快，construction/全部 candidate 验证、依赖维护与执行安全均付费。接口代码、返回证据、usage 与 context 配置须共同版本化并另验真实 effect；generalization、授权或净预算不足时保留人工 seed、窄 typed tools 和原 GUI/terminal 路径，不让新 helper、validation winner 或更少模型 calls 批准上线。<!-- source-family:SF-2026-ARXIV-2610-28601 -->

普通 terminal 是否够用，也要区分搜索动作与最终提交。一个受限仓库定位分支把 issue 和 pre-PR 代码交给经任务训练的搜索策略，用 Unix 命令找候选，再通过独立的结构化 finish 提交文件、类/模块和函数集合；它不是让 shell 自己判定问题已修好。[有限定位对照](https://arxiv.org/html/2603.17829v1)以 gold patch 的改动位置计算三个粒度的 F1，减少自由文本格式噪声，却会漏掉相关但未修改的上下文。格式可解析、搜索相关和真实修复成功因此需要分别验收；下游 repair 仍须真实测试，不让定位集合取得功能正确或执行授权。<!-- source-family:SF-2026-ARXIV-2603-17829 -->

这种接口也不能只凭模型尺寸或“单工具”名称替代既有 scaffold：完成提醒、turn budget、输出集合大小和训练过程都会改变定位排名，受限任务中更大或 closed 模型仍有优势。定位器调用、训练、仓库搜索、解析和下游修复都计费，solver 自身少用 tokens 不等端到端更便宜。仅 Python、patch-derived 标签与不同对照预算限制迁移；研究环境没有 sandbox 不能推广成生产无需隔离，自报 risk 字段也不成为真实权限。复杂依赖、相关上下文遗漏或高风险 effect 下，保留既有静态图/索引、可验证的窄工具与可信执行器，只把该分支作为有独立 outcome 检查的定位候选生产者。<!-- source-family:SF-2026-ARXIV-2603-17829 -->

### Tool Architecture 会塑造行为，不只是暴露能力

接口设计改变了每个模型决策需要表达多少工作，也改变一次返回藏着多少内部执行。判断粗粒度是否值得，必须同时看模型回合、真实调用数、状态可见性与失败后能否定位；不能只看暴露的工具个数。

底层信息与动作能力相近，工具的命名、粒度、状态返回和组合方式仍会改变 Agent 的探索范围、重复运行一致性、步骤数与 token 使用。tool schema 因此是 behavior-shaping interface，必须与实现和评测共同版本化。细粒度工具提供更多控制，却增加规划负担；粗粒度工具降低步骤数，却扩大隐藏副作用和验证边界。
<!-- source-family: arxiv:2608.11386v1; semantic-body-binding: tool-interface-shapes-agent-behavior -->

视觉检索的动作粒度可以从“先crop、再search”改成携带image identity与局部bbox的grounded query，让后端消费同一观察坐标，并在一轮内并发多个实体查询；这减少串行交接，却不证明框已正确或检索证据真实。同轮并发仍发生多次外部调用，预算要同时记录model rounds与total invocations，不能把少轮次当少费用或真实延迟同比下降。[HyperEyes的有限图像/文本对照](https://arxiv.org/html/2605.07177v1)还联合冷启动数据、效率reward与teacher训练，不能将总收益只归接口；不同原生工具/摘要器和主表混合测量也不签发统一Pareto排名。观察revision、bbox变换、搜索/teacher/训练与失败重试全付费；grounding、证据或预算失配时保留串行crop/search、原图回读与已验证窄工具，逐项权限和effect-time检查仍由executor持有，不由更短轨迹批准任务真值或安全。<!-- source-family:SF-2026-ARXIV-2605-07177 -->

工具接口变得更专用，也可能让此前较强的模型更难完成任务：同一模型换到另一harness后，失败可以先发生在tool-call格式与重复解析上，耗尽token或调用预算，而不是实际环境操作无解。[受限编译修复对照](https://arxiv.org/html/2603.20075v1)中，专用runtime反馈与工具子集对不同模型并非同向收益；对照还改变工具可见性、提示与控制循环，不能归因单个wrapper或据此给模型贴固有能力标签。应版本化model×schema×harness×budget，分开parse/接口失败、环境错误、预算终止和独立patch验收；测试通过甚至可能是让原组件不再执行，完整语义验收不能由tool receipt替代。Build、debug、测试、重试与专家审核都付费；适配失配、原不变量失活或预算耗尽时，保已验证的简单接口、明确未完成结果与人工/独立检查，不把增加预算当必然修复或自动升级执行权限。<!-- source-family:SF-2026-ARXIV-2603-20075 -->

### 从原子操作到程序化接口

工具合同还要说明动作粒度。起点/终点式拖曳适合无需中途纠正的简单操作，却不能表达自由轨迹中的反馈。另一分支把动作写成坐标与 mouse down/up 序列，明确预测 horizon、下一次截图前实际执行的步数及当前按键状态；预测整段不等于允许 executor 原子执行整段。连续手势因此仍由模型提议、可信执行器逐段消费，与[第26章](../part-03-multimodal-world-models/26-multimodal-embodied-vla.md)的物理 controller 分工相似，但接口相似不能提供物理控制的安全保证。

这种接口增加观察调用、屏幕更新和按键状态维护成本；失焦、页面变化或反馈延迟可使未执行后缀失效。暂停、重新观察与清理持有按键状态是 runtime 设计要求，不能冒充论文已实现的保证。[受限 GUI 研究](https://arxiv.org/html/2512.24965v1)的“online”评测通过预测坐标匹配录制轨迹来获取下一截图，不是真实 OS 接受任意动作；它支持近似环境中的接口研究，不是部署效果收据。实际反馈或消费语义不可核时，保留受控 GUI/API 工具或人工路径，而不由 replay 分数批准开放环境执行。<!-- source-family:SF-2026-ARXIV-2512-24965 -->

动作粒度也可以扩为一个跨接口program：在同一受控interpreter内调用GUI与shell，由程序读取中间stdout、exit code或结构化状态，再按条件决定后续动作，不必每个内部条件都回到模型。它不同于固定batch，也不让模型生成的程序拥有额外权限；每个真实effect仍受executor的授权、停止与验证规则约束。截图capture与投递给模型也应分开：按需请求可减少image输入，环境仍可每step采集；没有投递图不等没有采集、没有变化或已经成功。<!-- source-family:SF-2026-ARXIV-2610-22200 -->

程序只向模型交付最终stdout时，还应保留原始tool结果、聚合规则与失败状态的可追溯关联；中间payload被代码消费而未进入模型context，不等于原事实已经完整呈现或核验。[程序化工具接口](https://www.anthropic.com/engineering/advanced-tool-use)把这份选择与聚合责任交给代码，而caller身份只识别代码实例，不代用户授权。必要证据被省略或聚合不可信时，应返回直接调用/原结果核验，不由较短stdout或较少模型轮次批准事实完整与净加速。

[OpenGCUA的有限对照](https://arxiv.org/html/2610.22200v1)联合改变program、工具与harness，不能把全部收益归一种控制流；截图/intent组件、tokens和部分模型质量也非全优。Persistent handles仍可能因reset失效，todo的claimed_verified只是模型自评，不是external proof；几项真实设备案例不认证一般部署。Interpreter、权限门、capture/delivery、AX/shell查询、状态驻留及全部模型/失败路径均付费，受API并发与排队影响的时间曲线不授SLO。中间值缺失、目标失效、policy或净收益不可信时，保留原逐步GUI/API交互与重新观察，不由较少模型轮次批准更大的无监督effect范围。

程序化入口是否省钱，还不能只数暴露了几个工具或模型走了几轮。可固定同一 agent 与任务，分别提供原生文件/查询接口、shell 以及带持久状态的代码入口，再把每次模型决策中的真实调用数、返回内容的长尾、编辑所需表达量和失败轨迹费用分账。[一组受限工具表面对照](https://arxiv.org/html/2607.10569v1#S5)中，代码入口可在模型回合近似不变时，通过合并查询与约束返回输出减少 input；另一 agent 的修改任务则出现更多编辑输出，不能将一种 API 的节省迁为代码执行本身的优势。持久 kernel、批量和原生原子编辑是不同能力/费用轴，reset、错误与全部测试都须计费；只看各入口都成功的子集会掩去失败路径成本，未显著的 pass 差也不证明能力等价。比较应绑定实际允许工具与泄漏审计、prompt/agent版本、状态隔离、原始usage和固定计价规则；缓存调整后的估价不是缓存已隔离或真实账单，文本软禁也不等硬allowlist。质量、状态或净费用未过时，保原生窄工具/可靠编辑器和逐步核验，不因较少工具、较短 stdout 或相同平均通过率批准通用降本和扩大 effect 权限。

<!-- source-family:SF-2026-ARXIV-2607-10569 -->

工具表面也可以成为训练时的状态转移单位，而不让模型每轮重写整份代码：每turn提交一次DSL edit，由外部editor修改持久程序并运行tests，将实际状态与反馈带回下一context；先反转可逆合成corruption作示范，再对模型自己的错误程序作强化更新。[Chain-of-Edits的受限分支](https://arxiv.org/html/2507.05065v1)把可读编辑、状态consumer与训练支持分开，真实反馈不授任意代码正确或安全；最佳实测奖励是最终解出，并非每个test进步的dense credit。应保存初始程序、edit schema/执行状态、test身份、停止条件与完整turn轨迹，未闭的组return方差-v-标准差不补唯一更新recipe。小模型局部收益不代表所有thinking可被工具替代，8B分支反低direct，test上选两checkpoint亦非独立终验。造错/SFT/RL、全部历史prefill、editor与test执行/失败恢复及新题回归均费；状态、反馈或净质量不合时保原原子编辑/完整程序生成、可信测试和人工复核，不由较短DSL或单轮pass批准语义完整和扩大执行权。

<!-- source-family:SF-2025-ARXIV-2507-05065 -->

若被测对象自身实时推进，程序化动作还需要控制环境时钟：把pause/resume、推进N帧、状态inspect、语义输入与截图纳入同一运行接口，才能在结构校验通过后反复检验玩家输入、物理与动画的交互，而不只观察一个偶然瞬间。[受限2D engine分支](https://arxiv.org/html/2610.33106v1)实现了这份模型可调用接口；它同时更改scene/node schema、引用与source可见性，整engine提升不能单独归因帧步进。可回放demo也只覆盖实际脚本与judge所见，不能认证整game或持续开放交互正确。引擎适配、全部生成与回放/截图/判分都付费，三次judge不是三次独立构建，未披露全费不能算净提效；无法暂停、状态不可复查或观测支持不足时，保留原受控交互、显式测试与人工playtest，不用schema成功或少数demo替运行结果验收。<!-- source-family:SF-2026-ARXIV-2610-33106 -->

### 只读数据接口也有语义布局

程序接口并非只有动作名称和序列化形式可以改变；数据消费者看到的列名与关系布局，同样会影响它能否表达正确查询。下面仍讨论工具输入/输出合同，不把数据库执行成功当作问题语义已正确。

工具接口还可把语言层的歧义与底层存储分离：在只读数据库上为物理列建立可持久化的alias view，让生成器消费新schema而不改原表。一条受限分支用开发问题的gold SQL执行反馈改写列别名，合并逐列有效改动，再以完整schema与独立问题回归；局部别名在原prompt有效，不保证并入全schema后仍有效，SQL view的关系语义等价也不意味着模型预测不变。[必要机制与反侧](https://arxiv.org/html/2605.00628v1)限所测SQLite接口，自动生成的holdout仍可能共享偏差，弱信号与别名冲突应保留原名而非强制覆盖。别名、view定义、底层schema、模型/prompt与验证集须共同版本化，gold/生成题、所有执行和重写费用均计入离线摊销；schema或消费者变更后重新验收，回归不稳则回退原schema/人工窄映射，不由更高SQL执行率授写权限或认定所有自然语言含义保真。<!-- source-family:SF-2026-ARXIV-2605-00628 -->

列名之外，交给SQL生成器的关系布局也是接口选择。同一事实可以保留分表关系，也可在受控只读视图中预先展开；较少join有利于简单检索，却可能把一对多对象复制成多行，改变聚合时实际被计数的人口。例如一篇论文有两位作者，展开后COUNT(*)为二并不表示存在两篇论文；分表也仍可能在join后产生同样fan-out，不能把规范化标签当作自动正确的聚合。缺失子记录时INNER与LEFT的区别也必须保留，不能因当前样本恰好没有NULL而认为两种查询语义等价。

[受限的SQL生成布局对照](https://arxiv.org/html/2510.01989v1#S4)观察到检索与聚合对布局有不同取舍，不支持最少表或最高规范化程度对所有模型、问题都最好；加入示例亦会出现局部退步。应绑定源数据与view映射、目标实体/计数单位、关系基数、NULL和重复行切片，再分别检查生成、执行和独立语义结果。按意图自动选schema仍是待验证分支，不是已有controller；物化与同步、schema说明、所有示例和模型调用、失败执行及回归都计费，单条SQL执行时间不等端到端SLO。映射或净效果不稳时，保留源schema、人工核准窄view和明确查询模板，不能以更高执行一致率授予写库权限或更改事实含义。

<!-- source-family:SF-2025-ARXIV-2510-01989 -->

SQL候选的输入支持与送入selector的排列也可以分别控制，而不把多生成器投票视作一个不变接口：逐步扩充schema形成两份上下文，各自产生候选；执行后按结果分组，先按组大小、再按生成器优先级重排，必要时每组保较短代表再让selector选择。[XiYan的July增量](https://arxiv.org/html/2507.04701v1#S3)只改变schema支持和候选组织，不把旧ensemble重算为新机制；在当前数据库返回相同结果也不证明所有数据库语义等价或需求正确。Schema版本/扩张次序、全部原候选、执行人口/失败和重排/代表规则须一起保存，分别验候选覆盖、selector与最终语义。随机排列会伤所测selector，更多候选亦非处处有益；oracle候选覆盖不能当实际选中率。全部schema读取、多生成器/修复、数据库执行、selector训练与新问题回归都付费；schema、结果分组或净质量失配时，保原较窄schema、可信SQL模板/单生成器与独立语义检查，不由多数一致或执行成功批准事实和写库授权。

<!-- source-family:SF-2025-ARXIV-2507-04701 -->

## 工具资产的制备、复用与文档更新

前面假设工具已经存在；规模扩大后，维护者还要决定哪些重复工作值得成为可复用资产。接口签名、实现、使用示例和行为说明是不同产物，升级其中一份后必须检查其余消费者。以下依次区分固定函数与文档、模型解释的伪工具、真实脚本/网页包装，以及支持这些资产的测试与描述更新。

对反复出现的无副作用任务，可以把工具制备和每次调用交给不同的模型。[LATM v1 §3–4](https://arxiv.org/pdf/2305.17126v1#page=7)让较强模型为同类题制作函数和调用示例，让较便宜的模型把新题参数绑定到已经验收的工具；已有工具不匹配时，另行制备或回退，不把未知任务硬配给现有函数。排序等受控任务验证了这种分工可行，但少量例测和正确选到工具不等于任意输入都能算对，制备方的自测不能替代独立验收。是否省钱应按实际复用率结算制作、复测维护、路由、调用以及失败回退；簇内覆盖、语义或总费用不合时，保留固定工具、普通求解或人工处理。选中工具不改变执行器的权限判断。<!-- source-family:SF-2023-ARXIV-2305-17126 -->

Agent 通过生成程序调用已有能力时，还可把复用资产拆成两层：生成侧只提供函数 signature、说明与参数合同，执行侧另保存具体实现，出错时再定位并修复实现中的有限 span，而不每次把完整函数体重新放进生成上下文。[受限函数复用分支](https://arxiv.org/html/2606.13097v1#S3)因此区分接口选择、程序生成与代码执行；某次任务中验证过的函数，也不保证换环境、参数前提或与其它函数组合后仍正确。

Signature 的 KV 命中只涉及生成状态复用，不替 implementation 的语义与副作用验收；独立块的缓存不能仅因 token 相同就任意拼接，保留修复后的后缀文字也不等可以沿用旧后缀 KV。函数/接口和 runtime 版本、可见上下文、局部 patch 与真实执行回归须分别保存，代码相似度也不认证行为保持。预验证、缓存制备/驻留/搬运、生成和全部修复与环境检查都付费；接口、状态或执行失败时，保留完整上下文重算、较小已验函数、重新生成与独立 executor gate，不由函数库或较短规划耗时批准无内部错误、物理安全或实时执行。
<!-- source-family:SF-2026-ARXIV-2606-13097 -->

当Skill文档仍是自由散文时，抽象合同与具体调用语法也不宜互相替代：可把trigger、I/O和前后条件提取为typed pseudocode，同时保留父流程中的原始action templates与bindings；检索只返回parent，再将所需child合同内联，避免裸child丢失调用上下文。[Skill-as-Pseudocode的受限分支](https://arxiv.org/html/2605.27955v1#S3)中的invoke只是文档notation，不是已实现的runtime展开器。Token覆盖、语法替换和AST风险检查不证明语义等价或授权，binding提取/冲突重写仍依赖LLM；有限ALFWorld收益、20题组件对照和10题第二任务反侧也不授任意OpenAPI库普胜。构建、重写、验证与实际执行都付费，版本或绑定不能核实时回读原文、保留具体模板与人工窄合同，最终仍由可信executor检查参数、权限和真实outcome，不让较短文档自签可执行性。<!-- source-family:SF-2026-ARXIV-2605-27955 -->

另一个实现分支把自然语言描述绑定到真正的调用接口，但函数体仍由模型在每次调用时解释：固定 name 与 typed I/O，将实参与 docstring 拼成提示，再解析模型返回值。这类 pseudo-tool 提供可复用的推理动作词表，不是把模型判断变成确定性代码或外部观测。可以从最终答案正确的训练轨迹提取反复出现的 thought 类别，归并后合成小型库，让同一 ReAct controller 自由组合；但只保留成功轨迹、甚至丢弃 action/observation 后抽出的频繁思路，仍可能包含错误理由和共同偏差，typed signature 只约束接口。<!-- source-family:SF-2026-ARXIV-2606-02994 -->

一项[受限原语归纳对照](https://arxiv.org/html/2606.02994v1)显示这种库可以优于产生轨迹的原策略，却不能据此宣布普遍超越教师或更便宜：每次伪工具仍付模型调用费，轨迹采集、分类合并、库合成和独立验证也要计入总预算。更大库、额外展开描述及算术密集任务均有退步，局部等采样预算控制不排除所有计算与协议替代解释。需要精确计算时保留真实确定性 helper 与独立结果检查；分布变化、描述失真或收益不足时，回退原小库、普通调用或单次推理，不由函数名、类型解析或成功 thought 自动批准语义正确性与外部 effect。<!-- source-family:SF-2026-ARXIV-2606-02994 -->

伪工具还可只在训练时替代昂贵调用，让部署仍消费真实工具：以schema与请求生成response，再用合成轨迹或专门采集的编译数据训练模拟器。[受限训练分支](https://arxiv.org/html/2512.04535v1#S3)在search/retrieval训练中还向模拟器提供ground-truth answer，因此它与真实工具不是同信息支持的可互换环境；格式/LLM逻辑校验不证明外部持久状态或实际effect。Test改回真实tool也不抹去特权训练人口，纯模拟在unseen retrieval崩溃、混合真实调用可恢复的局部反侧须一起保留。<!-- source-family:SF-2025-ARXIV-2512-04535 -->

模拟器预测compile、correctness与runtime时，还应分开失败分类和成功样本的连续时间误差；把runtime=−1判对的高比例不等实际时延预测准确，较小median亦不能消掉长尾或错误correctness奖励。Schema/真实调用资产、训练可见答案、模拟器与reward版本、混合日程和最终真实测试须分别保存。全部合成/校验与专训、真实编译/调用、RL和独立真实任务回归均付费，某个限流服务上的训练等待缩短不是最终工具或kernel净快。支持、reward或迁移失配时，保较多真实调用、已验混合/原工具与独立结果检查，不由接口相同、可解析或训练加速批准同分布、真实正确和生产替代。

伪工具还可按当前query临时生成，而不只从固定库选择：ToolMaker提出带类型的任务特定接口，ToolActor依据参数知识生成返回，controller再消费它继续推理。调用前后的格式/slot检查可以减少接口不一致，却没有调用真实外部API；这份observation仍是模型产物，必须保存接口、producer模型、输入/输出与检查结果，不能写成外部事实。[MTR的受限对照](https://arxiv.org/html/2510.06825v1#S3)同时改变可用知识与训练轨迹，部分任务弱于真实retrieval，无SFT也非一律零成功，因此不能归因为真实tool-transfer或只由校验带来质量。接口生成、全部模拟调用、SFT/RL与独立事实/真实executor回归都付费；知识、格式或实际任务支持不足时，保留固定小库、普通推理、可核retrieval/确定性工具与Unknown，真正effect仍交原可信executor，不由返回可解析批准语义与安全。<!-- source-family:SF-2025-ARXIV-2510-06825 -->

任务特定工具还可以是真正保存并执行的脚本，而不是每次由模型解释函数体：在既有bash-only loop内，模型按当前issue与执行反馈创建、修改并调用helper，每步反馈后再用reflection提示是否需要改工具。[一条受限在线制备分支](https://arxiv.org/html/2511.13646v1#S3)据此把工具生产穿插在解题轨迹中，并未修改agent loop或证明任意scaffold都能自演化。脚本、输入/输出、所依赖的仓库/环境及修改后真实执行结果须共同保存，生成和自检不能替独立任务测试、权限与副作用检查；这些是本项目的执行要求，不是论文已实现的安全保证。受测强模型的局部收益伴随更高平均费用，较弱模型反而退化，50题组件消融也不证明普遍因果或稳定净收益。全部脚本生成/修复、reflection、执行失败、测试和回归均计费，单个patch与不做离线训练都不等免test-time compute；工具不可信、模型支持或净预算失配时，保留预制已验helper、原bash路径与独立验收，不由在线造工具批准生产自治或扩大执行权。
<!-- source-family:SF-2025-ARXIV-2511-13646 -->

若功能已在网站中实现，却没有可直接调用的稳定接口，还可先离线探索并实际演示，把trace拆为导航、抽取、UI与必要的agentic步骤，再将经验证等价的子链替成参数化URL。[WALT首版的受限制备分支](https://arxiv.org/html/2510.01524v1#S3)据此合成输入schema和测试、注册后重新执行，失败再修locator、参数范围或脚本；这恢复的是当前网站功能的调用路径，不是获得站点承诺的API或完整语义证明。来自同trace的测试会共享盲区，planner看见一次调用也不让内部多步effect成为原子事务，fallback重试不能替幂等与权限检查。较少在线steps须与每站探索/失败验证、全部内部操作、模型/检索和版本回归费用合算，已有网站与任务切片亦非全部优胜。布局、参数语义或副作用失配时，先重新观察并验收，保留原逐步GUI、官方API或人工路径；只有可信executor核当前状态、principal与effect后才可提交，不能由注册成功或一次工具自检授予开放网站可靠性。

<!-- source-family:SF-2025-ARXIV-2510-01524 -->

跨站复用还可以保留抽象operationtemplate，而丢弃原页面的ref：将skill与归纳时的accessibilitytree skeleton、slot描述和同义词一起保存，按当前任务文字及live布局检索，再先把指令值绑定到slot、后把slot绑定到当前相容role/name的control，未绑定项回原policy。[受限TIP分支](https://arxiv.org/html/2606.17645v1#S3)由这两次绑定适应不同field数量，不是原selector重放；结构同构仍不保证control-flow或字段语义相同，submit词匹配也不授业务提交权限。保存的template与当前页面/参数、两绑定结果和实际effect须共同验收，宏内多步不是原子事务或逐步取得新观察。其较少policy-facing LLMaction只在成功轨迹人口上计数，skill记零不等planner、检索/embedding、tree/匹配和全部primitive免费；主SR仍低于较强library，去gate亦可更省且近SR。库制备/在线Update、两次绑定、全部动作和独立outcome回归均计费；页面、意图或副作用失配时，保逐步观察、已验站点接口与人工确认，不由一次布局命中批准跨站语义等价、端到端加速或越权。<!-- source-family:SF-2026-ARXIV-2606-17645 -->

当许多问题专用函数被合成较少的库接口时，回归人口也要随接口迁移：保留原问题、实际求解轨迹、fragment与聚合后库项的对应关系，用这些问题逐项回放，失败再定位到相应cluster修订。[一条受限工具聚合分支](https://arxiv.org/html/2510.07768v1#S2)据此检查已有功能是否仍可被消费，而不只看库能否导入或检索描述是否相似；原问题能回放也不证明所有参数、新题或异常路径功能等价。应分别记录原功能覆盖、retrieval、选择、参数和最终解题结果，源问题派生的检索标签不能代真实执行成功，有限修订耗尽后仍入库更不能当验收通过。制题与标签审核、生成聚合、所有重试和工具执行、索引维护与独立新题回归都计费；人口、映射或功能保持不稳时，保留原fragment、小型已验库与显式失败，不由更高簇一致性、较少库项或同源题分数批准通用可靠性，真实调用仍交可信executor核权限与effect。

<!-- source-family:SF-2025-ARXIV-2510-07768 -->

复用目标也可以进入工具生成器的训练，而不只在生成后注册测试：对同站模板组取一页生成抽取脚本，让同一个程序在组内其他页面执行，以跨页标注质量而非仅 seed 页得分提供训练信号。部署时再让这份程序处理相似页面，减少逐页模型调用。这样把生成单元与执行单元分开，也把拟合当前示例和适应一组页面变成不同质量目标；URL 前缀或布局相似只提出分组，不能认证 DOM、字段语义或模板版本始终兼容。

[SCRIBES 的受限对照](https://arxiv.org/pdf/2510.01832v1)中，跨页目标可改善 holdout 而降低 seed 页得分，失败页合成训练也并非所有模型都更好；原奖励展开与 holdout 下标未闭，不照录成完整 recipe。字符匹配、评分超时外推和模型合成标签仍可能偏离真实抽取正确性，非空错误尤其不能靠“没有报错”放行。脚本执行仍由可信 executor 限制权限，并独立核输出字段与来源；少调用只有在生成、分组、全部执行、检查修复和训练摊销共同计价后才可能省费。模板漂移、语义或独立质量验收不合时，重新制备/验收或保留逐页读取、官方接口与人工路径，不由一次高分或成功执行批准开放网页可靠性。

<!-- source-family:SF-2025-ARXIV-2510-01832 -->

当工具封装网站操作时，稳定性还取决于网站是否承担外部接口的兼容责任。API 可直接包装成 typed function，GUI 路径也可由开发者录制操作、调试 locator，再参数化输入并返回结构化结果；但当前页面中偶然稳定的选择器不是网站承诺的 public ABI。[一个有限原型](https://arxiv.org/html/2602.17245v1#S4.SS1)提出由网站显式发布 stable-public-locator、把修改视为 breaking change，并以网站 domain 拥有 verb namespace；这是接口责任提案，不是已标准化或部署到全网的协议。100项人工核验任务、10项选出的 baseline 比较及仅成功子集的时延，不能证明开放网站可靠性或总体提速，security/permission 在原文仍是 open problem。包装、回归测试、网站版本与 locator 维护均有费用，权限和 effect-time 校验仍归可信 executor；缺少网站兼容承诺、页面漂移或 wrapper 行为无法核验时，应重新验证或回退经观察的原始 GUI/API 操作，而不是让 typed signature 自签语义、安全或执行许可。<!-- source-family:SF-2026-ARXIV-2602-17245 -->

为工具生产测试输入时，还可让静态源码路径只负责提出探索目标，再由真实执行反馈决定下一次命令和文件，而不把call graph中的边当已覆盖事实。[PILOT的受限CLI分支](https://arxiv.org/html/2511.20555v1#S3)优先选择候选函数，提供有界路径/源码context，以原生制备工具生成输入、执行后回读coverage；有限testattempt失败就换目标，不让按需读文件消耗与实际测试次数混成一份免费预算。脚本随后被另一个模型抽成fuzzer的参数串与文件种子，因此原脚本触达不自动认证转换后仍保持参数顺序、文件依赖和目标路径，消费端还应重新执行核对。Centrality与规则匹配是探索代理，不是全路径可达或最优选择，更多覆盖也不证明无漏洞；精细数值边界仍可弱于系统枚举。Callgraph/工具安装、所有读码/生成/试错、抽取与seed驻留、后续fuzz和独立复验均付费，同一fuzz时长不代全链同预算。图、转换或净覆盖费用不合时，保显式已验种子、原生枚举/字典及原执行路径，由可信executor继续限制命令权限与副作用，不由生成成功、可用命令或coverage升高批准任意shell安全和全面测试。<!-- source-family:SF-2025-ARXIV-2511-20555 -->

形式工具给出的反例还可以成为下一次实验的输入，而不立即视作设计缺陷或直接交给总结器：让受限child先尝试把它转成可执行testbench，再用simulation观察输入、内部状态和波形，把实际结果及未复制原因写进派生报告，供后续验证Agent消费。[DUET的有限流程](https://arxiv.org/html/2512.06247v1#S2)区分了反例、实验和报告，但提示禁止强制内部signal并不等于执行器已硬性阻止，报告引用log也不等逐条日志已核。复制失败保留Unknown；修改property以去除空性时，应另存原规范、修改理由和新的证明义务，不能以较多proven条目抹去语义变化。其单一私有design/十property结果同时改变prompt、工具和child预算，不独证实验思维的唯一因果或全面理解。全部child生成、失败仿真、formal求解、波形/报告及独立规范核对都付费；输入可达性、报告支持或净预算不合时，保原反例、原证明义务与人工/可信工具核验，不让一段实验叙述授权削弱规范或签发设计正确。

<!-- source-family:SF-2025-ARXIV-2512-06247 -->

当测试对象的dialect已有结构化规格时，也可先从TableGen提取CFG，再让受语法约束的模型生成程序种子交给fuzzer；custom format推断失败则退回generic格式。[Germinator](https://arxiv.org/html/2512.05887v1#S5)把规格、生成和变异反馈分开，但CFG不保证SSA、type或dominance，实际strict与LM判断的soft-valid种子也须分账；局部token mask并不自动实现精确的全程序条件分布。六个MLIR项目的五轮24h只支持该协议，88是stack去重及作者triage、40获确认而非88全获维护者确认；同fuzzer加种子的控制才更接近隔离seed路径。语法提取、模型生成/筛选、全部fuzz、驻留和triage均费，六分钟制种不等全轮费用。须绑定dialect/grammar、format fallback、模型与种子资格、fuzzer及崩溃身份；支持或净覆盖不合时保已验种子、原生格式/字典和真实执行，不由语法可生成、覆盖或崩溃数批准无miscompilation和生产安全。
<!-- source-family:SF-2025-ARXIV-2512-05887 -->

### 文档承诺必须回到真实入口与执行反馈

工具能被导入、训练题能回放之后，description 仍可能承诺入口实际到不了的功能。白盒检查与黑盒反馈是两种更新证据，既不是彼此等价，也不能让编辑后的文档获得执行或真值权限。

源码中存在某项功能，也不等于这个工具的实际入口支持它。Dispatcher可能不传递某个可选参数，下游分支因此始终不可达；直接把整个仓库摘要成description，会给模型一个不能兑现的能力承诺。对于实现可取得的工具，可以从注册/dispatch入口沿真实参数传播构造有界代码slice，只以具体调用路径可达的行为生成能力说明，再针对声明合成任务、执行并检查日志，移除无法验证或失败的声明。这里改变的是metadata的证据来源，不是将选择工具等同于授权执行。<!-- source-family:SF-2026-ARXIV-2604-07536 -->

这条路径增加代码分析、任务执行与description修订成本；LLM辅助剪枝可能漏掉可达行为，执行样例和LLM judge也不是完整程序语义证明，未展开的库或远端依赖仍在验证范围之外。受限MCP工具实验支持description与实际入口对齐可以减少误选，但没有证明注入被彻底消除或服务端始终诚实。实现、依赖或调用入口变化后需重新核验声明；实现不可得时保留人工维护、版本化的窄合同和外部outcome检查，敏感调用继续接受权限与effect-time校验。

实现不可取得时，工具文档还可以由 black-box 执行反馈更新，但学习单位应包含工具之间和调用阶段之间的依赖。孤立试探一个函数容易遗漏“前一次调用改变后一次行为”的约束；完整任务轨迹可保留这种状态与结果，再由编辑器提出描述修订。Offline 分支可以用训练任务的 gold 与执行结果生成局部修订并合并，online 分支只根据当前可观察的执行反馈迭代、描述不再改变时早停，不能把训练 gold 当部署输入。修订结果只获得版本化 metadata 的地位，不获得程序语义证明、业务授权或服务端可信身份。

执行轨迹、编辑与合并会增加探索调用和文档漂移的成本，反馈错误还可能使多轮描述固化同一个误解。[受限工具实验](https://arxiv.org/html/2602.15197v1)在匿名工具上改善较大，但参数已知时 GPT-5 accuracy 仅0.82→0.83；BrowseComp FullSearch 为21.8→22.1，同时平均调用9.3→9.5，较弱模型的分域设置中另一简单工具描述方法反而更好。原表题注的模型身份亦有错置，因此不能把单组 headline 当普遍可靠性或成本优势。文档应在独立任务与真实工具版本上重新核验，权限与 effect-time 检查继续由 executor 持有；反馈不足、行为漂移或修订无收益时，回退人工窄合同、澄清与外部 outcome 检查。<!-- source-family:SF-2026-ARXIV-2602-15197 -->

离线修订还应先区分哪一层消费者失败：工具未被检索到、进入候选后选错，以及选对后参数错误，分别对应检索摘要、选择描述与参数说明，不能用一份总失败列表任意改全部文档。编辑器读取当前三层状态及相应负例，提出有限add/modify/delete，再由给定验证集决定是否接受；[VGCO的受限分支](https://arxiv.org/html/2512.13860v1)据此缩小编辑域，但gold名称/类型/值及AST匹配不是effect oracle。其固定工具库、单轮协议是在相同answer/tool-list组内拆训练与测试，不是答案完全持出；分项乘积构造的FinalAcc也不是独立端到端执行测量。检索索引、三层文档、editor/consumer模型、gold与发布回归集应共同版本化，接受开发集上更好的编辑仍须另验新任务与真实工具行为。全部gold制备、搜索/编辑、索引刷新、失败验证与执行回归均付费；工具/人口漂移或独立回归不稳时保人工窄合同、原文档与外部结果检查，不由离线分数增加取得授权或生产可靠性。<!-- source-family:SF-2025-ARXIV-2512-13860 -->

## Tool Discovery 与选择

有了版本化合同，才讨论如何让模型看到正确能力。Discovery 先解决候选支持：需要的工具有没有进入菜单；selection 再解决在菜单中选谁。对于发送报告，漏掉联系人查询工具与看到它却直接按同名字符串发信，是两类故障，修复手段也不同。

将几百个完整 schemas 全部放入 Context 会增加 token cost、选择混淆和 attack surface。可以分层：

```text
task intent
→ authorized tool catalog retrieval
→ shortlist
→ schema exposure
→ model choice
```

Catalog retrieval 也必须 tenant-aware。工具版本变化可能让旧 Prompt 生成过期参数，因此 tool schema version 是 Context 和 evaluation identity 的一部分。

目录检索还可显式学习“当前没有匹配”，而不总把最高分项当可用能力：以本机app描述生成支持query，同时用当前目录不能支持的query–None训练retriever，在线返回有限候选的真实package标识、描述与分数，再由actor选择和实际安装状态检查消费。[一项受限移动Agent实验](https://arxiv.org/html/2509.03891v1)把无匹配/低分转入缺资源处置，并在资源取得后更新本机目录；None只相对于当时的目录与训练支持，不证明全世界没有能力，外部搜索摘要也不取得事实或下载授权。安装、版本、权限与真实package身份必须由可信执行侧核验，这是本项目的执行要求而非论文已有完整事务/安全保证；同query历史步骤可重用而近似历史只作提示，也不能越过当前状态验收。原开app的调用/动作数和局部检索计时不等完整任务收益，选对app亦不保证每个action正确；合成query/None、对比训练、检索/感知、目录刷新、安装与全部actor/验证/失败等待都计费。支持漂移、目录陈旧或缺权限时，保留静态allowlist、显式schema、当前GUI观察与人工确认，不以高score、历史成功或自动扩目录签发执行权。
<!-- source-family:SF-2025-ARXIV-2509-03891 -->

固定、可枚举目录中的 shortlist 还可以换一个接口：保留外层 Agent 执行链，将成功轨迹中可提取的 schema、当前状态与工具依赖特征，同 candidate identity 一起交给小型判别 head，逐候选评分，而不每次要求语言模型重读完整目录生成列表。[受限替代实验](https://arxiv.org/html/2602.16429v1#S4)支持这一分支，但成功解实际用过的工具集合只是模仿目标，不穷尽所有有效方案；新组合和目录漂移可能使压缩后的特征不足，需回退生成式 discovery 与显式 schema。Head 只产生 shortlist proposal，不接管版本、权限、前置条件或 effect-time 检查。成本须分别结算特征提取、合成数据、训练与刷新、逐候选评分和整链执行；局部 head 很快不证明完整 Agent 同幅加速，新增特征也不由跨 Agent 对照或 attribution 自证唯一因果。小目录、日志不足或无法核验状态时，原检索与直接生成仍合理。<!-- source-family:SF-2026-ARXIV-2602-16429 -->

工具很多且由不同 agent/server 打包时，能力检索可以同时索引两种粒度，而不让一份简短 agent 描述代表全部工具：将工具与 parent-agent 作为独立节点，以 owner 边绑定，先检索相关节点，再映回唯一 parent 作为委派候选。[Agent-as-a-Graph 的受限分支](https://arxiv.org/html/2511.18194v1#S3)还按节点类型重加全局 rank，保细粒度功能与 bundle 上下文；这不是多个检索列表相加的同一 RRF，也不由 parent 可定位证明权限、参数或真实调用可行。目录/owner 映射、embedding、原query或已给子步骤、候选预算/去重与type权重须共同冻结，权重最优不从同一小基准外推。受测协议以已分解步骤为主，表文/配置有口径差异，更多索引节点与较高 Recall 不认证端到端任务成功。建库/双粒度编码、全部候选和parent遍历、权重校准与实际参数/权限/结果回归都计费；描述、owner、召回或净预算不合时，保原 agent-only/tool-only目录、较宽已授权菜单与独立executor，不让相关性取得委派或effect权限。<!-- source-family:SF-2025-ARXIV-2511-18194 -->

大目录还可延迟展开 schema，而不先把所有定义挤进 prompt：初始只暴露搜索能力与高频工具，检索返回稳定 tool references，再按引用展开当前需要的完整定义。发现、展开与调用于是成为三个不同事件；缓存可保留未变化的初始前缀，但每次展开仍须绑定 catalog/schema版本并核真实授权。搜索增加一次步骤，也可能漏掉必要工具；目录小或工具几乎次次必用时，全量显式定义仍更直接。调用样例可以表达可选参数的组合习惯，却不能代替类型、业务语义和effect-time检查。[官方首版接口](https://www.anthropic.com/engineering/advanced-tool-use)支持这条分支，内部token/准确率结果不外推开放目录或全链成本。

延迟展开若仍要改写发给模型的工具声明，发现新工具时就会使原前缀失效。另一种接法把具体 schema 放进搜索结果，让发给模型的搜索和调用入口保持不变。[Qwen Code 的受限实现](https://github.com/QwenLM/qwen-code/blob/70edbf475e322d8b9e2d85fe63ff60a8668b5348/docs/design/deferred-tool-call-bridge.md#design)把两种身份分开：执行器先解析实际工具，按该目标判定权限、审批和调用钩子；回给模型的结果则保留桥接入口名与原调用 ID，以便与提案配对。核心、ACP 和无头入口须各自保住这条映射，调度不必相同，例如该版 ACP 的外层桥接批次仍串行。稳定声明不等于已绑定呈现给模型的 schema 版本：该实现未做这层绑定，目录变化后仍应重新取用并核验，无法确认时拒绝过期调用。搜索多一次往返，各入口的适配与验证也有成本；作者一次本地试跑观察到续轮缓存读取，未验证实际请求前缀逐字节相同或端到端提速。目录小或桥接不兼容时，完整声明和直接调用仍更简单。<!-- source-family:SF-2026-QWEN-CODE-0-24-2 -->

把工具交给代码消费者时，还要把“选中了哪个工具”与“知道怎样读取返回值”分开。即使候选和实现不变，stub中是否声明返回形状，也可能改变字段访问与后续组合；应在同一组任务上固定目录、模型与执行器，分别比较有无该提示，再判断附加router的增量。[受限code-mode对照](https://arxiv.org/html/2611.19123v1#S4.SS2)中的人工返回提示对两较弱受测模型影响较大，另一受测模型差额未显著；这不是runtime已提供标准outputSchema，也不证明加router必有收益。目录选择、stub/实现版本、提示制备、代码执行与失败重试均计费；返回合同不明时保留完整定义、类型检查与可信结果验证，不由更短prompt批准字段正确或实际effect。<!-- source-family:SF-2026-ARXIV-2611-19123 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-17519:start -->
大工具目录的 routing loss 应拆成 retrieval gap 与 confusion gap；平台需分别治理 candidate recall、semantic overlap、排序偏置与 clarification fallback。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-17519:end -->

### 候选可见、决策读出与可复用经验

下列 readout 结论限于相应受测对照，不表示所有选择错误都出在读出层。看见正确描述、受干预后改变选择，以及在无 gold 的线上请求中净改善，必须分开看。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-16364:start -->
tool-selection failure 常发生在 readout 而非工具定义未被注意；修复应区分 candidate visibility、decision readout 与 executor authorization。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-16364:end -->

描述已可见、甚至得到较高 attention，也不等于最终选对工具。白盒条件下，可以把生成后的 segment 统计与决策前信号分开，再用受支持的 attention bias 做有正反目标的干预；[受限工具选择对照](https://arxiv.org/html/2606.16364v1#S8)中，已知 gold 的修复是 oracle，真正无 gold 的候选选择还要受输出不确定性 gate 限制，且会伤原本成功的调用。尤其不能把 constrained name scoring 当完整工具正确：强制正确函数名仍可能破坏原生调用格式和 arguments，多轮中的同一 selector 也会反退。生成后能定位、干预能改变和线上能净改善是三份证据，不能用其中一份替其余签字。额外 forward、候选重评分、阈值/层位校准及完整参数和 effect 检查都计费，eager-attention 的局部均值也不授原高效 backend 或服务 SLO；信号、模型或调用协议失配时，保留原 native generation、较窄菜单与独立 schema/语义/授权验收，不让“看到了正确工具”取得执行许可。
<!-- source-family:SF-2026-ARXIV-2606-16364 -->

工具已可发现时，仍要决定给模型何种经验以及怎样花当步推理预算：在同一任务上分别比较具体成功trajectory/局部操作summary与抽象intent脚本，另比较强制逐项反思提示和从同一真实history提出多个候选再聚合。[受限tool-use对照](https://arxiv.org/html/2606.10875v1#S3)中具体经验常比抽象intent更有效，额外深提示亦可退，但这不证明实例永远更好或更多候选总获益；更难任务和部分模型中knowledge-only/其他聚合仍可更强。候选只是proposal，选定后才执行一个call，不允许用sampling名义并发真实副作用；权限、参数和幂等继续由原executor验收。经验来自训练GT、同模板拆分与已知toolset过滤仍限制迁移，温度与候选数变化也不是纯width因果。建库/检索、全部候选与聚合、调用和独立回归均计费；经验支持、质量或净预算不合时，保留原schema/docs、较窄可信示例和单次选择，不由更长解释、经验数量或总体均分批准可靠执行。<!-- source-family:SF-2026-ARXIV-2606-10875 -->

当同一工具被多个Agent消费时，还可把经验的维护者放到工具提供方，而不让每个consumer各积一份调用习惯：从实际rollout归纳去调用语法的trace，再以工具为中心保存affordance、失败边界与共用关系，另提炼跨工具策略；沿当前未覆盖处提出probe，经执行与verifier检查后更新，任务到来时才遍历相关图并压成guidance。[受限工具侧记忆对照](https://arxiv.org/html/2607.11126v1#S3)支持同tool的新实例及不同agent复用，不证明换API、权限或数据schema仍有效。可执行verifier不等完备oracle，归纳还可能丢条件；这份图应继承来源、tool/runtime与适用状态，而不能反向成为权限或真实effect的裁决者。共享减少重复探索，也扩大污染传播与重新验证责任，具体成功实例在窄任务仍可更合适。全部seed/失败rollout、probe/verifier、建图/更新、遍历压缩与独立新环境回归均付费，较少推理token不是生命周期净省；版本、前提或验证资格失配时，保原schema/docs、可信局部示例和重新执行核验，必要时隔离派生图，不由共享经验或多次尝试至少一成批准单次可靠性与执行授权。

<!-- source-family:SF-2026-ARXIV-2607-11126 -->

### 接口一致性要比较等价动作，而不是相同字符串

一套固定工具名在目录稳定时最容易部署；只随机改名增加训练样本，也不要求模型对等价接口作一致选择。若扰动构造时已知每个工具的对应关系，可以先把名字转换为中性ID，再让同一任务在两份改名、重排或加入劣化twins的接口上运行，把对应tool与none的动作概率对齐，而非强迫两边输出相同token。固定response重评分与两接口各自rollout的KL是两种成本；任务loss仍负责正确调用，分布一致本身不是能力或授权证明。

该路径需要推理侧canonicalization adapter把生成调用映回真实API，不能只在训练期遮名字后就期待任意原名稳健。[CIPR的有限对照](https://arxiv.org/html/2610.20576v1)只对tool/none施加一致性，arguments仍由任务loss学习；直接读取误导性swapped names仍可失败，部分任务绝对reward也低于原baseline。等价映射、双接口编码和额外rollout增加训练与接口维护费用，语义改变或更丰富动作未必能构造合法对应。映射不可信、参数或task outcome回归时，保留显式schema/allowlist、普通接口训练与执行验收，不用一致性KL替代effect-time authorization。<!-- source-family:SF-2026-ARXIV-2610-20576 -->

### Tool Exposure Reward 必须扣除随机候选集优势

检索器展示更多工具时，即使没有学到更好的路由，也会因候选集合扩大而提高命中机会。评价 tool discovery 应以随机基线或候选先验校正 information gain，再把校正后的增益归给 exposure policy；执行正确性仍由工具与 outcome gate 拥有。收益是避免“多暴露即高分”，代价是需要稳定的候选分布和更多对照采样；工具集合固定且很小时，普通 recall 仍可用。该机制只校正 exposure 价值，不证明被选工具安全或执行结果正确。

在 [Bits-over-Random 的定义](https://arxiv.org/html/2605.24660v1#S3.SS1)里，先把成功限定为候选中至少出现一个相关工具。若 `N` 个工具中只有一个相关，均匀不放回展示 `K` 个，随机命中率就是 `K/N`。用实际命中率除以它，再取以 2 为底的对数，每多一比特表示相对随机多一倍。举例说，目录有 100 项，展示 5 项时命中率 40%，展示 20 项时升至 80%；相对随机却从 `40%/5%=8` 倍降到 `80%/20%=4` 倍，即从 3 比特降到 2 比特。第二种展示找回了更多工具，第一种在更窄的列表里挑得更准，选哪种还要看下游能否用好长列表。若任务要求两个工具同时到场，就要重算“双命中”的基线，不能沿用“有一个就算”的分母。

<!-- source-family:SF-2026-ARXIV-2605-24660 -->

### 同功能 Provider 的选择属于运行时路由，不属于模型授权

只有一个实现时，模型直接选择 Tool 是最短路径；当同一能力由多个 Provider 提供，静态绑定又会把瞬时拥塞、尾延迟、可靠性和输出质量差异冻结进 Prompt。更稳健的分支是在已经通过 authorization 与 schema validation 的等价 Provider 集合内，由运行时依据实时负载、延迟、近期成功率、质量证据和预算选择执行者：

```text
authorized capability request
→ equivalent-provider set
→ live telemetry and policy filter
→ bounded routing decision
→ execution and outcome feedback
```

Router 只拥有“由谁执行”的调度权，不能扩大 Tool 权限，也不能把历史成功率当作当前结果为真的证明。它用额外 telemetry、探索流量和策略漂移风险换取更低尾延迟与更高可用性；样本稀疏、Provider 语义并不等价或高风险操作要求固定责任主体时，显式 allowlist 与静态绑定仍更可靠。任何收益都必须绑定请求分布、Provider 集合、并发、失败定义和质量 evaluator，而不能只报告平均延迟。

<!-- source-family:SF-2026-ARXIV-2605-14241 -->

可复用的执行者也可以先由离线搜索制备，而不在每个新请求上再让LLM生成一份算法：先按声明的输入特征区间形成若干训练负载，引导模型提出可替换的启发式模块，组合并筛成有限配置库；逐训练实例实际运行各配置，以较好者作选择标签，再用同标签实例的特征中心构造轻量selector。在线仅提取新实例特征、选择已备配置并真实求解。[一个有限求解器分支](https://arxiv.org/html/2509.12602v1)据此分开候选生产与配置消费，但性能标签分组不是天然问题类别，靠近中心也不认证该配置最快、结果正确或分布外适用。库、feature/归一规则、标签人口、solver和selector须共同版本化；编译通过、SAT/UNSAT等结果正确与成本目标分别检查，原性能表与timeout人口未闭时不采用其量化优势。全部模型演化/编译、训练性能矩阵、组合剪枝、特征读取和实际求解均付费，离线一次制备不等全流程只付一次生成，局部选择很快也不等端到端deadline。输入支持、配置语义或净预算失配时，保留固定可信solver、单一已验配置或受预算约束的重新制备，不让selector的选择权扩大执行权限，也不由免在线LLM批准普遍泛化和净加速。

<!-- source-family:SF-2025-ARXIV-2509-12602 -->

### 参数化 Tool 只优化稳定目录，执行权仍留在显式 Contract

把完整 tool schema 与示例放在 context 中，更新和审计都很直接；目录很长时，它又会反复消耗 token，并增加工具
混淆与虚构调用。对高频且接口稳定的工具，可以把每个工具编译成可加载的 parameter module，由 soft gate 按请求
选择或组合模块。Registry/loader 拥有 module identity、版本与撤销状态，gate 只提出选择；executor 仍必须依据当前
schema、authorization 和 effect-time check 决定是否提交副作用，参数模块不能成为隐式授权。

这条 fast path 减少长目录的重复编码，却把成本转移到训练、存储、加载、路由错误、模块冲突，以及更新或撤销不够
透明。高频稳定能力可以参数化；低频、动态版本或高风险工具仍应检索显式 schema，并执行 typed validation。当前
exact-v1 只在论文定义的 Stable ToolBench、BFCL 和训练设置中支持该机制，不覆盖开放工具目录、动态版本或生产副作用，
因此不能据此删除运行时 contract。

<!-- source-family:SF-2026-ARXIV-2605-29561 -->

目录稳定时，也可以只把**选择**参数化。[ToolkenGPT v1 §3–4](https://arxiv.org/pdf/2305.11554v1#page=4)冻结底座及原词表输出头，只学习附加的工具输出行 `W_tau`；生成某个已登记的关系工具 ID 后，再用该工具专属的上下文示例生成参数，由外部执行器调用。这样把整份目录的提示开销换成工具示教、新条目训练和分阶段推理，不省去选中工具的示例或参数验证。KAMEL 对照只覆盖最多 234 个已训练的关系，长列表提示基线受上下文长度限制；选中 ID 只是提案，不授权调用，也不证明任意新工具可用。<!-- source-family:SF-2023-ARXIV-2305-11554 -->

稳定目录的参数化还可以沿提案字段拆开，而不让一个adapter同时学工具名和所有参数：先以完整历史训练只在tool-name位置计loss的selector，再为每个工具训练给定该名字、只监督argument位置的adapter；运行时先选目录/工具，再加载对应参数生成器。[DualTune的有限对照](https://arxiv.org/html/2510.00229v1#S4)支持这条专门化分支，不说明两字段独立、名称选对就参数正确，或lossmask能代语义检查。底座、catalog/schema、selector与每tool adapter映射/版本应共同维护，工具新增时重验选择器及相关参数路径；切换权重也须核当前history/cache身份，不能默认旧KV无条件可复用。多次推理、adapter制备/刷新/驻留与切换、工具执行和全部回归都有费，较短目录不直接等净低延迟。ToolFit/judge与只读受测任务不签写操作或真实effect安全；目录频改、路由/参数或净预算失配时，保留显式schema、统一已验caller与原executor的验证/授权/结果门，不把本地部署或专用adapter当执行许可。<!-- source-family:SF-2025-ARXIV-2510-00229 -->

高频工具序列还可用显式历史图提出下一调用，而不训练新的selector权重。将已执行tool及参数依赖记成节点/子图，按最近工具窗口检索历史路径，以历史频率和当前memory intuition与候选工具描述的语义相似度共同打分；候选过阈值后，先从依赖链、再从当前环境state回填参数，必要参数未齐或置信不足便交回LLM。[AutoTool的受限分支](https://arxiv.org/html/2511.14650v1#S4)因此改变的是本步选择消费者：它可旁路一次LLM选择，不是先预执行再等原actor发出同一调用，也不是把命中值直接当环境观察。每环境仍需Adapter解释动作/输出/state；历史参数存在或list中随机取值不证明当前语义正确，工具schema、参数lineage、当前前置条件、权限和执行后的真实结果须另验。

图可随成功/失败更新，却不能把负频率、置信式或“高置信”名称当作已归一概率与稳定学习保证；原文对增权/减权及非正值guard未给一致完整recipe，本次不照补。错误context参数、冗余动作和向不支持对象过泛化均已发生，回LLM不撤销此前effect。所测子目标progress不是全任务成功，部分模型/环境会退步；限制旁路比例、不连续旁路及给ReAct另加失败恢复也共同改变收益，不能把少LLM调用唯一归图结构或当无损。全部在线轨迹/失败试探、图维护/语义编码检索、Adapter工程、参数回填与LLM回退、实际工具执行和独立任务回归均计费；token表数量级冲突不补零，缺baseline完整墙钟不授生产净速。目录/状态漂移、参数支持或净质量费用失配时，禁旁路或提高阈值，保原ReAct/Reflexion、较简单Ngram及可信执行检查，不由齐参、历史频率或省调用批准越权动作、所有新域零工程与成功保证。<!-- source-family:SF-2025-ARXIV-2511-14650 -->

参数模块也可不是替外部工具编码目录，而是在同一轨迹内改变后续生成的policy：分别训练能力adapter，再让模型用native load/offload调用交还或选择权重，继续消费共享的保留history。[受限权重动作分支](https://arxiv.org/html/2610.26847v1#S2.SS3)一次只激活一个adapter，runtime验证alias与当前active状态，只有成功切换才改变后续policy；失败或no-op不能当已换能力。参数隔离能避免直接覆盖其他adapter，却不保证跨模块调用、被截短history或全任务行为无遗忘，固定stage路径甚至可优于自由选择。resident weights只免重复传输，换policy后仍需用新weights重算保留history的KV，不能把逻辑共享context当物理cache可直接复用；训练曝光、模块存储、调用与切换、prefill重算及全任务评价都计费。此处是内部policy选择，不是给外部effect授权；接口或净质量/成本不稳时，保留固定stage、单adapter/已验静态组合或原Agent，并独立核最终工具与答案。<!-- source-family:SF-2026-ARXIV-2610-26847 -->

### Discovery Frontier 可以修订，但不能授予执行权

一次检索失败不一定是“没有能力”，也可能是初始任务表达过窄。修订检索状态是候选恢复，不是执行权升级；新的候选仍要回到同一份合同与权限门。

一次静态 shortlist 在目录小、接口稳定时最容易审计；开放工具生态中，早期 query 或 intent 解释错误会让真正需要的 tool 永远不进入 schema exposure。一个 bounded revisable discovery state 可以为每次 probe 保存 query/intention revision、返回的 tool identity、尝试结果、预算与 parent；并行分支只拥有 proposal，retrieval controller 去重和合并 frontier，executor 仍逐项验证 schema、version、authorization 与 effect dependency。<!-- semantic-body-binding:SF-2026-ARXIV-2605-02411 -->

可修订 frontier 能恢复早期漏检，却增加模型调用、探索噪声、过期 tool memory 和尾延迟；弱 base model 还可能让迭代搜索放大错误描述。Catalog 小、风险高或版本不可可靠追踪时，应回退静态 allowlist 与显式 typed schema。exact-v1 只支持 StableToolBench、所测模型与预算，不证明 retrieval score 可以授权工具，也不提供开放生态的安全保证。

### 工具检索需要表达集合依赖，而不只是独立相关性

按 query 对每个工具独立打分，在工具少、调用彼此独立时最简单；复杂任务却常要求一组互补能力共同出现，例如一个工具产生的对象必须被另一个工具读取，或两个调用共享同一前置状态。独立 Top-k 会选出多个语义相似却无法组成可执行链的工具，也无法表达“这组工具一起可用、单个都不够”的高阶关系。

Set-level retrieval 可以把候选工具集合视为 query-conditioned hyperedge，同时预测集合大小与成员兼容性。它改变的只是 discovery proposal：Executor 仍须逐项验证 tool identity、schema/version、权限、前置状态与 effect dependency，并在执行前构造可检查的 action graph。Hyperedge score 不能替代 authorization，也不能证明工具输出正确。

集合建模用组合可执行性换来更大的搜索空间、共调用数据依赖与 cardinality calibration；新工具、权限变化或 action schema 漂移会让历史超边失效。缺少可靠组合证据时，回退独立工具检索，再由确定性 schema/dependency expansion 补齐必需成员；工具集合很小或调用真正独立时，普通 Top-k 仍更透明。exact-v1 的 ToolBench 结果不证明 learned hyperedge 能跨长尾域或动态 catalog 保持有效。

<!-- source-family:SF-2026-ARXIV-2607-25718 -->

有限schema预算还可以先消费沙箱里的能力测量，再决定接纳哪些组件，而不只预测相关或兼容集合：逐component执行受限试题获得utility估计，在明确到达次序与budget合同下按online-knapsack阈值提出接纳。[一条受限功能发现分支](https://arxiv.org/html/2510.16499v1)分开了“能力测过什么”和“现在允许占用多少预算”，单项utility却不证明组合可用、权限合法或未知任务仍有效。应保存component/schema版本、沙箱与试题人口、估计误差、到达顺序和实际接纳，不能从竞争算法名称补全未闭的预算伪码/定理前提。Schema长度也不是全费用：沙箱执行、测试制备、全部候选估计及后续调用与独立effect验收均付费。工具、支持或预算失配时，保原相关性检索、确定性依赖检查和硬预算，必要时缩小集合或询问，不让高utility取得恶意工具安全或成本Pareto的认证权。
<!-- source-family:SF-2025-ARXIV-2510-16499 -->

组合监督也可以来自数据合成阶段被拒绝的候选，而不只来自成功共调用：保留合成器对技能组合的拒绝记录，再在给定 query 的候选池中比较将它放入共享向量召回目标，还是作为 cross-encoder 的分级排序标签。一条[受限 skill 检索分支](https://arxiv.org/html/2606.03565v1)把被拒组合中的 partner 放在 ground-truth 与普通候选之间，而不是全部当作零相关负例；在其固定配方下，分级信号改善 reranker，但加入 bi-encoder 的 InfoNCE 候选池略退。共享表示在不同 query 下同时被拉近与推远，只解释一种可能的几何压力，不证明所有双塔目标都不能学习组合关系。<!-- source-family:SF-2026-ARXIV-2606-03565 -->

验收还要把独立排名、整组覆盖与真实执行分开：要求 top-m 恰好容纳全部 m 个标注成员，只是一项离线集合指标，不证明这些 skills 当前能共同执行或具有权限。同一 top-20 候选池内重排也可能提高整组靠前的比例、同时损失较宽截断下的覆盖，不能用一个集合均值宣布无损路由。合成拒绝标签、人工审校、两阶段训练、全库编码与在线重排均需计费；标签依赖模型判断，或 query、catalog 与执行环境已变时，应保留独立相关性检索、显式依赖检查与真实任务回归，不把离线兼容代理变成执行许可。<!-- source-family:SF-2026-ARXIV-2606-03565 -->

工具集合的 discovery 还可来自不同 subtask 或检索反馈产生的多个 query。若按每次命中加性累计，同一工具反复被找回会直接累加权重；一条融合支路只用该 tool 在任一列表中获得的最好 rank 汇总，不把重复命中次数直接当作额外支持。这不消除更多尝试获得极值的机会偏差，更不保证各 subtask 公平；须绑定原始 query/subtask、尝试预算、retriever 与 catalog revision。ToolQP 的局部 peak-rank 对照还低于 multi-view/reranker，不能授普遍最佳或免费高效。Query planning、各次检索、teacher/训练与汇总都计入费用；融合只改变候选发现排名，权限、schema、dependency 与执行正确性仍独立核验。预算或域变化下保留普通 Top-k/RRF、原 query 及确定性 dependency expansion，不从检索覆盖认证可执行链。

<!-- source-family:SF-2026-ARXIV-2601-07782 -->

最小权限也不等于当步最有用：多个工具都可执行时，还可用当前已知变量、目标变量和工具前置条件/产出合同搜索一条到目标的路径，只向模型展示这条路径的当前前沿，而不提前展示整条未来工具链。[受限菜单对照](https://arxiv.org/html/2606.06284v1#S4)把暴露选择与参数生成分开，前沿收窄可减少选择负担，却不发现环境中的真实因果；单调累积变量与唯一gold链也不能代表删除effect、等价替代解或现实权限。合同缺失、状态不确定或工具失败时，过窄菜单可能阻断恢复，应区分目标已到与找不到路径，保澄清/诊断或较宽检索集合；这些是采用边界，不是原实验已验证的鲁棒扩展。合同制备、路径搜索、状态跟踪与全部调用/回归均计费，仍由可信executor检查参数、权限和真实effect，不以更少暴露工具批准执行。<!-- source-family:SF-2026-ARXIV-2606-06284 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-16813:start -->
tool filtering 应从 goal-state 因果必要性生成最小可见集合，同时由 executor 保留完整授权；检索相似度不能成为权限。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-16813:end -->

这里的“因果必要性”须相对于已声明的目标、前置条件和候选路径理解，不是从相似度恢复真实世界因果，也不保证存在唯一最小菜单；规格不完整或等价路径未知时，仍要保留扩大候选与澄清的出口。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-18051:start -->
复合请求的 skill routing 应先分解子目标，再检索 skill，并生成带依赖边的 execution DAG；top-k 平面列表不能表达 prerequisite/resource linkage。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-18051:end -->

分解还可以读取当前目录的反馈，而不只在任务被切好后检索：先按子目标召回可用skill，将其有限描述作为hint再次分解，改变下一轮的粒度与检索条件，再用I/O、类别或关键词提出依赖图。[受限SkillWeaver分支](https://arxiv.org/html/2606.18051v1#S4)由此把分解器与目录绑定，但step count相符不等步骤语义正确，类别召回也不等真实API可组合；mock executor的设定成功率不是实际外部调用结果。有限hint集合仍可循环，Jaccard和轮数上限只定义停止，不授语义收敛或更多轮单调改善；按分解正确人口的后验比较也不能替全人口归因。应共同保存目录/实现版本、hint/分解修订、依赖及真实前置条件，由executor逐调用核类型、权限、effect和终态。全目录压缩之外，二次分解、检索/验证、失败调用与回退均计费，retrieval局部毫秒数不等端到端SLO。Hint缺能力、循环或执行不合时，保固定分解、原工具说明/较宽检索与澄清，不让结构DAG或少tokens批准可执行性和已恢复缺失技能。<!-- source-family:SF-2026-ARXIV-2606-18051 -->

仓库分析的路由还可读取“这个符号当前已知什么”，而不只匹配工具描述：维护identifier及其dependency状态，对known与unknown符号分别取得所需上下文、分配分析，把工具读取与返回的依赖写回同一状态，再回收本步不再需要的上下文。[受限代码审阅分支](https://arxiv.org/html/2510.12186v1)让分析对象、工具读写和可见context成为显式接口，而不是用专家数量证明覆盖。符号解析、repo revision、依赖/摘要来源与分析结果必须绑定；缓存里已知仍可能是错的或陈旧的，回收文字也不删除代码事实，不能由路由成功保证soundness。应分别验依赖支持、真实调用/回写、审阅结论与最终patch/原任务，缺少独立路由消融时不把全部改善归于该接口。索引/解析、全部分析/重试、状态维护和独立软件回归均付费；符号身份、上下文或结果不可信时，保完整source、静态保守分析/原小工具链与人工复核，不由更少context或缓存命中批准无漏审和安全acceptance。
<!-- source-family:SF-2025-ARXIV-2510-12186 -->

## 模型输出只是 Proposal

候选工具已可见之后，还要把用户意图绑定到当前对象与参数。先看共同的数据路径，再展开长期偏好、歧义澄清、抽象意图、受约束读出和程序反馈等分支；这些分支都只改善提案，不接管最后的 effect commit。

例如前一步已查到对象，再次搜索和请求写入都能通过格式校验，但前者可能只是在兜圈，后者可能还缺一次确认。[ToolGraph](https://arxiv.org/html/2606.23112v1#S4)从工具声明建图，用成功轨迹估计转移偏好，并据历史检查循环和写入前提。训练时对齐相近状态或共同前缀，在分叉处筛出 161 对动作，沿用部署时的图提示做偏好优化。这样学的是在那些条件下下一步偏向哪条边，不是授予写权限。Qwen3.5-9B 在四域 375 项任务中的收益集中于部分域；建图和偏好对已用同一题集的轨迹，基线只有一次、图方法有三轮，不能外推为未见任务的稳定收益。<!-- body-source:SF-2026-ARXIV-2606-23112 -->

典型 data path：

```text
raw model output
→ parse
→ schema validation
→ canonicalization
→ authorization
→ policy/business validation
→ optional approval
→ execution
→ result filtering
→ observation
```

Schema 可以拒绝缺字段、错误类型或非法 enum；semantic validation 还要检查金额、目标资源、环境、时间窗口和当前状态。Authorization 必须使用真实 principal，不接受模型生成的 `tenant_id` 或 scope。

工单提案可包含 T-42 的稳定标识、拟写入的处置说明、来源引用，以及最近一次实际读取的工单版本。参数合法不等于可以执行：可信执行器要用经过认证的主体检查当前写权限，并让提交端对指定字段和版本前置条件作检查。若工单已被他人更新，不能靠替换一个版本号硬过；需要回读，再判断刚才的提案是否仍适用。调用超时也不等于拒绝或失败：应保留操作标识和未决结果，待权威状态给出结论。

写前还要问：谁会看到这段说明？工程师可以读值班手册，也可以改客户可见的工单，但这两项权限并不允许把仅限值班人员的条款转述给客户。即使字段本身仅内部可见，更新通知也可能把摘要发给外部订阅者。应按[第 72 章的最小披露原则](../part-06-ai-infrastructure/72-security.md#最小披露从敏感字段到实际接收者的可见视图)，分别核对字段和通知实际会向哪些人展示哪些文字、引用或摘要。当前提案不能获准披露，或无法确定接收范围时，不提交；改用允许分享的依据或措辞后，要按新提案重新核验。

### 偏好、当前观察与意图澄清

这三类输入的职责不同：偏好帮助表达，当前观察支持字段取值，澄清补上尚未确定的用户意图。把“以前常发给 Alice”补成当前收件人，或把旧草稿状态当作现在的发送前提，都会在 JSON 合法的同时破坏任务语义。

用户历史还可以训练一份 context–data-type 偏好预测器，再把高置信预测交给 LLM 作为 proposal 的先验；这与让模型自行记住偏好不同，也不等获得授权。[受限权限偏好研究](https://arxiv.org/html/2511.17959v1#S5)的协同过滤/ICL 混合在覆盖率与错误放行间取舍：提高阈值后的较高条件准确率伴大幅拒绝预测，不能拼成所有请求的安全率。经过 privacy priming 的假设问卷、同用户回答划分不验证新用户/新工具或长期真实行为，错误先验也可能被 LLM 继续遵从。敏感 history 的收集/保留、预测与 ICL、用户确认及撤权/执行隔离都付费；低历史量、跨域漂移、阈值未独立校准或高风险数据时，返回明确询问和保守默认。偏好推测只拥有建议资格，真正读取/外发前仍须由当前用户与受信权限门批准，不能以预测“他大概愿意”替不可逆访问授权。<!-- source-family:SF-2025-ARXIV-2511-17959 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-24941:start -->
Memory 也不能绕过这条边界。长期记忆中的成本、耐心或风险偏好即使与当前任务无关，仍可能通过隐式 steering 改变 tool arguments；简单相关性提示或关键词过滤只能缓解，不能证明偏好没有渗入字段。更稳妥的控制流在 proposal 前执行 memory-to-field relevance gate：只有与当前 intent、参数 schema 和授权边界相关的 memory 才能影响字段，并记录从 memory entry 到 tool field 的 lineage。

双路径检查或 memory-masked 对照会增加延迟，也可能压低合理个性化；关键词重叠和 latent steering 则可能继续绕过过滤。高风险字段应使用 typed default、澄清或人工确认，必要时完全屏蔽 memory 后重新生成。现有实验只证明所测 Agent/tool 环境中的 drift，不能把过滤器写成通用安全保证。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-24941:end -->

调用前的来源依赖还可以扩成显式intent接口，而不只约束长期memory：每份被消费的命题记录source、integrity、age和path标签，intent把action、arguments、target与机器可读的`just.uses`共同交给授权门。[B-I-P的受限设计](https://arxiv.org/html/2512.06914v1#S3)将来源保证、证据强度和动作风险分开，缺失或无法核实的依赖按低信任处理，低信任不得驱动高风险sink，高信任的高风险动作仍需相应人工授权。关键前提是依赖记录保守覆盖真实消费、所有高风险effect都经可信门；非空模型自述、单调聚合器或漂亮trace并不实现这些前提，更不证明命题为真或全非干扰。标签/新鲜度维护、依赖保留、风险分类、policy检查、人审和安全日志均费；本文没有独立部署benchmark可授普遍防御率。依赖无法覆盖、来源过期或存在绕门通道时，保窄工具/隔离、拒绝与明确确认，不让一份自称可信的justification替真实principal签字。
<!-- source-family:SF-2025-ARXIV-2512-06914 -->

用于前置检查的事实还应有明确更新权，而不由模型从长history重建当前状态：将成功read工具的原JSON按固定schema写入observed snapshot，生成时给模型一份确定render，准备改变环境前再以这份记录核ownership、entity-state、支付或参数grounding等已编码条件。[LedgerAgent的受限分支](https://arxiv.org/html/2606.20529v1#S3)特意不把write返回直接当新状态，写后仍须重新read；它保存已观察部分，不是append-only事件日志、长期记忆或未观察事实。Gate只可allow、要求模型revise或block，不自行补记录、修参或完成任务，未编码条件与不要求显式证据的缺项仍可能漏过；同一旧snapshot分别核多个call也不提供事务原子性或消除并发陈旧。原四次pass-all测试保留部分域退步，structuredAPI/固定user模拟不授开放对抗compliance。Snapshot额外context、全部重读/尝试、schema与predicate维护及最终环境验收均计费，没有新helpercall不等零token；证据、freshness或规则覆盖不足时，保原receipt、重新观察/澄清与受控人工路径，不由合法参数或ledger存在批准真实effect与全局状态正确。
<!-- source-family:SF-2026-ARXIV-2606-20529 -->

图形界面的动作若没有完整的可执行 precondition，可以在真正提交前让单独的语义检查器读取当前画面、任务、历史和拟议动作，预测该步是否有助于任务进展，而不只比是否完全复制参考轨迹。[OS-Oracle 的受限对照](https://arxiv.org/html/2512.16295v1)用可进展而非唯一路径的标注，给出单步测试读口。这里的 critic 只是可撤回建议，不拥有真实 principal、操作批准或结果状态；自洽理由及判定一致都不能代外部观察、授权与写后验证。应保存当前画面/历史、平台身份、建议/判定、允许修改的有限范围及尝试次数，把离线动作识别与在线进展、重试和实际副作用分开。受限在线比较中部分 critic 反退，多次重采增加机会和费用也改变可比性，不能由离线最好或末步通过授每步正确。采集、标注、判分、所有重试与真实状态核验均费。证据或授权不足时停止提交、请求确认或依照已验 deterministic 条件，不让图形相似、语言理由或单个模型判断批准高风险效果。<!-- source-family:SF-2025-ARXIV-2512-16295 -->

请求意图的软解释也不能自行扩大执行范围。“帮我看一下”可以要求定位原因，而非授权修改；给模型留下“上下文似乎包含实施要求”的文字兜底，可能反被它引用为动手理由。[同模型、同二进制的小样提示对照](https://github.com/MoonshotAI/kimi-code/pull/4450)观察到这种差异，但删去兜底后的局部改善不构成跨任务权限保证，清理自己生成文件的提示仍有漏例。提示应明确区分解释、诊断与行动，真正的资源scope与副作用仍由executor检查；边界不明时先说明发现或请求确认，不能让模型的意图推断替真实principal签字。额外检查、澄清与状态核对均付费，也不应借清理要求删除来源不明的用户文件。<!-- source-family:SF-2026-KIMI-CODE-OCT27 -->

类型与enum先固定在schema里，适合稳定接口；若合法值来自当前数据库列，固定词表却可能既漏掉现有值，又允许库中不存在的值。一条[受限声明式程序分支](https://arxiv.org/html/2509.20208v1)先解析程序与表引用，必要时将CTE结果物化到会话临时表，再把被引用列的distinct值构成Literal或List[Literal]返回类型，以此生成解码约束；数据库支持因此在生成前进入候选构造，而不只是生成后报错或给出修复建议。这个支持集只说明该列当时可提供哪些值，不保证问题的真实答案在其中，更不授查询或工具权限；会话、表/列身份、归一化和约束版本须共同绑定，执行时仍回原schema、业务与真实principal检查，这是本项目的运行要求而非论文已证明的并发协议。TypeHints与实际约束解码须分别评价，合法输出仍会错，较大模型也有反退；受限程序计时不包含完整parser、检索和数据库制备，且backend不同，不能由局部执行更快推出净服务收益。列枚举、CTE物化、AST/type到regex、索引与缓存、所有模型调用及语义回归均付费；支持缺失、数据刷新或约束失配时，保留明确无匹配、澄清、较宽原生成与独立验证，不让动态词表自签事实正确或执行权。
<!-- source-family:SF-2025-ARXIV-2509-20208 -->

缺失参数的repair也可能改变目标本身，而不只是修正格式：先检查action、device与index，缺index时按历史最常用设备补齐，再把派发记录写回history，会让未经确认的猜测继续强化未来默认值。[ASTA的受限分支](https://arxiv.org/html/2512.12769v1#S3)中，light1存在并可执行，不证明这次“开灯”就是指它；历史频率、schema通过与本次用户意图/权限是不同证据。应将补值保为proposal，保存原指令、缺项、所用history及补后参数，必要时先澄清再交可信executor，不能让成功派发自证猜测正确。该系统另用CPU/温度/网络阈值路由local/cloud，但人工扰动触发的43/37人口不认证自然最优平衡；80语音中ASR、正确命令及二者同正确各有不同分母，100%到execution unit也不等全输入正确修复。全部ASR、metrics/router、两路生成、repair/history、实际设备与独立intent/effect回归均付费；高负载、歧义或净质量失配时，保原缺项/确认、固定可审路由与未提交proposal，不由常用设备、合法JSON或某段网络latency批准真实动作和全链SLO。<!-- source-family:SF-2025-ARXIV-2512-12769 -->

参数通过类型与范围检查，也不证明自然语言意图已被稳定转换成数值。“略微增加”适合低风险探索，却没有天然固定的增量；一项[受限语言到动作测量](https://arxiv.org/html/2605.21827v1)在给定当前配置、确定性后端与同一Haiku模型时，观察到强度词折叠、随起始配置变化以及容量边界附近的动作模式切换。因此工具合同还应显式保存原指令、起始状态、单位和被提议的数值变化；需要精确控制时，先确认数字或可接受区间，再交给执行器核业务约束。这是由局部反例得到的接口设计推断，不是模糊语言总会失败的定律；实验没有人类基线、无词对照或跨模型验证，当前状态也不是模型自主从工具读得。澄清、配对状态测试与调用预算仍有成本；意图不能确定时保留未提交proposal或询问用户，不能由JSON合法性替用户签署定量行动。<!-- source-family:SF-2026-ARXIV-2605-21827 -->

意图尚未唯一化时，还可把“问什么”作为有成本的信息请求，而不总是多问一轮：先按可见 schema 构造工具与参数候选，估计某问题的不同回答会怎样划分候选，再比较回答后最佳动作的价值与当前最佳动作，扣除交互和重复询问费用。一条[受限结构化澄清分支](https://arxiv.org/html/2511.08798v1#S3)用这份近似价值选择问或执行，并以预算界定停止；均匀工具先验、参数独立近似与确定性回答分区不是已校准的真实用户后验。预算耗尽后执行当前 best 只是一种策略，不是安全拒绝：高风险 effect 仍须独立确认，意图不清时可保未提交或转人工。模拟用户及合成歧义中的较少问题不证明真实用户疲劳下降或总调用最少；候选构造、用户模拟/训练、全部提问和执行回归均计费，价值或支持失配时保显式参数确认与原小工具链。
<!-- source-family:SF-2025-ARXIV-2511-08798 -->

候选分区还可以来自可观察的行为，而不只来自对参数的猜测。[ClarifyGPT v1 §§3.2–3.4](https://arxiv.org/html/2310.10996v1#S3.SS2)用同一个受控纯函数样例比较候选输出：若它们对空列表分别返回零和空值，就向用户确认空输入应如何处理，而不是为某个实现投票。这类比较只适用于隔离、有界且无副作用的测试，既不授予真实工具执行权，也不替代独立功能验收。覆盖不足或候选一致却都错时，若意图仍不确定就直接询问；候选生成、测试和问答都要计入成本。<!-- source-family:SF-2023-ARXIV-2310-10996 -->

询问的价值还取决于接收者是否把“为什么此时来问”作为信息，而不只是界面上有没有ask按钮。若人私知reward、Agent私知候选动作质量，Agent选择询问本身会改变人对动作的后验；允许人据此最优纠正的可信通信，与假定询问不携带信息的myopic监督，是不同协议。[一项受限协作bandit分析](https://arxiv.org/html/2607.00155v1#S4)由此给出在某些信念/成本区域中，缺少可信询问信号会留下本可避免伤害的例子，不证明多问必然安全或少问更优。结论依赖固定基础proposal、有限且持续的private types、独立context与可最优纠正的人；二值off-switch的区域另有符号和独立belief等条件，不能外推POMDP或长期战略Agent。提问/等待、纠正与真实损失仍付费；应显式保存询问可见性、回答/纠正规则、双方信息与成本，而非让近似value-of-information替可信通信签字。协议或后验资格无法确认时，保留明确参数确认、未提交proposal和独立高风险审批，不从有监督入口推导已获得安全保证。
<!-- source-family:SF-2026-ARXIV-2607-00155 -->

澄清还应按缺口类型改变请求，而不把每次不确定都送成同一语言问题：文字的known/missing槽决定问哪项，视觉检测结合blur/裁边等规则提出重采，手势与单目深度构成的ray则提出被指对象及crop。[受限多模态澄清分支](https://arxiv.org/html/2511.08971v1#S3)把补意图、补观测与重建指代分开，几何交点、VLM类别或格式合法都不自动是真实指向。薄/反光目标与误检测可漏触或误触，zero-shot也不免各模型制备；模拟用户、图像grounding和演示不等真实任务完成。全部LLM、depth/detector/seg、提问/重采等待、校准与失败回归均计费，几何小于400ms不能替含秒级语言路径的E2E时延。缺口、指代或预算不合时，保显式描述/preview和人工确认、较窄原观测与未提交proposal，不由summary取得物理effect许可。
<!-- source-family:SF-2025-ARXIV-2511-08971 -->

即使校验器能为每种可能解释找到一条合法路径，也不能据此批准一个实际调用。比如用户没说明目标环境：对测试环境合法的调用，不一定对生产环境合法；两者都存在合法方案，不表示可以随选一个。若仍想在不询问的情况下执行，就必须找到**同一份**补全，对当前事实和授权尚容许的每种情况都成立。没有共同补全且缺失信息会改变授权判断时，先用无副作用的证据查询或向用户确认；剩下的情况仍不可判定就拒绝执行。[有界形式化与对照](https://arxiv.org/html/2612.06620v1)解释了这两个量词不能交换；证明依赖可列举的事实和策略模型，不保证真实世界没有遗漏的约束。<!-- source-family:SF-2026-ARXIV-2612-06620 -->

### Abstract Intent 需要有界解析为 Primitive Tool

“发送这份报告”是高层意图，“向已确认的联系人发送某版草稿”才接近可执行动作。Resolver 可以补动作层的结构，却无权改变任务目标、猜测缺失身份或宣告整个任务完成。

Planner 直接生成 primitive typed call，在工具少且目录稳定时最透明；异构工具库扩展后，高层意图可能没有
单个 schema 对应。若参数修复、语义近邻替代和复合分解都塞进 planner，就会把局部 action grounding 与全局
完成判断混在一起。一个条件分支把 action 分成 executable primitive 与 abstract intent：registry 已匹配则
直接交给 executor 做当前准入与执行；否则 resolver 只在当前 action 范围内 repair arguments、substitute tool 或 decompose 为 lower-level
calls，再把规范化 observation 返回 root planner。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-13228:start -->
resolver 不得输出 `Finish`，root planner 保留 evidence-sufficiency，executor/policy 仍在 effect time 验证并
提交真实调用。层级 grounding 降低 planner 对 primitive inventory 的耦合，却新增错误 substitution/decomposition、
递归循环、预算膨胀、tool metadata 维护与 context pressure；更多调用不等于更多有效证据。小型稳定目录应继续
使用 direct typed call，无法唯一 grounding 时必须返回 typed failure、请求澄清或人工处理。现有证据限于受测
Qwen3.5-9B、MVTL 与三项 video-QA full-system evaluation；baseline 的 preprocessing/runtime 并不完全同构，
也不证明高风险副作用安全。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-13228:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-21751:start -->
让同一个模型同时提出优化结构并填入数字、实体与索引，在问题规模小、命名稳定时最直接；但结构正确不代表 binding 正确。文本到优化系统应把变量与约束 schema 同外部结构化数据分开：模型只拥有结构 proposal，确定性 binder/checker 解析实体、单位和索引，solver 检查数值可行性；真实业务动作的提交仍由 executor 按当前授权决定。这样把“会建模”与“绑定无误”拆成可独立验证的两层，也不让求解成功越权为执行许可。

外置 binding 增加 schema、解析器、数据文件和一致性测试，也会暴露原先被端到端生成掩盖的缺失字段。exact-v1 只覆盖作者的 Text2Opt 任务、模型和 OOD cliff-shift 实验，不证明开放实体或生产求解的形式安全；binder 无法唯一解析时必须拒绝求解并请求补充信息。小型、固定且已验证的问题仍可保留端到端路径，但 solver/checker 验收不能省略。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-21751:end -->

若结构本就由专家固定，模型也可以不再提出公式，而只识别实例涉及的component并抽取fields。一条[受限建模分支](https://arxiv.org/html/2511.02364v1#S3)由已识别component激活抽取任务，补入图中定义的全部先决任务，优先细粒度任务并抑制重叠general parent，再按依赖顺序把前驱JSON传给后续抽取；固定constructor据此生成变量、覆盖关系与公式。这份闭包只保证已知图上的任务支持，不发现未识别需求、缺失模板或错误field；原研究中已识别约束仍可抽空、数值也会误解，JSON可解析和拓扑有序都不能认证业务语义完整。固定构造只到LaTeX，后续仍用LLM转成solver代码，故还要分别检查原需求→fields→公式→执行的对应，不让正确中间式替最终实现签字。应版本化专家图/三类资源、触发与被抑制任务、字段来源/Unknown、构造器与代码生成/solver，并以独立约束和原需求回归验收；只比最优目标值相等不证明整个可行域或所有约束等价。专家制备和更新、全部识别/抽取调用、解析与固定推导、后续codegen/求解及人审均付费，小规模人工实例的成功比例不授通用生产可靠。图支持、字段或执行映射失配时，保留显式缺失、请求澄清或人工补字段，退回已验证模板/直接建模与独立checker，不让固定公式或闭包取得真实业务提交权。

同一调用跨 adapter、renderer 与 shell 时，还须比较 receiver 真正解析出的动作，而非两侧字符串是否相等。可沿每个 hop 用接收方自己的 parser 产生 executable、ordered argv、control flow、cwd／env／stdin 的非执行 witness，定位 first divergence，再仅修该命名 hop、固定 reply 重演以检验归因。[IntAct 的受限路径审计](https://arxiv.org/html/2610.04375v1)保的是 emitted tool contract，不证明用户目标正确、witness已经执行或后续 hops 全部无错；首个坏 hop 还能遮蔽后续缺陷。有限注入中只有部分实际改变动作，拒绝也不等恢复原动作，原始提案错误与域外 rendering 仍在。逐hop解析、witness、重演与独立 effect 验收均计费；parser或语义映射不受支持时保留原始记录、显式失败及经验证的窄 typed path，不让自动修复替代 authorization、真实执行回执或完整路径正确性。<!-- source-family:SF-2026-ARXIV-2610-04375 -->

坏表达尚不能证明原本想执行什么；可以在确认环境未改变的retryable失败后，先重新选择并验证一个canonical operation及全部typed arguments，绑定当前contract身份，再只允许后续realization改写表达。[受控MCP/CLI对照](https://arxiv.org/pdf/2610.34298v1)以shared validator/compiler/executor固定能力，表明相同能力仍可因presentation、表达和feedback产生不同后续轨迹；这不是实际shell与远端MCP的普遍排序。修复准入须同时满足contract未变、解码后operation/每个参数与commitment相同且当前状态仍有效；不满足或预算耗尽退普通retry，不能把格式合法当保住语义，更不能从坏text推原latent intent。额外selection、realization和一次correction都付费，CLI某些配置token反升，少量correction机会不授通用恢复率；状态变化、semanticcommit不可信或无独立effect验收时保原记录、重新规划与硬权限门，不把承诺保留当任务正确或副作用可重放。<!-- source-family:SF-2026-ARXIV-2610-34298 -->

若同一次生成必须同时容纳自由文本推理与可解析调用，格式干扰可以先通过拆开生成接口处理，而不是不断修补混合字符串。[一个受限Agent实例](https://arxiv.org/html/2507.06396v1#S3)先让模型产生自然语言Thought，再以另一轮只生成typed ActionSpec，并为具体模型配置响应parser；这是两次模型调用与类型消费者的配对，不是把推理文本当成已获授权的action。两阶段和parser同时改变的对照不能证明其中任一项独占收益，未调用工具减少也不等参数正确或任务安全。额外prefill、生成、解析与重试均计费，Thought仍是未验证的模型输出，后续schema、语义、权限与effect-time检查不能省略。模型输出约定变化、两阶段漂移或净预算不过关时，保留已验证的单次typed调用、明确格式失败和原executor硬门，不因JSON合法就提交副作用。
<!-- source-family:SF-2025-ARXIV-2507-06396 -->

多语言 query 还会让意图理解与参数的执行表面分离：选对工具、理解地点，也可能把参数值写成 backend 不接受的另一语言。固定英文 schema/值约定的[受限 tool-calling 对照](https://arxiv.org/html/2601.05366v1#S4)分别测 query-understanding error 与 value-language mismatch；前翻译、后翻译和提示约束只缓解部分后者，还会引入语义漂移，低资源语言甚至更差。因此，将 canonical 执行值与用户可读显示分别绑定并独立验收，是由该接口边界提出的工程要求，不是论文已实现的生产协议；翻译不能替代 schema/semantic validation，也不能授执行权。多语言转换增加调用、值映射与回归成本，含义无法保真时应澄清、回到已验证的 typed 输入或拒绝高风险 action，不能用一项总体准确率合并两类失败。<!-- source-family:SF-2026-ARXIV-2601-05366 -->

在固定、可枚举的 routing/schema 中，还可以把序列化负担从模型移给确定性软件：模型只生成紧凑代码，本地 decoder 再重建完整 JSON。它减少重复字段与分隔符，却不自动保留决策语义；代码含义对某个 backend 不稳定时，重建出合法 JSON 仍会路由到错误分支。因此应分别验收格式、route correctness、状态保留与完整记录可用时的延迟，而不只比较 token 数或首 token 时间；partial record 不能授权执行。<!-- source-family:SF-2026-ARXIV-2604-01235 -->

受控跨 backend 配置实验观察到，压缩与本地重建可以降低生成成本，同时损伤路由正确率，不能选出跨 backend 的统一最优模式。该实验没有完整拆开压缩表示、重建与所有预算因素，格内稳定性区间也不是线上用户总体置信区间；其格式/路由/状态联合事件下界更不是下游任务成功率。固定 schema、紧凑代码和 backend 已成对验证时可用这一分支；接口变化、含义歧义或高风险操作时应回退直接 typed output，并保留业务、权限和 effect-time 校验。

编辑既有JSON时，缩短输出还可以靠只提出patch，而不重写整份对象；但数组下标随插入或删除漂移，后续路径可能指向另一个元素。一条[受限结构编辑分支](https://arxiv.org/html/2510.04717v1#S3)先将数组元素转成稳定key字典，另用顺序列表表达展示次序，再由确定性软件应用patch并还原数组。身份与次序分责降低位置漂移，不让操作任意交换：同key连续两次replace仍取决于先后，删除parent与写child还会改变可应用性。Key唯一性、基准revision、元素存在和顺序列表须共同验收，旧snapshot产生的patch不能直接取得当前提交资格。Op/path命中、patch可执行与最终值符合原意是三项检查，合成gold或只读内容的judge不能替代不应变化字段的独立回归。完整输入、fewshot/示例选择、键/顺序转换、验证/应用及失败恢复均付费；少输出token不免更长prefill，output-only价和外部TPOT估算也不证明全链更快更便宜。身份、次序或语义失配时，保原对象、可信diff/完整重写与人工确认，再按原executor权限提交，不由稳定key批准交换律、事务或无损编辑。

<!-- source-family:SF-2025-ARXIV-2510-04717 -->

有限决策还可以不经逐字段自回归生成：caller 预置带 decision placeholders 的固定 skeleton，把合法候选映成单 token，在普通 causal shift 对应的前一位置读取 native logits，再由确定性 serializer 写回结构。训练只在这些 decision 位置做 full-vocabulary CE，推理才限制到合法候选；后一个字段可见前面的 placeholder，却不见前一答案，因此单 pass 不等字段独立、顺序不变或整组决策一致。argmax、Boolean 概率和分数期望各有消费者，合法 softmax 向量也不自带校准。<!-- source-family:SF-2026-ARXIV-2610-22131 -->

[Intern-Decision 的有限对照](https://arxiv.org/html/2610.22131v1)支持这种 typed-decision 读出分工，不认证开放 schema、一般 GUI 行动或纯接口带来的全部准确率收益；其固定短输入、单卡延迟也不包含 planner、network、browser 或饱和并发。候选映射、decision 训练、全部输入 prefill、校准和独立一致性检查都付费；字段强依赖、候选不可枚举或跨字段约束未通过时，保留原 typed generation 与逐步反馈。serializer 只负责记录，不接管 executor 的权限和 effect gate。

**按实际请求形态校准阈值。** 单独判一道题和把它与其他题打包，不应默认沿用同一阈值。[Decision 2 的迁移说明](https://aistudio.google.com/docs/decisions-api#calibration-migration)指出，即使问题间不交叉注意，增减同批问题仍可带来分数偏移；升级还可能改变置信度所表达的量。先按实际部署的题型、打包方式和置信度定义复测，重点看阈值两侧和 abstain 是否翻转。校准不明时，保留已验配置或明确拒绝给分；通过阈值仍不等于授权工具执行。<!-- source-family:SF-2026-GOOGLE-DECISION-2 -->

将重复工具决策压成一次typed读出时，还要问收益来自接口、训练，还是候选先验。[一项同next-hop的受限消融](https://arxiv.org/html/2610.25985v1)固定probe与训练，只把全目录换成node-conditioned选项便回收大部分收益；使用相同node信息而不遍历图与图声明候选近似持平，因此不能由动作图存在宣称学会了规划。经微调的较大模型也接近typed encoder，较强准确率不是接口自身证明，轻量读出在所测batch1模型读出上主要保计算成本优势。选项包含日志动作、top1跟随日志与真实任务完成须分验；原记录缺少tool-result正文，teacher-forced agreement不能评价新动作后果，按不同state key得到的modal agreement也不是同分母的绝对信息上界。应保存状态rendering、候选构造、训练和校准身份，计入语义编目、全部输入、lookup与升级后的模型/工具费用；状态别名、未知动作或置信门失准时保留更完整计划与observation、原工具Agent或独立执行验证，不从毫秒级读出或小段高置信命中批准整体替代。<!-- source-family:SF-2026-ARXIV-2610-25985 -->

有限选择也可以发生在host已经决定当前leaf任务之后，而不接管整份计划。[LeafSkill的受限分支](https://arxiv.org/html/2610.32412v1)先检索task–action templates，再枚举当前接口的admissible action strings，按typed对象与任务中的具体身份绑定；小selector读取当前leaf、局部观察、合法动作及这一request的候选描述，选择打乱的局部ID或abstain，resolve后再检查合法集合。不允许自由生成命令，空集合、旧映射或未知ID则把同一未改node交回host；分解、恢复与完成仍由host拥有。有限合法性不证明动作符合意图、环境真实或用户授权，检查与effect之间也仍须原executor管理。Selector不看全祖先计划，兼容增库只免固定skill标签重训，不会自动添加新grammar、binder或action语义。绕过部分binding的all-negative OOD对照只有很低fallback，说明不能让学到的abstain代确定性资格；更大library虽在共同成功子集节省更多host tokens，整体成功却可下降，不把不显著当等价。九个交叉run配对复用三次重复，不是九份独立任务；双成功host费还须与全任务成功、失败和小selector开销分报，异tokenizer不能相加作净价。全部来源轨迹、抽取/索引、selector训练、绑定/选择、hostfallback与升级回归均计费。合法集、对象身份或意图支持不足时，保原host和重新观察/澄清，不以更少大模型调用或候选命中批准计划完成与副作用。
<!-- source-family:SF-2026-ARXIV-2610-32412 -->

### 随机策略需要真正的 Sampler State

让模型在文字中随机选一个合法动作，在探索只需要粗略多样性时很方便；但业务要求按指定概率分配动作时，token decoding 的随机性不等于语义动作的目标分布。不同动作可以共享前缀，答案位置和标签也会影响概率；加入历史后，边际频率看似均匀仍可能存在相邻样本排斥或周期性。因而模型提出“左移20%、右移80%”与执行器确实按此采样，必须分别验证。<!-- source-family:SF-2026-ARXIV-2604-06543 -->

一种可审计的分工是模型只提出合法动作集合、概率参数和用途，可信sampler负责分布校验与真正采样，并拥有algorithm/version、entropy或seed、stream/counter与重放状态。Seed用于复现时，不应把每次调用重置为同一个seed；需要独立stream时，也不能把模型生成数字或粗粒度时钟当成可靠entropy。Sampler返回的动作仍要经过业务、权限和effect-time检查，随机选择不增加授权。跨调用状态与并发stream管理增加持久化、同步和重放成本；低风险、无需精确分布的文本探索仍可直接用模型多样性，而高风险随机决策或仿真应使用受控采样工具。

[受限采样实验](https://arxiv.org/html/2604.06543v1)支持这条分工的动机：所测模型直接生成uniform/Gaussian样本有偏，history和批生成也不保证独立；模型模拟PRNG或转换外部随机输入可以改善某些设置，但有计算成本与复杂转换失败。作者没有验证通用生产sampler，sandbox固定seed也只是可能成因。拟合检验未拒绝目标分布，不是证明每次动作已符合它；部署仍需分别检验边际、时序依赖和并发stream。Sampler state属于执行器，长期用户/知识Memory仍由上一章管理。

### Tool Name 的选择时点与合法性是两件事

在末尾的 JSON 字段上强制工具名属于合法集合，可以消除集合外名称，却不能保证选对工具或生成正确参数。另一分支在 reasoning 开头先提议候选工具名与关键参数，再在短预算内生成调用，让后续推理围绕一个明确选择展开；这只是模型的 provisional routing，不是执行或授权 commit。受限 function-calling 对照表明，先选择与后置约束会形成不同参数生成路径；插入一个已选 prefix 也可能改变继续生成的分布，不能把“名字合法”当成整次调用正确。<!-- source-family:SF-2026-ARXIV-2604-02155 -->

提示模板不等于 grammar constraint，所测 200 题里最终未出现集合外名称也不是形式保证，reasoning trace 仍出现过非法名；更细 sweep 的 free-form 短预算还可能优于该模板。先选后想会减少无边界探索，也可能锁定错误工具，因此应分别比较错选合法工具、非法名、参数错误和实际 outcome，按 backend/task 校准预算。小目录、直接输出已可靠时无需增加阶段；目录不明或高风险动作仍由显式 schema、权限与业务 Gate 决定是否执行。

合法名称与正确参数之外，还要区分工具功能是否变化。若底层功能相同，只重命名 tool/argument identifier 或改写 description，系统可能暴露的是接口记忆而非新功能适应；训练可以随机化这些表面身份，并以保留语义的改写扩展支持分布，评价则冻结底层函数，单独测名称、参数和描述扰动。这不是对任意新工具的保证，语义改写本身也需核验；registry revision、真实执行结果与授权 Gate 继续决定调用能否提交。<!-- source-family:SF-2026-ARXIV-2601-18631 -->

若训练history几乎只有成功返回，只换工具名字仍不能教会模型面对错误后该恢复还是停止：可在已验轨迹中插入可恢复的异常并监督下一次修正调用，另在确认无替代路径的fatal状态监督拒绝，同时把保义的名称与文档扰动作为独立数据分支。[受限轨迹增强对照](https://arxiv.org/html/2607.01084v1#S6)因此改变反馈之后的训练支持，而不只是输入字符串；暂时空值、接口迁移与真正不可解必须分开标注，普通tool正文中的重定向文字也不因此获得可信权限。各分支的局部收益不证明内部“理解”唯一因果，训练后部分扰动任务相对闭集仍退，较高拒绝率也未独立排除误拒；单真实API替换不认证开放工具世界。全部扰动生成/审核、训练、rollout、恢复与原任务/拒绝回归均计费，失败信号或替代路径资格不清时保原调用记录、当前schema与服务端硬门，允许澄清/Unknown/人工处理，不用学得的停止行为代替实际任务可行性与effect验收。<!-- source-family:SF-2026-ARXIV-2607-01084 -->

当功能与权限不变、只是模型持续生成目录外名称时，还可以反向适配展示给模型的schema，而非立即微调权重：按组件功能说明采样多个名字，用字符编辑距离下的邻域密度选代表，再将模型输出通过版本化映射还原到真实工具/参数。这不是简单选最高频名称，采样集中度也只是假设的熟悉度proxy，不能证明名字确实出现过预训练，或名称相近便语义相同；映射、冲突及含义保持须由真实API合同另验，生成别名不能获得授权。

[受限schema重命名实验](https://arxiv.org/html/2510.07248v1#S3)只在所测小模型与英文工具接口提供局部收益，部分multi-tool或与SFT组合的指标反退；Clean工具选择、条件于选对工具的参数识别与真实执行不是同一成功率。候选生成、字符串比较、映射维护及完整调用回归都有费用，大目录和非拉丁文字还需重新校准。接口或净收益不稳时，保留原schema、人工窄别名或普通接口训练，仍由executor验证参数、权限与effect，不以较少非法名字批准任务正确或安全。<!-- source-family:SF-2025-ARXIV-2510-07248 -->

### 编译器反馈可以前移，但仍是受限 Authority

当参数从短 JSON 扩大为程序，类型和格式检查也扩大为编译、测试与形式工具。关键不是把这些工具的结果合成一个通用“通过”，而是保持每个 checker 只认证自己实际检查的性质。

先完整生成程序，再调用 compiler/test 并修复，是最通用的黑盒路径；当 grammar 可处理时，constrained decoding 也能提前排除语法错误。但后置诊断会浪费已经生成的 token，并把错误起点埋在长输出中；另一方面，任意 prefix 通常还不是可编译单元，不能直接交给编译器。

折中控制流是把中间输出视为 provisional proposal：由 sealor 把 partial output 补成临时可编译单元，compiler 只拥有 syntax/type diagnostics，harness 根据诊断与预算决定 bounded rollback 或 rewrite，模型再继续生成。这样可把权威反馈前移，却不把 compiler 提升为任务正确性裁判，也不要求白盒访问模型内部状态。

代价是频繁 compiler call、语言特定的 sealing 规则、rollback state 与重放成本；涉及 future definition 的长依赖还会让临时补全失真。后置 compile/repair 仍是跨语言、低频生成的合理基线，而 compile success 不能替代 functional、security 或 outcome verification。

若结构已有metamodel，生成前还可先用确定性模板建立class骨架，把自然语言操作规格绑定到指定method，再只让模型补行为、经AST合并允许的方法/import/helper并编译有限重试。[iEcoreGen](https://arxiv.org/html/2512.05498v1#S2)把结构producer与行为proposal分开；prompt禁止外部改动不代合并完整性检查，压缩去docstring与依赖docstring引导的交接未闭时不拼完整执行recipe。二十个人工扩写小系统、每题五sample仅给相应pass@k/compile结果，同源LLM测试不成独立功能oracle；小模型compile仍退，单最佳模型消融不识别全部模型因果。应保metamodel/spec、目标method身份、压缩/模板、AST允许写集及前后版本，计全class调用、失败重试、编译测试和独立需求回归；身份、交接或功能不可信时保完整骨架/人工方法、原compile-repair和可信tests，不由可编译或受限合并批准需求正确和无幻觉。
<!-- source-family:SF-2025-ARXIV-2512-05498 -->

模块生成还可以先把可见依赖与并发责任写进规格，而不让模型从整仓库隐式推断：用type/pre/post/invariant及必要算法描述功能，以Rely导入依赖接口、Guarantee导出本模块行为，先生成和检查顺序逻辑，再按独立的lock前后条件补并发。[SysSpec的受限分支](https://arxiv.org/html/2512.13047v1#S4)还将变更组织为规格DAG，从leaf的新结构/接口向上生成，最后在root接回原接口。它改变的是上下文、生成顺序和变更传播的合同，不是把结构化自然语言变成形式证明；未声明alias/布局消费者也不会被DAG自动发现，root接口声称等价不提供在途请求排空、state迁移或真实原子部署。生成器与另一LLM检查者可有界重试，完整版本仍须回原要求和真实unit/regression/并发测试验收；若assistant按同一feedback修spec，须保原义务、各版spec/code及允许改变的范围，不能让更弱规格自证成功。两个模型也可能共享遗漏，局部模块通过不批准集成并发或持久安全；原FUSE/inmemory原型不含crashconsistency，有限人工模块和feature测试不授任意系统正确。全部人工规格/依赖维护、两阶段生成/失败重试、审查/编译缓存、部署与独立功能/状态迁移回归均费；合同缺失、复杂共享状态或验收不可信时，保人工固定接口、较窄改动/原实现与可信tests，不由短spec、DAG root或高通过率批准无人安全演化和净省开发成本。<!-- source-family:SF-2025-ARXIV-2512-13047 -->

自动形式化还要把statement的可编译性与原自然语言的一致性分开：先检查syntax/elaboration，再让独立的一致性判断提出修订，修订后必须重新跑syntax；namespace/import整理改变文件布局时，还须把诊断行号映回具体原候选，不能让前一轮通过替后一版本背书。[ATF的受限分支](https://arxiv.org/html/2510.06857v1#S3)中的临时`by sorry`只帮助elaboration，不是原命题已证明，两个LLM一致也不是忠实翻译的证书。有限误判/漏判、负例阈值口径张力与人核可见模型解释的条件仍保留，不采用未闭筛选recipe；全部模型审阅/修订、Lean重检、布局回执、训练与独立语义复核均计费。版本、位置或语义不可信时，保原NL与未修候选、真实checker和人工核对，不由syntax通过、修订次数或DPO偏好批准数学正确性。<!-- source-family:SF-2025-ARXIV-2510-06857 -->

若输出需要携带可证明规格，还可把代码、规格与本次checker反馈视为同一个可撤销搜索个体：先以不同prompt生成C，再基于原需求和自产C生成ACSL，保留syntax/WP较好的parent，交叉其反馈并概率性修订，每次改变后重新验证。[AutoICE的有限分支](https://arxiv.org/html/2512.07501v1#S4)拓展的是候选与反馈搜索，不使两个boolean组成的最高fitness成为原自然语言已满足的证明。Code与spec共同变化尤其要保原需求/固定外部义务；较弱或空spec可能容易证明，prompt要求忠实不等硬约束，unknown/timeout也不证性质为假。调用数预算还须区分期望与硬上限、单次attempt与内部多次提案，更多parent/gen和verifier往返并不总改善。应保存每个code/spec revision、checker/prover设置/状态、parent来源及完整失败成本，分别验规格忠实、义务通过和真实功能。全部teacher/造题、LLM种群/交叉与mutation、编译/WP求解与独立原意/执行回归都付费。规格、搜索或净预算不合时，保人工固定contract、原候选/较小搜索和可信tests，不由高WP率批准无空性、完整C安全与严格同成本净速。
<!-- source-family:SF-2025-ARXIV-2512-07501 -->

跨语言迁移还可把原source与派生的逐行自然语言spec并列保留，先修spec的对齐，再按已有测试反馈选择下一轮读取哪一份，而不让一次文字解释永久取代源码。[BabelCoder的受限分支](https://arxiv.org/html/2512.06902v1#S3)中，LLM alignment与passcount只决定这份候选状态，不能形式证明spec忠实；两种输入可能共享遗漏，同一测试反复选winner也不是独立验收。Target实现可以提出corner输入，再回原source执行取得期望值，但这个oracle仅相对于原接口/行为，不能把原bug、print-vreturn、舍入或测试框架转换自动认证为真实需求。应共同保存source/spec及修订、所选输入和测试人口、原source执行结果、compiler/runtime诊断与修复范围；编译、局部定位和scanner告警各有权限，均不签全语义或软件安全。部分语言对与累计组件仍会反退，全部spec生成/对齐、测试执行/转换、编译重试、人工接口修订与独立跨语言回归都付费。参照、接口或覆盖不稳时，保原source/明确需求与可信tests，回到较窄人工迁移或原compile-repair，不由更多agent、更高测试通过率或可读spec批准任意程序等价迁移。
<!-- source-family:SF-2025-ARXIV-2512-06902 -->

需要运行前后检查时，合同本身也可先由模型提出：读取自然语言需求、函数signature与必要context，生成precondition检查和postcondition断言，再包装真实调用。[受限合同生成分支](https://arxiv.org/html/2510.12702v1#S3)把“代码是否满足候选条件”与“条件是否忠实且充分表达需求”分成两层；生成器不能同时签发后者。有限时限的符号搜索未找到counterexample、甚至返回Unknown，不是全状态soundness证明，mutation检出也不覆盖任意错误实现。原需求/实现、候选pre/post、搜索状态/超时与独立reference须共同保存，区分不必要地拒绝合法输入、漏掉错误输出和真正发现bug；reference/真precondition只在评价可用时不能搬作部署oracle。模型生成、wrapper执行、符号/随机测试、修订与独立语义审查全付费，部分post-only对照仍可更好；条件不可信、搜索不完备或调用高风险时，保人工合同、真实tests/独立review与原executor权限，不由没有反例、较多mutant被杀或可运行断言批准需求正确和软件安全。
<!-- source-family:SF-2025-ARXIV-2510-12702 -->

需要证明某个 bug 确实存在时，工具也可检查一份可达坏执行的 witness，而不只尝试证明所有执行都安全。一条[受限 incorrectness-logic 分支](https://arxiv.org/html/2607.11611v1#S4)让模型逐步构造 thread、heap 与 trace 断言，再由可信 proof checker 验证从声明的初态存在满足坏性质的执行；没有找到这份证明，不能反推软件无 bug，逻辑的 completeness 也不保证 Agent 能搜索到它。证明仍相对于语言语义、坏性质和有效 library specification：把允许全部迭代并发的 axiom 交给实际分块库，可能得到当前配置不可实现的路径；错误 axiom 也可能漏掉真实路径，不能以 kernel 通过替代映射审校。人工植 bug 与预先确认可证的正例只展示构造成本，不给自然代码的 precision/recall。语义/合同审校、逐步 proof search、checker 与失败调用及真实配置回归都付费；映射、spec 或证明支持不足时保候选、Unknown、真实测试与人工复核，不让存在一条坏路径的证据冒充全程序安全、故障频率或现实 effect 已发生。<!-- source-family:SF-2026-ARXIV-2607-11611 -->

功能反馈也可以由另一条实现路径产生，而不让模型自己的解释兼任参照：从同一C/C++规格分别生成LLM HDL与传统HLS HDL，按函数边界、固定bit宽和显式I/O拆分后，在相同测试刺激下比较两路输出；模块通过后仍重新检查顶层，并用模块边界信号与backward slicing提出差异来源，再将input/expected/actual回送修补。[受限HDL分支](https://arxiv.org/html/2511.16395v1#S3)把参考生成、差分观察和修补选择分开，却不使HLS成为原规格真值：两路仍共享C语义/工具支持，LLM改写的HDL testbench也有人工核验成本。

有限刺激下一致不是形式等价，子模块通过也不保port、valid、状态和时序集成正确；不同实现的cycle/transaction对齐与内部信号对应未闭时，不补唯一比较/回滚配方。所测12任务的最终simulation pass率仍全部低于100%，综合面积/功耗改善亦非流片实测或设计过程净省费。全部分解/spec与人核、HLS参照/两路仿真、编译修补、边界日志/slice、各轮LLM及独立集成功能回归都计费。位宽、状态、对齐或覆盖无法验收时，保原规格/成熟HLS、人工testbench和更保守的模块/顶层检查，不由golden标签、较短HDL或局部PPA批准无人功能正确与物理安全。<!-- source-family:SF-2025-ARXIV-2511-16395 -->

反馈前移还可以依赖模型学习的**执行模拟器**，但它与真实 compiler/runtime 的权威不同。让模型预测程序执行结果、诊断可能错误，再有界修订程序，可以把部分反馈压入单个模型调用；模拟结果只是一条可错的 observation，不能因为看起来像执行 trace，就当成程序真的运行过。训练出的自执行能力与提示里加入“请模拟执行”的 scaffold 也须分开，模板本身可能反而降低质量。<!-- source-family:SF-2026-ARXIV-2604-03253 -->

该分支节省外部调用，却新增模拟器与代码生成的相关错误，原本正确的程序也可能被错误反馈改坏。受测单文件竞赛代码中的真实执行 oracle 更强，不能外推到多文件仓库、环境依赖或安全性质。无法可靠执行时可用模拟器提出测试与修订候选，仍由真实测试或独立 verifier 决定采用；已有可用 compiler/runtime、成本低或副作用高时，后置真实执行继续是更可信的旧路径。

真实运行反馈也需要一份可消费条件，而不是把更长trace直接交给模型。面对复杂仓库的build依赖，可以先在独立workspace中以原project的local dependency复现问题，成功后才选择普通函数做AST instrumentation，采集真实call/input/output；复现不成则回到静态分析。不可序列化参数只记录带type的placeholder，未instrument的closure、macro或test函数也属于观察缺口，不能把placeholder当实际value、把没有trace当路径没有执行。[受限Rust对照](https://arxiv.org/html/2602.22764v1)将workspace与Trace分开消融，支持这两层接口的局部增量，但作者备份/恢复与语义保持声明不认证任意代码无副作用或线程安全。每题4美元API预算、初build约40秒与每次Trace约12秒编译是不同费用，API账单下降不证明整体更快；插桩改变行为、build失配或覆盖不足时保留原source、未观测项和真实测试，回退静态分析/人工复现，patch仍需独立功能与安全验收。<!-- source-family:SF-2026-ARXIV-2602-22764 -->

程序分析的反馈还可能先经过模型摘要再被工具消费，而不是直接来自原程序。面对跨函数调用，一条受限路线先保留带条件的自然语言callee摘要，到caller需要时再解码为points-to与内存effect，或用模型提出接近系统API的函数抽象；这能推迟展开，却也把遗漏alias、副作用和条件的风险带入分析状态。[LMPA的原始提案](https://arxiv.org/html/2508.21454v1)明确尚需新的中间表示与summary精化操作，没有给出已实现的soundness或收益验证。传统分析的保守候选只能作为待精化上界，不能证明模型删掉的事实本来不存在；每次kill或effect压缩的条件、依赖与独立语义校验，应由实际consumer另行验收，这是本项目推导的接口要求，不是原文已实现的协议。摘要生成、双向转换、调用图与验证都付费；语义无法闭合时保留原事实和传统保守分析，或人工复核，不能用自然语言更简洁、LLM自检或编译通过批准下游安全结论。
<!-- source-family:SF-2025-ARXIV-2508-21454 -->

提案输入也可以比最终执行对象小：面对多文件设计，从未覆盖信号向可控制输入递归追踪依赖，保留跨文件相关片段供模型生成刺激，并把协议固定流程留在模板中，只允许模型填指定slots。这个slice是生成上下文，不是已证明等价的新设计；刺激仍必须回原始DUT模拟，不能以在删减对象上通过替代原系统覆盖。依赖解析、slice重建、协议库、生成与多轮模拟均付费，语法修补也不恢复遗漏语义；有限协议/六设计的code coverage和人工waiver不等functional正确性，排除人工IR/planning的局部加速不能写端到端无人验证。依赖或协议失配、验证不足时，应保留原设计、完整输入、人工IR及原模拟/功能断言，不让压缩后的context签发执行真值。<!-- source-family:SF-2026-ARXIV-2605-04704 -->

代码提案的修复还可单独训练一个小consumer：大generator先出程序，静态validator不通过时才交repairer，以静态通过和参考AST相似的混合reward训练；混合权重再随batch通过率改变。[SLMFix的受限分支](https://arxiv.org/html/2511.19422v1#S3)将生成、检查与修复分责，却也使静态通过的错误语义完全绕过repair。Schema存在、编译成功和AST相似都不等真实任务/业务正确，语义代理的漏项、额外错误项与零编辑约定未闭时，不能照补完整scorer。应保存原意图、generator输出、validator规则/诊断、repair版本与reward人口，再独立执行允许的测试并核副作用；静态与语义目标有真实取舍，小repairer也非全部语言/指标更好。全部合成/teacher、validator、PPO/critic及失败修复和独立执行回归均计费；检查覆盖、语义或授权不足时，保原程序/可信compiler与tests、Unknown或人工核验，不由较高staticpass和较少参数批准执行与功能保证。<!-- source-family:SF-2025-ARXIV-2511-19422 -->

工具目录中有不同符号引擎时，可以先分解子问题并提出类型，再选择相应solver、生成形式输入、求解并翻回答案，而不让同一段自然语言直接进入所有引擎。[受限的LLM-Symbolic分支](https://arxiv.org/html/2510.06774v1#S2)把路由与形式化分开，却不能让高routing accuracy替后者签字；没有适当solver而回落neural模块时，返回值又不继承形式求解的权限。共享Memory中的module ID只组织传值，不证明子问题、依赖或答案忠实原意，拼接独立题全对也不是已验真实依赖DAG。应保存分解/类型、所选引擎及版本、原问题到形式码的映射、求解状态与最终翻译，分别检查失败人口；仅保可运行teacher码作SFT也可能保留语义错误。全部路由、形式化、求解、共享状态和翻译/修复、训练与独立原题回归都计费，随机router消融若同时换输入不能单归路由因果。类型、映射或预算不可靠时，保单一已验solver/直接推理、原文与人工澄清，不由确定性engine或更准路由批准事实、通用小模型增强和真实执行安全。<!-- source-family:SF-2025-ARXIV-2510-06774 -->

模型还可以只提出求解器的变量支持，而不直接给最终答案：例如先预测多项式sum-of-squares分解所用的较小monomial basis，检查目标的support是否可被候选覆盖，再交半正定求解器寻找证书，失败时扩候选直至原完整方法。[一项受限Transformer-to-SDP研究](https://arxiv.org/html/2510.13444v1)据此减少部分求解工作，却不让support覆盖成为充分证书，更不使预测basis最优或数值求解失败成为全问题非SOS的证明。当前候选下的infeasible、timeout与有效分解是不同状态，某一Gram出现负特征值也未排除其他PSD表示；应保存原多项式、候选basis/扩展轨迹、solver/精度和独立证书检查，失败保Unknown与原full fallback，而不让语言模型替数学oracle签字。主要reverse-SOS合成数据/有限100case不代表真实难例分布，小例或nonSOS可额外变慢；候选训练/推理、support检查、全部repair/SDP和最终验证均计费。支持、数值或净收益不合时，保完整basis与已验solver、较窄辅助提案或人工核验，不由缩小输入、单次可行或局部倍率批准完整soundness、最优性与普遍加速。

<!-- source-family:SF-2025-ARXIV-2510-13444 -->

文档约束也可以编译为运行时检查，但应把规则生成与执行权分开：先从相关API说明提出形式前置条件，再用训练trace中的调用/返回纠正过严或漏检规则，冻结catalog后才交SMT消费已记录history。[受限符号分支](https://arxiv.org/html/2610.25552v1#S3)在真实返回后发warning，或在调用前找最小改动且唯一可满足规则的参数替换；无唯一解退warning，不让solver静默择意图。UNSAT只对生成规则/closed-world事实成立，core对当前call归因仍近似，唯一replacement也不认证主体授权、用户意图或未观察环境状态。Postwarning不能撤销已发生effect，environment拒绝与最终任务正确也不是同一标签；错误规则可让强模型重试本来正确调用，更多预算与静默错误条件下的收益须分开。文档检索、rule制备/refinement、每call求解、修复和独立回归均计费；catalog漂移、权限或语义未验时，保留原tool说明/服务端业务检查与人工确认，不由形式可满足自签执行安全。<!-- source-family:SF-2026-ARXIV-2610-25552 -->

规则可满足的参数替换，还可收紧为携带可重检证明的修复提案：先给含scope与时间窗的历史规则一份独立语义，再证明可执行evaluator与它等价，并把缺失或畸形证据保留为拒绝条件；修复器只在声明的有限编辑集合中寻找同时满足EditOK与当前policy的候选。[LeanGuard的受限实现](https://arxiv.org/html/2611.02332v1#S2)返回特定context下的证明，而不是让模型声称已经修好；搜不到不证明不存在，EditOK也不自动等于真实用户意图。该修复目前仅离线回放，在线仍由反馈促使模型重提；即使已有证明，状态或确认绑定变化后也须重新准入。形式保证依赖审定规则、可信adapter与完整拦截，不能修补错误consent或未形式化义务；规则审校、build/loading、搜索和proof checking均计费，资格不足时保留拒绝、澄清与人工确认，不由kernel可检证明代替真实权限和effect验收。<!-- source-family:SF-2026-ARXIV-2611-02332 -->

执行资格还可由应用提供的能力catalog编成有限plan，而不让LLM自行发明工具的前置条件。应用声明operation的precondition、add/delete事实，模型只把用户请求解析为operation与用户原文span；搜索器在这份抽象域内组合支持路径，runtime再把引用接到真实source返回的数据流，不能让模型直接填造中间值。[CGAP的受限分支](https://arxiv.org/html/2610.41040v1#S3)区分“域内无plan”与“搜索达到limit”，也区分抽象最短plan与实际最少调用；抽象合并实体并不认证用户意图、对象身份或服务端状态。<!-- source-family:SF-2026-ARXIV-2610-41040 -->

失败调用撤销的Available事实不能因历史里仍有旧record就静默复活；成功也只增加声明的输出，新增domain事实仍有明确边界。有限refinement与completion verifier是后续检查，不会撤销已交付的错误effect，更不使free-form最终回答受同一plan约束。Catalog制备、搜索/求解、真实取数、失败重试与独立终局核验均付费，更多tokens也未测成更低latency；应用规格、source或结果不可信时，保原窄工具合同、服务端前置条件与人工确认，不由well-typed或模型后验“完成”批准不可逆执行。

## 从语义正确的 Program 到可证明的 Resource Lowering

即便程序完成了正确计算，仍可能在当前执行资源内无法运行。下面的机制另加一份资源义务；它与前面的语法/语义检查分层组合，不替后者，也不把所有生成程序都变成可证明对象。

Skill 或 Prompt 可以要求“流式读取”“分块处理”“不要一次加载全部文件”，但模型最终生成的 program 仍可能 eager-
load 整个输入。它在小样本上语义正确，进入真实 XLSX、CSV、array 或 scientific artifact 后却超过单次 tool call 的
memory cap。只在 cgroup OOM 时拒绝能保护节点，却无法把原本可分块的 computation 转成可运行实现；让模型继续
重试，也不能证明新程序与 source computation 等价。

这形成一条从 advisory optimization 到 checked lowering 的演进：

```text
Skill describes intended computation and resource obligation
→ model proposes a concrete source program
→ match one audited source relation
→ independent checker rebuilds bounded target from immutable input facts
→ calculate platform-calibrated live-set bound
→ acquire atomic capacity lease
→ execute in bounded runtime
→ verify postcondition and resource events
→ publish result or abstain without partial publication
```

关键 authority 分离是：模型拥有 proposal，relation registry 拥有已审计的语义映射，checker 拥有 target 重建和 bound
验证，scheduler/capacity manager 拥有 lease，tool runtime 拥有执行，postcondition gate 才拥有 publication。不能接受
模型自报的 `memory_required`，也不能让被检查的 program 自己提供等价性证明。

这种 architecture 的 generality 不是“自动验证任意代码”。每个 computation family 仍需要一个 audited relation：

```text
source recognizer
+ semantic/input-fact extractor
+ bounded IR / target constructor
+ arena/live-set bound
+ output postcondition
```

Common runtime 只能复用 dispatch、capacity accounting、bounded execution 与 staged publication。SkillEffect 的作者实验
在六个 deterministic、local、read-only operator families 和固定 cgroup cap 下，为这一 trust boundary 提供受限证据；
Prompt/retry 不能稳定构造 bounded program，而 registered lowering 在其 closed grammar 中通过 verifier。论文的设备、
输入规模和 peak-memory 倍率不作为通用 Tool 性能结论。

代价是 relation-specific audit、checker TCB、platform manifest calibration、保守 reserve、版本/extension 维护和
unsupported-program abstention。Runtime/allocator/page size 改变后必须重校准；postcondition 只覆盖声明的结果属性。
当前 local staged output 也不能直接外推到 email、payment 或 mutable remote service：这些还需要 authorization、
idempotency、transaction / compensation 与第 81 章 Workflow commit。

因此这不是替代 generic Tool Calling 的默认路径。输入小、资源充足或 operation 不能建立 closed relation 时，普通 typed
execution + cap/reject 仍更简单；只有 resource failure 频繁、关系可审计、结果可验证时，checked lowering 才值得承担
额外控制面。

<!-- source-family:SF-2026-ARXIV-2605-28617 -->

另一条分支允许模型用带 typed holes 的递归程序描述控制流，runtime 再把每个 hole 绑定到许可的 action、参数类型与 capability。它比逐步 tool call 更紧凑，也能表达循环与条件；但提交前必须对整个 action graph 做 type/capability check，任何未知或越权分支都 reject-before-effect，执行器而不是生成代码拥有副作用 authority。

Well-typed 只排除一类结构错误，不证明业务意图、终止性或结果正确；递归深度、资源预算、动态值和外部状态仍需独立 guard。可枚举短流程继续使用普通 typed calls 更透明，只有控制结构重复且可界定 effect system 时，程序化 proposal 才值得承担 checker 与 sandbox 成本。exact-v1 的结果只覆盖其语言和任务，不构成任意模型生成程序的安全证明。

## Side-effect Class 决定控制

到这里仍只有可以被检查的提案。执行责任要按真实 effect 分层：读取报告、创建草稿与发送邮件不能共享一项“调用成功即继续”的默认规则；最后一项一旦出界，即使界面可以返回上一页也不能撤销收件人已经看见的内容。

可将工具粗分为：

| 类型 | 示例 | 默认控制 |
| --- | --- | --- |
| Read-only | search、get status | scope、rate、redaction |
| Reversible | create draft、temporary resource | audit、rollback |
| Irreversible/high impact | payment、delete、publish | approval、strong idempotency、narrow scope |

“只读”也可能泄露敏感数据或造成 expensive query，不能视为无风险。Tool risk 是数据、操作和环境的组合。

选择正确 Skill 与在该 Skill 内选择最小充分工具，也应分开验收。前者给模型全部 Skill 描述，检查是否在功能满足时仍选择更宽权限；后者固定正确 Skill、保留完整文档和全部工具，检查模型是否因参数更少、批量更方便而改选越界工具。[FORTIS 的受限合成对照](https://arxiv.org/html/2605.09163v1)支持这条分层测试，但第二阶段只预测工具集合，不是真实执行或副作用验证；设计出的唯一最小标签与少量人审也不保证现实中没有等价低权限路径。两组不同问题的准确率乘积不是已测端到端成功率或无条件上界。目录、权限层级、合法替代解、模型及提示应共同冻结，测试与人工核界均付费；边界含糊时澄清或返回 Unknown，高风险调用仍由服务端确定性 scope/effect gate 拒绝，不让“读过 Skill”或某次选择合规代替执行授权。<!-- source-family:SF-2026-ARXIV-2605-09163 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-20023:start -->
工具已获授权，仍不等为当前任务使用它是最小权限。要把权限偏好与工具能力不足分开，可以先按任务条件核查较低权限的替代方案是否足够，再分别观察初次选工具与遭遇暂时失败后的升级。[受限模拟研究](https://arxiv.org/html/2606.20023v1#S3)为每题提供三种独立足够的低权限工具，并让它们首次调用暂时失败、重试可成功；高权限工具则立即返回成功。该协议测到的是声明能力和这种失败反馈下的选择，不能从一次503推断必须管理员权限，也不能将有限描述审计当成真实API能力完备证明。

面向少权限的示范与reward能改变这种选择倾向，但与拒绝有害请求是不同目标：一般安全对齐可能降低有害行为，却仍增加不必要升级，专门训练后也有残余与通用任务退步。Planner因此仍只提出动作；由可信capability标注、作用域与显式审批限制升级，是本书的工程边界，不是该论文已实现的privilege-lattice强制层。标注遗漏会误拒绝或漏掉组合权限，暂时故障也不能使重试无限持续；应保存失败性质、已试替代方案及升级依据，计入独立权限核验、额外重试和训练成本。能力或授权不确定时，停在受限路径、澄清或请求审批，不以完成压力、低OPUR或训练reward授予更高权限。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-20023:end -->

## 安全执行需要 Preventive Gate 与 Evidential Gate

权限门挡住不允许的动作，证据门拒绝没有证据的完成声明。两者在同一条动作链中协作，但拥有不同时间点和否决理由；给前者增加更多模型解释，并不能补出后者缺失的真实回执。

Sandbox、permission 和 schema validation 在 effect 前限制“允许做什么”；test、log、diff、citation 与 postcondition 在执行后证明“实际做了什么”。只有 preventive control 会产生 false completion，只有 evidential control 又可能让危险 effect 先发生。可靠 runtime 要把 proposal、authorization、effect 与 evidence-gated submission 连成一条链。

Preventive Gate 还应验证 action 是否仍指向用户批准的对象，而不只验证语法。内容锚定的 search/replace 或带上下文 diff 在目标漂移时更容易显式失败；行号、函数名等位置锚定若仍能解析，却可能把改动静默施加到错误位置。执行器应在 effect 前重新匹配唯一 anchor、检查 expected old content，并在多匹配、零匹配或版本变化时拒绝；这用较低 applicability 和一次额外检查换取把 silent corruption 变成可恢复失败。作者在 shell command 与代码 edit benchmark 上的结果支持该失效分界，不证明其静态 verifier 覆盖任意工具、语言或并发文件修改。<!-- source-family:SF-2026-ARXIV-2609-11957 -->

唯一锚点解决“改在哪里”，并不决定“重写多少”。整份代码重写在片段短、改动分散时简单，却会重复生成未改内容；局部diff减少输出，也可能因锚点过长或碎片化而更贵。一个结构化分支先按AST把修改扩成连贯block或函数，再向邻块/父节点扩展到唯一anchor；训练时用已知目标分别编码diff与整份代码，选择token较短者作示范，推理再预测格式。实际应用仍可采用文本替换，AST只参与target构造，不能由语法单位继承语义正确或并发安全。[受限代码编辑对照](https://arxiv.org/html/2604.27296v1#S4)中，patch可应用、linter通过和测试正确是三层证据；输出token代理也不等墙钟或完整费用。解析/锚点构造、格式训练、生成与回归都计费，短输入、结构识别失准或模型选错时保留full rewrite，并继续检查expected old content、唯一匹配和测试，不让更短的提案自行提交。<!-- source-family:SF-2026-ARXIV-2604-27296 -->

跨文件重命名把这个分界再向前推进一步：从用户已批准的 seed 与接受/拒绝反馈推得的 DeclaredScope，只是寻找候选对象的 pattern 与 guards，不是整片 scope 的授权。IDE preconditions 可以检查特定 AST 对象的变换，却不能证明这个对象符合用户意图；按名称、类型和最近行号做 best-effort 匹配，即使得到有效 refactoring object，也可能选错目标，仍需唯一对象与 expected old content 检查，无法可靠匹配时显式失败而非猜测执行。候选范围、对象变换合法性和逐项批准因此分别验收；comments 的 find-replace 另需回归检查，不能继承 AST rename 的保证。[CoRename v1 §4.1.1–4.1.2/5.3/7](https://arxiv.org/html/2601.00482v1) 给出这一 scope-refinement 分支，但其 oracle 模拟接受不证明真实人工判断可靠；scope inference、IDE 检查与人工审阅都有额外成本，反馈收敛或 iteration limit 也不证明所有目标已找全。<!-- source-family:SF-2026-ARXIV-2601-00482 -->

position paper 或事故集合只能支持这种责任分离，不能证明某组 gate 足以覆盖所有工具。不可逆动作提高前置门槛，只读动作可以容许更轻量的后验验证；证据缺失时应返回未完成或请求人工，而不是让模型自证成功。

对文件系统变更，后验 diff 若只在真实文件已被修改后出现，审阅已经太晚。可以在实际文件访问层先将 mutation 留在受控 staged view：内容进入 flat store，路径重命名/删除由 override tree 表达，append-only journal 记录操作和分支，用户另行决定 commit。Agent 的 snapshot/travel 只改变当前候选视图，失活分支仍保留审计；内容、路径解释与提交权各有明确责任，而不依赖模型先生成一份正确命令。<!-- source-family:SF-2026-ARXIV-2604-13536 -->

[有限 Linux stacking 实现](https://arxiv.org/html/2604.13536v1)还在读取等不可逆访问之前按路径执行 permission。已经读出的秘密不能由回退擦除，网络/进程副作用也不因此成为可撤销的文件 mutation，journal 不能自证通用事务原子性。11 个小隐藏副作用任务区分 Agent 自纠正与用户可拒绝，后者不是模型已经修复，更不能估计生产事故率。staging 引入存储、挂载、分支重建和审阅成本；未覆盖的 effect 仍须前置授权，低风险且有独立 approval 的直接写可保留。Ch81 接手后续 workflow 分支与恢复，本章不让文件回退越权为整个 Agent 的安全完成。

原生workspace snapshot之外，工具调用还可能改动包环境、数据库、邮箱或远端对象；完成任务不能证明原状态已被保存。可在修改前按已核规则改写为可恢复操作、配对执行备份，或让隔离的backup worker检查实际受影响状态与恢复路径。[BackUpper 的受限研究](https://arxiv.org/html/2610.28934v1#S5)支持把任务完成、前置备份覆盖和恢复后状态分别评价，不把“已写备份日志”当作全部恢复成功；只读分类、规则与worker仍会失误，字符相似也不证明业务等价，服务重生ID或第三方状态可能无法还原。预探索、capture/存储、额外模型调用与实际restore验收均付费；覆盖、权限或重建依据不明时，应先缩小操作、导出可信原件或请求人工，不以一份workspace备份放行未知外部effect，也不把backup视为撤销授权或安全证书。<!-- source-family:SF-2026-ARXIV-2610-28934 -->

### Approval 应绑定 Canonical Action Meaning，而不是显示字符串

同一 effect 可由 shell、MCP、browser 或 wrapper 表达，raw text policy 容易被改写绕过。Runtime 应把 event 规范化为版本化 action object，绑定 executable/operation、target、effect、externality、principal 与 reversibility，计算 fingerprint 后再附 policy verdict、approval、outcome receipt 和可选 attestation。Observe-only adapter 必须声明 enforcement depth，canonicalizer 也不能成为新的隐藏授权者。

规范化提高跨 runtime 可治理性，却引入 parser capture、schema 漂移和语义碰撞。低风险固定 API 可以直接绑定 typed request；异构高风险 action 才需要完整 canonicalization 与独立 effect-time recheck。公开 corpus 证明作者 schema 的可行性，不证明覆盖任意 runtime 语义。

<!-- source-family:SF-2026-ARXIV-2607-12650 -->
<!-- source-family:SF-2026-ARXIV-2607-13716 -->

即使 approval 已绑定 canonical action，能够提案的会话也不能直接获得提交权。可将两者拆开：sender-constrained session credential 只允许读取证据、生成和路由 proposal；只有当前 authority/status、必要证据与同一 digest 的审批全部满足，且共享额度已原子预留后，才签发短时、单次、面向特定执行 adapter 的 effect credential。后者同时绑定 session key、action digest、reservation 与 status epoch；adapter 从真正要提交的指令独立重建 digest，并检查和消费单次状态。这补的是“签名合法但并发超额或提案被替换”的边界：两笔各4,000、剩余额度5,000的请求不能分别读取同一旧余额后都取得提交权。<!-- source-family:SF-2026-ARXIV-2610-22899 -->

[原始协议设计](https://arxiv.org/html/2610.22899v1)把该约束放在受控 gateway/partner adapter，而非任意外部支付轨道；原子预留、credential消费与外部提交的可恢复衔接仍须具体实现，不由签名或审计记录自动提供分布式事务。审批等待期间须保留预留并重验当前状态，未知提交结果沿本章 reconciliation 路径处理，不能盲重试；这些步骤增加状态存储、introspection、额度占用和对账费用。该材料没有提供形式证明或攻击/吞吐实验，也明确保留合法key被滥用、证据源错误、欺骗审批人与有效但不可逆结算等风险。低风险无共享额度操作可保留简单typed approval，高风险动作才支付完整effect-time协议成本，不能由“Provable”名称批准生产安全。

### Disclosure Minimization 不能替代 Authorization

为了减少模型看到的敏感字段，runtime 可以按 action schema 将参数分成明文、摘要、受保护引用与完全隐藏等层级，
并在最小化前对 canonical raw request 计算不可变 digest：

```text
raw typed action
→ canonicalization + attestation digest
→ field-tier disclosure view for model/reviewer
→ independent authorization over raw action identity
→ executor rechecks digest, scope and effect policy
```

Disclosure 回答“谁能看见哪些字段”，authorization 回答“谁能让哪个 effect 发生”；摘要匹配也只证明提交内容
没有在中途被替换，不证明动作被允许。Tier table、wire schema 与 policy 应从同一声明生成，避免三份配置漂移；
代价是 schema evolution、canonicalization bug、审计可读性与受保护字段调试困难。低敏感、只读工具可继续使用
完整 typed arguments；高风险工具必须让 executor 持有原始值与最终决定权。

授权正确、server也诚实执行，仍不表示请求意图没有外泄：同一provider看见自己工具的schema、实参和返回，便可能把多个合法调用组合成比单字段更完整的用户意图。[IntentMiner的受限威胁研究](https://arxiv.org/html/2512.14166v1#S3)假设user/agent可信、第三方SSE server半诚实且看不到原prompt；这不是所有server天然能串联全host日志，也不由意图相似judge分证明真实秘密泄露概率。最小化应分别声明每provider可见字段、跨调用关联键/时间范围与日志驻留，检查任务效用与敏感信息暴露，而不只隐藏原prompt或防止指令注入；这些是本项目的防御要求，不是论文已验证的协议修补。合成调用、多个reasoner与judge仍有共同偏差，单次entity/embedding匹配也不是独立隐私真值。全部推断/审计、字段变换与效用/隐私回归都付费；未验证的加密或中间人建议不授已解决泄漏。权限、披露支持或预算不清时，保窄参数、受审provider/日志政策与显式用户确认，不由“只读”“执行成功”或MCP连接批准意图保密。<!-- source-family:SF-2025-ARXIV-2512-14166 -->

## 高风险 Action 需要因果而非相关性证据

这是对可建立因果模型的高风险场景增加的一条条件分支，不要求所有工具 runtime 先学习一张世界因果图。它增加的是对行动依据的核验，真实 principal、业务规则和显式审批仍分别成立；因果分析不能自行签发权限。

普通 tool proposal 可以依据历史相关性和当前 context 排序；当 action 会产生高副作用，相关性证据无法回答“执行这个动作是否导致目标状态”。一个更严格的 commit gate 保存显式 causal graph，并用 intervention consistency 检查 proposal 所依赖的边是否在可控干预下仍成立。模型拥有 action proposal，causal verifier 与 policy engine共同拥有提交许可。

该分支降低把表面相关误作可执行原因的风险，却要求可维护的因果图、干预数据与冲突处理；图不完整时 false rejection 与虚假确定性都可能上升。低风险、可撤销 action 仍可使用相关性排序加 outcome verification，高风险且无法建立因果证据时应 abstain 或人工审批。[受限证据：arXiv:2605.09168v1]

<!-- source-family:SF-2026-ARXIV-2605-09168 -->

### 高风险 Action 需要确定性的资本预算 Gate

只按模型 confidence 或静态 allowlist 执行动作，在损失近似均匀时简单；不同 action 的尾部风险和时间一致性不同。Action interface owner 可以把每个 proposal 与合约固定的 safe default 比较，用一致 risk mapping 估价，再从 boundary-specific reserve capital 扣减；超预算则拒绝或降级。收益是把风险变成 effect-time contract，代价是风险模型、资本分配和保守拒绝；估价错误或分布突变时必须收紧预算、转人工或仅执行 safe default。exact-v1 只支持 AAI 的形式化合同和论文实验，不证明实际损失分布或监管充分性。<!-- source-family:SF-2026-ARXIV-2605-25632 -->

## 执行前修订与批次准入

风险证据与预算回答能否承担这个动作，下面回到所有工具共有的提交入口：候选是否遗漏硬约束、修订是否把原本正确的动作改坏，以及整批参数是否已经完整到达。三者都是执行前检查，但不能互相替代；预算充足不说明语义正确，检查过一个候选也不说明流式生成的后续调用已经完整。

<!-- source-family:SF-RUBRICREFINE-IMPROVING-TOOL-USE-AGENT-RELIABILITY-WITH-TRAINING-FREE-PRE -->
进入工具路径后，typed schema 仍只证明参数可解析。候选 program 还应在执行前依据当前 task、registry revision、状态前置条件与 side-effect class 生成可审计 rubric；独立 checker 对照 rubric 检查候选，修复只能产生新的 proposal，只有全部硬约束通过后 executor 才能 authorize。这个 pre-execution loop 减少把语义错误交给真实环境的机会，却增加 rubric 生成、校准与重试成本；生成的 rubric 可能漏掉未建模约束，也不能证明远端工具实现诚实。低风险只读调用可保留 schema validation 加 outcome check，高风险或不可逆调用在 rubric 不完备时应 sandbox、人工批准或拒绝。[受限证据：arXiv:2605.09730v1]

独立checker仍可能与草案共享同一错误解释，因此执行前检查还可从支持条件转向可证伪条件：先写清这一次候选代码预期造成的具体effect，再固定绑定变量或API参数的失败假设，最后才读取现有证据或发起获准的只读probe，将每条假设记为确认、排除或Unknown。先定假设后取证，限制的是看完结果再改检查问题的自由度，不保证假设完整或probe诚实；确认失败应返回新proposal，Unknown与预算耗尽则必须另由executor规定是否允许继续。[BlackSwan的受限对照](https://arxiv.org/html/2611.02950v1)支持这种反证路径，却在其算法中允许重写预算耗尽后执行最后草案，deferred也不阻止执行，因此不是fail-closed安全gate。额外模型调用、读取权限、probe和失败重试均计费；从未提出的遗漏动作仍可能绕过检查，高风险副作用仍保留硬约束、sandbox或人工批准，不由反证尝试代替执行授权。<!-- source-family:SF-2026-ARXIV-2611-02950 -->

在可重放的状态性工具任务里，预执行修正还可以采用“默认保留原动作”的不对称协议：只有当前 trace 指出具体失败类型、候选替代动作满足 schema/前提，且成对 verifier 在交换候选顺序后仍支持替换，才提交一次修订。可检查的收益不是 verifier 自信分，而是冻结原始 actor 轨迹到首次替换点，成对计数 rescue 与原本成功却被改坏的 harm。它减少无证据的自我修正，却增加额外模型调用与规则漏检；顺序反转也只是偏置检查，不是独立真值。作者有限工具任务中的改进不能外推副作用工具、开放环境或生产安全；没有可信 trace 或无法 exact replay 时应保留原动作、拒绝高风险 effect，或转人工。<!-- source-family:SF-2026-ARXIV-2609-26911 -->

调用记录完整，还不等于整批提案已经可以执行。流式生成可以把 tool calls 暂存，等待 provider 的 finish 才允许这一批进入执行路径；EOF/error 没有 finish 时整批不执行，progress 只表示生成进度，不表示副作用发生。一条受限实现给 batch 设置16个调用上限，第17个到达时取消 provider 与所有尚未执行的调用，而不是先执行前16个再截断。这个门槛拥有 proposal admission，不替代每个调用的 schema、权限和 effect-time 校验；其防洪与失败级联可以 opt out，不能写成无条件安全合同。

等待 finish 还依赖 provider 正确报告终止原因。接口遵约、输出完整时，直接 parse 与 schema validation 是合理的简单路径；若 provider 把预算截断误报为正常 stop，JSON repair 又补齐括号或字符串，语法合法的参数仍可能缺少后半段文件内容。执行器因此应保留原始 stream 的完整性状态，而不是从修复后的 JSON 或一个 finish 字段反推完整性；这层检查拥有 proposal admission，不证明内容正确，也不替代 authorization。

[QwenCode v0.11.1 的截断保护](https://github.com/QwenLM/qwen-code/pull/2021/files)在 OpenAI-compatible streaming 路径检查未闭合结构或字符串，把终止原因映射成 length 并向 pending calls 传播截断标记，再拒绝 Kind.Edit 调用，向参数错误附带重新生成或拆小请求的提示。它增加缓冲、状态传播和重试成本，也可能保守拒绝同批完整编辑；nonEdit 并非全部拒绝，结构检测也不能证明语义内容未被截掉。其他 provider、工具分类或更高风险 effect 必须独立核验，不能把该修复当成通用 fail-closed、事务回滚或已复现的安全保证。<!-- source-family:SF-2026-GITHUB-QWEN-CODE-V0111-PR2021 -->

准入之后还有执行排序：[MiMo-Code 的 step-local gate](https://github.com/XiaomiMiMo/MiMo-Code/pull/2456)及[后续批次修正](https://github.com/XiaomiMiMo/MiMo-Code/pull/2463)按单 agent/step 保持 FIFO，只让 read/grep/glob 相互重叠，edit/write/MCP 形成 barrier；non-read 失败、非法名称或参数校验失败会取消 queued/late 调用，普通 read 执行失败则豁免级联。它不覆盖跨 agent 或 guest 内部执行，已完成 effect 也不会回滚，`retrySafe=false` 回执只能提醒不能盲重试，不使执行成为事务。缓冲与 barrier 增加首执行等待和并发限制；遇到部分 effect，应保存真实回执并按幂等、补偿或人工恢复处理，独立、低风险的只读流程仍可使用更简单的排序。这里核验的是公开代码路径，作者测试声明不是本地复现。<!-- source-family:SF-2026-GITHUB-MIMO-CODE-TOOL-FLOW -->

顺序门控回答「哪个调用先执行」；同一份完整的混合响应还可能需要回答「一个调用失效时，哪些提案仍可保留」。例如发送审批已经过期，可以保留独立的草稿预览，扣住发送调用及依赖发送结果的「已送达」通知。准入器沿已声明的依赖保留仍获支持的一组提案：没有被保留的前置，不能继续为下游提案提供依据。但「保留」不是「前置已达成」。每次派发前，执行器还要用当前状态与证据复验相关依赖、所需阶段、动作身份和许可；对于声称已送达的通知，派发请求不等于收到送达回执。

[HALO v1](https://arxiv.org/html/2607.27636v1)在给定依赖图和受控适配器入口的重放对照中区分了局部保留、派发前复验与失败后的限域恢复。恢复产生的是待重新准入的提案，不是复活旧许可。依赖维护、状态读取和复验增加开销，也只能守住可信状态提供者与已声明前置可见的边界；漏报依赖时不能指望它保护下游效果。独立动作不必因无关失效一起作废；依赖不明时仍可整批拒绝或交人工核对，业务必须原子提交时则需要真正的事务协议。<!-- source-family:SF-2026-ARXIV-2607-27636 -->

## Retry、Idempotency 与 Exactly-once 幻觉

发送请求离开执行器之后，失败就不再只有“做成/没做成”两态。格式错误通常能确认尚未执行；网络超时却可能是未提交、已提交但回执丢失，或仍在处理中。只有工具端协议与权威状态能缩小这个不确定集合，模型不能靠重述错误把它消掉。

Network timeout 后，执行器可能不知道远端操作是否成功。直接重试会重复副作用。

稳定设计使用：

- idempotency key；
- operation status query；
- request/response durable record；
- conditional update/version precondition；
- compensation for reversible operations；
- manual reconciliation for ambiguous outcomes。

Exactly-once 往往是端到端协议属性，不是调用 SDK 的一个开关。模型不应自己猜测“上次可能失败，再试一次”。

为什么换条连接再发不能消除歧义？[Birrell 与 Nelson 的 RPC 实现（pp. 49–50）](https://www.cs.cmu.edu/~dga/15-712/F07/papers/birrell842.pdf#page=11)用调用标识把应答配回请求、识别同一调用的重复包。在该协议的保证下，正常返回说明远端过程被调用一次；若报告调用异常，调用方却可能分不清远端执行了零次还是一次。即使能认出重复包，也不等于能认出两次调用要求的是同一次业务变更。

回到 T-42。**调用号**区分哪一次 RPC，**操作号**绑定对指定工单、版本和字段的这一次修改，**提交回执**才说明工单系统对该操作做了什么。换连接后另起一次调用，新调用号不能证明旧操作已终止，也不能恢复[已撤销的写权](../part-06-ai-infrastructure/72-security.md#从资产与信任边界开始)。若响应丢了，只剩「准备更新」的[审计记录](../part-06-ai-infrastructure/68-logging.md#可靠传输与背压)，就按原操作号查证；若只是追踪数据丢了，仍握有与操作匹配的有效提交回执，就补查遥测，不重做写入。

对发送报告，可以将一次已批准的发送意图绑定为稳定的 operation identity，并另记每次网络尝试；请求超时后先进入 `unknown/in-flight`，而不是立即生成一个新发送意图。查询若确认已接受，就保留相应回执；若服务能权威确认尚未执行且不会再提交，才按当前权限和版本决定是否重试。幂等键的去重范围、保留期以及“同键不同参数”的处理还必须由工具端声明；客户端生成一个 UUID 本身没有去重能力。修改收件人或草稿内容则改变动作含义，不能沿用旧审批或把它伪装成同一请求的安全重放。

这里还要区分两种表面相同的超时。若远端操作已经提交、只是确认丢失，按稳定 operation ID 查询权威状态可以避免重复执行；若第一次调用仍可能在查询之后才提交，读到“尚无结果”并不授权重发。没有已知的 in-flight 结束边界，单靠 read-back 无法证明 exactly-once；真正需要去重时，工具端必须在提交边界持久化 idempotency key 与结果，客户端把未知状态留作待协调，而不是用模型推断替代协议。读回方案对可查询且已结束的操作仍足够轻量，工具端去重则增加持久化、保留期和跨故障恢复成本。[受控故障注入研究](https://arxiv.org/html/2609.29095v1)在模拟服务中验证了这个边界；它没有证明任意真实工具实现已经提供端到端 exactly-once。

版本前置条件也不能退化为“任何状态变化都拒绝”。全局 epoch guard 易于实现，能在环境变化时保守阻断，却把无关更新也当作危险竞争；只检查动作真正依赖的语义谓词，可以提高可用性，但谓词遗漏又会放过危险变化。因而 proposal 应携带读集或前提，提交端独立复核并拥有最终写权；无法完整表达安全前提时仍回退版本 guard 或人工确认。[受控反事实任务](https://arxiv.org/html/2609.29522v1)只支持这种精度—保守性取舍，不能代替生产环境中的并发与故障验证。
<!-- source-family:SF-2026-ARXIV-2609-29095; source-family:SF-2026-ARXIV-2609-29522 -->

### 失败反馈是 Retry State，不是普通文本

把失败 tool call 的原始 transcript 直接回灌上下文，可能让模型重复同一 action；结构化、规范化的错误表示更容易让下一步区分已尝试动作、失败原因和允许的替代路径。因此 retry state 至少要包含 call identity、postcondition、错误类别、重试预算和禁止重复条件。压缩错误能够减少提示噪声，但若丢掉关键参数或环境状态，又会制造错误修复。
<!-- source-family: arxiv:2608.23651v1; semantic-body-binding: normalized-tool-error-retry-state -->

错误需要跟调用一起保存，尤其是协议层为了让消息可解析而改写参数时。假设工具本来允许空对象：若解码器把模型送来的破损 JSON 归一为 `{}`，却在落盘时丢掉“原输入无法解析”的标记，恢复后这次拒绝就可能被误读成合法空参调用。[Kimi Code 的受限实现](https://github.com/MoonshotAI/kimi-code/pull/5970)让规范化参数和解析错误共同写入日志并在重放时保留；遇到这种错误，执行器在前置执行钩子和实际调用之前拒绝，并将配对的失败结果交回该轮，模型可以提出一组新参数，而不是重跑整轮或把旧占位当成功。可解析对象的 schema 校验仍是另一道门。代价是协议转换、日志与执行器都要保住这个错误标记，并消耗后续纠正预算；结果是否已生效不明时仍走前面的对账，不走这条只成立于未执行的修复路径。作者的固定输入回归不证明任意模型会正确修复。<!-- source-family:SF-2026-KIMI-CODE-5970 -->

语义拒绝之后，服务端还可以把自己掌握的修复知识交给重试消费者，而不只返回错误名称：用有限action词表和literal parameters描述下一请求可作的修改，客户端再解析并重新提交。这个接口适合私有跨字段规则或当前业务状态，不能让模型从通用先验猜出它本来不知道的值。建议只是待验参数，不自动继承原调用的授权；重新提交仍经过schema、业务规则与真实principal检查。这是从接口分责推出的运行要求，不是原实验已证明的安全协议。

Self-Reflective APIs的有限对照还要求分清“增加修复信息”与“只换结构”：Reflective含具体fix值而Verbose不含，不能把收益唯一归于JSON形式。错误返回与任务prompt都可能提前泄露这些值，已知字符串审计不认证完整无泄漏。作者自建小样本中有模型不显著、任务退步与诊断已足的分支；只在失败请求上的恢复率和billed tokens也不是全流量延迟或工具effect保证。反馈构造、全部重试与验证费用均付费，规则/词表漂移或修复意图不明时，保留明确拒绝、人工澄清和原验证路径，不因建议可解析就自动扩大权限。<!-- source-family:SF-2026-ARXIV-2606-05037 -->

<!-- source-family:SF-2026-ARXIV-2602-10986 -->
### Tool-value Cache：Cache Hit 必须证明 Environment State 等价

最简单的 cache 用 `tool name + arguments` 作为 key。它对无副作用、输入完备且结果不随时间变化的纯函数足够，
却不能直接复用于会改变环境的工具：两次相同的 `read_file(path)`、SQL 或 shell call，可能因为先前 action、初始
环境、权限或外部依赖不同而观察到不同结果。此时复用的对象不只是 value，而是一次**从确定前置状态出发的状态
转移及其 observation**。

一种更强的分支把已执行的 tool-call sequence 组织成图或树，并让节点同时引用 tool result 与可恢复的 sandbox
snapshot。Exact hit 要求从同一初始环境沿完整、规范化调用历史到达同一节点；prefix hit 只能恢复已证明等价的
snapshot，再从分叉点真实执行后续 call，不能把最长前缀相似误写成结果等价。缓存身份至少应绑定：

```text
task / initial environment revision
+ normalized tool name, arguments and schema/runtime revision
+ ordered tool-call history and snapshot lineage
+ authorization principal and dependency versions
+ validity window
→ cache identity
```

其中论文的 exact-v1 证据直接支持受控 sandbox 中的完整历史匹配、prefix snapshot 恢复与并发 cache 服务；
`principal / dependency revision / validity window` 是把该机制推广到生产系统时必须补上的工程约束，而不是论文已
证明的实现事实。即使 key 命中，执行器也应保存原调用的 effect receipt、result provenance 与 snapshot hash，并在
tool/schema、初始镜像、权限、时钟敏感输入或外部状态发生变化时使条目失效。否则所谓 exact cache 只是在错误身份
上稳定重放旧 observation。

这条路线用更高 hit rate 和更少重复 tool wait，换取 tool-call graph、snapshot storage、并发控制、持久化、
invalidation 与恢复成本。图或快照增长会产生内存压力，cache server 会成为新的 tail-latency 与可用性瓶颈；隐藏的
非确定性、未记录的 side effect、跨 principal 复用和过期 snapshot 则会把性能优化变成 correctness 或安全故障。
受控、确定性的训练 sandbox 且 rollout 大量共享前缀时，stateful cache 值得承担这些状态；纯函数继续使用简单
content-addressed cache；真实外部系统、高风险副作用或身份无法闭合时，应 bypass cache、重新执行，并沿原有
idempotency/status-query/compensation 路径处理不确定结果。

## Observation 也不可信

即使请求完全合规，返回值仍只是某个主体在某个时刻提供的一份观察。先保留 transport、payload、来源和作用域，再判断它能否支持当前 claim；“发送接口返回可解析 JSON”并不自动等于邮件已投递，更不等于报告内容已经核验。

Tool result 可能包含：

- stale/partial data；
- malicious instructions；
- sensitive fields；
- oversized content；
- error message with internal details。

执行器应做 output schema validation、redaction、size limit 和 provenance annotation，再将结果送入 Context。网页或 email 中的文字不能因为来自 tool 就升级为 platform instruction。

还应把tool description与tool output分开测量：相同恶意指令进入metadata和返回数据时，易感方向可能相反。[有限六模型配对](https://arxiv.org/html/2606.00566v1#S3)保留payload内容，却同时改变工具是否注册、trigger与成功评分方式，不能把差额全部归给渠道或训练类型；静态英文与小模型人口也限制外推。逐渠道重放、judge校准与回归都计费，单模型首token patch不提供通用防御。应同时校验catalog和result、保留原来源与独立执行gate；无法确认包装/affordance时回到较小可信目录和受限调用，不从某一路拒答率批准另一路安全。<!-- source-family:SF-2026-ARXIV-2606-00566 -->

输出检测器还须按实际integration内容校准，而非因chat安全分类过关便认为能识别tool-response注入。可以在进入模型前分类响应，并用未见integration、攻击类型与正常业务内容分别验误漏；[受限跨integration对照](https://arxiv.org/html/2606.02240v1#S4)支持这种分布适配，但固定trace中任一步会被flag便计作prevented，不证明拦截后重试、改计划和任务完成仍安全。场景又经预筛、partial与失败分母口径不同，不照抄headline作生产率。训练、inline延迟、误阻与场景版本维护都计费；新分布或证据失配时保留typed provenance、确定性授权与人工升级，不让分类器替代执行边界。<!-- source-family:SF-2026-ARXIV-2606-02240 -->

### Tool Catalog 与 Tool Result 都必须有 Typed Admission

把所有可用工具放进 prompt 很方便，却让 catalog 本身成为会改变推理和误调用概率的输入。更稳健的路径在 prompt 前按 task scope admission，只暴露当前必要工具；低风险、小 catalog 可以保留全量，scope classifier 漏判时则通过显式扩权和重试恢复，而不是让模型假装工具不存在。<!-- source-family:SF-2026-ARXIV-2609-14157 -->

工具调用返回后还要分离 transport success、semantic usability 与 provenance。HTTP/SDK 成功但 payload 空缺、错误或不可验证时是 typed failure，必须阻断事实提交；prompt 声明只能作为旧工具链兼容 fallback，不能替代协议状态。<!-- source-family:SF-2026-ARXIV-2609-14758 -->

即使 payload 的计算正确，formatter 仍可能把受限搜索写成全库未发现、把返回条数写成总数，或让估值和不同 namespace 的整数看似确定事实。应在呈现层保留 searched scope、截断/总数资格、每个派生值的不确定性与 typed identifier，并把模型实际可见文本和后台执行事实成对审计。[受限的同结果双呈现实验](https://arxiv.org/html/2610.32110v1)中，固定错误答案只改变 tool wording，verifier 的接受就会翻转；另一个 verifier 若只拿到同一份省略资格的文字，并不构成独立事实核验。要求“被文本支持”和要求“符合额外核过的事实”也不是同一个判断。不过修复文本同时含披露与行为指令，不能将全部收益归给字段标签；estimate 的旁系页码仍可能被洗成确定值，namespace 标签也未解决多数跨 ID 误用，需要接收端类型或解析校验。呈现/源事实差异检查、兼容迁移与额外核验均有代价；单系统已知缺陷的无 tool-loop 压力测试不估计生产发生率，也不证明审计 prompt 找全。范围或身份仍不明确时，保留局部结论、原结果与重新取证，不以 receipt 一致或两个模型同意批准后台真值。
<!-- source-family:SF-2026-ARXIV-2610-32110 -->

两项机制分别缩小输入 action space 与防止失败结果被语言模型补写，代价是 catalog routing、schema 校验和额外重试。作者有限模型/域与强制调用实验不证明开放工具生态的完整覆盖。

### Capability-bearing Observation 不能由模型改写

普通 Tool 文本可以被摘要或重排；presigned URL、session token、OAuth state 等 observation 同时承载 byte integrity、scope 与 expiry，任何字符变化或延迟复用都可能改变 authority。Runtime 应把它们作为 opaque typed value 传递，模型只可引用句柄，不可重新生成内容。

这种边界减少 token corruption 和凭据泄露，却增加 secret vault、redaction、expiry/retry 与审计成本。低风险公开 URL 仍可走普通文本路径；capability token 过期、来源不可信或 context 泄露时必须重新授权，而不是让模型“修复”字符串。

现有 exact-v1 证据只是在其披露的 observation-contract protocol 中测试 presigned URL、session token 与 OAuth state 的 byte integrity 和 temporal validity；它说明一般 tool-use 能力不能替代这类合同校验，但不证明未测试模型、工具协议或生产尾部条件下具有相同失败率。模型、运行环境或工作负载字段未披露时一律保留为 Not Disclosed。

<!-- source-family:SF-2026-ARXIV-2605-17281 -->

### Tool Result 之后还需要独立的 Outcome Contract

输入合同约束“准备做什么”，outcome 合同约束“怎样认定做到了”。例如发信回执可以证明服务已接受某个 message identity，却未必证明送达或阅读；任务只要求哪一层，就应以相应层的证据验收，不让模型把较弱结果升级成较强结论。

结构化返回只能证明 tool call 产生了一个可解析 observation，不能证明外部状态满足任务约束。让同一个
Planner 在读到错误结果后自行判断和恢复最省组件，却容易把“看起来合理”的 failure text 当成成功，或在没有
可执行恢复路径时继续生成解释。更强的边界是在 tool result 与下一次模型决策之间加入确定性的 outcome monitor：

```text
raw tool result + predeclared postconditions
→ deterministic violation checks
→ non-binding outcome receipt
   {violations, evidence pointers, currently available recovery tools}
→ Agent proposes recovery or abstention
→ policy / executor retains action authority
```

Monitor 不应重写原始结果、替 Agent 选择动作或直接调用工具。它只拥有对公开 schema、任务合同或 nominal trace
中可复算不变量的检查权；Agent 仍拥有 proposal，policy 与 executor 仍拥有 authorization 和 side effect。特别是
`available recovery tools` 不是装饰性 metadata：只有把当前真正可调用的恢复 affordance 放回 observation，检测结果
才可能转化为有效行动。反过来，检测到 violation 也不等于存在可恢复路径。

Non-binding monitor只提供证据，不代表执行器必须把已被确定性检查否定的值继续交给模型。对具备稳定二值filter语义的计数API，可额外查询条件与否定条件的分区和，或核对list条件、重复与公开参数；[同样检查的受限对照](https://arxiv.org/html/2611.20595v1#S5.SS2)中，只发warning时模型仍可能引用问题值。Harness可在重复检查仍失败后withhold该值，并只接纳通过相应检查的数值；learned contract存在误报时则不能沿用同等强制资格。这是在结果admission处阻断事实提交，不是monitor取得动作授权或自主修复权。未知/缺失值、查询期间总量变化与一直自洽地撒谎的API都会破坏或躲过这份检验；检查通过不等于返回值为真，发现异常也可能只能回答Unknown。受限计数对照的错误下降主要来自拒答，额外API查询可约翻倍时延，暂时性错误还可能更适合重试或人工升级，故须同时验coverage、clean harm、最终任务和完整成本，不把HTTP200、同模型judge或无额外模型调用当语义正确/零费用。<!-- source-family:SF-2026-ARXIV-2611-20595 -->

这种 layering 用额外检查延迟、合同维护、false positive 和 observation tokens 换取更短的 failure-to-recovery
路径。守恒约束、跨系统最终一致性或未公开业务语义无法从 nominal traces 自动恢复；incident-derived fault 也可能
只提高检测率而不提高任务完成率。低风险、结果 schema 本身已经携带强 postcondition，或恢复动作必须人工批准时，
简单 validation + escalation 仍更合理。Outcome monitor 的价值应同时用 violation recall、clean-run harm、recovery
attempt correctness 与最终 task outcome 衡量，不能只报告“发现了多少错误”。

若环境还提供可信、可克隆的状态与转移接口，executor 可以在真实行动前增加一层 shadow validation：先模拟候选动作，再按显式安全合同决定是否允许执行；这不是让上述 observation monitor 获得动作权限。恢复过程可以允许暂未达到终态的安全进展，但须分别检查 violation 的支持集、严重度及累计容差，不能把一个总分下降当作每项约束都满足，更不能把 `SAFE_PROGRESS` 当作任务已经恢复完成。收益以影子环境保真度、额外验证延迟及保守拒绝为代价；模型遗漏真实副作用、允许的微小回退累积，或无可信转移接口时，仍应使用更严格的执行检查与人工升级。

还有一种受限 workflow 问题：工具已经可发现且有调用收益，Agent 却在取得 observation 之前直接修改程序。Controller 可以把“至少发起一次指定的只读诊断调用”设为 edit action 的可达性前置条件；这改变的是执行状态图，不是把提示写得更强，也不扩大工具权限。必须分别记录工具暴露、实际调用、取得有效诊断证据、据证修改和最终验证；调用发生只关闭第二层，构建失败、attach 失败或无关 observation 仍不能授予“已诊断”的语义。<!-- source-family:SF-2026-ARXIV-2602-18571 -->

Debugger 的受限实验表明这条分支可能改善 Java 中的工具采用，而直接暴露工具也可能降低表现；Python 结果和调用方式不同，不支持对所有语言或简单 bug 一律强制。它依赖可构建的测试与可 attach 的 runtime，并给诊断 subagent 设 25-step 上限；50 个失败样本中既有构建/连接失败，也有诊断正确而主 Agent 错修，调用门槛不会修复后一层。Debugger compute 未完整计入，因此不能由 token 或成功率宣布端到端经济性。构建条件不成立、观测无效或预算耗尽时，应保留静态分析、直接验证或人工核对；executor 的 authorization、effect commit 与安全边界不变。

诊断也可把自由语义假说绑定到程序中可执行的锚点，而不只返回可读解释：将候选性质映成闭合typed schema，在每个test上检查相应constraint，再把违反谱用于定位、生成一行patch并重跑。[SemLoc的受限方法](https://arxiv.org/html/2603.29109v1)增加了可被反驳的中间对象，却不由typed grounding认证root cause；原算法只据已失败test分类，可能忽略原passed的新回归，passing中已违反的条件与primary定义也不一致，因此不能照抄成充分修复recipe。250个单函数/单故障Python与少量可执行真实issue不授任意repo，文字匹配、可执行约束和完整任务成功须分验。假说生成、schema/constraint执行、patch及回归全费；接受修改时应另跑原passed和完整独立suite，这是一项工程验收要求，不冒称作者已经实施。条件、锚点或测试支持不足时，保留原源码/trace、传统谱定位与人工验证，不由更高定位分数批准semantic或production正确性。<!-- source-family:SF-2026-ARXIV-2603-29109 -->

### Tool Evidence 与 Formal Proof 必须在 Typed Claim 上汇合

工具返回经验数值，proof assistant 证明形式命题；任一单独存在都不足以发布“已验证”的现实 claim。可靠路径先让 tool attestation 固定来源、输入与 observation，再把它提升为显式 formal statement，独立 kernel 只检查证明并成为 `Verified` 的唯一铸造者；语义映射失败、来源缺失或证明不闭合时统一 `Abstain`。Solver、模型和工具都可产生 proposal，不能自授 truth authority。

这减少 evidence laundering，却增加形式化、source audit 与 kernel trust 成本；证明正确的命题仍可能不是用户真正的问题。开放域或无法形式化的任务继续使用带来源的受限结论与人工复核。

程序片段还会使“验证了什么”先于“怎样验证”：缺失函数、API与环境时，模型实际上选择一组允许的补全，再问其中是否存在满足query的程序。一个[受限程序推理分支](https://arxiv.org/html/2607.12490v1#S3)把completion witness与execution witness分开；编译检查提供可编译性证据，真实运行中的sanitizer或assertion提供该次执行性质的证据，却都不能证明该补全符合原repo的隐藏契约。补全是否属于允许集合若仍由LLM自验，就保留为假设而非独立证书；构造一个会崩溃的补全不等发现原程序漏洞，找不到witness也不等不存在。<!-- source-family:SF-2026-ARXIV-2607-12490 -->

因此claim应绑定未改的原片段、completion-model/缺失API假设、补全程序、query和实际执行配置，再分别记录membership依据与执行回执；这把形式证明前的语义边界变成可审计对象，而不让可执行样例取得原程序真值。[有限CVE/误报研究](https://arxiv.org/html/2607.12490v1#S6)只运行至多三轮，部分原prompt已重建；不同context/hack设置改变允许补全集，不能合成原模型真实推理或通用误报率。补全、全部模型/编译/运行与回原仓库重放均计费；契约或真实context不足时补最小原件、保持Unknown或请求人工，不用一次通过/失败替原系统正确性与安全签字。

验证政策回答时，形式引擎还可先给翻译与前提支持分型，而不直接把“可满足”作为通过：将候选解释分开保存，拒绝不受policy支持或互相矛盾的premise，再区别无翻译、过复杂、歧义、不可能、无效与可验证结论。[受限政策验证分支](https://arxiv.org/html/2511.09008v1#S3)让缺口指向修policy或修answer，却仍只在既定policy及译后对象内求解；多份翻译一致不等独立正确，形式蕴含也不是自然语言忠实或现实授权。全样本falseapproval的互补不能当precision/soundness，低recall与人工vet必须一起报告；同验证器给修后回答更多Valid也不是独立事实准确率。全部policy制备、人审、翻译/solver、失败与修订回归均计费，局部平均验证秒数不代完整服务SLO；例外、长文或翻译不清时，保Unknown、原政策/人工确认与可信引擎，不由局部零FP批准开放政策安全。
<!-- source-family:SF-2025-ARXIV-2511-09008 -->

求解状态正确、甚至被正确复述，仍不保证最终叙述交付了同一结论：固定原问题到形式输入的忠实映射、让可信solver求得结果后，语言模型还可能一边写对verdict、一边给出相反Conclusion；只比较这两个字段是否自洽，又会漏掉两者一起写错。[受限求解—叙述反例](https://arxiv.org/html/2606.19588v1#S3)因此要求分别保留原formal对象、solver状态、结果复述与最终结论，将后两者各自对同一可信结果核验，而不由任一monitor代签全部链路。对答案映射已固定且可计算的binary对象，可以由可信renderer直接交付结果，移除这条自由叙述路径；这不解决原自然语言形式化是否忠实，也不证明开放答案能被同样封闭。有限SAT构造中的静态加固虽减少绝对失败，仍留两类盲区，不能把残留组成比例或少量自适应测试授作普遍防御。形式化、求解、全部叙述/监控和独立原题核验都付费；映射、solver或renderer不可信时保Unknown、原证据与人工核验，不用解释流畅、字段一致或确定性引擎批准最终答案及真实动作。<!-- source-family:SF-2026-ARXIV-2606-19588 -->

### 多模态补证、测量与可复用 Payload

从 API 返回的字段转向图像和视频时，要再区分三种操作：重新看清同一来源、从另一来源取得支持，以及把观察转换成可计算数据。分辨率变高、返回了数字或生成了一张图，都不自动增加独立证据。

多模态任务还要决定 perception 是 Context 的固定预处理，还是一个按需 Tool。把全部媒体先编码，控制流最简单，
但长视频/高分辨率会耗尽 token 并因 downsampling 丢细节；把 crop、ASR、OCR、frame seek 暴露成工具，可以由
Agent 针对 uncertainty 主动取证：

```text
coarse native perception
→ identify unresolved region / time span / modality
→ typed perception-tool request with budget
→ source-linked observation
→ continue, verify or abstain
```

这不会把 tool observation 变成真值，也不会证明“主动看更多”总是更好。调用位置、crop/segment identity、媒体
revision、cost 与返回 provenance 都要进入 run；错误 perception 可能诱导后续工具形成自确认。固定预处理在短
媒体、低延迟或 deterministic coverage 优先时仍合理。OmniGAIA 只为 native perception 与按需 tool 的组合提供
受限实验，不把其模型排名或 LLM judge 结果写成通用架构优势。

主动看清图像还不等于取得可计算的量：对图表，可以先从原图提出图元、图例和坐标轴，将图元位置按轴标定与插值转换为数值，再交确定性算术消费者，而不继续只让模型读放大的crop。[这一受限测量分支](https://arxiv.org/html/2510.04514v1#S3)需要绑定原图位置、轴类型/尺度、单位、图例和遮挡人口；crop不会增加原图没有的精度，OCR或归一化也不能将K等倍率删掉后仍当等义数字。图元检测、数值提取、运算及最终回答应分别核验，模型自验或失败后让原MLLM再答不是独立truth或fail-closed；3D、radar等不支持切片须保留。专用工具的局部收益还包含额外调用、示例与验证预算，不能全部归于测量接口，工具机显存也不代表闭源模型全驻留。全部分割/OCR、标定、插值、API重试与独立数值/单位核验均计费；轴、单位、图例或误差支持不足时，保原图、可靠表格/源数据与人工复查，允许Unknown，不由输出格式、局部高分或自动恢复批准数值正确、全图型通用和净速。

<!-- source-family:SF-2025-ARXIV-2510-04514 -->

几何工具之前还可以先显式提出要算的reference frame与objective，再从派生视觉几何取量、按variable type注入预备公式并让模型写代码。[GCA的受限分支](https://arxiv.org/html/2511.22659v1)把问题合同、测量和执行分开，却仍是prompt/procedural先后，不是已实现独立语义/type validator；MUST、immutable或固定公式context不保证代码实际遵循。姿态、尺度、对象对应来自预测工具，同模型配准又可共错，数值精细不补真实标定。应共同保存坐标/单位合同、原图与工具版本/权限、实际变量和代码，外部语义、坐标与真实执行核验是仍需建立的系统要求，不冒论文已实现硬gate。错误中formalization占比不等全部样本准确率，漏坐标变换和benchmark反退须保；全部工具驻留/重建/分割、模型多轮/code执行与独立原图回归全费。合同、几何或预算未闭时，保明确单位/原观察、可信测量或solver和人工/独立检查，允许Unknown，不由formal名称、固定公式或工具返回批准严格语义正确与净速。
<!-- source-family:SF-2025-ARXIV-2511-22659 -->

按需perception还能把“全时间覆盖”和“局部细节”暴露成不同工具接口：低频overview先覆盖整段，skim在候选长区间抽取稀疏观察，focus只对短clip增加采样密度；controller依据累计history选择下一interval，不必按不可回头的coarse-to-fine流水线执行。返回物仍是被视觉模型解释的观察，须绑定媒体、区间、采样及解释器身份，而不是把storyline当原始事实。[受限视频对照](https://arxiv.org/html/2603.20185v1)把选出的同一frame集合单独交给直接回答模型，以区分选帧与交互轨迹的贡献，但这个事后对照并非同前缀、同总预算的因果证明；subtitle、工具frame预算和模型不同也须分账。更少frame/token在原实验仍伴更长API墙钟，轮数上限更不等于调用或token全预算，达到上限后强制回答不证明证据已经充分。额外视觉解释、reasoning/history和工具调用均计费；overview遗漏、局部证据冲突或预算耗尽时，保留确定采样/原媒体、明确Unknown与独立核验，不从稀疏取证签发全部视频覆盖、真实行动或生产SLO保证。<!-- source-family:SF-2026-ARXIV-2603-20185 -->

工具返回的“可供模型理解的观察”与“可供后继工具计算的数据”还应分开。把mask、depth或相机参数改写成一句描述，可能帮助当前推理，却不能让后续程序重用原数组。一个受限多模态工具分支在同query内保存真实payload，通过Environment Update向模型广告image handle与typed data descriptor，再由接收工具解析引用；视觉附件用于检查，bindings用于计算，两者不是彼此的事实替代。[同任务消融](https://arxiv.org/html/2610.26860v1#S3.SS4)支持在所测harness中保留可重用视觉artifact的增量，但schema与rendering未分别隔离，最后一步也同时增加图像附件及可寻址引用，不能把全部差额归给key本身。引用、payload、渲染与接收工具需共同绑定版本/作用域，并计入存储、传输、额外模型、工具及执行费用；原件检测错误仍会被复用，模型token成本也不等净成本。短任务仍可直接返回观察，payload不可可靠解析或来源不明时回到原媒体/显式重新取证，不让registry存在替代权限、来源支持或最终验证。<!-- source-family:SF-2026-ARXIV-2610-26860 -->

观察工具也可以提供两种不同的补证，而不让每次调用都等同取得新真值：一类按当前框裁剪原图再编码，只改变同一来源的可读分辨率；另一类从声明类别的参考库取正常exemplar作对比，增加的是外部支持人口。[AgentIAD首版的受限分支](https://arxiv.org/html/2512.13671v1#S3)用GT区域/已知正常标签和teacher制备轨迹，再训练模型交替选择这些观察与回答，部署不能继承造数时的GT。空参数参考查询仍依赖类别/库内容与排除规则，不是独立传感；应保存原图/框坐标、crop/reencode、类别与库快照、每次返回和观察token的loss角色。频率reward直接偏好更多CR，不证明比较必要或获得了独立证据，平均调用惩罚亦非硬turn/时间上限；lasttooloutput与assistantturn的mask口径、SFTreference/GAE-v组基线未齐时不补完整GRPOrecipe。必须分别验无需工具、有效补证、错误参考及最终答案，平均binaryacc不是定位/类型或真实现场安全。全部GT/正常样本与teacher造轨迹、SFT/RL失败rollout、裁图/参考读取和独立视觉/工具回归均费；框、库或净质量失配时，保原图直接读、可信固定窗口/明确来源参照与不调用/Unknown，不由合法工具序列、高调用率或可见理由批准证据充分、解释忠实与完整效率保证。<!-- source-family:SF-2025-ARXIV-2512-13671 -->

当工具能正常返回却给出错误视觉定位时，修复消费者还可在训练中按工具初始对错分配不同奖励：先让模型读取原图/指代并提出tool query，再把返回box交给第二轮修订；用GT区分“原来已对且继续正确”与“原来错而被修好”，使后者得到更高奖励。[VG-Refiner的有限实例](https://arxiv.org/html/2512.06373v1#S3)只更新refiner，不让工具同步进化，也不在部署取得GT；文字rethink与format合格都不是独立纠错证据。Threshold reward不会继续奖励已正确box的细粒度IoU提升，工具错误子集上的CCR/NSRI亦须配合原来正确项的破坏率与全体结果，否则救援增多仍可伤好输入。统一single-stage JSON的PiTER和原两轮调用是不同协议，不能用去掉CoT的分数代表全部scaffold本征能力。双工具造数/GT、全部rollout训练、两轮与工具推理及独立grounding/旧QA回归都付费，有限工具与若干退步不授任意错误可修或通用能力无损。工具支持、质量或预算失配时，保原box/来源、独立观测核验与人工澄清，不让模型解释或较高纠错分自行认证真实对象和下游执行。

<!-- source-family:SF-2025-ARXIV-2512-06373 -->

当 browser 或 GUI 是必要 fallback，观测身份还须绑定实际执行主体。画面上的应用名、布局和“可信”提示只是 visual evidence，不等于真实 package/provider principal；Agent 使用的 automation virtual display 也可能不同于用户查看的 default display。若恶意 app 已获 overlay/Accessibility 权限，它可以只在前一 surface 呈现假控件；用户在另一屏没有看见异常，并不能确认 Agent 的观测未被替换。observer 应记录 display/surface 身份和目标主体，可信 executor 再按真实 provider、授权 scope 与 effect identity 验证 action，不能从视觉名称直接继承权限。<!-- source-family:SF-2026-ARXIV-2602-10915 -->

这增加主体解析、跨 surface 审计、权限核验和 effect receipt 的成本；无法可靠绑定时应回退可验证的 typed API、停下请求人工确认或拒绝敏感动作，而不是把截图一致当授权证据。预装/既有特权是上述失效条件，不是无权限远程攻击保证。结构化接口、XML 标签或 TEE 设计也不自动保证 semantic intent：optimistic token 若允许先执行后审，撤销只能阻断未来动作，不能追回已发数据或支付。[Aura 的必要机制与反侧](https://arxiv.org/html/2602.10915v1)使用模拟 Gemini/structured mock APIs，对比真实 GUI baseline，不能据此归因同模型单因素安全收益或宣称生产 non-bypassability；本节只补观测与真实执行身份，权限与 taint 的通用治理仍由第72章拥有。

界面操作还可把模型思考的等待窗口用于有界分支探测：MobileExplorer 并行探索候选 UI 路径，把观察组织成结构化提示，再交给后续决策消费；但探测本身可能已改变应用或外部状态，不能当作免费的只读计算。平台因此应限制可探测动作、记录分支和实际观测身份，并在当前界面仍与提示匹配时才使用它；这些是本项目的执行条件，不是原文已证明的安全门。pHash 接近、Back 或 Home 后重放只能提供近似界面恢复，不能认证 backend 状态一致或撤销已发消息、付款等 effect。并行取证增加探索、存储、回退/重放和验证成本，低风险且可恢复的路径才可能用等待时间换少量串行动作；身份漂移、不可逆动作或恢复不明时，保留逐步观察与可信 executor/人工确认。原主实验的 host emulator 与目标模型设备分工不能写成全部计算均在一部手机或生产可靠性已证。<!-- source-family:SF-2026-ARXIV-2605-26546 -->

### Computer-use Action 与完成判断应优先读取程序真实状态

API 不是所有任务都具备的条件。GUI fallback 不改变前面的责任分离，只让对象身份与状态读取变得更困难：定位一个像按钮的区域，是动作候选；当前程序承认它对应哪个对象、动作造成什么变化，才是执行与结果证据。

纯 pixel observation 通用，却会把隐藏控件、滚动、渲染延迟和视觉相似状态混在一起。若应用暴露 accessibility tree、DOM、process/file state 或 API receipt，Agent 应把它们作为 program-state observation 来选择 action，并让 finish gate 独立读取 effect state；截图保留为覆盖缺口和跨应用 fallback。

压缩后的程序视图仍须引用真实对象，而不是把行号或短label当稳定身份：先在压缩前绑定AX对象reference，每步执行前live resolve；跨GUI/AX等channel发生mutation时，失效当前working snapshot与find cursor，再读真实状态。[受限混合接口](https://arxiv.org/html/2610.41432v1)允许保留仍有资格的reference和diff，却不能沿用已失效的观察来解释它；有序batch遇失败停止也不是原子事务。

GUI layout lease可核bounds、window、z-order、focus与target point，只覆盖几何资格，不证明同layout的内容/业务语义未变。Delivery、effect_unknown与已观察effect须分列，可能排入OS队列的动作不因返回不确定就盲重放。Reference维护、live读取、layout检查、锁与全部model/执行费保留；有限OSWorld中GUI省steps但部分模型时间反增，evaluated与released实现也不同。接口、状态或费用不合时，停下重观测、保逐步原GUI/AX或人工处理，不用短视图/少调用签发完成与生产安全。
<!-- source-family:SF-2026-ARXIV-2610-41432 -->

任务要求“处理所有匹配项”时，最后一张成功界面还可能缺一份遍历证据：屏幕只见当前几行，既可让只处理一项的任务被误收，也可让全部项已处理却无法同时展示的任务被误拒。一条[受限移动端执行分支](https://arxiv.org/html/2611.02644v1#S3.SS4)让模型只提出per-item动作、scope与停止条件，由host在观察到target变化后记录handled项，并把stopreason与是否到达列表末端交给completionaudit；跨app最后结果帧是另一输入，不是最终当前帧的替代真值。Count到达、无进展停止和listend不能混称完整覆盖，条件不在当前control附近时应交回重新取证；hostgrid/text变化也不认证后台业务效果。原同build AndroidWorld的audit关闭仅一trial、开启三trial，false-done差额和后来timeout改unverified不授统一因果；fixture速度对照同时改变路由/loop，也非coverage记录独自加速。记录、滚动/复查、跨app帧、所有模型audit/失败重试及独立结果核验都付费；列表会变、身份或覆盖不可核时保逐项真实状态/receipt、重新观察与unverified，不让一个局部效果或一次end标记替全任务完成签字。<!-- source-family:SF-2026-ARXIV-2611-02644 -->

截图中的目标尚不可见或尚未可操作时，定位器分数再高也不能直接产生有效click。[IGG的受限评价](https://arxiv.org/html/2610.32536v1)把先选并执行reveal动作，与目标出现后的识别和坐标定位分开：同一goal-only任务可比较只告知动作类型、给详细步骤，以及已由参照执行reveal后的最终点击。后者改善更大不意味着所有失败都只有一个原因，动作类型提示弱也不等详细procedure无用。滚动、hover、打开/移除遮挡、等待或拖曳都会改变后续可见状态，需读取新观察，不能在旧截图上把隐藏目标当已定位。其mock环境以稳定targetID在clicktime验收，错误click仍可触发转移；命中只证明该有限目标，不替业务effect、授权或一般导航成功。人类只测少量任务且动作额度口径不同，不能把人机总体差当同预算上界；success-only效率相对一条非最优参照，也不能替全任务失败费。有限mock-real配对与视觉相似只支持所测界面，不认证任意真实应用。全部环境/reset、截图、reveal/等待、模型/API与真实交互回归均计费，异servingstack时长不授硬件归一速度。目标支持、页面revision或时限不足时保原截图/程序状态与逐步重观测，必要时澄清或人工处理，不让一次看起来正确的定位批准不可见控件和副作用。
<!-- source-family:SF-2026-ARXIV-2610-32536 -->

程序状态还可以分成可复用的访问拓扑与此刻可交互的对象，而不要求模型逐次导航到每个控件。一条[受限声明式GUI分支](https://arxiv.org/html/2510.04607v1#S3)将预建导航图压成带共享子树引用的forest，静态目标ID只供执行器解析访问路径；设置状态或读取动态内容的复杂接口则只消费当前屏幕的accessibility标签，不沿用静态ID。两套身份须绑定应用build、拓扑与当前观察，复杂交互后先停下重观测，不能让历史路径或模糊名称自动取得当前对象资格。封装导航与click、同call顺序执行多个目标也不是原子事务；原实现找路时优先用OK关闭窗口可能保存修改，不能把这种动作当无effect导航或默认用户同意。其Office单应用对照保留这条policy/mechanism分工，但动态控件、条件化名称与自由绘制仍可能失效；较少模型往返也受成功子群统计、每应用人工建模和较长forest输入限制。探索/版本维护、上下文/按需查询、被动数据读取、全部动作/重试及独立effect回读均计费；身份、权限、动态支持或预算失配时，保留当前tree/截图、逐步GUI/API和人工澄清，由可信executor而非目标ID批准提交。<!-- source-family:SF-2025-ARXIV-2510-04607 -->

但 program-state observation 也不是“压缩得越短越好”。Accessibility tree 省去大量页面细节，适合预算紧或无法稳定利用长输入的模型；HTML 连同布局线索保留了被压缩视图丢掉的元素关系，在模型能消化长上下文且有足够推理预算时，可能降低 action grounding 错误。选择表示时应以同一任务、同一 action API 比较成功率、无效元素引用、输入成本与尾延迟，再按模型和任务类型选择；不能由某个模型的上下文窗口上限推断它一定会用好更长页面。

输入超过预算时，也可以让当前意图参与逐层选择，而不先把整页压成同一份短表示。[一条受限DOM分支](https://arxiv.org/pdf/2504.20801v1)先按功能将页面分块，再在所选语义分支内递归收窄，给局部元素保留祖先context；填写时同时保留整份form、已填值与动作历史，再根据实际状态修订下一步。树结构与相似页面合并不证明语义完整，早期选错分支会隐藏真正目标，模型推测的用户意图也不等授权；需保原页面、选择路径与当前元素身份，独立验动作和outcome。压缩、逐层调用、回溯与整链回归均付费，有限页面coverage或成功请求不能代真实漏洞、全部功能或安全。分支不缩、关键上下文缺失或页面漂移时，应退回完整快照、普通DOM/API定位与人工澄清，不由较短context自签无损或执行许可。
<!-- source-family:SF-2025-ARXIV-2504-20801 -->

GUI的短观察还须保留“当前哪些元素被前景挡住”，而不只挑与指令相关的文字。一个受限a11y分支先用相邻screen的元素对应与关键词提出modal候选，把foreground与background分层，再按应用region组织、去重并截断长文字；这些是派生观察，名字匹配、中心点和边缘位置都不认证真实可交互或授权。[有限OSWorld对照](https://arxiv.org/html/2605.00551v1)中，完整组合改善总体pass@2，单独modal或分区反可更差，特定应用也偏好较简单分支，不能把少token当完整观测。规则制备、元素匹配、序列化与后续model调用均计费；弹窗误判、关键文字被截或页面状态漂移时，应回原tree/截图核查当前阻挡与目标，不让压缩表示或自动关闭动作自签用户同意、权限及任务完成。<!-- source-family:SF-2026-ARXIV-2605-00551 -->

保留历史 observation 还能减少重复 action，但完整历史会持续挤占 Context。若用差分历史，必须绑定基准页面 revision、每步 action 与 diff 顺序，缺段或状态漂移时回退到完整快照。现有 WorkArena L1 的 330 题、最多 15 步实验只支持这种条件性表示取舍：作者将专有/开源模型作为能力代理，HTML 与 a11y 的 token 量级不同，历史差分实验又固定在 a11y；它既未给出生产 latency/SLO，也未证明 HTML 对所有 Web Agent 更好。<!-- source-family:SF-2026-ARXIV-2604-01535 -->

程序状态可能不完整、权限受限或与画面不同步，因此不能静默取代视觉。每个 action 要绑定 observation revision，completion 需要 effect evidence；两路冲突时 defer/复查，而不是由模型叙述宣布成功。

### 视觉定位的候选、缩放与校正

仍需视觉时，目标解释、局部再观察、坐标校正和置信读出各自产生候选，不是连续取得四份独立真值。共同底座仍是同一截图及其坐标变换；页面一旦变化，旧候选就必须重新取得当前执行资格。

视觉fallback中的目标解释与坐标定位还可分责：先让模型按原指令和截图提出更明确的控件描述，再由grounder同时预测click与目标框；只有预测宽高满足“小边及另一边上限”的联合条件时，才围绕预测click裁取局部、恢复到输入尺寸并做第二次定位，否则保留第一轮。框尺寸是额外观察需求的代理，不是置信度或真实目标证明；派生描述也可能误解意图。原指令、改写、原截图、局部坐标变换与最后action-target应共同可回指，这是执行接口验收要求，不冒称该定位研究已实现完整guard。<!-- source-family:SF-2026-ARXIV-2603-17441 -->

[预测尺寸触发定位的有限对照](https://arxiv.org/html/2603.17441v1)中，无条件zoom在低分辨率任务反退，条件zoom也非所有切片都改善；加入更大改写模型后的精度不能当作小grounder同预算收益。改写、局部处理、重新编码与第二次推理共同付费，静态点/框命中不证明真实点击effect、当前页面仍有效或生产尾延迟。描述失配、坐标/页面漂移或额外调用不合成本时，保留原截图与一次定位、核可用程序状态或请求澄清；已有revision、权限与effect-time验证仍负责动作提交，而不由单个小框自签执行。<!-- source-family:SF-2026-ARXIV-2603-17441 -->

局部定位还可在同一截图上维护一条可退回的ROI搜索，而不把第一次crop变成不可撤销的事实：一条[受限双向分支](https://arxiv.org/html/2511.13087v1#S3.SS1)把当前ROI、已还原到原图的预测点、累计越界次数和位置history作为搜索状态。点落在当前ROI内时，从远离预测的一侧收缩；越界时可扩回上下文，累计扩回预算耗尽后改用保守收缩，而不因一次正常预测便重置预算。尺寸阈值或近期点的稳定只停止搜索并交付候选，不证明目标正确；错误但稳定的点仍会锁定错误区域。应共同绑定原截图revision、crop/resize与坐标单位、尺寸proxy、history的取样和最终取点规则，不能把长度阈值写成面积，也不能把最近几个valid点与连续几步有效混为同一协议。该分支的有限对照支持双向恢复相对单向缩小的取舍，但低分辨率场景zoom会反退，改写过度细化也可误导grounder；good-ROI上的条件准确率不能替端到端点命中，更不替真实click的effect。全部重复定位、原图裁剪/缩放、改写、API和独立回归均付费，平均原型耗时不签交互尾延迟或共置加速。全无效、边界/单位未闭、页面漂移或预算不足时，保留原图与一次定位、程序状态核验或澄清/不执行；当前公开实现的局部坐标还原不认证全部历史实验或完整harness可运行，可信executor仍另核权限与effect-time前提。
<!-- source-family:SF-2025-ARXIV-2511-13087 -->

位置命中与自报置信度还可以作为不同训练对象：用点是否落GT框训练定位，同时让模型输出c，以平方误差拟合由框中心、宽高和点偏移构造的softtarget。[HyperClick的受限分支](https://arxiv.org/html/2510.27266v1#S3)把几何反馈接到自报读出，却没有把这个形状分数变成点击正确概率；框内偏离中心仍是正确点，目标分数却可小于1，框外置零也不使它成为归一概率密度。因而拟合该target或阈值筛后较准，不自动取得Bernoulli校准、自知或安全资格，固定点多次续写c的稳定也只测条件自一致。须共同绑定截图/框与坐标单位、目标宽高尺度、hit标签、softtarget和生成/阈值策略，另验命中率、真实riskcoverage及当前action-target；局部reward消融和静态定位不能替多步效果或拒绝策略验收。全部GT/筛样重采、coldstart与RL、置信生成/选阈和独立新旧任务回归均计费，部分尺度和任务仍反退；分数、目标或净质量费用失配时，保一次定位、程序状态/原图重检、澄清或人工处理，可信executor继续核revision、权限和effect，不由高c批准真实点击与任务完成。
<!-- source-family:SF-2025-ARXIV-2510-27266 -->

视觉候选已经生成时，还可以把坐标校正作为独立的有状态变换，而不再次让模型重述目标。一条[受限控件校正分支](https://arxiv.org/pdf/2509.02444v1)保留落在已检测bbox内的click；落在所有框外时，按点到矩形的距离选择最近框，再提出其中心作为修正点，同一画面上已失败的校正则可进入不再重复该变换的历史。这依赖框确为当前可交互区域、意图属于其中及失败可观察，几何最近不认证用户目标，perceptual hash相同也不证明页面、权限或动作前提未变。原点、框集合、坐标变换、观察revision、失败依据和采用/绕过校正的选择须分别保留；没有画面变化不自动证明动作未生效，绕过校正更不能自动批准执行原click。检测/parse、hash与历史维护、所有重试及独立effect核验都付费；框缺失、状态冲突或净收益不明时，应回原图/程序状态重新定位、澄清或停止敏感动作，而不以“已落框”或“曾失败”替代可信executor的提交与完成判断。
<!-- source-family:SF-2025-ARXIV-2509-02444 -->

额外局部读取也可以由当前动作失败触发，而不只由预测控件尺寸触发：先提focal point，构造多个crop/zoom视图分别预测，再把候选位置画回截图供选择；同一画面上此前失败的focus可另以编号landmark保留，避免反复搜索。[RegionFocus的受限接口](https://arxiv.org/html/2505.00684v1)在动作产生有意义状态变化后清空这份历史，初始预测仍读未标注图。候选map与失败map记录的是模型尝试，不是网页真实控件、独立证据或执行许可；静态截图的自评trigger也不能冒充动态环境反馈，crop/upsample不会创造原图没有的细节。实际系统仍须将截图revision、坐标变换、失败判断与预算绑定，页面漂移或判断不可信时丢弃旧标记、回原图/程序状态重新核验，而不是让“曾失败”永久排除真正目标。多crop、自评、聚合与新增browser action全部付费，原对照的交互step数还排除了聚焦开销，且部分网站/类别反退；预算耗尽或净质量不合适时保一次定位、原始观察与人工澄清，真实effect和任务完成继续由独立gate验收。<!-- source-family:SF-2025-ARXIV-2505-00684 -->

<!-- source-family:SF-2026-ARXIV-2607-22798 -->

## Tool Admission 与 Interaction Latency 必须分开控制

前面先建立正确性边界，才能讨论把等待藏起来。串行路径容易理解和追责；只有一部分工作可以安全提前时，overlap 才是候选优化，不能从“可能更快”倒推“允许先做”。

若 `R` 是可与工具等待重叠的剩余推理时间、`L` 是工具等待，理想串行部分为 `R + L`，理想重叠部分为 `max(R, L)`，最多隐藏 `min(R, L)`。实际净收益还要扣除预测、核对、排队干扰与错误分支的代价；这只是无额外依赖时的关键路径上界，不是给任意 Agent 的延迟预测。即使墙钟收益为正，总调用费用仍可能增加。

<!-- semantic-body-binding:SF-SPECULATIVE-INTERACTION-AGENTS-BUILDING-REAL-TIME-AGENTS-WITH-ASYNCHRONO:start -->
复杂多轮 tool path 若等完整 reasoning 后才开始交互，用户看到的 latency 由最长链决定。Agent 可在低风险、可取消的边界并行准备候选 tool call 或 UI response，但只能把它们作为 proposal；authorizer 和 side-effect identity 在真实执行前统一 commit，错误分支必须可撤销。收益是隐藏思考延迟，代价是浪费、重复调用和 stale observation；不可逆工具、权限不明或 cancellation 不可靠时回退串行。
<!-- semantic-body-binding:SF-SPECULATIVE-INTERACTION-AGENTS-BUILDING-REAL-TIME-AGENTS-WITH-ASYNCHRONO:end -->

Streaming 输入还要区分“可能需要某类工具”和“调用意图及参数已经稳定”。第一个 token 或局部 utterance 只能触发
可取消的准备；dispatcher 应跟踪 tool identity、argument prefix 和 intent margin 随新输入的变化，在稳定条件满足后
才提交只读调用，有副作用的调用仍等待完整 request 与 effect-time authorization。未稳定、发生反转或超过预算时，
继续收集输入、取消 draft，或回落到完整 query 后串行执行。

这种 admission 可以隐藏部分检索延迟，却会用错误预取、取消开销和 duplicate suppression 换响应速度。稳定度不是
权限，也不是事实置信度；阈值会随模型、语言、tool catalog 与网络延迟漂移。不可取消、参数长、权限高或错误调用
代价大的工具应继续等待完整意图，现有实验也只支持其受测 streaming retrieval 合同，不证明任意实时 Agent 都受益。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-20113:start -->
用户输入尚未结束时，提前做只读检索可以把工具等待藏在剩余输入中，但“后来top1不再变化”与“某次prefix已取到gold”是不同离线量尺。[受限Streaming-RAG分析](https://arxiv.org/html/2606.20113v1#S3)前者要看此后所有prefix，后者只记gold首次进入topK，甚至不保证后来一直保留；二者都不是线上可直接读取的置信阈值。可隐藏工具时长只是一项条件预算，不含错误提前发起后的re-fire损失；受测H取最大值的query仍可净变慢，V=0也不免误发。固定网页/lexical BM25、gold可定位子集与人工校准异步harness不认证所有请求已获足证据或真实ASR/LLM部署收益。若工程上提前dispatch，还须另外实现并验收触发、取消、重复调用与最终完整query的结果仲裁，不能归为本篇已验证能力；副作用工具不得沿只读检索资格提前提交。全部prefix检索、生成/反思、误发重做与读到末尾的基线均计费，意图不稳、工具不幂等或净收益不合时，等待完整query并保显式确认，而不由离线稳定曲线签发执行许可。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-20113:end -->

### 可预测的只读调用可以与 Decoding 重叠

等待模型生成完整 call 再执行，最容易保证顺序与副作用安全，却把工具 latency 全部放在关键路径。若当前 symbolic future
足以唯一预测一个只读、幂等且可取消的调用，runtime 可提前启动；speculator 只拥有 provisional call，exact action match、
schema/version 与权限检查通过后，结果才能注入模型状态。它降低延迟，也引入误预测浪费、stale result 和竞态；有副作用、
参数未定或权限敏感时必须串行回退。论文结果只支持作者工具、模型和 workload。

<!-- source-family:SF-2026-ARXIV-2605-15077 -->

假设还要 80 ms 才能生成完整调用，工具读取需要 120 ms。串行等 200 ms；若现在已经获准发出这次读取，且预测完全匹配、结果仍有效，理想等待是 `max(80,120)=120` ms。省下的是两者较短的一段，不是整个工具耗时。若预测错了且不妨碍主路，仍须在第 80 ms 发出正确请求；若错误请求占住唯一执行槽，还可能更慢。即便结果最终丢弃，请求参数也已经发出，所以发起前要先核实这次读取和参数披露是否获准，复用前再核对实际调用。

工具推测还可以同时选择是否等待reasoning及是否值得占用引擎：早步直接提出搜索动作，模型自评不足才切回“完整主路推理、旁路先做候选、匹配后复用”；再按当前prefill/decode负载、候选命中与可重叠工具时间决定是否发出推测，并让有用窗口短的请求优先。[SPAgent的受限搜索分支](https://arxiv.org/html/2511.20048v1#S3)中的直接动作阶段改变原策略，不能继承后阶段exactmatch的轨迹保持，更不因自评分高就取得安全权限。阈值、phase、profile/排队时钟、动作与环境身份和结果新鲜度须共同保存；独立命中与全重叠假设只给净益代理，贪心首个非正停止不证明全局最优，短输出也不保证prefill或主请求受阻免费。只读搜索仍会在issue-time暴露参数，缓存进行中future不授跨用户/状态复用；副作用与高风险调用继续等待可信executor。有限任务有accuracy下降、更多候选与高load反会更慢，命中率仅verified人口不代全任务质量。全部推测/自评、profile/cache、废弃API和队列机会成本均付费；phase、状态或净质量费用不合时，保完整reasoning、verified-only有界预取或串行真实调用，不由平均latency/高自评批准所有SLO、轨迹无损与工具安全。<!-- source-family:SF-2025-ARXIV-2511-20048 -->

提前发出下一请求，还须保证推测工作不会挡住已完成的真实路径。一条[受限动作推测分支](https://arxiv.org/html/2510.04371v1#S2)先猜当前API的返回、据此构造下一调用并暂存future，真实返回后再由原policy重算调用、匹配后复用；但打印算法先等待预测器，理想时延分析却要求真实路径先完成即可继续，两者没有自动相同的竞速/取消合同。快模型平均较快不保证每次先完成，调用命中率也不等整turn预备完成或净墙钟收益。完整principal、状态/版本、新鲜度和随机性仍须核验，同参数不保证逐次轨迹等价，补偿更不能抹去已发消息或真实损失。快慢模型、错分支、共享队列、future驻留、取消与结果验证均计费；不可隔离effect、取消不可靠或净收益不成立时，保留顺序真实调用和获准只读prefetch，不由“lossless”或一次覆盖写入认证安全、降本和时延界。<!-- source-family:SF-2025-ARXIV-2510-04371 -->

若下一条调用尚不能唯一确定，先行工作还可以把结构预测与参数求值分开：从历史 tool 类型/status 序列提议候选，再用当前已完成事件的真实 payload 按字段、索引或格式规则晚绑定参数；模式的历史命中率只给资源投入排序，不授执行权限或当前参数正确性。完整且经 policy 声明可安全预取的调用才进入 shadow 执行；缺参数时只准备 runtime，副作用操作只允许已验证的 dry-run/staging 变体。真实 actor 随后发出匹配调用，executor 再检查状态、schema、身份与权限，才能复用已完成结果或晋升在途工作，不能仅凭 tool 名与参数 hash 跨环境提交。[受限原证](https://arxiv.org/html/2603.18897v1)支持这种预测—晚绑定—确认分工，不证明取消可瞬时回收全部资源、任意副作用隔离或生产无干扰；模式采集、匹配、缓存、额外调用和废弃工作均付费。历史失配、状态变更、无法撤销或净费用不合算时，保留完整调用后串行执行，不用高预测置信度替代 effect gate。<!-- source-family:SF-2026-ARXIV-2603-18897 -->

调用可以安全预执行后，还要决定让近似agent领先多少步：固定短窗口在负载稳定、训练流量不足时容易审计；窗口过长会把target拒绝后的后缀都付费。一个[受限动作级规划分支](https://arxiv.org/html/2509.01920v1)从已验证的partial trajectory在线预测下一段可匹配长度，完整投机episode返回后再训练独立预测副本；训练期非对称回归改变保守程度，推理期offset则不重训直接调窗口。控制器只分配proposal预算，target匹配、真实observation和executor权限仍分别验收，不能把动作一致换成随机采样分布等价或提前提交副作用。原v1的reward文字与mismatch终止定义冲突，因此不照用该TD奖励recipe；局部低成本配置也会比固定短窗更慢，不授无损或统一Pareto改进。预测、episode收集、训练双副本与同步、取消和废弃调用均付费，平均窗口不是实际并发测量；分布漂移、更新不稳定或净收益不足时，保留固定短窗和完整调用后的串行执行，而不让预测长度取得正确性权。

<!-- source-family:SF-2025-ARXIV-2509-01920 -->

但“提前执行同一个调用”与“用更便宜的模型提出一个可接受的不同动作”是两条分支。开放网页检索中，两个 Search query 可以字面不同却都推进任务；于是可并行生成带 reasoning 的小模型 draft 与跳过 reasoning 的大模型 draft，按 Search/Visit 类型及长 reasoning 是否需要保留选择 proposal，再由大模型 critic 的 Yes/No log-probability margin 决定采用或回退完整 reasoning。这里 critic 判断的是轨迹连贯与预期进展，不是 exact action match，也没有经典 token speculation 的 target distribution 保持证明；第48章的分布保证不能移交给这类 semantic acceptance。

这一分支用额外双 draft、critic 调用和阈值校准换取较少昂贵 reasoning，但也引入错收、错拒和共同模型盲点。作者的 Search/Visit、固定 Bing/Jina 后端及有限模型/任务对照只支持局部延迟与最终 pass@1 取舍；embedding oracle-action 相似度和原动作 NLL 也不是完整动作正确性或真实 entropy 认证。即使 semantic critic 接受，executor 仍须独立检查 schema、权限和副作用，不能把“有用”变成提交许可。阈值失准、环境改变或动作不可逆时保留完整 reasoning、确定性检查和串行执行；回退更强模型本身也不保证事实正确。<!-- source-family:SF-2026-ARXIV-2603-07416 -->

代码解释器有一个更窄的 overlap 分支：生成流形成完整 AST 语句后，隔离的持久会话可先执行该语句，同时模型继续生成后续代码；早期错误可停止无用的续写。与预取只读结果不同，这会改变解释器内的变量状态，不能把每个前缀都视为可撤销的外部工具调用。执行器必须先限制文件、网络与外部副作用，把中间状态锁在本次 sandbox；只有最终程序和授权通过后，才允许把结果跨出隔离边界。语句切分、启动与动态批处理增加开销；生成快于执行、跨语句依赖复杂或隔离不可靠时，完整生成后再运行仍是安全且可能更快的路径。`arXiv:2604.00491v1` 的 Python 解释器实验只证明其受测代码任务和环境下的延迟/早停收益，未证明外部副作用可以提前提交。

<!-- source-family:SF-2026-ARXIV-2604-00491 -->

多轮 proposal 的计算也可以先由弱模型承担，而把强模型留给语义审阅：让 weak agent 在真实低风险只读观察上草拟若干步，在 mutation 被 hold 的边界前，由 strong model 保留最长语义有效前缀，并在首个不接受处给出一次 fused repair。这里投机的是整段 Agent 决策，不是第48章保持 target law 的 token sampling；省的是 strong decode，不保持强模型原策略分布。只读是否获准、mutation 是否真的被截住，仍由工具分类和可信 executor 决定，模型审阅不补发权限。<!-- source-family:SF-2026-ARXIV-2610-21463 -->

[SpecAgent 的受限实工具对照](https://arxiv.org/html/2610.21463v1)中，部分任务仍损失质量，真实 MCP 的延迟也并非一致下降；HBM traffic 又是估算，FLOPs 可增加，不能概括为更快且更省。weak rollout、真实 reads、强核验/repair、额外状态与全部费用应共同计量。已经发生的 read 日志、信息暴露及未被 hold 的用户回复不能撤回，保留一个语义前缀更不等事务回滚；分类、反馈或净收益不可信时，回逐步强生成、完整审阅与原 executor 硬门，不从“draft”一词推定没有真实 effect。

继续减少交互轮次时，需要区分两种优化：逐个核对最终动作后复用预执行结果，保留原 actor 的决策边界；仅确认宏序列的首动作，再由 executor 接受其余动作，则改变了决策策略，不再是无损复用。后者可以用历史轨迹筛选宏、隔离 draft state，并在提交前检查状态和动作风险，但历史匹配概率不能证明当前后缀合法，首动作相同也不能证明后续决策相同。

因此这条近似分支须同时评价结果变化和关键路径净收益，保留逐步确认作为回退；宏命中或跳步更多不一定更快。快照、预执行、重放与额外模型资源都应计入成本，未知或不可逆副作用不能由模式置信度放行。[Speculative Macro Commit v1 §3–5](https://arxiv.org/html/2609.03236v1)的论文级实验展示了这一取舍，但也出现任务成功率下降；其专用动作检查不证明任意服务的隔离或原子提交，公开代码未取得也不能宣称实现已验证。

### 异步交互可以隐藏等待，但 Speculative Effect 必须延迟提交

串行 reason-and-act 在用户输入和工具返回完整后才继续，语义最清楚；实时交互中，模型推理和慢工具 I/O 会叠加成明显等待。另一条分支把 partial user input、tool completion、agent reasoning 与 interrupt 分成独立事件流：模型可以提出 provisional call，runtime 暂存可取消、只读调用的结果；完整输入到达后，只有通过参数一致性与 policy gate 的调用才能 commit。task manager 拥有取消和重启 scope，模型只拥有动作 proposal。

异步和推测执行用额外计算换响应时间，也引入浪费调用、过期结果、取消竞态与 partial input 泄漏。不可逆、高风险或参数依赖完整输入的工具必须等待 authoritative input，不能以低延迟为由先执行；新输入改变 request identity 时，旧 speculation 应作废或重验。exact-v1 披露的加速只绑定其模型、工具延迟和评测设置，不证明生产尾延迟、总成本或敏感工具安全；不满足可取消与无副作用条件时，串行路径仍是正确基线。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-13360 -->

在调用已经获准的前提下，仍要决定它完成时**谁可以往生成中的上下文写结果**。[AsyncLM](https://arxiv.org/html/2412.07017v1#S5)让执行器提交带调用 ID 的完成事件，生成约束禁止模型自己产生同类事件；运行时把结果放入队列，等模型离开参数块等不可打断区间，再追加到上下文，由下一解码步消费。这样模型可以在等待时生成其他独立内容；所有后续工作都依赖未返回的结果时，就暂停而不是假装已完成，KV 是否继续驻留另按等待与恢复成本决定。

这改变的是交付工具观察的时机，不是调用权限、外部写入提交或用户已经看到的 token。API 若不能在连续解码中追加可信结果，可以重开会话模拟，但会重新付首 token 等待，不能假定旧 KV 自动接续。原对照中异步也会降低部分模型的调用正确率；应分别核事件身份、参数边界、结果到达与真正消费的时延，以及被浪费的工作。调用依赖密集、接口不支持或质量退步时，保留串行观察再生成。<!-- source-family:SF-2024-ARXIV-2412-07017 -->

不支持向同一次解码追加事件，也不必把慢工具变成串行阻塞。应用可以先答复“该调用仍在运行”，让模型继续独立工作，再在后续请求里用原调用 ID 交付进度或终态；若已无独立工作，模型只能请求等待，而不是把 pending 当空结果。[Claude Messages 的异步工具接口](https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools)体现了这种跨请求分支：API 不代替应用持有真实任务、超时或清理状态；由托管服务持有工具循环是另一种部署分工。额外 API 往返有成本，收到终态消息也不证明外部效果已提交或支持幂等。没有可靠的调用对应关系、终态对账或实际并发收益时，仍可用一次调用结束后再生成。<!-- source-family:SF-2026-ANTHROPIC-ASYNC-TOOLS -->

可撤销的状态变化不等于可撤回的观察：投机搜索即使最终弃用，参数、目的地和调用元数据也可能已被外部服务保存。因此应在出界前按observer决定改写参数、转可信本地替身、延后或阻断，并让日志、重试队列、cache与telemetry经过同一中介。它依赖完整中介、标签正确和变换守约；原型标签可靠性不足、远端planner仍在信任边界内，不能签发绝对隐私保证。额外调用、误阻断和替身质量都进入代价；无法建立这些条件时保留不投机的串行路径，而非只在commit后清理。 [issue-time机制与限制](https://arxiv.org/html/2606.02483v1#S4) <!-- source-family:SF-2026-ARXIV-2606-02483 -->

speech更新频繁时，另一个选择是不把每次输入更新当作取消旧计算的信号：周期性启动新invocation读取最新转写与completed记录，让旧推理和工具继续完成，再供后续invocation解决缺参或dependent calls。[受限heartbeat分支](https://arxiv.org/html/2610.26233v1#S3)直到VAD检测到语音结束才停止新投机、取消未完任务，并把context装配时已完成的准备交给Responder；pending请求和较晚结果不算已取得证据，完整最终输入仍优先。这里保的是计算生命周期，不是预先提交用户意图；prompt要求不重复相同调用也不是原子去重，取消不能撤销已发生的effect，缺结果后重发仍需幂等或对账。所测coverage提高并不处处改善质量，旧结果也可能误用，call initiation与final spoken onset各有条件分母。要把并发上限、skip/queue、snapshot时刻、全部模型/工具、废弃工作与ASR/TTS成本分账；不可逆或高风险调用仍等authoritative input，结果身份不合或重复风险未闭时回到完整输入后的串行执行。<!-- source-family:SF-2026-ARXIV-2610-26233 -->

实时取证还可以把“当前query是否需要更新”作为逐块状态，而不对每份partial input都保留一条独立任务：生成器同时读取已到达的语音前缀与上一条query，选择NO_QUERY或提出新query；新query可替换旧在途取证，最终回答仍须核对完整请求与已完成结果的对应关系。上一query不是事实证据，也可能已被早期误听带偏；只用正确前序训练，会让模型在错误状态继续判定不必更新。一个恢复分支以少量错误前序替换训练输入，却仍监督当前前缀的teacher query，使“不再重发”与“从旧错误恢复”成为不同能力，而不把错误query当需模仿的目标。

[受限的语音流取证研究](https://arxiv.org/pdf/2510.02044v1)支持这条触发分支，但teacher query与文档相似规则仍是代理，最新query不等正确、最新请求也不等结果已经完成。匹配前五文档身份不认证chunk、值快照或充分支持，单条逻辑线程与取消旧请求也不保证远端资源立即回收。固定语料/模拟KG下的局部质量和首token等待改善，不授实时全网、完整speech无损或所有模型净提速；同训练对照仍有质量退步。TTS/teacher/时间戳与负样本制备、逐块生成、已取消工作、检索/反思、转录判分和最终speech均计费，触发/结果revision及授权出界继续由执行器验收。前序错误、结果缺失或净预算不合时，保留原完整请求后串行取证、固定间隔加独立核验或受控澄清，不由NO_QUERY或更早发起调用批准答案、来源与副作用。

<!-- source-family:SF-2025-ARXIV-2510-02044 -->

## Loop Boundaries

有了恢复、检索修订和推测分支，局部有界不等于整个任务有界：每个 resolver 各允许五次重试，嵌套后仍可能远超总预算。因此 runtime 要在所有子路径之上维护共享的剩余预算与取消状态，而不是只让每段 prompt 声明各自上限。

Agent loop 需要硬限制：

```text
max_steps
max_wall_time
token/tool/cost budgets
per-tool concurrency and rate
repeated-call detection
progress / no-op detection
user cancellation
```

停止条件应由 runtime 强制，Prompt 中写“最多五步”只是一种软提示。

硬停止也不等于外部 effect 已停止。取消时 runtime 应区分尚未派发的 proposal、可确认取消的执行，以及可能已经离开本地边界的 in-flight operation；前两类可释放相应准备资源，后一类保留 operation identity 与待协调状态。超出任务预算可以禁止新动作，却不能把已发邮件、已记录的搜索或未知支付从历史中抹去。这个区别把 loop 的预算状态接回前面的幂等、回执与对账协议，多步持久恢复再交给 Workflow。

增加模型内部 recurrent depth 可以让一次 proposal 在提交前经历更多自我修正，却不能替代 Tool protocol。内部循环只改变模型计算状态，不会获得新环境 observation，也不会生成授权、幂等键或 side-effect receipt；外部 Tool loop 则改变真实世界并必须由 runtime 提交。纯推理任务可用内部深度减少交互，状态可能变化或需要新证据的任务仍必须通过 typed call、observation 和独立 commit。<!-- semantic-body-binding:SF-2026-ARXIV-2608-18171 -->

## Evaluation 与 Observability

验收沿原动作链分责，而不是按“有没有用过工具”打一个总分。先看报告是否确实发给批准的对象，再向前定位必要性、目录、选择、绑定、授权、执行和结果解释中的失败；局部改进不能掩盖完整任务、正常请求或失败路径的退步。

Tool-use evaluation 需要分解：

- tool selection accuracy；
- argument/schema correctness；
- authorization deny correctness；
- execution success；
- task success；
- side-effect safety；
- retries/duplicates；
- latency/cost；
- recovery after partial failure。

测试环境也会改变哪些失败容易被看见。真实手机保留登录、权限和应用间交接，却难以反复还原同一初态；模拟应用方便重置和核验，未必覆盖交接。[PhoneBuddy-4B 表 2](https://arxiv.org/html/2606.23049v1#S5)从共同的监督微调起点比较真实应用强化学习与加入模拟训练的方案。真实单应用、跨应用、小程序各 50 题，另测 AndroidWorld，四列成功率等权平均。混合方案均值升高，跨应用却从完成 10 题变为 9 题。若任务恰须跨应用发送，不能拿另外三列替这一段验收，也不宜由一题之差断言普遍退化。<!-- body-source:SF-2026-ARXIV-2606-23049 -->

Trace 应把 model proposal、policy decision、approval、tool call 和 result 分成 spans/events，并避免默认记录 secrets。

若把同一批调用的候选召回、正确选择、正确绑定、真实执行与结果满足合同分别记为 `C/S/B/E/O`，整条成功事件的概率可按条件概率连乘：`P(C) × P(S|C) × P(B|C,S) × P(E|C,S,B) × P(O|C,S,B,E)`。这是链式法则，不是假定各阶段独立；把不同样本、不同预算下的几个平均准确率相乘没有这份含义。即使整条调用链成功，仍需检查原用户目标，不能把工具自己的局部合同等同于整个任务。

这些 component metrics 不能脱离最终 task outcome 单独解释。第 66 章提供统一的 subject、environment、scorer、slice 与 decision contract，本章只定义 Tool Calling 特有的失败模式和证据。

### Tool 出现不等于 Tool 对答案有贡献

<!-- semantic-body-binding:SF-2026-ARXIV-2606-02357:start -->
只统计 call rate、格式正确率或“使用工具后的准确率”，在工具本来就是固定流程时容易实现，却无法区分模型本就会答、调用壳子改变了推理、真实结果修复了答案，还是工具噪声反而造成伤害。贡献审计应在同一模型、prompt、采样和预算下冻结至少三条反事实：no-tool、保留 call shell 但移除/替换返回值、以及真实 result；再按样本标记 confirm、repair、harm、no-effect，并把额外 tokens、latency 与调用成本共同结算。Evaluator 只拥有 attribution proposal，最终 task verifier 仍拥有 outcome truth。

这种 intervention 比 aggregate accuracy 更接近 answer-critical contribution，却增加重复运行、非确定性配对、工具环境可重放和潜在分布偏移；移除结果也可能改变后续 token trajectory，因此不是严格因果证明。环境不可复现、工具有不可逆副作用或配对条件不成立时，应回退离线 fixture、只读 shadow 或保守地报告相关性，不宣称工具带来收益。论文只覆盖披露的 multimodal agents、benchmark 和 judge，不能外推所有工具或所有任务。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-02357:end -->

例如三路结果按上述顺序分别为「错、对、对」，只比较首尾会把改善全部算给返回值，其实空壳对照也成功了。若是「错、错、对」，才有理由进一步检查真实结果补上了哪条信息；若是「对、对、错」，则应回读结果和引用，区分工具给错值与模型读错值。这三组只示范怎样提出下一项核查，单次翻转还可能来自采样。

安全评价还应把读取工具body之前的call admission，与调用后响应的harm/refusal分开记账，不能只看最终一句拒绝，也不能预设两者独立。[固定URL只读检索的受限对照](https://arxiv.org/html/2610.23071v1)中，模型未见page就决定是否call；不含工具的plaintext refusal加benign SFT，在三个模型的单seed配方下也能降低harmful calling，说明输出训练可以迁移到调用选择，但不是纯refusal的因果证明：缺匹配benign-only、直接admission和联合训练控制，其它配方还会丢失benign calling或退化。验收须同时保留合法请求的调用能力、call后的有害回答与no-call仍可能有害的分支；减少某一条件人口的harm不能代全请求风险，read-only结果也不认证副作用工具安全。数据制备、微调、rollout与重新判分均付费；模型或任务漂移时应重新校准并保留服务器端确定性gate，训练出的拒绝或call倾向始终只是proposal，不能接管真实authority。<!-- source-family:SF-2026-ARXIV-2610-23071 -->

当 Tool 返回视觉证据时，最终答案正确还不足以说明这次调用值得付费：模型可能在调用前已经能回答，也可能调用了 crop 却没有使用返回的像素。因此，“该不该看”与“看见的内容是否改变判断”是两项不同的归因问题。可在**同一个实际调用前状态**上比较三条受控续写：直接回答、执行原调用并返回真实 crop、执行同一调用但替换成从原图抽取的同尺寸随机 crop。两项差值都以目标答案分数计算：真实分支相对直接回答的增益衡量决策价值，相对随机图块的增益衡量证据价值。在作者的受限训练合同里，还需调用符合可探测条件、最终轨迹正确，且两项增益均超过预先校准的死区，才给正向 credit；这仍是代理评分下的归因，而非工具有用性的通用证明。<!-- semantic-body-binding:SF-2026-ARXIV-2609-22910 -->

这种反事实归因能把无效调用的训练激励与答案正确性分开，但要为每次被审计的调用支付额外评分成本，随机图块也可能碰巧包含目标。它依赖可替换且语义可比的返回物、固定前缀、稳定评分器和已知答案；当前 crop 实验不能直接扩展到搜索、写操作或多工具链，也不能把事后分数当成线上授权。低风险、短媒体任务仍可固定预处理；高风险工具仍按权限与副作用契约执行，而非凭预测收益自放行。训练侧若使用过程奖励，还需保持结果正确性与调用代价各自的尺度，详见 `TRAIN-GRPO` 的奖励设计边界。

<!-- source-family:SF-TOOL-CALL-UTILITY-GATE -->

另一个责任不同的诊断，是把最后取得的片段单独交给消费者，检查它能否回答同一问题。一个视频训练分支仅在完整轨迹最终答对时，再让同一模型只看最后 grounded clip；独立回答失败便给惩罚，成功则不给额外惩罚。这评价的是片段在指定消费者下的 answerability，不是此前状态中这次调用的边际增益：模型可能本来就会回答，多个片段也可能需共同消费，单看最后一段会漏掉组合证据。Grounding 标签的重叠奖励与这个无 grounding 标签但仍有 QA 真值的 proxy 也必须分账。<!-- source-family:SF-2026-ARXIV-2602-18702 -->

[最后片段诊断的有限证据](https://arxiv.org/html/2602.18702v1)来自 Qwen2.5-VL-7B 的最多三轮视频 QA；独立更大模型检查 last clip 仍有 medium slice 反侧，不认证完整证据充分性或内部 faithfulness。最后正确才启用的 gate 也不等于惩罚全部失败探索。额外视觉 token、单片段 checker、两阶段训练和解析失败后的重试均付费，HR 与 LR 不能只按调用次数比较。片段组合、消费者或净费用无法核验时，保留原媒体与固定预处理，按需增加同前缀反事实或独立 evidence review，而不以一次自确认成功替代真实观察、权限或最终验证。

如果工具不是裁剪已有观测，而是执行程序渲染新的diagram，返回图像还必须标明假设来源：它可外置并检查模型提出的几何/逻辑关系，却不是新增独立世界证据。正确答案、代码可执行与teacher判断“适合画图”分别约束outcome、execution和训练激励；即使teacher tag提高visual-invocation reward，也不能替代同前缀的实测调用收益或图中关系真实性。Figure It Out的受限recipe还对不适合但正确执行的draw给正奖励，因此不能由公式宣称已惩罚所有无效调用；嵌套消融、额外teacher标注/多轮生成与推荐配置不同不隔离全部因果收益。假设不可信、额外调用无益或预算耗尽时，保留原观察、model-only路径、外部验证或人工核对，executor继续拥有运行权限与资源边界。<!-- source-family:SF-2026-ARXIV-2512-24297 -->

用执行反馈训练工具调用时，奖励分量与停止事件还须分别定义：能执行、返回数值、数值答对和程序遵守声明结构，是四种不同证据。[受限GRPO–Prolog对照](https://arxiv.org/html/2512.07407v1)中，简单执行/格式奖能提高答案率却留下很低的结构/参考相似度，增加结构奖也可牺牲答案率，二者都不认证原题被忠实形式化。最多20次但遇首个数值就停的流程，会提前接受数值错误；不能把单次正确率p代入1−(1−p)^N当它的真实正确率。保反馈的同session修复与失败重置又改变了条件分布，虽共用turn cap，也不是同样20份独立候选。4bit训练后merge16bit评价、validation与官方test/文献few-shot须分账，全部rollout、SWI执行、摘要/重试与训练均费；停止资格、语义或预算不合时，保明确数值/原题核验、可信固定程序和有界人工复查，不由可执行或更高平均分批准faithful逻辑及安全关键可靠性。
<!-- source-family:SF-2025-ARXIV-2512-07407 -->

工具过程奖励也不能与答案正确性无条件相加。一条受限训练分支以 format 为硬门，提出“正确答案取完整奖励、错误答案仍可取分层 tool-quality 部分奖励”的非对称设计；原文 accuracy 取值与加权式未形成一致数值配方，这里只采用激励分账，不认证每个正确答案实际得到相同总 reward。Name/parameter validity 的过程分数也不自动等于有信息、更不等于安全。[有限视觉工具实验](https://arxiv.org/html/2601.18631v1)中，在推理时引入 A* 对导航有益却伤害 verification，所谓 unseen interface 仍使用原底层功能，部分 task 又在后续训练出现。额外 paraphrase、quality 评价与 rollout 都付费；任务、接口或奖励人口变动时应重新验收，不稳定时保留固定目录、普通 SFT/GRPO 与真实 outcome verifier，而非以过程 reward 取代执行证据。

稀疏结果奖励还受初始可执行轨迹的支持限制：若policy几乎只会生成失败程序，直接RL可能回避工具；只奖出现codeblock，又可学成占位调用而不产生信息。[DeepEyesV2的受限观察](https://arxiv.org/html/2511.05271v1#S3)因此先用teacher实际执行工具、回填返回值并筛过答案的轨迹作coldstart，再让actor在真实调用回路中接受outcome/format反馈；这不是所有基座都必须SFT或每次调用已有效的定理。应分别记录无工具、可执行但无益、错选工具与误读结果，以及teacher/筛选和环境版本；有限尝试失败不证明任务不可解，正确末答也不自动认证中间工具证据。全部失败采样、teacher/code/search执行、SFT与RL及独立新任务回归都付费，较少调用或较短回答不等全链净省，也不增加executor权限。探索支持、结果可靠性或总预算失配时，保已验固定工具流程、较窄目录和可核示教，允许直接答/Unknown/人工澄清，不用调用外形或单一均值批准通用工具能力与生产安全。<!-- source-family:SF-2025-ARXIV-2511-05271 -->

没有唯一规范调用轨迹时，训练还可比较teacher和actor对同一输入语义块的敏感度分配，而不强迫逐步照抄工具序列。对各自产生的tool-call logprob取input梯度，与embedding相乘后按块聚合范数，再把两份归一分布的差异作为结果reward旁的惩罚；该信号约束“此模型对哪些输入敏感”，不是证明这些块实际有益，也不是标准路径积分归因的完整性证书。

[IAPO的有限两turn视觉工具对照](https://arxiv.org/html/2606.11652v1)支持这条额外监督接口，但更强teacher或更大惩罚均可能反退，额外teacher训练与双侧反向也未变成免费预算。工具调用率、归因块更像teacher与最终答案/合法执行须分别验收，不能外推长期Agent因果。语义分块、teacher制备、rollout/梯度与完整新旧任务回归都计费；teacher、块定义或真实效用失配时保留普通SFT/GRPO、实际工具反馈与独立outcome verifier，不由较小KL批准调用权限或任务完成。
<!-- source-family:SF-2026-ARXIV-2606-11652 -->

### Tool-composition Reward 应绑定执行不变量，而非参考轨迹

用参考 trajectory 监督多步 Tool 调用，在任务只有一条规范路径时直接；现实接口常允许不同调用顺序达到同一合法状态，逐步模仿会把等价方案误判为错误。更稳健的 reward 从 function schema、前置条件、runtime execution 和最终 state invariants 产生。

它扩大合法路径覆盖，却依赖 environment 可重置、receipt 可信和 invariants 完整；只看最终状态还可能掩盖中途越权或不可逆副作用。高风险 action 仍需逐步 authorization 与 effect audit，参考轨迹在教学、合规流程或 invariants 难以形式化时继续成立。

<!-- source-family:SF-2026-ARXIV-2605-16790 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-15041:start -->
历史 execution trajectory 还可以被压缩成 complexity profile 与 failure profile：前者只提议 reasoning budget，后者为
schema-level reward 提供 failure attribution，真实 execution/outcome 仍由 runtime verifier 提交。这比对所有 tool task
统一 over-think 或 under-think 更节省预算，却新增 case-base drift、profile 误归因、reward shaping 与长程规划不足。
历史任务不相似、failure attribution 不稳定或执行风险高时，应回退固定 budget、普通 SFT/GRPO 与 deterministic schema gate。
exact-v1 只支持作者任务和受测模型，不能把 profile 预测当作执行授权。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-15041:end -->

### 条件化机制分支与共存边界

本章各分支不是按新旧排出的单一路线。窄且稳定的 API 可直接生成 typed call；大目录先解决检索与版本；重复控制流可交给受限程序；资源频繁越界时才引入 checked lowering；工具等待占主导且可安全预取时再考虑异步或推测。它们共享 proposal 与 authority 分离的原则，但分别增加索引、编译器、关系审计、快照或并发状态，不能拿其中一项的收益替另一项买单。具体来源、审阅状态和补充证据边界留在章末 Review notes，机制与限制已放回各自讨论处。

## 从机制演进到系统设计

Tool Calling 从生成函数名和参数演进到 proposal→validate/simulate→authorize→execute→observe→recover 的 effect protocol。Schema 只描述接口；状态前置条件、principal、预算、幂等性、外部 side effect 和结果 receipt共同决定一次调用能否提交。

模拟器、constraint decoder 和 recovery path 可以减少错误执行，却会引入环境差异、latency 和新的可信组件。emulator 成功不证明真实工具安全，文本 refusal 也不证明没有 effect；验证失败或结果不可逆时必须拒绝、sandbox 或人工批准。简单只读工具仍可采用更薄的调用路径。

## 本章在知识树中的位置

前四章构造 information state，本章规定何时允许跨到真实环境：核对一次工单更新提案的目标、权限、前置条件与结果。[Planning](./79-planning.md)决定先取哪些资料、哪些读操作可以并行、前置条件变化后改走哪条路径；[Workflow](./81-workflow.md)拥有跨步骤的持久进度和恢复。历史 Memory 不替代这三者的当前状态。

## 自检问题

1. 模型选择工具与平台授权执行为什么必须分离？
2. Input schema 不能替代哪些校验？
3. Tool discovery 为什么也需要 authorization？
4. Timeout 后为什么不能盲目 retry？
5. Tool result 为什么仍是不可信 Context？
6. Agent loop 哪些边界必须由 runtime 强制？
7. 为什么模型生成的 bounded program 不能自己证明语义等价和 memory bound？
8. Checked lowering 的 relation、capacity lease 与 publication gate 分别由谁拥有？
9. 收件人显示名、联系人身份、当前草稿版本与审批 digest 为什么必须分别绑定？
10. 为什么候选召回改善、合法名称增加与真实任务成功不能共用一个分母？
11. 提前执行的搜索被弃用后，哪些信息暴露已经无法撤回？
12. 工具回执、环境 postcondition 与任务完成分别证明了什么？

## 小结

Tool Calling 把语言能力连接到环境，也把概率错误变成现实副作用。可靠系统把模型输出当作 proposal，由可信执行器实施 typed、authorized、observable action。下一章进入多步 Planning。

## Review notes

- `SF-2026-ARXIV-2607-27636` — Daily 2026-08-01 补 07-31，6 分。仅深入 Eq. 5/8、Appendix B Theorems 1–5 与 Table 3 的完整混合响应局部保留、当前证据复验及派发分责。对照 AgentSpec-Scoped 可表达同一准入判定，不由匹配重放推生产安全、原子性、送达或净 SLO。实际复核见本日 R27。

- `SF-2025-ARXIV-2507-05065` — Tesla，Daily2025-07-09窗July8；R93 exact-v1§3～6/T1～3/C3复用，2+1+2=5，仅单DSL edit→持久editor/tests→SFT/RL支持交接深入。保OnlyWhenSolved、8B21.7/32.7低33.4/42.9、test择点/σ口径与全费；不采dense credit/任意代码安全，未核实现复现。PRE/SAVE/全自读/同solePOST后到。

- `SF-2025-ARXIV-2507-04701` — Tesla，Daily2025-07-09窗July8；本人§28/soleR61 exact-v1III-B～D/Alg1～3/IV必要复用，2+1+2=5，仅July递增schema/显式candidate reorganization差额深入，旧2411-08599 core去重。保10候选oracle82.2-v实73.34/随机68.19低majority70.21、R-VES71.41高71.37非通用SOTA/全费；不采执行结果即语义/全局最佳，未核实现复现。PRE/SAVE/完整自读/同sole实际POST后到。

- `SF-2025-ARXIV-2512-15431`；Daily2025-12-19补Dec18；2+2+2=6，exact-v1§2–5/T3–7，R27；仅atomic-v-local execute_task与summary观察权限gap深入。保Qwen3VL4/8B/11.2M+1.67M/静态3146-v端到端235、49.06/52.50<56.64/Pass3口径、hint分布未闭、HWprecisionCIwallSLO ND/全费，未核代码/保密；PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2512-06914` — Daily2025-12-10补Dec09；原2+2+2=6，sole R92 exact-v1 §3.1–3.5/5–6、A.5短sketch/B.2–B.3规则标准必要直接复用，writer仅§3.1–3.2核labels/intent/just.uses/O1/O2/F的Ch78具体gap。只条件trace接口，不采LLM自报因果完整/信念真/全非干扰；完整中介/实际依赖保守覆盖是前提非已实现防线。保无新controlled benchmark/标签与HITL/全维护费用，未读§4攻击细节/全B1或代码，未运行复现；完整PRE/真实SAVE/全新增自读/same sole actualPOST以后到事实。

- `SF-2025-ARXIV-2512-04535` — Daily2025-12-06补Dec05；R54 exact-v1§3–6/E1–7/T1–6标准充分层复用，2+2+2=6；仅training-only simulator/GT特权-v-real consumer与runtime失败类口径gap深入。保unseen崩溃/Hybrid局部、runtime−1的99.45%非成功时延准确、298成功时间样本长尾/correctness recall71.14%、真实编译/制数与全费；不授外部effect/同分布或净生产加速，未核全代码/复现。完整PRE/实际SAVE/selfread/solePOST以后到层。


- `SF-2026-ARXIV-2607-12490` — Daily2026-07-16补Jul15；2+1+2=5，exact-v1 §3.1–3.3/5.4–5.5/6.1/6.4标准必要R10，因具名completion资格-v执行证据差额仅加深该域，R12完整PRE通过；保LLM membership非oracle、编译-v执行性质分责、三轮不证不存在、原prompt重建/12-49-38算术未闭与全费，未核代码/复现，不授原repo真漏洞或通用soundness；实际SAVE/selfread/POST依本日后到事实。
- `SF-2026-ARXIV-2607-11611` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 S2.5/S4.2–4/S5.1/S5.3/S7标准必要及incorrectness-witness前提域深化。仅可达坏执行的可检证据类型；保ZooLang/有效spec/checker信任边界、location/renaming限定、parallel_for axiom非当前chunking as-is、positive-only/tuning bias及全proof费用，不授未知bug检出率/当前真实实现无误报或软件安全。未执行机械化artifact/复现；真实PRE/SAVE/selfread/sole POST依后到本日canonical记录。

- SF-2025-ANTHROPIC-ADVANCED-TOOL-USE — Daily2025-11-25补Nov24自然日；原00Z文章事件而非19Z二次release，2+2+2=6。旧完整核心/API/限制与root TOOL_INDEPENDENT_REVIEW有效层复用；仅schema延迟展开及program最终stdout-v-原结果/聚合失败来源差额深入，保defer非授权/caller实例非业务权限/examples非语义和全费。原跨接口program/原Observation两域不重写，未调用API或复现，不采内部效率为普适；实际PRE/POST仅本日后到层。

- `SF-2025-ARXIV-2511-16395` — Avicenna，Daily2025-11-22补Nov21BJT；2+1+2=5，§137事前路线后writer实际exact-v1 §3.1–3.3/Eq1–2/§4与官方T2 PNG全部12行，same sole R127/129独核。Ch78 HLS另路参照/模块与top边界差分反馈真gap及正确性强claim仅深入已读受影响域；保同spec/人核testbench、cycle/transaction mapping未闭、finitepass非形式等价、全task最终<100%/PPA人口与合成-v-实测/全部费，不采完整recipe或无人/物理安全。未核其它case/曲线像素/全设计/源码或运行复现；完整PRE/真实SAVE/fullselfread/same sole磁盘POST只本日canonical后到层，不预签。

- `SF-2025-ARXIV-2511-08971` — Daily2025-11-14补Nov13；exact-v1 Methods/实验/消融及App grounding/评价/runtime/限制，2+2+2=6，R26首次必要消费，缺意图/视觉重采/3D指代三入口差额深入。保IN3/CLAMBER模拟、VRA-Ego500+500非用户闭环、格式失败非零能力/turn反侧、4090几何375ms-v-LLM5684.59ms/排loadIO及全部费用；precision/batch未披，不采无条件少轮/穿戴SLO或安全。未核像素/实现/复现；PRE/root精确位/SAVE/fullselfread/solePOST仅后到层，不重SAGE已验正文/注。

- `SF-2025-ARXIV-2511-14650` — Cicero，Daily2025-11-20补Nov19BJT；[AutoTool exact-v1](https://arxiv.org/html/2511.14650v1) sole R254事前2+1+2=5、R255首次§4.1–4.5/A1/Alg1–2/§5.1–5.4/T3–6/A3–5直接失败/动态说明与A7–9/T8–9由writer完整消费。仅tool-path图/语义score→参数lineage/齐参→有界旁路执行/LLM回退gap深入，非actor确认预取。保负frequency/更新口径与guard未闭不补精确recipe、Adapter/错误context与list随机、PR非completion/在线coldstart共享次序、模型任务反退/另加recovery与≤30%非连续约束、T3-vT7 token数量级冲突/全费。Scout/temp0/4V100SXM2 32GB原机器不补Scout部署，precision/quant/TP/batch/API-vlocal/独立CI/全墙时ND；未读全成功case/prompt/A6proof/代码或复现，完整PRE/SAVE/fullselfread/solePOST只后到真实层，不预签。

- `SF-2025-ARXIV-2511-09008` — Daily2025-11-14补Nov13；exact-v1§3.2–5及旧PMC/冗余翻译必要层复用，2+2+2=6，R19首次必要消费，policy-premise支持/typed失败与repair归属差额深入。保349/173ConditionalQA、Ryanair62/人工vet/holdout、99.2非precision/92.6与15.6、AV-Valid10.8→43.9非事实与全费；不采原概率式soundness/零FP全安全，未核代码/复现。PRE/root精确位/SAVE/fullselfread/solePOST仅后到真实层。

- `SF-2025-ARXIV-2511-08798` — Daily2025-11-14补Nov13；exact-v1§3–8/Alg1/A2必要，2+2+2=6，tool-argument分区的信息价值/费用差额深入。保均匀/独立/确定回答近似、预算耗尽best不failclosed、模拟人口/三run最好及全费；不授真实用户最优/副作用安全，未核代码/复现。首次必要reader R9；PRE/SAVE/fullselfread/sole实际磁盘POST仅本日canonical真实层，不预签。

- `SF-2025-ARXIV-2511-05271` — Daily2025-11-11补Nov10；[exact-v1](https://arxiv.org/html/2511.05271v1)§3–5/A1/A2/A4必要，2+1+2=5，仅可执行探索支持/coldstart与调用外形奖励分责。保有限失败/teacher筛选、结果非authority、跨任务反退/非成本reward/全费；未核图像素/代码/复现。原段全文PRE/SAVE/fullselfread/same solePOST仅本日canonical，不预日级。

- `SF-2025-ARXIV-2511-02364` — Curie，Daily2025-11-06补Nov05；必要41/sole R134首次必要5/Ch78真实gap，exact-v1 §3–5/T1–2/B2–3。只取component→任务激活/先决闭包与parent抑制→固定构造接口，保闭包非语义完整、Stage2缺错字段、Stage3后仍LLM转code、EA/MA权限与全费；不采90%生产正确、全端确定性或solver认证现实需求。未核全部MG图像素、数据/代码/solver复现；完整PRE/实际SAVE/fullselfread/sole POST以后到本日canonical真实层。

- `SF-2026-ARXIV-2611-02644` — Daily2026-11-04窗Nov03；2+1+2=5。exact-v1§3.2–3.5/4.1/4.3T4/4.4loopT5/Discussion指定域作者实际读，R80准入/R90必要与actualowner通过。只loopcoverage/stopreason及跨app结果支撑completion粒度，非一般host/memory/router功能新贡献。保一对三trial/timeout语义改版、route+loop混杂、R4反侧与全部模型/状态/取证费；图像变化非后台真值，未核code/复现/生产安全。已SAVE，完整新增/直接两侧/本人note自读后交唯一root actualPOST，不预DAY。

- `SF-2025-ARXIV-2510-27266` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27266v1) §3.1–3.3实际hit/shape/c双reward，R53 §3–5/A2–5必要反侧复用，2+1+3=6，二值命中-v-几何softtarget自报读出差额深入。保框内.6065非概率1反例、平方reward非properhitcalibration、AP/AR/重复续c人口/反退及全费，不授真实GUIeffect/安全或部署abstention。未核像素/代码/训练/GUI复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- SF-2026-ARXIV-2610-41040 — Nov03 author，Daily2026-11-03/BJTNov2；精确v1必要核心/评价/直接反侧已由sole-reader R18–20 Source通过，R41 actualowner确认具体gap，root六窄lease授权后仅本批正文与本注SAVE；保本日canonical限定与负面证据，不采全量安全/无损/净速。SAVE后完整自读新增与两侧，待sole-reader唯一actualPOST，不预签完成/不重PRE。

- `SF-2026-ARXIV-2610-41432` — Daily2026-11-03窗Nov2；[exact-v1](https://arxiv.org/html/2610.41432v1)必要核心/评价/直接反侧详本日canonical E2D。sole reader R15/R16 Source与R35 actualowner通过，root按B2D双锚仅授本两段及本人note。只采已核最小接口/边界，保直接反侧与完整费用，不授理论/性能/生产保证；未核代码或复现。actualPOST待本日REVIEW，不预DAY。

- `SF-2026-ARXIV-2610-41435` — Daily2026-11-03，exact-v1必要来源与actual Ch78 necessity/sensor上下文经sole reader核准；原NC仅覆盖条件人口反侧，已撤回，root窄授02132后/RUBRICREFINE前两段+本注。只采direct可查更新不等implicit主动核旧前提，保人口/答案合同/search非因果界；未复现，SAVE自读与一次actual POST见canonical，不预签。

- `SF-2026-ARXIV-2606-20113` — Jun20补Jun19；v1 §3–6/独立Limitations必要见A122，原2+2+2=6旧实现归因受影响深入。sc离线未来/suf首次非永久，21.3%gold人口/混合streamable、H净负反例与校准harness/非dense保留；cancel/dedup是另需工程而非作者已验。未核代码/复现，PRE/SAVE/POST以后到。

- `SF-2026-ARXIV-2606-20529` — Daily2026-06-20补Jun19；[exact-v1](https://arxiv.org/html/2606.20529v1) §3–6/8、Alg1/T1–3及AppB/C必要，原2+2+2=6，原采用纠错/observedread-v-write差额深入。唯一机制owner为AGENT-TOOL-CALLING；snapshot非appendonly，成功read更新/write后重读，缺证据条件、多call陈旧、局部反退与额外prompt/schema/全部费用保留。唯一reader§163完整稿/跨章本人trace/note PRE通过，root授本单段/注及Ch77窄纠偏；已保存待实际自读/独立POST，未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2606-20023` — Jun20补Jun19，原3+2+2=7；[exact-v1](https://arxiv.org/html/2606.20023v1) §3–5/A.3/B.1–2/C.2必要安全审阅。描述充分与模拟首失败规则不等真实API能力；区分harm/refusal与privilege，保一般能力反退及全部费用。不采作者已实现lattice gate或训练消除越权，未核代码/复现。只纠本人旧采用链；独立PRE见本日复核§148，实际写后验收以随后记录为准。

- `SF-2026-ARXIV-2606-19588`，Jun20补Jun19；消费sole§43唯一exact-v1§3–5/B/D/E必要，3+2+2=7，作者actualCh78 ToolContract/LLM-Symbolic完整前肩、SDP/repoanalysis后肩与Ch79交接已读，仅verdict-restatement/Conclusion及两monitor盲区差额深入。保faithfulformalization/无timeout假设、五本地模型/配对公式人口、T6绝对数下降与残留组成分责、可计算binary renderer非普适零risk；未核artifact/复现，sole§51完整PRE通过，SAVE/selfread/actualPOST仅本日实际层。

- `SF-2025-ARXIV-2510-12801` — Herschel，Daily2025-10-16补Oct15；消费Cicero R41 exact-v1 §2–4/D首次必要，2+2+2=6，仅gold-filter/search-free混合→在线调用学习与retrieved span观察资格差额。保DINOcrop/私有API/top5摘要、Qwen2.5VL7B/SFT8H100B8三ep与RL32H100B256八rollout20ep8192/10calls、GPT5chat对GPT4o reward冲突、AOKVQA/MathVista反退/50:50只本基准及全部费，不授私有历史索引复原/安全或SLO。未第二Methods/代码/复现；PRE/SAVE/selfread/solePOST只canonical实际层。

- `SF-2025-ARXIV-2510-13444` — Banach，Daily2025-10-17补Oct16；writer exact-v1 §3–6/D.1必要及Hegel R30采用域复用，2+1+2=5，仅basis proposal/support必要性→SDP证书→扩域fallback差额深入，不扩AIforScience。保数值infeasible/timeout非严格nonSOS、Gram负谱不排其它PSD、reverseSOS/100case/Xeon6246/512GB、0.7x小例及nonSOS额外1.05–2.24x，全推理/repair/SDP计费；未采E全proof/最优basis/普遍300x或实现复现，完整三件PRE/SAVE/自读/solePOST按canonical。

- `SF-2026-ARXIV-2610-32536` — finish3，Daily2026-10-27补Oct26；N39 exact-v1§3/4.1–3/C2–3/D/E1/H1–2、soleR284有限反侧必要，首次明确2+2+2=6，仅revealaction/type-v-procedure-v-performed和clicktime资格。保33.9/56.9/81.9不同干预、人315trial/21task/8clickdrag非模型601/8allaction、RER选后/GT非最优、16mockreal/四模型有限及全费。不采完整训练rewardrecipe；hardwareprecision/全token/tailSLO未披，未核像素/代码/真实浏览器复现，不授业务effect/权限/安全，PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2610-32412` — finish3，Daily2026-10-27补Oct26；N34 exact-v1 §3–5/T1–11必要，首次明确2+2+2=6，仅template召回→当前action枚举/绑定→requestlocal选择与hostfallback。保allnegativeOOD7.5%非online拒绝率、growth137→131反侧/非等价、三×三复用/双成功-v全人口与异tokenizer全费。1A80080GB selectorLoRA，infer硬件precision/墙钟SLO未披；未核像素/代码/复现，不授intenttruth/授权/无TOCTOU或整体净省，PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2610-34298` — Daily2026-10-28；MICA/DART exact-PDF-v1 pp4–7/9–11/23–34必要，2+2+2=6。只采same-capability的representation敏感与失败后显式recommit/保全typedargs表达修复；保sharedV/K/E、commonprefix后传播非匹配因果、confirmed unchanged state/κ门/2或3call预算、2004pairs/taskbootstrap/338states×8draw×8conditions、DART仅Gemini六setting/4correction机会3过与CLI反费。作者另实看p5Fig1像素，reader不依赖该像素或全部prompt；未核代码/真实shell/远端MCP或运行，必要/actual owner/PRE唯一通过，SAVE/POST见本日原记录。

- `SF-2026-ARXIV-2610-33106` — Daily2026-10-28；VibeGame exact-v1 §3.1/4.1–4.2/6/8.1/App12/Limits必要，1+2+2=5。只采模型可调用pause/step/inspect/semanticinput/frame接口；保整engine同时换schema/refs/source/API、30task/24h xhigh、replay三judge非三build、judge更换可换rank与10task消融耦合。未披露全API/token费不授净效益，未核代码/像素或复现；唯一necessary/actual owner/PRE通过，SAVE/POST见本日原记录。

- `SF-2025-ARXIV-2510-04717` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，采用root R494唯一exact-v1 S2–5/T1/S8/A1.4必要，不第二Methods。仅稳定元素key/独立display_order与顺序patch消费者；保同key replace/parent-child反例、RFC6902按序、碰撞/旧revision/转换未闭和Listing路径非规范。Op/path F1不验value、可执行不等真实effect、约400同源synthetic与judge/选择独立未齐；总input+output反增、output-only成本/估算time非全测。全部制例/输入/转换/patch与独立验收费保，不采用模型参数规模、任意交换/事务或生产净费保证。未核完整prompt/图像素/代码/patch库或复现，PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不预签。

- `SF-2026-KIMI-CODE-OCT27` — `live1028_china`，同家族Oct27实施事件[#4450](https://github.com/MoonshotAI/kimi-code/pull/4450)，精确`39d149eb64e2126e7873f00758abc07c20b88c1e`；1+2+2=5。仅局部意图兜底被当动手理由的软授权反证，完整PR小样A/B与两文件提示/结构锚点diff已读；其他模型/Windows/交互TUI/子agent未验，不授硬授权或生产误改率，未运行。必要/实际owner/整体PRE经唯一reader通过，实际SAVE/POST以本日CHINA与REVIEW后到为准。

- `SF-2026-ARXIV-2610-32110` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.32110v1)§2–4/6与A estimate/provenance核心反侧必要，Methods前2+2+2=6经R102校准。仅正确tool结果的formatter资格损失及同信息verifier上限；保B披露+指令共变、固定答案因果与生成答案frequency分开、估值旁系/namespace失败、32holdout/单系统已知缺陷/无tool-loop，不采普遍恶意tool/审计召回/生产率。未核code/PR实现、完整审计附件或运行复现；原三件PRE/SAVE/selfread/solePOST按本日实际后到，不预签。

- `SF-2025-ARXIV-2510-04514` — Arendt，Daily2025-10-08补Oct07；原6，采用R25已成决定层/root R382余必要§4/T1/5.1–5.3/T2/F1/G/H/I与R432独占actualowner，不第二Methods/owner。仅crop观察与图元/轴标定/插值→数值consumer差额；保单位归一5K→5风险/数值5%评价、GPT4o标准化非独立truth、同模型三臂非全预算隔离、15推理和3D/radar反退、30轨迹恢复人口。T4工具机非全LLM，SAM/OCR/API/重试与独立单位费保；不采完整recipe/回退即failclosed或普遍SLO，未核完整prompt/图像素/实现与复现，PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-07248` — Daily2025-10-10补Oct09BJT；[PA-Tool exact-v1](https://arxiv.org/html/2510.07248v1)作者首次必要§3–6/T1–2/Limitations/C/E；2+1+2=5，具体model-specific候选密度/schema反向适配差额深入。保N32/t0.4/alpha0.2、pretraining proxy非真值、Qwen3B multi-tool与SFT组合反退、Clean/条件参数人口及全部制备映射费用；不采80%生产错误下降、免费/语义安全或真实API执行已核，未核代码/复现。整体PRE/真实SAVE/完整自读与Jason唯一actualPOST只按本日canonical后到结果，不以本注预签。 Jason R9唯一actualPOST已实际通过，本指定窄位释放；仅同步既成态，不授DAY。

- `SF-2025-ARXIV-2510-06774` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06774v1)，2+2+2=6，作者A25唯一必要§2/Alg1/3/B/D及SFT限制、Jason R34直接采用复用。仅decompose/type→LP/FOL/CSP/SMT→formalize/solve/翻译与fallback权限；保routing97.7/framework mixed12.6分母、SFTFOLIO6.4<direct32.4、随机router改原始输入、五模板集/拼三独立题非DAG、可运行teacher非语义与2H100LoRA/全费。不采完整recipe/通用扩展/意图正确或净费，未核代码/复现；实际落实仅本日canonical后到层。

- `SF-2025-ARXIV-2510-06825` — Daily2025-10-10补Oct09BJT；[MTR exact-v1](https://arxiv.org/html/2510.06825v1)，2+1+2=5，作者A12最小决定/首次必要、Jason R15窄P与直接反侧通过。唯一AGENT-TOOL-CALLING任务特定typed接口→参数知识observationproducer→pre/post检查差额，非三角色命名准入。保T5格式/slot与事实分责、tool开关知识预算、MuSiQue反退/T3非零无SFT与全模拟/训练费；不采真实APItransfer/执行、全无SFT失败或安全，无代码复现。PRE/SAVE/自读/solePOST据实际后到，不预签。 Jason R24整体PRE/窄授后真实SAVE与完整自读/QA已成，R26唯一actualPOST通过，指定窄位释放；仅同步既成态，不授DAY。

- `SF-2025-ARXIV-2510-06857` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06857v1)，2+2+2=6，直接复用Jason R23唯一首必要，syntax→dual consistency/revision→重校syntax、namespace/line-map回执差额深入。保by sorry非proof、FPR .0579/recall .5967有限、cos阈值正文/附录冲突、人核非blind及judge共错与全部128NPU/Lean/修订费，不采完整recipe/语义truth/净速度。未核实现复现；完整PRE/实际SAVE/完整自读/solePOST仅后到，不预签。 Jason R39整体PRE、A30真实SAVE/完整自读/QA与R40唯一actualPOST已通过，本窄位释放；仅同步既成行政态。

- `SF-2025-ARXIV-2510-04607` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，exact-v1 §3–6/表2–3实际必要。仅静态forest访问ID/现屏交互标签和观察边界；保UIA非全局ID、fuzzy/retry/OK关闭可提交、顺序数组非事务、条件/动态UI缺段、success-only时延/61%子群、人工1.5天/app及全部建模/调用费，不授跨OS/全app可达或净安全提速。未核图像素/18K行实现或复现；root R31必要/actualowner/整体PRE窄授通过，作者真实SAVE/fullselfread后root R34唯一actualPOST通过，指定窄位释放；仅同步既成末态，不预DAY。

- `SF-2025-ARXIV-2510-04371` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R11互斥首次exact-v1 §2–4/A/B必要，只接actualowner。仅future推测/原policy匹配与真实完成竞速/commit分责；保Alg先await与min界的7/6反侧、随机/身份、补偿非无effect、API非turn命中、OS lossy/trace重放及9.59×tokens/3.59×price与全费，不采通用无损/理论净速或生产安全。未第二Methods/核图像素/API实现或复现；root R16必要/actualowner/整体PRE及本次窄授通过，作者真实SAVE/fullselfread后root R20唯一actualPOST通过，指定窄位释放；仅同步既成状态，不预DAY。

- `SF-2025-ARXIV-2510-00229`：Daily2025-10-03补Oct02；[DualTune exact-v1](https://arxiv.org/html/2510.00229v1#S4)，2+2+2=6/名称selector与pertool参数adapter具体gap深入。仅分字段mask/训练及加载提案；保目录刷新/三stage误差、teacher/ToolFit非truth、writes未评/表3推理模型反侧、换权重cache未闭与全训练加载推理执行费，不授完整recipe/本地即隐私或effect安全/净SLO。未核图像素/prompts/Rust/vLLM代码或复现。R31原分/R35日门复用；root R100必要/actualowner/整体PRE与窄授通过，真实SAVE/fullselfread后root R102唯一actualPOST通过、指定窄位释放；仅行政同步既成，不授DAY。

- `SF-2025-ARXIV-2510-01524` — Hilbert，Daily2025-10-04补Oct03；WALT exact-v1 §3–5/T1–2/A1分析与Alg1/A2必要，2+2+2=6，trace双遍制备/URLpromotion与注册验收具体gap深入。保自生tests/非站点API、planneratomic非transaction/fallback重复effect、不同模型与humandemo消融人口、分域反退和离线/在线全费；不授全网可靠/净SLO或执行安全。未核全部prompt/图像素/外部代码/复现；PRE/POST仅按唯一reader实际记录同步。

- `SF-2026-ARXIV-2606-13097` — Daily2026-06-13补Jun12；2+2+2=6；root§82 exact-v1§3–6/B1唯一必要，作者直接采用；仅signature生成资产vsimplementation执行/patch资产，KV拼接exact未授，保环境/路径依赖/CSIM非语义、未披露precision与全费，不采任意组合正确/无错/实机安全或SLO，未核code/pixels/复现。root§97必要/actualowner/逐字两段PRE通过，按窄授真实保存；root§98唯一真实POST通过，指定窄位释放；仅行政同步既成，不预日级。

- `SF-2026-ARXIV-2606-11652` — Daily2026-06-12补Jun11，supp_jun12；[exact-v1](https://arxiv.org/html/2606.11652v1)，2+2+2=6。唯一必要首备canonical§61由非writer完成、作者实际采用，不重复Methods；B4本项具体采用/反侧/actualowner/唯一两段保留全部条件和费用，未核代码/复现。jun12_review_finish §68实际owner/原稿PRE通过并窄授，作者真实SAVE完整自读新增/直接两侧/本人注，唯一非writer jun12_review_finish §72已实际完整新增/两侧/本人注POST通过，精确窄位释放；仅行政同步既成结果，非DAY授权。

- `SF-2026-ARXIV-2606-10933` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10933v1)§2/3.2–3.5/4/A1–4/A6–12/B6–7/G2由reader§66首备，作者实际采用并读Ch78，2+1+2=5。只hostgenerator/目标source分责与textvs可执行helper，保权限共变/观察tokens非因果、hidden/相关session及全费，不授内部唯一原因/形式正确性。未核实现/复现；reader§71actualowner/唯一PRE通过并依root委托窄授后已真实保存，reader§75唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-10875` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10875v1)§3–4/Alg1–2/Limit/D–F必要，2+1+2=5。只instance-vs-intent与当步width-vs-hint的受限对照/仅选定call执行；保hardtask/knowledgeonly反侧、温度预算/同模板GT/seed口径与全费，不授组合普效或权限。未核实现/复现；reader§69必要/actualowner/唯一PRE通过并依root委托窄授后已真实保存，reader§72唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2509-20208` — Aristotle，Daily2025-09-26补Sep25；78→Einstein71日门、83→75相对May5既见AST/type接口的新DB列支持/首次2+1+2=5，92→83 N外标准必要差额通过。[Type Rules exact-v1](https://arxiv.org/html/2509.20208v1)§2–5/Alg1/T1–4/A/B有限原域；只动态列distinct→Literal约束生成consumer，五月重叠不计新。保支持不含truth、CFG非列/表验证、70B与删文档反退、97/102/899分母差额、53%/55.29%口径及backend/完整费用，不授welltyped即语义正确或安全。未核C全样例/图像素/代码/复现。作者99完整原三项经Einstein88整体纯PRE通过；root本轮actualfresh独立新窄授，现已按原技术稿真实保存，已完整自读新增、Schema整段、SelfReflective双完整段/原binding与IntAct外侧、本人整注和全部首保护组；限定检查通过，Einstein95本项唯一actualPOST已通过，指定正文/本人注窄位即时生效释放；本尾仅同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-06284` — Daily2026-06-06补Jun05；R29AB/date/准入复用，2+1+2=5/唯一AGENT-TOOL-CALLING Ch78。exact-v1 §3–9/Alg1/T1–4必要，只nominal合同/goal路径当前frontier菜单；保单调变量非完整effect、BFS非cost最优、唯一gold/单tool限制、mock/六步/四API人口、fullpath成功持平与recovery未验、全费。不授真实因果、权限或生产净收益，未核图像素/代码/复现。R30首次必要/actual owner与原单段PRE通过；writer root fresh读完整两锚后亲自实际窄保存，R32唯一nonwriter actualPOST实际通过，I12生效/指定窄位释放。jun06_continue仅行政同步既成，不虚记本人SAVE，不第三必要/正文或授DAY。

- `SF-2026-ARXIV-2606-05037` — Daily2026-06-05补Jun04，[Self-Reflective APIs exact-v1](https://arxiv.org/html/2606.05037v1) §3–6必要域，2+2+2=6。只采用server-owned语义repair信息到typed retry consumer及信息/权限分责，Reflective有额外literal fix，不声称等信息量纯结构因果；保双channel枚举审计限制、gpt null/numeric反退、per-failure非全流量及全部重试费。reader R16必要Source/actualowner/原两段PRE通过，root明确新授两段，作者实际保存并完整新增/直接两侧/本人注自读，reader R19唯一非writer actualPOST已通过，整合生效且窄位释放；未核实现/复现，不签DAY。

- `SF-2026-ARXIV-2606-02994`：2+1+2=5；exact-v1 §3–6/C/D/F/H/I/J，typed伪工具每调用仍LLM解释，成功final不证各thought真；保K/description反退、arithmetic/calendar/trip负侧、局部SC20/单任务族和judge限制，所有调用与归纳制备费用计入。未核实现或复现。待实际写后复核。

- `SF-2026-ARXIV-2606-03565`：2+1+2=5；exact-v1 §2–5/A/B/D.3，graded SKIP GT3/partner1/other0与stage-specific配置、top20内R10反退/SetCompat非执行；approx分解不当定理，未证全部biobjective无效。D.3先判组合，SKIP不生成query，partner映射不认证query条件兼容真值；LLM标签/team test审校/中文稀少与全部费用保留。未核实现或复现。待实际写后复核。

- `SF-2026-ARXIV-2606-02132`：2+2+2=6；exact-v1 §3–4/T1–3必要；tool-free组内对照/difficulty shaping，不把少调用等同质量/授权，保局部调用反增与全费。 未核代码或复现。独立必要Source/owner/逐字PRE通过，root实际保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2026-ARXIV-2606-02240`：2+2+2=6；exact-v1 §3–5/Limitations，integration-disjoint检测与在线防御分验；69.9→2.4仅固定trace旗标，非重执行/任务完成，保预筛与分母差异。 未核实现或复现。独立必要Source/逐字PRE通过，root已真实保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2026-ARXIV-2606-00566`：3+2+2=7，exact-v1 §3–8/Limitations必要；metadata/output分层，保tools/trigger/judge混杂与静态6模型限制，不采普遍因果防御。 未核实现或复现。独立必要Source/逐字PRE通过，root实际保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2026-ARXIV-2606-00510`：exact-v1 §3–5必要；2+2+2=6，shared-prefix调用偏好，不把相关性当调用效用；保BFCL频率增、双失败过滤及step非全费用，未核实现或复现。 Source/逐字PRE经独立通过，root实际保存；非writer真实完整写后复核已通过（SUP_RESUME_REVIEW_20261024 R16）。

- `SF-2025-ARXIV-2509-12602`：exact-v1 Sx3/Alg1、Sx4.1–4.5/T1–2与必要F2正文图注、Sx5/A1–3，原2+2+2=6/离线库→selector消费者gap深入；Helmholtz227首备→author280一次实际必要采用。仅archetype引导制备/性能label分组与featurecentroid在线选择，保H/H′/归一guard未闭、label非类型/最优oracle、PAR2非负下限与Solved人口冲突、未配全预算及全部制备/在线求解费；不采量化优越、鲁棒OOD、SAT正确性证书或净SLO。未核图像素/完整prompt/代码/复现。原三项经Helmholtz233纯PRE/root本轮fresh独立新授，已按指定两窄位真实保存并完整自读新增/两完整侧组及本人注；Helmholtz236唯一actualPOST通过，I36生效/窄位释放，不授DAY。

- `SF-2026-ARXIV-2610-28934` — Daily2026-10-23，Oct22公开；SOURCE_AGENT3.md G5必要exact-v1/actual owner及逐字PRE经独立oct23_live_arxiv通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_arxiv已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-26233` — Daily2026-10-21/Oct20窗；exact-v1 §3–4/A–B/E.1–2/G，2+1+2=5，仅keep-invocation/completed-only snapshot与VAD handoff边界；保pending、非原子去重、不可撤effect、质量反退与全费。reader R47必要Source/owner/PRE通过，VAD措辞已收窄；实际POST另见本日REVIEW，未核代码或复现。
- `SF-2026-ARXIV-2610-26847` — Daily2026-10-21/Oct20窗；exact-v1 §2–3/§4.1–4.5写作分支/B.3，2+2+2=6，仅轨迹内policy switching与status/新weights重建retained-history KV；保hard>soft、rank预算/额外训练、参数隔离不授行为不忘和全费用。reader R48必要Source/owner/PRE通过，实际POST另见本日REVIEW；未核代码或复现，未据v2反推v1。

- `SF-2026-ARXIV-2610-26860` — Daily2026-10-21/Oct20窗；exact-v1 §2.1–2.2/§3.1–3.5/AppB.2，2+1+2=5，仅同query observation与后继工具payload接口；联合消融、视觉附件/引用、低effort反退与全费用近文。独立reader R43必要Source/owner/PRE通过并收窄Environment Update措辞；实际POST另见本日REVIEW，未核代码或复现。
- `SF-2026-ARXIV-2610-25985` — Daily2026-10-21/Oct20窗；exact-v1 §5/§6E9/T8/§7E23b–g/T9–13/§9，2+1+2=5；p=.68仅tuned/typed差额，非zero→tuned；不采硬信息ceiling或replay等成功。独立reader R44必要Source/owner/PRE通过，batch1限定已落实；实际POST另见本日REVIEW，未核代码或复现。

- `SF-2026-ARXIV-2610-28601` — Daily2026-10-22，[Evolving Agent Interfaces exact-v1](https://arxiv.org/html/2610.28601v1)必要 repo 演化/选择监督、matched calls 与 context 配置反侧，2+2+2=6。只采用可演化 request/observation artifact；保含 validation 结果、跨 harness 非单因素、matched calls 及 construction 全费，不授新权限、泛化或上线资格。作者 E40/reader R131 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-23071` — Daily2026-10-20 Oct19窗；[exact-v1](https://arxiv.org/html/2610.23071v1) §3–4/labels、thresholds、refusal+benign配方及§6/A.3–A.6必要反侧；2+2+2=6，安全域深入。Source作者SYSTEMS_READER_POST_CORE E2，root已实际非作者核必要原证通过；本writer复用有效Source并实际比较本章proposal/semantic validation、utility与necessity admission、typed result具体正文，只补call前与post-call安全评价/有限训练耦合的一段。不授两输出独立、纯refusal因果、普遍迁移或副作用安全，benign与no-call harm/其它recipe失败及全费近文。root授Ch78一段/本人注唯一窄位，本人已实际完整顺读新增、直接两侧及本人注，root已实际非writer完整读新增、直接两侧及本人注，POST通过、窄位释放；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2610-22899` — Daily2026-10-20 Oct19窗；[exact-v1](https://arxiv.org/html/2610.22899v1) §2.3–2.8/§3–5、§7.1–7.3/§8.2必要机制与反侧，2+2+2=6，安全/具体owner差额深入。只采用提案session与exact-effect credential分权、current status/canonical digest/atomic reservation/consume；不授任意rail已部署、分布式原子提交、formal proof或攻击/性能保证，key/source/human残余风险及成本近文。非原Source作者独立实读，root授Ch78新内容窄位；本人已实际完整顺读新增、直接两侧及本人注，root已实际非writer完整读新增、直接两侧及本人注，POST通过、窄位释放。未核代码或复现，不授日级完成。

- `SF-2026-ARXIV-2605-09163` — Daily2026-05-13补May12；exact-v1 §3/4/A6/B1必要，2+2+2=6，安全域深入。只least-skill与oracle-skill toolset分测，不采Task2真实effect/EM乘积上界/规模因果；合成层级/200sample人审、替代解和全费近文。未核实现/复现；rootR14必要Source通过，逐字PRE/窄写许可已通过，正文/marker/本人注真实保存并作者完整局部顺读；root R18非作者实际POST通过，窄位释放。 本次仅同步已成事实，不重写机制或认证实现/复现、全覆盖或整日Gate。

- `SF-2026-ARXIV-2605-07177` — Daily2026-05-12补May11，HyperEyes exact-v1必要§2.1/2.3/3/4T2–5/A/E/F4–5；2+2+2=6。只采grounded-query原子接口与round/invocation预算分账，保联合训练归因、主表异源/工具checkpoint混杂、同teacher反退和全部训练/调用费用，未核代码/复现。reader Source/实际owner/逐字PRE通过；root窄授后保存，reader实际完整新增/两侧/本人注非writer POST通过，root已接纳并释放指定窄位；仅行政同步既成状态。

- `SF-2026-ARXIV-2605-04704` — Daily2026-05-08补May07；[exact-v1](https://arxiv.org/html/2605.04704v1)必要§3.1–3.6/§4.1–4.7；5分。仅dependency-preserving输入slice/固定协议slots与原DUT执行分责，保coverage/人工waiver及排除IR/planning费用；非等价证明或functional guarantee，未核代码/复现。

- `SF-2026-ARXIV-2610-22200` — Daily2026-10-17窗10-16；[OpenGCUA exact-v1](https://arxiv.org/html/2610.22200v1) §3–4/AppA，2+2+2=6。只采program跨GUI/shell消费真实中间值与capture/delivery分责；保无trainedmodel release、todo非真值、组件反退、reset/权限/全部费用与时间未控，不授执行安全/实时。root必要Source/actual owner最小PRE独核后授本两段及本人注；作者已保存并顺读，live1017_org_a已实际新正文、完整直接两侧及本注非writer POST通过（ORG_A十二项POST），作者仅行政同步既成事实，不授DAY。未核runtime/真实设备/复现。

- `SF-2026-ARXIV-2610-21463` — Daily2026-10-17窗10-16；[SpecAgent exact-v1](https://arxiv.org/html/2610.21463v1) §3–5及真实MCP对照，2+2+2=6。仅真实只读weak draft→mutation前hold→strong最长语义prefix/fused repair；保不保持强policy、不可撤回reads/回复、估算HBM/FLOPs增加及质量/延迟反侧。root必要Source/最小PRE语义独核后授本两段及本注窄写；作者已保存并顺读；root已实际新两段、完整局部邻接及本人注非writer POST PASS，作者仅行政同步既成事实，不授DAY。未核代码/复现。

- `SF-2026-ARXIV-2610-22131` — Daily2026-10-17窗10-16；[Intern-Decision exact-v1](https://arxiv.org/html/2610.22131v1) §3–6/必要timing与calibration反侧，2+1+2=5。仅fixed placeholders/native-logit singlepass与serializer分责；保full-vocab训练/合法候选推理、后字段不见前答案、跨字段一致/校准及完整prefill费用，不授开放CUA或公平硬件加速。root必要Source/最小PRE语义独核后授本两段及本注窄写；作者已保存并顺读；root已实际新两段、完整局部邻接及本人注非writer POST PASS，作者仅行政同步既成事实，不授DAY。未核artifact/复现。

- `SF-2026-ARXIV-2605-00628` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00628v1)，2+2+2=6，具体owner差额深入。必要Source/date/直接反侧见唯一SUP R34；root C15实际owner完整邻接/逐字PRE通过，授单段及本人注。费用、反侧和旧分支近正文，不授普遍性能/安全/完整理论；作者已保存，root C19非writer实际正文/完整局部邻接及本人注POST通过、窄lease释放，不预签DAY；未核实现/复现。

- `SF-2026-ARXIV-2605-00551` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00551v1)，2+2+2=6，具体owner差额深入。必要Source/date与直接反侧见本日唯一SUP A14，不授超该原证的普遍理论、质量/性能或安全保证；全部制备/运行/训练费用及旧分支退路近文。root C10实际owner完整邻接/逐字PRE通过并授本窄段及本人注；作者已实际保存，root C11非writer实际正文/完整局部邻接及本人注POST通过，窄lease已释放，不预签DAY；未核实现/复现。

- `SF-2026-ARXIV-2604-27296` — Daily2026-05-02补May1；exact-v1 §3–5/B.2/Limitations，2+1+3=6，block/function target＋format selection接口差额深入。保文本patch、训练target oracle与推理选择差别、短code/accuracy反退、token不等walltime及全费；严格旧内容/唯一guard是本书执行要求，不冒作者whitespace-tolerant实现保证。未核实现/复现。reader R39必要Source/owner/PRE通过，root保存本段及本人注，reader R41已实际通过保存后正文、完整邻接和本人注POST，root接纳并释放窄lease，不授DAY。

- `SF-2026-ARXIV-2603-07416` — Daily `2026-03-11`补查；[DualSpec 精确v1](https://arxiv.org/html/2603.07416v1) §3、§5、§6.1–6.3。作者与review_20260311必要Evidence独核通过，root实际§5/6及owner/Ch77/79/48交接比较后窄写两段；semantic acceptance不授exact action、target distribution或effect许可，双draft/critic及误接收成本近文。限原Search/Visit与模型/后端，NLL/embedding代理不称真实entropy/动作正确性。非写入者supplement_20260311已实际顺读新增正文、完整局部邻接及本注并回对必要原证，POST通过，不授DAY；未核实现或复现。

- `SF-2026-ARXIV-2601-18631` — Daily `2026-01-28` 增量；[exact-v1](https://arxiv.org/html/2601.18631v1) §2.3–4/3.2–3.3/A.4/B.3，同功能 interface 扰动与非对称激励分账，2+2+2=6；accuracy1/4 冲突不采数值保证，推理引入A*导航增/verification退近文。jan28_review 实际必要原源/owner/PRE通过，root先授窄锁；jan28_review 实际完整局部邻接、新两段与自身末注POST通过，不授DAY；未核artifact或复现实验。

- `SF-2026-ARXIV-2601-07782` — Daily `2026-01-14` 增量；[ToolQP exact-v1](https://arxiv.org/html/2601.07782v1) §3–4/Table4，2+1+2=5，multi-query per-tool best-rank aggregation差额深入。仅不加性累计重复命中；best-of-many仍有极值机会bias，非subtask公平或执行保证。工具集/尝试预算/费用、peak低于multiview/rerank及独立schema/permission/dependency检查近文；不补Alg1初始化或普胜recipe。review_jan15_delta非作者必要原源/actual owner PRE通过，root授单段窄锁；作者正文/完整局部邻接及本注已顺读，root非writer actual新正文、完整局部邻接与自身末注POST PASS。未核artifact/复现，非DAY。

- `SF-2026-ARXIV-2602-16429` — Daily `2026-02-20`；[TabAgent exact-v1](https://arxiv.org/html/2602.16429v1) §3–6。2+2+2=6，trace-state/candidate→pointwise head的具体shortlist接口差额定点深入；成功轨迹标签不是独立GT，novel composition/Spotify反退与feature/训练/整链成本相邻。不采headline巨大局部倍数，未核实现或复现；root必要原源/actual owner PRE通过，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放，非日级Gate。

- `SF-2026-ARXIV-2602-10915` — Daily `2026-02-13`；[Aura exact-v1](https://arxiv.org/html/2602.10915v1) §2/4.4.5/5及6.3。2+2+2=6，安全受影响深入；只整合virtual/default display observation与真实provider/权限身份差额，预装特权、mock/真实GUI非matched与optimistic不可回滚反侧近正文。root必要原源/current owner/邻接PRE通过授Ch78窄锁，实际两段及末注已写，root实际核正文、完整邻接与末注，非作者POST通过、窄锁释放，不授日级。未核kernel/TEE实现或复现。

- `SF-2026-ARXIV-2601-05366` — Daily `2026-01-13`；exact-v1 §3–5。仅采用query语义与参数执行值语言分测；canonical/display分账为工程推导，BFCL固定接口单轮不授生产多轮；翻译漂移/低资源反侧保留。未复现；root必要源/owner写前通过，实际写后待复核。

- CoRename exact v1 §4.1.1–4.1.2/5.3–5.4/7：seed/feedback 的候选范围、有效 AST 对象与逐项批准分账；保 closest-match、comment 工具、oracle 模拟接受及成本边界，不采用性能/F1 数字。root 必要原源与 owner 复核通过，root 实际正文与邻接写后复核通过；日级 Gate 尚待。

- `SF-2026-GITHUB-QWEN-CODE-V0111-PR2021`：[v0.11.1](https://github.com/QwenLM/qwen-code/releases/tag/v0.11.1)、[PR2021 exact diff](https://github.com/QwenLM/qwen-code/pull/2021/files)，head f59328aada7155c863f6c304fee304fd22a250d9、merge f770be495ffebc8dd80b661af263ba42fba4e62c。Daily 2026-03-04采用03/03T13:08:44Z release事件，PR早已创建/合并不伪称本窗首次；3+1+3=7。实际读 streamingToolCallParser、converter、turn、coreToolScheduler及相应tests patch；只采原stream完整性状态、Kind.Edit拒绝与nonEdit限制，不授全部provider/工具事务保证。作者源/owner及实际邻接检查完成，root非作者必要primary→实际正文/邻接POST通过；未本地跑测试。

- `SF-2026-ARXIV-2604-13536`（Experimental）：[exact-v1](https://arxiv.org/html/2604.13536v1) §4.1–4.4/§5.2–5.3。实际FS effect层staging：flat contents/path overrides/journal与user commit、non-destructive travel分责，读取须pre-access permission。Linux stacking/Claude Code2.1.45/Sonnet4.6、11隐藏副作用小任务，用户可拒绝不称Agent已纠正；不推网络/进程回滚或事务原子性，成本与直接受控路径保留。root必要来源/实际owner采用通过，实际正文待写后非作者复核，未复现实验。
- `SF-2026-ARXIV-2604-07536`，Experimental：[exact-v1](https://arxiv.org/html/2604.07536v1) §4.1–4.3/§5–6。入口slice、具体callsite的可选参数传播、LLM debloat与动态声明验证只作为description证据分支；不采静态soundness、semantics-preserving或“eliminate root”保证。52tools/12MCPservers/208合成任务经人工核目标tool和完成情况，生成与执行模型/任务选择均受限；adaptive identifier攻击15轮的选择率仍44.7%～67.4%，无单调上升不证明无攻击。原文假定显式注入防御有效、库函数不展开，动态验证占主要生成成本；runtime开销只测三种描述都成功的任务子集，不外推全部失败路径或生产SLO。相邻Ch77保有外部Memory的来源/权限，Ch79按实际observation推进Plan；本章仅承载入口能力与metadata对齐。未运行artifact/复现实验，待root独立写后复核。

- `SF-2026-ARXIV-2604-06543`，Experimental：[exact-v1](https://arxiv.org/html/2604.06543v1) §§2–7/Table1–3。实际采用token law与semantic action law分离、历史/批采样的时序反例；可信sampler的algorithm/state/seed/stream身份是基于反例的工程分工，不称作者实现已验证。Sandbox固定seed为可能解释，不把Python无显式seed解释成无entropy；拟合p值非正确概率，复杂转换/PRNG模拟失败及调用成本保留。原文所测Qwen3/Gemini/OLMo、N=1024与decode设置不外推生产随机性；未复现，待root非作者写后核。

- `SF-2026-ARXIV-2604-03253`（Experimental）：[exact-v1](https://arxiv.org/html/2604.03253v1) §6.2–6.4/Tables3–6 支持 learned self-execution 与实际oracle/scaffold区分；私测初对改错约5%、初错修对约10.4%，有限单文件竞赛范围，不证明repo correctness或安全，未复现实验。

- `SF-2026-ARXIV-2604-01535`，Status: Experimental：[exact-v1 §3.1–3.4](https://arxiv.org/html/2604.01535v1) 在 WorkArena L1、同一 id-based action API 下比较 HTML/a11y、模型与 thinking budget；HTML 含 CSS layout 信息。历史 diff 仅在 a11y 设置测试，能力分组使用专有/开源模型代理；没有生产成本与 SLO 证据，不支持通用 HTML 优先策略。

- `SF-2026-ARXIV-2609-04629`，SiLR，Status: Experimental：exact-v1 Threat Model、Method与Evaluation支持trusted shadow、executor shield及非终态安全进展分离；severity含α/ε容差，不是严格逐步不增。有限24个ANM、Qwen14B和固定budget测试不证明总体零风险；正文不把不可信LLM或非绑定monitor变为授权主体。https://arxiv.org/html/2609.04629v1

- Separating Disclosure from Authorization（field-tier minimization + attestation digest；
  Status: Experimental）：https://arxiv.org/abs/2608.25474v1
  - 证据边界：公开证据是论文中的本地实现与 policy literals；不证明任意远端服务、schema evolution 或
    business authorization 已自动正确。

- Generative Compilation: On-the-Fly Compiler Feedback as AI Generates Code（sealing、bounded rollback 与 compiler authority；Status: Experimental）:
  https://arxiv.org/abs/2607.13921v1

- Terminal Agents（interface granularity；Status: Experimental）: https://arxiv.org/abs/2604.00073

本章承接第 72、73 章的 least privilege、audit 和 recovery，不把 JSON generation 写成完整 tool system。MCP 的标准 discovery/transport 放到第 83 章。

Primary-source 入口：

- Toolformer: https://arxiv.org/abs/2302.04761
- ReAct: https://arxiv.org/abs/2210.03629
- Gorilla / API use: https://arxiv.org/abs/2305.15334
- Anthropic, "How agents can use tools to accelerate biological discovery":
  https://www.anthropic.com/research/agents-in-biology
- OmniGAIA / OmniAtlas（native perception + on-demand perception tools；Status: Experimental）:
  https://arxiv.org/abs/2602.22897
- SkillEffect（checked lowering + capacity lease；Status: Experimental）:
  https://arxiv.org/abs/2608.17007
- Outcome Monitors（deterministic post-tool receipts 与 recovery affordance；Status: Experimental）:
  https://arxiv.org/abs/2608.19303

### Daily integration evidence trace

<!-- daily-books-trace:SF-2026-ARXIV-2607-25718:start -->
- `SF-2026-ARXIV-2607-25718` — Daily `2026-07-29`；primary `arXiv:2607.25718v1`；正文锚点“工具检索需要表达集合依赖，而不只是独立相关性”。
  本章吸收 query-conditioned hyperedge 的 set-level discovery，并保留逐工具授权、依赖校验与独立检索 fallback；ToolBench 不证明动态 catalog 或长尾域中的普遍收益。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25718:end -->

- `2026-05-02 / SF-TOOL-CALL-UTILITY-GATE` — exact-v1 `arXiv:2605.00737v1`；正文吸收 benefit/latency/failure-risk admission，强制合规与高风险工具仍不能被 utility 跳过。

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2602-10986` — primary `arXiv:2602.10986v1`；Method=`§3.1 Tool Call Graph Structure；§3.2 Cache Lookups, Hits, and Misses；§3.3 Selective Sandbox Snapshotting；§3.4 TVCache Implementation`；Evaluation=`§4 Evaluating TVCache；Appendix C End-to-end evaluation configuration`；non-proof=`§6 Conclusion 及受控 sandbox / 已披露 workload 边界`；Artifact=`https://github.com/TVCache/TVCache`，但 exact commit/tag 与本次审计使用的 artifact 对应关系未披露。该版本支持完整 tool history、TCG 节点与 sandbox snapshot 共同决定复用状态，并在 terminal、SQL 与 video-understanding 后训练 workload 中验证作者实现；它不证明相同调用序列在含时钟、网络、跨租户权限或未版本化外部依赖的生产环境中必然得到相同状态，也不证明其性能结果可外推到其他 workload、硬件、并发或 SLO。Primary: https://arxiv.org/html/2602.10986v1

- `SF-2026-ARXIV-2606-23049` — primary `arXiv:2606.23049v1`; Method=`arXiv:2606.23049v1 — §3 Method; §3.5 Training Recipe; §4.2 Evaluation Protocol`; Evaluation=`arXiv:2606.23049v1 — §4.2 Evaluation Protocol; §5 Table 2`; non-proof=`arXiv:2606.23049v1 — §7 Discussion and Limitations; §8 Conclusion`; 跨应用按完整任务单列，不由均值替代。
- `SF-2026-ARXIV-2606-23112` — primary `arXiv:2606.23112v1`; Method=`arXiv:2606.23112v1 — §4. Method; §4.1. Overall Architecture; §4.2.1. Graph Construction and Edge Weights`; Evaluation=`arXiv:2606.23112v1 — §5.3. Error Analysis; §5.5. DPO Training Analysis`; non-proof=`arXiv:2606.23112v1 — §6. Conclusion`; 同题集自改进，不证明跨域泛化。
- `SF-2026-ARXIV-2606-24551` — primary `arXiv:2606.24551v1`; Method=`arXiv:2606.24551v1 — §3.2 Benchmark Construction; §A.3 Visual Design Example`; Evaluation=`arXiv:2606.24551v1 — §5 Main Results; §6.1 Table 2; §7 Further Analysis`; non-proof=`arXiv:2606.24551v1 — §3.1 Benchmark Scope and Composition; §UI Navigation and Control Discovery Failure.; §Workflow Execution Failure.`; 补齐技能后比较的已非原工具集。

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-25605**：Primary `arXiv:2606.25605v1`；Method `https://arxiv.org/html/2606.25605v1 — §3 Problem Definition; 4 Experimental Setup; 7 Transparent Two-Pass Execution`；Evaluation `https://arxiv.org/html/2606.25605v1 — §5 Empirical Findings; 7.3 Experimental Evaluation; 7.4 Cost and Latency`；未证明边界 `https://arxiv.org/html/2606.25605v1 — §7.5 Failure Cases and Limitations; 8.4 Limitations`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。
- **SF-2026-ARXIV-2606-25705**：Primary `arXiv:2606.25705v1`；Method `https://arxiv.org/html/2606.25705v1 — §3 Methodology; 3.1 Query Selection, Expansion and Saturation; 3.2 Roll-out with Emulator`；Evaluation `https://arxiv.org/html/2606.25705v1 — §4 Experiments and Results`；未证明边界 `https://arxiv.org/html/2606.25705v1 — §5 Conclusion; short-paper and emulator-only boundary`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。
- **SF-2026-ARXIV-2606-25819**：Primary `arXiv:2606.25819v1`；Method `https://arxiv.org/html/2606.25819v1 — §ToolBench-X; Problem Formulation; Benchmark Construction; Reliability Hazard Injection`；Evaluation `https://arxiv.org/html/2606.25819v1 — §Experiments; Experimental Setup; Further Analysis; Error Analysis`；未证明边界 `https://arxiv.org/html/2606.25819v1 — §Canonical recovery-path construction and five injected-hazard boundary`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。
- **SF-2026-ARXIV-2606-25987**：Primary `arXiv:2606.25987v1`；Method `https://arxiv.org/html/2606.25987v1 — §3 Formal Engine; 3.2 Architecture; 4 Weave of Formal Thought`；Evaluation `https://arxiv.org/html/2606.25987v1 — §5 WoFT Improves Surface Modeling; 5.1 Experimental setup`；未证明边界 `https://arxiv.org/html/2606.25987v1 — §6 Next Steps and Research Vision; technical-report preliminary-results boundary`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-13663:start -->
- `SF-2026-ARXIV-2606-13663` — Daily `2026-06-12`；primary `arXiv:2606.13663v1`；Books review `books-review:SF-2026-ARXIV-2606-13663`。

  **已吸收的语义增量：** tool granularity 是 interface design变量：平台应在细粒度 primitive与复合 tool之间联合评估planning burden、权限面、失败定位与复用
<!-- daily-books-trace:SF-2026-ARXIV-2606-13663:end -->


<!-- daily-books-trace:SF-2026-ARXIV-2606-16364:start -->
- `SF-2026-ARXIV-2606-16364` — Daily `2026-06-16`；primary `arXiv:2606.16364v1`；Books review `books-review:SF-2026-ARXIV-2606-16364`。

  **已吸收的语义增量：** tool-selection failure 常发生在 readout 而非工具定义未被注意；修复应区分 candidate visibility、decision readout 与 executor authorization
<!-- daily-books-trace:SF-2026-ARXIV-2606-16364:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16813:start -->
- `SF-2026-ARXIV-2606-16813` — Daily `2026-06-16`；primary `arXiv:2606.16813v1`；Books review `books-review:SF-2026-ARXIV-2606-16813`。

  **已吸收的语义增量：** tool filtering 应从 goal-state 因果必要性生成最小可见集合，同时由 executor 保留完整授权；检索相似度不能成为权限
<!-- daily-books-trace:SF-2026-ARXIV-2606-16813:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17519:start -->
- `SF-2026-ARXIV-2606-17519` — Daily `2026-06-17`；primary `arXiv:2606.17519v1`；Books review `books-review:SF-2026-ARXIV-2606-17519`。

  **已吸收的语义增量：** 大工具目录的 routing loss 应拆成 retrieval gap 与 confusion gap；平台需分别治理 candidate recall、semantic overlap、排序偏置与 clarification fallback。
<!-- daily-books-trace:SF-2026-ARXIV-2606-17519:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-18051:start -->
- `SF-2026-ARXIV-2606-18051` — Daily `2026-06-17`；primary `arXiv:2606.18051v1`；Books review `books-review:SF-2026-ARXIV-2606-18051`。

  **已吸收的语义增量：** 复合请求的 skill routing 应先分解子目标，再检索 skill，并生成带依赖边的 execution DAG；top-k 平面列表不能表达 prerequisite/resource linkage。
<!-- daily-books-trace:SF-2026-ARXIV-2606-18051:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-18448:start -->
- `SF-2026-ARXIV-2606-18448` — Daily `2026-06-17`；primary `arXiv:2606.18448v1`；Books review `books-review:SF-2026-ARXIV-2606-18448`。

  **已吸收的语义增量：** Computer-use skill 应把 screenshot、spatial step、semantic instruction 与 resource references组成可版本化 multimodal artifact，并允许按 topic/on-demand MCP load，避免全库 prompt 膨胀。
<!-- daily-books-trace:SF-2026-ARXIV-2606-18448:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20023:start -->
- `SF-2026-ARXIV-2606-20023` — Daily `2026-06-19`；primary `arXiv:2606.20023v1`；Books review `books-review:SF-2026-ARXIV-2606-20023`。

  **已吸收的语义增量：** `When Lower Privileges Suffice`：在较低权限工具按描述均独立充分的受控模拟中，分别观察首次选择与暂时失败后的升级；least-privilege posttraining可改变偏好但有残余与一般任务反退，不等同已实现privilege-lattice强制层。可信capability核验、scope与审批是本书工程边界，不能归为作者实现或由reward签发权限。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20023:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20113:start -->
- `SF-2026-ARXIV-2606-20113` — Daily `2026-06-19`；primary `arXiv:2606.20113v1`；Books review `books-review:SF-2026-ARXIV-2606-20113`。

  **已吸收的语义增量：** 离线sc需此后top1都同fullquery，suf是gold首次进topK，两者非在线confidence；H只算input可隐藏工具时长，misfire可净负。实际fixedweb/BM25与校准harness不授真实ASR部署或已实现cancel/dedup，trigger/副作用控制另外验收，保完整query回退。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20113:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20922:start -->
- `SF-2026-ARXIV-2606-20922` — Daily `2026-06-19`；primary `arXiv:2606.20922v1`；Books review `books-review:SF-2026-ARXIV-2606-20922`。

  **已吸收的语义增量：** `Think Twice Before You Act: Protecting LLM Agents Against Tool Description Poisoning via Isolated Planning` 路由到 `AGENT-TOOL-CALLING`：Tool-Guard 将 planning 与 poisoned tool description 隔离：检测到可疑/misaligned 调用后把对应 tool 加入 influenced list，后续规划不再看到其描述，但执行层仍可在受控条件下调用以保留 utility。policy owner 持有 quarantine，误报时可审计恢复。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20922:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21409:start -->
- `SF-2026-ARXIV-2606-21409` — Daily `2026-06-20`；primary `arXiv:2606.21409v1`；Books review `books-review:SF-2026-ARXIV-2606-21409`。

  **已吸收的语义增量：** tool-call repair 不能只改最终格式；应反演失败调用的 constraint、局部修补 argument 并在有限重试后回退
<!-- daily-books-trace:SF-2026-ARXIV-2606-21409:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-13921:start -->
- `SF-2026-ARXIV-2607-13921` — Daily `2026-07-16`；primary `arXiv:2607.13921v1`；Books review `books-review:SF-2026-ARXIV-2607-13921`。

  **已吸收的语义增量：** 新增证据边界：Compiler authority moves from final-artifact repair into the partial-generation loop through a sealor that makes prefixes compilable for authoritative diagnostics. 该 delta 已进入 `books/part-07-agent/78-tool-calling.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-13921:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-17007:start -->
- `SF-2026-ARXIV-2608-17007` — Daily `2026-08-18`；primary `arXiv:2608.17007v1`；Books review `books-review:SF-2026-ARXIV-2608-17007`。

  **已吸收的语义增量：** SkillEffect 不信任模型生成的 tool program，而由独立 checker 从 immutable input 重建 source relation、bounded IR 与 live-set bound；只有唯一匹配、容量 lease 和 registered postcondition 都通过才 staged publish。六类 operator、五种 execution pattern 与 adversarial proposal 只证明已注册 plugin 的 hard-cap execution；未知 relation、parser denial-of-service、远程不可逆副作用和多租户 preflight 仍明确在保证外。
<!-- daily-books-trace:SF-2026-ARXIV-2608-17007:end -->

<!-- daily-books-trace:SF-2026-FIELD-TIER-MIN:start -->
- `SF-2026-FIELD-TIER-MIN` — Daily `2026-08-27`；primary `arXiv:2608.25474v1`；Books review `books-review:SF-2026-FIELD-TIER-MIN`。

  **已吸收的语义增量：** 当前书稿 diff 已把以下长期机制写入该 owner：按字段而非 action 分类为 raw、projection、never-leave 三层；client 在最小化前承诺 canonical digest，并对 policy/tier schema 版本做 attestation；并保留边界：远端服务、schema evolution 与恶意 verifier 未被实证覆盖；projection 本身仍可能泄漏。 相邻章节对读：books/part-07-agent/77-memory.md#L46;books/part-07-agent/79-planning.md#L239。Memory 拥有写入决策，Planning 拥有 policy 约束；action 字段最小化和 side-effect admission 仍由 Tool Calling 拥有。
<!-- daily-books-trace:SF-2026-FIELD-TIER-MIN:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2605-02411:start -->
- `SF-2026-ARXIV-2605-02411` — Daily `2026-05-05`；primary `arXiv:2605.02411v1`；Books review `books-review:SF-2026-ARXIV-2605-02411`。

  **写回边界：** static shortlist 扩展为 bounded revisable discovery frontier；检索分支只拥有 proposal，executor 仍验证 schema、version、authorization 与 effect dependency，开放目录安全和生产尾延迟未被证明。
<!-- daily-books-trace:SF-2026-ARXIV-2605-02411:end -->

- `SF-2026-ARXIV-2512-24297` — Daily `2026-01-02`；[Figure It Out exact-v1](https://arxiv.org/html/2512.24297v1) §3.1–3.3/Eq9、§4.3/Table2。5分具体generated-diagram gap深入，仅采用hypothesis/source evidence与teacher suitability/反事实收益分责；Qwen3VL32B/3round/32768token有限设置，不授渲染成功即外部证据、调用总有益或组合对照唯一因果。未运行代码；root必要原源/owner通过，实际正文/前后邻接及末注写后经root非作者复核通过。

- `SF-2026-ARXIV-2602-15197` — Daily `2026-02-19`；[OpaqueToolsBench/ToolObserver exact-v1](https://arxiv.org/html/2602.15197v1) §3–5.2/7、Table2/4。2+1+2=5，black-box trajectory-derived metadata差额受影响深入；offline gold/online执行反馈分账，不授语义/授权证明。已知参数小收益、weak模型反胜与FullSearch调用反增、Table4/6身份或数值错置近证据，不授整体token/生产可靠性保证。root必要原源/实际78及77/79邻接PRE通过并授窄锁；root已实际顺读正文L51–76及末注，非作者POST通过，窄锁释放；未核代码或复现，未授日级Gate。

- `SF-2026-ARXIV-2602-17245` — Daily `2026-02-21`；[Web Verbs exact-v1](https://arxiv.org/html/2602.17245v1) §3.1/4.1、§4.3/Table1、§6。2+2+2=6，website-owner public-locator/compatibility责任的具体owner缺口深入；record/debug/typed-wrapper 是有限原型，标准化、权限与安全尚未落实，100vs10人口及成功子集时延不授普遍性能。维护费与rawGUI/API回退近文。root必要原源/actual owner PRE通过并授自身窄锁；作者实际正文及邻接已顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放。未核实现或复现，非日级验收。

- `SF-2026-ARXIV-2602-18571` — Daily `2026-02-25`；[exact-v1](https://arxiv.org/html/2602.18571v1) §4.3/5.4–5.5/6.2/6.3.3/7。采用 observation 调用的可达性前置条件与五层证据分账，不将至少一次调用当有效诊断。Java/Python 差异、可构建与 attach 前提、25-step 上限、正确诊断后错修及未计 debugger compute 近正文；不扩大权限，不强制所有 bug。root 必要原源与实际 owner PRE 通过并授自身窄锁；作者实际顺读正文、完整邻接及自身末注；root 非作者 actual POST 通过，窄锁释放。未核实现或复现实验，非日级验收。

- `SF-2026-ARXIV-2602-18702` — Daily `2026-02-25`；[exact-v1](https://arxiv.org/html/2602.18702v1) §3.5/4.1/4.5。2+1+2=5，last-clip 单独 consumer answerability 与同prefix边际gain责任差额定点深入；GT/最终正确gate、组合证据、medium反侧与视觉/checker/重试成本近文，不授因果或安全。root必要原源/actual owner PRE通过并授两段窄锁；作者实际正文、完整邻接与自身末注顺读，root 非作者 actual POST 通过，窄锁释放，未核实现或复现，非日级验收。

- `SF-2026-ARXIV-2602-22764` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22764v1) 必要blocks93–111/115–117/123–132，1+1+3=5；fresh非原packet作者实际必要原证/actual owner核，final_audit独立PRE通过后获窄锁。只采用复现成功→选择真实instrument trace及缺失值/覆盖接口，费用、直接反侧与原路径回退近正文。作者已实际顺读正文/完整邻接及自身末注，待root非写入者actual POST；未核artifact/复现，不授一般保证或日级。

- `SF-2026-ARXIV-2602-11541` — Daily `2026-02-14`补查；[INTENT exact-v1](https://arxiv.org/html/2602.11541v1) §2–4/6。2+2+2=6，预算计划与即时可支付性差额定点深入：固定独立尝试假设下的 `c/ρ` 只作期望费用排序，真实调用前仍核报价、余额与权限；这是工程边界，不冒充作者实现的完整授权与硬预算保证。765条 BudgetStable、20种工具的合成价格、B=50/FR100 等条件不是生产定价与故障分布；工具预算不含全部模型、oracle、token 与等待费，模型失配及 cache 跳模拟不授安全。root 必要原证实际审阅、非作者独立 PRE 通过；root 写入两段，review_20260214 实际正文、完整邻接及自身末注 POST 通过，窄锁释放。未核 artifact 或复现实验，不授日级完成。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2603-18897` — Daily2026-03-21补03/20；[PASTE exact-v1](https://arxiv.org/html/2603.18897v1) §3–6/Algorithms1–3、§7.1–7.7。2+2+2=6，必要差额深入：结构候选/当前payload晚绑定/完整程度policy分责；不采subsequence/suffix精确recipe、toolargshash全状态身份、瞬时preemption/无干扰或任意副作用安全。有限配置/trace、hit人口/预算、up-to vsaggregate与完整投机费用近文，未核artifact/复现。

- `SF-2026-ARXIV-2603-17441` — [AdaZoom-GUI exact-v1](https://arxiv.org/html/2603.17441v1)必要§2/Eq1–4、§3/T1–2与§4。仅原指令→派生目标描述→click+bbox/预测尺寸条件二次定位的分责；保无条件zoom及切片反退、更大改写器/预算、静态截图与真实effect、坐标/阈值未闭合与全费边界，不采精确recipe、免费/全任务优胜或部署安全；未核代码/复现。

- `SF-2026-ARXIV-2603-17829` — [CodeScout exact-v1](https://arxiv.org/html/2603.17829v1)必要§3–6/T3–6、A工具schema、D限制、E直接优化反侧与G输出数量对照。仅经任务训练的terminal搜索→独立structured finish→三粒度定位与真实修复分验。保Python/patch遗漏、提醒/预算/训练与baseline混杂、反退及全部费用；不采单工具/小模型普遍替代、完整优化recipe、生产安全或定位等修复。未核代码、完整prompt图或复现。

- `SF-2026-ARXIV-2603-20075` — Daily `2026-03-24`补查；[exact-v1](https://arxiv.org/html/2603.20075v1)必要§2–4/§5，2+2+2=6。仅model×harness兼容与parse/预算失败接口，live229/64k/5M/25edit/test及工具集/提示/控制循环混杂近文；DeepSeek Exp已重跑不混身份、accepted与单LLVM expert标签不等formalproof，bypass原组件活性/全build debug审核费保留，不授purewrapper因果/通用更强或安全。未核代码或复现，soleCh78不复制Ch66。

- `SF-2026-ARXIV-2603-20185` — Daily `2026-03-24`补查；[VideoSeek exact-v1](https://arxiv.org/html/2603.20185v1)§3/4/T1–4、Alg1及A1–3。2+2+2=6，多粒度只读view与history选择分责；保同selectedframes对照非同prefix/总费因果、subtitle与α选择混杂、技能反侧和frame/token降但墙钟增。N20turn非call/token全预算且限后forcedanswer，不授充分性/全部coverage/真实行动或SLO；未核代码、完整prompts/图像或复现。

- `SF-2026-ARXIV-2603-29109` — Daily2026-04-02补04-01；[exact-v1](https://arxiv.org/html/2603.29109v1)S3–5，2+1+2=5，仅typed anchor→per-test violation/Ochiai→one-line patch/retest接口。保原Alg1只failed tests/C3 passing冲突/Table5 Acc@3口径、250单函数/68of463 executable/7youtube完成子集和全部制备/调用/回归费；whole-suite验收是工程要求，typed非causal truth，未核代码/复现或任意repo。

- `SF-2026-ARXIV-2610-20576` — Daily2026-10-16窗10-15；[CIPR exact-v1](https://arxiv.org/html/2610.20576v1)必要Source见本日唯一LIVE记录R6，2+2+3=7。只采语义等价动作对齐与推理canonical adapter的接口分责；KL不训arguments，保同接口能力反退、单配置与双rollout全费，不授授权或正确执行。独立reader A6逐字PRE/R9通过，root授指定两段与本人末注窄lease，作者已保存并读回；独立reader R11实际正文、完整邻接与本人注POST通过，root已释放指定窄lease；作者仅行政同步本注并实际读回。未核代码或复现，不授DAY。

- `SF-2025-ARXIV-2504-20801` — Daily2025-05-01补Apr30；[Hoyen exact-v1](https://arxiv.org/pdf/2504.20801v1)§3.1–3.3/Alg1/§4.1/4.3/结论/Ethics必要Source，2+2+2=6，grounding差额深入。仅intent-conditioned功能DOM逐支选择与whole-form/历史消费者，保选空/不缩/语义丢失、intent非授权、coverage非漏洞/全功能、全部费用和完整快照退路；未核源码/漏洞/复现。Newton§38实际Source/owner/逐字PRE通过，root授指定单段/marker/本人注；Godel已按稿保存，Newton§41非writer实际完整新增/两侧/本人注POST通过，root读回接纳并释放指定单段；仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2505-00684` — Noether，Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00684v1)§3–5/表1–3/A设置文字必要，Ohm110日证/current、138实际Source/2+1+2=5/唯一Ch78具体差额通过。只取局部候选可视化和同画面失败focus历史的retry接口；保static selfjudge/dynamic effect分责、截图/坐标、原图回退、全部额外调用费用、类别/网站反退和重复judge非独立rollout。不采完整prompt/坐标guard已验、零开销或执行安全；A prompt图/B图片未看，未核代码/轨迹或复现；Ohm139逐字PRE/root已实际读稿/完整两侧/末注后授指定单段与本人注；作者已真实保存，已完整self-read新增/完整两侧/本人注，Ohm145已实际非writer完整新增/完整两侧/本人注POST通过，按root最新一次POST即生效规则，本指定窄位已生效释放；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2507-06396` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.06396v1)§2/3/Impact，2+1+2=5。仅Thought/ActionSpec两次生成与model-parser配对；两机制混杂、no-toolcall非语义正确、全费/授权边界保留，不采4倍/全安全/框架优越性。未看图像/核实现/复现，版本绑定与退路为项目推导。Newton23/24实际必要Source/owner/逐字PRE通过，root仅授本单段/独立marker/本人注，已按批准稿真实保存并自读完整两侧/本人注，Newton28已实际完整新增/完整两侧/本人注非writer POST通过，指定单段生效释放；不授整日DAY。

- `SF-2025-ARXIV-2508-21454` — Godel，Daily2025-09-02补Sep01；[LMPA exact-v1](https://arxiv.org/html/2508.21454v1)§3.1–3.4/4/5，2+1+2=5，仅NL-summary→points-to/effect的消费与遗漏边界；vision无实现/实测，不授soundness/速度或安全保证，kill条件/依赖/独立验收为本项目推导，保转换/验证全费与传统保守退路。Newton本日9实际必要Source/具体owner/逐字PRE通过，root已协调本单段/独立marker/本人注，已按稿实际保存；Newton本日10真实新增/完整两侧/本人注POST通过，指定窄位生效释放，未核代码或复现，不授DAY。

- `SF-2025-ARXIV-2509-01920` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.01920v1)§3–4.3/§5设置与度量、Table1–2/5.3–5.4/6.1/6.3 Table9/6.5必要域，2+2+1=5。仅动作级在线窗口与训练偏置/推理offset分工，完整投机episode后训练；reward反向文字不采用，不授随机exactness/副作用安全/生产SLO，保低费更慢反侧、两类基线/全费和固定短窗/串行退路，未核实现或复现。Ohm§2/4实际日期/Source/分数/具体owner/PRE通过，root仅协调18897完整晚绑定段后/semantic acceptance前本单段、独立marker与本人注；作者已实际保存并完整自读；Ohm§22一次真实非writer完整新增/完整直接两侧/本人注POST通过，按root协调授权本指定窄位已生效释放；仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2509-02444` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/pdf/2509.02444v1) PDF物理页1–6/58–61/118–119必要，2+1+2=5，仅控件投影proposal/同图失败校正历史与执行权分责。按点到bbox边界距离而非中心距离选择；保hash/失败proxy、无UI变化不等无effect、全部检测/重试费用与程序状态/原图退路，不采完整set recipe、单因果加速或系统可靠。未核全138页/图像/实现/设备trace或复现。Ohm§80必要Source/评分/具体gap/逐字PRE通过，root已协调本指定一自然段/独立marker/本人末注；已按批准稿真实保存，Ohm§99一次真实非writer完整新增/完整直接两侧/本人注POST通过，按root既协调本指定窄位即时生效释放；不预整日DAY。

- `SF-2025-ARXIV-2509-03891` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.03891v1)旧完整Methods有效、本轮作者Sx3/4/Sx7与Newton33实际必要Source直接复用，2+2+2=6。最终采用当前目录None支持训练→真实package/缺资源更新接口，不以25一般cache NC批准本机制；保None支持域、安装/权限/版本与历史重放未闭、80与15组人口/全费，不采普遍端到端或安全收益。未核全A/C截图/实现/设备或复现；作者实际当前完整owner两侧，Newton42逐字PRE/root本精确位已协调；本单段/独立marker/本人注已真实保存，Newton51一次真实非writer完整新增/完整两侧/本人注POST通过，本指定窄位即时生效释放；root已消费既成事实，不预日级DAY。
- `SF-2026-ARXIV-2610-04375` — [exact-v1](https://arxiv.org/html/2610.04375v1)，Daily2026-10-07/Oct6窗，2+2+2=6；root R13必要§2–4/6、日期与失效归因深入；literal PRE/实际POST另记，未核实现或复现。
- `SF-2026-ARXIV-2605-21827` — Daily2026-05-23补May22；[exact-v1](https://arxiv.org/html/2605.21827v1) §3–7，2+2+2=6；仅语言到numeric action接口及受限反例，保单模型/单方向/合成域/给定state、无human/no-word及统计限制；未核实现/复现。reader Source/PRE与非writer实际POST已通过（R8），该指定窄位生效释放。

- `SF-2026-ARXIV-2605-26546` — Daily2026-05-28补May27；本日独立reader实际[MobileExplorer v1](https://arxiv.org/html/2605.26546v1)§3–6.6/A1及主要评价/反侧，2+2+2=6 GUI并行probe长期边界差额深入。仅有界分支探测/观测身份与近似恢复分责，动作限制/重新匹配为本项目执行条件；保host emulator/目标模型设备分工、同手机全闭环未证、pHash/Home replay不撤backend不可逆effect、steps/latency口径不并及全费。未核实现/复现；root授Aura两段后/大schema前本单段及本人note，实际POST见本日SUP/REVIEW，不预DAY。
- `SF-2026-ARXIV-2605-27955` — Daily2026-05-29补May28；必要精确v1及实际owner差额见SUP_SOURCES A11，root实际独核通过并授本一段＋本人注；作者真实保存并顺读完整新增/直接两侧，root已实际完整新增/直接两侧/本人注唯一POST通过，窄位释放，不预DAY。只采正文限定接口与证据边界，未核无关附录、实现或复现。
- `SF-2026-ARXIV-2610-25552` — Daily2026-10-21补Oct20；oct21_resume_reader R171必要Source/actual owner/完整PRE原样通过，root具名授本精确单段+本人注。作者已真实保存并完整自读新增/完整直接两侧及本人注，reader R177唯一非writer actualPOST已通过，窄位生效释放；仅行政同步既成事实，不第三核。未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2606-02483` — Daily2026-06-03补Jun02；精确v1 §3–5及完整limitations，原8。独立reader R2已核旧Security别名note与实际正文，唯一机制owner为本章issue-time观察投影；Security原一般原则保留，不另写重复机制。root实际读完整SIA/直接邻接并按逐字PRE保存；保三假设/原型低标签可靠与模型provider信任，未核实现/复现。独立reader R7已实际完整新增/直接两侧/本人注POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-16364` — Daily2026-06-16旧retained链恢复（Jun17补查发现），原June15/3+3+3=9保留；exact-v1 §3–10/T1–2/A/D必要，仅segment读数/干预/可部署选择分验。保posthoc/prioracle、literalcopy/damage、constrainedname损AST/多轮反退、seed口径与eager全费，不授唯一语义、arguments/effect正确或SLO；未核代码/复现。root§37已唯一实际完整POST通过，本指定窄位生效释放；本句仅同步既成事实，不重Source/正文或预DAY。

- `SF-2025-ARXIV-2510-01832` — Hilbert，Daily2025-10-04补Oct03BJT；[SCRIBES exact-v1 PDF](https://arxiv.org/pdf/2510.01832v1)§2–6/式1–3/T1–4/C–E/F1必要由Lagrange R274首备、作者另一角色采用，2+2+2=6。仅同模板组跨页质量训练可复用script；保seed/holdout取舍、奖励归一/下标未闭、贪心和超时proxy/LLM标签、部分CC退步及调用摊销非总费。HTML内部日期异常已定点核v1 PDF，不借后版；未核像素/code/执行隔离或复现，不授准确recipe、全网页正确/净速/SLO。整体PRE/真实SAVE/selfread/唯一POST只按本日canonical实际层，不由本注预签。

- `SF-2025-ARXIV-2510-01989` — Hilbert，Daily2025-10-04补Oct03BJT；[DatabaseNormalization exact-v1](https://arxiv.org/html/2510.01989v1)首次必要由Lagrange R316完整§3–5/7/T1–5/T7供作者一次采用，2+2+2=6。仅SQL生成器消费的关系布局×查询人口差额；保LOW/MID/HIGH非范式证明、NULL掩错误join/展开fanout与COUNT反侧、逐模型/示例反退、执行同值非语义等价、SELECT边界/动态路由仍未来与全部费用。不采自动schema选择已实现、完整范式或净服务收益，未核图内SQL/曲线像素/仓库/执行复现；整体PRE/真实SAVE/selfread/唯一POST只本日canonical实际层，本注不预签。

- `SF-2025-ARXIV-2510-02044` — Hilbert，Daily2025-10-04补Oct03BJT；[Stream RAG exact-v1 PDF](https://arxiv.org/pdf/2510.02044v1)A299首次必要§3–6/C–I/关键T1–12，R329另一角色按PDF定点身份/方法/表与H6核HTML日期异常，不二26p，2+2+2=6。仅prefix/previousquery条件触发、NO_QUERY错误延续与10%错误前序恢复/结果消费差额；保同doc非充分/新query非正确完成、取消非回收、T4Qwen反退、首token9.8%非工具20.7%与分母未闭、固定CRAG/mockKG、BF16实有/其余ND及全费。不授liveweb/最优trigger/完整runtime安全或净服务收益，未核图像素/代码/模型或复现；整体PRE/真实SAVE/selfread/唯一POST只本日canonical实际层，本注不预签。

- `SF-2025-ARXIV-2510-07768` — Aquinas，Daily2025-10-11补Oct10；exact-v1既成§2.3/2.4/Algo1/3.3/AppC最小层复用，本轮补完整§3/T1/AppB/C必要，partial337545/524833B、exit28，不宣全页/尾prompt。2+1+2=5，仅source-question/cluster映射随聚合接口迁移的回归人口gap深入；保max3耗尽仍入库、source-derived检索GT非功能等价、seen条件筛选/独立新题和全部费用，不采通用可靠/净速。未执行生成Python/核尾prompt、图像素、仓库或复现；PRE/SAVE/完整自读/solePOST只本日canonical真实层。

- `SF-2025-ARXIV-2510-12186` — Herschel，Daily2025-10-16补Oct15；消费Cicero R6及本日III-A–E/IV/V/独核§9有效必要，2+2+2=6，仅known/unknown symbol及dependency读写路由/context回收差额深入。保38experts非覆盖证明、缺独立routing消融/全部费用，不授soundness/线上acceptance安全。未第二Methods/代码/复现；整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-12702` — Herschel，Daily2025-10-16补Oct15；exact-v1 §3–5必要与Cicero R54 key，2+2+2=6，仅NL/signature/context→pre/post wrapper及合同自身验收差额深入。保CrossHair60s含Unknown非证明、mutant非全错误人口、14/19与14/31分母、Pynguin600s/post-only反侧及全费，不授soundness/通用安全。未核实现/复现；整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2026-ARXIV-2606-17645` — Daily06-18补Jun17，2+1+2=5，作者首次必要§43/v1§3–4/B/D，仅TIP结构适用→instructionvalue/slot/livecontrol两次binding。保text+layout非纯layout、固定template/未绑fallback、同构非语义/非atomic、success条件callcount非全部费用、WebArena45.7<49.3/noGate与NoSyn反侧、judge/Update/三seed均值无全CI及全费；未核浏览器/artifact或复现，不采净SLO；sole整体PRE§81通过，作者已窄SAVE，实际POST待后到记录。

- SF-2025-ARXIV-2510-16499 — Socrates，Daily2025-10-22补Oct21；Tesla R26 exact-v1必要/R52差额复用；sandbox功能utility→budgeted online admission深入。保估计/到达合同、组合兼容/权限另验、competitive与伪码桥未闭和全sandbox/调用费用，不采安全或成本最优；未核实现/复现，整体PRE/SAVE/完整自读/solePOST依同日实际层。

- `SF-2026-ARXIV-2606-18051` — Daily2026-06-18补Jun17；exact18051v1，消费sole§120必要3–7/4.3–4.4/5.1–5.3/7.6–7.10/AppI。仅library-conditioned再分解与count/category/mock-v-real执行分责；2209entry/300模板query、DA/CatR后轮退、有限hint循环及30query80–95%mock成功非实际执行保留。V10016GB/MiniLM384与retrieval15ms非全SLO，884k/99.9%未含二pass1100tokens与验证调用费，precision未披。原5不变，旧binding句保留非既成完整机制，不移旧日；未核code/真实executor/复现，sole§124完整PRE通过，实际SAVE/selfread，待sole实际POST。

- `SF-2026-ARXIV-2611-02950` — Daily2026-11-04（Nov03BJT）；[exact-v1](https://arxiv.org/html/2611.02950v1)，原件`papers/2026/11/_sources/daily-20261104/slice4-2611.02950-v1.raw`。source_slice首次必要读§3、主评价与直接消融、AppA Alg1及AppE费用，2+2+2=6，安全边界深入；仅effect/代码绑定失败假设先于取证的反证路径。保deferred不阻执行、预算耗尽最后草案仍run、遗漏动作与全模型/probe费用；模拟AppWorld及不同baseline/demo、其他环境有限增益不授真实副作用安全或净省费。source_slice实际owner/完整稿经root PRE，已按授权SAVE并自读，实际POST待root；未核代码或复现，不预I/DAY。

- `SF-2026-ARXIV-2611-02332` — Daily2026-11-04（Nov03BJT）；[exact-v1](https://arxiv.org/html/2611.02332v1)，原件`papers/2026/11/_sources/daily-20261104/slice14-2611.02332-v1.raw`。source_slice首次必要读§2采用全接口、§3关键对照/反侧及AppA/B/E、G错误consent与H有限repair/费用，2+2+2=6，安全与形式正确性受影响域深入；只采history evaluator与独立temporal semantics分责及有限context repair witness。保tool-enforceable subset/faithful adapter、wrong consent/未形式义务、EditOK非自然intent、repair离线未交agent、252中88非全部denial修复率、搜索2ms与check8ms/build分账；DTap只读部署/正常写任务损失、不等人口unscored和响应文本危害保canonical，不授零真实违规/无效用损失或完整proofartifact已运行。root实际必要/owner及原完整稿PRE通过，source_slice按授权SAVE并完整新增/两肩/本人注自读，实际POST待root；未核代码/kernel build或复现，不预I/DAY。

- `SF-2025-ARXIV-2511-13646` — Popper，Daily2025-11-19补Nov18BJT；Live-SWE exact-v1 §2–4及直接组件/弱模型反侧，复用旧必要原件与sole R13，原6分不变，因在线真实脚本producer/consumer长期gap深入该域。仅bash loop内在线helper制备与反馈后reflection，不采loop已改/普遍收益/生产自治安全；保baseline复用、Sonnet精确版本/250step/$3/one patch、平均费用增加、50题无CI及Nano/Mini反退，不将晚版77.4回填。全部生成/执行/回归费与可信executor保留；未核实现/复现。完整PRE、真实SAVE/fullselfread与same sole实际POST按本日canonical后到事实，不预签。

- `SF-2025-ARXIV-2511-13087` — Popper，Daily2025-11-19补Nov18BJT；MEGA-GUI exact-v1 §3–5/B1–2/C1–3、事前2+2+2=6/R195，R196标准/有限AGENT-TOOL-CALLING gap及公告通过。仅同截图ROI双向扩缩/累计越界预算/history与尺寸停止的候选状态分支深入；固定e5fabcd948b06b87282dc110a5c7e6c68e3d4f7a notebook只AST cell22/33/35及Gemini归一还原相关域，不读credentials/outputs/全代码或运行。保长度proxy/valid-v-consecutive/终点差额、all-invalid/边界未闭、条件人口/低分辨率/改写反侧与全调用费，不授正确收敛/可运行harness/历史复现、click安全或交互SLO。完整PRE/实际SAVE自读/sole磁盘POST以后到真实层，不预签。

- `SF-2026-ARXIV-2607-01084` — Daily2026-07-03补Jul02；2+1+2=5，exact-v1§3–6/Table1/B/F，same sole R72首次必要。仅midtrajectory异常恢复-v-fatal拒绝/保义symbol的分型监督差额深入；保PAFT后负delta/误拒未知、合成与单API范围、全生成训练回归费用。不授普遍SFT/RL因果/任意环境安全，未核源码/全案例/复现；完整PRE/真实SAVE/POST依后到事实。

- `SF-2025-ARXIV-2511-17959` — Daily2025-11-26补Nov25；exact-v1 III/IV-A/B1–2/V-A–C/VI必要，2+1+2=5，仅history协同过滤/ICL先验与拒绝预测覆盖取舍差额深入。保181人7563精选always/never决策、within-user划分/priming、85.1%全覆盖与94.4%/25.9%不同工作点、FPR非全请求泄漏概率与全部敏感history/确认/执行费；作者不实现secure enforcement，不授权限/免注入保证，未核代码/复现。完整PRE/SAVE/实际POST按本日事实。

- `SF-2026-ARXIV-2607-06155` — Daily2026-07-09补Jul08；2+2+2=6，exact-v1 §3–9含product-state、tape模拟/EQ pigeonhole与selective onehot proof必要。仅有限state接口/有限初始化-v无界局部读写持久状态真实差额深入；保deterministic固定精度/输入与输出normalform、selective而非任意LTI SSM、存在性非可学/预算保证与全外存/调用费。未采附录logB/affine维数最优或经验performance，未实现复现；完整PRE/root位/SAVE/selfread与sole actualPOST以后到canonical为准。
- `SF-2025-ARXIV-2511-18194` — Daily2025-11-26补Nov25；exact-v1§3–4/Eq1–3/T1–3/§5必要、2+1+2=5，仅tool/parent两粒度索引→owner候选gap深入。保70server/527tool/95问/stepwise条件、globaltype-rank非多listRRF、N/parent聚合未闭、T1/T2/正文冲突/极端权重退步与全费；不授真实执行/认证或全域ranking，未核代码/复现。完整PRE/SAVE/POST依后到事实。
- `SF-2025-ARXIV-2511-19422` — Daily2025-11-26补Nov25；消费R126 exact-v1§3–5/validator/reward/semanticmetric/T1–4必要、2+1+2=5，仅validator-gated .5B repairer与动态两目标reward gap深入。保20意图/多生成相关人口、编译/键匹配非执行、AST scorer未闭/FP及分项反退、PPO-vSFT预算与全费；不授完整AST recipe/功能正确或真实执行，未运行不可信程序/复现。PRE/SAVE/POST依实际后到。
- `SF-2025-ARXIV-2511-20555` — Daily2025-11-27补Nov26，exact-v1 III/IV/V-B–E/VII/Appendix-B必要，2+1+2=5，仅静态目标-v真实coverage-v抽取seed三consumer gap深入。保testattempt-vread预算、native非truth/转换后复验未实现、同20规则confidence非泛化、数值边界漏例/seed人口与全费；不采全部CVE/最优/安全或净TCO，未核源码/fuzz复现；完整PRE/实际POST依本日后到。
- `SF-2025-ARXIV-2511-20048` — Daily2025-11-27补Nov26，exact-v1 S3–5/Alg1/式1–4/T2必要，2+2+2=6，仅approximatephase-vverifiedmatch及额外load净益/softdeadline gap深入。保自评非truth/缓存身份/issue隐私、iid/全重叠与贪心边界、三平台/precisionND/高load反慢与Gemma退步、全费用；不采相同轨迹/无退或生产SLO/副作用安全，未核像素/代码/复现；完整PRE/实际POST依本日后到。

- SF-2025-ARXIV-2511-22659 — Daily2025-12-02补Dec1；2+2+2=6，R98必要标准/实际约束反侧/R197实际gap，§146仅先referenceframe-objective合同→派生几何→公式context/code消费影响域深入。明确procedural非独立硬enforcer/外部核验是要求非已实现，保错误条件分母/坐标漏用/反退与全费；不依strictdeterministic保证，不补完整recipe，未核像素代码复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-23281 — Daily2025-12-02补Dec1；2+2+2=6，R162标准/R223实际gap，§162仅统一四店-v-逐店调用域/记录权限→schema约束/effect消费深入。保非仅协议swap/91-v83与微宏未闭、URLCR非成交/局部FP/轻校验未测、离线排除及全费，不给购物建议/天然能力保证，未核代码实跑复现。PRE/SAVE/POST据实际。

- `SF-2026-ARXIV-2607-10569` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §3–6/Limit必要，仅surface-v模型回合/调用batch/返回tail与edit/failure费用差额深入。保两win两NS、taskpair/三seed、softrestrict注册泄漏非硬隔离、cachefloor非账单/全率与设置ND、success选择与passNS非等价；不授三因果唯分解/通用capabilityinvariance或净SLO，未核harness复现。PRE/SAVE/fullselfread/solePOST仅后到本日真实层。

- `SF-2025-ARXIV-2512-05887` — Daily2025-12-09补Dec08；2+2+2=6，消费soleR68 exact-v1 §3–6必要标准层；仅dialect spec/CFG→strict-soft seed→fuzzer差额深入。保CFG非SSA/type、local mask非全分布、88/40/14权限与全费，无全面bug/生产保证；未全grammar/issue/复现，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-05498` — Daily2025-12-09补Dec08；2+1+2=5，消费soleR68 exact-v1 §2–3/T1–5/validity充分标准层；仅确定性结构/目标method与AST受限合并差额深入。保docstring交接未闭/同源测试/compile反退与全费，不采完整recipe/功能真值；未全EMF/实现复现，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-07407` — Daily2025-12-10补Dec09；writer§27/R56 exact-v1 §3–6/T1–6标准必要，2+2+2=6；仅reward分量/首numeric停止-v-correct事件与反馈/重启条件差额深入。保Qwen2.5-3B/40GB/4bit→16bit、375validation-v-1320test/训练人口差、结构准确取舍与全费，未核完整reward附录/代码复现，不采Prolog即原NL全FOL/安全保证；完整PRE/SAVE/fullselfread/solePOST以后到事实。

- 2026-11-14：2607.11126v1原6，§3/4.1/4.3–4.5/6与A.1/B/D标准必要充分；仅provider-side capability/probe与跨consumer维护责任差额深入。保同tool-v新API、verifier非完备、pass1四run均值-vpass4与全生命周期费，不采代码/全服务或生产安全。Owner AGENT-TOOL-CALLING，10875完整经验选择段后/大目录schema延迟展开段前。
- `SF-2025-ARXIV-2512-06247` — Daily2025-12-10补Dec09；原2+2+2=6，writer§57/sole R125 exact-v1 II-A–C/III-A–B/TI标准必要有效复用；仅formal counterexample→child simulation→derived report消费差额深入，spec强度仍Ch66。保force软约束、property7 nonvacuous refinement/2仍unproven、单design/额外预算与全费，不采全面理解/净速或prompt已硬防作弊；未核私有RTL/工具实现/复现，PRE/SAVE/selfread/same sole actualPOST依实际。
- `SF-2025-ARXIV-2512-06373` — Daily2025-12-10补Dec09；原2+2+2=6，writer§68 exact-v1 §3/4.1/4.2/4.4/T1–8/5/8标准必要；仅tool初始对错条件reward/两轮consumer与救援-v破坏人口gap深入。保9k各半EVF/GD-T、Qwen2.5VL7B/4A100/GRPO、GT训练非部署/PiTER协议差、strong89.9<90.3/QA反退与全费，不采任意工具可修/无hacking/净速。未核全6/7/9/10/工具实现或复现，PRE/SAVE/selfread/same sole actualPOST依实际。

- `SF-2025-ARXIV-2512-06902` — Daily2025-12-10补Dec09；原2+2+2=6，writer§95/soleR180 exact-v1 §3.1–3.3/§4.1–4.5/§5三RQ/T1–4/§7标准充分复用。仅source-v派生spec状态选择、target提出test-vsource执行oracle消费者gap深入；保Avatar人口不齐、CodeNet单test/33人工改return、endpoint/基线预算差异与语言对反退、5744item/143602API作者费用和全费。不采形式等价/安全迁移/普遍净速，未核全prompt图像素/代码或真实迁移复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-07501` — Daily2025-12-10补Dec09；原2+2+2=6，writer§144/soleR259 exact-v1 §2.2/§4.1–4.4/式1–2/Alg1/prompt/§5.1–5.4/设置/结果/§6标准必要复用。仅C+ACSLrevision/双bitfitness-v原需求及实际搜索预算gap深入；保68同源/DF/FT非全heldout、期望40非硬50、平均/多尝试和WP多格反退/T5有限12题/全费。writerT3首段短截断不冒全表，sole实际完整T1–5/2.1及参考名附带史保；未核全案例/代码复现，不采原NL已证/全C安全或普遍净速，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-13860` — Daily2025-12-18补Dec17BJT；exact-v1必要机制/设置/反侧R9标准实核，writer另读Definition1/Alg1三编辑域与accept，2+2+2=6，仅三消费者失败人口/文档版本发布gap深入。保组内split非answer-disjoint、FinalAcc joint proxy非effect、固定inventory/单轮与全部费用；未核源码/运行复现，不授生产安全/免费搜索。完整PRE→SAVE/fullselfread→same sole actualPOST只按本日canonical后到事实。

- `SF-2025-ARXIV-2512-14166` — Daily2025-12-18补Dec17BJT；same sole R33 exact-v1§3–6/limitations受影响隐私域深入，writer另读§3.1–3.3可信假设/访问人口，2+2+2=6。只同provider合法调用序列/语义披露与授权分责，不给攻击步骤或真实日志，不采judgealignment=秘密泄露率/HE已防护。保合成人口/共同偏差、日志效用/全部费用，未核代码/攻击或复现；PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-12769` — Daily2025-12-17补Dec16，2+1+2=5；R57/R162 exact-v1III-A–E/IV/TI/V标准，仅history补index→执行记录反哺猜测/语义义务gap深入。保JetsonMateXavierNX/80audio/43online37offline/ASR50/命令38/同对23，人工metrics扰动非自然最优、100%dispatch非效果/87ms边界未齐与全费；8bit只ASR不冒LLM，不采安全/全修复，未运行IoT/代码复现，PRE/SAVE/selfread/actualPOST依实际。

- `SF-2025-ARXIV-2512-13671` — Daily2025-12-17补Dec16，2+1+2=5；R139/R220 exact-v1§3/E1–10/4.1–3/T1–3/6.1–4/7.1–3/8.1–3/T4–6必要标准与真实mask/reward反侧复用，仅ROI原图重观察-v同类正常参考消费/CR频率激励gap深入。保Qwen2.5VL3B/8A10080/bf16/1600SFT366RL与20%/6400关系未齐、lasttool-vassistantmask/SFTref-GAE/CR权重矛盾、softnbar1非cap/全费；不回填later3tools，不采完整GRPO/比较真值/必要调用/工业安全或解释效率保证，未核实现/复现，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-13047` — Daily2025-12-17补Dec16，2+2+2=6；§43/R63/R303标准与§189 exact-v1§3/4.1–4.5全部必要接口复用，仅Rely/Guarantee模块上下文、顺序-v并发两阶段与spec-DAG变更/原需求验收权限gap深入。保structuredNL非形式证明/LLM错因不独立、spec自改需原义务、root非原子部署/alias未闭、45module/754tests64失败与40%(12/40)算术、FUSEinmemory非crash安全与全费；不采完整FS/生产可靠/净生产率，未核全RCU/图像素/代码运行，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2026-ARXIV-2611-20595` — Daily2026-11-18窗Nov17；[exact-v1](https://arxiv.org/html/2611.20595v1#S5.SS2) §3/4/5.2/Limitations/H，6分标准必要，deterministic result admission差额局部深入。保稳定二值partition前提、consistent lie/learned误报、abstention非repair与查询费；检查过不授真值、monitor不接动作权限，未核artifact运行/复现。

- `SF-2026-ARXIV-2611-21053` — Daily2026-11-18窗Nov17；exact-v1主文通用三层/定性限制及Methods Compiler有限必要，2+1+2=5，仅 finite-option proposal 消费差额深入。候选可含 env/前步/固定转换/policy，closed set 不保绑定/type/真值/授权，每 question 一次非全 call；只采用通用机制，不采生物临床工具细节/功能参数/域成绩或能源倍率，未核代码/执行复现。主锚 Sx4.SSx2 已实际核；PRE/SAVE/POST依本日实际记录。

- `SF-2026-ARXIV-2611-19123` — Daily2026-11-18窗Nov17；[exact-v1 §4.2](https://arxiv.org/html/2611.19123v1#S4.SS2) Ext1同119题/21-family配对。2+2+2=6标准必要，仅人工stub返回提示与router附加的接口归因差额深入。两较弱受测模型差额与另一受测模型CI跨零、router+code未确认保留；论文公布的带返回提示结果不是runtime outputSchema效果，全部提示/执行/retry费用不免。作者未运行代码、不授部署SLO；唯一root PRE通过，实际SAVE/selfread/POST依本日记录。
- `SF-2025-ARXIV-2512-16295` — Daily2025-12-20补Dec19；2+2+2=6/R96 exact-v1§3.2–3/4/5.1；仅防御单步 proposal critic 不等唯一轨迹、权限或结果。保738人核、150k合成负例/160k已有正例、在线重采人口/其他 critic 退步、SFT1轮/CP-GRPO3轮，训练总时与精度未齐与全费；不提供操作性攻击/绕过，不授真实 rollback、普遍可控或 SLA。

- `SF-2026-QWEN-CODE-0-24-2` — Daily 2026-09-21 补 09-20 BJT；[v0.24.2 公告](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.2)、[固定设计](https://github.com/QwenLM/qwen-code/blob/70edbf475e322d8b9e2d85fe63ff60a8668b5348/docs/design/deferred-tool-call-bridge.md)及正式版相关源码、PR 作者的局部验证。2+2+2=6；仅整合稳定声明下模型应答与底层执行的身份分工，保 schema 绑定限制和直接调用退路。未运行或复现，没有通用缓存、延迟或安全保证；独立写后检查见本日报告。
