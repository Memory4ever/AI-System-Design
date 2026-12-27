# 第3章 AI System 全局知识树

**Knowledge Tree:** Part I 世界观：AI 为什么会发展成今天这样
**Stable Knowledge Node ID:** `WORLDVIEW-KNOWLEDGE-TREE`
**Legacy Chapter:** Ch3
**Status:** 本版定稿

**Roadmap Intent:** 建立 Data、Training、Model、Inference、Serving、Scheduling、Observability、Evaluation、Agent 的全局地图。

## 本章要回答的问题

面对一个新模型、新论文或新框架，怎样判断它位于 AI System 的哪一层，解决什么长期问题，又会把瓶颈推向哪里？

第 1 章说明了为什么不能把 AI System 缩减为模型部署，第 2 章说明了模型能力如何在历史中迁移。本章进一步给出全书的坐标系：**先沿章节主线理解每个问题由谁完整解释，再沿计算、内存、通信、调度与状态五条横线，追踪同一约束怎样穿过不同阶段。**前者避免同一机制分散在多个 owner，后者避免把跨层问题误当成某个框架的局部细节。

知识树的目的不是收纳更多名词，而是保持问题边界稳定。产品会更名，框架会替换，最佳实践会变化；数据如何形成能力、能力如何被交付、昂贵资源如何被调度、概率输出如何被评估、动作如何被约束，这些问题不会随工具变化而消失。

## 为什么“模型 + API”不是一张足够的地图

假设团队已经训练出一个 checkpoint，并用推理引擎暴露了 HTTP API。从产品演示看，系统似乎只剩三层：

```text
Application -> API -> Model
```

如果只想验证“给定一段制度，模型能不能据此作答”，由人挑好条款，这张图就够用了。回到[第 1 章](./01-why-learn-ai-system.md)的会议室预约助手：制度已从 v1 的 14 天改成 v2 的 7 天。原索引 A 上回答正确，重建后切到索引 B，同一个问题却得到“14 天”，还引了 v1。两次调用都成功。**要把这两次回答的差异解释清楚，除了模型，还得找回什么？**

当回答质量下降时，原因可能是训练数据变化、checkpoint 回归、prompt 变化、retrieval 失败、上下文截断、sampling 参数变化，也可能是业务输入已经偏离离线评估分布。只看 API 层，无法判断应该修数据、训练、评估还是运行时。

当延迟上升时，原因可能是长 prompt 增多、KV Cache 容量不足、batch 形态恶化、GPU placement 不合理、网关排队或工具调用变慢。只看模型层，无法解释端到端路径。

当成本失控时，团队需要回答的不只是“用了多少张 GPU”，而是训练和在线推理分别消耗了什么资源，容量是否转化为有效吞吐，哪个模型版本、租户和业务在产生费用，以及质量提升是否值得额外成本。

当模型开始调用工具时，API 图更会遗漏状态、权限、重试、补偿、审计和环境反馈。此时一次请求已经不是一次纯函数计算，而是一个可能持续多步、改变外部状态的运行过程。

这张图把最需要设计的部分压缩掉了。下面沿这条回答追踪四类责任：能力从哪里来，能力怎样被交付，系统怎样被控制，以及模型怎样进入行动闭环。第 1 章单列的资源管理和质量反馈在这里放到一起看：它们都需要把运行事实与目标比较，再决定要改变什么。

## 第一类系统责任：能力如何被生产

模型能力不是写进代码的规则，而是数据、架构、目标函数和优化过程共同形成的结果。能力生产链可以先压缩为：

```text
Data -> Training -> Checkpoint -> Evaluation
```

`Data` 不只是对象存储中的文件。它包含来源、许可、清洗、去重、标注、采样、配比、版本和血缘。数据分布决定模型接触了什么经验，目标函数决定哪些误差会被惩罚，训练系统则把这些选择转化为参数更新。

`Training` 不只是运行一个脚本。可复现训练需要固定代码、配置、数据版本、随机性、硬件拓扑和依赖；规模扩大后，还要处理并行策略、通信、容错、checkpoint 和资源调度。

`Checkpoint` 是能力的载体，但不是孤立二进制。它需要模型结构、tokenizer、训练配置、权重格式、许可证、评估结果和部署约束等元数据，才能被正确比较、加载、回滚和审计。

`Evaluation` 不是生产完成后的附属测试，而是决定“什么算能力”的控制信号。没有与业务风险相匹配的评估，训练 loss 下降只说明目标函数上的经验误差变化，不能证明模型更适合真实系统。

预约助手可以有两道不同的考题。先把条款直接交给同一个模型，要求“按所给版本作答并引用”。分别给 v1 和 v2，合格的答案应随材料从 14 天变成 7 天。再拿掉材料，只问“现在最多能提前几天预约”，这次系统还要自己找到 v2。第一道题通过，第二道仍可能失败。能力生产链交出的是一个可加载的模型和有适用范围的评估证据；今天哪份制度有效，要另向制度的发布方核实。把两道题的分数混在一起，就看不出问题出在读条款还是找条款。

这条链路连接全书的 Part II、III 和 IV：Part II 解释通用模型组件内部如何计算，Part III 解释跨模态表示、生成与环境预测的语义，Part IV 解释数据和优化如何产生、调整与保存这些能力。章节阅读顺序不是生产流水线顺序：先理解被训练的函数在做什么，才能进一步理解训练系统怎样生产它。

## 第二类系统责任：能力如何被交付

一个 checkpoint 只有被运行、调度并接入请求路径，才会成为用户可感知的能力。能力交付链可以写成：

```text
Registry -> Runtime -> Serving -> Gateway -> Client
                 |          |
                 +-> state <-+
```

这里的箭头表示能力从版本选择到对外交付的依赖，不是一次请求逐跳经过的顺序。请求通常从 Client 经 Gateway、Serving 到达 Runtime，结果再返回；Registry 主要参与模型选择、加载和发布，不必进入每次请求的热路径。这样才能把模型版本管理与在线执行的生命周期区分开。

`Registry` 管理模型版本、元数据、来源、审批和阶段状态。它回答“应该交付哪一个模型”，而不是执行矩阵计算。

`Runtime` 把模型结构、权重和硬件变成可执行的 token 计算过程。对 LLM 而言，它要管理 Prefill、Decode、KV Cache、batching、并行和显存。runtime 的职责是高效执行模型，不等于完整的服务生命周期管理。

`Serving` 管理副本、部署、扩缩容、健康检查、流量切换和请求生命周期。它可以调用某种 runtime，但二者不能混为一谈：同一种 runtime 可以被不同 Serving 系统承载，同一种 Serving 抽象也可以接入不同 runtime。

`Gateway` 处理统一入口、认证、限流、路由、协议、租户和部分策略。它能保护服务边界，却不能替代模型评估或底层 token 调度。

`Client` 看到的是端到端结果，因此系统最终要对完整路径负责，而不是只对 GPU kernel 或 HTTP 状态码负责。

在这个例子里，问答应用是模型服务的 Client。它先按用户的读权检索制度，把选中的段落放进提示，再调用模型。于是同一句用户提问到达模型时，可能已经是两串不同的 token。要找回一次回答，得从那次请求的标识出发，把两组记录接起来：

- 从实际接单的副本查当时加载的模型发布版本，沿发布清单找到 checkpoint、适配器、分词器、对话模板、权重精度、运行时及并行配置，再核对这次请求用的采样与停止条件。
- 从同一次检索查实际命中的索引快照，沿构建记录找到源文档版本；再核对当时的查询、权限过滤、检索配置和提示模板，比较返回的段落与截断后真正送进模型的内容。

只存一个会随发布移动的 `current` 别名，明天就可能查到另一组对象。若没有当时的解析记录或等价证据，新做的对照可以复现一种故障，却不能证明那次请求走了同一路径。版本标识也只是线索：能按授权取回对应制品和输入，才有条件重放。若只留了内容摘要，可以核对手里的候选内容是否相符，却不能从摘要还原原文。

还有些状态只为正在进行的计算服务。传统无状态请求可以较容易地迁移和重试；自回归 LLM 为避免反复计算历史，通常保留 KV Cache。生成中途换副本，即使新机器加载了同样的权重，仍没有这次请求的历史。原缓存可用且兼容时可以搬过去；若它已随故障丢失，就得有原输入和已生成的 token 才能重算这段历史。长对话还依赖 context，Agent 又会引入 memory、工具结果和任务状态。状态越多，调度、容错和隔离越不能只按“请求数”设计。

这条链路主要对应 Part V 和 Part VI：Part V 解释推理 runtime 如何工作，Part VI 解释它如何被组织成可复用、可治理的平台能力。

## 第三类系统责任：控制面如何形成闭环

只有生产和交付，没有控制闭环，系统会不断积累不可见的质量、成本和风险。控制与治理不是末端的一层，而是穿过所有链路的横切面：

```text
             Evaluation
                 |
Data -> Training -> Model -> Runtime -> Serving -> Feedback
  ^              |          |          |          |
  +--------------+----------+----------+----------+

Cross-cutting constraints:
Scheduling / Observability / Cost / Security / Governance
```

`Scheduling` 决定训练任务、批推理和在线 Serving 如何获得 GPU、网络、存储和队列优先级。它既是资源控制，也是业务优先级的物理实现。

`Observability` 记录系统发生了什么，包括 metrics、logs、traces、模型版本、prompt/context、token 使用和工具调用。可观测性提供事实，但不会自动判断输出是否正确。比如，“用户收到了 14 天，引用 v1”是一条观测；要判错，还得知道提问时 v2 已经生效，用户问的是现行制度。

`Evaluation` 判断模型或系统行为是否满足目标。离线评估适合可复现比较，在线评估反映真实流量，但会受到反馈偏差、用户差异和实验风险影响。两者需要互相校验。[第 66 章](../part-06-ai-infrastructure/66-evaluation-system.md)将把这一职责展开为独立 Evaluation System：同时版本化被评估对象、数据或环境、scorer 与运行证据，再由风险政策决定是否发布、回滚或继续调查。

`Cost` 把 GPU 时间、显存占用、存储、网络和工程复杂度映射到业务约束。低单价不一定意味着低总成本；高吞吐也不一定意味着高有效产出，只有满足质量和 SLO 的请求才构成有意义的 goodput。

`Security` 与 `Governance` 决定数据能否使用、模型能否发布、租户能访问什么、动作是否越权、变更能否审计。能力越开放，硬边界越重要。

`Feedback` 把线上结果送回评估、数据、prompt、retrieval、训练或产品策略。它不是“把用户数据都拿去再训练”，而是先识别问题属于哪一层，再选择风险最小、验证成本最低的修正路径。

控制面的核心是比较目标与事实，并驱动受控变更。可以把它抽象为：

```text
desired objective
      |
      v
observe -> evaluate deviation -> decide -> act -> observe again
```

用这条线倒查第 1 章的回放。假设错误请求发生在切换期间，发布记录写着“启用 B”，仍有副本在读 A。只看发布时间，无法把错误归给 B。沿请求查到实际读的是 B 后，先在授权的隔离环境里按原组合回放。再做一组对照：固定问题、查询时点、读权、检索和拼接规则、模型发布版本与确定性解码，绕过答案缓存，只把 B 换成 A。观察两次最早在哪里分开，比单看最后那个数字更有用。

| 找到的差异 | 还要查哪条记录 | 能决定什么 |
| --- | --- | --- |
| B 返回 v1，A 返回 v2 | B 的构建记录指向只含 v1 的旧快照 | 调排序也找不出缺失的 v2；改正构建输入，重建索引 |
| 同样是 B 返回 v1，但 B 中确有 v2 | 该身份能否读到 v2、v2 是否进入候选、排在何处 | 区分权限过滤、召回和排序，不能仅凭返回值认定读错快照 |
| 两边都取回 v2，只有一边送进模型时丢了该段 | 拼接顺序、其余段落长度与截断位置 | 先检查上下文预算与取舍，重建同样的索引不会直接修好截断 |

第一行是原例，后两行是改变条件后的排查分支。原例中，把流量切回仍合规、仍有效的 A 后，还要沿新请求确认实际读到 A、送入 v2、答对 7 天且引用正确。接下来把这条带生效时间和预期引用的用例加入索引发布前的检查。这样，反馈交给下一次发布的是一条能拦住同类错误的测试，而不是一条教模型永远回答“7 天”的训练样本。

如果缺少比较、决策和变更后的验证，所谓平台就容易退化成工具门户：可以提交任务、部署模型，却不能证明系统正朝正确方向运行。

## 第四类系统责任：Agent 把生成变成行动

普通模型服务的闭环通常在答案返回后结束。Agent 则把模型放入持续与环境交互的运行过程：

```text
Goal -> Context -> Model decision -> Tool action -> Observation
  ^                                                |
  +---------------- state / memory / feedback -----+
```

模型在这里提供语义判断和候选行动，但完整能力来自模型与外部系统的组合。`Context` 暴露当前任务信息，`Tool` 提供行动接口，`Memory` 保留跨步骤或跨会话状态，`Workflow` 约束执行顺序，`Observation` 把环境变化送回下一轮决策。

朴素方案是让模型自由生成工具名和参数，并不断执行到它宣布完成。失败之处在于：语言上合理的行动不一定有权限，工具返回不一定可信，重试可能产生重复副作用，长链路中的一个错误可能被后续步骤放大。

用户若接着说“那就帮我订三天后的会议室”，能读制度不等于有权代订。即使通过授权，预约请求发出后超时，也至少有两种可能：服务没有收到，或已经订好，只是回执丢了。前者需要再发，后者再发可能重复。此时要凭持久保存的预约请求标识向业务系统查结果。若授权仍有效，且对方保证在重试窗口内同一标识只生效一次，才可以据此用原标识和原参数重试。既查不清又没有去重保证时，就停在“结果待确认”，交给人核实。重放一次问答可以比较答案，重放一次写操作却可能再占一个时段。

因此 Agent 不是模型层上方的一块 UI，而是新的运行时系统。它至少需要结构化工具契约、权限最小化、状态持久化、幂等与补偿、预算和终止条件、trace、评估以及人工接管边界。Part VII 的[第 78 章](../part-07-agent/78-tool-calling.md)解释工具调用的授权与执行，[第 81 章](../part-07-agent/81-workflow.md)再处理跨步骤的提交与恢复。

## 一张可操作的全局地图

四类系统责任可以合并为下面的知识树：

```text
Capability Production
  Data -> Training -> Checkpoint -> Evaluation
             |             |
             v             v
Capability Delivery
  Registry -> Runtime -> Serving -> Gateway -> User
                 |
                 v
Agent Runtime
  Context -> Model -> Tool -> Environment -> Observation
      ^                                      |
      +------------- State / Memory ----------+

Cross-cutting Control
  Scheduling | Observability | Evaluation | Feedback
  Cost | Security | Multi-tenancy | Governance
```

这不是部署拓扑。真实系统可以把多个节点放进一个进程，也可以把一个节点拆成很多服务。知识树描述的是职责与长期问题，产品架构图描述的是某个组织在特定约束下如何落地这些职责。

区分二者很重要。例如，小团队可以用一个服务同时承担 Registry、Serving 和 Gateway 的部分职责，但这不代表这些问题相同；规模扩大后，它们的生命周期、权限和扩展方式通常会分离。反过来，大平台可能有很多控制器和服务，却仍然缺少有效 Evaluation 闭环。组件数量不能证明知识树完整。

## 七个 Part 如何落在树上

| Part | 主要问题 | 在全局树中的位置 |
| --- | --- | --- |
| Part I 世界观 | 为什么出现这些问题，如何组织它们 | 建立全局坐标系与边界 |
| Part II 模型 | 一个 token 如何经过模型变成输出 | Model mechanism 与 runtime state 的来源 |
| Part III 多模态、生成与世界模型 | 表示如何跨越 modality，并进入环境预测和物理行动 | Representation、generation、world state 与 action contract |
| Part IV Training System | 数据和优化如何产生、调整模型能力 | Capability Production |
| Part V Inference System | 模型如何在硬件约束下高效生成 | Runtime 与 token-level scheduling |
| Part VI AI Infrastructure | 多团队如何复用、交付、评估和治理能力 | Serving、Evaluation、platform control 与 cross-cutting concerns |
| Part VII Agent | 模型如何在状态与权限边界内执行任务 | Agent Runtime 与 environment feedback loop |

章节之间不是简单流水线关系。Part II 的 KV Cache 机制会直接约束 Part V 的显存管理；Part IV 的 checkpoint 格式会约束 runtime 加载；Part V 的延迟和成本会影响 Part VI 的容量治理；Part VII 的工具调用会反过来要求 Part VI 提供权限、trace 和审计。知识树的价值，正是让这些跨层约束可见。

## 第二个坐标轴：系统原语怎样跨越 Part

七个 Part 按阅读顺序与主要责任边界组织，适合作为从前到后的正式主干。Part I 提供元层坐标，Part II～VII 沿 Model、Multimodal/World/Action、Training、Inference、Infrastructure、Agent 展开。但只沿这条轴阅读，容易把 GPU memory、collective、scheduler 或 runtime state 误认为某个阶段的局部细节。它们实际上会在不同对象和时间尺度上反复出现。

因此全书增加第二个坐标轴：

| 系统原语 | 稳定问题 | 跨 Part 变化 |
| --- | --- | --- |
| Compute | 怎样把目标函数和模型语义映射成有效硬件工作 | 从矩阵与 Attention，扩展到并行算子、kernel、batch 与设备利用 |
| Memory | 哪些状态应驻留、复用、分片、迁移、持久化或淘汰 | 从参数与 activation，扩展到 KV、artifact、Context 和 Agent state |
| Communication | 谁与谁交换什么，在什么语义、算法和拓扑下完成 | 从 rank collective，扩展到 tensor、token、KV block 与异构数据路径 |
| Scheduling | 谁在何时获得有限资源或执行机会 | 从 pipeline slot，扩展到 token iteration、GPU placement 与 workflow action |
| State | 怎样保持 identity、version、ownership、ordering 与恢复边界 | 从 checkpoint，扩展到 request、cache、deployment、memory 和 workflow |

Memory 与 State 可能作用于同一对象，但问题不同。Memory 关心字节放在哪儿、占多少容量、何时搬运、保留或淘汰。State 关心这些字节属于谁、来自哪个版本、是否有效、提交到哪儿、从哪里恢复。一个 KV 块可以在 GPU 的高带宽显存（HBM）、CPU 侧内存或存储之间迁移，这是 Memory；哪个请求、模型版本和生成进度可以使用它，则是 State。

譬如把刚才的问答迁到另一台机器继续生成。先核对要接续的是哪次请求、哪个模型和哪段已确认的输入。若缓存对应的是 v1，而要计算的是带 v2 的新输入，即使字节数完全相同，也不能把两串输入从首个不同 token 起的缓存照搬过来用。再假设核对无误、目标显存也装得下，这时才值得比较传输和重算。做一个简化估算：同一目标副本上，重算历史需 8 毫秒，搬运需 5 毫秒，但传输要额外排队 4 毫秒。若两段不能重叠、其余耗时相同，搬运要 9 毫秒，反而慢 1 毫秒；若能立即发出，选择就反过来。一次接续同时用到了状态、内存、通信、计算和调度五种判断。

两条轴的关系不是把一章复制到多个目录，而是确定“主要 owner”和“跨层约束”：

```text
formal reading / ownership axis:
  Part I: Worldview and coordinate system
  Part II-VII:
    Model -> Multimodal/World/Action -> Training
          -> Inference -> Infrastructure -> Agent

horizontal lenses:
  Compute | Memory | Communication | Scheduling | State
```

例如，第 36 章拥有分布式训练的通信基础，第 37～40 章解释并行机制怎样消费 collective；第 52、55 章则重新面对通信，但对象变成分布式推理中的 KV state。它们共享 latency、bandwidth、topology 和 completion 等原理，却不应合并成一个不分语义的“通信平台”。

这套双轴结构也提供两种阅读方式：

- **顺序阅读**：沿七个 Part 建立端到端 AI System。
- **主题阅读**：沿 Compute、Memory、Communication、Scheduling 或 State 追踪同一约束如何迁移。

第二种方式是索引和推理工具，不是另一套相互竞争的目录。

## 演化关系不能只画箭头

把旧技术与新技术连接起来很有价值，但箭头可能表达完全不同的关系。理解一条连接时，至少要分清：

1. **Direct Evolution**：新设计明确继承、扩展或替换旧设计。
2. **Layering / Dependency**：两个机制位于不同层并组合工作。
3. **Principle Reuse**：不同系统面对相似约束，复用 paging、pipeline、locality 等原则。
4. **Explanatory Analogy**：类比帮助形成直觉，但不证明历史继承或实现等价。
5. **Alternative Branch**：不同方案在不同约束下解决同一问题，并不形成先后替代。选择取决于目标负载和代价，而不只看出现时间。

例如，PagedAttention 对 virtual memory 的 paging 思想属于明确的 principle reuse；KV Cache 并不是 CPU Cache 的直接后代。MPI、NCCL、UCC 与 NIXL 也不构成一条简单替代链：它们分别暴露并行编程、collective、统一 group communication 和异构 point-to-point data movement 等不同责任。

“系统考古”的目标不是为每个新技术寻找一个看起来相似的祖先，而是识别哪些约束没有变、哪些对象已经改变，以及新的抽象把旧问题推到了哪一层。

## 如何给一个新技术定位

遇到新框架或论文时，可以依次问七个问题。

第一，它直接改变的对象是什么：数据、参数、计算图、模型状态、请求、资源、评估信号，还是外部动作？对象决定它首先落在哪一层。

第二，它处于能力生产还是能力交付路径？训练加速与推理加速都可能使用量化或并行，但目标、状态和失败模式不同，不能因为术语相同就放在同一节点。

第三，它决定规则，执行规则，还是记录执行结果？控制面（control plane）决定部署、调度、路由、策略和版本；数据面（data plane）执行矩阵计算、传输 token、调用工具。还要有证据面（evidence plane）保留这次执行与相应版本、评估的对应关系。“切到 A”是指令，“用 A 检索”是执行，“哪次请求读到了 A 的哪一段”才是可核对的记录。很多系统同时承担几项职责，需要分别分析。

第四，它优化什么指标，约束什么指标？吞吐、首个 token 的等待时间（TTFT）、后续每个输出 token 的平均耗时（TPOT）、训练时间、显存、质量、可用性、成本和安全不能被一个“更快”概括。没有 workload 和约束条件的性能结论不能直接迁移。

第五，它引入了什么新状态和新耦合？例如 KV Cache 优化可能提高容量，却增加调度复杂度；自动工具调用扩大能力，却增加权限与恢复问题。

第六，如果移除产品名，它解决的问题是否仍然存在？如果答案是否定的，它可能只是短期集成细节；如果答案是肯定的，就可以把它挂到稳定知识树节点上，再比较不同实现。

第七，它与已有节点是什么关系：直接演化、分层依赖、原理复用、解释类比，还是仍然共存的替代分支？只有回答这一点，历史叙事才不会把并列层次误写成产品替代，也不会把更新的方案默认写成所有负载的最佳选择。

以 PagedAttention 为例，它首先作用于推理 runtime 的 KV Cache 内存管理，优化的是在显存约束下的有效容量与批处理机会，并把页表映射和调度协同引入系统。它不是 Serving 生命周期，也不是 GPU 集群 placement。以 KServe 为例，它主要位于 Serving 与平台控制面，解决声明式生命周期和 Runtime 抽象；它不会替代底层 attention kernel。这样的定位比记住功能列表更稳定。

这也是为什么不应把 vLLM、KServe 与 Kubeflow 当成三个并列工具开始学习：

| 技术 | 首要 owner | 主要控制对象 | 不拥有的核心问题 |
| --- | --- | --- | --- |
| vLLM | Inference Runtime / Serving Engine | request、token、KV、batch 与模型执行 | 完整模型生命周期和组织治理 |
| KServe | Model Serving Control Plane | service revision、replica、rollout 与流量入口 | token iteration 与训练数据目标 |
| Kubeflow | AI Platform / Lifecycle | pipeline、training workload、artifact flow 与平台协作 | 单个 Attention kernel 或 KV block 调度 |

[第 50 章](../part-05-inference-system/50-vllm.md)展开 vLLM，[第 53 章](../part-05-inference-system/53-kserve-llm.md)与[第 61 章](../part-06-ai-infrastructure/61-kserve.md)分别解释 KServe 的 LLM 服务拓扑和通用生命周期，[第 58 章](../part-06-ai-infrastructure/58-kubeflow.md)解释 Kubeflow。这里先按主要职责定位。

三者可能组合成同一产品路径，却不在同一时间尺度上做决定。一次训练任务交付制品后，服务可能多次切换副本；同一副本服务一条长回答时，引擎又要多次决定下一轮让哪些请求生成 token。扩副本能分流后续请求，却不会自动整理当前副本已经分散的 KV 空间。先弄清谁能在问题发生的时间尺度上改变那个对象，再看框架版本如何实现接口，就不会因为都叫 `scheduler`、`autoscaling` 或 `runtime`，便用 KServe 配置修 KV 碎片、用 vLLM 解决发布审批，或让高频 token 状态进入低频平台控制面。

同样的方法也适用于质量修正。面对“模型回答不好”，先定位希望改变的对象：

```text
Prompt Engineering
  changes: per-request instruction and conditioning
  owner: Prompt / Context Runtime

RAG
  changes: retrievable external evidence and assembled Context
  owner: Data / Index / Retrieval / Context path

Fine-tuning
  changes: parameters or adapter and long-term behavior distribution
  owner: Training / Checkpoint / Evaluation path
```

回到预约助手。任务没有表达清楚，比如没说问的是现行制度还是历史版本，先检查[提示](../part-07-agent/74-prompt.md)。缺少时效性、私有或可引用的事实，先分清是[检索](../part-07-agent/76-rag.md)没取回，还是[上下文](../part-07-agent/75-context.md)没保住。若给定正确条款和清楚的指令，模型仍在一批有代表性的不同制度上反复读错限制条件，才有理由考虑用示范做[监督微调（SFT）](../part-04-training-system/29-sft.md)，再决定是否用 [LoRA](../part-04-training-system/30-lora.md) 限制可更新的参数，并另用未参与训练的条款复验。这个顺序不是固定产品流程，而是避免用更难回滚的改动掩盖上游问题。

## 设计边界与常见误区

第一，不要把知识树画成严格单向流水线。Evaluation 既发生在训练后，也发生在上线前、运行中和变更后；Feedback 可能回到数据、prompt、retrieval、模型或策略。真实 AI System 是带反馈的图。

第二，不要用组织边界代替技术边界。训练团队、平台团队和业务团队如何分工是组织选择，不代表 Data、Runtime、Serving、Evaluation 的职责可以混淆。

第三，不要把所有横切问题都包装成独立平台。统一能力可以减少重复，但每增加一个平台层都会增加接口、状态和协调成本。只有当复用、治理或规模收益大于抽象成本时，平台化才成立。

第四，不要把 framework taxonomy 当作知识树。一个框架可能跨越多个节点，一个节点也可能由多个框架协作完成。强行一一对应会遮蔽真正的接口和责任边界。

第五，不要让全局地图替代局部机制。知识树告诉我们去哪里找问题，却不能替代 Attention 数学、分布式通信、KV Cache 容量模型或安全策略。后续章节会向下展开这些机制。

## 本章在知识树中的位置

本章是全书的导航层。第 1 章建立学习 AI System 的必要性，第 2 章解释能力范式为何迁移，本章把迁移后出现的问题组织为稳定节点。第 4～8 章会补足能力产生的模型直觉，第 9 章会解释支撑能力的系统形态如何演化，第 10 章再用长期约束检验这张树是否仍然有效。

读完本章后，后续每一章都应能回答两件事：它改变了全局树中的哪个对象，以及它通过什么代价改善了什么约束。如果无法回答，这个知识点很可能还没有被真正放进 AI System。

## 自检问题

1. 为什么 `Application -> API -> Model` 能解释 demo，却不能解释生产故障？
2. 能力生产链与能力交付链分别管理什么对象？Checkpoint 和 Registry 为什么不是同一概念？
3. Runtime、Serving、Gateway 的职责边界是什么？
4. 为什么 Evaluation 既属于能力生产闭环，也属于线上控制闭环？
5. 正式阅读与所有权主干、生命周期阶段、系统原语横线分别回答什么问题？
6. 为什么 Communication 或 Memory 不适合直接替换 Training、Inference 等 Part？
7. Agent 相比普通模型 Serving 新增了哪些状态和责任边界？
8. 为什么知识树不是产品架构图，也不是组织架构图？
9. Direct Evolution、Layering、Principle Reuse、Analogy 和 Alternative Branch 有什么区别？
10. 选择一个你熟悉的 AI 框架，用“对象、路径、平面、指标、状态、长期问题、关系类型”七个问题重新定位它。
11. 若发布清单写着索引 B，日志只有随时间移动的别名，怎样判断还能否复原那条“14 天”的回答？新做一次 A、B 对照，又能证明到哪一步？

## 小结

AI System 的全局地图不是模型周围组件的清单，而是两组相互正交的坐标。七个 Part 构成正式阅读与章节所有权主干，其中 Part I 建立坐标，Part II～VII 展开 Model、Multimodal/World/Action、Training、Inference、Infrastructure 与 Agent；四类系统责任解释能力生产、交付、控制与行动，系统原语横线则回答 Compute、Memory、Communication、Scheduling 与 State 怎样反复约束这些阶段。

七个 Part 是唯一正式目录，横向主线负责导航和比较。以后技术栈变化时，我们不需要重建世界观，只需要判断新设计改变了哪个对象、缓解了哪个瓶颈、引入了什么状态和 trade-off，以及它与旧设计究竟是演化、分层、原理复用、类比还是共存的替代分支。这正是知识树比工具清单更有长期价值的原因。

先打开能力生产链上的 Training 这一格：[第4章](./04-why-models-learn.md)解释数据和训练目标怎样通过梯度改变参数，以及为什么低训练误差还需要独立的泛化证据。这是地图上的第一条具体因果链。

## Review notes

本章有意保持在职责和问题层，不展开具体框架部署，也不重复第 1 章对 AI System 必要性的论证。本轮结构 Review 增加正式阅读主干与系统原语的双轴知识树，沿生命周期检查职责，并把技术连接区分为 direct evolution、layering、principle reuse、analogy 与 alternative branch。自检答案回填用 vLLM/KServe/Kubeflow 和 Prompt/RAG/Fine-tuning 验证“先定位对象与 owner，再学习实现”的方法。后续 Review 应检查两条轴能否容纳新增章节、术语边界是否一致，以及主题阅读路径是否仍指向明确的章节 owner。预约助手的记录、故障分支和缓存迁移的耗时均为教学假设，不是生产记录或性能测量。

优先核验入口：

- D. Sculley et al., "Hidden Technical Debt in Machine Learning Systems", 2015: https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html
- Denis Baylor et al., "TFX: A TensorFlow-Based Production-Scale Machine Learning Platform", 2017: https://research.google/pubs/tfx-a-tensorflow-based-production-scale-machine-learning-platform/
- Martin Abadi et al., "TensorFlow: A System for Large-Scale Machine Learning", 2016: https://research.google/pubs/tensorflow-a-system-for-large-scale-machine-learning/
- Ashish Vaswani et al., "Attention Is All You Need", 2017: https://arxiv.org/abs/1706.03762
- Shunyu Yao et al., "ReAct: Synergizing Reasoning and Acting in Language Models", 2022: https://arxiv.org/abs/2210.03629
